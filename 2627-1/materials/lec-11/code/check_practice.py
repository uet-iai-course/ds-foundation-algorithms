# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 11 bằng các hàm của gói.

Chạy: python3 check_practice.py                 (in từng phép kiểm)
      python3 check_practice.py -q              (chỉ in dòng kết luận)
      python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN
                (so thân hàm với các khối ```python fold của một ghi chú khác;
                 mặc định ../lecture-note.md)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số làm tròn của ghi chú so bằng round(); số thập phân trong mã viết dấu chấm.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import ast
import contextlib
import inspect
import io
import math
import random
import re
import sys
from pathlib import Path

import bien_doi_ma_tran
import chon_q
import lz77
import lz78
import lzw
import nen_khoi
from bien_doi_ma_tran import T, T_CHUYEN_VI, dct_ma_tran, idct_ma_tran, nhan_ma_tran, so_phep_nhan
from bo_dem import BoDem
from chon_q import chon_he_so, chon_tren_anh, chon_theo_bang, q_beta
from du_lieu import (BANG_NG, CHUOI_LZ77, CHUOI_TU_DIEN, CHUOI_WED, HANG_TAI_TAO, KHOI_CHEETAH,
                     anh_mau)
from lz77 import (chep_khoi, chep_tuan_tu, dem_phep_so, giai_ma_lz77, hop_le, ma_hoa_lz77,
                  ma_hoa_lz77_ngau_nhien, so_bit_bo_ba, tim_khop_dai_nhat, vet_tim_khop)
from lz78 import (cac_muc, dem_lz78, doc_cum, giai_ma_lz78, ma_hoa_lz78, so_bit_cap, tu_dien_sau,
                  vet_lz78)
from lzw import giai_ma_lzw, giai_ma_lzw_thieu_nhanh, ma_hoa_lzw, vet_giai_ma_lzw, vet_ma_hoa_lzw
from nen_khoi import (ZIGZAG, beta, cac_khoi, cong_128_lam_tron_cat, day_zigzag, dct_khoi, dich_muc,
                      do_sai_so, doc_he_so, ghi_he_so, ghi_loat, giai_luong_tu, giai_nen_anh,
                      idct_khoi, khoi_tu_day, lam_tron, luong_tu, luong_tu_cat_cut, ma_tran_Q,
                      nen_anh, phan_tu_T, rms, so_bit_ma_so)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv


def bao(noi_dung):
    if IN:
        print(noi_dung)


def tron(x, k=2):
    return round(float(x), k)


# Ma trận F làm tròn (Ví dụ 11.8) và F mũ với q = 2 (Ví dụ 11.9), chép từ ghi chú.
F_LAM_TRON = [
    [186, -18, 15, -9, 23, -9, -14, -19],
    [21, -34, 26, -9, -11, 11, 14, 7],
    [-10, -24, -2, 6, -18, 3, -20, -1],
    [-8, -5, 14, -15, -8, -3, -3, 8],
    [-3, 10, 8, 1, -11, 18, 18, 15],
    [4, -2, -18, 8, 8, -4, 1, -7],
    [9, 1, -3, 4, -1, -7, -1, -2],
    [0, -8, -2, 2, 1, 4, -6, 0],
]
F_MU_Q2 = [
    [62, -4, 2, -1, 2, -1, -1, -1],
    [4, -5, 3, -1, -1, 1, 1, 0],
    [-1, -3, 0, 0, -1, 0, -1, 0],
    [-1, 0, 1, -1, 0, 0, 0, 0],
    [0, 1, 1, 0, -1, 1, 1, 1],
    [0, 0, -1, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
]


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú; chạy lại các khối mã
# ---------------------------------------------------------------------------

CAC_MO_DUN = [lz77, lz78, lzw, nen_khoi, bien_doi_ma_tran, chon_q]
SO_KHOI, SO_HAM, SO_GAN = 16, 27, 3


def so_than_ham(ma):
    """So từng hàm và phép gán cấp mô-đun trong mã nguồn ma với hàm, phép gán cùng tên
    của một mô-đun trong gói."""
    so_ham = so_gan = 0
    for nut in ast.parse(ma).body:
        if isinstance(nut, ast.FunctionDef):
            mo_dun = next(md for md in CAC_MO_DUN if nut.name in vars(md)
                          and inspect.getmodule(vars(md)[nut.name]) is md)
            cua_goi = ast.parse(inspect.getsource(getattr(mo_dun, nut.name))).body[0]
            assert ast.dump(cua_goi) == ast.dump(nut), f"thân khác: {nut.name}"
            so_ham += 1
        elif isinstance(nut, ast.Assign):
            gan_cua_goi = [ast.dump(n) for md in CAC_MO_DUN
                           for n in ast.parse(inspect.getsource(md)).body if isinstance(n, ast.Assign)]
            assert ast.dump(nut) in gan_cua_goi, f"phép gán khác: {ast.unparse(nut)}"
            so_gan += 1
    return so_ham, so_gan


def kiem_trung_ghi_chu(duong_dan):
    """So các hàm của khối ```python fold trong ghi chú với gói, chạy lại các khối đó và các
    lời gọi mẫu mà ghi chú nêu trong văn bản."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    khoi = re.findall(r"^```python fold\n(.*?)^```", duong_dan.read_text(encoding="utf-8"),
                      re.S | re.M)
    assert len(khoi) == SO_KHOI, f"{duong_dan.name}: {len(khoi)} khối python fold, cần {SO_KHOI}"
    dem = [so_than_ham(ma) for ma in khoi]
    tong = tuple(sum(x[j] for x in dem) for j in range(2))
    assert tong == (SO_HAM, SO_GAN), tong
    # chạy nối tiếp mười sáu khối trong một không gian tên; các khối không in gì
    g, dau_ra = {"__name__": "ghi_chu"}, io.StringIO()
    with contextlib.redirect_stdout(dau_ra):
        exec(compile("\n".join(khoi), str(duong_dan), "exec"), g)
    assert dau_ra.getvalue() == ""
    # các lời gọi mẫu trong văn bản của ghi chú, chạy trên mã của chính ghi chú
    bo_ba = g["ma_hoa_lz77"]("aacaacabcabaaac", 6, 4)
    assert bo_ba == [(0, 0, "a"), (1, 1, "c"), (3, 4, "b"), (3, 3, "a"), (1, 2, "c")]
    assert g["giai_ma_lz77"](bo_ba) == "aacaacabcabaaac"
    assert g["ma_hoa_lz78"]("aabaacabcabcb") == [(0, "a"), (1, "b"), (1, "a"), (0, "c"), (2, "c"), (5, "b")]
    assert g["ma_hoa_lzw"]("aabaacabcabcb") == [97, 97, 98, 256, 99, 257, 260, 98, 99, 98]
    assert g["giai_ma_lzw"]([97, 98, 256, 258]) == "abababa"
    F_mu = g["luong_tu"](g["dct_khoi"](g["dich_muc"](KHOI_CHEETAH)), 2)
    assert F_mu == F_MU_Q2
    bit = []
    loat = g["ghi_he_so"](F_mu, bit, 0)
    assert len(bit) == 40 and loat == 9
    g["ghi_loat"](bit, loat)
    chuoi = "".join(bit)
    assert len(chuoi) == 205 and g["doc_he_so"](chuoi, 0, 0) == (F_MU_Q2, 205, 0)
    F2 = g["dct_ma_tran"](g["dich_muc"](KHOI_CHEETAH))
    assert tron(F2[0][0], 9) == 186
    bao(f"Ghi chú: {SO_HAM} hàm và {SO_GAN} hằng (ZIGZAG, T, T_CHUYEN_VI) của {len(khoi)} khối python fold "
        "trùng thân với gói; chạy lại mười sáu khối; các lời gọi mẫu của Mục 2.3, 3.1, 3.2, 4.3, 5.1 "
        "cho đúng kết quả ghi (năm bộ ba, sáu cặp, mười mã, 'abababa', 40 mã + bộ đếm 9 = 205 bit, F00 = 186)")


