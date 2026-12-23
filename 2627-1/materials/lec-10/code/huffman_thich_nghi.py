# -*- coding: utf-8 -*-
"""Huffman thích nghi: tính chất anh em, phép tăng-đổi, ký hiệu mới, co và dựng lại (Mục 3).

Lớp Cay và các hàm NÚT-CUỐI-KHỐI, ĐỔI-NÚT, CẬP-NHẬT-CÂY (Thuật toán 10.23),
ma_tu, THÊM-LÁ, MÃ-HÓA-THÍCH-NGHI, GIẢI-MÃ-THÍCH-NGHI (Thuật toán 10.26, bỏ
qua bước co) chép nguyên văn từ ba khối mã của Mục 3.2 và 3.3. Các hàm còn
lại là phần thêm của gói: kiểm tính chất anh em trên danh sách vị trí, vết
một lần CẬP-NHẬT-CÂY (Ví dụ 10.12, 10.13), bản có bộ đếm, dựng cây từ thứ tự
lấy ra khỏi heap, CO-VÀ-DỰNG-LẠI, bộ mã và bộ giải mã có bước co với ngưỡng
W_max, mọi lần chạy Huffman khi phá hòa tùy ý, kiểm tính chất anh em trên cây
không có danh sách, bộ giải mã thiếu phép đổi (Tình huống 10.3), số Fibonacci
(Nhận xét 10.43).

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import heapq
import sys

from bo_dem import BoDem, dem_trong_mo_dun


# ---------------------------------------------------------------------------
# Lớp và các hàm của ghi chú (Mục 3.2, 3.3), giữ nguyên thân
# ---------------------------------------------------------------------------

class Cay:
    """Cây có trọng số lưu theo vị trí; chỉ số cuối là gốc."""
    def __init__(self, w, ky_hieu, con):
        self.w, self.ky_hieu, self.con = list(w), list(ky_hieu), list(con)
        self.dung_cha()

    def dung_cha(self):
        """Tính cha của mọi nút và vị trí lá của mọi ký hiệu."""
        self.cha = [None] * len(self.w)
        for i, c in enumerate(self.con):
            if c:
                self.cha[c[0]] = self.cha[c[1]] = i
        self.la = {s: i for i, s in enumerate(self.ky_hieu) if s is not None}

def nut_cuoi_khoi(cay, v):
    """NÚT-CUỐI-KHỐI: vị trí lớn nhất có cùng trọng số với v; quét lên."""
    u = v
    while u + 1 < len(cay.w) and cay.w[u + 1] == cay.w[v]:
        u += 1
    return u

def doi_nut(cay, v, u):
    """ĐỔI-NÚT: đổi hai cây con ở vị trí v, u; mỗi vị trí giữ cha của nó."""
    for ds in (cay.w, cay.ky_hieu, cay.con):
        ds[v], ds[u] = ds[u], ds[v]
    cay.dung_cha()                             # O(k); cài đặt thật sửa O(1) con trỏ

def cap_nhat_cay(cay, s):
    """CẬP-NHẬT-CÂY: tăng lá s và các tổ tiên, giữ tính chất anh em."""
    v, goc = cay.la[s], len(cay.w) - 1
    while v != goc:
        u = nut_cuoi_khoi(cay, v)              # tìm cuối khối
        if u != v:
            doi_nut(cay, v, u)                 # đổi
            v = u
        cay.w[v] += 1                          # tăng
        v = cay.cha[v]                         # lên cha
    cay.w[goc] += 1

def ma_tu(cay, s):
    """Từ mã của s: trong mỗi cặp, vị trí lẻ (#1, #3, ...) nhận bit 1."""
    bit, v = [], cay.la[s]
    while cay.cha[v] is not None:
        bit.append("1" if v % 2 == 0 else "0")   # chỉ số chẵn = vị trí lẻ
        v = cay.cha[v]
    return "".join(reversed(bit))

def them_la(cay, s):
    """THÊM-LÁ: #1 thành nút trong có hai con: lá mới s (trọng số 0) ở #1, nút cũ ở #2."""
    dich = lambda c: c and (c[0] + 2, c[1] + 2)       # mọi vị trí cũ lùi 2
    cay.w = [0, cay.w[0]] + cay.w
    cay.ky_hieu = [s, cay.ky_hieu[0], None] + cay.ky_hieu[1:]
    cay.con = [None, dich(cay.con[0]), (0, 1)] + [dich(c) for c in cay.con[1:]]
    cay.dung_cha()

def ma_hoa_thich_nghi(x):
    """MÃ-HÓA-THÍCH-NGHI, bỏ qua bước co (gốc chưa đạt W_max)."""
    cay, ra = Cay([1, 1, 2], ["ESCAPE", "EOS", None], [None, None, (0, 1)]), []
    for s in x:
        if s in cay.la:
            ra.append(ma_tu(cay, s))
        else:
            ra.append(ma_tu(cay, "ESCAPE") + format(ord(s), "08b"))
            them_la(cay, s)
        cap_nhat_cay(cay, s)
    return "".join(ra) + ma_tu(cay, "EOS")

def giai_ma_thich_nghi(bit):
    """GIẢI-MÃ-THÍCH-NGHI, bỏ qua bước co như bộ mã."""
    cay, ra, i = Cay([1, 1, 2], ["ESCAPE", "EOS", None], [None, None, (0, 1)]), [], 0
    while True:
        v = len(cay.w) - 1                     # đọc từ mã: đi từ gốc tới lá
        while cay.con[v]:
            chan, le = sorted(cay.con[v])      # chỉ số chẵn nhận bit 1
            v = chan if bit[i] == "1" else le
            i += 1
        s = cay.ky_hieu[v]
        if s == "EOS":
            return "".join(ra)
        if s == "ESCAPE":                      # ký hiệu mới: 8 bit thô
            s, i = chr(int(bit[i:i + 8], 2)), i + 8
            them_la(cay, s)
        ra.append(s)
        cap_nhat_cay(cay, s)                   # cập nhật như bộ mã


# ---------------------------------------------------------------------------
# Phần thêm của gói: danh sách vị trí, tính chất anh em, vết, bộ đếm
# ---------------------------------------------------------------------------

def sao_chep(cay):
    return Cay(cay.w, cay.ky_hieu, cay.con)


def ten(cay, i):
    """Tên nút ở chỉ số i: ký hiệu của lá, hoặc "(tên con, tên con)"; nút trong có con
    là nút trong được ghi bằng vị trí "#j" của con đó."""
    if cay.ky_hieu[i] is not None:
        return cay.ky_hieu[i]
    a, b = cay.con[i]
    ten_con = lambda j: cay.ky_hieu[j] if cay.ky_hieu[j] is not None else f"#{j + 1}"
    return f"({ten_con(a)}, {ten_con(b)})"


def danh_sach(cay):
    """Danh sách (tên, trọng số) theo vị trí #1, #2, ..."""
    return [(ten(cay, i), w) for i, w in enumerate(cay.w)]


def do_dai_ma(cay):
    return {s: len(ma_tu(cay, s)) for s in cay.la}


def kiem_anh_em(cay, cho_phep_thieu=None):
    """Danh sách vị trí của cay thỏa (I1)-(I4) của Định lý 10.25 với mọi nút trong:
    trọng số không giảm; #(2j-1), #2j là anh em; nút trong nặng bằng tổng hai con;
    mỗi nút đứng trước cha; gốc ở cuối. cho_phep_thieu: chỉ số một nút trong được
    phép nhẹ hơn tổng hai con đúng 1 (bất biến I3 giữa chừng)."""
    w, n = cay.w, len(cay.w)
    if any(w[i] > w[i + 1] for i in range(n - 1)):
        return False
    if cay.cha[n - 1] is not None or any(cay.cha[i] is None for i in range(n - 1)):
        return False
    if any(cay.cha[2 * j] != cay.cha[2 * j + 1] for j in range((n - 1) // 2)):
        return False
    for i, c in enumerate(cay.con):
        if c:
            thieu = 1 if i == cho_phep_thieu else 0
            if w[i] != w[c[0]] + w[c[1]] - thieu or max(c) >= i:
                return False
    return True


def to_tien(cay, v):
    """Tập chỉ số các tổ tiên thực sự của v."""
    ra, u = set(), cay.cha[v]
    while u is not None:
        ra.add(u)
        u = cay.cha[u]
    return ra


def vet_cap_nhat(cay, s):
    """Chạy CẬP-NHẬT-CÂY(s) trên cay, ghi mỗi lượt: (vị trí #v, trọng số, vị trí cuối khối,
    có đổi không, trọng số sau khi tăng, vị trí cha). Các bước như cap_nhat_cay; mỗi lượt
    kiểm Bổ đề 10.24 và bất biến (I1)-(I4) của Định lý 10.25."""
    hang, v, goc = [], cay.la[s], len(cay.w) - 1
    while v != goc:
        assert kiem_anh_em(cay, cho_phep_thieu=v if cay.con[v] else None)
        u = nut_cuoi_khoi(cay, v)
        con_chau = {i for i in range(len(cay.w)) if v in to_tien(cay, i)}
        assert u not in to_tien(cay, v) and u not in con_chau        # Bổ đề 10.24
        q = cay.w[v]
        if u != v:
            doi_nut(cay, v, u)
            v_moi = u
        else:
            v_moi = v
        cay.w[v_moi] += 1
        hang.append((v + 1, q, u + 1, u != v, cay.w[v_moi], cay.cha[v_moi] + 1))
        v = cay.cha[v_moi]
    cay.w[goc] += 1
    return hang


def cap_nhat_cay_co_dem(cay, s, bo_dem):
    """Chạy cap_nhat_cay nguyên thân, đếm NÚT-CUỐI-KHỐI (số lượt) và ĐỔI-NÚT."""
    with dem_trong_mo_dun(sys.modules[__name__], ["nut_cuoi_khoi", "doi_nut"], bo_dem):
        cap_nhat_cay(cay, s)


# ---------------------------------------------------------------------------
# Phần thêm của gói: dựng cây theo Thuật toán 10.14, co và dựng lại, bộ mã có bước co
# ---------------------------------------------------------------------------

def dung_cay_huffman(trong_so, ky_hieu):
    """Chạy các lượt của Thuật toán 10.14 trên các lá (trọng_số[i], i, ký_hiệu[i]); danh sách
    vị trí là thứ tự các nút bị lấy ra khỏi heap, gốc ở cuối (bước dựng lại của 10.26)."""
    heap = [(w, i, ("la", i)) for i, w in enumerate(trong_so)]
    heapq.heapify(heap)
    vi_tri, w, kh, con, so_nut = {}, [], [], [], len(trong_so)

    def ghi(nut):
        vi_tri[nut[1]] = len(w)
        w.append(nut[0])
        if nut[2][0] == "la":
            kh.append(ky_hieu[nut[2][1]])
            con.append(None)
        else:
            kh.append(None)
            con.append((vi_tri[nut[2][1]], vi_tri[nut[2][2]]))

    for _ in range(len(trong_so) - 1):
        a, b = heapq.heappop(heap), heapq.heappop(heap)
        ghi(a)
        ghi(b)
        heapq.heappush(heap, (a[0] + b[0], so_nut, ("trong", a[1], b[1])))
        so_nut += 1
    ghi(heapq.heappop(heap))
    return Cay(w, kh, con)


def co_va_dung_lai(cay):
    """CO-VÀ-DỰNG-LẠI (Thuật toán 10.26): giữ các lá theo vị trí cũ, #1 trước, co mỗi
    trọng số thành floor((w + 1) / 2), rồi dựng lại cây bằng Thuật toán 10.14."""
    la = [i for i in range(len(cay.w)) if cay.ky_hieu[i] is not None]
    moi = dung_cay_huffman([(cay.w[i] + 1) // 2 for i in la], [cay.ky_hieu[i] for i in la])
    cay.w, cay.ky_hieu, cay.con = moi.w, moi.ky_hieu, moi.con
    cay.dung_cha()


def cay_khoi_tao():
    return Cay([1, 1, 2], ["ESCAPE", "EOS", None], [None, None, (0, 1)])


def ma_hoa_thich_nghi_co(x, W_max, bo_dem=None):
    """MÃ-HÓA-THÍCH-NGHI đủ các bước của Thuật toán 10.26, kể cả bước co khi gốc nặng W_max.
    bo_dem (nếu có) ghi "lần co", "gốc sau co lớn nhất", "ký hiệu giữa hai lần co nhỏ nhất"."""
    cay, ra, lan_co_truoc = cay_khoi_tao(), [], None
    for t, s in enumerate(x):
        if s in cay.la:
            ra.append(ma_tu(cay, s))
        else:
            ra.append(ma_tu(cay, "ESCAPE") + format(ord(s), "08b"))
            them_la(cay, s)
        if cay.w[-1] == W_max:
            co_va_dung_lai(cay)
            if bo_dem is not None:
                bo_dem["lần co"] += 1
                bo_dem.ghi_lon_nhat("gốc sau co lớn nhất", cay.w[-1])
                if lan_co_truoc is not None:
                    bo_dem["ký hiệu giữa hai lần co nhỏ nhất"] = min(
                        bo_dem.get("ký hiệu giữa hai lần co nhỏ nhất", t), t - lan_co_truoc)
                bo_dem.ghi_lon_nhat("số lá", len(cay.la))
            lan_co_truoc = t
            assert kiem_anh_em(cay)
        cap_nhat_cay(cay, s)
    return "".join(ra) + ma_tu(cay, "EOS")


def giai_ma_thich_nghi_co(bit, W_max):
    """GIẢI-MÃ-THÍCH-NGHI đủ các bước của Thuật toán 10.26, cùng bước co như bộ mã."""
    cay, ra, i = cay_khoi_tao(), [], 0
    while True:
        v = len(cay.w) - 1
        while cay.con[v]:
            chan, le = sorted(cay.con[v])
            v = chan if bit[i] == "1" else le
            i += 1
        s = cay.ky_hieu[v]
        if s == "EOS":
            assert i == len(bit)
            return "".join(ra)
        if s == "ESCAPE":
            s, i = chr(int(bit[i:i + 8], 2)), i + 8
            them_la(cay, s)
        ra.append(s)
        if cay.w[-1] == W_max:
            co_va_dung_lai(cay)
        cap_nhat_cay(cay, s)


def cap_nhat_khong_doi(cay, s):
    """CẬP-NHẬT-CÂY bị cài thiếu ĐỔI-NÚT (Tình huống 10.3): chỉ tăng lá và các tổ tiên."""
    v, goc = cay.la[s], len(cay.w) - 1
    while v != goc:
        cay.w[v] += 1
        v = cay.cha[v]
    cay.w[goc] += 1


# ---------------------------------------------------------------------------
# Phần thêm của gói: mọi lần chạy Huffman, tính chất anh em trên cây không có danh sách
# ---------------------------------------------------------------------------

def moi_lan_chay(trong_so, ky_hieu):
    """Mọi danh sách vị trí (dạng Cay) mà một lần chạy Huffman tạo ra khi phá hòa tùy ý:
    mỗi lượt lấy một nút nhẹ nhất rồi một nút nhẹ nhất trong phần còn lại."""
    ket_qua = []

    def chay(heap, w, kh, con):
        if len(heap) == 1:
            nut = heap[0]
            ket_qua.append(Cay(w + [nut[0]], kh + [nut[1]], con + [nut[2]]))
            return
        m1 = min(x[0] for x in heap)
        for i, a in enumerate(heap):
            if a[0] != m1:
                continue
            con_lai = heap[:i] + heap[i + 1:]
            m2 = min(x[0] for x in con_lai)
            for j, b in enumerate(con_lai):
                if b[0] != m2:
                    continue
                pa, pb = len(w), len(w) + 1
                moi = (a[0] + b[0], None, (pa, pb))
                chay(con_lai[:j] + con_lai[j + 1:] + [moi],
                     w + [a[0], b[0]], kh + [a[1], b[1]], con + [a[2], b[2]])

    chay([(t, s, None) for t, s in zip(trong_so, ky_hieu)], [], [], [])
    return ket_qua


def co_tinh_chat_anh_em(cay, w):
    """Cây nhị phân đầy đủ dạng cặp lồng nhau (lá là chỉ số, trọng số w[i]) có xếp được thành
    danh sách thỏa Định nghĩa 10.21 không; thử mọi nút nhẹ nhất ở vị trí #1."""
    from huffman import cac_nut, trong_so
    nut = [v for v in cac_nut(cay) if v is not cay]
    anh_em = {}
    for v in cac_nut(cay):
        if not isinstance(v, int):
            anh_em[id(v[0])], anh_em[id(v[1])] = v[1], v[0]
    wt = {id(v): trong_so(v, w) for v in cac_nut(cay)}

    def xep(con_lai):
        if not con_lai:
            return True
        m = min(wt[id(v)] for v in con_lai)
        for a in con_lai:
            if wt[id(a)] != m:
                continue
            b = anh_em[id(a)]
            if not any(v is b for v in con_lai):
                continue
            sau = [v for v in con_lai if v is not a and v is not b]
            if sau and min(wt[id(v)] for v in sau) < wt[id(b)]:
                continue
            if xep(sau):
                return True
        return False

    return xep(nut)


def fib(i):
    """fib(0) = fib(1) = 1, fib(i) = fib(i - 1) + fib(i - 2) (Đọc thêm)."""
    a, b = 1, 1
    for _ in range(i):
        a, b = b, a + b
    return a


if __name__ == "__main__":
    from du_lieu import cay_vi_du_10_11, cay_vi_du_10_14
    cay = cay_vi_du_10_11()
    print("Ví dụ 10.11:", danh_sach(cay), {s: ma_tu(cay, s) for s in "ABCDE"})
    for lan in range(1, 5):
        hang = vet_cap_nhat(cay, "A")
        print(f"Tăng A lần {lan}: các lượt {hang}; danh sách {cay.w}")
    print("Ví dụ 10.13: độ dài từ mã", do_dai_ma(cay))
    cay = cay_vi_du_10_14()
    them_la(cay, "E")
    print("Ví dụ 10.14, sau THÊM-LÁ:", danh_sach(cay))
    cap_nhat_cay(cay, "E")
    print("Ví dụ 10.14, sau CẬP-NHẬT-CÂY:", cay.w, "E =", ma_tu(cay, "E"), "A =", ma_tu(cay, "A"))
    cay = dung_cay_huffman([1, 3, 5, 7], list("ABCD"))
    print("Ví dụ 10.15:", danh_sach(cay), do_dai_ma(cay))
    bit = ma_hoa_thich_nghi("a")
    print("Câu hỏi tự kiểm tra Mục 3: 'a' ->", bit, "->", repr(giai_ma_thich_nghi(bit)))
