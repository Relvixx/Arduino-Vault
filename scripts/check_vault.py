"""Check local note targets and inline Markdown paths in this vault."""
from collections import defaultdict
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^\s*(\x60{3,}|~{3,})(.*)$")
WIKI = re.compile(r"\[\[([^\]\n]+)\]\]")
MARKDOWN = re.compile(r"\]\(([^)\n]+)\)")
INLINE_CODE = re.compile(r"(\x60+).*?\1")


def prose_lines(text):
    """Yield non-fenced lines, ignoring inline code spans."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if match:
            marker, rest = match.groups()
            if fence is None:
                fence = marker
                continue
            if marker[0] == fence[0] and len(marker) >= len(fence) and not rest.strip():
                fence = None
                continue
        if fence is None:
            yield number, INLINE_CODE.sub("", line)


def validate(root):
    notes = sorted(p for p in root.rglob("*.md") if not any(
        part.startswith(".") for part in p.relative_to(root).parts
    ))
    names = defaultdict(set)
    for note in notes:
        relative = note.relative_to(root)
        for name in (note.stem, note.name, relative.as_posix(),
                     relative.with_suffix("").as_posix()):
            names[name].add(note)
    failures = []
    wiki_count = path_count = 0
    for note in notes:
        for line_no, line in prose_lines(note.read_text(encoding="utf-8")):
            location = f"{note.relative_to(root)}:{line_no}"
            for match in WIKI.finditer(line):
                target = match[1].split("|", 1)[0].split("#", 1)[0].strip()
                if not target:
                    continue
                wiki_count += 1
                matches = names[target]
                if len(matches) != 1:
                    failures.append(f"{location}: unresolved or ambiguous wiki-link [[{target}]]")
            for match in MARKDOWN.finditer(line):
                target = match[1].strip()
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                path_count += 1
                destination = (note.parent / unquote(url.path)).resolve()
                if not destination.is_relative_to(root.resolve()) or not destination.exists():
                    failures.append(f"{location}: missing local path {target}")
    return len(notes), wiki_count, path_count, failures


if __name__ == "__main__":
    note_count, wiki_count, path_count, failures = validate(ROOT)
    print(f"Checked {note_count} Markdown files, {wiki_count} wiki-links, "
          f"and {path_count} local Markdown paths.")
    for failure in failures:
        print(failure)
    print(f"{len(failures)} broken or ambiguous links.")
    raise SystemExit(bool(failures))
