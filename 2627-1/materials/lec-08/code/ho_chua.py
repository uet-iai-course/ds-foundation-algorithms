# -*- coding: utf-8 -*-
"""Lấy mẫu hồ chứa (Mục 3.2–3.4).

Các hàm nap_ho, rut_vi_tri, ho_chua (NẠP-HỒ, RÚT-VỊ-TRÍ, HỒ-CHỨA,
Thuật toán 08.16) và lớp BoSinhCoDinh chép nguyên văn từ khối mã của Mục 3.3.
Các hàm còn lại là phần thêm của gói: vết từng phần tử (Ví dụ 08.10), liệt kê
mọi dãy số rút với Fraction (Định lý 08.17, Mệnh đề 08.18, Mệnh đề 08.19), số
lần ghi kỳ vọng và hai cận (Ví dụ 08.11), bản có bộ đếm, mô phỏng có hạt giống.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
import random
from fractions import Fraction

from bo_dem import BoDem, BoSinhDem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def nap_ho(W, x):
    """NẠP-HỒ: với r <= s, ghi x_r vào ô trống kế tiếp, tức ô r."""
    W.append(x)


def rut_vi_tri(r, rng):
    """RÚT-VỊ-TRÍ: số nguyên đều trên {1, ..., r}, độc lập với các lần rút trước."""
    return rng.randint(1, r)


def ho_chua(dong, s, rng=None):
    """HỒ-CHỨA: sau r phần tử, W giữ min(r, s) phần tử đã đọc."""
    rng = rng or random.Random()
    W, r = [], 0
    for x in dong:
        r += 1
        if r <= s:
            nap_ho(W, x)
        else:
            j = rut_vi_tri(r, rng)
            if j <= s:
                W[j - 1] = x               # thay ô j
    return W


class BoSinhCoDinh:
    """Bộ sinh trả lần lượt các số cho trước, để chạy lại một vết chạy tay."""
    def __init__(self, so):
        self.so = list(so)

    def randint(self, thap, cao):
        return self.so.pop(0)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def vet_ho_chua(dong, s, cac_j):
    """Vết của Ví dụ 08.10: mỗi hàng (r, x_r, j hoặc None, bước, W sau bước)."""
    rng = BoSinhCoDinh(cac_j)
    W, r, vet = [], 0, []
    for x in dong:
        r += 1
        if r <= s:
            nap_ho(W, x)
            vet.append((r, x, None, f"nạp hồ, ô {r}", list(W)))
        else:
            j = rut_vi_tri(r, rng)
            if j <= s:
                W[j - 1] = x
                vet.append((r, x, j, f"thay ô {j}", list(W)))
            else:
                vet.append((r, x, j, "bỏ", list(W)))
    return vet


def liet_ke_ho_chua(s, r):
    """Liệt kê mọi dãy số rút j_{s+1}, ..., j_r (mỗi j_i đều trên {1..i}), chạy ho_chua trên vị trí 1..r.

    Trả (số kết cục, phân phối của tập vị trí trong hồ, kỳ vọng số lần ghi), dạng Fraction.
    """
    vi_tri = list(range(1, r + 1))
    phan_phoi, tong_ghi, so_ket_cuc = {}, Fraction(0), 0
    cac_mien = [range(1, i + 1) for i in range(s + 1, r + 1)]
    for day_j in itertools.product(*cac_mien):
        W = ho_chua(vi_tri, s, BoSinhCoDinh(day_j))
        A = frozenset(W)
        phan_phoi[A] = phan_phoi.get(A, 0) + 1
        tong_ghi += s + sum(1 for j in day_j if j <= s)
        so_ket_cuc += 1
    return (so_ket_cuc, {A: Fraction(c, so_ket_cuc) for A, c in phan_phoi.items()},
            tong_ghi / so_ket_cuc)


def so_lan_ghi_ky_vong(s, r):
    """Mệnh đề 08.19: s + sum_{i=s+1}^{r} s/i (số thực)."""
    return s + s * math.fsum(1 / i for i in range(s + 1, r + 1))


def can_so_lan_ghi(s, r):
    """Hai cận của Mệnh đề 08.19: s(1 + ln((r+1)/(s+1))) và s(1 + ln(r/s))."""
    return s * (1 + math.log((r + 1) / (s + 1))), s * (1 + math.log(r / s))


def ho_chua_co_dem(dong, s, rng):
    """Chạy ho_chua với bộ sinh có đếm; phép ghi = s nạp hồ + số lần j <= s."""
    dem = BoDem()

    class BoSinhGhi(BoSinhDem):
        def randint(self, thap, cao):
            j = super().randint(thap, cao)
            if j <= s:
                self.bo_dem["phép ghi"] += 1
            return j

    W = ho_chua(dong, s, BoSinhGhi(rng, dem))
    dem["phép ghi"] += min(len(dong), s)
    return W, dem


def mo_phong_co_mat(s, r, lan, hat_giong):
    """Tần suất có mặt của mỗi vị trí 1..r sau `lan` lần chạy ho_chua với hạt giống cố định."""
    rng = random.Random(hat_giong)
    dem = [0] * (r + 1)
    for _ in range(lan):
        for i in ho_chua(range(1, r + 1), s, rng):
            dem[i] += 1
    return [c / lan for c in dem[1:]]


if __name__ == "__main__":
    from du_lieu import dong_bay_phan_tu

    print("Ví dụ 08.10:")
    for hang in vet_ho_chua(dong_bay_phan_tu()[:5], 2, [2, 4, 1]):
        print("  ", hang)
    so, pp, ghi = liet_ke_ho_chua(2, 5)
    print(f"s = 2, r = 5: {so} kết cục; Pr[x_5 trong W] =",
          sum(p for A, p in pp.items() if 5 in A), "; số lần ghi kỳ vọng =", ghi)
    print("Ví dụ 08.11: số lần ghi kỳ vọng =", round(so_lan_ghi_ky_vong(100, 10 ** 6), 2),
          "; hai cận =", [round(c, 2) for c in can_so_lan_ghi(100, 10 ** 6)])
