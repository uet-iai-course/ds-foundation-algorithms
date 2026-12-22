# -*- coding: utf-8 -*-
"""Bộ lọc Bloom: xây, kiểm tra, mảng 11 bit (Mục 4.3, 4.4).

Các hàm bam_k, dat_bit, xay_bloom, doc_bit, kiem_tra_bloom (BĂM-K, ĐẶT-BIT,
XÂY-BLOOM, ĐỌC-BIT, KIỂM-TRA-BLOOM, Thuật toán 08.23, 08.24) và h1_le, h2_chan
(hai hàm băm của Ví dụ 08.12) chép nguyên văn từ hai khối mã của Mục 4.3. Các
hàm còn lại là phần thêm của gói: chữ số lẻ/chẵn của Ví dụ 08.12, mảng sau
từng khóa, gỡ khóa bằng cách xóa bit (Bài tập 08.6), bản có bộ đếm.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from bo_dem import BoDem, MangDem, ham_dem


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.3), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def bam_k(v, ham):
    """BĂM-K: lần lượt các vị trí h_1(v), ..., h_k(v)."""
    return (h(v) for h in ham)


def dat_bit(B, c):
    """ĐẶT-BIT: B[c] = 1; bit đã bằng 1 thì không đổi."""
    B[c] = 1


def xay_bloom(S, n, ham):
    """XÂY-BLOOM: mảng n bit, mọi vị trí h_i(v) của mọi khóa v của S bằng 1."""
    B = [0] * n
    for v in S:
        for c in bam_k(v, ham):
            dat_bit(B, c)
    return B


def doc_bit(B, c):
    """ĐỌC-BIT: giá trị của B[c]; mảng chỉ được đọc khi kiểm tra."""
    return B[c]


def kiem_tra_bloom(y, B, ham):
    """KIỂM-TRA-BLOOM: 'loại' ngay khi gặp bit 0, nếu không 'cho qua'."""
    for c in bam_k(y, ham):
        if doc_bit(B, c) == 0:
            return 'loại'
    return 'cho qua'


def h1_le(v):
    """h_1 của Ví dụ 08.12: ghép các chữ số nhị phân ở vị trí lẻ (đếm từ phải, từ 1), lấy dư cho 11."""
    bit = bin(v)[2:][::-1]                 # bit[0] là chữ số ở vị trí 1
    return int(bit[0::2][::-1], 2) % 11


def h2_chan(v):
    """h_2 của Ví dụ 08.12: như h1_le với các chữ số ở vị trí chẵn."""
    bit = bin(v)[2:][::-1]
    return int(bit[1::2][::-1] or '0', 2) % 11


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

HAM_11_BIT = [h1_le, h2_chan]


def chu_so_le_chan(v):
    """Ví dụ 08.12: (nhị phân, chữ số ở vị trí lẻ, chữ số ở vị trí chẵn), giữ thứ tự từ trái sang."""
    bit = bin(v)[2:][::-1]
    return bin(v)[2:], bit[0::2][::-1], bit[1::2][::-1]


def chuoi(B):
    """Mảng bit dưới dạng chuỗi B[0]B[1]...B[n-1], như `10100101010` của ghi chú."""
    return "".join(map(str, B))


def mang_sau_tung_khoa(S, n, ham):
    """Cột cuối của bảng Ví dụ 08.12: mảng sau bước đặt bit của mỗi khóa."""
    B, ket_qua = [0] * n, []
    for v in S:
        for c in bam_k(v, ham):
            dat_bit(B, c)
        ket_qua.append(chuoi(B))
    return ket_qua


def go_bit(B, v, ham):
    """Bài tập 08.6: 'gỡ' khóa v bằng cách đặt mọi bit của nó về 0 (vi phạm giả thiết 1 của Định lý 08.25)."""
    B = list(B)
    for c in bam_k(v, ham):
        B[c] = 0
    return B


def kiem_tra_bloom_co_dem(y, B, ham):
    """Chạy kiem_tra_bloom với hàm băm và mảng có đếm."""
    dem = BoDem()
    kq = kiem_tra_bloom(y, MangDem(B, dem), [ham_dem(h, dem) for h in ham])
    return kq, dem


def xay_bloom_co_dem(S, n, ham):
    """Chạy xay_bloom với hàm băm có đếm; số lần đặt bit đếm qua dat_bit trên MangDem."""
    dem = BoDem()
    B = xay_bloom(S, n, [ham_dem(h, dem) for h in ham])
    dem["đặt bit"] = sum(1 for v in S for _ in ham)
    return B, dem


if __name__ == "__main__":
    from du_lieu import tap_11_bit, truy_van_11_bit

    S = tap_11_bit()
    print("Ví dụ 08.12:")
    for v, mang in zip(S, mang_sau_tung_khoa(S, 11, HAM_11_BIT)):
        print(f"  {v}: {chu_so_le_chan(v)}, (h1, h2) = ({h1_le(v)}, {h2_chan(v)}), B = {mang}")
    B = xay_bloom(S, 11, HAM_11_BIT)
    print("Ví dụ 08.13:")
    for y in truy_van_11_bit():
        kq, dem = kiem_tra_bloom_co_dem(y, B, HAM_11_BIT)
        print(f"  {y}: ({h1_le(y)}, {h2_chan(y)}) -> {kq}; {dem}")
    B2 = go_bit(B, 159, HAM_11_BIT)
    print("Bài tập 08.6:", chuoi(B2), {y: kiem_tra_bloom(y, B2, HAM_11_BIT) for y in (585, 29)})
