# -*- coding: utf-8 -*-
"""Xác suất dương giả, số hàm băm và định cỡ bộ lọc Bloom (Mục 4.4, Mục 5).

Các hàm p_xap_xi, chon_k, dinh_co_bloom (p(k), CHỌN-K, ĐỊNH-CỠ-BLOOM,
Hệ quả 08.29, Thuật toán 08.32) chép nguyên văn từ khối mã của Mục 5.3. Các
hàm còn lại là phần thêm của gói cho Bổ đề 08.26 và Mệnh đề 08.27:
- mat_do_q: q = 1 - (1 - 1/n)^{km};
- can_tren: (1 - e^{-km/(n-1)})^k + k / (2 sqrt n), phần (c);
- p_fp_chinh_xac: p_FP = E[(X/n)^k] bằng quy hoạch động trên số bit 1 X sau
  từng phi tiêu, số đúng dạng Fraction, phần (a);
- p_fp_liet_ke: liệt kê mọi kết cục của phi tiêu và của k vị trí truy vấn,
  để đối chiếu quy hoạch động trên mảng rất nhỏ;
- p_fp_mo_phong: mô phỏng có hạt giống: xây bộ lọc với giá trị băm ngẫu nhiên
  rồi thử một khóa ngoài S.
Các số rất gần 0 hoặc 1 dùng math.log1p và math.expm1 để không mất chữ số.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
import random
from fractions import Fraction


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 5.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def p_xap_xi(k, beta):
    """p(k) = (1 - e^{-k/beta})^k, với beta = n/m bit mỗi khóa."""
    return (1 - math.exp(-k / beta)) ** k


def chon_k(beta):
    """CHỌN-K: số hàm băm nguyên tốt nhất, so floor(k*) với ceil(k*) (Hệ quả 08.29)."""
    k_sao = beta * math.log(2)
    if k_sao < 1:
        return 1
    ung_vien = {math.floor(k_sao), math.ceil(k_sao)}
    return min(ung_vien, key=lambda k: p_xap_xi(k, beta))


def dinh_co_bloom(m, p0):
    """ĐỊNH-CỠ-BLOOM: beta nguyên nhỏ nhất và k để p(k) <= p0; trả (n, k) với n = beta * m."""
    beta = math.ceil(math.log(1 / p0) / math.log(2) ** 2)   # làm tròn lên beta*
    while True:
        k = chon_k(beta)
        if p_xap_xi(k, beta) <= p0:                         # kiểm lại
            return beta * m, k
        beta += 1


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def p_mu(k, n, m):
    """p(k) = (1 - e^{-km/n})^k tính bằng expm1, cho n, m rất lớn."""
    return (-math.expm1(-k * m / n)) ** k


def mat_do_q(n, m, k):
    """Bổ đề 08.26: q = 1 - (1 - 1/n)^{km}."""
    return -math.expm1(k * m * math.log1p(-1 / n))


def can_tren(n, m, k):
    """Mệnh đề 08.27(c): (1 - e^{-km/(n-1)})^k + k / (2 sqrt n)."""
    return (-math.expm1(-k * m / (n - 1))) ** k + k / (2 * math.sqrt(n))


def p_fp_chinh_xac(n, m, k):
    """Mệnh đề 08.27(a): E[(X/n)^k] với X là số bit 1 sau km phi tiêu đều, độc lập (Fraction)."""
    pp = {0: Fraction(1)}                          # phân phối của X sau 0 phi tiêu
    for _ in range(k * m):
        moi = {}
        for x, xs in pp.items():
            moi[x] = moi.get(x, 0) + xs * Fraction(x, n)              # trúng bit đã bằng 1
            if x < n:
                moi[x + 1] = moi.get(x + 1, 0) + xs * Fraction(n - x, n)   # trúng bit 0
        pp = moi
    return sum(xs * Fraction(x, n) ** k for x, xs in pp.items())


def p_fp_liet_ke(n, m, k):
    """Như p_fp_chinh_xac nhưng liệt kê mọi n^{km} kết cục phi tiêu và n^k vị trí truy vấn."""
    tong = 0
    for phi_tieu in itertools.product(range(n), repeat=k * m):
        mot = set(phi_tieu)
        tong += sum(all(c in mot for c in truy_van)
                    for truy_van in itertools.product(range(n), repeat=k))
    return Fraction(tong, n ** (k * m + k))


def p_fp_mo_phong(n, m, k, lan, hat_giong):
    """Tần suất dương giả: mỗi lần xây mảng với km giá trị băm ngẫu nhiên, thử một khóa ngoài S."""
    rng = random.Random(hat_giong)
    lot = 0
    for _ in range(lan):
        B = [0] * n
        for _ in range(k * m):
            B[rng.randrange(n)] = 1
        lot += all(B[rng.randrange(n)] for _ in range(k))
    return lot / lan


def cap_hai_bit(n, t):
    """Pr[B[c] = B[c'] = 1] với c khác c', sau t phi tiêu (bao hàm–loại trừ)."""
    return 1 - 2 * (1 - Fraction(1, n)) ** t + (1 - Fraction(2, n)) ** t


def beta_sao(p0):
    """Mệnh đề 08.31: beta* = ln(1/p0) / (ln 2)^2."""
    return math.log(1 / p0) / math.log(2) ** 2


if __name__ == "__main__":
    print("Bảng p(k) với beta = 8:", {k: round(p_xap_xi(k, 8), 4) for k in (1, 2, 3, 4, 5, 6, 7, 10)})
    print("chon_k(8) =", chon_k(8), "; dinh_co_bloom(10**9, 0.01) =", dinh_co_bloom(10 ** 9, 0.01))
    print("Ví dụ 08.16: p(2) =", round(p_xap_xi(2, 11 / 3), 4), "; q^2 =", round(mat_do_q(11, 3, 2) ** 2, 4),
          "; p_FP =", round(float(p_fp_chinh_xac(11, 3, 2)), 4))
    n, m = 8 * 10 ** 9, 10 ** 9
    print("Tình huống 08.2: k = 6:", round(mat_do_q(n, m, 6) ** 6, 6), "<= p_FP <=", round(can_tren(n, m, 6), 6))
