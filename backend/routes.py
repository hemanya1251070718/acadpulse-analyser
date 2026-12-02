from flask import Blueprint, render_template, request, jsonify, Response
from data_manager import DataManager
from dsa_service import DSAService

try:
    from courses_config import COURSES, COURSE_KEYS, DIVISIONS
except ImportError:
    from backend.courses_config import COURSES, COURSE_KEYS, DIVISIONS

try:
    from graph_engine import build_graphs_dashboard_payload
except ImportError:
    from backend.graph_engine import build_graphs_dashboard_payload

api = Blueprint("api", __name__)

# ==========================================================
# PAGE ROUTES
# ==========================================================

@api.route("/dashboard/summary", methods=["GET"])
def dashboard_summary():
    students = DataManager.get_all()
    condonations = DataManager.get_condonations()
    cohort, algo_meta = DSAService.build_cohort_unified(students, subject="ALL", condonations=condonations)

    avg_score = round(sum(s["composite_score"] for s in cohort) / len(cohort), 2) if cohort else 0
    avg_attendance = round(sum(s.get("attendance", 0) for s in cohort) / len(cohort), 2) if cohort else 0
    total_students = len(cohort)
    pass_count = sum(1 for s in cohort if s["composite_score"] >= 40.0)
    pass_rate = round((pass_count / total_students) * 100.0, 1) if total_students else 0.0
    at_risk_count = sum(1 for s in cohort if s["risk"] == "At-Risk")
    shortage_count = sum(1 for s in cohort if s["eligibility"] == "Shortage (<75%)")

    course_averages = {}
    for ck in COURSE_KEYS:
        course_averages[ck] = round(
            sum(s.get("course_scores", {}).get(ck, 0.0) for s in cohort) / len(cohort), 1
        ) if cohort else 0.0
    course_averages["COA"] = course_averages.get("LDM", 0.0)

    dist = {"90-100": 0, "75-89": 0, "60-74": 0, "40-59": 0, "Below 40": 0}
    for s in cohort:
        sc = s["composite_score"]
        if sc >= 90: dist["90-100"] += 1
        elif sc >= 75: dist["75-89"] += 1
        elif sc >= 60: dist["60-74"] += 1
        elif sc >= 40: dist["40-59"] += 1
        else: dist["Below 40"] += 1

    return jsonify({
        "status": "success",
        "data": {
            "total_students": total_students,
            "avg_score": avg_score,
            "avg_attendance": avg_attendance,
            "pass_rate": pass_rate,
            "at_risk_count": at_risk_count,
            "shortage_count": shortage_count,
            "course_averages": course_averages,
            "courses": COURSES,
            "distribution": dist,
            "recent_audit": DataManager.get_audit_logs()[:5],
            "divisions": DataManager.get_divisions(),
        }
    })

@api.route("/courses", methods=["GET"])
def courses_list():
    return jsonify({
        "status": "success",
        "data": COURSES,
        "divisions": DataManager.get_divisions(),
    })

@api.route("/students/list", methods=["GET"])
def students_list():
    students = DataManager.get_all()
    return jsonify({"status": "success", "data": students})

@api.route("/students/add", methods=["POST"])
def student_add():
    payload = request.get_json() or {}
    ok, msg = DataManager.add(payload)
    return jsonify({"status": "success" if ok else "error", "message": msg})

@api.route("/students/update/<prn>", methods=["POST", "PUT"])
def student_update(prn):
    payload = request.get_json() or {}
    actor = request.headers.get("X-AcadPulse-Role", "Faculty")
    ok, msg = DataManager.update(prn, payload, actor=actor)
    return jsonify({"status": "success" if ok else "error", "message": msg})

@api.route("/students/batch-update", methods=["POST"])
def student_batch_update():
    payload = request.get_json() or {}
    updates = payload.get("updates", [])
    actor = request.headers.get("X-AcadPulse-Role", "Faculty")
    ok, msg = DataManager.batch_update(updates, actor=actor)
    return jsonify({"status": "success" if ok else "error", "message": msg})

@api.route("/students/validate-csv", methods=["POST"])
def student_validate_csv():
    payload = request.get_json() or {}
    csv_text = payload.get("csv_text", "")
    students = DataManager.get_all()
    res = DSAService.validate_csv_marks(students, csv_text)
    return jsonify(res)

@api.route("/students/delete/<prn>", methods=["POST", "DELETE"])
def student_delete(prn):
    ok, msg = DataManager.delete(prn)
    return jsonify({"status": "success" if ok else "error", "message": msg})