# ---------------------------------------------------------------------------
# Mở đầu, tiên quyết, Mục 1
# ---------------------------------------------------------------------------

def kiem_mo_dau():
    assert math.ceil(math.log2(4 + 1)) == 3
    assert sum(2 ** j for j in range(8)) == 2 ** 8 - 1 == 255
    A = [[1.0] * 8 for _ in range(8)]
    assert so_phep_nhan(lambda X: nhan_ma_tran(X, A), A) == 64 * 8 == 512
    bao("Câu hỏi ôn nhanh: 3 bit; 255 chuỗi bit ngắn hơn 8; tích hai ma trận 8 x 8 tốn 512 phép nhân (đếm)")


def kiem_muc_1():
    x, y = KHOI_CHEETAH[0], HANG_TAI_TAO
    hieu = [a - b for a, b in zip(x, y)]
    assert x == [140, 144, 147, 140, 140, 155, 179, 175]
    assert hieu == [-2, 1, -8, -1, 7, 1, 0, -4] and sum(h * h for h in hieu) == 136
    assert rms([x], [y]) == math.sqrt(17) and tron(math.sqrt(17)) == 4.12
    bao("Định nghĩa 11.1: hiệu -2, 1, -8, -1, 7, 1, 0, -4; tổng bình phương 136; RMS = sqrt(17) = 4.12")
    # Ví dụ 11.1
    x = CHUOI_LZ77
    dem = {c: x.count(c) for c in "abc"}
    assert len(x) == 15 and 8 * len(x) == 120 and dem == {"a": 9, "b": 2, "c": 4}
    ma = {"a": "0", "b": "10", "c": "11"}
    assert len(ma["a"] + ma["a"] + ma["c"]) == 4 and x[0:3] == x[3:6] == "aac"
    bao("Ví dụ 11.1: n = 15, 120 bit thô; a 9, c 4, b 2; aac tốn 4 bit ở cả vị trí 1-3 và 4-6")
    assert 320 * 8 == 2560 and 2560 / 64000 == 0.04
    # Ví dụ 11.2 và Bài tập 11.1
    R = {q: (8 * BANG_NG[q][0] / 64000, 8 * BANG_NG[q][2] / 64000) for q in BANG_NG}
    assert [tron(R[q][0]) for q in (1, 2, 25)] == [3.48, 2.30, 0.64]
    assert tron(27809 / 5094, 1) == 5.5 and tron(17.4 / 4.3, 1) == 4.0
    assert [tron(R[q][0]) for q in (3, 4, 5)] == [1.76, 1.47, 1.28]
    assert [tron(R[q][1]) for q in (3, 4, 5)] == [1.42, 1.21, 1.08]
    assert all(R[q][1] < R[q][0] and BANG_NG[q][3] < BANG_NG[q][1] for q in (3, 4, 5))
    bao("Mục 1.3: dải 8 hàng 2560 điểm = 4 %; Ví dụ 11.2: 3.48, 2.30, 0.64 bpp; 5.5 lần byte, 4.0 lần RMS; "
        "Bài tập 11.1: 1.76, 1.47, 1.28 và 1.42, 1.21, 1.08 bpp, CLOWN.GS nhỏ hơn cả R và RMS")
    # câu hỏi tự kiểm tra Mục 1
    P = [[100] * 8 for _ in range(8)]
    cach_1 = [[p + 2 for p in hang] for hang in P]
    cach_2 = [hang[:] for hang in P]
    for j in range(4):
        cach_2[0][j] += 8
    assert rms(P, cach_1) == 2 == rms(P, cach_2)
    chuoi = "".join(format(ord(c), "08b") for c in CHUOI_LZ77)
    assert len(chuoi) / len(CHUOI_LZ77) == 8
    assert "".join(chr(int(chuoi[i:i + 8], 2)) for i in range(0, len(chuoi), 8)) == CHUOI_LZ77
    bao("Câu hỏi tự kiểm tra Mục 1: hai cách đều có RMS = 2; R = 8 bit mỗi ký tự")


# ---------------------------------------------------------------------------
# Mục 2: LZ77
# ---------------------------------------------------------------------------

def kiem_muc_2():
    assert math.ceil(math.log2(6)) + math.ceil(math.log2(5)) == 6 and 4 * 8 == 32
    # Bổ đề 11.4: chép tuần tự đúng, chép khối sai
    y = list("aac")
    chep_tuan_tu(y, 3, 4)
    assert "".join(y) == "aacaaca" == "aacaacab"[:7]
    y = list("aac")
    chep_khoi(y, 3, 4)
    assert "".join(y) != "aacaaca"
    bao(f"Bổ đề 11.4: chép (3, 4) sau aac -> aacaaca; chép khối cho {''.join(y)}")
    # Định nghĩa 11.5: ví dụ và phi ví dụ
    x = CHUOI_LZ77
    assert hop_le(x, 3, (3, 4, "b"), 6, 4) and x[3:7] == x[0:4] == "aaca" and x[7] == "b"
    assert not hop_le(x, 2, (3, 4, "a"), 6, 4) and x[6] == "a" and 2 + 4 + 1 <= 15
    # Ví dụ 11.3
    assert vet_tim_khop(x, 1, 6, 4) == [(1, 1, 2)]
    assert vet_tim_khop(x, 3, 6, 4) == [(1, 0, 1), (2, 1, 2), (3, 4, 4)]
    assert tim_khop_dai_nhat(x, 0, 6, 4) == (0, 0) and tim_khop_dai_nhat(x, 1, 6, 4) == (1, 1)
    assert tim_khop_dai_nhat(x, 3, 6, 4) == (3, 4)
    bo_ba = ma_hoa_lz77(x, 6, 4)
    assert bo_ba[:3] == [(0, 0, "a"), (1, 1, "c"), (3, 4, "b")] and 1 + 2 + 5 == 8
    assert giai_ma_lz77(bo_ba[:3]) == "aacaacab"
    bao("Ví dụ 11.3: p = 1 cho l = 1; p = 3 cho l = 0, 1, 4 với d = 1, 2, 3; ba bộ ba mô tả 8 ký tự")
    # Ví dụ 11.4
    assert giai_ma_lz77(bo_ba[:2]) == "aac"
    # Định lý 11.8: mọi bộ ba của bộ mã hóa hợp lệ; bộ mã hóa không tham lam cũng giải đúng
    rng = random.Random(11)
    for _ in range(3000):
        n, W, L = rng.randint(0, 40), rng.randint(1, 8), rng.randint(1, 6)
        s = "".join(rng.choice("ab" if rng.random() < 0.5 else "abc") for _ in range(n))
        p = 0
        for t in ma_hoa_lz77(s, W, L):
            assert hop_le(s, p, t, W, L)
            p += t[1] + 1
        assert p == n and giai_ma_lz77(ma_hoa_lz77(s, W, L)) == s
        assert giai_ma_lz77(ma_hoa_lz77_ngau_nhien(s, W, L, rng)) == s
    # CHÉP-TUẦN-TỰ báo hỏng khi d = 0 hoặc d > p với l >= 1
    for hong in ([(0, 0, "a"), (0, 2, "b")], [(0, 0, "a"), (2, 1, "b")]):
        try:
            giai_ma_lz77(hong)
            raise AssertionError("không báo hỏng")
        except ValueError as loi:
            assert str(loi) == "khoảng lùi không hợp lệ"
    assert giai_ma_lz77([(0, 0, "a"), (1, 1, "b")]) == "aab"
    bao("Định lý 11.8: 3000 chuỗi ngẫu nhiên, mọi bộ ba hợp lệ, giải đúng cả với bộ mã hóa không tham lam; "
        "bộ ba (0, 2, b) và (2, 1, b) sau 'a' bị báo hỏng")
    # Mệnh đề 11.9
    t = ma_hoa_lz77("A" * 100, 4096, 15)
    assert len(t) == 8 == 1 + math.ceil(99 / 16)
    W, n = 16, 200
    s = "".join(chr(65 + i % (W + 1)) for i in range(n))    # mỗi ký tự khác W ký tự trước nó
    t, so, _ = dem_phep_so(s, W, 15)
    assert len(t) == n and so == sum(min(W, p) for p in range(n - 1)) <= n * W
    t, so, luot = dem_phep_so(CHUOI_LZ77, 6, 4)
    assert t == bo_ba and so == 29 and 15 * 6 == 90
    assert all(c <= min(6, p) * (l + 1) for p, c, l in luot)
    assert so_bit_bo_ba(6, 4) == 14 and len(t) * 14 == 70 and 14 / 8 == 1.75 and 15 / len(t) == 3
    bao("Mệnh đề 11.9: 100 chữ A -> 8 bộ ba; chuỗi không lặp: tau = n, phép so = tổng min(W, p) với p <= n - 2; "
        "Ví dụ 11.3: 29 phép so <= 90, 5 * 14 = 70 bit, hòa vốn 1.75, mỗi bộ ba 3 ký tự")
    # Bài tập 11.2
    assert so_bit_bo_ba(4096, 15) == 24 and so_bit_bo_ba(65536, 1023) == 34
    assert 24 / 8 == 3 and 34 / 8 == 4.25
    assert 65536 * 1024 // (4096 * 16) == 1024 and 65536 // 4096 == 16
    bao("Bài tập 11.2: 24 và 34 bit; lambda > 3 và > 4.25; cận mỗi lượt tăng 1024 lần, cận nW tăng 16 lần")
    # câu hỏi tự kiểm tra Mục 2
    assert ma_hoa_lz77("abababab", 6, 4) == [(0, 0, "a"), (0, 0, "b"), (2, 4, "a"), (0, 0, "b")]
    assert min(4, 8 - 7 - 1) == 0
    bao("Câu hỏi tự kiểm tra Mục 2: abababab -> (0,0,a), (0,0,b), (2,4,a), (0,0,b); g = 0 tại p = 7")


