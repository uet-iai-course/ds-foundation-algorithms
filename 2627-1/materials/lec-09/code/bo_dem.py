# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 09.

Các hàm và lớp của ghi chú được chạy nguyên thân; bộ đếm nằm trong đối số mà
chúng dùng hoặc trong một lớp con chỉ bọc phương thức:
- ham_dem: bọc một hàm băm h, mỗi lần gọi tăng "phép băm" (Thuật toán 09.9,
  09.24);
- các lớp ..._Dem trong flajolet_martin.py, ams.py, count_min.py, dgim.py,
  suy_giam.py ghi số biến mở, số ô được cộng, số lượt gộp, số thùng, số điểm
  lớn nhất vào một BoDem.
Lớp BoDem chép từ gói Bài 08.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from collections import Counter


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["phép băm"], ..."""

    def __str__(self):
        return ", ".join(f"{ten}: {so}" for ten, so in self.items())

    def ghi_lon_nhat(self, ten, gia_tri):
        """Giữ giá trị lớn nhất đã gặp dưới tên ten."""
        self[ten] = max(self[ten], gia_tri)


def ham_dem(h, bo_dem, ten="phép băm"):
    """Trả hàm như h, mỗi lần gọi tăng bo_dem[ten]."""
    def h_moi(*doi_so):
        bo_dem[ten] += 1
        return h(*doi_so)
    return h_moi
