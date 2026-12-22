# -*- coding: utf-8 -*-
"""B+-Tree trên đĩa mô phỏng: tìm một khóa, tìm khoảng, chèn có tách nút.

Mỗi nút nằm trong một khối của Dia; con trỏ con là số hiệu khối. Mọi lần đọc
nút đi qua bộ đếm (dia.doc_ngau_nhien), mọi lần sửa nút đi qua dia.ghi.
Khi chèn, các nút trên đường đi được giữ trong bộ đệm, nên không đọc lại.

Tên hàm theo tên thủ tục trong mã giả của ghi chú: CHỌN-CON -> chon_con,
TÌM-LÁ -> tim_la, TÌM -> tim, TÌM-KHOẢNG -> tim_khoang, CHÈN -> chen,
CHÈN-VÀO-CHA -> chen_vao_cha, TÁCH-LÁ -> tach_la, TÁCH-NÚT-TRONG ->
tach_nut_trong, TẠO-GỐC-MỚI -> tao_goc_moi.
Mã do học phần viết; Python 3, chỉ thư viện chuẩn.
"""

from dem_khoi import Dia


class Nut:
    """Một nút của B+-Tree.

    Lá: khoa[i] đi kèm con trỏ bản ghi con[i]; ke là số hiệu khối của lá kế tiếp.
    Nút trong: p con trỏ con con[0..p-1] (số hiệu khối) và p - 1 khóa.
    """

    def __init__(self, la, khoa=(), con=(), ke=None):
        self.id = None
        self.la = la
        self.khoa = list(khoa)
        self.con = list(con)
        self.ke = ke


class CayBPlus:
    """B+-Tree bậc n (mỗi nút tối đa n con trỏ); goc là số hiệu khối của gốc."""

    def __init__(self, dia, n):
        if n < 3:
            raise ValueError("bậc n phải từ 3 trở lên")
        self.dia = dia
        self.n = n
        goc = Nut(la=True)
        goc.id = dia.cap_khoi()
        dia.ghi(goc.id, goc)
        self.goc = goc.id
        dia.dat_lai()


# ---------------------------------------------------------------------------
# Tìm một khóa và tìm khoảng
# ---------------------------------------------------------------------------

def chon_con(C, v):
    """CHỌN-CON: con trỏ P_j của nút trong C với K_{j-1} <= v < K_j.

    Quy ước K_0 = -vô cùng, K_p = +vô cùng. Các khóa của C xếp tăng,
    nên j là số khóa không lớn hơn v (đếm từ 0), cộng 1.
    """
    j = 0
    while j < len(C.khoa) and C.khoa[j] <= v:
        j += 1
    return C.con[j]


def tim_la(cay, v):
    """TÌM-LÁ: đi từ gốc xuống lá có thể chứa v.

    Trả lá C và đường đi (danh sách nút từ gốc tới C). Mỗi nút đọc một lần,
    mỗi lần tốn một lần định vị và một lần truyền.
    """
    C = cay.dia.doc_ngau_nhien(cay.goc)
    duong = [C]
    while not C.la:
        C = cay.dia.doc_ngau_nhien(chon_con(C, v))   # chọn con, đọc con
        duong.append(C)
    return C, duong


def tim(cay, v):
    """TÌM: con trỏ bản ghi đi kèm khóa v, hoặc None nếu không có.

    Đọc h_i nút; lấy bản ghi từ con trỏ tốn thêm một khối.
    """
    C, _ = tim_la(cay, v)
    for i, K in enumerate(C.khoa):                   # tìm trong lá
        if K == v:
            return C.con[i]
    return None


def tim_khoang(cay, lb, ub):
    """TÌM-KHOẢNG: các cặp (khóa, con trỏ bản ghi) với lb <= khóa <= ub, theo khóa tăng.

    Tìm lá đầu như truy vấn điểm với v = lb, rồi đi dọc chuỗi lá.
    """
    kq = []
    C, _ = tim_la(cay, lb)                           # tìm lá đầu
    while True:
        for i, K in enumerate(C.khoa):               # quét lá
            if K > ub:
                return kq
            if K >= lb:
                kq.append((K, C.con[i]))
        if C.ke is None:                             # hết chuỗi lá
            return kq
        C = cay.dia.doc_ngau_nhien(C.ke)             # sang lá kế, đọc lá


