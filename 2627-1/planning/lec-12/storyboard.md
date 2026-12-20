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

## 1. Bảng mạch

| Mạch | Tên (trang tiêu đề mạch) | Loại | Câu hỏi của mạch (NT10, NT13) | Đầu vào | Đầu ra | Mục ghi chú | note-topic-id | Trang tiêu đề | Số trang | Phút |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | (câu hỏi trung tâm) | kiến thức Bài 01 và CTDL | nêu được câu hỏi trung tâm có số; đọc được $n_r$, $f_r$, $b_r$ của một bảng | Mở đầu, Mục tiêu, Kiến thức tiên quyết | `lec-12-topic-01` | — (bìa `lec12-s01-01`) | 5 | 8 |
| 2 | Mô hình chi phí I/O và phép chọn | chi phí | Tìm một bản ghi theo mã trên tệp xếp theo mã tốn bao nhiêu ms khi quét và khi tìm nhị phân? | $t_T$, $t_S$, khối (Bài 01) | tính được thời gian quét $t_S+b_r t_T$ và tìm nhị phân $\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)$ từ số lần truyền và định vị (44 ms, 36,9 ms trên `takes`); nêu được hai giới hạn của tìm nhị phân | §1 | `lec-12-topic-02` … `-04` | `lec12-s02-00` | 6 | 15 |
| 3 | Chỉ mục có thứ tự và B+-Tree | khái niệm + thuật toán | Cấu trúc nào trên đĩa tìm một khóa hay một khoảng khóa bằng vài lần đọc, và giữ được điều đó khi chèn? Phân rã (hàng 35): (i) khối nào cần đọc; (ii) một khóa hay một khoảng tốn bao nhiêu lần đọc; (iii) đường tìm còn ngắn khi bảng tăng | mô hình chi phí, 9 lần định vị của tìm nhị phân | tra cứu điểm, khoảng và chèn trên B+-Tree; đếm được số nút đọc, $(h_i+1)(t_S+t_T)$; chứng minh được $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ và vì sao phép chèn giữ định nghĩa | §2 | `-05` … `-08` | `lec12-s03-00` | 14 | 32 |
| 4 | Chỉ mục băm | thuật toán | Đọc một khối cho mỗi truy vấn điểm được không, và giữ được khi bảng tăng? | truy vấn điểm B+-Tree đọc $h_i+1$ khối | tính được chi phí băm tĩnh $(1+c)$ khối và giới hạn khi bảng tăng; chèn được trên băm mở rộng; dùng (I1)–(I3) giải thích vì sao tra 1 thùng khi không tràn | §3 | `-09` … `-11` | `lec12-s04-00` | 10 | 26 |
| 5 | Bitmap Index và chỉ mục đảo | thuật toán + chi phí | Kết hợp tập kết quả của nhiều điều kiện hay nhiều từ khóa thế nào mà không đọc lại bản ghi? (hàng 79) | B+-Tree và chỉ mục băm trả tập con trỏ cho từng điều kiện | trả lời được truy vấn nhiều điều kiện bằng AND, OR, NOT trên bitmap ($\lceil n_r/w\rceil$, $2\lceil n_r/w\rceil$ phép toán); giao được hai danh sách đảo với $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so; phát biểu được bài toán ít nhất $k$ trong $q$ | §4.1–4.3 (§4.3: bài toán ở `s05-09`, thuật toán ở recitation) | `-12` … `-14` | `lec12-s05-00` | 10 | 26 |
| 6 | Tổng kết | tổng kết | (trả lời câu hỏi trung tâm) | đầu ra mạch 2–5 | chọn được cấu trúc theo loại truy vấn và nêu giả thiết làm lựa chọn hỏng ($m\le6$ trên `takes`); kiểm được 100 truy vấn mỗi giây bằng mô hình chi phí | §5, Tình huống 12.1, Tóm tắt | `-15`, `-17`, `-18`, `-19`, `-20` | `lec12-s06-00` | 10 | 13 |
| 7 | Bài tập trên lớp | bài tập (NT-DSFA-4) | Khi chèn khóa, lập bitmap hay trộn $q$ danh sách, mỗi cấu trúc chạy thế nào và vì sao vẫn đúng? (vòng 3 hàng 93) | mạch 3–5 | dựng được B+-Tree và bảng băm mở rộng bằng cách chèn từng khóa; lập được Bitmap Index theo khoảng và trả lời truy vấn hai điều kiện; thiết kế và chứng minh được phép trộn $q$ danh sách bằng đống (vòng 3 hàng 93); lời giải 12.9, 12.11, 12.13, 12.15 khớp `exercises.md` | `exercises.md` | — | `lec12-s07-00` | 12 (ngoại lệ Q7) | 60 |

Phần giảng: 5 + 6 + 14 + 10 + 10 + 10 = 55 trang (kể cả bìa và trang tiêu đề mạch), đúng trần Q7; 8 + 15 + 32 + 26 + 26 + 13 = 120 phút. Recitation: 12 trang, 60 phút; vượt khoảng 6–10 trang của Q7 và NT-DSFA-11 theo ngoại lệ riêng của Bài 12 (tác giả, 2026-12-20, nhật ký yêu cầu hàng 47): hai trang thêm là phần hai của lời giải 12.11 và 12.15. "Bài tập về nhà" và "Tài liệu tham khảo" giữ hai trang riêng vì NT15 và NT-DSFA-10 đòi cả hai, trang tham khảo là trang cuối của mạch.

Liên kết giữa các mạch (NT13):

- 1 → 2: câu hỏi trung tâm nêu bảng đăng ký học 400 khối, 100 truy vấn mỗi giây, quét 4 400 ms; mạch 2 tách 44 ms của một lượt quét thành lần định vị và lần truyền.
- 2 → 3: tìm nhị phân trên `takes` vẫn tối đa 9 lần định vị (36,9 ms), cần tệp xếp theo đúng khóa và hỏng khi có khối tràn; mạch 3 dựng một cấu trúc chỉ ra khối cần đọc.
- 3 → 4: truy vấn điểm qua B+-Tree vẫn đọc $h_i+1$ khối (20,5 ms trên `takes`); mạch 4 tìm cách đọc 1 khối.
- 4 → 5: ví dụ dùng hai chỉ mục riêng, theo khoa và theo lương, mỗi chỉ mục trả tập con trỏ cho một điều kiện; điều kiện "Finance và lương 80 000" cần kết hợp hai tập đó (vòng 2 hàng 138; vòng 3 hàng 89: B+-Tree và băm không nhất thiết đơn thuộc tính, `takes` dùng khóa ghép); mạch 5 biến mỗi điều kiện thành một hàng bit và mỗi từ khóa thành một danh sách đã xếp (hàng 79).
- 5 → 6: mỗi cấu trúc có loại truy vấn và giả thiết riêng; mạch 6 đặt chúng cạnh nhau và trả lời câu hỏi trung tâm.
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
| `io-seq-random-slide.svg` (vẽ lại `io-seq-random.svg`) | `s02-03` | so sánh | hai hàng vị trí khối "liền nhau" và "rải rác" với mũi tên định vị; hai thanh cùng tỉ lệ 44 ms và 1 640 ms, phần truyền `term-a`, phần định vị `term-b`; nhãn "1 lần định vị", "400 lần định vị"; khung phóng "44 = 40 + 4" (vòng 1 hàng 19, vòng 2 hàng 28) | câu so sánh 44 ms với 1 640 ms, "gấp 37 lần" |
| `instructor-blocks-search-slide.svg` (vẽ lại `instructor-blocks-search.svg`, bỏ nhãn thời gian) | `s02-04` | quá trình | nhãn "bảng giảng viên, 4 khối", "xếp theo mã", "Tìm ID = 76766"; bốn khối với ba mã mỗi khối; đường "quét" một mũi tên định vị rồi liền bốn khối; đường "tìm nhị phân" đánh số 1–3 tới khối 2, 3, 4, nhãn "so sánh" giữa hai lần định vị nếu còn ≤ 7 phần tử có nhãn; bản ghi 76766 viền đậm (vòng 1 hàng 16, 21; vòng 2 hàng 11, 14) | mô tả hai đường đọc, dữ kiện bốn khối |
| `overflow-binary-search-slide.svg` (mới) | `s02-07` | trạng thái | bốn khối, tên dưới khối (Mozart, Einstein, Katz, Crick); khối tràn cuối tệp chứa 32222; đường tìm 32222 dừng ở khối 2 "không có"; bản ghi trong khối tràn "vẫn tồn tại"; khối 2 phóng to "22222 … 33456", "khối 2 đầy", 32222 nét đứt "lẽ ra ở đây" (vòng 1 hàng 31, 32; vòng 2 hàng 16) | tệp không xếp theo tên; khối tràn làm tìm nhị phân sai |
| `multilevel-index-slide.svg` (vẽ lại `multilevel-index.svg`) | `s03-01` | cấu trúc | bốn tầng "1 khối", "100 khối", "10 000 khối" (nhãn "chỉ mục dày"), "1 triệu bản ghi"; đường tra cứu "đọc 3 khối"; nhãn "nhị phân: 14 lần" (hàng 37); nhãn "100 mục mỗi khối"; khung phóng chỉ mục thưa 4 khối của bảng giảng viên với các mục (khóa đầu, khối), quy tắc "mốc lớn nhất ≤ 58583", đường tìm 58583 qua mục 45565 tới khối 3 (vòng 1 hàng 36; vòng 2 hàng 30) | số khối mỗi mức của Ví dụ 12.7; Ví dụ 12.6 |
| `bplus-instructor-slide.svg` (vẽ lại `bplus-instructor.svg`) | `s03-03` | cấu trúc | cây ba mức, $n=4$; nhãn "3 con, 2 mốc", "2 con" dưới nút trong; ba nhãn khoảng dưới nhánh của [Einstein | Gold] (vòng 3 hàng 30); không nhãn "2 khóa", "3 khóa"; mức đánh số ở lề; đường tìm Katz đánh số 1–4 tới khối dữ liệu 3; vạch "chỉ mục / dữ liệu"; con trỏ bản ghi và con trỏ lá kế ở lá [Gold, Katz, Kim] (vòng 1 hàng 41, 47, G29; vòng 2 hàng 34, 35) | danh sách năm lá và hai nút trong; đường tìm Katz |
| `bplus-find-range-slide.svg` (vẽ lại `bplus-find-range.svg`) | `s03-06` | quá trình | ba bước "1 tìm lá đầu", "2 quét lá", "3 sang lá kế"; lá không đi qua làm mờ "bỏ qua"; "4 khóa khớp"; Mozart "vượt cận, dừng"; nhãn "[El Said, Kim]", "1 khớp", "3 khớp", "vượt Kim: dừng" theo lá (G13, vòng 1 hàng 46, vòng 2 hàng 37, vòng 3 hàng 28) | các bước tìm khoảng bằng lời; ví dụ El Said tới Kim |
| `bplus-insert-adams-slide.svg` (vẽ lại `bplus-insert-adams.svg`) | `s03-09` | trạng thái trước và sau | hai khung "trước", "sau"; lá [Brandt, Califieri, Crick] và Adams; sau: [Adams, Brandt], [Califieri, Crick] viền đậm; nét đứt Califieri lên cha; nhãn "chép lên", "lá mới", "4/4 con" (hàng 52) | nội dung lá trước và sau, cha mới |
| `bplus-insert-flow-slide.svg` (mới) | `s03-10` | quá trình | sáu ô bước "tìm lá", "chèn vào lá", "tách lá" (nhãn "chép"), "tách nút trong" (nhãn "chuyển"), "đưa lên cha", "tạo gốc mới"; điều kiện dừng "lá ≤ n−1 khóa: dừng", "cha ≤ n con: dừng"; cạnh "cha vượt n con", "gốc tách"; vòng về "đưa lên cha"; "tạo gốc mới" hai nhánh (vòng 1 hàng 53, vòng 2 hàng 44) | thứ tự và điều kiện chuyển bước của Thuật toán 12.20 |
| `bplus-before-lamport-slide.svg` (mới) | `s03-11` | cấu trúc | cây sau khi chèn Adams; lá [Gold, Katz, Kim] viền đậm, nhãn "nhận Lamport", "4/4 con" ở cha; 4 con trỏ của cha đánh số 1–4 (vòng 2 hàng 46; vòng 3 hàng 27) | trạng thái cây trước câu hỏi |
| `bplus-insert-lamport-slide.svg` (vẽ lại `bplus-insert-lamport.svg` thành ba khung) | `s03-12` | chuỗi trạng thái | (1) lá tạm 4 khóa; (2) cha tạm 5 con, vạch chia sau con thứ 3, năm con trỏ đánh số, Gold khoanh tròn, nhãn "5 con: 3 và 2" (5 âm tiết); (3) sau tách, gốc [Gold | Mozart] (vòng 1 hàng 55; vòng 2 hàng 46, 85) | các bước tách và chia con trỏ |
| `static-hash-id-slide.svg` (vẽ lại `static-hash-id.svg`) | `s04-01` | cấu trúc | tám thùng 0–7; thùng 5 [15151, 33456] nối thùng tràn [58583, 98345]; thùng 4 rỗng rõ (vòng 2 hàng 61); hai đường tìm "22222: 1 khối", "98345: 2 khối"; thùng không đi qua làm mờ; nhãn hàm băm "tổng chữ số mod 8" (hàng 61) | nội dung từng thùng, hàm băm, kết quả hai lần tìm |
| `extendable-hash-step1-slide.svg` (vẽ lại, hai khung) | `s04-03` | trạng thái trước và sau | "trước Mozart" ($g=0$, một thùng "chứa 2") và "sau Mozart" ($g=1$); mã bốn bit dưới bản ghi; nhãn "băm theo khoa"; nhãn $g$ `term-c`, $g_j$ `term-d` (vòng 1 hàng 64, vòng 2 hàng 65) | bảng mã năm khoa (bỏ khỏi mặt trang), trạng thái sau ba lần chèn |
| `extendable-hash-insert-flow-slide.svg` (mới) | `s04-05` | quá trình theo quyết định | "tra bảng" → "còn chỗ?" → "chèn"; "thùng và $v$ trùng mã" → "thùng tràn"; "độ sâu bằng nhau?" → "1 mục: nhân đôi"; "tách: thêm thùng"; mũi tên đậm "thử lại" về "tra bảng" (vòng 1 hàng 68, 77; vòng 2 hàng 54, 55, 58; vòng 3 hàng 51, 52) | thứ tự và điều kiện của Thuật toán 12.28; trường hợp Brandt |
| `extendable-hash-einstein-slide.svg` (mới, vòng 2 hàng 59) | `s04-06` | chuỗi trạng thái | ba khung chèn Einstein: "trước" ($g=1$); "sau nhân đôi" ($g=2$, mục 10, 11 cùng trỏ [Srinivasan, Wu]); "sau tách, thử lại" (10 → [Wu, Einstein], 11 → [Srinivasan]); không màu | nội dung thùng sau Einstein (bỏ khỏi ô "Kết quả") |
| `extendable-hash-step3-slide.svg` (khung 3) | `s04-07` | trạng thái | $g=3$; tám mục đặt ngang thùng; [Mozart] với 4 mũi tên; Katz chờ ngoài bảng; nhãn "chứa 2"; ô trống trong thùng còn chỗ; không tô đường giải (hàng 72) | trạng thái sau khi chèn Gold |
| `extendable-hash-step4-slide.svg` (khung 4) | `s04-08` | trạng thái sau thao tác | thùng tiền tố 11 tách: 110 → [El Said], 111 → [Srinivasan, Katz], hai thùng mới viền đậm; đường tra Mozart qua mục 001; vùng "bộ nhớ", "đĩa" (vòng 2 hàng 68) | kết quả chèn Katz |
| `posting-merge-slide.svg` (vẽ lại `posting-merge.svg`) | `s05-07` | quá trình | ba khung: $L(\text{data})$ [1, 2], $L(\text{clean})$ [1, 3], con trỏ "i", "j"; nhãn "bằng: xuất, tiến cả hai", "2 < 3: tiến i", "bên kia đã tới 3", "hết: dừng", mỗi nhãn ≤ 5 âm tiết (vòng 1 hàng 88, vòng 2 hàng 85) | vết data AND clean, kết quả {1}, 2 phép so |
| `structure-choice-slide.svg` (mới, thay `structure-costs-slide.svg`) | `s06-03` | quyết định | gốc "loại truy vấn"; năm nhánh: "một khóa: B+-Tree, băm", "khoảng: B+-Tree", bitmap, chỉ mục đảo, "khớp nhiều, rải rác" (nhánh quét, vòng 3 hàng 99); nhãn giả thiết ≤ 5 âm tiết: "bảng trong bộ nhớ", "không tràn", "danh sách tăng", "đọc liên tiếp" (vòng 1 hàng 100, vòng 2 hàng 94) | câu trả lời "cấu trúc nào, với giả thiết nào" |
| `throughput-bars-slide.svg` (mới) | `s06-03b` | so sánh | ba thanh "quét", "cây, đệm rỗng", "giữ ba mức" với 4 400, 2 050, 820 ms; vạch "1 giây", phần vượt gạch chéo; đường tìm năm đối tượng, khung "bộ nhớ" quanh ba mức trên, ngoặc "4 mức" (gốc tới lá), "5 khối", "2 khối", nhãn nhóm "thời gian đọc đĩa" (vòng 1 hàng 102; vòng 2 hàng 12, 91; vòng 3 hàng 100, 102) | thời gian 100 truy vấn của ba cách |
| `recit-bplus-a-slide.svg` (mới) | `s07-02` | trạng thái | cây sau mười khóa: gốc [19]; [5 | 11] → [2, 3], [5, 7], [11, 17]; [29] → [19, 23], [29, 31]; nhãn "chép 29", "chuyển 19"; khung trước: gốc tạm, nhãn "5 con, tối đa 4", "3 trái, 2 phải"; 29 nét đứt, 19 nét liền (vòng 1 hàng 112, vòng 2 hàng 116, vòng 3 hàng 123) | cây kết quả câu (a) |
| `recit-bplus-d-slide.svg` (mới) | `s07-03` | trạng thái | cây sau 9, 10, 8: [5 | 9 | 11] → [2, 3], [5, 7, 8], [9, 10], [11, 17]; đường tìm 8 qua mốc 9, nhãn khoảng $[5,9)$, $[9,11)$ ở hai nhánh kề mốc 9 (vòng 1 hàng 114, vòng 2 hàng 117, vòng 3 hàng 125) | trạng thái lá sau tách ở (c), cây câu (d) |
| `recit-hash-29-slide.svg` (mới) | `s07-05b` | trạng thái trước và sau | "trước 29" và "sau 29", 31 nét đứt "chèn tiếp 31"; tám mục 000–111, năm thùng A–E với $g_j$; tiền tố chung khoanh, "2 bit tự do", "1 bit tự do", số 4 và 2 cạnh nhóm đường nối (vòng 1 hàng 117, vòng 2 hàng 121, vòng 3 hàng 130) | cấu trúc cuối của Bài tập 12.11 |
| `kofq-heap-slide.svg` (vẽ lại `kofq-heap.svg`, ba lượt) | `s07-09b` | vết | ba lượt đống (1, d) (1, c) (2, b) → (2, d) (2, b) (3, c) → (3, c) (3, b), xuất 1, 2, 3 với $k=2$; dấu lấy ra, đẩy vào; "đếm 2, đẩy 2", "đếm 2, đẩy 1", "đếm 2, đẩy 0"; "d hết"; "đống rỗng" (vòng 1 hàng 125, vòng 2 hàng 132, vòng 3 hàng 143, 145) | vết Ví dụ 12.24 |

Hình của ghi chú không dùng trên deck: `chapter-structure.svg`, `dense-sparse-index.svg`, `bplus-nonexample.svg`, `extendable-hash-final.svg`, `bitmap-ops.svg` (13 hàng, quá 7 phần tử), `structure-costs.svg`. SVG của bài cũ: mục 15.

Vòng 3 đổi thêm hình ở `s02-07`, `s03-01`, `s03-03`, `s03-06`, `s03-10`, `s03-11`, `s03-12`, `s04-01`, `s04-03`, `s04-05`, `s04-06`, `s04-08`, `s05-07` (hàng 17, 27, 28, 30, 32, 46, 47, 51, 52, 56, 57, 60, 61, 65, 66, 72); mô tả đủ nằm ở mục "Hình" của từng trang trong mục 6, là bản dựng chuẩn khi bảng này tóm tắt ngắn hơn.

Mạch có hình (NT29, `STRANDFIG`): mạch 2 (`s02-03`, `s02-04`, `s02-07`), 3 (7 trang), 4 (6 trang, thêm `s04-06`), 5 (`s05-07`), 6 (`s06-03`, `s06-03b`), 7 (4 trang). Mạch 5 chỉ một trang có hình: các trang bitmap dùng bảng bit, mỗi bit một ô (NT30 cho cấu trúc). Mạch 1 không hình (khung NT11, tác giả miễn ba tiêu chí, mục 0 quyết định 12).

Trang có hình trên mức nhắm 20 (G36, sửa một phần): 18 trong 23 trang có hình ở 23–30 (trung vị 27); chữ còn lại là định nghĩa, câu hỏi hay nhãn bước mà hình không chở được. Phép che chữ của NT30 đã chạy trên mỗi trang: chữ trùng hình đã xóa (`s03-01`, `s03-12`, `s04-03`, `s06-03`).

## 6. Từng trang

Mỗi mục: chức năng và bước của câu hỏi mạch (NT29); mục tiêu phục vụ (NT34); loại nội dung (NT30); hình và chữ hình đã chở; công thức trung tâm (NT31, NT32); mặt trang dự kiến; số đếm dự kiến (NT17); nguồn; ghi chú diễn giả (ý chính); quyết định. Deck dựng mới; quyết định ghi theo vòng sửa thứ nhất: `thêm` (trang của bản đầu giữ nguyên ý), `sửa`, `tách` hay `gộp` (trang đổi trong vòng sửa), kèm lý do và mã cổng hay hàng phân loại. Mục tiêu đánh số như ghi chú: 1 chi phí quét và tìm nhị phân; 2 B+-Tree; 3 băm; 4 bitmap và danh sách đảo; 5 chọn cấu trúc.

### Mạch 1 — Mở đầu (`<section>` ngoài thứ nhất, `#/1`)

Khung NT11 giữ nguyên (tác giả và điều phối viên, 2026-12-20): bác các đề xuất Codex đổi khung mạch mở đầu (hàng 8, 9, 10, 13 của bảng phân loại); tác giả miễn cho mạch mở đầu ba tiêu chí "Hiểu trực quan thuật toán", "Trực quan hóa" (2026-12-20) và "Từ lý thuyết đến thuật toán" (2026-12-20, nhật ký yêu cầu hàng 48) trong điều kiện dừng của vòng Codex, vì khung NT11 không chứa thuật toán. Các sửa nhỏ đã nhận: vòng 1 hàng 3, 4, 6, 12, 16; cổng G28, G39; vòng 2 hàng 1, 5–8.

#### `lec12-s01-01` — Bìa

