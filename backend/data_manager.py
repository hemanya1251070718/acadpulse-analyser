import copy
import csv
import io
import json
import os
import shutil

BASE_DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "students.json")

# Serverless environment handling (e.g. Vercel read-only filesystem)
if os.environ.get("VERCEL") or os.environ.get("AWS_LAMBDA_FUNCTION_NAME"):
    DATA_FILE = "/tmp/students.json"
    if not os.path.exists(DATA_FILE) and os.path.exists(BASE_DATA_FILE):
        try:
            shutil.copyfile(BASE_DATA_FILE, DATA_FILE)
        except Exception:
            DATA_FILE = BASE_DATA_FILE
else:
    DATA_FILE = BASE_DATA_FILE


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
        """
        Applies optional client-side delta patch from X-AcadPulse-Patch header.
        Ensures edits persist seamlessly across stateless serverless containers.
        """
        try:
            from flask import has_request_context, request
            if not has_request_context():
                return students
            raw_patch = request.headers.get("X-AcadPulse-Patch")
            if not raw_patch:
                return students
            patch = json.loads(raw_patch)
            if not isinstance(patch, dict):
                return students

            deleted = set(str(x) for x in patch.get("deleted", []))
            if deleted:
                students = [s for s in students if str(s.get("prn")) not in deleted]

            added = patch.get("added", {})
            existing_prns = {str(s.get("prn")) for s in students}
            if isinstance(added, dict):
                for prn, s_obj in added.items():
                    if str(prn) not in existing_prns and str(prn) not in deleted:
                        rec = copy.deepcopy(s_obj)
                        if "marks" not in rec:
                            rec["marks"] = {
                                "DS": {"mse": 0, "ese": 0, "lab": 0, "proj": 0},
                                "COA": {"mse": 0, "ese": 0, "lab": 0, "proj": 0},
                                "DM": {"mse": 0, "ese": 0, "lab": 0, "proj": 0},
                            }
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
    def get_divisions(cls):
        base_divs = ["A", "B"]
        students = cls.get_all()
        seen = set(base_divs)
        ordered = list(base_divs)
        for s in students:
            d = str(s.get("division", "")).strip().upper()
            if d and d not in seen:
                seen.add(d)
                ordered.append(d)
        try:
            from flask import has_request_context, request
            if has_request_context():
                raw_patch = request.headers.get("X-AcadPulse-Patch")
                if raw_patch:
                    patch = json.loads(raw_patch)
                    for d in patch.get("divisions", []):
                        d_clean = str(d).strip().upper()
                        if d_clean and d_clean not in seen:
                            seen.add(d_clean)
                            ordered.append(d_clean)
        except Exception:
            pass
        return ordered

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
    def add(cls, student_dict):
        students = cls._load()
        if any(str(s.get("prn")) == str(student_dict.get("prn")) for s in students):
            return False, "Student with this PRN already exists"

        if "marks" not in student_dict:
            student_dict["marks"] = {
                "DS": {"mse": 0, "ese": 0, "lab": 0, "proj": 0},
                "COA": {"mse": 0, "ese": 0, "lab": 0, "proj": 0},
                "DM": {"mse": 0, "ese": 0, "lab": 0, "proj": 0},
            }
        students.append(student_dict)
        cls._save(students)
        return True, "Student added successfully"

    @classmethod
    def update(cls, prn, updated_fields):
        students = cls._load()
        found = False
        for s in students:
            if str(s.get("prn")) == str(prn):
                cls._apply_fields(s, updated_fields)
                found = True
                break
        if found:
            cls._save(students)
            return True, "Student record updated"
        return False, "Student not found"

    @classmethod
    def batch_update(cls, updates_list):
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
        writer.writerow(["PRN", "RollNo", "Name", "Division", "Batch", "Attendance", "DS_MSE", "DS_ESE", "DS_LAB", "DS_PROJ"])
        for s in students:
            ds = s.get("marks", {}).get("DS", {})
            writer.writerow([
                s.get("prn", ""),
                s.get("roll_no", ""),
                s.get("name", ""),
                s.get("division", ""),
                s.get("batch", ""),
                s.get("attendance", 0),
                ds.get("mse", 0),
                ds.get("ese", 0),
                ds.get("lab", 0),
                ds.get("proj", 0),
            ])
        return output.getvalue()
