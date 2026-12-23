# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 10.

Các hàm và lớp của ghi chú được chạy nguyên thân; bộ đếm nằm ngoài chúng:
- dem_trong_mo_dun: tạm thay một số hàm của một mô-đun bằng bản bọc, mỗi lần
  gọi tăng bo_dem[tên hàm] (đếm LẤY-ĐỈNH, ĐẨY-VÀO của Thuật toán 10.14,
  NÚT-CUỐI-KHỐI, ĐỔI-NÚT của Thuật toán 10.23);
- các hàm ..._co_dem trong huffman.py, huffman_thich_nghi.py, ma_so_nguyen.py
  ghi số lượt, số bit, số lượt chuẩn hóa vào một BoDem.
Lớp BoDem chép từ gói Bài 09.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import contextlib
from collections import Counter


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["lay_dinh"], ..."""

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
