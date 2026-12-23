# -*- coding: utf-8 -*-
"""Phác thảo Count-Min (Mục 3.3).

Lớp CountMin (COUNT-MIN, KHỞI-TẠO-CM, CẬP-NHẬT-CM, TRUY-VẤN-CM, Thuật toán
09.24) chép nguyên văn từ khối mã của Mục 3.3. Các hàm còn lại là phần thêm
của gói: chọn tham số theo Định lý 09.27, vết năm bước đầu (Ví dụ 09.9),
bản có bộ đếm, xác suất đúng trên họ mọi hàm (Bổ đề 09.26, Định lý 09.27),
mô phỏng có hạt giống.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
import random
from fractions import Fraction

from bam import ham_o_ngau_nhien, moi_ham
from bo_dem import BoDem, ham_dem


# ---------------------------------------------------------------------------
# Lớp của ghi chú (Mục 3.3), giữ nguyên thân
# ---------------------------------------------------------------------------

class CountMin:
    """COUNT-MIN: t hàng, mỗi hàng m ô; ham_bam[j](x) trả ô của x ở hàng j."""

    def __init__(self, ham_bam, m):
        """KHỞI-TẠO-CM: mọi ô bằng 0."""
        self.ham_bam = ham_bam
        self.A = [[0] * m for _ in ham_bam]

    def cap_nhat(self, x):
        """CẬP-NHẬT-CM: cộng 1 vào ô của x ở mỗi hàng."""
        for j, h in enumerate(self.ham_bam):
            self.A[j][h(x)] += 1

    def truy_van(self, u):
        """TRUY-VẤN-CM: cực tiểu của t ô của u."""
        return min(self.A[j][h(u)] for j, h in enumerate(self.ham_bam))


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def dinh_co(kappa, eps, delta):
    """Tham số của Định lý 09.27: m = ceil(2 kappa / eps), t = ceil(log2(1/delta)).

    Đối số số thực được đổi thành phân số gần nhất có mẫu không quá 10^6
    (Fraction.limit_denominator): 0.1, 0.01, 2/3 viết bằng số thực cho đúng 1/10, 1/100, 2/3.
    Nếu không đổi, số thực 2/3 là 0.6666666666666666, nhỏ hơn 2/3 một chút, nên
    2/eps lớn hơn 3 một chút và phép lấy trần cho 4 thay cho 3. Đối số int và
    Fraction giữ nguyên giá trị.
    """
    kappa, eps, delta = (Fraction(x).limit_denominator(10 ** 6) if isinstance(x, float) else Fraction(x)
                         for x in (kappa, eps, delta))
    m = math.ceil(2 * kappa / eps)
    t = 0
    while 2 ** t < 1 / delta:              # t nhỏ nhất với 2^t >= 1/delta
        t += 1
    return m, t


def chay_count_min(dong, ham_bam, m):
    """Chạy CountMin trên cả dòng; trả đối tượng CountMin."""
    cm = CountMin(ham_bam, m)
    for x in dong:
        cm.cap_nhat(x)
    return cm


def vet_count_min(dong, ham_bam, m):
    """Vết của Ví dụ 09.9: mỗi hàng (r, x_r, bản sao các mảng sau bước)."""
    cm, vet = CountMin(ham_bam, m), []
    for r, x in enumerate(dong, start=1):
        cm.cap_nhat(x)
        vet.append((r, x, [list(A) for A in cm.A]))
    return vet


def count_min_co_dem(dong, ham_bam, m, cac_u):
    """Chạy CountMin với hàm băm có đếm; trả (các ước lượng, bộ đếm cập nhật, bộ đếm truy vấn).

    Mỗi phép băm ở CẬP-NHẬT-CM đi kèm đúng một ô được cộng.
    """
    dem_cn, dem_tv = BoDem(), BoDem()
    cm = CountMin([ham_dem(h, dem_cn) for h in ham_bam], m)
    for x in dong:
        cm.cap_nhat(x)
    dem_cn["ô được cộng"] = dem_cn["phép băm"]
    cm.ham_bam = [ham_dem(h, dem_tv) for h in ham_bam]
    return [cm.truy_van(u) for u in cac_u], dem_cn, dem_tv


def nhieu_mot_hang(f, u, h):
    """Z_j của Bổ đề 09.25: tổng tần suất các phần tử khác u cùng ô với u dưới h (dict)."""
    return sum(fv for v, fv in f.items() if v != u and h[v] == h[u])


def ky_vong_nhieu(f, u, m):
    """E[Z_j] và Pr[Z_j >= 2r/m] đúng khi h_j rút đều từ họ mọi hàm vào {0, ..., m-1} (Fraction)."""
    r = sum(f.values())
    cac_h = list(moi_ham(f, m))
    Z = [nhieu_mot_hang(f, u, h) for h in cac_h]
    return (Fraction(sum(Z), len(Z)),
            Fraction(sum(1 for z in Z if z >= Fraction(2 * r, m)), len(Z)))


def xs_vuot(f, u, m, t, nguong):
    """Pr[min_j Z_j >= nguong] đúng khi t hàng độc lập, mỗi hàng rút đều từ họ mọi hàm (Fraction)."""
    cac_h = list(moi_ham(f, m))
    p1 = Fraction(sum(1 for h in cac_h if nhieu_mot_hang(f, u, h) >= nguong), len(cac_h))
    return p1 ** t


def xs_vuot_liet_ke(f, u, m, t, nguong):
    """Như xs_vuot nhưng liệt kê mọi bộ t hàm, chạy CountMin trên dòng có tần suất f (Fraction)."""
    dong = [v for v, fv in f.items() for _ in range(fv)]
    cac_h = list(moi_ham(f, m))
    vuot = tong = 0
    for bo in itertools.product(cac_h, repeat=t):
        cm = chay_count_min(dong, [h.__getitem__ for h in bo], m)
        vuot += cm.truy_van(u) >= f[u] + nguong
        tong += 1
    return Fraction(vuot, tong)


def mo_phong_count_min(dong, u, m, t, nguong, lan, hat_giong):
    """Tần suất ước lượng của u vượt f_u + nguong qua `lan` lần chọn t hàm (hạt giống cố định)."""
    rng = random.Random(hat_giong)
    fu = list(dong).count(u)
    vuot = 0
    for _ in range(lan):
        cm = chay_count_min(dong, [ham_o_ngau_nhien(m, rng) for _ in range(t)], m)
        vuot += cm.truy_van(u) >= fu + nguong
    return vuot / lan


if __name__ == "__main__":
    from du_lieu import DONG_15, HAM_CM

    ham = [h.__getitem__ for h in HAM_CM]
    print("Ví dụ 09.9, năm bước đầu:")
    for hang in vet_count_min(DONG_15[:5], ham, 3):
        print("  ", hang)
    cm = chay_count_min(DONG_15, ham, 3)
    print("   cuối dòng:", cm.A, "; ước lượng a, b, c, d:", [cm.truy_van(u) for u in "abcd"])
    print("Bài tập 09.4: (m, t) =", dinh_co(100, 0.1, 0.01))