# ---------------------------------------------------------------------------
# Chèn
# ---------------------------------------------------------------------------

def chen(cay, v, con_tro):
    """CHÈN: thêm khóa v (chưa có trong cây) kèm con trỏ bản ghi con_tro.

    Đọc h_i nút; ghi nhiều nhất 2*h_i + 1 nút.
    """
    C, duong = tim_la(cay, v)                        # tìm lá
    i = 0
    while i < len(C.khoa) and C.khoa[i] < v:         # chèn vào lá theo thứ tự
        i += 1
    C.khoa.insert(i, v)
    C.con.insert(i, con_tro)
    if len(C.khoa) <= cay.n - 1:                     # lá còn đủ chỗ: ghi lá, dừng
        cay.dia.ghi(C.id, C)
        return
    C1, K1 = tach_la(cay, C)
    chen_vao_cha(cay, C, K1, C1, duong)


def chen_vao_cha(cay, C, K1, C1, duong):
    """CHÈN-VÀO-CHA: đưa khóa K1 và con trỏ tới nút mới C1 lên cha của C.

    duong là đường từ gốc tới C, đã đọc ở TÌM-LÁ và giữ trong bộ đệm.
    Cha quá đầy thì tách nút trong và lặp ở mức trên.
    """
    if C.id == cay.goc:                              # C là gốc
        tao_goc_moi(cay, C, K1, C1)
        return
    P = duong[-2]                                    # cha của C trên đường
    j = P.con.index(C.id)
    P.khoa.insert(j, K1)                             # K1 ngay sau con trỏ tới C
    P.con.insert(j + 1, C1.id)
    if len(P.con) <= cay.n:                          # cha còn đủ chỗ: ghi cha, dừng
        cay.dia.ghi(P.id, P)
        return
    P1, K2 = tach_nut_trong(cay, P)
    chen_vao_cha(cay, P, K2, P1, duong[:-1])


