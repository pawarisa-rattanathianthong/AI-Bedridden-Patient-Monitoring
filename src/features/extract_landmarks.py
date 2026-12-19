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

DATA_TYPE = "skeleton"

excel_path = "data/labels.xlsx"
output_path = "data/landmarks.csv"

df = pd.read_excel(excel_path)

if DATA_TYPE == "original":
    image_folder = "data/original"
    image_column = "original_image_"
else:
    image_folder = "data/skeleton"
    image_column = "skeleton_image_"

label_folders = {
    "Left Position": "left_position",
    "Right Position": "right_position",
    "Supine Position": "supine_position",
    "Reposition": "reposition"
}

dataset = []

for index, row in df.iterrows():

    image_name = row[image_column]
    label = row["Label"]

    if pd.isna(image_name):
        continue

    if label not in label_folders:
        print("Invalid label:", label)
        continue

    image_name = str(image_name).strip()

    image_path = os.path.join(
        image_folder,
        label_folders[label],
        image_name
    )

    image = cv2.imread(image_path)

    if image is None:
        print("Cannot read:", image_path)
        continue

    image_rgb = cv2.cvtColor(
        image, cv2.COLOR_BGR2RGB
    )

    results = pose.process(image_rgb)

    if results.pose_landmarks:

        features = []

        for landmark in results.pose_landmarks.landmark:

            features.extend([
                landmark.x,
                landmark.y,
                landmark.z,
                landmark.visibility
            ])

        features.append(label)

        dataset.append(features)

    else:
        print("Pose not detected:", image_name)

columns = []

for i in range(33):

    columns.extend([
        f"landmark{i}_x",
        f"landmark{i}_y",
        f"landmark{i}_z",
        f"landmark{i}_visibility"
    ])

columns.append("label")

df_output = pd.DataFrame(dataset, columns=columns)

df_output.to_csv(output_path, index=False)

print("Total samples:", len(df_output))
print(df_output["label"].value_counts())

pose.close()
