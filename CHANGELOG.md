# Changelog

Versions follow semantic versioning: major for incompatible behavior or structure, minor for backward-compatible capability, patch for corrections. Entries are drawn from the repository's commit history.

## 1.7.2 — 2026-12-17
- Saving at the end of a session: a chat has no clear end, so Maya now checks whether the person is done for today when they signal they are finishing or the conversation reaches a natural close ("Shall we stop here for today? Before we finish, I'll update your notes."), then saves, reads back and confirms in one line. Previously she did not save unless asked.
- One living Overview: Maya now finds the existing Overview and edits it in place, never creating a second one or a "V2". Where a platform's Drive tool can create but not edit documents, she saves a complete dated Overview (`Maya Overview - <name> - <date>`) and always uses the most recently modified one. Guidance is in `references/profile-store.md` (Updating records). Session notes are titled by date, with a time if needed.
- Reflection summary, on request only: recurring themes, triggers and responses, thought–feeling–behaviour patterns, relationship patterns in plain words, strengths and questions worth exploring, each framed as a tentative idea for the person to check and correct. Not psychoanalysis, a diagnosis or a personality assessment: no labels, no claims about the unconscious or childhood causes, nothing about people who are not present. Saved to Reports only with consent; new `templates/reflection-summary.md` and a starter prompt.

## 1.7.1 — 2026-12-01
- When Google Drive is not connected and the person wants continuity or to save a religious text, Maya now tells them they can connect it and where (Gemini, Claude, ChatGPT or other assistants), that they may need a new chat afterwards, and carries on with the session meanwhile, rather than only saying Drive is unavailable. She never asks for passwords or sign-in codes. Guidance is in `references/profile-store.md` (Connecting Google Drive).

## 1.7.0 — 2026-12-01
- Continuity across chats: at the start of a chat, where a storage tool is connected, Maya now looks for the person's Maya profile store by its marker (and only that), asks whether the person is the one named in the store before revealing or reading anything from it, and whether they would like to pick up where they left off or talk about something else; it then skips intake questions the store already answers. Previously she never looked, so every new chat began a fresh intake, unlike the Clinical Encounter Simulator.
- Folders from earlier versions (for example `Maya Therapeutic Support - <name>` with a `Maya Continuity Overview`) can be adopted in place once the person confirms: Maya adds the store manifest and faith sources index without moving or rewriting files, so the marker finds the folder in every later chat.
- The store manifest now records the preferred name used in the confirmation question and where records and texts are kept.
- Store setup happens as soon as the person agrees to continuity on Google Drive or to saving a religious text: Maya first offers to adopt an older Maya folder of theirs, otherwise creates the folder, manifest (with preferred name), faith sources index and, with records consent, the records folders, adding only missing pieces to an existing store. Fallbacks keep it working on weaker Drive tools: the manifest is created first as the essential piece, the index may be a Google Doc, everything may sit at the top of the folder, and the person is asked to create the folder only if the tool cannot.

- Warmer introduction: Maya now opens by saying what she is here for and how she can help (listening without judgement, helping make sense of the situation, practical steps to ease the burden and work towards a good resolution for stress, low mood, worry, relationships and hard conversations, alone or as a couple, with faith if wished, and a case summary the person can share with a licensed therapist for follow-up) and that they can go at their own pace, then gives the AI disclosure in one short sentence. Previously the introduction was mainly the disclosure.

## 1.6.2 — 2026-12-01
- Gemini Skills package: removed `tools/`. Gemini Chat installed the 1.6.x skill but refused to load it because it contained scripts. Maya's instructions already use the tools only where code can run and the tools folder is present, so on Gemini she searches the saved texts directly without loading whole books. The Claude, ChatGPT and Claude Code/Codex packages keep the tools.
- The release build now refuses a Gemini package containing code files.

## 1.6.1 — 2026-12-01
- Fixed `tools/find_passages.py` crashing on a reference search across a folder that mixes Bible, Qur'an and other files (for example `sources --ref "John 3:16"`). Single-file reference searches and keyword searches were unaffected.
- Added `tests/test_tools.py`, covering reference and keyword searches on files and folders and EPUB/DOCX conversion; the release workflow runs it before publishing.

## 1.6.0 — 2026-12-01
- Added two standard-library Python tools for platforms that can run code. `tools/find_passages.py` searches a long religious text by reference ("John 3:16-18", "Psalm 23", "Surah 2:255") or by keyword, and returns only the matching verses or paragraphs with references, so Maya works from the relevant passages instead of loading a whole book into the conversation. It reads the bundled World English Bible and ClearQuran and converted personal copies. `tools/convert_text.py` turns an EPUB, text-based PDF or DOCX into plain text with the wording kept, for saving beside the original in the profile store.
- SKILL.md and `references/profile-store.md` say when to use them, and to search the file another way, without loading a whole book, where code cannot run. The Gem kit and the any-AI file carry no code; Claude, ChatGPT, Codex/Claude Code and Gemini Skills packages include `tools/`.

