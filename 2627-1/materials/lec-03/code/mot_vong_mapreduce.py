# -*- coding: utf-8 -*-
"""Một vòng PageRank bằng MapReduce, chia khối và gộp theo hàng khối (Mục 4, 5).

Tên hàm ứng với tên thủ tục trong mã giả của ghi chú Bài 03:
map_lien_ket = MAP-LIÊN-KẾT, reduce_hoan_tat = REDUCE-HOÀN-TẤT,
mot_vong_mapreduce = MỘT-VÒNG-MAPREDUCE, combine_cong là hàm Combine cộng
các giá trị cùng khóa (Thuật toán 03.21; bốn hàm này chép nguyên văn từ khối
mã của ghi chú); map_khoi = MAP-KHỐI, mot_vong_theo_khoi = MỘT-VÒNG-THEO-KHỐI
(Thuật toán 03.26); mot_vong_theo_hang_khoi = MỘT-VÒNG-THEO-HÀNG-KHỐI
(Thuật toán 03.28); chia_khoi lập biểu diễn khối của Định nghĩa 03.25.

Mô phỏng trên một máy: mỗi tác vụ Map là một danh sách trang nguồn (hoặc
một khối, một hàng khối); pha chuyển dữ liệu trung gian là một từ điển
khóa -> danh sách giá trị. Lớp DemByte đếm byte theo Mệnh đề 03.19, 03.24,
03.27, 03.29: 8 byte mỗi điểm, 4 byte mỗi mã trang hay bậc ra, 12 byte mỗi
cặp trung gian.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

from fractions import Fraction

from lap_luy_thua import tong_nut_cut


def map_lien_ket(j, d_j, dich, r):
    """MAP-LIÊN-KẾT: bản ghi (j, d_j, đích) -> cặp khởi tạo và các cặp (i, r_j / d_j)."""
    cap = [(j, 0)]                                # phát cặp khởi tạo
    for i in dich:                                # phát cặp
        cap.append((i, r[j] / d_j))
    return cap


def combine_cong(cap):
    """Combine: cộng các giá trị cùng khóa trong đầu ra của một tác vụ Map."""
    tong = {}
    for i, x in cap:                              # gộp
        tong[i] = tong.get(i, 0) + x
    return list(tong.items())


def reduce_hoan_tat(i, L, beta, c):
    """REDUCE-HOÀN-TẤT: z_i = tổng của L, trả (i, beta * z_i + c)."""
    return i, beta * sum(L) + c                   # hoàn tất


def mot_vong_mapreduce(G, r, beta, cac_tac_vu, combine=True):
    """MỘT-VÒNG-MAPREDUCE mô phỏng trên một máy.

    cac_tac_vu: danh sách các nhóm trang nguồn, mỗi nhóm là đầu vào một tác vụ Map.
    Trả (điểm mới, số cặp tới Reduce).
    """
    n = len(G)
    c = ((1 - beta) + beta * tong_nut_cut(G, r)) * Fraction(1, n)   # tổng nút cụt
    nhom, so_cap = {}, 0
    for tac_vu in cac_tac_vu:
        cap = [p for j in tac_vu for p in map_lien_ket(j, len(G[j]), G[j], r)]
        if combine:
            cap = combine_cong(cap)
        so_cap += len(cap)
        for i, x in cap:                          # nhóm theo khóa
            nhom.setdefault(i, []).append(x)
    moi = dict(reduce_hoan_tat(i, L, beta, c) for i, L in nhom.items())
    return moi, so_cap


# ---------------------------------------------------------------------------
# Chia khối (Mục 5.1) và hàng khối (Mục 5.2)
# ---------------------------------------------------------------------------

def chia_khoi(G, cac_doan):
    """Biểu diễn của k^2 khối M_IJ (Định nghĩa 03.25).

    cac_doan: danh sách k đoạn trang V_1, ..., V_k, rời nhau, hợp bằng mọi trang.
    Trả từ điển (I, J) -> danh sách bản ghi (j, d_j, [các đích của j trong V_I]),
    I, J đánh số từ 1; d_j là bậc ra trên toàn đồ thị; khối rỗng có danh sách rỗng.
    """
    doan_cua = {i: I for I, V in enumerate(cac_doan, start=1) for i in V}
    k = len(cac_doan)
    khoi = {(I, J): [] for I in range(1, k + 1) for J in range(1, k + 1)}
    for j, dich in G.items():
        J = doan_cua[j]
        for I in range(1, k + 1):
            dich_I = [i for i in dich if doan_cua[i] == I]
            if dich_I:
                khoi[(I, J)].append((j, len(dich), dich_I))
    return khoi


def map_khoi(I, J, M_IJ, r_J, V_I):
    """MAP-KHỐI: cặp khởi tạo khi I = J, rồi một cặp (i, r_j / d_j) cho mỗi đích."""
    cap = [(i, 0) for i in V_I] if I == J else []      # phát cặp khởi tạo
    for j, d_j, dich in M_IJ:
        for i in dich:                                  # phát cặp
            cap.append((i, r_J[j] / d_j))
    return cap


def mot_vong_theo_khoi(G, r, beta, cac_doan, combine=True, vet=None):
    """MỘT-VÒNG-THEO-KHỐI: k^2 tác vụ Map, tác vụ (I, J) nhận M_IJ và r_J.

    Trả (điểm mới, số cặp tới Reduce). vet (nếu có) nhận, cho mỗi tác vụ,
    bộ ((I, J), các cặp gửi tới Reduce).
    """
    n = len(G)
    c = ((1 - beta) + beta * tong_nut_cut(G, r)) * Fraction(1, n)   # tổng nút cụt
    khoi = chia_khoi(G, cac_doan)
    nhom, so_cap = {}, 0
    for (I, J), M_IJ in khoi.items():
        r_J = {j: r[j] for j in cac_doan[J - 1]}
        cap = map_khoi(I, J, M_IJ, r_J, cac_doan[I - 1])
        if combine:
            cap = combine_cong(cap)                     # gộp
        if vet is not None:
            vet.append(((I, J), cap))
        so_cap += len(cap)
        for i, x in cap:
            nhom.setdefault(i, []).append(x)
    moi = dict(reduce_hoan_tat(i, L, beta, c) for i, L in nhom.items())
    return moi, so_cap


def mot_vong_theo_hang_khoi(G, r, beta, cac_doan, vet=None):
    """MỘT-VÒNG-THEO-HÀNG-KHỐI: một tác vụ cho mỗi hàng khối I.

    Tác vụ giữ z_I, đọc lần lượt r_1, ..., r_k và cộng mọi phần điểm tới V_I.
    Trả (điểm mới, số cặp tới Reduce). vet (nếu có) nhận (I, J, bản sao z_I)
    sau khi đọc xong khối M_IJ.
    """
    n = len(G)
    c = ((1 - beta) + beta * tong_nut_cut(G, r)) * Fraction(1, n)   # tổng nút cụt
    khoi = chia_khoi(G, cac_doan)
    k = len(cac_doan)
    moi, so_cap = {}, 0
    for I in range(1, k + 1):
        z = {i: 0 for i in cac_doan[I - 1]}
        for J in range(1, k + 1):                       # gộp
            r_J = {j: r[j] for j in cac_doan[J - 1]}
            for j, d_j, dich in khoi[(I, J)]:
                for i in dich:
                    z[i] += r_J[j] / d_j
            if vet is not None:
                vet.append((I, J, dict(z)))
        for i in cac_doan[I - 1]:                       # hoàn tất
            moi[i] = beta * z[i] + c
            so_cap += 1
    return moi, so_cap


# ---------------------------------------------------------------------------
# Bộ đếm byte (không có trong ghi chú)
# ---------------------------------------------------------------------------

class DemByte:
    """Đếm byte của một vòng theo mô hình của Mệnh đề 03.19 và 03.24."""

    DIEM = 8          # một điểm, số thực
    MA = 4            # một mã trang hay một bậc ra
    CAP = 12          # một cặp trung gian: khóa 4 byte, giá trị 8 byte

    @classmethod
    def s_dense(cls, G):
        return cls.DIEM * len(G) ** 2

    @classmethod
    def s_adj(cls, G):
        """Danh sách liên kết ra: bậc ra và mã mỗi đích; mã nguồn suy từ thứ tự."""
        return sum(cls.MA * (1 + len(dich)) for dich in G.values())

    @classmethod
    def s_khoi(cls, khoi):
        """(R, S_blocks): mỗi bản ghi khối 8 byte (mã nguồn, bậc) cộng 4 byte mỗi đích."""
        R = sum(len(M) for M in khoi.values())
        so_dich = sum(len(dich) for M in khoi.values() for _, _, dich in M)
        return R, 2 * cls.MA * R + cls.MA * so_dich

    @classmethod
    def mapreduce(cls, G, r, beta, cac_tac_vu, combine=True):
        """I, H, q, bộ nhớ từng tác vụ (không kể bộ đệm) và số cạnh từng tác vụ."""
        n = len(G)
        _, so_cap = mot_vong_mapreduce(G, r, beta, cac_tac_vu, combine)
        bo_nho, so_canh = [], []
        for tac_vu in cac_tac_vu:
            cap = [p for j in tac_vu for p in map_lien_ket(j, len(G[j]), G[j], r)]
            so_khoa = len(combine_cong(cap)) if combine else 0
            bo_nho.append(cls.DIEM * n + cls.DIEM * so_khoa)
            so_canh.append(sum(len(G[j]) for j in tac_vu))
        I = cls.s_adj(G) + cls.DIEM * n * len(cac_tac_vu)
        return {"I": I, "H": cls.CAP * so_cap, "q": so_cap,
                "B_task": bo_nho, "so_canh": so_canh}

    @classmethod
    def theo_khoi(cls, G, r, beta, cac_doan, combine=True):
        """Byte của Thuật toán 03.26: k^2 tác vụ, tác vụ (I, J) đọc M_IJ và r_J."""
        khoi = chia_khoi(G, cac_doan)
        R, S = cls.s_khoi(khoi)
        _, so_cap = mot_vong_theo_khoi(G, r, beta, cac_doan, combine)
        I = S + sum(cls.DIEM * len(cac_doan[J - 1]) for (_, J) in khoi)
        bo_nho = {(I_, J): cls.DIEM * (len(cac_doan[J - 1]) + len(cac_doan[I_ - 1]))
                  for (I_, J) in khoi}
        so_canh = {ij: sum(len(dich) for _, _, dich in M) for ij, M in khoi.items()}
        return {"R": R, "S_blocks": S, "I": I, "H": cls.CAP * so_cap, "q": so_cap,
                "B_task": bo_nho, "so_canh": so_canh}

    @classmethod
    def theo_hang_khoi(cls, G, r, beta, cac_doan):
        """Byte của Thuật toán 03.28: k tác vụ, tác vụ I đọc M_I1..M_Ik và r_1..r_k."""
        khoi = chia_khoi(G, cac_doan)
        k = len(cac_doan)
        R, S = cls.s_khoi(khoi)
        _, so_cap = mot_vong_theo_hang_khoi(G, r, beta, cac_doan)
        I = S + k * sum(cls.DIEM * len(V) for V in cac_doan)
        lon_nhat = max(len(V) for V in cac_doan)
        bo_nho = {I_: cls.DIEM * (len(cac_doan[I_ - 1]) + lon_nhat) for I_ in range(1, k + 1)}
        so_canh = {I_: sum(len(dich) for J in range(1, k + 1) for _, _, dich in khoi[(I_, J)])
                   for I_ in range(1, k + 1)}
        return {"R": R, "S_blocks": S, "I": I, "H": cls.CAP * so_cap, "q": so_cap,
                "B_task": bo_nho, "so_canh": so_canh}


if __name__ == "__main__":
    import sys
    from fractions import Fraction
    from do_thi import do_thi_bon_trang
    from lap_luy_thua import in_diem

    k = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    G = do_thi_bon_trang()
    trang = list(G)
    cac_doan = [trang[s::k] for s in range(k)] if k != 2 else [["A", "B"], ["C", "D"]]
    r = {i: Fraction(1, 4) for i in G}
    beta = Fraction(4, 5)
    print("Ví dụ 03.13: hai tác vụ Map [A, B], [C, D], r = u, beta = 0.8")
    for combine in (False, True):
        moi, so_cap = mot_vong_mapreduce(G, r, beta, [["A", "B"], ["C", "D"]], combine)
        d = DemByte.mapreduce(G, r, beta, [["A", "B"], ["C", "D"]], combine)
        print(f"  Combine={combine}: {in_diem(moi)}; {so_cap} cặp; I = {d['I']} byte, "
              f"H = {d['H']} byte, bộ nhớ tác vụ {d['B_task']} byte")
    print(f"Chia khối với k = {k}, các đoạn {cac_doan}")
    d = DemByte.theo_khoi(G, r, beta, cac_doan)
    print(f"  k^2 khối: R = {d['R']}, S_blocks = {d['S_blocks']}, I = {d['I']}, H = {d['H']} byte, "
          f"B_task lớn nhất {max(d['B_task'].values())} byte, số cạnh mỗi khối {d['so_canh']}")
    d = DemByte.theo_hang_khoi(G, r, beta, cac_doan)
    print(f"  hàng khối: I = {d['I']}, H = {d['H']} byte, B_task lớn nhất "
          f"{max(d['B_task'].values())} byte, số cạnh mỗi hàng khối {d['so_canh']}")
