#!/usr/bin/env python3
"""Add one finished piece to a voice sample file.

Usage:
  add_voice.py --kind essay-opinion --title "Title" --body-file piece.md \
      [--date 2025-09-21] [--source URL] [--label "Opinion essays"] \
      [--replace "Old title"] [--dry-run]
  cat piece.md | add_voice.py --kind mail-english --title "Title"

Writes to voice/<kind>.md next to this script's skill folder. Each piece goes
under its own "## Title" with a "> date, source" line. Headings inside the
body are demoted so they never collide with the piece headings.

Prints JSON to stdout: {"file", "action", "pieces", "titles"}.
Exits 1 with a reason on stderr when the input is unusable.
"""
import argparse, json, os, re, sys

VOICE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "voice")
KIND_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)+$")
PIECE_RE = re.compile(r"^## (.+)$", re.M)


def fail(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def demote(body):
    step = "##" if re.search(r"^# ", body, re.M) else "#"
    return "\n".join(step + l if re.match(r"^#{1,5} ", l) else l for l in body.splitlines())


def split_pieces(text):
    """Return (header, [(title, block)]) where block includes its own heading."""
    starts = [m for m in PIECE_RE.finditer(text) if text[m.end():].lstrip("\n").startswith(">")]
    if not starts:
        return text.rstrip() + "\n", []
    header = text[: starts[0].start()].rstrip() + "\n"
    pieces = []
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(text)
        pieces.append((m.group(1).strip(), text[m.start():end].rstrip() + "\n"))
    return header, pieces


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--kind", required=True, help="file name without .md, as <group>-<kind>, e.g. essay-opinion")
    p.add_argument("--title", required=True)
    p.add_argument("--body-file", help="path to the piece; reads stdin when omitted")
    p.add_argument("--date", default="")
    p.add_argument("--source", default="")
    p.add_argument("--label", help="header line for a new file; defaults to the kind")
    p.add_argument("--replace", help="title of an existing piece to swap out")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()

    if not KIND_RE.match(a.kind):
        fail(f"--kind '{a.kind}' must look like <group>-<kind> (lowercase, hyphenated), e.g. essay-opinion")
    body = open(a.body_file, encoding="utf-8").read() if a.body_file else sys.stdin.read()
    body = body.strip()
    if not body:
        fail("the piece is empty; pass --body-file or pipe the text on stdin")

    path = os.path.join(VOICE, a.kind + ".md")
    text = open(path, encoding="utf-8").read() if os.path.exists(path) else f"# {a.label or a.kind}\n"
    header, pieces = split_pieces(text)
    titles = [t for t, _ in pieces]

    meta = ", ".join(x for x in (a.date, a.source) if x) or "date unknown"
    block = f"## {a.title}\n\n> {meta}\n\n{demote(body)}\n"

    if a.title in titles:
        action = "skipped: title already present"
    elif a.replace:
        if a.replace not in titles:
            fail(f"--replace '{a.replace}' not found; existing titles: {titles}")
        pieces = [(a.title, block) if t == a.replace else (t, b) for t, b in pieces]
        action = "replaced"
    else:
        pieces.append((a.title, block))
        action = "added"

    if not a.dry_run and not action.startswith("skipped"):
        os.makedirs(VOICE, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(header + "\n" + "\n".join(b for _, b in pieces))

    print(json.dumps({"file": path, "action": action + (" (dry run)" if a.dry_run else ""),
                      "pieces": len(pieces), "titles": [t for t, _ in pieces]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
