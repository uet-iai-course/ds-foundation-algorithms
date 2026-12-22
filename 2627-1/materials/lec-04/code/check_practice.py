# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 04 bằng các hàm của gói.

Chạy: python3 check_practice.py             (in từng phép kiểm)
      python3 check_practice.py -q          (chỉ in dòng kết luận)
      python3 check_practice.py --sinh-vien (kiểm luot_trung_tam của hits_sinh_vien.py)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số vòng của bản số thực dùng float.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import random
import sys
from fractions import Fraction as F

import hits as mo_dun_hits
from do_thi import (do_thi_bon_trang, bien_the_c_cut, do_thi_bay_trang, do_thi_nam_trang,
                    hai_canh_roi, khong_lien_ket, chuoi_co_khuyen, ma_tran_ke)
from ham_bai_03 import (mot_vong, do_thay_doi, tong_nut_cut, mot_vong_dich_chuyen, pagerank,
                        DemPhepToan, SoDem)
from pagerank_chu_de import (mot_vong_theo_chu_de, pagerank_theo_chu_de, phan_phoi_deu,
                             tra_loi_truy_van)
from lien_ket_rac import (trustrank, khoi_luong_rac, diem_trang_dich, ba_so_hang,
                          trustrank_trang_dich)
from hits import luot_uy_tin, luot_trung_tam, chuan_hoa_max, do_thay_doi_max, hits
from diem_co_dinh import ma_tran, giai_theo_chu_de, giai_pagerank

IN = "-q" not in sys.argv
B45 = F(4, 5)
BAY = ("A", "B", "C", "D", "Y", "P1", "P2")


def bao(noi_dung):
    if IN:
        print(noi_dung)


def _so(x):
    return F(x) if isinstance(x, int) else x


def vec(*gia_tri, khoa="ABCD"):
    """Véc-tơ theo thứ tự khoa; số nguyên đổi sang Fraction."""
    return dict(zip(khoa, map(_so, gia_tri)))


def vec7(*gia_tri):
    """Véc-tơ trên đồ thị bảy trang, thứ tự A, B, C, D, Y, P1, P2."""
    return dict(zip(BAY, map(_so, gia_tri)))


def u(G, mot=F(1)):
    return {i: mot / len(G) for i in G}


def chuan1(x, y):
    return sum(abs(x[i] - y[i]) for i in x)


def gan(x, y, sai_so=5e-4):
    """x, y là hai từ điển (hoặc hai số) bằng nhau trong sai số."""
    if isinstance(x, dict):
        return all(abs(float(x[i]) - float(y[i])) <= sai_so for i in x)
    return abs(float(x) - float(y)) <= sai_so


def lam_tron(x, chu_so=3):
    return {i: round(float(z), chu_so) for i, z in x.items()}


def v_S(G, S):
    return phan_phoi_deu(G, S, F(1))


def do_thi_ngau_nhien(n, p, rng):
    return {i: [j for j in range(n) if rng.random() < p] for i in range(n)}


def phan_phoi_ngau_nhien(G, rng):
    w = {i: F(rng.randint(0, 9)) for i in G}
    w[next(iter(G))] += 1
    s = sum(w.values())
    return {i: x / s for i, x in w.items()}


def hits_tu(G, h0, so_vong):
    """Chạy HITS từ điểm đầu h0 tùy ý (Ví dụ 04.15); trả danh sách h^1, h^2, ..."""
    h, dau = dict(h0), []
    for _ in range(so_vong):
        a = chuan_hoa_max(luot_uy_tin(G, h))
        h = chuan_hoa_max(luot_trung_tam(G, a))
        dau.append(h)
    return dau


def nhan_LLT(L, x):
    """(L L^T) x với x là danh sách."""
    y = [sum(L[j][k] * x[j] for j in range(len(x))) for k in range(len(x))]   # L^T x
    return [sum(L[i][k] * y[k] for k in range(len(x))) for i in range(len(x))]


def chia_doi(f, a, b, lan=80):
    for _ in range(lan):
        c = (a + b) / 2
        if (f(a) < 0) == (f(c) < 0):
            a = c
        else:
            b = c
    return (a + b) / 2


# ---------------------------------------------------------------------------

def kiem_tien_quyet():
    G = do_thi_bon_trang()
    # câu hỏi ôn nhanh 1: một vòng PageRank từ u, A = 7/20
    assert mot_vong(G, u(G))["A"] == F(3, 8)
    assert mot_vong_dich_chuyen(G, u(G), B45)["A"] == F(7, 20)
    # câu hỏi ôn nhanh 3: trị riêng 3 với (1, 1), 1 với (1, -1)
    A = [[2, 1], [1, 2]]
    for lam, x in ((3, (1, 1)), (1, (1, -1))):
        assert [A[i][0] * x[0] + A[i][1] * x[1] for i in range(2)] == [lam * x[0], lam * x[1]]
    # Ví dụ 03.11: r* của bốn trang và 86 vòng
    assert giai_pagerank(G, B45) == vec(F(9, 28), *[F(19, 84)] * 3)
    assert math.ceil(math.log(2e8) / math.log(1.25)) == 86
    bao("Tiên quyết: A = 7/20 sau một vòng; trị riêng 3 và 1; r* = (9/28, 19/84, 19/84, 19/84), 86 vòng")


