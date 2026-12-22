# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 08 bằng các hàm của gói.

Chạy: python3 check_practice.py                 (in từng phép kiểm)
      python3 check_practice.py -q              (chỉ in dòng kết luận)
      python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN
                (so thân hàm với các khối ```python fold của một ghi chú khác;
                 mặc định ../lecture-note.md)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số làm tròn của ghi chú so bằng round(); cận dưới và
cận trên in trong ghi chú được kiểm theo chiều làm tròn (cận dưới không lớn
hơn, cận trên không nhỏ hơn giá trị tính lại).
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import ast
import contextlib
import inspect
import io
import itertools
import math
import random
import re
import sys
from fractions import Fraction as F
from math import comb
from pathlib import Path

import bloom
import chon_k as ck
import ho_chua
import lay_mau_theo_khoa as lmk
import mo_hinh_dong
import nguong_giam_dan as ngd
from bloom import (HAM_11_BIT, chu_so_le_chan, chuoi, go_bit, h1_le, h2_chan, kiem_tra_bloom,
                   kiem_tra_bloom_co_dem, mang_sau_tung_khoa, xay_bloom, xay_bloom_co_dem)
from chon_k import (beta_sao, can_tren, cap_hai_bit, chon_k, dinh_co_bloom, mat_do_q, p_fp_chinh_xac,
                    p_fp_liet_ke, p_fp_mo_phong, p_mu, p_xap_xi)
from du_lieu import MA_TEN, dong_bay_phan_tu, dong_cam_bien, nam_bo, tap_11_bit, truy_van_11_bit
from ho_chua import (BoSinhCoDinh, can_so_lan_ghi, ho_chua as chay_ho_chua, ho_chua_co_dem,
                     liet_ke_ho_chua, mo_phong_co_mat, so_lan_ghi_ky_vong, vet_ho_chua)
from lay_mau_theo_khoa import (h_omega, lay_mau_bang_nhan, lay_mau_theo_khoa, lay_mau_theo_khoa_co_dem,
                               lay_mau_tung_bo, so_dem_ky_vong_tung_bo, trich_khoa, ty_le_lap,
                               ty_so_menh_de_08_6)
from mo_hinh_dong import CuaSoVong, gia_tri_lon_nhat, phuong_sai_dong, phuong_sai_truc_tiep, vet_vi_du_08_2
from nguong_giam_dan import (dung_dinh_nghia, lay_mau_nguong_giam, lay_mau_nguong_giam_co_dem,
                             vet_nguong_giam, xac_suat_co_mat)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv
N_LOC, M_LOC = 8 * 10 ** 9, 10 ** 9            # bài toán lọc thư: n bit, m địa chỉ


def bao(noi_dung):
    if IN:
        print(noi_dung)


def tron(x, k=4):
    return round(float(x), k)


def can_duoi_in(gia_tri_in, x, k):
    """Cận dưới in với k chữ số thập phân: không lớn hơn x và cách x dưới một đơn vị chữ số cuối."""
    return gia_tri_in <= x < gia_tri_in + 10 ** -k


def can_tren_in(gia_tri_in, x, k):
    """Cận trên in với k chữ số thập phân: không nhỏ hơn x và cách x dưới một đơn vị chữ số cuối."""
    return gia_tri_in - 10 ** -k < x <= gia_tri_in


def gan_trong(tan_suat, p, lan, so_do_lech=5):
    """Tần suất mô phỏng lệch khỏi xác suất p không quá so_do_lech độ lệch chuẩn."""
    return abs(tan_suat - p) <= so_do_lech * math.sqrt(p * (1 - p) / lan)


CAC_CHO_LECH = []


def lech(noi_dung):
    """Ghi một chỗ lệch nhỏ giữa số in trong ghi chú và số tính lại; in ở cuối."""
    CAC_CHO_LECH.append(noi_dung)


def khoa(W):
    return [trich_khoa(x) for x in W]


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú; chạy lại các khối mã
# ---------------------------------------------------------------------------

CAC_MO_DUN = [mo_hinh_dong, lmk, ngd, ho_chua, bloom, ck]
SO_KHOI, SO_HAM, SO_LOP = 7, 23, 1


def so_than_ham(ma):
    """So từng hàm, lớp trong mã nguồn ma với hàm, lớp cùng tên của một mô-đun trong gói."""
    so_ham = so_lop = 0
    for nut in ast.parse(ma).body:
        if isinstance(nut, (ast.FunctionDef, ast.ClassDef)):
            mo_dun = next(md for md in CAC_MO_DUN if nut.name in vars(md)
                          and inspect.getmodule(vars(md)[nut.name]) is md)
            cua_goi = ast.parse(inspect.getsource(getattr(mo_dun, nut.name))).body[0]
            assert ast.dump(cua_goi) == ast.dump(nut), f"thân khác: {nut.name}"
            if isinstance(nut, ast.FunctionDef):
                so_ham += 1
            else:
                so_lop += 1
    return so_ham, so_lop


def kiem_trung_ghi_chu(duong_dan):
    """So các hàm của khối ```python fold trong ghi chú với gói, rồi chạy lại các khối đó."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    khoi = re.findall(r"^```python fold\n(.*?)^```", duong_dan.read_text(encoding="utf-8"),
                      re.S | re.M)
    assert len(khoi) == SO_KHOI, f"{duong_dan.name}: {len(khoi)} khối python fold, cần {SO_KHOI}"
    dem = [so_than_ham(ma) for ma in khoi]
    so_ham, so_lop = sum(a for a, _ in dem), sum(b for _, b in dem)
    assert (so_ham, so_lop) == (SO_HAM, SO_LOP), (so_ham, so_lop)
    # chạy nối tiếp bảy khối trong một không gian tên; các khối chỉ định nghĩa, không in gì
    kgt = {"__name__": "ghi_chu"}
    dau_ra = io.StringIO()
    with contextlib.redirect_stdout(dau_ra):
        exec(compile("\n".join(khoi), str(duong_dan), "exec"), kgt)
    assert dau_ra.getvalue() == ""
    # các dòng chú thích cuối khối
    with contextlib.redirect_stdout(dau_ra):
        assert kgt["gia_tri_lon_nhat"]([1, 5, 2, 7, 4, 0, 3, 5]) == 7
    assert [int(d.split()[2]) for d in dau_ra.getvalue().splitlines()] == [1, 5, 5, 7, 7, 7, 7, 7]
    dong = [('An', 'đồ thị', 1), ('Bình', 'lọc', 2), ('An', 'đệ quy', 3),
            ('An', 'đồ thị', 4), ('Chi', 'lọc', 5)]
    assert [len(kgt["lay_mau_theo_khoa"](dong, kgt["h_omega"](3), a)) for a in (1, 5, 8)] == [3, 4, 5]
    W, tau = kgt["lay_mau_nguong_giam"](dong, kgt["h_omega"](3), 10, 3)
    assert W == [x for x in dong if x[0] == 'An'] and tau == 3
    assert kgt["ho_chua"](list('axcyz'), 2, kgt["BoSinhCoDinh"]([2, 4, 1])) == ['z', 'c']
    B = kgt["xay_bloom"]([25, 159, 585], 11, [kgt["h1_le"], kgt["h2_chan"]])
    assert B == [1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0]
    assert [kgt["kiem_tra_bloom"](y, B, [kgt["h1_le"], kgt["h2_chan"]]) for y in (118, 29, 159)] \
        == ['loại', 'cho qua', 'cho qua']
    assert kgt["chon_k"](8) == 6 and kgt["dinh_co_bloom"](10 ** 9, 0.01) == (10 ** 10, 7)
    assert kgt["dinh_co_bloom"](1, 0.0215) == (9, 6) and kgt["dinh_co_bloom"](1, 0.1) == (5, 3)
    bao(f"Ghi chú: {so_ham} hàm và {so_lop} lớp của {len(khoi)} khối python fold trùng thân với gói; "
        "chạy lại bảy khối, mọi chú thích cuối khối khớp (hàng M, trả 7; 3, 4, 5 bộ; ba bộ An, tau = 3; "
        "['z', 'c']; 10100101010; loại, cho qua, cho qua; 6; (10^10, 7); (9, 6); (5, 3))")


