"""Flask web interface for MetroGo."""

from flask import Flask, render_template, request

from metro_data import GRAPH, LINE_COLORS, find_route

app = Flask(__name__)
stations = sorted(GRAPH)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html", stations=stations)

    src = request.form.get("source")
    dest = request.form.get("destination")
    if src not in GRAPH or dest not in GRAPH:
        return render_template(
            "index.html", stations=stations,
            error="Please select valid source and destination stations.",
        ), 400

    path, route_lines, cost = find_route(GRAPH, src, dest)
    if not path:
        return render_template(
            "result.html", path=[], route_lines=[], line_colors=LINE_COLORS,
            error="No route is available between these stations.",
        )

    return render_template(
        "result.html",
        path=path,
        route_lines=route_lines,
        distance=cost,
        line_colors=LINE_COLORS,
        error="Source and destination are the same." if src == dest else None,
        interchanges=sum(a != b for a, b in zip(route_lines, route_lines[1:])),
    )


if __name__ == "__main__":
    app.run()
