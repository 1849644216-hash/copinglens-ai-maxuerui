# CopingLens AI

**An explainable AI project at the intersection of psychology, HCI, and mental health technology.**

CopingLens AI helps users transform unstructured daily reflections into a structured map of **stressors**, **coping styles**, and **emotion signals**. It is designed as a lightweight, transparent, and deployable research prototype that demonstrates how psychological theory can be combined with practical AI interfaces.

> **Important note**  
> This project is **not** a diagnostic or therapeutic tool. It is a reflection support prototype for research, education, and self-tracking.

---

## Why this project matters

Many mental health applications either:
- provide generic journaling experiences without psychological structure, or
- make opaque predictions that are hard for users and researchers to interpret.

CopingLens AI was designed to bridge that gap through a **hybrid pipeline**:
1. **Psychology-informed taxonomies** for stressors and coping styles
2. **Explainable NLP rules** that surface evidence words and confidence scores
3. **User-facing visualization** for reflection trajectories and weekly pattern summaries
4. An **optional LLM integration hook** for higher-quality summaries in future versions

This makes the project suitable for showcasing:
- AI + psychology research thinking
- human-centered tool design
- interpretable computational pipelines
- a GitHub / Hugging Face ready demo

---

## Core features

- Analyze free-text daily reflections
- Identify likely **stressor domains**
  - academics/work
  - relationships
  - family
  - health
  - future uncertainty
  - self-evaluation
  - technology overload
- Identify likely **coping styles**
  - problem-focused coping
  - support-seeking
  - emotion regulation
  - meaning-focused coping
  - avoidance
- Detect coarse **emotion signals**
  - anxiety, sadness, anger, exhaustion, hope
- Show **evidence keywords** for transparency
- Generate an interpretable **weekly summary**
- Accept either pasted reflections or CSV upload
- Ready to deploy as a **Gradio app** on Hugging Face Spaces

---

## Demo interface

The Gradio app supports:
- multi-entry text input
- CSV upload with `date,text` columns
- tabular output
- trajectory visualization
- summary interpretation

Run locally:

```bash
pip install -r requirements.txt
python app.py
```

Then open the local Gradio link.

---

## Example use cases

### 1. Student stress reflection tracking
A student pastes one week of daily reflections. The tool detects that academic stress and future uncertainty dominate, while coping relies heavily on avoidance and emotional suppression.

### 2. Research prototype for digital mental health
A researcher uses the taxonomy and analysis pipeline as a baseline for a larger project on stress coping, resilience, or longitudinal behavior change.

### 3. Human-centered AI design portfolio piece
An applicant showcases how psychological theory, explainable AI, and interactive interfaces can be integrated into one deployable artifact.

---

## Repository structure

```text
copinglens_ai/
├── app.py
├── requirements.txt
├── README.md
├── PROJECT_BLURB_CN.md
├── INTERVIEW_NOTES_CN.md
├── examples/
│   └── sample_reflections.csv
├── docs/
│   └── taxonomy_notes.md
└── src/
    ├── __init__.py
    ├── taxonomy.py
    ├── analyzer.py
    └── reporting.py
```

---

## Design philosophy

### 1. Theory first
The label system is grounded in established health and coping psychology logic rather than arbitrary topic extraction.

### 2. Explainability over black-box confidence
This version intentionally uses transparent scoring and keyword evidence so that users and reviewers can understand why an output appears.

### 3. Prototype with research extensibility
The current rule-based baseline can later be extended with:
- sentence embeddings
- supervised classifiers
- longitudinal prediction models
- LLM-based reflective summarization
- multimodal inputs such as voice or wearable data

---

## Future roadmap

- Add multilingual support
- Add optional LLM summarization backend
- Support time-series risk pattern modeling
- Add human-in-the-loop correction and active learning
- Build a Hugging Face Space with shareable public demo

---

## Why this is a strong AI-interdisciplinary project

This project demonstrates more than coding. It shows the ability to:
- formulate a real problem from psychological theory
- operationalize abstract constructs into machine-readable categories
- build a user-facing interface for applied interpretation
- balance algorithmic output with interpretability and ethics
- frame an AI system as a research artifact rather than just a toy demo

---

## License

MIT License
