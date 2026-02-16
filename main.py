import os
import tkinter as tk
from tkinter import filedialog

from core.detector import ObjectDetector

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
VIDEO_EXT = {".mp4", ".avi", ".mkv", ".mov", ".wmv"}

# --- file browser ---
root = tk.Tk()
root.withdraw()  # hide main window

file_path = filedialog.askopenfilename(
    title="Select Image or Video",
    filetypes=[
        ("Media files", "*.jpg *.jpeg *.png *.bmp *.webp *.mp4 *.avi *.mkv *.mov *.wmv"),
        ("All files", "*.*")
    ]
)

if not file_path:
    print("No file selected.")
    exit()

# --- initialize detector ---
detector = ObjectDetector(
    "weights/traffic_sign_detector_best.pt",
    "data/driver_assistant.names"
)

ext = os.path.splitext(file_path)[1].lower()

if ext in IMAGE_EXT:
    print("Detected IMAGE mode")
    detector.detect_image(file_path)

elif ext in VIDEO_EXT:
    print("Detected VIDEO mode")

    save = filedialog.asksaveasfilename(
        title="Save output video as",
        defaultextension=".mp4",
        filetypes=[("MP4 file", "*.mp4")]
    )

    if save:
        detector.detect_video(file_path, save)
    else:
        detector.detect_video(file_path)

else:
    print("Unsupported file type")