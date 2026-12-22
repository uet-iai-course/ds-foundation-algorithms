# Storyboard Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ

Tệp này thay hoàn toàn storyboard của bài cũ "Mô hình I/O và sắp xếp ngoài bộ nhớ" (đã rút khỏi chương trình 13 bài, `NGUYEN-TAC-HOC-PHAN.md` mục 0).

- **Deck:** `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` (chưa viết; deck cũ `lecture-12-mo-hinh-io-va-sap-xep-ngoai-bo-nho.html` không dùng lại).
- **Nguồn nội dung (P1):** `materials/lec-12/lecture-note.md` (md5 `a9dc9f46…`), `materials/lec-12/exercises.md` (md5 `78bfc691…`, commit `40efb49`: đánh số lại theo thứ tự đọc, bài $k$ trong $q$ là 12.15, phép chọn có phủ định 12.16, B+-Tree khóa ghép 12.17); sách: Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019), viết tắt DSC. Số hiệu khối 12.k trong tệp này là số hiệu của ghi chú hiện hành (không dùng số khối cũ của `outline.md`).
- **Quy tắc áp dụng:** `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34 (NT17 bản 2026-12-19/20: đếm cả công thức nội dòng, nhãn hình dài; trang có hình nhắm 20, trần 30; trung vị deck ≤ 30); `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-1 … NT-DSFA-12, BT-DSFA-11; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25. Quyết định Q1–Q9 trong `prompt-xay-dung-bai-12.md` (đều "theo đề xuất").
- **Vai lập tệp:** tác tử viết storyboard (giai đoạn III.1), `no-ai-slop` chế độ Edit cho mọi dòng sinh viên sẽ đọc. Mọi con số dưới đây đã được tính lại (mục 9).

## 0. Tóm tắt quyết định

1. **Sáu mạch giảng và một mạch recitation** (NT10, NT-DSFA-10): 1 Mở đầu; 2 Mô hình chi phí I/O và phép chọn (Mục 1); 3 Chỉ mục có thứ tự và B+-Tree (Mục 2); 4 Chỉ mục băm (Mục 3); 5 Bitmap Index và chỉ mục đảo (Mục 4); 6 Tổng kết (gồm Mục 5 và Tình huống 12.1); 7 Bài tập trên lớp. Mục 5 không thành mạch riêng: bảng so sánh của nó là bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí` của P4, và trang "Vấn đề trung tâm" cuối gắn mỗi cấu trúc với giả thiết của nó (theo `outline.md`).
2. **Số trang:** phần giảng 55 trang (5 + 6 + 14 + 10 + 10 + 10), đúng trần 55 của NT-DSFA-11 và Q7; trên khoảng 42–50 nên ghi lý do (NT-DSFA-11): bốn cấu trúc, mỗi cấu trúc có trang thuật toán, tính đúng, chi phí; bốn câu hỏi dự đoán cần trang lời giải kế tiếp vì P7 cấm fragment. Hai trang dự phòng của bản trước đã dùng (quyết định của tác giả và điều phối viên, 2026-12-20): `s04-04b` tách các bất biến (I1)–(I3) khỏi trang định nghĩa độ sâu (G11; hàng 67 của bảng phân loại Codex bị bác), `s06-03b` cho thanh thời gian của 100 truy vấn (hàng 102; hàng 97 bị bác). Ba trang của bản trước đã gộp, không mất mục tiêu nào: tình huống `s02-01` vào "Vấn đề trung tâm" `s01-05` (cùng một câu hỏi); dữ kiện `s02-02` vào trang câu hỏi `s02-04` (bảng mã trùng hình, ký hiệu lên `s01-02`); chi phí băm tĩnh `s04-02` vào `s04-01`. Mã trang giữ số cũ; ba chỗ trống là chủ ý, để các tham chiếu trong nhật ký rà soát không đổi nghĩa. **Recitation 12 trang** (ngoại lệ Q7 riêng cho Bài 12, mục 6 mạch 7).
3. **Một ví dụ tính tay mỗi mạch (NT23), đều trên bảng giảng viên 12 bản ghi (Q6):**
   - mạch 2: tìm mã 76766 trên bốn khối (Ví dụ 12.4);
   - mạch 3: B+-Tree theo tên, $n=4$ (Ví dụ 12.8), chèn Adams rồi Lamport (Ví dụ 12.13, 12.14);
   - mạch 4: băm mở rộng theo khoa (Ví dụ 12.17, 12.18), chèn từ Srinivasan tới Katz;
   - mạch 5: ba truy vấn bitmap (Ví dụ 12.21 (a), (b); (c) thành bảng bit của trang thuật toán bitmap).
   Ví dụ khác của ghi chú (12.3, 12.5, 12.7, 12.9–12.12, 12.15, 12.16, 12.19, 12.20, 12.22–12.24) chỉ còn một dòng kết quả có số, một dòng thay số dưới công thức trung tâm, hoặc hình không kèm chuỗi tính.
4. **Câu hỏi dự đoán (NT33)**, mỗi câu là một bước của ví dụ của mạch, lời giải ở trang kế: `s02-04` (quét hay tìm nhị phân xong trước), `s03-11` (chèn Lamport: khóa nào lên gốc), `s04-07` (chèn Katz: bước nào xảy ra), `s05-02` (câu (b): còn bao nhiêu bản ghi).
5. **Kết quả chính có trang "Ý tưởng chứng minh"** (NT6): Định lý 12.14 (`s03-05`), Mệnh đề 12.29 (phát biểu ở `s04-04b`, chứng minh ở `s04-09`). Kết quả chính có trang "Tính đúng" kèm bảng hay bất biến: Mệnh đề 12.17(a) (`s03-07`), Mệnh đề 12.21 (`s03-13`), Mệnh đề 12.38 (`s05-08`). Kết quả chi phí trình bày bằng công thức có chú giải hay bảng chi phí: Mệnh đề 12.7, 12.17(b)(c), 12.25, 12.34. Kết quả phụ chỉ ở ghi chú diễn giả hay bảng tổng kết: Mệnh đề 12.22 (hàng "B+-Tree: chèn" của `s06-01`), 12.30, 12.40 (12.40 lên recitation `s07-09`, `s07-09b`), Nhận xét 12.4, 12.11, 12.18, 12.26, 12.31.
6. **Chu trình rút gọn có lý do** (CLAUDE.md, mục "Learning cycle"):
   - tìm nhị phân trên khối (Thuật toán 12.6): tìm nhị phân là kiến thức CTDL; deck chỉ chạy tay và tính chi phí, giả mã ở ghi chú;
   - tìm trên B+-Tree (Thuật toán 12.15, 12.16): tổng quát hóa tìm trên cây tìm kiếm của CTDL; trang thuật toán là hình ba bước kèm quy tắc chọn con, giả mã ở ghi chú;
   - phép toán bitmap (Thuật toán 12.33): mỗi bước là một phép logic trên từ máy;
   - ít nhất $k$ trong $q$ từ khóa (Thuật toán 12.39): không giảng; sinh viên tự dựng ở recitation (Bài tập 12.15), lời giải trên `s07-09`, `s07-09b`. Trang `s05-09` nêu bài toán (đầu vào, đầu ra, $k=q$ là AND, $k=1$ là OR) để giữ phạm vi Q4 và trả lời câu hỏi mạch 5 (G18).
7. **Chỉ mục dày và thưa, phân cụm:** Định nghĩa 12.9–12.10 gộp vào trang chỉ mục nhiều mức (`s03-01`; chỉ mục dày là nhãn hình) và trang chi phí truy vấn khoảng (`s03-08`); phản ví dụ chỉ mục thưa theo tên (tìm Mozart) và Nhận xét 12.11 ở ghi chú diễn giả của `s03-01`.
8. **Bài tập tổng hợp của "Tổng kết"** (NT15, NT-DSFA-10): Bài tập 12.16 (phép chọn có phủ định), mục tiêu 1, 2, 5, không trùng bài recitation.
9. **Recitation:** 12.9, 12.11, 12.13, 12.15 (theo `exercises.md`), mỗi bài một trang đề và một hay hai trang lời giải; 12.11 và 12.15 mỗi bài hai trang lời giải (tác giả, 2026-12-20, nhật ký yêu cầu hàng 47).
10. **Hình:** 23 trang có hình: 13 bản `-slide.svg` vẽ lại từ hình ghi chú (ba bản là từng khung của `extendable-hash-steps.svg`); 10 hình mới (mục 5; vòng 2 thêm `extendable-hash-einstein-slide.svg` cho `s04-06`). Không raster. Không hình nào của ghi chú dùng nguyên.
11. **Quyết định của tác giả và điều phối viên ngày 2026-12-20 cho vòng sửa thứ nhất:**
   - Mạch mở đầu giữ khung NT11; các hàng 8, 9, 10, 13 bị bác. Tác giả miễn cho mạch mở đầu hai tiêu chí "Hiểu trực quan thuật toán" và "Trực quan hóa" của vòng Codex.
   - Hàng 26 bị bác; hàng 36, 47, 86 theo phương án không thêm trang.
   - Hàng 67 bị bác: trang dự phòng thứ nhất dùng cho `s04-04b` (G11). Hàng 102 được nhận và dùng trang dự phòng thứ hai (`s06-03b`); hàng 97 bị bác.
   - Hàng 118 được nhận: recitation Bài 12 có 12 trang, ngoại lệ Q7 (nhật ký yêu cầu hàng 47).
   - Đề xuất về Ví dụ 12.4 (một lần định vị mỗi khối) chuyển sang mục 14. Thứ tự §2 giữ như ghi chú (hàng 42 bị bác).
12. **Quyết định ngày 2026-12-20 cho vòng sửa thứ hai** (bảng phân loại Codex vòng 2, `triage-codex-sb-v2.md`):
   - Tác giả (nhật ký yêu cầu hàng 48): mạch mở đầu được miễn ba tiêu chí "Hiểu trực quan thuật toán", "Trực quan hóa", "Từ lý thuyết đến thuật toán"; mạch "Tổng kết" được miễn "Hiểu trực quan thuật toán". Ghi ở đầu mạch 1 và mạch 6.
   - Điều phối viên: hàng 115 nhận ("**Quy ước:** lá tối đa 3 khóa." trên `s07-01`; hình lá vẫn bác); hàng 127 nhận như đề xuất (`s07-08` 59 ≤ 60, "lấy ra", "vun đống" giữ nguyên); hàng 101 nhận với phương án dự phòng, và phương án dự phòng được dùng (`s06-02` giữ nguyên, mục 12).
   - Đề xuất A3 về ghi chú (dòng 1339, "chuỗi kỳ vọng 9 khối") vào mục 14.
13. **Vòng storyboard thứ ba là vòng cuối** (điều phối viên quyết 2026-12-20, tác giả vắng, nhật ký yêu cầu hàng 49; A12 của `triage-codex-sb-v3.md`): mỗi phần đã qua ba vòng Codex, không chạy vòng thứ tư; các hàng C, Y của vòng 3 đã áp dụng cho cả bảy mạch; tiêu chí còn dưới 9 ghi ở mục 14. Điểm Codex vòng 3 (trước khi áp dụng bảng phân loại vòng 3):

   | Tiêu chí | Toàn bài | M1 | M2 | M3 | M4 | M5 | M6 | M7 |
   |---|---|---|---|---|---|---|---|---|
   | Ý đồ của mạch | 8,5 | 8,5 | 8,5 | 8,5 | 8,5 | 9 | 8,5 | 8 |
   | Hiểu trực quan thuật toán | 8,5 | 6 (miễn) | 8,5 | 8,5 | 8,5 | 8,5 | 6,5 (miễn) | 8,5 |
   | Mạch dẫn dắt | 9 | 8,5 | 9 | 9 | 9 | 8,5 | 8,5 | 8,5 |
   | Trực quan hóa | 8,5 | 5,5 (miễn) | 9 | 9 | 9 | 9 | 8,5 | 9 |
   | Liên kết ví dụ–toán | 8,5 | 8,5 | 8,5 | 8,5 | 8,5 | 8,5 | 8,5 | 8,5 |
   | Cân bằng trực giác–chứng minh | 8,5 | 8,5 | 8,5 | 8,5 | 8 | 8,5 | 8 | 8 |
   | Từ lý thuyết đến thuật toán | 8,5 | 7 (miễn) | 8,5 | 8,5 | 8,5 | 8,5 | 8 | 8,5 |

   "Miễn": tiêu chí tác giả miễn (quyết định 12). A10: câu hỏi 32,8 ms ở ghi chú diễn giả `s06-06`; A11: giữ các quy tắc NT26, NT-DSFA-12, BT-DSFA-11, NT25, FIG30.
14. **Giai đoạn 2, vòng 5 (Claude CLI, bản `0df0fbf` = v33; sửa ở v34, v35):** mạch 2 **đạt điều kiện dừng** (`STOP: passed`: Ý đồ 9, Hiểu 9, Dẫn dắt 9, Trực quan 9, Liên kết 9,5, Cân bằng 9, Từ LT 9) và đóng băng: v33–v35 không đổi trang `s02-*` nào. Các mạch khác sửa theo `triage-gd2-v5-m13.md`, `triage-gd2-v5-m4567.md` và bản rà chính xác v34; ba số suy ra ($g\ge12$, ngưỡng phân cụm, công thức (1) phân cụm) do điều phối viên duyệt (mục 9, 13, 14 R18); v36 sửa ngưỡng phân cụm (164 khối của v35 sai, rà chính xác v35), vòng 6 bỏ hẳn số này khỏi deck (D4).
15. **Giai đoạn 2, vòng 6 (Claude CLI, bản `fe77637` = v37; lần sửa cuối ở v38):** mạch 1, 3, 4, 5 **hết sáu lượt (E4)**; sửa cuối theo `triage-gd2-v6-m13.md`, `triage-gd2-v6-m4567.md`, không chấm lại; tiêu chí còn dưới 9 ở mục 14 "Còn thiếu sau sáu lượt". Mạch 6, 7 xong vòng 5 (chu kỳ 3, lượt 1). Vòng 6 bỏ ngưỡng "b ≤ 1" khỏi `s06-03` (D4: cận xấu nhất, không phải ngưỡng) và thêm điều kiện (3) ở `s06-05` (lời giải 12.16 (b)).
16. **Giai đoạn 2, vòng 6 của mạch 6–7 (Claude CLI, bản `e1baaca` = v39; lần sửa cuối ở v40):** mạch 6, 7 **hết sáu lượt (E4)**; sửa cuối theo `triage-gd2-v6-m67.md`, không chấm lại. Mọi mạch đã dừng: mạch 2 đạt; mạch 1, 3–7 hết sáu lượt, tiêu chí còn dưới 9 ở mục 14 "Còn thiếu sau sáu lượt".

## 1. Bảng mạch

| Mạch | Tên (trang tiêu đề mạch) | Loại | Câu hỏi của mạch (NT10, NT13) | Đầu vào | Đầu ra | Mục ghi chú | note-topic-id | Trang tiêu đề | Số trang | Phút |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | (câu hỏi trung tâm) | kiến thức Bài 01 và CTDL | nêu được câu hỏi trung tâm có số; đọc được $n_r$, $f_r$, $b_r$ của một bảng | Mở đầu, Mục tiêu, Kiến thức tiên quyết | `lec-12-topic-01` | — (bìa `lec12-s01-01`) | 6 (thêm `s01-04b`, NT-DSFA-13(b)) | 9 |
| 2 | Mô hình chi phí I/O và phép chọn | chi phí | Tìm một bản ghi theo mã trên tệp xếp theo mã tốn bao nhiêu ms khi quét và khi tìm nhị phân? | $t_T$, $t_S$, khối (Bài 01) | tính được thời gian quét $t_S+b_r t_T$ và tìm nhị phân $\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)$ từ số lần truyền và định vị (44 ms, 36,9 ms trên `takes`); nêu được hai giới hạn của tìm nhị phân | §1 | `lec-12-topic-02` … `-04` | `lec12-s02-00` | 8 | 16 |
| 3 | Chỉ mục có thứ tự và B+-Tree | khái niệm + thuật toán | Cấu trúc nào trên đĩa tìm một khóa hay một khoảng khóa bằng vài lần đọc, và giữ được điều đó khi chèn? Phân rã (hàng 35): (i) khối nào cần đọc; (ii) một khóa hay một khoảng tốn bao nhiêu lần đọc; (iii) đường tìm còn ngắn khi bảng tăng | mô hình chi phí, 9 lần định vị của tìm nhị phân | tra cứu điểm, khoảng và chèn trên B+-Tree; đếm được số nút đọc, $(h_i+1)(t_S+t_T)$; chứng minh được $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ và vì sao phép chèn giữ định nghĩa | §2 | `-05` … `-08` | `lec12-s03-00` | 17 | 34 |
| 4 | Chỉ mục băm | thuật toán | Đọc một khối cho mỗi truy vấn điểm được không, và giữ được khi bảng tăng? | truy vấn điểm B+-Tree đọc $h_i+1$ khối | tính được chi phí băm tĩnh $(1+c)$ khối và giới hạn khi bảng tăng; chèn được trên băm mở rộng; dùng (I1)–(I3) giải thích vì sao tra 1 thùng khi không tràn | §3 | `-09` … `-11` | `lec12-s04-00` | 12 | 26 |
| 5 | Bitmap Index và chỉ mục đảo | thuật toán + chi phí | Kết hợp tập kết quả của nhiều điều kiện hay nhiều từ khóa thế nào mà không đọc lại bản ghi? (hàng 79) | B+-Tree và chỉ mục băm trả tập con trỏ cho từng điều kiện | trả lời được truy vấn nhiều điều kiện bằng AND, OR, NOT trên bitmap ($\lceil n_r/w\rceil$, $2\lceil n_r/w\rceil$ phép toán); giao được hai danh sách đảo với $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so; phát biểu được bài toán ít nhất $k$ trong $q$ và chạy được cách trộn lần lượt, cận $T(q+1)/2$ phép so | §4.1–4.3 (§4.3: bài toán ở `s05-09`, trộn lần lượt ở `s05-10`, thuật toán đống ở recitation) | `-12` … `-14` | `lec12-s05-00` | 11 | 22 |
| 6 | Tổng kết | tổng kết | (trả lời câu hỏi trung tâm) | đầu ra mạch 2–5 | chọn được cấu trúc theo loại truy vấn và nêu giả thiết làm lựa chọn hỏng ($m\le6$ trên `takes`); kiểm được 100 truy vấn mỗi giây bằng mô hình chi phí | §5, Tình huống 12.1, Tóm tắt | `-15`, `-17`, `-18`, `-19`, `-20` | `lec12-s06-00` | 10 | 13 |
| 7 | Bài tập trên lớp | bài tập (NT-DSFA-4) | Khi chèn khóa, lập bitmap hay trộn $q$ danh sách, mỗi cấu trúc chạy thế nào và vì sao vẫn đúng? (vòng 3 hàng 93) | mạch 3–5 | dựng được B+-Tree và bảng băm mở rộng bằng cách chèn từng khóa; lập được Bitmap Index theo khoảng và trả lời truy vấn hai điều kiện; thiết kế và chứng minh được phép trộn $q$ danh sách bằng đống (vòng 3 hàng 93); lời giải 12.9, 12.11, 12.13, 12.15 khớp `exercises.md` | `exercises.md` | — | `lec12-s07-00` | 14 (NT-DSFA-13(a)) | 60 |

Phần giảng: 6 + 8 + 17 + 12 + 11 + 10 = 64 trang (kể cả bìa và trang tiêu đề mạch), đúng trần riêng của Bài 12 (NT-DSFA-13(a), giai đoạn 2, E2); 9 + 16 + 34 + 26 + 22 + 13 = 120 phút. Recitation: 14 trang, 60 phút (12.9: 4 trang, 17 phút; 12.11: 3 trang, 15 phút; 12.13: 2 trang, 10 phút; 12.15: 3 trang, 14 phút; trang tiêu đề và `s07-10`: 4 phút). "Bài tập về nhà" và "Tài liệu tham khảo" giữ hai trang riêng vì NT15 và NT-DSFA-10 đòi cả hai, trang tham khảo là trang cuối của mạch.

Giai đoạn 2 (2026-12-21, `review-log.md` E1–E5, kế hoạch `ke-hoach-cau-truc-v1.md` của scratchpad, điều phối viên duyệt): thêm 9 trang giảng (`s01-04b`, `s02-05b`, `s02-06b`, `s03-01b`, `s03-04b`, `s03-14`, `s04-02`, `s04-08b`, `s05-10`) và 2 trang recitation (`s07-02b`, `s07-10`); không bỏ trang nào; đổi thứ tự hai chỗ (`s03-03` lên trước `s03-02`; `s04-04b` xuống sau `s04-06`). Vòng Codex 1 của giai đoạn 2 đổi thêm một chỗ: `s03-04b` lên trước `s03-04` (`triage-gd2-v1-m123` hàng 37).

Liên kết giữa các mạch (NT13):

- 1 → 2: trang tình huống `s01-04b` đặt hai làn thời gian 44 ms và 8,2 ms trên bảng đăng ký học 400 khối, 100 truy vấn mỗi giây; hộp `s01-05` nêu ngưỡng tối đa 2 khối rời mỗi truy vấn và hỏi cấu trúc nào chỉ ra các khối đó (giai đoạn 2, vòng 3, Q1: làn 60 khối liền bỏ, vì Tình huống 12.1 chỉ có truy vấn điểm); mạch 2 tách 44 ms thành lần định vị và lần truyền.
- 2 → 3: tìm nhị phân trên `takes` vẫn tối đa 9 lần định vị (36,9 ms), cần tệp xếp theo đúng khóa và hỏng khi có khối tràn; 32222 nằm trong khoảng của khối 2 mà ở khối tràn (`s02-05b`, `s02-07`); mạch 3 dựng một cấu trúc chỉ ra khối cần đọc, mở bằng chính bản ghi 32222 (`s03-01b`).
- 3 → 4: truy vấn điểm qua B+-Tree vẫn đọc $h_i+1$ khối (20,5 ms trên `takes`); mạch 4 tìm cách đọc 1 khối.
- 4 → 5: ví dụ dùng hai chỉ mục riêng, theo khoa và theo lương, mỗi chỉ mục trả tập con trỏ cho một điều kiện; điều kiện "Finance và lương 80 000" cần kết hợp hai tập đó (vòng 2 hàng 138; vòng 3 hàng 89: B+-Tree và băm không nhất thiết đơn thuộc tính, `takes` dùng khóa ghép); mạch 5 biến mỗi điều kiện thành một hàng bit và mỗi từ khóa thành một danh sách đã xếp (hàng 79).
- 5 → 6: mỗi cấu trúc có loại truy vấn và giả thiết riêng; mạch 6 mở bằng "Vấn đề trung tâm" (`s06-03b`, ngay sau `s06-00`): 100 truy vấn, ngân sách $1\,000/100=10$ ms, $k\,(4+0{,}1)\le10\iff k\le2$ (vòng 5: theo chiều suy luận), trả lời ngưỡng "tối đa 2 khối rời" của `s01-05`; rồi nêu ngưỡng $m\le6$ của truy vấn khoảng và cây chọn cấu trúc (`s06-03`, vòng 4), sau cùng đặt các cấu trúc cạnh nhau (`s06-01`, `s06-02`).
- 6 → 7: mạch 6 chọn cấu trúc theo loại truy vấn; recitation chạy tay phép chèn, lập bitmap và trộn danh sách, để kiểm các bất biến mà mạch 3–5 chứng minh (vòng 2 hàng 138; vòng 3 hàng 93).

## 2. Quy ước chung

- **Khung (P7):** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="12">`, lớp gốc `course-deck`; không fragment, không `<style>`; `style=""` chỉ cho hình hay bố cục đơn lẻ. `data-slide-id` dạng `lec12-sKK-mm`; trang tiêu đề mạch `lec12-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 12".
- **Số đếm (NT17):** mỗi từ tách bằng khoảng trắng có chữ hay số là 1; mỗi công thức nội dòng `$…$` là 1; chữ trong ô bảng tính, số và công thức trong ô không tính; nhãn SVG dài hơn 5 âm tiết tính đủ; tiêu đề, công thức hiển thị, ghi chú diễn giả không tính. Trần: 40 (trang chữ), 30 (trang có hình), 60 (Mục tiêu học tập, Nội dung, Bảng tổng kết, So sánh, Tài liệu tham khảo, Bài tập về nhà và đề bài sách không có "Lời giải:"; bảng chi phí theo NT-DSFA-7). Số đếm ghi ở mỗi trang là số dự kiến, đếm trên chữ mặt trang dự kiến; người viết deck đếm lại bằng `deck_lint.py`.
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 12, §k (…); Silberschatz và cộng sự 2019, …</p>`. Ghi chú diễn giả không được gửi cho Codex, nên mọi ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong:** "Ký hiệu:", dấu thập phân phẩy (`0{,}1`), "Lời giải"; không "Nhu cầu:" (NT14); không mã nội bộ trên mặt trang (VP8); không "→" nối hai cụm chữ (NT18); mục danh sách không mở bằng "nên", "do đó", "suy ra"; công thức nội dòng có hai quan hệ trở lên viết thành công thức hiển thị (INLINEREL); không câu chép nguyên văn từ 8 từ trở lên của ghi chú hay ghi chú diễn giả (NOTECOPY, DUPNOTE).
- **Tên đối tượng xuyên suốt:** "bảng giảng viên" (12 bản ghi, Ví dụ 12.1), "bảng đăng ký học `takes`" ($10\,000$ bản ghi, 400 khối), "ba tài liệu" (data clean, data base, clean base).
- **Bảng giảng viên** (dữ kiện dùng ở mọi mạch; bản ghi đánh số theo `ID`):

| Số | `ID` | `name` | `dept_name` | `salary` | Khối |
|---:|---|---|---|---:|---:|
| 1 | 10101 | Srinivasan | Comp. Sci. | 65 000 | 1 |
| 2 | 12121 | Wu | Finance | 90 000 | 1 |
| 3 | 15151 | Mozart | Music | 40 000 | 1 |
| 4 | 22222 | Einstein | Physics | 95 000 | 2 |
| 5 | 32343 | El Said | History | 60 000 | 2 |
| 6 | 33456 | Gold | Physics | 87 000 | 2 |
| 7 | 45565 | Katz | Comp. Sci. | 75 000 | 3 |
| 8 | 58583 | Califieri | History | 62 000 | 3 |
| 9 | 76543 | Singh | Finance | 80 000 | 3 |
| 10 | 76766 | Crick | Biology | 72 000 | 4 |
| 11 | 83821 | Brandt | Comp. Sci. | 92 000 | 4 |
| 12 | 98345 | Kim | Elec. Eng. | 80 000 | 4 |

**Bảng màu toàn deck (NT32).** Mỗi đại lượng giữ một màu trên mọi trang có màu; một màu không mang đại lượng thứ hai ở bất kỳ mạch nào. Chỉ tô màu khi trang có biểu diễn thứ hai của cùng đại lượng (G14).

| Màu | Macro | Đại lượng | Trang dùng |
|---|---|---|---|
| `term-a` #B15A2B | `\tA` | $t_T$, thời gian truyền khối, và mọi số hạng truyền: $b\,t_T$, $(b_1+b_2)\,t_T$, số $0{,}1$ ms khi thay $t_T$; phần "truyền" của thanh trong `io-seq-random-slide.svg` | `s02-03`, `s02-05`, `s02-06` (ô bảng và dòng thay số), `s04-01` (công thức và dòng thay số 98345, vòng 2 hàng 63), `s05-08`, `s06-03b` (dòng thay số từ mô hình, vòng 2 hàng 92) |
| `term-b` #1565C0 | `\tB` | $t_S$, thời gian định vị, và mọi số hạng định vị: $S\,t_S$, $2t_S$, số $4$ ms khi thay $t_S$; phần "định vị" của thanh | `s02-03`, `s02-05`, `s02-06` (ô bảng và dòng thay số), `s04-01`, `s05-08`, `s06-03b` |
| `term-c` #7B5EA7 | `\tC` | $g$, độ sâu toàn cục; nhãn "g = …" trên hình băm mở rộng | `s04-03` (mặt trang và hình), `s04-04b`, `s04-07`, `s04-08` |
| `term-d` #00796B | `\tD` | $g_j$, độ sâu cục bộ; nhãn độ sâu trên mỗi thùng của hình băm mở rộng | `s04-03` (hình), `s04-04b`, `s04-07`, `s04-08` |

Mọi đại lượng khác không tô màu. `s06-03` không tô màu (chỉ một biểu diễn của mốc $m\le6$). `s04-04`, `s04-05`, `s04-06` không tô màu: trên ba trang đó $g$, $g_j$ chỉ có một biểu diễn (NT32). Hình cần phân biệt thêm (ô đổi, thùng mới, lá nhận khóa, ô xuất của phép trộn, cột bản ghi trong bảng bit) dùng viền đậm, nét đứt, nền nhạt không màu hay nhãn chữ. `step1-slide.svg` ở `s04-03` ghi "g = 1" và độ sâu "1" bằng `term-c`, `term-d` như các khung sau, để màu khớp trước khi `s04-04` định nghĩa hai đại lượng. Giữ `term-c`, `term-d` cho $g$, $g_j$ trong cả deck (G24 để điều phối viên chọn; giữ để nhất quán).

## 3. Bảng ký hiệu và thuật ngữ (NT9, NT32, VP4)

| Ký hiệu hay thuật ngữ | Nghĩa | Trang giới thiệu trên deck | Nhắc lại tại chỗ | Màu |
|---|---|---|---|---|
| $t_T$; $t_S$ | thời gian truyền một khối; thời gian định vị một khối (gồm độ trễ quay) | `s01-02` (Nhắc lại, Bài 01) | `s02-03` (chú giải), `s03-07` (cột "Bước"), `s04-01` (công thức tìm), `s05-08` (chú giải) | $t_T$ và mọi số hạng truyền khối: `\tA` (term-a); $t_S$ và mọi số hạng định vị: `\tB` (term-b) |
| $b$; $S$ | số lần truyền khối; số lần định vị | `s02-03` | `s02-05` | như trên |
| $n_r$; $f_r$; $b_r$ | số bản ghi; số bản ghi mỗi khối; số khối của quan hệ $r$ | `s01-02` ("Ký hiệu:") | `s02-06` | — |
| phép chọn (selection) | lấy các bản ghi thỏa một điều kiện | `s02-04` | | |
| $n$ | số con trỏ tối đa của một nút B+-Tree (bậc) | `s03-02` | `s03-03` | — |
| $h_i$; $P_j$, $K_j$ | chiều cao B+-Tree: số nút trên đường từ gốc tới lá; con trỏ và khóa thứ $j$ của nút | `s03-02` | `s06-01`, `s06-02` | — |
| $N$ | số khóa ở các lá | `s03-04` | `s03-05` | — |
| $\delta$ | $\lceil n/2\rceil$, số con tối thiểu của nút trong khác gốc | `s03-05` ("Đặt") | — | — |
| $m$ | số khóa (bản ghi) thỏa truy vấn | `s03-08` | `s05-05` (nhắc nghĩa trong dòng "Lưu ý:"), `s06-05` | — |
| $h$; $n_B$; $c$ | hàm băm; số thùng; số thùng tràn của một chuỗi | `s01-02` ($h$); `s04-01` ($n_B$, $c$) | — | — |
| $g$; $g_j$ | độ sâu toàn cục; độ sâu cục bộ của thùng $j$ | `s04-04` (nhãn hình từ `s04-03`) | `s04-04b`, `s04-05`, `s04-06`, `s04-07`, `s04-08` | $g$: `\tC` (term-c); $g_j$: `\tD` (term-d), chỉ trên trang có hai biểu diễn |
| (I1), (I2), (I3) | ba bất biến của bảng địa chỉ thùng | `s04-04b` | `s04-09` | — |
| $A$, $a$; $B_a$; $E$; $w$ | thuộc tính và một giá trị; bitmap của giá trị $a$; bitmap tồn tại; số bit một từ máy | `s05-01` ($A$, $B_a$), `s05-04` ($E$), `s05-05` ($w$) | — | — |
| $L(x)$; $L_1$, $L_2$; $b_1$, $b_2$ | danh sách đảo của từ $x$; hai danh sách được trộn; số khối của chúng | `s05-06`, `s05-07`, `s05-08` (chú giải) | `s05-09` | $2t_S$: `\tB`; $(b_1+b_2)t_T$: `\tA` |
| $T$; $u$ | tổng độ dài các danh sách; định danh ở đỉnh đống | `s07-08` ("đặt"); `s07-09` | `s07-09b` | — |
| quét tuyến tính (linear scan) | đọc mọi khối, kiểm mọi bản ghi | `s02-04` | | |
| khối tràn (overflow block) | khối nối cuối tệp cho bản ghi chèn sau | `s02-07` | | |
| chỉ mục dày (dense index) | một mục cho mỗi giá trị khóa tìm kiếm (Định nghĩa 12.10; vòng 3 hàng 33) | `s03-01` (nhãn hình) | | |
| chỉ mục thưa (sparse index) | một mục (khóa đầu khối, khối) cho mỗi khối mức dưới | `s03-01` | | |
| chỉ mục nhiều mức (multilevel index) | chỉ mục thưa chồng lên chỉ mục | `s03-01` (tiêu đề) | | |
| B+-Tree; lá; nút trong (nonleaf node) | | `s03-02` | | |
| truy vấn điểm (point query); truy vấn khoảng (range query); bộ đệm (buffer) | | `s03-07`; `s03-08`; `s03-07` | `s06-03b` (bộ đệm) | |
| chỉ mục phân cụm (clustering index) | tệp xếp theo chính khóa của chỉ mục | `s03-08` | `s06-05` | |
| tách lá, tách nút trong; chép lên, chuyển lên | tên bước của Thuật toán 12.20 | `s03-09`, `s03-10` | `s03-12`, `s03-13` | |
| băm tĩnh; thùng (bucket); thùng tràn (overflow bucket) | | `s04-01` | | |
| băm mở rộng (extendable hashing); bảng địa chỉ thùng (bucket address table) | | `s04-03` | | |
| độ sâu toàn cục (global depth); độ sâu cục bộ (local depth) | | `s04-04` | | |
| bitmap; Bitmap Index (chỉ mục bitmap); bitmap tồn tại (existence bitmap) | | `s05-01`, `s05-04` | | |
| chỉ mục đảo (inverted index); danh sách đảo (inverted list) | | `s05-06` | | |

Bỏ $lo$, $hi$, $mid$ khỏi mặt trang (G33): bảng vết `s02-05` dùng cột "Khối còn xét"; ba ký hiệu chỉ ở ghi chú diễn giả.

Màu (NT32): bảng màu toàn deck ở mục 2. Trang có hai biểu diễn cùng màu: `s02-03` (công thức, dòng thay số, hai thanh của hình), `s02-05` (công thức và dòng thay số trong một khối hiển thị), `s02-06` (ô bảng và dòng thay số), `s05-08` (công thức và dòng thay số), `s04-03` (mặt trang và hình), `s04-04b` (công thức và dòng thay số), `s04-07`, `s04-08` (nhãn $g$, $g_j$ trên hình và dòng chữ).

## 4. Công thức trung tâm (NT31) và kết quả chính (NT6)

| Công thức (lần hiển thị đầu) | Trang | Dạng chú giải | Nhãn (≤ 6 âm tiết, nêu vai trò) | Dòng thay số (dữ kiện ví dụ của mạch) | "Trực quan." / "Lưu ý:" | Màu |
|---|---|---|---|---|---|---|
| $\tA{b\,t_T}+\tB{S\,t_S}$ (Định nghĩa 12.3) | `s02-03` | (b) | (1) truyền khối · (2) định vị | $400\cdot\tA{0{,}1}+1\cdot\tB{4}=44$ ms; $400\cdot\tA{0{,}1}+400\cdot\tB{4}=1\,640$ ms (hiển thị, cạnh hai thanh cùng màu); trang kế: $b=4,S=1$ và $b=3,S=3$ | tiêu đề khẳng định "Một lần định vị tốn bằng 40 lần truyền" chở cách đọc theo đơn vị (G17, hàng 18) | `\tA`, `\tB` |
| quét $t_S+b_r\,t_T$; tìm nhị phân $\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)$ (Mệnh đề 12.7) | `s02-06` | (d): bảng chi phí NT-DSFA-3, cột "Bước" nêu vai trò; ô "Số lần" có $\le$ (G4) | quét: định vị · quét: truyền · tìm nhị phân: đọc khối giữa | `takes`, $b_r=400$: $400\cdot\tA{0{,}1}+\tB{4}=44$ ms; $9\cdot(\tA{0{,}1}+\tB{4})=36{,}9$ ms; $\tB{32}-\tA{39{,}1}=-7{,}1$; $b_r=4$: 4,4 và 12,3 ms, $\tB{8}-\tA{0{,}1}=+7{,}9$ (hiệu cùng chiều tìm nhị phân trừ quét, vòng 3 hàng 20) | "Trực quan. Mỗi vòng giữ nhiều nhất một nửa:" và dãy $400\to\cdots\to\boxed{1}$, số vòng dưới từng số, đặt trước bảng (vòng 3 hàng 18) | `\tA`, `\tB` ở ô bảng và dòng thay số |
| $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (Định lý 12.14) | `s03-04` | (c) | $\lceil n/2\rceil$: cơ số log (trong dòng "Trực quan."); $N$: số khóa ở các lá (trong câu giả thiết) | $n=4$, $N=12$: $\lceil\log_2 12\rceil=4\ge h_i=3$ | "Trực quan. Trừ gốc, nút trong chia ít nhất $\lceil n/2\rceil$ nhánh: cơ số log." (hàng 43) | không màu |
| $(h_i+1)(t_S+t_T)$ (Mệnh đề 12.17(b)) | `s03-07` | (d): bảng chi phí, số bước khớp đường đánh số của hình `s03-03` | chọn con (1, 2) · tìm trong lá (3) · đọc khối bản ghi (4) | Katz: $(3+1)(4+0{,}1)=16{,}4$ ms; `takes`, $h_i=4$: $20{,}5<9\cdot4{,}1=36{,}9$ ms (hàng 48; vòng 3 hàng 37) | "Trực quan. Mỗi mức một khối, thêm khối bản ghi; tăng theo $\log N$." (vòng 3 hàng 38) | không màu |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ (Mệnh đề 12.17(c)) | `s03-08` | (a), ba nhãn (hàng 50) | (1) gốc tới lá đầu · (2) lá giữa, tối đa · (3) lá cuối | [El Said, Kim]: $m=1+3+0=4$; $3+1+1=5\le3+\lfloor4/2\rfloor+1=6$, số hạng mang nhãn (1)(2)(3) (vòng 3 hàng 39) | "Trực quan. Mỗi lá giữa chỉ chứa khóa khớp, đầy ít nhất một nửa." | không màu |
| $2^{\tC{g}-\tD{g_j}}$ mục liên tiếp trỏ tới thùng $j$ (Định nghĩa 12.27, (I2)) | `s04-04b` | (c) có màu; vai trò của $g$, $g_j$ ở `s04-04` (trang ngay trước) | $\tC{g}$: số bit đầu tra bảng · $\tD{g_j}$: số bit đầu xác định thùng (vòng 2 hàng 56) | [Mozart] sau Mozart (hình `s04-03`): $2^{\tC{1}-\tD{1}}=1$ (G10); $g_j=g\Rightarrow1$ mục, $g_j<g\Rightarrow\ge2$ mục | "Trực quan. Giữ $g$: $g_j$ tăng 1, số mục giảm nửa." (vòng 3 hàng 55) | `\tC`, `\tD` |
| $\lceil n_r/w\rceil$ (Mệnh đề 12.34(b)); NOT $2\lceil n_r/w\rceil$ (Thuật toán 12.33) | `s05-05` | (d): bảng chi phí | AND, OR trên một từ · NOT: bù rồi AND với $E$ | $w=32$: $\lceil12/32\rceil=1$; $10\,000=312\cdot32+16$, $\lceil10\,000/32\rceil=313$; NOT $2\cdot313=626$ (vòng 2 hàng 82) | "Trực quan. Mỗi phép xử lý tối đa $w$ vị trí." (vòng 3 hàng 86); "Lưu ý:" $64m<n_r$, `takes`: $m\le156$ | không màu |
| $\tB{2t_S}+\tA{(b_1+b_2)\,t_T}$ (Mệnh đề 12.38) | `s05-08` | (b) | (1) định vị · (2) truyền $b_1+b_2$ khối | data AND clean, $b_1=b_2=1$: $\tB{2\cdot4}+\tA{2\cdot0{,}1}=8{,}2$ ms | "Trực quan. Mỗi danh sách liền nhau: một lần định vị." (giả thiết, G26; vòng 3 hàng 74) | `\tA`, `\tB` |

Công thức thứ nhất: Bài 01 (Nhận xét 01.6) đã có $b\,t_T+S\,t_S$; Định nghĩa 12.3 định nghĩa lại nó ($t_S$ gộp độ trễ quay) và nó là công thức trung tâm của mạch 2, nên trang `s02-03` chú giải đầy đủ theo NT31 thay cho một dòng "Nhắc lại:" (G38: `s02-05` lặp lại công thức trong khối hiển thị trước dòng thay số).

Công thức không trung tâm (hiển thị không nhãn hay chỉ ở dòng chữ): $(1+c)(t_S+t_T)$ (`s04-01`, dòng hiển thị có thay số 98345; Mệnh đề 12.25 là kết quả phụ), $n_B=(n_r/f_r)(1+d)$ (ghi chú diễn giả của `s04-01`), $|L_1|+|L_2|$ (`s05-08`), bất đẳng thức của chứng minh (`s03-05`), $O(q)+O(T\log q)$ (`s07-09b`, hai nhãn (1), (2) không chú giải trên mặt trang, vòng 2 hàng 131), $(4+m)\cdot4{,}1\le44\iff m\le6$ (`s06-03`, Nhận xét 12.19).

Kết quả chính và trang của chúng:

| Kết quả | Trang phát biểu | Trang chứng minh hay tính đúng | Dạng |
|---|---|---|---|
| Mệnh đề 12.7 (tính đúng, chi phí quét và tìm nhị phân) | `s02-06` | `s02-05` (vết), ghi chú diễn giả `s02-06` (bất biến đoạn khối còn xét) | bảng chi phí |
| Định lý 12.14 (cận chiều cao) | `s03-04` ("Giả thiết:", "Kết luận:") | `s03-05` "Ý tưởng chứng minh: cận chiều cao" | 4 bước, hai khối hiển thị (vòng 3 hàng 44) |
| Mệnh đề 12.17 (tra cứu đúng; chi phí điểm, khoảng) | `s03-07`, `s03-08` | dòng "Bất biến:" trên `s03-07` | bảng chi phí, công thức (a) |
| Mệnh đề 12.21 (chèn giữ B+-Tree) | `s03-13` ("Kết luận:") | `s03-13` (bảng `Bước | Chia | Giữ`) | bảng |
| Mệnh đề 12.29 (bất biến băm mở rộng) | `s04-04b` (I1)–(I3) | `s04-09` "Ý tưởng chứng minh: bất biến của băm mở rộng", dòng "Kết luận:" | danh sách bốn bước |
| Mệnh đề 12.38 (trộn đúng, chi phí) | `s05-08` | `s05-08` (dòng "Bất biến:") | công thức (b) |

## 5. Kế hoạch hình (NT25, NT30)

Hình mới và bản `-slide.svg` do tác tử viết deck vẽ bằng bộ sinh trong `tools/courses/ds-foundation-algorithms/2627-1/img/lec-12/` (thêm vào `generate_note_svg.py` hay tệp sinh riêng `generate_slide_svg.py`), ghi vào `2627-1/img/lec-12/`. Mọi nhãn ≤ 5 âm tiết, chữ ≥ 16 px ở 390 px, `role="img"`, `<title>`, `alt` nêu khẳng định và các số then chốt; không công thức trong SVG (công thức ở KaTeX ngoài hình; nhãn ký hiệu như "g = 1" là chữ thường). Màu theo bảng màu ở mục 2; phần đổi tô bằng viền đậm hay nét đứt. Không sửa SVG của ghi chú. Mỗi hình ≤ 7 phần tử có nhãn (NT25, G35); hình nhiều khung đếm theo khung.

| Tệp | Trang | Loại | Nội dung, nhãn | Chữ hình đã chở (bỏ khỏi mặt trang) |
|---|---|---|---|---|
| `takes-lookup-lanes-slide.svg` (mới, giai đoạn 2; vòng 3 còn hai làn) | `s01-04b` | so sánh | dải "đĩa từ" ô 1, 2, 3, …, 400, ngoặc "400 khối", hộp "bộ nhớ"; trục 0–50 ms, vạch nét đứt ở 10 ms "10 ms mỗi lượt"; làn "quét: xấu nhất": đoạn `term-b` 4 ("định vị 4 ms", "dời đầu đọc") rồi đoạn `term-a` 40 ("truyền 0,1 ms", "đĩa sang bộ nhớ", "400 khối"), đầu làn "44 ms" viền đỏ; làn "2 khối rời": hai cặp [4 \| 0,1], mỗi nửa thanh ghi "4 + 0,1", ngoặc trên hai nửa ghi "chỉ mục", "dữ liệu" (vòng 5), đầu làn "8,2 ms" tô xanh, bên phải "mức trên trong bộ nhớ"; dưới tên làn "1 định vị", "2 định vị" (vòng 5) | 44 ms, 8,2 ms của hai cách đọc; tách định vị và truyền |
| `io-seq-random-slide.svg` (vẽ lại `io-seq-random.svg`) | `s02-03` | so sánh | hai hàng vị trí khối "liền nhau" và "rải rác" với mũi tên định vị; hai thanh cùng tỉ lệ 44 ms và 1 640 ms, phần truyền `term-a`, phần định vị `term-b`; nhãn "1 lần định vị", "400 lần định vị"; khung phóng "44 = 40 + 4" (vòng 1 hàng 19, vòng 2 hàng 28) | câu so sánh 44 ms với 1 640 ms, "gấp 37 lần" |
| `instructor-time-bars-slide.svg` (mới, giai đoạn 2 vòng 4) | `s02-05` | so sánh | hai thanh cùng tỉ lệ 0–12 ms: "quét" [4 \| 4 · 0,1] "4,4 ms"; "nhị phân" ba cặp [4 \| 0,1], ba đoạn định vị "khối 2", "khối 3", "khối 4", "12,3 ms"; vạch đứt 4,4 ms; ngoặc phần chênh "+2 định vị", "−1 truyền"; định vị `term-b` trước truyền `term-a` | thời gian hai cách trên bốn khối, phần chênh 7,9 ms |
| `instructor-blocks-search-slide.svg` (vẽ lại `instructor-blocks-search.svg`, bỏ nhãn thời gian) | `s02-04` | quá trình | nhãn "bảng giảng viên, 4 khối", "xếp theo mã", "Tìm ID = 76766"; bốn khối với ba mã mỗi khối; đường "quét" một mũi tên định vị rồi liền bốn khối; đường "tìm nhị phân" đánh số 1–3 tới khối 2, 3, 4, nhãn "so sánh" giữa hai lần định vị nếu còn ≤ 7 phần tử có nhãn; bản ghi 76766 viền đậm (vòng 1 hàng 16, 21; vòng 2 hàng 11, 14) | mô tả hai đường đọc, dữ kiện bốn khối |
| `binary-search-rules-slide.svg` (mới, giai đoạn 2) | `s02-05b` | quyết định | khối 2 ba ô 22222 \| 32343 \| 33456, dưới ô đầu $\underline K$, dưới ô cuối $\overline K$, nhãn "khối giữa: 2"; khung mờ "khối 1" bên trái, "khối 3, 4" bên phải; bốn mã trên trục số: "12121" mũi tên trái "sang trái"; "76766" mũi tên phải "sang phải"; "32343" trùng ô giữa, tô xanh, "có"; "32222" trong khoảng mà không trùng ô nào, tô cam, "không có"; hai mã trong khoảng khác màu với hai mã ngoài khoảng | bốn trường hợp của một vòng tìm nhị phân |
| `scan-vs-binary-slide.svg` (mới, giai đoạn 2) | `s02-06b` | so sánh | trục ngang $b_r$ 0–512 (vạch 4, 128, 256, 330, 400, 512), trục đứng 0–60 ms; đường thẳng "quét" $4+0{,}1\,b_r$; bậc thang "nhị phân" $4{,}1(\lfloor\log_2 b_r\rfloor+1)$, bậc 4,1 … 36,9 tại $b_r$ = 1, 2, 4, …, 256; điểm tại 4 ("4,4", "12,3") và 400 ("44", "36,9"); vạch nét đứt tại 330, vùng $b_r\ge330$ tô nhạt "nhị phân nhanh hơn" | ngưỡng 330 khối và đảo chiều 4 / 400 khối |
| `overflow-binary-search-slide.svg` (mới) | `s02-07` | trạng thái | bốn khối, tên dưới khối (Mozart, Einstein, Katz, Crick); khối tràn cuối tệp chứa 32222; đường tìm 32222 dừng ở khối 2 "không có"; bản ghi trong khối tràn "vẫn tồn tại"; khối 2 phóng to "22222 … 33456", "khối 2 đầy", 32222 nét đứt "lẽ ra ở đây" (vòng 1 hàng 31, 32; vòng 2 hàng 16) | tệp không xếp theo tên; khối tràn làm tìm nhị phân sai |
| `multilevel-index-slide.svg` (vẽ lại `multilevel-index.svg`) | `s03-01` | cấu trúc | bốn tầng "1 khối", "100 khối", "10 000 khối" (nhãn "chỉ mục dày"), "1 triệu bản ghi"; đường tra cứu "đọc 3 khối"; nhãn "nhị phân: 14 lần" (hàng 37); nhãn "100 mục mỗi khối"; khung phóng chỉ mục thưa 4 khối của bảng giảng viên với các mục (khóa đầu, khối), quy tắc "mốc lớn nhất ≤ 58583", đường tìm 58583 qua mục 45565 tới khối 3 (vòng 1 hàng 36; vòng 2 hàng 30) | số khối mỗi mức của Ví dụ 12.7; Ví dụ 12.6 |
| `multilevel-overflow-slide.svg` (mới, giai đoạn 2) | `s03-01b` | trạng thái | khối "chỉ mục thưa" bốn mục (10101, 1), (22222, 2), (45565, 3), (76766, 4); bốn khối dữ liệu như `instructor-blocks-search`; khối 2 [22222, 32343, 33456] nhãn "khối 2 đầy"; "khối tràn" chứa 32222 tô cam, con trỏ nét đứt từ khối 2; đường tìm 32222 đánh số 1, 2, 3 (chỉ mục, khối 2, khối tràn), nhãn "tìm 32222: 3 khối" | chỉ mục không đổi khi chèn; lần đọc thêm |
| `bplus-instructor-slide.svg` (vẽ lại `bplus-instructor.svg`; giai đoạn 2 thêm khung phóng) | `s03-03` (đứng trước `s03-02`) | cấu trúc | cây ba mức, $n=4$; nhãn "2 con" dưới [Srinivasan]; khung phóng nút [Einstein \| Gold]: ba ô con trỏ xen hai ô khóa, dưới ba con trỏ ba khoảng "< Einstein", "[Einstein, Gold)", "[Gold, Mozart)", mũi tên tới ba lá [Brandt, Califieri, Crick], [Einstein, El Said], [Gold, Katz, Kim], nhãn nổi bật "3 con, 2 mốc"; mức đánh số ở lề; đường tìm Katz đánh số 1–4 tới khối dữ liệu 3 | khoảng khóa của từng con trỏ; vì sao 3 con cần 2 mốc; khoảng lá cho $n=4$ |
| `bplus-min-trees-slide.svg` (mới, giai đoạn 2) | `s03-04b` | cấu trúc | ba cây ít khóa nhất, $n=4$: $h_i=2$ (gốc, 2 lá), $h_i=3$ (gốc, 2 nút trong, 4 lá), $h_i=4$ (gốc, 2, 4 nút trong, 8 lá), mỗi lá hai ô khóa; nhãn dưới cây "4 khóa", "8 khóa", "16 khóa"; mũi tên giữa hai cây "thêm mức: ×2"; nhãn (1) "2 con" ở gốc, (2) "$2^{h_i-2}$ lá" ở một nhánh (tô nổi), (3) "2 khóa" ở một lá | ba thừa số của $N_{\min}=2\cdot2^{h_i-2}\cdot2$ |
| `bplus-find-range-slide.svg` (vẽ lại `bplus-find-range.svg`) | `s03-06` | quá trình | ba bước "1 tìm lá đầu", "2 quét lá", "3 sang lá kế"; lá không đi qua làm mờ "bỏ qua"; "4 khóa khớp"; Mozart "vượt cận, dừng"; nhãn "[El Said, Kim]", "1 khớp", "3 khớp", "vượt Kim: dừng" theo lá (G13, vòng 1 hàng 46, vòng 2 hàng 37, vòng 3 hàng 28) | các bước tìm khoảng bằng lời; ví dụ El Said tới Kim |
| `bplus-insert-adams-slide.svg` (vẽ lại `bplus-insert-adams.svg`) | `s03-09` | trạng thái trước và sau | hai khung "trước", "sau"; lá [Brandt, Califieri, Crick] và Adams; sau: [Adams, Brandt], [Califieri, Crick] viền đậm; nét đứt Califieri lên cha; nhãn "chép lên", "lá mới", "4/4 con" (hàng 52) | nội dung lá trước và sau, cha mới |
| `bplus-insert-flow-slide.svg` (mới) | `s03-10` | quá trình | sáu ô bước "tìm lá", "chèn vào lá", "tách lá" (nhãn "chép"), "tách nút trong" (nhãn "chuyển"), "đưa lên cha", "tạo gốc mới"; điều kiện dừng "lá ≤ n−1 khóa: dừng", "cha ≤ n con: dừng"; cạnh "cha vượt n con", "gốc tách"; vòng về "đưa lên cha"; "tạo gốc mới" hai nhánh (vòng 1 hàng 53, vòng 2 hàng 44) | thứ tự và điều kiện chuyển bước của Thuật toán 12.20 |
| `bplus-before-lamport-slide.svg` (mới) | `s03-11` | cấu trúc | cây sau khi chèn Adams; lá [Gold, Katz, Kim] viền đậm, nhãn "nhận Lamport", "4/4 con" ở cha; 4 con trỏ của cha đánh số 1–4 (vòng 2 hàng 46; vòng 3 hàng 27) | trạng thái cây trước câu hỏi |
| `bplus-insert-lamport-slide.svg` (vẽ lại `bplus-insert-lamport.svg` thành ba khung) | `s03-12` | chuỗi trạng thái | (1) lá tạm 4 khóa; (2) cha tạm 5 con, vạch chia sau con thứ 3, năm con trỏ đánh số, Gold khoanh tròn, nhãn "5 con: 3 và 2" (5 âm tiết); (3) sau tách, gốc [Gold | Mozart] (vòng 1 hàng 55; vòng 2 hàng 46, 85) | các bước tách và chia con trỏ |
| `bplus-katz-after-insert-slide.svg` (mới, giai đoạn 2) | `s03-14` | cấu trúc, đường tìm | cây sau Lamport: gốc [Gold \| Mozart]; nút trong [Califieri \| Einstein], [Kim], [Srinivasan]; lá [Adams, Brandt], [Califieri, Crick], [Einstein, El Said], [Gold, Katz], [Kim, Lamport], [Mozart, Singh], [Srinivasan, Wu]; đường tìm Katz tô nổi: gốc, [Kim], [Gold, Katz], rồi "khối 3", nhãn "đọc 1", "đọc 2", "đọc 3"; hai lá mới viền nhạt "lá mới" | cây sau hai lần chèn; số lần đọc không đổi |
| `static-hash-id-slide.svg` (vẽ lại `static-hash-id.svg`; giai đoạn 2 thêm đường tìm 15151) | `s04-01` | cấu trúc | tám thùng 0–7; thùng 5 [15151, 33456] nối thùng tràn [58583, 98345]; thùng 4 rỗng rõ; ba đường tìm đánh số: "22222" tới thùng 2 ("1 khối"), "15151" tới thùng 5, dừng ở thùng chính ("1 khối"), "98345" tới thùng 5 rồi thùng tràn ("2 khối", tô cam); thùng không đi qua làm mờ; nhãn hàm băm "tổng chữ số mod 8" | nội dung từng thùng, hàm băm, số khối của ba lần tìm |
| `extendable-hash-step1-slide.svg` (vẽ lại, hai khung) | `s04-03` | trạng thái trước và sau | "trước Mozart" ($g=0$, một thùng "chứa 2") và "sau Mozart" ($g=1$); mã bốn bit dưới bản ghi; nhãn "băm theo khoa"; nhãn $g$ `term-c`, $g_j$ `term-d` (vòng 1 hàng 64, vòng 2 hàng 65) | bảng mã năm khoa (bỏ khỏi mặt trang), trạng thái sau ba lần chèn |
| `extendable-hash-insert-flow-slide.svg` (mới) | `s04-05` | quá trình theo quyết định | "tra bảng" → "còn chỗ?" → "chèn"; "thùng và $v$ trùng mã" → "thùng tràn"; "độ sâu bằng nhau?" → "1 mục: nhân đôi"; "tách: thêm thùng"; mũi tên đậm "thử lại" về "tra bảng" (vòng 1 hàng 68, 77; vòng 2 hàng 54, 55, 58; vòng 3 hàng 51, 52) | thứ tự và điều kiện của Thuật toán 12.28; trường hợp Brandt |
| `extendable-hash-einstein-slide.svg` (mới, vòng 2 hàng 59) | `s04-06` | chuỗi trạng thái | ba khung chèn Einstein: "trước" ($g=1$); "sau nhân đôi" ($g=2$, mục 10, 11 cùng trỏ [Srinivasan, Wu]); "sau tách, thử lại" (10 → [Wu, Einstein], 11 → [Srinivasan]); không màu | nội dung thùng sau Einstein (bỏ khỏi ô "Kết quả") |
| `extendable-hash-step3-slide.svg` (khung 3) | `s04-07` | trạng thái | $g=3$; tám mục đặt ngang thùng; [Mozart] với 4 mũi tên; Katz chờ ngoài bảng; nhãn "chứa 2"; ô trống trong thùng còn chỗ; không tô đường giải (hàng 72) | trạng thái sau khi chèn Gold |
| `extendable-hash-step4-slide.svg` (khung 4) | `s04-08` | trạng thái sau thao tác | thùng tiền tố 11 tách: 110 → [El Said], 111 → [Srinivasan, Katz], hai thùng mới viền đậm; đường tra Mozart qua mục 001; vùng "bộ nhớ", "đĩa" (vòng 2 hàng 68) | kết quả chèn Katz |
| `extendable-hash-final-slide.svg` (mới, dựng từ `extendable-hash-final.svg` của ghi chú, giai đoạn 2) | `s04-08b` | trạng thái | bảng "g = 3", tám mục 000–111; sáu thùng, $g_j$ trên mỗi thùng: 000, 001 → [Mozart, Crick] (2); 010, 011 → [Kim] (2, nhãn "mới tách"); 100 → [Einstein, Gold] (3); 101 → [Wu, Singh] (3); 110 → [El Said, Califieri] (3); 111 → [Srinivasan, Katz] (3) nối thùng tràn [Brandt] (nhãn "thùng tràn"); đường tìm Physics (100) và Comp. Sci. (111 rồi thùng tràn) hai màu | trạng thái cuối, số mục mỗi thùng, hai lần tìm |
| `extendable-hash-proof-slide.svg` (mới, giai đoạn 2) | `s04-09` | trạng thái trước và sau | ô (3) "nhân đôi": $g=1$, mục 1 → [Srinivasan, Wu] ($g_j=1$), sau $g=2$ mục 10, 11 cùng trỏ thùng đó, nhãn "1 mục", "2 mục"; ô (4) "tách": thùng tạm [Srinivasan, Wu, Einstein] chia theo bit thứ 2: 10 → [Wu, Einstein], 11 → [Srinivasan], $g_j=2$; bit thứ 2 cùng màu ở mục và ở mã bản ghi, nhãn "cùng bit", "mỗi thùng 1 mục" | bước nhân đôi và bước tách của chứng minh |
| `posting-merge-slide.svg` (vẽ lại `posting-merge.svg`) | `s05-07` | quá trình | ba khung: $L(\text{data})$ [1, 2], $L(\text{clean})$ [1, 3], con trỏ "i", "j"; nhãn "bằng: xuất, tiến cả hai", "2 < 3: tiến i", "bên kia đã tới 3", "hết: dừng", mỗi nhãn ≤ 5 âm tiết (vòng 1 hàng 88, vòng 2 hàng 85) | vết data AND clean, kết quả {1}, 2 phép so |
| `kofq-count-merge-slide.svg` (mới, giai đoạn 2) | `s05-10` | vết | ba hàng danh sách đếm, mỗi ô "định danh : số đếm": "sau data" [1 : 1, 2 : 1]; "thêm clean" [1 : 2, 2 : 1, 3 : 1], nhãn "2 lần so", ô 3 : 1 tô cam "data hết"; "thêm base" [1 : 2, 2 : 2, 3 : 2], nhãn "3 lần so"; ba ô đếm ≥ 2 tô xanh, nhãn "$k=2$: xuất 1, 2, 3"; thanh độ dài 2, 3, 3 bên phải, nhãn "dài dần"; vòng 5: nền xám chỉ ở ô được xuất (hàng cuối), nhãn "xám: xuất 1, 2, 3", quy tắc "chỉ ở mới: chèn, 1", ô 3 : 1 hàng $c_2$ nền trắng nét đứt | vết trộn lần lượt, số lần so |
| `structure-choice-slide.svg` (mới, thay `structure-costs-slide.svg`) | `s06-03` | quyết định | gốc "loại truy vấn"; bốn nhánh: "một khóa: B+-Tree, băm" (nhãn "10 ms: ≤ 2 khối" (vòng 5), "cây: đệm 3 mức", "băm: không tràn"; vòng 4), "khoảng: B+-Tree" (hai nhãn "không phân cụm: $m$ ≤ 6", "phân cụm: b khối liền"; vòng 5, vòng 6), bitmap ("ít giá trị"), chỉ mục đảo ("danh sách tăng"); dải đáy dưới cả bốn nhánh "hòa vốn: quét 44 ms", "≤ 10 khối rời" (vòng 1 hàng 100, vòng 2 hàng 94; giai đoạn 2 vòng 3 mạch 6 hàng 4; vòng 5) | câu trả lời "cấu trúc nào, với giả thiết nào" |
| `throughput-bars-slide.svg` (mới; giai đoạn 2 thành năm thanh) | `s06-03b` | so sánh | năm thanh ngang "quét" 4 400, "tìm nhị phân" 3 690, "B+-Tree" 2 050, "B+-Tree, đệm" 820, "băm, không tràn" 410 ms; nhãn "$k$ = 9", "$k$ = 5", "$k$ = 2", "$k$ = 1" cạnh bốn thanh chỉ mục (vòng 3); vạch nét đứt 1 000 "1 giây"; phần vượt gạch chéo; ô nhỏ bộ nhớ, đĩa: gốc, nút trong, nút trong, lá, "khối bản ghi", khung "bộ nhớ" quanh ba mức trên, ngoặc "4 mức", "5 khối", "2 khối" | thời gian đĩa của 100 truy vấn điểm qua từng cấu trúc của mạch 2–4 |
| `recit-bplus-a-slide.svg` (mới) | `s07-02` | trạng thái | cây sau mười khóa: gốc [19]; [5 | 11] → [2, 3], [5, 7], [11, 17]; [29] → [19, 23], [29, 31]; nhãn "chép 29", "chuyển 19"; khung trước: gốc tạm, nhãn "5 con, tối đa 4", "3 trái, 2 phải"; 29 nét đứt, 19 nét liền (vòng 1 hàng 112, vòng 2 hàng 116, vòng 3 hàng 123) | cây kết quả câu (a) |
| `recit-bplus-31-slide.svg` (mới, giai đoạn 2) | `s07-02b` | chuỗi trạng thái | ba chặng: "trước": gốc [5 \| 11 \| 19], lá [2, 3], [5, 7], [11, 17], [19, 23, 29]; "tách lá": lá [19, 23], [29, 31], gốc tạm [5 \| 11 \| 19 \| 29] nhãn "5 con" tô cam, 29 tô xanh ở lá và gốc tạm, nhãn "chép"; "tách gốc": gốc mới [19], nút trong [5 \| 11] và [29], 19 tô tím chỉ ở gốc, nhãn "chuyển", "cao thêm 1" | lần chèn 31: chép ở lá, chuyển ở nút trong, gốc mới |
| `recit-bplus-d-slide.svg` (mới) | `s07-03` | trạng thái | cây sau 9, 10, 8: [5 | 9 | 11] → [2, 3], [5, 7, 8], [9, 10], [11, 17]; đường tìm 8 qua mốc 9, nhãn khoảng $[5,9)$, $[9,11)$ ở hai nhánh kề mốc 9 (vòng 1 hàng 114, vòng 2 hàng 117, vòng 3 hàng 125) | trạng thái lá sau tách ở (c), cây câu (d) |
| `recit-hash-29-slide.svg` (mới; giai đoạn 2 thêm ô chèn 19) | `s07-05b` | trạng thái trước và sau | ô trái "chèn 19": C (01) [2, 3, 11], $g_C=g=2$, một mục, nhãn "nhân đôi"; ô phải "trước 29" (B [5, 7, 23], bốn mục 100–111, $g_B=1<3$, nhãn "chỉ tách") và "sau 29" (B [5, 29] với 100, 101; E [7, 23] với 110, 111; ô thứ ba của E nét đứt ghi 31, "chèn tiếp 31"); tám mục cuối 000–111, năm thùng A–E với $g_j$ | nguyên nhân nhân đôi so với chỉ tách; cấu trúc cuối Bài tập 12.11 |
| `kofq-heap-slide.svg` (vẽ lại `kofq-heap.svg`, ba lượt) | `s07-09b` | vết | ba lượt đống (1, d) (1, c) (2, b) → (2, d) (2, b) (3, c) → (3, c) (3, b), xuất 1, 2, 3 với $k=2$; dấu lấy ra, đẩy vào; "đếm 2, đẩy 2", "đếm 2, đẩy 1", "đếm 2, đẩy 0"; "d hết"; "đống rỗng" (vòng 1 hàng 125, vòng 2 hàng 132, vòng 3 hàng 143, 145) | vết Ví dụ 12.24 |

Giai đoạn 2, vòng 3 (Claude CLI, bản đóng băng v29, v30) đổi nhãn hình; mọi nhãn mới ≤ 5 âm tiết, `deck_lint.py` không báo nhãn dài:

- `takes-lookup-lanes-slide.svg` (`s01-04b`): bỏ làn "60 khối liền" và "một khoảng mã"; thêm "dời đầu đọc", "đĩa sang bộ nhớ"; "mức trên trong bộ nhớ".
- `io-seq-random-slide.svg` (`s02-03`): đoạn định vị vẽ trước đoạn truyền trên hai thanh; khung phóng "44 = 4 + 40".
- `binary-search-rules-slide.svg` (`s02-05b`): khối 3 tách khỏi khối 4, ô đầu 45565; trên đường 40000 "> 33456: lo = 3", "< 45565: hi = 2".
- `scan-vs-binary-slide.svg` (`s02-06b`): khung phóng $b_r$ 0–16 (bậc 4,1; 8,2; 12,3; 16,4; điểm quét 4,4); nhãn "quét nhanh hơn" trước 330; rộng 1 800.
- `overflow-binary-search-slide.svg` (`s02-07`): mã 15151, 22222, 45565, 76766 dưới bốn tên; nhãn "M sau E".
- `bplus-instructor-slide.svg` (`s03-03`): "một mục mỗi khóa" dưới hàng lá.
- `bplus-katz-after-insert-slide.svg` (`s03-14`): "+ Verdi: 3 khóa" dưới lá [Srinivasan, Wu].
- `static-hash-id-slide.svg` (`s04-01`): bỏ đường tìm 15151; nhãn "98345: 2 khối".
- `extendable-hash-proof-slide.svg` (`s04-09`): "liền nhau" ở ô (3); "nửa đầu", "nửa sau" ở ô (4).
- `kofq-count-merge-slide.svg` (`s05-10`): ô 1 : 2 của hàng c2, c3 viền `term-a`, nhãn "so lại mỗi lượt"; "xếp tăng" cạnh quy tắc.
- `throughput-bars-slide.svg` (`s06-03b`), `structure-choice-slide.svg` (`s06-03`): như hai hàng trên.
- `recit-bplus-31-slide.svg` (`s07-02b`): con trỏ 1–5 của gốc tạm, vạch đứt giữa 3 và 4 qua ô 19, nhãn "K3".
- `recit-hash-29-slide.svg` (`s07-05b`): khung "trước 19: nhân đôi", "trước 29: chỉ tách"; "0 bit tự do" dưới C.
- `kofq-heap-slide.svg` (`s07-09b`): lượt 2 "đẩy (3, b)".

Giai đoạn 2, vòng 4 (Claude CLI, bản đóng băng v32) thêm hai hình và đổi nhãn; mọi nhãn mới ≤ 5 âm tiết, `deck_lint.py` không báo nhãn dài:

- mới: `instructor-time-bars-slide.svg` (`s02-05`, hàng trên); `extendable-hash-depths-slide.svg` (`s04-04`): bảng $g=2$ ngay sau nhân đôi, hai thùng $g_j=1$, "2 bit tra bảng", "1 bit chọn thùng", "bit tự do";
- `binary-search-rules-slide.svg` (`s02-05b`): mũi tên 40000 dừng ở khối 3; "vòng 1", "vòng 2" trước hai nhãn lo, hi;
- `scan-vs-binary-slide.svg` (`s02-06b`): vùng 0–329 tô rất nhạt;
- `overflow-binary-search-slide.svg` (`s02-07`): tên dưới đúng ô bản ghi, Mozart dưới ô 3 của khối 1;
- `bplus-instructor-slide.svg` (`s03-03`): "trỏ thẳng bản ghi";
- `bplus-find-range-slide.svg` (`s03-06`): nhãn (a) trên lá [Einstein, El Said];
- `bplus-katz-after-insert-slide.svg` (`s03-14`): "N = 15 < 16";
- `extendable-hash-final-slide.svg` (`s04-08b`): khung "trước Kim"; "mới tách: rỗng", "thử lại: Kim";
- `extendable-hash-proof-slide.svg` (`s04-09`): "tiền tố 1", "tiền tố 10", "tiền tố 11";
- `structure-choice-slide.svg` (`s06-03`): nhánh một khóa "≤ 2 khối rời", "cây: đệm 3 mức".

Giai đoạn 2, vòng 5 (Claude CLI; bản đóng băng v34, v35) chỉ đổi nhãn; mọi nhãn mới ≤ 5 âm tiết, đặt khác x với nhãn bên cạnh, `deck_lint.py` không báo nhãn dài; mạch 2 không đổi hình nào:

- `takes-lookup-lanes-slide.svg` (`s01-04b`): "4 + 0,1" trên mỗi nửa thanh 8,2 ms; ngoặc "chỉ mục", "dữ liệu" cùng một hàng; "1 định vị", "2 định vị" dưới tên làn; chú giải một hàng;
- `bplus-instructor-slide.svg` (`s03-03`): "như chỉ mục dày" dưới "một mục mỗi khóa";
- `bplus-find-range-slide.svg` (`s03-06`): "[lb, ub] = [El Said, Kim]" góc trên trái; cạnh xuống lá [Gold, Katz, Kim] làm mờ; (b) "hết lá, sang kế", (c) "> Kim: dừng";
- `bplus-insert-adams-slide.svg` (`s03-09`): ô Adams nét đứt bên trái lá đầu, mũi tên nét đứt;
- `bplus-katz-after-insert-slide.svg` (`s03-14`): "+ Verdi (32222): 3 khóa";
- `static-hash-id-slide.svg` (`s04-01`): "chưa thấy: đọc tiếp" thay "đọc cả chuỗi";
- `extendable-hash-depths-slide.svg` (`s04-04`): "sau nhân đôi, trước Einstein";
- `kofq-count-merge-slide.svg` (`s05-10`): nền xám một nghĩa (ô được xuất); "xám: xuất 1, 2, 3"; "chỉ ở mới: chèn, 1";
- `structure-choice-slide.svg` (`s06-03`): "10 ms: ≤ 2 khối"; "không phân cụm: $m$ ≤ 6", "phân cụm: b ≤ 1" (v36; v35 ghi "phân cụm: bỏ ≥ 164 khối", sai; vòng 6 bỏ số, xem dưới); "hòa vốn: quét 44 ms".

Hình của ghi chú không dùng trên deck: `chapter-structure.svg`, `dense-sparse-index.svg`, `bplus-nonexample.svg`, `bitmap-ops.svg` (13 hàng, quá 7 phần tử), `structure-costs.svg`. SVG của bài cũ: mục 15.

Vòng 3 đổi thêm hình ở `s02-07`, `s03-01`, `s03-03`, `s03-06`, `s03-10`, `s03-11`, `s03-12`, `s04-01`, `s04-03`, `s04-05`, `s04-06`, `s04-08`, `s05-07` (hàng 17, 27, 28, 30, 32, 46, 47, 51, 52, 56, 57, 60, 61, 65, 66, 72); mô tả đủ nằm ở mục "Hình" của từng trang trong mục 6, là bản dựng chuẩn khi bảng này tóm tắt ngắn hơn.

Mạch có hình (NT29, `STRANDFIG`), sau giai đoạn 2: mạch 1 (`s01-04b`, trang tình huống theo NT-DSFA-13(b)), 2 (`s02-03`, `s02-04`, `s02-05b`, `s02-06b`, `s02-07`), 3 (10 trang, thêm `s03-01b`, `s03-04b`, `s03-14`), 4 (8 trang, thêm `s04-08b`, `s04-09`), 5 (`s05-07`, `s05-10`), 6 (`s06-03`, `s06-03b`), 7 (5 trang, thêm `s07-02b`). Mạch 5 dùng bảng bit, mỗi bit một ô, cho các trang bitmap (NT30 cho cấu trúc).

Trang có hình trên mức nhắm 20 (G36, sửa một phần; số của vòng 3, số mới ở mục 10): 18 trong 23 trang có hình ở 23–30 (trung vị 27); chữ còn lại là định nghĩa, câu hỏi hay nhãn bước mà hình không chở được. Phép che chữ của NT30 đã chạy trên mỗi trang: chữ trùng hình đã xóa (`s03-01`, `s03-12`, `s04-03`, `s06-03`).

## 6. Từng trang

Mỗi mục: chức năng và bước của câu hỏi mạch (NT29); mục tiêu phục vụ (NT34); loại nội dung (NT30); hình và chữ hình đã chở; công thức trung tâm (NT31, NT32); mặt trang dự kiến; số đếm dự kiến (NT17); nguồn; ghi chú diễn giả (ý chính); quyết định. Deck dựng mới; quyết định ghi theo vòng sửa thứ nhất: `thêm` (trang của bản đầu giữ nguyên ý), `sửa`, `tách` hay `gộp` (trang đổi trong vòng sửa), kèm lý do và mã cổng hay hàng phân loại. Mục tiêu đánh số như ghi chú: 1 chi phí quét và tìm nhị phân; 2 B+-Tree; 3 băm; 4 bitmap và danh sách đảo; 5 chọn cấu trúc.

### Mạch 1 — Mở đầu (`<section>` ngoài thứ nhất, `#/1`)

**Trạng thái (2026-12-22): hết sáu lượt (E4).** Ba chu kỳ (sáu lượt chấm Claude CLI) đã xong; lần sửa cuối theo `triage-gd2-v6-m13.md` ở bản v38, không chấm lại. M1 còn Ý đồ 8,5, Cân bằng 8,5; lý do và chỗ chặn ở mục 14, "Còn thiếu sau sáu lượt".

Khung NT11 giữ nguyên (tác giả và điều phối viên, 2026-12-20): bác các đề xuất Codex đổi khung mạch mở đầu (hàng 8, 9, 10, 13 của bảng phân loại); tác giả miễn cho mạch mở đầu ba tiêu chí "Hiểu trực quan thuật toán", "Trực quan hóa" (2026-12-20) và "Từ lý thuyết đến thuật toán" (2026-12-20, nhật ký yêu cầu hàng 48) trong điều kiện dừng của vòng Codex, vì khung NT11 không chứa thuật toán. Các sửa nhỏ đã nhận: vòng 1 hàng 3, 4, 6, 12, 16; cổng G28, G39; vòng 2 hàng 1, 5–8.

Giai đoạn 2 (2026-12-21): thêm `s01-04b` (trang tình huống theo P5 riêng của Bài 12, NT-DSFA-13(b)) giữa "Nội dung" và "Vấn đề trung tâm"; khung NT11 không đổi. Thứ tự: `s01-01`, `s01-02`, `s01-03`, `s01-04`, **`s01-04b`**, `s01-05` (6 trang, 9 phút).

#### `lec12-s01-01` — Bìa

- **Chức năng:** nêu tên bài và luận điểm (NT11). Mục tiêu: tất cả. Loại: tổng quan.
- **Mặt trang:** `h1` "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ"; phụ đề "Bài 12"; luận điểm một dòng (vòng 2 hàng 8): "Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng." (16 âm tiết ≤ 22, chỉ dùng từ đã có: chỉ mục (Định nghĩa 01.8), khối, bản ghi, bảng); dòng học phần và học kỳ; đơn vị theo khung. Không dòng nguồn (không dùng MMDS).
- **Số đếm:** bìa, không tính trung vị.
- **Ghi chú diễn giả:** Mỗi lần đọc một khối ở chỗ mới trên đĩa từ tốn khoảng 4,1 ms; bài dựng bốn cấu trúc (B+-Tree, chỉ mục băm, Bitmap Index, chỉ mục đảo), mỗi cấu trúc rẻ hơn quét cho một loại điều kiện và chỉ khi giả thiết riêng của nó đúng. Nguồn: ghi chú §Mở đầu.
- **Quyết định:** sửa — NT11, vòng 2 hàng 8.

#### `lec12-s01-02` — Tiên quyết và quy ước

- **Chức năng:** nhắc ba kết quả bài trước mà mạch 2–4 dùng ngay; ký hiệu kích thước tệp và cỡ của `takes`, nguồn của 44 ms ở `s01-05` (hàng 3). Mục tiêu: 1, 3. Loại: bảng.
- **Mặt trang (bản đóng băng v24):**
  - bảng: Kiến thức | Nhắc lại
    - Khối | truyền $\tA{t_T}$, định vị $\tB{t_S}$
    - Hàm băm | khóa $v$ vào thùng $h(v)$
    - Nhị phân, $s$ phần tử đã xếp | so giữa, bỏ nửa
    - tối đa $\lfloor\log_2 s\rfloor+1$ lần so
  - "**Ký hiệu:** $n_r$ bản ghi, $f_r$ bản ghi một khối, $b_r$ khối."
  - hiển thị (không đếm): $\begin{aligned} &\tA{t_T}=0{,}1\ \text{ms},\quad \tB{t_S}=4\ \text{ms}\\ &\texttt{takes}\colon\ \underbrace{10\,000}_{n_r}/\underbrace{25}_{f_r}=\underbrace{400}_{b_r}\\ &s=8\colon\ \underset{1}{8}\to\underset{2}{4}\to\underset{3}{2}\to\underset{4}{1},\quad \lfloor\log_28\rfloor+1=4\end{aligned}$
- **Số đếm:** 39 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** ghi chú §Kiến thức tiên quyết; Định nghĩa 12.2; Tình huống 12.1.
- **Ghi chú diễn giả:** khối, $t_T$, $t_S$ và hàm băm là kết quả của Bài 01; quan hệ, bản ghi, thuộc tính, khóa (Định nghĩa 12.1–12.2); $n_r$, $f_r$, $b_r$ là số bản ghi, số bản ghi mỗi khối, số khối của quan hệ $r$; khi các khối đầy, $b_r=\lceil n_r/f_r\rceil$ (Định nghĩa 12.2); bảng đăng ký học có $\lceil10\,000/25\rceil=400$ khối; đĩa từ, khối 4 KB (Định nghĩa 01.4, Nhận xét 01.6); băm đều $N_k$ khóa vào $n_B$ thùng cho tải kỳ vọng $N_k/n_B$ (CTDL); tìm nhị phân chỉ đúng trên dãy đã xếp; đống nhị phân (Thuật toán 10.14), phép toán trên từ máy (Định nghĩa 08.3), bất biến vòng lặp (Mệnh đề 05.19) được nhắc tại trang dùng chúng. Câu hỏi ôn nhanh của ghi chú: $\lfloor\log_2 400\rfloor+1=9$.
- **Quyết định:** sửa — NT11; vòng 2 hàng 5, 6; vòng 3 hàng 5, 6, 9 (bố cục). Giai đoạn 2, vòng 1: mặt trang theo v24 (dòng $s=8$ trong khối hiển thị, đợt A).

#### `lec12-s01-03` — Mục tiêu học tập

- **Chức năng:** năm mục tiêu của ghi chú, mỗi dòng ≤ 12 âm tiết (NT11, E11). Giữ cách hiểu của NT11 ("đủ động từ" của ghi chú); câu chữ theo G28 và hàng 6. Mục tiêu: tất cả. Loại: danh sách đánh số.
- **Mặt trang:**
  1. "Tính thời gian quét, tìm nhị phân theo lần truyền, định vị" (12)
  2. "Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao" (12)
  3. "Tra cứu, chèn trên băm tĩnh, mở rộng; chứng minh bất biến" (12)
  4. "Truy vấn bằng phép bitmap, trộn danh sách đảo; tính chi phí" (12; động từ "trộn" của ghi chú, vòng 2 hàng 7)
  5. "Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng" (12)
- **Số đếm:** 60 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** điều kiện và cách làm của từng mục tiêu: (1) tách số lần truyền khối và số lần định vị; (2) đếm nút đọc của truy vấn điểm, truy vấn khoảng và phép chèn; (3) bất biến của bảng địa chỉ thùng; (4) truy vấn nhiều điều kiện, truy vấn từ khóa; (5) giả thiết làm lựa chọn hỏng.
- **Quyết định:** sửa — NT11, NT34 (bảng mục 7); vòng 2 hàng 7 (chỉ mục tiêu 4).

#### `lec12-s01-04` — Nội dung

- **Mặt trang:** `ol` có liên kết: 1. Mở đầu (`#/1`); 2. Mô hình chi phí I/O và phép chọn (`#/2`); 3. Chỉ mục có thứ tự và B+-Tree (`#/3`); 4. Chỉ mục băm (`#/4`); 5. Bitmap Index và chỉ mục đảo (`#/5`); 6. Tổng kết (`#/6`); 7. Bài tập trên lớp (`#/7`). "**Đọc trước:** Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7, §14.1–14.3, §14.5, §14.9, §24.5."
- **Mục tiêu:** tất cả. **Loại:** danh sách. **Số đếm:** 47 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** thứ tự mạch đi từ mô hình chi phí tới ba họ cấu trúc, rồi so chúng ở "Tổng kết"; ít nhất $k$ trong $q$ từ khóa (§4.3) làm ở bài tập trên lớp.
- **Quyết định:** thêm — NT11; tên mục trùng tên trang tiêu đề mạch. Không thêm cột câu hỏi hay hình (hàng 8 bị bác).

#### `lec12-s01-04b` — Tình huống: hệ đăng ký môn học

- **Chức năng:** trang bổ sung theo P5 của Bài 12 (NT-DSFA-13(b), giai đoạn 2): đặt bài toán trước con số; cho thấy một lần đọc khối tách thành định vị và truyền, và cách đọc 2 khối rời đạt mốc 10 ms mỗi lượt (vòng 3, Q1: bỏ làn 60 khối liền, Tình huống 12.1 chỉ có truy vấn điểm). Mục tiêu: 1 (và đặt vấn đề cho 5). Loại: tình huống, so sánh, hình.
- **Thao tác của sinh viên:** đọc hai làn thời gian, đối chiếu độ dài mỗi đoạn với $t_S=4$ ms và $t_T=0{,}1$ ms, nhận ra làn nào vượt vạch 10 ms.
- **Đối tượng trung tâm:** một lượt truy vấn trên bảng đăng ký học `takes`, 400 khối liền nhau.
- **Dữ kiện, ký hiệu kế thừa:** $t_T$, $t_S$, $b_r=400$ của `s01-02` (màu `term-a`, `term-b`, NT26); 100 truy vấn mỗi giây của Tình huống 12.1.
- **Kiến thức đầu vào:** khối, lần đọc đĩa (Bài 01).
- **Sản phẩm học tập:** hai con số 44 ms, 8,2 ms và lý do làn quét vượt mốc 10 ms.
- **Bằng chứng:** hộp `s01-05` dùng lại làn 2 khối rời làm điều kiện của câu hỏi trung tâm; `s02-03` tách 44 ms thành 4 + 40; `s06-03b` trả lời bằng $410\,k\le1\,000\iff k\le2$.
- **Tiêu đề:** cụm danh từ (NT16).
- **Hình:** `takes-lookup-lanes-slide.svg` (mục 5; bản v30): dải đĩa 400 khối và hộp bộ nhớ; trục 0–50 ms, vạch nét đứt 10 ms "10 ms mỗi lượt"; hai làn "quét: xấu nhất" (44 ms, viền đỏ) và "2 khối rời" (8,2 ms, xanh; hai đoạn định vị ghi "chỉ mục", "dữ liệu"; bên phải "mức trên trong bộ nhớ"); đoạn định vị `term-b` ghi "dời đầu đọc", đoạn truyền `term-a` ghi "đĩa sang bộ nhớ", kèm nhãn "định vị 4 ms", "truyền 0,1 ms", nên mặt trang không nhắc lại hai đơn giá. Làn "60 khối liền" và nhãn "một khoảng mã" bỏ ở vòng 3 (Q1).
- **Mặt trang (bản đóng băng v30):**
  - "`takes`: 400 khối liền nhau."
  - "100 truy vấn nối tiếp mỗi giây; mỗi truy vấn tìm một bản ghi theo khóa chính."
  - "Chỉ tính thời gian đọc đĩa."
  - hiển thị (không đếm): $\begin{aligned}1\,000/100&=10\ \text{ms}\\ 100\,(\tB{4}+400\cdot\tA{0{,}1})&=4\,400\ \text{ms}>1\,000\ \text{ms}\\ 2\,(\tB{4}+\tA{0{,}1})&=8{,}2\ \text{ms}\le10\ \text{ms}\end{aligned}$
  - hình `takes-lookup-lanes-slide.svg`
- **Số đếm:** 28 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §1.2 (Định nghĩa 12.3, Ví dụ 12.3), Tình huống 12.1.
- **Ghi chú diễn giả (v30, ý chính):** Tình huống 12.1: giờ cao điểm, `takes` trên đĩa từ; $t_S=4$ ms gồm dịch đầu đọc và độ trễ quay, $t_T=0{,}1$ ms mỗi khối. Một lượt quét 1 lần định vị và 400 lần truyền, $4+40=44$ ms; 100 lượt $4\,400$ ms, vượt 1 000 ms. Làn dưới: hai khối ở hai vị trí bất kỳ, $2\cdot4{,}1=8{,}2$ ms; đó là một lá chỉ mục và một khối dữ liệu (mạch 6). Giả thiết: các lượt chạy nối tiếp, chỉ tính thời gian đĩa, bộ đệm rỗng (Nhận xét 12.4), trừ làn dưới: ba mức trên của chỉ mục nằm trong bộ đệm.
- **Số liệu tính lại:** $4+400\cdot0{,}1=44$; $2(4+0{,}1)=8{,}2$; $100\cdot44=4\,400>1\,000$.
- **Quyết định:** thêm — NT-DSFA-13(b) (P5 của Bài 12, điều phối viên 2026-12-21 theo E1); Codex mạch 1 vòng 6 (Mạch dẫn dắt 6,5, Cân bằng 7,0: bài toán trước con số, hình định vị và truyền, một lượt đọc hai khối 8,2 ms, ngưỡng 2 khối rời hay 60 khối liền nhau). Khung NT11 giữ nguyên: trang nằm giữa "Nội dung" và "Vấn đề trung tâm". Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 1 (tách hai `<p>`, nêu "nối tiếp", "khóa chính"; hiển thị $1\,000/100$, $100\cdot44=4\,400>1\,000$, $8{,}2\le10$), hàng 2 (hai đoạn của làn "2 khối rời" ghi "chỉ mục", "dữ liệu"); dòng 60 khối liền chỉ còn trên hình. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 2 (nhãn "quét: xấu nhất"), hàng 3 (nhãn "một khoảng mã" cuối làn 60 khối liền), hàng 4 (nhãn "mức trên: bộ đệm" dưới làn 2 khối rời, theo Nhận xét 12.18). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` Q1 (a), điều phối viên nhận: bỏ làn "60 khối liền" và nhãn "một khoảng mã" (Tình huống 12.1 chỉ có truy vấn điểm, NT3; làn do kế hoạch cấu trúc thêm), hình còn hai làn; Q2, điều phối viên nhận: "Chỉ tính thời gian đọc đĩa." (ghi chú dòng 139); mạch 1 Ý đồ (2) (nhãn "mức trên trong bộ nhớ" thay "mức trên: bộ đệm"), Liên kết (1) (nhãn "dời đầu đọc", "đĩa sang bộ nhớ" cạnh chú giải định vị, truyền); ghi chú diễn giả sửa theo rà v29 ("làn dưới" thay "làn giữa"). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y2 (ngoặc trên hai nửa thanh 8,2 ms ghi "4 + 0,1", "chỉ mục", "dữ liệu" chuyển lên ngoặc; "1 định vị", "2 định vị" dưới tên làn; chú giải một hàng); rà chính xác v34, nhẹ (hai nhãn ngoặc cùng một hàng, không đọc liền với "1 định vị"). Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m13` Y2 ("1 định vị", "2 định vị" nâng sát thanh, không đọc thành nhãn trục).

#### `lec12-s01-05` — Vấn đề trung tâm

- **Chức năng:** câu hỏi trung tâm của ghi chú, một hộp (NT11, NT-DSFA-5); giới hạn tài nguyên ghi bằng ngưỡng đọc của mỗi lượt, lấy từ trang tình huống `s01-04b`. Mục tiêu: 5. Loại: hộp câu hỏi.
- **Mặt trang (bản đóng băng v38):**
  - `div.box`:
    - hiển thị (không đếm): $2\,(\tB{4}+\tA{0{,}1})=8{,}2\le10<12{,}3=3\,(\tB{4}+\tA{0{,}1})$
    - "Mỗi truy vấn không quá 10 ms là đủ: tối đa 2 khối rời."
    - hiển thị (không đếm): $(\lfloor\log_2\underbrace{400}_{b_r}\rfloor+1)\,(\tB{4}+\tA{0{,}1})\ \overset{?}{\le}\ 10$
    - "**Câu hỏi:** tìm nhị phân hay cấu trúc nào chỉ ra được các khối đó?"
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** ghi chú §Mở đầu (câu hỏi trung tâm), Tình huống 12.1.
- **Ghi chú diễn giả (v30, ý chính):** một giây cho 100 truy vấn là trung bình 10 ms thời gian đĩa mỗi truy vấn, không phải độ trễ của từng truy vấn. Dòng công thức cho ngưỡng: thêm khối rời thứ ba thì vượt 10 ms. Đây là điều kiện đủ, không phải điều kiện cần: 60 lượt 2 khối và 40 lượt 3 khối chỉ tốn $60\cdot8{,}2+40\cdot12{,}3=984$ ms. Trả lời theo mạch: quét 44 ms, tìm nhị phân tối đa 36,9 ms (mạch 2); B+-Tree 20,5 ms, còn 8,2 ms khi bộ đệm giữ ba mức trên (mạch 3); băm 1 khối khi thùng không tràn (mạch 4); bitmap và danh sách đảo cho điều kiện kết hợp (mạch 5).
- **Số liệu tính lại:** $1\,000/100=10$; $2\cdot4{,}1=8{,}2\le10$; $3\cdot4{,}1=12{,}3>10$.
- **Quyết định:** sửa — NT11 (một hộp "Câu hỏi:"), NT-DSFA-5; giai đoạn 2 (kế hoạch mục 1.3): bài toán và con số sang `s01-04b`, hộp nêu ngưỡng 2 khối rời hay 60 khối liền nhau (Codex mạch 1 vòng 6). Bản trước (vòng 3, A1) ghi "tra theo khóa chính" và $100\cdot44$; bản này theo ghi chú: "tìm bản ghi thỏa điều kiện". Giai đoạn 2, vòng 1: rà v19 (trả lại "là đủ", điều kiện đủ), `triage-gd2-v1-m123` hàng 3 (hộp nêu ngưỡng bằng hai dòng $\le10<$, câu hỏi "cấu trúc nào chỉ ra các khối đó?"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 1 (hai dòng $\le10<$ đứng trước câu kết luận trong hộp). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` Q1 (a): bỏ dòng $\tB{4}+60\cdot\tA{0{,}1}=10\le10<10{,}1$ và vế "hay 60 khối liền"; hộp còn ngưỡng "tối đa 2 khối rời"; ghi chú diễn giả còn một ngưỡng. Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 1 Dẫn dắt (a) (câu hỏi gọi tên tìm nhị phân, kiến thức tiên quyết ở `s01-02`, mạch 2 trả lời; 24 → 29). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y1, phần dòng hiển thị $(\lfloor\log_2400\rfloor+1)\,(\tB{4}+\tA{0{,}1})\ \overset{?}{\le}\ 10$ (kiến thức tiên quyết, ghi chú dòng 30, 37, 42; đáp ở `s02-06`: $9\cdot4{,}1=36{,}9>10$); điều phối viên giữ câu hỏi trung tâm (NT11), bác phần đổi câu hỏi; rà chính xác v34, nhẹ (ghi chú diễn giả nói dòng thứ hai); 29 → 29. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m13` Y1 (câu "Mỗi truy vấn không quá 10 ms là đủ: tối đa 2 khối rời." lên ngay sau dòng $8{,}2\le10<12{,}3$; dòng "≤?" viết $\log_2\underbrace{400}_{b_r}$, cùng ký hiệu `s01-02`; câu hỏi giữ, NT11); 29 → 29.

### Mạch 2 — Mô hình chi phí I/O và phép chọn (`#/2`, `lec-12-topic-02` … `-04`)

Thứ tự sau giai đoạn 2 (2026-12-21): `s02-00`, `s02-03`, `s02-04`, `s02-05`, **`s02-05b`**, `s02-06`, **`s02-06b`**, `s02-07` (8 trang, 16 phút). Câu hỏi của mạch được trả lời bằng số trên `s02-06b` và ở dòng "Kết luận:" của `s02-07` (NT13).

**Trạng thái (2026-12-22): đạt, đóng băng.** Vòng 5 của giai đoạn 2 (Claude CLI, `nhan-xet-claude-mach2-2026-12-22-gd2-vong5.md`, bản `0df0fbf`) chấm mọi tiêu chí ≥ 9 (Ý đồ 9, Hiểu 9, Dẫn dắt 9, Trực quan 9, Liên kết 9,5, Cân bằng 9, Từ LT 9); `codex_review.py` in `STOP: passed`. Từ đó không đề xuất nào được đổi trang `s02-*`; v33, v34, v35 giữ nguyên tám trang của mạch (bản rà chính xác v34 so từng byte). Mặt trang dưới đây là bản đã đạt.

Câu hỏi của mạch: tìm một bản ghi theo mã trên tệp xếp theo mã tốn bao nhiêu ms khi quét và khi tìm nhị phân? Câu hỏi có trên `s02-03` (NT13, G17). Ví dụ của mạch: tìm mã 76766 trên bốn khối của bảng giảng viên (Ví dụ 12.4), trải trên `s02-04` (dữ kiện trong hình, câu hỏi) và `s02-05` (vết và thời gian). Tình huống mở mạch nằm ở `s01-05`, ký hiệu $n_r$, $f_r$, $b_r$ ở `s01-02`. Không thêm trang "giữ khối nào" (hàng 26 bị bác).

#### `lec12-s02-00` — 2. Mô hình chi phí I/O và phép chọn (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang (bản đóng băng v27):** "2." + "Mô hình chi phí I/O và phép chọn"; dòng dẫn: "Tìm nhị phân có thể đọc ít khối hơn quét mà vẫn chậm hơn, vì mỗi khối đọc riêng tốn một lần định vị." (24 ≤ 25, `LEAD25`); từ khóa: "bảng giảng viên · lần truyền khối · lần định vị · quét tuyến tính · tìm nhị phân".
- **Ghi chú diễn giả (40–100):** kế thừa $t_T$, $t_S$ của Bài 01; mạch đếm hai đại lượng đó cho quét và tìm nhị phân trên tệp xếp theo mã; trao cho mạch 3 con số 9 lần định vị của tìm nhị phân trên bảng đăng ký học.
- **Quyết định:** thêm — NT12. Giai đoạn 2, vòng 1: mặt trang theo v24 (dòng dẫn nêu tìm nhị phân đọc ít khối hơn mà vẫn chậm hơn, đợt A). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 15 (`&nbsp;` trong từng cụm từ khóa).

#### `lec12-s02-03` — Một lần định vị tốn bằng 40 lần truyền

- **Chức năng:** câu hỏi của mạch (NT13); công thức trung tâm của mạch; vì sao liền nhau và rải rác khác nhau. Mục tiêu: 1. Loại: so sánh, hình.
- **Tiêu đề:** câu khẳng định 9 âm tiết (NT16, tác giả E1 = B; G17, hàng 18); tiêu đề chở cách đọc "Trực quan." của NT31 (đơn vị: một lần định vị bằng 40 lần truyền), nên trang không có dòng "Trực quan." riêng.
- **Hình:** `io-seq-random-slide.svg` (mục 5, vẽ lại theo vòng 1 hàng 19, vòng 2 hàng 28): hai hàng vị trí khối "liền nhau" (nhãn "1 lần định vị") và "rải rác" (nhãn "400 lần định vị") với mũi tên định vị, hai thanh thời gian cùng tỉ lệ, khung phóng "44 = 40 + 4" (cùng thứ tự truyền rồi định vị với công thức); chở câu so sánh 44 ms với 1 640 ms. Ghi chú diễn giả quy đổi một lần định vị bằng 40 lần truyền (vòng 3 hàng 21).
- **Mặt trang (bản đóng băng v27):**
  - "**Câu hỏi:** tìm một mã, quét hay tìm nhị phân nhanh hơn?"
  - "Thời gian I/O khi truyền $b$ khối, định vị $S$ lần:"
  - hiển thị (không đếm): $\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$
  - chú giải công thức (không đếm): "(1) truyền khối · (2) định vị"
  - hiển thị (không đếm): $\begin{aligned}400{\cdot}\tA{0{,}1}+1{\cdot}\tB{4}&=44\ \text{ms}\\ 400{\cdot}\tA{0{,}1}+400{\cdot}\tB{4}&=1\,640\ \text{ms}\end{aligned}$
  - hình `io-seq-random-slide.svg`
  - hiển thị (không đếm): $\tA{t_T}=0{,}1\ \text{ms},\quad \tB{t_S}=4\ \text{ms},\quad \tB{4}/\tA{0{,}1}=40$
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Định nghĩa 12.3, Ví dụ 12.3, Hình io-seq-random.
- **Ghi chú diễn giả:** $t_S$ gồm thời gian dịch đầu đọc và độ trễ quay, nên $S$ đếm mọi lần nhảy tới vị trí mới; mô hình bỏ thời gian bộ xử lý; 400 khối liền nhau một lần định vị, rải rác 400 lần, chậm khoảng 37 lần; bộ đệm (Nhận xét 12.4) giữ khối đã đọc, mọi phép đếm giả sử bộ đệm rỗng.
- **Quyết định:** thêm — NT31 (công thức trung tâm, chú giải đầy đủ, mục 4), NT30 (so sánh bằng hình), NT13. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 16 (nhãn "mỗi lần nhảy: định vị"), hàng 23 (nhãn "phóng to"); sửa ngoài yêu cầu ở v22 (rà v22: đúng); `formula_overflow.py` sạch từ v22. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 8 (nhãn hàng "đọc liền", "đọc riêng từng khối" thay "liền nhau", "rải rác"; tên Ví dụ 12.3 của ghi chú giữ ở ghi chú diễn giả). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` Q3, điều phối viên nhận (đảo bác ở `triage-gd2-v2-m123` hàng 16): trên hai thanh và khung phóng, đoạn định vị vẽ trước đoạn truyền ("44 = 4 + 40"); công thức giữ thứ tự $b\,t_T+S\,t_S$.

#### `lec12-s02-04` — Ví dụ: tìm mã 76766, câu hỏi

- **Chức năng:** định nghĩa phép chọn (vòng 1 hàng 20; vòng 2 hàng 18); dữ kiện và câu hỏi dự đoán (NT33), bước đầu của ví dụ của mạch. Mục tiêu: 1. Loại: quá trình, hình.
- **Hình:** `instructor-blocks-search-slide.svg`; nhãn "bảng giảng viên, 4 khối", "xếp theo mã", "Tìm ID = 76766" (vòng 1 hàng 16, 21); bản ghi 76766 viền đậm (vòng 2 hàng 11); hai đường đọc, đường tìm nhị phân đánh số vòng 1–3, giữa hai mũi tên định vị một nhãn "so sánh" (vòng 2 hàng 14, chỉ khi hình còn ≤ 7 phần tử có nhãn); không ghi thời gian (NT33).
- **Mặt trang (bản đóng băng v27):**
  - "Phép chọn (selection) lấy mọi bản ghi thỏa điều kiện; khóa chính $\texttt{ID}=76766$."
  - "**Câu hỏi:** cách nào đọc xong trước?"
  - danh sách đánh số: "tìm nhị phân"; "quét tuyến tính (linear scan)"; "như nhau"
  - hình `instructor-blocks-search-slide.svg`
- **Phương án và hiểu nhầm (vòng 2 hàng 29):** (1) chỉ đếm số khối (3 so với 4), bỏ qua lần định vị; (2) đúng; (3) không phân biệt lần định vị với lần truyền; ngay cả khi coi hai đơn giá bằng nhau, quét tốn $1+4=5$ đơn vị, tìm nhị phân $3+3=6$, nên không như nhau.
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.1, 12.2, 12.4; §1 (đoạn nêu phép chọn, trước Ví dụ 12.4).
- **Tổ chức (chỉ ở storyboard, NT33, VP5):** sinh viên chọn một phương án trong khoảng một phút rồi mới chuyển trang.
- **Ghi chú diễn giả:** bảng giảng viên có 12 bản ghi (mã, tên, khoa, lương), $f_r=3$, $b_r=4$; tên, khoa, lương dùng lại ở mạch 3, 4, 5; đếm số lần định vị trên mỗi đường của hình: đường quét một mũi tên định vị, đường tìm nhị phân ba mũi tên; công thức của trang trước cho thời gian.
- **Quyết định:** sửa — NT33; vòng 2 hàng 11, 14, 18, 29. Bảng mã theo khối của `s02-02` cũ trùng nội dung hình, nên bỏ trang đó (NT30) và chuyển dòng ký hiệu lên `s01-02`. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 22 (nhãn "ID duy nhất"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 13 (ba mũi tên định vị của tìm nhị phân chĩa xuống như của quét).

#### `lec12-s02-05` — Ví dụ: tìm mã 76766, lời giải

- **Chức năng:** vết tìm nhị phân và thời gian hai cách; giả thiết của mô hình cho ba khối kề nhau (vòng 1 hàng 22; vòng 2 hàng 13); trả lời câu hỏi của mạch trên bốn khối. Mục tiêu: 1. Loại: quá trình, bảng vết.
- **Mặt trang (bản đóng băng v32):**
  - "**Lời giải:** quét xong trước; khối kế chỉ biết sau khi so, nên mỗi lần đọc định vị lại."
  - bảng: Vòng | Trước khi đọc | Đọc riêng | Mã trong khối | So sánh
    - 1 | 1234 | 2 | 22222, 32343, 33456 | $76766>33456\Rightarrow\{3,4\}$
    - 2 | 1234 | 3 | 45565, 58583, 76543 | $76766>76543\Rightarrow\{4\}$
    - 3 | 1234 | 4 | 76766, 83821, 98345 | $76766=76766$
  - hiển thị (không đếm): $\begin{aligned}&\tA{b\,t_T}+\tB{S\,t_S}\\ b=4,\,S=1\colon&\ \tA{0{,}4}+\tB{4}=4{,}4\\ b=3,\,S=3\colon&\ \tA{0{,}3}+\tB{12}=12{,}3\\ 12{,}3-4{,}4&=\tB{8}-\tA{0{,}1}\\ &=7{,}9\ \text{ms}\end{aligned}$
  - hình `instructor-time-bars-slide.svg`
- **Hình (giai đoạn 2, vòng 4):** `instructor-time-bars-slide.svg` (mục 5): hai thanh cùng tỉ lệ 0–12 ms; "quét": đoạn định vị 4 ms (`term-b`) rồi bốn lát truyền 0,1 ms (`term-a`), "4,4 ms"; "nhị phân": ba cặp định vị rồi truyền, ba đoạn định vị ghi "khối 2", "khối 3", "khối 4", "12,3 ms"; vạch đứt ở 4,4 ms; ngoặc phần chênh "+2 định vị", "−1 truyền". Cùng ngôn ngữ hình với `s02-03`; mọi nhãn ≤ 5 âm tiết.
- **Màu (NT32):** công thức và ba dòng thay số trong cùng khối hiển thị (hai biểu diễn).
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.4, Thuật toán 12.5, 12.6.
- **Ghi chú diễn giả:** mỗi vòng đọc khối giữa $\lfloor(lo+hi)/2\rfloor$ của đoạn khối còn xét, so $v$ với khóa nhỏ nhất và lớn nhất của khối; bất biến: nếu mã tồn tại, nó vẫn nằm trong phần được giữ lại (A2); quét dừng sau khối 4 vì `ID` là khóa; ba khối 2, 3, 4 kề nhau nhưng mỗi vòng xen một phép so sánh trong bộ nhớ, nên mô hình tính mỗi vòng một lần đọc ngẫu nhiên; tìm nhị phân bớt 1 lần truyền nhưng thêm 2 lần định vị, chậm gần gấp ba; quy đổi theo lần truyền: bớt 1 lần truyền, thêm $2\cdot40=80$ lần truyền, $1<2\cdot40$ (vòng 3 hàng 21); khối được giữ khi mã nằm giữa khóa nhỏ nhất và lớn nhất của nó, loại nửa trái khi mã lớn hơn khóa lớn nhất (vòng 3 hàng 12).
- **Quyết định:** sửa — NT23 (mỗi vòng một hàng, công thức rồi số); vòng 2 hàng 13, 15, 23; vòng 3 hàng 11, 12 (ghi chú diễn giả), 21, 25 (dựng: khối cùng vị trí và cùng hình dạng đường đọc qua `s02-04` … `s02-06`). Câu bất biến trên mặt trang: bác (mục 14 điểm 4, A2); câu ở ghi chú diễn giả. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 16 (cột "Đọc riêng"), hàng 17 (cột "Trước khi đọc", bỏ `ix-cut`). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 2 hàng 1, Q1 điều phối viên nhận (đảo v1 hàng 26, v2 hàng 16): hình mới `instructor-time-bars-slide.svg`, hai thanh cùng tỉ lệ, định vị trước truyền, ba đoạn định vị "khối 2", "khối 3", "khối 4", ngoặc "+2 định vị", "−1 truyền"; nhãn không đếm, trang giữ 30 và thành trang có hình (trần 30); khối `aligned` tách dòng cuối "= 7,9 ms".

#### `lec12-s02-05b` — Thuật toán: tìm nhị phân trên khối

- **Chức năng:** tổng quát hóa vết của `s02-05` thành quy tắc một vòng (Thuật toán 12.6): đủ bốn trường hợp khi so $v$ với khóa đầu và khóa cuối của khối giữa. Mục tiêu: 1. Loại: thuật toán, quyết định, hình.
- **Thao tác của sinh viên:** với mỗi mã 12121, 32343, 76766, 32222, đặt mã lên trục so với $\underline K$, $\overline K$ của khối 2 và chọn: sang trái, sang phải, có hay không có.
- **Đối tượng trung tâm:** khối 2 của bảng giảng viên [22222, 32343, 33456], khối giữa của vòng 1.
- **Dữ kiện, ký hiệu kế thừa:** bốn khối của `s02-04`; $mid=\lfloor(1+4)/2\rfloor=2$ của vòng 1 trên `s02-05`; $lo$, $hi$.
- **Kiến thức đầu vào:** tìm nhị phân trên dãy đã xếp (`s01-02`); vết tìm 76766.
- **Sản phẩm học tập:** quy tắc ba nhánh của một vòng và trường hợp "trong khoảng mà không có".
- **Bằng chứng:** sinh viên nhận ra 32222 ở `s02-07` là bản ghi của hàng "không có"; dùng quy tắc này ở `s02-06` khi đếm số vòng.
- **Tiêu đề:** tiền tố "Thuật toán:" (NT-DSFA-2).
- **Hình:** `binary-search-rules-slide.svg` (mục 5): khối 2 với $\underline K$, $\overline K$; bốn mã trên trục số, nhãn "sang trái", "sang phải", "có", "không có"; hai mã trong khoảng khác màu với hai mã ngoài khoảng.
- **Mặt trang (bản đóng băng v27):**
  - "**Đầu vào:** $b_r$ khối xếp theo mã, mã $v$."
  - "**Đầu ra:** bản ghi mã $v$ hoặc không có."
  - "Đọc khối giữa; $v$ trong $[\underline K,\overline K]$ thì tìm trong khối rồi dừng."
  - hiển thị (không đếm): $\begin{aligned}&lo=1,\ hi=b_r\\ lo\le hi\colon\ &mid=\lfloor(lo+hi)/2\rfloor\\ v<\underline K\colon\ &hi\leftarrow mid-1\\ v>\overline K\colon\ &lo\leftarrow mid+1\end{aligned}$
  - hình `binary-search-rules-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §1.3 (Thuật toán 12.6, Mệnh đề 12.7, Nhận xét 12.8).
- **Ghi chú diễn giả:** khởi tạo $lo=1$, $hi=b_r$; mỗi vòng đọc khối $mid$, so $v$ với khóa nhỏ nhất $\underline K$ và lớn nhất $\overline K$ của khối; nằm giữa hai khóa thì tìm trong khối và kết thúc. Bất biến: nếu $v$ có trong tệp thì nằm ở các khối $lo..hi$. 32222 nằm trong khoảng của khối 2 mà không có trong khối, nên thuật toán báo không có; Nhận xét 12.8 dùng đúng mã này cho bản ghi Verdi ở khối tràn. Số lần đọc tối đa $\lfloor\log_2 b_r\rfloor+1$ (Mệnh đề 12.7).
- **Số liệu tính lại:** $12121<22222$; $76766>33456$; $22222\le32222\le33456$ và $32222$ không có trong khối 2; $32343$ ở ô giữa; $\lfloor(1+4)/2\rfloor=2$.
- **Quyết định:** thêm — NT-DSFA-2 (trang "Thuật toán:" cho tìm nhị phân trên khối), NT30; Codex mạch 2 vòng 6 (Từ lý thuyết đến thuật toán 7, Hiểu trực quan 7,5, Trực quan hóa 7: quy tắc so với khóa đầu, khóa cuối chỉ có trong ghi chú; đủ bốn trường hợp; 32222 gặp trước `s02-07`). NT23: bốn mã là bốn dòng kết quả của quy tắc trên cùng tệp, không phải ví dụ làm đủ thứ hai. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 14 (dòng $lo\le hi$ trong hiển thị; nhãn hình "lo > hi: không có"); rà v19 (nét đứt của 32222 không rơi vào ô 32343). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 9 (Q, điều phối viên nhận: mã thứ năm 40000 trên hình, nhãn "khối 3, rồi", "lo > hi: không có"; một dòng kết quả theo NT23; $33456<40000\Rightarrow lo=3$, $45565>40000\Rightarrow hi=2$). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` mạch 2 hàng 1 (khối 3 tách khỏi khối 4, ô đầu 45565; hai nhãn trên đường 40000 "> 33456: lo = 3", "< 45565: hi = 2"; giữ "lo > hi: không có"); dòng `lo > hi` trong khối công thức bác (NT26). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 2 hàng 3 (mũi tên 40000 dừng ở khối 3; nhãn "vòng 1", "vòng 2" trước hai nhãn lo, hi).

#### `lec12-s02-06` — Chi phí: quét và tìm nhị phân trên khối

- **Chức năng:** tổng quát hóa ví dụ thành Mệnh đề 12.7 (trường hợp xấu nhất, tra khóa chính), thay số cho `takes`, chỉ ra sự đảo chiều 4 khối / 400 khối (vòng 1 hàng 28; vòng 2 hàng 22; vòng 3 hàng 15, 18, 20). Mục tiêu: 1. Loại: bảng chi phí (NT-DSFA-3).
- **Công thức trung tâm:** dạng (d); mục 4.
- **Mặt trang (bản đóng băng v32):**
  - "**Mô hình:** trường hợp xấu nhất; $b_r$ khối liền nhau, xếp theo khóa chính."
  - "**Trực quan.** Khối còn xét trước mỗi lần đọc:"
  - hiển thị (không đếm): $\begin{gathered}\underset{1}{400}\to\underset{2}{200}\to\underset{3}{100}\to\underset{4}{50}\to\underset{5}{25}\to\underset{6}{12}\to\underset{7}{6}\to\underset{8}{3}\to\underset{9}{\boxed{1}}\qquad \underset{1}{4}\to\underset{2}{2}\to\underset{3}{\boxed{1}}\\[-4pt] 2^8=256\le400<512=2^9,\quad \lfloor\log_2400\rfloor+1=8+1=9,\qquad \lfloor\log_24\rfloor+1=3\\[-4pt] b\to\lfloor b/2\rfloor\colon\ hi-mid=\lceil(b-1)/2\rceil=\lfloor b/2\rfloor,\quad \lfloor25/2\rfloor=12,\quad\lfloor3/2\rfloor=1\\[-2pt] b=4\colon\ \underbrace{\boxed{1}}_{mid-lo=1}\,\boxed{\mathbf{2}}\,\underbrace{\boxed{3}\,\boxed{4}}_{hi-mid=2=\lfloor4/2\rfloor}\end{gathered}$
  - bảng: Bước | Số lần | Mỗi lần | Đóng góp
    - quét: định vị | 1 | $\tB{t_S}$ | $\tB{t_S}$
    - quét: truyền | $b_r$ | $\tA{t_T}$ | $b_r\,\tA{t_T}$
    - nhị phân: đọc khối giữa | $\le\lfloor\log_2 b_r\rfloor+1$ | $\tA{t_T}+\tB{t_S}$ | $\le(\lfloor\log_2 b_r\rfloor+1)(\tA{t_T}+\tB{t_S})$
  - hiển thị (không đếm): $\texttt{takes},\ b_r=400\colon\ 400\cdot\tA{0{,}1}+\tB{4}=44\ \text{ms},\quad 9\cdot(\tA{0{,}1}+\tB{4})=36{,}9\ \text{ms}$
- **Màu (NT32):** $t_S$, $t_T$ trong ô bảng tô cùng màu với dòng thay số (G14).
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Mệnh đề 12.7, Ví dụ 12.5.
- **Ghi chú diễn giả:** tra theo khóa chính, bộ đệm rỗng; $\lfloor\log_2 400\rfloor+1=\lceil\log_2 401\rceil=9$ vì $256<401\le512$; sau mỗi vòng còn nhiều nhất $\lfloor s/2\rfloor$ khối, vòng 9 vẫn phải đọc khối cuối cùng; $36{,}9-44=-7{,}1$: 400 khối thì tìm nhị phân thêm 32 ms định vị, bớt $39{,}1$ ms truyền; quy đổi theo lần truyền: bớt 391 lần truyền, thêm $8\cdot40=320$, $391>8\cdot40$ (vòng 3 hàng 21); 4 khối thì thêm 8 ms định vị, bớt 0,1 ms truyền; tính đúng của tìm nhị phân theo bất biến đoạn khối còn xét (khởi tạo, duy trì, kết thúc).
- **Quyết định:** sửa — NT-DSFA-3, NT31; một dạng log trên mọi trang (G34); vòng 2 hàng 20, 22, 23, 24; vòng 3 hàng 15, 18, 20, 21, 25; giai đoạn 2: tách điểm đảo chiều sang `s02-06b` (Codex mạch 2 vòng 6, Mạch dẫn dắt). Số đếm giữ 40 (chữ trong bảng chi phí); khối hiển thị chuyển đi không đổi số đếm. Câu trực quan của hàng 18 viết "Mỗi vòng giữ nhiều nhất một nửa:" (9) thay cho "… nửa số khối:" (10), vì "khóa chính" của hàng 15 cần một chữ và trang ở trần 40; dãy số ngay sau câu chỉ rõ nửa của số khối. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 10 (Q, điều phối viên nhận: dòng $b\to\lfloor b/2\rfloor$ trong khối hiển thị, vì $hi-mid=\lceil(b-1)/2\rceil=\lfloor b/2\rfloor$). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` mạch 2 hàng 2 (dòng $b\to\lfloor b/2\rfloor$ thêm vế $hi-mid=\lceil(b-1)/2\rceil=\lfloor b/2\rfloor$; công thức hiển thị, không đếm). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 2 hàng 2 (dòng hàng bốn ô bằng KaTeX: $b=4$, $mid-lo=1$, ô 2 đậm, $hi-mid=2=\lfloor4/2\rfloor$; không dùng SVG để trang giữ là trang chữ 40).

#### `lec12-s02-06b` — Xấu nhất: tìm nhị phân nhanh hơn quét từ 330 khối

- **Chức năng:** điểm đảo chiều giữa quét và tìm nhị phân, tách khỏi `s02-06`; trả lời câu hỏi của mạch bằng số trên `takes` (NT13). Mục tiêu: 1. Loại: so sánh, hình.
- **Thao tác của sinh viên:** đọc hai đường trên hình, so tốc độ tăng (0,1 ms mỗi khối với 4,1 ms mỗi lần gấp đôi), tìm chỗ hai đường cắt nhau và kiểm bằng số tại 329, 330.
- **Đối tượng trung tâm:** hai hàm thời gian $4+0{,}1\,b_r$ và $4{,}1(\lfloor\log_2 b_r\rfloor+1)$.
- **Dữ kiện, ký hiệu kế thừa:** 4,4 ms và 12,3 ms của `s02-05`; 9 vòng và 36,9 ms của `s02-06`; 44 ms của `s01-04b`.
- **Kiến thức đầu vào:** bảng chi phí `s02-06`; hàm log và phần nguyên.
- **Sản phẩm học tập:** ngưỡng $b_r\ge330$ và cách lập luận từ tốc độ tăng của hai đường.
- **Bằng chứng:** câu tự kiểm 2 của ghi chú §1 (ngưỡng 330); câu 1 của "Câu hỏi tự kiểm tra" `s06-06`.
- **Tiêu đề:** câu khẳng định 11 âm tiết (NT16, E1 = B).
- **Hình:** `scan-vs-binary-slide.svg` (mục 5): đường thẳng "quét", bậc thang "nhị phân", điểm tại 4 và 400, vạch 330, vùng "nhị phân nhanh hơn".
- **Mặt trang (bản đóng băng v27):**
  - "Quét thêm $\tA{0{,}1}$ ms mỗi khối; tìm nhị phân thêm $4{,}1$ ms mỗi khi $b_r$ gấp đôi."
  - hiển thị (không đếm): $\begin{aligned}\texttt{takes},\ b_r=400\colon&\ \tB{4}+400\cdot\tA{0{,}1}=44>9\cdot4{,}1=36{,}9\ \text{ms}\\ 256\le b_r\le511\colon&\ 9\,(\tB{4}+\tA{0{,}1})=\tB{4}+\underbrace{\tB{8\cdot4}}_{\tB{320}\cdot0{,}1}+9\cdot\tA{0{,}1}=\tB{4}+329\cdot0{,}1\\ &\ \tB{4}+b_r\cdot\tA{0{,}1}>36{,}9\ \text{ms}\iff b_r\ge330\end{aligned}$
  - hình `scan-vs-binary-slide.svg`
  - "**Kết luận:** xấu nhất, tìm nhị phân nhanh hơn quét khi $b_r\ge330$."
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §1.3 (Mệnh đề 12.7, Ví dụ 12.5, câu tự kiểm 2 của §1).
- **Ghi chú diễn giả (v24, ý chính):** câu tự kiểm 2 ở §1.3: với $256\le b_r\le511$, tìm nhị phân đọc 9 khối, $9\cdot4{,}1=36{,}9$ ms; quét $4+0{,}1\,b_r$ vượt 36,9 ms khi $b_r\ge330$ ($4+33=37$; $4+32{,}9=36{,}9$ chỉ bằng). Với $b_r\ge512$ quét tốn ít nhất 55,2 ms, tìm nhị phân chỉ thêm 4,1 ms mỗi lần $b_r$ gấp đôi. Với $2^{k-1}\le b_r<2^k$, $k\le8$, quét không chậm hơn ($b_r=255$: 29,5 so với 32,8 ms). Trên `takes`, tìm nhị phân nhanh hơn $44-36{,}9=7{,}1$ ms: thêm 8 lần định vị (32 ms), bớt 391 lần truyền (39,1 ms). Dòng $b_r=4$ (4,4 và 12,3 ms) chỉ còn trên đồ thị.
- **Số liệu tính lại:** $4+0{,}1\cdot330=37>36{,}9$; $4+0{,}1\cdot329=36{,}9$ (bằng, chưa nhanh hơn); $2^8=256\le400<512$ nên 9 vòng; $44-36{,}9=7{,}1$; $b_r=255$: quét $29{,}5<8\cdot4{,}1=32{,}8$; $b_r=128$: $16{,}8<32{,}8$.
- **Quyết định:** thêm — NT30 (so sánh bằng hình), NT13; Codex mạch 2 vòng 6 (Trực quan hóa 7, Từ lý thuyết đến thuật toán 7, Mạch dẫn dắt 8,5: tách `s02-06` thành đếm vòng rồi điểm đảo chiều). Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 18 ("Kết luận: xấu nhất, …"; nhãn "512: 55,2 > 41"), hàng 19 (dòng $9(\tB4+\tA{0,1})=\tB4+\underbrace{\tB{8\cdot4}}_{320\cdot0{,}1}+9\tA{0,1}$); rà v22 (ngoặc dưới trả lại màu truyền); biên tập viên bỏ dòng $b_r=4$ (đồ thị đã có, tránh chạm chân trang; rà v23: không mất nội dung); tiêu đề "nhanh hơn" thay "thắng". Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 12 (tiêu đề "Xấu nhất: tìm nhị phân nhanh hơn quét từ 330 khối"; số trung bình bác, P1); hàng 14 (trục tới 1 024) biên tập viên bỏ qua (tùy chọn). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` mạch 2 hàng 4 (khung phóng $b_r$ từ 0 tới 16, bậc 4,1; 8,2; 12,3; 16,4, điểm quét 4,4; nhãn "quét nhanh hơn" trước 330); biên tập viên nới SVG rộng 1 800 để nhãn ≥ 16 px. Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 2 hàng 5 (vùng 0–329 tô rất nhạt dưới "quét nhanh hơn").

#### `lec12-s02-07` — Hai giới hạn của tìm nhị phân trên khối

- **Chức năng:** trang cuối của mạch: hai giới hạn tạo nhu cầu của mạch 3, dòng "Kết luận:" trả lời câu hỏi của mạch trên `takes` và nối sang chỉ mục (NT13). Mục tiêu: 1. Loại: danh sách, hình.
- **Hình:** `overflow-binary-search-slide.svg` (mục 5, giữ): bốn khối, tên bốn bản ghi không theo thứ tự chữ cái; khối tràn cuối tệp chứa 32222 "vẫn tồn tại"; khối 2 phóng to, "khối 2 đầy", 32222 nét đứt "lẽ ra ở đây"; đường tìm 32222 dừng ở khối 2 "không có".
- **Mặt trang (bản đóng băng v32):**
  - hiển thị (không đếm): $\begin{gathered}\tB{4}+400\cdot\tA{0{,}1}=44\ \text{ms}>10\ \text{ms}\\ 9\,(\tB{4}+\tA{0{,}1})=36{,}9\ \text{ms}>10\ \text{ms}\end{gathered}$
  - hiển thị (không đếm): $\begin{aligned}&100\cdot\underbrace{9}_{\lfloor\log_2400\rfloor+1}\cdot\,4{,}1\\ &=3\,690\ \text{ms}>1\,000\ \text{ms}\end{aligned}$
  - "**Kết luận:** xấu nhất, cả hai vượt 10 ms; cần biết trước khối chứa mã."
  - danh sách: "Tệp không xếp theo tên: loại nhầm nửa."; "Khối tràn (overflow block) bị sót."
  - hình `overflow-binary-search-slide.svg`
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.5, Nhận xét 12.8.
- **Ghi chú diễn giả:** 3 690 ms là trường hợp xấu nhất và vẫn vượt một giây; tìm theo tên trên tệp xếp theo mã không biết bỏ nửa nào: Crick ở khối 4 nhưng đứng trước Einstein (khối 2) theo chữ cái, nên phải đọc mọi khối; bản ghi (32222, Verdi, Music, 48 000) thuộc khoảng mã của khối 2 nhưng khối 2 đầy, nên vào khối tràn cuối tệp; tìm 32222 đọc khối 2 rồi báo không có, đúng hàng "không có" của `s02-05b`; nếu coi khối tràn là khối 5, tìm 32222 đọc khối 3, 1, 2 và vẫn báo không có. Một cấu trúc lưu riêng khóa đầu của mỗi khối cho biết khối cần đọc.
- **Số liệu tính lại:** $100\cdot9\cdot4{,}1=3\,690$; $44>10$; $36{,}9>10$.
- **Quyết định:** sửa — NT13; tiêu đề theo Nhận xét 12.8 (G30); vòng 2 hàng 16, 25, 26; vòng 3 hàng 17, 22, 26; giai đoạn 2 (kế hoạch mục 2.3): bỏ khối 10 ms (đã ở `s01-04b`, `s01-05`), thêm "Kết luận:" trả lời câu hỏi của mạch và câu nối sang mạch 3 (Codex mạch 2 vòng 6, Ý đồ 8,5). Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 20 ("Kết luận: xấu nhất, cả hai vượt 10 ms; cần biết trước khối chứa mã."), hàng 21 (nhãn "tìm Mozart: sang phải", "bị loại"; alt sửa). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 11 (nhãn "chèn: lẽ ra ở đây"). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` mạch 2 hàng 3 (mã 15151, 22222, 45565, 76766 dưới bốn tên; nhãn "M sau E"; câu "loại nhầm nửa" thay "không loại nửa nào", ghi chú dòng 348). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 2 hàng 4 (khối "chậm" trước: hai bất đẳng thức, dòng 3 690 ms, "Kết luận:"; khối "sai" sau: hai gạch đầu dòng trên hình), hàng 7 (tên đặt dưới đúng ô bản ghi, Mozart dưới ô 3 của khối 1).

### Mạch 3 — Chỉ mục có thứ tự và B+-Tree (`#/3`, `lec-12-topic-05` … `-08`)

**Trạng thái (2026-12-22): hết sáu lượt (E4).** Ba chu kỳ (sáu lượt chấm Claude CLI) đã xong; lần sửa cuối theo `triage-gd2-v6-m13.md` ở bản v38, không chấm lại. M3 còn Ý đồ 8,8, Hiểu 8,9, Liên kết 8,9; lý do và chỗ chặn ở mục 14, "Còn thiếu sau sáu lượt".

Câu hỏi của mạch: cấu trúc nào trên đĩa tìm một khóa hay một khoảng khóa bằng vài lần đọc, và giữ được điều đó khi chèn? Phân rã (NT13, hàng 35): (i) khối nào cần đọc; (ii) một khóa hay một khoảng khóa tốn bao nhiêu lần đọc; (iii) đường tìm còn ngắn khi bảng tăng. Câu hỏi có trên `s03-01`; câu trả lời ở dòng "Kết luận:" của `s03-14` (giai đoạn 2; trước đó `s03-13`). Ví dụ của mạch: B+-Tree theo tên giảng viên, $n=4$ (Ví dụ 12.8), chèn Adams rồi Lamport (Ví dụ 12.13, 12.14), trải trên `s03-03`, `s03-09`, `s03-11`, `s03-12`. Tìm Katz (Ví dụ 12.10) là đường đánh số trên hình `s03-03` và dòng thay số của `s03-07` (hàng 47, phương án không thêm trang); tìm từ El Said tới Kim (Ví dụ 12.11) là dòng thay số của `s03-08`. Chỉ mục thưa 4 khối (Ví dụ 12.6) là khung phóng trên hình `s03-01` (hàng 36, phương án không thêm trang). Thứ tự §2 giữ như ghi chú: cận chiều cao trước tìm kiếm (hàng 42 bị bác, NT2).

Thứ tự sau giai đoạn 2 (2026-12-21; 17 trang, 34 phút): `s03-00`, `s03-01`, **`s03-01b`**, `s03-03`, `s03-02`, **`s03-04b`**, `s03-04`, `s03-05`, `s03-06`, `s03-07`, `s03-08`, `s03-09`, `s03-10`, `s03-11`, `s03-12`, `s03-13`, **`s03-14`**. Ví dụ cây đứng trước bảng định nghĩa (NT14: vào thẳng ví dụ cụ thể); đếm cây ít khóa nhất đứng trước định lý cận chiều cao (`triage-gd2-v1-m123` hàng 37, bản đóng băng v22); trang cuối tìm lại Katz sau hai lần chèn. Tìm Katz sau chèn (`s03-14`) và chèn Verdi vào tệp có chỉ mục thưa (`s03-01b`) tiếp nối dữ kiện đã có (bảng giảng viên, Nhận xét 12.8), không phải ví dụ làm đủ thứ hai (NT23).

#### `lec12-s03-00` — 3. Chỉ mục có thứ tự và B+-Tree (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang (bản đóng băng v27):** "3." + "Chỉ mục có thứ tự và B+-Tree"; dòng dẫn: "Chỉ mục tĩnh không đổi khi chèn, nên bản ghi ở khối tràn bị sót; B+-Tree chèn khóa vào lá, tách nút đầy." (23 ≤ 25, `LEAD25`); từ khóa: "chỉ mục nhiều mức · B+-Tree · cận chiều cao · tìm khoảng · tách nút".
- **Ghi chú diễn giả:** kế thừa mô hình chi phí và con số 9 lần định vị; chỉ mục nhiều mức tĩnh thì đầy khi chèn, còn B+-Tree cho mỗi nút đầy từ một nửa và tách nút tràn; mạch chứng minh cận chiều cao, tính chi phí tra cứu và chèn; trao cho mạch 4 con số $h_i+1$ khối mỗi truy vấn điểm.
- **Quyết định:** thêm — NT12. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 30 (dòng dẫn nêu khối tràn của chỉ mục tĩnh và phép tách nút, 25 âm tiết). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 18 (dòng dẫn khớp hình `s03-01b`: chỉ mục tĩnh không đổi khi chèn, bản ghi ở khối tràn bị sót).

#### `lec12-s03-01` — Chỉ mục nhiều mức (multilevel index)

- **Chức năng (NT29):** câu hỏi của mạch (NT13, G17) kèm động cơ "khối chỉ mục tĩnh đầy khi chèn" (vòng 2 hàng 31); bước (i): một bảng nhỏ chỉ ra khối cần đọc; chồng nó thành nhiều mức. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Tiêu đề:** tên tiếng Anh ở lần đầu (VP2, G37); tiêu đề không tính số đếm.
- **Hình:** `multilevel-index-slide.svg` (mục 5): bốn tầng "1 khối", "100 khối", "10 000 khối" với nhãn "chỉ mục dày" (G12), "1 triệu bản ghi"; nhãn "100 mục mỗi khối"; đường tra cứu nhãn "đọc 3 khối"; nhãn cạnh mức 1 "nhị phân: 14 lần" (hàng 37); khung phóng chỉ mục thưa 4 khối của bảng giảng viên, nhãn "tệp xếp theo mã": (10101, 1), (22222, 2), (45565, 3), (76766, 4), quy tắc chọn mốc "mốc lớn nhất ≤ 58583" dẫn tới mục 45565, dải 45565–76766 tô nhạt, khối 3 với 58583 khoanh tròn (vòng 2 hàng 30; vòng 3 hàng 32); trong vùng chỉ mục, ngoặc "3 khối" bên đường ba mức và "14 lần" bên chỉ mục dày. Giữ ≤ 7 phần tử có nhãn mỗi khung: ưu tiên quy tắc chọn mốc, bỏ nhãn trùng. Hình chở câu "Ba mức đọc 3 khối; tìm nhị phân trên chỉ mục dày đọc 14 khối" và các mục (khóa đầu, khối), nên chúng không lên mặt trang (NT30).
- **Mặt trang (bản đóng băng v27):**
  - "**Câu hỏi:** chỉ mục nào tự cập nhật khi chèn mà đường tìm vẫn ngắn?"
  - "**Định nghĩa.** Chỉ mục thưa (sparse index): một mục mỗi khối mức dưới."
  - "Nhị phân:"
  - hiển thị (không đếm): $\begin{aligned}&\lfloor\log_2 10^4\rfloor+1=14>3\\ &\underset{1}{10\,000}\to\underset{2}{5\,000}\to\cdots\to\underset{14}{1}\end{aligned}$
  - hình `multilevel-index-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Định nghĩa 12.9, 12.10, 12.12; Ví dụ 12.6, 12.7; ghi chú §2.1.
- **Ghi chú diễn giả:** mỗi mục của chỉ mục thưa là cặp (khóa đầu khối, số khối); chỉ mục dày (dense index) có một mục cho mỗi giá trị khóa tìm kiếm (Định nghĩa 12.10; vòng 3 hàng 33), ở đây khóa là mã nên mỗi bản ghi một mục; $10^6$ bản ghi, 100 mục mỗi khối: chỉ mục dày $10\,000$ khối, tìm nhị phân $\lceil\log_2 10\,001\rceil=14$ lần đọc, 57,4 ms; ba mức: 12,3 ms; 14 lần ở đây so với 9 lần trên `takes` vì chỉ mục có $10\,000$ khối. Chỉ mục thưa cần tệp xếp theo chính khóa của nó: chỉ mục thưa theo tên trên tệp xếp theo mã tìm Mozart qua (Katz, 3) và trả rỗng; vì vậy chỉ mục không phân cụm phải dày (Nhận xét 12.11). Chỉ mục nhiều mức là cấu trúc tĩnh: chèn nhiều thì khối chỉ mục đầy và cần khối tràn, như khối 2 ở trang trước.
- **Quyết định:** sửa — gộp chỉ mục thưa và nhiều mức vào một trang hình (quyết định 7, mục 0); vòng 2 hàng 30, 31; vòng 3 hàng 32, 33, 34. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 43 (nhãn ≥ 18 px), hàng 44 (nhãn "một mục mỗi khóa"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 19 (câu hỏi "chỉ mục nào tự cập nhật khi chèn mà đường tìm vẫn ngắn?"), hàng 26 ("Nhị phân:" thay "Tối đa:").

#### `lec12-s03-01b` — Chỉ mục thưa khi chèn

- **Chức năng (NT29):** cho thấy động cơ của câu hỏi `s03-01`: chèn vào tệp có chỉ mục tĩnh làm chuỗi tràn dài ra, mỗi lần tìm đọc thêm khối; nối 32222 của mạch 2 sang mạch 3. Mục tiêu: 2. Loại: trạng thái, hình.
- **Thao tác của sinh viên:** theo đường tìm 32222 qua chỉ mục, khối 2 và khối tràn, đếm số lần đọc, so với 2 lần đọc của một mã không tràn.
- **Đối tượng trung tâm:** chỉ mục thưa bốn mục của bảng giảng viên và khối 2 đầy.
- **Dữ kiện, ký hiệu kế thừa:** bốn khối và bản ghi (32222, Verdi) của `s02-07`; chỉ mục thưa (khóa đầu, khối) của `s03-01`.
- **Kiến thức đầu vào:** định nghĩa chỉ mục thưa (`s03-01`); khối tràn (`s02-07`).
- **Sản phẩm học tập:** giải thích vì sao chỉ mục nhiều mức là cấu trúc tĩnh và đường tìm dài ra khi chèn.
- **Bằng chứng:** dòng "Kết luận:" của `s03-14` đối chiếu "không cần khối tràn" với trang này.
- **Tiêu đề:** cụm danh từ (NT16).
- **Hình:** `multilevel-overflow-slide.svg` (mục 5): khối chỉ mục thưa bốn mục, bốn khối dữ liệu, "khối 2 đầy", "khối tràn" chứa 32222 nối từ khối 2, đường tìm đánh số 1–3, nhãn "tìm 32222: 3 khối".
- **Mặt trang (bản đóng băng v38):**
  - "Thêm mục vào chỉ mục: khối chỉ mục cũng đầy, phải tràn."
  - hình `multilevel-overflow-slide.svg`
  - "**Kết luận:** chèn 32222 không đổi chỉ mục, nên tìm 32222 chỉ đọc khối 2 và không thấy."
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §1.3 (Nhận xét 12.8), §2.1 (đoạn sau Định nghĩa 12.12); Silberschatz và cộng sự 2019, Hình 13.8.
- **Ghi chú diễn giả:** khối 2 đủ 3 bản ghi nên Verdi vào khối tràn (Nhận xét 12.8). Mục (22222, 2) vẫn chỉ khối 2; muốn thấy 32222 phải theo con trỏ sang khối tràn, thêm một lần đọc. Theo ghi chú §2.1, chỉ mục nhiều mức là cấu trúc tĩnh: sau nhiều lần chèn, các khối chỉ mục cũng đầy và cần khối tràn. B+-Tree thay khối tràn bằng phép tách nút.
- **Kiểm với ghi chú (cho người rà độ chính xác):** Nhận xét 12.8 đặt khối tràn "ở cuối tệp"; hình giữ vị trí đó và thêm con trỏ từ khối 2 như Hình 13.8 của sách (tệp tuần tự nối bản ghi tràn bằng con trỏ). Nếu con trỏ không đủ căn cứ, bỏ con trỏ và nhãn "3 khối", giữ hai dòng chữ.
- **Số liệu tính lại:** bốn mục (10101, 1), (22222, 2), (45565, 3), (76766, 4) theo Ví dụ 12.6; $22222\le32222<45565$ nên mục (22222, 2); 3 lần đọc = chỉ mục + khối 2 + khối tràn.
- **Quyết định:** thêm — NT13 (động cơ trên mặt trang), NT30; Codex mạch 3 vòng 6 (Ý đồ 7,5, Mạch dẫn dắt 7,5: "khối chỉ mục đầy khi chèn" chỉ được nói, không được thấy). Dùng 32222 thay cho "60000" của Codex để giữ dữ kiện của ghi chú (P1). Giai đoạn 2, vòng 1: biên tập viên đợt A bỏ con trỏ tràn (Nhận xét 12.8: khối tràn ở cuối tệp, không con trỏ); dòng "Kết luận:" nêu tìm 32222 đọc khối 2 và không thấy. Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y6 (dòng đầu "Chèn nhiều lần: khối chỉ mục cũng đầy, phải thêm khối tràn.", ghi chú dòng 372; hình đã chở khối tràn chứa 32222, NT30); 29 → 30. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m13` Y5 ("Thêm mục vào chỉ mục: khối chỉ mục cũng đầy, phải tràn.": phương án sửa chỉ mục, ngược với hình; ghi chú dòng 372); 30 → 30.

#### `lec12-s03-03` — Ví dụ: B+-Tree theo tên giảng viên

- **Chức năng:** dữ kiện của ví dụ của mạch, đặt trước bảng định nghĩa (giai đoạn 2): sinh viên thấy cây cụ thể và một nút phóng to trước khi đọc điều kiện tổng quát. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Thao tác của sinh viên:** đọc khoảng tên của ba con trỏ trong nút [Einstein | Gold], đếm số con và số mốc, đếm mức của lá.
- **Đối tượng trung tâm:** cây 12 tên, $n=4$; nút [Einstein | Gold].
- **Dữ kiện, ký hiệu kế thừa:** 12 tên của bảng giảng viên (`s02-04`); khóa đầu khối của chỉ mục thưa (`s03-01`).
- **Kiến thức đầu vào:** cây tìm kiếm (Cấu trúc dữ liệu); chỉ mục nhiều mức.
- **Sản phẩm học tập:** quan hệ "$p$ con, $p-1$ mốc" và khoảng $[K_{j-1},K_j)$ trên một nút cụ thể.
- **Bằng chứng:** sinh viên đọc lại các ô của bảng định nghĩa `s03-02` trên cây này; tìm Katz trên `s03-07`.
- **Hình:** `bplus-instructor-slide.svg` (vẽ lại; giai đoạn 2 thêm khung phóng, mục 5): ba mức đánh số ở lề; khung phóng [Einstein | Gold] với ba con trỏ, ba khoảng "< Einstein", "[Einstein, Gold)", "[Gold, Mozart)" và nhãn "3 con, 2 mốc"; "2 con" dưới [Srinivasan]; đường tìm Katz đánh số 1–4 tới khối dữ liệu 3.
- **Mặt trang (bản đóng băng v27):**
  - "Khóa: 12 tên của bảng giảng viên."
  - "Mỗi nút tối đa $n=4$ con trỏ."
  - "Mọi lá ở mức 3, gốc là mức 1: $h_i=3$."
  - hình `bplus-instructor-slide.svg`
- **Số đếm:** 24 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.8, Hình 14.9 của DSC.
- **Ghi chú diễn giả:** cây con trái của gốc chứa tám tên nhỏ hơn Mozart, nên con thứ ba của [Einstein | Gold] nhận các tên từ Gold tới trước Mozart; [Einstein | Gold] có 3 con, [Srinivasan] có 2 con; đường số 1–4 là đường tìm Katz, dùng lại ở trang chi phí truy vấn điểm; hỏi miệng: tìm Gold đi nhánh nào của [Einstein | Gold] (nhánh "[Gold, Mozart)").
- **Số liệu tính lại:** lá 3 + 2 + 3 + 2 + 2 = 12 khóa; [Einstein | Gold] nằm dưới con trỏ $P_1$ của gốc [Mozart].
- **Quyết định:** sửa — NT23 (đối tượng xuyên suốt của mạch); vòng 2 hàng 34, 35; vòng 3 hàng 30, 31; giai đoạn 2: dời lên trước `s03-02`, thêm khung phóng nút (Codex mạch 3 vòng 6, Hiểu trực quan 8,5, Mạch dẫn dắt 7,5: vì sao 3 con cần 2 mốc; ví dụ trước định nghĩa). Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 43 (nhãn ≥ 18 px). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 27 (nhãn "lá kế"). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` mạch 3 hàng 1 (nhãn "một mục mỗi khóa" dưới hàng lá, Định nghĩa 12.13). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 3 hàng 2 (nhãn "trỏ thẳng bản ghi" cạnh con trỏ bản ghi của Katz). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y7 (nhãn "như chỉ mục dày" dưới "một mục mỗi khóa", khác x với "trỏ thẳng bản ghi").

#### `lec12-s03-02` — B+-Tree bậc $n$

- **Chức năng:** bước (iii): định nghĩa cấu trúc tự cân bằng, đủ giả thiết và lượng từ của Định nghĩa 12.13 (G5, hàng 39). Mục tiêu: 2. Loại: cấu trúc, bảng điều kiện.
- **Tiêu đề:** cụm danh từ, không tiền tố "Định nghĩa:" (G32).
- **Mặt trang (bản đóng băng v24):**
  - "**Định nghĩa.** Bậc $n\ge3$; khóa ở lá đôi một khác nhau."
  - bảng: Nút | Khác gốc | Gốc
    - lá | $\lceil(n-1)/2\rceil$ tới $n-1$ khóa | 0 tới $n-1$ khóa
    - nút trong (nonleaf node) | $\lceil n/2\rceil$ tới $n$ con | 2 tới $n$ con
  - "Mọi lá cùng mức $h_i$."
  - "Cây con $P_j$ chứa khóa thuộc $[K_{j-1},K_j)$."
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Định nghĩa 12.13.
- **Ghi chú diễn giả:** mỗi nút một khối; nới "mỗi khối chỉ mục đầy" thành "đầy từ một nửa tới đầy hẳn": nút quá đầy chia đôi, cây chỉ cao thêm khi gốc chia đôi; $P_j$ là con trỏ thứ $j$, giữa hai khóa $K_{j-1}$, $K_j$ của nút; lá nối với lá kế tiếp qua con trỏ cuối; $h_i$ là số nút trên đường từ gốc tới lá; cây một lá có 1 khóa vẫn hợp lệ vì gốc là lá; đổi chỗ $P_2$, $P_3$ của [Einstein | Gold] làm hỏng tính chất khoảng và tìm Katz trả sai.
- **Giai đoạn 2:** trang đứng sau `s03-03`; ghi chú diễn giả thêm: với $n=4$, lá 2 tới 3 khóa, nút trong 2 tới 4 con, khớp cây của trang trước. Mặt trang không đổi.
- **Quyết định:** sửa — NT30 (định nghĩa cấu trúc thành bảng); vòng 2 hàng 33, 34. Câu động cơ của hàng 38 không vừa trang (sẽ thành 56 > 40): ý đó ở dòng dẫn `s03-00` và ghi chú diễn giả, như hàng 38 cho phép. Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s03-04b` — Cây ít khóa nhất theo chiều cao

- **Chức năng:** đếm trên cây nhỏ trước chứng minh: cây ít khóa nhất với $h_i=2,3,4$ có 4, 8, 16 khóa; mỗi mức thêm nhân số khóa tối thiểu với $\lceil n/2\rceil$. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Thao tác của sinh viên:** đếm lá và khóa trên ba cây, nêu ba thừa số của $N_{\min}$, suy ra cây 12 khóa không thể cao 4 mức.
- **Đối tượng trung tâm:** ba cây ít khóa nhất, $n=4$.
- **Dữ kiện, ký hiệu kế thừa:** bảng định nghĩa `s03-02` (gốc 2 con, nút trong $\lceil n/2\rceil$ con, lá $\lceil(n-1)/2\rceil$ khóa); $N=12$, $h_i=3$ của `s03-03`; $\delta=\lceil n/2\rceil$ của `s03-05`.
- **Kiến thức đầu vào:** định nghĩa B+-Tree; lũy thừa và log.
- **Sản phẩm học tập:** công thức $N_{\min}=2\cdot2^{h_i-2}\cdot2$ với $n=4$ và bất đẳng thức $N\ge2^{h_i}>2^{h_i-1}$, dạng riêng của bước 3 trong chứng minh.
- **Bằng chứng:** bước 2–3 của `s03-05` dùng đúng ba thừa số này với $\delta$ tổng quát; câu tự kiểm $n=6$, $N=20$ của ghi chú §2.2.
- **Tiêu đề:** cụm danh từ (NT16).
- **Hình:** `bplus-min-trees-slide.svg` (mục 5): ba cây $h_i=2,3,4$, nhãn "4 khóa", "8 khóa", "16 khóa", "thêm mức: ×2"; nhãn (1) "2 con", (2) "$2^{h_i-2}$ lá", (3) "2 khóa".
- **Mặt trang (bản đóng băng v27):**
  - "Tìm một khóa đọc $h_i+1$ khối."
  - hiển thị (không đếm): $\begin{gathered}n=4,\ \delta=\lceil n/2\rceil=2,\ h_i\ge2\\ N_{\min}=\underbrace{2}_{(1)}\cdot\underbrace{2^{h_i-2}}_{(2)}\cdot\underbrace{2}_{(3)}=2^{h_i}\\ h_i=2,3,4\colon\ N_{\min}=4,\ 8,\ 16\\ N=12<16\colon\ h_i\le3\\ N\ge2^{h_i}>\underbrace{2^{h_i-1}}_{\delta^{h_i-1}}\end{gathered}$
  - chú giải công thức (không đếm): "(1) con của gốc (2) lá dưới một con (3) khóa mỗi lá"
  - "**Trực quan.** Thêm một mức, số khóa tối thiểu gấp đôi."
  - hình `bplus-min-trees-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §2.2 (Định nghĩa 12.13, Định lý 12.14 và chứng minh).
- **Ghi chú diễn giả:** gốc ít nhất 2 con, nút trong khác ít nhất $\delta=\lceil n/2\rceil=2$ con, lá ít nhất $\lceil(n-1)/2\rceil=2$ khóa; số lá ít nhất $2\delta^{h_i-2}$. Cây giảng viên có 12 khóa < 16, nên không cao 4 mức. Định lý cho cận yếu hơn, $\lceil\log_2 12\rceil=4$, vì bước chứng minh chỉ giữ $N>\delta^{h_i-1}$.
- **Số liệu tính lại:** $2\cdot2^0\cdot2=4$; $2\cdot2^1\cdot2=8$; $2\cdot2^2\cdot2=16$; $12<16$; $\lceil\log_2 12\rceil=4$ vì $8<12\le16$.
- **Quyết định:** thêm — giai đoạn 2, E1; Codex mạch 3 vòng 6 (Mạch dẫn dắt 7,5, Trực quan hóa 8,2: đếm 4, 8, 16 khóa trước chứng minh). Đảo quyết định A7 (hình đếm 16 khóa, FIG30) của vòng storyboard 3, theo E1. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 37 (lên trước `s03-04`: đếm cây trước định lý), hàng 38 (thêm $h_i\ge2$), hàng 43. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 22 ("Tìm một khóa đọc $h_i+1$ khối." đầu trang).

#### `lec12-s03-04` — Cận chiều cao của B+-Tree

- **Chức năng:** bước (ii): vì sao vài lần đọc là đủ. Mục tiêu: 2. Loại: kết quả.
- **Tiêu đề:** cụm danh từ (G32).
- **Công thức trung tâm:** dạng (c), không màu; mục 4.
- **Mặt trang (bản đóng băng v30):**
  - "**Định lý.** **Giả thiết:** B+-Tree bậc $n\ge4$ có $N\ge2$ khóa ở các lá."
  - "**Kết luận:**"
  - hiển thị (không đếm): $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$
  - hiển thị (không đếm): $\begin{aligned} n=4,\ N=12\colon&\ \lceil\log_2 12\rceil=4\ \ge\ h_i=3\\ n=4,\ N=12\colon&\ 12\ge2^{h_i}\Rightarrow h_i\le3;\quad 12>2^{h_i-1}\Rightarrow h_i\le4\\ n=100,\ N=10^6\colon&\ \lceil\log_{50}10^6\rceil=4\\ h_i=3\colon&\ N\le100^2\cdot\underbrace{99}_{n-1}<100^2\cdot100=10^6\ \Rightarrow\ h_i=4\end{aligned}$
  - "**Trực quan.** Trừ gốc, nút trong chia ít nhất $\lceil n/2\rceil$ nhánh: cơ số log."
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Định lý 12.14, Ví dụ 12.9.
- **Ghi chú diễn giả:** $50^3=125\,000<10^6\le50^4$ nên cận là 4; cây nhị phân cân bằng trên $10^6$ khóa cao 20 mức; cơ số là $\lceil n/2\rceil$, không phải $n$, vì nút trong khác gốc chỉ chắc chắn đầy một nửa.
- **Quyết định:** thêm — NT6, NT31. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 36 (dòng $h_i=3\colon N\le100^2\cdot99<10^6\Rightarrow h_i=4$), hàng 37 (đứng sau `s03-04b`). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 23 (dòng $N_{\min}(4)=16>12\Rightarrow h_i\le3<4$). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` mạch 3 hàng 7 (dòng $12\ge2^{h_i}\Rightarrow h_i\le3;\ 12>2^{h_i-1}\Rightarrow h_i\le4$ thay dòng $N_{\min}(4)=16>12$: cho thấy định lý nới $2^{h_i}$ thành $2^{h_i-1}$).

#### `lec12-s03-05` — Ý tưởng chứng minh: cận chiều cao

- **Chức năng:** chứng minh kết quả chính bằng đếm cận dưới số khóa. Mục tiêu: 2. Loại: chứng minh.
- **Mặt trang (bản đóng băng v24):**
  - danh sách đánh số: "Đặt $\delta=\lceil n/2\rceil$. Với $h_i\ge2$, gốc ít nhất 2 con, nút trong khác ít nhất $\delta$ con."; "Số lá ít nhất $2\delta^{h_i-2}$; mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa."; "Vì $2\lceil(n-1)/2\rceil>\delta$ khi $n\ge4$: (hiển thị $h_i\ge2\colon\ N\ge2\delta^{h_i-2}\lceil\tfrac{n-1}{2}\rceil>\delta^{h_i-1};\quad h_i=1\colon\ N\ge2\ \Rightarrow\ \lceil\log_\delta N\rceil\ge1$)"; "Suy ra $h_i-1<\log_\delta N$, tức $h_i\le\lceil\log_\delta N\rceil$."
  - "Với $n=3$ cận sai:"
  - hiển thị (không đếm): $\begin{gathered}2\lceil2/2\rceil=2=\delta\\ N=4,\ h_i=3>\lceil\log_2 4\rceil=2\end{gathered}$
  - hiển thị (không đếm): $\begin{array}{c}\swarrow\ [3]\ \searrow\\ \swarrow[2]\searrow\qquad\swarrow[4]\searrow\\ {[1]}\to[2]\to[3]\to[4]\end{array}$
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** chứng minh Định lý 12.14.
- **Ghi chú diễn giả (tới 250):** cây một mức hiển nhiên; $h_i$ là số nguyên nên $h_i-1<\log_\delta N$ cho $h_i\le\lceil\log_\delta N\rceil$; với $n=3$, $2\lceil2/2\rceil=2=\delta$ nên bất đẳng thức chặt mất; cây phản ví dụ: gốc 2 con, hai nút trong mỗi nút 2 con, bốn lá mỗi lá 1 khóa; cây thưa nhất với $n=4$, $h_i=4$ cần ít nhất 16 khóa.
- **Giai đoạn 2:** câu "cây thưa nhất với $n=4$, $h_i=4$ cần ít nhất 16 khóa" của ghi chú diễn giả chuyển lên mặt trang `s03-04b`; nếu bản deck có dòng hiển thị $n=4,\ h_i=4:\ N\ge2\cdot2^{2}\cdot2=16>12$, bỏ dòng đó (số đếm không đổi).
- **Quyết định:** sửa — NT6 (kết quả chính, 3–5 bước); vòng 2 hàng 48. Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s03-06` — Thuật toán: tìm trên B+-Tree

- **Chức năng:** bước (ii): tra cứu theo giá trị và theo khoảng. Mục tiêu: 2. Loại: quá trình, hình.
- **Hình:** `bplus-find-range-slide.svg` (mới, G13, vòng 1 hàng 46, vòng 2 hàng 37, vòng 3 hàng 28): nhãn khoảng "[El Said, Kim]"; ba nhãn bước "1 tìm lá đầu", "2 quét lá", "3 sang lá kế"; nhãn theo lá "1 khớp" ([Einstein, El Said], Einstein gạch nhẹ), "3 khớp" ([Gold, Katz, Kim]), "vượt Kim: dừng" ([Mozart, Singh], dừng vì khóa đầu vượt cận trên, không vì lá không khớp); các lá không đọc làm mờ; khoảng 7 phần tử có nhãn (NT25). Phép đếm 1 + 3 + 0 chuẩn bị cho `s03-08`.
- **Mặt trang (bản đóng băng v35):**
  - "Tìm $[lb,ub]$: xuống lá với $v=lb$, đi ngang tới khóa $>ub$."
  - "Nút có $p$ con: chọn con trỏ $P_j$ thỏa"
  - hiển thị (không đếm): $\begin{aligned}&K_{j-1}\le v<K_j\\ &K_0=-\infty,\ K_p=+\infty\end{aligned}$
  - "Tìm điểm, tới lá: trả con trỏ hoặc không có."
  - hình `bplus-find-range-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Thuật toán 12.15, 12.16; Ví dụ 12.11.
- **Ghi chú diễn giả:** đầu vào, đầu ra của hai thuật toán; $p$ là số con trỏ của nút; tìm khoảng $[lb,ub]$ chạy chọn con với $v=lb$, rồi duyệt lá, dừng ở khóa đầu tiên lớn hơn $ub$; trên hình: El Said tới Kim đọc 2 nút trong và 3 lá, $m=4$; chọn con chạy ở mỗi nút trong; thử với [Ford, Kim]: Ford dẫn tới lá [Einstein, El Said], 0 khớp nhưng chưa vượt cận nên đi tiếp, [Gold, Katz, Kim] 3 khớp, [Mozart, …] vượt cận, dừng (vòng 3 hàng 29). Giả mã đủ ở ghi chú.
- **Quyết định:** sửa — NT30 (quá trình bằng hình); chu trình rút gọn (mục 0); vòng 2 hàng 37 (chỉ hình); vòng 3 hàng 28, 29. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 32 ("Như tìm nhị phân, nút chia khoảng khóa tới $n$ phần."; "Tìm điểm, tới lá: trả con trỏ hoặc không có."), hàng 43. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 21 (nhãn bước "a: lá chứa El Said", "b: lấy tới Kim", "c: hết lá, sang kế"). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 3 hàng 3 (nhãn (a) dời xuống lá [Einstein, El Said]). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y4 ("Tìm $[lb,ub]$: xuống lá với $v=lb$, đi ngang tới khóa $>ub$." thay câu so với tìm nhị phân; Thuật toán 12.16, ghi chú dòng 503–514), Y5 (cạnh xuống lá [Gold, Katz, Kim] làm mờ, chỉ còn một đường xuống; (b) "hết lá, sang kế" dưới con trỏ lá kế, (c) "> Kim: dừng" trên lá [Mozart, Singh]); rà chính xác v34, trung bình ($lb$, $ub$ chưa định nghĩa: nhãn góc trên trái "[lb, ub] = [El Said, Kim]"); 30 → 30. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m13` Y3 (nhãn (a) "có thể chứa El Said": lá đầu là lá có thể chứa $lb$, kể cả khi $lb$ vắng; Thuật toán 12.16 bước 1).

#### `lec12-s03-07` — Chi phí: truy vấn điểm trên B+-Tree

- **Chức năng:** bước (ii): số khối của truy vấn điểm, vì sao kết quả đúng, so với tìm nhị phân trên `takes` (hàng 48). Mục tiêu: 2. Loại: bảng chi phí.
- **Công thức trung tâm:** dạng (d); mục 4.
- **Mặt trang (bản đóng băng v27):**
  - "**Mô hình:** truy vấn điểm (point query) khớp một bản ghi; bộ đệm (buffer) rỗng; B+-Tree trên `takes`, bậc $n=20$."
  - bảng: Bước | Số lần | Mỗi lần | Đóng góp
    - chọn con (1, 2) | $h_i-1$ | $t_S+t_T$ | $(h_i-1)(t_S+t_T)$
    - tìm trong lá (3) | 1 | $t_S+t_T$ | $t_S+t_T$
    - đọc khối bản ghi (4) | 1 | $t_S+t_T$ | $t_S+t_T$
    - cộng |  |  | $(h_i+1)(t_S+t_T)$
  - hiển thị (không đếm): $\begin{aligned}\text{Katz},\ h_i=3\colon&\ (3+1)(\tB{4}+\tA{0{,}1})=16{,}4\ \text{ms}\\[-3pt] \texttt{takes},\ n=20\colon&\ \lceil\log_{10}10^4\rceil=4,\ 20^2{\cdot}19=7\,600<10^4\ \Rightarrow\ h_i=4\\[-3pt] h_i=4\colon&\ (4+1)(\tB{4}+\tA{0{,}1})=20{,}5\ \text{ms},\ 10<20{,}5<36{,}9<44\end{aligned}$
  - "**Bất biến:** $v$, nếu có, nằm dưới nút đang xét."
  - "**Trực quan.** Mỗi mức một khối, thêm khối bản ghi; tăng theo $\log N$."
- **Số đếm:** 60 (`deck_lint.py --counts`, bản đóng băng v40; trần 60, bảng chi phí NT-DSFA-7; `deck_lint.py` báo `SYLL40`, ngoại lệ đã biết (mục 11)).
- **Nguồn:** Mệnh đề 12.17(a)(b), Thuật toán 12.15 (bảng chi phí), Ví dụ 12.10, 12.12.
- **Ghi chú diễn giả:** đường Katz: [Mozart], [Einstein | Gold], lá [Gold, Katz, Kim]; bất biến được giữ vì tính chất khoảng; bảng đăng ký học, $n=20$, $h_i=4$: 20,5 ms, nhanh hơn 36,9 ms của tìm nhị phân; khi bộ đệm giữ ba mức trên: 8,2 ms (Nhận xét 12.18); $t_S+t_T$ là một lần đọc ngẫu nhiên; thử miệng: tìm Kelly (không có) cũng đọc 3 nút, vì Katz < Kelly < Kim dẫn tới lá [Gold, Katz, Kim] (vòng 2 hàng 40).
- **Quyết định:** sửa — NT-DSFA-3, NT31; vòng 2 hàng 38, 40; vòng 3 hàng 37 (biến thể), 38. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 34 (dòng `takes`, $n=20$, $h_i=4$), hàng 35 ($10<20{,}5<36{,}9$); sửa ngoài yêu cầu ở v22 (rà v22: đúng). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 24 (dòng "Mô hình:" nêu B+-Tree trên `takes`, bậc $n=20$; rà v26 sửa câu chữ), hàng 25 (chuỗi $10<20{,}5<36{,}9<44$, "10" không kèm "ms" để vừa bề ngang); biên tập viên đổi tiêu đề cột "Chi phí mỗi lần" thành "Mỗi lần" và khoảng dòng KaTeX −3pt để trang ở 60.

#### `lec12-s03-08` — Chi phí: truy vấn khoảng trên B+-Tree

- **Chức năng:** bước (ii): số nút của truy vấn khoảng, vì sao cận đúng; phân cụm và không phân cụm (vòng 2 hàng 41). Mục tiêu: 2 (và 5). Loại: công thức, bảng.
- **Công thức trung tâm:** dạng (a), ba nhãn (hàng 50); mục 4.
- **Mặt trang (bản đóng băng v24):**
  - "Truy vấn khoảng (range query), $m$ khóa khớp, đọc nhiều nhất:"
  - hiển thị (không đếm): $\begin{aligned}&\underbrace{h_i}_{(1)}+\underbrace{\lfloor m/\lceil (n-1)/2\rceil\rfloor}_{(2)}+\underbrace{1}_{(3)}\colon\ \underbrace{3+1+1}_{[\text{El Said},\,\text{Kim}]}=5\le\underbrace{3+\lfloor4/2\rfloor+1}_{m=4}=6\\ &m=1+3+0=4\colon\ \underbrace{5\cdot4{,}1}_{(1)+(2)+(3)}+\underbrace{T_{(4)}}_{(4)}\le20{,}5+16{,}4=36{,}9\ \text{ms}\\ &\underbrace{\text{El Said},\,\text{Gold}}_{2},\ \underbrace{\text{Katz}}_{3},\ \underbrace{\text{Kim}}_{4}\colon\ T_{(4)}\le4\cdot4{,}1=16{,}4\ \text{ms}\end{aligned}$
  - chú giải công thức (không đếm): "(1) gốc tới lá đầu · (2) lá giữa · (3) lá cuối · (4) khối bản ghi, không phân cụm"
  - bảng: Chỉ mục | Tệp | Lấy bản ghi
    - phân cụm (clustering index) | theo khóa; $b$ khối khớp | $t_S+b\,t_T$
    - không phân cụm | thứ tự khác | $\le m(t_S+t_T)$
  - "**Trực quan.** Lá giữa toàn khóa khớp, đầy từ một nửa."
- **Số đếm:** 60 (`deck_lint.py --counts`, bản đóng băng v40; trần 60, bảng chi phí NT-DSFA-7; `deck_lint.py` báo `SYLL40`, ngoại lệ đã biết (mục 11)).
- **Nguồn:** Mệnh đề 12.17(c), Nhận xét 12.19, Ví dụ 12.11.
- **Ghi chú diễn giả:** lá đầu và lá cuối có thể chứa khóa không khớp, $\lambda-2$ lá giữa chỉ chứa khóa khớp, ít nhất $\lceil(n-1)/2\rceil$ khóa mỗi lá, nên với $n=4$ ba lá giữa cần ít nhất $3\cdot2=6$ khóa (vòng 3 hàng 42); trên ví dụ, (1) gốc, nút trong, lá đầu là 3 nút, (2) một lá giữa, (3) lá cuối; $b$ là số khối chứa bản ghi khớp; hai dải khối bằng lời (A3): chỉ mục phân cụm, tệp xếp theo khóa, bản ghi khớp nằm trong $b$ khối liền nhau, một lần định vị; không phân cụm, mỗi bản ghi khớp có thể ở một khối rải rác, tới $m$ lần định vị; trên bảng đăng ký học, chỉ mục không phân cụm rẻ hơn quét chỉ khi $(4+m)\cdot4{,}1\le44$, tức $m\le6$; khóa trùng được làm duy nhất bằng thuộc tính phân biệt (uniquifier).
- **Quyết định:** sửa — NT31; định nghĩa phân cụm đặt ở nơi đầu tiên cần nó (NT9); vòng 2 hàng 41, 42; vòng 3 hàng 39, 40, 42. Hai dải khối dữ liệu: bác (mục 14 điểm 5, A3); mô tả bằng lời ở ghi chú diễn giả. Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s03-09` — Ví dụ: B+-Tree theo tên giảng viên, chèn Adams

- **Chức năng:** bước (iii): chèn vào lá đầy, chạy tay. Mục tiêu: 2. Loại: trạng thái trước và sau, hình.
- **Hình:** `bplus-insert-adams-slide.svg` (hàng 52): nét đứt Califieri đi lên cha, chuỗi lá sau chèn, nhãn "4/4 con" ở cha; chở nội dung lá trước và sau, cha mới, khóa chép lên.
- **Mặt trang (bản đóng băng v24):**
  - danh sách đánh số: "Tìm lá, chèn vào lá: lá đầu có 4 khóa, vượt $n-1$."; "Tách lá: lá cũ giữ $\lceil n/2\rceil=2$ khóa."; "Đưa lên cha: chép Califieri; cha có 4 con."
  - hình `bplus-insert-adams-slide.svg`
- **Số đếm:** 28 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.13, Hình 14.13–14.14 của DSC.
- **Ghi chú diễn giả:** Adams < Mozart, Adams < Einstein nên tới lá [Brandt, Califieri, Crick]; lá tạm Adams, Brandt, Califieri, Crick; lá mới [Califieri, Crick] nối ngay sau lá cũ; Califieri vẫn ở lại lá; cha còn chỗ nên dừng.
- **Quyết định:** thêm — NT23, NT30 (trạng thái trước và sau). Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 41 (nhãn "đầy, dừng"), hàng 43. Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y8 (ô Adams nét đứt dời khỏi hàng nút cha, đặt trái lá [Brandt, Califieri, Crick], mũi tên nét đứt chỉ vào lá).

#### `lec12-s03-10` — Thuật toán: chèn vào B+-Tree

- **Chức năng:** bước (iii): tổng quát hóa các bước của Adams thành Thuật toán 12.20, thêm hai bước Adams chưa dùng. Mục tiêu: 2. Loại: quá trình, hình.
- **Hình:** `bplus-insert-flow-slide.svg` (vòng 1 hàng 53, vòng 2 hàng 44): sáu ô bước; điều kiện dừng "lá ≤ n−1 khóa: dừng", "cha ≤ n con: dừng"; cạnh "cha vượt n con", "gốc tách"; vòng quay lại "đưa lên cha", ô này ghi "mốc và con trỏ" và vẽ con trỏ mới ngay bên phải mốc mới; ô "tách lá" vẽ ba đoạn lá nối nhau; ô "tạo gốc mới" vẽ hai nhánh; nhãn "chép" ở tách lá, "chuyển" ở tách nút trong (vòng 3 hàng 46, không nhãn mới).
- **Mặt trang (bản đóng băng v27):**
  - "**Đầu vào:** cây, khóa mới $v$."
  - "**Đầu ra:** cây có thêm $v$."
  - danh sách đánh số: "Tách lá: chép khóa đầu lá mới lên cha."; "Tách nút trong: chuyển khóa thứ $\lceil(n+1)/2\rceil$ lên cha."
  - hình `bplus-insert-flow-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Thuật toán 12.20.
- **Ghi chú diễn giả:** khác nhau giữa *chép* (khóa ở lại lá) và *chuyển* (khóa rời mức nút trong); tách khi nút có $n+1$ con trỏ; vòng đi lên chạy nhiều nhất $h_i-1$ lần; cây chỉ cao thêm ở bước *tạo gốc mới*; chèn đọc $h_i$ nút và ghi nhiều nhất $2h_i+1$ nút (Mệnh đề 12.22).
- **Quyết định:** sửa — NT30 (sơ đồ đứng trước giả mã), giả mã đủ ở ghi chú; vòng 2 hàng 44 (chỉ hình); vòng 3 hàng 45, 46. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 28 (ô "dừng" sau "tạo gốc mới").

#### `lec12-s03-11` — Ví dụ: B+-Tree theo tên giảng viên, câu hỏi

- **Chức năng:** câu hỏi dự đoán (NT33), bước kế của ví dụ của mạch. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Hình:** `bplus-before-lamport-slide.svg`; chở cây sau Adams và lá nhận Lamport; cha [Califieri | Einstein | Gold] có 3 khóa và 4 con trỏ, đánh số 1–4, nhãn "4/4 con" (vòng 2 hàng 46; vòng 3 hàng 27: con trỏ thứ 5 chỉ có ở khung 2 của `s03-12`).
- **Mặt trang:** "Chèn Lamport vào cây sau khi chèn Adams." (8); "**Câu hỏi:** sau phép chèn, khóa nào được thêm vào gốc?" (11); `ol`: "Kim"; "Gold"; "Lamport"; "không khóa nào" (6).
- **Phương án và hiểu nhầm:** Kim: lẫn khóa chép lên từ lá với khóa đi tiếp lên gốc; Gold: đúng; Lamport: nghĩ khóa mới đi lên; không khóa nào: nghĩ phép tách dừng ở cha, quên rằng cha đã đủ 4 con trỏ và nhận con trỏ thứ 5 khi lá tách.
- **Số đếm:** 25 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.14.
- **Tổ chức (chỉ ở storyboard, VP5; vòng 2 hàng 46):** sinh viên ghi hai tên (khóa lên cha, khóa lên gốc) rồi chọn, trong khoảng một phút.
- **Ghi chú diễn giả:** lá [Gold, Katz, Kim] đã đủ 3 khóa; cha [Califieri | Einstein | Gold] đã có 4 con, tối đa của $n=4$.
- **Quyết định:** sửa — NT33; vòng 3 hàng 27.

#### `lec12-s03-12` — Ví dụ: B+-Tree theo tên giảng viên, chèn Lamport

- **Chức năng:** lời giải câu hỏi; trang cuối của ví dụ, đủ các bước. Mục tiêu: 2. Loại: chuỗi trạng thái, hình.
- **Hình:** `bplus-insert-lamport-slide.svg` (mới, thay hình ghi chú, hàng 55): ba khung cùng bố cục: (1) lá tạm [Gold, Katz, Kim, Lamport]; (2) cha tạm [Califieri | Einstein | Gold | Kim] 5 con, vạch chia sau con thứ 3; (3) sau tách: [Califieri | Einstein] 3 con, [Kim] 2 con, gốc [Gold | Mozart], Gold vẫn ở lá [Gold, Katz]. Khung 2 đánh số 5 con trỏ, khoanh Gold ở vạch chia, nhãn "5 con: 3 và 2" (5 âm tiết, để nhãn không bị đếm; vòng 2 hàng 46, 85). Khung 3: Kim nét đứt ở cha cũ, nhãn "vẫn ở lá"; Gold nét liền đi lên gốc, nhãn "rời nút trong" (vòng 3 hàng 47).
- **Mặt trang (bản đóng băng v27):**
  - danh sách đánh số: "Tách lá: [Gold, Katz], [Kim, Lamport]; chép Kim lên."; "Tách nút trong: Gold ngăn 3 con và 2 con, chuyển lên gốc."
  - "Khóa của cha tạm:"
  - hiển thị (không đếm): $[\text{Califieri},\text{Einstein}]\ \text{Gold}\ [\text{Kim}]\colon\ (3-1)+1+(2-1)=4$
  - "**Lời giải:** Gold."
  - hình `bplus-insert-lamport-slide.svg`
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.14 và lời giải bước tách lá.
- **Ghi chú diễn giả:** $t=\lceil5/2\rceil=3$: nút trái [Califieri | Einstein] giữ 3 con trỏ, nút phải [Kim] giữ 2; gốc [Gold | Mozart] có 3 con, không cần gốc mới; các nút trong có 3, 2, 2 con; chiều cao vẫn 3. Tìm lại El Said tới Kim sau Lamport: lá [Einstein, El Said], [Gold, Katz], [Kim, Lamport] khớp 1, 2, 1 khóa, dừng ở Lamport; gốc, một nút trong và 3 lá: 5 nút (vòng 2 hàng 52).
- **Quyết định:** sửa — NT33 (lời giải trang kế), NT23, NT30 (chuỗi khung); vòng 3 hàng 47 (chỉ hình). Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 41 (nhãn "5 con > 4: tràn"), hàng 42 (mũi tên Gold, "vẫn ở lá"), hàng 43. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m123` hàng 27 (nhãn "nối lá" sát mũi tên ngang giữa hai lá).

#### `lec12-s03-13` — Tính đúng: chèn vào B+-Tree

- **Chức năng:** phép chèn giữ mọi điều kiện của định nghĩa, kể cả tính chất khoảng (G27, hàng 56). Từ giai đoạn 2, câu trả lời của mạch chuyển sang `s03-14`. Mục tiêu: 2. Loại: bảng.
- **Mặt trang (bản đóng băng v24):**
  - "**Kết luận:** với $n\ge3$, $v$ chưa có: phép chèn giữ định nghĩa B+-Tree."
  - bảng: Bước | Chia | Giữ
    - tách lá | $\lceil n/2\rceil$, $\lceil(n-1)/2\rceil$; $n=4$: 2, 2 | độ đầy, cùng mức
    - tách nút trong | $\lceil(n+1)/2\rceil$, $\lceil n/2\rceil$; $n=4$: 3, 2 | độ đầy, cùng mức
    - đưa lên cha | $[K_{j-1},K')$, $[K',K_j)$ | khoảng
    - tạo gốc mới | 2 con | mọi lá +1 mức
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Mệnh đề 12.21, chứng minh; Mệnh đề 12.22.
- **Ghi chú diễn giả (tới 250):** bất biến của vòng đi lên: mọi nút dưới mức đang xét thỏa định nghĩa, nút đang xét thừa nhiều nhất một khóa hay một con trỏ; cột "Chia": số khóa của hai lá, số con trỏ của hai nút trong, khoảng khóa của hai con trỏ mới; gốc mới đặt trên gốc cũ, nên mọi lá cùng sâu thêm 1 mức và cây vẫn cân bằng; cây giảng viên: 12, 13, 14 khóa, 5, 6, 7 lá, vẫn cao 3 (vòng 1 hàng 57); chi phí: đọc $h_i$ nút, ghi tối đa $2h_i+1$ nút. Tìm một khóa vẫn qua $h_i+1$ khối, mạch sau tìm cách đọc một khối (hàng 58).
- **Quyết định:** sửa — "Tính đúng:" bằng bảng (NT30); vòng 2 hàng 49, 50; vòng 3 hàng 48. Trang đã trên 30, nên các thay đổi chữ ở đây không đổi biên trung vị. Giai đoạn 2, vòng 1: mặt trang theo v24 (dòng "Kết luận:" nêu điều kiện $n\ge3$, $v$ chưa có).

#### `lec12-s03-14` — Đường tìm Katz sau hai lần chèn

- **Chức năng:** trang cuối của mạch: tìm lại Katz trên cây sau Adams, Lamport; dòng "Kết luận:" trả lời câu hỏi của mạch (NT13): đường tìm dài $h_i+1$ khối, cận theo Định lý 12.14, không cần khối tràn. Mục tiêu: 2. Loại: cấu trúc, đường tìm, hình.
- **Thao tác của sinh viên:** chọn con trỏ ở gốc [Gold | Mozart] và ở [Kim], đếm số lần đọc, so với 16,4 ms trước khi chèn và với `s03-01b`.
- **Đối tượng trung tâm:** cây giảng viên 14 khóa sau hai lần chèn.
- **Dữ kiện, ký hiệu kế thừa:** cây sau Lamport của `s03-12`; đường Katz 16,4 ms của `s03-07`; cận $\lceil\log_{\lceil n/2\rceil}N\rceil$ của `s03-04`; đường tìm 32222 của `s03-01b`.
- **Kiến thức đầu vào:** thuật toán tìm (`s03-06`), chèn và tách (`s03-09` … `s03-13`).
- **Sản phẩm học tập:** câu trả lời của mạch bằng số: một khóa đọc $h_i+1$ khối, chiều cao giữ dưới cận khi chèn.
- **Bằng chứng:** câu 2 của `s06-06`; Bài tập 12.9 trên lớp (`s07-02b` là lần tách tạo gốc mới).
- **Tiêu đề:** cụm danh từ (NT16).
- **Hình:** `bplus-katz-after-insert-slide.svg` (mục 5): cây sau Lamport, đường tìm Katz tô nổi qua gốc, [Kim], [Gold, Katz], rồi "khối 3"; nhãn "đọc 1" … "đọc 3"; hai lá mới viền nhạt.
- **Mặt trang (bản đóng băng v38):**
  - "Sau Adams, Lamport: lá vẫn ở mức 3."
  - hiển thị (không đếm): $\begin{gathered}T_{\text{Katz}}=(\underbrace{3}_{h_i}+1)(\tB{4}+\tA{0{,}1})\\ =16{,}4\ \text{ms}\\ n=4\\ N_{\max}(2)=4\cdot3=12<14\\ 14<16=N_{\min}(4)\ \Rightarrow\ h_i=3\end{gathered}$
  - "**Kết luận:** lá trỏ thẳng cả bản ghi ở khối tràn; nút đầy thì tách, nên chỉ mục không tràn."
  - hình `bplus-katz-after-insert-slide.svg`
- **Số đếm:** 28 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §2.3–§2.4 (Ví dụ 12.10, 12.14, Mệnh đề 12.17, 12.22, Định lý 12.14).
- **Ghi chú diễn giả:** trước khi chèn, Katz cũng đọc 3 nút và khối 3, 16,4 ms (Ví dụ 12.10); sau hai lần chèn số lần đọc không đổi. Ở gốc, Gold ≤ Katz < Mozart nên đi con thứ hai; ở [Kim], Katz < Kim nên đi con thứ nhất. Cây chỉ cao thêm khi gốc tách và tạo gốc mới; khi đó mọi lá cùng xuống một mức (Bài tập 12.9 trên lớp, chèn 31). Chỉ mục nhiều mức của `s03-01b` cần khối tràn; B+-Tree tách nút tại chỗ. Câu trả lời đủ của mạch: khoảng khóa của từng nút chỉ ra khối cần đọc; một khóa tốn $h_i+1$ lần đọc, một khoảng thêm số lá giữa; đường tìm giữ ngắn theo Định lý 12.14.
- **Số liệu tính lại:** $12+2=14$ khóa, bảy lá mỗi lá 2 khóa; Katz là bản ghi 7 (`ID` 45565), khối 3 chứa bản ghi 7–9; $(3+1)\cdot4{,}1=16{,}4$; $\lceil\log_2 14\rceil=4$ vì $8<14\le16$.
- **Quyết định:** thêm — NT13 (câu hỏi của mạch trả lời ở trang cuối); Codex mạch 3 vòng 6 (Ý đồ 7,5, Mạch dẫn dắt 7,5: tìm lại Katz sau khi chèn; mạch dừng ở trang tính đúng). NT23: tiếp nối ví dụ cây giảng viên. Giai đoạn 2, vòng 1: `triage-gd2-v1-m123` hàng 39 (dòng $N_{\max}(2)=12<14<16=N_{\min}(4)\Rightarrow h_i=3$), hàng 40 (dòng "Kết luận:" thêm "chỉ mục không cần khối tràn"; hình chỉ còn khối dữ liệu 3), hàng 43. Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m123` Q4, điều phối viên nhận: nhãn "+ Verdi: 3 khóa" dưới lá [Srinivasan, Wu], một dòng kết quả theo NT23 ($3\le n-1=3$, không tách; $N=15<16=N_{\min}(4)$, $h_i$ giữ 3); ghi chú diễn giả thêm phép kiểm Verdi theo rà v29. Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m123` mạch 3 hàng 1 (a) (nhãn "N = 15 < 16"); (b) mũi tên tới khối tràn: điều phối viên bác (NT3). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m13` Y3(a) và rà chính xác v34 (Kết luận "lá trỏ thẳng cả bản ghi ở khối tràn; khối chỉ mục không cần khối tràn.", Định nghĩa 12.13 dòng 382, Nhận xét 12.8 dòng 278; tách hai nghĩa của "khối tràn"; nhãn "+ Verdi (32222): 3 khóa" nối Verdi với bản ghi 32222 của `s03-01b`); điều phối viên bác Y3(b) (dạng $h_i+1\le\lceil\log_{\lceil n/2\rceil}N\rceil+1$ không phải phát biểu của ghi chú, dòng 418; cận vẫn ở `s03-04`) và Y3(c) (giữ nhãn "N = 15 < 16"); 30 → 29. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m13` Y4 (Kết luận "lá trỏ thẳng cả bản ghi ở khối tràn; nút đầy thì tách, nên chỉ mục không tràn.", ghi chú dòng 372, 377, "khối tràn" chỉ còn nghĩa dữ liệu; dòng đầu bỏ "gốc [Gold | Mozart]", hình đã vẽ, NT30); 29 → 28.

### Mạch 4 — Chỉ mục băm (`#/4`, `lec-12-topic-09` … `-11`)

**Trạng thái (2026-12-22): hết sáu lượt (E4).** Ba chu kỳ (sáu lượt chấm Claude CLI) đã xong; lần sửa cuối theo `triage-gd2-v6-m4567.md` ở bản v38, không chấm lại. M4 còn Ý đồ 8,5, Dẫn dắt 8,5, Liên kết 8,5; lý do và chỗ chặn ở mục 14, "Còn thiếu sau sáu lượt".

Câu hỏi của mạch: đọc một khối cho mỗi truy vấn điểm được không, và giữ được điều đó khi bảng tăng? Câu hỏi có trên `s04-01` (tiêu đề khẳng định nêu vấn đề, NT13, G17); câu trả lời ở dòng "Kết luận:" của `s04-09`, với hai lần tìm của `s04-08b` (giai đoạn 2; trước đó hai dòng cuối của `s04-09`). Ví dụ của mạch: băm mở rộng bảng giảng viên theo khoa (Ví dụ 12.17, 12.18), chèn theo số thứ tự bản ghi từ Srinivasan tới Katz, trải trên `s04-03`, `s04-04b` (dòng thay số), `s04-06`, `s04-07`, `s04-08`. Băm tĩnh theo mã (Ví dụ 12.15) chỉ còn hình và một dòng thay số (`s04-01`); Ví dụ 12.16 (chọn $n_B$) ở ghi chú diễn giả của `s04-01`. Mạch có 10 trang: tách định nghĩa độ sâu và các bất biến thành `s04-04` và `s04-04b` (G11; dùng trang dự phòng thứ nhất, hàng 67 bị bác).

Dữ kiện đã tính lại (bốn bit đầu: Comp. Sci. 1111, Finance 1010, History 1100, Music 0011, Physics 1001; thùng chứa 2):

| Sau khi chèn | $g$ | Mục → thùng ($g_j$) |
|---|---|---|
| Srinivasan, Wu, Mozart | 1 | 0 → [Mozart] (1); 1 → [Srinivasan, Wu] (1) |
| Einstein (1001) | 2 | 00, 01 → [Mozart] (1); 10 → [Wu, Einstein] (2); 11 → [Srinivasan] (2) |
| El Said (1100) | 2 | 11 → [Srinivasan, El Said] (2); còn lại như trên |
| Gold (1001) | 3 | 000–011 → [Mozart] (1); 100 → [Einstein, Gold] (3); 101 → [Wu] (3); 110, 111 → [Srinivasan, El Said] (2) |
| Katz (1111) | 3 | 110 → [El Said] (3); 111 → [Srinivasan, Katz] (3); còn lại như trên |
| Califieri (1100), Singh (1010), Crick (0010) | 3 | chèn thẳng: 110 → [El Said, Califieri]; 101 → [Wu, Singh]; 000–011 → [Mozart, Crick] (1) |
| Brandt (1111) | 3 | 111 đầy, ba bản ghi Comp. Sci. cùng mã băm 32 bit: luật dừng, nối thùng tràn [Brandt] |
| Kim (0100) | 3 | [Mozart, Crick] đầy, $g_j=1<3$: tách theo bit thứ hai, 000, 001 → [Mozart, Crick] (2); 010, 011 → [Kim] (2); 8 mục, 6 thùng |

Giai đoạn 2 (2026-12-21; 12 trang, 26 phút), thứ tự: `s04-00`, `s04-01`, **`s04-02`**, `s04-03`, `s04-04`, `s04-05`, `s04-06`, `s04-04b`, `s04-07`, `s04-08`, **`s04-08b`**, `s04-09`. Bất biến đứng sau ví dụ Einstein, El Said, Gold để sinh viên đếm mục trên hình trước khi đọc (I2); năm bản ghi cuối và hai lần tìm trên bảng đã dựng ở `s04-08b` tiếp nối Ví dụ 12.18 (NT23). Câu trả lời của mạch: dòng "Kết luận:" của `s04-09`, với số khối của `s04-08b`.

Kiểm (I2) sau Mozart: [Mozart] $g_j=1=g$, $2^{1-1}=1$ mục. Sau Katz: [Mozart] có $g_j=1$, nhận $2^{3-1}=4$ mục (000–011); thùng [Srinivasan, El Said] cũ có $2^{3-2}=2$ mục trước khi tách, mỗi thùng mới $2^{3-3}=1$; tổng $4+1+1+1+1=8=2^3$.

#### `lec12-s04-00` — 4. Chỉ mục băm (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang (bản đóng băng v24):** "4." + "Chỉ mục băm"; dòng dẫn: "Tìm một khóa khi thùng không tràn: băm đọc 1 khối, B+-Tree 4 mức của `takes` đọc 5; băm mở rộng tách đôi thùng đầy." (25 ≤ 25, `LEAD25`); từ khóa: "băm tĩnh · thùng tràn · băm mở rộng · độ sâu toàn cục · độ sâu cục bộ".
- **Ghi chú diễn giả:** kế thừa $h_i+1$ khối của truy vấn điểm (20,5 ms trên bảng đăng ký học) và hàm băm của Bài 01; mạch đưa truy vấn điểm về 1 khối, xử lý thùng đầy bằng thùng tràn, rồi bằng tách thùng; trao cho mạch 5 giới hạn: ví dụ của mạch 5 dùng hai chỉ mục riêng, theo khoa và theo lương, mỗi chỉ mục trả lời một điều kiện (vòng 3 hàng 89).
- **Quyết định:** sửa — NT12; vòng 2 hàng 71; vòng 3 hàng 68, 89. Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 6 (dòng dẫn so 1 khối với 5 khối của B+-Tree 4 mức); rà v23.

#### `lec12-s04-01` — Băm tĩnh đọc một khối khi thùng không tràn

- **Chức năng (NT29):** câu hỏi của mạch (NT13, tiêu đề khẳng định nêu vấn đề); một lần tính $h(v)$, một khối khi thùng không tràn; chi phí $(1+c)$ khối trên ba lần tìm. Phần `takes` chuyển sang `s04-02` (giai đoạn 2). Mục tiêu: 3. Loại: cấu trúc, hình.
- **Thao tác của sinh viên:** tính $h$ của ba mã, theo ba đường tìm trên hình, đếm khối mỗi đường.
- **Đối tượng trung tâm:** băm tĩnh 8 thùng trên mã giảng viên.
- **Dữ kiện, ký hiệu kế thừa:** 12 mã của bảng giảng viên; $t_S$, $t_T$ và màu `term-a`, `term-b`; hàm băm của `s01-02`.
- **Sản phẩm học tập:** số khối $1+c$ của một lần tìm và lý do 15151, 98345 cùng thùng mà khác số khối.
- **Bằng chứng:** `s04-02` thay số trên `takes`; Bài tập 12.12 (bài tập củng cố).
- **Tiêu đề:** câu khẳng định 10 âm tiết nêu vấn đề của mạch (NT13, E1 = B); trang có dòng định nghĩa, chỗ lệch NT16 có chủ đích ghi ở mục 12.
- **Hình:** `static-hash-id-slide.svg` (mục 5; giai đoạn 2 thêm đường 15151): tám thùng, thùng 5 nối thùng tràn, thùng 4 rỗng; ba đường tìm "22222: 1 khối", "15151: 1 khối", "98345: 2 khối"; nhãn hàm băm "tổng chữ số mod 8".
- **Mặt trang (bản đóng băng v32):**
  - "**Định nghĩa.** Băm tĩnh: $n_B$ thùng cố định; thùng đầy nối $c$ thùng tràn (overflow bucket)."
  - "Khóa không có hay khóa lặp: phải đọc cả chuỗi."
  - hình `static-hash-id-slide.svg`
  - hiển thị (không đếm): $\begin{gathered}h(98345)=(9+8+3+4+5)\bmod8=29\bmod8=5\\ 22222\colon\ 1\cdot(\tB{4}+\tA{0{,}1})=4{,}1\ \text{ms}\\ 98345\colon\ (1+\underbrace{1}_{c})(\tB{4}+\tA{0{,}1})=8{,}2\ \text{ms}\end{gathered}$
- **Số đếm:** 26 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Định nghĩa 12.23, Thuật toán 12.24, Ví dụ 12.15, Mệnh đề 12.25.
- **Ghi chú diễn giả (v24, ý chính):** $h$ là tổng chữ số của mã, lấy dư cho 8: $h(22222)=2$, $h(15151)=h(33456)=h(58583)=h(98345)=5$; thùng 5 nhận bốn mã nên nối một thùng tràn, dù thùng 4 rỗng. Thuật toán 12.24 trả mọi bản ghi có $A=v$ nên đọc hết chuỗi: tìm 15151 và tìm 98345 cùng đọc 2 khối, 8,2 ms, dù 15151 ở thùng chính; tìm 22222 đọc 1 khối, 4,1 ms. Thùng không tràn thì một lần tìm đọc 1 khối, so với 5 khối của B+-Tree 4 mức trên `takes`. Băm không giữ thứ tự khóa: truy vấn khoảng rộng đọc mọi thùng.
- **Số liệu tính lại:** $h(22222)=10\bmod8=2$; $h(15151)=13\bmod8=5$; $h(33456)=21\bmod8=5$; $h(58583)=29\bmod8=5$; $h(98345)=29\bmod8=5$; thùng 5 = [15151, 33456] + tràn [58583, 98345].
- **Quyết định:** sửa — NT30, NT13; vòng 2 hàng 61, 62, 63; vòng 3 hàng 57, 58, 60; giai đoạn 2 (kế hoạch mục 4.3): tách `takes` sang `s04-02`, thêm đường tìm 15151 (Codex mạch 4 vòng 6: hình ba lần tìm 22222, 15151, 98345; Ý đồ 8). Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 10 (cỡ chữ nhãn). Hàng 1 bác (NT3): 15151 vẫn đọc 2 khối vì Thuật toán 12.24 trả mọi bản ghi có $A=v$ và đọc cả chuỗi (Mệnh đề 12.25(b): $1+c$); lý do ở nhãn "đọc cả chuỗi" và ghi chú diễn giả; đề xuất dừng sớm cho khóa chính chờ tác giả (mục 14). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 1 (dòng "Tra cứu lấy mọi bản ghi khớp, nên đọc cả chuỗi." thay dòng dữ kiện; lý do 15151 đọc 2 khối nằm trên mặt trang). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 4 hàng 1 (bỏ 15151 khỏi dòng công thức, nhãn và đường tìm đậm của hình: Ví dụ 12.15 chỉ tra 22222 và 98345; dòng "đọc cả chuỗi" giữ). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 1 ("Khóa không có hay khóa lặp: phải đọc cả chuỗi." thay câu quy ước; điều phối viên duyệt, đề nghị ghi lý do vào Thuật toán 12.24). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 4 hàng 2 (nhãn "chưa thấy: đọc tiếp" thay "đọc cả chuỗi" trên lần tìm 98345).

#### `lec12-s04-02` — Băm tĩnh cho bảng đăng ký học

- **Chức năng:** thay số băm tĩnh trên `takes`: vì sao chọn 480 thùng, tải trung bình 20,8 < 25; bảng tăng mười lần thì chuỗi tràn khoảng 9 khối, 36,9 ms, bằng tìm nhị phân của mạch 2. Tạo nhu cầu của băm mở rộng. Mục tiêu: 3. Loại: chi phí, chữ.
- **Thao tác của sinh viên:** tính $n_B$ từ $n_r$, $f_r$, $d$; tính tải trung bình trước và sau khi bảng tăng; đổi số khối thành ms.
- **Đối tượng trung tâm:** bảng đăng ký học `takes` dưới băm tĩnh 480 thùng.
- **Dữ kiện, ký hiệu kế thừa:** $n_r=10\,000$, $f_r=25$ (`s01-02`); $(1+c)(t_S+t_T)$ của `s04-01`; 36,9 ms của `s02-06b`.
- **Kiến thức đầu vào:** băm đều, tải kỳ vọng $N_k/n_B$ (`s01-02`).
- **Sản phẩm học tập:** cách chọn $n_B$ và giới hạn của số thùng cố định khi bảng tăng.
- **Bằng chứng:** câu tự kiểm 1 của Tóm tắt (so sánh B+-Tree, băm tĩnh 480 thùng, băm mở rộng khi bảng tăng mười lần); `s06-01`.
- **Tiêu đề:** cụm danh từ (NT16).
- **Mặt trang (bản đóng băng v32):**
  - "Dự phòng $d=0{,}2$: thêm 20% số thùng."
  - hiển thị (không đếm): $\begin{aligned}n_B&=(\underbrace{10\,000}_{n_r}/\underbrace{25}_{f_r})(1+\underbrace{0{,}2}_{d})=480\\ 10\,000/480&\approx20{,}8<25\end{aligned}$
  - "Bảng tăng lên $100\,000$ bản ghi; thùng tải trung bình, tra khóa không có:"
  - hiển thị (không đếm): $\begin{aligned}100\,000/480&\approx208{,}3\\ \lceil208{,}3/25\rceil&=9=1+\underbrace{8}_{c}\\ 9\,(\tB{4}+\tA{0{,}1})&=36{,}9\ \text{ms}>10\ \text{ms}\end{aligned}$
  - "**Kết luận:** thùng cố định, chuỗi tràn dài theo bảng; băm lại cả tệp phải đọc, ghi mọi khối."
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** ghi chú §3.1 (Mệnh đề 12.25, Ví dụ 12.16); câu tự kiểm 1 của Tóm tắt.
- **Ghi chú diễn giả:** Mệnh đề 12.25: băm đều thì mỗi thùng chứa kỳ vọng $f_r/(1+d)=25/1{,}2\approx20{,}8$ bản ghi, dưới sức chứa 25. Bảng tăng gấp mười mà giữ 480 thùng: theo tải trung bình mỗi thùng nhận khoảng 208,3 bản ghi, chuỗi khoảng 9 khối, mỗi khối một lần định vị, 36,9 ms, bằng 9 lần đọc của tìm nhị phân ở mạch 2. Băm mở rộng tách thùng đầy thay cho nối chuỗi.
- **Số liệu tính lại:** $10\,000/25=400$; $400\cdot1{,}2=480$; $10\,000/480=20{,}83$; $25/1{,}2=20{,}83$; $100\,000/480=208{,}33$; $208{,}33/25=8{,}33$, trần 9; $9\cdot4{,}1=36{,}9$.
- **Quyết định:** thêm — giai đoạn 2, E1; Codex mạch 4 vòng 5–6 (tách ví dụ `takes` ra trang riêng, giải thích hệ số 1,2; Ý đồ 8: vì sao cần băm mở rộng). Dùng lại id `s04-02` của trang chi phí cũ đã gộp vào `s04-01` ở vòng 1. Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 7 ("Bảng tăng lên $100\,000$ bản ghi; tải trung bình:"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 3 ("thùng tải trung bình, đọc cả chuỗi"; $36{,}9>10$ ms). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 4 hàng 2 ("Kết luận:" thêm "băm lại cả tệp phải đọc, ghi mọi khối", ghi chú dòng 800). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 2 ("tra khóa không có" thay "đọc cả chuỗi": 36,9 ms là lần tìm không thấy).

#### `lec12-s04-03` — Ví dụ: băm mở rộng theo khoa, ba lần chèn đầu

- **Chức năng:** ý tưởng dùng thêm bit, chạy trên ba bản ghi đầu. Mục tiêu: 3. Loại: trạng thái trước và sau, hình.
- **Hình:** `extendable-hash-step1-slide.svg` (vẽ lại, hàng 64): hai khung "trước Mozart" ($g=0$, một thùng [Srinivasan, Wu] nhãn "chứa 2") và "sau Mozart" ($g=1$, mục 0 → [Mozart], mục 1 → [Srinivasan, Wu]); mã bốn bit đầu dưới mỗi bản ghi (1111, 1010, 0011), nhãn "4 bit đầu", bit đầu (bit quyết định ở khung sau) viền đậm (vòng 3 hàng 61); nhãn "băm theo khoa" (vòng 2 hàng 65; tên khoa dưới bản ghi chỉ khi hình còn ≤ 7 phần tử có nhãn); nhãn $g$ màu `term-c`, nhãn $g_j$ màu `term-d`. Bảng năm khoa bỏ khỏi mặt trang (mã ở dưới bản ghi; đủ năm mã ở ghi chú diễn giả).
- **Mặt trang (bản đóng băng v24):**
  - "Băm mở rộng (extendable hashing) tra bảng địa chỉ thùng (bucket address table) bằng $\tC{g}$ bit đầu của $h(v)$."
  - "Thùng đầy thì dùng thêm một bit để chia đôi."
  - hình `extendable-hash-step1-slide.svg`
- **Màu (NT32):** $g$ trên mặt trang và trên hình là hai biểu diễn của cùng đại lượng.
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.17, Hình 24.9 của DSC.
- **Ghi chú diễn giả:** bốn bit đầu: Comp. Sci. 1111, Finance 1010, History 1100, Music 0011, Physics 1001; lúc đầu $g=0$, một thùng; Srinivasan, Wu vào thùng duy nhất; Mozart tới thùng đầy: dùng thêm 1 bit, bản ghi có bit đầu 1 (Srinivasan 1111, Wu 1010) ở lại một thùng, thùng còn lại nhận bit đầu 0 và Mozart (0011). Không băm lại cả tệp: chỉ một thùng được chia. Giả định Katz (1111) tới thay Mozart: Srinivasan 1111, Wu 1010, Katz 1111 cùng bit đầu 1, nên sau lần tách thứ nhất thùng 1 vẫn đầy; bit thứ hai chia 10 [Wu] và 11 [Srinivasan, Katz] (vòng 3 hàng 54).
- **Quyết định:** sửa — NT23 (bước đầu của ví dụ), NT8 (ví dụ trước hình thức hóa); vòng 2 hàng 65 (chỉ hình); vòng 3 hàng 54 (ghi chú diễn giả), 61 (hình). Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 10, hàng 12 (nhãn "4 bit đầu, cho sẵn").

#### `lec12-s04-04` — Độ sâu toàn cục và độ sâu cục bộ

- **Chức năng:** định nghĩa vai trò của $g$ và $g_j$ trước công thức (G8, hàng 65). Mục tiêu: 3. Loại: định nghĩa, hình (vòng 4).
- **Tiêu đề:** cụm danh từ, không tiền tố "Định nghĩa:" (G32).
- **Hình (giai đoạn 2, vòng 4):** `extendable-hash-depths-slide.svg` (mục 5): bảng địa chỉ ngay sau khi nhân đôi, trước khi chèn Einstein; ô $g=2$ màu `term-c`, "2 bit tra bảng"; bốn mục 00, 01, 10, 11; 00, 01 → [Mozart 0011], 10, 11 → [Srinivasan 1111, Wu 1010], mỗi thùng ô $g_j=1$ màu `term-d`; bit đầu viền xanh lục, bit thứ hai tô nhạt; chú giải "1 bit chọn thùng", "bit tự do".
- **Mặt trang (bản đóng băng v32):**
  - "**Định nghĩa.** Độ sâu toàn cục (global depth) $g$: số bit đầu dùng để tra bảng."
  - "Độ sâu cục bộ (local depth) $g_j$: số bit đầu xác định thùng $j$."
  - hiển thị (không đếm): $[\text{Mozart}]\colon\ \tD{g_j}=\tC{g}=1\ \to\ \tD{g_j}=1<\tC{g}=2$
  - hình `extendable-hash-depths-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Định nghĩa 12.27.
- **Ghi chú diễn giả:** bảng địa chỉ thùng có $2^g$ mục, mục thứ $i$ ứng với $g$ bit đầu bằng $i$; trên hình trang trước, sau Mozart $g=1$ và cả hai thùng có $g_j=1$; $g$ thuộc cả bảng, $g_j$ thuộc từng thùng; [Mozart] một mình vẫn có $g_j=1$ dù bốn bit đầu của Mozart trùng với chính nó, vì $g_j$ là số bit tạo tiền tố của thùng, không phải số bit trùng nhau của các bản ghi.
- **Quyết định:** tách — G11, G8: định nghĩa ở trang này, ba bất biến và dòng thay số ở `s04-04b`; vòng 2 hàng 56. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 4 hàng 3 (dòng "Nhân đôi: $\tC{g}$ tăng, thùng chưa tách giữ $\tD{g_j}$." và hiển thị $[\text{Mozart}]$: $g_j=g=1\to g_j=1<g=2$; bản có hình gửi tác giả). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 4 (hình mới `extendable-hash-depths-slide.svg`: bảng $g=2$ ngay sau nhân đôi, hai thùng độ sâu 1, nhãn "2 bit tra bảng", "1 bit chọn thùng", "bit tự do"; bỏ dòng "Nhân đôi: …" của vòng 3; 39 → 30). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 4 hàng 3 (nhãn góc trên phải "sau nhân đôi, trước Einstein").

#### `lec12-s04-05` — Thuật toán: chèn vào bảng băm mở rộng

- **Chức năng:** các bước của Thuật toán 12.28. Mục tiêu: 3. Loại: quá trình, hình.
- **Hình:** `extendable-hash-insert-flow-slide.svg` (vẽ lại theo quyết định, vòng 1 hàng 68, 77; vòng 2 hàng 54, 55, 58): bản ghi chờ ở đầu sơ đồ; ô đầu "tra bảng" (vòng 3 hàng 52); "còn chỗ?" → "chèn" (điểm kết thúc 1); không → "thùng và $v$ trùng mã" → "thùng tràn" (điểm kết thúc 2, trường hợp Brandt; tính cả bản ghi mới, vòng 3 hàng 51); không → "độ sâu bằng nhau?" → có: "1 mục: nhân đôi" ("nhân đôi: thêm địa chỉ"); rồi "tách: thêm thùng" → mũi tên đậm "thử lại" về ô "tra bảng", vì sau khi tách $v$ có thể thuộc thùng kia (Thuật toán 12.28; vòng 3 hàng 52); mỗi nhãn ≤ 5 âm tiết.
- **Mặt trang (bản đóng băng v30):**
  - "**Đầu vào:** bản ghi khóa $v$."
  - "**Đầu ra:** bảng chứa $v$."
  - danh sách đánh số: "Thùng đầy, giá trị băm chưa trùng hết, $g_j=g$: nhân đôi. (hiển thị $\tC{g}\leftarrow\tC{g}+1$)"; "Tách: chia mục, bản ghi theo bit $g_j+1$. (hiển thị $\tD{g_j}\leftarrow\tD{g_j}+1$)"
  - hình `extendable-hash-insert-flow-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Thuật toán 12.28.
- **Ghi chú diễn giả:** luật dừng: mọi bản ghi của thùng và bản ghi mới trùng đủ 32 bit giá trị băm, hoặc $g_j=32$, thì nối thùng tràn; thùng có hai bản ghi trùng mã mà bản ghi mới có mã "1000" khác thì vẫn tách được (vòng 3 hàng 51); thử lại bắt đầu từ bước tra bảng; mỗi lần *thử lại* độ sâu cục bộ của thùng chứa $v$ tăng 1; bảng địa chỉ trong bộ nhớ, nhân đôi không đọc ghi khối nào; tách thùng băm lại tối đa $f_r$ bản ghi và ghi 2 thùng (Mệnh đề 12.30).
- **Quyết định:** sửa — NT30 (sơ đồ cùng trang với thuật toán); vòng 2 hàng 54, 55 (chỉ hình); vòng 3 hàng 51, 52, 53. Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 5 (bước 3 của Thuật toán 12.28 đứng trước bước nhân đôi: "Thùng đầy, băm chưa trùng hết, $g_j=g$"; rà v23 đổi "băm còn khác"), hàng 10. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 10 ("mã băm chưa trùng hết"). Giai đoạn 2, vòng 3 (Claude CLI): rà v27 (bản `471f385`): "giá trị băm" thay "mã băm" theo thuật ngữ ghi chú, "nhân đôi" bỏ "bảng".

#### `lec12-s04-06` — Ví dụ: băm mở rộng theo khoa, chèn Einstein, El Said, Gold

- **Chức năng:** chạy thuật toán, mỗi lần chèn một hàng, cột theo đúng các quyết định của sơ đồ (vòng 1 hàng 70); trạng thái giữa của lần nhân đôi bằng hình (vòng 2 hàng 59). Mục tiêu: 3. Loại: vết, bảng và hình.
- **Hình:** `extendable-hash-einstein-slide.svg` (mới, vòng 2 hàng 59): dải ba khung cho Einstein: "trước" ($g=1$, mục 1 → [Srinivasan, Wu] đầy); "sau nhân đôi" ($g=2$, mục 10, 11 cùng trỏ [Srinivasan, Wu], mục 00, 01 trỏ [Mozart]); "sau tách, thử lại" (10 → [Wu, Einstein], 11 → [Srinivasan]); nhãn $g$, $g_j$ không màu (NT32: một biểu diễn); khung 2 viền bit đầu và gạch bit thứ hai của các mã; khung 3 viền bit thứ hai ở mục và ở mã (vòng 3 hàng 56); ≤ 7 phần tử có nhãn mỗi khung. Dưới dải ba khung, hiển thị số mục trỏ tới thùng chứa Einstein: $2^{1-1}=1\ \to\ 2^{2-1}=2\ \to\ 2^{2-2}=1$ (vòng 3 hàng 56; không đếm).
- **Mặt trang (bản đóng băng v27):**
  - hình `extendable-hash-einstein-slide.svg`
  - "Thùng nhận Einstein:"
  - hiển thị (không đếm): $1\ \to\ 2\ \to\ 1$
  - bảng: Bản ghi | Mục | Đầy | $g_j$, $g$ | Bước | Kết quả
    - Einstein 1001 | 1 | có | 1, 1 | nhân đôi, tách | $g=2$
    - El Said 1100 | 11 | không | 2, 2 | chèn | 11: [Srinivasan, El Said]
    - Gold 1001 | 10 | có | 2, 2 | nhân đôi, tách | $g=3$; 100: [Einstein 1001, Gold 1001]; 101: [Wu 1010]
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.18 và lời giải bước chèn Gold.
- **Ghi chú diễn giả:** Einstein: mục 1 trỏ thùng đầy với $g_j=g$, nhân đôi thành 00, 01 (trỏ [Mozart]) và 10, 11 (cùng trỏ [Srinivasan, Wu]), tách theo bit thứ hai: Wu 1010 và Einstein 1001 sang 10, Srinivasan 1111 ở 11; El Said: mục 11 trỏ [Srinivasan], còn chỗ, chèn thẳng; Gold: nhân đôi lên $g=3$, tách theo bit thứ ba, Einstein 1001 sang 100, Wu 1010 sang 101; [Mozart] giữ $g_j=1$ qua cả hai lần nhân đôi.
- **Giai đoạn 2:** giữ dòng "Thùng nhận Einstein:"; công thức $2^{1-1}=1\to2^{2-1}=2\to2^{2-2}=1$ của bản deck đổi thành $1\ \to\ 2\ \to\ 1$, để sinh viên đếm mục trên hình (nhãn "1 mục", "2 mục", "1 mục" đã có) trước khi gặp $2^{g-g_j}$ ở (I2) trên trang kế (`s04-04b`). Số đếm không đổi.
- **Quyết định:** sửa — NT23 (mỗi lần chèn một hàng, mọi trạng thái trung gian), NT30 (trạng thái giữa); vòng 2 hàng 59, 60; vòng 3 hàng 56, 71 (dựng: kiểm đọc được ở 1600×900 và 390 px, nhóm 8 mục theo NT25). Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 10. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 16 (ô $g$ màu `term-c`, ô độ sâu màu `term-d` trên hình).

#### `lec12-s04-04b` — Bất biến của bảng địa chỉ thùng

- **Chức năng:** ba bất biến (I1)–(I3) với nhãn trên mặt trang (G11, G21); công thức trung tâm (I2), thay số trên trạng thái của `s04-03` (G10, hàng 65). Mục tiêu: 3. Loại: công thức.
- **Công thức trung tâm:** dạng (c) có màu; mục 4. Vai trò của $g$ và $g_j$ đặt ở trang ngay trước (`s04-04`), không lặp lại ở đây: lệch dạng (c) của NT31 có chủ đích, ghi ở mục 12.
- **Mặt trang (bản đóng băng v32):**
  - "**Bất biến,** mỗi thùng $j$:"
  - danh sách đánh số: "(I1) $\tD{g_j}\le\tC{g}$."; "(I2) nhận $2^{\tC{g}-\tD{g_j}}$ mục liên tiếp, chung tiền tố $\tD{g_j}$ bit."; "(I3) mọi bản ghi của thùng $j$ mang tiền tố đó."
  - hiển thị (không đếm): $[\text{Mozart}]\colon\ 2^{\tC{1}-\tD{1}}=1\to2^{\tC{2}-\tD{1}}=2\to2^{\tC{3}-\tD{1}}=4$
  - "**Trực quan.** $\tC{g}-\tD{g_j}$ bit sau tiền tố tự do: $2^{\tC{g}-\tD{g_j}}$ mục."
  - hiển thị (không đếm): $\begin{aligned}\tD{g_j}=\tC{g}\ &\Rightarrow\ 2^{\tC{g}-\tD{g_j}}=1\\ \tD{g_j}<\tC{g}\ &\Rightarrow\ 2^{\tC{g}-\tD{g_j}}\ge2\end{aligned}$
- **Màu (NT32):** công thức và dòng thay số trên cùng trang.
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Định nghĩa 12.27.
- **Ghi chú diễn giả:** (I1): một thùng không phân biệt nhiều bit hơn bảng; (I3) nói về mọi bản ghi của thùng; mục liên tiếp vì chúng cùng $g_j$ bit đầu và khác nhau ở $g-g_j$ bit sau; sau Einstein, [Mozart] có $g_j=1<g=2$ và nhận hai mục 00, 01; phản ví dụ: đổi nội dung hai thùng sau Mozart thì chỉ (I3) hỏng và tra Mozart trả không có.
- **Giai đoạn 2:** trang đứng sau `s04-06` (Codex mạch 4 vòng 6, Mạch dẫn dắt 7,5: đếm mục trên hình Einstein trước khi đọc bất biến). Ghi chú diễn giả thêm: ba số 1, 2, 1 của trang trước là $2^{g-g_j}$ với $(g,g_j)=(1,1),(2,1),(2,2)$. Mặt trang không đổi.
- **Quyết định:** thêm — G11; dùng trang dự phòng thứ nhất (quyết định của tác giả và điều phối viên, 2026-12-20); vòng 2 hàng 58; vòng 3 hàng 55. Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 11 (`ol` thành dòng thường có nhãn (I1)–(I3)). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 6 (dòng "Trực quan." nêu $g-g_j$ bit tự do cho $2^{g-g_j}$ mục). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 5 ((I2), (I3) gọi tên "tiền tố" theo Định nghĩa 12.27).

#### `lec12-s04-07` — Ví dụ: băm mở rộng theo khoa, câu hỏi

- **Chức năng:** câu hỏi dự đoán (NT33), bước kế của ví dụ. Mục tiêu: 3. Loại: trạng thái, hình.
- **Hình:** `extendable-hash-step3-slide.svg` (hàng 72): Katz chờ ngoài bảng; nhãn "chứa 2"; ô trống trong thùng còn chỗ; mục 110, 111 đặt ngang thùng chúng trỏ tới; nhãn $g$ màu `term-c`, nhãn $g_j$ màu `term-d`; không tô đường giải.
- **Mặt trang:** "Chèn Katz (1111)." (3); "**Câu hỏi:** bước nào xảy ra?" (6); `ol`: "nhân đôi bảng, $\tC{g}=4$"; "tách thùng, không nhân đôi"; "nối thùng tràn"; "chèn thẳng, thùng còn chỗ" (17).
- **Phương án và hiểu nhầm:** (1) nghĩ mọi lần tách đều nhân đôi bảng; (2) đúng, vì $g_j=2<g=3$; (3) lẫn với băm tĩnh hay với luật dừng; (4) đọc sai sức chứa 2 của thùng.
- **Số đếm:** 26 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.18, Hình 24.13–24.14 của DSC.
- **Tổ chức (chỉ ở storyboard):** chọn trong khoảng một phút.
- **Ghi chú diễn giả:** tiền tố 111 trỏ [Srinivasan, El Said]; đếm số mũi tên tới thùng đó trên hình.
- **Quyết định:** thêm — NT33.

#### `lec12-s04-08` — Ví dụ: băm mở rộng theo khoa, chèn Katz

- **Chức năng:** lời giải; kiểm (I2) trên trạng thái mới. Mục tiêu: 3. Loại: trạng thái sau thao tác, hình.
- **Hình:** `extendable-hash-step4-slide.svg`; chở hai thùng mới 110, 111 và nội dung; đường tra Mozart qua mục 001 tới [Mozart]; hai vùng "bộ nhớ" (bảng địa chỉ) và "đĩa" (thùng), làm điểm xuất phát cho `s04-09` (vòng 2 hàng 68); ngoặc mục 000–011 nhãn "2 bit tự do" cạnh đường Mozart (vòng 3 hàng 66); hai thùng mới viền đậm, các thùng giữ vị trí như hình `s04-07` (vòng 3 hàng 65).
- **Mặt trang (bản đóng băng v32):**
  - "**Lời giải:** tách thùng, không nhân đôi, vì $\tD{g_j}<\tC{g}$."
  - "Mục 110 và 111 đã có, nên chỉ chia thùng theo bit thứ ba."
  - hiển thị (không đếm): $\begin{aligned}&[\text{Srinivasan}]\colon\ 2^{\tC{3}-\tD{2}}=2\\ &\quad\to\ 2^{\tC{3}-\tD{3}}=1\\ &[\text{Mozart}]\colon\ 2^{\tC{3}-\tD{1}}=4\\ &4+1+1+1+1=8=2^{\tC{3}}\end{aligned}$
  - hình `extendable-hash-step4-slide.svg`
- **Số đếm:** 23 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Ví dụ 12.18.
- **Ghi chú diễn giả:** 110 nhận El Said (1100), 111 nhận Srinivasan (1111), cả hai $g_j=3$; thử lại: mục 111 trỏ [Srinivasan, Katz]; năm bản ghi còn lại: Califieri, Singh, Crick chèn thẳng; Brandt cùng giá trị băm với hai bản ghi Comp. Sci. nên luật dừng nối thùng tràn; Kim tách [Mozart, Crick] không nhân đôi.
- **Quyết định:** sửa — NT33 (lời giải trang kế), NT23; vòng 2 hàng 68 (chỉ hình); vòng 3 hàng 65, 66. Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 9 (đường tra trên hình theo khoa Music, không theo tên Mozart). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 4 hàng 4 (dòng $\text{Music}\colon\ 4{,}1\ \text{ms}<36{,}9\ \text{ms}$; phần $g\ge12$ bác, NT3). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 3 (bỏ dòng "Music: 4,1 < 36,9" của vòng 3: so hai bảng khác nhau).

#### `lec12-s04-08b` — Ví dụ: băm mở rộng theo khoa, trạng thái cuối

- **Chức năng:** chèn năm bản ghi cuối của Ví dụ 12.18: trường hợp trùng toàn bộ mã băm (luật dừng, thùng tràn) và tách không nhân đôi; truy vấn trên bảng đã dựng, nối với "băm đọc 1 khối" của dòng dẫn `s04-00`. Mục tiêu: 3. Loại: trạng thái, hình.
- **Thao tác của sinh viên:** với Brandt và Kim, so $g_j$ với $g$, quyết bước của Thuật toán 12.28; đếm mục mỗi thùng, kiểm tổng 8; đếm khối của hai lần tìm theo khoa.
- **Đối tượng trung tâm:** bảng địa chỉ $g=3$, tám mục, sáu thùng.
- **Dữ kiện, ký hiệu kế thừa:** trạng thái sau Katz của `s04-08`; mã bốn bit của năm khoa (`s04-03`, bảng dữ kiện đầu mạch); (I2) của `s04-04b`; sơ đồ bước của `s04-05`.
- **Kiến thức đầu vào:** Thuật toán 12.28, bước 3 (luật dừng), 4 (nhân đôi), 5 (tách).
- **Sản phẩm học tập:** phân biệt ba lối ra của một thùng đầy: nhân đôi rồi tách, chỉ tách, nối thùng tràn.
- **Bằng chứng:** Bài tập 12.11 trên lớp (`s07-04` … `s07-05b`); câu tự kiểm 2 của ghi chú §3.2 (chèn Music).
- **Tiêu đề:** cùng mẫu với các trang ví dụ của mạch.
- **Hình:** `extendable-hash-final-slide.svg` (mục 5): $g=3$, tám mục, sáu thùng với $g_j$; [Kim] nhãn "mới tách"; thùng tràn [Brandt]; đường tìm Physics và Comp. Sci. hai màu.
- **Mặt trang (bản đóng băng v32):**
  - danh sách: "Brandt: ba bản ghi Comp. Sci. cùng giá trị băm 32 bit: nối thùng tràn."; "Kim: $\tD{g_j}<\tC{g}$, 4 mục chia đôi theo bit 2."
  - "Thứ tự chèn sau Katz:"
  - hiển thị (không đếm): $\begin{aligned}&\text{Califieri}\to110,\ \text{Singh}\to101\\ &\text{Crick}\to001,\ \text{Brandt}\to111\\ &\text{Kim}\to010\colon\,0\boxed{0}11\mid0\boxed{1}00\\ &\underbrace{2}_{[\text{Mozart},\,\text{Crick}]}+\underbrace{2}_{[\text{Kim}]}\\ &+1+1+1+1=8=2^{\tC{3}}\end{aligned}$
  - hình `extendable-hash-final-slide.svg`
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §3.2 (Thuật toán 12.28, Ví dụ 12.18, năm bản ghi còn lại, Hình extendable-hash-final, Mệnh đề 12.30, câu tự kiểm 2).
- **Ghi chú diễn giả (v24, ý chính):** Califieri (1100), Singh (1010), Crick (0010) chèn thẳng. Brandt (1111) tới thùng 111 đầy; Srinivasan, Katz, Brandt cùng giá trị băm 32 bit, tách không chia được, luật dừng nối thùng tràn. Kim (0100) tới [Mozart, Crick] có $g_j=1<g=3$: tách theo bit 2, 00 giữ [Mozart, Crick], 01 nhận [Kim], cả hai $g_j=2$, $2^{3-2}=2$ mục. Tìm Music (0011): mục 001, 1 khối, Crick (Biology) bị bỏ khi đối chiếu khoa; Physics: mục 100, 1 khối; Comp. Sci.: mục 111, thùng chính rồi thùng tràn, 2 khối. Tự thử: chèn Music nữa thì nhân đôi lên $g=4$ rồi tách.
- **Số liệu tính lại:** mã bốn bit (Ví dụ 12.17): Biology 0010, Comp. Sci. 1111, Elec. Eng. 0100, Finance 1010, History 1100, Music 0011, Physics 1001; mục mỗi thùng $2^{3-g_j}$: 2 cho hai thùng $g_j=2$, 1 cho bốn thùng $g_j=3$; $2+2+4=8=2^3$.
- **Quyết định:** thêm — giai đoạn 2, E1; Codex mạch 4 vòng 6 (Mạch dẫn dắt 7,5, Hiểu trực quan 8,5: ví dụ trùng toàn bộ mã băm và tách nhiều lần; một truy vấn trọn vẹn trên bảng đã dựng). NT23: tiếp nối Ví dụ 12.18. Đảo quyết định A7 (hình Brandt, NT29) của vòng storyboard 3, theo E1: trạng thái Brandt nay đã chạy trên trang. Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 2 (nhãn "Music", "bỏ Crick"), hàng 3 ("Kim: $g_j<g$, tách theo bit 2", bit 2 in đậm trên hình), hàng 4 (thứ tự chèn và mã ba bit trong hiển thị), hàng 10; biên tập viên bỏ dòng ba lần tìm (hình đã có, tránh chạm chân trang); tìm Music, Physics, Comp. Sci. ở ghi chú diễn giả (rà v23). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 12 (trạng thái trước Kim: 4 mục chia đôi theo bit 2; dòng "Thứ tự chèn sau Katz:" trước dãy mã); "mã băm" thay "giá trị băm". Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 4 hàng 5 (dòng Kim thêm $0\mathbf{0}11\mid0\mathbf{1}00$: bit 2 chia Mozart và Kim; khung hình "trước Kim" bác); rà v27: "giá trị băm". Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 7 (khung "trước Kim" trên hình; nhãn "mới tách: rỗng", "thử lại: Kim"); rà v30: bit 2 đóng khung bằng `\boxed`.

#### `lec12-s04-09` — Ý tưởng chứng minh: bất biến của băm mở rộng

- **Chức năng:** vì sao tra cứu theo $g$ bit đầu luôn tới đúng thùng; trả lời câu hỏi của mạch (NT13, G11, G17, hàng 75). Giai đoạn 2: hai bước nhân đôi và tách vẽ thành hình trên ví dụ Einstein. Mục tiêu: 3. Loại: chứng minh, hình.
- **Thao tác của sinh viên:** trên hai ô của hình, đếm mục trỏ mỗi thùng trước và sau, đối chiếu với (3), (4) của khối hiển thị; kiểm mỗi bản ghi đi theo đúng bit của mục.
- **Đối tượng trung tâm:** ba bất biến (I1)–(I3) qua bốn loại bước.
- **Dữ kiện, ký hiệu kế thừa:** (I1)–(I3) của `s04-04b`; trạng thái Einstein của `s04-06`; màu `term-c` cho $g$, `term-d` cho $g_j$.
- **Kiến thức đầu vào:** quy nạp theo số bước; Thuật toán 12.28.
- **Sản phẩm học tập:** lý do mỗi bước giữ (I1)–(I3), và từ đó tra bảng chỉ đúng thùng.
- **Bằng chứng:** câu 3 của `s06-06`; Bài tập 12.11 trên lớp, kiểm (I2) bằng số mục.
- **Hình:** `extendable-hash-proof-slide.svg` (mục 5): ô (3) "nhân đôi" (mục 1 thành 10, 11 cùng trỏ một thùng, "1 mục", "2 mục"); ô (4) "tách" (thùng tạm chia theo bit thứ 2, "cùng bit", "mỗi thùng 1 mục").
- **Mặt trang (bản đóng băng v38):**
  - "Khởi tạo: $\tC{g}=0$, một thùng."
  - "Chèn, nối tràn: giữ mục; bản ghi đúng tiền tố."
  - hiển thị (không đếm): $\begin{aligned}&2^{\tC{0}-\tD{0}}=1\\ &\tD{g_j}<\tC{g}\ \Rightarrow\ \tD{g_j}+1\le\tC{g}\\ &2^{(\tC{g}+1)-\tD{g_j}}=2\cdot2^{\tC{g}-\tD{g_j}}&&(3)\\ &2^{\tC{g}-(\tD{g_j}+1)}=\tfrac12\,2^{\tC{g}-\tD{g_j}}&&(4)\end{aligned}$
  - "**Kết luận:** chỉ chèn, (I1)–(I3) đúng; theo (I3), (I2), tra $h(v)$ tới thùng chứa $v$."
  - hình `extendable-hash-proof-slide.svg`
  - hiển thị (không đếm): $\begin{gathered}\texttt{takes}\colon\ \underbrace{100\,000}_{n_r}/\underbrace{25}_{f_r}=4\,000\\ \textstyle\sum_j2^{\tC{g}-\tD{g_j}}=2^{\tC{g}}\ge4\,000\ \Rightarrow\ \tC{g}\ge12\\ c=0\colon\ 1\cdot4{,}1<9\cdot4{,}1=36{,}9\ \text{ms}\end{gathered}$
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Mệnh đề 12.29, chứng minh; Mệnh đề 12.30.
- **Ghi chú diễn giả (v24, ý chính):** quy nạp theo số bước từ $g=0$, một mục, một thùng rỗng $g_j=0$. Chèn thẳng hay nối thùng tràn không đổi mục, bản ghi mới mang đúng tiền tố, (I3) giữ. Nhân đôi: mỗi mục cũ thành hai mục cùng trỏ thùng cũ, dòng (3), ô trái của hình. Tách chỉ chạy khi $g_j<g$, nên (I1) giữ và theo (I2) có $2^{g-g_j}\ge2$ mục liên tiếp; nửa đầu bit $g_j+1$ bằng 0, nửa sau bằng 1, bản ghi chia theo cùng bit (ô phải: Wu sang 10, Srinivasan sang 11, rồi Einstein thử lại và vào 10); mỗi thùng còn $2^{g-g_j-1}$ mục, dòng (4). Bản ghi nằm trong thùng tra được hoặc chuỗi tràn của thùng đó (Brandt). Thùng không tràn, bảng trong bộ nhớ: 1 khối (Mệnh đề 12.30).
- **Số liệu tính lại:** Srinivasan 1111, Wu 1010, Einstein 1001: bit thứ hai lần lượt 1, 0, 0; $2^{2-1}=2$, $2^{2-2}=1$.
- **Quyết định:** sửa — NT6 (kết quả chính), NT13; vòng 2 hàng 69, 70; vòng 3 hàng 67; giai đoạn 2 (kế hoạch mục 4.3): thành trang có hình (Codex mạch 4 vòng 6, Cân bằng 8, Trực quan hóa 8: hình nhân đôi, tách cho chứng minh). Giai đoạn 2, vòng 1: `triage-gd2-v1-m4` hàng 8 ("Kết luận: chỉ chèn thì (I1)–(I3) đúng; tra bảng tới thùng chứa bản ghi."; khởi tạo $2^{0-0}=1$); rà v20 (ô (4) chia [Srinivasan, Wu] rồi thử lại Einstein); rà v23 (chuỗi tràn chỉ ở ghi chú diễn giả). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 4 hàng 14 ("Kết luận:" nêu bước suy ra: theo (I3), (I2), tra $h(v)$ tới thùng chứa $v$); "giữ mục" thay "không đổi mục". Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 4 hàng 6 (nhãn "liền nhau" ở ô (3), "nửa đầu", "nửa sau" ở ô (4), Mệnh đề 12.29). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 4 hàng 3 (dòng $\texttt{takes}\colon\,4{,}1<36{,}9$ ms, cùng bảng với `s04-02`), hàng 6 (nhãn "tiền tố 1", "tiền tố 10", "tiền tố 11"). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 4 hàng 1 (dòng `takes` rời khối chứng minh; khối mới dưới hình, theo Mệnh đề 12.30: $100\,000/25=4\,000$, $2^{g}\ge4\,000\Rightarrow g\ge12$, $c=0\colon\ 4{,}1<36{,}9$ ms; điều phối viên duyệt số suy ra $g\ge12$, mục 9, 13, 14 R18; biên tập viên đặt khối dưới hình vì chạm chân trang); 30 → 30. Bản v36: ngoặc $n_r$, $f_r$ dưới $100\,000$ và $25$; 30 → 30. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 4 hàng 1 (D1: $\textstyle\sum_j2^{g-g_j}=2^{g}\ge4\,000$, (I2) cộng trên mọi thùng, cùng dạng $4+1+1+1+1=8=2^3$ của `s04-08`), hàng 2 (D2: $c=0\colon\ 1\cdot4{,}1<9\cdot4{,}1=36{,}9$ ms, 9 khối của chuỗi băm tĩnh ở `s04-02`); 30 → 30.

### Mạch 5 — Bitmap Index và chỉ mục đảo (`#/5`, `lec-12-topic-12` … `-14`)

**Trạng thái (2026-12-22): hết sáu lượt (E4).** Ba chu kỳ (sáu lượt chấm Claude CLI) đã xong; lần sửa cuối theo `triage-gd2-v6-m4567.md` ở bản v38, không chấm lại. M5 còn mọi tiêu chí 8,5 trừ Liên kết 9; lý do và chỗ chặn ở mục 14, "Còn thiếu sau sáu lượt".

Câu hỏi của mạch (hàng 79): kết hợp tập kết quả của nhiều điều kiện hay nhiều từ khóa thế nào mà không đọc lại bản ghi? Câu hỏi có trên `s05-01` (tiêu đề khẳng định nêu vấn đề, NT13); câu trả lời ở dòng "Kết luận:" của `s05-10` (giai đoạn 2; trước đó `s05-09`, bài toán tổng quát của hai phép trộn, G18). Thứ tự sau giai đoạn 2 (11 trang, 22 phút): `s05-00` … `s05-09`, **`s05-10`**. Ví dụ của mạch: ba truy vấn bitmap trên bảng giảng viên (Ví dụ 12.21), câu (a), (b) đủ bước trên `s05-02`, `s05-03`; câu (c) thành bảng bit của `s05-04`. Ví dụ 12.19 (Finance và lương 80 000) là bảng bit mở mạch; ba tài liệu (Ví dụ 12.22, 12.23) là dữ kiện, hình vết và dòng thay số của phép trộn.

Bảng bit (hàng 81): mỗi bit một ô, tiêu đề cột là số bản ghi 1–12, vạch đứng sau mỗi 3 cột (ranh giới khối, $f_r=3$), cột giữ nguyên vị trí qua `s05-01` … `s05-04`; kiểm 13 cột ở 390 px (dự phòng: chuỗi bit đơn cách nhóm ba).

Bitmap đã tính lại (bản ghi 1–12 theo `ID`): Comp. Sci. `100000100010`; Physics `000101000000`; Finance `010000001000`; lương từ 80 000 `010101001011`; lương đúng 80 000 `000000001001`. (a) OR `100101100010` (1, 4, 6, 7, 11); (b) AND `000101000010` (4, 6, 11: Einstein, Gold, Brandt); (c) $E$ sau khi xóa bản ghi 4 `111011111111`, bù Comp. Sci. `011111011101`, AND `011011011101`, 8 bản ghi.

#### `lec12-s05-00` — 5. Bitmap Index và chỉ mục đảo (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang (bản đóng băng v27):** "5." + "Bitmap Index và chỉ mục đảo"; dòng dẫn: "Bitmap và danh sách đảo kết hợp điều kiện trước khi đọc bảng; kết quả ít khối thì chỉ đọc các khối đó." (23 ≤ 25, `LEAD25`); từ khóa: "bitmap · bitmap tồn tại · chỉ mục đảo · trộn danh sách".
- **Ghi chú diễn giả:** kế thừa: ví dụ dùng hai chỉ mục riêng, theo khoa và theo lương (B+-Tree hay chỉ mục băm), mỗi chỉ mục trả tập con trỏ cho một điều kiện; nhiều điều kiện thì phải kết hợp các tập đó (vòng 1 hàng 79; vòng 3 hàng 89); mạch dùng một hàng bit cho mỗi giá trị và một danh sách đã xếp cho mỗi từ khóa; trao cho mạch 6 hai cấu trúc với giả thiết của chúng (ít giá trị; danh sách lưu liền nhau).
- **Quyết định:** sửa — NT12; vòng 2 hàng 74; vòng 3 hàng 88, 89. Giai đoạn 2, vòng 1: mặt trang theo v24 (đợt B). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 1 (dòng dẫn: kết hợp điều kiện trước khi đọc bảng; kết quả ít khối thì chỉ đọc các khối đó).

#### `lec12-s05-01` — Hai điều kiện thành một phép AND trên bitmap

- **Chức năng (NT29):** câu hỏi của mạch (NT13); tình huống bằng bảng bit (G25, hàng 80) và định nghĩa đủ điều kiện (G6). Mục tiêu: 4. Loại: định nghĩa, bảng bit.
- **Tiêu đề:** câu khẳng định 11 âm tiết nêu vấn đề của mạch (NT13, E1 = B). G25 đề nghị tiêu đề cụm danh từ "Bitmap và Bitmap Index"; giữ câu khẳng định vì NT13 cần câu nêu vấn đề ở trang nội dung đầu (lệch NT16 có chủ đích, mục 12).
- **Mặt trang (bản đóng băng v24):**
  - bảng: 1 2 3 4 5 6 7 8 9 10 11 12
    - Finance (2, 9): `010000001000`
    - lương = 80 000 (9, 12): `000000001001`
    - AND: `000000001000`
    - hàng chân bảng: "Singh" dưới cột 9
  - hiển thị (không đếm): $\underbrace{B_{\text{Finance}}[9]=1,\quad B_{80\,000}[9]=1}_{\text{Singh}}$
  - `div.box`:
    - "**Định nghĩa.** Bản ghi đánh số liên tiếp $1,\ldots,n_r$. Bit $j$ của bitmap $B_a$ bằng 1 khi và chỉ khi bản ghi $j$ tồn tại, có thuộc tính $A=a$."
  - "Bitmap Index (chỉ mục bitmap): mọi $B_a$."
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Ví dụ 12.19, Định nghĩa 12.32.
- **Ghi chú diễn giả:** Finance gồm bản ghi 2, 9; lương đúng 80 000 gồm bản ghi 9, 12; AND chỉ còn bản ghi 9 (Singh); số thứ tự cho số khối và vị trí trong khối, nên chỉ đọc khối chứa bản ghi 9; hai chỉ mục thông thường phải lấy hai tập con trỏ rồi giao; "tồn tại" là lý do phép NOT ở trang sau cần bitmap tồn tại; biến thể một bit cho mỗi khối hỏng: Comp. Sci. AND lương từ 80 000 trên khối cho `1011`, ba khối, trong khi theo bản ghi chỉ còn Brandt.
- **Quyết định:** sửa — G6, G25, vòng 1 hàng 80, 81 (bit thành bảng, định nghĩa đủ điều kiện); vòng 2 hàng 75, 77; vòng 3 hàng 80 (viền cột). Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s05-02` — Ví dụ: ba truy vấn bitmap trên bảng giảng viên

- **Chức năng:** dữ kiện, câu (a), câu hỏi dự đoán (b) (NT33: đòi một con số). Mục tiêu: 4. Loại: bảng bit.
- **Mặt trang (bản đóng băng v27):**
  - bảng: Bitmap: 1 2 3 4 5 6 7 8 9 10 11 12 $\Sigma$
    - Comp. Sci.: `100000100010`
    - Physics: `000101000000`
    - (a) Comp. Sci. OR Physics: 1 0 0 1 0 1 1 0 0 0 1 0 5
    - Lương (nghìn): 65 90 40 95 60 87 75 62 80 72 92 80
    - lương từ 80 000: `010101001011`
  - "**Câu hỏi:** (b) thêm điều kiện lương từ 80 000; còn bao nhiêu bản ghi?"
- **Đáp số sai thường gặp (NT33, câu hỏi đòi con số):** 5 (đếm kết quả (a), quên AND); 6 (đếm hàng lương).
- **Số đếm:** 28 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Ví dụ 12.20, 12.21(a).
- **Tổ chức (chỉ ở storyboard):** mỗi sinh viên ghi con số trong khoảng một phút.
- **Ghi chú diễn giả:** (a) là Comp. Sci. OR Physics, OR từng bit cho các bản ghi 1, 4, 6, 7, 11; mỗi vị trí có đúng một bit 1 trong bảy bitmap khoa; cột trái là bản ghi 1.
- **Quyết định:** sửa — NT23, NT33, NT30 (bảng bit); vòng 2 hàng 77 (nhãn hàng); vòng 3 hàng 82. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 2 (hàng "Lương (nghìn)" trong bảng bit; bỏ "(lập sẵn)").

#### `lec12-s05-03` — Ví dụ: ba truy vấn bitmap trên bảng giảng viên, lời giải (b)

- **Chức năng:** lời giải câu hỏi; truy vấn nhiều điều kiện không đọc bản ghi thừa. Mục tiêu: 4. Loại: bảng bit.
- **Mặt trang (bản đóng băng v30):**
  - bảng: 1 2 3 4 5 6 7 8 9 10 11 12
    - (a): `100101100010`
    - lương từ 80 000: `010101001011`
    - (b): (a) AND lương: `000101000010`
    - khối | 1 | 2 | 3 | 4
  - "**Lời giải:** 3."
  - "**Diễn giải:** đếm bit không đọc bảng; lấy tên đọc khối 2, 4, chậm hơn quét cả 4 khối."
  - "takes: tối đa 10 khối rời thì nhanh hơn quét."
  - hiển thị (không đếm): $\begin{aligned}&2\,(\tB{4}+\tA{0{,}1})=8{,}2\ \text{ms}>4{,}4\ \text{ms}=\tB{4}+4\cdot\tA{0{,}1}\\ &\texttt{takes}\colon\ 10\,(\tB{4}+\tA{0{,}1})=41<44=\tB{4}+400\cdot\tA{0{,}1}\\ &11\,(\tB{4}+\tA{0{,}1})=45{,}1>44\end{aligned}$
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Ví dụ 12.21(b) và lời giải.
- **Ghi chú diễn giả:** bit 4, 6, 11 là Einstein, Gold, Brandt; đếm số bit 1 cho câu trả lời mà không đọc khối nào; lấy tên thì đọc khối 2 (Einstein, Gold) và khối 4 (Brandt), 2 khối thay cho 4; vạch đứng sau mỗi 3 cột của bảng là ranh giới khối.
- **Quyết định:** sửa — NT33 (lời giải trang kế), NT23; vòng 2 hàng 79; vòng 3 hàng 85 (tên ba giảng viên dưới cột bác: +3, trang 33). Giai đoạn 2, vòng 1: `triage-gd2-v1-m5` hàng 8 (dòng $8{,}2>4{,}4$: đọc riêng hai khối chậm hơn quét bốn khối). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 1 ("Diễn giải:" nêu đọc khối 2, 4 chậm hơn quét cả 4 khối; dòng `takes` $10\cdot4{,}1=41<44$, $11\cdot4{,}1=45{,}1>44$, điều phối viên duyệt là dòng thay số); rà v24 nhẹ. Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 5 hàng 9 (dòng "takes: tối đa 10 khối rời thì nhanh hơn quét.", điều phối viên duyệt; $10\cdot4{,}1=41<44<45{,}1$).

#### `lec12-s05-04` — Thuật toán: phép toán trên bitmap

- **Chức năng:** AND, OR, NOT trên từ máy; vì sao NOT cần bitmap tồn tại, trên bảng bit của câu (c) (G9, hàng 84). Mục tiêu: 4. Loại: thuật toán, bảng bit.
- **Mặt trang (bản đóng băng v32):**
  - "Bitmap tồn tại (existence bitmap) $E$: $n_r$ vị trí; xóa bản ghi 4 thì $E[4]=0$, $n_r$ giữ nguyên."
  - danh sách đánh số: "AND, OR: từng từ máy."; "NOT $B_a$: bù từng từ, AND $E$."
  - bảng: 1 2 3 4 5 6 7 8 9 10 11 12 $\Sigma$
    - Comp. Sci.: `100000100010`
    - bù: 0 1 1 1 1 1 0 1 1 1 0 1 9
    - $E$: `111011111111`
    - (c) không Comp. Sci.: 0 1 1 0 1 1 0 1 1 1 0 1 8
    - hàng chân bảng: "đã xóa" dưới cột 4
- **Số đếm:** 39 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Định nghĩa 12.32 ($E$), Thuật toán 12.33, Ví dụ 12.21(c).
- **Ghi chú diễn giả:** Đầu vào: hai bitmap $n_r$ bit chia thành $\lceil n_r/w\rceil$ từ, cùng cách đánh số; tính đúng: phép trên từ máy đúng trên từng vị trí bit; bản ghi bị xóa có bit 0 trong mọi bitmap, thành 1 sau phép bù, nên phải AND với $E$; không AND với $E$ thì Einstein đã xóa bị đếm, 9 thay cho 8; giả thiết: thuộc tính khoa không có giá trị rỗng (NULL); nếu có, phép NOT còn phải loại $B_{\text{null}}$ (Thuật toán 12.33).
- **Quyết định:** sửa — G9 (bảng bit thay dòng chữ), chu trình rút gọn (mục 0); vòng 2 hàng 80; vòng 3 hàng 84. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 4 (hàng (c) "không Comp. Sci."; "Xóa bản ghi 4"). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 5 hàng 3 (một dòng: "mỗi vị trí một bit; xóa bản ghi 4 thì $E[4]=0$", ghi chú dòng 1218). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 5 hàng 3 ("$E$: $n_r$ vị trí; … $n_r$ giữ nguyên").

#### `lec12-s05-05` — Chi phí: phép toán trên bitmap

- **Chức năng:** số phép toán, kích thước, giới hạn của bitmap (G7, hàng 85, 86). Mục tiêu: 4. Loại: bảng chi phí.
- **Công thức trung tâm:** dạng (d); mục 4.
- **Mặt trang (bản đóng băng v35):**
  - "**Mô hình:** một phép trên từ máy $w$ bit là một phép toán."
  - bảng: Bước | Số lần | Phép toán mỗi lần | Đóng góp
    - AND, OR trên một từ | $\lceil n_r/w\rceil$ | 1 | $\lceil n_r/w\rceil$
    - NOT: bù rồi AND với $E$ | $\lceil n_r/w\rceil$ | 2 | $2\lceil n_r/w\rceil$
  - hiển thị (không đếm): $\begin{gathered} w=32,\ n_r=12\colon\ \lceil12/32\rceil=1\\[-4pt] E=1110\,1111\,1111\,\underbrace{0\cdots0}_{20}\\ j>12\colon\ \overline{B}[j]\wedge E[j]=1\wedge0=0\end{gathered}$
  - hiển thị (không đếm): $\begin{gathered} n_r=10\,000=312\cdot32+16\\[-4pt] \lceil10\,000/32\rceil=313\\[-4pt] \text{NOT}\colon\ 2\cdot313=626\end{gathered}$
  - "**Trực quan.** Mỗi phép xử lý tối đa $w$ vị trí."
  - "$m$ bản ghi (tài liệu) khớp: danh sách định danh 64 bit gọn hơn khi $64m<n_r$."
  - hiển thị (không đếm): $\begin{aligned}&n_r=10\,000\colon\ m\le156\\ &64\cdot156=9\,984<10\,000\\ &64\cdot157=10\,048>10\,000\\ &m=10\colon\ 640<10\,000\\ &m=1\,000\colon\ 64\,000>10\,000\end{aligned}$
- **Số đếm:** 59 (`deck_lint.py --counts`, bản đóng băng v40; trần 60, bảng chi phí NT-DSFA-7; `deck_lint.py` báo `SYLL40`, ngoại lệ đã biết (mục 11)).
- **Nguồn:** Mệnh đề 12.34, Thuật toán 12.33 (bước NOT), Nhận xét 12.35.
- **Ghi chú diễn giả:** Bitmap Index trên thuộc tính $n_A$ giá trị dùng $(n_A+1)\,n_r$ bit kể cả $E$; một bitmap của bảng đăng ký học $10\,000/8=1\,250$ byte, vừa một khối; bitmap hợp với thuộc tính ít giá trị, mỗi giá trị khớp nhiều bản ghi; $10\,000/64=156{,}25$, nên từ khóa xuất hiện ở nhiều nhất 156 trong $10\,000$ tài liệu thì danh sách định danh gọn hơn.
- **Quyết định:** sửa — G7 (NOT tốn 2 phép mỗi từ), NT-DSFA-3, NT31; giới hạn tạo nhu cầu chỉ mục đảo (NT13); vòng 2 hàng 82; vòng 3 hàng 86. Ví dụ dung lượng $m=10$, $m=1\,000$: điều phối viên nhận A4 phương án (a) (mục 14 điểm 6). Giai đoạn 2, vòng 1: `triage-gd2-v1-m5` hàng 7 (nhãn "Chưa nén," thay "Lưu ý:"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 5 (dòng $\overline{0\cdots0}\wedge0\cdots0=0\cdots0$: bit thừa của từ cuối về 0 nhờ AND với $E$; hai khối hiển thị); biên tập viên giảm khoảng dòng KaTeX −4pt, cỡ chữ giữ. Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 5 hàng 4 (dòng ba ghi $\overline{B}\wedge E$ trước phép tính bit đệm). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 5 hàng 4 (dòng $j>12\colon\ \overline{B}[j]\wedge E[j]=1\wedge0=0$). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 5 hàng 3 ("$m$ bản ghi (tài liệu) khớp: …" thay "Chưa nén, …", vì Nhận xét 12.35 không có chữ "chưa nén"); 59 → 59.

#### `lec12-s05-06` — Chỉ mục đảo

- **Chức năng:** cấu trúc cho truy vấn từ khóa; cùng dữ kiện hai cách lưu (hàng 87). Mục tiêu: 4. Loại: định nghĩa, bảng.
- **Tiêu đề:** cụm danh từ, không tiền tố (G32). Vòng 3 (Claude CLI) thêm "cho từ khóa hiếm"; vòng 4 bỏ lại, vì ghi chú không có lý do vì sao từ khóa hiếm (mục 14).
- **Mặt trang (bản đóng băng v32):**
  - "**Định nghĩa.** Chỉ mục đảo (inverted index) gán mỗi từ $x$ một danh sách đảo (inverted list) $L(x)$."
  - "$L(x)$: định danh các tài liệu chứa $x$, tăng nghiêm ngặt."
  - bảng: Tài liệu | Từ
    - 1 | data clean
    - 2 | data base
    - 3 | clean base
  - hiển thị (không đếm): $\begin{aligned}L(\text{data})&=\boxed{[1,2]}\\ B_{\text{data}}&=\boxed{1}\boxed{1}\boxed{0}\\ L(\text{clean})&=[1,3]\\ L(\text{base})&=[2,3]\end{aligned}$
- **Số đếm:** 38 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Định nghĩa 12.36, Ví dụ 12.22, Bài tập 10.13 của DSC.
- **Ghi chú diễn giả:** mỗi từ được tra trong một từ điển, chẳng hạn một B+-Tree theo từ khóa; bitmap lưu một bit cho mọi tài liệu, danh sách chỉ lưu định danh của tài liệu chứa từ; phản ví dụ: ghi $L(\text{data})=[2,1]$ thì phép giao với $[1,3]$ trả rỗng thay cho $\{1\}$; ba tài liệu chỉ để chạy tay: ở cỡ này bitmap 3 bit gọn hơn danh sách hai định danh 64 bit, danh sách lợi khi $64m<n_r$ (vòng 3 hàng 77).
- **Quyết định:** sửa — G3 (LINE20), vòng 1 hàng 87; vòng 2 hàng 83; vòng 3 hàng 77 (ghi chú diễn giả), 87; dòng AND, OR, AND NOT chuyển sang ghi chú diễn giả `s05-07`. Giai đoạn 2, vòng 1: `triage-gd2-v1-m5` hàng 9 (bitmap $\boxed{1}\boxed{1}\boxed{0}$ cạnh $L(\text{data})$). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 5 hàng 1 (tiêu đề "Chỉ mục đảo cho từ khóa hiếm"; dòng đầu $64\,\lvert L(x)\rvert<n_r$, ghi chú dòng 1052). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 5 hàng 1 (đảo sửa vòng 3: tiêu đề trở lại "Chỉ mục đảo", bỏ dòng $64\,\lvert L(x)\rvert<n_r$ vì ví dụ ba tài liệu trái điều kiện đó; lý do từ khóa hiếm chờ ghi chú, mục 14).

#### `lec12-s05-07` — Thuật toán: giao hai danh sách đảo

- **Chức năng:** phép giao bằng hai con trỏ. Mục tiêu: 4. Loại: quá trình, hình.
- **Tiêu đề:** nêu đúng phép giao (vòng 2 hàng 84); "trộn" giữ ở câu "Như bước trộn của sắp xếp trộn."
- **Hình:** `posting-merge-slide.svg` (vòng 1 hàng 88); vết data AND clean: khung 1 hai con trỏ ở phần tử đầu của hai danh sách, nhãn "bằng: xuất, tiến cả hai" (5); khung 2 "2 < 3: tiến $i$", "bên kia đã tới 3" (5); khung 3 "một bên hết: dừng" (5); ô kết quả cố định ở cùng vị trí mọi khung, kết quả {1}; phần đã xét làm mờ; 2 phép so (vòng 3 hàng 72, phần hình). Mọi nhãn ≤ 5 âm tiết, để không bị đếm (NT17; vòng 2 hàng 85).
- **Mặt trang (bản đóng băng v24):**
  - "**Đầu vào:** $L_1$, $L_2$ tăng nghiêm ngặt."
  - "**Đầu ra:** $L_1\cap L_2$."
  - danh sách đánh số: "Bằng: xuất, tăng $i$, $j$."; "Khác: tăng con trỏ ở số nhỏ hơn."
  - "Tài liệu chứa data và clean:"
  - hiển thị (không đếm): $110\ \text{AND}\ 101=100,\quad[1,2]\cap[1,3]=[1]$
  - hình `posting-merge-slide.svg`
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Thuật toán 12.37, Ví dụ 12.23.
- **Ghi chú diễn giả:** AND, OR, AND NOT ứng với $\cap$, $\cup$, $\setminus$; với $\cup$ xuất cả phần tử nhỏ hơn và phần còn lại; với $\setminus$ xuất phần tử của $L_1$ nhỏ hơn và phần còn lại của $L_1$; data OR base cho {1, 2, 3}; data AND NOT clean cho {2}.
- **Quyết định:** sửa — NT30 (quá trình bằng chuỗi khung); vòng 2 hàng 84, 85; vòng 3 hàng 72 (chỉ hình). Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s05-08` — Bất biến và chi phí của phép trộn

- **Chức năng:** bất biến đủ hai phần, số lần so và thời gian đọc (G26, hàng 90, 91). Mục tiêu: 4. Loại: kết quả, công thức.
- **Tiêu đề:** cụm danh từ, không ghép hai tiền tố (G32).
- **Công thức trung tâm:** dạng (b); mục 4.
- **Mặt trang (bản đóng băng v32):**
  - "**Bất biến:** số đã qua nhỏ hơn hai số đang chỉ, số chung đã xuất."
  - "**Trực quan.** Mỗi lần so, ít nhất một con trỏ tiến:"
  - hiển thị (không đếm): $\begin{aligned}&\le\lvert L_1\rvert+\lvert L_2\rvert\\ \text{data},\ \text{clean}\colon&\ 2\le2+2\\ u=L_1[i]<L_2[j]\colon&\ u\notin L_2\end{aligned}$
  - hiển thị (không đếm): $\le\underbrace{\tB{2t_S}}_{(1)}+\underbrace{\tA{(b_1+b_2)\,t_T}}_{(2)}$
  - chú giải công thức (không đếm): "(1) đọc trọn mỗi danh sách: 1 định vị · (2) truyền $b_1+b_2$ khối"
  - hiển thị (không đếm): $b_1=b_2=1\colon\ \tB{2\cdot4}+\tA{2\cdot0{,}1}=8{,}2\ \text{ms}$
- **Số đếm:** 39 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** Mệnh đề 12.38 và chứng minh.
- **Ghi chú diễn giả (tới 250):** bất biến đầy đủ: (i) mọi phần tử trước $i$ và trước $j$ nhỏ hơn $\min(L_1[i],L_2[j])$; (ii) chúng đã được xuất khi và chỉ khi thuộc kết quả, mỗi giá trị một lần, theo thứ tự tăng; khởi tạo, duy trì (ba trường hợp), kết thúc; mỗi lần so tăng ít nhất một con trỏ, nên số lần so nhiều nhất $|L_1|+|L_2|$; data AND clean: 2 lần so $\le4$; so trong bộ nhớ, đọc đĩa chỉ ở hai lượt đọc danh sách; chi phí chưa gồm lần tra từ điển để tìm đầu mỗi danh sách. (Giai đoạn 2: bỏ câu cuối về đống; cách trộn lần lượt ở `s05-10`.)
- **Quyết định:** sửa — G26, vòng 1 hàng 90, 91, NT31, NT32 (công thức và dòng thay số cùng màu); vòng 2 hàng 86, 87, 88 (ghi chú diễn giả); vòng 3 hàng 73, 74. Giai đoạn 2, vòng 1: `triage-gd2-v1-m5` hàng 6 ("Mỗi danh sách đọc liền: một lần định vị."). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 8 ("Trực quan. Mỗi lần so, ít nhất một con trỏ tiến"; chú giải "(1) định vị, đọc liền"). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 5 hàng 5 (chú giải "(1) mỗi danh sách liền: 1 định vị"; câu bất biến và "Trực quan." ngắn hơn, Mệnh đề 12.38). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 5 hàng 5 (chú giải "(1) đọc trọn mỗi danh sách: 1 định vị"; dòng $u=L_1[i]<L_2[j]\colon\ u\notin L_2$).

#### `lec12-s05-09` — Ít nhất $k$ trong $q$ từ khóa

- **Chức năng:** trả lời câu hỏi của mạch (NT13, G18): bài toán tổng quát của hai phép trộn vừa học; thuật toán dựng ở phần bài tập trên lớp. Mục tiêu: 4. Loại: bài toán, chữ.
- **Mặt trang (bản đóng băng v27):**
  - "**Đầu vào:** $L(x_1),\ldots,L(x_q)$; số $k$."
  - "**Đầu ra:** tài liệu chứa ít nhất $k$ trong $q$ từ."
  - "Với $k=q$ là phép AND, với $k=1$ là phép OR."
  - hiển thị (không đếm): $\begin{gathered}L(\text{data})=[1,\boxed{2}],\ L(\text{clean})=[1,3],\ L(\text{base})=[\boxed{2},3],\quad1\le k\le q\\ \underbrace{\lvert\{i\colon u\in L(x_i)\}\rvert}_{c(u)}\ge k\\ c(1)=c(2)=c(3)=2\colon\quad k=2\colon\ \{1,2,3\};\quad k=3\colon\ \varnothing\end{gathered}$
- **Số đếm:** 26 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** ghi chú §4.3 (Thuật toán 12.39, phần phát biểu bài toán).
- **Ghi chú diễn giả:** $L(x_i)$ là danh sách đảo của từ khóa thứ $i$, xếp tăng như ở trang định nghĩa; trên ba tài liệu với data, clean, base và $k=2$, kết quả là cả ba tài liệu; trộn lần lượt từng danh sách vào một danh sách đếm tốn tới $T(q+1)/2$ phép so khi các danh sách cùng dài, với $T$ là tổng độ dài; Bài tập 12.15 ở phần bài tập trên lớp dựng cách trộn cả $q$ danh sách trong một lượt bằng đống, thay cho trộn lần lượt từng danh sách (câu nối, vòng 3 hàng 79).
- **Giai đoạn 2:** câu "trộn lần lượt … tốn tới $T(q+1)/2$ phép so" của ghi chú diễn giả chuyển lên `s05-10`; trang này không còn là trang cuối của mạch. Mặt trang không đổi.
- **Quyết định:** sửa — G18; Q4 (§4.3 trong phạm vi bài giảng). Giai đoạn 2, vòng 1: `triage-gd2-v1-m5` hàng 5 (ba danh sách của ví dụ trong hiển thị). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 13 (ô 2 đóng khung trong $L(\text{data})$, $L(\text{base})$; $1\le k\le q$).

#### `lec12-s05-10` — Thuật toán: trộn lần lượt vào danh sách đếm

- **Chức năng:** trang cuối của mạch: một cách giải bài toán ít nhất $k$ trong $q$ của `s05-09` bằng phép trộn của `s05-07`, với vết và cận số phép so (ghi chú §4.3, đoạn đầu); dòng "Kết luận:" trả lời câu hỏi của mạch (NT13). Thuật toán đống vẫn là Bài tập 12.15 trên lớp. Mục tiêu: 4. Loại: thuật toán, vết, hình.
- **Thao tác của sinh viên:** trộn [1, 2] với [1, 3] rồi với [2, 3], ghi số đếm sau mỗi lần trộn, đếm phép so, chọn tài liệu có số đếm ≥ 2; thay $q=3$, $T=6$ vào cận.
- **Đối tượng trung tâm:** danh sách đếm của ba tài liệu.
- **Dữ kiện, ký hiệu kế thừa:** $L(\text{data})=[1,2]$, $L(\text{clean})=[1,3]$, $L(\text{base})=[2,3]$ của `s05-06`; $c(u)$, $k$, $q$ của `s05-09`; cận $\lvert L_1\rvert+\lvert L_2\rvert$ của `s05-08`.
- **Kiến thức đầu vào:** phép trộn hai danh sách tăng (`s05-07`, `s05-08`).
- **Sản phẩm học tập:** cách trộn lần lượt, cận $T(q+1)/2$ phép so, lý do danh sách đếm dài dần.
- **Bằng chứng:** Bài tập 12.15 trên lớp (`s07-08` … `s07-09b`) so cách đống với cách này; câu 3 của `s06-06`.
- **Tiêu đề:** tiền tố "Thuật toán:" (NT-DSFA-2).
- **Hình:** `kofq-count-merge-slide.svg` (mục 5): ba hàng danh sách đếm "sau data", "thêm clean" (2 lần so, "data hết"), "thêm base" (3 lần so); ba ô đếm ≥ 2 tô xanh, "$k=2$: xuất 1, 2, 3"; thanh độ dài 2, 3, 3, "dài dần".
- **Mặt trang (bản đóng băng v38):**
  - "Trộn từng danh sách vào danh sách đếm; xuất $u$ có $c(u)\ge k$."
  - hình `kofq-count-merge-slide.svg`
  - hiển thị (không đếm): $\begin{gathered}T=\lvert L(x_1)\rvert+\cdots+\lvert L(x_q)\rvert,\quad c_i(u)=\lvert\{i'\le i\colon u\in L(x_{i'})\}\rvert,\quad c_q(u)=c(u)\\ \lvert L(x_i)\rvert=\tfrac{T}{q}\colon\ \sum_{i=2}^{q}\frac{iT}{q}=\frac{T(q+1)}{2}-\frac{T}{q}\le\frac{T(q+1)}{2}=\frac{q+1}{2}\,T\\ q=3,\ T=2+2+2=6\colon\ 2+3=5\le4+6=10\le12\end{gathered}$
  - "**Kết luận:** danh sách dài bằng nhau: tới $\frac{q+1}{2}\,T$ phép so, mỗi phần tử cỡ $\frac{q+1}{2}$ lần."
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** ghi chú §4.2–§4.3 (Mệnh đề 12.38, đoạn đầu §4.3, Ví dụ 12.24).
- **Ghi chú diễn giả (v24, ý chính):** sau lượt $i$, số đếm của $u$ là số danh sách trong $i$ danh sách đầu chứa $u$: gặp lại cộng 1, không gặp giữ, gặp lần đầu 1. Khi các danh sách cùng dài $T/q$, lần trộn thứ $i$ tốn tối đa $iT/q$ phép so (Mệnh đề 12.38); tổng tới $T(q+1)/2$. Ba tài liệu: data với clean 2 lần so (1 bằng 1, ghi 1 : 2; 2 nhỏ hơn 3, giữ 2 : 1; danh sách đếm cũ hết, chép 3 : 1), rồi với base 3 lần so. Câu trả lời của mạch: điều kiện trên thuộc tính ít giá trị thành bitmap, kết hợp bằng AND, OR, NOT trên từ máy; từ khóa thành danh sách tăng, kết hợp bằng phép trộn; chỉ đọc khối chứa kết quả.
- **Số liệu tính lại:** $T=2+2+2=6$, $q=3$; $i=2$: $2\cdot6/3=4$; $i=3$: $3\cdot6/3=6$; $4+6=10$; $T(q+1)/2=6\cdot4/2=12$; $\sum_{i=2}^q iT/q=T(q+1)/2-T/q=12-2=10$. Vết lần 2: [1, 2, 3] với [2, 3]: 1 < 2, 2 = 2, 3 = 3, 3 lần so.
- **Quyết định:** thêm — giai đoạn 2, E1; Codex mạch 5 vòng 6 (Cân bằng 7,5, Từ lý thuyết đến thuật toán 7,5: bài toán chỉ được phát biểu, không có cách làm và chi phí; trạng thái khi một danh sách hết mà tài liệu 3 còn lại). Không đưa thuật toán đống lên phần giảng (trùng Bài tập 12.15, NT13); quyết định A5 (bảng "ít nhất 2 trong 3 từ" trên `s05-09`) không đổi: `s05-10` là cách trộn lần lượt, không phải lời giải đống của 12.15. Giai đoạn 2, vòng 1: rà v20 ("không đọc bản ghi" bỏ; kết luận về thuật toán và cận); `triage-gd2-v1-m5` hàng 1 (định nghĩa $T$, tổng $\sum iT/q$, thay số $q=3$, $T=6$), hàng 2 (nhãn "≤ 2 + 2", "≤ 4 + 2", ô thứ tư nét đứt), hàng 3 ("đếm cũ hết", chú thích ba quy tắc), hàng 4 ($c_i(u)$, $c_q(u)=c(u)$). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 5 hàng 10 (giả thiết $\lvert L(x_i)\rvert=T/q$ đứng trước tổng), hàng 11 (nhãn $c_1$, $c_2$, $c_3$ ở lề hình). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 5 hàng 7 ("Kết luận:" nêu trộn lần lượt so lại danh sách đếm mỗi lượt; hình: ô 1 : 2 của hàng c2, c3 viền đỏ gạch, nhãn "so lại mỗi lượt", "xếp tăng"). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 5 hàng 6 (vế $=\frac{q+1}{2}\,T$). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 5 hàng 1 (Kết luận giữ giả thiết dài bằng nhau, ghi chú dòng 1154; phản ví dụ $q=4$, $T=1\,000$: $998+999+1\,000=2\,997>2\,500$), hàng 2 (hình: nền xám chỉ ở ô được xuất, "xám: xuất 1, 2, 3", "chỉ ở mới: chèn, 1"); 30 → 28. Bản v36: "mỗi định danh" thay "mỗi mã" trong Kết luận; 28 → 29. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 5 hàng 1 (D3: "mỗi phần tử" thay "mỗi định danh", vì $T$ đếm phần tử danh sách, $2+2+2=6$ với 3 định danh); 29 → 29.

### Mạch 6 — Tổng kết (`#/6`, `lec-12-topic-15`, `-17` … `-20`)

**Trạng thái (2026-12-22): hết sáu lượt (E4).** Ba chu kỳ (sáu lượt chấm Claude CLI) đã xong; lần sửa cuối theo `triage-gd2-v6-m67.md` ở bản v40, không chấm lại. M6 còn Ý đồ 8,5, Dẫn dắt 8,5, Trực quan 8,0, Liên kết 8,0, Cân bằng 7,5, Từ LT 8,0 (Hiểu 6,5, miễn); lý do và chỗ chặn ở mục 14, "Còn thiếu sau sáu lượt".

Mạch có 10 trang: thêm `s06-03b` (hàng 102, trang dự phòng thứ hai; hàng 97 bị bác). Giai đoạn 2, vòng 3 (`triage-gd2-v3-m4567` mạch 6 hàng 1, điều phối viên duyệt): `s06-03b` đổi tên "Vấn đề trung tâm" và lên ngay sau `s06-00`; `s06-03` đổi tên "Ngưỡng $m$ của truy vấn khoảng". Thứ tự sau vòng 3: `s06-00`, `s06-03b`, `s06-01`, `s06-02`, `s06-03`, `s06-04` … `s06-08`. Vòng 4 (`triage-gd2-v4-m4567` mạch 6 hàng 1): `s06-03` lên ngay sau `s06-03b`, để hai trang ngân sách đứng liền nhau; thứ tự hiện tại `s06-00`, `s06-03b`, `s06-03`, `s06-01`, `s06-02`, `s06-04` … `s06-08`. NT15 chỉ cố định trang cuối ("Tài liệu tham khảo"); NT-DSFA-5 đòi trang "Vấn đề trung tâm" của Tổng kết thu hồi tình huống mở bài bằng con số. Giai đoạn 2 không thêm trang (NT15); `s06-03b` thành năm thanh cho cả mạch 2–4. Phần giảng 64 trang, trần riêng của Bài 12 (NT-DSFA-13(a)).

Điều kiện dừng của vòng Codex (tác giả, 2026-12-20, nhật ký yêu cầu hàng 48): mạch "Tổng kết" được miễn tiêu chí "Hiểu trực quan thuật toán", vì lượt chấm mạch chỉ thấy mặt trang của mạch này và NT15 cấm nội dung mới trong phần tổng kết. Hai tiêu chí "Liên kết ví dụ–toán" và "Từ lý thuyết đến thuật toán" vẫn phải đạt; vòng 2 nâng chúng bằng dòng thay số đi từ mô hình (`s06-03b`, hàng 91–93) và mốc $m\le6$ (`s06-03`, hàng 94–96).

#### `lec12-s06-00` — 6. Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang (bản đóng băng v35):** "6." + "Tổng kết"; dòng dẫn: "Trên 400 khối của bảng đăng ký học, chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn." (22 ≤ 25, `LEAD25`); từ khóa (vòng 5): "mục tiêu 2 khối rời · hòa vốn 10 khối rời · loại truy vấn · giả thiết".
- **Ghi chú diễn giả:** kế thừa bốn cấu trúc của mạch 3–5 với chi phí và giả thiết; mạch đặt chúng cạnh nhau, trả lời câu hỏi trung tâm có điều kiện và giao bài tập; không khái niệm mới.
- **Quyết định:** sửa — NT12, NT15; vòng 2 hàng 110. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 6 hàng 1 (từ khóa gọi tên hai ngân sách: "mục tiêu 2 khối rời · hòa vốn 10 khối rời").

#### `lec12-s06-03b` — Vấn đề trung tâm

- **Chức năng:** trang "Vấn đề trung tâm" của Tổng kết (NT15, NT-DSFA-5; vòng 3: tiêu đề mới, đứng ngay sau `s06-00`): nhắc con số mở đầu (`s01-04b`, `s01-05`) và trả lời bằng số qua từng cấu trúc của mạch 2–4, $410\,k\le1\,000\iff k\le2$ khớp ngưỡng "tối đa 2 khối rời", để cung 44 → 36,9 → 20,5 → 8,2 → 4,1 ms hiện trên một hình (NT-DSFA-5; giai đoạn 2). Không nội dung mới: mỗi thanh là kết quả đã có của một mạch, nhân 100 (NT15). Mục tiêu: 5. Loại: so sánh, hình.
- **Thao tác của sinh viên:** đọc năm thanh so với vạch 1 giây, gắn mỗi thanh với mạch và giả thiết của nó (bộ đệm, thùng không tràn).
- **Đối tượng trung tâm:** 100 truy vấn điểm mỗi giây trên `takes`; ngân sách $1\,000/100=10$ ms (vòng 4).
- **Dữ kiện, ký hiệu kế thừa:** 44 ms (`s01-04b`, `s02-03`), 36,9 ms (`s02-06b`), 20,5 ms và 8,2 ms (`s03-07`, Nhận xét 12.18), 4,1 ms (`s04-01`, Mệnh đề 12.30); vạch 1 000 ms của `s01-04b`.
- **Kiến thức đầu vào:** đầu ra của mạch 2–4.
- **Sản phẩm học tập:** cấu trúc nào đáp ứng 100 truy vấn điểm mỗi giây và dưới giả thiết nào.
- **Bằng chứng:** câu 1, 2 của `s06-06`; bài tập tổng hợp `s06-04`, `s06-05`.
- **Tiêu đề:** "Vấn đề trung tâm" (NT15, NT-DSFA-5; vòng 3 thay "Thời gian đĩa của 100 truy vấn điểm theo cấu trúc").
- **Hình:** `throughput-bars-slide.svg` (mục 5; giai đoạn 2): năm thanh "quét" 4 400, "tìm nhị phân" 3 690, "B+-Tree" 2 050, "B+-Tree, đệm" 820, "băm, không tràn" 410 ms; nhãn $k$ = 9, 5, 2, 1 cạnh bốn thanh chỉ mục (vòng 3); vạch "1 giây"; phần vượt gạch chéo; ô nhỏ bộ nhớ và đĩa với "khối bản ghi", ngoặc "4 mức", "5 khối", "2 khối".
- **Mặt trang (bản đóng băng v35):**
  - "100 truy vấn mỗi giây, mỗi truy vấn đọc $k$ khối rời."
  - hiển thị (không đếm): $\begin{gathered}1\,000/100=10\ \text{ms}\\ k\,(\tB{4}+\tA{0{,}1})\le10\iff k\le2\\ 2\cdot4{,}1\le10<3\cdot4{,}1\\ 100\,(\tB{4}+400\cdot\tA{0{,}1})=4\,400\ \text{ms}\\ 100\,k\,(\tB{4}+\tA{0{,}1})=410\,k\ \text{ms}\end{gathered}$
  - "**Kết luận:** B+-Tree giữ ba mức trên trong bộ nhớ và băm không tràn đạt ${\le10\ \text{ms}}$."
  - hình `throughput-bars-slide.svg`
- **Số đếm:** 28 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** Tình huống 12.1, Nhận xét 12.18, Mệnh đề 12.7, 12.17, 12.30; ghi chú §5.
- **Ghi chú diễn giả (v30):** mỗi thanh lấy từ một mạch, nhân 100: quét 44 ms và tìm nhị phân 9 lần đọc, 36,9 ms (mạch 2); B+-Tree bậc 20 cao 4 mức, 5 lần đọc, 20,5 ms; giữ ba mức trên trong bộ đệm, tối đa $1+20+400=421$ nút, thì còn lá và khối bản ghi, 8,2 ms (mạch 3); băm đọc 1 khối khi bảng địa chỉ trong bộ nhớ và thùng không tràn, 4,1 ms (mạch 4). Với $k$ khối rời mỗi truy vấn, 100 truy vấn tốn $410k$ ms; chỉ $k\le2$ nằm trong vạch 1 giây. Băm chỉ trả lời truy vấn điểm; truy vấn khoảng dùng B+-Tree. Cả bảng chỉ 1,6 MB; bộ đệm giữ được cả bảng thì không truy vấn nào đọc đĩa.
- **Số liệu tính lại:** $100\cdot44=4\,400$; $100\cdot36{,}9=3\,690$; $100\cdot20{,}5=2\,050$; $100\cdot8{,}2=820$; $100\cdot4{,}1=410$; $410\,k\le1\,000\iff k\le2$ ($820<1\,000<1\,230$); $400\cdot4\ \text{KB}=1{,}6$ MB.
- **Quyết định:** sửa — vòng 1 hàng 102; vòng 2 hàng 12, 91–93; vòng 3 hàng 100, 102, 118; giai đoạn 2 (kế hoạch mục 6.2): năm thanh, đổi tiêu đề (Codex mạch 6 vòng 5, Mạch dẫn dắt 7, Liên kết 7,5; từ giai đoạn này Codex thấy chữ mặt trang các mạch khác qua `--context`). Câu 410 ms của ghi chú diễn giả cũ (vòng 3 hàng 118) lên hình. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 6 hàng 2 (câu dẫn ngắn hơn; dòng "Kết luận:" chỉ cây có đệm và băm không tràn giữ $\le10$ ms mỗi truy vấn); biên tập viên đổi `aligned` thành `gathered`. Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 6 hàng 1, điều phối viên duyệt: tiêu đề "Vấn đề trung tâm", trang chuyển lên ngay sau `s06-00` (NT15 chỉ cố định trang cuối; NT-DSFA-5: trang này thu hồi tình huống mở bài bằng số); hàng 2 (dòng dẫn "$k$ khối rời"; công thức ba dòng $410\,k\le1\,000\iff k\le2$, nối với "tối đa 2 khối rời" của `s01-05`; "Kết luận:" gọi đúng "B+-Tree giữ ba mức trên trong bộ nhớ"; hình: nhãn $k$ = 9, 5, 2, 1 cạnh bốn thanh chỉ mục, ô "khối bản ghi"). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 6 hàng 2 (dòng $1\,000/100=10$ ms); rà v30: "≤ 10 ms" không tách dòng. Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 6 hàng 2 (khối hiển thị theo chiều suy luận: $1\,000/100=10$ ms, $k\,(4+0{,}1)\le10\iff k\le2$, $2\cdot4{,}1\le10<3\cdot4{,}1$, rồi 4 400 ms và $410\,k$ ms); 28 → 28.

#### `lec12-s06-03` — Ngưỡng $m$ của truy vấn khoảng

- **Chức năng:** chọn cấu trúc theo loại truy vấn và nêu mốc số cho "khi nào quét nhanh hơn" ở truy vấn khoảng, kèm giả thiết (mục tiêu 5; vòng 2 hàng 95, 96). Vòng 3: tiêu đề "Ngưỡng $m$ của truy vấn khoảng"; tên "Vấn đề trung tâm" chuyển sang `s06-03b`. Mục tiêu: 5. Loại: so sánh, hình.
- **Hình:** `structure-choice-slide.svg` (mới, vòng 1 hàng 100; vòng 2 hàng 94; bản v35): gốc "loại truy vấn", bốn nhánh: "một khóa: B+-Tree, băm" (nhãn "10 ms: ≤ 2 khối" (vòng 5), "cây: đệm 3 mức", "băm: không tràn", vòng 4), "khoảng: B+-Tree" (nhãn "không phân cụm: $m$ ≤ 6" và "phân cụm: b khối liền", vòng 6, D4: "b ≤ 1" của v36 là cận xấu nhất, không phải ngưỡng; thay "m ≤ 6 hay phân cụm" của vòng 3, vì phân cụm không luôn thắng), "nhiều điều kiện: bitmap" ("ít giá trị"), "từ khóa: chỉ mục đảo" ("danh sách tăng"); dải đáy dưới cả bốn nhánh "hòa vốn: quét 44 ms", "≤ 10 khối rời" (vòng 3, vòng 5; 44 ms bằng 10 lần đọc rời, `s05-03`); ≤ 7 phần tử có nhãn mỗi tầng (NT25).
- **Mặt trang (bản đóng băng v38):**
  - hiển thị (không đếm): $\begin{aligned}&\tB{4}+\tA{0{,}1}=4{,}1,\quad \tB{4}+400\cdot\tA{0{,}1}=44\\[-4pt] &m=6\colon\ (4+6)\cdot4{,}1=41<44\\[-4pt] &m=7\colon\ (4+7)\cdot4{,}1=45{,}1>44\\[-4pt] &(\underbrace{4}_{h_i}+m)\cdot4{,}1\le44\iff4+m\le10\iff m\le6\end{aligned}$
  - "**Giả thiết:** đệm rỗng, không phân cụm; khóa khớp trên một lá, không đọc lá kế (đọc lá kế: $m\le5$)."
  - "**Kết luận:** hòa vốn $m\le6$; từ $m=7$, quét nhanh hơn."
  - hình `structure-choice-slide.svg`
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Nguồn:** §5, Nhận xét 12.19, Tóm tắt chương, Tình huống 12.2.
- **Ghi chú diễn giả (v30):** trên bảng đăng ký học, chỉ mục không phân cụm đọc 4 nút của cây rồi tới $m$ khối bản ghi, tức $4+m$ lần đọc ngẫu nhiên, mỗi lần 4,1 ms; $m=6$ cho $10\cdot4{,}1=41$ ms, không quá 44; $m=7$ cho $45{,}1$ ms, vượt 44 (Nhận xét 12.19). Khi giả thiết $m\le6$ hỏng (chỉ mục không phân cụm trên `grade`, $m=2\,000$), chỉ mục tốn ít nhất $8\,216{,}4$ ms, chậm hơn quét khoảng 187 lần (Tình huống 12.2). Băm chỉ đọc 1 khối khi bảng địa chỉ nằm trong bộ nhớ, nên truy vấn một khóa dùng B+-Tree khi bảng không giữ được trong bộ nhớ. Chỉ mục đảo còn cần mỗi danh sách lưu liền nhau, xếp theo định danh. Cả bảng chỉ 1,6 MB: bộ đệm đủ lớn thì không truy vấn nào đọc đĩa.
- **Quyết định:** sửa — NT15, NT-DSFA-5, vòng 1 hàng 100; vòng 2 hàng 94, 95, 96; vòng 3 hàng 96, 97, 99; hình cho mạch 6 (`STRANDFIG`). Con số 100 truy vấn ở `s06-03b`. Hình phụ 41 / 45,1 ms (hàng 98) bác. Giai đoạn 2, vòng 1: mặt trang theo v24 ("mỗi bản ghi khớp một lần định vị"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 6 hàng 1 ("Kết luận:" nêu giả thiết khóa khớp trên một lá, sửa độ chính xác), hàng 8 (hình chọn cấu trúc kiểm lại; biên tập viên đặt phông 27, 18,4 px). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 6 hàng 3 (tiêu đề "Ngưỡng $m$ của truy vấn khoảng"; dòng cuối thêm bước $4+m\le10$; "Giả thiết:" đệm rỗng, không phân cụm, khóa khớp và khóa đầu vượt khoảng cùng một lá; "Kết luận:" từ $m=7$, quét nhanh hơn; điều phối viên tính lại $4+m\le10{,}73$, $m$ nguyên), hàng 4 (hình: "m ≤ 6 hay phân cụm", dải đáy "≤ 10 khối rời"); đề xuất sửa Nhận xét 12.19 ở mục 14. Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 6 hàng 1 (trang lên ngay sau `s06-03b`), hàng 3 (hình: nhánh một khóa "≤ 2 khối rời", "cây: đệm 3 mức", "băm: không tràn"), hàng 4 (giả thiết "không đọc lá kế (đọc lá kế: $m\le5$)", điều phối viên duyệt: $(4+1+m)\cdot4{,}1\le44\iff m\le5$). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 6 hàng 3 (hình: "10 ms: ≤ 2 khối"; nhánh khoảng tách "không phân cụm: $m$ ≤ 6" và "phân cụm: b ≤ 1"; dải đáy "hòa vốn: quét 44 ms"; sửa lỗi nội dung "phân cụm luôn thắng"; điều phối viên duyệt số suy ra, mục 9, 14 R18); 27 → 27. Bản v36 (rà chính xác v35): nhãn "phân cụm: bỏ ≥ 164 khối" của v35 sai, vì chỉ đếm $h_i$ nút mà bỏ chuỗi lá của Mệnh đề 12.17(c); thay bằng "phân cụm: b ≤ 1"; 27 → 27. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 6 hàng 1 (D4: bỏ "phân cụm: b ≤ 1", nhãn thành "phân cụm: b khối liền"; số học đúng theo cận Mệnh đề 12.17(c) nhưng là cận xấu nhất, lá nửa đầy; lá đầy 19 khóa thì $b=2$ cho $32{,}9<44$, nên không phải ngưỡng chọn, và ghi chú không có số này; bỏ cả ở ghi chú diễn giả), hàng 2 (D5: Kết luận "hòa vốn $m\le6$; từ $m=7$, quét nhanh hơn."); 27 → 30.

#### `lec12-s06-01` — Bảng tổng kết

- **Chức năng:** NT15, bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán` (P4); cột ba ghi nghĩa cạnh công thức (G20, hàng 95). Mục tiêu: 1–4. Loại: bảng.
- **Mặt trang (bản đóng băng v27):**
  - bảng: Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán
    - Tìm nhị phân | xếp theo khóa, không tràn | $\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)$
    - Chiều cao | $n\ge4$, $N\ge2$ | $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$
    - B+-Tree: điểm; khoảng | nút là khối; đệm rỗng | $(h_i+1)(t_S+t_T)$; $\le h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút
    - B+-Tree: chèn | $n\ge3$ | giữ định nghĩa
    - Băm mở rộng | chỉ chèn | $2^{g-g_j}$ mục trỏ tới thùng $j$
    - Bitmap | đánh số liên tiếp | $\lceil n_r/w\rceil$ phép toán
    - Trộn danh sách | tăng nghiêm ngặt | $\le\lvert L_1\rvert+\lvert L_2\rvert$ lần so

- **Số đếm:** 60 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Nguồn:** Tóm tắt chương.
- **Ghi chú diễn giả (v24, ý chính):** $h_i$ chiều cao; $m$ số khóa khớp của truy vấn khoảng; $n$ bậc, $N$ số khóa ở lá, $w$ số bit một từ máy. Ở hàng B+-Tree, "+1" thứ nhất là khối bản ghi, "+1" thứ hai là lá cuối; "đệm rỗng": không nút nào có sẵn trong bộ đệm. Tìm nhị phân cần tệp xếp theo chính khóa tìm; số lần so của phép trộn không cần danh sách liền nhau, thời gian $2t_S+(b_1+b_2)\,t_T$ thì cần. Băm tĩnh đọc $1+c$ khối và cần băm đều. Mô hình $b\,t_T+S\,t_S$ của mạch 2 nằm dưới mọi dòng chi phí. NOT trên bitmap tốn 2 phép mỗi từ. Không nêu cận ghi $2h_i+1$ (NT15).
- **Quyết định:** sửa — G4, G20, vòng 1 hàng 95; vòng 2 hàng 98. Giai đoạn 2, vòng 1: `triage-gd2-v1-m5` hàng 10 (`triage-gd2-v1-m123` hàng 45; NT15): ô chèn B+-Tree "giữ định nghĩa" thay "đọc $h_i$, ghi $\le2h_i+1$ nút", vì cận ghi chỉ có ở ghi chú diễn giả mạch 3. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 6 hàng 4 (ô "xếp theo khóa, không tràn"; "chỉ chèn" cho băm mở rộng).

#### `lec12-s06-02` — So sánh các thuật toán tra cứu

- **Chức năng:** bảng P4 `Thuật toán | Đầu vào | Bảo đảm | Chi phí`, cũng là bảng chọn cấu trúc của Mục 5; điều kiện của từng chi phí trong ô (hàng 98). Mục tiêu: 5. Loại: so sánh, bảng (ô chữ ≤ 6 âm tiết, `CELL6` áp dụng vì tiêu đề "So sánh …").
- **Mặt trang:**

| Thuật toán | Đầu vào | Bảo đảm | Chi phí |
|---|---|---|---|
| Quét tuyến tính | mọi điều kiện | mọi tệp | $t_S+b_r\,t_T$ |
| Tìm nhị phân | điểm, tệp xếp | $\le\lfloor\log_2 b_r\rfloor+1$ khối | $\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)$ |
| B+-Tree | điểm, khoảng | cân bằng | điểm: $(h_i+1)(t_S+t_T)$ |
| Băm mở rộng | điểm | tra 1 thùng | bảng trong bộ nhớ, không tràn: $t_S+t_T$ |
| Bitmap | ít giá trị | đúng từng bit | $\lceil n_r/w\rceil$ phép toán |
| Trộn danh sách | từ khóa | kết quả tăng | liền nhau: $2t_S+(b_1+b_2)\,t_T$ |

- **Số đếm:** 60 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Nguồn:** §5 (bảng so sánh), Mệnh đề 12.17(b), 12.30, 12.34(b), 12.38, Tóm tắt chương.
- **Ghi chú diễn giả:** trên bảng đăng ký học: quét 44 ms; tìm nhị phân 36,9 ms; B+-Tree 20,5 ms, 8,2 ms khi giữ ba mức trên; băm 4,1 ms khi không tràn; bitmap 2 khối và 313 phép toán cho hai điều kiện trên `semester` và `grade` (313 là số phép toán trong bộ nhớ, khác đơn vị với ms của đĩa; NOT tốn 626); B+-Tree giữ cân bằng khi chèn; chi phí tìm nhị phân và B+-Tree tính khi bộ đệm rỗng; phép trộn chưa gồm lần tra từ điển; thao tác quyết định của từng bảo đảm: quét một lần định vị, tìm nhị phân mỗi vòng bỏ nửa, B+-Tree mọi lá cùng độ sâu, băm $g$ bit đầu chỉ đúng thùng, trộn mỗi lần so tiến một con trỏ (vòng 2 hàng 101, 102); trên SSD ($t_S\approx0{,}09$ ms, $t_T\approx0{,}01$ ms) mốc $m\le6$ của chỉ mục không phân cụm thành $m\le36$.
- **Quyết định:** sửa — P4, NT15, G34, vòng 1 hàng 98; Mục 5 không thành mạch riêng (mục 0). Vòng 2 hàng 101 (ô "Bảo đảm" gọi tên thao tác): áp dụng phương án dự phòng, giữ bảng hiện tại. Năm ô mới thêm 14 chữ; rút cả cột "Đầu vào" (14 chữ) cũng không bù đủ mà không mất điều kiện của chi phí, nên trang vượt 60. Các thao tác đưa vào ghi chú diễn giả.

#### `lec12-s06-04` — Bài tập: phép chọn có phủ định

- **Chức năng:** bài tập tổng hợp từ `exercises.md` (NT15, NT-DSFA-10), không trùng recitation. Mục tiêu: 1, 2, 5. Loại: đề bài.
- **Mặt trang:**
  - "Quan hệ `branch`(`branch_name`, `branch_city`, `assets`), khóa chính `branch_name`." (8)
  - "Chỉ có một B+-Tree trên `branch_city`; chuỗi so theo thứ tự từ điển." (13)
  - "**Câu hỏi (Bài tập 12.16):** liệt kê các cách thực hiện mỗi phép chọn:" (14; số hiệu theo NT24, G21)
  - `ol`: "(a) $\neg(\texttt{branch\_city}<\text{"Brooklyn"})$"; "(b) $\neg(\texttt{branch\_city}=\text{"Brooklyn"})$" (4)
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Nguồn:** Bài tập 12.16 (DSC Chương 15, Practice Exercises 15.6(a)(b), tr. 737). Không ghi nguồn trên mặt trang (NT-DSFA-8).
- **Ghi chú diễn giả:** gợi ý của `exercises.md`: viết mỗi điều kiện phủ định thành một hay hai điều kiện khoảng, rồi so chi phí quét với chi phí qua chỉ mục; giả thiết `branch_city` không có giá trị rỗng (NULL), nếu không thì phủ định còn loại các bản ghi rỗng (vòng 2 hàng 106); nguồn bài sách.
- **Quyết định:** sửa — NT15, NT24 (G21); vòng 2 hàng 106 (ghi chú diễn giả).

#### `lec12-s06-05` — Bài tập: phép chọn có phủ định, lời giải

- **Chức năng:** lời giải trên mặt trang (NT15), có điều kiện đúng như `exercises.md` (G22, hàng 103, 106). Mục tiêu: 5. Loại: so sánh, bảng.
- **Mặt trang (bản đóng băng v40):**
  - "**Lời giải:**"
  - bảng: Câu | Tương đương | Cách | Chọn
    - (a) | $\texttt{branch\_city}\ge\text{``Brooklyn''}$ | quét; tìm khoảng | (1)/(2) đúng: chỉ mục
    - (b) | $\begin{aligned}&\texttt{branch\_city}<\text{``Brooklyn''}\\ \lor\ &\texttt{branch\_city}>\text{``Brooklyn''}\end{aligned}$ | quét; hai khoảng | thường quét; (3) đúng: chỉ mục
  - hiển thị (không đếm): $\begin{aligned}&\underbrace{(h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1)(t_S+t_T)+t_S+b\,t_T\le t_S+b_rt_T}_{(1)}\\ &\underbrace{(h_i+m)(t_S+t_T)\le t_S+b_rt_T}_{(2)}\qquad\underbrace{b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)}_{(3)}\\ &\texttt{takes}\colon\ b_{\mathrm B}\cdot\tA{0{,}1}>\tB{4}+4\cdot4{,}1=20{,}4\iff b_{\mathrm B}>204>400/2\end{aligned}$
  - chú giải công thức (không đếm): "(1) phân cụm, $b$ khối liền · (2) không phân cụm · (3) phân cụm, bỏ $b_{\mathrm B}$ khối Brooklyn"
- **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Nguồn:** lời giải Bài tập 12.16.
- **Ghi chú diễn giả (tới 250):** `branch_city` không duy nhất nên cây dùng khóa ghép với thuộc tính phân biệt; (a) qua cây đọc tối đa $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút, cộng $t_S+b\,t_T$ khi phân cụm hay tới $m(t_S+t_T)$ khi không; chỉ mục không phân cụm với $m$ lớn thì quét rẻ hơn (Tình huống 12.2, hàng 103); (b) khớp $m=n_r-m_{\mathrm B}$ bản ghi, thường gần $n_r$; chỉ mục phân cụm chỉ lợi khi $b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)$, trên bảng đăng ký học cần $b_{\mathrm B}>204$ khối Brooklyn, hơn nửa bảng; kiểm biên $m_{\mathrm B}=0$.
- **Quyết định:** sửa — G22, vòng 1 hàng 103, 106; vòng 2 hàng 105; vòng 3 hàng 109, 110. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 6 hàng 9 (câu (b): chỉ mục phân cụm bỏ qua được nhiều khối Brooklyn). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 6 hàng 5 (ô (a) "phân cụm, hay $(h_i+m)(t_S+t_T)\le t_S+b_rt_T$: chỉ mục", ghi chú dòng 569). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 6 hàng 4 (ô Chọn (a) "(1) hay (2): chỉ mục"; dòng hiển thị (1) phân cụm $h_i(t_S+t_T)+t_S+b\,t_T\le t_S+b_rt_T$, (2) không phân cụm, kèm chú giải; "(b) phân cụm, khúc Brooklyn dài: chỉ mục."; (1) theo Mệnh đề 12.17(c), điều phối viên duyệt, mục 14 R18); 39 → 39. Bản v36 (rà chính xác v35): công thức (1) theo Mệnh đề 12.17(c), $(h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1)(t_S+t_T)+t_S+b\,t_T\le t_S+b_rt_T$, hai dòng `aligned`; bản v35 thiếu chuỗi lá; 39 → 39. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 6 hàng 3 (điều kiện (3) $b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)$ lấy từ lời giải Bài tập 12.16 (b), `exercises.md` dòng 543: cây chỉ dùng để nhảy qua $b_{\mathrm B}$ khối Brooklyn; ô Chọn (a) "(1) hoặc (2): chỉ mục", (b) "thường quét; (3): chỉ mục"; chú giải thêm "(3) (b) phân cụm, $b_{\mathrm B}$ khối Brooklyn"; bỏ dòng "(b) phân cụm, khúc Brooklyn dài: chỉ mục."; số `takes` 204 không lên trang); 39 → 40. Giai đoạn 2, v39 (sửa ba mục nhẹ của rà chính xác v38): chú giải (3) "phân cụm, bỏ $b_{\mathrm B}$ khối Brooklyn". Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối của mạch 6): `triage-gd2-v6-m67` mạch 6 hàng 1 (D1: hàng thứ ba của `aligned`, $\texttt{takes}\colon\ b_{\mathrm B}\cdot\tA{0{,}1}>\tB{4}+4\cdot4{,}1=20{,}4\iff b_{\mathrm B}>204>400/2$, nguyên số của lời giải Bài tập 12.16, `exercises.md` dòng 545), hàng 2 (ô Chọn "(1)/(2) đúng: chỉ mục", "thường quét; (3) đúng: chỉ mục"; ô Cách (b) "quét; hai khoảng" để giữ 40); 40 → 40, cao 688.

#### `lec12-s06-06` — Câu hỏi tự kiểm tra

- **Mặt trang:** "**Câu hỏi:** trả lời và nêu kết quả đã dùng." (10); `ol`: "Vì sao tìm nhị phân đọc tối đa 9 trong 400 khối?" (12; hàng 107, câu 1 hỏi "vì sao"); "B+-Tree bậc 6, 20 khóa: tối đa mấy mức?" (9); "NOT trên bitmap vì sao phải AND với $E$?" (9).
- **Mục tiêu:** 1, 2, 4. **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Ghi chú diễn giả (lời giải):** (1) mỗi vòng giữ nhiều nhất nửa số khối: $400\to200\to\cdots\to1$, 9 vòng, $\lfloor\log_2 400\rfloor+1=9$ (Mệnh đề 12.7(b)); (2) 3 mức, $\lceil\log_3 20\rceil=3$ vì $9<20\le27$ (Định lý 12.14); (3) bản ghi đã xóa có bit 0, thành 1 sau phép bù (Thuật toán 12.33); câu (2) khi tìm thấy khóa còn đọc thêm một khối bản ghi. Câu hỏi mở rộng (A10, điều phối viên quyết 2026-12-20): trên bảng đăng ký học, giữ ba mức trên của cây trong bộ nhớ, 7 bản ghi khớp nằm rải rác, chỉ mục không phân cụm có còn nhanh hơn quét không? Lời giải: đọc lá và 7 khối bản ghi, $(1+7)\cdot4{,}1=32{,}8<44$ ms, nên vẫn nhanh hơn; mốc $m\le6$ của `s06-03` đổi khi bộ đệm giữ các mức trên.
- **Quyết định:** sửa — NT15, vòng 1 hàng 107 (chỉ câu 1); vòng 3 hàng 114 (A10: câu hỏi 32,8 ms ở ghi chú diễn giả; trang 40/40 giữ ba câu), 116 (lời giải ở ghi chú diễn giả).

#### `lec12-s06-07` — Bài tập về nhà

- **Mặt trang:** bảng `Mục | Bài tập` (mỗi bài ở mục cung cấp kiến thức cuối cùng nó cần; tên mục không kèm số, G40):
  - "Mô hình chi phí I/O và phép chọn" | 12.1
  - "Chỉ mục có thứ tự và B+-Tree" | 12.2, 12.5, 12.9 (trên lớp), 12.10, 12.14, 12.17
  - "Chỉ mục băm" | 12.3, 12.6, 12.7, 12.11 (trên lớp), 12.12
  - "Bitmap Index và chỉ mục đảo" | 12.4, 12.13 (trên lớp), 12.15 (trên lớp), 12.18
  - "Chọn cấu trúc theo loại truy vấn" | 12.8, 12.16 (trên lớp)
  - liên kết: "[Ghi chú bài giảng](material-viewer.html?doc=materials/lec-12/lecture-note.md&deck=lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html) · [Bài tập](material-viewer.html?doc=materials/lec-12/exercises.md&deck=lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html)"
- **Mục tiêu:** tất cả. **Số đếm:** 50 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** 12.1–12.4 nằm trong ghi chú; 12.16 có lời giải trên trang trước; 12.9, 12.11, 12.13, 12.15 làm ở phần bài tập trên lớp.
- **Quyết định:** sửa — NT15, BT-DSFA-11, G40.

#### `lec12-s06-08` — Tài liệu tham khảo

- **Mặt trang:** `ul`: Silberschatz, A., Korth, H. F., Sudarshan, S. (2019). *Database System Concepts*, ấn bản 7, McGraw-Hill: §12.3, §13.2–13.5, §14.1–14.5, §14.9, §15.2–15.5, §24.3, §24.5. Cormen, T. H., Leiserson, C. E., Rivest, R. L., Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press: Chương 2, 18. Liên kết "Ghi chú bài giảng" qua trình xem. Dòng nối (NT15, G19): "Bài 13: sắp xếp ngoài bộ nhớ và phép kết nối." (11)
- **Số đếm:** 59 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** Bài 13 dùng cùng mô hình chi phí $b\,t_T+S\,t_S$ cho sắp xếp ngoài bộ nhớ và phép kết nối.
- **Quyết định:** sửa — NT15 (G19: thêm dòng nối sang bài sau, NT15 cụ thể hơn NT9).

### Mạch 7 — Bài tập trên lớp (recitation, `<section>` ngoài riêng sau "Tổng kết", `#/7`)

**Trạng thái (2026-12-22): hết sáu lượt (E4).** Ba chu kỳ (sáu lượt chấm Claude CLI) đã xong; lần sửa cuối theo `triage-gd2-v6-m67.md` ở bản v40, không chấm lại. M7 còn Ý đồ, Hiểu, Trực quan, Liên kết, Từ LT 8,5, Dẫn dắt 8,0 (Cân bằng 9,0); lý do và chỗ chặn ở mục 14, "Còn thiếu sau sáu lượt".

Ghi chú diễn giả của mọi trang recitation chỉ gồm gợi ý, lời giải, nhầm lẫn dễ gặp và nguồn bài sách (NT-DSFA-12). Nguồn sách ở ghi chú diễn giả; mặt trang đề bài ghi số hiệu "Bài tập 12.k" trong dòng "**Câu hỏi (Bài tập 12.k):**" (NT24, G21; NT-DSFA-8 cho phép nguồn ở ghi chú). Lời giải khớp `exercises.md` (BT-DSFA-11).

**Ngoại lệ số trang (Q7, NT-DSFA-11; NT-DSFA-13(a) từ 2026-12-21):** recitation Bài 12 có 14 trang (trang tiêu đề mạch và 13 trang nội dung), trên khoảng 6–10 trang. Giai đoạn 2 thêm `s07-02b` (lần chèn 31: chép, chuyển, gốc mới) và `s07-10` (bảng bốn bài và bất biến, trang cuối). Thứ tự: `s07-00`, `s07-01`, `s07-02`, **`s07-02b`**, `s07-03`, `s07-04`, `s07-05`, `s07-05b`, `s07-06`, `s07-07`, `s07-08`, `s07-09`, `s07-09b`, **`s07-10`**. Thời lượng: 12.9 17 phút, 12.11 15, 12.13 10, 12.15 14, trang tiêu đề và `s07-10` 4; tổng 60. Trước đó: Tác giả cho phép riêng Bài 12 (2026-12-20, nhật ký yêu cầu hàng 47; hàng 118 của bảng phân loại): tách lời giải Bài tập 12.11 (`s07-05`, `s07-05b`) và 12.15 (`s07-09`, `s07-09b`) để mặt trang có đủ mã băm, các mục của thư mục, bất biến và ba lượt đống. Thời lượng vẫn 60 phút.

#### `lec12-s07-00` — 7. Bài tập trên lớp (trang tiêu đề mạch)

- **Mặt trang (bản đóng băng v27):** "7." + "Bài tập trên lớp"; dòng dẫn: "Bốn bài chạy tay tách nút, tách thùng, phép trên bit, trộn bằng đống, kiểm bất biến sau mỗi bước." (20 ≤ 25, `LEAD25`); từ khóa: "dựng B+-Tree · tách thùng · bitmap theo khoảng · ít nhất k trong q · bất biến".
- **Ghi chú diễn giả:** bốn bài dùng Thuật toán 12.20, 12.28, 12.33 và đống của Bài 10: B+-Tree và băm mở rộng khi chèn mười khóa, Bitmap Index theo khoảng lương, trộn $q$ danh sách bằng đống; bài cuối dựng thuật toán chưa giảng.
- **Quyết định:** sửa — NT-DSFA-4, NT-DSFA-10; vòng 2 hàng 114; vòng 3 hàng 120. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 1 (dòng dẫn nêu kiểm bất biến sau mỗi bước; từ khóa "bất biến").

#### `lec12-s07-01` — Bài tập: dựng B+-Tree bậc 4

- **Mặt trang (bản đóng băng v24):**
  - "B+-Tree rỗng, mỗi nút tối đa $n=4$ con trỏ."
  - "**Quy ước:** nút trong tách 3 | 2 con trỏ."
  - "Chèn lần lượt 2, 3, 5, 7, 11, 17, 19, 23, 29, 31."
  - "**Câu hỏi (Bài tập 12.9):**"
  - danh sách đánh số: "(a) dựng cây sau mười khóa, ghi cây sau mỗi lần tách;"; "(b) chèn 9; (c) chèn tiếp 10; (d) chèn tiếp 8."
- **Mục tiêu:** 2. **Số đếm:** 59 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** nguồn: Silberschatz và cộng sự 2019, bài 14.3(a), 14.4(a)–(c), tr. 679–680; gợi ý: mỗi khóa mới lớn hơn mọi khóa đã có nên luôn vào lá cuối; lá tối đa $n-1=3$ khóa, lá 4 khóa tách 2 | 2; nhầm lẫn: chép khóa lên khi tách nút trong (đúng là chuyển lên).
- **Quyết định:** sửa — Bài tập 12.9; NT24 (G21): dòng nguồn trên mặt trang thay bằng số hiệu; vòng 2 hàng 115. Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s07-02` — Bài tập: dựng B+-Tree bậc 4, chèn mười khóa

- **Hình:** `recit-bplus-a-slide.svg` (vòng 2 hàng 116; vòng 3 hàng 123): khung trái gốc tạm (khóa 5, 11, 19, 29, con trỏ $P_1,\ldots,P_5$), nhãn "5 con, tối đa 4"; ngoặc $P_1$–$P_3$ và $P_4$, $P_5$ với nhãn "3 trái, 2 phải", vạch chia qua 19; khung phải "sau tách": [5 | 11], [29], gốc mới [19]; 29 nét đứt, nhãn "chép 29" ở lá; 19 nét liền, nhãn "chuyển 19" ở gốc (vòng 1 hàng 112); năm nhãn, mỗi nhãn ≤ 5 âm tiết (NT25).
- **Mặt trang (bản đóng băng v30):**
  - "**Lời giải:**"
  - "Nhắc lại: tách lá chép khóa đầu lá mới; tách nút trong chuyển khóa thứ $t=\lceil(n+1)/2\rceil$."
  - bảng: Chèn | Tách | Khóa lên cha | Gốc sau khi chèn
    - 7 | [2, 3], [5, 7] | 5 | [5]
    - 17 | [5, 7], [11, 17] | 11 | [5 | 11]
    - 23 | [11, 17], [19, 23] | 19 | [5 | 11 | 19]
    - 31 | [19, 23], [29, 31] | 29; 19 chuyển lên | [19]
  - hình `recit-bplus-a-slide.svg`
- **Mục tiêu:** 2. **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Ghi chú diễn giả (tới 250):** khi chèn 31, gốc tạm có con trỏ $P_1,\ldots,P_5$ và khóa 5, 11, 19, 29; $t=\lceil5/2\rceil=3$: nút trái [5 | 11], nút phải [29], khóa 19 chuyển lên gốc mới; kiểm: mỗi lá 2 khóa, đúng Bài tập 12.2.
- **Giai đoạn 2:** khung "gốc tạm" và nhãn "chép 29", "chuyển 19", "19 vẫn ở lá" chuyển sang `recit-bplus-31-slide.svg` của `s07-02b`; `recit-bplus-a-slide.svg` chỉ giữ cây sau mười khóa (lời giải câu (a)), để hai trang không vẽ trùng một lần tách. Mặt trang không đổi.
- **Quyết định:** sửa — Bài tập 12.9(a), vòng 1 hàng 112; vòng 2 hàng 116, vòng 3 hàng 123 (chỉ hình). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 3 ("chuyển khóa thứ $t$"). Giai đoạn 2, vòng 3 (Claude CLI): rà v27 (bản `471f385`): $t=\lceil(n+1)/2\rceil$ định nghĩa trên mặt trang. Giai đoạn 2, vòng 6: `triage-gd2-v6-m67` mạch 7 hàng 4 (tiêu đề "…, chèn mười khóa"); 29 → 29.

#### `lec12-s07-02b` — Bài tập: dựng B+-Tree bậc 4, chèn 31

- **Chức năng:** lần tách cuối của câu (a): lá tách và chép 29, gốc tách và chuyển 19 lên gốc mới, cây cao thêm một mức; nêu lý do chép ở lá và chuyển ở nút trong. Đây cũng là ví dụ tạo gốc mới mà mạch 3 chỉ nêu ở bảng `s03-13`. Mục tiêu: 2. Loại: chuỗi trạng thái, hình.
- **Thao tác của sinh viên:** theo ba chặng, chỉ khóa nào còn ở lá, khóa nào rời nút trong; đếm con trỏ của gốc tạm, tính $t$.
- **Đối tượng trung tâm:** cây sau 29 và lần chèn 31.
- **Dữ kiện, ký hiệu kế thừa:** bảng tách của `s07-02`; $t=\lceil(n+1)/2\rceil$ của `s03-10`, `s03-13`; quy ước 3 | 2 của `s07-01`.
- **Kiến thức đầu vào:** Thuật toán 12.20 (tách lá, tách nút trong, tạo gốc mới).
- **Sản phẩm học tập:** phân biệt chép (lá giữ mọi khóa) với chuyển (nút trong chỉ giữ mốc); thấy chiều cao chỉ tăng khi gốc tách.
- **Bằng chứng:** câu (c) của bài (`s07-03`: lá [5, 7, 9] tách, 9 chép lên cha); `s03-14` nêu "cây chỉ cao thêm khi gốc tách".
- **Tiêu đề:** cùng mẫu với các trang lời giải của bài. Vòng 6 (`triage-gd2-v6-m67` mạch 7 hàng 4): tiêu đề theo nội dung, như `s07-02b` ("…, chèn 31"), vì kiểu in hoa đổi "(a)" thành "(A)".
- **Hình:** `recit-bplus-31-slide.svg` (mục 5): ba chặng "trước", "tách lá" (gốc tạm 5 con, 29 "chép"), "tách gốc" (gốc mới [19], 19 "chuyển", "cao thêm 1").
- **Mặt trang (bản đóng băng v27):**
  - "**Lời giải:**"
  - "Tách lá: 29 chép lên cha, vẫn ở lá; lá giữ mọi khóa."
  - "Tách gốc 5 con: 19 chuyển lên gốc mới; nút trong chỉ giữ mốc."
  - hiển thị (không đếm): $\begin{aligned}&t=\lceil(4+1)/2\rceil=3\\ &P_1,P_2,P_3\mid P_4,P_5\\ &K_t=K_3=19\\ &h_i=2\ \to\ 3\end{aligned}$
  - hình `recit-bplus-31-slide.svg`
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Ghi chú diễn giả (tới 250):** lá giữ mọi khóa vì bản ghi được tìm ở lá, nên khóa đầu của lá mới chỉ được chép lên cha; khóa ở nút trong chỉ là mốc chia khoảng, nên khóa giữa của nút trong rời nút và lên cha. Trước khi chèn 31: lá [2, 3], [5, 7], [11, 17], [19, 23, 29], gốc [5 | 11 | 19] có 4 con. 31 vào lá cuối, 4 khóa vượt 3, tách 2 | 2: [19, 23], [29, 31]; gốc nhận 29, có 5 con, vượt 4; $t=3$: trái $P_1,P_2,P_3$ với mốc 5, 11, phải $P_4,P_5$ với mốc 29, $K_3=19$ lên gốc mới. Mọi lá cùng xuống một mức. Nhầm lẫn hay gặp: để 19 lại ở nút trái, hay bỏ 29 khỏi lá. Nguồn: Silberschatz và cộng sự 2019, bài 14.3(a), tr. 679; ghi chú §2.4 (Thuật toán 12.20).
- **Số liệu tính lại:** khớp hàng 23 và 31 của bảng `s07-02`; $\lceil5/2\rceil=3$; chiều cao 2 → 3.
- **Quyết định:** thêm — giai đoạn 2, E1, NT-DSFA-13(a); Codex mạch 7 vòng 5 (Hiểu trực quan 8: chép và chuyển chưa được giải thích); Codex mạch 3 (ví dụ tạo gốc mới). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 3 (dòng $K_t=K_3=19$). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 7 hàng 4 (hình: năm con trỏ của gốc tạm đánh số 1–5, vạch đứt giữa 3 và 4 qua ô 19, nhãn "K3").

#### `lec12-s07-03` — Bài tập: dựng B+-Tree bậc 4, chèn 9, 10, 8

- **Hình:** `recit-bplus-d-slide.svg`; cây sau câu (d), đường tìm 8 qua mốc 9 của nút [5 | 9 | 11], nhãn khoảng ở hai nhánh kề mốc 9: $[5,9)$, $[9,11)$ (vòng 1 hàng 114, vòng 2 hàng 117, vòng 3 hàng 125; đủ bốn khoảng chỉ khi hình còn ≤ 7 phần tử có nhãn); chở trạng thái lá sau tách ở (c).
- **Mặt trang (bản đóng băng v27):**
  - "**Lời giải:**"
  - danh sách đánh số: "(b) 9 vào lá [5, 7], không tách."; "(c) 10: lá [5, 7, 9] tách; cha nhận 9."; "(d) $8<9$: vào lá [5, 7], không tách."
  - hình `recit-bplus-d-slide.svg`
- **Mục tiêu:** 2. **Số đếm:** 28 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Ghi chú diễn giả:** (c) lá tạm [5, 7, 9, 10] tách thành [5, 7], [9, 10]; lá cũ giữ $\lceil4/2\rceil=2$ khóa, 9 chép lên, cha [5 | 9 | 11] có 4 con, không vượt $n$; (d) 8 thuộc $[5,9)$; kiểm cây cuối: chuỗi lá 2, 3, 5, 7, 8, 9, 10, 11, 17, 19, 23, 29, 31; $h_i=3\le\lceil\log_2 13\rceil=4$.
- **Quyết định:** sửa — Bài tập 12.9(b)–(d), G21, vòng 1 hàng 114; vòng 2 hàng 117; vòng 3 hàng 125 (mô tả hình). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 5 (nhãn "4 con: không tách" trên hình). Giai đoạn 2, vòng 6: `triage-gd2-v6-m67` mạch 7 hàng 4 (tiêu đề "…, chèn 9, 10, 8"); 28 → 28.

#### `lec12-s07-04` — Bài tập: băm mở rộng cho mười khóa

- **Mặt trang:** bảng một hàng `Khóa | 2 | 3 | 5 | 7 | 11 | 17 | 19 | 23 | 29 | 31` (1; số trong ô không đếm, như G2 ở `s07-06`; vòng 3 hàng 127); "$h(x)=x\bmod8$ viết 3 bit, bắt đầu $g=0$; thùng chứa 3 bản ghi." (12); "**Quy ước:** tra $g$ bit đầu; thùng đầy, $g_j=3$: nối thùng tràn." (12; vòng 3 hàng 126: luật dừng chỉ chạy khi thùng đầy, vì bước 2 của Thuật toán 12.28 chèn khi còn chỗ; sau 19, C có $g_C=3$ mà chỉ chứa [2]; khớp quy ước "kiểm luật dừng dùng $g_j=3$" của `exercises.md` 12.11; vòng 3 hàng 127: quy ước tiền tố); "**Câu hỏi (Bài tập 12.11):**" (5; G21); `ol`: "(a) tính $h(x)$ của mười khóa;" (6); "(b) chèn lần lượt; sau mỗi lần tách, ghi $g$, các mục, nội dung, $g_j$ từng thùng;" (17); "(c) ghi cấu trúc cuối." (5). Bảy dòng (≤ 8).
- **Mục tiêu:** 3. **Số đếm:** 58 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** nguồn: Silberschatz và cộng sự 2019, bài 24.6, tr. 1205; gợi ý: viết $h(x)$ thành 3 bit trước; nhầm lẫn: nhân đôi bảng khi $g_j<g$.
- **Quyết định:** sửa — Bài tập 12.11, G21; vòng 2 hàng 118; vòng 3 hàng 126, 127.

#### `lec12-s07-05` — Bài tập: băm mở rộng cho mười khóa, lời giải (1)

- **Chức năng:** câu (a) và các lần tách có nhân đôi của câu (b) (hàng 116). Mục tiêu: 3. Loại: bảng vết.
- **Mặt trang (bản đóng băng v40):**
  - "**Lời giải:**"
  - "(a) Giá trị băm 3 bit:"
  - bảng: Khóa: 2 3 5 7 11 17 19 23 29 31
    - $h(x)$ | 010 | 011 | 101 | 111 | 011 | 001 | 011 | 111 | 101 | 111
  - "(b) Thùng đầy, nhân đôi, tách:"
  - hiển thị (không đếm): $\tD{g_j}=\tC{g}<3\ \Rightarrow\ 2^{\tC{g}-\tD{g_j}}=1\ \Rightarrow\ \tC{g}\leftarrow\tC{g}+1$
  - bảng: Chèn | Trước tách | $g$ | Thùng (mục) [khóa] $g_j$
    - 7 | $g_A=g=0$ | 1 | A (0) [2, 3] 1; B (1) [5, 7] 1
    - 17 | $g_A=g=1$ | 2 | A (00) [17] 2; C (01) [2, 3, 11] 2; B (10, 11) [5, 7] 1
    - 19 | $g_C=g=2$ | 3 | A (000, 001) [17] 2; C (010) [2] 3; D (011) [3, 11, 19] 3; B (100–111) [5, 7] 1
- **Mục tiêu:** 3. **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Ghi chú diễn giả (tới 250):** chèn 7: A [2, 3, 5] đầy, $g_A=g=0$, nhân đôi, tách theo bit đầu, 5 sang B; chèn 11 vào A; chèn 17: A đầy, $g_A=g=1$, nhân đôi, tách A theo bit thứ hai, 2, 3, 11 sang C; chèn 19: C đầy, $g_C=g=2$, nhân đôi, tách C theo bit thứ ba; chèn 23 vào B; B (100–111) là bốn mục 100, 101, 110, 111 cùng trỏ B; cột "Trước tách": thùng đầy có độ sâu cục bộ bằng độ sâu toàn cục, nên mỗi lần tách trên trang này đều nhân đôi; khóa 11 qua ba trạng thái theo địa chỉ 0, 01, 011; C vẫn tách được vì $g_C=2<3$, và $g_C=g$ nên nhân đôi trước (vòng 3 hàng 128, phần ghi chú diễn giả).
- **Quyết định:** tách — vòng 1 hàng 116, 118 (ngoại lệ 12 trang của tác giả); vòng 2 hàng 119, 120; vòng 3 hàng 128 (ghi chú diễn giả), 129. Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 7 hàng 7 ("(b) Thùng đầy, tách:"). Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 7 hàng 3 (D9: "(b) Thùng đầy, nhân đôi, tách:", cả ba hàng 7, 17, 19 có $g_j=g$); 28 → 30. Giai đoạn 2, v39 (sửa ba mục nhẹ của rà chính xác v38): cột "Thùng (mục) [khóa] $g_j$" thay "[nội dung]" để giữ 30; "(a) Giá trị băm 3 bit:"; 30 → 30.

#### `lec12-s07-05b` — Bài tập: băm mở rộng cho mười khóa, lời giải (2)

- **Chức năng:** lần tách không nhân đôi và cấu trúc cuối, câu (b), (c) (hàng 117). Mục tiêu: 3. Loại: trạng thái trước và sau, hình.
- **Hình:** `recit-hash-29-slide.svg` (mới; vòng 2 hàng 121): hai khung "trước 29" (B [5, 7, 23], bốn mục 100–111) và "sau 29" (B [5, 29] với mục 100, 101; E [7, 23] với mục 110, 111; ô thứ ba của E nét đứt ghi 31, nhãn "chèn tiếp 31"); tám mục của bảng cuối 000–111 và năm thùng A–E với $g_j$; tiền tố chung của các mục trỏ cùng thùng khoanh lại, nhãn "2 bit tự do" ở B khung trước, "1 bit tự do" ở B, E khung sau, số 4 và 2 cạnh nhóm đường nối (vòng 3 hàng 130; nhãn ≤ 5 âm tiết).
- **Mặt trang (bản đóng băng v38):**
  - "**Lời giải:**"
  - "Chèn 29: B đầy và $g_B<g$, nên tách B, không nhân đôi."
  - hiển thị (không đếm): $\begin{aligned}&g_B=1<g=3\\ &2^{g-g_B}=2^{3-1}=4\ \to\ 2^{3-2}=2\end{aligned}$
  - "Chèn 31 vào E [7, 23, 31]."
  - "Mười khóa: không thùng nào phải nối tràn."
  - hiển thị (không đếm): $\underbrace{2}_{A}{+}\underbrace{1}_{C}{+}\underbrace{1}_{D}{+}\underbrace{2}_{B}{+}\underbrace{2}_{E}=8=2^3$
  - hình `recit-hash-29-slide.svg`
- **Số đếm:** 29 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Ghi chú diễn giả (tới 250):** 29 (101) tới B; tách B theo bit thứ hai: 5, 29 (10*) ở lại B, 7, 23 (11*) sang E, cả hai $g_j=2$; cấu trúc cuối: mục 000, 001 trỏ A [17]; 010 trỏ C [2]; 011 trỏ D [3, 11, 19]; 100, 101 trỏ B [5, 29]; 110, 111 trỏ E [7, 23, 31]; kiểm (I2): $2^{3-2}+2^{3-3}+2^{3-3}+2^{3-2}+2^{3-2}=8$.
- **Giai đoạn 2:** hình thêm ô trái "chèn 19": C (01) [2, 3, 11], $g_C=g=2$, một mục, nhãn "nhân đôi"; ô "trước 29" thêm nhãn "chỉ tách" ($g_B=1<3$, bốn mục). Mặt trang không đổi (21). Số liệu: $h(19)=19\bmod8=3=011$, tiền tố 01, C đầy với $g_C=g$; $h(29)=29\bmod8=5=101$, B đầy với $g_B<g$; sau tách B (100, 101) [5, 29], E (110, 111) [7, 23]. Lý do: Codex mạch 7 vòng 5 (Trực quan hóa 8: nguyên nhân nhân đôi đặt cạnh trường hợp chỉ tách). Chèn 27 của Codex bị bác (không có trong đề sách, NT24).
- **Quyết định:** thêm — vòng 1 hàng 117, 118 (ngoại lệ 12 trang của tác giả); vòng 2 hàng 121, 122; vòng 3 hàng 130, 131. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 6 (bit của mục 01 khoanh trên hình). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 7 hàng 5 (nhãn khung "trước 19: nhân đôi", "trước 29: chỉ tách"; "0 bit tự do" dưới C). Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 7 hàng 2 (D8: "Mười khóa: không thùng nào phải nối tràn."; biên tập viên sửa dòng $2+1+1+2+2=8=2^3$ tràn 614/600 bằng khoảng cách dấu "+"); 21 → 29. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối của mạch 7): `triage-gd2-v6-m67` mạch 7 hàng 3 (nhãn "(c) cuối: sau 31" thay "sau 29": câu (c) của Bài tập 12.11 "ghi cấu trúc cuối cùng"); 29 → 29.

#### `lec12-s07-06` — Bài tập: Bitmap Index trên lương theo bốn khoảng

- **Mặt trang (bản đóng băng v35):**
  - bảng: Bản ghi: 1 2 3 4 5 6 7 8 9 10 11 12
    - Lương (nghìn): 65 90 40 95 60 87 75 62 80 72 92 80
  - bảng: Khoảng | Lương (nghìn)
    - S1 | dưới 50
    - S2 | 50 tới dưới 60
    - S3 | 60 tới dưới 70
    - S4 | từ 70
  - "11 mức lương; theo khoảng: 4 bitmap."
  - "**Câu hỏi (Bài tập 12.13):**"
  - danh sách đánh số: "(a) dựng Bitmap Index trên lương theo bốn khoảng S1–S4;"; "(b) truy vấn: khoa Finance (bản ghi 2, 9), lương từ 80 nghìn; nêu các bước, các bitmap trung gian."
- **Mục tiêu:** 4. **Số đếm:** 59 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** nguồn: Silberschatz và cộng sự 2019, bài 14.13, tr. 681; gợi ý: khoảng lương không trùng ranh giới 80 000; nhầm lẫn: lấy S4 làm kết quả cuối mà không kiểm lương.
- **Quyết định:** sửa — Bài tập 12.13, G2, G21, vòng 1 hàng 119; vòng 2 hàng 124; dữ kiện thành bảng, không đổi dữ kiện; vòng 3 hàng 132. Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 7 hàng 3 (dòng "11 mức lương; theo khoảng: 4 bitmap.", Nhận xét 12.35); 52 → 59.

#### `lec12-s07-07` — Bài tập: Bitmap Index trên lương theo bốn khoảng, lời giải

- **Mặt trang (bản đóng băng v40):**
  - bảng: Bitmap: 1 2 3 4 5 6 7 8 9 10 11 12
    - S1: `001000000000`
    - S2: `000000000000`
    - S3: `100010010000`
    - S4: `010101101111`
    - Finance: `010000001000`
    - Finance AND S4: `010000001000`
    - Lương: 65 90 40 95 60 87 75 62 80 72 92 80
  - "**Lời giải:** S4 gồm cả lương dưới 80 (bản ghi 7, 10)."
  - "AND không đọc khối nào; kiểm bản ghi 2, 9: cả hai thỏa; quét 4 khối rẻ hơn:"
  - hiển thị (không đếm): $\begin{gathered}2\,(\tB{4}+\tA{0{,}1})=8{,}2\ \text{ms}>4{,}4\ \text{ms}=\tB{4}+\underbrace{4}_{12/3}\cdot\tA{0{,}1}\\ \texttt{takes}\colon\ k\,(\tB{4}+\tA{0{,}1})\le\tB{4}+400\cdot\tA{0{,}1}=44\iff k\le10\end{gathered}$
- **Mục tiêu:** 4. **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Ghi chú diễn giả:** S4 gồm bản ghi 2, 4, 6, 7, 9, 10, 11, 12; S3 gồm 1, 5, 8; S1 gồm 3; AND cho bản ghi 2, 9; Wu 90 000, Singh 80 000: kết quả Wu, Singh.
- **Quyết định:** sửa — Bài tập 12.13, hàng 121. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 7 hàng 1 ("Lời giải:" nêu S4 gồm cả lương dưới 80 ở bản ghi 7, 10, rồi kiểm bản ghi 2, 9; ô S4 cột 7, 10 và ô lương 75, 72 tô `ix-hit`; (b′) và trục lương bác, NT24). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 7 hàng 1 (lời giải tách hai đoạn; "AND không đọc khối nào; đọc khối bản ghi 2, 9 để kiểm lương"; 32 → 39). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 7 hàng 4 (dòng $2\,(4+0{,}1)=8{,}2>4{,}4=4+4\cdot0{,}1$: đọc khối bản ghi 2, 9 so với quét 4 khối); 39 → 39. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối): `triage-gd2-v6-m4567` mạch 7 hàng 1 (D7: "AND không đọc khối nào; kiểm lương 2, 9: cả hai thỏa; quét 4 khối rẻ hơn:"; dòng công thức ghi đơn vị ms); 39 → 40. Giai đoạn 2, v39 (sửa ba mục nhẹ của rà chính xác v38): "kiểm bản ghi 2, 9". Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối của mạch 7): `triage-gd2-v6-m67` mạch 7 hàng 2 (D4: $\underbrace{4}_{12/3}$, Ví dụ 12.2 dòng 121; D5: dòng $\texttt{takes}\colon\ k\,(4+0{,}1)\le4+400\cdot0{,}1=44\iff k\le10$, khớp "hòa vốn 10 khối rời" của `s06-00`, `s06-03`); 40 → 40, cao 694.

#### `lec12-s07-08` — Bài tập: tài liệu chứa ít nhất k trong q từ khóa

- **Mặt trang (bản đóng băng v24):**
  - "Danh sách đảo $L(x_1),\ldots,L(x_q)$ tăng nghiêm ngặt; đặt $T=\sum_i\lvert L(x_i)\rvert$."
  - hiển thị (không đếm): $\begin{aligned}L(\text{data})&=[1,2]\\ L(\text{clean})&=[1,3]\\ L(\text{base})&=[2,3]\end{aligned}\qquad q=3,\ k=2,\ T=6,\quad 1\le k\le q$
  - "**Câu hỏi (Bài tập 12.15):** tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa."
  - danh sách đánh số: "(a) đề xuất thuật toán hiệu quả, giải thích vì sao đúng;"; "(b) tính chi phí theo $q$ và $T$."
  - "**Nhắc lại:** đống $q$ phần tử: lấy ra, chèn $O(\log q)$; vun đống $O(q)$."
- **Mục tiêu:** 4. **Số đếm:** 58 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** nguồn bài sách (DSC Chương 15, bài 15.13, tr. 738); dữ kiện ba tài liệu là Ví dụ 12.24 của ghi chú, $T=2+2+2=6$; đống là đống nhị phân nhỏ nhất của Bài 10; gợi ý: một đống nhỏ nhất giữ một phần tử của mỗi danh sách; nhầm lẫn: trộn lần lượt từng danh sách vào một danh sách đếm tốn tới $T(q+1)/2$ phép so sánh khi các danh sách cùng dài.
- **Quyết định:** sửa — Bài tập 12.15, G21, G33; vòng 2 hàng 127 (điều phối viên nhận); vòng 3 hàng 135, 137; Thuật toán 12.39 không giảng để bài này đòi dựng thuật toán (mục 0). Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s07-09` — Bài tập: tài liệu chứa ít nhất k trong q từ khóa, lời giải (1)

- **Chức năng:** các bước của thuật toán, đủ khởi tạo, hai vòng lặp và kết thúc, đúng Thuật toán 12.39 bước 1–2 (vòng 1 hàng 125; vòng 2 hàng 129, 130; vòng 3 hàng 138). Mục tiêu: 4. Loại: thuật toán.
- **Mặt trang (bản đóng băng v24):**
  - "**Lời giải:**"
  - danh sách đánh số: "Vun đống nhỏ nhất gồm (mã đầu, danh sách)."; "Lặp tới khi đống rỗng: $u$ là mã đỉnh, đếm bằng 0."
  - danh sách: "Còn đỉnh mã $u$: lấy ra, tăng đếm, đẩy cặp kế nếu còn."; "Đếm $\ge k$: xuất $u$."
- **Mục tiêu:** 4. **Số đếm:** 40 (`deck_lint.py --counts`, bản đóng băng v40; trang chữ, nhắm 30, trần 40).
- **Ghi chú diễn giả (tới 250):** khởi tạo: đống nhỏ nhất theo mã chứa cặp (mã đầu, danh sách) của mỗi danh sách, vun đống $O(q)$; danh sách trong cặp cho biết phải đẩy phần tử kế của danh sách nào; vòng trong lấy hết các cặp cùng mã $u$ ở đỉnh; thời gian đọc $q\,t_S+\sum_ib_i\,t_T$; cách của sách (trộn lần lượt) tốn tới $T(q+1)/2$ phép so và giữ danh sách đếm dài tới $T$.
- **Quyết định:** tách — vòng 1 hàng 118, 125; vòng 2 hàng 129, 130; vòng 3 hàng 138. Bước 1 viết "Vun đống nhỏ nhất gồm (mã đầu, danh sách)." (9) thay "Vun đống nhỏ nhất theo mã: (mã đầu, danh sách)." của bảng phân loại, đếm lại 10 chứ không phải 9 (trang sẽ 41); "theo mã" chuyển sang ghi chú diễn giả, không thay chữ bằng ký hiệu (NT17). Giai đoạn 2, vòng 1: mặt trang theo v24.

#### `lec12-s07-09b` — Bài tập: tài liệu chứa ít nhất k trong q từ khóa, lời giải (2)

- **Chức năng:** bất biến và vì sao đếm đúng (đề hỏi "vì sao đúng"), vết ba lượt đống, chi phí có nhãn (vòng 1 hàng 125, 126, 127; vòng 2 hàng 131, 132). Mục tiêu: 4. Loại: vết, hình.
- **Hình:** `kofq-heap-slide.svg` (vẽ lại; vòng 2 hàng 132): ba lượt đống trên ba tài liệu, $k=2$: (1, d) (1, c) (2, b) → xuất 1; (2, d) (2, b) (3, c) → xuất 2; (3, c) (3, b) → xuất 3; d, c, b là data, clean, base; phần tử lấy ra có dấu "↑", phần tử đẩy vào có dấu "↓"; nhãn theo lượt "đếm 2, đẩy 2", "đếm 2, đẩy 1", "đếm 2, đẩy 0" (vòng 3 hàng 145); "d hết" sau lượt 2; nhãn "đống rỗng" cuối khung 3 (vòng 3 hàng 143); mỗi nhãn ≤ 5 âm tiết.
- **Mặt trang (bản đóng băng v40):**
  - "**Lời giải:**"
  - "**Bất biến:** đống giữ đầu chưa lấy của mỗi danh sách tăng; đỉnh $u$ ở đầu mọi danh sách chứa $u$."
  - hiển thị (không đếm): $\underbrace{O(q)}_{(1)}+\underbrace{O(T\log(q+1))}_{(2)}$
  - chú giải công thức (không đếm): "(1) vun đống · (2) lấy/đẩy · (3) trộn"
  - hình `kofq-heap-slide.svg`
  - hiển thị (không đếm): $\begin{gathered}\underbrace{6}_{\uparrow}+\underbrace{3}_{\downarrow}=T+(T-q)\\ \lvert L(x_i)\rvert\ge1\Rightarrow T-q\ge0\\ \log_21=0,\ \log_2(1+1)=1\\ \underbrace{\tfrac{q+1}{2}\,T}_{(3)}\quad\underbrace{O(T\log(q+1))}_{(1)+(2)}\end{gathered}$
- **Số đếm:** 30 (`deck_lint.py --counts`, bản đóng băng v40; trang có hình, nhắm 20, trần 30).
- **Ghi chú diễn giả (tới 250):** mỗi danh sách góp tối đa một lần vào phép đếm của $u$, vì danh sách tăng nghiêm ngặt (vòng 3 hàng 140); bất biến đầy đủ: đống chứa đúng phần tử nhỏ nhất chưa lấy của mỗi danh sách còn phần tử; danh sách tăng nghiêm ngặt, nên khi đỉnh là $u$ thì mọi danh sách chứa $u$ đều có $u$ ở đầu, và bước lấy ra đếm đúng số danh sách chứa $u$; định danh ra theo thứ tự không giảm; (1) vun đống, (2) $T$ lần lấy ra và tới $T-q$ lần đẩy vào, mỗi lần $O(\log q)$; vết: $q=3$, $T=6$: lấy 6 $=T$, đẩy 3 $=T-q$ (2, 1, 0 theo lượt; vòng 3 hàng 145); $k=3$: rỗng.
- **Quyết định:** sửa — vòng 1 hàng 118, 125, 126, 127 (ngoại lệ 12 trang của tác giả); vòng 2 hàng 131, 132; vòng 3 hàng 140, 143, 145. Giai đoạn 2, vòng 1: mặt trang theo v24. Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 9 (phần "đẩy 2" trên hình). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 7 hàng 2 (dòng $q=1\colon\ \log_2(1+1)=1$; câu bất biến mới; hình lượt 2 "đẩy (3, b)"). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 7 hàng 3, 4 (dòng $\log_21=0,\ \log_2(1+1)=1$ và $O(Tq)\to O(T\log(q+1))$; biên tập viên gộp hai dòng log thành một để MathML ẩn không chạm chân trang). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 7 hàng 1 ($\underbrace{6}_{\uparrow}+\underbrace{3}_{\downarrow}=T+(T-q)$; $\lvert L(x_i)\rvert\ge1\Rightarrow T-q\ge0$; $\frac{q+1}{2}T\to O(T\log(q+1))$; bỏ "$T=6,\ q=3$"; khối chuyển xuống dưới hình vì chạm chân trang); 30 → 30. Giai đoạn 2, vòng 6 (Claude CLI, lần sửa cuối của mạch 7): `triage-gd2-v6-m67` mạch 7 hàng 1 (chú giải "(1) vun đống · (2) lấy/đẩy · (3) trộn"; bất biến bỏ "nên"; dòng cuối $\underbrace{\tfrac{q+1}{2}\,T}_{(3)}\quad\underbrace{O(T\log(q+1))}_{(1)+(2)}$ thay "→", tên "trộn" theo tiêu đề `s05-10`); 30 → 30, cao 661.

#### `lec12-s07-10` — Tổng kết bốn bài tập: bất biến được kiểm

- **Chức năng:** trang cuối của recitation: đặt bốn bài cạnh nhau theo bước chạy tay và bất biến được kiểm; dòng "Kết luận:" trả lời câu hỏi của mạch (NT13). Không nội dung mới. Mục tiêu: 5 (và 2, 3, 4). Loại: bảng tổng kết.
- **Thao tác của sinh viên:** với mỗi bài, chỉ bước đã chạy và bất biến đã kiểm trên trạng thái cuối.
- **Đối tượng trung tâm:** bốn cấu trúc sau khi chạy tay.
- **Dữ kiện, ký hiệu kế thừa:** lời giải 12.9, 12.11, 12.13, 12.15 (`s07-02` … `s07-09b`); (I1)–(I3) của `s04-04b`; bất biến đống của `s07-09b`.
- **Kiến thức đầu vào:** mạch 3–5.
- **Sản phẩm học tập:** liên hệ giữa bước chạy tay và bất biến làm tra cứu sau đó đúng.
- **Bằng chứng:** Bài tập về nhà `s06-07`.
- **Tiêu đề:** cụm danh từ (NT16).
- **Mặt trang (bản đóng băng v35):**
  - bảng: Bài | Bước chạy tay | Bất biến | Số kiểm
    - 12.9 | tách lá, tách nút trong | lá cùng mức | $h_i=2\to3$, cả 5 lá
    - 12.11 | nhân đôi, tách thùng | thùng $j$ nhận $2^{g-g_j}$ mục | $2+1+1+2+2=8=2^3$
    - 12.13 | AND, lọc lương | S4 chứa mọi lương từ 80 | $2,4,6,9,11,12\in\text{S4}$
    - 12.15 | lấy ra, đẩy vào | đống giữ đầu chưa lấy mỗi danh sách | $(1,d)(1,c)(2,b)\to(2,d)(2,b)(3,c)\to(3,c)(3,b)$
  - "**Kết luận:** mỗi bước giữ bất biến, nên cấu trúc và kết quả vẫn đúng."
- **Số đếm:** 60 (`deck_lint.py --counts`, bản đóng băng v40; trần 60).
- **Ghi chú diễn giả:** 12.9 kiểm Định nghĩa 12.13 sau mỗi lần tách (lá cùng mức, nút đầy từ một nửa); 12.11 kiểm (I1)–(I3) bằng số mục $2^{g-g_j}$, tổng 8; 12.13 dùng bitmap theo khoảng S4 rồi lọc lương bản ghi 2, 9; 12.15 kiểm bất biến đống: đỉnh đống là định danh nhỏ nhất chưa xử lý. Nguồn: `exercises.md`, lời giải 12.9, 12.11, 12.13, 12.15.
- **Quyết định:** thêm — giai đoạn 2, E1, NT-DSFA-13(a); Codex mạch 7 vòng 5 (Ý đồ 7,5, Mạch dẫn dắt 7: không có trang khép mạch). Biến thể bitmap có ứng viên bị loại của Codex bị bác (dữ kiện không có trong đề sách, NT24). Giai đoạn 2, vòng 1: mặt trang theo v24 (tiêu đề "Tổng kết bốn bài tập: bất biến được kiểm"). Giai đoạn 2, vòng 2 (Claude CLI): `triage-gd2-v2-m4567` mạch 7 hàng 2 (cột "Số kiểm" với một phép kiểm mỗi bài). Giai đoạn 2, vòng 3 (Claude CLI): `triage-gd2-v3-m4567` mạch 7 hàng 3 (ô bất biến 12.11 "thùng $j$ nhận $2^{g-g_j}$ mục", 12.15 "đống giữ một mã mỗi danh sách còn mã"; ô số kiểm 12.15 ba tập đầu lượt). Giai đoạn 2, vòng 4 (Claude CLI): `triage-gd2-v4-m4567` mạch 7 hàng 5 (ô bất biến 12.15 khớp `s07-09b`), hàng 6 (ô 12.9 "cả 5 lá"; ô 12.15 ba lượt viết bằng mũi tên). Giai đoạn 2, vòng 5 (Claude CLI): `triage-gd2-v5-m4567` mạch 7 hàng 2 (ô 12.13 "$2,4,6,9,11,12\in\text{S4}$"; ô 12.15 ba lượt đống đầy đủ); 60 → 60.

## 7. Bảng `Mục tiêu | Trang deck | Bài tập` (NT34)

| Mục tiêu | Trang deck (trang sinh viên làm đúng việc của động từ in đậm) | Bài tập |
|---|---|---|
| 1. Tính thời gian quét, tìm nhị phân theo lần truyền, định vị | `s01-04b` (hai làn thời gian), `s01-05`; `s02-03` … `s02-07`; **`s02-04`** (Câu hỏi), **`s02-05`** (vết, thời gian), **`s02-05b`** (quy tắc bốn trường hợp), **`s02-06b`** (ngưỡng 330); `s06-03b`; `s06-06` câu 1; `s06-04`, `s06-05` | 12.1 (ghi chú); 12.14, 12.16 |
| 2. Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao | `s03-01` … `s03-14`; `s03-01b` (chèn vào chỉ mục tĩnh); **`s03-04b`** (đếm cây ít khóa nhất, trước định lý `s03-04`), **`s03-05`** (chứng minh), **`s03-14`** (tra cứu sau chèn), **`s03-07`**, **`s03-08`** (điểm, khoảng), **`s03-09`**, **`s03-11`** (Câu hỏi), **`s03-12`** (chèn); `s06-06` câu 2; **`s07-01`** … **`s07-03`**, **`s07-02b`** (trên lớp) | 12.2 (ghi chú); 12.5, 12.9 (trên lớp), 12.10, 12.14, 12.16, 12.17 |
| 3. Tra cứu, chèn trên băm tĩnh, mở rộng; chứng minh bất biến | `s04-01` … `s04-09`; **`s04-01`** (tra cứu, ba lần tìm), **`s04-02`** (thay số `takes`), **`s04-08b`** (chèn, luật dừng; ba lần tìm trên bảng đã dựng ở ghi chú diễn giả, v23), **`s04-06`**, **`s04-07`** (Câu hỏi), **`s04-08`** (chèn, kiểm (I2)), **`s04-04b`**, **`s04-09`** (bất biến); **`s07-04`**, **`s07-05`**, **`s07-05b`** (trên lớp) | 12.3 (ghi chú); 12.6, 12.7, 12.11 (trên lớp), 12.12 |
| 4. Truy vấn bằng phép bitmap, trộn danh sách đảo; tính chi phí | `s05-01` … `s05-10`; **`s05-02`** (Câu hỏi), **`s05-03`**, **`s05-04`**, **`s05-05`**, **`s05-08`**, **`s05-10`** (trộn lần lượt, cận $T(q+1)/2$, thay số $q=3$, $T=6$); `s06-06` câu 3; **`s07-06`** … **`s07-09b`** (trên lớp) | 12.4 (ghi chú); 12.13 (trên lớp), 12.15 (trên lớp), 12.18 |
| 5. Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng | `s01-04b`, `s01-05`; `s06-02`, **`s06-03`** (giả thiết từng nhánh), **`s06-03b`** (năm thanh, giả thiết bộ đệm và thùng không tràn); `s07-10`; **`s06-04`**, **`s06-05`** (bài tập tổng hợp có lời giải); `s03-08` (phân cụm hay $m$ nhỏ) | 12.8, 12.16, 12.17 |

Không ô nào trống. Giai đoạn 2 (2026-12-21): mọi trang mới có trong bảng; cột "Bài tập" không đổi. Đối chiếu bản đóng băng v24: tên năm mục tiêu khớp `s01-03`; `s06-01` chỉ nhắc kết quả đã có trên mặt trang mạch 2–5 (NT15). Mọi trang nội dung của mạch 2–7 phục vụ đúng một mục tiêu chính (ghi ở từng trang, mục 6); trang mạch 1 và trang "Bài tập về nhà", "Tài liệu tham khảo" phục vụ mọi mục tiêu.

## 8. Câu hỏi dự đoán của các mạch (NT33)

| Mạch | Trang câu hỏi; trang lời giải | Dạng | Phương án sai và hiểu nhầm |
|---|---|---|---|
| 2 | `s02-04`; `s02-05` | 3 phương án trần (hàng 21): "tìm nhị phân", "quét tuyến tính (linear scan)", "như nhau"; bước của Ví dụ 12.4 | "tìm nhị phân": chỉ đếm số khối; "như nhau": coi $t_S$ cùng cỡ $t_T$ |
| 3 | `s03-11`; `s03-12` | 4 phương án; bước của Ví dụ 12.14 | "Kim": lẫn khóa chép lên từ lá với khóa lên gốc; "Lamport": nghĩ khóa mới đi lên; "không khóa nào": nghĩ phép tách dừng ở cha dù cha có 5 con trỏ |
| 4 | `s04-07`; `s04-08` | 4 phương án; bước của Ví dụ 12.18 | "nhân đôi, $g=4$": nghĩ mọi lần tách đều nhân đôi; "nối thùng tràn": lẫn với băm tĩnh hay luật dừng; "chèn thẳng": đọc sai sức chứa |
| 5 | `s05-02`; `s05-03` | đòi một con số; câu (b) của Ví dụ 12.21 | 5: đếm kết quả (a), quên AND; 6: đếm hàng lương |

Không câu nào hỏi lại con số đã in trên trang câu hỏi. Mỗi câu trả lời được trong khoảng một phút.

## 9. Các con số đã tính lại

- $t_S+400\,t_T=4+40=44$ ms (cùng thứ tự truyền rồi định vị: $400\cdot0{,}1+4=44$); $100\cdot44=4\,400>1\,000$ ms; $400\cdot4{,}1=1\,640$ ms; $1\,640/44\approx37{,}3$; $b_r=\lceil10\,000/25\rceil=400$.
- Bốn khối của bảng giảng viên: quét $4+4\cdot0{,}1=4{,}4$ ms; tìm nhị phân: khối còn xét 1–4 đọc khối 2, còn 3–4 đọc khối 3, còn 4 đọc khối 4 ($76766>33456$, $76766>76543$, tìm thấy); $3\cdot4{,}1=0{,}3+12=12{,}3$ ms; $\lfloor\log_2 4\rfloor+1=3$; $12{,}3-4{,}4=+7{,}9=8-0{,}1$ ms ($3-1=2$ lần định vị thêm, $4-3=1$ lần truyền bớt; theo lần truyền: $1<2\cdot40$). Vết: $76766>33456\Rightarrow\{3,4\}$, $76766>76543\Rightarrow\{4\}$. Cùng đơn giá: quét $1+4=5$, tìm nhị phân $3+3=6$ đơn vị.
- `takes`: $\lfloor\log_2 400\rfloor+1=9=\lceil\log_2 401\rceil$ ($256<401\le512$); dãy $400\to200\to100\to50\to25\to12\to6\to3\to1$ có 9 phần tử; $9\cdot4{,}1=36{,}9$ ms; $36{,}9-44=-7{,}1$ ms $=(9-1)\cdot4-(400-9)\cdot0{,}1=32-39{,}1$; theo lần truyền: $391>8\cdot40=320$; $36{,}9=9\cdot4{,}1$; $100\cdot36{,}9=3\,690>1\,000$ ms.
- Chỉ mục một triệu bản ghi: $10^6/100=10\,000$ khối; $\lceil\log_2 10\,001\rceil=14$ ($8\,192<10\,001\le16\,384$); $14\cdot4{,}1=57{,}4$ ms; ba mức $3\cdot4{,}1=12{,}3$ ms. Chỉ mục thưa 4 khối: 58583 lớn hơn 45565 và nhỏ hơn 76766, nên tới khối 3.
- B+-Tree giảng viên, $n=4$: lá 2–3 khóa, nút trong 2–4 con; $h_i=3$; $\lceil\log_2 12\rceil=4\ge3$. $n=100$, $N=10^6$: $50^3=125\,000<10^6\le6\,250\,000=50^4$, cận 4; cây nhị phân $\lceil\log_2 10^6\rceil=20$. $n=3$: $N=4$, $h_i=3>\lceil\log_2 4\rceil=2$, $\delta=\lceil3/2\rceil=2$ và $2\lceil2/2\rceil=2=\delta$ (bước chứng minh không cho bất đẳng thức chặt); với $n=4$: $2\lceil3/2\rceil=4>2=\delta$; $h_i=1$: $N\ge2$, $\lceil\log_\delta N\rceil\ge1$.
- Katz: $(3+1)\cdot4{,}1=16{,}4$ ms. El Said tới Kim: khớp theo lá $m=1+3+0=4$; 2 nút trong + 3 lá $=5\le3+\lfloor4/\lceil3/2\rceil\rfloor+1=3+2+1=6$. Sau Lamport: lá khớp 1, 2, 1, đọc gốc, một nút trong, 3 lá: 5 nút. Kelly: Katz < Kelly < Kim, 3 nút, không có. [Ford, Kim]: lá [Einstein, El Said] 0 khớp, đi tiếp; [Gold, Katz, Kim] 3; [Mozart, …] vượt cận. Số hạng của cận: $3_{(1)}+1_{(2)}+1_{(3)}=5$; ba lá giữa cần ít nhất $3\cdot\lceil3/2\rceil=6$ khóa. `takes`, $n=20$: $\lceil\log_{10}10\,000\rceil=4$, $(4+1)\cdot4{,}1=20{,}5<36{,}9$ ms; bộ đệm giữ ba mức trên: $2\cdot4{,}1=8{,}2$ ms; $(4+m)\cdot4{,}1\le44\iff m\le6$ ($41$ và $45{,}1$ ms).
- Chèn Adams: lá tạm 4 khóa, giữ $\lceil4/2\rceil=2$; cha 4 con. Chèn Lamport: [Gold, Katz], [Kim, Lamport]; cha 5 con trỏ, $t=\lceil5/2\rceil=3$; gốc [Gold | Mozart] 3 con; $h_i=3$. Trước, sau Adams, sau Lamport: $N=12\to13\to14$ khóa, $5\to6\to7$ lá, cao 3.
- Độ đầy sau tách (Mệnh đề 12.21): $n$ khóa thành $\lceil n/2\rceil$ và $\lfloor n/2\rfloor=\lceil(n-1)/2\rceil$; $n+1$ con trỏ thành $\lceil(n+1)/2\rceil$ và $\lfloor(n+1)/2\rfloor=\lceil n/2\rceil$; $n=4$: 4 khóa thành 2 và 2, 5 con trỏ thành 3 và 2 (cột "Chia" của `s03-13`).
- Băm tĩnh theo mã: tổng chữ số mod 8 cho thùng 0 {76766}, 1 {45565, 76543}, 2 {22222} ($2+2+2+2+2=10$, $10\bmod8=2$), 3 {10101}, 4 rỗng, 5 {15151, 33456 | tràn 58583, 98345}, 6 {83821}, 7 {12121, 32343}; tìm 98345: $(1+1)(4+0{,}1)=8{,}2$ ms. `takes`: $n_B=(10\,000/25)\cdot1{,}2=480$; $25/1{,}2\approx20{,}8$; tải trung bình $100\,000/480\approx208{,}3$ bản ghi, $208{,}3/25\approx8{,}33$, cần $\lceil8{,}33\rceil=9=1+8$ khối, chuỗi 9 khối $9\cdot4{,}1=36{,}9$ ms (không phải số khối kỳ vọng; mục 14 đề xuất A3); quét 480 thùng $4+480\cdot0{,}1=52$ ms.
- Băm mở rộng theo khoa: bảng trạng thái ở đầu mạch 4; sau Mozart $2^{1-1}=1$; Einstein: $g=1\to2$, 10 → [Wu 1010, Einstein 1001], 11 → [Srinivasan 1111]; Gold: $g=2\to3$, bit thứ ba của Einstein 1001, Gold 1001 là 0 (mục 100), của Wu 1010 là 1 (mục 101); $g_j=g$: $2^0=1$ mục; $g_j<g$: $2^{g-g_j}\ge2$; số mục của thùng chứa Einstein qua ba khung: $2^{1-1}=1\to2^{2-1}=2\to2^{2-2}=1$; sau Katz: $4+1+1+1+1=8=2^3$; giả định Katz thay Mozart: 1111, 1010, 1111 chung bit đầu, tách lần 2 theo bit thứ hai; Katz: $2^{3-2}=2\to2^{3-3}=1$, [Mozart] $2^{3-1}=4$; tổng $4+1+1+1+1=8=2^3$.
- Bitmap: các hàng ở đầu mạch 5; $w=32$: $\lceil12/32\rceil=1$; $10\,000=312\cdot32+16=9\,984+16$, $\lceil10\,000/32\rceil=313$; NOT $2\cdot313=626$; $10\,000/8=1\,250$ byte; $10\,000/64=156{,}25$, nên $64m<10\,000\iff m\le156$.
- Trộn data AND clean: 2 phép so $\le2+2$; $b_1=b_2=1$: $2\cdot4+2\cdot0{,}1=8{,}2$ ms (dòng thay số mới, không có trong ghi chú; mục 13).
- Tình huống 12.1: $100(4+400\cdot0{,}1)=4\,400$ ms; $100\cdot5(4+0{,}1)=2\,050$ ms ($h_i=4$ nút và 1 khối bản ghi); $100\cdot2(4+0{,}1)=820<1\,000$ ms; $(4+m)\cdot4{,}1\le44\iff m\le6$: $m=6$ cho $41$ ms, $m=7$ cho $45{,}1$ ms; ba mức trên của cây bậc 20 tối đa $1+20+400=421$ nút. Tình huống 12.2: $(4+2\,000)\cdot4{,}1=8\,216{,}4$ ms; $8\,216{,}4/44\approx186{,}7$.
- Bài tập 12.16: $(4+4\cdot4{,}1)/0{,}1=204$ khối.
- Recitation 12.9: gốc [5] → [5 | 11] → [5 | 11 | 19] → tạm [5 | 11 | 19 | 29] 5 con → gốc [19]; (b)–(d) như `s07-03`.
- Recitation 12.11: $h$ của 2, 3, 5, 7, 11, 17, 19, 23, 29, 31 là 010, 011, 101, 111, 011, 001, 011, 111, 101, 111; sau 7: $g=1$ ($g_A=g=0$ trước tách); sau 17: $g=2$ ($g_A=g=1$); sau 19: $g=3$ ($g_C=g=2$); 29: $g_B=1<3$, $2^{3-1}=4\to2^{3-2}=2$; cuối: 000, 001 → A [17]; 010 → C [2]; 011 → D [3, 11, 19]; 100, 101 → B [5, 29]; 110, 111 → E [7, 23, 31]; $2_A+1_C+1_D+2_B+2_E=8=2^3$.
- Recitation 12.13: S4 = bản ghi 2, 4, 6, 7, 9, 10, 11, 12 = `010101101111`; Finance AND S4 = `010000001000`; Wu 90 000, Singh 80 000.
- Recitation 12.15, ba tài liệu, $k=2$: lượt đống (1, d) (1, c) (2, b) → (2, d) (2, b) (3, c) → (3, c) (3, b); xuất 1, 2, 3; $T=2+2+2=6$ lần lấy, $T-q=3$ lần đẩy.
- `s06-03` (vòng 3 hàng 96): $(4+6)\cdot4{,}1=10\cdot4{,}1=41<44$; $(4+7)\cdot4{,}1=11\cdot4{,}1=45{,}1>44$. Câu hỏi mở rộng ở ghi chú diễn giả `s06-06` (A10): giữ ba mức trên, đọc lá và 7 khối bản ghi, $(1+7)\cdot4{,}1=8\cdot4{,}1=32{,}8<44$ ms. Băm theo khóa chính ở `s06-03b`: $1\cdot4{,}1=4{,}1$ ms, $100\cdot4{,}1=410<1\,000$ ms.
- Recitation 12.11, `s07-05b` (vòng 3 hàng 131): $2^{g-g_B}=2^{3-1}=4$ mục trước tách, $2^{3-2}=2$ mục mỗi thùng sau tách; bit tự do $g-g_j$: $3-1=2$ trước, $3-2=1$ sau. Luật dừng (vòng 3 hàng 126) chỉ xét khi thùng đầy: sau 19, C có $g_C=3$ và chỉ chứa [2]; không lần chèn nào sau đó vào C, nên không có thùng tràn.
- Recitation 12.15 theo lượt (vòng 3 hàng 145): lấy 2, 2, 2; đẩy 2, 1, 0 (lượt 1 đẩy (2, d), (3, c); lượt 2 đẩy (3, b); lượt 3 các danh sách đã hết); $2+2+2=6=T$, $2+1+0=3=T-q$.
- Giai đoạn 2, vòng 3 (v29, v30): 40000 trên bốn khối, $mid=\lfloor(1+4)/2\rfloor=2$, $40000>33456\Rightarrow lo=3$; $mid=\lfloor(3+4)/2\rfloor=3$, $40000<45565\Rightarrow hi=2$; $lo>hi$, không có. $hi-mid=\lceil(b-1)/2\rceil=\lfloor b/2\rfloor$: $b=25$ cho 12. $N=12$: $2^3=8\le12<16$, $h_i\le3$; $2^{4-1}=8<12$, cận nới cho 4. Verdi vào [Srinivasan, Wu]: $3\le n-1=3$, không tách; $N=15<16=N_{\min}(4)$, $h_i=3$. `s06-03b`: $100\,k\cdot4{,}1=410\,k\le1\,000\iff k\le2$ ($820\le1\,000<1\,230$). `s06-03`: $(4+m)\cdot4{,}1\le44\iff4+m\le10{,}73$, $m$ nguyên nên $4+m\le10$, $m\le6$. `s05-03`: $10\cdot4{,}1=41<44<45{,}1=11\cdot4{,}1$. `s04-08b`: Mozart 0011, Crick 0010 có bit 2 bằng 0, Kim 0100 có bit 2 bằng 1. `s07-07`: S4 gồm bản ghi 7 (75) và 10 (72) dưới 80; bản ghi 2 (90), 9 (80) thỏa. `s07-10`, 12.15: đầu mỗi lượt đống chứa $\{d,c,b\}$, $\{d,b,c\}$, $\{c,b\}$; 12.11: $2+1+1+2+2=8=2^3$.
- Giai đoạn 2, vòng 4 (v32): `s02-05` $4+4\cdot0{,}1=4{,}4$, $3(4+0{,}1)=12{,}3$, $2\cdot4-0{,}1=7{,}9$. `s02-06` $lo=1$, $hi=4$, $mid=\lfloor5/2\rfloor=2$, $mid-lo=1$, $hi-mid=2=\lfloor4/2\rfloor$. `s03-14` $14+1=15<16=N_{\min}(4)$. `s04-02`: tra khóa không có đọc cả chuỗi 9 khối, $9\cdot4{,}1=36{,}9$. `s04-08b`: trước Kim, 000–011 → [Mozart 0011, Crick 0010], $g_j=1$; tách theo bit 2: 00x giữ cả hai, 01x rỗng; thử lại, Kim 0100 vào 01x. `s05-05`: $j>12$, $B[j]=0$, $\overline B[j]=1$, $E[j]=0$, $1\wedge0=0$. `s05-10`: $T(q+1)/2=\frac{q+1}{2}T$. `s06-03`: đọc thêm lá kế, $(4+1+m)\cdot4{,}1\le44\iff5+m\le10{,}73$, $m\le5$. `s07-09b`: $\log_21=0$, $\log_22=1$.
- Giai đoạn 2, vòng 5 (v34, v35), số dùng trên mặt trang:
  - `s01-05`: $2^8=256\le400<512=2^9$, nên $\lfloor\log_2400\rfloor+1=9$; $9\,(4+0{,}1)=36{,}9>10$ ms (đáp "không", khớp `s02-06`).
  - `s04-09`, $g\ge12$ (số suy ra, điều phối viên duyệt): bảng đăng ký học tăng lên $n_r=100\,000$ bản ghi (ghi chú dòng 795, 1338), thùng một khối $f_r=25$. Mệnh đề 12.30 giả thiết thùng không tràn, nên cần ít nhất $100\,000/25=4\,000$ thùng. Theo (I2), mỗi thùng nhận $2^{g-g_j}\ge1$ mục, nên $2^g\ge$ số thùng $\ge4\,000$; $2^{11}=2\,048<4\,000\le4\,096=2^{12}$, nên $g\ge12$. Khi đó $c=0$: tra cứu đọc 1 thùng, $4{,}1<36{,}9$ ms (36,9 ms của băm tĩnh 480 thùng ở `s04-02`).
  - `s06-03`, ngưỡng phân cụm $b\le1$ (số suy ra, điều phối viên duyệt; sửa ở v36; **bỏ khỏi deck ở v38, D4**): chỉ mục phân cụm trên `takes` ($n=20$, $h_i=4$, $f_r=25$, $b_r=400$). $b$ khối dữ liệu khớp chứa $m=25\,b$ khóa; theo Mệnh đề 12.17(c), cây đọc $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút, $\lceil19/2\rceil=10$, rồi $t_S+b\,t_T$ cho $b$ khối liền nhau. So với quét 44 ms:
    - $b=1$, $m=25$: $(4+2+1)\cdot4{,}1+4{,}1=28{,}7+4{,}1=32{,}8\le44$;
    - $b=2$, $m=50$: $(4+5+1)\cdot4{,}1+4{,}2=41+4{,}2=45{,}2>44$.
    Vậy chỉ mục phân cụm thắng quét khi $b\le1$. Bản v35 ghi "bỏ ≥ 164 khối" ($4\cdot4{,}1+4+0{,}1\,b\le44\iff b\le236$): sai, vì chỉ đếm $h_i$ nút mà bỏ chuỗi lá (rà chính xác v35). Nhánh không phân cụm giữ $m\le6$ (vòng 3).
    - Vòng 6 (D4, điều phối viên kiểm): số học đúng, nhưng $\lfloor m/10\rfloor$ là cận xấu nhất, khi mọi lá chỉ nửa đầy. Lá đầy, 19 khóa mỗi lá: $b=2$ cho $(4+\lfloor50/19\rfloor+1)\cdot4{,}1+4{,}2=7\cdot4{,}1+4{,}2=32{,}9<44$. Vậy "$b\le1$" là điều kiện đủ của cận, không phải ngưỡng chọn; ghi chú và lời giải 12.16 cũng không có số này. Nhãn `s06-03` thành "phân cụm: $b$ khối liền", khớp chú giải (1) của `s06-05`.
  - `s06-05`, công thức (1) (điều phối viên duyệt; dạng Mệnh đề 12.17(c) từ v36): Mệnh đề 12.17(c) (ghi chú dòng 533) cho truy vấn khoảng đọc nhiều nhất $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút, mỗi nút $t_S+t_T$, và chỉ mục phân cụm cần thêm $t_S+b\,t_T$ cho $b$ khối dữ liệu liền nhau. So với quét $t_S+b_rt_T$: (1) $(h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1)(t_S+t_T)+t_S+b\,t_T\le t_S+b_rt_T$. Bản v35 viết $h_i(t_S+t_T)+t_S+b\,t_T$, thiếu chuỗi lá. (2) là dòng không phân cụm $(h_i+m)(t_S+t_T)\le t_S+b_rt_T$ của Nhận xét 12.19 (ghi chú dòng 569).
  - `s06-03b`: $1\,000/100=10$ ms; $k\,(4+0{,}1)\le10\iff k\le2{,}44\iff k\le2$; $2\cdot4{,}1=8{,}2\le10<12{,}3=3\cdot4{,}1$.
  - `s05-10`: cận $\frac{q+1}{2}T$ chỉ đúng khi các danh sách dài bằng nhau (ghi chú dòng 1154). Phản ví dụ khi bỏ giả thiết: $q=4$, $T=1\,000$, danh sách đầu 997, ba danh sách sau dài 1: $998+999+1\,000=2\,997>2\,500=\frac{5}{2}\cdot1\,000$.
  - `s07-06`: 12 bản ghi có 11 mức lương (80 000 lặp ở bản ghi 9, 12), theo khoảng chỉ còn 4 bitmap.
  - `s07-07`: bản ghi 2, 9 ở khối 1, 3 (3 bản ghi một khối): $2\,(4+0{,}1)=8{,}2>4{,}4=4+4\cdot0{,}1$.
  - `s07-09b`: lấy ra $6=T$, đẩy vào $3=T-q$ ((2, d), (3, c), (3, b)); $\lvert L(x_i)\rvert\ge1$ nên $T\ge q$, $T-q\ge0$.
  - `s07-10`: lương ≥ 80 000 ở bản ghi 2 (90), 4 (95), 6 (87), 9 (80), 11 (92), 12 (80), đều có bit 1 trong S4 = {2, 4, 6, 7, 9, 10, 11, 12}.
- Giai đoạn 2, vòng 6 (v38), phép suy D1–D9 của `triage-gd2-v6-m4567.md` (điều phối viên kiểm):
  - D1, `s04-09`: mỗi mục trỏ đúng một thùng, thùng $j$ nhận $2^{g-g_j}$ mục (I2), nên $\sum_j2^{g-g_j}=2^g$ (kiểm `s04-08`: $4+1+1+1+1=8=2^3$); $g_j\le g$ (I1) nên mỗi số hạng $\ge1$, $2^g\ge$ số thùng $\ge100\,000/25=4\,000$; $2^{11}=2\,048<4\,000\le4\,096=2^{12}$.
  - D2, `s04-09`: $100\,000/480\approx208{,}3$; $\lceil208{,}3/25\rceil=9$; $9\cdot4{,}1=36{,}9$ ms; băm mở rộng $c=0$: $1\cdot4{,}1=4{,}1$ ms.
  - D3, `s05-10`: $T=\sum_i\lvert L(x_i)\rvert$ đếm phần tử ($2+2+2=6$, 3 định danh); $\frac{T(q+1)/2}{T}=\frac{q+1}{2}$ phép so mỗi phần tử.
  - D4, `s06-03`: xem dòng `s06-03` ở trên; lá đầy: $(4+\lfloor50/19\rfloor+1)\cdot4{,}1+4{,}2=32{,}9<44$.
  - D5, `s06-03`: $(4+6)\cdot4{,}1=41\le44$, $(4+7)\cdot4{,}1=45{,}1>44$.
  - (3), `s06-05`: lời giải 12.16 (b), `exercises.md` dòng 543–547; số `takes` chỉ để kiểm: $b_{\mathrm B}>(4+4\cdot4{,}1)/0{,}1=204$.
  - D7, `s07-07`: 12 bản ghi, 3 bản ghi một khối, 4 khối; bản ghi 2 ở khối 1, 9 ở khối 3; $2\cdot4{,}1=8{,}2$ ms $>4+4\cdot0{,}1=4{,}4$ ms.
  - D8, `s07-05b`: D [3, 11, 19] đầy sau 19, không khóa nào sau đó vào D ($23,31\equiv7$, $29\equiv5\pmod8$); B [5, 7, 23] đầy với $g_B=1<3$ nên tách; 31 vào E [7, 23] còn chỗ; cuối: A [17], C [2], D [3, 11, 19], B [5, 29], E [7, 23, 31].
  - D9, `s07-05`: trước tách, hàng 7 $g_A=g=0$, hàng 17 $g_A=g=1$, hàng 19 $g_C=g=2$; $2^{g-g_j}=1$ nên nhân đôi rồi tách.
- Giai đoạn 2, vòng 6 mạch 6–7 (v40), phép suy của `triage-gd2-v6-m67.md` (điều phối viên kiểm):
  - D1, `s06-05`: $t_S+h_i(t_S+t_T)=4+4\cdot4{,}1=20{,}4$; $0{,}1\,b_{\mathrm B}>20{,}4\iff b_{\mathrm B}>204$; $400/2=200<204$ (trùng `exercises.md` dòng 545).
  - D2 (lý do không đặt ngưỡng phân cụm ở `s06-03`): lá nửa đầy (10 khóa) cho $b\le1$ (32,8 ≤ 44; 45,2 > 44); lá đầy (19 khóa) $b=2$ cho $(4+2+1)\cdot4{,}1+4{,}2=32{,}9\le44$. Hai giả thiết lá, hai ngưỡng; ghi chú không chọn.
  - D4, `s07-07`: $12/3=4$ khối (Ví dụ 12.2); $2\cdot4{,}1=8{,}2>4+4\cdot0{,}1=4{,}4$ ms.
  - D5, `s07-07`: quét `takes` $4+400\cdot0{,}1=44$ ms; $4{,}1k\le44\iff k\le10{,}73$, $k\le10$; $10\cdot4{,}1=41\le44$, $11\cdot4{,}1=45{,}1>44$.
  - D6, `s07-09b`: $q=3$, $T=6$: $\frac{q+1}{2}T=2\cdot6=12$ phép so (chỉ biểu thức trên trang).
- Câu hỏi tự kiểm tra 2: $\lceil\log_3 20\rceil=3$ ($9<20\le27$); theo bất đẳng thức của chứng minh, $N\ge2\cdot3^{h_i-2}\cdot3$, nên $20\ge2\cdot3^{h_i-1}$, $h_i\le3$.

## 10. Mật độ (NT17): số đo của `deck_lint.py` trên bản đóng băng v40

### 10.0 Giai đoạn 2, sau vòng 6 (Claude CLI, lần sửa cuối của mạch 1, 3, 4, 5) (2026-12-22): 71 trang tính trung vị

Cơ sở: `deck_lint.py --course ds-foundation-algorithms --counts` trên deck trong repo, giống hệt bản đóng băng v40 (v39, v40 không đổi số đếm nào so với v38; chỉ đổi tiêu đề `s07-02`, `s07-03`). Trang tính trung vị: mọi trang trừ bìa và bảy trang tiêu đề mạch, kể cả recitation. Số ở mục 6 là số này.

| Mạch | Trang: số đếm |
|---|---|
| 1 | `s01-02` 39, `s01-03` 60, `s01-04` 47, `s01-04b` 28, `s01-05` 29 |
| 2 (đạt, đóng băng) | `s02-03` 29, `s02-04` 30, `s02-05` 30, `s02-05b` 30, `s02-06` 40, `s02-06b` 29, `s02-07` 29 |
| 3 | `s03-01` 30, `s03-01b` 30, `s03-03` 24, `s03-02` 40, `s03-04b` 30, `s03-04` 29, `s03-05` 40, `s03-06` 30, `s03-07` 60, `s03-08` 60, `s03-09` 28, `s03-10` 30, `s03-11` 25, `s03-12` 29, `s03-13` 40, `s03-14` 28 |
| 4 | `s04-01` 26, `s04-02` 40, `s04-03` 29, `s04-04` 30, `s04-05` 30, `s04-06` 30, `s04-04b` 40, `s04-07` 26, `s04-08` 23, `s04-08b` 29, `s04-09` 30 |
| 5 | `s05-01` 40, `s05-02` 28, `s05-03` 40, `s05-04` 39, `s05-05` 59, `s05-06` 38, `s05-07` 29, `s05-08` 39, `s05-09` 26, `s05-10` 29 |
| 6 | `s06-03b` 28, `s06-03` 30, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-05` 40, `s06-06` 40, `s06-07` 50, `s06-08` 59 |
| 7 | `s07-01` 59, `s07-02` 29, `s07-02b` 29, `s07-03` 28, `s07-04` 58, `s07-05` 30, `s07-05b` 29, `s07-06` 59, `s07-07` 39, `s07-08` 58, `s07-09` 40, `s07-09b` 30, `s07-10` 60 |

- **Trung vị cả deck: 30** (trần deck 30). 40 trang ≤ 30, 31 trang > 30; trung vị là trang thứ 36, nên chỉ còn 4 trang của nhóm ≤ 30 được vượt 30. Phần giảng riêng (58 trang): trung vị 30, 34 trang ≤ 30.
- **Trang có hình:** 35 trang, trung vị 29, mọi trang ≤ 30 (FIG30); thấp nhất `s04-08` 23. Không nhãn hình nào dài hơn 5 âm tiết.
- **Trang ở đúng 30** (15): `s02-04`, `s02-05`, `s02-05b`, `s03-01`, `s03-01b`, `s03-04b`, `s03-06`, `s03-10`, `s04-04`, `s04-05`, `s04-06`, `s04-09`, `s06-03`, `s07-05`, `s07-09b`. Ba trang `s02-*` đóng băng.
- **Trang chữ ở trần 40** (11): `s02-06`, `s03-02`, `s03-05`, `s03-13`, `s04-02`, `s04-04b`, `s05-01`, `s05-03`, `s06-05`, `s06-06`, `s07-09`.
- **Trang trần 60:** `s01-03` 60, `s01-04` 47, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-07` 50, `s06-08` 59, `s07-01` 59, `s07-04` 58, `s07-06` 59, `s07-08` 58, `s07-10` 60; bảng chi phí (NT-DSFA-7): `s03-07` 60, `s03-08` 60, `s05-05` 59 (`SYLL40` của công cụ, mục 11).
- **Không trang nào vượt trần.**
- **Đổi so với v36:** `s03-14` 29 → 28, `s06-03` 27 → 30, `s06-05` 39 → 40, `s07-05` 28 → 30, `s07-05b` 21 → 29. Các trang còn lại có mặt trang đổi giữ số đếm (`s01-05` 29, `s03-01b` 30, `s04-09` 30, `s05-10` 29, `s07-07` 39). Nhóm ≤ 30 giữ 40 trang.

### 10.1 Giai đoạn 2, sau vòng 5 (bản đóng băng v36), giữ để đối chiếu

Cơ sở: `deck_lint.py --course ds-foundation-algorithms --counts` trên deck trong repo, giống hệt bản đóng băng v36 (v36 chỉ đổi `s05-10` 28 → 29 so với v35). Trang tính trung vị: mọi trang trừ bìa và bảy trang tiêu đề mạch, kể cả recitation. Số ở mục 6 là số này.

| Mạch | Trang: số đếm |
|---|---|
| 1 | `s01-02` 39, `s01-03` 60, `s01-04` 47, `s01-04b` 28, `s01-05` 29 |
| 2 (đạt, đóng băng) | `s02-03` 29, `s02-04` 30, `s02-05` 30, `s02-05b` 30, `s02-06` 40, `s02-06b` 29, `s02-07` 29 |
| 3 | `s03-01` 30, `s03-01b` 30, `s03-03` 24, `s03-02` 40, `s03-04b` 30, `s03-04` 29, `s03-05` 40, `s03-06` 30, `s03-07` 60, `s03-08` 60, `s03-09` 28, `s03-10` 30, `s03-11` 25, `s03-12` 29, `s03-13` 40, `s03-14` 29 |
| 4 | `s04-01` 26, `s04-02` 40, `s04-03` 29, `s04-04` 30, `s04-05` 30, `s04-06` 30, `s04-04b` 40, `s04-07` 26, `s04-08` 23, `s04-08b` 29, `s04-09` 30 |
| 5 | `s05-01` 40, `s05-02` 28, `s05-03` 40, `s05-04` 39, `s05-05` 59, `s05-06` 38, `s05-07` 29, `s05-08` 39, `s05-09` 26, `s05-10` 29 |
| 6 | `s06-03b` 28, `s06-03` 27, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-05` 39, `s06-06` 40, `s06-07` 50, `s06-08` 59 |
| 7 | `s07-01` 59, `s07-02` 29, `s07-02b` 29, `s07-03` 28, `s07-04` 58, `s07-05` 28, `s07-05b` 21, `s07-06` 59, `s07-07` 39, `s07-08` 58, `s07-09` 40, `s07-09b` 30, `s07-10` 60 |

- **Trung vị cả deck: 30** (trần deck 30). 40 trang ≤ 30, 31 trang > 30; trung vị là trang thứ 36, nên chỉ còn 4 trang của nhóm ≤ 30 được vượt 30. Phần giảng riêng (58 trang): trung vị 30, 34 trang ≤ 30.
- **Trang có hình:** 35 trang, trung vị 29, mọi trang ≤ 30 (FIG30); thấp nhất `s07-05b` 21. Không nhãn hình nào dài hơn 5 âm tiết.
- **Trang ở đúng 30** (13): `s02-04`, `s02-05`, `s02-05b`, `s03-01`, `s03-01b`, `s03-04b`, `s03-06`, `s03-10`, `s04-04`, `s04-05`, `s04-06`, `s04-09`, `s07-09b`. Thêm chữ ở bất kỳ trang nào trong số này đẩy nó ra khỏi nhóm ≤ 30; sửa sau đây phải bỏ chữ khác cùng lúc, không thay chữ bằng ký hiệu (NT17). Ba trang `s02-*` đóng băng.
- **Trang chữ ở trần 40** (10): `s02-06`, `s03-02`, `s03-05`, `s03-13`, `s04-02`, `s04-04b`, `s05-01`, `s05-03`, `s06-06`, `s07-09`.
- **Trang trần 60:** `s01-03` 60, `s01-04` 47, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-07` 50, `s06-08` 59, `s07-01` 59, `s07-04` 58, `s07-06` 59, `s07-08` 58, `s07-10` 60; bảng chi phí (NT-DSFA-7): `s03-07` 60, `s03-08` 60, `s05-05` 59 (`SYLL40` của công cụ, mục 11).
- **Không trang nào vượt trần.**
- **Đổi so với v32:** `s03-01b` 29 → 30, `s03-14` 30 → 29, `s05-10` 30 → 29, `s07-06` 52 → 59. Các trang còn lại có mặt trang đổi giữ số đếm (`s01-05` 29, `s03-06` 30, `s04-09` 30, `s05-05` 59, `s06-03b` 28, `s06-05` 39, `s07-07` 39, `s07-09b` 30, `s07-10` 60): chữ thêm nằm trong công thức hiển thị hoặc thay đúng số âm tiết. Nhóm ≤ 30 giữ 40 trang.

### 10.2 Giai đoạn 2, sau vòng 4 (bản đóng băng v32), giữ để đối chiếu

Cơ sở: `deck_lint.py --course ds-foundation-algorithms --counts` trên deck trong repo, giống hệt bản đóng băng v32. Trang tính trung vị: mọi trang trừ bìa và bảy trang tiêu đề mạch, kể cả recitation. Số ở mục 6 là số này. Mạch 6 theo thứ tự vòng 4.

| Mạch | Trang: số đếm |
|---|---|
| 1 | `s01-02` 39, `s01-03` 60, `s01-04` 47, `s01-04b` 28, `s01-05` 29 |
| 2 | `s02-03` 29, `s02-04` 30, `s02-05` 30, `s02-05b` 30, `s02-06` 40, `s02-06b` 29, `s02-07` 29 |
| 3 | `s03-01` 30, `s03-01b` 29, `s03-03` 24, `s03-02` 40, `s03-04b` 30, `s03-04` 29, `s03-05` 40, `s03-06` 30, `s03-07` 60, `s03-08` 60, `s03-09` 28, `s03-10` 30, `s03-11` 25, `s03-12` 29, `s03-13` 40, `s03-14` 30 |
| 4 | `s04-01` 26, `s04-02` 40, `s04-03` 29, `s04-04` 30, `s04-05` 30, `s04-06` 30, `s04-04b` 40, `s04-07` 26, `s04-08` 23, `s04-08b` 29, `s04-09` 30 |
| 5 | `s05-01` 40, `s05-02` 28, `s05-03` 40, `s05-04` 39, `s05-05` 59, `s05-06` 38, `s05-07` 29, `s05-08` 39, `s05-09` 26, `s05-10` 30 |
| 6 | `s06-03b` 28, `s06-03` 27, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-05` 39, `s06-06` 40, `s06-07` 50, `s06-08` 59 |
| 7 | `s07-01` 59, `s07-02` 29, `s07-02b` 29, `s07-03` 28, `s07-04` 58, `s07-05` 28, `s07-05b` 21, `s07-06` 52, `s07-07` 39, `s07-08` 58, `s07-09` 40, `s07-09b` 30, `s07-10` 60 |

- **Trung vị cả deck: 30** (trần deck 30). 40 trang ≤ 30, 31 trang > 30; trung vị là trang thứ 36, nên chỉ còn 4 trang của nhóm ≤ 30 được vượt 30. Phần giảng riêng (58 trang): trung vị 30, 34 trang ≤ 30.
- **Trang có hình:** 35 trang (thêm `s02-05`, `s04-04`), trung vị 29, mọi trang ≤ 30 (FIG30); thấp nhất `s07-05b` 21. Không nhãn hình nào dài hơn 5 âm tiết.
- **Trang ở đúng 30** (14): `s02-04`, `s02-05`, `s02-05b`, `s03-01`, `s03-04b`, `s03-06`, `s03-10`, `s03-14`, `s04-04`, `s04-05`, `s04-06`, `s04-09`, `s05-10`, `s07-09b`. Thêm chữ ở bất kỳ trang nào trong số này đẩy nó ra khỏi nhóm ≤ 30; sửa sau đây phải bỏ chữ khác cùng lúc, không thay chữ bằng ký hiệu (NT17).
- **Trang chữ ở trần 40** (10): `s02-06`, `s03-02`, `s03-05`, `s03-13`, `s04-02`, `s04-04b`, `s05-01`, `s05-03`, `s06-06`, `s07-09`.
- **Trang trần 60:** `s01-03` 60, `s01-04` 47, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-07` 50, `s06-08` 59, `s07-01` 59, `s07-04` 58, `s07-06` 52, `s07-08` 58, `s07-10` 60; bảng chi phí (NT-DSFA-7): `s03-07` 60, `s03-08` 60, `s05-05` 59 (`SYLL40` của công cụ, mục 11).
- **Không trang nào vượt trần.**
- **Đổi so với v30:** `s01-05` 24 → 29, `s04-01` 27 → 26, `s04-02` 39 → 40, `s04-04` 39 → 30 (hình mới), `s05-04` 38 → 39, `s05-08` 38 → 39, `s06-03b` 29 → 28, `s06-03` 24 → 27, `s06-05` 40 → 39, `s07-05` 29 → 28, `s07-07` 32 → 39, `s07-10` 59 → 60. `s02-05` giữ 30, thành trang có hình. `s04-04` vào lại nhóm ≤ 30, nên nhóm tăng từ 39 lên 40 trang.

### 10.3 Giai đoạn 2, sau vòng 3 (bản đóng băng v30), giữ để đối chiếu

Cơ sở: `deck_lint.py --course ds-foundation-algorithms --counts` trên deck trong repo, giống hệt bản đóng băng v30. Trang tính trung vị: mọi trang trừ bìa và bảy trang tiêu đề mạch, kể cả recitation. Số ở mục 6 là số này. Mạch 6 theo thứ tự mới (`s06-03b` ngay sau `s06-00`).

| Mạch | Trang: số đếm |
|---|---|
| 1 | `s01-02` 39, `s01-03` 60, `s01-04` 47, `s01-04b` 28, `s01-05` 24 |
| 2 | `s02-03` 29, `s02-04` 30, `s02-05` 30, `s02-05b` 30, `s02-06` 40, `s02-06b` 29, `s02-07` 29 |
| 3 | `s03-01` 30, `s03-01b` 29, `s03-03` 24, `s03-02` 40, `s03-04b` 30, `s03-04` 29, `s03-05` 40, `s03-06` 30, `s03-07` 60, `s03-08` 60, `s03-09` 28, `s03-10` 30, `s03-11` 25, `s03-12` 29, `s03-13` 40, `s03-14` 30 |
| 4 | `s04-01` 27, `s04-02` 39, `s04-03` 29, `s04-04` 39, `s04-05` 30, `s04-06` 30, `s04-04b` 40, `s04-07` 26, `s04-08` 23, `s04-08b` 29, `s04-09` 30 |
| 5 | `s05-01` 40, `s05-02` 28, `s05-03` 40, `s05-04` 38, `s05-05` 59, `s05-06` 38, `s05-07` 29, `s05-08` 38, `s05-09` 26, `s05-10` 30 |
| 6 | `s06-03b` 29, `s06-01` 60, `s06-02` 60, `s06-03` 24, `s06-04` 40, `s06-05` 40, `s06-06` 40, `s06-07` 50, `s06-08` 59 |
| 7 | `s07-01` 59, `s07-02` 29, `s07-02b` 29, `s07-03` 28, `s07-04` 58, `s07-05` 29, `s07-05b` 21, `s07-06` 52, `s07-07` 32, `s07-08` 58, `s07-09` 40, `s07-09b` 30, `s07-10` 59 |

- **Trung vị cả deck: 30** (trần deck 30). 39 trang ≤ 30, 32 trang > 30; trung vị là trang thứ 36, nên chỉ còn 3 trang của nhóm ≤ 30 được vượt 30. Phần giảng riêng (58 trang): trung vị 30, 33 trang ≤ 30.
- **Trang có hình:** 33 trang, trung vị 29, mọi trang ≤ 30 (FIG30); không trang nào ở mức nhắm 20 (thấp nhất `s07-05b` 21). Không nhãn hình nào dài hơn 5 âm tiết.
- **Trang ở đúng 30** (13): `s02-04`, `s02-05`, `s02-05b`, `s03-01`, `s03-04b`, `s03-06`, `s03-10`, `s03-14`, `s04-05`, `s04-06`, `s04-09`, `s05-10`, `s07-09b`. Thêm chữ ở bất kỳ trang nào trong số này đẩy nó ra khỏi nhóm ≤ 30; sửa sau đây phải bỏ chữ khác cùng lúc, không thay chữ bằng ký hiệu (NT17).
- **Trang chữ ở trần 40** (10): `s02-06`, `s03-02`, `s03-05`, `s03-13`, `s04-04b`, `s05-01`, `s05-03`, `s06-05`, `s06-06`, `s07-09`.
- **Trang trần 60:** `s01-03` 60, `s01-04` 47, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-07` 50, `s06-08` 59, `s07-01` 59, `s07-04` 58, `s07-06` 52, `s07-08` 58, `s07-10` 59; bảng chi phí (NT-DSFA-7): `s03-07` 60, `s03-08` 60, `s05-05` 59 (`SYLL40` của công cụ, mục 11).
- **Không trang nào vượt trần.**
- **Đổi so với v27:** `s01-04b` 22 → 28, `s01-05` 28 → 24, `s02-07` 30 → 29, `s04-02` 30 → 39, `s04-04` 30 → 39, `s05-03` 30 → 40, `s05-04` 39 → 38, `s05-08` 40 → 38, `s05-10` 28 → 30, `s06-03b` 30 → 29, `s06-03` 22 → 24, `s07-07` 29 → 32, `s07-09b` 29 → 30, `s07-10` 54 → 59. Bốn trang rời nhóm ≤ 30 (`s04-02`, `s04-04`, `s05-03`, `s07-07`; điều phối viên duyệt trong `triage-gd2-v3-m4567`), nên nhóm giảm từ 43 xuống 39 trang.

### 10.4 Giai đoạn 2, sau vòng 2 (bản đóng băng v27), giữ để đối chiếu

Cơ sở: `deck_lint.py --course ds-foundation-algorithms --counts` trên bản đóng băng v27 (deck trong repo giống hệt v27). Trang tính trung vị: mọi trang trừ bìa và bảy trang tiêu đề mạch, kể cả recitation. Số ở mục 6 là số này.

| Mạch | Trang: số đếm |
|---|---|
| 1 | `s01-02` 39, `s01-03` 60, `s01-04` 47, `s01-04b` 22, `s01-05` 28 |
| 2 | `s02-03` 29, `s02-04` 30, `s02-05` 30, `s02-05b` 30, `s02-06` 40, `s02-06b` 29, `s02-07` 30 |
| 3 | `s03-01` 30, `s03-01b` 29, `s03-03` 24, `s03-02` 40, `s03-04b` 30, `s03-04` 29, `s03-05` 40, `s03-06` 30, `s03-07` 60, `s03-08` 60, `s03-09` 28, `s03-10` 30, `s03-11` 25, `s03-12` 29, `s03-13` 40, `s03-14` 30 |
| 4 | `s04-01` 27, `s04-02` 30, `s04-03` 29, `s04-04` 30, `s04-05` 30, `s04-06` 30, `s04-04b` 40, `s04-07` 26, `s04-08` 23, `s04-08b` 29, `s04-09` 30 |
| 5 | `s05-01` 40, `s05-02` 28, `s05-03` 30, `s05-04` 39, `s05-05` 59, `s05-06` 38, `s05-07` 29, `s05-08` 40, `s05-09` 26, `s05-10` 28 |
| 6 | `s06-01` 60, `s06-02` 60, `s06-03` 22, `s06-03b` 30, `s06-04` 40, `s06-05` 40, `s06-06` 40, `s06-07` 50, `s06-08` 59 |
| 7 | `s07-01` 59, `s07-02` 29, `s07-02b` 29, `s07-03` 28, `s07-04` 58, `s07-05` 29, `s07-05b` 21, `s07-06` 52, `s07-07` 29, `s07-08` 58, `s07-09` 40, `s07-09b` 29, `s07-10` 54 |

- **Trung vị cả deck: 30** (trần deck 30). 43 trang ≤ 30, 28 trang > 30; trung vị là trang thứ 36, nên tối đa 7 trang của nhóm ≤ 30 được vượt 30. Phần giảng riêng (58 trang): trung vị 30, 36 trang ≤ 30.
- **Trang có hình:** 33 trang, trung vị 29, mọi trang ≤ 30 (FIG30); không trang nào ở mức nhắm 20 (`s06-03b` 19 → 30 do dòng "Kết luận:" mới). Không nhãn hình nào dài hơn 5 âm tiết.
- **Trang ở đúng 30** (16): `s02-04`, `s02-05`, `s02-05b`, `s02-07`, `s03-01`, `s03-04b`, `s03-06`, `s03-10`, `s03-14`, `s04-02`, `s04-04`, `s04-05`, `s04-06`, `s04-09`, `s05-03`, `s06-03b`. Biên trung vị không đổi (43/71), nhưng thêm chữ ở bất kỳ trang nào trong số này đẩy nó ra khỏi nhóm; sửa sau đây phải bỏ chữ khác cùng lúc, không thay chữ bằng ký hiệu (NT17).
- **Trang chữ ở trần 40** (10): `s02-06`, `s03-02`, `s03-05`, `s03-13`, `s04-04b`, `s05-01`, `s05-08`, `s06-05`, `s06-06`, `s07-09`.
- **Trang trần 60:** `s01-03` 60, `s01-04` 47, `s06-01` 60, `s06-02` 60, `s06-04` 40, `s06-07` 50, `s06-08` 59, `s07-01` 59, `s07-04` 58, `s07-06` 52, `s07-08` 58, `s07-10` 54; bảng chi phí (NT-DSFA-7): `s03-07` 60, `s03-08` 60, `s05-05` 59 (`SYLL40` của công cụ, mục 11).
- **Không trang nào vượt trần.**
- **Đổi so với v24:** `s03-04b` 24 → 30, `s03-07` 57 → 60, `s04-01` 26 → 27, `s04-02` 27 → 30, `s04-05` 29 → 30, `s04-08b` 22 → 29, `s05-04` 40 → 39, `s06-03b` 19 → 30, `s06-05` 39 → 40, `s07-02` 28 → 29, `s07-10` 51 → 54. Không trang nào rời nhóm ≤ 30.

Phần dưới là bản ghi của vòng storyboard 1–3, giữ để đối chiếu. Khi đó mọi số đếm trong tệp là số dự kiến trên chữ mặt trang, đếm bằng một bộ đếm cùng quy tắc với `deck_lint.py` (nhãn in đậm tính; số ngoài bảng tính; trong ô bảng chỉ tính từ có chữ cái; công thức nội dòng là 1; nhãn hình dài hơn 5 âm tiết tính đủ; tiêu đề, công thức hiển thị, ghi chú diễn giả không tính). `deck_lint.py` trên deck đã viết là số đo duy nhất có giá trị.

Số đếm của 60 trang tính trung vị (mọi trang trừ bìa và sáu trang tiêu đề mạch, kể cả recitation, như `deck_lint.py`):

| Mạch | Trang: số đếm |
|---|---|
| 1 | `s01-02` 40, `s01-03` 60, `s01-04` 45, `s01-05` 29 |
| 2 | `s02-03` 28, `s02-04` 29, `s02-05` 29, `s02-06` 40, `s02-07` 29 |
| 3 | `s03-01` 29, `s03-02` 39, `s03-03` 30, `s03-04` 29, `s03-05` 40, `s03-06` 28, `s03-07` 57, `s03-08` 59, `s03-09` 28, `s03-10` 30, `s03-11` 25, `s03-12` 19, `s03-13` 35 |
| 4 | `s04-01` 30, `s04-03` 29, `s04-04` 30, `s04-04b` 38, `s04-05` 29, `s04-06` 27, `s04-07` 26, `s04-08` 23, `s04-09` 40 |
| 5 | `s05-01` 40, `s05-02` 25, `s05-03` 30, `s05-04` 40, `s05-05` 59, `s05-06` 38, `s05-07` 30, `s05-08` 40, `s05-09` 26 |
| 6 | `s06-01` 60, `s06-02` 60, `s06-03` 19, `s06-03b` 17, `s06-04` 39, `s06-05` 39, `s06-06` 40, `s06-07` 45, `s06-08` 60 |
| 7 | `s07-01` 58, `s07-02` 13, `s07-03` 28, `s07-04` 58, `s07-05` 29, `s07-05b` 21, `s07-06` 52, `s07-07` 29, `s07-08` 58, `s07-09` 40, `s07-09b` 29 |

- **Trung vị cả deck: 30** (≤ 30); **32 trong 60 trang ≤ 30**, cần ít nhất 31: chỉ một trang được rời nhóm. Vòng 3 (cả bảy mạch) không đưa trang nào của nhóm lên trên 30; ở mạch 6–7, `s06-03` 11 → 19, `s07-09b` 26 → 29 vẫn trong nhóm. Rời nhóm ≤ 30 so với vòng 1: `s07-09` (29 → 39, hàng 129, 130), `s03-13` (30 → 31, hàng 50). Vào nhóm: `s04-06` (30 → 27, thành trang có hình, hàng 59). Phần giảng riêng (49 trang): trung vị 30, 26 trang ≤ 30.
- **Trang có hình:** 23 trang, mọi trang ≤ 30; trung vị 28; 4 trang ≤ 20 (`s03-12` 19, `s06-03` 19, `s06-03b` 17, `s07-02` 13) (mức nhắm, G36 sửa một phần, mục 5). Mọi nhãn hình ≤ 5 âm tiết (`s03-12` "5 con: 3 và 2", `s05-07` "bằng: xuất, tiến cả hai", "bên kia đã tới 3"; vòng 2 hàng 85), nên không nhãn nào bị đếm.
- **Không trang nào vượt trần.** Trang ở đúng trần: trang chữ 40 (`s01-02`, `s02-06`, `s03-05`, `s04-09`, `s05-01`, `s05-04`, `s05-08`, `s06-06`, `s07-09`); trang trần 60 (`s01-03`, `s06-01`, `s06-02`, `s06-08`); trang có hình 30 (`s03-03`, `s03-10`, `s04-01`, `s05-07`). Bảng chi phí `s03-07` 57, `s03-08` 59, `s05-05` 59: chữ ngoài bảng 38, 38, 40 (≤ 40).
- **Rủi ro:** sáu trang ở đúng 30 (`s03-03`, `s03-10`, `s04-01`, `s04-04`, `s05-03`, `s05-07`); thêm một từ ở hai trang trong số đó làm trung vị vượt 30. Người viết deck không thêm chữ. Nếu `deck_lint.py` cho trung vị trên 30, bỏ trước dòng quy ước $h_i$ của `s03-03` (vòng 3 hàng 31), rồi chữ "mới" của `s03-10` (hàng 45); không thay chữ bằng ký hiệu (NT17).
- Danh sách, dòng, khối: mọi danh sách ≤ 4 mục (trừ "Mục tiêu học tập" 5 mục và "Nội dung" 7 mục, thuộc trang trần 60); mọi trang ≤ 8 dòng; mỗi mục và mỗi `<p>` ≤ 20 sau khi bỏ nhãn (trang tài liệu tham khảo không xét `LINE20`); mỗi câu trong hộp ≤ 20 (`s01-05`: 17 sau nhãn và 10; `s05-01`: 7 và 20); ≤ 3 khối hiển thị (`s05-08` có 3); mọi "Đầu vào"/"Đầu ra" ở hai `<p>` riêng (G16); mọi công thức nội dòng có hai quan hệ đã chuyển thành công thức hiển thị hoặc nằm trong ô bảng.

## 11. Ngoại lệ `deck_lint.py` đã biết (NT28, `NGUYEN-TAC-HOC-PHAN.md` mục 5)

Bản đóng băng v40 (`deck_lint.py --course ds-foundation-algorithms --note 2627-1/materials/lec-12/lecture-note.md`, chạy trên deck trong repo; v24, v25, v27, v30, v32, v35, v36, v38 cho cùng bảy phát hiện): 7 phát hiện trên 78 trang, 0 chặn bàn giao. Cả 7 là ngoại lệ đã biết:

- `SYLL40` (nghiêm trọng theo công cụ) ở ba bảng chi phí: `s03-07` 60, `s03-08` 60, `s05-05` 59. Trần của bảng chi phí là 60 (NT-DSFA-7); công cụ chưa có cấu hình cho trần này.
- `NOTECOPY` (nghiêm trọng theo công cụ) ở `s01-04`: dòng "Mô hình chi phí I/O và phép chọn" của trang "Nội dung" là tên mạch 2, trùng tên mục §1 của ghi chú và tên trang tiêu đề mạch (NT11). Đây không phải câu chép từ ghi chú (NT4).
- `STRUCT` "bìa không có ID LNN-1-01" ở `s01-01`: P7 dùng `lec12-s01-01`.
- `STRUCT` "mạch cuối không tên Tổng kết" và "trang cuối không tên Tài liệu tham khảo" (`s07-10`): recitation đứng sau "Tổng kết" (NT-DSFA-10).

Chỉ xuất hiện khi chạy công cụ trên bản sao ngoài repo:

- `SVGMISSING` (33 hình) khi chạy trên bản đóng băng của scratchpad: đường dẫn `img/lec-12/…` tương đối với repo. Trên bản sao đó, nhãn hình dài cũng không được đếm; số ở mục 10 lấy từ lần chạy trong repo.
- `NOTEMISSING` khi `--note` trỏ sai đường dẫn (ghi chú nằm ở `materials/lec-12/`, không phải `lectures/lec-12/`).

Ngoại lệ của học phần chưa báo ở v40 nhưng vẫn hiệu lực nếu công cụ báo lại: `STRUCT` "có style=\"\" tĩnh" (P7); `STRUCT` số mạch khi đếm cả recitation (7 `<section>` ngoài; NT-DSFA-10); `NOTES150` ở trang tính đúng, chứng minh, lời giải dưới 250 âm tiết. Số trang: phần giảng 64, recitation 14 (NT-DSFA-13(a)).

## 12. Câu hỏi mở và chỗ lệch có chủ đích

1. **Mật độ:** trung vị 30 với dư 2 trang (32 trang ≤ 30, cần 31); trang có hình trung vị 28 (sau vòng 3), trên mức nhắm 20 (G36 sửa một phần).
2. **Dòng thay số của phép trộn** ($8{,}2$ ms, $b_1=b_2=1$) là con số mới, không có trong ghi chú; vai rà độ chính xác cần xác nhận (mục 13).
3. **Tiêu đề khẳng định trên trang có định nghĩa** (`s04-01`, `s05-01`): NT13 cần câu nêu vấn đề ở trang nội dung đầu của mạch, NT16 giữ cụm danh từ cho trang định nghĩa. Chọn NT13; G25 đề nghị tiêu đề "Bitmap và Bitmap Index" cho `s05-01`, không áp dụng vì lý do này.
4. **`s02-03` không có dòng "Trực quan." riêng:** tiêu đề khẳng định chở cách đọc theo đơn vị của NT31 (G17, hàng 18).
5. **`s04-04b`:** vai trò của $g$, $g_j$ ở trang ngay trước (`s04-04`), không lặp ở trang công thức; trang đã ở trần 40.
6. **Hàng 80:** dòng động cơ "Finance: bản ghi 2, 9; lương 80 000: bản ghi 9, 12." thay bằng cột đánh số 1–12 của bảng bit (cùng thông tin, đếm 0).
7. **Hàng 123 vòng 1** (dữ liệu Ví dụ 12.24 lên đề `s07-08`): đã áp dụng ở vòng 2 (hàng 127), dòng "Nhắc lại:" bỏ "nhị phân", trang 59.
8. **Câu động cơ của hàng 38 vòng 1** ("khối chỉ mục tĩnh đầy khi chèn") lên câu hỏi của mạch trên `s03-01` (vòng 2 hàng 31), không lên `s03-02`.
9. **`s06-02`, vòng 2 hàng 101:** phương án dự phòng. Năm ô "Bảo đảm" gọi tên thao tác thêm 14 chữ; trang đang ở trần 60 và cột "Đầu vào" chỉ có 14 chữ, phần lớn là điều kiện của chi phí. Bảng giữ như vòng 1; các thao tác ở ghi chú diễn giả.
10. **`s05-04`, vòng 2 hàng 80:** nhãn cột "Einstein (xóa)" (2) thay "Einstein, đã xóa" (3), và dòng NOT bỏ "rồi", để trang ở 40.
11. **`s01-05`, vòng 2 hàng 1:** câu hỏi dùng "quét cả bảng:" thay "quét hết bảng mỗi lần:" để trang ở 29 (bản của bảng phân loại đếm 31 theo bộ đếm của `deck_lint.py`).
12. **Vòng 3, không thay chữ bằng ký hiệu (NT17):** `s05-02`, `s05-03` viết lại "lương từ 80 000" thay "lương ≥ 80 000" của vòng 2; `s02-06` giữ "trường hợp xấu nhất" (bảng phân loại đề nghị "xấu nhất"), nên câu trực quan ngắn hơn đề xuất một chữ; `s04-09` giữ nghĩa đủ của dòng kết luận ("nên tra bảng chỉ đúng thùng").
13. **Vòng 3, mạch 6–7, số đếm khác bảng phân loại:** `s07-04` đếm 58, không phải 57: dòng "$h(x)=x\bmod8$ viết 3 bit, bắt đầu $g=0$; thùng chứa 3 bản ghi." là 12. `s07-09` bước 1 theo bảng phân loại ("Vun đống nhỏ nhất theo mã: (mã đầu, danh sách).") đếm 10, trang sẽ 41; dùng "Vun đống nhỏ nhất gồm (mã đầu, danh sách)." (9), "so theo mã" ở ghi chú diễn giả, trang 40. Dòng dẫn `s07-00` 21 (≤ 25; `LINE20` không xét trang tiêu đề mạch).
14. **`s06-05`, vòng 3 hàng 109, 110:** ô (b) dùng công thức hợp hai khoảng và "thường quét" (39). Người viết deck chạy `formula_overflow.py` ở 390 px; nếu ô cuộn, giữ "hai khoảng" và "quét" (40).

Đã giải quyết: (I1)–(I3) có nhãn và nội dung trên `s04-04b`, kết luận của Mệnh đề 12.29 trên `s04-09` (G11); màu của $g$, $g_j$ (mục 2); số trang 55 và recitation 12 (mục 0, mục 1).

## 13. Đề xuất sửa ghi chú (NT3)

1. **Ghi chú §4.2:** Mệnh đề 12.38 không có dòng thay số cho thời gian đọc; nếu tác giả giữ dòng thay số $8{,}2$ ms của `s05-08`, đề xuất thêm một câu tương ứng sau Ví dụ 12.23 để deck và ghi chú cùng con số.
2. **Ghi chú §4.3 (G41):** câu "tốn tới $q\,T$ phép so sánh" của cách trộn lần lượt lệch với `exercises.md` 12.15 ("tới $T(q+1)/2$" khi các danh sách cùng dài). Đề xuất đổi câu §4.3 cho khớp bài tập; deck giữ $T(q+1)/2$ kèm "khi các danh sách cùng dài" (ghi chú diễn giả `s05-09`, `s07-08`, `s07-09`).
3. Không có đề xuất sửa nội dung toán khác; mọi con số của ghi chú mà deck dùng đã khớp khi tính lại (mục 9).
4. **Nhận xét 12.19 (giai đoạn 2, vòng 3; chờ tác giả, mục 14 R3):** làm rõ giả thiết "khi các khóa khớp nằm trên một lá" thành "khi các khóa khớp và khóa đầu tiên vượt khoảng nằm trên cùng một lá", để khớp dòng "Giả thiết:" của `s06-03`. Vòng 4: `s06-03` ghi thêm ca "đọc lá kế: $m\le5$" ($(4+1+m)\cdot4{,}1\le44$); nếu tác giả giữ dòng này, Nhận xét 12.19 cần câu tương ứng.
5. **Thuật toán 12.24 (vòng 4; mục 14 R12):** ghi lý do đọc cả chuỗi: khóa không có hay khóa lặp thì chỉ đọc hết chuỗi mới biết đã lấy đủ; với mã duy nhất có trong bảng, dừng khi gặp. Khớp `s04-01` và dừng sớm ở `s02-05b`.
6. **§4.2, vì sao từ khóa hiếm (vòng 4; mục 14 R11):** ghi chú chỉ có điều kiện $64\,\lvert L(x)\rvert<n_r$ (dòng 1052), không có lý do vì sao đa số từ khóa nằm trong ít tài liệu. Cần một câu có nguồn, kèm một số liệu kho văn bản.
7. **Ba số suy ra của vòng 5 (mục 9; mục 14 R18):** điều phối viên duyệt cho deck; đề nghị ghi vào ghi chú để deck và ghi chú cùng con số:
   - Mệnh đề 12.30 hoặc Ví dụ sau nó: `takes` $100\,000$ bản ghi, $f_r=25$, không tràn cần $\ge4\,000$ thùng, nên $g\ge12$ ($2^{11}<4\,000\le2^{12}$);
   - Nhận xét 12.19: dòng phân cụm $(h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1)(t_S+t_T)+t_S+b\,t_T\le t_S+b_rt_T$ (từ Mệnh đề 12.17(c)) bên cạnh dòng không phân cụm;
   - (bỏ ở vòng 6, D4) ngưỡng phân cụm $b\le1$ trên `takes`: là cận xấu nhất (lá nửa đầy), không phải ngưỡng chọn; deck không còn dùng, không đề xuất cho ghi chú.
   - Mệnh đề 12.30 hoặc Ví dụ 12.16 (vòng 6, mục 14 R23): một câu về điều kiện tràn: tràn chỉ xảy ra khi hơn $f_r$ bản ghi trùng cả $h(v)$; kèm cỡ con trỏ nếu muốn ghi kích thước bảng.

## 14. Đề xuất chờ tác giả

**Giai đoạn 2, đã quyết (2026-12-21).** Tác giả: "Hãy tiếp tục hoàn thiện tốt nhất có thể theo đề xuất của bạn, đừng hỏi tôi vì tôi đang di chuyển, hãy cố gắng tăng điểm lên đạt yêu cầu". Điều phối viên quyết E1–E5 (`review-log.md`, mục "Giai đoạn 2"); tác giả có thể đảo bất kỳ mục nào.

- **Đề xuất cấu trúc** (danh sách "Đề xuất cấu trúc cho tác giả" của `review-log.md`, mọi mạch): **đã quyết theo E1**, thực hiện theo kế hoạch `ke-hoach-cau-truc-v1.md` (điều phối viên duyệt). Đã áp dụng ở mục 1, 5, 6, 7, 10: 9 trang giảng và 2 trang recitation mới, hai lần đổi thứ tự, 10 SVG mới, 4 SVG sửa. Không áp dụng (lợi ít hay chạm quy tắc giữ nguyên): đưa bài toán lên trước "Mục tiêu học tập" (NT11); gắn tên cấu trúc vào "Nội dung" (NT11); thêm trang cho mạch Tổng kết (NT15); khoảng [Eklund, Lamport] và hai dải khối trên `s03-08`; hình từ máy `s05-05`, hình con trỏ `s05-08`; đưa thuật toán đống lên phần giảng (trùng Bài tập 12.15); chèn 27 và biến thể bitmap có ứng viên bị loại (NT24).
- **Q-P5** (trang bổ sung ở mạch mở đầu cho Bài 12): **đã quyết**, NT-DSFA-13(b) trong `NGUYEN-TAC-HOC-PHAN.md` (2026-12-21): một trang tình huống dẫn nhập (Tình huống 12.1) giữa "Nội dung" và "Vấn đề trung tâm", tức `s01-04b`; khung NT11 giữ nguyên.
- **Trần số trang:** **đã quyết**, NT-DSFA-13(a): phần giảng tối đa 64, recitation tối đa 14 (E2).
- **Các quyết định cũ bị đảo theo E1:** A7 (hình đếm 16 khóa, FIG30; hình Brandt, NT29), nay là `s03-04b`, `s04-08b`. A2, A3, A5, A10 giữ nguyên.
- **Đề xuất sửa ghi chú (mục 1, 2, 13 dưới đây):** **đã quyết theo E5**; ghi chú và lời giải 12.15(b) đã sửa (`review-log.md`, giai đoạn 2). `s07-09b` theo $O(q+T\log(q+1))$.
- **Vòng Codex mới (E3, E4):** `codex_review.py --context` (Codex thấy chữ mặt trang các mạch khác); tối đa ba chu kỳ kể từ bản sửa cấu trúc, cùng điều kiện dừng và các tiêu chí miễn.

**Giai đoạn 2, vòng Codex 1 (2026-12-21), chờ tác giả.**

- **B1. Dừng sớm khi tìm theo khóa chính trên băm tĩnh (`s04-01`).** Codex mạch 4 (ưu tiên 1) đề nghị tìm 15151 chỉ tốn 1 khối, vì 15151 là khóa chính và nằm ở thùng chính. Điều phối viên bác cho deck (NT3, `triage-gd2-v1-m4` hàng 1): Thuật toán 12.24 trả mọi bản ghi có $A=v$ nên đọc cả chuỗi, Mệnh đề 12.25(b) tính $1+c$ khối; deck giữ 2 khối (8,2 ms) cho 15151 và 98345, nêu lý do ở nhãn "đọc cả chuỗi" và ghi chú diễn giả. **Đề xuất sửa ghi chú cho tác giả:** thêm vào Thuật toán 12.24 một nhánh "nếu $A$ là khóa chính thì dừng khi gặp bản ghi đầu tiên", và vào Mệnh đề 12.25 cận 1 khối cho khóa chính nằm ở thùng chính. Nếu tác giả nhận, `s04-01` đổi dòng thay số của 15151 thành $1\cdot4{,}1=4{,}1$ ms và nhãn hình tương ứng.
- **Trạng thái Codex, vòng 1.** Codex hết hạn mức tuần trong vòng 1 của giai đoạn 2 (mở lại 2026-12-27 08:41): mạch 1–5 đã chấm (bản đóng băng v21, mạch 4 trên v22, mạch 5 trên v23). Điểm vòng 1: M1 Ý đồ 8,5, Dẫn dắt 7,5, Liên kết 8,5, Cân bằng 8,0; M2 Dẫn dắt 9,0, còn lại 8,5; M3 8,4–9,3; M4 8,5–9,0; M5 Cân bằng 7,5, còn lại 8,5.

**Giai đoạn 2, vòng 2: Claude CLI thay Codex (2026-12-21).**

- **Thay Codex.** Người dùng (2026-12-21): "codex đã hết hạn mức của tuần … hãy tiếp tục bài 12 mà không dùng codex"; "sử dụng claude độc lập (dùng cli) để thay thế"; "luôn luôn thay thế bằng Claude độc lập qua dòng lệnh khi Codex hết hạn mức". Quy tắc đã vào workspace `CLAUDE.md` và mẫu prompt chung; `codex_review.py --engine auto|codex|claude`. Phiên `claude -p` độc lập (claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh) nhận cùng đầu vào (ảnh, chữ mặt trang, `--context`, báo cáo trước, lời nhắc của tác giả), chấm cùng bảy tiêu chí, cùng điều kiện dừng và tiêu chí miễn; mỗi vòng tính như một vòng Codex trong chuỗi ba chu kỳ của E4. Báo cáo: `nhan-xet-claude-mach{1..5}-2026-12-21-gd2-vong2.md`, `nhan-xet-claude-mach{6,7}-2026-12-21-gd2-vong1.md` (`review-log.md`).
- **Điểm vòng 2 (bản `96006cd`, v25):** M1 (tính) Ý đồ 8,5, Dẫn dắt 8,0, Liên kết 8,5, Cân bằng 8,5; M2 8,5, Dẫn dắt và Từ LT 9,0; M3 Ý đồ 8,4, Hiểu 8,8, Dẫn dắt 8,6, Trực quan 8,9, Liên kết 8,9, Cân bằng 9,4, Từ LT 9,3; M4 8,5–9,0; M5 Cân bằng 8,0, còn lại 8,5; M6 (vòng 1) Ý đồ 8,5, Dẫn dắt 7,0, Trực quan 8,0, Liên kết 7,5, Cân bằng 6,0, Từ LT 6,5 (Hiểu 5,5, miễn); M7 (vòng 1) Ý đồ 8,0, Dẫn dắt 7,5, còn lại 8,5. Các sửa theo `triage-gd2-v2-m123.md`, `triage-gd2-v2-m4567.md` (v26, v27) chưa được chấm lại.
- **C0. Mạch 1 và khung NT11.** "Ý đồ" và "Dẫn dắt" của mạch mở đầu bị giữ bởi những chỗ khung NT11 không chứa: khối chỉ mục chứa gì, cách dùng 60 khối liền, tìm nhị phân và băm liên quan gì tới bài toán (nội dung mạch 2–4, NT13), hai trang danh sách chen giữa và không có lượt bấm (NT11, không `fragment`). Vòng 2 đã sửa phần làm được trên mặt trang (nhãn "quét: xấu nhất", "một khoảng mã", "mức trên: bộ đệm"; phép tính trước kết luận trong hộp). Nếu vòng sau hai tiêu chí vẫn dưới 9, đề xuất tác giả miễn thêm "Ý đồ của mạch" và "Mạch dẫn dắt" cho mạch mở đầu, cùng lý do với ba tiêu chí đã miễn.

Bảy mục gửi tác giả từ `triage-gd2-v2-m4567.md` (không làm được theo quy tắc hiện hành):

1. **15151 đọc 1 khối** (M4): cần thêm vào Thuật toán 12.24 câu "khóa chính thì dừng khi gặp" (NT3); trùng B1 ở trên.
2. **Hai độ sâu khác nhau trước định nghĩa** (M4): phải dời Định nghĩa 12.27 sau ví dụ Einstein; trái thứ tự ghi chú (NT3), đã bác theo D11.
3. **Thử lại, tách nhiều lần** (M4): ví dụ bản ghi Music (Câu hỏi tự kiểm tra 2 của §3.2) cần một trang mới; phần giảng đã ở trần 64 (NT-DSFA-13).
4. **Hình còn thiếu ở mạch 5:** hình từ máy 32 ô (`s05-05` 59/60), hình con trỏ cho chứng minh trộn (`s05-08` 40/40), câu "từ khóa hiếm" (chỉ ở ghi chú diễn giả); đều vướng trần.
5. **Mạch Tổng kết** (M6): Hiểu, Cân bằng và Từ LT đòi gợi lại cách chạy từng thuật toán; NT15 không cho thêm nội dung, hai bảng ở trần 60; ngưỡng phân cụm $b\le236$ khối là kết quả mới, cần vào ghi chú §5 trước. Tác giả chọn (a) miễn thêm hai tiêu chí cho mạch này (D8, D11), hoặc (b) thêm một trang tổng kết kèm ngoại lệ NT-DSFA-13. Ngoài ra: đặt `s06-03b` trước `s06-03`.
6. **So đống với trộn lần lượt trên trang Bài tập 12.15** (M7): vướng trần 60, 40, 30 ở `s07-08`, `s07-09`, `s07-09b`; dòng nhắc lại phải kèm giả thiết "cùng dài".
7. **Dữ liệu ngoài sách cho recitation** (M7): chèn 27, biến thể bitmap có ứng viên bị loại, quy tắc tách lá 2 | 2 trên đề; vướng NT24, NT-DSFA-4 và trần 60.

**Giai đoạn 2, vòng 3: Claude CLI (2026-12-21).**

- **Điểm vòng 3 (bản `471f385`, v28):** M1 (tính) Ý đồ 8,5, Dẫn dắt 8,0, Liên kết 8,5, Cân bằng 8,5 (không đổi); M2 8,5, Dẫn dắt và Từ LT 9,0 (không đổi); M3 Ý đồ 8,6, Hiểu 8,8, Dẫn dắt 8,7, Trực quan 9,0, Liên kết 8,9, Cân bằng 9,4, Từ LT 9,3; M4 Ý đồ, Hiểu, Dẫn dắt, Trực quan, Liên kết 8,5, Cân bằng và Từ LT 9,0; M5 Cân bằng 8,0, còn lại 8,5; M6 (vòng 2) Ý đồ 8,5, Dẫn dắt 7,0, Trực quan 8,0, Liên kết 7,5, Cân bằng 6,0, Từ LT 6,5 (Hiểu 5,5, miễn); M7 (vòng 2) Dẫn dắt 8,0, còn lại 8,5. Báo cáo: `nhan-xet-claude-mach{1..5}-2026-12-21-gd2-vong3.md`, `nhan-xet-claude-mach{6,7}-2026-12-21-gd2-vong2.md`. Sửa theo `triage-gd2-v3-m123.md`, `triage-gd2-v3-m4567.md` (v29, v30) chưa được chấm lại.
- **Điều phối viên đã quyết (tác giả có thể đảo):**
  - Q1: bỏ làn "60 khối liền" ở `s01-04b` và vế 60 khối ở `s01-05` (Tình huống 12.1 chỉ có truy vấn điểm, NT3).
  - Q2: "Chỉ tính thời gian đọc đĩa." lên `s01-04b` (đảo `triage-gd2-v1-m123` hàng 11).
  - Q3: `s02-03` vẽ định vị trước truyền (đảo `triage-gd2-v2-m123` hàng 16).
  - Q4: dòng kết quả Verdi trên hình `s03-14`.
  - Mạch 6: `s06-03b` thành "Vấn đề trung tâm", ngay sau `s06-00`; `s06-03` đổi tên "Ngưỡng $m$ của truy vấn khoảng".
  - Bốn trang rời nhóm ≤ 30 (`s04-02`, `s04-04`, `s05-03`, `s07-07`); nhóm còn 39/71, dư 3 trang.
- **B1 sau vòng 3:** `s04-01` bỏ 15151 (`triage-gd2-v3-m4567` mạch 4 hàng 1; Ví dụ 12.15 chỉ tra 22222 và 98345), nên deck không còn mâu thuẫn với dừng sớm theo khóa chính. B1 chỉ còn là đề xuất sửa Thuật toán 12.24 của ghi chú.

Các mục gửi tác giả từ hai bảng phân loại vòng 3 (không làm được theo quy tắc hiện hành):

- **R1. Mạch 1 và NT11** (`triage-gd2-v3-m123`): "chỉ mục chứa gì", cơ chế tra cứu, lượt bấm. Cả ba vướng NT11, NT13 và quy tắc không `fragment`. Trùng C0: miễn "Ý đồ" và "Dẫn dắt" cho mạch mở đầu. "Dẫn dắt" đứng ở 7,5 → 8,0 → 8,0 qua ba vòng, dù mọi sửa làm được trên mặt trang đã làm.
- **R2. `s03-07` và mốc 10 ms** (M3): trang ở trần 60. Câu "đệm rỗng thì vẫn vượt 10 ms; giữ mức trên: 8,2 ms" cần khoảng 12 âm tiết. Tác giả chọn: cho riêng trang này vượt trần 60, hoặc chuyển dòng bất biến xuống ghi chú diễn giả.
- **R3. Tìm khoảng bằng chữ và một lần tạo gốc mới** (M3, `s03-06`, `s03-10`, `s03-13`): cần một trang riêng, mà phần giảng đã ở trần 64 (NT-DSFA-13). Ví dụ tạo gốc mới không có trong ghi chú (đã có ở `s07-02b`).
- **R4. Hình vướng trần:**
  - hình địa chỉ bản ghi ở `s03-08` (60/60);
  - hai thanh thời gian ở `s02-05` (30/30);
  - con trỏ ở `s05-08`;
  - thanh dung lượng ở `s05-05`, `s05-06`;
  - trục lương ở `s07-06`;
  - đống ở `s07-09`;
  - hai độ sâu ở `s04-04` (đã thay bằng công thức);
  - khung "trước Kim" ở `s04-08b` (đã thay bằng dòng công thức).
- **R5. Dữ liệu không có trong ghi chú hay đề** (NT3, NT24):
  - sức chứa khối chỉ mục và khối tràn chỉ mục (M3);
  - ngưỡng phân cụm $b\le236$ khối;
  - `takes` có $g\ge12$, bảng 4 096 mục;
  - $q=100$ để so trộn lần lượt với đống;
  - chèn 27 vào thùng tràn;
  - (b′) bỏ điều kiện Finance;
  - tra 50000;
  - Kim 0001.

  Muốn dùng thì phải thêm vào ghi chú hay đề trước.
- **R6. Tổng kết, "vì sao đúng" cho từng hàng bảng** (M6 Cân bằng 6,0): không vừa trần 60, và hai bảng là bắt buộc (`AGENTS.md`). Tác giả chọn: thêm một trang bảng thứ ba (phần giảng đã dùng hết 64 trang), hoặc cho vượt trần.
- **R7. Tổng kết, "Từ lý thuyết đến thuật toán"** (6,5): NT15 cấm dạy lại. Đề nghị miễn tiêu chí này cho mạch "Tổng kết", như đã miễn "Hiểu".
- **R8. `s07-08`, "hiệu quả so với…"**: trang đề chép từ sách ở 58/60, không thêm được "Nhắc lại: $T(q+1)/2$".
- **R9. Ba tài liệu ở `s05-06` có $64\cdot2>3$** (dữ liệu sách, Ví dụ 12.22): chỉ giải thích được ở ghi chú diễn giả.
- **R10. Đề xuất sửa ghi chú, Nhận xét 12.19:** hiện ghi "khi các khóa khớp nằm trên một lá". Đề xuất "khi các khóa khớp và khóa đầu tiên vượt khoảng nằm trên cùng một lá": khi đó chỉ mục không phải đọc lá kế để biết khoảng đã hết, nên số nút là $h_i$ và chi phí là $(h_i+m)(t_S+t_T)$. `s06-03` đã ghi giả thiết này (`triage-gd2-v3-m4567` mạch 6 hàng 3; mục 13).

**Giai đoạn 2, vòng 4: Claude CLI (2026-12-21, 2026-12-22).**

- **Điểm vòng 4 (bản `a1eccd9`, v31):**
  - M1 (tính): Ý đồ 8,5, Dẫn dắt 8,5, Liên kết 9,0, Cân bằng 8,5.
  - M2: mọi tiêu chí 9,0 trừ Trực quan 8,5. Lý do duy nhất: hai chỗ chưa có hình, `s02-05` và `s02-06`; cả hai đã thêm ở v32.
  - M3: Ý đồ 8,7, Hiểu 8,8, Dẫn dắt 8,8, Trực quan 9,0, Liên kết 8,9, Cân bằng 9,5, Từ LT 9,3.
  - M4: 8,5–9,0, không đổi.
  - M5: Cân bằng 8,0, còn lại 8,5, không đổi.
  - M6 (vòng 3): Ý đồ 8,5, Dẫn dắt 7,5, Trực quan 8,0, Liên kết 8,0, Cân bằng 6,5, Từ LT 7,0.
  - M7 (vòng 3): Dẫn dắt 8,0, còn lại 8,5.
  - Báo cáo: `nhan-xet-claude-mach{1..5}-…-gd2-vong4.md`, `…mach{6,7}-…-gd2-vong3.md`. Sửa theo `triage-gd2-v4-m123.md`, `triage-gd2-v4-m4567.md` (v32) chưa được chấm lại.
- **Điều phối viên đã quyết (tác giả có thể đảo):**
  - Q1 vòng 4: hình hai thanh ở `s02-05` (đảo v1 hàng 26, v2 hàng 16, vì nhãn không đếm).
  - Q2 (b) vòng 4 bác (NT3): mũi tên từ lá cây theo tên tới khối tràn Verdi.
  - Đảo hai sửa vòng 3 phản tác dụng:
    - dòng "Music: 4,1 < 36,9" ở `s04-08` so hai bảng khác nhau, nay thay bằng dòng `takes` ở `s04-09`;
    - tiêu đề "cho từ khóa hiếm" và dòng $64\,\lvert L(x)\rvert<n_r$ ở `s05-06` đặt ngay trên ví dụ trái điều kiện đó.
  - `s06-03` lên ngay sau `s06-03b`.
  - Giả thiết "đọc lá kế: $m\le5$" ở `s06-03` là số suy ra, chưa có trong ghi chú.
  - `s04-04` thêm hình, 39 → 30.

Các mục gửi tác giả thêm ở vòng 4 (R1–R10 ở trên vẫn mở):

- **R11. M5, vì sao từ khóa hiếm (ghi chú thiếu):**
  - Người chấm nêu ba vòng liền: cầu nối bitmap → chỉ mục đảo không nói vì sao từ khóa là trường hợp $m$ nhỏ.
  - Ghi chú chỉ có điều kiện $64\,\lvert L(x)\rvert<n_r$ (dòng 1052), không có lý do. Ví dụ ba tài liệu của sách (Ví dụ 12.22) lại trái điều kiện đó.
  - Cần thêm vào §4.2 một câu có nguồn, kèm một số liệu kho văn bản (mục 13). Chưa có câu này thì M5 không qua "Ý đồ".
- **R12. M4, Thuật toán 12.24:** ghi vào ghi chú lý do đọc cả chuỗi: khóa không có hay khóa lặp. Khớp `s04-01` mới, thay B1 (mục 13).
- **R13. M5, `s05-10`, lối đi tiếp sang Bài tập 12.15:** D7/D10 chặn, VP cấm câu chỉ đường. Tác giả chọn: cho một dòng "Câu hỏi:" mở, hoặc bỏ yêu cầu.
- **R14. M4, bảng địa chỉ của `takes`** ($g\ge12$, 32 KB): không có trong ghi chú (NT3).
- **R15. M6:**
  - giá đệm 30–111 khối, ngưỡng phân cụm 236 khối: không có trong ghi chú (NT15);
  - Nhận xét 12.19: ca $m\le5$ (mục 13);
  - miễn "Từ LT" cho Tổng kết (trùng R7).
- **R16. M7, dữ liệu ngoài đề (NT24):** câu (c) của 12.13, động cơ 11 mức, chèn 27, $q=100$. Cột "Đọc đĩa" ở `s07-10` vướng trần 60.
- **R17. M1, M3:**
  - M1 "Ý đồ" và "Cân bằng" vẫn bị chặn bởi cơ chế chỉ mục (C0/R1);
  - M3 vẫn bị chặn bởi R2–R4:
    - `s03-07`: mốc 10 ms;
    - tìm khoảng và tạo gốc mới;
    - `s03-08`.
  - Câu "cây trên mã cũng vậy" ở `s03-14` vướng nhóm ≤ 30 (trang 30); câu này ở ghi chú diễn giả.

**Giai đoạn 2, vòng 6: Claude CLI (2026-12-22), lượt cuối của mạch 1, 3, 4, 5.**

- **Điểm** (mạch 1, 3, 4, 5 vòng 6; mạch 6, 7 vòng 5; bản `fe77637` = v37):
  - M1 (tính): Ý đồ 8,5, Dẫn dắt 9,0, Liên kết 9,0, Cân bằng 8,5 (Hiểu 7,5, Trực quan 8,5, Từ LT 7,5: miễn).
  - M3: Ý đồ 8,8, Hiểu 8,9, Dẫn dắt 9,0, Trực quan 9,1, Liên kết 8,9, Cân bằng 9,5, Từ LT 9,4.
  - M4: Ý đồ 8,5, Dẫn dắt 8,5, Liên kết 8,5; Hiểu, Trực quan, Cân bằng, Từ LT 9,0.
  - M5: Liên kết 9,0; còn lại 8,5.
  - M6 (vòng 5): Ý đồ 8,5, Dẫn dắt 8,5, Trực quan 8,0, Liên kết 8,0, Cân bằng 7,0, Từ LT 7,5 (Hiểu 6,5, miễn).
  - M7 (vòng 5): Dẫn dắt 8,0, Cân bằng 9,0, còn lại 8,5.
- **Trạng thái:** mạch 1, 3, 4, 5 **hết sáu lượt (E4)**: lần sửa cuối ở v38 (`triage-gd2-v6-m13.md`, `triage-gd2-v6-m4567.md`), không chấm lại. Mạch 2 đạt (vòng 5). Mạch 6, 7 còn lượt 2 của chu kỳ 3.
- **Điều phối viên đã quyết ở vòng 6 (tác giả có thể đảo):**
  - D4: bỏ "phân cụm: b ≤ 1" khỏi `s06-03` (hình và ghi chú diễn giả). Số học đúng theo cận Mệnh đề 12.17(c), nhưng là cận xấu nhất (lá nửa đầy); lá đầy thì $b=2$ cho 32,9 < 44. Nên đây không phải ngưỡng chọn, và ghi chú không có số này.
  - `s06-05` thêm điều kiện (3) $b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)$ của lời giải Bài tập 12.16 (b), gỡ mâu thuẫn giữa (1) và "khúc Brooklyn dài".
  - `s05-10` "mỗi phần tử" (D3); `s07-05b` "Mười khóa: không thùng nào phải nối tràn." (D8); `s07-05` "nhân đôi" (D9); `s07-07` kết luận "quét 4 khối rẻ hơn" (D7).
  - M7 hàng 4 (`s07-09b`, đặt tên "trộn lần lượt" cho $\frac{q+1}{2}T$) bác vì 31 > 30 (FIG30); xem R24.

**Còn thiếu sau sáu lượt** (mạch 1, 3, 4, 5, 6, 7; mỗi tiêu chí dưới 9: lý do của người chấm ở lượt cuối và chỗ chặn; mạch 6, 7 theo `triage-gd2-v6-m67.md`, điểm vòng 6 trên `e1baaca`):

| Mạch | Tiêu chí | Điểm | Lý do của người chấm | Chặn bởi |
|---|---|---|---|---|
| 1 | Ý đồ | 8,5 | "cơ chế chỉ mục và chữ 'mức trên trong bộ nhớ' vẫn 'không rút ra được từ trang chiếu'" | NT11 (một hộp) và mục tác giả C0/R1/R19; hình tra chỉ mục cần số liệu không có trong ghi chú (NT3); nhãn giải thích dài vượt trần 30 của `s01-04b` |
| 1 | Cân bằng | 8,5 | "Phần trực giác về cơ chế chỉ mục vẫn mỏng" | Như trên |
| 3 | Ý đồ | 8,8 | "Ý 1 hổng ở mốc 10 ms (`s03-07`)" | Trần 60 (`s03-07` 60/60, cao 690/720); dòng bất biến giữ Cân bằng 9,5 (Q1 vòng 5 bác); 8,2 ms thuộc Tình huống 12.1 ở mạch 6; R2 |
| 3 | Hiểu | 8,9 | "Ý 2 hổng ở tạo gốc mới (`s03-10`) và hai trường hợp biên của tìm khoảng" | Ghi chú không có ví dụ tạo gốc trên cây giảng viên; trần 64 trang giảng (NT-DSFA-13); v1 hàng 48; R3. "Hết lá": trần 30 của `s03-06` |
| 3 | Liên kết | 8,9 | "Ý 3 hổng ở `s03-07` và `s03-08`" | Trần 60 của hai bảng chi phí (NT-DSFA-7); R4 |
| 4 | Ý đồ | 8,5 | Khối `takes` thiếu lý do cho $c=0$ và kích thước bảng; khối nằm trong trang chứng minh | Ghi chú thiếu: Mệnh đề 12.30 chỉ giả sử không tràn, không có cỡ con trỏ (R23). Trang riêng bị NT-DSFA-13 chặn; câu tiêu đề cho khối vượt trần (`s04-09` 30/30) |
| 4 | Dẫn dắt | 8,5 | Nối `s04-02` → `s04-03` → `s04-04`; lượt bấm; câu dẫn trước đáp án `s04-07` | Trần (`s04-03` 29/30, `s04-04` 30/30); không fragment (P7); câu dẫn hỏi–đáp là câu hỏi tu từ hay câu chỉ đường (VP) |
| 4 | Liên kết | 8,5 | Ý 3: $2^g\ge4\,000$ và $c=0$ chưa có lý do | $2^g$ và 36,9 đã sửa ở v38 (D1, D2); $c=0$: ghi chú thiếu (R23) |
| 5 | Ý đồ | 8,5 | Không trang nào nói "mỗi từ khóa chỉ có trong ít tài liệu"; không nói $(q+1)T/2$ có cách tốt hơn và bài đi tiếp đâu | Ghi chú thiếu câu có nguồn về độ hiếm của từ khóa (R11, R22). Lối sang 12.15: D7/D10 và VP (R13); câu đống cần khoảng 14 chữ, `s05-10` 29/30 |
| 5 | Hiểu | 8,5 | Hai cầu nối trên; nghĩa chữ "đảo" | Như trên; mũi tên "tài liệu → từ / từ → tài liệu" vướng trần `s05-06` 38/40 |
| 5 | Dẫn dắt | 8,5 | Gắn với hai cầu nối | Như Ý đồ |
| 5 | Trực quan | 8,5 | `s05-08` toàn công thức, không có hình con trỏ | Thêm hình thì trần thành 30, mà `s05-08` đang 39; tách trang bị NT-DSFA-13 chặn |
| 5 | Cân bằng | 8,5 | `s05-08`: bất biến thiếu vế "một danh sách hết" | Trần `s05-08` 39/40, vế thêm cần khoảng 12 chữ |
| 5 | Từ LT | 8,5 | Gắn với cầu nối chỉ mục đảo | Ghi chú thiếu (R11) |
| 6 | Ý đồ | 8,5 | "nhánh phân cụm ở s06-03 nay không có điều kiện" | Ghi chú thiếu: bảng tổng kết (dòng 1260) chỉ ghi "tệp xếp theo khóa"; ngưỡng tính từ (1) phụ thuộc độ đầy lá (D2, R27). Trần: `s06-03` 30/30, nhãn dài hơn 5 âm tiết bị tính |
| 6 | Dẫn dắt | 8,5 | "Chưa có câu hỏi mở đầu, chưa có câu nối sang Bài 13" | NT12 (trang tên mạch); VP cấm câu hỏi tu từ và câu chỉ đường; `s06-08` 59/60 |
| 6 | Trực quan | 8,0 | "không có hình mới. s06-04 và s06-05 là nơi hình dải khối giúp nhiều nhất" | Thêm hình thì trần thành 30 (FIG30), mà `s06-04`, `s06-05` đang 40; NT-DSFA-13; không fragment (P7) |
| 6 | Liên kết | 8,0 | "`branch` không có số, (1) và (3) không thay số được, và vế phải của (3) không kể lại được" | (3) nay có số `takes` của lời giải (v40). `branch` không có số trong đề sách (NT24); (1) chỉ thay số được khi chọn giả thiết lá, ghi chú thiếu (R27) |
| 6 | Cân bằng | 7,5 | "Còn thiếu: một con số, và một câu về giả thiết bị bỏ thì hỏng ra sao" | Con số đã thêm (204). Cột "bỏ giả thiết thì": hai bảng `s06-01`, `s06-02` ở 60/60, cột cố định theo `AGENTS.md:167` (R6) |
| 6 | Từ LT | 8,0 | "(1) và (3) dùng hai kế hoạch phân cụm khác nhau, và nhánh phân cụm ở s06-03 không có ngưỡng" | Ghi chú và lời giải: Mệnh đề 12.17(c), lời giải 12.16(a) đi dọc lá, 12.16(b) thì không (R27); miễn tiêu chí cho Tổng kết chờ tác giả (R7) |
| 7 | Ý đồ | 8,5 | "s07-00 và s07-10: bốn bài giúp đọc ít khối thế nào" | Trần `s07-10` 60/60; 12.9, 12.11, 12.15 không tính khối, nên câu ở `s07-00` sẽ hứa sai (R28) |
| 7 | Hiểu | 8,5 | Ba chỗ "không rút ra được" (`s07-00`/`s07-10`, `s07-07`, `s07-09b`) | Hai chỗ đã sửa ở v40; chỗ đọc đĩa của bốn bài chặn như trên |
| 7 | Dẫn dắt | 8,0 | Tiêu đề, câu chuyển giữa các bài | Tiêu đề đã sửa (v40). Câu chuyển là câu chỉ đường (VP); câu đối chiếu cây và băm vượt trần `s07-03` (28 → khoảng 40) |
| 7 | Trực quan | 8,5 | "nửa phải s07-09 vẫn trống"; trục lương `s07-06` | `s07-09` 40/40, `s07-06` 59/60; thêm hình thì trần thành 30 (FIG30) |
| 7 | Liên kết | 8,5 | "«4 khối» ở s07-07 (nhẹ), và vế $\frac{q+1}{2}T$ ở s07-09b (nặng)" | Cả hai đã sửa ở v40, không còn chỗ hở bị chặn; chưa chấm lại |
| 7 | Từ LT | 8,5 | Bitmap thắng quét khi nào; đống hơn trộn bao nhiêu | Dòng $k\le10$ đã thêm. $q=100$, $T=10^5$ là dữ liệu mới (NT24); `s07-09b` 30/30 (R24, R28) |

Các mục gửi tác giả thêm ở vòng 6 (R1–R22 ở trên vẫn mở, trừ phần ghi đã đóng):

- **R23. M4, Mệnh đề 12.30 hoặc Ví dụ 12.16:** một câu về điều kiện tràn: tràn chỉ xảy ra khi hơn $f_r$ bản ghi trùng cả $h(v)$ (mục 13 mục 7). Câu "khóa chính thì mã băm khác nhau" của người chấm sai: hai khóa khác nhau vẫn có thể trùng mã. Kèm cỡ con trỏ nếu muốn ghi kích thước bảng.
- **R24. M7, `s07-09b`:** nới FIG30 cho trang này để đặt tên "trộn lần lượt" cho $\frac{q+1}{2}T$ (bản thử 31 > 30), hoặc bỏ "Lời giải:" ở trang tiếp nối.
- **R25. Để mạch 1, 3 đạt mà vẫn giữ nhóm ≤ 30:** nới NT11 cho Bài 12, cho phép một hình nhỏ ở `s01-05` (R1); cho `s03-07`, `s03-08` vượt 60, hoặc thêm một trang giảng (65 > 64) cho tạo gốc mới và chi phí khoảng (R2–R4).
- **R26. M6** (còn lượt 2 của chu kỳ 3): cột "bỏ giả thiết thì" cho hai bảng tổng kết (R6); miễn "Từ LT" cho Tổng kết (R7, R15).

**Giai đoạn 2, vòng 6 của mạch 6–7: Claude CLI (2026-12-22), lượt cuối.**

- **Điểm** (bản `e1baaca` = v39): M6 Ý đồ 8,5, Dẫn dắt 8,5, Trực quan 8,0, Liên kết 8,0, Cân bằng 7,5, Từ LT 8,0 (Hiểu 6,5, miễn). M7 Cân bằng 9,0, Dẫn dắt 8,0, còn lại 8,5.
- **Trạng thái:** mạch 6, 7 hết sáu lượt (E4); lần sửa cuối ở v40 theo `triage-gd2-v6-m67.md`, không chấm lại. Bảng "Còn thiếu sau sáu lượt" ở trên có thêm hàng mạch 6, 7.
- **R27. M6, kế hoạch phân cụm:** thống nhất Mệnh đề 12.17(c), lời giải 12.16(a) (đi dọc chuỗi lá) và 12.16(b) (không dùng lá); chọn giả thiết lá (nửa đầy hay đầy) để nhánh phân cụm ở `s06-03` có ngưỡng (D2: $b\le1$ hay $b\ge2$). Hoặc thêm vào 12.16(a): "với chỉ mục phân cụm chỉ cần lá đầu: đọc liền từ bản ghi Brooklyn đầu".
- **R28. M7:** sợi chỉ "đọc đĩa" ở `s07-00`, `s07-10` (nới trần `s07-10` hoặc đổi cột); NT24 cho câu (c) của 12.13 và số liệu $q=100$; nới FIG30 cho `s07-09b` nếu muốn tên đầy đủ "(3) trộn lần lượt" (thay R24).

**Giai đoạn 2, vòng 5: Claude CLI (2026-12-22).**

- **Điểm vòng 5** (mạch 1–5 vòng 5 trên `0df0fbf` = v33; mạch 6, 7 vòng 4 trên cùng bản):
  - **M2: `STOP: passed`** (Ý đồ 9, Hiểu 9, Dẫn dắt 9, Trực quan 9, Liên kết 9,5, Cân bằng 9, Từ LT 9). Mạch 2 đóng băng.
  - M1 (tính): Ý đồ 8,5, Dẫn dắt 8,5, Liên kết 9,0, Cân bằng 8,5; không đổi so với vòng 4. Lý do Ý đồ: "cơ chế của chỉ mục và chi phí đĩa của tìm nhị phân vẫn 'không rút ra được từ trang chiếu'".
  - M3: Ý đồ 8,7, Hiểu 8,8, Dẫn dắt 8,8, Liên kết 8,9, Trực quan 9,0, Cân bằng 9,5, Từ LT 9,3; không đổi. Người chấm: "Mảnh đã có nhưng chưa được lắp vào chỗ cần" (ca Verdi).
  - M4: Hiểu 9,0, Trực quan 9,0 (lên); Ý đồ, Dẫn dắt, Liên kết 8,5.
  - M5: mọi tiêu chí 8,5 (Cân bằng lên từ 8,0).
  - M6 (vòng 4): Ý đồ 8,5, Dẫn dắt 8,5, Trực quan 8,0, Liên kết 8,0, Cân bằng 7,0, Từ LT 7,5 (Hiểu 6,5, miễn).
  - M7 (vòng 4): Dẫn dắt 8,0, còn lại 8,5.
  - Sửa theo `triage-gd2-v5-m13.md` (v34), bản rà chính xác v34 và `triage-gd2-v5-m4567.md` (v35) chưa được chấm lại.
- **Điều phối viên đã quyết ở vòng 5 (tác giả có thể đảo):**
  - `s01-05`: thêm dòng hiển thị chi phí tìm nhị phân, giữ câu hỏi trung tâm (NT11); bác phần đổi câu hỏi.
  - `s03-14`: bác Y3(b) (cận dạng $h_i+1\le\lceil\log\rceil+1$ không phải phát biểu của ghi chú, dòng 418) và Y3(c) (giữ "N = 15 < 16" ở tầng dữ liệu).
  - `s03-07`: bác Q1 (đổi dòng "Bất biến" lấy dòng ngân sách 10 ms), vì dòng bất biến mang Cân bằng 9,5 và 8,2 ms thuộc tình huống (mạch 6). R2 vẫn mở.
  - Rà chính xác v34, cả năm mục theo phương án nhãn SVG, không tăng số đếm.
  - Sửa lỗi nội dung "phân cụm luôn thắng" ở `s06-03` (hình) và `s06-05` (ô Chọn, công thức (1)).

Các mục gửi tác giả thêm ở vòng 5 (R1–R17 ở trên vẫn mở, trừ phần ghi rõ dưới đây):

- **R18. Ba số suy ra do điều phối viên duyệt** (cùng loại với $m\le5$ của vòng 4; mục 9, 13 mục 7):
  - $g\ge12$ ở `s04-09` (Mệnh đề 12.30, `takes` 100 000 bản ghi, $f_r=25$). Thay phần "$g\ge12$" của R14; 32 KB vẫn không dùng (NT3).
  - Ngưỡng phân cụm $b\le1$ ở `s06-03` (Mệnh đề 12.17(c), kể cả chuỗi lá; v36 thay "bỏ ≥ 164 khối" của v35, sai). Thay phần "ngưỡng phân cụm" của R15 và R5 ($b\le236$ ở đó cũng bỏ chuỗi lá). Vòng 6: bỏ khỏi deck (D4, cận xấu nhất, không phải ngưỡng); mục này đóng.
  - Công thức (1) phân cụm ở `s06-05`, dạng Mệnh đề 12.17(c) từ v36.
  Tác giả chọn: giữ và ghi vào ghi chú (mục 13 mục 7), hoặc bỏ khỏi deck.
- **R19. M1 vẫn chặn ở cơ chế chỉ mục** (C0/R1/R17): vòng 5 xác nhận chỗ hở duy nhất còn lại của Ý đồ và Cân bằng là "chỉ mục chứa gì, tra thế nào"; hình tra chỉ mục C1–C4 của người chấm dùng số liệu không có trong ghi chú và đổi khung NT11. Chưa có quyết định của tác giả thì M1 khó lên 9.
- **R20. M3, ca Verdi trên cây theo mã:** người chấm cần câu "cây trên mã: lá có mục 32222 trỏ tới khối tràn"; cây theo mã không có trong ghi chú (NT3). `s03-14` đã nối "+ Verdi (32222)" với Kết luận "lá trỏ thẳng cả bản ghi ở khối tràn". Mũi tên từ lá tới khối tràn vẫn bác (Q2(b) vòng 4).
- **R21. M7, "11 mức lương":** dòng động cơ của `s07-06` (vòng 5) đếm từ dữ liệu đề, nên không còn là dữ liệu ngoài đề như R16 ghi; các phần khác của R16 (câu (c), chèn 27, $q=100$, cột "Đọc đĩa") vẫn mở.
- **R22. M5 vẫn chờ R11** (vì sao từ khóa hiếm). Vòng 5 sửa mọi ô khác của M5 (`s05-05`, `s05-10`); người xét ước M5 không qua khi ô này còn treo.

Các mục dưới đây là bản ghi của vòng storyboard 1–3, giữ để đối chiếu.

1. **Ví dụ 12.4 (một lần định vị mỗi khối, hàng 22):** ghi chú chỉ nói ba khối 2, 3, 4 ở "ba vị trí khác nhau", dù chúng kề nhau. Đề xuất nêu lý do (mỗi vòng tìm nhị phân đọc khối ở vị trí mới sau khi đầu đọc đã rời khối trước) hoặc nêu giả thiết của mô hình (mỗi vòng là một lần đọc ngẫu nhiên). Deck dùng ý này trong dòng "Lời giải:" của `s02-05`. Chờ tác giả (quyết định 2026-12-20).

2. **Ghi chú dòng 1339 (đề xuất ghi chú của vòng 2, hàng 62):** "chuỗi kỳ vọng 9 khối" sai nghĩa: $\lceil(100\,000/480)/25\rceil=9$ là số khối của một thùng nhận đúng tải trung bình, không phải kỳ vọng số khối của chuỗi (kỳ vọng của $\lceil X/25\rceil$ khác $\lceil\mathbb{E}X/25\rceil$). Đề xuất: "theo tải trung bình, chuỗi khoảng 9 khối". Deck (`s04-01`) đã dùng "tải trung bình cần 9 khối". Chờ tác giả.

**Còn lại sau vòng storyboard thứ ba (bảng phân loại `triage-codex-sb-v3.md`, mục 7; vòng cuối theo quy tắc ba vòng mỗi phần).** Các mục dưới đây chạm quy tắc hay quyết định đã có, nên chưa áp dụng; mỗi mục để tác giả chọn.

3. **A1. Hộp "Vấn đề trung tâm" (`s01-05`): có ghi "tra một bản ghi theo khóa chính" không?** Codex nêu ba vòng liên tiếp và coi đây là chỗ hở chính của mạch mở đầu. Số trong hộp (100 truy vấn mỗi giây, 44 ms) và lời giải ở `s06-03b` đều thuộc Tình huống 12.1 (khóa chính); câu hỏi trung tâm của ghi chú lại nói "các bản ghi thỏa một điều kiện" (NT11). Phương án vừa trần, trang vẫn 29: "**Câu hỏi:** bảng đăng ký học `takes` 400 khối liền nhau, mỗi giây 100 lượt tìm theo khóa chính; quét cả bảng:" + hiển thị $100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}$ + "Cấu trúc nào chỉ đọc vài khối?". Giữ như hiện nay thì "Ý đồ" của mạch 1 khó lên 9.
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): nhận.** `s01-05` dùng câu đề xuất, trang 29. Lý do: hộp vẫn đủ dữ liệu, đầu ra, giới hạn của NT11; số của hộp lấy từ Tình huống 12.1.

4. **A2. Câu bất biến của tìm nhị phân trên mặt trang `s02-05`:** "Nếu mã tồn tại, nó vẫn nằm trong phần được giữ lại." Codex đề nghị ở vòng 2 và vòng 3. Thêm câu làm trang lên 40, rời nhóm ≤ 30; biên trung vị chỉ còn đủ khi không trang nào khác rời nhóm. Vòng 3 hàng 11 đã cho thấy phần giữ lại bằng công thức trong ô.
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): bác.** Câu bất biến ở ghi chú diễn giả `s02-05`. Lý do: biên trung vị quá mỏng.

5. **A3. Hai dải khối dữ liệu trên `s03-08`** (cùng bốn tên, xếp theo tên và xếp theo mã). Codex nêu cả ba vòng; báo cáo mạch 3 coi đây là khoảng trống lớn nhất. `s03-08` ở 57–60 âm tiết; thêm hình thì trang thành trang có hình, trần 30. Chỉ làm được nếu tác giả cho tách trang, mà phần giảng đã 55/55, nên cần bỏ một trang khác.
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): bác.** Hai dải phân cụm, không phân cụm mô tả bằng lời ở ghi chú diễn giả `s03-08`. Lý do: không còn trang (55/55).

6. **A4. Ví dụ dung lượng cho từ hiếm (`s05-05`, `s05-06`):** $m=10$ cho $640<10\,000$ bit; $m=1\,000$ cho $64\,000>10\,000$ bit. Số suy ra từ $64m<n_r$ của ghi chú nhưng ghi chú không có (P1); vòng 1 và vòng 2 đã bác. Lập luận mới của vòng 3: ví dụ ba tài liệu ở `s05-06` cho bitmap 3 bit, gọn hơn danh sách 128 bit, ngược với lý do chuyển sang danh sách. Hướng sửa: (a) cho phép hai dòng hiển thị này (đếm 0); (b) đề xuất NT3: thêm vào ghi chú sau Nhận xét 12.35.
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): nhận phương án (a).** Hai dòng thay số vào khối hiển thị của dòng "Lưu ý:" trên `s05-05` (đếm 0, vẫn hai khối hiển thị). Lý do: đây là dòng thay số NT31 của bất đẳng thức $64m<n_r$ với $n_r$ của ghi chú.

7. **A5. Bảng "ít nhất 2 trong 3 từ" trên `s05-09`:** đã bác hai vòng vì lộ lời giải Bài tập 12.15 ở recitation. Codex cho rằng mạch 5 kết thúc đột ngột ở ký hiệu tổng quát. Giữ quyết định thì "Dẫn dắt" của mạch 5 có thể dừng ở 8,5.
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): bác.** Lý do: Bài tập 12.15 ở recitation giữ ví dụ đã giải.

8. **A6. Lượt toàn bài của `codex_review.py` chỉ gửi phần kế hoạch chung.** Codex tự nói nhiều nhận xét (bitmap "chưa có hàng bit", `s04-06` "thiếu El Said, Gold") là do không thấy mặt trang, và đếm được 56/67 mã trang. Muốn lượt toàn bài lên 9 thì cần gửi kèm danh sách mã, tiêu đề và mặt trang (sửa công cụ của điều phối viên); nếu không, chấp nhận lượt toàn bài dừng ở 8,5.
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49):** việc của công cụ, không đổi storyboard.

9. **A7. Đề xuất Codex lặp lại nhưng chạm quy tắc của tác giả.** Nếu tác giả giữ các quy tắc này, các tiêu chí liên quan có thể dừng ở 8,5:
   - nhãn tiếng Việt dưới ngoặc trong công thức (NT26): `s02-06`, `s03-07`, `s03-08`, `s04-08`, `s05-08`;
   - dòng dẫn mạch dạng câu hỏi (NT12);
   - câu hỏi dự đoán hai ý ở `s04-07` (NT33, một câu hỏi);
   - hình Brandt (trạng thái chưa chạy, NT29);
   - phản ví dụ truy vấn khoảng trên hình băm tĩnh `s04-01` (NT25);
   - hình đếm 16 khóa và cây phản ví dụ $n=3$ (FIG30);
   - bỏ câu so với thuật toán đã biết ở `s03-06`, `s05-07` (quy ước của học phần).
   - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): giữ các quy tắc** NT26, NT12, NT33, NT29, NT25, FIG30 và quy ước của học phần.

**Mạch 6–7, vòng storyboard thứ ba** (bảng phân loại `triage-codex-sb-v3.md`, mục 8.5).

10. **A10. Câu hỏi tổng hợp 32,8 ms trên `s06-06`** (hàng 114): giữ ba mức trên, 7 bản ghi rải rác, $(1+7)\cdot4{,}1=32{,}8<44$ ms. Trang ở trần 40; đặt câu này lên mặt trang thì phải bỏ câu tìm nhị phân (mục tiêu 1).
    - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49):** câu hỏi và lời giải vào ghi chú diễn giả `s06-06` như câu hỏi mở rộng; mặt trang giữ ba câu.
11. **A11. Đề xuất Codex lặp lại chạm quy tắc** (hàng 104, 111, 134, 136, 139, 144; hình ở hàng 98, 105, 108, 133): nhãn tiếng Việt dưới ngoặc và trong `\text{}` (NT26), câu hỏi gợi mở trên đề recitation (NT-DSFA-12), đổi ngưỡng đề sách (BT-DSFA-11), hình thêm vào trang đã quá trần trang có hình (FIG30), hình quá 7 phần tử có nhãn (NT25).
    - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): giữ các quy tắc**, như A7.
12. **A12. Dừng vòng storyboard.** Mỗi phần đã qua ba vòng Codex (mục 0 quyết định 13 có điểm vòng 3).
    - **Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49):** không chạy vòng thứ tư; các hàng C, Y vòng 3 đã áp dụng cho cả bảy mạch.
    - **Tiêu chí còn dưới 9 ở vòng 3, để tác giả xem** (không tính tiêu chí đã miễn):
      - toàn bài: "Ý đồ của mạch", "Hiểu trực quan thuật toán", "Trực quan hóa", "Liên kết ví dụ–toán", "Cân bằng trực giác–chứng minh", "Từ lý thuyết đến thuật toán" 8,5;
      - mạch 1: "Ý đồ của mạch", "Mạch dẫn dắt", "Liên kết ví dụ–toán", "Cân bằng trực giác–chứng minh" 8,5 (A1 đã sửa hộp "Vấn đề trung tâm");
      - mạch 2, 3: "Ý đồ của mạch", "Hiểu trực quan thuật toán", "Liên kết ví dụ–toán", "Cân bằng trực giác–chứng minh", "Từ lý thuyết đến thuật toán" 8,5 (A2, A3 bác);
      - mạch 4: như mạch 2, 3, riêng "Cân bằng trực giác–chứng minh" 8;
      - mạch 5: "Hiểu trực quan thuật toán", "Mạch dẫn dắt", "Liên kết ví dụ–toán", "Cân bằng trực giác–chứng minh", "Từ lý thuyết đến thuật toán" 8,5 (A5 bác);
      - mạch 6: "Cân bằng trực giác–chứng minh" 8 và "Từ lý thuyết đến thuật toán" 8 (đề xuất chính còn lại là A10); "Ý đồ của mạch", "Mạch dẫn dắt", "Trực quan hóa", "Liên kết ví dụ–toán" 8,5;
      - mạch 7: "Ý đồ của mạch" 8 (hàng 120 sửa dòng dẫn) và "Cân bằng trực giác–chứng minh" 8 (hàng 140 sửa dòng kết luận `s07-09b`); "Hiểu trực quan thuật toán", "Mạch dẫn dắt", "Liên kết ví dụ–toán", "Từ lý thuyết đến thuật toán" 8,5.
    - Điểm sau khi áp dụng vòng 3 chỉ đo được ở vòng Codex trên deck nháp.

Đề xuất sửa ghi chú (NT3) còn chờ (A8 của bảng phân loại): mục 1, 2 ở trên và mục 13 (câu $8{,}2$ ms; §4.3, $qT$ so với $T(q+1)/2$); vòng 3 không thêm đề xuất NT3 nào. Điều phối viên quyết 2026-12-20 (tác giả vắng, nhật ký hàng 49): ghi chú giữ nguyên, các đề xuất này chờ tác giả; deck đã dùng câu chữ đúng.

Đã quyết (2026-12-20): thứ tự §2 giữ như ghi chú, cận chiều cao trước tìm kiếm (hàng 42 bị bác); ít nhất $k$ trong $q$ từ khóa trên mặt trang mạch 5 (`s05-09`, điều phối viên chọn (b)); các quyết định ở mục 0 điểm 11.

## 15. Tệp cũ sẽ xoá khi commit deck

Tám SVG của bài cũ "Mô hình I/O và sắp xếp ngoài bộ nhớ" trong `2627-1/img/lec-12/`, deck mới không tham chiếu (Q1):

- `buffer-manager.svg`
- `external-sort.svg`
- `kway-merge.svg`
- `merge-tree.svg`
- `materialize-pipeline.svg`
- `replacement-runs.svg`
- `replacement-selection.svg`
- `io-hierarchy.svg`

Deck cũ `2627-1/lecture-12-mo-hinh-io-va-sap-xep-ngoai-bo-nho.html` còn được git theo dõi và vẫn tham chiếu tám tệp này (`index.html` không còn liên kết tới nó); xóa SVG mà giữ deck cũ thì deck cũ hỏng hình, nên deck cũ cần xóa cùng commit hoặc giữ cả hai. Bài 13 mới (sắp xếp ngoài và phép kết nối) có thể dùng lại `external-sort.svg`, `kway-merge.svg`, `replacement-selection.svg`, `replacement-runs.svg`, `merge-tree.svg`: kiểm kế hoạch Bài 13 trước khi xóa.

## 16. Nhật ký thay đổi

**Đồng bộ với bản đóng băng v40, 2026-12-22** (đầu vào: deck v40, giống hệt deck trong repo; `triage-gd2-v6-m67.md`; `review-log.md` các hàng v39, vòng 6 mạch 6–7 và biên tập v40; lint v40).

- **Mục 0:** mục 16; mọi mạch đã dừng.
- **Mục 6:**
  - Mạch 6, 7: dòng "Trạng thái: hết sáu lượt (E4)".
  - Tiêu đề mới `s07-02` "…, chèn mười khóa", `s07-03` "…, chèn 9, 10, 8".
  - Mặt trang v40 của `s06-05`, `s07-05`, `s07-07`, `s07-09b`; `s07-05b` chỉ đổi nhãn hình. "Quyết định" ghi ba sửa nhẹ của v39 và các hàng Y của `triage-gd2-v6-m67`.
  - Sửa ghi nhầm ở bản đồng bộ v38: `s07-07` 39 → 40 (lint v38 đã là 40).
  - "Số đếm" theo `deck_lint.py` v40 (không đổi so với v38).
- **Mục 9:** D1, D2, D4–D6 của mạch 6–7.
- **Mục 10, 11:** v40; trung vị 30, 40/71 ≤ 30; cùng bảy phát hiện.
- **Mục 14:** điểm vòng 6 của mạch 6–7; hàng mạch 6, 7 trong bảng "Còn thiếu sau sáu lượt"; R27, R28.

**Đồng bộ với bản đóng băng v38, 2026-12-22** (đầu vào: deck v38, giống hệt deck trong repo; `triage-gd2-v6-m13.md`, `triage-gd2-v6-m4567.md`; `review-log.md` các hàng vòng 6 và biên tập v38; lint v38).

- **Mục 0:** mục 15, vòng 6.
- **Mục 5, 6 (`s06-03`):** nhãn "phân cụm: b khối liền" thay "b ≤ 1" (D4).
- **Mục 6:**
  - Mạch 1, 3, 4, 5: dòng "Trạng thái: hết sáu lượt (E4)".
  - 12 trang đổi từ v37 tới v38. 10 trang có mặt trang đổi chép lại từ v38, ghi "(bản đóng băng v38)": `s01-05`, `s03-01b`, `s03-14`, `s04-09`, `s05-10`, `s06-03`, `s06-05`, `s07-05`, `s07-05b`, `s07-07`. `s01-04b`, `s03-06` chỉ đổi hình, ghi ở "Quyết định".
  - "Số đếm" của mọi trang theo `deck_lint.py` v38.
  - "Quyết định" ghi các hàng Y của hai bảng phân loại vòng 6, kể cả điều kiện (3) ở `s06-05` và "phần tử" ở `s05-10`.
- **Mục 9:** D1–D9 và (3).
- **Mục 10, 11:** v38; trung vị 30, 40/71 ≤ 30; bảng v36, v32, v30, v27 ở 10.1–10.4; cùng bảy phát hiện.
- **Mục 13:** mục 7 bỏ ngưỡng phân cụm (D4), thêm câu điều kiện tràn (R23).
- **Mục 14:** điểm vòng 6, quyết định của điều phối viên, bảng "Còn thiếu sau sáu lượt" cho mạch 1, 3, 4, 5, R23–R26.

**Đồng bộ với bản đóng băng v36, 2026-12-22** (đầu vào: deck v36, giống hệt deck trong repo; `rv-deck-chinh-xac-v35.md`; lint v36).

- **Ngưỡng phân cụm:** "164 khối" của v35 sai (chỉ đếm $h_i$ nút, bỏ chuỗi lá của Mệnh đề 12.17(c)). Mục 0, 5, 6 (`s06-03`), 9, 13, 14 R18 ghi lại theo $f_r=25$, $m=25\,b$, $\lceil19/2\rceil=10$: $b=1$ cho 32,8 ≤ 44, $b=2$ cho 45,2 > 44, nhãn "phân cụm: b ≤ 1".
- **`s06-05`:** công thức (1) theo dạng Mệnh đề 12.17(c) (mục 6, 9, 13).
- **Mặt trang v36:** `s04-09` (ngoặc $n_r$, $f_r$), `s05-10` ("mỗi định danh", 28 → 29), `s06-05`.
- **Mục 10, 11:** v36; nhóm ≤ 30 giữ 40/71, trung vị 30, cùng bảy phát hiện.

**Đồng bộ với bản đóng băng v35, 2026-12-22** (đầu vào: deck v35, giống hệt deck trong repo; `triage-gd2-v5-m13.md`, `triage-gd2-v5-m4567.md`, `rv-deck-chinh-xac-v34.md` của scratchpad; `review-log.md` các hàng vòng 5, biên tập v34, v35; lint v35).

- **Mục 0:** mục 14, trạng thái vòng 5; mạch 2 đạt.
- **Mục 1:** liên kết 5 → 6 theo khối suy luận mới của `s06-03b`.
- **Mục 5:** nhãn đổi ở vòng 5 (chín hình, không hình mới); hàng `takes-lookup-lanes`, `kofq-count-merge`, `structure-choice`.
- **Mục 6:**
  - Mạch 2: dòng "Trạng thái: đạt, đóng băng" (`STOP: passed`, vòng 5); không trang `s02-*` nào đổi từ v32 tới v35.
  - 20 trang đổi từ v32 tới v35 (v33 chỉ đổi ghi chú diễn giả `s06-00`). 13 trang có mặt trang đổi chép lại từ v35, ghi "(bản đóng băng v35)"; `s06-00` sửa dòng từ khóa; các trang chỉ đổi hình ghi ở "Quyết định".
  - "Số đếm" của mọi trang theo `deck_lint.py` v35.
  - "Quyết định" ghi các hàng Y của hai bảng phân loại vòng 5, các mục rà chính xác v34 và các phần điều phối viên bác (Y3(b), Y3(c), phần đổi câu hỏi của Y1).
  - Trường "Hình" của `s06-03` theo nhãn v35.
- **Mục 9:** số vòng 5, kèm cách suy ra $g\ge12$, ngưỡng phân cụm và công thức (1).
- **Mục 10:** số đếm v35; trung vị 30, 40/71 ≤ 30; bảng v32, v30, v27 ở 10.1–10.3.
- **Mục 11:** v35, cùng bảy phát hiện.
- **Mục 13:** mục 7, ba số suy ra.
- **Mục 14:** điểm vòng 5, quyết định của điều phối viên, R18–R22.

**Đồng bộ với bản đóng băng v32, 2026-12-22** (đầu vào: deck v32, giống hệt deck trong repo; `triage-gd2-v4-m123.md`, `triage-gd2-v4-m4567.md` của scratchpad; `review-log.md` các hàng phân loại vòng 4 và biên tập v32; lint v32).

- **Mục 1:** liên kết 5 → 6 theo thứ tự mạch 6 vòng 4.
- **Mục 5:** hai hình mới (`instructor-time-bars-slide.svg`, `extendable-hash-depths-slide.svg`), hàng `structure-choice` và danh sách nhãn đổi ở vòng 4.
- **Mục 6:**
  - 28 trang có mặt trang, tiêu đề, hình hay thứ tự đổi từ v30 tới v32. 23 trang có mặt trang đổi chép lại từ v32, ghi "(bản đóng băng v32)". Các trang chỉ đổi hình ghi ở "Quyết định".
  - "Số đếm" của mọi trang theo `deck_lint.py` v32.
  - "Quyết định" ghi hàng Y, Q của hai bảng phân loại vòng 4, kể cả hai sửa vòng 3 bị đảo (`s04-08`, `s05-06`).
  - Trường "Hình" mới ở `s02-05`, `s04-04`.
  - Tiêu đề `s05-06` trở lại "Chỉ mục đảo".
  - `s06-03` chuyển lên ngay sau `s06-03b`.
- **Mục 9:** số tính lại vòng 4.
- **Mục 10:** số đếm v32; trung vị 30, 40/71 ≤ 30; bảng v30, v27 giữ ở 10.1, 10.2.
- **Mục 11:** v32, cùng bảy phát hiện.
- **Mục 13:** ca $m\le5$ cho Nhận xét 12.19; Thuật toán 12.24; §4.2 từ khóa hiếm.
- **Mục 14:** điểm vòng 4, quyết định của điều phối viên, R11–R17.

**Đồng bộ với bản đóng băng v30, 2026-12-21** (đầu vào: deck v30, giống hệt deck trong repo; `triage-gd2-v3-m123.md`, `triage-gd2-v3-m4567.md` của scratchpad; `review-log.md` các hàng phân loại vòng 3, biên tập v29, v30, rà v29; lint v30).

- **Mục 1:** liên kết 1 → 2 bỏ làn 60 khối liền (Q1); liên kết 5 → 6 theo thứ tự mạch 6 mới.
- **Mục 5:** hàng `takes-lookup-lanes`, `structure-choice`, `throughput-bars` theo v30; danh sách nhãn hình đổi ở vòng 3 (14 tệp).
- **Mục 6:**
  - 31 trang có mặt trang, tiêu đề hay hình đổi từ v27 tới v30. 23 trang có mặt trang đổi chép lại từ v30, ghi "(bản đóng băng v30)". 8 trang chỉ đổi hình ghi ở "Quyết định".
  - "Số đếm" của mọi trang theo `deck_lint.py` v30.
  - "Quyết định" ghi hàng Y, Q của hai bảng phân loại vòng 3 và hai chỗ rà v27 ở bản `471f385` (`s04-05` "giá trị băm", `s07-02` $t$).
  - `s01-04b`, `s01-05`: chức năng, hình, ghi chú diễn giả, số liệu bỏ làn 60 khối.
  - Mạch 6: `s06-03b` "Vấn đề trung tâm" chuyển lên ngay sau `s06-00`; `s06-03` "Ngưỡng $m$ của truy vấn khoảng"; chức năng, hình, ghi chú diễn giả theo v30.
  - Tiêu đề `s05-06` "Chỉ mục đảo cho từ khóa hiếm".
- **Mục 7:** `s01-04b` hai làn.
- **Mục 9:** số tính lại của vòng 3.
- **Mục 10:** số đếm v30; trung vị 30, 39/71 ≤ 30; bảng v27 giữ ở 10.1.
- **Mục 11:** v30, cùng bảy phát hiện.
- **Mục 13:** đề xuất sửa Nhận xét 12.19.
- **Mục 14:** điểm vòng 3, các quyết định của điều phối viên, B1 sau vòng 3, R1–R10 gửi tác giả.

**Đồng bộ với bản đóng băng v27, 2026-12-21** (đầu vào: deck v27, giống hệt deck trong repo; `triage-gd2-v2-m123.md`, `triage-gd2-v2-m4567.md` của scratchpad; `review-log.md` các hàng biên tập v26, v27, rà v26).

- **Mục 6:** 44 trang có mặt trang đổi (mạch 1–7) chép lại từ v27, ghi "(bản đóng băng v27)"; "Số đếm" của mọi trang theo `deck_lint.py` v27; "Quyết định" ghi hàng Y của hai bảng phân loại vòng 2, hai hàng Q điều phối viên nhận (`s02-05b` 40000, `s02-06` $\lfloor b/2\rfloor$) và các chỗ biên tập viên lệch (`s03-07` cột "Mỗi lần", khoảng dòng −3pt; `s05-05` khoảng dòng −4pt; `s06-03b` `gathered`; `s06-03` phông hình 27; "10" không đơn vị ở `s03-07`; hàng 14 mạch 2 bỏ qua). Tiêu đề `s02-06b`: "Xấu nhất: tìm nhị phân nhanh hơn quét từ 330 khối".
- **Mục 10:** số đếm v27; trung vị 30, 43/71 ≤ 30; 16 trang ở đúng 30.
- **Mục 11:** số `SYLL40` của `s03-07` theo v27.
- **Mục 14:** vòng 2 bằng Claude CLI thay Codex (quyết định của người dùng), điểm vòng 2, mục C0 (mạch 1 và NT11), bảy mục gửi tác giả của `triage-gd2-v2-m4567.md`.

**Đồng bộ với bản đóng băng v24, 2026-12-21** (đầu vào: deck v24, giống hệt deck trong repo; `review-log.md` các hàng đợt A, đợt B, rà v19–v23; `triage-gd2-v1-m123.md`, `-m4.md`, `-m5.md` của scratchpad).

- **Mục 6:** trường "Mặt trang" của mọi trang có câu chữ đổi (mạch 1–5, `s06-00`, `s06-01`, `s06-03`, `s07-00`, `s07-01`, `s07-05b`, `s07-07` … `s07-10`) chép lại từ v24, ghi "(bản đóng băng v24)"; "Số đếm" của mọi trang là số `deck_lint.py`; "Quyết định" ghi hàng phân loại Y đã áp dụng, chỗ biên tập viên lệch kế hoạch (`s03-01b` bỏ con trỏ tràn; `s02-06b` bỏ dòng $b_r=4$; `s04-08b` bỏ dòng ba lần tìm; `s04-05` "băm chưa trùng hết"; `s04-09` chuỗi tràn chỉ ở ghi chú diễn giả) và ô "giữ định nghĩa" của `s06-01`. Ghi chú diễn giả cập nhật ở `s01-04b`, `s01-05`, `s02-06b`, `s04-01`, `s04-08b`, `s04-09`, `s05-10`, `s06-01`. `s03-04b` chuyển lên trước `s03-04`; tiêu đề `s02-06b`, `s07-10` theo deck.
- **Mục 7:** tên mục tiêu 4 theo `s01-03`; vai của `s03-04b`, `s04-08b`, `s05-10`.
- **Mục 10:** bảng số đếm v24 thay số dự kiến; trung vị 30, 43/71 ≤ 30, trang có hình trung vị 29.
- **Mục 11:** các phát hiện của v24 (`SYLL40` ×3, `NOTECOPY`, `STRUCT` ×3) và `SVGMISSING` của bản sao.
- **Mục 14:** B1 (dừng sớm theo khóa chính, `triage-gd2-v1-m4` hàng 1 bác theo NT3, đề xuất sửa ghi chú) và trạng thái Codex (hết hạn mức tuần, mạch 6–7 chưa chấm ở giai đoạn 2, mở lại 2026-12-27).
- Mục 1: thêm lần đổi thứ tự `s03-04b`; liên kết 1 → 2 theo hộp `s01-05` mới.

**Giai đoạn 2, 2026-12-21** (đầu vào: `ke-hoach-cau-truc-v1.md`, điều phối viên duyệt; `review-log.md` E1–E5; NT-DSFA-13).

- **Cấu trúc:** thêm `s01-04b`, `s02-05b`, `s02-06b`, `s03-01b`, `s03-04b`, `s03-14`, `s04-02`, `s04-08b`, `s05-10` (phần giảng 64 trang) và `s07-02b`, `s07-10` (recitation 14 trang); `s03-03` lên trước `s03-02`; `s04-04b` xuống sau `s04-06`. Phút: 9 + 16 + 34 + 26 + 22 + 13 = 120; recitation 60.
- **Trang sửa:** `s01-05` (hộp nêu ngưỡng 2 khối rời hay 60 khối liền nhau), `s02-06` (điểm đảo chiều sang `s02-06b`), `s02-07` (dòng "Kết luận:"), `s03-02` (ghi chú diễn giả), `s03-03` (khung phóng nút, bỏ một dòng), `s03-05`, `s03-13` (dòng hiển thị sang `s03-04b`, `s03-14`), `s04-01` (ba lần tìm, `takes` sang `s04-02`), `s04-04b` (vị trí), `s04-06` (đếm mục), `s04-09` (thành trang có hình), `s05-08`, `s05-09` (ghi chú diễn giả), `s06-03b` (năm thanh, tiêu đề mới), `s07-00` (dòng dẫn), `s07-01` (quy ước), `s07-02` (hình chỉ giữ cây sau mười khóa), `s07-05b` (hình thêm ô chèn 19), `s07-09b` ($\log(q+1)$).
- **Hình:** 10 SVG mới, 4 SVG sửa (mục 5), cộng `recit-bplus-a-slide.svg` rút về cây sau mười khóa.
- **Mật độ:** trung vị dự kiến 30, 43 trong 71 trang ≤ 30 (mục 10.0).
- **Câu chữ mặt trang** theo `no-ai-slop` chế độ Edit; nếu bản deck của người biên tập khác câu chữ ở đây, điều phối viên yêu cầu đồng bộ lại storyboard.

**Vòng sửa thứ nhất, 2026-12-20** (đầu vào: `gate-storyboard-v1.md`, `triage-codex-sb-v1.md`; quyết định của tác giả và điều phối viên ngày 2026-12-20).

- **Cổng storyboard áp dụng:** G1–G42, đủ 9 nghiêm trọng, 18 trung bình, 15 nhẹ. Áp dụng một phần: G25 (bảng bit có; tiêu đề giữ câu khẳng định vì NT13, mục 12 điểm 3), G36 (trang có hình trung vị 27,5, bốn trang ≤ 20; mục 5). G24: giữ `term-c`, `term-d` cho $g$, $g_j$ (điều phối viên chọn). G41: thành đề xuất sửa ghi chú (mục 13).
- **Bảng phân loại Codex áp dụng (chấp nhận, yêu cầu sửa):** hàng 3, 4, 6 (chỉ mục tiêu 5), 12, 16, 18–25, 27–39, 41, 43, 45–50, 52, 53, 55–59, 61, 62, 64, 65, 68–70, 72, 74, 75, 77, 79–88, 90, 91, 95, 98, 100–103, 106, 107 (chỉ câu 1), 112–114, 116–119, 121, 125–127. Hàng 36, 47, 86 theo phương án không thêm trang; hàng 102 và 118 theo quyết định 2026-12-20.
- **Không áp dụng:** hàng 8, 9, 10, 13, 26, 67, 97 (quyết định 2026-12-20); mọi hàng bác bỏ; hàng 123 (tùy chọn, trang ở trần); câu động cơ của hàng 38 (trang ở trần, ý ở dòng dẫn mạch 3).
- **Cấu trúc:** thêm `s04-04b`, `s06-03b` (phần giảng 55 trang); thêm `s07-05b`, `s07-09b` (recitation 12 trang, ngoại lệ Q7 của Bài 12). Phút: 8 + 15 + 32 + 26 + 26 + 13 = 120.
- **Mật độ sau vòng sửa:** trung vị 30, 34 trong 60 trang ≤ 30; không trang nào vượt trần (mục 10).

**Vòng sửa thứ hai, 2026-12-20** (đầu vào: `triage-codex-sb-v2.md`; quyết định của điều phối viên về hàng 101, 115, 127; quyết định của tác giả ngày 2026-12-20, nhật ký yêu cầu hàng 48).

- **Áp dụng (C, Y), theo mạch:**
  - Mạch 1: hàng 1, 5, 6, 7, 8 (`s01-01`, `s01-02`, `s01-03`, `s01-05`).
  - Mạch 2: hàng 11, 13–16, 18, 20, 22–26, 28, 29.
  - Mạch 3: hàng 30, 31, 33–35, 37, 38, 40–42, 44, 46, 48–50, 52.
  - Mạch 4: hàng 54–56, 58–63, 65, 68–71 (hàng 70 vào ghi chú diễn giả `s04-09`).
  - Mạch 5: hàng 74, 75, 77, 79, 80, 82–87.
  - Mạch 6: hàng 12, 91–96, 98, 105, 106, 110.
  - Mạch 7: hàng 114–122, 124, 127, 129–132.
  - Bảng mạch và liên kết: hàng 114, 138.
  - Hàng B có bổ sung ghi chú diễn giả theo bảng phân loại: hàng 88 (`s05-08`, chưa gồm tra từ điển), hàng 102 (`s06-02`, điều kiện còn thiếu).
- **Áp dụng có điều chỉnh:**
  - Hàng 1: "quét cả bảng:" thay "quét hết bảng mỗi lần:", để `s01-05` còn 29.
  - Hàng 80: nhãn "Einstein (xóa)" và dòng NOT bỏ "rồi", để `s05-04` còn 40.
  - Hàng 117: dòng (d) viết $8<9$ bằng công thức, trang còn 28.
  - Hàng 85: nhãn `s03-12` rút còn "5 con: 3 và 2" (5 âm tiết), để không bị đếm.
  - Hàng 5: ô "(Bài 01)" bỏ chỉ bớt 2 (số trong ô không đếm); giá trị $t_T=0{,}1$ ms, $t_S=4$ ms chuyển từ ô "Khối" xuống khối hiển thị dưới bảng, cùng dòng `takes`, để `s01-02` ở 40 mà giữ "tối đa" (NT17 cấm thay chữ bằng ký hiệu).
- **Không áp dụng:**
  - Hàng 101: theo phương án dự phòng của điều phối viên, `s06-02` giữ nguyên vì không giữ được ≤ 60 (mục 12 điểm 9).
  - Mọi hàng B và mọi hàng "đã bác vòng 1".
- **Quyết định của tác giả ghi vào storyboard:**
  - Miễn ba tiêu chí cho mạch mở đầu (đầu mạch 1) và "Hiểu trực quan thuật toán" cho "Tổng kết" (đầu mạch 6).
  - Mục 0 quyết định 12.
  - Đề xuất A3 về ghi chú dòng 1339 ở mục 14.
- **Cấu trúc:** không thêm trang; phần giảng 55, recitation 12. Hình mới `extendable-hash-einstein-slide.svg` làm `s04-06` thành trang có hình (23 trang có hình).
- **Mật độ sau vòng sửa:** trung vị 30, 32 trong 60 trang ≤ 30 (dư 2); không trang nào vượt trần (mục 10).
- **Sửa sau vòng 2 (điều phối viên, NT17 "không thay chữ bằng ký hiệu"):** `s01-02` giữ "tối đa", giá trị $t_T$, $t_S$ xuống khối hiển thị (40); `s07-08` dòng "Nhắc lại:" giữ "lấy ra", "vun đống" (59). Rà các trang khác: không trang nào đạt trần nhờ thay chữ bằng ký hiệu.

**Vòng sửa thứ ba, 2026-12-20, phần kế hoạch chung và mạch 1–5** (đầu vào: `triage-codex-sb-v3.md`; mạch 6–7 chờ báo cáo Codex vòng 3).

- **Áp dụng (C, Y), theo mạch:**
  - Mạch 1: hàng 3, 4 (ghi chú diễn giả), 5, 6, 9 (phần bố cục), 10 (dựng).
  - Mạch 2: hàng 11, 12 (phần ghi chú diễn giả theo lý do của hàng B), 15, 17, 18, 20, 21, 22, 25, 26.
  - Mạch 3: hàng 27 (sửa cả mô tả hình và dòng hiểu nhầm của `s03-11`: cha có 4 con trỏ trước khi chèn), 28, 29, 30 (biến thể), 31, 32, 33, 34, 37 (biến thể không chữ), 38, 39, 40, 42, 44, 45, 46, 47, 48.
  - Mạch 4: hàng 51, 52, 53, 54, 55, 56, 57, 58, 60, 61, 65, 66, 67, 68, 71 (dựng).
  - Mạch 5: hàng 72 (phần hình), 73, 74, 77 (phần ghi chú diễn giả), 79, 80 (phần viền), 82, 84, 85, 86, 87, 88, 89.
  - Bảng mạch và liên kết: hàng 89, 93.
- **Áp dụng có điều chỉnh (NT17: không nén câu, không thay chữ bằng ký hiệu):**
  - Hàng 15, 18 (`s02-06`): giữ "trường hợp xấu nhất"; câu trực quan "Mỗi vòng giữ nhiều nhất một nửa:" (9) thay bản 10 chữ; trang 40.
  - Hàng 40 (`s03-08`): công thức $b$ trong ô đếm 0, nên trang 59 (bảng phân loại ghi 60).
  - Hàng 67 (`s04-09`): kết luận "(I1)–(I3) luôn đúng, nên tra bảng chỉ đúng thùng." (11) thay bản bỏ "của $h(v)$"; trang 40.
  - Hàng 82, 85 (`s05-02`, `s05-03`): nhãn "lương từ 80 000" viết lại bằng chữ thay "≥" của vòng 2; `s05-02` 25, `s05-03` 30.
- **Không áp dụng:** mọi hàng B và mọi hàng "đã bác"; mục "Còn lại cho tác giả" A1–A7 chép vào mục 14 (điểm 3–9).
- **Cấu trúc:** không thêm trang; phần giảng 55, recitation 12.
- **Mật độ:** trung vị 30; 32 trong 60 trang ≤ 30, không trang nào của nhóm lên trên 30; sáu trang ở đúng 30 (mục 10). Không trang nào vượt trần.
- **Quyết định của điều phối viên cho mục 14 điểm 3–9, 2026-12-20 (tác giả vắng, nhật ký hàng 49):** nhận A1 (`s01-05`, 29) và A4 phương án (a) (`s05-05`, hiển thị, 59 không đổi); bác A2, A3 (ý vào ghi chú diễn giả `s02-05`, `s03-08`), A5; A6 là việc công cụ; A7 giữ quy tắc. Đề xuất sửa ghi chú giữ chờ tác giả. Mật độ không đổi: trung vị 30, 32 trong 60 trang ≤ 30.

**Vòng sửa thứ ba, 2026-12-20, mạch 6–7** (đầu vào: `triage-codex-sb-v3.md` mục 8, hàng 96–148; quyết định của điều phối viên về A10–A12, tác giả vắng, nhật ký yêu cầu hàng 49).

- **Áp dụng (C, Y), theo mạch:**
  - Mạch 6: hàng 96, 97, 99 (`s06-03`); 100, 102 (`s06-03b`, chỉ hình); 109, 110 (`s06-05`); phần ghi chú diễn giả của hàng 114 (A10, `s06-06`), 116 (`s06-06`), 118 (`s06-03b`).
  - Mạch 7: hàng 120 (`s07-00`); 123 (`s07-02`, hình); 125 (`s07-03`, mô tả hình); 126, 127 (`s07-04`); 128 (ghi chú diễn giả), 129 (`s07-05`); 130, 131 (`s07-05b`); 132 (`s07-06`); 135, 137 (`s07-08`); 138 (`s07-09`); 140, 143, 145 (`s07-09b`).
  - Hàng 148: không đổi storyboard; `s07-02`, `s07-05b`, `s07-09b` vào kiểm tra hình của deck.
- **Hàng 126 (độ chính xác):** quy ước của `s07-04` thành "tra $g$ bit đầu; thùng đầy, $g_j=3$: nối thùng tràn". Đối chiếu `exercises.md` Bài tập 12.11: quy ước ở đó thay điều kiện của bước *kiểm luật dừng* của Thuật toán 12.28 bằng $g_j=3$, và bước đó chỉ chạy khi thùng đầy; gợi ý cũng bắt đầu bằng "Thùng đầy …". Bản vòng 2 ("$g_j=3$: nối thùng tràn") đọc như C [2], $g_C=3$ phải nối thùng tràn.
- **Áp dụng có điều chỉnh (NT17: không nén câu, không thay chữ bằng ký hiệu):**
  - Hàng 97: số 400, 4 viết thường, không bọc `$…$`; kết luận 19 (17 sau nhãn).
  - Hàng 127: `s07-04` đếm 58 (bảng phân loại ghi 57; dòng $h(x)$ là 12).
  - Hàng 138: bước 1 "Vun đống nhỏ nhất gồm (mã đầu, danh sách)." (9) thay bản 10 chữ của bảng phân loại, để `s07-09` ở 40; "so theo mã" ở ghi chú diễn giả.
  - Hàng 109: phương án dự phòng (giữ "hai khoảng", "quét", 40) nếu công thức cuộn ở 390 px (mục 12 điểm 14).
- **Không áp dụng:** mọi hàng B và mọi hàng "đã bác"; hàng 98 (hình phụ 41 / 45,1 ms).
- **Trang đổi ở mạch 6–7:** `s06-03`, `s06-03b`, `s06-05`, `s06-06`, `s07-00`, `s07-02`, `s07-03`, `s07-04`, `s07-05`, `s07-05b`, `s07-06`, `s07-08`, `s07-09`, `s07-09b` (mặt trang, hình hay ghi chú diễn giả; chi tiết ở mục "Quyết định" của từng trang). Mục 5 (bảng hình), 9 (số), 10 (mật độ), 12 (điểm 13, 14) cập nhật theo.
- **Mật độ:** `s06-03` 11 → 19, `s06-05` 40 → 39, `s07-04` 60 → 58, `s07-06` 52, `s07-08` 59 → 58, `s07-09` 39 → 40, `s07-09b` 26 → 29. Trung vị 30; 32 trong 60 trang ≤ 30 (không trang nào của nhóm lên trên 30); trang có hình trung vị 28, mọi trang ≤ 30. Không trang nào vượt trần.
- **Kết thúc vòng storyboard (A12):** điểm vòng 3 của mọi phần ở mục 0 quyết định 13; tiêu chí còn dưới 9 và A10, A11 ở mục 14 điểm 10–12. Không có đề xuất sửa ghi chú (NT3) mới.