# ---------------------------------------------------------------------------
# Mục 3: LZ78 và LZW
# ---------------------------------------------------------------------------

def kiem_muc_3():
    x = CHUOI_TU_DIEN
    assert len(x) == 13 and 8 * len(x) == 104
    for s in ("ab", "abc"):
        vi_tri = [i for i in range(len(x)) if x.startswith(s, i)]
        assert {b - a for a, b in zip(vi_tri, vi_tri[1:])} <= {3, 5}
    for W, so, so_0, bit_mot, tong in ((2, 10, 7, 12, 120), (6, 5, 1, 14, 70)):
        t = ma_hoa_lz77(x, W, 4)
        assert len(t) == so and sum(l == 0 for _, l, _ in t) == so_0
        assert so_bit_bo_ba(W, 4) == bit_mot and len(t) * bit_mot == tong
    bao("Mục 3, bảng LZ77 trên aabaacabcabcb: W = 2 có 10 bộ ba (7 với l = 0), 120 bit; W = 6 có 5 bộ ba, 70 bit; "
        "lần lặp của ab, abc cách 3 hoặc 5 ký tự")
    # Ví dụ 11.5
    vet = vet_lz78(x[:6])
    assert [h[3] for h in vet] == [(0, "a"), None, (1, "b"), None, (1, "a"), (0, "c")]
    assert [h[2] for h in vet] == [None, 1, None, 1, None, None]
    assert [h[5] for h in vet] == [0, 1, 0, 1, 0, 0]
    cap6 = ma_hoa_lz78(x[:6])
    assert cac_muc(tu_dien_sau(cap6)) == {1: "a", 2: "ab", 3: "aa", 4: "c"}
    assert giai_ma_lz78(cap6) == "aabaac" and doc_cum(tu_dien_sau(cap6), 2) == "ab"
    bao("Ví dụ 11.5: cặp (0,a), (1,b), (1,a), (0,c); cây 1 = a, 2 = ab, 3 = aa, 4 = c; giải được aabaac")
    cap, dem = dem_lz78(x)
    assert cap == [(0, "a"), (1, "b"), (1, "a"), (0, "c"), (2, "c"), (5, "b")] and giai_ma_lz78(cap) == x
    assert dem["tra_con"] == 13 and dem["them_nut"] == 6
    assert so_bit_cap(8) == 12 and 6 * 12 == 72 and so_bit_cap(4096) == 21 and 21 / 8 == 2.625
    bao("Mục 3.1: 13 phép tra con, 6 cặp, M = 8: 72 bit; M = 4096: cặp 21 bit, hòa vốn 2.625")
    # Định lý 11.13 và cặp EOS
    assert ma_hoa_lz78("aa") == [(0, "a"), (1, "EOS")] and giai_ma_lz78([(0, "a"), (1, "EOS")]) == "aa"
    rng = random.Random(13)
    for _ in range(3000):
        s = "".join(rng.choice("abc"[:rng.randint(1, 3)]) for _ in range(rng.randint(0, 50)))
        cap = ma_hoa_lz78(s)
        assert giai_ma_lz78(cap) == s and len(cap) <= len(s)
        assert all(c == "EOS" for _, c in cap[-1:]) or all(c != "EOS" for _, c in cap)
    try:
        giai_ma_lz78([(0, "a"), (5, "b")])
        raise AssertionError("không báo hỏng")
    except ValueError as loi:
        assert str(loi) == "mã chưa có trong từ điển"
    bao("Định lý 11.13: 3000 chuỗi ngẫu nhiên giải đúng, tau <= n; aa -> (0,a), (1,EOS); mã 5 chưa có bị báo hỏng")
    # Ví dụ 11.6
    ma, hang, so_tra = vet_ma_hoa_lzw(x)
    assert ma == ma_hoa_lzw(x) == [97, 97, 98, 256, 99, 257, 260, 98, 99, 98]
    assert [h[3] for h in hang[:-1]] == [(256, "aa"), (257, "ab"), (258, "ba"), (259, "aac"), (260, "ca"),
                                         (261, "abc"), (262, "cab"), (263, "bc"), (264, "cb")]
    assert [h[0] for h in hang] == ["a", "a", "b", "aa", "c", "ab", "ca", "b", "c", "b"]
    y, hang_g = vet_giai_ma_lzw(ma)
    assert y == x and [h[1] for h in hang_g] == ["a", "a", "b", "aa", "c", "ab", "ca", "b", "c", "b"]
    assert [h[2] for h in hang_g[1:]] == [h[3] for h in hang[:-1]]
    assert hang_g[6][0] == 260 and hang_g[6][3] == "đã có" and hang_g[5][2] == (260, "ca")
    assert so_tra == len(x) - 1 == 12 and len(hang) - 1 == len(ma) - 1 == 9
    bao("Ví dụ 11.6: mã 97, 97, 98, 256, 99, 257, 260, 98, 99, 98; mục 256 = aa ... 264 = cb ở cả hai phía, "
        "bộ giải mã chậm một lượt; 12 phép tra cụm, 9 phép thêm")
    # Ví dụ 11.7, Mệnh đề 11.18
    ma = ma_hoa_lzw("abababa")
    assert ma == [97, 98, 256, 258]
    _, hang, _ = vet_ma_hoa_lzw("abababa")
    assert [h[3] for h in hang[:3]] == [(256, "ab"), (257, "ba"), (258, "aba")]
    y, hang_g = vet_giai_ma_lzw(ma)
    assert y == "abababa" and [h[3] for h in hang_g] == ["đã có", "đã có", "đã có", "chưa có"]
    assert hang_g[3][1] == "aba" and "abababa"[2:7] == "ababa"
    for _ in range(3000):
        s = "".join(rng.choice("ab" if rng.random() < 0.7 else "abc") for _ in range(rng.randint(1, 40)))
        ma = ma_hoa_lzw(s)
        assert giai_ma_lzw(ma) == s and len(ma) <= len(s)
        y, hang_g = vet_giai_ma_lzw(ma)
        for t in range(1, len(hang_g)):
            if hang_g[t][3] == "chưa có":
                w = hang_g[t - 1][1]
                assert hang_g[t][1] == w + w[0] and w + w + w[0] in s
    bao("Ví dụ 11.7: abababa -> 97, 98, 256, 258; 258 = next_code đi nhánh chưa có, giải thành aba; "
        "ababa ở vị trí 3-7; Mệnh đề 11.18 và Định lý 11.19 trên 3000 chuỗi ngẫu nhiên")
    assert 9 / 8 == 1.125 and 12 / 8 == 1.5
    # Bài tập 11.3
    s = CHUOI_WED
    assert len(s) == 19 and [ord(c) for c in " BDETW"] == [32, 66, 68, 69, 84, 87]
    ma, hang, _ = vet_ma_hoa_lzw(s)
    assert ma == [32, 87, 69, 68, 256, 69, 260, 261, 257, 66, 260, 84]
    assert [h[3] for h in hang[:-1]] == [(256, " W"), (257, "WE"), (258, "ED"), (259, "D "), (260, " WE"),
                                         (261, "E "), (262, " WEE"), (263, "E W"), (264, "WEB"),
                                         (265, "B "), (266, " WET")]
    y, hang_g = vet_giai_ma_lzw(ma)
    assert y == s and all(h[3] == "đã có" for h in hang_g)
    assert [h[1] for h in hang_g] == [" ", "W", "E", "D", " W", "E", " WE", "E ", "WE", "B", " WE", "T"]
    assert hang_g[5][2] == (260, " WE") and 12 * 9 == 108 and 8 * 19 == 152
    bao("Bài tập 11.3: 12 mã, 11 mục 256 = ' W' ... 266 = ' WET', không mã chưa có, 108 bit so với 152")
    # câu hỏi tự kiểm tra Mục 3
    assert ma_hoa_lzw("aaaa") == [97, 256, 97] and giai_ma_lzw([97, 256, 97]) == "aaaa"
    try:
        giai_ma_lzw_thieu_nhanh([97, 256, 97])
        raise AssertionError("không báo hỏng")
    except ValueError:
        pass
    bao("Câu hỏi tự kiểm tra Mục 3: aaaa -> 97, 256, 97; bộ giải mã thiếu nhánh chưa có báo hỏng ở 256")


