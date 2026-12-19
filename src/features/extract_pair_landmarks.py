import os
import cv2
import mediapipe as mp
import pandas as pd

mp_pose = mp.solutions.pose

pose = mp_pose.Pose(
    static_image_mode=True,
    model_complexity=1,
    min_detection_confidence=0.2
)

excel_path = "data/pairs.xlsx"
image_folder = "data/pair_images"
output_path = "data/pair_landmarks.csv"

FOLDER_MODE = "label"

label_folders = {
    "Left Position": "left_position",
    "Right Position": "right_position",
    "Supine Position": "supine_position",
    "Reposition": "reposition"
}

prefix_folders = {
    "Left": "left_position",
    "Right": "right_position",
    "Supine": "supine_position"
}

df = pd.read_excel(excel_path)

label_column = "label" if FOLDER_MODE == "label" else "Label"

dataset = []


def find_folder(image_name, label):

    if FOLDER_MODE == "label":
        return label_folders.get(label)

    for prefix, folder in prefix_folders.items():
        if image_name.startswith(prefix):
            return folder

    return None


def extract_features(image_path):

    image = cv2.imread(image_path)

    if image is None:
        return None

    image_rgb = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    results = pose.process(image_rgb)

    if not results.pose_landmarks:
        return None

    features = []

    for landmark in results.pose_landmarks.landmark:

        features.extend([
            landmark.x,
            landmark.y,
            landmark.z,
            landmark.visibility
        ])

    return features


for index, row in df.iterrows():

    if pd.isna(row["image_1"]) or pd.isna(row["image_2"]):
        continue

    image1 = str(row["image_1"]).strip()
    image2 = str(row["image_2"]).strip()
    label = str(row[label_column]).strip()

    folder1 = find_folder(image1, label)
    folder2 = find_folder(image2, label)

    if folder1 is None or folder2 is None:
        continue

    path1 = os.path.join(image_folder, folder1, image1)
    path2 = os.path.join(image_folder, folder2, image2)

    features1 = extract_features(path1)
    features2 = extract_features(path2)

    if features1 is None or features2 is None:
        print("Skipped pair:", image1, image2)
        continue

    combined_features = features1 + features2

    dataset.append(combined_features + [label])


if FOLDER_MODE == "label":

    columns = []

    for img in [1, 2]:

        for i in range(33):

            columns.extend([
                f"img{img}_landmark{i}_x",
                f"img{img}_landmark{i}_y",
                f"img{img}_landmark{i}_z",
                f"img{img}_landmark{i}_visibility"
            ])

    columns.append("label")

else:

    columns = [f"feature_{i}" for i in range(264)]
    columns.append("Label")


df_output = pd.DataFrame(dataset, columns=columns)

df_output.to_csv(output_path, index=False)

print("Total pairs:", len(df))
print("Valid pairs:", len(df_output))

pose.close()
