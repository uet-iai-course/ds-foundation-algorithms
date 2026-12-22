# -*- coding: utf-8 -*-
"""Chọn theo nhiều điều kiện: trộn danh sách đã xếp, phép toán trên bitmap,
ít nhất k trong q danh sách (trộn lần lượt và trộn bằng cấu trúc heap).

Tên hàm theo tên thủ tục trong mã giả của ghi chú: TRỘN -> tron,
VÀ/HOẶC/KHÔNG -> va/hoac/khong, TRỘN-LẦN-LƯỢT -> tron_lan_luot,
K-TRONG-Q -> k_trong_q, VUN-HEAP/LẤY-ĐỈNH/ĐẨY-VÀO -> vun_heap/lay_dinh/day_vao.
Mã do học phần viết; Python 3, chỉ thư viện chuẩn.
"""

import heapq


class DemSoSanh:
    """Hàm so sánh có đếm: so(a, b) trả -1, 0 hoặc 1 và tăng so_lan."""

    def __init__(self):
        self.so_lan = 0

    def __call__(self, a, b):
        self.so_lan += 1
        return (a > b) - (a < b)


def so_sanh(a, b):
    """So sánh không đếm: -1 nếu a < b, 0 nếu bằng, 1 nếu a > b."""
    return (a > b) - (a < b)


# ---------------------------------------------------------------------------
# Trộn hai danh sách đã xếp
# ---------------------------------------------------------------------------

def tron(L1, L2, phep, so=so_sanh):
    """TRỘN: L1 giao, hợp hoặc trừ L2 ('giao', 'hop', 'hieu'), tăng nghiêm ngặt.

    L1, L2 tăng nghiêm ngặt. Một lượt đi song song với hai chỉ số i, j;
    mỗi lần so sánh tăng ít nhất một chỉ số, nên tốn <= |L1| + |L2| lần so.
    """
    i, j, kq = 0, 0, []
    while i < len(L1) and j < len(L2):
        c = so(L1[i], L2[j])
        if c == 0:                                   # bằng nhau
            if phep != "hieu":
                kq.append(L1[i])
            i, j = i + 1, j + 1
        elif c < 0:                                  # L1[i] nhỏ hơn
            if phep != "giao":
                kq.append(L1[i])
            i += 1
        else:                                        # L2[j] nhỏ hơn
            if phep == "hop":
                kq.append(L2[j])
            j += 1
    if phep != "giao":                               # xử lý phần còn lại
        kq += L1[i:]
    if phep == "hop":
        kq += L2[j:]
    return kq