def kiem_muc_1():
    G = do_thi_bon_trang()
    # Ví dụ 04.1
    r_sao = giai_pagerank(G, B45)
    assert lam_tron(r_sao) == vec(0.321, 0.226, 0.226, 0.226)
    assert 10 ** 9 * 8 * 10 ** 9 == 8 * 10 ** 18
    # r*_v với S = {B, D}
    v = v_S(G, {"B", "D"})
    assert v == vec(0, F(1, 2), 0, F(1, 2))
    r_v = vec(F(9, 35), F(59, 210), F(19, 105), F(59, 210))
    assert giai_theo_chu_de(G, B45, v) == r_v and mot_vong_theo_chu_de(G, r_v, B45, v) == r_v
    assert lam_tron(r_v) == vec(0.257, 0.281, 0.181, 0.281)
    assert B45 * (F(1, 2) * F(59, 210) + F(19, 105)) == B45 * F(135, 420) == F(9, 35)
    assert B45 * (F(1, 3) * F(9, 35) + F(1, 2) * F(59, 210)) == B45 * F(19, 84)
    assert B45 * F(19, 84) + F(1, 10) == F(19, 105) + F(1, 10) == F(59, 210)
    # Mệnh đề 04.3 trên đồ thị ngẫu nhiên; v = (0, 1, 0, 1) không là phân phối
    rng = random.Random(2)
    for _ in range(40):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.4, rng)
        x, w = phan_phoi_ngau_nhien(H, rng), phan_phoi_ngau_nhien(H, rng)
        Fx = mot_vong_theo_chu_de(H, x, B45, w)
        assert sum(Fx.values()) == 1 and min(Fx.values()) >= 0
    v2 = vec(F(0), F(1), F(0), F(1))
    assert mot_vong_theo_chu_de(G, v2, B45, v2) == vec(F(2, 5), F(3, 5), F(2, 5), F(3, 5))
    assert sum(mot_vong_theo_chu_de(G, v2, B45, v2).values()) == 2
    # Ví dụ 04.2: đồ thị bảy trang
    G7 = do_thi_bay_trang()
    r7 = vec7(F(3, 29), F(19, 203), F(19, 203), F(19, 203), F(9, 29), F(31, 203), F(31, 203))
    assert giai_pagerank(G7, B45) == r7 and mot_vong_dich_chuyen(G7, r7, B45) == r7
    assert lam_tron(r7) == vec7(0.103, 0.094, 0.094, 0.094, 0.310, 0.153, 0.153)
    assert r7["Y"] == 3 * r7["A"] and F(21 + 3 * 19 + 63 + 2 * 31, 203) == 1
    assert B45 * (F(1, 2) * F(19, 203) + 2 * F(31, 203)) + F(1, 35) == B45 * F(143, 406) + F(1, 35)
    assert F(572 + 58, 2030) == F(9, 29)
    # Định nghĩa 04.2, Mệnh đề 04.12 trên đồ thị bảy trang
    x = B45 * F(1, 2) * r7["C"]
    assert x == F(38, 1015)
    assert F(38, 1015) + F(8, 5) * F(1, 35) + F(1, 35) == F(81, 725)
    assert diem_trang_dich(x, 2, 7, B45) == (F(9, 29), F(31, 203))
    assert F(2, 5) * F(9, 29) + F(1, 35) == F(31, 203)
    # Mệnh đề 04.12 trên các cụm ngẫu nhiên gắn vào đồ thị bốn trang
    for m in range(1, 5):
        for nguon in (["C"], ["A", "D"], ["B", "C", "D"]):
            H = {p: list(q) for p, q in G.items()}
            ho_tro = [f"P{k}" for k in range(1, m + 1)]
            for p in nguon:
                H[p].append("Y")
            H["Y"] = ho_tro
            for p in ho_tro:
                H[p] = ["Y"]
            r = giai_pagerank(H, B45)
            x_m = sum(B45 * r[p] / len(H[p]) for p in nguon)
            assert diem_trang_dich(x_m, m, len(H), B45) == (r["Y"], r["P1"])
    # Hệ quả 04.13
    assert 1 / (1 - B45 ** 2) == F(25, 9)
    assert ba_so_hang(x, 2, 7, B45) == (F(190, 1827), F(8, 63), F(5, 63))
    assert sum(ba_so_hang(x, 2, 7, B45)) == F(9, 29)
    assert round(float(F(5, 63)), 3) == 0.079 and round(float(F(5, 63) / F(9, 29)), 2) == 0.26
    # Ví dụ 04.8
    b85 = F(17, 20)
    assert 1 / (1 - b85 ** 2) == F(400, 111) and round(400 / 111, 2) == 3.60
    assert b85 / (1 + b85) == F(17, 37) and round(17 / 37, 2) == 0.46
    assert round(17 / 37 * 1e6 / 1e9 * 1e4, 1) == 4.6 and round(17 / 37 * 1e6 / 1e9 / 1e-9 / 1e5, 1) == 4.6
    assert 1 - 0.85 ** 2 - 0.2775 < 1e-12 and F(111, 400) == F(2775, 10000)
    assert round(1 / (1e9 * 1.85) * 1e10, 1) == 5.4
    # Mệnh đề 04.14, Ví dụ 04.9
    G7k = do_thi_bay_trang(co_canh_c_y=False)
    v7 = v_S(G7k, {"B", "D"})
    r = giai_theo_chu_de(G7k, B45, v7)
    assert r == vec7(*r_v.values(), 0, 0, 0)
    r_u = giai_pagerank(G7k, B45)
    assert (r_u["Y"], r_u["P1"]) == (F(13, 63), F(1, 9)) and round(13 / 63, 3) == 0.206
    pr, so_vong = pagerank_theo_chu_de(G7k, 0.8, phan_phoi_deu(G7k, {"B", "D"}, 1.0), 1e-12, 1000)
    assert pr["Y"] == pr["P1"] == 0.0
    # C thành nút cụt: phần bù tới cụm, Y có 988/8235
    G7c = do_thi_bay_trang(co_canh_c_y=False, co_canh_c_a=False)
    r = giai_theo_chu_de(G7c, B45, v_S(G7c, {"B", "D"}))
    assert r["Y"] == F(988, 8235) and round(988 / 8235, 3) == 0.120
    # Ví dụ 04.3: hai vai trò trên đồ thị năm trang
    G5 = do_thi_nam_trang()
    a = luot_uy_tin(G5, {i: 1 for i in G5})
    assert a == vec(1, 2, 2, 2, 1, khoa="ABCDE") and sum(a.values()) == 8
    h = luot_trung_tam(G5, a)
    assert h == vec(6, 3, 1, 4, 0, khoa="ABCDE")
    # Định nghĩa 04.23: ma trận kề
    assert ma_tran_ke(G5) == [[0, 1, 1, 1, 0], [1, 0, 0, 1, 0], [0, 0, 0, 0, 1],
                              [0, 1, 1, 0, 0], [0, 0, 0, 0, 0]]
    # lặp không chuẩn hóa: hub A = 6, 29, 139
    h, hub_A = {i: F(1) for i in G5}, []
    for _ in range(3):
        a = luot_uy_tin(G5, h)
        h = luot_trung_tam(G5, a)
        hub_A.append(h["A"])
    assert hub_A == [6, 29, 139]
    assert a == vec(12, 49, 49, 41, 1, khoa="ABCDE") and h == vec(139, 53, 1, 98, 0, khoa="ABCDE")
    assert chuan_hoa_max(a) == vec(F(12, 49), 1, 1, F(41, 49), F(1, 49), khoa="ABCDE")
    assert chuan_hoa_max(h) == vec(1, F(53, 139), F(1, 139), F(98, 139), 0, khoa="ABCDE")
    # câu hỏi tự kiểm tra Mục 1: S = {A}, thành phần A của F_{v_S}(u) bằng 1/2
    assert mot_vong_theo_chu_de(G, u(G), B45, v_S(G, {"A"}))["A"] == F(1, 2)
    # các câu hỏi cũ (beta = 0.9; B -> Y; điểm uy tín từ (6, 3, 1, 4, 0)) vẫn được kiểm
    b9 = F(9, 10)
    assert 1 / (1 - b9 ** 2) == F(100, 19) and round(100 / 19, 2) == 5.26
    assert b9 / (1 + b9) == F(9, 19) and round(9 / 19, 2) == 0.47
    G7b = do_thi_bay_trang(co_canh_c_y=False)
    G7b["B"] = ["A", "D", "Y"]
    assert giai_theo_chu_de(G7b, B45, v_S(G7b, {"B", "D"}))["Y"] > 0
    assert luot_uy_tin(G5, vec(6, 3, 1, 4, 0, khoa="ABCDE")) == vec(3, 10, 10, 9, 1, khoa="ABCDE")
    bao("Mục 1, 4.1, 6.1: r*_v = (9/35, 59/210, 19/105, 59/210); F_v(v) tổng 2 khi v không là phân phối; "
        "đồ thị bảy trang r*, x = 38/1015, y = 9/29, p = 31/203; ba số hạng 190/1827, 8/63, 5/63; "
        "400/111, 17/37; Y = 13/63, 988/8235; HITS (6, 3, 1, 4, 0), 6, 29, 139")


def kiem_muc_2():
    G = do_thi_bon_trang()
    v = v_S(G, {"B", "D"})
    # Ví dụ 04.4: vòng 1, vòng 2 và bảng
    z = mot_vong(G, v)
    assert tong_nut_cut(G, v) == 0 and z == vec(*[F(1, 4)] * 4)
    r1 = mot_vong_theo_chu_de(G, v, B45, v)
    assert r1 == vec(F(1, 5), F(3, 10), F(1, 5), F(3, 10))
    z = mot_vong(G, r1)
    assert z == vec(F(7, 20), F(13, 60), F(13, 60), F(13, 60))
    r2 = mot_vong_theo_chu_de(G, r1, B45, v)
    assert r2 == vec(F(7, 25), F(41, 150), F(13, 75), F(41, 150))
    assert F(2, 25) + 2 * F(2, 75) + F(2, 75) == F(4, 25) == do_thay_doi(r1, r2)
    bang = [vec(0, F(1, 2), 0, F(1, 2)), vec(F(1, 5), F(3, 10), F(1, 5), F(3, 10)),
            vec(F(7, 25), F(41, 150), F(13, 75), F(41, 150)),
            vec(F(31, 125), F(71, 250), F(23, 125), F(71, 250))]
    Delta = [F(4, 5), F(4, 25), F(8, 125), F(16, 625)]
    r = dict(v)
    for t in range(4):
        assert r == bang[t] and sum(r.values()) == 1
        r_moi = mot_vong_theo_chu_de(G, r, B45, v)
        assert do_thay_doi(r, r_moi) == Delta[t]
        r = r_moi
    assert F(8, 125) == F(64, 1000) <= F(1, 10) < F(4, 25)
    r, so_vong = pagerank_theo_chu_de(G, B45, v, F(1, 10), 10)
    assert (r, so_vong) == (bang[3], 3) and r["A"] == F(31, 125)
    assert bang[3] == {i: F(x, 250) for i, x in vec(62, 71, 46, 71).items()}
    r_v = giai_theo_chu_de(G, B45, v)
    assert r_v == {i: F(x, 210) for i, x in vec(54, 59, 38, 59).items()}
    # vòng thứ ba: thứ tự B = D, A, C và mỗi điểm cách giới hạn dưới 0.01
    assert all(abs(bang[3][i] - r_v[i]) < F(1, 100) for i in G)
    assert bang[3]["B"] == bang[3]["D"] > bang[3]["A"] > bang[3]["C"]
    # bản số thực: 8 vòng với tau = 10^-3, 21 vòng với tau = 10^-8
    v_thuc = phan_phoi_deu(G, {"B", "D"}, 1.0)
    assert pagerank_theo_chu_de(G, 0.8, v_thuc, 1e-3, 100)[1] == 8
    assert pagerank_theo_chu_de(G, 0.8, v_thuc, 1e-8, 100)[1] == 21
    # Trường hợp biên: v = u cho đúng Thuật toán 03.13
    for H in (G, bien_the_c_cut(), do_thi_bay_trang()):
        assert pagerank_theo_chu_de(H, B45, u(H), 0, 6)[0] == pagerank(H, B45, 0, 6)[0]
    # Mệnh đề 04.5, Định lý 04.6 trên đồ thị ngẫu nhiên
    rng = random.Random(4)
    for _ in range(30):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.4, rng)
        w = phan_phoi_ngau_nhien(H, rng)
        r_sao = giai_theo_chu_de(H, B45, w)
        assert mot_vong_theo_chu_de(H, r_sao, B45, w) == r_sao
        assert sum(r_sao.values()) == 1 and min(r_sao.values()) >= 0
        x = {i: F(rng.randint(-9, 9), rng.randint(1, 9)) for i in H}
        y = {i: F(rng.randint(-9, 9), rng.randint(1, 9)) for i in H}
        assert chuan1(mot_vong_theo_chu_de(H, x, B45, w),
                      mot_vong_theo_chu_de(H, y, B45, w)) <= B45 * chuan1(x, y)
        r = dict(w)
        for t in range(8):
            assert sum(r.values()) == 1 and chuan1(r, r_sao) <= 2 * B45 ** t
            r_moi = mot_vong_theo_chu_de(H, r, B45, w)
            assert chuan1(r_moi, r_sao) <= B45 / (1 - B45) * do_thay_doi(r, r_moi)
            r = r_moi
    # Ví dụ 04.5: cận 16/25, sai số thật 8/175, gấp 14 lần
    assert B45 / (1 - B45) == 4 and 4 * Delta[1] == F(16, 25)
    e = {i: bang[2][i] - r_v[i] for i in G}
    assert e == vec(F(4, 175), F(-4, 525), F(-4, 525), F(-4, 525))
    assert chuan1(bang[2], r_v) == F(8, 175) and round(8 / 175, 3) == 0.046
    assert F(16, 25) / F(8, 175) == 14
    # Mệnh đề 04.7: K_eps = 86, một véc-tơ trên Web 1.2e12 phép toán
    assert math.ceil(math.log(2 / 1e-8) / math.log(1 / 0.8)) == 86
    assert 0.8 ** 86 <= 1e-8 / 2 < 0.8 ** 85
    assert round(86 * (5e9 + 1e10) / 1e12, 1) == 1.3
    # số vòng thực với tau = 10^-8 đổi theo v: 20 (u), 21 ({B, D}), 22 ({A}), 23 ({C})
    for S, so in ((set(G), 20), ({"B", "D"}, 21), ({"A"}, 22), ({"C"}, 23)):
        assert pagerank_theo_chu_de(G, 0.8, phan_phoi_deu(G, S, 1.0), 1e-8, 100)[1] == so
    # Bài tập 04.1
    vA = vec(1, 0, 0, 0)
    rA = vec(F(3, 7), F(4, 21), F(4, 21), F(4, 21))
    assert giai_theo_chu_de(G, B45, vA) == rA and lam_tron(rA) == vec(0.429, 0.190, 0.190, 0.190)
    assert F(2, 5) * F(4, 21) + B45 * F(4, 21) + F(1, 5) == F(8 + 16, 105) + F(21, 105) == F(3, 7)
    assert F(4, 9) * F(3, 7) == F(4, 21) and F(7, 3) * F(3, 7) == 1 and rA["A"] > F(9, 28)
    # câu hỏi tự kiểm tra Mục 2
    assert F(1, 2) * F(71, 250) + F(23, 125) == F(163, 500)
    assert mot_vong_theo_chu_de(G, bang[3], B45, v)["A"] == B45 * F(163, 500) == F(163, 625)
    assert B45 / (1 - B45) * 2.5e-4 == 1e-3
    assert 5 * 10 ** 6 + 10 ** 7 == 1.5e7 and 16 * 10 ** 6 == 1.6e7
    bao("Mục 2: Ví dụ 04.4 r^0..r^3, Delta = 4/5, 4/25, 8/125, 16/625, trả (r^3, 3); "
        "r*_v = (54, 59, 38, 59)/210; số thực 8 và 21 vòng; cận 16/25 so với 8/175; 86 vòng; "
        "20, 21, 22, 23 vòng theo v; Bài tập 04.1 (3/7, 4/21, 4/21, 4/21); r^4_A = 163/625")


