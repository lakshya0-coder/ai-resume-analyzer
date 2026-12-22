"""
AI Resume Analyzer
Trending Topic: AI Resume Analyzer - Scores resumes with actionable feedback
Auto-built using Auto Trend Project Builder
"""

from datetime import datetime


MAX_SKILLS_SCORE = 40
MAX_EXPERIENCE_SCORE = 30
MAX_PROJECTS_SCORE = 30
TARGET_EXPERIENCE_YEARS = 5.0
TARGET_PROJECT_COUNT = 5

ROLE_SKILLS = {
    "1": {
        "name": "Software Developer",
        "skills": [
            "python",
            "git",
            "sql",
            "rest api",
            "docker",
            "linux",
            "data structures",
            "testing",
        ],
    },
    "2": {
        "name": "AI / ML Engineer",
        "skills": [
            "python",
            "machine learning",
            "sql",
            "pandas",
            "numpy",
            "scikit-learn",
            "git",
            "docker",
        ],
    },
    "3": {
        "name": "Full Stack Developer",
        "skills": [
            "html",
            "css",
            "javascript",
            "react",
            "node.js",
            "sql",
            "git",
            "rest api",
        ],
    },
}

SKILL_ALIASES = {
    "js": "javascript",
    "node": "node.js",
    "nodejs": "node.js",
    "ml": "machine learning",
    "sklearn": "scikit-learn",
    "dsa": "data structures",
    "apis": "rest api",
    "api": "rest api",
    "unit testing": "testing",
    "pytest": "testing",
    "postgres": "sql",
    "postgresql": "sql",
    "mysql": "sql",
    "sqlite": "sql",
    "github": "git",
}


DISPLAY_NAMES = {
    "sql": "SQL",
    "aws": "AWS",
    "rest api": "REST API",
    "html": "HTML",
    "css": "CSS",
    "node.js": "Node.js",
    "scikit-learn": "scikit-learn",
    "ci/cd": "CI/CD",
    "api": "API",
}


def normalize_skill(skill):
    cleaned = " ".join(skill.lower().strip().split())
    return SKILL_ALIASES.get(cleaned, cleaned)


def format_skill(skill):
    return DISPLAY_NAMES.get(skill, skill.title())


def parse_skills(raw_skills):
    seen = set()
    normalized = []
    for item in raw_skills.split(","):
        skill = normalize_skill(item)
        if skill and skill not in seen:
            seen.add(skill)
            normalized.append(skill)
    return normalized


def parse_projects(raw_projects):
    """Accept either a whole number (e.g. 3) or comma-separated project names."""
    text = raw_projects.strip()
    if not text:
        return 0, []
    if text.isdigit():
        return int(text), []
    names = [p.strip() for p in text.split(",") if p.strip()]
    return len(names), names


def get_user_input():
    print("=" * 60)
    print("              AI RESUME ANALYZER (CLI)")
    print("=" * 60)
    print("Score Formula: Skills (40) + Experience (30) + Projects (30) = 100\n")

    print("Select Target Role:")
    for key, info in ROLE_SKILLS.items():
        print(f"  {key}. {info['name']}")
    role_choice = input("Choose role (1-3, default 1): ").strip() or "1"
    if role_choice not in ROLE_SKILLS:
        print("Invalid choice. Defaulting to Software Developer.")
        role_choice = "1"
    role = ROLE_SKILLS[role_choice]

    raw_skills = input("\nEnter your skills (comma-separated, e.g., Python, SQL, Git): ")
    skills = parse_skills(raw_skills)

    while True:
        raw_exp = input("Enter your experience in years (e.g., 2 or 1.5): ").strip()
        try:
            experience = float(raw_exp)
            if experience < 0:
                print("Experience cannot be negative. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number (e.g., 0, 1.5, 3).")

    while True:
        raw_projects = input(
            "Enter number of projects OR project names (comma-separated): "
        ).strip()
        if raw_projects.startswith("-"):
            print("Project count cannot be negative. Try again.")
            continue
        project_count, project_names = parse_projects(raw_projects)
        break

    return role, skills, experience, project_count, project_names


