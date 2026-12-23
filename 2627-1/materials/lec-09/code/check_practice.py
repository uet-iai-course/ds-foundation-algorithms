# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 09 bằng các hàm của gói.

Chạy: python3 check_practice.py                 (in từng phép kiểm)
      python3 check_practice.py -q              (chỉ in dòng kết luận)
      python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN
                (so thân hàm với các khối ```python fold của một ghi chú khác;
                 mặc định ../lecture-note.md)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số làm tròn của ghi chú so bằng round(); cận dưới in
trong ghi chú được kiểm theo chiều làm tròn (không lớn hơn giá trị tính lại).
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
from pathlib import Path

import ams
import count_min
import dgim
import flajolet_martin as fm
import suy_giam
from ams import (ams_biet_do_dai, ams_co_dem, hau_to, ky_vong_ams, ky_vong_vi_tri_dau, momen,
                 mo_phong_ams, phuong_sai_ams, tan_suat, vet_ams)
from bam import ham_blake2b, ham_ly_tuong, moi_ham
from bo_dem import BoDem
from count_min import (chay_count_min, count_min_co_dem, dinh_co, ky_vong_nhieu,
                       mo_phong_count_min, nhieu_mot_hang, vet_count_min, xs_vuot, xs_vuot_liet_ke)
from dgim import (DGIM, DGIMDem, DGIMOmega, bo_nho_bit, can_omega, dem_that, kiem_sau_quy_tac,
                  mo_phong_sai_so, tu_trang_thai)
from du_lieu import (BAM_BAY_DINH, BIT_25, CANH_BAY_DINH, CHIN_UOC_LUONG, DONG_15, HAM_CM,
                     SAU_HAM_5_BIT, THUNG_BAI_TAP_09_5, THUNG_VI_DU_09_10, ham_so, ke,
                     trang_thai_dgim)
from flajolet_martin import (FlajoletMartin, can_hai_phia, can_meo_trung_vi, chay_fm, do_dai_duoi,
                             duoi_chuoi, fm_co_dem, gop_uoc_luong, ky_vong_2R, lan_can,
                             mo_phong_fm, phan_phoi_R_liet_ke, r_lan_can, trung_binh_nhom, trung_vi,
                             vet_fm, xs_hai_phia, xs_R_nho_hon, xs_trung_vi_ngoai)
from suy_giam import (diem_that, nhan_suy_giam, phan_tu_pho_bien, pho_bien_co_dem, tong_suy_giam,
                      tong_truy_hoi, vet_pho_bien)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv
NUA = F(1, 2)


def bao(noi_dung):
    if IN:
        print(noi_dung)


def tron(x, k=3):
    return round(float(x), k)


def gan_trong(tan_suat_do, p, lan, so_do_lech=5):
    """Tần suất mô phỏng lệch khỏi xác suất p không quá so_do_lech độ lệch chuẩn."""
    return abs(tan_suat_do - p) <= so_do_lech * math.sqrt(p * (1 - p) / lan)


CAC_CHO_LECH = []


def lech(noi_dung):
    """Ghi một chỗ lệch nhỏ giữa số in trong ghi chú và số tính lại; in ở cuối."""
    CAC_CHO_LECH.append(noi_dung)


def dong_ngau_nhien(rng, do_dai, so_phan_tu):
    return [rng.randrange(so_phan_tu) for _ in range(do_dai)]


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú; chạy lại các khối mã
# ---------------------------------------------------------------------------

CAC_MO_DUN = [fm, ams, count_min, dgim, suy_giam]
SO_KHOI, SO_HAM, SO_LOP = 6, 12, 3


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
    """So các hàm, lớp của khối ```python fold trong ghi chú với gói, rồi chạy lại các khối đó."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    khoi = re.findall(r"^```python fold\n(.*?)^```", duong_dan.read_text(encoding="utf-8"),
                      re.S | re.M)
    assert len(khoi) == SO_KHOI, f"{duong_dan.name}: {len(khoi)} khối python fold, cần {SO_KHOI}"
    dem = [so_than_ham(ma) for ma in khoi]
    so_ham, so_lop = sum(a for a, _ in dem), sum(b for _, b in dem)
    assert (so_ham, so_lop) == (SO_HAM, SO_LOP), (so_ham, so_lop)
    # chạy nối tiếp sáu khối trong một không gian tên, bắt các dòng in ra
    dau_ra = io.StringIO()
    with contextlib.redirect_stdout(dau_ra):
        exec(compile("\n".join(khoi), str(duong_dan), "exec"), {"__name__": "ghi_chu"})
    assert dau_ra.getvalue().splitlines() == [
        "4", "5.0", "([75, 45, 45], 55.0)", "[8, 4, 3, 3]", "6.0",
        "[[8, 3], [4, 11], [4, 17], [2, 21], [2, 24], [1, 26]]", "{'a': 0.75, 'b': 1}"]
    bao(f"Ghi chú: {so_ham} hàm và {so_lop} lớp của {len(khoi)} khối python fold trùng thân với gói; "
        "chạy lại sáu khối, bảy dòng in khớp chú thích (4; 5.0; ([75, 45, 45], 55.0); [8, 4, 3, 3]; "
        "6.0; thùng sau bit 1 mới; {'a': 0.75, 'b': 1})")


# ---------------------------------------------------------------------------
# Mở đầu, tiên quyết, Mục 1
# ---------------------------------------------------------------------------

def ho_chua_vi_tri_3(s, r):
    """Pr[phần tử thứ 3 có mặt trong hồ s ô sau r phần tử], liệt kê mọi dãy số rút (Thuật toán 08.16)."""
    co, tong = 0, 0
    for day_j in itertools.product(*[range(1, i + 1) for i in range(s + 1, r + 1)]):
        W = list(range(1, s + 1))
        for i, j in zip(range(s + 1, r + 1), day_j):
            if j <= s:
                W[j - 1] = i
        co += 3 in W
        tong += 1
    return F(co, tong)


def kiem_mo_dau():
    MiB, GiB = 2 ** 20, 2 ** 30
    assert 2 ** 32 // 8 == 512 * MiB and 1000 * 512 * MiB == 500 * GiB
    # Câu hỏi ôn nhanh
    assert math.ceil(math.log2(10 ** 9 + 1)) == 30
    assert 2 ** 29 == 536_870_912 < 10 ** 9 + 1 <= 2 ** 30 == 1_073_741_824
    assert ho_chua_vi_tri_3(2, 5) == F(2, 5)
    assert F(4, 8) == NUA
    # bộ đếm 0..r cần ceil(log2(r + 1)) bit
    assert all(math.ceil(math.log2(r + 1)) == r.bit_length() for r in range(1, 5000))
    bao("Mở đầu, tiên quyết: 2^32 bit = 512 MiB, 1 000 trang = 500 GiB; câu hỏi ôn nhanh (30 bit; "
        "2/5 bằng liệt kê hồ chứa; 1/2)")


def kiem_muc_1():
    S = DONG_15
    vi_tri = {u: [i for i, x in enumerate(S, start=1) if x == u] for u in "abcd"}
    assert vi_tri == {"a": [1, 6, 9, 13, 14], "b": [2, 4, 10, 15], "c": [3, 7, 12], "d": [5, 8, 11]}
    f = tan_suat(S)
    assert [momen(S, p) for p in range(4)] == [4, 15, 59, 243] and f["a"] == 5
    assert 5 ** 2 + 4 ** 2 + 3 ** 2 + 3 ** 2 == 59 and momen(S, 1) ** 2 == 225
    assert [i for i in range(8, 16) if S[i - 1] == "a"] == [9, 13, 14]
    # Ví dụ 09.2
    assert 10 ** 2 + 10 * 9 ** 2 == 910 and 90 ** 2 + 10 * 1 ** 2 == 8_110
    deu = ["u0"] * 10 + [f"u{i}" for i in range(1, 11) for _ in range(9)]
    lech_ = ["u0"] * 90 + [f"u{i}" for i in range(1, 11)]
    assert [(momen(d, 0), momen(d, 1), momen(d, 2)) for d in (deu, lech_)] == [(11, 100, 910),
                                                                               (11, 100, 8_110)]
    assert round(8_110 / 910) == 9
    # Ví dụ 09.3
    bit = [1 if x == "a" else 0 for x in S]
    assert "".join(map(str, bit)) == "100001001000110"
    assert "".join(map(str, bit[7:])) == "01000110" and dem_that(bit, 8) == 3
    assert dem_that(bit + [0], 8) == 3 and "".join(map(str, (bit + [0])[8:])) == "10001100"
    assert dem_that(bit + [0, 0], 8) == 2
    # Mục 1.3
    assert 10 ** 9 / 8 == 125 * 10 ** 6 and 24 * 3600 == 86_400
    # Bài tập 09.1
    assert S[-5:] == "dcaab" and S[-5:].count("b") == 1
    khac = "acdacdadcaabbbb"
    assert tan_suat(khac) == tan_suat(S) and khac[-5:].count("b") == 4
    # câu hỏi tự kiểm tra
    assert [momen("aab", p) for p in (0, 1, 2)] == [2, 3, 5] and momen("aab", 1) ** 2 == 9
    assert dem_that([1, 0], 1) == 0 and dem_that([0, 1], 1) == 1 and sum([1, 0]) == sum([0, 1])
    assert 1000 * 32 == 32_000 < 2 ** 32
    bao("Mục 1: Ví dụ 09.1 (4; 5; 59; a 3 lần ở 9, 13, 14), 09.2 (910; 8 110; F0 = 11, F1 = 100), "
        "09.3 (100001001000110; 3, 3, 2); 125 MB; 86 400; Bài tập 09.1 (4, 15, 243; 1 và 4); "
        "câu hỏi tự kiểm tra (2, 3, 5, 9; 32 000 bit)")


