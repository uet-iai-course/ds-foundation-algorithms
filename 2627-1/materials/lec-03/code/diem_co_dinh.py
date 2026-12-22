# -*- coding: utf-8 -*-
"""Điểm cố định chính xác và loại nút cụt đệ quy (Mục 3.3, phần Đọc thêm).

giai_diem_co_dinh giải hệ tuyến tính r = beta * M_bar r + (1 - beta) u bằng
phép khử Gauss trên phân số, để có số đúng mà các phép lặp phải tiến tới
(Ví dụ 03.10, 03.11, Bài tập 03.2). Với beta = 1, hàm giải M_bar r = r cùng
điều kiện tổng bằng 1. Phép khử Gauss tốn thời gian bậc ba theo n, nên hàm
chỉ dùng cho các đồ thị vài trang của ghi chú.

loai_nut_cut = LOẠI-NÚT-CỤT (Thuật toán 03.31). giai_khong_bu giải công thức
đánh thuế không bù x = beta * M_0 x + (1 - beta) u (Mệnh đề 03.32).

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


def giai_diem_co_dinh(G, beta):
    """Nghiệm r của r = beta * M_bar r + (1 - beta) u, tổng bằng 1."""
    beta = Fraction(beta)
    trang = list(G)
    n = len(trang)
    M = ma_tran(G)
    A = [[(1 if i == j else 0) - beta * M[i][j] for j in range(n)] for i in range(n)]
    b = [(1 - beta) / n] * n
    if beta == 1:                       # thay một phương trình bằng điều kiện tổng
        A[-1] = [1] * n
        b[-1] = 1
    return dict(zip(trang, _giai(A, b)))


def giai_khong_bu(G, beta):
    """Nghiệm x của x = beta * M_0 x + (1 - beta) u (công thức không bù)."""
    beta = Fraction(beta)
    trang = list(G)
    n = len(trang)
    M = ma_tran(G, bu=False)
    A = [[(1 if i == j else 0) - beta * M[i][j] for j in range(n)] for i in range(n)]
    return dict(zip(trang, _giai(A, [(1 - beta) / n] * n)))


def loai_nut_cut(G, tinh):
    """LOẠI-NÚT-CỤT: xóa nút cụt lặp lại, tính trên phần còn lại, khôi phục điểm.

    tinh: hàm đồ thị -> từ điển điểm, dùng cho đồ thị không có nút cụt.
    Trả (điểm của mọi trang, thứ tự xóa X).
    """
    nguon = {i: [] for i in G}
    for j, dich in G.items():
        for i in dich:
            nguon[i].append(j)
    bac = {j: len(dich) for j, dich in G.items()}          # bậc ra hiện thời
    hang_doi = [v for v in G if bac[v] == 0]
    X, da_xoa = [], set()
    while hang_doi:                                         # xóa
        v = hang_doi.pop(0)
        da_xoa.add(v)
        X.append(v)
        for p in nguon[v]:
            if p not in da_xoa:
                bac[p] -= 1
                if bac[p] == 0:
                    hang_doi.append(p)
    G_con = {j: [i for i in dich if i not in da_xoa] for j, dich in G.items() if j not in da_xoa}
    r = dict(tinh(G_con)) if G_con else {}                  # tính
    for v in reversed(X):                                   # khôi phục
        r[v] = sum(r[p] / len(G[p]) for p in nguon[v])
    return {i: r[i] for i in G}, X
