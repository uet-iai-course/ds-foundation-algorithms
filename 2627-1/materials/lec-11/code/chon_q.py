# -*- coding: utf-8 -*-
"""Chọn hệ số chất lượng theo ngưỡng sai số (Mục 5.2).

CHỌN-HỆ-SỐ (Thuật toán 11.34) chép nguyên văn từ khối mã của Mục 5.2. Phần thêm của gói:
- q_beta: q lớn nhất có beta(q) + 1/2 <= epsilon;
- chon_theo_bang: chạy chon_he_so trên bảng số đo của Ví dụ 11.2, với "nén thử" là tra
  bảng, và đếm số lần thử;
- chon_tren_anh: chạy chon_he_so trên một ảnh thật với đường ống của nen_khoi.py và
  DCT dạng ma trận.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from bien_doi_ma_tran import dct_ma_tran, idct_ma_tran
from nen_khoi import beta, do_sai_so, giai_nen_anh, nen_anh


# ---------------------------------------------------------------------------
# Hàm của ghi chú (Mục 5.2), giữ nguyên thân
# ---------------------------------------------------------------------------

def chon_he_so(x, epsilon, ung_vien, nen_anh, giai_nen_anh, do_sai_so):
    """CHỌN-HỆ-SỐ: thử q giảm dần, trả (q, dòng nén) đầu tiên đạt ngưỡng.

    nen_anh, giai_nen_anh, do_sai_so là ba hàm của đường ống nén theo khối.
    """
    for q in sorted(ung_vien, reverse=True):
        dong = nen_anh(x, q)                          # nén thử
        if do_sai_so(x, giai_nen_anh(dong)) <= epsilon:   # đo sai số
            return q, dong
    raise ValueError("không q nào trong tập ứng viên đạt ngưỡng")


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def q_beta(epsilon, q_toi_da=100):
    """q lớn nhất trong 1..q_toi_da có beta(q) + 1/2 <= epsilon, hoặc None."""
    dat = [q for q in range(1, q_toi_da + 1) if beta(q) + 0.5 <= epsilon]
    return max(dat) if dat else None


def chon_theo_bang(bang, cot_byte, cot_rms, epsilon, ung_vien):
    """Chạy chon_he_so với bảng {q: số đo}: dòng nén của q là q, sai số tra ở cột cot_rms.
    Trả (q, số byte, danh sách các q đã thử)."""
    da_thu = []

    def nen(_x, q):
        da_thu.append(q)
        return q

    q, _ = chon_he_so(None, epsilon, ung_vien, nen, lambda dong: dong,
                      lambda _x, dong: bang[dong][cot_rms])
    return q, bang[q][cot_byte], da_thu


def chon_tren_anh(x, epsilon, ung_vien):
    """Chạy chon_he_so trên ảnh x với NÉN-ẢNH, GIẢI-NÉN-ẢNH dùng DCT dạng ma trận.
    Trả (q, dòng nén, danh sách (q, sai số) đã thử)."""
    da_thu = []

    def do(x_, y):
        e = do_sai_so(x_, y)
        da_thu.append(e)
        return e

    q, dong = chon_he_so(x, epsilon, set(ung_vien),
                         lambda x_, q_: nen_anh(x_, q_, dct_ma_tran),
                         lambda d: giai_nen_anh(d, idct_ma_tran), do)
    return q, dong, list(zip(sorted(set(ung_vien), reverse=True), da_thu))


if __name__ == "__main__":
    from du_lieu import BANG_NG, anh_mau
    Q = [1, 2, 3, 4, 5, 10, 15, 25]
    for ten, cb, cr in (("CHEETAH.GS", 0, 1), ("CLOWN.GS", 2, 3)):
        q, so_byte, da_thu = chon_theo_bang(BANG_NG, cb, cr, 10, Q)
        print(f"Ví dụ 11.11, {ten}: q = {q} sau {len(da_thu)} lần thử, {so_byte} byte")
    x = anh_mau(32, 48, hat_giong=1, nhieu=24)
    q, dong, da_thu = chon_tren_anh(x, 8, Q + [q_beta(8)])
    print("Ảnh mẫu 32 x 48, epsilon = 8:", [(q_, round(e, 2)) for q_, e in da_thu], "-> q =", q,
          ";", len(dong[3]), "bit")
