# 🚇 MetroGo — Delhi Metro Route Planner

MetroGo is a Python and Flask web application that finds the minimum-cost route between supported Delhi Metro stations using an undirected weighted graph and Dijkstra's algorithm. It accounts for line changes as part of the routing decision and displays the station sequence and actual interchanges.

## Features

- Source and destination selection across the bundled Red, Yellow and Blue lines.
- Shortest-path routing with a configurable interchange penalty.
- Color-coded route segments and actual line-change indicators.
- Route cost, stop count and interchange count.
- Server-side station validation and handling of identical or unreachable destinations.
- Responsive, server-rendered interface with no external routing API.
- Automated routing and Flask endpoint tests, plus GitHub Actions CI.

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Backend | Python, Flask |
| Frontend | HTML5, CSS3, Jinja2 |
| Routing | Weighted adjacency list, Dijkstra's algorithm, min-heap |
| Testing | Python unittest, Flask test client |
| Automation | GitHub Actions |

## How Routing Works

Each consecutive pair of stations on a metro line is connected by an undirected edge labelled with its line. Each edge has a default cost of 2 units; changing from one line to another adds 5 units.

1. Validate the source and destination.
2. Start Dijkstra's search from the source with no previous line.
3. Track the minimum cost for each **(station, incoming line)** state.
4. Expand the lowest-cost state using Python's `heapq`; add a penalty only when the traversed edge changes lines.
5. Reconstruct the route from predecessor states and render it with the correct line colors.

Tracking the incoming line is necessary because the cheapest arrival at a station is not always the cheapest way to complete the trip.

**Complexity:** Let S be the number of reachable station-line states and T the number of directed transitions between those states. With a binary heap and lazy removal of outdated entries, the search takes O((S + T) log(S + T)) time and O(S + T) auxiliary space in the worst case. The bundled adjacency list also uses O(V + E) storage for stations and labelled edges.

The route cost is a synthetic score, not a travel duration, distance or fare.

## Getting Started

Requires Python 3.10 or newer and pip. Python 3.12 was used for local verification.

Download or clone your repository, then open the folder containing this README.

```bash
cd metroproject2
python -m venv .venv
```

Activate the virtual environment:

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install dependencies and start the development server:

```bash
python -m pip install -r requirements.txt
python app.py
```

Visit [http://127.0.0.1:5000](http://127.0.0.1:5000).

If PowerShell blocks activation, use `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe app.py` directly instead.

## Example Routes

| Source | Destination | Expected route | Cost |
| --- | --- | --- | --- |
| Rithala | Rohini East | Rithala → Rohini West → Rohini East | 4 units |
| Tis Hazari | Civil Lines | Tis Hazari → Kashmere Gate → Civil Lines | 9 units (1 interchange) |
| Rithala | Rithala | Rithala | 0 units |

## Supported Network

| Line | Endpoints in the bundled dataset |
| --- | --- |
| Red | Rithala — Shaheed Sthal |
| Yellow | Samaypur Badli — Huda City Centre |
| Blue | Dwarka Sector 21 — Noida City Centre |

## Project Structure

```text
.
├── .github/workflows/tests.yml
├── .gitignore
├── README.md
└── metroproject2/
    ├── app.py
    ├── metro_data.py
    ├── requirements.txt
    ├── static/
    │   ├── css/style.css
    │   └── images/logo.png
    ├── templates/
    │   ├── index.html
    │   └── result.html
    └── tests/test_metro.py
```

## Running Tests

From the `metroproject2` directory, after installing dependencies:

```bash
python -m unittest discover -s tests -v
```

The suite covers same-line routes, real transfers, transfer-cost optimization, invalid stations, disconnected graphs, same-station queries and Flask form handling. GitHub Actions runs the suite on pushes and pull requests.

## Limitations and Future Scope

- The bundled dataset is a partial, static network, not a complete or current Delhi Metro map.
- Some station names reflect the original dataset; line branches and additional stations are not included.
- Equal inter-station edge weights and a fixed interchange cost do not model actual journey time, fare or service disruptions.
- Future work could add updated line data, real travel-time weights, fare information, an interactive map and deployment through a production WSGI server.

## Attribution

Original project and supplied author credit: **Suyash Vishnoi**.

- [Original repository](https://github.com/suyashvishnoi13/metro-go-project)
- [GitHub profile](https://github.com/suyashvishnoi13)
- [LinkedIn](https://www.linkedin.com/in/suyash-vishnoi-a98179343/)
- [Portfolio](https://suyashvishnoi.netlify.app/)

This revision improves dependency management, routing correctness, validation, documentation and testing while retaining the original dataset and UI design. No new license has been assigned; obtain permission from the rights holder before republishing if needed.
