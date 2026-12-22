# -*- coding: utf-8 -*-
"""MinHash và chữ ký theo hoán vị (Mục 4).

Ba hàm minhash (MINHASH), chu_ky_hoan_vi (CHỮ-KÝ-HOÁN-VỊ) và
uoc_luong_jaccard (ƯỚC-LƯỢNG-JACCARD) của Thuật toán 05.14 chép nguyên văn
từ khối mã của Mục 4.2. Các hàm còn lại là phần thêm của gói: bản có bộ đếm
phép kiểm tra thuộc tập, đếm trên mọi hoán vị (Định lý 05.16, Ví dụ 05.12)
và phân phối chính xác của ước lượng với n hoán vị độc lập (Mệnh đề 05.18).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
from fractions import Fraction

from bo_dem import BoDem, TapDem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def minhash(S, pi):
    """MINHASH: phần tử đầu tiên của S theo thứ tự pi (danh sách phần tử)."""
    for u in pi:                               # duyệt theo thứ tự
        if u in S:
            return u                           # phần tử đầu
    return math.inf                            # S rỗng


def chu_ky_hoan_vi(cac_tap, cac_pi):
    """CHỮ-KÝ-HOÁN-VỊ: chữ ký của mỗi tập, mỗi chữ ký dài n = len(cac_pi)."""
    return [[minhash(S, pi) for pi in cac_pi]  # ghi chữ ký
            for S in cac_tap]


def uoc_luong_jaccard(a, b):
    """ƯỚC-LƯỢNG-JACCARD: tỷ lệ tọa độ trùng của hai chữ ký cùng độ dài."""
    trung = sum(1 for x, y in zip(a, b) if x == y)   # đếm trùng
    return trung / len(a)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def chu_ky_hoan_vi_co_dem(cac_tap, cac_pi):
    """Chạy chu_ky_hoan_vi trên các TapDem; trả (chữ ký, bộ đếm phép kiểm tra thuộc tập)."""
    bo_dem = BoDem()
    chu_ky = chu_ky_hoan_vi([TapDem(S, bo_dem) for S in cac_tap], cac_pi)
    return chu_ky, bo_dem


def uoc_luong_phan_so(a, b):
    """Như uoc_luong_jaccard nhưng trả phân số, để so đúng với Jaccard."""
    return Fraction(sum(1 for x, y in zip(a, b) if x == y), len(a))


def moi_hoan_vi(U):
    """Mọi hoán vị của vũ trụ U, mỗi hoán vị là một danh sách."""
    return [list(p) for p in itertools.permutations(sorted(U))]


def dem_trung(S, T, cac_pi):
    """Số hoán vị trong cac_pi cho minhash(S, pi) == minhash(T, pi)."""
    return sum(1 for pi in cac_pi if minhash(S, pi) == minhash(T, pi))


def xac_suat_trung(S, T, U):
    """Pr[h_pi(S) = h_pi(T)] khi pi chọn đều trong |U|! hoán vị, đếm trên mọi hoán vị."""
    cac_pi = moi_hoan_vi(U)
    return Fraction(dem_trung(S, T, cac_pi), len(cac_pi))


def phan_phoi_uoc_luong(S, T, cac_pi, n):
    """Phân phối chính xác của uoc_luong_jaccard với n hoán vị độc lập, chọn đều trong cac_pi.

    Một tọa độ trùng ở dem_trung(S, T, cac_pi) trong len(cac_pi) hoán vị; số tọa
    độ trùng là tổng n biến độc lập như vậy, tính bằng tích chập từng tọa độ.
    Trả từ điển giá trị của ước lượng -> xác suất (phân số).
    """
    p = Fraction(dem_trung(S, T, cac_pi), len(cac_pi))
    so_trung = {0: Fraction(1)}                      # trước tọa độ đầu: 0 tọa độ trùng
    for _ in range(n):
        moi = {}
        for m, q in so_trung.items():
            moi[m] = moi.get(m, 0) + q * (1 - p)
            moi[m + 1] = moi.get(m + 1, 0) + q * p
        so_trung = moi
    return {Fraction(m, n): q for m, q in so_trung.items() if q}


def ky_vong_phuong_sai(phan_phoi):
    """Kỳ vọng và phương sai của một phân phối rời rạc {giá trị: xác suất}."""
    E = sum(x * p for x, p in phan_phoi.items())
    V = sum((x - E) ** 2 * p for x, p in phan_phoi.items())
    return E, V


if __name__ == "__main__":
    from du_lieu import bon_tap_dac_trung, hai_hoan_vi, PHAN_TU
    from shingle import jaccard

    cac_tap = bon_tap_dac_trung()
    chu_ky, dem = chu_ky_hoan_vi_co_dem(cac_tap, hai_hoan_vi())
    print("Ví dụ 05.11: chữ ký với hai hoán vị")
    print(f"  chu_ky_hoan_vi = {chu_ky}; {dem}")
    print(f"  uoc_luong_jaccard(S1, S4) = {uoc_luong_jaccard(chu_ky[0], chu_ky[3])}")
    print("Ví dụ 05.12: đếm trên 120 hoán vị, sáu cặp")
    cac_pi = moi_hoan_vi(PHAN_TU)
    for c1, c2 in itertools.combinations(range(4), 2):
        S, T = cac_tap[c1], cac_tap[c2]
        print(f"  S{c1 + 1}, S{c2 + 1}: trùng ở {dem_trung(S, T, cac_pi)} hoán vị, "
              f"Jaccard = {jaccard(S, T)}")
    E, V = ky_vong_phuong_sai(phan_phoi_uoc_luong(cac_tap[0], cac_tap[3], cac_pi, 2))
    print(f"S1, S4 với n = 2 hoán vị độc lập: E = {E}, Var = {V}")