# ---------------------------------------------------------------------------
# Mở đầu, tiên quyết, Mục 1
# ---------------------------------------------------------------------------

def kiem_tien_quyet():
    assert ty_so_menh_de_08_6(10, 10, F(1, 10)) == F(1, 29)
    assert all(ty_so_menh_de_08_6(m1, m2, F(1, 10)) == F(m2, 10 * m1 + 19 * m2)
               for m1 in range(6) for m2 in range(1, 6))
    assert F(10, 20) == F(1, 2) and F(10, 100 + 190) == F(1, 29)
    bao("Mở đầu, tiên quyết: 1/29 thay cho 1/2 với mu1 = mu2 = 10; mu2/(10 mu1 + 19 mu2) với eta = 1/10")


def kiem_muc_1():
    assert 10 * 4 * 86_400 == 3_456_000 and 3_456_000 * 10 ** 6 == 3_456 * 10 ** 9
    # Ví dụ 08.1
    dong = dong_cam_bien()
    cs = CuaSoVong(24)
    for x in dong:
        cs.cap_nhat(x)
    assert max(dong) == 7 and F(sum(dong), len(dong)) == F(27, 8) == F(3375, 1000)
    assert cs.tra_loi() == F(27, 8)
    # Ví dụ 08.2 và Thuật toán 08.2
    hang_M, hang_T = vet_vi_du_08_2(dong)
    assert hang_M == [1, 5, 5, 7, 7, 7, 7, 7] and hang_T == [1, 6, 8, 15, 19, 19, 22, 27]
    with contextlib.redirect_stdout(io.StringIO()):
        assert gia_tri_lon_nhat([]) == float('-inf')                  # trường hợp biên r = 0
        rng = random.Random(8)
        for _ in range(200):
            d = [rng.randint(-50, 50) for _ in range(rng.randint(1, 30))]
            assert gia_tri_lon_nhat(d) == max(d)
    # trạng thái thứ ba: số 2 ở vị trí 3 còn trong bộ đệm 24 ô tới r = 26, mất từ r = 27
    cs = CuaSoVong(24)
    con = []
    for r in range(1, 31):
        cs.cap_nhat(r)                                                  # giá trị = vị trí
        con.append(3 in cs.o)
    assert all(con[r - 1] for r in range(3, 27)) and not any(con[r - 1] for r in range(27, 31))
    assert len(cs.o) + 3 == 27 and cs.so_phep == 4 * 30               # 24 + 3 từ; 4 phép mỗi phần tử
    rng = random.Random(24)
    d = [rng.randint(0, 99) for _ in range(100)]
    cs = CuaSoVong(24)
    for r, x in enumerate(d, start=1):
        cs.cap_nhat(x)
        cuoi = d[max(0, r - 24):r]
        assert cs.tra_loi() == F(sum(cuoi), len(cuoi))
    assert math.ceil(math.log2(2 ** 64)) == 64                         # r < 2^64 vừa 64 bit
    # Bài tập 08.1
    pv = phuong_sai_dong(dong)
    assert pv[-1] == F(129, 8) - F(27, 8) ** 2 == F(303, 64) and float(pv[-1]) == 4.734375
    assert all(pv[r - 1] == phuong_sai_truc_tiep(dong[:r]) for r in range(1, 9))
    # câu hỏi tự kiểm tra
    tra = []
    for day in ([1, 5, 2, 7], [5, 1, 2, 7]):
        cs = CuaSoVong(4)
        for x in day + [4]:
            cs.cap_nhat(x)
        assert sum(day) == 15
        tra.append(cs.tra_loi())
    assert tra == [F(9, 2), F(7, 2)]
    bao("Mục 1: 3 456 000 byte và 3.456·10^12 byte mỗi ngày; Ví dụ 08.1 (7; 27/8 = 3.375; 27/8); "
        "Ví dụ 08.2 (hàng M, hàng T); GIÁ-TRỊ-LỚN-NHẤT trên 200 dòng ngẫu nhiên; bộ đệm vòng 24 ô "
        "(24 + 3 từ, 4 phép, số thứ ba mất từ r = 27); Bài tập 08.1 (303/64 = 4.734375); "
        "câu hỏi tự kiểm tra (4.5 và 3.5)")


