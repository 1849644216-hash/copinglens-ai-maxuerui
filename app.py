from __future__ import annotations

import tempfile
from pathlib import Path

import gradio as gr
import pandas as pd

from src.analyzer import analyze_entries, analyses_to_dataframe, load_entries_from_csv, split_entries
from src.reporting import build_plot, build_summary


DESCRIPTION = """
# CopingLens AI
An explainable AI prototype for mapping **stressors**, **coping styles**, and **emotion signals** from daily reflections.

Paste reflections separated by blank lines, or upload a CSV with a `text` column.

**This tool is not a diagnostic system.** It is a reflection support and research prototype.
"""


def run_analysis(multiline_text: str, csv_file):
    entries = []
    source_note = ""

    if csv_file is not None:
        entries, original_df = load_entries_from_csv(csv_file.name)
        source_note = f"Loaded {len(entries)} entries from CSV."
    elif multiline_text and multiline_text.strip():
        entries = split_entries(multiline_text)
        source_note = f"Loaded {len(entries)} entries from text input."
    else:
        empty_df = pd.DataFrame(columns=[
            "entry_id", "text", "stressor", "stressor_score", "stressor_evidence",
            "coping", "coping_score", "coping_evidence",
            "emotion", "emotion_score", "emotion_evidence",
        ])
        return empty_df, None, "Please provide either pasted reflections or a CSV file."

    analyses = analyze_entries(entries)
    df = analyses_to_dataframe(analyses)
    fig = build_plot(df)
    summary = source_note + "\n\n" + build_summary(analyses)
    return df, fig, summary


with gr.Blocks(title="CopingLens AI") as demo:
    gr.Markdown(DESCRIPTION)
    with gr.Row():
        with gr.Column(scale=2):
            text_input = gr.Textbox(
                label="Daily reflections (separate entries with a blank line)",
                lines=14,
                placeholder=(
                    "I felt overwhelmed by deadlines today and kept procrastinating.\n"
                    "I finally asked a friend for help and felt a bit relieved.\n\n"
                    "I am worried about the future and whether I am falling behind."
                ),
            )
            csv_input = gr.File(label="Optional CSV upload", file_types=[".csv"])
            analyze_button = gr.Button("Analyze")

        with gr.Column(scale=3):
            output_table = gr.Dataframe(label="Structured analysis", interactive=False)
            output_plot = gr.Plot(label="Trajectory plot")
            output_summary = gr.Markdown(label="Weekly summary")

    analyze_button.click(
        fn=run_analysis,
        inputs=[text_input, csv_input],
        outputs=[output_table, output_plot, output_summary],
    )

if __name__ == "__main__":
    demo.launch()
