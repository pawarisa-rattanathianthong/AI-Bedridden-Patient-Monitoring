import os
import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pose = mp_pose.Pose(
    static_image_mode=True,
    model_complexity=2,
    min_detection_confidence=0.3,
    min_tracking_confidence=0.3
)

folder_path = "data/input"
output_folder = "data/skeleton"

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
        continue

    frame = cv2.resize(frame, None, fx=1.5, fy=1.5)
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = pose.process(frame_rgb)

    if results.pose_landmarks:

        detect_count += 1

        mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        name, ext = os.path.splitext(file)

        save_path = os.path.join(
            output_folder, name + "_pose" + ext
        )

        if cv2.imwrite(save_path, frame):
            count += 1

print("Total images:", total_count)
print("Pose detected:", detect_count)
print("Saved images:", count)

pose.close()
