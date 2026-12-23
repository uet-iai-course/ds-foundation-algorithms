# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 11.

Các hàm của ghi chú được chạy nguyên thân; bộ đếm nằm ngoài chúng:
- dem_trong_mo_dun: tạm thay một số hàm của một mô-đun bằng bản bọc, mỗi lần
  gọi tăng bo_dem[tên hàm] (đếm TRA-CON, THÊM-NÚT của Thuật toán 11.12);
- SoDem: số thực ghi mỗi phép nhân có nó tham gia vào một BoDem, để đếm phép
  nhân của DCT-KHỐI, NHÂN-MA-TRẬN khi khối đầu vào gồm các SoDem;
- dem_phep_so (lz77.py), dem_lz78 (lz78.py), vet_ma_hoa_lzw (lzw.py) đếm phép so, phép tra.
Lớp BoDem và dem_trong_mo_dun chép từ gói Bài 10.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import contextlib
from collections import Counter


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["phép nhân"], ..."""

    def __str__(self):
        return ", ".join(f"{ten}: {so}" for ten, so in self.items())

    def ghi_lon_nhat(self, ten, gia_tri):
        """Giữ giá trị lớn nhất đã gặp dưới tên ten."""
        self[ten] = max(self[ten], gia_tri)


@contextlib.contextmanager
def dem_trong_mo_dun(mo_dun, ten_ham, bo_dem):
    """Trong khối with, mỗi lần một hàm có tên trong ten_ham của mo_dun được gọi
    (kể cả từ hàm khác của mo_dun), bo_dem[tên] tăng 1."""
    cu = {ten: getattr(mo_dun, ten) for ten in ten_ham}

    def boc(ten, h):
        def h_moi(*doi_so):
            bo_dem[ten] += 1
            return h(*doi_so)
        return h_moi

    try:
        for ten, h in cu.items():
            setattr(mo_dun, ten, boc(ten, h))
        yield bo_dem
    finally:
        for ten, h in cu.items():
            setattr(mo_dun, ten, h)


class SoDem(float):
    """Số thực mang theo một BoDem; mỗi phép nhân có một toán hạng SoDem tăng
    bo_dem["phép nhân"], và kết quả cộng, trừ, nhân lại là SoDem."""

    def __new__(cls, gia_tri, bo_dem):
        so = super().__new__(cls, gia_tri)
        so.bo_dem = bo_dem
        return so

    def __mul__(self, khac):
        self.bo_dem["phép nhân"] += 1
        return SoDem(float(self) * float(khac), self.bo_dem)

    __rmul__ = __mul__

    def __add__(self, khac):
        return SoDem(float(self) + float(khac), self.bo_dem)

    __radd__ = __add__

    def __sub__(self, khac):
        return SoDem(float(self) - float(khac), self.bo_dem)

    def __rsub__(self, khac):
        return SoDem(float(khac) - float(self), self.bo_dem)


def khoi_dem(A, bo_dem):
    """Khối A với mọi phần tử đổi thành SoDem dùng chung bo_dem."""
    return [[SoDem(a, bo_dem) for a in hang] for hang in A]
