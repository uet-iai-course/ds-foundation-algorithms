# -*- coding: utf-8 -*-
"""Phân dải chữ ký và xác minh (Mục 2 của ghi chú).

Các hàm khoa_dai (KHÓA-DẢI), lap_thung (LẬP-THÙNG), phat_cap (PHÁT-CẶP),
xac_minh (XÁC-MINH) và phan_dai_va_xac_minh (PHÂN-DẢI-VÀ-XÁC-MINH,
Thuật toán 06.6) chép nguyên văn từ khối mã của Mục 2.2. Các hàm còn lại là
phần thêm của gói: Jaccard bằng phân số, xác suất thành ứng viên P_{b,r}(s)
(Định lý 06.8), vết từng lượt chèn (Ví dụ 06.4), bản có bộ đếm (Ví dụ 06.6)
và hai biến thể sai của bảng thùng dùng trong câu hỏi tự kiểm tra Mục 2.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from bo_dem import BoDem, TapDem, sig_co_dem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def khoa_dai(SIG, j, c, r):
    """KHÓA-DẢI: khóa dải (j, z) của cột c ở dải j.

    SIG: danh sách n hàng, mỗi hàng C giá trị.
    j, c đếm từ 0; dải j gồm các hàng j*r, ..., j*r + r - 1.
    z là tuple nên dùng được làm khóa của dict.
    """
    z = tuple(SIG[j * r + i][c] for i in range(r))   # lập khóa
    return (j, z)


def lap_thung(SIG, j, r):
    """LẬP-THÙNG: dict từ khóa dải đến danh sách cột của dải j.

    dict so khóa đầy đủ (j, z), không chỉ mã băm của khóa.
    """
    B = {}
    for c in range(len(SIG[0])):
        k = khoa_dai(SIG, j, c, r)
        if k not in B:
            B[k] = []
        B[k].append(c)                               # chèn thùng
    return B


def phat_cap(B, ung_vien):
    """PHÁT-CẶP: đưa mọi cặp c < c' chung một danh sách vào ung_vien.

    ung_vien là set nên cặp đã có không được thêm lần nữa.
    Trả số lượt phát của bảng B.
    """
    Q = 0
    for L in B.values():
        for a in range(len(L)):
            for e in range(a + 1, len(L)):
                ung_vien.add((L[a], L[e]))           # phát cặp, khử lặp
                Q += 1
    return Q


def xac_minh(ung_vien, S, t):
    """XÁC-MINH: giữ các ứng viên có Jaccard trên tập gốc >= t.

    S: danh sách các set khác rỗng; S[c] là tập của cột c.
    """
    R_mu = set()
    for (c, c2) in ung_vien:
        sim = len(S[c] & S[c2]) / len(S[c] | S[c2])
        if sim >= t:                                 # xác minh
            R_mu.add((c, c2))
    return R_mu


def phan_dai_va_xac_minh(SIG, S, b, r, t):
    """PHÂN-DẢI-VÀ-XÁC-MINH: trả (tập ứng viên, tập kết quả, Q).

    SIG có đúng n = b * r hàng; mỗi dải dùng một dict riêng.
    """
    assert len(SIG) == b * r
    ung_vien = set()
    Q = 0
    for j in range(b):
        B = lap_thung(SIG, j, r)
        Q += phat_cap(B, ung_vien)
    return ung_vien, xac_minh(ung_vien, S, t), Q


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def jaccard(S, T):
    """Jaccard |S ∩ T| / |S ∪ T| dưới dạng phân số; S ∪ T khác rỗng."""
    return Fraction(len(S & T), len(S | T))


def xac_suat_thanh_ung_vien(s, b, r):
    """P_{b,r}(s) = 1 - (1 - s**r)**b (Định lý 06.8); s là Fraction thì kết quả đúng."""
    return 1 - (1 - s ** r) ** b


def xac_suat_bo_sot(s, b, r):
    """(1 - s**r)**b: xác suất cặp có Jaccard s không thành ứng viên (Hệ quả 06.9)."""
    return (1 - s ** r) ** b


def moi_cap_dat_nguong(S, t):
    """R_t: mọi cặp (c, c2), c < c2, có Jaccard >= t, tính bằng cách xét mọi cặp."""
    C = len(S)
    return {(c, c2) for c in range(C) for c2 in range(c + 1, C) if jaccard(S[c], S[c2]) >= t}


def vet_lap_thung(SIG, b, r):
    """Vết của Ví dụ 06.4: mỗi lượt chèn một dòng (dải, cột, bộ, thùng của dải sau lượt).

    Dải, cột in theo chỉ số của ghi chú (đếm từ 1); thùng ghi cột đếm từ 1.
    """
    dong = []
    for j in range(b):
        B = {}
        for c in range(len(SIG[0])):
            k = khoa_dai(SIG, j, c, r)
            B.setdefault(k, []).append(c)
            dong.append((j + 1, c + 1, k[1], {k2[1]: [x + 1 for x in L] for k2, L in B.items()}))
    return dong


def phan_dai_va_xac_minh_co_dem(SIG, S, b, r, t):
    """Chạy phan_dai_va_xac_minh trên dữ liệu bọc bộ đếm.

    Đếm ô chữ ký được đọc (HangDem) và số lần tính Jaccard (TapDem); số lượt
    chèn thùng bằng số ô đọc chia r, vì mỗi lần KHÓA-DẢI đọc đúng r ô.
    Trả (tập ứng viên, tập kết quả, Q, bộ đếm).
    """
    bo_dem = BoDem()
    ung_vien, R_mu, Q = phan_dai_va_xac_minh(sig_co_dem(SIG, bo_dem),
                                             [TapDem(T, bo_dem) for T in S], b, r, t)
    bo_dem["chèn thùng"] = bo_dem["đọc ô chữ ký"] // r
    bo_dem["phát cặp"] = Q
    return ung_vien, R_mu, Q, bo_dem


def so_phep_so_tron(A, B):
    """Số phép so của thủ tục trộn (Bổ đề 01.13) trên hai danh sách tăng ngặt."""
    i = e = so = 0
    while i < len(A) and e < len(B):
        so += 1
        if A[i] == B[e]:
            i, e = i + 1, e + 1
        elif A[i] < B[e]:
            i += 1
        else:
            e += 1
    return so


def lap_thung_bo_chi_so_dai(SIG, b, r):
    """Biến thể sai (câu hỏi tự kiểm tra 1, Mục 2): mọi dải chung một bảng, khóa chỉ là bộ z."""
    B = {}
    for j in range(b):
        for c in range(len(SIG[0])):
            z = khoa_dai(SIG, j, c, r)[1]                # bỏ chỉ số dải j
            B.setdefault(z, []).append(c)
    return B


def lap_thung_theo_ma_bam(SIG, j, r, ma_bam):
    """Biến thể sai (câu hỏi tự kiểm tra 2, Mục 2): bảng chỉ so mã băm ma_bam(khóa)."""
    B = {}
    for c in range(len(SIG[0])):
        B.setdefault(ma_bam(khoa_dai(SIG, j, c, r)), []).append(c)
    return B


if __name__ == "__main__":
    from du_lieu import SIG_BON_HANG, bon_tap_dac_trung

    S = bon_tap_dac_trung()
    print("Ví dụ 06.4: b = 2, r = 2, t = 1/2")
    for dai, cot, z, thung in vet_lap_thung(SIG_BON_HANG, 2, 2):
        print(f"  dải {dai}, cột {cot}, bộ {z}: thùng {thung}")
    for b, r in [(2, 2), (4, 1)]:
        ung_vien, R_mu, Q, bo_dem = phan_dai_va_xac_minh_co_dem(SIG_BON_HANG, S, b, r, 0.5)
        print(f"b = {b}, r = {r}: ứng viên {sorted(ung_vien)}, kết quả {sorted(R_mu)}, "
              f"Q = {Q}, K = {len(ung_vien)}; {bo_dem}")
    print("(cột đếm từ 0: cặp (0, 3) là cặp (1, 4) của ghi chú)")
