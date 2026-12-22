# -*- coding: utf-8 -*-
"""Dữ liệu các ví dụ của ghi chú Bài 06.

Quy ước của mã: hàng chữ ký, cột (tập hay điểm) và dải đếm từ 0, nên cột c
của ghi chú là cột c - 1 của mã. Ma trận chữ ký SIG là danh sách n hàng,
mỗi hàng C giá trị.

Hai hàm cap_nhat_hang, tinh_chu_ky (TÍNH-CHỮ-KÝ, Thuật toán 05.23) và hàm
minhash (MINHASH, Thuật toán 05.14) chép nguyên văn từ gói Bài 05, để gói
này tự chạy được.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math

PHAN_TU = ["a", "b", "c", "d", "e"]          # mã hàng 0, ..., 4


# ---------------------------------------------------------------------------
# Chép từ gói Bài 05 (quet_hang.py, minhash.py), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def cap_nhat_hang(SIG, v, K):
    """CẬP-NHẬT-HÀNG: SIG[i][c] = min(SIG[i][c], v[i]) với mọi c trong K."""
    for c in K:
        for i in range(len(v)):
            if v[i] < SIG[i][c]:               # giữ giá trị nhỏ hơn
                SIG[i][c] = v[i]


def tinh_chu_ky(hang, cac_f, C):
    """TÍNH-CHỮ-KÝ: ma trận n x C, SIG[i][c] = min f_i(r) trên các hàng r của cột c.

    hang: danh sách (r, K), K là các cột có ô 1 ở hàng r (biểu diễn theo hàng).
    cac_f: n hàm băm hàng; cột không có ô 1 nào giữ math.inf.
    """
    n = len(cac_f)
    SIG = [[math.inf] * C for _ in range(n)]   # khởi tạo +vô cực
    for r, K in hang:
        v = [f(r) for f in cac_f]              # băm hàng: một lần mỗi hàng
        cap_nhat_hang(SIG, v, K)               # giữ giá trị nhỏ hơn
    return SIG                                 # trả chữ ký


def minhash(S, pi):
    """MINHASH: phần tử đầu tiên của S theo thứ tự pi (danh sách phần tử)."""
    for u in pi:                               # duyệt theo thứ tự
        if u in S:
            return u                           # phần tử đầu
    return math.inf                            # S rỗng


# ---------------------------------------------------------------------------
# Bốn tập đặc trưng và chữ ký bốn hàng (Ví dụ 06.1, 06.4)
# ---------------------------------------------------------------------------

def bon_tap_dac_trung():
    """Bốn tập đặc trưng của Ví dụ 05.8 (MMDS Hình 3.2): S1, S2, S3, S4."""
    return [{"a", "d"}, {"c"}, {"b", "d", "e"}, {"a", "c", "d"}]


def hang_bon_tap():
    """Biểu diễn theo hàng của bốn tập: các cặp (r, K) với r là mã hàng của phần tử."""
    cac_tap = bon_tap_dac_trung()
    return [(r, [c for c, S in enumerate(cac_tap) if u in S]) for r, u in enumerate(PHAN_TU)]


def bon_ham_bam_hang():
    """f_1, f_2 của Ví dụ 05.14 và f_3, f_4 của Bài tập 05.21, trên R = 5 hàng."""
    return [lambda r: (r + 1) % 5, lambda r: (3 * r + 1) % 5,
            lambda r: (2 * r + 4) % 5, lambda r: (3 * r - 1) % 5]


def chu_ky_bon_hang():
    """Ma trận chữ ký bốn hàng của Ví dụ 06.4, tính lại bằng TÍNH-CHỮ-KÝ."""
    return tinh_chu_ky(hang_bon_tap(), bon_ham_bam_hang(), 4)


# Bốn hàng chữ ký như ghi chú in (Ví dụ 06.4)
SIG_BON_HANG = [[1, 3, 0, 1], [0, 2, 0, 0], [0, 3, 0, 0], [3, 0, 1, 0]]


# ---------------------------------------------------------------------------
# Các dữ kiện khác của ghi chú
# ---------------------------------------------------------------------------

def nam_cot_khoi_ba_hang():
    """Ba hàng đầu của chữ ký năm cột (Ví dụ 06.3, MMDS Hình 3.7), xếp theo hàng."""
    cot = [(1, 3, 0), (0, 2, 1), (0, 1, 3), (0, 2, 1), (2, 2, 1)]
    return [[z[i] for z in cot] for i in range(3)]


def hai_vec_to():
    """x, y của Ví dụ 06.2."""
    return (3, 4, 5, 6), (4, 3, 2, 1)


def ba_phap_tuyen():
    """v_1, v_2, v_3 của Ví dụ 06.15."""
    return [(1, -1, 1, 1), (-1, 1, -1, 1), (1, 1, -1, -1)]


def ba_diem():
    """w_1, w_2, w_3 của Ví dụ 06.16 (MMDS Bài 3.7.5)."""
    return [(1, 2, 3), (0, 2, 4), (4, 3, 2)]


def bang_trung_muoi_sau_ham():
    """Ví dụ 06.13: với cặp A và cặp B, bốn nhóm, mỗi nhóm bốn ô 0/1."""
    return {"A": ["1111", "0000", "1010", "0110"],
            "B": ["1100", "0011", "1010", "0101"]}
