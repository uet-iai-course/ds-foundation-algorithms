# -*- coding: utf-8 -*-
"""Đồ thị lân cận, đi tham lam và tìm kiếm chùm (Mục 2 của ghi chú).

Hàm tim_tren_tang (TÌM-TRÊN-TẦNG, Thuật toán 07.8) chép nguyên văn từ khối
mã của Mục 2.3; nó gọi giu_k_nho_nhat của quet_day_du.py. Các hàm còn lại là
phần thêm của gói: đi tham lam của Ví dụ 07.5 và Mệnh đề 07.7, kiểm cực tiểu
cục bộ (Định nghĩa 07.6), vết từng lượt (Ví dụ 07.6, 07.7), bản có bộ đếm
(Mệnh đề 07.9 (c)) và đồ thị ngẫu nhiên để kiểm Mệnh đề 07.9, Hệ quả 07.10.

Đỉnh là số nguyên; kc(q, v) trả khoảng cách từ q tới đỉnh v.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import heapq

import bo_dem as _bd
import quet_day_du as _qd
from quet_day_du import giu_k_nho_nhat, goc_heap


# ---------------------------------------------------------------------------
# Hàm của ghi chú (Mục 2.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def tim_tren_tang(q, ep, ef, G, kc):
    """TÌM-TRÊN-TẦNG: tìm kiếm chùm bề rộng ef trên đồ thị G từ danh sách điểm vào ep.

    G[v] là danh sách láng giềng của đỉnh v; kc(q, v) là khoảng cách từ q tới v.
    Trả W: các cặp (khoảng cách, đỉnh) sắp tăng dần.
    """
    V = set(ep)                                      # tập đã đo
    C = [(kc(q, v), v) for v in ep]                  # ứng viên: heap nhỏ nhất
    heapq.heapify(C)
    W = []                                           # kết quả: heap cực đại
    for dv, v in C:
        giu_k_nho_nhat(W, v, dv, ef)
    while C:
        dg, g = heapq.heappop(C)                     # lấy ứng viên
        if (-W[0][0], -W[0][1]) < (dg, g):           # kiểm dừng: f đứng trước g
            break
        for y in G[g]:                               # mở rộng
            if y not in V:
                V.add(y)
                dy = kc(q, y)
                if giu_k_nho_nhat(W, y, dy, ef):
                    heapq.heappush(C, (dy, y))
    return sorted((-a, -b) for a, b in W)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def di_tham_lam(q, v, G, kc):
    """Đi tham lam của Ví dụ 07.5 từ đỉnh v.

    Mỗi bước đo mọi láng giềng chưa đo của đỉnh đang đứng, chuyển tới láng
    giềng đứng đầu theo (khoảng cách, đỉnh) nếu nó đứng trước đỉnh đang đứng.
    Trả (đỉnh dừng, đường đi, tập đỉnh đã đo); số lần chuyển là len(đường đi) - 1.
    """
    da_do = {v: kc(q, v)}
    duong_di = [v]
    while True:
        for u in G[v]:
            if u not in da_do:
                da_do[u] = kc(q, u)
        tot_nhat = min(((da_do[u], u) for u in G[v]), default=None)
        if tot_nhat is None or not tot_nhat < (da_do[v], v):
            return v, duong_di, set(da_do)
        v = tot_nhat[1]
        duong_di.append(v)


def la_cuc_tieu_cuc_bo(q, v, G, kc):
    """Định nghĩa 07.6: không láng giềng u nào của v có (kc(q, u), u) đứng trước (kc(q, v), v)."""
    return all(not (kc(q, u), u) < (kc(q, v), v) for u in G[v])


def vet_tim_tren_tang(q, ep, ef, G, kc):
    """Chạy TÌM-TRÊN-TẦNG và ghi vết từng lượt; cùng thứ tự thao tác với tim_tren_tang.

    Trả (W, V, vet). Mỗi phần tử của vet là dict:
      g, f: cặp (khoảng cách, đỉnh) của ứng viên lấy ra và của gốc W lúc kiểm dừng;
      dung: True nếu lượt dừng ở bước kiểm dừng;
      moi: các bộ (y, dy, giữ, đỉnh bị thay hoặc None) theo thứ tự đo;
      C, W: các đỉnh của C và W sau lượt, sắp tăng dần.
    """
    V = set(ep)
    C = [(kc(q, v), v) for v in ep]
    heapq.heapify(C)
    W = []
    for dv, v in C:
        giu_k_nho_nhat(W, v, dv, ef)
    vet = []
    while C:
        dg, g = heapq.heappop(C)
        f = goc_heap(W)
        dong = {"g": (dg, g), "f": f, "dung": f < (dg, g), "moi": []}
        if dong["dung"]:
            vet.append(dong)
            break
        for y in G[g]:
            if y not in V:
                V.add(y)
                dy = kc(q, y)
                day = len(W) == ef
                goc_cu = goc_heap(W)
                giu = giu_k_nho_nhat(W, y, dy, ef)
                if giu:
                    heapq.heappush(C, (dy, y))
                dong["moi"].append((y, dy, giu, goc_cu[1] if giu and day else None))
        dong["C"] = [v for _, v in sorted(C)]
        dong["W"] = [v for _, v in sorted((-a, -b) for a, b in W)]
        vet.append(dong)
    return sorted((-a, -b) for a, b in W), V, vet


def tim_tren_tang_co_dem(q, ep, ef, G, kc):
    """Chạy tim_tren_tang của ghi chú với kc và heapq có bộ đếm; trả (W, bộ đếm)."""
    dem = _bd.BoDem()
    import do_thi as md
    hq = _bd.HeapqDem(dem)
    with _bd.va(md, heapq=hq), _bd.va(_qd, heapq=hq):
        W = md.tim_tren_tang(q, ep, ef, G, _bd.kc_dem(kc, dem))
    return W, dem


def do_thi_ngau_nhien(n, p, rng):
    """Đồ thị vô hướng n đỉnh, mỗi cạnh có mặt với xác suất p; danh sách kề theo thứ tự ngẫu nhiên."""
    G = {v: [] for v in range(n)}
    for a in range(n):
        for b in range(a + 1, n):
            if rng.random() < p:
                G[a].append(b)
                G[b].append(a)
    for v in G:
        rng.shuffle(G[v])
    return G


if __name__ == "__main__":
    from du_lieu import TEN_BAY_DINH, do_thi_bay_dinh

    G7, d7 = do_thi_bay_dinh()
    kc = lambda q, v: d7[v]
    ten = lambda v: TEN_BAY_DINH[v]
    dung, duong_di, da_do = di_tham_lam(None, 0, G7, kc)
    print(f"Ví dụ 07.5: đi tham lam theo đường {' -> '.join(map(ten, duong_di))}, "
          f"dừng ở {ten(dung)}:{d7[dung]} sau {len(da_do)} phép đo")
    for ef in (1, 2, 3):
        W, V, vet = vet_tim_tren_tang(None, [0], ef, G7, kc)
        print(f"Tìm kiếm chùm ef = {ef}: W = {[f'{ten(v)}:{d}' for d, v in W]}, |V| = {len(V)}")
        for luot, dong in enumerate(vet, 1):
            g, f = dong["g"], dong["f"]
            if dong["dung"]:
                print(f"  lượt {luot}: g = {ten(g[1])}:{g[0]}, f = {ten(f[1])}:{f[0]}; dừng")
                continue
            moi = ", ".join(f"{ten(y)}:{dy}" + (f" thay {ten(bi)}" if bi is not None else "")
                            + ("" if giu else " (không giữ)") for y, dy, giu, bi in dong["moi"])
            print(f"  lượt {luot}: g = {ten(g[1])}:{g[0]}, f = {ten(f[1])}:{f[0]}; "
                  f"mới đo: {moi or 'không có'}; C = {''.join(map(ten, dong['C'])) or 'rỗng'}; "
                  f"W = {''.join(map(ten, dong['W']))}")
