# -*- coding: utf-8 -*-
"""Nhân hai ma trận bằng MapReduce (Mục 6, Mục 7).

Các hàm map_nhan_ban, reduce_tich_vo_huong, ban_ghi_hai_ma_tran,
nhan_ma_tran_mot_cong_viec (Thuật toán 02.34), map_theo_nhom, reduce_khoi,
ve_ma_tran, nhan_ma_tran_theo_nhom (Thuật toán 02.37), map_khoi_vuong,
reduce_tong_bo_phan, nhan_ma_tran_hai_cong_viec (Thuật toán 02.40) trùng tên
và trùng thân với các khối mã của ghi chú. Các hàm do_… chạy cùng các bước và
đếm I, H, q, tỷ lệ nhân bản (Mệnh đề 02.36, 02.38, 02.41). Chạy tệp in kết quả
của Ví dụ 02.14, 02.15, 02.16 và bảng H tại N = 4.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from collections import defaultdict

from mapreduce_mo_phong import (cong_viec_co_bo_dem, cong_viec_mapreduce,
                                h_mac_dinh)
from dem_tu import reduce_cong


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 6.2 và Mục 7), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def map_nhan_ban(N):
    """MAP-NHÂN-BẢN: phát mỗi phần tử tới N ô của AB mà nó góp vào."""
    def map_fn(khoa, ban_ghi):
        ten, x, y, gia_tri = ban_ghi
        if ten == "A":                                  # a_ij: x = i, y = j
            return [((x, k), ("A", y, gia_tri)) for k in range(1, N + 1)]
        return [((i, y), ("B", x, gia_tri)) for i in range(1, N + 1)]
    return map_fn


def reduce_tich_vo_huong(khoa, L):
    """REDUCE-TÍCH-VÔ-HƯỚNG: ghép a_ij với b_jk cùng j, cộng các tích."""
    a, b = {}, {}
    for ten, j, gia_tri in L:
        if ten == "A":
            a[j] = gia_tri
        else:
            b[j] = gia_tri
    return [(khoa, sum(a[j] * b[j] for j in a if j in b))]


def ban_ghi_hai_ma_tran(A, B):
    """Dãy cặp đầu vào: mọi phần tử của A rồi của B, chỉ số từ 1."""
    N = len(A)
    X = [(("A", i + 1, j + 1), ("A", i + 1, j + 1, A[i][j]))
         for i in range(N) for j in range(N)]
    X += [(("B", j + 1, k + 1), ("B", j + 1, k + 1, B[j][k]))
          for j in range(N) for k in range(N)]
    return X


def nhan_ma_tran_mot_cong_viec(A, B, m=2, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC: khóa là ô (i, k), không có Combine."""
    N = len(A)
    Y = cong_viec_mapreduce(ban_ghi_hai_ma_tran(A, B), map_nhan_ban(N),
                            reduce_tich_vo_huong, m, r, h)
    return ve_ma_tran(Y, N)


def map_theo_nhom(N, g):
    """MAP-THEO-NHÓM: phát mỗi phần tử tới g reducer (nhóm hàng, nhóm cột)."""
    nhom = lambda i: (i * g + N - 1) // N
    def map_fn(khoa, ban_ghi):
        ten, x, y, gia_tri = ban_ghi
        if ten == "A":                                  # a_ij: x = i, y = j
            return [((nhom(x), nh_cot), ban_ghi) for nh_cot in range(1, g + 1)]
        return [((nh_hang, nhom(y)), ban_ghi) for nh_hang in range(1, g + 1)]
    return map_fn


def reduce_khoi(khoa, L):
    """REDUCE-KHỐI: gọi REDUCE-TÍCH-VÔ-HƯỚNG cho mỗi ô (i, k) của khối."""
    hang = defaultdict(list)                            # i -> [("A", j, a_ij)]
    cot = defaultdict(list)                             # k -> [("B", j, b_jk)]
    for ten, x, y, gia_tri in L:
        if ten == "A":
            hang[x].append(("A", y, gia_tri))
        else:
            cot[y].append(("B", x, gia_tri))
    Y = []
    for i in sorted(hang):
        for k in sorted(cot):
            Y.extend(reduce_tich_vo_huong((i, k), hang[i] + cot[k]))
    return Y


def ve_ma_tran(Y, N):
    """Xếp các cặp ((i, k), giá trị) thành ma trận N x N."""
    AB = [[0] * N for _ in range(N)]
    for (i, k), gia_tri in Y:
        AB[i - 1][k - 1] = gia_tri
    return AB


