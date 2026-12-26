import json
import os
from flask import Flask, jsonify

app = Flask(__name__)

# Build an absolute path to data.json so it works regardless of where you run the script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

@app.route("/api", methods=["GET"])
def get_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        return jsonify(data), 200
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 404
    except json.JSONDecodeError:
        return jsonify({"error": "Invalid JSON format in data file"}), 500

if __name__ == "__main__":
    app.run(debug=True)
