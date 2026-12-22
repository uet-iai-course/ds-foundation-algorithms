# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 05 bằng các hàm của gói.

Chạy: python3 check_practice.py      (in từng phép kiểm)
      python3 check_practice.py -q   (chỉ in dòng kết luận)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số làm tròn so bằng round().
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
import random
import sys
from fractions import Fraction as F

from du_lieu import (PHAN_TU, bon_tap_dac_trung, ma_tran_dac_trung, bieu_dien_theo_hang,
                     hang_bon_tap, hai_hoan_vi, hoan_vi_thu_ba, ba_ham_bam_hang, tap_tam_hang,
                     hang_tu_tap, ma_tran_hinh_3_6, ham_hinh_3_6, CAU_TOUCH_DOWN, CAU_TOUCHDOWN,
                     CAU_TIN, CAU_QUANG_CAO, TU_DUNG)
from shingle import (tao_tap_shingle, chuan_hoa_khoang_trang, tao_tap_ma, jaccard, so_cua_so,
                     tao_tap_shingle_co_dem, tao_tap_ma_co_dem, ma_chi_so, jaccard_da_tap,
                     shingle_tu_dung)
from minhash import (minhash, chu_ky_hoan_vi, uoc_luong_jaccard, chu_ky_hoan_vi_co_dem,
                     uoc_luong_phan_so, moi_hoan_vi, dem_trung, xac_suat_trung,
                     phan_phoi_uoc_luong, ky_vong_phuong_sai)
from quet_hang import (cap_nhat_hang, tinh_chu_ky, tinh_chu_ky_theo_nhom, uoc_luong_bo_vo_cuc,
                       sig_theo_dinh_nghia, cot, tinh_chu_ky_co_dem, hang_tu_ma_tran_co_dem,
                       tinh_chu_ky_theo_nhom_co_dem, vet_tinh_chu_ky, la_hoan_vi,
                       thu_tu_cam_sinh, doi_ve_phan_tu, ky_vong_theo_moi_song_anh)
from mapreduce_chu_ky import (cong_viec_mapreduce, map_chu_ky, map_theo_hang, reduce_min,
                              ghep_chu_ky, so_cap_trung_gian)
from bo_dem import BoDem

IN = "-q" not in sys.argv
INF = math.inf
CAP_TRIEU = 10 ** 6 * (10 ** 6 - 1) // 2           # số cặp của kho một triệu tài liệu
N = 256                                             # độ dài chữ ký của kho (Ví dụ 05.2)


def bao(noi_dung):
    if IN:
        print(noi_dung)


def xap_xi(x, gia_tri, sai_so_tuong_doi=0.01):
    """x bằng gia_tri trong sai số tương đối (cho các số viết a·10^b của ghi chú)."""
    return abs(x - gia_tri) <= sai_so_tuong_doi * abs(gia_tri)


def bo_dau(D):
    return D.replace(" ", "")


def chuoi_ngau_nhien(rng, do_dai, bang_chu="abc"):
    return "".join(rng.choice(bang_chu) for _ in range(do_dai))


def thay_ky_tu(rng, D, bang_chu="abcd"):
    p = rng.randrange(len(D))
    return D[:p] + rng.choice(bang_chu) + D[p + 1:]


# ---------------------------------------------------------------------------

def kiem_tien_quyet():
    # câu hỏi ôn nhanh
    assert jaccard({1, 2, 3, 4}, {2, 3, 5, 7}) == F(1, 3)
    assert CAP_TRIEU == 499_999_500_000
    giay = CAP_TRIEU * 1e-6
    assert giay == 499_999.5 and round(giay / 86_400, 2) == 5.79
    p = F(2, 3)
    assert p * (1 - p) == F(2, 9)
    bao("Tiên quyết: Jaccard 1/3; 499 999 500 000 cặp, 499 999.5 giây, 5.79 ngày; Var(I) = 2/9")


def kiem_muc_1():
    # mở mục: 50 000 phần tử mỗi tập, 10^5 phép so một cặp, 5·10^16 cả kho
    assert 50_000 + 50_000 == 10 ** 5 and xap_xi(CAP_TRIEU * 10 ** 5, 5e16)
    # Ví dụ 05.1
    D, D2 = "abcdabd", "abcxabd"
    assert set(D) == set("abcd") and jaccard(set(D), set(D2)) == F(4, 5)
    assert jaccard({D}, {D2}) == 0
    A, B = tao_tap_shingle(D, 2), tao_tap_shingle(D2, 2)
    assert [D[j:j + 2] for j in range(6)] == ["ab", "bc", "cd", "da", "ab", "bd"]
    assert A == {"ab", "bc", "cd", "da", "bd"} and B == {"ab", "bc", "cx", "xa", "bd"}
    assert A & B == {"ab", "bc", "bd"} and len(A | B) == 5 + 5 - 3 == 7 and jaccard(A, B) == F(3, 7)
    A3, B3 = tao_tap_shingle(D, 3), tao_tap_shingle(D2, 3)
    assert len(A3 & B3) == 2 and len(A3 | B3) == 8 and jaccard(A3, B3) == F(1, 4)
    # Ví dụ 05.2: kho một triệu tài liệu
    assert xap_xi(CAP_TRIEU, 5e11) and xap_xi(CAP_TRIEU * 10 ** 5, 5e16)
    # một phép so một nano giây: 5·10^7 giây, khoảng 579 ngày
    assert xap_xi(CAP_TRIEU * 10 ** 5 * 1e-9, 5e7) and round(CAP_TRIEU * 10 ** 5 * 1e-9 / 86_400) == 579
    # chữ ký n = 256: 1,28·10^14 phép so, 1,28·10^5 giây, khoảng 1,48 ngày
    assert xap_xi(CAP_TRIEU * N, 1.28e14) and xap_xi(CAP_TRIEU * N * 1e-9, 1.28e5)
    assert round(CAP_TRIEU * N * 1e-9 / 86_400, 2) == 1.48
    assert N * 4 == 1_024 and xap_xi(10 ** 6 * 1_024, 1e9, 0.03)
    # câu hỏi tự kiểm tra Mục 1
    assert A3 - B3 == {"bcd", "cda", "dab"} and B3 - A3 == {"bcx", "cxa", "xab"}
    assert A3 & B3 == {"abc", "abd"}
    cap = 10 ** 4 * 9_999 // 2
    assert cap == 49_995_000 and 2 * (2_000 - 5 + 1) == 3_992
    assert xap_xi(cap * 3_992, 2e11) and xap_xi(cap * 200, 1e10) and 3_992 / 200 == 19.96
    assert tao_tap_shingle("ab", 2) == {"ab"} and tao_tap_shingle("ba", 2) == {"ba"}
    bao("Mục 1: Ví dụ 05.1 cho 4/5, 0, 3/7, 1/4; Ví dụ 05.2 cho 5·10^16 phép so (579 ngày), "
        "1.28·10^14 phép so (1.48 ngày), 1 024 byte mỗi chữ ký; câu hỏi tự kiểm tra: 49 995 000 cặp, tỷ số 19.96")


