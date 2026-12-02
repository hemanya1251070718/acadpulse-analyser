import os
import sys
import unittest

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend.courses_config import CURRICULUM_EDGES, CURRICULUM_NODES, REVISION_TOPIC_EDGES, REVISION_TOPIC_NODES
from backend.data_manager import DataManager
from backend.graph_engine import (
    BinaryMinHeap,
    bipartite_match_cap3,
    build_graphs_dashboard_payload,
    build_representations,
    connected_components,
    course_failure_impact,
    detect_cycle_dfs,
    dijkstra_shortest_path,
    topological_sort_kahn,
)


class TestBinaryMinHeap(unittest.TestCase):
    def test_heap_ordering_and_empty(self):
        h = BinaryMinHeap()
        self.assertTrue(h.is_empty())
        h.push(5.0, "C")
        h.push(1.5, "A")
        h.push(3.0, "B")
        h.push(1.5, "A0")
        self.assertEqual(len(h), 4)
        self.assertEqual(h.pop(), (1.5, "A"))
        self.assertEqual(h.pop(), (1.5, "A0"))
        self.assertEqual(h.pop(), (3.0, "B"))
        self.assertEqual(h.pop(), (5.0, "C"))
        self.assertTrue(h.is_empty())
        with self.assertRaises(IndexError):
            h.pop()


class TestGraphRepresentations(unittest.TestCase):
    def test_empty_graph(self):
        rep = build_representations([], [], directed=True, weighted=True)
        self.assertEqual(rep["V"], 0)
        self.assertEqual(rep["E"], 0)
        self.assertEqual(rep["adj_matrix"], [])
        self.assertEqual(rep["adj_list"], {})

    def test_curriculum_memory_calculation(self):
        rep = build_representations(CURRICULUM_NODES, CURRICULUM_EDGES, directed=True, weighted=True)
        self.assertEqual(rep["V"], len(CURRICULUM_NODES))
        self.assertEqual(rep["E"], len(CURRICULUM_EDGES))
        expected_list = len(CURRICULUM_NODES) * 8 + len(CURRICULUM_EDGES) * 16
        expected_mat = len(CURRICULUM_NODES) ** 2 * 8
        self.assertEqual(rep["memory"]["adj_list_bytes"], expected_list)
        self.assertEqual(rep["memory"]["adj_matrix_bytes"], expected_mat)

    def test_undirected_dedup(self):
        rep = build_representations(["A", "B", "C"], [("A", "B", 1), ("B", "A", 1)], directed=False, weighted=False)
        self.assertEqual(rep["E"], 1)
        self.assertEqual(rep["adj_matrix"][0][1], 1)
        self.assertEqual(rep["adj_matrix"][1][0], 1)


class TestCycleDetectionAndTopoSort(unittest.TestCase):
    def test_empty_inputs(self):
        cyc = detect_cycle_dfs([], [])
        self.assertFalse(cyc["has_cycle"])
        self.assertEqual(cyc["cycle_path"], [])
        topo = topological_sort_kahn([], [])
        self.assertFalse(topo["has_cycle"])
        self.assertEqual(topo["order"], [])

    def test_real_curriculum_is_valid_dag(self):
        cyc = detect_cycle_dfs(CURRICULUM_NODES, CURRICULUM_EDGES)
        self.assertFalse(cyc["has_cycle"])
        topo = topological_sort_kahn(CURRICULUM_NODES, CURRICULUM_EDGES)
        self.assertFalse(topo["has_cycle"])
        self.assertEqual(len(topo["order"]), len(CURRICULUM_NODES))
        pos = {cid: idx for idx, cid in enumerate(topo["order"])}
        for u, v, _ in CURRICULUM_EDGES:
            self.assertLess(pos[u], pos[v])
        self.assertTrue(len(topo["trace"]) > 0)

    def test_cycle_detection_and_topo_cycle_rejection(self):
        nodes = ["A", "B", "C", "D"]
        edges = [("A", "B"), ("B", "C"), ("C", "A"), ("C", "D")]
        cyc = detect_cycle_dfs(nodes, edges)
        self.assertTrue(cyc["has_cycle"])
        self.assertEqual(cyc["cycle_path"][0], cyc["cycle_path"][-1])
        topo = topological_sort_kahn(nodes, edges)
        self.assertTrue(topo["has_cycle"])
        self.assertLess(len(topo["order"]), len(nodes))

    def test_disconnected_with_cycle_in_second_component(self):
        nodes = ["X", "Y", "P", "Q"]
        edges = [("X", "Y"), ("P", "Q"), ("Q", "P")]
        cyc = detect_cycle_dfs(nodes, edges)
        self.assertTrue(cyc["has_cycle"])


