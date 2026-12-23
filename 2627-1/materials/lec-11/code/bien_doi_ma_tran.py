# -*- coding: utf-8 -*-
"""DCT bằng hai tích ma trận (Mục 5.1).

NHÂN-MA-TRẬN, DCT-MA-TRẬN, IDCT-MA-TRẬN (Thuật toán 11.32) cùng hai hằng T và
T_CHUYEN_VI chép nguyên văn từ khối mã của Mục 5.1; phan_tu_T lấy từ nen_khoi.py.
Phần thêm của gói: đếm phép nhân của một lần biến đổi bằng các số SoDem.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from bo_dem import BoDem, khoi_dem
from nen_khoi import phan_tu_T


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 5.1), giữ nguyên thân
# ---------------------------------------------------------------------------

def nhan_ma_tran(X, Y):
    """NHÂN-MA-TRẬN: tích hai ma trận 8x8, 8 phép nhân mỗi phần tử."""
    return [[sum(X[i][k] * Y[k][j] for k in range(8)) for j in range(8)]
            for i in range(8)]


T = [[phan_tu_T(u, xi) for xi in range(8)] for u in range(8)]
T_CHUYEN_VI = [[T[xi][u] for xi in range(8)] for u in range(8)]


def dct_ma_tran(A):
    """DCT-MA-TRẬN: B = A T^T rồi F = T B, tổng 1 024 phép nhân."""
    return nhan_ma_tran(T, nhan_ma_tran(A, T_CHUYEN_VI))


def idct_ma_tran(G):
    """IDCT-MA-TRẬN: T^T G T."""
    return nhan_ma_tran(T_CHUYEN_VI, nhan_ma_tran(G, T))


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def so_phep_nhan(bien_doi, A):
    """Số phép nhân số thực mà bien_doi(A) thực hiện có một toán hạng là phần tử của A
    hoặc kết quả trung gian sinh từ A."""
    bo_dem = BoDem()
    bien_doi(khoi_dem(A, bo_dem))
    return bo_dem["phép nhân"]


if __name__ == "__main__":
    from du_lieu import KHOI_CHEETAH
    from nen_khoi import dct_khoi, dich_muc
    A = dich_muc(KHOI_CHEETAH)
    F1, F2 = dct_khoi(A), dct_ma_tran(A)
    print("Ví dụ 11.10: F00 =", round(F2[0][0], 6), "; lệch lớn nhất giữa hai cách:",
          max(abs(F1[u][v] - F2[u][v]) for u in range(8) for v in range(8)))
    print("Phép nhân mỗi khối: theo định nghĩa", so_phep_nhan(dct_khoi, A),
          "; hai tích", so_phep_nhan(dct_ma_tran, A))
