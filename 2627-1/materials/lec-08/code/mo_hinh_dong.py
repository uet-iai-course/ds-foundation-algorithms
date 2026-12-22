# -*- coding: utf-8 -*-
"""Thuật toán dòng một lượt: giá trị lớn nhất, trung bình, cửa sổ, phương sai (Mục 1).

Các hàm khoi_tao, cap_nhat, tra_loi (KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI) và
gia_tri_lon_nhat (GIÁ-TRỊ-LỚN-NHẤT, Thuật toán 08.2) chép nguyên văn từ khối
mã của Mục 1.2. Các hàm còn lại là phần thêm của gói: vết hai hàng M và T của
Ví dụ 08.2, bộ đệm vòng cho trung bình 24 số gần nhất (bảng chi phí ở Mục 1.3),
trạng thái (r, tổng, tổng bình phương) của Bài tập 08.1.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 1.2), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def khoi_tao():
    """KHỞI-TẠO: trạng thái ban đầu M = -vô cùng."""
    return float('-inf')


def cap_nhat(M, x):
    """CẬP-NHẬT: nhận M sau r - 1 phần tử và x_r, trả M sau r phần tử."""
    return x if x > M else M


def tra_loi(M):
    """TRẢ-LỜI: chỉ đọc trạng thái, không đọc lại dòng."""
    return M


def gia_tri_lon_nhat(dong):
    """GIÁ-TRỊ-LỚN-NHẤT: đọc mỗi phần tử một lần; in r, x_r, M sau mỗi phần tử."""
    M = khoi_tao()
    for r, x in enumerate(dong, start=1):
        M = cap_nhat(M, x)
        print(r, x, tra_loi(M))
    return tra_loi(M)


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def vet_vi_du_08_2(dong):
    """Hai hàng M và T của Ví dụ 08.2: trạng thái sau bước cập nhật với mỗi x_r."""
    M, T, hang_M, hang_T = khoi_tao(), 0, [], []
    for x in dong:
        M = cap_nhat(M, x)
        T = T + x
        hang_M.append(M)
        hang_T.append(T)
    return hang_M, hang_T


class CuaSoVong:
    """Trung bình w số gần nhất bằng bộ đệm vòng w ô (bảng chi phí, Mục 1.3).

    Trạng thái: w ô, tổng các số trong bộ đệm, vị trí ghi kế tiếp, số đếm min(r, w);
    tức w + 3 từ. Mỗi phần tử tốn bốn phép, đếm trong self.so_phep.
    """

    def __init__(self, w):
        self.o = [0] * w
        self.tong = 0
        self.vi_tri = 0
        self.dem = 0
        self.so_phep = 0

    def cap_nhat(self, x):
        w = len(self.o)
        if self.dem == w:
            self.tong -= self.o[self.vi_tri]          # trừ số cũ nhất khỏi tổng
        else:
            self.dem += 1                             # tăng số đếm khi r <= w
        self.tong += x                                # cộng số mới
        self.o[self.vi_tri] = x                       # ghi đè ô
        self.vi_tri = (self.vi_tri + 1) % w           # tăng vị trí ghi theo modulo w
        self.so_phep += 4

    def tra_loi(self):
        return Fraction(self.tong, self.dem)


def phuong_sai_dong(dong):
    """Bài tập 08.1: trạng thái (r, tổng, tổng bình phương); trả phương sai sau mỗi phần tử."""
    r, tong, tong_bp, ket_qua = 0, 0, 0, []
    for x in dong:
        r += 1
        tong += x
        tong_bp += x * x
        ket_qua.append(Fraction(tong_bp, r) - Fraction(tong, r) ** 2)
    return ket_qua


def phuong_sai_truc_tiep(day):
    """Phương sai tính lại từ toàn bộ dãy, để đối chiếu với phuong_sai_dong."""
    tb = Fraction(sum(day), len(day))
    return sum((x - tb) ** 2 for x in day) / len(day)


if __name__ == "__main__":
    from du_lieu import dong_cam_bien

    print("Ví dụ 08.2: in r, x_r, M sau mỗi phần tử")
    gia_tri_lon_nhat(dong_cam_bien())
    hang_M, hang_T = vet_vi_du_08_2(dong_cam_bien())
    print("hàng M:", hang_M)
    print("hàng T:", hang_T, "; trung bình 27/8 =", 27 / 8)
    print("Bài tập 08.1: phương sai sau 8 số =", phuong_sai_dong(dong_cam_bien())[-1])
