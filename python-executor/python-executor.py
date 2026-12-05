import requests
import os

URL = 'http://127.0.0.1:5000/'
FOLDER = "D:/Docker-and-Flask_excrsise/router/temp_dir/python_files"

for file in os.listdir(FOLDER):
    path = os.path.join(FOLDER, file)

    with open(path, "rb") as f:
        response = requests.post(URL, files={"file": f})
        print(file, '->', response.status_code)
