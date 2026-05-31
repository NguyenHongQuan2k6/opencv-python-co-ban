# pip install opencv-python

import cv2

# SỬ dụng nếu lỗi đề xuất dự đoán lệnh from cv2 import cv2
# cú pháp đọc ảnh cv2.imread(path,flag)
img = cv2.imread("2png.jpg",1)
# (1) trả về ảnh màu, bỏ qua kênh alpha (kênh trong suốt ảnh)
cv2.IMREAD_COLOR
# (0) trả về ảnh đen trắng
cv2.IMREAD_GRAYSCALE 
# (-1) trả về ảnh bao gồm cả kênh alpha (Có độ trong suốt)
cv2.IMREAD_UNCHANGED

# RGBA (red, green, blue, alpha)
# RGBA color là phần mở rộng của giá trị màu RGB với thành phần bổ sung là chỉ số opacity (độ trong suốt/ mờ). Có giá trị 0.0 - 1.0, giá trị càng nhỏ thì độ trong suốt càng nhiều.

# xuất ảnh
cv2.imshow("Cửa sổ hiển thị", img)
# nếu không có thì chỉ nháy cái rồi tắt luôn
# lệnh này giúp để thời gian xem ảnh hoặc là ấn nút bất kì để tắt tab
k = cv2.waitKey()