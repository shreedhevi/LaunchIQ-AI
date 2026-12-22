
import re
from pypdf import PdfReader


# 1. EXTRACT TEXT FROM PDF
def extract_resume_text(uploaded_file):
    try:
        uploaded_file.seek(0)
        reader = PdfReader(uploaded_file)

        resume_text = ""

        for page in reader.pages:
            page_text = page.extract_text() or ""
            resume_text += page_text + "\n"

        return resume_text

    except Exception as error:
        raise ValueError(f"Unable to read this PDF: {error}")


# 2. SKILL DATABASE
SKILL_DATABASE = [
    "Python", "Java", "C++", "C", "SQL",
    "HTML", "CSS", "JavaScript",
    "Machine Learning", "Deep Learning",
    "Artificial Intelligence", "Data Science",
    "TensorFlow", "PyTorch", "Scikit-learn",
    "Pandas", "NumPy", "Matplotlib",
    "Power BI", "Tableau", "MySQL", "MongoDB",
    "Firebase", "Flask", "Django", "Streamlit",
    "Git", "GitHub", "AWS", "Azure",
    "Google Cloud", "Data Structures", "Algorithms",
    "Natural Language Processing", "Computer Vision",
    "Docker", "Kubernetes", "Linux", "Jenkins",
    "Selenium", "Manual Testing", "Automation Testing",
    "Cybersecurity", "Networking", "Operating Systems",
    "Excel", "Statistics", "React", "Node.js"
]


# 3. EXTRACT SKILLS
def extract_skills(resume_text):
    found_skills = []
    text = resume_text.lower()

    for skill in SKILL_DATABASE:
        pattern = r"(?<!\w)" + re.escape(skill.lower()) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


# 4. ROLE-WISE REQUIRED SKILLS
ROLE_SKILLS = {
    "Software Developer": [
        "Python", "Java", "C++", "SQL",
        "Data Structures", "Algorithms", "Git", "GitHub"
    ],

    "Python Developer": [
        "Python", "SQL", "Flask", "Django",
        "Git", "GitHub", "Data Structures"
    ],

    "Java Developer": [
        "Java", "SQL", "Data Structures",
        "Algorithms", "Git", "GitHub"
    ],

    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "Node.js", "SQL", "Git", "GitHub"
    ],

    "AI Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Artificial Intelligence", "TensorFlow",
        "PyTorch", "SQL", "Data Structures"
    ],

    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Scikit-learn", "TensorFlow", "PyTorch",
        "SQL", "Data Science"
    ],

    "Data Scientist": [
        "Python", "SQL", "Pandas", "NumPy",
        "Machine Learning", "Statistics",
        "Data Science", "Matplotlib"
    ],

    "Data Analyst": [
        "Python", "SQL", "Pandas", "NumPy",
        "Power BI", "Tableau", "Matplotlib", "Excel"
    ],

    "Cloud Engineer": [
        "AWS", "Azure", "Google Cloud",
        "Linux", "Networking", "Docker", "Kubernetes"
    ],

    "DevOps Engineer": [
        "Linux", "Git", "GitHub", "Docker",
        "Kubernetes", "Jenkins", "AWS", "Python"
    ],

    "Cybersecurity Analyst": [
        "Cybersecurity", "Networking", "Linux",
        "Python", "Operating Systems", "SQL"
    ],

    "Automation Test Engineer": [
        "Python", "Java", "Selenium",
        "Automation Testing", "Manual Testing",
        "SQL", "Git", "GitHub"
    ]
}


# 5. RESUME SECTION DETECTION
def detect_resume_sections(resume_text):

    sections = {
        "Education": r"\b(education|academic qualification)\b",
        "Technical Skills": r"\b(technical skills|skills|programming languages)\b",
        "Projects": r"\b(projects|academic projects)\b",
        "Internships / Experience": r"\b(internship|experience|work experience)\b",
        "Certifications": r"\b(certifications|certificates)\b",
        "Achievements": r"\b(achievements|awards|accomplishments)\b"
    }

    detected = []
    missing = []

    for section, pattern in sections.items():
        if re.search(pattern, resume_text, re.IGNORECASE):
            detected.append(section)
        else:
            missing.append(section)

    return {
        "detected": detected,
        "missing": missing
    }


