import cv2
import numpy as np

img = cv2.imread('Latihan/only latihan/projek lat/corridor.jpg')
print(img.shape)
# op = 755, 1217, 3
# pertama = tinggi
# kedua = lebar
# 3 adlah jumlah saluran rgb (red = 0, green = 1, blue = 2)

imgresize = cv2.resize(img, (500, 200))
print(imgresize.shape)
# numpy menyimpan gambar dalam bentuk tinggi lebar
# sedangkan fungsi di cv2 ga ngikut urutan numpy. jadi dia itu lebar tinggi

imgcrop = img[0:200, 200:500]
# 0:200 adalah angka dari atas hingga kebawah, dari pixel 0 ke pixel ke 200

cv2.imshow('image', img)
cv2.imshow('image resize', imgresize)
cv2.imshow('image crop', imgcrop)

cv2.waitKey(0)