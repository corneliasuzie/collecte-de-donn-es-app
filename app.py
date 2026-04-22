from flask import Flask, render_template, request, jsonify
import json
import os
import statistics
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/patients", methods=["GET"])
def get_patients():
    return jsonify(load_data())

@app.route("/api/patients", methods=["POST"])
def add_patient():
    data = load_data()
    patient = request.json
    patient["id"] = len(data) + 1
    patient["date"] = datetime.now().strftime("%d/%m/%Y %H:%M")
    data.append(patient)
    save_data(data)
    return jsonify({"success": True, "patient": patient})

@app.route("/api/stats", methods=["GET"])
def get_stats():
    data = load_data()
    if not data:
        return jsonify({})

    ages = [p["age"] for p in data if p.get("age")]
    poids = [p["poids"] for p in data if p.get("poids")]
    tension_sys = [p["tension_sys"] for p in data if p.get("tension_sys")]

    diagnostics = {}
    for p in data:
        d = p.get("diagnostic", "Autre")
        diagnostics[d] = diagnostics.get(d, 0) + 1

    sexe_counts = {}
    for p in data:
        s = p.get("sexe", "Non précisé")
        sexe_counts[s] = sexe_counts.get(s, 0) + 1

    stats = {
        "total": len(data),
        "age": {
            "moyenne": round(statistics.mean(ages), 1) if ages else 0,
            "min": min(ages) if ages else 0,
            "max": max(ages) if ages else 0,
            "ecart_type": round(statistics.stdev(ages), 1) if len(ages) > 1 else 0
        },
        "poids": {
            "moyenne": round(statistics.mean(poids), 1) if poids else 0,
            "min": min(poids) if poids else 0,
            "max": max(poids) if poids else 0
        },
        "tension": {
            "moyenne": round(statistics.mean(tension_sys), 1) if tension_sys else 0,
            "min": min(tension_sys) if tension_sys else 0,
            "max": max(tension_sys) if tension_sys else 0
        },
        "diagnostics": diagnostics,
        "sexe": sexe_counts
    }
    return jsonify(stats)

@app.route("/api/patients/<int:pid>", methods=["DELETE"])
def delete_patient(pid):
    data = load_data()
    data = [p for p in data if p.get("id") != pid]
    save_data(data)
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)
