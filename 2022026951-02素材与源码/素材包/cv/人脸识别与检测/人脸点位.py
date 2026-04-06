
# _*_ coding:utf-8 _*_

import numpy as np
import cv2
import dlib
import tensorflow


detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")

# cv2读取图像
img = cv2.imread(r"C:\Users\24914\Desktop\zp\lyl.png")

# 取灰度
img_gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

# 人脸数rects
rects = detector(img_gray, 0)
for i in range(len(rects)):
    landmarks = np.matrix([[p.x, p.y] for p in predictor(img,rects[i]).parts()])
    for idx, point in enumerate(landmarks):
        # 68点的坐标
        pos = (point[0, 0], point[0, 1])
        print(idx,pos)

        # 利用cv2.circle给每个特征点画一个圈，共68个
        cv2.circle(img, pos, 5, color=(50, 255, 100))
        # 利用cv2.putText输出1-68


cv2.namedWindow("img", 2)
cv2.imshow('img',img)

cv2.waitKey(0)

cv2.destroyAllWindows()
cv2.imwrite(r"C:\Users\24914\Desktop\2.jpg",img)

