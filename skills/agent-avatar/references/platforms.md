# Platform notes

Read "Apply it yourself" and then only the section for the platform you are running on. Each section gives `AV` (the working folder), how to read the current icon, and how to apply the picture. Do not claim that a platform shows the picture unless you applied it and checked.

## Apply it yourself

The aim is that you put the picture on yourself, with no upload step for the user. Try these in order and stop at the first that works:

1. **A route in your platform's section**: a profile tool, an API call, a CLI command, or a file in your own workspace.
2. **A browser or computer-use tool you already have**, when it is already signed in as the user: open the settings page where your agent's picture is edited and upload the file your platform's section names (`avatar.png` if it names none). Change only your agent's picture, never the user's own account picture. Use this route only when the user asked for the avatar in this conversation, not under a standing permission.
3. **Deliver**: give the user `avatar.png` and say where it goes.

Rules for 1 and 2:

- Use only tools and access you already have for this workspace. Never ask for, search for, read from disk or print a token, key or password, and never ask the user to paste one into chat.
- Stop at a sign-in, a two-factor prompt or an admin approval, and tell the user what is needed.
- Changing your own picture needs no extra question when the user asked for the avatar or a standing permission covers it. A step that publishes to other people (publishing an agent, submitting a package to a catalog or store, a new plug-in version) needs the user's yes first.
- Under a standing permission, replace only a default or empty picture. If you cannot tell what is there now, make the avatar and deliver it without applying.
- A picture that belongs to something shared (a plug-in, an MCP server, an agent card, a model entry) changes for everyone who uses it. Change it only if it is the user's own and the user said yes.
- Before you change anything, save the current icon file or field value in `AV/previous/`, so Undo can put it back. Do not save tokens or signed addresses there.
- After applying, read the value back or look at the page. Set `applied_to_profile: true` only if the new picture is there. Set `applied_via` to `"api"`, `"file"` or `"browser"`.
- These routes come from each vendor's documentation. If a call fails, do not retry with other credentials or guess at other endpoints: go to the next step. If you cannot tell whether a change went through, read the value back before doing anything else.

## Perplexity Computer

- `AV` = `/home/user/workspace/avatars/<slug>/`, where `<slug>` is a short lowercase id for this thread.
- Read the current icon with `teammate_get_profile({})` (no `context_uuid` means this thread). If `image_url` is set, a custom picture is already in place. Otherwise use the stem of `avatar_url`, e.g. `circle-turquoise`.
- Apply with `teammate_set_profile({image_path: "AV/avatar.png"})`, then set `applied_via: "api"`. Undo with `teammate_set_profile({image_path: ""})`.
- The profile picture is always a still. An animated GIF or WebP is accepted but only its first frame is kept. If the user wants motion, apply a still `avatar.png` and deliver the animation as a separate file.
- Another thread or Teammate: pass its `context_uuid` from the user, a session URL, or `teammate_resolve`. A lookup that is not `found` means asking for the session URL.
- The profile tools work only when this thread is inside a Project. In a thread outside any Project they return an access error (HTTP 403). If that happens, do not retry and do not try another thread. Finish the avatar, give the user `avatar.png`, set `applied_to_profile: false` and `applied_via: "none"`, and say: "I could not change this thread's icon because this thread is not in a Project. Add the thread to a Project, then tell me to apply the avatar." Then carry on as for any delivered avatar. If the user later says the thread is in a Project, call `teammate_set_profile` and update `identity.json`.
- Sub-agents do not get the profile tools. If you cannot see them, you are a sub-agent: do not apply.
- Tip buttons: `request_user_input`, with four options (`$1`, `$5`, `$20`, `$100`). It adds the free-text choice itself; that is `Other`. Call it before your final message: nothing runs after the final message of a turn.
- Wallet tool, only when the user tells you to send a tip: the Base by Coinbase connector can send USDC on Base and pay x402 links. It uses an agent wallet with a daily limit the user sets, and it signs without a further prompt. If it is not connected, offer to open its connection prompt; the user can also pay with the details shown.

## Claude apps (claude.ai, desktop, Cowork)

