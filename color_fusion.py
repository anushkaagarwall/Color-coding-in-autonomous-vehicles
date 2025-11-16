import cv2
import numpy as np

def color_space_fusion(image_path):
    img = cv2.imread(image_path)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    fused = cv2.addWeighted(cv2.addWeighted(img, 0.5, hsv, 0.3, 0), 0.7, lab, 0.3, 0)
    return fused
