import cv2
import matplotlib.pyplot as plt

img = cv2.imread("photo.jpg")
if img is None:
    raise FileNotFoundError(
        "Could not load 'photo.jpg'. Check that the file exists in the working directory."
    )

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

cv2.imwrite("photo_grayscale.jpg", gray)
cv2.imwrite("photo_hsv.jpg", hsv)
cv2.imwrite("photo_lab.jpg", lab)
print("Saved: photo_grayscale.jpg, photo_hsv.jpg, photo_lab.jpg")

orig_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv_rgb = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
lab_rgb = cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

axes[0, 0].imshow(orig_rgb)
axes[0, 0].set_title("Original")
axes[0, 0].axis("off")

axes[0, 1].imshow(gray, cmap="gray")
axes[0, 1].set_title("Grayscale")
axes[0, 1].axis("off")

axes[1, 0].imshow(hsv_rgb)
axes[1, 0].set_title("HSV")
axes[1, 0].axis("off")

axes[1, 1].imshow(lab_rgb)
axes[1, 1].set_title("LAB")
axes[1, 1].axis("off")

plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
plt.hist(gray.ravel(), bins=256, range=(0, 256))
plt.title("Grayscale Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Frequency")
plt.show()
