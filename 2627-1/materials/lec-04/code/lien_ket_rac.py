# -*- coding: utf-8 -*-
"""Cụm thao túng, TrustRank và khối lượng rác (Mục 4, 5).

Tên hàm ứng với tên thủ tục trong mã giả của ghi chú Bài 04:
trustrank = TRUSTRANK (Thuật toán 04.16), khoi_luong_rac = KHỐI-LƯỢNG-RÁC
(Thuật toán 04.20); hai hàm chép nguyên văn từ khối mã của Mục 4.3 và
Mục 5. Các hàm diem_trang_dich, ba_so_hang và trustrank_trang_dich tính
công thức đóng của Mệnh đề 04.12, Hệ quả 04.13 và Mệnh đề 04.17; đó là phần
thêm của gói.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from ham_bai_03 import pagerank
from pagerank_chu_de import pagerank_theo_chu_de


def trustrank(G, T, beta, tau, K, mot=Fraction(1)):
    """TRUSTRANK: PageRank theo chủ đề với v đều trên tập tin cậy T."""
    v_T = {i: (mot if i in T else 0 * mot) / len(T) for i in G}  # tập tin cậy
    return pagerank_theo_chu_de(G, beta, v_T, tau, K)   # lan tin cậy


def khoi_luong_rac(G, T, beta, tau, K, mot=Fraction(1)):
    """KHỐI-LƯỢNG-RÁC: trả s với s_i = 1 - rho_i / r_i."""
    r, _ = pagerank(G, beta, tau, K, mot)                 # PageRank
    rho, _ = trustrank(G, T, beta, tau, K, mot)           # TrustRank
    return {i: 1 - rho[i] / r[i] for i in G}              # so sánh


# ---------------------------------------------------------------------------
# Công thức đóng (phần thêm của gói)
# ---------------------------------------------------------------------------

def diem_trang_dich(x, m, n, beta):
    """Mệnh đề 04.12: trả (y, p), điểm trang đích và điểm một trang hỗ trợ."""
    b = (1 - beta) / n
    y = (x + beta * m * b + b) / (1 - beta ** 2)          # (c)
    p = beta * y / m + b                                  # (a)
    return y, p


def ba_so_hang(x, m, n, beta):
    """Hệ quả 04.13: ba số hạng của y (đóng góp từ ngoài, trang hỗ trợ, trang đích)."""
    return (x / (1 - beta ** 2), beta / (1 + beta) * Fraction(m) / n,
            1 / (n * (1 + beta)))


def trustrank_trang_dich(x_rho, m, beta):
    """Mệnh đề 04.17: trả (y_rho, p_rho) khi T không chứa trang nào của cụm."""
    y_rho = x_rho / (1 - beta ** 2)                       # (b)
    return y_rho, beta * y_rho / m                        # (a)


if __name__ == "__main__":
    from do_thi import do_thi_bay_trang
    from ham_bai_03 import in_diem

    G = do_thi_bay_trang()
    B45 = Fraction(4, 5)
    print("Đồ thị bảy trang, beta = 4/5, thứ tự A, B, C, D, Y, P1, P2")
    r, so_vong = pagerank(G, 0.8, 1e-12, 1000, 1.0)
    print(f"  PageRank ({so_vong} vòng):  {in_diem(r, 3)}")
    for T in ({"B", "D"}, {"B"}, {"C"}):
        rho, so_vong = trustrank(G, T, 0.8, 1e-12, 1000, 1.0)
        s = khoi_luong_rac(G, T, 0.8, 1e-12, 1000, 1.0)
        ten = "{" + ", ".join(sorted(T)) + "}"
        print(f"  T = {ten}: TrustRank ({so_vong} vòng): {in_diem(rho, 3)}")
        print(f"  {' ' * len(ten)}      khối lượng rác:        {in_diem(s, 2)}")
    x = B45 * Fraction(1, 2) * Fraction(19, 203)
    print(f"Mệnh đề 04.12 với x = {x}, m = 2, n = 7: (y, p) = {diem_trang_dich(x, 2, 7, B45)}")
