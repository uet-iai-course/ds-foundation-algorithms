# -*- coding: utf-8 -*-
"""Độ đo khoảng cách, họ nhạy cảm và hai phép ghép (Mục 4 của ghi chú).

Các hàm rut_ham (RÚT-HÀM), khoa_ho (KHÓA-HỌ), tao_ung_vien_theo_ho
(TẠO-ỨNG-VIÊN-THEO-HỌ, Thuật toán 06.23), ghep_dong_thoi và ghep_it_nhat_mot
chép nguyên văn từ khối mã của Mục 4.3; tao_ung_vien_theo_ho dùng lại
phat_cap của phan_dai.py. Các hàm còn lại là phần thêm của gói: bốn độ đo
(Định nghĩa 06.16, 06.18, 06.19, Mệnh đề 06.17), họ MinHash rút từ hoán vị,
họ rút lần lượt từ một danh sách hàm cố định, quyết định của hai thứ tự ghép
trên bảng 0/1 (Ví dụ 06.13), bộ tham số sau ghép (Mệnh đề 06.24), khoảng cách
chỉnh sửa và dãy con chung dài nhất (Đọc thêm).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math

from bo_dem import BoDem, dem_ham
from du_lieu import minhash
from phan_dai import jaccard, phat_cap


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def rut_ham(rut, b, r):
    """RÚT-HÀM: bảng F gồm b nhóm, mỗi nhóm r hàm rút độc lập từ họ.

    rut(): mỗi lần gọi trả một hàm mới của họ (với tham số ngẫu nhiên
    riêng, như một hoán vị hay một pháp tuyến). F được rút một lần
    và dùng chung cho mọi điểm.
    """
    F = []
    for j in range(b):
        F.append([rut() for i in range(r)])          # rút hàm
    return F


def khoa_ho(x, j, F):
    """KHÓA-HỌ: khóa (j, h_{j,1}(x), ..., h_{j,r}(x)) của điểm x ở nhóm j.

    Hai điểm cùng khóa khi và chỉ khi trùng ở cả r hàm của nhóm j:
    đây là phép ghép đồng thời bậc r.
    """
    return (j,) + tuple(h(x) for h in F[j])          # lập khóa


def tao_ung_vien_theo_ho(X, rut, b, r, d, d1):
    """TẠO-ỨNG-VIÊN-THEO-HỌ: trả (tập ứng viên, tập kết quả, Q).

    X: danh sách C điểm; d: hàm khoảng cách; d1: ngưỡng gần.
    Thân vòng theo c là LẬP-THÙNG với KHÓA-HỌ thay cho KHÓA-DẢI;
    hợp ứng viên qua các nhóm là phép ghép ít nhất một bậc b.
    """
    F = rut_ham(rut, b, r)
    ung_vien, Q = set(), 0
    for j in range(b):
        B = {}
        for c in range(len(X)):
            k = khoa_ho(X[c], j, F)
            B.setdefault(k, []).append(c)            # chèn thùng
        Q += phat_cap(B, ung_vien)                   # phát cặp, khử lặp
    R_mu = {(c, c2) for (c, c2) in ung_vien
            if d(X[c], X[c2]) <= d1}                 # xác minh
    return ung_vien, R_mu, Q


def ghep_dong_thoi(p, r):
    """Xác suất trùng sau phép ghép đồng thời bậc r: p**r."""
    return p ** r


def ghep_it_nhat_mot(p, b):
    """Xác suất trùng sau phép ghép ít nhất một bậc b: 1 - (1 - p)**b."""
    return 1.0 - (1.0 - p) ** b


# ---------------------------------------------------------------------------
# Phần thêm của gói: độ đo khoảng cách
# ---------------------------------------------------------------------------

def d_q(x, y, q):
    """Khoảng cách L_q (Định nghĩa 06.16); q = math.inf cho L_vô cực."""
    hieu = [abs(a - e) for a, e in zip(x, y)]
    if q == math.inf:
        return max(hieu)
    return sum(t ** q for t in hieu) ** (1.0 / q)


def tich_vo_huong(x, y):
    return sum(a * e for a, e in zip(x, y))


def goc(x, y):
    """Khoảng cách góc theta(x, y) bằng radian (Định nghĩa 06.18); x, y khác 0."""
    cos = tich_vo_huong(x, y) / math.sqrt(tich_vo_huong(x, x) * tich_vo_huong(y, y))
    return math.acos(max(-1.0, min(1.0, cos)))


def d_hamming(x, y):
    """Số vị trí khác nhau của hai véc-tơ bit (Định nghĩa 06.19); nhận chuỗi hay dãy."""
    return sum(1 for a, e in zip(x, y) if a != e)


def d_jaccard(S, T):
    """Khoảng cách Jaccard 1 - SIM(S, T) (Mệnh đề 06.17), dạng phân số."""
    return 1 - jaccard(S, T)


# ---------------------------------------------------------------------------
# Phần thêm của gói: các họ dùng làm tham số rut
# ---------------------------------------------------------------------------

def ho_minhash(phan_tu, rng):
    """Trả rut(): mỗi lần gọi rút một hoán vị đều của phan_tu và trả hàm S -> MinHash."""
    def rut():
        pi = list(phan_tu)
        rng.shuffle(pi)
        return lambda S: minhash(S, pi)
    return rut


def ho_tu_danh_sach(cac_ham):
    """Trả rut() lấy lần lượt các hàm của danh sách; dùng để chạy với hàm cố định."""
    con_lai = iter(cac_ham)
    return lambda: next(con_lai)


def tao_ung_vien_theo_ho_co_dem(X, rut, b, r, d, d1):
    """Chạy tao_ung_vien_theo_ho với mỗi hàm rút ra được bọc để đếm số lần tính hàm."""
    bo_dem = BoDem()
    ung_vien, R_mu, Q = tao_ung_vien_theo_ho(X, lambda: dem_ham(rut(), bo_dem), b, r, d, d1)
    return ung_vien, R_mu, Q, bo_dem


# ---------------------------------------------------------------------------
# Phần thêm của gói: hai thứ tự ghép và bộ tham số
# ---------------------------------------------------------------------------

def nhan_thu_tu_1(cac_nhom):
    """Đồng thời trong nhóm, ít nhất một giữa các nhóm: có nhóm toàn số 1."""
    return any(all(o == "1" for o in nhom) for nhom in cac_nhom)


def nhan_thu_tu_2(cac_nhom):
    """Ít nhất một trong nhóm, đồng thời giữa các nhóm: mọi nhóm có số 1."""
    return all(any(o == "1" for o in nhom) for nhom in cac_nhom)


def xac_suat_sau_ghep(p, r, b):
    """Đồng thời bậc r rồi ít nhất một bậc b: 1 - (1 - p**r)**b."""
    return ghep_it_nhat_mot(ghep_dong_thoi(p, r), b)


def xac_suat_ghep_nguoc(p, b, r):
    """Ít nhất một bậc b rồi đồng thời bậc r: (1 - (1 - p)**b)**r."""
    return ghep_dong_thoi(ghep_it_nhat_mot(p, b), r)


def bo_tham_so_sau_ghep(bo, r, b):
    """Mệnh đề 06.24: (d1, d2, p1, p2) qua đồng thời bậc r rồi ít nhất một bậc b."""
    d1, d2, p1, p2 = bo
    return d1, d2, xac_suat_sau_ghep(p1, r, b), xac_suat_sau_ghep(p2, r, b)


# ---------------------------------------------------------------------------
# Phần thêm của gói: khoảng cách chỉnh sửa (Đọc thêm)
# ---------------------------------------------------------------------------

def lcs(x, y):
    """Độ dài dãy con chung dài nhất, quy hoạch động O(|x| |y|)."""
    L = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for k in range(1, len(y) + 1):
            if x[i - 1] == y[k - 1]:
                L[i][k] = L[i - 1][k - 1] + 1
            else:
                L[i][k] = max(L[i - 1][k], L[i][k - 1])
    return L[len(x)][len(y)]


def khoang_cach_chinh_sua(x, y):
    """Số nhỏ nhất phép chèn, xóa một ký tự biến x thành y; quy hoạch động trực tiếp."""
    E = [[i + k for k in range(len(y) + 1)] for i in range(len(x) + 1)]
    for i in range(1, len(x) + 1):
        for k in range(1, len(y) + 1):
            E[i][k] = min(E[i - 1][k] + 1, E[i][k - 1] + 1)        # xóa x_i, chèn y_k
            if x[i - 1] == y[k - 1]:
                E[i][k] = min(E[i][k], E[i - 1][k - 1])           # giữ ký tự chung
    return E[len(x)][len(y)]


if __name__ == "__main__":
    print("Ví dụ 06.10:", d_q((2, 7), (6, 4), 2), d_q((2, 7), (6, 4), 1), d_q((2, 7), (6, 4), math.inf))
    print(f"Ví dụ 06.11: góc = {math.degrees(goc((1, 2, -1), (2, 1, 1))):.2f} độ")
    print("d_H(10101, 11110) =", d_hamming("10101", "11110"))
    from du_lieu import bang_trung_muoi_sau_ham
    for ten, cac_nhom in bang_trung_muoi_sau_ham().items():
        print(f"Ví dụ 06.13, cặp {ten}: thứ tự 1 {'nhận' if nhan_thu_tu_1(cac_nhom) else 'loại'}, "
              f"thứ tự 2 {'nhận' if nhan_thu_tu_2(cac_nhom) else 'loại'}")
    for p in (0.8, 0.4):
        print(f"  p = {p}: {ghep_dong_thoi(p, 4):.4f}, {xac_suat_sau_ghep(p, 4, 4):.4f}, "
              f"{ghep_it_nhat_mot(p, 4):.4f}, {xac_suat_ghep_nguoc(p, 4, 4):.4f}")
    print(f"Ví dụ 06.17: lcs = {lcs('abcde', 'acfdeg')}, "
          f"khoảng cách chỉnh sửa = {khoang_cach_chinh_sua('abcde', 'acfdeg')}")
