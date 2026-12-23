# -*- coding: utf-8 -*-
"""Từ điển cụm LZ78 (Mục 3.1).

Các hàm TRA-CON, THÊM-NÚT, ĐỌC-CỤM, MÃ-HÓA-LZ78, GIẢI-MÃ-LZ78 (Thuật toán 11.12)
chép nguyên văn từ ba khối mã của Mục 3.1. Phần thêm của gói: vết từng lượt
mã hóa (Ví dụ 11.5), danh sách mục của từ điển, số bit một cặp (Mệnh đề 11.14(d)),
bộ đếm phép tra con và phép thêm nút.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import math
import sys

from bo_dem import BoDem, dem_trong_mo_dun


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 3.1), giữ nguyên thân
# ---------------------------------------------------------------------------

def tao_tu_dien():
    """Từ điển cụm rỗng: nút 0 là chuỗi rỗng; mỗi nút j lưu (cha, ký tự)."""
    return {"nut": [(None, "")], "con": {}}


def tra_con(td, i, c):
    """TRA-CON: mã con của nút i qua cạnh c, hoặc None."""
    return td["con"].get((i, c))


def them_nut(td, i, c):
    """THÊM-NÚT: cấp mã mới cho cụm D[i] c, làm con của i qua c."""
    j = len(td["nut"])
    td["nut"].append((i, c))
    td["con"][(i, c)] = j
    return j


def doc_cum(td, i):
    """ĐỌC-CỤM: đi từ nút i lên gốc, đảo thứ tự các ký tự."""
    ky_tu = []
    while i != 0:
        i, c = td["nut"][i]
        ky_tu.append(c)
    return "".join(reversed(ky_tu))

def ma_hoa_lz78(x):
    """MÃ-HÓA-LZ78: trả danh sách cặp (i, c); cặp cuối có thể là (i, "EOS")."""
    td, i, cap = tao_tu_dien(), 0, []
    for c in x:
        j = tra_con(td, i, c)                # tra con
        if j is not None:
            i = j                            # đi xuống cây
        else:
            cap.append((i, c))               # phát cặp
            them_nut(td, i, c)               # thêm nút
            i = 0
    if i != 0:
        cap.append((i, "EOS"))
    return cap

def giai_ma_lz78(cap):
    """GIẢI-MÃ-LZ78: trả chuỗi tái tạo từ danh sách cặp."""
    td, y = tao_tu_dien(), []
    for i, c in cap:
        if i >= len(td["nut"]):
            raise ValueError("mã chưa có trong từ điển")
        w = doc_cum(td, i)                   # đọc cụm
        if c == "EOS":
            y.append(w)
            break
        y.append(w + c)
        them_nut(td, i, c)                   # thêm nút, như bộ mã hóa
    return "".join(y)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def vet_lz78(x):
    """Mỗi lượt của MÃ-HÓA-LZ78: (c, i trước lượt, kết quả TRA-CON, cặp phát, mục thêm,
    i sau lượt); mục thêm ghi dạng (mã, cụm)."""
    td, i, hang = tao_tu_dien(), 0, []
    for c in x:
        j = tra_con(td, i, c)
        if j is not None:
            hang.append((c, i, j, None, None, j))
            i = j
        else:
            k = them_nut(td, i, c)
            hang.append((c, i, None, (i, c), (k, doc_cum(td, k)), 0))
            i = 0
    return hang


def cac_muc(td):
    """Các mục khác rỗng của từ điển: {mã: cụm}."""
    return {j: doc_cum(td, j) for j in range(1, len(td["nut"]))}


def tu_dien_sau(cap):
    """Từ điển mà bộ giải mã dựng sau khi giải dãy cặp (không có cặp EOS)."""
    td = tao_tu_dien()
    for i, c in cap:
        them_nut(td, i, c)
    return td


def so_bit_cap(M):
    """ceil(log2 M) + 9: mã nút và ký tự 257 giá trị kể cả EOS (Mệnh đề 11.14(d))."""
    return math.ceil(math.log2(M)) + 9


def dem_lz78(x):
    """Chạy MÃ-HÓA-LZ78 với bộ đếm lời gọi tra_con, them_nut; trả (dãy cặp, bộ đếm)."""
    bo_dem = BoDem()
    with dem_trong_mo_dun(sys.modules[__name__], ["tra_con", "them_nut"], bo_dem):
        cap = ma_hoa_lz78(x)
    return cap, bo_dem


if __name__ == "__main__":
    from du_lieu import CHUOI_TU_DIEN
    for hang in vet_lz78(CHUOI_TU_DIEN[:6]):
        print("Ví dụ 11.5:", hang)
    cap, bo_dem = dem_lz78(CHUOI_TU_DIEN)
    print("Mục 3.1:", cap, "->", giai_ma_lz78(cap), ";", bo_dem)
    print(f"M = 8: {len(cap)} cặp, {len(cap) * so_bit_cap(8)} bit; từ điển:", cac_muc(tu_dien_sau(cap)))
