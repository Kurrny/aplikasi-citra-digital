import cv2
import numpy as np

def _ensure_odd(k):
    k = int(k)
    return k if k % 2 == 1 else k+1

def mean_filter(img, k=3):
    k = _ensure_odd(k)
    return cv2.blur(img, (k, k))

def gaussian_filter(img, k=5, sigma=1.0):
    k = _ensure_odd(k)
    return cv2.GaussianBlur(img, (k, k), float(sigma))

def median_filter(img, k=3):
    k = _ensure_odd(k)
    # medianBlur requires single channel or multi-channel but k must be odd
    return cv2.medianBlur(img, k)