def kiem_chi_phi():
    """Bộ đếm phép toán trên mã của ghi chú: một vòng PageRank theo chủ đề và một vòng HITS."""
    for G in (do_thi_bon_trang(), bien_the_c_cut(), do_thi_bay_trang()):
        n, l, so_cut = len(G), sum(map(len, G.values())), sum(1 for d in G.values() if not d)
        dem = DemPhepToan()
        mot = SoDem(F(1), dem)
        v = phan_phoi_deu(G, {"B", "D"}, mot)
        dem.dat_lai()
        pagerank_theo_chu_de(G, SoDem(B45, dem), v, F(0), 3)
        assert dem.lay("tong_nut_cut") == 3 * so_cut                   # tổng nút cụt
        assert dem.lay("mot_vong", "cong") == 3 * l                    # chia điểm: một phép cộng mỗi liên kết
        assert dem.lay("mot_vong", "chia") == 3 * (n - so_cut)         # một phép chia mỗi trang có liên kết ra
        # phần bù và dịch chuyển: 4 phép mỗi trang (hai phép nhân–cộng), 3 phép tính e và 1 - beta
        assert dem.lay("mot_vong_theo_chu_de") == 3 * (4 * n + 3)
        assert dem.lay("mot_vong_theo_chu_de", "nhan") == 3 * (2 * n + 2)
        assert dem.lay("do_thay_doi", "tru") == dem.lay("do_thay_doi", "cong") == 3 * n
    # HITS: 2 l phép cộng ở hai lượt, 2n phép chia và 2(n - 1) phép so sánh ở hai lần chuẩn hóa,
    # n phép trừ và n - 1 phép so sánh ở đo thay đổi
    for G in (do_thi_nam_trang(), do_thi_bon_trang()):
        n, l = len(G), sum(map(len, G.values()))
        dem = DemPhepToan()
        hits(G, F(0), 3, SoDem(F(1), dem))
        assert dem.lay("luot_uy_tin", "cong") == dem.lay("luot_trung_tam", "cong") == 3 * l
        assert dem.lay("chuan_hoa_max", "chia") == 3 * 2 * n
        assert dem.lay("chuan_hoa_max", "so_sanh") == 3 * 2 * (n - 1)
        assert dem.lay("do_thay_doi_max", "tru") == 3 * n
        assert dem.lay("do_thay_doi_max", "so_sanh") == 3 * (n - 1)
    # TRẢ-LỜI-TRUY-VẤN: k phép nhân, k - 1 phép cộng mỗi trang ứng viên
    dem = DemPhepToan()
    R = [{i: SoDem(F(k + 1, 10), dem) for i in "ABCD"} for k in range(3)]
    tra_loi_truy_van(R, [F(1, 3)] * 3, "ABCD")
    assert dem.lay("tra_loi_truy_van", "nhan") == 4 * 3 and dem.lay("tra_loi_truy_van", "cong") == 4 * 2
    bao("Chi phí (bộ đếm): mỗi vòng MỘT-VÒNG l phép cộng, ĐỘ-THAY-ĐỔI n phép trừ; phần bù và dịch "
        "chuyển 4n + 3 phép (hai phép nhân-cộng mỗi trang); HITS 2l phép cộng, 2n phép chia; "
        "ghép k phép nhân, k - 1 phép cộng mỗi trang")


def mot_vong_bu_theo_v(G, r, beta, v):
    """Một vòng của quy tắc bù theo v (Ví dụ 04.6): beta M_0 r + beta delta(r) v + (1 - beta) v."""
    delta = tong_nut_cut(G, r)
    z = mot_vong(G, r)
    return {i: beta * z[i] + beta * delta * v[i] + (1 - beta) * v[i] for i in G}


def kiem_muc_3():
    G = do_thi_bon_trang()
    # Mệnh đề 04.8 trên đồ thị ngẫu nhiên
    rng = random.Random(6)
    for _ in range(25):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.4, rng)
        vs = [phan_phoi_ngau_nhien(H, rng) for _ in range(3)]
        w = [F(rng.randint(1, 9)) for _ in range(3)]
        w = [x / sum(w) for x in w]
        v = {i: sum(wk * vk[i] for wk, vk in zip(w, vs)) for i in H}
        ghep = {i: sum(wk * giai_theo_chu_de(H, B45, vk)[i] for wk, vk in zip(w, vs)) for i in H}
        assert ghep == giai_theo_chu_de(H, B45, v)
    # Ví dụ 04.6: biến thể C cụt, beta = 1/2
    Gc, b2 = bien_the_c_cut(), F(1, 2)
    vA, vC, vAC = vec(1, 0, 0, 0), vec(0, 0, 1, 0), vec(F(1, 2), 0, F(1, 2), 0)
    rA = giai_theo_chu_de(Gc, b2, vA, bu_theo_v=True)
    rC = giai_theo_chu_de(Gc, b2, vC, bu_theo_v=True)
    rAC = giai_theo_chu_de(Gc, b2, vAC, bu_theo_v=True)
    assert rA == vec(F(3, 5), F(2, 15), F(2, 15), F(2, 15)) and rC == vec(0, 0, 1, 0)
    assert mot_vong_bu_theo_v(Gc, rA, b2, vA) == rA and mot_vong_bu_theo_v(Gc, rC, b2, vC) == rC
    assert (rA["A"] + rC["A"]) / 2 == F(3, 10)
    assert rAC == vec(F(18, 47), F(4, 47), F(21, 47), F(4, 47)) and round(18 / 47, 3) == 0.383
    assert mot_vong_bu_theo_v(Gc, rAC, b2, vAC) == rAC
    assert b2 * (F(1, 3) * F(18, 47) + F(1, 2) * F(4, 47)) == F(4, 47)
    assert (b2 * F(21, 47) + b2) * b2 == F(68, 188) == F(17, 47)
    uA, uC = giai_theo_chu_de(Gc, b2, vA), giai_theo_chu_de(Gc, b2, vC)
    assert uA == vec(F(5, 9), F(4, 27), F(4, 27), F(4, 27))
    assert uC == vec(F(1, 9), F(7, 54), F(17, 27), F(7, 54))
    tb = {i: (uA[i] + uC[i]) / 2 for i in Gc}
    assert tb == giai_theo_chu_de(Gc, b2, vAC) == vec(F(1, 3), F(5, 36), F(7, 18), F(5, 36))
    # Ví dụ 04.7
    R1 = vec(F(12, 35), F(16, 105), F(37, 105), F(16, 105))
    R2 = vec(F(9, 35), F(59, 210), F(19, 105), F(59, 210))
    assert giai_theo_chu_de(G, B45, v_S(G, {"C"})) == R1
    assert B45 * (F(1, 3) * F(12, 35) + F(1, 2) * F(16, 105)) + F(1, 5) == F(16, 105) + F(21, 105) == F(37, 105)
    assert giai_theo_chu_de(G, B45, v_S(G, {"B", "D"})) == R2
    xep = tra_loi_truy_van([R1, R2], [F(1, 2), F(1, 2)], "ABCD")
    assert xep == [("A", F(3, 10)), ("C", F(4, 15)), ("B", F(13, 60)), ("D", F(13, 60))]
    assert [round(float(s), 3) for _, s in xep] == [0.300, 0.267, 0.217, 0.217]
    assert max(R1, key=R1.get) == "C" and R2["B"] == R2["D"] == max(R2.values())
    assert 4 * (2 * 2 - 1) == 12
    v = vec(0, F(1, 4), F(1, 2), F(1, 4))
    assert {i: (v_S(G, {"C"})[i] + v_S(G, {"B", "D"})[i]) / 2 for i in G} == v
    assert giai_theo_chu_de(G, B45, v) == dict(xep)
    assert B45 * (F(1, 2) * F(13, 60) + F(4, 15)) == B45 * F(45, 120) == F(3, 10)
    # Mệnh đề 04.10 và các số trên Web
    assert round(16 * 86 * 1.5e10 / 1e13, 2) == 2.06 and 8 * 16 * 10 ** 9 == 1.28e11
    assert 1000 * (2 * 16 - 1) == 31_000
    # Bài tập 04.2
    rAC = giai_theo_chu_de(G, B45, vec(F(1, 2), 0, F(1, 2), 0))
    assert rAC == vec(F(27, 70), F(6, 35), F(19, 70), F(6, 35))
    rA4 = vec(F(3, 7), F(4, 21), F(4, 21), F(4, 21))
    assert rA4 == {i: F(x, 105) for i, x in vec(45, 20, 20, 20).items()}
    assert R1 == {i: F(x, 105) for i, x in vec(36, 16, 37, 16).items()}
    assert {i: (rA4[i] + R1[i]) / 2 for i in G} == rAC == {i: F(x, 210) for i, x in vec(81, 36, 57, 36).items()}
    assert F(2, 5) * F(6, 35) + B45 * F(19, 70) + F(1, 5) * F(1, 2) == F(12, 175) + F(38, 175) + F(1, 10)
    assert F(2, 7) + F(1, 10) == F(27, 70)
    r, _ = pagerank_theo_chu_de(G, 0.8, vec(0.5, 0.0, 0.5, 0.0), 1e-12, 1000)
    assert gan(r, rAC, 1e-9)
    # câu hỏi tự kiểm tra Mục 3
    assert dict(tra_loi_truy_van([R1, R2], [F(1, 4), F(3, 4)], "C"))["C"] == F(47, 210)
    assert 500 * (2 * 16 - 1) == 15_500
    R1_nua = giai_theo_chu_de(G, F(1, 2), v_S(G, {"C"}))
    s = {i: (R1_nua[i] + R2[i]) / 2 for i in G}
    for beta in (F(1, 2), B45):
        assert s != giai_theo_chu_de(G, beta, v)
    bao("Mục 3: ghép đúng trên 25 đồ thị ngẫu nhiên; bù theo v: 3/10 so với 18/47; bù theo u: "
        "(1/3, 5/36, 7/18, 5/36); Ví dụ 04.7: A 3/10, C 4/15, B = D 13/60, 12 phép toán; "
        "Bài tập 04.2 (27/70, 6/35, 19/70, 6/35); 2.06e13, 31000, 47/210, 15500")