@api.route("/students/export-csv", methods=["GET"])
def export_csv():
    csv_data = DataManager.export_csv()
    return Response(
        csv_data,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=acadpulse_student_records.csv"}
    )

@api.route("/ranking/generate", methods=["GET", "POST"])
def generate_ranking():
    payload = request.get_json(silent=True) or (request.args.to_dict() if request.method == "GET" else {})
    subject = payload.get("subject", "DS")
    formula = payload.get("formula", "(MSE * 0.3) + (ESE * 0.5) + (LAB * 0.2)")
    algorithm = payload.get("algorithm", "heapsort")

    students = DataManager.get_all()
    ranked, algo_meta = DSAService.rank_students(students, subject=subject, formula=formula, algorithm=algorithm)

    return jsonify({
        "status": "success",
        "data": {
            "ranked_students": ranked,
            "algorithm": algo_meta,
            "formula": formula,
            "subject": subject
        }
    })

@api.route("/ranking/formula-eval", methods=["GET", "POST"])
def formula_eval():
    payload = request.get_json(silent=True) or (request.args.to_dict() if request.method == "GET" else {})
    formula = payload.get("formula", "(MSE * 0.3) + (ESE * 0.5) + (LAB * 0.2)")
    try:
        mse = float(payload.get("mse", 25.0))
        ese = float(payload.get("ese", 45.0))
        lab = float(payload.get("lab", 18.0))
        proj = float(payload.get("proj", 18.0))
    except (ValueError, TypeError):
        mse, ese, lab, proj = 25.0, 45.0, 18.0, 18.0

    res = DSAService.eval_formula(formula, mse, ese, lab, proj)
    return jsonify(res)

@api.route("/dsa/sparse-matrix", methods=["GET"])
def dsa_sparse_matrix():
    res = DSAService.run_sparse_matrix()
    return jsonify(res)

@api.route("/dsa/graph-analysis", methods=["GET"])
def dsa_graph_analysis():
    students = DataManager.get_all()
    res = DSAService.run_graph_analysis(students)
    return jsonify(res)

@api.route("/graphs/overview", methods=["GET"])
def graphs_overview():
    students = DataManager.get_all()
    failed_course = request.args.get("failed_course", "DS").strip().upper()
    impact_mode = request.args.get("impact_mode", "bfs").strip().lower()
    if impact_mode not in ("bfs", "dfs"):
        impact_mode = "bfs"
    try:
        study_threshold = float(request.args.get("study_threshold", 72))
    except (ValueError, TypeError):
        study_threshold = 72.0
    study_division = request.args.get("study_division", "ALL").strip().upper()
    rev_start = request.args.get("rev_start", "ARRAYS").strip().upper()
    rev_target = request.args.get("rev_target", "SHORTEST_PATHS").strip().upper()
    mentor_division = request.args.get("mentor_division", "ALL").strip().upper()
    repr_graph = request.args.get("repr_graph", "curriculum").strip().lower()

    payload = build_graphs_dashboard_payload(
        students=students,
        failed_course=failed_course,
        impact_mode=impact_mode,
        study_threshold=study_threshold,
        study_division=study_division,
        rev_start=rev_start,
        rev_target=rev_target,
        mentor_division=mentor_division,
        repr_graph=repr_graph,
    )
    return jsonify(payload)

@api.route("/dsa/hash-lookup", methods=["GET"])
def dsa_hash_lookup():
    prn = request.args.get("prn", "1251070718")
    strategy = request.args.get("strategy", "linear")
    students = DataManager.get_all()
    res = DSAService.hash_lookup(students, prn=prn, strategy=strategy)
    return jsonify(res)

@api.route("/dsa/bst-range", methods=["GET"])
def dsa_bst_range():
    try:
        min_s = float(request.args.get("min", 75))
        max_s = float(request.args.get("max", 100))
    except (ValueError, TypeError):
        min_s, max_s = 75.0, 100.0
    subject = request.args.get("subject", "DS")
    students = DataManager.get_all()
    res = DSAService.bst_range_query(students, min_score=min_s, max_score=max_s, subject=subject)
    return jsonify(res)

@api.route("/dsa/scheduler", methods=["GET", "POST"])
def dsa_scheduler():
    res = DSAService.run_scheduler()
    return jsonify(res)

@api.route("/dsa/josephus", methods=["GET", "POST"])
def dsa_josephus():
    n = int(request.args.get("n", 7))
    k = int(request.args.get("k", 3))
    res = DSAService.run_josephus(n, k)
    return jsonify(res)

