FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    git libsndfile1 ffmpeg && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir torch torchaudio --index-url https://download.pytorch.org/whl/cpu

RUN git clone https://github.com/SparkAudio/Spark-TTS /app/Spark-TTS && \
    git -C /app/Spark-TTS checkout --quiet 2f1ea9082400547242641f5271b6f941c9f439d1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY Spark-TTS-0.5B /app/Spark-TTS-0.5B
COPY app.py .

EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]