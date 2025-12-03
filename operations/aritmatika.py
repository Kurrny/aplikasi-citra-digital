import cv2
import numpy as np

def tambah_skalar(img, value):
    # img: BGR uint8
    return cv2.add(img, np.full_like(img, int(value)))

def kurang_skalar(img, value):
    return cv2.subtract(img, np.full_like(img, int(value)))

def kali_skalar(img, value):
    f = img.astype(np.float32) * float(value)
    return np.clip(f, 0, 255).astype(np.uint8)

def bagi_skalar(img, value):
    v = float(value) if value != 0 else 1.0
    f = img.astype(np.float32) / v
    return np.clip(f, 0, 255).astype(np.uint8)
