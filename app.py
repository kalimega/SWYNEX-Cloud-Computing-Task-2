
from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

INPUT_FILE = "input/mock-input.json"
OUTPUT_FILE = "output/demo-output.json"


@app.route("/")
def home():
    return jsonify({
        "project": "SWYNEX Demo",
        "message": "Demo application is running",
        "status": "success"
    })


@app.route("/deploy", methods=["POST"])
def deploy():

    try:
        with open(INPUT_FILE, "r") as file:
            data = json.load(file)

        required_fields = [
            "project_name",
            "environment",
            "status",
            "storage_gb",
            "requests"
        ]

        for field in required_fields:
            if field not in data or data[field] in ("", None):
                return jsonify({
                    "status": "failed",
                    "message": f"Missing field: {field}"
                }), 400

        if data["storage_gb"] <= 0 or data["requests"] < 0:
            return jsonify({
                "status": "failed",
                "message": "Invalid storage or requests value"
            }), 400

        result = {
            "project_name": data["project_name"],
            "environment": data["environment"],
            "deployment_status": "successful",
            "storage_gb": data["storage_gb"],
            "requests": data["requests"]
        }

        os.makedirs("output", exist_ok=True)

        with open(OUTPUT_FILE, "w") as file:
            json.dump(result, file, indent=4)

        return jsonify(result), 200

    except Exception as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
