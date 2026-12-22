# -*- coding: utf-8 -*-
"""Chỉ mục băm trên đĩa mô phỏng: băm tĩnh có chuỗi tràn, và băm mở rộng.

Mỗi thùng là một khối của Dia, nội dung là một dict:
  "ban_ghi": danh sách bản ghi; "tran": số hiệu khối của thùng tràn kế, hoặc None;
  với băm mở rộng còn có "g_j": độ sâu cục bộ của thùng.
Mọi lần đọc thùng đi qua bộ đếm; bảng địa chỉ thùng nằm trong bộ nhớ.

Tên hàm theo tên thủ tục trong mã giả của ghi chú: TRA-BĂM-TĨNH ->
tra_bam_tinh, CHÈN-BĂM-TĨNH -> chen_bam_tinh, TRA-BẢNG -> tra_bang,
CHÈN-MỞ-RỘNG -> chen_mo_rong, NHÂN-ĐÔI-BẢNG -> nhan_doi_bang,
TÁCH-THÙNG -> tach_thung.
Mã do học phần viết; Python 3, chỉ thư viện chuẩn.
"""

from dem_khoi import Dia


# ---------------------------------------------------------------------------
# Băm tĩnh
# ---------------------------------------------------------------------------

class BangBamTinh:
    """n_B thùng cố định, nằm trên n_B khối liền nhau; mỗi thùng chứa f_r bản ghi.

    h: hàm băm từ giá trị khóa vào {0, ..., n_B - 1}; khoa: hàm lấy khóa của bản ghi.
    """

    def __init__(self, dia, n_B, f_r, h, khoa):
        self.dia, self.n_B, self.f_r, self.h, self.khoa = dia, n_B, f_r, h, khoa
        self.dau = dia.cap_khoi(n_B)
        for j in range(n_B):
            dia.ghi(self.dau + j, {"ban_ghi": [], "tran": None})
        dia.dat_lai()

    def khoi_cua_thung(self, j):
        return self.dau + j


def tra_bam_tinh(T, v):
    """TRA-BĂM-TĨNH: mọi bản ghi có khóa v; đọc thùng h(v) và cả chuỗi tràn."""
    kq = []
    k = T.khoi_cua_thung(T.h(v))                     # tính h(v)
    while k is not None:                             # đọc thùng, đi theo chuỗi tràn
        B = T.dia.doc_ngau_nhien(k)
        kq += [r for r in B["ban_ghi"] if T.khoa(r) == v]
        k = B["tran"]
    return kq


def chen_bam_tinh(T, ban_ghi):
    """CHÈN-BĂM-TĨNH: đặt bản ghi vào khối cuối của chuỗi thùng h(v); hết chỗ thì nối thùng tràn."""
    k = T.khoi_cua_thung(T.h(T.khoa(ban_ghi)))       # tính h(v)
    B = T.dia.doc_ngau_nhien(k)                      # đọc thùng
    while B["tran"] is not None:                     # đi tới khối cuối của chuỗi
        k = B["tran"]
        B = T.dia.doc_ngau_nhien(k)
    if len(B["ban_ghi"]) < T.f_r:
        B["ban_ghi"].append(ban_ghi)
        T.dia.ghi(k, B)
        return
    moi = T.dia.cap_khoi()                           # nối thêm một thùng tràn
    T.dia.ghi(moi, {"ban_ghi": [ban_ghi], "tran": None})
    B["tran"] = moi
    T.dia.ghi(k, B)


def noi_dung_tinh(T):
    """Nội dung từng thùng (cả chuỗi tràn), mỗi thùng một danh sách khóa; không tính chi phí."""
    kq = []
    for j in range(T.n_B):
        k, khoa = T.khoi_cua_thung(j), []
        while k is not None:
            B = T.dia.xem(k)
            khoa += [T.khoa(r) for r in B["ban_ghi"]]
            k = B["tran"]
        kq.append(khoa)
    return kq


# ---------------------------------------------------------------------------
# Băm mở rộng
# ---------------------------------------------------------------------------

