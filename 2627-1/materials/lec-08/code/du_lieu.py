# -*- coding: utf-8 -*-
"""Dữ liệu nhỏ của các ví dụ trong ghi chú Bài 08.

- dong_cam_bien: dòng 1, 5, 2, 7, 4, 0, 3, 5 của Ví dụ 08.1, 08.2;
- nam_bo, MA_TEN: năm bộ (người dùng, truy vấn, thời điểm) của Mục 1.4 và mã
  số An 7, Bình 4, Chi 1 của họ h_omega (Mục 2.2);
- dong_bay_phan_tu: dòng a, x, c, y, z, k, c của Ví dụ 08.9, 08.10;
- tap_11_bit, truy_van_11_bit: S = {25, 159, 585} và dòng truy vấn 118, 29, 159
  của Ví dụ 08.4, 08.12, 08.13.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

MA_TEN = {'An': 7, 'Bình': 4, 'Chi': 1}


def dong_cam_bien():
    """Dòng số của Ví dụ 08.1 (MMDS Hình 4.1, tr.132)."""
    return [1, 5, 2, 7, 4, 0, 3, 5]


def nam_bo():
    """Năm bộ (người dùng, truy vấn, thời điểm) đến ở r = 1, ..., 5 (Mục 1.4)."""
    return [('An', 'đồ thị', 1), ('Bình', 'lọc', 2), ('An', 'đệ quy', 3),
            ('An', 'đồ thị', 4), ('Chi', 'lọc', 5)]


def dong_bay_phan_tu():
    """Dòng a, x, c, y, z, k, c (Ví dụ 08.9); hai chữ c là hai phần tử khác nhau."""
    return list('axcyzkc')


def tap_11_bit():
    """Tập S của Ví dụ 08.4, 08.12."""
    return [25, 159, 585]


def truy_van_11_bit():
    """Dòng truy vấn của Ví dụ 08.4, 08.13."""
    return [118, 29, 159]
