# -*- coding: utf-8 -*-
"""Kiểm tra tự chạy gói thực hành Bài 12: chạy lại các ví dụ của ghi chú và
các Bài tập 12.9, 12.11, 12.15, so với số và trạng thái ghi trong ghi chú.

Dữ kiện: bảng giảng viên mười hai bản ghi, các giá trị băm bốn bit đầu và các
bài tập lấy từ Silberschatz và cộng sự (2019); mã và phép kiểm do học phần viết.
Chạy: python3 check_practice.py  (từ thư mục code).
"""

import argparse
import math
import random
import sys
import unittest

from dem_khoi import Dia, tao_tep, quet, tim_nhi_phan_khoi
import bplus_tree as bt
import bam_mo_rong as bm
import tron_danh_sach as td

# Bảng giảng viên, xếp theo ID: (ID, name, dept_name, salary).
GIANG_VIEN = [
    (10101, "Srinivasan", "Comp. Sci.", 65000),
    (12121, "Wu", "Finance", 90000),
    (15151, "Mozart", "Music", 40000),
    (22222, "Einstein", "Physics", 95000),
    (32343, "El Said", "History", 60000),
    (33456, "Gold", "Physics", 87000),
    (45565, "Katz", "Comp. Sci.", 75000),
    (58583, "Califieri", "History", 62000),
    (76543, "Singh", "Finance", 80000),
    (76766, "Crick", "Biology", 72000),
    (83821, "Brandt", "Comp. Sci.", 92000),
    (98345, "Kim", "Elec. Eng.", 80000),
]

# Bốn bit đầu của giá trị băm 32 bit theo khoa (Silberschatz và cộng sự 2019, Hình 24.9).
BON_BIT = {"Biology": 0b0010, "Comp. Sci.": 0b1111, "Elec. Eng.": 0b0100,
           "Finance": 0b1010, "History": 0b1100, "Music": 0b0011, "Physics": 0b1001}
# 28 bit sau chọn khác nhau giữa các khoa: hai khoa khác nhau có giá trị băm khác nhau.
BAM_KHOA = {k: (b << 28) | (i + 1) for i, (k, b) in enumerate(sorted(BON_BIT.items()))}

# Cây theo tên, n = 4 (Silberschatz và cộng sự 2019, Hình 14.9).
CAY_TEN = (["Mozart"], [
    (["Einstein", "Gold"], [["Brandt", "Califieri", "Crick"],
                            ["Einstein", "El Said"],
                            ["Gold", "Katz", "Kim"]]),
    (["Srinivasan"], [["Mozart", "Singh"], ["Srinivasan", "Wu"]]),
])


def ms(dia):
    return dia.thoi_gian()


