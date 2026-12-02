"""
AcadPulse - Student Ranking & Academic Performance Analyser
Academic Performance & Student Ranking Platform
Production-Ready Implementation
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(BASE_DIR, "backend")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from flask import Flask, render_template

TEMPLATE_DIR = os.path.join(BASE_DIR, "frontend", "templates")
STATIC_DIR = os.path.join(BASE_DIR, "frontend", "static")

app = Flask(
    __name__,
    template_folder=TEMPLATE_DIR,
    static_folder=STATIC_DIR,
)

try:
    from routes import api
except ImportError:
    from backend.routes import api

app.register_blueprint(api, url_prefix="/api")

@app.route("/")
def landing():
    return render_template("landing.html")

@app.route("/cockpit")
def dashboard():
    return render_template("dashboard.html")

@app.route("/cohort")
def cohort_page():
    return render_template("cohort.html")

@app.route("/students")
def students_page():
    return render_template("cohort.html")

@app.route("/assessments")
def assessments_page():
    return render_template("assessments.html")

@app.route("/merit-list")
def merit_list_page():
    return render_template("cohort.html")

@app.route("/result-analysis")
def result_analysis_page():
    return render_template("result_analysis.html")

@app.route("/student-profile")
def student_profile_page():
    return render_template("student_profile.html")

@app.route("/remedial-radar")
def remedial_radar_page():
    return render_template("remedial_radar.html")

@app.route("/dsa-workbench")
def dsa_workbench_page():
    return render_template("dsa_workbench.html")

@app.route("/curriculum-graph")
def curriculum_graph_page():
    return render_template("curriculum_graph.html")

@app.route("/syllabus-coverage")
def syllabus_coverage_page():
    return render_template("syllabus_matrix.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
