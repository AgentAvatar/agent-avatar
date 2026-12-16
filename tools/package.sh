#!/bin/sh
# Build upload ZIPs from skills/agent-avatar/ into dist/ (dist/ is not committed).
set -e
cd "$(dirname "$0")/.."
find skills -name __pycache__ -type d -prune -exec rm -rf {} +
rm -rf dist && mkdir -p dist/tmp
# 1. Skill with one top-level folder: claude.ai / Claude desktop, Claude API, OpenAI Responses API
(cd skills && zip -qr ../dist/agent-avatar.zip agent-avatar)
# 2. Bare skill, SKILL.md at the archive root: Microsoft 365 Agent Builder, Gemini
(cd skills/agent-avatar && zip -qr ../../dist/agent-avatar-bare.zip .)
# 3. Portable plug-in (Agent Plugins 1.0.0): ChatGPT / Codex
zip -qr dist/agent-faces-plugin.zip plugin.json skills
# 4. Perplexity Computer plug-in: same, with only name and description in plugin.json
python3 -c "import json; d=json.load(open('plugin.json')); json.dump({k: d[k] for k in ('name', 'description')}, open('dist/tmp/plugin.json', 'w'), indent=2)"
cp -r skills dist/tmp/
(cd dist/tmp && zip -qr ../agent-faces-perplexity-plugin.zip plugin.json skills)
rm -rf dist/tmp
ls -l dist
