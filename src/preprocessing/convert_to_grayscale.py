import cv2
import os

folder_path = "data/input"
output_folder = "data/grayscale"

os.makedirs(output_folder, exist_ok=True)

count = 0

for file in os.listdir(folder_path):

    if not file.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    img_path = os.path.join(folder_path, file)
    frame = cv2.imread(img_path)

    if frame is None:
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    name, ext = os.path.splitext(file)
    save_path = os.path.join(output_folder, name + "_gray" + ext)

    if cv2.imwrite(save_path, gray):
        count += 1

print("Saved:", count)