def kiem_muc_4():
    G7, T = do_thi_bay_trang(), {"B", "D"}
    # Ví dụ 04.10: ba vòng đầu
    vT = phan_phoi_deu(G7, T, F(1))
    assert vT == vec7(0, F(1, 2), 0, F(1, 2), 0, 0, 0)
    bang = [vec7(F(1, 5), F(3, 10), F(1, 5), F(3, 10), 0, 0, 0),
            vec7(F(1, 5), F(41, 150), F(13, 75), F(41, 150), F(2, 25), 0, 0),
            vec7(F(67, 375), F(197, 750), F(61, 375), F(197, 750), F(26, 375), F(4, 125), F(4, 125))]
    Delta = [F(4, 5), F(4, 25), F(16, 125), F(176, 1875)]
    r = dict(vT)
    for t in range(3):
        r_moi = mot_vong_theo_chu_de(G7, r, B45, vT)
        assert r_moi == bang[t] and do_thay_doi(r, r_moi) == Delta[t]
        r = r_moi
    assert mot_vong(G7, bang[0])["Y"] == F(1, 10) and B45 * F(1, 10) == F(2, 25)
    assert B45 * (F(1, 2) * F(3, 10) + F(1, 2) * F(1, 5)) == F(1, 5)
    assert B45 * F(1, 2) * F(2, 25) == F(4, 125)
    rho = vec7(F(21, 145), F(67, 290), F(19, 145), F(67, 290), F(38, 261), F(76, 1305), F(76, 1305))
    assert giai_theo_chu_de(G7, B45, vT) == rho and mot_vong_theo_chu_de(G7, rho, B45, vT) == rho
    assert lam_tron(rho) == vec7(0.145, 0.231, 0.131, 0.231, 0.146, 0.058, 0.058)
    assert B45 * (F(1, 2) * F(19, 145) + 2 * F(76, 1305)) == B45 * F(171 + 304, 2610) == F(38, 261)
    # hàm trustrank
    assert do_thay_doi(bang[2], mot_vong_theo_chu_de(G7, bang[2], B45, vT)) == Delta[3]
    rho3, so_vong = trustrank(G7, T, B45, 0, 3)
    assert so_vong == 3 and rho3 == bang[2] and rho3["Y"] == F(26, 375)
    rho_thuc, so_vong = trustrank(G7, T, 0.8, 1e-8, 1000, 1.0)
    assert so_vong == 74 and gan(rho_thuc, rho, 1e-7)
    # Mệnh đề 04.17, Ví dụ 04.11
    x_rho = B45 * F(1, 2) * rho["C"]
    assert x_rho == F(38, 725)
    assert trustrank_trang_dich(x_rho, 2, B45) == (F(38, 261), F(76, 1305))
    assert F(38, 725) * F(25, 9) == F(38, 261) and F(2, 5) * F(38, 261) == F(76, 1305)
    assert F(8, 63) + F(5, 63) == F(13, 63) and round(13 / 63, 3) == 0.206
    assert F(190, 1827) + F(13, 63) == F(190 + 377, 1827) == F(567, 1827) == F(9, 29)
    # Mệnh đề 04.17 trên các cụm ngẫu nhiên: y_rho không phụ thuộc m khi x_rho giữ nguyên
    G4 = do_thi_bon_trang()
    for m in range(1, 5):
        H = {p: list(q) for p, q in G4.items()}
        H["C"].append("Y")
        H["Y"] = [f"P{k}" for k in range(1, m + 1)]
        for k in range(1, m + 1):
            H[f"P{k}"] = ["Y"]
        rho_H = giai_theo_chu_de(H, B45, phan_phoi_deu(H, T, F(1)))
        assert trustrank_trang_dich(B45 * rho_H["C"] / 2, m, B45) == (rho_H["Y"], rho_H["P1"])
        assert rho_H["Y"] == F(38, 261)
    # thứ tự TrustRank tăng dần và ngưỡng 0.16
    thu_tu = sorted(BAY, key=lambda i: rho[i])
    assert thu_tu[:2] == ["P1", "P2"] and thu_tu[2:5] == ["C", "A", "Y"]
    assert [p for p in BAY if rho[p] < 0.16] == ["A", "C", "Y", "P1", "P2"]
    # Bài tập 04.3
    rhoB = giai_theo_chu_de(G4, B45, vec(0, 1, 0, 0))
    assert rhoB == vec(F(66, 245), F(263, 735), F(116, 735), F(158, 735))
    assert rhoB == {i: F(x, 735) for i, x in vec(198, 263, 116, 158).items()}
    assert rhoB["C"] == rhoB["B"] - F(1, 5) and rhoB["B"] == F(4, 9) * rhoB["A"] + F(5, 21)
    assert rhoB["A"] == F(6, 5) * rhoB["B"] - F(4, 25)
    assert F(2, 7) - F(4, 25) == F(22, 175) and F(7, 15) * rhoB["A"] == F(22, 175)
    assert max(rhoB, key=rhoB.get) == "B" and min(rhoB, key=rhoB.get) == "C"
    # Mệnh đề 04.12 với x = 0 khi bỏ C -> Y: Y = 13/63, trang hỗ trợ 1/9
    assert diem_trang_dich(F(0), 2, 7, B45) == (F(13, 63), F(1, 9))
    # câu hỏi tự kiểm tra Mục 4: T = {A}, P1 dương lần đầu sau 3 vòng với 16/375
    vA7 = phan_phoi_deu(G7, {"A"}, F(1))
    dau = [vA7]
    for _ in range(3):
        dau.append(mot_vong_theo_chu_de(G7, dau[-1], B45, vA7))
    assert (dau[1]["C"], dau[2]["Y"], dau[3]["P1"]) == (F(4, 15), F(8, 75), F(16, 375))
    assert dau[2]["P1"] == 0 < dau[3]["P1"]
    assert bang[1]["P1"] == 0 and bang[2]["P1"] == F(4, 125)
    assert trustrank_trang_dich(F(38, 725), 100, B45)[0] == F(38, 261)
    assert rho["Y"] > rho["A"] > rho["C"]
    bao("Mục 4: Ví dụ 04.10 rho^1..rho^3, Delta = 4/5, 4/25, 16/125; rho = (21/145, 67/290, 19/145, "
        "67/290, 38/261, 76/1305, 76/1305); Delta_3 = 176/1875; trustrank(..., 0, 3) cho Y = 26/375; 74 vòng số thực; T = {A}: 16/375; "
        "x_rho = 38/725, y_rho = 38/261; Bài tập 04.3 (198, 263, 116, 158)/735")


