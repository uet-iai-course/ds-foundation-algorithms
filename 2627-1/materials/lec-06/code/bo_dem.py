# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 06.

Các hàm của ghi chú được chạy nguyên thân; bộ đếm nằm trong dữ liệu truyền
vào chúng:
- HangDem: một hàng của ma trận chữ ký, đếm số ô được đọc (bước lập khóa của
  Thuật toán 06.6);
- TapDem: tập đếm số lần tính giao `S & T`, tức số lần tính Jaccard trong
  bước xác minh;
- SoDem: số thực đếm phép nhân và phép cộng khi tính tích vô hướng
  (bước tích vô hướng của Thuật toán 06.31);
- dem_ham: bọc một hàm của họ để đếm số lần tính hàm (Thuật toán 06.23).
Mỗi bộ đếm ghi vào một đối tượng BoDem theo tên thao tác. Lớp BoDem chép từ
gói Bài 05.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from collections import Counter


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["đọc ô chữ ký"], ..."""

    def __str__(self):
        return ", ".join(f"{ten}: {so}" for ten, so in self.items())


class HangDem(list):
    """Hàng của ma trận chữ ký; mỗi lần đọc một ô `hang[c]` tăng bộ đếm."""

    def __init__(self, gia_tri, bo_dem):
        super().__init__(gia_tri)
        self.bo_dem = bo_dem

    def __getitem__(self, chi_so):
        if isinstance(chi_so, int):
            self.bo_dem["đọc ô chữ ký"] += 1
        return list.__getitem__(self, chi_so)


def sig_co_dem(SIG, bo_dem):
    """Ma trận chữ ký với mỗi hàng là một HangDem dùng chung bo_dem."""
    return [HangDem(hang, bo_dem) for hang in SIG]


class TapDem(set):
    """Tập đếm phép giao `S & T`: mỗi phép giao là một lần tính Jaccard."""

    def __init__(self, phan_tu, bo_dem):
        super().__init__(phan_tu)
        self.bo_dem = bo_dem

    def __and__(self, khac):
        self.bo_dem["tính Jaccard"] += 1
        return set(self) & set(khac)

    def __or__(self, khac):
        return set(self) | set(khac)


class SoDem(float):
    """Số thực đếm phép nhân và phép cộng; kết quả của phép tính vẫn là SoDem."""

    def __new__(cls, gia_tri, bo_dem):
        doi_tuong = super().__new__(cls, gia_tri)
        doi_tuong.bo_dem = bo_dem
        return doi_tuong

    def __mul__(self, khac):
        self.bo_dem["phép nhân"] += 1
        return SoDem(float(self) * float(khac), self.bo_dem)

    __rmul__ = __mul__

    def __add__(self, khac):
        self.bo_dem["phép cộng"] += 1
        return SoDem(float(self) + float(khac), self.bo_dem)

    __radd__ = __add__


def dem_ham(h, bo_dem, ten="tính hàm"):
    """Trả hàm như h, mỗi lần gọi tăng bo_dem[ten]."""
    def h_dem(x):
        bo_dem[ten] += 1
        return h(x)
    return h_dem
