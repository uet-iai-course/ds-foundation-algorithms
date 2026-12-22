# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 13 bằng mô phỏng và bằng công thức.

Chạy: python3 check_practice.py      (in từng phép kiểm)
      python3 check_practice.py -q   (chỉ in dòng kết luận)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import random
import sys

from dem_khoi import Dia, tao_tep, doc_tep
from sap_xep_ngoai import sap_xep_ngoai, chon_thay_the
from ket_noi import (bang, vong_lap_long, ket_noi_theo_khoi, ket_noi_dung_chi_muc,
                     ket_noi_tron, ket_noi_bam, ket_noi_bam_lai)
import chi_phi as cp

IN = "-q" not in sys.argv


def bao(noi_dung):
    if IN:
        print(noi_dung)


def tep_tu_khoi(dia, cac_khoi):
    """Ghi sẵn các khối cho trước (mỗi phần tử là nội dung một khối); đặt lại bộ đếm."""
    tep = []
    for noi_dung in cac_khoi:
        k = dia.cap_khoi()
        dia.khoi[k] = list(noi_dung)
        tep.append(k)
    dia.dat_lai()
    return tep


# Dữ liệu chạy tay
HINH_15_4 = [("g", 24), ("a", 19), ("d", 31), ("c", 33), ("b", 14), ("e", 16),
             ("r", 16), ("d", 21), ("m", 3), ("p", 2), ("d", 7), ("a", 14)]
R_15_8 = [("a", 3), ("b", 1), ("d", 8), ("d", 13), ("f", 7), ("m", 5), ("q", 6)]
S_15_8 = [("a", "A"), ("b", "G"), ("c", "L"), ("d", "N"), ("m", "B")]
KET_QUA_15_8 = [("a", 3, "A"), ("b", 1, "G"), ("d", 8, "N"), ("d", 13, "N"), ("m", 5, "B")]
PE_15_1 = [("kangaroo", 17), ("wallaby", 21), ("emu", 1), ("wombat", 13), ("platypus", 3),
           ("lion", 8), ("warthog", 4), ("zebra", 11), ("meerkat", 6), ("hyena", 9),
           ("hornbill", 2), ("baboon", 12)]


def ten(doan):
    return " ".join(f"{a}{b}" for a, b in doan)


def kiem_muc_1():
    # Ví dụ 13.2: đọc qua chỉ mục không phân cụm so với một lượt quét
    assert cp.thoi_gian(10_000, 10_000) == 41_000.0
    assert cp.thoi_gian(400, 1) == 44.0
    # Ví dụ 13.4: kết nối vòng lặp lồng
    assert cp.vong_lap_long(5_000, 100, 400) == (2_000_100, 5_100)
    assert cp.thoi_gian(2_000_100, 5_100) == 220_410.0
    assert cp.vong_lap_long(10_000, 400, 100) == (1_000_400, 10_400)
    assert cp.thoi_gian(1_000_400, 10_400) == 141_640.0
    assert cp.thoi_gian(500, 2) == 58.0
    # mô phỏng trên Hình 15.8, mỗi khối 2 bản ghi: n_r b_s + b_r lần truyền, n_r + b_r lần định vị
    d = Dia()
    tr = tep_tu_khoi(d, [R_15_8[i:i + 2] for i in range(0, 7, 2)])
    ts = tep_tu_khoi(d, [S_15_8[i:i + 2] for i in range(0, 5, 2)])
    assert sorted(vong_lap_long(d, tr, ts, bang)) == KET_QUA_15_8
    assert (d.so_truyen, d.so_dinh_vi) == (7 * 3 + 4, 7 + 4)
    # Bài tập 13.1 (PE 15.3, vòng lặp lồng)
    assert (cp.tran(20_000, 25), cp.tran(45_000, 30)) == (800, 1_500)
    assert cp.vong_lap_long(20_000, 800, 1_500) == (30_000_800, 20_800)
    assert cp.vong_lap_long(45_000, 1_500, 800) == (36_001_500, 46_500)
    # Câu hỏi ôn nhanh
    assert cp.log_tran(2, 400, 3) == 8 and cp.thoi_gian(500, 2) == 58.0
    assert cp.thoi_gian(5, 5) == 20.5
    bao("Mục 1: 41 000 ms; 220 410 / 141 640 / 58 ms; PE 15.3 (a) khớp")


