import cv2


class video:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)

    def __del__(self):
        if self.cap.isOpened():
            self.cap.release()

    def get_frame(self):
        success, frame = self.cap.read()
        if not success:
            return b""

        ret, buffer = cv2.imencode(".jpg", frame)
        if not ret:
            return b""

        return buffer.tobytes()
