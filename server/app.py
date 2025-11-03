import os
from flask import Flask, request, jsonify
from flask_cors import CORS

BUILD_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "hw4-react", "build"))

app = Flask(__name__, static_folder=BUILD_DIR, static_url_path="/")
# Allow React dev server to call API
CORS(app, origins=["http://localhost:3000"])


def ok(payload):
    return jsonify(payload), 200


@app.get("/api/checkin")
def checkIn_hardware():
    """Parse projectId and qty from query params and echo back.

    Example: /api/checkin?projectId=P1&qty=5
    """
    project_id = request.args.get("projectId")
    qty = request.args.get("qty", type=int)
    return ok({
        "projectId": project_id,
        "qty": qty,
        "message": f"{qty} hardware checked in" if qty is not None else None,
    })


@app.get("/api/checkout")
def checkOut_hardware():
    """Parse projectId and qty from query params and echo back.

    Example: /api/checkout?projectId=P1&qty=2
    """
    project_id = request.args.get("projectId")
    qty = request.args.get("qty", type=int)
    return ok({
        "projectId": project_id,
        "qty": qty,
        "message": f"{qty} hardware checked out" if qty is not None else None,
    })


@app.get("/api/join")
def joinProject():
    """Parse projectId from query params and echo back.

    Example: /api/join?projectId=P1
    """
    project_id = request.args.get("projectId")
    return ok({
        "projectId": project_id,
        "message": f"Joined {project_id}" if project_id else None,
    })


@app.get("/api/leave")
def leaveProject():
    """Parse projectId from query params and echo back.

    Example: /api/leave?projectId=P1
    """
    project_id = request.args.get("projectId")
    return ok({
        "projectId": project_id,
        "message": f"Left {project_id}" if project_id else None,
    })


if __name__ == "__main__":
    # Default local dev server
    app.run(host="0.0.0.0", port=5000)

@app.route("/")
def index():
    return app.send_static_file("index.html")

@app.errorhandler(404)
def not_found(e):
    # For API routes, keep a JSON 404. For client routes, return SPA index.
    if request.path.startswith("/api/"):
        return jsonify({"error": "Not found"}), 404
    return app.send_static_file("index.html")
