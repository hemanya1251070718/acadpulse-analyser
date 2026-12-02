"""
Canonical Academic Course Catalog, Division Registry, and Curriculum Graph Definitions
Single source of truth synced across all AcadPulse backend modules and UI tabs.
"""

DIVISIONS = ["CS_A", "CS_B", "CS_C", "CS_D", "CS_E"]

COURSES = [
    {
        "key": "DS",
        "code": "CS2305",
        "slot": "S1",
        "category": "PCC",
        "title": "Data Structures-I",
        "label": "CS2305 - Data Structures-I",
        "short_label": "CS2305 (DS)",
        "credits": 4,
    },
    {
        "key": "LDM",
        "code": "CS2302",
        "slot": "S2",
        "category": "PCC",
        "title": "Logic Design and Microprocessor",
        "label": "CS2302 - Logic Design & Microprocessor",
        "short_label": "CS2302 (LDM)",
        "credits": 4,
    },
    {
        "key": "OOP",
        "code": "CS2303",
        "slot": "S3",
        "category": "PCC",
        "title": "Object Oriented Programming",
        "label": "CS2303 - Object Oriented Programming",
        "short_label": "CS2303 (OOP)",
        "credits": 4,
    },
    {
        "key": "DBMS",
        "code": "CS2304",
        "slot": "S4",
        "category": "PCC",
        "title": "Database Management System",
        "label": "CS2304 - Database Management System",
        "short_label": "CS2304 (DBMS)",
        "credits": 4,
    },
    {
        "key": "DM",
        "code": "MM0705",
        "slot": "S5",
        "category": "MDM",
        "title": "Discrete Mathematics",
        "label": "MM0705 - Discrete Mathematics",
        "short_label": "MM0705 (DM)",
        "credits": 3,
    },
    {
        "key": "CTC",
        "code": "HS2002",
        "slot": "S6",
        "category": "HSS",
        "title": "From Campus To Corporate - 1",
        "label": "HS2002 - From Campus To Corporate - 1",
        "short_label": "HS2002 (CTC)",
        "credits": 2,
    },
    {
        "key": "RAD",
        "code": "HS2001",
        "slot": "S7",
        "category": "AEC",
        "title": "Reasoning And Aptitude Development - 3",
        "label": "HS2001 - Reasoning & Aptitude Dev - 3",
        "short_label": "HS2001 (RAD)",
        "credits": 2,
    },
]

COURSE_KEYS = [c["key"] for c in COURSES]
COURSE_MAP = {c["key"]: c for c in COURSES}
COURSE_ALIASES = {"COA": "LDM", "CS201": "DS", "CS202": "LDM", "CS203": "DM"}


def normalize_course_key(key):
    if not key:
        return "DS"
    up = str(key).strip().upper()
    if up == "ALL":
        return "ALL"
    return COURSE_ALIASES.get(up, up if up in COURSE_MAP else "DS")


DEFAULT_MARK_TEMPLATE = {
    "DS": {"mse": 21.0, "ese": 36.0, "lab": 15.0, "proj": 16.0},
    "LDM": {"mse": 20.5, "ese": 35.5, "lab": 15.0, "proj": 15.5},
    "OOP": {"mse": 21.5, "ese": 37.0, "lab": 16.0, "proj": 16.0},
    "DBMS": {"mse": 21.0, "ese": 36.5, "lab": 15.5, "proj": 16.0},
    "DM": {"mse": 20.0, "ese": 35.0, "lab": 15.0, "proj": 15.0},
    "CTC": {"mse": 22.5, "ese": 38.5, "lab": 17.0, "proj": 17.0},
    "RAD": {"mse": 22.0, "ese": 38.0, "lab": 16.5, "proj": 16.5},
}

# Real Curriculum Prerequisite DAG connecting First-Year foundations, our 7 Sem-3 courses,
# and downstream Sem-4/5/Capstone courses so "Impact if Student Fails Course X" models
# genuine institutional academic progression.
CURRICULUM_NODES = [
    {"id": "FPL", "code": "ES1101", "name": "Fundamentals of Programming", "sem": 1, "credits": 4},
    {"id": "RAD", "code": "HS2001", "name": "Reasoning & Aptitude Dev - 3", "sem": 3, "credits": 2},
    {"id": "CTC", "code": "HS2002", "name": "From Campus To Corporate - 1", "sem": 3, "credits": 2},
    {"id": "DM", "code": "MM0705", "name": "Discrete Mathematics", "sem": 3, "credits": 3},
    {"id": "LDM", "code": "CS2302", "name": "Logic Design & Microprocessor", "sem": 3, "credits": 4},
    {"id": "OOP", "code": "CS2303", "name": "Object Oriented Programming", "sem": 3, "credits": 4},
    {"id": "DS", "code": "CS2305", "name": "Data Structures-I", "sem": 3, "credits": 4},
    {"id": "DBMS", "code": "CS2304", "name": "Database Management System", "sem": 3, "credits": 4},
    {"id": "OS", "code": "CS2401", "name": "Operating Systems", "sem": 4, "credits": 4},
    {"id": "DAA", "code": "CS2402", "name": "Design & Analysis of Algorithms", "sem": 4, "credits": 4},
    {"id": "SE", "code": "CS2403", "name": "Software Engineering & Design", "sem": 4, "credits": 3},
    {"id": "PLM", "code": "HS3001", "name": "Placement Readiness & Interviews", "sem": 5, "credits": 2},
    {"id": "CAPSTONE", "code": "CS3501", "name": "B.Tech Capstone Project", "sem": 6, "credits": 6},
]