# ---------------------------------------------------------------------------
# Mục 2: Flajolet–Martin
# ---------------------------------------------------------------------------

def kiem_muc_2():
    S = DONG_15
    # hình chứng minh Mệnh đề 09.5: S = {a, b}, S' = {b, c}, đọc thêm a
    assert (len({"a", "b"} | {"a"}), len({"b", "c"} | {"a"})) == (2, 3)
    # Định nghĩa 09.6
    assert [duoi_chuoi(s) for s in ("01100", "01011", "10000", "00000")] == [2, 0, 4, 5]
    assert all((2 * x) % 32 % 2 == 0 for x in range(1000))
    assert chay_fm([7], lambda x: (2 * x) % 32, 5) >= 2
    # Bổ đề 09.8 với L = 5 và L = 8: đúng 2^(L - l) chuỗi có đuôi >= l
    for L in (5, 8):
        assert all(sum(1 for v in range(2 ** L) if do_dai_duoi(v, L) >= l) == 2 ** (L - l)
                   for l in range(L + 1))
    # Ví dụ 09.4
    h1 = SAU_HAM_5_BIT[0]
    duoi = [duoi_chuoi(h1[u]) for u in "abcd"]
    assert duoi == [1, 0, 2, 0]
    assert [sum(1 for t in duoi if t >= l) for l in (1, 2, 3)] == [2, 1, 0]
    assert [4 * F(1, 2 ** l) for l in (1, 2, 3)] == [2, 1, F(1, 2)]
    # Thuật toán 09.9: bộ nhớ, dòng rỗng, giá trị 0
    assert math.ceil(math.log2(64 + 2)) == 7
    assert chay_fm([], ham_so(h1), 5) == 0 and do_dai_duoi(0, 5) == 5
    # Ví dụ 09.5
    vet = vet_fm(S, ham_so(h1), 5)
    assert [(x, b, l, R) for _, x, b, l, R in vet[:5]] == [
        ("a", "10110", 1, 1), ("b", "01011", 0, 1), ("c", "11100", 2, 2),
        ("b", "01011", 0, 2), ("d", "00111", 0, 2)]
    assert all(l <= 2 and R == 2 for _, _, _, l, R in vet[5:]) and chay_fm(S, ham_so(h1), 5) == 4
    uoc, dem = fm_co_dem(S, ham_so(h1), 5)
    assert uoc == 4 and dem["phép băm"] == 15 and dem["bit trạng thái"] == 3
    # Mệnh đề 09.10 (a), (b) trên dòng ngẫu nhiên: R chỉ phụ thuộc tập; R của dòng ghép là max
    rng = random.Random(9)
    for _ in range(200):
        h = ham_blake2b(16, rng.randrange(10 ** 6))
        d1, d2 = dong_ngau_nhien(rng, rng.randint(0, 30), 25), dong_ngau_nhien(rng, rng.randint(0, 30), 25)
        a, b, ab, tap = (FlajoletMartin(h, 16) for _ in range(4))
        for x in d1:
            a.cap_nhat(x)
            ab.cap_nhat(x)
        for x in d2:
            b.cap_nhat(x)
            ab.cap_nhat(x)
        for x in sorted(set(d1) | set(d2), reverse=True):
            tap.cap_nhat(x)
        assert ab.R == max(a.R, b.R) == tap.R
    # bỏ tính tất định: mỗi lần gọi một chuỗi mới, một phần tử lặp 10^5 lần cho R lớn
    rng = random.Random(10)
    assert chay_fm(["u"] * 10 ** 5, lambda x: rng.getrandbits(64), 64) >= 2 ** 10
    # Định lý 09.11: công thức phân phối bằng liệt kê mọi bộ giá trị băm
    for d, L in ((1, 3), (2, 3), (3, 2), (2, 4), (3, 3)):
        pp = phan_phoi_R_liet_ke(d, L)
        assert all(sum(p for R, p in pp.items() if R < l) == xs_R_nho_hon(l, d) for l in range(L + 1))
    # Định lý 09.11 (a), (b), (c) trên lưới d, lambda bằng phân phối đúng
    for d in list(range(1, 300)) + [1000, 4096, 10 ** 6]:
        for lam in (2, 2.5, 3, 4, 6, 8, 16, 100):
            l1 = math.ceil(math.log2(lam * d))
            tren = -math.expm1(d * math.log1p(-2.0 ** -l1)) if l1 <= 64 else 0.0
            assert tren <= 1 / lam + 1e-12
            if d / lam >= 1:
                l2 = math.floor(math.log2(d / lam)) + 1
                assert l2 <= math.log2(d) + 1e-12
                assert math.exp(d * math.log1p(-2.0 ** -l2)) <= math.exp(-lam / 2) + 1e-12
    # Ví dụ 09.6
    l1, tren, l2, duoi = xs_hai_phia(1000, 4)
    a, b, c = can_hai_phia(4)
    assert (a, tron(b), tron(c)) == (0.25, 0.135, 0.615)
    assert (l1, tron(tren), l2, tron(duoi), tron(1 - tren - duoi)) == (12, 0.217, 8, 0.020, 0.763)
    # mô phỏng với hàm băm lý tưởng, d = 1 000, lambda = 4
    lan = 1500
    t_tren, t_duoi = mo_phong_fm(1000, 64, 4, lan, hat_giong=6)
    assert gan_trong(t_tren, tren, lan) and gan_trong(t_duoi, duoi, lan)
    # hình fm-nguong-hai-phia: Pr[R >= l] với d = 1 000
    p = {l: 1 - float(xs_R_nho_hon(l, 1000)) for l in range(6, 15)}
    assert round(p[8], 2) == 0.98 and round(p[10], 2) == 0.62 and round(p[13], 2) == 0.11
    assert all(p[l] > 0.99 for l in range(6, 8)) and round(math.log2(1000), 2) == 9.97
    # Bài tập 09.2: phần tử lặp góp một giá trị vào R
    h = ham_ly_tuong(64, random.Random(3))
    assert chay_fm(["u"] * 10 ** 4, h, 64) == chay_fm(["u"], h, 64)
    # câu hỏi tự kiểm tra 2: mọi phần tử cùng một giá trị băm, d = 1 024, lambda = 4
    p_cung = 1 - F(1, 2 ** 9)                                   # Pr[R <= 8] khi d = 1
    assert sum(p for R, p in phan_phoi_R_liet_ke(1, 10).items() if 2 ** R <= 1024 / 4) == p_cung
    assert tron(p_cung) == 0.998 and float(p_cung) > math.exp(-2)
    # câu hỏi tự kiểm tra 3
    assert chay_fm("bbb", ham_so(h1), 5) == 1
    bao(f"Mục 2: rho(01100, 01011, 10000) = 2, 0, 4; Bổ đề 09.8 bằng liệt kê; Ví dụ 09.4, 09.5 (R = 1, 1, 2, "
        f"2, 2; ước lượng 4; 15 phép băm); Mệnh đề 09.10 trên 200 cặp dòng; Định lý 09.11 bằng liệt kê và "
        f"trên lưới d, lambda; Ví dụ 09.6 (0.25, 0.135, 0.615; 0.217, 0.020, 0.763; mô phỏng {t_tren:.3f}, "
        f"{t_duoi:.3f}); hình Pr[R >= l]; Bài tập 09.2; câu hỏi tự kiểm tra (0.998; 1)")


