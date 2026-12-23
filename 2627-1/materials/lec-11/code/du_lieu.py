# -*- coding: utf-8 -*-
"""Dữ liệu nhỏ của các ví dụ trong ghi chú Bài 11.

- CHUOI_LZ77: aacaacabcabaaac (Mục 1.2, Mục 2), n = 15;
- CHUOI_TU_DIEN: aabaacabcabcb (Mục 3, Mục 6), n = 13;
- CHUOI_WED: " WED WE WEE WEB WET" của Bài tập 11.3 (Nelson và Gailly 1996, Chương 9),
  dấu cách là ký tự " ";
- KHOI_CHEETAH: khối 8 x 8 của ảnh CHEETAH.GS (Nelson và Gailly 1996, Hình 11.9),
  dùng ở Ví dụ 11.8, 11.9, 11.10;
- HANG_TAI_TAO: hàng 0 của khối tái tạo với q = 2 (ví dụ sau Định nghĩa 11.1);
- BANG_NG: số byte và sai số RMS của CHEETAH.GS, CLOWN.GS ở tám hệ số chất lượng
  (Ví dụ 11.2, Nelson và Gailly 1996, Hình 11.14);
- anh_mau(m_h, m_w, hat_giong): ảnh xám sinh bằng mã, biến thiên chậm cộng nhiễu nhỏ,
  dùng để chạy cả đường ống nén theo khối.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import random

CHUOI_LZ77 = "aacaacabcabaaac"
CHUOI_TU_DIEN = "aabaacabcabcb"
CHUOI_WED = " WED WE WEE WEB WET"

KHOI_CHEETAH = [
    [140, 144, 147, 140, 140, 155, 179, 175],
    [144, 152, 140, 147, 140, 148, 167, 179],
    [152, 155, 136, 167, 163, 162, 152, 172],
    [168, 145, 156, 160, 152, 155, 136, 160],
    [162, 148, 156, 148, 140, 136, 147, 162],
    [147, 167, 140, 155, 155, 140, 136, 162],
    [136, 156, 123, 167, 162, 144, 140, 147],
    [148, 155, 136, 155, 152, 147, 147, 136],
]
HANG_TAI_TAO = [142, 143, 155, 141, 133, 154, 179, 179]

# q -> (byte CHEETAH.GS, RMS CHEETAH.GS, byte CLOWN.GS, RMS CLOWN.GS)
BANG_NG = {
    1: (27809, 4.3, 20835, 3.7),
    2: (18367, 6.9, 14243, 5.6),
    3: (14084, 8.6, 11323, 6.9),
    4: (11731, 9.9, 9674, 7.9),
    5: (10232, 10.9, 8636, 8.6),
    10: (7167, 13.6, 6355, 10.9),
    15: (6074, 15.2, 5513, 12.3),
    25: (5094, 17.4, 4811, 14.1),
}


def anh_mau(m_h, m_w, hat_giong=0, nhieu=3):
    """Ảnh xám m_h x m_w: tổng vài sóng cosine chậm quanh 128, cộng nhiễu nguyên trong
    [-nhieu; nhieu], cắt về [0; 255]."""
    rng = random.Random(hat_giong)
    song = [(rng.uniform(20, 60), rng.uniform(0.02, 0.15), rng.uniform(0.02, 0.15), rng.uniform(0, 6.3))
            for _ in range(3)]
    return [[min(255, max(0, round(128 + sum(a * math.cos(fx * i + fy * j + ph) for a, fx, fy, ph in song)
                                   + rng.randint(-nhieu, nhieu))))
             for j in range(m_w)] for i in range(m_h)]
