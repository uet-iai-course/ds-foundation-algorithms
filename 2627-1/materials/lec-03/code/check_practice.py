# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 03 bằng các hàm của gói.

Chạy: python3 check_practice.py      (in từng phép kiểm)
      python3 check_practice.py -q   (chỉ in dòng kết luận)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số vòng của bản số thực dùng float.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
import random
import sys
from fractions import Fraction as F

from do_thi import (do_thi_bon_trang, bien_the_c_cut, bien_the_bay_c, do_thi_duong_ba_trang,
                    hinh_5_4, nhom_va_dich_chung, chuoi, toan_nut_cut)
from lap_luy_thua import (mot_vong, do_thay_doi, lap_luy_thua, tong_nut_cut, mot_vong_bu,
                          mot_vong_dich_chuyen, pagerank, DemPhepToan, SoDem, bo_dem)
from mot_vong_mapreduce import (map_lien_ket, combine_cong, reduce_hoan_tat, mot_vong_mapreduce,
                                chia_khoi, map_khoi, mot_vong_theo_khoi,
                                mot_vong_theo_hang_khoi, DemByte)
from diem_co_dinh import ma_tran, giai_diem_co_dinh, giai_khong_bu, loai_nut_cut

IN = "-q" not in sys.argv
B45 = F(4, 5)


def bao(noi_dung):
    if IN:
        print(noi_dung)


def u(G, mot=F(1)):
    return {i: mot / len(G) for i in G}


def chuan1(x, y):
    return sum(abs(x[i] - y[i]) for i in x)


def F_beta(G, r, beta=B45):
    return mot_vong_dich_chuyen(G, r, beta)


def vec(*gia_tri, khoa="ABCD"):
    return dict(zip(khoa, gia_tri))


def do_thi_ngau_nhien(n, p, rng):
    G = {i: [j for j in range(n) if rng.random() < p] for i in range(n)}
    return G


def phan_phoi_ngau_nhien(G, rng):
    w = {i: F(rng.randint(0, 9)) for i in G}
    w[next(iter(G))] += 1
    s = sum(w.values())
    return {i: x / s for i, x in w.items()}


# ---------------------------------------------------------------------------

def kiem_tien_quyet():
    # câu hỏi ôn nhanh: A = [[1, 2], [0, 3]], v = (4, 5); Map đọc (1, 2, 2) phát (1, 10)
    ban_ghi = [(1, 1, 1), (1, 2, 2), (2, 2, 3)]
    v = {1: 4, 2: 5}
    cap = [(i, a * v[j]) for i, j, a in ban_ghi]
    assert cap[1] == (1, 10) and sum(x for i, x in cap if i == 2) == 15
    assert F(2 + 4, 2) == 3 and (3 + 9) / 2 == 6 and F(2 + 4 + 9, 3) == 5
    assert abs(F(1, 2)) + abs(F(-1, 4)) + abs(F(-1, 4)) == 1
    bao("Tiên quyết: (1, 10), Reduce khóa 2 trả 15; trung bình 6 thay cho 5; chuẩn l1 bằng 1")


def kiem_muc_1():
    G = do_thi_bon_trang()
    # Ví dụ 03.1, 03.2
    d = {j: len(dich) for j, dich in G.items()}
    assert d == vec(3, 2, 1, 2) and sum(d.values()) == 8
    bac_vao = {i: sum(i in dich for dich in G.values()) for i in G}
    assert bac_vao == vec(2, 2, 2, 2) and {i: F(x, 8) for i, x in bac_vao.items()} == vec(*[F(1, 4)] * 4)
    # Ví dụ 03.3: một vòng chia điểm từ u
    z = mot_vong(G, u(G))
    assert z == vec(F(3, 8), F(5, 24), F(5, 24), F(5, 24)) and sum(z.values()) == 1
    # chia theo bậc vào của đích: mỗi trang 1/4
    z_vao = {i: sum(F(1, 4) / bac_vao[i] for j, dich in G.items() if i in dich) for i in G}
    assert z_vao == vec(*[F(1, 4)] * 4)
    # tính lần lượt và dùng ngay điểm vừa tính (ghi thẳng vào r): 3/8, 1/4, 1/4, 1/4, tổng 9/8
    r = u(G)
    M = ma_tran(G, bu=False)
    for a, i in enumerate(G):
        r[i] = sum(M[a][b] * r[j] for b, j in enumerate(G))
    assert r == vec(F(3, 8), F(1, 4), F(1, 4), F(1, 4)) and sum(r.values()) == F(9, 8)
    # Ví dụ 03.5 (Mục 2.1): ma trận liên kết, mỗi cột tổng 1
    assert M == [[0, F(1, 2), 1, 0], [F(1, 3), 0, 0, F(1, 2)],
                 [F(1, 3), 0, 0, F(1, 2)], [F(1, 3), F(1, 2), 0, 0]]
    assert all(sum(M[i][j] for i in range(4)) == 1 for j in range(4))
    # cột A lập sai bằng cạnh vào A là hàng A chuyển vị: (0, 1/2, 1, 0), tổng 3/2
    assert M[0] == [0, F(1, 2), 1, 0] and sum(M[0]) == F(3, 2)
    # Mệnh đề 03.4(a): M_0 r = MỘT-VÒNG trên một véc-tơ bất kỳ
    rng = random.Random(3)
    for _ in range(20):
        x = {i: F(rng.randint(-9, 9), rng.randint(1, 9)) for i in G}
        assert mot_vong(G, x) == {i: sum(M[a][b] * x[j] for b, j in enumerate(G))
                                  for a, i in enumerate(G)}
    # câu hỏi tự kiểm tra Mục 1: đồ thị ba trang A -> B, C; B -> C; C -> A
    G3 = {"A": ["B", "C"], "B": ["C"], "C": ["A"]}
    assert mot_vong(G3, u(G3)) == vec(F(1, 3), F(1, 6), F(1, 2), khoa="ABC")
    assert mot_vong(G, u(G))["A"] - F(1, 8) - F(1, 4) == 0 and F(1, 4) / 1 == F(1, 4)
    Mb = ma_tran(bien_the_bay_c(), bu=False)
    cot = [[Mb[i][j] for i in range(4)] for j in range(4)]
    assert cot == [[0, F(1, 3), F(1, 3), F(1, 3)], [F(1, 2), 0, 0, F(1, 2)], [0, 0, 1, 0],
                   [0, F(1, 2), F(1, 2), 0]]
    assert sum(mot_vong(bien_the_c_cut(), u(G)).values()) == F(3, 4)
    # Ví dụ 03.4 và câu hỏi 3
    n, m = 10 ** 9, 10 ** 10
    assert 8 * n ** 2 == 8 * 10 ** 18 and 16 * n == 16 * 10 ** 9 and F(m, n ** 2) == F(1, 10 ** 8)
    assert 8 * (10 ** 6) ** 2 == 8 * 10 ** 12 and 8 * 10 ** 6 == 8_000_000
    # phép khử Gauss bậc ba: 10^27 phép toán khi n = 10^9
    assert n ** 3 == 10 ** 27
    bao("Mục 1: d = (3, 2, 1, 2); một vòng (3/8, 5/24, 5/24, 5/24); ghi thẳng cho tổng 9/8; "
        "M_0 của Ví dụ 03.5; 8e18 và 1.6e10 byte; câu hỏi tự kiểm tra (1/3, 1/6, 1/2)")


