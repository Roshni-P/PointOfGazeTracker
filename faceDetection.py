import cv2

modelPath = "models/face_detection_yunet_2023mar.onnx"
detector = cv2.FaceDetectorYN.create(
    model=modelPath,
    config="",
    input_size=(300,300),
    score_threshold = 0.9,
    nms_threshold = 0.3,
    top_k=500,
    backend_id=0,
    target_id=1
)

video = cv2.VideoCapture(0)
if not video.isOpened():
    raise RuntimeError("Error opening webcam.")

while True:
    ret, frame = video.read()
    if not ret:
        break

    height, width = frame.shape[:2]
    detector.setInputSize((width, height))

    # Inference
    _,faces = detector.detect(frame)

    faceBBox = None
    # o/p: 0-3:bbox coords; 4-13:face landmarks; 14:confidence
    if faces is not None:
        for face in faces:
            x,y,w,h = face[:4].astype(int)
            cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)

            score = face[-1]
            cv2.putText(frame, f"{score:.2f}", (x,y-10), cv2.FONT_HERSHEY_SIMPLEX, 1,(0,0,255),2)

            landmarks = face[4:14].reshape((5,2)).astype(int)
            for lx,ly in landmarks:
                cv2.circle(frame, (lx,ly),3,(0,255,0),-1)

            # crop the bbox
            x1 = max(0,x)
            y1 = max(0,y)
            x2 = min(width, x+w)
            y2 = min(height, y+h)
            temp = frame[y1:y2, x1:x2]
            if temp.size > 0:
                faceBBox = temp

    cv2.imshow("YuNet Face detection", frame)
    if faceBBox is not None:
        cv2.imshow("Cropped Face", faceBBox)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break

video.release()
cv2.destroyAllWindows()

void transmitImage()
