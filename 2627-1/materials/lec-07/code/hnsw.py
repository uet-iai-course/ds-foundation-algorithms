# -*- coding: utf-8 -*-
"""Đồ thị thế giới nhỏ phân tầng (Mục 3 và phần Đọc thêm của ghi chú).

Các hàm rut_tang (RÚT-TẦNG), chon_lang_gieng (CHỌN-LÁNG-GIỀNG), cat_bac
(CẮT-BẬC), tim_hnsw (TÌM-HNSW, Thuật toán 07.13), chen_hnsw (CHÈN-HNSW,
Thuật toán 07.16) và duong chép nguyên văn từ hai khối mã của Mục 3.2
(tim_hnsw, duong) và Mục 3.3 (các hàm còn lại). Các hàm
còn lại là phần thêm của gói: dựng chỉ mục bằng chèn lần lượt, bản có bộ
đếm, bản ghi tập đỉnh đã đo ở mỗi tầng (Ví dụ 07.9, Hệ quả 07.14) và chọn
láng giềng đa dạng (CHỌN-ĐA-DẠNG, Thuật toán 07.36).

Chỉ mục là từ điển cm: cm['Y'] danh sách véc-tơ, cm['G'][h] danh sách kề
của tầng h, cm['vao'] điểm vào.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import random

import bo_dem as _bd
import do_thi as _dt
from do_thi import tim_tren_tang


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.2, 3.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def rut_tang(m_L, rng):
    """RÚT-TẦNG: floor(-ln U * m_L), U đều trên (0, 1]."""
    U = 1.0 - rng.random()                           # rng.random() đều trên [0, 1)
    return math.floor(-math.log(U) * m_L)


def chon_lang_gieng(W, M):
    """CHỌN-LÁNG-GIỀNG: M đỉnh đầu của W (W đã sắp tăng dần)."""
    return [v for _, v in W[:M]]


def cat_bac(Gh, u, M_td, Y):
    """CẮT-BẬC: giữ M_td láng giềng gần u nhất trong danh sách kề của u."""
    if len(Gh[u]) > M_td:
        Gh[u] = sorted(Gh[u], key=lambda v: (math.dist(Y[u], Y[v]), v))[:M_td]


def tim_hnsw(q, K, ef, cm):
    """TÌM-HNSW: K đỉnh gần q trên chỉ mục cm."""
    G = cm['G']
    kc = lambda a, v: math.dist(a, cm['Y'][v])
    ep = [cm['vao']]
    for h in range(len(G) - 1, 0, -1):               # xuống tầng
        ep = [tim_tren_tang(q, ep, 1, G[h], kc)[0][1]]
    W = tim_tren_tang(q, ep, ef, G[0], kc)           # tìm ở tầng 0
    return W[:K]                                     # trả kết quả


def chen_hnsw(x, cm, M, M_max, M_max0, ef_c, m_L, rng, l=None):
    """CHÈN-HNSW: thêm x vào chỉ mục cm; l cho trước thay cho RÚT-TẦNG."""
    Y, G = cm['Y'], cm['G']
    kc = lambda a, v: math.dist(a, Y[v])
    v_moi = len(Y)
    Y.append(x)
    if l is None:
        l = rut_tang(m_L, rng)                       # rút tầng
    if cm['vao'] is None:                            # đồ thị rỗng
        cm['G'] = [{v_moi: []} for _ in range(l + 1)]
        cm['vao'] = v_moi
        return
    L = len(G) - 1
    ep = [cm['vao']]
    for h in range(L, l, -1):                        # đi xuống
        ep = [tim_tren_tang(x, ep, 1, G[h], kc)[0][1]]
    for h in range(min(L, l), -1, -1):               # nối cạnh
        W = tim_tren_tang(x, ep, ef_c, G[h], kc)
        G[h][v_moi] = chon_lang_gieng(W, M)
        for u in G[h][v_moi]:
            G[h][u].append(v_moi)
            cat_bac(G[h], u, M_max0 if h == 0 else M_max, Y)
        ep = [v for _, v in W]
    if l > L:                                        # đổi điểm vào
        G.extend({v_moi: []} for _ in range(L + 1, l + 1))
        cm['vao'] = v_moi


def duong(ids):
    """Danh sách kề nối hai đỉnh kề nhau trong ids."""
    g = {v: [] for v in ids}
    for a, b in zip(ids, ids[1:]):
        g[a].append(b)
        g[b].append(a)
    return g


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def chi_muc_rong():
    """Chỉ mục chưa có điểm nào."""
    return {'Y': [], 'G': [], 'vao': None}


def dung_hnsw(diem, M, M_max, M_max0, ef_c, m_L, rng):
    """Dựng chỉ mục bằng cách gọi chen_hnsw lần lượt cho mọi điểm, từ chỉ mục rỗng."""
    cm = chi_muc_rong()
    for x in diem:
        chen_hnsw(x, cm, M, M_max, M_max0, ef_c, m_L, rng)
    return cm


def tang_cua(cm):
    """Tầng l(y) của mỗi đỉnh: chỉ số tầng cao nhất có chứa đỉnh đó."""
    tang = {}
    for h, Gh in enumerate(cm['G']):
        for v in Gh:
            tang[v] = h
    return tang


def tim_hnsw_co_dem(q, K, ef, cm):
    """Chạy tim_hnsw của ghi chú với math.dist có bộ đếm; trả (kết quả, bộ đếm)."""
    dem = _bd.BoDem()
    import hnsw as md
    with _bd.va(md, math=_bd.MathDem(dem)):
        ket_qua = md.tim_hnsw(q, K, ef, cm)
    return ket_qua, dem


def tim_hnsw_ghi_V(q, K, ef, cm):
    """Chạy tim_hnsw của ghi chú, ghi tập đỉnh đã đo của mỗi lời gọi TÌM-TRÊN-TẦNG.

    Trả (kết quả, [V_L, ..., V_1, V_0]); theo Mệnh đề 07.9 (c), lời gọi ở tầng h
    tốn |V_h| phép đo.
    """
    import hnsw as md
    cac_V = []

    def tim_tren_tang_ghi(q_, ep, ef_, Gh, kc):
        W, V, _ = _dt.vet_tim_tren_tang(q_, ep, ef_, Gh, kc)
        cac_V.append(V)
        return W

    with _bd.va(md, tim_tren_tang=tim_tren_tang_ghi):
        ket_qua = md.tim_hnsw(q, K, ef, cm)
    return ket_qua, cac_V


def chon_da_dang(x, W, M, Y):
    """CHỌN-ĐA-DẠNG (Thuật toán 07.36): xét W theo d(y, x) tăng dần,
    nhận y khi d(y, x) < d(y, u) với mọi u đã nhận; dừng khi đủ M."""
    R = []
    for y in sorted(W, key=lambda y: (math.dist(Y[y], x), y)):
        if len(R) == M:
            break
        if all(math.dist(Y[y], x) < math.dist(Y[y], Y[u]) for u in R):   # nhận hoặc loại
            R.append(y)
    return R


if __name__ == "__main__":
    from du_lieu import ba_tang_duong_thang, bon_ung_vien, do_thi_duong_thang

    Y, q, cac_do_thi = do_thi_duong_thang()
    kc = lambda a, v: math.dist(a, Y[v])
    for ten, G in cac_do_thi.items():
        dung, duong_di, _ = _dt.di_tham_lam(q, 0, G, kc)
        print(f"Ví dụ 07.8, {ten}: {len(duong_di) - 1} lần chuyển, đường đi {duong_di}")
    cm = ba_tang_duong_thang()
    ket_qua, dem = tim_hnsw_co_dem((6.4,), 3, 3, cm)
    print("Ví dụ 07.9:", [(round(d, 4), v) for d, v in ket_qua], "|", dem)
    chen_hnsw((2.6,), cm, 2, 3, 4, 3, 1 / math.log(16), random.Random(0), l=1)
    print("Ví dụ 07.11: G_1[x] =", cm['G'][1][12], ", G_0[x] =", cm['G'][0][12],
          "; bậc a2, a4 ở tầng 1:", len(cm['G'][1][2]), len(cm['G'][1][4]),
          "; bậc a2, a3 ở tầng 0:", len(cm['G'][0][2]), len(cm['G'][0][3]), "; điểm vào", cm['vao'])
    x, ung_vien = bon_ung_vien()
    Yv = [x] + ung_vien
    print("Ví dụ 07.23: CHỌN-ĐA-DẠNG chọn", ["v%d" % v for v in chon_da_dang(x, [1, 2, 3, 4], 2, Yv)])
