import cv2
from sahi import AutoDetectionModel
from sahi.predict import get_sliced_prediction

# ====== CONFIG ======
MODEL_PATH = "best.pt"   # your trained model
VIDEO_PATH = "input.mp4"
OUTPUT_PATH = "output.mp4"

SLICE_HEIGHT = 512
SLICE_WIDTH = 512
OVERLAP_HEIGHT_RATIO = 0.2
OVERLAP_WIDTH_RATIO = 0.2
CONF_THRESHOLD = 0.25

# ====== LOAD MODEL ======
detection_model = AutoDetectionModel.from_pretrained(
    model_type="yolov8",
    model_path=MODEL_PATH,
    confidence_threshold=CONF_THRESHOLD,
    device="cuda"  # or "cpu"
)

# ====== VIDEO SETUP ======
cap = cv2.VideoCapture(VIDEO_PATH)

fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

# ====== PROCESS VIDEO ======
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # SAHI sliced prediction
    result = get_sliced_prediction(
        frame,
        detection_model,
        slice_height=SLICE_HEIGHT,
        slice_width=SLICE_WIDTH,
        overlap_height_ratio=OVERLAP_HEIGHT_RATIO,
        overlap_width_ratio=OVERLAP_WIDTH_RATIO
    )

    # Draw detections
    for obj in result.object_prediction_list:
        bbox = obj.bbox.to_xyxy()
        x1, y1, x2, y2 = map(int, bbox)

        score = obj.score.value
        label = obj.category.name

        # Draw box
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        # Label
        text = f"{label} {score:.2f}"
        cv2.putText(frame, text, (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    out.write(frame)

    # Optional: display
    cv2.imshow("SAHI Detection", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

# ====== CLEANUP ======
cap.release()
out.release()
cv2.destroyAllWindows()