# -*- coding: utf-8 -*-
"""Mã tiền tố, bất đẳng thức Kraft và thuật toán Huffman tĩnh (Mục 1, 2).

Các hàm VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO, GHÉP, ĐỘ-SÂU-LÁ, DỰNG-MÃ, HUFFMAN
(Thuật toán 10.14) chép nguyên văn từ hai khối mã của Mục 2.2. Các hàm còn
lại là phần thêm của gói: tổng Kraft, tự thông tin, lượng tin, entropy, chi
phí của một mã, giải mã tiền tố và mọi cách đọc một dòng bit, độ dài Shannon,
mã Shannon-Fano, vết các lượt của Ví dụ 10.8, bản có bộ đếm phép heap, mọi
cây nhị phân đầy đủ trên một tập lá, mọi cây Huffman khi phá hòa tùy ý và chi
phí tối ưu bằng vét cạn.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import heapq
import itertools
import math
import sys
from fractions import Fraction

from bo_dem import BoDem, dem_trong_mo_dun


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 2.2), giữ nguyên thân
# ---------------------------------------------------------------------------

def vun_heap(ds):
    """VUN-HEAP: biến danh sách thành heap nhỏ nhất, O(q)."""
    heapq.heapify(ds)
    return ds

def lay_dinh(heap):
    """LẤY-ĐỈNH: lấy phần tử có khóa nhỏ nhất, O(log q)."""
    return heapq.heappop(heap)

def day_vao(heap, nut):
    """ĐẨY-VÀO: chèn một phần tử, O(log q)."""
    heapq.heappush(heap, nut)

def ghep(a, b, so_thu_tu):
    """GHÉP: nút trong có trọng số wt(a) + wt(b) và hai con a, b."""
    return (a[0] + b[0], so_thu_tu, (a, b))

def do_sau_la(goc):
    """ĐỘ-SÂU-LÁ: trả từ điển ký hiệu -> độ sâu."""
    do_sau, ngan_xep = {}, [(goc, 0)]
    while ngan_xep:
        (_, _, noi_dung), d = ngan_xep.pop()
        if isinstance(noi_dung, tuple):            # nút trong
            ngan_xep += [(noi_dung[0], d + 1), (noi_dung[1], d + 1)]
        else:
            do_sau[noi_dung] = d
    return do_sau

def dung_ma(do_dai):
    """DỰNG-MÃ: sắp theo (độ dài, ký hiệu); từ mã thứ i là l_i bit đầu của z_i."""
    ma, z = {}, Fraction(0)
    for s in sorted(do_dai, key=lambda s: (do_dai[s], s)):
        l = do_dai[s]
        ma[s] = format(int(z * 2 ** l), f"0{l}b")   # z * 2^l là số nguyên
        z += Fraction(1, 2 ** l)
    return ma

def huffman(f, thu_tu):
    """HUFFMAN: f là từ điển ký hiệu -> số đếm; thu_tu là danh sách đánh số lá."""
    heap = vun_heap([(f[s], i, s) for i, s in enumerate(thu_tu)])
    so_nut = len(thu_tu)
    for _ in range(len(thu_tu) - 1):
        a = lay_dinh(heap)                         # lấy hai đỉnh
        b = lay_dinh(heap)
        day_vao(heap, ghep(a, b, so_nut))          # ghép, đẩy vào
        so_nut += 1
    goc = lay_dinh(heap)
    return dung_ma(do_sau_la(goc))


# ---------------------------------------------------------------------------
# Phần thêm của gói: Kraft, lượng tin, chi phí, giải mã
# ---------------------------------------------------------------------------

def tong_kraft(do_dai):
    """K = tổng 2^(-l) trên một danh sách hoặc từ điển độ dài (Định nghĩa 10.10)."""
    ds = do_dai.values() if isinstance(do_dai, dict) else do_dai
    return sum(Fraction(1, 2 ** l) for l in ds)


def khoang_ma(u):
    """Khoảng mã J(u) = [z(u); z(u) + 2^-|u|) dạng cặp Fraction (Định nghĩa 10.10)."""
    z = Fraction(int(u, 2), 2 ** len(u)) if u else Fraction(0)
    return z, z + Fraction(1, 2 ** len(u))


def cac_diem_dau(do_dai_sap):
    """z_i = tổng 2^(-l_j) với j < i, cho bộ độ dài đã sắp tăng (Định lý 10.11(b))."""
    z, ra = Fraction(0), []
    for l in do_dai_sap:
        ra.append(z)
        z += Fraction(1, 2 ** l)
    return ra


def tu_thong_tin(p):
    """I(s) = -log2 p (Định nghĩa 10.7)."""
    return -math.log2(p)


def luong_tin_theo_dem(f):
    """I(x) = tổng f_s log2(n / f_s) với p_s = f_s / n (Ví dụ 10.4)."""
    n = sum(f.values())
    return sum(fs * math.log2(n / fs) for fs in f.values() if fs)


def entropy(p):
    """H(P) = tổng p_s log2(1 / p_s), p là danh sách hoặc từ điển xác suất."""
    ds = p.values() if isinstance(p, dict) else p
    return sum(float(ps) * -math.log2(ps) for ps in ds if ps)


def chi_phi(ma_hoac_do_dai, f):
    """Tổng f_s * l_s; nhận mã (từ điển chuỗi bit) hoặc từ điển độ dài."""
    return sum(f[s] * (len(c) if isinstance(c, str) else c) for s, c in ma_hoac_do_dai.items())


def la_ma_tien_to(ma):
    """Không từ mã nào là tiền tố của từ mã khác và các từ mã khác nhau."""
    tu = list(ma.values())
    return len(set(tu)) == len(tu) and not any(
        u != v and v.startswith(u) for u in tu for v in tu)


def giai_ma_tien_to(ma, bit):
    """Cắt dòng bit ngay khi phần đã đọc là một từ mã (Mệnh đề 10.9(c))."""
    nguoc, ra, u = {c: s for s, c in ma.items()}, [], ""
    for b in bit:
        u += b
        if u in nguoc:
            ra.append(nguoc[u])
            u = ""
    assert u == "", "dòng bit dừng giữa một từ mã"
    return ra


def moi_cach_doc(ma, bit):
    """Mọi thông điệp x với c*(x) = bit."""
    if not bit:
        return [[]]
    return [[s] + phan_sau for s, c in ma.items() if bit.startswith(c)
            for phan_sau in moi_cach_doc(ma, bit[len(c):])]


def do_dai_shannon(f):
    """l_s = ceil(log2(n / f_s)), tính đúng bằng số nguyên (Định lý 10.13)."""
    n = sum(f.values())
    ra = {}
    for s, fs in f.items():
        l = 0
        while fs * 2 ** l < n:                       # 2^-l > p_s
            l += 1
        ra[s] = l
    return ra


def shannon_fano(f, thu_tu=None):
    """Mã Shannon-Fano: sắp số đếm giảm dần, chia thành hai nhóm có tổng gần nhau nhất."""
    ds = sorted(thu_tu or list(f), key=lambda s: -f[s])

    def chia(nhom, tien_to, ma):
        if len(nhom) == 1:
            ma[nhom[0]] = tien_to
            return
        tong, trai, tot = sum(f[s] for s in nhom), 0, None
        for i in range(1, len(nhom)):
            trai += f[nhom[i - 1]]
            if tot is None or abs(tong - 2 * trai) < tot[0]:
                tot = (abs(tong - 2 * trai), i)
        chia(nhom[:tot[1]], tien_to + "0", ma)
        chia(nhom[tot[1]:], tien_to + "1", ma)

    ma = {}
    chia(ds, "", ma)
    return ma


# ---------------------------------------------------------------------------
# Phần thêm của gói: vết, bộ đếm, vét cạn
# ---------------------------------------------------------------------------

def ten_nut(nut):
    """Lá: ký hiệu; nút trong: "#" + số thứ tự."""
    return nut[2] if not isinstance(nut[2], tuple) else f"#{nut[1]}"


def vet_huffman(f, thu_tu):
    """Các lượt của Thuật toán 10.14: (heap trước lượt, hai đỉnh lấy ra, nút ghép).

    Mỗi nút ghi dạng (tên, trọng số); heap trước lượt sắp theo khóa.
    """
    heap = vun_heap([(f[s], i, s) for i, s in enumerate(thu_tu)])
    so_nut, hang = len(thu_tu), []
    for _ in range(len(thu_tu) - 1):
        truoc = [(ten_nut(v), v[0]) for v in sorted(heap)]
        a, b = lay_dinh(heap), lay_dinh(heap)
        moi = ghep(a, b, so_nut)
        day_vao(heap, moi)
        hang.append((truoc, [(ten_nut(a), a[0]), (ten_nut(b), b[0])], (ten_nut(moi), moi[0])))
        so_nut += 1
    return hang


def huffman_co_dem(f, thu_tu):
    """Chạy huffman nguyên thân, đếm số lần gọi VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO, GHÉP."""
    bo_dem = BoDem()
    with dem_trong_mo_dun(sys.modules[__name__], ["vun_heap", "lay_dinh", "day_vao", "ghep"], bo_dem):
        ma = huffman(f, thu_tu)
    return ma, bo_dem


def toi_uu_vet_can(f):
    """Chi phí nhỏ nhất của mã tiền tố: vét mọi bộ độ dài 1..k-1 có tổng Kraft <= 1."""
    k, ky_hieu = len(f), list(f)
    return min(sum(f[s] * l for s, l in zip(ky_hieu, bo))
               for bo in itertools.product(range(1, k), repeat=k) if tong_kraft(bo) <= 1)


def moi_cay(la):
    """Mọi cây nhị phân đầy đủ không thứ tự với tập lá la (bộ chỉ số); nút trong là cặp."""
    if len(la) == 1:
        yield la[0]
        return
    dau, con_lai = la[0], la[1:]
    for r in range(len(con_lai)):
        for nhom in itertools.combinations(con_lai, r):
            trai = (dau,) + nhom
            phai = tuple(x for x in con_lai if x not in nhom)
            for a in moi_cay(trai):
                for b in moi_cay(phai):
                    yield (a, b)


def trong_so(cay, w):
    """Trọng số của một nút: lá i nặng w[i], nút trong nặng tổng hai con."""
    return w[cay] if isinstance(cay, int) else trong_so(cay[0], w) + trong_so(cay[1], w)


def cac_nut(cay):
    yield cay
    if not isinstance(cay, int):
        yield from cac_nut(cay[0])
        yield from cac_nut(cay[1])


def chuan_tac(cay):
    """Dạng không phụ thuộc thứ tự hai con, để so hai cây."""
    return cay if isinstance(cay, int) else frozenset([chuan_tac(cay[0]), chuan_tac(cay[1])])


def do_sau_cay(cay, d=0):
    """Từ điển lá -> độ sâu."""
    if isinstance(cay, int):
        return {cay: d}
    return {**do_sau_cay(cay[0], d + 1), **do_sau_cay(cay[1], d + 1)}


def moi_cay_huffman(w):
    """Mọi cây (dạng chuẩn tắc) mà thuật toán Huffman tạo được trên các lá 0..k-1 trọng số
    w khi phá hòa tùy ý giữa các nút cùng trọng số, kể cả nút trong (Định nghĩa 10.21)."""
    ket_qua = set()

    def chay(nut):
        if len(nut) == 1:
            ket_qua.add(chuan_tac(nut[0][1]))
            return
        m1 = min(x[0] for x in nut)
        for i, a in enumerate(nut):
            if a[0] != m1:
                continue
            con_lai = nut[:i] + nut[i + 1:]
            m2 = min(x[0] for x in con_lai)
            for j, b in enumerate(con_lai):
                if b[0] == m2:
                    chay(con_lai[:j] + con_lai[j + 1:] + [(a[0] + b[0], (a[1], b[1]))])

    chay([(w[i], i) for i in range(len(w))])
    return ket_qua


if __name__ == "__main__":
    from du_lieu import MA_ABCD, MA_VI_DU_10_3, SO_DEM_AE, THU_TU_AE
    print("Mục 1.1: '1011' dưới mã a, b, c, d:", ["".join(x) for x in moi_cach_doc(MA_ABCD, "1011")])
    print("Ví dụ 10.3: '0101100111' ->", "".join(giai_ma_tien_to(MA_VI_DU_10_3, "0101100111")))
    print("Ví dụ 10.4: I(x) = %.2f bit, H = %.3f" % (luong_tin_theo_dem(SO_DEM_AE),
                                                      luong_tin_theo_dem(SO_DEM_AE) / 39))
    for bo in [(1, 1, 2), (1, 3, 3, 3, 3), (2, 2, 2, 3, 3), (2, 3, 3, 3, 3)]:
        print("Ví dụ 10.6: K%s = %s" % (bo, tong_kraft(bo)))
    print("Ví dụ 10.6: DỰNG-MÃ(2,3,3,3,3) =", dung_ma(dict(zip(range(1, 6), (2, 3, 3, 3, 3)))))
    print("Ví dụ 10.7: độ dài Shannon", do_dai_shannon(SO_DEM_AE),
          chi_phi(do_dai_shannon(SO_DEM_AE), SO_DEM_AE), "bit")
    print("Mục 2.2: Shannon-Fano", shannon_fano(SO_DEM_AE), chi_phi(shannon_fano(SO_DEM_AE), SO_DEM_AE), "bit")
    for luot, (truoc, lay, moi) in enumerate(vet_huffman(SO_DEM_AE, THU_TU_AE), 1):
        print(f"Ví dụ 10.8, lượt {luot}: heap {truoc}, lấy {lay}, ghép {moi}")
    ma, bo_dem = huffman_co_dem(SO_DEM_AE, THU_TU_AE)
    print("Ví dụ 10.8: mã", ma, chi_phi(ma, SO_DEM_AE), "bit;", bo_dem)
