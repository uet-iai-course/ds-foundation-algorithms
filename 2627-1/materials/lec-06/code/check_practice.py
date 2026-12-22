# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 06 bằng các hàm của gói.

Chạy: python3 check_practice.py                 (in từng phép kiểm)
      python3 check_practice.py -q              (chỉ in dòng kết luận)
      python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN
                (so thân hàm với các khối ```python fold của một ghi chú khác;
                 mặc định ../lecture-note.md)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số làm tròn so bằng round().
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import ast
import inspect
import itertools
import math
import random
import re
import sys
from fractions import Fraction as F
from pathlib import Path

import ba_ho
import chon_tham_so
import du_lieu
import ho_nhay_cam
import mo_phong
import phan_dai
from ba_ho import (chu_ky_dau, chu_ky_dau_co_dem, ho_chon_toa_do, phap_tuyen_pm1,
                   thung_bien_co_dinh, tich_cong_tru, ty_le_cung_dau_mat_phang, uoc_luong_goc,
                   xac_suat_chung_thung_dich, xac_suat_chung_thung_mat_phang)
from bo_dem import BoDem
from chon_tham_so import (bang_chon_so_dai, chon_so_dai, chon_so_dai_theo_xap_xi,
                          duong_xac_suat, ky_vong_K_Q, nguong_mot_nua, xap_xi_nguong)
from du_lieu import (PHAN_TU, SIG_BON_HANG, ba_diem, ba_phap_tuyen, bang_trung_muoi_sau_ham,
                     bon_ham_bam_hang, bon_tap_dac_trung, chu_ky_bon_hang, hai_vec_to,
                     hang_bon_tap, minhash, nam_cot_khoi_ba_hang, tinh_chu_ky)
from ho_nhay_cam import (bo_tham_so_sau_ghep, d_hamming, d_jaccard, d_q, ghep_dong_thoi,
                         ghep_it_nhat_mot, goc, ho_tu_danh_sach, khoang_cach_chinh_sua, lcs,
                         nhan_thu_tu_1, nhan_thu_tu_2, tao_ung_vien_theo_ho,
                         tao_ung_vien_theo_ho_co_dem, tich_vo_huong, xac_suat_ghep_nguoc,
                         xac_suat_sau_ghep)
from phan_dai import (jaccard, lap_thung, lap_thung_bo_chi_so_dai,
                      lap_thung_theo_ma_bam, moi_cap_dat_nguong, phan_dai_va_xac_minh,
                      phan_dai_va_xac_minh_co_dem, phat_cap, so_phep_so_tron, vet_lap_thung,
                      xac_minh, xac_suat_bo_sot, xac_suat_thanh_ung_vien)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv
CAP_TRIEU = 10 ** 6 * (10 ** 6 - 1) // 2           # số cặp của kho một triệu tài liệu
S = bon_tap_dac_trung()
CAC_CAP = [(c, c2) for c in range(4) for c2 in range(c + 1, 4)]
CAC_S = [jaccard(S[c], S[c2]) for c, c2 in CAC_CAP]  # Jaccard sáu cặp, theo thứ tự (1,2), ..., (3,4)


def bao(noi_dung):
    if IN:
        print(noi_dung)


def xap_xi(x, gia_tri, sai_so_tuong_doi=0.01):
    """x bằng gia_tri trong sai số tương đối (cho các số viết a·10^b của ghi chú)."""
    return abs(x - gia_tri) <= sai_so_tuong_doi * abs(gia_tri)


def P(s, b, r):
    return xac_suat_thanh_ung_vien(s, b, r)


def do(theta):
    return math.degrees(theta)


def moi_hoan_vi(phan_tu=PHAN_TU):
    return [list(p) for p in itertools.permutations(phan_tu)]


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú và với gói Bài 05
# ---------------------------------------------------------------------------

def so_than_ham(ma, cac_mo_dun):
    """So từng hàm trong mã nguồn ma với hàm cùng tên của một mô-đun trong gói."""
    so_ham = 0
    for nut in ast.parse(ma).body:
        if isinstance(nut, ast.FunctionDef):
            mo_dun = next(md for md in cac_mo_dun if hasattr(md, nut.name))
            cua_goi = ast.parse(inspect.getsource(getattr(mo_dun, nut.name))).body[0]
            assert ast.dump(cua_goi) == ast.dump(nut), f"thân hàm khác: {nut.name}"
            so_ham += 1
    return so_ham


def kiem_trung_ghi_chu(duong_dan):
    """So các hàm của khối ```python fold trong ghi chú với hàm cùng tên của gói."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    khoi = re.findall(r"^```python fold\n(.*?)^```", duong_dan.read_text(encoding="utf-8"),
                      re.S | re.M)
    assert khoi, f"{duong_dan.name} không có khối python fold"
    so_ham = sum(so_than_ham(ma, [phan_dai, chon_tham_so, ho_nhay_cam, ba_ho]) for ma in khoi)
    assert so_ham == 17
    bao(f"Ghi chú: {so_ham} hàm của {len(khoi)} khối python fold trùng thân với gói")
    goi_05 = THU_MUC.parent.parent / "lec-05" / "code"
    if goi_05.exists():
        ma = "\n\n".join((goi_05 / ten).read_text(encoding="utf-8")
                         for ten in ("quet_hang.py", "minhash.py"))
        cay = ast.parse(ma)
        can = {"cap_nhat_hang", "tinh_chu_ky", "minhash"}
        for nut in cay.body:
            if isinstance(nut, ast.FunctionDef) and nut.name in can:
                assert ast.dump(ast.parse(inspect.getsource(getattr(du_lieu, nut.name))).body[0]) \
                    == ast.dump(nut), nut.name
                can.discard(nut.name)
        assert not can
        bao("Gói Bài 05: cap_nhat_hang, tinh_chu_ky, minhash chép nguyên văn")


# ---------------------------------------------------------------------------
# Mở đầu, tiên quyết, Mục 1
# ---------------------------------------------------------------------------

def kiem_tien_quyet():
    assert CAP_TRIEU == 499_999_500_000 and xap_xi(CAP_TRIEU, 5e11)
    # câu hỏi ôn nhanh
    assert jaccard(S[0], S[3]) == F(2, 3)
    assert math.sqrt(3 ** 2 + 4 ** 2) == 5 and tich_vo_huong((1, 2), (3, -1)) == 1
    bao("Mở đầu, tiên quyết: 499 999 500 000 cặp (khoảng 5·10^11); câu hỏi ôn nhanh 2/3, 5, 1")


