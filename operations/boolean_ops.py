import cv2
import numpy as np

def boolean_and(img, thresh=128):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mask = (g > thresh).astype(np.uint8) * 255
    return cv2.bitwise_and(g, mask)

def boolean_or(img, thresh=128):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mask = (g > thresh).astype(np.uint8) * 255
    return cv2.bitwise_or(g, mask)

def boolean_xor(img, thresh=128):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    mask = (g > thresh).astype(np.uint8) * 255
    return cv2.bitwise_xor(g, mask)

def boolean_not(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.bitwise_not(g)