class BangBamMoRong:
    """Cấu trúc băm mở rộng: bảng địa chỉ 2^g mục, mục thứ pi trỏ tới số hiệu khối của thùng.

    h cho giá trị so_bit bit (32 trong ghi chú); mục được tra bằng g bit đầu của h(v).
    Lúc tạo: g = 0, một thùng rỗng có g_j = 0.
    """

    def __init__(self, dia, f_r, h, khoa, so_bit=32):
        self.dia, self.f_r, self.h, self.khoa, self.so_bit = dia, f_r, h, khoa, so_bit
        self.g = 0
        j = dia.cap_khoi()
        dia.ghi(j, {"ban_ghi": [], "tran": None, "g_j": 0})
        self.bang = [j]
        dia.dat_lai()


def tra_bang(T, v):
    """TRA-BẢNG: số hiệu khối của thùng mà mục mang g bit đầu của h(v) trỏ tới.

    Bảng địa chỉ nằm trong bộ nhớ, nên bước này không đọc khối nào.
    Với g = 0, bảng có một mục, chỉ số 0.
    """
    chuoi = format(T.h(v), "0%db" % T.so_bit)        # h(v) viết thành so_bit bit
    tien_to = chuoi[:T.g]                            # g bit đầu
    pi = int(tien_to, 2) if tien_to else 0           # g = 0: chỉ có mục 0
    return T.bang[pi]                                # thùng của mục pi


def tra_mo_rong(T, v):
    """Tra cứu: mọi bản ghi có khóa v; đọc 1 thùng, cộng chuỗi tràn nếu có."""
    kq, k = [], tra_bang(T, v)
    while k is not None:
        B = T.dia.doc_ngau_nhien(k)
        kq += [r for r in B["ban_ghi"] if T.khoa(r) == v]
        k = B["tran"]
    return kq


def chen_mo_rong(T, ban_ghi):
    """CHÈN-MỞ-RỘNG: thêm bản ghi, giữ ba điều kiện (I1)-(I3) của cấu trúc.

    Mỗi lần thử lại, độ sâu cục bộ của thùng chứa v tăng 1; luật dừng nối thùng
    tràn khi mọi bản ghi cùng giá trị băm với v hoặc g_j đã bằng số bit của h.
    """
    v = T.khoa(ban_ghi)
    while True:
        j = tra_bang(T, v)                           # tra bảng
        B = T.dia.doc_ngau_nhien(j)                  # đọc thùng
        if len(B["ban_ghi"]) < T.f_r:                # chèn khi còn chỗ
            B["ban_ghi"].append(ban_ghi)
            T.dia.ghi(j, B)
            return
        cung_bam = all(T.h(T.khoa(r)) == T.h(v) for r in B["ban_ghi"])
        if B["g_j"] == T.so_bit or cung_bam:         # kiểm luật dừng
            noi_thung_tran(T, j, B, ban_ghi)
            return
        if B["g_j"] == T.g:                          # nhân đôi bảng khi cần
            nhan_doi_bang(T)
        tach_thung(T, j, B)                          # tách thùng, rồi thử lại


def noi_thung_tran(T, j, B, ban_ghi):
    """Luật dừng: chèn vào khối cuối của chuỗi tràn của thùng j; hết chỗ thì nối thêm khối."""
    k = j
    while B["tran"] is not None:                     # đi tới khối cuối của chuỗi
        k = B["tran"]
        B = T.dia.doc_ngau_nhien(k)
    if len(B["ban_ghi"]) == T.f_r:                   # nối thùng tràn
        moi = T.dia.cap_khoi()
        B["tran"] = moi
        T.dia.ghi(k, B)
        k, B = moi, {"ban_ghi": [], "tran": None, "g_j": B["g_j"]}
    B["ban_ghi"].append(ban_ghi)
    T.dia.ghi(k, B)


def nhan_doi_bang(T):
    """NHÂN-ĐÔI-BẢNG: thay mỗi mục pi' bằng hai mục pi'0, pi'1 cùng trỏ thùng cũ.

    Chỉ chép 2^(g+1) con trỏ trong bộ nhớ, không đọc ghi khối nào.
    Mục pi' ở vị trí i thành hai mục ở vị trí 2i và 2i + 1.
    """
    moi = []
    for j in T.bang:
        moi += [j, j]                                # pi'0 và pi'1
    T.bang = moi
    T.g += 1


