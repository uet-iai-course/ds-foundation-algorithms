# -*- coding: utf-8 -*-
"""Nhân ma trận–véc-tơ theo hàng và theo dải dọc (Mục 4, Mục 5).

Các hàm map_tich, nhan_ma_tran_vec_to, ban_ghi_theo_khoi (Thuật toán 02.27),
chia_dai, nhan_theo_dai (Thuật toán 02.31) trùng tên và trùng thân với các
khối mã của ghi chú. Hai hàm do_nhan_ma_tran_vec_to và do_nhan_theo_dai chạy
cùng các bước và đếm I, H (Mệnh đề 02.30, 02.32). Chạy tệp in kết quả và chi
phí của Ví dụ 02.11, 02.12, 02.13.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from mapreduce_mo_phong import (BoDem, chia_dau_vao, chay_map_co_combine,
                                chay_reduce, cong_viec_co_bo_dem,
                                cong_viec_mapreduce, h_mac_dinh,
                                phan_phoi_va_nhom)
from dem_tu import reduce_cong


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.1 và Mục 5), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def map_tich(v):
    """MAP-TÍCH: hàm Map đã đọc v (từ điển j -> v_j); phát (i, a_ij * v_j)."""
    def map_fn(khoa, ban_ghi):
        i, j, a_ij = ban_ghi
        return [(i, a_ij * v[j])]
    return map_fn


def nhan_ma_tran_vec_to(ban_ghi, v, m, r=2, h=h_mac_dinh):
    """NHÂN-MA-TRẬN-VÉC-TƠ: chạy công việc có Combine, rồi điền hàng vắng."""
    X = [((i, j), (i, j, a)) for (i, j, a) in ban_ghi]
    v_dict = {j + 1: v_j for j, v_j in enumerate(v)}
    Y = cong_viec_mapreduce(X, map_tich(v_dict), reduce_cong, m, r, h,
                            combine_fn=reduce_cong)      # chạy công việc
    y = [0] * len(v)                                     # điền hàng vắng
    for i, y_i in Y:
        y[i - 1] = y_i
    return y


def ban_ghi_theo_khoi(A, b):
    """Liệt kê bản ghi (i, j, a_ij) theo từng khối con b x b, chỉ số từ 1."""
    N = len(A)
    ket_qua = []
    for I in range(0, N, b):
        for J in range(0, N, b):
            for i in range(I, I + b):
                for j in range(J, J + b):
                    ket_qua.append((i + 1, j + 1, A[i][j]))
    return ket_qua


def chia_dai(ban_ghi, v, beta):
    """CHIA-DẢI: dải delta gồm bản ghi có ceil(j*beta/N) = delta, kèm v^(delta)."""
    N = len(v)
    dai = lambda j: (j * beta + N - 1) // N
    cac_dai = []
    for delta in range(1, beta + 1):
        X_d = [((i, j), (i, j, a)) for (i, j, a) in ban_ghi if dai(j) == delta]
        v_d = {j: v[j - 1] for j in range(1, N + 1) if dai(j) == delta}
        cac_dai.append((X_d, v_d))
    return cac_dai


def nhan_theo_dai(ban_ghi, v, beta, m_moi_dai, r=2, h=h_mac_dinh):
    """NHÂN-THEO-DẢI: mỗi tác vụ Map chỉ đọc đoạn v^(delta) của dải mình."""
    Z = []
    for X_d, v_d in chia_dai(ban_ghi, v, beta):              # chia dải
        for X_p in chia_dau_vao(X_d, m_moi_dai):             # chia đầu vào
            Z.append(chay_map_co_combine(X_p, map_tich(v_d), reduce_cong))
    G = phan_phoi_va_nhom(Z, h, r)                           # phân phối và nhóm
    y = [0] * len(v)                                         # điền hàng vắng
    for G_z in G:
        for i, y_i in chay_reduce(G_z, reduce_cong):         # chạy Reduce
            y[i - 1] = y_i
    return y


# ---------------------------------------------------------------------------
# Bản có bộ đếm (thêm cho gói thực hành)
# ---------------------------------------------------------------------------

def ban_ghi_theo_hang(A):
    """Liệt kê bản ghi (i, j, a_ij) theo hàng, chỉ số từ 1."""
    return [(i + 1, j + 1, a) for i, hang in enumerate(A) for j, a in enumerate(hang)]


def do_nhan_ma_tran_vec_to(ban_ghi, v, m, r=2, h=h_mac_dinh, combine=True):
    """Thuật toán 02.27 có bộ đếm: mỗi tác vụ Map khác rỗng đọc thêm N thành phần của v.

    Trả (y, bo_dem); combine=False bỏ Combine để đếm H = n.
    """
    X = [((i, j), (i, j, a)) for (i, j, a) in ban_ghi]
    v_dict = {j + 1: v_j for j, v_j in enumerate(v)}
    Y, bo_dem = cong_viec_co_bo_dem(X, map_tich(v_dict), reduce_cong, m, r, h,
                                    combine_fn=reduce_cong if combine else None,
                                    doc_them=len(v))
    y = [0] * len(v)                                    # điền hàng vắng
    for i, s in Y:
        y[i - 1] = s
    return y, bo_dem


def do_nhan_theo_dai(ban_ghi, v, beta, m_moi_dai, r=2, h=h_mac_dinh,
                     combine=True):
    """Thuật toán 02.31 có bộ đếm: tác vụ của dải t đọc thêm |v^(t)| = N/beta thành phần.

    Trả (y, bo_dem).
    """
    bo_dem = BoDem()
    Z = []
    for X_t, v_t in chia_dai(ban_ghi, v, beta):              # chia dải
        for X_j in chia_dau_vao(X_t, m_moi_dai):             # chia đầu vào
            if X_j:
                bo_dem.I += len(X_j) + len(v_t)
            bo_dem.so_cap_map += len(X_j)
            if combine:
                Z.append(chay_map_co_combine(X_j, map_tich(v_t), reduce_cong))
            else:
                Z.append([cap for k, x in X_j for cap in map_tich(v_t)(k, x)])
    bo_dem.Z = Z
    bo_dem.H = sum(len(Z_j) for Z_j in Z)
    G = phan_phoi_va_nhom(Z, h, r)                           # phân phối và nhóm
    bo_dem.G = G
    bo_dem.so_reducer = sum(len(G_z) for G_z in G)
    bo_dem.q = max((len(L) for G_z in G for L in G_z.values()), default=0)
    y = [0] * len(v)                                         # điền hàng vắng
    for G_z in G:
        Y_z = chay_reduce(G_z, reduce_cong)                  # chạy Reduce
        bo_dem.so_cap_ra += len(Y_z)
        for i, s in Y_z:
            y[i - 1] = s
    return y, bo_dem


A_VD = [[1, 2, 0, 1], [0, 1, 2, 0], [2, 0, 1, 1], [1, 1, 0, 2]]
V_VD = [1, 2, 3, 4]


if __name__ == "__main__":
    print("Ví dụ 02.11, 02.12: bốn khối con 2 x 2, m = 4")
    print(" ", nhan_ma_tran_vec_to(ban_ghi_theo_khoi(A_VD, 2), V_VD, m=4))
    y, bo_dem = do_nhan_ma_tran_vec_to(ban_ghi_theo_khoi(A_VD, 2), V_VD, m=4)
    for j, Z_j in enumerate(bo_dem.Z, start=1):
        print(f"  tác vụ {j}, sau Combine: {Z_j}")
    print(f"  có Combine: {bo_dem}")
    y, bo_dem = do_nhan_ma_tran_vec_to(ban_ghi_theo_khoi(A_VD, 2), V_VD, m=4,
                                       combine=False)
    print(f"  không Combine: {bo_dem}")

    print("Ví dụ 02.13: hai dải, mỗi dải hai phần")
    print(" ", nhan_theo_dai(ban_ghi_theo_khoi(A_VD, 2), V_VD, beta=2,
                             m_moi_dai=2))
    y, bo_dem = do_nhan_theo_dai(ban_ghi_theo_khoi(A_VD, 2), V_VD, beta=2,
                                 m_moi_dai=2)
    print(f"  có Combine: {bo_dem}")
    y, bo_dem = do_nhan_theo_dai(ban_ghi_theo_khoi(A_VD, 2), V_VD, beta=2,
                                 m_moi_dai=2, combine=False)
    print(f"  không Combine: {bo_dem}")
