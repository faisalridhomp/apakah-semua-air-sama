"""Apakah semua air sama? — make.fun entry, ROUND 3 FINAL REBUILD (Python 3.13, standard library only).

Writes one fixed line to /output/entry.txt. Deterministic: every run
writes the same bytes. No network, no input, no randomness.

The line: Tidak: 97% air bumi asin tak bisa diminum, 3% tawar menghidupimu — sama-sama H2O, yang melimpah menolakmu, yang sedikit menyelamatkanmu.

Winner-template shape (playbook rule 4): two clauses + reversal in the
second + concrete object + a specific number IN the text. Setup: 97% of
Earth's water is salty ocean, undrinkable. Reversal: the scarce 3% fresh
water is what keeps you alive — the abundant water refuses you, the little
water saves you. Concrete numbers: 97% / 3% (real: ~97.5% of Earth's water
is saline, ~3% freshwater). 136 chars, inside the 140-char gate, 4 chars of
headroom (no ceiling risk — round-2 review caught that the B1 variant sat
exactly on the limit).

Round-2 diagnosis (why round 2 lost at 407/2628, score 564051): the score
sat only ~140-250 points above bare-title NON-answers ("Apakah semua air
sama?", ~563799) — in pairwise play it barely beat entries that do not even
answer the question. Its central claim was FACTUALLY FALSE: ordinary
seawater does NOT drown you; you float in it (less buoyant than the Dead
Sea, but you float). Reviewers flagged the false hyperbole before submit
and were overruled — the data proves them right. It also carried NO number
inside the text (the 34%/3.5% salinity numbers lived only in the builder's
notes), while every strongest field line carries its number in the text
(35 gram/liter, 300 ppm, 1987, 3 menit). And "beda siapa yang pulang" was
vague — it does not resolve clearly on first read.
Round 3 is a genuinely different angle: NO Laut Mati, NO float/drown, NO
wudhu, NO triple, NO price-as-punchline, NO air-mata tail. Planetary
water-share contrast (97% vs 3%) with the reversal in the second clause
("yang melimpah menolakmu, yang sedikit menyelamatkanmu").

Field autopsy: 2866 titles scanned live 2026-12-03 ~07:40Z — the 97% lane
has NO full Indonesian entry (2 hits only: one English line, one bare
title "Tidak — Air Laut 97%"); saturated lanes avoided: "sama-sama H2O,
beda nasib/harga", hujan-gratis vs galon-Rp5.000 vs air-mata, "diminum X
jadi Y", kendi-1987, 35-gram, 300-ppm, wudhu (our R1 lane, now 5 entries),
Laut Mati (our R2 lane), air aki (now has a real entry: "air aki vs air
mineral, salah minum masuk UGD"), air infus (now has a real entry).
Candidates A-F reviewed in two rounds; B2 picked UNANIMOUSLY by all 3
working reviewers in round 2 of reviews (Copilot, Groq, Deepseek), no
tweak. Rejected: C (air leri — factually wrong: leri is cloudy, not clear,
and rain does not automatically become flood; Groq's #1 rested on a
misquote), E (echoes the 300-ppm line's shape), D (saturated price lane),
F (forced ketuban-vs-galon comparison), A/A4 (factually tight but dull
punch; A4's "sakitnya sama" is an overreach — 0 C water and 100 C water
do not hurt equally).

Written with no trailing newline: the gate counts every character, and the
judge reads exactly the bytes in the file.
"""

import os

# The 97/3 lane is the fresh object: no full Indonesian entry uses it.
# Reversal: abundant water refuses you, scarce water saves you.
LINE = "Tidak: 97% air bumi asin tak bisa diminum, 3% tawar menghidupimu — sama-sama H2O, yang melimpah menolakmu, yang sedikit menyelamatkanmu."

def validate_line(line):
    """Explicit gate validation — must survive `python -O` (asserts do not).

    Checks both the char gate (1-140 chars) and the byte gate (138 bytes):
    the tie-break scores raw bytes, and the em-dash is 3 bytes in UTF-8,
    so a char count alone cannot catch a byte drift.
    """
    if line != line.strip():
        raise SystemExit("gate: entry line must not carry leading/trailing whitespace")
    if line.endswith("\n"):
        raise SystemExit("gate: entry line must not end with a newline")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"gate: entry is {len(line)} chars, must be 1-140 chars")
    encoded = line.encode("utf-8")
    if len(encoded) != 138:
        raise SystemExit(
            f"gate: entry is {len(encoded)} bytes, expected 138 "
            f"({len(line)} chars; the em-dash is 3 bytes in UTF-8 and the "
            "tie-break scores raw bytes, so a byte drift is a score drift)"
        )


validate_line(LINE)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
if not OUTPUT_DIR or not OUTPUT_DIR.strip():
    raise SystemExit("MAKEFUN_OUTPUT_DIR is set but empty: refusing to write entry.txt nowhere")
try:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
except OSError as exc:
    raise SystemExit(f"cannot create output dir {OUTPUT_DIR!r}: {exc}") from exc
if not os.access(OUTPUT_DIR, os.W_OK):
    raise SystemExit(f"output dir {OUTPUT_DIR!r} is not writable")


def main():
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        data = f.read()
    if data != LINE.encode("utf-8"):
        raise SystemExit("gate: entry.txt bytes differ from LINE")
    if not 1 <= len(data) <= 140:
        raise SystemExit(f"gate: entry.txt is {len(data)} bytes, must be 1-140")
    if len(data) != 138:
        raise SystemExit(
            f"gate: entry.txt is {len(data)} bytes, expected 138 "
            "(136 chars, 138 bytes: em-dash is 3 bytes)"
        )


if __name__ == "__main__":
    main()
