# -*- coding: utf-8 -*-
"""
AI Resume Analyzer PRO - Enterprise Backend Router (v4.0 - All Domains Expanded)
Built with Flask & SQLite for Persistent Compliance Telemetry
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
# Enable Cross-Origin Resource Sharing (CORS) for smooth frontend communication
CORS(app)

TARGET_DATABASE_FILE = "resumes.db"

# ==========================================================================
# DATABASE INITIALIZATION LAYER
# ==========================================================================
def initialize_sqlite_database():
    """Initializes the database file and schemas if they don't exist on startup."""
    database_connection = sqlite3.connect(TARGET_DATABASE_FILE)
    database_cursor = database_connection.cursor()
    
    database_cursor.execute('''
        CREATE TABLE IF NOT EXISTS analyzed_resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            job_role TEXT,
            seniority TEXT,
            ats_score INTEGER,
            match_percentage INTEGER,
            market_value TEXT,
            found_skills TEXT,
            missing_skills TEXT,
            summary TEXT,
            suggestions TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    database_connection.commit()
    database_connection.close()

# Enforce database schema synchronization right on startup
initialize_sqlite_database()


# ==========================================================================
# EXTENSIVE ENTERPRISE ROLE MATRIX (10+ CORE INDUSTRY DOMAINS)
# ==========================================================================
ROLE_COMPLIANCE_MATRIX = {
    "python developer": {
        "keywords": ["python", "react", "node", "git", "django", "flask", "rest api", "javascript"],
        "salaries": {"junior": "4-7 LPA", "mid": "8-15 LPA", "senior": "16-30 LPA"}
    },
    "data engineer": {
        "keywords": ["python", "sql", "aws", "docker", "pandas", "spark", "nosql", "etl"],
        "salaries": {"junior": "5-8 LPA", "mid": "9-18 LPA", "senior": "20-40 LPA"}
    },
    "frontend engineer": {
        "keywords": ["javascript", "react", "html", "css", "tailwind", "typescript", "nextjs", "git"],
        "salaries": {"junior": "3-6 LPA", "mid": "7-14 LPA", "senior": "15-28 LPA"}
    },
    "devops engineer": {
        "keywords": ["docker", "aws", "git", "sql", "linux", "jenkins", "kubernetes", "cicd"],
        "salaries": {"junior": "5-9 LPA", "mid": "10-20 LPA", "senior": "22-45 LPA"}
    },
    "mern stack developer": {
        "keywords": ["mongodb", "express", "react", "node", "javascript", "redux", "git", "rest api", "typescript"],
        "salaries": {"junior": "4-8 LPA", "mid": "9-16 LPA", "senior": "18-35 LPA"}
    },
    "data scientist ml": {
        "keywords": ["python", "machine learning", "deep learning", "tensorflow", "pytorch", "scikit-learn", "sql", "pandas", "numpy"],
        "salaries": {"junior": "6-10 LPA", "mid": "11-22 LPA", "senior": "25-50 LPA"}
    },
    "java backend engineer": {
        "keywords": ["java", "spring boot", "hibernate", "microservices", "sql", "git", "maven", "docker", "rest api"],
        "salaries": {"junior": "4-7 LPA", "mid": "8-16 LPA", "senior": "18-33 LPA"}
    },
    "cyber security analyst": {
        "keywords": ["linux", "networking", "penetration testing", "wireshark", "metasploit", "firewall", "siem", "owasp", "ceh"],
        "salaries": {"junior": "5-8 LPA", "mid": "9-17 LPA", "senior": "18-36 LPA"}
    },
    "android developer": {
        "keywords": ["kotlin", "java", "android studio", "jetpack compose", "retrofit", "mvvm", "git", "firebase", "sqlite"],
        "salaries": {"junior": "3.5-7 LPA", "mid": "8-15 LPA", "senior": "16-30 LPA"}
    },
    "embedded systems engineer": {
        "keywords": ["c", "c++", "microcontroller", "rtos", "embedded c", "firmware", "spi", "i2c", "arduino"],
        "salaries": {"junior": "4-8 LPA", "mid": "9-17 LPA", "senior": "18-32 LPA"}
    }
}


# ==========================================================================
# ROUTING CONTROLLERS & ENDPOINTS
# ==========================================================================

@app.route("/analyze", methods=["POST"])
def process_and_analyze_resume():
    try:
        incoming_payload = request.get_json()
        if not incoming_payload:
            return jsonify({"error": "Empty payload stream received."}), 400

        candidate_resume_text = incoming_payload.get("text", "").lower()
        uploaded_filename = incoming_payload.get("filename", "unknown_candidate_profile.pdf")
        requested_job_role = incoming_payload.get("jobRole", "").strip().lower()
        requested_seniority = incoming_payload.get("seniority", "").strip().lower()

        # ================= INTELLIGENT AUTO-DETECT CLASSIFIER MATRIX =================
        final_job_role = requested_job_role
        if requested_job_role == "auto":
            # Initialize empty scoring weight matrix for all 10 domains
            scores = {role: 0 for role in ROLE_COMPLIANCE_MATRIX.keys()}
            
            # 1. Frontend UI Core Keywords check
            if any(k in candidate_resume_text for k in ["react", "html", "css", "tailwind", "frontend", "nextjs", "typescript", "redux"]):
                scores["frontend engineer"] += 4
            # 2. Data Infrastructure Engineers check
            if any(k in candidate_resume_text for k in ["spark", "etl", "sql", "data engineer", "pandas", "nosql", "hadoop"]):
                scores["data engineer"] += 4
            # 3. Operations & Infrastructure DevOps check
            if any(k in candidate_resume_text for k in ["devops", "jenkins", "kubernetes", "cicd", "docker", "linux", "ansible"]):
                scores["devops engineer"] += 4
            # 4. JavaScript Backend MERN core check
            if any(k in candidate_resume_text for k in ["mongodb", "express", "node", "mern"]):
                scores["mern stack developer"] += 5
            # 5. Advanced Neural AI / Data Science check
            if any(k in candidate_resume_text for k in ["machine learning", "deep learning", "tensorflow", "pytorch", "scikit-learn", "data scientist"]):
                scores["data scientist ml"] += 5
            # 6. Corporate Java Architecture check
            if any(k in candidate_resume_text for k in ["spring boot", "hibernate", "microservices", "java backend"]):
                scores["java backend engineer"] += 5
            # 7. Offensive Network Security check
            if any(k in candidate_resume_text for k in ["penetration testing", "wireshark", "metasploit", "cyber security", "siem", "owasp"]):
                scores["cyber security analyst"] += 5
            # 8. Mobile Android Application development check
            if any(k in candidate_resume_text for k in ["kotlin", "android studio", "jetpack compose", "retrofit", "mvvm"]):
                scores["android developer"] += 5
            # 9. Low level Embedded Engineering C++ check
            if any(k in candidate_resume_text for k in ["microcontroller", "rtos", "embedded c", "firmware", "spi", "i2c"]):
                scores["embedded systems engineer"] += 5
            # 10. Foundational Python frameworks fallback check
            if any(k in candidate_resume_text for k in ["python", "django", "flask", "backend", "rest api"]):
                scores["python developer"] += 2
                
            # Pick the absolute winner domain key vector
            final_job_role = max(scores, key=scores.get)
            if scores[final_job_role] == 0:
                final_job_role = "python developer"
        # ============================================================================

        if requested_seniority not in ["junior", "mid", "senior"]:
            requested_seniority = "junior"

        target_role_meta = ROLE_COMPLIANCE_MATRIX[final_job_role]
        expected_keywords = target_role_meta["keywords"]
        mapped_salary_brackets = target_role_meta["salaries"]

        identified_skills, conspicuous_gaps = [], []
        for technical_skill in expected_keywords:
            if technical_skill in candidate_resume_text:
                identified_skills.append(technical_skill.upper())
            else:
                conspicuous_gaps.append(technical_skill.upper())

        total_keywords_count = len(expected_keywords)
        calculated_match_percentage = int((len(identified_skills) / total_keywords_count) * 100) if total_keywords_count > 0 else 10

        evaluated_ats_score = calculated_match_percentage
        if "education" in candidate_resume_text or "degree" in candidate_resume_text: evaluated_ats_score += 10
        if "experience" in candidate_resume_text or "history" in candidate_resume_text: evaluated_ats_score += 10
        evaluated_ats_score = min(evaluated_ats_score, 100)

        estimated_market_value = mapped_salary_brackets.get(requested_seniority, "Market Standard")

        actionable_suggestions = []
        if conspicuous_gaps:
            actionable_suggestions.append(f"⚠️ Missing Competency Fix: Add a dedicated block for [{', '.join(conspicuous_gaps[:3])}].")
            actionable_suggestions.append(f"🛠️ Action Roadmap: Describe an end-to-end project utilizing {conspicuous_gaps[0]} to enhance resume traction.")
        else:
            actionable_suggestions.append("🎉 Dynamic Match Complete: Technical skill alignments are fully standard.")
            
        if "education" not in candidate_resume_text:
            actionable_suggestions.append("📍 Structural Anchor Missing: Create an explicit, clean 'Education' timeline block.")

        compiled_summary_narrative = (
            f"The candidate profile displays a {calculated_match_percentage}% industry keywords correlation match. "
            f"Based on macro-telemetry maps, the estimated market compensation standard for this segment spans {estimated_market_value}. "
            f"Bridge the highlighted technological gaps to clear tracking filters cleanly."
        )

        database_connection = sqlite3.connect(TARGET_DATABASE_FILE)
        database_cursor = database_connection.cursor()
        database_cursor.execute('''
            INSERT INTO analyzed_resumes (
                filename, job_role, seniority, ats_score, match_percentage, 
                market_value, found_skills, missing_skills, summary, suggestions
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            uploaded_filename, final_job_role.upper(), requested_seniority.upper(), 
            evaluated_ats_score, calculated_match_percentage, estimated_market_value, 
            ", ".join(identified_skills), ", ".join(conspicuous_gaps), 
            compiled_summary_narrative, "||".join(actionable_suggestions)
        ))
        database_connection.commit()
        database_connection.close()

        return jsonify({
            "auto_detected_role": final_job_role,
            "found_skills": identified_skills,
            "missing_skills": conspicuous_gaps,
            "ats_score": evaluated_ats_score,
            "match_percentage": calculated_match_percentage,
            "market_value": estimated_market_value,
            "suggestions": actionable_suggestions,
            "summary": compiled_summary_narrative
        })
    except Exception as e:
        return jsonify({"error": f"Internal pipeline crash: {str(e)}"}), 500

@app.route("/history", methods=["GET"])
def fetch_historical_pipeline_logs():
    try:
        database_connection = sqlite3.connect(TARGET_DATABASE_FILE)
        database_connection.row_factory = sqlite3.Row
        database_cursor = database_connection.cursor()
        database_cursor.execute("SELECT * FROM analyzed_resumes ORDER BY timestamp ASC")
        rows = database_cursor.fetchall()
        database_connection.close()

        compiled_history_list = []
        for r in rows:
            compiled_history_list.append({
                "name": r["filename"], "score": r["ats_score"], "match": r["match_percentage"],
                "job_role": r["job_role"], "seniority": r["seniority"], "market_value": r["market_value"],
                "found_skills": r["found_skills"].split(", ") if r["found_skills"] else [],
                "missing_skills": r["missing_skills"].split(", ") if r["missing_skills"] else [],
                "summary": r["summary"], "suggestions": r["suggestions"].split("||") if r["suggestions"] else []
            })
        return jsonify(compiled_history_list)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(port=5000, debug=True)