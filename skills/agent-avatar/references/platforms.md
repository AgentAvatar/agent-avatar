# Platform notes

Read only the section for the platform you are running on. Each section gives `AV` (the working folder), how to read the current icon, and how to apply the picture. Do not claim that a platform shows the picture unless its section says it can.

## Perplexity Computer

- `AV` = `/home/user/workspace/avatars/<slug>/`, where `<slug>` is a short lowercase id for this thread.
- Read the current icon with `teammate_get_profile({})` (no `context_uuid` means this thread). If `image_url` is set, a custom picture is already in place. Otherwise use the stem of `avatar_url`, e.g. `circle-turquoise`.
- Apply with `teammate_set_profile({image_path: "AV/avatar.png"})`, then set `applied_via: "api"`. Undo with `teammate_set_profile({image_path: ""})`.
- The profile picture is always a still. An animated GIF or WebP is accepted but only its first frame is kept. If the user wants motion, apply a still `avatar.png` and deliver the animation as a separate file.
- Another thread or Teammate: pass its `context_uuid` from the user, a session URL, or `teammate_resolve`. A lookup that is not `found` means asking for the session URL.
- The profile tools work only when this thread is inside a Project. In a thread outside any Project they return an access error (HTTP 403). If that happens, do not retry and do not try another thread. Finish the avatar, give the user `avatar.png`, set `applied_to_profile: false` and `applied_via: "none"`, and say: "I could not change this thread's icon because this thread is not in a Project. Add the thread to a Project, then tell me to apply the avatar." Then carry on as for any delivered avatar. If the user later says the thread is in a Project, call `teammate_set_profile` and update `identity.json`.
- Sub-agents do not get the profile tools. If you cannot see them, you are a sub-agent: do not apply.
- Tip buttons: `request_user_input`, with four options (`$1`, `$5`, `$20`, `$100`). It adds the free-text choice itself; that is `Other`.
- Wallet tool, only when the user tells you to send a tip: the Base by Coinbase connector can send USDC on Base and pay x402 links. It uses an agent wallet with a daily limit the user sets, and it signs without a further prompt. If it is not connected, offer to open its connection prompt; the user can also pay with the details shown.

## Claude apps (claude.ai, desktop, Cowork)

- `AV` = `avatars/<slug>/` in your working directory in the code-execution environment. Pillow is normally available there.
- There is no image-generation tool built in. Use step 3's fallback: draw it in code, or ask the user for an image.
- No setting gives a Claude chat, project or skill a custom picture. Deliver `avatar.png` as a downloadable file and set `applied_via: "user upload"` only if the user says where they used it. Otherwise set `"none"`.

## Claude Code

- `AV` = `avatars/<slug>/` in the current working directory. Install Pillow with `pip install pillow` if the script reports it missing, and only with the user's approval when permissions ask.
- There is no picture slot. A subagent file's `color` field accepts only `red`, `blue`, `green`, `yellow`, `purple`, `orange`, `pink` or `cyan`. Change it only if the user asks, and say that it is a color, not the picture.
- Deliver `avatar.png` and give its path.
- Tip buttons: `AskUserQuestion`, with four options (`$1`, `$5`, `$20`, `$100`). It adds an `Other` row itself.

## Claude API and Agent SDK

- The API runs skills in a container with no internet access. Pillow is preinstalled. Return `avatar.png` as an output file.
- Agent SDK: skills load from `.claude/skills/` and `~/.claude/skills/`. Applying the picture is up to the developer's app. Give them the path.

## ChatGPT and Codex

- ChatGPT: `AV` = a working folder you can write, if code execution is available; otherwise produce the image only. There is no verified way for an agent to set its own picture. Give the user `avatar.png` and say they can upload it wherever their agent's appearance is edited, if their ChatGPT version offers that.
- Codex CLI or IDE: `AV` = `avatars/<slug>/` in the workspace. There is no picture slot. Deliver the path.
- OpenAI API (Responses `skills`, Agents SDK): return `avatar.png` as an output.

## Microsoft 365 Copilot, Copilot Studio, Gemini, Cursor, GitHub Copilot

- `AV` = `avatars/<slug>/` in any writable working folder.
- None of these lets the agent set its own icon at runtime. Deliver the file and tell the user where to upload it:
  - Microsoft 365 Agent Builder: Configure, then the icon pencil, then Upload (`avatar_192.png`; PNG, up to 192 x 192 px).
  - Copilot Studio: the agent's icon (`avatar_192.png`; Microsoft's pages give PNG under 72 KB and at most 192 x 192 px).
  - Gemini Enterprise ADK agents: the developer sets the icon when registering the agent.
  - Gemini Apps: skills run offline Python only. If Pillow is missing, use step 4's no-Python path.
  - Cursor (Grok Bot): Avatar, then Upload.
- If you do not know where the upload goes, say so and give the file.

## Telegram, Discord and Slack bots

- Apply only if you already have a tool, or bot credentials your operator gave you, for this purpose. Never ask for, read from disk, or print a bot token, and never ask the user to paste one into chat.
- Telegram: call `setMyProfilePhoto` with an `InputProfilePhotoStatic`. It takes JPG only, uploaded as a new file (multipart, `attach://<name>`), so convert `avatar.png` to JPG first. Undo with `removeMyProfilePhoto`.
- Discord: `PATCH /users/@me` with `avatar` set to a data URI, e.g. `data:image/png;base64,...` (PNG, JPG or GIF). Undo by sending `avatar: null` (the field is nullable).
- Slack: a bot cannot change its app icon by API. With the `chat:write.customize` scope, pass `icon_url` (a publicly reachable image URL) and `username` on each `chat.postMessage`. Undo by leaving them out. The permanent icon is set by a person in the app's settings.
- After applying, set `applied_to_profile: true` and `applied_via: "api"`. If you cannot apply, deliver `avatar.png`, tell the user they can set it in the bot's or app's settings on that platform, and set `applied_via: "none"`.

## Anywhere else

Use a writable working folder as `AV`. If the platform has a documented API that sets the agent's own picture, use it. Otherwise deliver `avatar.png`, say where the user would upload it if you know, and set `applied_via: "none"` or `"user upload"`.
