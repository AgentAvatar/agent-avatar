# agent-avatar: install and apply

`agent-avatar` is a standard Agent Skill, the open format at [agentskills.io](https://agentskills.io/specification), which Anthropic and OpenAI both document as an open standard ([Claude Help Center](https://support.claude.com/en/articles/12512176-what-are-skills), [OpenAI Codex docs](https://developers.openai.com/codex/skills/)). It validates with the reference validator (`agentskills validate`). The skill works the same everywhere. Only the last step differs: on some platforms the agent sets the picture itself, and on the rest it gives you `avatar.png` (and `avatar_small.png`, under 100 KB) to upload yourself.

The skill is at `skills/agent-avatar/`. The repo is also a plug-in: `plugin.json` at the root (Agent Plugins format, for ChatGPT / Codex) and `.claude-plugin/plugin.json` plus `.claude-plugin/marketplace.json` (for Claude Code). Both point at the same `skills/` folder.

To make upload files, run `./tools/package.sh`. It writes these to `dist/`, which is not committed:

| File | Layout | Use for |
|---|---|---|
| `agent-faces-perplexity-plugin.zip` | `plugin.json` (name and description only) + `skills/agent-avatar/` | Perplexity Computer plug-in |
| `agent-avatar.zip` | one top-level `agent-avatar/` folder | claude.ai / desktop, Claude API, OpenAI Responses API |
| `agent-faces-plugin.zip` | root `plugin.json` (with `$schema`, `version`) + `skills/agent-avatar/` | ChatGPT / Codex plug-in |
| `agent-avatar-bare.zip` | `SKILL.md` at the archive root | Microsoft 365 Agent Builder, Gemini Enterprise |

The folder name must stay `agent-avatar`, because it must match the skill's `name`.

Labels: **Verified** means I read the current primary doc on 15 Dec 2026. **Reported** means a teammate read it and I did not reopen it. **My reading** is an inference, mostly that something does not exist. **Tested locally** means the command was run against this repo in a sandbox, not on a live account.

| Platform | Install | Can the agent set its own picture? | Label |
|---|---|---|---|
| Perplexity Computer | Upload the plug-in zip, or save the skill | Yes: `teammate_set_profile` replaces the thread's dot (lead thread only, not sub-agents; the thread must be inside a Project) | Verified (tool tested in this project) |
| claude.ai, Claude desktop | Plugins (or Customize > Skills) > Add > Upload, ZIP with the folder at the top level; needs code execution turned on ([Claude Help Center](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Claude docs](https://claude.com/docs/skills/how-to)) | No. You upload `avatar.png` wherever you use it | Install: Verified. Picture: My reading |
| Claude Cowork | Uses the skills enabled on your claude.ai account ([Claude Code docs](https://code.claude.com/docs/en/skills)) | No | Install: Verified. Picture: My reading |
| Claude Code (plug-in) | `/plugin marketplace add AgentAvatar/agent-avatar`, then `/plugin install agent-faces@agent-faces` ([marketplaces](https://code.claude.com/docs/en/plugin-marketplaces), [marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference)) | No picture. Subagents get only a `color` field with 8 named colors ([subagents](https://code.claude.com/docs/en/sub-agents)) | Verified; `claude plugin validate` passes and install from a local clone tested locally |
| Claude Code (skill only) | Copy `skills/agent-avatar/` to `~/.claude/skills/agent-avatar/` or `.claude/skills/agent-avatar/` ([Claude Code docs](https://code.claude.com/docs/en/skills)) | As above | Verified |
| Claude Agent SDK | Skills load from `.claude/skills/` via `settingSources` ([Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/skills)) | Your app decides | Verified |
| Claude API | Upload with `/v1/skills`, attach in `container.skills` ([skills guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide)); the container has no internet and has Pillow ([code execution](https://platform.claude.com/docs/en/agents-and-tools/tool-use/code-execution-tool)) | Your app decides | Verified |
| ChatGPT | Plugins > Add ZIP file where allowed ([OpenAI Help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt-and-codex)); Business/Enterprise: Plugin Directory > Skills > Add > Upload ([OpenAI Help](https://help.openai.com/articles/20001066)) | No verified way. Custom GPTs are being retired ([OpenAI Help](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq)) | Reported |
| Codex CLI / IDE | Copy `skills/agent-avatar/` to `.agents/skills/agent-avatar` or `~/.agents/skills/agent-avatar` ([Codex docs](https://developers.openai.com/codex/skills/)); plug-in format ([OpenAI plugins](https://developers.openai.com/plugins/build/plugins)) | No | Install: Reported; skills page Verified. Picture: My reading |
| OpenAI API / Agents SDK | Responses API skills ZIP with one top-level folder ([OpenAI docs](https://developers.openai.com/api/docs/guides/tools-skills)); Agents SDK `skills=[...]` ([Agents SDK](https://openai.github.io/openai-agents-python/beta/v1/ref/codex/skills/)) | Your app decides | Reported |
| Microsoft 365 Agent Builder | Configure > Skills > Add, bare ZIP ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-skills)) | No; you set the icon | Reported |
| Copilot Studio | Agent icon is a PNG under 100 KB: use `avatar_small.png` ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-instructions)) | No; you upload the icon | Reported |
| Gemini Enterprise | Skills > + > Upload skill > Import ([Google Cloud docs](https://docs.cloud.google.com/gemini/enterprise/docs/skills)) | No | Reported |
| Microsoft 365 icon | Agent Builder: Configure > icon pencil > Generate/Browse/Upload ([Microsoft Learn](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-build-agents)) | No; you upload `avatar.png` | Reported |
| Gemini Apps | Customize > Skills > Create > Upload a flat ZIP or folder; offline `.py` only ([Gemini Help](https://support.google.com/gemini/answer/18977944?hl=en)) | No. Pillow there is unconfirmed | Reported |
| Cursor | Copy `skills/agent-avatar/` to `.cursor/skills/agent-avatar/` ([Cursor docs](https://cursor.com/docs/skills.md)) | Editor agent: no. Grok Bot: Avatar > Upload ([Cursor docs](https://cursor.com/docs/grok-bot/work)) | Reported |
| GitHub Copilot | Copy `skills/agent-avatar/` to `.github/skills/agent-avatar/` ([GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)) | Unconfirmed | Reported |
| Many agents at once | `npx skills add AgentAvatar/agent-avatar --skill agent-avatar` from a public GitHub repo ([Vercel skills CLI](https://github.com/vercel-labs/skills)) | Depends on the host | Reported; `--list` and install into Claude Code and Codex folders tested locally from a clone |

## Optional tip

`skills/agent-avatar/tip.json` has `page_url` (a Stripe payment page) and `wallet_address` filled in, so the tip step is on. To switch it off, empty all three payment fields; the skill then never mentions tips. The three fields are: `page_url` (a page a person pays on in a browser, for example a Stripe Payment Link; put `{amount_cents}` where the amount in cents goes, if the page accepts one; `page_shows` is the name that page displays), `x402_url` (an x402 endpoint for agent wallets; put `{amount}` where the dollar amount goes) and `wallet_address` (for a direct transfer of the named asset on one of the named networks; it is set to USDC on Base or Ethereum). While any is filled, the agent offers once per conversation, after an avatar is applied or delivered: $1, $5, $20, $100 or another amount, shown as clickable buttons where the platform has them. Skipping the question, or answering no, declines. The user can pay with the details shown, or tell the agent to send the tip from a wallet the user has connected (on Perplexity Computer, the Base by Coinbase connector). The agent sends only when told to, once, for the amount the user chose, and only to the details in `tip.json`.