# ---------------------------------------------------------------------------
# Mục 4: DCT, lượng tử hóa, mã hệ số
# ---------------------------------------------------------------------------

def tich(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(8)) for j in range(8)] for i in range(8)]


def chuyen_vi(X):
    return [list(h) for h in zip(*X)]


def gan(X, Y, sai=1e-9):
    return all(abs(a - b) <= sai for hx, hy in zip(X, Y) for a, b in zip(hx, hy))


def kiem_muc_4():
    I = [[float(i == j) for j in range(8)] for i in range(8)]
    assert 2 ** 8 > 2 ** 8 - 1                   # Mệnh đề 11.22 với m = 1: 256 ảnh, 255 chuỗi
    assert all(phan_tu_T(0, xi) == 1 / math.sqrt(8) for xi in range(8))
    T_phay = [[math.cos((2 * xi + 1) * u * math.pi / 16) for xi in range(8)] for u in range(8)]
    G = tich(T_phay, chuyen_vi(T_phay))
    assert all(abs(G[u][v]) < 1e-12 for u in range(8) for v in range(8) if u != v)
    assert abs(math.sqrt(G[0][0]) - math.sqrt(8)) < 1e-12
    assert gan(tich(T, T_CHUYEN_VI), I, 1e-12) and gan(tich(T_CHUYEN_VI, T), I, 1e-12)
    bao("Định nghĩa 11.23, Mệnh đề 11.24: hàng 0 của T là 1/sqrt(8); T T^T = T^T T = I; "
        "T' không có gamma: hàng vuông góc, hàng 0 dài sqrt(8)")
    A_min = [[-128] * 8 for _ in range(8)]
    assert tron(dct_khoi(A_min)[0][0], 9) == -1024 and tron(dct_khoi([[127] * 8] * 8)[0][0], 9) == 1016
    rng = random.Random(23)
    for _ in range(200):
        A_r = [[rng.choice([-128, 127, rng.randint(-128, 127)]) for _ in range(8)] for _ in range(8)]
        assert all(-1024 <= f <= 1023 for h in dct_khoi(A_r) for f in h)
    assert 1023 - (-1024) + 1 == 2 ** 11                # 2048 giá trị: 11 bit
    # Ví dụ 11.8
    P = KHOI_CHEETAH
    A = dich_muc(P)
    F = dct_khoi(A)
    assert sum(map(sum, P)) == 9680 and sum(map(sum, A)) == 1488 == 9680 - 64 * 128
    assert tron(F[0][0], 9) == 186 and [[lam_tron(f) for f in h] for h in F] == F_LAM_TRON
    E = sum(a * a for h in A for a in h)
    assert E == 43372 and abs(sum(f * f for h in F for f in h) - E) < 1e-8
    assert tron(F[0][0] ** 2, 6) == 34596 and tron(100 * 34596 / E, 1) == 79.8
    thap = [(u, v) for u in range(8) for v in range(8) if u + v <= 2]
    cao = [(u, v) for u in range(8) for v in range(8) if u + v >= 8]
    assert len(thap) == 6 and tron(100 * sum(F[u][v] ** 2 for u, v in thap) / E, 1) == 84.9
    assert len(cao) == 28 and tron(100 * sum(F[u][v] ** 2 for u, v in cao) / E, 1) == 4.6
    gt_A = [[i * 37 % 256 - 128 for i in range(j, j + 8)] for j in range(8)]
    assert gan(idct_khoi(dct_khoi(gt_A)), gt_A)
    bao("Mục 4.1: F00 = -1024 với khối toàn -128; hệ số của 200 khối ngẫu nhiên trong [-1024; 1023], 11 bit")
    bao("Ví dụ 11.8: tổng 9680, A tổng 1488, F00 = 186, ma trận F làm tròn khớp; năng lượng 43372; "
        "F00^2 = 34596 = 79.8 %, 6 hệ số u + v <= 2 giữ 84.9 %, 28 hệ số u + v >= 8 giữ 4.6 %")
    # Định nghĩa 11.25: ví dụ q = 2
    Q = ma_tran_Q(2)
    assert Q[0][1] == 5 and lam_tron(-18 / 5) == -4 and -4 * 5 == -20 and abs(-18 + 20) <= 2.5
    assert int(-18 / 5) == -3 and abs(-18 + 15) == 3 > 2.5
    assert lam_tron(-22.5 / 5) == -5 and lam_tron(-17.5 / 5) == -4 and lam_tron(-21 / 5) == -4
    assert lam_tron(-17.4 / 5) == -3
    bao("Định nghĩa 11.25: -18/5 -> -4 -> -20, lệch 2 <= 2.5; cắt cụt -> -3 -> -15, lệch 3; "
        "khoảng (-22.5; -17.5] cho -4")
    # Định nghĩa 11.26: ba ví dụ mã
    bit = []
    ghi_he_so(khoi_tu_day([62]), bit, 0)
    assert bit[0] == "1011" + "111110" and so_bit_ma_so(62) == 10
    bit = []
    ghi_he_so(khoi_tu_day([-4]), bit, 0)
    assert bit[0] == "1000011"
    bit = []
    ghi_loat(bit, 3)
    assert bit == ["000010"]
    assert ZIGZAG[:6] == [(0, 0), (0, 1), (1, 0), (2, 0), (1, 1), (0, 2)] and ZIGZAG[-1] == (7, 7)
    bao("Định nghĩa 11.26: 62 -> 1011 111110 (10 bit); -4 -> 1000011; ba số 0 -> 000010; zigzag (0,0), (0,1), (1,0), (2,0), ...")
    # Ví dụ 11.9
    assert Q[0][0] == 3 and Q[1][1] == 7 and Q[7][7] == 31
    assert tron(F[1][1], 2) == -34.09 and tron(F[1][1] / 7, 2) == -4.87 and lam_tron(F[1][1] / 7) == -5
    assert tron(F[0][7], 2) == -18.94 and Q[0][7] == 17 and tron(F[0][7] / 17, 2) == -1.11
    F_mu = luong_tu(F, 2)
    assert F_mu == F_MU_Q2
    assert sum(h != 0 for hang in F_mu for h in hang) == 30
    day = day_zigzag(F_mu)
    assert day[:15] == [62, -4, 4, -1, -5, 2, -1, 3, -3, -1, 0, 0, 0, -1, 2]
    cuoi = max(i for i, h in enumerate(day) if h) + 1
    assert cuoi == 55 and 64 - cuoi == 9
    bit = []
    loat = ghi_he_so(F_mu, bit, 0)
    assert len(bit) == 40 and loat == 9
    so_bit = [len(c) for c in bit]
    assert so_bit[0] == 10 and so_bit[1] == 7 and sum(so_bit[2:10]) == 41 and bit[10] == "000010"
    giua = bit[11:]
    assert sum(not c.startswith("00") for c in giua) == 20 and sum(c.startswith("00") for c in giua) == 9
    assert sum(so_bit[11:]) == 135
    ghi_loat(bit, loat)
    assert bit[-1] == "001000"
    ma_so = [c for c in bit if not c.startswith("00")]
    ma_loat = [c for c in bit if c.startswith("00")]
    assert len(ma_so) == 30 and sum(map(len, ma_so)) == 139
    assert len(ma_loat) == 11 and sum(map(len, ma_loat)) == 66
    chuoi = "".join(bit)
    assert len(chuoi) == 205 and tron(205 / 64) == 3.20 and 64 * 8 == 512
    theo_hang = khoi_tu_day([F_mu[u][v] for u in range(8) for v in range(8)])
    bit_h = []
    loat_h = ghi_he_so(theo_hang, bit_h, 0)
    if loat_h:
        ghi_loat(bit_h, loat_h)
    assert sum(map(len, bit_h)) == 199 and sum(c.startswith("00") for c in bit_h) == 10
    bao("Ví dụ 11.9: Q00 = 3, Q77 = 31; -34.09/7 = -4.87 -> -5; -18.94/17 = -1.11 -> -1; F mũ khớp, 30 số khác 0; "
        "zigzag 62, -4, 4, ..., số khác 0 cuối ở vị trí 55; mã 10, 7, 41, 6, 135 (20 mã số, 9 mã loạt), 6 bit; "
        "30 mã số 139 bit + 11 mã loạt 66 bit = 205 bit, 3.20 bpp; theo hàng 199 bit, 10 loạt")
    assert doc_he_so(chuoi, 0, 0) == (F_MU_Q2, 205, 0)
    F_ng = giai_luong_tu(F_mu, 2)
    assert F_ng[0] == [186, -20, 14, -9, 22, -13, -15, -17]
    A_ng = idct_khoi(F_ng)
    P_ng = cong_128_lam_tron_cat(A_ng)
    assert P_ng[0] == HANG_TAI_TAO
    assert tron(rms(A, A_ng)) == 4.18 and abs(rms(A, A_ng) - rms(F, F_ng)) < 1e-12
    assert tron(rms(P, P_ng)) == 4.21
    assert max(abs(a - b) for h1, h2 in zip(P, P_ng) for a, b in zip(h1, h2)) == 11
    bao("Ví dụ 11.9, giải nén: hàng 0 của F ngã 186, -20, 14, -9, 22, -13, -15, -17; hàng 0 tái tạo khớp "
        "Định nghĩa 11.1; RMS(A, A ngã) = 4.18, RMS(P, P ngã) = 4.21, lệch lớn nhất 11")
    # Mệnh đề 11.28: (a) nửa bước; mã mọi số |h| <= 512 đọc lại đúng
    rng = random.Random(28)
    for _ in range(200):
        F_r = [[rng.uniform(-1024, 1023) for _ in range(8)] for _ in range(8)]
        q = rng.randint(1, 25)
        F_ng = giai_luong_tu(luong_tu(F_r, q), q)
        Qq = ma_tran_Q(q)
        assert all(abs(F_r[u][v] - F_ng[u][v]) <= Qq[u][v] / 2 + 1e-9 for u in range(8) for v in range(8))
        assert all(abs(h) <= 512 for hang in luong_tu(F_r, q) for h in hang)
    for h in range(-512, 513):
        if h == 0:
            continue
        K = khoi_tu_day([h] + [0] * 62 + [h])
        bit = []
        ghi_he_so(K, bit, 0)
        assert len(bit[0]) <= 14 and int(bit[0][:4] if bit[0][0] == "1" else bit[0][:3], 2) <= 15
        assert doc_he_so("".join(bit), 0, 0)[0] == K
    # (b) nhiều khối: bộ đếm loạt mang qua ranh giới, có khối toàn 0
    for _ in range(2000):
        cac = []
        for _ in range(rng.randint(1, 5)):
            K = [[0] * 8 for _ in range(8)]
            for _ in range(rng.choice([0, 0, 1, 3, 10, 40])):
                K[rng.randrange(8)][rng.randrange(8)] = rng.choice([-512, -5, -1, 1, 2, 37, 512])
            cac.append(K)
        bit, loat = [], 0
        for K in cac:
            loat = ghi_he_so(K, bit, loat)
        if loat:
            ghi_loat(bit, loat)
        chuoi, vt, con_lai = "".join(bit), 0, 0
        for K in cac:
            D, vt, con_lai = doc_he_so(chuoi, vt, con_lai)
            assert D == K
        assert vt == len(chuoi) and con_lai == 0
    bao("Mệnh đề 11.28: lệch <= Q/2 trên 200 khối ngẫu nhiên; mọi |h| <= 512 có tiền tố <= 15, mã <= 14 bit, "
        "đọc lại đúng; 2000 dãy 1-5 khối (có khối toàn 0) đọc lại đúng với bộ đếm loạt mang sang khối sau")
    # Định lý 11.29 trên ảnh mẫu
    assert [tron(beta(q)) for q in (1, 2, 3)] == [4.78, 9.10, 13.41] and 4.18 <= beta(2)
    x = anh_mau(32, 48, hat_giong=7, nhieu=24)
    for q in (1, 2, 3, 5):
        for _, _, P_k in cac_khoi(x):
            A_k = dich_muc(P_k)
            F_k = dct_khoi(A_k)
            A_ng = idct_khoi(giai_luong_tu(luong_tu(F_k, q), q))
            assert rms(A_k, A_ng) <= beta(q) + 1e-9
            assert rms(P_k, cong_128_lam_tron_cat(A_ng)) <= beta(q) + 0.5 + 1e-9
    bao("Định lý 11.29: beta(1), beta(2), beta(3) = 4.78, 9.10, 13.41; 4.18 <= 9.10; "
        "cận đúng trên 24 khối của ảnh mẫu với q = 1, 2, 3, 5")
    # Mệnh đề 11.30
    assert so_phep_nhan(dct_khoi, A) == 8192 == so_phep_nhan(idct_khoi, A)
    assert 8192 // 64 == 128 and 4 + 10 == 14 and 1000 * 8192 == 8_192_000 and 320 * 200 // 64 == 1000
    bao("Mệnh đề 11.30: đếm được 8192 phép nhân cho DCT-KHỐI và cho IDCT-KHỐI, 128m cho cả ảnh; "
        "CHEETAH.GS 1000 khối, 8 192 000 phép nhân")
    # Nhận xét 11.31: cắt cụt chỉ cho lệch < Q
    lon_nhat = 0
    for _ in range(300):
        F_r = [[rng.uniform(-1024, 1023) for _ in range(8)] for _ in range(8)]
        q = rng.randint(1, 10)
        F_ng = giai_luong_tu(luong_tu_cat_cut(F_r, q), q)
        Qq = ma_tran_Q(q)
        ti_so = max(abs(F_r[u][v] - F_ng[u][v]) / Qq[u][v] for u in range(8) for v in range(8))
        assert ti_so < 1
        lon_nhat = max(lon_nhat, ti_so)
    assert lon_nhat > 0.9
    bao("Nhận xét 11.31: cắt cụt thương cho lệch < Q, gần Q trên 300 khối ngẫu nhiên")
    # Bài tập 11.4
    A_p = [[10] * 8 for _ in range(8)]
    F_p = dct_khoi(A_p)
    assert tron(F_p[0][0], 9) == 80 and all(abs(F_p[u][v]) < 1e-9 for u in range(8) for v in range(8) if u + v)
    F_mu = luong_tu(F_p, 2)
    assert F_mu[0][0] == 27 and tron(80 / 3) == 26.67 and sum(map(any, F_mu)) == 1
    bit = []
    loat = ghi_he_so(F_mu, bit, 0)
    assert bit == ["1010" + "11011", "001111", "001111", "001111"] and loat == 15
    assert len(bit[0]) == 9 and sum(map(len, bit)) == 27
    A_ng = idct_khoi(giai_luong_tu(F_mu, 2))
    assert giai_luong_tu(F_mu, 2)[0][0] == 81 and gan(A_ng, [[10.125] * 8] * 8)
    P_p = [[138] * 8 for _ in range(8)]
    assert cong_128_lam_tron_cat(A_ng) == P_p and rms(P_p, cong_128_lam_tron_cat(A_ng)) == 0
    assert tron(rms(A_p, A_ng), 3) == 0.125
    bao("Bài tập 11.4: F00 = 80, F mũ 00 = 27, mã 1010 11011, ba mã 001111, bộ đếm 15, 27 bit; "
        "F ngã 00 = 81, A ngã = 10.125, P ngã = 138, RMS 0 và 0.125")
    # câu hỏi tự kiểm tra Mục 4
    assert lam_tron(7 / 14) == 1 and 1 * 14 - 7 == 7 == 14 / 2
    bao("Câu hỏi tự kiểm tra Mục 4: 7/14 = 0.5 -> 1, F ngã = 14, lệch 7 = Q/2")