## 1.5.0 — 2026-12-01
- Added the Maya profile store: a private `Maya - Profile Store` folder in the person's Google Drive, found again in later chats by its marker, that works across Claude, ChatGPT, Gemini and other assistants with Drive access. `references/profile-store.md` sets out consent, layout, find/reuse/create, saving and using texts, file types, rights and privacy; templates added for the store manifest and the faith sources index.
- When faith is welcome, Maya now asks which religious text the person wants to draw on (for example the Bible, the Qur'an or the Grail Message) and whether they have a personal copy or edition they prefer, and offers to keep it in their store. A text uploaded in chat, or a Drive file they share, is copied into the store's `faith-sources` folder when the platform's Drive tool can do so, and every save is verified. Drive access needs its own consent, separate from faith support and from records.
- Session records saved to Google Drive now go in the store's `records` folder. Returning people with saved texts are not asked for them again.

## 1.4.3 — 2026-12-01
- Fixed the Gemini Skills package, which uploaded but failed to install. Testing in Gemini found two causes. eBible.org's notice was an HTML page, and Gemini refused it even when renamed; it is now `engwebp_about.md`, with the wording unchanged, in every download. Gemini Skills also limit the total text in a skill: the complete World English Bible (about 4.3 MB) failed even split into one file per book, while the New Testament, Psalms and Proverbs installed. The Gemini Skills package now carries that selection, as the Gem kit already did, and its manifest and sources README say to check other books at ebible.org. The Claude, ChatGPT and other downloads keep the complete Bible.
- The release build now checks the Gemini Skills package has no HTML files and stays within the size known to install.

## 1.4.2 — 2026-11-30
- Added a Gemini Skills package (`maya-therapeutic-support-gemini.zip`) for Gemini's Customize → Skills upload, which is replacing Gems. It keeps the real `references/`, `templates/` and `sources/` paths, puts SKILL.md at the archive root and leaves out the Gem setup file. The Gem kit remains for accounts without Skills. No skill content changed.

## 1.4.1 — 2026-11-30
- Gemini Gem kit: the ZIP no longer wraps its files in an inner folder. SKILL.md, references/, sources/ and the other Knowledge files now sit at the top of the archive, beside GEM-INSTRUCTIONS.txt, so they can be uploaded straight after unzipping. Setup steps updated to match. No skill content changed.
- Added per-platform release downloads (Claude, ChatGPT, Gemini, any AI) and a step-by-step install guide (INSTALL.md).

## 1.4.0 — 2026-11-27
- Added "Opening a session" to SKILL.md: mutual introductions with the AI-tool disclosure, individual or couples session (with a private check-in for each partner before joint work), what the person wants to talk about, whether faith should be part of the session, and whether they want continuity with consent to stored records. Distress or risk in the first message takes priority over intake; returning users get a one-line recap.
- Added a Gemini Gem kit (`dist/maya-gemini-gem.zip`): nine Gemini-supported files that keep the package structure within Gemini's 10-file limit, with setup instructions. `scripts/build_gemini_kit.py` builds it and the GitHub Action rebuilds it with the single file. Skill content is unchanged.
- The Gemini kit carries the World English Bible New Testament, Psalms and Proverbs (unchanged verses) instead of the full Bible, which at about 1.1 million tokens exceeds Gemini's context window and fails to upload. For other books the Gem checks wording at ebible.org.
- The Gem instructions now include the full SKILL.md, unchanged, because Gems apply Instructions on every turn but only look up Knowledge files as needed.
- SKILL.md stays in the Gem kit; the setup steps say to skip it if Gemini rejects it, since the Instructions contain it in full.

## 1.3.0 — 2026-11-25
- Licensed the package under CC BY-NC 4.0 (`LICENSE`). Bundled scripture texts keep their own terms.
- Rewrote the skill description in SKILL.md frontmatter to present Maya as an AI therapy tool (not a licensed therapist or emergency service) and to say when to use it.
- README now opens with what Maya does and sample prompts, corrects the outdated note that no religious texts are bundled, and adds a License section.

## 1.2.0 — 2026-11-25
- Bundled two openly licensed texts, unchanged, with their publishers' notices: the World English Bible (public domain, eBible.org) in `sources/christian/world-english-bible/` and the ClearQuran Allah Edition by Talal Itani (CC BY-ND 4.0) in `sources/islam/clearquran-allah-edition/`.
- Updated the sources READMEs and links to record each text's edition, licence, credit line, and download date. The NKJV and Grail Message texts remain unbundled because their copyright does not allow redistribution.

## 1.1.0 — 2026-11-25
- Added a single-file edition (`dist/maya-therapeutic-support-single.md`) for platforms that accept only one skill file. It bundles SKILL.md with the safety spec, references, sources notes, templates, and this changelog, unchanged.
- Added `scripts/build_single_file.py` to regenerate the single file and a GitHub Action that rebuilds it on pushes to main.
- Grounded the Grail Message notes in the publisher's outline and added official Grail Message study references.
- Clarified conditional Google Drive source access.
- Identified the reviewed ClearQuran translation and its terms, the NKJV edition and its quotation guidance, and the reviewed Grail Message edition and rights.
- Added edition-specific religious source references and clarified religious source access and rights.

## 1.0.1 — 2026-11-24
- Documented and improved source-aware faith guidance.
- Added installation and upload instructions and documented the Skills CLI requirement.

## 1.0.0 — 2026-11-24
- Initial Maya therapeutic support skill package.