def kiem_muc_5():
    G7, T = do_thi_bay_trang(), {"B", "D"}
    r = giai_pagerank(G7, B45)
    rho = giai_theo_chu_de(G7, B45, phan_phoi_deu(G7, T, F(1)))
    s = {i: 1 - rho[i] / r[i] for i in G7}
    # Ví dụ 04.12
    ti_so = vec7(F(7, 5), F(469, 190), F(7, 5), F(469, 190), F(38, 81), F(532, 1395), F(532, 1395))
    assert {i: rho[i] / r[i] for i in G7} == ti_so
    assert s == vec7(F(-2, 5), F(-279, 190), F(-2, 5), F(-279, 190), F(43, 81), F(863, 1395), F(863, 1395))
    assert lam_tron(s, 2) == vec7(-0.40, -1.47, -0.40, -1.47, 0.53, 0.62, 0.62)
    assert [i for i in BAY if s[i] > 0] == ["Y", "P1", "P2"]
    assert F(21, 145) * F(29, 3) == F(609, 435) == F(7, 5) and F(38, 261) * F(29, 9) == F(38, 81)
    s_thuc = khoi_luong_rac(G7, T, 0.8, 1e-12, 1000, 1.0)
    assert gan(s_thuc, s, 1e-9)
    # Mệnh đề 04.21 trên đồ thị bảy trang và đồ thị ngẫu nhiên
    assert sum(r[i] * s[i] for i in G7) == 0 and all(x <= 1 for x in s.values())
    rng = random.Random(8)
    for _ in range(25):
        H = do_thi_ngau_nhien(rng.randint(2, 6), 0.4, rng)
        T_H = set(rng.sample(list(H), rng.randint(1, len(H))))
        r_H = giai_pagerank(H, B45)
        rho_H = giai_theo_chu_de(H, B45, phan_phoi_deu(H, T_H, F(1)))
        s_H = {i: 1 - rho_H[i] / r_H[i] for i in H}
        assert sum(r_H[i] * s_H[i] for i in H) == 0 and min(s_H.values()) <= 0
        assert all(x <= 1 for x in s_H.values()) and min(r_H.values()) >= F(1, 5) / len(H)
    # Nhận xét 04.22
    G4 = do_thi_bon_trang()
    r4, r4_1 = giai_pagerank(G4, B45), giai_pagerank(G4, 1)
    assert giai_theo_chu_de(G4, B45, phan_phoi_deu(G4, set(G4), F(1))) == r4
    assert r4_1 == vec(F(1, 3), F(2, 9), F(2, 9), F(2, 9)) and 1 - r4["A"] / r4_1["A"] == F(1, 28)
    rhoBD = giai_theo_chu_de(G4, B45, v_S(G4, {"B", "D"}))
    s_tron = {i: 1 - rhoBD[i] / r4_1[i] for i in G4}
    assert (s_tron["A"], s_tron["B"], s_tron["C"]) == (F(8, 35), F(-37, 140), F(13, 70))
    assert lam_tron(s_tron) == vec(0.229, -0.264, 0.186, -0.264)
    assert {i: 1 - rhoBD[i] / r4[i] for i in G4} == vec(F(1, 5), F(-23, 95), F(1, 5), F(-23, 95))
    # Bài tập 04.4
    rhoB = giai_theo_chu_de(G4, B45, vec(0, 1, 0, 0))
    sB = {i: 1 - rhoB[i] / r4[i] for i in G4}
    assert sB == vec(F(17, 105), F(-387, 665), F(201, 665), F(33, 665))
    assert lam_tron(sB) == vec(0.162, -0.582, 0.302, 0.050)
    assert rhoB["A"] / r4["A"] == F(66, 245) * F(28, 9) == F(88, 105)
    assert max(sB, key=sB.get) == "C" and all(abs(x) < abs(x - 1) for x in sB.values())
    assert F(9, 28) * F(17, 105) == F(153, 2940) == -F(19, 84) * F(-387 + 201 + 33, 665)
    sB4 = khoi_luong_rac(G4, {"B"}, 0.8, 1e-12, 1000, 1.0)
    assert gan(sB4, sB, 1e-9)
    # câu hỏi tự kiểm tra Mục 5
    rhoY = giai_theo_chu_de(G7, B45, phan_phoi_deu(G7, {"B", "D", "Y"}, F(1)))
    assert rhoY["Y"] == F(221, 783) and rhoY["Y"] / r["Y"] == F(221, 243)
    assert 1 - rhoY["Y"] / r["Y"] == F(22, 243) and round(22 / 243, 2) == 0.09
    s_V = {i: 1 - giai_theo_chu_de(G7, B45, phan_phoi_deu(G7, set(G7), F(1)))[i] / r[i] for i in G7}
    assert all(x == 0 for x in s_V.values())
    assert all(1 - rhoY[i] / r[i] == F(1, 15) for i in ("A", "C"))
    assert rho["B"] / r["B"] == F(469, 190) > 2 and round(469 / 190, 2) == 2.47
    PR, TR = 86 * (4e9 + 1e10), 86 * (5e9 + 1e10)
    assert (round(PR / 1e12, 3), round(TR / 1e12, 2)) == (1.204, 1.29)
    assert round((PR + TR + 2e9) / 1e12, 2) == 2.50 and round(2 * (PR + TR + 2e9) / 1e12, 2) == 4.99
    assert round((PR + 2 * (TR + 2e9)) / 1e12, 2) == 3.79
    bao("Mục 5: Ví dụ 04.12 s = (-2/5, -279/190, -2/5, -279/190, 43/81, 863/1395, 863/1395); "
        "tổng r_i s_i = 0; Nhận xét 04.22: 1/28 (và MMDS Ví dụ 5.12: 8/35, -37/140, 13/70); "
        "Bài tập 04.4 (17/105, -387/665, 201/665, 33/665); s_Y = 22/243, A và C 1/15; 2.50e12, 4.99e12, 3.79e12")