# ---------------------------------------------------------------------------
# Mục 5: DCT bằng nhân ma trận, chọn q
# ---------------------------------------------------------------------------

def kiem_muc_5():
    A = dich_muc(KHOI_CHEETAH)
    assert [sum(h) for h in A] == [196, 193, 235, 208, 175, 178, 151, 152]
    B = nhan_ma_tran(A, T_CHUYEN_VI)
    assert [tron(B[xi][0]) for xi in range(8)] == [69.30, 68.24, 83.09, 73.54, 61.87, 62.93, 53.39, 53.74]
    F1, F2 = dct_khoi(A), dct_ma_tran(A)
    assert tron(F2[0][0], 9) == 186 and tron(1488 / math.sqrt(8) / math.sqrt(8), 9) == 186
    assert max(abs(F1[u][v] - F2[u][v]) for u in range(8) for v in range(8)) < 1e-13
    assert gan(idct_ma_tran(F2), A) and gan(idct_ma_tran(F2), idct_khoi(F1))
    assert so_phep_nhan(dct_ma_tran, A) == 1024 == 2 * 8 ** 3 == so_phep_nhan(idct_ma_tran, A)
    assert 1000 * 1024 == 1_024_000 and 1024 // 64 == 16
    bao("Ví dụ 11.10: tổng hàng 196, 193, 235, 208, 175, 178, 151, 152; B cột 0 = 69.30, ..., 53.74; F00 = 186; "
        "hai cách lệch dưới 1e-13; Mệnh đề 11.33: đếm được 1024 phép nhân mỗi khối, 16m cho ảnh")
    # Ví dụ 11.11
    Qs = [1, 2, 3, 4, 5, 10, 15, 25]
    q1, b1, thu1 = chon_theo_bang(BANG_NG, 0, 1, 10, Qs)
    q2, b2, thu2 = chon_theo_bang(BANG_NG, 2, 3, 10, Qs)
    assert (q1, b1, thu1) == (4, 11731, [25, 15, 10, 5, 4]) and BANG_NG[4][1] == 9.9
    assert (q2, b2, thu2) == (5, 8636, [25, 15, 10, 5]) and BANG_NG[5][3] == 8.6
    assert b1 + b2 == 20367 and BANG_NG[4][0] + BANG_NG[4][2] == 21405 and 21405 - 20367 == 1038
    assert tron(100 * 1038 / 21405, 1) == 4.8
    bao("Ví dụ 11.11: CHEETAH.GS q = 4 sau 5 lần thử, 11731 byte; CLOWN.GS q = 5 sau 4 lần thử, 8636 byte; "
        "tổng 20367 so với 21405 khi q = 4 chung, ít hơn 1038 byte (4.8 %)")
    # Bài tập 11.5
    q1, b1, thu1 = chon_theo_bang(BANG_NG, 0, 1, 8, Qs)
    q2, b2, thu2 = chon_theo_bang(BANG_NG, 2, 3, 8, Qs)
    assert (q1, b1, len(thu1), BANG_NG[2][1]) == (2, 18367, 7, 6.9)
    assert (q2, b2, len(thu2), BANG_NG[4][3]) == (4, 9674, 5, 7.9)
    chung = max(q for q in Qs if BANG_NG[q][1] <= 8 and BANG_NG[q][3] <= 8)
    assert chung == 2 and b1 + b2 == 28041 and BANG_NG[2][0] + BANG_NG[2][2] == 32610
    assert 32610 - 28041 == 4569 and tron(100 * 4569 / 28041, 1) == 16.3
    assert tron(beta(1) + 0.5) == 5.28 <= 8 < tron(beta(2) + 0.5) == 9.60 and q_beta(8) == 1
    bao("Bài tập 11.5: CHEETAH.GS q = 2 sau 7 lần thử, 18367 byte; CLOWN.GS q = 4 sau 5 lần, 9674 byte; "
        "riêng 28041, chung q = 2 tốn 32610, nhiều hơn 4569 (16.3 %); beta(1) + 1/2 = 5.28 <= 8 < 9.60")
    # Mệnh đề 11.35 trên ảnh mẫu, với q_beta trong tập ứng viên
    x = anh_mau(32, 48, hat_giong=1, nhieu=24)
    q, dong, da_thu = chon_tren_anh(x, 8, Qs + [q_beta(8)])
    assert q == 3 and [p for p, _ in da_thu] == [25, 15, 10, 5, 4, 3]
    assert da_thu[-1][1] <= 8 and all(e > 8 for _, e in da_thu[:-1])
    assert do_sai_so(x, giai_nen_anh(dong, idct_ma_tran)) == da_thu[-1][1]
    assert giai_nen_anh(dong) == giai_nen_anh(dong, idct_ma_tran)
    # hai dạng DCT chỉ cho F mũ khác nhau ở ô có F/Q đúng bằng k + 1/2 (lệch dấu phẩy động)
    so_o_hoa = 0
    for _, _, P_k in cac_khoi(x):
        A_k = dich_muc(P_k)
        F1, F2 = dct_khoi(A_k), dct_ma_tran(A_k)
        H1, H2 = luong_tu(F1, 3), luong_tu(F2, 3)
        for u in range(8):
            for v in range(8):
                if H1[u][v] != H2[u][v]:
                    z = F1[u][v] / ma_tran_Q(3)[u][v]
                    assert abs(abs(z) % 1 - 0.5) < 1e-9 and abs(H1[u][v] - H2[u][v]) == 1
                    so_o_hoa += 1
    assert so_o_hoa == 1
    for epsilon in (6, 8, 12):
        qb = q_beta(epsilon)
        dong_b = nen_anh(x, qb, dct_ma_tran)
        assert do_sai_so(x, giai_nen_anh(dong_b, idct_ma_tran)) <= epsilon
    bao(f"Mệnh đề 11.35, ảnh mẫu 32 x 48 với epsilon = 8: thử q = 25, 15, 10, 5, 4 vượt ngưỡng, "
        f"q = 3 đạt ({da_thu[-1][1]:.2f}), {len(dong[3])} bit; q_beta đạt ngưỡng với epsilon = 6, 8, 12; "
        f"hai dạng DCT cho cùng F mũ trừ {so_o_hoa} ô có thương đúng bằng k + 1/2")
    # câu hỏi tự kiểm tra Mục 5: sai số không đơn điệu
    bang_le = {1: (0, 3.0), 2: (0, 11.0), 3: (0, 9.0)}
    q, _ = chon_he_so(None, 10, [1, 2, 3], lambda _x, q: q, lambda d: d, lambda _x, d: bang_le[d][1])
    tang_dan = next(q for q in sorted(bang_le) if bang_le[q][1] > 10) - 1
    assert q == 3 and tang_dan == 1
    assert 2 * 16 ** 4 == 131072 and 2 * 16 ** 3 == 8192
    assert 8 * 2 * 1_024_000 == 16_384_000 == 8 * 32 * 64000 and 8 * 2 * 8_192_000 == 131_072_000
    bao("Câu hỏi tự kiểm tra Mục 5: N = 16 cho 131072 và 8192 phép nhân; duyệt tăng dần dừng ở q = 1 khi sai số "
        "không đơn điệu, duyệt giảm dần trả q = 3; 8 lượt: 16 384 000 so với 131 072 000 phép nhân")


