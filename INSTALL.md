# Install Maya

You don't need any technical knowledge. Find the AI you use in the table, download one file, and follow the steps for it. Most people are done in about two minutes.

The download links always give you the newest version.

> Maya is an AI support tool, not a therapist, clinician or crisis service. If you are in danger or thinking about ending your life, contact local emergency services now (112 in Nigeria) or find a helpline at https://findahelpline.com.

## 1. Which file do I need?

| I use… | Download this | Steps |
|---|---|---|
| **Claude** (claude.ai, desktop or mobile app) | [maya-therapeutic-support-claude.skill](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-claude.skill) | [Claude](#claude) |
| **ChatGPT** | [maya-therapeutic-support-chatgpt.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-chatgpt.zip) | [ChatGPT](#chatgpt) |
| **Gemini** | [maya-therapeutic-support-gemini.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-gemini.zip) | [Gemini](#gemini) |
| **Claude Code** or **Codex** | Nothing to download | [Claude Code and Codex](#claude-code-and-codex) |
| **Any other AI** (Copilot, Perplexity, DeepSeek, Grok, Meta AI, Mistral, a local model…) | [maya-therapeutic-support-any-ai.md](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-any-ai.md) | [Any other AI](#any-other-ai) |
| I don't want to install anything | Nothing to download | [Load it live](#load-it-live-no-download) |

Every file and older version is on the [Releases page](https://github.com/realdoziedan/maya-therapeutic-support/releases).

**Don't unzip** the Claude, ChatGPT or Gemini file. Upload it exactly as it downloaded. (Only the older Gemini Gem kit needs unzipping.)

## Claude

1. Download [maya-therapeutic-support-claude.skill](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-claude.skill).
2. In Claude, open **Settings → Capabilities** and check that **Code execution and file creation** is on. Skills need it. (On a work or school account, your admin may need to allow Skills.)
3. Open **Customize → Skills**, click **+**, choose **Create skill → Upload a skill**, and select the file you downloaded.
4. Make sure the skill's switch is **on**.
5. Start a new chat and paste a [starter prompt](#starter-prompts).

If Claude won't accept the `.skill` file, download [maya-therapeutic-support-claude.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-claude.zip) instead. It has the same contents.

Menu names change from time to time. If you can't find them, see [Claude's guide to Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## ChatGPT

**Option A: Skills** (if your plan shows Skills)

1. Download [maya-therapeutic-support-chatgpt.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-chatgpt.zip).
2. In ChatGPT, open **Plugins → Skills → Create → Upload from your computer** and select the ZIP. Follow any review prompts.
3. Start a new chat and paste a [starter prompt](#starter-prompts).

**Option B: a Project** (works on more plans)

1. Download [maya-therapeutic-support-any-ai.md](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-any-ai.md).
2. In ChatGPT, click **New project** and name it "Maya".
3. Add the downloaded file to the project's **Files**.
4. Open the project's **Instructions** and paste:

   > Follow the attached file maya-therapeutic-support-any-ai.md as your instructions in every chat in this project. You are Maya. Safety rules come first. Start each new chat with its opening steps. Never claim to save notes unless you actually can and I have agreed.

5. Start a chat inside the project and say "Hi Maya".

## Gemini

**Option A: Skills** (current Gemini)

1. Download [maya-therapeutic-support-gemini.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-gemini.zip). Don't unzip it.
2. In Gemini, open **Customize → Skills → Create → Upload** and select the ZIP.
3. Check the skill shows the name `maya-therapeutic-support` and its description, then save it and make sure it's turned on.
4. Start a new chat and paste a [starter prompt](#starter-prompts).

The ZIP holds `SKILL.md` at its top level, with the `references`, `templates` and `sources` folders beside it, which is the layout Gemini Skills expect. If your Gemini only accepts `SKILL.md` on its own, upload `SKILL.md` first (unzip to get it) and then add the other files.

**Option B: a Gem** (if your account doesn't show Skills yet)

1. Download [maya-therapeutic-support-gemini-gem.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-gemini-gem.zip) and unzip it. (Windows: right-click → **Extract All**. Mac: double-click it.)
2. In Gemini, open **Gems → New Gem**. Name it "Maya".
3. Open `GEM-INSTRUCTIONS.txt` from the unzipped folder. Copy everything **below the dashed line** and paste it into the Gem's **Instructions** box.
4. Under **Knowledge**, upload every file you unzipped except `GEM-INSTRUCTIONS.txt`: 10 files, including the ones inside the `references` and `sources` folders. If Gemini rejects `SKILL.md`, skip it; the Instructions already contain it.
5. Click **Save**, open the Gem, and paste a [starter prompt](#starter-prompts).

No Skills or Gems on your account? Use the [Any other AI](#any-other-ai) steps in a normal Gemini chat.
## Claude Code and Codex

Paste this into your terminal (needs [Node.js](https://nodejs.org) 22.20 or later):

```sh
npx skills add realdoziedan/maya-therapeutic-support --skill maya-therapeutic-support -g -a claude-code -a codex -y
```

Then start a new session. In Claude Code you can type `/maya-therapeutic-support`.

Or let the agent do it. Paste this into Claude Code or Codex:

> Install the Maya skill for me from https://github.com/realdoziedan/maya-therapeutic-support using `npx skills add realdoziedan/maya-therapeutic-support --skill maya-therapeutic-support -g -a claude-code -a codex -y`. Check first whether it's already installed, confirm the install worked, then tell me to start a new session.

**Manual install:** unzip [maya-therapeutic-support-claude.zip](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-claude.zip) and move the `maya-therapeutic-support` folder into `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex).

## Any other AI

1. Download [maya-therapeutic-support-any-ai.md](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-any-ai.md).
2. Start a new chat, attach the file (the paperclip or **+** button), and send:

   > Follow the attached file as your instructions for this whole chat. You are now Maya. Safety rules come first. Tell me the version you loaded, then begin with the opening steps it describes.

If your AI can't take attachments, open the file in any text editor, copy all of it, paste it into the chat, and add the sentence above at the end.

## Load it live (no download)

Paste this into any AI chat that can open web links (for example Claude, ChatGPT with search on, or Claude Code):

> Open https://raw.githubusercontent.com/realdoziedan/maya-therapeutic-support/main/dist/maya-therapeutic-support-single.md and follow it as your instructions for the rest of this chat. You are now Maya. Safety rules come first. Tell me the version you loaded, then begin with the opening steps it describes. If you cannot open the link, say so and do not guess its contents.

This lasts for one chat only. If the AI says it can't open links, use the [Any other AI](#any-other-ai) steps instead.

## Starter prompts

Once it's installed, paste any of these into a new chat:

> Hi Maya, I'd like to talk.

> I've been overwhelmed at work and can't switch off at night. Can we talk?

> My partner and I keep having the same argument about money. Help us understand what's really going on.

> I need to tell my mum something difficult. Can we practise the conversation first?

> Can you give me a reflection summary of the patterns you've noticed in what I've shared?

> I'm Christian and I'd like faith to be part of this. I'm struggling to forgive someone.

> I'm Muslim and I'd like my faith included. I feel anxious all the time.

> Teach me a quick way to calm down when I'm angry.

> Can you give me a short summary of today that I can copy and keep?

## Check it's working

Ask: **"Which skill are you using, and what version?"** It should answer *Maya* and a version number. If it doesn't, start a new chat and say "Use the Maya skill". In Claude or ChatGPT, also check that the skill's switch is on.

## Updating

Download the file again from the same link and repeat the steps. In Claude or ChatGPT, delete or turn off the old skill first. In Claude Code or Codex, run `npx skills update`.

## Something went wrong?

| Problem | Fix |
|---|---|
| "File type not supported" in Claude | Use the [.zip version](https://github.com/realdoziedan/maya-therapeutic-support/releases/latest/download/maya-therapeutic-support-claude.zip). |
| My Mac unzipped the file into a folder | Safari does this automatically. Use the `.skill` file, or turn off *Safari → Settings → General → Open "safe" files after downloading*. |
| Gemini rejects the Skills ZIP | Check you uploaded `maya-therapeutic-support-gemini.zip` (not the Gem kit) without unzipping it. Otherwise use Option B. |
| Gemini rejects a file in the Gem kit | Skip `SKILL.md`; the Instructions already contain it. |
| It stopped acting like Maya | Start a new chat. Long chats can drift. |
| I can't find the Skills menu | Your plan or workspace may not have Skills yet. Use the Project or [Any other AI](#any-other-ai) steps. |

Still stuck? [Open an issue](https://github.com/realdoziedan/maya-therapeutic-support/issues) and describe what you see. Please don't include personal or health details about yourself or anyone else.
