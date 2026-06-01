import cv2
# đọc ảnh
img = cv2.imread("2png.jpg",1)

# resize ảnh img = cv2.resize(img, (chiều rộng, chiều dài))
# img = cv2.resize(img, (400, 200))
img = cv2.resize(img, (0,0), fx=0.5, fy=0.5) # bằng 50% bức ảnh ban đầu (fx rộng, fy dài)

# xoay ảnh
img = cv2.rotate(img,cv2.ROTATE_90_CLOCKWISE)

# xuất ảnh/ hiển thị ảnh
cv2.imshow("Cua so hien thi", img)

# nếu sau time wait không ấn gì nó sẽ trả về giá trị -1
# = 0, dừng chương trình đến khi nhấn 1 nút trên bàn phím
# trả về mã ASCII của phím được nhấn

k = cv2.waitKey() # cv2.waitKet(mili giây)
print(k)

# lưu thành file mới nếu bấm phím "s"
# print(ord("s"))
if k == ord("s"):
    cv2.imwrite("anhmoi.jpg", img)