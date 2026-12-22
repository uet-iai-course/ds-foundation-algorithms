# -*- coding: utf-8 -*-
"""HITS: điểm uy tín và điểm trung tâm (Mục 6).

Tên hàm ứng với tên thủ tục trong mã giả của ghi chú Bài 04
(Thuật toán 04.24): luot_uy_tin = LƯỢT-UY-TÍN, luot_trung_tam =
LƯỢT-TRUNG-TÂM, chuan_hoa_max = CHUẨN-HÓA-MAX, do_thay_doi_max =
ĐỘ-THAY-ĐỔI-MAX, hits = HITS. Năm hàm này chép nguyên văn từ khối mã của
Mục 6.3. Tham số mot chọn kiểu số: Fraction(1) cho số học chính xác, 1.0
cho số thực dấu phẩy động.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction


def luot_uy_tin(G, h):
    """LƯỢT-UY-TÍN: a_j = tổng h_i trên các liên kết i -> j."""
    a = {j: 0 for j in G}
    for i, dich in G.items():
        for j in dich:
            a[j] += h[i]
    return a


def luot_trung_tam(G, a):
    """LƯỢT-TRUNG-TÂM: h_i = tổng a_j trên các liên kết i -> j."""
    return {i: sum(a[j] for j in dich) for i, dich in G.items()}


def chuan_hoa_max(z):
    """CHUẨN-HÓA-MAX: chia mọi thành phần cho thành phần lớn nhất (cần mu > 0)."""
    mu = max(z.values())
    return {i: z_i / mu for i, z_i in z.items()}


def do_thay_doi_max(h, h_moi):
    """ĐỘ-THAY-ĐỔI-MAX: max_i |h'_i - h_i|."""
    return max(abs(h_moi[i] - h[i]) for i in h)


def hits(G, tau, K, mot=Fraction(1)):
    """HITS: trả (h, a, số vòng đã chạy)."""
    h = {i: mot for i in G}                                  # khởi tạo
    for t in range(K):
        a = chuan_hoa_max(luot_uy_tin(G, h))                 # lượt uy tín
        h_moi = chuan_hoa_max(luot_trung_tam(G, a))          # lượt trung tâm
        delta = do_thay_doi_max(h, h_moi)                    # đo thay đổi
        h = h_moi
        if delta <= tau:                                     # dừng
            return h, a, t + 1
    return h, a, K


if __name__ == "__main__":
    from do_thi import do_thi_nam_trang, do_thi_bon_trang
    from ham_bai_03 import in_diem

    G = do_thi_nam_trang()
    print("Ví dụ 04.13: HITS trên đồ thị năm trang, số học chính xác")
    for K in (1, 2, 3):
        h, a, _ = hits(G, 0, K)
        print(f"  vòng {K}: a = ({in_diem(a)})")
        print(f"          h = ({in_diem(h)})")
    h, a, so_vong = hits(G, 1e-3, 100, 1.0)
    print(f"  số thực, tau = 0.001: {so_vong} vòng, h = ({in_diem(h, 4)})")
    h, a, so_vong = hits(do_thi_bon_trang(), 1e-3, 100, 1.0)
    print(f"Đồ thị bốn trang, tau = 0.001: {so_vong} vòng, h = ({in_diem(h, 4)}), a = ({in_diem(a, 4)})")