def kiem_muc_2():
    # Ví dụ 13.5: mười hai bản ghi, M = 3, f_r = 1
    d = Dia()
    tep = tao_tep(d, HINH_15_4, 1)
    vet = []
    kq, p = sap_xep_ngoai(d, tep, 3, 1, khoa=lambda t: t, vet=vet)
    assert [ten(x) for x in vet[0]] == ["a19 d31 g24", "b14 c33 e16", "d21 m3 r16", "a14 d7 p2"]
    assert [ten(x) for x in vet[1]] == ["a19 b14 c33 d31 e16 g24", "a14 d7 d21 m3 p2 r16"]
    assert ten(kq) == "a14 a19 b14 c33 d7 d21 d31 e16 g24 m3 p2 r16"
    assert (p, d.so_truyen, d.so_dinh_vi) == (2, 60, 44)
    assert cp.sap_xep(12, 3) == (2, 60, 44)
    # Phi ví dụ của đoạn đã sắp: trộn hai nhóm chưa sắp không cho dãy đã sắp
    import heapq
    hai_nhom = list(heapq.merge(HINH_15_4[0:3], HINH_15_4[3:6]))
    assert ten(hai_nhom) == "c33 b14 e16 g24 a19 d31"
    # Ví dụ 13.6: bảng đăng ký học, mô phỏng và công thức
    random.seed(13)
    takes = [(random.randrange(5_000), i) for i in range(10_000)]
    for M, mong_doi in ((3, (8, 6_800, 6_268, 25_752.0)), (25, (1, 1_200, 432, 1_848.0))):
        d = Dia()
        tep = tao_tep(d, takes, 25)
        kq, p = sap_xep_ngoai(d, tep, M, 25, khoa=lambda t: t)
        assert kq == sorted(takes)
        assert (p, d.so_truyen, d.so_dinh_vi, d.thoi_gian()) == mong_doi
        assert cp.sap_xep(400, M) + (cp.thoi_gian(*cp.sap_xep(400, M)[1:]),) == mong_doi
    # lần định vị chiếm 25 072 trong 25 752 ms
    assert 6_268 * 4 == 25_072 and round(25_072 / 25_752 * 100) == 97
    # Ví dụ 13.6: so với 41 000 ms đọc qua chỉ mục
    assert round(41_000 / 25_752, 1) == 1.6 and round(41_000 / 1_848) == 22
    # Nhận xét 13.11: một lượt khi M >= 21 với b_r = 400
    assert cp.so_luot(400, 21) == 1 and cp.so_luot(400, 20) == 2
    assert 400 <= 21 * 20 and 400 > 20 * 19
    # câu hỏi tự kiểm tra Mục 2: b_r = 1 000, M = 30
    assert cp.tran(1_000, 30) == 34 and 29 < 34 <= 29 ** 2 and cp.sap_xep(1_000, 30)[:2] == (2, 5_000)
    # mở đầu Mục 3: 432 lần định vị là 1 728 ms
    assert 432 * 4 == 1_728
    # Bài tập 13.2 (PE 15.1, trộn hai đường)
    d = Dia()
    tep = tao_tep(d, PE_15_1, 1)
    vet = []
    kq, p = sap_xep_ngoai(d, tep, 3, 1, khoa=lambda t: t[0], vet=vet)
    ten_dv = lambda doan: " ".join(a for a, _ in doan)
    assert [ten_dv(x) for x in vet[0]] == ["emu kangaroo wallaby", "lion platypus wombat",
                                           "meerkat warthog zebra", "baboon hornbill hyena"]
    assert [ten_dv(x) for x in vet[1]] == ["emu kangaroo lion platypus wallaby wombat",
                                           "baboon hornbill hyena meerkat warthog zebra"]
    assert p == 2 and [a for a, _ in kq] == sorted(a for a, _ in PE_15_1)
    bao("Mục 2: 60/44; 6 800/6 268/25 752 ms; 1 200/432/1 848 ms; PE 15.1 khớp")


