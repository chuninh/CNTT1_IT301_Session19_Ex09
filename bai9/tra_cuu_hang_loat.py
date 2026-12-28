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

    report = []
    total_queries = 0
    total_binary_steps = 0
    total_linear_steps = 0

    for query in queries:
        code = normalize(query)

        if code == "":
            report.append("(trống): bỏ qua")
            continue

        position, steps = find_code(codes, code)

        total_queries += 1
        total_binary_steps += steps

        if position is not None:
            total_linear_steps += position + 1
            report.append(
                f"{code}: vị trí {position}, {steps} bước"
            )
        else:
            total_linear_steps += len(codes)
            report.append(
                f"{code}: không có, {steps} bước"
            )

    report.append(
        f"Tổng: {total_queries} lượt, "
        f"{total_binary_steps} bước nhị phân, "
        f"{total_linear_steps} bước tuần tự"
    )

    return report