def kiem_muc_2():
    G = do_thi_bon_trang()
    # Ví dụ 03.6: ba vòng đầu và Delta
    bang = [(vec(F(3, 8), *[F(5, 24)] * 3), F(1, 4)), (vec(F(5, 16), *[F(11, 48)] * 3), F(1, 8)),
            (vec(F(11, 32), *[F(7, 32)] * 3), F(1, 16))]
    r = u(G)
    for r_mong, delta_mong in bang:
        r_moi = mot_vong(G, r)
        assert r_moi == r_mong and do_thay_doi(r, r_moi) == delta_mong
        r = r_moi
    # công thức đóng a_t = 1/3 - (1/12)(-1/2)^t, Delta_t = 2^-(t+2), ||r^t - r*|| = 2^-t / 6
    r_sao = vec(F(1, 3), F(2, 9), F(2, 9), F(2, 9))
    r = u(G)
    for t in range(0, 25):
        assert r["A"] == F(1, 3) - F(1, 12) * F(-1, 2) ** t and r["B"] == r["C"] == r["D"]
        assert chuan1(r, r_sao) == F(1, 6) / 2 ** t
        r_moi = mot_vong(G, r)
        assert do_thay_doi(r, r_moi) == F(1, 2 ** (t + 2))
        r = r_moi
    # dừng sau 9 vòng với tau = 10^-3; r^9 và sai số 1/3072
    r, so_vong = lap_luy_thua(G, F(1, 1000), 100)
    assert so_vong == 9 and r == vec(F(683, 2048), *[F(455, 2048)] * 3)
    assert chuan1(r, r_sao) == F(1, 3072)
    # điểm cố định của M_0
    assert mot_vong(G, r_sao) == r_sao and giai_diem_co_dinh(G, 1) == r_sao
    assert mot_vong(G, vec(*[F(1)] * 4)) == vec(F(3, 2), F(5, 6), F(5, 6), F(5, 6))
    # chi phí: mỗi vòng m phép cộng qua cạnh, n phép trừ ở đo thay đổi -> 2n + m với n phép gán
    dem = DemPhepToan()
    lap_luy_thua(G, F(0), 5, mot=SoDem(F(1), dem))
    assert dem.lay("mot_vong", "cong") == 5 * 8 and dem.lay("do_thay_doi", "tru") == 5 * 4
    assert dem.lay("mot_vong", "chia") == 5 * 4 and dem.lay("do_thay_doi", "cong") == 5 * 4
    assert 2 * 4 + 8 == 16
    # Ví dụ 03.7: ba đồ thị làm phép lặp hỏng
    Gc = bien_the_c_cut()
    vet_c = [vec(F(1, 8), *[F(5, 24)] * 3), vec(F(5, 48), *[F(7, 48)] * 3),
             vec(F(7, 96), *[F(31, 288)] * 3)]
    tong_c = [F(3, 4), F(13, 24), F(19, 48)]
    r = u(Gc)
    for r_mong, tong in zip(vet_c, tong_c):
        r_moi = mot_vong(Gc, r)
        assert r_moi == r_mong and sum(r_moi.values()) == tong == sum(r.values()) - r["C"]
        r = r_moi
    for _ in range(60):
        r = mot_vong(Gc, r)
    assert sum(r.values()) < F(1, 10 ** 6)
    Gb = bien_the_bay_c()
    vet_b = [vec(F(1, 8), F(5, 24), F(11, 24), F(5, 24)), vec(F(5, 48), F(7, 48), F(29, 48), F(7, 48)),
             vec(F(7, 96), F(31, 288), F(205, 288), F(31, 288))]
    r = u(Gb)
    for r_mong in vet_b:
        r = mot_vong(Gb, r)
        assert r == r_mong and sum(r.values()) == 1
    for _ in range(60):
        r = mot_vong(Gb, r)
    assert r["C"] > 1 - F(1, 10 ** 6)
    Gd = do_thi_duong_ba_trang()
    r = u(Gd)
    hai = [vec(F(1, 6), F(2, 3), F(1, 6), khoa="ABC"), vec(*[F(1, 3)] * 3, khoa="ABC")]
    for t in range(6):
        r_moi = mot_vong(Gd, r)
        assert r_moi == hai[t % 2] and do_thay_doi(r, r_moi) == F(2, 3)
        r = r_moi
    assert giai_diem_co_dinh(Gd, 1) == vec(F(1, 4), F(1, 2), F(1, 4), khoa="ABC")
    # Bài tập 03.1: B, C, D bằng nhau được giữ qua M_0
    rng = random.Random(1)
    for _ in range(20):
        x = F(rng.randint(-9, 9), rng.randint(1, 9))
        w = vec(F(rng.randint(-9, 9), rng.randint(1, 9)), x, x, x)
        for _ in range(5):
            w = mot_vong(G, w)
            assert w["B"] == w["C"] == w["D"]
        w = {i: F(rng.randint(-9, 9)) for i in G}
        z = mot_vong(G, w)
        assert z["B"] - z["D"] == (w["D"] - w["B"]) / 2
    # câu hỏi tự kiểm tra Mục 2
    # ghi ngay vào r theo thứ tự D, C, B, A: D 5/24, C và B 3/16, A 9/32, tổng 83/96
    r = u(G)
    M = ma_tran(G, bu=False)
    trang = list(G)
    for i in ("D", "C", "B", "A"):
        r[i] = sum(M[trang.index(i)][b] * r[j] for b, j in enumerate(trang))
    assert r == vec(F(9, 32), F(3, 16), F(3, 16), F(5, 24)) and sum(r.values()) == F(83, 96)
    r, so_vong = lap_luy_thua(Gd, F(1, 2), 10)
    assert so_vong == 10 and r == u(Gd)
    assert 2 * 10 ** 6 + 10 ** 7 == 12 * 10 ** 6 and 16 * 10 ** 6 == 1.6e7
    bao("Mục 2: Delta = 1/4, 1/8, 1/16 = 2^-(t+2); dừng sau 9 vòng, A = 683/2048, sai số 1/3072; "
        "mỗi vòng 8 phép cộng qua cạnh và 4 phép trừ; 19/48, 205/288, Delta = 2/3")


