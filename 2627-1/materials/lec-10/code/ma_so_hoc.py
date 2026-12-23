# -*- coding: utf-8 -*-
"""Mã số học với số thực chính xác (Mục 4).

Các hàm THU-HẸP, CHỌN-ĐIỂM, MÃ-HÓA-SỐ-HỌC, TÌM-KÝ-HIỆU, GIẢI-MÃ-SỐ-HỌC
(Thuật toán 10.32) chép nguyên văn từ khối mã của Mục 4.2; mọi số là
Fraction. Các hàm còn lại là phần thêm của gói: khoảng chuỗi sau từng ký hiệu
(Ví dụ 10.16, 10.17), lượng tin, các giá trị zeta của bộ giải mã, bộ giải mã
dừng sau n ký hiệu, chuỗi bit ngắn nhất có khoảng mã nằm trong khoảng chuỗi.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
from fractions import Fraction

from huffman import khoang_ma


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.2), giữ nguyên thân
# ---------------------------------------------------------------------------

def thu_hep(a, w, s, p, F):
    """THU-HẸP: [a; a + w) thành khoảng con của ký hiệu s."""
    return a + w * F[s], w * p[s]

def chon_diem(a, w):
    """CHỌN-ĐIỂM: lambda = ceil(-log2 w) + 1 bit đầu của trung điểm a + w/2."""
    L = 0
    while Fraction(1, 2 ** L) > w:             # L = ceil(-log2 w)
        L += 1
    lam = L + 1
    return format(int((a + w / 2) * 2 ** lam), f"0{lam}b")

def ma_hoa_so_hoc(x, p, F):
    a, w = Fraction(0), Fraction(1)
    for s in x:
        a, w = thu_hep(a, w, s, p, F)          # thu hẹp
    return chon_diem(a, w)

def tim_ky_hieu(zeta, p, F):
    """TÌM-KÝ-HIỆU: ký hiệu s có F(s) <= zeta < F(s) + p(s); quét, O(k)."""
    for s in F:
        if F[s] <= zeta < F[s] + p[s]:
            return s

def giai_ma_so_hoc(bit, p, F):
    zeta, x = Fraction(int(bit, 2), 2 ** len(bit)), []
    while not x or x[-1] != "EOS":
        s = tim_ky_hieu(zeta, p, F)            # tìm ký hiệu
        x.append(s)
        zeta = (zeta - F[s]) / p[s]            # đưa về [0; 1)
    return x


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def vet_khoang(x, p, F):
    """Danh sách (a_t, w_t) với t = 1, ..., n (Định nghĩa 10.30)."""
    a, w, hang = Fraction(0), Fraction(1), []
    for s in x:
        a, w = thu_hep(a, w, s, p, F)
        hang.append((a, w))
    return hang


def khoang_chuoi(x, p, F):
    """Khoảng chuỗi cuối [a_n; a_n + w_n) dạng (a_n, w_n)."""
    return vet_khoang(x, p, F)[-1] if x else (Fraction(0), Fraction(1))


def luong_tin(x, p):
    """I(x) = tổng -log2 p_{x_t} cho mô hình tĩnh."""
    return sum(-math.log2(p[s]) for s in x)


def so_bit_chon_diem(w):
    """lambda = ceil(-log2 w) + 1, tính đúng trên Fraction."""
    L = 0
    while Fraction(1, 2 ** L) > w:
        L += 1
    return L + 1


def vet_giai_ma(bit, p, F):
    """Các cặp (zeta, ký hiệu) mà GIẢI-MÃ-SỐ-HỌC đi qua."""
    zeta, hang = Fraction(int(bit, 2), 2 ** len(bit)), []
    while not hang or hang[-1][1] != "EOS":
        s = tim_ky_hieu(zeta, p, F)
        hang.append((zeta, s))
        zeta = (zeta - F[s]) / p[s]
    return hang


def giai_ma_n(zeta, p, F, n):
    """Giải mã đúng n ký hiệu từ số zeta (độ dài truyền kèm); trả ký hiệu và các zeta."""
    x, cac_zeta = [], []
    for _ in range(n):
        cac_zeta.append(zeta)
        s = tim_ky_hieu(zeta, p, F)
        x.append(s)
        zeta = (zeta - F[s]) / p[s]
    return x, cac_zeta + [zeta]


def nam_trong(u, a, w):
    """Khoảng mã J(u) nằm trong [a; a + w)."""
    dau, cuoi = khoang_ma(u)
    return a <= dau and cuoi <= a + w


def chuoi_ngan_nhat(a, w):
    """Chuỗi bit ngắn nhất (nhỏ nhất theo giá trị) có khoảng mã nằm trong [a; a + w)."""
    l = 0
    while True:
        l += 1
        j = math.ceil(a * 2 ** l)                  # điểm lưới đầu tiên không nhỏ hơn a
        if Fraction(j + 1, 2 ** l) <= a + w:
            return format(j, f"0{l}b")


if __name__ == "__main__":
    from du_lieu import BAY_A_EOS, BILL_GATES, F_BAY_A, F_BILL_GATES, P_BAY_A, P_BILL_GATES
    for t, (a, w) in enumerate(vet_khoang(BILL_GATES, P_BILL_GATES, F_BILL_GATES), 1):
        print(f"Ví dụ 10.16, t = {t:2d}: a = {float(a):.10f}, w = {float(w):.0e}")
    print("Ví dụ 10.16: I(x) = %.2f bit" % luong_tin(BILL_GATES, P_BILL_GATES))
    a, w = khoang_chuoi(BAY_A_EOS, P_BAY_A, F_BAY_A)
    bit = ma_hoa_so_hoc(BAY_A_EOS, P_BAY_A, F_BAY_A)
    print("Ví dụ 10.17: a8 = %s, w8 = %s, I = %.3f, chuỗi %s" % (float(a), float(w),
                                                                  luong_tin(BAY_A_EOS, P_BAY_A), bit))
    print("Ví dụ 10.17, giải mã:", [(round(float(z), 6), s) for z, s in vet_giai_ma(bit, P_BAY_A, F_BAY_A)])
    print("Ví dụ 10.18: chuỗi ngắn nhất", chuoi_ngan_nhat(a, w))