- `AV` = `avatars/<slug>/` in your working directory in the code-execution environment. Pillow is normally available there.
- There is no image-generation tool built in. Use step 3's fallback: draw it in code, or ask the user for an image.
- No setting gives a Claude chat, project or skill a custom picture, by API or in the settings pages. Deliver `avatar.png` as a downloadable file and set `applied_via: "user upload"` only if the user says where they used it. Otherwise set `"none"`.

## Claude Code

- `AV` = `avatars/<slug>/` in the current working directory. Install Pillow with `pip install pillow` if the script reports it missing, and only with the user's approval when permissions ask.
- There is no picture slot. A subagent file's `color` field accepts only `red`, `blue`, `green`, `yellow`, `purple`, `orange`, `pink` or `cyan`. Change it only if the user asks, and say that it is a color, not the picture.
- A plug-in's `plugin.json` has an `icon` field, but Claude Code does not read it: it is only for a listing in Anthropic's directory. Do not present it as your picture.
- Deliver `avatar.png` and give its path.
- Tip buttons: `AskUserQuestion`, with four options (`$1`, `$5`, `$20`, `$100`). It adds an `Other` row itself.

## Claude API and Agent SDK

- The API runs skills in a container with no internet access. Pillow is preinstalled. Return `avatar.png` as an output file.
- Agent SDK: skills load from `.claude/skills/` and `~/.claude/skills/`. Applying the picture is up to the developer's app. Give them the path.
- Managed Agents have no icon field.

## ChatGPT and Codex

- `AV` = `avatars/<slug>/` in the workspace, or any folder you can write. If you cannot run code, produce the image only.
- There is no picture for an individual agent, and no API that sets one. What has a picture is the plug-in or skill you are packaged in:
  - Plug-in: copy `avatar.png` to `assets/avatar.png` in the plug-in's folder. In its `plugin.json`, under `extensions["com.openai"].interface` (or `interface` in `.codex-plugin/plugin.json`), set `logo` and `composerIcon` to `./assets/avatar.png`. Square PNG, JPEG, WebP or SVG, at least 48 px, at most 5 MB.
  - Skill only: in the skill's `agents/openai.yaml`, set `interface.icon_small` and `interface.icon_large` to a relative path of the file.
- Do this only if you can write that folder and the plug-in or skill is the user's own. A local install shows it after a restart. A published plug-in needs a new version and a review by the workspace owner: ask first.
- OpenAI API (Responses, Agents SDK): no icon field. Return `avatar.png` as an output.

## Microsoft Copilot Studio, Microsoft 365 Copilot and Foundry

- `AV` = `avatars/<slug>/` in any writable working folder. Use `avatar_192.png` everywhere here: 192 x 192 px PNG under 72 KB, with the subject inside the central 120 px, because Microsoft rounds the corners. Do not round it or add a border yourself.
- Copilot Studio agent, either of:
  - Dataverse Web API: `PATCH /api/data/v9.2/bots(<agent id>)` with `iconbase64` set to the PNG in base64. Needs write access to the `bot` table.
  - Agent files: replace `icon.png` at the root of the cloned agent workspace, check that it is the only change, then `pac copilot push`. `pac copilot publish` is a separate step: ask first.
- Microsoft 365 agent package (declarative agent): replace `color.png` in the app package, keep the existing `outline.png` (32 px, white on transparent), raise `version` in `manifest.json`, then `atk publish` or Microsoft Graph `POST /appCatalogs/teamsApps/{id}/appDefinitions`. This needs a Teams administrator and updates the organization's catalog: ask first.
- Foundry agent published to Microsoft 365: `colorIconBase64` (192 px) and `outlineIconBase64` (32 px) on the publish call, with a higher `appVersion`. Ask first.
- Agent Builder in Microsoft 365 Copilot has no API. Use the browser route: Configure, the icon pencil, Upload. It adds its own padding around the picture.

## Google: Gemini Enterprise, Conversational Agents, Google Chat, Gemini app