def kiem_muc_3():
    G, Gc, Gb, Gd = do_thi_bon_trang(), bien_the_c_cut(), bien_the_bay_c(), do_thi_duong_ba_trang()
    # Ví dụ 03.8: bù nút cụt trên biến thể C cụt
    bang = [(F(1, 4), vec(F(3, 16), *[F(13, 48)] * 3), F(1, 8)),
            (F(13, 48), vec(F(13, 64), *[F(17, 64)] * 3), F(1, 32)),
            (F(17, 64), vec(F(51, 256), *[F(205, 768)] * 3), F(1, 128))]
    r = u(Gc)
    for delta, r_mong, Delta in bang:
        assert tong_nut_cut(Gc, r) == delta
        r_moi = mot_vong_bu(Gc, r)
        assert r_moi == r_mong and do_thay_doi(r, r_moi) == Delta and sum(r_moi.values()) == 1
        r = r_moi
    for t in range(3, 12):
        r_moi = mot_vong_bu(Gc, r)
        assert do_thay_doi(r, r_moi) == F(1, 8) / 4 ** t
        r = r_moi
    diem_bu = vec(F(1, 5), *[F(4, 15)] * 3)
    assert mot_vong_bu(Gc, diem_bu) == diem_bu == giai_diem_co_dinh(Gc, 1)
    # không có nút cụt: M_bar = M_0, MỘT-VÒNG-BÙ trùng MỘT-VÒNG, kết quả vẫn là phân số
    for H in (Gb, Gd, G):
        x = u(H)
        assert mot_vong_bu(H, x) == mot_vong(H, x)
        assert all(isinstance(v, (F, int)) for v in mot_vong_bu(H, x).values())
    r = u(Gb)
    for _ in range(3):
        r = mot_vong_bu(Gb, r)
    assert r["C"] == F(205, 288)
    dem = DemPhepToan()
    r = u(Gc, SoDem(F(1), dem))
    for _ in range(3):
        r_moi = mot_vong_bu(Gc, r)
        do_thay_doi(r, r_moi)
        r = r_moi
    assert dem.lay("mot_vong", "cong") == 3 * 7 and dem.lay("mot_vong_bu", "cong") == 3 * 4
    assert dem.lay("tong_nut_cut", "cong") == 3 * 1 and dem.lay("do_thay_doi", "tru") == 3 * 4
    # Ví dụ 03.9: một vòng có dịch chuyển
    assert ((1 - B45) + B45 * 0) / 4 == F(1, 20)
    assert F_beta(G, u(G)) == vec(F(7, 20), *[F(13, 60)] * 3)
    # ba phần của tổng trên biến thể C cụt: 3/5, 1/5, 1/5; bỏ phần bù còn 4/5
    delta = tong_nut_cut(Gc, u(Gc))
    assert (B45 * (1 - delta), B45 * delta, 1 - B45) == (F(3, 5), F(1, 5), F(1, 5))
    khong_bu = {i: B45 * z + (1 - B45) / 4 for i, z in mot_vong(Gc, u(Gc)).items()}
    assert khong_bu == vec(F(3, 20), *[F(13, 60)] * 3) and sum(khong_bu.values()) == F(4, 5)
    # Mệnh đề 03.13: F(r) = beta M_bar r + (1 - beta) u và giữ phân phối
    rng = random.Random(5)
    for _ in range(30):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.4, rng)
        x = phan_phoi_ngau_nhien(H, rng)
        Mb = ma_tran(H)
        trang = list(H)
        Fx = F_beta(H, x)
        assert Fx == {i: B45 * sum(Mb[a][b] * x[j] for b, j in enumerate(trang)) + F(1, 5) / len(H)
                      for a, i in enumerate(trang)}
        assert sum(Fx.values()) == 1 and min(Fx.values()) >= 0
    # Ví dụ 03.10: bốn trang, tau = 0,1
    r, so_vong = pagerank(G, B45, F(1, 10), 100)
    assert so_vong == 2 and r == vec(F(31, 100), *[F(23, 100)] * 3)
    r1 = F_beta(G, u(G))
    assert do_thay_doi(u(G), r1) == F(1, 5) and do_thay_doi(r1, r) == F(2, 25)
    z = mot_vong(G, r1)
    assert (z["A"], z["B"]) == (F(13, 40), F(9, 40))
    # bảng ba đồ thị: delta của u, r^1, điểm cố định
    bang = [(Gc, F(1, 4), vec(F(1, 5), *[F(4, 15)] * 3), vec(F(5, 24), *[F(19, 72)] * 3)),
            (Gb, 0, vec(F(3, 20), F(13, 60), F(5, 12), F(13, 60)),
             vec(F(15, 148), F(19, 148), F(95, 148), F(19, 148))),
            (Gd, 0, vec(F(1, 5), F(3, 5), F(1, 5), khoa="ABC"),
             vec(F(7, 27), F(13, 27), F(7, 27), khoa="ABC"))]
    for H, delta, r1, r_sao in bang:
        assert tong_nut_cut(H, u(H)) == delta and F_beta(H, u(H)) == r1
        assert F_beta(H, r_sao) == r_sao == giai_diem_co_dinh(H, B45)
        assert sum(r_sao.values()) == 1 and min(r_sao.values()) > 0
    assert (F(1, 5) + B45 * F(1, 4)) / 4 == F(1, 10)
    assert round(float(F(95, 148)), 2) == 0.64
    # trường hợp biên: mọi trang là nút cụt
    H = toan_nut_cut(5)
    assert F_beta(H, u(H)) == u(H) and pagerank(H, B45, F(1, 10 ** 9), 100) == (u(H), 1)
    # beta = 1: MỘT-VÒNG-DỊCH-CHUYỂN trùng MỘT-VÒNG-BÙ
    for H in (G, Gc, Gb, Gd):
        assert mot_vong_dich_chuyen(H, u(H), 1) == mot_vong_bu(H, u(H))
    # chi phí 4n + m: m phép cộng qua cạnh, n phép nhân ở phần chung, n phép trừ ở đo thay đổi
    dem = DemPhepToan()
    pagerank(Gc, SoDem(B45, dem), F(0), 4, SoDem(F(1), dem))
    assert dem.lay("mot_vong", "cong") == 4 * 7 and dem.lay("tong_nut_cut", "cong") == 4 * 1
    assert dem.lay("mot_vong_dich_chuyen", "nhan") == 4 * (4 + 2)
    assert dem.lay("do_thay_doi", "tru") == 4 * 4
    # bản số thực: số vòng với tau = 10^-8
    so_vong = {ten: pagerank(H, 0.8, 1e-8, 100, 1.0)[1]
               for ten, H in (("bon", G), ("cut", Gc), ("bay", Gb), ("duong", Gd))}
    assert so_vong == {"bon": 20, "cut": 12, "bay": 34, "duong": 81}
    bao("Mục 3.1-3.2: bù nút cụt 3/16, 13/64, 51/256, Delta = 1/8, 1/32, 1/128, giới hạn (1/5, 4/15); "
        "7/20, 13/60; tau = 0.1 trả (r^2, 2); bảng ba đồ thị; 20, 12, 34, 81 vòng")

    # Mục 3.3: tính co, cận sai số
    rng = random.Random(7)
    for _ in range(40):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.4, rng)
        x, y = phan_phoi_ngau_nhien(H, rng), phan_phoi_ngau_nhien(H, rng)
        assert chuan1(F_beta(H, x), F_beta(H, y)) <= B45 * chuan1(x, y)
        r_sao = giai_diem_co_dinh(H, B45)
        assert F_beta(H, r_sao) == r_sao and min(r_sao.values()) >= 0 and sum(r_sao.values()) == 1
        r = u(H)
        for t in range(8):
            r_moi = F_beta(H, r)
            assert chuan1(r_moi, r_sao) <= 4 * do_thay_doi(r, r_moi)
            assert chuan1(r, r_sao) <= B45 ** t * chuan1(u(H), r_sao) <= 2 * B45 ** t
            r = r_moi
    r0, r1 = u(Gd), mot_vong_dich_chuyen(Gd, u(Gd), 1)
    assert chuan1(mot_vong_dich_chuyen(Gd, r1, 1), mot_vong_dich_chuyen(Gd, r0, 1)) == chuan1(r1, r0) == F(2, 3)
    assert B45 / (1 - B45) == 4 and F(9, 10) / (1 - F(9, 10)) == 9
    # Ví dụ 03.11
    r_sao = giai_diem_co_dinh(G, B45)
    assert r_sao == vec(F(9, 28), *[F(19, 84)] * 3)
    r2 = vec(F(31, 100), *[F(23, 100)] * 3)
    assert abs(r2["A"] - r_sao["A"]) == F(2, 175) and abs(r2["B"] - r_sao["B"]) == F(2, 525)
    assert chuan1(r2, r_sao) == F(4, 175) <= 4 * F(2, 25) == F(8, 25)
    t = math.log(2e8) / math.log(1.25)
    assert round(t, 2) == 85.66 and math.ceil(t) == 86
    assert math.ceil(math.log(2e8) / math.log(1 / 0.85)) == 118
    # Nhận xét 03.17: ngưỡng của NetworkX n * tol = 1000 > 2
    assert 10 ** 9 * 1e-6 == 1000 > 2
    for tau, mong in ((1e-8, 20), (2.5e-9, 21)):
        r, k = pagerank(G, 0.8, tau, 100, 1.0)
        assert k == mong
    assert sum(abs(r[i] - float(r_sao[i])) for i in G) <= 1e-8
    # Bài tập 03.2: nhóm N trang và trang đích chung
    H = nhom_va_dich_chung(4)
    r_sao = giai_diem_co_dinh(H, B45)
    assert r_sao["p1"] == F(5, 26) and r_sao["X"] == F(3, 13) and (F(1, 5) + B45 * F(3, 13)) / 5 == F(1, 13)
    for N in range(2, 7):
        for beta in (F(1, 2), B45, F(17, 20)):
            r_sao = giai_diem_co_dinh(nhom_va_dich_chung(N), beta)
            mau = N * N + N + beta
            assert all(r_sao[f"p{k}"] == N / mau for k in range(1, N + 1)) and r_sao["X"] == (N + beta) / mau
    # câu hỏi tự kiểm tra Mục 3
    t = math.log(2e6) / math.log(1 / 0.9)
    assert round(t, 1) == 137.7 and math.ceil(t) == 138
    assert round(0.1 * 1e-6 / 0.9, 9) == 1.11e-7
    bao("Mục 3.3: co hệ số 4/5 và cận sai số trên 40 đồ thị ngẫu nhiên; r* = (9/28, 19/84, ...); "
        "4/175 <= 8/25; 86 / 118 / 138 vòng; 20 và 21 vòng; Bài tập 03.2 khớp")


