FROM dart:stable
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv
WORKDIR /app
COPY requirements.txt .
RUN python3 -m venv /venv && /venv/bin/pip install -r requirements.txt
COPY . .
EXPOSE 5003
CMD ["/venv/bin/python", "dart-executor.py"]