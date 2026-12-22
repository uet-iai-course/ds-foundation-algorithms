# -*- coding: utf-8 -*-
"""Phép lặp lũy thừa, bù nút cụt và PageRank có bước dịch chuyển (Mục 2, 3).

Tên hàm ứng với tên thủ tục trong mã giả của ghi chú Bài 03:
mot_vong = MỘT-VÒNG, do_thay_doi = ĐỘ-THAY-ĐỔI, lap_luy_thua = LẶP-LŨY-THỪA
(Thuật toán 03.6); tong_nut_cut = TỔNG-NÚT-CỤT, mot_vong_bu = MỘT-VÒNG-BÙ
(Mục 3.1); mot_vong_dich_chuyen = MỘT-VÒNG-DỊCH-CHUYỂN, pagerank = PAGERANK
(Thuật toán 03.12). Bảy hàm này chép nguyên văn từ các khối mã của ghi chú.

Bộ đếm: lớp SoDem bọc một số (Fraction hoặc float) và ghi mỗi phép toán số
học vào một DemPhepToan, theo tên hàm đang chạy. Truyền điểm, beta và số
một dưới dạng SoDem thì các hàm trên đếm được mà không phải sửa thân hàm.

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


def mot_vong_bu(G, r):
    """MỘT-VÒNG-BÙ: trả M_bar r = M_0 r + delta * u."""
    n = len(G)
    delta = tong_nut_cut(G, r)                    # tổng nút cụt
    r_moi = mot_vong(G, r)                        # chia điểm
    return {i: r_moi[i] + delta * Fraction(1, n) for i in G}   # bù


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
    """Đếm phép toán số học trên điểm, theo cặp (tên hàm, loại phép)."""

    def __init__(self):
        self.so = {}

    def ghi(self, phep):
        khung = sys._getframe(3)
        while khung.f_code.co_name.startswith("<"):   # bỏ qua <genexpr>, <dictcomp>
            khung = khung.f_back
        khoa = (khung.f_code.co_name, phep)
        self.so[khoa] = self.so.get(khoa, 0) + 1

    def lay(self, ham, phep):
        return self.so.get((ham, phep), 0)

    def dat_lai(self):
        self.so = {}


class SoDem:
    """Một số thực (Fraction hoặc float) có ghi lại mọi phép toán vào bộ đếm."""

    __slots__ = ("v", "dem")

    def __init__(self, v, dem):
        self.v = v
        self.dem = dem

    def _bo(self, x):
        return x.v if isinstance(x, SoDem) else x

    def _ra(self, phep, v):
        self.dem.ghi(phep)
        return SoDem(v, self.dem)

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

    def __le__(self, x):
        return self.v <= self._bo(x)

    def __lt__(self, x):
        return self.v < self._bo(x)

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


if __name__ == "__main__":
    from fractions import Fraction as _F
    from do_thi import do_thi_bon_trang, bien_the_c_cut, bien_the_bay_c, do_thi_duong_ba_trang

    G = do_thi_bon_trang()
    print("Ví dụ 03.6: phép lặp lũy thừa trên bốn trang, số học chính xác")
    r = {i: _F(1, 4) for i in G}
    for t in range(1, 4):
        r_moi = mot_vong(G, r)
        print(f"  t = {t}: {in_diem(r_moi)}   Delta = {do_thay_doi(r, r_moi)}")
        r = r_moi
    r, so_vong = lap_luy_thua(G, _F(1, 1000), 100)
    print(f"  tau = 1/1000: dừng sau {so_vong} vòng, {in_diem(r)}")
    print("Ví dụ 03.10, Ví dụ 03.11: PageRank với beta = 0.8, số thực, tau = 1e-8")
    for ten, ham in (("bốn trang", do_thi_bon_trang), ("biến thể C cụt", bien_the_c_cut),
                     ("biến thể bẫy C", bien_the_bay_c), ("đồ thị đường ba trang", do_thi_duong_ba_trang)):
        r, so_vong = pagerank(ham(), 0.8, 1e-8, 100, 1.0)
        print(f"  {ten}: {so_vong} vòng, {in_diem(r, 9)}")
