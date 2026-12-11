import urllib.request

# Available ONNX filenames in the 'weights' release:
# - mobileone_s0_gaze.onnx (4.74 MB - fastest)
# - mobilenetv2_gaze.onnx  (9.34 MB - lightweight)
# - resnet18_gaze.onnx     (43.0 MB - balanced)
# - resnet34_gaze.onnx     (81.5 MB - higher accuracy)
# - resnet50_gaze.onnx     (91.0 MB - highest accuracy)

model_name = "resnet50_gaze.onnx"
url = f"https://github.com/yakhyo/gaze-estimation/releases/download/weights/{model_name}"


print(f"Downloading {model_name}...")
urllib.request.urlretrieve(url, model_name)
print("Download complete!")
