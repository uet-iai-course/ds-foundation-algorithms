# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 10 bằng các hàm của gói.

Chạy: python3 check_practice.py                 (in từng phép kiểm)
      python3 check_practice.py -q              (chỉ in dòng kết luận)
      python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN
                (so thân hàm với các khối ```python fold của một ghi chú khác;
                 mặc định ../lecture-note.md)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Số đúng dùng Fraction; số làm tròn của ghi chú so bằng round().
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import ast
import contextlib
import heapq
import inspect
import io
import itertools
import math
import random
import re
import sys
from fractions import Fraction as Fr
from pathlib import Path

import huffman as hm
import huffman_thich_nghi as htn
import ma_so_hoc
import ma_so_nguyen as msn
from bo_dem import BoDem
from du_lieu import (BAY_A_EOS, BILL_GATES, F_BAY_A, F_BILL_GATES, F_CBB, G_CBB, MA_ABCD,
                     MA_SHANNON_FANO, MA_VI_DU_10_3, N_CBB, P_BAY_A, P_BILL_GATES, SO_DEM_AE,
                     THU_TU_AE, cay_vi_du_10_11, cay_vi_du_10_14, mo_hinh_nguyen, mo_hinh_so_thuc)
from huffman import (cac_diem_dau, chi_phi, chuan_tac, do_dai_shannon, do_sau_cay, dung_ma, huffman,
                     entropy, giai_ma_tien_to, huffman_co_dem, khoang_ma, la_ma_tien_to,
                     luong_tin_theo_dem, moi_cach_doc, moi_cay, moi_cay_huffman, shannon_fano,
                     tong_kraft, toi_uu_vet_can, vet_huffman)
from huffman_thich_nghi import (Cay, cap_nhat_cay, cap_nhat_cay_co_dem, cap_nhat_khong_doi,
                                co_tinh_chat_anh_em, co_va_dung_lai, danh_sach, do_dai_ma,
                                dung_cay_huffman, fib, giai_ma_thich_nghi, giai_ma_thich_nghi_co,
                                kiem_anh_em, ma_hoa_thich_nghi, ma_hoa_thich_nghi_co, ma_tu,
                                moi_lan_chay, sao_chep, them_la, vet_cap_nhat)
from ma_so_hoc import (chon_diem, chuoi_ngan_nhat, giai_ma_n, giai_ma_so_hoc, khoang_chuoi,
                       luong_tin, ma_hoa_so_hoc, nam_trong, so_bit_chon_diem, vet_giai_ma,
                       vet_khoang)
from ma_so_nguyen import (can_menh_de_10_41, delta, giai_ma_nguyen, ket_thuc_dong, ma_hoa_nguyen,
                          ma_hoa_thap_phan, nhi_phan, thanh_ghi, thu_hep_nguyen, tim_so_dem,
                          truong_hop, vet_ma_hoa_nguyen, xoa_chu_so_thu_hai)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv


def bao(noi_dung):
    if IN:
        print(noi_dung)


def tron(x, k=2):
    return round(float(x), k)


def thap_phan(chuoi):
    """Số thập phân viết dấu chấm -> Fraction đúng."""
    return Fr(chuoi)


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú; chạy lại các khối mã
# ---------------------------------------------------------------------------

CAC_MO_DUN = [hm, htn, ma_so_hoc, msn]
SO_KHOI, SO_HAM, SO_LOP, SO_GAN, SO_VI_DU = 9, 26, 1, 2, 7


def so_than_ham(ma):
    """So từng hàm, lớp, phép gán cấp mô-đun trong mã nguồn ma với hàm, lớp, phép gán cùng
    tên của một mô-đun trong gói."""
    so_ham = so_lop = so_gan = 0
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
        elif isinstance(nut, ast.Assign):
            gan_cua_goi = [ast.dump(n) for md in CAC_MO_DUN
                           for n in ast.parse(inspect.getsource(md)).body if isinstance(n, ast.Assign)]
            assert ast.dump(nut) in gan_cua_goi, f"phép gán khác: {ast.unparse(nut)}"
            so_gan += 1
    return so_ham, so_lop, so_gan


SO_LAN = {"một": 1, "hai": 2, "ba": 3, "bốn": 4, "năm": 5}


def chay_vi_du_chu_thich(khoi, g):
    """Chạy các ví dụ ghi trong dòng chú thích của khối mã trên không gian tên g:
    "# biểu thức -> kết quả" (biểu thức có thể ở dòng chú thích trước), "# tên = ..."
    (phép gán, có thể nhiều dòng), "# sau <số> lần <lệnh>: <điều kiện>". Trả số ví dụ đã so."""
    dong = []
    for d in khoi.splitlines():
        if not d.startswith("#"):
            continue
        noi_dung = d[1:].strip()
        if d.startswith("#  ") and dong:          # dòng tiếp của chú thích trước
            dong[-1] += " " + noi_dung
        else:
            dong.append(noi_dung)
    so = 0
    for i, d in enumerate(dong):
        if " -> " in d or d.startswith("-> "):
            trai, phai = d.split("->", 1)
            bieu_thuc = trai.strip() or dong[i - 1]
            ket_qua = eval(bieu_thuc, g)
            assert ket_qua == eval(phai.strip(), g), (bieu_thuc, ket_qua)
            so += 1
        elif m := re.fullmatch(r"sau (\w+) lần (.+): (.+)", d):
            for _ in range(SO_LAN[m.group(1)]):
                exec(m.group(2), g)
            assert eval(m.group(3), g), d
            so += 1
        elif re.match(r"^[A-Za-z_]\w* = ", d):
            exec(d, g)
    return so


def kiem_trung_ghi_chu(duong_dan):
    """So các hàm, lớp của khối ```python fold trong ghi chú với gói, rồi chạy lại các khối đó."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    khoi = re.findall(r"^```python fold\n(.*?)^```", duong_dan.read_text(encoding="utf-8"),
                      re.S | re.M)
    assert len(khoi) == SO_KHOI, f"{duong_dan.name}: {len(khoi)} khối python fold, cần {SO_KHOI}"
    dem = [so_than_ham(ma) for ma in khoi]
    tong = tuple(sum(x[j] for x in dem) for j in range(3))
    assert tong == (SO_HAM, SO_LOP, SO_GAN), tong
    # chạy nối tiếp chín khối trong một không gian tên; các khối không in gì
    g, dau_ra = {"__name__": "ghi_chu"}, io.StringIO()
    with contextlib.redirect_stdout(dau_ra):
        exec(compile("\n".join(khoi), str(duong_dan), "exec"), g)
    assert dau_ra.getvalue() == ""
    so_vi_du = sum(chay_vi_du_chu_thich(ma, g) for ma in khoi)
    assert so_vi_du == SO_VI_DU, so_vi_du
    bao(f"Ghi chú: {SO_HAM} hàm, {SO_LOP} lớp và {SO_GAN} hằng (R, Q) của {len(khoi)} khối python fold "
        f"trùng thân với gói; chạy lại chín khối, {so_vi_du} ví dụ trong chú thích cho đúng kết quả ghi "
        "(mã Huffman A-E; trọng số sau bốn lần tăng A; 'a'; '011101' và chiều ngược; '011001' và 'cbb')")


# ---------------------------------------------------------------------------
# Mở đầu, tiên quyết
# ---------------------------------------------------------------------------

def kiem_mo_dau():
    assert math.ceil(math.log2(5)) == 3 and 2 ** 2 < 5 <= 2 ** 3
    heap = [5, 3, 8, 1, 4]
    heapq.heapify(heap)
    heapq.heappop(heap); heapq.heappop(heap); heapq.heappush(heap, 7)
    assert len(heap) == 4
    assert math.log2(Fr(1, 8)) == -3
    assert 2 ** 5 * thap_phan("0.45") == thap_phan("14.4") and math.floor(2 ** 5 * thap_phan("0.45")) == 14
    bao("Câu hỏi ôn nhanh: 3 bit; heap còn 4 phần tử; log2(1/8) = -3; floor(14.4) = 14")


# ---------------------------------------------------------------------------
# Mục 1
# ---------------------------------------------------------------------------

