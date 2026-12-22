# -*- coding: utf-8 -*-
"""Đĩa mô phỏng có bộ đếm khối (chép từ gói Bài 12, mở rộng cho phép ghi).

Mô hình chi phí I/O: một phép toán truyền b khối và định vị S lần tốn
b*t_T + S*t_S, với t_S = 4 ms và t_T = 0,1 ms. Bài 13 tính cả lần ghi:
mỗi lần ghi một khối là một lần truyền, như một lần đọc. Đọc hay ghi khối
liền sau khối vừa đọc hay ghi không cần định vị; ở vị trí khác tốn một lần
định vị. doc_ngau_nhien và ghi_ngau_nhien luôn định vị: chúng mô tả giả
thiết "đầu đọc đã rời đi giữa hai lần" của các công thức chi phí.

Giao diện giữ như gói Bài 12 (dat_lai, cap_khoi, dinh_vi, doc, doc_ngau_nhien,
ghi, xem, thoi_gian, tao_tep); khác Bài 12 ở chỗ ghi() tính một lần truyền
và có thể tính một lần định vị. Mã do học phần viết; Python >= 3.10, chỉ
thư viện chuẩn.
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
        """Ghi khối k: một lần truyền; thêm một lần định vị nếu đầu đọc không ở k."""
        if self.dau_doc != k:
            self.dinh_vi(k)
        self.so_truyen += 1
        self.so_ghi += 1
        self.dau_doc = k + 1
        self.khoi[k] = copy.deepcopy(noi_dung)

    def ghi_ngau_nhien(self, k, noi_dung):
        """Ghi khối k ở một vị trí riêng: luôn một lần định vị và một lần truyền."""
        self.dinh_vi(k)
        self.ghi(k, noi_dung)

    def xem(self, k):
        """Xem khối k để kiểm tra hay in ra; không tính chi phí."""
        return copy.deepcopy(self.khoi[k])

    def thoi_gian(self):
        """Thời gian b*t_T + S*t_S (ms), làm tròn để so sánh số thập phân."""
        return round(self.so_truyen * self.t_T + self.so_dinh_vi * self.t_S, 9)


def tao_tep(dia, ban_ghi, f_r):
    """Ghi các bản ghi vào các khối liền nhau, f_r bản ghi mỗi khối.

    Trả danh sách số hiệu khối của tệp. Bộ đếm được đặt lại sau khi tạo.
    """
    b_r = -(-len(ban_ghi) // f_r)
    dau = dia.cap_khoi(b_r)
    tep = list(range(dau, dau + b_r))
    for t, k in enumerate(tep):
        dia.ghi(k, ban_ghi[t * f_r:(t + 1) * f_r])
    dia.dat_lai()
    return tep


def doc_tep(dia, tep):
    """Mọi bản ghi của tệp, theo thứ tự khối; không tính chi phí (để kiểm tra)."""
    return [t for k in tep for t in dia.xem(k)]
