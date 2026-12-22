# -*- coding: utf-8 -*-
"""Đếm từ và trung bình cộng bằng một công việc MapReduce (Mục 2, Mục 3).

Các hàm map_dem_tu, reduce_cong (Thuật toán 02.11), K0, gop_trang_thai,
map_trang_thai, combine_trang_thai, reduce_trung_binh (Thuật toán 02.24) trùng
tên và trùng thân với các khối mã của ghi chú. Chạy tệp in vết chạy của Ví dụ
02.6, 02.8, 02.9 và 02.10 kèm bộ đếm.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from mapreduce_mo_phong import (chay_map_co_combine, cong_viec_mapreduce,
                                cong_viec_co_bo_dem, h_theo_bang)


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.3 và Mục 3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def map_dem_tu(i, d_i):
    """MAP-ĐẾM-TỪ: phát (w, 1) cho mỗi lần xuất hiện của từ w trong d_i."""
    return [(w, 1) for w in d_i.split()]


def reduce_cong(khoa, L):
    """REDUCE-CỘNG: tổng bắt đầu từ phần tử đầu, cộng dần các phần tử còn lại."""
    tong = L[0]
    for x in L[1:]:
        tong += x
    return [(khoa, tong)]


K0 = "k0"


def gop_trang_thai(L):
    """Phép gộp ⊕ của Định nghĩa 02.23 trên danh sách khác rỗng."""
    s, c = 0, 0
    for s_i, c_i in L:
        s, c = s + s_i, c + c_i
    return (s, c)


def map_trang_thai(i, a_i):
    """MAP-TRẠNG-THÁI: phát (k0, (a_i, 1))."""
    return [(K0, (a_i, 1))]


def combine_trang_thai(khoa, L):
    """COMBINE-TRẠNG-THÁI: phát (khoa, ⊕L)."""
    return [(khoa, gop_trang_thai(L))]


def reduce_trung_binh(khoa, L):
    """REDUCE-TRUNG-BÌNH: gộp các trạng thái rồi chia tổng cho số lượng."""
    s, c = gop_trang_thai(L)
    return [(khoa, s / c)]


# ---------------------------------------------------------------------------
# Hàm phụ cho các phản ví dụ của ghi chú (thêm cho gói thực hành)
# ---------------------------------------------------------------------------

def map_so(i, a_i):
    """Phát (k0, a_i): giá trị là chính con số, dùng cho trung bình cục bộ."""
    return [(K0, a_i)]


def trung_binh_cuc_bo(k, L):
    """Combine và Reduce sai của Ví dụ 02.9: phát trung bình của danh sách."""
    return [(k, sum(L) / len(L))]


def reduce_do_dai(k, L):
    """Reduce phát độ dài danh sách (phản ví dụ sau Mệnh đề 02.21)."""
    return [(k, len(L))]


def reduce_gia_tri_dau(k, L):
    """Reduce phát giá trị đầu tiên của danh sách (phản ví dụ sau Mệnh đề 02.13)."""
    return [(k, L[0])]


def so_tu(i, d_i):
    """Kích thước của văn bản đo bằng số bản ghi: mỗi từ một bản ghi."""
    return len(d_i.split())


D1, D2 = "mèo chó mèo", "chó chim"
X_HAI_VAN_BAN = [(1, D1), (2, D2)]
H_VI_DU = h_theo_bang({"mèo": 0, "chim": 0, "chó": 1})


def in_vet(bo_dem, ten_Z="Z"):
    for j, Z_j in enumerate(bo_dem.Z, start=1):
        print(f"  {ten_Z}_{j} = {Z_j}")
    for z, G_z in enumerate(bo_dem.G):
        print(f"  G_{z} = {dict(G_z)}")
    print(f"  {bo_dem}")


if __name__ == "__main__":
    print("Ví dụ 02.6: đếm từ, m = 2, r = 2, h(mèo) = h(chim) = 0, h(chó) = 1")
    print(" ", cong_viec_mapreduce(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2,
                                   H_VI_DU))
    Y, bo_dem = cong_viec_co_bo_dem(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2,
                                    H_VI_DU, kich_thuoc=so_tu)
    in_vet(bo_dem)

    print("Khối mã Mục 3.1: CHẠY-MAP-CÓ-COMBINE trên d_1")
    print(" ", chay_map_co_combine(X_HAI_VAN_BAN[:1], map_dem_tu, reduce_cong))
    print("Ví dụ 02.8: thêm Combine là REDUCE-CỘNG")
    Y, bo_dem = cong_viec_co_bo_dem(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2,
                                    H_VI_DU, combine_fn=reduce_cong,
                                    kich_thuoc=so_tu)
    print(" ", Y)
    in_vet(bo_dem, "Z'")

    print("Ví dụ 02.9, 02.10: tác vụ 1 giữ [2, 4], tác vụ 2 giữ [9]")
    cac_phan = [[(1, 2), (2, 4)], [(3, 9)]]
    Y, bo_dem = cong_viec_co_bo_dem(None, map_so, trung_binh_cuc_bo, 2, 1,
                                    combine_fn=trung_binh_cuc_bo,
                                    cac_phan=cac_phan)
    print(f"  Combine phát trung bình cục bộ: gửi {bo_dem.Z}, Reduce cho {Y}")
    Y, bo_dem = cong_viec_co_bo_dem(None, map_trang_thai, reduce_trung_binh, 2, 1,
                                    combine_fn=combine_trang_thai,
                                    cac_phan=cac_phan)
    print(f"  Combine phát trạng thái tổng-số lượng: gửi {bo_dem.Z}, Reduce cho {Y}, "
          f"H = {bo_dem.H}")

    print("Khối mã Mục 3.2: X = [(1, 2), (2, 4), (3, 9)], m = 2, r = 1")
    X = [(1, 2), (2, 4), (3, 9)]
    print(" ", cong_viec_mapreduce(X, map_trang_thai, reduce_trung_binh, m=2, r=1,
                                   combine_fn=combine_trang_thai))