def kiem_muc_1():
    n = sum(SO_DEM_AE.values())
    assert n == 39 and n * 8 == 312 and n * 3 == 117
    assert round(100 * 15 / 39) == 38
    # mã a, b, c, d: '1011' có ba cách đọc
    assert sorted("".join(x) for x in moi_cach_doc(MA_ABCD, "1011")) == ["aba", "ad", "ca"]
    # Mệnh đề 10.2: số chuỗi ngắn hơn n bit, kể cả chuỗi rỗng
    for m in range(1, 11):
        assert sum(1 for l in range(m) for _ in itertools.product("01", repeat=l)) == 2 ** m - 1
    assert (2 ** 3, 2 ** 3 - 1) == (8, 7)
    # Ví dụ 10.2
    assert tron(-math.log2(0.01)) == 6.64 and tron(-math.log2(0.95), 3) == 0.074
    # Ví dụ 10.3, mã tiền tố
    assert la_ma_tien_to(MA_VI_DU_10_3) and not la_ma_tien_to(MA_ABCD)
    assert "".join(giai_ma_tien_to(MA_VI_DU_10_3, "0101100111")) == "ACBE"
    assert la_ma_tien_to({s: "{:03b}".format(i) for i, s in enumerate("ABCDE")})
    # bảng bốn mã của Mục 1.3
    ma_102 = {"A": "00", "B": "010", "C": "011", "D": "100", "E": "101"}
    for ma, dai, tong in [({s: "000" for s in "ABCDE"}, (3, 3, 3, 3, 3), 117), (ma_102, (2, 3, 3, 3, 3), 102),
                          (MA_SHANNON_FANO, (2, 2, 2, 3, 3), 89), (MA_VI_DU_10_3, (1, 3, 3, 3, 3), 87)]:
        assert tuple(len(ma[s]) for s in "ABCDE") == dai and chi_phi(ma, SO_DEM_AE) == tong
    assert 15 * 2 + 24 * 3 == 102 and 28 * 2 + 11 * 3 == 89 and 15 * 1 + 24 * 3 == 87
    assert la_ma_tien_to(ma_102) and la_ma_tien_to(MA_SHANNON_FANO)
    # Ví dụ 10.4
    I_s = {s: math.log2(39 / f) for s, f in SO_DEM_AE.items()}
    assert [tron(I_s[s]) for s in "ABCDE"] == [1.38, 2.48, 2.70, 2.70, 2.96]
    assert [tron(SO_DEM_AE[s] * I_s[s]) for s in "ABCDE"] == [20.68, 17.35, 16.20, 16.20, 14.82]
    I = luong_tin_theo_dem(SO_DEM_AE)
    assert tron(I) == 85.25 and tron(I / 39, 3) == 2.186 and 0 < 87 - I < 2
    # Ví dụ 10.5
    assert tron(-math.log2(0.9), 3) == 0.152 and tron(-math.log2(0.1), 3) == 3.322
    I_bay_a = luong_tin(BAY_A_EOS, P_BAY_A)
    assert tron(I_bay_a, 3) == 4.386 and len(BAY_A_EOS) * 1 == 8
    # Bài tập 10.1
    ma_nhan = dict(MA_VI_DU_10_3, B=MA_VI_DU_10_3["E"], E=MA_VI_DU_10_3["B"])
    assert MA_VI_DU_10_3["B"] + MA_VI_DU_10_3["E"] == "100111"
    assert giai_ma_tien_to(ma_nhan, "100111") == ["E", "B"]
    # câu hỏi tự kiểm tra; bộ độ dài (1, 1, 2)
    assert luong_tin("AABC", {"A": Fr(1, 2), "B": Fr(1, 4), "C": Fr(1, 4)}) == 6
    assert not any(la_ma_tien_to({1: u, 2: v, 3: t}) for u in "01" for v in "01"
                   for t in ("00", "01", "10", "11"))
    bao("Mục 1: Ví dụ 10.1 (312, 117 bit; 38%); '1011' đọc thành aba, ad, ca; Mệnh đề 10.2 (2^n - 1 chuỗi "
        "ngắn hơn; 8 và 7); Ví dụ 10.2 (6.64; 0.074); Ví dụ 10.3 (ACBE); bảng 117, 102, 89, 87; Ví dụ 10.4 "
        "(I(s), f_s I(s); 85.25; 2.186); Ví dụ 10.5 (0.152; 3.322; 4.386; 8 bit); Bài tập 10.1 (BE thành EB); "
        "câu hỏi tự kiểm tra (6 bit); (1, 1, 2) không có mã tiền tố")


# ---------------------------------------------------------------------------
# Mục 2
# ---------------------------------------------------------------------------

def giai_ma_duy_nhat_den(ma, do_dai_toi_da):
    """Mọi thông điệp có không quá do_dai_toi_da ký hiệu có mở rộng c* khác nhau."""
    da_gap = {}
    for l in range(1, do_dai_toi_da + 1):
        for x in itertools.product(list(ma), repeat=l):
            u = "".join(ma[s] for s in x)
            if u in da_gap:
                return False
            da_gap[u] = x
    return True


def kiem_muc_2_1():
    # Mệnh đề 10.9 trên Ví dụ 10.3: lá của cây mã đúng là các từ mã
    tien_to = {c[:i] for c in MA_VI_DU_10_3.values() for i in range(len(c) + 1)}
    la = {u for u in tien_to if not any(v != u and v.startswith(u) for v in tien_to)}
    assert la == set(MA_VI_DU_10_3.values())
    # mã 0, 01: giải mã duy nhất nhưng không là mã tiền tố
    assert giai_ma_duy_nhat_den({"x": "0", "y": "01"}, 8) and not la_ma_tien_to({"x": "0", "y": "01"})
    # Định lý 10.11: vét mọi bộ độ dài tăng, k <= 6, độ dài <= 5
    so_bo = 0
    for k in range(2, 7):
        for bo in itertools.combinations_with_replacement(range(1, 6), k):
            K = tong_kraft(bo)
            ma = dung_ma(dict(enumerate(bo))) if K <= 1 else None
            if K <= 1:
                assert la_ma_tien_to(ma) and all(len(ma[i]) == bo[i] for i in range(k))
                z = cac_diem_dau(bo) + [K]
                assert all(khoang_ma(ma[i]) == (z[i], z[i + 1]) for i in range(k))
            else:   # (a): không mã tiền tố nào có bộ độ dài này (vét cho k <= 4, độ dài <= 3)
                if k <= 4 and max(bo) <= 3:
                    assert not any(la_ma_tien_to(dict(enumerate(tu))) for tu in itertools.product(
                        *[["".join(b) for b in itertools.product("01", repeat=l)] for l in bo]))
            so_bo += 1
    # Ví dụ 10.6
    assert [tong_kraft(b) for b in [(1, 1, 2), (1, 3, 3, 3, 3), (2, 2, 2, 3, 3), (2, 3, 3, 3, 3)]] == \
        [Fr(5, 4), 1, 1, Fr(3, 4)]
    ma = dung_ma(dict(zip(range(1, 6), (2, 3, 3, 3, 3))))
    z = cac_diem_dau((2, 3, 3, 3, 3))
    assert z == [0, Fr(1, 4), Fr(3, 8), Fr(1, 2), Fr(5, 8)]
    assert [int(zi * 2 ** l) for zi, l in zip(z, (2, 3, 3, 3, 3))] == [0, 2, 3, 4, 5]
    assert list(ma.values()) == ["00", "010", "011", "100", "101"]
    assert [khoang_ma(c) for c in ma.values()] == [(0, Fr(1, 4)), (Fr(1, 4), Fr(3, 8)), (Fr(3, 8), Fr(1, 2)),
                                                    (Fr(1, 2), Fr(5, 8)), (Fr(5, 8), Fr(3, 4))]
    assert khoang_ma("11") == (Fr(3, 4), 1) and la_ma_tien_to({**ma, 5: "11"})
    # Hình cây mã: K = 1/2 + 4/8 = 1 cho mã của Ví dụ 10.3
    assert tong_kraft({s: len(c) for s, c in MA_VI_DU_10_3.items()}) == 1
    # mã a, b, c, d: K = 1, DỰNG-MÃ cho 0, 10, 110, 111
    assert tong_kraft({s: len(c) for s, c in MA_ABCD.items()}) == 1
    assert sorted(dung_ma({"a": 1, "b": 2, "c": 3, "d": 3}).values()) == ["0", "10", "110", "111"]
    # Định lý 10.12, 10.13 trên số đếm ngẫu nhiên
    rng = random.Random(10)
    for _ in range(300):
        k = rng.randint(2, 8)
        f = {i: rng.randint(1, 40) for i in range(k)}
        n = sum(f.values())
        H = luong_tin_theo_dem(f) / n
        l_sh = do_dai_shannon(f)
        assert all(l == math.ceil(math.log2(n / f[s]) - 1e-12) for s, l in l_sh.items())
        assert tong_kraft(l_sh) <= 1
        assert H - 1e-9 <= chi_phi(l_sh, f) / n < H + 1
        ma_h = huffman(f, list(range(k)))
        assert H - 1e-9 <= chi_phi(ma_h, f) / n < H + 1
    # dấu bằng khi p_s = 2^-l_s
    f = {"a": 4, "b": 2, "c": 1, "d": 1}
    assert chi_phi(do_dai_shannon(f), f) / 8 == 1.75 == entropy([Fr(v, 8) for v in f.values()])
    # bỏ giả thiết giải mã duy nhất: mã 0, 01, 10, 11
    P = [Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 8)]
    dai = [1, 2, 2, 2]
    assert sum(p * l for p, l in zip(P, dai)) == Fr(3, 2) and entropy(P) == 1.75 and tong_kraft(dai) == Fr(5, 4)
    assert not giai_ma_duy_nhat_den(dict(zip("abcd", ["0", "01", "10", "11"])), 2)
    # Ví dụ 10.7
    l_sh = do_dai_shannon(SO_DEM_AE)
    I = luong_tin_theo_dem(SO_DEM_AE)
    assert [l_sh[s] for s in "ABCDE"] == [2, 3, 3, 3, 3] and chi_phi(l_sh, SO_DEM_AE) == 102 == 30 + 72
    assert I <= 102 < I + 39 and tron(I + 39) == 124.25
    bao(f"Mục 2.1: Mệnh đề 10.9 trên mã A-E; mã 0, 01; Định lý 10.11 trên {so_bo} bộ độ dài; Ví dụ 10.6 "
        "(1.25; 1; 1; 0.75; bảng z_i, từ mã, khoảng mã; '11'); mã a, b, c, d (K = 1; 0, 10, 110, 111); "
        "Định lý 10.12, 10.13 trên 300 bảng số đếm; dấu bằng (1.75); mã 0, 01, 10, 11 (1.5; 1.75; 1.25); "
        "Ví dụ 10.7 (2, 3, 3, 3, 3; 102; 124.25)")


