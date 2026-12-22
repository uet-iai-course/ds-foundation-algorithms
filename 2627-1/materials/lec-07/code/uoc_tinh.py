# -*- coding: utf-8 -*-
"""Ước tính chi phí và bộ nhớ theo mô hình đếm của ghi chú (Mục 1, 3, 4, 5, 6).

Một phép tính là một phép nhân cộng trên một tọa độ hoặc một lần tra bảng và
cộng; số thực của kho là số 4 byte; 1 TB = 10^12 byte, 1 GB = 10^9 byte.
Mọi hàm trả số thực (hoặc số nguyên khi phép tính chỉ có nhân, cộng số
nguyên); phép làm tròn để so với ghi chú nằm ở check_practice.py.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math

KHO_MO_DAU = {"N": 10 ** 10, "D": 3072, "toc_do": 10 ** 12, "ngan_sach_s": 0.01, "bo_nho": 6 * 10 ** 12}


def quet_day_du(N, D, toc_do):
    """Mục 1: (số phép nhân cộng N*D, số giây, số byte 4*N*D của kho)."""
    return N * D, N * D / toc_do, 4 * N * D


def so_vec_to_do_duoc(toc_do, ngan_sach_s, D):
    """Ví dụ 07.3: n_c <= toc_do * ngan_sach / D."""
    return toc_do * ngan_sach_s / D


def byte_moi_vec_to(bo_nho, N):
    """Ví dụ 07.4: S / N."""
    return bo_nho / N


def bo_nho_do_thi(N, D, s_id, g):
    """Định nghĩa 07.5: N * (4D + s_id * g) byte."""
    return N * (4 * D + s_id * g)


def rho(m_L):
    """Mệnh đề 07.15: rho = exp(-1/m_L)."""
    return math.exp(-1 / m_L)


def so_diem_tang(N, m_L, h):
    """Mệnh đề 07.15 (b): số điểm kỳ vọng của Y_h là N * rho^h."""
    return N * rho(m_L) ** h


def ky_vong_tang(m_L):
    """Mệnh đề 07.15 (c): E[l] = rho / (1 - rho)."""
    r = rho(m_L)
    return r / (1 - r)


def bo_nho_hnsw(N, D, M_max, M_max0, m_L, s_id):
    """Mệnh đề 07.18: (B, byte liên kết s_id*B mỗi điểm, byte mỗi điểm, tổng byte)."""
    B = M_max0 + M_max * ky_vong_tang(m_L)
    moi_diem = 4 * D + s_id * B
    return B, s_id * B, moi_diem, N * moi_diem


def pq(N, D, m, k_sao):
    """Mệnh đề 07.24 (b), 07.28 (b): (byte mỗi mã, byte kho mã, số thực của bộ mã con,
    phép nhân cộng lập bảng, số ô bảng, số lần tra khi quét)."""
    byte_ma = m * math.ceil(math.log2(k_sao)) / 8
    return byte_ma, N * byte_ma, k_sao * D, k_sao * D, m * k_sao, m * N


def ivf_pq(N, D, k_c, nprobe, m, k_sao, s_id, toc_do):
    """Mệnh đề 07.33 (b) với danh sách cân bằng; trả dict các thành phần chi phí và bộ nhớ."""
    n_c = nprobe * N / k_c
    chon = k_c * D
    lap = nprobe * k_sao * D
    tra = m * n_c
    tong = chon + lap + tra
    byte_ma = m * math.ceil(math.log2(k_sao)) / 8
    return {"n_c": n_c, "chon": chon, "lap_bang": lap, "tra": tra, "tong": tong,
            "giay": tong / toc_do, "byte_danh_sach": (byte_ma + s_id) * N,
            "byte_tam_tho": 4 * k_c * D}


def bang_chon_chi_muc(N=10 ** 10, D=3072, toc_do=10 ** 12, b_lsh=None):
    """Bảng của Mục 6: (phương pháp, số giây mỗi truy vấn hoặc None, byte mỗi véc-tơ)."""
    _, giay_quet, _ = quet_day_du(N, D, toc_do)
    _, _, moi_diem_hnsw, _ = bo_nho_hnsw(N, D, 16, 32, 1 / math.log(16), 8)
    byte_pq, _, _, lap, _, tra = pq(N, D, 512, 256)
    ivf = ivf_pq(N, D, 10 ** 5, 64, 512, 256, 8, toc_do)
    hang = [("Quét đầy đủ", giay_quet, 4 * D),
            ("Đồ thị phân tầng", None, moi_diem_hnsw),
            ("Quét mã PQ", (lap + tra) / toc_do, byte_pq),
            ("Tệp đảo trên phần dư", ivf["giay"], ivf["byte_danh_sach"] / N)]
    if b_lsh is not None:
        hang.insert(1, ("Băm nhạy cảm cục bộ", None, 4 * D + 8 * b_lsh))
    return hang


if __name__ == "__main__":
    N, D, toc_do = KHO_MO_DAU["N"], KHO_MO_DAU["D"], KHO_MO_DAU["toc_do"]
    phep, giay, byte = quet_day_du(N, D, toc_do)
    print(f"Mục 1: quét đầy đủ {phep:.4g} phép nhân cộng, {giay:.4g} s, {byte / 1e12:.5g} TB")
    print(f"Ví dụ 07.3: n_c <= {so_vec_to_do_duoc(toc_do, 0.01, D):.4g}; "
          f"Ví dụ 07.4: {byte_moi_vec_to(6e12, N):.4g} byte mỗi véc-tơ, nén {4 * D / 600:.4g} lần")
    m_L = 1 / math.log(16)
    print("Ví dụ 07.10: N rho^h =", {h: f"{so_diem_tang(N, m_L, h):.4g}" for h in (1, 2, 3, 8, 9)},
          f"; log_16 N = {math.log(N, 16):.4g}; E[l] = {ky_vong_tang(m_L):.4g}")
    B, lk, moi, tong = bo_nho_hnsw(N, D, 16, 32, m_L, 8)
    print(f"Ví dụ 07.12: B = {B:.4f}, {lk:.4g} byte liên kết, {moi:.6g} byte mỗi điểm, {tong / 1e12:.4g} TB")
    print("Ví dụ 07.15, 07.18:", [f"{v:.6g}" for v in pq(N, D, 512, 256)])
    print("Ví dụ 07.22:", {k: f"{v:.4g}" for k, v in ivf_pq(N, D, 10 ** 5, 64, 512, 256, 8, toc_do).items()})
    print("Mục 6:", [(ten, None if g is None else f"{g:.4g} s", f"{b:.6g} B") for ten, g, b in bang_chon_chi_muc()])
