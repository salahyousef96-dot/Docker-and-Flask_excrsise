FROM alpine:3.20
RUN apk add --no-cache python3 py3-pip openjdk17-jdk
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --break-system-packages -r requirements.txt
COPY . .
EXPOSE 5002
CMD ["python3", "java-executor.py"]