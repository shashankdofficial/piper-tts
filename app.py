from fastapi import FastAPI
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
import subprocess
import uuid
import os

app = FastAPI()

PIPER_PATH = "./piper/piper.exe"
MODEL_PATH = "./models/en_US-lessac-high.onnx"
# MODEL_PATH = "./models/hi_IN-priyamvada-medium.onnx"

def delete_file(path: str):
    if os.path.exists(path):
        os.remove(path)

@app.get("/speak")
def speak(text: str):
    filename = f"output_{uuid.uuid4()}.wav"

    command = [
        PIPER_PATH,
        "--model", MODEL_PATH,
        "--output_file", filename
    ]

    process = subprocess.Popen(command, stdin=subprocess.PIPE)
    process.communicate(input=text.encode())

    return FileResponse(
        filename,
        media_type="audio/wav",
        filename=filename,
        background=BackgroundTask(delete_file, filename)  # 🔥 auto delete
    )