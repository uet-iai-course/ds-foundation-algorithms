# -*- coding: utf-8 -*-
"""Khung thực hành: tự viết LƯỢT-TRUNG-TÂM của Thuật toán 04.24.

Viết thân hàm luot_trung_tam bên dưới, rồi chạy
    python3 check_practice.py --sinh-vien
Chương trình kiểm hàm của bạn trên các đồ thị của ghi chú và chạy HITS với
hàm đó thay cho hàm của hits.py. Không sửa tên hàm và tham số.

Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn.
"""


def luot_trung_tam(G, a):
    """LƯỢT-TRUNG-TÂM: h_i = tổng a_j trên các liên kết i -> j.

    G: từ điển trang -> danh sách đích; nút cụt có danh sách rỗng.
    a: từ điển trang -> điểm uy tín, có mặt mọi trang của G.
    Trả một từ điển mới trang -> điểm trung tâm chưa chuẩn hóa, có mặt mọi
    trang của G; trang không có liên kết ra có điểm 0. Không sửa G và a.
    """
    raise NotImplementedError("Chưa viết luot_trung_tam trong hits_sinh_vien.py")
