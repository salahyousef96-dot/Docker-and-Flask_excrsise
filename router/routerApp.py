import requests
from flask import Flask, request, jsonify
from pathlib import Path
from werkzeug.utils import secure_filename

DIR = Path(__file__).resolve().parent

BASE_DIR = DIR / "temp_dir"
BASE_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_PYTHON_DIR = BASE_DIR / "python_files"
UPLOAD_PYTHON_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_JAVA_DIR = BASE_DIR / "java_files"
UPLOAD_JAVA_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_DART_DIR = BASE_DIR / "dart_files"
UPLOAD_DART_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_DIRS = {
    "python": UPLOAD_PYTHON_DIR,
    "java":   UPLOAD_JAVA_DIR,
    "dart":   UPLOAD_DART_DIR,
}

ALLOWED = {"python", "java", "dart"}

EXECUTORS = {
    "python": "http://python-executor:5001/execute",
    "java":   "http://java-executor:5002/execute",
    "dart":   "http://dart-executor:5003/execute",
}

app = Flask(__name__)

@app.route("/upload", methods=["POST"])
def upload_files():

    for field_name, file in request.files.items():
        if field_name == "python_file":
            file.save(UPLOAD_PYTHON_DIR / secure_filename(f"{file.filename}"))
        elif field_name == "java_file":
            file.save(UPLOAD_JAVA_DIR / secure_filename(f"{file.filename}"))
        elif field_name == "dart_file":
            file.save(UPLOAD_DART_DIR / secure_filename(f"{file.filename}"))

        return jsonify({
            'filename': file.filename,
        })
    return jsonify({})

@app.route("/execute", methods=["GET"])
def execute():
    lang = request.args.get("type", "").strip().lower()
    filename = secure_filename(request.args.get("filename", ""))

    if lang not in EXECUTORS:
        return jsonify(error=f"type must be one of {sorted(EXECUTORS)}"), 400
    if not filename:
        return jsonify(error="filename is required"), 400

    path = UPLOAD_DIRS[lang] / filename
    if not path.is_file():
        return {"error": "file not found"}, 404

    with open(path, "rb") as f:
        exec_response = requests.post(EXECUTORS[lang], files={"file": (path.name, f)},timeout=30)

    print(exec_response.text)
    return jsonify(exec_response.json()), exec_response.status_code



if __name__ == '__main__':
    app.run(host="0.0.0.0",port=5000 ,debug=True)