def tach_la(cay, C):
    """TÁCH-LÁ: lá C có n khóa; trả lá mới C1 và khóa K1 chép lên cha.

    C giữ ceil(n/2) khóa đầu, C1 nhận các khóa còn lại và nối vào chuỗi lá
    ngay sau C. K1 là khóa nhỏ nhất của C1 và vẫn ở lại trong C1.
    """
    m = -(-cay.n // 2)                               # ceil(n/2)
    C1 = Nut(la=True, khoa=C.khoa[m:], con=C.con[m:], ke=C.ke)
    C1.id = cay.dia.cap_khoi()
    del C.khoa[m:], C.con[m:]
    C.ke = C1.id                                     # nối C1 ngay sau C
    cay.dia.ghi(C.id, C)
    cay.dia.ghi(C1.id, C1)
    return C1, C1.khoa[0]                            # chép lên


def tach_nut_trong(cay, C):
    """TÁCH-NÚT-TRONG: nút trong C có n + 1 con trỏ và n khóa.

    Với t = ceil((n + 1)/2): C giữ P_1..P_t và K_1..K_{t-1}; nút mới C1 nhận
    P_{t+1}..P_{n+1} và K_{t+1}..K_n; K_t chuyển lên cha, không ở lại mức này.
    """
    t = -(-(cay.n + 1) // 2)                         # ceil((n + 1)/2)
    K_t = C.khoa[t - 1]
    C1 = Nut(la=False, khoa=C.khoa[t:], con=C.con[t:])
    C1.id = cay.dia.cap_khoi()
    del C.khoa[t - 1:], C.con[t:]
    cay.dia.ghi(C.id, C)
    cay.dia.ghi(C1.id, C1)
    return C1, K_t                                   # chuyển lên


def tao_goc_moi(cay, C, K1, C1):
    """TẠO-GỐC-MỚI: gốc mới có hai con C, C1 và một khóa K1.

    Chỉ bước này làm cây cao thêm một mức, nên mọi lá vẫn cùng độ sâu.
    Ghi một nút: gốc mới.
    """
    R = Nut(la=False, khoa=[K1], con=[C.id, C1.id])
    R.id = cay.dia.cap_khoi()
    cay.dia.ghi(R.id, R)
    cay.goc = R.id


# ---------------------------------------------------------------------------
# Kiểm tra và in cây (không tính chi phí)
# ---------------------------------------------------------------------------

def theo_muc(cay):
    """Các mức của cây từ gốc xuống, mỗi nút ghi bằng danh sách khóa của nó."""
    muc, kq = [cay.goc], []
    while muc:
        nut = [cay.dia.xem(k) for k in muc]
        kq.append([N.khoa for N in nut])
        muc = [] if nut[0].la else [c for N in nut for c in N.con]
    return kq


def chuoi_la(cay):
    """Các khóa đọc dọc chuỗi lá, từ lá trái nhất."""
    N = cay.dia.xem(cay.goc)
    while not N.la:
        N = cay.dia.xem(N.con[0])
    khoa = list(N.khoa)
    while N.ke is not None:
        N = cay.dia.xem(N.ke)
        khoa += N.khoa
    return khoa


def chieu_cao(cay):
    """Số nút trên đường từ gốc tới một lá."""
    return len(theo_muc(cay))


def kiem_bat_bien(cay):
    """Kiểm định nghĩa B+-Tree: độ đầy, cùng độ sâu, tính chất khoảng, chuỗi lá.

    Trả danh sách lỗi; danh sách rỗng nghĩa là cây hợp lệ.
    """
    n, loi, do_sau_la = cay.n, [], set()

    def duyet(k, thap, cao, sau):
        N = cay.dia.xem(k)
        la_goc = k == cay.goc
        if any(a >= b for a, b in zip(N.khoa, N.khoa[1:])):
            loi.append("khóa không tăng ở nút %r" % N.khoa)
        for K in N.khoa:
            if (thap is not None and K < thap) or (cao is not None and K >= cao):
                loi.append("khóa %r ngoài khoảng của nút cha" % (K,))
        if N.la:
            do_sau_la.add(sau)
            if not la_goc and not -(-(n - 1) // 2) <= len(N.khoa) <= n - 1:
                loi.append("lá %r sai độ đầy" % N.khoa)
            if len(N.con) != len(N.khoa):
                loi.append("lá %r thiếu con trỏ bản ghi" % N.khoa)
            return
        p = len(N.con)
        if p != len(N.khoa) + 1:
            loi.append("nút %r: số con trỏ khác số khóa cộng 1" % N.khoa)
        if not (2 if la_goc else -(-n // 2)) <= p <= n:
            loi.append("nút trong %r sai độ đầy" % N.khoa)
        bien = [thap] + N.khoa + [cao]
        for j, c in enumerate(N.con):
            duyet(c, bien[j], bien[j + 1], sau + 1)

    duyet(cay.goc, None, None, 1)
    if len(do_sau_la) > 1:
        loi.append("các lá không cùng độ sâu")
    la = chuoi_la(cay)
    if la != sorted(la) or len(set(la)) != len(la):
        loi.append("chuỗi lá không tăng nghiêm ngặt")
    return loi


def nap_cay(dia, n, mo_ta, con_tro):
    """Dựng cây theo hình cho sẵn (dùng cho các ví dụ của ghi chú).

    mo_ta: lá là danh sách khóa; nút trong là cặp (danh sách khóa, danh sách con).
    con_tro: hàm từ khóa sang con trỏ bản ghi. Bộ đếm được đặt lại sau khi dựng.
    """
    cay = CayBPlus(dia, n)
    cac_la = []

    def dung(m):
        if isinstance(m, list):
            N = Nut(la=True, khoa=m, con=[con_tro(K) for K in m])
            cac_la.append(N)
        else:
            N = Nut(la=False, khoa=m[0], con=[dung(c) for c in m[1]])
        N.id = dia.cap_khoi()
        dia.ghi(N.id, N)
        return N.id

    cay.goc = dung(mo_ta)
    for A, B in zip(cac_la, cac_la[1:]):
        A.ke = B.id
        dia.ghi(A.id, A)
    dia.dat_lai()
    return cay


if __name__ == "__main__":
    # Chèn 2, 3, 5, ..., 31 vào cây bậc 4 rỗng và in các mức sau mỗi lần chèn.
    cay = CayBPlus(Dia(), 4)
    for v in (2, 3, 5, 7, 11, 17, 19, 23, 29, 31):
        chen(cay, v, None)
        print("chèn %2d:" % v, theo_muc(cay))