def kiem_muc_2():
    D, D2 = "abcdabd", "abcxabd"
    # Định nghĩa 05.3 và đoạn sau
    assert so_cua_so(7, 2) == 6 and len(tao_tap_shingle(D, 2)) == 5
    assert so_cua_so(3, 5) == 0 and tao_tap_shingle("abc", 5) == set()
    assert tao_tap_shingle(D, 1) == set(D) and tao_tap_shingle(D, 7) == {D}
    # Ví dụ 05.3: cửa sổ chứa vị trí p = 3
    p, k, l = 3, 2, 7
    assert (max(0, p - k + 1), min(p, l - k)) == (2, 3)
    A, B = tao_tap_shingle(D, 2), tao_tap_shingle(D2, 2)
    assert A - B == {"cd", "da"} and B - A == {"cx", "xa"} and jaccard(A, B) == F(3, 7)
    # Mệnh đề 05.4: cận đúng bằng 3/7 ở Ví dụ 05.3; (c) abab và baba
    assert F(len(A) - k, len(A) + k) == F(3, 7)
    assert tao_tap_shingle("abab", 2) == tao_tap_shingle("baba", 2) == {"ab", "ba"}
    # Mệnh đề 05.4 (a), (b) trên chuỗi ngẫu nhiên; câu hỏi tự kiểm tra 3: hai phép thay
    rng = random.Random(5)
    for _ in range(3_000):
        l, k = rng.randint(1, 14), rng.randint(1, 5)
        D1 = chuoi_ngau_nhien(rng, l)
        A = tao_tap_shingle(D1, k)
        assert len(A) <= so_cua_so(l, k)
        if l < k:
            continue
        D1b = thay_ky_tu(rng, D1)
        B = tao_tap_shingle(D1b, k)
        assert len(A - B) <= k and len(B - A) <= k and jaccard(A, B) >= F(len(A) - k, len(A) + k)
        B2 = tao_tap_shingle(thay_ky_tu(rng, D1b), k)
        assert len(A - B2) <= 2 * k and len(B2 - A) <= 2 * k
        assert jaccard(A, B2) >= F(len(A) - 2 * k, len(A) + 2 * k)
    # câu hỏi tự kiểm tra 1: chèn một ký tự phá tới k - 1 phần tử, tạo tới k phần tử
    for _ in range(3_000):
        l, k = rng.randint(1, 14), rng.randint(1, 5)
        D1 = chuoi_ngau_nhien(rng, l)
        p = rng.randint(0, l)
        D1c = D1[:p] + rng.choice("abcd") + D1[p:]
        A, Ac = tao_tap_shingle(D1, k), tao_tap_shingle(D1c, k)
        assert len(A - Ac) <= max(0, k - 1) and len(Ac - A) <= k
        if A:
            assert jaccard(A, Ac) >= F(len(A) - k, len(A) + k)
    # Ví dụ 05.4 và Mệnh đề 05.6: w lượt cắt, wk ký tự đọc
    S, dem = tao_tap_shingle_co_dem(D, 2)
    assert S == {"ab", "bc", "cd", "da", "bd"} and dem["cắt cửa sổ"] == 6 and dem["ký tự đọc"] == 12
    for l, k in ((7, 2), (7, 3), (3, 5), (20, 4)):
        D1 = chuoi_ngau_nhien(rng, l)
        S, dem = tao_tap_shingle_co_dem(D1, k)
        w = so_cua_so(l, k)
        assert dem["cắt cửa sổ"] == w and dem["ký tự đọc"] == w * k and len(S) <= w
        assert S == {D1[j:j + k] for j in range(w)}
    # tài liệu 50 000 ký tự, k = 9
    w = so_cua_so(50_000, 9)
    assert w == 49_992 and w * 9 == 449_928 and round(449_928 / 50_000) == 9
    # Bài tập 05.1
    D3 = "abcdabc"
    assert tao_tap_shingle(D3, 2) == {"ab", "bc", "cd", "da"}
    assert jaccard(tao_tap_shingle(D, 2), tao_tap_shingle(D3, 2)) == F(4, 5) > F(3, 7)
    assert tao_tap_shingle(D, 3) == {"abc", "bcd", "cda", "dab", "abd"}
    assert tao_tap_shingle(D3, 3) == {"abc", "bcd", "cda", "dab"}
    assert jaccard(tao_tap_shingle(D, 3), tao_tap_shingle(D3, 3)) == F(4, 5)
    assert F(5 - 3, 5 + 3) == F(1, 4)
    can = F(49_992 - 9, 49_992 + 9)
    assert can == F(49_983, 50_001) and round(float(can), 5) == 0.99964
    assert 1 - can == F(18, 50_001) == F(2 * 9, 49_992 + 9)
    # câu hỏi tự kiểm tra Mục 2
    S_chen = tao_tap_shingle("abcxdabd", 2)
    assert S_chen == {"ab", "bc", "cx", "xd", "da", "bd"}
    A = tao_tap_shingle(D, 2)
    assert len(S_chen & A) == 4 and len(S_chen | A) == 7 and jaccard(S_chen, A) == F(4, 7)
    assert A - S_chen == {"cd"} and S_chen - A == {"cx", "xd"} and F(4, 7) >= F(3, 7)
    assert [D[j:j + 2] for j in range(6)].count("ab") == 2
    bao("Mục 2: w = 6, năm shingle, Ví dụ 05.3, Mệnh đề 05.4 trên 3 000 chuỗi ngẫu nhiên, "
        "6 lượt cắt và 12 ký tự đọc; 49 992 lượt, 449 928 ký tự; Bài tập 05.1: 4/5, 3/7, 1/4, "
        "49983/50001 ≈ 0.99964; chèn ký tự: 4/7")


