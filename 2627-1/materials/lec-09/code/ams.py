# -*- coding: utf-8 -*-
"""Biến Alon–Matias–Szegedy (AMS) cho mômen bậc hai (Mục 3.2).

Các hàm tang_dem, mo_bien, uoc_luong_ams, ams_biet_do_dai (TĂNG-ĐẾM, MỞ-BIẾN,
ƯỚC-LƯỢNG-AMS, AMS-BIẾT-ĐỘ-DÀI, Thuật toán 09.18) chép nguyên văn từ khối mã
của Mục 3.2. Các hàm còn lại là phần thêm của gói: tần suất và mômen, số lần
xuất hiện ở hậu tố, vết các vị trí làm đổi một biến (Ví dụ 09.8), kỳ vọng và
phương sai đúng theo mọi vị trí (Định lý 09.19, Hệ quả 09.20), bản có bộ đếm,
mô phỏng có hạt giống, vị trí chọn trong r0 phần tử đầu (Tình huống 09.2).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import random
from collections import Counter
from fractions import Fraction

from bo_dem import BoDem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def tang_dem(bien, x):
    """TĂNG-ĐẾM: tăng bộ đếm của mọi biến đang giữ phần tử x."""
    for b in bien:
        if b[0] == x:
            b[1] += 1


def mo_bien(bien, i, x, vi_tri):
    """MỞ-BIẾN: mở biến (x, 1) cho mỗi vị trí đã rút bằng i."""
    for I in vi_tri:
        if I == i:
            bien.append([x, 1])


def uoc_luong_ams(bien, r):
    """ƯỚC-LƯỢNG-AMS: trả các ước lượng r(2v - 1) và trung bình của chúng."""
    X = [r * (2 * v - 1) for _, v in bien]
    return X, sum(X) / len(X)


def ams_biet_do_dai(dong, vi_tri):
    """AMS-BIẾT-ĐỘ-DÀI: vi_tri là các vị trí I_1, ..., I_s (đánh số từ 1) rút trước dòng."""
    bien = []
    for i, x in enumerate(dong, start=1):
        tang_dem(bien, x)
        mo_bien(bien, i, x, vi_tri)
    return uoc_luong_ams(bien, len(dong))


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def tan_suat(dong):
    """Tần suất f_u của mọi phần tử đã xuất hiện (Định nghĩa 09.1)."""
    return Counter(dong)


def momen(dong, p):
    """Mômen bậc p: tổng f_u^p trên các phần tử có f_u > 0 (quy ước 0^0 = 0)."""
    return sum(f ** p for f in tan_suat(dong).values())


def hau_to(dong):
    """Số lần xuất hiện ở hậu tố v_i, i = 1, ..., r (Định nghĩa 09.17)."""
    dong = list(dong)
    return [dong[i:].count(dong[i]) for i in range(len(dong))]


def vet_ams(dong, vi_tri):
    """Vết của Ví dụ 09.8: chỉ các vị trí làm đổi một biến; mỗi hàng (i, x_i, bước, các biến)."""
    bien, vet = [], []
    for i, x in enumerate(dong, start=1):
        truoc = [list(b) for b in bien]
        tang_dem(bien, x)
        if bien != truoc:
            vet.append((i, x, "tăng đếm", [tuple(b) for b in bien]))
        so_bien = len(bien)
        mo_bien(bien, i, x, vi_tri)
        if len(bien) > so_bien:
            vet.append((i, x, "mở biến", [tuple(b) for b in bien]))
    return vet


def ky_vong_ams(dong, p=2):
    """E[r(v_I^p - (v_I - 1)^p)] đúng với I đều trên {1, ..., r} (Fraction); p = 2 cho X = r(2v_I - 1)."""
    r = len(dong)
    return sum(Fraction(r * (v ** p - (v - 1) ** p), r) for v in hau_to(dong))


def phuong_sai_ams(dong):
    """Phương sai đúng của một biến X = r(2v_I - 1) (Fraction)."""
    r = len(dong)
    EX2 = sum(Fraction((r * (2 * v - 1)) ** 2, r) for v in hau_to(dong))
    return EX2 - ky_vong_ams(dong) ** 2


def ams_co_dem(dong, vi_tri):
    """Chạy ams_biet_do_dai với danh sách biến có đếm; trả (kết quả, bộ đếm).

    Bộ đếm ghi "biến mở" và "phép so" (mỗi phần tử: một phép so cho mỗi biến đang
    mở ở TĂNG-ĐẾM, một phép so cho mỗi vị trí đã rút ở MỞ-BIẾN).
    """
    dem = BoDem()

    class DanhSachBien(list):
        def __iter__(self):
            for b in list.__iter__(self):
                dem["phép so"] += 1
                yield b

        def append(self, b):
            dem["biến mở"] += 1
            list.append(self, b)

    class ViTri(list):
        def __iter__(self):
            for I in list.__iter__(self):
                dem["phép so"] += 1
                yield I

    bien, vt = DanhSachBien(), ViTri(vi_tri)
    for i, x in enumerate(dong, start=1):
        tang_dem(bien, x)
        mo_bien(bien, i, x, vt)
    return uoc_luong_ams(list(bien), len(dong)), dem


def mo_phong_ams(dong, s, lan, hat_giong):
    """Trung bình của `lan` lần chạy, mỗi lần rút s vị trí đều, độc lập (hạt giống cố định)."""
    rng = random.Random(hat_giong)
    r = len(dong)
    tong = 0.0
    for _ in range(lan):
        tong += ams_biet_do_dai(dong, [rng.randint(1, r) for _ in range(s)])[1]
    return tong / lan


def ky_vong_vi_tri_dau(dong, r0):
    """Tình huống 09.2: kỳ vọng của r(2v_I - 1) khi I đều trên {1, ..., r0} thay cho {1, ..., r}."""
    r, v = len(dong), hau_to(dong)
    return sum(Fraction(r * (2 * v[i] - 1), r0) for i in range(r0))


if __name__ == "__main__":
    from du_lieu import DONG_15

    print("Ví dụ 09.1: f =", dict(sorted(tan_suat(DONG_15).items())),
          "; F0, F1, F2, F3 =", [momen(DONG_15, p) for p in range(4)])
    print("v_i =", hau_to(DONG_15))
    print("Ví dụ 09.8:")
    for hang in vet_ams(DONG_15, [3, 8, 13]):
        print("  ", hang)
    print("   ước lượng:", ams_biet_do_dai(DONG_15, [3, 8, 13]))
    print("Định lý 09.19: E[X] =", ky_vong_ams(DONG_15), "; Var[X] =", phuong_sai_ams(DONG_15))
    print("Tình huống 09.2: E[X] với r0 = 5 =", ky_vong_vi_tri_dau(DONG_15, 5))
