# -*- coding: utf-8 -*-
"""Quét đầy đủ với cấu trúc heap và độ thu hồi (Mục 1 của ghi chú).

Các hàm giu_k_nho_nhat (GIỮ-K-NHỎ-NHẤT) và quet_day_du (QUÉT-ĐẦY-ĐỦ,
Thuật toán 07.2) chép nguyên văn từ khối mã của Mục 1.1. Các hàm còn lại là
phần thêm của gói: độ thu hồi bằng phân số (Định nghĩa 07.1), vết từng vòng
(bảng sau Thuật toán 07.2), bản có bộ đếm (Mệnh đề 07.3 (b)), tập trả theo
tập đã đo (Mệnh đề 07.4) và biến thể sai so bằng "<=" (câu hỏi tự kiểm tra 1,
Mục 1).

Chỉ số trong mã đếm từ 0: y_1 của ghi chú là chỉ số 0.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""

import heapq
import math
from fractions import Fraction

import bo_dem as _bd


# ---------------------------------------------------------------------------
# Các hàm của ghi chú (Mục 1.1), giữ nguyên thân hàm
# ---------------------------------------------------------------------------

def giu_k_nho_nhat(H, i, delta, K):
    """GIỮ-K-NHỎ-NHẤT: H là heap cực đại theo cặp (delta, i), lưu dạng (-delta, -i).

    Giữ trong H tối đa K cặp nhỏ nhất đã gặp; trả True khi cặp (delta, i) được giữ.
    """
    if len(H) < K:                                   # chèn
        heapq.heappush(H, (-delta, -i))
        return True
    if (delta, i) < (-H[0][0], -H[0][1]):            # thay gốc
        heapq.heapreplace(H, (-delta, -i))
        return True
    return False


def quet_day_du(Y, q, K):
    """QUÉT-ĐẦY-ĐỦ: trả K cặp (khoảng cách, chỉ số) nhỏ nhất, sắp tăng dần."""
    H = []
    for i, y in enumerate(Y):
        giu_k_nho_nhat(H, i, math.dist(q, y), K)     # đo, giữ
    return sorted((-a, -b) for a, b in H)            # sắp kết quả


# ---------------------------------------------------------------------------
# Phần thêm của gói
# ---------------------------------------------------------------------------

def goc_heap(H):
    """Gốc (delta, i) của heap cực đại H lưu dạng (-delta, -i)."""
    return (-H[0][0], -H[0][1])


def do_thu_hoi(tra, dung, K):
    """recall@K = |tra ∩ dung| / K (Định nghĩa 07.1), bằng phân số; mẫu số luôn là K."""
    return Fraction(len(set(tra) & set(dung)), K)


def do_thu_hoi_trung_binh(cac_do_thu_hoi):
    """Độ thu hồi trung bình trên một tập truy vấn."""
    return sum(cac_do_thu_hoi, Fraction(0)) / len(cac_do_thu_hoi)


def tap_dung(Y, q, K):
    """Tập chỉ số của N_K(q), tính bằng QUÉT-ĐẦY-ĐỦ."""
    return {i for _, i in quet_day_du(Y, q, K)}


def vet_quet_day_du(Y, q, K):
    """Vết bước 2 của Thuật toán 07.2: mỗi vòng một dòng (i, delta, thao tác, H, gốc).

    i, H và gốc đếm từ 1 như ghi chú; H in theo chỉ số tăng dần.
    """
    H, vet = [], []
    for i, y in enumerate(Y):
        delta = math.dist(q, y)
        goc_cu = goc_heap(H) if H else None
        day_truoc = len(H) == K
        giu = giu_k_nho_nhat(H, i, delta, K)
        if not giu:
            thao_tac = "bỏ qua"
        elif day_truoc:
            thao_tac = f"thay gốc y{goc_cu[1] + 1}"
        else:
            thao_tac = "chèn"
        vet.append((i + 1, delta, thao_tac, sorted(-b + 1 for _, b in H), goc_heap(H)[1] + 1))
    return vet


def quet_day_du_co_dem(Y, q, K):
    """Chạy quet_day_du của ghi chú với math và heapq có bộ đếm; trả (kết quả, bộ đếm)."""
    dem = _bd.BoDem()
    import quet_day_du as md
    with _bd.va(md, math=_bd.MathDem(dem), heapq=_bd.HeapqDem(dem)):
        ket_qua = md.quet_day_du(Y, q, K)
    return ket_qua, dem


def tra_theo_tap_da_do(Y, q, K, V):
    """Mệnh đề 07.4: min(K, |V|) điểm đứng đầu của tập đã đo V theo (khoảng cách, chỉ số)."""
    return {i for _, i in sorted((math.dist(q, Y[i]), i) for i in V)[:K]}


def giu_k_nho_nhat_khong_chat(H, i, delta, K):
    """Biến thể sai (câu hỏi tự kiểm tra 1, Mục 1): bước thay gốc so khoảng cách bằng <=."""
    if len(H) < K:
        heapq.heappush(H, (-delta, -i))
        return True
    if delta <= -H[0][0]:
        heapq.heapreplace(H, (-delta, -i))
        return True
    return False


if __name__ == "__main__":
    from du_lieu import nam_diem

    Y, q = nam_diem()
    print("Ví dụ 07.1 và bảng sau Thuật toán 07.2: K = 3")
    for i, delta, thao_tac, H, goc in vet_quet_day_du(Y, q, 3):
        print(f"  i = {i}, delta = {delta}: {thao_tac}; H = {['y%d' % t for t in H]}, gốc y{goc}")
    ket_qua, dem = quet_day_du_co_dem(Y, q, 3)
    print("Kết quả:", [f"y{i + 1} ({d})" for d, i in ket_qua], "|", dem)
    print("Ví dụ 07.2: recall@3 của {y4, y5, y1} =", do_thu_hoi({3, 4, 0}, tap_dung(Y, q, 3), 3))
