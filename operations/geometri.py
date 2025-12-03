# operations/geometri.py
import cv2
import numpy as np

def translate(img, dx, dy):
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(img, M, (img.shape[1], img.shape[0]))

def rotate(img, angle):
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
    return cv2.warpAffine(img, M, (w, h))

def scale_img(img, sx, sy):
    return cv2.resize(img, None, fx=sx/100, fy=sy/100)

def flip_h(img):
    return cv2.flip(img, 1)

def flip_v(img):
    return cv2.flip(img, 0)

def crop_img(img, x, y, w, h):
    return img[y:y+h, x:x+w]
