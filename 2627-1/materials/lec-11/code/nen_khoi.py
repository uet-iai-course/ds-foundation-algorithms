# -*- coding: utf-8 -*-
"""Nén ảnh theo khối 8 x 8: DCT, lượng tử hóa, mã loạt–biên độ (Mục 4).

Các hàm PHẦN-TỬ-T, LÀM-TRÒN, DỊCH-MỨC, DCT-KHỐI, IDCT-KHỐI, LƯỢNG-TỬ, GIẢI-LƯỢNG-TỬ,
CỘNG-128-LÀM-TRÒN-CẮT, GHI-LOẠT, GHI-HỆ-SỐ, ĐỌC-HỆ-SỐ và hằng ZIGZAG chép nguyên văn
từ năm khối mã của Mục 4.3. Phần thêm của gói:
- ma_tran_Q, beta: bước lượng tử và cận sai số của Định lý 11.29;
- luong_tu_cat_cut: lượng tử bằng phép chia nguyên như DCT.C (Nhận xét 11.31);
- day_zigzag, khoi_tu_day, so_bit_ma_so, rms: công cụ cho các ví dụ;
- nen_anh, giai_nen_anh, do_sai_so: Thuật toán 11.27 cho cả ảnh, bộ đếm loạt mang
  từ khối này sang khối sau; dòng nén là bộ (q, m_h, m_w, chuỗi bit).

Khối là danh sách 8 hàng, mỗi hàng 8 số; ảnh là danh sách hàng.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 4.3), giữ nguyên thân
# ---------------------------------------------------------------------------

import math


def phan_tu_T(u, xi):
    """Phần tử T[u][xi] của ma trận DCT 8x8."""
    if u == 0:
        return 1 / math.sqrt(8)
    return 0.5 * math.cos((2 * xi + 1) * u * math.pi / 16)


def lam_tron(z):
    """Làm tròn tới số nguyên gần nhất, phần lẻ 1/2 làm tròn xa số 0."""
    return int(math.copysign(math.floor(abs(z) + 0.5), z))


def dich_muc(P):
    """DỊCH-MỨC: A = P - 128."""
    return [[p - 128 for p in hang] for hang in P]

def dct_khoi(A):
    """DCT-KHỐI theo định nghĩa: mỗi F[u][v] là tổng 64 số hạng."""
    F = [[0.0] * 8 for _ in range(8)]
    for u in range(8):
        for v in range(8):
            for xi in range(8):
                for eta in range(8):
                    F[u][v] += phan_tu_T(u, xi) * A[xi][eta] * phan_tu_T(v, eta)
    return F


def idct_khoi(G):
    """IDCT-KHỐI theo định nghĩa: A = T^T G T."""
    A = [[0.0] * 8 for _ in range(8)]
    for xi in range(8):
        for eta in range(8):
            for u in range(8):
                for v in range(8):
                    A[xi][eta] += phan_tu_T(u, xi) * G[u][v] * phan_tu_T(v, eta)
    return A

def luong_tu(F, q):
    """LƯỢNG-TỬ: chia cho Q[u][v] = 1 + (1 + u + v) q rồi làm tròn."""
    return [[lam_tron(F[u][v] / (1 + (1 + u + v) * q)) for v in range(8)]
            for u in range(8)]


def giai_luong_tu(F_mu, q):
    """GIẢI-LƯỢNG-TỬ: nhân lại với Q[u][v]."""
    return [[F_mu[u][v] * (1 + (1 + u + v) * q) for v in range(8)]
            for u in range(8)]


def cong_128_lam_tron_cat(A):
    """CỘNG-128-LÀM-TRÒN-CẮT: điểm ảnh tái tạo trong [0, 255]."""
    return [[min(255, max(0, lam_tron(a + 128))) for a in hang] for hang in A]

# Thứ tự zigzag: theo đường chéo s = u + v; s chẵn đi lên, s lẻ đi xuống.
ZIGZAG = sorted(((u, v) for u in range(8) for v in range(8)),
                key=lambda o: (o[0] + o[1], o[0] if (o[0] + o[1]) % 2 else -o[0]))


def ghi_loat(bit, loat):
    """Mã loạt: '00' rồi 4 bit của (loat - 1), với 1 <= loat <= 16."""
    bit.append("00" + format(loat - 1, "04b"))


def ghi_he_so(F_mu, bit, loat):
    """GHI-HỆ-SỐ: nối mã của một khối vào bit; trả bộ đếm loạt mang sang khối sau."""
    for u, v in ZIGZAG:
        h = F_mu[u][v]
        if h == 0:
            loat += 1                                   # đếm số 0
            if loat == 16:
                ghi_loat(bit, 16)
                loat = 0
            continue
        if loat > 0:                                    # đóng loạt số 0
            ghi_loat(bit, loat)
            loat = 0
        b = abs(h).bit_length()                         # số bit của biên độ
        tien_to = format(b + 1, "03b") if b < 3 else format(b + 5, "04b")
        bien_do = h if h > 0 else h + (1 << b) - 1      # số âm cộng 2^b - 1
        bit.append(tien_to + format(bien_do, "0%db" % b))
    return loat

def doc_he_so(chuoi, vt, con_lai):
    """ĐỌC-HỆ-SỐ: đọc một khối từ chuỗi bit tại vị trí vt.

    con_lai là số số 0 của loạt đọc dở từ khối trước; trả (khối, vt, con_lai).
    """
    day = []
    while len(day) < 64:
        if con_lai > 0:
            day.append(0)
            con_lai -= 1
        elif chuoi[vt:vt + 2] == "00":                  # mã loạt
            con_lai = int(chuoi[vt + 2:vt + 6], 2) + 1
            vt += 6
        else:                                           # mã số khác 0
            if chuoi[vt] == "0":
                b, vt = int(chuoi[vt:vt + 3], 2) - 1, vt + 3
            else:
                b, vt = int(chuoi[vt:vt + 4], 2) - 5, vt + 4
            a, vt = int(chuoi[vt:vt + b], 2), vt + b
            day.append(a if a >= 1 << (b - 1) else a - (1 << b) + 1)
    khoi = [[0] * 8 for _ in range(8)]
    for (u, v), h in zip(ZIGZAG, day):
        khoi[u][v] = h
    return khoi, vt, con_lai


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def ma_tran_Q(q):
    """Q[u][v] = 1 + (1 + u + v) q (Định nghĩa 11.25)."""
    return [[1 + (1 + u + v) * q for v in range(8)] for u in range(8)]


def beta(q):
    """beta(q) = 1/2 * sqrt(tổng Q[u][v]^2 / 64) (Định lý 11.29)."""
    return 0.5 * math.sqrt(sum(Q * Q for hang in ma_tran_Q(q) for Q in hang) / 64)


def luong_tu_cat_cut(F, q):
    """Lượng tử bằng phép chia nguyên: cắt cụt thương về phía 0 (Nhận xét 11.31)."""
    return [[int(F[u][v] / (1 + (1 + u + v) * q)) for v in range(8)] for u in range(8)]


def day_zigzag(K):
    """64 phần tử của khối K theo thứ tự zigzag."""
    return [K[u][v] for u, v in ZIGZAG]


def khoi_tu_day(day, thu_tu=None):
    """Khối có phần tử thứ i theo thu_tu (mặc định ZIGZAG) bằng day[i]."""
    K = [[0] * 8 for _ in range(8)]
    for (u, v), h in zip(thu_tu or ZIGZAG, day):
        K[u][v] = h
    return K


def so_bit_ma_so(h):
    """Số bit mã của số h != 0: tiền tố 3 hoặc 4 bit cộng kappa bit biên độ."""
    b = abs(h).bit_length()
    return (3 if b < 3 else 4) + b


def rms(X, Y):
    """Sai số RMS giữa hai ma trận (hoặc ảnh) cùng cỡ."""
    hieu = [(a - b) ** 2 for hx, hy in zip(X, Y) for a, b in zip(hx, hy)]
    return math.sqrt(sum(hieu) / len(hieu))


def cac_khoi(x):
    """Các khối 8 x 8 của ảnh x, theo từng dải 8 hàng, trái sang phải: (hàng, cột, khối)."""
    for i in range(0, len(x), 8):
        for j in range(0, len(x[0]), 8):
            yield i, j, [hang[j:j + 8] for hang in x[i:i + 8]]


def nen_anh(x, q, dct=dct_khoi):
    """NÉN-ẢNH (Thuật toán 11.27): trả (q, m_h, m_w, chuỗi bit)."""
    bit, loat = [], 0
    for _, _, P in cac_khoi(x):
        loat = ghi_he_so(luong_tu(dct(dich_muc(P)), q), bit, loat)
    if loat > 0:
        ghi_loat(bit, loat)                    # mã loạt cuối
    return q, len(x), len(x[0]), "".join(bit)


def giai_nen_anh(dong, idct=idct_khoi):
    """GIẢI-NÉN-ẢNH (Thuật toán 11.27): ảnh tái tạo từ (q, m_h, m_w, chuỗi bit)."""
    q, m_h, m_w, chuoi = dong
    y = [[0] * m_w for _ in range(m_h)]
    vt, con_lai = 0, 0
    for i in range(0, m_h, 8):
        for j in range(0, m_w, 8):
            F_mu, vt, con_lai = doc_he_so(chuoi, vt, con_lai)
            P = cong_128_lam_tron_cat(idct(giai_luong_tu(F_mu, q)))
            for a in range(8):
                y[i + a][j:j + 8] = P[a]
    assert vt == len(chuoi) and con_lai == 0, "dòng bit thừa hoặc thiếu"
    return y


def do_sai_so(x, y):
    """ĐO-SAI-SỐ: E_RMS giữa ảnh gốc và ảnh tái tạo (Định nghĩa 11.1)."""
    return rms(x, y)


if __name__ == "__main__":
    from du_lieu import KHOI_CHEETAH
    F = dct_khoi(dich_muc(KHOI_CHEETAH))
    F_mu = luong_tu(F, 2)
    bit = []
    loat = ghi_he_so(F_mu, bit, 0)
    print("Ví dụ 11.8: F00 =", round(F[0][0], 6))
    print("Ví dụ 11.9: dãy zigzag", day_zigzag(F_mu)[:15], "...")
    print(f"  {len(bit)} mã, bộ đếm loạt {loat}, {sum(map(len, bit)) + 6} bit kể cả mã loạt cuối")
    P_tt = cong_128_lam_tron_cat(idct_khoi(giai_luong_tu(F_mu, 2)))
    print("  hàng 0 tái tạo:", P_tt[0], "; RMS =", round(rms(KHOI_CHEETAH, P_tt), 2))
    print("beta(1), beta(2), beta(3) =", [round(beta(q), 2) for q in (1, 2, 3)])
