# imread('file name', flags) : membaca sebuah gambar
# imshow('winname', var gambar) : menampilkan gambar dalam sepersekian detik
# waitkey(delay) : menghentikan jendela gambar yang akan tertutup dengan delay

import cv2
import numpy as np

# menampilkan gambar
# img = cv2.imread('Latihan/only latihan/projek lat/corridor.jpg')

# cv2.imshow('output', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# mengimport vid dan camq
cap = cv2.VideoCapture('Latihan/only latihan/projek lat/vid.mp4')
cap = cv2.VideoCapture(0) #  angka 0 untuk kamera default
cap.set(3, 640) # 3 artinya lebar
cap.set(4, 480) # 4 artinya tinggi
cap.set(10, 100) # 10 untuk kecerahan
# kenapa harus pake angka? sebenarnya bisa aja langsung ketik perintahny. tapi, opencv ini dia menggunakan bahasa c++ jadi dia menggunakan angka(enum)

# Kode  =   Artinya
# 3	    =   Width (lebar)
# 4	    =   Height (tinggi)
# 10	=   Brightness (cerah)
# 11	=   Contrast
# 12	=   Saturation
# 13	=   Hue
# 15	=   Exposure
# 28	=       Focus (kalau support)

while True:
    success, img = cap.read()
    cv2.imshow('vid', img)
    if cv2.waitKey(1) & 0xFF == ord('q'): # untuk menghentikan pengambilan video pencet 'q'
        break



# print(img.shape)

# imgresize = cv2.resize(img, (300, 200))
# cv2.imshow('image', img)
# cv2.imshow('image resize', img)

# cv2.waitKey(0)