# 6. RESUME ANALYSIS
def analyze_resume(resume_text, target_role):

    found_skills = extract_skills(resume_text)

    required_skills = ROLE_SKILLS.get(target_role, [])

    matched_skills = [
        skill for skill in required_skills
        if skill in found_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in found_skills
    ]

    score = (
        len(matched_skills) / len(required_skills) * 100
        if required_skills else 0
    )

    section_analysis = detect_resume_sections(resume_text)

    suggestions = []

    if not resume_text.strip():
        suggestions.append(
            "No readable text found. Upload a text-based PDF."
        )

    else:
        if len(resume_text.split()) < 100:
            suggestions.append(
                "Add more relevant details about your skills, education and projects."
            )

        if section_analysis["missing"]:
            suggestions.append(
                "Consider adding these resume sections: "
                + ", ".join(section_analysis["missing"])
            )

        if missing_skills:
            suggestions.append(
                "Improve these role-related skills: "
                + ", ".join(missing_skills)
            )

        if not suggestions:
            suggestions.append(
                "Good job! Continue improving your projects and achievements."
            )

    
    project_analysis = generate_project_feedback(resume_text)

    return {
        "score": round(score, 1),
        "found_skills": found_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "required_skills": required_skills,
        "suggestions": suggestions,
        "detected_sections": section_analysis["detected"],
        "missing_sections": section_analysis["missing"],
        "project_descriptions": project_analysis["project_descriptions"],
        "project_feedback": project_analysis["feedback"]
    }



# 7. EXTRACT PROJECT DESCRIPTIONS
def extract_project_descriptions(resume_text):

    lines = resume_text.splitlines()
    project_lines = []
    inside_projects = False

    stop_sections = [
        "education",
        "technical skills",
        "skills",
        "internship",
        "experience",
        "certifications",
        "achievements",
        "awards"
    ]

    for line in lines:

        clean_line = line.strip()
        lower_line = clean_line.lower()

        if re.match(
            r"^(projects|academic projects)\s*:?\s*$",
            lower_line
        ):
            inside_projects = True
            continue

        if inside_projects:

            if any(
                re.match(
                    r"^" + re.escape(section) + r"\s*:?\s*$",
                    lower_line
                )
                for section in stop_sections
            ):
                break

            if clean_line:

                # Remove bullet symbols
                clean_line = re.sub(
                    r"^[•●▪\-*]\s*",
                    "",
                    clean_line
                )

                # Join wrapped lines with previous line
                if (
                    project_lines
                    and clean_line[0].islower()
                ):
                    project_lines[-1] += " " + clean_line

                else:
                    project_lines.append(clean_line)

    return project_lines


# 8. PROJECT DESCRIPTION FEEDBACK
def generate_project_feedback(resume_text):

    project_descriptions = extract_project_descriptions(resume_text)

    feedback = []

    if not project_descriptions:
        return {
            "project_descriptions": [],
            "feedback": [
                "No project descriptions were detected. Add a Projects section to your resume."
            ]
        }

    description_text = " ".join(project_descriptions)
    lower_text = description_text.lower()

    if len(description_text.split()) < 20:
        feedback.append(
            "Your project description is too short. Explain the project in more detail."
        )

    if not any(
        word in lower_text
        for word in ["developed", "built", "created", "designed", "implemented"]
    ):
        feedback.append(
            "Mention your contribution using action words like Developed, Built, Created or Implemented."
        )

    technologies = extract_skills(description_text)

    if not technologies:
        feedback.append(
            "Mention the programming languages, frameworks or tools used in your project."
        )

    if not any(
        word in lower_text
        for word in ["feature", "function", "system", "application", "platform"]
    ):
        feedback.append(
            "Explain the main features or functionality of your project."
        )

    if not any(
        word in lower_text
        for word in ["problem", "solution", "improve", "reduce", "help", "result", "impact"]
    ):
        feedback.append(
            "Explain what problem your project solves or what benefit it provides."
        )

    if not feedback:
        feedback.append(
            "Good job! Your project description includes useful details. Keep it clear and specific."
        )

    return {
        "project_descriptions": project_descriptions,
        "feedback": feedback
    }
