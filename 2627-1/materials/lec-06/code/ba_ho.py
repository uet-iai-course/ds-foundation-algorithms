# -*- coding: utf-8 -*-
"""Ba họ hàm băm cho khoảng cách Hamming, góc và Euclid (Mục 5 của ghi chú).

Các hàm ho_chon_toa_do (Mục 5.1), chu_ky_dau (CHỮ-KÝ-DẤU), uoc_luong_goc
(ƯỚC-LƯỢNG-GÓC, Thuật toán 06.31; Mục 5.2) và ho_chieu_co_dich (Mục 5.3) chép
nguyên văn từ các khối mã của ghi chú. Các hàm còn lại là phần thêm của gói: bản có bộ đếm
phép nhân, phép cộng của chữ ký dấu; pháp tuyến tọa độ ±1 và tích vô hướng
chỉ dùng cộng, trừ (Tình huống 06.3); xác suất chung thùng chính xác theo độ
dịch (Bổ đề 06.33); xác suất chung thùng trong mặt phẳng (Định lý 06.34) bằng
tích phân số; xác suất cùng dấu trong mặt phẳng bằng đếm hướng (Bài tập 06.8).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
import math
from fractions import Fraction

from bo_dem import BoDem, SoDem

# Các khối mã của Mục 5.1, 5.2, 5.3, giữ nguyên thân hàm


def ho_chon_toa_do(D, rng):
    """Rút một hàm f_i(x) = x[i] của họ chọn tọa độ; i đều trên 0..D-1.

    Mỗi lần gọi rút i độc lập, có hoàn lại, nên hai lần rút
    có thể cho cùng một tọa độ.
    """
    i = rng.randrange(D)
    return lambda x: x[i]


def chu_ky_dau(x, V):
    """CHỮ-KÝ-DẤU: dãy m dấu của x theo m pháp tuyến trong V.

    Quy ước sign(0) = +1, nên tích bằng 0 cho dấu +1.
    """
    sigma = []
    for v in V:
        tich = sum(vi * xi for vi, xi in zip(v, x))  # tích vô hướng
        sigma.append(1 if tich >= 0 else -1)         # lấy dấu
    return sigma


def uoc_luong_goc(sx, sy):
    """ƯỚC-LƯỢNG-GÓC: pi nhân tỷ lệ vị trí khác dấu của hai chữ ký.

    sx, sy: hai chữ ký dấu cùng độ dài m, lập bằng cùng các pháp tuyến.
    Trả góc ước lượng tính bằng radian.
    """
    khac = sum(1 for a, e in zip(sx, sy) if a != e)  # đếm vị trí khác
    return math.pi * khac / len(sx)


def ho_chieu_co_dich(a, D, rng):
    """Rút một hàm h(x) = floor((u . x + delta) / a) của họ chiếu có dịch.

    u: véc-tơ đơn vị đẳng hướng (chuẩn hóa D biến chuẩn tắc độc lập);
    delta: đều trên [0, a), độc lập với u.
    """
    g = [rng.gauss(0.0, 1.0) for _ in range(D)]
    chuan = math.sqrt(sum(t * t for t in g))
    u = [t / chuan for t in g]
    delta = rng.random() * a

    def h(x):
        return math.floor((sum(ui * xi for ui, xi in zip(u, x)) + delta) / a)
    return h


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def chu_ky_dau_co_dem(x, V):
    """Chạy chu_ky_dau trên x có tọa độ SoDem; trả (chữ ký, bộ đếm phép nhân, phép cộng).

    sum() cộng từ số 0 khởi đầu, nên mỗi tích vô hướng đếm D phép cộng.
    """
    bo_dem = BoDem()
    sigma = chu_ky_dau([SoDem(xi, bo_dem) for xi in x], V)
    return sigma, bo_dem


def phap_tuyen_pm1(D):
    """Mọi 2**D pháp tuyến có tọa độ +1 hoặc -1 trong R^D."""
    return [v for v in itertools.product((1, -1), repeat=D)]


def tich_cong_tru(v, x, bo_dem):
    """Tích v . x với v có tọa độ ±1, chỉ dùng D - 1 phép cộng hoặc trừ."""
    tich = x[0] if v[0] == 1 else -x[0]
    for vi, xi in zip(v[1:], x[1:]):
        bo_dem["phép cộng hoặc trừ"] += 1
        tich = tich + xi if vi == 1 else tich - xi
    return tich


def thung_bien_co_dinh(p, i, a):
    """Thùng floor(p_i / a) của điểm p trên trục i, biên cố định tại các bội của a (Ví dụ 06.16)."""
    return math.floor(p[i] / a)


def xac_suat_chung_thung_dich(hc_x, hc_y, a):
    """Bổ đề 06.33: Pr theo delta đều trên [0, a) để floor((hc + delta)/a) trùng nhau.

    hc_x, hc_y là hai hình chiếu u . x, u . y; tính chính xác bằng cách chia [0, a)
    tại các điểm delta làm một hình chiếu chạm biên. Nhận Fraction.
    """
    diem = {Fraction(0), Fraction(a)}
    for hc in (hc_x, hc_y):
        dau = (-Fraction(hc)) % a                      # delta làm hc + delta là bội của a
        diem.add(dau)
    diem = sorted(diem)
    chung = Fraction(0)
    for trai, phai in zip(diem, diem[1:]):
        giua = (trai + phai) / 2
        if math.floor((hc_x + giua) / a) == math.floor((hc_y + giua) / a):
            chung += phai - trai
    return chung / a


def xac_suat_chung_thung_mat_phang(rho, a, so_buoc=200_000):
    """Định lý 06.34: Pr chung thùng của hai điểm cách nhau rho trong R^2.

    Góc nhọn phi đều trên [0, pi/2]; với mỗi phi, Bổ đề 06.33 cho max(0, 1 - rho cos(phi)/a).
    Tích phân theo phi bằng quy tắc điểm giữa.
    """
    h = (math.pi / 2) / so_buoc
    tong = sum(max(0.0, 1.0 - rho * math.cos((k + 0.5) * h) / a) for k in range(so_buoc))
    return tong * h / (math.pi / 2)


def ty_le_cung_dau_mat_phang(x, y, so_huong=360_000):
    """Tỷ lệ hướng v = (cos al, sin al), al cách đều trên vòng tròn, cho x, y cùng dấu."""
    cung = 0
    for k in range(so_huong):
        al = 2 * math.pi * (k + 0.5) / so_huong
        v = (math.cos(al), math.sin(al))
        if chu_ky_dau(x, [v]) == chu_ky_dau(y, [v]):
            cung += 1
    return Fraction(cung, so_huong)


if __name__ == "__main__":
    from du_lieu import hai_vec_to, ba_phap_tuyen, ba_diem

    x, y = hai_vec_to()
    V = ba_phap_tuyen()
    sx, bo_dem = chu_ky_dau_co_dem(x, V)
    sy = chu_ky_dau(y, V)
    print(f"Ví dụ 06.15: chữ ký {sx}, {sy}; góc ước lượng "
          f"{math.degrees(uoc_luong_goc(sx, sy)):.2f} độ; {bo_dem}")
    V16 = phap_tuyen_pm1(4)
    print(f"Tình huống 06.3: 16 pháp tuyến ±1, góc ước lượng "
          f"{math.degrees(uoc_luong_goc(chu_ky_dau(x, V16), chu_ky_dau(y, V16))):.2f} độ")
    print("Ví dụ 06.16: thùng trên trục thứ nhất, a = 1:",
          [thung_bien_co_dinh(p, 0, 1) for p in ba_diem()])
    print(f"Định lý 06.34: rho = a/2 cho {xac_suat_chung_thung_mat_phang(0.5, 1.0):.4f}, "
          f"rho = 2a cho {xac_suat_chung_thung_mat_phang(2.0, 1.0):.4f}")
