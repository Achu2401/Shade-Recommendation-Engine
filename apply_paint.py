import cv2
import numpy as np

def fix_wall_mask(mask):
    mask = (mask > 0).astype(np.uint8) * 255

    close_kernel = np.ones((45, 45), np.uint8)
    dilate_kernel = np.ones((25, 25), np.uint8)

    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, close_kernel)
    mask = cv2.dilate(mask, dilate_kernel, iterations=1)

    return mask


def remove_floor(mask):
    h, w = mask.shape
    floor_start = int(h * 0.82)
    mask[floor_start:, :] = 0
    return mask


def apply_paint(image, mask, hex_color, alpha=0.9):
    rgb = np.array([
        int(hex_color[1:3], 16),
        int(hex_color[3:5], 16),
        int(hex_color[5:7], 16)
    ], dtype=np.float32)

    output = image.astype(np.float32)
    mask = (mask > 0).astype(np.float32)

    for c in range(3):
        output[:, :, c] = (
            output[:, :, c] * (1 - alpha * mask) +
            rgb[c] * (alpha * mask)
        )

    return output.astype(np.uint8)



