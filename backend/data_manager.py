import copy
import csv
import datetime
import io
import json
import os
import shutil

try:
    from courses_config import DIVISIONS, DEFAULT_MARK_TEMPLATE, COURSE_KEYS
except ImportError:
    from backend.courses_config import DIVISIONS, DEFAULT_MARK_TEMPLATE, COURSE_KEYS

BASE_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
BASE_DATA_FILE = os.path.join(BASE_DATA_DIR, "students.json")
BASE_AUDIT_FILE = os.path.join(BASE_DATA_DIR, "audit_logs.json")
BASE_INTERV_FILE = os.path.join(BASE_DATA_DIR, "interventions.json")

# Serverless environment handling (e.g. Vercel read-only filesystem)
IS_SERVERLESS = bool(os.environ.get("VERCEL") or os.environ.get("AWS_LAMBDA_FUNCTION_NAME"))
if IS_SERVERLESS:
    DATA_FILE = "/tmp/students.json"
    AUDIT_FILE = "/tmp/audit_logs.json"
    INTERV_FILE = "/tmp/interventions.json"
    if not os.path.exists(DATA_FILE) and os.path.exists(BASE_DATA_FILE):
        try:
            shutil.copyfile(BASE_DATA_FILE, DATA_FILE)
        except Exception:
            DATA_FILE = BASE_DATA_FILE
else:
    DATA_FILE = BASE_DATA_FILE
    AUDIT_FILE = BASE_AUDIT_FILE
    INTERV_FILE = BASE_INTERV_FILE


