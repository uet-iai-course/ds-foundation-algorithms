# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 07 bằng các hàm của gói.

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

import bo_dem
import do_thi
import du_lieu
import hnsw
import ivf_pq
import pq
import quet_day_du
import uoc_tinh as ut
from do_thi import (di_tham_lam, do_thi_ngau_nhien, la_cuc_tieu_cuc_bo, tim_tren_tang,
                    tim_tren_tang_co_dem, vet_tim_tren_tang)
from du_lieu import (TEN_BAY_DINH, TEN_BON_DINH, ba_tam_mat_phang, ba_tang_duong_thang, bang_3x4,
                     bon_ung_vien, do_thi_bay_dinh, do_thi_bon_dinh, do_thi_duong_thang, hai_doan,
                     muoi_sau_diem, nam_diem)
from hnsw import (chen_hnsw, chon_da_dang, dung_hnsw, rut_tang, tang_cua, tim_hnsw,
                  tim_hnsw_co_dem, tim_hnsw_ghi_V)
from ivf_pq import (chon_danh_sach, gan_danh_sach, hieu, lap_tep_dao, tim_ivf_pq,
                    tim_ivf_pq_co_dem, vet_tim_ivf_pq)
from pq import (binh_phuong, cham_ma, kmeans_nho, lap_bang_tra, ma_hoa_pq, ma_vq, quet_ma_pq,
                quet_ma_pq_co_dem, so_bit_ma, tai_dung, vet_quet_ma_pq)
from quet_day_du import (do_thu_hoi, do_thu_hoi_trung_binh, giu_k_nho_nhat,
                         giu_k_nho_nhat_khong_chat, goc_heap, quet_day_du as quet,
                         quet_day_du_co_dem, tap_dung, tra_theo_tap_da_do, vet_quet_day_du)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv
N10, D3072, TOC_DO = 10 ** 10, 3072, 10 ** 12
ML16 = 1 / math.log(16)
TB, GB = 10 ** 12, 10 ** 9


def bao(noi_dung):
    if IN:
        print(noi_dung)


def xap_xi(x, gia_tri, sai_so_tuong_doi=0.005):
    """x bằng gia_tri trong sai số tương đối (cho các số viết a·10^b hay làm tròn của ghi chú)."""
    return abs(x - gia_tri) <= sai_so_tuong_doi * abs(gia_tri)


def tron(x, k=4):
    return round(x, k)


def ten7(v):
    return TEN_BAY_DINH[v]


def dong_vet(dong, ten):
    """Một lượt của vet_tim_tren_tang dưới dạng chữ: (g, f, đỉnh mới đo, C, W) hoặc (g, f, 'dừng').

    Đỉnh mới đo viết 'a:7' khi được giữ, 'b:5 thay e' khi thay gốc, 'w:9 -' khi không được giữ.
    """
    g, f = dong["g"], dong["f"]
    if dong["dung"]:
        return (ten(g[1]), ten(f[1]), "dừng")
    moi = ", ".join(f"{ten(y)}:{dy:g}" + (f" thay {ten(bi)}" if bi is not None else "")
                    + ("" if giu else " -") for y, dy, giu, bi in dong["moi"])
    return (ten(g[1]), ten(f[1]), moi, "".join(map(ten, dong["C"])), "".join(map(ten, dong["W"])))


def bay_dinh(ef, ep=(0,)):
    G7, d7 = do_thi_bay_dinh()
    return vet_tim_tren_tang(None, list(ep), ef, G7, lambda q, v: d7[v])


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú; chạy lại các khối mã
# ---------------------------------------------------------------------------

CAC_MO_DUN = [quet_day_du, do_thi, hnsw, pq, ivf_pq]


def so_than_ham(ma):
    """So từng hàm trong mã nguồn ma với hàm cùng tên của một mô-đun trong gói."""
    so_ham = 0
    for nut in ast.parse(ma).body:
        if isinstance(nut, ast.FunctionDef):
            mo_dun = next(md for md in CAC_MO_DUN if hasattr(md, nut.name))
            cua_goi = ast.parse(inspect.getsource(getattr(mo_dun, nut.name))).body[0]
            assert ast.dump(cua_goi) == ast.dump(nut), f"thân hàm khác: {nut.name}"
            so_ham += 1
    return so_ham


