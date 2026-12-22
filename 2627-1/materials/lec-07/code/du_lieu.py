# -*- coding: utf-8 -*-
"""Dữ liệu của các ví dụ trong ghi chú Bài 07 (học phần dựng).

- nam_diem: năm điểm của Ví dụ 07.1, đặt trên trục số với q = 0 để
  math.dist trả đúng các khoảng cách 2.5; 1.2; 3.0; 0.8; 1.7;
- do_thi_bay_dinh: đồ thị bảy đỉnh e, a, b, s, t, u, z (đỉnh 0, ..., 6) của
  Ví dụ 07.5, 07.6, 07.7;
- do_thi_bon_dinh: đồ thị u, v, w, z (đỉnh 0, ..., 3) của Bài tập 07.4;
- do_thi_duong_thang, ba_tang_duong_thang: mười hai điểm s = 0, a_i = i của
  Ví dụ 07.8, 07.9, 07.11;
- ba_tam_mat_phang, hai_doan, bang_3x4: Ví dụ 07.13, 07.14, 07.16, 07.17 và
  Bài tập 07.7, 07.8;
- muoi_sau_diem: Ví dụ 07.19, 07.20, 07.21 và Bài tập 07.9;
- bon_ung_vien: Ví dụ 07.23.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from hnsw import duong

KHOANG_CACH_NAM_DIEM = [2.5, 1.2, 3.0, 0.8, 1.7]
TEN_BAY_DINH = "eabstuz"
TEN_BON_DINH = "uvwz"


def nam_diem():
    """(Y, q): năm điểm một chiều với d(q, y_i) như Ví dụ 07.1."""
    return [(d,) for d in KHOANG_CACH_NAM_DIEM], (0.0,)


def do_thi_bay_dinh():
    """(G7, d7) của khối mã Mục 2.3: e, a, b, s, t, u, z là đỉnh 0, ..., 6."""
    G7 = {0: [1, 3], 1: [0, 2], 2: [1], 3: [0, 4], 4: [3, 5], 5: [4, 6], 6: [5]}
    d7 = {0: 9, 1: 7, 2: 5, 3: 8, 4: 4, 5: 2, 6: 1}
    return G7, d7


def do_thi_bon_dinh(thu_tu_u="vw"):
    """(G, d) của Bài tập 07.4: u:8, v:6, w:9, z:2; cạnh u-v, u-w, w-z; G[u] theo thu_tu_u."""
    u, v, w, z = range(4)
    G = {u: [v, w] if thu_tu_u == "vw" else [w, v], v: [u], w: [u, z], z: [w]}
    return G, {u: 8, v: 6, w: 9, z: 2}


def do_thi_duong_thang():
    """(Y, q, các đồ thị) của Ví dụ 07.8: s = 0, a_i = i (đỉnh i), q = 6.4.

    Ba đồ thị: chỉ cạnh ngắn; thêm ba cạnh dài s-a4, a4-a8, a8-a11; chỉ thêm a4-a8.
    """
    Y = [(float(i),) for i in range(12)]

    def them(g, canh):
        g = {v: list(ke) for v, ke in g.items()}
        for a, b in canh:
            g[a].append(b)
            g[b].append(a)
        return g

    ngan = duong(list(range(12)))
    return Y, (6.4,), {"chỉ cạnh ngắn": ngan,
                       "thêm ba cạnh dài": them(ngan, [(0, 4), (4, 8), (8, 11)]),
                       "chỉ thêm a4-a8": them(ngan, [(4, 8)])}


def ba_tang_duong_thang():
    """Chỉ mục ba tầng của Ví dụ 07.9 (như khối mã Mục 3.2), điểm vào s."""
    return {'Y': [(float(i),) for i in range(12)], 'vao': 0,
            'G': [duong(list(range(12))), duong([0, 2, 4, 6, 8, 10]), duong([0, 4, 8])]}


def ba_tam_mat_phang():
    """(ba tâm, x) của Ví dụ 07.13."""
    return [(0, 0), (2, 0), (0, 2)], (1.7, 0.4)


def hai_doan():
    """(bo_ma, x, q, bốn mã) của Ví dụ 07.14, 07.16, 07.17."""
    bo_ma = [[(0, 2), (2, 0)], [(0, 0), (3, 0)]]
    return bo_ma, (0.2, 1.8, 2.7, 0.1), (0.1, 1.9, 2.5, 0.2), [(0, 1), (1, 0), (0, 0), (1, 1)]


def bang_3x4():
    """Bảng tra T[j][i] của Bài tập 07.8 (m = 3, k* = 4), chỉ số đếm từ 0."""
    return [[1, 4, 0.5, 2], [3, 0.2, 1, 5], [0.7, 2, 3, 0.1]]


def muoi_sau_diem():
    """(bốn tâm thô, mười sáu điểm y_1..y_16, q) của Ví dụ 07.19."""
    tam = [(2, 2), (8, 2), (2, 8), (8, 8)]
    Y = [(1, 1.5), (2.5, 1), (4.5, 3.8), (1.5, 3.2), (7, 1), (9, 1.5), (8.5, 3), (6.5, 2.5),
         (1, 7), (3, 7.5), (2, 9), (3.5, 8.8), (7, 7), (9, 8.5), (8, 9.2), (6.5, 8)]
    return tam, Y, (6, 3.5)


def bon_ung_vien():
    """(x, [v1, v2, v3, v4]) của Ví dụ 07.23."""
    return (0.0, 0.0), [(2, 0.3), (2.6, 0.9), (2.4, -0.6), (-3, 0.5)]