def kiem_muc_2_2():
    sf = shannon_fano(SO_DEM_AE)
    assert sf == MA_SHANNON_FANO and chi_phi(sf, SO_DEM_AE) == 89
    assert SO_DEM_AE["A"] + SO_DEM_AE["B"] == 22 and sum(SO_DEM_AE[s] for s in "CDE") == 17
    vet = vet_huffman(SO_DEM_AE, THU_TU_AE)
    assert vet == [
        ([("E", 5), ("D", 6), ("C", 6), ("B", 7), ("A", 15)], [("E", 5), ("D", 6)], ("#5", 11)),
        ([("C", 6), ("B", 7), ("#5", 11), ("A", 15)], [("C", 6), ("B", 7)], ("#6", 13)),
        ([("#5", 11), ("#6", 13), ("A", 15)], [("#5", 11), ("#6", 13)], ("#7", 24)),
        ([("A", 15), ("#7", 24)], [("A", 15), ("#7", 24)], ("#8", 39))]
    ma, bo_dem = huffman_co_dem(SO_DEM_AE, THU_TU_AE)
    assert ma == MA_VI_DU_10_3 and chi_phi(ma, SO_DEM_AE) == 87 == 15 + 24 * 3
    assert {s: len(c) for s, c in ma.items()} == {"A": 1, "B": 3, "C": 3, "D": 3, "E": 3}
    assert cac_diem_dau((1, 3, 3, 3, 3)) == [0, Fr(1, 2), Fr(5, 8), Fr(3, 4), Fr(7, 8)]
    assert bo_dem == {"vun_heap": 1, "lay_dinh": 9, "day_vao": 4, "ghep": 4}
    # thiếu số thứ tự, Python so một ký hiệu với một cặp
    try:
        (6, "C") < (6, ((5, "E"), (6, "D")))
        loi = False
    except TypeError:
        loi = True
    assert loi
    bao("Mục 2.2: Shannon-Fano (22 và 17; 2, 2, 2, 3, 3; 89 bit); Ví dụ 10.8 (bốn lượt của bảng; D trước C; "
        "độ sâu 1, 3, 3, 3, 3; z = 0, 1/2, 5/8, 3/4, 7/8; mã của Ví dụ 10.3; 87 bit); khóa thiếu số thứ tự "
        "báo TypeError")


def kiem_muc_2_3():
    d = {"A": 1, "B": 3, "C": 3, "D": 3, "E": 3}
    doi = dict(d, A=3, E=1)
    assert chi_phi(doi, SO_DEM_AE) == 107 == 45 + 57 + 5 and (15 - 5) * (3 - 1) == 20 == 107 - 87
    # công thức Delta trên mọi cặp lá của mọi cây nhỏ
    for f in [(3, 1, 4, 1, 5), (2, 7, 1, 8)]:
        for cay in moi_cay(tuple(range(len(f)))):
            dd = do_sau_cay(cay)
            for s, t in itertools.combinations(range(len(f)), 2):
                truoc = sum(f[i] * dd[i] for i in dd)
                sau = truoc - f[s] * dd[s] - f[t] * dd[t] + f[s] * dd[t] + f[t] * dd[s]
                assert sau - truoc == (f[s] - f[t]) * (dd[t] - dd[s])
    # Định lý 10.18, Hệ quả 10.19: Huffman tối ưu với mọi cách phá hòa, vét cạn
    so_bang = 0
    for k in range(2, 6):
        for w in itertools.product(range(1, 7), repeat=k):
            if list(w) != sorted(w) and k > 4:
                continue
            f = dict(enumerate(w))
            tot = toi_uu_vet_can(f)
            assert chi_phi(huffman(f, list(range(k))), f) == tot
            cay_huffman = moi_cay_huffman(w)
            chi_phi_moi_cay = {sum(w[i] * l for i, l in do_sau_cay(c).items())
                               for c in moi_cay(tuple(range(k))) if chuan_tac(c) in cay_huffman}
            assert chi_phi_moi_cay == {tot}
            n, I = sum(w), luong_tin_theo_dem(f)
            assert I - 1e-9 <= tot < I + n
            so_bang += 1
    # Ví dụ 10.10
    I = luong_tin_theo_dem(SO_DEM_AE)
    assert tron(87 / 39, 3) == 2.231 and tron(I / 39, 3) == 2.186 and tron(I / 39 + 1, 3) == 3.186
    assert tron(87 - I) == 1.75
    # Mệnh đề 10.20: k = 257
    f257 = {i: (i * 37) % 101 + 1 for i in range(257)}
    _, bo_dem = huffman_co_dem(f257, list(range(257)))
    assert bo_dem == {"vun_heap": 1, "lay_dinh": 513, "day_vao": 256, "ghep": 256} and 2 * 257 - 1 == 513
    # Bài tập 10.2
    assert tong_kraft((2, 2, 2, 2, 3)) == Fr(9, 8)
    assert tong_kraft((1, 3, 3, 3, 4)) == Fr(15, 16)
    assert cac_diem_dau((1, 3, 3, 3, 4)) == [0, Fr(1, 2), Fr(5, 8), Fr(3, 4), Fr(7, 8)]
    assert list(dung_ma(dict(enumerate((1, 3, 3, 3, 4)))).values()) == ["0", "100", "101", "110", "1110"]
    assert tong_kraft((2, 2, 2, 3, 4, 4)) == 1
    assert list(dung_ma(dict(enumerate((2, 2, 2, 3, 4, 4)))).values()) == ["00", "01", "10", "110", "1110", "1111"]
    assert sorted(len(c) for c in ["00", "01", "10", "111", "1100", "1101"]) == [2, 2, 2, 3, 4, 4]
    # Bài tập 10.3
    f = {"a": 4, "b": 2, "c": 1, "d": 1}
    l_sh = do_dai_shannon(f)
    assert list(l_sh.values()) == [1, 2, 3, 3] and list(dung_ma(l_sh).values()) == ["0", "10", "110", "111"]
    assert Fr(chi_phi(l_sh, f), 8) == Fr(7, 4) and entropy([Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 8)]) == 1.75
    # Bài tập 10.4
    f = {"E": 20, "A": 20, "X": 3, "Y": 3, "Z": 2}
    vet = vet_huffman(f, list("EAXYZ"))
    assert [(lay, moi[1]) for _, lay, moi in vet] == [
        ([("Z", 2), ("X", 3)], 5), ([("Y", 3), ("#5", 5)], 8), ([("#6", 8), ("E", 20)], 28),
        ([("A", 20), ("#7", 28)], 48)]
    ma = huffman(f, list("EAXYZ"))
    assert ma == {"A": "0", "E": "10", "Y": "110", "X": "1110", "Z": "1111"}
    assert chi_phi(ma, f) == 89 == 20 + 40 + 9 + 12 + 8
    I = luong_tin_theo_dem(f)
    assert tron(math.log2(48 / 20), 3) == 1.263 and tron(math.log2(48 / 2), 3) == 4.585
    assert tron(I) == 83.69 and tron(89 - I, 1) == 5.3
    # câu hỏi tự kiểm tra
    assert tong_kraft((1, 2, 2)) == 1 and list(dung_ma({"x": 1, "y": 2, "z": 2}).values()) == ["0", "10", "11"]
    w_ae = [SO_DEM_AE[s] for s in THU_TU_AE]
    cac_cay = [c for c in moi_cay(tuple(range(5))) if chuan_tac(c) in moi_cay_huffman(w_ae)]
    assert len(cac_cay) >= 2 and {sum(w_ae[i] * l for i, l in do_sau_cay(c).items()) for c in cac_cay} == {87}
    # đoạn cuối Mục 2
    assert 256 * 1 == 256 and 256 * 256 == 65536 and 65536 - 256 == 65280
    assert Fr(65280) / thap_phan("0.05") == 1305600
    bao(f"Mục 2.3: Ví dụ 10.9 (107; Delta = 20; công thức Delta trên mọi cây nhỏ); Định lý 10.18 và Hệ quả "
        f"10.19 bằng vét cạn trên {so_bang} bảng số đếm, với mọi cách phá hòa; Ví dụ 10.10 (2.231; 3.186; "
        "1.75); Mệnh đề 10.20 với k = 257 (513 LẤY-ĐỈNH, 256 ĐẨY-VÀO, 513 nút); Bài tập 10.2 (9/8; 15/16; 1), "
        "10.3 (1.75), 10.4 (89; 83.69; 5.3); câu hỏi tự kiểm tra (0, 10, 11; mọi cách phá hòa cho 87); "
        "65 280 byte, 1 305 600 byte")


# ---------------------------------------------------------------------------
# Mục 3
# ---------------------------------------------------------------------------

def cung_cay(a, b):
    return (a.w, a.ky_hieu, a.con) == (b.w, b.ky_hieu, b.con)


def kiem_muc_3_1():
    cay = cay_vi_du_10_11()
    assert danh_sach(cay) == [("A", 1), ("B", 2), ("C", 2), ("D", 2), ("(A, B)", 3), ("(C, D)", 4),
                              ("(#5, #6)", 7), ("E", 10), ("(#7, E)", 17)]
    assert kiem_anh_em(cay)
    assert {s: ma_tu(cay, s) for s in "EDCBA"} == {"E": "0", "D": "100", "C": "101", "B": "110", "A": "111"}
    # cây của ví dụ là danh sách các nút theo thứ tự bị lấy ra khỏi heap
    assert cung_cay(dung_cay_huffman([1, 2, 2, 2, 10], list("ABCDE")), cay)
    # Định lý 10.22: vét mọi cây với k' <= 6 lá
    so_cap = 0
    for k in range(2, 7):
        for w in itertools.combinations_with_replacement(range(0, 5) if k < 6 else range(1, 4), k):
            cay_huffman = moi_cay_huffman(w)
            for c in moi_cay(tuple(range(k))):
                anh_em, la_huffman = co_tinh_chat_anh_em(c, w), chuan_tac(c) in cay_huffman
                assert anh_em or not la_huffman                       # chiều thuận, kể cả lá nặng 0
                assert min(w) == 0 or anh_em == la_huffman            # chiều ngược khi mọi lá >= 1
                so_cap += 1
    # phản ví dụ: A1 | (B2 | (C2, D2))
    w = (1, 2, 2, 2)
    c = (0, (1, (2, 3)))
    assert sorted(hm.trong_so(v, w) for v in hm.cac_nut(c)) == [1, 2, 2, 2, 4, 6, 7]
    assert not co_tinh_chat_anh_em(c, w)
    assert sum(w[i] * l for i, l in do_sau_cay(c).items()) == 17 == 1 + 4 + 6 + 6
    assert toi_uu_vet_can(dict(enumerate(w))) == 14 == 2 * (1 + 2 + 2 + 2)
    bao(f"Mục 3.1: Ví dụ 10.11 (danh sách 1, 2, 2, 2, 3, 4, 7, 10, 17; E = 0, D = 100, C = 101, B = 110, "
        f"A = 111; trùng thứ tự lấy ra khỏi heap); Định lý 10.22 trên {so_cap} cặp (trọng số, cây) với "
        "k' <= 6; phản ví dụ A1 | (B2 | (C2, D2)) (17 so với 14)")


