import cv2
from ultralytics import YOLO

# 1. Carrega o modelo YOLO (versão nano para performance no Jetson)
model = YOLO('yolov8n.pt')

def gstreamer_pipeline(sensor_id=0):
    return (
        f"nvarguscamerasrc sensor-id={sensor_id} ! "
        "video/x-raw(memory:NVMM), width=640, height=480, framerate=30/1 ! "
        "nvvidconv ! video/x-raw, format=BGRx ! videoconvert ! "
        "video/x-raw, format=BGR ! appsink"
    )

# Inicializa as câmeras
cam1 = cv2.VideoCapture(gstreamer_pipeline(0), cv2.CAP_GSTREAMER)
cam2 = cv2.VideoCapture(gstreamer_pipeline(1), cv2.CAP_GSTREAMER)

try:
    while True:
        ret1, frame1 = cam1.read()
        ret2, frame2 = cam2.read()

        if not ret1 or not ret2:
            break

        # 2. Executa a detecção nos dois frames
        # stream=True melhora o uso de memória em loops
        results1 = model(frame1, stream=True, device=0)
        results2 = model(frame2, stream=True, device=0)

        # 3. Desenha os resultados nos frames
        for r in results1:
            frame1 = r.plot()
        for r in results2:
            frame2 = r.plot()

        # Exibe os vídeos lado a lado
        cv2.imshow("YOLO Dual Cam - Jetson", cv2.hconcat([frame1, frame2]))

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
finally:
    cam1.release()
    cam2.release()
    cv2.destroyAllWindows()