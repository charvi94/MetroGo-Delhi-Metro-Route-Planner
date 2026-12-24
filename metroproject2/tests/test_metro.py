import unittest

from app import app
from metro_data import GRAPH, build_graph_from_lines, dijkstra, find_route


class RoutingTests(unittest.TestCase):
    def test_same_line(self):
        self.assertEqual(
            find_route(GRAPH, "Rithala", "Rohini East"),
            (["Rithala", "Rohini West", "Rohini East"], ["Red", "Red"], 4),
        )

    def test_real_interchange_and_edge_colors(self):
        path, lines, cost = find_route(GRAPH, "Tis Hazari", "Civil Lines")
        self.assertEqual(path, ["Tis Hazari", "Kashmere Gate", "Civil Lines"])
        self.assertEqual(lines, ["Red", "Yellow"])
        self.assertEqual(cost, 9)

    def test_remaining_on_same_line_at_interchange(self):
        path, lines, cost = find_route(GRAPH, "Tis Hazari", "Shastri Park")
        self.assertEqual(lines, ["Red", "Red"])
        self.assertEqual(cost, 4)

    def test_state_based_search_avoids_unnecessary_transfer(self):
        graph = build_graph_from_lines({
            "Red": ["S", "X"],
            "Blue": ["S", "A", "X", "T"],
        })
        self.assertEqual(find_route(graph, "S", "T"),
                         (["S", "A", "X", "T"], ["Blue"] * 3, 6))

    def test_same_station(self):
        self.assertEqual(dijkstra(GRAPH, "Rithala", "Rithala"), (["Rithala"], 0))

    def test_invalid_station(self):
        self.assertEqual(find_route(GRAPH, "Unknown", "Rithala"),
                         ([], [], float("inf")))

    def test_disconnected_graph(self):
        graph = build_graph_from_lines({"Red": ["A", "B"], "Blue": ["C", "D"]})
        self.assertEqual(find_route(graph, "A", "D"), ([], [], float("inf")))


class WebTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Rithala", response.data)

    def test_route(self):
        response = self.client.post("/", data={"source": "Tis Hazari", "destination": "Civil Lines"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Kashmere Gate", response.data)
        self.assertIn(b"9 units", response.data)
        self.assertIn(b"1 interchange(s)", response.data)

    def test_invalid_form(self):
        for data in ({}, {"source": "Unknown", "destination": "Rithala"}):
            response = self.client.post("/", data=data)
            self.assertEqual(response.status_code, 400)
            self.assertIn(b"Please select valid", response.data)

    def test_same_station(self):
        response = self.client.post("/", data={"source": "Rithala", "destination": "Rithala"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"0 units", response.data)