# ---------------------------------------------------------------------------
# Mục 3: gộp ước lượng, AMS, Count-Min
# ---------------------------------------------------------------------------

def ams_ho_chua(dong, s, cac_j):
    """Nhận xét 09.21: vị trí của s biến giữ như hồ chứa; cac_j là các số rút cho r = s+1, s+2, ...

    Ở mỗi bước, tăng đếm chạy trước khi mở hay thay biến. Trả các biến [phần tử, bộ đếm].
    """
    bien, cac_j = [], list(cac_j)
    for r, x in enumerate(dong, start=1):
        for b in bien:
            if b[0] == x:
                b[1] += 1
        if r <= s:
            bien.append([x, 1])
        else:
            j = cac_j.pop(0)
            if j <= s:
                bien[j - 1] = [x, 1]
    return bien


def ky_vong_ams_ho_chua(dong, s):
    """E[trung bình s biến] đúng, liệt kê mọi dãy số rút của Nhận xét 09.21 (Fraction)."""
    r = len(dong)
    tong, so = F(0), 0
    for day_j in itertools.product(*[range(1, i + 1) for i in range(s + 1, r + 1)]):
        bien = ams_ho_chua(dong, s, day_j)
        tong += F(sum(r * (2 * v - 1) for _, v in bien), s)
        so += 1
    return tong / so


