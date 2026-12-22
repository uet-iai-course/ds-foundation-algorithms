# -*- coding: utf-8 -*-
"""Mô phỏng một công việc MapReduce trên một máy (Thuật toán 02.11, 02.20).

Mỗi tác vụ là một lần gọi hàm, chạy tuần tự; chương trình dùng để kiểm các
vết chạy bằng tay và đếm lượng dữ liệu, không đo thời gian. Các hàm
h_mac_dinh, chia_dau_vao, chay_map, phan_phoi_va_nhom, chay_reduce,
cong_viec_mapreduce và chay_map_co_combine trùng tên và trùng thân với các
khối mã của ghi chú (Mục 2.3, 3.1). Hàm cong_viec_co_bo_dem chạy cùng các
hàm con đó và đếm thêm I, số cặp Map phát, H, số reducer và kích thước
reducer q (Định nghĩa 02.2, 02.33).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import zlib
from collections import defaultdict


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.3 và Mục 3.1), giữ nguyên thân hàm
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
# Bộ đếm (thêm cho gói thực hành)
# ---------------------------------------------------------------------------

class BoDem:
    """Các đại lượng của một công việc, đo bằng số bản ghi và số cặp.

    I          tổng đầu vào các tác vụ Map (Định nghĩa 02.2)
    so_cap_map số cặp hàm Map phát, |Z|, trước Combine
    H          số cặp gửi từ các tác vụ Map tới các tác vụ Reduce
    so_reducer số khóa phân biệt, mỗi khóa một reducer (Định nghĩa 02.9)
    q          độ dài lớn nhất của một danh sách L_khoa (Định nghĩa 02.33)
    so_cap_ra  số cặp đầu ra |Y|
    Z, G       các dãy Z_j gửi đi và các nhóm G_z, để in vết chạy
    """

    def __init__(self):
        self.I = 0
        self.so_cap_map = 0
        self.H = 0
        self.so_reducer = 0
        self.q = 0
        self.so_cap_ra = 0
        self.Z = []
        self.G = []

    @property
    def C(self):
        """Chi phí truyền thông C = I + H."""
        return self.I + self.H

    def ty_le_nhan_ban(self, so_dau_vao):
        """rho = |Z| / |đầu vào| (Định nghĩa 02.33)."""
        return self.so_cap_map / so_dau_vao

    def tai_cac_tac_vu(self):
        """Tổng độ dài các danh sách của mỗi tác vụ Reduce."""
        return [sum(len(L) for L in G_z.values()) for G_z in self.G]

    def __str__(self):
        return (f"I = {self.I}, cặp Map phát = {self.so_cap_map}, H = {self.H}, "
                f"C = {self.C}, số reducer = {self.so_reducer}, q = {self.q}, "
                f"cặp đầu ra = {self.so_cap_ra}")


def mot_ban_ghi(k, x):
    """Kích thước mặc định của một cặp đầu vào: một bản ghi."""
    return 1


def cong_viec_co_bo_dem(X, map_fn, reduce_fn, m, r, h=h_mac_dinh,
                        combine_fn=None, cac_phan=None, kich_thuoc=mot_ban_ghi,
                        doc_them=0):
    """Chạy CÔNG-VIỆC-MAPREDUCE bằng các hàm con trên, kèm bộ đếm.

    cac_phan   cách chia cho trước (bỏ qua chia_dau_vao), để tái tạo cách
               chia của một ví dụ trong ghi chú
    kich_thuoc số bản ghi của một cặp đầu vào, chẳng hạn số từ của văn bản
    doc_them   số bản ghi mỗi tác vụ Map khác rỗng đọc thêm, chẳng hạn N
               thành phần của v ở Thuật toán 02.27
    Trả (Y, bo_dem).
    """
    bo_dem = BoDem()

    def map_dem(k, x):
        cac_cap = map_fn(k, x)
        bo_dem.so_cap_map += len(cac_cap)
        return cac_cap

    if cac_phan is None:
        cac_phan = chia_dau_vao(X, m)                   # chia đầu vào
    for X_j in cac_phan:
        if X_j:
            bo_dem.I += sum(kich_thuoc(k, x) for k, x in X_j) + doc_them
    if combine_fn is None:                              # chạy Map
        Z = [chay_map(X_j, map_dem) for X_j in cac_phan]
    else:
        Z = [chay_map_co_combine(X_j, map_dem, combine_fn) for X_j in cac_phan]
    bo_dem.Z = Z
    bo_dem.H = sum(len(Z_j) for Z_j in Z)
    G = phan_phoi_va_nhom(Z, h, r)                      # phân phối và nhóm
    bo_dem.G = G
    bo_dem.so_reducer = sum(len(G_z) for G_z in G)
    bo_dem.q = max((len(L) for G_z in G for L in G_z.values()), default=0)
    Y = []
    for G_z in G:                                       # chạy Reduce
        Y.extend(chay_reduce(G_z, reduce_fn))
    bo_dem.so_cap_ra = len(Y)
    return Y, bo_dem


def h_theo_bang(bang):
    """Hàm phân phối cho trước bằng bảng khóa -> tác vụ, như h của Ví dụ 02.6."""
    return lambda k, r: bang[k]
