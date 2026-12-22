# -*- coding: utf-8 -*-
"""Bộ đếm thao tác cho gói thực hành Bài 07.

Các hàm của ghi chú được chạy nguyên thân; bộ đếm nằm trong dữ liệu hoặc
trong các tên toàn cục mà hàm dùng:
- kc_dem: bọc hàm khoảng cách kc(q, v) để đếm "phép đo" (Thuật toán 07.8, 07.13);
- MathDem: thay mô-đun math trong một mô-đun của gói, đếm mỗi lần gọi
  math.dist là một "phép đo" (Thuật toán 07.2);
- HeapqDem: thay mô-đun heapq, đếm "thao tác heap" (chèn, thay gốc, lấy ra);
- BangDem: bảng tra mà mỗi lần đọc một ô T[j][i] tăng "phép tra"
  (Thuật toán 07.27, 07.32);
- va: tạm thay các tên toàn cục của một mô-đun, trả lại khi xong.
Mỗi bộ đếm ghi vào một đối tượng BoDem theo tên thao tác. Lớp BoDem chép từ
gói Bài 05.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import heapq
import math
from collections import Counter
from contextlib import contextmanager


class BoDem(Counter):
    """Số lần của mỗi loại thao tác, theo tên: bo_dem["phép đo"], ..."""

    def __str__(self):
        return ", ".join(f"{ten}: {so}" for ten, so in self.items())


def kc_dem(kc, bo_dem, ten="phép đo"):
    """Trả hàm khoảng cách như kc, mỗi lần gọi tăng bo_dem[ten]."""
    def kc_moi(q, v):
        bo_dem[ten] += 1
        return kc(q, v)
    return kc_moi


class MathDem:
    """Thay cho mô-đun math: math.dist tăng bo_dem["phép đo"]; tên khác chuyển cho math."""

    def __init__(self, bo_dem):
        self.bo_dem = bo_dem

    def dist(self, a, b):
        self.bo_dem["phép đo"] += 1
        return math.dist(a, b)

    def __getattr__(self, ten):
        return getattr(math, ten)


class HeapqDem:
    """Thay cho mô-đun heapq: mỗi lần chèn, thay gốc, lấy ra tăng bo_dem[...]."""

    def __init__(self, bo_dem):
        self.bo_dem = bo_dem

    def heappush(self, H, x):
        self.bo_dem["heap: chèn"] += 1
        heapq.heappush(H, x)

    def heapreplace(self, H, x):
        self.bo_dem["heap: thay gốc"] += 1
        return heapq.heapreplace(H, x)

    def heappop(self, H):
        self.bo_dem["heap: lấy ra"] += 1
        return heapq.heappop(H)

    def heapify(self, H):
        heapq.heapify(H)


class HangDem(list):
    """Một hàng của bảng tra; mỗi lần đọc một ô hang[i] tăng bo_dem["phép tra"]."""

    def __init__(self, gia_tri, bo_dem):
        super().__init__(gia_tri)
        self.bo_dem = bo_dem

    def __getitem__(self, chi_so):
        if isinstance(chi_so, int):
            self.bo_dem["phép tra"] += 1
        return list.__getitem__(self, chi_so)


def BangDem(T, bo_dem):
    """Bảng tra T với mỗi hàng là một HangDem dùng chung bo_dem."""
    return [HangDem(hang, bo_dem) for hang in T]


@contextmanager
def va(mo_dun, **thay):
    """Tạm đặt mo_dun.ten = gia_tri cho mọi cặp trong thay; trả lại giá trị cũ khi ra khỏi khối with."""
    cu = {ten: getattr(mo_dun, ten) for ten in thay}
    for ten, gia_tri in thay.items():
        setattr(mo_dun, ten, gia_tri)
    try:
        yield
    finally:
        for ten, gia_tri in cu.items():
            setattr(mo_dun, ten, gia_tri)
