import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)

# Build the path from this file's location, so it works from any folder
# (and when deployed), not just when run from the project root.
JOBS = load(os.path.join(os.path.dirname(__file__), "data", "jobs.json"))

@app.get("/jobs")
def jobs():
    """GET /jobs?city=Pune&q=analyst  ->  fresher jobs as JSON, newest first."""
    city = request.args.get("city")
    q = request.args.get("q")
    return jsonify(search(JOBS, city=city, role_contains=q))

@app.get("/")
def home():
    return jsonify({"message": "Job feed API. Try /jobs?city=Pune&q=analyst"})

if __name__ == "__main__":
    app.run(debug=True)