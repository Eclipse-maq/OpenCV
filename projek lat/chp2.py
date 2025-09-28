import cv2
import numpy as np

img = cv2.imread('Latihan/only latihan/projek lat/corridor.jpg')
kernel = np.ones((5, 5), np.uint8)
# np.ones = semua valuenya menjadi satu
# np.uint8 = untuk mengakses angka positif dari 0 sampai 255

# fungsi dri cvt
imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
imglur = cv2.GaussianBlur(imgGray, (21, 21), 0)
# bagian setelah source adalah ksize, angka yang dapat digunakan hanyalah ganjil positif. kenapa harus ganjil? karena digunakan kernel simetris di sekitar titik tengah
# jika ksize ganjil (cont. 7) maka 3 pixel kiri, 3 pixel kanan dan 1 di tengah
# untuk ksize dalam blur ini, dia menggunakan format tuple (lebar(x), tinggi(y)) jadi angka pertama itu untuk lebar/kolom, dan angka kedua untuk tinggi/baris
imgCanny = cv2.Canny(img, 100, 600)
# canny adalah mendeteksi tepi garis(garis batas) dalam gambar
# threeshold1 = ambang batas rendah (min)
# threeshold2 = ambang batas tinggi (max)
imgDialation = cv2.dilate(imgCanny, kernel, iterations=1)
# dilate adalah proses memperbesar objek putih(tinggi/cerah) dalam gambar bnw
imgeroded = cv2.erode(imgDialation, kernel, iterations=1)
# erode akan mengurangi ujuran objek di dalma gambar
# setiap pixel pada gambar akan di cek dan jika di sekitar pixel tersebut ada pixel bg(hitam/0) maka akan diubar menjadi bg juga
# objek yang berwarna fg(putih/1) menjadi lebih kecil, pinggirannya mngerut

cv2.imshow('gray', imgGray)
cv2.imshow('blur', imglur)
cv2.imshow('canny', imgCanny)
cv2.imshow('dialation', imgDialation)
cv2.imshow('eroded', imgeroded)
cv2.waitKey(0)