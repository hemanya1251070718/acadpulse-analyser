"""
Pure Hand-Coded Graph Algorithms Engine for AcadPulse (Zero External Graph Libraries)

Implements from scratch:
1. BinaryMinHeap (push, pop, sift_up, sift_down) for Dijkstra's Priority Queue.
2. Adjacency List & Adjacency Matrix builder + Real Memory Comparison Calculator.
3. 3-Color DFS Cycle Detection (directed graph).
4. Topological Sort using Kahn's Algorithm (FIFO Queue + In-Degree tracking).
5. Course Failure Impact Reachability (BFS Queue & DFS Stack).
6. Connected Components (BFS over Undirected Graph) for Shared At-Risk Study Groups.
7. Dijkstra's Shortest Path (with BinaryMinHeap) for Weighted Topic Revision Planning.
8. Capacity-Constrained Bipartite Matching (Residual Graph + Augmenting Path BFS, capacity=3 per mentor).

Every algorithm produces a structured step-by-step execution trace (`trace`) for interactive playback.
"""

from collections import deque

try:
    from courses_config import (
        COURSES,
        COURSE_KEYS,
        COURSE_MAP,
        CURRICULUM_EDGES,
        CURRICULUM_NODES,
        FACULTY_MENTOR_POOL,
        REVISION_TOPIC_EDGES,
        REVISION_TOPIC_NODES,
    )
except ImportError:
    from backend.courses_config import (
        COURSES,
        COURSE_KEYS,
        COURSE_MAP,
        CURRICULUM_EDGES,
        CURRICULUM_NODES,
        FACULTY_MENTOR_POOL,
        REVISION_TOPIC_EDGES,
        REVISION_TOPIC_NODES,
    )


class BinaryMinHeap:
    """Hand-coded Binary Min-Heap storing (priority, tie_breaker, item) tuples."""

    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def is_empty(self):
        return len(self._data) == 0

    def push(self, priority, item):
        self._data.append((priority, str(item), item))
        self._sift_up(len(self._data) - 1)

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty BinaryMinHeap")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top[0], top[2]

    def _sift_up(self, idx):
        while idx > 0:
            parent = (idx - 1) // 2
            if self._data[idx] < self._data[parent]:
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx):
        n = len(self._data)
        while True:
            smallest = idx
            left = 2 * idx + 1
            right = 2 * idx + 2
            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right
            if smallest != idx:
                self._data[idx], self._data[smallest] = self._data[smallest], self._data[idx]
                idx = smallest
            else:
                break

    def snapshot(self, limit=8):
        ordered = sorted(self._data[:])[:limit]
        return [f"{item}:{round(prio, 1)}h" for prio, _, item in ordered]


PSEUDOCODE_BANK = {
    "topo_kahn": [
        "1. Compute in_degree[v] = 0 for each vertex v in V",
        "2. Enqueue all vertices u with in_degree[u] == 0 into Q",
        "3. While Q is not empty: u = Q.dequeue(); append u to topo_order",
        "4. For each neighbor (u -> v): in_degree[v] -= 1; if 0 -> Q.enqueue(v)",
        "5. If len(topo_order) < |V| -> Cycle detected; else valid DAG order",
    ],
    "cycle_dfs": [
        "1. Initialize color[v] = WHITE (0) for all v in V",
        "2. For each unvisited node u: run DFS(u)",
        "3. Mark color[u] = GRAY (1) on recursion entry",
        "4. For each edge (u -> v): if GRAY(v) -> BACK-EDGE CYCLE FOUND!",
        "5. After exploring neighbors, mark color[u] = BLACK (2)",
    ],
    "bfs_impact": [
        "1. Initialize visited = {start}, Q = Queue([start])",
        "2. While Q is not empty: u = Q.dequeue()",
        "3. For each dependent course (u -> v) in adj[u]:",
        "4.   If v not in visited: visited.add(v); Q.enqueue(v)",
        "5. Return visited \\ {start} as blocked downstream courses",
    ],
    "connected_components": [
        "1. Initialize visited = set(), components = []",
        "2. For each student s in V:",
        "3.   If s not in visited: start BFS/DFS queue Q = [s]",
        "4.   Collect all reachable peers sharing at-risk courses into group",
        "5. Append group to components (study pod)",
    ],
    "dijkstra": [
        "1. dist[v] = INF for all v; dist[src] = 0; MinHeap.push((0, src))",
        "2. While MinHeap not empty: (d, u) = MinHeap.pop()",
        "3. If u in settled or u == target: mark settled / stop early",
        "4. For each (u -> v, weight w): if d + w < dist[v]:",
        "5.   dist[v] = d + w; parent[v] = u; MinHeap.push((dist[v], v))",
    ],
    "bipartite_cap3": [
        "1. Build Residual Network: Source -> Students (cap 1), Mentors -> Sink (cap 3)",
        "2. While BFS finds augmenting path Source ~> Sink in residual graph:",
        "3.   Compute bottleneck flow (min residual cap = 1)",
        "4.   Augment forward flow (+1) and add reverse residual edge (-1)",
        "5. Read saturated Student -> Mentor edges for max matching",
    ],
}


