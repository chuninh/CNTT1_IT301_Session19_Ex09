"""Tra cứu hàng loạt mã vận đơn GHN bằng tìm kiếm nhị phân."""


def normalize(code):
    """Chuẩn hóa mã: bỏ khoảng trắng hai đầu và chuyển thành chữ hoa."""
    return code.strip().upper()


def is_strictly_sorted(codes):
    """Kiểm tra codes tăng dần nghiêm ngặt, không có mã trùng."""
    # Chỉ cần duyệt một lần; phần tử trước phải nhỏ hơn phần tử sau.
    for i in range(1, len(codes)):
        if codes[i - 1] >= codes[i]:
            return False
    return True


def find_code(codes, code):
    """Tìm code bằng tìm kiếm nhị phân, trả về (vị trí, số lần xét codes[mid])."""
    left = 0
    right = len(codes) - 1
    steps = 0

    while left <= right:
        mid = (left + right) // 2

        # Mỗi lần đọc và so sánh codes[mid] được tính là một bước.
        steps += 1
        if codes[mid] == code:
            return mid, steps
        if codes[mid] < code:
            left = mid + 1
        else:
            right = mid - 1

    return None, steps


def lookup_report(codes, queries):
    """Tra nhiều mã và trả về danh sách các dòng báo cáo."""
    if not is_strictly_sorted(codes):
        return ["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]
