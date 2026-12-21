import re, sys

root = sys.argv[1] if len(sys.argv) > 1 else "."
txt = open(f"{root}/PLAYBOOK.md", encoding="utf-8").read().replace("\r\n", "\n")
BASE = "https://raw.githubusercontent.com/shahjalal132/vox-style-documentary-workflow/main/playbook/"
names = [
    "part-1-rules-intake-plan.md",
    "part-2-look-and-narration.md",
    "part-3-timing-images-clips.md",
    "part-4-edit-deliver-troubleshoot.md",
]
ranges = [(0, 2), (3, 4), (5, 6), (7, 9)]
heads = [(m.start(), int(m.group(1))) for m in re.finditer(r"^## (\d)\. ", txt, re.M)]
start = lambda n: next(p for p, k in heads if k == n)
end_marker = txt.rindex("END OF PLAYBOOK")
end_line = txt[end_marker:].strip().splitlines()[0]
links = " · ".join(f"[{i+1}]({BASE}{n})" for i, n in enumerate(names))
for i, (a, b) in enumerate(ranges):
    s = start(a)
    e = start(b + 1) if b < 9 else end_marker
    head = (
        "<!-- Generated from PLAYBOOK.md by split_playbook. Do not edit by hand. -->\n"
        f"# Playbook part {i+1} of 4 (Sections {a}–{b}): VOX Style Video Workflow\n\n"
        f"This is one part of the full playbook. All four parts together equal PLAYBOOK.md. Parts: {links}\n\n"
    )
    tail = (
        f"\nEND OF PART {i+1} OF 4. Next: {BASE}{names[i+1]}\n"
        if i < 3
        else f"\n{end_line}\n"
    )
    open(f"{root}/playbook/{names[i]}", "w", encoding="utf-8", newline="\n").write(
        head + txt[s:e].rstrip() + "\n" + tail
    )
    print(names[i], "ok")
