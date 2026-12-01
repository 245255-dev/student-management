from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

students = {}
next_id = 1


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def students_route():
    global next_id
    if request.method == "POST":
        data = request.get_json(silent=True)
        if not data:
            return jsonify({"error": "JSON body required"}), 400
        name = data.get("name")
        mark = data.get("mark")
        if not isinstance(name, str) or name.strip() == "":
            return jsonify({"error": "name must be a non-empty string"}), 400
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            return jsonify({"error": "mark must be a number"}), 400
        if mark < 0 or mark > 100:
            return jsonify({"error": "mark must be between 0 and 100"}), 400
        student = {"id": next_id, "name": name.strip(), "mark": mark}
        students[next_id] = student
        next_id += 1
        return jsonify(student), 201
    return jsonify(list(students.values())), 200


@app.route("/students/<int:sid>", methods=["PUT", "DELETE"])
def student_route(sid):
    if sid not in students:
        return jsonify({"error": "student not found"}), 404

    if request.method == "DELETE":
        del students[sid]
        return jsonify({"message": "deleted"}), 200

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    name = data.get("name")
    mark = data.get("mark")
    if not isinstance(name, str) or name.strip() == "":
        return jsonify({"error": "name must be a non-empty string"}), 400
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        return jsonify({"error": "mark must be a number"}), 400
    if mark < 0 or mark > 100:
        return jsonify({"error": "mark must be between 0 and 100"}), 400
    students[sid]["name"] = name.strip()
    students[sid]["mark"] = mark
    return jsonify(students[sid]), 200


if __name__ == "__main__":
    app.run(debug=True)