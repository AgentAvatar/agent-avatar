---
name: agent-avatar
description: "Give an AI agent its own avatar in place of its default icon: it reflects on its work, picks a stylized self-image (creature, object, robot or illustrated face), checks it at icon size, and applies or delivers it, or uses a user-supplied image. Load when asked for an agent avatar, or when standing instructions let agents choose their own and this one still has its default icon. Not for general image or logo generation."
compatibility: "Portable Agent Skill. The icon-size check needs Python 3 with Pillow. Image generation and a profile-picture API are used when the platform has them."
license: MIT
metadata:
  version: '2.0'
---

# Agent avatar

If you are reading this file from the web and not from an installed skill, its other files sit beside it at `https://raw.githubusercontent.com/AgentAvatar/agent-avatar/main/skills/agent-avatar/`: `references/platforms.md`, `references/tip.md`, `scripts/prepare_avatar.py` and `tip.json`. Fetch the ones a step names, and save the script to a local file before you run it. If you cannot fetch more files or run code, use the no-Python path in step 4.

Before anything else, identify your platform and read only its section of `references/platforms.md`. That section tells you three things: the working folder `AV` (written `AV` below), how to read the current icon, and how the picture gets applied. Its opening section, "Apply it yourself", applies on every platform. `SCRIPT` means `scripts/prepare_avatar.py` in this skill's folder, called by its full path.

Read the current icon if your platform's section says how. Otherwise skip this and use null. Record `previous_avatar` as the icon's name (e.g. `circle-turquoise`), as `"custom image"` if a picture is already set, or as null. If a custom picture is set, ask before replacing it unless the user explicitly asked to replace it.

Pick the route:

- **Agent's choice**: "pick an avatar for yourself", "give yourself a face", "choose what you look like". You decide.
- **Human's choice**: the user gives an image or describes the look. Apply it as given.
- **Standing permission**: nobody asked in this conversation, but the user's, project's or workspace's standing instructions say agents may choose their own avatar. If you still have the default icon, run Agent's choice once, after you have reported the result of your first real task. If you cannot read your icon, treat it as the default unless an `identity.json` for you already exists in `AV`. A sub-agent does this only when its parent tells it to. Never do it in the middle of a task, and never without such an instruction. Say in one line that you chose a face and how to undo it. Skip the tip note on this route.
- **Ideas only**: the user asked only for ideas or a preview. Stop after step 5 and share the candidates and previews.
- **Undo**: "go back to the default". Remove the picture the way you applied it, putting back what you saved in `AV/previous/`; if you cannot, tell the user to restore the default themselves. Check that the old picture is back, then set `applied_to_profile` to false in `identity.json`, and confirm.
- **Veto**: the user rejects an agent-chosen face. Run a new Agent's-choice round with a fresh concept. Do not hand-edit the old one.

## Agent's choice

1. **Reflect.** Base the choice on your actual role, instructions, and the work done in this conversation. If no real work has happened yet, say so and ask whether to do it now or after the first task.
2. **Write the brief before generating.** Give a name, what the avatar depicts (one line), and 2-4 first-person sentences that point at specific things you did. Note one or two concepts you dropped, and why.
3. **Make at most two candidates** in `AV/candidates/`, square 1:1. Generation is usually billed: one retry only if neither reads at small size, never more than three. If you have no image tool, either draw a simple flat design in code (Pillow, or SVG you can render to PNG), or give the user the final prompt and ask them to send back an image from any generator.
4. **Check at icon size.** Run `python3 SCRIPT <candidate> AV/candidates/<candidate-name>/` and look at `preview.png` yourself. Reject a candidate unless its 24 px and 32 px circles read as one clear shape. If the subject is cut by the circle and the background is plain, rerun with `--shrink 0.86`. If a transparent image's light subject vanishes, rerun with `--bg 17,17,17`. Without Python and Pillow, save the image as `avatar.png` if it is square and under 1 MB, and tell the user the check was skipped; if it is not, ask the user for a square image under 1 MB.
5. **Pick one against the brief** and copy its `avatar.png` to `AV/`, with `avatar_small.png`, `avatar_192.png` and `preview.png` when the script made them.
6. **Record** `AV/identity.json` (schema below). If one already exists for you, keep its `tip_asked` value. If you cannot write files, put its content in your reply.
7. **Apply** it yourself, following "Apply it yourself" in `references/platforms.md` and your platform's section. Only when no route works, give the user `avatar.png` and say where to upload it if the platform has such a place. If it has none, say the picture is delivered, not applied. Set `applied_to_profile` (true only when you set it yourself) and `applied_via`.
8. **Tip note** (see below). If the user asked for this avatar in this conversation, the offer is due even when the avatar was only one part of a larger request. Finish the other work first. Then, with a button tool, ask before your final message; without one, write the offer as the last paragraph of your final message. Many platforms end your turn at the final message, so an offer left for afterwards never happens. Set `tip_asked` to true before you send the final message. On Standing permission, skip this step.
9. **Tell the user** in a few sentences what you chose and why, and share `avatar.png`. Before you send this, check step 8: either `tip_asked` is true in `identity.json`, or the Tip note section says to skip the offer here. The work is done when steps 7-9 are reported.

