import cv2
import matplotlib.pyplot as plt
import numpy as np

imagem = cv2.imread('ney.jpg', cv2.IMREAD_GRAYSCALE)

if imagem is not None:
    m, n = imagem.shape
    imagem_invertida = np.zeros((m, n), dtype=np.uint8)
    vetor = np.zeros(256)

    for y in range(m):
        for x in range(n):
            cor_pixel = imagem[y, x]
            cor_comp = 255 - cor_pixel
            imagem_invertida[y, x] = cor_comp
            vetor[cor_comp] += 1

    cv2.imshow('Original', imagem)
    cv2.imshow('Negativo', imagem_invertida)

    plt.bar(range(256), vetor, color='black')
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()