def kiem_muc_3():
    # mở mục: ab␣ab và ab␣␣↵ab
    A, B = tao_tap_shingle("ab ab", 2), tao_tap_shingle("ab  \nab", 2)
    assert A == {"ab", "b ", " a"} and len(B) == 5
    assert sum(1 for s in B if "  " in s or "\n" in s) == 3 and jaccard(A, B) == F(1, 3)
    assert chuan_hoa_khoang_trang("ab  \nab") == "ab ab"
    # Ví dụ 05.5
    assert len(CAU_TOUCH_DOWN) == len(CAU_TOUCHDOWN) == 34
    A, B = tao_tap_shingle(CAU_TOUCH_DOWN, 9), tao_tap_shingle(CAU_TOUCHDOWN, 9)
    assert len(A) == len(B) == 34 - 9 + 1 == 26 and jaccard(A, B) == 0
    A, B = tao_tap_shingle(bo_dau(CAU_TOUCH_DOWN), 9), tao_tap_shingle(bo_dau(CAU_TOUCHDOWN), 9)
    assert (len(bo_dau(CAU_TOUCH_DOWN)), len(bo_dau(CAU_TOUCHDOWN))) == (28, 30)
    assert (len(A), len(B)) == (20, 22) and A & B == {"touchdown"} and len(A | B) == 41
    assert jaccard(A, B) == F(1, 41) and round(1 / 41, 3) == 0.024
    # Nhận xét 05.7
    assert 27 ** 5 == 14_348_907 and xap_xi(27 ** 9, 7.6e12) and 2 ** 32 == 4_294_967_296
    assert 20 ** 4 == 160_000 and xap_xi(20 ** 4 / 2 ** 32, 3.7e-5)
    # Ví dụ 05.6
    g = ma_chi_so("ab \n")
    S, dem = tao_tap_ma_co_dem("ab  \nab", 2, g)
    assert S == {1, 6, 8} and dem["băm"] == 4 and tao_tap_ma("ab ab", 2, g) == {1, 6, 8}
    assert [g(s) for s in ("ab", "b ", " a")] == [1, 6, 8]
    assert {g(s) for s in tao_tap_shingle("ab  \nab", 2)} == {1, 6, 10, 11, 12}
    assert [g(s) for s in ("  ", " \n", "\na")] == [10, 11, 12]
    # Ví dụ 05.7: một lần trùng mã
    S, T = {"ab", "bc", "cd"}, {"ab"}
    g7 = {"ab": 0, "bc": 0, "cd": 1}.get
    assert jaccard(S, T) == F(1, 3) and jaccard({g7(s) for s in S}, {g7(s) for s in T}) == F(1, 2)
    # Mệnh đề 05.9(a): g đơn ánh giữ Jaccard, trên các cặp tập ngẫu nhiên
    rng = random.Random(9)
    for _ in range(500):
        S = tao_tap_shingle(chuoi_ngau_nhien(rng, rng.randint(2, 12)), 2)
        T = tao_tap_shingle(chuoi_ngau_nhien(rng, rng.randint(2, 12)), 2)
        ma = {s: rng.random() for s in S | T}            # đơn ánh với xác suất 1
        assert len(set(ma.values())) == len(S | T)
        assert jaccard({ma[s] for s in S}, {ma[s] for s in T}) == jaccard(S, T)
    # Mệnh đề 05.9(b): kỳ vọng số cặp trùng mã khi g đều, đếm trên mọi hàm g
    for m, Bk in ((3, 4), (4, 3), (2, 5)):
        tong = sum(sum(1 for a, b in itertools.combinations(gia_tri, 2) if a == b)
                   for gia_tri in itertools.product(range(Bk), repeat=m))
        assert F(tong, Bk ** m) == F(m * (m - 1), 2 * Bk)
    m = 2 * 49_992
    assert m == 99_984 and round(m * (m - 1) / (2 * 2 ** 32), 2) == 1.16 and xap_xi(1 / m, 1e-5)
    assert 4 * 49_992 == 199_968
    # Bài tập 05.2
    assert 20 ** 7 == 1_280_000_000 < 2 ** 32 < 20 ** 8 == 25_600_000_000
    assert min(k for k in range(1, 20) if 20 ** k > 2 ** 32) == 8
    assert so_cua_so(2_000, 5) == 1_996 and 4 * 1_996 == 7_984
    S, T = {"ab", "bc"}, {"cd", "de"}
    gc = {"ab": 0, "cd": 0, "bc": 1, "de": 2}
    assert jaccard(S, T) == 0 and jaccard({gc[s] for s in S}, {gc[s] for s in T}) == F(1, 3)
    # câu hỏi tự kiểm tra Mục 3
    idx = {x: i for i, x in enumerate("abcdx")}
    g5 = lambda s: (5 * idx[s[0]] + idx[s[1]]) % 7
    MA, MB = tao_tap_ma("abcdabd", 2, g5), tao_tap_ma("abcxabd", 2, g5)
    assert MA == MB == {0, 1, 6} and jaccard(MA, MB) == 1
    assert [g5(s) for s in ("ab", "bc", "cd", "da", "bd", "cx", "xa")] == [1, 0, 6, 1, 1, 0, 6]
    sai_thu_tu = {chuan_hoa_khoang_trang(s) for s in tao_tap_shingle("ab  \nab", 2)}
    assert sai_thu_tu == {"ab", "b ", " ", " a"} and " " in sai_thu_tu
    assert round(math.sqrt(2 ** 33)) == 92_682
    bao("Mục 3: chuẩn hóa nâng Jaccard từ 1/3 lên 1; touchdown 0 và 1/41 ≈ 0.024; 27^5 = 14 348 907, "
        "20^4 = 160 000; Ví dụ 05.6 cho {1, 6, 8}; trùng mã 1/3 → 1/2; Mệnh đề 05.9 (a) trên 500 cặp, "
        "(b) đếm đủ; 1.16 cặp trùng; 199 968 byte; Bài tập 05.2: k = 8, 1 996 cửa sổ, 7 984 byte, 0 → 1/3; "
        "mã mod 7 cho Jaccard 1; m ≈ 92 682")