def kiem_muc_3():
    # Ví dụ 13.7: bảng b_b, M = 25. Dòng 1, 5 theo Mệnh đề 13.13 (25 chia hết cho b_b);
    # dòng 2, 4, 6, 8 là số lần định vị đếm trên đĩa mô phỏng; S_ct là giá trị công thức.
    bang_bb = {1: (24, 1, 1_200, 432, 432, 1_848.0), 2: (11, 2, 2_000, 642, 632, 2_768.0),
               4: (5, 2, 2_000, 350, 332, 1_600.0), 5: (4, 2, 2_000, 272, 272, 1_288.0),
               6: (3, 3, 2_800, 388, 367, 1_832.0), 8: (2, 4, 3_600, 412, 382, 2_008.0)}
    for b_b, (K, p, b, S, S_ct, t) in bang_bb.items():
        assert 25 // b_b - 1 == K
        assert cp.sap_xep(400, 25, b_b) == (p, b, S_ct)
        assert cp.thoi_gian(b, S) == t
    assert 2_768 - 1_848 == 920
    random.seed(7)
    takes = [(random.randrange(5_000), i) for i in range(10_000)]
    for b_b, (K, p, b, S, S_ct, t) in bang_bb.items():
        d = Dia()
        tep = tao_tep(d, takes, 25)
        kq, p_mp = sap_xep_ngoai(d, tep, 25, 25, khoa=lambda x: x, b_b=b_b)
        assert kq == sorted(takes) and p_mp == p and (d.so_truyen, d.so_dinh_vi) == (b, S)
    # câu hỏi tự kiểm tra Mục 3: b_b = 3 cho K = 7, p = 2; công thức 434, đếm 446
    d = Dia()
    kq, p_mp = sap_xep_ngoai(d, tao_tep(d, takes, 25), 25, 25, khoa=lambda x: x, b_b=3)
    assert cp.sap_xep(400, 25, 3) == (2, 2_000, 434) and (p_mp, d.so_truyen, d.so_dinh_vi) == (2, 2_000, 446)
    # Ví dụ 13.8: chọn thay thế trên Hình 15.4, heap 3 bản ghi
    d = Dia()
    doan = chon_thay_the(d, tao_tep(d, HINH_15_4, 1), 3, khoa=lambda t: t)
    assert [ten(x) for x in doan] == ["a19 c33 d31 e16 g24 r16", "b14 d21 m3 p2", "a14 d7"]
    assert cp.log_tran(2, 3) == 2                     # 3 đoạn, trộn hai đường: 2 lượt
    # Mệnh đề 13.15 (c) và câu hỏi tự kiểm tra: đầu vào tăng dần, giảm dần
    d = Dia()
    assert len(chon_thay_the(d, tao_tep(d, list(range(1, 13)), 1), 3, khoa=lambda t: t)) == 1
    d = Dia()
    giam = chon_thay_the(d, tao_tep(d, list(range(12, 0, -1)), 1), 3, khoa=lambda t: t)
    assert [len(x) for x in giam] == [3, 3, 3, 3]
    d = Dia()
    assert chon_thay_the(d, tao_tep(d, list(range(2, 13)) + [1], 1), 3, khoa=lambda t: t) == [
        list(range(2, 13)), [1]]
    # cuối Mục 3: đoạn trung bình 2M = 6 khối khi M = 3
    assert cp.tran(400, 6) == 67 and cp.log_tran(2, 67) == 7 and 400 * (2 * 7 + 1) == 6_000
    # Mệnh đề 13.15 (a), (b) trên dữ liệu ngẫu nhiên
    for lan in range(200):
        random.seed(lan)
        m = random.randint(1, 8)
        du_lieu = [random.randrange(50) for _ in range(random.randint(0, 60))]
        d = Dia()
        cac_doan = chon_thay_the(d, tao_tep(d, du_lieu, 1), m, khoa=lambda t: t) if du_lieu else []
        assert all(x == sorted(x) for x in cac_doan)
        assert all(len(x) >= m for x in cac_doan[:-1])
        assert sorted(t for x in cac_doan for t in x) == sorted(du_lieu)
    # Bài tập 13.3: chọn thay thế trên dữ liệu PE 15.1
    d = Dia()
    doan = chon_thay_the(d, tao_tep(d, PE_15_1, 1), 3, khoa=lambda t: t[0])
    assert [[a for a, _ in x] for x in doan] == [
        ["emu", "kangaroo", "platypus", "wallaby", "warthog", "wombat", "zebra"],
        ["hyena", "lion", "meerkat"], ["baboon", "hornbill"]]
    bao("Mục 3: bảng b_b (nhỏ nhất 1 288 ms ở b_b = 5); đoạn 6, 4, 2; PE 15.1: 7, 3, 2")


