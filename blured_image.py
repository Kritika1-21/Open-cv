import cv2
image = cv2.imread("cover2.jpg")


blured_image = cv2.GaussianBlur(image,(15,15),2)

cv2.imshow("blured_image", blured_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