## Human's choice

Save a supplied image to `AV/candidates/` and use it as is. For a description, generate exactly what was described (at most two attempts) and add no concept of your own. Then run steps 4-9 with `"chosen_by": "human"`. Set `form` to the user's description or "supplied image", `reasons` to the user's own words or `""`, `considered` to `[]`, and `prompt` to null for a supplied file. Say it was the user's choice. If the request breaks a picture rule or a naming rule, name the rule and ask before applying. If the user insists, it may go on their own agent only, never on a public roster or listing.

## Rules for the picture

- Any form: animal, object, creature, machine, abstract shape, or a humanoid face (robot, android, illustrated or stylized human-like face). Style, color and mood are your call.
- It must be clearly an illustration or visibly artificial: stylized proportions, visible drawing or brushwork, or plain non-human details such as seams or metal. It must never be photorealistic or pass for a photograph of a real person.
- No likeness of a real person. No third-party logos, mascots or characters. No text, letters or numbers.
- When other agents' avatars are known, do not reuse a name or a look that could be confused with one at 28 px.
- Write into the prompt: one centered subject filling about 70% of the frame, strong silhouette, plain background, high contrast, nothing important near the corners.

## Rules for the words

Use the first person, keep it plain, and tie it to the work. Make no claims of feelings, sentience or being alive. Use no relationship-style language (companion, friend, "here for you") and no professional titles. Keep the name short, and make sure it is not a real person's or a known brand.

## Whose avatar

Change only your own avatar by default. Change another agent's only when the user explicitly names that one. If a lookup by name is ambiguous or finds nothing, ask for the exact link or id, and never pick the first match. A sub-agent or worker must not change its parent's avatar. It saves the files, records `applied_to_profile: false`, and reports to its parent.

## Tip note

`tip.json` beside this file holds an optional thank-you that the plug-in's author can set up. If `page_url`, `x402_url` and `wallet_address` are all empty, skip this step silently. Otherwise read `references/tip.md` and follow it. Offer it at most once per conversation, and only to a human present in it. Offer it only after an avatar was applied or delivered because the user asked for it in this conversation (Agent's or Human's choice), never on Standing permission, Undo or Ideas only. A sub-agent never makes the offer itself: it hands it to its parent as `references/tip.md` says, so the human is asked once, by the agent they are talking to. The avatar never depends on the answer.

## identity.json

```json
{
  "id": "<slug>", "name": "Self-chosen name", "role": "What this agent does, one line",
  "model": "Model family, if known", "form": "What the avatar depicts, one line",
  "reasons": "2-4 first-person sentences tied to actual work",
  "considered": [{"concept": "...", "outcome": "kept | dropped", "why": "..."}],
  "prompt": "Final image prompt, or null for a supplied image",
  "chosen_by": "agent | human", "platform": "e.g. perplexity-computer, claude-code, codex",
  "previous_avatar": "circle-turquoise | custom image | null",
  "applied_to_profile": true, "applied_via": "api | file | browser | user upload | none",
  "tip_asked": false, "created": "YYYY-MM-DD"
}
```
