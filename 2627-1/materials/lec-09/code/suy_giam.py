# -*- coding: utf-8 -*-
"""Cửa sổ suy giảm mũ và thuật toán phần tử phổ biến (Mục 5).

Các hàm nhan_suy_giam, cong_diem, xoa_duoi_nguong, phan_tu_pho_bien
(NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG, PHẦN-TỬ-PHỔ-BIẾN, Thuật toán
09.38) chép nguyên văn từ khối mã của Mục 5. Các hàm còn lại là phần thêm
của gói: tổng có trọng số theo định nghĩa và theo truy hồi (Định nghĩa 09.36,
Mệnh đề 09.37), điểm thật của mọi phần tử, vết từng bước (Ví dụ 09.15, Bài
tập 09.6), bản có bộ đếm số điểm lớn nhất.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from bo_dem import BoDem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 5), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def nhan_suy_giam(diem, c):
    """NHÂN-SUY-GIẢM: nhân mọi điểm đang giữ với 1 - c."""
    for u in diem:
        diem[u] *= 1 - c


def cong_diem(diem, x):
    """CỘNG-ĐIỂM: cộng 1 vào điểm của x; tạo điểm 1 nếu x chưa được theo dõi."""
    diem[x] = diem.get(x, 0) + 1


def xoa_duoi_nguong(diem, theta):
    """XÓA-DƯỚI-NGƯỠNG: bỏ mọi điểm nhỏ hơn theta."""
    for u in [u for u, v in diem.items() if v < theta]:
        del diem[u]


def phan_tu_pho_bien(dong, c, theta):
    """PHẦN-TỬ-PHỔ-BIẾN: bảng điểm được giữ sau khi đọc cả dòng."""
    diem = {}
    for x in dong:
        nhan_suy_giam(diem, c)
        cong_diem(diem, x)
        xoa_duoi_nguong(diem, theta)
    return diem


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def tong_suy_giam(x, c):
    """D_r theo Định nghĩa 09.36: tổng x_{r-i} (1 - c)^i, i = 0..r-1."""
    r = len(x)
    return sum(x[r - 1 - i] * (1 - c) ** i for i in range(r))


def tong_truy_hoi(x, c):
    """D_1, ..., D_r theo truy hồi D_r = (1 - c) D_{r-1} + x_r của Mệnh đề 09.37(a)."""
    D, cac_D = 0, []
    for xr in x:
        D = (1 - c) * D + xr
        cac_D.append(D)
    return cac_D


def diem_that(dong, c):
    """D_r(u) của mọi phần tử u đã xuất hiện (Định nghĩa 09.36)."""
    return {u: tong_suy_giam([1 if x == u else 0 for x in dong], c) for u in sorted(set(dong))}


def vet_pho_bien(dong, c, theta):
    """Vết của Ví dụ 09.15: mỗi hàng (r, x_r, điểm sau nhân và cộng, phần tử bị xóa, điểm được giữ)."""
    diem, vet = {}, []
    for r, x in enumerate(dong, start=1):
        nhan_suy_giam(diem, c)
        cong_diem(diem, x)
        truoc = dict(diem)
        xoa_duoi_nguong(diem, theta)
        vet.append((r, x, truoc, sorted(set(truoc) - set(diem)), dict(diem)))
    return vet


def pho_bien_co_dem(dong, c, theta):
    """Chạy thuật toán từng bước; bộ đếm ghi "số điểm" lớn nhất sau mỗi bước, "phép nhân", "phép so"."""
    diem, dem = {}, BoDem()
    for x in dong:
        dem["phép nhân"] += len(diem)
        nhan_suy_giam(diem, c)
        cong_diem(diem, x)
        dem["phép so"] += len(diem)
        xoa_duoi_nguong(diem, theta)
        dem.ghi_lon_nhat("số điểm", len(diem))
    return diem, dem


def chuoi_diem(diem):
    """Viết bảng điểm thành chuỗi 'a:3/4, b:1' theo thứ tự chèn."""
    return ", ".join(f"{u}:{Fraction(v)}" for u, v in diem.items())


if __name__ == "__main__":
    from du_lieu import DONG_15

    nua = Fraction(1, 2)
    print("Ví dụ 09.13: phim A =", round(float(tong_suy_giam([1] * 10, Fraction(1, 10))), 2))
    print("Ví dụ 09.14:", {u: round(float(v), 3) for u, v in diem_that(DONG_15, nua).items()})
    print("Ví dụ 09.15 (c = theta = 1/2):")
    for r, x, truoc, xoa, giu in vet_pho_bien(DONG_15, nua, nua):
        print(f"   {r:2d} {x}  {chuoi_diem(truoc):28s} xóa {','.join(xoa) or '-':4s} giữ {chuoi_diem(giu)}")
    print("Khối mã của ghi chú:", phan_tu_pho_bien(DONG_15, 0.5, 0.5))
