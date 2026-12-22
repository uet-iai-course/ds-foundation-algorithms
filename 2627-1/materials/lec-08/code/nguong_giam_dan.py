# -*- coding: utf-8 -*-
"""Mẫu theo khóa với ngưỡng giảm dần dưới ngân sách G (Mục 3.1).

Các hàm ha_nguong, lay_mau_nguong_giam (HẠ-NGƯỠNG, LẤY-MẪU-NGƯỠNG-GIẢM,
Thuật toán 08.13) chép nguyên văn từ khối mã của Mục 3.1; chúng dùng lại
trich_khoa và so_nguong của Mục 2.3. Các hàm còn lại là phần thêm của gói:
vết từng bộ (Ví dụ 08.8, Bài tập 08.5), xác suất có mặt của mỗi khóa theo thứ
tự các giá trị băm (bảng sáu thứ tự sau Mệnh đề 08.14), bản có bộ đếm.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import itertools
from fractions import Fraction

from bo_dem import BoDem, ham_dem
from lay_mau_theo_khoa import so_nguong, trich_khoa


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.1), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def ha_nguong(W, h, G, tau):
    """HẠ-NGƯỠNG: khi W có hơn G bộ, bỏ mọi bộ mang giá trị băm lớn nhất c, đặt tau = c - 1."""
    while len(W) > G:
        c = max(h(trich_khoa(x)) for x in W)
        W = [x for x in W if h(trich_khoa(x)) != c]
        tau = c - 1
    return W, tau


def lay_mau_nguong_giam(dong, h, b, G):
    """LẤY-MẪU-NGƯỠNG-GIẢM: mẫu theo khóa với ngưỡng tau giảm dần, không quá G bộ."""
    W, tau = [], b - 1
    for x in dong:
        if so_nguong(trich_khoa(x), h, tau + 1):   # h(kappa) <= tau
            W.append(x)
            W, tau = ha_nguong(W, h, G, tau)   # không ghi thì |W| không đổi, không cần hạ
    return W, tau


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def vet_nguong_giam(dong, h, b, G):
    """Vết của Thuật toán 08.13: mỗi hàng (r, khóa, tau trước, ghi?, các c bị loại, khóa trong W, tau sau)."""
    W, tau, vet = [], b - 1, []
    for r, x in enumerate(dong, start=1):
        tau_truoc = tau
        ghi = so_nguong(trich_khoa(x), h, tau + 1)
        cac_c = []
        if ghi:
            W.append(x)
            while len(W) > G:                      # cùng các bước của HẠ-NGƯỠNG, ghi lại mỗi c
                c = max(h(trich_khoa(y)) for y in W)
                W = [y for y in W if h(trich_khoa(y)) != c]
                tau = c - 1
                cac_c.append(c)
        vet.append((r, trich_khoa(x), tau_truoc, ghi, cac_c, [trich_khoa(y) for y in W], tau))
    return vet


def dung_dinh_nghia(dong_da_doc, h, tau):
    """Vế phải của Mệnh đề 08.14: các bộ đã đọc có h(khóa) <= tau."""
    return [x for x in dong_da_doc if h(trich_khoa(x)) <= tau]


def xac_suat_co_mat(dong, b, G):
    """Liệt kê mọi gán giá trị băm khác nhau cho các khóa trong {0, ..., b-1}.

    Trả (xác suất có mặt của mỗi khóa dạng Fraction, từ điển thứ tự tăng -> tập khóa của mẫu cuối).
    """
    cac_khoa = sorted({trich_khoa(x) for x in dong})
    co_mat = {k: 0 for k in cac_khoa}
    theo_thu_tu, so_gan = {}, 0
    for gia_tri in itertools.permutations(range(b), len(cac_khoa)):
        bang = dict(zip(cac_khoa, gia_tri))
        W, _ = lay_mau_nguong_giam(dong, bang.__getitem__, b, G)
        mau = frozenset(trich_khoa(x) for x in W)
        thu_tu = tuple(sorted(cac_khoa, key=bang.__getitem__))
        assert theo_thu_tu.setdefault(thu_tu, mau) == mau   # mẫu cuối chỉ phụ thuộc thứ tự
        for k in mau:
            co_mat[k] += 1
        so_gan += 1
    return {k: Fraction(v, so_gan) for k, v in co_mat.items()}, theo_thu_tu


def lay_mau_nguong_giam_co_dem(dong, h, b, G):
    """Chạy lay_mau_nguong_giam với h có đếm."""
    dem = BoDem()
    W, tau = lay_mau_nguong_giam(dong, ham_dem(h, dem), b, G)
    return W, tau, dem


if __name__ == "__main__":
    from du_lieu import nam_bo
    from lay_mau_theo_khoa import h_omega

    for G in (3, 2, 4):
        print(f"G = {G}:")
        for hang in vet_nguong_giam(nam_bo(), h_omega(3), 10, G):
            print("  ", hang)
    xs, thu_tu = xac_suat_co_mat(nam_bo(), 10, 3)
    print("Xác suất có mặt với G = 3:", {k: str(v) for k, v in xs.items()})
    for t, mau in sorted(thu_tu.items()):
        print("  ", ", ".join(t), "->", sorted(mau))