- **Chức năng:** nêu tên bài và luận điểm (NT11). Mục tiêu: tất cả. Loại: tổng quan.
- **Mặt trang:** `h1` "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ"; phụ đề "Bài 12"; luận điểm một dòng (vòng 2 hàng 8): "Chỉ mục cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng." (16 âm tiết ≤ 22, chỉ dùng từ đã có: chỉ mục (Định nghĩa 01.8), khối, bản ghi, bảng); dòng học phần và học kỳ; đơn vị theo khung. Không dòng nguồn (không dùng MMDS).
- **Số đếm:** bìa, không tính trung vị.
- **Ghi chú diễn giả:** Mỗi lần đọc một khối ở chỗ mới trên đĩa từ tốn khoảng 4,1 ms; bài dựng bốn cấu trúc (B+-Tree, chỉ mục băm, Bitmap Index, chỉ mục đảo), mỗi cấu trúc rẻ hơn quét cho một loại điều kiện và chỉ khi giả thiết riêng của nó đúng. Nguồn: ghi chú §Mở đầu.
- **Quyết định:** sửa — NT11, vòng 2 hàng 8.

#### `lec12-s01-02` — Tiên quyết và quy ước

- **Chức năng:** nhắc ba kết quả bài trước mà mạch 2–4 dùng ngay; ký hiệu kích thước tệp và cỡ của `takes`, nguồn của 44 ms ở `s01-05` (hàng 3). Mục tiêu: 1, 3. Loại: bảng.
- **Mặt trang:** bảng `Kiến thức | Nhắc lại` (mỗi ô ≤ 6 chữ, `CELL6`; "(Bài 01)" bỏ khỏi ô, nguồn ở ghi chú diễn giả, vòng 2 hàng 5):
  - "Khối" | "truyền $t_T$, định vị $t_S$" (giá trị và đơn vị ở dòng hiển thị dưới bảng);
  - "Hàm băm" | "khóa $v$ vào thùng $h(v)$" ($n_B$ định nghĩa ở `s04-01`, hàng 4);
  - "Nhị phân (dãy đã xếp)" | "so giữa, bỏ nửa" (điều kiện ở ô trái, thao tác ở ô phải; vòng 3 hàng 6);
  - "$s$ phần tử" | "tối đa $\lfloor\log_2 s\rfloor+1$ lần so" (giữ "tối đa", NT2);
  - dưới bảng (Định nghĩa 12.2; vòng 3 hàng 5): "**Ký hiệu:** $n_r$ bản ghi, $f_r$ bản ghi một khối, $b_r$ khối." (12) và một khối hiển thị `aligned` (không đếm): $t_T=0{,}1\ \text{ms},\quad t_S=4\ \text{ms}$; $\texttt{takes}:\ \underbrace{10\,000}_{n_r}/\underbrace{25}_{f_r}=\underbrace{400}_{b_r}$ (ký hiệu dưới ngoặc, NT26 không áp). Công thức $b_r=\lceil n_r/f_r\rceil$ cần điều kiện các khối đầy, nên ở ghi chú diễn giả.
  - Bố cục ba vùng (vòng 3 hàng 9, chỉ dựng): bảng nhắc lại; chi phí một thao tác ($t_T$, $t_S$); bảng đăng ký học.
- **Số đếm:** 4 (tiêu đề cột) + 4 + 5 + 9 + 6 (chữ trong bảng) + 12 = 40 ≤ 40.
- **Nguồn:** ghi chú §Kiến thức tiên quyết; Định nghĩa 12.2; Tình huống 12.1.
- **Ghi chú diễn giả:** khối, $t_T$, $t_S$ và hàm băm là kết quả của Bài 01; quan hệ, bản ghi, thuộc tính, khóa (Định nghĩa 12.1–12.2); $n_r$, $f_r$, $b_r$ là số bản ghi, số bản ghi mỗi khối, số khối của quan hệ $r$; khi các khối đầy, $b_r=\lceil n_r/f_r\rceil$ (Định nghĩa 12.2); bảng đăng ký học có $\lceil10\,000/25\rceil=400$ khối; đĩa từ, khối 4 KB (Định nghĩa 01.4, Nhận xét 01.6); băm đều $N_k$ khóa vào $n_B$ thùng cho tải kỳ vọng $N_k/n_B$ (CTDL); tìm nhị phân chỉ đúng trên dãy đã xếp; đống nhị phân (Thuật toán 10.14), phép toán trên từ máy (Định nghĩa 08.3), bất biến vòng lặp (Mệnh đề 05.19) được nhắc tại trang dùng chúng. Câu hỏi ôn nhanh của ghi chú: $\lfloor\log_2 400\rfloor+1=9$.
- **Quyết định:** sửa — NT11; vòng 2 hàng 5, 6; vòng 3 hàng 5, 6, 9 (bố cục).

#### `lec12-s01-03` — Mục tiêu học tập

- **Chức năng:** năm mục tiêu của ghi chú, mỗi dòng ≤ 12 âm tiết (NT11, E11). Giữ cách hiểu của NT11 ("đủ động từ" của ghi chú); câu chữ theo G28 và hàng 6. Mục tiêu: tất cả. Loại: danh sách đánh số.
- **Mặt trang:**
  1. "Tính thời gian quét, tìm nhị phân theo lần truyền, định vị" (12)
  2. "Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao" (12)
  3. "Tra cứu, chèn trên băm tĩnh, mở rộng; chứng minh bất biến" (12)
  4. "Truy vấn bằng phép bitmap, trộn danh sách đảo; tính chi phí" (12; động từ "trộn" của ghi chú, vòng 2 hàng 7)
  5. "Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng" (12)
- **Số đếm:** 12 × 5 = 60 ≤ 60 (trần trang mục tiêu; mỗi dòng ≤ 12, OBJ12).
- **Ghi chú diễn giả:** điều kiện và cách làm của từng mục tiêu: (1) tách số lần truyền khối và số lần định vị; (2) đếm nút đọc của truy vấn điểm, truy vấn khoảng và phép chèn; (3) bất biến của bảng địa chỉ thùng; (4) truy vấn nhiều điều kiện, truy vấn từ khóa; (5) giả thiết làm lựa chọn hỏng.
- **Quyết định:** sửa — NT11, NT34 (bảng mục 7); vòng 2 hàng 7 (chỉ mục tiêu 4).

#### `lec12-s01-04` — Nội dung

- **Mặt trang:** `ol` có liên kết: 1. Mở đầu (`#/1`); 2. Mô hình chi phí I/O và phép chọn (`#/2`); 3. Chỉ mục có thứ tự và B+-Tree (`#/3`); 4. Chỉ mục băm (`#/4`); 5. Bitmap Index và chỉ mục đảo (`#/5`); 6. Tổng kết (`#/6`); 7. Bài tập trên lớp (`#/7`). "**Đọc trước:** Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7, §14.1–14.3, §14.5, §14.9, §24.5."
- **Mục tiêu:** tất cả. **Loại:** danh sách. **Số đếm:** 31 + 14 = 45 ≤ 60.
- **Ghi chú diễn giả:** thứ tự mạch đi từ mô hình chi phí tới ba họ cấu trúc, rồi so chúng ở "Tổng kết"; ít nhất $k$ trong $q$ từ khóa (§4.3) làm ở bài tập trên lớp.
- **Quyết định:** thêm — NT11; tên mục trùng tên trang tiêu đề mạch. Không thêm cột câu hỏi hay hình (hàng 8 bị bác).

#### `lec12-s01-05` — Vấn đề trung tâm

- **Chức năng:** câu hỏi trung tâm của ghi chú, một hộp (NT11, NT-DSFA-5); giới hạn tài nguyên có số và mốc so sánh trên mặt trang (vòng 1 hàng 12; vòng 2 hàng 1). Mục tiêu: 5. Loại: hộp câu hỏi.
- **Mặt trang:** `div.box` gồm ba `<p>`:
  - "**Câu hỏi:** bảng đăng ký học `takes` 400 khối liền nhau, mỗi giây 100 lượt tìm theo khóa chính; quét cả bảng:" (22; 20 sau nhãn, LINE20; mục 14 điểm 3, A1)
  - hiển thị $100\cdot44=4\,400\ \text{ms}>1\,000\ \text{ms}$ (không đếm; mốc một giây của Tình huống 12.1)
  - "Cấu trúc nào chỉ đọc vài khối?" (7; A1)
  Dữ liệu: bảng 400 khối liền nhau; đầu ra: các bản ghi thỏa điều kiện; giới hạn: một giây đĩa cho 100 truy vấn. Hộp hai câu, một câu hỏi (NT11). Tên "bảng đăng ký học" có trên mặt trang (G39); 44 ms là số đặt vấn đề, `s02-03` tách nó thành 40 + 4 (vòng 3 hàng 3). Bố cục ba vùng: câu dữ kiện, dòng hiển thị, câu hỏi; 4 400 và 1 000 cùng cỡ chữ (vòng 3 hàng 10, chỉ dựng).
- **Số đếm:** 22 + 7 = 29 ≤ 40 (≤ 30, giữ trong nhóm trung vị).
- **Ghi chú diễn giả (trả lời theo mạch):** 400 khối liền nhau nên một lượt quét là một lần định vị và 400 lần truyền, $4+40=44$ ms; mạch 2 tính quét 44 ms, tìm nhị phân tối đa 36,9 ms; mạch 3 B+-Tree đọc $h_i+1$ khối, 20,5 ms; mạch 4 băm đọc 1 khối khi không tràn; mạch 5 bitmap biến nhiều điều kiện thành phép toán bit, chỉ mục đảo trộn danh sách; mạch 6 nêu giả thiết của từng cấu trúc. Bảng đăng ký học có $10\,000$ bản ghi, 25 bản ghi mỗi khối; giờ cao điểm 100 truy vấn mỗi giây, mỗi truy vấn tìm vài bản ghi; một giây cho 100 truy vấn là trung bình 10 ms thời gian đĩa cho mỗi truy vấn, không phải độ trễ của từng truy vấn (vòng 3 hàng 4).
- **Quyết định:** sửa — NT11, NT-DSFA-5, NT-DSFA-1; vòng 2 hàng 1; vòng 3 hàng 3, 4, 10 (storyboard, ghi chú diễn giả, dựng). "Tra theo khóa chính" trong hộp: điều phối viên nhận A1 (mục 14 điểm 3). Trang tình huống dữ liệu lớn `s02-01` cũ đã gộp vào đây. Không hình, không đổi thứ tự (vòng 1 hàng 10, 13 bị bác; vòng 2 hàng 2, 4 bị bác).

### Mạch 2 — Mô hình chi phí I/O và phép chọn (`#/2`, `lec-12-topic-02` … `-04`)

Câu hỏi của mạch: tìm một bản ghi theo mã trên tệp xếp theo mã tốn bao nhiêu ms khi quét và khi tìm nhị phân? Câu hỏi có trên `s02-03` (NT13, G17). Ví dụ của mạch: tìm mã 76766 trên bốn khối của bảng giảng viên (Ví dụ 12.4), trải trên `s02-04` (dữ kiện trong hình, câu hỏi) và `s02-05` (vết và thời gian). Tình huống mở mạch nằm ở `s01-05`, ký hiệu $n_r$, $f_r$, $b_r$ ở `s01-02`. Không thêm trang "giữ khối nào" (hàng 26 bị bác).

#### `lec12-s02-00` — 2. Mô hình chi phí I/O và phép chọn (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." + "Mô hình chi phí I/O và phép chọn"; dòng dẫn: "Thời gian đọc dữ liệu trên đĩa tính từ số khối truyền và số lần định vị." (16 ≤ 25); từ khóa: "bảng giảng viên · lần truyền khối · lần định vị · quét tuyến tính · tìm nhị phân".
- **Ghi chú diễn giả (40–100):** kế thừa $t_T$, $t_S$ của Bài 01; mạch đếm hai đại lượng đó cho quét và tìm nhị phân trên tệp xếp theo mã; trao cho mạch 3 con số 9 lần định vị của tìm nhị phân trên bảng đăng ký học.
- **Quyết định:** thêm — NT12.

#### `lec12-s02-03` — Một lần định vị tốn bằng 40 lần truyền

- **Chức năng:** câu hỏi của mạch (NT13); công thức trung tâm của mạch; vì sao liền nhau và rải rác khác nhau. Mục tiêu: 1. Loại: so sánh, hình.
- **Tiêu đề:** câu khẳng định 9 âm tiết (NT16, tác giả E1 = B; G17, hàng 18); tiêu đề chở cách đọc "Trực quan." của NT31 (đơn vị: một lần định vị bằng 40 lần truyền), nên trang không có dòng "Trực quan." riêng.
- **Hình:** `io-seq-random-slide.svg` (mục 5, vẽ lại theo vòng 1 hàng 19, vòng 2 hàng 28): hai hàng vị trí khối "liền nhau" (nhãn "1 lần định vị") và "rải rác" (nhãn "400 lần định vị") với mũi tên định vị, hai thanh thời gian cùng tỉ lệ, khung phóng "44 = 40 + 4" (cùng thứ tự truyền rồi định vị với công thức); chở câu so sánh 44 ms với 1 640 ms. Ghi chú diễn giả quy đổi một lần định vị bằng 40 lần truyền (vòng 3 hàng 21).
- **Mặt trang:**
  - "**Câu hỏi:** tìm một mã, quét hay tìm nhị phân nhanh hơn?" (12)
  - "Thời gian đọc $b$ khối với $S$ lần định vị:" (10) và hiển thị $\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$
  - `formula-legend` "(1) truyền khối · (2) định vị" (6)
  - dòng thay số hiển thị (không đếm): $400\cdot\tA{0{,}1}+1\cdot\tB{4}=44\ \text{ms}$ và $400\cdot\tA{0{,}1}+400\cdot\tB{4}=1\,640\ \text{ms}$, cùng màu với hai phần của mỗi thanh.
- **Số đếm:** 12 + 10 + 6 = 28 ≤ 30 (trang có hình; trên mức nhắm 20, mục 10).
- **Nguồn:** Định nghĩa 12.3, Ví dụ 12.3, Hình io-seq-random.
- **Ghi chú diễn giả:** $t_S$ gồm thời gian dịch đầu đọc và độ trễ quay, nên $S$ đếm mọi lần nhảy tới vị trí mới; mô hình bỏ thời gian bộ xử lý; 400 khối liền nhau một lần định vị, rải rác 400 lần, chậm khoảng 37 lần; bộ đệm (Nhận xét 12.4) giữ khối đã đọc, mọi phép đếm giả sử bộ đệm rỗng.
- **Quyết định:** thêm — NT31 (công thức trung tâm, chú giải đầy đủ, mục 4), NT30 (so sánh bằng hình), NT13.

#### `lec12-s02-04` — Ví dụ: tìm mã 76766, câu hỏi

- **Chức năng:** định nghĩa phép chọn (vòng 1 hàng 20; vòng 2 hàng 18); dữ kiện và câu hỏi dự đoán (NT33), bước đầu của ví dụ của mạch. Mục tiêu: 1. Loại: quá trình, hình.
- **Hình:** `instructor-blocks-search-slide.svg`; nhãn "bảng giảng viên, 4 khối", "xếp theo mã", "Tìm ID = 76766" (vòng 1 hàng 16, 21); bản ghi 76766 viền đậm (vòng 2 hàng 11); hai đường đọc, đường tìm nhị phân đánh số vòng 1–3, giữa hai mũi tên định vị một nhãn "so sánh" (vòng 2 hàng 14, chỉ khi hình còn ≤ 7 phần tử có nhãn); không ghi thời gian (NT33).
- **Mặt trang:** "Phép chọn (selection) lấy mọi bản ghi thỏa điều kiện; `ID` = 76766." (12); "**Câu hỏi:** cách nào đọc xong trước?" (7) và `ol` phương án trần (hàng 21): (1) "tìm nhị phân" (3); (2) "quét tuyến tính (linear scan)" (5); (3) "như nhau" (2).
- **Phương án và hiểu nhầm (vòng 2 hàng 29):** (1) chỉ đếm số khối (3 so với 4), bỏ qua lần định vị; (2) đúng; (3) không phân biệt lần định vị với lần truyền; ngay cả khi coi hai đơn giá bằng nhau, quét tốn $1+4=5$ đơn vị, tìm nhị phân $3+3=6$, nên không như nhau.
- **Số đếm:** 12 + 7 + 3 + 5 + 2 = 29 ≤ 30.
- **Nguồn:** Ví dụ 12.1, 12.2, 12.4; §1 (đoạn nêu phép chọn, trước Ví dụ 12.4).
- **Tổ chức (chỉ ở storyboard, NT33, VP5):** sinh viên chọn một phương án trong khoảng một phút rồi mới chuyển trang.
- **Ghi chú diễn giả:** bảng giảng viên có 12 bản ghi (mã, tên, khoa, lương), $f_r=3$, $b_r=4$; tên, khoa, lương dùng lại ở mạch 3, 4, 5; đếm số lần định vị trên mỗi đường của hình: đường quét một mũi tên định vị, đường tìm nhị phân ba mũi tên; công thức của trang trước cho thời gian.
- **Quyết định:** sửa — NT33; vòng 2 hàng 11, 14, 18, 29. Bảng mã theo khối của `s02-02` cũ trùng nội dung hình, nên bỏ trang đó (NT30) và chuyển dòng ký hiệu lên `s01-02`.

#### `lec12-s02-05` — Ví dụ: tìm mã 76766, lời giải

- **Chức năng:** vết tìm nhị phân và thời gian hai cách; giả thiết của mô hình cho ba khối kề nhau (vòng 1 hàng 22; vòng 2 hàng 13); trả lời câu hỏi của mạch trên bốn khối. Mục tiêu: 1. Loại: quá trình, bảng vết.
- **Mặt trang:**
  - "**Lời giải:** quét xong trước; mô hình tính một lần định vị cho mỗi vòng tìm nhị phân." (18; vòng 2 hàng 13, khớp đề xuất NT3 về Ví dụ 12.4 ở mục 14; nếu tác giả chọn cách nêu khác, sửa theo)
  - bảng `Vòng | Khối còn xét | Đọc khối | Mã trong khối | So sánh` (bỏ $lo$, $hi$, $mid$, G33): 1 | 1 2 3 4 | 2 | 22222, 32343, 33456 | $76766>33456\Rightarrow\{3,4\}$; 2 | 1 2 3 4 | 3 | 45565, 58583, 76543 | $76766>76543\Rightarrow\{4\}$; 3 | 1 2 3 4 | 4 | 76766, 83821, 98345 | $76766=76766$ (11; ô "So sánh" là công thức, nêu cả phần khối giữ lại, vòng 3 hàng 11; tên cột giữ nguyên). Cột "Khối còn xét" ghi 1 2 3 4 ở vị trí cố định mọi hàng: khối vừa loại gạch mảnh, khối loại từ trước làm mờ, khối đọc viền đậm (vòng 2 hàng 15, vòng 3 hàng 11; số trong ô không đếm)
  - một khối hiển thị `aligned` (vòng 1 hàng 24, 25; G38; vòng 2 hàng 23: truyền rồi định vị), số hạng cùng thứ tự và cùng màu với `s02-03`: $\tA{b\,t_T}+\tB{S\,t_S}$; $b=4,\ S=1:\ \tA{0{,}4}+\tB{4}=4{,}4\ \text{ms}$; $b=3,\ S=3:\ \tA{0{,}3}+\tB{12}=12{,}3\ \text{ms}$; $12{,}3-4{,}4=\tB{8}-\tA{0{,}1}=7{,}9\ \text{ms}$.
- **Màu (NT32):** công thức và ba dòng thay số trong cùng khối hiển thị (hai biểu diễn).
- **Số đếm:** 18 + 11 = 29 ≤ 30.
- **Nguồn:** Ví dụ 12.4, Thuật toán 12.5, 12.6.
- **Ghi chú diễn giả:** mỗi vòng đọc khối giữa $\lfloor(lo+hi)/2\rfloor$ của đoạn khối còn xét, so $v$ với khóa nhỏ nhất và lớn nhất của khối; bất biến: nếu mã tồn tại, nó vẫn nằm trong phần được giữ lại (A2); quét dừng sau khối 4 vì `ID` là khóa; ba khối 2, 3, 4 kề nhau nhưng mỗi vòng xen một phép so sánh trong bộ nhớ, nên mô hình tính mỗi vòng một lần đọc ngẫu nhiên; tìm nhị phân bớt 1 lần truyền nhưng thêm 2 lần định vị, chậm gần gấp ba; quy đổi theo lần truyền: bớt 1 lần truyền, thêm $2\cdot40=80$ lần truyền, $1<2\cdot40$ (vòng 3 hàng 21); khối được giữ khi mã nằm giữa khóa nhỏ nhất và lớn nhất của nó, loại nửa trái khi mã lớn hơn khóa lớn nhất (vòng 3 hàng 12).
- **Quyết định:** sửa — NT23 (mỗi vòng một hàng, công thức rồi số); vòng 2 hàng 13, 15, 23; vòng 3 hàng 11, 12 (ghi chú diễn giả), 21, 25 (dựng: khối cùng vị trí và cùng hình dạng đường đọc qua `s02-04` … `s02-06`). Câu bất biến trên mặt trang: bác (mục 14 điểm 4, A2); câu ở ghi chú diễn giả.

#### `lec12-s02-06` — Chi phí: quét và tìm nhị phân trên khối

- **Chức năng:** tổng quát hóa ví dụ thành Mệnh đề 12.7 (trường hợp xấu nhất, tra khóa chính), thay số cho `takes`, chỉ ra sự đảo chiều 4 khối / 400 khối (vòng 1 hàng 28; vòng 2 hàng 22; vòng 3 hàng 15, 18, 20). Mục tiêu: 1. Loại: bảng chi phí (NT-DSFA-3).
- **Công thức trung tâm:** dạng (d); mục 4.
- **Mặt trang (theo thứ tự: mô hình, trực quan kèm dãy, bảng, kết quả; vòng 3 hàng 18):**
  - "**Mô hình:** trường hợp xấu nhất; $b_r$ khối liền nhau, xếp theo khóa chính." (14; vòng 3 hàng 15, giữ "trường hợp", NT17 không nén câu)
  - "**Trực quan.** Mỗi vòng giữ nhiều nhất một nửa:" (9) và hiển thị dãy $400\to200\to100\to50\to25\to12\to6\to3\to\boxed{1}$ với số vòng 1–9 viết dưới từng số bằng `\underset` (vòng 2 hàng 20; vòng 3 hàng 18)
  - bảng `Bước | Số lần | Mỗi lần | Đóng góp` (tiêu đề cột "Chi phí mỗi lần" thành "Mỗi lần", vòng 3 hàng 18): "quét: định vị" | 1 | $\tB{t_S}$ | $\tB{t_S}$; "quét: truyền" | $b_r$ | $\tA{t_T}$ | $b_r\,\tA{t_T}$; "nhị phân: đọc khối giữa" | $\le\lfloor\log_2 b_r\rfloor+1$ (G4) | $\tA{t_T}+\tB{t_S}$ | $\le(\lfloor\log_2 b_r\rfloor+1)(\tA{t_T}+\tB{t_S})$ (17)
  - một khối hiển thị `aligned` (không đếm, không chữ tiếng Việt trong KaTeX, NT26; truyền rồi định vị; hiệu lấy tìm nhị phân trừ quét ở cả hai dòng, vòng 3 hàng 20): $b_r=4:\ \boxed{4{,}4}\ \text{ms},\quad 12{,}3\ \text{ms},\quad \tB{8}-\tA{0{,}1}=+7{,}9$; $\texttt{takes},\ b_r=400:\ 400\cdot\tA{0{,}1}+\tB{4}=44\ \text{ms},\quad 9\cdot(\tA{0{,}1}+\tB{4})=\boxed{36{,}9}\ \text{ms},\quad \tB{32}-\tA{39{,}1}=-7{,}1$ (số nhỏ hơn đóng khung). Nếu thiếu chỗ khi dựng, bỏ dòng $b_r=4$ trước (đã có ở `s02-05`, vòng 3 hàng 25).
