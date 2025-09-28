import cv2
import numpy as np

# img = cv2.imread('corridor.jpg', 1)
img = np.zeros([512, 512, 3], np.uint8) # membuat gambar hitam di jendela

img = cv2.line(img, (0, 0), (255, 255), (147, 96, 44), 10)
img = cv2.arrowedLine(img, (0, 255), (255, 255), (147, 0, 0), 10)

img = cv2.rectangle(img, (364, 0), (510, 128), (0, 0, 255), 5)
img = cv2.circle(img, (447, 63), 63, (0, 255, 0), -1)
fomt = cv2.FONT_HERSHEY_SIMPLEX
img = cv2.putText(img, 'Hallo bnag', (10, 500), fomt, 4, (255, 255, 255), 5, cv2.LINE_AA)
cv2.imshow('image', img)

cv2.waitKey(0)
cv2.destroyAllWindows()