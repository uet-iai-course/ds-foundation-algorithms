# -*- coding: utf-8 -*-
"""PageRank theo chủ đề và trả lời truy vấn bằng các véc-tơ chủ đề (Mục 2, 3).

Tên hàm ứng với tên thủ tục trong mã giả của ghi chú Bài 04:
mot_vong_theo_chu_de = MỘT-VÒNG-THEO-CHỦ-ĐỀ, pagerank_theo_chu_de =
PAGERANK-THEO-CHỦ-ĐỀ (Thuật toán 04.4), hai hàm chép nguyên văn từ khối mã
của Mục 2.3; tra_loi_truy_van = TRẢ-LỜI-TRUY-VẤN (Thuật toán 04.9), phần
thêm của gói. Các hàm con tong_nut_cut, mot_vong, do_thay_doi của Bài 03
nằm trong ham_bai_03.py.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from ham_bai_03 import tong_nut_cut, mot_vong, do_thay_doi


def mot_vong_theo_chu_de(G, r, beta, v):
    """MỘT-VÒNG-THEO-CHỦ-ĐỀ: trả F_v(r) = beta * M_bar r + (1 - beta) * v.

    v: từ điển trang -> trọng số dịch chuyển, có mặt mọi trang của G.
    """
    n = len(G)
    delta = tong_nut_cut(G, r)                    # tổng nút cụt
    z = mot_vong(G, r)                            # chia điểm
    e = beta * delta * Fraction(1, n)             # phần bù
    he_so = 1 - beta
    return {i: beta * z[i] + e + he_so * v[i]     # dịch chuyển
            for i in G}


def pagerank_theo_chu_de(G, beta, v, tau, K):
    """PAGERANK-THEO-CHỦ-ĐỀ: trả (r, số vòng đã chạy)."""
    r = dict(v)                                   # khởi tạo
    for t in range(K):
        r_moi = mot_vong_theo_chu_de(G, r, beta, v)
        delta = do_thay_doi(r, r_moi)             # đo thay đổi
        r = r_moi
        if delta <= tau:                          # dừng
            return r, t + 1
    return r, K


# ---------------------------------------------------------------------------
# Phần thêm của gói (không có khối mã trong ghi chú)
# ---------------------------------------------------------------------------

def phan_phoi_deu(G, S, mot=1):
    """v_S: phân phối đều trên tập S, có mặt mọi trang của G (Định nghĩa 04.1)."""
    return {i: (mot if i in S else 0 * mot) / len(S) for i in G}


def tra_loi_truy_van(R, w, C):
    """TRẢ-LỜI-TRUY-VẤN: ghép rồi xếp hạng các trang ứng viên.

    R: danh sách k véc-tơ tính trước (từ điển trang -> điểm); w: k trọng số;
    C: các trang ứng viên. Trả danh sách (trang, s_i) theo s giảm dần;
    hai trang bằng điểm giữ thứ tự trong C.
    """
    s = {}
    for i in C:                                   # ghép: k phép nhân, k - 1 phép cộng
        tong = w[0] * R[0][i]
        for k in range(1, len(w)):
            tong = tong + w[k] * R[k][i]
        s[i] = tong
    return sorted(s.items(), key=lambda cap: cap[1], reverse=True)   # xếp hạng


if __name__ == "__main__":
    from fractions import Fraction
    from do_thi import do_thi_bon_trang
    from ham_bai_03 import in_diem

    G = do_thi_bon_trang()
    v = phan_phoi_deu(G, {"B", "D"}, Fraction(1))
    print("Ví dụ 04.4: PageRank theo chủ đề trên bốn trang, S = {B, D}, beta = 4/5")
    r = dict(v)
    for t in range(4):
        r_moi = mot_vong_theo_chu_de(G, r, Fraction(4, 5), v)
        print(f"  r^{t + 1}: {in_diem(r_moi)}   Delta_{t} = {do_thay_doi(r, r_moi)}")
        r = r_moi
    r, so_vong = pagerank_theo_chu_de(G, Fraction(4, 5), v, Fraction(1, 10), 10)
    print(f"  tau = 1/10: dừng sau {so_vong} vòng, {in_diem(r)}")
    v_thuc = phan_phoi_deu(G, {"B", "D"}, 1.0)
    for tau in (1e-3, 1e-8):
        r, so_vong = pagerank_theo_chu_de(G, 0.8, v_thuc, tau, 100)
        print(f"  số thực, tau = {tau:g}: {so_vong} vòng, {in_diem(r, 6)}")
    print("Ví dụ 04.7: ghép hai véc-tơ chủ đề với w = (1/2, 1/2)")
    R1 = dict(zip("ABCD", (Fraction(12, 35), Fraction(16, 105), Fraction(37, 105), Fraction(16, 105))))
    R2 = dict(zip("ABCD", (Fraction(9, 35), Fraction(59, 210), Fraction(19, 105), Fraction(59, 210))))
    for trang, s in tra_loi_truy_van([R1, R2], [Fraction(1, 2), Fraction(1, 2)], "ABCD"):
        print(f"  {trang}: {s} = {float(s):.3f}")