def kiem_muc_4():
    S1, S2, S3, S4 = cac_tap = bon_tap_dac_trung()
    # Ví dụ 05.8: Jaccard sáu cặp
    J = {(a + 1, b + 1): jaccard(cac_tap[a], cac_tap[b]) for a, b in itertools.combinations(range(4), 2)}
    assert J == {(1, 2): 0, (1, 3): F(1, 4), (1, 4): F(2, 3), (2, 3): 0, (2, 4): F(1, 3), (3, 4): F(1, 5)}
    # Định nghĩa 05.11: ma trận đặc trưng, L = 9, RC = 20
    M = ma_tran_dac_trung(cac_tap)
    assert M == [[1, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 1], [0, 0, 1, 0]]
    assert sum(map(sum, M)) == 9 and len(M) * len(M[0]) == 20
    assert hang_bon_tap() == [(0, [0, 3]), (1, [2]), (2, [1, 3]), (3, [0, 2, 3]), (4, [2])]
    # Ví dụ 05.9: ba loại hàng của S1, S4
    loai = ["X" if u in S1 and u in S4 else "Y" if u in S1 or u in S4 else "Z" for u in PHAN_TU]
    assert loai == ["X", "Z", "Y", "X", "Z"] and F(2, 2 + 1) == J[(1, 4)]
    # Ví dụ 05.10, Định nghĩa 05.12
    pi = ["b", "e", "a", "d", "c"]
    assert [minhash(S, pi) for S in cac_tap] == ["a", "c", "b", "a"]
    # Ví dụ 05.11: hai hoán vị, 15 phép kiểm tra thuộc tập
    chu_ky, dem = chu_ky_hoan_vi_co_dem(cac_tap, hai_hoan_vi())
    assert chu_ky == chu_ky_hoan_vi(cac_tap, hai_hoan_vi()) == [["a", "d"], ["c", "c"], ["e", "d"], ["a", "d"]]
    assert dem["kiểm tra thuộc tập"] == 15
    uoc = {(a + 1, b + 1): uoc_luong_phan_so(chu_ky[a], chu_ky[b])
           for a, b in itertools.combinations(range(4), 2)}
    assert uoc == {(1, 4): 1, (1, 3): F(1, 2), (3, 4): F(1, 2), (2, 4): 0, (1, 2): 0, (2, 3): 0}
    assert uoc_luong_jaccard(chu_ky[0], chu_ky[3]) == 1.0
    assert uoc_luong_jaccard(["a", "b"], ["b", "a"]) == 0.0
    # Định lý 05.16 trên mọi cặp tập con của U, đếm đủ 120 hoán vị; Ví dụ 05.12
    cac_pi = moi_hoan_vi(PHAN_TU)
    assert len(cac_pi) == 120
    tap_con = [set(c) for k in range(6) for c in itertools.combinations(PHAN_TU, k)]
    for S, T in itertools.product(tap_con, repeat=2):
        if S | T:
            assert F(dem_trung(S, T, cac_pi), 120) == jaccard(S, T)
    dem_cap = [dem_trung(cac_tap[a], cac_tap[b], cac_pi) for a, b in itertools.combinations(range(4), 2)]
    assert dem_cap == [0, 30, 80, 0, 40, 24]
    assert sum(1 for p in cac_pi if minhash(S1 | S4, p) == "a") == 40
    # Ví dụ 05.12: 10 cách chọn vị trí, 4 thứ tự có a hoặc d trước, 2 cách xếp b, e
    thu_tu_acd = list(itertools.permutations("acd"))
    assert math.comb(5, 3) == 10 and len(thu_tu_acd) == 6
    assert sum(1 for t in thu_tu_acd if t[0] in "ad") == 4 and 10 * 4 * 2 == 80
    # Bổ đề 05.15: mỗi phần tử của A đứng đầu A trong 120/|A| hoán vị
    for A in tap_con:
        if A:
            for u in A:
                assert sum(1 for p in cac_pi if minhash(A, p) == u) * len(A) == 120
    # hai giả thiết của Định lý 05.16
    co_dinh = ["a", "b", "c", "d", "e"]
    assert minhash(S1, co_dinh) == "a" and minhash(S3, co_dinh) == "b"
    assert all(minhash(set(), p) == minhash(set(), p) == INF for p in cac_pi)
    # Mệnh đề 05.17, 05.18: phân phối chính xác của ước lượng
    for (a, b), n in itertools.product(itertools.combinations(range(4), 2), (1, 2, 3, 5)):
        s = J[(a + 1, b + 1)]
        E, V = ky_vong_phuong_sai(phan_phoi_uoc_luong(cac_tap[a], cac_tap[b], cac_pi, n))
        assert E == s and V == s * (1 - s) / n
    # liệt kê đủ 120^2 cặp hoán vị cho S1, S4 với n = 2
    I = [minhash(S1, p) == minhash(S4, p) for p in cac_pi]
    gia_tri = [F(x + y, 2) for x in I for y in I]
    E = sum(gia_tri) / len(gia_tri)
    assert E == F(2, 3) and sum((x - E) ** 2 for x in gia_tri) / len(gia_tri) == F(1, 9)
    # cùng một hoán vị cho mọi tọa độ: phương sai s(1 - s), không giảm theo n
    assert sum((F(int(x)) - E) ** 2 for x in I) / 120 == F(2, 9)
    # Hệ quả 05.19, Ví dụ 05.13
    s = F(2, 3)
    assert s * (1 - s) == F(2, 9) and F(2, 9) / N == F(1, 1_152)
    assert round(math.sqrt(1 / 1_152), 3) == 0.029
    assert 1 / (2 * math.sqrt(N)) == 1 / 32 and round(1 / 32, 3) == 0.031
    assert all(x * (1 - x) <= F(1, 4) for x in (F(k, 100) for k in range(101)))
    # Mệnh đề 05.20 trên bốn tập: nC lời gọi, tới nRC phép kiểm tra
    assert dem["kiểm tra thuộc tập"] <= 2 * 5 * 4
    _, dem_xau = chu_ky_hoan_vi_co_dem([{"e"}], [["a", "b", "c", "d", "e"]])
    assert dem_xau["kiểm tra thuộc tập"] == 5
    # Nhận xét 05.21
    assert round(1 / (2 * math.sqrt(128)), 3) == 0.044
    # Bài tập 05.3
    pi3 = hoan_vi_thu_ba()
    assert [minhash(S, pi3) for S in cac_tap] == ["a", "c", "e", "c"]
    chu_ky3 = chu_ky_hoan_vi(cac_tap, hai_hoan_vi() + [pi3])
    assert chu_ky3 == [["a", "d", "a"], ["c", "c", "c"], ["e", "d", "e"], ["a", "d", "c"]]
    assert uoc_luong_phan_so(chu_ky3[0], chu_ky3[3]) == F(2, 3) == J[(1, 4)]
    assert uoc_luong_phan_so(chu_ky3[1], chu_ky3[3]) == F(1, 3) == J[(2, 4)]
    assert uoc_luong_phan_so(chu_ky3[0], chu_ky3[2]) == F(1, 3)
    E, V = ky_vong_phuong_sai(phan_phoi_uoc_luong(S1, S3, cac_pi, 3))
    assert (E, V) == (F(1, 4), F(1, 16))
    # Bài tập 05.4
    n_a = min(n for n in range(1, 10_000) if F(2, 9) / n <= F(4, 10_000))
    n_b = min(n for n in range(1, 10_000) if 4 * n * F(4, 10_000) >= 1)
    assert (n_a, n_b) == (556, 625) and round(float(F(2, 9) / F(4, 10_000)), 1) == 555.6
    assert round(math.sqrt(2 / 9 / 556), 5) == 0.01999 and round(math.sqrt(2 / 9 / 555), 5) == 0.02001
    # câu hỏi tự kiểm tra Mục 4
    assert uoc_luong_jaccard(["a", "b", "c"], ["b", "c", "a"]) == 0.0
    assert jaccard({"a", "b", "c"}, {"b", "c", "a"}) == 1
    assert math.sqrt(0.25 / N) == 0.5 / 16 == 1 / 32 == 0.03125 == 1 / (2 * math.sqrt(N))
    # đoạn cuối mục: lưu hoán vị tường minh
    assert 2 ** 32 * 4 == 17_179_869_184 and round(2 ** 32 * 4 / 1e10, 1) == 1.7
    assert N * 2 ** 32 * 4 == 2 ** 42 and xap_xi(2 ** 42, 4.4e12)
    bao("Mục 4: Jaccard sáu cặp; L = 9, RC = 20; Ví dụ 05.10, 05.11 (15 phép kiểm tra thuộc tập); "
        "Định lý 05.16 trên mọi cặp tập con với 120 hoán vị, 0, 30, 80, 0, 40, 24; "
        "E = s, Var = s(1 - s)/n chính xác; n = 256: Var = 1/1152, 0.029, cận 1/32; Bài tập 05.3, 05.4: 556 và 625; "
        "2^42 byte cho 256 hoán vị")


