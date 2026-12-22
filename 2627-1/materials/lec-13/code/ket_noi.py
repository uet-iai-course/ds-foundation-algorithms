# -*- coding: utf-8 -*-
"""Các thuật toán kết nối của ghi chú Bài 13 (Mục 1, 4, 5).

Quy ước: thuộc tính kết nối là thành phần đầu của mỗi bản ghi của r và s;
bản ghi ghép t_r . t_s là t_r nối với t_s bỏ thành phần đầu (kết nối tự nhiên).
Tên hàm ứng với tên thủ tục trong giả mã: vong_lap_long = VÒNG-LẶP-LỒNG,
nap_nhom = NẠP-NHÓM, ghep_khoi = GHÉP-KHỐI, ket_noi_theo_khoi =
KẾT-NỐI-THEO-KHỐI, ket_noi_dung_chi_muc = KẾT-NỐI-DÙNG-CHỈ-MỤC, lay_nhom =
LẤY-NHÓM, ket_noi_tron = KẾT-NỐI-TRỘN, phan_hoach = PHÂN-HOẠCH, dung = DỰNG,
do = DÒ, ket_noi_bam = KẾT-NỐI-BĂM, phan_hoach_lai = PHÂN-HOẠCH-LAI.
Chỉ mục trên s được thay bằng từ điển Python (vai TÌM của B+-Tree hay tra băm);
bảng băm của bước dựng cũng là từ điển, hàm băm của nó (hash của Python) khác h.
Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from dem_khoi import Dia, tao_tep


def ghep(t_r, t_s):
    """Bản ghi ghép t_r . t_s của kết nối tự nhiên theo thành phần đầu."""
    return t_r + t_s[1:]


def bang(t_r, t_s):
    """Điều kiện kết nối bằng trên thành phần đầu."""
    return t_r[0] == t_s[0]


def vong_lap_long(dia, tep_r, tep_s, theta):
    """VÒNG-LẶP-LỒNG: với mỗi bản ghi của r, quét cả s; một khối bộ nhớ mỗi quan hệ."""
    kq = []
    for k in tep_r:
        for t_r in dia.doc_ngau_nhien(k):        # đầu đọc vừa ở cuối s
            dia.dinh_vi(tep_s[0])                # quét s cho bản ghi t_r
            for k_s in tep_s:
                for t_s in dia.doc(k_s):
                    if theta(t_r, t_s):
                        kq.append(ghep(t_r, t_s))
    return kq


def nap_nhom(dia, tep_r, j, M):
    """NẠP-NHÓM: đọc nhóm thứ j gồm tối đa M - 2 khối liền nhau của r; một lần định vị."""
    nhom = tep_r[j * (M - 2):(j + 1) * (M - 2)]
    dia.dinh_vi(nhom[0])
    return [dia.doc(k) for k in nhom]


def ghep_khoi(nhom, khoi_s, theta, kq):
    """GHÉP-KHỐI: ghép mọi bản ghi của nhóm với mọi bản ghi của một khối của s."""
    for khoi_r in nhom:
        for t_r in khoi_r:
            for t_s in khoi_s:
                if theta(t_r, t_s):
                    kq.append(ghep(t_r, t_s))


def ket_noi_theo_khoi(dia, tep_r, tep_s, M, theta, vet=None):
    """KẾT-NỐI-THEO-KHỐI: M - 2 khối cho nhóm của r, 1 khối cho s, 1 khối ra.

    vet (nếu có) nhận các bộ (j, số thứ tự khối của s, các bản ghi mới xuất).
    """
    kq = []
    so_nhom = -(-len(tep_r) // (M - 2))          # số nhóm ℓ
    for j in range(so_nhom):
        nhom = nap_nhom(dia, tep_r, j, M)        # nạp nhóm j
        dia.dinh_vi(tep_s[0])                    # quét s
        for i, k in enumerate(tep_s, start=1):
            truoc = len(kq)
            ghep_khoi(nhom, dia.doc(k), theta, kq)   # ghép khối
            if vet is not None:
                vet.append((j + 1, i, kq[truoc:]))
    return kq


def ket_noi_dung_chi_muc(dia, tep_r, tim, c_s):
    """KẾT-NỐI-DÙNG-CHỈ-MỤC: với mỗi bản ghi của r, tra các bản ghi khớp của s.

    tim(v) trả các bản ghi t_s của s có t_s[0] = v. Mỗi khối của r đọc ở một
    vị trí riêng; mỗi lần tra tốn c_s ms. Trả (kết quả, số lần tra, thời gian ms).
    """
    kq, so_tra = [], 0
    for k in tep_r:
        for t_r in dia.doc_ngau_nhien(k):        # t_T + t_S cho mỗi khối của r
            so_tra += 1                          # tra
            for t_s in tim(t_r[0]):              # ghép
                kq.append(ghep(t_r, t_s))
    return kq, so_tra, round(dia.thoi_gian() + so_tra * c_s, 9)


def lay_nhom(s, u_s):
    """LẤY-NHÓM: các bản ghi của s từ vị trí u_s có cùng giá trị kết nối.

    Trả (nhóm G_s, vị trí đầu tiên sau nhóm).
    """
    v, q = s[u_s][0], u_s
    while q < len(s) and s[q][0] == v:
        q += 1
    return s[u_s:q], q


def ket_noi_tron(r, s, vet=None):
    """KẾT-NỐI-TRỘN: r, s là dãy bản ghi đã sắp theo thành phần đầu.

    vet (nếu có) nhận các bộ (G_s, u_r trước khi bỏ qua, u_r sau khi bỏ qua, bản ghi xuất),
    với vị trí trong r đánh từ 1 như bảng vết của Ví dụ 13.13.
    """
    kq, u_r, u_s = [], 0, 0
    while u_r < len(r) and u_s < len(s):
        G_s, u_s = lay_nhom(s, u_s)              # lấy nhóm G_s
        v, dau = G_s[0][0], u_r
        while u_r < len(r) and r[u_r][0] < v:    # bỏ qua bản ghi nhỏ hơn
            u_r += 1
        bo_qua, truoc = u_r, len(kq)
        while u_r < len(r) and r[u_r][0] == v:   # ghép nhóm
            kq.extend(ghep(r[u_r], t_s) for t_s in G_s)
            u_r += 1
        if vet is not None:
            vet.append(([t[0] + str(t[1]) for t in G_s], dau + 1, bo_qua + 1, kq[truoc:]))
    return kq


def phan_hoach(dia, tep, h, n_h, f_r):
    """PHÂN-HOẠCH: chia tệp thành n_h phân hoạch theo h(giá trị kết nối).

    Một khối vào, mỗi phân hoạch một khối ra (b_b = 1); khối ra đầy thì ghi
    ra đĩa, cuối cùng ghi các khối chưa đầy. Mỗi phân hoạch có một vùng khối
    liền nhau riêng, nên DỰNG và DÒ đọc mỗi phân hoạch với một lần định vị.
    Trả n_h tệp (danh sách số hiệu khối).
    """
    ra = [[] for _ in range(n_h)]
    tep_ra = [[] for _ in range(n_h)]
    vung = [dia.cap_khoi(len(tep)) for _ in range(n_h)]   # vùng của mỗi phân hoạch
    for k in tep:
        for t in dia.doc_ngau_nhien(k):
            i = h(t[0])
            ra[i].append(t)
            if len(ra[i]) == f_r:                # khối ra của phân hoạch i đầy
                ghi_khoi_ra(dia, vung[i], tep_ra[i], ra[i])
                ra[i] = []
    for i in range(n_h):                         # khối chưa đầy
        if ra[i]:
            ghi_khoi_ra(dia, vung[i], tep_ra[i], ra[i])
    return tep_ra


def ghi_khoi_ra(dia, dau_vung, tep_i, khoi):
    """Ghi khối ra vào khối kế tiếp trong vùng của phân hoạch: một lần định vị."""
    k_moi = dau_vung + len(tep_i)
    dia.ghi_ngau_nhien(k_moi, khoi)
    tep_i.append(k_moi)


def dung(dia, s_i):
    """DỰNG: đọc phân hoạch s_i, dựng bảng băm trong bộ nhớ (hàm băm khác h)."""
    bang_bam = {}
    for k in s_i:
        for t_s in dia.doc(k):
            bang_bam.setdefault(t_s[0], []).append(t_s)
    return bang_bam


def do(dia, r_i, bang_bam, kq):
    """DÒ: với mỗi bản ghi của r_i, ghép với các bản ghi của s_i có cùng giá trị.

    Từ điển so giá trị thật, nên hai giá trị cùng h không bị ghép nhầm.
    """
    for k in r_i:
        for t_r in dia.doc(k):
            for t_s in bang_bam.get(t_r[0], []):
                kq.append(ghep(t_r, t_s))


def ket_noi_bam(dia, tep_r, tep_s, h, n_h, f_r):
    """KẾT-NỐI-BĂM: s là quan hệ dựng, r là quan hệ dò. Trả (kết quả, s_i, r_i)."""
    s_p = phan_hoach(dia, tep_s, h, n_h, f_r)    # phân hoạch s
    r_p = phan_hoach(dia, tep_r, h, n_h, f_r)    # phân hoạch r
    kq = []
    for i in range(n_h):
        bang_bam = dung(dia, s_p[i])             # dựng
        do(dia, r_p[i], bang_bam, kq)            # dò
    return kq, s_p, r_p


def phan_hoach_lai(dia, tep, h, n_h, f_r, xu_ly_0):
    """PHÂN-HOẠCH-LAI: như PHÂN-HOẠCH, nhưng bản ghi có h = 0 không ghi ra đĩa.

    Mỗi bản ghi của phân hoạch 0 được chuyển cho xu_ly_0: giữ s_0 trong bộ nhớ,
    hoặc dò r_0 ngay. Trả n_h tệp; tệp 0 rỗng.
    """
    ra = [[] for _ in range(n_h)]
    tep_ra = [[] for _ in range(n_h)]
    vung = [dia.cap_khoi(len(tep)) for _ in range(n_h)]
    for k in tep:
        for t in dia.doc_ngau_nhien(k):
            i = h(t[0])
            if i == 0:                           # giữ s_0 hoặc dò r_0 ngay
                xu_ly_0(t)
                continue
            ra[i].append(t)
            if len(ra[i]) == f_r:
                ghi_khoi_ra(dia, vung[i], tep_ra[i], ra[i])
                ra[i] = []
    for i in range(1, n_h):
        if ra[i]:
            ghi_khoi_ra(dia, vung[i], tep_ra[i], ra[i])
    return tep_ra


def ket_noi_bam_lai(dia, tep_r, tep_s, h, n_h, f_r):
    """Kết nối băm lai: s_0 ở lại bộ nhớ; r_0 dò bảng băm của s_0 ngay khi phân hoạch r."""
    s_0, kq = {}, []
    s_p = phan_hoach_lai(dia, tep_s, h, n_h, f_r,
                         lambda t_s: s_0.setdefault(t_s[0], []).append(t_s))
    r_p = phan_hoach_lai(dia, tep_r, h, n_h, f_r,
                         lambda t_r: kq.extend(ghep(t_r, t_s) for t_s in s_0.get(t_r[0], [])))
    for i in range(1, n_h):                      # các cặp còn lại như kết nối băm
        do(dia, r_p[i], dung(dia, s_p[i]), kq)
    return kq, s_p, r_p