def kiem_muc_1():
    # kho một triệu tài liệu, chữ ký 256 thành phần 4 byte
    assert 10 ** 6 * 256 * 4 == 1_024_000_000
    phep_so = CAP_TRIEU * 256
    assert xap_xi(phep_so, 1.28e14) and round(phep_so * 1e-9 / 86_400, 2) == 1.48
    # Ví dụ 06.1
    assert CAC_S == [0, F(1, 4), F(2, 3), 0, F(1, 3), F(1, 5)]
    assert moi_cap_dat_nguong(S, F(1, 2)) == {(0, 3)}
    hai_hang = tinh_chu_ky(hang_bon_tap(), bon_ham_bam_hang()[:2], 4)
    assert hai_hang == [[1, 3, 0, 1], [0, 2, 0, 0]]
    assert [hang[0] for hang in hai_hang] == [hang[3] for hang in hai_hang] == [1, 0]
    # Ví dụ 06.2
    x, y = hai_vec_to()
    assert tich_vo_huong(x, y) == 40
    assert round(math.sqrt(86), 3) == 9.274 and round(math.sqrt(30), 3) == 5.477
    assert round(40 / math.sqrt(86 * 30), 4) == 0.7875 and round(do(goc(x, y)), 2) == 38.05
    assert [a - e for a, e in zip(x, y)] == [-1, 1, 3, 5]
    assert d_q(x, y, 2) == 6 and d_q(x, y, 1) == 10
    chi_so = [{i for i, t in enumerate(v) if t != 0} for v in (x, y)]
    assert jaccard(*chi_so) == 1
    # câu hỏi tự kiểm tra
    so_cap = 10 ** 5 * (10 ** 5 - 1) // 2
    assert so_cap == 4_999_950_000 and xap_xi(so_cap * 256, 1.28e12)
    giay = so_cap * 256 * 1e-9
    assert round(giay) == 1280 and giay / 60 > 21
    R = moi_cap_dat_nguong(S, F(1, 3))
    A = {(0, 3), (1, 2)}
    assert R == {(0, 3), (1, 3)} and A & R == {(0, 3)}
    assert A - R == {(1, 2)} and R - A == {(1, 3)}
    x2 = tuple(2 * t for t in x)
    assert goc(x, x2) < 1e-7 and round(d_q(x, x2, 2), 2) == 9.27 > 6
    bao("Mục 1: 1.28·10^14 phép so, 1.48 ngày; Ví dụ 06.1 (sáu Jaccard, R_1/2 = {(1,4)}, "
        "hai hàng chữ ký, ŝ = 1); Ví dụ 06.2 (40, 9.274, 5.477, 0.7875, 38.05 độ, 6, 10, "
        "Jaccard 1); câu hỏi tự kiểm tra (4 999 950 000 cặp, 1 280 giây; R_1/3; 9.27 > 6)")


# ---------------------------------------------------------------------------
# Mục 2. Phân dải chữ ký
# ---------------------------------------------------------------------------

def kiem_menh_de_06_4_vet_can():
    """Mệnh đề 06.4 với r = 2: duyệt mọi cặp hoán vị (120^2) của vũ trụ năm phần tử."""
    hv = moi_hoan_vi()
    mh = [[minhash(T, pi) for T in S] for pi in hv]          # mh[k][c]
    for (c, c2), s in zip(CAC_CAP, CAC_S):
        trung_mot = sum(1 for k in range(len(hv)) if mh[k][c] == mh[k][c2])
        assert F(trung_mot, len(hv)) == s                    # Định lý 05.16
        assert F(trung_mot ** 2, len(hv) ** 2) == s ** 2     # cả hai hàng của khối


def kiem_dinh_ly_06_8_vet_can():
    """Định lý 06.8 và Mệnh đề 06.14 với (b, r) = (2, 1): chạy phan_dai_va_xac_minh trên mọi cặp hoán vị."""
    hv = moi_hoan_vi()
    mh = [[minhash(T, pi) for T in S] for pi in hv]
    dem_cap = {cap: 0 for cap in CAC_CAP}
    tong_K = tong_Q = 0
    for k1 in range(len(hv)):
        for k2 in range(len(hv)):
            ung_vien, _, Q = phan_dai_va_xac_minh([mh[k1], mh[k2]], S, 2, 1, 0.5)
            tong_K += len(ung_vien)
            tong_Q += Q
            for cap in ung_vien:
                dem_cap[cap] += 1
    N = len(hv) ** 2
    for cap, s in zip(CAC_CAP, CAC_S):
        assert F(dem_cap[cap], N) == P(s, 2, 1)
    EK, EQ = ky_vong_K_Q(CAC_S, 2, 1)
    assert F(tong_K, N) == EK and F(tong_Q, N) == EQ


