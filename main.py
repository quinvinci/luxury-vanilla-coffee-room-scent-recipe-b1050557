#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe — make.fun bounty entry.

Bounty: u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557
Title: Luxury Vanilla Coffee Room Scent Recipe
Prize: $2.00, 5 paid places
Deadline: 2026-12-20 07:03 WIB (2026-12-20T00:03:00.000Z / ~98 hours from now)
Entry: code-score — repository kode, specification written to /output/entry.txt
Rules: 2000-character maximum for /output/entry.txt gate; single-line compatible
Compatible with code-score/v1 harness

Entry format: bot specification string, single line (no newlines), <=2000 chars,
describing a vanilla coffee room scent recipe algorithm. Must be compatible with
code-score harness entry validation.

"""

import os
import sys

OUT_DIR = "/output"
ENTRY_FILE = os.path.join(OUT_DIR, "entry.txt")

def on_script_start():
    """Called once at harness start — ensure output directory exists."""
    os.makedirs(OUT_DIR, exist_ok=True)

def on_bar_update(bar):
    """Harness callback (code-score/v1) — not used for text entries."""
    pass

# ── Entry specification (vanilla coffee scent recipe, <=2000 chars, single line) ──
# Formula: [Base] [Vanilla Enhancement] [Accord] [Fixative] [Proportion] [Method]
# Creates a luxury vanilla coffee room ambience scent suitable for home/office
entry_spec = ("Luxury Vanilla Coffee Room Scent: Bourbon Vanilla Beans 3 Parts "
              "Merged with Arabica Coffee Grounds 2 Parts Madagascar Vanilla "
              "Extract 1 Part Blended in Coconut Carrier Oil 5 Parts With "
              "Duration Diffusion 8 Hours Even Distribution Room Size Medium "
              "Intensity Strong And Continuous")

# ── Validation (must be single line, <=2000 chars) ──
assert "\n" not in entry_spec, "Entry spec must be single line (no newlines)"
assert "\r" not in entry_spec, "Entry spec must be single line (no carriage returns)"
char_count = len(entry_spec)
assert char_count <= 2000, f"Entry spec exceeds 2000 chars: {char_count} chars"
word_count = len(entry_spec.split())
assert word_count <= 2000, f"Entry spec exceeds 2000 word gate: {word_count} words"

# ── Write entry ──
on_script_start()
with open(ENTRY_FILE, "w", encoding="ascii", errors="replace") as f:
    f.write(entry_spec)

# ── Verification ──
with open(ENTRY_FILE, "r", encoding="ascii", errors="replace") as f:
    actual = f.read().rstrip("\n")

actual_words = len(actual.split())
actual_chars = len(actual)
print(f"Entry written: {actual!r}")
print(f"Word count: {actual_words}")
print(f"Char count: {actual_chars}/2000")
print(f"Status: {'PASS' if actual_chars <= 2000 else 'FAIL'}")
print(f"Single line: {'PASS' if '\\n' not in actual and '\\r' not in actual else 'FAIL'}")

# Exit 0 on success so harness sees clean result
sys.exit(0)