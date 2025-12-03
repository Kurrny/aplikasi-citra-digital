import cv2
import numpy as np

def sobel_x(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
    sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    abs_sx = cv2.convertScaleAbs(sx)
    return abs_sx

def sobel_y(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
    sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    abs_sy = cv2.convertScaleAbs(sy)
    return abs_sy

def sobel_combined(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
    sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    mag = cv2.magnitude(sx, sy)
    mag = cv2.convertScaleAbs(mag)
    return mag

def prewitt(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
    kx = np.array([[1,0,-1],[1,0,-1],[1,0,-1]], dtype=np.float32)
    ky = np.array([[1,1,1],[0,0,0],[-1,-1,-1]], dtype=np.float32)
    px = cv2.filter2D(gray, -1, kx)
    py = cv2.filter2D(gray, -1, ky)
    res = cv2.convertScaleAbs(px + py)
    return res

def canny(img, t1=100, t2=200):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if img.ndim == 3 else img
    gray_u8 = _ensure_uint8(gray) if ' _ensure_uint8' in globals() else np.clip(gray,0,255).astype(np.uint8)
    return cv2.Canny(gray_u8, int(t1), int(t2))
def _ensure_uint8(img):
    if img.dtype == np.uint8:
        return img
    img_clipped = np.clip(img, 0, 255)
    return img_clipped.astype(np.uint8)