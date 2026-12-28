"""Năm kiểm thử cho bài tra cứu hàng loạt mã vận đơn GHN."""

from tra_cuu_hang_loat import is_strictly_sorted, find_code, lookup_report


def test_kiem_tra_tang_ngat_va_ma_trung():
    assert is_strictly_sorted([]) is True
    assert is_strictly_sorted(["GH10021"]) is True
    assert is_strictly_sorted(["GH10021", "GH10035"]) is True
    assert is_strictly_sorted(["GH10035", "GH10021"]) is False
    assert is_strictly_sorted(["GH10021", "GH10021"]) is False


def test_tim_nhi_phan_va_dem_buoc():
    codes = ["GH10021", "GH10035", "GH10047", "GH10088",
             "GH10120", "GH10150", "GH10200", "GH10230"]
    assert find_code(codes, "GH10088") == (3, 1)
    assert find_code(codes, "GH10021") == (0, 3)
    assert find_code(codes, "GH10230") == (7, 4)
    assert find_code(codes, "GH10100") == (None, 3)


def test_chuan_hoa_va_bao_cao_mau():
    codes = ["GH10021", "GH10035", "GH10047", "GH10088",
             "GH10120", "GH10150", "GH10200", "GH10230"]
    queries = ["GH10088", " gh10021 ", "GH10230", "GH10100", "   "]
    assert lookup_report(codes, queries) == [
        "GH10088: vị trí 3, 1 bước",
        "GH10021: vị trí 0, 3 bước",
        "GH10230: vị trí 7, 4 bước",
        "GH10100: không có, 3 bước",
        "(trống): bỏ qua",
        "Tổng: 4 lượt, 11 bước nhị phân, 21 bước tuần tự",
    ]


def test_danh_sach_khong_tang_ngat_hoac_trung():
    message = ["Danh sách mã chưa xếp tăng dần hoặc có mã trùng"]
    assert lookup_report(["GH10047", "GH10021"], ["GH10021"]) == message
    assert lookup_report(["GH10021", "GH10021"], ["GH10021"]) == message


def test_danh_sach_ma_rong_va_danh_sach_tra_rong():
    assert lookup_report([], ["GH10021"]) == [
        "GH10021: không có, 0 bước",
        "Tổng: 1 lượt, 0 bước nhị phân, 0 bước tuần tự",
    ]
    assert lookup_report(["GH10021"], []) == [
        "Tổng: 0 lượt, 0 bước nhị phân, 0 bước tuần tự"
    ]
