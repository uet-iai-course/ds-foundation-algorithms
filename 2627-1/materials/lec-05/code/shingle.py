# -*- coding: utf-8 -*-
"""Tập shingle, tập mã shingle và độ tương đồng Jaccard (Mục 2, 3, Đọc thêm).

Ba hàm tao_tap_shingle (TẠO-TẬP-SHINGLE, Thuật toán 05.5),
chuan_hoa_khoang_trang (CHUẨN-HÓA-KHOẢNG-TRẮNG) và tao_tap_ma (TẠO-TẬP-MÃ,
Thuật toán 05.8) chép nguyên văn từ các khối mã của Mục 2.3 và Mục 3.2.
Các hàm còn lại là phần thêm của gói: Jaccard bằng phân số, số cửa sổ,
bản có bộ đếm, Jaccard của đa tập và shingle theo từ dừng (Đọc thêm).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import re
from collections import Counter
from fractions import Fraction

from bo_dem import BoDem, ChuoiDem, dem_ham


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.3 và Mục 3.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def tao_tap_shingle(D, k):
    """TẠO-TẬP-SHINGLE: tập các chuỗi con độ dài k của D.

    D: chuỗi ký tự; k: số nguyên >= 1.
    set của Python là bảng băm: phép chèn giữ một bản của mỗi chuỗi.
    """
    S = set()                                  # khởi tạo
    for j in range(len(D) - k + 1):            # rỗng khi len(D) < k
        q = D[j:j + k]                         # cắt cửa sổ
        S.add(q)                               # tra và chèn
    return S                                   # trả tập


def chuan_hoa_khoang_trang(D):
    """CHUẨN-HÓA-KHOẢNG-TRẮNG: mỗi dãy ký tự trắng thành một dấu cách."""
    return re.sub(r"\s+", " ", D)


def tao_tap_ma(D, k, g):
    """TẠO-TẬP-MÃ: tập mã g(q) của các k-shingle sau chuẩn hóa.

    g: hàm từ chuỗi độ dài k vào {0, ..., 2**32 - 1}, dùng chung cho cả kho.
    """
    D = chuan_hoa_khoang_trang(D)              # chuẩn hóa
    S = set()                                  # khởi tạo
    for j in range(len(D) - k + 1):
        q = D[j:j + k]                         # cắt cửa sổ
        S.add(g(q))                            # băm, tra và chèn
    return S                                   # trả tập


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def jaccard(S, T):
    """SIM(S, T) = |S giao T| / |S hợp T| dạng phân số (Định nghĩa 01.8); cần S hợp T khác rỗng."""
    hop = S | T
    if not hop:
        raise ValueError("Jaccard không xác định khi S và T đều rỗng")
    return Fraction(len(S & T), len(hop))


def so_cua_so(l, k):
    """w = max(0, l - k + 1): số vị trí bắt đầu của cửa sổ (Định nghĩa 05.3)."""
    return max(0, l - k + 1)


def tao_tap_shingle_co_dem(D, k):
    """Chạy tao_tap_shingle trên ChuoiDem; trả (S, bộ đếm cửa sổ và ký tự đọc)."""
    bo_dem = BoDem()
    S = tao_tap_shingle(ChuoiDem(D, bo_dem), k)
    return S, bo_dem


def tao_tap_ma_co_dem(D, k, g):
    """Chạy tao_tap_ma với g được bọc bộ đếm; trả (tập mã, bộ đếm số lần băm)."""
    bo_dem = BoDem()
    S = tao_tap_ma(D, k, dem_ham(g, bo_dem, "băm"))
    return S, bo_dem


def ma_chi_so(bang_chu):
    """Hàm g(xy) = |bảng| * idx(x) + idx(y) trên chuỗi hai ký tự (Ví dụ 05.6)."""
    idx = {x: i for i, x in enumerate(bang_chu)}
    return lambda s: len(bang_chu) * idx[s[0]] + idx[s[1]]


def jaccard_da_tap(A, B):
    """SIM_bag(A, B) = tổng min(A(u), B(u)) / (|A| + |B|) (Định nghĩa 05.33)."""
    A, B = Counter(A), Counter(B)
    tu = sum(min(A[u], B[u]) for u in A)
    return Fraction(tu, sum(A.values()) + sum(B.values()))


def shingle_tu_dung(D, tu_dung):
    """Tập shingle theo từ dừng (Định nghĩa 05.34): từ dừng và hai từ theo sau.

    Tách từ bằng \\w+ (bỏ dấu câu); so từ dừng không phân biệt chữ hoa thường.
    """
    w = re.findall(r"\w+", D)
    return {" ".join(w[j:j + 3]) for j in range(len(w) - 2) if w[j].lower() in tu_dung}


if __name__ == "__main__":
    from du_lieu import CAU_TOUCH_DOWN, CAU_TOUCHDOWN

    print("Ví dụ 05.1: abcdabd và abcxabd")
    for k in (1, 2, 3):
        A, B = tao_tap_shingle("abcdabd", k), tao_tap_shingle("abcxabd", k)
        print(f"  k = {k}: |A| = {len(A)}, |B| = {len(B)}, Jaccard = {jaccard(A, B)}")
    S, dem = tao_tap_shingle_co_dem("abcdabd", 2)
    print(f"Ví dụ 05.4: S = {sorted(S)}; {dem}")
    print(f"  tao_tap_shingle('abc', 5) = {tao_tap_shingle('abc', 5)}")
    g = ma_chi_so("ab \n")
    D6 = "ab  \nab"
    print(f"Ví dụ 05.6: tao_tap_ma({D6!r}, 2, g) = {sorted(tao_tap_ma(D6, 2, g))}")
    print(f"  không chuẩn hóa: {sorted(g(s) for s in tao_tap_shingle(D6, 2))}")
    print("Ví dụ 05.5: touch down và touchdown, k = 9")
    for ten, bien_doi in (("giữ dấu cách", lambda s: s), ("bỏ dấu cách", lambda s: s.replace(" ", ""))):
        A = tao_tap_shingle(bien_doi(CAU_TOUCH_DOWN), 9)
        B = tao_tap_shingle(bien_doi(CAU_TOUCHDOWN), 9)
        J = jaccard(A, B)
        print(f"  {ten}: {len(A)} và {len(B)} shingle, chung {sorted(A & B)}, "
              f"Jaccard = {J} = {float(J):.3f}")
    l, k = 50_000, 9
    w = so_cua_so(l, k)
    print(f"Tài liệu l = {l}, k = {k}: w = {w}, wk = {w * k} ký tự, tập mã tới {4 * w} byte")
