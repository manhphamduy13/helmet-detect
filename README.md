# 🪖 Helmet Detection System 🚦

### AI-powered Traffic Safety Monitoring using YOLOv10 & Streamlit

---

## 📌 Overview

This project is a **computer vision web application** that detects whether motorbike riders are wearing helmets.
It leverages a **YOLO26 object detection model** and provides an interactive interface via Streamlit.

👉 Designed for:

- 🚦 Traffic monitoring systems
- 🛵 Road safety analysis
- 🎓 AI / Computer Vision projects

---

## ✨ Features

- 📷 **Image Detection**
  - Upload images and detect helmet usage instantly

- 🎥 **Video Processing**
  - Upload video → process frame-by-frame
  - Export annotated video

- 📊 **Progress Tracking**
  - Real-time processing progress (%)

- 🎯 **Violation Detection**
  - Highlight riders without helmets

- 📥 **Download Results**
  - Save processed video locally

---

## 🧠 Model Details

| Attribute | Value                                                                                                               |
| --------- | ------------------------------------------------------------------------------------------------------------------- |
| Model     | YOLO26                                                                                                              |
| Framework | Ultralytics                                                                                                         |
| Task      | Object Detection                                                                                                    |
| Classes   | driver_with_helmet, bike, driver, passenger_with_helemt, passenger, driver_without_helmet, passenger_without_helemt |

---

## 🖼️ Demo

### 📷 Image Detection

![demo-image](assets/demo_image.png)

### 🎥 Video Detection

![demo-video](assets/demo_video.png)

---

## 🏗️ Project Structure

```
helmet-detection/
│
├── app.py                  # Streamlit application
│
├── model/
│   └── best.pt             # Trained YOLO model
│
├── assets/                 # Demo images
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone repository

```bash
git clone https://github.com/manhphamduy13/helmet-detect.git
cd helmet-detect
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
streamlit run app.py
```

👉 Then open: `http://localhost:8501`

---

## 🖥️ Usage

### 📷 Image Mode

1. Select **Upload Image**
2. Upload file
3. View detection results instantly

---

### 🎥 Video Mode

1. Select **Upload Video**
2. Upload video file
3. Wait for progress (%)
4. Download processed result

---

## 📊 Dataset

- Helmet detection datasets from:
  - Kaggle
  - Roboflow

- Format: **YOLO (.txt labels)**

---

## 🚀 Deployment

You can deploy this app on:

- 🌐 Streamlit Cloud
- 🚀 Render
- 🤗 HuggingFace Spaces

---

## ⚠️ Limitations

- Processing large videos may take time
- Performance depends on dataset quality
- No real-time streaming (yet)

---

## 🔥 Future Improvements

- 🎥 Real-time webcam detection
- 📊 Violation analytics dashboard
- 🚨 Alert system (sound / notification)
- 🧠 Tracking (DeepSORT)
- ☁️ Cloud storage integration

---

## 👨‍💻 Author

**Manh Pham Duy**

- GitHub: https://github.com/manhphamduy13

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!

---

## 📜 License

This project is licensed under the MIT License.
