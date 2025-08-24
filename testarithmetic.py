import cv2
import numpy as np

image = cv2.imread("Gojo-san.jpeg")
cv2.imshow('Original Image', image)

image = cv2.resize(image, (200, 200))
cv2.imshow('Resized Image', image)

Gaussian = cv2.GaussianBlur(image, (11, 11), 0)
cv2.imshow('Gaussian Blurring', Gaussian)

median = cv2.medianBlur(image, 9)
cv2.imshow('Median Blurring', median)

bilateral = cv2.bilateralFilter(image, 7, 50, 50)
cv2.imshow('Bilateral Blurring', bilateral)

borderedImage = cv2.copyMakeBorder(image, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=1)
cv2.imshow("Bordered Image", borderedImage)


img = cv2.imread('Gojo-san.jpeg')
rows, cols,_ = img.shape

M = cv2.getRotationMatrix2D((cols / 2, rows / 2), -90, 2)
res = cv2.warpAffine(img, M, (cols, rows))

result = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
cv2.imshow('result.jpg', result)
cv2.imshow('Original Image', img) 
cv2.imshow('Rotated Image', res)


img= cv2.imread('Gojo-san.jpeg')

edges = cv2.Canny(img, 10, 20)
cv2.imwrite('result.jpg', edges) 
cv2.imshow('Original Image', img) 
cv2.imshow('Edged Image', edges) 



image = cv2.imread('Gojo-san.jpeg')
hsvImage = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
cv2.imshow("normal", image)
cv2.imshow("HSV", hsvImage)

cv2.waitKey(0)

cv2. destroyAllWindows()