import os
import urllib.request

# Face detection model
model_name = "face_detection_yunet_2023mar.onnx"
url = f"https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/{model_name}"

print(f"Downloading {model_name}...")
urllib.request.urlretrieve(url, model_name)

# Gaze detection model
# - resnet50_gaze.onnx     (91.0 MB - highest accuracy)

model_name = "resnet50_gaze.onnx"
url = f"https://github.com/yakhyo/gaze-estimation/releases/download/weights/{model_name}"


print(f"Downloading {model_name}...")
urllib.request.urlretrieve(url, model_name)
print("Download complete!")