def tach_thung(T, j, B):
    """TÁCH-THÙNG: chia thùng j (nội dung B, g_j < g) thành j và thùng mới z.

    Trong 2^(g - g_j) mục liên tiếp trỏ tới j, nửa sau trỏ sang z; bản ghi có
    bit thứ beta = g_j + 1 của giá trị băm bằng 1 chuyển sang z. Ghi 2 thùng.
    """
    beta = B["g_j"] + 1
    z = T.dia.cap_khoi()                             # tạo thùng mới z
    dau = T.bang.index(j)                            # mục đầu tiên trỏ tới j
    so_muc = 2 ** (T.g - B["g_j"])
    for pi in range(dau + so_muc // 2, dau + so_muc):
        T.bang[pi] = z                               # nửa sau trỏ tới z
    B["g_j"] = beta                                  # g_j <- beta, g_z <- beta
    Z = {"ban_ghi": [], "tran": None, "g_j": beta}
    giu = []
    for r in B["ban_ghi"]:                           # chuyển bản ghi có bit beta bằng 1
        chuoi = format(T.h(T.khoa(r)), "0%db" % T.so_bit)
        if chuoi[beta - 1] == "1":
            Z["ban_ghi"].append(r)
        else:
            giu.append(r)
    B["ban_ghi"] = giu
    if Z["ban_ghi"] and B["tran"] is not None:       # chuỗi tràn cùng giá trị băm
        Z["tran"], B["tran"] = B["tran"], None       # đi theo bản ghi của nó
    T.dia.ghi(j, B)
    T.dia.ghi(z, Z)


def trang_thai(T, ten=lambda r: r):
    """Trạng thái để in và so: g và danh sách (các mục, nội dung, g_j) theo thứ tự mục.

    Mục viết thành chuỗi g bit; nội dung gồm cả chuỗi tràn; không tính chi phí.
    """
    kq = []
    for pi, j in enumerate(T.bang):
        muc = format(pi, "0%db" % T.g) if T.g else ""
        if kq and kq[-1][3] == j:
            kq[-1][0].append(muc)
            continue
        B, noi_dung, k = T.dia.xem(j), [], j
        while k is not None:
            C = T.dia.xem(k)
            noi_dung += [ten(r) for r in C["ban_ghi"]]
            k = C["tran"]
        kq.append(([muc], noi_dung, B["g_j"], j))
    return T.g, [(m, nd, gj) for m, nd, gj, _ in kq]


def kiem_bat_bien(T):
    """Kiểm (I1) g_j <= g; (I2) đúng 2^(g - g_j) mục liên tiếp chung g_j bit đầu
    trỏ tới thùng j; (I3) bản ghi của thùng j mang tiền tố của j. Trả danh sách lỗi."""
    loi = []
    for j in sorted(set(T.bang)):
        B = T.dia.xem(j)
        g_j = B["g_j"]
        muc = [pi for pi, b in enumerate(T.bang) if b == j]
        if g_j > T.g:
            loi.append("(I1) thùng %d có g_j = %d > g = %d" % (j, g_j, T.g))
            continue
        tien_to = muc[0] >> (T.g - g_j)
        lien_tiep = muc == list(range(muc[0], muc[0] + len(muc)))
        if len(muc) != 2 ** (T.g - g_j) or not lien_tiep:
            loi.append("(I2) thùng %d có các mục %r" % (j, muc))
            continue
        k = j
        while k is not None:
            C = T.dia.xem(k)
            for r in C["ban_ghi"]:
                if T.h(T.khoa(r)) >> (T.so_bit - g_j) != tien_to:
                    loi.append("(I3) bản ghi %r sai tiền tố ở thùng %d" % (r, j))
            k = C["tran"]
    return loi


if __name__ == "__main__":
    # Chèn mười khóa với h(x) = x mod 8 viết thành 3 bit, mỗi thùng 3 bản ghi.
    T = BangBamMoRong(Dia(), f_r=3, h=lambda x: x % 8, khoa=lambda x: x, so_bit=3)
    for x in (2, 3, 5, 7, 11, 17, 19, 23, 29, 31):
        chen_mo_rong(T, x)
        print("chèn %2d:" % x, trang_thai(T))
