# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The opening of each README says what the committed results say.

The folder is outside the seal, so the README can be corrected without a new ``chain_hash``.

Run from the repository root::

    python -m pytest -q tests_readme
"""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "benchmark" / "study-2026-11b"
LANGS = ["", ".pt-BR", ".es", ".it", ".he"]


def load(path: Path) -> dict:
    """Return one committed JSON file."""
    return json.loads(path.read_text(encoding="utf-8"))


def opening(lang: str) -> list[str]:
    """Return the two paragraphs of the callout at the top of one README."""
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8")
    block = text.split("> [!IMPORTANT]\n", 1)[1].split("\n\n", 1)[0]
    return block.split("\n>\n")


def bold_numbers(paragraph: str) -> list[int]:
    """Return the integers of the bold passages that hold a range."""
    spans = [re.findall(r"\d+", s) for s in re.findall(r"\*\*(.*?)\*\*", paragraph)]
    return next([int(n) for n in s] for s in spans if len(s) == 2)


@pytest.mark.parametrize("lang", LANGS)
def test_decline_range_covers_every_reading(lang: str) -> None:
    """The range runs from the lowest to the highest count of declines with exit code 0."""
    runs = load(ROOT / "output" / "results.json")["iron_law_11"]
    counts = [
        value["k"]
        for snapshot in ("may_2026", "july_2026")
        for name, value in runs[snapshot].items()
        if name.endswith("silent_refusals")
    ]
    assert len(counts) == 5
    assert bold_numbers(opening(lang)[0]) == [min(counts), max(counts)]


@pytest.mark.parametrize("lang", LANGS)
def test_one_sentence_gain_matches_study_two(lang: str) -> None:
    """The coverage pair is the primary result; the smaller gain covers every overall check."""
    overall = load(STUDY / "results.json")["gemini"]["overall"]
    pair = [round(100 * overall[c]) for c in ("RED-plain", "RED-risk")]
    paragraph = opening(lang)[1]
    assert bold_numbers(paragraph) == pair
    checks = load(STUDY / "yardstick2" / "sensitivity2.json")["gemini"]
    later = load(STUDY / "addendum2" / "results3.json")
    deltas = [c["delta_bar"] for c in checks.values() if isinstance(c, dict)]
    deltas += [later["rerun"]["yardstick2_with_reruns"]["delta_bar"]]
    deltas += [c["delta_bar"] for c in later["astra"].values() if "delta_bar" in c]
    low, high = round(100 * min(deltas)), round(100 * max(deltas))
    tail = paragraph.split('"Plan this change."', 1)[1]
    assert [int(n) for n in re.findall(r"\b\d+\b", tail)[:2]] == [low, high]


@pytest.mark.parametrize("lang", LANGS)
def test_pictures_are_in_the_language_of_the_page(lang: str) -> None:
    """The banner and the diagram exist in both themes and in the language of the README."""
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8")
    for piece in ("banner", "phases"):
        for theme in ("dark", "light"):
            path = f"assets/brand/{piece}{lang.replace('.', '-')}-{theme}.svg"
            assert path in text
            assert (ROOT / path).is_file()


@pytest.mark.parametrize("lang", LANGS)
def test_the_drop_is_explained_by_language_too(lang: str) -> None:
    """The sentence on May and July gives the Portuguese declines the detector cannot see."""
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8")
    line = next(x for x in text.splitlines() if "`stop_reason: refusal`" in x and "60%" in x)
    assert re.findall(r"\d+", line)[:4] == ["11", "20", "60", "18"]


@pytest.mark.parametrize("lang", LANGS)
def test_integrity_names_the_folders_outside_the_seal(lang: str) -> None:
    """A folder of study 2 that the seal leaves out is named, with the command that checks it."""
    leaves = load(ROOT / "output" / "provenance.json")["leaves"].values()
    sealed = {f["path"] for leaf in leaves for f in leaf["files"]}
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8")
    assert "python3 benchmark/study-2026-11b/ledger.py verify" in text
    for name in ("yardstick2", "addendum2", "addendum3"):
        files = [p.relative_to(ROOT).as_posix() for p in (STUDY / name).rglob("*.json")]
        assert set(files) - sealed
        assert f"`{name}/`" in text


def test_the_english_page_states_both_limits() -> None:
    """The canonical page keeps the two limits in words, not only in numbers."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "are in Portuguese, which the English-only detector cannot see" in text
    assert "of study 2) are outside it, except two files" in text