def nhan_ma_tran_theo_nhom(A, B, g, m=2, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-THEO-NHÓM: g x g reducer, mỗi reducer một khối của AB."""
    N = len(A)
    Y = cong_viec_mapreduce(ban_ghi_hai_ma_tran(A, B), map_theo_nhom(N, g),
                            reduce_khoi, m, r, h)
    return ve_ma_tran(Y, N)


def map_khoi_vuong(N, g):
    """MAP-KHỐI-VUÔNG: a_ij tới g reducer, b_jk tới g reducer."""
    nhom = lambda i: (i * g + N - 1) // N
    def map_fn(khoa, ban_ghi):
        ten, x, y, gia_tri = ban_ghi
        if ten == "A":                                  # a_ij: x = i, y = j
            return [((nhom(x), nhom(y), nh_cot), ban_ghi)
                    for nh_cot in range(1, g + 1)]
        return [((nh_hang, nhom(x), nhom(y)), ban_ghi)
                for nh_hang in range(1, g + 1)]
    return map_fn


def reduce_tong_bo_phan(khoa, L):
    """REDUCE-TỔNG-BỘ-PHẬN: phát ((i, k), tổng bộ phận) cho mỗi ô của khối."""
    return reduce_khoi(khoa, L)


def nhan_ma_tran_hai_cong_viec(A, B, g, m=2, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC: tổng bộ phận, rồi cộng theo (i, k)."""
    N = len(A)
    Y1 = cong_viec_mapreduce(ban_ghi_hai_ma_tran(A, B), map_khoi_vuong(N, g),
                             reduce_tong_bo_phan, m, r, h)      # công việc 1
    map_dong_nhat = lambda khoa, x: [(khoa, x)]
    Y2 = cong_viec_mapreduce(Y1, map_dong_nhat, reduce_cong,
                             m, r, h)                           # công việc 2
    return ve_ma_tran(Y2, N)


# ---------------------------------------------------------------------------
# Bản có bộ đếm (thêm cho gói thực hành)
# ---------------------------------------------------------------------------

def do_mot_cong_viec(A, B, m=2, r=2, h=h_mac_dinh):
    """Thuật toán 02.34 có bộ đếm; trả (AB, bo_dem)."""
    N = len(A)
    Y, bo_dem = cong_viec_co_bo_dem(ban_ghi_hai_ma_tran(A, B), map_nhan_ban(N),
                                    reduce_tich_vo_huong, m, r, h)
    return ve_ma_tran(Y, N), bo_dem


def do_theo_nhom(A, B, g, m=2, r=2, h=h_mac_dinh):
    """Thuật toán 02.37 có bộ đếm; trả (AB, bo_dem)."""
    N = len(A)
    Y, bo_dem = cong_viec_co_bo_dem(ban_ghi_hai_ma_tran(A, B), map_theo_nhom(N, g),
                                    reduce_khoi, m, r, h)
    return ve_ma_tran(Y, N), bo_dem


def do_hai_cong_viec(A, B, g, m=2, r=2, h=h_mac_dinh, combine2=False):
    """Thuật toán 02.40 có bộ đếm cho từng công việc; trả (AB, bo_dem_1, bo_dem_2).

    combine2=False như nhan_ma_tran_hai_cong_viec và giả thiết của Mệnh đề
    02.41 (không Combine); combine2=True thêm Combine là REDUCE-CỘNG ở công
    việc 2, cách mà Mục 7.2 cho phép theo Mệnh đề 02.21.
    """
    N = len(A)
    Y1, bo_dem_1 = cong_viec_co_bo_dem(ban_ghi_hai_ma_tran(A, B),
                                       map_khoi_vuong(N, g),
                                       reduce_tong_bo_phan, m, r, h)
    map_dong_nhat = lambda k, x: [(k, x)]
    Y2, bo_dem_2 = cong_viec_co_bo_dem(Y1, map_dong_nhat, reduce_cong, m, r, h,
                                       combine_fn=reduce_cong if combine2 else None)
    return ve_ma_tran(Y2, N), bo_dem_1, bo_dem_2


def nhan_truc_tiep(A, B):
    """Tích AB tính trên một máy, để đối chiếu."""
    N = len(A)
    return [[sum(A[i][j] * B[j][k] for j in range(N)) for k in range(N)]
            for i in range(N)]


A_VD, B_VD = [[1, 2], [3, 4]], [[5, 6], [7, 8]]


if __name__ == "__main__":
    print("Ví dụ 02.14, 02.16: N = 2")
    print(" ", nhan_ma_tran_mot_cong_viec(A_VD, B_VD))
    print(" ", nhan_ma_tran_theo_nhom(A_VD, B_VD, g=1))
    print(" ", nhan_ma_tran_hai_cong_viec(A_VD, B_VD, g=2))
    C, bo_dem = do_mot_cong_viec(A_VD, B_VD)
    print(f"  một công việc: {bo_dem}")
    C, d1, d2 = do_hai_cong_viec(A_VD, B_VD, g=2)
    print(f"  hai công việc: công việc 1: {d1}")
    print(f"                 công việc 2: {d2}")

    A4 = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
    print("Khối mã Mục 7.1, 7.2: tích AA với N = 4, g = 2")
    print(" ", nhan_ma_tran_theo_nhom(A4, A4, g=2) == nhan_ma_tran_mot_cong_viec(A4, A4))
    print(" ", nhan_ma_tran_hai_cong_viec(A4, A4, g=2) == nhan_ma_tran_mot_cong_viec(A4, A4))

    print("Ba thuật toán tại N = 4 (Ví dụ 02.15, 02.17, hình của Mục 7.2)")
    B4 = [[1, 0, 2, 1], [3, 1, 0, 2], [0, 2, 1, 1], [1, 1, 1, 0]]
    C, bo_dem = do_mot_cong_viec(A4, B4)
    print(f"  một công việc:          H = {bo_dem.H}, q = {bo_dem.q}, "
          f"rho = {bo_dem.ty_le_nhan_ban(32):g}")
    C, bo_dem = do_theo_nhom(A4, B4, g=2)
    print(f"  nhóm hàng-cột, g = 2:   H = {bo_dem.H}, q = {bo_dem.q}, "
          f"rho = {bo_dem.ty_le_nhan_ban(32):g}")
    C, d1, d2 = do_hai_cong_viec(A4, B4, g=2)
    print(f"  khối vuông, g = 2:      H1 = {d1.H}, H2 = {d2.H}, "
          f"tổng {d1.H + d2.H}, q = {d1.q}")
    print(f"  tích đúng: {C == nhan_truc_tiep(A4, B4)}")
