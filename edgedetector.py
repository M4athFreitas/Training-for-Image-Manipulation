import cv2
import numpy as np

img = cv2.imread('burj.jpg',0)
img_calc = img.astype(np.int32)
a, l = img_calc.shape
filtro = np.zeros((a,l), np.uint8)

for y in range (1, a-1):
    for x in range(1, l-1):
        soma  = (img_calc[y-1,x-1] + (2*img_calc[y-1,x]) + img_calc[y-1, x+1] -
                img_calc[y+1, x-1] - (2*img_calc[y+1,x]) - img_calc[y+1,x+1])
        
        soma = abs(soma)
        if soma >255: 
            filtro[y,x]=255
        else: 
            filtro[y,x] = soma

cv2.imshow('Original', img)
cv2.imshow('Borda', filtro)
cv2.waitKey(0)