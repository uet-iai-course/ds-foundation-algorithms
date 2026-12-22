# -*- coding: utf-8 -*-
"""Mô phỏng: tần suất trên nhiều lần rút ngẫu nhiên so với xác suất của ghi chú.

Mỗi hàm lặp lại một phép rút ngẫu nhiên (hoán vị, pháp tuyến, hướng và độ
dịch, tọa độ) và trả hai số: tần suất quan sát được và xác suất theo công thức
của ghi chú (Định lý 06.8, Định lý 06.30, Bổ đề 06.33 và Định lý 06.34,
Mệnh đề 06.24 với họ chọn tọa độ). Hạt giống cố định, nên kết quả lặp lại được.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import random

from ba_ho import chu_ky_dau, ho_chieu_co_dich, ho_chon_toa_do, xac_suat_chung_thung_mat_phang
from du_lieu import PHAN_TU, minhash
from ho_nhay_cam import d_hamming, goc, tao_ung_vien_theo_ho
from phan_dai import jaccard, phan_dai_va_xac_minh, xac_suat_thanh_ung_vien


def uoc_luong_P(S, T, b, r, so_lan, rng, phan_tu=PHAN_TU):
    """Tần suất (S, T) thành ứng viên khi n = b * r hàng chữ ký lập bằng hoán vị đều, độc lập.

    Trả (tần suất, P_{b,r}(s)).
    """
    thanh = 0
    for _ in range(so_lan):
        SIG = []
        for _ in range(b * r):
            pi = list(phan_tu)
            rng.shuffle(pi)
            SIG.append([minhash(S, pi), minhash(T, pi)])
        ung_vien, _, _ = phan_dai_va_xac_minh(SIG, [S, T], b, r, 1.0)
        thanh += (0, 1) in ung_vien
    return thanh / so_lan, float(xac_suat_thanh_ung_vien(jaccard(S, T), b, r))


def uoc_luong_cung_dau(x, y, so_lan, rng):
    """Tần suất cùng dấu với pháp tuyến có D tọa độ chuẩn tắc độc lập; trả (tần suất, 1 - theta/pi)."""
    cung = 0
    for _ in range(so_lan):
        v = [rng.gauss(0.0, 1.0) for _ in x]
        cung += chu_ky_dau(x, [v]) == chu_ky_dau(y, [v])
    return cung / so_lan, 1 - goc(x, y) / math.pi


def uoc_luong_chung_thung(rho, a, so_lan, rng):
    """Hai điểm cách nhau rho trong R^2, hàm rút từ họ chiếu có dịch; trả (tần suất, xác suất)."""
    x, y = (0.0, 0.0), (rho, 0.0)
    chung = 0
    for _ in range(so_lan):
        h = ho_chieu_co_dich(a, 2, rng)
        chung += h(x) == h(y)
    return chung / so_lan, xac_suat_chung_thung_mat_phang(rho, a)


def uoc_luong_chon_toa_do(x, y, r, b, so_lan, rng):
    """Tần suất (x, y) thành ứng viên của TẠO-ỨNG-VIÊN-THEO-HỌ với họ chọn tọa độ.

    Trả (tần suất, 1 - (1 - p**r)**b) với p = 1 - d_H/D (Mệnh đề 06.28, 06.24).
    """
    D = len(x)
    thanh = 0
    for _ in range(so_lan):
        ung_vien, _, _ = tao_ung_vien_theo_ho([x, y], lambda: ho_chon_toa_do(D, rng),
                                              b, r, d_hamming, 0)
        thanh += (0, 1) in ung_vien
    p = 1 - d_hamming(x, y) / D
    return thanh / so_lan, 1 - (1 - p ** r) ** b


if __name__ == "__main__":
    rng = random.Random(2026)
    S1, S4 = {"a", "d"}, {"a", "c", "d"}
    print("P_{2,2} của cặp S1, S4 (s = 2/3): tần suất %.4f, công thức %.4f"
          % uoc_luong_P(S1, S4, 2, 2, 20_000, rng))
    print("Cùng dấu, x = (3, 4, 5, 6), y = (4, 3, 2, 1): tần suất %.4f, 1 - theta/pi %.4f"
          % uoc_luong_cung_dau((3, 4, 5, 6), (4, 3, 2, 1), 50_000, rng))
    for rho in (0.5, 2.0):
        print(f"Chiếu có dịch, a = 1, rho = {rho}: tần suất %.4f, tích phân %.4f"
              % uoc_luong_chung_thung(rho, 1.0, 50_000, rng))
    print("Chọn tọa độ, 11001 và 10011, r = 2, b = 1: tần suất %.4f, công thức %.4f"
          % uoc_luong_chon_toa_do("11001", "10011", 2, 1, 20_000, rng))
