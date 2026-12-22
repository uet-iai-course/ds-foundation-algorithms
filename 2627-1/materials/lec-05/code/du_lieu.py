# -*- coding: utf-8 -*-
"""Dữ liệu các ví dụ của ghi chú Bài 05.

Quy ước của mã: mã hàng r đếm từ 0; cột (tập) đánh chỉ số từ 0, nên cột c
của ghi chú là cột c - 1 của mã; tọa độ i của chữ ký cũng đếm từ 0.
Biểu diễn theo hàng là danh sách các cặp (r, K), K là danh sách cột có ô 1
ở hàng r (Định nghĩa 05.11).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

PHAN_TU = ["a", "b", "c", "d", "e"]          # mã hàng 0, ..., 4


def bon_tap_dac_trung():
    """Bốn tập đặc trưng của Ví dụ 05.8 (MMDS Hình 3.2): S1, S2, S3, S4."""
    return [{"a", "d"}, {"c"}, {"b", "d", "e"}, {"a", "c", "d"}]


def ma_tran_dac_trung(cac_tap, phan_tu=PHAN_TU):
    """Ma trận đặc trưng M (R x C): M[r][c] = 1 khi phần tử hàng r thuộc tập c."""
    return [[1 if u in S else 0 for S in cac_tap] for u in phan_tu]


def bieu_dien_theo_hang(M):
    """Biểu diễn theo hàng của ma trận đầy đủ M: các cặp (r, K) với K khác rỗng."""
    hang = []
    for r, dong in enumerate(M):
        K = [c for c, o in enumerate(dong) if o == 1]
        if K:
            hang.append((r, K))
    return hang


def hang_bon_tap():
    """Biểu diễn theo hàng của bốn tập: [(0, [0, 3]), (1, [2]), (2, [1, 3]), ...]."""
    return bieu_dien_theo_hang(ma_tran_dac_trung(bon_tap_dac_trung()))


def hai_hoan_vi():
    """pi_1, pi_2 của Ví dụ 05.11."""
    return [["e", "a", "b", "c", "d"], ["d", "a", "c", "e", "b"]]


def hoan_vi_thu_ba():
    """pi_3 của Bài tập 05.3."""
    return ["c", "e", "b", "a", "d"]


def ba_ham_bam_hang():
    """f_1, f_2 của Ví dụ 05.14 và f_3 của Bài tập 05.5, trên R = 5 hàng."""
    return [lambda r: (r + 1) % 5, lambda r: (3 * r + 1) % 5, lambda r: (4 * r + 2) % 5]


def tap_tam_hang():
    """Ba tập theo mã hàng trên R = 8 hàng của Ví dụ 05.17."""
    return [{4, 5, 6}, {3, 4, 5}, {2, 3, 4}]


def hang_tu_tap(cac_tap, R):
    """Biểu diễn theo hàng của các tập cho theo mã hàng 0, ..., R - 1."""
    hang = []
    for r in range(R):
        K = [c for c, S in enumerate(cac_tap) if r in S]
        if K:
            hang.append((r, K))
    return hang


def ma_tran_hinh_3_6():
    """Ma trận sáu hàng, bốn cột của MMDS Hình 3.6 (Bài 3.3.3)."""
    return [[0, 1, 0, 1],
            [0, 1, 0, 0],
            [1, 0, 0, 1],
            [0, 0, 1, 0],
            [0, 0, 1, 1],
            [1, 0, 0, 0]]


def ham_hinh_3_6():
    """Ba hàm băm hàng của MMDS Bài 3.3.3 trên R = 6 hàng."""
    return [lambda x: (2 * x + 1) % 6, lambda x: (3 * x + 2) % 6, lambda x: (5 * x + 2) % 6]


# Ví dụ 05.5 (MMDS Ví dụ 3.4)
CAU_TOUCH_DOWN = "The plane was ready for touch down"
CAU_TOUCHDOWN = "The quarterback scored a touchdown"

# Ví dụ 05.19 (MMDS Ví dụ 3.5)
CAU_TIN = ("A spokesperson for the Sudzo Corporation revealed today that studies "
           "have shown it is good for people to buy Sudzo products.")
CAU_QUANG_CAO = "Buy Sudzo."
TU_DUNG = {"a", "for", "the", "that", "have", "it", "is", "to"}
