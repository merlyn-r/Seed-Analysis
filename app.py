import base64
import io
import os
import time
from dataclasses import asdict
from typing import Any, Dict

import cv2
import numpy as np
from flask import Flask, jsonify, request
try:
    from flask_cors import CORS
except ModuleNotFoundError:
    CORS = None

from werkzeug.exceptions import HTTPException


from seed_analyzer.analyzer import analyze_image
from reporting.pdf_report import build_pdf_report


def create_app() -> Flask:
    app = Flask(__name__)
    if CORS is not None:
        CORS(app)


    # Ensure models directory exists
    os.makedirs(os.path.join(os.path.dirname(__file__), "models"), exist_ok=True)
    return app


app = create_app()


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "time": time.time()})


def _decode_image(file_storage):
    data = file_storage.read()
    arr = np.frombuffer(data, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Could not decode image")
    return img


@app.errorhandler(Exception)
def handle_unexpected_error(e):
    # Ensure JSON always returned (prevents frontend "Unexpected end of JSON input")
    if isinstance(e, HTTPException):
        return jsonify({"error": e.description, "code": e.code}), e.code
    return jsonify({"error": str(e)}), 500


@app.post("/api/analyze")
def api_analyze():

    """Upload an image and return analysis JSON."""
    if "image" not in request.files:
        return jsonify({"error": "image file is required (multipart/form-data key: image)"}), 400

    try:
        img = _decode_image(request.files["image"])
    except Exception as e:
        return jsonify({"error": f"Image decode failed: {e}"}), 400

    sample_weight_g = request.form.get("sample_weight_g", type=float, default=10.0)
    fpo_name = request.form.get("fpo_name", default="")

    try:
        result = analyze_image(img, sample_weight_g=sample_weight_g, fpo_name=fpo_name)
        return jsonify(result)
    except Exception as e:
        import traceback

        return jsonify(
            {
                "error": f"Analyze failed: {e}",
                "trace": traceback.format_exc(),
            }
        ), 500






@app.post("/api/report")
def api_report():
    """Generate a PDF report.

    Expected JSON body:
    {
      "analysis": { ... returned by /api/analyze ... }
      "meta": { "farmer_name": "", "batch_id": "" }
    }
    """
    payload: Dict[str, Any] = request.get_json(silent=True) or {}
    analysis = payload.get("analysis")
    meta = payload.get("meta") or {}

    if not analysis:
        return jsonify({"error": "analysis is required"}), 400

    try:
        pdf_bytes = build_pdf_report(analysis=analysis, meta=meta)
        b64 = base64.b64encode(pdf_bytes).decode("utf-8")
        return jsonify({"pdf_base64": b64, "mime": "application/pdf"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)