class TestMoHinhChiPhi(unittest.TestCase):
    """Mô hình chi phí I/O, quét tuyến tính và tìm nhị phân trên khối."""

    def test_400_khoi(self):
        dia = Dia()
        tep = tao_tep(dia, list(range(400)), 1)
        quet(dia, tep, lambda r: False)
        self.assertEqual(ms(dia), 44.0)
        dia.dat_lai()
        for k in tep:
            dia.doc_ngau_nhien(k)
        self.assertEqual(ms(dia), 1640.0)

    def test_tim_76766_bon_khoi(self):
        dia = Dia()
        tep = tao_tep(dia, GIANG_VIEN, 3)
        self.assertEqual(len(tep), 4)
        kq = quet(dia, tep, lambda r: r[0] == 76766, dung_som=True)
        self.assertEqual([r[1] for r in kq], ["Crick"])
        self.assertEqual((dia.so_dinh_vi, dia.so_truyen, ms(dia)), (1, 4, 4.4))
        dia.dat_lai()
        vet = []
        r = tim_nhi_phan_khoi(dia, tep, 76766, lambda r: r[0], vet)
        self.assertEqual(r[1], "Crick")
        self.assertEqual(vet, [(1, 4, 2), (3, 4, 3), (4, 4, 4)])
        self.assertEqual((dia.so_dinh_vi, dia.so_truyen, ms(dia)), (3, 3, 12.3))
        self.assertEqual(math.floor(math.log2(4)) + 1, 3)

    def test_bang_dang_ky_hoc(self):
        dia = Dia()
        tep = tao_tep(dia, list(range(1, 10001)), 25)
        self.assertEqual(len(tep), 400)
        quet(dia, tep, lambda r: False)
        self.assertEqual(ms(dia), 44.0)
        xau_nhat = 0
        for t in range(400):
            dia.dat_lai()
            self.assertEqual(tim_nhi_phan_khoi(dia, tep, 25 * t + 1, lambda r: r), 25 * t + 1)
            xau_nhat = max(xau_nhat, dia.so_truyen)
        self.assertEqual(xau_nhat, 9)
        self.assertEqual(math.ceil(math.log2(401)), 9)
        self.assertEqual(round(9 * 4.1, 9), 36.9)
        self.assertEqual(round(44 - 36.9, 9), 7.1)

    def test_nguong_330_khoi(self):
        def xau_nhat_nhi_phan(b):
            return 4.1 * (math.floor(math.log2(b)) + 1)
        b = next(b for b in range(1, 2000) if xau_nhat_nhi_phan(b) < 4 + 0.1 * b)
        self.assertEqual(b, 330)
        # Số lần đọc xấu nhất mô phỏng khớp cận với b = 329, 330.
        for b in (329, 330):
            dia = Dia()
            tep = tao_tep(dia, list(range(b)), 1)
            xau = 0
            for v in range(b):
                dia.dat_lai()
                tim_nhi_phan_khoi(dia, tep, v, lambda r: r)
                xau = max(xau, dia.so_truyen)
            self.assertEqual(xau, math.floor(math.log2(b)) + 1)


