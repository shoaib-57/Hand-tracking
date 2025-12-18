import cv2
import mediapipe as mp
import time


cap = cv2.videoCapture(0)

while True:
    success, img = cap.read()

    cv2.imshow("Hand Tracking", img)
    cv2.waitKey(1)