- **Màu (NT32):** $t_S$, $t_T$ trong ô bảng tô cùng màu với dòng thay số (G14).
- **Số đếm:** 14 + 9 + 17 = 40 ≤ 40 (trang chữ; DISP3: hai khối hiển thị).
- **Nguồn:** Mệnh đề 12.7, Ví dụ 12.5.
- **Ghi chú diễn giả:** tra theo khóa chính, bộ đệm rỗng; $\lfloor\log_2 400\rfloor+1=\lceil\log_2 401\rceil=9$ vì $256<401\le512$; sau mỗi vòng còn nhiều nhất $\lfloor s/2\rfloor$ khối, vòng 9 vẫn phải đọc khối cuối cùng; $36{,}9-44=-7{,}1$: 400 khối thì tìm nhị phân thêm 32 ms định vị, bớt $39{,}1$ ms truyền; quy đổi theo lần truyền: bớt 391 lần truyền, thêm $8\cdot40=320$, $391>8\cdot40$ (vòng 3 hàng 21); 4 khối thì thêm 8 ms định vị, bớt 0,1 ms truyền; tính đúng của tìm nhị phân theo bất biến đoạn khối còn xét (khởi tạo, duy trì, kết thúc).
- **Quyết định:** sửa — NT-DSFA-3, NT31; một dạng log trên mọi trang (G34); vòng 2 hàng 20, 22, 23, 24; vòng 3 hàng 15, 18, 20, 21, 25. Câu trực quan của hàng 18 viết "Mỗi vòng giữ nhiều nhất một nửa:" (9) thay cho "… nửa số khối:" (10), vì "khóa chính" của hàng 15 cần một chữ và trang ở trần 40; dãy số ngay sau câu chỉ rõ nửa của số khối.

#### `lec12-s02-07` — Hai giới hạn của tìm nhị phân trên khối

- **Chức năng:** giới hạn tạo nhu cầu của mạch 3 (NT13). Mục tiêu: 1. Loại: danh sách, hình.
- **Hình:** `overflow-binary-search-slide.svg` (mới, vòng 1 hàng 31, 32; vòng 2 hàng 16; vòng 3 hàng 17): bốn khối với tên bốn khối gộp một nhãn (Mozart, Einstein, Katz, Crick: bản ghi 3, 4, 7, 10, không theo thứ tự tên); ngoặc "4 khối đang xét" quanh khối 1–4, khối tràn cuối tệp nằm ngoài ngoặc, chứa 32222 "vẫn tồn tại"; khối 2 phóng to đủ ba mã 22222, 32343, 33456, nhãn "khối 2 đầy", 32222 nét đứt "lẽ ra ở đây", đường chèn 32222 nét đứt từ khối 2 sang khối tràn; đường tìm 32222 dừng ở khối 2 "không có". Khoảng 7 phần tử có nhãn (NT25).
- **Mặt trang:**
  - câu dẫn: "Trên `takes`, 100 truy vấn mỗi giây, tìm nhị phân tối đa:" (12; vòng 3 hàng 22) và hiển thị $100\cdot36{,}9=3\,690\ \text{ms}>1\,000\ \text{ms}$ (vòng 2 hàng 26, cùng mốc với `s01-05`)
  - `ul`: "Tệp không xếp theo tên: không loại được nửa tệp." (10; vòng 2 hàng 25); "Khối tràn (overflow block) phá thứ tự." (7; G37)
- **Số đếm:** 12 + 10 + 7 = 29 ≤ 30.
- **Nguồn:** Ví dụ 12.5, Nhận xét 12.8.
- **Ghi chú diễn giả:** 3 690 ms là trường hợp xấu nhất và vẫn vượt một giây; tìm theo tên trên tệp xếp theo mã không biết bỏ nửa nào, nên phải đọc mọi khối; bản ghi (32222, Verdi, Music, 48 000) thuộc khoảng mã của khối 2 nhưng khối 2 đầy, nên vào khối tràn cuối tệp; tìm 32222 đọc khối 2 rồi báo không có dù bản ghi tồn tại; tệp chỉ xếp theo một thuộc tính; hỏi miệng: Crick ở khối 4 nhưng đứng trước Einstein (khối 2) theo chữ cái, nên tìm theo tên không biết bỏ nửa nào (vòng 3 hàng 26); nếu coi khối tràn là khối 5, tìm 32222 đọc khối 3, 1, 2 và vẫn báo không có; mạch 3 lưu riêng thông tin chỉ ra khối cần đọc.
- **Quyết định:** sửa — NT13; tiêu đề theo Nhận xét 12.8 (G30); vòng 2 hàng 16, 25, 26; vòng 3 hàng 17, 22, 26.

### Mạch 3 — Chỉ mục có thứ tự và B+-Tree (`#/3`, `lec-12-topic-05` … `-08`)

Câu hỏi của mạch: cấu trúc nào trên đĩa tìm một khóa hay một khoảng khóa bằng vài lần đọc, và giữ được điều đó khi chèn? Phân rã (NT13, hàng 35): (i) khối nào cần đọc; (ii) một khóa hay một khoảng khóa tốn bao nhiêu lần đọc; (iii) đường tìm còn ngắn khi bảng tăng. Câu hỏi có trên `s03-01`; câu trả lời ở dòng "Kết luận:" của `s03-13`. Ví dụ của mạch: B+-Tree theo tên giảng viên, $n=4$ (Ví dụ 12.8), chèn Adams rồi Lamport (Ví dụ 12.13, 12.14), trải trên `s03-03`, `s03-09`, `s03-11`, `s03-12`. Tìm Katz (Ví dụ 12.10) là đường đánh số trên hình `s03-03` và dòng thay số của `s03-07` (hàng 47, phương án không thêm trang); tìm từ El Said tới Kim (Ví dụ 12.11) là dòng thay số của `s03-08`. Chỉ mục thưa 4 khối (Ví dụ 12.6) là khung phóng trên hình `s03-01` (hàng 36, phương án không thêm trang). Thứ tự §2 giữ như ghi chú: cận chiều cao trước tìm kiếm (hàng 42 bị bác, NT2).

#### `lec12-s03-00` — 3. Chỉ mục có thứ tự và B+-Tree (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3." + "Chỉ mục có thứ tự và B+-Tree"; dòng dẫn (G24, hàng 34, 38; chỉ dùng từ đã có): "Một cây chỉ mục luôn cân bằng, kể cả khi chèn, tìm đúng lá bằng vài lần đọc rồi đọc tiếp lá kế cho một khoảng." (24 ≤ 25); từ khóa: "chỉ mục nhiều mức · B+-Tree · cận chiều cao · tìm khoảng · tách nút".
- **Ghi chú diễn giả:** kế thừa mô hình chi phí và con số 9 lần định vị; chỉ mục nhiều mức tĩnh thì đầy khi chèn, còn B+-Tree cho mỗi nút đầy từ một nửa và tách nút tràn; mạch chứng minh cận chiều cao, tính chi phí tra cứu và chèn; trao cho mạch 4 con số $h_i+1$ khối mỗi truy vấn điểm.
- **Quyết định:** thêm — NT12.

#### `lec12-s03-01` — Chỉ mục nhiều mức (multilevel index)

- **Chức năng (NT29):** câu hỏi của mạch (NT13, G17) kèm động cơ "khối chỉ mục tĩnh đầy khi chèn" (vòng 2 hàng 31); bước (i): một bảng nhỏ chỉ ra khối cần đọc; chồng nó thành nhiều mức. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Tiêu đề:** tên tiếng Anh ở lần đầu (VP2, G37); tiêu đề không tính số đếm.
- **Hình:** `multilevel-index-slide.svg` (mục 5): bốn tầng "1 khối", "100 khối", "10 000 khối" với nhãn "chỉ mục dày" (G12), "1 triệu bản ghi"; nhãn "100 mục mỗi khối"; đường tra cứu nhãn "đọc 3 khối"; nhãn cạnh mức 1 "nhị phân: 14 lần" (hàng 37); khung phóng chỉ mục thưa 4 khối của bảng giảng viên, nhãn "tệp xếp theo mã": (10101, 1), (22222, 2), (45565, 3), (76766, 4), quy tắc chọn mốc "mốc lớn nhất ≤ 58583" dẫn tới mục 45565, dải 45565–76766 tô nhạt, khối 3 với 58583 khoanh tròn (vòng 2 hàng 30; vòng 3 hàng 32); trong vùng chỉ mục, ngoặc "3 khối" bên đường ba mức và "14 lần" bên chỉ mục dày. Giữ ≤ 7 phần tử có nhãn mỗi khung: ưu tiên quy tắc chọn mốc, bỏ nhãn trùng. Hình chở câu "Ba mức đọc 3 khối; tìm nhị phân trên chỉ mục dày đọc 14 khối" và các mục (khóa đầu, khối), nên chúng không lên mặt trang (NT30).
- **Mặt trang:**
  - "**Câu hỏi:** khối chỉ mục đầy khi chèn; cấu trúc nào vẫn giữ đường tìm ngắn?" (16; vòng 3 hàng 34)
  - "**Định nghĩa.** Chỉ mục thưa (sparse index): một mục mỗi khối mức dưới." (13; "(khóa đầu, khối)" chuyển vào khung phóng của hình)
- **Số đếm:** 16 + 13 = 29 ≤ 30.
- **Nguồn:** Định nghĩa 12.9, 12.10, 12.12; Ví dụ 12.6, 12.7; ghi chú §2.1.
- **Ghi chú diễn giả:** mỗi mục của chỉ mục thưa là cặp (khóa đầu khối, số khối); chỉ mục dày (dense index) có một mục cho mỗi giá trị khóa tìm kiếm (Định nghĩa 12.10; vòng 3 hàng 33), ở đây khóa là mã nên mỗi bản ghi một mục; $10^6$ bản ghi, 100 mục mỗi khối: chỉ mục dày $10\,000$ khối, tìm nhị phân $\lceil\log_2 10\,001\rceil=14$ lần đọc, 57,4 ms; ba mức: 12,3 ms; 14 lần ở đây so với 9 lần trên `takes` vì chỉ mục có $10\,000$ khối. Chỉ mục thưa cần tệp xếp theo chính khóa của nó: chỉ mục thưa theo tên trên tệp xếp theo mã tìm Mozart qua (Katz, 3) và trả rỗng; vì vậy chỉ mục không phân cụm phải dày (Nhận xét 12.11). Chỉ mục nhiều mức là cấu trúc tĩnh: chèn nhiều thì khối chỉ mục đầy và cần khối tràn, như khối 2 ở trang trước.
- **Quyết định:** sửa — gộp chỉ mục thưa và nhiều mức vào một trang hình (quyết định 7, mục 0); vòng 2 hàng 30, 31; vòng 3 hàng 32, 33, 34.

#### `lec12-s03-02` — B+-Tree bậc $n$

- **Chức năng:** bước (iii): định nghĩa cấu trúc tự cân bằng, đủ giả thiết và lượng từ của Định nghĩa 12.13 (G5, hàng 39). Mục tiêu: 2. Loại: cấu trúc, bảng điều kiện.
- **Tiêu đề:** cụm danh từ, không tiền tố "Định nghĩa:" (G32).
- **Mặt trang:**
  - "**Định nghĩa.** Bậc $n\ge3$; khóa đôi một khác nhau." (9)
  - bảng `Nút | Khác gốc | Gốc`: "lá" | "$\lceil(n-1)/2\rceil$ tới $n-1$ khóa" | "0 tới $n-1$ khóa"; "nút trong (nonleaf node)" | "$\lceil n/2\rceil$ tới $n$ con" | "2 tới $n$ con" (17)
  - "Mọi lá cùng độ sâu $h_i$." (6)
  - "Cây con $P_j$ chứa khóa thuộc $[K_{j-1},K_j)$." (7; vòng 2 hàng 33)
- **Số đếm:** 9 + 17 + 6 + 7 = 39 ≤ 40. Cấu tạo nút (một khối, con trỏ bản ghi, con trỏ lá kế) chuyển vào hình `s03-03` (vòng 2 hàng 34).
- **Nguồn:** Định nghĩa 12.13.
- **Ghi chú diễn giả:** mỗi nút một khối; nới "mỗi khối chỉ mục đầy" thành "đầy từ một nửa tới đầy hẳn": nút quá đầy chia đôi, cây chỉ cao thêm khi gốc chia đôi; $P_j$ là con trỏ thứ $j$, giữa hai khóa $K_{j-1}$, $K_j$ của nút; lá nối với lá kế tiếp qua con trỏ cuối; $h_i$ là số nút trên đường từ gốc tới lá; cây một lá có 1 khóa vẫn hợp lệ vì gốc là lá; đổi chỗ $P_2$, $P_3$ của [Einstein | Gold] làm hỏng tính chất khoảng và tìm Katz trả sai.
- **Quyết định:** sửa — NT30 (định nghĩa cấu trúc thành bảng); vòng 2 hàng 33, 34. Câu động cơ của hàng 38 không vừa trang (sẽ thành 56 > 40): ý đó ở dòng dẫn `s03-00` và ghi chú diễn giả, như hàng 38 cho phép.

#### `lec12-s03-03` — Ví dụ: B+-Tree theo tên giảng viên

- **Chức năng:** dữ kiện của ví dụ của mạch; kiểm định nghĩa trên cây cụ thể. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Hình:** `bplus-instructor-slide.svg` (vẽ lại, vòng 1 hàng 41, 47, G35; vòng 2 hàng 34, 35): ba mức đánh số ở lề; nhãn "3 con, 2 mốc" dưới [Einstein | Gold], "2 con" dưới [Srinivasan]; dưới ba nhánh của [Einstein | Gold] ba nhãn khoảng "< Einstein", "Einstein–Gold", "≥ Gold" (vòng 3 hàng 30); đường tìm Katz đánh số 1 [Mozart], 2 [Einstein | Gold], 3 lá [Gold, Katz, Kim], 4 khối dữ liệu 3 (khớp hàng "(4)" của bảng `s03-07`); vạch ranh "chỉ mục / dữ liệu"; ở lá [Gold, Katz, Kim] vẽ con trỏ bản ghi và con trỏ lá kế, nhãn "một nút, một khối". Không nhãn "2 khóa", "3 khóa" (dòng chữ đã nêu 2 tới 3), để giữ NT25.
- **Mặt trang:** "Khóa: 12 tên của bảng giảng viên." (7); "Với $n=4$: lá 2 tới 3 khóa, nút trong 2 tới 4 con." (13; G29: khoảng cho phép, số thật trên hình); "Mọi lá ở mức 3, gốc là mức 1: $h_i=3$." (10; quy ước $h_i$ đếm số nút từ gốc, vòng 3 hàng 31).
- **Số đếm:** 7 + 13 + 10 = 30 ≤ 30.
- **Nguồn:** Ví dụ 12.8, Hình 14.9 của DSC.
- **Ghi chú diễn giả:** với $n=4$, lá chứa từ $\lceil3/2\rceil=2$ tới 3 khóa, nút trong từ 2 tới 4 con; [Einstein | Gold] có 3 con, [Srinivasan] có 2 con; cây con trái của gốc chứa tám tên nhỏ hơn Mozart; đường số 1–4 là đường tìm Katz, dùng lại ở trang chi phí truy vấn điểm; hỏi miệng: tìm Gold đi nhánh nào của [Einstein | Gold] (nhánh "≥ Gold", vòng 3 hàng 30).
- **Quyết định:** sửa — NT23 (đối tượng xuyên suốt của mạch); vòng 2 hàng 34, 35 (chỉ hình); vòng 3 hàng 30 (hình, biến thể không phóng nút), 31.

#### `lec12-s03-04` — Cận chiều cao của B+-Tree

- **Chức năng:** bước (ii): vì sao vài lần đọc là đủ. Mục tiêu: 2. Loại: kết quả.
- **Tiêu đề:** cụm danh từ (G32).
- **Công thức trung tâm:** dạng (c), không màu; mục 4.
- **Mặt trang:**
  - "**Định lý.** **Giả thiết:** B+-Tree bậc $n\ge4$ có $N\ge2$ khóa ở các lá." (13; NT5, G32)
  - "**Kết luận:**" (2) và hiển thị $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$
  - hiển thị: $n=4,\ N=12:\ \lceil\log_2 12\rceil=4\ \ge\ h_i=3$; $n=100,\ N=10^6:\ \lceil\log_{50}10^6\rceil=4$
  - "**Trực quan.** Trừ gốc, nút trong chia ít nhất $\lceil n/2\rceil$ nhánh: cơ số log." (14; hàng 43: gốc chỉ cần 2 con)
- **Số đếm:** 13 + 2 + 14 = 29 ≤ 30.
- **Nguồn:** Định lý 12.14, Ví dụ 12.9.
- **Ghi chú diễn giả:** $50^3=125\,000<10^6\le50^4$ nên cận là 4; cây nhị phân cân bằng trên $10^6$ khóa cao 20 mức; cơ số là $\lceil n/2\rceil$, không phải $n$, vì nút trong khác gốc chỉ chắc chắn đầy một nửa.
- **Quyết định:** thêm — NT6, NT31.

#### `lec12-s03-05` — Ý tưởng chứng minh: cận chiều cao

- **Chức năng:** chứng minh kết quả chính bằng đếm cận dưới số khóa. Mục tiêu: 2. Loại: chứng minh.
- **Mặt trang:** `ol` bốn bước, hai khối hiển thị (bước 3 và phản ví dụ $n=3$; vòng 3 hàng 44):
  1. "Đặt $\delta=\lceil n/2\rceil$. Với $h_i\ge2$, gốc ít nhất 2 con, nút trong khác ít nhất $\delta$ con." (16; G33, hàng 45)
  2. "Số lá ít nhất $2\delta^{h_i-2}$; mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa." (11)
  3. hiển thị $N\ge2\delta^{h_i-2}\lceil\tfrac{n-1}{2}\rceil>\delta^{h_i-1}$ và dòng "Vì $2\lceil(n-1)/2\rceil>\delta$ khi $n\ge4$." (4)
  4. "Suy ra $h_i-1<\log_\delta N$, tức $h_i\le\lceil\log_\delta N\rceil$." (5; hàng 45)
  - "Với $n=3$ cận sai:" (4) và hiển thị `aligned` $2\lceil2/2\rceil=2=\delta$; $N=4,\ h_i=3>\lceil\log_2 4\rceil=2$ (vòng 2 hàng 48)
  - trường hợp $h_i=1$ gộp vào hiển thị của bước 3 thành `aligned`: $h_i=1:\ N\ge2\ \Rightarrow\ \lceil\log_\delta N\rceil\ge1$ (vòng 2 hàng 48; DISP3: hai khối hiển thị)
- **Số đếm:** 16 + 11 + 4 + 5 + 4 = 40 ≤ 40 (trang chứng minh; trên mức nhắm 30, mục 10).
- **Nguồn:** chứng minh Định lý 12.14.
- **Ghi chú diễn giả (tới 250):** cây một mức hiển nhiên; $h_i$ là số nguyên nên $h_i-1<\log_\delta N$ cho $h_i\le\lceil\log_\delta N\rceil$; với $n=3$, $2\lceil2/2\rceil=2=\delta$ nên bất đẳng thức chặt mất; cây phản ví dụ: gốc 2 con, hai nút trong mỗi nút 2 con, bốn lá mỗi lá 1 khóa; cây thưa nhất với $n=4$, $h_i=4$ cần ít nhất 16 khóa.
- **Quyết định:** sửa — NT6 (kết quả chính, 3–5 bước); vòng 2 hàng 48.

#### `lec12-s03-06` — Thuật toán: tìm trên B+-Tree

- **Chức năng:** bước (ii): tra cứu theo giá trị và theo khoảng. Mục tiêu: 2. Loại: quá trình, hình.
- **Hình:** `bplus-find-range-slide.svg` (mới, G13, vòng 1 hàng 46, vòng 2 hàng 37, vòng 3 hàng 28): nhãn khoảng "[El Said, Kim]"; ba nhãn bước "1 tìm lá đầu", "2 quét lá", "3 sang lá kế"; nhãn theo lá "1 khớp" ([Einstein, El Said], Einstein gạch nhẹ), "3 khớp" ([Gold, Katz, Kim]), "vượt Kim: dừng" ([Mozart, Singh], dừng vì khóa đầu vượt cận trên, không vì lá không khớp); các lá không đọc làm mờ; khoảng 7 phần tử có nhãn (NT25). Phép đếm 1 + 3 + 0 chuẩn bị cho `s03-08`.
- **Mặt trang:**
  - "Như tìm nhị phân, mỗi nút chia khoảng khóa tới $n$ phần." (12; bỏ hai hư từ "nhưng", "làm")
  - "Chọn con: theo con trỏ $P_j$ thỏa" (7) + hiển thị $K_{j-1}\le v<K_j,\quad K_0=-\infty,\ K_p=+\infty$ (quy ước biên vào hiển thị, G13; vòng 3 hàng 28)
  - "Tới lá: trả con trỏ, hoặc báo không có." (9; nhánh tìm thất bại, vòng 3 hàng 28)
- **Số đếm:** 12 + 7 + 9 = 28 ≤ 30.
- **Nguồn:** Thuật toán 12.15, 12.16; Ví dụ 12.11.
- **Ghi chú diễn giả:** đầu vào, đầu ra của hai thuật toán; $p$ là số con trỏ của nút; tìm khoảng $[lb,ub]$ chạy chọn con với $v=lb$, rồi duyệt lá, dừng ở khóa đầu tiên lớn hơn $ub$; trên hình: El Said tới Kim đọc 2 nút trong và 3 lá, $m=4$; chọn con chạy ở mỗi nút trong; thử với [Ford, Kim]: Ford dẫn tới lá [Einstein, El Said], 0 khớp nhưng chưa vượt cận nên đi tiếp, [Gold, Katz, Kim] 3 khớp, [Mozart, …] vượt cận, dừng (vòng 3 hàng 29). Giả mã đủ ở ghi chú.
- **Quyết định:** sửa — NT30 (quá trình bằng hình); chu trình rút gọn (mục 0); vòng 2 hàng 37 (chỉ hình); vòng 3 hàng 28, 29.

#### `lec12-s03-07` — Chi phí: truy vấn điểm trên B+-Tree

- **Chức năng:** bước (ii): số khối của truy vấn điểm, vì sao kết quả đúng, so với tìm nhị phân trên `takes` (hàng 48). Mục tiêu: 2. Loại: bảng chi phí.
- **Công thức trung tâm:** dạng (d); mục 4.
- **Mặt trang:**
  - "**Mô hình:** truy vấn điểm (point query) khớp một bản ghi; bộ đệm (buffer) rỗng." (15; hàng 49, G37; "mỗi nút một khối" chuyển vào câu trực quan, vòng 3 hàng 38)
  - bảng `Bước | Số lần | Chi phí mỗi lần | Đóng góp`: "chọn con (1, 2)" | $h_i-1$ | $t_S+t_T$ | $(h_i-1)(t_S+t_T)$; "tìm trong lá (3)" | 1 | $t_S+t_T$ | $t_S+t_T$; "đọc khối bản ghi (4)" | 1 | $t_S+t_T$ | $t_S+t_T$; hàng tổng "cộng" | | | $(h_i+1)(t_S+t_T)$ (19; số bước khớp đường đánh số của hình `s03-03`, hàng 47)
  - hiển thị `aligned`: $\text{Katz}:\ (3+1)(4+0{,}1)=16{,}4\ \text{ms}$; $\texttt{takes},\ h_i=4:\ (4+1)(4+0{,}1)=20{,}5<9\cdot4{,}1=36{,}9\ \text{ms}$ (hàng 48; vòng 3 hàng 37, biến thể không chữ: 36,9 là 9 lần đọc)
  - "**Bất biến:** $v$, nếu có, nằm dưới nút đang xét." (10)
  - "**Trực quan.** Mỗi mức một khối, thêm khối bản ghi; tăng theo $\log N$." (13; NT31, NT20 thang đo; vòng 3 hàng 38)
