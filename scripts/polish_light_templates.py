"""
Updates remaining inline dark-mode backgrounds and light-only hex colors
across all tab templates so every card, badge, code box, and chart
renders with crisp contrast in the unified light-editorial theme.
"""

import glob

replacements = [
    # Dark terminal/code boxes -> clean light slate code boxes
    ("background: rgba(0, 0, 0, 0.55);", "background: #f1f5f9;"),
    ("background: rgba(0, 0, 0, 0.5);", "background: #f1f5f9;"),
    ("background: rgba(0, 0, 0, 0.45);", "background: #f1f5f9;"),
    ("background: rgba(0, 0, 0, 0.5)", "background: #f1f5f9"),
    ("background: rgba(0, 0, 0, 0.45)", "background: #f1f5f9"),
    # Subtle white-on-dark borders/fills -> light-slate borders/fills
    ("background: rgba(255, 255, 255, 0.04);", "background: #f8fafc;"),
    ("background: rgba(255, 255, 255, 0.05);", "background: #f8fafc;"),
    ("background: rgba(255, 255, 255, 0.06);", "background: #f1f5f9;"),
    ("border: 1px solid rgba(255, 255, 255, 0.08);", "border: 1px solid #e2e8f0;"),
    ("border: 1px solid rgba(255, 255, 255, 0.1);", "border: 1px solid #e2e8f0;"),
    ("border: 1px solid rgba(255, 255, 255, 0.12);", "border: 1px solid #e2e8f0;"),
    # Light-on-dark badge colors -> high-contrast teal/emerald/indigo on light
    ("color: #34d399;", "color: #0f766e;"),
    ("color: #38bdf8;", "color: #0369a1;"),
    ("color: #c084fc;", "color: #0f766e;"),
    ("color: #94a3b8;", "color: #64748b;"),
    ("color: #cbd5e1;", "color: #475569;"),
    ("background: rgba(139, 92, 246, 0.25);", "background: rgba(13, 148, 136, 0.10);"),
    ("background: rgba(139, 92, 246, 0.2);", "background: rgba(13, 148, 136, 0.10);"),
    ("border: 1px solid rgba(139, 92, 246, 0.5);", "border: 1px solid rgba(13, 148, 136, 0.28);"),
    ("border: 1px solid rgba(139, 92, 246, 0.4);", "border: 1px solid rgba(13, 148, 136, 0.28);"),
    ("background: rgba(16, 185, 129, 0.2);", "background: rgba(13, 148, 136, 0.10);"),
    ("background: rgba(16, 185, 129, 0.15);", "background: rgba(13, 148, 136, 0.10);"),
    ("background: rgba(6, 182, 212, 0.2);", "background: rgba(2, 132, 199, 0.10);"),
    ("background: rgba(6, 182, 212, 0.1);", "background: rgba(2, 132, 199, 0.08);"),
    # Chart.js light grid & tick colors
    ("grid: { color: 'rgba(255, 255, 255, 0.06)' },", "grid: { color: 'rgba(15, 23, 42, 0.06)' },"),
    ("ticks: { color: '#94a3b8', stepSize: 1 }", "ticks: { color: '#64748b', stepSize: 1 }"),
    ("ticks: { color: '#cbd5e1' }", "ticks: { color: '#475569' }"),
    ("labels: { color: '#cbd5e1',", "labels: { color: '#475569',"),
]

targets = [
    "frontend/templates/assessments.html",
    "frontend/templates/curriculum_graph.html",
    "frontend/templates/dsa_workbench.html",
    "frontend/templates/merit_list.html",
    "frontend/templates/students.html",
    "frontend/templates/syllabus_matrix.html",
    "frontend/templates/dashboard.html",
]

for path in targets:
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read()
    orig = txt
    for old, new in replacements:
        txt = txt.replace(old, new)
    if txt != orig:
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        print(f"Updated {path}")
    else:
        print(f"No changes needed in {path}")