def kiem_muc_3_1():
    Y = [chay_fm(DONG_15, ham_so(b), 5) for b in SAU_HAM_5_BIT]
    assert Y == [4, 4, 2, 8, 16, 4] and Y[2:5] == [2, 8, 16]
    # Mệnh đề 09.13
    assert sum(F(2 ** do_dai_duoi(v, 6), 2 ** 6) for v in range(2 ** 6)) == 4 == F(6, 2) + 1
    assert all(ky_vong_2R(1, L) == F(L, 2) + 1 for L in range(1, 65)) and ky_vong_2R(1, 64) == 33
    # trung vị các lũy thừa của 2 với d = 400
    assert (min(400 - 256, 512 - 400), F(112, 400)) == (112, F(28, 100))
    # Thuật toán 09.14: trường hợp biên
    rng = random.Random(14)
    for _ in range(100):
        Z = [rng.choice([1, 2, 4, 8, 16, 32]) for _ in range(rng.choice([1, 3, 5, 9, 15]))]
        assert gop_uoc_luong(Z, 1) == sum(Z) / len(Z) and gop_uoc_luong(Z, len(Z)) == sorted(Z)[len(Z) // 2]
    # Ví dụ 09.7
    duoi = [[duoi_chuoi(b[u]) for u in "abcd"] for b in SAU_HAM_5_BIT]
    assert duoi == [[1, 0, 2, 0], [0, 2, 0, 1], [0, 1, 0, 0], [0, 3, 0, 1], [0, 1, 4, 0], [0, 0, 1, 2]]
    assert trung_binh_nhom(Y, 3) == [4, 5, 10] and gop_uoc_luong(Y, 3) == 5
    assert F(sum(Y), 6) == F(38, 6) and round(38 / 6, 2) == 6.33 and F(1, 2 ** 4) == F(1, 16)
    # Bổ đề 09.15: cận (4 eta)^(g/2) không nhỏ hơn xác suất đúng, g lẻ
    for eta in [i / 100 for i in range(1, 26)]:
        for g in range(1, 42, 2):
            assert xs_trung_vi_ngoai(eta, g) <= can_meo_trung_vi(eta, g) + 1e-15
    # Hệ quả 09.16
    eta = lambda lam: 1 / lam + math.exp(-lam / 2)
    assert tron(eta(6)) == 0.216 and eta(6) < 0.25
    assert all(eta(6 + i / 10) > eta(6 + (i + 1) / 10) for i in range(200))
    e8 = eta(8)
    assert round(e8, 4) == 0.1433 and round(4 * e8, 3) == 0.573
    assert round(can_meo_trung_vi(e8, 21), 4) == 0.0029 and 21 * math.ceil(math.log2(66)) == 147
    # mô phỏng: trung vị của 21 ước lượng độc lập, d = 200, lambda = 8
    rng, lan, ngoai = random.Random(16), 150, 0
    for _ in range(lan):
        M = trung_vi([chay_fm(range(200), ham_ly_tuong(64, rng), 64) for _ in range(21)])
        ngoai += not (200 / 8 < M < 8 * 200)
    assert ngoai <= 2                                     # cận cho kỳ vọng 0.0029 * 150 = 0.44
    # Bài tập 09.3
    assert F(sum(CHIN_UOC_LUONG), 9) == F(100, 9) and tron(100 / 9, 1) == 11.1
    assert [F(sum(CHIN_UOC_LUONG[i:i + 3]), 3) for i in (0, 3, 6)] == [F(10, 3), F(76, 3), F(14, 3)]
    assert gop_uoc_luong(CHIN_UOC_LUONG, 3) == 14 / 3 and round(14 / 3, 2) == 4.67
    assert gop_uoc_luong(CHIN_UOC_LUONG, 9) == 4
    q4 = 4 * e8
    assert round(q4, 4) == 0.5733 and round(q4 ** 5.5, 3) == 0.047
    q_sao = 2 * math.log(1e-3) / math.log(q4)
    assert round(q_sao, 1) == 24.8
    q_min = next(q for q in range(1, 99, 2) if can_meo_trung_vi(e8, q) <= 1e-3)
    assert q_min == 25
    assert f"{q4 ** 12.5:.1e}" == "9.5e-04" and f"{q4 ** 11.5:.1e}" == "1.7e-03"
    bao(f"Mục 3.1: Y = 4, 4, 2, 8, 16, 4; E[2^R] = L/2 + 1 (liệt kê L = 6; L = 64: 33); 28%; Ví dụ 09.7 "
        f"(4, 5, 10; 5; 6.33); Bổ đề 09.15 trên lưới eta, g; Hệ quả 09.16 (0.216; 0.1433; 0.573; 0.0029; "
        f"147 bit; mô phỏng {ngoai}/{lan} lần ngoài khoảng); Bài tập 09.3 (11.1; 14/3; 4; 0.047; q = 25)")


def kiem_muc_3_2():
    S = DONG_15
    assert hau_to(S)[5] == 4 and tan_suat(S)["a"] == 5
    # Ví dụ 09.8
    vet = vet_ams(S, [3, 8, 13])
    assert [(i, x, buoc, cac) for i, x, buoc, cac in vet] == [
        (3, "c", "mở biến", [("c", 1)]),
        (7, "c", "tăng đếm", [("c", 2)]),
        (8, "d", "mở biến", [("c", 2), ("d", 1)]),
        (11, "d", "tăng đếm", [("c", 2), ("d", 2)]),
        (12, "c", "tăng đếm", [("c", 3), ("d", 2)]),
        (13, "a", "mở biến", [("c", 3), ("d", 2), ("a", 1)]),
        (14, "a", "tăng đếm", [("c", 3), ("d", 2), ("a", 2)])]
    assert ams_biet_do_dai(S, [3, 8, 13]) == ([75, 45, 45], 55.0)
    # chi phí: mỗi phần tử tối đa 2s phép so; s biến mở
    (X, tb), dem = ams_co_dem(S, [3, 8, 13])
    assert (X, tb) == ([75, 45, 45], 55.0) and dem["biến mở"] == 3 and dem["phép so"] <= 2 * 3 * 15
    # vị trí rút trùng nhau cho hai biến giống nhau
    assert ams_biet_do_dai(S, [6, 6])[0] == [15 * 7, 15 * 7]
    # Định lý 09.19
    v = hau_to(S)
    assert [2 * x - 1 for x in v] == [9, 7, 5, 5, 5, 7, 3, 3, 5, 3, 1, 1, 3, 1, 1]
    assert sum(2 * x - 1 for x in v) == 59 == ky_vong_ams(S)
    rng = random.Random(19)
    for _ in range(300):
        d = dong_ngau_nhien(rng, rng.randint(1, 40), rng.randint(1, 8))
        assert ky_vong_ams(d) == momen(d, 2)
        assert all(ky_vong_ams(d, p) == momen(d, p) for p in (2, 3, 4, 5))       # Hệ quả 09.20
    assert phuong_sai_ams(S) == 1_304 and round(math.sqrt(1_304) / 59, 2) == 0.61
    # mô phỏng: trung bình s = 1 biến qua 20 000 lần rút
    lan = 20_000
    tb = mo_phong_ams(S, 1, lan, hat_giong=19)
    assert abs(tb - 59) <= 5 * math.sqrt(1_304 / lan)
    # Hệ quả 09.20 trên dòng mười lăm phần tử: p = 3 cho 243
    assert ky_vong_ams(S, 3) == 243
    # Nhận xét 09.21: trung bình s biến giữ bằng hồ chứa có kỳ vọng F2 của tiền tố, mọi r >= s
    for s in (1, 2, 3):
        for r in range(s, 8):
            assert ky_vong_ams_ho_chua(S[:r], s) == momen(S[:r], 2)
    rng = random.Random(21)
    for _ in range(40):
        d = dong_ngau_nhien(rng, rng.randint(2, 7), 3)
        assert ky_vong_ams_ho_chua(d, 2) == momen(d, 2)
    # câu hỏi tự kiểm tra 2: bộ đếm là tần suất cả dòng
    f = tan_suat(S)
    assert sum(F(f[u], 15) * 15 * (2 * f[u] - 1) for u in f) == 2 * 59 - 15 == 103
    bao(f"Mục 3.2: v_6 = 4; Ví dụ 09.8 (vết bảy hàng; 75, 45, 45; 55); 2s phép so mỗi phần tử; "
        f"Định lý 09.19, Hệ quả 09.20 (p = 2..5) trên 300 dòng; 2v - 1 tổng 59; phương sai 1 304, 61%; "
        f"mô phỏng {tb:.2f}; Nhận xét 09.21 bằng liệt kê (s = 1, 2, 3); câu hỏi tự kiểm tra (103)")


def kiem_muc_3_3():
    S = DONG_15
    assert min(104, 78, 90) == 78
    # Định nghĩa 09.22: họ mọi hàm {a, b, c, d} -> {0, 1, 2} là phổ dụng; hàm hằng thì không
    cac_h = list(moi_ham("abcd", 3))
    assert all(F(sum(1 for h in cac_h if h[u] == h[w]), len(cac_h)) == F(1, 3)
               for u, w in itertools.combinations("abcd", 2))
    # Ví dụ 09.9
    ham = [h.__getitem__ for h in HAM_CM]
    vet = vet_count_min(S[:5], ham, 3)
    assert [A for _, _, A in vet] == [
        [[1, 0, 0], [0, 1, 0]], [[1, 1, 0], [0, 1, 1]], [[1, 1, 1], [0, 2, 1]],
        [[1, 2, 1], [0, 2, 2]], [[2, 2, 1], [1, 2, 2]]]
    cm = chay_count_min(S, ham, 3)
    assert cm.A == [[8, 4, 3], [3, 8, 4]] and all(sum(A) == 15 for A in cm.A)
    assert [cm.truy_van(u) for u in "abcd"] == [8, 4, 3, 3]
    f = tan_suat(S)
    assert [nhieu_mot_hang(f, "a", h) for h in HAM_CM] == [3, 3]
    # chi phí: t phép băm mỗi phần tử và mỗi truy vấn
    uoc, dem_cn, dem_tv = count_min_co_dem(S, ham, 3, "abcd")
    assert uoc == [8, 4, 3, 3] and dem_cn["phép băm"] == dem_cn["ô được cộng"] == 2 * 15
    assert dem_tv["phép băm"] == 2 * 4
    # Bổ đề 09.25 trên dòng ngẫu nhiên
    rng = random.Random(25)
    for _ in range(200):
        d = dong_ngau_nhien(rng, rng.randint(1, 60), 12)
        m, t = rng.randint(1, 6), rng.randint(1, 4)
        cac = [{u: rng.randrange(m) for u in range(12)} for _ in range(t)]
        cm = chay_count_min(d, [h.__getitem__ for h in cac], m)
        fd = tan_suat(d)
        for u in range(12):
            assert all(cm.A[j][cac[j][u]] == fd[u] + nhieu_mot_hang(fd, u, cac[j]) for j in range(t))
            assert cm.truy_van(u) >= fd[u]
    # Bổ đề 09.26 trên họ mọi hàm: E[Z] = (r - f_u)/m (họ này cho xác suất va chạm đúng 1/m)
    EZ, p_vuot = ky_vong_nhieu(f, "a", 3)
    assert EZ == F(15 - 5, 3) == F(10, 3) and p_vuot <= NUA
    for u in "bcd":
        EZ, p_vuot = ky_vong_nhieu(f, u, 3)
        assert EZ == F(15 - f[u], 3) and p_vuot <= NUA
    # Định lý 09.27 với kappa = 1, eps = 2/3, delta = 1/4: m = 3, t = 2, ngưỡng eps r / kappa = 10
    m, t = dinh_co(1, F(2, 3), F(1, 4))
    assert (m, t) == (3, 2) == dinh_co(1, 2 / 3, 1 / 4) == dinh_co(1.0, 2 / 3, 0.25)
    # đối số số thực cho cùng kết quả như Fraction trên một lưới tham số
    for kappa in (1, 2, 3, 7, 10, 100, 1000):
        for a, b in ((1, 10), (1, 3), (2, 3), (1, 2), (3, 7), (1, 1), (5, 6)):
            for delta in (F(1, 4), F(1, 100), F(1, 3), F(1, 1000), F(1, 2)):
                assert dinh_co(kappa, a / b, float(delta)) == dinh_co(kappa, F(a, b), delta)
    for u in "abcd":
        p = xs_vuot(f, u, m, t, 10)
        assert p <= F(1, 2 ** t) and p == xs_vuot_liet_ke(f, u, m, t, 10)
    # mô phỏng trên dòng 2 000 phần tử: kappa = 10, eps = 0.5, delta = 0.05
    m, t = dinh_co(10, 0.5, 0.05)
    assert (m, t) == (40, 5)
    rng = random.Random(27)
    dong = [min(int(rng.paretovariate(1.2)), 300) for _ in range(2000)]
    lan = 400
    tan = mo_phong_count_min(dong, 1, m, t, 0.5 * 2000 / 10, lan, hat_giong=27)
    assert tan <= 0.05 + 5 * math.sqrt(0.05 * 0.95 / lan)
    # bỏ độc lập giữa các hàng: hàng 2 dùng lại h_1
    cm = chay_count_min(S, [HAM_CM[0].__getitem__] * 2, 3)
    assert [cm.truy_van(u) for u in "abcd"] == [8, 4, 3, 8]
    # Nhận xét 09.28: error = eps/kappa = 0,001 cho 2 000 ô mỗi hàng
    assert dinh_co(1000, 1, 0.01)[0] == 2_000
    # Bài tập 09.4
    m, t = dinh_co(100, 0.1, 0.01)
    assert (m, t, m * t) == (2_000, 7, 14_000) and 2 ** 6 < 100 <= 2 ** 7
    assert F("0.1") / 100 == F(1, 1000) and round(2 ** -7, 4) == 0.0078 and 2 ** -7 <= 0.01
    # đoạn cuối mục: a trên cả dòng và trong 8 vị trí cuối
    assert f["a"] == 5 and S[-8:].count("a") == 3
    bao(f"Mục 3.3: 104, 78, 90 -> 78; họ mọi hàm phổ dụng; Ví dụ 09.9 (năm bước; [8, 4, 3], [3, 8, 4]; "
        f"8, 4, 3, 3; nhiễu của a 3 và 3); Bổ đề 09.25 trên 200 dòng; Bổ đề 09.26 (10/3) bằng liệt kê; "
        f"Định lý 09.27 bằng liệt kê (m = 3, t = 2) và mô phỏng (tần suất {tan:.4f} <= 0.05); hàng phụ "
        f"thuộc 8, 4, 3, 8; Nhận xét 09.28 (2 000 ô); Bài tập 09.4 (2 000, 7, 14 000; 0.0078)")


# ---------------------------------------------------------------------------
# Mục 4: DGIM
# ---------------------------------------------------------------------------

def bit_cua(chuoi):
    return [int(b) for b in chuoi]


def la_bieu_dien(d, bit):
    try:
        return kiem_sau_quy_tac(d, bit)
    except AssertionError:
        return False


def kiem_muc_4():
    N9 = 10 ** 9
    # Mệnh đề 09.29: ví dụ N = 4, và mọi cặp cửa sổ N = 4, 5 sau khi đọc thêm N - nu bit 0
    them = lambda w, k: (w + "0" * k)[-len(w):]
    assert them("1001", 1) == "0010" and them("0101", 1) == "1010"
    for N in (4, 5):
        for w, w2 in itertools.combinations(["".join(b) for b in itertools.product("01", repeat=N)], 2):
            nu = next(i for i in range(1, N + 1) if w[-i] != w2[-i])
            a, b = them(w, N - nu), them(w2, N - nu)
            assert abs(a.count("1") - b.count("1")) == 1
    # Ví dụ 09.10
    bit = bit_cua(BIT_25)
    vi_tri_1 = [25 - i for i in range(1, 26) if bit[i - 1] == 1]          # r - vị trí, r = 25
    assert vi_tri_1 == [24, 22, 21, 19, 18, 14, 12, 11, 10, 8, 7, 4, 2, 1]
    nhom = [[1], [2], [7, 4], [12, 11, 10, 8], [21, 19, 18, 14], [24, 22]]   # theo bảng của ví dụ
    assert sorted(o for n in nhom for o in n) == sorted(vi_tri_1)
    assert [min(n) for n in nhom] == [1, 2, 4, 8, 14, 22]
    assert [c for c, _ in reversed(THUNG_VI_DU_09_10)] == [1, 1, 2, 4, 4, 8]
    assert [len(n) for n in nhom[:5]] == [1, 1, 2, 4, 4] and len(nhom[5]) + 6 == 8
    assert BIT_25[25 - 7 - 1:25 - 4] == "1001"                            # nhóm 3 phủ r-7..r-4
    # biểu diễn DGIM: thêm 6 bit 1 cũ hơn của nhóm 6 trước hai mươi lăm bit
    lich_su = [1] * 6 + bit
    d = tu_trang_thai(N9, 31, trang_thai_dgim(THUNG_VI_DU_09_10, 31))
    assert kiem_sau_quy_tac(d, lich_su)
    # vi phạm quy tắc 4 (ba thùng cỡ 1) và quy tắc 6 (thùng cỡ 2 mới hơn thùng cỡ 1)
    assert not la_bieu_dien(tu_trang_thai(N9, 3, [[1, 1], [1, 2], [1, 3]]), [1, 1, 1])
    assert not la_bieu_dien(tu_trang_thai(N9, 3, [[1, 1], [2, 3]]), [1, 1, 1])
    # Ví dụ 09.11
    d = tu_trang_thai(N9, 25, trang_thai_dgim(THUNG_VI_DU_09_10, 25))
    assert d.truy_van(10) == 6 and dem_that(bit, 10) == 5 and BIT_25[-10:] == "0110010110"
    assert [c for c, tau in d.thung if tau >= 16] == [4, 2, 1, 1]                 # Ví dụ 09.12
    d.cap_nhat(1)
    assert d.thung == [[8, 26 - 23], [4, 26 - 15], [4, 26 - 9], [2, 26 - 5], [2, 26 - 2], [1, 26]]
    assert [c for c, _ in reversed(d.thung)] == [1, 2, 2, 4, 4, 8]
    assert kiem_sau_quy_tac(tu_trang_thai(N9, 32, [[c, t + 6] for c, t in d.thung]), lich_su + [1])
    # hình cập nhật: gộp hai thùng cỡ 2 mới nhất trong 2, 2, 2, 1 phá quy tắc 6
    sai = [2, 4, 1]
    assert any(a < b for a, b in zip(sai, sai[1:]))
    # Ví dụ 09.12: thùng (4, r - 8) có ba bit 1 ngoài hậu tố
    assert [o for o in nhom[3] if o > 9] == [12, 11, 10] and 4 / 2 - 1 == 1
    # Định lý 09.32, 09.34, Mệnh đề 09.33, 09.35: vét cạn mọi dòng 12 bit với N = 3, 4, 5, 6
    for N in (3, 4, 5, 6):
        J = N.bit_length() - 1
        for bo in itertools.product((0, 1), repeat=12):
            dem = BoDem()
            d, bit_da_doc = DGIMDem(N, dem), []
            for x in bo:
                bit_da_doc.append(x)
                d.cap_nhat(x)
                assert kiem_sau_quy_tac(d, bit_da_doc)
                for k in range(1, N + 1):
                    y, uoc = dem_that(bit_da_doc, k), F(d.truy_van(k))
                    assert (uoc == 0) if y == 0 else (NUA * y <= uoc <= F(3, 2) * y)
            assert dem["lượt gộp"] <= sum(bo) and dem["lượt gộp một bit"] <= J + 1
            assert dem["số thùng"] <= 2 * (J + 1) and dem["cỡ lớn nhất"] <= 2 ** J
    # mô phỏng: N = 40, 64, 100 với ba mật độ bit 1
    xau_nhat = F(0)
    for N in (40, 64, 100):
        J = N.bit_length() - 1
        for p in (0.3, 0.6, 0.9):
            sai_so, dem = mo_phong_sai_so(N, p, 400, hat_giong=N + int(10 * p))
            xau_nhat = max(xau_nhat, sai_so)
            assert sai_so <= NUA and dem["lượt gộp"] <= dem["bit 1"]
            assert dem["lượt gộp một bit"] <= J + 1 and dem["số thùng"] <= 2 * (J + 1)
    # Mệnh đề 09.33 với N = 10^9
    assert bo_nho_bit(N9) == (29, 60, 35, 2_130) and round(2_130 / 8) == 266
    assert 10 ** 9 // 8 == 125 * 10 ** 6
    # Bài tập 09.5
    r = 20
    d = tu_trang_thai(N9, r, trang_thai_dgim(THUNG_BAI_TAP_09_5, r))
    dem = BoDem()
    d2 = DGIMDem(N9, dem)
    d2.r, d2.thung = d.r, [list(b) for b in d.thung]
    d2.cap_nhat(1)
    assert d2.thung == [[4, r - 9], [2, r - 6], [2, r - 3], [1, r - 1], [1, r + 1]] and dem["lượt gộp"] == 0
    d2.cap_nhat(1)
    assert d2.thung == [[4, r - 9], [4, r - 3], [2, r + 1], [1, r + 2]] and dem["lượt gộp"] == 2
    assert (4 + 2 + 2 + 1, 4 + 4 + 2 + 1) == (9, 11) and (4 + 2, 4) == (6, len(d2.thung))
    # câu hỏi tự kiểm tra 2: bỏ quy tắc 4, thùng cỡ 8 và thùng cỡ 1 mới hơn
    d = tu_trang_thai(N9, 20, [[8, 10], [1, 15]])
    assert d.truy_van(20 - 10 + 1) == 1 + 4 == 5
    # đoạn cuối mục: 10^8 sản phẩm
    assert 266 * 10 ** 8 == 26.6 * 10 ** 9
    bao(f"Mục 4: Mệnh đề 09.29 (1001, 0101 -> 0010, 1010; mọi cặp N = 4, 5); Ví dụ 09.10 (14 bit 1, sáu "
        f"nhóm, sáu quy tắc), 09.11, 09.12 (6 so với 5); Định lý 09.32, 09.34, Mệnh đề 09.33, 09.35 vét cạn "
        f"mọi dòng 12 bit với N = 3..6 và mô phỏng (sai số lớn nhất {float(xau_nhat):.3f}); 60 thùng, 35 bit, "
        f"2 130 bit, 266 byte; Bài tập 09.5 (hai lượt gộp); câu hỏi tự kiểm tra (5); 26.6 GB")


# ---------------------------------------------------------------------------
# Mục 5: cửa sổ suy giảm mũ, phần tử phổ biến
# ---------------------------------------------------------------------------

def kiem_muc_5():
    S = DONG_15
    # Ví dụ 09.13
    c01 = F(1, 10)
    A = tong_suy_giam([1] * 10, c01)
    assert A == (1 - F(9, 10) ** 10) / F(1, 10) and round(float(A), 2) == 6.51
    assert tong_suy_giam([0] * 9 + [2], c01) == 2
    # Mệnh đề 09.37
    rng = random.Random(37)
    for _ in range(200):
        c = F(rng.randint(1, 99), 100)
        x = [F(rng.randint(0, 10), 10) for _ in range(rng.randint(1, 25))]
        assert tong_truy_hoi(x, c)[-1] == tong_suy_giam(x, c) < 1 / c
        r = len(x)
        assert tong_suy_giam([1] * r, c) == (1 - (1 - c) ** r) / c
        d = dong_ngau_nhien(rng, r, 5)
        assert sum(diem_that(d, c).values()) == (1 - (1 - c) ** r) / c
    assert all(tong_suy_giam([1] * r, c01) == 10 * (1 - F(9, 10) ** r) < 10 for r in range(1, 60))
    # hình cửa sổ suy giảm
    assert round(0.9 ** 10, 2) == 0.35 and round(0.9 ** 30, 2) == 0.04
    # Ví dụ 09.14
    D = diem_that(S, NUA)
    assert D["a"] == F(1, 2) + F(1, 4) + F(1, 64) + F(1, 512) + F(1, 2 ** 14) == F(12_577, 16_384)
    assert D["b"] == 1 + F(1, 32) + F(1, 2 ** 11) + F(1, 2 ** 13) == F(8_453, 8_192)
    assert D["c"] == F(1, 8) + F(1, 256) + F(1, 4096) and D["d"] == F(1, 16) + F(1, 128) + F(1, 1024)
    assert [tron(D[u]) for u in "abcd"] == [0.768, 1.032, 0.129, 0.071]
    assert sum(D.values()) == 2 * (1 - F(1, 2 ** 15))
    # Ví dụ 09.15
    vet = vet_pho_bien(S, NUA, NUA)
    q = lambda **k: {u: F(v) for u, v in k.items()}
    assert [(truoc, xoa, giu) for _, _, truoc, xoa, giu in vet[:6]] == [
        (q(a=1), [], q(a=1)),
        (q(a=NUA, b=1), [], q(a=NUA, b=1)),
        (q(a=F(1, 4), b=NUA, c=1), ["a"], q(b=NUA, c=1)),
        (q(b=F(5, 4), c=NUA), [], q(b=F(5, 4), c=NUA)),
        (q(b=F(5, 8), c=F(1, 4), d=1), ["c"], q(b=F(5, 8), d=1)),
        (q(b=F(5, 16), d=NUA, a=1), ["b"], q(d=NUA, a=1))]
    for r, x, truoc, xoa, giu in vet[6:13]:                       # các hàng 7–13
        assert sorted(truoc.values()) == [F(1, 4), NUA, 1] and len(xoa) == 1 and truoc[xoa[0]] == F(1, 4)
        assert giu[x] == 1 and sorted(giu.values()) == [NUA, 1]
    assert [x for _, x, _, _, _ in vet[6:13]] == list("cdabdca")
    assert (vet[13][2], vet[13][3], vet[13][4]) == (q(c=F(1, 4), a=F(3, 2)), ["c"], q(a=F(3, 2)))
    assert (vet[14][2], vet[14][3], vet[14][4]) == (q(a=F(3, 4), b=1), [], q(a=F(3, 4), b=1))
    diem, dem = pho_bien_co_dem(S, NUA, NUA)
    assert dem["số điểm"] == 2 and diem == phan_tu_pho_bien(S, NUA, NUA) == q(a=F(3, 4), b=1)
    # Định lý 09.39 (a), (b): vét cạn dòng trên {a, b, c} dài tới 8, bốn ngưỡng; tìm phần tử bị xóa
    for theta in (NUA, F(1, 4), F(3, 4), F(1, 3)):
        lon_nhat = 0
        for dong in itertools.product("abc", repeat=8):          # mọi tiền tố của mọi dòng dài 8
            diem, that = {}, {}
            for x in dong:
                nhan_suy_giam(diem, NUA)
                nhan_suy_giam(that, NUA)
                suy_giam.cong_diem(diem, x)
                suy_giam.cong_diem(that, x)
                suy_giam.xoa_duoi_nguong(diem, theta)
                assert all(diem[u] <= that[u] for u in diem)
                lon_nhat = max(lon_nhat, len(diem))
        assert lon_nhat < 1 / (NUA * theta)
    # phần tử có điểm thật >= theta mà không được theo dõi: c = 1/10, theta = 1/2,
    # dòng u, bảy phần tử khác, u, bảy phần tử khác
    dong = ["u"] + [f"x{i}" for i in range(7)] + ["u"] + [f"y{i}" for i in range(7)]
    diem = phan_tu_pho_bien(dong, F(1, 10), NUA)
    D_u = diem_that(dong, F(1, 10))["u"]
    assert "u" not in diem and D_u >= NUA and tron(D_u) == 0.684
    vi_du_xoa = ("u x0..x6 u y0..y6", "u", D_u)
    # c = 10^-6, theta = 1/2; bỏ nhân suy giảm trên dòng r phần tử phân biệt
    assert 1 / (1e-6 * 0.5) == 2e6 and 2e6 / 1e8 == 0.02
    assert len(phan_tu_pho_bien(range(500), 0, NUA)) == 500
    # Nhận xét 09.40: a1 = a0 e + a (1 - e) với e = 1 - c cho c D_r
    rng = random.Random(40)
    for _ in range(50):
        c = F(rng.randint(1, 99), 100)
        x = [rng.randint(0, 9) for _ in range(rng.randint(1, 30))]
        a = 0
        for xr in x:
            a = a * (1 - c) + xr * c
        assert a == c * tong_suy_giam(x, c)
    # Bài tập 09.6
    vet = vet_pho_bien("abcbd", NUA, F(1, 4))
    assert [giu for _, _, _, _, giu in vet] == [
        q(a=1), q(a=NUA, b=1), q(a=F(1, 4), b=NUA, c=1), q(b=F(5, 4), c=NUA), q(b=F(5, 8), c=F(1, 4), d=1)]
    assert vet[3][3] == ["a"] and vet[3][2]["a"] == F(1, 8)
    assert sum(vet[4][4].values()) == F(15, 8) < 2 and len(vet[4][4]) == 3 < 1 / (NUA * F(1, 4)) == 8
    # câu hỏi tự kiểm tra 2: a bị xóa sau r = 3, 8, 11
    vet = vet_pho_bien(S, NUA, NUA)
    assert [r for r, _, _, xoa, _ in vet if "a" in xoa] == [3, 8, 11]
    assert F(3, 4) == F(1, 4) + NUA and D["a"] - F(3, 4) == F(1, 2 ** 14) + F(1, 2 ** 9) + F(1, 2 ** 6)
    bao(f"Mục 5: Ví dụ 09.13 (6.51); Mệnh đề 09.37 trên 200 dòng; 0.35, 0.04; Ví dụ 09.14 (12 577/16 384, "
        f"8 453/8 192, 0.129, 0.071; tổng 2(1 - 2^-15)); Ví dụ 09.15 (vết, nhiều nhất 2 điểm, a 3/4, b 1); "
        f"Định lý 09.39 vét cạn dòng trên ba phần tử dài tới 8; phần tử có D >= theta bị xóa (c = 0.1, "
        f"theta = 0.5, dòng {vi_du_xoa[0]}: D(u) = {float(vi_du_xoa[2]):.3f}); 2·10^6 điểm, 2%; Nhận xét 09.40; Bài tập 09.6 (15/8; 3 < 8); "
        f"câu hỏi tự kiểm tra (a bị xóa sau r = 3, 8, 11)")


# ---------------------------------------------------------------------------
# Đọc thêm, tình huống, tóm tắt
# ---------------------------------------------------------------------------

def kiem_doc_them():
    """Nhận xét 09.41: mỗi cỡ nhỏ hơn cỡ lớn nhất có ít nhất omega - 1 thùng; sai số <= 1/(omega - 1)."""
    xau = {}
    for omega in (3, 4, 5, 6):
        rng, xau_nhat, xau_nua = random.Random(41 + omega), F(0), F(0)
        assert all(can_omega(mu, omega) <= F(1, omega - 1) for mu in range(1, 30))
        for N in (8, 13, 31, 64):
            for p in (0.3, 0.6, 1.0):
                d = DGIMOmega(N, omega=omega)
                d_nua = DGIMOmega(N, omega=omega, du_co_1=False)
                bit = []
                for _ in range(4 * N + 30):
                    x = 1 if rng.random() < p else 0
                    bit.append(x)
                    d.cap_nhat(x)
                    d_nua.cap_nhat(x)
                    co = [c for c, _ in d.thung]
                    if co:
                        c = 1
                        while c < max(co):
                            assert co.count(c) >= omega - 1
                            c *= 2
                    for k in range(1, N + 1):
                        y = dem_that(bit, k)
                        if y == 0:
                            assert d.truy_van(k) == 0
                            continue
                        trong = [c for c, tau in d.thung if tau >= d.r - k + 1]
                        e = abs(F(d.truy_van(k)) - y) / y
                        if trong[0] >= 2:
                            assert e <= can_omega(trong[0].bit_length() - 1, omega)
                        else:
                            assert e == 0
                        xau_nhat = max(xau_nhat, e)
                        xau_nua = max(xau_nua, abs(F(d_nua.truy_van(k)) - y) / y)
        assert xau_nhat <= F(1, omega - 1) and xau_nua == NUA
        xau[omega] = xau_nhat
    bao("Đọc thêm: Nhận xét 09.41 với omega = 3..6 trên dòng ngẫu nhiên: mọi cỡ nhỏ hơn cỡ lớn nhất có "
        "ít nhất omega - 1 thùng; sai số trong cận 2^(mu-1)/((omega-1)(2^mu-1)+1); lớn nhất "
        + ", ".join(f"{float(v):.3f}" for v in xau.values()) + "; cộng nửa thùng cỡ 1 cho sai số 1/2")


def kiem_tinh_huong():
    G = ke(CANH_BAY_DINH)
    assert [len(lan_can(G, "E", D)) for D in range(4)] == [1, 3, 5, 7]
    assert lan_can(G, "E", 1) == set("DEF") and lan_can(G, "E", 2) == set("BDEFG")
    bam = ham_so(BAM_BAY_DINH)
    assert {v: do_dai_duoi(bam(v), 5) for v in "ABCDEFG"} == dict(A=1, B=0, C=3, D=0, E=1, F=0, G=2)
    R = [r_lan_can(G, bam, 5, "E", D) for D in range(4)]
    assert R == [1, 1, 2, 3] and [2 ** x for x in R] == [2, 2, 4, 8]
    # truy hồi cho đúng R của tập lân cận (Mệnh đề 09.10) trên mọi đỉnh và mọi Delta
    assert all(r_lan_can(G, bam, 5, u, D) == max(do_dai_duoi(bam(v), 5) for v in lan_can(G, u, D))
               for u in G for D in range(5))
    # Tình huống 09.2
    assert hau_to(DONG_15)[:5] == [5, 4, 3, 3, 3] and DONG_15[:5] == "abcbd"
    assert ky_vong_vi_tri_dau(DONG_15, 5) == 3 * (9 + 7 + 5 + 5 + 5) == 93
    assert round((93 - 59) / 59 * 100) == 58
    bao("Tình huống: 09.1 (1, 3, 5, 7 đỉnh; đuôi A..G = 1, 0, 3, 0, 1, 0, 2; R = 1, 1, 2, 3; ước lượng "
        "2, 2, 4, 8; truy hồi khớp tập lân cận), 09.2 (5, 4, 3, 3, 3; 93; 58%)")


def kiem_tom_tat():
    assert 10 ** 6 < 2 ** 64
    a, b, c = can_hai_phia(16)
    assert a == 0.0625 and round(b, 5) == 0.00034 and c >= 0.937 and round(c, 3) == 0.937
    bao("Tóm tắt, câu hỏi ôn cuối chương: 0.0625; 0.00034; ít nhất 0.937")


def chay_khoi_thuc_hanh(duong_dan):
    """Chạy từng khối ```python của mục Thực hành trong tệp bài tập, so với khối ```text liền sau."""
    van_ban = duong_dan.read_text(encoding="utf-8")
    thuc_hanh = van_ban[van_ban.index("\n## Thực hành\n"):]
    cap = re.findall(r"^```python\n(.*?)^```\n\nChương trình in:\n\n```text\n(.*?)^```", thuc_hanh,
                     re.S | re.M)
    for ma, mong_doi in cap:
        dau_ra = io.StringIO()
        with contextlib.redirect_stdout(dau_ra):
            exec(compile(ma, str(duong_dan), "exec"), {"__name__": "bai_tap"})
        assert dau_ra.getvalue() == mong_doi, (dau_ra.getvalue(), mong_doi)
    return len(cap)


def so_cach_chia(bit):
    """Bài tập 09.13: số cách chia dòng bit (vị trí 1..n) thành thùng thỏa sáu quy tắc; trả (số cách, các biểu diễn)."""
    mot = [i for i, b in enumerate(bit, start=1) if b == 1]
    cach, bieu_dien = 0, set()
    for so_moc in range(1, len(mot) + 1):
        for moc in itertools.combinations(mot, so_moc):
            if moc[-1] != mot[-1]:
                continue                                        # bit 1 cuối phải là mốc phải
            co, truoc, so_dau = [], 0, 1
            for t in moc:
                trong = [i for i in mot if truoc < i <= t]
                co.append(len(trong))
                so_dau *= trong[0] - truoc                     # vị trí đầu: từ truoc + 1 tới bit 1 đầu
                truoc = t
            if not all(c & (c - 1) == 0 for c in co):
                continue
            if not all(a >= b for a, b in zip(co, co[1:])):
                continue
            if not all(co.count(2 ** i) in (1, 2) for i in range(co[0].bit_length())):
                continue
            cach += so_dau
            bieu_dien.add(tuple(zip(co, moc)))
    return cach, bieu_dien


def phan_hoach(r, d):
    """Mọi bộ d số nguyên dương không tăng có tổng r."""
    if d == 1:
        yield (r,)
        return
    for dau in range(r - d + 1, 0, -1):
        for duoi in phan_hoach(r - dau, d - 1):
            if duoi[0] <= dau:
                yield (dau,) + duoi


def kiem_tep_bai_tap():
    """Các số trong lời giải của tệp bài tập ../exercises.md và năm khối mã của mục Thực hành."""
    duong_dan = THU_MUC.parent / "exercises.md"
    if not duong_dan.exists():
        bao(f"Tệp bài tập: không có {duong_dan}, bỏ qua")
        return
    so_khoi = chay_khoi_thuc_hanh(duong_dan)
    assert so_khoi == 5, so_khoi
    dong9 = [3, 1, 4, 1, 3, 4, 2, 1, 2]
    # 09.7
    f = tan_suat(dong9)
    assert [f[u] for u in (1, 2, 3, 4)] == [3, 2, 2, 2] and (momen(dong9, 2), momen(dong9, 3)) == (21, 51)
    assert sum(1 for i in range(9) for j in range(9) if dong9[i] == dong9[j]) == 9 + 6 + 3 * 2 == 21
    assert sum(1 for i, j, k in itertools.product(range(9), repeat=3)
               if dong9[i] == dong9[j] == dong9[k]) == 9 + 6 * 6 + 6 * 1 == 51
    # 09.8
    dong8 = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    bang = {(2, 1): ["00011", "00101", "00111", "01001", "01011", "01101", "10011"],
            (3, 7): ["01010", "01101", "10000", "10011", "10110", "11001", "00010"],
            (4, 0): ["00100", "01000", "01100", "10000", "10100", "11000", "00100"]}
    duoi8 = {(2, 1): [0] * 7, (3, 7): [1, 0, 4, 0, 1, 0, 1], (4, 0): [2, 3, 2, 4, 2, 3, 2]}
    for (al, be), cot in bang.items():
        h = lambda x: (al * x + be) % 32
        assert [format(h(x), "05b") for x in (1, 2, 3, 4, 5, 6, 9)] == cot
        assert [do_dai_duoi(h(x), 5) for x in (1, 2, 3, 4, 5, 6, 9)] == duoi8[(al, be)]
    assert [chay_fm(dong8, lambda x, a=a, b=b: (a * x + b) % 32, 5) for a, b in bang] == [1, 16, 16]
    assert 3 * 11 % 32 == 1 and (3 * 19 + 7) % 32 == 0 and all(x % 8 for x in dong8)
    # 09.9, 09.10
    v = hau_to(dong9)
    assert v == [2, 3, 2, 2, 1, 1, 2, 1, 1] and sum(v) == 15 == sum(f[u] * (f[u] + 1) // 2 for u in f)
    X2 = [9 * (2 * x - 1) for x in v]
    X3 = [9 * (x ** 3 - (x - 1) ** 3) for x in v]
    assert X2 == [27, 45, 27, 27, 9, 9, 27, 9, 9] and sum(X2) == 189 and F(189, 9) == 21
    assert X3 == [63, 171, 63, 63, 9, 9, 63, 9, 9] and sum(X3) == 459 and F(459, 9) == 51
    assert 171 + 63 + 9 == 243 == 9 * 27 and 63 + 9 == 72 == 9 * 8 and 243 + 3 * 72 == 459
    # 09.11
    d = tu_trang_thai(10 ** 9, 25, trang_thai_dgim(THUNG_VI_DU_09_10, 25))
    bit = bit_cua(BIT_25)
    assert BIT_25[-5:] == "10110" and BIT_25[-15:] == "101110110010110"
    assert (d.truy_van(5), dem_that(bit, 5), d.truy_van(15), dem_that(bit, 15)) == (3, 3, 10, 9)
    # 09.12 (a): ba bit 1 từ trạng thái sau Ví dụ 09.11, r = 26; (b): thêm một thùng cỡ 8 cũ hơn
    dem = BoDem()
    e = DGIMDem(10 ** 9, dem)
    e.r, e.thung = 26, [[8, 3], [4, 11], [4, 17], [2, 21], [2, 24], [1, 26]]
    for _ in range(3):
        e.cap_nhat(1)
    assert e.thung == [[8, 26 - 23], [8, 26 - 9], [4, 26 - 2], [2, 27], [1, 28], [1, 29]]
    assert dem["lượt gộp"] == 3 == dem["lượt gộp một bit"] and sum(c for c, _ in e.thung) == 24 == 21 + 3
    e = DGIM(10 ** 9)
    e.r, e.thung = 126, [[8, 90], [8, 103], [4, 111], [4, 117], [2, 121], [2, 124], [1, 126]]
    for _ in range(3):
        e.cap_nhat(1)
    assert e.thung == [[16, 103], [8, 117], [4, 124], [2, 127], [1, 128], [1, 129]]
    # 09.13
    b13 = bit_cua("1001011011101")
    assert [i for i, b in enumerate(b13, start=1) if b] == [1, 4, 6, 7, 9, 10, 11, 13]
    d13 = DGIM(13)
    for i, x in enumerate(b13, start=1):
        d13.cap_nhat(x)
        if i == 10:
            assert d13.thung == [[2, 4], [2, 7], [1, 9], [1, 10]]
    assert d13.thung == [[4, 7], [2, 10], [1, 11], [1, 13]] and kiem_sau_quy_tac(d13, b13)
    cach, bd = so_cach_chia(b13)
    assert cach == 4 and bd == {((4, 7), (2, 10), (1, 11), (1, 13))}
    # 09.14
    assert [(3 * x + 7) % 32 for x in (1, 2, 3, 4, 5, 6, 9)] == [10, 13, 16, 19, 22, 25, 2]
    assert 4 * 1 % 32 == 4 * 9 % 32 == 4
    assert all(len({(a * x + b) % 32 for x in range(32)}) == 32 for a in range(1, 32, 2) for b in range(32))
    boi_4 = [4 * i for i in range(8)]
    assert all(chay_fm(boi_4, lambda x, a=a, b=b: (a * x + b) % 32, 5) <= 2
               for a in range(1, 32, 2) for b in range(32) if b % 4)
    assert all({(a * x + b) % 4 for x in (1, 2, 3, 4)} == {0, 1, 2, 3} for a in (1, 3) for b in range(4))
    # 09.15: công thức cực đại, cực tiểu với mọi 1 <= d <= r <= 12
    for r in range(1, 13):
        for dd in range(1, r + 1):
            F2 = [sum(x * x for x in ph) for ph in phan_hoach(r, dd)]
            Q, Qp = divmod(r, dd)
            assert max(F2) == (r - dd + 1) ** 2 + dd - 1 and min(F2) == Qp * (Q + 1) ** 2 + (dd - Qp) * Q ** 2
    cong = lambda r, d: (divmod(r, d)[1] * (r // d + 1) ** 2 + (d - r % d) * (r // d) ** 2,
                         (r - d + 1) ** 2 + d - 1)
    assert cong(100, 11) == (910, 8_110) and cong(15, 4) == (57, 147) and 57 < 59 < 147
    # 09.16, 09.18: đuôi nhị thức đúng với eta = 2/5
    eta = F(2, 5)
    duoi_nt = lambda q: sum(math.comb(q, i) * eta ** i * (1 - eta) ** (q - i) for i in range((q + 1) // 2, q + 1))
    assert [round(float(duoi_nt(q)), 4) for q in range(1, 18, 2)] == [
        0.4, 0.352, 0.3174, 0.2898, 0.2666, 0.2465, 0.2288, 0.2131, 0.1989]
    assert duoi_nt(3) == F(352, 1000) and all(duoi_nt(q) > F(1, 5) for q in range(1, 16, 2))
    assert duoi_nt(17) <= F(1, 5)
    so_hang = [math.comb(17, i) * eta ** i * (1 - eta) ** (17 - i) for i in range(18)]
    assert [round(float(so_hang[i]), 4) for i in (9, 10, 11, 12)] == [0.107, 0.0571, 0.0242, 0.0081]
    assert round(float(sum(so_hang[13:])), 4) == 0.0025
    assert round(1 - float(duoi_nt(17)), 4) == 0.8011 and round(1 - float(duoi_nt(15)), 3) == 0.787
    assert all(math.isclose(xs_trung_vi_ngoai(0.4, q), float(duoi_nt(q))) for q in range(1, 20, 2))
    # 09.17
    for chan_le, mong in ((0, {1: 256, 2: 64, 4: 16, 8: 36, 16: 49, 32: 91}),
                          (1, {4: 128, 8: 160, 16: 112, 32: 112})):
        dem_uoc = {}
        for a in range(chan_le, 32, 2):
            for b in range(32):
                u = chay_fm(dong8, lambda x, a=a, b=b: (a * x + b) % 32, 5)
                dem_uoc[u] = dem_uoc.get(u, 0) + 1
        assert dem_uoc == mong and sum(mong.values()) == 512
    assert 16 * 16 == 256 and 16 + 36 == 52 and round(52 / 512, 2) == 0.10 and round(288 / 512, 2) == 0.56
    # 09.19
    assert phuong_sai_ams(dong9) == 144 == F(4 * 27 ** 2 + 45 ** 2 + 4 * 81, 9) - 21 ** 2
    assert 4 * 27 ** 2 + 45 ** 2 + 4 * 81 == 5_265 and round(12 / 21, 2) == 0.57
    # 09.20
    m, t = dinh_co(1, F(2, 3), F(1, 4))
    assert (m, t) == (3, 2) == dinh_co(1, 2 / 3, 0.25) and F(2, 3) * 15 == 10
    assert xs_vuot(tan_suat(DONG_15), "a", 3, 2, 10) == F(1, 729) == F(1, 27) ** 2
    # 09.21
    ti_so = {k: F(d.truy_van(k)) / dem_that(bit, k) for k in range(2, 26)}
    assert min(ti_so.values()) == NUA == ti_so[2] and max(ti_so.values()) == F(16, 13)
    assert sorted(k for k, x in ti_so.items() if x == F(16, 13)) == [23, 24]
    assert d.truy_van(23) == 16 and dem_that(bit, 23) == 13 and d.truy_van(1) == 0
    bao("Tệp bài tập: năm khối mã của mục Thực hành in khớp; 09.7 (21, 51; đếm cặp, bộ ba), 09.8 (ba bảng; "
        "1, 16, 16), 09.9, 09.10 (189, 459), 09.11 (3/3, 10/9), 09.12 (ba lượt gộp; thùng cỡ 16), 09.13 "
        "(4 cách, một biểu diễn), 09.14, 09.15 (công thức với mọi d <= r <= 12; 910, 8 110, 57, 147), 09.16, "
        "09.18 (đuôi nhị thức; q = 17), 09.17 (hai bảng đếm), 09.19 (144), 09.20 (3 2 10; 1/729), "
        "09.21 (1/2 và 16/13 ở k = 23, 24)")


if __name__ == "__main__":
    duong_dan = THU_MUC.parent / "lecture-note.md"
    if "--ghi-chu" in sys.argv:
        duong_dan = Path(sys.argv[sys.argv.index("--ghi-chu") + 1])
    kiem_trung_ghi_chu(duong_dan)
    kiem_mo_dau()
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3_1()
    kiem_muc_3_2()
    kiem_muc_3_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_doc_them()
    kiem_tinh_huong()
    kiem_tom_tat()
    kiem_tep_bai_tap()
    for noi_dung in CAC_CHO_LECH:
        print("Chỗ lệch:", noi_dung)
    print("Mọi phép kiểm của Bài 09 đều đạt.")