- **Số đếm:** 15 + 19 + 10 + 13 = 57 ≤ 60 (bảng chi phí, NT-DSFA-7; chữ ngoài bảng 38 ≤ 40; ngoại lệ `SYLL40`, mục 11).
- **Nguồn:** Mệnh đề 12.17(a)(b), Thuật toán 12.15 (bảng chi phí), Ví dụ 12.10, 12.12.
- **Ghi chú diễn giả:** đường Katz: [Mozart], [Einstein | Gold], lá [Gold, Katz, Kim]; bất biến được giữ vì tính chất khoảng; bảng đăng ký học, $n=20$, $h_i=4$: 20,5 ms, nhanh hơn 36,9 ms của tìm nhị phân; khi bộ đệm giữ ba mức trên: 8,2 ms (Nhận xét 12.18); $t_S+t_T$ là một lần đọc ngẫu nhiên; thử miệng: tìm Kelly (không có) cũng đọc 3 nút, vì Katz < Kelly < Kim dẫn tới lá [Gold, Katz, Kim] (vòng 2 hàng 40).
- **Quyết định:** sửa — NT-DSFA-3, NT31; vòng 2 hàng 38, 40; vòng 3 hàng 37 (biến thể), 38.

#### `lec12-s03-08` — Chi phí: truy vấn khoảng trên B+-Tree

- **Chức năng:** bước (ii): số nút của truy vấn khoảng, vì sao cận đúng; phân cụm và không phân cụm (vòng 2 hàng 41). Mục tiêu: 2 (và 5). Loại: công thức, bảng.
- **Công thức trung tâm:** dạng (a), ba nhãn (hàng 50); mục 4.
- **Mặt trang:**
  - "Truy vấn khoảng (range query), $m$ khóa khớp, đọc nhiều nhất:" (11; định nghĩa $m$, G33; "nhiều nhất", vòng 2 hàng 41)
  - hiển thị $\underbrace{h_i}_{(1)}+\underbrace{\lfloor m/\lceil (n-1)/2\rceil\rfloor}_{(2)}+\underbrace{1}_{(3)}$; `formula-legend` "(1) gốc tới lá đầu · (2) lá giữa, tối đa · (3) lá cuối" (13)
  - hiển thị (thay số, theo nhãn lá của hình `s03-06`; số hạng mang nhãn (1)(2)(3) của chú giải, vòng 3 hàng 39): $m=1+3+0=4;\quad\underbrace{3}_{(1)}+\underbrace{1}_{(2)}+\underbrace{1}_{(3)}=5\le\underbrace{3}_{(1)}+\underbrace{\lfloor4/2\rfloor}_{(2)}+\underbrace{1}_{(3)}=6$
  - bảng `Chỉ mục | Tệp | Lấy bản ghi`: "phân cụm (clustering index)" | "xếp theo khóa; $b$ khối khớp" | $t_S+b\,t_T$; "không phân cụm" | "thứ tự khác" | $\le m(t_S+t_T)$ (21; mỗi ô ≤ 6 chữ, `CELL6`; công thức trong ô đếm 0; vòng 2 hàng 42; vòng 3 hàng 40: nghĩa của $b$)
  - "**Trực quan.** Mỗi lá giữa chỉ chứa khóa khớp, đầy ít nhất một nửa." (14)
- **Số đếm:** 11 + 13 + 21 + 14 = 59 ≤ 60 (bảng chi phí; chữ ngoài bảng 38 ≤ 40; ngoại lệ `SYLL40`). DISP3: hai khối hiển thị.
- **Nguồn:** Mệnh đề 12.17(c), Nhận xét 12.19, Ví dụ 12.11.
- **Ghi chú diễn giả:** lá đầu và lá cuối có thể chứa khóa không khớp, $\lambda-2$ lá giữa chỉ chứa khóa khớp, ít nhất $\lceil(n-1)/2\rceil$ khóa mỗi lá, nên với $n=4$ ba lá giữa cần ít nhất $3\cdot2=6$ khóa (vòng 3 hàng 42); trên ví dụ, (1) gốc, nút trong, lá đầu là 3 nút, (2) một lá giữa, (3) lá cuối; $b$ là số khối chứa bản ghi khớp; hai dải khối bằng lời (A3): chỉ mục phân cụm, tệp xếp theo khóa, bản ghi khớp nằm trong $b$ khối liền nhau, một lần định vị; không phân cụm, mỗi bản ghi khớp có thể ở một khối rải rác, tới $m$ lần định vị; trên bảng đăng ký học, chỉ mục không phân cụm rẻ hơn quét chỉ khi $(4+m)\cdot4{,}1\le44$, tức $m\le6$; khóa trùng được làm duy nhất bằng thuộc tính phân biệt (uniquifier).
- **Quyết định:** sửa — NT31; định nghĩa phân cụm đặt ở nơi đầu tiên cần nó (NT9); vòng 2 hàng 41, 42; vòng 3 hàng 39, 40, 42. Hai dải khối dữ liệu: bác (mục 14 điểm 5, A3); mô tả bằng lời ở ghi chú diễn giả.

#### `lec12-s03-09` — Ví dụ: B+-Tree theo tên giảng viên, chèn Adams

- **Chức năng:** bước (iii): chèn vào lá đầy, chạy tay. Mục tiêu: 2. Loại: trạng thái trước và sau, hình.
- **Hình:** `bplus-insert-adams-slide.svg` (hàng 52): nét đứt Califieri đi lên cha, chuỗi lá sau chèn, nhãn "4/4 con" ở cha; chở nội dung lá trước và sau, cha mới, khóa chép lên.
- **Mặt trang:** `ol`:
  1. "Tìm lá, chèn vào lá: lá đầu có 4 khóa, vượt $n-1$." (12)
  2. "Tách lá: lá cũ giữ $\lceil n/2\rceil=2$ khóa." (7)
  3. "Đưa lên cha: chép Califieri; cha có 4 con." (9)
- **Số đếm:** 28 ≤ 30.
- **Nguồn:** Ví dụ 12.13, Hình 14.13–14.14 của DSC.
- **Ghi chú diễn giả:** Adams < Mozart, Adams < Einstein nên tới lá [Brandt, Califieri, Crick]; lá tạm Adams, Brandt, Califieri, Crick; lá mới [Califieri, Crick] nối ngay sau lá cũ; Califieri vẫn ở lại lá; cha còn chỗ nên dừng.
- **Quyết định:** thêm — NT23, NT30 (trạng thái trước và sau).

#### `lec12-s03-10` — Thuật toán: chèn vào B+-Tree

- **Chức năng:** bước (iii): tổng quát hóa các bước của Adams thành Thuật toán 12.20, thêm hai bước Adams chưa dùng. Mục tiêu: 2. Loại: quá trình, hình.
- **Hình:** `bplus-insert-flow-slide.svg` (vòng 1 hàng 53, vòng 2 hàng 44): sáu ô bước; điều kiện dừng "lá ≤ n−1 khóa: dừng", "cha ≤ n con: dừng"; cạnh "cha vượt n con", "gốc tách"; vòng quay lại "đưa lên cha", ô này ghi "mốc và con trỏ" và vẽ con trỏ mới ngay bên phải mốc mới; ô "tách lá" vẽ ba đoạn lá nối nhau; ô "tạo gốc mới" vẽ hai nhánh; nhãn "chép" ở tách lá, "chuyển" ở tách nút trong (vòng 3 hàng 46, không nhãn mới).
- **Mặt trang:** (mỗi nhãn một `<p>`, G16)
  - "**Đầu vào:** cây, khóa mới $v$." (6; vòng 3 hàng 45)
  - "**Đầu ra:** cây có thêm $v$." (6)
  - `ol`: "Tách lá: chép khóa đầu lá mới lên cha." (9); "Tách nút trong: chuyển khóa thứ $\lceil(n+1)/2\rceil$ lên cha." (9)
- **Số đếm:** 6 + 6 + 9 + 9 = 30 ≤ 30 (G1).
- **Nguồn:** Thuật toán 12.20.
- **Ghi chú diễn giả:** khác nhau giữa *chép* (khóa ở lại lá) và *chuyển* (khóa rời mức nút trong); tách khi nút có $n+1$ con trỏ; vòng đi lên chạy nhiều nhất $h_i-1$ lần; cây chỉ cao thêm ở bước *tạo gốc mới*; chèn đọc $h_i$ nút và ghi nhiều nhất $2h_i+1$ nút (Mệnh đề 12.22).
- **Quyết định:** sửa — NT30 (sơ đồ đứng trước giả mã), giả mã đủ ở ghi chú; vòng 2 hàng 44 (chỉ hình); vòng 3 hàng 45, 46.

#### `lec12-s03-11` — Ví dụ: B+-Tree theo tên giảng viên, câu hỏi

- **Chức năng:** câu hỏi dự đoán (NT33), bước kế của ví dụ của mạch. Mục tiêu: 2. Loại: cấu trúc, hình.
- **Hình:** `bplus-before-lamport-slide.svg`; chở cây sau Adams và lá nhận Lamport; cha [Califieri | Einstein | Gold] có 3 khóa và 4 con trỏ, đánh số 1–4, nhãn "4/4 con" (vòng 2 hàng 46; vòng 3 hàng 27: con trỏ thứ 5 chỉ có ở khung 2 của `s03-12`).
- **Mặt trang:** "Chèn Lamport vào cây sau khi chèn Adams." (8); "**Câu hỏi:** sau phép chèn, khóa nào được thêm vào gốc?" (11); `ol`: "Kim"; "Gold"; "Lamport"; "không khóa nào" (6).
- **Phương án và hiểu nhầm:** Kim: lẫn khóa chép lên từ lá với khóa đi tiếp lên gốc; Gold: đúng; Lamport: nghĩ khóa mới đi lên; không khóa nào: nghĩ phép tách dừng ở cha, quên rằng cha đã đủ 4 con trỏ và nhận con trỏ thứ 5 khi lá tách.
- **Số đếm:** 25.
- **Nguồn:** Ví dụ 12.14.
- **Tổ chức (chỉ ở storyboard, VP5; vòng 2 hàng 46):** sinh viên ghi hai tên (khóa lên cha, khóa lên gốc) rồi chọn, trong khoảng một phút.
- **Ghi chú diễn giả:** lá [Gold, Katz, Kim] đã đủ 3 khóa; cha [Califieri | Einstein | Gold] đã có 4 con, tối đa của $n=4$.
- **Quyết định:** sửa — NT33; vòng 3 hàng 27.

#### `lec12-s03-12` — Ví dụ: B+-Tree theo tên giảng viên, chèn Lamport

- **Chức năng:** lời giải câu hỏi; trang cuối của ví dụ, đủ các bước. Mục tiêu: 2. Loại: chuỗi trạng thái, hình.
- **Hình:** `bplus-insert-lamport-slide.svg` (mới, thay hình ghi chú, hàng 55): ba khung cùng bố cục: (1) lá tạm [Gold, Katz, Kim, Lamport]; (2) cha tạm [Califieri | Einstein | Gold | Kim] 5 con, vạch chia sau con thứ 3; (3) sau tách: [Califieri | Einstein] 3 con, [Kim] 2 con, gốc [Gold | Mozart], Gold vẫn ở lá [Gold, Katz]. Khung 2 đánh số 5 con trỏ, khoanh Gold ở vạch chia, nhãn "5 con: 3 và 2" (5 âm tiết, để nhãn không bị đếm; vòng 2 hàng 46, 85). Khung 3: Kim nét đứt ở cha cũ, nhãn "vẫn ở lá"; Gold nét liền đi lên gốc, nhãn "rời nút trong" (vòng 3 hàng 47).
- **Mặt trang:** `ol`: "Tách lá: [Gold, Katz], [Kim, Lamport]; chép Kim lên." (9); "Tách nút trong: chuyển Gold lên gốc." (7); "**Lời giải:** Gold." (3).
- **Số đếm:** 9 + 7 + 3 = 19 ≤ 20 (mức nhắm trang có hình).
- **Nguồn:** Ví dụ 12.14 và lời giải bước tách lá.
- **Ghi chú diễn giả:** $t=\lceil5/2\rceil=3$: nút trái [Califieri | Einstein] giữ 3 con trỏ, nút phải [Kim] giữ 2; gốc [Gold | Mozart] có 3 con, không cần gốc mới; các nút trong có 3, 2, 2 con; chiều cao vẫn 3. Tìm lại El Said tới Kim sau Lamport: lá [Einstein, El Said], [Gold, Katz], [Kim, Lamport] khớp 1, 2, 1 khóa, dừng ở Lamport; gốc, một nút trong và 3 lá: 5 nút (vòng 2 hàng 52).
- **Quyết định:** sửa — NT33 (lời giải trang kế), NT23, NT30 (chuỗi khung); vòng 3 hàng 47 (chỉ hình).

#### `lec12-s03-13` — Tính đúng: chèn vào B+-Tree

- **Chức năng:** trả lời câu hỏi của mạch (NT13): phép chèn giữ mọi điều kiện của định nghĩa, kể cả tính chất khoảng (G27, hàng 56); ý (iii) bằng số (vòng 2 hàng 49). Mục tiêu: 2. Loại: bảng.
- **Mặt trang:**
  - "**Kết luận:** phép chèn giữ định nghĩa B+-Tree." (8)
  - bảng `Bước | Chia | Giữ` (tên cột "Giữ" dùng đúng tên hàng của bảng định nghĩa `s03-02`; cột "Chia" thêm số với $n=4$, vòng 2 hàng 50):
    - "tách lá" | $\lceil n/2\rceil$, $\lceil(n-1)/2\rceil$; $n=4$: 2, 2 | "độ đầy, cùng mức";
    - "tách nút trong" | $\lceil(n+1)/2\rceil$, $\lceil n/2\rceil$; $n=4$: 3, 2 | "độ đầy, cùng mức" (vòng 3 hàng 48: hai nút sau tách cùng mức);
    - "đưa lên cha" | $[K_{j-1},K')$, $[K',K_j)$ | "khoảng";
    - "tạo gốc mới" | "2 con" | "mọi lá +1 mức" (vòng 2 hàng 50: vì sao cân bằng).
  - hiển thị $N=12\to13\to14,\quad h_i=3$ (vòng 2 hàng 49; cây giảng viên qua Adams, Lamport)
- **Số đếm:** 8 + 27 = 35 ≤ 40 (ngoài nhóm ≤ 30 từ vòng 2; mục 10).
- **Nguồn:** Mệnh đề 12.21, chứng minh; Mệnh đề 12.22.
- **Ghi chú diễn giả (tới 250):** bất biến của vòng đi lên: mọi nút dưới mức đang xét thỏa định nghĩa, nút đang xét thừa nhiều nhất một khóa hay một con trỏ; cột "Chia": số khóa của hai lá, số con trỏ của hai nút trong, khoảng khóa của hai con trỏ mới; gốc mới đặt trên gốc cũ, nên mọi lá cùng sâu thêm 1 mức và cây vẫn cân bằng; cây giảng viên: 12, 13, 14 khóa, 5, 6, 7 lá, vẫn cao 3 (vòng 1 hàng 57); chi phí: đọc $h_i$ nút, ghi tối đa $2h_i+1$ nút. Tìm một khóa vẫn qua $h_i+1$ khối, mạch sau tìm cách đọc một khối (hàng 58).
- **Quyết định:** sửa — "Tính đúng:" bằng bảng (NT30); vòng 2 hàng 49, 50; vòng 3 hàng 48. Trang đã trên 30, nên các thay đổi chữ ở đây không đổi biên trung vị.

### Mạch 4 — Chỉ mục băm (`#/4`, `lec-12-topic-09` … `-11`)

Câu hỏi của mạch: đọc một khối cho mỗi truy vấn điểm được không, và giữ được điều đó khi bảng tăng? Câu hỏi có trên `s04-01` (tiêu đề khẳng định nêu vấn đề, NT13, G17); câu trả lời ở hai dòng cuối của `s04-09`. Ví dụ của mạch: băm mở rộng bảng giảng viên theo khoa (Ví dụ 12.17, 12.18), chèn theo số thứ tự bản ghi từ Srinivasan tới Katz, trải trên `s04-03`, `s04-04b` (dòng thay số), `s04-06`, `s04-07`, `s04-08`. Băm tĩnh theo mã (Ví dụ 12.15) chỉ còn hình và một dòng thay số (`s04-01`); Ví dụ 12.16 (chọn $n_B$) ở ghi chú diễn giả của `s04-01`. Mạch có 10 trang: tách định nghĩa độ sâu và các bất biến thành `s04-04` và `s04-04b` (G11; dùng trang dự phòng thứ nhất, hàng 67 bị bác).

Dữ kiện đã tính lại (bốn bit đầu: Comp. Sci. 1111, Finance 1010, History 1100, Music 0011, Physics 1001; thùng chứa 2):

| Sau khi chèn | $g$ | Mục → thùng ($g_j$) |
|---|---|---|
| Srinivasan, Wu, Mozart | 1 | 0 → [Mozart] (1); 1 → [Srinivasan, Wu] (1) |
| Einstein (1001) | 2 | 00, 01 → [Mozart] (1); 10 → [Wu, Einstein] (2); 11 → [Srinivasan] (2) |
| El Said (1100) | 2 | 11 → [Srinivasan, El Said] (2); còn lại như trên |
| Gold (1001) | 3 | 000–011 → [Mozart] (1); 100 → [Einstein, Gold] (3); 101 → [Wu] (3); 110, 111 → [Srinivasan, El Said] (2) |
| Katz (1111) | 3 | 110 → [El Said] (3); 111 → [Srinivasan, Katz] (3); còn lại như trên |

Kiểm (I2) sau Mozart: [Mozart] $g_j=1=g$, $2^{1-1}=1$ mục. Sau Katz: [Mozart] có $g_j=1$, nhận $2^{3-1}=4$ mục (000–011); thùng [Srinivasan, El Said] cũ có $2^{3-2}=2$ mục trước khi tách, mỗi thùng mới $2^{3-3}=1$; tổng $4+1+1+1+1=8=2^3$.

#### `lec12-s04-00` — 4. Chỉ mục băm (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4." + "Chỉ mục băm"; dòng dẫn (vòng 1 hàng 59, vòng 2 hàng 71, câu trần thuật NT12): "Thay 5 khối của B+-Tree trên `takes`, chỉ mục băm đọc một khối khi thùng không tràn, và tách thùng khi bảng lớn lên." (24 ≤ 25; cùng đơn vị khối, vòng 3 hàng 68); từ khóa: "băm tĩnh · thùng tràn · băm mở rộng · độ sâu toàn cục · độ sâu cục bộ".
- **Ghi chú diễn giả:** kế thừa $h_i+1$ khối của truy vấn điểm (20,5 ms trên bảng đăng ký học) và hàm băm của Bài 01; mạch đưa truy vấn điểm về 1 khối, xử lý thùng đầy bằng thùng tràn, rồi bằng tách thùng; trao cho mạch 5 giới hạn: ví dụ của mạch 5 dùng hai chỉ mục riêng, theo khoa và theo lương, mỗi chỉ mục trả lời một điều kiện (vòng 3 hàng 89).
- **Quyết định:** sửa — NT12; vòng 2 hàng 71; vòng 3 hàng 68, 89.

#### `lec12-s04-01` — Băm tĩnh đọc một khối, nhưng thùng tràn khi bảng tăng

- **Chức năng (NT29):** câu hỏi của mạch (NT13); một lần tính $h(v)$, một khối khi thùng không tràn; chi phí $(1+c)$ khối; giới hạn khi bảng tăng (tạo nhu cầu băm mở rộng). Mục tiêu: 3. Loại: cấu trúc, hình.
- **Tiêu đề:** câu khẳng định 13 âm tiết nêu vấn đề của mạch (NT13, E1 = B). Trang có dòng định nghĩa, nên đây là chỗ lệch NT16 có chủ đích: NT13 cho phép câu khẳng định ngắn nêu vấn đề ở trang nội dung đầu; ghi ở mục 12.
- **Hình:** `static-hash-id-slide.svg` (vòng 1 hàng 61, vòng 2 hàng 61): tám thùng, nhãn hàm băm "tổng chữ số mod 8"; thùng 5 [15151, 33456] và thùng tràn [58583, 98345] ghi đủ nội dung; thùng 4 rỗng vẽ rõ hai ô trống; hai đường tìm "22222: 1 khối" và "98345: 2 khối"; các thùng không đi qua làm mờ; nếu còn trong 7 phần tử có nhãn (NT25): dấu ① "58583: nối thùng" và ② "98345: còn chỗ" ở thùng tràn (thao tác chèn, vòng 3 hàng 57), nhãn "1 thùng = 1 khối" (vòng 3 hàng 60); vùng bảng giảng viên (hình) tách khỏi vùng `takes` (dòng chữ và hiển thị) khi dựng; mỗi nhãn ≤ 5 âm tiết.
- **Mặt trang:**
  - "**Định nghĩa.** Băm tĩnh: $n_B$ thùng cố định; thùng đầy nối $c$ thùng tràn (overflow bucket)." (16; định nghĩa $n_B$ ở đây, hàng 4)
  - "Tìm $v$:" (2) và hiển thị `aligned` (không `\text{}` tiếng Việt, G15): $(1+c)(\tB{t_S}+\tA{t_T})$; $98345:\ (1+1)(\tB{4}+\tA{0{,}1})=8{,}2\ \text{ms}$ (công thức và dòng thay số cùng màu, NT32; vòng 2 hàng 63)
  - "`takes` tăng tới $100\,000$ bản ghi: tải trung bình cần 9 khối." (12; vòng 2 hàng 62: $\lceil\cdot\rceil$ của tải trung bình không phải số khối kỳ vọng) và hiển thị $\texttt{takes}:\ n_B=480,\quad \lceil(100\,000/480)/25\rceil=9=1+8$ (một thùng chính, 8 thùng tràn; vòng 3 hàng 58)