def kiem_muc_5():
    cac_tap = bon_tap_dac_trung()
    hang = hang_bon_tap()
    f1, f2, f3 = ba_ham_bam_hang()
    M = ma_tran_dac_trung(cac_tap)
    # Ví dụ 05.14
    assert [f1(r) for r in range(5)] == [1, 2, 3, 4, 0] and [f2(r) for r in range(5)] == [1, 4, 2, 0, 3]
    assert thu_tu_cam_sinh(f1, PHAN_TU) == hai_hoan_vi()[0]
    assert thu_tu_cam_sinh(f2, PHAN_TU) == hai_hoan_vi()[1]
    assert min(f1(0), f1(3)) == 1 == f1(0)
    # Ví dụ 05.15: vết từng lượt và 18 phép so để giữ giá trị nhỏ hơn
    vet, _ = vet_tinh_chu_ky(hang, [f1, f2], 4)
    assert [(r, tuple(v)) for r, v, _, _ in vet] == [(0, (1, 1)), (1, (2, 4)), (2, (3, 2)), (3, (4, 0)), (4, (0, 3))]
    assert [S for *_, S in vet] == [
        [[1, INF, INF, 1], [1, INF, INF, 1]],
        [[1, INF, 2, 1], [1, INF, 4, 1]],
        [[1, 3, 2, 1], [1, 2, 4, 1]],
        [[1, 3, 2, 1], [0, 2, 0, 0]],
        [[1, 3, 0, 1], [0, 2, 0, 0]]]
    SIG, dem = tinh_chu_ky_co_dem(hang, [f1, f2], 4)
    assert SIG == tinh_chu_ky(hang, [f1, f2], 4) == [[1, 3, 0, 1], [0, 2, 0, 0]]
    assert dem["phép so"] == 2 * 9 == 18
    assert doi_ve_phan_tu(SIG[0], f1, PHAN_TU) == ["a", "c", "e", "a"]
    assert doi_ve_phan_tu(SIG[1], f2, PHAN_TU) == ["d", "c", "d", "d"]
    assert [list(x) for x in zip(*[doi_ve_phan_tu(SIG[i], f, PHAN_TU) for i, f in enumerate((f1, f2))])] \
        == chu_ky_hoan_vi(cac_tap, hai_hoan_vi())
    # Mệnh đề 05.24, Hệ quả 05.25: so với định nghĩa, mọi thứ tự hàng, chia khối
    rng = random.Random(24)
    for _ in range(300):
        R, C, n = rng.randint(1, 9), rng.randint(1, 5), rng.randint(1, 4)
        Mn = [[1 if rng.random() < 0.4 else 0 for _ in range(C)] for _ in range(R)]
        cac_f = [(lambda a, b: lambda r: (a * r + b) % R)(rng.randint(0, R), rng.randint(0, R)) for _ in range(n)]
        hang_n = bieu_dien_theo_hang(Mn)
        dung = sig_theo_dinh_nghia(Mn, cac_f)
        assert tinh_chu_ky(hang_n, cac_f, C) == dung
        tron = hang_n[:]
        rng.shuffle(tron)
        assert tinh_chu_ky(tron, cac_f, C) == dung
        cat = rng.randint(0, len(tron))
        A, B = tinh_chu_ky(tron[:cat], cac_f, C), tinh_chu_ky(tron[cat:], cac_f, C)
        assert [[min(x, y) for x, y in zip(a, b)] for a, b in zip(A, B)] == dung
    # khởi tạo bằng 0 thay +vô cực: mọi ô giữ 0, mọi cặp có ước lượng 1
    SIG0 = [[0] * 4 for _ in range(2)]
    for r, K in hang:
        cap_nhat_hang(SIG0, [f1(r), f2(r)], K)
    assert SIG0 == [[0] * 4, [0] * 4] and uoc_luong_jaccard(cot(SIG0, 0), cot(SIG0, 1)) == 1.0
    # Mệnh đề 05.26, Ví dụ 05.16: 36 với biểu diễn theo hàng, 56 với ma trận đầy đủ
    assert sum(dem.values()) == 8 + 10 + 18 == 36
    dem_day_du = BoDem()
    hang_doc = hang_tu_ma_tran_co_dem(M, dem_day_du)
    _, dem2 = tinh_chu_ky_co_dem(hang_doc, [f1, f2], 4)
    assert hang_doc == hang and dem_day_du["đọc ô"] == 20 and sum(dem2.values()) + 20 == 56
    # Mục 5.3, Mệnh đề 05.27
    assert [(2 * r) % 4 for r in range(4)] == [0, 2, 0, 2]
    for R in range(2, 31):
        for alpha in range(-R, 2 * R):
            for beta in (0, 1, R - 1):
                assert la_hoan_vi(alpha, beta, R) == (math.gcd(alpha, R) == 1)
    assert all(la_hoan_vi(a, 7, 2 ** 8) == (a % 2 == 1) for a in range(2 ** 8))
    # Nhận xét 05.28: họ 20 hàm affine trên R = 5
    ho = [(a, b) for a in range(1, 5) for b in range(5)]
    assert len(ho) == 20 and all(la_hoan_vi(a, b, 5) for a, b in ho)
    dem_ho = {}
    for (c1, c2) in itertools.combinations(range(4), 2):
        dem_ho[(c1 + 1, c2 + 1)] = sum(
            1 for a, b in ho
            if (lambda S: S[0][c1] == S[0][c2])(tinh_chu_ky(hang, [lambda r, a=a, b=b: (a * r + b) % 5], 4)))
    assert dem_ho[(1, 4)] == 13 and dem_ho[(2, 4)] == 7
    for cap, so in dem_ho.items():
        if cap not in ((1, 4), (2, 4)):
            assert F(so, 20) == jaccard(cac_tap[cap[0] - 1], cac_tap[cap[1] - 1])
    # Mục 5.4: chi phí với kho một triệu tài liệu
    # Spark: p = 2 038 074 743 là số nguyên tố
    p = 2_038_074_743
    assert p % 2 and all(p % d for d in range(3, math.isqrt(p) + 1, 2))
    # Mục 5.4: chi phí với kho một triệu tài liệu, n = 256
    assert N * 2 ** 32 == 2 ** 40 and xap_xi(2 ** 40, 1.10e12, 0.001)
    assert xap_xi(N * 10 ** 6 * 49_992, 1.28e13, 0.001)
    # Ví dụ 05.17
    f8 = lambda r: (3 * r + 1) % 8
    assert la_hoan_vi(3, 1, 8) and [f8(r) for r in range(8)] == [1, 4, 7, 2, 5, 0, 3, 6]
    tap8 = tap_tam_hang()
    hang8 = hang_tu_tap(tap8, 8)
    SIG8, dem8 = tinh_chu_ky_theo_nhom_co_dem(hang8, f8, 4, 2, 3)
    assert SIG8 == tinh_chu_ky_theo_nhom(hang8, f8, 4, 2, 3) == [[INF, 2, 2], [0, 0, 5]]
    L8 = sum(len(K) for _, K in hang8)
    assert dem8["khởi tạo"] + dem8["băm"] + dem8["phép so"] == 2 * 3 + len(hang8) + L8
    uoc8 = [uoc_luong_bo_vo_cuc(cot(SIG8, a), cot(SIG8, b)) for a, b in ((0, 1), (0, 2), (1, 2))]
    assert uoc8 == [0.5, 0.0, 0.5]
    assert [jaccard(tap8[a], tap8[b]) for a, b in ((0, 1), (0, 2), (1, 2))] == [F(1, 2), F(1, 5), F(1, 2)]
    # Mệnh đề 05.30(b): đếm trên mọi thứ tự trong từng nhóm; (c) trên tập ngẫu nhiên
    for a, b in ((0, 1), (0, 2), (1, 2)):
        for i in range(2):
            Si = {r for r in tap8[a] if r // 4 == i}
            Ti = {r for r in tap8[b] if r // 4 == i}
            if Si | Ti:
                assert xac_suat_trung(Si, Ti, range(4 * i, 4 * i + 4)) == jaccard(Si, Ti)
    nhom_13 = [jaccard({r for r in tap8[0] if r // 4 == i}, {r for r in tap8[2] if r // 4 == i})
               for i in range(2)]
    assert nhom_13 == [0, F(1, 3)] and sum(nhom_13) / 2 == F(1, 6) and 0 < F(1, 5) < F(1, 3)
    for _ in range(500):
        R, m = 12, rng.choice((2, 3, 4, 6))
        S = {r for r in range(R) if rng.random() < 0.5}
        T = {r for r in range(R) if rng.random() < 0.5}
        if not S | T:
            continue
        q = [jaccard({r for r in S if r // m == i}, {r for r in T if r // m == i})
             for i in range(R // m) if {r for r in S | T if r // m == i}]
        assert min(q) <= jaccard(S, T) <= max(q)
    # bảng sau Mệnh đề 05.30: kỳ vọng khi thứ tự trong mỗi nhóm chọn đều (8! song ánh)
    cap3 = [(0, 1), (0, 2), (1, 2)]
    nhom = [[jaccard({r for r in tap8[a] if r // 4 == i}, {r for r in tap8[b] if r // 4 == i})
             for i in range(2)] for a, b in cap3]
    assert nhom == [[0, F(2, 3)], [0, F(1, 3)], [F(1, 2), F(1, 2)]]
    ky_vong_hang = ky_vong_theo_moi_song_anh(hang8, 8, 4, 2, 3, cap3, chon_theo_gia_tri=False)
    assert ky_vong_hang == [sum(q) / 2 for q in nhom] == [F(1, 3), F(1, 6), F(1, 2)]
    # Mệnh đề 05.31: chia nhóm theo giá trị băm, vét cạn 8! = 40 320 song ánh
    assert math.factorial(8) == 40_320
    ky_vong_gia_tri = ky_vong_theo_moi_song_anh(hang8, 8, 4, 2, 3, cap3, chon_theo_gia_tri=True)
    assert ky_vong_gia_tri == [jaccard(tap8[a], tap8[b]) for a, b in cap3] == [F(1, 2), F(1, 5), F(1, 2)]
    # Mệnh đề 05.31 trên tập ngẫu nhiên, R = 6, hai hoặc ba nhóm (vét cạn 6! song ánh)
    for _ in range(15):
        tap = [{r for r in range(6) if rng.random() < 0.4} for _ in range(2)]
        if not tap[0] | tap[1]:
            continue
        for n_nhom in (2, 3):
            E = ky_vong_theo_moi_song_anh(hang_tu_tap(tap, 6), 6, 6 // n_nhom, n_nhom, 2, [(0, 1)], True)
            assert E == [jaccard(tap[0], tap[1])]
    assert round(49_992 / N) == 195 and xap_xi(2 ** 32, 4.3e9) and 10 ** 6 * 49_992 == 4.9992e10
    assert xap_xi(2 ** 32 + 10 ** 6 * 49_992, 5.4e10) and xap_xi(CAP_TRIEU * N, 1.28e14)
    # Bài tập 05.5
    assert [f3(r) for r in range(5)] == [2, 1, 0, 4, 3] and math.gcd(4, 5) == 1
    assert thu_tu_cam_sinh(f3, PHAN_TU) == ["c", "b", "a", "e", "d"]
    vet3, so_doi = vet_tinh_chu_ky(hang, [f3], 4)
    assert [S[0] for *_, S in vet3] == [[2, INF, INF, 2], [2, INF, 1, 2], [2, 0, 1, 0], [2, 0, 1, 0], [2, 0, 1, 0]]
    assert so_doi == 5 and sum(len(K) for _, K in hang) == 9
    assert doi_ve_phan_tu(vet3[-1][3][0], f3, PHAN_TU) == ["a", "c", "b", "c"]
    assert [minhash(S, ["c", "b", "a", "e", "d"]) for S in cac_tap] == ["a", "c", "b", "c"]
    # Bài tập 05.6
    chan = [{r for r in S if r % 2 == 0} for S in tap8]
    le = [{r for r in S if r % 2 == 1} for S in tap8]
    assert chan == [{4, 6}, {4}, {2, 4}] and le == [{5}, {3, 5}, {3}]
    assert jaccard(chan[0], chan[1]) == jaccard(le[0], le[1]) == F(1, 2)
    assert jaccard(chan[0], chan[2]) == F(1, 3) and jaccard(le[0], le[2]) == 0
    SIG4 = tinh_chu_ky_theo_nhom(hang8, f8, 2, 4, 3)
    assert cot(SIG4, 1) == [INF, 2, 0, INF] and cot(SIG4, 2) == [INF, 2, 5, INF]
    assert uoc_luong_bo_vo_cuc(cot(SIG4, 1), cot(SIG4, 2)) == 0.5 == float(jaccard(tap8[1], tap8[2]))
    assert uoc_luong_jaccard(cot(SIG4, 1), cot(SIG4, 2)) == 0.75
    # câu hỏi tự kiểm tra Mục 5
    nguoc = sorted(hang, reverse=True)
    assert tinh_chu_ky(nguoc, [f1, f2, f3], 4) == [[1, 3, 0, 1], [0, 2, 0, 0], [2, 0, 1, 0]]
    _, dem3 = tinh_chu_ky_co_dem(nguoc, [f1, f2, f3], 4)
    assert sum(dem3.values()) == 12 + 15 + 27 == 54 and 54 + 20 == 74
    assert [a for a in range(1, 6) if la_hoan_vi(a, 0, 6)] == [1, 5]
    SIG9 = tinh_chu_ky_theo_nhom(hang_tu_tap(tap8 + [{7}], 8), f8, 4, 2, 4)
    assert cot(SIG9, 3) == [INF, 6] and uoc_luong_bo_vo_cuc(cot(SIG9, 0), cot(SIG9, 3)) == 0.0
    bao("Mục 5: Ví dụ 05.14, vết của Ví dụ 05.15, SIG = [[1, 3, 0, 1], [0, 2, 0, 0]], 18 phép so; "
        "Mệnh đề 05.24, Hệ quả 05.25 trên 300 ma trận ngẫu nhiên; 36 và 56 thao tác; Mệnh đề 05.27 với R ≤ 30; "
        "họ 20 hàm cho 13/20 và 7/20; Ví dụ 05.17 cho [[inf, 2, 2], [0, 0, 5]], 1/2, 0, 1/2; "
        "Mệnh đề 05.30 (b), (c); kỳ vọng 1/3, 1/6, 1/2 khi chia theo mã hàng; Mệnh đề 05.31 trên 8! song ánh: "
        "1/2, 1/5, 1/2; Bài tập 05.5, 05.6; 74 và 54; alpha = 1, 5")


def kiem_doc_them():
    A, B = "aaab", "aabbc"
    assert jaccard_da_tap(A, B) == F(3, 9) == F(1, 3)
    assert jaccard_da_tap(A, A) == F(1, 2)
    tin = shingle_tu_dung(CAU_TIN, TU_DUNG)
    assert tin == {"A spokesperson for", "for the Sudzo", "the Sudzo Corporation", "that studies have",
                   "have shown it", "it is good", "is good for", "for people to", "to buy Sudzo"}
    assert len(tin) == 9 and shingle_tu_dung(CAU_QUANG_CAO, TU_DUNG) == set()
    bao("Đọc thêm: Jaccard đa tập 1/3; chín shingle theo từ dừng, câu quảng cáo cho tập rỗng")


def kiem_tinh_huong():
    # Tình huống 05.1
    assert 4 * so_cua_so(50_000, 9) == 199_968 and N * 4 == 1_024 and xap_xi(10 ** 6 * 1_024, 1.02e9, 0.005)
    assert xap_xi(N * 2 ** 32, 1.10e12, 0.001) and N * 10 ** 6 * 49_992 <= 1.28e13
    assert xap_xi(2 ** 32, 4.3e9) and 10 ** 6 * 49_992 <= 5e10
    assert round(1 / (2 * math.sqrt(N)), 3) == 0.031 and round(CAP_TRIEU * N * 1e-9 / 86_400, 2) == 1.48
    assert round(199_968 / 50_000) == 4 and round(199_968 / 1_024) == 195
    # Tình huống 05.2
    assert (len("Mua ngay"), len("Giá sốc")) == (8, 7)
    S, T = tao_tap_shingle("Mua ngay", 9), tao_tap_shingle("Giá sốc", 9)
    assert S == T == set()
    SIG = tinh_chu_ky([], ba_ham_bam_hang(), 2)
    assert cot(SIG, 0) == cot(SIG, 1) == [INF] * 3
    assert uoc_luong_jaccard(cot(SIG, 0), cot(SIG, 1)) == 1.0
    assert uoc_luong_bo_vo_cuc(cot(SIG, 0), cot(SIG, 1)) is None
    bao("Tình huống: 199 968 byte, 1 024 byte, chi phí 1.10·10^12, 1.28·10^13, 4.3·10^9, 5·10^10; 0.031; 1/195; "
        "hai mẩu tin ngắn cho tập rỗng, ước lượng 1.0 và None")


def kiem_on_cuoi_chuong():
    can = F(9_992 - 9, 9_992 + 9)
    assert so_cua_so(10_000, 9) == 9_992 and can == F(9_983, 10_001) and round(float(can), 4) == 0.9982
    assert min(n for n in range(1, 10_000) if 4 * n * F(1, 10_000) >= 1) == 2_500
    f = lambda r: (2 * r + 1) % 5
    assert [f(r) for r in range(5)] == [1, 3, 0, 2, 4] and la_hoan_vi(2, 1, 5)
    assert thu_tu_cam_sinh(f, PHAN_TU) == ["c", "a", "d", "b", "e"]
    SIG = tinh_chu_ky(hang_bon_tap(), [f], 4)
    assert SIG == [[1, 0, 2, 0]] and doi_ve_phan_tu(SIG[0], f, PHAN_TU) == ["a", "c", "d", "c"]
    bao("Câu hỏi ôn cuối chương: 9983/10001 ≈ 0.9982, n = 2 500; (2r + 1) mod 5 cho (1, 0, 2, 0)")


def kiem_bai_tap_cung_co():
    # Bài tập 05.7 (MMDS 3.1.1)
    A, B, C = {1, 2, 3, 4}, {2, 3, 5, 7}, {2, 4, 6}
    assert (jaccard(A, B), jaccard(A, C), jaccard(B, C)) == (F(1, 3), F(2, 5), F(1, 6))
    # Bài tập 05.9 (MMDS 3.1.2, đa tập)
    t1, t2, t3 = [1, 1, 1, 2], [1, 1, 2, 2, 3], [1, 2, 3, 4]
    assert (jaccard_da_tap(t1, t2), jaccard_da_tap(t1, t3), jaccard_da_tap(t2, t3)) == (F(1, 3), F(1, 4), F(1, 3))
    # Bài tập 05.12 (MMDS 3.3.1): đã kiểm ở Mục 4 (0, 30, 80, 0, 40, 24 trên 120)
    # Bài tập 05.13 (MMDS 3.3.2)
    hang = hang_bon_tap()
    h3, h4 = (lambda x: (2 * x + 4) % 5), (lambda x: (3 * x - 1) % 5)
    assert tinh_chu_ky(hang, [h3, h4], 4) == [[0, 3, 0, 0], [3, 0, 1, 0]]
    # Bài tập 05.14 (MMDS 3.3.3, Hình 3.6)
    M6 = ma_tran_hinh_3_6()
    hang6 = bieu_dien_theo_hang(M6)
    SIG6 = tinh_chu_ky(hang6, ham_hinh_3_6(), 4)
    assert SIG6 == sig_theo_dinh_nghia(M6, ham_hinh_3_6()) == [[5, 1, 1, 1], [2, 2, 2, 2], [0, 1, 4, 0]]
    assert [la_hoan_vi(a, b, 6) for a, b in ((2, 1), (3, 2), (5, 2))] == [False, False, True]
    tap6 = [{r for r in range(6) if M6[r][c]} for c in range(4)]
    cap = list(itertools.combinations(range(4), 2))
    assert [uoc_luong_phan_so(cot(SIG6, a), cot(SIG6, b)) for a, b in cap] == \
        [F(1, 3), F(1, 3), F(2, 3), F(2, 3), F(2, 3), F(2, 3)]
    assert [jaccard(tap6[a], tap6[b]) for a, b in cap] == [0, 0, F(1, 4), 0, F(1, 4), F(1, 4)]
    # Bài tập 05.21: SIG, ba số đếm (Mệnh đề 05.26(a)) và số ô đọc (Mệnh đề 05.26(b))
    SIG21, dem21 = tinh_chu_ky_co_dem(hang6, ham_hinh_3_6(), 4)
    assert SIG21 == [[5, 1, 1, 1], [2, 2, 2, 2], [0, 1, 4, 0]]
    assert str(dem21) == "băm: 18, phép so: 27, khởi tạo: 12"
    L6 = sum(map(sum, M6))
    assert L6 == 9 and (3 * 4, 3 * 6, 3 * L6) == (12, 18, 27) and sum(dem21.values()) == 57
    doc = BoDem()
    hang_tu_ma_tran_co_dem(M6, doc)
    assert str(doc) == "đọc ô: 24" and 57 + 24 == 81 == 3 * 4 + 3 * 6 + 6 * 4 + 3 * 9
    assert sum(len(K) for _, K in hang6) == 2 + 1 + 2 + 1 + 2 + 1 == 9
    # Bài tập 05.15 (MMDS 3.3.5): Jaccard 0 thì MinHash không bao giờ trùng
    cac_pi = moi_hoan_vi(PHAN_TU)
    tap_con = [set(c) for k in range(1, 6) for c in itertools.combinations(PHAN_TU, k)]
    assert all(dem_trung(S, T, cac_pi) == 0 for S in tap_con for T in tap_con if not S & T)
    # Bài tập 05.17, 05.22 (MMDS 3.3.7): Map, Reduce cho cùng SIG với TÍNH-CHỮ-KÝ, có và không Combine
    cac_f = ba_ham_bam_hang()[:2]
    dung = tinh_chu_ky(hang, cac_f, 4)
    map_hang = lambda r, K: map_theo_hang(r, K, cac_f)
    for m, r in ((1, 1), (2, 3), (5, 2)):
        for combine in (None, reduce_min):
            Y = cong_viec_mapreduce(hang, map_hang, reduce_min, m, r, combine_fn=combine)
            assert ghep_chu_ky(Y, 2, 4) == dung
    # Bài tập 05.22 (a), (b): hai tác vụ Map nhận hàng {0, 1} và {2, 3, 4}; 18 và 14 cặp
    from mapreduce_chu_ky import chia_dau_vao
    assert [[r for r, _ in X_p] for X_p in chia_dau_vao(hang, 2)] == [[0, 1], [2, 3, 4]]
    assert so_cap_trung_gian(hang, map_hang, 2) == 2 * 9 == 18
    assert so_cap_trung_gian(hang, map_hang, 2, combine_fn=reduce_min) == 2 * 3 + 2 * 4 == 14
    # Bài tập 05.22 (c): Map theo khối P1 = {0, 1}, P2 = {2, 3, 4}, không Combine
    khoi = [(1, hang[:2]), (2, hang[2:])]
    map_khoi = lambda j, B: map_chu_ky(B, cac_f, 4)
    assert ghep_chu_ky(cong_viec_mapreduce(khoi, map_khoi, reduce_min, 2, 3), 2, 4) == dung
    assert so_cap_trung_gian(khoi, map_khoi, 2) == 2 * (3 + 4) == 14 < 2 * min(2 * 4, 9) == 16 < 18
    # hai khối khác: {0, 1, 2} và {3, 4} cũng cho 14 cặp
    khoi2 = [(1, hang[:3]), (2, hang[3:])]
    assert ghep_chu_ky(cong_viec_mapreduce(khoi2, map_khoi, reduce_min, 2, 3), 2, 4) == dung
    assert so_cap_trung_gian(khoi2, map_khoi, 2) == 14
    # Bài tập 05.20 (MMDS 3.3.9): S = {0, 4, 5}, T = {0, 6}, hai nửa {0..3}, {4..7}
    S, T = {0, 4, 5}, {0, 6}
    nua = [jaccard({r for r in S if r // 4 == i}, {r for r in T if r // 4 == i}) for i in range(2)]
    assert nua == [1, 0] and jaccard(S, T) == F(1, 4) and sum(nua) / 2 == F(1, 2) > F(1, 4)
    assert F(1, 4) * 1 + F(3, 4) * 0 == jaccard(S, T)
    E20 = ky_vong_theo_moi_song_anh(hang_tu_tap([S, T], 8), 8, 4, 2, 2, [(0, 1)], chon_theo_gia_tri=False)
    assert E20 == [F(1, 2)]
    bao("Bài tập củng cố: 05.7, 05.9, 05.13, 05.14 (chỉ h3 là hoán vị), 05.15, 05.17, 05.20 (1/2 > 1/4); "
        "thực hành 05.21 (SIG, 57 và 81 thao tác), 05.22 (cùng SIG, 18 và 14 cặp trung gian)")


if __name__ == "__main__":
    kiem_tien_quyet()
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_doc_them()
    kiem_tinh_huong()
    kiem_on_cuoi_chuong()
    kiem_bai_tap_cung_co()
    print("Mọi phép kiểm của Bài 05 đều đạt.")
