# -*- coding: utf-8 -*-
"""Tệp đảo trên phần dư (Mục 5 của ghi chú).

Các hàm chon_danh_sach (CHỌN-DANH-SÁCH) và tim_ivf_pq (TÌM-IVF-PQ,
Thuật toán 07.32) chép nguyên văn từ khối mã của Mục 5.3; chúng gọi
binh_phuong, lap_bang_tra, cham_ma của pq.py và giu_k_nho_nhat của
quet_day_du.py. Các hàm còn lại là phần thêm của gói: gán điểm vào danh sách
đảo và mã hóa phần dư (Định nghĩa 07.30, Mệnh đề 07.31), vết chấm từng danh
sách (Ví dụ 07.21) và bản có bộ đếm (Mệnh đề 07.33 (b)).

tam là danh sách tâm thô; danh_sach[i] là danh sách cặp (mã định danh, mã PQ
của phần dư e(y) = y - mu_i) của danh sách đảo L_i.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import bo_dem as _bd
import quet_day_du as _qd
from pq import binh_phuong, cham_ma, lap_bang_tra, ma_hoa_pq, ma_vq
from quet_day_du import giu_k_nho_nhat


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 5.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def chon_danh_sach(q, tam, nprobe):
    """CHỌN-DANH-SÁCH: chỉ số của nprobe tâm thô gần q nhất, gần trước."""
    H = []
    for i, mu in enumerate(tam):
        giu_k_nho_nhat(H, i, binh_phuong(q, mu), nprobe)
    return [-b for a, b in sorted(H, reverse=True)]


def tim_ivf_pq(q, K, nprobe, tam, danh_sach, bo_ma):
    """TÌM-IVF-PQ: K cặp (khoảng cách bình phương ước lượng, mã định danh) nhỏ nhất."""
    H = []
    for i in chon_danh_sach(q, tam, nprobe):         # chọn danh sách
        q_du = [a - b for a, b in zip(q, tam[i])]    # dời truy vấn
        T = lap_bang_tra(q_du, bo_ma)                # lập bảng
        for t, ma in danh_sach[i]:
            giu_k_nho_nhat(H, t, cham_ma(T, ma), K)  # chấm mã, giữ
    return sorted((-a, -b) for a, b in H)            # sắp kết quả


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def hieu(a, b):
    """Hiệu hai véc-tơ a - b."""
    return tuple(x - y for x, y in zip(a, b))


def gan_danh_sach(Y, tam):
    """Định nghĩa 07.30: L_i gồm các chỉ số t có mã lượng tử hóa véc-tơ của Y[t] theo bộ mã thô bằng i."""
    L = [[] for _ in tam]
    for t, y in enumerate(Y):
        L[ma_vq(y, tam)].append(t)
    return L


def lap_tep_dao(Y, tam, bo_ma, goc=1):
    """Tệp đảo trên phần dư: danh_sach[i] gồm (t + goc, MÃ-HÓA-PQ(y_t - mu_i)) với y_t thuộc L_i.

    goc = 1 cho mã định danh đếm từ 1 như ghi chú (y_1, ..., y_N).
    """
    danh_sach = [[] for _ in tam]
    for i, cac_t in enumerate(gan_danh_sach(Y, tam)):
        for t in cac_t:
            danh_sach[i].append((t + goc, ma_hoa_pq(hieu(Y[t], tam[i]), bo_ma)))
    return danh_sach


def vet_tim_ivf_pq(q, nprobe, tam, danh_sach, bo_ma):
    """Vết của Ví dụ 07.21: mỗi danh sách mở một dòng (i, truy vấn dư, [(t, giá trị chấm)])."""
    vet = []
    for i in chon_danh_sach(q, tam, nprobe):
        q_du = [a - b for a, b in zip(q, tam[i])]
        T = lap_bang_tra(q_du, bo_ma)
        vet.append((i, tuple(q_du), [(t, cham_ma(T, ma)) for t, ma in danh_sach[i]]))
    return vet


def tim_ivf_pq_co_dem(q, K, nprobe, tam, danh_sach, bo_ma):
    """Chạy tim_ivf_pq của ghi chú với bộ đếm; trả (kết quả, bộ đếm).

    "khoảng cách tới tâm thô": lời gọi binh_phuong trong CHỌN-DANH-SÁCH;
    "lập bảng": số bảng tra được lập; "chấm mã": số mã được chấm;
    "phép tra": số ô bảng tra được đọc.
    """
    dem = _bd.BoDem()
    import ivf_pq as md
    bp_goc, lbt_goc, cm_goc = md.binh_phuong, md.lap_bang_tra, md.cham_ma

    def binh_phuong_dem(a, b):
        dem["khoảng cách tới tâm thô"] += 1
        return bp_goc(a, b)

    def lap_bang_tra_dem(q_, bo_ma_):
        dem["lập bảng"] += 1
        return _bd.BangDem(lbt_goc(q_, bo_ma_), dem)

    def cham_ma_dem(T, ma):
        dem["chấm mã"] += 1
        return cm_goc(T, ma)

    with _bd.va(md, binh_phuong=binh_phuong_dem, lap_bang_tra=lap_bang_tra_dem, cham_ma=cham_ma_dem), \
            _bd.va(_qd, heapq=_bd.HeapqDem(dem)):
        ket_qua = md.tim_ivf_pq(q, K, nprobe, tam, danh_sach, bo_ma)
    return ket_qua, dem


if __name__ == "__main__":
    from du_lieu import muoi_sau_diem

    tam, Y, q = muoi_sau_diem()
    print("Ví dụ 07.19: danh sách đảo", [[f"y{t + 1}" for t in L] for L in gan_danh_sach(Y, tam)])
    print("  bình phương khoảng cách từ q tới bốn tâm:", [binh_phuong(q, mu) for mu in tam])
    du = [hieu(y, tam[ma_vq(y, tam)]) for y in Y]
    bo_ma = [du]                                     # bộ mã một đoạn chứa đúng 16 phần dư
    danh_sach = lap_tep_dao(Y, tam, bo_ma)
    for nprobe, K in [(1, 3), (2, 3), (1, 4), (2, 6), (3, 6), (4, 3)]:
        ket_qua, dem = tim_ivf_pq_co_dem(q, K, nprobe, tam, danh_sach, bo_ma)
        print(f"nprobe = {nprobe}, K = {K}:", [(f"y{t}", round(d, 4)) for d, t in ket_qua], "|", dem)
    for i, q_du, diem in vet_tim_ivf_pq(q, 2, tam, danh_sach, bo_ma):
        print(f"  Ví dụ 07.21: L{i}, truy vấn dư {q_du}:", [(f"y{t}", round(d, 4)) for t, d in diem])
