# -*- coding: utf-8 -*-
"""Sắp xếp–trộn ngoài bộ nhớ và chọn thay thế (Mục 2, 3 của ghi chú Bài 13).

Tên hàm ứng với tên thủ tục trong giả mã: tao_doan = TẠO-ĐOẠN,
tron_nhieu_duong = TRỘN-NHIỀU-ĐƯỜNG, doc_lo = ĐỌC-LÔ, mot_luot_tron =
MỘT-LƯỢT-TRỘN, sap_xep_ngoai = SẮP-XẾP-NGOÀI, chon_thay_the = CHỌN-THAY-THẾ.
Mọi lần đọc, ghi khối đi qua đĩa mô phỏng Dia, nên bộ đếm cho số lần truyền
và số lần định vị. Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import heapq

from dem_khoi import Dia, tao_tep, doc_tep


def tao_doan(dia, tep, M, f_r, khoa):
    """TẠO-ĐOẠN: đọc M khối một lần, sắp trong bộ nhớ, ghi thành một đoạn.

    Trả danh sách đoạn; mỗi đoạn là danh sách số hiệu khối trên đĩa.
    Mỗi đoạn tốn một lần định vị để đọc và một lần định vị để ghi.
    """
    cac_doan = []
    for i in range(0, len(tep), M):
        nhom = tep[i:i + M]                      # M khối kế tiếp, hoặc phần còn lại
        dia.dinh_vi(nhom[0])
        bo_nho = [t for k in nhom for t in dia.doc(k)]
        bo_nho.sort(key=khoa)                    # sắp trong bộ nhớ, không tốn I/O
        so_khoi = -(-len(bo_nho) // f_r)
        dau = dia.cap_khoi(so_khoi)
        doan = list(range(dau, dau + so_khoi))
        dia.dinh_vi(dau)
        for j, k in enumerate(doan):             # ghi đoạn ra các khối liền nhau
            dia.ghi(k, bo_nho[j * f_r:(j + 1) * f_r])
        cac_doan.append(doan)
    return cac_doan


def doc_lo(dia, doan, vi_tri, b_b):
    """ĐỌC-LÔ: đọc tối đa b_b khối liền nhau của đoạn từ vị trí vi_tri.

    Một lần định vị cho cả lô. Trả (các bản ghi của lô, vị trí khối kế tiếp).
    """
    lo = doan[vi_tri:vi_tri + b_b]
    dia.dinh_vi(lo[0])
    return [t for k in lo for t in dia.doc(k)], vi_tri + len(lo)


def ghi_lo(dia, ban_ghi, f_r):
    """Ghi các bản ghi ra khối mới cấp, liền nhau; một lần định vị. Trả số hiệu khối."""
    so_khoi = -(-len(ban_ghi) // f_r)
    dau = dia.cap_khoi(so_khoi)
    dia.dinh_vi(dau)
    for j in range(so_khoi):
        dia.ghi(dau + j, ban_ghi[j * f_r:(j + 1) * f_r])
    return list(range(dau, dau + so_khoi))


def tron_nhieu_duong(dia, cac_doan, f_r, khoa, b_b=1, ghi_ra=True):
    """TRỘN-NHIỀU-ĐƯỜNG: trộn q đoạn đã sắp bằng một cấu trúc heap, b_b khối đệm
    mỗi đoạn. ghi_ra=False (lượt cuối): không ghi ra đĩa. Trả (đoạn mới, dãy đã trộn)."""
    dem, vi_tri, H = [], [], []
    for i, doan in enumerate(cac_doan):          # nạp khối đầu
        lo, vt = doc_lo(dia, doan, 0, b_b)
        dem.append(lo[::-1])                     # đảo để lấy bản ghi đầu bằng pop()
        vi_tri.append(vt)
        t = dem[i].pop()
        H.append((khoa(t), i, t))
    heapq.heapify(H)                             # VUN-HEAP
    ra, doan_moi, da_phat = [], [], []
    while H:
        _, i, t = heapq.heappop(H)               # lấy bản ghi nhỏ nhất: LẤY-ĐỈNH
        ra.append(t)
        da_phat.append(t)
        if ghi_ra and len(ra) == b_b * f_r:      # khối ra đầy: ghi một lô
            doan_moi += ghi_lo(dia, ra, f_r)
            ra = []
        if not dem[i] and vi_tri[i] < len(cac_doan[i]):   # nạp khối kế tiếp
            lo, vi_tri[i] = doc_lo(dia, cac_doan[i], vi_tri[i], b_b)
            dem[i] = lo[::-1]
        if dem[i]:
            t = dem[i].pop()
            heapq.heappush(H, (khoa(t), i, t))   # ĐẨY-VÀO
    if ghi_ra and ra:
        doan_moi += ghi_lo(dia, ra, f_r)
    return (doan_moi if ghi_ra else None), da_phat


def mot_luot_tron(dia, cac_doan, K, f_r, khoa, b_b=1):
    """MỘT-LƯỢT-TRỘN: trộn từng nhóm K đoạn liền nhau thành một đoạn mới.

    Nhóm cuối có thể ít hơn K đoạn, kể cả một đoạn (khi đó đoạn được chép).
    """
    moi = []
    for i in range(0, len(cac_doan), K):
        doan, _ = tron_nhieu_duong(dia, cac_doan[i:i + K], f_r, khoa, b_b)
        moi.append(doan)
    return moi


def sap_xep_ngoai(dia, tep, M, f_r, khoa, b_b=1, vet=None):
    """SẮP-XẾP-NGOÀI: trả (dãy bản ghi đã sắp, số lượt trộn p).

    Số đường trộn K = floor(M / b_b) - 1. Lượt cuối không ghi kết quả ra đĩa.
    vet (nếu có) nhận nội dung các đoạn sau bước tạo đoạn và sau mỗi lượt.
    """
    if len(tep) <= M:                            # vừa bộ nhớ: sắp một lần
        dia.dinh_vi(tep[0])
        return sorted((t for k in tep for t in dia.doc(k)), key=khoa), 0
    K = M // b_b - 1
    if K < 2:
        raise ValueError("cần M >= 3 b_b để trộn ít nhất hai đường")
    L = tao_doan(dia, tep, M, f_r, khoa)         # tạo đoạn
    p = 0
    while len(L) > K:                            # lượt trộn j
        if vet is not None:
            vet.append([doc_tep(dia, d) for d in L])
        L = mot_luot_tron(dia, L, K, f_r, khoa, b_b)
        p += 1
    if vet is not None:
        vet.append([doc_tep(dia, d) for d in L])
    _, ket_qua = tron_nhieu_duong(dia, L, f_r, khoa, b_b, ghi_ra=False)   # lượt cuối
    return ket_qua, p + 1


def chon_thay_the(dia, tep, m, khoa):
    """CHỌN-THAY-THẾ: tạo đoạn bằng một heap giữ m bản ghi.

    Bản ghi mới không nhỏ hơn bản ghi vừa xuất thì vào đoạn hiện tại; nhỏ hơn
    thì để dành cho đoạn sau. Trả danh sách đoạn, mỗi đoạn là dãy bản ghi.
    """
    vao = (t for k in tep for t in dia.doc(k))   # đọc tuần tự từng khối
    H = [(khoa(t), n, t) for n, t in zip(range(m), vao)]
    heapq.heapify(H)                             # VUN-HEAP
    n, doan, cac_doan, de_danh = len(H), [], [], []
    while H:
        _, _, t = heapq.heappop(H)               # xuất: LẤY-ĐỈNH
        doan.append(t)
        moi = next(vao, None)
        if moi is not None:
            n += 1
            if khoa(moi) >= khoa(t):             # nhận vào đoạn hiện tại: ĐẨY-VÀO
                heapq.heappush(H, (khoa(moi), n, moi))
            else:                                # để dành cho đoạn sau
                de_danh.append((khoa(moi), n, moi))
        if not H:                                # mở đoạn mới
            cac_doan.append(doan)
            doan, H, de_danh = [], de_danh, []
            heapq.heapify(H)
    return cac_doan


if __name__ == "__main__":
    BANG_15_4 = [("g", 24), ("a", 19), ("d", 31), ("c", 33), ("b", 14), ("e", 16),
                 ("r", 16), ("d", 21), ("m", 3), ("p", 2), ("d", 7), ("a", 14)]
    dia = Dia()
    tep = tao_tep(dia, BANG_15_4, 1)
    vet = []
    kq, p = sap_xep_ngoai(dia, tep, 3, 1, khoa=lambda t: t, vet=vet)
    for j, cac_doan in enumerate(vet):
        print("sau tạo đoạn" if j == 0 else f"sau lượt {j}", cac_doan)
    print("kết quả:", kq)
    print(f"{p} lượt trộn; {dia.so_truyen} lần truyền, {dia.so_dinh_vi} lần định vị")
    dia2 = Dia()
    tep2 = tao_tep(dia2, BANG_15_4, 1)
    print("chọn thay thế, heap 3 bản ghi:", chon_thay_the(dia2, tep2, 3, khoa=lambda t: t))