def kiem_muc_4():
    # Ví dụ 13.9: Hình 15.8, 2 bản ghi mỗi khối, M = 4
    d = Dia()
    tr = tep_tu_khoi(d, [R_15_8[i:i + 2] for i in range(0, 7, 2)])
    ts = tep_tu_khoi(d, [S_15_8[i:i + 2] for i in range(0, 5, 2)])
    vet = []
    kq = ket_noi_theo_khoi(d, tr, ts, 4, bang, vet)
    assert kq == KET_QUA_15_8 and (d.so_truyen, d.so_dinh_vi) == (10, 4)
    assert [len(x[2]) for x in vet] == [2, 2, 0, 0, 0, 1]
    assert cp.theo_khoi(4, 3, 4) == (10, 4)
    # Phi ví dụ: quét s một lần, chia khối trong theo nhóm (khối 1 cho nhóm 1, khối 2-3 cho nhóm 2)
    nhom_1, nhom_2 = R_15_8[0:4], R_15_8[4:7]
    mat = [(a, x, y) for (a, x) in nhom_1 for (b, y) in S_15_8[0:2] if a == b] + \
          [(a, x, y) for (a, x) in nhom_2 for (b, y) in S_15_8[2:5] if a == b]
    thieu = [t for t in KET_QUA_15_8 if t not in mat]
    assert thieu == [("d", 8, "N"), ("d", 13, "N")]
    # Ví dụ 13.10
    for M, r_ngoai, mong_doi in ((3, "sv", (40_100, 200, 4_810.0)), (3, "dk", (40_400, 800, 7_240.0)),
                                 (20, "sv", (2_500, 12, 298.0)), (20, "dk", (2_700, 46, 454.0)),
                                 (25, "sv", (2_100, 10, 250.0))):
        b_r, b_s = (100, 400) if r_ngoai == "sv" else (400, 100)
        b, S = cp.theo_khoi(b_r, b_s, M)
        assert (b, S, cp.thoi_gian(b, S)) == mong_doi
    # Hệ quả 13.23: phản ví dụ khi M - 2 không chia hết số khối
    assert cp.theo_khoi(19, 36, 20)[0] == 91 and cp.theo_khoi(36, 19, 20)[0] == 74
    assert 5_000 * 10_000 == 5 * 10 ** 7
    bao("Mục 4: Hình 15.8 10/4; 4 810 / 7 240 / 298 / 454 / 250 ms")


