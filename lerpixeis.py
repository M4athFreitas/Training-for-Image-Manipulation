import cv2
imagem = cv2.imread('imagem_gerada.png', 0)
a, l = imagem.shape

for y in range(a):
    for x in range(l):
        vpixel = imagem[y,x]
        print(imagem[y,x], end = ' ')
    print()
