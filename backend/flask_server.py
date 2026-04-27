"""
flask_server.py

This Flask server runs app.py and returns the output as JSON.
"""

from flask import Flask, jsonify
from flask_cors import CORS
import subprocess
import sys
import os

app = Flask(__name__)
CORS(app)  # allow frontend calls


@app.route("/")
def run_jobs():
    try:
        # Get the folder where this flask_server.py file is located
        backend_dir = os.path.dirname(os.path.abspath(__file__))

        # Run app.py using the current Python interpreter
        result = subprocess.run(
            [sys.executable, "app.py"],
            cwd=backend_dir,
            capture_output=True,
            text=True
        )

        # Return error if app.py fails
        if result.returncode != 0:
            return jsonify({"error": result.stderr.strip()}), 500

        # Return app.py output as JSON
        return jsonify({
            "output": result.stdout.strip().split("\n")
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)