- **Số đếm:** 16 + 2 + 12 = 30 ≤ 30.
- **Nguồn:** Định nghĩa 12.23, Ví dụ 12.15, Thuật toán 12.24, Mệnh đề 12.25, Ví dụ 12.16, Nhận xét 12.26.
- **Ghi chú diễn giả:** mỗi thùng là một khối chứa 2 bản ghi; $h(15151)=13\bmod8=5$; $h(22222)=10\bmod8=2$; thùng 5 nhận bốn mã nên có một thùng tràn, thùng 4 rỗng; tìm 98345 đọc 2 khối, 8,2 ms; tìm 22222 đọc 1 khối. Bảng đăng ký học chọn $n_B=(n_r/f_r)(1+d)=(10\,000/25)\cdot1{,}2=480$ thùng, mỗi thùng kỳ vọng $25/1{,}2\approx20{,}8$ bản ghi; băm theo khóa chính đọc 1 khối, 4,1 ms, so với 20,5 ms của B+-Tree. Tăng tới $100\,000$ bản ghi, với giả thiết băm đều: tải trung bình $100\,000/480\approx208{,}3$ bản ghi mỗi thùng, cần $\lceil208{,}3/25\rceil=9$ khối, tức 1 thùng chính và 8 thùng tràn; một chuỗi dài 9 khối tốn $(1+8)(4+0{,}1)=36{,}9$ ms, không phải thời gian kỳ vọng (vòng 3 hàng 58); thùng nhận nhiều hơn tải trung bình thì dài hơn; băm lại cả tệp phải đọc và ghi mọi khối. Khóa lệch (ba giảng viên Comp. Sci. khi băm theo khoa) cũng làm chuỗi dài. Chỉ mục băm không giữ thứ tự: truy vấn khoảng đọc cả 480 thùng, 52 ms, hơn 44 ms của quét (Nhận xét 12.31).
- **Quyết định:** gộp — NT30, NT13; vòng 2 hàng 61, 62, 63; vòng 3 hàng 57 (hình; câu định nghĩa hai câu bác vì trang thành 36), 58, 60; trang chi phí băm tĩnh `s04-02` cũ gộp vào đây (công thức thành dòng hiển thị, cách chọn $n_B$ sang ghi chú diễn giả, dòng giới hạn giữ trên mặt trang vì nó tạo nhu cầu của băm mở rộng).

#### `lec12-s04-03` — Ví dụ: băm mở rộng theo khoa, ba lần chèn đầu

- **Chức năng:** ý tưởng dùng thêm bit, chạy trên ba bản ghi đầu. Mục tiêu: 3. Loại: trạng thái trước và sau, hình.
- **Hình:** `extendable-hash-step1-slide.svg` (vẽ lại, hàng 64): hai khung "trước Mozart" ($g=0$, một thùng [Srinivasan, Wu] nhãn "chứa 2") và "sau Mozart" ($g=1$, mục 0 → [Mozart], mục 1 → [Srinivasan, Wu]); mã bốn bit đầu dưới mỗi bản ghi (1111, 1010, 0011), nhãn "4 bit đầu", bit đầu (bit quyết định ở khung sau) viền đậm (vòng 3 hàng 61); nhãn "băm theo khoa" (vòng 2 hàng 65; tên khoa dưới bản ghi chỉ khi hình còn ≤ 7 phần tử có nhãn); nhãn $g$ màu `term-c`, nhãn $g_j$ màu `term-d`. Bảng năm khoa bỏ khỏi mặt trang (mã ở dưới bản ghi; đủ năm mã ở ghi chú diễn giả).
- **Mặt trang:**
  - "Băm mở rộng (extendable hashing) tra bảng địa chỉ thùng (bucket address table) bằng $\tC{g}$ bit đầu của $h(v)$." (19)
  - "Thùng đầy thì dùng thêm một bit để chia đôi." (10)
- **Màu (NT32):** $g$ trên mặt trang và trên hình là hai biểu diễn của cùng đại lượng.
- **Số đếm:** 19 + 10 = 29 ≤ 30.
- **Nguồn:** Ví dụ 12.17, Hình 24.9 của DSC.
- **Ghi chú diễn giả:** bốn bit đầu: Comp. Sci. 1111, Finance 1010, History 1100, Music 0011, Physics 1001; lúc đầu $g=0$, một thùng; Srinivasan, Wu vào thùng duy nhất; Mozart tới thùng đầy: dùng thêm 1 bit, bản ghi có bit đầu 1 (Srinivasan 1111, Wu 1010) ở lại một thùng, thùng còn lại nhận bit đầu 0 và Mozart (0011). Không băm lại cả tệp: chỉ một thùng được chia. Giả định Katz (1111) tới thay Mozart: Srinivasan 1111, Wu 1010, Katz 1111 cùng bit đầu 1, nên sau lần tách thứ nhất thùng 1 vẫn đầy; bit thứ hai chia 10 [Wu] và 11 [Srinivasan, Katz] (vòng 3 hàng 54).
- **Quyết định:** sửa — NT23 (bước đầu của ví dụ), NT8 (ví dụ trước hình thức hóa); vòng 2 hàng 65 (chỉ hình); vòng 3 hàng 54 (ghi chú diễn giả), 61 (hình).

#### `lec12-s04-04` — Độ sâu toàn cục và độ sâu cục bộ

- **Chức năng:** định nghĩa vai trò của $g$ và $g_j$ trước công thức (G8, hàng 65). Mục tiêu: 3. Loại: định nghĩa.
- **Tiêu đề:** cụm danh từ, không tiền tố "Định nghĩa:" (G32).
- **Mặt trang (không màu: không có biểu diễn thứ hai trên trang, NT32):**
  - "**Định nghĩa.** Độ sâu toàn cục (global depth) $g$: số bit đầu dùng để tra bảng." (16)
  - "Độ sâu cục bộ (local depth) $g_j$: số bit đầu xác định thùng $j$." (14; vòng 2 hàng 56: "chung trong thùng" sai với thùng một bản ghi hay thùng rỗng)
- **Số đếm:** 16 + 14 = 30 ≤ 40.
- **Nguồn:** Định nghĩa 12.27.
- **Ghi chú diễn giả:** bảng địa chỉ thùng có $2^g$ mục, mục thứ $i$ ứng với $g$ bit đầu bằng $i$; trên hình trang trước, sau Mozart $g=1$ và cả hai thùng có $g_j=1$; $g$ thuộc cả bảng, $g_j$ thuộc từng thùng; [Mozart] một mình vẫn có $g_j=1$ dù bốn bit đầu của Mozart trùng với chính nó, vì $g_j$ là số bit tạo tiền tố của thùng, không phải số bit trùng nhau của các bản ghi.
- **Quyết định:** tách — G11, G8: định nghĩa ở trang này, ba bất biến và dòng thay số ở `s04-04b`; vòng 2 hàng 56.

#### `lec12-s04-04b` — Bất biến của bảng địa chỉ thùng

- **Chức năng:** ba bất biến (I1)–(I3) với nhãn trên mặt trang (G11, G21); công thức trung tâm (I2), thay số trên trạng thái của `s04-03` (G10, hàng 65). Mục tiêu: 3. Loại: công thức.
- **Công thức trung tâm:** dạng (c) có màu; mục 4. Vai trò của $g$ và $g_j$ đặt ở trang ngay trước (`s04-04`), không lặp lại ở đây: lệch dạng (c) của NT31 có chủ đích, ghi ở mục 12.
- **Mặt trang:**
  - "**Bất biến:**" (2) rồi `ol` ba mục có nhãn (vòng 3 hàng 55): "(I1) $g_j\le g$." (2); "(I2) thùng $j$ nhận $2^{\tC{g}-\tD{g_j}}$ mục liên tiếp, chung $\tD{g_j}$ bit đầu." (12); "(I3) bản ghi của thùng $j$ mang $\tD{g_j}$ bit đầu đó." (11)
  - hiển thị (thay số, sau Mozart, hình `s04-03`): $[\text{Mozart}]:\ 2^{\tC{1}-\tD{1}}=1$
  - "**Trực quan.** Giữ $\tC{g}$: $\tD{g_j}$ tăng 1, số mục giảm nửa." (11; điều kiện giữ $g$, NT20; vòng 2 hàng 58, vòng 3 hàng 55) và hiển thị `aligned`: $\tD{g_j}=\tC{g}\ \Rightarrow\ 2^{\tC{g}-\tD{g_j}}=1$; $\tD{g_j}<\tC{g}\ \Rightarrow\ 2^{\tC{g}-\tD{g_j}}\ge2$ (điều kiện nhân đôi; DISP3: hai khối hiển thị)
- **Màu (NT32):** công thức và dòng thay số trên cùng trang.
- **Số đếm:** 2 + 2 + 12 + 11 + 11 = 38 ≤ 40.
- **Nguồn:** Định nghĩa 12.27.
- **Ghi chú diễn giả:** (I1): một thùng không phân biệt nhiều bit hơn bảng; (I3) nói về mọi bản ghi của thùng; mục liên tiếp vì chúng cùng $g_j$ bit đầu và khác nhau ở $g-g_j$ bit sau; sau Einstein, [Mozart] có $g_j=1<g=2$ và nhận hai mục 00, 01; phản ví dụ: đổi nội dung hai thùng sau Mozart thì chỉ (I3) hỏng và tra Mozart trả không có.
- **Quyết định:** thêm — G11; dùng trang dự phòng thứ nhất (quyết định của tác giả và điều phối viên, 2026-12-20); vòng 2 hàng 58; vòng 3 hàng 55.

#### `lec12-s04-05` — Thuật toán: chèn vào bảng băm mở rộng

- **Chức năng:** các bước của Thuật toán 12.28. Mục tiêu: 3. Loại: quá trình, hình.
- **Hình:** `extendable-hash-insert-flow-slide.svg` (vẽ lại theo quyết định, vòng 1 hàng 68, 77; vòng 2 hàng 54, 55, 58): bản ghi chờ ở đầu sơ đồ; ô đầu "tra bảng" (vòng 3 hàng 52); "còn chỗ?" → "chèn" (điểm kết thúc 1); không → "thùng và $v$ trùng mã" → "thùng tràn" (điểm kết thúc 2, trường hợp Brandt; tính cả bản ghi mới, vòng 3 hàng 51); không → "độ sâu bằng nhau?" → có: "1 mục: nhân đôi" ("nhân đôi: thêm địa chỉ"); rồi "tách: thêm thùng" → mũi tên đậm "thử lại" về ô "tra bảng", vì sau khi tách $v$ có thể thuộc thùng kia (Thuật toán 12.28; vòng 3 hàng 52); mỗi nhãn ≤ 5 âm tiết.
- **Mặt trang (không màu):** mỗi nhãn một `<p>` (G16)
  - "**Đầu vào:** bản ghi khóa $v$." (6)
  - "**Đầu ra:** bảng chứa $v$." (5; vòng 3 hàng 53)
  - `ol`: "Thùng đầy và $g_j=g$: nhân đôi bảng, chép con trỏ." (10; hàng 69); "Tách: chia mục, bản ghi theo bit $g_j+1$." (8; tách chia cả mục lẫn bản ghi, vòng 3 hàng 53)
- **Số đếm:** 6 + 5 + 10 + 8 = 29 ≤ 30.
- **Nguồn:** Thuật toán 12.28.
- **Ghi chú diễn giả:** luật dừng: mọi bản ghi của thùng và bản ghi mới trùng đủ 32 bit giá trị băm, hoặc $g_j=32$, thì nối thùng tràn; thùng có hai bản ghi trùng mã mà bản ghi mới có mã "1000" khác thì vẫn tách được (vòng 3 hàng 51); thử lại bắt đầu từ bước tra bảng; mỗi lần *thử lại* độ sâu cục bộ của thùng chứa $v$ tăng 1; bảng địa chỉ trong bộ nhớ, nhân đôi không đọc ghi khối nào; tách thùng băm lại tối đa $f_r$ bản ghi và ghi 2 thùng (Mệnh đề 12.30).
- **Quyết định:** sửa — NT30 (sơ đồ cùng trang với thuật toán); vòng 2 hàng 54, 55 (chỉ hình); vòng 3 hàng 51, 52, 53.

#### `lec12-s04-06` — Ví dụ: băm mở rộng theo khoa, chèn Einstein, El Said, Gold

- **Chức năng:** chạy thuật toán, mỗi lần chèn một hàng, cột theo đúng các quyết định của sơ đồ (vòng 1 hàng 70); trạng thái giữa của lần nhân đôi bằng hình (vòng 2 hàng 59). Mục tiêu: 3. Loại: vết, bảng và hình.
- **Hình:** `extendable-hash-einstein-slide.svg` (mới, vòng 2 hàng 59): dải ba khung cho Einstein: "trước" ($g=1$, mục 1 → [Srinivasan, Wu] đầy); "sau nhân đôi" ($g=2$, mục 10, 11 cùng trỏ [Srinivasan, Wu], mục 00, 01 trỏ [Mozart]); "sau tách, thử lại" (10 → [Wu, Einstein], 11 → [Srinivasan]); nhãn $g$, $g_j$ không màu (NT32: một biểu diễn); khung 2 viền bit đầu và gạch bit thứ hai của các mã; khung 3 viền bit thứ hai ở mục và ở mã (vòng 3 hàng 56); ≤ 7 phần tử có nhãn mỗi khung. Dưới dải ba khung, hiển thị số mục trỏ tới thùng chứa Einstein: $2^{1-1}=1\ \to\ 2^{2-1}=2\ \to\ 2^{2-2}=1$ (vòng 3 hàng 56; không đếm).
- **Mặt trang (không màu):** bảng `Bản ghi | Mục | Đầy | $g_j$, $g$ | Bước | Kết quả`:
  - "Einstein 1001" | 1 | có | 1, 1 | nhân đôi, tách | $g=2$ (nội dung thùng ở khung 3 của hình)
  - "El Said 1100" | 11 | không (viền ô) | 2, 2 | chèn | 11: [Srinivasan, El Said]
  - "Gold 1001" | 10 | có | 2, 2 | nhân đôi, tách | $g=3$; 100: [Einstein 1001, Gold 1001]; 101: [Wu 1010], bit thứ ba đóng khung (vòng 2 hàng 60; mã trong ô không đếm)
- **Số đếm:** 7 (tiêu đề cột) + 5 + 7 + 8 = 27 ≤ 30 (trang có hình).
- **Nguồn:** Ví dụ 12.18 và lời giải bước chèn Gold.
- **Ghi chú diễn giả:** Einstein: mục 1 trỏ thùng đầy với $g_j=g$, nhân đôi thành 00, 01 (trỏ [Mozart]) và 10, 11 (cùng trỏ [Srinivasan, Wu]), tách theo bit thứ hai: Wu 1010 và Einstein 1001 sang 10, Srinivasan 1111 ở 11; El Said: mục 11 trỏ [Srinivasan], còn chỗ, chèn thẳng; Gold: nhân đôi lên $g=3$, tách theo bit thứ ba, Einstein 1001 sang 100, Wu 1010 sang 101; [Mozart] giữ $g_j=1$ qua cả hai lần nhân đôi.
- **Quyết định:** sửa — NT23 (mỗi lần chèn một hàng, mọi trạng thái trung gian), NT30 (trạng thái giữa); vòng 2 hàng 59, 60; vòng 3 hàng 56, 71 (dựng: kiểm đọc được ở 1600×900 và 390 px, nhóm 8 mục theo NT25).

#### `lec12-s04-07` — Ví dụ: băm mở rộng theo khoa, câu hỏi

- **Chức năng:** câu hỏi dự đoán (NT33), bước kế của ví dụ. Mục tiêu: 3. Loại: trạng thái, hình.
- **Hình:** `extendable-hash-step3-slide.svg` (hàng 72): Katz chờ ngoài bảng; nhãn "chứa 2"; ô trống trong thùng còn chỗ; mục 110, 111 đặt ngang thùng chúng trỏ tới; nhãn $g$ màu `term-c`, nhãn $g_j$ màu `term-d`; không tô đường giải.
- **Mặt trang:** "Chèn Katz (1111)." (3); "**Câu hỏi:** bước nào xảy ra?" (6); `ol`: "nhân đôi bảng, $\tC{g}=4$"; "tách thùng, không nhân đôi"; "nối thùng tràn"; "chèn thẳng, thùng còn chỗ" (17).
- **Phương án và hiểu nhầm:** (1) nghĩ mọi lần tách đều nhân đôi bảng; (2) đúng, vì $g_j=2<g=3$; (3) lẫn với băm tĩnh hay với luật dừng; (4) đọc sai sức chứa 2 của thùng.
- **Số đếm:** 26.
- **Nguồn:** Ví dụ 12.18, Hình 24.13–24.14 của DSC.
- **Tổ chức (chỉ ở storyboard):** chọn trong khoảng một phút.
- **Ghi chú diễn giả:** tiền tố 111 trỏ [Srinivasan, El Said]; đếm số mũi tên tới thùng đó trên hình.
- **Quyết định:** thêm — NT33.

#### `lec12-s04-08` — Ví dụ: băm mở rộng theo khoa, chèn Katz

- **Chức năng:** lời giải; kiểm (I2) trên trạng thái mới. Mục tiêu: 3. Loại: trạng thái sau thao tác, hình.
- **Hình:** `extendable-hash-step4-slide.svg`; chở hai thùng mới 110, 111 và nội dung; đường tra Mozart qua mục 001 tới [Mozart]; hai vùng "bộ nhớ" (bảng địa chỉ) và "đĩa" (thùng), làm điểm xuất phát cho `s04-09` (vòng 2 hàng 68); ngoặc mục 000–011 nhãn "2 bit tự do" cạnh đường Mozart (vòng 3 hàng 66); hai thùng mới viền đậm, các thùng giữ vị trí như hình `s04-07` (vòng 3 hàng 65).
- **Mặt trang:**
  - "**Lời giải:** tách thùng, không nhân đôi, vì $\tD{g_j}<\tC{g}$." (9)
  - "Mục 110 và 111 đã có, nên chỉ chia thùng theo bit thứ ba." (14; hàng 74)
  - một khối hiển thị `aligned`: $2^{\tC{3}-\tD{2}}=2\ \to\ 2^{\tC{3}-\tD{3}}=1$; $[\text{Mozart}]:\ 2^{\tC{3}-\tD{1}}=4$; $4+1+1+1+1=8=2^{\tC{3}}$ (cả bảng vẫn 8 mục, vòng 3 hàng 65; bỏ nhãn "Kiểm (I2)", G10)
- **Số đếm:** 9 + 14 = 23 ≤ 30.
- **Nguồn:** Ví dụ 12.18.
- **Ghi chú diễn giả:** 110 nhận El Said (1100), 111 nhận Srinivasan (1111), cả hai $g_j=3$; thử lại: mục 111 trỏ [Srinivasan, Katz]; năm bản ghi còn lại: Califieri, Singh, Crick chèn thẳng; Brandt cùng giá trị băm với hai bản ghi Comp. Sci. nên luật dừng nối thùng tràn; Kim tách [Mozart, Crick] không nhân đôi.
- **Quyết định:** sửa — NT33 (lời giải trang kế), NT23; vòng 2 hàng 68 (chỉ hình); vòng 3 hàng 65, 66.

#### `lec12-s04-09` — Ý tưởng chứng minh: bất biến của băm mở rộng

- **Chức năng:** vì sao tra cứu theo $g$ bit đầu luôn tới đúng thùng; trả lời câu hỏi của mạch (NT13, G11, G17, hàng 75). Mục tiêu: 3. Loại: chứng minh.
- **Mặt trang:**
  - `ol` bốn bước của quy nạp: "Khởi tạo: thùng rỗng." (4); "Chèn: tiền tố khớp." (4); "Nhân đôi: giữ đích trỏ." (5); "Tách: mục, bản ghi theo cùng bit." (7) (hai ý của quy nạp lên mặt trang, vòng 3 hàng 67)
  - hiển thị cho (I1) ở bước tách: $g_j<g\ \Rightarrow\ g_j+1\le g$ (vòng 3 hàng 67; không đếm)
  - "**Kết luận:** (I1)–(I3) luôn đúng, nên tra bảng chỉ đúng thùng." (11; "tra bảng" theo $g$ bit đầu như `s04-03`, `s04-04`)
  - "Thùng không tràn, bảng trong bộ nhớ: 1 khối." (9; giả thiết của Mệnh đề 12.30, vòng 2 hàng 69)
- **Số đếm:** 20 + 11 + 9 = 40 ≤ 40.
- **Nguồn:** Mệnh đề 12.29, chứng minh; Mệnh đề 12.30.
- **Ghi chú diễn giả (tới 250):** quy nạp theo số bước, từ $g=0$, một mục, một thùng rỗng; tách thùng chạy khi $g_j<g$, nên theo (I2) có $2^{g-g_j}\ge2$ mục liên tiếp; nửa đầu có bit thứ $g_j+1$ bằng 0, nửa sau bằng 1; sau bước, mỗi thùng có $2^{g-g_j-1}$ mục; mỗi bản ghi đặt theo bit của nó, nên (I3) đúng; hệ quả: bản ghi khóa $v$ nằm trong thùng (hay chuỗi tràn của nó) mà mục $g$ bit đầu của $h(v)$ trỏ tới; bảng địa chỉ giữ trong bộ nhớ, nên tra cứu đọc 1 khối khi thùng không tràn; bước tách chia cả mục lẫn bản ghi theo cùng bit thứ $g_j+1$, bước nhân đôi giữ đích trỏ của mỗi mục cũ ở hai mục mới (vòng 2 hàng 70); hỏi miệng trên hình trang trước: sau Katz, (I2) cho [Mozart] 4 mục 000–011; (I3): Mozart 0011 có bit đầu 0 (vòng 3 hàng 67).
- **Quyết định:** sửa — NT6 (kết quả chính, 4 bước), NT13; vòng 2 hàng 69, 70; vòng 3 hàng 67. Kết luận giữ đủ nghĩa "tra bảng chỉ đúng thùng" thay cho bản bỏ "của $h(v)$" của bảng phân loại, để không bớt nội dung.

### Mạch 5 — Bitmap Index và chỉ mục đảo (`#/5`, `lec-12-topic-12` … `-14`)

Câu hỏi của mạch (hàng 79): kết hợp tập kết quả của nhiều điều kiện hay nhiều từ khóa thế nào mà không đọc lại bản ghi? Câu hỏi có trên `s05-01` (tiêu đề khẳng định nêu vấn đề, NT13); câu trả lời ở `s05-09` (bài toán tổng quát của hai phép trộn, G18). Ví dụ của mạch: ba truy vấn bitmap trên bảng giảng viên (Ví dụ 12.21), câu (a), (b) đủ bước trên `s05-02`, `s05-03`; câu (c) thành bảng bit của `s05-04`. Ví dụ 12.19 (Finance và lương 80 000) là bảng bit mở mạch; ba tài liệu (Ví dụ 12.22, 12.23) là dữ kiện, hình vết và dòng thay số của phép trộn.

Bảng bit (hàng 81): mỗi bit một ô, tiêu đề cột là số bản ghi 1–12, vạch đứng sau mỗi 3 cột (ranh giới khối, $f_r=3$), cột giữ nguyên vị trí qua `s05-01` … `s05-04`; kiểm 13 cột ở 390 px (dự phòng: chuỗi bit đơn cách nhóm ba).

Bitmap đã tính lại (bản ghi 1–12 theo `ID`): Comp. Sci. `100000100010`; Physics `000101000000`; Finance `010000001000`; lương từ 80 000 `010101001011`; lương đúng 80 000 `000000001001`. (a) OR `100101100010` (1, 4, 6, 7, 11); (b) AND `000101000010` (4, 6, 11: Einstein, Gold, Brandt); (c) $E$ sau khi xóa bản ghi 4 `111011111111`, bù Comp. Sci. `011111011101`, AND `011011011101`, 8 bản ghi.

#### `lec12-s05-00` — 5. Bitmap Index và chỉ mục đảo (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5." + "Bitmap Index và chỉ mục đảo"; dòng dẫn (vòng 2 hàng 74, câu trần thuật NT12): "Mỗi chỉ mục trả một tập số bản ghi; bitmap và danh sách đảo kết hợp các tập đó trước khi đọc bản ghi." (24 ≤ 25; nối với mạch 4, vòng 3 hàng 88); từ khóa: "bitmap · bitmap tồn tại · chỉ mục đảo · trộn danh sách".
- **Ghi chú diễn giả:** kế thừa: ví dụ dùng hai chỉ mục riêng, theo khoa và theo lương (B+-Tree hay chỉ mục băm), mỗi chỉ mục trả tập con trỏ cho một điều kiện; nhiều điều kiện thì phải kết hợp các tập đó (vòng 1 hàng 79; vòng 3 hàng 89); mạch dùng một hàng bit cho mỗi giá trị và một danh sách đã xếp cho mỗi từ khóa; trao cho mạch 6 hai cấu trúc với giả thiết của chúng (ít giá trị; danh sách lưu liền nhau).
- **Quyết định:** sửa — NT12; vòng 2 hàng 74; vòng 3 hàng 88, 89.

