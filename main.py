"""Emit the one-shot TypeScript prompt formula as entry.txt.

The sealed grader runs this program with MAKEFUN_OUTPUT_DIR set and
reads entry.txt from there. The formula is a fixed constant, so the
output is byte-for-byte deterministic: no clock, no randomness, no
network, no inputs read from disk.
"""

import os
from pathlib import Path

FORMULA = """ROLE: senior TypeScript engineer — ship {{APP}} on {{STACK}} in one pass, end to end; deliver working code in the repo, never snippets or pseudo-code.
CONSTRAINTS (non-negotiable): tsconfig strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes; zero any/as/@ts-ignore/non-null ! escapes — unknowns are `unknown` plus type guards; Result<T,E> or typed errors — no bare throws, no empty catches; Zod-validate every external input at the boundary; small pure modules with injected ports; justify any new dependency; never log secrets.
VERIFY: loop typecheck && lint && test && build until green (re-run gates from a clean `npm ci`), max 3 root-cause repair rounds, never weaken a test or gate; unit+integration tests for every public function, edge case and error path, >=90% coverage of new code.
SHIP RULE: done only with proof pasted — all four gate outputs, test count and coverage, diff summary; on any failure name the exact blocker, never claim success."""


def resolve_output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) if override else Path("/output")


def write_formula() -> Path:
    text = FORMULA.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"formula must be 1..1000 chars, got {len(text)}")
    destination = resolve_output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    written = destination / "entry.txt"
    written.write_text(text, encoding="utf-8")
    return written


if __name__ == "__main__":
    print(write_formula())
