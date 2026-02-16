import cv2
from ultralytics import YOLO
from core.utils import read_names_file
from ui.bbox_drawer import draw_aesthetic_box


class ObjectDetector:

    def __init__(self, weights_path, names_path):
        self.model = YOLO(weights_path)
        self.class_names = read_names_file(names_path)

    def _process_frame(self, frame):

        results = self.model(frame, stream=True)

        for result in results:
            for box in result.boxes:

                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                class_name = self.class_names[cls]

                draw_aesthetic_box(frame,
                                   x1, y1, x2, y2,
                                   class_name, conf)

        return frame

    def detect_image(self, image_path):

        img = cv2.imread(image_path)
        img = self._process_frame(img)

        cv2.imshow("result", img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()

    def detect_video(self, video_path, output_path=None):

        cap = cv2.VideoCapture(video_path)

        writer = None
        if output_path:
            w = int(cap.get(3))
            h = int(cap.get(4))
            fps = int(cap.get(cv2.CAP_PROP_FPS))

            writer = cv2.VideoWriter(
                output_path,
                cv2.VideoWriter_fourcc(*"mp4v"),
                fps,(w,h))

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            frame = self._process_frame(frame)

            if writer:
                writer.write(frame)

            cv2.imshow("video", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        if writer:
            writer.release()
        cv2.destroyAllWindows()
