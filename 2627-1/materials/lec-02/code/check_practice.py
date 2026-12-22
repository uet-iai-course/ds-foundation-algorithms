# -*- coding: utf-8 -*-
"""Kiểm lại mọi con số của ghi chú Bài 02 bằng mô phỏng và bằng công thức.

Chạy: python3 check_practice.py                 (in từng phép kiểm)
      python3 check_practice.py -q              (chỉ in dòng kết luận)
      python3 check_practice.py --ghi-chu ĐƯỜNG-DẪN
                (so thân hàm với các khối ```python fold của một ghi chú khác;
                 mặc định ../lecture-note.md)
Mỗi phép kiểm là một assert; chạy hết không lỗi nghĩa là mọi số khớp.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import ast
import inspect
import math
import random
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

import mapreduce_mo_phong as mr
import dem_tu as dt
import ma_tran_vec_to as mv
import nhan_ma_tran as nm
from mapreduce_mo_phong import (chay_map, chay_map_co_combine, chay_reduce,
                                cong_viec_co_bo_dem, cong_viec_mapreduce,
                                h_mac_dinh, phan_phoi_va_nhom)
from dem_tu import (D1, D2, H_VI_DU, X_HAI_VAN_BAN, combine_trang_thai,
                    map_dem_tu, map_so, map_trang_thai, reduce_cong,
                    reduce_do_dai, reduce_gia_tri_dau, reduce_trung_binh, so_tu,
                    trung_binh_cuc_bo)

THU_MUC = Path(__file__).resolve().parent
IN = "-q" not in sys.argv


def bao(noi_dung):
    if IN:
        print(noi_dung)


def gan(a, b, sai_so=1e-9):
    return abs(a - b) <= sai_so * max(1.0, abs(a), abs(b))


# ---------------------------------------------------------------------------
# Thân hàm trùng với khối mã của ghi chú
# ---------------------------------------------------------------------------

def kiem_trung_ghi_chu(duong_dan):
    """So từng hàm của các khối ```python fold với hàm cùng tên của gói."""
    if not duong_dan.exists():
        bao(f"Ghi chú: không có {duong_dan}, bỏ qua phép so thân hàm")
        return
    van_ban = duong_dan.read_text(encoding="utf-8")
    khoi = re.findall(r"^```python fold\n(.*?)^```", van_ban, re.S | re.M)
    if not khoi:
        bao(f"Ghi chú: {duong_dan.name} không có khối python fold, bỏ qua")
        return
    cac_mo_dun = [mr, dt, mv, nm]
    so_ham = 0
    for ma in khoi:
        for nut in ast.parse(ma).body:
            if isinstance(nut, ast.FunctionDef):
                mo_dun = next(md for md in cac_mo_dun if hasattr(md, nut.name))
                cua_goi = ast.parse(inspect.getsource(getattr(mo_dun, nut.name))).body[0]
                assert ast.dump(cua_goi) == ast.dump(nut), f"thân hàm khác: {nut.name}"
                so_ham += 1
            elif isinstance(nut, ast.Assign):
                ten = nut.targets[0].id
                gia_tri = ast.literal_eval(nut.value)
                assert any(getattr(md, ten, None) == gia_tri for md in cac_mo_dun), ten
    bao(f"Ghi chú: {so_ham} hàm của {len(khoi)} khối python fold trùng thân với gói")


# ---------------------------------------------------------------------------
# Mục 1. Ba bài toán
# ---------------------------------------------------------------------------

def kiem_muc_1():
    # Ví dụ 02.1: 2e10 trang x 2e4 byte
    kho = 2e10 * 2e4
    assert kho == 4e14
    giay_35 = kho / 3.5e7
    assert round(giay_35 / 1e7, 2) == 1.14 and round(giay_35 / 86_400) == 132
    assert round(kho / 3e7 / 86_400) == 154
    giay_1000 = kho / 1000 / 3.5e7
    assert round(giay_1000 / 1e4, 2) == 1.14 and round(giay_1000 / 3600, 1) == 3.2
    # Câu hỏi ôn nhanh
    assert 1e12 / 6.4e7 == 15_625
    assert [k % 3 for k in (4, 7, 9)] == [1, 1, 0]
    # Ví dụ 02.3, 02.4: tính trực tiếp trên một máy
    y = [sum(a * v for a, v in zip(hang, mv.V_VD)) for hang in mv.A_VD]
    assert y == [9, 8, 9, 11]
    assert nm.nhan_truc_tiep(nm.A_VD, nm.B_VD) == [[19, 22], [43, 50]]
    # Câu hỏi tự kiểm tra 2: b_21 = 7 góp vào các ô (1, 1) và (2, 1)
    cap = nm.map_nhan_ban(2)(None, ("B", 2, 1, 7))
    assert [k for k, _ in cap] == [(1, 1), (2, 1)]
    bao("Mục 1: 400 TB, 132 / 154 ngày, 3.2 giờ; 15 625 khối; y = (9, 8, 9, 11); AB khớp")


# ---------------------------------------------------------------------------
# Mục 2. Đếm từ bằng một công việc
# ---------------------------------------------------------------------------

def thoi_gian_cong(n, P):
    """Mô phỏng Mệnh đề 02.17: đếm phép cộng của pha Map (cực đại) và pha Reduce."""
    phan = [list(range(n))[j * n // P:(j + 1) * n // P] for j in range(P)]
    pha_map = max(len(p) - 1 for p in phan)
    pha_reduce = P - 1
    tong_phep_cong = sum(len(p) - 1 for p in phan) + pha_reduce
    return pha_map, pha_reduce, pha_map + pha_reduce, tong_phep_cong


def kiem_muc_2():
    # Ví dụ 02.5 và Bổ đề 02.7(c): ba nhóm G_1 = {1, 4}, G_2 = {2, 5}, G_3 = {3, 6}
    a = [2, 4, 9, 1, 3, 5]
    gamma = [a[0] + a[3], a[1] + a[4], a[2] + a[5]]
    assert gamma == [3, 7, 14] and sum(gamma) == 24 == sum(a)
    assert sum(a) + a[0] == 26                         # a_1 bị cộng hai lần
    tb = lambda x, y: (x + y) / 2
    assert tb(tb(2, 4), 9) == 6 and tb(2, tb(4, 9)) == 4.25 and sum([2, 4, 9]) / 3 == 5
    dau = lambda x, y: x
    assert dau(2, 4) == 2 and dau(4, 2) == 4

    # Ví dụ 02.6 và khối mã Mục 2.3
    Y = cong_viec_mapreduce(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2, H_VI_DU)
    assert Y == [("mèo", 2), ("chim", 1), ("chó", 2)]
    Y, bd = cong_viec_co_bo_dem(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2,
                                H_VI_DU, kich_thuoc=so_tu)
    assert bd.Z == [[("mèo", 1), ("chó", 1), ("mèo", 1)], [("chó", 1), ("chim", 1)]]
    assert [dict(G_z) for G_z in bd.G] == [{"mèo": [1, 1], "chim": [1]}, {"chó": [1, 1]}]
    # Mệnh đề 02.15 trên Ví dụ 02.6: I = 5, H = 5, C = 10; 16 byte mỗi cặp
    assert (bd.I, bd.so_cap_map, bd.H, bd.C, bd.so_cap_ra) == (5, 5, 5, 10, 3)
    assert 16 * bd.H == 80
    # h_mac_dinh: cùng ba cặp, thứ tự có thể khác
    assert sorted(cong_viec_mapreduce(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2)) == \
        sorted([("mèo", 2), ("chim", 1), ("chó", 2)])
    # Câu hỏi tự kiểm tra 1: mọi khóa vào tác vụ 0
    Y, bd = cong_viec_co_bo_dem(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2,
                                lambda k, r: 0)
    assert dict(bd.G[1]) == {} and sorted(Y) == sorted([("mèo", 2), ("chó", 2), ("chim", 1)])

    # Ba giả thiết của Mệnh đề 02.13 bị bỏ
    Y = cong_viec_mapreduce([(1, D1), (1, D1), (2, D2)], map_dem_tu, reduce_cong, 2, 2)
    assert dict(Y)["mèo"] == 4                         # đọc hai bản sao của d_1
    luot = {"n": 0}

    def h_xen_ke(k, r):                                 # h không phải một hàm
        if k != "chó":
            return 0
        luot["n"] += 1
        return luot["n"] % 2
    Y = cong_viec_mapreduce(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2, h_xen_ke)
    assert Y.count(("chó", 1)) == 2 and ("chó", 2) not in Y
    # Reduce phát giá trị đầu tiên: (mèo, 1), (chó, 1), sai số đếm;
    # trên danh sách [2, 1] đầu ra là 2 hay 1 tùy thứ tự gom
    for X in (X_HAI_VAN_BAN, X_HAI_VAN_BAN[::-1]):
        Y = cong_viec_mapreduce(X, map_dem_tu, reduce_gia_tri_dau, 2, 2)
        assert sorted(Y) == [("chim", 1), ("chó", 1), ("mèo", 1)]
    assert reduce_gia_tri_dau("w", [2, 1]) != reduce_gia_tri_dau("w", [1, 2])
    # Thuật toán 02.11, chi phí: chạy Reduce làm sum(l_i) - |W| = 5 - 3 = 2 phép cộng
    assert sum(c - 1 for c in Counter((D1 + " " + D2).split()).values()) == 2

    # Định nghĩa 02.16: bốn máy 1, 1, 1, 5 giây
    assert max([1, 1, 1, 5]) == 5 and sum([1, 1, 1, 5]) / 4 == 2
    # Mệnh đề 02.17 và Ví dụ 02.7, n = 16
    bang = {P: thoi_gian_cong(16, P) for P in (1, 2, 4, 8, 16)}
    assert {P: bang[P][:3] for P in bang} == {1: (15, 0, 15), 2: (7, 1, 8), 4: (3, 3, 6),
                                             8: (1, 7, 8), 16: (0, 15, 15)}
    assert all(bang[P][3] == 15 for P in bang)         # tổng n - 1 phép cộng
    assert all(bang[P][2] == 16 / P + P - 2 for P in bang)
    S = {P: bang[1][2] / bang[P][2] for P in bang}
    assert S == {1: 1, 2: 1.875, 4: 2.5, 8: 1.875, 16: 1}
    assert min(bang, key=lambda P: bang[P][2]) == 4 == math.isqrt(16)
    # Câu hỏi tự kiểm tra 3: n = 36
    assert [thoi_gian_cong(36, P)[2] for P in (3, 6, 12)] == [13, 10, 13]

    # Bài tập 02.1: ba bản ghi (a, b, trường khác), không Combine
    X = [(1, (1, 5, 0)), (2, (1, 7, 0)), (3, (2, 4, 0))]
    Y, bd = cong_viec_co_bo_dem(X, lambda k, x: [(x[0], x[1])], reduce_cong, 2, 2)
    assert (bd.I, bd.H, bd.C) == (3, 3, 6) and sorted(Y) == [(1, 12), (2, 4)]
    bao("Mục 2: vết Ví dụ 02.6, I = H = 5, C = 10; ba phản ví dụ; T_P = 15, 8, 6, 8, 15; "
        "S_4 = 2.5; n = 36: 13, 10, 13; Bài tập 02.1 C = 6")


# ---------------------------------------------------------------------------
# Mục 3. Combine và trạng thái gộp
# ---------------------------------------------------------------------------

def chay_hadoop_streaming():
    """Chạy mapper.py, sắp xếp, reducer.py (làm Combine rồi làm Reduce) trên hai văn bản."""
    def chay(tep, dau_vao):
        kq = subprocess.run([sys.executable, str(THU_MUC / tep)], input=dau_vao,
                            capture_output=True, text=True, encoding="utf-8",
                            check=True)
        return kq.stdout.splitlines()
    dau_ra_map = [chay("mapper.py", d + "\n") for d in (D1, D2)]
    sau_combine = [chay("reducer.py", "".join(l + "\n" for l in sorted(z)))
                   for z in dau_ra_map]
    gop = sorted(l for z in sau_combine for l in z)
    dau_ra = chay("reducer.py", "".join(l + "\n" for l in gop))
    return dau_ra_map, sau_combine, dau_ra


def kiem_muc_3():
    # Ví dụ 02.8
    Y, bd = cong_viec_co_bo_dem(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2, H_VI_DU,
                                combine_fn=reduce_cong, kich_thuoc=so_tu)
    assert bd.Z == [[("mèo", 2), ("chó", 1)], [("chó", 1), ("chim", 1)]]
    assert [dict(G_z) for G_z in bd.G] == [{"mèo": [2], "chim": [1]}, {"chó": [1, 1]}]
    assert sorted(Y) == sorted([("mèo", 2), ("chó", 2), ("chim", 1)])
    assert (bd.so_cap_map, bd.H) == (5, 4) and (5 - 4) / 5 == 0.2
    # khối mã Mục 3.1: Z'_1 của Ví dụ 02.8
    assert chay_map_co_combine(X_HAI_VAN_BAN[:1], map_dem_tu, reduce_cong) == \
        [("mèo", 2), ("chó", 1)]
    # Thuật toán 02.20, chi phí: tác vụ 1 làm |Z_1| - |W(X_1)| = 3 - 2 = 1 phép cộng
    assert len(D1.split()) - len(set(D1.split())) == 1
    # Mệnh đề 02.22: 4 <= H <= 5; Combine chỉ ở tác vụ 2 cho H = 5 (câu hỏi tự kiểm tra 3)
    can_duoi = sum(len(set(d.split())) for d in (D1, D2))
    Z = [chay_map([(1, D1)], map_dem_tu),
         chay_map_co_combine([(2, D2)], map_dem_tu, reduce_cong)]
    assert can_duoi == 4 and sum(len(Z_j) for Z_j in Z) == 5
    # Phản ví dụ sau Mệnh đề 02.21: Reduce phát độ dài danh sách
    Y0 = dict(cong_viec_mapreduce(X_HAI_VAN_BAN, map_dem_tu, reduce_do_dai, 2, 2, H_VI_DU))
    Y1 = dict(cong_viec_mapreduce(X_HAI_VAN_BAN, map_dem_tu, reduce_do_dai, 2, 2, H_VI_DU,
                                  combine_fn=reduce_cong))
    assert (Y0["mèo"], Y1["mèo"]) == (2, 1)

    # Ví dụ 02.9: tác vụ 1 giữ [2, 4], tác vụ 2 giữ [9]
    cac_phan = [[(1, 2), (2, 4)], [(3, 9)]]
    Y, bd = cong_viec_co_bo_dem(None, map_so, trung_binh_cuc_bo, 2, 1,
                                combine_fn=trung_binh_cuc_bo, cac_phan=cac_phan)
    assert bd.Z == [[("k0", 3.0)], [("k0", 9.0)]] and Y == [("k0", 6.0)]
    Y, bd = cong_viec_co_bo_dem(None, map_trang_thai, reduce_trung_binh, 2, 1,
                                combine_fn=combine_trang_thai, cac_phan=cac_phan)
    assert bd.Z == [[("k0", (6, 2))], [("k0", (9, 1))]] and Y == [("k0", 5.0)]
    # Ví dụ 02.10: vết chạy trạng thái tổng–số lượng
    assert [chay_map(X_p, map_trang_thai) for X_p in cac_phan] == \
        [[("k0", (2, 1)), ("k0", (4, 1))], [("k0", (9, 1))]]
    assert [dict(G_z) for G_z in bd.G] == [{"k0": [(6, 2), (9, 1)]}]
    assert dt.gop_trang_thai([(6, 2), (9, 1)]) == (15, 3) and bd.H == 2 == len(cac_phan)
    # Khối mã Mục 3.2: m = 2 chia thành [(1, 2)] và [(2, 4), (3, 9)]
    X = [(1, 2), (2, 4), (3, 9)]
    assert mr.chia_dau_vao(X, 2) == [[(1, 2)], [(2, 4), (3, 9)]]
    assert cong_viec_mapreduce(X, map_trang_thai, reduce_trung_binh, m=2, r=1,
                               combine_fn=combine_trang_thai) == [("k0", 5.0)]
    # Thuật toán 02.24: H <= m; mọi cách chia cho cùng trung bình
    for m in (1, 2, 3, 5):
        Y, bd = cong_viec_co_bo_dem([(i, a) for i, a in enumerate([2, 4, 9, 1, 3], 1)],
                                    map_trang_thai, reduce_trung_binh, m, 1,
                                    combine_fn=combine_trang_thai)
        assert bd.H <= m and Y == [("k0", 19 / 5)]
    # Câu hỏi tự kiểm tra 1: (k0, (12, 3))
    assert combine_trang_thai("k0", [(1, 1), (3, 1), (8, 1)]) == [("k0", (12, 3))]
    # Câu hỏi ôn cuối chương 2: phương sai bằng trạng thái (s, s2, c)
    so = [2, 4, 9]
    s, s2, c = sum(so), sum(x * x for x in so), len(so)
    assert gan(s2 / c - (s / c) ** 2, sum((x - 5) ** 2 for x in so) / 3)

    # Nhận xét 02.12, 02.26: mapper.py và reducer.py, ba bộ đếm 5, 4, 3
    dau_ra_map, sau_combine, dau_ra = chay_hadoop_streaming()
    assert sum(map(len, dau_ra_map)) == 5
    assert sum(map(len, sau_combine)) == 4
    assert dau_ra == ["chim\t1", "chó\t2", "mèo\t2"]
    vi_du = THU_MUC.parents[2] / "examples" / "lec-02" / "hadoop-compose"
    for tep in ("mapper.py", "reducer.py"):
        if (vi_du / tep).exists():
            assert (vi_du / tep).read_bytes() == (THU_MUC / tep).read_bytes(), tep
    bao("Mục 3: Ví dụ 02.8 H = 5 -> 4; Ví dụ 02.9: 6 sai; Ví dụ 02.10: (15, 3) -> 5, "
        "H = 2 = m; Hadoop Streaming 5, 4, 3")


# ---------------------------------------------------------------------------
# Mục 4. Nhân ma trận–véc-tơ theo hàng
# ---------------------------------------------------------------------------

def kiem_muc_4():
    A, v = mv.A_VD, mv.V_VD
    khoi = mv.ban_ghi_theo_khoi(A, 2)
    assert mv.nhan_ma_tran_vec_to(khoi, v, m=4) == [9, 8, 9, 11]
    y, bd = mv.do_nhan_ma_tran_vec_to(khoi, v, m=4)
    assert bd.Z == [[(1, 5), (2, 2)], [(1, 4), (2, 6)], [(3, 2), (4, 3)], [(3, 7), (4, 8)]]
    L = {k: v_k for G_z in bd.G for k, v_k in G_z.items()}
    assert L == {1: [5, 4], 2: [2, 6], 3: [2, 7], 4: [3, 8]}
    # Ví dụ 02.12: I = 32, H = 16 hoặc 8
    assert (bd.so_cap_map, bd.H, bd.I) == (16, 8, 32)
    y, bd = mv.do_nhan_ma_tran_vec_to(khoi, v, m=4, combine=False)
    assert (bd.H, bd.I) == (16, 32)
    # Thuật toán 02.27, chi phí: n - |Y| = 12 phép cộng (8 ở Combine, 4 ở Reduce)
    assert (16 - 8) + (8 - 4) == 16 - 4
    # Câu hỏi tự kiểm tra 3: khóa cột, nhóm của cột 4 là [4, 0, 4, 8], tổng 16, y_4 = 11
    nhom_cot_4 = [A[i][3] * v[3] for i in range(4)]
    assert nhom_cot_4 == [4, 0, 4, 8] and sum(nhom_cot_4) == 16 != y[3] == 11
    # Câu hỏi tự kiểm tra 1: m = 8 phần, mỗi phần nửa khối: I = 48
    y, bd = mv.do_nhan_ma_tran_vec_to(khoi, v, m=8)
    assert bd.I == 48 and y == [9, 8, 9, 11]
    # Câu hỏi tự kiểm tra 2: mỗi phần trọn một hàng: H = 4
    y, bd = mv.do_nhan_ma_tran_vec_to(mv.ban_ghi_theo_hang(A), v, m=4)
    assert bd.H == 4 and y == [9, 8, 9, 11]
    # Hàng toàn số 0 không có bản ghi: điền hàng vắng cho y_i = 0
    thua = [(i, j, a) for (i, j, a) in mv.ban_ghi_theo_hang(A) if i != 2]
    assert mv.nhan_ma_tran_vec_to(thua, v, m=3) == [9, 0, 9, 11]
    # Bài tập 02.2: ma trận 2 x 3, v = (1, 1, 1); khóa i chạy từ 1 đến N_1 = 2
    X = [((i, j), (i, j, a)) for i, hang in enumerate([[1, 2, 3], [4, 5, 6]], 1)
         for j, a in enumerate(hang, 1)]
    Y, bd = cong_viec_co_bo_dem(X, mv.map_tich({1: 1, 2: 1, 3: 1}), reduce_cong, 2, 2)
    assert sorted(bd.Z[0] + bd.Z[1]) == [(1, 1), (1, 2), (1, 3), (2, 4), (2, 5), (2, 6)]
    assert sorted(Y) == [(1, 6), (2, 15)]
    # 8 TB so với 64 GB
    assert 8e12 / 6.4e10 == 125
    bao("Mục 4: y = (9, 8, 9, 11); L_i = [5,4], [2,6], [2,7], [3,8]; I = 32, H = 16 / 8; "
        "m = 8: I = 48; theo hàng H = 4; cột 4: 16 khác 11; Bài tập 02.2 y = (6, 15)")


# ---------------------------------------------------------------------------
# Mục 5. Chia dải
# ---------------------------------------------------------------------------

def kiem_muc_5():
    A, v = mv.A_VD, mv.V_VD
    khoi = mv.ban_ghi_theo_khoi(A, 2)
    cac_dai = mv.chia_dai(khoi, v, 2)
    assert [v_t for _, v_t in cac_dai] == [{1: 1, 2: 2}, {3: 3, 4: 4}]
    assert mv.nhan_theo_dai(khoi, v, beta=2, m_moi_dai=2) == [9, 8, 9, 11]
    y, bd = mv.do_nhan_theo_dai(khoi, v, beta=2, m_moi_dai=2)
    # Ví dụ 02.13: cùng các cặp sau Combine như Ví dụ 02.11, I = 24
    y10, bd10 = mv.do_nhan_ma_tran_vec_to(khoi, v, m=4)
    assert sorted(map(sorted, bd.Z)) == sorted(map(sorted, bd10.Z)) and bd.H == 8
    assert bd.I == 24
    # Bài tập 02.3: không Combine, C = 40 = 24 + 16
    y, bd = mv.do_nhan_theo_dai(khoi, v, beta=2, m_moi_dai=2, combine=False)
    assert (bd.I, bd.H, bd.C) == (24, 16, 40)
    # mỗi dải một phần: C = 2n + N
    y, bd = mv.do_nhan_theo_dai(khoi, v, beta=2, m_moi_dai=1, combine=False)
    assert bd.C == 2 * 16 + 4
    # Câu hỏi tự kiểm tra 2: beta = 4, mỗi dải một phần, I = 20, có Combine H = 16
    y, bd = mv.do_nhan_theo_dai(khoi, v, beta=4, m_moi_dai=1)
    assert (bd.I, bd.H) == (20, 16) and y == [9, 8, 9, 11]
    # Với Combine, H có thể tăng: phần theo hàng cho H = 4, thêm hai dải cho H = 8
    theo_hang = mv.ban_ghi_theo_hang(A)
    y, bd1 = mv.do_nhan_ma_tran_vec_to(theo_hang, v, m=4)
    y, bd2 = mv.do_nhan_theo_dai(theo_hang, v, beta=2, m_moi_dai=4)
    assert (bd1.H, bd2.H) == (4, 8)
    # Quy mô: beta >= 125 với 64 GB, >= 250 với 32 GB
    assert 8e12 / 6.4e10 == 125 and 8e12 / 3.2e10 == 250
    # Câu hỏi ôn cuối chương 3: N = 10^6, n = 10^7, m = 100, 10^5 thành phần mỗi máy
    beta = math.ceil(10 ** 6 / 10 ** 5)
    assert beta == 10 and 10 ** 7 + 100 * 10 ** 6 // beta == 2 * 10 ** 7
    bao("Mục 5: I = 24 so với 32; Bài tập 02.3 C = 40; beta = 4: I = 20, H = 16; "
        "Combine theo hàng H = 4 -> 8 khi chia dải; beta >= 125, 250; ôn tập: I = 2e7")


# ---------------------------------------------------------------------------
# Mục 6. Nhân hai ma trận bằng một công việc
# ---------------------------------------------------------------------------

def ma_tran_ngau_nhien(N, rng):
    return [[rng.randint(-3, 5) for _ in range(N)] for _ in range(N)]


def kiem_muc_6():
    assert nm.nhan_ma_tran_mot_cong_viec(nm.A_VD, nm.B_VD) == [[19, 22], [43, 50]]
    C, bd = nm.do_mot_cong_viec(nm.A_VD, nm.B_VD)
    # Ví dụ 02.14: 16 cặp, mỗi danh sách 2N = 4 giá trị
    assert (bd.I, bd.so_cap_map, bd.H, bd.q, bd.so_reducer) == (8, 16, 16, 4, 4)
    L = {k: sorted(L_k) for G_z in bd.G for k, L_k in G_z.items()}
    assert L[(1, 1)] == [("A", 1, 1), ("A", 2, 2), ("B", 1, 5), ("B", 2, 7)]
    assert L[(2, 2)] == [("A", 1, 3), ("A", 2, 4), ("B", 1, 6), ("B", 2, 8)]
    # Bài tập 02.4: C = 2N^2 + 2N^3 = 24
    assert bd.C == 24
    # Mệnh đề 02.36 với N = 3 và N = 4
    rng = random.Random(2)
    for N in (3, 4):
        A, B = ma_tran_ngau_nhien(N, rng), ma_tran_ngau_nhien(N, rng)
        C, bd = nm.do_mot_cong_viec(A, B)
        assert C == nm.nhan_truc_tiep(A, B)
        assert (bd.I, bd.H, bd.q, bd.so_reducer) == (2 * N ** 2, 2 * N ** 3, 2 * N, N ** 2)
        assert bd.ty_le_nhan_ban(2 * N ** 2) == N
    # Mục 6.1: rho của đếm từ không Combine: 1 theo từ, 5/2 theo văn bản
    Y, bd = cong_viec_co_bo_dem(X_HAI_VAN_BAN, map_dem_tu, reduce_cong, 2, 2)
    assert bd.ty_le_nhan_ban(5) == 1 and bd.ty_le_nhan_ban(2) == 5 / 2 and bd.q >= 2
    # Câu hỏi tự kiểm tra 2: Thuật toán 02.27 không Combine trên Ví dụ 02.11
    y, bd = mv.do_nhan_ma_tran_vec_to(mv.ban_ghi_theo_khoi(mv.A_VD, 2), mv.V_VD, m=4,
                                      combine=False)
    assert bd.ty_le_nhan_ban(16) == 1 and bd.q == 4
    # N = 1000: H = 2e9, gấp 1000 lần I = 2e6
    N = 1000
    assert (2 * N ** 2, 2 * N ** 3, 2 * N) == (2 * 10 ** 6, 2 * 10 ** 9, 2000)
    assert 2 * N ** 3 // (2 * N ** 2) == 1000 and N * 2 * N == 2 * N ** 2
    bao("Mục 6: Ví dụ 02.14 H = 16, q = 4; Bài tập 02.4 C = 24; đếm từ rho = 1 hoặc 5/2; "
        "Thuật toán 02.27 rho = 1, q = 4; N = 1000: H = 2e9")


# ---------------------------------------------------------------------------
# Mục 7. Giảm truyền thông
# ---------------------------------------------------------------------------

def kiem_muc_7():
    rng = random.Random(7)
    A4, B4 = ma_tran_ngau_nhien(4, rng), ma_tran_ngau_nhien(4, rng)
    dung = nm.nhan_truc_tiep(A4, B4)
    # Ví dụ 02.15: N = 4, g = 2
    C, bd = nm.do_theo_nhom(A4, B4, g=2)
    assert C == dung and (bd.H, bd.q, bd.so_reducer) == (64, 16, 4)
    assert bd.ty_le_nhan_ban(32) == 2
    assert nm.nhan_ma_tran_theo_nhom(A4, B4, g=2) == dung
    # khối mã Mục 7.1 và 7.2: tích AA với A của Ví dụ 02.3, N = 4, g = 2
    A_3 = mv.A_VD
    assert nm.nhan_ma_tran_theo_nhom(A_3, A_3, g=2) == nm.nhan_ma_tran_mot_cong_viec(A_3, A_3)
    assert nm.nhan_ma_tran_hai_cong_viec(A_3, A_3, g=2) == nm.nhan_ma_tran_mot_cong_viec(A_3, A_3)
    # g = N trùng Thuật toán 02.34; g = 1 là một reducer nhận cả hai ma trận
    C, bd = nm.do_theo_nhom(A4, B4, g=4)
    assert C == dung and (bd.H, bd.q) == (128, 8)
    C, bd = nm.do_theo_nhom(A4, B4, g=1)
    assert C == dung and (bd.H, bd.q, bd.so_reducer) == (32, 32, 1)
    # Bài tập 02.5, kiểm tra lại: bốn reducer q_l = 16, tổng bình phương 1024 = 4 N^4
    C, bd = nm.do_theo_nhom(A4, B4, g=2)
    q_l = [len(L) for G_z in bd.G for L in G_z.values()]
    assert q_l == [16] * 4 and sum(x * x for x in q_l) == 1024 == 4 * 4 ** 4
    assert sum(q_l) / 32 == 2 == 2 * 16 / 16
    # Mệnh đề 02.38 với N = 1000, g = 100
    N, g = 1000, 100
    assert (2 * N ** 2 // g, 2 * g * N ** 2) == (2 * 10 ** 4, 2 * 10 ** 8)

    # Ví dụ 02.16: N = 2, g = 2
    assert nm.nhan_ma_tran_hai_cong_viec(nm.A_VD, nm.B_VD, g=2) == [[19, 22], [43, 50]]
    C, d1, d2 = nm.do_hai_cong_viec(nm.A_VD, nm.B_VD, g=2)
    tich = {k: L for G_z in d1.G for k, L in G_z.items()}
    assert len(tich) == 8 and all(len(L) == 2 for L in tich.values())
    assert sorted(d2.Z[0] + d2.Z[1]) == sorted([((1, 1), 5), ((1, 1), 14), ((1, 2), 6),
                                                ((1, 2), 16), ((2, 1), 15), ((2, 1), 28),
                                                ((2, 2), 18), ((2, 2), 32)])
    assert (d1.H, d2.H, d1.H + d2.H, d1.q) == (16, 8, 24, 2)
    # Hình Mục 7.2 và Ví dụ 02.17: N = 4, g = 2
    C, d1, d2 = nm.do_hai_cong_viec(A4, B4, g=2)
    assert C == dung and (d1.H, d2.H, d1.q, d1.so_reducer) == (64, 32, 8, 8)
    assert nm.nhan_ma_tran_hai_cong_viec(A4, B4, g=2) == dung
    # Thêm Combine ở công việc 2 (Mục 7.2): H_2 không tăng
    C, e1, e2 = nm.do_hai_cong_viec(A4, B4, g=2, combine2=True)
    assert C == dung and e2.H <= d2.H

    # Ví dụ 02.17, bảng bốn dòng
    def mot(N, q):
        g = 2 * N ** 2 / q
        return g, 4 * N ** 4 / q

    def hai(N, q):
        g = N * math.sqrt(2 / q)
        return g, 3 * g * N ** 2
    assert mot(4, 8) == (4, 128) and hai(4, 8) == (2, 96)
    assert mot(1000, 2e4) == (100, 2e8) and mot(1000, 2000) == (1000, 2e9)
    g2, H2 = hai(1000, 2e4)
    assert gan(g2, 10) and gan(H2, 3e7) and round(2e8 / H2, 1) == 6.7
    # tỷ số (2 sqrt 2 / 3) N / sqrt q
    ty_so = lambda N, q: (2 * math.sqrt(2) / 3) * N / math.sqrt(q)
    assert gan(ty_so(1000, 2e4), 2e8 / 3e7) and gan(ty_so(4, 8), 4 / 3)
    assert ty_so(4, 2 * 16) < 1
    # tỷ số > 1 khi và chỉ khi q < 8N^2/9
    for N in (4, 1000):
        for q in (2 * N, 8 * N ** 2 / 9 * 0.99, 8 * N ** 2 / 9 * 1.01, 2 * N ** 2):
            assert (ty_so(N, q) > 1) == (q < 8 * N ** 2 / 9)
    # C đủ: hai công việc 2N^2 + 4gN^2, một công việc 2N^2 + 4N^4/q
    C, d1, d2 = nm.do_hai_cong_viec(A4, B4, g=2)
    C, d0 = nm.do_mot_cong_viec(A4, B4)
    assert d1.C + d2.C == 160 == d0.C == 2 * 16 + 4 * 2 * 16
    C2, C1 = 2e6 + 4 * 10 * 1e6, 2e6 + 4e12 / 2e4
    assert (C2, C1) == (4.2e7, 2.02e8) and round(C1 / C2, 1) == 4.8
    # Mệnh đề 02.41(c): 3 g N^2 = 3 sqrt 2 N^3 / sqrt q với q = 2N^2/g^2
    for N, g in ((4, 2), (12, 3), (1000, 10)):
        q = 2 * N ** 2 / g ** 2
        assert gan(3 * g * N ** 2, 3 * math.sqrt(2) * N ** 3 / math.sqrt(q))
    # Câu hỏi tự kiểm tra 1 và 3
    assert hai(1000, 2e4)[0] == mot(1000, 2e4)[0] / 10
    rho_min = 2 * 100 ** 2 / 400
    assert rho_min == 50 and rho_min * 2 * 100 ** 2 == 10 ** 6
    # Câu hỏi ôn cuối chương 4: N = 100, q = 200 = 2N
    assert 2 * 100 ** 3 == 2 * 10 ** 6 and gan(hai(100, 200)[1], 3e5)

    # N = 12 (bài thực hành ba thuật toán): mô phỏng đủ
    A12, B12 = ma_tran_ngau_nhien(12, rng), ma_tran_ngau_nhien(12, rng)
    dung12 = nm.nhan_truc_tiep(A12, B12)
    C, bd = nm.do_mot_cong_viec(A12, B12)
    assert C == dung12 and (bd.H, bd.q) == (3456, 24)
    C, bd = nm.do_theo_nhom(A12, B12, g=3)
    assert C == dung12 and (bd.H, bd.q, bd.so_reducer) == (864, 96, 9)
    assert bd.ty_le_nhan_ban(2 * 144) == 3
    C, d1, d2 = nm.do_hai_cong_viec(A12, B12, g=3)
    assert C == dung12 and (d1.H, d2.H, d1.q, d1.so_reducer) == (864, 432, 32, 27)
    assert 2 * 144 / 32 == 9 and 9 * 2 * 144 == 2592     # một công việc ở q = 32
    bao("Mục 7: N = 4, g = 2: H = 64, q = 16; hai công việc 64 + 32 = 96, q = 8; "
        "Ví dụ 02.16: 16 + 8 = 24, q = 2; Ví dụ 02.17: 128 / 96, 2e9, 2e8 / 3e7; "
        "C = 160 / 160, 4.2e7 / 2.02e8 (4.8 lần); N = 12: 3456, 864, 864 + 432")


# ---------------------------------------------------------------------------
# Tình huống áp dụng và phép kiểm ngẫu nhiên
# ---------------------------------------------------------------------------

def kiem_tinh_huong():
    # Tình huống 02.1
    dong = [(1, ("a.vn", 40)), (2, ("b.vn", 25)), (3, ("a.vn", 15)), (4, ("c.vn", 0))]
    map_may_chu = lambda k, x: [x]
    Y, bd = cong_viec_co_bo_dem(dong, map_may_chu, reduce_cong, 2, 2)
    assert sorted(Y) == [("a.vn", 55), ("b.vn", 25), ("c.vn", 0)] and bd.H == 4
    Y, bd = cong_viec_co_bo_dem(None, map_may_chu, reduce_cong, 2, 2,
                                combine_fn=reduce_cong,
                                cac_phan=[[dong[0], dong[2]], [dong[1], dong[3]]])
    assert bd.H == 3 and sum(s for _, s in Y) == 80
    # Tình huống 02.2
    assert round(1e7 / 15 / 1e5) == 7 and round(1e7 / 15, -4) == 670_000
    bao("Tình huống: 55, 25, 0, H = 4 -> 3; 6.7e5 lần")


def kiem_ngau_nhien(so_lan=200):
    """So kết quả mô phỏng với cách tính trực tiếp trên dữ liệu ngẫu nhiên."""
    rng = random.Random(2026)
    tu = ["mèo", "chó", "chim", "cá", "gà"]
    for _ in range(so_lan):
        X = [(i, " ".join(rng.choice(tu) for _ in range(rng.randint(0, 8))))
             for i in range(rng.randint(0, 6))]
        m, r = rng.randint(1, 4), rng.randint(1, 3)
        dung = Counter(w for _, d in X for w in d.split())
        for combine in (None, reduce_cong):
            Y, bd = cong_viec_co_bo_dem(X, map_dem_tu, reduce_cong, m, r,
                                        combine_fn=combine, kich_thuoc=so_tu)
            assert dict(Y) == dict(dung) and len(Y) == len(dung)
            # Mệnh đề 02.15 và 02.22(a)
            tong_tu = sum(dung.values())
            assert bd.I == tong_tu and bd.so_cap_map == tong_tu
            if combine is None:
                assert bd.H == tong_tu
            else:
                cac_phan = mr.chia_dau_vao(X, m)
                assert bd.H == sum(len({w for _, d in X_j for w in d.split()})
                                   for X_j in cac_phan)
        N = rng.choice([2, 4, 6])
        A, B = ma_tran_ngau_nhien(N, rng), ma_tran_ngau_nhien(N, rng)
        dung = nm.nhan_truc_tiep(A, B)
        g = rng.choice([d for d in range(1, N + 1) if N % d == 0])
        assert nm.nhan_ma_tran_theo_nhom(A, B, g, m, r) == dung
        assert nm.nhan_ma_tran_hai_cong_viec(A, B, g, m, r) == dung
        v = [rng.randint(-2, 4) for _ in range(N)]
        y = [sum(a * b for a, b in zip(hang, v)) for hang in A]
        assert mv.nhan_ma_tran_vec_to(mv.ban_ghi_theo_hang(A), v, m, r) == y
        assert mv.nhan_theo_dai(mv.ban_ghi_theo_hang(A), v, g, m, r) == y
    bao(f"Ngẫu nhiên: {so_lan} lần, đếm từ có và không Combine, ba thuật toán nhân "
        "ma trận, nhân ma trận–véc-tơ theo hàng và theo dải đều khớp")


if __name__ == "__main__":
    duong_dan = THU_MUC.parent / "lecture-note.md"
    if "--ghi-chu" in sys.argv:
        duong_dan = Path(sys.argv[sys.argv.index("--ghi-chu") + 1])
    kiem_trung_ghi_chu(duong_dan)
    kiem_muc_1()
    kiem_muc_2()
    kiem_muc_3()
    kiem_muc_4()
    kiem_muc_5()
    kiem_muc_6()
    kiem_muc_7()
    kiem_tinh_huong()
    kiem_ngau_nhien()
    print("Mọi phép kiểm của Bài 02 đều đạt.")