class DataManager:
    @staticmethod
    def _load():
        target = DATA_FILE if os.path.exists(DATA_FILE) else BASE_DATA_FILE
        if not os.path.exists(target):
            try:
                from sample_data import init_sample_data
            except ImportError:
                from backend.sample_data import init_sample_data
            init_sample_data(DATA_FILE)
            target = DATA_FILE
        with open(target, "r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _save(data):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"[DataManager save warning]: {e}")

    @staticmethod
    def _load_json(path, default):
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return copy.deepcopy(default)

    @staticmethod
    def _save_json(path, obj):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(obj, f, indent=2)
        except Exception as e:
            print(f"[DataManager json save warning]: {e}")

    @staticmethod
    def _get_header_patch():
        try:
            from flask import has_request_context, request
            if not has_request_context():
                return {}
            raw = request.headers.get("X-AcadPulse-Patch")
            if not raw:
                return {}
            parsed = json.loads(raw)
            return parsed if isinstance(parsed, dict) else {}
        except Exception:
            return {}

    @staticmethod
    def _apply_fields(student_rec, updated_fields):
        for k, v in updated_fields.items():
            if k == "marks" and isinstance(v, dict):
                if "marks" not in student_rec or not isinstance(student_rec["marks"], dict):
                    student_rec["marks"] = {}
                for sub, m in v.items():
                    if sub not in student_rec["marks"]:
                        student_rec["marks"][sub] = {}
                    if isinstance(m, dict):
                        student_rec["marks"][sub].update(m)
            else:
                student_rec[k] = v

    @classmethod
    def _apply_request_patch(cls, students):
        patch = cls._get_header_patch()
        if not patch:
            return students
        try:
            deleted = set(str(x) for x in patch.get("deleted", []))
            if deleted:
                students = [s for s in students if str(s.get("prn")) not in deleted]

            added = patch.get("added", {})
            existing_prns = {str(s.get("prn")) for s in students}
            if isinstance(added, dict):
                for prn, s_obj in added.items():
                    if str(prn) not in existing_prns and str(prn) not in deleted:
                        rec = copy.deepcopy(s_obj)
                        rec.setdefault("marks", {})
                        for ck in COURSE_KEYS:
                            if ck not in rec["marks"]:
                                rec["marks"][ck] = copy.deepcopy(DEFAULT_MARK_TEMPLATE[ck])
                        students.append(rec)
                        existing_prns.add(str(prn))

            updated = patch.get("updated", {})
            if isinstance(updated, dict) and updated:
                for s in students:
                    prn_key = str(s.get("prn"))
                    if prn_key in updated and isinstance(updated[prn_key], dict):
                        cls._apply_fields(s, updated[prn_key])
        except Exception as e:
            print(f"[DataManager patch warning]: {e}")
        return students

    @classmethod
    def get_all(cls):
        students = cls._load()
        return cls._apply_request_patch(students)

    @classmethod
    def get_by_prn(cls, prn):
        students = cls.get_all()
        for s in students:
            if str(s.get("prn")) == str(prn):
                return s
        return None

    @classmethod
    def get_divisions(cls):
        base_divs = list(DIVISIONS)
        students = cls.get_all()
        seen = set(base_divs)
        ordered = list(base_divs)
        for s in students:
            d = str(s.get("division", "")).strip().upper()
            if d and d not in seen:
                seen.add(d)
                ordered.append(d)
        patch = cls._get_header_patch()
        for d in patch.get("divisions", []):
            d_clean = str(d).strip().upper()
            if d_clean and d_clean not in seen:
                seen.add(d_clean)
                ordered.append(d_clean)
        return ordered

    @classmethod
    def get_audit_logs(cls):
        logs = cls._load_json(AUDIT_FILE, [])
        patch = cls._get_header_patch()
        patch_logs = patch.get("audit_logs", [])
        if isinstance(patch_logs, list) and patch_logs:
            seen_ids = {l.get("id") for l in patch_logs if isinstance(l, dict)}
            combined = list(patch_logs) + [l for l in logs if l.get("id") not in seen_ids]
            return combined[:100]
        return logs[:100]

    @classmethod
    def append_audit(cls, entry):
        logs = cls._load_json(AUDIT_FILE, [])
        if "timestamp" not in entry:
            entry["timestamp"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if "id" not in entry:
            entry["id"] = f"AUD-{int(datetime.datetime.now().timestamp() * 1000)}"
        logs.insert(0, entry)  # LIFO Stack order (most recent first)
        cls._save_json(AUDIT_FILE, logs[:200])
        return entry

    @classmethod
    def get_condonations(cls):
        patch = cls._get_header_patch()
        cond = patch.get("condonations", {})
        return cond if isinstance(cond, dict) else {}

    @classmethod
    def get_interventions(cls):
        stored = cls._load_json(INTERV_FILE, {})
        patch = cls._get_header_patch()
        patch_int = patch.get("interventions", {})
        if isinstance(patch_int, dict):
            merged = copy.deepcopy(stored)
            for prn, val in patch_int.items():
                merged[str(prn)] = val
            return merged
        return stored

    @classmethod
    def save_intervention(cls, prn, record):
        stored = cls._load_json(INTERV_FILE, {})
        key = str(prn)
        existing = stored.get(key, {"alerts": [], "actions": [], "baseline_score": None})
        if "alert" in record:
            existing.setdefault("alerts", []).insert(0, record["alert"])
        if "action" in record:
            existing.setdefault("actions", []).insert(0, record["action"])
        if "baseline_score" in record and existing.get("baseline_score") is None:
            existing["baseline_score"] = record["baseline_score"]
        stored[key] = existing
        cls._save_json(INTERV_FILE, stored)
        return existing

    @classmethod
    def add(cls, student_dict):
        students = cls._load()
        if any(str(s.get("prn")) == str(student_dict.get("prn")) for s in students):
            return False, "Student with this PRN already exists"

        student_dict.setdefault("marks", {})
        for ck in COURSE_KEYS:
            if ck not in student_dict["marks"]:
                student_dict["marks"][ck] = copy.deepcopy(DEFAULT_MARK_TEMPLATE[ck])
        students.append(student_dict)
        cls._save(students)
        return True, "Student added successfully"

    @classmethod
    def update(cls, prn, updated_fields, actor="Faculty"):
        students = cls._load()
        found = False
        for s in students:
            if str(s.get("prn")) == str(prn):
                before_snapshot = copy.deepcopy(s)
                cls._apply_fields(s, updated_fields)
                found = True
                # Log marks/attendance diff to LIFO Audit Stack
                if "marks" in updated_fields and isinstance(updated_fields["marks"], dict):
                    for sub, m in updated_fields["marks"].items():
                        old_sub = before_snapshot.get("marks", {}).get(sub, {})
                        changed = []
                        for comp in ("mse", "ese", "lab", "proj"):
                            if comp in m and old_sub.get(comp) != m.get(comp):
                                changed.append(f"{comp.upper()}: {old_sub.get(comp, 0)}->{m[comp]}")
                        if changed:
                            cls.append_audit({
                                "actor": actor,
                                "prn": str(prn),
                                "name": s.get("name", ""),
                                "target": f"{sub} Marks",
                                "detail": ", ".join(changed),
                            })
                if "attendance" in updated_fields and before_snapshot.get("attendance") != updated_fields["attendance"]:
                    cls.append_audit({
                        "actor": actor,
                        "prn": str(prn),
                        "name": s.get("name", ""),
                        "target": "Attendance",
                        "detail": f"{before_snapshot.get('attendance', 0)}% -> {updated_fields['attendance']}%",
                    })
                break
        if found:
            cls._save(students)
            return True, "Student record updated"
        return False, "Student not found"

    @classmethod
    def batch_update(cls, updates_list, actor="Faculty"):
        students = cls._load()
        by_prn = {str(s.get("prn")): s for s in students}
        count = 0
        for item in updates_list or []:
            prn = str(item.get("prn", ""))
            if prn in by_prn:
                fields = {k: v for k, v in item.items() if k != "prn"}
                cls._apply_fields(by_prn[prn], fields)
                count += 1
        if count > 0:
            cls._save(students)
            cls.append_audit({
                "actor": actor,
                "prn": "BATCH",
                "name": f"{count} Students",
                "target": "Bulk Marks / Attendance Commit",
                "detail": f"Updated {count} student record(s)",
            })
            return True, f"Updated {count} student record(s)"
        return False, "No matching students updated"

    @classmethod
    def delete(cls, prn):
        students = cls._load()
        new_list = [s for s in students if str(s.get("prn")) != str(prn)]
        if len(new_list) < len(students):
            cls._save(new_list)
            return True, "Student deleted"
        return False, "Student not found"

    @classmethod
    def export_csv(cls):
        students = cls.get_all()
        output = io.StringIO()
        writer = csv.writer(output)
        header = ["PRN", "RollNo", "Name", "Division", "Batch", "Attendance"]
        for ck in COURSE_KEYS:
            header.extend([f"{ck}_MSE", f"{ck}_ESE", f"{ck}_LAB", f"{ck}_PROJ"])
        writer.writerow(header)
        for s in students:
            row = [
                s.get("prn", ""),
                s.get("roll_no", ""),
                s.get("name", ""),
                s.get("division", ""),
                s.get("batch", ""),
                s.get("attendance", 0),
            ]
            marks = s.get("marks", {})
            for ck in COURSE_KEYS:
                cm = marks.get(ck, {})
                row.extend([cm.get("mse", 0), cm.get("ese", 0), cm.get("lab", 0), cm.get("proj", 0)])
            writer.writerow(row)
        return output.getvalue()
