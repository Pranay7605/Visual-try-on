import cv2
import numpy as np

def overlay_cloth(user_img_path, cloth_img_path, output_path, points):
    user_img = cv2.imread(user_img_path)
    cloth_img = cv2.imread(cloth_img_path, cv2.IMREAD_UNCHANGED)

    if cloth_img is None:
        return None

    left_sh = points["left_shoulder"]
    right_sh = points["right_shoulder"]
    left_hip = points["left_hip"]

    # Proper width & height
    width = abs(right_sh[0] - left_sh[0])
    height = int(abs(left_hip[1] - left_sh[1]) * 2)

    cloth_resized = cv2.resize(cloth_img, (width, height))

    x = left_sh[0]
    y = left_sh[1]

    h, w = cloth_resized.shape[:2]

    # Safety check
    if y+h > user_img.shape[0] or x+w > user_img.shape[1]:
        return None

    # Alpha blending
    if cloth_resized.shape[2] == 4:
        alpha = cloth_resized[:, :, 3] / 255.0
        alpha = alpha[:, :, np.newaxis]

        roi = user_img[y:y+h, x:x+w]

        blended = alpha * cloth_resized[:, :, :3] + (1 - alpha) * roi
        user_img[y:y+h, x:x+w] = blended.astype(np.uint8)
    else:
        user_img[y:y+h, x:x+w] = cloth_resized

    cv2.imwrite(output_path, user_img)
    return output_path	