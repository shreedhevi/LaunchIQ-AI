from services.pdf_report import generate_resume_report
from services.roles import ROLE_OPTIONS

from services.resume_analyzer import (
    extract_resume_text,
    analyze_resume
)

from services.recommendation_engine import generate_roadmap
import streamlit as st

from services.assessment import (
    get_assessment_questions,
    calculate_results,
    get_targeted_questions
)

from services.skill_analyzer import analyze_skill_gaps

from database.db import (
    create_tables,
    save_student,
    get_latest_student,
    save_assessment,
    save_task_progress,
    get_completed_tasks
)


# --------------------------------------------------
# SAVE TASK COMPLETION
# --------------------------------------------------

def update_task_progress(student_id, task_key):
    completed = st.session_state.get(task_key, False)

    save_task_progress(
        student_id,
        task_key,
        completed
    )

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="LaunchIQ AI",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
#  - CUSTOM UI DESIGN
#LaunchIQ AI --------------------------------------------------

st.markdown("""
<style>

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #123B3A;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Main page headings */
h1, h2, h3 {
    color: #123B3A;
}

/* Buttons */
.stButton > button {
    background-color: #176B63;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 8px 18px;
    font-weight: 600;
}

/* Button hover */
.stButton > button:hover {
    background-color: #72C9AE;
    color: #123B3A;
    border: none;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #F7FBF9;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #D5EAE0;
}

/* Section dividers */
hr {
    border-color: #B8D8C9;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

create_tables()

if "student_profile" not in st.session_state:
    st.session_state.student_profile = get_latest_student()

if "assessment_results" not in st.session_state:
    st.session_state.assessment_results = None

if "targeted_questions" not in st.session_state:
    st.session_state.targeted_questions = None

if "targeted_assessment_results" not in st.session_state:
    st.session_state.targeted_assessment_results = None


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🎓 LaunchIQ AI")
st.sidebar.write("Your Career Growth Partner")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "My Profile",
        "Skill Analysis",
        "Learning Roadmap",
        "Progress Tracker",
        "Resume Analysis"
    ]
)


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.title("Welcome to LaunchIQ AI👋")

    st.write(
        "Intelligent Personalized Campus Placement Preparation Platform"
    )

    st.divider()

    st.subheader("Your Preparation Overview")

    profile = st.session_state.student_profile
    results = st.session_state.assessment_results

    skills_identified = 0
    completed_count = 0
    total_tasks = 0
    progress_percentage = 0

    if profile:

        # Count identified skills from the assessment
        if results:
            skills_identified = len(
                results["category_scores"]
            )

            # Generate the student's roadmap
            analysis = analyze_skill_gaps(
                results,
                profile["target_role"]
            )

            roadmap = generate_roadmap(
                profile["target_role"],
                analysis
            )

            completed_tasks = get_completed_tasks(
                profile["id"]
            )

            # Count all roadmap tasks
            for index, item in enumerate(roadmap):

                for plan in item["learning_plan"]:

                    for task_index, task in enumerate(plan["tasks"]):

                        task_key = (
                            f"roadmap_{index}_"
                            f"{item['category']}_{task_index}"
                        )

                        total_tasks += 1

                        if task_key in completed_tasks:
                            completed_count += 1

            # Calculate progress percentage
            if total_tasks > 0:
                progress_percentage = (
                    completed_count / total_tasks
                ) * 100

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Skills Identified",
            skills_identified
        )

    with col2:
        st.metric(
            "Tasks Completed",
            f"{completed_count}/{total_tasks}"
        )

    with col3:
        st.metric(
            "Preparation Progress",
            f"{progress_percentage:.1f}%"
        )

    st.progress(progress_percentage / 100)

    st.divider()

    st.subheader("Start Your Career Journey")

    if not profile:
        st.info(
            "Complete your student profile to receive "
            "personalized recommendations."
        )
    elif not results:
        st.info(
            "Complete your skill assessment to view "
            "your preparation progress."
        )
    else:
        st.success(
            f"Your target role is {profile['target_role']}!"
        )

    st.write("### Your Career Goal")

    current_role = (
        profile.get("target_role")
        if profile and profile.get("target_role") in ROLE_OPTIONS
        else ROLE_OPTIONS[0]
    )

    career = st.selectbox(
        "Select your target job role",
        ROLE_OPTIONS,
        index=ROLE_OPTIONS.index(current_role)
    )

    if st.button("Save Career Goal"):
        if not profile:
            st.warning("Please complete your student profile first.")
        else:
            updated_profile = dict(profile)
            updated_profile["target_role"] = career

            save_student(
                updated_profile,
                student_id=profile["id"]
            )

            st.session_state.student_profile = updated_profile
            st.success(f"Your target role has been saved as {career}!")


# --------------------------------------------------
# MY PROFILE
# --------------------------------------------------

elif page == "My Profile":

    st.title("👤 My Student Profile")

    st.write(
        "Enter your details to personalize your placement preparation."
    )

    existing = st.session_state.student_profile or {}

    with st.form("student_profile_form"):

        st.subheader("Personal Details")

        name = st.text_input(
            "Full Name",
            value=existing.get("name", "")
        )

        college = st.text_input(
            "College Name",
            value=existing.get("college", "")
        )

        degree_options = [
            "B.E.",
            "B.Tech",
            "B.Sc",
            "M.E.",
            "M.Tech",
            "Other"
        ]

        degree = st.selectbox(
            "Degree",
            degree_options,
            index=degree_options.index(existing["degree"])
            if existing.get("degree") in degree_options else 0
        )

        department = st.text_input(
            "Department",
            value=existing.get("department", "")
        )

        year_options = [
            "1st Year",
            "2nd Year",
            "3rd Year",
            "4th Year"
        ]

        year = st.selectbox(
            "Current Year",
            year_options,
            index=year_options.index(existing["year"])
            if existing.get("year") in year_options else 0
        )

        st.divider()

        st.subheader("Technical Details")

        programming_options = [
            "Python",
            "Java",
            "C",
            "C++",
            "JavaScript",
            "TypeScript",
            "C#",
            "PHP",
            "R",
            "Ruby",
            "Go",
            "Kotlin",
            "Swift",
            "SQL"
        ]

        programming = st.multiselect(
            "Programming Languages",
            programming_options,
            default=[
                language
                for language in existing.get("programming", [])
                if language in programming_options
            ]
        )

        skill_options = [
            # Programming
            "Python",
            "Java",
            "C",
            "C++",
            "JavaScript",
            "TypeScript",
            "SQL",
            "R",

            # AI and Machine Learning
            "Artificial Intelligence",
            "Machine Learning",
            "Deep Learning",
            "Natural Language Processing",
            "Computer Vision",
            "Generative AI",
            "Large Language Models",
            "Prompt Engineering",
            "TensorFlow",
            "PyTorch",
            "Scikit-learn",

            # Data Science and Analytics
            "Data Science",
            "Data Analysis",
            "Data Visualization",
            "Pandas",
            "NumPy",
            "Matplotlib",
            "Excel",
            "Power BI",
            "Tableau",
            "Statistics",

            # Web Development
            "HTML",
            "CSS",
            "React",
            "Node.js",
            "Django",
            "Flask",
            "Streamlit",
            "REST API",

            # Database
            "Database Management",
            "MySQL",
            "SQLite",
            "MongoDB",
            "Oracle",

            # Cloud and DevOps
            "Cloud Computing",
            "AWS",
            "Microsoft Azure",
            "Google Cloud",
            "Docker",
            "Kubernetes",
            "Linux",
            "Git",
            "GitHub",
            "CI/CD",

            # Cybersecurity
            "Cybersecurity",
            "Network Security",
            "Cryptography",
            "Ethical Hacking",

            # Software Testing
            "Software Testing",
            "Manual Testing",
            "Automation Testing",
            "Selenium",
            "PyTest",

            # Other technical skills
            "Data Structures",
            "Algorithms",
            "Object-Oriented Programming",
            "Operating Systems",
            "Computer Networks",
            "Problem Solving"
        ]

        skills = st.multiselect(
            "Technical Skills (Known or Currently Learning)",
            skill_options,
            default=[
                skill for skill in existing.get("skills", [])
                if skill in skill_options
            ]
        )

  
        projects = st.text_area(
            "Your Projects",
            value=existing.get("projects", ""),
            placeholder="Enter your project names and descriptions..."
        )

        role_options = ROLE_OPTIONS

        target_role = st.selectbox(
            "Your Target Job Role",
            role_options,
            index=role_options.index(existing["target_role"])
            if existing.get("target_role") in role_options else 0
        )

        submitted = st.form_submit_button("Save My Profile")

    if submitted:

        if (
            not name.strip()
            or not college.strip()
            or not department.strip()
        ):

            st.error(
                "Please fill in your name, college and department."
            )

        else:

            profile = {
                "name": name.strip(),
                "college": college.strip(),
                "degree": degree,
                "department": department.strip(),
                "year": year,
                "programming": programming,
                "skills": skills,
                "projects": projects,
                "target_role": target_role
            }

            student_id = save_student(
                profile,
                student_id=existing.get("id")
            )

            profile["id"] = student_id

            st.session_state.student_profile = profile

            st.success(
                "Your profile has been saved permanently!"
            )

    # Display saved profile

    if st.session_state.student_profile is not None:

        profile = st.session_state.student_profile

        st.divider()
        st.subheader("Your Saved Profile")

        st.write("**Name:**", profile["name"])
        st.write("**College:**", profile["college"])
        st.write("**Degree:**", profile["degree"])
        st.write("**Department:**", profile["department"])
        st.write("**Year:**", profile["year"])

        st.write(
            "**Programming Languages:**",
            ", ".join(profile["programming"]) or "Not added"
        )

        st.write(
            "**Technical Skills:**",
            ", ".join(profile["skills"]) or "Not added"
        )

        st.write(
            "**Projects:**",
            profile["projects"] or "Not added"
        )

        st.write(
            "**Target Role:**",
            profile["target_role"]
        )


# --------------------------------------------------
# SKILL ANALYSIS AND ASSESSMENT
# --------------------------------------------------

elif page == "Skill Analysis":

    st.title("📝 Skill Assessment")

    
    profile = st.session_state.student_profile
    if not profile:
        st.warning("Please save your student profile first.")
    else:
        assessment_questions = get_assessment_questions(
            profile["target_role"]
        )


        st.info(
            f"{len(assessment_questions)} questions | Role-based assessment"
        )

        # INITIAL ASSESSMENT

        with st.form("full_skill_assessment"):

            user_answers = {}

            for index, question in enumerate(assessment_questions):

                st.subheader(f"Question {index + 1}")

                st.caption(
                    f'{question["category"]} | {question["level"]}'
                )

                st.write(question["question"])

                user_answers[index] = st.radio(
                    "Select your answer:",
                    question["options"],
                    index=None,
                    key=f"question_{index}"
                )

                st.divider()

            submitted = st.form_submit_button(
                "Submit Assessment",
                use_container_width=True
            )

        if submitted:

            unanswered = [
                index
                for index, answer in user_answers.items()
                if answer is None
            ]

            if unanswered:

                st.error(
                    f"You have {len(unanswered)} unanswered questions. "
                    "Please answer all questions."
                )

            else:
                results = calculate_results(
                    assessment_questions,
                    user_answers
                )

                save_assessment(
                    profile["id"],
                    results["score"],
                    results["total"],
                    user_answers
                )

                st.session_state.assessment_results = results

                # Reset previous targeted assessment
                st.session_state.targeted_questions = None
                st.session_state.targeted_assessment_results = None

                st.success(
                    "Your assessment has been submitted!"
                )

        # DISPLAY INITIAL ASSESSMENT REPORT

        if st.session_state.assessment_results is not None:

            results = st.session_state.assessment_results

            st.divider()
            st.header("📊 Your Assessment Report")

            score = results["score"]
            total = results["total"]

            percentage = (score / total) * 100

            st.metric(
                "Total Score",
                f"{score}/{total}"
            )

            st.progress(percentage / 100)

            st.write(
                f"Overall Performance: {percentage:.1f}%"
            )

            # CATEGORY-WISE RESULTS

            st.subheader("Category-wise Results")

            for category, data in results["category_scores"].items():

                category_percentage = (
                    data["correct"] / data["total"]
                ) * 100

                st.write(
                    f'{category}: {data["correct"]}/{data["total"]} '
                    f'({category_percentage:.1f}%)'
                )

                st.progress(category_percentage / 100)

            # DIFFICULTY-WISE RESULTS

            st.subheader("Difficulty-wise Results")

            for level, data in results["level_scores"].items():

                st.write(
                    f'{level}: {data["correct"]}/{data["total"]}'
                )

            # SKILL GAP ANALYSIS

            st.divider()
            st.header("🎯 Your Skill Gap Analysis")

            analysis = analyze_skill_gaps(
                results,
                profile["target_role"]
            )

            st.write(
                f"Target Job Role: **{analysis['target_role']}**"
            )

            # STRENGTHS

            st.subheader("💪 Your Strengths")

            if analysis["strengths"]:

                for item in analysis["strengths"]:

                    st.success(
                        f"{item['category']}: "
                        f"{item['score']}% "
                        f"(Target: {item['required']}%)"
                    )

            else:

                st.info(
                    "You have not yet met the initial target "
                    "in any assessed category."
                )

            # IMPROVEMENT AREAS

            st.subheader("📌 Areas to Improve")

            if analysis["improvement_areas"]:

                for item in analysis["improvement_areas"]:

                    st.warning(
                        f"{item['category']}: "
                        f"Current {item['score']}% | "
                        f"Target {item['required']}% | "
                        f"Gap {item['gap']}%"
                    )

            else:

                st.success(
                    "You have met all assessed category targets!"
                )

            # TOPIC GAPS

            st.subheader("📚 Topics to Practise")

            if analysis["topic_gaps"]:

                for item in analysis["topic_gaps"]:

                    st.write(
                        f"**{item['topic']}** — "
                        f"{item['score']}% "
                        f"({item['questions']} question)"
                    )

            else:

                st.success(
                    "No incorrect topic answers in this assessment."
                )

            # LEARNING RECOMMENDATIONS

            st.subheader("💡 Learning Recommendations")

            if analysis["recommendations"]:

                for item in analysis["recommendations"]:

                    st.write(
                        f"**{item['category']} — "
                        f"{item['priority']} Priority**"
                    )

                    st.write(
                        "Topics to practise: "
                        + (
                            ", ".join(item["topics_to_improve"])
                            or "Review and strengthen this category"
                        )
                    )

            else:

                st.success(
                    "You have met the initial requirements "
                    "for your selected role."
                )

            # --------------------------------------------------
            # TARGETED SKILL ASSESSMENT
            # --------------------------------------------------

            st.divider()
            st.header("🔍 Targeted Skill Assessment")

            if analysis["improvement_areas"]:

                weak_categories = [
                    item["category"]
                    for item in analysis["improvement_areas"]
                ]

                if st.session_state.targeted_questions is None:

                    st.write(
                        "We identified areas that need improvement "
                        "for your selected job role."
                    )

                    st.write(
                        "**Categories:** " + ", ".join(weak_categories)
                    )

                    st.info(
                        "Take 5 additional questions for each identified "
                        "category to get a more detailed assessment."
                    )

                    if st.button(
                        "Start Targeted Assessment",
                        key="start_targeted_assessment"
                    ):

                        st.session_state.targeted_questions = (
                            get_targeted_questions(
                                weak_categories,
                                st.session_state.assessment_results
                            )
                        )


                        st.session_state.targeted_assessment_results = None

                        st.rerun()

                # DISPLAY TARGETED QUESTIONS

                if st.session_state.targeted_questions:

                    targeted_questions = (
                        st.session_state.targeted_questions
                    )

                    st.subheader("Additional Practice Questions")

                    with st.form("targeted_assessment_form"):

                        targeted_answers = {}

                        for index, question in enumerate(targeted_questions):

                            st.write(f"**Question {index + 1}**")

                            st.caption(
                                f'{question["category"]} | '
                                f'{question["topic"]} | '
                                f'{question["level"]}'
                            )

                            st.write(question["question"])

                            targeted_answers[index] = st.radio(
                                "Choose your answer:",
                                question["options"],
                                index=None,
                                key=f"targeted_question_{index}"
                            )

                            st.divider()

                        targeted_submitted = st.form_submit_button(
                            "Submit Targeted Assessment",
                            use_container_width=True
                        )

                    if targeted_submitted:

                        unanswered = [
                            index
                            for index, answer in targeted_answers.items()
                            if answer is None
                        ]

                        if unanswered:

                            st.error(
                                f"You have {len(unanswered)} unanswered "
                                "questions. Please answer all questions."
                            )

                        else:

                            targeted_results = calculate_results(
                                targeted_questions,
                                targeted_answers
                            )

                            save_assessment(
                                profile["id"],
                                targeted_results["score"],
                                targeted_results["total"],
                                targeted_answers
                            )

                            st.session_state.targeted_assessment_results = (
                                targeted_results
                            )

                            st.success(
                                "Targeted assessment submitted successfully!"
                            )

                    # DISPLAY TARGETED RESULTS

                    targeted_results = (
                        st.session_state.targeted_assessment_results
                    )

                    if targeted_results:

                        st.divider()

                        st.subheader(
                            "🎯 Targeted Assessment Results"
                        )

                        st.metric(
                            "Additional Assessment Score",
                            f'{targeted_results["score"]}/'
                            f'{targeted_results["total"]}'
                        )

                        targeted_percentage = (
                            targeted_results["score"]
                            / targeted_results["total"]
                        ) * 100

                        st.progress(targeted_percentage / 100)

                        st.write(
                            f"Performance: {targeted_percentage:.1f}%"
                        )

                        # CATEGORY PERFORMANCE

                        st.subheader("Category Performance")

                        for category, data in (
                            targeted_results["category_scores"].items()
                        ):

                            st.write(
                                f'{category}: '
                                f'{data["correct"]}/{data["total"]}'
                            )

                        # TOPIC-WISE REVIEW

                        st.subheader("Topic-wise Review")

                        for detail in targeted_results["details"]:

                            if detail["is_correct"]:

                                st.success(
                                    f'{detail["topic"]}: Correct'
                                )

                            else:

                                st.error(
                                    f'{detail["topic"]}: Needs more practice'
                                )

                            st.caption(detail["explanation"])

            else:

                st.success(
                    "You have met the initial category targets "
                    "for your selected role. No targeted assessment "
                    "is currently required."
                )

            # REVIEW INITIAL ASSESSMENT ANSWERS

            st.divider()
            st.subheader("Review Your Initial Assessment Answers")

            for index, detail in enumerate(results["details"]):

                st.write(
                    f'**Question {index + 1}:** '
                    f'{detail["question"]}'
                )

                if detail["is_correct"]:

                    st.success("Correct answer!")

                else:

                    st.error(
                        f"Your answer: {detail.get('user_answer', 'Not available')}"
                    )



                    st.write(
                        f'Correct answer: {detail["correct_answer"]}'
                    )

                st.caption(detail.get("explanation", "No explanation available."))

                st.divider()


# --------------------------------------------------
# LEARNING ROADMAP
# --------------------------------------------------

# --------------------------------------------------
# LEARNING ROADMAP
# --------------------------------------------------

elif page == "Learning Roadmap":

    st.title("Your Personalized Learning Roadmap")

    st.write(
        "A structured learning journey designed around "
        "your career goal and assessment performance."
    )

    profile = st.session_state.student_profile
    results = st.session_state.assessment_results

    if not profile:

        st.warning(
            "Please complete your student profile first."
        )

    elif results is None:

        st.info(
            "Please complete your initial skill assessment "
            "to generate your personalized roadmap."
        )

    else:

        analysis = analyze_skill_gaps(
            results,
            profile["target_role"]
        )

        roadmap = generate_roadmap(
            profile["target_role"],
            analysis
        )

        st.divider()

        # CAREER GOAL

        st.header("Your Career Goal")

        st.markdown(
            f"**Target Role:** {profile['target_role']}"
        )

        st.write(
            "Your learning roadmap is prioritized based "
            "on your assessment performance."
        )

        st.divider()

        # ROADMAP SUMMARY

        high_priority = sum(
            1 for item in roadmap
            if item["priority"] == "High"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Learning Areas", len(roadmap))

        with col2:
            st.metric("High Priority Areas", high_priority)

        with col3:
            st.metric("Target Role", profile["target_role"])

        st.divider()

        # COMPLETE LEARNING JOURNEY

        st.header("Your Complete Career Learning Journey")

        st.write(
            "Follow each learning stage, practise the concepts, "
            "complete projects and monitor your progress."
        )

        # DISPLAY PERSONALIZED ROADMAP

        for index, item in enumerate(roadmap):

            st.divider()

            st.markdown(
                f"## Stage {index + 1}: {item['category']}"
            )

            # PRIORITY DISPLAY

            priority = item.get("priority", "Core Learning")

            if priority == "High":
                st.error("High Priority – Needs Improvement")

            elif priority == "Medium":
                st.warning("Medium Priority – Needs Practice")

            elif priority == "Maintain":
                st.success("Maintain and Strengthen")

            elif priority == "Advanced Practice":
                st.success("Advanced Practice")

            else:
                st.info("Core Learning – Not directly assessed")

            # ASSESSMENT SCORE

            score = item.get("score")
            required = item.get("required", 70)

            if score is None:
                st.markdown(
                    f"**Assessment Score:** Not assessed "
                    f"| **Target:** {required}%"
                )

            else:
                st.markdown(
                    f"**Assessment Score:** {score:.1f}% "
                    f"| **Target:** {required}%"
                )

            # DISPLAY EACH LEARNING PLAN

            for plan_index, plan in enumerate(item["learning_plan"]):

                st.markdown(
                    f"### {plan['topic']}"
                )

                # LEVEL AND DURATION

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(
                        f"**Learning Level**  \n"
                        f"{plan.get('level', 'Not specified')}"
                    )

                with col2:
                    st.markdown(
                        f"**Estimated Duration**  \n"
                        f"{plan.get('duration', 'Self-paced')}"
                    )

                # CONCEPTS

                subtopics = plan.get("subtopics", [])

                if subtopics:

                    st.markdown("#### Concepts to Learn")

                    for subtopic in subtopics:
                        st.markdown(f"- {subtopic}")

                # LEARNING TASKS

                st.markdown("#### Learning Tasks")

                completed_task_keys = get_completed_tasks(
                    profile["id"]
                )

                tasks = plan.get("tasks", [])

                for task_index, task in enumerate(tasks):

                    task_key = (
                        f"roadmap_{index}_{plan_index}_"
                        f"{item['category']}_{task_index}"
                    )

                    st.checkbox(
                        task,
                        value=task_key in completed_task_keys,
                        key=task_key,
                        on_change=update_task_progress,
                        args=(profile["id"], task_key)
                    )

                # TOPIC PROGRESS

                total_tasks = len(tasks)

                completed_count = sum(
                    1
                    for task_index in range(total_tasks)
                    if (
                        f"roadmap_{index}_{plan_index}_"
                        f"{item['category']}_{task_index}"
                    ) in completed_task_keys
                )

                completion_percentage = (
                    (completed_count / total_tasks) * 100
                    if total_tasks > 0 else 0
                )

                st.markdown(
                    f"**Task Completion:** "
                    f"{completed_count} of {total_tasks}"
                )

                st.progress(completion_percentage / 100)

                st.caption(
                    f"{completion_percentage:.1f}% completed"
                )

                # HANDS-ON PRACTICE

                practice_tasks = plan.get("practice", [])

                if practice_tasks:

                    st.markdown("#### Hands-on Practice")

                    for practice_task in practice_tasks:
                        st.markdown(f"- {practice_task}")

                # TOPIC ASSESSMENT

                assessments = plan.get("assessment", [])

                if assessments:

                    st.markdown("#### Topic Assessment")

                    for assessment in assessments:
                        st.markdown(f"- {assessment}")

                # RECOMMENDED RESOURCE

                st.markdown("#### Recommended Resource")

                st.write(
                    plan.get("resource", "Not specified")
                )

                # PRACTICAL PROJECT

                st.markdown("#### Practical Project")

                st.write(
                    plan.get("project", "Not specified")
                )

                st.divider()

        st.info(
            "Complete the learning tasks, practise the concepts "
            "and build the recommended projects to strengthen "
            "your career skills."
        )

elif page == "Progress Tracker":
    st.title("📈 Your Preparation Progress")

    st.write(
        "Track your learning activities and monitor "
        "your placement preparation journey."
    )

    profile = st.session_state.student_profile
    results = st.session_state.assessment_results

    if not profile:

        st.warning("Please complete your student profile first.")

    elif results is None:

        st.info(
            "Please complete your skill assessment "
            "to view your preparation progress."
        )

    else:

        # Generate the personalized roadmap

        analysis = analyze_skill_gaps(
            results,
            profile["target_role"]
        )

        roadmap = generate_roadmap(
            profile["target_role"],
            analysis
        )

        completed_tasks = get_completed_tasks(
            profile["id"]
        )

        total_tasks = 0
        completed_count = 0
        category_progress = {}

        # Calculate category-wise progress

        for index, item in enumerate(roadmap):

            category_total = 0
            category_completed = 0

            for plan_index, plan in enumerate(item["learning_plan"]):
                for task_index, task in enumerate(plan["tasks"]):
                    task_key = (
                        f"roadmap_{index}_{plan_index}_"
                        f"{item['category']}_{task_index}"
                    )

                    total_tasks += 1
                    category_total += 1

                    if task_key in completed_tasks:

                        completed_count += 1
                        category_completed += 1

            if category_total > 0:

                category_progress[item["category"]] = (
                    category_completed / category_total
                ) * 100

        pending_tasks = total_tasks - completed_count

        overall_progress = (
            completed_count / total_tasks * 100
            if total_tasks > 0 else 0
        )

        st.divider()

        # OVERALL METRICS

        st.subheader("Your Overall Progress")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Tasks",
                total_tasks
            )

        with col2:
            st.metric(
                "Completed Tasks",
                completed_count
            )

        with col3:
            st.metric(
                "Pending Tasks",
                pending_tasks
            )

        st.divider()

        # OVERALL PROGRESS BAR

        st.subheader("🎯 Overall Preparation Progress")

        st.progress(overall_progress / 100)

        st.write(
            f"**{overall_progress:.1f}% Completed**"
        )

        st.write(
            f"You have completed {completed_count} "
            f"out of {total_tasks} learning tasks."
        )

        st.divider()

        # CATEGORY-WISE PROGRESS

        st.subheader("📊 Category-wise Progress")

        for category, percentage in category_progress.items():

            st.write(f"**{category}**")

            st.progress(percentage / 100)

            st.caption(
                f"{percentage:.1f}% completed"
            )

        st.divider()

        # PROGRESS CHART

        st.subheader("📈 Progress Chart")

        if category_progress:

            st.bar_chart(category_progress)

        # MOTIVATIONAL MESSAGE

        st.divider()

        if overall_progress == 100:

            st.success(
                "Excellent! You have completed all your "
                "learning roadmap tasks!"
            )

        elif overall_progress >= 50:

            st.success(
                "Great progress! Keep practising and "
                "continue your learning journey."
            )

        elif overall_progress > 0:

            st.info(
                "Good start! Complete more learning tasks "
                "to improve your preparation."
            )

        else:

            st.info(
                "Your journey starts here. Complete your "
                "first learning task today!"
            )


# --------------------------------------------------
# RESUME ANALYSIS
# --------------------------------------------------


# --------------------------------------------------
# RESUME ANALYSIS
# --------------------------------------------------

elif page == "Resume Analysis":

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume and discover how well "
        "it matches your target career role."
    )

    st.divider()

    profile = st.session_state.student_profile

    if not profile:

        st.warning(
            "Please complete your student profile first."
        )

    else:

        st.subheader("🎯 Your Target Career")

        target_role = profile["target_role"]

        st.success(
            f"Your selected role: {target_role}"
        )

        st.divider()

        st.subheader("📤 Upload Your Resume")

        uploaded_file = st.file_uploader(
            "Upload your resume in PDF format",
            type=["pdf"],
            help="Only text-based PDF files are supported."
        )

        if uploaded_file is not None:

            st.success(
                f"Uploaded successfully: {uploaded_file.name}"
            )

            if st.button(
                "Analyze My Resume",
                use_container_width=True
            ):

                try:

                    with st.spinner("Analyzing your resume..."):

                        resume_text = extract_resume_text(
                            uploaded_file
                        )

                        if not resume_text.strip():

                            st.error(
                                "No readable text found. "
                                "Please upload a text-based PDF."
                            )

                        else:

                            analysis = analyze_resume(
                                resume_text,
                                target_role
                            )

                            st.divider()

                            st.header("📊 Resume Analysis Report")

                            # RESUME SCORE

                            st.subheader("Resume Match Score")

                            score = analysis["score"]

                            st.metric(
                                "Role Skill Match",
                                f"{score}%"
                            )

                            st.progress(score / 100)

                            # MATCHED SKILLS

                            st.subheader("✅ Matched Skills")

                            if analysis["matched_skills"]:

                                st.success(
                                    ", ".join(
                                        analysis["matched_skills"]
                                    )
                                )

                            else:

                                st.info(
                                    "No matching skills identified."
                                )

                            # MISSING SKILLS

                            st.subheader("📌 Skills to Improve")

                            if analysis["missing_skills"]:

                                st.warning(
                                    ", ".join(
                                        analysis["missing_skills"]
                                    )
                                )

                            else:

                                st.success(
                                    "All listed role skills were found!"
                                )
                            
                            # RESUME SECTION ANALYSIS
                            st.divider()
                            st.subheader("📋 Resume Section Analysis")

                            col1, col2 = st.columns(2)

                            with col1:
                                st.markdown("### ✅ Sections Found")
                            if analysis["detected_sections"]:
                                for section in analysis["detected_sections"]:
                                    st.success(section)
                            else:
                                st.info("No sections detected.")

                            with col2:
                                st.markdown("### ⚠️ Missing Sections")
                                if analysis["missing_sections"]:
                                    for section in analysis["missing_sections"]:
                                        st.warning(section)
                                else:
                                    st.success("All important sections detected!")
 
                            # ALL DETECTED SKILLS

                            st.subheader("💻 Skills Found in Resume")

                            if analysis["found_skills"]:

                                st.write(
                                    ", ".join(
                                        analysis["found_skills"]
                                    )
                                )

                            else:

                                st.info(
                                    "No technical skills were detected."
                                )
                            
                            # PROJECT DESCRIPTION FEEDBACK

                            st.divider()

                            st.subheader("📂 Project Description Feedback")

                            if analysis["project_descriptions"]:
                                st.markdown("### 📝 Detected Project Details")
                                for project in analysis["project_descriptions"]:
                                    st.write("•", project)

                            else:
                                st.info("No project descriptions detected in your resume.")
                            st.markdown("### 💡 Suggestions to Improve Projects")

                            for feedback in analysis["project_feedback"]:
                                st.info(feedback)


                            # IMPROVEMENT SUGGESTIONS


                            st.subheader("💡 Improvement Suggestions")

                            for suggestion in analysis["suggestions"]:

                                st.info(suggestion)

                            st.caption(
                                "Note: This is a basic rule-based "
                                "resume analysis, not an official ATS score."
                            )

                            # DOWNLOAD RESUME ANALYSIS REPORT

                            import tempfile
                            import os

                            with tempfile.NamedTemporaryFile(
                                delete=False,
                                suffix=".pdf"
                            ) as temp_file:
                                report_path = temp_file.name

                            generate_resume_report(
                                analysis,
                                target_role,
                                report_path
                            )

                            with open(report_path, "rb") as pdf_file:
                                st.download_button(
                                    label="📥 Download Resume Analysis Report",
                                    data=pdf_file,
                                    file_name="PrepWise_Resume_Analysis_Report.pdf",
                                    mime="application/pdf"
                                )

                            os.remove(report_path)

                except Exception as error:
                    st.exception(error)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "LaunchIQ AI | Your Career Growth Partner"
)