# -*- coding: utf-8 -*-
"""Các đồ thị của ghi chú Bài 04.

Mỗi hàm trả một từ điển trang -> danh sách đích, không có đích lặp; nút cụt
có danh sách rỗng. Thứ tự khóa là thứ tự trang dùng trong các bảng của ghi
chú. Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""


def do_thi_bon_trang():
    """Đồ thị bốn trang (MMDS Hình 5.1 và Hình 5.15; Ví dụ 04.1, 04.4)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": ["A"], "D": ["B", "C"]}


def bien_the_c_cut():
    """Biến thể C cụt của Bài 03: bỏ cạnh C -> A (Ví dụ 04.6)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": [], "D": ["B", "C"]}


def do_thi_bay_trang(co_canh_c_y=True, co_canh_c_a=True):
    """Đồ thị bảy trang (Ví dụ 04.2): bốn trang và cụm Y, P1, P2.

    co_canh_c_y=False bỏ liên kết bình luận C -> Y (Ví dụ 04.9);
    co_canh_c_a=False bỏ thêm C -> A (đoạn sau Mệnh đề 04.14).
    """
    canh_c = (["A"] if co_canh_c_a else []) + (["Y"] if co_canh_c_y else [])
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": canh_c, "D": ["B", "C"],
            "Y": ["P1", "P2"], "P1": ["Y"], "P2": ["Y"]}


def do_thi_nam_trang():
    """Đồ thị năm trang của MMDS Hình 5.18 (Ví dụ 04.3, 04.13, 04.14)."""
    return {"A": ["B", "C", "D"], "B": ["A", "D"], "C": ["E"], "D": ["B", "C"], "E": []}


def hai_canh_roi():
    """Bốn trang, hai liên kết A -> B và C -> D (Ví dụ 04.15)."""
    return {"A": ["B"], "B": [], "C": ["D"], "D": []}


def khong_lien_ket(n):
    """n trang không có liên kết nào (câu hỏi tự kiểm tra Mục 6)."""
    return {i: [] for i in range(1, n + 1)}


def chuoi_co_khuyen(n):
    """Chuỗi n trang 1, ..., n của MMDS Hình 5.9: 1 -> 1, i -> i + 1 (MMDS Bài 5.5.2)."""
    G = {i: [i + 1] for i in range(1, n)}
    G[1] = [1, 2] if n >= 2 else [1]
    G[n] = [] if n >= 2 else [1]
    return G


def ma_tran_ke(G):
    """Ma trận kề L của Định nghĩa 04.23: L[i][j] = 1 khi i -> j (theo thứ tự khóa)."""
    trang = list(G)
    so = {p: k for k, p in enumerate(trang)}
    L = [[0] * len(trang) for _ in trang]
    for i, dich in G.items():
        for j in dich:
            L[so[i]][so[j]] = 1
    return L