def kiem_muc_2():
    # Mục 2.1
    assert round(0.8 ** 5, 5) == 0.32768 and round(0.3 ** 5, 5) == 0.00243
    assert round(0.8 ** 5 / 0.3 ** 5, 1) == 134.8
    kiem_menh_de_06_4_vet_can()
    # Ví dụ 06.3: năm cột, khối ba hàng
    B = lap_thung(nam_cot_khoi_ba_hang(), 0, 3)
    assert [L for L in B.values() if len(L) >= 2] == [[1, 3]]
    assert sum(1 for i in range(3) if nam_cot_khoi_ba_hang()[i][4] == nam_cot_khoi_ba_hang()[i][1]) == 2
    # Ví dụ 06.4: bốn hàng chữ ký tính lại từ bốn hàm băm hàng
    assert chu_ky_bon_hang() == SIG_BON_HANG
    vet = vet_lap_thung(SIG_BON_HANG, 2, 2)
    assert [(d, c, z) for d, c, z, _ in vet] == [
        (1, 1, (1, 0)), (1, 2, (3, 2)), (1, 3, (0, 0)), (1, 4, (1, 0)),
        (2, 1, (0, 3)), (2, 2, (3, 0)), (2, 3, (0, 1)), (2, 4, (0, 0))]
    assert vet[3][3] == {(1, 0): [1, 4], (3, 2): [2], (0, 0): [3]}
    assert all(len(L) == 1 for L in vet[7][3].values()) and len(vet[7][3]) == 4
    ung_vien, R_mu, Q, bo_dem = phan_dai_va_xac_minh_co_dem(SIG_BON_HANG, S, 2, 2, 0.5)
    assert ung_vien == R_mu == {(0, 3)} and Q == 1
    assert R_mu == moi_cap_dat_nguong(S, F(1, 2))
    # Ví dụ 06.6: 8 lượt chèn, 16 lần đọc, một Jaccard; trộn không quá 2 + 3 phép so
    assert (bo_dem["chèn thùng"], bo_dem["đọc ô chữ ký"], bo_dem["tính Jaccard"]) == (8, 16, 1)
    assert so_phep_so_tron(sorted(S[0]), sorted(S[3])) <= 2 + 3 and len(CAC_CAP) == 6
    # lời gọi in sau khối mã của Mục 2.2
    S_ghi_chu = [{"a", "d"}, {"c"}, {"b", "d", "e"}, {"a", "c", "d"}]
    assert phan_dai_va_xac_minh([[1, 3, 0, 1], [0, 2, 0, 0], [0, 3, 0, 0], [3, 0, 1, 0]],
                                S_ghi_chu, 2, 2, 0.5) == ({(0, 3)}, {(0, 3)}, 1)
    # Định lý 06.8, Mệnh đề 06.14 bằng vét cạn với (b, r) = (2, 1)
    kiem_dinh_ly_06_8_vet_can()
    # Ví dụ 06.5
    assert round(1 - 0.8 ** 5, 5) == 0.67232
    sot = xac_suat_bo_sot(0.8, 20, 5)
    assert round(sot, 6) == 0.000356 and round(1 - round(sot, 6), 6) == 0.999644
    assert round(1 / 0.000356) == 2809 and 2800 < 1 / sot < 2810
    # Bài tập 06.1
    thung = [lap_thung(SIG_BON_HANG, j, 1) for j in range(4)]
    assert [{k[1][0]: L for k, L in B.items()} for B in thung] == [
        {1: [0, 3], 3: [1], 0: [2]}, {0: [0, 2, 3], 2: [1]}, {0: [0, 2, 3], 3: [1]},
        {3: [0], 0: [1, 3], 1: [2]}]
    ung_vien, R_mu, Q, _ = phan_dai_va_xac_minh_co_dem(SIG_BON_HANG, S, 4, 1, 0.5)
    assert Q == 8 and ung_vien == {(0, 2), (0, 3), (1, 3), (2, 3)} and len(ung_vien) == 4
    assert [jaccard(S[c], S[c2]) for c, c2 in sorted(ung_vien)] == [F(1, 4), F(2, 3), F(1, 3), F(1, 5)]
    assert R_mu == {(0, 3)}
    so_lan_phat = {}
    for B in thung:
        for L in B.values():
            for cap in itertools.combinations(L, 2):
                so_lan_phat[cap] = so_lan_phat.get(cap, 0) + 1
    assert so_lan_phat == {(0, 3): 3, (0, 2): 2, (2, 3): 2, (1, 3): 1}
    # Bài tập 06.2
    assert P(F(1, 4), 2, 2) == F(31, 256) and P(F(2, 3), 2, 2) == F(56, 81)
    assert P(F(1, 4), 4, 1) == F(175, 256) and P(F(2, 3), 4, 1) == F(80, 81)
    assert [round(float(v), 3) for v in (F(31, 256), F(56, 81), F(175, 256), F(80, 81))] == \
        [0.121, 0.691, 0.684, 0.988]
    assert round(0.691 - 0.121, 3) == 0.570 and round(0.988 - 0.684, 3) == 0.304
    assert round(float(F(56, 81) - F(31, 256)), 3) == 0.570
    assert round(float(F(80, 81) - F(175, 256)), 3) == 0.304
    assert round(25 / 81, 3) == 0.309 and round(1 / 81, 3) == 0.012
    assert F(4, 9) + F(4, 9) - F(4, 9) ** 2 == F(56, 81)
    # câu hỏi tự kiểm tra
    SIG_cau_1 = [[1, 2], [2, 1]]
    ung_vien = set()
    for j in range(2):
        phat_cap(lap_thung(SIG_cau_1, j, 1), ung_vien)
    assert ung_vien == set()
    ung_vien_sai = set()
    phat_cap(lap_thung_bo_chi_so_dai(SIG_cau_1, 2, 1), ung_vien_sai)
    assert {tuple(sorted(cap)) for cap in ung_vien_sai} == {(0, 1)}   # bảng chung: thứ tự cột không còn tăng
    ma = lambda k: "va chạm" if k in {(0, (1, 0)), (0, (3, 2))} else k
    B = lap_thung_theo_ma_bam(SIG_BON_HANG, 0, 2, ma)
    assert B["va chạm"] == [0, 1, 3]
    ung_vien = set()
    for j in range(2):
        phat_cap(lap_thung_theo_ma_bam(SIG_BON_HANG, j, 2, ma), ung_vien)
    assert ung_vien == {(0, 1), (0, 3), (1, 3)} and xac_minh(ung_vien, S, 0.5) == {(0, 3)}
    assert (jaccard(S[0], S[1]), jaccard(S[1], S[3])) == (0, F(1, 3))
    assert round(10_000 * 0.000356, 2) == 3.56
    # đoạn cuối Mục 2 và mở Mục 3
    assert round(nguong_mot_nua(20, 5), 4) == 0.5087
    assert len(chon_tham_so.cac_cau_hinh(100)) == 9 and round(P(0.6, 10, 10), 4) == 0.0588
    assert round(P(0.6, 20, 5), 4) == 0.8019 and round(1 - P(0.3, 20, 5), 4) == 0.9525
    bao("Mục 2: 0.32768, 0.00243, tỷ số 134.8; Mệnh đề 06.4 vét cạn 120^2 cặp hoán vị; "
        "Ví dụ 06.3 chỉ cặp (2,4); Ví dụ 06.4 (chữ ký, vết 8 lượt, Q = K = 1, R̂ = {(1,4)}); "
        "Định lý 06.8 và Mệnh đề 06.14 vét cạn với (2,1); Ví dụ 06.5 (0.67232, 0.000356, "
        "0.999644); Ví dụ 06.6 (8 lượt, 16 ô, 1 Jaccard); Bài tập 06.1 (Q = 8, K = 4), "
        "06.2; câu hỏi tự kiểm tra (bỏ j, va chạm mã, 3.56); 0.5087, 0.8019, 0.9525")


# ---------------------------------------------------------------------------
# Mục 3. Chọn số dải và số hàng
# ---------------------------------------------------------------------------