#### `lec12-s05-01` — Hai điều kiện thành một phép AND trên bitmap

- **Chức năng (NT29):** câu hỏi của mạch (NT13); tình huống bằng bảng bit (G25, hàng 80) và định nghĩa đủ điều kiện (G6). Mục tiêu: 4. Loại: định nghĩa, bảng bit.
- **Tiêu đề:** câu khẳng định 11 âm tiết nêu vấn đề của mạch (NT13, E1 = B). G25 đề nghị tiêu đề cụm danh từ "Bitmap và Bitmap Index"; giữ câu khẳng định vì NT13 cần câu nêu vấn đề ở trang nội dung đầu (lệch NT16 có chủ đích, mục 12).
- **Mặt trang:**
  - bảng bit, tiêu đề cột trống rồi 1–12: "Finance (2, 9)" `0 1 0 0 0 0 0 0 1 0 0 0`; "lương = 80 000 (9, 12)" `0 0 0 0 0 0 0 0 1 0 0 1`; "AND" `0 0 0 0 0 0 0 0 1 0 0 0`; dòng chân bảng "Singh" dưới cột 9 (4; bit và số trong ô không tính). Cột 9 tô nền nhạt và viền đậm, cột 2 và 12 viền nhạt (vòng 3 hàng 80). Số bản ghi trong nhãn hàng (vòng 2 hàng 75) và dấu "=" (vòng 2 hàng 77, phân biệt với "lương từ 80 000" của `s05-02`) nối bảng bit với tập bản ghi.
  - `div.box` "**Định nghĩa.** Bản ghi đánh số liên tiếp $1,\ldots,n_r$. Bit $j$ của bitmap $B_a$ bằng 1 khi và chỉ khi bản ghi $j$ tồn tại, có thuộc tính $A=a$." (29; hai câu 7 và 20, LINE20 trong hộp)
  - "Bitmap Index (chỉ mục bitmap): mọi $B_a$." (7)
- **Số đếm:** 4 + 29 + 7 = 40 ≤ 40.
- **Nguồn:** Ví dụ 12.19, Định nghĩa 12.32.
- **Ghi chú diễn giả:** Finance gồm bản ghi 2, 9; lương đúng 80 000 gồm bản ghi 9, 12; AND chỉ còn bản ghi 9 (Singh); số thứ tự cho số khối và vị trí trong khối, nên chỉ đọc khối chứa bản ghi 9; hai chỉ mục thông thường phải lấy hai tập con trỏ rồi giao; "tồn tại" là lý do phép NOT ở trang sau cần bitmap tồn tại; biến thể một bit cho mỗi khối hỏng: Comp. Sci. AND lương từ 80 000 trên khối cho `1011`, ba khối, trong khi theo bản ghi chỉ còn Brandt.
- **Quyết định:** sửa — G6, G25, vòng 1 hàng 80, 81 (bit thành bảng, định nghĩa đủ điều kiện); vòng 2 hàng 75, 77; vòng 3 hàng 80 (viền cột).

#### `lec12-s05-02` — Ví dụ: ba truy vấn bitmap trên bảng giảng viên

- **Chức năng:** dữ kiện, câu (a), câu hỏi dự đoán (b) (NT33: đòi một con số). Mục tiêu: 4. Loại: bảng bit.
- **Mặt trang:**
  - bảng bit (hàng 82: hàng OR ngay dưới hai hàng khoa), tiêu đề `Bitmap | 1 … 12`: "Comp. Sci." `100000100010`; "Physics" `000101000000`; "(a) OR" `100101100010`; "lương từ 80 000 (lập sẵn)" `010101001011` (10; vòng 3 hàng 82: bitmap theo khoảng đã lập trước; "từ" viết bằng chữ, không thay bằng ký hiệu, NT17)
  - "**Câu hỏi:** (b) thêm điều kiện lương từ 80 000; còn bao nhiêu bản ghi?" (15)
- **Đáp số sai thường gặp (NT33, câu hỏi đòi con số):** 5 (đếm kết quả (a), quên AND); 6 (đếm hàng lương).
- **Số đếm:** 10 + 15 = 25 ≤ 40.
- **Nguồn:** Ví dụ 12.20, 12.21(a).
- **Tổ chức (chỉ ở storyboard):** mỗi sinh viên ghi con số trong khoảng một phút.
- **Ghi chú diễn giả:** (a) là Comp. Sci. OR Physics, OR từng bit cho các bản ghi 1, 4, 6, 7, 11; mỗi vị trí có đúng một bit 1 trong bảy bitmap khoa; cột trái là bản ghi 1.
- **Quyết định:** sửa — NT23, NT33, NT30 (bảng bit); vòng 2 hàng 77 (nhãn hàng); vòng 3 hàng 82.

#### `lec12-s05-03` — Ví dụ: ba truy vấn bitmap trên bảng giảng viên, lời giải (b)

- **Chức năng:** lời giải câu hỏi; truy vấn nhiều điều kiện không đọc bản ghi thừa. Mục tiêu: 4. Loại: bảng bit.
- **Mặt trang:**
  - bảng bit, tiêu đề cột trống rồi 1–12: "(a)" `100101100010`; "lương từ 80 000" `010101001011`; "(b): (a) AND lương" `000101000010`; hàng chân "khối" với 1, 2, 3, 4, mỗi số gộp ba cột (vòng 3 hàng 85) (8)
  - "**Lời giải:** 3 (bit 4, 6, 11)." (7; vòng 2 hàng 79)
  - "**Diễn giải:** đếm bit không đọc bảng; lấy tên chỉ đọc khối 2 và 4." (15; tách đếm khỏi đọc bản ghi, vòng 2 hàng 79; ranh khối là vạch sau mỗi 3 cột)
- **Số đếm:** 8 + 7 + 15 = 30 ≤ 30 ("từ" thay lại "≥" của vòng 2, NT17: +1; hàng "khối": +1).
- **Nguồn:** Ví dụ 12.21(b) và lời giải.
- **Ghi chú diễn giả:** bit 4, 6, 11 là Einstein, Gold, Brandt; đếm số bit 1 cho câu trả lời mà không đọc khối nào; lấy tên thì đọc khối 2 (Einstein, Gold) và khối 4 (Brandt), 2 khối thay cho 4; vạch đứng sau mỗi 3 cột của bảng là ranh giới khối.
- **Quyết định:** sửa — NT33 (lời giải trang kế), NT23; vòng 2 hàng 79; vòng 3 hàng 85 (tên ba giảng viên dưới cột bác: +3, trang 33).

#### `lec12-s05-04` — Thuật toán: phép toán trên bitmap

- **Chức năng:** AND, OR, NOT trên từ máy; vì sao NOT cần bitmap tồn tại, trên bảng bit của câu (c) (G9, hàng 84). Mục tiêu: 4. Loại: thuật toán, bảng bit.
- **Mặt trang:**
  - "Bitmap tồn tại (existence bitmap) $E$: bit 0 ở bản ghi xóa." (12)
  - `ol`: "AND, OR: từng từ máy." (5); "NOT $B_a$: bù từng từ, AND với $E$." (8; $B_a$ thay $X$ chưa định nghĩa, G33)
  - bảng bit, tiêu đề cột trống rồi 1–12 và một cột cuối tiêu đề $\Sigma$ (công thức, đếm 0; vòng 3 hàng 84) ghi tổng số bit 1: "Comp. Sci." `100000100010`; "bù" `011111011101` | 9; "$E$" `111011111111`; "bù AND $E$" `011011011101` | 8; cột 4 tô viền, nhãn dưới cột "Einstein (xóa)" (vòng 2 hàng 80; 7: 5 + 2)
  - "AND với $E$ loại vị trí đã xóa." (8; vòng 2 hàng 80)
- **Số đếm:** 12 + 5 + 8 + 7 + 8 = 40 ≤ 40. Bảng chính xác theo vòng 2 hàng 80 ("Einstein, đã xóa", 3) thành 41: nhãn rút còn "Einstein (xóa)".
- **Nguồn:** Định nghĩa 12.32 ($E$), Thuật toán 12.33, Ví dụ 12.21(c).
- **Ghi chú diễn giả:** Đầu vào: hai bitmap $n_r$ bit chia thành $\lceil n_r/w\rceil$ từ, cùng cách đánh số; tính đúng: phép trên từ máy đúng trên từng vị trí bit; bản ghi bị xóa có bit 0 trong mọi bitmap, thành 1 sau phép bù, nên phải AND với $E$; không AND với $E$ thì Einstein đã xóa bị đếm, 9 thay cho 8; giả thiết: thuộc tính khoa không có giá trị rỗng (NULL); nếu có, phép NOT còn phải loại $B_{\text{null}}$ (Thuật toán 12.33).
- **Quyết định:** sửa — G9 (bảng bit thay dòng chữ), chu trình rút gọn (mục 0); vòng 2 hàng 80; vòng 3 hàng 84.

#### `lec12-s05-05` — Chi phí: phép toán trên bitmap

- **Chức năng:** số phép toán, kích thước, giới hạn của bitmap (G7, hàng 85, 86). Mục tiêu: 4. Loại: bảng chi phí.
- **Công thức trung tâm:** dạng (d); mục 4.
- **Mặt trang:**
  - "**Mô hình:** một phép trên từ máy $w$ bit là một phép toán." (13)
  - bảng `Bước | Số lần | Phép toán mỗi lần | Đóng góp`: "AND, OR trên một từ" | $\lceil n_r/w\rceil$ | 1 | $\lceil n_r/w\rceil$; "NOT: bù rồi AND với $E$" | $\lceil n_r/w\rceil$ | 2 | $2\lceil n_r/w\rceil$ (19)
  - hiển thị `aligned`, $w=32$ trong dòng (G33): $w=32,\ n_r=12:\ \lceil12/32\rceil=1$; $n_r=10\,000=312\cdot32+16:\ \lceil10\,000/32\rceil=313$; $\text{NOT}:\ 2\cdot313=626$ (vòng 2 hàng 82)
  - "**Trực quan.** Mỗi phép xử lý tối đa $w$ vị trí." (11; vị trí bit, kể cả vị trí đã xóa; vòng 3 hàng 86)
  - "**Lưu ý:** $m$ bản ghi khớp: danh sách định danh 64 bit gọn hơn khi $64m<n_r$." (16; nhắc nghĩa $m$, G33) và hiển thị `aligned` (dòng thay số NT31 của $64m<n_r$ với $n_r$ của ghi chú; A4 phương án (a)): $n_r=10\,000:\ m\le156$; $m=10:\ 640<10\,000$; $m=1\,000:\ 64\,000>10\,000$ (không đếm; vẫn hai khối hiển thị, DISP3)
- **Số đếm:** 13 + 19 + 11 + 16 = 59 ≤ 60 (bảng chi phí, NT-DSFA-7; chữ ngoài bảng 40 ≤ 40; ngoại lệ `SYLL40`). DISP3: hai khối hiển thị.
- **Nguồn:** Mệnh đề 12.34, Thuật toán 12.33 (bước NOT), Nhận xét 12.35.
- **Ghi chú diễn giả:** Bitmap Index trên thuộc tính $n_A$ giá trị dùng $(n_A+1)\,n_r$ bit kể cả $E$; một bitmap của bảng đăng ký học $10\,000/8=1\,250$ byte, vừa một khối; bitmap hợp với thuộc tính ít giá trị, mỗi giá trị khớp nhiều bản ghi; $10\,000/64=156{,}25$, nên từ khóa xuất hiện ở nhiều nhất 156 trong $10\,000$ tài liệu thì danh sách định danh gọn hơn.
- **Quyết định:** sửa — G7 (NOT tốn 2 phép mỗi từ), NT-DSFA-3, NT31; giới hạn tạo nhu cầu chỉ mục đảo (NT13); vòng 2 hàng 82; vòng 3 hàng 86. Ví dụ dung lượng $m=10$, $m=1\,000$: điều phối viên nhận A4 phương án (a) (mục 14 điểm 6).

#### `lec12-s05-06` — Chỉ mục đảo

- **Chức năng:** cấu trúc cho truy vấn từ khóa; cùng dữ kiện hai cách lưu (hàng 87). Mục tiêu: 4. Loại: định nghĩa, bảng.
- **Tiêu đề:** cụm danh từ, không tiền tố (G32).
- **Mặt trang:**
  - "**Định nghĩa.** Chỉ mục đảo (inverted index) gán mỗi từ $x$ một danh sách đảo (inverted list) $L(x)$." (18; G3, G37)
  - "$L(x)$: định danh các tài liệu chứa $x$, tăng nghiêm ngặt." (11)
  - bảng `Tài liệu | Từ`: 1 | data clean; 2 | data base; 3 | clean base (9), bên trái; bên phải một khối `aligned` (vòng 2 hàng 83), mỗi danh sách một hàng, căn theo dấu "="; `data`, $[1,2]$ và hai bit 1 của $B_{\text{data}}$ cùng một kiểu nhấn (vòng 3 hàng 87): $L(\text{data})=[1,2]$; $L(\text{clean})=[1,3]$; $L(\text{base})=[2,3]$; và ngay dưới $L(\text{data})$ hàng $B_{\text{data}}=110$
- **Số đếm:** 18 + 11 + 9 = 38 ≤ 40; DISP3: một khối hiển thị.
- **Nguồn:** Định nghĩa 12.36, Ví dụ 12.22, Bài tập 10.13 của DSC.
- **Ghi chú diễn giả:** mỗi từ được tra trong một từ điển, chẳng hạn một B+-Tree theo từ khóa; bitmap lưu một bit cho mọi tài liệu, danh sách chỉ lưu định danh của tài liệu chứa từ; phản ví dụ: ghi $L(\text{data})=[2,1]$ thì phép giao với $[1,3]$ trả rỗng thay cho $\{1\}$; ba tài liệu chỉ để chạy tay: ở cỡ này bitmap 3 bit gọn hơn danh sách hai định danh 64 bit, danh sách lợi khi $64m<n_r$ (vòng 3 hàng 77).
- **Quyết định:** sửa — G3 (LINE20), vòng 1 hàng 87; vòng 2 hàng 83; vòng 3 hàng 77 (ghi chú diễn giả), 87; dòng AND, OR, AND NOT chuyển sang ghi chú diễn giả `s05-07`.

#### `lec12-s05-07` — Thuật toán: giao hai danh sách đảo

- **Chức năng:** phép giao bằng hai con trỏ. Mục tiêu: 4. Loại: quá trình, hình.
- **Tiêu đề:** nêu đúng phép giao (vòng 2 hàng 84); "trộn" giữ ở câu "Như bước trộn của sắp xếp trộn."
- **Hình:** `posting-merge-slide.svg` (vòng 1 hàng 88); vết data AND clean: khung 1 hai con trỏ ở phần tử đầu của hai danh sách, nhãn "bằng: xuất, tiến cả hai" (5); khung 2 "2 < 3: tiến $i$", "bên kia đã tới 3" (5); khung 3 "một bên hết: dừng" (5); ô kết quả cố định ở cùng vị trí mọi khung, kết quả {1}; phần đã xét làm mờ; 2 phép so (vòng 3 hàng 72, phần hình). Mọi nhãn ≤ 5 âm tiết, để không bị đếm (NT17; vòng 2 hàng 85).
- **Mặt trang:** (mỗi nhãn một `<p>`, G16)
  - "Như bước trộn của sắp xếp trộn." (7)
  - "**Đầu vào:** $L_1$, $L_2$ tăng." (5)
  - "**Đầu ra:** $L_1\cap L_2$." (3)
  - `ol`: "Bằng nhau: xuất, tăng $i$, $j$." (6); "Khác nhau: tăng con trỏ ở số nhỏ hơn." (9)
- **Số đếm:** 7 + 5 + 3 + 6 + 9 = 30 ≤ 30 (nhãn hình không đếm).
- **Nguồn:** Thuật toán 12.37, Ví dụ 12.23.
- **Ghi chú diễn giả:** AND, OR, AND NOT ứng với $\cap$, $\cup$, $\setminus$; với $\cup$ xuất cả phần tử nhỏ hơn và phần còn lại; với $\setminus$ xuất phần tử của $L_1$ nhỏ hơn và phần còn lại của $L_1$; data OR base cho {1, 2, 3}; data AND NOT clean cho {2}.
- **Quyết định:** sửa — NT30 (quá trình bằng chuỗi khung); vòng 2 hàng 84, 85; vòng 3 hàng 72 (chỉ hình).

#### `lec12-s05-08` — Bất biến và chi phí của phép trộn

- **Chức năng:** bất biến đủ hai phần, số lần so và thời gian đọc (G26, hàng 90, 91). Mục tiêu: 4. Loại: kết quả, công thức.
- **Tiêu đề:** cụm danh từ, không ghép hai tiền tố (G32).
- **Công thức trung tâm:** dạng (b); mục 4.
- **Mặt trang:**
  - "**Bất biến:** số đã qua nhỏ hơn hai số đang chỉ; đã xuất đúng các số chung đã qua." (19; 17 sau nhãn, LINE20; đủ hai chiều đúng và đủ, gần (i), (ii) của Mệnh đề 12.38; vòng 3 hàng 73)
  - "Số lần so:" (3) và hiển thị `aligned` $\le|L_1|+|L_2|$; $\text{data},\ \text{clean}:\ 2\le2+2$ (vòng 2 hàng 87)
  - "**Trực quan.** Mỗi danh sách liền nhau: một lần định vị." (11; nêu giả thiết và hệ số 2 của $2t_S$, G26; vòng 3 hàng 74)
  - hiển thị $\underbrace{\tB{2t_S}}_{(1)}+\underbrace{\tA{(b_1+b_2)\,t_T}}_{(2)}$; `formula-legend` "(1) định vị · (2) truyền $b_1+b_2$ khối" (7; $b_1$, $b_2$ là số khối của hai danh sách, G26)
  - hiển thị (thay số): $b_1=b_2=1:\ \tB{2\cdot4}+\tA{2\cdot0{,}1}=8{,}2\ \text{ms}$
- **Số đếm:** 19 + 3 + 11 + 7 = 40 ≤ 40; ba khối hiển thị (DISP3).
- **Nguồn:** Mệnh đề 12.38 và chứng minh.
- **Ghi chú diễn giả (tới 250):** bất biến đầy đủ: (i) mọi phần tử trước $i$ và trước $j$ nhỏ hơn $\min(L_1[i],L_2[j])$; (ii) chúng đã được xuất khi và chỉ khi thuộc kết quả, mỗi giá trị một lần, theo thứ tự tăng; khởi tạo, duy trì (ba trường hợp), kết thúc; mỗi lần so tăng ít nhất một con trỏ, nên số lần so nhiều nhất $|L_1|+|L_2|$; data AND clean: 2 lần so $\le4$; so trong bộ nhớ, đọc đĩa chỉ ở hai lượt đọc danh sách; chi phí chưa gồm lần tra từ điển để tìm đầu mỗi danh sách; ít nhất $k$ trong $q$ từ khóa dùng đống, làm ở bài tập trên lớp.
- **Quyết định:** sửa — G26, vòng 1 hàng 90, 91, NT31, NT32 (công thức và dòng thay số cùng màu); vòng 2 hàng 86, 87, 88 (ghi chú diễn giả); vòng 3 hàng 73, 74.

#### `lec12-s05-09` — Ít nhất $k$ trong $q$ từ khóa

- **Chức năng:** trả lời câu hỏi của mạch (NT13, G18): bài toán tổng quát của hai phép trộn vừa học; thuật toán dựng ở phần bài tập trên lớp. Mục tiêu: 4. Loại: bài toán, chữ.
- **Mặt trang:**
  - "**Đầu vào:** $L(x_1),\ldots,L(x_q)$; số $k$." (5)
  - "**Đầu ra:** tài liệu chứa ít nhất $k$ trong $q$ từ." (11)
  - "Với $k=q$ là phép AND, với $k=1$ là phép OR." (10; thay dòng câu hỏi chỉ tới Bài tập 12.15, G18)
- **Số đếm:** 5 + 11 + 10 = 26 ≤ 40.
- **Nguồn:** ghi chú §4.3 (Thuật toán 12.39, phần phát biểu bài toán).
- **Ghi chú diễn giả:** $L(x_i)$ là danh sách đảo của từ khóa thứ $i$, xếp tăng như ở trang định nghĩa; trên ba tài liệu với data, clean, base và $k=2$, kết quả là cả ba tài liệu; trộn lần lượt từng danh sách vào một danh sách đếm tốn tới $T(q+1)/2$ phép so khi các danh sách cùng dài, với $T$ là tổng độ dài; Bài tập 12.15 ở phần bài tập trên lớp dựng cách trộn cả $q$ danh sách trong một lượt bằng đống, thay cho trộn lần lượt từng danh sách (câu nối, vòng 3 hàng 79).
- **Quyết định:** sửa — G18; Q4 (§4.3 trong phạm vi bài giảng).

### Mạch 6 — Tổng kết (`#/6`, `lec-12-topic-15`, `-17` … `-20`)

Mạch có 10 trang: thêm `s06-03b` (hàng 102, trang dự phòng thứ hai; hàng 97 bị bác). Phần giảng đúng 55 trang, trần Q7.

Điều kiện dừng của vòng Codex (tác giả, 2026-12-20, nhật ký yêu cầu hàng 48): mạch "Tổng kết" được miễn tiêu chí "Hiểu trực quan thuật toán", vì lượt chấm mạch chỉ thấy mặt trang của mạch này và NT15 cấm nội dung mới trong phần tổng kết. Hai tiêu chí "Liên kết ví dụ–toán" và "Từ lý thuyết đến thuật toán" vẫn phải đạt; vòng 2 nâng chúng bằng dòng thay số đi từ mô hình (`s06-03b`, hàng 91–93) và mốc $m\le6$ (`s06-03`, hàng 94–96).

#### `lec12-s06-00` — 6. Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6." + "Tổng kết"; dòng dẫn: "Mỗi cấu trúc chỉ thay được phép quét khi giả thiết của nó đúng với loại truy vấn." (17); từ khóa (vòng 2 hàng 110): "loại truy vấn · số bản ghi khớp · số khối đọc · giả thiết".
- **Ghi chú diễn giả:** kế thừa bốn cấu trúc của mạch 3–5 với chi phí và giả thiết; mạch đặt chúng cạnh nhau, trả lời câu hỏi trung tâm có điều kiện và giao bài tập; không khái niệm mới.
- **Quyết định:** sửa — NT12, NT15; vòng 2 hàng 110.

#### `lec12-s06-01` — Bảng tổng kết

