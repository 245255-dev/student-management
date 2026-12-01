from config import VALID_MODES
from processing import process
"""Flask routes: thin handlers that delegate to the services layer."""
from flask import Flask, jsonify, render_template, request

from services import StudentStore, validate_student

app = Flask(__name__)
store = StudentStore()


def error(message: str, status: int):
    """Return a JSON error response."""
    return jsonify({"error": message}), status


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/students", methods=["GET"])
def list_students():
    return jsonify(store.list()), 200


@app.route("/students", methods=["POST"])
def create_student():
    data = request.get_json(silent=True)
    problem = validate_student(data)
    if problem:
        return error(problem, 400)
    return jsonify(store.create(data["name"], data["mark"])), 201


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id: int):
    data = request.get_json(silent=True)
    problem = validate_student(data)
    if problem:
        return error(problem, 400)
    record = store.update(student_id, data["name"], data["mark"])
    if record is None:
        return error("student not found", 404)
    return jsonify(record), 200


@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id: int):
    if not store.delete(student_id):
        return error("student not found", 404)
    return jsonify({"message": "deleted"}), 200

@app.route("/process", methods=["GET"])
def run_process():
    mode = request.args.get("mode", "")
    if mode not in VALID_MODES:
        return error(f"mode must be one of: {', '.join(VALID_MODES)}", 400)
    return jsonify(process(mode)), 200
if __name__ == "__main__":
    app.run(debug=True)