def build_representations(nodes, edges, directed=True, weighted=True):
    """
    Constructs both an Adjacency List and a V x V Adjacency Matrix from scratch,
    plus exact memory footprint calculations grounded in actual V and E counts.
    """
    node_ids = [n["id"] if isinstance(n, dict) else str(n) for n in nodes]
    idx_map = {nid: i for i, nid in enumerate(node_ids)}
    v_count = len(node_ids)

    adj_list = {nid: [] for nid in node_ids}
    matrix = [[0 for _ in range(v_count)] for _ in range(v_count)]

    seen_undirected = set()
    e_count = 0

    for edge in edges:
        if len(edge) == 2:
            u, v = edge
            w = 1
        else:
            u, v, w = edge[0], edge[1], edge[2]
        if u not in idx_map or v not in idx_map:
            continue

        if directed:
            adj_list[u].append({"to": v, "weight": w})
            matrix[idx_map[u]][idx_map[v]] = w if weighted else 1
            e_count += 1
        else:
            pair = tuple(sorted((str(u), str(v))))
            if pair in seen_undirected:
                continue
            seen_undirected.add(pair)
            adj_list[u].append({"to": v, "weight": w})
            adj_list[v].append({"to": u, "weight": w})
            matrix[idx_map[u]][idx_map[v]] = w if weighted else 1
            matrix[idx_map[v]][idx_map[u]] = w if weighted else 1
            e_count += 1

    max_possible = (v_count * (v_count - 1)) if directed else ((v_count * (v_count - 1)) // 2)
    density = round((e_count / max_possible) * 100.0, 2) if max_possible > 0 else 0.0

    # Memory estimate (conceptual 64-bit / 8-byte pointers & entries):
    # Adjacency List: V bucket headers (8B) + (E if directed else 2*E) node entries (16B each for target + weight)
    stored_edge_records = e_count if directed else (2 * e_count)
    adj_list_bytes = (v_count * 8) + (stored_edge_records * 16)
    # Adjacency Matrix: V * V cells * 8 bytes per number
    adj_matrix_bytes = (v_count * v_count) * 8

    return {
        "V": v_count,
        "E": e_count,
        "directed": directed,
        "weighted": weighted,
        "density_pct": density,
        "nodes": node_ids,
        "adj_list": adj_list,
        "adj_matrix": matrix,
        "memory": {
            "adj_list_bytes": adj_list_bytes,
            "adj_matrix_bytes": adj_matrix_bytes,
            "adj_list_formula": f"{v_count} headers*8B + {stored_edge_records} edges*16B",
            "adj_matrix_formula": f"{v_count}x{v_count} cells*8B",
            "savings_pct": round(((adj_matrix_bytes - adj_list_bytes) / adj_matrix_bytes) * 100.0, 1)
            if adj_matrix_bytes > 0
            else 0.0,
            "winner": "Adjacency List" if adj_list_bytes <= adj_matrix_bytes else "Adjacency Matrix",
        },
    }


def detect_cycle_dfs(nodes, edges):
    """
    3-Color DFS Cycle Detection (WHITE=0, GRAY=1, BLACK=2) with full trace replay.
    """
    node_ids = [n["id"] if isinstance(n, dict) else str(n) for n in nodes]
    if not node_ids:
        return {
            "has_cycle": False,
            "cycle_path": [],
            "dfs_order": [],
            "trace": [],
            "pseudocode": PSEUDOCODE_BANK["cycle_dfs"],
        }

    adj = {nid: [] for nid in node_ids}
    for edge in edges:
        u, v = edge[0], edge[1]
        if u in adj and v in adj:
            adj[u].append(v)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = {nid: WHITE for nid in node_ids}
    parent = {nid: None for nid in node_ids}
    dfs_order = []
    cycle_path = []
    trace = []

    def add_trace(curr, active_edges, stack_snap, line_no, msg):
        trace.append({
            "step": len(trace) + 1,
            "current_node": curr,
            "visited": [nid for nid in node_ids if color[nid] == BLACK],
            "visiting": [nid for nid in node_ids if color[nid] == GRAY],
            "frontier_label": "Recursion Stack",
            "frontier": list(stack_snap),
            "highlighted_edges": list(active_edges),
            "pseudocode_line": line_no,
            "message": msg,
        })

    add_trace(None, [], [], 1, f"Initialized {len(node_ids)} vertices as WHITE (Unvisited).")

    def dfs(u, rec_stack):
        nonlocal cycle_path
        color[u] = GRAY
        rec_stack.append(u)
        dfs_order.append(u)
        add_trace(u, [], rec_stack, 3, f"Enter {u}: mark GRAY (on active recursion stack).")

        for v in adj[u]:
            if color[v] == GRAY:
                # Reconstruct exact directed cycle
                cycle = [v]
                cur = u
                while cur != v and cur is not None:
                    cycle.append(cur)
                    cur = parent[cur]
                cycle.append(v)
                cycle.reverse()
                cycle_path = cycle
                add_trace(v, [(u, v)], rec_stack, 4, f"BACK-EDGE {u} -> {v} hits GRAY node! Cycle: {' -> '.join(cycle)}")
                return True
            elif color[v] == WHITE:
                parent[v] = u
                add_trace(u, [(u, v)], rec_stack, 4, f"Traverse tree edge {u} -> {v}.")
                if dfs(v, rec_stack):
                    return True

        color[u] = BLACK
        rec_stack.pop()
        add_trace(u, [], rec_stack, 5, f"Finished {u}: mark BLACK (Settled safe).")
        return False

    has_cycle = False
    for start in node_ids:
        if color[start] == WHITE:
            if dfs(start, []):
                has_cycle = True
                break

    return {
        "has_cycle": has_cycle,
        "cycle_path": cycle_path,
        "dfs_order": dfs_order,
        "trace": trace,
        "pseudocode": PSEUDOCODE_BANK["cycle_dfs"],
    }


def topological_sort_kahn(nodes, edges):
    """
    Kahn's Topological Sort using an explicit FIFO Queue and In-Degree array.
    """
    node_ids = [n["id"] if isinstance(n, dict) else str(n) for n in nodes]
    if not node_ids:
        return {
            "order": [],
            "has_cycle": False,
            "in_degrees": {},
            "trace": [],
            "pseudocode": PSEUDOCODE_BANK["topo_kahn"],
        }

    adj = {nid: [] for nid in node_ids}
    in_deg = {nid: 0 for nid in node_ids}
    for edge in edges:
        u, v = edge[0], edge[1]
        if u in adj and v in adj:
            adj[u].append(v)
            in_deg[v] += 1

    q = deque([nid for nid in node_ids if in_deg[nid] == 0])
    order = []
    trace = []

    trace.append({
        "step": 1,
        "current_node": None,
        "visited": [],
        "frontier_label": "FIFO Queue (in_deg == 0)",
        "frontier": list(q),
        "highlighted_edges": [],
        "pseudocode_line": 2,
        "message": f"Seeded queue with {len(q)} zero-prerequisite courses: {', '.join(q) or 'None'}.",
    })

    while q:
        u = q.popleft()
        order.append(u)
        trace.append({
            "step": len(trace) + 1,
            "current_node": u,
            "visited": list(order),
            "frontier_label": "FIFO Queue (in_deg == 0)",
            "frontier": list(q),
            "highlighted_edges": [],
            "pseudocode_line": 3,
            "message": f"Dequeued {u} -> safe semester order position #{len(order)}.",
        })

        for v in adj[u]:
            in_deg[v] -= 1
            msg = f"Relax {u} -> {v}: remaining prerequisites for {v} = {in_deg[v]}."
            if in_deg[v] == 0:
                q.append(v)
                msg += f" Enqueued {v}!"
            trace.append({
                "step": len(trace) + 1,
                "current_node": u,
                "visited": list(order),
                "frontier_label": "FIFO Queue (in_deg == 0)",
                "frontier": list(q),
                "highlighted_edges": [(u, v)],
                "pseudocode_line": 4,
                "message": msg,
            })

    has_cycle = len(order) < len(node_ids)
    trace.append({
        "step": len(trace) + 1,
        "current_node": None,
        "visited": list(order),
        "frontier_label": "FIFO Queue (in_deg == 0)",
        "frontier": [],
        "highlighted_edges": [],
        "pseudocode_line": 5,
        "message": "CYCLE DETECTED: Not all courses could be scheduled!" if has_cycle else f"Valid Topological Schedule verified for all {len(order)} courses.",
    })

    return {
        "order": order,
        "has_cycle": has_cycle,
        "in_degrees": in_deg,
        "trace": trace,
        "pseudocode": PSEUDOCODE_BANK["topo_kahn"],
    }


def course_failure_impact(nodes, edges, start_course, mode="bfs"):
    """
    Computes all downstream courses blocked if a student fails `start_course`,
    using hand-written BFS (Queue) or DFS (Stack), with trace replay.
    """
    node_map = {
        (n["id"] if isinstance(n, dict) else str(n)): (n if isinstance(n, dict) else {"id": str(n)})
        for n in nodes
    }
    node_ids = list(node_map.keys())
    if not node_ids or start_course not in node_map:
        return {
            "start_course": start_course,
            "mode": mode,
            "direct_blocked": [],
            "downstream_blocked": [],
            "affected_credits": 0,
            "trace": [],
            "pseudocode": PSEUDOCODE_BANK["bfs_impact"],
        }

    adj = {nid: [] for nid in node_ids}
    for edge in edges:
        u, v = edge[0], edge[1]
        if u in adj and v in adj:
            adj[u].append(v)

    visited = [start_course]
    visited_set = {start_course}
    frontier = deque([start_course]) if mode == "bfs" else [start_course]
    trace = []
    frontier_label = "BFS Queue" if mode == "bfs" else "DFS Stack"

    trace.append({
        "step": 1,
        "current_node": start_course,
        "visited": list(visited),
        "frontier_label": frontier_label,
        "frontier": list(frontier),
        "highlighted_edges": [],
        "pseudocode_line": 1,
        "message": f"Simulating failure in {start_course}. Seeded {frontier_label} with [{start_course}].",
    })

    while frontier:
        u = frontier.popleft() if mode == "bfs" else frontier.pop()
        trace.append({
            "step": len(trace) + 1,
            "current_node": u,
            "visited": list(visited),
            "frontier_label": frontier_label,
            "frontier": list(frontier),
            "highlighted_edges": [],
            "pseudocode_line": 2,
            "message": f"Popped {u} to inspect dependent courses.",
        })
        for v in adj[u]:
            if v not in visited_set:
                visited_set.add(v)
                visited.append(v)
                frontier.append(v)
                trace.append({
                    "step": len(trace) + 1,
                    "current_node": u,
                    "visited": list(visited),
                    "frontier_label": frontier_label,
                    "frontier": list(frontier),
                    "highlighted_edges": [(u, v)],
                    "pseudocode_line": 4,
                    "message": f"{u} -> {v} unlocked dependency: failing {start_course} blocks {v}.",
                })

    downstream = [c for c in visited if c != start_course]
    direct = list(adj[start_course])
    affected_credits = sum(int(node_map[c].get("credits", 3)) for c in visited)

    trace.append({
        "step": len(trace) + 1,
        "current_node": None,
        "visited": list(visited),
        "frontier_label": frontier_label,
        "frontier": [],
        "highlighted_edges": [],
        "pseudocode_line": 5,
        "message": f"Impact complete: {len(downstream)} downstream course(s) blocked ({affected_credits} total credits impacted).",
    })

    return {
        "start_course": start_course,
        "mode": mode,
        "direct_blocked": direct,
        "downstream_blocked": downstream,
        "downstream_details": [node_map[c] for c in downstream],
        "affected_credits": affected_credits,
        "trace": trace,
        "pseudocode": PSEUDOCODE_BANK["bfs_impact"],
    }


def connected_components(nodes, undirected_edges):
    """
    Hand-written BFS Connected Components over an Undirected Graph.
    """
    node_ids = [n["id"] if isinstance(n, dict) else str(n) for n in nodes]
    if not node_ids:
        return {
            "components": [],
            "component_count": 0,
            "isolated_count": 0,
            "trace": [],
            "pseudocode": PSEUDOCODE_BANK["connected_components"],
        }

    adj = {nid: [] for nid in node_ids}
    edge_meta = {}
    for edge in undirected_edges:
        u, v = edge[0], edge[1]
        w = edge[2] if len(edge) > 2 else 1
        if u in adj and v in adj and u != v:
            if v not in adj[u]:
                adj[u].append(v)
            if u not in adj[v]:
                adj[v].append(u)
            edge_meta[(u, v)] = w
            edge_meta[(v, u)] = w

    visited = set()
    visited_order = []
    components = []
    trace = []

    trace.append({
        "step": 1,
        "current_node": None,
        "visited": [],
        "frontier_label": "Component BFS Queue",
        "frontier": [],
        "highlighted_edges": [],
        "pseudocode_line": 1,
        "message": f"Scanning {len(node_ids)} nodes and {len(undirected_edges)} shared-subject links.",
    })

    for start in node_ids:
        if start in visited:
            continue
        comp = []
        q = deque([start])
        visited.add(start)
        visited_order.append(start)

        trace.append({
            "step": len(trace) + 1,
            "current_node": start,
            "visited": list(visited_order),
            "frontier_label": "Component BFS Queue",
            "frontier": list(q),
            "highlighted_edges": [],
            "pseudocode_line": 3,
            "message": f"Started Study Pod #{len(components) + 1} from seed {start}.",
        })

        while q:
            u = q.popleft()
            comp.append(u)
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    visited_order.append(v)
                    q.append(v)
                    trace.append({
                        "step": len(trace) + 1,
                        "current_node": u,
                        "visited": list(visited_order),
                        "frontier_label": "Component BFS Queue",
                        "frontier": list(q),
                        "highlighted_edges": [(u, v)],
                        "pseudocode_line": 4,
                        "message": f"Linked {u} <-> {v} into Study Pod #{len(components) + 1}.",
                    })

        components.append(comp)
        trace.append({
            "step": len(trace) + 1,
            "current_node": None,
            "visited": list(visited_order),
            "frontier_label": "Component BFS Queue",
            "frontier": [],
            "highlighted_edges": [],
            "pseudocode_line": 5,
            "message": f"Completed Study Pod #{len(components)} with {len(comp)} member(s).",
        })

    components.sort(key=len, reverse=True)
    return {
        "components": components,
        "component_count": len(components),
        "isolated_count": sum(1 for c in components if len(c) == 1),
        "trace": trace,
        "pseudocode": PSEUDOCODE_BANK["connected_components"],
    }


def dijkstra_shortest_path(nodes, edges, src, target, directed=True):
    """
    Hand-coded Dijkstra's Algorithm using our own BinaryMinHeap.
    """
    node_ids = [n["id"] if isinstance(n, dict) else str(n) for n in nodes]
    if not node_ids or src not in node_ids or target not in node_ids:
        return {
            "reachable": False,
            "total_hours": None,
            "path": [],
            "distances": {},
            "trace": [],
            "pseudocode": PSEUDOCODE_BANK["dijkstra"],
        }

    adj = {nid: [] for nid in node_ids}
    for edge in edges:
        u, v, w = edge[0], edge[1], float(edge[2])
        if u in adj and v in adj:
            adj[u].append((v, w))
            if not directed:
                adj[v].append((u, w))

    INF = float("inf")
    dist = {nid: INF for nid in node_ids}
    parent = {nid: None for nid in node_ids}
    settled = []
    settled_set = set()
    heap = BinaryMinHeap()
    trace = []

    dist[src] = 0.0
    heap.push(0.0, src)
    trace.append({
        "step": 1,
        "current_node": src,
        "visited": [],
        "frontier_label": "Min-Heap Priority Queue",
        "frontier": heap.snapshot(),
        "highlighted_edges": [],
        "pseudocode_line": 1,
        "message": f"Initialized dist[{src}] = 0.0h; pushed ({src}, 0.0h) into BinaryMinHeap.",
    })

    while not heap.is_empty():
        d, u = heap.pop()
        if u in settled_set:
            continue
        settled_set.add(u)
        settled.append(u)

        trace.append({
            "step": len(trace) + 1,
            "current_node": u,
            "visited": list(settled),
            "frontier_label": "Min-Heap Priority Queue",
            "frontier": heap.snapshot(),
            "highlighted_edges": [(parent[u], u)] if parent[u] else [],
            "pseudocode_line": 2,
            "message": f"Popped min-cost topic {u} at cumulative {round(d, 2)}h.",
        })

        if u == target:
            trace.append({
                "step": len(trace) + 1,
                "current_node": u,
                "visited": list(settled),
                "frontier_label": "Min-Heap Priority Queue",
                "frontier": heap.snapshot(),
                "highlighted_edges": [(parent[u], u)] if parent[u] else [],
                "pseudocode_line": 3,
                "message": f"Reached target {target}! Minimum total revision = {round(d, 2)}h.",
            })
            break

        for v, w in adj[u]:
            if v in settled_set:
                continue
            cand = d + w
            if cand < dist[v]:
                dist[v] = cand
                parent[v] = u
                heap.push(cand, v)
                trace.append({
                    "step": len(trace) + 1,
                    "current_node": u,
                    "visited": list(settled),
                    "frontier_label": "Min-Heap Priority Queue",
                    "frontier": heap.snapshot(),
                    "highlighted_edges": [(u, v)],
                    "pseudocode_line": 5,
                    "message": f"Relaxed {u} -> {v} (+{w}h): improved dist[{v}] to {round(cand, 2)}h.",
                })

    if dist[target] == INF:
        return {
            "reachable": False,
            "total_hours": None,
            "path": [],
            "distances": {k: (None if val == INF else round(val, 2)) for k, val in dist.items()},
            "trace": trace,
            "pseudocode": PSEUDOCODE_BANK["dijkstra"],
        }

    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()

    return {
        "reachable": True,
        "total_hours": round(dist[target], 2),
        "path": path,
        "distances": {k: (None if val == INF else round(val, 2)) for k, val in dist.items()},
        "trace": trace,
        "pseudocode": PSEUDOCODE_BANK["dijkstra"],
    }


def bipartite_match_cap3(students_left, mentors_right, student_mentor_edges, default_cap=3):
    """
    Hand-coded Maximum Bipartite Flow Matching using Residual Network + BFS Augmenting Paths
    (Edmonds-Karp) where each Faculty Mentor has hard capacity 3.
    `students_left`: list of dicts {"id": ..., "label": ...}
    `mentors_right`: list of dicts {"id": ..., "name": ..., "capacity": 3}
    `student_mentor_edges`: list of (student_id, mentor_id)
    """
    if not students_left or not mentors_right:
        return {
            "matched_pairs": [],
            "unmatched_students": [s["id"] if isinstance(s, dict) else str(s) for s in students_left],
            "mentor_loads": [],
            "total_matched": 0,
            "total_candidates": len(students_left),
            "trace": [],
            "pseudocode": PSEUDOCODE_BANK["bipartite_cap3"],
        }

    SRC = "__SOURCE__"
    SNK = "__SINK__"
    cap = {}
    adj = {SRC: [], SNK: []}

    def add_flow_edge(u, v, c):
        adj.setdefault(u, [])
        adj.setdefault(v, [])
        if v not in adj[u]:
            adj[u].append(v)
        if u not in adj[v]:
            adj[v].append(u)
        cap[(u, v)] = cap.get((u, v), 0) + c
        cap.setdefault((v, u), 0)

    s_ids = []
    s_lookup = {}
    for s in students_left:
        sid = s["id"] if isinstance(s, dict) else str(s)
        s_ids.append(sid)
        s_lookup[sid] = s if isinstance(s, dict) else {"id": sid, "label": sid}
        add_flow_edge(SRC, sid, 1)

    m_ids = []
    m_lookup = {}
    for m in mentors_right:
        mid = m["id"] if isinstance(m, dict) else str(m)
        m_cap = int(m.get("capacity", default_cap)) if isinstance(m, dict) else default_cap
        m_ids.append(mid)
        m_lookup[mid] = m if isinstance(m, dict) else {"id": mid, "name": mid, "capacity": m_cap}
        add_flow_edge(mid, SNK, m_cap)

    valid_s = set(s_ids)
    valid_m = set(m_ids)
    for edge in student_mentor_edges:
        sid, mid = edge[0], edge[1]
        if sid in valid_s and mid in valid_m:
            add_flow_edge(sid, mid, 1)

    trace = [{
        "step": 1,
        "current_node": SRC,
        "visited": [],
        "frontier_label": "Augmenting Path BFS",
        "frontier": [SRC],
        "highlighted_edges": [],
        "pseudocode_line": 1,
        "message": f"Built flow graph: {len(s_ids)} students -> {len(m_ids)} mentors (capacity {default_cap} each).",
    }]

    # Edmonds-Karp BFS augmenting paths
    while True:
        parent = {SRC: None}
        q = deque([SRC])
        found_sink = False
        while q and not found_sink:
            u = q.popleft()
            for v in adj.get(u, []):
                if v not in parent and cap.get((u, v), 0) > 0:
                    parent[v] = u
                    if v == SNK:
                        found_sink = True
                        break
                    q.append(v)

        if not found_sink:
            break

        # Augment path by 1
        path_nodes = []
        v = SNK
        while v is not None:
            path_nodes.append(v)
            u = parent[v]
            if u is not None:
                cap[(u, v)] -= 1
                cap[(v, u)] += 1
            v = u
        path_nodes.reverse()
        core_path = [p for p in path_nodes if p not in (SRC, SNK)]
        highlighted = [(core_path[i], core_path[i + 1]) for i in range(len(core_path) - 1)]

        trace.append({
            "step": len(trace) + 1,
            "current_node": core_path[-1] if core_path else None,
            "visited": list(core_path),
            "frontier_label": "Augmenting Path BFS",
            "frontier": core_path,
            "highlighted_edges": highlighted,
            "pseudocode_line": 4,
            "message": f"Augmented flow path: {' -> '.join(core_path)} (+1 assignment).",
        })

    matched_pairs = []
    matched_students = set()
    mentor_assigned = {mid: [] for mid in m_ids}

    for sid in s_ids:
        for mid in adj.get(sid, []):
            if mid in valid_m and cap.get((mid, sid), 0) > 0:
                matched_students.add(sid)
                s_info = s_lookup[sid]
                m_info = m_lookup[mid]
                mentor_assigned[mid].append(s_info.get("name", sid))
                matched_pairs.append({
                    "student_id": sid,
                    "student_name": s_info.get("name", sid),
                    "division": s_info.get("division", ""),
                    "weakest_subject": s_info.get("weakest_subject", ""),
                    "mentor_id": mid,
                    "mentor_name": m_info.get("name", mid),
                    "mentor_subject": m_info.get("subject", ""),
                })
                break

    unmatched = [s_lookup[sid] for sid in s_ids if sid not in matched_students]
    mentor_loads = []
    for mid in m_ids:
        m_info = m_lookup[mid]
        m_cap = int(m_info.get("capacity", default_cap))
        assigned_list = mentor_assigned[mid]
        mentor_loads.append({
            "id": mid,
            "name": m_info.get("name", mid),
            "subject": m_info.get("subject", ""),
            "role": m_info.get("role", ""),
            "assigned": len(assigned_list),
            "capacity": m_cap,
            "mentees": assigned_list,
        })

    trace.append({
        "step": len(trace) + 1,
        "current_node": None,
        "visited": [p["student_id"] for p in matched_pairs],
        "frontier_label": "Augmenting Path BFS",
        "frontier": [],
        "highlighted_edges": [(p["student_id"], p["mentor_id"]) for p in matched_pairs],
        "pseudocode_line": 5,
        "message": f"Optimal matching complete: {len(matched_pairs)}/{len(s_ids)} students matched within mentor cap {default_cap}.",
    })

    return {
        "matched_pairs": matched_pairs,
        "unmatched_students": unmatched,
        "mentor_loads": mentor_loads,
        "total_matched": len(matched_pairs),
        "total_candidates": len(s_ids),
        "trace": trace,
        "pseudocode": PSEUDOCODE_BANK["bipartite_cap3"],
    }


def build_graphs_dashboard_payload(
    students,
    failed_course="DS",
    impact_mode="bfs",
    study_threshold=72.0,
    study_division="ALL",
    rev_start="ARRAYS",
    rev_target="SHORTEST_PATHS",
    mentor_division="ALL",
    repr_graph="curriculum",
):
    """
    Aggregates all 4 real-data graph use cases + step-by-step traces +
    adjacency list vs adjacency matrix memory comparison for /api/graphs/overview.
    """
    try:
        from dsa_service import DSAService
    except ImportError:
        from backend.dsa_service import DSAService

    # 1. Prerequisite DAG: Cycle Detection, Kahn's Topological Sort, Failure Impact BFS/DFS
    cycle_res = detect_cycle_dfs(CURRICULUM_NODES, CURRICULUM_EDGES)
    topo_res = topological_sort_kahn(CURRICULUM_NODES, CURRICULUM_EDGES)
    impact_res = course_failure_impact(CURRICULUM_NODES, CURRICULUM_EDGES, failed_course, mode=impact_mode)

    # 2. Study Groups (Connected Components over Real At-Risk Students Sharing Weak Subjects)
    radar_res = DSAService.build_remedial_radar(students, threshold=study_threshold, division=study_division)
    flagged_all = radar_res.get("flagged_students", [])
    # Focus visualizable study-group subgraph on up to 16 flagged students so edges are legible & real
    sg_students = flagged_all[:16]
    sg_nodes = [
        {
            "id": str(s["prn"]),
            "label": s["name"].split()[0],
            "full_name": s["name"],
            "division": s["division"],
            "weak_subjects": s["at_risk_subjects"] or [s["weakest_subject"]],
            "score": s["overall_score"],
        }
        for s in sg_students
    ]
    sg_edges = []
    for i in range(len(sg_nodes)):
        set_i = set(sg_nodes[i]["weak_subjects"])
        for j in range(i + 1, len(sg_nodes)):
            shared = sorted(set_i & set(sg_nodes[j]["weak_subjects"]))
            if shared:
                sg_edges.append((sg_nodes[i]["id"], sg_nodes[j]["id"], len(shared), shared))

    comp_res = connected_components(sg_nodes, [(e[0], e[1], e[2]) for e in sg_edges])
    node_info_map = {n["id"]: n for n in sg_nodes}
    study_pods = []
    for idx, comp_ids in enumerate(comp_res["components"], start=1):
        sub_union = sorted({sub for cid in comp_ids for sub in node_info_map[cid]["weak_subjects"]})
        study_pods.append({
            "pod_id": idx,
            "size": len(comp_ids),
            "shared_subjects": sub_union,
            "members": [node_info_map[cid] for cid in comp_ids],
        })

    # 3. Weighted Topic Revision Plan (Dijkstra with Binary Min-Heap)
    dijkstra_res = dijkstra_shortest_path(
        REVISION_TOPIC_NODES,
        [(u, v, w) for u, v, w in REVISION_TOPIC_EDGES],
        src=rev_start,
        target=rev_target,
        directed=True,
    )

    # 4. Bipartite Mentor Matching (Capacity = 3 per mentor)
    mentor_radar = (
        radar_res
        if mentor_division == study_division
        else DSAService.build_remedial_radar(students, threshold=study_threshold, division=mentor_division)
    )
    cand_flagged = mentor_radar.get("flagged_students", [])
    # Show up to 24 high-priority flagged students matching against our 8 mentors (8 * 3 = 24 slots!)
    cand_slice = cand_flagged[:26]
    b_students = [
        {
            "id": str(s["prn"]),
            "name": s["name"],
            "division": s["division"],
            "weakest_subject": s["weakest_subject"],
            "at_risk_subjects": s["at_risk_subjects"] or [s["weakest_subject"]],
        }
        for s in cand_slice
    ]
    b_edges = []
    for st in b_students:
        st_weak = set(st["at_risk_subjects"])
        # Primary match: mentors in student's weakest subject, then other weak subjects
        primary = [m["id"] for m in FACULTY_MENTOR_POOL if m["subject"] == st["weakest_subject"]]
        secondary = [m["id"] for m in FACULTY_MENTOR_POOL if m["subject"] in st_weak and m["id"] not in primary]
        for mid in primary + secondary:
            b_edges.append((st["id"], mid))

    bipartite_res = bipartite_match_cap3(b_students, FACULTY_MENTOR_POOL, b_edges, default_cap=3)

    # 5. Adjacency List vs Adjacency Matrix on chosen real graph
    if repr_graph == "study_groups":
        repr_data = build_representations(sg_nodes, [(e[0], e[1], e[2]) for e in sg_edges], directed=False, weighted=True)
        repr_title = f"Study Groups Graph ({len(sg_nodes)} Flagged Students)"
    elif repr_graph == "revision":
        repr_data = build_representations(REVISION_TOPIC_NODES, REVISION_TOPIC_EDGES, directed=True, weighted=True)
        repr_title = "Topic Revision Graph (Hour Weights)"
    elif repr_graph == "bipartite":
        bi_nodes = [{"id": s["id"]} for s in b_students[:12]] + [{"id": m["id"]} for m in FACULTY_MENTOR_POOL]
        bi_sub_ids = {n["id"] for n in bi_nodes}
        bi_sub_edges = [(u, v, 1) for u, v in b_edges if u in bi_sub_ids and v in bi_sub_ids]
        repr_data = build_representations(bi_nodes, bi_sub_edges, directed=True, weighted=False)
        repr_title = "Mentor Bipartite Graph (Students -> Mentors)"
    else:
        repr_data = build_representations(CURRICULUM_NODES, CURRICULUM_EDGES, directed=True, weighted=True)
        repr_title = "Curriculum Prerequisite DAG (13 Courses)"

    return {
        "status": "success",
        "courses": COURSES,
        "curriculum": {
            "nodes": CURRICULUM_NODES,
            "edges": [{"from": u, "to": v, "weight": w} for u, v, w in CURRICULUM_EDGES],
            "cycle_check": cycle_res,
            "topological_sort": topo_res,
            "failure_impact": impact_res,
        },
        "study_groups": {
            "nodes": sg_nodes,
            "edges": [{"from": u, "to": v, "weight": w, "shared": sh} for u, v, w, sh in sg_edges],
            "pods": study_pods,
            "component_count": comp_res["component_count"],
            "isolated_count": comp_res["isolated_count"],
            "total_flagged_in_scope": len(flagged_all),
            "trace": comp_res["trace"],
            "pseudocode": comp_res["pseudocode"],
        },
        "revision_plan": {
            "nodes": REVISION_TOPIC_NODES,
            "edges": [{"from": u, "to": v, "hours": w} for u, v, w in REVISION_TOPIC_EDGES],
            "result": dijkstra_res,
        },
        "mentor_matching": {
            "students": b_students,
            "mentors": FACULTY_MENTOR_POOL,
            "edges": [{"from": u, "to": v} for u, v in b_edges],
            "result": bipartite_res,
        },
        "representation": {
            "key": repr_graph,
            "title": repr_title,
            **repr_data,
        },
    }
