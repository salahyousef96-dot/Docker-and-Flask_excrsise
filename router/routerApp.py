from flask import Flask, request, jsonify
from pathlib import Path
import os
from werkzeug.utils import secure_filename

BASE_DIR = Path(r"D:\Docker-and-Flask_excrsise\router\temp_dir")
UPLOAD_PYTHON_DIR = BASE_DIR / "python_files"
UPLOAD_PYTHON_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_JAVA_DIR = BASE_DIR / "java_files"
UPLOAD_JAVA_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_DART_DIR = BASE_DIR / "dart_files"
UPLOAD_DART_DIR.mkdir(parents=True, exist_ok=True)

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

'''@app.route("/execute", methods=["GET"])
def execute():'''


if __name__ == '__main__':
    app.run(debug=True)










