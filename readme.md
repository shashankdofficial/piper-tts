# 🎤 Piper TTS Local API Setup (Windows + Java Integration)

This guide explains how to set up a **local Text-to-Speech API server using Piper**, and connect it with a **Java application**.

---

# 📌 Prerequisites

* Windows (64-bit)
* Python (3.8+)
* Java (for client usage)

---

# 🪜 Step 1: Install Python

Check if Python is installed:

```bash
python --version
```

If not:

* Download from: https://www.python.org/downloads/
* أثناء installation:

  * ✅ Check **"Add Python to PATH"**

---

# 🪜 Step 2: Create Project Folder

```bash
mkdir piper-tts-server
cd piper-tts-server
```

---

# 🪜 Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

---

# 🪜 Step 4: Install Dependencies

```bash
pip install fastapi uvicorn soundfile numpy
```

---

# 🪜 Step 5: Download Piper

1. Go to:
   https://github.com/rhasspy/piper/releases

2. Download:

   ```
   piper_windows_amd64.zip
   ```

3. Extract inside project:

```
piper-tts-server/
 ├── piper/
 │    ├── piper.exe
 │    ├── *.dll
```

---

# 🪜 Step 6: Download Voice Model

1. Go to:
   https://huggingface.co/rhasspy/piper-voices

2. Navigate:

   ```
   en → en_US → lessac → high
   ```

3. Download BOTH files:

   * `en_US-lessac-high.onnx`
   * `en_US-lessac-high.onnx.json`

4. Place in:

```
piper-tts-server/
 ├── models/
 │    ├── en_US-lessac-high.onnx
 │    ├── en_US-lessac-high.onnx.json
```

---

# 🪜 Step 7: Test Piper (IMPORTANT)

Run:

```bash
echo "Hello world" | piper/piper.exe --model models/en_US-lessac-high.onnx --output_file test.wav
```

If `test.wav` is created → ✅ setup correct

---

# 🪜 Step 8: Create API Server

Create file:

```
app.py
```

Paste:

```python
from fastapi import FastAPI
from fastapi.responses import FileResponse
from starlette.background import BackgroundTask
import subprocess
import uuid
import os

app = FastAPI()

PIPER_PATH = "./piper/piper.exe"
MODEL_PATH = "./models/en_US-lessac-high.onnx"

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
        background=BackgroundTask(delete_file, filename)
    )
```

---

# 🪜 Step 9: Run Server

```bash
uvicorn app:app --host 0.0.0.0 --port 8000 --reload
```

---

# 🧪 Step 10: Test API

Open in browser:

```
http://localhost:8000/speak?text=Hello%20Shashank
```

Expected:

* Audio file downloads / plays

---

# 📘 API Docs (Auto Generated)

```
http://localhost:8000/docs
```

---

# 🪜 Step 11: Java Integration

```java
import java.io.*;
import java.net.URL;

public class PiperClient {
    public static void main(String[] args) throws Exception {

        String text = "Hello from Java!";
        String urlStr = "http://localhost:8000/speak?text=" + text.replace(" ", "%20");

        URL url = new URL(urlStr);
        InputStream in = url.openStream();

        FileOutputStream fos = new FileOutputStream("output.wav");

        byte[] buffer = new byte[1024];
        int bytesRead;

        while ((bytesRead = in.read(buffer)) != -1) {
            fos.write(buffer, 0, bytesRead);
        }

        fos.close();
        in.close();

        System.out.println("Audio saved as output.wav");
    }
}
```

---

# 🧹 File Cleanup

Files are automatically deleted after response using:

```python
BackgroundTask(delete_file, filename)
```

---

# 📁 Final Project Structure

```
piper-tts-server/
 ├── app.py
 ├── models/
 │    ├── en_US-lessac-high.onnx
 │    ├── en_US-lessac-high.onnx.json
 ├── piper/
 │    ├── piper.exe
 ├── venv/
```

---

# 🚀 Result

You now have:

* ✅ Local TTS API server
* ✅ No external dependency (offline)
* ✅ Java integration working
* ✅ Auto cleanup of audio files

---

# 🔥 Optional Improvements

* Add multiple voices
* Add Hindi model (`hi_IN`)
* Deploy on VPS
* Use POST instead of GET

---

# ✅ Done

Your Piper TTS system is now fully working and reusable across projects.
