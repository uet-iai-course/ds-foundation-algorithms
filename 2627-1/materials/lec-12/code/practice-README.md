# Thực hành 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

Mã do học phần viết, chạy lại các thuật toán và ví dụ của ghi chú Bài 12 trên một đĩa mô phỏng có bộ đếm khối. Dữ kiện lấy từ Silberschatz và cộng sự (2019): bảng giảng viên mười hai bản ghi (Hình 14.1), cây theo tên bậc 4 (Hình 14.9), bốn bit đầu của giá trị băm theo khoa (Hình 24.9), các bài 14.3, 14.4, 24.6 và 15.13.

## Môi trường

- Python 3, chỉ thư viện chuẩn (`copy`, `heapq`, `math`, `random`, `argparse`, `unittest`).
- Không cần cài thêm gói, không cần mạng.
- Đĩa là mô phỏng: chương trình đếm lần truyền, lần định vị và lần ghi khối theo mô hình chi phí của ghi chú, không đo thời gian thật.

## Bản đồ tệp

| Tệp | Nội dung |
|---|---|
| `dem_khoi.py` | Lớp `Dia`: khối đánh số, đếm lần truyền, lần định vị, lần ghi; `thoi_gian()` tính $b\,t_T+S\,t_S$ với $t_S=4$ ms, $t_T=0{,}1$ ms. Tệp tuần tự `tao_tep`, phép chọn `quet`, `tim_nhi_phan_khoi` |
| `bplus_tree.py` | B+-Tree trên đĩa mô phỏng: tìm một khóa, tìm khoảng, chèn có tách nút; `kiem_bat_bien` kiểm định nghĩa B+-Tree |
| `bam_mo_rong.py` | Băm tĩnh có chuỗi tràn; băm mở rộng với bảng địa chỉ thùng; `kiem_bat_bien` kiểm (I1)–(I3) |
| `tron_danh_sach.py` | Trộn hai danh sách đã xếp; phép toán trên bitmap theo từ máy; ít nhất $k$ trong $q$ danh sách bằng trộn lần lượt và bằng cấu trúc heap |
| `check_practice.py` | Kiểm tra tự chạy: tái tạo số và trạng thái của các ví dụ trong ghi chú và các Bài tập 12.9, 12.11, 12.15 |

## Tên thủ tục trong mã giả và tên hàm

| Thủ tục | Hàm | Tệp |
|---|---|---|
| QUÉT, TÌM-NHỊ-PHÂN-KHỐI | `quet`, `tim_nhi_phan_khoi` | `dem_khoi.py` |
| CHỌN-CON, TÌM-LÁ, TÌM | `chon_con`, `tim_la`, `tim` | `bplus_tree.py` |
| TÌM-KHOẢNG | `tim_khoang` | `bplus_tree.py` |
| CHÈN, CHÈN-VÀO-CHA | `chen`, `chen_vao_cha` | `bplus_tree.py` |
| TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI | `tach_la`, `tach_nut_trong`, `tao_goc_moi` | `bplus_tree.py` |
| TRA-BĂM-TĨNH, CHÈN-BĂM-TĨNH | `tra_bam_tinh`, `chen_bam_tinh` | `bam_mo_rong.py` |
| TRA-BẢNG, CHÈN-MỞ-RỘNG | `tra_bang`, `chen_mo_rong` | `bam_mo_rong.py` |
| NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG | `nhan_doi_bang`, `tach_thung` | `bam_mo_rong.py` |
| TRỘN | `tron` | `tron_danh_sach.py` |
| VÀ, HOẶC, KHÔNG | `va`, `hoac`, `khong` | `tron_danh_sach.py` |
| TRỘN-LẦN-LƯỢT | `tron_lan_luot` | `tron_danh_sach.py` |
| K-TRONG-Q, VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | `k_trong_q`, `vun_heap`, `lay_dinh`, `day_vao` | `tron_danh_sach.py` |

## Quy ước