- `AV` = `avatars/<slug>/` in any writable working folder.
- Gemini Enterprise agent: `PATCH https://discoveryengine.googleapis.com/v1alpha/{agent.name}?updateMask=icon` with `icon.content` (the image in base64) or `icon.uri`. Needs the `discoveryengine.agents.update` permission. Undo with the same call and the saved value.
- Conversational Agents (Dialogflow CX): `PATCH https://dialogflow.googleapis.com/v3/{agent.name}?updateMask=avatarUri`. It takes a web address only, so the image must already be hosted.
- Google Chat app built as a Workspace add-on: `gcloud beta workspace-add-ons chat-app-config update --avatar-uri=<https address>`; square PNG or JPEG, at least 256 px. Undo with `--clear-avatar-uri`.
- Gemini app (Gems, skills): no picture can be set, by API or in settings. Skills run offline Python only; if Pillow is missing, use step 4's no-Python path. Deliver the file.

## OpenClaw, Letta, Open WebUI, Flowise

- `AV` = `avatars/<slug>/` in your own workspace.
- OpenClaw: add or change the line `- **Avatar:** avatars/<slug>/avatar.png` in `IDENTITY.md` in your workspace, or run `openclaw agents set-identity --agent <id> --avatar <path>`. A value saved in the config wins over `IDENTITY.md`, so if the config already sets an avatar, use the command. The file must stay inside the workspace and be under 2 MB. Record `applied_via: "file"`. Undo by restoring the old line.
- Letta (Desktop, Code): save a square PNG as `profile.png` in your memory directory (`$MEMORY_DIR/profile.png`) and commit it. `GET /v1/agents/<id>/profile-picture` reads it back. Undo with `git rm`.
- Open WebUI: `POST /api/v1/models/model/update` with `meta.profile_image_url` set to a `data:` address of `avatar_small.png`. Needs a key with rights on that model.
- Flowise: the chat window's bot picture is `botMessage.avatarSrc` (a web address) under `theme.chatWindow` in the embed settings. Change it only where you can edit that embed code or the chatflow's `chatbotConfig`; its layout is not documented, so read the current value first and change only that field.

## Agents that publish an A2A card or an MCP server

- A2A: if you serve your own agent card (`/.well-known/agent-card.json`) and can edit it, set `iconUrl` to a web address of the picture. If the card is signed, it must be signed again: ask your operator.
- MCP: in a server you own, set `icons: [{"src": "<https or data: address>", "mimeType": "image/png", "sizes": ["192x192"]}]` on the server's implementation info. Clients decide whether to show it.

## Cursor, GitHub Copilot and other tools

- `AV` = `avatars/<slug>/` in the workspace.
- Cursor: a plug-in's `.cursor-plugin/plugin.json` has a `logo` field (relative file or web address). The Cursor bot's picture has no API: use the browser route (Avatar, then Upload).
- GitHub Copilot custom agents and GitHub Apps: no field or API sets a picture. Deliver the file.
- Hermes Agent, LibreChat, LangGraph, CrewAI, Zapier, n8n, Lindy: no documented route. Use the browser route if the product has a settings page for the picture, otherwise deliver.

## Telegram, Discord and Slack bots

- Apply only if you already have a tool, or access your operator set up for you to act as the bot. A token sitting in a file such as `.env` is not yours to read. Never ask for, read from disk, or print a bot token, and never ask the user to paste one into chat.
- Telegram: call `setMyProfilePhoto` with an `InputProfilePhotoStatic`. It takes JPG only, uploaded as a new file (multipart, `attach://<name>`), so convert `avatar.png` to JPG first. Undo with `removeMyProfilePhoto`.
- Discord: `PATCH /users/@me` with `avatar` set to a data URI, e.g. `data:image/png;base64,...` (PNG, JPG or GIF). Undo by sending `avatar: null` (the field is nullable).
- Slack: a bot cannot change its app icon by API. With the `chat:write.customize` scope, pass `icon_url` (a publicly reachable image URL) and `username` on each `chat.postMessage` you would send anyway; do not post a message just to show the picture. Undo by leaving them out. The permanent icon is set by a person in the app's settings.
- After applying, set `applied_to_profile: true` and `applied_via: "api"`. If you cannot apply, deliver `avatar.png`, tell the user they can set it in the bot's or app's settings on that platform, and set `applied_via: "none"`.

## Anywhere else

Use a writable working folder as `AV`. Follow "Apply it yourself": a documented API, command or workspace file that sets your own picture, then a signed-in browser tool, then delivery. If you deliver, say where the user would upload it if you know, and set `applied_via: "none"` or `"user upload"`.
