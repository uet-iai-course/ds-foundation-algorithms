# -*- coding: utf-8 -*-
"""Lượng tử hóa véc-tơ, lượng tử hóa tích và quét mã bằng bảng tra (Mục 4 của ghi chú).

Các hàm binh_phuong, ma_hoa_pq (MÃ-HÓA-PQ), lap_bang_tra (LẬP-BẢNG-TRA),
cham_ma (CHẤM-MÃ) và quet_ma_pq (QUÉT-MÃ-PQ, Thuật toán 07.27) chép nguyên
văn từ khối mã của Mục 4.4. Các hàm còn lại là phần thêm của gói: mã lượng tử hóa
véc-tơ (Định nghĩa 07.21), điểm tái dựng (Định nghĩa 07.23), cỡ mã (Mệnh đề 07.24),
vết chấm mã (Ví dụ 07.17), bản có bộ đếm (Mệnh đề 07.28 (b)) và k-means nhỏ
theo hai điều kiện Lloyd (Nhận xét 07.22).

bo_ma[j] là danh sách k* tâm con của đoạn j; khoảng cách trong mã là bình
phương khoảng cách Euclid. Chỉ số đoạn và chỉ số tâm đếm từ 0.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math

import bo_dem as _bd
import quet_day_du as _qd
from quet_day_du import giu_k_nho_nhat


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.4), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def binh_phuong(a, b):
    """Bình phương khoảng cách Euclid giữa hai véc-tơ cùng số chiều."""
    return sum((u - v) ** 2 for u, v in zip(a, b))


def ma_hoa_pq(y, bo_ma):
    """MÃ-HÓA-PQ: mỗi đoạn lấy chỉ số tâm con gần nhất (chỉ số nhỏ khi hòa)."""
    s = len(y) // len(bo_ma)                         # số chiều mỗi đoạn
    return tuple(min(range(len(C)), key=lambda i: (binh_phuong(y[j * s:(j + 1) * s], C[i]), i))
                 for j, C in enumerate(bo_ma))


def lap_bang_tra(q, bo_ma):
    """LẬP-BẢNG-TRA: T[j][i] = bình phương khoảng cách từ đoạn j của q tới tâm con i."""
    s = len(q) // len(bo_ma)
    return [[binh_phuong(q[j * s:(j + 1) * s], c) for c in C] for j, C in enumerate(bo_ma)]


def cham_ma(T, ma):
    """CHẤM-MÃ: tổng m ô của bảng tra, mỗi đoạn một ô."""
    return sum(T[j][i] for j, i in enumerate(ma))


def quet_ma_pq(q, cac_ma, bo_ma, K):
    """QUÉT-MÃ-PQ: K cặp (khoảng cách bất đối xứng bình phương, chỉ số) nhỏ nhất."""
    T = lap_bang_tra(q, bo_ma)                       # lập bảng
    H = []
    for t, ma in enumerate(cac_ma):
        giu_k_nho_nhat(H, t, cham_ma(T, ma), K)      # chấm mã, giữ
    return sorted((-a, -b) for a, b in H)            # sắp kết quả


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def ma_vq(y, tam):
    """Mã lượng tử hóa véc-tơ của y theo bộ mã tam (Định nghĩa 07.21): MÃ-HÓA-PQ với một đoạn."""
    return ma_hoa_pq(y, [tam])[0]


def tai_dung(ma, bo_ma):
    """Điểm tái dựng (c_{1,i_1} | ... | c_{m,i_m}) của mã (Định nghĩa 07.23)."""
    return tuple(x for j, i in enumerate(ma) for x in bo_ma[j][i])


def so_bit_ma(m, k_sao):
    """Mệnh đề 07.24 (b): m * ceil(log2 k*) bit."""
    return m * math.ceil(math.log2(k_sao))


def vet_quet_ma_pq(q, cac_ma, bo_ma):
    """Bảng của Ví dụ 07.17: mỗi mã một dòng (t, mã, các ô tra, tổng); t đếm từ 1."""
    T = lap_bang_tra(q, bo_ma)
    return [(t + 1, ma, [T[j][i] for j, i in enumerate(ma)], cham_ma(T, ma))
            for t, ma in enumerate(cac_ma)]


def quet_ma_pq_co_dem(q, cac_ma, bo_ma, K):
    """Chạy quet_ma_pq của ghi chú với bộ đếm; trả (kết quả, bộ đếm).

    "phép nhân cộng (lập bảng)": mỗi lời gọi binh_phuong khi lập bảng tính
    len(a) phép nhân cộng; "phép tra": mỗi ô bảng tra được đọc; "heap: ...":
    thao tác trên H.
    """
    dem = _bd.BoDem()
    import pq as md
    binh_phuong_goc, lap_bang_tra_goc = md.binh_phuong, md.lap_bang_tra

    def binh_phuong_dem(a, b):
        dem["phép nhân cộng (lập bảng)"] += len(a)
        return binh_phuong_goc(a, b)

    def lap_bang_tra_dem(q_, bo_ma_):
        with _bd.va(md, binh_phuong=binh_phuong_dem):
            return _bd.BangDem(lap_bang_tra_goc(q_, bo_ma_), dem)

    with _bd.va(md, lap_bang_tra=lap_bang_tra_dem), _bd.va(_qd, heapq=_bd.HeapqDem(dem)):
        ket_qua = md.quet_ma_pq(q, cac_ma, bo_ma, K)
    return ket_qua, dem


def kmeans_nho(diem, tam, so_vong=100):
    """k-means (thuật toán Lloyd) từ bộ tâm ban đầu tam, tới khi phép gán không đổi.

    Mỗi vòng: gán mỗi điểm cho tâm gần nhất (ma_vq), rồi thay mỗi tâm bằng
    trung bình các điểm được gán cho nó (tâm không có điểm giữ nguyên).
    Trả (bộ tâm, danh sách mã của các điểm, số vòng đã chạy).
    """
    tam = [tuple(c) for c in tam]
    gan = None
    for vong in range(1, so_vong + 1):
        gan_moi = [ma_vq(y, tam) for y in diem]
        if gan_moi == gan:
            return tam, gan, vong
        gan = gan_moi
        for i in range(len(tam)):
            nhom = [y for y, g in zip(diem, gan) if g == i]
            if nhom:
                tam[i] = tuple(sum(cot) / len(nhom) for cot in zip(*nhom))
    return tam, gan, so_vong


if __name__ == "__main__":
    from du_lieu import ba_tam_mat_phang, hai_doan

    tam, x = ba_tam_mat_phang()
    print("Ví dụ 07.13: bình phương khoảng cách", [round(binh_phuong(x, c), 4) for c in tam],
          "; mã", ma_vq(x, tam))
    bo_ma, x, q, cac_ma = hai_doan()
    ma = ma_hoa_pq(x, bo_ma)
    print("Ví dụ 07.14: mã", ma, "; tái dựng", tai_dung(ma, bo_ma),
          "; sai số bình phương", round(binh_phuong(x, tai_dung(ma, bo_ma)), 4))
    T = lap_bang_tra(q, bo_ma)
    print("Ví dụ 07.16: T =", [[round(v, 4) for v in hang] for hang in T],
          "; ADC =", round(math.sqrt(cham_ma(T, ma)), 4), "; khoảng cách đúng =", round(math.dist(q, x), 4))
    for t, m_, o, tong in vet_quet_ma_pq(q, cac_ma, bo_ma):
        print(f"  Ví dụ 07.17: y{t} mã {m_}: {' + '.join(str(round(v, 4)) for v in o)} = {round(tong, 4)}")
    ket_qua, dem = quet_ma_pq_co_dem(q, cac_ma, bo_ma, 2)
    print("  kết quả", [(round(d, 4), f"y{t + 1}") for d, t in ket_qua], "|", dem)
