# -*- coding: utf-8 -*-
"""Nén cửa sổ trượt LZ77 (Mục 2).

Các hàm TÌM-KHỚP-DÀI-NHẤT, MÃ-HÓA-LZ77 (Thuật toán 11.6), CHÉP-TUẦN-TỰ,
GIẢI-MÃ-LZ77 (Thuật toán 11.7) chép nguyên văn từ bốn khối mã của Mục 2.3.
Các hàm còn lại là phần thêm của gói: kiểm một bộ ba theo Định nghĩa 11.5,
các phép so của một lượt tìm khớp (Ví dụ 11.3), bộ mã hóa có bộ đếm phép so,
phép chép khối (cách chép sai của Mục 2.1), số bit một bộ ba (Mệnh đề 11.9(e)),
bộ mã hóa không tham lam chọn ngẫu nhiên một bộ ba hợp lệ.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.3), giữ nguyên thân
# ---------------------------------------------------------------------------

def tim_khop_dai_nhat(x, p, W, L):
    """TÌM-KHỚP-DÀI-NHẤT: trả (d, l) cho đoạn bắt đầu sau con trỏ p.

    x là chuỗi, chỉ số Python từ 0: ký tự x_{p+1} của ghi chú là x[p].
    Thử d = 1, ..., min(W, p); so tới lần đầu không khớp hoặc tới giới hạn.
    Hòa thì giữ d nhỏ nhất; không khớp thì trả (0, 0).
    """
    gioi_han = min(L, len(x) - p - 1)      # chừa ký tự kế
    d_tot, l_tot = 0, 0
    for d in range(1, min(W, p) + 1):
        l = 0
        while l < gioi_han and x[p + l] == x[p + l - d]:
            l += 1                           # nguồn x[p+l-d] có thể nằm sau con trỏ
        if l > l_tot:
            d_tot, l_tot = d, l
    return d_tot, l_tot

def ma_hoa_lz77(x, W, L):
    """MÃ-HÓA-LZ77: trả danh sách bộ ba (d, l, c)."""
    bo_ba, p = [], 0
    while p < len(x):
        d, l = tim_khop_dai_nhat(x, p, W, L)   # tìm khớp
        bo_ba.append((d, l, x[p + l]))         # phát bộ ba
        p += l + 1                             # tiến con trỏ
    return bo_ba

def chep_tuan_tu(y, d, l):
    """CHÉP-TUẦN-TỰ: nối vào y (danh sách ký tự) l ký tự, mỗi ký tự lùi d.

    Chép từng ký tự theo thứ tự tăng, nên đúng cả khi l > d (Bổ đề 11.4).
    """
    if l > 0 and not 1 <= d <= len(y):
        raise ValueError("khoảng lùi không hợp lệ")
    for _ in range(l):
        y.append(y[-d])                      # y[-d] có thể vừa được ghi ở vòng trước

def giai_ma_lz77(bo_ba):
    """GIẢI-MÃ-LZ77: trả chuỗi tái tạo từ danh sách bộ ba."""
    y = []
    for d, l, c in bo_ba:
        chep_tuan_tu(y, d, l)                # chép
        y.append(c)                          # ghi ký tự kế
    return "".join(y)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def hop_le(x, p, bo_ba, W, L):
    """Bộ ba (d, l, c) hợp lệ tại con trỏ p theo ba điều kiện của Định nghĩa 11.5."""
    d, l, c = bo_ba
    n = len(x)
    if not (0 <= l <= L and p + l + 1 <= n):
        return False
    if l == 0 and d != 0:
        return False
    if l >= 1 and not (1 <= d <= min(W, p) and all(x[p + j - 1] == x[p + j - 1 - d] for j in range(1, l + 1))):
        return False
    return c == x[p + l]


def vet_tim_khop(x, p, W, L):
    """Mỗi khoảng lùi d = 1, ..., min(W, p) của một lượt tìm khớp: (d, l, số phép so)."""
    gioi_han, hang = min(L, len(x) - p - 1), []
    for d in range(1, min(W, p) + 1):
        l, so = 0, 0
        while l < gioi_han:
            so += 1
            if x[p + l] != x[p + l - d]:
                break
            l += 1
        hang.append((d, l, so))
    return hang


def dem_phep_so(x, W, L):
    """Chạy các lượt của Thuật toán 11.6 với bộ đếm phép so hai ký tự.

    Trả (dãy bộ ba, tổng phép so, danh sách (p, phép so của lượt, l)); dãy bộ ba trùng
    ma_hoa_lz77."""
    bo_ba, p, tong, luot = [], 0, 0, []
    while p < len(x):
        hang = vet_tim_khop(x, p, W, L)
        so = sum(h[2] for h in hang)
        d, l = 0, 0
        for dd, ll, _ in hang:
            if ll > l:
                d, l = dd, ll
        bo_ba.append((d, l, x[p + l]))
        luot.append((p, so, l))
        tong += so
        p += l + 1
    return bo_ba, tong, luot


def chep_khoi(y, d, l):
    """Phép chép khối: đọc cả đoạn nguồn y[p-d+1..p-d+l] trước rồi mới ghi (cách sai của
    Mục 2.1 khi l > d)."""
    p = len(y)
    nguon = y[p - d:p - d + l]
    y.extend(nguon)


def so_bit_bo_ba(W, L):
    """ceil(log2 W) + ceil(log2(L + 1)) + 8 (Mệnh đề 11.9(e))."""
    return math.ceil(math.log2(W)) + math.ceil(math.log2(L + 1)) + 8


def ma_hoa_lz77_ngau_nhien(x, W, L, rng):
    """Bộ mã hóa không tham lam: tại mỗi con trỏ chọn ngẫu nhiên một bộ ba hợp lệ."""
    bo_ba, p = [], 0
    while p < len(x):
        lua_chon = [(0, 0, x[p])] + [
            (d, l, x[p + l]) for d in range(1, min(W, p) + 1) for l in range(1, min(L, len(x) - p - 1) + 1)
            if all(x[p + j] == x[p + j - d] for j in range(l))]
        d, l, c = rng.choice(lua_chon)
        bo_ba.append((d, l, c))
        p += l + 1
    return bo_ba


if __name__ == "__main__":
    from du_lieu import CHUOI_LZ77, CHUOI_TU_DIEN
    for p in (1, 3):
        print(f"Ví dụ 11.3, p = {p}: (d, l, phép so) =", vet_tim_khop(CHUOI_LZ77, p, 6, 4))
    bo_ba, so, _ = dem_phep_so(CHUOI_LZ77, 6, 4)
    print("Mục 2.3:", ma_hoa_lz77(CHUOI_LZ77, 6, 4), "->", giai_ma_lz77(bo_ba), ";", so, "phép so")
    y = list("aac")
    chep_tuan_tu(y, 3, 4)
    print("Ví dụ 11.4: chép (3, 4) sau aac ->", "".join(y))
    for W in (2, 6):
        t = ma_hoa_lz77(CHUOI_TU_DIEN, W, 4)
        print(f"Mục 3, W = {W}: {len(t)} bộ ba, {len(t) * so_bit_bo_ba(W, 4)} bit:", t)