def kiem_trung_ghi_chu(duong_dan):
    """So các hàm của khối ```python fold trong ghi chú với gói, rồi chạy lại các khối đó."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    khoi = re.findall(r"^```python fold\n(.*?)^```", duong_dan.read_text(encoding="utf-8"),
                      re.S | re.M)
    assert len(khoi) == 6, f"{duong_dan.name}: {len(khoi)} khối python fold, cần 6"
    so_ham = sum(so_than_ham(ma) for ma in khoi)
    assert so_ham == 16, so_ham
    # chạy nối tiếp sáu khối trong một không gian tên, bắt các dòng in ra
    dau_ra = io.StringIO()
    with contextlib.redirect_stdout(dau_ra):
        exec(compile("\n".join(khoi), str(duong_dan), "exec"), {"__name__": "ghi_chu"})
    dong = dau_ra.getvalue().splitlines()
    assert len(dong) == 6, dong
    lam_tron = lambda s: [(round(a, 4), b) for a, b in ast.literal_eval(s)]
    assert ast.literal_eval(dong[0]) == [(1, 6), (2, 5), (4, 4)]
    assert lam_tron(dong[1]) == [(0.4, 6), (0.6, 7), (1.4, 5)]
    assert dong[2] == "[2, 4] [3, 2]"
    assert ast.literal_eval(dong[3]) == (0, 1)
    assert lam_tron(dong[4]) == [(0.31, 0), (6.31, 2)]
    assert lam_tron(dong[5]) == [(1.25, 8), (2.34, 3), (6.5, 7)]
    bao(f"Ghi chú: {so_ham} hàm của {len(khoi)} khối python fold trùng thân với gói; "
        "chạy lại sáu khối, sáu dòng in khớp chú thích ([(1, 6), (2, 5), (4, 4)]; đỉnh 6, 7, 5; "
        "[2, 4] [3, 2]; (0, 1); 0.31 và 6.31; y8, y3, y7)")


# ---------------------------------------------------------------------------
# Mở đầu, tiên quyết, Mục 1
# ---------------------------------------------------------------------------

def kiem_tien_quyet():
    phep, giay, byte = ut.quet_day_du(N10, D3072, TOC_DO)
    assert phep == 30_720_000_000_000 and xap_xi(phep, 3.072e13)
    # câu hỏi ôn nhanh
    assert 3072 * 4 == 12_288
    H = []
    for i, d in enumerate([2.5, 1.2, 3.0]):
        giu_k_nho_nhat(H, i, d, 3)
    assert goc_heap(H) == (3.0, 2)
    assert giu_k_nho_nhat(H, 3, 0.8, 3)
    assert sorted(-a for a, _ in H) == [0.8, 1.2, 2.5] and goc_heap(H)[0] == 2.5
    assert all(sum(F(1, 2 ** t) for t in range(1, n + 1)) == 1 - F(1, 2 ** n) for n in range(1, 40))
    bao("Mở đầu, tiên quyết: 3.072·10^13 phép nhân cộng; câu hỏi ôn nhanh 12 288 byte, "
        "3.0 rời heap và gốc mới 2.5, E[X] = 1")


def kiem_muc_1():
    phep, giay, byte = ut.quet_day_du(N10, D3072, TOC_DO)
    assert tron(giay, 6) == 30.72 and tron(giay / 0.01, 6) == 3072
    assert byte == 4 * N10 * D3072 and xap_xi(byte, 1.2288e14) and tron(byte / TB, 6) == 122.88
    assert tron(byte / (6 * TB), 6) == 20.48
    # Ví dụ 07.1, 07.2
    Y, q = nam_diem()
    kq = quet(Y, q, 3)
    assert [i + 1 for _, i in kq] == [4, 2, 5] and [d for d, _ in kq] == [0.8, 1.2, 1.7]
    thu_tu = [i + 1 for _, i in sorted((math.dist(q, y), i) for i, y in enumerate(Y))]
    assert thu_tu == [4, 2, 5, 1, 3]
    dung = tap_dung(Y, q, 3)
    assert do_thu_hoi({3, 4, 0}, dung, 3) == F(2, 3)
    assert do_thu_hoi({4, 3, 1}, dung, 3) == 1                    # đúng tập, bất kể thứ tự
    # bảng vết sau Thuật toán 07.2
    vet = vet_quet_day_du(Y, q, 3)
    assert [(i, d, tt, H, g) for i, d, tt, H, g in vet] == [
        (1, 2.5, "chèn", [1], 1), (2, 1.2, "chèn", [1, 2], 1), (3, 3.0, "chèn", [1, 2, 3], 3),
        (4, 0.8, "thay gốc y3", [1, 2, 4], 1), (5, 1.7, "thay gốc y1", [2, 4, 5], 5)]
    kq2, dem = quet_day_du_co_dem(Y, q, 3)
    assert kq2 == kq and dem["phép đo"] == 5 and dem["heap: chèn"] == 3 and dem["heap: thay gốc"] == 2
    # Mệnh đề 07.3 trên dữ liệu ngẫu nhiên có khoảng cách bằng nhau (phá hòa bằng chỉ số)
    rng = random.Random(7)
    for _ in range(300):
        N = rng.randint(1, 12)
        Yn = [(rng.randint(0, 4),) for _ in range(N)]
        K = rng.randint(1, N)
        kq_n, dem_n = quet_day_du_co_dem(Yn, (0,), K)
        assert kq_n == sorted((math.dist((0,), y), i) for i, y in enumerate(Yn))[:K]
        assert dem_n["phép đo"] == N
    # Ví dụ 07.3, 07.4
    n_c = ut.so_vec_to_do_duoc(TOC_DO, 0.01, D3072)
    assert int(n_c) == 3_255_208 and tron(n_c / 1e6, 2) == 3.26 and tron(100 * n_c / N10, 3) == 0.033
    assert ut.byte_moi_vec_to(6 * TB, N10) == 600 and tron(4 * D3072 / 600, 6) == 20.48
    # Bài tập 07.1
    _, giay13, _ = ut.quet_day_du(N10, D3072, 10 ** 13)
    n_c13 = ut.so_vec_to_do_duoc(10 ** 13, 0.01, D3072)
    assert tron(giay13, 6) == 3.072 and tron(giay13 / 0.01, 6) == 307.2
    assert tron(n_c13 / 1e7, 2) == 3.26 and tron(100 * n_c13 / N10, 2) == 0.33
    assert tron(n_c * 10 / 1e7, 2) == 3.26 and tron(30.72 / 10, 6) == 3.072
    # Bài tập 07.2
    assert do_thu_hoi(set("acfgh"), set("abcde"), 5) == F(2, 5)
    assert do_thu_hoi_trung_binh([F(1)] * 9 + [F(0)]) == F(9, 10)
    assert do_thu_hoi_trung_binh([F(9, 10)] * 10) == F(9, 10)
    # câu hỏi tự kiểm tra
    H_sai, H_dung = [], []
    for i in (0, 1):                                  # K = 1, delta_1 = delta_2
        giu_k_nho_nhat_khong_chat(H_sai, i, 1.0, 1)
        giu_k_nho_nhat(H_dung, i, 1.0, 1)
    assert -H_sai[0][1] + 1 == 2 and -H_dung[0][1] + 1 == 1
    bao("Mục 1: 30.72 s, 122.88 TB, 3072 và 20.48 lần; Ví dụ 07.1 (N_3 = {4, 2, 5}), 07.2 (2/3); "
        "bảng vết heap năm vòng, 5 phép đo, 3 lần chèn, 2 lần thay gốc; Mệnh đề 07.3 trên 300 bộ "
        "ngẫu nhiên có hòa; Ví dụ 07.3 (3 255 208 ≈ 3.26·10^6, 0.033%), 07.4 (600 byte, 20.48); "
        "Bài tập 07.1 (3.072 s, 307.2, 3.26·10^7, 0.33%), 07.2 (2/5, 0.9, 0.9); câu hỏi tự kiểm tra "
        "(<= trả {2} thay cho {1}; thứ tự y5, y4, y2 vẫn cho 1)")


# ---------------------------------------------------------------------------
# Mục 2
# ---------------------------------------------------------------------------

def kiem_muc_2():
    # Mệnh đề 07.4 trên dữ liệu ngẫu nhiên; V = {y1, y3, y4, y5}
    rng = random.Random(11)
    for _ in range(300):
        N = rng.randint(2, 12)
        Yn = [(rng.randint(0, 6),) for _ in range(N)]
        K = rng.randint(1, N)
        V = set(rng.sample(range(N), rng.randint(1, N)))
        tra = tra_theo_tap_da_do(Yn, (0,), K, V)
        dung = tap_dung(Yn, (0,), K)
        assert len(tra) == min(K, len(V)) and tra & dung == V & dung
        assert do_thu_hoi(tra, dung, K) == F(len(V & dung), K)
    Y, q = nam_diem()
    V = {0, 2, 3, 4}
    assert V & tap_dung(Y, q, 3) == {3, 4} and do_thu_hoi(tra_theo_tap_da_do(Y, q, 3, V), tap_dung(Y, q, 3), 3) == F(2, 3)
    # Ví dụ 07.5, Định nghĩa 07.6, Mệnh đề 07.7
    G7, d7 = do_thi_bay_dinh()
    kc7 = lambda q, v: d7[v]
    dung_tai, duong_di, da_do = di_tham_lam(None, 0, G7, kc7)
    assert "".join(map(ten7, duong_di)) == "eab" and len(da_do) == 4 and d7[dung_tai] == 5
    assert la_cuc_tieu_cuc_bo(None, 2, G7, kc7) and la_cuc_tieu_cuc_bo(None, 6, G7, kc7)
    assert [ten7(v) for v in G7 if la_cuc_tieu_cuc_bo(None, v, G7, kc7)] == ["b", "z"]
    for _ in range(300):
        n = rng.randint(1, 10)
        G = do_thi_ngau_nhien(n, rng.random(), rng)
        d = [rng.randint(0, 5) for _ in range(n)]
        kc = lambda q, v: d[v]
        v0 = rng.randrange(n)
        dung_n, duong_n, _ = di_tham_lam(None, v0, G, kc)
        assert len(duong_n) - 1 <= n - 1 and len(set(duong_n)) == len(duong_n)
        assert la_cuc_tieu_cuc_bo(None, dung_n, G, kc)
    # Ví dụ 07.6: bảng vết với ef = 3
    W, V, vet = bay_dinh(3)
    assert [dong_vet(lu, ten7) for lu in vet] == [
        ("e", "e", "a:7, s:8", "as", "ase"),
        ("a", "e", "b:5 thay e", "bs", "bas"),
        ("b", "s", "", "s", "bas"),
        ("s", "s", "t:4 thay s", "t", "tba"),
        ("t", "a", "u:2 thay a", "u", "utb"),
        ("u", "b", "z:1 thay b", "z", "zut"),
        ("z", "t", "", "", "zut")]
    assert W == [(1, 6), (2, 5), (4, 4)] and len(V) == 7
    assert tim_tren_tang(None, [0], 3, G7, kc7) == W
    # sau lượt 3 (hình trạng thái): V = {e, a, b, s}, C = {s}, W = {b, a, s}
    assert vet[2]["C"] == [3] and sorted(vet[2]["W"]) == [1, 2, 3]
    # Ví dụ 07.7 (ef = 2), Hệ quả 07.10 (ef = 1), câu hỏi tự kiểm tra 2
    W2, V2, vet2 = bay_dinh(2)
    assert [dong_vet(lu, ten7) for lu in vet2] == [
        ("e", "e", "a:7, s:8 thay e", "as", "as"),
        ("a", "s", "b:5 thay s", "bs", "ba"),
        ("b", "a", "", "s", "ba"),
        ("s", "a", "dừng")]
    assert [ten7(v) for _, v in W2] == ["b", "a"] and len(V2) == 4
    W1, V1, _ = bay_dinh(1)
    assert [ten7(v) for _, v in W1] == ["b"] and V1 == da_do
    so_do = {}
    for ef in range(1, 8):
        W_ef, dem = tim_tren_tang_co_dem(None, [0], ef, G7, kc7)
        so_do[ef] = (dem["phép đo"], W_ef[0][1])
    assert so_do[1] == (4, 2) and so_do[2] == (4, 2) and so_do[3] == (7, 6)
    assert min(ef for ef in so_do if so_do[ef][1] == 6) == 3
    # Mệnh đề 07.9, Hệ quả 07.10, Trường hợp biên của Thuật toán 07.8 trên đồ thị ngẫu nhiên
    for _ in range(500):
        n = rng.randint(1, 12)
        G = do_thi_ngau_nhien(n, rng.random() * 0.6, rng)
        d = [rng.randint(0, 6) for _ in range(n)]
        kc = lambda q, v: d[v]
        ep = rng.sample(range(n), rng.randint(1, min(3, n)))
        ef = rng.randint(1, n + 1)
        W, V, _ = vet_tim_tren_tang(None, ep, ef, G, kc)
        W_goc, dem = tim_tren_tang_co_dem(None, ep, ef, G, kc)
        assert W == W_goc and dem["phép đo"] == len(V)                            # (c)
        assert W == sorted((d[v], v) for v in V)[:min(ef, len(V))]                  # (a)
        assert all(u in V for _, w in W for u in G[w])                              # (b)
        assert la_cuc_tieu_cuc_bo(None, W[0][1], G, kc)                             # Hệ quả 07.10
        if len(ep) == 1:
            assert len(V) >= 1 + len(G[ep[0]])
            dung_n, _, da_do_n = di_tham_lam(None, ep[0], G, kc)
            W1n, V1n, _ = vet_tim_tren_tang(None, ep, 1, G, kc)
            assert V1n == da_do_n and W1n[0][1] == dung_n                           # ef = 1 là đi tham lam
        # ef không nhỏ hơn cỡ các thành phần chứa ep: đo mọi đỉnh của các thành phần đó
        tp, ngan_xep = set(ep), list(ep)
        while ngan_xep:
            for u in G[ngan_xep.pop()]:
                if u not in tp:
                    tp.add(u)
                    ngan_xep.append(u)
        assert V <= tp
        if ef >= len(tp):
            assert V == tp
    # Bài tập 07.3
    W_s, V_s, vet_s = bay_dinh(1, ep=(3,))
    assert [dong_vet(lu, ten7) for lu in vet_s] == [
        ("s", "s", "e:9 -, t:4 thay s", "t", "t"), ("t", "t", "u:2 thay t", "u", "u"),
        ("u", "u", "z:1 thay u", "z", "z"), ("z", "z", "", "", "z")]
    assert ten7(W_s[0][1]) == "z" and sorted(map(ten7, V_s)) == sorted("setuz")
    # Bài tập 07.4
    ten4 = lambda v: TEN_BON_DINH[v]
    for thu_tu, vet_mong in [("vw", [("u", "u", "v:6, w:9 -", "v", "vu"), ("v", "u", "", "", "vu")]),
                             ("wv", [("u", "u", "w:9, v:6 thay w", "vw", "vu"), ("v", "u", "", "w", "vu"),
                                     ("w", "u", "dừng")])]:
        G4, d4 = do_thi_bon_dinh(thu_tu)
        W4, V4, vet4 = vet_tim_tren_tang(None, [0], 2, G4, lambda q, v: d4[v])
        assert [dong_vet(lu, ten4) for lu in vet4] == vet_mong, thu_tu
        assert [ten4(v) for _, v in W4] == ["v", "u"] and sorted(map(ten4, V4)) == ["u", "v", "w"]
    G4, d4 = do_thi_bon_dinh("vw")
    W4, V4, vet4 = vet_tim_tren_tang(None, [0], 3, G4, lambda q, v: d4[v])
    assert [ten4(v) for _, v in W4] == ["z", "v", "u"] and len(V4) == 4
    assert dong_vet(vet4[2], ten4) == ("w", "w", "z:2 thay w", "z", "zvu")
    # câu hỏi tự kiểm tra 3: 10 điểm đầu của V với |V ∩ N_10| = 7
    Y30 = [(float(i),) for i in range(30)]
    V30 = set(range(7)) | set(range(15, 25))
    assert do_thu_hoi(tra_theo_tap_da_do(Y30, (0.0,), 10, V30), tap_dung(Y30, (0.0,), 10), 10) == F(7, 10)
    # mười hai điểm trên đường thẳng, cuối Mục 2
    Yd, qd, do_thi_d = do_thi_duong_thang()
    dung_d, duong_d, _ = di_tham_lam(qd, 0, do_thi_d["chỉ cạnh ngắn"], lambda a, v: math.dist(a, Yd[v]))
    assert dung_d == 6 and len(duong_d) - 1 == 6
    bao("Mục 2: Mệnh đề 07.4 trên 300 bộ ngẫu nhiên, V = {y1, y3, y4, y5} cho 2/3; Ví dụ 07.5 "
        "(e, a, b; 4 phép đo; cực tiểu cục bộ b, z); Mệnh đề 07.7 trên 300 đồ thị; bảng vết Ví dụ 07.6 "
        "(7 lượt, W = {z, u, t}, |V| = 7); Ví dụ 07.7 (dừng ở lượt 4, W = {b, a}); ef = 1, 2, 3 cho "
        "4, 4, 7 phép đo; Mệnh đề 07.9, Hệ quả 07.10, trường hợp biên trên 500 đồ thị; Bài tập 07.3 "
        "(z, 5 phép đo), 07.4 (hai thứ tự, ef = 3); câu hỏi tự kiểm tra (ef = 3); đường thẳng 6 bước")


# ---------------------------------------------------------------------------
# Mục 3
# ---------------------------------------------------------------------------

def kiem_muc_3():
    # Ví dụ 07.8
    Y, q, cac_do_thi = do_thi_duong_thang()
    kc = lambda a, v: math.dist(a, Y[v])
    assert [tron(kc(q, v), 4) for v in (6, 7, 5, 8, 4)] == [0.4, 0.6, 1.4, 1.6, 2.4]
    so_buoc = {}
    for ten, G in cac_do_thi.items():
        dung, duong_di, _ = di_tham_lam(q, 0, G, kc)
        assert dung == 6
        so_buoc[ten] = len(duong_di) - 1
        if ten == "thêm ba cạnh dài":
            assert duong_di == [0, 4, 5, 6]
    assert so_buoc == {"chỉ cạnh ngắn": 6, "thêm ba cạnh dài": 3, "chỉ thêm a4-a8": 6}
    # Ví dụ 07.9: từng tầng
    cm = ba_tang_duong_thang()
    G = cm['G']
    _, duong2, _ = di_tham_lam(q, 0, G[2], kc)
    _, duong1, _ = di_tham_lam(q, 8, G[1], kc)
    assert duong2 == [0, 4, 8] and duong1 == [8, 6]
    assert tim_tren_tang(q, [0], 1, G[2], kc)[0][1] == 8 and tim_tren_tang(q, [8], 1, G[1], kc)[0][1] == 6
    W0, V0, vet0 = vet_tim_tren_tang(q, [6], 3, G[0], kc)
    tenp = lambda v: f"a{v}"
    tom = [(tenp(lu["g"][1]), tenp(lu["f"][1]), [(tenp(y), giu) for y, _, giu, _ in lu["moi"]]) for lu in vet0]
    assert tom == [("a6", "a6", [("a5", True), ("a7", True)]), ("a7", "a5", [("a8", False)]),
                   ("a5", "a5", [("a4", False)])]
    assert vet0[0]["W"] == [6, 7, 5] and vet0[-1]["C"] == []
    kq, dem = tim_hnsw_co_dem(q, 3, 3, cm)
    assert [(tron(d), v) for d, v in kq] == [(0.4, 6), (0.6, 7), (1.4, 5)]
    assert tap_dung(Y, q, 3) == {6, 7, 5}
    # Ví dụ 07.9: 3 + 4 + 5 = 12 phép đo, so với 9 (TÌM-TRÊN-TẦNG ef = 3 trên tầng 0 từ s) và 8 (tham lam)
    _, cac_V = tim_hnsw_ghi_V(q, 3, 3, cm)
    assert [sorted(V) for V in cac_V] == [[0, 4, 8], [4, 6, 8, 10], [4, 5, 6, 7, 8]]
    assert [len(V) for V in cac_V] == [3, 4, 5] and dem["phép đo"] == 12
    _, dem_0 = tim_tren_tang_co_dem(q, [0], 3, G[0], kc)
    _, _, da_do_0 = di_tham_lam(q, 0, G[0], kc)
    assert dem_0["phép đo"] == 9 and len(da_do_0) == 8
    # đường thẳng N = 2^n điểm, tầng h gồm các bội của 2^h: mỗi tầng trên đi nhiều nhất một bước,
    # đo không quá bốn điểm, tổng các tầng trên không quá 4 log2 N; tầng 0 từ điểm 0 có thể dài N - 1 bước
    for n in range(1, 8):
        N = 2 ** n
        Yl = [(float(i),) for i in range(N)]
        cm_l = {'Y': Yl, 'vao': 0, 'G': [hnsw.duong(list(range(0, N, 2 ** h))) for h in range(n + 1)]}
        kcl = lambda a, v: math.dist(a, Yl[v])
        for q10 in range(0, 10 * (N - 1) + 1):
            ql = (q10 / 10,)
            kq_l, cac_Vl = tim_hnsw_ghi_V(ql, 1, 1, cm_l)
            assert kq_l[0][1] == min(range(N), key=lambda v: (kcl(ql, v), v))
            ep = 0
            for h in range(n, 0, -1):
                dung_h, duong_h, _ = di_tham_lam(ql, ep, cm_l['G'][h], kcl)
                assert len(duong_h) - 1 <= 1 and len(cac_Vl[n - h]) <= 4
                gan_nhat_h = min(range(0, N, 2 ** h), key=lambda v: (kcl(ql, v), v))
                assert gan_nhat_h in (ep - 2 ** h, ep, ep + 2 ** h)          # p hoặc p ± 2^h
                ep = dung_h
            assert sum(len(V) for V in cac_Vl[:-1]) <= 4 * n
        _, duong_0, _ = di_tham_lam((N - 1.0,), 0, cm_l['G'][0], kcl)
        assert len(duong_0) - 1 == N - 1
    # Hệ quả 07.14 trên chỉ mục dựng ngẫu nhiên bằng chen_hnsw
    rng = random.Random(3)
    for lan in range(4):
        diem = [(rng.random(), rng.random()) for _ in range(150)]
        M = rng.choice([2, 3, 4])
        cm_n = dung_hnsw(diem, M, M, 2 * M, rng.choice([M, 2 * M]), 1 / math.log(max(M, 2)), rng)
        tang = tang_cua(cm_n)
        L = len(cm_n['G']) - 1
        assert tang[cm_n['vao']] == L                                  # điểm vào thuộc Y_L
        for h, Gh in enumerate(cm_n['G']):
            assert set(Gh) == {v for v in tang if tang[v] >= h}         # Y_0 ⊇ Y_1 ⊇ ... ⊇ Y_L
            for v, ke in Gh.items():                                    # Mệnh đề 07.18: bậc bị chặn
                assert len(ke) <= (2 * M if h == 0 else M) and set(ke) <= set(Gh)
        for _ in range(20):
            qn = (rng.random(), rng.random())
            K, ef = 5, rng.choice([5, 8, 12])
            kq_n, cac_Vn = tim_hnsw_ghi_V(qn, K, ef, cm_n)
            V0n = cac_Vn[-1]
            assert kq_n == tim_hnsw(qn, K, ef, cm_n)
            assert kq_n == sorted((math.dist(qn, diem[v]), v) for v in V0n)[:min(K, len(V0n))]
            assert la_cuc_tieu_cuc_bo(qn, kq_n[0][1], cm_n['G'][0], lambda a, v: math.dist(a, diem[v]))
            dung_n = {i for _, i in quet(diem, qn, K)}
            assert do_thu_hoi({v for _, v in kq_n}, dung_n, K) == F(len(V0n & dung_n), K)
    # Mệnh đề 07.15 trên mọi U của một lưới mịn và bằng mô phỏng
    for m_L in (ML16, 1 / math.log(4)):
        r = ut.rho(m_L)
        luoi = [(j + 0.5) / 200_000 for j in range(200_000)]           # U đều trên (0, 1]
        tang_l = [math.floor(-math.log(U) * m_L) for U in luoi]
        for h in range(4):
            assert abs(sum(t >= h for t in tang_l) / len(luoi) - r ** h) < 1e-4
        assert abs(sum(tang_l) / len(luoi) - r / (1 - r)) < 1e-4
    rng = random.Random(15)
    mau = [rut_tang(ML16, rng) for _ in range(100_000)]
    tan_suat = sum(t >= 1 for t in mau) / len(mau)
    assert abs(tan_suat - 1 / 16) <= 5 * math.sqrt((1 / 16) * (15 / 16) / len(mau))
    assert abs(sum(mau) / len(mau) - 1 / 15) < 0.005
    # câu hỏi tự kiểm tra 1: floor(a) >= h <=> a >= h chỉ khi h nguyên
    assert not (math.floor(0.7) >= 0.5) and 0.7 >= 0.5
    # Ví dụ 07.10
    assert tron(ut.rho(ML16), 12) == tron(1 / 16, 12)
    so = [ut.so_diem_tang(N10, ML16, h) for h in (1, 2, 3, 8, 9)]
    assert xap_xi(so[0], 6.25e8) and tron(so[1] / 1e7, 2) == 3.91 and tron(so[2] / 1e6, 2) == 2.44
    assert tron(so[3], 2) == 2.33 and tron(so[4], 3) == 0.146
    assert tron(math.log(N10, 16), 2) == 8.30 and abs(ut.ky_vong_tang(ML16) - 1 / 15) < 1e-12
    # Ví dụ 07.11: chèn x = 2.6 với l = 1, ghi W ở mỗi lời gọi TÌM-TRÊN-TẦNG
    cm = ba_tang_duong_thang()
    assert [tron(math.dist((2.6,), cm['Y'][v]), 4) for v in (3, 2, 4, 1, 0)] == [0.4, 0.6, 1.4, 1.6, 2.6]
    cac_lan = []

    def ghi(x, ep, ef, Gh, kc_):
        W, V, vet = vet_tim_tren_tang(x, ep, ef, Gh, kc_)
        mo = [lu["g"][1] for lu in vet if not lu["dung"]]
        cac_lan.append((list(ep), ef, [v for _, v in W], mo, V))
        return W

    with bo_dem.va(hnsw, tim_tren_tang=ghi):
        chen_hnsw((2.6,), cm, 2, 3, 4, 3, ML16, random.Random(0), l=1)
    assert [lan[:3] for lan in cac_lan] == [([0], 1, [4]), ([4], 3, [2, 4, 0]), ([2, 4, 0], 3, [3, 2, 4])]
    assert cac_lan[1][3] == [4, 2, 0] and cac_lan[1][4] == {4, 2, 6, 0}         # tầng 1: mở a4, a2, s
    assert cac_lan[2][3] == [2, 3, 4] and cac_lan[2][4] - {2, 4, 0} == {1, 3, 5}  # tầng 0: đo thêm a1, a3, a5
    assert [tron(math.dist((2.6,), (float(v),)), 4) for v in (5, 6)] == [2.4, 3.4]
    assert cm['G'][1][12] == [2, 4] and cm['G'][0][12] == [3, 2] and 12 not in cm['G'][2]
    assert [len(cm['G'][1][v]) for v in (2, 4)] == [3, 3] and [len(cm['G'][0][v]) for v in (2, 3)] == [3, 3]
    assert cm['vao'] == 0
    # Nhận xét 07.17: đường thẳng chỉ có tầng 0, số phép đo bằng N
    for N in (12, 50, 200):
        Yl = [(float(i),) for i in range(N)]
        cm_l = {'Y': Yl, 'vao': 0, 'G': [hnsw.duong(list(range(N)))]}
        _, dem_l = tim_hnsw_co_dem((N - 1.0,), 1, 1, cm_l)
        assert dem_l["phép đo"] == N
    # Mệnh đề 07.18, Ví dụ 07.12
    B, lien_ket, moi_diem, tong = ut.bo_nho_hnsw(N10, D3072, 16, 32, ML16, 8)
    assert 2 ** 32 < N10 and tron(2 ** 32 / 1e9, 2) == 4.29
    assert tron(B, 2) == 33.07 and tron(lien_ket, 1) == 264.5 and tron(moi_diem, 1) == 12552.5
    assert tron(tong / 1e14, 3) == 1.255 and tron(tong / TB, 1) == 125.5
    assert tron(N10 * lien_ket / TB, 3) == 2.645 and tron(100 * 122.88 * TB / tong, 1) == 97.9
    # Nhận xét 07.19
    for M, mong in [(6, 52.8), (48, 388.1)]:
        assert tron(ut.bo_nho_hnsw(1, 0, M, 2 * M, 1 / math.log(M), 4)[1], 1) == mong
    # Bài tập 07.5
    a = ut.bo_nho_hnsw(10 ** 8, 128, 16, 32, ML16, 4)
    b = ut.bo_nho_hnsw(10 ** 8, 128, 16, 24, ML16, 4)
    assert 10 ** 8 < 2 ** 32 and tron(a[1], 1) == 132.3 and tron(a[2], 1) == 644.3
    assert tron(a[3] / GB, 2) == 64.43 and a[3] > 64 * GB
    assert tron(b[0], 2) == 25.07 and tron(b[1], 1) == 100.3 and tron(b[2], 1) == 612.3
    assert tron(b[3] / GB, 2) == 61.23 and b[3] < 64 * GB and tron((a[3] - b[3]) / GB, 6) == 3.2
    assert 10 ** 8 * 4 * 128 / GB == 51.2 and tron((64 - 51.2) * GB / (4 * 10 ** 8), 6) == 32
    # Bài tập 07.6
    m4 = 1 / math.log(4)
    so4 = [ut.so_diem_tang(10 ** 6, m4, h) for h in (1, 2, 5, 9, 10)]
    assert [tron(x, 3) for x in so4[:2]] == [250000, 62500] and tron(so4[2], 1) == 976.6
    assert tron(so4[3], 2) == 3.81 and tron(so4[4], 3) == 0.954 and so4[3] > 1 > so4[4]
    assert tron(math.log(10 ** 6, 4), 2) == 9.97 and abs(ut.ky_vong_tang(m4) - 1 / 3) < 1e-12
    # câu hỏi tự kiểm tra 2, 3
    cm_sai = ba_tang_duong_thang()
    cm_sai['G'][2] = hnsw.duong([4, 8])                  # tầng 2 chỉ có cạnh a4-a8
    assert cm_sai['vao'] not in cm_sai['G'][2]            # điểm vào s không thuộc Y_L
    assert {0, 4, 8} >= {4, 8}                            # Y_0 ⊇ Y_1 ⊇ Y_2 vẫn lồng nhau
    cm = ba_tang_duong_thang()
    kq3, cac_V3 = tim_hnsw_ghi_V((2.4,), 2, 2, cm)
    assert [v for _, v in kq3] == [2, 3] and tap_dung(Y, (2.4,), 2) == {2, 3}
    assert [sorted(V) for V in cac_V3] == [[0, 4, 8], [0, 2, 4, 6], [1, 2, 3, 4]]
    assert sum(len(V) for V in cac_V3) == 11
    _, _, vet3 = vet_tim_tren_tang((2.4,), [2], 2, cm['G'][0], kc)
    assert vet3[-1]["dung"] and vet3[-1]["g"][1] == 1 and vet3[-1]["f"][1] == 3   # dừng khi lấy a1 vì a3 ≺ a1
    assert tron(4 * N10 * D3072 / (6 * TB), 2) == 20.48
    bao("Mục 3: Ví dụ 07.8 (6, 3, 6 lần chuyển); Ví dụ 07.9 (s, a4, a8; a8, a6; vết tầng 0; đỉnh 6, 7, 5; "
        "3 + 4 + 5 = 12 phép đo so với 9 và 8); đường thẳng 2^n điểm với n = 1, ..., 7 (mỗi tầng trên "
        "<= 1 bước, <= 4 phép đo, tổng <= 4 log2 N); Hệ quả 07.14 và bậc tối đa trên 4 chỉ mục dựng bằng chen_hnsw, 80 truy vấn; Mệnh đề 07.15 "
        "(lưới 200 000 giá trị U, mô phỏng 100 000 lần rút); Ví dụ 07.10 (6.25·10^8, 3.91·10^7, "
        "2.44·10^6, 2.33, 0.146, 8.30, 1/15); Ví dụ 07.11 (W tầng 1 = {a2, a4, s}, tầng 0 = {a3, a2, a4}, "
        "đỉnh mở và đỉnh đo mỗi tầng, bậc 3); Nhận xét 07.17 (N phép đo); Ví dụ 07.12 (33.07, 264.5, 12 552.5, 125.5 TB, 2.645 TB, "
        "97.9%); Nhận xét 07.19 (52.8, 388.1); Bài tập 07.5 (64.43, 61.23 GB; 51.2 GB, 32 mã định danh), 07.6; "
        "câu hỏi tự kiểm tra (điểm vào ngoài Y_L; TÌM-HNSW với q = 2.4 trả {a2, a3} sau 3 + 4 + 4 = 11 phép đo)")


# ---------------------------------------------------------------------------
# Mục 4
# ---------------------------------------------------------------------------

def kiem_muc_4():
    rng = random.Random(21)
    # Mệnh đề 07.20 trên dữ liệu ngẫu nhiên
    for _ in range(200):
        N, K, eps = rng.randint(3, 12), None, rng.random() * 0.2
        K = rng.randint(1, N - 1)
        Yn = [(rng.uniform(-3, 3), rng.uniform(-3, 3)) for _ in range(N)]
        qn = (rng.uniform(-3, 3), rng.uniform(-3, 3))
        Yh = []
        for y in Yn:
            goc, r = rng.uniform(0, 2 * math.pi), rng.uniform(0, eps)
            Yh.append((y[0] + r * math.cos(goc), y[1] + r * math.sin(goc)))
        for y, yh in zip(Yn, Yh):
            assert abs(math.dist(qn, y) - math.dist(qn, yh)) <= math.dist(y, yh) + 1e-12
        dd = sorted(math.dist(qn, y) for y in Yn)
        if dd[K] - dd[K - 1] > 2 * eps:
            assert {i for _, i in quet(Yh, qn, K)} == tap_dung(Yn, qn, K)
    # Ví dụ 07.13, phản ví dụ
    tam, x = ba_tam_mat_phang()
    assert [tron(binh_phuong(x, c)) for c in tam] == [3.05, 0.25, 5.45] and ma_vq(x, tam) == 1
    assert so_bit_ma(1, 3) == 2 and tron(binh_phuong(x, tam[0])) == 3.05
    assert tron(2 ** 64 * 128 * 4 / 1e21, 1) == 9.4
    # Ví dụ 07.14, Mệnh đề 07.24
    bo_ma, x, q, cac_ma = hai_doan()
    assert [tron(binh_phuong(x[:2], c)) for c in bo_ma[0]] == [0.08, 6.48]
    assert [tron(binh_phuong(x[2:], c)) for c in bo_ma[1]] == [7.3, 0.1]
    ma = ma_hoa_pq(x, bo_ma)
    assert ma == (0, 1) and tai_dung(ma, bo_ma) == (0, 2, 3, 0) and tron(binh_phuong(x, tai_dung(ma, bo_ma))) == 0.18
    for _ in range(100):
        m, ds, k_sao = rng.randint(1, 3), rng.randint(1, 2), rng.randint(1, 4)
        bm = [[tuple(rng.randint(-2, 2) for _ in range(ds)) for _ in range(k_sao)] for _ in range(m)]
        y = tuple(rng.uniform(-2, 2) for _ in range(m * ds))
        tot = min(binh_phuong(y, tai_dung(c, bm)) for c in itertools.product(range(k_sao), repeat=m))
        assert abs(binh_phuong(y, tai_dung(ma_hoa_pq(y, bm), bm)) - tot) < 1e-12
    # Ví dụ 07.15
    byte_ma, byte_kho, so_thuc, lap, o_bang, tra = ut.pq(N10, D3072, 512, 256)
    assert D3072 % 512 == 0 and D3072 // 512 == 6 and byte_ma == 512 < 600
    assert byte_kho / TB == 5.12 and 122.88 / 5.12 == 24 and tron(4 * so_thuc / 1e6, 2) == 3.15
    # Mệnh đề 07.26, Ví dụ 07.16
    T = lap_bang_tra(q, bo_ma)
    assert [[tron(v) for v in h] for h in T] == [[0.02, 7.22], [6.29, 0.29]]
    adc2 = cham_ma(T, ma)
    assert tron(adc2) == 0.31 and abs(adc2 - binh_phuong(q, tai_dung(ma, bo_ma))) < 1e-12
    assert tron(math.sqrt(adc2)) == 0.5568 and tron(binh_phuong(q, x)) == 0.07 and tron(math.dist(q, x)) == 0.2646
    assert tron(math.sqrt(adc2) - math.dist(q, x)) == 0.2922 <= tron(math.sqrt(0.18)) == 0.4243
    # Ví dụ 07.17, khối mã, Mệnh đề 07.28
    vet = vet_quet_ma_pq(q, cac_ma, bo_ma)
    assert [(t, m_, tron(tong)) for t, m_, _, tong in vet] == [
        (1, (0, 1), 0.31), (2, (1, 0), 13.51), (3, (0, 0), 6.31), (4, (1, 1), 7.51)]
    kq, dem = quet_ma_pq_co_dem(q, cac_ma, bo_ma, 2)
    assert [(tron(d), t + 1) for d, t in kq] == [(0.31, 1), (6.31, 3)]
    assert dem["phép tra"] == 8 and dem["phép nhân cộng (lập bảng)"] == 2 * 4
    kq3 = quet_ma_pq(q, cac_ma, bo_ma, 3)
    assert [(tron(d), t + 1) for d, t in kq3] == [(0.31, 1), (6.31, 3), (7.51, 4)]
    for _ in range(200):
        m, ds, k_sao = rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 4)
        bm = [[tuple(rng.randint(-2, 2) for _ in range(ds)) for _ in range(k_sao)] for _ in range(m)]
        N = rng.randint(1, 15)
        cm_n = [tuple(rng.randrange(k_sao) for _ in range(m)) for _ in range(N)]
        qn = tuple(rng.randint(-2, 2) for _ in range(m * ds))
        K = rng.randint(1, N)
        kq_n, dem_n = quet_ma_pq_co_dem(qn, cm_n, bm, K)
        assert kq_n == sorted((binh_phuong(qn, tai_dung(c, bm)), t) for t, c in enumerate(cm_n))[:K]
        assert dem_n["phép tra"] == m * N and dem_n["phép nhân cộng (lập bảng)"] == k_sao * m * ds
        if k_sao == 1:
            assert [t for _, t in kq_n] == list(range(K))               # trường hợp biên k* = 1
    # Ví dụ 07.18
    assert lap == 786_432 and o_bang == 131_072 and tra == 5.12e12 and tra / TOC_DO == 5.12
    assert 30.72 / 5.12 == 6 and tron(5.12 / 0.01, 6) == 512
    # Bài tập 07.7
    y = (0.6, 1.5)
    assert [tron(binh_phuong(y, c)) for c in tam] == [2.61, 4.21, 0.61] and ma_vq(y, tam) == 2
    assert tron(math.dist(y, tam[2]), 3) == 0.781
    # Bài tập 07.8
    T3 = bang_3x4()
    assert tron(cham_ma(T3, (2, 0, 3))) == 3.6
    tot = min(itertools.product(range(4), repeat=3), key=lambda c: (cham_ma(T3, c), c))
    assert tot == (2, 1, 3) and tron(cham_ma(T3, tot)) == 0.8
    # Nhận xét 07.22: k-means trên mười sáu điểm thỏa hai điều kiện Lloyd khi dừng
    tam_tho, Y16, _ = muoi_sau_diem()
    tam_k, gan, so_vong = kmeans_nho(Y16, tam_tho)
    assert gan == [ma_vq(yv, tam_k) for yv in Y16]
    for i, c in enumerate(tam_k):
        nhom = [yv for yv, g in zip(Y16, gan) if g == i]
        assert all(abs(c[j] - sum(p[j] for p in nhom) / len(nhom)) < 1e-12 for j in range(2))
    bao("Mục 4: Mệnh đề 07.20 trên 200 bộ ngẫu nhiên; Ví dụ 07.13 (3.05, 0.25, 5.45; mã 1, 2 bit); "
        "9.4·10^21 byte; Ví dụ 07.14 (0.08, 6.48, 7.3, 0.1; mã (0, 1); 0.18); Mệnh đề 07.24 (a) bằng "
        "vét cạn trên 100 bộ mã; Ví dụ 07.15 (512 byte, 5.12 TB, 24 lần, 3.15 MB); Ví dụ 07.16 (bảng, "
        "0.31, 0.5568, 0.07, 0.2646, 0.2922 <= 0.4243); Ví dụ 07.17 (bốn tổng, 8 lần tra, y1 và y3); "
        "Mệnh đề 07.28 trên 200 bộ; Ví dụ 07.18 (786 432, 131 072, 5.12 s, 6 lần, 512 lần); Bài tập "
        f"07.7, 07.8 ((2, 1, 3) cho 0.8); câu hỏi tự kiểm tra (K = 3: y1, y3, y4); k-means dừng sau "
        f"{so_vong} vòng, thỏa hai điều kiện Lloyd")


# ---------------------------------------------------------------------------
# Mục 5
# ---------------------------------------------------------------------------

def du_lieu_muc_5():
    tam, Y, q = muoi_sau_diem()
    du = [hieu(y, tam[ma_vq(y, tam)]) for y in Y]
    bo_ma = [du]                                         # bộ mã một đoạn chứa đúng 16 phần dư
    return tam, Y, q, bo_ma, lap_tep_dao(Y, tam, bo_ma)


def kiem_muc_5():
    tam, Y, q, bo_ma, danh_sach = du_lieu_muc_5()
    # Ví dụ 07.19
    assert gan_danh_sach(Y, tam) == [list(range(4 * i, 4 * i + 4)) for i in range(4)]
    assert tron(binh_phuong(Y[2], tam[0])) == 9.49 and tron(binh_phuong(Y[2], tam[1])) == 15.49
    assert [binh_phuong(q, mu) for mu in tam] == [18.25, 6.25, 36.25, 24.25]
    assert [tron(binh_phuong(q, Y[t])) for t in (7, 6, 4, 5)] == [1.25, 6.5, 7.25, 13]
    tat_ca = sorted((binh_phuong(q, y), t + 1) for t, y in enumerate(Y))
    assert [(tron(d), t) for d, t in tat_ca[:6]] == [(1.25, 8), (2.34, 3), (6.5, 7), (7.25, 5), (13, 6), (13.25, 13)]
    dung3 = {t for _, t in tat_ca[:3]}
    kq1 = tim_ivf_pq(q, 3, 1, tam, danh_sach, bo_ma)
    assert [t for _, t in kq1] == [8, 7, 5] and do_thu_hoi({t for _, t in kq1}, dung3, 3) == F(2, 3)
    # Mệnh đề 07.31 trên dữ liệu ngẫu nhiên; Ví dụ 07.20
    rng = random.Random(31)
    for _ in range(200):
        qn, yn, mu, rh = (tuple(rng.uniform(-5, 5) for _ in range(3)) for _ in range(4))
        yh = tuple(a + b for a, b in zip(mu, rh))
        r, qd = hieu(yn, mu), hieu(qn, mu)
        assert abs(math.dist(qn, yn) - math.dist(qd, r)) < 1e-9
        assert abs(math.dist(qn, yh) - math.dist(qd, rh)) < 1e-9 and abs(math.dist(yn, yh) - math.dist(r, rh)) < 1e-9
    r8, q1, q0 = hieu(Y[7], tam[1]), hieu(q, tam[1]), hieu(q, tam[0])
    assert r8 == (-1.5, 0.5) and q1 == (-2, 1.5) and q0 == (4, 1.5)
    assert binh_phuong(q1, r8) == 1.25 == binh_phuong(q, Y[7]) and binh_phuong(q0, r8) == 31.25
    # Ví dụ 07.21, khối mã
    assert chon_danh_sach(q, tam, 2) == [1, 0]
    vet = vet_tim_ivf_pq(q, 2, tam, danh_sach, bo_ma)
    assert [(i, qd, [(t, tron(d)) for t, d in diem]) for i, qd, diem in vet] == [
        (1, (-2, 1.5), [(5, 7.25), (6, 13), (7, 6.5), (8, 1.25)]),
        (0, (4, 1.5), [(1, 29), (2, 18.5), (3, 2.34), (4, 20.34)])]
    H = []
    for t, d in vet[0][2]:
        giu_k_nho_nhat(H, t, d, 3)
    assert sorted(-b for _, b in H) == [5, 7, 8]
    assert goc_heap(H)[1] == 5 and giu_k_nho_nhat(H, 3, vet[1][2][2][1], 3)            # y3 thay y5
    kq, dem = tim_ivf_pq_co_dem(q, 3, 2, tam, danh_sach, bo_ma)
    assert [(tron(d), t) for d, t in kq] == [(1.25, 8), (2.34, 3), (6.5, 7)] and dem["chấm mã"] == 8
    assert dem["khoảng cách tới tâm thô"] == 4 and dem["lập bảng"] == 2
    assert do_thu_hoi({t for _, t in kq}, dung3, 3) == 1
    # Mệnh đề 07.33 (a): bộ mã học bằng k-means, mã không tái dựng đúng
    for _ in range(30):
        Yn = [(rng.uniform(0, 10), rng.uniform(0, 10)) for _ in range(40)]
        tam_n = [(2, 2), (8, 2), (2, 8), (8, 8)]
        du_n = [hieu(y, tam_n[ma_vq(y, tam_n)]) for y in Yn]
        bm = [kmeans_nho([d[:1] for d in du_n], [(-1,), (0,), (1,)])[0],
              kmeans_nho([d[1:] for d in du_n], [(-1,), (0,), (1,)])[0]]
        ds_n = lap_tep_dao(Yn, tam_n, bm, goc=0)
        qn = (rng.uniform(0, 10), rng.uniform(0, 10))
        for nprobe in (1, 2, 4):
            K = rng.randint(1, 8)
            mo = chon_danh_sach(qn, tam_n, nprobe)
            mong = sorted((binh_phuong(qn, tuple(a + b for a, b in zip(tam_n[i], tai_dung(c, bm)))), t)
                          for i in mo for t, c in ds_n[i])[:K]
            kq_n, dem_n = tim_ivf_pq_co_dem(qn, K, nprobe, tam_n, ds_n, bm)
            assert [t for _, t in kq_n] == [t for _, t in mong]
            assert all(abs(a[0] - b[0]) < 1e-9 for a, b in zip(kq_n, mong))
            assert dem_n["chấm mã"] == sum(len(ds_n[i]) for i in mo) and dem_n["phép tra"] == 2 * dem_n["chấm mã"]
    # Ví dụ 07.22, Nhận xét 07.34
    c = ut.ivf_pq(N10, D3072, 10 ** 5, 64, 512, 256, 8, TOC_DO)
    assert c["chon"] == 3.072e8 and tron(c["lap_bang"] / 1e7, 2) == 5.03
    assert c["n_c"] == 6.4e6 and tron(100 * c["n_c"] / N10, 3) == 0.064 and tron(c["tra"] / 1e9, 3) == 3.277
    assert tron(c["tong"] / 1e9, 2) == 3.63 and tron(c["giay"] * 1000, 2) == 3.63
    assert c["byte_danh_sach"] / TB == 5.2 and tron(c["byte_tam_tho"] / GB, 2) == 1.23
    assert c["byte_danh_sach"] + c["byte_tam_tho"] < 6 * TB and 512 + 8 == 520
    # Bài tập 07.9
    for K, nprobe, so_ma, mong, thu_hoi in [(4, 1, 4, [8, 7, 5, 6], F(3, 4)),
                                            (6, 2, 8, [8, 3, 7, 5, 6, 2], F(5, 6)),
                                            (6, 3, 12, [8, 3, 7, 5, 6, 13], F(1))]:
        kq, dem = tim_ivf_pq_co_dem(q, K, nprobe, tam, danh_sach, bo_ma)
        assert [t for _, t in kq] == mong and dem["chấm mã"] == so_ma
        assert do_thu_hoi({t for _, t in kq}, {t for _, t in tat_ca[:K]}, K) == thu_hoi
    assert [tron(binh_phuong(q, Y[t - 1])) for t in (13, 16, 14, 15)] == [13.25, 20.5, 34, 36.49]
    assert chon_danh_sach(q, tam, 4) == [1, 0, 3, 2]
    # Bài tập 07.10: hàng xóm thật là 0..9; trả 0..5 và bốn điểm khác; 20 ứng viên đầu chứa thêm điểm 6
    Y30 = [(float(i),) for i in range(30)]
    dung10 = tap_dung(Y30, (0.0,), 10)
    assert do_thu_hoi(set(range(6)) | {10, 11, 12, 13}, dung10, 10) == F(6, 10)
    ung_vien20 = set(range(7)) | set(range(10, 23))
    assert len(ung_vien20) == 20
    assert do_thu_hoi(tra_theo_tap_da_do(Y30, (0.0,), 10, ung_vien20), dung10, 10) == F(7, 10)
    # câu hỏi tự kiểm tra 2; trường hợp biên nprobe = k_c
    n_c = 16 * 10 ** 9 // 32_000
    assert n_c == 500_000 and 8 * n_c == 4 * 10 ** 6 and 8 * 10 ** 9 // (8 * n_c) == 2_000 == 32_000 // 16
    kq4, dem4 = tim_ivf_pq_co_dem(q, 3, 4, tam, danh_sach, bo_ma)
    assert [t for _, t in kq4] == [8, 3, 7] and dem4["chấm mã"] == 16
    bao("Mục 5: Ví dụ 07.19 (bốn danh sách, 9.49 < 15.49, 18.25/6.25/36.25/24.25, recall 2/3); "
        "Mệnh đề 07.31 trên 200 bộ; Ví dụ 07.20 (1.25, 31.25); Ví dụ 07.21 (P = (1, 0), hai bảng điểm, "
        "y3 thay y5, 8 lần chấm, recall 1); Mệnh đề 07.33 (a) với bộ mã k-means trên 30 kho, ba giá trị "
        "nprobe; Ví dụ 07.22 (3.072·10^8, 5.03·10^7, 6.4·10^6, 0.064%, 3.277·10^9, 3.63 ms, 5.2 TB, "
        "1.23 GB); Bài tập 07.9 (3/4, 5/6, 1 với 4, 8, 12 mã), 07.10; câu hỏi tự kiểm tra "
        "(500 000, 4·10^6, 2 000); nprobe = k_c chấm cả 16 mã")


# ---------------------------------------------------------------------------
# Mục 6, Đọc thêm, Tình huống, câu hỏi ôn cuối chương
# ---------------------------------------------------------------------------

def kiem_muc_6():
    bang = {ten: (giay, byte) for ten, giay, byte in ut.bang_chon_chi_muc(b_lsh=0)}
    assert tron(bang["Quét đầy đủ"][0], 6) == 30.72 and bang["Quét đầy đủ"][1] == 12_288
    assert round(bang["Đồ thị phân tầng"][1]) == 12_553
    assert tron(bang["Quét mã PQ"][0], 4) == 5.12 and bang["Quét mã PQ"][1] == 512
    assert tron(bang["Tệp đảo trên phần dư"][0] * 1000, 2) == 3.63 and bang["Tệp đảo trên phần dư"][1] == 520
    # với 6 TB: ba phương pháp giữ véc-tơ gốc vượt 600 byte mỗi véc-tơ
    assert [ten for ten, (_, b) in bang.items() if b > 600] == ["Quét đầy đủ", "Băm nhạy cảm cục bộ", "Đồ thị phân tầng"]
    # Bài tập 07.11
    m_max = (3 * TB // N10) - 8
    assert m_max == 292
    uoc = [m for m in range(1, 3073) if 3072 % m == 0]
    assert max(m for m in uoc if m <= m_max) == 256 and min(m for m in uoc if m > m_max) == 384 and 3072 // 256 == 12
    c = ut.ivf_pq(N10, D3072, 10 ** 5, 64, 256, 256, 8, TOC_DO)
    c512 = ut.ivf_pq(N10, D3072, 10 ** 5, 64, 512, 256, 8, TOC_DO)
    assert c["byte_danh_sach"] / TB == 2.64 and tron(c["tra"] / 1e9, 3) == 1.638
    assert tron(c["tong"] / 1e9, 1) == 2.0 and tron(c["giay"] * 1000, 1) == 2.0 and c["tra"] * 2 == c512["tra"]
    # câu hỏi tự kiểm tra 1: 200 TB, 10 ms
    byte_200 = 200 * TB / N10
    assert byte_200 == 20_000 and (20_000 - 12_288) // 8 == 964
    bang_964 = ut.bang_chon_chi_muc(b_lsh=964)
    assert all(b <= byte_200 for _, _, b in bang_964) and 12_288 + 8 * 965 > byte_200
    assert [ten for ten, g, _ in bang_964 if g is not None and g > 0.01] == ["Quét đầy đủ", "Quét mã PQ"]
    bao("Mục 6: bảng (30.72 s và 12 288; khoảng 12 553; 5.12 s và 512; 3.63 ms và 520), ba phương pháp "
        "vượt 600 byte; Bài tập 07.11 (m <= 292 nên m = 256, 2.64 TB, 2.0 ms, số hạng chấm mã giảm một nửa); "
        "câu hỏi tự kiểm tra (băm nhạy cảm cục bộ khi b <= 964; quét đầy đủ và quét mã PQ vượt 10 ms)")


def kiem_doc_them():
    x, ung_vien = bon_ung_vien()
    Yv = [x] + ung_vien                                  # đỉnh 0 là x, đỉnh k là v_k
    d = lambda a, b: tron(math.dist(Yv[a], Yv[b]), 3)
    assert [d(v, 0) for v in (1, 3, 2, 4)] == [2.022, 2.474, 2.751, 3.041]
    assert d(3, 1) == 0.985 and d(2, 1) == 0.849 and d(4, 1) == 5.004
    assert chon_da_dang(x, [1, 2, 3, 4], 2, Yv) == [1, 4]
    assert hnsw.chon_lang_gieng(sorted((math.dist(x, Yv[v]), v) for v in (1, 2, 3, 4)), 2) == [1, 3]
    assert ung_vien[0][0] > 0 and ung_vien[2][0] > 0 and ung_vien[3][0] < 0    # v1, v3 cùng phía; v4 phía kia
    bao("Đọc thêm: Ví dụ 07.23 (2.022, 2.474, 2.751, 3.041; 0.985, 0.849, 5.004; CHỌN-ĐA-DẠNG chọn "
        "{v1, v4}, hai đỉnh gần nhất là {v1, v3})")


def kiem_tinh_huong():
    c = ut.ivf_pq(N10, D3072, 10 ** 5, 64, 512, 256, 8, TOC_DO)
    assert c["byte_danh_sach"] / TB == 5.2 and tron(c["byte_tam_tho"] / GB, 2) == 1.23
    assert tron(c["giay"] * 1000, 2) == 3.63 < 10
    # Tình huống 07.2
    N, k_c, nprobe, do_duoc = 10 ** 4, 4096, 13, 106
    assert tron(N / k_c, 2) == 2.44 and N % k_c != 0
    du_doan = nprobe * N / k_c
    assert tron(du_doan, 2) == 31.74 and tron(do_duoc / du_doan, 2) == 3.34
    assert tron(do_duoc / nprobe, 2) == 8.15 and k_c + do_duoc == 4_202 and tron(N / 4_202, 2) == 2.38
    assert tron((do_duoc / nprobe) / (N / k_c), 2) == 3.34
    # sum |L_i|^2 / N >= N / k_c (Cauchy–Schwarz), dấu bằng khi và chỉ khi mọi danh sách cùng cỡ
    rng = random.Random(41)
    for _ in range(500):
        k = rng.randint(1, 8)
        L = [rng.randint(0, 6) for _ in range(k)]
        Nn = sum(L)
        if Nn == 0:
            continue
        ve_trai, ve_phai = F(sum(c * c for c in L), Nn), F(Nn, k)
        assert ve_trai >= ve_phai and (ve_trai == ve_phai) == (len(set(L)) == 1)
    bao("Tình huống 07.1 (5.2 TB cộng 1.23 GB, 3.63 ms), 07.2 (2.44, 8.15, 3.34 lần, 31.74, 4 202, 2.38 lần; "
        "bất đẳng thức cỡ danh sách trên 500 bộ ngẫu nhiên)")


def kiem_on_cuoi_chuong():
    assert F(8, 10) == F(4, 5) and 5 * 10 ** 6 * 3072 == 1.536e10 and tron(1.536e10 / 1e10, 2) == 1.54
    W2, _, vet2 = bay_dinh(2)
    W3, _, vet3 = bay_dinh(3)
    assert dong_vet(vet2[3], ten7) == ("s", "a", "dừng") and dong_vet(vet3[3], ten7)[:2] == ("s", "s")
    assert 6 not in {v for _, v in W2} and W3[0][1] == 6
    byte_ma, _, _, lap, o_bang, _ = ut.pq(N10, D3072, 256, 256)
    assert byte_ma == 256 and o_bang == 65_536 and lap == 786_432
    bao("Câu hỏi ôn cuối chương: 8/10 và 1.54·10^10; ef = 2 dừng ở s, ef = 3 mở s; 256 byte, 65 536 ô, "
        "786 432 phép nhân cộng")


# ---------------------------------------------------------------------------
# Tệp bài tập: ba nhiệm vụ thực hành 07.17–07.19
# ---------------------------------------------------------------------------

def kiem_tep_bai_tap():
    # Bài tập 07.17: F(k_c) = k_c + nprobe * N / k_c qua uoc_tinh.ivf_pq với D = 64
    def F_(N, k_c, nprobe=15, D=64):
        c = ut.ivf_pq(N, D, k_c, nprobe, 1, 256, 8, 1)
        return c["chon"] / D + c["n_c"]

    CAC_K = (64, 256, 1024, 4096)
    tot_nhat = {}
    for e in range(10, 25):
        gia_tri = {k_c: F_(2 ** e, k_c) for k_c in CAC_K}
        assert all(v == k_c + 15 * 2 ** e / k_c for k_c, v in gia_tri.items())
        tot_nhat[e] = min(gia_tri, key=gia_tri.get)
    assert [F_(2 ** 10, k) for k in CAC_K] == [304, 316, 1039, 4099.75]
    assert [F_(2 ** 14, k) for k in CAC_K] == [3904, 1216, 1264, 4156]
    assert [F_(2 ** 20, k) for k in CAC_K] == [245_824, 61_696, 16_384, 7_936]
    assert tot_nhat == {e: 64 if e == 10 else 256 if e <= 14 else 1024 if e <= 18 else 4096 for e in range(10, 25)}
    ranh_gioi = [math.floor(4 * k * k / 15) for k in (64, 256, 1024)]        # F(k) = F(4k) khi N = 4k^2/15
    assert ranh_gioi == [1_092, 17_476, 279_620]
    assert 2 ** 10 < 1_092 < 2 ** 11 and 2 ** 14 < 17_476 < 2 ** 15 and 2 ** 18 < 279_620 < 2 ** 19
    # Bài tập 07.18: ghép tâm con của bốn mã, bình phương khoảng cách từ x
    bo_ma, x, q, bon_ma = hai_doan()
    tai = [tai_dung(ma, bo_ma) for ma in bon_ma]
    assert tai == [(0, 2, 3, 0), (2, 0, 0, 0), (0, 2, 0, 0), (2, 0, 3, 0)]
    assert [tron(binh_phuong(x, t)) for t in tai] == [0.18, 13.78, 7.38, 6.58]
    assert bon_ma[min(range(4), key=lambda i: binh_phuong(x, tai[i]))] == ma_hoa_pq(x, bo_ma) == (0, 1)
    # Bài tập 07.19: K = 3, nprobe = 1..4, recall@1, recall@3, bốn số đếm, 8 + 36 nprobe phép tính
    tam, Y, q, bo_ma, danh_sach = du_lieu_muc_5()
    dung = {8, 3, 7}
    bang = []
    for nprobe in (1, 2, 3, 4):
        kq, dem = tim_ivf_pq_co_dem(q, 3, nprobe, tam, danh_sach, bo_ma)
        tra = [t for _, t in kq]
        bang.append((set(tra), int(tra[0] == 8), do_thu_hoi(tra, dung, 3), dem["khoảng cách tới tâm thô"],
                     dem["lập bảng"], dem["chấm mã"], dem["phép tra"]))
        c = ut.ivf_pq(16, 2, 4, nprobe, 1, 16, 8, 1)
        assert c["chon"] == 8 and c["lap_bang"] == 32 * nprobe and c["tra"] == dem["phép tra"] == 4 * nprobe
        assert c["tong"] == 8 + 36 * nprobe
    assert bang == [({8, 7, 5}, 1, F(2, 3), 4, 1, 4, 4), ({8, 3, 7}, 1, F(1), 4, 2, 8, 8),
                    ({8, 3, 7}, 1, F(1), 4, 3, 12, 12), ({8, 3, 7}, 1, F(1), 4, 4, 16, 16)]
    assert [8 + 36 * n for n in (1, 2, 3, 4)] == [44, 80, 116, 152]
    bao("Tệp bài tập: 07.17 (F trên lưới 2^10..2^24, k_c tốt nhất 64, 256, 1024, 4096; dòng 2^20 "
        "245 824, 61 696, 16 384, 7 936; ranh giới 1 092, 17 476, 279 620), 07.18 (bốn điểm tái dựng; "
        "0.18, 13.78, 7.38, 6.58; mã (0, 1)), 07.19 (bảng nprobe = 1..4; recall@3 2/3, 1, 1, 1; "
        "44, 80, 116, 152 phép tính)")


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
    kiem_muc_6()
    kiem_doc_them()
    kiem_tinh_huong()
    kiem_on_cuoi_chuong()
    kiem_tep_bai_tap()
    print("Mọi phép kiểm của Bài 07 đều đạt.")
