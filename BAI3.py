# 1. PHÂN TÍCH INPUT / OUTPUT

# INPUT:
# - Số lượng phòng học
# - Số hàng ghế của từng phòng
# - Số ghế trên mỗi hàng

# OUTPUT:
# - In sơ đồ phòng học bằng dấu *
# - Hoặc hiển thị thông báo lỗi phù hợp


# 2. THIẾT KẾ THUẬT TOÁN
"""
Bước 1:
    Nhập số lượng phòng học

Bước 2:
    Nếu số lượng phòng <= 0:
        In thông báo lỗi
        Kết thúc chương trình

Bước 3:
    Lặp qua từng phòng học

        Nhập số hàng ghế
        Nhập số ghế mỗi hàng

        Nếu số hàng <= 0 hoặc số ghế <= 0:
            In thông báo lỗi
            Bỏ qua phòng này

        Nếu số hàng > 10 hoặc số ghế > 10:
            In thông báo phòng quá lớn
            Dừng chương trình

        In sơ đồ phòng học:
            Dùng vòng lặp để in dấu *
"""


class_room= int(input('Nhập số lượng phòng học cần kiểm tra: '))
if class_room <= 0:
    print("Số lượng phòng học không hợp lệ")
    exit()
for i in range(1,class_room + 1):
    print(f'Số liệu của lớp thứ {i}')
    row_count = int(input('Nhập số lượng hàng ghế: '))
    seat_count = int(input('Nhập số lượng ghế của mỗi hàng: '))

    if row_count <= 0 or seat_count <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue
    if row_count > 10 or seat_count > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        break

    print("\nSơ đồ chỗ ngồi:")

    for row in range(row_count):
        for seat in range(seat_count):
            print("*", end="")
        print()
