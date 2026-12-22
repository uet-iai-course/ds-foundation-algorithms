# -*- coding: utf-8 -*-
"""Các đồ thị web của ghi chú Bài 03.

Mỗi hàm trả một từ điển trang -> danh sách đích, không có đích lặp; nút cụt
có danh sách rỗng. Thứ tự khóa là thứ tự trang dùng trong các bảng của ghi
chú. Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""


def do_thi_bon_trang():
    """Đồ thị bốn trang (Ví dụ 03.1; MMDS Hình 5.1)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": ["A"], "D": ["B", "C"]}


def bien_the_c_cut():
    """Biến thể C cụt: bỏ cạnh C -> A (MMDS Hình 5.3)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": [], "D": ["B", "C"]}


def bien_the_bay_c():
    """Biến thể bẫy C: thay cạnh C -> A bằng C -> C (MMDS Hình 5.6)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": ["C"], "D": ["B", "C"]}


def do_thi_duong_ba_trang():
    """Đồ thị đường ba trang A <-> B <-> C (Ví dụ 03.7)."""
    return {"A": ["B"], "B": ["A", "C"], "C": ["B"]}


def hinh_5_4():
    """Hai mức nút cụt (Ví dụ 03.17; MMDS Hình 5.4)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": ["E"], "D": ["B", "C"], "E": []}


def hinh_5_7():
    """Đồ thị ba trang a, b, c của MMDS Hình 5.7 (bài 5.1.1, 5.1.2)."""
    return {"a": ["a", "b", "c"], "b": ["a", "c"], "c": ["b", "c"]}


def nhom_va_dich_chung(N):
    """Nhóm N trang liên kết đôi một và trang X là đích chung (Bài tập 03.2; MMDS Hình 5.8)."""
    nhom = [f"p{k}" for k in range(1, N + 1)]
    G = {p: [q for q in nhom if q != p] + ["X"] for p in nhom}
    G["X"] = []
    return G


def chuoi(n):
    """Chuỗi n trang 1, ..., n của MMDS Hình 5.9 (Bài tập 03.4, 03.5)."""
    G = {i: [i + 1] for i in range(1, n)}
    G[1] = [1, 2] if n >= 2 else [1]
    G[n] = [] if n >= 2 else [1]
    return G


def toan_nut_cut(n):
    """n trang, không trang nào có liên kết ra (trường hợp biên của Thuật toán 03.12)."""
    return {i: [] for i in range(1, n + 1)}