def analyze_resume(role, user_skills, experience_years, project_count):
    required = role["skills"]
    user_set = set(user_skills)
    required_set = set(required)

    matched_skills = [s for s in required if s in user_set]
    missing_skills = [s for s in required if s not in user_set]
    bonus_skills = [s for s in user_skills if s not in required_set]

    skills_score = round((len(matched_skills) / len(required)) * MAX_SKILLS_SCORE, 1)
    experience_score = round(
        min(experience_years / TARGET_EXPERIENCE_YEARS, 1.0) * MAX_EXPERIENCE_SCORE, 1
    )
    projects_score = round(
        min(project_count / TARGET_PROJECT_COUNT, 1.0) * MAX_PROJECTS_SCORE, 1
    )
    total_score = round(skills_score + experience_score + projects_score, 1)

    if total_score >= 85:
        grade = "A (Interview Ready)"
    elif total_score >= 70:
        grade = "B (Strong Candidate)"
    elif total_score >= 50:
        grade = "C (Needs Improvement)"
    else:
        grade = "D (Major Gaps)"

    suggestions = []
    if missing_skills:
        top_missing = ", ".join(format_skill(s) for s in missing_skills[:4])
        suggestions.append(
            f"Learn and add missing core skills for {role['name']}: {top_missing}."
        )
    if experience_years < 2:
        suggestions.append(
            "Boost practical experience via internships, freelance work, or open-source contributions."
        )
    elif experience_years < 5:
        suggestions.append(
            "Quantify impact in your experience bullets (e.g., latency reduced by 30%, users served)."
        )
    if project_count < TARGET_PROJECT_COUNT:
        needed = TARGET_PROJECT_COUNT - project_count
        suggestions.append(
            f"Build {needed} more deployed project(s) with clean READMEs, tests, and live demos."
        )
    if not bonus_skills and matched_skills:
        suggestions.append(
            "Add differentiating tools or domain skills (e.g., CI/CD, cloud basics, system design)."
        )
    if not suggestions:
        suggestions.append(
            "Your resume profile is well-rounded! Tailor keywords to each specific job description."
        )

    return {
        "role_name": role["name"],
        "skills_score": skills_score,
        "experience_score": experience_score,
        "projects_score": projects_score,
        "total_score": total_score,
        "grade": grade,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "bonus_skills": bonus_skills,
        "experience_years": experience_years,
        "project_count": project_count,
        "suggestions": suggestions,
    }


def render_bar(score, maximum, width=20):
    ratio = 0 if maximum == 0 else min(max(score / maximum, 0.0), 1.0)
    filled = int(round(ratio * width))
    return "[" + "#" * filled + "-" * (width - filled) + "]"


def build_report(result, project_names):
    lines = [
        "=" * 60,
        "              RESUME ANALYSIS REPORT",
        "=" * 60,
        f"Timestamp     : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"Target Role   : {result['role_name']}",
        f"Overall Grade : {result['grade']}",
        "",
        "Score Breakdown:",
        f"  Skills      : {render_bar(result['skills_score'], MAX_SKILLS_SCORE)} "
        f"{result['skills_score']:>4.1f} / {MAX_SKILLS_SCORE}",
        f"  Experience  : {render_bar(result['experience_score'], MAX_EXPERIENCE_SCORE)} "
        f"{result['experience_score']:>4.1f} / {MAX_EXPERIENCE_SCORE} ({result['experience_years']:g} yrs)",
        f"  Projects    : {render_bar(result['projects_score'], MAX_PROJECTS_SCORE)} "
        f"{result['projects_score']:>4.1f} / {MAX_PROJECTS_SCORE} ({result['project_count']} projects)",
        "-" * 60,
        f"  TOTAL SCORE : {render_bar(result['total_score'], 100)} {result['total_score']:>4.1f} / 100",
        "-" * 60,
    ]

    matched = ", ".join(format_skill(s) for s in result["matched_skills"]) or "None"
    missing = ", ".join(format_skill(s) for s in result["missing_skills"]) or "None"
    lines.append(f"\nMatched Skills : {matched}")
    lines.append(f"Missing Skills : {missing}")
    if result["bonus_skills"]:
        bonus = ", ".join(format_skill(s) for s in result["bonus_skills"])
        lines.append(f"Bonus Skills   : {bonus}")
    if project_names:
        lines.append(f"Projects Listed: {', '.join(project_names)}")

    lines.append("\nImprovement Suggestions:")
    for idx, tip in enumerate(result["suggestions"], 1):
        lines.append(f"  {idx}. {tip}")

    lines.append("=" * 60)
    return "\n".join(lines)


def save_report(report, filepath="output.txt"):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(f"\nReport saved to {filepath}")


def main():
    role, skills, experience, project_count, project_names = get_user_input()
    result = analyze_resume(role, skills, experience, project_count)
    print()
    report = build_report(result, project_names)
    print(report)
    save_report(report)


if __name__ == "__main__":
    main()
