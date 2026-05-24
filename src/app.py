"""
MIMO Resume Builder — Flask Web Application
"""

import os
import asyncio
import logging
from flask import Flask, request, jsonify, render_template
from src.core.engine import ResumeBuilderEngine

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
engine = ResumeBuilderEngine()


@app.route("/")
def index():
    return render_template("index.html", title="MIMO Resume Builder", tagline="AI Resume & Cover Letter Generator")


@app.route("/api/process", methods=["POST"])
def api_process():
    data = request.get_json()
    if not data or "input" not in data:
        return jsonify({"error": "Missing 'input' field"}), 400
    result = asyncio.run(engine.process(data))
    return jsonify(result)

    @app.route("/api/resume", methods=["POST"])
    def api_resume():
        """Generate resume"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/cover-letter", methods=["POST"])
    def api_cover-letter():
        """Generate cover letter"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)

    @app.route("/api/match", methods=["POST"])
    def api_match():
        """Analyze skills match"""
        data = request.get_json() or {}
        result = asyncio.run(engine.process(data))
        return jsonify(result)


@app.route("/api/health")
def api_health():
    return jsonify({"status": "healthy", "model": "MiMo-V2.5", "name": "MIMO Resume Builder"})


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("DEBUG", "false").lower() == "true"
    logger.info(f"Starting MIMO Resume Builder on port {port}")
    app.run(host="0.0.0.0", port=port, debug=debug)