def kiem_muc_5():
    # Ví dụ 13.11: kết nối dùng chỉ mục trên Hình 15.8 (chỉ mục là từ điển)
    chi_muc = {}
    for t_s in S_15_8:
        chi_muc.setdefault(t_s[0], []).append(t_s)
    d = Dia()
    tr = tep_tu_khoi(d, [R_15_8[i:i + 2] for i in range(0, 7, 2)])
    kq, so_tra, _ = ket_noi_dung_chi_muc(d, tr, lambda v: chi_muc.get(v, []), 24.6)
    assert sorted(kq) == KET_QUA_15_8 and so_tra == 7
    assert sum(1 for t in R_15_8 if t[0] in chi_muc) == 5
    # Ví dụ 13.12: B+-Tree không phân cụm, h_i = 4, trung bình 2 bản ghi khớp, mỗi bản ghi một khối
    assert cp.thoi_gian(4 + 2, 4 + 2) == 24.6 and cp.thoi_gian(1 + 2, 1 + 2) == 12.3
    assert 100 + 5_000 * 6 == 30_100 and cp.dung_chi_muc(100, 5_000, 24.6) == 123_410.0
    assert 100 + 5_000 * 3 == 15_100 and cp.dung_chi_muc(100, 5_000, 12.3) == 61_910.0
    assert round(2 * 12.3, 6) == 24.6 and cp.thoi_gian(400, 1) == 44.0
    # mở đầu Mục 4 và ranh giới Mục 4 -> 5
    assert 18 * 50 == 900 and cp.theo_khoi(10_000, 40_000, 200) == (2_050_000, 102)
    # Ví dụ 13.13: kết nối trộn trên Hình 15.8
    vet = []
    assert ket_noi_tron(R_15_8, S_15_8, vet) == KET_QUA_15_8
    assert [(x[0][0], x[1], x[2], len(x[3])) for x in vet] == [
        ("aA", 1, 1, 1), ("bG", 2, 2, 1), ("cL", 3, 3, 0), ("dN", 3, 3, 2), ("mB", 5, 6, 1)]
    # Ví dụ 13.14
    assert cp.tron_da_sap(400, 100) == (500, 500) and cp.thoi_gian(500, 500) == 2_050.0
    assert cp.sap_xep(100, 3) == (6, 1_300, 1_168)
    assert cp.tron_chua_sap(400, 100, 3) == (9_100, 8_436) and cp.thoi_gian(9_100, 8_436) == 34_654.0
    assert cp.sap_xep(100, 25) == (1, 300, 108)
    assert cp.tron_chua_sap(400, 100, 25) == (2_500, 1_540) and cp.thoi_gian(2_500, 1_540) == 6_410.0
    assert cp.tron_chua_sap(400, 100, 20) == (3_300, 2_350) and cp.thoi_gian(3_300, 2_350) == 9_730.0
    # trộn thẳng vào kết nối, M = 25: 16 + 4 = 20 <= 24 đoạn
    assert cp.tran(400, 25) + cp.tran(100, 25) == 20 <= 24
    b_thang = 2 * 400 + 2 * 100 + 500
    S_thang = 2 * 16 + 2 * 4 + 500
    assert (b_thang, S_thang, cp.thoi_gian(b_thang, S_thang)) == (1_500, 540, 2_310.0)
    # câu hỏi tự kiểm tra Mục 5: kết nối theo khối với cùng M = 11
    assert cp.theo_khoi(100, 400, 11) == (4_900, 24) and cp.thoi_gian(4_900, 24) == 586.0
    assert cp.tron_chua_sap(400, 100, 25)[0] - 2 * (400 + 100) == 1_500
    # câu hỏi tự kiểm tra Mục 5: kết nối trộn đã sắp với b_b = 5; M nhỏ nhất khi b_b = 4
    assert cp.tran(400, 5) + cp.tran(100, 5) == 100 and cp.thoi_gian(500, 100) == 450.0
    M_nho = lambda b_s, b_b: min(M for M in range(2, 1_000) if (cp.tran(b_s, M) + 1) * b_b <= M)
    assert M_nho(100, 4) == 24 and M_nho(100, 1) == 11
    # Ví dụ 13.15: phân hoạch Hình 15.8 với h(v) = thứ tự chữ cái mod 3
    h = lambda v: (ord(v) - ord("a") + 1) % 3
    d = Dia()
    tr = tep_tu_khoi(d, [R_15_8[i:i + 2] for i in range(0, 7, 2)])
    ts = tep_tu_khoi(d, [S_15_8[i:i + 2] for i in range(0, 5, 2)])
    kq, s_p, r_p = ket_noi_bam(d, tr, ts, h, 3, 2)
    assert sorted(kq) == KET_QUA_15_8
    assert [[t[0] for t in doc_tep(d, x)] for x in s_p] == [["c"], ["a", "d", "m"], ["b"]]
    assert [[t[0] for t in doc_tep(d, x)] for x in r_p] == [["f"], ["a", "d", "d", "m"], ["b", "q"]]
    # Phi ví dụ K3: phân hoạch s bằng hàm khác (h2(v) = thứ tự mod 2) bỏ sót cặp khớp
    h2 = lambda v: (ord(v) - ord("a") + 1) % 2
    sot = [t for t in KET_QUA_15_8 if h(t[0]) != h2(t[0])]
    assert [t[0] for t in sot] == ["b", "d", "d"]
    # kết nối băm lai trên Hình 15.8 cho cùng kết quả
    d = Dia()
    tr = tep_tu_khoi(d, [R_15_8[i:i + 2] for i in range(0, 7, 2)])
    ts = tep_tu_khoi(d, [S_15_8[i:i + 2] for i in range(0, 5, 2)])
    assert sorted(ket_noi_bam_lai(d, tr, ts, h, 3, 2)[0]) == KET_QUA_15_8
    # đĩa mô phỏng: mỗi khối đọc và mỗi khối ghi khi phân hoạch tốn một lần định vị,
    # DỰNG và DÒ đọc mỗi phân hoạch với một lần định vị (vùng khối liền nhau)
    random.seed(5)
    sv = [(i, "s") for i in range(5_000)]
    dk = [(random.randrange(5_000), "t") for _ in range(10_000)]
    d = Dia()
    ts, tr = tao_tep(d, sv, 50), tao_tep(d, dk, 25)
    kq, s_p, r_p = ket_noi_bam(d, tr, ts, lambda v: v % 5, 5, 25)
    assert len(kq) == 10_000 and d.so_dinh_vi == 500 + d.so_ghi + 2 * 5
    # Ví dụ 13.16
    assert cp.tran(100, 20) == 5 and (5 + 1) * 3 <= 20
    assert cp.bam(400, 100, 5, 3) == (1_520, 356) and cp.thoi_gian(1_520, 356) == 1_576.0
    # đếm theo từng phân hoạch (80 và 20 khối, lô 3 khối): 168 + 170 + 10 = 348 <= 356
    assert cp.bam_dem_lo([80] * 5, [20] * 5, 400, 100, 3) == 348 <= 356
    assert cp.tran(100, 25) == 4 and (4 + 1) * 5 <= 25
    assert cp.bam(400, 100, 4, 5) == (1_516, 216) and cp.thoi_gian(1_516, 216) == 1_015.6
    assert cp.bam(400, 100, 4, 5, False) == (1_500, 208) == (1_500, cp.bam_dem_lo([100] * 4, [25] * 4, 400, 100, 5))
    # Mệnh đề 13.32(c): cận trên đúng với mọi cỡ phân hoạch có nhiều nhất một khối chưa đầy
    rng = random.Random(13)
    for _ in range(2_000):
        n_h, b_b = rng.randint(1, 8), rng.randint(1, 6)
        x = [rng.randint(0, 40) for _ in range(n_h)]
        y = [rng.randint(0, 10) for _ in range(n_h)]
        b_r, b_s = sum(x), sum(y)
        cr = [xi + rng.randint(0, 1) for xi in x]
        cs = [yi + rng.randint(0, 1) for yi in y]
        assert cp.bam_dem_lo(cr, cs, b_r, b_s, b_b) <= cp.bam(b_r, b_s, n_h, b_b)[1]
        assert 3 * (b_r + b_s) + (sum(cr) - b_r) * 2 + (sum(cs) - b_s) * 2 <= cp.bam(b_r, b_s, n_h, b_b)[0]
    # Nhận xét 13.33: phân hoạch đệ quy khi M = 3
    assert cp.bam_de_quy(400, 100, 3) == (6, 6_500, 6_000) and cp.thoi_gian(6_500, 6_000) == 24_650.0
    # Ví dụ 13.17: kết nối băm lai, M = 25, b_b = 1, 5 phân hoạch 20 khối, s_0 trong bộ nhớ
    assert 20 + 1 + 4 == 25
    assert cp.bam_lai(400, 100, 80, 20) == 1_300 and cp.bam(400, 100, 5, 1, False)[0] == 1_500
    assert round((1_500 - 1_300) / 1_500 * 100, 1) == 13.3
    assert cp.bam_lai_dinh_vi(400, 100, 80, 20, 5) == 908
    assert cp.bam(400, 100, 5, 1, False) == (1_500, 1_010)   # băm, b_b = 1, n_h = 5, Mệnh đề 13.32(d)
    assert cp.thoi_gian(1_500, 1_010) == 4_190.0 and 1_010 - 908 == 80 + 20 + 2
    assert cp.thoi_gian(1_300, 908) == 3_762.0
    # Bài tập 13.5: M = 45, s_0 40 khối, 4 phân hoạch 15 khối
    assert 40 + 1 + 4 == 45 and 40 + 4 * 15 == 100 and 400 * 40 // 100 == 160
    assert cp.bam_lai(400, 100, 160, 40) == 1_100
    assert cp.bam_lai_dinh_vi(400, 100, 160, 40, 5) == 808 and cp.thoi_gian(1_100, 808) == 3_342.0
    bao("Mục 5: 123 410 / 61 910 ms; 34 654 / 6 410 / 2 310 ms; 1 520/356/1 576 ms; lai 1 300 (13,3 %)")


