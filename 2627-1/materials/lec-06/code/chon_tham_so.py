# -*- coding: utf-8 -*-
"""Chọn số dải và số hàng theo ngưỡng (Mục 3 của ghi chú).

Các hàm nguong_mot_nua (NGƯỠNG-MỘT-NỬA), chon_so_dai (CHỌN-SỐ-DẢI,
Thuật toán 06.13) và duong_xac_suat chép nguyên văn từ khối mã của Mục 3.2.
Các hàm còn lại là phần thêm của gói: xấp xỉ (1/b)^(1/r), bảng chạy tay của
Ví dụ 06.8, lựa chọn theo xấp xỉ, biến thể chỉ xét u <= t, kỳ vọng của K và Q
(Mệnh đề 06.14) bằng phân số.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from phan_dai import xac_suat_thanh_ung_vien


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def nguong_mot_nua(b, r):
    """NGƯỠNG-MỘT-NỬA: nghiệm s của P_{b,r}(s) = 1/2.

    P_{b,r}(s) = 1 - (1 - s**r)**b tăng ngặt trên [0, 1],
    nên nghiệm duy nhất là (1 - 2**(-1/b))**(1/r).
    """
    return (1.0 - 2.0 ** (-1.0 / b)) ** (1.0 / r)


def chon_so_dai(n, t):
    """CHỌN-SỐ-DẢI: cấu hình (b, r) với b * r = n có ngưỡng một nửa gần t nhất.

    Duyệt mọi ước r của n theo thứ tự tăng; khi hai cấu hình
    cách t bằng nhau, giữ cấu hình gặp trước (r nhỏ hơn).
    """
    tot_nhat, sai_lech = None, None
    for r in range(1, n + 1):
        if n % r != 0:                               # duyệt ước
            continue
        b = n // r
        u = nguong_mot_nua(b, r)                     # tính ngưỡng
        if sai_lech is None or abs(u - t) < sai_lech:
            tot_nhat, sai_lech = (b, r), abs(u - t)  # giữ cấu hình gần nhất
    return tot_nhat


def duong_xac_suat(b, r, cac_s):
    """Giá trị P_{b,r}(s) = 1 - (1 - s**r)**b tại từng s của cac_s."""
    return [1.0 - (1.0 - s ** r) ** b for s in cac_s]


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def xap_xi_nguong(b, r):
    """Xấp xỉ quen dùng (1/b)^(1/r) của ngưỡng một nửa; luôn lớn hơn s_{1/2} (Mệnh đề 06.12(c))."""
    return (1.0 / b) ** (1.0 / r)


def cac_cau_hinh(n):
    """Mọi cấu hình (b, r) với b * r = n, theo r tăng."""
    return [(n // r, r) for r in range(1, n + 1) if n % r == 0]


def bang_chon_so_dai(n, t):
    """Bảng của Ví dụ 06.8: (r, b, s_{1/2}, (1/b)^(1/r), |s_{1/2} - t|) cho mỗi ước r của n."""
    return [(r, b, nguong_mot_nua(b, r), xap_xi_nguong(b, r), abs(nguong_mot_nua(b, r) - t))
            for b, r in cac_cau_hinh(n)]


def chon_so_dai_theo_xap_xi(n, t):
    """Như chon_so_dai nhưng so (1/b)^(1/r) với t thay cho s_{1/2}."""
    return min(cac_cau_hinh(n), key=lambda br: (abs(xap_xi_nguong(*br) - t), br[1]))


def chon_so_dai_tranh_bo_sot(n, t):
    """Biến thể sau Thuật toán 06.13: chỉ xét cấu hình có s_{1/2} <= t; trả None nếu không có."""
    hop_le = [br for br in cac_cau_hinh(n) if nguong_mot_nua(*br) <= t]
    if not hop_le:
        return None
    return min(hop_le, key=lambda br: (t - nguong_mot_nua(*br), br[1]))


def ky_vong_K_Q(cac_s, b, r):
    """Mệnh đề 06.14: (E[K], E[Q]) = (tổng P_{b,r}(s), b * tổng s**r) trên các cặp.

    cac_s là danh sách Jaccard của mọi cặp; với Fraction kết quả là phân số đúng.
    """
    EK = sum(xac_suat_thanh_ung_vien(s, b, r) for s in cac_s)
    EQ = b * sum(s ** r for s in cac_s)
    return EK, EQ


if __name__ == "__main__":
    print("Ví dụ 06.7: P_{b,r}(s) với n = 100")
    for s in (0.3, 0.5, 0.8):
        P20, P10 = duong_xac_suat(20, 5, [s])[0], duong_xac_suat(10, 10, [s])[0]
        print(f"  s = {s}: P_20,5 = {P20:.6f}, P_10,10 = {P10:.6f}")
    print("Ví dụ 06.8: n = 12, t = 0.5")
    for r, b, u, xx, lech in bang_chon_so_dai(12, 0.5):
        print(f"  r = {r:2d}, b = {b:2d}: s_1/2 = {u:.4f}, (1/b)^(1/r) = {xx:.4f}, "
              f"|s_1/2 - t| = {lech:.4f}")
    print(f"  chon_so_dai(12, 0.5) = {chon_so_dai(12, 0.5)}; "
          f"theo xấp xỉ: {chon_so_dai_theo_xap_xi(12, 0.5)}")
    print(f"chon_so_dai(100, 0.5) = {chon_so_dai(100, 0.5)}, "
          f"chon_so_dai(100, 0.8) = {chon_so_dai(100, 0.8)}")
    cac_s = [Fraction(0), Fraction(1, 4), Fraction(2, 3), Fraction(0), Fraction(1, 3), Fraction(1, 5)]
    for b, r in [(2, 2), (4, 1)]:
        EK, EQ = ky_vong_K_Q(cac_s, b, r)
        print(f"Ví dụ 06.9, ({b}, {r}): E[Q] = {EQ} ≈ {float(EQ):.4f}, E[K] ≈ {float(EK):.4f}")
