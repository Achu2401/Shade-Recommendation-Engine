import cv2
import numpy as np
from sklearn.cluster import KMeans

def segment_wall(image_path, k=4):
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Cannot read image at: {image_path}")

    h, w, _ = img.shape

    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    pixels = lab.reshape(-1, 3)

    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(pixels)
    labels_img = labels.reshape(h, w)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)

    edge_density = {}
    for i in range(k):
        mask = (labels_img == i).astype(np.uint8)
        edge_density[i] = np.sum(edges * mask) / (np.sum(mask) + 1e-6)

    wall_cluster = min(edge_density, key=edge_density.get)
    wall_mask = (labels_img == wall_cluster).astype(np.uint8)

    kernel = np.ones((7, 7), np.uint8)
    wall_mask = cv2.morphologyEx(wall_mask, cv2.MORPH_CLOSE, kernel)
    wall_mask = cv2.morphologyEx(wall_mask, cv2.MORPH_OPEN, kernel)

    num_labels, labels_cc, stats, _ = cv2.connectedComponentsWithStats(wall_mask)
    largest = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
    wall_mask = (labels_cc == largest).astype(np.uint8)

    return img, wall_mask