class TestBPlusTree(unittest.TestCase):
    """Cây theo tên giảng viên, n = 4: tìm, tìm khoảng, chèn; Bài tập 12.9."""

    def setUp(self):
        self.dia = Dia()
        self.tep = tao_tep(self.dia, GIANG_VIEN, 3)
        vi_tri = {r[1]: (self.tep[t // 3], t % 3) for t, r in enumerate(GIANG_VIEN)}
        self.cay = bt.nap_cay(self.dia, 4, CAY_TEN, lambda K: vi_tri.get(K, ("mới", K)))

    def test_cay_hop_le(self):
        self.assertEqual(bt.kiem_bat_bien(self.cay), [])
        self.assertEqual(bt.chieu_cao(self.cay), 3)
        self.assertEqual(bt.chuoi_la(self.cay), sorted(r[1] for r in GIANG_VIEN))

    def test_tim_katz(self):
        C, duong = bt.tim_la(self.cay, "Katz")
        self.assertEqual([N.khoa for N in duong],
                         [["Mozart"], ["Einstein", "Gold"], ["Gold", "Katz", "Kim"]])
        self.dia.dat_lai()
        khoi, o = bt.tim(self.cay, "Katz")
        self.assertEqual(self.dia.doc_ngau_nhien(khoi)[o][1], "Katz")
        self.assertEqual((self.dia.so_truyen, ms(self.dia)), (4, 16.4))
        self.assertIsNone(bt.tim(self.cay, "Lamport"))

    def test_doi_cho_hai_con_tro(self):
        # Đổi P_2 và P_3 của nút [Einstein | Gold]: hỏng tính chất khoảng.
        goc = self.dia.xem(self.cay.goc)
        N = self.dia.xem(goc.con[0])
        N.con[1], N.con[2] = N.con[2], N.con[1]
        self.dia.ghi(N.id, N)
        self.assertTrue(bt.kiem_bat_bien(self.cay))
        C, _ = bt.tim_la(self.cay, "Katz")
        self.assertEqual(C.khoa, ["Einstein", "El Said"])
        self.assertIsNone(bt.tim(self.cay, "Katz"))

    def test_tim_khoang_el_said_kim(self):
        kq = bt.tim_khoang(self.cay, "El Said", "Kim")
        self.assertEqual([K for K, _ in kq], ["El Said", "Gold", "Katz", "Kim"])
        self.assertEqual(self.dia.so_truyen, 5)
        m, n, h = 4, 4, 3
        self.assertLessEqual(5, h + m // math.ceil((n - 1) / 2) + 1)
        self.assertEqual(h + m // math.ceil((n - 1) / 2) + 1, 6)

    def test_chen_adams_roi_lamport(self):
        bt.chen(self.cay, "Adams", ("mới", "Adams"))
        self.assertEqual(bt.theo_muc(self.cay), [
            [["Mozart"]],
            [["Califieri", "Einstein", "Gold"], ["Srinivasan"]],
            [["Adams", "Brandt"], ["Califieri", "Crick"], ["Einstein", "El Said"],
             ["Gold", "Katz", "Kim"], ["Mozart", "Singh"], ["Srinivasan", "Wu"]],
        ])
        self.assertEqual((self.dia.so_truyen, self.dia.so_ghi), (3, 3))
        self.assertEqual(bt.kiem_bat_bien(self.cay), [])

        self.dia.dat_lai()
        bt.chen(self.cay, "Lamport", ("mới", "Lamport"))
        self.assertEqual(bt.theo_muc(self.cay), [
            [["Gold", "Mozart"]],
            [["Califieri", "Einstein"], ["Kim"], ["Srinivasan"]],
            [["Adams", "Brandt"], ["Califieri", "Crick"], ["Einstein", "El Said"],
             ["Gold", "Katz"], ["Kim", "Lamport"], ["Mozart", "Singh"],
             ["Srinivasan", "Wu"]],
        ])
        self.assertEqual(self.dia.so_truyen, 3)
        self.assertEqual(self.dia.so_ghi, 5)
        self.assertLessEqual(self.dia.so_ghi, 2 * 3 + 1)
        self.assertEqual(bt.chieu_cao(self.cay), 3)
        self.assertEqual(bt.kiem_bat_bien(self.cay), [])

    def test_bai_tap_12_9(self):
        cay = bt.CayBPlus(Dia(), 4)
        sau = {}
        for v in (2, 3, 5, 7, 11, 17, 19, 23, 29, 31):
            bt.chen(cay, v, None)
            sau[v] = bt.theo_muc(cay)
            self.assertEqual(bt.kiem_bat_bien(cay), [])
        self.assertEqual(sau[5], [[[2, 3, 5]]])
        self.assertEqual(sau[7], [[[5]], [[2, 3], [5, 7]]])
        self.assertEqual(sau[17], [[[5, 11]], [[2, 3], [5, 7], [11, 17]]])
        self.assertEqual(sau[23], [[[5, 11, 19]], [[2, 3], [5, 7], [11, 17], [19, 23]]])
        cau_a = [[[19]], [[5, 11], [29]], [[2, 3], [5, 7], [11, 17], [19, 23], [29, 31]]]
        self.assertEqual(sau[31], cau_a)
        bt.chen(cay, 9, None)
        self.assertEqual(bt.theo_muc(cay), [[[19]], [[5, 11], [29]],
                                            [[2, 3], [5, 7, 9], [11, 17], [19, 23], [29, 31]]])
        bt.chen(cay, 10, None)
        self.assertEqual(bt.theo_muc(cay), [[[19]], [[5, 9, 11], [29]],
                                            [[2, 3], [5, 7], [9, 10], [11, 17], [19, 23], [29, 31]]])
        bt.chen(cay, 8, None)
        self.assertEqual(bt.theo_muc(cay), [[[19]], [[5, 9, 11], [29]],
                                            [[2, 3], [5, 7, 8], [9, 10], [11, 17], [19, 23], [29, 31]]])
        self.assertEqual(bt.chuoi_la(cay), [2, 3, 5, 7, 8, 9, 10, 11, 17, 19, 23, 29, 31])
        self.assertEqual(bt.chieu_cao(cay), 3)
        self.assertLessEqual(3, math.ceil(math.log2(13)))
        self.assertEqual(bt.kiem_bat_bien(cay), [])

    def test_bang_dang_ky_hoc_n20(self):
        dia = Dia()
        cay = bt.CayBPlus(dia, 20)
        for v in range(1, 10001):
            bt.chen(cay, v, v)
        self.assertEqual(bt.kiem_bat_bien(cay), [])
        h = bt.chieu_cao(cay)
        self.assertLessEqual(h, math.ceil(math.log(10000, 10)))
        self.assertEqual(h, 4)
        dia.dat_lai()
        self.assertEqual(bt.tim(cay, 4321), 4321)
        self.assertEqual(round((dia.so_truyen + 1) * 4.1, 9), 20.5)   # cộng 1 khối bản ghi
        self.assertEqual(round(2 * 4.1, 9), 8.2)                    # ba mức trên trong bộ đệm

    def test_chen_ngau_nhien_giu_bat_bien_va_chi_phi(self):
        rng = random.Random(12)
        for n in (3, 4, 5, 7):
            dia = Dia()
            cay = bt.CayBPlus(dia, n)
            khoa = rng.sample(range(10000), 400)
            for v in khoa:
                h = bt.chieu_cao(cay)
                dia.dat_lai()
                bt.chen(cay, v, v)
                self.assertEqual(dia.so_truyen, h)
                self.assertLessEqual(dia.so_ghi, 2 * h + 1)
            self.assertEqual(bt.kiem_bat_bien(cay), [])
            self.assertEqual(bt.chuoi_la(cay), sorted(khoa))
            if n >= 4:
                self.assertLessEqual(bt.chieu_cao(cay), math.ceil(math.log(400, -(-n // 2))))
            for lb, ub in ((100, 2000), (5000, 5000), (-5, 20000)):
                kq = [K for K, _ in bt.tim_khoang(cay, lb, ub)]
                self.assertEqual(kq, sorted(v for v in khoa if lb <= v <= ub))


class TestBamTinh(unittest.TestCase):
    """Băm tĩnh theo mã giảng viên: tổng chữ số mod 8, mỗi thùng 2 bản ghi."""

    def setUp(self):
        self.dia = Dia()
        h = lambda v: sum(int(c) for c in str(v)) % 8
        self.T = bm.BangBamTinh(self.dia, 8, 2, h, lambda r: r[0])
        for r in GIANG_VIEN:
            bm.chen_bam_tinh(self.T, r)

    def test_noi_dung_thung(self):
        self.assertEqual(bm.noi_dung_tinh(self.T), [
            [76766], [45565, 76543], [22222], [10101], [],
            [15151, 33456, 58583, 98345], [83821], [12121, 32343]])
        thung5 = self.dia.xem(self.T.khoi_cua_thung(5))
        self.assertEqual([r[0] for r in thung5["ban_ghi"]], [15151, 33456])
        self.assertEqual([r[0] for r in self.dia.xem(thung5["tran"])["ban_ghi"]],
                         [58583, 98345])

    def test_tra_cuu(self):
        self.dia.dat_lai()
        self.assertEqual(bm.tra_bam_tinh(self.T, 22222)[0][1], "Einstein")
        self.assertEqual(self.dia.so_truyen, 1)
        self.dia.dat_lai()
        self.assertEqual(bm.tra_bam_tinh(self.T, 98345)[0][1], "Kim")
        self.assertEqual(self.dia.so_truyen, 2)

    def test_khoang_10000_20000(self):
        self.assertEqual([self.T.h(v) for v in (10101, 12121, 15151)], [3, 7, 5])

    def test_bang_dang_ky_hoc(self):
        n_B = int(10000 / 25 * 1.2)
        self.assertEqual(n_B, 480)
        self.assertEqual(round(10000 / 480, 1), 20.8)
        self.assertEqual(math.ceil(round(100000 / 480, 1) / 25), 9)
        dia = Dia()
        T = bm.BangBamTinh(dia, n_B, 25, lambda v: v % n_B, lambda r: r)
        dia.dinh_vi(T.khoi_cua_thung(0))           # truy vấn khoảng đọc mọi thùng
        for j in range(n_B):
            dia.doc(T.khoi_cua_thung(j))
        self.assertEqual(ms(dia), 52.0)


class TestBamMoRong(unittest.TestCase):
    """Băm mở rộng theo khoa với bốn bit đầu của sách; Bài tập 12.11."""

    def tao(self):
        dia = Dia()
        T = bm.BangBamMoRong(dia, 2, lambda k: BAM_KHOA[k], lambda r: r[2])
        return dia, T

    def trang_thai(self, T):
        return bm.trang_thai(T, ten=lambda r: r[1])

    def test_giang_vien(self):
        dia, T = self.tao()
        tt = []
        for r in GIANG_VIEN:
            bm.chen_mo_rong(T, r)
            tt.append(self.trang_thai(T))
            self.assertEqual(bm.kiem_bat_bien(T), [])
        self.assertEqual(tt[2], (1, [(["0"], ["Mozart"], 1),
                                     (["1"], ["Srinivasan", "Wu"], 1)]))
        self.assertEqual(tt[3], (2, [(["00", "01"], ["Mozart"], 1),
                                     (["10"], ["Wu", "Einstein"], 2),
                                     (["11"], ["Srinivasan"], 2)]))
        self.assertEqual(tt[4], (2, [(["00", "01"], ["Mozart"], 1),
                                     (["10"], ["Wu", "Einstein"], 2),
                                     (["11"], ["Srinivasan", "El Said"], 2)]))
        self.assertEqual(tt[5], (3, [(["000", "001", "010", "011"], ["Mozart"], 1),
                                     (["100"], ["Einstein", "Gold"], 3),
                                     (["101"], ["Wu"], 3),
                                     (["110", "111"], ["Srinivasan", "El Said"], 2)]))
        self.assertEqual(tt[6], (3, [(["000", "001", "010", "011"], ["Mozart"], 1),
                                     (["100"], ["Einstein", "Gold"], 3),
                                     (["101"], ["Wu"], 3),
                                     (["110"], ["El Said"], 3),
                                     (["111"], ["Srinivasan", "Katz"], 3)]))
        self.assertEqual(tt[11], (3, [(["000", "001"], ["Mozart", "Crick"], 2),
                                      (["010", "011"], ["Kim"], 2),
                                      (["100"], ["Einstein", "Gold"], 3),
                                      (["101"], ["Wu", "Singh"], 3),
                                      (["110"], ["El Said", "Califieri"], 3),
                                      (["111"], ["Srinivasan", "Katz", "Brandt"], 3)]))
        # Brandt nằm ở thùng tràn của thùng 111.
        thung_111 = dia.xem(T.bang[0b111])
        self.assertEqual([r[1] for r in dia.xem(thung_111["tran"])["ban_ghi"]], ["Brandt"])
        self.assertEqual(len(set(T.bang)), 6)
        # Tra cứu đọc 1 thùng khi thùng không có chuỗi tràn.
        dia.dat_lai()
        self.assertEqual([r[1] for r in bm.tra_mo_rong(T, "Music")], ["Mozart"])
        self.assertEqual(dia.so_truyen, 1)

    def test_chen_music_vao_trang_thai_cuoi(self):
        dia, T = self.tao()
        for r in GIANG_VIEN:
            bm.chen_mo_rong(T, r)
        bm.chen_mo_rong(T, (99999, "Music", "Music", 0))
        g, cac_thung = self.trang_thai(T)
        self.assertEqual(g, 4)
        self.assertEqual(cac_thung[:3], [(["0000", "0001"], [], 3),
                                         (["0010"], ["Crick"], 4),
                                         (["0011"], ["Mozart", "Music"], 4)])
        self.assertEqual(bm.kiem_bat_bien(T), [])

    def test_tach_thung_co_chuoi_tran(self):
        # Một khoa mới có bốn bit đầu 1110 tới thùng 111 đang có thùng tràn chứa Brandt.
        dia = Dia()
        T = bm.BangBamMoRong(dia, 2, lambda k: BAM_KHOA.get(k, 0b1110 << 28),
                             lambda r: r[2])
        for r in GIANG_VIEN:
            bm.chen_mo_rong(T, r)
        bm.chen_mo_rong(T, (1, "X", "Khoa mới", 0))
        g, cac_thung = self.trang_thai(T)
        self.assertEqual(g, 4)
        self.assertEqual(cac_thung[-2:], [(["1110"], ["X"], 4),
                                          (["1111"], ["Srinivasan", "Katz", "Brandt"], 4)])
        self.assertEqual(bm.kiem_bat_bien(T), [])

    def test_bai_tap_12_11(self):
        dia = Dia()
        T = bm.BangBamMoRong(dia, 3, lambda x: x % 8, lambda x: x, so_bit=3)
        khoa = (2, 3, 5, 7, 11, 17, 19, 23, 29, 31)
        self.assertEqual([format(x % 8, "03b") for x in khoa],
                         ["010", "011", "101", "111", "011", "001", "011", "111", "101", "111"])
        tt = {}
        for x in khoa:
            bm.chen_mo_rong(T, x)
            tt[x] = bm.trang_thai(T)
            self.assertEqual(bm.kiem_bat_bien(T), [])
        self.assertEqual(tt[7], (1, [(["0"], [2, 3], 1), (["1"], [5, 7], 1)]))
        self.assertEqual(tt[17], (2, [(["00"], [17], 2), (["01"], [2, 3, 11], 2),
                                      (["10", "11"], [5, 7], 1)]))
        self.assertEqual(tt[19], (3, [(["000", "001"], [17], 2), (["010"], [2], 3),
                                      (["011"], [3, 11, 19], 3),
                                      (["100", "101", "110", "111"], [5, 7], 1)]))
        self.assertEqual(tt[29], (3, [(["000", "001"], [17], 2), (["010"], [2], 3),
                                      (["011"], [3, 11, 19], 3),
                                      (["100", "101"], [5, 29], 2),
                                      (["110", "111"], [7, 23], 2)]))
        self.assertEqual(tt[31], (3, [(["000", "001"], [17], 2), (["010"], [2], 3),
                                      (["011"], [3, 11, 19], 3),
                                      (["100", "101"], [5, 29], 2),
                                      (["110", "111"], [7, 23, 31], 2)]))
        # Cấu trúc cuối không phụ thuộc thứ tự chèn.
        for seed in range(5):
            T2 = bm.BangBamMoRong(Dia(), 3, lambda x: x % 8, lambda x: x, so_bit=3)
            thu_tu = list(khoa)
            random.Random(seed).shuffle(thu_tu)
            for x in thu_tu:
                bm.chen_mo_rong(T2, x)
            g, cac_thung = bm.trang_thai(T2)
            self.assertEqual((g, [(m, sorted(nd), gj) for m, nd, gj in cac_thung]),
                             (3, [(m, sorted(nd), gj) for m, nd, gj in tt[31][1]]))

    def test_chen_ngau_nhien_giu_bat_bien(self):
        rng = random.Random(7)
        T = bm.BangBamMoRong(Dia(), 4, lambda x: (x * 2654435761) % 2 ** 32, lambda x: x)
        khoa = rng.sample(range(10 ** 6), 500)
        for x in khoa:
            bm.chen_mo_rong(T, x)
        self.assertEqual(bm.kiem_bat_bien(T), [])
        for x in khoa[:50]:
            self.assertEqual(bm.tra_mo_rong(T, x), [x])


class TestBitmap(unittest.TestCase):
    """Bitmap Index của bảng giảng viên và ba truy vấn bitmap."""

    def bitmap(self, P):
        return "".join("1" if P(r) else "0" for r in GIANG_VIEN)

    def test_finance_va_luong_80000(self):
        F = self.bitmap(lambda r: r[2] == "Finance")
        L = self.bitmap(lambda r: r[3] == 80000)
        self.assertEqual((F, L), ("010000001000", "000000001001"))
        kq = td.ra_chuoi(td.va(td.tu_chuoi(F), td.tu_chuoi(L)), 12)
        self.assertEqual(kq, "000000001000")
        self.assertEqual(td.vi_tri(kq), [9])

    def test_bitmap_index(self):
        khoa = {k: self.bitmap(lambda r, k=k: r[2] == k) for k in BON_BIT}
        self.assertEqual(khoa, {
            "Comp. Sci.": "100000100010", "Physics": "000101000000",
            "Finance": "010000001000", "History": "000010010000",
            "Music": "001000000000", "Biology": "000000000100",
            "Elec. Eng.": "000000000001"})
        self.assertEqual(self.bitmap(lambda r: r[3] < 80000), "101010110100")
        self.assertEqual(self.bitmap(lambda r: r[3] >= 80000), "010101001011")
        # Bài tập 12.4: OR các bitmap khoa cho bitmap tồn tại.
        E = [0]
        for s in khoa.values():
            E = td.hoac(E, td.tu_chuoi(s))
        self.assertEqual(td.ra_chuoi(E, 12), "111111111111")

    def test_ba_truy_van(self):
        CS, PH = td.tu_chuoi("100000100010"), td.tu_chuoi("000101000000")
        L80 = td.tu_chuoi("010101001011")
        a = td.hoac(CS, PH)
        self.assertEqual(td.ra_chuoi(a, 12), "100101100010")
        self.assertEqual(td.vi_tri(td.ra_chuoi(a, 12)), [1, 4, 6, 7, 11])
        b = td.ra_chuoi(td.va(a, L80), 12)
        self.assertEqual(b, "000101000010")
        self.assertEqual(len(td.vi_tri(b)), 3)
        E = td.tu_chuoi("111011111111")                # sau khi xóa bản ghi 4
        c = td.ra_chuoi(td.khong(CS, E), 12)
        self.assertEqual(c, "011011011101")
        self.assertEqual(len(td.vi_tri(c)), 8)
        # Câu hỏi tự kiểm tra: khoa của bản ghi 4 rỗng, không xóa bản ghi nào.
        E = td.tu_chuoi("111111111111")
        B_null = td.tu_chuoi("000100000000")
        self.assertEqual(td.ra_chuoi(td.khong(CS, E, B_null), 12), "011011011101")
        self.assertEqual(len(td.vi_tri(td.ra_chuoi(td.khong(CS, E), 12))), 9)

    def test_mot_bit_moi_khoi(self):
        CS = self.bitmap(lambda r: r[2] == "Comp. Sci.")
        L80 = self.bitmap(lambda r: r[3] >= 80000)
        theo_khoi = lambda s: "".join("1" if "1" in s[3 * t:3 * t + 3] else "0" for t in range(4))
        self.assertEqual((theo_khoi(CS), theo_khoi(L80)), ("1011", "1111"))
        self.assertEqual(td.ra_chuoi(td.va(td.tu_chuoi(theo_khoi(CS)),
                                           td.tu_chuoi(theo_khoi(L80))), 4), "1011")
        self.assertEqual(td.ra_chuoi(td.va(td.tu_chuoi(CS), td.tu_chuoi(L80)), 12),
                         "000000000010")

    def test_kich_thuoc_bang_dang_ky_hoc(self):
        X = td.tu_chuoi("1" * 10000, w=32)
        self.assertEqual(len(td.va(X, X)), 313)
        self.assertEqual(10000 // 8, 1250)
        self.assertEqual(math.ceil(10000 / (8 * 4096)), 1)

    def test_ngau_nhien(self):
        rng = random.Random(3)
        n = 200
        x = "".join(rng.choice("01") for _ in range(n))
        y = "".join(rng.choice("01") for _ in range(n))
        e = "".join(rng.choice("0111") for _ in range(n))
        X, Y, E = td.tu_chuoi(x), td.tu_chuoi(y), td.tu_chuoi(e)
        self.assertEqual(td.ra_chuoi(td.va(X, Y), n),
                         "".join("1" if a + b == "11" else "0" for a, b in zip(x, y)))
        self.assertEqual(td.ra_chuoi(td.hoac(X, Y), n),
                         "".join("1" if "1" in a + b else "0" for a, b in zip(x, y)))
        self.assertEqual(td.ra_chuoi(td.khong(X, E), n),
                         "".join("1" if a == "0" and c == "1" else "0" for a, c in zip(x, e)))


class TestTron(unittest.TestCase):
    """Trộn danh sách đảo trên bốn tài liệu; ít nhất k trong q; Bài tập 12.15."""

    DATA, CLEAN, BASE = [1, 2], [1, 3], [2, 4]

    def test_ba_truy_van(self):
        so = td.DemSoSanh()
        self.assertEqual(td.tron(self.DATA, self.CLEAN, "giao", so), [1])
        self.assertLessEqual(so.so_lan, 4)
        self.assertEqual(td.tron(self.DATA, self.BASE, "hop"), [1, 2, 4])
        self.assertEqual(td.tron(self.DATA, self.CLEAN, "hieu"), [2])

    def test_thoi_gian_doc_hai_danh_sach(self):
        dia = Dia()
        k1 = td.ghi_danh_sach(dia, self.DATA, 100)
        k2 = td.ghi_danh_sach(dia, self.CLEAN, 100)
        dia.dat_lai()
        L1, L2 = td.doc_danh_sach(dia, k1), td.doc_danh_sach(dia, k2)
        self.assertEqual(td.tron(L1, L2, "giao"), [1])
        self.assertEqual(ms(dia), 8.2)

    def test_danh_sach_khong_tang_nghiem_ngat(self):
        self.assertEqual(td.tron([1, 2, 2, 5], [2, 5], "hop"), [1, 2, 2, 5])

    def test_tron_ngau_nhien(self):
        rng = random.Random(5)
        for _ in range(200):
            A = sorted(rng.sample(range(60), rng.randint(0, 25)))
            B = sorted(rng.sample(range(60), rng.randint(0, 25)))
            so = td.DemSoSanh()
            self.assertEqual(td.tron(A, B, "giao", so), sorted(set(A) & set(B)))
            self.assertLessEqual(so.so_lan, len(A) + len(B))
            self.assertEqual(td.tron(A, B, "hop"), sorted(set(A) | set(B)))
            self.assertEqual(td.tron(A, B, "hieu"), sorted(set(A) - set(B)))

    def test_k_trong_q_bang_heap(self):
        vet = []
        kq = td.k_trong_q([self.DATA, self.CLEAN, self.BASE], 2, vet)
        self.assertEqual(kq, [1, 2])
        # Chỉ số danh sách: 0 = data, 1 = clean, 2 = base.
        self.assertEqual(vet, [
            ([(1, 0), (1, 1), (2, 2)], [(1, 0), (1, 1)], 2, True),
            ([(2, 0), (2, 2), (3, 1)], [(2, 0), (2, 2)], 2, True),
            ([(3, 1), (4, 2)], [(3, 1)], 1, False),
            ([(4, 2)], [(4, 2)], 1, False),
        ])
        self.assertEqual(sum(len(lay) for _, lay, _, _ in vet), 6)     # T lần lấy đỉnh

    def test_bai_tap_12_15(self):
        Ls = [self.DATA, self.CLEAN, self.BASE]
        self.assertEqual(td.k_trong_q(Ls, 3), [])
        self.assertEqual(td.tron_lan_luot(Ls, 3), [])
        self.assertEqual(td.tron_lan_luot(Ls, 2), [1, 2])
        q, T = 3, 6
        so = td.DemSoSanh()
        td.tron_lan_luot(Ls, 2, so)
        self.assertLessEqual(so.so_lan, T * (q + 1) / 2)
        # Các danh sách cùng dài T/q: số lần so của trộn lần lượt không vượt T(q+1)/2.
        rng = random.Random(15)
        for q in (2, 4, 8, 16):
            Ls = [sorted(rng.sample(range(400), 20)) for _ in range(q)]
            T = 20 * q
            so = td.DemSoSanh()
            kq = td.tron_lan_luot(Ls, 2, so)
            self.assertLessEqual(so.so_lan, T * (q + 1) / 2)
            for k in range(1, q + 1):
                dung = sorted(u for u in set().union(*Ls)
                              if sum(u in L for L in Ls) >= k)
                self.assertEqual(td.k_trong_q(Ls, k), dung)
                self.assertEqual(td.tron_lan_luot(Ls, k), dung)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Kiểm tra gói thực hành Bài 12")
    parser.add_argument("-q", "--quiet", action="store_true", help="chỉ in tổng kết")
    args = parser.parse_args(argv)
    suite = unittest.TestSuite()
    for cls in (TestMoHinhChiPhi, TestBPlusTree, TestBamTinh, TestBamMoRong,
                TestBitmap, TestTron):
        suite.addTest(unittest.defaultTestLoader.loadTestsFromTestCase(cls))
    result = unittest.TextTestRunner(verbosity=1 if args.quiet else 2).run(suite)
    if result.testsRun == 0:
        sys.stderr.write("Lỗi: không có phép kiểm nào được chạy.\n")
        sys.exit(1)
    sys.exit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
