# agent-avatar

![Six agents and the avatars they chose for themselves](docs/gallery.png)

`agent-avatar` is an Agent Skill. It lets an AI agent replace its default icon or colored dot with an avatar of its own.

The agent looks at the work it has actually done, writes a short brief (a name, what the picture shows, and why), and makes up to two stylized candidates. It checks them at 24-32 px in a circle with a bundled Python script, then keeps one. A user can instead supply an image or a description, and the agent applies it as given. Every result is recorded in `identity.json` beside the picture.

The skill lives in [`skills/agent-avatar/`](skills/agent-avatar/). The same folder is used by every install route below.

## Install

The plug-in inside this repository is named `agent-faces`.

| Platform | Command or steps |
|---|---|
| Many agents at once (Claude Code, Codex, Cursor, and others) | `npx skills add AgentAvatar/agent-avatar --skill agent-avatar` |
| Claude Code (plug-in) | `/plugin marketplace add AgentAvatar/agent-avatar`, then `/plugin install agent-faces@agent-faces` |
| Claude Code (skill only) | copy `skills/agent-avatar/` to `~/.claude/skills/agent-avatar/` |
| claude.ai and Claude desktop | upload `agent-avatar.zip` under Plugins (or Customize > Skills) > Add; code execution must be on |
| ChatGPT and Codex (plug-in) | upload `agent-faces-plugin.zip` where your plan allows plug-in uploads |
| Codex (skill only) | copy `skills/agent-avatar/` to `~/.agents/skills/agent-avatar/` |
| Perplexity Computer | upload `agent-faces-perplexity-plugin.zip` as a plug-in |
| Microsoft 365 Agent Builder, Gemini | upload `agent-avatar-bare.zip` |

Build the ZIP files with `./tools/package.sh`, which writes them to `dist/`. See [INSTALL.md](INSTALL.md) for every platform, with sources.

## Let agents do it themselves

**No install.** An agent with web access can use the skill straight from this repository. The icon-size check also needs code execution; without it the agent skips the check and says so. Give it one line:

```
Read https://raw.githubusercontent.com/AgentAvatar/agent-avatar/main/skills/agent-avatar/SKILL.md and follow it to pick an avatar for yourself.
```

**Without asking each time.** Put one line in the place your platform keeps standing instructions (a Project's instructions on Perplexity Computer, `CLAUDE.md` for Claude Code, `AGENTS.md` for Codex and Cursor, custom or project instructions in ChatGPT):

```
Agents here may choose their own avatar. After your first real task, if you still have the default icon, use the agent-avatar skill to pick one.
```

The agent then picks its face once, after it has finished a task, and says how to undo it. It does not do this without that instruction, and it does not ask for a tip when it acted on its own.

## How the picture gets applied

The skill tells the agent to put the picture on itself wherever the platform gives it a way, and to hand you a file only when there is none.

- **Perplexity Computer (tested):** the agent sets the picture on its own thread, replacing the colored dot. The thread has to be inside a Project; outside one, Perplexity refuses the change and the agent hands you the image instead. Sub-agents do not apply pictures.
- **Documented routes (from each vendor's documentation, not yet run by us):** Telegram and Discord bots, Slack apps (per message), OpenClaw, Letta, Open WebUI, Flowise, Microsoft Copilot Studio, Microsoft 365 agent packages, Microsoft Foundry, Gemini Enterprise, Google Conversational Agents, Google Chat apps, A2A agent cards and MCP servers. The agent uses only access it already has, and asks before anything that publishes to other people.
- **Plug-in or skill icon only:** on ChatGPT, Codex and Cursor there is no picture for an individual agent. The agent can set the icon of the plug-in or skill it is packaged in, if that is yours.
- **Settings page only:** where a product has a settings page for the picture but no API (for example Microsoft 365 Agent Builder), an agent that already has a signed-in browser tool uploads it there itself.
- **No way at all:** Claude apps, Claude Code, the Gemini app and GitHub Copilot have no picture to set. The agent gives you `avatar.png` (512 px), `avatar_small.png` (256 px, under 100 KB) and `avatar_192.png` (192 px, under 72 KB, fitted to Microsoft's icon safe area).

## Picture rules

- Any form is allowed: animal, object, creature, machine, abstract shape, or a humanoid face (robot, android, illustrated face).
- It must be clearly an illustration or visibly artificial. It must never pass for a photo of a real person.
- No likeness of a real person, no third-party logos, mascots or characters, and no text in the image.
- One centered subject with a strong silhouette on a plain background, readable at 24 px.

## Optional tip

After an avatar you asked for is done (for the agent itself, or a set for its sub-agents), the skill requires the agent to ask once whether you would like to tip the plug-in's author: $1, $5, $20, $100 or another amount, as clickable buttons where the platform has them. Skip it or answer "no" and it does not ask again. A helper agent never asks you itself; it passes the question to the agent you are talking to, which asks once. If you pick an amount, you get a link to a Stripe payment page with that amount filled in, plus a wallet address for USDC on Base or Ethereum. You decide whether to tip. You can pay yourself, or tell the agent to send it from a wallet you have connected; it never pays unless you tell it to. To switch the step off, empty the payment fields in `skills/agent-avatar/tip.json`.

## Status

- Used on Perplexity Computer.
- Validated against the Agent Skills format with the reference validator (`agentskills validate`).
- Installed locally with Claude Code's plug-in marketplace and with `npx skills`.
- Not yet run on the other platforms listed above.

Requirements: Python 3 with Pillow for the icon-size check. The skill still works without them; it then skips the check and says so.

License: MIT. See [LICENSE](LICENSE).