@api.route("/analytics/student-report", methods=["GET"])
def analytics_student_report():
    prn = request.args.get("prn")
    query = request.args.get("q")
    students = DataManager.get_all()
    res = DSAService.build_student_report(students, prn=prn, query=query)
    return jsonify(res)

@api.route("/analytics/what-if", methods=["POST"])
def analytics_what_if():
    payload = request.get_json() or {}
    prn = payload.get("prn", "1251070718")
    subject = payload.get("subject", "DS")
    formula = payload.get("formula", "(MSE * 0.3) + (ESE * 0.5) + (LAB * 0.2)")
    try:
        mse = float(payload.get("mse", 25))
        ese = float(payload.get("ese", 40))
        lab = float(payload.get("lab", 16))
        proj = float(payload.get("proj", 16))
    except (ValueError, TypeError):
        mse, ese, lab, proj = 25.0, 40.0, 16.0, 16.0
    students = DataManager.get_all()
    res = DSAService.simulate_what_if(students, prn=prn, subject=subject, mse=mse, ese=ese, lab=lab, proj=proj, formula=formula)
    return jsonify(res)

@api.route("/analytics/remedial-radar", methods=["GET"])
def analytics_remedial_radar():
    try:
        threshold = float(request.args.get("threshold", 72))
        att_min = float(request.args.get("attendance_min", 75))
    except (ValueError, TypeError):
        threshold, att_min = 72.0, 75.0
    division = request.args.get("division", "ALL")
    students = DataManager.get_all()
    interventions = DataManager.get_interventions()
    condonations = DataManager.get_condonations()
    res = DSAService.build_remedial_radar(
        students, threshold=threshold, division=division, attendance_min=att_min,
        interventions=interventions, condonations=condonations
    )
    return jsonify(res)

@api.route("/cohort", methods=["GET", "POST"])
def cohort_unified():
    payload = request.get_json(silent=True) or (request.args.to_dict() if request.method == "GET" else {})
    subject = payload.get("subject", "ALL")
    formula = payload.get("formula", "(MSE * 0.3) + (ESE * 0.5) + (LAB * 0.2)")
    algorithm = payload.get("algorithm", "heapsort")
    students = DataManager.get_all()
    condonations = DataManager.get_condonations()
    cohort, algo_meta = DSAService.build_cohort_unified(
        students, subject=subject, formula=formula, algorithm=algorithm, condonations=condonations
    )
    return jsonify({
        "status": "success",
        "data": {"cohort": cohort, "algorithm": algo_meta, "subject": subject, "formula": formula}
    })

@api.route("/analytics/result-analysis", methods=["GET"])
def analytics_result_analysis():
    students = DataManager.get_all()
    condonations = DataManager.get_condonations()
    res = DSAService.build_result_analysis(students, condonations=condonations)
    return jsonify(res)

@api.route("/audit-logs", methods=["GET"])
def audit_logs_list():
    return jsonify({"status": "success", "data": DataManager.get_audit_logs()})

@api.route("/interventions/log", methods=["POST"])
def log_intervention():
    payload = request.get_json() or {}
    prn = payload.get("prn")
    if not prn:
        return jsonify({"status": "error", "message": "PRN is required"})
    updated = DataManager.save_intervention(prn, payload)
    actor = request.headers.get("X-AcadPulse-Role", "Faculty")
    if "action" in payload:
        DataManager.append_audit({
            "actor": actor,
            "prn": str(prn),
            "name": payload.get("student_name", prn),
            "target": "Mentor Intervention",
            "detail": payload["action"].get("note", "Logged meeting"),
        })
    elif "alert" in payload:
        DataManager.append_audit({
            "actor": actor,
            "prn": str(prn),
            "name": payload.get("student_name", prn),
            "target": f"Alert ({payload['alert'].get('channel', 'Email')})",
            "detail": "Sent early-warning alert",
        })
    return jsonify({"status": "success", "data": updated})

@api.route("/divisions/list", methods=["GET"])
def divisions_list():
    divs = DataManager.get_divisions()
    return jsonify({"status": "success", "data": divs})

@api.route("/divisions/add", methods=["POST"])
def division_add():
    payload = request.get_json() or {}
    div_name = str(payload.get("division", "")).strip().upper()
    if not div_name:
        return jsonify({"status": "error", "message": "Division name is required"})
    return jsonify({"status": "success", "division": div_name, "message": f"Division {div_name} added"})

@api.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "service": "AcadPulse Student Ranking Analyser", "version": "2.0"})

