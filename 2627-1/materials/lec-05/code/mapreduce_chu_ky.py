# -*- coding: utf-8 -*-
"""Tính chữ ký MinHash bằng MapReduce khi ma trận được chia theo hàng.

Bảy hàm h_mac_dinh, chia_dau_vao, chay_map, phan_phoi_va_nhom, chay_reduce,
cong_viec_mapreduce và chay_map_co_combine chép nguyên văn từ gói Bài 02
(materials/lec-02/code/mapreduce_mo_phong.py, Thuật toán 02.11, 02.20), để
gói Bài 05 tự chạy được. Phần thêm của Bài 05: các hàm Map, Reduce cho chữ
ký (dùng tinh_chu_ky của Mục 5.1 và Hệ quả 05.25), ghép kết quả Reduce
thành ma trận SIG và đếm số cặp trung gian mà các tác vụ Map phát ra.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import zlib
from collections import defaultdict

from quet_hang import tinh_chu_ky


# ---------------------------------------------------------------------------
# Các hàm của gói Bài 02, giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def h_mac_dinh(khoa, r):
    """Hàm phân phối mặc định: CRC-32 của khóa, lấy dư cho r."""
    return zlib.crc32(repr(khoa).encode("utf-8")) % r


def chia_dau_vao(X, m):
    """CHIA-ĐẦU-VÀO: chia X thành m đoạn liền nhau, có thể rỗng."""
    n = len(X)
    return [X[p * n // m:(p + 1) * n // m] for p in range(m)]


def chay_map(X_p, map_fn):
    """CHẠY-MAP: gọi map_fn cho từng cặp của X_p, nối các dãy phát ra."""
    Z_p = []
    for khoa, x in X_p:
        Z_p.extend(map_fn(khoa, x))
    return Z_p


def phan_phoi_va_nhom(Z, h, r):
    """PHÂN-PHỐI-VÀ-NHÓM: gửi (khoa, x) tới tác vụ h(khoa), thêm x vào L_khoa."""
    G = [defaultdict(list) for _ in range(r)]
    for Z_p in Z:
        for khoa, x in Z_p:
            G[h(khoa, r)][khoa].append(x)
    return G


def chay_reduce(G_z, reduce_fn):
    """CHẠY-REDUCE: gọi reduce_fn một lần cho mỗi khóa của G_z."""
    Y_z = []
    for khoa, L_khoa in G_z.items():
        Y_z.extend(reduce_fn(khoa, L_khoa))
    return Y_z


def cong_viec_mapreduce(X, map_fn, reduce_fn, m, r, h=h_mac_dinh,
                       combine_fn=None):
    """CÔNG-VIỆC-MAPREDUCE; combine_fn dùng ở Thuật toán 02.20."""
    cac_phan = chia_dau_vao(X, m)                       # chia đầu vào
    if combine_fn is None:                              # chạy Map
        Z = [chay_map(X_p, map_fn) for X_p in cac_phan]
    else:
        Z = [chay_map_co_combine(X_p, map_fn, combine_fn) for X_p in cac_phan]
    G = phan_phoi_va_nhom(Z, h, r)                      # phân phối và nhóm
    Y = []
    for G_z in G:                                       # chạy Reduce
        Y.extend(chay_reduce(G_z, reduce_fn))
    return Y


def chay_map_co_combine(X_p, map_fn, combine_fn):
    """CHẠY-MAP-CÓ-COMBINE: Map, rồi Combine một lần cho mỗi khóa."""
    Z_p = chay_map(X_p, map_fn)
    M = defaultdict(list)
    for khoa, x in Z_p:
        M[khoa].append(x)
    Z_moi = []
    for khoa, M_khoa in M.items():
        Z_moi.extend(combine_fn(khoa, M_khoa))
    return Z_moi


# ---------------------------------------------------------------------------
# Map và Reduce cho chữ ký (phần thêm của Bài 05)
# ---------------------------------------------------------------------------

def map_chu_ky(khoi, cac_f, C):
    """Map trên một khối hàng: chạy TÍNH-CHỮ-KÝ trên khối, phát ((i, c), SIG[i][c]) hữu hạn."""
    SIG = tinh_chu_ky(khoi, cac_f, C)
    return [((i, c), SIG[i][c]) for i in range(len(cac_f)) for c in range(C)
            if SIG[i][c] != math.inf]


def map_theo_hang(r, K, cac_f):
    """Map trên một hàng (r, K): phát ((i, c), f_i(r)) cho mỗi c trong K và mỗi i."""
    return [((i, c), f(r)) for c in K for i, f in enumerate(cac_f)]


def reduce_min(khoa, gia_tri):
    """Reduce (và Combine): giá trị nhỏ nhất của mọi giá trị cùng khóa (i, c)."""
    return [(khoa, min(gia_tri))]


def ghep_chu_ky(Y, n, C):
    """Ghép các cặp ((i, c), giá trị) của Reduce thành SIG n x C; ô thiếu là math.inf."""
    SIG = [[math.inf] * C for _ in range(n)]
    for (i, c), v in Y:
        SIG[i][c] = v
    return SIG


def so_cap_trung_gian(X, map_fn, m, combine_fn=None):
    """Tổng số cặp các tác vụ Map phát ra (sau Combine nếu có), với m tác vụ Map."""
    cac_phan = chia_dau_vao(X, m)
    if combine_fn is None:
        return sum(len(chay_map(X_p, map_fn)) for X_p in cac_phan)
    return sum(len(chay_map_co_combine(X_p, map_fn, combine_fn)) for X_p in cac_phan)


if __name__ == "__main__":
    from du_lieu import hang_bon_tap, ba_ham_bam_hang

    hang = hang_bon_tap()
    cac_f = ba_ham_bam_hang()[:2]
    n, C = len(cac_f), 4
    map_hang = lambda r, K: map_theo_hang(r, K, cac_f)
    Y = cong_viec_mapreduce(hang, map_hang, reduce_min, 2, 3)
    print("Bốn tập đặc trưng, f1 và f2, Map trên từng hàng, hai tác vụ Map, ba tác vụ Reduce")
    print(f"  SIG = {ghep_chu_ky(Y, n, C)}")
    print(f"  SIG của TÍNH-CHỮ-KÝ = {tinh_chu_ky(hang, cac_f, C)}")
    Y = cong_viec_mapreduce(hang, map_hang, reduce_min, 2, 3, combine_fn=reduce_min)
    print(f"  có Combine: SIG = {ghep_chu_ky(Y, n, C)}")