class TestCourseFailureImpact(unittest.TestCase):
    def test_empty_and_unknown_node(self):
        empty = course_failure_impact([], [], "DS")
        self.assertEqual(empty["downstream_blocked"], [])
        missing = course_failure_impact(CURRICULUM_NODES, CURRICULUM_EDGES, "NON_EXISTENT")
        self.assertEqual(missing["downstream_blocked"], [])

    def test_ds_failure_blocks_expected_courses_bfs_and_dfs(self):
        bfs = course_failure_impact(CURRICULUM_NODES, CURRICULUM_EDGES, "DS", mode="bfs")
        dfs = course_failure_impact(CURRICULUM_NODES, CURRICULUM_EDGES, "DS", mode="dfs")
        self.assertEqual(set(bfs["direct_blocked"]), {"DAA", "DBMS", "OS"})
        self.assertEqual(set(bfs["downstream_blocked"]), {"DAA", "DBMS", "OS", "SE", "CAPSTONE"})
        self.assertEqual(set(dfs["downstream_blocked"]), set(bfs["downstream_blocked"]))
        self.assertGreater(bfs["affected_credits"], 0)
        self.assertTrue(len(bfs["trace"]) >= 3)

    def test_capstone_leaf_has_zero_downstream(self):
        leaf = course_failure_impact(CURRICULUM_NODES, CURRICULUM_EDGES, "CAPSTONE", mode="bfs")
        self.assertEqual(leaf["downstream_blocked"], [])


class TestConnectedComponents(unittest.TestCase):
    def test_empty_and_isolated(self):
        empty = connected_components([], [])
        self.assertEqual(empty["component_count"], 0)

        iso = connected_components(["S1", "S2", "S3"], [])
        self.assertEqual(iso["component_count"], 3)
        self.assertEqual(iso["isolated_count"], 3)

    def test_disconnected_study_groups(self):
        nodes = ["S1", "S2", "S3", "S4", "S5"]
        edges = [("S1", "S2"), ("S2", "S3"), ("S4", "S5")]
        res = connected_components(nodes, edges)
        self.assertEqual(res["component_count"], 2)
        self.assertEqual(res["isolated_count"], 0)
        self.assertEqual(sorted(res["components"][0]), ["S1", "S2", "S3"])
        self.assertEqual(sorted(res["components"][1]), ["S4", "S5"])


class TestDijkstraTopicRevision(unittest.TestCase):
    def test_empty_and_unreachable(self):
        empty = dijkstra_shortest_path([], [], "A", "B")
        self.assertFalse(empty["reachable"])

        disconnected = dijkstra_shortest_path(["A", "B", "C"], [("A", "B", 2)], "A", "C")
        self.assertFalse(disconnected["reachable"])
        self.assertIsNone(disconnected["total_hours"])
        self.assertEqual(disconnected["path"], [])

    def test_real_revision_shortest_path(self):
        res = dijkstra_shortest_path(REVISION_TOPIC_NODES, REVISION_TOPIC_EDGES, "ARRAYS", "SHORTEST_PATHS")
        self.assertTrue(res["reachable"])
        self.assertEqual(res["path"][0], "ARRAYS")
        self.assertEqual(res["path"][-1], "SHORTEST_PATHS")
        self.assertEqual(res["total_hours"], 6.0)  # ARRAYS -> STACKS_QUEUES (2) -> GRAPHS_BFS_DFS (2) -> SHORTEST_PATHS (2)
        self.assertTrue(len(res["trace"]) > 0)


class TestBipartiteMatchingCap3(unittest.TestCase):
    def test_empty_input(self):
        res = bipartite_match_cap3([], [], [])
        self.assertEqual(res["total_matched"], 0)
        self.assertEqual(res["matched_pairs"], [])

    def test_capacity_3_enforced_with_overflow(self):
        students = [{"id": f"S{i}", "name": f"Student {i}"} for i in range(5)]
        mentors = [{"id": "M1", "name": "Mentor 1", "capacity": 3}]
        edges = [(f"S{i}", "M1") for i in range(5)]
        res = bipartite_match_cap3(students, mentors, edges, default_cap=3)
        self.assertEqual(res["total_matched"], 3)
        self.assertEqual(len(res["unmatched_students"]), 2)
        self.assertEqual(res["mentor_loads"][0]["assigned"], 3)

    def test_live_cohort_graph_payload(self):
        students = DataManager.get_all()
        payload = build_graphs_dashboard_payload(students)
        self.assertEqual(payload["status"], "success")
        self.assertFalse(payload["curriculum"]["cycle_check"]["has_cycle"])
        self.assertTrue(payload["revision_plan"]["result"]["reachable"])
        self.assertGreater(payload["mentor_matching"]["result"]["total_matched"], 0)


if __name__ == "__main__":
    unittest.main()
