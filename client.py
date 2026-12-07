import requests
import os

UPLOAD_URL = 'http://127.0.0.1:5000/upload'
EXEC_URL = 'http://127.0.0.1:5000/execute'
path = os.path.join(os.path.dirname(__file__), 'code_files')

EXT_TO_LANG = {".py": "python", ".java": "java", ".dart": "dart"}

for filename in os.listdir(path):
    full_path = os.path.join(path, filename)

    with open(full_path,"rb") as file:
        if filename.endswith(".java"):
            response = requests.post(UPLOAD_URL, files={'java_file': file})
        elif filename.endswith(".py"):
            response = requests.post(UPLOAD_URL, files={'python_file': file})
        elif filename.endswith(".dart"):
            response = requests.post(UPLOAD_URL, files={'dart_file': file})

        print('Status Code:', response.status_code)
        print(response.text)

        lang = EXT_TO_LANG[os.path.splitext(filename)[1]]
        r = requests.get(EXEC_URL, params={"type": lang, "filename": filename})
        print(r.text)