def kiem_muc_6():
    # Bảng 1 (ms)
    assert cp.thoi_gian(*cp.theo_khoi(100, 400, 3)) == 4_810.0
    assert cp.thoi_gian(*cp.theo_khoi(100, 400, 20)) == 298.0
    assert cp.thoi_gian(*cp.theo_khoi(100, 400, 25)) == 250.0
    assert cp.thoi_gian(*cp.tron_chua_sap(400, 100, 3)) == 34_654.0
    assert cp.thoi_gian(*cp.tron_chua_sap(400, 100, 20)) == 9_730.0
    assert cp.thoi_gian(*cp.tron_chua_sap(400, 100, 25)) == 6_410.0
    # Ví dụ 13.18: hai quan hệ gấp 100 lần, b_s = 10 000, b_r = 40 000
    assert cp.theo_khoi(10_000, 40_000, 200) == (2_050_000, 102)
    assert cp.thoi_gian(2_050_000, 102) == 205_408.0
    assert cp.tran(10_000, 200) == 50 and 200 // 51 == 3
    assert cp.bam(40_000, 10_000, 50, 3) == (150_200, 33_536) and cp.thoi_gian(150_200, 33_536) == 149_164.0
    assert cp.theo_khoi(10_000, 40_000, 400) == (1_050_000, 52)
    assert cp.thoi_gian(1_050_000, 52) == 105_208.0
    assert cp.tran(10_000, 400) == 25 and 400 // 26 == 15
    assert cp.bam(40_000, 10_000, 25, 15) == (150_100, 6_768) and cp.thoi_gian(150_100, 6_768) == 42_082.0
    assert round(105_208 / 42_082, 1) == 2.5
    # PE 15.3 (b)–(d), chuyển sang exercises.md; với M = 30 làm phép kiểm
    assert cp.theo_khoi(800, 1_500, 30) == (44_300, 58)
    assert cp.sap_xep(800, 30) == (1, 2_400, 854) and cp.sap_xep(1_500, 30) == (2, 7_500, 4_600)
    assert cp.tron_chua_sap(1_500, 800, 30) == (14_500, 10_054) and cp.thoi_gian(14_500, 10_054) == 41_666.0
    assert cp.thoi_gian(44_300, 58) == 4_662.0
    assert cp.tran(800, 29) == 28 and 28 + 1 <= 29 and cp.tran(800, 28) == 29 and 29 + 1 > 28
    assert cp.tran(800, 30) == 27
    assert cp.bam(1_500, 800, 27, 1) == (7_008, 4_708) and cp.thoi_gian(7_008, 4_708) == 19_532.8
    # câu hỏi tự kiểm tra Mục 6
    assert cp.theo_khoi(10_000, 40_000, 1_000)[0] == 450_000 and cp.tran(10_000, 1_000) == 10
    assert cp.bam(40_000, 10_000, 10, 1, False)[0] == 150_000
    assert round(3 * 24.6, 6) == 73.8 and cp.thoi_gian(400, 1) == 44.0
    bao("Mục 6: bảng 1 (dùng chỉ mục 123 410 ms); 205 408 / 149 164 ms; 105 208 / 42 082 ms; PE 15.3 khớp")