# ---------------------------------------------------------------------------
# Mục 2
# ---------------------------------------------------------------------------

def kiem_muc_2():
    assert 10 ** 8 * 30 == 3 * 10 ** 9
    eta = F(1, 10)
    assert eta * eta == F(1, 100) and 2 * eta * (1 - eta) == F(18, 100)
    # Mệnh đề 08.6 bằng liệt kê mọi kết cục giữ/bỏ
    for m1, m2 in [(0, 1), (1, 1), (2, 1), (1, 2), (2, 2), (3, 1)]:
        for e in (F(1, 10), F(1, 3), F(1, 2), F(9, 10)):
            E2, E1 = so_dem_ky_vong_tung_bo(m1, m2, e)
            assert E2 == e * e * m2 and E1 == e * m1 + 2 * e * (1 - e) * m2
            assert E2 / (E2 + E1) == ty_so_menh_de_08_6(m1, m2, e) < F(m2, m1 + m2)
    assert ty_so_menh_de_08_6(5, 3, 1) == F(3, 8)                       # eta -> 1: tỷ lệ thật
    # mô phỏng có hạt giống: tỷ số trên mẫu từng bộ quanh 1/29 với mu1 = mu2 = 10
    rng = random.Random(29)
    dong = [('An', t) for t in range(10)] + [('An', 10 + t) for t in range(10) for _ in range(2)]
    tong2 = tong1 = 0
    for _ in range(20_000):
        W = lay_mau_tung_bo(dong, 0.1, rng)
        dem = {}
        for _, t in W:
            dem[t] = dem.get(t, 0) + 1
        tong2 += sum(1 for c in dem.values() if c == 2)
        tong1 += sum(1 for c in dem.values() if c == 1)
    assert abs(tong2 / (tong1 + tong2) - 1 / 29) < 0.004
    # tỷ lệ lặp của An là 1/2 (Ví dụ 08.3)
    assert ty_le_lap([q for u, q, _ in nam_bo() if u == 'An']) == F(1, 2)
    assert ty_le_lap([q for u, q, r in nam_bo() if u == 'An' and r != 4]) == 0
    # Ví dụ 08.5
    W, bang, vet = lay_mau_bang_nhan(nam_bo(), [0, 7, 4])
    assert khoa(W) == ['An'] * 3 and bang == {'An': 'giữ', 'Bình': 'bỏ', 'Chi': 'bỏ'}
    assert [g for *_, g in vet] == [True, False, True, True, False]
    assert 10 ** 8 * 16 == 16 * 10 ** 8
    # bảng họ h_omega
    assert [[h_omega(o)(t) for o in (0, 3, 9)] for t in ('An', 'Bình', 'Chi')] == [[7, 0, 6], [4, 7, 3], [1, 4, 0]]
    for t in MA_TEN:
        assert sorted(h_omega(o)(t) for o in range(10)) == list(range(10))
    assert [o for o in range(10) if h_omega(o)('An') == 0] == [3]
    assert [o for o in range(10) if h_omega(o)('An') < 3] == [3, 4, 5]
    # Ví dụ 08.6
    cot = {a: [so_ok for so_ok in (lmk.so_nguong(trich_khoa(x), h_omega(3), a) for x in nam_bo())]
           for a in (1, 5, 8)}
    assert cot == {1: [True, False, True, True, False], 5: [True, False, True, True, True],
                   8: [True] * 5}
    dem_bam = []
    for a, co in ((1, 3), (5, 4), (8, 5)):
        W, dem = lay_mau_theo_khoa_co_dem(nam_bo(), h_omega(3), a)
        assert len(W) == co and dem["phép ghi"] == co
        dem_bam.append(dem["phép băm"])
    assert dem_bam == [5, 5, 5]
    # Mệnh đề 08.10 và Hệ quả 08.12 trên họ h_omega
    for a in range(11):
        tong = 0
        for o in range(10):
            h = h_omega(o)
            for r in range(6):
                W = lay_mau_theo_khoa(nam_bo()[:r], h, a)
                assert W == [x for x in nam_bo()[:r] if h(trich_khoa(x)) < a]          # (a)
                for t in MA_TEN:
                    so = sum(1 for x in nam_bo()[:r] if x[0] == t)
                    assert sum(1 for x in W if x[0] == t) in (0, so)                   # trọn khóa
            tong += len(lay_mau_theo_khoa(nam_bo(), h, a))
        for t in MA_TEN:
            assert F(sum(1 for o in range(10) if h_omega(o)(t) < a), 10) == F(a, 10)   # (b)
        assert F(tong, 10) == F(5 * a, 10)                                               # Hệ quả 08.12
    # Ví dụ 08.7
    assert 1_001_000 / 5 == 200_200
    # Bài tập 08.2, 08.3
    assert ty_so_menh_de_08_6(10, 10, F(1, 10)) == F(1, 29)
    assert F(sum(1 for c in range(100) if c < 20), 100) == F(20, 100)
    assert F(sum(1 for c in range(100) if c <= 20), 100) == F(21, 100)
    # câu hỏi tự kiểm tra
    assert ty_so_menh_de_08_6(1, 1, F(1, 2)) == F(1, 5)
    assert [o for o in range(10) if h_omega(o)('Chi') < 5] == [0, 1, 2, 3, 9]
    assert 3 * 10 ** 9 // 10 == 3 * 10 ** 8
    bao("Mục 2: 3·10^9 bộ; 1/100 và 18/100; Mệnh đề 08.6 bằng liệt kê (6 cặp mu, 4 giá trị eta) và "
        "mô phỏng quanh 1/29; Ví dụ 08.3 (1/2, phản ví dụ 0); Ví dụ 08.5; bảng h_omega, omega = 3, "
        "{3, 4, 5}; Ví dụ 08.6 (3, 4, 5 bộ, 5 phép băm); Mệnh đề 08.10 (a), (b) và Hệ quả 08.12 trên "
        "mười hàm, mọi a; Ví dụ 08.7 (200 200); Bài tập 08.2 (1/29), 08.3 (20%, 21%); câu hỏi tự kiểm "
        "tra (1/5; omega trong {0, 1, 2, 3, 9})")


# ---------------------------------------------------------------------------
# Mục 3
# ---------------------------------------------------------------------------

