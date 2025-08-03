import cv2
import matplotlib.pyplot as plt

image = cv2.imread('photo.jpg')
if image is None:
    raise FileNotFoundError("Could not load 'photo.jpg'. Make sure the file exists in the working directory.")

gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

cv2.imshow('Original Image', image)
cv2.imshow('Grayscale Image', gray_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite('photo_gray.jpg', gray_image)
print("Saved grayscale image as 'photo_gray.jpg'")
