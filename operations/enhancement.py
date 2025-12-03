import cv2
import numpy as np

def brightness(img, b):
    # b can be negative or positive
    return cv2.convertScaleAbs(img, alpha=1.0, beta=int(b))

def contrast(img, alpha):
    # alpha: multiplier float, ex: 1.4
    return cv2.convertScaleAbs(img, alpha=float(alpha), beta=0)

def hist_eq(img):
    # apply equalization on Y channel (BGR input)
    if img is None:
        return None
    if img.ndim == 3 and img.shape[2] == 3:
        ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
        ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
        return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
    else:
        return cv2.equalizeHist(img)
