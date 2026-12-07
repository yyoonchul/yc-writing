# Adding a piece to voice/

Run this when the skill is called with `update` (`/writing update`,
`$writing update`), or when the writer asks to add a piece to their voice
samples.

## 1. Get the text

Take what came with the request: pasted text, a file path, or a URL. Read the
whole piece. With nothing attached, ask for it once.

## 2. Check it is the writer's

Samples are the writer's own text, or an AI draft they edited and sent
themselves. If the piece reads like unedited AI output, or most of it was
written by someone else, say so and ask before adding it. A finished,
published or sent version beats a draft.

## 3. Pick the file

List `voice/`. Choose the `<group>-<kind>.md` file that matches in register
and shape. Groups: `essay-` (anything that could be a blog post), `mail-`,
`journal-`, `report-`, `slides-`, `application-`. When nothing fits, propose a
new `<group>-<kind>` name and a one-line label, and confirm it with the writer.

## 4. Clean, do not edit

Remove what is not the piece: front matter, status or drafting notes, hidden
comments, quoted replies under a mail, signatures carrying phone numbers,
subscribe buttons. Keep every sentence of the body as written, typos
included.

## 5. Add it

Save the cleaned body to a temporary file, then run:

```bash
python3 scripts/add_voice.py --kind <group>-<kind> --title "<title>" \
  --date <YYYY-MM-DD> --source "<url or where it came from>" \
  --body-file <tmp file> [--label "<label for a new file>"]
```

The script skips a title that is already there and prints the file's titles.

Each file holds 2-3 pieces. If the file already has 3, show the titles and
ask which one to swap out, then rerun with `--replace "<old title>"`.

## 6. Report

Tell the writer which file the piece went into, what you removed in step 4,
and how many pieces the file now holds.
