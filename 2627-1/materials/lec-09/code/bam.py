# -*- coding: utf-8 -*-
"""Hàm băm cho các phép kiểm và mô phỏng của gói Bài 09.

- ham_ly_tuong: hàm băm theo mô hình băm lý tưởng (Định nghĩa 09.7): mỗi
  phần tử mới nhận L bit rút đều, độc lập; cùng phần tử nhận lại cùng giá trị;
- ham_blake2b: hàm băm cụ thể hashlib.blake2b có hạt giống, cắt còn L bit;
- ham_o_ngau_nhien: hàm phần tử -> {0, ..., m-1} rút đều từ họ mọi hàm, một
  họ băm phổ dụng (Định nghĩa 09.22);
- moi_ham: liệt kê mọi hàm từ một tập hữu hạn vào {0, ..., m-1}, để tính
  đúng xác suất trên họ đó.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import hashlib
import itertools


def ham_ly_tuong(L, rng):
    """Hàm phần tử -> số nguyên L bit; giá trị của phần tử mới rút bằng rng.getrandbits(L)."""
    bang = {}

    def h(x):
        if x not in bang:
            bang[x] = rng.getrandbits(L)
        return bang[x]
    return h


def ham_blake2b(L, hat_giong):
    """Hàm phần tử -> số nguyên L bit (L <= 64) từ blake2b với khóa là hạt giống."""
    khoa = str(hat_giong).encode()

    def h(x):
        bam = hashlib.blake2b(str(x).encode(), digest_size=8, key=khoa).digest()
        return int.from_bytes(bam, "big") >> (64 - L)
    return h


def ham_o_ngau_nhien(m, rng):
    """Hàm phần tử -> {0, ..., m-1}; giá trị của phần tử mới rút đều bằng rng."""
    bang = {}

    def h(x):
        if x not in bang:
            bang[x] = rng.randrange(m)
        return bang[x]
    return h


def moi_ham(tap, m):
    """Liệt kê mọi hàm tap -> {0, ..., m-1}, mỗi hàm là một dict."""
    tap = list(tap)
    for gia_tri in itertools.product(range(m), repeat=len(tap)):
        yield dict(zip(tap, gia_tri))