def kiem_muc_3():
    h = h_omega(3)
    # Ví dụ 08.8
    vet = vet_nguong_giam(nam_bo(), h, 10, 3)
    assert [(r, k, tt, ghi, c, W, ts) for r, k, tt, ghi, c, W, ts in vet] == [
        (1, 'An', 9, True, [], ['An'], 9),
        (2, 'Bình', 9, True, [], ['An', 'Bình'], 9),
        (3, 'An', 9, True, [], ['An', 'Bình', 'An'], 9),
        (4, 'An', 9, True, [7], ['An', 'An', 'An'], 6),
        (5, 'Chi', 6, True, [4], ['An', 'An', 'An'], 3)]
    W, tau, dem = lay_mau_nguong_giam_co_dem(nam_bo(), h, 10, 3)
    assert khoa(W) == ['An'] * 3 and tau == 3
    assert W == lay_mau_theo_khoa(nam_bo(), h, tau + 1)                   # mẫu theo khóa với a = 4
    # Mệnh đề 08.14 trên dòng ngẫu nhiên
    rng = random.Random(14)
    for _ in range(300):
        b, G = rng.randint(1, 12), rng.randint(0, 6)
        bang = {t: rng.randrange(b) for t in range(6)}
        dong = [(rng.randrange(6), r) for r in range(rng.randint(0, 25))]
        tau_cu = b - 1
        for r in range(len(dong) + 1):
            W, tau = lay_mau_nguong_giam(dong[:r], bang.__getitem__, b, G)
            assert W == dung_dinh_nghia(dong[:r], bang.__getitem__, tau) and len(W) <= G
            assert tau <= tau_cu
            tau_cu = tau
    # bảng sáu thứ tự và xác suất có mặt
    xs, thu_tu = xac_suat_co_mat(nam_bo(), 10, 3)
    assert xs == {'An': F(1, 3), 'Bình': F(1, 2), 'Chi': F(1, 2)}
    assert {", ".join(t): sorted(m) for t, m in thu_tu.items()} == {
        "An, Bình, Chi": ['An'], "An, Chi, Bình": ['An'], "Bình, An, Chi": ['Bình'],
        "Bình, Chi, An": ['Bình', 'Chi'], "Chi, Bình, An": ['Bình', 'Chi'], "Chi, An, Bình": ['Chi']}
    # Ví dụ 08.9
    p = F(2, 5)
    hang = [comb(5, y) * p ** y * (1 - p) ** (5 - y) for y in (3, 4, 5)]
    assert hang == [F(2304, 10000), F(768, 10000), F(1024, 100000)] and sum(hang) == F(31744, 100000)
    tren_2_r7 = sum(comb(7, y) * p ** y * (1 - p) ** (7 - y) for y in range(3, 8))
    assert tren_2_r7 == F(580096, 10 ** 6) and tron(tren_2_r7, 2) == 0.58
    # Ví dụ 08.10
    assert vet_ho_chua(dong_bay_phan_tu()[:5], 2, [2, 4, 1]) == [
        (1, 'a', None, 'nạp hồ, ô 1', ['a']), (2, 'x', None, 'nạp hồ, ô 2', ['a', 'x']),
        (3, 'c', 2, 'thay ô 2', ['a', 'c']), (4, 'y', 4, 'bỏ', ['a', 'c']),
        (5, 'z', 1, 'thay ô 1', ['z', 'c'])]
    assert chay_ho_chua(dong_bay_phan_tu()[:5], 2, BoSinhCoDinh([2, 4, 1])) == ['z', 'c']
    # Định lý 08.17, Mệnh đề 08.18, Mệnh đề 08.19 bằng liệt kê mọi dãy số rút
    for s in (1, 2, 3):
        for r in range(s, s + 5):
            so, pp, ghi = liet_ke_ho_chua(s, r)
            assert so == math.factorial(r) // math.factorial(s)
            assert len(pp) == comb(r, s) and all(v == F(1, comb(r, s)) for v in pp.values())   # 08.18
            assert all(len(A) == s for A in pp)
            for i in range(1, r + 1):
                assert sum(v for A, v in pp.items() if i in A) == F(s, r)                      # 08.17
            assert ghi == s + sum(F(s, i) for i in range(s + 1, r + 1))                        # 08.19
            if r > s:
                lo, hi = can_so_lan_ghi(s, r)
                assert lo <= ghi <= hi
    assert liet_ke_ho_chua(2, 5)[0] == 60 and liet_ke_ho_chua(2, 4)[0] == 12
    assert F(2, 4) * F(4, 5) == F(2, 5)
    # mô phỏng có hạt giống: s = 2, r = 7, mỗi vị trí có mặt với tần suất quanh 2/7
    lan = 100_000
    assert all(gan_trong(t, 2 / 7, lan) for t in mo_phong_co_mat(2, 7, lan, 817))
    W, dem = ho_chua_co_dem(list(range(1000)), 10, random.Random(5))
    assert len(W) == 10 and dem["phép rút"] == 990 and 10 <= dem["phép ghi"] <= 1000
    # Ví dụ 08.11
    thay = so_lan_ghi_ky_vong(100, 10 ** 6) - 100
    lo, hi = can_so_lan_ghi(100, 10 ** 6)
    assert tron(thay, 1) == 920.5 and tron(thay + 100, 1) == 1020.5
    assert tron(lo, 1) == 1020.0 and tron(hi, 1) == 1021.0 and tron(100 * (thay + 100) / 10 ** 6, 1) == 0.1
    # Nhận xét 08.20: hồ hai ô không bao giờ chứa đủ ba bộ của An
    for day_j in itertools.product(range(1, 4), range(1, 5), range(1, 6)):
        W = chay_ho_chua(nam_bo(), 2, BoSinhCoDinh(day_j))
        assert khoa(W).count('An') < 3
    # Bài tập 08.4
    p0 = F(comb(990, 100), comb(1000, 100))
    p10 = F(comb(990, 90), comb(1000, 100))
    assert p0 == math.prod(F(900 - i, 1000 - i) for i in range(10))
    assert tron(p0, 3) == 0.347 and f"{float(p10):.1e}" == "6.6e-11"
    assert tron(F(891, 991), 4) == 0.8991 and tron(0.8991 ** 10, 3) == 0.345 and tron(0.9 ** 10, 3) == 0.349
    assert F(891, 991) ** 10 <= p0 <= F(9, 10) ** 10 and 10 * F(100, 1000) == 1
    # Bài tập 08.5
    vet = vet_nguong_giam(nam_bo(), h, 10, 2)
    assert [(W, ts) for *_, W, ts in vet] == [(['An'], 9), (['An', 'Bình'], 9), (['An', 'An'], 6),
                                             ([], -1), ([], -1)]
    assert [c for *_, c, _, _ in vet] == [[], [], [7], [0], []] and vet[4][3] is False
    # câu (b) trên dòng ngẫu nhiên: sau bộ thứ G + 1 của một khóa, không bộ nào của khóa đó trong W
    rng = random.Random(5)
    for _ in range(300):
        b, G = rng.randint(1, 10), rng.randint(0, 4)
        bang = {t: rng.randrange(b) for t in range(4)}
        dong = [(rng.randrange(4), r) for r in range(rng.randint(1, 20))]
        for r in range(1, len(dong) + 1):
            W, _ = lay_mau_nguong_giam(dong[:r], bang.__getitem__, b, G)
            for t in range(4):
                if sum(1 for x in dong[:r] if x[0] == t) >= G + 1:
                    assert t not in khoa(W)
    # câu hỏi tự kiểm tra
    W, tau = lay_mau_nguong_giam(nam_bo(), h, 10, 4)
    assert khoa(W) == ['An', 'An', 'An', 'Chi'] and tau == 6
    assert F(3, 12) == F(1, 4)
    bao("Mục 3: Ví dụ 08.8 (vết năm bộ, tau = 9, 9, 9, 6, 3); Mệnh đề 08.14 trên 300 dòng ngẫu nhiên; "
        "bảng sáu thứ tự (An 1/3, Bình 1/2, Chi 1/2); Ví dụ 08.9 (0.2304 + 0.0768 + 0.01024 = 0.31744; "
        "0.58); Ví dụ 08.10 ([z, c]); Định lý 08.17, Mệnh đề 08.18, 08.19 bằng liệt kê (60 kết cục với "
        "r = 5, 12 với r = 4) và mô phỏng; Ví dụ 08.11 (920.5; 1 020.5; 1 020.0; 1 021.0; 0.1%); "
        "Nhận xét 08.20; Bài tập 08.4 (0.347; 6.6·10^-11; 0.345 và 0.349), 08.5 (tau = 9, 9, 6, -1, -1; "
        "câu (b) trên dòng ngẫu nhiên); câu hỏi tự kiểm tra (An, An, An, Chi, tau = 6; 1/4)")