- **Chức năng:** NT15, bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán` (P4); cột ba ghi nghĩa cạnh công thức (G20, hàng 95). Mục tiêu: 1–4. Loại: bảng.
- **Mặt trang:**

| Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán |
|---|---|---|
| Tìm nhị phân | tệp xếp theo khóa | $\le(\lfloor\log_2 b_r\rfloor+1)(t_S+t_T)$ |
| Cận chiều cao | $n\ge4$, $N\ge2$ | $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ |
| B+-Tree: điểm; khoảng | nút là khối | $(h_i+1)(t_S+t_T)$; $\le h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút |
| B+-Tree: chèn | $n\ge3$ | đọc $h_i$, ghi $\le2h_i+1$ nút |
| Băm mở rộng | chèn theo thuật toán | $2^{g-g_j}$ mục trỏ tới thùng $j$ |
| Bitmap | đánh số liên tiếp | $\lceil n_r/w\rceil$ phép toán |
| Trộn danh sách | danh sách tăng | $\le\lvert L_1\rvert+\lvert L_2\rvert$ lần so |

- **Số đếm:** 12 (tiêu đề cột) + 48 (chữ trong ô) = 60 ≤ 60 (bảng tổng kết; `CELL6` không áp dụng). Hàng "Chi phí đọc" (định nghĩa, không phải kết quả) bỏ; thêm hàng chèn B+-Tree (Mệnh đề 12.21, 12.22; G20); "$\le$" ở hai cận (G4). Tên hàng "B+-Tree: điểm; khoảng" (3 chữ, bằng "B+-Tree: tra cứu") cho biết "+1" thứ nhất là khối bản ghi, "+1" thứ hai là lá cuối (vòng 2 hàng 98).
- **Nguồn:** Tóm tắt chương.
- **Ghi chú diễn giả:** $h_i$ chiều cao; $m$ số khóa khớp của truy vấn khoảng; $n$ bậc của cây, $N$ số khóa, $w$ số bit một từ máy; băm tĩnh đọc $1+c$ khối và cần băm đều; mô hình chi phí $b\,t_T+S\,t_S$ của mạch 2 nằm dưới mọi dòng chi phí; NOT trên bitmap tốn 2 phép mỗi từ.
- **Quyết định:** sửa — G4, G20, vòng 1 hàng 95; vòng 2 hàng 98.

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

- **Số đếm:** 8 (tiêu đề cột) + 52 (chữ trong ô) = 60 ≤ 60 (trang so sánh). Một dạng log trên mọi trang (G34).
- **Nguồn:** §5 (bảng so sánh), Mệnh đề 12.17(b), 12.30, 12.34(b), 12.38, Tóm tắt chương.
- **Ghi chú diễn giả:** trên bảng đăng ký học: quét 44 ms; tìm nhị phân 36,9 ms; B+-Tree 20,5 ms, 8,2 ms khi giữ ba mức trên; băm 4,1 ms khi không tràn; bitmap 2 khối và 313 phép toán cho hai điều kiện trên `semester` và `grade` (313 là số phép toán trong bộ nhớ, khác đơn vị với ms của đĩa; NOT tốn 626); B+-Tree giữ cân bằng khi chèn; chi phí tìm nhị phân và B+-Tree tính khi bộ đệm rỗng; phép trộn chưa gồm lần tra từ điển; thao tác quyết định của từng bảo đảm: quét một lần định vị, tìm nhị phân mỗi vòng bỏ nửa, B+-Tree mọi lá cùng độ sâu, băm $g$ bit đầu chỉ đúng thùng, trộn mỗi lần so tiến một con trỏ (vòng 2 hàng 101, 102); trên SSD ($t_S\approx0{,}09$ ms, $t_T\approx0{,}01$ ms) mốc $m\le6$ của chỉ mục không phân cụm thành $m\le36$.
- **Quyết định:** sửa — P4, NT15, G34, vòng 1 hàng 98; Mục 5 không thành mạch riêng (mục 0). Vòng 2 hàng 101 (ô "Bảo đảm" gọi tên thao tác): áp dụng phương án dự phòng, giữ bảng hiện tại. Năm ô mới thêm 14 chữ; rút cả cột "Đầu vào" (14 chữ) cũng không bù đủ mà không mất điều kiện của chi phí, nên trang vượt 60. Các thao tác đưa vào ghi chú diễn giả.

#### `lec12-s06-03` — Vấn đề trung tâm

- **Chức năng:** trả lời câu hỏi trung tâm có điều kiện (NT15, NT-DSFA-5), có mốc số cho "khi nào quét nhanh hơn" (mục tiêu 5; vòng 2 hàng 95, 96). Mục tiêu: 5. Loại: so sánh, hình.
- **Hình:** `structure-choice-slide.svg` (mới, vòng 1 hàng 100; vòng 2 hàng 94): gốc "loại truy vấn", năm nhánh: "một khóa: B+-Tree, băm", "khoảng: B+-Tree", "nhiều điều kiện: bitmap", "từ khóa: chỉ mục đảo", "khớp nhiều, rải rác" (nhánh quét, 5 âm tiết; vòng 3 hàng 99); dưới mỗi nhánh nhãn giả thiết ≤ 5 âm tiết: băm "bảng trong bộ nhớ", "không tràn"; B+-Tree khoảng "phân cụm hay m nhỏ"; bitmap "ít giá trị"; chỉ mục đảo "danh sách tăng"; quét "đọc liên tiếp"; ≤ 7 phần tử có nhãn mỗi tầng (NT25).
- **Mặt trang (theo thứ tự):**
  - "**Kết luận:** 400 khối, cây 4 mức, đệm rỗng, chỉ mục không phân cụm: từ $m=7$, quét nhanh hơn." (19; 17 sau nhãn, LINE20; nêu đủ dữ kiện để kết luận không đọc thành luật chung, vòng 3 hàng 97)
  - một khối hiển thị `aligned` (vòng 3 hàng 96; không màu, NT32: không có biểu diễn thứ hai trên trang; DISP3: một khối): $m=6:\ (4+6)\cdot4{,}1=41<44$; $m=7:\ (4+7)\cdot4{,}1=45{,}1>44$; $(4+m)\cdot4{,}1\le44\iff m\le6$
- **Số đếm:** 19 ≤ 20 (trang có hình).
- **Nguồn:** §5, Nhận xét 12.19, Tóm tắt chương, Tình huống 12.2.
- **Ghi chú diễn giả:** trên bảng đăng ký học, chỉ mục không phân cụm đọc 4 nút của cây rồi tới $m$ khối bản ghi, tức $4+m$ lần đọc ngẫu nhiên, mỗi lần 4,1 ms; $m=6$: $10\cdot4{,}1=41$ ms $\le44$; $m=7$: $11\cdot4{,}1=45{,}1$ ms $>44$ (Nhận xét 12.19); khi giả thiết "$m$ nhỏ" hỏng (chỉ mục không phân cụm trên `grade`, $m=2\,000$), chỉ mục tốn ít nhất $(4+2\,000)\cdot4{,}1=8\,216{,}4$ ms, chậm hơn quét 44 ms khoảng 187 lần (Tình huống 12.2); băm chỉ đọc 1 khối khi bảng địa chỉ trong bộ nhớ, nên truy vấn một khóa dùng B+-Tree khi bảng không giữ được trong bộ nhớ; cả bảng chỉ 1,6 MB, bộ đệm đủ lớn thì không truy vấn nào đọc đĩa.
- **Quyết định:** sửa — NT15, NT-DSFA-5, vòng 1 hàng 100; vòng 2 hàng 94, 95, 96; vòng 3 hàng 96, 97, 99; hình cho mạch 6 (`STRANDFIG`). Con số 100 truy vấn ở `s06-03b`. Hình phụ 41 / 45,1 ms (hàng 98) bác.

#### `lec12-s06-03b` — B+-Tree có bộ đệm đáp ứng 100 truy vấn mỗi giây

- **Chức năng:** nhắc con số mở đầu và trả lời nó bằng số, đi từ mô hình chi phí (NT-DSFA-5; vòng 1 hàng 101, 102; vòng 2 hàng 91–93). Mục tiêu: 5. Loại: so sánh, hình.
- **Tiêu đề:** câu khẳng định 14 âm tiết (NT16, E1 = B).
- **Hình:** `throughput-bars-slide.svg` (mới; vòng 2 hàng 12, 91): bên phải đường tìm năm đối tượng (gốc, hai nút trong, lá, khối bản ghi), khung "bộ nhớ" quanh ba mức trên, ngoặc "4 mức" quanh gốc tới lá (khối bản ghi nằm ngoài ngoặc này), ngoặc "5 khối" bên cạnh cả đường, tức $h_i+1$ (vòng 3 hàng 100), và "2 khối" bên cạnh lá và khối bản ghi; bên trái ba thanh ngang cùng tỉ lệ, nhóm thanh có nhãn "thời gian đọc đĩa" (mô hình không tính thời gian CPU; vòng 3 hàng 102), nhãn "quét", "cây, đệm rỗng", "giữ ba mức" và thời gian một giây truy vấn "4 400 ms", "2 050 ms", "820 ms"; vạch dọc "1 giây", phần thanh vượt 1 000 ms gạch chéo; mỗi nhãn ≤ 5 âm tiết.
- **Mặt trang:**
  - "Giữ ba mức trên trong bộ nhớ, mỗi truy vấn chỉ đọc lá và khối bản ghi." (17; vòng 2 hàng 93)
  - hiển thị `aligned` (vòng 2 hàng 92; số hạng cùng màu với mô hình của mạch 2, NT32): $100(\tB{4}+400\cdot\tA{0{,}1})=4\,400$; $100\cdot5(\tB{4}+\tA{0{,}1})=2\,050$; $100\cdot2(\tB{4}+\tA{0{,}1})=820<1\,000\ \ (\text{ms})$
- **Số đếm:** 17 ≤ 20 (nhãn hình ≤ 5 âm tiết không đếm).
- **Nguồn:** Tình huống 12.1, Nhận xét 12.18.
- **Ghi chú diễn giả:** cây của bảng đăng ký học cao $h_i=4$: gốc, hai nút trong, lá, rồi khối bản ghi, 5 lần đọc ngẫu nhiên, $5\cdot4{,}1=20{,}5$ ms, 100 truy vấn 2 050 ms vẫn vượt một giây; giữ ba mức trên thì còn lá và khối bản ghi, $2\cdot4{,}1=8{,}2$ ms, 820 ms; ba mức trên của cây bậc 20 có tối đa $1+20+400=421$ nút, vừa bộ đệm; băm theo khóa chính đọc 1 khối, 4,1 ms, 100 truy vấn 410 ms, cũng đáp ứng; cây còn trả lời được truy vấn khoảng (vòng 3 hàng 118, phần ghi chú diễn giả).
- **Quyết định:** sửa — vòng 1 hàng 102 (quyết định của tác giả và điều phối viên, 2026-12-20; trang dự phòng thứ hai); vòng 2 hàng 12, 91, 92, 93; vòng 3 hàng 100, 102 (chỉ hình), 118 (ghi chú diễn giả).

#### `lec12-s06-04` — Bài tập: phép chọn có phủ định

- **Chức năng:** bài tập tổng hợp từ `exercises.md` (NT15, NT-DSFA-10), không trùng recitation. Mục tiêu: 1, 2, 5. Loại: đề bài.
- **Mặt trang:**
  - "Quan hệ `branch`(`branch_name`, `branch_city`, `assets`), khóa chính `branch_name`." (8)
  - "Chỉ có một B+-Tree trên `branch_city`; chuỗi so theo thứ tự từ điển." (13)
  - "**Câu hỏi (Bài tập 12.16):** liệt kê các cách thực hiện mỗi phép chọn:" (14; số hiệu theo NT24, G21)
  - `ol`: "(a) $\neg(\texttt{branch\_city}<\text{"Brooklyn"})$"; "(b) $\neg(\texttt{branch\_city}=\text{"Brooklyn"})$" (4)
- **Số đếm:** 39 ≤ 60 (đề bài sách, không có "Lời giải:").
- **Nguồn:** Bài tập 12.16 (DSC Chương 15, Practice Exercises 15.6(a)(b), tr. 737). Không ghi nguồn trên mặt trang (NT-DSFA-8).
- **Ghi chú diễn giả:** gợi ý của `exercises.md`: viết mỗi điều kiện phủ định thành một hay hai điều kiện khoảng, rồi so chi phí quét với chi phí qua chỉ mục; giả thiết `branch_city` không có giá trị rỗng (NULL), nếu không thì phủ định còn loại các bản ghi rỗng (vòng 2 hàng 106); nguồn bài sách.
- **Quyết định:** sửa — NT15, NT24 (G21); vòng 2 hàng 106 (ghi chú diễn giả).

#### `lec12-s06-05` — Bài tập: phép chọn có phủ định, lời giải

- **Chức năng:** lời giải trên mặt trang (NT15), có điều kiện đúng như `exercises.md` (G22, hàng 103, 106). Mục tiêu: 5. Loại: so sánh, bảng.
- **Mặt trang:**
  - "**Lời giải:**" (2)
  - bảng `Câu | Tương đương | Cách | Chọn` (mỗi ô ≤ 6 chữ): (a) | $\texttt{branch\_city}\ge\text{"Brooklyn"}$ | "quét; tìm khoảng" | "phân cụm hay $m$ nhỏ: chỉ mục" (G22: "hay"); (b) | $\texttt{branch\_city}<\text{"Brooklyn"}\lor\texttt{branch\_city}>\text{"Brooklyn"}$ | "quét; tìm hai khoảng" | "thường quét" (22; vòng 3 hàng 109, 110: hợp hai khoảng viết thành công thức, đếm 0; "thường quét" khớp câu của `exercises.md`). Điều kiện: `formula_overflow.py` ở 390 px không cuộn ô (b); nếu cuộn, ô (b) giữ "hai khoảng" và "quét" (trang 40)
  - "(b) quét hợp lý, trừ khi chỉ mục phân cụm và Brooklyn chiếm nhiều khối." (15; đúng câu của `exercises.md`, vòng 2 hàng 105)
- **Số đếm:** 2 + 22 + 15 = 39 ≤ 40 (40 nếu dùng phương án dự phòng).
- **Nguồn:** lời giải Bài tập 12.16.
- **Ghi chú diễn giả (tới 250):** `branch_city` không duy nhất nên cây dùng khóa ghép với thuộc tính phân biệt; (a) qua cây đọc tối đa $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ nút, cộng $t_S+b\,t_T$ khi phân cụm hay tới $m(t_S+t_T)$ khi không; chỉ mục không phân cụm với $m$ lớn thì quét rẻ hơn (Tình huống 12.2, hàng 103); (b) khớp $m=n_r-m_{\mathrm B}$ bản ghi, thường gần $n_r$; chỉ mục phân cụm chỉ lợi khi $b_{\mathrm B}\,t_T>t_S+h_i(t_S+t_T)$, trên bảng đăng ký học cần $b_{\mathrm B}>204$ khối Brooklyn, hơn nửa bảng; kiểm biên $m_{\mathrm B}=0$.
- **Quyết định:** sửa — G22, vòng 1 hàng 103, 106; vòng 2 hàng 105; vòng 3 hàng 109, 110.

#### `lec12-s06-06` — Câu hỏi tự kiểm tra

- **Mặt trang:** "**Câu hỏi:** trả lời và nêu kết quả đã dùng." (10); `ol`: "Vì sao tìm nhị phân đọc tối đa 9 trong 400 khối?" (12; hàng 107, câu 1 hỏi "vì sao"); "B+-Tree bậc 6, 20 khóa: tối đa mấy mức?" (9); "NOT trên bitmap vì sao phải AND với $E$?" (9).
- **Mục tiêu:** 1, 2, 4. **Số đếm:** 10 + 12 + 9 + 9 = 40 ≤ 40.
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
- **Mục tiêu:** tất cả. **Số đếm:** 3 + 28 + 8 + 6 = 45 ≤ 60.
- **Ghi chú diễn giả:** 12.1–12.4 nằm trong ghi chú; 12.16 có lời giải trên trang trước; 12.9, 12.11, 12.13, 12.15 làm ở phần bài tập trên lớp.
- **Quyết định:** sửa — NT15, BT-DSFA-11, G40.

#### `lec12-s06-08` — Tài liệu tham khảo

- **Mặt trang:** `ul`: Silberschatz, A., Korth, H. F., Sudarshan, S. (2019). *Database System Concepts*, ấn bản 7, McGraw-Hill: §12.3, §13.2–13.5, §14.1–14.5, §14.9, §15.2–15.5, §24.3, §24.5. Cormen, T. H., Leiserson, C. E., Rivest, R. L., Stein, C. (2022). *Introduction to Algorithms*, ấn bản 4, MIT Press: Chương 2, 18. Liên kết "Ghi chú bài giảng" qua trình xem. Dòng nối (NT15, G19): "Bài 13: sắp xếp ngoài bộ nhớ và phép kết nối." (11)
- **Số đếm:** 22 + 23 + 4 + 11 = 60 ≤ 60 (trang tài liệu tham khảo; `LINE20` không áp dụng).
- **Ghi chú diễn giả:** Bài 13 dùng cùng mô hình chi phí $b\,t_T+S\,t_S$ cho sắp xếp ngoài bộ nhớ và phép kết nối.
- **Quyết định:** sửa — NT15 (G19: thêm dòng nối sang bài sau, NT15 cụ thể hơn NT9).

### Mạch 7 — Bài tập trên lớp (recitation, `<section>` ngoài riêng sau "Tổng kết", `#/7`)

Ghi chú diễn giả của mọi trang recitation chỉ gồm gợi ý, lời giải, nhầm lẫn dễ gặp và nguồn bài sách (NT-DSFA-12). Nguồn sách ở ghi chú diễn giả; mặt trang đề bài ghi số hiệu "Bài tập 12.k" trong dòng "**Câu hỏi (Bài tập 12.k):**" (NT24, G21; NT-DSFA-8 cho phép nguồn ở ghi chú). Lời giải khớp `exercises.md` (BT-DSFA-11).

**Ngoại lệ số trang (Q7, NT-DSFA-11):** recitation Bài 12 có 12 trang (trang tiêu đề mạch và 11 trang nội dung), trên khoảng 6–10 trang. Tác giả cho phép riêng Bài 12 (2026-12-20, nhật ký yêu cầu hàng 47; hàng 118 của bảng phân loại): tách lời giải Bài tập 12.11 (`s07-05`, `s07-05b`) và 12.15 (`s07-09`, `s07-09b`) để mặt trang có đủ mã băm, các mục của thư mục, bất biến và ba lượt đống. Thời lượng vẫn 60 phút.

#### `lec12-s07-00` — 7. Bài tập trên lớp (trang tiêu đề mạch)

- **Mặt trang:** "7." + "Bài tập trên lớp"; dòng dẫn (vòng 3 hàng 120, câu trần thuật NT12, bao cả bốn bài): "Bốn bài chạy tay giúp kiểm tra cách chỉ mục tổ chức dữ liệu và tìm đúng kết quả truy vấn." (21 ≤ 25); từ khóa: "dựng B+-Tree · tách thùng · bitmap theo khoảng · ít nhất k trong q".
- **Ghi chú diễn giả:** bốn bài dùng Thuật toán 12.20, 12.28, 12.33 và đống của Bài 10: B+-Tree và băm mở rộng khi chèn mười khóa, Bitmap Index theo khoảng lương, trộn $q$ danh sách bằng đống; bài cuối dựng thuật toán chưa giảng.
- **Quyết định:** sửa — NT-DSFA-4, NT-DSFA-10; vòng 2 hàng 114; vòng 3 hàng 120.

#### `lec12-s07-01` — Bài tập: dựng B+-Tree bậc 4

- **Mặt trang:** "B+-Tree rỗng, mỗi nút tối đa $n=4$ con trỏ." (9); "**Quy ước:** lá tối đa 3 khóa." (7; hệ quả của Định nghĩa 12.13 với $n=4$, không đổi dữ kiện sách; vòng 2 hàng 115, điều phối viên nhận); "Chèn lần lượt 2, 3, 5, 7, 11, 17, 19, 23, 29, 31." (13; tách dòng vì LINE20); "**Câu hỏi (Bài tập 12.9):**" (5); `ol`: "(a) dựng cây sau mười khóa, ghi cây sau mỗi lần tách nút;" (13); "(b) chèn 9; (c) chèn tiếp 10; (d) chèn tiếp 8." (11).
- **Mục tiêu:** 2. **Số đếm:** 9 + 7 + 13 + 5 + 13 + 11 = 58 ≤ 60 (đề bài sách). Hình lá [2 | 3 | 5] không thêm (FIG30, vòng 2 hàng 115).
- **Ghi chú diễn giả:** nguồn: Silberschatz và cộng sự 2019, bài 14.3(a), 14.4(a)–(c), tr. 679–680; gợi ý: mỗi khóa mới lớn hơn mọi khóa đã có nên luôn vào lá cuối; lá có $n-1=3$ khóa thì đầy; nhầm lẫn: chép khóa lên khi tách nút trong (đúng là chuyển lên).
- **Quyết định:** sửa — Bài tập 12.9; NT24 (G21): dòng nguồn trên mặt trang thay bằng số hiệu; vòng 2 hàng 115.

#### `lec12-s07-02` — Bài tập: dựng B+-Tree bậc 4, lời giải (a)

- **Hình:** `recit-bplus-a-slide.svg` (vòng 2 hàng 116; vòng 3 hàng 123): khung trái gốc tạm (khóa 5, 11, 19, 29, con trỏ $P_1,\ldots,P_5$), nhãn "5 con, tối đa 4"; ngoặc $P_1$–$P_3$ và $P_4$, $P_5$ với nhãn "3 trái, 2 phải", vạch chia qua 19; khung phải "sau tách": [5 | 11], [29], gốc mới [19]; 29 nét đứt, nhãn "chép 29" ở lá; 19 nét liền, nhãn "chuyển 19" ở gốc (vòng 1 hàng 112); năm nhãn, mỗi nhãn ≤ 5 âm tiết (NT25).
- **Mặt trang:** "**Lời giải:**" và bảng `Chèn | Tách | Khóa lên cha | Gốc sau khi chèn` (hàng 112): 7 | [2, 3], [5, 7] | 5 | [5]; 17 | [5, 7], [11, 17] | 11 | [5 \| 11]; 23 | [11, 17], [19, 23] | 19 | [5 \| 11 \| 19]; 31 | [19, 23], [29, 31] | 29; 19 chuyển lên | [19].
- **Mục tiêu:** 2. **Số đếm:** 2 + 9 (tiêu đề cột) + 2 = 13 ≤ 30.
- **Ghi chú diễn giả (tới 250):** khi chèn 31, gốc tạm có con trỏ $P_1,\ldots,P_5$ và khóa 5, 11, 19, 29; $t=\lceil5/2\rceil=3$: nút trái [5 | 11], nút phải [29], khóa 19 chuyển lên gốc mới; kiểm: mỗi lá 2 khóa, đúng Bài tập 12.2.
- **Quyết định:** sửa — Bài tập 12.9(a), vòng 1 hàng 112; vòng 2 hàng 116, vòng 3 hàng 123 (chỉ hình).

#### `lec12-s07-03` — Bài tập: dựng B+-Tree bậc 4, lời giải (b)–(d)

