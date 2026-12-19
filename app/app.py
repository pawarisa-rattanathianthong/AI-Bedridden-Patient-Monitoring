import os
import cv2
import threading

from flask import Flask, render_template, Response, jsonify
from collections import deque

from detector import detect_posture
from monitor import PostureMonitor


app = Flask(__name__)

posture_monitor = PostureMonitor()

current_posture = "Unknown position"
patient_detected = False
reposition_count = 0

posture_history = deque(maxlen=100)

state_lock = threading.Lock()
camera_lock = threading.Lock()

video_source = os.getenv("VIDEO_SOURCE", "0")

if video_source.isdigit():
    video_source = int(video_source)


@app.route("/")
def index():

    return render_template("index.html")


def generate_frames():

    global current_posture
    global patient_detected
    global reposition_count

    with camera_lock:

        camera = cv2.VideoCapture(video_source)

        try:

            while camera.isOpened():

                success, frame = camera.read()

                if not success:
                    break

                frame, prediction, detected = detect_posture(frame)

                with state_lock:

                    patient_detected = detected

                    posture_monitor.update_patient_detection(
                        detected
                    )

                    if detected:

                        smoothed_posture = (
                            posture_monitor.smooth_posture(prediction)
                        )

                        changed = posture_monitor.update_posture(
                            smoothed_posture
                        )

                    else:

                        smoothed_posture = "Unknown position"
                        changed = False

                        posture_monitor.history.clear()

                    if changed:

                        reposition_count += 1

                        posture_history.append({
                            "time": posture_monitor.get_last_posture_change(),
                            "posture": str(posture_monitor.previous_posture),
                            "count": reposition_count
                        })

                    current_posture = str(
                        smoothed_posture or "Unknown position"
                    )

                success, buffer = cv2.imencode(".jpg", frame)

                if not success:
                    continue

                yield (
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n\r\n"
                    + buffer.tobytes()
                    + b"\r\n"
                )

        finally:

            camera.release()

            with state_lock:

                patient_detected = False
                current_posture = "Unknown position"

                posture_monitor.update_patient_detection(False)


@app.route("/video_feed")
def video_feed():

    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/posture_status")
def posture_status():

    with state_lock:

        alert_message = (
            posture_monitor.send_alert()
            if patient_detected else None
        )

        return jsonify({
            "current_posture": current_posture,
            "patient_detected": patient_detected,
            "posture_duration": posture_monitor.get_posture_duration(),
            "alert_message": alert_message,
            "last_posture_change": posture_monitor.get_last_posture_change(),
            "reposition_count": reposition_count,
            "posture_history": list(reversed(posture_history))[:20]
        })


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=1000,
        debug=False,
        threaded=True
    )
