# -*- coding: utf-8 -*-
"""Tính chữ ký bằng quét hàng và chữ ký theo nhóm hàng (Mục 5).

Các hàm cap_nhat_hang (CẬP-NHẬT-HÀNG), tinh_chu_ky (TÍNH-CHỮ-KÝ,
Thuật toán 05.23), tinh_chu_ky_theo_nhom (TÍNH-CHỮ-KÝ-THEO-NHÓM) và
uoc_luong_bo_vo_cuc (ƯỚC-LƯỢNG-BỎ-VÔ-CỰC, Thuật toán 05.29) chép nguyên văn
từ các khối mã của Mục 5.1 và Mục 5.4. Các hàm còn lại là phần thêm của gói:
SIG theo định nghĩa (Định nghĩa 05.22), bản có bộ đếm thao tác theo mô hình
của Mệnh đề 05.26 và Mệnh đề 05.30(d), kiểm tra song ánh (Mệnh đề 05.27),
vết từng lượt (Ví dụ 05.15, Bài tập 05.5), chữ ký chia nhóm theo giá trị băm và
kỳ vọng của ước lượng trên mọi song ánh (Mệnh đề 05.31).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math

from bo_dem import BoDem, SoDem, dem_ham, bo_boc


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 5.1 và Mục 5.4), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def cap_nhat_hang(SIG, v, K):
    """CẬP-NHẬT-HÀNG: SIG[i][c] = min(SIG[i][c], v[i]) với mọi c trong K."""
    for c in K:
        for i in range(len(v)):
            if v[i] < SIG[i][c]:               # giữ giá trị nhỏ hơn
                SIG[i][c] = v[i]


def tinh_chu_ky(hang, cac_f, C):
    """TÍNH-CHỮ-KÝ: ma trận n x C, SIG[i][c] = min f_i(r) trên các hàng r của cột c.

    hang: danh sách (r, K), K là các cột có ô 1 ở hàng r (biểu diễn theo hàng).
    cac_f: n hàm băm hàng; cột không có ô 1 nào giữ math.inf.
    """
    n = len(cac_f)
    SIG = [[math.inf] * C for _ in range(n)]   # khởi tạo +vô cực
    for r, K in hang:
        v = [f(r) for f in cac_f]              # băm hàng: một lần mỗi hàng
        cap_nhat_hang(SIG, v, K)               # giữ giá trị nhỏ hơn
    return SIG                                 # trả chữ ký


def tinh_chu_ky_theo_nhom(hang, f, m, n, C):
    """TÍNH-CHỮ-KÝ-THEO-NHÓM: một hàm băm f; tọa độ i lấy giá trị nhỏ nhất trên nhóm hàng thứ i.

    Nhóm i gồm các hàng r có r // m == i, với 0 <= i < n.
    """
    SIG = [[math.inf] * C for _ in range(n)]   # khởi tạo +vô cực
    for r, K in hang:
        i = r // m                             # chọn nhóm
        v = f(r)                               # băm hàng: một phép băm
        for c in K:
            if v < SIG[i][c]:                  # giữ giá trị nhỏ hơn
                SIG[i][c] = v
    return SIG                                 # trả chữ ký


def uoc_luong_bo_vo_cuc(a, b):
    """ƯỚC-LƯỢNG-BỎ-VÔ-CỰC: tỷ lệ trùng trên các tọa độ có ít nhất một giá trị hữu hạn."""
    xet = [(x, y) for x, y in zip(a, b)
           if x != math.inf or y != math.inf]  # bỏ tọa độ rỗng
    if not xet:
        return None                            # không tọa độ nào có thông tin
    return sum(1 for x, y in xet if x == y) / len(xet)   # đếm trùng


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def sig_theo_dinh_nghia(M, cac_f):
    """SIG(i, c) = min{f_i(r) : M(r, c) = 1}, math.inf khi cột rỗng (Định nghĩa 05.22)."""
    R, C = len(M), len(M[0])
    return [[min((f(r) for r in range(R) if M[r][c] == 1), default=math.inf)
             for c in range(C)] for f in cac_f]


def cot(SIG, c):
    """Chữ ký của cột c (đếm từ 0): cột c của ma trận SIG."""
    return [hang_i[c] for hang_i in SIG]


def tinh_chu_ky_co_dem(hang, cac_f, C):
    """Chạy tinh_chu_ky, đếm theo mô hình của Thuật toán 05.23.

    Bộ đếm: "khởi tạo" (nC ô), "băm" (số lần gọi f_i), "phép so" (bước giữ
    giá trị nhỏ hơn, mỗi lần một phép so v[i] < SIG[i][c]). Trả (SIG, bộ đếm).
    """
    bo_dem = BoDem()
    cac_f_dem = [dem_ham(f, bo_dem, "băm", boc_ket_qua=True) for f in cac_f]
    SIG = tinh_chu_ky(hang, cac_f_dem, C)
    bo_dem["khởi tạo"] = len(SIG) * C
    return bo_boc(SIG), bo_dem


def hang_tu_ma_tran_co_dem(M, bo_dem):
    """Đọc từng ô của ma trận đầy đủ M để lập K(r) (Mệnh đề 05.26(b)); đếm "đọc ô"."""
    hang = []
    for r, dong in enumerate(M):
        K = []
        for c, o in enumerate(dong):
            bo_dem["đọc ô"] += 1
            if o == 1:
                K.append(c)
        if K:
            hang.append((r, K))
    return hang


def tinh_chu_ky_theo_nhom_co_dem(hang, f, m, n, C):
    """Chạy tinh_chu_ky_theo_nhom, đếm khởi tạo, phép băm và phép so (Mệnh đề 05.30(d))."""
    bo_dem = BoDem()
    SIG = tinh_chu_ky_theo_nhom(hang, dem_ham(f, bo_dem, "băm", boc_ket_qua=True), m, n, C)
    bo_dem["khởi tạo"] = n * C
    return bo_boc(SIG), bo_dem


def vet_tinh_chu_ky(hang, cac_f, C):
    """Vết của TÍNH-CHỮ-KÝ: danh sách (r, v, K, SIG sau lượt), như bảng của Ví dụ 05.15.

    Thêm số phép so làm đổi giá trị của ô (Bài tập 05.5(c)).
    """
    n = len(cac_f)
    SIG = [[math.inf] * C for _ in range(n)]
    vet, so_lan_doi = [], 0
    for r, K in hang:
        v = [f(r) for f in cac_f]
        truoc = [list(h) for h in SIG]
        cap_nhat_hang(SIG, v, K)
        so_lan_doi += sum(1 for i in range(n) for c in K if SIG[i][c] != truoc[i][c])
        vet.append((r, v, K, [list(h) for h in SIG]))
    return vet, so_lan_doi


def la_hoan_vi(alpha, beta, R):
    """(alpha r + beta) mod R có là song ánh trên {0, ..., R - 1} không, xét mọi giá trị."""
    return len({(alpha * r + beta) % R for r in range(R)}) == R


def thu_tu_cam_sinh(f, phan_tu):
    """Sắp các phần tử theo f(mã hàng) tăng dần; f phải là song ánh."""
    return [u for _, u in sorted((f(r), u) for r, u in enumerate(phan_tu))]


def doi_ve_phan_tu(hang_sig, f, phan_tu):
    """Đổi một hàng của SIG (giá trị f nhỏ nhất) về phần tử có giá trị f đó."""
    nguoc = {f(r): u for r, u in enumerate(phan_tu)}
    return [nguoc.get(x, x) for x in hang_sig]


def tinh_chu_ky_theo_gia_tri(hang, f, m, n, C):
    """Chữ ký theo nhóm, bước chọn nhóm i = f(r) // m thay cho r // m (Mệnh đề 05.31).

    f: song ánh trên {0, ..., n*m - 1}; các bước khác như tinh_chu_ky_theo_nhom.
    """
    SIG = [[math.inf] * C for _ in range(n)]
    for r, K in hang:
        v = f(r)
        i = v // m                             # chọn nhóm theo giá trị băm
        for c in K:
            if v < SIG[i][c]:
                SIG[i][c] = v
    return SIG


def ky_vong_theo_moi_song_anh(hang, R, m, n, C, cap, chon_theo_gia_tri):
    """Kỳ vọng chính xác của uoc_luong_bo_vo_cuc trên mọi cặp trong cap khi f chọn đều
    trong R! song ánh; chon_theo_gia_tri=False chia nhóm theo mã hàng (Thuật toán 05.29),
    True chia theo giá trị băm (Mệnh đề 05.31). Trả danh sách phân số theo thứ tự của cap;
    None khi có song ánh làm ước lượng không xác định.
    """
    from fractions import Fraction
    from itertools import permutations
    ham = tinh_chu_ky_theo_gia_tri if chon_theo_gia_tri else tinh_chu_ky_theo_nhom
    tong = [Fraction(0)] * len(cap)
    so_song_anh = 0
    for gia_tri in permutations(range(R)):
        SIG = ham(hang, gia_tri.__getitem__, m, n, C)
        so_song_anh += 1
        for k, (a, b) in enumerate(cap):
            x, y = [h[a] for h in SIG], [h[b] for h in SIG]
            xet = [(p, q) for p, q in zip(x, y) if p != math.inf or q != math.inf]
            if not xet:
                return None
            tong[k] += Fraction(sum(1 for p, q in xet if p == q), len(xet))
    return [t / so_song_anh for t in tong]


if __name__ == "__main__":
    from du_lieu import hang_bon_tap, ba_ham_bam_hang, PHAN_TU, tap_tam_hang, hang_tu_tap

    hang = hang_bon_tap()
    f1, f2, f3 = ba_ham_bam_hang()
    print(f"Biểu diễn theo hàng của bốn tập: {hang}")
    print("Ví dụ 05.14: thứ tự cảm sinh")
    for ten, f in (("f1", f1), ("f2", f2)):
        print(f"  {ten}: giá trị {[f(r) for r in range(5)]}, thứ tự {thu_tu_cam_sinh(f, PHAN_TU)}")
    print("Ví dụ 05.15: vết TÍNH-CHỮ-KÝ")
    vet, _ = vet_tinh_chu_ky(hang, [f1, f2], 4)
    for r, v, K, SIG in vet:
        print(f"  r = {r} ({PHAN_TU[r]}), v = {tuple(v)}, K = {K}: SIG = {SIG}")
    SIG, dem = tinh_chu_ky_co_dem(hang, [f1, f2], 4)
    print(f"  SIG = {SIG}; {dem}")
    print(f"  đổi về phần tử: {doi_ve_phan_tu(SIG[0], f1, PHAN_TU)}, {doi_ve_phan_tu(SIG[1], f2, PHAN_TU)}")
    print("Ví dụ 05.17: tám hàng, hai nhóm, f(r) = (3r + 1) mod 8")
    f = lambda r: (3 * r + 1) % 8
    SIG = tinh_chu_ky_theo_nhom(hang_tu_tap(tap_tam_hang(), 8), f, 4, 2, 3)
    print(f"  tinh_chu_ky_theo_nhom = {SIG}")
    for c1, c2 in ((0, 1), (0, 2), (1, 2)):
        print(f"  S{c1 + 1}, S{c2 + 1}: ước lượng {uoc_luong_bo_vo_cuc(cot(SIG, c1), cot(SIG, c2))}")
