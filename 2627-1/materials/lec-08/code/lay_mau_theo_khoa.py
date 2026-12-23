# -*- coding: utf-8 -*-
"""Lấy mẫu từng bộ và mẫu theo khóa (Mục 1.4, Mục 2).

Các hàm trich_khoa, so_nguong, lay_mau_theo_khoa (TRÍCH-KHÓA, SO-NGƯỠNG,
LẤY-MẪU-THEO-KHÓA, Thuật toán 08.9) và h_omega (họ hàm của Mục 2.2) chép
nguyên văn từ khối mã của Mục 2.3. Các hàm còn lại là phần thêm của gói:
lấy mẫu từng bộ (LẤY-MẪU-TỪNG-BỘ), số đếm kỳ vọng của Mệnh đề 08.6 bằng liệt
kê mọi kết cục giữ/bỏ với Fraction, bảng nhãn của Ví dụ 08.5, bản có bộ đếm.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
from fractions import Fraction

from bo_dem import BoDem, ham_dem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def trich_khoa(x):
    """TRÍCH-KHÓA: khóa của bộ (người dùng, truy vấn, thời điểm) là người dùng."""
    return x[0]


def so_nguong(kappa, h, a):
    """SO-NGƯỠNG: đúng khi h(kappa) < a."""
    return h(kappa) < a


def lay_mau_theo_khoa(dong, h, a):
    """LẤY-MẪU-THEO-KHÓA: giữ đúng các bộ x có h(trích khóa của x) < a.

    h cố định suốt dòng; mỗi bộ được đọc đúng một lần.
    """
    W = []
    for x in dong:
        if so_nguong(trich_khoa(x), h, a):
            W.append(x)                    # giữ: ghi bộ vào mẫu
    return W                               # bộ không được ghi là bị bỏ


def h_omega(omega):
    """Họ h_omega(tên) = (mã + omega) mod 10, với mã An 7, Bình 4, Chi 1."""
    ma = {'An': 7, 'Bình': 4, 'Chi': 1}
    return lambda ten: (ma[ten] + omega) % 10


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def lay_mau_tung_bo(dong, eta, rng):
    """LẤY-MẪU-TỪNG-BỘ: giữ mỗi bộ độc lập với xác suất eta (Ví dụ 01.8)."""
    return [x for x in dong if rng.random() < eta]


def ty_le_lap(cac_truy_van):
    """Tỷ lệ lặp: số truy vấn phân biệt xuất hiện từ hai lần chia số truy vấn phân biệt."""
    dem = {}
    for t in cac_truy_van:
        dem[t] = dem.get(t, 0) + 1
    if not dem:
        return None
    return Fraction(sum(1 for c in dem.values() if c >= 2), len(dem))


def so_dem_ky_vong_tung_bo(mu1, mu2, eta):
    """Mệnh đề 08.6 bằng liệt kê: liệt kê mọi kết cục giữ/bỏ của mu1 + 2 mu2 bộ.

    Trả (E[số truy vấn thấy hai lần], E[số truy vấn thấy đúng một lần]) dạng Fraction.
    """
    eta = Fraction(eta)
    bo = [t for t in range(mu1)] + [mu1 + t for t in range(mu2) for _ in range(2)]
    E2 = E1 = Fraction(0)
    for giu in itertools.product((0, 1), repeat=len(bo)):
        xs = Fraction(1)
        for g in giu:
            xs *= eta if g else 1 - eta
        dem = {}
        for t, g in zip(bo, giu):
            if g:
                dem[t] = dem.get(t, 0) + 1
        E2 += xs * sum(1 for c in dem.values() if c == 2)
        E1 += xs * sum(1 for c in dem.values() if c == 1)
    return E2, E1


def ty_so_menh_de_08_6(mu1, mu2, eta):
    """Vế phải của Mệnh đề 08.6: eta mu2 / (mu1 + (2 - eta) mu2)."""
    eta = Fraction(eta)
    return eta * mu2 / (mu1 + (2 - eta) * mu2)


def lay_mau_bang_nhan(dong, cac_so_rut):
    """Ví dụ 08.5: bảng nhãn; người dùng mới nhận số rút kế tiếp, 'giữ' khi số là 0.

    Trả (mẫu, bảng nhãn, các hàng vết (r, người dùng, thao tác, giữ?)).
    """
    so = list(cac_so_rut)
    bang, W, vet = {}, [], []
    for r, x in enumerate(dong, start=1):
        ten = trich_khoa(x)
        if ten not in bang:
            u = so.pop(0)
            bang[ten] = 'giữ' if u == 0 else 'bỏ'
            thao_tac = f"mới, rút {u}, ghi \"{bang[ten]}\""
        else:
            thao_tac = f"đã có, tra \"{bang[ten]}\""
        if bang[ten] == 'giữ':
            W.append(x)
        vet.append((r, ten, thao_tac, bang[ten] == 'giữ'))
    return W, bang, vet


def lay_mau_theo_khoa_co_dem(dong, h, a):
    """Chạy lay_mau_theo_khoa với h có đếm; phép ghi là số bộ của mẫu."""
    dem = BoDem()
    W = lay_mau_theo_khoa(dong, ham_dem(h, dem), a)
    dem["phép ghi"] = len(W)
    return W, dem


if __name__ == "__main__":
    from du_lieu import nam_bo

    dong = nam_bo()
    print("Ví dụ 08.5:", lay_mau_bang_nhan(dong, [0, 7, 4])[2])
    for omega in (0, 3, 9):
        h = h_omega(omega)
        print(f"omega = {omega}: An {h('An')}, Bình {h('Bình')}, Chi {h('Chi')}")
    for a in (1, 5, 8):
        W, dem = lay_mau_theo_khoa_co_dem(dong, h_omega(3), a)
        print(f"Ví dụ 08.6, a = {a}: |W_5| = {len(W)}; {dem}")
    print("Mệnh đề 08.6 với mu1 = mu2 = 10, eta = 1/10:", ty_so_menh_de_08_6(10, 10, Fraction(1, 10)))
