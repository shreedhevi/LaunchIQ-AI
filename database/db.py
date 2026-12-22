
import sqlite3
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "prepwise.db"


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    return conn


# --------------------------------------------------
# CREATE DATABASE TABLES
# --------------------------------------------------

def create_tables():

    with get_connection() as conn:

        # Student profiles
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                college TEXT,
                degree TEXT,
                department TEXT,
                current_year TEXT,
                programming_languages TEXT,
                technical_skills TEXT,
                projects TEXT,
                target_role TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Assessment records
        conn.execute("""
            CREATE TABLE IF NOT EXISTS assessment_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                score INTEGER,
                total_questions INTEGER,
                answers TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (student_id) REFERENCES students(id)
            )
        """)

        # Permanent learning task progress
        conn.execute("""
            CREATE TABLE IF NOT EXISTS task_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL,
                task_key TEXT NOT NULL,
                is_completed INTEGER DEFAULT 0,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                UNIQUE(student_id, task_key),

                FOREIGN KEY (student_id)
                REFERENCES students(id)
            )
        """)


# --------------------------------------------------
# SAVE STUDENT PROFILE
# --------------------------------------------------

def save_student(profile, student_id=None):

    values = (
        profile.get("name", ""),
        profile.get("college", ""),
        profile.get("degree", ""),
        profile.get("department", ""),
        profile.get("year", ""),
        json.dumps(profile.get("programming", [])),
        json.dumps(profile.get("skills", [])),
        profile.get("projects", ""),
        profile.get("target_role", "")
    )

    with get_connection() as conn:

        if student_id is not None:

            conn.execute("""
                UPDATE students SET
                    full_name=?, college=?, degree=?, department=?,
                    current_year=?, programming_languages=?,
                    technical_skills=?, projects=?, target_role=?
                WHERE id=?
            """, values + (student_id,))

            return student_id

        cursor = conn.execute("""
            INSERT INTO students (
                full_name, college, degree, department,
                current_year, programming_languages,
                technical_skills, projects, target_role
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, values)

        return cursor.lastrowid


# --------------------------------------------------
# GET LATEST STUDENT PROFILE
# --------------------------------------------------

def get_latest_student():

    with get_connection() as conn:

        row = conn.execute("""
            SELECT * FROM students
            ORDER BY id DESC
            LIMIT 1
        """).fetchone()

    if row is None:
        return None

    return {
        "id": row["id"],
        "name": row["full_name"],
        "college": row["college"],
        "degree": row["degree"],
        "department": row["department"],
        "year": row["current_year"],
        "programming": json.loads(
            row["programming_languages"] or "[]"
        ),
        "skills": json.loads(
            row["technical_skills"] or "[]"
        ),
        "projects": row["projects"],
        "target_role": row["target_role"]
    }


# --------------------------------------------------
# SAVE ASSESSMENT RESULTS
# --------------------------------------------------

def save_assessment(
    student_id,
    score,
    total_questions,
    answers
):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO assessment_results (
                student_id,
                score,
                total_questions,
                answers
            )
            VALUES (?, ?, ?, ?)
        """, (
            student_id,
            score,
            total_questions,
            json.dumps(answers)
        ))


# --------------------------------------------------
# GET STUDENT ASSESSMENT HISTORY
# --------------------------------------------------

def get_assessment_results(student_id):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT score, total_questions, answers, created_at
            FROM assessment_results
            WHERE student_id = ?
            ORDER BY id DESC
        """, (student_id,)).fetchall()

    return [dict(row) for row in rows]


# --------------------------------------------------
# SAVE LEARNING TASK PROGRESS
# --------------------------------------------------

def save_task_progress(student_id, task_key, is_completed):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO task_progress (
                student_id,
                task_key,
                is_completed,
                updated_at
            )
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)

            ON CONFLICT(student_id, task_key)
            DO UPDATE SET
                is_completed = excluded.is_completed,
                updated_at = CURRENT_TIMESTAMP
        """, (
            student_id,
            task_key,
            1 if is_completed else 0
        ))


# --------------------------------------------------
# GET COMPLETED LEARNING TASKS
# --------------------------------------------------

def get_completed_tasks(student_id):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT task_key
            FROM task_progress
            WHERE student_id = ?
            AND is_completed = 1
        """, (student_id,)).fetchall()

    return {row["task_key"] for row in rows}
