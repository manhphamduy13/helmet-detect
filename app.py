import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import cv2
import tempfile

st.set_page_config(page_title="Helmet Detection", layout="centered")
st.title("🚀 Helmet Detection System")
st.write("Upload image or use camera to detect violations")

# load model
model = YOLO("./model/best.pt")

# Choose mode
option = st.radio("Choose mode:", ["Upload Image", "Upload Video"])

# UPLOAD
if option == "Upload Image":
    file = st.file_uploader("Choose your image", type=["jpg", "png", "jpeg"])
    if file:
        image = Image.open(file)
        st.image(image, caption="Original Image")

        # predict
        results = model(image)

        # draw results
        result_img = results[0].plot()

        st.image(result_img, caption="Result")

        # Check violation
        for box in results[0].boxes:
            cls = int(box.cls[0])
            name = model.names[cls]

            if "no" in name.lower():
                st.error("⚠️ Spotted: NO HELMET!")

import tempfile
import cv2
import os

# VIDEO
if option == "Upload Video":
    video_file = st.file_uploader("Upload video", type=["mp4", "avi", "mov"])

    if video_file:
        # lưu file tạm
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(video_file.read())

        cap = cv2.VideoCapture(tfile.name)

        # lấy thông tin video
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        if total_frames == 0:
            total_frames = 1
        progress_bar = st.progress(0)
        status_text = st.empty()

        # output file
        output_path = "output.mp4"
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

        st.write("⏳ Đang xử lý video...")

        frame_count = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # detect
            results = model(frame)
            frame = results[0].plot()

            # ghi video
            out.write(frame)

            frame_count += 1
            percent = int((frame_count / total_frames) * 100)
            progress_bar.progress(percent)
            status_text.text(f"Processing: {percent}%")

        cap.release()
        out.release()

        st.success("✅ Xử lý xong!")

        # hiển thị video output
        st.video(output_path)

        # download
        with open(output_path, "rb") as f:
            st.download_button(
                label="📥 Download video",
                data=f,
                file_name="result.mp4",
                mime="video/mp4",
            )