# ---------------------------------------------------------------------------
# Mục 6, tình huống, tóm tắt
# ---------------------------------------------------------------------------

def kiem_muc_6():
    x = CHUOI_TU_DIEN
    t = ma_hoa_lz77(x, 6, 4)
    assert t == [(0, 0, "a"), (1, 1, "b"), (3, 2, "c"), (5, 2, "c"), (3, 3, "b")] and len(t) * 14 == 70
    assert ma_hoa_lz77(x, 4096, 4) == t and max(d for d, _, _ in t) <= 5
    cap = ma_hoa_lz78(x)
    assert len(cap) * so_bit_cap(8) == 72
    ma = ma_hoa_lzw(x)
    assert len(ma) * 9 == 90 and sum(k < 256 for k in ma) == 7
    assert [tron(13 / len(t), 2), tron(13 / len(cap), 2), tron(13 / len(ma), 2)] == [2.6, 2.17, 1.3]
    assert 14 / 8 == 1.75 and 12 / 8 == 1.5 and 9 / 8 == 1.125
    ma_h = {"a": "0", "b": "10", "c": "11"}
    assert sum(len(ma_h[c]) for c in x) == 20
    bao("Ví dụ 11.12: LZ77 70 bit, LZ78 72 bit, LZW 90 bit (7 trong 10 mã là một ký tự); 2.6, 2.17, 1.3 ký tự "
        "mỗi đơn vị; Huffman 20 bit; mọi khoảng lùi <= 5, W = 6 cho cùng bộ ba như cửa sổ lớn")