def kiem_muc_4():
    G, Gc = do_thi_bon_trang(), bien_the_c_cut()
    n, m = 4, 8
    r = u(G)
    # Ví dụ 03.12 và Mệnh đề 03.19
    assert [len(d) for d in G.values()] == [3, 2, 1, 2] and DemByte.s_adj(G) == 48 == 4 * (n + m)
    assert DemByte.s_dense(G) == 128
    assert 4 * (10 ** 9 + 10 ** 10) == 4.4e10 and 4.4e10 / 8e9 == 5.5
    # bỏ bản ghi của nút cụt C: delta thành 0, tổng vòng đầu 4/5
    z = mot_vong(Gc, u(Gc))
    assert sum(B45 * z[i] + ((1 - B45) + B45 * 0) / 4 for i in Gc) == F(4, 5)
    # Ví dụ 03.13: cặp phát ra và sau Combine
    tac_vu = [["A", "B"], ["C", "D"]]
    cap1 = [p for j in tac_vu[0] for p in map_lien_ket(j, len(G[j]), G[j], r)]
    cap2 = [p for j in tac_vu[1] for p in map_lien_ket(j, len(G[j]), G[j], r)]
    assert cap1 == [("A", 0), ("B", F(1, 12)), ("C", F(1, 12)), ("D", F(1, 12)),
                    ("B", 0), ("A", F(1, 8)), ("D", F(1, 8))]
    assert cap2 == [("C", 0), ("A", F(1, 4)), ("D", 0), ("B", F(1, 8)), ("C", F(1, 8))]
    g1, g2 = combine_cong(cap1), combine_cong(cap2)
    assert g1 == [("A", F(1, 8)), ("B", F(1, 12)), ("C", F(1, 12)), ("D", F(5, 24))]
    assert g2 == [("C", F(1, 8)), ("A", F(1, 4)), ("D", 0), ("B", F(1, 8))]
    nhom = {}
    for i, x in g1 + g2:
        nhom.setdefault(i, []).append(x)
    assert nhom == {"A": [F(1, 8), F(1, 4)], "B": [F(1, 12), F(1, 8)],
                    "C": [F(1, 12), F(1, 8)], "D": [F(5, 24), 0]}
    assert dict(reduce_hoan_tat(i, L, B45, F(1, 20)) for i, L in nhom.items()) == \
        vec(F(7, 20), *[F(13, 60)] * 3)
    moi, so_cap = mot_vong_mapreduce(G, r, B45, tac_vu)
    assert moi == vec(F(7, 20), *[F(13, 60)] * 3) and so_cap == 8
    assert mot_vong_mapreduce(G, r, B45, tac_vu, combine=False)[1] == 12 == 7 + 5
    # Combine áp cả hàm hoàn tất: A nhận 2/5, B nhận 4/15, tổng 6/5
    sai = {}
    for g in (g1, g2):
        for i, x in g:
            sai[i] = sai.get(i, 0) + B45 * x + F(1, 20)
    assert (sai["A"], sai["B"], sum(sai.values())) == (F(2, 5), F(4, 15), F(6, 5))
    assert B45 * F(1, 8) + F(1, 20) == F(3, 20) and B45 * F(1, 12) + F(1, 20) == F(7, 60)
    # Ví dụ 03.14
    d0 = DemByte.mapreduce(G, r, B45, tac_vu, combine=False)
    d1 = DemByte.mapreduce(G, r, B45, tac_vu, combine=True)
    assert (d0["I"], d0["H"], d0["B_task"]) == (112, 144, [32, 32])
    assert (d1["I"], d1["H"], d1["q"], d1["B_task"]) == (112, 96, 8, [64, 64])
    assert n <= d1["q"] <= n + m
    # câu hỏi tự kiểm tra Mục 4: bốn tác vụ, mỗi tác vụ một bản ghi
    d4 = DemByte.mapreduce(G, r, B45, [["A"], ["B"], ["C"], ["D"]])
    assert (d4["I"], d4["q"], d4["H"]) == (176, 12, 144)
    assert [len(combine_cong(map_lien_ket(j, len(G[j]), G[j], r))) for j in G] == [4, 3, 2, 3]
    # n = 10^9: bộ nhớ và H
    assert 8 * 10 ** 9 > 4e9 and 1.6e10 > 4e9 and 12 * (10 ** 9 + 10 ** 10) == 1.32e11
    # Mệnh đề 03.23, 03.24 trên đồ thị ngẫu nhiên, chia tác vụ ngẫu nhiên
    rng = random.Random(11)
    for _ in range(40):
        H = do_thi_ngau_nhien(rng.randint(1, 7), 0.35, rng)
        x = phan_phoi_ngau_nhien(H, rng)
        trang = list(H)
        P = rng.randint(1, len(trang))
        tv = [trang[s::P] for s in range(P)]
        mH = sum(len(d) for d in H.values())
        for combine in (True, False):
            moi, q = mot_vong_mapreduce(H, x, B45, tv, combine)
            assert moi == F_beta(H, x) and len(moi) == len(H)
            assert (len(H) <= q <= len(H) + mH) if combine else q == len(H) + mH
    bao("Mục 4: S_dense = 128, S_adj = 48; Ví dụ 03.13 qua MapReduce cho 7/20, 13/60 với 8 cặp "
        "(12 không Combine); I = 112, H = 144 / 96; bốn tác vụ I = 176, H = 144; Combine áp phi cho 6/5")


