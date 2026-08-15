# 🎬 Visualizing YOLO-World Architecture with Manim

Dự án sử dụng **Manim Community Edition** kết hợp **Voiceover** để trực quan hóa các khái niệm và kiến trúc của **YOLO-World – Open-Vocabulary Object Detection**.

---

## 1. 📌 Project Overview

Video được chia thành nhiều Scene độc lập, sau đó ghép lại thành một video hoàn chỉnh.

### 👤 Phân công

**Người 1 – Concept & Motivation**

| Scene   | Nội dung                        | File                 |
| ------- | ------------------------------- | -------------------- |
| Scene 1 | Object Detection                | `intro.py`           |
| Scene 2 | Traditional YOLO                | `intro.py`           |
| Scene 3 | Fixed Vocabulary                | `intro.py`           |
| Scene 4 | Open Vocabulary                 | `open_vocabulary.py` |
| Scene 5 | YOLO-World                      | `open_vocabulary.py` |
| Scene 6 | Visual Stream & Language Stream | `architecture.py`    |

**Người 2:** tiếp tục từ Scene 6 với phần kiến trúc kỹ thuật của YOLO-World.

---

## 2. 📂 Directory Structure

```text
yolo-world-manim/
│
├── assets/                    # Hình ảnh minh họa
│   ├── dog.png
│   ├── cat.png
│   ├── car.png
│   └── ...
│
├── voice/                     # File voiceover
│   ├── 01_intro.mp3
│   ├── 02_yolo.mp3
│   ├── 03_fixed_vocab.mp3
│   └── ...
│
├── scenes/                    # Source code Manim
│   ├── __init__.py
│   ├── intro.py
│   ├── open_vocabulary.py
│   └── architecture.py
│
├── main.py                    # Render/ghép video
├── requirements.txt
├── README.md
└── .gitignore
```

Sau khi render, Manim sẽ tự tạo thư mục:

```text
media/
```

chứa các video output.

---

# 3. 🛠️ Installation

## Bước 1 — Clone project

```bash
git clone https://github.com/kimngan-sys/yolo-world-manim.git
cd yolo-world-manim
```

## Bước 2 — Tạo virtual environment

```bash
python -m venv venv
```

## Bước 3 — Kích hoạt môi trường ảo

### Windows CMD

```cmd
venv\Scripts\activate
```

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

Sau khi thành công:

```text
(venv) D:\AI\yolo-world-manim>
```

## Bước 4 — Cài thư viện

```bash
pip install -r requirements.txt
```

Nếu chưa có `requirements.txt`:

```bash
pip install manim
pip install manim-voiceover
pip install edge-tts
```

## Bước 5 — Kiểm tra

```bash
python --version
manim --version
ffmpeg -version
```

---

# 4. 🎞️ Render từng Scene

Trong quá trình phát triển, sử dụng `-pql` để render nhanh.

```text
-p  → tự động mở video sau khi render
-q  → chất lượng
-l  → Low Quality
```

## Scene 1 — Object Detection

```bash
manim -pql scenes/intro.py Scene1_ObjectDetection
```

## Scene 2 — Traditional YOLO

```bash
manim -pql scenes/intro.py Scene2_TraditionalYOLO
```

## Scene 3 — Fixed Vocabulary

```bash
manim -pql scenes/intro.py Scene3_FixedVocabulary
```

## Scene 4 — Open Vocabulary

```bash
manim -pql scenes/open_vocabulary.py Scene4_OpenVocabulary
```

## Scene 5 — YOLO-World

```bash
manim -pql scenes/open_vocabulary.py Scene5_YOLOWorld
```

## Scene 6 — Visual & Language Stream

```bash
manim -pql scenes/architecture.py Scene6_Connection
```

### 📁 Video sau khi render

Manim sẽ lưu video trong:

```text
media/videos/
```

Có thể mở file `.mp4` để kiểm tra:

* Bố cục.
* Animation.
* Hình ảnh.
* Voiceover.
* Timing.

---

# 5. 🎬 Render chất lượng cao

Sau khi kiểm tra tất cả Scene bằng `-pql`, render bản cuối bằng:

```bash
manim -pqh scenes/intro.py Scene1_ObjectDetection
```

Thực hiện tương tự với các Scene còn lại.

---

# 6. 🔗 Ghép các Scene thành một video hoàn chỉnh

Sau khi đã render tất cả Scene, cần ghép chúng theo thứ tự:

```text
Scene 1
   ↓
Scene 2
   ↓
Scene 3
   ↓
Scene 4
   ↓
Scene 5
   ↓
Scene 6
   ↓
Scene 7...
```

## Cách 1 — Sử dụng `main.py`

File:

```text
main.py
```

được dùng để tự động render các Scene theo thứ tự và tạo video hoàn chỉnh.

Chạy:

```bash
python main.py
```

Video cuối cùng được lưu trong thư mục output được cấu hình trong `main.py`.

> **Lưu ý:** `main.py` là script điều phối toàn bộ quá trình render/ghép video, còn code animation của từng Scene nằm trong `scenes/`.

---

# 7. 🎥 Ghép video bằng FFmpeg

Nếu các Scene đã được render thành các file `.mp4`, có thể ghép bằng FFmpeg.

Tạo file:

```text
videos.txt
```

Nội dung:

```text
file 'Scene1_ObjectDetection.mp4'
file 'Scene2_TraditionalYOLO.mp4'
file 'Scene3_FixedVocabulary.mp4'
file 'Scene4_OpenVocabulary.mp4'
file 'Scene5_YOLOWorld.mp4'
file 'Scene6_Connection.mp4'
```

Sau đó chạy:

```bash
ffmpeg -f concat -safe 0 -i videos.txt -c copy final_yoloworld.mp4
```

Kết quả:

```text
final_yoloworld.mp4
```

Đây là **video hoàn chỉnh chứa toàn bộ các Scene theo đúng thứ tự**.   

--- 
 

# 10. ✅ Quick Start

Sau khi clone project:

```bash
cd yolo-world-manim

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Test Scene đầu tiên:

```bash
manim -pql scenes/intro.py Scene1_ObjectDetection
```

Sau khi tất cả Scene hoàn thành:

```bash
python main.py
```

hoặc ghép các video đã render bằng FFmpeg để tạo:

```text
final_yoloworld.mp4
```

---

## 🎯 Project Flow

```text
Object Detection
       ↓
Traditional YOLO
       ↓
Fixed Vocabulary
       ↓
Open Vocabulary
       ↓
YOLO-World
       ↓
Visual + Language Stream
       ↓
YOLO-World Architecture
       ↓
Final Video
```
