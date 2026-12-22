# -*- coding: utf-8 -*-
"""Các hàm của Bài 03 mà Bài 04 gọi lại, chép để gói tự chạy được.

mot_vong = MỘT-VÒNG, do_thay_doi = ĐỘ-THAY-ĐỔI, lap_luy_thua = LẶP-LŨY-THỪA
(Thuật toán 03.6); tong_nut_cut = TỔNG-NÚT-CỤT,
mot_vong_dich_chuyen = MỘT-VÒNG-DỊCH-CHUYỂN, pagerank = PAGERANK
(Thuật toán 03.12). Sáu hàm này chép nguyên văn từ gói Bài 03
(materials/lec-03/code/lap_luy_thua.py), cùng tên và cùng chữ ký.

Bộ đếm: lớp SoDem bọc một số (Fraction hoặc float) và ghi mỗi phép toán số
học, mỗi phép so sánh lớn hơn vào một DemPhepToan, theo tên hàm đang chạy.
Truyền điểm, beta và số một dưới dạng SoDem thì các hàm đếm được mà không
phải sửa thân hàm. So với gói Bài 03, lớp SoDem ở đây đếm thêm phép so sánh
(phép max của HITS dùng phép so sánh lớn hơn).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import sys

from fractions import Fraction


def mot_vong(G, r):
    """MỘT-VÒNG: một vòng chia điểm đồng bộ, trả r' = M_0 r.

    G: từ điển trang -> danh sách đích (nút cụt có danh sách rỗng).
    r: từ điển trang -> điểm cũ; hàm chỉ đọc r.
    """
    r_moi = {i: 0 for i in G}
    for j, dich in G.items():
        if dich:                                  # nút cụt không có đích
            phan = r[j] / len(dich)               # r_j / d_j
            for i in dich:                        # chia điểm
                r_moi[i] += phan
    return r_moi


def do_thay_doi(r, r_moi):
    """ĐỘ-THAY-ĐỔI: chuẩn l1 của r' - r."""
    return sum(abs(r_moi[i] - r[i]) for i in r)


def lap_luy_thua(G, tau, K, mot_vong=mot_vong, mot=Fraction(1)):
    """LẶP-LŨY-THỪA: trả (r, số vòng đã chạy).

    mot_vong là hàm con một vòng (G, r) -> r'; mot là số một của phép tính.
    """
    n = len(G)
    r = {i: mot / n for i in G}                   # khởi tạo
    for t in range(K):
        r_moi = mot_vong(G, r)                    # chia điểm
        delta = do_thay_doi(r, r_moi)             # đo thay đổi
        r = r_moi
        if delta <= tau:                          # dừng
            return r, t + 1
    return r, K


def tong_nut_cut(G, r):
    """TỔNG-NÚT-CỤT: tổng điểm trên các trang không có liên kết ra."""
    return sum(r[j] for j, dich in G.items() if not dich)


def mot_vong_dich_chuyen(G, r, beta):
    """MỘT-VÒNG-DỊCH-CHUYỂN: trả F(r) = beta * M_0 r + c."""
    n = len(G)
    delta = tong_nut_cut(G, r)                    # tổng nút cụt
    z = mot_vong(G, r)                            # chia điểm
    c = ((1 - beta) + beta * delta) * Fraction(1, n)   # phần chung
    return {i: beta * z[i] + c for i in G}


def pagerank(G, beta, tau, K, mot=Fraction(1)):
    """PAGERANK: LẶP-LŨY-THỪA với hàm con MỘT-VÒNG-DỊCH-CHUYỂN."""
    def mot_vong_beta(G, r):
        return mot_vong_dich_chuyen(G, r, beta)
    return lap_luy_thua(G, tau, K, mot_vong_beta, mot)


# ---------------------------------------------------------------------------
# Bộ đếm phép toán (không có trong ghi chú)
# ---------------------------------------------------------------------------

class DemPhepToan:
    """Đếm phép toán trên điểm, theo cặp (tên hàm, loại phép)."""

    def __init__(self):
        self.so = {}

    def ghi(self, phep):
        khung = sys._getframe(3)
        while khung.f_code.co_name.startswith("<"):   # bỏ qua <genexpr>, <dictcomp>
            khung = khung.f_back
        khoa = (khung.f_code.co_name, phep)
        self.so[khoa] = self.so.get(khoa, 0) + 1

    def lay(self, ham, phep=None):
        """Số phép loại phep trong hàm ham; phep=None: mọi loại cộng lại."""
        if phep is None:
            return sum(so for (h, _), so in self.so.items() if h == ham)
        return self.so.get((ham, phep), 0)

    def dat_lai(self):
        self.so = {}


class SoDem:
    """Một số (Fraction hoặc float) có ghi lại mọi phép toán vào bộ đếm."""

    __slots__ = ("v", "dem")

    def __init__(self, v, dem):
        self.v = v
        self.dem = dem

    def _bo(self, x):
        return x.v if isinstance(x, SoDem) else x

    def _ra(self, phep, v):
        self.dem.ghi(phep)
        return SoDem(v, self.dem)

    def _so(self, ket_qua):
        self.dem.ghi("so_sanh")
        return ket_qua

    def __add__(self, x):
        return self._ra("cong", self.v + self._bo(x))

    def __radd__(self, x):
        return self._ra("cong", self._bo(x) + self.v)

    def __sub__(self, x):
        return self._ra("tru", self.v - self._bo(x))

    def __rsub__(self, x):
        return self._ra("tru", self._bo(x) - self.v)

    def __mul__(self, x):
        return self._ra("nhan", self.v * self._bo(x))

    def __rmul__(self, x):
        return self._ra("nhan", self._bo(x) * self.v)

    def __truediv__(self, x):
        return self._ra("chia", self.v / self._bo(x))

    def __rtruediv__(self, x):
        return self._ra("chia", self._bo(x) / self.v)

    def __abs__(self):
        return self._ra("tri_tuyet_doi", abs(self.v))

    def __gt__(self, x):
        return self._so(self.v > self._bo(x))

    def __lt__(self, x):
        return self._so(self.v < self._bo(x))

    def __le__(self, x):
        return self._so(self.v <= self._bo(x))

    def __ge__(self, x):
        return self._so(self.v >= self._bo(x))

    def __eq__(self, x):
        return self.v == self._bo(x)

    def __hash__(self):
        return hash(self.v)

    def __float__(self):
        return float(self.v)

    def __repr__(self):
        return f"SoDem({self.v!r})"


def bo_dem(r):
    """Bỏ lớp SoDem khỏi các giá trị của một từ điển điểm."""
    return {i: (x.v if isinstance(x, SoDem) else x) for i, x in r.items()}


def in_diem(r, chu_so=None):
    """Chuỗi 'A=..., B=...' của một véc-tơ điểm; chu_so: số chữ số thập phân."""
    r = bo_dem(r)
    if chu_so is None:
        return ", ".join(f"{i}={x}" for i, x in r.items())
    return ", ".join(f"{i}={float(x):.{chu_so}f}" for i, x in r.items())
