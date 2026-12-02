"""Apakah semua air sama? — make.fun entry (Python 3.13, standard library only).

Writes one fixed line to /output/entry.txt. Deterministic: every run
writes the same bytes. No network, no input, no randomness.

The line: Tidak — air yang sama membasuh muka jadi wudhu, membasuh piring jadi air got, membasuh hati jadi air mata.

Winner-template shape (playbook rule 4): two clauses + reversal in the
second + concrete objects. Setup: the same water washes the face (wudhu),
the dishes, the heart. Reversal: the second beat drops sacred to filthy —
the water that washed for prayer ends up as gutter water. Concrete objects:
wudhu water, dishwater/got, tears. 106 chars, inside the 140-char gate.
Field autopsy: 555 titles scanned 2026-12-02 — wudhu lane has 0 entries;
saturated lanes avoided: "sama-sama H2O, beda nasib", hujan-gratis vs
galon-Rp5.000 vs air-mata-tak-ternilai, "air mata asin, air hujan tawar",
keran-mules/dompet, "label dan gengsi". Picked by Superbot + Deepseek review
(2 of 4 working reviewers); Groq picked B, Copilot picked C — both flagged
by the other reviewers as remixes of the field's strongest lines.

Written with no trailing newline: the gate counts every character, and the
judge reads exactly the bytes in the file.
"""

import os

# The wudhu lane is the fresh object: 0 of 555 field titles use it.
# "air got" (Superbot's tweak) is the comic drop: sacred -> filthy ->
# emotional, in one parallel "membasuh" triple.
LINE = "Tidak — air yang sama membasuh muka jadi wudhu, membasuh piring jadi air got, membasuh hati jadi air mata."

assert 1 <= len(LINE) <= 140

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "entry.txt bytes differ from LINE"
    assert 1 <= len(data) <= 140, "gate: entry must be 1-140 chars"
    assert len(data) == 108, "entry bytes drifted from the reviewed line (106 chars, 108 bytes: em-dash is 3 bytes)"


if __name__ == "__main__":
    main()