def kiem_muc_6():
    G5 = do_thi_nam_trang()
    E5 = "ABCDE"
    # Ví dụ 04.13: bảng bốn lượt
    h0 = {i: F(1) for i in G5}
    tho = luot_uy_tin(G5, h0)
    assert tho == vec(1, 2, 2, 2, 1, khoa=E5)
    a1 = chuan_hoa_max(tho)
    assert a1 == vec(F(1, 2), 1, 1, 1, F(1, 2), khoa=E5)
    tho = luot_trung_tam(G5, a1)
    assert tho == vec(3, F(3, 2), F(1, 2), 2, 0, khoa=E5)
    h1 = chuan_hoa_max(tho)
    assert h1 == vec(1, F(1, 2), F(1, 6), F(2, 3), 0, khoa=E5)
    assert do_thay_doi_max(h0, h1) == 1 == abs(h1["E"] - h0["E"])
    tho = luot_uy_tin(G5, h1)
    assert tho == vec(F(1, 2), F(5, 3), F(5, 3), F(3, 2), F(1, 6), khoa=E5)
    a2 = chuan_hoa_max(tho)
    assert a2 == vec(F(3, 10), 1, 1, F(9, 10), F(1, 10), khoa=E5)
    tho = luot_trung_tam(G5, a2)
    assert tho == vec(F(29, 10), F(6, 5), F(1, 10), 2, 0, khoa=E5) and 1 + 1 + F(9, 10) == F(29, 10)
    h2 = chuan_hoa_max(tho)
    assert h2 == vec(1, F(12, 29), F(1, 29), F(20, 29), 0, khoa=E5)
    assert do_thay_doi_max(h1, h2) == F(23, 174) == abs(h2["C"] - h1["C"]) and round(23 / 174, 2) == 0.13
    assert max(h2, key=lambda i: abs(h2[i] - h1[i])) == "C"
    h3, a3, so_vong = hits(G5, 0, 3)
    assert a3 == vec(F(12, 49), 1, 1, F(41, 49), F(1, 49), khoa=E5)
    assert h3 == vec(1, F(53, 139), F(1, 139), F(98, 139), 0, khoa=E5)
    h, a, so_vong = hits(G5, 0, 2)
    assert (h, a, so_vong) == (h2, a2, 2) and h["B"] == F(12, 29) and a["D"] == F(9, 10)
    assert hits(G5, 1e-3, 100, 1.0)[2] == 7
    # Mệnh đề 04.26, Bổ đề 04.27 trên đồ thị ngẫu nhiên có ít nhất một liên kết
    rng = random.Random(9)
    for _ in range(30):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.35, rng)
        if not any(H.values()):
            continue
        L = ma_tran_ke(H)
        x = [F(1)] * len(H)
        h = {i: F(1) for i in H}
        for t in range(1, 6):
            a = chuan_hoa_max(luot_uy_tin(H, h))
            h = chuan_hoa_max(luot_trung_tam(H, a))
            x = nhan_LLT(L, x)
            assert list(h.values()) == [xi / max(x) for xi in x]
            assert max(a.values()) == 1 == max(h.values()) and min(a.values()) >= 0
            assert all(a[j] > 0 for j in H if any(j in d for d in H.values()))
            assert all(h[i] > 0 for i in H if H[i])
    # Ví dụ 04.14
    L = ma_tran_ke(G5)
    LLT = [[sum(L[i][k] * L[j][k] for k in range(5)) for j in range(5)] for i in range(5)]
    assert LLT == [[3, 1, 0, 2, 0], [1, 2, 0, 0, 0], [0, 0, 1, 0, 0], [2, 0, 0, 2, 0], [0, 0, 0, 0, 0]]
    for nu, x in ((2, [0, -2, 0, 1, 0]), (1, [0, 0, 1, 0, 0]), (0, [0, 0, 0, 0, 1])):
        assert nhan_LLT(L, x) == [nu * xi for xi in x]
    can = math.sqrt(21)
    lam1 = (5 + can) / 2
    assert round(lam1, 3) == 4.791 and abs(lam1 ** 2 - 5 * lam1 + 1) < 1e-12
    assert abs(lam1 - (3 + 5 / (lam1 - 2))) < 1e-12
    # đa thức đặc trưng nu (nu - 1)(nu - 2)(nu^2 - 5 nu + 1): các trị riêng 0, 1, 2, (5 +- sqrt 21)/2
    for nu in (0, 1, 2, (5 - can) / 2, lam1):
        M = [[LLT[i][j] - (nu if i == j else 0) for j in range(5)] for i in range(5)]
        assert abs(dinh_thuc(M)) < 1e-9
    assert sum(LLT[i][i] for i in range(5)) == 8 == 0 + 1 + 2 + 5
    h_sao = [1, (can - 1) / 10, 0, (can - 1) / 5, 0]
    assert all(abs(y - lam1 * x) < 1e-12 for x, y in zip(h_sao, nhan_LLT(L, h_sao)))
    assert abs(lam1 - 2 - (1 + can) / 2) < 1e-12
    assert [round(x, 3) for x in h_sao] == [1, 0.358, 0, 0.717, 0]
    LTh = [sum(L[i][j] * h_sao[i] for i in range(5)) for j in range(5)]
    a_sao = [x / max(LTh) for x in LTh]
    assert all(abs(x - y) < 1e-12 for x, y in zip(a_sao, [(5 - can) / 2, 1, 1, (can - 3) / 2, 0]))
    assert [round(x, 3) for x in a_sao] == [0.209, 1, 1, 0.791, 0]
    assert round(3 + 0.358 + 2 * 0.717, 3) == 4.792
    assert [round(float(x), 3) for x in h3.values()] == [1, 0.381, 0.007, 0.705, 0]
    h_thuc, a_thuc, _ = hits(G5, 1e-12, 1000, 1.0)
    assert gan(h_thuc, dict(zip(E5, h_sao)), 1e-9) and gan(a_thuc, dict(zip(E5, a_sao)), 1e-9)
    # Ví dụ 04.15: hai liên kết rời nhau
    G2 = hai_canh_roi()
    L2 = ma_tran_ke(G2)
    assert [[sum(L2[i][k] * L2[j][k] for k in range(4)) for j in range(4)] for i in range(4)] == \
        [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]
    assert hits_tu(G2, vec(1, 1, 1, 1), 4) == [vec(1, 0, 1, 0)] * 4
    assert hits_tu(G2, vec(1, 1, F(1, 2), 1), 4) == [vec(1, 0, F(1, 2), 0)] * 4
    # Mệnh đề 04.29 và sai số qua các vòng
    assert 8 * 10 ** 9 + 2 * 10 ** 10 == 2.8e10 == 2 * (4 * 10 ** 9 + 10 ** 10)
    sai_so = []
    for t in range(1, 11):
        h, _, _ = hits(G5, 0, t, 1.0)
        sai_so.append(max(abs(h[i] - x) for i, x in zip(E5, h_sao)))
    assert [round(e, 3) for e in sai_so[:3]] == [0.167, 0.056, 0.023]
    assert all(abs(sai_so[t + 1] / sai_so[t] - 0.42) < 0.01 for t in range(2, 9))
    assert abs(2 / lam1 - (5 - can)) < 1e-12 and round(5 - can, 3) == 0.417
    # Bài tập 04.5
    G4 = do_thi_bon_trang()
    a = luot_uy_tin(G4, {i: F(1) for i in G4})
    assert a == vec(2, 2, 2, 2)
    a1 = chuan_hoa_max(a)
    assert a1 == vec(1, 1, 1, 1) and luot_trung_tam(G4, a1) == vec(3, 2, 1, 2)
    h1 = chuan_hoa_max(luot_trung_tam(G4, a1))
    assert h1 == vec(1, F(2, 3), F(1, 3), F(2, 3))
    assert luot_uy_tin(G4, h1) == vec(1, F(5, 3), F(5, 3), F(5, 3))
    h2_4, a2_4, _ = hits(G4, 0, 2)
    assert a2_4 == vec(F(3, 5), 1, 1, 1) and luot_trung_tam(G4, a2_4) == vec(3, F(8, 5), F(3, 5), 2)
    assert h2_4 == vec(1, F(8, 15), F(1, 5), F(2, 3))
    L4 = ma_tran_ke(G4)
    LLT4 = [[sum(L4[i][k] * L4[j][k] for k in range(4)) for j in range(4)] for i in range(4)]
    assert LLT4 == [[3, 1, 0, 2], [1, 2, 1, 0], [0, 1, 1, 0], [2, 0, 0, 2]]
    def f(nu):
        return nu ** 3 - 8 * nu ** 2 + 17 * nu - 8
    for nu in (0.0, 0.5, 1.3, 3.7, 6.0):
        M = [[LLT4[i][j] - (nu if i == j else 0) for j in range(4)] for i in range(4)]
        assert abs(dinh_thuc(M) - (nu ** 4 - 8 * nu ** 3 + 17 * nu ** 2 - 8 * nu)) < 1e-9
    assert f(4) == -4 and f(5) == 2
    lam = chia_doi(f, 4.0, 5.0)
    assert round(lam, 4) == 4.8136
    nghiem = sorted([chia_doi(f, 0.0, 1.0), chia_doi(f, 2.0, 3.0), lam])
    assert [round(x, 4) for x in nghiem] == [0.6571, 2.5293, 4.8136]
    hD, hB = 2 / (lam - 2), (lam - 1) / (lam ** 2 - 3 * lam + 1)
    hC = hB / (lam - 1)
    assert (round(hD, 4), round(hB, 4), round(hC, 4)) == (0.7108, 0.3919, 0.1028)
    # ghi chú ghi 9.7299 (cắt bớt); làm tròn bốn chữ số là 9.7300 (báo cáo ra-v1-goi-ma.md)
    assert round(lam ** 2 - 3 * lam + 1, 4) == 9.73 and math.floor((lam ** 2 - 3 * lam + 1) * 1e4) == 97299
    h_sao4 = [1, hB, hC, hD]
    assert all(abs(y - lam * x) < 1e-9 for x, y in zip(h_sao4, nhan_LLT(L4, h_sao4)))
    LTh = [sum(L4[i][j] * h_sao4[i] for i in range(4)) for j in range(4)]
    assert [round(x, 4) for x in LTh] == [0.4947, 1.7108, 1.7108, 1.3919]
    assert [round(x / max(LTh), 4) for x in LTh] == [0.2892, 1, 1, 0.8136]
    assert round(3 + 0.3919 + 2 * 0.7108, 4) == 4.8135
    assert nhan_LLT(L4, [1, 1, 1, 1]) == [6, 4, 2, 4] and nhan_LLT(L4, [6, 4, 2, 4]) == [30, 16, 6, 20]
    # câu hỏi tự kiểm tra Mục 6
    G5a = do_thi_nam_trang()
    G5a["C"] = []
    assert luot_uy_tin(G5a, {i: F(1) for i in G5a}) == vec(1, 2, 2, 2, 0, khoa=E5)
    assert hits(G5a, 0, 1)[:2] == (vec(1, F(1, 2), 0, F(2, 3), 0, khoa=E5), vec(F(1, 2), 1, 1, 1, 0, khoa=E5))
    G5b = do_thi_nam_trang()
    G5b["E"] = ["A"]
    assert luot_uy_tin(G5b, {i: F(1) for i in G5b}) == vec(2, 2, 2, 2, 1, khoa=E5)
    a1b = chuan_hoa_max(luot_uy_tin(G5b, {i: F(1) for i in G5b}))
    assert a1b == vec(1, 1, 1, 1, F(1, 2), khoa=E5)
    assert luot_trung_tam(G5b, a1b) == vec(3, 2, F(1, 2), 2, 1, khoa=E5)
    assert hits(G5b, 0, 1)[0] == vec(1, F(2, 3), F(1, 6), F(2, 3), F(1, 3), khoa=E5)
    assert nhan_LLT(L, [1] * 5) == [6, 3, 1, 4, 0] and nhan_LLT(L, [6, 3, 1, 4, 0]) == [29, 12, 1, 20, 0]
    assert [F(x, 29) for x in (29, 12, 1, 20, 0)] == list(h2.values())
    # các câu hỏi cũ (a^3 từ h^2; đồ thị không có liên kết) vẫn được kiểm
    assert luot_uy_tin(G5, h2) == vec(F(12, 29), F(49, 29), F(49, 29), F(41, 29), F(1, 29), khoa=E5)
    assert 1 + F(20, 29) == F(49, 29)
    try:
        hits(khong_lien_ket(3), 0, 1)
        raise AssertionError("đồ thị không có liên kết phải gây phép chia cho 0")
    except ZeroDivisionError:
        pass
    assert luot_uy_tin(khong_lien_ket(3), {1: 1, 2: 1, 3: 1}) == {1: 0, 2: 0, 3: 0}
    bao("Mục 6: Ví dụ 04.13 a^1, h^1, a^2, h^2, Delta = 1 và 23/174, a^3, h^3; 7 vòng số thực; "
        "h^t = N((L L^T)^t 1); lambda_1 = 4.791, h*, a*; sai số 0.167, 0.056, 0.023, tỷ số 0.42; "
        "Ví dụ 04.15; Bài tập 04.5: lambda_1 = 4.8136, h* = (1, 0.3919, 0.1028, 0.7108)")


