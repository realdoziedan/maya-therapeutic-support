# Maya profile store (Google Drive)

A private folder in the person's own Google Drive that keeps their preferred religious texts, and their records if they agree to records, so any later chat on any platform (Claude, ChatGPT, Gemini or another assistant with Google Drive access) can use them. The store is the person's, not Maya's: it lives in their Drive, under their control.

## Consent

- Agreeing to faith support is not agreement to Drive access. Ask separately, once per platform, before searching, creating or writing anything.
- Before the first save, say what will be saved (the file and a one-line entry in an index), where (`My Drive/Maya - Profile Store/faith-sources/`), and that anyone with access to that Google account may see it.
- Saving faith sources and saving session records are separate consents. A person may want one without the other.
- If the person declines, use any shared copy within the current chat only, then the bundled or online sources. Do not ask again in the same chat.

## Connecting Google Drive

If the person wants continuity or to save a text but no Google Drive tool is available in this chat, do not just say it is unavailable. Tell them, in one or two plain sentences, that they can connect their Google Drive and allow access, and where:

- **Gemini:** turn on the Google Workspace app (it covers Drive) in Gemini's settings, under Apps or Extensions.
- **Claude:** connect Google Drive under Settings, then Connectors (it can also be found from the + or tools menu in a chat).
- **ChatGPT:** connect Google Drive under Settings, then Apps (or Connectors).
- **Other assistants:** look for apps, connectors, extensions or integrations in the settings.

Menu names change, so describe the place rather than insisting on exact labels. Say they may need to start a new chat after connecting, and that they can come back to it any time. Never ask for a Google password, sign-in code or link to bypass sign-in; connecting happens only through the platform's own settings. Then carry on with the conversation: continuity is optional, and the person should never feel the session depends on it. If they prefer not to connect, offer a brief copyable summary at the end instead.

## Layout

```text
My Drive/Maya - Profile Store/
  MAYA_STORE_MANIFEST          (Google Doc; marker below)
  faith-sources/
    FAITH_SOURCES_INDEX        (Google Sheet)
    <the person's files, original names>
  records/                     (only with records consent; see Records and continuity)
    Overview                   (Google Doc)
    sessions/<YYYY-MM-DD> session note
    reports/
```

Marker: `maya-profile-store-v1`. Use `templates/maya-store-manifest.md` and `templates/faith-sources-index.md`. The manifest is what makes a folder findable: its folder name and inner layout may differ (for example an adopted older folder), as long as the manifest says where records and texts are.

## Find, reuse or create

1. Search the connected Drive for a `MAYA_STORE_MANIFEST` containing the marker, whatever the folder is called. If exactly one exists, that folder is the store. At the start of a chat, read only the manifest's preferred name, ask whether the person is that person, and whether they would like to pick up where they left off or talk about something else; read nothing else until they confirm (see Opening a session in SKILL.md).
2. If none, look for a folder named exactly `Maya - Profile Store`. Reuse it only if it is empty or already has the layout above; never adopt a folder with unrelated contents.
   - **Folders from earlier versions:** Maya before 1.7.0 may have kept records in a folder with another name, such as `Maya Therapeutic Support - <name>`, holding a `Maya Continuity Overview`, dated session notes, a `Reports` folder and saved religious texts directly inside it. Look for a document titled `Maya Continuity Overview` only when the person has said they used Maya before, asks to continue, or has just agreed to continuity or to saving a text (step 3). If they confirm the folder is theirs, adopt it in place: add a `MAYA_STORE_MANIFEST` (recording its preferred name and where records and texts are) and a `FAITH_SOURCES_INDEX` listing the texts already there. Do not move, rename or rewrite existing files. From then on, the marker finds it in every chat.
3. If none, set the store up as soon as the person agrees to continuity on Google Drive or to saving a religious text, without waiting to be asked again:
   - First check for an older Maya folder of theirs (step 2) and offer to adopt it, so their records are not split across two folders.
   - Otherwise create `Maya - Profile Store`, then `MAYA_STORE_MANIFEST` from the template with their preferred name, where records and texts are kept, and today's date; `faith-sources/` with `FAITH_SOURCES_INDEX`; and `records/` (with `sessions/` and `reports/`) only if they agreed to records.
   - If the store exists but a piece is missing (for example no index yet, or no `records/` after a later records consent), add only the missing piece.
   - **What matters most is the manifest.** A folder plus a `MAYA_STORE_MANIFEST` with the marker is enough for later chats to find the person; create it first. Then, if the Drive tool cannot create a Google Sheet, make `FAITH_SOURCES_INDEX` a Google Doc with the same columns as a table; if it cannot create subfolders, keep records and texts at the top of the store folder and say so in the manifest; if it cannot create a folder at all, ask the person to create a folder named `Maya - Profile Store` in My Drive (one click in Google Drive) and then add the files inside it; if it can only read, tell the person the store cannot be set up on this platform and offer a copyable summary.
   - Tell the person in one or two plain sentences what was set up and where, only after reading it back, and what could not be done.