# ---------------------------------------------------------------------------
# Mục 4
# ---------------------------------------------------------------------------

def kiem_muc_4():
    # Mục 4.1: phép đếm
    log2_so_tap = M_LOC * (160 - math.log2(M_LOC))
    assert f"{log2_so_tap:.1e}" == "1.3e+11" and log2_so_tap > N_LOC
    assert 20 * M_LOC == 20 * 10 ** 9 and N_LOC // 8 == 10 ** 9 and N_LOC // M_LOC == 8 and 20 * 8 == 160
    assert F(M_LOC, N_LOC) == F(1, 8)
    # Ví dụ 08.12
    S = tap_11_bit()
    assert [chu_so_le_chan(v) for v in S] == [('11001', '101', '10'), ('10011111', '0111', '1011'),
                                              ('1001001001', '01001', '10010')]
    assert [(h1_le(v), h2_chan(v)) for v in S] == [(5, 2), (7, 0), (9, 7)]
    assert int('1011', 2) == 11 and int('10010', 2) == 18
    assert mang_sau_tung_khoa(S, 11, HAM_11_BIT) == ['00100100000', '10100101000', '10100101010']
    B = xay_bloom(S, 11, HAM_11_BIT)
    assert sum(B) == 5
    B_dem, dem = xay_bloom_co_dem(S, 11, HAM_11_BIT)
    assert B_dem == B and dem["phép băm"] == 6 and dem["đặt bit"] == 6
    # Ví dụ 08.13
    assert [(h1_le(y), h2_chan(y)) for y in truy_van_11_bit()] == [(3, 5), (7, 2), (7, 0)]
    assert [chu_so_le_chan(y)[0] for y in truy_van_11_bit()] == ['1110110', '11101', '10011111']
    assert int('1110', 2) % 11 == 3 and int('101', 2) == 5 and int('111', 2) == 7
    kq = [kiem_tra_bloom_co_dem(y, B, HAM_11_BIT) for y in truy_van_11_bit()]
    assert [k for k, _ in kq] == ['loại', 'cho qua', 'cho qua']
    assert [(d["phép băm"], d["đọc bit"]) for _, d in kq] == [(1, 1), (2, 2), (2, 2)]
    assert [y in S for y in truy_van_11_bit()] == [False, False, True]
    # Định lý 08.25: không âm giả với hàm băm tất định bất kỳ
    rng = random.Random(25)
    for _ in range(300):
        n, k = rng.randint(1, 40), rng.randint(1, 5)
        bang = [{v: rng.randrange(n) for v in range(200)} for _ in range(k)]
        ham = [b.__getitem__ for b in bang]
        S_n = rng.sample(range(200), rng.randint(0, 30))
        B_n = xay_bloom(S_n, n, ham)
        assert all(kiem_tra_bloom(y, B_n, ham) == 'cho qua' for y in S_n)
    assert xay_bloom([], 11, HAM_11_BIT) == [0] * 11
    # vai trò của từng giả thiết
    h1_lech = lambda v: (h1_le(v) + 1) % 11
    assert h1_lech(25) == 6 and B[6] == 0 and kiem_tra_bloom(25, B, [h1_lech, h2_chan]) == 'loại'
    B_tam = xay_bloom([25], 11, HAM_11_BIT)
    B_tam[7] = 1
    assert chuoi(B_tam) == '00100101000' and B_tam[0] == 0 and kiem_tra_bloom(159, B_tam, HAM_11_BIT) == 'loại'
    # Ví dụ 08.14
    p_tranh = F(7, 8) ** 4
    assert p_tranh == F(2401, 4096) and tron(p_tranh) == 0.5862 and tron(8 * (1 - 0.5862), 2) == 3.31
    so_bia = F(sum(len(set(t)) for t in itertools.product(range(8), repeat=4)), 8 ** 4)
    assert so_bia == 8 * (1 - p_tranh)
    # Bổ đề 08.26, Mệnh đề 08.27 trên các mảng nhỏ: quy hoạch động, liệt kê, các cận
    for n, m, k in [(2, 1, 1), (3, 1, 2), (3, 2, 1), (4, 1, 2), (4, 2, 2), (5, 1, 3), (3, 1, 3)]:
        assert p_fp_chinh_xac(n, m, k) == p_fp_liet_ke(n, m, k)
    so_bo = 0
    for n in range(2, 21):
        for m in range(1, 6):
            for k in range(1, 6):
                pfp = p_fp_chinh_xac(n, m, k)
                q = 1 - (1 - F(1, n)) ** (k * m)
                assert abs(mat_do_q(n, m, k) - q) < 1e-12
                assert p_mu(k, n, m) <= q ** k + 1e-15 and q ** k <= pfp       # (b)
                if k == 1:
                    assert pfp == q
                else:
                    assert q ** k < pfp                                          # cận dưới chặt
                assert pfp <= can_tren(n, m, k) + 1e-15                          # (c)
                assert cap_hai_bit(n, k * m) <= q * q                            # hai bit cùng bằng 1
                so_bo += 1
    # Ví dụ 08.16 và mô phỏng có hạt giống
    q = 1 - F(10, 11) ** 6
    assert tron(F(10, 11) ** 6) == 0.5645 and tron(q) == 0.4355 and tron(q * q) == 0.1897
    assert tron(p_xap_xi(2, F(11, 3))) == 0.1768 and tron(11 * q) == 4.7908
    assert tron(F(9, 11) ** 6) == 0.3000 and tron(cap_hai_bit(11, 6)) == 0.1710
    assert tron(110 * cap_hai_bit(11, 6)) == 18.8140
    EX2 = 11 * q + 110 * cap_hai_bit(11, 6)
    assert tron(EX2) == 23.6048 and EX2 / 121 == p_fp_chinh_xac(11, 3, 2) and tron(EX2 / 121) == 0.1951
    lan = 200_000
    assert gan_trong(p_fp_mo_phong(11, 3, 2, lan, 816), float(EX2 / 121), lan)
    assert tron(F(5, 11) ** 2) == 0.2066
    # Mệnh đề 08.27 với n = 8·10^9, m = 10^9, k = 6; Ví dụ 08.15
    lo6, hi6 = mat_do_q(N_LOC, M_LOC, 6) ** 6, can_tren(N_LOC, M_LOC, 6)
    assert can_duoi_in(0.021577, lo6, 6) and can_tren_in(0.021611, hi6, 6)
    assert tron(p_mu(1, N_LOC, M_LOC)) == 0.1175 and tron(p_mu(2, N_LOC, M_LOC)) == 0.0489
    assert can_duoi_in(0.117503, mat_do_q(N_LOC, M_LOC, 1), 6)
    assert can_tren_in(0.117509, can_tren(N_LOC, M_LOC, 1), 6)
    assert can_duoi_in(0.048929, mat_do_q(N_LOC, M_LOC, 2) ** 2, 6)
    assert can_tren_in(0.048941, can_tren(N_LOC, M_LOC, 2), 6)
    assert tron(-math.expm1(-0.25)) == 0.2212
    # Bài tập 08.6
    B2 = go_bit(B, 159, HAM_11_BIT)
    assert chuoi(B2) == '00100100010'
    assert (B2[9], B2[7]) == (1, 0) and kiem_tra_bloom(585, B2, HAM_11_BIT) == 'loại'
    assert kiem_tra_bloom(29, B2, HAM_11_BIT) == 'loại'
    B3 = xay_bloom([25, 585], 11, HAM_11_BIT)
    assert chuoi(B3) == '00100101010' and kiem_tra_bloom(585, B3, HAM_11_BIT) == 'cho qua'
    assert [c for c in range(11) if B2[c] != B3[c]] == [7]
    # câu hỏi tự kiểm tra
    assert tron(F(15, 16) ** 4) == 0.7725 and tron(mat_do_q(16, 2, 2)) == 0.2275
    assert tron(mat_do_q(16, 2, 2) ** 2) == 0.0518
    bao(f"Mục 4: phép đếm 1.3·10^11 > 8·10^9 bit; Ví dụ 08.12 (chữ số lẻ, chẵn; (5, 2), (7, 0), (9, 7); "
        "ba mảng, 5 bit 1), 08.13 (118 loại sau 1 lần đọc; 29 dương giả; 159 cho qua); Định lý 08.25 trên "
        "300 bộ lọc ngẫu nhiên, ba ví dụ vi phạm giả thiết; Ví dụ 08.14 (2401/4096; 3.31); Bổ đề 08.26, "
        f"Mệnh đề 08.27 (a)–(c) và q^k < p_FP với k >= 2 trên {so_bo} bộ (n, m, k), liệt kê trên 7 bộ; "
        "Ví dụ 08.16 (0.5645; 0.4355; 0.1897; 0.1768; 4.7908; 0.3000; 0.1710; 18.8140; 23.6048; 0.1951; "
        "mô phỏng; 0.2066); hai cận k = 6 (0.021577; 0.021611); Ví dụ 08.15 (0.1175; 0.0489; 0.117503–"
        "0.117509; 0.048929–0.048941; 0.2212); Bài tập 08.6 (00100100010; 585 âm giả; 29 loại); câu hỏi "
        "tự kiểm tra (0.7725; 0.2275; 0.0518)")


