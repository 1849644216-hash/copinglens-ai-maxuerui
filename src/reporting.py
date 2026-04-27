"""Reporting and visualization helpers for CopingLens AI."""

from __future__ import annotations

from collections import Counter
from typing import List, Optional

import pandas as pd

try:
    import plotly.express as px
except Exception:  # pragma: no cover
    px = None

from .analyzer import EntryAnalysis


def build_summary(analyses: List[EntryAnalysis]) -> str:
    if not analyses:
        return "No entries were provided."

    stress_counter = Counter(
        a.stressor.display_name for a in analyses if a.stressor is not None
    )
    coping_counter = Counter(
        a.coping.display_name for a in analyses if a.coping is not None
    )
    emotion_counter = Counter(
        a.emotion.display_name for a in analyses if a.emotion is not None
    )

    top_stressor = stress_counter.most_common(1)[0][0] if stress_counter else "Unclear"
    top_coping = coping_counter.most_common(1)[0][0] if coping_counter else "Unclear"
    top_emotion = emotion_counter.most_common(1)[0][0] if emotion_counter else "Unclear"

    reflection_prompt = _suggest_reflection_prompt(top_stressor, top_coping)

    return (
        f"Across {len(analyses)} entries, the dominant stressor appears to be **{top_stressor}**. "
        f"The most frequent coping style is **{top_coping}**, while the most common emotional signal is **{top_emotion}**.\n\n"
        f"This pattern suggests that the user may be repeatedly responding to a similar stress context rather than isolated events. "
        f"Because this system is intentionally explainable and lightweight, the output should be treated as a structured reflection aid rather than a diagnosis.\n\n"
        f"**Suggested reflection question:** {reflection_prompt}"
    )



def _suggest_reflection_prompt(top_stressor: str, top_coping: str) -> str:
    if top_coping == "Avoidance":
        return "What feels hardest to face directly right now, and what would be one smaller step that feels doable?"
    if top_coping == "Support-Seeking":
        return "Which kinds of support have actually helped, and where might you need a different kind of support?"
    if top_coping == "Problem-Focused Coping":
        return "Which stressors are genuinely controllable, and which ones may require a different coping strategy?"
    if top_coping == "Meaning-Focused Coping":
        return "What meaning or value are you trying to protect in this stressful situation?"
    if top_coping == "Emotion Regulation":
        return "Which regulation strategies are helping you recover, and which are only helping in the short term?"
    return f"When {top_stressor.lower()} becomes salient, what is the first pattern you notice in how you respond?"



def build_plot(df: pd.DataFrame):
    if df.empty or px is None:
        return None

    plot_df = df.copy()
    plot_df["entry_id"] = plot_df["entry_id"].astype(str)

    fig = px.line(
        plot_df,
        x="entry_id",
        y=["stressor_score", "coping_score", "emotion_score"],
        markers=True,
        title="Keyword Evidence Trajectory Across Entries",
    )
    fig.update_layout(
        xaxis_title="Entry",
        yaxis_title="Evidence Score",
        legend_title="Signal Type",
        template="simple_white",
    )
    return fig
