import cv2
import numpy as np

# Load image
image = cv2.imread('sample.jpg')

# Check image loaded or not
if image is None:
    print("Error: Image not found")
    exit()

# Resize image
image = cv2.resize(image, (500, 400))

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Gaussian Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Edge Detection using Canny
edges = cv2.Canny(blur, 100, 200)

# Display images
cv2.imshow('Original Image', image)
cv2.imshow('Gray Image', gray)
cv2.imshow('Blur Image', blur)
cv2.imshow('Edge Detection', edges)

# Save processed image
cv2.imwrite('processed_image.jpg', edges)

print("Processed image saved successfully")

# Wait until key press
cv2.waitKey(0)
cv2.destroyAllWindows()