# ---------------------------------------------------------------------------
# Mục 5
# ---------------------------------------------------------------------------

def kiem_muc_5():
    bang = {k: tron(p_xap_xi(k, 8)) for k in (1, 2, 3, 4, 5, 6, 7, 10)}
    assert bang == {1: 0.1175, 2: 0.0489, 3: 0.0306, 4: 0.0240, 5: 0.0217, 6: 0.0216, 7: 0.0229,
                    10: 0.0342}
    # Định lý 08.28 trên lưới
    for beta in (0.5, 1, 2, 3.7, 4, 8, 10, 15):
        k_sao = beta * math.log(2)
        luoi = [k_sao * t / 200 for t in range(1, 1001)]
        gia_tri = [p_xap_xi(k, beta) for k in luoi]
        assert all(gia_tri[i] > gia_tri[i + 1] for i in range(199))
        assert all(gia_tri[i] < gia_tri[i + 1] for i in range(199, 999))
        assert abs(p_xap_xi(k_sao, beta) - 2 ** -k_sao) < 1e-15
    # Hệ quả 08.29: CHỌN-K bằng tìm vét cạn trên k = 1..200
    for t in range(1, 400):
        beta = t / 10
        assert chon_k(beta) == min(range(1, 201), key=lambda k: p_xap_xi(k, beta))
    # Ví dụ 08.17
    assert tron(8 * math.log(2), 3) == 5.545 and chon_k(8) == 6
    assert tron(p_xap_xi(5, 8), 6) == 0.021679 and tron(p_xap_xi(6, 8), 6) == 0.021577
    assert tron(2 ** -(8 * math.log(2)), 5) == 0.02142
    assert tron(p_xap_xi(6, 8) - 2 ** -(8 * math.log(2))) == 0.0002
    # Nhận xét 08.30
    hi6 = can_tren(N_LOC, M_LOC, 6)
    assert 0.02162 >= hi6 and 0.02162 - hi6 <= 1e-5                    # cận trên in, làm tròn lên
    assert tron(p_xap_xi(10, 8), 5) == 0.03419 and mat_do_q(N_LOC, M_LOC, 10) ** 10 >= p_mu(10, N_LOC, M_LOC)
    # Mệnh đề 08.31 và Thuật toán 08.32: beta nguyên nhỏ nhất bằng tìm vét cạn
    for t in range(1, 400):
        p0 = t / 1000 if t < 200 else 10 ** -(t / 40)
        n, k = dinh_co_bloom(1, p0)
        nho_nhat = next(b for b in range(1, 200) if any(p_xap_xi(kk, b) <= p0 for kk in range(1, 300)))
        assert n == nho_nhat and p_xap_xi(k, n) <= p0 and n >= beta_sao(p0)
        k0 = math.floor(n * math.log(2))
        if n >= 2:
            assert p_xap_xi(chon_k(n), n) <= p_xap_xi(k0, n) <= 2 ** -k0        # lập luận dừng
    # Ví dụ 08.18
    assert tron(beta_sao(0.01), 3) == 9.585 and tron(10 * math.log(2), 2) == 6.93
    assert tron(p_xap_xi(6, 10), 6) == 0.008436 and tron(p_xap_xi(7, 10), 6) == 0.008194
    assert dinh_co_bloom(10 ** 9, 0.01) == (10 ** 10, 7) and 10 ** 10 / 8 / 10 ** 9 == 1.25
    assert tron(beta_sao(0.0215), 2) == 7.99 and chon_k(8) == 6 and p_xap_xi(6, 8) > 0.0215
    assert tron(9 * math.log(2), 2) == 6.24 and chon_k(9) == 6
    assert tron(p_xap_xi(6, 9), 6) == 0.013272 and tron(p_xap_xi(7, 9), 6) == 0.013489
    assert dinh_co_bloom(10 ** 9, 0.0215) == (9 * 10 ** 9, 6)
    assert can_tren_in(0.008229, can_tren(10 ** 10, 10 ** 9, 7), 6)
    # Nhận xét 08.33
    assert dinh_co_bloom(1, 0.1) == (5, 3) and tron(p_xap_xi(3, 5)) == 0.0918
    # Bài tập 08.7
    assert tron(p_xap_xi(6, 4)) == 0.2198 and round(p_xap_xi(6, 4) / 0.0216) == 10
    assert tron(4 * math.log(2), 2) == 2.77 and chon_k(4) == 3
    assert tron(p_xap_xi(2, 4)) == 0.1548 and tron(p_xap_xi(3, 4)) == 0.1469
    # câu hỏi tự kiểm tra
    assert tron(beta_sao(0.001), 2) == 14.38 and dinh_co_bloom(1, 0.001) == (15, 10)
    assert tron(15 * math.log(2), 2) == 10.40 and tron(p_xap_xi(10, 15), 6) == 0.000744
    assert math.ceil(beta_sao(0.001)) == 15                                  # đạt ở vòng đầu
    bao("Mục 5: bảng p(k) với beta = 8; Định lý 08.28 trên 8 giá trị beta; Hệ quả 08.29 (CHỌN-K bằng vét "
        "cạn, 399 giá trị beta); Ví dụ 08.17 (5.545; 0.021679; 0.021577; 0.02142); Nhận xét 08.30 "
        "(0.02162; 0.03419); Thuật toán 08.32 bằng vét cạn trên 399 giá trị p0 và lập luận dừng; Ví dụ "
        "08.18 (9.585 -> 10, k = 7, 1.25 GB; 7.99 -> 8 bị bác -> 9, k = 6; cận trên 0.008229); Nhận xét "
        "08.33 ((5, 3), 0.0918); Bài tập 08.7 (0.2198; 2.77; 0.1548; 0.1469); câu hỏi tự kiểm tra "
        "(14.38 -> 15, k = 10, 0.000744)")


