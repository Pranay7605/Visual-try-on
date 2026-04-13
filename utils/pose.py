import cv2
import mediapipe as mp

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=True)

def get_body_landmarks(image_path):
    image = cv2.imread(image_path)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    results = pose.process(image_rgb)

    if not results.pose_landmarks:
        return None

    landmarks = results.pose_landmarks.landmark

    h, w, _ = image.shape

    points = {
        "left_shoulder": (int(landmarks[11].x * w), int(landmarks[11].y * h)),
        "right_shoulder": (int(landmarks[12].x * w), int(landmarks[12].y * h)),
        "left_hip": (int(landmarks[23].x * w), int(landmarks[23].y * h)),
        "right_hip": (int(landmarks[24].x * w), int(landmarks[24].y * h))
    }

    return points