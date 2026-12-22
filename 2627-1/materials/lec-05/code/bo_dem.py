# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 05.

Các hàm của ghi chú được chạy nguyên thân; bộ đếm nằm trong dữ liệu truyền
vào chúng:
- ChuoiDem: chuỗi đếm số lần cắt cửa sổ và số ký tự được cắt (Thuật toán 05.5);
- TapDem: tập đếm số phép kiểm tra thuộc tập `u in S` (Thuật toán 05.14);
- SoDem: số đếm số phép so `<` (bước giữ giá trị nhỏ hơn của Thuật toán 05.23, 05.29);
- dem_ham: bọc một hàm (hàm băm g, hàm băm hàng f_i) để đếm số lần gọi.
Mỗi bộ đếm ghi vào một đối tượng BoDem theo tên thao tác.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from collections import Counter


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["cắt cửa sổ"], ..."""

    def __str__(self):
        return ", ".join(f"{ten}: {so}" for ten, so in self.items())


class ChuoiDem(str):
    """Chuỗi đếm phép cắt D[j:j + k]: một cửa sổ, k ký tự đọc."""

    def __new__(cls, gia_tri, bo_dem):
        doi_tuong = super().__new__(cls, gia_tri)
        doi_tuong.bo_dem = bo_dem
        return doi_tuong

    def __getitem__(self, chi_so):
        ket_qua = str.__getitem__(self, chi_so)
        if isinstance(chi_so, slice):
            self.bo_dem["cắt cửa sổ"] += 1
            self.bo_dem["ký tự đọc"] += len(ket_qua)
        return ket_qua


class TapDem(set):
    """Tập đếm phép kiểm tra thuộc tập `u in S`."""

    def __init__(self, phan_tu, bo_dem):
        super().__init__(phan_tu)
        self.bo_dem = bo_dem

    def __contains__(self, u):
        self.bo_dem["kiểm tra thuộc tập"] += 1
        return set.__contains__(self, u)


class SoDem:
    """Số nguyên đếm phép so `<`; so được với số, với math.inf và với SoDem khác."""

    def __init__(self, gia_tri, bo_dem):
        self.gia_tri = gia_tri
        self.bo_dem = bo_dem

    @staticmethod
    def _gia_tri(x):
        return x.gia_tri if isinstance(x, SoDem) else x

    def __lt__(self, khac):
        self.bo_dem["phép so"] += 1
        return self.gia_tri < self._gia_tri(khac)

    def __gt__(self, khac):
        self.bo_dem["phép so"] += 1
        return self.gia_tri > self._gia_tri(khac)

    def __eq__(self, khac):
        return self.gia_tri == self._gia_tri(khac)

    def __hash__(self):
        return hash(self.gia_tri)

    def __repr__(self):
        return repr(self.gia_tri)


def dem_ham(f, bo_dem, ten, boc_ket_qua=False):
    """Trả hàm như f, mỗi lần gọi tăng bo_dem[ten]; boc_ket_qua=True bọc kết quả bằng SoDem."""
    def f_dem(*doi_so):
        bo_dem[ten] += 1
        y = f(*doi_so)
        return SoDem(y, bo_dem) if boc_ket_qua else y
    return f_dem


def bo_boc(SIG):
    """Đổi ma trận có phần tử SoDem về ma trận số thường."""
    return [[SoDem._gia_tri(x) for x in hang] for hang in SIG]
