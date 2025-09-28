import cv2
import numpy as np

framewidth = 640
frameheight = 460
cap = cv2.VideoCapture(0)
cap.set(3, framewidth)
cap.set(4, frameheight)
cap.set(10, 150)

def empty(a):
    pass

cv2.namedWindow('hsv')
cv2.resizeWindow('hsv', 640, 240)
cv2.createTrackbar('hue min', 'hsv', 0, 179, empty)
cv2.createTrackbar('hue max', 'hsv', 179, 179, empty)
cv2.createTrackbar('sat min', 'hsv', 0, 255, empty)
cv2.createTrackbar('sat max', 'hsv', 255, 255, empty)
cv2.createTrackbar('val min', 'hsv', 0, 255, empty)
cv2.createTrackbar('val max', 'hsv', 255, 255, empty)

while True:
    success, img = cap.read() 
    imghsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h_min = cv2.getTrackbarPos('hue min', 'hsv')
    h_max = cv2.getTrackbarPos('hue max', 'hsv')
    s_min = cv2.getTrackbarPos('sat min', 'hsv')
    s_max = cv2.getTrackbarPos('sat max', 'hsv')
    v_min = cv2.getTrackbarPos('val min', 'hsv')
    v_max = cv2.getTrackbarPos('val max', 'hsv')

    # print(h_min, h_max, s_min, s_max, v_min, v_max)
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    mask = cv2.inRange(imghsv, lower, upper)
    imgresult = cv2.bitwise_and(img, img, mask=mask)

    maskbgr = np.stack([img, cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR), imgresult])
    imstack = np.hstack([img, maskbgr, imgresult])
    
    cv2.imshow('stacking', imstack)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    cap.release()
    cv2.destroyAllWindows()