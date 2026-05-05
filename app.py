from flask import Flask, request, jsonify
from flask_cors import CORS
from triage_engine import calculate_triage

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Teletriage backend is running"
    })


@app.route("/triage", methods=["POST"])
def triage():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Brak danych JSON"
        }), 400

    if "age" not in data:
        return jsonify({
            "error": "Brak wymaganego pola: age"
        }), 400

    result = calculate_triage(data)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)