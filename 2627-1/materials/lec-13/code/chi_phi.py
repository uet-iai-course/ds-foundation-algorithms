# -*- coding: utf-8 -*-
"""Công thức chi phí của ghi chú Bài 13: số lần truyền b và số lần định vị S.

Mỗi hàm trả (b, S) hoặc (p, b, S); thoi_gian(b, S) = b*t_T + S*t_S (ms).
Số lượt tính bằng số nguyên (không dùng log thực) để tránh sai số làm tròn.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

T_S, T_T = 4.0, 0.1


def tran(a, b):
    """Trần của a/b với số nguyên dương."""
    return -(-a // b)


def thoi_gian(b, S, t_S=T_S, t_T=T_T):
    """Thời gian I/O b*t_T + S*t_S (ms)."""
    return round(b * t_T + S * t_S, 6)


def log_tran(K, x_tu, x_mau=1):
    """Số nguyên p nhỏ nhất với K^p >= x_tu / x_mau, tức ceil(log_K(x_tu/x_mau)) khi >= 0."""
    p = 0
    while K ** p * x_mau < x_tu:
        p += 1
    return p


def vong_lap_long(n_r, b_r, b_s):
    """Kết nối vòng lặp lồng, một khối bộ nhớ mỗi quan hệ (r ngoài)."""
    return n_r * b_s + b_r, n_r + b_r


def so_luot(b_r, M, b_b=1):
    """Số lượt trộn p = ceil(log_K(b_r/M)), K = floor(M/b_b) - 1 (Định lý 13.10, Mệnh đề 13.13)."""
    K = M // b_b - 1
    return log_tran(K, b_r, M)


def sap_xep(b_r, M, b_b=1):
    """Sắp xếp–trộn ngoài bộ nhớ, b_r > M: trả (p, b, S); không tính ghi kết quả cuối."""
    p = so_luot(b_r, M, b_b)
    b = b_r * (2 * p + 1)
    S = 2 * tran(b_r, M) + tran(b_r, b_b) * (2 * p - 1)
    return p, b, S


def theo_khoi(b_r, b_s, M):
    """Kết nối vòng lặp lồng theo khối, r ngoài, M - 2 khối cho r (Mệnh đề 13.22)."""
    so_nhom = tran(b_r, M - 2)                   # ℓ
    return so_nhom * b_s + b_r, 2 * so_nhom


def dung_chi_muc(b_r, n_r, c_s, t_S=T_S, t_T=T_T):
    """Thời gian kết nối dùng chỉ mục: b_r(t_T + t_S) + n_r c_s (Mệnh đề 13.26), ms."""
    return round(b_r * (t_T + t_S) + n_r * c_s, 6)


def tron_da_sap(b_r, b_s, b_b=1):
    """Kết nối trộn trên hai quan hệ đã sắp (Mệnh đề 13.28)."""
    return b_r + b_s, tran(b_r, b_b) + tran(b_s, b_b)


def tron_chua_sap(b_r, b_s, M):
    """Kết nối trộn khi cả hai chưa sắp, b_b = 1: sắp từng quan hệ, ghi bản đã sắp, rồi trộn."""
    b, S = tron_da_sap(b_r, b_s)
    for x in (b_r, b_s):
        _, b_x, S_x = sap_xep(x, M)
        b += b_x + x                             # sắp, rồi ghi bản đã sắp
        S += S_x + x                             # ghi bản đã sắp, b_b = 1
    return b, S


def bam(b_r, b_s, n_h, b_b, khoi_chua_day=True):
    """Kết nối băm không phân hoạch đệ quy (Mệnh đề 13.32).

    khoi_chua_day=True: cận trên (b), (c), tính cả khối và lô ghi chưa đầy.
    khoi_chua_day=False: kết luận (d), mọi phân hoạch gồm khối đầy, số khối chia hết cho b_b.
    """
    them = 2 * n_h if khoi_chua_day else 0
    b = 3 * (b_r + b_s) + 2 * them
    S = 2 * (tran(b_r, b_b) + tran(b_s, b_b)) + 2 * n_h + them
    return b, S


def bam_dem_lo(cac_r_i, cac_s_i, b_r, b_s, b_b):
    """Số lần định vị đếm theo từng phân hoạch: đọc r, s theo lô; ghi mỗi phân hoạch
    theo lô b_b khối; dựng, dò mỗi phân hoạch một lần định vị."""
    ghi = sum(tran(x, b_b) for x in cac_r_i) + sum(tran(x, b_b) for x in cac_s_i)
    return tran(b_r, b_b) + tran(b_s, b_b) + ghi + len(cac_r_i) + len(cac_s_i)


def bam_de_quy(b_r, b_s, M, b_b=1):
    """Kết nối băm có phân hoạch đệ quy (Nhận xét 13.33): trả (số lượt, b, S).

    Bỏ khối chưa đầy và lần định vị của pha dựng, pha dò.
    """
    q = log_tran(M // b_b - 1, b_s, M)
    b = 2 * (b_r + b_s) * q + b_r + b_s
    S = 2 * (tran(b_r, b_b) + tran(b_s, b_b)) * q
    return q, b, S


def bam_lai(b_r, b_s, b_r0, b_s0):
    """Số lần truyền của kết nối băm lai, bỏ khối chưa đầy (Mệnh đề 13.35)."""
    return 3 * (b_r + b_s) - 2 * (b_r0 + b_s0)


def bam_lai_dinh_vi(b_r, b_s, b_r0, b_s0, n_h, b_b=1):
    """Số lần định vị của kết nối băm lai: đọc r, s; ghi mọi phân hoạch trừ phân hoạch 0;
    dựng và dò n_h - 1 cặp, mỗi phân hoạch một lần định vị."""
    return (tran(b_r, b_b) + tran(b_s, b_b) + tran(b_r - b_r0, b_b) + tran(b_s - b_s0, b_b)
            + 2 * (n_h - 1))