def kiem_muc_3_2():
    cay = cay_vi_du_10_11()
    vet = [vet_cap_nhat(cay, "A") for _ in range(4)]
    assert cay.w == [2, 2, 2, 4, 5, 6, 10, 11, 21]
    cay = cay_vi_du_10_11()
    vet_cap_nhat(cay, "A")
    assert cay.w == [2, 2, 2, 2, 4, 4, 8, 10, 18]
    assert vet[1] == [(1, 2, 4, True, 3, 6), (6, 4, 6, False, 5, 7), (7, 8, 7, False, 9, 9)]
    vet_cap_nhat(cay, "A")
    assert danh_sach(cay) == [("D", 2), ("B", 2), ("C", 2), ("A", 3), ("(D, B)", 4), ("(C, A)", 5),
                              ("(#5, #6)", 9), ("E", 10), ("(#7, E)", 19)]
    assert vet[2] == [(4, 3, 4, False, 4, 6), (6, 5, 6, False, 6, 7), (7, 9, 7, False, 10, 9)]
    vet_cap_nhat(cay, "A")
    assert cay.w == [2, 2, 2, 4, 4, 6, 10, 10, 20]
    assert vet[3] == [(4, 4, 5, True, 5, 7), (7, 10, 8, True, 11, 9)]
    vet_cap_nhat(cay, "A")
    assert danh_sach(cay) == [("D", 2), ("B", 2), ("C", 2), ("(D, B)", 4), ("A", 5), ("(C, #4)", 6),
                              ("E", 10), ("(A, #6)", 11), ("(E, #8)", 21)]
    assert do_dai_ma(cay) == {"E": 1, "A": 2, "C": 3, "B": 4, "D": 4} and tong_kraft(do_dai_ma(cay)) == 1
    # bất biến (I3) giữa chừng ở Ví dụ 10.12: sau khi A thành 3, #6 vẫn ghi 4, hai con có tổng 5
    cay = cay_vi_du_10_11()
    cap_nhat_cay(cay, "A")
    htn.doi_nut(cay, 0, 3)
    cay.w[3] += 1
    assert cay.w[5] == 4 and cay.w[cay.con[5][0]] + cay.w[cay.con[5][1]] == 5
    assert kiem_anh_em(cay, cho_phep_thieu=5) and not kiem_anh_em(cay)
    # Bổ đề 10.24, Định lý 10.25: mọi lần chạy Huffman trên trọng số nhỏ, tăng mỗi lá
    so_lan = 0
    for k in range(2, 6):
        for w in itertools.combinations_with_replacement(range(1, 5), k):
            for cay in moi_lan_chay(list(w), [chr(97 + i) for i in range(k)]):
                assert kiem_anh_em(cay)
                for s in list(cay.la):
                    c1, c2 = sao_chep(cay), sao_chep(cay)
                    vet_cap_nhat(c1, s)                          # assert Bổ đề 10.24 và (I1)-(I4) mỗi lượt
                    cap_nhat_cay(c2, s)
                    assert cung_cay(c1, c2) and kiem_anh_em(c2)
                    assert {t: c2.w[c2.la[t]] for t in c2.la} == {
                        t: cay.w[cay.la[t]] + (t == s) for t in cay.la}
                    so_lan += 1
    # dãy ngẫu nhiên có thêm lá trọng số 0
    rng = random.Random(25)
    for _ in range(200):
        cay = htn.cay_khoi_tao()
        for s in rng.choices("abcdefgh", k=rng.randint(1, 40)):
            if s not in cay.la:
                them_la(cay, s)
            c2 = sao_chep(cay)
            vet_cap_nhat(cay, s)
            cap_nhat_cay(c2, s)
            assert cung_cay(cay, c2) and kiem_anh_em(cay)
            so_lan += 1
    bao(f"Mục 3.2: Ví dụ 10.12 (danh sách 2, 2, 2, 2, 4, 4, 8, 10, 18; ba lượt; D2, B2, C2, A3, ..., gốc 19), "
        f"10.13 (4, 6, 10, 20; hai phép đổi; gốc 21; độ dài E 1, A 2, C 3, B 4, D 4); bất biến (I3) giữa chừng; "
        f"Bổ đề 10.24, Định lý 10.25 trên {so_lan} lần CẬP-NHẬT-CÂY")


