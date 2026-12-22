# AI Resume Analyzer

A Python CLI tool that evaluates a candidate's resume profile against target role benchmarks using a **100-point scoring formula**, highlights **missing skills**, and generates **actionable improvement suggestions**.

> Auto-built trending project using my **Auto Trend Project Builder** pipeline.

---

## Inspiration

This project is the second build created with my **Auto Trend Project Builder**, inspired by ongoing **Hacker News** discussions around AI tooling and developer hiring workflows (including multiple *Show HN* launches for AI-powered resume analyzers).

Job seekers frequently apply without knowing which core role skills are missing from their profile or how their experience and projects stack up. This lightweight CLI analyzer provides an instant, transparent, zero-cost baseline score before submitting applications.

---

## Demo Screenshot

![Demo Output](demo.png)

---

## Features

- **Target Role Selection**: Benchmarks your profile against curated skill sets for **Software Developer**, **AI / ML Engineer**, or **Full Stack Developer**.
- **Transparent 100-Point Scoring**: Evaluates your resume using a clear weighted formula (`Skills 40 + Experience 30 + Projects 30 = 100`).
- **Skill Normalization & Alias Matching**: Recognizes common shorthand aliases (e.g., `js` → `JavaScript`, `ml` → `Machine Learning`, `postgres` → `SQL`, `dsa` → `Data Structures`).
- **Missing & Bonus Skills Detection**: Clearly separates matched core skills, missing required skills, and bonus differentiating skills.
- **Flexible Project Input**: Accepts either a numeric project count (e.g., `3`) or a comma-separated list of project names.
- **Actionable Improvement Suggestions**: Generates prioritized next steps based on missing skills, experience level, and portfolio project count.
- **Visual Progress Bars & Report Export**: Displays ASCII progress bars in the terminal and saves a timestamped report to `output.txt`.

---

## Scoring Formula

$$
\text{Total Score (100)} = \text{Skills (40)} + \text{Experience (30)} + \text{Projects (30)}
$$

| Component | Max Points | Formula |
| --- | :---: | --- |
| **Skills** | `40` | `(matched_core_skills / total_core_skills) * 40` |
| **Experience** | `30` | `min(years / 5.0, 1.0) * 30` |
| **Projects** | `30` | `min(project_count / 5.0, 1.0) * 30` |

**Grade Tiers:**
- **85 – 100**: `A (Interview Ready)`
- **70 – 84.9**: `B (Strong Candidate)`
- **50 – 69.9**: `C (Needs Improvement)`
- **0 – 49.9**: `D (Major Gaps)`

---

## How to Run

```bash
git clone https://github.com/lakshya0-coder/ai-resume-analyzer.git
cd ai-resume-analyzer
pip install -r requirements.txt
python3 main.py
```

### Example Usage

1. Choose a target role (`1` for Software Developer, `2` for AI / ML Engineer, `3` for Full Stack Developer).
2. Enter your skills separated by commas (e.g., `Python, SQL, Git, Docker, AWS`).
3. Enter your years of experience (e.g., `2`).
4. Enter either a number of projects or comma-separated project names (e.g., `Auto Trend Builder, Third Thumb Simulator, Portfolio API`).
5. Review your score breakdown, missing skills, and improvement suggestions. The report is also saved to `output.txt`.

---

## What I Learned

- **Weighted Scoring Models**: Designing a clear, explainable 100-point rubric that balances technical skills, experience, and hands-on projects.
- **Input Normalization**: Handling user-entered skill variations, duplicates, and shorthand aliases using dictionaries and sets.
- **Actionable CLI Feedback**: Turning raw gaps into prioritized, practical recommendations instead of just printing a number.
- **End-to-End Trend-to-Repo Workflow**: Going from live Hacker News trend verification to a tested CLI tool, terminal demo screenshot, and complete documentation using Auto Trend Project Builder.

---

## Tech Stack

- **Python 3** (standard library: `datetime`)
- **Requests** (used by Auto Trend Project Builder for Hacker News trend checks)
- **Pillow (PIL)** (used to generate the `demo.png` terminal screenshot)
- **Git & GitHub CLI (`gh`)** (automated repository creation and deployment)

---

## Future Scope

- Parse real **PDF / DOCX resumes** directly using `pypdf` or `python-docx`.
- Integrate **NLP / LLM keyword extraction** and job description matching for ATS compatibility scores.
- Build a clean web dashboard using **Streamlit** or **FastAPI + React** with downloadable PDF reports.
- Support custom role templates via JSON/YAML configuration files.

---

*Built with Auto Trend Project Builder.*