def ghi_danh_sach(dia, L, so_phan_tu_moi_khoi):
    """Ghi danh sách lên các khối liền nhau; trả danh sách số hiệu khối."""
    b = max(1, -(-len(L) // so_phan_tu_moi_khoi))
    dau = dia.cap_khoi(b)
    for t in range(b):
        dia.ghi(dau + t, L[t * so_phan_tu_moi_khoi:(t + 1) * so_phan_tu_moi_khoi])
    return list(range(dau, dau + b))


def doc_danh_sach(dia, khoi):
    """Đọc tuần tự một danh sách lưu liền nhau: một lần định vị, len(khoi) lần truyền."""
    L = []
    dia.dinh_vi(khoi[0])
    for k in khoi:
        L += dia.doc(k)
    return L


# ---------------------------------------------------------------------------
# Phép toán trên bitmap, mỗi từ máy w bit
# ---------------------------------------------------------------------------

def tu_chuoi(chuoi, w=64):
    """Bitmap từ chuỗi '0'/'1' (ký tự thứ j là bản ghi j + 1) sang danh sách từ máy w bit."""
    tu = [0] * (-(-len(chuoi) // w))
    for j, c in enumerate(chuoi):
        if c == "1":
            tu[j // w] |= 1 << (j % w)
    return tu


def ra_chuoi(tu, n_r, w=64):
    """Bitmap dạng danh sách từ máy sang chuỗi n_r ký tự '0'/'1'."""
    return "".join("1" if tu[j // w] >> (j % w) & 1 else "0" for j in range(n_r))


def va(X, Y):
    """VÀ: AND từng từ; ceil(n_r/w) phép toán trên từ máy."""
    return [x & y for x, y in zip(X, Y)]


def hoac(X, Y):
    """HOẶC: OR từng từ; ceil(n_r/w) phép toán trên từ máy."""
    return [x | y for x, y in zip(X, Y)]


def khong(X, E, B_null=None):
    """KHÔNG: bù từng từ của X rồi AND với bitmap tồn tại E (gọi VÀ với E).

    Nếu có bitmap giá trị rỗng B_null, AND thêm với phần bù của B_null.
    """
    bu = va([~x for x in X], E)
    if B_null is not None:
        bu = va(bu, [~b for b in B_null])
    return bu


def vi_tri(chuoi):
    """Các số thứ tự bản ghi (từ 1) có bit 1."""
    return [j + 1 for j, c in enumerate(chuoi) if c == "1"]


# ---------------------------------------------------------------------------
# Ít nhất k trong q danh sách
# ---------------------------------------------------------------------------

def tron_lan_luot(Ls, k, so=so_sanh):
    """TRỘN-LẦN-LƯỢT: các định danh có mặt trong ít nhất k danh sách của Ls.

    D giữ các cặp (định danh, đếm) xếp theo định danh. Mỗi danh sách được trộn
    vào D bằng TRỘN với phép hợp; khi hai định danh bằng nhau, đếm cộng thêm 1.
    """
    D = [(u, 1) for u in Ls[0]]
    for L in Ls[1:]:
        i, j, moi = 0, 0, []
        while i < len(D) and j < len(L):
            c = so(D[i][0], L[j])
            if c == 0:
                moi.append((D[i][0], D[i][1] + 1))
                i, j = i + 1, j + 1
            elif c < 0:
                moi.append(D[i])
                i += 1
            else:
                moi.append((L[j], 1))
                j += 1
        D = moi + D[i:] + [(u, 1) for u in L[j:]]
    return [u for u, dem in D if dem >= k]


def vun_heap(cac_cap):
    """VUN-HEAP: dựng heap nhỏ nhất từ các cặp (định danh, chỉ số danh sách)."""
    H = list(cac_cap)
    heapq.heapify(H)
    return H


def lay_dinh(H):
    """LẤY-ĐỈNH: lấy ra cặp có định danh nhỏ nhất."""
    return heapq.heappop(H)


def day_vao(H, u, i):
    """ĐẨY-VÀO: thêm cặp (u, i) vào heap."""
    heapq.heappush(H, (u, i))


def k_trong_q(Ls, k, vet=None):
    """K-TRONG-Q: các định danh có mặt trong ít nhất k danh sách, trộn bằng cấu trúc heap.

    Heap giữ đúng phần tử nhỏ nhất chưa lấy ra của mỗi danh sách còn phần tử.
    vet (nếu có) nhận các bộ (heap trước lượt, các cặp lấy ra, đếm, có xuất).
    """
    vi_tri_ke = [1] * len(Ls)
    H = vun_heap((L[0], i) for i, L in enumerate(Ls) if L)
    kq = []
    while H:
        u, dem, lay = H[0][0], 0, []
        truoc = sorted(H)
        while H and H[0][0] == u:
            _, i = lay_dinh(H)
            dem += 1
            lay.append((u, i))
            if vi_tri_ke[i] < len(Ls[i]):            # đẩy phần tử kế của L_i
                day_vao(H, Ls[i][vi_tri_ke[i]], i)
                vi_tri_ke[i] += 1
        if dem >= k:
            kq.append(u)
        if vet is not None:
            vet.append((truoc, lay, dem, dem >= k))
    return kq
