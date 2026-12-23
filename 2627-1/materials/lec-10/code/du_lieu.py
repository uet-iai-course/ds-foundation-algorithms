# -*- coding: utf-8 -*-
"""Dữ liệu nhỏ của các ví dụ trong ghi chú Bài 10.

- SO_DEM_AE, THU_TU_AE: thông điệp A-E (n = 39, Ví dụ 10.1, 10.4, 10.8) và
  danh sách đánh số lá E, D, C, B, A của Ví dụ 10.8;
- MA_VI_DU_10_3, MA_SHANNON_FANO: mã Huffman và mã Shannon-Fano của A-E;
- MA_ABCD: mã a = 1, b = 01, c = 101, d = 011 không giải mã duy nhất (Mục 1.1);
- cay_vi_du_10_11(): cây của Ví dụ 10.11 theo vị trí #1, ..., #9;
- cay_vi_du_10_14(): cây A1, B2, C2, D3 của Ví dụ 10.14;
- P_BILL_GATES, F_BILL_GATES: mô hình tĩnh mười ký hiệu (Ví dụ 10.16, NG tr. 97),
  khoảng trắng viết " ";
- P_BAY_A, F_BAY_A: mô hình A 0,9, EOS 0,1 (Ví dụ 10.5, 10.17);
- G_CBB, F_CBB, N_CBB: mô hình nguyên a 1, b 2, c 7 của Ví dụ 10.20;
- mo_hinh_nguyen(f): số đếm tích lũy G(s) và N từ bảng số đếm.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from huffman_thich_nghi import Cay

SO_DEM_AE = {"A": 15, "B": 7, "C": 6, "D": 6, "E": 5}
THU_TU_AE = list("EDCBA")
MA_VI_DU_10_3 = {"A": "0", "B": "100", "C": "101", "D": "110", "E": "111"}
MA_SHANNON_FANO = {"A": "00", "B": "01", "C": "10", "D": "110", "E": "111"}
MA_ABCD = {"a": "1", "b": "01", "c": "101", "d": "011"}


def cay_vi_du_10_11():
    """#1 A, #2 B, #3 C, #4 D, #5 (A, B), #6 (C, D), #7 (#5, #6), #8 E, #9 gốc."""
    return Cay([1, 2, 2, 2, 3, 4, 7, 10, 17], list("ABCD") + [None] * 3 + ["E", None],
               [None] * 4 + [(0, 1), (2, 3), (4, 5), None, (6, 7)])


def cay_vi_du_10_14():
    """A1, B2, C2, D3, (A, B)3, (C, D)5, gốc 8; bỏ qua ESCAPE và EOS."""
    return Cay([1, 2, 2, 3, 3, 5, 8], list("ABCD") + [None] * 3,
               [None] * 4 + [(0, 1), (2, 3), (4, 5)])


def mo_hinh_so_thuc(p):
    """Từ điển xác suất p (theo thứ tự ký hiệu) -> (p, F) với F(s) = tổng p trước s."""
    F, tong = {}, Fraction(0)
    for s in p:
        F[s] = tong
        tong += p[s]
    assert tong == 1
    return p, F


def mo_hinh_nguyen(f):
    """Bảng số đếm f (theo thứ tự ký hiệu) -> (G, N) với G(s) = tổng f trước s."""
    G, N = {}, 0
    for s in f:
        G[s] = N
        N += f[s]
    return G, N


P_BILL_GATES, F_BILL_GATES = mo_hinh_so_thuc(
    {s: Fraction(2 if s == "L" else 1, 10) for s in " ABEGILST"})
BILL_GATES = "BILL GATES"

P_BAY_A, F_BAY_A = mo_hinh_so_thuc({"A": Fraction(9, 10), "EOS": Fraction(1, 10)})
BAY_A_EOS = ["A"] * 7 + ["EOS"]

F_CBB = {"a": 1, "b": 2, "c": 7}
G_CBB, N_CBB = mo_hinh_nguyen(F_CBB)