# ---------------------------------------------------------------------------
# Tình huống, tóm tắt, câu hỏi ôn cuối chương
# ---------------------------------------------------------------------------

def kiem_tinh_huong_va_on_tap():
    # Tình huống 08.1
    r = 10 ** 8 * 30
    assert r == 3 * 10 ** 9 and r // 10 == 3 * 10 ** 8 > 10 ** 8
    assert f"{2 ** 32 / 30:.2e}" == "1.43e+08" and f"{10 ** 8 / 30:.1e}" == "3.3e+06"
    # Tình huống 08.2
    lo6, hi6 = mat_do_q(N_LOC, M_LOC, 6) ** 6, can_tren(N_LOC, M_LOC, 6)
    assert math.floor(lo6 * 10 ** 6) == 21_577 and math.ceil(hi6 * 10 ** 6) == 21_611
    assert 21_611 - 21_577 == 34 and 6 * M_LOC == 6 * 10 ** 9
    # Tình huống 08.3
    tb = (M_LOC - 1) * 6 / N_LOC
    assert tron(tb, 2) == 0.75 and tron(6 * tb, 1) == 4.5 and round(1000 * 6 * tb, -2) == 4500
    # câu hỏi ôn cuối chương 4
    assert tron(beta_sao(0.05), 2) == 6.24 and tron(7 * math.log(2), 2) == 4.85
    assert tron(p_xap_xi(4, 7)) == 0.0359 and tron(p_xap_xi(5, 7)) == 0.0347
    assert dinh_co_bloom(10 ** 6, 0.05) == (7 * 10 ** 6, 5)
    bao("Tình huống 08.1 (3·10^8 > G; tau + 1 ≈ 1.43·10^8; 3.3·10^6 người), 08.2 (21 577 tới 21 611; "
        "34), 08.3 (0.75; 4.5; 4 500); câu hỏi ôn cuối chương 4 (6.24 -> 7; 4.85; 0.0359; 0.0347; "
        "n = 7·10^6, k = 5)")