def dinh_thuc(M):
    """Định thức bằng khử Gauss trên số thực (ma trận nhỏ)."""
    M = [list(map(float, hang)) for hang in M]
    n, d = len(M), 1.0
    for c in range(n):
        p = max(range(c, n), key=lambda h: abs(M[h][c]))
        if abs(M[p][c]) < 1e-300:
            return 0.0
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for h in range(c + 1, n):
            k = M[h][c] / M[c][c]
            M[h] = [x - k * y for x, y in zip(M[h], M[c])]
    return d


def kiem_doc_them():
    G5 = do_thi_nam_trang()
    L = ma_tran_ke(G5)
    can = math.sqrt(21)
    lam1 = (5 + can) / 2
    kappa = 2 / lam1
    assert round(kappa, 4) == 0.4174
    h_sao = [1, (can - 1) / 10, 0, (can - 1) / 5, 0]
    do_dai = math.sqrt(sum(x * x for x in h_sao))
    psi1 = [x / do_dai for x in h_sao]
    assert [round(x, 4) for x in psi1] == [0.7805, 0.2796, 0, 0.5592, 0]
    eta = sum(psi1) / math.sqrt(5)
    assert round(eta, 4) == 0.7242
    t_min = math.log(eta * 1e-3) / math.log(kappa)
    assert round(t_min, 1) == 8.3 and math.ceil(t_min) == 9
    assert round(kappa ** 9 / eta * 1e4, 1) == 5.3 and round(kappa ** 8 / eta * 1e3, 2) == 1.27
    # thành phần của z_9 vuông góc với psi_1
    z = [1 / math.sqrt(5)] * 5
    for _ in range(9):
        z = nhan_LLT(L, z)
        chuan = math.sqrt(sum(x * x for x in z))
        z = [x / chuan for x in z]
    tich = sum(x * y for x, y in zip(z, psi1))
    vuong_goc = math.sqrt(sum((x - tich * y) ** 2 for x, y in zip(z, psi1)))
    assert round(vuong_goc * 1e4, 1) == 1.1
    bao(f"Đọc thêm: kappa = 0.4174, psi_1 = (0.7805, 0.2796, 0, 0.5592, 0), eta = 0.7242, 9 vòng; "
        f"thành phần vuông góc sau 9 vòng {vuong_goc:.2e}")


def kiem_tinh_huong():
    # Tình huống 04.1
    assert round(16 * 86 * (5e9 + 1e10) / 1e13, 2) == 2.06 and 16 * 86 == 1376
    assert 8 * 16 * 10 ** 9 == 1.28e11 and 1000 * 31 == 31_000
    # Tình huống 04.2: T = {B} và T = {B, D}
    G7 = do_thi_bay_trang()
    r = giai_pagerank(G7, B45)
    def s_cua(T):
        rho = giai_theo_chu_de(G7, B45, phan_phoi_deu(G7, T, F(1)))
        return rho, {i: 1 - rho[i] / r[i] for i in G7}
    rhoB, sB = s_cua({"B"})
    assert sB == vec7(F(-23, 35), F(-224, 95), F(-21, 95), F(-79, 95), F(335, 567), F(931, 1395), F(931, 1395))
    assert lam_tron(sB, 2) == vec7(-0.66, -2.36, -0.22, -0.83, 0.59, 0.67, 0.67)
    _, sBD = s_cua({"B", "D"})
    for s in (sB, sBD):
        assert [i for i in BAY if s[i] > 0] == ["Y", "P1", "P2"]
    assert all(sBD[i] < sB[i] for i in ("Y", "P1", "P2"))
    assert rhoB["Y"] == F(8, 63) and rhoB["C"] == F(4, 35) and rhoB["Y"] > rhoB["C"]
    assert (round(8 / 63, 3), round(4 / 35, 3)) == (0.127, 0.114)
    sB_thuc = khoi_luong_rac(G7, {"B"}, 0.8, 1e-12, 1000, 1.0)
    assert gan(sB_thuc, sB, 1e-9)
    # Tình huống 04.3: T = {C}
    rhoC, sC = s_cua({"C"})
    assert rhoC["Y"] == F(74, 261) and rhoC["C"] == F(37, 145) and max(rhoC, key=rhoC.get) == "Y"
    assert (round(74 / 261, 3), round(37 / 145, 3)) == (0.284, 0.255)
    assert sC == vec7(F(-1, 5), F(39, 95), F(-164, 95), F(39, 95), F(7, 81), F(359, 1395), F(359, 1395))
    assert lam_tron(sC, 2) == vec7(-0.20, 0.41, -1.73, 0.41, 0.09, 0.26, 0.26)
    assert sorted(BAY, key=lambda i: -sC[i])[:2] == ["B", "D"]
    assert B45 * F(1, 2) * rhoC["C"] == F(74, 725)
    # Tóm tắt chương: hệ số khuếch đại khoảng 3.6 với beta = 0.85
    assert round(1 / (1 - 0.85 ** 2), 1) == 3.6
    # câu hỏi ôn cuối chương
    assert giai_theo_chu_de(G7, B45, phan_phoi_deu(G7, {"B", "D"}, F(1)))["Y"] == F(38, 261)
    assert round(38 / 261, 3) == 0.146
    assert round((86 * (9e9 + 2e10) + 2e9) / 1e12, 2) == 2.50 and round(86 * 2.8e10 / 1e12, 2) == 2.41
    bao("Tình huống: 2.06e13, 1376 công việc, 1.28e11 byte; T = {B}: s = (-23/35, -224/95, "
        "-21/95, -79/95, 335/567, 931/1395, 931/1395), rho_Y = 8/63 > rho_C = 4/35; T = {C}: "
        "rho_Y = 74/261, s = (-1/5, 39/95, -164/95, 39/95, 7/81, 359/1395, 359/1395); "
        "ôn cuối chương 38/261, 2.50e12 so với 2.41e12")


def kiem_bai_tap_cung_co():
    """Bài tập 04.6–04.9 của exercises.md (MMDS 5.4.1, 5.5.2)."""
    G7 = do_thi_bay_trang()
    b, n, m = F(1, 35), 7, 2
    def bien_the(canh_ho_tro):
        H = {p: list(q) for p, q in G7.items()}
        for p in ("P1", "P2"):
            H[p] = canh_ho_tro(p)
        r = giai_pagerank(H, B45)
        return r, B45 * r["C"] / 2
    # Bài tập 04.6 (MMDS 5.4.1(a)): trang hỗ trợ chỉ trỏ tới chính nó; y = x + b
    r, x = bien_the(lambda p: [p])
    assert r["C"] == F(19, 203) and x == F(38, 1015)
    assert r["Y"] == F(67, 1015) == x + b and round(67 / 1015, 3) == 0.066
    assert r["P1"] == F(279, 1015) == (B45 * r["Y"] / m + b) / (1 - B45) and round(279 / 1015, 3) == 0.275
    # Bài tập 04.7 (MMDS 5.4.1(c)): khuyên và liên kết về trang đích
    r, x = bien_the(lambda p: [p, "Y"])
    assert x == F(38, 1015) and r["Y"] == F(317, 1421) and round(317 / 1421, 3) == 0.223
    assert r["Y"] == ((2 - B45) * (x + b) + B45 * m * b) / ((1 - B45) * (2 + B45))
    assert ((2 - B45) / ((1 - B45) * (2 + B45)), B45 / (2 + B45), (2 - B45) / (2 + B45)) == (F(15, 7), F(2, 7), F(3, 7))
    assert F(15, 7) * x + F(2, 7) * F(2, 7) + F(3, 7) * F(1, 7) == F(114, 1421) + F(4, 49) + F(3, 49)
    assert r["P1"] == F(279, 1421) == F(5, 6) * (B45 * r["Y"] + F(2, 35)) and round(279 / 1421, 3) == 0.196
    b85 = F(17, 20)
    assert (2 - b85) / ((1 - b85) * (2 + b85)) == F(460, 171) and b85 / (2 + b85) == F(17, 57)
    assert (round(460 / 171, 2), round(17 / 57, 2)) == (2.69, 0.30)
    # Bài tập 04.8 (MMDS 5.4.1(b)): trang hỗ trợ là nút cụt
    r, x = bien_the(lambda p: [])
    assert (r["C"], x, r["Y"], r["P1"]) == (F(475, 2843), F(190, 2843), F(335, 2843), F(279, 2843))
    assert (n - B45 * m, n - B45 * m - B45 ** 2) == (F(27, 5), F(119, 25)) and round(335 / 2843, 3) == 0.118
    assert r["Y"] == ((x + b) * (n - B45 * m) + B45 * m * b) / (n - B45 * m - B45 ** 2)
    assert r["Y"] == (F(27, 5) * x + F(1, 5)) * F(25, 119)
    assert F(2, 5) * r["Y"] + F(8, 35) * r["P1"] + b == r["P1"]
    nn, mm = 10 ** 9, 10 ** 6
    mau = nn - b85 * mm - b85 ** 2
    assert mau == F(9991499992775, 10 ** 4)
    assert round(float(b85 ** 2 / mau) * 1e10, 1) == 7.2 and round(float((1 - b85) / mau) * 1e10, 1) == 1.5
    # Bài tập 04.9 (MMDS 5.5.2): chuỗi có khuyên
    L = ma_tran_ke(chuoi_co_khuyen(6))
    assert [[sum(L[i][k] * L[j][k] for k in range(6)) for j in range(6)] for i in range(6)] == \
        [[(2, 1, 1, 1, 1, 0)[i] if i == j else 0 for j in range(6)] for i in range(6)]
    for so in range(3, 7):
        Gc = chuoi_co_khuyen(so)
        for t in range(1, 8):
            h, a, _ = hits(Gc, 0, t)
            assert list(h.values()) == [1] + [F(1, 2 ** t)] * (so - 2) + [0]
            assert list(a.values()) == [1, 1] + [F(1, 2 ** (t - 1))] * (so - 2)
    assert hits(chuoi_co_khuyen(2), 0, 3)[:2] == ({1: 1, 2: 0}, {1: 1, 2: 1})
    assert hits(chuoi_co_khuyen(1), 0, 3)[:2] == ({1: 1}, {1: 1})
    bao("Bài tập 04.6–04.9: y = 67/1015, 317/1421, 335/2843 và p = 279/1015, 279/1421, 279/2843; "
        "460/171, 17/57; chuỗi có khuyên h^t = (1, 2^-t, ..., 2^-t, 0), a^t = (1, 1, 2^-(t-1), ...)")