def kiem_tinh_huong():
    assert 1000 * 11731 == 11_731_000 and tron(11_731_000 / 1e6, 1) == 11.7
    assert tron(1000 * 16_384_000 / 1e10, 1) == 1.6
    assert so_bit_bo_ba(4096, 15) == 24 and 64000 // 2 * 3 == 96000 and 96000 / 64000 == 1.5
    assert 64000 * 9 // 8 == 72000 and 100 * (72000 - 64000) / 64000 == 12.5
    assert 64000 * 4096 == 262_144_000 and tron(262_144_000 / 1e8, 1) == 2.6
    bao("Tình huống 11.1: 11.7 MB, 1.6e10 phép nhân; Tình huống 11.2: 32000 bộ ba 24 bit = 96000 byte (1.5 lần), "
        "LZSS 72000 byte (+12.5 %), nW = 2.6e8 phép so")


def kiem_tom_tat():
    t = ma_hoa_lz77("abcabcabcd", 6, 4)
    assert t == [(0, 0, "a"), (0, 0, "b"), (0, 0, "c"), (3, 4, "b"), (3, 1, "d")]
    assert min(4, 10 - 3 - 1) == 4 and giai_ma_lz77(t[:4]) == "abcabcab"
    y = list("abc")
    chep_tuan_tu(y, 3, 4)
    assert "".join(y) == "abcabca"
    assert 12 / 8 == 1.5 and BANG_NG[1][1] == 4.3
    Q = ma_tran_Q(1)
    assert Q[0][0] == 2 and Q[7][7] == 16 and sum(v * v for h in Q for v in h) == 5856
    assert tron(0.5 * math.sqrt(5856 / 64)) == 4.78 and tron(beta(1) + 0.5) == 5.28
    bao("Câu hỏi ôn cuối chương: abcabcabcd -> (0,0,a), (0,0,b), (0,0,c), (3,4,b), (3,1,d), chép được abcabca; "
        "hòa vốn LZW 12 bit 1.5; Q00 = 2, Q77 = 16, tổng Q^2 = 5856, beta(1) = 4.78, cận 5.28")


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


def khop_lzss(x, p, W, L):
    """Bài tập 11.9: độ khớp l(d) của mọi khoảng lùi tại p với cận min(L, n - p)."""
    g = min(L, len(x) - p)
    hang = {}
    for d in range(1, min(W, p) + 1):
        l = 0
        while l < g and x[p + l] == x[p + l - d]:
            l += 1
        hang[d] = l
    return hang