def kiem_muc_5():
    G, Gc = do_thi_bon_trang(), bien_the_c_cut()
    r = u(G)
    doan = [["A", "B"], ["C", "D"]]
    assert 16 * 10 ** 9 == 4 * 4e9
    # Ví dụ 03.15: bốn khối
    khoi = chia_khoi(G, doan)
    assert khoi == {(1, 1): [("A", 3, ["B"]), ("B", 2, ["A"])],
                    (1, 2): [("C", 1, ["A"]), ("D", 2, ["B"])],
                    (2, 1): [("A", 3, ["C", "D"]), ("B", 2, ["D"])],
                    (2, 2): [("D", 2, ["C"])]}
    vet = []
    moi, so_cap = mot_vong_theo_khoi(G, r, B45, doan, vet=vet)
    assert dict(vet) == {(1, 1): [("A", F(1, 8)), ("B", F(1, 12))],
                         (1, 2): [("A", F(1, 4)), ("B", F(1, 8))],
                         (2, 1): [("C", F(1, 12)), ("D", F(1, 12) + F(1, 8))],
                         (2, 2): [("C", F(1, 8)), ("D", 0)]}
    assert moi == vec(F(7, 20), *[F(13, 60)] * 3) and so_cap == 8
    d = DemByte.theo_khoi(G, r, B45, doan)
    assert (d["R"], d["S_blocks"], d["I"], d["q"], d["H"]) == (7, 88, 152, 8, 96)
    assert sum(len(dich) for M in khoi.values() for _, _, dich in M) == 8
    # bản ghi của A trong M_11 ghi bậc 1 (số đích trong khối): cặp gửi B thành 1/4, B nhận 7/20
    khoi_sai = dict(khoi)
    khoi_sai[(1, 1)] = [("A", 1, ["B"]), ("B", 2, ["A"])]
    cap_sai = [p for b in (1, 2) for p in map_khoi(1, b, khoi_sai[(1, b)],
                                                   {j: r[j] for j in doan[b - 1]}, doan[0])]
    assert ("B", F(1, 4)) in cap_sai
    z_B = sum(x for i, x in cap_sai if i == "B")
    assert z_B == F(3, 8) and B45 * z_B + F(1, 20) == F(7, 20)
    # Mệnh đề 03.27(c): số cạnh mỗi khối, T_map trên bốn máy và hai máy
    so_canh = d["so_canh"]
    assert so_canh == {(1, 1): 2, (1, 2): 2, (2, 1): 3, (2, 2): 1}
    assert max(so_canh.values()) == 3 and max(F(8, 4), 3) == 3 and F(8, 3) < 4
    tot_nhat = min(max(sum(so_canh[b] for b, may in zip(so_canh, chia) if may == p) for p in (0, 1))
                   for chia in itertools.product((0, 1), repeat=4))
    assert tot_nhat == 4
    # cỡ lớn: k = 5
    k = math.ceil(1.6e10 / 3.9e9)
    assert round(1.6e10 / 3.9e9, 2) == 4.10 and k == 5
    assert 1.6e10 / 5 + 1e8 == 3.3e9 and 8 * 5 * 1e9 + 4e10 == 8e10 and 8e10 + 8 * 5 * 1e9 == 1.2e11
    assert 12 * 5 * 1e9 == 6e10
    # Ví dụ 03.16: hàng khối
    vet = []
    moi, so_cap = mot_vong_theo_hang_khoi(G, r, B45, doan, vet=vet)
    assert vet[0] == (1, 1, {"A": F(1, 8), "B": F(1, 12)})
    assert vet[1] == (1, 2, {"A": F(3, 8), "B": F(5, 24)})
    assert vet[3][2] == {"C": F(5, 24), "D": F(5, 24)}
    assert moi == vec(F(7, 20), *[F(13, 60)] * 3) and so_cap == 4
    d = DemByte.theo_hang_khoi(G, r, B45, doan)
    assert (d["I"], d["H"], d["so_canh"]) == (152, 48, {1: 4, 2: 4})
    # lời giải câu hỏi: tác vụ hàng khối 2
    assert vet[2] == (2, 1, {"C": F(1, 12), "D": F(5, 24)}) and vet[3] == (2, 2, {"C": F(5, 24), "D": F(5, 24)})
    assert (moi["C"], moi["D"]) == (F(13, 60), F(13, 60))
    assert 3 * 4 + 8 == 20
    assert 12 * 1e9 == 1.2e10
    # Mệnh đề 03.27, 03.29 trên đồ thị ngẫu nhiên
    rng = random.Random(13)
    for _ in range(40):
        H = do_thi_ngau_nhien(rng.randint(1, 8), 0.35, rng)
        x = phan_phoi_ngau_nhien(H, rng)
        trang = list(H)
        k = rng.randint(1, len(trang))
        cd = [trang[s::k] for s in range(k)]
        mH = sum(len(dd) for dd in H.values())
        nH = len(H)
        for combine in (True, False):
            moi, q = mot_vong_theo_khoi(H, x, B45, cd, combine)
            assert moi == F_beta(H, x)
        assert q == nH + mH and mot_vong_theo_hang_khoi(H, x, B45, cd) == (F_beta(H, x), nH)
        dk = DemByte.theo_khoi(H, x, B45, cd)
        assert dk["R"] <= min(k * nH, mH) and dk["q"] <= min(k * nH, nH + mH)
        assert dk["S_blocks"] == 8 * dk["R"] + 4 * mH and dk["I"] == dk["S_blocks"] + 8 * k * nH
        assert DemByte.theo_hang_khoi(H, x, B45, cd)["H"] == 12 * nH
        assert dk["S_blocks"] <= 12 * mH and (mH == 0 or dk["S_blocks"] < 3 * DemByte.s_adj(H))
    # Bài tập 03.3: khối của biến thể C cụt
    khoi_c = chia_khoi(Gc, doan)
    assert khoi_c == {(1, 1): [("A", 3, ["B"]), ("B", 2, ["A"])], (1, 2): [("D", 2, ["B"])],
                      (2, 1): [("A", 3, ["C", "D"]), ("B", 2, ["D"])], (2, 2): [("D", 2, ["C"])]}
    assert DemByte.s_khoi(khoi_c)[0] == 6 and sum(len(dd) for dd in Gc.values()) == 7
    # Bài tập 03.4: chuỗi n trang chia k đoạn liền nhau
    def doan_lien(n, k):
        return [list(range((b - 1) * n // k + 1, b * n // k + 1)) for b in range(1, k + 1)]
    khoi4 = chia_khoi(chuoi(4), doan_lien(4, 2))
    assert khoi4 == {(1, 1): [(1, 2, [1, 2])], (1, 2): [], (2, 1): [(2, 1, [3])], (2, 2): [(3, 1, [4])]}
    assert DemByte.s_khoi(khoi4) == (3, 40)
    for n in range(2, 13):
        for k in range(1, n + 1):
            if n % k:
                continue
            kh = chia_khoi(chuoi(n), doan_lien(n, k))
            assert all(a in (b, b + 1) for (a, b), M in kh.items() if M)
            assert sum(1 for M in kh.values() if M) <= 2 * k - 1
            R, S = DemByte.s_khoi(kh)
            if n // k >= 2:
                assert (R, S) == (n - 1, 12 * n - 8)
            if k == n:
                assert (R, S) == (n, 12 * n)
    # câu hỏi tự kiểm tra Mục 5
    V1, V2 = {"A", "B", "C"}, {"C", "D"}
    assert ["C" in V1, "C" in V2] == [True, True]       # cạnh A -> C thuộc cả M_11 lẫn M_21
    assert 16e9 / 10 == 1.6e9 and 8 * 10 * 1e9 == 8e10 and 12 * 10 * 1e9 == 1.2e11
    bao("Mục 5: bốn khối của Ví dụ 03.15, R = 7, S_blocks = 88, I = 152, H = 96; số cạnh 2, 2, 3, 1; "
        "T_map 3 c_e trên bốn máy, 4 c_e trên hai máy; k = 5; hàng khối H = 48; Bài tập 03.3, 03.4 khớp")


def kiem_doc_them():
    # Ví dụ 03.17: hai mức nút cụt
    G = hinh_5_4()
    diem, X = loai_nut_cut(G, lambda H: giai_diem_co_dinh(H, 1))
    assert X == ["E", "C"]
    assert diem == {"A": F(2, 9), "B": F(4, 9), "C": F(13, 54), "D": F(3, 9), "E": F(13, 54)}
    assert sum(diem.values()) == F(40, 27)
    G_con = {"A": ["B", "D"], "B": ["A", "D"], "D": ["B"]}
    r, _ = lap_luy_thua(G_con, 1e-12, 1000, mot=1.0)
    assert sum(abs(r[i] - float(diem[i])) for i in G_con) < 1e-9
    # Bài tập 03.5: chuỗi nút cụt
    for n in range(1, 10):
        diem, X = loai_nut_cut(chuoi(n), lambda H: giai_diem_co_dinh(H, 1))
        assert X == list(range(n, 1, -1)) and diem[1] == 1
        assert all(diem[i] == F(1, 2) for i in range(2, n + 1)) and sum(diem.values()) == 1 + F(n - 1, 2)
    # trường hợp biên: G' rỗng khi G không có chu trình
    diem, _ = loai_nut_cut({"A": ["B"], "B": ["C"], "C": []}, lambda H: giai_diem_co_dinh(H, 1))
    assert diem == {"A": 0, "B": 0, "C": 0}
    # Mệnh đề 03.32: công thức không bù và chuẩn hóa lại
    x = giai_khong_bu(bien_the_c_cut(), B45)
    assert x == vec(F(15, 148), *[F(19, 148)] * 3)
    sigma = sum(x.values())
    assert sigma == 1 - 4 * F(19, 148) == F(18, 37)
    assert {i: v / sigma for i, v in x.items()} == vec(F(5, 24), *[F(19, 72)] * 3)
    rng = random.Random(17)
    for _ in range(30):
        H = do_thi_ngau_nhien(rng.randint(1, 6), 0.35, rng)
        x = giai_khong_bu(H, B45)
        sigma = sum(x.values())
        assert sigma == 1 - B45 * tong_nut_cut(H, x) / (1 - B45)
        assert {i: v / sigma for i, v in x.items()} == giai_diem_co_dinh(H, B45)
    bao("Đọc thêm: X = (E, C), (2/9, 4/9, 13/54, 3/9, 13/54), tổng 40/27; Bài tập 03.5; "
        "sigma = 18/37 và x / sigma = (5/24, 19/72, ...)")


def kiem_tinh_huong():
    assert round(0.15 * 1e-8 / 0.85, 11) == 1.76e-9
    assert math.ceil(math.log(2e8) / math.log(1 / 0.85)) == 118
    assert 12 * 1e9 == 1.2e10 and 6e10 / 1.2e10 == 5
    # câu hỏi ôn cuối chương
    Gb = bien_the_bay_c()
    assert mot_vong(Gb, u(Gb)) == vec(F(1, 8), F(5, 24), F(11, 24), F(5, 24))
    r1 = F_beta(Gb, u(Gb))
    assert r1["C"] == F(5, 12)
    assert mot_vong(Gb, r1) == vec(F(13, 120), F(19, 120), F(69, 120), F(19, 120))
    r2 = F_beta(Gb, r1)
    assert r2 == vec(F(41, 300), F(53, 300), F(51, 100), F(53, 300))
    assert round(float(F(5, 12)), 2) == 0.42 and round(float(F(95, 148)), 2) == 0.64
    assert round(138 * 1.2e10 / 1e12, 2) == 1.66
    assert B45 + 8 * F(1, 20) == F(6, 5)
    bao("Tình huống: tau = 1.76e-9, 118 vòng; 95/148 tổng điểm ở bẫy C; ôn cuối chương r^2 = (41, 53, 153, 53)/300, "
        "1.66e12 byte, 6/5")


if __name__ == "__main__":
    kiem_tien_quyet()
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_doc_them()
    kiem_tinh_huong()
    print("Mọi phép kiểm của Bài 03 đều đạt.")