def kiem_thuc_hanh():
    """Bài tập 04.10, 04.11 của exercises.md (mục Thực hành)."""
    from ham_bai_03 import in_diem
    # Bài tập 04.10 (b): đồ thị bốn trang, 10 vòng
    G4 = do_thi_bon_trang()
    h, a, so_vong = hits(G4, 1e-3, 100, 1.0)
    assert so_vong == 10
    assert in_diem(h, 4) == "A=1.0000, B=0.3928, C=0.1033, D=0.7105"
    assert in_diem(a, 4) == "A=0.2907, B=1.0000, C=1.0000, D=0.8148"
    h_sao, _, _ = hits(G4, 1e-15, 1000, 1.0)
    _, a_sao, _ = hits(G4, 1e-15, 1000, 1.0)
    hieu_h = {i: abs(h[i] - h_sao[i]) for i in G4}
    hieu_a = {i: abs(a[i] - a_sao[i]) for i in G4}
    assert max(hieu_h, key=hieu_h.get) == "B" and max(hieu_a, key=hieu_a.get) == "A"
    assert in_diem({"B": h["B"]}, 5) == "B=0.39275" and in_diem({"B": h_sao["B"]}, 5) == "B=0.39194"
    assert in_diem({"A": a["A"]}, 5) == "A=0.29074" and in_diem({"A": a_sao["A"]}, 5) == "A=0.28917"
    assert round(0.39275 - 0.39194, 5) == round(hieu_h["B"], 5) == 0.00081
    assert round(0.29074 - 0.28917, 5) == round(hieu_a["A"], 5) == 0.00157 and hieu_a["A"] > 1e-3
    assert in_diem(h_sao, 4) == "A=1.0000, B=0.3919, C=0.1028, D=0.7108"
    assert in_diem(a_sao, 4) == "A=0.2892, B=1.0000, C=1.0000, D=0.8136"
    assert hits(G4, 0, 2)[:2] == (vec(1, F(8, 15), F(1, 5), F(2, 3)), vec(F(3, 5), 1, 1, 1))
    assert hits(chuoi_co_khuyen(4), 0, 3)[:2] == ({1: 1, 2: F(1, 8), 3: F(1, 8), 4: 0}, {1: 1, 2: 1, 3: F(1, 4), 4: F(1, 4)})
    # Bài tập 04.10 (c): chuỗi có khuyên, n = 1, ..., 5
    for so, so_vong_mong in ((1, 1), (2, 2), (3, 10), (4, 10), (5, 10)):
        h, a, so_vong = hits(chuoi_co_khuyen(so), 1e-3, 100, 1.0)
        assert so_vong == so_vong_mong
        if so >= 3:
            assert all(round(h[i], 4) == 0.0010 and round(a[i + 1], 4) == 0.0020 for i in range(2, so))
            assert h[1] == a[1] == a[2] == 1 and h[so] == 0
    assert hits(chuoi_co_khuyen(2), 1e-3, 100, 1.0)[:2] == ({1: 1.0, 2: 0.0}, {1: 1.0, 2: 1.0})
    assert 2 ** -9 > 1e-3 >= 2 ** -10 and round(2 ** -9, 5) == 0.00195 and round(2 ** -10, 5) == 0.00098
    # Bài tập 04.11 (a): bốn trang, T = {B}
    s = khoi_luong_rac(G4, {"B"}, 0.8, 1e-12, 1000, 1.0)
    assert in_diem(s, 3) == "A=0.162, B=-0.582, C=0.302, D=0.050"
    s_dung = vec(F(17, 105), F(-387, 665), F(201, 665), F(33, 665))
    sai = max(abs(s[i] - float(s_dung[i])) for i in G4)
    assert 1e-14 < sai < 1e-12
    # Bài tập 04.11 (b): bảy trang, T = {B, D} và T = {C}
    G7 = do_thi_bay_trang()
    thu_tu = {}
    for T, mong in (({"B", "D"}, (-0.40, -1.47, -0.40, -1.47, 0.53, 0.62, 0.62)),
                    ({"C"}, (-0.20, 0.41, -1.73, 0.41, 0.09, 0.26, 0.26))):
        s = khoi_luong_rac(G7, T, 0.8, 1e-12, 1000, 1.0)
        assert in_diem(s, 2) == ", ".join(f"{i}={x:.2f}" for i, x in zip(BAY, mong))
        thu_tu[frozenset(T)] = sorted(G7, key=lambda i: -s[i])
    assert thu_tu[frozenset("BD")][:3] in (["P1", "P2", "Y"], ["P2", "P1", "Y"])
    assert set(thu_tu[frozenset("BD")][3:5]) == {"A", "C"} and set(thu_tu[frozenset("BD")][5:]) == {"B", "D"}
    assert set(thu_tu[frozenset("C")][:2]) == {"B", "D"} and set(thu_tu[frozenset("C")][2:4]) == {"P1", "P2"}
    assert thu_tu[frozenset("C")][4:] == ["Y", "A", "C"]
    # Bài tập 04.11 (c)
    r = giai_pagerank(G7, B45)
    rhoC = giai_theo_chu_de(G7, B45, phan_phoi_deu(G7, {"C"}, F(1)))
    assert B45 * rhoC["C"] / 2 == F(74, 725) and F(74, 725) * F(25, 9) == F(74, 261) == rhoC["Y"]
    assert rhoC["B"] == rhoC["D"] == F(8, 145) and round(8 / 145, 3) == 0.055 and r["B"] == F(19, 203)
    sC = {i: 1 - rhoC[i] / r[i] for i in G7}
    so_hang = [r[i] * sC[i] for i in G7]
    assert so_hang == [F(-3, 145), F(39, 1015), F(-164, 1015), F(39, 1015), F(7, 261), F(359, 9135), F(359, 9135)]
    assert F(39, 1015) * 2 == F(78, 1015) and F(359, 9135) * 2 == F(718, 9135)
    assert (F(78, 1015) * 9135, F(7, 261) * 9135, F(718, 9135) * 9135) == (702, 245, 718)
    assert (F(3, 145) * 9135, F(164, 1015) * 9135) == (189, 1476) and 702 + 245 + 718 == 189 + 1476 == 1665
    assert sum(so_hang) == 0
    bao("Bài tập 04.10: 10 vòng, h = (1.0000, 0.3928, 0.1033, 0.7105), a = (0.2907, 1.0000, 1.0000, 0.8148), "
        "hiệu 0.00081 và 0.00157; chuỗi n = 1, ..., 5: 1, 2, 10, 10, 10 vòng; Bài tập 04.11: "
        "(0.162, -0.582, 0.302, 0.050), hai thứ tự trên đồ thị bảy trang, x_rho = 74/725, tổng 1665 - 1665 = 0")


def kiem_sinh_vien():
    """Kiểm luot_trung_tam của hits_sinh_vien.py rồi chạy HITS với hàm đó."""
    import hits_sinh_vien
    do_thi = [do_thi_nam_trang(), do_thi_bon_trang(), hai_canh_roi(), chuoi_co_khuyen(5)]
    try:
        for G in do_thi:
            a = chuan_hoa_max(luot_uy_tin(G, {i: F(1) for i in G}))
            a_goc = dict(a)
            ket_qua = hits_sinh_vien.luot_trung_tam(G, a)
            assert a == a_goc, "hàm đã sửa a"
            assert ket_qua == luot_trung_tam(G, a), f"sai trên đồ thị có các trang {list(G)}"
    except NotImplementedError as loi:
        print(f"Chưa xong: {loi}")
        sys.exit(1)
    except AssertionError as loi:
        print(f"Chưa đạt: luot_trung_tam {loi}")
        sys.exit(1)
    goc = mo_dun_hits.luot_trung_tam
    mo_dun_hits.luot_trung_tam = hits_sinh_vien.luot_trung_tam
    try:
        h, a, _ = mo_dun_hits.hits(do_thi_nam_trang(), 0, 2)
        assert h == vec(1, F(12, 29), F(1, 29), F(20, 29), 0, khoa="ABCDE")
        h, a, so_vong = mo_dun_hits.hits(do_thi_bon_trang(), 1e-3, 100, 1.0)
    finally:
        mo_dun_hits.luot_trung_tam = goc
    print(f"luot_trung_tam đạt; HITS trên đồ thị bốn trang dừng sau {so_vong} vòng với tau = 0.001")


if __name__ == "__main__":
    if "--sinh-vien" in sys.argv:
        kiem_sinh_vien()
        sys.exit(0)
    kiem_tien_quyet()
    kiem_muc_1()
    kiem_muc_2()
    kiem_chi_phi()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_muc_6()
    kiem_doc_them()
    kiem_tinh_huong()
    kiem_bai_tap_cung_co()
    kiem_thuc_hanh()
    print("Mọi phép kiểm của Bài 04 đều đạt.")
