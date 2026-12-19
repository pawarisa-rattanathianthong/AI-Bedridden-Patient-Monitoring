import os
import cv2
import mediapipe as mp
from ultralytics import YOLO

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pose = mp_pose.Pose(
    static_image_mode=True,
    model_complexity=2,
    min_detection_confidence=0.3,
    min_tracking_confidence=0.3
)

model = YOLO("yolov8n.pt")

folder_path = "data/input"
output_folder = "data/yolo_skeleton"

os.makedirs(output_folder, exist_ok=True)

count = 0
detect_count = 0
total_count = 0

for file in os.listdir(folder_path):

    if not file.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    total_count += 1

    img_path = os.path.join(folder_path, file)
    frame = cv2.imread(img_path)

    if frame is None:
        print("Cannot read:", file)
        continue

    frame = cv2.resize(frame, None, fx=1.5, fy=1.5)

    yolo_results = model(frame)

    for result in yolo_results:

        for box in result.boxes:

            cls = int(box.cls[0])

            if cls != 0:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            height, width = frame.shape[:2]
            x1, x2 = max(0, x1), min(width, x2)
            y1, y2 = max(0, y1), min(height, y2)

            person = frame[y1:y2, x1:x2]

            if person.size == 0:
                continue

            person_rgb = cv2.cvtColor(
                person, cv2.COLOR_BGR2RGB
            )

            results = pose.process(person_rgb)

            if results.pose_landmarks:

                detect_count += 1

                mp_drawing.draw_landmarks(
                    person,
                    results.pose_landmarks,
                    mp_pose.POSE_CONNECTIONS
                )

                frame[y1:y2, x1:x2] = person

    name, ext = os.path.splitext(file)

    save_path = os.path.join(
        output_folder, name + "_pose" + ext
    )

    if cv2.imwrite(save_path, frame):
        count += 1

print("Total images:", total_count)
print("Detected poses:", detect_count)
print("Saved images:", count)

pose.close()
