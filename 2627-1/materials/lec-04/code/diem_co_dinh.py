# -*- coding: utf-8 -*-
"""Điểm cố định chính xác bằng khử Gauss trên phân số.

giai_theo_chu_de giải hệ tuyến tính r = beta * M_bar r + (1 - beta) v
(Định nghĩa 04.1), để có số đúng mà các phép lặp phải tiến tới. Với
bu_theo_v=True, hàm giải quy tắc bù nút cụt theo v của Ví dụ 04.6:
r = beta * M_0 r + beta * delta(r) * v + (1 - beta) * v. Với beta = 1, hàm
giải M_bar r = r cùng điều kiện tổng bằng 1 (PageRank không dịch chuyển của
Nhận xét 04.22). Phép khử Gauss tốn thời gian bậc ba theo n, nên hàm chỉ dùng
cho các đồ thị vài trang của ghi chú.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction


def _giai(A, b):
    """Giải A x = b bằng khử Gauss trên Fraction; A vuông, khả nghịch."""
    n = len(A)
    M = [list(map(Fraction, A[i])) + [Fraction(b[i])] for i in range(n)]
    for cot in range(n):
        tru = next(h for h in range(cot, n) if M[h][cot] != 0)
        M[cot], M[tru] = M[tru], M[cot]
        for h in range(n):
            if h != cot and M[h][cot] != 0:
                he_so = M[h][cot] / M[cot][cot]
                M[h] = [a - he_so * p for a, p in zip(M[h], M[cot])]
    return [M[i][n] / M[i][i] for i in range(n)]


def ma_tran(G, bu=True):
    """Ma trận liên kết M_0 (bu=False) hoặc ma trận bù nút cụt M_bar (bu=True)."""
    trang = list(G)
    so = {p: k for k, p in enumerate(trang)}
    n = len(trang)
    M = [[Fraction(0)] * n for _ in range(n)]
    for j, dich in G.items():
        if dich:
            for i in dich:
                M[so[i]][so[j]] += Fraction(1, len(dich))
        elif bu:
            for i in range(n):
                M[i][so[j]] = Fraction(1, n)
    return M


def giai_theo_chu_de(G, beta, v, bu_theo_v=False):
    """Nghiệm r của r = beta * M_bar r + (1 - beta) v; v: từ điển trang -> trọng số."""
    beta = Fraction(beta)
    trang = list(G)
    n = len(trang)
    vv = [Fraction(v[i]) for i in trang]
    M = ma_tran(G, bu=not bu_theo_v)
    A = [[(1 if i == j else 0) - beta * M[i][j] for j in range(n)] for i in range(n)]
    if bu_theo_v:                       # cột của nút cụt chia theo v
        for j, p in enumerate(trang):
            if not G[p]:
                for i in range(n):
                    A[i][j] -= beta * vv[i]
    b = [(1 - beta) * vv[i] for i in range(n)]
    return dict(zip(trang, _giai(A, b)))


def giai_pagerank(G, beta):
    """PageRank của Bài 03: r = beta * M_bar r + (1 - beta) u; beta = 1 cho M_bar r = r."""
    beta = Fraction(beta)
    trang = list(G)
    n = len(trang)
    if beta < 1:
        return giai_theo_chu_de(G, beta, {i: Fraction(1, n) for i in trang})
    M = ma_tran(G)
    A = [[(1 if i == j else 0) - M[i][j] for j in range(n)] for i in range(n)]
    b = [0] * n
    A[-1] = [1] * n                     # thay một phương trình bằng điều kiện tổng
    b[-1] = 1
    return dict(zip(trang, _giai(A, b)))
