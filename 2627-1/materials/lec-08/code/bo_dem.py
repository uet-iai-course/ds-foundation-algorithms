# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 08.

Các hàm của ghi chú được chạy nguyên thân; bộ đếm nằm trong đối số mà hàm dùng:
- ham_dem: bọc một hàm băm h, mỗi lần gọi tăng "phép băm" (Thuật toán 08.9,
  08.13, 08.23, 08.24);
- MangDem: mảng bit mà mỗi lần đọc B[c] tăng "đọc bit", mỗi lần ghi B[c] tăng
  "ghi bit" (Thuật toán 08.23, 08.24);
- BoSinhDem: bọc một bộ sinh số, mỗi lần randint tăng "phép rút"
  (Thuật toán 08.16).
Mỗi bộ đếm ghi vào một đối tượng BoDem theo tên thao tác. Lớp BoDem chép từ
gói Bài 07.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from collections import Counter


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["phép băm"], ..."""

    def __str__(self):
        return ", ".join(f"{ten}: {so}" for ten, so in self.items())


def ham_dem(h, bo_dem, ten="phép băm"):
    """Trả hàm như h, mỗi lần gọi tăng bo_dem[ten]."""
    def h_moi(*doi_so):
        bo_dem[ten] += 1
        return h(*doi_so)
    return h_moi


class MangDem(list):
    """Mảng bit; đọc một ô tăng bo_dem["đọc bit"], ghi một ô tăng bo_dem["ghi bit"]."""

    def __init__(self, gia_tri, bo_dem):
        super().__init__(gia_tri)
        self.bo_dem = bo_dem

    def __getitem__(self, c):
        if isinstance(c, int):
            self.bo_dem["đọc bit"] += 1
        return list.__getitem__(self, c)

    def __setitem__(self, c, gia_tri):
        if isinstance(c, int):
            self.bo_dem["ghi bit"] += 1
        list.__setitem__(self, c, gia_tri)


class BoSinhDem:
    """Bọc bộ sinh rng; mỗi lần randint tăng bo_dem["phép rút"]."""

    def __init__(self, rng, bo_dem):
        self.rng = rng
        self.bo_dem = bo_dem

    def randint(self, thap, cao):
        self.bo_dem["phép rút"] += 1
        return self.rng.randint(thap, cao)
