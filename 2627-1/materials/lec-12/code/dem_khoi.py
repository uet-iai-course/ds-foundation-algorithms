# -*- coding: utf-8 -*-
"""Đĩa mô phỏng có bộ đếm khối, và hai phép chọn trên tệp tuần tự.

Mô hình chi phí I/O của Bài 12: một phép toán truyền b khối và định vị S lần
tốn b*t_T + S*t_S, với t_S = 4 ms và t_T = 0,1 ms. Đọc khối liền sau khối
vừa đọc không cần định vị; đọc ở vị trí khác tốn một lần định vị.

Mọi khối đọc ra là một bản sao: muốn sửa khối trên đĩa phải gọi ghi().
Mã do học phần viết; Python 3, chỉ thư viện chuẩn.
"""

import copy


class Dia:
    """Đĩa gồm các khối đánh số 1, 2, ...; đếm lần truyền, lần định vị, lần ghi."""

    def __init__(self, t_S=4.0, t_T=0.1):
        self.t_S = t_S
        self.t_T = t_T
        self.khoi = {}
        self.so_hieu_ke = 1
        self.dat_lai()

    def dat_lai(self):
        """Đưa các bộ đếm về 0; đầu đọc chưa ở khối nào."""
        self.so_truyen = 0
        self.so_dinh_vi = 0
        self.so_ghi = 0
        self.dau_doc = None

    def cap_khoi(self, so_khoi=1):
        """Cấp so_khoi khối liền nhau, trả số hiệu khối đầu; không tính chi phí."""
        dau = self.so_hieu_ke
        for k in range(dau, dau + so_khoi):
            self.khoi[k] = None
        self.so_hieu_ke += so_khoi
        return dau

    def dinh_vi(self, k):
        """Đưa đầu đọc tới khối k: một lần định vị."""
        self.so_dinh_vi += 1
        self.dau_doc = k

    def doc(self, k):
        """Đọc khối k: một lần truyền; thêm một lần định vị nếu đầu đọc không ở k."""
        if self.dau_doc != k:
            self.dinh_vi(k)
        self.so_truyen += 1
        self.dau_doc = k + 1
        return copy.deepcopy(self.khoi[k])

    def doc_ngau_nhien(self, k):
        """Đọc khối k ở một vị trí riêng: luôn một lần định vị và một lần truyền."""
        self.dinh_vi(k)
        return self.doc(k)

    def ghi(self, k, noi_dung):
        """Ghi nội dung vào khối k: một lần ghi."""
        self.so_ghi += 1
        self.khoi[k] = copy.deepcopy(noi_dung)

    def xem(self, k):
        """Xem khối k để kiểm tra hay in ra; không tính chi phí."""
        return copy.deepcopy(self.khoi[k])

    def thoi_gian(self):
        """Thời gian đọc b*t_T + S*t_S (ms), làm tròn để so sánh số thập phân."""
        return round(self.so_truyen * self.t_T + self.so_dinh_vi * self.t_S, 9)


def tao_tep(dia, ban_ghi, f_r):
    """Ghi các bản ghi (đã xếp) vào các khối liền nhau, f_r bản ghi mỗi khối.

    Trả danh sách số hiệu khối của tệp. Bộ đếm được đặt lại sau khi tạo.
    """
    b_r = -(-len(ban_ghi) // f_r)
    dau = dia.cap_khoi(b_r)
    tep = list(range(dau, dau + b_r))
    for t, k in enumerate(tep):
        dia.ghi(k, ban_ghi[t * f_r:(t + 1) * f_r])
    dia.dat_lai()
    return tep


def quet(dia, tep, P, dung_som=False):
    """QUÉT: xuất mọi bản ghi thỏa điều kiện P.

    dung_som=True khi P là A = v trên khóa chính: dừng ngay sau khối có bản ghi khớp.
    """
    kq = []
    dia.dinh_vi(tep[0])                  # định vị khối 1
    for k in tep:                        # đọc liền từng khối
        for r in dia.doc(k):
            if P(r):
                kq.append(r)
        if dung_som and kq:              # khóa chính đã khớp
            break
    return kq


def tim_nhi_phan_khoi(dia, tep, v, khoa, vet=None):
    """TÌM-NHỊ-PHÂN-KHỐI: bản ghi có khoa(r) = v trên tệp tuần tự theo khóa, hoặc None.

    vet (nếu có) nhận các bộ (lo, hi, mid) của từng vòng, đánh số khối từ 1.
    """
    lo, hi = 1, len(tep)
    while lo <= hi:
        mid = (lo + hi) // 2             # đọc khối giữa
        if vet is not None:
            vet.append((lo, hi, mid))
        khoi = dia.doc_ngau_nhien(tep[mid - 1])
        K_min, K_max = khoa(khoi[0]), khoa(khoi[-1])
        if K_min <= v <= K_max:          # so với khoảng khóa của khối
            for r in khoi:
                if khoa(r) == v:
                    return r
            return None
        if v < K_min:                    # thu hẹp đoạn
            hi = mid - 1
        else:
            lo = mid + 1
    return None
