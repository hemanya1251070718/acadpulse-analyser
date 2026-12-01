"""
Generates 4_tabs.docx in the project root explaining Assessments, Merit List,
DSA Lab, and Graph tabs in simple English: what problem each solves, how it helps,
what DSA concept is used & how it was implemented, how all 4 connect together,
and exact speaking points for Sir.
"""

import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = docx.Document()

style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)
style.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

NAVY = RGBColor(0x0B, 0x1F, 0x3A)
TEAL = RGBColor(0x0D, 0x94, 0x88)
MUTED = RGBColor(0x47, 0x55, 0x69)

def add_h(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = "Calibri"
        run.font.color.rgb = NAVY if level == 1 else TEAL
    return h

def add_item(label, text):
    p = doc.add_paragraph(style="List Bullet")
    r1 = p.add_run(label)
    r1.bold = True
    r1.font.color.rgb = NAVY
    p.add_run(text)
    return p

# Title
title = doc.add_heading("AcadPulse: The 4 Core Tabs Explained for Viva", level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for r in title.runs:
    r.font.color.rgb = NAVY

sub = doc.add_paragraph("Assessments  •  Merit List  •  DSA Lab  •  Curriculum Graph — Simple English Guide")
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
sub.runs[0].font.color.rgb = MUTED
sub.runs[0].italic = True

doc.add_paragraph()

# Section 1: How All 4 Tabs Are Connected
add_h("1. How All 4 Tabs Connect Together (The Big Picture)", level=1)
doc.add_paragraph(
    "All 4 tabs are NOT separate mini-apps. They share the exact same live 75-student database "
    "(students.json) and pass data from one step to the next like an assembly line:"
)
add_item("Step 1 — Assessments (/assessments): ",
         "This is the INPUT stage. Teachers enter or update marks (MSE out of 30, ESE out of 50, Lab out of 20, Project out of 20) for each student across DS, COA, and DM.")
add_item("Step 2 — Merit List (/merit-list): ",
         "This is the RANKING stage. It reads the updated marks from Step 1, converts them to percentages, applies the teacher's weightage formula using a Stack, sorts all 75 students using Heapsort/MergeSort/QuickSort, and calculates Rank #1 to #75 + SGPA (out of 10).")
add_item("Step 3 — DSA Lab (/dsa-workbench): ",
         "This is the PROOF / TESTING stage. Whatever algorithms power the website behind the scenes, Sir can test them right here on the exact same 75 students (search a PRN via Hash Table, query a score range via BST, race the 3 sorting algorithms, or inspect the Stack and Min-Max Heap).")
add_item("Step 4 — Graph (/curriculum-graph): ",
         "This is the ACTION / MENTORING stage. It takes the subject structure (which subject comes before which) AND the live Merit List scores from Step 2 to pair top scorers (like 99.5%) with struggling students (like 40.5%) into a Peer Mentoring network.")

doc.add_paragraph()

# Section 2: Tab 1 - Assessments
add_h("2. Tab 1: Assessments Console (/assessments)", level=1)
add_item("What problem is it solving? ",
         "In college, every student has marks in multiple subjects (DS, COA, DM) and multiple exam types (MSE, ESE, Lab, Project). Managing all of this in paper registers or separate Excel sheets causes mismatched rows and missing marks.")
add_item("How does it help? ",
         "It gives teachers one clean screen where they can filter by course (CS201, CS202, CS203) and division (A or B), edit any student's marks directly with max-cap checks (30, 50, 20, 20), and save either one student or the whole batch in one click.")
add_item("What DSA concept is used & how did we implement it? ",
         "We model the gradebook as a 3D Row-Major Table / Nested Dictionary indexed by Student PRN -> Subject (DS/COA/DM) -> Component (mse/ese/lab/proj). When you click Save, the frontend calls POST /api/students/update/<prn>, DataManager locates the student by unique PRN key and updates their marks in students.json so Merit List, DSA Lab, and Graph immediately see the new numbers.")
add_item("What to say to Sir: ",
         "\"Sir, Assessments is where marks enter the system. Every student is keyed by PRN, and each subject stores MSE, ESE, Lab, and Project marks cleanly. Once I update a mark here and click Save, it immediately updates our Merit List and Mentoring Graph.\"")

doc.add_paragraph()

# Section 3: Tab 2 - Merit List
add_h("3. Tab 2: Dynamic Merit List (/merit-list)", level=1)
add_item("What problem is it solving? ",
         "Different exams or departments use different grading rules—for example, one track gives more weight to Theory (40% MSE + 60% ESE), while another gives more weight to Labs and Projects. Also, raw marks have different totals (30, 50, 20), so adding them blindly breaks percentages and SGPA.")
add_item("How does it help? ",
         "It automatically normalizes every component to a 0–100% scale, lets the teacher pick a preset track or type any custom formula, generates a complete Rank #1 to #75 leaderboard with SGPA (out of 10.0) and percentiles, and lets you switch between Card view, Table view, Print, or Export CSV.")
add_item("What DSA concepts are used & how did we implement them? ",
         "1) Shunting-Yard Stack (Infix to Postfix): Our backend (DSAService.infix_to_postfix) tokenizes the teacher's formula like (MSE * 0.3) + (ESE * 0.5) + (LAB * 0.2), converts it to Postfix RPN (MSE 0.3 * ESE 0.5 * + LAB 0.2 * +) using an operator stack, and evaluates it on a value stack.\n"
         "2) Real Sorting Algorithms: We implemented Binary Heapsort (O(N log N) in-place), Merge Sort (O(N log N) stable), and Quick Sort Median-of-3 from scratch in Python. Every time you switch algorithms, it runs on all 75 students and shows real comparison counts, swap/write counts, and runtime in milliseconds.")
add_item("What to say to Sir: ",
         "\"Sir, here we don't hardcode the grading formula or rely on a black-box sort. When I type a formula, our Stack converts it from Infix to Postfix RPN and evaluates it. Then we can switch between Heapsort, Merge Sort, and Quick Sort to rank all 75 students and see the real comparisons and swaps each algorithm took.\"")

doc.add_paragraph()

# Section 4: Tab 3 - DSA Lab
add_h("4. Tab 3: DSA Interactive Lab (/dsa-workbench)", level=1)
add_item("What problem is it solving? ",
         "In most college projects, teachers ask 'Where did you actually use Data Structures?' and students can only point to hidden backend code. There is no way to test or see the algorithms working live.")
add_item("How does it help? ",
         "It acts as a live testing workbench for all 6 units of our Data Structures syllabus—and every single unit runs on our real 75-student dataset rather than fake hardcoded arrays.")
add_item("What DSA concepts are used & how did we implement them? ",
         "• Unit 1 (Arrays & Sorting): Sparse Matrix Fast Transpose (stores only non-zero elective scores as (row, col, val) triplets, cutting comparisons from 30 down to 5) + Live 3-Algorithm Race across all 75 students.\n"
         "• Unit 2 (Hashing): Real djb2(PRN) % 97 Hash Table (/api/dsa/hash-lookup) supporting Linear Probing, Quadratic Probing, Double Hashing, and Separate Chaining. Enter any PRN (like 1251070718) and it shows the exact bucket and probe path.\n"
         "• Unit 3 (Stack, DEPQ & Queue): Live Infix-to-Postfix calculator + Double-Ended Priority Queue (Min-Max Heap) showing both Top-3 toppers and Bottom-3 students needing support + FCFS/Round-Robin & Josephus viva scheduler.\n"
         "• Unit 4 (BST): Builds a Binary Search Tree over all 75 student scores (/api/dsa/bst-range) and runs a range query [Min%, Max%], showing how many tree nodes were visited vs total 75.\n"
         "• Unit 5 (Heaps): Binary Max-Heap Top-K extractor (Top 3, 5, or 10) + Leftist/Binomial/Fibonacci heap merge reference.\n"
         "• Unit 6 (Graphs): Live cycle check, BFS order, and shortest path summary.")
add_item("What to say to Sir: ",
         "\"Sir, this tab lets you test every single unit of our DS syllabus live on our 75 students. For example, in Unit 2 if I type a student's PRN, it hashes it with djb2 mod 97 and shows the exact probe path; in Unit 4, it searches a Binary Search Tree for students between 88% and 100% while pruning the rest of the tree.\"")

doc.add_paragraph()

# Section 5: Tab 4 - Curriculum & Mentoring Graph
add_h("5. Tab 4: Curriculum & Mentoring Graph (/curriculum-graph)", level=1)
add_item("What problem is it solving? ",
         "Grades alone don't show two critical academic problems: (1) Which prerequisite subject is blocking a student from reaching Capstone/advanced courses, and (2) How to pair strong students with struggling students for peer mentoring in the most balanced way.")
add_item("How does it help? ",
         "It gives faculty a visual Directed Acyclic Graph (DAG) of course prerequisites (FPL -> DM / COA -> DS -> DAA -> CAPSTONE) with interactive BFS, DFS, and Dijkstra path buttons, plus a live Peer Mentoring list that pairs top scholars with students who need help.")
add_item("What DSA concepts are used & how did we implement them? ",
         "• Prerequisite DAG + 3-Color DFS Cycle Detection: Verifies there are 0 circular dependencies between courses.\n"
         "• BFS & DFS Traversals: Highlights the exact level-order (BFS) and depth-first (DFS) course paths directly on the SVG graph.\n"
         "• Dijkstra's Shortest Path: Highlights the shortest remedial route (FPL -> DS -> DAA -> CAPSTONE) on the SVG.\n"
         "• Peer Mentoring MST (Kruskal/Prim): Pulls the live sorted cohort from DSAService.rank_students and pairs our top scorers (e.g., Hemanya 99.5%) with lower-scoring students (e.g., Amit 40.5%), calculating each bridge's score gap and total mentoring cost.")
add_item("What to say to Sir: ",
         "\"Sir, the Graph tab applies Unit 6 in two ways: on the left, we model course prerequisites as a DAG where you can click BFS, DFS, or Dijkstra to see the shortest path to Capstone with zero cycles; on the right, we use the live Merit List scores to build peer-mentoring bridges pairing our top scorers with students who need support.\"")

doc.add_paragraph()

# Section 6: Quick 1-Minute Cheat Sheet Table
add_h("6. Quick 1-Minute Viva Cheat-Sheet", level=1)
tbl = doc.add_table(rows=1, cols=4)
tbl.style = "Light Grid Accent 1"
h = tbl.rows[0].cells
h[0].text = "Tab"
h[1].text = "Problem Solved"
h[2].text = "Main DSA Used"
h[3].text = "Connection to Other Tabs"

rows = [
    ("Assessments", "Scattered marks across 3 courses & 4 exam types", "PRN-indexed 3D Row-Major Table", "Feeds updated marks into Merit List, DSA Lab & Graph"),
    ("Merit List", "Manual ranking errors & rigid grading rules", "Shunting-Yard Stack + Heapsort / MergeSort / QuickSort", "Computes 0–100% scores, SGPA (max 10) & ranks for Graph"),
    ("DSA Lab", "Proving DSA works on real data, not dummy arrays", "Sparse Matrix, djb2 Hash, Stack, DEPQ, BST, Max-Heap", "Tests the exact 75-student dataset live across Units 1–6"),
    ("Graph", "Unclear course prerequisites & mentoring pairs", "DAG, 3-Color DFS, BFS, Dijkstra, Peer Mentoring MST", "Uses live Merit List scores to pair top mentors with mentees"),
]
for r_data in rows:
    rc = tbl.add_row().cells
    for i, val in enumerate(r_data):
        rc[i].text = val

out_path = r"d:\VIT PUNE\SEM3\ds cp\4_tabs.docx"
doc.save(out_path)
print("Successfully generated:", out_path)
