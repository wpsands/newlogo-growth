#!/usr/bin/env python3
"""Checks the plugin folder against the Claude plugin directory's text policy.

The directory refuses a plugin whose files contain web addresses (including
bare domains and email addresses), install or download steps, shell commands,
package manager names, environment variables, settings-file names, hook names
or command-line options. Link fields in plugin.json (homepage, repository and
so on) are allowed. Version 0.3.1 was refused for this, so every release must
pass this test.

Run from the repository root:
  python3 tests/test_directory_text.py
"""
import hashlib
import json
import os
import re
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.join(os.path.dirname(HERE), "plugins", "newlogo-growth")

LINK_FIELDS = {"url", "homepage", "repository", "privacyPolicyUrl", "supportUrl", "documentationUrl"}
SKIP_FILES = {"LICENSE"}
ALLOWED_VARIABLES = {"${CLAUDE_PLUGIN_ROOT}"}
IMAGE_TYPES = (".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".ico", ".woff", ".woff2", ".ttf", ".otf")
# Web addresses in the live version. 0.3.12 was refused for adding a new one.
LIVE_ADDRESSES = {
    "https://sandsdx.com",
    "https://newlogogrowth.ai",
    "https://github.com/wpsands/newlogo-growth",
    "https://github.com/wpsands/newlogo-growth/issues",
    "https://github.com/wpsands/newlogo-growth/blob/main/plugins/newlogo-growth/README.md",
}
# Images and fonts in the version now live in the directory (0.3.6), by SHA-256.
LIVE_IMAGES = {
    os.path.join(".claude-plugin", "icon.png"): "3244e147404c0b4c8633dab877a5a86fc8c12ffb2f9aebf1931a574ad9116fcc",
}

RULES = [
    ("web address", re.compile(r"https?://|www\.", re.I)),
    ("bare domain", re.compile(r"\b[a-z0-9-]+\.(com|io|ai|org|net|co|uk|gov|edu|dev|app)\b", re.I)),
    ("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("install or download step", re.compile(r"\b(install\w*|download\w*|uninstall\w*)\b", re.I)),
    ("shell command or package manager", re.compile(r"\b(curl|wget|npm|npx|yarn|pnpm|pip3?|brew|python3|sudo|chmod)\b", re.I)),
    ("environment variable", re.compile(r"\$[A-Z_]{2,}\b|\$\{[^}]*\}")),
    ("settings or agent file name", re.compile(r"\.mcp\.json|CLAUDE\.md|AGENTS\.md|settings\.json", re.I)),
    ("hook name", re.compile(r"\b(SessionStart|PreToolUse|PostToolUse|UserPromptSubmit)\b")),
    ("command-line option", re.compile(r"(^|\s|`)--[a-z][a-z-]+", re.M)),
    ("character code", re.compile(r"&#\d+;|&#x[0-9a-f]+;", re.I)),
    # 0.3.2 was refused for "download, web address, or link" in files whose only
    # candidates were the words URL and link and script names such as
    # ai_probe.py (.py is a country domain). LinkedIn, the company, is allowed.
    ("the word URL or link", re.compile(r"\burls?\b|\blink(s|ed|ing)?\b", re.I)),
    ("file name that reads as a domain", re.compile(r"\b[\w-]+\.(py|sh|js|ts|rb|pl|io|me|to|so|ly)\b", re.I)),
    # Link fields in plugin.json are allowed only while no other text names
    # them. 0.3.3 failed on plugin.json because the README pointed readers to
    # the source repository and the privacy page "named on the listing".
    # 0.3.10 was refused as an update to a live plugin: no code blocks, and
    # no other text may name a link field such as the homepage.
    ("code block", re.compile(r"^\s*(```|~~~)")),
    ("the word homepage", re.compile(r"\bhomepages?\b", re.I)),
    ("text that names a plugin.json link field", re.compile(
        r"source repositor|\bon the listing\b|\bprivacy (page|policy)\b|plugin\.json|scripts? kept outside", re.I)),
]


def plugin_texts():
    for root, _, files in os.walk(PLUGIN):
        for name in files:
            if name in SKIP_FILES:
                continue
            path = os.path.join(root, name)
            rel = os.path.relpath(path, PLUGIN)
            with open(path, "rb") as f:
                raw = f.read()
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError:
                continue  # images and other binary files hold no text to check
            if name == "plugin.json":
                data = json.loads(text)
                if isinstance(data.get("author"), dict):
                    data["author"].pop("url", None)
                for key in LINK_FIELDS:
                    data.pop(key, None)
                text = json.dumps(data, indent=1)
            yield rel, text


def findings():
    out = []
    for rel, text in plugin_texts():
        for allowed in ALLOWED_VARIABLES:
            text = text.replace(allowed, "")
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, pattern in RULES:
                m = pattern.search(line)
                if m:
                    out.append(f"{rel}:{lineno}: {label}: {m.group(0).strip()!r}")
    return out


class DirectoryTextPolicy(unittest.TestCase):
    def test_plugin_folder_exists(self):
        self.assertTrue(os.path.isdir(PLUGIN), PLUGIN)

    def test_no_flagged_text(self):
        found = findings()
        self.assertEqual(found, [], "\n" + "\n".join(found))

    def test_no_new_web_addresses(self):
        with open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8") as f:
            found = set(re.findall(r'https?://[^"\s]+', f.read()))
        self.assertEqual(found - LIVE_ADDRESSES, set())

    def test_images_match_the_live_version(self):
        # An update may not move, change, add or remove an image or font.
        # 0.3.8 was refused for moving the icon out of .claude-plugin/.
        found = {}
        for root, _, files in os.walk(PLUGIN):
            for name in files:
                if name.lower().endswith(IMAGE_TYPES):
                    path = os.path.join(root, name)
                    with open(path, "rb") as f:
                        found[os.path.relpath(path, PLUGIN)] = hashlib.sha256(f.read()).hexdigest()
        self.assertEqual(found, LIVE_IMAGES)

    def test_rules_catch_known_bad_text(self):
        bad = [
            'user: "Audit acme.com"',
            "See https://example.org/page",
            "/plugin install newlogo-growth",
            "run npm ci",
            "export $TOKEN",
            "put it in .mcp.json",
            "pass --window-start",
            "write to hello@example.co",
            "Every observation carries a URL",
            "Method: {link to repo or site}",
            "use the optional `ai_probe.py` tool",
            "The privacy page is named on the listing.",
            "```",
            "Read the homepage title tag",
            "are in the `tools/` folder of the plugin's source repository",
        ]
        for line in bad:
            self.assertTrue(any(p.search(line) for _, p in RULES), line)


if __name__ == "__main__":
    unittest.main()
