import cv2
import numpy as np

def laplacian(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    lap = cv2.Laplacian(g, cv2.CV_64F)
    lap = np.clip(lap, 0, 255)
    return lap.astype(np.uint8)

def unsharp_mask(img, kernel_size=5, amount=1.5):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(g, (kernel_size, kernel_size), 0)
    sharp = g + amount * (g - blur)
    sharp = np.clip(sharp, 0, 255)
    return sharp.astype(np.uint8)

def high_boost(img, k=1.5):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(g, (5, 5), 0)
    mask = g - blur
    hb = g + k * mask
    hb = np.clip(hb, 0, 255)
    return hb.astype(np.uint8)
