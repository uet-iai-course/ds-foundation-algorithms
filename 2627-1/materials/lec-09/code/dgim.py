# -*- coding: utf-8 -*-
"""Thuật toán DGIM đếm bit 1 trong cửa sổ trượt (Mục 4, Đọc thêm).

Lớp DGIM (CẬP-NHẬT-DGIM, XÓA-THÙNG-HẾT-HẠN, THÊM-THÙNG, GỘP-DÂY-CHUYỀN,
TRUY-VẤN-DGIM, Thuật toán 09.31) chép nguyên văn từ khối mã của Mục 4.3.
Các hàm còn lại là phần thêm của gói: số bit 1 thật, kiểm sáu quy tắc của
Định nghĩa 09.30, bản có bộ đếm (lượt gộp, lần hết hạn, số thùng lớn nhất),
bộ nhớ theo Mệnh đề 09.33, mô phỏng sai số có hạt giống, biến thể với omega
thùng mỗi cỡ của Nhận xét 09.41.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import random
from fractions import Fraction

from bo_dem import BoDem


# ---------------------------------------------------------------------------
# Lớp của ghi chú (Mục 4.3), giữ nguyên thân
# ---------------------------------------------------------------------------

class DGIM:
    """DGIM cho cửa sổ độ dài N; thung: danh sách [cỡ, mốc phải] từ cũ sang mới."""

    def __init__(self, N):
        self.N, self.r, self.thung = N, 0, []

    def xoa_thung_het_han(self):
        """XÓA-THÙNG-HẾT-HẠN: bỏ thùng cũ nhất nếu mốc phải đã ra khỏi cửa sổ."""
        if self.thung and self.thung[0][1] <= self.r - self.N:
            self.thung.pop(0)

    def them_thung(self):
        """THÊM-THÙNG: thùng cỡ 1 cho bit 1 ở vị trí r."""
        self.thung.append([1, self.r])

    def gop_day_chuyen(self):
        """GỘP-DÂY-CHUYỀN: khi có ba thùng cùng cỡ, gộp hai thùng cũ nhất."""
        co = 1
        while True:
            cung_co = [i for i, (c, _) in enumerate(self.thung) if c == co]
            if len(cung_co) < 3:
                return
            i, j = cung_co[0], cung_co[1]       # i cũ hơn j
            self.thung[j] = [2 * co, self.thung[j][1]]
            del self.thung[i]
            co *= 2

    def cap_nhat(self, bit):
        """CẬP-NHẬT-DGIM: xóa thùng hết hạn; với bit 1, thêm thùng rồi gộp."""
        self.r += 1
        self.xoa_thung_het_han()
        if bit == 1:
            self.them_thung()
            self.gop_day_chuyen()

    def truy_van(self, k):
        """TRUY-VẤN-DGIM: cộng đủ các thùng mới hơn b*, cộng một nửa b*."""
        trong = [c for c, tau in self.thung if tau >= self.r - k + 1]
        return sum(trong[1:]) + trong[0] / 2 if trong else 0


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def dem_that(bit, k):
    """y_k: số bit 1 trong k vị trí cuối của danh sách bit x_1, ..., x_r."""
    return sum(bit[max(0, len(bit) - k):])


def kiem_sau_quy_tac(d, bit):
    """Kiểm các thùng của d là một biểu diễn DGIM của cửa sổ, với bit = x_1, ..., x_r đã đọc.

    Phát sinh AssertionError với tên quy tắc bị vi phạm. Đầu trái của thùng không được lưu,
    nên quy tắc 2 và 3 được kiểm qua số bit 1 giữa hai mốc phải liền nhau: thùng không cũ
    nhất chứa đúng các bit 1 sau mốc của thùng liền trước tới mốc của nó; thùng cũ nhất
    chứa ít nhất các bit 1 của cửa sổ tới mốc của nó; sau mốc của thùng mới nhất không còn bit 1.
    """
    r, N, T = d.r, d.N, d.thung
    assert r == len(bit)
    dau = max(1, r - N + 1)                                     # vị trí đầu của cửa sổ
    dem = lambda a, b: sum(bit[a - 1:b])                        # số bit 1 ở các vị trí a..b
    if not T:
        assert dem(dau, r) == 0, "quy tắc 2: có bit 1 ngoài mọi thùng"
        return True
    tau = [t for _, t in T]
    co = [c for c, _ in T]
    assert all(dau <= t <= r for t in tau), "mốc phải ngoài cửa sổ"
    assert all(a < b for a, b in zip(tau, tau[1:])), "các mốc không tăng dần theo thời gian"
    assert all(bit[t - 1] == 1 for t in tau), "quy tắc 1"
    assert dem(tau[-1] + 1, r) == 0, "quy tắc 2: có bit 1 sau thùng mới nhất"
    for i in range(1, len(T)):
        assert dem(tau[i - 1] + 1, tau[i]) == co[i], "quy tắc 2, 3"
    assert dem(dau, tau[0]) <= co[0] <= dem(1, tau[0]), "quy tắc 2, 3 (thùng cũ nhất)"
    assert all(c & (c - 1) == 0 and c >= 1 for c in co), "quy tắc 5"
    assert all(a >= b for a, b in zip(co, co[1:])), "quy tắc 6"
    lon = co[0]
    c = 1
    while c <= lon:
        assert co.count(c) in (1, 2), f"quy tắc 4 ở cỡ {c}"
        c *= 2
    return True


class DGIMDem(DGIM):
    """DGIM ghi vào bo_dem: "lượt gộp", "hết hạn", "lượt gộp một bit" (lớn nhất), "số thùng" (lớn nhất)."""

    def __init__(self, N, bo_dem=None):
        super().__init__(N)
        self.bo_dem = bo_dem if bo_dem is not None else BoDem()

    def xoa_thung_het_han(self):
        n = len(self.thung)
        super().xoa_thung_het_han()
        self.bo_dem["hết hạn"] += n - len(self.thung)

    def gop_day_chuyen(self):
        n = len(self.thung)
        super().gop_day_chuyen()
        self.bo_dem["lượt gộp"] += n - len(self.thung)
        self.bo_dem.ghi_lon_nhat("lượt gộp một bit", n - len(self.thung))

    def cap_nhat(self, bit):
        super().cap_nhat(bit)
        self.bo_dem.ghi_lon_nhat("số thùng", len(self.thung))
        self.bo_dem.ghi_lon_nhat("cỡ lớn nhất", max((c for c, _ in self.thung), default=0))


def tu_trang_thai(N, r, thung):
    """Đối tượng DGIM ở vị trí r với danh sách thùng [cỡ, mốc phải] cho trước."""
    d = DGIM(N)
    d.r, d.thung = r, [list(b) for b in thung]
    return d


def bo_nho_bit(N):
    """Mệnh đề 09.33: (floor(log2 N), số thùng tối đa, bit mỗi thùng, tổng bit kể r mod N)."""
    J = N.bit_length() - 1
    so_thung = 2 * (J + 1)
    moi_thung = math.ceil(math.log2(N)) + math.ceil(math.log2(J + 1))
    return J, so_thung, moi_thung, so_thung * moi_thung + math.ceil(math.log2(N))


def mo_phong_sai_so(N, p, so_bit, hat_giong, lop=None, **tham_so):
    """Chạy DGIM (hoặc lớp con `lop`) trên dòng bit ngẫu nhiên Pr[bit 1] = p (hạt giống cố định).

    Sau mỗi bit, kiểm sáu quy tắc (chỉ với lớp DGIM gốc) và so mọi truy vấn k = 1..N với y_k.
    Trả (sai số tương đối lớn nhất dạng Fraction, bộ đếm).
    """
    rng = random.Random(hat_giong)
    dem = BoDem()
    d = (lop or DGIMDem)(N, bo_dem=dem, **tham_so)
    bit, xau_nhat = [], Fraction(0)
    for _ in range(so_bit):
        x = 1 if rng.random() < p else 0
        bit.append(x)
        d.cap_nhat(x)
        if lop is None:
            kiem_sau_quy_tac(d, bit)
        for k in range(1, N + 1):
            y, uoc = dem_that(bit, k), Fraction(d.truy_van(k))
            if y == 0:
                assert uoc == 0
            else:
                xau_nhat = max(xau_nhat, abs(uoc - y) / y)
    dem["bit 1"] = sum(bit)
    return xau_nhat, dem


class DGIMOmega(DGIMDem):
    """Nhận xét 09.41: gộp khi có omega + 1 thùng cùng cỡ; truy vấn cộng đủ thùng biên cỡ 1 nếu du_co_1."""

    def __init__(self, N, bo_dem=None, omega=3, du_co_1=True):
        super().__init__(N, bo_dem)
        self.omega, self.du_co_1 = omega, du_co_1

    def gop_day_chuyen(self):
        n = len(self.thung)
        co = 1
        while True:
            cung_co = [i for i, (c, _) in enumerate(self.thung) if c == co]
            if len(cung_co) < self.omega + 1:
                break
            i, j = cung_co[0], cung_co[1]
            self.thung[j] = [2 * co, self.thung[j][1]]
            del self.thung[i]
            co *= 2
        self.bo_dem["lượt gộp"] += n - len(self.thung)

    def truy_van(self, k):
        trong = [c for c, tau in self.thung if tau >= self.r - k + 1]
        if not trong:
            return 0
        bien = trong[0] if (self.du_co_1 and trong[0] == 1) else Fraction(trong[0], 2)
        return sum(trong[1:]) + bien


def can_omega(mu, omega):
    """Cận 2^(mu-1) / ((omega-1)(2^mu - 1) + 1) của Nhận xét 09.41 (Fraction)."""
    return Fraction(2 ** (mu - 1), (omega - 1) * (2 ** mu - 1) + 1)


if __name__ == "__main__":
    from du_lieu import BIT_25, THUNG_VI_DU_09_10, trang_thai_dgim

    d = tu_trang_thai(10 ** 9, 25, trang_thai_dgim(THUNG_VI_DU_09_10, 25))
    print("Ví dụ 09.10 (r = 25):", d.thung)
    print("Ví dụ 09.12: ước lượng k = 10:", d.truy_van(10), "; thật:", dem_that([int(b) for b in BIT_25], 10))
    d.cap_nhat(1)
    print("Ví dụ 09.11: sau bit 1 ở r' = 26:", d.thung)
    print("Mệnh đề 09.33 với N = 10^9:", bo_nho_bit(10 ** 9))
    sai, dem = mo_phong_sai_so(40, 0.6, 300, 1)
    print(f"Mô phỏng N = 40, p = 0.6, 300 bit: sai số tương đối lớn nhất {float(sai):.3f}; {dem}")
