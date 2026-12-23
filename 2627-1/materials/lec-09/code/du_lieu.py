# -*- coding: utf-8 -*-
"""Dữ liệu nhỏ của các ví dụ trong ghi chú Bài 09.

- DONG_15: dòng mười lăm phần tử a, b, c, b, d, a, c, d, a, b, d, c, a, a, b
  (Ví dụ 09.1, MMDS Ví dụ 4.7), dùng lại ở mọi mục;
- SAU_HAM_5_BIT: sáu hàm băm 5 bit h(1), ..., h(6) trên a, b, c, d
  (Ví dụ 09.4, 09.7), viết dạng chuỗi bit, bit cao bên trái;
- HAM_CM: hai hàm băm của bảng Count-Min 2 x 3 (Ví dụ 09.9);
- BIT_25, THUNG_VI_DU_09_10: hai mươi lăm bit cuối và sáu thùng (cỡ, r - mốc
  phải) của Ví dụ 09.10 (MMDS Hình 4.2);
- THUNG_BAI_TAP_09_5: bốn thùng của Bài tập 09.5;
- CANH_BAY_DINH, BAM_BAY_DINH: đồ thị bảy đỉnh và giá trị băm 5 bit của
  Tình huống 09.1;
- CHIN_UOC_LUONG: chín ước lượng của Bài tập 09.3.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

DONG_15 = "abcbdacdabdcaab"

SAU_HAM_5_BIT = [
    {"a": "10110", "b": "01011", "c": "11100", "d": "00111"},   # h(1)
    {"a": "01101", "b": "10100", "c": "00111", "d": "11010"},   # h(2)
    {"a": "11001", "b": "00110", "c": "01011", "d": "10101"},   # h(3)
    {"a": "00011", "b": "11000", "c": "10101", "d": "01110"},   # h(4)
    {"a": "10001", "b": "01010", "c": "10000", "d": "01111"},   # h(5)
    {"a": "01001", "b": "10111", "c": "11010", "d": "01100"},   # h(6)
]

HAM_CM = [{"a": 0, "b": 1, "c": 2, "d": 0},                    # h_1
          {"a": 1, "b": 2, "c": 1, "d": 0}]                    # h_2

BIT_25 = "1011011000101110110010110"          # vị trí r - 24, ..., r, từ cũ sang mới
THUNG_VI_DU_09_10 = [(8, 22), (4, 14), (4, 8), (2, 4), (1, 2), (1, 1)]   # (cỡ, r - mốc phải)
THUNG_BAI_TAP_09_5 = [(4, 9), (2, 6), (2, 3), (1, 1)]

CANH_BAY_DINH = ["AB", "AC", "BC", "BD", "DE", "DF", "DG", "EF", "FG"]
BAM_BAY_DINH = {"A": "00110", "B": "00111", "C": "01000", "D": "01001",
                "E": "01010", "F": "01011", "G": "01100"}

CHIN_UOC_LUONG = [2, 4, 4, 8, 4, 64, 4, 2, 8]


def ham_so(bang):
    """Đổi bảng chuỗi bit thành hàm phần tử -> số nguyên, như h1.__getitem__ của ghi chú."""
    so = {u: int(s, 2) for u, s in bang.items()}
    return so.__getitem__


def ke(canh):
    """Danh sách kề của đồ thị vô hướng cho bởi các cạnh hai chữ cái."""
    G = {}
    for c in canh:
        u, v = c[0], c[1]
        G.setdefault(u, []).append(v)
        G.setdefault(v, []).append(u)
    return G


def trang_thai_dgim(thung, r):
    """Đổi các thùng (cỡ, r - mốc) thành danh sách [cỡ, mốc phải] của lớp DGIM tại vị trí r."""
    return [[c, r - o] for c, o in thung]