- Mỗi nút B+-Tree và mỗi thùng băm là một khối của `Dia`; con trỏ con là số hiệu khối.
- Mọi lần đọc nút hay thùng đi qua `dia.doc_ngau_nhien` (một lần định vị, một lần truyền); mọi lần sửa đi qua `dia.ghi`. Khối đọc ra là bản sao, nên một nút sửa mà không ghi thì không đổi trên đĩa.
- Khi chèn vào B+-Tree, các nút trên đường đi được giữ trong bộ đệm, nên bước chèn vào cha không đọc lại.
- Bảng địa chỉ thùng của băm mở rộng nằm trong bộ nhớ. Giá trị băm có `so_bit` bit (32 trong ghi chú, 3 trong Bài tập 12.11).
- Ba phép trộn viết là `"giao"`, `"hop"`, `"hieu"` cho $\cap$, $\cup$, $\setminus$.
- Bitmap viết thành chuỗi `'0'`/`'1'`, ký tự thứ $j$ ứng với bản ghi $j$; `tu_chuoi` chia chuỗi thành các từ máy $w$ bit.

## Lệnh chạy

Từ thư mục `2627-1/materials/lec-12/code`:

```bash
python3 check_practice.py          # mọi phép kiểm, in từng phép
python3 check_practice.py -q       # chỉ in tổng kết
python3 bplus_tree.py              # chèn 2, 3, 5, ..., 31 vào cây bậc 4 rỗng, in các mức
python3 bam_mo_rong.py             # chèn mười khóa của Bài tập 12.11, in trạng thái
```

## Kết quả mong đợi

`check_practice.py` chạy 33 phép kiểm và kết thúc bằng `OK`. Các số được kiểm:

- 400 khối: đọc liền 44 ms, đọc rải rác 1 640 ms.
- Tìm mã 76766 trên bốn khối: quét 1 lần định vị, 4 lần truyền, 4,4 ms; tìm nhị phân đọc khối 2, 3, 4, 12,3 ms.
- Bảng đăng ký học 400 khối: tìm nhị phân xấu nhất 9 lần đọc, 36,9 ms; tìm nhị phân nhanh hơn quét từ $b_r=330$.
- Cây theo tên: tìm Katz đọc 3 nút và 1 khối bản ghi, 16,4 ms; tìm khoảng [El Said, Kim] đọc 5 nút; chèn Adams đọc 3, ghi 3 nút; chèn Lamport đọc 3, ghi 5 nút, cây vẫn cao 3.
- Bảng đăng ký học, B+-Tree bậc 20: cao 4, truy vấn điểm 20,5 ms.
- Băm tĩnh theo mã: tìm 22222 đọc 1 khối, tìm 98345 đọc 2 khối; đọc mọi 480 thùng liền nhau 52 ms.
- Băm mở rộng theo khoa: các trạng thái sau Srinivasan, Wu, Mozart, rồi Einstein, El Said, Gold, Katz, và trạng thái cuối có $g=3$, sáu thùng, Brandt ở thùng tràn.
- Bitmap: Finance AND lương 80 000 cho bản ghi 9; ba truy vấn cho các bản ghi 1, 4, 6, 7, 11, rồi 3 bản ghi, rồi 8 bản ghi.
- Ít nhất 2 trong 3 từ khóa: {1, 2, 3}; ít nhất 3 trong 3: tập rỗng.

## Phép kiểm ngẫu nhiên

Ngoài các ví dụ, `check_practice.py` chèn 400 khóa ngẫu nhiên vào B+-Tree với $n=3,4,5,7$ và kiểm sau mỗi lần chèn: số nút đọc bằng chiều cao, số nút ghi không quá $2h_i+1$; cuối cùng kiểm định nghĩa B+-Tree và các truy vấn khoảng. Băm mở rộng nhận 500 khóa ngẫu nhiên rồi được kiểm (I1)–(I3). Trộn, bitmap và ít nhất $k$ trong $q$ được so với phép toán trên tập của Python.
