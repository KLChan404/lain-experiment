import cv2
import numpy as np

cap = cv2.VideoCapture('lainOp.mp4')  
binary_output = open('lain_color.bin', 'wb')

width, height = 100, 75  

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    small = cv2.resize(frame, (width, height))
    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)

    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    binary = cv2.adaptiveThreshold(gray, 1, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                 cv2.THRESH_BINARY, 11, 2)

    hue = (hsv[:,:,0] / 180 * 31).astype(np.uint8)

    combined = (hue << 1) | binary
    
    binary_output.write(combined.tobytes())
    
print("файл успешно конвертирован десу :3")

cap.release()
binary_output.close()