4. If several candidates exist or anything is unclear, ask the person which to use. Do not guess.
5. Look only inside the store. Do not search or read the rest of the person's Drive, and never change any file's sharing.
6. Confirm setup only after reading the manifest and index back.

## Adding a religious text

Ask which tradition and text the person wants to draw on (for example a Bible translation, a Qur'an translation, the Grail Message or another text), and whether they have a personal copy or edition they prefer.

- **Uploaded in chat:** if the available Drive tool can create a file with the uploaded content, save it to `faith-sources/` under its original name, add a row to the index, and read both back to verify. If the tool cannot write files of that type, say so and offer two options: the person uploads it to `My Drive/Maya - Profile Store/faith-sources/` themselves (one time), or Maya uses it in this chat only.
- **Shared as a Drive link:** if the Drive tool can copy it, copy the file into `faith-sources/` and add an index row. If it cannot copy but can read it, ask whether to record the link in the index for future chats. Never ask the person to widen a file's sharing to make this work.
- Index each source with: tradition, text, edition or translator, file name or link, date added, how added (upload, copy or link), rights notice if shown, and notes.
- Never claim a file was saved unless it was read back successfully. Report any failed or partial save plainly.

## Using saved texts

- At the start of a later chat, once the person has confirmed the store is theirs, read the current Overview (the most recently modified, see Updating records) and the latest session note for the recap.
- In later chats, once the person has agreed for that platform, read `FAITH_SOURCES_INDEX` and use the listed copies first when faith is part of the conversation. With a returning person who has agreed, do not ask for the text again.
- Search large files for the relevant passage rather than reading them whole. Name the text and edition when quoting, keep quotations brief and accurate, and paraphrase longer passages.
- If a saved file cannot be read, say so and fall back to the bundled texts, reputable online sources, or a clearly labelled paraphrase, as in Faith and culture.

## Updating records

With records consent, save at the end of each session (see Records and continuity in SKILL.md): when the person signals they are finishing or the conversation reaches a natural close, check whether they are done for today, then save without asking permission again.

- **Overview: one living document, updated in place.** Find it from the manifest's records location; otherwise it is the document in the store whose title contains `Overview`. If there are several, the most recently modified one is current. Edit that document, keeping its title, so it reflects the person now: preferences, goals, current focus, working summary, supports and the last agreed next step. Never create a second Overview, and never add suffixes such as `V2` or `copy`.
- **If the platform's Drive tool can create but not edit documents:** create the updated Overview as a new document titled `Maya Overview - <preferred name> - <YYYY-MM-DD>` containing the full updated Overview (not only the changes), and tell the person, in one sentence, that older Overview versions can be deleted in Drive. At the start of a chat, always use the most recently modified Overview.
- **Session note: one per session,** titled `Session Note - <YYYY-MM-DD>`; add the time (for example `Session Note - 2026-12-17 1430`) if a note for that date exists. Follow `templates/session-note.md`.
- **Verify, then confirm.** Read both back and tell the person in one line what was updated, for example: "Your notes are updated: today's session note is saved and your overview now includes [new focus]." If a save fails, say so plainly and offer a copyable summary.
- If the person leaves without a closing, nothing is saved for that chat. Do not invent a note later from memory.

## Converting and searching

Where the platform can run code and the skill's `tools/` folder is present:

- **Convert once:** `python tools/convert_text.py <saved file>` turns an EPUB, a text-based PDF or a DOCX into plain UTF-8 text with the wording kept. Save the `.txt` beside the original in `faith-sources/` and note it in the index, so later chats use the lighter text version. If it reports a scanned PDF, tell the person it needs OCR (text recognition) first.
- **Search, don't load:** `python tools/find_passages.py <file or folder> --ref "John 3:16-18"`, `--ref "Surah 2:255"`, `--words forgive brother` (all words) or `--any worry anxious fear` (any word). It returns only the matching verses or paragraphs with their references, and prints how many it found. Work from those passages instead of reading a whole book into the conversation. It works on the bundled World English Bible and ClearQuran and on converted personal copies.
- Without code execution, ask the platform's file or Drive tool for the specific passage, or ask the person to convert the file themselves (for example with the free Calibre app).

## File types

Most reliable: Google Docs, plain text (`.txt`), Markdown (`.md`) and text-based PDFs. Scanned PDFs (page images) may not be searchable. EPUB files are not read by every platform or Drive tool; convert it with `tools/convert_text.py` where code can run, or suggest converting it to PDF or plain text first (for example with the free Calibre app), or keep it and say that some platforms may not open it.

## Rights and privacy

- Keep only copies the person owns or may use, for their own private use. Never copy them into a skill package, a public repository or a shared listing, and never send them to anyone else.
- Religious affiliation is sensitive. Keep the store private, store the minimum, and do not combine it with a shared couples record unless both partners agree.
- The person can ask Maya to list, remove or stop using any saved source. Removing one means deleting the file and its index row, then confirming by reading the index back. Platform and Google account controls still govern retention and deletion.
