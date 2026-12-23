# -*- coding: utf-8 -*-
"""Thuật toán Flajolet–Martin và phép gộp ước lượng (Mục 2, 3.1).

Hàm do_dai_duoi và lớp FlajoletMartin (ĐỘ-DÀI-ĐUÔI, KHỞI-TẠO-FM, CẬP-NHẬT-FM,
ƯỚC-LƯỢNG-FM, Thuật toán 09.9) chép nguyên văn từ khối mã của Mục 2.2; các
hàm trung_binh_nhom, trung_vi, gop_uoc_luong (TRUNG-BÌNH-NHÓM, TRUNG-VỊ,
GỘP-ƯỚC-LƯỢNG, Thuật toán 09.14) chép nguyên văn từ khối mã của Mục 3.1.
Các hàm còn lại là phần thêm của gói: vết từng phần tử (Ví dụ 09.5), phân
phối đúng của R (Định lý 09.11, Mệnh đề 09.13), bản có bộ đếm, mô phỏng có
hạt giống, mẹo trung vị (Bổ đề 09.15), số đỉnh lân cận (Tình huống 09.1).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
import random
from fractions import Fraction

from bam import ham_ly_tuong
from bo_dem import BoDem, ham_dem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def do_dai_duoi(gia_tri, L):
    """ĐỘ-DÀI-ĐUÔI: số bit 0 liên tiếp ở cuối gia_tri (số nguyên L bit); bằng L khi gia_tri = 0."""
    if gia_tri == 0:
        return L
    dem = 0
    while gia_tri % 2 == 0:
        gia_tri //= 2
        dem += 1
    return dem


class FlajoletMartin:
    """FLAJOLET-MARTIN với một hàm băm h: phần tử -> số nguyên L bit."""

    def __init__(self, h, L):
        self.h, self.L = h, L
        self.khoi_tao()

    def khoi_tao(self):
        """KHỞI-TẠO-FM: R = -1 nghĩa là chưa đọc phần tử nào."""
        self.R = -1

    def cap_nhat(self, x):
        """CẬP-NHẬT-FM: băm, đo đuôi, giữ đuôi dài nhất."""
        self.R = max(self.R, do_dai_duoi(self.h(x), self.L))

    def uoc_luong(self):
        """ƯỚC-LƯỢNG-FM: 0 với dòng rỗng, ngược lại 2^R."""
        return 0 if self.R < 0 else 2 ** self.R


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.1), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def trung_binh_nhom(Y, g):
    """TRUNG-BÌNH-NHÓM: chia Y thành g nhóm liên tiếp bằng nhau, trả trung bình từng nhóm."""
    c = len(Y) // g
    return [sum(Y[i * c:(i + 1) * c]) / c for i in range(g)]


def trung_vi(Z):
    """TRUNG-VỊ: giá trị đứng giữa của Z (số phần tử lẻ) sau khi sắp tăng."""
    Z = sorted(Z)
    return Z[len(Z) // 2]


def gop_uoc_luong(Y, g):
    """GỘP-ƯỚC-LƯỢNG: trung bình trong g nhóm, rồi trung vị của g trung bình."""
    assert g % 2 == 1 and len(Y) % g == 0
    return trung_vi(trung_binh_nhom(Y, g))


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def duoi_chuoi(s):
    """Độ dài đuôi của chuỗi bit s (bit cao bên trái), qua do_dai_duoi."""
    return do_dai_duoi(int(s, 2), len(s))


def chay_fm(dong, h, L):
    """Chạy FlajoletMartin trên cả dòng; trả ước lượng 2^R (0 với dòng rỗng)."""
    fm = FlajoletMartin(h, L)
    for x in dong:
        fm.cap_nhat(x)
    return fm.uoc_luong()


def vet_fm(dong, h, L):
    """Vết của Ví dụ 09.5: mỗi hàng (r, x_r, giá trị băm, độ dài đuôi, R sau bước)."""
    fm, vet = FlajoletMartin(h, L), []
    for r, x in enumerate(dong, start=1):
        fm.cap_nhat(x)
        vet.append((r, x, format(h(x), f"0{L}b"), do_dai_duoi(h(x), L), fm.R))
    return vet


def fm_co_dem(dong, h, L):
    """Chạy FlajoletMartin với hàm băm có đếm; trả (ước lượng, bộ đếm).

    Bộ đếm ghi "phép băm" (một lần mỗi phần tử) và "bit trạng thái" = ceil(log2(L + 2)).
    """
    dem = BoDem()
    fm = FlajoletMartin(ham_dem(h, dem), L)
    for x in dong:
        fm.cap_nhat(x)
    dem["bit trạng thái"] = math.ceil(math.log2(L + 2))
    return fm.uoc_luong(), dem


def xs_R_nho_hon(l, d):
    """Pr[R < l] = (1 - 2^-l)^d của Định lý 09.11, dạng Fraction."""
    return (1 - Fraction(1, 2 ** l)) ** d


def xs_hai_phia(d, lam):
    """Xác suất đúng của Pr[2^R >= lam d] và Pr[2^R <= d/lam] theo phân phối của R (số thực).

    Trả (l1, Pr[R >= l1], l2, Pr[R < l2]) với l1 = ceil(log2(lam d)), l2 = floor(log2(d/lam)) + 1.
    """
    l1 = math.ceil(math.log2(lam * d))
    l2 = math.floor(math.log2(d / lam)) + 1
    tren = -math.expm1(d * math.log1p(-2.0 ** -l1))
    duoi = math.exp(d * math.log1p(-2.0 ** -l2))
    return l1, tren, l2, duoi


def can_hai_phia(lam):
    """Ba cận của Định lý 09.11: 1/lam, e^(-lam/2), 1 - 1/lam - e^(-lam/2)."""
    a, b = 1 / lam, math.exp(-lam / 2)
    return a, b, 1 - a - b


def phan_phoi_R_liet_ke(d, L):
    """Liệt kê mọi bộ d giá trị băm L bit của d phần tử phân biệt; trả {R: xác suất} dạng Fraction."""
    dem, tong = {}, 2 ** (L * d)
    for bo in itertools.product(range(2 ** L), repeat=d):
        R = max(do_dai_duoi(v, L) for v in bo)
        dem[R] = dem.get(R, 0) + 1
    return {R: Fraction(c, tong) for R, c in sorted(dem.items())}


def ky_vong_2R(d, L):
    """E[2^R] đúng, tính từ Pr[R >= l] = 1 - (1 - 2^-l)^d (Fraction)."""
    pp = {l: 1 - xs_R_nho_hon(l, d) for l in range(L + 2)}       # Pr[R >= l], Pr[R >= L+1] = 0
    pp[L + 1] = Fraction(0)
    return sum((pp[l] - pp[l + 1]) * 2 ** l for l in range(L + 1))


def mo_phong_fm(d, L, lam, lan, hat_giong):
    """Tần suất 2^R >= lam d và 2^R <= d/lam qua `lan` lần chọn hàm băm lý tưởng (hạt giống cố định)."""
    rng = random.Random(hat_giong)
    tren = duoi = 0
    for _ in range(lan):
        uoc = chay_fm(range(d), ham_ly_tuong(L, rng), L)
        tren += uoc >= lam * d
        duoi += uoc <= d / lam
    return tren / lan, duoi / lan


def can_meo_trung_vi(eta, g):
    """Cận (4 eta)^(g/2) của Bổ đề 09.15."""
    return (4 * eta) ** (g / 2)


def xs_trung_vi_ngoai(eta, g):
    """Xác suất đúng có ít nhất (g+1)/2 trong g biến độc lập ra ngoài, mỗi biến với xác suất eta."""
    g0 = (g + 1) // 2
    return sum(math.comb(g, i) * eta ** i * (1 - eta) ** (g - i) for i in range(g0, g + 1))


def r_lan_can(G, bam, L, u, Delta):
    """Tình huống 09.1: R(u, Delta) = max(rho(h(u)), max_{u' ~ u} R(u', Delta - 1)), tính cho mọi đỉnh."""
    R = {v: do_dai_duoi(bam(v), L) for v in G}                    # Delta = 0
    for _ in range(Delta):
        R = {v: max([R[v]] + [R[w] for w in G[v]]) for v in G}
    return R[u]


def lan_can(G, u, Delta):
    """Tập đỉnh cách u không quá Delta bước (tìm theo chiều rộng)."""
    tap, bien = {u}, {u}
    for _ in range(Delta):
        bien = {w for v in bien for w in G[v]} - tap
        tap |= bien
    return tap


if __name__ == "__main__":
    from du_lieu import DONG_15, SAU_HAM_5_BIT, ham_so

    print("Ví dụ 09.5 (h(1), L = 5): r, x_r, giá trị băm, đuôi, R")
    for hang in vet_fm(DONG_15[:5], ham_so(SAU_HAM_5_BIT[0]), 5):
        print("  ", hang)
    Y = [chay_fm(DONG_15, ham_so(b), 5) for b in SAU_HAM_5_BIT]
    print("Ví dụ 09.7: Y =", Y, "; trung bình nhóm =", trung_binh_nhom(Y, 3),
          "; ước lượng gộp =", gop_uoc_luong(Y, 3), "; trung bình thuần =", round(sum(Y) / 6, 2))
    l1, tren, l2, duoi = xs_hai_phia(1000, 4)
    print(f"Ví dụ 09.6: l1 = {l1}, Pr[R >= l1] = {tren:.3f}; l2 = {l2}, Pr[R < l2] = {duoi:.3f}; "
          f"giữa = {1 - tren - duoi:.3f}; cận = {[round(x, 3) for x in can_hai_phia(4)]}")