def kiem_muc_3_3():
    # Ví dụ 10.14
    assert ord("E") == 69 and format(ord("E"), "08b") == "01000101"
    cay = cay_vi_du_10_14()
    cu = do_dai_ma(cay)
    them_la(cay, "E")
    assert danh_sach(cay) == [("E", 0), ("A", 1), ("(E, A)", 1), ("B", 2), ("C", 2), ("D", 3), ("(#3, B)", 3),
                              ("(C, D)", 5), ("(#7, #8)", 8)]
    hang = vet_cap_nhat(cay, "E")
    assert [(h[1], h[3], h[4]) for h in hang] == [(0, False, 1), (1, False, 2), (3, False, 4)]
    assert cay.w == [1, 1, 2, 2, 2, 3, 4, 5, 9]
    assert ma_tu(cay, "E") == "111" and ma_tu(cay, "A") == "110"
    moi = do_dai_ma(cay)
    assert [s for s in "ABCD" if moi[s] != cu[s]] == ["A"] and moi["A"] == cu["A"] + 1
    # Ví dụ 10.15
    cay = dung_cay_huffman([1, 3, 5, 7], list("ABCD"))
    assert danh_sach(cay) == [("A", 1), ("B", 3), ("(A, B)", 4), ("C", 5), ("D", 7), ("(#3, C)", 9),
                              ("(D, #6)", 16)]
    assert do_dai_ma(cay) == {"D": 1, "C": 2, "A": 3, "B": 3}
    # co giữ hình dạng: 1, 1, 3, 3, 6 làm tròn lên
    w = (1, 1, 3, 3, 6)
    assert {chuan_tac(c) for c in moi_cay(tuple(range(5))) if chuan_tac(c) in moi_cay_huffman(w)} == \
        {chuan_tac(c) for c in [(4, (2, (3, (0, 1)))), (4, (3, (2, (0, 1))))]}
    w_co = tuple((x + 1) // 2 for x in w)
    c = (4, (3, (2, (0, 1))))
    assert w_co == (1, 1, 2, 2, 3)
    assert sorted(hm.trong_so(v, w_co) for v in hm.cac_nut(c) if not isinstance(v, int)) == [2, 4, 6, 9]
    assert not co_tinh_chat_anh_em(c, w_co)
    # Bài tập 10.5
    c = ((0, 1), (2, 3))
    assert moi_cay_huffman((3, 3, 6, 6)) >= {chuan_tac(c)}
    w_a = tuple(x // 2 for x in (3, 3, 6, 6))
    assert w_a == (1, 1, 3, 3) and not co_tinh_chat_anh_em(c, w_a)
    assert dung_cay_huffman(list(w_a), list("ABCD")).w == [1, 1, 2, 3, 3, 5, 8]
    w_b = tuple((x + 1) // 2 for x in (3, 3, 6, 6))
    assert w_b == (2, 2, 3, 3) and co_tinh_chat_anh_em(c, w_b)
    assert sorted(hm.trong_so(v, w_b) for v in hm.cac_nut(c)) == [2, 2, 3, 3, 4, 6, 10]
    # phép co giữ ESCAPE, EOS nặng 1 và lá mới nặng 0
    cay = htn.cay_khoi_tao()
    for s in "aaab":
        if s not in cay.la:
            them_la(cay, s)
        cap_nhat_cay(cay, s)
    them_la(cay, "c")
    co_va_dung_lai(cay)
    assert {s: cay.w[i] for s, i in cay.la.items()} == {"ESCAPE": 1, "EOS": 1, "a": 2, "b": 1, "c": 0}
    assert kiem_anh_em(cay)
    # Mệnh đề 10.27: bộ mã và bộ giải mã của ghi chú; bản có bước co với W_max nhỏ
    assert ma_hoa_thich_nghi("") == "0" and giai_ma_thich_nghi("0") == ""
    rng = random.Random(27)
    so_thong_diep, bo_dem = 0, BoDem()
    for _ in range(300):
        bang_chu = "abcdefghij" if rng.random() < 0.5 else "abc"
        x = "".join(rng.choices(bang_chu, weights=range(len(bang_chu), 0, -1), k=rng.randint(0, 120)))
        bit = ma_hoa_thich_nghi(x)
        assert giai_ma_thich_nghi(bit) == x and ma_hoa_thich_nghi_co(x, 10 ** 9) == bit
        for W_max in (8, 16, 64):
            bit_co = ma_hoa_thich_nghi_co(x, W_max, bo_dem)
            assert giai_ma_thich_nghi_co(bit_co, W_max) == x
        so_thong_diep += 1
    assert bo_dem["lần co"] > 100
    # Mệnh đề 10.28: số lượt của CẬP-NHẬT-CÂY không quá k' - 1; khoảng cách giữa hai lần co
    rng = random.Random(28)
    lon_nhat = 0
    for _ in range(100):
        cay, dem = htn.cay_khoi_tao(), BoDem()
        for s in rng.choices("abcdefghijklmnop", k=200):
            if s not in cay.la:
                them_la(cay, s)
            truoc = dem["nut_cuoi_khoi"]
            cap_nhat_cay_co_dem(cay, s, dem)
            lon_nhat = max(lon_nhat, dem["nut_cuoi_khoi"] - truoc)
            assert dem["nut_cuoi_khoi"] - truoc <= len(cay.la) - 1
    for W_max in (256, 1024):
        dem_co = BoDem()
        x = "".join(rng.choices([chr(c) for c in range(33, 33 + 40)], k=6 * W_max))
        assert giai_ma_thich_nghi_co(ma_hoa_thich_nghi_co(x, W_max, dem_co), W_max) == x
        k_ = dem_co["số lá"]
        assert dem_co["lần co"] >= 3 and dem_co["gốc sau co lớn nhất"] <= (W_max + k_) / 2
        assert dem_co["ký hiệu giữa hai lần co nhỏ nhất"] >= W_max - (W_max + k_) // 2
    assert (32768 + 258) // 2 == 16513 and 32768 - 16513 == 16255
    # câu hỏi tự kiểm tra
    cay = cay_vi_du_10_11()
    cap_nhat_cay(cay, "A")
    sai = sao_chep(cay)
    htn.doi_nut(sai, 0, 1)                     # đổi A với B thay cho D
    sai.w[1] += 1
    assert htn.nut_cuoi_khoi(cay, 0) == 3 and sai.w[:4] == [2, 3, 2, 2] and sai.w[1] > sai.w[2]
    cay = htn.cay_khoi_tao()
    assert ma_tu(cay, "ESCAPE") == "1" and format(ord("a"), "08b") == "01100001" and ord("a") == 97
    them_la(cay, "a")
    assert danh_sach(cay) == [("a", 0), ("ESCAPE", 1), ("(a, ESCAPE)", 1), ("EOS", 1), ("(#3, EOS)", 2)]
    hang = vet_cap_nhat(cay, "a")
    assert hang[1][:4] == (3, 1, 4, True) and ma_tu(cay, "EOS") == "1" and cay.la["EOS"] == 2
    assert ma_hoa_thich_nghi("a") == "1" + "01100001" + "1"
    # đoạn cuối Mục 3
    H = entropy([0.9, 0.1])
    assert tron(H, 3) == 0.469 and tron(1 - H, 3) == 0.531 and 1 - H > H
    bao(f"Mục 3.3: Ví dụ 10.14 (ESCAPE rồi 01000101; danh sách sau THÊM-LÁ; 1, 1, 2, 2, 2, 3, 4, 5, 9; "
        f"E = 111, A = 110; chỉ A dài thêm 1 bit); Ví dụ 10.15; cây 1, 1, 3, 3, 6 làm tròn lên mất tính chất "
        f"anh em; Bài tập 10.5; phép co giữ ESCAPE, EOS, lá nặng 0; Mệnh đề 10.27 trên {so_thong_diep} thông "
        f"điệp, có {bo_dem['lần co']} lần co; Mệnh đề 10.28 (số lượt <= k' - 1, lớn nhất {lon_nhat}; gốc sau co "
        "<= (W_max + k')/2; 16 513; 16 255); câu hỏi tự kiểm tra (đổi với B làm danh sách giảm; '1' "
        "'01100001' '1'); H = 0.469, 1 - H = 0.531")


# ---------------------------------------------------------------------------
# Mục 4
# ---------------------------------------------------------------------------

def kiem_muc_4():
    # Ví dụ 10.16
    assert [F_BILL_GATES[s] for s in " ABEGILST"] == [thap_phan(v) for v in
                                                       "0 0.1 0.2 0.3 0.4 0.5 0.6 0.8 0.9".split()]
    vet = vet_khoang(BILL_GATES, P_BILL_GATES, F_BILL_GATES)
    assert [a for a, _ in vet] == [thap_phan(v) for v in (
        "0.2 0.25 0.256 0.2572 0.2572 0.257216 0.2572164 0.25721676 0.257216772 0.2572167752").split()]
    assert [w for _, w in vet] == [Fr(1, 10), Fr(1, 100), Fr(2, 1000), Fr(4, 10 ** 4), Fr(4, 10 ** 5),
                                   Fr(4, 10 ** 6), Fr(4, 10 ** 7), Fr(4, 10 ** 8), Fr(4, 10 ** 9), Fr(4, 10 ** 10)]
    assert vet[-1][1] == Fr(1, 10) ** 8 * Fr(2, 10) ** 2
    assert tron(luong_tin(BILL_GATES, P_BILL_GATES)) == 31.22
    assert (vet[2][0], vet[2][0] + vet[2][1]) == (thap_phan("0.256"), thap_phan("0.258"))
    assert ma_so_hoc.tim_ky_hieu(thap_phan("0.2"), P_BILL_GATES, F_BILL_GATES) == "B"
    # Mệnh đề 10.31 trên mô hình ba ký hiệu, n <= 4
    p, F = mo_hinh_so_thuc({"a": Fr(1, 5), "b": Fr(1, 2), "c": Fr(3, 10)})
    for n in range(0, 5):
        cac_khoang = sorted(khoang_chuoi(x, p, F) for x in itertools.product("abc", repeat=n))
        assert cac_khoang[0][0] == 0 and sum(w for _, w in cac_khoang) == 1
        assert all(a + w == a2 for (a, w), (a2, _) in zip(cac_khoang, cac_khoang[1:]))
        for x in itertools.product("abc", repeat=n):
            vet = [(Fr(0), Fr(1))] + vet_khoang(x, p, F)
            assert all(a0 <= a1 and a1 + w1 <= a0 + w0 for (a0, w0), (a1, w1) in zip(vet, vet[1:]))
            assert vet[-1][1] == math.prod(p[s] for s in x)
    # Ví dụ 10.17
    vet = vet_khoang(BAY_A_EOS, P_BAY_A, F_BAY_A)
    assert [w for _, w in vet[:7]] == [Fr(9, 10) ** t for t in range(1, 8)]
    assert [tron(w, 7) for _, w in vet[:7]] == [0.9, 0.81, 0.729, 0.6561, 0.59049, 0.531441, 0.4782969]
    a8, w8 = vet[-1]
    assert a8 == thap_phan("0.43046721") and w8 == thap_phan("0.04782969")
    assert so_bit_chon_diem(w8) == 6 == math.ceil(luong_tin(BAY_A_EOS, P_BAY_A)) + 1
    assert tron(w8 / 2, 8) == 0.02391485 and tron(a8 + w8 / 2, 5) == 0.45438
    assert tron((a8 + w8 / 2) * 64) == 29.08 and int((a8 + w8 / 2) * 64) == 29 and format(29, "06b") == "011101"
    assert ma_hoa_so_hoc(BAY_A_EOS, P_BAY_A, F_BAY_A) == "011101"
    vg = vet_giai_ma("011101", P_BAY_A, F_BAY_A)
    assert [tron(z, 6) for z, _ in vg] == [0.453125, 0.503472, 0.559414, 0.621571, 0.690634, 0.767371,
                                           0.852635, 0.947372]
    assert [s for _, s in vg] == BAY_A_EOS and giai_ma_so_hoc("011101", P_BAY_A, F_BAY_A) == BAY_A_EOS
    # BILL GATES: 33 bit; giải mã a_10 không có EOS
    a10, w10 = khoang_chuoi(BILL_GATES, P_BILL_GATES, F_BILL_GATES)
    assert so_bit_chon_diem(w10) == 33 == math.ceil(31.22) + 1
    x, cac_zeta = giai_ma_n(a10, P_BILL_GATES, F_BILL_GATES, 11)
    assert "".join(x[:10]) == BILL_GATES and cac_zeta[10] == 0 and x[10] == " "
    # Mệnh đề 10.33, Định lý 10.34(b): thông điệp kết thúc bằng EOS, độ dài khác nhau
    p, F = mo_hinh_so_thuc({"a": Fr(1, 2), "b": Fr(1, 4), "EOS": Fr(1, 4)})
    thong_diep = [list(y) + ["EOS"] for n in range(0, 6) for y in itertools.product("ab", repeat=n)]
    cac_khoang = sorted(khoang_chuoi(x, p, F) for x in thong_diep)
    assert all(a + w <= a2 for (a, w), (a2, _) in zip(cac_khoang, cac_khoang[1:]))
    cac_ma = {tuple(x): ma_hoa_so_hoc(x, p, F) for x in thong_diep}
    assert la_ma_tien_to(cac_ma)
    assert all(giai_ma_so_hoc(c, p, F) == list(x) for x, c in cac_ma.items())
    # Ví dụ 10.18
    assert khoang_ma("011101") == (thap_phan("0.453125"), thap_phan("0.46875"))
    assert nam_trong("01110", a8, w8) and khoang_ma("01110") == (thap_phan("0.4375"), thap_phan("0.46875"))
    assert not nam_trong("0111", a8, w8) and khoang_ma("0111")[1] == Fr(1, 2)
    assert chuoi_ngan_nhat(a8, w8) == "01110"
    assert a8 <= Fr(int("0111", 2), 16) < a8 + w8
    assert Fr(int("01111111", 2), 256) == Fr(127, 256) and tron(Fr(127, 256), 3) == 0.496 and Fr(127, 256) >= a8 + w8
    # Định lý 10.34 trên thông điệp ngẫu nhiên
    rng = random.Random(34)
    for _ in range(300):
        k = rng.randint(2, 5)
        f = [rng.randint(1, 9) for _ in range(k)]
        p, F = mo_hinh_so_thuc({chr(97 + i): Fr(f[i], sum(f)) for i in range(k)})
        x = rng.choices(list(p), k=rng.randint(1, 30))
        a, w = khoang_chuoi(x, p, F)
        u = ma_hoa_so_hoc(x, p, F)
        I = luong_tin(x, p)
        assert nam_trong(u, a, w) and I - 1e-9 <= len(u) < I + 2
        assert len(chuoi_ngan_nhat(a, w)) >= I - 1e-9
    # Hệ quả 10.35: kỳ vọng đúng của lambda, n đã biết
    p, F = mo_hinh_so_thuc({"a": Fr(1, 2), "b": Fr(1, 3), "c": Fr(1, 6)})
    H = entropy(p)
    for n in range(1, 7):
        E = sum(math.prod(p[s] for s in x) * so_bit_chon_diem(khoang_chuoi(x, p, F)[1])
                for x in itertools.product("abc", repeat=n))
        assert n * H <= E < n * H + 2
    # Bài tập 10.6
    p, F = mo_hinh_so_thuc({"a": thap_phan("0.2"), "b": thap_phan("0.5"), "c": thap_phan("0.3")})
    vet = vet_khoang("bac", p, F)
    assert vet == [(thap_phan("0.2"), thap_phan("0.5")), (thap_phan("0.2"), thap_phan("0.1")),
                   (thap_phan("0.27"), thap_phan("0.03"))]
    assert tron(-math.log2(0.03)) == 5.06 and so_bit_chon_diem(thap_phan("0.03")) == 7
    assert thap_phan("0.285") * 128 == thap_phan("36.48") and ma_hoa_so_hoc("bac", p, F) == "0100100"
    assert khoang_ma("0100100") == (thap_phan("0.28125"), thap_phan("0.2890625"))
    assert chuoi_ngan_nhat(thap_phan("0.27"), thap_phan("0.03")) == "010010"
    assert khoang_ma("010010") == (thap_phan("0.28125"), thap_phan("0.296875")) and Fr(1, 32) > thap_phan("0.03")
    x, cac_zeta = giai_ma_n(thap_phan("0.49"), p, F, 3)
    assert "".join(x) == "bbc" and cac_zeta[1:3] == [thap_phan("0.58"), thap_phan("0.76")]
    # câu hỏi tự kiểm tra; độ dài thanh ghi
    assert vet_khoang("LL", P_BILL_GATES, F_BILL_GATES) == [(thap_phan("0.6"), thap_phan("0.2")),
                                                           (thap_phan("0.72"), thap_phan("0.04"))]
    assert tron(math.log2(10)) == 3.32 and 20 * math.log2(10) > 64
    bao("Mục 4: Ví dụ 10.16 (mười hàng a_t, w_t; 4e-10; 31.22 bit; [0.256; 0.258)); Mệnh đề 10.31 với n <= 4; "
        "Ví dụ 10.17 (w_t; 0.43046721; 0.04782969; lambda = 6; 0.45438; 29.08; 011101; tám giá trị zeta); "
        "BILL GATES (33 bit; zeta = 0 thuộc khoảng trắng); Mệnh đề 10.33 trên 63 thông điệp có EOS; Ví dụ 10.18 "
        "(01110; 0111; 127/256); Định lý 10.34 trên 300 thông điệp; Hệ quả 10.35 với n <= 6; Bài tập 10.6 "
        "([0.27; 0.3); 5.06; 0100100; 010010; bbc); câu hỏi tự kiểm tra ([0.72; 0.76)); 20 ký hiệu vượt 64 bit")


# ---------------------------------------------------------------------------
# Mục 5
# ---------------------------------------------------------------------------

def moi_mo_hinh(N, k):
    """Mọi bảng số đếm f_1, ..., f_k >= 1 có tổng N."""
    for cat in itertools.combinations(range(1, N), k - 1):
        yield [b - a for a, b in zip((0,) + cat, cat + (N,))]


def kiem_muc_5():
    # Ví dụ 10.19
    f_bg = {s: 2 if s == "L" else 1 for s in " ABEGILST"}
    G_bg, N_bg = mo_hinh_nguyen(f_bg)
    hang, dong = ma_hoa_thap_phan(BILL_GATES, G_bg, f_bg, N_bg)
    assert hang == [("B", 29999, 20000, "2", 99999, 0), ("I", 59999, 50000, "5", 99999, 0),
                    ("L", 79999, 60000, "", 79999, 60000), ("L", 75999, 72000, "7", 59999, 20000),
                    (" ", 23999, 20000, "2", 39999, 0), ("G", 19999, 16000, "1", 99999, 60000),
                    ("A", 67999, 64000, "6", 79999, 40000), ("T", 79999, 76000, "7", 99999, 60000),
                    ("E", 75999, 72000, "7", 59999, 20000), ("S", 55999, 52000, "5", 59999, 20000)]
    assert dong == "25721677520" and thap_phan("0." + dong) == khoang_chuoi(BILL_GATES, P_BILL_GATES, F_BILL_GATES)[0]
    assert xoa_chu_so_thu_hai(40344, 39810) == (43449, 38100)
    # Định nghĩa 10.36, Ví dụ 10.20
    assert msn.R == 16 and msn.Q == 16384
    hang, cuoi, dong = vet_ma_hoa_nguyen("cbb", G_CBB, F_CBB, N_CBB)
    assert G_CBB == {"a": 0, "b": 1, "c": 3} and N_CBB == 10
    assert [(b, nhi_phan(lo), nhi_phan(hi), th, ph, m) for b, lo, hi, th, ph, m in hang] == [
        ("c: thu hẹp", "0100110011001100", "1111111111111111", "dừng", "", 0),
        ("b: thu hẹp", "0101111010110111", "1000001010001101", "khoảng giữa", "", 1),
        ("", "0011110101101110", "1000010100011011", "dừng", "", 1),
        ("b: thu hẹp", "0100010010011001", "0101001011101110", "nửa dưới", "01", 0),
        ("", "1000100100110010", "1010010111011101", "nửa trên", "1", 0),
        ("", "0001001001100100", "0100101110111011", "nửa dưới", "0", 0),
        ("", "0010010011001000", "1001011101110111", "dừng", "", 0)]
    assert [(lo, hi) for b, lo, hi, *_ in hang if b] == [(19660, 65535), (24247, 33421), (17561, 21230)]
    assert cuoi == "01" and dong == "011001" == ma_hoa_nguyen("cbb", G_CBB, F_CBB, N_CBB)
    p, F = mo_hinh_so_thuc({s: Fr(F_CBB[s], N_CBB) for s in "abc"})
    assert [(a, a + w) for a, w in vet_khoang("cbb", p, F)] == [
        (thap_phan("0.3"), 1), (thap_phan("0.37"), thap_phan("0.51")), (thap_phan("0.384"), thap_phan("0.412"))]
    assert Fr(int(dong, 2), 64) == thap_phan("0.390625") and thap_phan("0.384") <= Fr(25, 64) < thap_phan("0.412")
    # bộ giải mã: hai ký hiệu đầu
    code = int(dong.ljust(16, "0"), 2)
    assert code == 25600 and tim_so_dem(code, 0, 65535, 10) == 3 == (25601 * 10 - 1) // 65536
    tt = {"low": 0, "high": 65535}
    thu_hep_nguyen(tt, G_CBB, F_CBB, N_CBB, "c")
    assert tt["low"] == 19660 and tt["high"] - tt["low"] + 1 == 45876 and truong_hop(tt["low"], tt["high"]) == "dừng"
    assert code - tt["low"] + 1 == 5941 and tim_so_dem(code, tt["low"], tt["high"], 10) == 1
    assert giai_ma_nguyen(dong, G_CBB, F_CBB, N_CBB, 3) == "cbb"
    # Bổ đề 10.38 trên Ví dụ 10.20
    psi_nguoc = lambda y: (y - Fr(1, 2)) / 2 + Fr(1, 2)
    I1 = (Fr(17561, 65536), Fr(21231, 65536))
    I0 = (Fr(19660, 65536), Fr(65536, 65536))
    assert tron(psi_nguoc(I1[0]), 5) == 0.38398 and tron(psi_nguoc(I1[1]), 5) == 0.41198
    assert I0[0] <= psi_nguoc(I1[0]) and psi_nguoc(I1[1]) <= I0[1]
    assert Fr(1, 4) <= psi_nguoc(I1[0]) and psi_nguoc(I1[1]) <= Fr(1, 2)
    for m in range(0, 12):                                   # z(0 1^m) = 1/2 - 2^-(m+1)
        assert khoang_ma("0" + "1" * m) == (Fr(1, 2) - Fr(1, 2 ** (m + 1)), Fr(1, 2))
        assert khoang_ma("1" + "0" * m) == (Fr(1, 2), Fr(1, 2) + Fr(1, 2 ** (m + 1)))
    # Bổ đề 10.39 và điểm của KẾT-THÚC-DÒNG: vét mọi trạng thái dừng với R = 6
    so_trang_thai = 0
    with thanh_ghi(6):
        Q6 = msn.Q
        mo_hinh = [f for k in (2, 3) for N in (3, 5, Q6 - 1, Q6) if N >= k for f in moi_mo_hinh(N, k)]
        trang_thai = [(lo, hi) for lo in range(64) for hi in range(lo, 64) if truong_hop(lo, hi) == "dừng"]
        trang_thai.append((0, 63))
        for lo, hi in trang_thai:
            assert hi - lo + 1 >= Q6 + 2
            ra = []
            ket_thuc_dong({"low": lo, "high": hi, "m": 0}, ra)
            assert lo <= (2 * ra[0] + ra[1]) * Q6 <= hi             # điểm 1/4 hoặc 1/2 nằm trong khoảng
            for f in mo_hinh:
                G, N = mo_hinh_nguyen(dict(enumerate(f)))
                ff = dict(enumerate(f))
                for s in ff:
                    tt = {"low": lo, "high": hi}
                    thu_hep_nguyen(tt, G, ff, N, s)
                    assert lo <= tt["low"] <= tt["high"] <= hi
                    so_trang_thai += 1
        # Mệnh đề 10.40: mọi thông điệp độ dài <= 5 trên ba ký hiệu, R = 6
        so_thong_diep = 0
        for f in [(1, 1, 1), (1, 2, 13), (5, 5, 6), (1, 14, 1)]:
            ff = dict(zip("abc", f))
            G, N = mo_hinh_nguyen(ff)
            for n in range(1, 6):
                for x in itertools.product("abc", repeat=n):
                    assert giai_ma_nguyen(ma_hoa_nguyen(x, G, ff, N), G, ff, N, n) == "".join(x)
                    so_thong_diep += 1
    assert msn.R == 16 and msn.Q == 16384
    # Mệnh đề 10.40, 10.41 trên thông điệp ngẫu nhiên, R = 16, hạt giống cố định
    rng = random.Random(41)
    khe_nho_nhat, so_mo_phong = float("inf"), 0
    for _ in range(1500):
        k = rng.randint(2, 6)
        N = rng.choice([msn.Q, msn.Q - 1, rng.randint(k, msn.Q), 100, k])
        cat = sorted(rng.sample(range(1, N), k - 1))
        ff = dict(zip("abcdef", [b - a for a, b in zip([0] + cat, cat + [N])]))
        G, N = mo_hinh_nguyen(ff)
        trong_so = [1 / v for v in ff.values()] if rng.random() < 0.5 else list(ff.values())
        x = rng.choices(list(ff), weights=trong_so, k=rng.randint(1, 600))
        hang, _, dong = vet_ma_hoa_nguyen(x, G, ff, N)
        assert dong == ma_hoa_nguyen(x, G, ff, N)
        assert giai_ma_nguyen(dong, G, ff, N, len(x)) == "".join(x)
        so_luot = sum(1 for h in hang if h[3] != "dừng")
        assert len(dong) == so_luot + 2                           # Mệnh đề 10.41(a)
        I, d, can = can_menh_de_10_41(x, ff, N)
        assert len(dong) <= can + 1e-9                            # Mệnh đề 10.41(b)
        khe_nho_nhat = min(khe_nho_nhat, can - len(dong))
        so_mo_phong += 1
    # ví dụ cuối Mục 5.3: N = Q, f_a = 3, 1 000 chữ a
    ff = {"a": 3, "z": msn.Q - 3}
    G, N = mo_hinh_nguyen(ff)
    I, d, can = can_menh_de_10_41("a" * 1000, ff, N)
    assert G["a"] == 0 and round(I) == 12415 and tron(delta(3, N), 3) == 0.585 and round(can) == 13002
    assert len(ma_hoa_nguyen("a" * 1000, G, ff, N)) == 12501
    # câu hỏi tự kiểm tra; Bài tập 10.7
    assert truong_hop(20000, 45000) == "khoảng giữa" and 3 * msn.Q == 49152
    assert 16386 // 20000 == 0
    ff = {"A": 5, "B": 2, "C": 3, "D": 3, "E": 8}
    G, N = mo_hinh_nguyen(ff)
    assert G == {"A": 0, "B": 5, "C": 7, "D": 10, "E": 13} and N == 21 <= msn.Q
    assert 24577 * 21 - 1 == 516116 and tim_so_dem(24576, 0, 65535, N) == 7
    assert 40961 * 21 - 1 == 860180 and tim_so_dem(40960, 0, 65535, N) == 13
    chon = lambda c: next(s for s in G if G[s] <= c < G[s] + ff[s])
    assert chon(7) == "C" and chon(13) == "E"
    # đoạn cuối Mục 5: ab lặp 500 lần
    assert luong_tin("ab" * 500, {"a": Fr(1, 2), "b": Fr(1, 2)}) == 1000
    assert tron(-math.log2(0.99), 4) == 0.0145 and tron(1 + 999 * -math.log2(0.99), 1) == 15.5
    bao(f"Mục 5: Ví dụ 10.19 (mười hàng; 0.25721677520 bằng a_10); tràn dưới 43449, 38100; Ví dụ 10.20 (bảy "
        f"hàng; 011001; 0.390625; ba khoảng chuỗi; code 25 600, count 3 rồi 1); Bổ đề 10.38 (0.38398; 0.41198); "
        f"Bổ đề 10.39 và điểm của KẾT-THÚC-DÒNG trên {so_trang_thai} phép thu hẹp với R = 6; Mệnh đề 10.40 "
        f"trên {so_thong_diep} thông điệp với R = 6; Mệnh đề 10.40, 10.41 trên {so_mo_phong} thông điệp ngẫu "
        f"nhiên với R = 16 (khe nhỏ nhất của cận {khe_nho_nhat:.4f} bit); 12 415, 0.585, 13 002, 12 501; câu hỏi "
        "tự kiểm tra; Bài tập 10.7 (G, N = 21; C; E); 1 000 và 15.5 bit")


# ---------------------------------------------------------------------------
# Đọc thêm, tình huống, tóm tắt
# ---------------------------------------------------------------------------

def kiem_doc_them():
    assert [fib(i) for i in range(7)] == [1, 1, 2, 3, 5, 8, 13]
    assert fib(22) == 28657 <= 32768 < fib(23) == 46368
    # sáu lá 1, 1, 1, 2, 3, 5, phá hòa ưu tiên nút vừa tạo (khóa (trọng số, -số thứ tự))
    w = [1, 1, 1, 2, 3, 5]
    heap = [(x, -i, i) for i, x in enumerate(w)]
    heapq.heapify(heap)
    so_nut, cay, trong = len(w), {}, []
    while len(heap) > 1:
        a, b = heapq.heappop(heap), heapq.heappop(heap)
        cay[so_nut] = (a[2], b[2])
        trong.append(a[0] + b[0])
        heapq.heappush(heap, (a[0] + b[0], -so_nut, so_nut))
        so_nut += 1

    def sau(v):
        return 0 if v not in cay else 1 + max(sau(cay[v][0]), sau(cay[v][1]))

    assert trong == [2, 3, 5, 8, 13] and sau(heap[0][2]) == 5 and trong[-1] == fib(6)
    # Nhận xét 10.43 trên mọi cây Huffman nhỏ: gốc >= fib(l + 1) với l là độ dài từ mã lớn nhất
    so_cay = 0
    for k in range(2, 7):
        for w in itertools.combinations_with_replacement(range(1, 6 if k < 6 else 4), k):
            cay_huffman = moi_cay_huffman(w)
            for c in moi_cay(tuple(range(k))):
                if chuan_tac(c) in cay_huffman:
                    assert sum(w) >= fib(max(do_sau_cay(c).values()) + 1)
                    so_cay += 1
    l = max(l for l in range(40) if fib(l + 1) <= 32768)
    assert l == 21 and 2 ** 21 < 2 ** 32
    bao(f"Đọc thêm: fib(6) = 13, fib(22) = 28 657, fib(23) = 46 368; sáu lá 1, 1, 1, 2, 3, 5 (2, 3, 5, 8, 13; "
        f"từ mã dài 5 bit); Nhận xét 10.43 trên {so_cay} cây Huffman; từ mã dài tới 21 bit")


def kiem_tinh_huong():
    # Tình huống 10.1
    n0 = 100000
    I = n0 * math.log2(16383 / 16382) + math.log2(16383)
    assert tron(n0 * math.log2(16383 / 16382)) == 8.81 and tron(math.log2(16383)) == 14.00 and tron(I) == 22.81
    assert math.ceil(I) + 1 == 24 and abs(I - round(I)) > 0.1
    ff = {"0": 16382, "EOS": 1}
    G, N = mo_hinh_nguyen(ff)
    assert N == 16383 <= msn.Q
    x = ["0"] * n0 + ["EOS"]
    dong = ma_hoa_nguyen(x, G, ff, N)
    _, _, can = can_menh_de_10_41(x, ff, N)
    assert len(dong) <= can and giai_ma_nguyen(dong, G, ff, N, n0 + 1) == "0" * n0 + "EOS"
    assert len(dong) < n0 + 1
    # Tình huống 10.3: bộ giải mã thiếu phép đổi
    ma, giai = cay_vi_du_10_11(), cay_vi_du_10_11()
    doc = []
    for _ in range(3):
        tu = ma_tu(ma, "A")
        nguoc = {ma_tu(giai, s): s for s in giai.la}
        doc.append((tu, nguoc[tu]))
        cap_nhat_cay(ma, "A")
        cap_nhat_khong_doi(giai, nguoc[tu])
    assert doc == [("111", "A"), ("111", "A"), ("100", "D")]
    bao(f"Tình huống 10.1 (8.81 + 14.00 = 22.81 bit; lambda = 24; bộ mã nguyên R = 16 phát {len(dong)} bit, "
        f"không quá cận {can:.2f}); Tình huống 10.3 (hai chữ A đầu đúng, chữ A thứ ba có từ mã 100 bị đọc "
        "thành D)")


def kiem_tom_tat():
    ma = huffman({"a": 2, "b": 1, "c": 1}, list("abc"))
    P = [Fr(1, 2), Fr(1, 4), Fr(1, 4)]
    assert ma == {"a": "0", "b": "10", "c": "11"} and entropy(P) == 1.5 == sum(p * len(c) for p, c in zip(P, ma.values()))
    ma = huffman({"a": 95, "b": 5}, list("ab"))
    assert chi_phi(ma, {"a": 20, "b": 0}) == 20
    assert tron(-math.log2(0.95), 3) == 0.074 and tron(20 * -math.log2(0.95)) == 1.48
    bao("Câu hỏi ôn cuối chương: H = 1.5, mã 0, 10, 11; 20 bit so với 1.48 bit")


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


def ma_tu_cay_lay_ra(cay, lat=()):
    """Bài tập 10.8: ở mỗi nút trong, con lấy ra trước (cay.con[u][0]) nhận bit 0, trừ nút trong lat."""
    ma = {}
    for s in "ABCDE":
        bit, v = "", cay.la[s]
        while cay.cha[v] is not None:
            u = cay.cha[v]
            bit = str(int((v != cay.con[u][0]) != (u in lat))) + bit
            v = u
        ma[s] = bit
    return ma


def ky_hieu_chac_chan(ma, da_doc, do_dai_toi_da):
    """Bài tập 10.9(b): tiền tố chung của mọi thông điệp (dài tới do_dai_toi_da) có dòng bit bắt
    đầu bằng da_doc."""
    ung_vien = [x for n in range(1, do_dai_toi_da + 1) for x in itertools.product(ma, repeat=n)
                if "".join(ma[s] for s in x).startswith(da_doc)]
    chung = []
    for cot in zip(*ung_vien):
        if len(set(cot)) > 1:
            break
        chung.append(cot[0])
    return "".join(chung)


def kraft_quy_nap(C):
    """Bài tập 10.10: tổng Kraft tính bằng cách tách C theo bit đầu, như phép quy nạp."""
    if C == {""}:
        return Fr(1)
    return sum(Fr(1, 2) * kraft_quy_nap({u[1:] for u in C if u[0] == b}) for b in "01"
               if any(u[0] == b for u in C))


def kiem_tep_bai_tap():
    """Các số trong lời giải của tệp bài tập ../exercises.md và năm khối mã của mục Thực hành."""
    duong_dan = THU_MUC.parent / "exercises.md"
    if not duong_dan.exists():
        bao(f"Tệp bài tập: không có {duong_dan}, bỏ qua")
        return
    so_khoi = chay_khoi_thuc_hanh(duong_dan)
    assert so_khoi == 5, so_khoi
    # 10.8, 10.17
    cay = dung_cay_huffman([SO_DEM_AE[s] for s in THU_TU_AE], THU_TU_AE)
    ma = ma_tu_cay_lay_ra(cay)
    assert ma == {"A": "0", "B": "111", "C": "110", "D": "101", "E": "100"} and chi_phi(ma, SO_DEM_AE) == 87
    trong = [i for i, c in enumerate(cay.con) if c]
    moi_ma = [ma_tu_cay_lay_ra(cay, lat) for r in range(5) for lat in itertools.combinations(trong, r)]
    assert len(trong) == 4 and len({tuple(m.values()) for m in moi_ma}) == 16
    assert all(map(la_ma_tien_to, moi_ma)) and {chi_phi(m, SO_DEM_AE) for m in moi_ma} == {87}
    ma_ng = {"A": "0", "B": "100", "C": "101", "D": "110", "E": "111"}
    assert dung_ma({"A": 1, "B": 3, "C": 3, "D": 3, "E": 3}) == ma_ng and ma_ng in moi_ma
    goc = next(u for u in trong if cay.cha[u] is None)
    lat_ng = next(lat for r in range(5) for lat in itertools.combinations(trong, r)
                  if ma_tu_cay_lay_ra(cay, lat) == ma_ng)
    assert len(lat_ng) == 3 and goc not in lat_ng
    assert {s: (ma[s], ma_ng[s]) for s in "BCDE"} == {"E": ("100", "111"), "D": ("101", "110"),
                                                       "C": ("110", "101"), "B": ("111", "100")}
    assert tong_kraft([1, 3, 3, 3, 3]) == 1
    # 10.9, 10.15
    for k in range(3, 9):
        mot_ngoi = {i: "1" + "0" * (i - 1) for i in range(1, k + 1)}
        assert not la_ma_tien_to(mot_ngoi) and tong_kraft([len(u) for u in mot_ngoi.values()]) == 1 - Fr(1, 2 ** k)
    mot_ngoi = {"a": "1", "b": "10", "c": "100"}
    assert all(len(moi_cach_doc(mot_ngoi, "".join(mot_ngoi[s] for s in x))) == 1
               for n in range(1, 7) for x in itertools.product(mot_ngoi, repeat=n))
    dong = "110100"
    assert [ky_hieu_chac_chan(mot_ngoi, dong[:i], 6) for i in range(1, 7)] == ["", "a", "a", "ab", "ab", "abc"]
    assert dung_ma({1: 1, 2: 2, 3: 3}) == {1: "0", 2: "10", 3: "110"}
    # 10.10, 10.11, 10.16
    C = {"0", "10", "110", "111"}
    assert kraft_quy_nap(C) == 1 == tong_kraft([1, 2, 3, 3])
    assert kraft_quy_nap({"0"}) == Fr(1, 2) and kraft_quy_nap({u[1:] for u in C if u[0] == "1"}) == 1
    rng = random.Random(1010)
    for _ in range(300):
        bo = sorted(rng.choice(range(1, 7)) for _ in range(rng.randint(1, 8)))
        if tong_kraft(bo) <= 1:
            ma_r = dung_ma(dict(enumerate(bo)))
            assert kraft_quy_nap(set(ma_r.values())) == tong_kraft(bo) <= 1
    assert sum(len(u) > 2 for u in C) == 2 and len(C) == 2 ** 2
    # 10.12, 10.18
    cay = cay_vi_du_10_11()
    for _ in range(4):
        cap_nhat_cay(cay, "A")
    assert [w for _, w in danh_sach(cay)] == [2, 2, 2, 4, 5, 6, 10, 11, 21]
    assert vet_cap_nhat(cay, "A") == [(5, 5, 5, False, 6, 8), (8, 11, 8, False, 12, 9)]
    assert [w for _, w in danh_sach(cay)] == [2, 2, 2, 4, 6, 6, 10, 12, 22]
    truoc = {s: ma_tu(cay, s) for s in "ABCD"}
    assert truoc == {"A": "01", "B": "0000", "C": "001", "D": "0001"}
    assert vet_cap_nhat(cay, "A") == [(5, 6, 6, True, 7, 8), (8, 12, 8, False, 13, 9)]
    assert [ten for ten, _ in danh_sach(cay)][4:8] == ["(C, #4)", "A", "E", "(#5, A)"]
    sau = {s: ma_tu(cay, s) for s in "ABCDE"}
    assert sau == {"A": "00", "B": "0100", "C": "011", "D": "0101", "E": "1"}
    assert all(len(truoc[s]) == len(sau[s]) and truoc[s][1] != sau[s][1] for s in "ABCD")
    so_doi = []
    while do_dai_ma(cay)["A"] > 1:
        so_doi.append(sum(h[3] for h in vet_cap_nhat(cay, "A")))
    assert cay.w[cay.la["A"]] == 11 and so_doi == [0, 0, 0, 1]
    assert danh_sach(cay) == [("D", 2), ("B", 2), ("C", 2), ("(D, B)", 4), ("(C, #4)", 6), ("E", 10),
                              ("A", 11), ("(#5, E)", 16), ("(A, #8)", 27)]
    w = {s: cay.w[cay.la[s]] for s in "ABCDE"}
    assert chi_phi(do_dai_ma(cay), w) == 53 == chi_phi(huffman(w, list("ABCDE")), w)
    # 10.13, 10.19
    p, F = mo_hinh_so_thuc({"a": Fr(1, 10), "b": Fr(2, 10), "c": Fr(7, 10)})
    x, cac_zeta = giai_ma_n(Fr(630, 2048), p, F, 4)
    assert "".join(x) == "caba" and [round(float(z), 5) for z in cac_zeta[:4]] == [0.30762, 0.01088, 0.10882, 0.04408]
    assert [khoang_chuoi("caba"[:i], p, F) for i in range(1, 5)] == [
        (Fr(3, 10), Fr(7, 10)), (Fr(3, 10), Fr(7, 100)), (Fr(307, 1000), Fr(14, 1000)), (Fr(307, 1000), Fr(14, 10000))]
    assert tron(luong_tin("caba", p)) == 9.48 and math.ceil(luong_tin("caba", p)) + 1 == 11
    H = entropy([0.1, 0.2, 0.7])
    assert tron(H, 3) == 1.157 and tron(4 * H + 2) == 6.63
    assert ma_hoa_so_hoc("caba", p, F) == "01001110110" and chuoi_ngan_nhat(Fr(307, 1000), Fr(14, 10000)) == "01001110101"
    assert math.floor((Fr(307, 1000) + Fr(7, 10000)) * 2 ** 11) == 630
    assert math.ceil(Fr(307, 1000) * 1024) == 315 and Fr(316, 1024) > Fr(3084, 10000) and Fr(630, 2048) <= Fr(3084, 10000)
    bit = ma_hoa_nguyen("caba", G_CBB, F_CBB, N_CBB)
    assert bit == "01001110101" and giai_ma_nguyen(bit, G_CBB, F_CBB, N_CBB, 4) == "caba"
    assert tron(can_menh_de_10_41("caba", F_CBB, N_CBB)[2]) == 11.48
    # 10.14
    pi_w, pi_b = Fr(2, 3), Fr(1, 3)
    assert pi_w == Fr(9, 10) * pi_w + Fr(2, 10) * pi_b and pi_b == Fr(1, 10) * pi_w + Fr(8, 10) * pi_b
    H_w, H_b = entropy([0.9, 0.1]), entropy([0.2, 0.8])
    H_dk = 2 / 3 * H_w + 1 / 3 * H_b
    H0 = entropy([2 / 3, 1 / 3])
    assert (tron(H_w, 3), tron(H_b, 3), tron(H_dk, 3), tron(H0, 3), tron(H0 / H_dk)) == (0.469, 0.722, 0.553, 0.918, 1.66)
    bao("Tệp bài tập: năm khối mã của mục Thực hành in khớp; 10.8, 10.17 (mã 0, 100, 101, 110, 111 theo lượt lấy ra; "
        "16 mã khác nhau, cùng 87 bit; bảng mã NG = DỰNG-MÃ, lật ba nút), 10.9, 10.15 (mã một-ngôi không tiền tố, "
        "Kraft 1 - 2^-k; 110100 đọc một cách; bảng ký hiệu chắc chắn), 10.10, 10.11 (tách theo bit đầu; 0, 10, 110, 111), "
        "10.12, 10.18 (hai bảng lượt; từ mã trước và sau; A11 sau phép đổi với E; 53 bit), 10.13, 10.19 (caba; "
        "bốn zeta; 9.48 bit; 11 bit; 6.63; 01001110101; 11.48), 10.14 (2/3, 1/3; 0.469, 0.722, 0.553, 0.918, 1.66)")


if __name__ == "__main__":
    duong_dan = THU_MUC.parent / "lecture-note.md"
    if "--ghi-chu" in sys.argv:
        duong_dan = Path(sys.argv[sys.argv.index("--ghi-chu") + 1])
    kiem_trung_ghi_chu(duong_dan)
    kiem_mo_dau()
    kiem_muc_1()
    kiem_muc_2_1()
    kiem_muc_2_2()
    kiem_muc_2_3()
    kiem_muc_3_1()
    kiem_muc_3_2()
    kiem_muc_3_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_doc_them()
    kiem_tinh_huong()
    kiem_tom_tat()
    kiem_tep_bai_tap()
    print("Mọi phép kiểm của Bài 10 đều đạt.")
