import cv2
from google.colab.patches import cv2_imshow
image = cv2.imread('image-1684923139-5513.jpg')
if image is None:
  print("Error: Could not load image.")
else:
  cv2_imshow(image)
