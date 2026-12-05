import requests
import os

URL = 'http://127.0.0.1:5000/upload'
path = 'D:/Docker-and-Flask_excrsise/code_files'

for filename in os.listdir(path):
    full_path = os.path.join(path, filename)

    with open(full_path,"rb") as file:
        if filename.endswith(".java"):
            response = requests.post(URL, files={'java_file': file})
        elif filename.endswith(".py"):
            response = requests.post(URL, files={'python_file': file})
        elif filename.endswith(".dart"):
            response = requests.post(URL, files={'dart_file': file})

        print('Status Code:', response.status_code)
        print(response.text)

