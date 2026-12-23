# -*- coding: utf-8 -*-
"""Mã số học với thanh ghi hữu hạn (Mục 5).

Hằng R, Q và các hàm THU-HẸP-NGUYÊN, PHÁT-BIT, CHUẨN-HÓA, KẾT-THÚC-DÒNG,
MÃ-HÓA-NGUYÊN, TÌM-SỐ-ĐẾM, GIẢI-MÃ-NGUYÊN (Thuật toán 10.37) chép nguyên văn
từ ba khối mã của Mục 5.2. Các hàm còn lại là phần thêm của gói: đổi số bit
R của thanh ghi trong một khối with, trường hợp chuẩn hóa của một trạng thái,
vết của bộ mã (Ví dụ 10.20), cận của Mệnh đề 10.41, bộ mã thanh ghi năm chữ
số thập phân (Ví dụ 10.19).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import contextlib
import math
import sys


# ---------------------------------------------------------------------------
# Hằng và các hàm của ghi chú (Mục 5.2), giữ nguyên thân
# ---------------------------------------------------------------------------

R = 16
Q = 2 ** (R - 2)

def thu_hep_nguyen(tt, G, f, N, s):
    """THU-HẸP-NGUYÊN: high tính trước, từ giá trị cũ của low."""
    rng = tt["high"] - tt["low"] + 1
    tt["high"] = tt["low"] + rng * (G[s] + f[s]) // N - 1
    tt["low"] = tt["low"] + rng * G[s] // N

def phat_bit(tt, b, ra):
    """PHÁT-BIT: phát b rồi m bit 1 - b; đặt m về 0."""
    ra.append(b)
    ra.extend([1 - b] * tt["m"])
    tt["m"] = 0

def chuan_hoa(tt, ra):
    """CHUẨN-HÓA: lặp ba trường hợp, sau mỗi trường hợp nhân đôi khoảng."""
    while True:
        if tt["high"] < 2 * Q:                          # nửa dưới
            phat_bit(tt, 0, ra)
        elif tt["low"] >= 2 * Q:                        # nửa trên
            phat_bit(tt, 1, ra)
            tt["low"] -= 2 * Q; tt["high"] -= 2 * Q
        elif tt["low"] >= Q and tt["high"] < 3 * Q:     # khoảng giữa
            tt["m"] += 1
            tt["low"] -= Q; tt["high"] -= Q
        else:
            return
        tt["low"] = 2 * tt["low"]
        tt["high"] = 2 * tt["high"] + 1

def ket_thuc_dong(tt, ra):
    """KẾT-THÚC-DÒNG: phát bit thứ hai của low rồi m + 1 bit ngược với nó."""
    b = (tt["low"] >> (R - 2)) & 1
    tt["m"] += 1
    phat_bit(tt, b, ra)

def ma_hoa_nguyen(x, G, f, N):
    tt, ra = {"low": 0, "high": 2 ** R - 1, "m": 0}, []
    for s in x:
        thu_hep_nguyen(tt, G, f, N, s)                  # thu hẹp
        chuan_hoa(tt, ra)                               # chuẩn hóa
    ket_thuc_dong(tt, ra)
    return "".join(map(str, ra))

def tim_so_dem(code, low, high, N):
    """TÌM-SỐ-ĐẾM: count = floor(((code - low + 1) N - 1) / range)."""
    return ((code - low + 1) * N - 1) // (high - low + 1)

def giai_ma_nguyen(bit, G, f, N, n):
    """GIẢI-MÃ-NGUYÊN, dừng sau n ký hiệu; dòng bit được đệm bit 0."""
    dong = iter(bit)
    doc = lambda: int(next(dong, "0"))
    tt, x = {"low": 0, "high": 2 ** R - 1}, []
    code = 0
    for _ in range(R):
        code = 2 * code + doc()
    while len(x) < n:
        count = tim_so_dem(code, tt["low"], tt["high"], N)    # tìm số đếm
        s = next(s for s in G if G[s] <= count < G[s] + f[s])
        x.append(s)
        thu_hep_nguyen(tt, G, f, N, s)                        # thu hẹp
        while True:                                           # chuẩn hóa
            if tt["high"] < 2 * Q:
                tru = 0
            elif tt["low"] >= 2 * Q:
                tru = 2 * Q
            elif tt["low"] >= Q and tt["high"] < 3 * Q:
                tru = Q
            else:
                break
            tt["low"] = 2 * (tt["low"] - tru)
            tt["high"] = 2 * (tt["high"] - tru) + 1
            code = 2 * (code - tru) + doc()
    return "".join(x)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

@contextlib.contextmanager
def thanh_ghi(so_bit):
    """Trong khối with, các hàm của ghi chú dùng thanh ghi so_bit bit: R = so_bit,
    Q = 2^(so_bit - 2); ra khỏi khối, R và Q trở lại như cũ."""
    mo_dun = sys.modules[__name__]
    cu = mo_dun.R, mo_dun.Q
    mo_dun.R, mo_dun.Q = so_bit, 2 ** (so_bit - 2)
    try:
        yield
    finally:
        mo_dun.R, mo_dun.Q = cu


def truong_hop(low, high):
    """Trường hợp chuẩn hóa của trạng thái (low, high) theo Định nghĩa 10.36."""
    if high < 2 * Q:
        return "nửa dưới"
    if low >= 2 * Q:
        return "nửa trên"
    if low >= Q and high < 3 * Q:
        return "khoảng giữa"
    return "dừng"


def vet_ma_hoa_nguyen(x, G, f, N):
    """Vết của MÃ-HÓA-NGUYÊN theo cách ghi của Ví dụ 10.20: mỗi hàng (bước, low, high,
    thao tác, bit phát, m sau thao tác), low và high là trạng thái trước thao tác của
    hàng; cuối cùng các bit của KẾT-THÚC-DÒNG. Các bước như thu_hep_nguyen, chuan_hoa."""
    tt, ra, hang = {"low": 0, "high": 2 ** R - 1, "m": 0}, [], []
    for s in x:
        thu_hep_nguyen(tt, G, f, N, s)
        buoc = f"{s}: thu hẹp"
        while True:
            th, truoc, dai = truong_hop(tt["low"], tt["high"]), (tt["low"], tt["high"]), len(ra)
            if th == "nửa dưới":
                phat_bit(tt, 0, ra)
            elif th == "nửa trên":
                phat_bit(tt, 1, ra)
                tt["low"] -= 2 * Q; tt["high"] -= 2 * Q
            elif th == "khoảng giữa":
                tt["m"] += 1
                tt["low"] -= Q; tt["high"] -= Q
            hang.append((buoc, truoc[0], truoc[1], th, "".join(map(str, ra[dai:])), tt["m"]))
            buoc = ""
            if th == "dừng":
                break
            tt["low"] = 2 * tt["low"]
            tt["high"] = 2 * tt["high"] + 1
    dai = len(ra)
    ket_thuc_dong(tt, ra)
    return hang, "".join(map(str, ra[dai:])), "".join(map(str, ra))


def nhi_phan(so):
    """Số nguyên viết R chữ số nhị phân."""
    return format(so, f"0{R}b")


def delta(f_s, N):
    """delta_s = -log2(1 - N / (f_s (Q + 2))) của Mệnh đề 10.41(b)."""
    return -math.log2(1 - N / (f_s * (Q + 2)))


def can_menh_de_10_41(x, f, N):
    """(I(x), tổng delta, cận I(x) + tổng delta + 2) với p_s = f_s / N."""
    I = sum(math.log2(N / f[s]) for s in x)
    d = sum(delta(f[s], N) for s in x)
    return I, d, I + d + 2


def ma_hoa_thap_phan(x, G, f, N, chu_so=5):
    """Bộ mã hai thanh ghi chu_so chữ số thập phân của Ví dụ 10.19 (NG tr. 101-102), không
    xử lý tràn dưới. Mỗi hàng: (ký hiệu, high, low sau thu hẹp, chữ số phát, high, low sau
    dịch); cuối cùng phát hai chữ số đầu của low."""
    co_so = 10 ** chu_so
    high, low, ra, hang = co_so - 1, 0, [], []
    for s in x:
        rng = high - low + 1
        high = low + rng * (G[s] + f[s]) // N - 1
        low = low + rng * G[s] // N
        sau_thu_hep, phat = (high, low), ""
        while high // (co_so // 10) == low // (co_so // 10):
            phat += str(high // (co_so // 10))
            high = high * 10 % co_so + 9
            low = low * 10 % co_so
        ra.append(phat)
        hang.append((s, *sau_thu_hep, phat, high, low))
    cuoi = format(low, f"0{chu_so}d")[:2]
    return hang, "".join(ra) + cuoi


def xoa_chu_so_thu_hai(high, low, chu_so=5):
    """Bước tránh tràn dưới ở hệ thập phân: xóa chữ số thứ hai, dịch, đưa 9 vào high, 0 vào low."""
    h, l = format(high, f"0{chu_so}d"), format(low, f"0{chu_so}d")
    return int(h[0] + h[2:] + "9"), int(l[0] + l[2:] + "0")


if __name__ == "__main__":
    from du_lieu import BILL_GATES, F_CBB, G_CBB, N_CBB, mo_hinh_nguyen
    f_bg = {s: 2 if s == "L" else 1 for s in " ABEGILST"}
    G_bg, N_bg = mo_hinh_nguyen(f_bg)
    hang, dong = ma_hoa_thap_phan(BILL_GATES, G_bg, f_bg, N_bg)
    for h in hang:
        print("Ví dụ 10.19:", h)
    print("Ví dụ 10.19: dòng 0." + dong)
    hang, cuoi, dong = vet_ma_hoa_nguyen("cbb", G_CBB, F_CBB, N_CBB)
    for buoc, low, high, th, phat, m in hang:
        print(f"Ví dụ 10.20: {buoc:12s} {nhi_phan(low)} ({low:5d}) {nhi_phan(high)} ({high:5d}) "
              f"{th:12s} {phat:3s} m = {m}")
    print("Ví dụ 10.20: KẾT-THÚC-DÒNG phát", cuoi, "; dòng", dong, "=", int(dong, 2) / 2 ** len(dong))
    print("Giải mã:", giai_ma_nguyen(dong, G_CBB, F_CBB, N_CBB, 3))