# Directed edges (u, v, hours_weight): passing course u is required before taking course v
CURRICULUM_EDGES = [
    ("FPL", "DS", 4),
    ("FPL", "OOP", 3),
    ("FPL", "LDM", 4),
    ("DM", "DS", 3),
    ("DM", "DBMS", 3),
    ("DM", "DAA", 4),
    ("LDM", "OS", 5),
    ("DS", "DAA", 6),
    ("DS", "DBMS", 3),
    ("DS", "OS", 4),
    ("OOP", "DBMS", 3),
    ("OOP", "SE", 4),
    ("DBMS", "SE", 4),
    ("DBMS", "CAPSTONE", 5),
    ("DAA", "CAPSTONE", 6),
    ("OS", "CAPSTONE", 5),
    ("SE", "CAPSTONE", 4),
    ("RAD", "CTC", 2),
    ("CTC", "PLM", 3),
    ("RAD", "DAA", 2),
    ("PLM", "CAPSTONE", 3),
]

# Real CS2305 (Data Structures-I) + Sem-3 Revision Topic Graph with estimated revision hours
REVISION_TOPIC_NODES = [
    {"id": "ARRAYS", "label": "Arrays & Complexity (O-Notation)", "course": "CS2305"},
    {"id": "LINKED_LIST", "label": "Linked Lists (SLL/DLL/CLL)", "course": "CS2305"},
    {"id": "STACKS_QUEUES", "label": "Stacks, Queues & Shunting Yard", "course": "CS2305"},
    {"id": "RECURSION", "label": "Recursion & Recurrence (MM0705)", "course": "MM0705"},
    {"id": "TREES_BST", "label": "Binary Trees & BST / AVL", "course": "CS2305"},
    {"id": "HEAPS", "label": "Binary Heaps & Priority Queues", "course": "CS2305"},
    {"id": "HASHING", "label": "Hash Tables & Collision Probing", "course": "CS2305"},
    {"id": "GRAPHS_BFS_DFS", "label": "Graphs: BFS, DFS & Topo Sort", "course": "CS2305"},
    {"id": "SHORTEST_PATHS", "label": "Dijkstra & MST Optimization", "course": "CS2305"},
    {"id": "SQL_INDEXING", "label": "B-Tree Indexing (CS2304 DBMS)", "course": "CS2304"},
]

REVISION_TOPIC_EDGES = [
    ("ARRAYS", "LINKED_LIST", 2),
    ("ARRAYS", "STACKS_QUEUES", 2),
    ("ARRAYS", "HASHING", 3),
    ("ARRAYS", "RECURSION", 3),
    ("LINKED_LIST", "STACKS_QUEUES", 1.5),
    ("LINKED_LIST", "HASHING", 2),
    ("STACKS_QUEUES", "TREES_BST", 2.5),
    ("STACKS_QUEUES", "GRAPHS_BFS_DFS", 2),
    ("RECURSION", "TREES_BST", 2),
    ("RECURSION", "GRAPHS_BFS_DFS", 2.5),
    ("TREES_BST", "HEAPS", 2),
    ("TREES_BST", "SQL_INDEXING", 2.5),
    ("TREES_BST", "GRAPHS_BFS_DFS", 3),
    ("HEAPS", "SHORTEST_PATHS", 2.5),
    ("HASHING", "GRAPHS_BFS_DFS", 2),
    ("GRAPHS_BFS_DFS", "SHORTEST_PATHS", 2),
]

# Faculty Mentor Pool across our 7 Sem-3 courses (each mentor has hard capacity = 3 mentees)
FACULTY_MENTOR_POOL = [
    {"id": "FAC-DS-1", "name": "Prof. Ananya Deshmukh", "subject": "DS", "course_code": "CS2305", "role": "DS-I Lead Faculty", "capacity": 3},
    {"id": "FAC-DS-2", "name": "Prof. Rajesh Kulkarni", "subject": "DS", "course_code": "CS2305", "role": "DS-I Lab Coordinator", "capacity": 3},
    {"id": "FAC-LDM-1", "name": "Prof. Vikramaditya Patil", "subject": "LDM", "course_code": "CS2302", "role": "LDM Lead Faculty", "capacity": 3},
    {"id": "FAC-OOP-1", "name": "Prof. Meera Nair", "subject": "OOP", "course_code": "CS2303", "role": "OOP Lead Faculty", "capacity": 3},
    {"id": "FAC-DBMS-1", "name": "Prof. Rohan Gokhale", "subject": "DBMS", "course_code": "CS2304", "role": "DBMS Faculty Mentor", "capacity": 3},
    {"id": "FAC-DM-1", "name": "Prof. Siddharth Verma", "subject": "DM", "course_code": "MM0705", "role": "Discrete Math Lead", "capacity": 3},
    {"id": "FAC-CTC-1", "name": "Prof. Kavita Rao", "subject": "CTC", "course_code": "HS2002", "role": "Campus-to-Corporate Advisor", "capacity": 3},
    {"id": "FAC-RAD-1", "name": "Prof. Prasad Kale", "subject": "RAD", "course_code": "HS2001", "role": "Aptitude & Reasoning Coach", "capacity": 3},
]
