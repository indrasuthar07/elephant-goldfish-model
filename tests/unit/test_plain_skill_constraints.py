# Copyright 2026 Google LLC.
# SPDX-License-Identifier: Apache-2.0

"""Protect plain wording and the safety boundaries affected by consolidation.

These are prompt-contract checks, not live behavioral evaluations.
"""

from pathlib import Path
import re

import pytest

ROOT = Path(__file__).resolve().parents[2]
SHARED = ROOT / "resources/execution_instructions.md"
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))


def normalized(path: Path) -> str:
  return " ".join(path.read_text(encoding="utf-8").split())


@pytest.mark.parametrize("path", [SHARED, *SKILLS], ids=lambda p: str(p.relative_to(ROOT)))
def test_constraints_do_not_use_pressure_markers(path: Path) -> None:
  text = path.read_text(encoding="utf-8")
  assert not re.search(r"\b(?:MUST|NEVER|CRITICAL|MANDATORY)\b", text)
  assert not re.search(r"strictly\s+(?:forbidden|prohibited)", text, re.I)


def test_bootstrap_gate_stays_before_execution_and_requires_a_decision() -> None:
  text = normalized(ROOT / "skills/egm-bootstrap/SKILL.md")
  gate = text.split("### Step 2:", 1)[1].split("### Step 3:", 1)[0]
  assert "directory count exceeds 15" in gate
  assert "pause immediately before full-tree execution or spawning workers" in gate
  assert "request user approval" in gate
  assert "Wait for the user; abort immediately if declined." in gate
  assert "Do not run recursive `find` or `ls -R`" in gate
  assert "Verify `> 15` approval first if applicable." in text


def test_drafting_retains_code_and_contradiction_boundaries() -> None:
  text = normalized(SHARED)
  rules = text.split("## Drafting-Only Execution Rules", 1)[1]
  assert "Applies only during `egm-draft`" in rules
  assert "Do not write, modify, or build production implementation files" in rules
  assert "or create code files anywhere in the project source tree" in rules
  assert "outside the source tree" in rules
  assert "user's explicit agreement before saving the document or moving to the next step" in rules
  assert "Do not modify files or plan or execute file-writing/editing tools in that turn" in rules


def test_section_approval_keeps_visible_explanation_before_the_gate() -> None:
  text = normalized(ROOT / "skills/egm-draft/SKILL.md")
  gate = text.split("### Section Approval Gate", 1)[1].split("### Step 1:", 1)[0]
  assert "present the approval gate in the same turn" in gate
  assert gate.index("**Visible Chat Explanation & Link**") < gate.index("**Approval Gate**")
  assert "provide a link or path to `design_draft.md`" in gate
  assert "`is_multi_select: false`" in gate
  for section in ("Overview & Goals", "Technical Plan", "Alternatives Considered", "Detailed Implementation"):
    assert f"Present the Section Approval Gate for `{section}`." in text


def test_brainstorm_readiness_and_resolution_pauses_remain_explicit() -> None:
  brainstorm = normalized(ROOT / "skills/egm-brainstorm/SKILL.md")
  assert "Do not use structured question tools (`ask_question`) or candidate multiple-choice answers during exploration" in brainstorm
  assert "spawn subagents only after the user confirms Option 0" in brainstorm
  resolve = normalized(ROOT / "skills/egm-resolve/SKILL.md")
  assert "Yield immediately with zero tools in this turn and wait for the human" in resolve
  loop = normalized(ROOT / "skills/egm-review-loop/SKILL.md")
  assert "follow the checkpoint in `egm-resolve` and remain idle across human turns" in loop
  assert "only when the user explicitly confirms another round" in loop