def kiem_muc_3():
    # Ví dụ 06.7
    bang = {0.3: (0.047494, 0.000059), 0.5: (0.470051, 0.009723), 0.8: (0.999644, 0.678860)}
    for s, (p20, p10) in bang.items():
        assert round(duong_xac_suat(20, 5, [s])[0], 6) == p20
        assert round(duong_xac_suat(10, 10, [s])[0], 6) == p10
    assert [round(v, 6) for v in duong_xac_suat(20, 5, [0.3, 0.5, 0.8])] == [0.047494, 0.470051, 0.999644]
    assert round(nguong_mot_nua(20, 5), 2) == 0.51 and round(nguong_mot_nua(10, 10), 2) == 0.76
    # Mệnh đề 06.12 trên mọi b, r <= 30
    luoi = [k / 200 for k in range(201)]
    for b in range(1, 31):
        for r in range(1, 31):
            gia_tri = duong_xac_suat(b, r, luoi)
            assert gia_tri[0] == 0 and gia_tri[-1] == 1
            assert all(u <= v for u, v in zip(gia_tri, gia_tri[1:]))
            u = nguong_mot_nua(b, r)
            assert abs(duong_xac_suat(b, r, [u])[0] - 0.5) < 1e-9
            assert u < xap_xi_nguong(b, r)
    assert round(xap_xi_nguong(20, 5), 4) == 0.5493 and round(P(xap_xi_nguong(20, 5), 20, 5), 4) == 0.6415
    assert round(nguong_mot_nua(16, 4), 4) == 0.4538 and xap_xi_nguong(16, 4) == 0.5
    assert round(nguong_mot_nua(10, 10), 4) == 0.7631 and round(xap_xi_nguong(10, 10), 4) == 0.7943
    # Ví dụ 06.8
    mong_doi = [(1, 12, 0.0561, 0.0833, 0.4439), (2, 6, 0.3303, 0.4082, 0.1697),
                (3, 4, 0.5419, 0.6300, 0.0419), (4, 3, 0.6739, 0.7598, 0.1739),
                (6, 2, 0.8149, 0.8909, 0.3149), (12, 1, 0.9439, 1.0000, 0.4439)]
    assert [(r, b, round(u, 4), round(x, 4), round(l, 4)) for r, b, u, x, l in bang_chon_so_dai(12, 0.5)] \
        == mong_doi
    assert chon_so_dai(12, 0.5) == (4, 3) and chon_so_dai(100, 0.5) == (20, 5)
    assert round(P(0.3, 4, 3), 4) == 0.1037 and round(P(0.8, 4, 3), 4) == 0.9433
    assert chon_so_dai_theo_xap_xi(12, 0.5) == (6, 2)
    # Ví dụ 06.9
    EK, EQ = ky_vong_K_Q(CAC_S, 2, 2)
    assert EQ == 2 * (F(1, 16) + F(4, 9) + F(1, 9) + F(1, 25)) == F(2369, 1800)
    assert round(float(EQ), 4) == 1.3161
    assert [P(s, 2, 2) for s in (F(1, 3), F(1, 5))] == [F(17, 81), F(49, 625)]
    assert EK == F(31, 256) + F(56, 81) + F(17, 81) + F(49, 625) and round(float(EK), 4) == 1.1007
    EK, EQ = ky_vong_K_Q(CAC_S, 4, 1)
    assert EQ == 4 * (F(1, 4) + F(2, 3) + F(1, 3) + F(1, 5)) == F(29, 5)
    assert round(float(EK), 4) == 3.0641
    # kho một triệu tài liệu với (20, 5)
    p = P(0.1, 20, 5)
    assert round(p, 8) == 0.00019998 and 0.99e8 < CAP_TRIEU * p < 1.0e8
    assert 50_000 + 50_000 == 10 ** 5                    # trộn hai tập 50 000 phần tử (Ví dụ 05.2)
    ns = 1e8 * 1e5
    assert ns == 1e13 and round(ns * 1e-9 / 3600, 1) == 2.8
    assert round(CAP_TRIEU * 1e5 * 1e-9 / 86_400) == 579
    # Mục 1.1: Lee và cộng sự, 9 000 MinHash chia 450 dải 20 giá trị (b = 450, r = 20)
    assert 450 * 20 == 9000
    # kiểm phụ, không có trong ghi chú: đường xác suất của cấu hình đó
    assert round(P(0.8, 450, 20), 4) == 0.9946 and round(P(0.7, 450, 20), 4) == 0.3018
    assert round(nguong_mot_nua(450, 20), 4) == 0.7234
    # Nhận xét 06.15
    hai_hang = [hang[:] for hang in SIG_BON_HANG[:2]]
    khop = sum(1 for hang in hai_hang if hang[0] == hang[2])
    assert F(khop, 2) == F(1, 2) and jaccard(S[0], S[2]) == F(1, 4)
    # Bài tập 06.3
    assert round(xac_suat_bo_sot(0.8, 20, 5), 6) == 0.000356 and round(P(0.3, 20, 5), 6) == 0.047494
    assert round(0.8 ** 10, 6) == 0.107374 and round(xac_suat_bo_sot(0.8, 10, 10), 6) == 0.321140
    assert round(0.3 ** 10 / 1e-6, 1) == 5.9 and round(P(0.3, 10, 10), 6) == 0.000059
    assert 790 < P(0.3, 20, 5) / P(0.3, 10, 10) < 820
    # Bài tập 06.4
    p = P(0.1, 10, 10)
    assert round(p / 1e-9, 1) == 1.0 and round(CAP_TRIEU * p, -1) == 500
    assert round(xac_suat_bo_sot(0.8, 10, 10), 4) == 0.3211 and xap_xi(10 * 0.1 ** 10, 1e-9, 1e-9)
    # câu hỏi tự kiểm tra
    assert round(abs(xap_xi_nguong(6, 2) - 0.5), 4) == 0.0918
    assert round(abs(xap_xi_nguong(4, 3) - 0.5), 2) == 0.13
    assert round(nguong_mot_nua(6, 2), 4) == 0.3303
    lech = [round(abs(nguong_mot_nua(100 // r, r) - 0.8), 4) for r in (5, 10, 20)]
    assert [round(nguong_mot_nua(100 // r, r), 4) for r in (5, 10, 20)] == [0.5087, 0.7631, 0.9028]
    assert lech == [0.2913, 0.0369, 0.1028] and chon_so_dai(100, 0.8) == (10, 10)
    bao("Mục 3: Ví dụ 06.7 (sáu giá trị P); Mệnh đề 06.12 với mọi b, r <= 30; 0.5087/0.5493/0.6415, "
        "0.4538/0.5, 0.7631/0.7943; Ví dụ 06.8 (bảng sáu ước, (4,3), 0.1037, 0.9433, xấp xỉ chọn (6,2)); "
        "Ví dụ 06.9 (2369/1800, 1.1007, 29/5, 3.0641); kho một triệu: 1.9998·10^-4, 10^8, 2.8 giờ, 579 ngày; "
        "Lee và cộng sự (b = 450, r = 20; kiểm phụ 0.9946, 0.3018, 0.7234); Nhận xét 06.15 (ŝ = 1/2); "
        "Bài tập 06.3, 06.4; "
        "câu hỏi tự kiểm tra ((10,10))")


# ---------------------------------------------------------------------------
# Mục 4. Họ nhạy cảm và phép ghép
# ---------------------------------------------------------------------------

def ham_minhash_bam_hang(f):
    """Hàm S -> min f(r) trên các mã hàng r của S: một hàng chữ ký như TÍNH-CHỮ-KÝ."""
    return lambda T: min(f(PHAN_TU.index(u)) for u in T)


def kiem_muc_4():
    # Ví dụ 06.10 và phản ví dụ q = 1/2
    assert (d_q((2, 7), (6, 4), 2), d_q((2, 7), (6, 4), 1), d_q((2, 7), (6, 4), math.inf)) == (5, 7, 4)
    assert round(d_q((0, 0), (1, 1), 0.5), 9) == 4
    assert d_q((0, 0), (1, 0), 0.5) + d_q((1, 0), (1, 1), 0.5) == 2
    # Mệnh đề 06.17 trên mọi tập con khác rỗng của vũ trụ bốn phần tử
    U = ["a", "b", "c", "d"]
    tap = [set(t) for k in range(1, 5) for t in itertools.combinations(U, k)]
    hv = moi_hoan_vi(U)
    for A in tap:
        for B in tap:
            khac = sum(1 for pi in hv if minhash(A, pi) != minhash(B, pi))
            assert F(khac, len(hv)) == d_jaccard(A, B)
            assert (d_jaccard(A, B) == 0) == (A == B)
            for C in tap:
                assert d_jaccard(A, C) <= d_jaccard(A, B) + d_jaccard(B, C)
    # 1 - cos không thỏa tam giác
    assert round(2 * (1 - math.cos(math.pi / 4)), 3) == 0.586 < 1 - math.cos(math.pi / 2)
    # Ví dụ 06.11, Định nghĩa 06.19
    x, y = (1, 2, -1), (2, 1, 1)
    assert tich_vo_huong(x, y) == 3 and tich_vo_huong(x, x) == tich_vo_huong(y, y) == 6
    assert round(do(goc(x, y)), 9) == 60
    assert d_hamming("10101", "11110") == 3
    assert [i + 1 for i in range(5) if "10101"[i] != "11110"[i]] == [2, 4, 5]
    # câu sau Hệ quả 06.21: họ MinHash (0.3; 0.6; 0.7; 0.4)
    assert (round(1 - 0.3, 9), round(1 - 0.6, 9)) == (0.7, 0.4) and round(1 - 0.1, 9) == 0.9
    # Ví dụ 06.12: chạy tay TẠO-ỨNG-VIÊN-THEO-HỌ, hàm tọa độ 1, 3 (nhóm 1) và 2, 5 (nhóm 2)
    X = [(1, 0, 1, 0, 1), (1, 1, 1, 1, 0), (1, 0, 1, 0, 0), (0, 0, 1, 0, 1)]
    toa_do = [lambda v, i=i: v[i] for i in (0, 2, 1, 4)]
    ung_vien, R_mu, Q, bo_dem = tao_ung_vien_theo_ho_co_dem(X, ho_tu_danh_sach(toa_do), 2, 2,
                                                            d_hamming, 1)
    assert (ung_vien, R_mu, Q) == ({(0, 1), (0, 2), (1, 2), (0, 3)}, {(0, 2), (0, 3)}, 4)
    assert bo_dem["tính hàm"] == 2 * 2 * 4
    assert [d_hamming(X[c], X[c2]) for c, c2 in [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]] \
        == [3, 1, 2, 1, 4, 2]
    assert R_mu == {(c, c2) for c in range(4) for c2 in range(c + 1, 4) if d_hamming(X[c], X[c2]) <= 1}
    F_rut = ho_nhay_cam.rut_ham(ho_tu_danh_sach(toa_do), 2, 2)
    assert [ho_nhay_cam.khoa_ho(x, j, F_rut) for j in range(2) for x in X] == [
        (0, 1, 1), (0, 1, 1), (0, 1, 1), (0, 0, 1), (1, 0, 1), (1, 1, 0), (1, 0, 0), (1, 0, 1)]
    # lời gọi trong ghi chú (Mục 5.1): họ chọn tọa độ qua hàm bọc, rng = random.Random(1)
    rng = random.Random(1)
    ung_vien, R_mu, Q = tao_ung_vien_theo_ho(X, lambda: ho_chon_toa_do(5, rng), 2, 2, d_hamming, 1)
    assert R_mu <= {(0, 2), (0, 3)} and R_mu == {cap for cap in ung_vien if cap in {(0, 2), (0, 3)}}
    # Ví dụ 06.13
    bang = bang_trung_muoi_sau_ham()
    assert (nhan_thu_tu_1(bang["A"]), nhan_thu_tu_2(bang["A"])) == (True, False)
    assert (nhan_thu_tu_1(bang["B"]), nhan_thu_tu_2(bang["B"])) == (False, True)
    for p, cot in [(0.8, (0.4096, 0.8785, 0.9984, 0.9936)), (0.4, (0.0256, 0.0985, 0.8704, 0.5740))]:
        assert (round(ghep_dong_thoi(p, 4), 4), round(xac_suat_sau_ghep(p, 4, 4), 4),
                round(ghep_it_nhat_mot(p, 4), 4), round(xac_suat_ghep_nguoc(p, 4, 4), 4)) == cot
    bo = bo_tham_so_sau_ghep((0.2, 0.6, 0.8, 0.4), 4, 4)
    assert (bo[0], bo[1], round(bo[2], 4), round(bo[3], 4)) == (0.2, 0.6, 0.8785, 0.0985)
    # lời gọi in sau khối mã của Mục 4.3
    assert round(ghep_it_nhat_mot(ghep_dong_thoi(0.8, 4), 4), 4) == 0.8785
    assert round(ghep_dong_thoi(ghep_it_nhat_mot(0.8, 4), 4), 4) == 0.9936
    # Nhận xét 06.25: phân dải là TẠO-ỨNG-VIÊN-THEO-HỌ với các hàng MinHash
    cac_h = [ham_minhash_bam_hang(f) for f in bon_ham_bam_hang()]
    assert [[h(T) for T in S] for h in cac_h] == SIG_BON_HANG
    for b, r in [(2, 2), (4, 1)]:
        ung_vien, R_mu, Q, bo_dem = tao_ung_vien_theo_ho_co_dem(
            S, ho_tu_danh_sach(cac_h), b, r, d_jaccard, F(1, 2))
        assert (ung_vien, R_mu, Q) == phan_dai_va_xac_minh(SIG_BON_HANG, S, b, r, 0.5)
        assert bo_dem["tính hàm"] == r * b * len(S)
    # ghép tầng: 256 hàm
    tang = lambda p: xac_suat_ghep_nguoc(xac_suat_sau_ghep(p, 4, 4), 4, 4)
    assert (4 * 4) * (4 * 4) == 256
    assert round(tang(0.8), 7) == 0.9991285 and round(tang(0.2) / 1e-7, 1) == 4.1
    # Bài tập 06.5
    x, y, z = (1, 0, 1), (1, 1, 0), (1, 0, 0)
    assert (d_hamming(x, y), d_hamming(y, z)) == (2, 1)
    assert round(do(goc(x, y)), 9) == 60 and round(do(goc(y, z)), 9) == 45
    assert sum((a - e) ** 2 for a, e in zip(x, y)) == 2 == 2 + 2 - 2 * 2 * 0.5
    # Bài tập 06.6
    bo = bo_tham_so_sau_ghep((0.3, 0.6, 0.7, 0.4), 2, 2)
    assert (round(bo[2], 4), round(bo[3], 4)) == (0.7399, 0.2944)
    assert round(0.7 ** 2, 2) == 0.49 and round(0.51 ** 2, 4) == 0.2601 and round(0.84 ** 2, 4) == 0.7056
    assert round(xac_suat_sau_ghep(0.8, 2, 2), 4) == 0.8704 >= 0.7399
    # câu hỏi tự kiểm tra: "trùng ở ít nhất một hàm" không bắc cầu
    h1, h2 = {"x": 0, "y": 0, "z": 1}, {"x": 2, "y": 3, "z": 3}
    trung = lambda u, v: h1[u] == h1[v] or h2[u] == h2[v]
    assert trung("x", "y") and trung("y", "z") and not trung("x", "z")
    assert round(ghep_it_nhat_mot(0.4, 4), 4) == 0.8704
    bao("Mục 4: Ví dụ 06.10 (5, 7, 4), q = 1/2 cho 4 > 2; Mệnh đề 06.17 vét cạn trên 15 tập con, "
        "24 hoán vị; 0.586 < 1; Ví dụ 06.11 (60 độ), d_H = 3; Ví dụ 06.12 (Q = 4, K = 4, "
        "R̂ = {(1,3),(1,4)}); Ví dụ 06.13 (quyết định và bảng tám số); "
        "Nhận xét 06.25 (TẠO-ỨNG-VIÊN-THEO-HỌ với bốn hàng MinHash cho cùng kết quả như phân dải, "
        "rb lần tính hàm mỗi điểm; 0.9991285, 4.1·10^-7); Bài tập 06.5, 06.6; câu hỏi tự kiểm tra")


# ---------------------------------------------------------------------------
# Mục 5. Ba họ hàm băm
# ---------------------------------------------------------------------------

def kiem_muc_5():
    # Ví dụ 06.14, Mệnh đề 06.28 trên mọi cặp véc-tơ 5 bit
    x, y = "10101", "11110"
    assert F(sum(1 for i in range(5) if x[i] == y[i]), 5) == F(2, 5) == 1 - F(d_hamming(x, y), 5)
    bit = ["".join(t) for t in itertools.product("01", repeat=5)]
    for u in bit:
        for v in bit:
            assert F(sum(1 for i in range(5) if u[i] == v[i]), 5) == 1 - F(d_hamming(u, v), 5)
    # Ví dụ 06.15
    x, y = hai_vec_to()
    V = ba_phap_tuyen()
    assert [tich_vo_huong(v, x) for v in V] == [10, 2, -4]
    assert [tich_vo_huong(v, y) for v in V] == [4, -2, 4]
    sx, bo_dem = chu_ky_dau_co_dem(x, V)
    sy = chu_ky_dau(y, V)
    assert sx == [1, 1, -1] and sy == [1, -1, 1]
    assert [i + 1 for i in range(3) if sx[i] != sy[i]] == [2, 3]
    assert math.isclose(uoc_luong_goc(sx, sy), 2 * math.pi / 3) and round(do(uoc_luong_goc(sx, sy)), 9) == 120
    assert round(uoc_luong_goc(sx, sy), 3) == 2.094
    assert bo_dem["phép nhân"] == 3 * 4                  # m D phép nhân (bảng chi phí)
    # mở Mục 5: cùng phía với xác suất 1 - 38.05/180 ≈ 0.79
    assert round(1 - 38.05 / 180, 2) == 0.79 and round(1 - goc(x, y) / math.pi, 2) == 0.79
    # x và 2x: mọi hàm dấu cho cùng giá trị
    rng = random.Random(6)
    V_ngau_nhien = [[rng.gauss(0, 1) for _ in range(4)] for _ in range(200)]
    x2 = tuple(2 * t for t in x)
    assert chu_ky_dau(x, V_ngau_nhien) == chu_ky_dau(x2, V_ngau_nhien)
    assert round(math.sqrt(86), 2) == 9.27 and round(d_q(x, x2, 2), 2) == 9.27
    # Ví dụ 06.16
    w1, w2, w3 = ba_diem()
    assert [thung_bien_co_dinh(w, 0, 1) for w in (w1, w2, w3)] == [1, 0, 4]
    assert math.isclose(d_q(w1, w2, 2), math.sqrt(2))
    # Bổ đề 06.33, chính xác theo độ dịch
    a = F(2)
    for l in [F(0), F(1, 4), F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(7)]:
        for goc_hc in [F(0), F(1, 3), F(-5, 7), F(9, 4)]:
            assert xac_suat_chung_thung_dich(goc_hc, goc_hc + l, a) == max(F(0), 1 - l / a)
    # Định lý 06.34 (tích phân theo góc) và phản ví dụ biên cố định
    for rho in (0.1, 0.25, 0.5):
        assert xac_suat_chung_thung_mat_phang(rho, 1.0) >= 0.5
    for rho in (2.0, 3.0, 10.0):
        assert xac_suat_chung_thung_mat_phang(rho, 1.0) <= 1 / 3
    assert math.isclose(xac_suat_chung_thung_mat_phang(0.5, 1.0, 20_000), 1 - 1 / math.pi, rel_tol=1e-6)
    eps = 0.25
    for k in range(1, 360):
        phi = math.radians(k)
        if abs(math.cos(phi)) < 1e-12:
            continue
        u = (math.cos(phi), math.sin(phi))
        assert math.floor(eps * u[0]) != math.floor(-eps * u[0])
    # Mệnh đề 06.35 và Bài tập 06.10
    C, m, D = 10 ** 6, 200, 1000
    assert C * m * D == 2 * 10 ** 11 and m * D == 2 * 10 ** 5
    assert C * m == 2 * 10 ** 8 and C * m // 8 == 25 * 10 ** 6
    # Bài tập 06.7
    x, y = "11001", "10011"
    assert d_hamming(x, y) == 2 and [i + 1 for i in range(5) if x[i] != y[i]] == [2, 4]
    assert 1 - F(2, 5) == F(3, 5) and F(3, 5) ** 2 == F(9, 25)
    hai_vi_tri = [(i, k) for i in range(5) for k in range(5) if x[i] == y[i] and x[k] == y[k]]
    assert len(hai_vi_tri) == 9
    # Bài tập 06.8
    x, y = (1, 0), (-1, 1)
    assert tich_vo_huong(x, y) == -1 and math.isclose(goc(x, y), 3 * math.pi / 4)
    assert ty_le_cung_dau_mat_phang(x, y) == F(1, 4)
    # Bài tập 06.9
    assert xac_suat_chung_thung_dich(F(0), F(1, 2), F(2)) == F(3, 4)
    assert xac_suat_chung_thung_dich(F(0), F(3, 2), F(2)) < 1 and 5 >= 2 * 2
    # câu hỏi tự kiểm tra 3: họ chiếu có dịch phân biệt x với 2x
    x = (3, 4, 5, 6)
    u = (0.5, 0.5, 0.5, 0.5)
    ux = F(tich_vo_huong(u, x)).limit_denominator()
    assert xac_suat_chung_thung_dich(ux, 2 * ux, F(4)) == max(F(0), 1 - ux / 4) < 1
    bao("Mục 5: Ví dụ 06.14 (2/5) và Mệnh đề 06.28 trên mọi cặp 5 bit; Ví dụ 06.15 (tích 10, 2, -4 và "
        "4, -2, 4; chữ ký; 120 độ, 2.094; 12 phép nhân); x và 2x cùng chữ ký dấu; "
        "Ví dụ 06.16 (thùng 1, 0, 4); "
        "Bổ đề 06.33 chính xác; Định lý 06.34 bằng tích phân và phản ví dụ biên cố định; Bài tập 06.7–06.10; "
        "câu hỏi tự kiểm tra")


# ---------------------------------------------------------------------------
# Đọc thêm, tình huống, ôn cuối chương
# ---------------------------------------------------------------------------

def kiem_doc_them():
    assert lcs("abcde", "acfdeg") == 4 and khoang_cach_chinh_sua("abcde", "acfdeg") == 3
    assert 5 + 6 - 2 * 4 == 3
    rng = random.Random(38)
    for _ in range(300):
        x = "".join(rng.choice("abc") for _ in range(rng.randrange(7)))
        y = "".join(rng.choice("abc") for _ in range(rng.randrange(7)))
        assert khoang_cach_chinh_sua(x, y) == len(x) + len(y) - 2 * lcs(x, y)   # Mệnh đề 06.38
    bao("Đọc thêm: Ví dụ 06.17 (lcs = 4, khoảng cách 3); Mệnh đề 06.38 trên 300 cặp chuỗi ngẫu nhiên")


def kiem_tinh_huong():
    # Tình huống 06.1
    assert F(45 - 31, 35) == F(2, 5) and 10 ** 6 * 10 ** 6 == 10 ** 12
    # Tình huống 06.2
    pF, pT = 0.2 ** 3 * 0.2 ** 3, 0.2 ** 3 * 0.8 ** 3
    assert round(pF, 6) == 0.000064 and round(pT, 6) == 0.004096 and round(0.8 ** 3, 3) == 0.512
    fp, fn = 1 - (1 - pF) ** 1024, (1 - pT) ** 1024
    assert round(fp, 4) == 0.0634 and round(fn, 4) == 0.0150
    assert round(fp ** 2, 6) == 0.004024 and round(1 - (1 - fn) ** 2, 4) == 0.0297
    assert round(100 * fp, 1) == 6.3 and round(100 * fp ** 2, 1) == 0.4 and round(fp / fp ** 2, 1) == 15.8
    # Jensen: (1 - xi)^1024 lồi trên [0, 1]
    g = lambda t: (1 - t) ** 1024
    assert all(g((a + e) / 2) <= (g(a) + g(e)) / 2
               for a in (0, 0.001, 0.004, 0.01) for e in (0.002, 0.008, 0.05))
    # Tình huống 06.3
    x, y = hai_vec_to()
    V16 = phap_tuyen_pm1(4)
    assert len(V16) == 16 and sum(1 for v in V16 if tich_vo_huong(v, x) == 0) == 2
    sx, sy = chu_ky_dau(x, V16), chu_ky_dau(y, V16)
    assert sum(1 for a, e in zip(sx, sy) if a != e) == 4
    assert math.isclose(uoc_luong_goc(sx, sy), math.pi / 4) and round(do(goc(x, y)), 2) == 38.05
    bo_dem = BoDem()
    assert all(tich_cong_tru(v, x, bo_dem) == tich_vo_huong(v, x) for v in V16)
    assert bo_dem["phép cộng hoặc trừ"] == 16 * (4 - 1)
    bao("Tình huống: 06.1 (f = 0.4); 06.2 (0.000064, 0.004096, 0.0634, 0.0150, 0.004024, 0.0297, "
        "6.3% so với 0.4%, 15.8 lần); 06.3 (16 pháp tuyến, 2 tích bằng 0, 4 khác dấu, 45 độ, "
        "D - 1 = 3 phép cộng hoặc trừ mỗi hàm)")


def kiem_on_cuoi_chuong():
    assert round(0.9 ** 10, 6) == 0.348678 and round(xac_suat_bo_sot(0.9, 10, 10), 6) == 0.013739
    assert F(1, 2) ** 10 == F(1, 1024) and round(float(P(F(1, 2), 10, 10)), 6) == 0.009723
    bo = bo_tham_so_sau_ghep((math.pi / 6, math.pi / 2, 1 - 1 / 6, 1 - 1 / 2), 4, 4)
    assert round((5 / 6) ** 4, 4) == 0.4823 and (1 / 2) ** 4 == 0.0625
    assert (round(bo[2], 4), round(bo[3], 4)) == (0.9281, 0.2275)
    bao("Ôn cuối chương: 0.348678, 0.013739, 1/1024, 0.009723; (π/6, π/2, 5/6, 1/2) thành "
        "(π/6, π/2, 0.9281, 0.2275)")


# ---------------------------------------------------------------------------
# Tệp bài tập: các bài dùng gói và các bài có số
# ---------------------------------------------------------------------------

def kiem_tep_bai_tap():
    # Bài tập 06.15 (MMDS 3.4.1): (r, b) = (3, 10) tại s = 0.1, ..., 0.9
    assert [round(P(k / 10, 10, 3), 4) for k in range(1, 10)] == \
        [0.0100, 0.0772, 0.2394, 0.4839, 0.7369, 0.9123, 0.9850, 0.9992, 1.0000]
    # Bài tập 06.16 (MMDS 3.4.2): s_1/2 so với (1/b)^(1/r) cho (r, b) = (3, 10), (6, 20), (5, 50)
    assert [(round(nguong_mot_nua(b, r), 4), round(xap_xi_nguong(b, r), 4))
            for r, b in [(3, 10), (6, 20), (5, 50)]] == \
        [(0.4061, 0.4642), (0.5694, 0.6070), (0.4244, 0.4573)]
    # Bài tập 06.19, 06.25 (MMDS 3.7.2, 3.7.3)
    V = [(1, 1, 1, -1), (1, 1, -1, 1), (1, -1, 1, 1), (-1, 1, 1, 1)]
    ba = [(2, 3, 4, 5), (-2, 3, -4, 5), (2, -3, 4, -5)]
    assert [chu_ky_dau(v, V) for v in ba] == [[1, 1, 1, 1], [-1, 1, -1, 1], [1, -1, 1, -1]]
    cap = [(0, 1), (0, 2), (1, 2)]
    assert [round(do(uoc_luong_goc(chu_ky_dau(ba[i], V), chu_ky_dau(ba[k], V))), 2) for i, k in cap] \
        == [90, 90, 180]
    assert [round(do(goc(ba[i], ba[k])), 2) for i, k in cap] == [74.97, 105.03, 180]
    V16 = phap_tuyen_pm1(4)
    assert [round(do(uoc_luong_goc(chu_ky_dau(ba[i], V16), chu_ky_dau(ba[k], V16))), 2) for i, k in cap] \
        == [67.5, 112.5, 157.5]
    assert [sum(1 for v in V16 if tich_vo_huong(v, p) == 0) for p in ba] == [2, 2, 2]
    # số pháp tuyến cho tích bằng 0 ở ít nhất một véc-tơ của cặp: 4, 4, 2
    assert [sum(1 for v in V16 if 0 in (tich_vo_huong(v, ba[i]), tich_vo_huong(v, ba[k])))
            for i, k in cap] == [4, 4, 2]
    # Bài tập 06.20 (MMDS 3.7.5 a–c): ba điểm, biên cố định
    diem = ba_diem()
    for a, thung, ung_vien in [(1, [(1, 0, 4), (2, 2, 3), (3, 4, 2)], {(0, 1)}),
                               (2, [(0, 0, 2), (1, 1, 1), (1, 2, 1)], {(0, 1), (0, 2), (1, 2)})]:
        assert [tuple(thung_bien_co_dinh(p, i, a) for p in diem) for i in range(3)] == thung
        cac_truc = [lambda p, i=i: thung_bien_co_dinh(p, i, a) for i in range(3)]
        uv, _, _ = tao_ung_vien_theo_ho(diem, ho_tu_danh_sach(cac_truc), 3, 1, d_hamming, 0)
        assert uv == ung_vien
    # Bài tập 06.28 (MMDS 3.8.2): vân tay với 2 048 hàm
    pF, pT = 0.2 ** 6, 0.2 ** 3 * 0.8 ** 3
    assert round(1 - (1 - pF) ** 2048, 4) == 0.1228 and round((1 - pT) ** 2048, 6) == 0.000224
    assert round((1 - (1 - pF) ** 1024) ** 2, 6) == 0.004024
    assert round(1 - (1 - (1 - pT) ** 1024) ** 2, 5) == 0.02968
    # Bài tập 06.12
    S_, T_ = {1, 2, 3, 4}, {2, 3, 4, 5}
    assert d_jaccard(S_, T_) == F(2, 5) and d_jaccard({1, 2, 3}, {4, 5, 6}) == 1
    assert P(F(3, 5), 2, 2) == F(369, 625) == F(9, 25) * 2 - F(9, 25) ** 2      # Mệnh đề 06.24
    assert math.isclose(xac_suat_sau_ghep(0.6, 2, 2), 0.5904) and P(F(0), 2, 2) == 0
    # Bài tập 06.17: bốn chuỗi phép ghép tại p = 0.8 và 0.4
    chuoi = {"a": lambda p: ghep_it_nhat_mot(ghep_dong_thoi(p, 2), 3),
             "b": lambda p: ghep_dong_thoi(ghep_it_nhat_mot(p, 3), 2),
             "c": lambda p: ghep_dong_thoi(ghep_it_nhat_mot(ghep_dong_thoi(p, 2), 2), 2),
             "d": lambda p: ghep_dong_thoi(ghep_it_nhat_mot(ghep_dong_thoi(ghep_it_nhat_mot(p, 2), 2), 2), 2)}
    bang = {"a": (0.9533, 0.4073, 0.546), "b": (0.9841, 0.6147, 0.369),
            "c": (0.7576, 0.0867, 0.671), "d": (0.9877, 0.4244, 0.563)}
    for ten, (u, v, hieu) in bang.items():
        f = chuoi[ten]
        assert (round(f(0.8), 4), round(f(0.4), 4), round(f(0.8) - f(0.4), 3)) == (u, v, hieu), ten
        assert f(0) == 0 and f(1) == 1
    assert math.isclose(chuoi["a"](0.5), 37 / 64) and math.isclose(chuoi["b"](0.5), 49 / 64)
    assert round(chuoi["a"](0.8), 6) == 0.953344
    # Bài tập 06.29: b tốt nhất cho tổng dương giả và bỏ sót
    pF, pT = 0.000064, 0.004096
    psi = lambda b: 1 - (1 - pF) ** b + (1 - pT) ** b
    b_tot = min(range(1, 5000), key=psi)
    assert b_tot == 1030 and round(math.log(64) / math.log((1 - pF) / (1 - pT)), 2) == 1029.32
    assert round(psi(1030), 7) == 0.0783844 and round(1 - (1 - pF) ** 1030, 6) == 0.063796
    assert round((1 - pT) ** 1030, 6) == 0.014588 and round(psi(1024), 7) == 0.0783885
    assert 0 < psi(1024) - psi(1030) < 5e-6 and round(math.log(64) / (pT - pF)) == 1031
    # Bài tập 06.30 (thực hành)
    cac_s = [k / 10 for k in range(1, 10)]
    in_a = {(3, 10): [0.009955, 0.077181, 0.239449, 0.483871, 0.736924, 0.912267, 0.985015, 0.999234,
                      0.999998],
            (6, 20): [2e-05, 0.001279, 0.014479, 0.078809, 0.270187, 0.615415, 0.918186, 0.997712, 1.0],
            (5, 50): [0.0005, 0.015875, 0.11454, 0.402284, 0.795551, 0.982534, 0.999899, 1.0, 1.0]}
    for (r, b), dong in in_a.items():
        assert [round(v, 6) for v in duong_xac_suat(b, r, cac_s)] == dong
        assert abs(duong_xac_suat(b, r, [nguong_mot_nua(b, r)])[0] - 0.5) < 1e-12
    in_bc = {(3, 10): (0.406088, 0.464159, (10, 3)), (6, 20): (0.569353, 0.606962, (20, 6)),
             (5, 50): (0.424394, 0.457305, (50, 5))}
    for (r, b), (u, v, cau_hinh) in in_bc.items():
        assert (round(nguong_mot_nua(b, r), 6), round(xap_xi_nguong(b, r), 6)) == (u, v)
        assert chon_so_dai(b * r, xap_xi_nguong(b, r)) == cau_hinh
    for n, (b, r), thu_hai, s2, lech1, lech2 in [(30, (10, 3), (6, 5), 0.6420, 0.0581, 0.1779),
                                                 (120, (20, 6), (15, 8), 0.6790, 0.0376, 0.0720),
                                                 (250, (50, 5), (25, 10), 0.6977, 0.0329, 0.2404)]:
        t = xap_xi_nguong(b, r)
        lech = sorted((abs(nguong_mot_nua(*br) - t), br) for br in chon_tham_so.cac_cau_hinh(n))
        assert lech[0][1] == (b, r) and lech[1][1] == thu_hai
        assert (round(lech[0][0], 4), round(nguong_mot_nua(*thu_hai), 4), round(lech[1][0], 4)) \
            == (lech1, s2, lech2)
    # Bài tập 06.31 (thực hành)
    hien = lambda s: "".join("+" if bit > 0 else "-" for bit in s)
    sx, sy, sz = (chu_ky_dau(w, V16) for w in ba)
    assert [hien(s) for s in (sx, sy, sz)] == ["+++-+-+-+++-+---", "+-++--+-+-+++-+-", "-+-+++-+-+--++-+"]
    chu_ky_dau_am = lambda w, V: [1 if sum(vi * wi for vi, wi in zip(v, w)) > 0 else -1 for v in V]
    tx, ty, tz = (chu_ky_dau_am(w, V16) for w in ba)
    assert [hien(s) for s in (tx, ty, tz)] == ["+++-+---+-+-+---", "+-+---+-+-++--+-", "-+--++-+-+---+-+"]
    assert [sum(a != e for a, e in zip(s, t2)) for s, t2 in ((sx, tx), (sy, ty), (sz, tz))] == [2, 2, 2]
    for (a1, e1), (a2, e2) in [((sx, sy), (tx, ty)), ((sx, sz), (tx, tz)), ((sy, sz), (ty, tz))]:
        assert uoc_luong_goc(a1, e1) == uoc_luong_goc(a2, e2)
    bao("Tệp bài tập: 06.15 (chín giá trị P với (r, b) = (3, 10)), 06.16 (ba cặp s_1/2, xấp xỉ), "
        "06.19 (chữ ký; 90, 90, 180 so với 74.97, 105.03, 180 độ), 06.25 (67.5, 112.5, 157.5; 4, 4, 2 "
        "pháp tuyến cho tích bằng 0 theo cặp), 06.20 (thùng và ứng viên với a = 1, 2), "
        "06.28 (0.1228, 0.000224, 0.004024, 0.02968), 06.12 (369/625), 06.17 (bảng bốn chuỗi, 37/64, 49/64), "
        "06.29 (b = 1 030, 0.0783844), thực hành 06.30 (bảng in, (10,3), (20,6), (50,5)) "
        "và 06.31 (ba chữ ký, hai vị trí đổi mỗi chữ ký, góc không đổi)")


# ---------------------------------------------------------------------------
# Mô phỏng: tần suất gần xác suất của ghi chú
# ---------------------------------------------------------------------------

def kiem_mo_phong():
    rng = random.Random(2026)

    def gan(cap, so_lan):
        tan_suat, xac_suat = cap
        do_lech_chuan = math.sqrt(xac_suat * (1 - xac_suat) / so_lan)
        assert abs(tan_suat - xac_suat) <= 5 * do_lech_chuan, cap
        return cap

    a = gan(mo_phong.uoc_luong_P(S[0], S[3], 2, 2, 20_000, rng), 20_000)
    b = gan(mo_phong.uoc_luong_cung_dau(*hai_vec_to(), 50_000, rng), 50_000)
    c = gan(mo_phong.uoc_luong_chung_thung(0.5, 1.0, 50_000, rng), 50_000)
    d = gan(mo_phong.uoc_luong_chung_thung(2.0, 1.0, 50_000, rng), 50_000)
    e = gan(mo_phong.uoc_luong_chon_toa_do("11001", "10011", 2, 1, 20_000, rng), 20_000)
    bao("Mô phỏng (tần suất / công thức): P_2,2(2/3) %.4f/%.4f; cùng dấu %.4f/%.4f; chiếu có dịch "
        "rho = a/2 %.4f/%.4f, rho = 2a %.4f/%.4f; chọn tọa độ ghép đồng thời 2 %.4f/%.4f"
        % (a + b + c + d + e))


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
    kiem_doc_them()
    kiem_tinh_huong()
    kiem_on_cuoi_chuong()
    kiem_tep_bai_tap()
    kiem_mo_phong()
    print("Mọi phép kiểm của Bài 06 đều đạt.")
