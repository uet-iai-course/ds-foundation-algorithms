# -*- coding: utf-8 -*-
"""Từ điển nạp sẵn LZW (Mục 3.2, 3.3).

MÃ-HÓA-LZW (Thuật toán 11.16) và GIẢI-MÃ-LZW (Thuật toán 11.17) chép nguyên văn
từ hai khối mã của Mục 3.2. Phần thêm của gói: hai bản có vết từng lượt
(Ví dụ 11.6, 11.7, Bài tập 11.3), bộ giải mã thiếu nhánh mã chưa có (câu hỏi
tự kiểm tra Mục 3), số bit của dòng mã (Mệnh đề 11.20(d)).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.2), giữ nguyên thân
# ---------------------------------------------------------------------------

def ma_hoa_lzw(x):
    """MÃ-HÓA-LZW: trả danh sách mã; mã 0..255 là các cụm một byte.

    w giữ mã của cụm hiện tại; D chỉ chứa các mục từ 256, khóa (mã w, c),
    nên mỗi lần TRA-CỤM là một phép tra bảng băm.
    """
    D, next_code, w, ma = {}, 256, None, []
    for c in x:
        if w is None:
            w = ord(c)                       # cụm một ký tự, có sẵn
            continue
        j = D.get((w, c))                    # tra cụm
        if j is not None:
            w = j
        else:
            ma.append(w)                     # phát mã của w
            D[(w, c)] = next_code            # thêm mục
            next_code += 1
            w = ord(c)
    if w is not None:
        ma.append(w)
    return ma

def giai_ma_lzw(ma):
    """GIẢI-MÃ-LZW: trả chuỗi tái tạo; xử lý mã chưa có (Ví dụ 11.7)."""
    if not ma:
        return ""
    D = {k: chr(k) for k in range(256)}
    next_code = 256
    w = D[ma[0]]
    y = [w]
    for k in ma[1:]:
        if k in D:
            e = D[k]
        elif k == next_code:                 # mã chưa có
            e = w + w[0]
        else:
            raise ValueError("dòng mã hỏng")
        y.append(e)
        D[next_code] = w + e[0]              # thêm mục chậm một bước
        next_code += 1
        w = e
    return "".join(y)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def vet_ma_hoa_lzw(x):
    """MÃ-HÓA-LZW có vết. Trả (dãy mã, các hàng (w, c, mã phát, (mã mới, cụm mới)),
    số phép tra cụm); c là None ở hàng cuối, khi hết chuỗi."""
    D = {chr(k): k for k in range(256)}
    next_code, w, ma, hang, so_tra = 256, x[0], [], [], 0
    for c in x[1:]:
        so_tra += 1
        if w + c in D:
            w = w + c
        else:
            ma.append(D[w])
            D[w + c] = next_code
            hang.append((w, c, D[w], (next_code, w + c)))
            next_code += 1
            w = c
    ma.append(D[w])
    hang.append((w, None, D[w], None))
    return ma, hang, so_tra


def vet_giai_ma_lzw(ma):
    """GIẢI-MÃ-LZW có vết. Trả (chuỗi, các hàng (k, e, (mã mới, cụm mới), nhánh)); nhánh là
    "đã có" hoặc "chưa có"."""
    D = {k: chr(k) for k in range(256)}
    next_code, w = 256, chr(ma[0])
    y, hang = [w], [(ma[0], w, None, "đã có")]
    for k in ma[1:]:
        if k in D:
            e, nhanh = D[k], "đã có"
        elif k == next_code:
            e, nhanh = w + w[0], "chưa có"
        else:
            raise ValueError("dòng mã hỏng")
        y.append(e)
        D[next_code] = w + e[0]
        hang.append((k, e, (next_code, w + e[0]), nhanh))
        next_code += 1
        w = e
    return "".join(y), hang


def giai_ma_lzw_thieu_nhanh(ma):
    """Bộ giải mã bỏ nhánh mã chưa có: báo hỏng mỗi khi k >= next_code."""
    D = {k: chr(k) for k in range(256)}
    next_code, w = 256, chr(ma[0])
    y = [w]
    for k in ma[1:]:
        if k >= next_code:
            raise ValueError("dòng mã hỏng")
        e = D[k]
        y.append(e)
        D[next_code] = w + e[0]
        next_code += 1
        w = e
    return "".join(y)


def so_bit_lzw(ma, b):
    """Dòng tau mã b bit dài b * tau bit (Mệnh đề 11.20(d))."""
    return b * len(ma)


if __name__ == "__main__":
    from du_lieu import CHUOI_TU_DIEN, CHUOI_WED
    ma, hang, so_tra = vet_ma_hoa_lzw(CHUOI_TU_DIEN)
    for h in hang:
        print("Ví dụ 11.6, mã hóa:", h)
    print("Ví dụ 11.6:", ma_hoa_lzw(CHUOI_TU_DIEN), ";", so_tra, "phép tra cụm")
    y, hang = vet_giai_ma_lzw([97, 98, 256, 258])
    print("Ví dụ 11.7:", y, [h[3] for h in hang])
    ma = ma_hoa_lzw(CHUOI_WED)
    print("Bài tập 11.3:", ma, ";", so_bit_lzw(ma, 9), "bit so với", 8 * len(CHUOI_WED))
