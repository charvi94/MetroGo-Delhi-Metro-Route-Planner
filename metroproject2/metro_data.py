"""Metro station data, line-labelled graph and shortest-path routing."""

import heapq
from itertools import count

# ================== METRO DATA ==================

LINES = {
    "Red": [
        "Rithala", "Rohini West", "Rohini East", "Pitampura", "Kohat Enclave",
        "Netaji Subhash Place", "Keshav Puram", "Kanhaiya Nagar", "Inderlok",
        "Shastri Nagar", "Pratap Nagar", "Pul Bangash", "Tis Hazari",
        "Kashmere Gate", "Shastri Park", "Seelampur", "Welcome", "Shahdara",
        "Mansarovar Park", "Jhilmil", "Dilshad Garden", "Shaheed Nagar",
        "Raj Bagh", "Major Mohit Sharma", "Shyam Park", "Mohan Nagar",
        "Arthala", "Hindon River", "Shaheed Sthal"
    ],

    "Yellow": [
        "Samaypur Badli", "Rohini Sector 18", "Haiderpur Badli Mor",
        "Jahangirpuri", "Adarsh Nagar", "Azadpur", "Model Town", "GTB Nagar",
        "Vishwavidyalaya", "Vidhan Sabha", "Civil Lines", "Kashmere Gate",
        "Chandni Chowk", "Chawri Bazar", "New Delhi", "Rajiv Chowk",
        "Patel Chowk", "Central Secretariat", "Udyog Bhawan",
        "Lok Kalyan Marg", "Jor Bagh", "INA", "AIIMS", "Green Park",
        "Hauz Khas", "Malviya Nagar", "Saket", "Qutub Minar", "Chhatarpur",
        "Sultanpur", "Ghitorni", "Arjan Garh", "Guru Dronacharya",
        "Sikandarpur", "MG Road", "IFFCO Chowk", "Huda City Centre"
    ],

    "Blue": [
        "Dwarka Sector 21", "Dwarka Sector 8", "Dwarka Sector 9",
        "Dwarka Sector 10", "Dwarka Sector 11", "Dwarka Sector 12",
        "Dwarka Sector 13", "Dwarka Sector 14", "Dwarka", "Dwarka Mor",
        "Nawada", "Uttam Nagar West", "Uttam Nagar East", "Janakpuri West",
        "Janakpuri East", "Tilak Nagar", "Subhash Nagar", "Tagore Garden",
        "Rajouri Garden", "Ramesh Nagar", "Moti Nagar", "Kirti Nagar",
        "Shadipur", "Patel Nagar", "Rajendra Place", "Karol Bagh",
        "Jhandewalan", "RK Ashram Marg", "Rajiv Chowk",
        "Barakhamba Road", "Mandi House", "Pragati Maidan",
        "Indraprastha", "Yamuna Bank", "Akshardham",
        "Mayur Vihar Phase 1", "Mayur Vihar Extension", "New Ashok Nagar",
        "Noida Sector 15", "Noida Sector 16", "Noida Sector 18",
        "Botanical Garden", "Golf Course", "Noida City Centre"
    ]
}

# ================== STATION → LINES ==================

def build_station_lines(lines):
    station_lines = {}
    for line, stations in lines.items():
        for station in stations:
            station_lines.setdefault(station, []).append(line)
    return station_lines


STATION_LINES = build_station_lines(LINES)

# ================== GRAPH BUILD ==================

def build_graph_from_lines(lines, default_weight=2):
    graph = {}
    for line, stations in lines.items():
        for station in stations:
            graph.setdefault(station, {})
        for u, v in zip(stations, stations[1:]):
            graph[u].setdefault(v, {})[line] = default_weight
            graph[v].setdefault(u, {})[line] = default_weight
    return graph


GRAPH = build_graph_from_lines(LINES)

# ================== LINE COLORS ==================

LINE_COLORS = {
    "Red": "#d32f2f",
    "Yellow": "#ffd400",
    "Blue": "#0052cc",
    "Green": "#2e7d32",
    "Violet": "#7b1fa2",
    "Pink": "#ec407a",
    "Magenta": "#c2185b",
    "Orange": "#ef6c00",
    "Grey": "#616161"
}

# ================== DIJKSTRA ==================

INTERCHANGE_PENALTY = 5


def find_route(graph, start, end):
    """Return (station path, edge lines, cost) for the lowest-cost route."""
    if start not in graph or end not in graph:
        return [], [], float("inf")

    initial = (start, None)
    distances = {initial: 0}
    parents = {}
    sequence = count()
    queue = [(0, next(sequence), initial)]

    while queue:
        cost, _, state = heapq.heappop(queue)
        if cost != distances[state]:
            continue

        station, previous_line = state
        if station == end:
            path = [station]
            route_lines = []
            while state != initial:
                route_lines.append(state[1])
                state = parents[state]
                path.append(state[0])
            return path[::-1], route_lines[::-1], cost

        for neighbor, edges in graph[station].items():
            for line, weight in edges.items():
                penalty = INTERCHANGE_PENALTY if previous_line and previous_line != line else 0
                new_cost = cost + weight + penalty
                next_state = (neighbor, line)
                if new_cost < distances.get(next_state, float("inf")):
                    distances[next_state] = new_cost
                    parents[next_state] = state
                    heapq.heappush(queue, (new_cost, next(sequence), next_state))

    return [], [], float("inf")


def dijkstra(graph, start, end):
    """Return (path, cost), preserving the original routing function's API."""
    path, _, cost = find_route(graph, start, end)
    return path, cost
