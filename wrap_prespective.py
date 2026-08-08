import cv2 
import numpy as np

width,height = 250,350

im2 = cv2.imread("test_images/cards.jpg")

pts1 = np.float32([[752,118],[1120,265],[540,668],[871,830]])
pts2 = np.float32([[0,0], [width, 0], [0,height], [width, height]])
metrix = cv2.getPerspectiveTransform(pts1,pts2)
dst = cv2.warpPerspective(im2,metrix,(width,height))
cv2.imshow("cards",im2)
cv2.namedWindow("output", cv2.WINDOW_NORMAL)
cv2.imshow("output",dst)
cv2.moveWindow("output", 100, 100)
#cv2.imshow("cards",im2)
cv2.waitKey(0)