# ---------------------------------------------------------------------------
# Tệp bài tập: ba bài thực hành 08.16–08.18
# ---------------------------------------------------------------------------

def p_chia(n, m, k):
    """Lời giải Bài tập 08.18(a): [1 - (1 - k/n)^m]^k dạng Fraction."""
    return (1 - (1 - F(k, n)) ** m) ** k


def p_chia_liet_ke(n, m, k):
    """Lời giải Bài tập 08.18(a): liệt kê m phi tiêu cho mỗi mảng con n/k bit và k vị trí truy vấn."""
    L = n // k
    lot = tong = 0
    for phi_tieu in itertools.product(range(L), repeat=k * m):
        mang = [set(phi_tieu[i * m:(i + 1) * m]) for i in range(k)]
        for y in itertools.product(range(L), repeat=k):
            lot += all(y[i] in mang[i] for i in range(k))
            tong += 1
    return F(lot, tong)


def kiem_tep_bai_tap():
    # Bài tập 08.16
    dong = dong_bay_phan_tu()
    so, pp, _ = liet_ke_ho_chua(1, 7)
    xac_suat = {}
    for A, p in pp.items():
        tu = dong[min(A) - 1]
        xac_suat[tu] = xac_suat.get(tu, 0) + p
    assert so == 5040 == 2 * 3 * 4 * 5 * 6 * 7
    assert xac_suat == {'a': F(1, 7), 'c': F(2, 7), 'k': F(1, 7), 'x': F(1, 7), 'y': F(1, 7), 'z': F(1, 7)}
    rng, lan, dem = random.Random(8), 70_000, {}
    for _ in range(lan):
        tu = chay_ho_chua(dong, 1, rng)[0]
        dem[tu] = dem.get(tu, 0) + 1
    tan_suat = {tu: round(c / lan, 4) for tu, c in sorted(dem.items())}
    assert tan_suat == {'a': 0.1405, 'c': 0.2868, 'k': 0.1419, 'x': 0.1444, 'y': 0.1431, 'z': 0.1433}
    assert all(abs(c / lan - xac_suat[tu]) < 2 * math.sqrt(xac_suat[tu] * (1 - xac_suat[tu]) / lan)
               for tu, c in dem.items())
    assert tron(math.sqrt(F(1, 7) * F(6, 7) / lan)) == 0.0013 and tron(math.sqrt(F(2, 7) * F(5, 7) / lan)) == 0.0017
    # Bài tập 08.17
    hang = {k: (f"{p_mu(k, N_LOC, M_LOC):.6f}", f"{mat_do_q(N_LOC, M_LOC, k) ** k:.6f}",
                f"{can_tren(N_LOC, M_LOC, k):.6f}") for k in range(1, 11)}
    assert [hang[k] for k in (3, 4, 5, 6, 7)] == [
        ("0.030579", "0.030579", "0.030596"), ("0.023969", "0.023969", "0.023991"),
        ("0.021679", "0.021679", "0.021707"), ("0.021577", "0.021577", "0.021611"),
        ("0.022930", "0.022930", "0.022969")]
    assert all(a == b for a, b, _ in hang.values())
    assert min(range(1, 11), key=lambda k: p_mu(k, N_LOC, M_LOC)) == 6 == chon_k(N_LOC / M_LOC)
    assert f"{6 / (2 * math.sqrt(N_LOC)):.1e}" == "3.4e-05"
    # Bài tập 08.18
    in_ra = []
    for n, m, k in ((8, 2, 2), (16, 2, 2)):
        assert p_chia_liet_ke(n, m, k) == p_chia(n, m, k)
        ba_so = (mat_do_q(n, m, k) ** k, float(p_fp_chinh_xac(n, m, k)), float(p_chia(n, m, k)))
        assert ba_so[0] < ba_so[1] < ba_so[2]
        in_ra.append(f"{n} " + " ".join(f"{round(x, 6)}" for x in ba_so))
    assert in_ra == ["8 0.171246 0.177765 0.191406", "16 0.051767 0.052873 0.054932"]
    assert p_chia(8, 2, 2) == F(49, 256) and p_chia(16, 2, 2) == F(225, 4096) == F(15, 64) ** 2
    assert p_fp_chinh_xac(8, 2, 2) == F(5825, 32768)
    bao("Tệp bài tập: 08.16 (5 040 kết cục; c 2/7, năm từ còn lại 1/7; tần suất với Random(8) khớp tới "
        "bốn chữ số, trong hai độ lệch chuẩn), 08.17 (mười hàng; hàng 6: 0.021577 0.021577 0.021611; "
        "6 6), 08.18 (49/256, 225/4096 bằng liệt kê; 8 0.171246 0.177765 0.191406; "
        "16 0.051767 0.052873 0.054932; 5825/32768)")


if __name__ == "__main__":
    duong_dan = THU_MUC.parent / "lecture-note.md"
    if "--ghi-chu" in sys.argv:
        duong_dan = Path(sys.argv[sys.argv.index("--ghi-chu") + 1])
    kiem_trung_ghi_chu(duong_dan)
    kiem_tien_quyet()
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_tinh_huong_va_on_tap()
    kiem_tep_bai_tap()
    for noi_dung in CAC_CHO_LECH:
        print("Chỗ lệch:", noi_dung)
    print("Mọi phép kiểm của Bài 08 đều đạt.")