- **Hình:** `recit-bplus-d-slide.svg`; cây sau câu (d), đường tìm 8 qua mốc 9 của nút [5 | 9 | 11], nhãn khoảng ở hai nhánh kề mốc 9: $[5,9)$, $[9,11)$ (vòng 1 hàng 114, vòng 2 hàng 117, vòng 3 hàng 125; đủ bốn khoảng chỉ khi hình còn ≤ 7 phần tử có nhãn); chở trạng thái lá sau tách ở (c).
- **Mặt trang:** "**Lời giải:**" (2; G21); `ol`: "(b) 9 vào lá [5, 7], không tách." (8); "(c) 10: lá [5, 7, 9] tách; cha nhận 9." (10); "(d) $8<9$: vào lá [5, 7], không tách." (8; vòng 2 hàng 117: phép so quyết định nhánh).
- **Mục tiêu:** 2. **Số đếm:** 2 + 8 + 10 + 8 = 28 ≤ 30 (số ngoài bảng được đếm).
- **Ghi chú diễn giả:** (c) lá tạm [5, 7, 9, 10] tách thành [5, 7], [9, 10]; lá cũ giữ $\lceil4/2\rceil=2$ khóa, 9 chép lên, cha [5 | 9 | 11] có 4 con, không vượt $n$; (d) 8 thuộc $[5,9)$; kiểm cây cuối: chuỗi lá 2, 3, 5, 7, 8, 9, 10, 11, 17, 19, 23, 29, 31; $h_i=3\le\lceil\log_2 13\rceil=4$.
- **Quyết định:** sửa — Bài tập 12.9(b)–(d), G21, vòng 1 hàng 114; vòng 2 hàng 117; vòng 3 hàng 125 (mô tả hình).

#### `lec12-s07-04` — Bài tập: băm mở rộng cho mười khóa

- **Mặt trang:** bảng một hàng `Khóa | 2 | 3 | 5 | 7 | 11 | 17 | 19 | 23 | 29 | 31` (1; số trong ô không đếm, như G2 ở `s07-06`; vòng 3 hàng 127); "$h(x)=x\bmod8$ viết 3 bit, bắt đầu $g=0$; thùng chứa 3 bản ghi." (12); "**Quy ước:** tra $g$ bit đầu; thùng đầy, $g_j=3$: nối thùng tràn." (12; vòng 3 hàng 126: luật dừng chỉ chạy khi thùng đầy, vì bước 2 của Thuật toán 12.28 chèn khi còn chỗ; sau 19, C có $g_C=3$ mà chỉ chứa [2]; khớp quy ước "kiểm luật dừng dùng $g_j=3$" của `exercises.md` 12.11; vòng 3 hàng 127: quy ước tiền tố); "**Câu hỏi (Bài tập 12.11):**" (5; G21); `ol`: "(a) tính $h(x)$ của mười khóa;" (6); "(b) chèn lần lượt; sau mỗi lần tách, ghi $g$, các mục, nội dung, $g_j$ từng thùng;" (17); "(c) ghi cấu trúc cuối." (5). Bảy dòng (≤ 8).
- **Mục tiêu:** 3. **Số đếm:** 1 + 12 + 12 + 5 + 6 + 17 + 5 = 58 ≤ 60 (đề bài sách).
- **Ghi chú diễn giả:** nguồn: Silberschatz và cộng sự 2019, bài 24.6, tr. 1205; gợi ý: viết $h(x)$ thành 3 bit trước; nhầm lẫn: nhân đôi bảng khi $g_j<g$.
- **Quyết định:** sửa — Bài tập 12.11, G21; vòng 2 hàng 118; vòng 3 hàng 126, 127.

#### `lec12-s07-05` — Bài tập: băm mở rộng cho mười khóa, lời giải (1)

- **Chức năng:** câu (a) và các lần tách có nhân đôi của câu (b) (hàng 116). Mục tiêu: 3. Loại: bảng vết.
- **Mặt trang:**
  - "**Lời giải:**" (2)
  - "(a) Mã băm 3 bit:" (5) và bảng số hai hàng: `Khóa` 2, 3, 5, 7, 11, 17, 19, 23, 29, 31; `$h(x)$` 010, 011, 101, 111, 011, 001, 011, 111, 101, 111 (1)
  - "(b) Sau mỗi lần tách:" (5) và bảng `Chèn | Trước tách | $g$ | Thùng (mục) [nội dung] $g_j$` (cột "Trước tách" cho điều kiện nhân đôi, vòng 2 hàng 120; mục ghi bằng số, không "*", vòng 2 hàng 119): 7 | $g_A=g=0$ | 1 | A (0) [2, 3] 1; B (1) [5, 7] 1; 17 | $g_A=g=1$ | 2 | A (00) [17] 2; C (01) [2, 3, 11] 2; B (10, 11) [5, 7] 1; 19 | $g_C=g=2$ | 3 | A (000, 001) [17] 2; C (010) [2] 3; D (011) [3, 11, 19] 3; B (100–111) [5, 7] 1 (16); bit cuối của 010 (ô C) và 011 (ô D) gạch chân (vòng 3 hàng 129, định dạng)
- **Mục tiêu:** 3. **Số đếm:** 2 + 5 + 1 + 5 + 16 = 29 ≤ 40.
- **Ghi chú diễn giả (tới 250):** chèn 7: A [2, 3, 5] đầy, $g_A=g=0$, nhân đôi, tách theo bit đầu, 5 sang B; chèn 11 vào A; chèn 17: A đầy, $g_A=g=1$, nhân đôi, tách A theo bit thứ hai, 2, 3, 11 sang C; chèn 19: C đầy, $g_C=g=2$, nhân đôi, tách C theo bit thứ ba; chèn 23 vào B; B (100–111) là bốn mục 100, 101, 110, 111 cùng trỏ B; cột "Trước tách": thùng đầy có độ sâu cục bộ bằng độ sâu toàn cục, nên mỗi lần tách trên trang này đều nhân đôi; khóa 11 qua ba trạng thái theo địa chỉ 0, 01, 011; C vẫn tách được vì $g_C=2<3$, và $g_C=g$ nên nhân đôi trước (vòng 3 hàng 128, phần ghi chú diễn giả).
- **Quyết định:** tách — vòng 1 hàng 116, 118 (ngoại lệ 12 trang của tác giả); vòng 2 hàng 119, 120; vòng 3 hàng 128 (ghi chú diễn giả), 129.

#### `lec12-s07-05b` — Bài tập: băm mở rộng cho mười khóa, lời giải (2)

- **Chức năng:** lần tách không nhân đôi và cấu trúc cuối, câu (b), (c) (hàng 117). Mục tiêu: 3. Loại: trạng thái trước và sau, hình.
- **Hình:** `recit-hash-29-slide.svg` (mới; vòng 2 hàng 121): hai khung "trước 29" (B [5, 7, 23], bốn mục 100–111) và "sau 29" (B [5, 29] với mục 100, 101; E [7, 23] với mục 110, 111; ô thứ ba của E nét đứt ghi 31, nhãn "chèn tiếp 31"); tám mục của bảng cuối 000–111 và năm thùng A–E với $g_j$; tiền tố chung của các mục trỏ cùng thùng khoanh lại, nhãn "2 bit tự do" ở B khung trước, "1 bit tự do" ở B, E khung sau, số 4 và 2 cạnh nhóm đường nối (vòng 3 hàng 130; nhãn ≤ 5 âm tiết).
- **Mặt trang:**
  - "**Lời giải:**" (2)
  - "Chèn 29: B đầy và $g_B<g$, nên tách B, không nhân đôi." (12)
  - hiển thị: $g_B=1<g=3:\quad 2^{g-g_B}=2^{3-1}=4\ \to\ 2^{3-2}=2$ (công thức tổng quát trước số, vòng 3 hàng 131; không nhãn chữ dưới ngoặc, NT26)
  - "Chèn 31 vào E [7, 23, 31]." (7)
  - hiển thị $\underbrace{2}_{A}+\underbrace{1}_{C}+\underbrace{1}_{D}+\underbrace{2}_{B}+\underbrace{2}_{E}=8=2^3$ (vòng 2 hàng 122; chữ cái tên thùng, NT26 không áp; bỏ "Tổng số mục:")
- **Số đếm:** 2 + 12 + 7 = 21 ≤ 30.
- **Ghi chú diễn giả (tới 250):** 29 (101) tới B; tách B theo bit thứ hai: 5, 29 (10*) ở lại B, 7, 23 (11*) sang E, cả hai $g_j=2$; cấu trúc cuối: mục 000, 001 trỏ A [17]; 010 trỏ C [2]; 011 trỏ D [3, 11, 19]; 100, 101 trỏ B [5, 29]; 110, 111 trỏ E [7, 23, 31]; kiểm (I2): $2^{3-2}+2^{3-3}+2^{3-3}+2^{3-2}+2^{3-2}=8$.
- **Quyết định:** thêm — vòng 1 hàng 117, 118 (ngoại lệ 12 trang của tác giả); vòng 2 hàng 121, 122; vòng 3 hàng 130, 131.

#### `lec12-s07-06` — Bài tập: Bitmap Index trên lương theo bốn khoảng

- **Mặt trang:** bảng hai hàng (hàng 119, G2): `Bản ghi` 1–12; `Lương (nghìn)` 65, 90, 40, 95, 60, 87, 75, 62, 80, 72, 92, 80 (4); bảng `Khoảng | Lương (nghìn)`: S1 | dưới 50; S2 | 50 tới dưới 60; S3 | 60 tới dưới 70; S4 | từ 70 (13; cùng đơn vị nghìn với bảng dữ kiện, vòng 2 hàng 124); "**Câu hỏi (Bài tập 12.13):**" (5; G21); `ol`: "(a) dựng Bitmap Index trên lương theo bốn khoảng S1–S4;" (10); "(b) truy vấn: khoa Finance (bản ghi 2, 9), lương từ 80 nghìn; nêu các bước, các bitmap trung gian." (20; cùng đơn vị nghìn với hai bảng, vòng 3 hàng 132).
- **Mục tiêu:** 4. **Số đếm:** 4 + 13 + 5 + 10 + 20 = 52 ≤ 60 (đề bài sách; G2 hết vượt trần).
- **Ghi chú diễn giả:** nguồn: Silberschatz và cộng sự 2019, bài 14.13, tr. 681; gợi ý: khoảng lương không trùng ranh giới 80 000; nhầm lẫn: lấy S4 làm kết quả cuối mà không kiểm lương.
- **Quyết định:** sửa — Bài tập 12.13, G2, G21, vòng 1 hàng 119; vòng 2 hàng 124; dữ kiện thành bảng, không đổi dữ kiện; vòng 3 hàng 132.

#### `lec12-s07-07` — Bài tập: Bitmap Index trên lương theo bốn khoảng, lời giải

- **Mặt trang:** bảng bit, tiêu đề `Bitmap | 1 … 12`, mỗi bit một ô (hàng 121): S1 `001000000000`; S2 `000000000000`; S3 `100010010000`; S4 `010101101111`; Finance `010000001000`; Finance AND S4 `010000001000`; hàng `Lương` 65 … 80 căn cùng cột; viền đứt ở cột 7, 10 (S4 = 1, không thuộc Finance) (12); "**Lời giải:** S4 gồm cả lương dưới 80 000, nên kiểm lương bản ghi 2, 9: cả hai thỏa." (19).
- **Mục tiêu:** 4. **Số đếm:** 10 + 19 = 29 ≤ 40.
- **Ghi chú diễn giả:** S4 gồm bản ghi 2, 4, 6, 7, 9, 10, 11, 12; S3 gồm 1, 5, 8; S1 gồm 3; AND cho bản ghi 2, 9; Wu 90 000, Singh 80 000: kết quả Wu, Singh.
- **Quyết định:** sửa — Bài tập 12.13, hàng 121.

#### `lec12-s07-08` — Bài tập: tài liệu chứa ít nhất k trong q từ khóa

- **Mặt trang:**
  - "Danh sách đảo $L(x_1),\ldots,L(x_q)$ tăng nghiêm ngặt; đặt $T=\sum_i\lvert L(x_i)\rvert$." (9; "đặt" theo đề, G33; "tăng nghiêm ngặt" như Định nghĩa 12.36, vòng 2 hàng 127)
  - hiển thị `aligned` (dữ kiện Ví dụ 12.24, vòng 2 hàng 127; ba danh sách ba hàng căn cột, vòng 3 hàng 135; không khoanh phần tử đầu, NT-DSFA-12): $L(\text{data})=[1,2]$; $L(\text{clean})=[1,3]$; $L(\text{base})=[2,3]$; $q=3,\ k=2,\ T=6,\quad 1\le k\le q$ (vòng 3 hàng 137)
  - "**Câu hỏi (Bài tập 12.15):** tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa." (16; G21; "($k\le q$)" chuyển vào hiển thị thành $1\le k\le q$, vòng 3 hàng 137)
  - `ol`: "(a) đề xuất thuật toán hiệu quả, giải thích vì sao đúng;" (12); "(b) tính chi phí theo $q$ và $T$." (8)
  - "**Nhắc lại:** đống $q$ phần tử: lấy ra, chèn $O(\log q)$; vun đống $O(q)$." (13; vòng 2 hàng 127, chỉ bỏ "nhị phân": đống của Bài 10, ghi ở ghi chú diễn giả)
- **Mục tiêu:** 4. **Số đếm:** 9 + 16 + 12 + 8 + 13 = 58 ≤ 60 (đề bài sách).
- **Ghi chú diễn giả:** nguồn bài sách (DSC Chương 15, bài 15.13, tr. 738); dữ kiện ba tài liệu là Ví dụ 12.24 của ghi chú, $T=2+2+2=6$; đống là đống nhị phân nhỏ nhất của Bài 10; gợi ý: một đống nhỏ nhất giữ một phần tử của mỗi danh sách; nhầm lẫn: trộn lần lượt từng danh sách vào một danh sách đếm tốn tới $T(q+1)/2$ phép so sánh khi các danh sách cùng dài.
- **Quyết định:** sửa — Bài tập 12.15, G21, G33; vòng 2 hàng 127 (điều phối viên nhận); vòng 3 hàng 135, 137; Thuật toán 12.39 không giảng để bài này đòi dựng thuật toán (mục 0).

#### `lec12-s07-09` — Bài tập: tài liệu chứa ít nhất k trong q từ khóa, lời giải (1)

- **Chức năng:** các bước của thuật toán, đủ khởi tạo, hai vòng lặp và kết thúc, đúng Thuật toán 12.39 bước 1–2 (vòng 1 hàng 125; vòng 2 hàng 129, 130; vòng 3 hàng 138). Mục tiêu: 4. Loại: thuật toán.
- **Mặt trang:** "**Lời giải:**" (2); `ol`:
  1. "Vun đống nhỏ nhất gồm (mã đầu, danh sách)." (9; mỗi phần tử là một cặp, so theo mã)
  2. "Lặp tới khi đống rỗng: $u$ là mã đỉnh, đếm bằng 0." (12), hai mục con:
     - "Còn đỉnh mã $u$: lấy ra, tăng đếm, đẩy cặp kế nếu còn." (13; "cùng mã" thay "bằng đỉnh")
     - "Đếm $\ge k$: xuất $u$." (4)
- **Mục tiêu:** 4. **Số đếm:** 2 + 9 + 12 + 13 + 4 = 40 ≤ 40 (ngoài nhóm ≤ 30 từ vòng 2; mục 10). Bốn mục (LIST4).
- **Ghi chú diễn giả (tới 250):** khởi tạo: đống nhỏ nhất theo mã chứa cặp (mã đầu, danh sách) của mỗi danh sách, vun đống $O(q)$; danh sách trong cặp cho biết phải đẩy phần tử kế của danh sách nào; vòng trong lấy hết các cặp cùng mã $u$ ở đỉnh; thời gian đọc $q\,t_S+\sum_ib_i\,t_T$; cách của sách (trộn lần lượt) tốn tới $T(q+1)/2$ phép so và giữ danh sách đếm dài tới $T$.
- **Quyết định:** tách — vòng 1 hàng 118, 125; vòng 2 hàng 129, 130; vòng 3 hàng 138. Bước 1 viết "Vun đống nhỏ nhất gồm (mã đầu, danh sách)." (9) thay "Vun đống nhỏ nhất theo mã: (mã đầu, danh sách)." của bảng phân loại, đếm lại 10 chứ không phải 9 (trang sẽ 41); "theo mã" chuyển sang ghi chú diễn giả, không thay chữ bằng ký hiệu (NT17).

#### `lec12-s07-09b` — Bài tập: tài liệu chứa ít nhất k trong q từ khóa, lời giải (2)

- **Chức năng:** bất biến và vì sao đếm đúng (đề hỏi "vì sao đúng"), vết ba lượt đống, chi phí có nhãn (vòng 1 hàng 125, 126, 127; vòng 2 hàng 131, 132). Mục tiêu: 4. Loại: vết, hình.
- **Hình:** `kofq-heap-slide.svg` (vẽ lại; vòng 2 hàng 132): ba lượt đống trên ba tài liệu, $k=2$: (1, d) (1, c) (2, b) → xuất 1; (2, d) (2, b) (3, c) → xuất 2; (3, c) (3, b) → xuất 3; d, c, b là data, clean, base; phần tử lấy ra có dấu "↑", phần tử đẩy vào có dấu "↓"; nhãn theo lượt "đếm 2, đẩy 2", "đếm 2, đẩy 1", "đếm 2, đẩy 0" (vòng 3 hàng 145); "d hết" sau lượt 2; nhãn "đống rỗng" cuối khung 3 (vòng 3 hàng 143); mỗi nhãn ≤ 5 âm tiết.
- **Mặt trang:**
  - "**Lời giải:**" (2)
  - "**Bất biến:** đống giữ đầu chưa lấy của mỗi danh sách còn phần tử." (14)
  - "**Kết luận:** $u$ nhỏ nhất, nên ở đầu mọi danh sách chứa $u$." (13; nêu lý do đếm đúng, vòng 3 hàng 140)
  - hiển thị $\underbrace{O(q)}_{(1)}+\underbrace{O(T\log q)}_{(2)}$ (không chú giải trên mặt trang; nghĩa hai nhãn ở ghi chú diễn giả, vòng 2 hàng 131)
- **Số đếm:** 2 + 14 + 13 = 29 ≤ 30.
- **Ghi chú diễn giả (tới 250):** mỗi danh sách góp tối đa một lần vào phép đếm của $u$, vì danh sách tăng nghiêm ngặt (vòng 3 hàng 140); bất biến đầy đủ: đống chứa đúng phần tử nhỏ nhất chưa lấy của mỗi danh sách còn phần tử; danh sách tăng nghiêm ngặt, nên khi đỉnh là $u$ thì mọi danh sách chứa $u$ đều có $u$ ở đầu, và bước lấy ra đếm đúng số danh sách chứa $u$; định danh ra theo thứ tự không giảm; (1) vun đống, (2) $T$ lần lấy ra và tới $T-q$ lần đẩy vào, mỗi lần $O(\log q)$; vết: $q=3$, $T=6$: lấy 6 $=T$, đẩy 3 $=T-q$ (2, 1, 0 theo lượt; vòng 3 hàng 145); $k=3$: rỗng.
- **Quyết định:** sửa — vòng 1 hàng 118, 125, 126, 127 (ngoại lệ 12 trang của tác giả); vòng 2 hàng 131, 132; vòng 3 hàng 140, 143, 145.

## 7. Bảng `Mục tiêu | Trang deck | Bài tập` (NT34)

| Mục tiêu | Trang deck (trang sinh viên làm đúng việc của động từ in đậm) | Bài tập |
|---|---|---|
| 1. Tính thời gian quét, tìm nhị phân theo lần truyền, định vị | `s01-05`; `s02-03` … `s02-07`; **`s02-04`** (Câu hỏi), **`s02-05`** (vết, thời gian); `s06-03b`; `s06-06` câu 1; `s06-04`, `s06-05` | 12.1 (ghi chú); 12.14, 12.16 |
| 2. Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao | `s03-01` … `s03-13`; **`s03-05`** (chứng minh), **`s03-07`**, **`s03-08`** (điểm, khoảng), **`s03-09`**, **`s03-11`** (Câu hỏi), **`s03-12`** (chèn); `s06-06` câu 2; **`s07-01`** … **`s07-03`** (trên lớp) | 12.2 (ghi chú); 12.5, 12.9 (trên lớp), 12.10, 12.14, 12.16, 12.17 |
| 3. Tra cứu, chèn trên băm tĩnh, mở rộng; chứng minh bất biến | `s04-01` … `s04-09`; **`s04-01`** (tra cứu, thay số), **`s04-06`**, **`s04-07`** (Câu hỏi), **`s04-08`** (chèn, kiểm (I2)), **`s04-04b`**, **`s04-09`** (bất biến); **`s07-04`**, **`s07-05`**, **`s07-05b`** (trên lớp) | 12.3 (ghi chú); 12.6, 12.7, 12.11 (trên lớp), 12.12 |
| 4. Trả lời truy vấn bằng bitmap, danh sách đảo; tính chi phí | `s05-01` … `s05-09`; **`s05-02`** (Câu hỏi), **`s05-03`**, **`s05-04`**, **`s05-05`**, **`s05-08`**; `s06-06` câu 3; **`s07-06`** … **`s07-09b`** (trên lớp) | 12.4 (ghi chú); 12.13 (trên lớp), 12.15 (trên lớp), 12.18 |
| 5. Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng | `s01-05`; `s06-02`, **`s06-03`** (giả thiết từng nhánh), `s06-03b`; **`s06-04`**, **`s06-05`** (bài tập tổng hợp có lời giải); `s03-08` (phân cụm hay $m$ nhỏ) | 12.8, 12.16, 12.17 |

Không ô nào trống. Mọi trang nội dung của mạch 2–7 phục vụ đúng một mục tiêu chính (ghi ở từng trang, mục 6); trang mạch 1 và trang "Bài tập về nhà", "Tài liệu tham khảo" phục vụ mọi mục tiêu.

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
- Câu hỏi tự kiểm tra 2: $\lceil\log_3 20\rceil=3$ ($9<20\le27$); theo bất đẳng thức của chứng minh, $N\ge2\cdot3^{h_i-2}\cdot3$, nên $20\ge2\cdot3^{h_i-1}$, $h_i\le3$.

## 10. Mật độ dự kiến (NT17), đếm lại sau vòng sửa thứ ba (cả bảy mạch)

Mọi số đếm trong tệp là số dự kiến trên chữ mặt trang, đếm bằng một bộ đếm cùng quy tắc với `deck_lint.py` (nhãn in đậm tính; số ngoài bảng tính; trong ô bảng chỉ tính từ có chữ cái; công thức nội dòng là 1; nhãn hình dài hơn 5 âm tiết tính đủ; tiêu đề, công thức hiển thị, ghi chú diễn giả không tính). `deck_lint.py` trên deck đã viết là số đo duy nhất có giá trị.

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

- `STRUCT` "bìa không có ID LNN-1-01": P7 dùng `lec12-s01-01`.
- `STRUCT` "có style=\"\" tĩnh": trên trang hình hay bố cục đơn lẻ (P7).
- `STRUCT` "mạch cuối không tên Tổng kết", "trang cuối không tên Tài liệu tham khảo": recitation đứng sau "Tổng kết" (NT-DSFA-10).
- `STRUCT` số mạch khi đếm cả recitation (7 `<section>` ngoài; NT-DSFA-10).
- `SYLL40` ở bảng chi phí dưới 60: `s03-07`, `s03-08`, `s05-05` (NT-DSFA-7).
- `NOTES150` ở trang tính đúng, chứng minh và lời giải dưới 250 âm tiết: `s02-06`, `s03-05`, `s03-13`, `s04-01` (ghi chú gộp từ `s04-02` cũ), `s04-09`, `s05-08`, `s06-03` (mốc $m\le6$), `s06-05`, `s07-02`, `s07-05`, `s07-05b`, `s07-09`, `s07-09b`.
- Số trang recitation 12 (ngoại lệ Q7 riêng của Bài 12, nếu công cụ kiểm số trang theo NT-DSFA-11).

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

## 14. Đề xuất chờ tác giả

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