def kiem_tinh_huong():
    # Tình huống 13.1: M = 20 hai lượt, M = 21 một lượt
    assert cp.sap_xep(400, 20) == (2, 2_000, 1_240) and cp.thoi_gian(2_000, 1_240) == 5_160.0
    assert cp.sap_xep(400, 21) == (1, 1_200, 440) and cp.thoi_gian(1_200, 440) == 1_880.0
    # Tình huống 13.2: một môn chiếm 3 000 bản ghi đăng ký
    assert 3_000 // 25 == 120 and cp.tran(400, 25) == 16 and 400 // 16 == 25
    assert cp.theo_khoi(50, 120, 25) == (410, 6)
    # Tình huống 13.1: 400 khối 4 KB = 1,6 MB; M = 20 là 80 kB, M = 21 là 84 kB, đều >= 64 kB
    assert 400 * 4 == 1_600 and 20 * 4 == 80 and 21 * 4 == 84 and 80 >= 64
    # Tình huống 13.3: quan hệ ngoài còn n' bản ghi sau phép chọn
    assert cp.thoi_gian(400, 1) == 44.0
    assert round(3 * 12.3, 6) == 36.9 and round(4 * 12.3, 6) == 49.2
    assert 1 * 24.6 <= 44 and round(2 * 24.6, 6) == 49.2
    # Câu hỏi ôn cuối chương
    assert cp.sap_xep(400, 10) == (2, 2_000, 1_280) and cp.thoi_gian(2_000, 1_280) == 5_320.0
    assert cp.theo_khoi(1_000, 1_000, 12) == (101_000, 200)
    assert cp.theo_khoi(1_000, 1_000, 40)[0] == 28_000 and cp.tran(1_000, 40) == 25
    assert cp.bam(1_000, 1_000, 25, 1, False)[0] == 6_000
    bao("Tình huống: M = 20 tốn 5 160 ms, M = 21 tốn 1 880 ms; 410 lần truyền; mốc 3 và 1 bản ghi")


if __name__ == "__main__":
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_muc_6()
    kiem_tinh_huong()
    print("Mọi phép kiểm của Bài 13 đều đạt.")
