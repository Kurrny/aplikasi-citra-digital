import cv2
import numpy as np


def OperasiNegatifRGB(img):
    return 255 - img

def OperasiNegatifGray(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return 255 - g

def OperasiGrayscale(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
