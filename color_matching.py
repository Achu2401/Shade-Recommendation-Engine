import pandas as pd
import numpy as np
import cv2

def hex_to_rgb(hex_code):
    return tuple(int(hex_code[i:i+2], 16) for i in (1, 3, 5))

def hex_to_lab(hex_code):
    hex_code = hex_code.lstrip("#")
    rgb = np.array([int(hex_code[i:i+2], 16) for i in (0, 2, 4)], dtype=np.uint8)
    rgb = rgb.reshape(1,1,3)
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
    return lab[0][0]

def delta_e(c1_lab, c2_lab):
    return np.linalg.norm(c1_lab - c2_lab)

def recommend_shades(inspiration_colors, color_family, mood, top_k=3):
    df = pd.read_csv(r"C:\Users\Gowri Shankar\Downloads\Kambaa\Task 3\paint_catalog.csv")
    df = df[(df.color_family == color_family) & (df.mood == mood)]
    recommendations = []

    for _, row in df.iterrows():
        row_lab = hex_to_lab(row.hex)
        color_score = 0
        if inspiration_colors is not None:
            color_score = min(delta_e(row_lab, c) for c in inspiration_colors)
        final_score = (1 / (1 + color_score)) * 0.6 + row.trend_score * 0.4
        recommendations.append((row.shade_name, row.hex, round(float(final_score), 3)))

    recommendations.sort(key=lambda x: x[2], reverse=True)
    return recommendations[:top_k]
