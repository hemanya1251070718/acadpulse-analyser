"""
Generates dsa_acadpulse_explained_part1.docx in the project root
explaining AcadPulse in simple, clear English: purpose, real-world use,
viva defense guide, and how key DSA concepts are implemented.
"""

import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

# Base styling
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
TEAL = RGBColor(0x0D, 0x94, 0x88)
MUTED = RGBColor(0x47, 0x55, 0x69)

def add_heading_styled(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "Calibri"
        run.font.color.rgb = NAVY if level == 1 else TEAL
    return h

def add_bullet(lead, body):
    p = doc.add_paragraph(style="List Bullet")
    r1 = p.add_run(lead)
    r1.bold = True
    r1.font.color.rgb = NAVY
    r2 = p.add_run(body)
    return p

# Title
title = doc.add_heading("AcadPulse: Project & DSA Explained (Part 1)", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in title.runs:
    r.font.color.rgb = NAVY

sub = doc.add_paragraph("Student Ranking & Academic Performance Analyser — Simple Guide, Real-World Use, Viva Defense & DSA Implementation")
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.runs[0].font.color.rgb = MUTED
sub.runs[0].italic = True

doc.add_paragraph()

# 1. What is our project about?
add_heading_styled("1. What Is AcadPulse About? (In Simple Words)", level=1)
doc.add_paragraph(
    "AcadPulse is a web application built to help a college or department track student marks, "
    "calculate overall scores using different grading rules, rank students automatically, and spot "
    "students who need extra academic help."
)
doc.add_paragraph(
    "Right now, our live cloud website tracks 75 students across 3 core subjects: "
    "Data Structures (DS), Computer Organization & Architecture (COA), and Discrete Mathematics (DM). "
    "For each student, it stores four types of marks: Mid-Semester Exam (MSE), End-Semester Exam (ESE), "
    "Lab Practicals (LAB), and Project (PROJ), along with their attendance percentage, roll number, "
    "PRN, division, and batch."
)

# 2. Why is our project useful?
add_heading_styled("2. Why Is Our Project Useful?", level=1)
add_bullet("Saves Time & Stops Manual Errors: ",
           "Calculating weighted averages and ranks for 75+ students across multiple subjects by hand or in messy spreadsheets is slow and error-prone. AcadPulse computes everything in milliseconds.")
add_bullet("Flexible Grading Rules (Not Hardcoded): ",
           "Different teachers or semesters care about different things. One semester might value theory more (40% MSE + 60% ESE), while another values labs and projects more. AcadPulse lets you switch formulas or type your own formula live.")
add_bullet("Early Warning for Struggling Students: ",
           "Instead of finding out at the end of the semester that someone failed, AcadPulse immediately highlights students with low composite scores or low attendance so mentors can step in early.")
add_bullet("Proves Real Data Structures in Action: ",
           "Every major feature is powered by classic Data Structures and Algorithms (Hashing, Stacks, Heaps, Trees, Graphs), and teachers or examiners can even test those algorithms live inside the DSA Lab tab.")

# 3. Current Cloud Deployment Overview
add_heading_styled("3. What Is in Our Current Cloud Deployment?", level=1)
doc.add_paragraph(
    "Our app is live on the internet at https://acadpulse-analyser.vercel.app. "
    "It is built with a Python Flask backend (which handles the data, calculations, and DSA logic) "
    "and a clean, light-themed HTML/CSS/JavaScript frontend with 7 main tabs:"
)

tabs_table = doc.add_table(rows=1, cols=3)
tabs_table.style = "Light Grid Accent 1"
hdr = tabs_table.rows[0].cells
hdr[0].text = "Tab Name"
hdr[1].text = "Route"
hdr[2].text = "What It Does in Simple Terms"

tab_rows = [
    ("Home (Landing)", "/", "Introduces AcadPulse, shows live cohort numbers (75 students, average score, Rank #1), and links straight into every tool."),
    ("Students", "/students", "Full searchable directory of all 75 students. You can search by name, PRN, or roll number, filter by Division A/B, and export CSV."),
    ("Assessments", "/assessments", "Gradebook table showing MSE, ESE, LAB, and PROJ marks for every student across DS, COA, and DM."),
    ("Merit List", "/merit-list", "Generates the live rank list (from #1 Hemanya Gillurkar to #75), lets you change the grading formula, switch sorting algorithms, and view student cards."),
    ("DSA Lab", "/dsa-workbench", "Interactive playground covering all 6 syllabus units where you can run QuickSort, MergeSort, Stack formula parsing, Heaps, and Graphs live."),
    ("Graph", "/curriculum-graph", "Shows how subjects depend on each other (prerequisite chain), the shortest catch-up study path, and peer-mentoring connections."),
    ("Syllabus", "/syllabus-coverage", "A complete 40/40 checklist mapping every topic from the Data Structures syllabus to where it lives in our code."),
]
for name, route, desc in tab_rows:
    row = tabs_table.add_row().cells
    row[0].text = name
    row[1].text = route
    row[2].text = desc

doc.add_paragraph()

# 4. How we implemented important DSA concepts
add_heading_styled("4. Important DSA Concepts Implemented in AcadPulse", level=1)
doc.add_paragraph(
    "Instead of treating Data Structures as isolated textbook programs, we connected each unit of the "
    "syllabus directly to a real job inside AcadPulse:"
)

add_heading_styled("Unit 1: Arrays, Sparse Matrices & Sorting", level=2)
add_bullet("2D/3D Marks Tables: ",
           "Student marks across courses and exam types are organized cleanly like a row-major table so we can pull any student's marks quickly.")
add_bullet("Sparse Matrix Fast Transpose: ",
           "When most students only pick a few electives out of many options, storing zeros wastes memory. We store only the non-zero scores as (row, col, value) triplets and transpose them quickly in O(terms + columns) time.")
add_bullet("QuickSort, MergeSort & Insertion Sort: ",
           "Powers our Merit List ranking engine. In the DSA Lab, you can run QuickSort and MergeSort step-by-step and watch the sorting passes happen.")

add_heading_styled("Unit 2: Linked Lists & Hash Tables", level=2)
add_bullet("Hash Table (djb2 Rolling Hash) + 4 Collision Methods: ",
           "Every student has a unique PRN (like 1251070718). Using a hash table lets us look up a student in O(1) average time instead of scanning all 75 students one by one. We also demonstrate Chaining, Linear Probing, Quadratic Probing, and Double Hashing.")
add_bullet("Linked Lists & Floyd's Cycle Detection: ",
           "Used to maintain linked student chains and verify there are no accidental infinite pointer loops.")

add_heading_styled("Unit 3: Stacks, Queues & Double-Ended Priority Queue", level=2)
add_bullet("Infix-to-Postfix Stack Engine (Shunting-Yard Algorithm): ",
           "When a teacher types a formula like (MSE * 0.3) + (ESE * 0.5) + (LAB * 0.2), computers cannot easily evaluate brackets and operator priority directly. Our Stack converts it into Postfix notation first, then evaluates it accurately for all 75 students.")
add_bullet("Double-Ended Priority Queue (Min-Max Heap): ",
           "A normal heap only gives you either the highest OR the lowest value quickly. Our Min-Max Heap gives instant O(1) access to BOTH the Rank #1 topper (max) and the lowest-scoring at-risk students (min) at the same time.")
add_bullet("Circular Queue, Round-Robin Scheduler & Josephus Problem: ",
           "Simulates fair turn-by-turn viva/lab scheduling so no student gets stuck waiting forever.")

add_heading_styled("Unit 4: Trees & Binary Search Trees (BST)", level=2)
add_bullet("Binary Tree & BST Operations: ",
           "Organizes student scores into a Binary Search Tree supporting fast search, insertion, 3-case deletion, and range queries (for example, quickly finding all students who scored between 70% and 90%).")

add_heading_styled("Unit 5: Heaps (Binary, Leftist, Binomial & Fibonacci)", level=2)
add_bullet("In-Place Binary Max-Heap & Heapsort: ",
           "Our default ranking engine uses Heapsort to sort the entire 75-student merit list in guaranteed O(N log N) time.")
add_bullet("Leftist, Binomial & Fibonacci Heaps: ",
           "Demonstrated in the DSA Lab for fast O(log N) merging of two separate class divisions (e.g., merging Division A and Division B merit heaps) and fast priority updates.")

add_heading_styled("Unit 6: Graphs, Shortest Path & Minimum Spanning Tree", level=2)
add_bullet("Curriculum Prerequisite Graph (DAG) & Cycle Detection: ",
           "Models which course must be passed before the next (FPL -> DS -> DAA -> Capstone) and uses 3-color DFS to make sure there is no circular dependency.")
add_bullet("Dijkstra's Shortest Path: ",
           "Finds the shortest remedial/catch-up path through prerequisite subjects (11 units).")
add_bullet("Kruskal's & Prim's Minimum Spanning Tree (MST): ",
           "Pairs students across skill levels to form a minimum-cost peer mentoring network (10.0 units) using Disjoint Set Union (DSU).")

# 5. How to defend our project in a Viva / Presentation
add_heading_styled("5. How to Defend AcadPulse (Simple Viva Q&A)", level=1)
doc.add_paragraph(
    "Keep your answers short, practical, and confident. Here are the most common questions and simple ways to answer them:"
)

add_bullet("Q: What problem does your project solve? ",
           "It automates student marks tracking, custom-formula merit list generation, and early at-risk student detection, while using real Data Structures from our syllabus instead of black-box shortcuts.")
add_bullet("Q: Why use a Stack for the grading formula instead of hardcoding it? ",
           "Because different exams and courses use different weightages. A Stack-based Infix-to-Postfix parser lets an instructor enter any custom formula safely and evaluate it consistently across all 75 students.")
add_bullet("Q: Why use a Min-Max Heap (DEPQ)? ",
           "A college always wants two things immediately: who is #1 (for awards/merit) and who is at the bottom (for remedial help). A Double-Ended Priority Queue gives both extremes in O(1) time.")
add_bullet("Q: Why do you have Graphs in a student ranking app? ",
           "Academic performance isn't just a list of numbers—subjects have prerequisites (modeled as a Directed Acyclic Graph with Dijkstra's shortest path), and stronger students can mentor weaker students (modeled with Kruskal's/Prim's MST).")
add_bullet("Q: Is it actually working or just static screens? ",
           "It is a real full-stack Flask app deployed live on Vercel (acadpulse-analyser.vercel.app) with REST APIs, live search, dynamic formula evaluation, CSV export, and 75 real student records.")

output_path = r"d:\VIT PUNE\SEM3\ds cp\dsa_acadpulse_explained_part1.docx"
doc.save(output_path)
print("Successfully generated:", output_path)
