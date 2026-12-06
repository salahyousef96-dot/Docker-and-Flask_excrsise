import os
import subprocess
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename

app = Flask(__name__)

FOLDER = "D:/Docker-and-Flask_excrsise/dart-executor/run_dir"
os.makedirs(FOLDER, exist_ok=True)


@app.route('/execute', methods=['POST'])
def execute():
    file = request.files.get("file")
    if file is None or not file.filename:
        return jsonify(error="no file"), 400

    name = secure_filename(file.filename)
    if not name.endswith(".dart"):
        return jsonify(error="file must be .dart"), 400

    path = os.path.join(FOLDER, name)
    file.save(path)

    try:
        result = subprocess.run(
            ["dart", "run", path],
            capture_output=True,
            text=True,
            timeout=30,
            cwd=FOLDER,
        )
    except subprocess.TimeoutExpired:
        return jsonify(error="timeout (30s)"), 408

    return jsonify(
        stdout=result.stdout,
        stderr=result.stderr,
    )


if __name__ == '__main__':
    app.run(port=5003, debug=True, use_reloader=False)