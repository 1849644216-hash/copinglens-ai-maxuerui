"""Core analysis pipeline for CopingLens AI."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple

import pandas as pd

from .taxonomy import COPING_SPECS, EMOTION_SPECS, STRESSOR_SPECS, LabelSpec


@dataclass
class LabelResult:
    label: str
    display_name: str
    score: int
    evidence: List[str]


@dataclass
class EntryAnalysis:
    entry_id: int
    text: str
    stressor: LabelResult | None
    coping: LabelResult | None
    emotion: LabelResult | None


def _normalize(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    return text


def _score_labels(text: str, specs: Dict[str, LabelSpec]) -> List[LabelResult]:
    normalized = _normalize(text)
    results: List[LabelResult] = []
    for key, spec in specs.items():
        evidence: List[str] = []
        for kw in spec.keywords:
            if kw.lower() in normalized:
                evidence.append(kw)
        if evidence:
            results.append(
                LabelResult(
                    label=key,
                    display_name=spec.display_name,
                    score=len(evidence),
                    evidence=sorted(set(evidence), key=evidence.index),
                )
            )
    results.sort(key=lambda x: (-x.score, x.display_name))
    return results


def analyze_entry(text: str, entry_id: int) -> EntryAnalysis:
    stressors = _score_labels(text, STRESSOR_SPECS)
    coping = _score_labels(text, COPING_SPECS)
    emotions = _score_labels(text, EMOTION_SPECS)

    return EntryAnalysis(
        entry_id=entry_id,
        text=text,
        stressor=stressors[0] if stressors else None,
        coping=coping[0] if coping else None,
        emotion=emotions[0] if emotions else None,
    )


def split_entries(multiline_text: str) -> List[str]:
    chunks = [chunk.strip() for chunk in re.split(r"\n\s*\n", multiline_text) if chunk.strip()]
    return chunks


def analyze_entries(entries: Iterable[str]) -> List[EntryAnalysis]:
    return [analyze_entry(text=entry, entry_id=i + 1) for i, entry in enumerate(entries)]


def analyses_to_dataframe(analyses: List[EntryAnalysis]) -> pd.DataFrame:
    rows = []
    for a in analyses:
        rows.append(
            {
                "entry_id": a.entry_id,
                "text": a.text,
                "stressor": a.stressor.display_name if a.stressor else "Unclear",
                "stressor_score": a.stressor.score if a.stressor else 0,
                "stressor_evidence": ", ".join(a.stressor.evidence) if a.stressor else "",
                "coping": a.coping.display_name if a.coping else "Unclear",
                "coping_score": a.coping.score if a.coping else 0,
                "coping_evidence": ", ".join(a.coping.evidence) if a.coping else "",
                "emotion": a.emotion.display_name if a.emotion else "Unclear",
                "emotion_score": a.emotion.score if a.emotion else 0,
                "emotion_evidence": ", ".join(a.emotion.evidence) if a.emotion else "",
            }
        )
    return pd.DataFrame(rows)


def load_entries_from_csv(file_path: str) -> Tuple[List[str], pd.DataFrame]:
    df = pd.read_csv(file_path)
    if "text" not in df.columns:
        raise ValueError("CSV must include a 'text' column.")
    text_entries = df["text"].fillna("").astype(str).tolist()
    return text_entries, df