def tich_dem(X, Y, bo_dem):
    """Tích hai ma trận cỡ bất kỳ, đếm phép nhân."""
    bo_dem["phép nhân"] += len(X) * len(Y) * len(Y[0])
    return [[sum(X[i][k] * Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]


def kiem_tep_bai_tap():
    """Các số trong lời giải của tệp bài tập ../exercises.md và năm khối mã của mục Thực hành."""
    duong_dan = THU_MUC.parent / "exercises.md"
    if not duong_dan.exists():
        bao(f"Tệp bài tập: không có {duong_dan}, bỏ qua")
        return
    so_khoi = chay_khoi_thuc_hanh(duong_dan)
    assert so_khoi == 5, so_khoi
    # 11.7, 11.13
    y = list("abcd")
    chep_tuan_tu(y, 2, 9)
    assert "".join(y[4:]) == "cdcdcdcdc" and len(y) + 1 == 14 == 4 + 9 + 1
    nguon = [4 + j - 2 for j in range(1, 10)]                  # vị trí nguồn 1-gốc của bước j
    assert nguon == [2 + j for j in range(1, 10)] and [j for j in range(1, 10) if nguon[j - 1] > 4] == list(range(3, 10))
    z = list("abcd")
    chep_khoi(z, 2, 9)
    assert "".join(z) == "abcdcd" and 9 - (len(z) - 4) == 7
    # 11.8, 11.13
    x = CHUOI_LZ77
    assert x[2:8] == "caacab" and x[8:12] == "caba" and min(4, 15 - 8 - 1) == 4
    assert x[6:12] == "abcaba" and x[12:15] == "aac" and min(4, 15 - 12 - 1) == 2
    v8, v12 = vet_tim_khop(x, 8, 6, 4), vet_tim_khop(x, 12, 6, 4)
    assert [l for _, l, _ in v8] == [0, 0, 3, 0, 0, 2] and [l for _, l, _ in v12] == [2, 0, 1, 0, 0, 1]
    assert [c for _, _, c in v8] == [1, 1, 4, 1, 1, 3] and [c for _, _, c in v12] == [2, 1, 2, 1, 1, 2]
    bo_ba, tong, luot = dem_phep_so(x, 6, 4)
    assert [c for _, c, _ in luot] == [0, 2, 7, 11, 9] and tong == 29
    assert 11 <= min(6, 8) * (3 + 1) == 24 and 9 <= min(6, 12) * (2 + 1) == 18
    assert giai_ma_lz77(bo_ba[:4]) == "aacaacabcaba" and giai_ma_lz77(bo_ba) == x
    assert sum(l + 1 for _, l, _ in bo_ba) == 15
    # 11.9, 11.14
    muc, p, cac_hang = [], 0, []
    while p < len(x):
        hang = khop_lzss(x, p, 6, 4)
        l = max(hang.values(), default=0)
        d = min((dd for dd, ll in hang.items() if ll == l), default=0)
        cac_hang.append((p, l, sorted(dd for dd, ll in hang.items() if ll == l and l > 0)))
        if l >= 3:
            muc.append((0, d, l))
            p += l
        else:
            muc.append((1, x[p]))
            p += 1
    assert muc == [(1, "a"), (1, "a"), (1, "c"), (0, 3, 4), (1, "b"), (0, 3, 3), (1, "a"), (1, "a"), (1, "a"), (1, "c")]
    assert khop_lzss(x, 3, 6, 4) == {1: 0, 2: 1, 3: 4} and khop_lzss(x, 8, 6, 4)[6] == 2
    assert cac_hang[4:] == [(7, 0, []), (8, 3, [3]), (11, 1, [2, 5]), (12, 2, [1]), (13, 1, [1, 2, 4]), (14, 1, [6])]
    so_cap = sum(m[0] == 0 for m in muc)
    assert (so_cap, len(muc) - so_cap) == (2, 8) and 2 * (1 + 3 + 3) + 8 * (1 + 8) == 86 < 120 and 86 > 70
    assert 4 + 3 + 8 == 15
    # 11.10, 11.15
    x = CHUOI_TU_DIEN
    vet = vet_lz78(x)[6:]
    assert [(h[1], h[2]) for h in vet] == [(0, 1), (1, 2), (2, None), (0, 1), (1, 2), (2, 5), (5, None)]
    assert [h[3] for h in vet if h[3]] == [(2, "c"), (5, "b")] and vet[-1][5] == 0 and len(vet) == 7
    td = tu_dien_sau(ma_hoa_lz78(x))
    assert td["con"] == {(0, "a"): 1, (1, "b"): 2, (1, "a"): 3, (0, "c"): 4, (2, "c"): 5, (5, "b"): 6}
    la = [j for j in range(1, 7) if all(cha != j for cha, _ in td["nut"][1:])]
    assert la == [3, 4, 6]
    j, duong, ky_tu = 6, [], []
    while j:
        duong.append(j)
        j, c = td["nut"][j]
        ky_tu.append(c)
    assert duong == [6, 5, 2, 1] and ky_tu == ["b", "c", "b", "a"] and doc_cum(td, 6) == "abcb"
    cap = ma_hoa_lz78(x)
    assert giai_ma_lz78(cap[:4]) == "aabaac" and giai_ma_lz78(cap[:5]) == x[:9] and giai_ma_lz78(cap) == x
    assert [doc_cum(td, i) for i, _ in cap[4:]] == ["ab", "abc"]
    assert len(tu_dien_sau(cap[:5])["nut"]) == 6 and len(td["nut"]) == 7
    _, dem = dem_lz78(x)
    assert dem["tra_con"] == 6 + 7 == 13 and sum(len(doc_cum(td, j)) for j in range(1, 7)) == 13
    # 11.11, 11.16
    x = CHUOI_LZ77
    ma, hang, _ = vet_ma_hoa_lzw(x)
    assert ma == [97, 97, 99, 256, 258, 98, 260, 256, 257]
    assert [h[3] for h in hang[:-1]] == [(256, "aa"), (257, "ac"), (258, "ca"), (259, "aac"), (260, "cab"),
                                         (261, "bc"), (262, "caba"), (263, "aaa")]
    cum = [h[0] for h in hang]
    vi_tri = [1 + sum(len(w) for w in cum[:t]) for t in range(len(cum))]
    assert vi_tri == [1, 2, 3, 4, 6, 8, 9, 12, 14] and "".join(cum) == x
    y, hang_g = vet_giai_ma_lzw(ma)
    nc = [254 + t if t >= 2 else 256 for t in range(1, len(ma) + 1)]
    assert y == x and all(k < n for k, n in zip(ma, nc)) and all(h[3] == "đã có" for h in hang_g)
    assert [t for t in range(1, len(ma) + 1) if ma[t - 1] == nc[t - 1] - 1] == [5, 7]
    assert [h[2] for h in hang_g[1:]] == [h[3] for h in hang[:-1]]
    assert x[0:7] == "aac" + "aac" + "a" and x[11:14] == "a" + "a" + "a"
    assert not any(cum[t] == cum[t - 1] + cum[t - 1][0] for t in range(1, len(cum)))
    # 11.12, 11.17
    A = dich_muc(KHOI_CHEETAH)
    m_h, m_w = 200, 320
    m = m_h * m_w
    assert (2 * m * m, m * (m_h + m_w), 128 * m, 16 * m) == (8_192_000_000, 33_280_000, 8_192_000, 1_024_000)
    assert m_h * m_w * m_w == 20_480_000 and m_h * m_w * m_h == 12_800_000 and 20_480_000 + 12_800_000 == 33_280_000
    assert m // 64 == 1000 == 25 * 40 and (m_h + m_w) / 16 == 32.5 and 8 * m_w == 2560
    bo_dem = BoDem()
    nho_h, nho_w = 16, 24                                     # đếm hai tích trên một ảnh nhỏ
    anh = [[(i * 7 + j * 3) % 256 - 128 for j in range(nho_w)] for i in range(nho_h)]
    T_h = [[1.0] * nho_h for _ in range(nho_h)]
    T_w = [[1.0] * nho_w for _ in range(nho_w)]
    tich_dem(T_h, tich_dem(anh, T_w, bo_dem), bo_dem)
    assert bo_dem["phép nhân"] == nho_h * nho_w * (nho_h + nho_w)
    F = dct_khoi(A)
    E = sum(a * a for h in A for a in h)
    assert tron(34596 / E, 3) == 0.798 and tron(100 * sum(F[u][v] ** 2 for u in range(8) for v in range(8) if u + v >= 8) / E, 1) == 4.6
    F_mu = luong_tu(F, 2)
    assert F_mu[7] == [0] * 8 and sum(h != 0 for hang in F_mu for h in hang) == 30
    khac_0 = [sum(1 for u in range(8) for v in range(8) if u + v == s and F_mu[u][v]) for s in range(15)]
    assert sum(khac_0[:7]) == 22 and sum(khac_0[7:]) == 8 and khac_0[12:] == [0, 0, 0]
    assert [min(s + 1, 15 - s) for s in range(15)] == [sum(1 for u in range(8) for v in range(8) if u + v == s) for s in range(15)]
    assert sum(min(s + 1, 15 - s) for s in range(7)) == 28 and 64 - 28 == 36
    assert so_phep_nhan(dct_khoi, A) == 8192 and so_phep_nhan(dct_ma_tran, A) == 1024 and tron(beta(2)) == 9.10
    bao("Tệp bài tập: năm khối mã của mục Thực hành in khớp; 11.7, 11.13 (cdcdcdcdc + e, bước 3-9 đọc ô vừa ghi; "
        "chép khối thiếu 7 ký tự), 11.8, 11.13 (hai bảng l(d); 11 và 9 phép so, 0 + 2 + 7 + 11 + 9 = 29), "
        "11.9, 11.14 (mười mục LZSS, bảng các p, 86 bit), 11.10, 11.15 (vết từ x7, cây, ĐỌC-CỤM(6) qua 6, 5, 2, 1; "
        "13 phép tra con), 11.11, 11.16 (chín mã, tám mục, vị trí cụm, next_code = 254 + t, t = 5, 7 sát next_code; "
        "không cặp cụm nào dạng w w[0]), 11.12, 11.17 (8 192 000 000, 33 280 000, 8 192 000, 1 024 000; 1000 và 32.5; "
        "đếm m(m_h + m_w) trên ảnh nhỏ; 22 trong 28 và 8 trong 36 hệ số khác 0)")


if __name__ == "__main__":
    duong_dan = THU_MUC.parent / "lecture-note.md"
    if "--ghi-chu" in sys.argv:
        duong_dan = Path(sys.argv[sys.argv.index("--ghi-chu") + 1])
    kiem_trung_ghi_chu(duong_dan)
    kiem_mo_dau()
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_muc_6()
    kiem_tinh_huong()
    kiem_tom_tat()
    kiem_tep_bai_tap()
    print("Mọi phép kiểm của Bài 11 đều đạt.")
