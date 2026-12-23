# Storyboard Bài 03 — PageRank: mô hình và tính toán (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 03 (bản 2026-10-14 và 2026-11-13, còn trong lịch sử git). Deck dựng lại toàn bộ; `data-slide-id` mới, không giữ mã cũ (NT-DSFA-16 g). Deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` (giữ tên tệp, NT-DSFA-16 g).
- **Nguồn nội dung (P1):** `materials/lec-03/lecture-note.md` (bản công bố da4dbec); `materials/lec-03/exercises.md` (Bài tập 03.6–03.12, bản ac641f7); gói thực hành `materials/lec-03/code/` (`do_thi.py`, `lap_luy_thua.py`, `mot_vong_mapreduce.py`, `diem_co_dinh.py`, `check_practice.py`). Sách trục: Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), Chương 5 (viết tắt MMDS); trang chiếu MMDS Chương 5 cho thứ tự cụm (P1). Khi ghi chú khác `outline.md` (số hiệu, chỗ đặt ma trận liên kết), dùng ghi chú đã commit (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md`: NT-DSFA-14 (trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"), NT-DSFA-16 (72 + 14 trang; trần 50 cho trang "Tính đúng:" và "Ý tưởng chứng minh:"; `fragment` ở mạch mở đầu và "Tổng kết"), NT-DSFA-6, -7, -8, -10, -12, VP-DSFA-1, -3, -4, -6, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-03/outline.md` §0, §2, §3, §4.3 (mạch dự kiến), §5 (thuật ngữ), §6.1 (mục tiêu), §11.4 (recitation), §13 (hình); danh sách recitation ở báo cáo bài tập (mục 6). Chỗ lệch ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại bằng gói mã của bài (mục 9).

## 0. Tóm tắt quyết định

1. **Bảy phần theo bố cục NT-DSFA-14:** 1 Mở đầu (khung NT11 cộng bài toán, ví dụ, ứng dụng của hai bài toán: xếp hạng trang theo liên kết và tính một vòng trên đồ thị lớn); 2 Xếp hạng trang: phép lặp lũy thừa; 3 Bù nút cụt và bước dịch chuyển; 4 Tính trên đồ thị lớn: một vòng MapReduce; 5 Chia khối và gộp theo hàng khối; 6 Tổng kết; 7 Bài tập trên lớp (recitation, không tính vào 5–7 mạch, NT-DSFA-10). Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú.
2. **Số trang: 71 + 11** (trần 72 + 14, NT-DSFA-16 a). Mạch 1: 12; mạch 2: 13; mạch 3: 14; mạch 4: 12; mạch 5: 12; mạch 6: 8 (12 + 13 + 14 + 12 + 12 + 8 = 71); recitation 11. Vòng 2 thêm `s04-11` (bài tập cuối mạch 4, quyết định C3 của điều phối viên), không trang bù. Khung dàn ý §4.3: 12, 13, 14, 13, 11, 7 và 12 (mục 12).
3. **Bài toán, thuật toán chính, cải tiến** (theo ghi chú, `outline.md` Q1 phương án A):
   - bài toán xếp hạng: thuật toán chính phép lặp lũy thừa (LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI), vòng đầy đủ ở mạch 2; cải tiến ở mạch 3: bù nút cụt (TỔNG-NÚT-CỤT, MỘT-VÒNG-BÙ) và bước dịch chuyển (PAGERANK, MỘT-VÒNG-DỊCH-CHUYỂN), mỗi cải tiến một vòng ngắn (ý tưởng, listing, chạy tay, đánh giá); Định lý co và Hệ quả cận sai số là phần đánh giá của cải tiến thứ hai; bài tập cuối mạch 03.2 (`s03-13`);
   - bài toán tính trên đồ thị lớn: thuật toán chính một vòng MapReduce trên danh sách liên kết ra (MỘT-VÒNG-MAPREDUCE, MAP-LIÊN-KẾT, REDUCE-HOÀN-TẤT), vòng đầy đủ ở mạch 4; cải tiến ở mạch 5: chia $k^2$ khối (MỘT-VÒNG-THEO-KHỐI, MAP-KHỐI) và một tác vụ cho mỗi hàng khối (MỘT-VÒNG-THEO-HÀNG-KHỐI), mỗi cải tiến một vòng ngắn;
   - **ngoại lệ có chủ ý (vòng 1, #9):** bốn cải tiến đi quá vòng rút gọn của NT-DSFA-14 (ý tưởng, thuật toán, độ phức tạp): mỗi cải tiến có chạy tay vì bước 6 đòi chạy tay ngay sau mỗi listing; cải tiến thứ hai của mạch 3 có Định lý co vì PAGERANK là kết quả cuối của bài toán 1 và "bao nhiêu vòng" là độ phức tạp của nó; hai cải tiến của mạch 5 có trang tính đúng vì bất biến là mục bắt buộc của bước 8 (mục 12);
   - thuật toán phụ LOẠI-NÚT-CỤT (Thuật toán 03.31) và công thức không bù (Mệnh đề 03.32) thuộc vùng đọc thêm của ghi chú, không lên deck; chỉ nhắc ở ghi chú diễn giả `s03-05` và bảng bài tập ở `s06-07` (03.5, 03.10(b)).
4. **Listing (NT-DSFA-14 bước 6):** mỗi thủ tục của ghi chú có một listing trên deck, tên viết hoa trùng tên trong khối thuật toán và trùng tên hàm Python của gói (`lap_luy_thua`, `mot_vong`, `do_thay_doi`, `tong_nut_cut`, `mot_vong_bu`, `mot_vong_dich_chuyen`, `pagerank`, `map_lien_ket`, `combine_cong`, `reduce_hoan_tat`, `mot_vong_mapreduce`, `map_khoi`, `mot_vong_theo_khoi`, `mot_vong_theo_hang_khoi`). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ. Chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29): *khởi tạo*, *chia điểm*, *đo thay đổi*, *dừng*, *tổng nút cụt*, *bù*, *phần chung*, *phát cặp*, *gộp*, *hoàn tất*. Ở bố cục hai cột mỗi dòng ≤ 40 ký tự (vòng 1, #5); PAGERANK là một dòng gọi LẶP-LŨY-THỪA với MỘT-VÒNG-DỊCH-CHUYỂN (#12). Bảng ở mục 4.
5. **Ví dụ chạy tay (▶):** 8 trang (`s02-06`, `s03-03`, `s03-08`, `s04-05`, `s04-06`, `s05-03`, `s05-04`, `s05-08`), mỗi trang ngay sau listing của nó (`s04-05`, `s04-06` cùng một lần chạy; `s05-03`, `s05-04` cùng một lần chạy). Mỗi lượt bấm một bước theo nhãn bước của listing (#38). Dữ liệu chỉ lấy từ ghi chú: đồ thị bốn trang và biến thể C cụt. Đây là các trang mang `data-handrun="true"`; `fragment` khác chỉ ở mạch 1 (`s01-07`, `s01-09`, `s01-10`) và mạch 6 (`s06-03`, `s06-05`, `s06-06`), theo NT-DSFA-16 c.
6. **Một ví dụ tính tay mỗi mạch (NT23):** mạch 1 một vòng chia điểm trên bốn trang (Ví dụ 03.3, `s01-08`, `s01-09`); mạch 2 phép lặp lũy thừa trên bốn trang (Ví dụ 03.6, `s02-06`); mạch 3 PageRank trên bốn trang với $\beta=4/5$ (Ví dụ 03.9, 03.10, `s03-06` dòng thay số và `s03-08`); mạch 4 một vòng MapReduce hai tác vụ (Ví dụ 03.13, `s04-05`, `s04-06`); mạch 5 bốn khối của bốn trang (Ví dụ 03.15, `s05-03`, `s05-04`). Hai trang ▶ còn lại (`s03-03` bù nút cụt trên biến thể C cụt, `s05-08` hàng khối) là chạy tay bắt buộc ngay sau listing của cải tiến (NT-DSFA-14 bước 6, đứng trên NT23 theo thứ tự ưu tiên của học phần), như mạch 3 và mạch 5 của Bài 13; `s05-08` dùng lại đúng bốn khối của `s05-03`, nên chung một đối tượng. Biến thể C cụt còn ở hình `s03-01`, `s03-06` (biểu diễn thứ hai cho màu), không thành ví dụ tính tay thứ hai.
7. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" (`s02-07` cho phép lặp lũy thừa, `s04-07` cho một vòng MapReduce), lấy từ §2.3, §4.3 của ghi chú và mã gói; không mã Python trên mặt trang. Bốn cải tiến đi vòng ngắn, không có trang cài đặt.
8. **Ứng dụng (bước 3), mỗi bài toán một trang ngay sau ví dụ của nó (vòng 1, #15):** `s01-10` cho bài toán xếp hạng (máy tìm kiếm; Google Search, NetworkX, Neo4j theo vai trò, hình đường ống truy vấn), `s01-12` cho bài toán tính một vòng (gộp với ví dụ ma trận đặc; Spark GraphX; web cần cỡ 50 vòng, số của MMDS). Hệ thống có nguồn trong ghi chú (§1.1, §1.2, Nhận xét 03.7, 03.17, 03.22); nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo". Không số hiệu năng, không tên tham số trên mặt trang.
9. **Câu hỏi của mạch (NT33):** mạch 1 `s01-08` (lời giải `s01-09`); mạch 2 `s02-10` (lời giải `s02-11`); mạch 3 `s03-04` (lời giải ở đầu `s03-05`); mạch 4 `s04-05` ▶ (một bước chạy tay, lời giải ở fragment cuối); mạch 5 `s05-03` ▶ (một bước chạy tay); mạch 6 `s06-06` (NT15). Câu hỏi chung của mạch 1 ("điểm thế nào lấy từ liên kết?") trả lời ở `s01-09` (quy tắc chia điểm) và dòng "Kết luận:" của `s01-10` (cần điểm mà một vòng giữ nguyên), quyết định đặt quy tắc chia điểm ở mạch 1 (#22). Mục 8.
10. **Bài tập (bước 10):** cuối mạch: 03.1 (`s02-12`), 03.2 (`s03-13`, vòng 1, #40), 03.3 (`s05-11`), chỉ đề; câu hỏi tự kiểm tra 2 của mục 4 trong ghi chú (`s04-11`, vòng 2, C3); bài tập tổng hợp ở Tổng kết: 03.12(b) (`s06-04`, "Lời giải:" ở `s06-05`); recitation 03.6, 03.7, 03.8, 03.9(a)–(c) (mạch 7). Bài 03.4, 03.5, 03.9(d)(e), 03.10, 03.11, 03.12(a) chỉ ở bảng bài tập của `s06-07`.
11. **VP-DSFA-10:** tên tiếng Việt trước, tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ tiếng Anh: PageRank (tên riêng), MapReduce, Map, Reduce, Combine (tên hàm như Bài 02), tên hệ thống; tên tham số (`alpha`, `dampingFactor`, `resetProb`) chỉ ở ghi chú diễn giả.
12. **Hình:** 33 hình mới dạng `*-slide.svg` (24 tệp đơn, 9 bộ lớp `-run-k`, mỗi bộ tính một hình) trong `2627-1/img/lec-03/`, chưa vẽ; hai hình bài tập dùng lại (`ex-fig-54.svg`, `ex-fig-57.svg`). Mọi mạch nội dung và Tổng kết có hình (NT29). Hình thay chữ: chữ mà hình mang bị xóa khỏi mặt trang (NT30, vòng 1, #4); không trang nào "bỏ hình nếu vượt" (#10). Mục 5.
13. **Màu (NT32):** `\tA` phần theo liên kết, `\tB` phần bù, `\tC` phần dịch chuyển, `\tD` đầu vào Reduce $H$; chỉ trên trang có biểu diễn thứ hai của cùng đại lượng (`s03-01`, `s03-06`, `s04-09`, `s04-10`, `s05-10`). Mục 2.
14. **Mật độ (đo bằng bộ mô phỏng `chk-sb-dem2.py`, vòng 3, mục 10):** 65 trang giảng được đếm (trừ bìa và năm trang tiêu đề mạch), trung vị 29; cả deck 75 trang, trung vị 29 (bản v1 đo 37,5). Không trang nào vượt trần theo quy tắc của học phần; bảy trang trần 50 hay 60 và bốn trang có hình theo trần 60 của tiêu đề ghi ở mục 11. Người viết deck không thêm chữ ở các trang chạm trần (mục 10).
15. **Rà soát:** cổng NT của Claude, rồi `codex_review.py` cho cả storyboard và từng `### Mạch k`; `--ask` nên thêm yêu cầu kiểm trình tự NT-DSFA-14. Tiêu chí miễn: mạch 1 (Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán), mạch 6 (Hiểu trực quan thuật toán). Vòng 1 (2026-12-23): cổng NT và bảy báo cáo `nhan-xet-claude-storyboard-*-vong1.md`; bản này làm theo bảng phân loại đã duyệt (mục 16). Vòng 2: bảy báo cáo `nhan-xet-claude-storyboard-*-vong2.md`, bảng phân loại `scratchpad/lec03/phan-loai-sb-v2.md` và quyết định C1–C3 của điều phối viên (mục 17). Vòng 3 (cuối): bảy báo cáo `nhan-xet-claude-storyboard-*-vong3.md`; lượt sửa cuối chỉ sửa lỗi nội dung, số và chỗ trình bày không thêm trang, không vượt trần, không đổi cấu trúc mạch (mục 18); đề xuất cấu trúc chờ tác giả (mục 19).

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; bài toán xếp hạng, ví dụ, ứng dụng; bài toán tính một vòng, ví dụ và ứng dụng | Bài 02 (MapReduce, Combine, nhân ma trận–véc-tơ, $I$, $H$); đồ thị, chuẩn $\ell_1$ | quy tắc chia điểm, một vòng $(3/8,5/24,5/24,5/24)$; ma trận đặc $8\cdot10^{18}$ byte, hai véc-tơ $1{,}6\cdot10^{10}$ byte | đặt câu hỏi: chấm điểm thế nào, tính thế nào khi một máy không giữ nổi đồ thị và các véc-tơ | Mở đầu, Mục tiêu, Tiên quyết, §1, §1.1, §1.2; `topic-01` … `-03` | — (bìa `s01-01`) | 12 | 15 | điểm thế nào lấy từ liên kết, và vì sao một máy không đủ? / `s01-09` (quy tắc), `s01-10` ("Kết luận:"), `s01-11`, `s01-12` (giới hạn bộ nhớ); câu hỏi NT33 `s01-08` / `s01-09` |
| 2 | Xếp hạng trang: phép lặp lũy thừa | thuật toán | ma trận liên kết và Mệnh đề 03.4; nút cụt, bẫy; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí; ba đồ thị làm phép lặp hỏng; Bài tập 03.1 | quy tắc chia điểm, đồ thị bốn trang | $r^{t+1}=M_0r^t$, $2n+m$ phép toán mỗi vòng; bốn trang hội tụ tới $(1/3,2/9,2/9,2/9)$; nút cụt làm rò, bẫy hút, đường dao động | trả lời "chấm điểm" khi đồ thị không có nút cụt, bẫy, chu kỳ | §2.1–§2.4; `topic-04` … `-08` | `s02-00` | 13 | 25 | lặp vòng chia điểm có cho một phân phối không đổi không? / `s02-11` ("Kết luận:"); NT33 `s02-10` / `s02-11` |
| 3 | Bù nút cụt và bước dịch chuyển | thuật toán (cải tiến) | bù nút cụt ($\bar M$, listing, chạy tay, giới hạn); bước dịch chuyển ($F$, listing, chạy tay, ba đồ thị); Định lý co, ý tưởng chứng minh; cận sai số và số vòng; Bài tập 03.2 | rò $19/48$, bẫy $205/288$, $\Delta_t=2/3$ mãi (`s02-11`) | $F(r)=\beta\bar Mr+(1-\beta)u$; điểm cố định duy nhất; $2\beta^t$; 86 vòng ($\beta=4/5$), 118 vòng ($\beta=0{,}85$); PageRank bốn trang $(9/28,19/84,19/84,19/84)$ | trả lời "chấm điểm" trên mọi đồ thị | §3.1–§3.3; `topic-09` … `-12` | `s03-00` | 14 | 28 | sửa thế nào để phép lặp hội tụ trên mọi đồ thị? / `s03-10` (tiêu đề: hội tụ trên mọi đồ thị), `s03-12` (số vòng); NT33 `s03-04` / `s03-05` |
| 4 | Tính trên đồ thị lớn: một vòng MapReduce | thuật toán | ma trận thưa, danh sách liên kết ra, dung lượng; ý tưởng (so với Thuật toán 02.27), listing, chạy tay hai tác vụ, cài đặt, tính đúng, chi phí; giới hạn bộ nhớ; bài tập | một vòng $F$ (mạch 3); hai véc-tơ $1{,}6\cdot10^{10}$ byte (mạch 1) | $S_{\text{adj}}=4(n+m)$; $I=S_{\text{adj}}+8nP_{\text{Map}}$; $H$ 144 → 96 byte trên bốn trang; mỗi tác vụ $16n$ byte $>B_{\max}$ | trả lời "tính một vòng" khi mỗi tác vụ giữ được cả $r$ | §4.1–§4.4; `topic-13` … `-17` | `s04-00` | 12 | 22 | một vòng $F$ chạy bằng một công việc MapReduce thế nào? / `s04-08` (tính đúng), giới hạn ở `s04-10`; NT33 `s04-05` ▶ / fragment cuối của `s04-05` |
| 5 | Chia khối và gộp theo hàng khối | thuật toán (cải tiến) | $k^2$ khối (ý tưởng, listing, chạy tay hai trang, tính đúng, chi phí và $k=5$); hàng khối (ý tưởng, listing, chạy tay, tính đúng và chi phí); so sánh ba cách; Bài tập 03.3 | $16n=1{,}6\cdot10^{10}>B_{\max}=4\cdot10^9$ byte (giả sử); dải dọc gây đọc ghi lặp | $B_{\text{task}}=16n/k+B_{\text{buf}}$; $H\le12kn$ rồi $H=12n$; $k=5$: $3{,}3\cdot10^9$ byte, $H=1{,}2\cdot10^{10}$ byte | trả lời "tính một vòng" khi một máy không giữ nổi $r$ | §5.1–§5.2; `topic-18` … `-20` | `s05-00` | 12 | 22 | chia việc thế nào để mỗi tác vụ chỉ giữ một phần véc-tơ? / `s05-10`; NT33 `s05-03` ▶ / fragment cuối `s05-03` |
| 6 | Tổng kết | tổng kết | hai bảng tổng kết xếp theo bài toán; vấn đề trung tâm có hình; bài tập tổng hợp 03.12(b) có lời giải; câu hỏi tự kiểm tra; tài liệu tham khảo và bảng bài tập | đầu ra mạch 2–5 | trả lời có điều kiện cho đồ thị một tỷ trang | trả lời | Tóm tắt chương, Tình huống 03.1, 03.2; `topic-22`, `-23` | `s06-00` | 8 | 8 | ba câu tự kiểm tra (`s06-06`) / ghi chú diễn giả (NT15) |
| 7 | Bài tập trên lớp | thực hành | Bài tập 03.6 (MMDS 5.2.2), 03.7 (5.1.1), 03.8 (5.2.1), 03.9(a)–(c) (5.1.2) | mạch 2–5 | lời giải khớp `exercises.md` | luyện | `exercises.md` | `s07-00` | 11 | 60 | mỗi bài một "Câu hỏi (Bài tập 03.k):" / trang lời giải kế tiếp |

Phần giảng 12 + 13 + 14 + 12 + 12 + 8 = 71 trang; 15 + 25 + 28 + 22 + 22 + 8 = 120 phút. Recitation 11 trang, 60 phút (03.6: 10; 03.7: 18; 03.8: 10; 03.9: 20; trang tiêu đề: 2).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Một vòng chia điểm từ $u$ cho $(3/8,5/24,5/24,5/24)\ne u$; vòng hai cho A điểm $5/16$: mỗi vòng đổi véc-tơ điểm (câu cuối §1.2). Trên mặt trang: dòng "Kết luận:" của `s01-10`. Mạch 2 mở bằng tính chất: một vòng là phép nhân với ma trận liên kết.
- **2 → 3.** Phép lặp với $M_0$ không cho một phân phối giới hạn trên đồ thị có nút cụt (tổng $1\to3/4\to13/24\to19/48$), bẫy (C giữ $205/288$ sau ba vòng) hay chu kỳ ($\Delta_t=2/3$ mọi $t$) (Ví dụ 03.7, câu cuối §2.4).
- **3 → 4.** Với $n=10^9$, Thuật toán 03.12 cần hai véc-tơ $1{,}6\cdot10^{10}$ byte trên một máy, duyệt $10^{10}$ cạnh mỗi vòng, tới 118 vòng (câu cuối §3.3). Mạch 4 tính một vòng trên cụm máy. Trên mặt trang: lead của `s04-00` (#13).
- **4 → 5.** Với $B_{\max}=4\cdot10^9$ byte (giả sử), một tác vụ của Thuật toán 03.21 cần $8\cdot10^9$ byte chỉ để giữ $r$, $1{,}6\cdot10^{10}$ khi có Combine; dải dọc không giảm phần tổng (câu cuối §4.4). Trên mặt trang: hình và dòng "Kết luận:" của `s04-10`, lead của `s05-00` (#13).
- **5 → 6.** Theo hàng khối, $k=5$: mỗi tác vụ $3{,}3\cdot10^9$ byte, $H=1{,}2\cdot10^{10}$ byte mỗi vòng, tới 118 công việc cho sai số $10^{-8}$ (câu cuối §5.2).
- **6 → 7.** Recitation lập danh sách liên kết ra, tính phép lặp lũy thừa, PageRank có dịch chuyển và ngưỡng lưu ma trận thưa trên hai đồ thị của MMDS.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="03">`, lớp gốc `course-deck lecture-pagerank`; không `<style>`. `data-slide-id` dạng `lec03-sKK-mm`; trang tiêu đề mạch `lec03-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 03".
- **Fragment trên trang ▶ (`data-handrun="true"`):**
  - mỗi fragment là một bước, gọi theo nhãn bước in nghiêng của ghi chú (mục 0, điểm 4) hay số vòng $t$;
  - phần đổi ở bước đó tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu, không dùng bốn màu `term-a` … `term-d`;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện; khi hiện hết, trang đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình chồng lớp dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 4 và 5 đứng sẵn trên mặt trang ▶, lời giải hiện ở fragment kế (NT33).
- **Fragment ngoài trang ▶:** mạch mở đầu `s01-07` (hai nửa hình), `s01-09` (lời giải câu hỏi mạch 1: năm lượt sau câu hỏi đã ở `s01-08`), `s01-10` (hai vòng, rồi kết luận; vòng 2 #16); Tổng kết `s06-03` (ba lớp hình), `s06-05` (lời giải 03.12(b), từng hàng), `s06-06` (câu hỏi tự kiểm tra, từng câu). NT-DSFA-16 c; ngoại lệ `STRUCT` ở mục 11.
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái hay số đứng riêng, tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang chữ), 30 (trang có hình; nhắm 20), 50 (trang "Tính đúng:", "Ý tưởng chứng minh:", kể cả khi có hình; NT-DSFA-16 c), 60 (tiêu đề khớp biểu thức `CAP60_TITLE` của `deck_lint.py`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tài liệu tham khảo", "So sánh …"; đề bài tập không có "Lời giải:"; hai bảng chi phí `s02-09`, `s04-09` theo NT-DSFA-7, ngoại lệ `SYLL40`). Trang có tiêu đề ngoài biểu thức đó giữ trần 40, kể cả "Vấn đề trung tâm" và "Câu hỏi tự kiểm tra" của Tổng kết. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 ghi "đo/trần", đo bằng bộ mô phỏng `scratchpad/lec03/chk-sb-dem2.py` (chữ trong ngoặc kép và ô bảng của trường "Mặt trang", cận dưới của số `deck_lint.py`: không tính nhãn SVG); người viết deck đo lại bằng `deck_lint.py`.
- **Chỉ số trong `<pre>`:** chữ chỉ số Unicode khi có (`rᵢ`, `rⱼ`, `dⱼ`, `zᵢ`, `Lᵢ`); chỉ số không có dạng Unicode viết bằng `<sub>` (`M<sub>ab</sub>`, `r<sub>b</sub>`, `V<sub>a</sub>`), như cách Bài 13 viết `b<sub>b</sub>`.
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Ở bố cục hai cột mỗi dòng ≤ 40 ký tự (vòng 1, #5); dòng dài hơn đặt ở bố cục một cột. Mọi listing của bài đạt (mục 4).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 03, §k (…); Leskovec và cộng sự 2020, §…, tr. …</p>`. Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Bảo đảm:` (P3), `Giả thiết:`, `Kết luận:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Hệ quả.`, `Bổ đề.`, `Ví dụ.`; không nhãn "Ý tưởng": bước ý tưởng là tiêu đề dạng câu ≤ 16 âm tiết hay câu thường; dấu thập phân phẩy; không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu từ 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY) hay ghi chú diễn giả (DUPNOTE); mặt trang và ghi chú diễn giả không dùng "chúng ta" (VP-DSFA-1).
- **Ví dụ xuyên suốt (VP-DSFA-6):** "đồ thị bốn trang" A, B, C, D (MMDS Hình 5.1): $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm A$; $\mathrm D\to\mathrm B,\mathrm C$; $d=(3,2,1,2)$, $m=8$. Hai biến thể: "biến thể C cụt" (bỏ $\mathrm C\to\mathrm A$, MMDS Hình 5.3) và "biến thể bẫy C" (thay bằng $\mathrm C\to\mathrm C$, MMDS Hình 5.6); "đồ thị đường ba trang" $\mathrm A\to\mathrm B$; $\mathrm B\to\mathrm A,\mathrm C$; $\mathrm C\to\mathrm B$; "đồ thị một tỷ trang" $n=10^9$, $m\approx10^{10}$ (MMDS §5.2.1, tr.190). Trên mặt trang gọi bằng tên này. Trang có hình đồ thị không nêu lại các cạnh bằng chữ (NT30); trang không có hình viết cạnh bằng KaTeX, ví dụ $\mathrm A\to\mathrm B$, không dùng ký tự "→" trong chữ (`ARROW`, NT18; vòng 1, #4).
- **Giả định bộ nhớ** (ghi chú §4.4, §5.1, Tình huống 03.1): $B_{\max}=4\cdot10^9$ byte, $B_{\text{buf}}=10^8$ byte; mặt trang viết "Giả sử …" (VP18, `outline.md` Q8).
- **Bảng màu (NT32), cố định trong cả deck; chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình hay bảng), không bao giờ chỉ dựa vào màu:**
  - `\tA` (term-a): phần theo liên kết $\beta\sum_{j\to i}r_j/d_j$ (khi $\beta$ chưa có: phần $M_0r$ của các cột thật);
  - `\tB` (term-b): phần bù $\beta\delta/n$ (khi $\beta$ chưa có: $\delta/n$, cột $u$ của nút cụt);
  - `\tC` (term-c): phần dịch chuyển $(1-\beta)/n$;
  - `\tD` (term-d): đầu vào Reduce $H$.
  `term-a` và `term-b` là cặp dễ phân biệt nhất khi thiếu sắc giác đỏ – lục; `s03-01` chỉ dùng hai màu đó.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang nội dung đầu tiên có thuật ngữ trong thân trang; tiêu đề trang, trang "Nội dung" và trang tiêu đề mạch không mang tiếng Anh. Thuật ngữ chỉ có trên nhãn hình hay trong ghi chú diễn giả mang tiếng Anh ở ghi chú diễn giả của trang đó. Giữ nguyên tiếng Anh: PageRank, MapReduce, Map, Reduce, Combine, tên hệ thống (Google, NetworkX, Neo4j, Spark GraphX); tên tham số (`alpha`, `dampingFactor`, `resetProb`) chỉ ở ghi chú diễn giả. Bảng lấy từ `outline.md` §5 và Bảng ký hiệu của ghi chú.

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên | Ký hiệu |
|---|---|---|---|
| đồ thị web; bậc ra; bậc vào | web graph; out-degree; in-degree | `s01-02` (Ký hiệu); `s01-06` (đồ thị web); `s01-07` (bậc vào) | $G=(V,E)$, $n$, $m$, $d_j$ |
| véc-tơ điểm; phân phối | — | `s01-06` | $r$, $u=(1/n,\ldots,1/n)$ |
| vòng chia điểm | — | `s01-09` | $z_i=\sum_{j\to i}r_j/d_j$ |
| cụm thao túng | spam farm | `s01-07` (nhãn hình; tiếng Anh ở ghi chú diễn giả) | |
| ma trận đặc | dense matrix | `s01-12` (nhãn hình; tiếng Anh ở ghi chú diễn giả) | $S_{\text{dense}}=8n^2$ |
| ma trận liên kết | transition matrix | `s02-01` | $M_0$ |
| nút cụt; bẫy liên kết | dead end; spider trap | `s02-03` | $\mathcal D$, $T$ |
| người lướt ngẫu nhiên | random surfer | `s02-04` | |
| điểm cố định | fixed point | `s02-04` | $r^*$ |
| phép lặp lũy thừa; ngưỡng dừng | power iteration; tolerance | `s02-05` | $r^t=M_0^tu$, $\tau$, $K$ |
| độ thay đổi | — | `s02-05` (listing ĐỘ-THAY-ĐỔI, cột $\Delta$ của `s02-06`) | $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$ |
| bù nút cụt; phần bù | — | `s03-01` | $\bar M$, $\delta$ |
| ngẫu nhiên theo cột; dưới ngẫu nhiên | column-stochastic; substochastic | `s03-04` (dưới ngẫu nhiên: ghi chú diễn giả) | |
| bước dịch chuyển; đánh thuế | teleport; taxation | `s03-05` (đánh thuế: ghi chú diễn giả) | |
| hệ số đi theo liên kết; phần chung | damping factor; — | `s03-06` (phần chung: listing `s03-07`) | $\beta$, $c=((1-\beta)+\beta\delta)/n$, $F$ |
| ánh xạ co | contraction mapping | `s03-10` | |
| nhóm trang liên kết đôi một | clique | `s03-13` | $N$, $X$ |
| danh sách liên kết ra | out-link list | `s04-01` | $L$, $S_{\text{adj}}=4(n+m)$ |
| ma trận thưa | sparse matrix | `s04-01` (ghi chú diễn giả) | |
| cặp khởi tạo; hàm hoàn tất | — | `s04-03` | $(i,0)$, $\phi(z)=\beta z+c$ |
| đọc ghi lặp | thrashing | `s04-10` (ghi chú diễn giả) | $B_{\max}$, $B_{\text{buf}}$, $B_{\text{task}}$ |
| đoạn; khối | — ; block | `s05-01` | $V_a$, $r_b$, $M_{ab}$, $k$ |
| hàng khối | row of blocks | `s05-06` | $z_a$ |

Ký hiệu khác: $I$, $H$, $q$, $P_{\text{Map}}$ (nhắc ở `s01-02`, dùng từ `s04-09`); $R$ (số bản ghi khối), $S_{\text{blocks}}$ (`s05-05`). $m_{ab}$, $c_e$, $T_{\text{map}}$, $W$, $P$, $w_{\max}$ không lên mặt trang (vòng 1, #64, #67): thời gian Map nói bằng số cạnh của khối hay hàng khối nặng nhất. Trong `<pre>`: `rᵢ`, `rⱼ`, `dⱼ`, `zᵢ`, `Lᵢ`, `r'ᵢ`, `M<sub>ab</sub>`, `r<sub>b</sub>`, `V<sub>a</sub>`, `z<sub>a</sub>` (mục 2). "Bẫy nhện" và "bước nhảy" của bản cũ không dùng.

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục). Mọi listing đạt quy tắc "Mật độ trang listing"; ở bố cục hai cột mỗi dòng ≤ 40 ký tự.

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Chữ ngoài `<pre>` (đo) | Khối ghi chú | Hàm Python |
|---|---|---|---|---|---|---|
| `s02-05` | LẶP-LŨY-THỪA (8) | MỘT-VÒNG (6, một dòng gập), ĐỘ-THAY-ĐỔI (2); cột 9 dòng | 8 | 38/40 | TL 03.6 | `lap_luy_thua`, `mot_vong`, `do_thay_doi` |
| `s03-02` | MỘT-VÒNG-BÙ (5) | TỔNG-NÚT-CỤT (2) | 5 | 27/40 | §3.1 sau Đ 03.10 | `mot_vong_bu`, `tong_nut_cut` |
| `s03-07` | PAGERANK (4, một dòng gọi) | MỘT-VÒNG-DỊCH-CHUYỂN (6) | 6 | 38/40 | TL 03.12 | `pagerank`, `mot_vong_dich_chuyen` |
| `s04-04` | MỘT-VÒNG-MAPREDUCE (7) | MAP-LIÊN-KẾT (3), REDUCE-HOÀN-TẤT (3); cột 7 dòng | 7 | 22/40 | TL 03.21 | `mot_vong_mapreduce`, `map_lien_ket`, `combine_cong`, `reduce_hoan_tat` |
| `s05-02` | MỘT-VÒNG-THEO-KHỐI (7, đủ năm bước) | MAP-KHỐI (4, nhãn *phát cặp* ở dòng tên) | 7 | 22/40 | TL 03.26 | `mot_vong_theo_khoi`, `map_khoi`, `chia_khoi` |
| `s05-07` | MỘT-VÒNG-THEO-HÀNG-KHỐI (10, một cột) | — | 10 | 28/40 | TL 03.28 | `mot_vong_theo_hang_khoi` |

**Công thức trung tâm** (NT31: ≤ 4 nhãn, mỗi nhãn ≤ 6 âm tiết, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $z_i=\sum_{j\to i}\underbrace{r_j}_{(1)}/\underbrace{d_j}_{(2)}$ (Đ 03.2) | `s01-09` | (1) điểm nguồn · (2) bậc ra nguồn | $z_{\mathrm A}=\tfrac{1/4}{2}+\tfrac{1/4}{1}=\tfrac38$, nhãn $\mathrm B$, $\mathrm C$ dưới hai số hạng | "Trực quan. Mọi trang cùng lúc chia hết điểm cũ: tổng vẫn 1." |
| $(M_0)_{ij}=1/d_j$ khi $j\to i$, bằng 0 khi không (Đ 03.3); $r^{t+1}=M_0r^t$, $r^t=M_0^tu$ | `s02-01`, `s02-04` | hình `cot-a-slide.svg` thay nhãn; dòng "Cột $j$: trang $j$ chia điểm; hàng $i$: nguồn trỏ tới $i$" | cột A: $(0,1/3,1/3,1/3)$; $M_0u$ hàng A $=\tfrac38$ (`s02-02`) | nhãn hình "tỷ lệ thời gian" (`s02-04`) |
| $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$ | `s02-05`, `s02-06` | không nhãn (công thức phụ) | $\Delta=\tfrac14,\tfrac18,\tfrac1{16}$ | không |
| $\bar Mr=\underbrace{\tA{M_0r}}_{(1)}+\underbrace{\tB{\delta\,u}}_{(2)}$ (Đ 03.10) | `s03-01` | (1) theo liên kết · (2) phần bù | $r=u$ trên C cụt: $\delta=\tfrac14$; A: $\tfrac18+\tfrac1{16}=\tfrac3{16}$ | "Trực quan. Người lướt ở nút cụt chọn đều một trang." |
| $F(r)_i=\underbrace{\tA{\beta\textstyle\sum_{j\to i}r_j/d_j}}_{(1)}+\underbrace{\tB{\beta\delta/n}}_{(2)}+\underbrace{\tC{(1-\beta)/n}}_{(3)}$ (Đ 03.11) | `s03-06` | (1) liên kết · (2) bù · (3) dịch chuyển | bốn trang, $r=u$, $\beta=\tfrac45$: $F(u)_{\mathrm A}=\tfrac45\cdot\tfrac38+0+\tfrac1{20}=\tfrac7{20}$ | "Trực quan. Mỗi trang nhận $\ge(1-\beta)/n$." |
| $\lVert r^t-r^*\rVert_1\le\beta^t\underbrace{\lVert r^0-r^*\rVert_1}_{\le2}$ (ĐL 03.15(c)) | `s03-10` | nhãn "$\le\lVert r^0\rVert_1+\lVert r^*\rVert_1=2$" dưới ngoặc | giao điểm 86, 118 trên hình `co-l1-slide.svg` | "Trực quan. Mỗi vòng, khoảng cách tới $r^*$ còn không quá $\beta$ lần." |
| $\lVert r^{t+1}-r^*\rVert_1\le\underbrace{\tfrac{\beta}{1-\beta}}_{(1)}\underbrace{\Delta_t}_{(2)}$ (HQ 03.16) | `s03-12` | (1) $\beta+\beta^2+\cdots$ · (2) đo được | bốn trang, $\varepsilon=10^{-8}$, $\tau=\varepsilon/4$: dừng ở vòng 21; cận 86 (trên trang, vòng 3) | "Trực quan. Quãng tới $r^*$ không quá tổng các bước sau." |
| $S_{\text{dense}}=8n^2$, $S_{\text{adj}}=4(\underbrace{n}_{(1)}+\underbrace{m}_{(2)})$ (MĐ 03.19) | `s04-02` | (1) mỗi bản ghi một bậc, mã nguồn theo thứ tự · (2) mỗi cạnh một mã đích | bốn trang $48$ byte là việc của sinh viên; số một tỷ trang trên hình | hình `dung-luong-slide.svg` |
| $I=\underbrace{S_{\text{adj}}}_{(1)}+\underbrace{8n\,P_{\text{Map}}}_{(2)}$; $\tD{H}=12(n+m)$ hay $12q$ ở hai cột bảng (MĐ 03.24) | `s04-09` | (1) đọc $L$ một lần · (2) mỗi tác vụ đọc $r$ | bốn trang: $\tD H=144$; có Combine 48 (một tác vụ), 96 (hai tác vụ) | "Trực quan. Combine cần mảng tổng để gộp cặp cùng khóa." |
| $B_{\text{task}}=\underbrace{16n/k}_{(1)}+\underbrace{B_{\text{buf}}}_{(2)}$ (MĐ 03.27(b)) | `s05-05` | (1) $r_b$ và tổng · (2) đệm | $n=10^9$, $k=5$: $B_{\text{task}}=3{,}3\cdot10^9$ (cột thứ tư của bảng) | "Trực quan. Bộ nhớ chia $k$; mỗi $r_b$ đọc $k$ lần." |

**Kết quả chính trên mặt trang** (số hiệu theo ghi chú da4dbec): Đ 03.1–03.3, MĐ 03.4, Đ 03.5 (mạch 1–2); MĐ 03.9 (`s02-08`); Đ 03.10, Đ 03.11, MĐ 03.13, ĐL 03.15, HQ 03.16 (mạch 3; BĐ 03.14 chỉ ở ghi chú diễn giả `s03-11`); Đ 03.18, MĐ 03.19, Đ 03.20, MĐ 03.23, MĐ 03.24 (mạch 4); Đ 03.25, MĐ 03.27, MĐ 03.29 (mạch 5). Mỗi trang ghi số hiệu kết quả tối đa một lần (vòng 1, #6: `s01-02` giữ "Thuật toán 02.27", MĐ 02.21 xuống ghi chú diễn giả; `s04-03` giữ "Thuật toán 02.27").

## 5. Kế hoạch hình (NT25, NT29, NT30)

Bộ sinh hình: `tools/courses/ds-foundation-algorithms/2627-1/img/lec-03/` (thêm hàm cho bản `-slide` và các lớp `-run-k`). Mọi nhãn ≤ 5 âm tiết, chữ ≥ 16 px khi deck rộng 390 px, `role="img"`, `<title>`, `alt` nêu khẳng định và số then chốt. Phần đổi tô bằng viền đậm kèm nhãn chữ. Màu `term-a` … `term-d` chỉ dùng ở `ma-tran-bu-slide.svg`, `ba-phan-f-slide.svg`, `bo-nho-tac-vu-slide.svg` (thanh $H$), `h-ba-cach-slide.svg`. Hình cũ dùng "d⁺", "bẫy nhện", "bước nhảy" (`nut-cut-va-bay-nhen.svg`, `model-*.svg`, `graph-*.svg`) không đặt lên deck mới; bố cục đồ thị bốn trang của `graph-pages.svg` (A trái trên, B phải trên, C trái dưới, D phải dưới) giữ cho mọi hình mới. Chữ mà hình mang không lặp trên mặt trang (NT30); không trang nào bỏ hình để giảm số đếm (vòng 1, #10). Mô tả chi tiết từng hình ở trường "Hình" của trang (mục 6); bảng dưới là danh mục.

| Tệp | Trang | Trạng thái | Khẳng định của hình |
|---|---|---|---|
| `bon-trang-slide.svg` | `s01-06` | mới (bố cục `graph-pages.svg`) | đồ thị bốn trang, tám cạnh, nhãn bậc ra mỗi nút; dải hai thẻ trên đồ thị: ✗ "chữ trong trang / chủ trang tự viết", ✓ "liên kết vào / trang khác đặt", mũi tên từ thẻ ✓ xuống đồ thị; các cạnh chỉ ở hình |
| `lien-ket-vao-slide.svg` | `s01-07` | mới | đồ thị trơn lúc đầu; rồi bốn trang cùng "vào: 2", phần B → A "chia đôi", C → A "dồn hết"; cụm thao túng đẩy X lên đầu, trang giả "giả: không ai trỏ" |
| `chia-diem-slide.svg` | `s01-08` | mới | mọi cạnh mang "?" mờ, riêng A → B viền đậm; nhãn "ra: 3", "ra: 2" như `bon-trang-slide.svg` |
| `chia-diem-ket-qua-run-0..3.svg` | `s01-09` | mới, bộ lớp | lớp "chia tại nguồn: $r_j/d_j$" (C → A "gấp đôi" B → A), lớp "cộng tại đích: Σ" (A "3/8", "điểm mới"), lớp B, C, D "5/24", "điểm mới", "hạng 1", "đồng hạng", "tổng: 1" |
| `truy-van-slide.svg` | `s01-10` | mới | đường ống "truy vấn" → "trang có từ" → "xếp hạng", ô xếp hạng nhận "PageRank" ("không theo truy vấn") và "độ khớp từ"; hộp "Google Search" "một tín hiệu", "NetworkX, Neo4j" "xếp hạng nút" |
| `ma-tran-dac-slide.svg` | `s01-12` | mới | lưới $4\times4$ 8 ô tô, "cột: nguồn", "hàng: đích", "ô tô: số khác 0", "8/16 ô"; thanh log byte ma trận đặc, hai véc-tơ "$16n$", vạch $B_{\max}$ "giả sử", trục "8 byte mỗi số" |
| `cot-a-slide.svg` | `s02-01` | mới | cột A "1/3" trên ba cạnh ra; hàng "tổng cột: 1 1 1 1"; hàng A nét đứt "nguồn: B, C" |
| `nut-cut-bay-slide.svg` | `s02-03` | mới | hai biến thể "C cụt: bỏ C → A", "bẫy C: C → C"; "cột C: toàn 0", "cột C: tổng 1" |
| `nguoi-luot-slide.svg` | `s02-04` | mới | người lướt ở A, "1/12" và "1/4 × 1/3" trên cạnh ra; cột A và B vòng 0–2 "còn đổi"; đường đứt "r*: thôi đổi", "tỷ lệ thời gian"; "giải hệ: cỡ n³" |
| `lap-bon-trang-run-0..3.svg` | `s02-06` ▶ | mới, bộ lớp | cột $r^t$ từng vòng, đường đứt $\tfrac13$, $\tfrac29$, số lệch trên cột A; lớp 3 nhãn "lệch × (−1/2)", ngoặc "B = C = D", "B, D gửi bằng nhau" |
| `ba-do-thi-hong-slide.svg` | `s02-10` | mới | ba đồ thị "C cụt", "bẫy C", "đường ba trang" |
| `ba-do-thi-hong-ket-qua-slide.svg` | `s02-11` | mới | ba ô cùng thang, cột $t=0..3$; "dừng, r ≈ 0", "dừng, C ≈ 1", "dừng nhưng sai", "lệch × (−1)", "chạy hết K", đường đứt "r* có, không tới"; nhãn vi phạm |
| `ma-tran-bu-slide.svg` | `s03-01` | mới | dải "mất 1/4" / "1/16 mỗi trang"; $\bar M$ cột C `term-b`, cột khác `term-a` |
| `bu-c-cut-run-0..5.svg` | `s03-03` ▶ | mới, bộ lớp | lớp theo nhãn bước: "δ = 1/4", "còn 3/4", mũ "1/16"; bóng mờ "không bù" $\tfrac34$, $\tfrac{13}{24}$, $\tfrac{19}{48}$; "Δ ÷ 4 mỗi vòng" |
| `dich-chuyen-slide.svg` | `s03-05` | mới (ý của `model-teleport.svg`) | dải tình trạng ba ô; bẫy C "không cụt: bù = 0", "C: 205/288, tới 1"; nhánh "β: ở lại C", "1 − β: trang bất kỳ", "β = 4/5", năm ô "mỗi bước: 1/5", "≈ 1 lần mỗi 5 bước"; đồ thị đường "vẫn Δ = 2/3", hàng chỉ số bước, hai hàng vị trí "B: bước chẵn", "B: cả bước lẻ", "hết nhịp chẵn lẻ" |
| `ba-phan-f-slide.svg` | `s03-06` | mới | cột chồng `term-a`/`term-b`/`term-c` cho bốn trang và "C cụt: vòng 1", tổng "1/5", "4/15" trên đỉnh cột C cụt |
| `pagerank-bon-trang-run-0..4.svg` | `s03-08` ▶ | mới, bộ lớp | "δ = 0"; cột $z$; "giữ 4/5, nộp 1/5", hộp quỹ "1/5 ÷ 4 = 1/20", mũ "chia đều"; A "7/20: về gần 1/4"; vòng 2; đường đứt $r^*$; "Δ = 2/25 ≤ τ: dừng"; không màu `term-*` |
| `truoc-sau-slide.svg` | `s03-09` | mới (bố cục `s02-11`) | ba ô trước/sau: tổng $1,1,1$; C $0{,}42\to0{,}57\to\tfrac{95}{148}$, "C vẫn cao nhất", "A, B, D > 0"; $\Delta_t$ $0{,}53$, $0{,}43$, $0{,}34$ "× 4/5 mỗi vòng", đường đứt $r^*$ "sau: tới r*"; dải tình trạng "đã sửa" |
| `co-l1-slide.svg` | `s03-10` | mới (thay `visual-contraction.svg`) | cận $2\cdot0{,}8^t$; đường "co đúng β"; bốn trang "× 0,4: nhanh hơn", chấm $\tfrac4{175}$ "r² chạy tay"; đường $2\cdot0{,}85^t$; giao điểm "86", "118"; thẻ ngoài khung "tốt nhất: 1 vòng" |
| `co-hai-lan-chay-slide.svg` | `s03-11` | mới (vòng 2, C1) | hai lần chạy trên đồ thị đường, ba cột mỗi vòng cho mỗi véc-tơ; khoảng cách $\tfrac43\to\tfrac{16}{15}\to\tfrac{64}{75}$ "× 4/5"; đường đứt $r^*$ "cả hai tới đây"; ô "vì sao không giãn" ($v=(1,0,-1)$, "trái dấu: triệt", "2 → 0"); hàng mờ "β = 1: không co" |
| `nhom-x-slide.svg` | `s03-13` | mới (vẽ lại `note-hinh-5-8.svg`) | nhóm bốn trang "mọi cặp: hai chiều", mỗi trang trỏ tới X "X: nút cụt" |
| `dung-luong-slide.svg` | `s04-02` | mới | thang log: "ma trận đặc" $8\cdot10^{18}$, "danh sách" $4{,}4\cdot10^{10}$ "L: chia, đọc dần", "véc-tơ r" $8\cdot10^9$ "giả thiết: giữ cả r" |
| `y-tuong-mapreduce-slide.svg` | `s04-03` | mới | hộp "lượt trước Map" ("δ = 0 → c = 1/20"); bản ghi "A · 3 · B, C, D" phát ba cặp $\tfrac1{12}$ và cặp khởi tạo đứt "luôn tới Reduce"; Reduce khóa A "chưa Combine", "chỉ thấy khóa A", thẻ "0", "1/8 · từ B", "1/4 · từ C" → "z = 3/8" → "×4/5 + 1/20" → "7/20"; "chia tại nguồn", "cộng tại đích" |
| `mapreduce-hai-tac-vu-run-0..4.svg` | `s04-05`, `s04-06` ▶ | mới (từ `note-mapreduce-hai-tac-vu.svg`) | lớp 0 hai tác vụ, "r = u, β = 4/5"; lớp 1 "không nút cụt", "δ = 0, c = 1/20"; lớp 2 *phát cặp*, "1/4 ÷ 3", "÷ 2", "÷ 1"; lớp 3 *gộp*, "khóa A"; lớp 4 gom theo khóa, danh sách $L_i$, "khóa A: 2 cặp" (vòng 3 bỏ lớp hoàn tất) |
| `bo-nho-tac-vu-slide.svg` | `s04-10` | mới | trái: tác vụ 1 "chỉ cần nửa r", "cột A, B: dải dọc", mảng tổng 4 ô "tổng cho cả 4 trang", "đọc ghi lặp" với đĩa; phải: thanh một tỷ trang cùng thang, vạch $B_{\max}$ "giả sử", sau vạch ngăn thanh $H$ "qua mạng", "nếu bỏ Combine" tô `term-d` |
| `luoi-khoi-slide.svg` | `s05-01` | mới (thay `rlarge-blocks-grid.svg`) | lưới $2\times2$ có ô số của $M_0$, "hàng: đích", "cột: nguồn", số cạnh 2, 2, 3, 1; $M_{21}$ "đọc r₁"; "A: 1/8 + 1/4" với thẻ "từ M₁₁", "từ M₁₂"; "r = 1/4 mỗi trang"; "dải dọc: giữ 4 tổng" song song "khối: giữ 2 tổng" |
| `lap-khoi-run-0..5.svg` | `s05-03` ▶ | mới, bộ lớp (vòng 2 #66, vòng 3) | lưới $2\times2$ rỗng với $V_1$, $V_2$; mỗi lớp một khối với cạnh và bản ghi, ô bậc trống viền đậm; lớp 5 phủ số bậc |
| `khoi-bon-trang-run-0..5.svg` | `s05-04` ▶ | mới, bộ lớp | lớp 0 bốn hộp khối và bốn hộp Reduce; mỗi lớp một khối với thẻ cặp chỉ ghi đích và "+", cặp khởi tạo đứt; lớp cuối "mỗi trang 2 thẻ", "3/8 → 7/20", "5/24 → 13/60" |
| `hang-khoi-slide.svg` | `s05-06` | mới | trái "$k^2$ khối": A nhận 2 mũi tên; phải "hàng khối": "z₁: giữ suốt", "r_b: đổi lần lượt", "bộ nhớ vẫn 16n/k" |
| `hang-khoi-run-0..4.svg` | `s05-08` ▶ | mới, bộ lớp | hộp bộ nhớ hai ngăn: $r_1=(\tfrac14,\tfrac14)$ rồi $r_2$ "thay r₁"; $z$ sau từng khối; hai thẻ hoàn tất; lớp 4 tác vụ 2 mờ, "4 cặp" |
| `h-ba-cach-slide.svg` | `s05-10` | mới | thang log một tỷ trang: thanh MapReduce có Combine "≤" gạch chéo "không vừa bộ nhớ", "$k^2$ khối ≤", "hàng khối"; thanh cận trên nét đứt với "≤" |
| `mot-ty-trang-run-0..2.svg` | `s06-03` | mới, bộ lớp (lớp 2 trục tuyến tính 0–$2\cdot10^{10}$) | lớp "chấm: duy nhất" ("β = 4/5", "÷ 3", 9/28, 19/84 với thanh "tỷ lệ thời gian", "1 − β: nhảy", "khi 0 < β < 1"); lớp "số vòng: 118" ("β = 0,85", "≤ 2: xa nhất", "mọi đồ thị", "Δ ≤ τ: dừng"); lớp "tính: hàng khối" (ba lưới $5\times5$, thanh MapReduce vượt $B_{\max}$, năm thanh dưới, "k ≥ 4,1 nên 5", "H = 1,2·10¹⁰", "× 118: 1,4·10¹²") |
| `luoi-k-1-2-4-slide.svg` | `s06-05` | mới (vòng 2 #78, vòng 3) | ba lưới bốn trang $k=1,2,4$; ngoặc mỗi bản ghi, thẻ mỗi cặp; "R = 4, 7, 8", "q = 4, 8, 12 = n + m", "khối chéo: cặp (i, 0)" |
| `ex-fig-54.svg`, `ex-fig-57.svg` | `s07-01`, `s07-03`, `s07-08` | dùng lại (hình bài tập) | không sửa |

Tổng: 33 hình mới (24 tệp đơn, 9 bộ lớp `-run-k`), 2 hình bài tập dùng lại.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên và bằng chứng; mặt trang (chữ cuối hay gần cuối); hình; fragment; tóm tắt ghi chú diễn giả kèm nguồn; quyết định (deck dựng lại: mọi trang "thêm"); số đếm đo bằng bộ mô phỏng `chk-sb-dem2.py` (mục 2); `note-topic-id`; mục tiêu (NT34, số theo `s01-03`). Số đếm ghi dạng "đo/trần"; người viết deck đo lại bằng `deck_lint.py` và ghi vào `review-log.md`.

### Mạch 1 — Mở đầu (`#/1`, 12 trang, 15 phút)

Khung NT11 (`s01-01` … `s01-05`), rồi mỗi bài toán đi đủ ba bước đầu của NT-DSFA-14 (vòng 1, #15): bài toán xếp hạng (`s01-06`), ví dụ (`s01-07` phi ví dụ đếm liên kết vào; `s01-08`, `s01-09` một vòng chia điểm, ví dụ tính tay của mạch), ứng dụng (`s01-10`); bài toán tính một vòng trên đồ thị lớn (`s01-11`), ví dụ và ứng dụng (`s01-12`). Không có trang tiêu đề mạch (bìa mở mạch). Fragment ở `s01-07`, `s01-09`, `s01-10` (mạch mở đầu, NT-DSFA-16 c).

#### `lec03-s01-01` — PageRank: mô hình và tính toán (bìa)

- **Mặt trang:** nhãn "Bài 03"; `h1` "PageRank: mô hình và tính toán"; luận điểm `p.thesis` "Một trang quan trọng khi được các trang quan trọng trỏ tới." (12 âm tiết ≤ 22, một câu, không `<br>`); dòng học phần, học kỳ; dòng ghi công "Dựa trên Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, Chương 5 (mmds.org)".
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 90 âm tiết):** luận điểm là định nghĩa đệ quy của điểm; điều kiện để nó cho đúng một kết quả (bù nút cụt, bước dịch chuyển, $\beta<1$) và cách tính trên một tỷ trang (MapReduce, chia khối) là nội dung bốn mạch sau. Bài 02 cho phép nhân ma trận–véc-tơ bằng MapReduce; bài này dùng nó cho một ma trận cụ thể. Nguồn: ghi chú, phần mở đầu; Leskovec và cộng sự 2020, §5.1, tr. 175–176.
- **Quyết định:** thêm (luận điểm đổi so với `outline.md` §2, mục 12). **Số đếm:** không tính (bìa). **note-topic-id:** `lec-03-topic-01`. **Mục tiêu:** —.

#### `lec03-s01-02` — Tiên quyết và quy ước

- **Mục đích:** nhắc các kết quả Bài 02 sẽ dùng và đặt ký hiệu đồ thị.
- **Việc của sinh viên; bằng chứng:** nêu lại $I$, $H$ của Bài 02 khi gặp ở `s04-09`.
- **Mặt trang:** ba mục danh sách (#7):
  - "**Nhắc lại:** nhân ma trận–véc-tơ bằng MapReduce (Thuật toán 02.27)."
  - "$I$, $H$: số byte vào Map, vào Reduce."
  - "**Ký hiệu:** đồ thị có hướng $G=(V,E)$, $n$ trang, $m$ cạnh; $d_j$: bậc ra (out-degree) của trang $j$; $\lVert x\rVert_1=\sum_i\lvert x_i\rvert$."
- **Hình:** không.
- **Ghi chú diễn giả:** cạnh $j\to i$ khi trang $j$ có ít nhất một liên kết tới $i$; nhiều liên kết gộp một cạnh; khuyên được phép. Phân phối là véc-tơ không âm có tổng 1; $u=(1/n,\ldots,1/n)$. Combine đúng khi Reduce có dạng $\phi(\bigoplus L)$ (Mệnh đề 02.21); điều kiện này quyết định chỗ cộng $c$ ở mạch 4. Nguồn: ghi chú, Kiến thức tiên quyết, Bảng ký hiệu, Đ 03.1; Bài 02 TL 02.20, MĐ 02.21, TL 02.27.
- **Quyết định:** thêm; một số hiệu kết quả trên trang (#6). **Số đếm:** 37/40. **note-topic-id:** `lec-03-topic-01`. **Mục tiêu:** —.

#### `lec03-s01-03` — Mục tiêu học tập

- **Mặt trang:** danh sách đánh số, mỗi dòng một động từ và một đối tượng, ≤ 12 âm tiết (NT34, NT11):
  1. "Lập ma trận liên kết của đồ thị web."
  2. "Chạy tay phép lặp lũy thừa."
  3. "Chỉ ra hậu quả của nút cụt và bẫy liên kết."
  4. "Tính PageRank có bước dịch chuyển."
  5. "Chọn số vòng lặp từ định lý co."
  6. "Viết một vòng PageRank bằng một công việc MapReduce."
  7. "Tính bộ nhớ và byte một vòng khi chia khối."
- **Hình:** không.
- **Ghi chú diễn giả:** mục tiêu 1–3 thuộc mạch 2, 4–5 mạch 3, 6 mạch 4, 7 mạch 4–5; mỗi mục tiêu có bài tập trên lớp hay về nhà. Nguồn: ghi chú, Mục tiêu học tập.
- **Quyết định:** thêm; tiêu đề theo NT11 (#23); dòng 1, 3, 7 rút gọn từ ghi chú để ≤ 12 âm tiết (mục 12). **Số đếm:** 59/60. **note-topic-id:** `lec-03-topic-01`. **Mục tiêu:** —.

#### `lec03-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`, mỗi mục một liên kết:
  1. "Mở đầu"
  2. "Xếp hạng trang: phép lặp lũy thừa"
  3. "Bù nút cụt và bước dịch chuyển"
  4. "Tính trên đồ thị lớn: một vòng MapReduce"
  5. "Chia khối và gộp theo hàng khối"
  6. "Tổng kết"
  7. "Bài tập trên lớp"
  - "**Đọc trước:** ghi chú Bài 03, Mục 1."
- **Hình:** không.
- **Ghi chú diễn giả:** hai bài toán, mỗi bài một thuật toán chính và các cải tiến: mạch 2 và 3 cho bài toán xếp hạng, mạch 4 và 5 cho bài toán tính trên đồ thị lớn. Nguồn: ghi chú, phần mở đầu.
- **Quyết định:** thêm; ngoại lệ `NOTECOPY` (tên mạch trùng tên mục của ghi chú, mục 11). **Số đếm:** 45/60. **note-topic-id:** `lec-03-topic-01`. **Mục tiêu:** —.

#### `lec03-s01-05` — Vấn đề trung tâm

- **Mặt trang:** một hộp, ba dòng (#7, #14):
  - "**Câu hỏi:** web có $n=10^9$ trang, $m\approx10^{10}$ liên kết."
  1. "Chấm điểm mỗi trang chỉ từ các liên kết thế nào?"
  2. "Tính các điểm đó thế nào khi một máy không giữ nổi đồ thị và các véc-tơ điểm?"
- **Hình:** không (một hộp, NT11).
- **Ghi chú diễn giả (khoảng 110 âm tiết, câu trả lời từng mạch chỉ ở đây):** mạch 2 cho quy tắc chia điểm lặp lại và ba đồ thị làm nó hỏng; mạch 3 sửa bằng bù nút cụt và bước dịch chuyển, 118 vòng cho sai số $10^{-8}$ với $\beta=0{,}85$; mạch 4 tính một vòng bằng một công việc MapReduce trên danh sách liên kết ra, mỗi tác vụ cần $1{,}6\cdot10^{10}$ byte; mạch 5 chia theo hàng khối, $k=5$, mỗi tác vụ $3{,}3\cdot10^9$ byte, $H=1{,}2\cdot10^{10}$ byte mỗi vòng. Số $10^9$, $10^{10}$: MMDS §5.2.1, tr. 190. Nguồn: ghi chú, phần mở đầu, Tình huống 03.1.
- **Quyết định:** thêm; vế (2) không nhắc ma trận (chưa định nghĩa ở mạch 1); đề xuất sửa câu hỏi trung tâm của ghi chú ở mục 13. **Số đếm:** 38/40. **note-topic-id:** `lec-03-topic-01`. **Mục tiêu:** —.

#### `lec03-s01-06` — Bài toán xếp hạng trang theo liên kết

- **Bước:** NT-DSFA-14 bước 1 (bài toán 1).
- **Mục đích:** phát biểu bài toán bằng đầu vào, đầu ra trên đồ thị bốn trang.
- **Việc của sinh viên; bằng chứng:** đọc $d_j$ của mỗi trang trên hình; nêu hai điều kiện của một phân phối.
- **Mặt trang:**
  - "**Đầu vào:** đồ thị web (web graph) $G$."
  - "**Đầu ra:** véc-tơ điểm $r$, một phân phối: $r_i\ge0$, $\sum_ir_i=1$."
  - "**Mô hình:** $G$, $r$ vừa một máy; đếm phép toán."
- **Hình:** `bon-trang-slide.svg` (nhãn bậc ra trên mỗi nút; các cạnh chỉ ở hình, #4, #16); trên đồ thị một dải hai thẻ: thẻ trái nền xám, gạch chéo, dấu ✗, "chữ trong trang / chủ trang tự viết"; thẻ phải viền đậm, dấu ✓, "liên kết vào / trang khác đặt", mũi tên từ thẻ ✓ xuống đồ thị (vòng 2 #14, vòng 3).
- **Ghi chú diễn giả:** đồ thị bốn trang là MMDS Hình 5.1, dùng suốt bài: A trỏ tới B, C, D; B tới A, D; C tới A; D tới B, C. Xếp theo từ trong trang bị thư rác theo từ (term spam) đánh lừa vì chủ trang tự viết; liên kết tới một trang do trang khác đặt. Tổng 1 để điểm so được giữa các đồ thị; thứ tự trang theo điểm giảm suy ra từ $r$. Lý do dùng liên kết (chuyển từ mặt trang): từ khóa dễ giả, liên kết do trang khác đặt. Nguồn: ghi chú Đ 03.1, VD 03.1, §1.1; Leskovec và cộng sự 2020, Hình 5.1, tr. 177; §5.1.1.
- **Quyết định:** thêm; bỏ dòng cạnh, vế "thứ tự trang theo điểm giảm" (#16) và dòng lý do (sang ghi chú diễn giả, #1); vòng 2: động cơ của bài toán do hai thẻ trên hình mang (#14); vòng 3: hai thẻ có phán quyết ✗/✓, "tự viết" thay "tự chép"; mục tiêu 2 thay 1 (trang không có ma trận) (vòng 3, #7). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-02`. **Mục tiêu:** 2.

#### `lec03-s01-07` — Ví dụ: đếm liên kết vào

- **Bước:** bước 2 (ví dụ; cách đếm làm phi ví dụ).
- **Mục đích:** cho thấy đếm liên kết vào không phân biệt bốn trang và dễ bị thao túng.
- **Việc của sinh viên; bằng chứng:** đếm bậc vào của A–D; chỉ phần B và C gửi cho A khác nhau.
- **Mặt trang:**
  - "Bậc vào (in-degree) bằng nhau: đồng hạng."
  - "Cụm $10^6$ trang giả trỏ tới X: X đứng đầu."
  - "**Kết luận:** liên kết mang điểm nguồn chia cho bậc ra nguồn."
- **Hình:** `lien-ket-vao-slide.svg` (trái: bốn trang, mỗi nút "vào: 2", cạnh B → A nhãn "chia đôi", cạnh C → A nhãn "dồn hết"; phải: X và cụm nhãn "cụm thao túng", trang của cụm nhãn "giả: không ai trỏ", vòng 2 #17).
- **Fragment:** mặt trang ban đầu: đồ thị bốn trang không nhãn, để sinh viên đếm bậc vào; 0: nhãn "vào: 2", "chia đôi", "dồn hết" cùng dòng 1; 1: nửa phải cùng dòng 2; 2: dòng Kết luận (mạch mở đầu, NT-DSFA-16 c; vòng 3).
- **Ghi chú diễn giả:** bậc vào A: từ B, C; B: từ A, D; C: từ A, D; D: từ A, B. B chia điểm cho hai trang nên gửi A một nửa; C chỉ trỏ tới A nên gửi A tất cả. Cụm thao túng (spam farm): trang giả tạo không tốn kém nên đếm phiếu bị đẩy lên; nếu điểm của trang giả nhỏ thì phiếu của chúng nhỏ. PageRank không miễn nhiễm cụm thao túng: sau khi có bước dịch chuyển (mạch 3), mỗi trang giả nhận ít nhất $(1-\beta)/n$, nên cụm vẫn nâng được X (MMDS §5.4, Bài 04). Nguồn: ghi chú VD 03.2; Leskovec và cộng sự 2020, §5.1.1, tr. 175–176.
- **Quyết định:** thêm; vòng 2: Kết luận nêu quy tắc, nhãn trang giả (#17); vòng 3: đồ thị trơn lúc đầu để sinh viên tự đếm; Kết luận ở fragment riêng (vòng 3, #8). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-02`. **Mục tiêu:** 2.

#### `lec03-s01-08` — Ví dụ: một vòng chia điểm

- **Bước:** bước 2, ví dụ tính tay của mạch (phần câu hỏi, NT33).
- **Mục đích:** đặt quy tắc chia điểm bằng lời và hỏi phần một liên kết mang.
- **Việc của sinh viên; bằng chứng:** chọn một phương án; nêu hiểu nhầm sau một phương án sai.
- **Mặt trang:**
  - "Mỗi trang chia đều $\tfrac14$ cho các trang nó trỏ tới."
  - "**Câu hỏi:** liên kết A → B mang bao nhiêu điểm? (A) $\tfrac1{12}$ (B) $\tfrac18$ (C) $\tfrac1{16}$ (D) $\tfrac14$"
- **Hình:** `chia-diem-slide.svg` (mọi cạnh mang "?" mờ; riêng A → B viền đậm, #18; giữ nhãn "ra: 3", "ra: 2" như hình bốn trang, vòng 2 #18).
- **Ghi chú diễn giả (hiểu nhầm của mỗi phương án sai):** (B) chia theo bậc vào của B (2); (C) chia cho $n=4$; (D) mỗi liên kết mang trọn điểm của nguồn. Đúng là (A): A có bậc ra 3. Mỗi trang cộng các phần nhận được. Nguồn: ghi chú VD 03.3.
- **Quyết định:** thêm; mũi tên trong câu hỏi viết bằng KaTeX $\mathrm A\to\mathrm B$ trên deck (`ARROW`, #4). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-02`. **Mục tiêu:** 2.

#### `lec03-s01-09` — Ví dụ: một vòng chia điểm, lời giải

- **Bước:** bước 2, lời giải; công thức chia điểm (Đ 03.2) có nhãn (NT31).
- **Mục đích:** cho kết quả một vòng và công thức $z_i$.
- **Việc của sinh viên; bằng chứng:** tính $z_{\mathrm B}$ theo cùng cách ($\tfrac5{24}$).
- **Mặt trang:**
  - "**Lời giải:** (A): bậc ra của A là 3."
  - $$z_i=\sum_{j\to i}\underbrace{r_j}_{(1)}\Big/\underbrace{d_j}_{(2)}$$
  - "(1) điểm nguồn · (2) bậc ra nguồn" (`.formula-legend`)
  - $$z_{\mathrm A}=\underbrace{\tfrac{1/4}{2}}_{\mathrm B}+\underbrace{\tfrac{1/4}{1}}_{\mathrm C}=\tfrac38$$
  - $$z_{\mathrm B}=z_{\mathrm C}=z_{\mathrm D}=\tfrac1{12}+\tfrac18=\tfrac5{24}$$
  - "**Trực quan.** Mọi trang cùng lúc chia hết điểm cũ: tổng vẫn 1."
- **Hình:** `chia-diem-ket-qua-run-0..3.svg` (vòng 2 #19, vòng 3): lớp 0 điểm $\tfrac14$ mỗi trang; lớp 1 đề mục "chia tại nguồn: $r_j/d_j$": phần mang trên mỗi cạnh, C → A ($\tfrac14$) nhãn "gấp đôi" so với B → A ($\tfrac18$); lớp 2 đề mục "cộng tại đích: Σ": A viền đậm "3/8", nhãn "điểm mới"; lớp 3 B, C, D "5/24" nhãn "điểm mới", A nhãn "hạng 1", B, C, D nhãn "đồng hạng", góc dưới "tổng: 1".
- **Fragment:** 0: lời giải, lớp 0; 1: công thức và chú giải, lớp 1; 2: dòng $z_{\mathrm A}$, lớp 2; 3: dòng $z_{\mathrm B}$, lớp 3; 4: Trực quan (mạch mở đầu). Thứ hạng do hình mang.
- **Ghi chú diễn giả:** A đứng đầu; B, C, D đồng hạng (hình lớp 3: thứ hạng chỉ biết khi đủ bốn điểm). Vòng chia điểm là đồng bộ: mọi $z_i$ tính từ cùng $r$. Nếu cập nhật ngay theo thứ tự A, B, C, D thì tổng sau vòng là $\tfrac98$, không còn là phân phối. Nhãn dưới hai số hạng của $z_{\mathrm A}$ là nguồn của phần đó. Nguồn: ghi chú VD 03.3, Đ 03.2; Leskovec và cộng sự 2020, Ví dụ 5.1, tr. 177.
- **Quyết định:** thêm; liên kết sang vòng hai đặt ở `s01-10` (#19); vòng 2: $z_{\mathrm B}$ tách lớp và fragment riêng, nhãn thứ hạng trên hình, Trực quan nói "cùng lúc" (#19); vòng 3: "hạng 1" sang lớp 3, "điểm mới" từ lớp 2; đề mục lớp nối hai phần công thức (vòng 3, #9). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-02`. **Mục tiêu:** 2.

#### `lec03-s01-10` — Ứng dụng của bài toán xếp hạng; một vòng chưa đủ

- **Bước:** bước 3 (ứng dụng của bài toán 1), trả lời câu hỏi của mạch phần "chấm điểm".
- **Mục đích:** gắn bài toán xếp hạng với máy tìm kiếm và phân tích mạng; cho thấy một vòng chưa đủ.
- **Việc của sinh viên; bằng chứng:** tính $z_{\mathrm A}$ vòng hai từ $(\tfrac38,\tfrac5{24},\tfrac5{24},\tfrac5{24})$ ($\tfrac5{16}$).
- **Mặt trang:**
  - "A qua hai vòng: $\tfrac14\to\tfrac38\to\tfrac5{16}$, còn đổi."
  - "**Kết luận:** trang quan trọng khi được trang quan trọng trỏ tới: cần điểm mà một vòng giữ nguyên."
- **Hình:** `truy-van-slide.svg` (đường ống ba ô "truy vấn", "trang có từ", "xếp hạng"; ô "xếp hạng" nhận hai mũi tên "PageRank" (nhãn "không theo truy vấn", vòng 3) và "độ khớp từ"; hai hộp bên "Google Search" nhãn "một tín hiệu", "NetworkX, Neo4j" nhãn "xếp hạng nút", vòng 2 #15).
- **Fragment:** 0: dòng hai vòng, $\tfrac5{16}$ hiện sau cùng; 1: Kết luận; 2: hình ứng dụng (mạch mở đầu, NT-DSFA-16 c; vòng 2 #16; vòng 3: ví dụ đi liền ví dụ, ứng dụng đóng trang).
- **Ghi chú diễn giả (nguồn bắt buộc, NT-DSFA-14 bước 3):** theo Google Search Central, PageRank vẫn là một phần của các hệ thống xếp hạng lõi ("A Guide to Google Search Ranking Systems"); máy tìm kiếm xét các trang chứa từ của truy vấn rồi xếp chúng (MMDS §5.1.6); NetworkX `pagerank` và Neo4j Graph Data Science tính cùng điểm trên đồ thị bất kỳ, hệ số mặc định 0,85 (định nghĩa ở mạch 3). Câu "Kết luận" là câu trả lời câu hỏi của mạch phần chấm điểm và mở mạch 2. Nguồn: ghi chú §1.1, NX 03.7, NX 03.17.
- **Quyết định:** thêm (tách từ trang ứng dụng chung, #15); vòng 2: bỏ dòng lặp đường ống (hình mang), Kết luận nối luận điểm ở bìa, $\tfrac5{16}$ hiện bằng fragment (#16); hình theo #15; vòng 3: tiêu đề nói hai thông điệp; "còn đổi"; nhãn "không theo truy vấn"; đảo fragment (vòng 3, #10). **Số đếm:** 26/30. **note-topic-id:** `lec-03-topic-02`. **Mục tiêu:** 2.

#### `lec03-s01-11` — Bài toán tính một vòng trên đồ thị lớn

- **Bước:** bước 1 (bài toán 2).
- **Mục đích:** phát biểu bài toán thứ hai bằng đầu vào, đầu ra, mô hình và giới hạn tài nguyên.
- **Việc của sinh viên; bằng chứng:** nêu ba đại lượng cần nhỏ: bộ nhớ một tác vụ, $I$, $H$.
- **Mặt trang:**
  - "**Đầu vào:** $G$ một tỷ trang; véc-tơ $r$."
  - "**Đầu ra:** véc-tơ điểm sau một vòng."
  - "**Mô hình:** cụm máy chạy MapReduce; mỗi tác vụ giữ không quá $B_{\max}$ byte, ít hơn hai véc-tơ điểm ($16n$); đếm byte $I$, $H$."
- **Hình:** không.
- **Ghi chú diễn giả:** bài toán 1 đếm phép toán trên một máy; bài toán 2 giữ phép tính nhưng đổi tài nguyên: dữ liệu không vừa một máy, chi phí là byte đọc và truyền. $16n$ là hai véc-tơ $r$, $z$, mỗi số 8 byte. Một vòng là một phép nhân ma trận–véc-tơ, việc Thuật toán 02.27 làm. Nguồn: ghi chú §1.2; Leskovec và cộng sự 2020, §5.2, tr. 189–190.
- **Quyết định:** thêm (#20); vòng 2: Đầu ra đúng cho cả $z$ lẫn $F(r)$, không ghi tên mạch (#2); giải nghĩa $16n$ (#21). **Số đếm:** 39/40. **note-topic-id:** `lec-03-topic-03`. **Mục tiêu:** 6.

#### `lec03-s01-12` — Ví dụ và ứng dụng: ma trận của một tỷ trang

- **Bước:** bước 2 và 3 của bài toán 2 (ví dụ, ứng dụng).
- **Mục đích:** cho thấy bằng số vì sao không lưu ma trận đặc và vì sao cần cụm máy.
- **Việc của sinh viên; bằng chứng:** kiểm lại $8n^2$, $16n$, $m/n^2$ trên hình với $n=10^9$, $m=10^{10}$ (vòng 2 #8).
- **Mặt trang:**
  - "Ô khác 0: tỷ trang $10^{-8}$."
  - "**Ứng dụng:** Spark GraphX lặp PageRank trên cụm; web cần cỡ 50 vòng."
  - "Chỉ lưu cạnh, đọc dần; hai véc-tơ vẫn vượt $B_{\max}$."
- **Hình:** `ma-tran-dac-slide.svg` (trái: lưới $4\times4$ của bốn trang, 8 ô tô, nhãn trục "cột: nguồn", "hàng: đích", chú thích "ô tô: số khác 0", dưới lưới "8/16 ô"; phải: hai thanh thang log byte "ma trận đặc" $8\cdot10^{18}$, "hai véc-tơ" $16n=1{,}6\cdot10^{10}$ và vạch $B_{\max}=4\cdot10^9$ nhãn "giả sử"; trục ghi "8 byte mỗi số"; vòng 2 #8; vòng 3: nhãn "cỡ 50 vòng" rời thanh hai véc-tơ, sang dòng ứng dụng).
- **Ghi chú diễn giả:** ma trận đặc (dense matrix) $8n^2=8\cdot10^{18}$ byte; hai véc-tơ $16n=1{,}6\cdot10^{10}$ byte; tỷ lệ ô khác 0 $m/n^2=10^{-8}$. Theo MMDS §5.2, tr. 189, xếp hạng web cần cỡ 50 vòng, mỗi vòng một phép nhân ma trận–véc-tơ; số này của MMDS về xếp hạng web, không phải số đo của GraphX; dòng ứng dụng nêu hai vai trò: GraphX chạy mỗi vòng trên cụm, web cần cỡ 50 vòng như thế. Spark GraphX lặp PageRank, mỗi vòng một lượt tính trên đồ thị phân tán. $B_{\max}=4\cdot10^9$ là giả định của học phần (ghi chú §4.4). Nguồn: ghi chú VD 03.4, §1.2, NX 03.22; Apache Spark, "GraphX Programming Guide".
- **Quyết định:** thêm (gộp ví dụ ma trận đặc với ứng dụng bài toán 2, #15, #21); vòng 2: sửa câu ứng dụng (số 50 là của MMDS), "cỡ 50 vòng" thành nhãn hình, nhãn trục lưới, bỏ thanh "các cạnh", việc "kiểm lại" (#8); vòng 3: "cỡ 50 vòng" rời thanh "hai véc-tơ" (gán sai chỗ) sang dòng ứng dụng, gắn với web; ô và byte cùng đơn vị ("ô tô: số khác 0"); "đọc dần"; "$16n$" trên thanh (vòng 3, #11). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-03`. **Mục tiêu:** 7.

### Mạch 2 — Xếp hạng trang: phép lặp lũy thừa (`#/2`, 13 trang, 25 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán xếp hạng: tính chất (`s02-01` … `s02-03`), ý tưởng (`s02-04`), listing (`s02-05`), chạy tay ▶ (`s02-06`), cài đặt (`s02-07`), đánh giá: tính đúng (`s02-08`), chi phí (`s02-09`), giới hạn bằng câu hỏi của mạch (`s02-10`, `s02-11`), bài tập (`s02-12`). Cải tiến ở mạch 3.

#### `lec03-s02-00` — Xếp hạng trang: phép lặp lũy thừa (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." trong `span.strand-number`; `h2` "Xếp hạng trang: phép lặp lũy thừa"; `p.strand-lead` "Tìm véc-tơ điểm mà một vòng chia điểm giữ nguyên bằng cách lặp, và chỉ ra đồ thị làm phép lặp hỏng." (23 âm tiết ≤ 25, một nghĩa của "điểm" (vòng 3), không công thức, vòng 2 #22); `p.strand-keys` "ma trận liên kết · nút cụt · bẫy liên kết · điểm cố định · độ thay đổi".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** mạch 1 để lại một vòng chia điểm trên bốn trang, $(3/8,5/24,5/24,5/24)\ne u$. Mạch này viết vòng đó thành phép nhân với một ma trận, lặp nó, đếm chi phí, và tìm ba đồ thị làm phép lặp hỏng; mạch 3 sửa ba chỗ hỏng đó.
- **Quyết định:** thêm. **Số đếm:** 0 (trang tiêu đề). **note-topic-id:** `lec-03-topic-04`. **Mục tiêu:** 1, 2, 3.

#### `lec03-s02-01` — Ma trận liên kết

- **Bước:** bước 4 (tính chất), phần định nghĩa.
- **Mục đích:** định nghĩa $M_0$ theo cột và lập nó cho bốn trang.
- **Việc của sinh viên; bằng chứng:** hàng A của $M_0$ có tổng $\tfrac32$: giải thích vì sao ma trận vẫn đúng (hàng là các nguồn trỏ tới A; chỉ cột có tổng 1, ghi chú sau Ví dụ 03.5) (vòng 3: biến thể C cụt chưa định nghĩa ở trang này).
- **Mặt trang:**
  - "**Định nghĩa.** Ma trận liên kết (transition matrix) $M_0$: $(M_0)_{ij}=1/d_j$ nếu $j\to i$, bằng 0 nếu không."
  - $$M_0=\begin{pmatrix}0&1/2&1&0\\1/3&0&0&1/2\\1/3&0&0&1/2\\1/3&1/2&0&0\end{pmatrix}$$ (hàng, cột theo A, B, C, D)
  - "Cột $j$: trang $j$ chia điểm; hàng $i$: nguồn trỏ tới $i$."
- **Hình:** `cot-a-slide.svg` (cột A nhãn "1/3" trên ba cạnh ra của A; hàng dưới ma trận "tổng cột: 1 1 1 1"; hàng A nét đứt nhãn "nguồn: B, C", #34).
- **Ghi chú diễn giả:** phi ví dụ: ghi các cạnh *vào* A ở cột A cho $(0,1/2,1,0)^{\mathsf T}$, tổng $3/2$, chính là hàng A; đó không phải cột A. Hàng A có hai phần tử khác 0, đúng hai liên kết vào A. Nguồn: ghi chú Đ 03.3, VD 03.5; Leskovec và cộng sự 2020, Ví dụ 5.1, tr. 177.
- **Quyết định:** thêm. **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-05`. **Mục tiêu:** 1.

#### `lec03-s02-02` — Một vòng chia điểm là phép nhân với $M_0$

- **Bước:** bước 4, tính chất (MĐ 03.4) có chứng minh.
- **Mục đích:** nối quy tắc chia điểm của mạch 1 với tích ma trận–véc-tơ; chứng minh khi nào tổng điểm giữ bằng 1.
- **Việc của sinh viên; bằng chứng:** tính hàng D của $M_0u$ ($\tfrac1{12}+\tfrac18=\tfrac5{24}$, vòng 2 #30).
- **Mặt trang:** "**Mệnh đề.**" rồi ba mục (#7):
  - "(a) $(M_0r)_i=\sum_{j\to i}r_j/d_j$."
  - "(b) $M_0\ge0$; cột $j$ có tổng 1 khi $d_j>0$, tổng 0 khi $d_j=0$."
  - "(c) Mọi $d_j>0$ và $r$ là phân phối thì $M_0r$ là phân phối."
  - "Hàng A: $(M_0u)_{\mathrm A}=\tfrac12\cdot\tfrac14+1\cdot\tfrac14=\tfrac38$."
  - "**Chứng minh (c).**" $$\sum_i(M_0r)_i=\sum_jr_j\sum_i(M_0)_{ij}\overset{(b)}{=}\sum_jr_j=1$$
- **Hình:** không.
- **Ghi chú diễn giả:** (a) là định nghĩa tích ma trận–véc-tơ, chỉ còn số hạng của nguồn trỏ tới $i$. Trong chứng minh (c), bước đầu đổi thứ tự hai tổng, bước giữa dùng (b) với mọi $d_j>0$. Một cột toàn 0 làm mất phần $r_j$ của cột đó: mạch này dùng điều đó ở câu hỏi `s02-10`. Tên gọi ma trận ngẫu nhiên theo cột nói ở `s03-04`, nơi $\bar M$ cần nó. Nguồn: ghi chú MĐ 03.4 và chứng minh; Leskovec và cộng sự 2020, §5.1.2, tr. 177–178.
- **Quyết định:** thêm; chứng minh (c) thành công thức hiển thị, dòng thuật ngữ sang `s03-04` (#26); vòng 2: nhãn "(b)" trên dấu bằng dùng (b) (#30). **Số đếm:** 36/40. **note-topic-id:** `lec-03-topic-05`. **Mục tiêu:** 1.

#### `lec03-s02-03` — Nút cụt và bẫy liên kết

- **Bước:** bước 4, tính chất của đồ thị đầu vào (Đ 03.5).
- **Mục đích:** định nghĩa hai cấu trúc trên hai biến thể của bốn trang.
- **Việc của sinh viên; bằng chứng:** chỉ dấu bằng nào trong chứng minh (c) hỏng với C cụt; với bẫy C, cột C tổng 1: đoán điểm dồn về đâu, kiểm ở `s02-11` ("dừng, C ≈ 1") (vòng 3; nhãn "cột C: toàn 0" giữ vì nó nối định nghĩa với tính chất (b)).
- **Mặt trang:**
  - "Nút cụt (dead end): trang có $d_j=0$, tập $\mathcal D$."
  - "Bẫy liên kết (spider trap): tập $T\ne\varnothing$, mọi trang trong $T$ có liên kết ra, chỉ trỏ vào $T$."
- **Hình:** `nut-cut-bay-slide.svg` (hai biến thể cạnh nhau, nhãn "C cụt: bỏ C → A", "bẫy C: C → C", "cột C: toàn 0", "cột C: tổng 1" (vòng 2 #29); C viền đậm; nhãn $T$ quanh C ở biến thể bẫy).
- **Ghi chú diễn giả:** biến thể C cụt bỏ cạnh C → A, có $d=(3,2,0,2)$, cột C toàn 0; biến thể bẫy C thay C → A bằng C → C, có $d=(3,2,1,2)$, $T=\{\mathrm C\}$. Phi ví dụ: $\{\mathrm C\}$ của biến thể C cụt không là bẫy vì C không có liên kết ra. Cả đồ thị bốn trang cũng thỏa định nghĩa bẫy; định nghĩa có ích khi $T$ nhỏ so với $V$. Nguồn: ghi chú Đ 03.5; Leskovec và cộng sự 2020, Hình 5.3 tr. 183, Hình 5.6 tr. 186.
- **Quyết định:** thêm; giữ ở bước 4 (#27 bác bỏ); dòng biến thể chuyển vào nhãn hình (#4); vòng 2: việc không nhắc listing chưa có; nhãn cột C (#29). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-05`. **Mục tiêu:** 3.

#### `lec03-s02-04` — Lặp vòng chia điểm tới một điểm cố định

- **Bước:** bước 5 (ý tưởng; tiêu đề dạng câu 13 âm tiết).
- **Mục đích:** nêu điểm cần tìm ($r^*=M_0r^*$), vì sao một vòng chưa đủ và vì sao lặp.
- **Việc của sinh viên; bằng chứng:** kiểm hàng A của $r^*=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$ trên $M_0$ ở `s02-01`: $\tfrac12\cdot\tfrac29+\tfrac29=\tfrac13$; giải thích vì sao $r^t$ là phân phối vị trí người lướt sau $t$ bước (vòng 3).
- **Mặt trang:**
  - "Người lướt ngẫu nhiên (random surfer) chọn đều liên kết ra: $r^{t+1}=M_0r^t$, $r^0=u$, nên $r^t=M_0^tu$."
  - "Cần điểm cố định (fixed point) $r^*=M_0r^*$: điểm mỗi trang bằng phần nó nhận."
- **Hình:** `nguoi-luot-slide.svg` (trái: người lướt ở A, nhãn "1/12" trên ba cạnh ra của A, một cạnh ghi "1/4 × 1/3"; phải: ba nhóm cột $r^0$, $r^1$, $r^2$, cột A $\tfrac14$, $\tfrac38$, $\tfrac5{16}$, cột B, C, D $\tfrac14$, $\tfrac5{24}$, $\tfrac{11}{48}$, nhãn "còn đổi"; đường đứt ở $\tfrac13$ và $\tfrac29$ nhãn "r*: thôi đổi", "tỷ lệ thời gian"; góc dưới "giải hệ: cỡ n³", #24, vòng 2 #24).
- **Ghi chú diễn giả:** nếu ở bước $t$ người lướt ở $j$ với xác suất $r^t_j$ thì tới $i$ qua $j\to i$ với xác suất $r^t_j/d_j$; cộng theo nguồn được $(M_0r^t)_i$. Bốn trang: $r^*=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$, giá trị của đường đứt trên hình. Về lâu dài, $r^*_i$ là tỷ lệ thời gian người lướt ở trang $i$. Lặp vòng chia điểm là phép lặp lũy thừa: $r^t=M_0^tu$; mỗi vòng duyệt mỗi cạnh một lần. Phép lặp dừng khi độ thay đổi $\Delta_t=\lVert r^{t+1}-r^t\rVert_1\le\tau$. Tương tự phép lặp tìm véc-tơ riêng của đại số tuyến tính, ở đây trị riêng bằng 1 và véc-tơ là phân phối. Nguồn: ghi chú §2.2; Leskovec và cộng sự 2020, §5.1.2, tr. 179–180.
- **Quyết định:** thêm; dòng $r^*$ và $r^t=M_0^tu$ lên mặt trang (#24, #25); dòng dừng sang listing `s02-05`, câu khử Gauss sang `s02-09` (#24, #32); vòng 2: câu giữ phần nhận thay giá trị $r^*$ (#25; giá trị ở đường đứt trên hình); nhãn hình (#24). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-06`. **Mục tiêu:** 2.

#### `lec03-s02-05` — Thuật toán: phép lặp lũy thừa

- **Bước:** bước 6 (listing), ngay trước chạy tay.
- **Mục đích:** viết đủ bước ba thủ tục của TL 03.6, tên trùng hàm Python.
- **Việc của sinh viên; bằng chứng:** chỉ dòng của MỘT-VÒNG bỏ qua nút cụt (dòng 2) và nêu hậu quả với tổng điểm (vòng 2 #29, #32).
- **Mặt trang:**
  - "**Phép lặp lũy thừa (power iteration).** **Đầu vào:** đồ thị $G$ của $n$ trang, ngưỡng dừng (tolerance) $\tau>0$, chặn $K\ge1$ khi không dừng. **Đầu ra:** $r$ và số vòng."
  - hai cột `div.ex-grid2`, `<pre class="ex-code">`, mỗi dòng ≤ 40 ký tự (#5):
    ```
    LẶP-LŨY-THỪA(G, τ, K)
    1 rᵢ ← 1/n với mọi i  ▷ khởi tạo
    2 với t = 0, 1, …, K − 1:
    3   r' ← MỘT-VÒNG(G, r)  ▷ chia điểm
    4   Δ ← ĐỘ-THAY-ĐỔI(r, r') ▷ đo thay đổi
    5   r ← r'
    6   nếu Δ ≤ τ: trả (r, t+1)  ▷ dừng
    7 trả (r, K)
    ```
    ```
    MỘT-VÒNG(G, r)
    1 r'ᵢ ← 0 với mọi i
    2 với mỗi j có dⱼ > 0,
        mỗi đích i của j:
    3   r'ᵢ ← r'ᵢ + rⱼ/dⱼ
    4 trả r'

    ĐỘ-THAY-ĐỔI(r, r')
    1 trả Σᵢ |r'ᵢ − rᵢ|
    ```
  - "MỘT-VÒNG chỉ đọc $r$, ghi vào $r'$ mới."
- **Hình:** không (listing).
- **Ghi chú diễn giả:** phép toán quyết định là dòng 3 của MỘT-VÒNG, một lần cho mỗi cạnh; nút cụt bị bỏ qua vì không có đích. Vì MỘT-VÒNG không ghi vào $r$, mọi phần điểm của một vòng tính từ cùng một $r$. Thuật toán để ngỏ cách chọn $\tau$ và $K$; mạch 3 chọn chúng từ định lý co. Nhãn bước *đo thay đổi* trùng ghi chú. Nguồn: ghi chú TL 03.6.
- **Quyết định:** thêm; thuật ngữ, $n$, $K$ ở dòng Đầu vào (#28); vòng 2: nhãn *đo thay đổi* đủ ở dòng 4, 40 ký tự (#31); việc mới nhận câu "dòng 2 bỏ qua C" từ trang nút cụt (#29, #32). **Số đếm:** 38/40 (chữ ngoài `<pre>`). **note-topic-id:** `lec-03-topic-06`. **Mục tiêu:** 2.

#### `lec03-s02-06` — Ví dụ: phép lặp lũy thừa trên bốn trang ▶

- **Bước:** bước 6, chạy tay bằng fragment ngay sau listing; ví dụ tính tay của mạch (NT23, VD 03.6).
- **Mục đích:** chạy ba vòng đầu theo MỘT-VÒNG (phần gửi tại nguồn, cộng tại đích), rồi đọc quy luật dừng.
- **Việc của sinh viên; bằng chứng:** tính hàng vòng 3 trước khi fragment hiện ($\tfrac{11}{32}$, $\tfrac7{32}$; hàng vòng 2 đã có trên hình `s02-04`); kiểm $\Delta=1/8$ (vòng 3).
- **Mặt trang (`data-handrun="true"`):**
  - "$\tau=10^{-3}$."
  - bảng `vòng | phần gửi $r_j/d_j$ (A, B, C, D) | $r_{\mathrm A}$ (từ B, C) | $r_{\mathrm B}=r_{\mathrm C}$ (từ A, D) $=r_{\mathrm D}$ (từ A, B) | $\Delta$ so với $\tau$`:
    - 0 | | $\tfrac14$ | $\tfrac14$ |
    - 1 | $\tfrac1{12},\tfrac18,\tfrac14,\tfrac18$ | $\tfrac18+\tfrac14=\tfrac38$ | $\tfrac1{12}+\tfrac18=\tfrac5{24}$ | $\tfrac14>\tau$
    - 2 | $\tfrac18,\tfrac5{48},\tfrac5{24},\tfrac5{48}$ | $\tfrac5{48}+\tfrac5{24}=\tfrac5{16}$ | $\tfrac18+\tfrac5{48}=\tfrac{11}{48}$ | $\tfrac18>\tau$
    - 3 | $\tfrac5{48},\tfrac{11}{96},\tfrac{11}{48},\tfrac{11}{96}$ | $\tfrac{11}{96}+\tfrac{11}{48}=\tfrac{11}{32}$ | $\tfrac5{48}+\tfrac{11}{96}=\tfrac7{32}$ | $\tfrac1{16}>\tau$
  - dòng cuối: "$\Delta$ chia đôi; vòng 9: $\Delta=2^{-10}\le10^{-3}$, trả $(r^9,9)$; $r_{\mathrm A}=683/2048$."
- **Hình:** `lap-bon-trang-run-0..3.svg` (bên phải, nhỏ), lớp $k$ hiện cùng hàng vòng $k$; đường đứt ở $\tfrac13$ và $\tfrac29$; số lệch ghi trên cột A từng lớp; lớp 3 có nhãn "lệch × (−1/2)" trên cột A; trên ba cột B, C, D ngoặc nhọn nhãn "B = C = D", kèm "B, D gửi bằng nhau" (vòng 3) (độ lệch của $r_{\mathrm A}$ khỏi $\tfrac13$: $-\tfrac1{12},\tfrac1{24},-\tfrac1{48},\tfrac1{96}$).
- **Fragment:** 0: dữ kiện, hàng vòng 0, lớp 0; 1–9: hàng vòng 1, 2, 3, mỗi hàng ba lượt bấm khớp listing: cột phần gửi (*chia điểm*: chia tại nguồn), hai cột điểm (*chia điểm*: cộng tại đích), ô $\Delta$ (*đo thay đổi*), cùng lớp hình của nó (vòng 3), ô vừa tính viền đậm; 10: dòng cuối (*dừng*). Fragment chỉ thêm.
- **Ghi chú diễn giả:** cột phần gửi là dòng 3 của MỘT-VÒNG: A gửi $r_{\mathrm A}/3$ tới B, C, D; B gửi $r_{\mathrm B}/2$ tới A, D; C gửi trọn $r_{\mathrm C}$ tới A; D gửi $r_{\mathrm D}/2$ tới B, C. Ô $\Delta$ là độ thay đổi của vòng vừa chạy. B, C, D bằng nhau ở mọi vòng (Bài tập 03.1 chứng minh). Độ lệch của $r_{\mathrm A}$ khỏi $\tfrac13$ nhân $-\tfrac12$ mỗi vòng, nên $\Delta=2^{-(t+2)}$ ở vòng thứ $t+1$; lần đầu $\le10^{-3}$ ở vòng thứ 9. A đứng đầu vì nhận toàn bộ điểm của C; B, C, D cùng điểm dù $d_{\mathrm C}=1$: điểm đo lượng nhận được, không đo số liên kết ra. Gói mã: `lap_luy_thua(G, Fraction(1, 1000), 100)` trả A bằng 683/2048 sau 9 vòng. Nguồn: ghi chú VD 03.6.
- **Quyết định:** thêm; cột phần gửi thay dòng công thức theo hàng, so $\Delta$ với $\tau$ trong ô, dòng trỏ Bài tập 03.1 xuống ghi chú diễn giả (#29); vòng 2: tiêu đề cột ghi nguồn, dòng cuối trả $(r^9,9)$, giới hạn ở đường đứt trên hình (#26); vòng 3: quy luật "$\Delta$ chia đôi" trên trang; việc tính vòng 3; ba lượt bấm mỗi hàng; ngoặc "B = C = D" (vòng 3, #13). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-06`. **Mục tiêu:** 2.

#### `lec03-s02-07` — Cài đặt: phép lặp lũy thừa

- **Bước:** bước 7 (chỉ điểm cần lưu ý, không mã).
- **Mục đích:** nêu bốn điểm cần lưu ý, một điểm có hậu quả bằng số.
- **Việc của sinh viên; bằng chứng:** giải thích vì sao ghi ngay vào $r$ làm tổng khác 1.
- **Mặt trang:** bảng `Phần | Lưu ý`:
    - đồ thị | danh sách đích; cụt: rỗng
    - véc-tơ mới | riêng mỗi vòng; theo hàng D, C, B, A, ghi ngay: tổng $83/96$
    - số học | phân số tính tay; số thực khi lớn
    - kiểm tổng | giảm: có nút cụt
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** ghi đè theo thứ tự D, C, B, A: D nhận $\tfrac1{12}+\tfrac18=\tfrac5{24}$, C và B mỗi trang $\tfrac1{12}+\tfrac12\cdot\tfrac5{24}=\tfrac3{16}$, A nhận $\tfrac12\cdot\tfrac3{16}+\tfrac3{16}=\tfrac9{32}$; tổng $83/96$. Phân số chính xác để so từng số với lời giải tay; số thực 8 byte cho đồ thị lớn. Kiểm tổng bằng 1 sau mỗi vòng: tổng giảm báo có nút cụt, dẫn sang `s02-10`. Nguồn: ghi chú §2.3, câu hỏi tự kiểm tra §2 câu 3.
- **Quyết định:** thêm; bốn hàng bằng lời, không định danh mã, bỏ hàng NetworkX (#30); vòng 2: ghi thứ tự ghi đè của ghi chú (#13); vòng 3: "theo hàng … ghi ngay" thay "ghi đè": phản ví dụ là cách tính theo hàng, không phải MỘT-VÒNG ghi đè (vòng 3, #14). **Số đếm:** 40/40. **note-topic-id:** `lec-03-topic-07`. **Mục tiêu:** 2.

#### `lec03-s02-08` — Tính đúng: phép lặp lũy thừa

- **Bước:** bước 8 (đánh giá: bất biến; trần 50).
- **Mục đích:** chứng minh MỘT-VÒNG trả $M_0r$ bằng bất biến vòng lặp theo cạnh; nêu MĐ 03.9.
- **Việc của sinh viên; bằng chứng:** trên biến thể C cụt, chỉ vế nào của Mệnh đề không còn đúng (vòng 2 #32).
- **Mặt trang:**
  - "**Bất biến:** sau khi xét tập cạnh $E'$, $r'_i=\sum_{(j\to i)\in E'}r_j/d_j$ với mọi $i$."
  - bảng `Lúc | Lý do`:
    - khởi tạo | $E'=\varnothing$, mọi $r'_i=0$
    - duy trì | thêm $j\to i$ chỉ cộng $r_j/d_j$ vào $r'_i$; không ghi vào $r$
    - kết thúc | $E'=E$: $r'=M_0r$
  - "**Mệnh đề.** Sau $s$ vòng $r=M_0^su$; $\mathcal D=\varnothing$ thì mọi $r^t$ là phân phối; $\Delta_t=\lVert r^{t+1}-r^t\rVert_1=0$ thì $r^t$ cố định."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** quy nạp theo $s$: *khởi tạo* đặt $r=u=r^0$; mỗi lần *chia điểm* cho $r=M_0r^{s-1}=r^s$. Phân phối: MĐ 03.4(c) cần $\mathcal D=\varnothing$. Nếu $\Delta_t=0$ thì $M_0r^t=r^{t+1}=r^t$. Mệnh đề không nói phép lặp dừng: câu hỏi `s02-10` cho đồ thị mà $\Delta_t$ không bao giờ nhỏ. Nguồn: ghi chú MĐ 03.9 và chứng minh.
- **Quyết định:** thêm; vòng 3: $\Delta_t$ định nghĩa ngay trong Mệnh đề, khớp listing và `s03-12` (vòng 3, #15). **Số đếm:** 47/50 (trang "Tính đúng:", trần 50). **note-topic-id:** `lec-03-topic-08`. **Mục tiêu:** 2.

#### `lec03-s02-09` — Chi phí: một vòng của phép lặp lũy thừa

- **Bước:** bước 8 (đánh giá: chi phí, tốt nhất và xấu nhất).
- **Mục đích:** đếm phép toán một vòng và cả thuật toán; đặt con số một tỷ trang cho mạch 4.
- **Việc của sinh viên; bằng chứng:** so 100 vòng trên một tỷ trang ($1{,}2\cdot10^{12}$ phép toán) với khử Gauss cỡ $10^{27}$ (vòng 2 #23).
- **Mặt trang:**
  - bảng `Trường hợp | Phép toán`:
    - một vòng | $2n+m$: đặt 0, cộng mỗi cạnh, đo $\Delta$
    - tốt nhất | $2n+m$: 1 vòng, khi $M_0u=u$
    - ví dụ bốn trang | 9 vòng: $9\cdot16=144$
    - trung bình | tùy tốc độ giảm của $\Delta$; bốn trang: chia đôi mỗi vòng
    - xấu nhất | $K(2n+m)$: hết $K$ vòng (dãy dao động)
  - "Một tỷ trang ($m=10^{10}$): một vòng $1{,}2\cdot10^{10}$ phép toán, $16n$ byte (8 byte một số); khử Gauss cỡ $n^3=10^{27}$."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** mô hình: đếm phép toán số thực, 8 byte một số. Mỗi vòng duyệt đúng $n$ trang và $m$ cạnh, nên cả thuật toán tốn $(2n+m)$ nhân số vòng. Tốt nhất 1 vòng khi $u$ đã là điểm cố định; bốn trang với $\tau=10^{-3}$ cần 9 vòng, sai số $\lVert r^t-r^*\rVert_1=2^{-t}/6$; đồ thị đường ba trang chạy hết $K$. Với $m=10^{10}$: $2n+m=1{,}2\cdot10^{10}$; $16n=1{,}6\cdot10^{10}$ byte cho $r$, $r'$. Khử Gauss cần cỡ $n^3=10^{27}$ phép toán. Bộ nhớ chưa tính danh sách đích. Nguồn: ghi chú TL 03.6, bảng chi phí, §2.2.
- **Quyết định:** thêm; bảng đủ trường hợp, bỏ dòng "bốn trang: 16" (đáp án của việc giao), câu khử Gauss từ `s02-04` (#32); vòng 2: hàng trung bình, ô xấu nhất, dòng một tỷ trang, việc mới (#23); vòng 3: mỗi ô ghi số phép toán; hàng trung bình nối với `s02-06`; dòng một tỷ trang tự kiểm được (vòng 3, #16). **Số đếm:** 59/60. **note-topic-id:** `lec-03-topic-06`. **Mục tiêu:** 2.

#### `lec03-s02-10` — Ba đồ thị làm phép lặp hỏng

- **Bước:** bước 8 (đánh giá: giới hạn), câu hỏi của mạch (NT33).
- **Mục đích:** cho sinh viên đoán tác động của nút cụt bằng một con số.
- **Việc của sinh viên; bằng chứng:** chọn phương án và nêu cột nào của $M_0$ gây ra.
- **Mặt trang:**
  - "**Câu hỏi:** trên biến thể C cụt, từ $r^0=u$, tổng điểm của $r^1$ bằng bao nhiêu? (A) $1$ (B) $3/4$ (C) $1/4$ (D) $0$"
- **Hình:** `ba-do-thi-hong-slide.svg` (ba ô: "C cụt", "bẫy C", "đường ba trang" với các cạnh vẽ trên hình).
- **Ghi chú diễn giả (hiểu nhầm):** ba đồ thị: biến thể C cụt; biến thể bẫy C; đồ thị đường ba trang với các cạnh $\mathrm A\to\mathrm B$, $\mathrm B\to\mathrm A$, $\mathrm B\to\mathrm C$, $\mathrm C\to\mathrm B$. (A) dùng MĐ 03.4(c) mà bỏ giả thiết mọi $d_j>0$; (C) nghĩ chỉ phần của C còn lại; (D) nghĩ nút cụt làm mất toàn bộ điểm ngay. Đúng (B): mất đúng $r^0_{\mathrm C}=1/4$. Nguồn: ghi chú VD 03.7.
- **Quyết định:** thêm; dòng liệt kê ba đồ thị chuyển vào hình (#4). **Số đếm:** 24/30. **note-topic-id:** `lec-03-topic-08`. **Mục tiêu:** 3.

#### `lec03-s02-11` — Ba đồ thị làm phép lặp hỏng, lời giải

- **Bước:** bước 8, lời giải câu hỏi; trả lời câu hỏi của mạch.
- **Mục đích:** cho ba hiện tượng bằng ba vòng đầu và điều kiện đủ để hội tụ.
- **Việc của sinh viên; bằng chứng:** đọc trên hình vì sao đồ thị đường không hội tụ dù có điểm cố định $(1/4,1/2,1/4)$.
- **Mặt trang:**
  - "**Lời giải:** (B) $3/4$: mất phần ở C."
  - "**Kết luận:** có, khi liên thông mạnh, không nút cụt và ước chung lớn nhất độ dài chu trình bằng 1."
- **Hình:** `ba-do-thi-hong-ket-qua-slide.svg` (ba ô cùng thang, cột $t=0..3$: C cụt tổng $1\to\tfrac34\to\tfrac{13}{24}\to\tfrac{19}{48}$ nhãn "dừng, r ≈ 0"; bẫy C cột C $\tfrac14\to\tfrac{11}{24}\to\tfrac{29}{48}\to\tfrac{205}{288}$ nhãn "dừng, C ≈ 1"; đường luân phiên $u$ và $(\tfrac16,\tfrac23,\tfrac16)$ nhãn "lệch × (−1)", "chạy hết K", đường đứt $r^*=(\tfrac14,\tfrac12,\tfrac14)$ nhãn "r* có, không tới"; ô C cụt và ô bẫy C nhãn "dừng nhưng sai" (vòng 2 #27); dưới mỗi ô nhãn vi phạm "nút cụt", "bẫy", "chu trình độ dài 2").
- **Ghi chú diễn giả:** đồ thị đường luân phiên $(1/6,2/3,1/6)$ và $u$; $\Delta_t=2/3$ mọi $t$; điểm cố định $(1/4,1/2,1/4)$ có nhưng phép lặp không tới; với $\tau<2/3$ thuật toán trả $(r,K)$. Trên C cụt và bẫy C, LẶP-LŨY-THỪA với $\tau=10^{-3}$ dừng, nhưng kết quả vô nghĩa. Điều kiện đủ là kết quả không chứng minh trong bài (Blum, Hopcroft, Kannan, Ch. 4, tr. 77–78); mỗi đồ thị vi phạm một vế. Mạch 3 sửa cả ba hiện tượng mà không cần kiểm điều kiện đó. Nguồn: ghi chú VD 03.7, §2.4.
- **Quyết định:** thêm; hình ba ô thay bảng, mặt trang còn lời giải và điều kiện đủ (#33); vòng 2: dòng "Kết luận:" theo bảng phân loại; đường đứt $r^*$ và nhãn "dừng nhưng sai" (#27); không thêm ô đối chứng; vòng 3: "ước chung lớn nhất … bằng 1" thay "nguyên tố cùng nhau" (dễ đọc thành đôi một); "có, nếu" nói điều kiện đủ (vòng 3, #17). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-08`. **Mục tiêu:** 3.

#### `lec03-s02-12` — Bài tập: ba thành phần bằng nhau qua phép lặp

- **Bước:** bước 10 (bài tập cuối mạch; chỉ đề, lời giải ở ghi chú).
- **Mục đích:** chứng minh quan sát của `s02-06` bằng quy nạp.
- **Mặt trang:** "**Câu hỏi (Bài tập 03.1):** $M_0$ của bốn trang, thứ tự A, B, C, D. Chứng minh bằng quy nạp theo $t$: nếu $v\in\mathbb R^4$ có ba thành phần cuối bằng nhau thì $M_0^tv$ cũng vậy, với mọi $t\ge0$." "**Gợi ý:** viết $v=(v_1,x,x,x)$, tính ba hàng B, C, D của $M_0v$."
- **Hình:** không.
- **Ghi chú diễn giả:** MMDS Bài 5.1.5, §5.1.7, tr. 188. Hàng B và C của $M_0$ là $(1/3,0,0,1/2)$, hàng D là $(1/3,1/2,0,0)$; cả ba cho $\tfrac13w_1+\tfrac12x$. Một phép nhân chỉ cần $w_2=w_4$. Nhầm lẫn dễ gặp: chứng minh cho $t=1$ rồi dừng, thiếu câu quy nạp. Lời giải đầy đủ ở ghi chú. Nguồn: ghi chú Bài tập 03.1.
- **Quyết định:** thêm. **Số đếm:** 50/60 (đề chép từ sách, trần 60). **note-topic-id:** `lec-03-topic-08`. **Mục tiêu:** 2.

### Mạch 3 — Bù nút cụt và bước dịch chuyển (`#/3`, 14 trang, 28 phút)

Hai cải tiến của phép lặp lũy thừa: bù nút cụt (`s03-01` … `s03-04`: ý tưởng, listing, chạy tay ▶, bảo đảm và giới hạn qua câu hỏi của mạch) và bước dịch chuyển (`s03-05` … `s03-12`: lời giải câu hỏi mở ý tưởng, ánh xạ $F$, listing, chạy tay ▶, kết quả trên ba đồ thị hỏng, Định lý co, ý tưởng chứng minh, ngưỡng dừng và số vòng), rồi bài tập cuối mạch (`s03-13`, Bài tập 03.2). Mỗi cải tiến đi quá vòng rút gọn của NT-DSFA-14 (có chạy tay, tính đúng, định lý): ngoại lệ có chủ ý, lý do ở mục 12.

#### `lec03-s03-00` — Bù nút cụt và bước dịch chuyển (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3."; `h2` "Bù nút cụt và bước dịch chuyển"; `p.strand-lead` "Sửa rò, bẫy và chu kỳ: mọi đồ thị có đúng một điểm cố định, tìm sau số vòng biết trước." (21 âm tiết, vòng 2 #33; vòng 3: "đúng một" nói tính duy nhất); `p.strand-keys` "phần bù · bước dịch chuyển · hệ số đi theo liên kết · ánh xạ co · ngưỡng dừng".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** mạch 2 để lại ba con số: tổng điểm $1\to3/4\to13/24\to19/48$ trên biến thể C cụt, C giữ $205/288$ trên biến thể bẫy C, $\Delta_t=2/3$ mãi trên đồ thị đường. Mạch này sửa người lướt hai lần; sửa thứ hai cho định lý co và số vòng 86, 118 mà mạch 4 dùng để đếm công việc MapReduce.
- **Quyết định:** thêm. **Số đếm:** 0. **note-topic-id:** `lec-03-topic-09`. **Mục tiêu:** 3, 4, 5.

#### `lec03-s03-01` — Điểm ở nút cụt được chia đều

- **Bước:** bước 5 của cải tiến 1 (ý tưởng) cùng định nghĩa $\bar M$ (Đ 03.10); công thức trung tâm có nhãn và màu (NT31, NT32).
- **Mục đích:** sửa rò điểm bằng cách cho người lướt ở nút cụt chọn đều một trang.
- **Việc của sinh viên; bằng chứng:** viết cột C của $\bar M$ cho biến thể C cụt; khi C và D cùng cụt, viết $\delta$ và cột D của $\bar M$ (vòng 2 #45).
- **Mặt trang:**
  - "**Định nghĩa.** $\delta=\sum_{j\in\mathcal D}r_j$; $\bar M=M_0+u\,\mathbf 1_{\mathcal D}^{\mathsf T}$: cột cụt thành $u$."
  - $$\bar Mr=\underbrace{\tA{M_0r}}_{(1)}+\underbrace{\tB{\delta\,u}}_{(2)}$$ `.formula-legend` "(1) theo liên kết · (2) phần bù"
  - "$r=u$: $\delta=\tfrac14$; $(\bar Mu)_{\mathrm A}=\tfrac18+\tfrac1{16}=\tfrac3{16}$."
  - "**Trực quan.** Người lướt ở nút cụt chọn đều một trang."
- **Hình:** `ma-tran-bu-slide.svg`: dải trên là biến thể C cụt, trái "mạch 2" với mũi tên đứt từ C ra ngoài nhãn "mất 1/4", phải "phép bù" với bốn mũi tên đứt từ C tới A, B, C, D nhãn "1/16 mỗi trang" (#35); dưới là $\bar M$, cột C $0\to1/4$ tô `term-b`, cột khác `term-a` (biểu diễn thứ hai cho phép tô màu).
- **Ghi chú diễn giả:** ở nút cụt, người lướt chọn đều một trong $n$ trang; mỗi trang nhận $\delta/n$. Phần tử $(i,j)$ của $u\mathbf 1_{\mathcal D}^{\mathsf T}$ bằng $1/n$ khi $j\in\mathcal D$; cột nút cụt thành $u$, các cột khác giữ, nên mọi cột của $\bar M$ có tổng 1. Khi $\mathcal D=\varnothing$, $\bar M=M_0$: biến thể bẫy C và đồ thị đường không đổi (dùng ở `s03-05`). Tương tự hàm `pagerank` của NetworkX mặc định. Nguồn: ghi chú §3.1, Đ 03.10; Leskovec và cộng sự 2020, §5.1.4, tr. 183–185.
- **Quyết định:** thêm; dòng mở đầu bỏ (dải hình mang nó), $\delta$ định nghĩa trong dòng Định nghĩa, giữ Trực quan (#35); vòng 2: Trực quan nói cơ chế người lướt, việc mới (#45). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-10`. **Mục tiêu:** 3.

#### `lec03-s03-02` — Thuật toán: bù nút cụt

- **Bước:** bước 6 (listing của cải tiến 1).
- **Mục đích:** viết hàm con thay MỘT-VÒNG; LẶP-LŨY-THỪA giữ nguyên.
- **Việc của sinh viên; bằng chứng:** bỏ dòng 3 thì vòng đầu trên C cụt cho tổng bao nhiêu ($3/4$, #37).
- **Mặt trang:**
  - "LẶP-LŨY-THỪA giữ nguyên; bước *chia điểm* gọi MỘT-VÒNG-BÙ thay MỘT-VÒNG."
  - hai cột, mỗi dòng ≤ 40 ký tự:
    ```
    MỘT-VÒNG-BÙ(G, r)
    1 δ ← TỔNG-NÚT-CỤT(G, r)  ▷ tổng nút cụt
    2 r' ← MỘT-VÒNG(G, r)  ▷ chia điểm
    3 r'ᵢ ← r'ᵢ + δ/n, mọi i  ▷ bù
    4 trả r'
    ```
    ```
    TỔNG-NÚT-CỤT(G, r)
    1 trả Σ rⱼ trên các j có dⱼ = 0
    ```
  - "Mỗi vòng $4n+m$ phép toán: so với $2n+m$, thêm $n$ cho tổng nút cụt, $n$ cho bù."
- **Hình:** không (listing).
- **Ghi chú diễn giả:** dòng 2 trả $M_0r$ (MĐ 03.9), nên MỘT-VÒNG-BÙ trả $M_0r+\delta u=\bar Mr$. Hàm `mot_vong_bu`, `tong_nut_cut` của gói. Nguồn: ghi chú §3.1.
- **Quyết định:** thêm; dòng tách $4n+m$ (#36); không thêm dải nhắc lại listing (#37). **Số đếm:** 27/40 (chữ ngoài `<pre>`). **note-topic-id:** `lec-03-topic-10`. **Mục tiêu:** 3.

#### `lec03-s03-03` — Ví dụ: bù nút cụt trên biến thể C cụt ▶

- **Bước:** bước 6, chạy tay của cải tiến 1 (VD 03.8).
- **Mục đích:** cho thấy tổng giữ bằng 1 và dãy hội tụ.
- **Việc của sinh viên; bằng chứng:** tính hàng vòng 2; so tổng với $13/24$ của `s02-11`.
- **Mặt trang (`data-handrun="true"`):**
  - "$\delta=r_{\mathrm C}$; bù $\delta/4$ mỗi trang."
  - bảng `vòng | $\delta$ | $r_{\mathrm A}$ | $r_{\mathrm B}=r_{\mathrm C}=r_{\mathrm D}$ | $\Delta$`:
    - 1 | $\tfrac14$ | $\tfrac18+\tfrac1{16}=\tfrac3{16}$ | $\tfrac5{24}+\tfrac1{16}=\tfrac{13}{48}$ | $\tfrac18$
    - 2 | $\tfrac{13}{48}$ | $\tfrac{13}{96}+\tfrac{13}{192}=\tfrac{13}{64}$ | $\tfrac{19}{96}+\tfrac{13}{192}=\tfrac{17}{64}$ | $\tfrac1{32}$
    - 3 | $\tfrac{17}{64}$ | $\tfrac{17}{128}+\tfrac{17}{256}=\tfrac{51}{256}$ | $\tfrac{77}{384}+\tfrac{17}{256}=\tfrac{205}{768}$ | $\tfrac1{128}$
  - dòng cuối: "Tổng bằng 1 mọi vòng, vì cột của $\bar M$ tổng 1; giới hạn $(\tfrac15,\tfrac4{15},\tfrac4{15},\tfrac4{15})$." "Kiểm: $\delta=\tfrac4{15}$, A: $\tfrac2{15}+\tfrac1{15}=\tfrac15$."
- **Hình:** `bu-c-cut-run-0..5.svg` (nhỏ, bên phải): lớp theo nhãn bước; lớp *tổng nút cụt* nhãn "δ = 1/4"; lớp *chia điểm* nhãn "còn 3/4" (cùng chiều với "mất 1/4" của `s03-01`, vòng 3); lớp *bù* mũ "1/16" trên mỗi trang; bóng mờ cạnh mỗi tổng là tổng không bù $\tfrac34$, $\tfrac{13}{24}$, $\tfrac{19}{48}$ của lần chạy không bù, nhãn "không bù" một lần; nhãn "Δ ÷ 4 mỗi vòng" ở cột $\Delta$ (#38, vòng 2 #41).
- **Fragment:** 0: dữ kiện, lớp 0; vòng 1 chia ba lượt theo nhãn bước: 1 ô $\delta$ (*tổng nút cụt*), 2 số hạng đầu của hai ô điểm (*chia điểm*), 3 số hạng $\delta/4$, kết quả và ô $\Delta$ (nhãn kép *bù* · *đo thay đổi*, #42); 4: hàng vòng 2; 5: hàng vòng 3; 6: dòng cuối. Fragment chỉ thêm.
- **Ghi chú diễn giả:** C cụt: $r'_{\mathrm A}=\tfrac12r_{\mathrm B}$; B, C, D nhận như bốn trang. $\Delta$ giảm 4 lần mỗi vòng. Kiểm lại giới hạn: $r=(1/5,4/15,4/15,4/15)$, $\delta=4/15$; hàng A: $\tfrac12\cdot\tfrac4{15}+\tfrac1{15}=\tfrac15$; hàng B: $\tfrac13\cdot\tfrac15+\tfrac12\cdot\tfrac4{15}+\tfrac1{15}=\tfrac4{15}$. Gói: `lap_luy_thua(..., mot_vong=mot_vong_bu)`. Nguồn: ghi chú VD 03.8.
- **Quyết định:** thêm; vòng 1 ba lượt theo nhãn bước, bóng mờ tổng không bù (#38); vòng 2: nhãn lớp hình (#41), ô $\Delta$ mang nhãn *đo thay đổi* (#42); vòng 3: nhãn "còn 3/4", dòng kiểm giới hạn (vòng 3, #19). **Số đếm:** 24/30. **note-topic-id:** `lec-03-topic-10`. **Mục tiêu:** 3.

#### `lec03-s03-04` — Bù nút cụt: bảo đảm và giới hạn

- **Bước:** bước 8 của cải tiến 1 (đánh giá), câu hỏi của mạch (NT33).
- **Mục đích:** nêu điều phép bù bảo đảm và hỏi nó có sửa bẫy không.
- **Việc của sinh viên; bằng chứng:** chọn phương án và nêu $\mathcal D$ của biến thể bẫy C.
- **Mặt trang:**
  - "**Bảo đảm:** mọi cột của $\bar M$ tổng 1 (ngẫu nhiên theo cột, column-stochastic): điểm không mất."
  - "**Câu hỏi:** bẫy C, phép bù, từ $u$; về lâu dài C có: (A) 0 (B) gần hết điểm (C) $\tfrac14$ (D) dao động"
- **Hình:** không.
- **Ghi chú diễn giả (hiểu nhầm):** ma trận không âm có mọi cột tổng 1 là ngẫu nhiên theo cột; $M_0$ có nút cụt chỉ dưới ngẫu nhiên (substochastic), tổng cột $\le1$. (A) nghĩ phép bù lấy điểm từ C; (C) nghĩ phép bù làm đều mọi điểm; (D) lẫn với đồ thị đường. Đúng (B). Hình ba đồ thị hỏng ở cuối mục trước cho bẫy C giữ $\tfrac{205}{288}$ sau ba vòng; phép bù không đổi cột nào của bẫy C. Nguồn: ghi chú §3.1, đoạn cuối.
- **Quyết định:** thêm; thuật ngữ ngẫu nhiên theo cột chuyển từ `s02-02`, bỏ $4n+m$ (đã ở `s03-02`), rút bốn phương án, không thêm hình (#39); vòng 2: ghi chú diễn giả trỏ lại hình ba đồ thị hỏng (#51). **Số đếm:** 40/40. **note-topic-id:** `lec-03-topic-10`. **Mục tiêu:** 3.

#### `lec03-s03-05` — Đôi khi người lướt dịch chuyển tới trang bất kỳ

- **Bước:** lời giải câu hỏi của mạch (giới hạn của cải tiến 1), rồi bước 5 của cải tiến 2 (ý tưởng; tiêu đề dạng câu 14 âm tiết).
- **Mục đích:** cho thấy phép bù không sửa bẫy, nêu mô hình dịch chuyển và vì sao nó phá bẫy và chu kỳ.
- **Việc của sinh viên; bằng chứng:** tính số bước trung bình trước lần dịch chuyển đầu với $\beta=0{,}85$ ($1/0{,}15\approx6{,}7$, vòng 2 #35).
- **Mặt trang:**
  - "**Lời giải:** (B)."
  - "Xác suất $\beta$: theo liên kết chọn đều (ở nút cụt: trang chọn đều); xác suất $1-\beta$: dịch chuyển (teleport) tới trang chọn đều."
- **Hình:** `dich-chuyen-slide.svg` (#41, vòng 2 #34–#37, vòng 3): trên cùng dải tình trạng ba ô "C cụt: đã sửa", "bẫy C: chưa", "đường: chưa"; trái là biến thể bẫy C, nhãn "không cụt: bù = 0", "C: 205/288, tới 1" (lời giải); giữa là C với hai nhánh "β: ở lại C", "1 − β: trang bất kỳ", thẻ "β = 4/5" trên nhánh, dải năm ô bước nhãn "mỗi bước: 1/5", "≈ 1 lần mỗi 5 bước"; phải là đồ thị đường, nhãn "vẫn Δ = 2/3" cạnh hàng không nhảy, hàng chỉ số "bước 0 1 2 3 4 5", hai hàng vị trí "B A B C B A" (nhãn "B: bước chẵn") và "B A B **B** A B" (nhãn "B: cả bước lẻ"; ô bước 3 viền đậm, tia nhảy đứt: lần dịch chuyển), nhãn chung "hết nhịp chẵn lẻ". Bỏ ô đồ thị đường nhỏ bên trái (vòng 3).
- **Ghi chú diễn giả:** lời giải: biến thể bẫy C không có nút cụt, $\mathcal D=\varnothing$, $\bar M=M_0$, phép lặp như mạch 2: C có $11/24$, $29/48$, $205/288$; đồ thị đường cũng không có nút cụt, vẫn $\Delta_t=2/3$. Phép bù sửa rò điểm; bẫy và chu kỳ cần sửa khác. Mỗi bước có xác suất $1-\beta=\tfrac15$ dịch chuyển, nên trung bình 5 bước (phân phối hình học); người lướt không kẹt mãi trong bẫy. Dịch chuyển cũng phá chu kỳ: sau mỗi vòng mọi trang có phần dương $(1-\beta)/n$. Cách nhìn khác là đánh thuế (taxation): mỗi vòng thu $1-\beta$ điểm, chia đều. Cách khác cho nút cụt là xóa đệ quy các nút cụt (Thuật toán 03.31, phần đọc thêm, Bài tập 03.10). Nguồn: ghi chú §3.1, §3.2; Leskovec và cộng sự 2020, §5.1.4–5.1.5, tr. 184–187.
- **Quyết định:** gộp lời giải của trang cũ `s03-05` vào đầu trang này; câu ý tưởng viết lại, "trung bình 5 bước" thành nhãn hình, đánh thuế xuống ghi chú diễn giả (#40, #41); tên hệ số $\beta$ đặt ở `s03-06` (mục "Phản hồi vòng 1"); vòng 2: dải tình trạng, ô đồ thị đường, dải năm bước, hai hàng vị trí phá nhịp chẵn lẻ, nhãn "bù = 0" (#34–#37); chữ không đổi; vòng 3: hình bớt một mảng (đồ thị đường nhỏ), thêm "β = 4/5", hàng chỉ số bước, nhãn hai hàng vị trí, "tới 1" (vòng 3, #20). **Số đếm:** 27/30. **note-topic-id:** `lec-03-topic-11`. **Mục tiêu:** 4.

#### `lec03-s03-06` — Ánh xạ một vòng có dịch chuyển

- **Bước:** bước 5 (định nghĩa $F$, Đ 03.11), công thức trung tâm của mạch, dòng thay số từ ví dụ của mạch (VD 03.9).
- **Mục đích:** viết điểm mới thành ba phần có tên và màu; định nghĩa PageRank.
- **Việc của sinh viên; bằng chứng:** tính $F(u)_{\mathrm B}=\tfrac16+\tfrac1{20}=\tfrac{13}{60}$.
- **Mặt trang:**
  - $$F(r)_i=\underbrace{\tA{\beta\textstyle\sum_{j\to i}r_j/d_j}}_{(1)}+\underbrace{\tB{\beta\delta/n}}_{(2)}+\underbrace{\tC{(1-\beta)/n}}_{(3)}$$ `.formula-legend` "(1) liên kết · (2) bù · (3) dịch chuyển"
  - "PageRank: phân phối $r^*=F(r^*)$; $\beta$: hệ số đi theo liên kết (damping factor)."
  - "$r=u$, $\beta=\tfrac45$: $F(u)_{\mathrm A}=\tfrac45\cdot\tfrac38+0+\tfrac1{20}=\tfrac7{20}$."
  - "**Trực quan.** Mỗi trang nhận $\ge(1-\beta)/n$."
- **Hình:** `ba-phan-f-slide.svg` (cột chồng `term-a`/`term-b`/`term-c`, hai nhóm: "bốn trang" A $\tfrac3{10}+0+\tfrac1{20}$; "C cụt" A $\tfrac1{10}+\tfrac1{20}+\tfrac1{20}$, B $\tfrac16+\tfrac1{20}+\tfrac1{20}$; tổng trên đỉnh hai cột C cụt "1/5", "4/15"; nhóm C cụt có tên "C cụt: vòng 1", vòng 3), biểu diễn thứ hai cho màu (#42, vòng 2 #46).
- **Ghi chú diễn giả:** phần (2) cộng (3) là phần chung $c$, như nhau ở mọi trang. Với $\beta=1$, $F$ trở lại phép bù. A giảm từ $3/8$ (mạch 1) xuống $7/20$: phần dịch chuyển kéo điểm về gần $1/4$. Phần (2) bằng 0 trên bốn trang vì không có nút cụt; nhóm cột C cụt cho thấy cả ba phần khác 0, phần chung $\tfrac1{10}$. $F(u)$ trên C cụt trùng giới hạn của phép bù ở `s03-03` chỉ là trùng hợp; nhãn "vòng 1" nói đây chưa phải $r^*$. Vì mọi trang nhận ít nhất $(1-\beta)/n$, không bẫy nào hút hết điểm. Nguồn: ghi chú Đ 03.11, VD 03.9; Leskovec và cộng sự 2020, §5.1.5, tr. 186.
- **Quyết định:** thêm; dòng thay số giữ bốn trang (NT23), C cụt vào hình, "giữ" sửa thành "nhận"; công thức trộn ở `s03-09` (#42); vòng 2: tổng trên đỉnh cột C cụt (#46); vòng 3: tên nhóm "C cụt: vòng 1" (vòng 3, #21). **Số đếm:** 30/30. **note-topic-id:** `lec-03-topic-11`. **Mục tiêu:** 4.

#### `lec03-s03-07` — Thuật toán: PageRank

- **Bước:** bước 6 (listing của cải tiến 2; TL 03.12).
- **Mục đích:** viết PAGERANK bằng LẶP-LŨY-THỪA với hàm con mới.
- **Việc của sinh viên; bằng chứng:** dòng 3 gộp những phần nào của $F$ (phần chung gồm phần bù và phần dịch chuyển, vòng 2 #47); nêu kết quả khi mọi trang là nút cụt.
- **Mặt trang:**
  - "**Nhắc lại:** LẶP-LŨY-THỪA lặp chia điểm tới khi $\Delta\le\tau$ hay hết $K$ vòng."
  - "**Đầu vào:** $G$, $0<\beta<1$, $\tau$, $K$. **Đầu ra:** $r$ và số vòng."
  - hai cột, mỗi dòng ≤ 40 ký tự, dòng 3–4 của MỘT-VÒNG-DỊCH-CHUYỂN viền đậm (#44):
    ```
    PAGERANK(G, β, τ, K)
    1 trả LẶP-LŨY-THỪA(G, τ, K),
        chia điểm bằng
        MỘT-VÒNG-DỊCH-CHUYỂN(G, r, β)
    ```
    ```
    MỘT-VÒNG-DỊCH-CHUYỂN(G, r, β)
    1 δ ← TỔNG-NÚT-CỤT(G, r)  ▷ tổng nút cụt
    2 z ← MỘT-VÒNG(G, r)  ▷ chia điểm
    3 c ← ((1 − β) + βδ)/n  ▷ phần chung
    4 r'ᵢ ← β zᵢ + c, mọi i
    5 trả r'
    ```
  - "$\beta=1$: trở lại MỘT-VÒNG-BÙ. Mỗi vòng $4n+m$ phép toán, bộ nhớ $16n$ byte."
- **Hình:** không.
- **Ghi chú diễn giả:** bộ nhớ $16n$ byte cho $r$, $r'$, cộng danh sách đích. Trường hợp biên: mọi trang là nút cụt thì $\delta=1$, $z=0$, $c=1/n$, $r^1=u$, thuật toán trả sau một vòng. Gói: `pagerank` truyền `mot_vong_dich_chuyen` vào `lap_luy_thua`. Nguồn: ghi chú TL 03.12.
- **Quyết định:** thêm; PAGERANK một dòng gọi (#12); dòng $\beta=1$, viền dòng 3–4 (#44); vòng 2: dòng Nhắc lại hàm được gọi (#43), việc mới (#47); chi phí đặt ở trang mã giả vì cải tiến đi vòng rút gọn (#44, mục 12). **Số đếm:** 38/40 (chữ ngoài `<pre>`). **note-topic-id:** `lec-03-topic-11`. **Mục tiêu:** 4.

#### `lec03-s03-08` — Ví dụ: PageRank trên bốn trang ▶

- **Bước:** bước 6, chạy tay của cải tiến 2; ví dụ tính tay của mạch (VD 03.10), cùng đối tượng với dòng thay số `s03-06`.
- **Mục đích:** chạy hai vòng tới điều kiện dừng.
- **Việc của sinh viên; bằng chứng:** tính $z_{\mathrm A}$ vòng hai; kiểm $\Delta=2/25$.
- **Mặt trang (`data-handrun="true"`):**
  - "$\beta=\tfrac45$, $\tau=0{,}1$, $\delta=0$, $c=\tfrac1{20}$ mọi vòng."
  - bảng `vòng | $z_{\mathrm A}$; $z_{\mathrm B}$ | $\beta z+c$: A; B = C = D | $\Delta$`:
    - 1 | $\tfrac38$; $\tfrac5{24}$ | $\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac7{20}$; $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$ | $\tfrac15>\tau$: tiếp
    - 2 | $\tfrac{13}{120}+\tfrac{13}{60}=\tfrac{13}{40}$; $\tfrac7{60}+\tfrac{13}{120}=\tfrac9{40}$ | $\tfrac45\cdot\tfrac{13}{40}+\tfrac1{20}=\tfrac{31}{100}$; $\tfrac45\cdot\tfrac9{40}+\tfrac1{20}=\tfrac{23}{100}$ | $\tfrac2{25}\le\tau$
  - dòng cuối: "Trả $(r^2,2)$."
- **Hình:** `pagerank-bon-trang-run-0..4.svg` (vòng 2 #40, không dùng màu `term-*`): lớp 0 đồ thị bốn trang, điểm $\tfrac14$; lớp 1 nhãn "δ = 0"; lớp 2 cột $z$ trên mỗi trang ($\tfrac38$, $\tfrac5{24}$); lớp 3 mỗi trang "giữ 4/5, nộp 1/5", hộp quỹ "1/5 ÷ 4 = 1/20", mũ "chia đều" $\tfrac1{20}$, A "7/20: về gần 1/4"; lớp 4 vòng 2 $\tfrac{31}{100}$, $\tfrac{23}{100}$, đường đứt $r^*$, nhãn "Δ = 2/25 ≤ τ: dừng".
- **Fragment:** 0: dữ kiện, lớp 0; vòng 1 ba lượt theo nhãn bước: 1 $\delta=0$ (*tổng nút cụt*), 2 ô $z$ (*chia điểm*), 3 ô $r$ và ô $\Delta$ (nhãn kép *phần chung* · *đo thay đổi*, #42); 4: hàng vòng 2; 5: dòng *dừng*. Fragment chỉ thêm (#38).
- **Ghi chú diễn giả:** $\Delta$ của vòng 1: $\tfrac1{10}+3\cdot\tfrac1{30}=\tfrac15$; vòng 2: $\tfrac1{25}+\tfrac1{25}=\tfrac2{25}$. Vòng 1 đã tính ở dòng thay số của `s03-06`: đi nhanh qua lượt 1–3. Nghiệm $r^*=(9/28,19/84,19/84,19/84)$ dùng ở `s03-12`. Gói: `pagerank(G, Fraction(4, 5), Fraction(1, 10), 100)` trả $(r^2,2)$. Nguồn: ghi chú VD 03.10.
- **Quyết định:** thêm; vòng 2: mô tả lớp hình (#40), nhãn *đo thay đổi* ở ô $\Delta$ (#42); vòng 3: ô điểm viết $\beta z+c$ cho thấy phép nhân với $\beta$ của dòng 4; "giữ 4/5, nộp 1/5" (vòng 3, #22). **Số đếm:** 14/30. **note-topic-id:** `lec-03-topic-11`. **Mục tiêu:** 4.

#### `lec03-s03-09` — PageRank trên ba đồ thị hỏng

- **Bước:** bước 8 (đánh giá: MĐ 03.13 và kết quả trên ba đồ thị của `s02-11`).
- **Mục đích:** cho thấy $F$ giữ phân phối và hội tụ trên cả ba đồ thị.
- **Việc của sinh viên; bằng chứng:** tính $r^1_{\mathrm C}$ của biến thể bẫy C ($5/12$).
- **Mặt trang:**
  - "**Mệnh đề.** $F(r)=\beta\bar Mr+(1-\beta)u$; $r$ là phân phối thì $F(r)$ là phân phối, tổng $\beta\cdot1+(1-\beta)\cdot1$."
  - bảng `Đồ thị | $r^*$`:
    - C cụt | $(\tfrac5{24},\tfrac{19}{72},\tfrac{19}{72},\tfrac{19}{72})$
    - bẫy C | $(15,19,95,19)/148$
    - đường | $(\tfrac7{27},\tfrac{13}{27},\tfrac7{27})$
- **Hình:** `truoc-sau-slide.svg`, cùng bố cục ba ô với `s02-11` (bóng mờ "trước" của mạch 2, cột "sau" với $\beta=\tfrac45$): C cụt tổng $1, 1, 1$; bẫy C cột C $0{,}42$, $0{,}51$, $0{,}57\to\tfrac{95}{148}$; đường $\Delta_t$ $0{,}53$, $0{,}43$, $0{,}34$ nhãn "× 4/5 mỗi vòng" và đường đứt $r^*=(\tfrac7{27},\tfrac{13}{27},\tfrac7{27})$ nhãn "sau: tới r*" (#45, vòng 2 #28); ô bẫy C nhãn "C vẫn cao nhất", "A, B, D > 0" (#48); dải tình trạng ba ô "đã sửa" (#34).
- **Ghi chú diễn giả:** trên C cụt với $r=u$, ba phần của tổng là $\beta(1-\delta)=3/5$ theo liên kết, $\beta\delta=1/5$ phần bù, $1-\beta=1/5$ dịch chuyển; bỏ phần bù thì tổng $4/5$. Bẫy C: $r^1_{\mathrm C}=\tfrac45\cdot(\tfrac1{12}+\tfrac18+\tfrac14)+\tfrac1{20}=\tfrac45\cdot\tfrac{11}{24}+\tfrac1{20}=\tfrac5{12}$; C vẫn giữ $95/148\approx64\%$ nhưng A, B, D dương. Đồ thị đường: $\Delta_t=\tfrac8{15}(\tfrac45)^t$, không còn $2/3$ mãi; bản số thực dừng sau 81 vòng với $\tau=10^{-8}$. Trên C cụt, $r^1=F(u)$ trùng giới hạn của phép bù chỉ là trùng hợp; $r^*=(5/24,19/72,19/72,19/72)$ gần $\tfrac14$ hơn vì phần dịch chuyển. Nguồn: ghi chú MĐ 03.13, VD 03.10, Tình huống 03.2.
- **Quyết định:** thêm; bỏ cột $r^1$, thêm hình trước/sau, Mệnh đề có tổng (#45); vòng 2: đường đứt $r^*$ ở ô đồ thị đường, nhãn ô bẫy C, dải tình trạng (#28, #34, #48); vòng 3: nhãn "× 4/5 mỗi vòng" báo trước Định lý co; ghi chú diễn giả nói trùng hợp trên C cụt (vòng 3, #23). **Số đếm:** 21/30. **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 4.

#### `lec03-s03-10` — Định lý co: PageRank hội tụ trên mọi đồ thị

- **Bước:** bước 8 (đánh giá: hội tụ; ĐL 03.15), công thức trung tâm.
- **Mục đích:** phát biểu định lý và cận $2\beta^t$.
- **Việc của sinh viên; bằng chứng:** tìm $t$ nhỏ nhất để $2\cdot0{,}8^t\le10^{-6}$ (66, #46).
- **Mặt trang:**
  - "**Định lý.** $0<\beta<1$: $F$ co (contraction mapping): đúng một điểm cố định $r^*$, là phân phối."
  - $$\lVert F(x)-F(y)\rVert_1\le\beta\lVert x-y\rVert_1,\qquad \lVert r^t-r^*\rVert_1\le\beta^t\underbrace{\lVert r^0-r^*\rVert_1}_{\le\lVert r^0\rVert_1+\lVert r^*\rVert_1=2}$$
  - "**Trực quan.** Mỗi vòng, khoảng cách tới $r^*$ còn không quá $\beta$ lần."
- **Hình:** `co-l1-slide.svg` (thang log, trục vòng: cận $2\cdot0{,}8^t$; đồ thị đường $\tfrac8{27}0{,}8^t$ nhãn "co đúng β"; bốn trang $\tfrac17 0{,}4^t$ nhãn "× 0,4: nhanh hơn", chấm $\tfrac4{175}$ ở vòng 2 nhãn "r² chạy tay"; đường $2\cdot0{,}85^t$; vạch $10^{-8}$ với giao điểm "86" ($\beta=0{,}8$) và "118" (đường $0{,}85$); thẻ ngoài khung đồ thị "tốt nhất: 1 vòng" kèm hình nhỏ bốn nút không cạnh (mọi trang cụt thì $r^0=r^*$, sai số 0 không có trên thang log), #46, vòng 2 #7, vòng 3).
- **Ghi chú diễn giả:** định lý không cần điều kiện nào về đồ thị, chỉ $\beta<1$. Cận 2 vì hai phân phối cách nhau không quá $1+1$ theo $\ell_1$. $\beta=\tfrac45$: $2\cdot0{,}8^{86}\approx9{,}3\cdot10^{-9}\le10^{-8}$ còn $2\cdot0{,}8^{85}\approx1{,}2\cdot10^{-8}$: 86 vòng; $\beta=0{,}85$: 118 vòng. Đồ thị đường có sai số đúng bằng $\tfrac8{27}0{,}8^t$, tức cận đạt được về tốc độ; bốn trang hội tụ nhanh hơn nhiều. Phi ví dụ: $\beta=1$ trên đồ thị đường, $\lVert M_0r^1-M_0r^0\rVert_1=\lVert r^1-r^0\rVert_1=2/3$: không có hệ số co nào nhỏ hơn 1. Nguồn: ghi chú ĐL 03.15, VD 03.11; Leskovec và cộng sự 2020, §5.1.5.
- **Quyết định:** thêm; nhãn "≤ 2" nằm trong công thức, câu Trực quan sửa chiều, 86/118 vào hình (#46); vòng 2: nhãn hình theo bảng phân loại (#7), chú thích cận 2 bằng ký hiệu, câu Trực quan (#49); vòng 3: trường hợp tốt nhất rời trục log (sai số 0 không vẽ được), thành thẻ ngoài khung (vòng 3, #24). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 5.

#### `lec03-s03-11` — Ý tưởng chứng minh: Định lý co

- **Bước:** bước 8, ý tưởng chứng minh (trần 50).
- **Mục đích:** bốn bước của chứng minh, mỗi bước một dòng.
- **Việc của sinh viên; bằng chứng:** chỉ bước dùng $\beta<1$.
- **Mặt trang:** danh sách bốn mục:
  - "*Co:* $F(x)-F(y)=\beta\bar M(x-y)$ và" $$\underbrace{\lVert\bar Mv\rVert_1\le\lVert v\rVert_1}_{(1)}$$ `.formula-legend` "(1) $\bar M\ge0$, cột tổng 1"
  - "*Có nghiệm:*" $$r=F(r)\iff(\mathrm I-\beta\bar M)r=(1-\beta)u$$ "$(\mathrm I-\beta\bar M)v=0$ cho $\lVert v\rVert_1\le\beta\lVert v\rVert_1$, nên $v=0$: ma trận vuông khả nghịch."
  - "*Duy nhất:* hai điểm cố định $r^*$, $s^*$ cho $\lVert r^*-s^*\rVert_1\le\beta\lVert r^*-s^*\rVert_1$, nên trùng nhau."
  - "*Tốc độ, phân phối:* $\lVert r^{t+1}-r^*\rVert_1\le\beta\lVert r^t-r^*\rVert_1$, quy nạp; nên $r^t\to r^*$ và $r^*$ là phân phối (MĐ)."
- **Hình:** `co-hai-lan-chay-slide.svg` (quyết định C1: trang "Ý tưởng chứng minh:" có hình giữ trần 50; vòng 2 #38; vòng 3): hai lần chạy $F$ trên đồ thị đường, mỗi vòng vẽ ba cột của cả hai véc-tơ: $x$: $(\tfrac23,0,\tfrac13)\to(\tfrac1{15},\tfrac{13}{15},\tfrac1{15})\to(\tfrac{31}{75},\tfrac{13}{75},\tfrac{31}{75})$; $y$: $(0,\tfrac23,\tfrac13)\to(\tfrac13,\tfrac13,\tfrac13)\to(\tfrac15,\tfrac35,\tfrac15)$; khoảng cách $\tfrac43\to\tfrac{16}{15}\to\tfrac{64}{75}$, mỗi bước nhãn "× 4/5"; đường đứt $r^*=(\tfrac7{27},\tfrac{13}{27},\tfrac7{27})$ nhãn "cả hai tới đây"; ô nhỏ góc hình "vì sao không giãn": trên đồ thị đường $v=(1,0,-1)$, $+1$ ở A, $-1$ ở C, sau một lần chia điểm cả hai đổ vào B, nhãn "chia hết", "trái dấu: triệt", "2 → 0"; hàng mờ "β = 1: không co" với khoảng cách giữ $\tfrac43$.
- **Ghi chú diễn giả (khoảng 150 âm tiết):** bổ đề: $\lVert Av\rVert_1\le\sum_i\sum_jA_{ij}\lvert v_j\rvert=\sum_j\lvert v_j\rvert\sum_iA_{ij}\le\lVert v\rVert_1$. Phần $(1-\beta)u$ triệt tiêu trong hiệu. Có nghiệm: ma trận $\mathrm I-\beta\bar M$ không có nhân nên khả nghịch, hệ $(\mathrm I-\beta\bar M)r=(1-\beta)u$ có đúng một nghiệm. Tổng 1: nhân $r^*=\beta\bar Mr^*+(1-\beta)u$ với $\mathbf 1^{\mathsf T}$. Không âm: mọi $r^t$ là phân phối (MĐ 03.13) và $r^t\to r^*$. $\beta<1$ dùng ở mọi bước: buộc $v=0$, buộc hai điểm cố định trùng nhau và cho $\beta^t\to0$. Phản ví dụ $\beta=1$: hàng mờ của hình. Câu hỏi "bước nào dùng $\beta<1$" có hai đáp án đúng: bước có nghiệm (buộc $v=0$) và bước tốc độ ($\beta^t\to0$); bước duy nhất dùng cùng lý do với bước có nghiệm. Chứng minh đầy đủ trong ghi chú. Nguồn: ghi chú BĐ 03.14, chứng minh ĐL 03.15.
- **Quyết định:** thêm; bỏ số hiệu bổ đề, thêm "Duy nhất" qua co và $r^*\ge0$ (#47); vòng 2: hình hai lần chạy (C1, #38); dòng Có nghiệm theo đường chứng minh của ghi chú, nhãn dưới bất đẳng thức ở legend (#39); hai đáp án ở ghi chú diễn giả (#51); vòng 3: gạch cuối đảo thứ tự: tốc độ trước, rồi $r^t\to r^*$ (hết vòng lập luận); hình vẽ ba cột mỗi vòng, đường đứt $r^*$, ô "trái dấu: triệt" cho chú giải (1) (vòng 3, #25). **Số đếm:** 48/50 (trang "Ý tưởng chứng minh:", trần 50). **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 5.

#### `lec03-s03-12` — Chọn ngưỡng dừng từ độ thay đổi

- **Bước:** bước 8 (HQ 03.16), trả lời câu hỏi của mạch.
- **Mục đích:** đổi $\Delta_t$ đo được thành cận sai số; chọn $\tau$ và số vòng.
- **Việc của sinh viên; bằng chứng:** tính $\tau$ cho $\beta=0{,}9$, $\varepsilon=10^{-6}$ ($\approx1{,}11\cdot10^{-7}$, #48).
- **Mặt trang:**
  - "**Hệ quả.**" $$\lVert r^{t+1}-r^*\rVert_1\le\underbrace{\tfrac{\beta}{1-\beta}}_{(1)}\underbrace{\Delta_t}_{(2)}$$ `.formula-legend` "(1) $\beta+\beta^2+\cdots$ · (2) đo được"
  - $$\tau=\tfrac{1-\beta}{\beta}\varepsilon\ \Rightarrow\ \lVert r-r^*\rVert_1\le\varepsilon$$
  - $$\Delta_{t+1}=\lVert F(r^{t+1})-F(r^t)\rVert_1\le\beta\,\Delta_t$$
  - "**Trực quan.** Quãng tới $r^*$ không quá tổng các bước sau."
  - "Bốn trang, $\varepsilon=10^{-8}$, $\tau=\varepsilon/4$: dừng ở vòng 21; cận: 86."
  - "**Kết luận:** $\beta=0{,}85$: tới 118 vòng theo cận $2\beta^t$, mỗi vòng $4n+m$."
- **Hình:** không.
- **Ghi chú diễn giả:** định lý cần $r^*$, chương trình không biết; hệ quả chỉ cần $\Delta_t$. Mỗi bước sau ngắn hơn bước trước ít nhất $\beta$ lần; cộng hết lại không quá $(\beta+\beta^2+\cdots)\Delta_t=\tfrac{\beta}{1-\beta}\Delta_t$. Mọi số trên trang lấy $\varepsilon=10^{-8}$. Công thức $\Delta_{t+1}\le\beta\Delta_t$ là co áp cho hai vòng liền nhau. Trên web, số vòng thường gặp cỡ 50 (MMDS §5.2); 86 và 118 là cận cho mọi đồ thị. Với $\beta=\tfrac45$, $\tau=\varepsilon/4=2{,}5\cdot10^{-9}$; bản số thực dừng sau 21 vòng, cận mọi đồ thị cho 86. Với $\beta=0{,}85$: $\tau\approx1{,}76\cdot10^{-9}$; có thể dừng sớm hơn 118 vòng. Mặc định: NetworkX `alpha` 0,85; Neo4j `dampingFactor` 0,85; Spark `resetProb` 0,15. Kết luận này là câu trả lời câu hỏi của mạch: mọi đồ thị có đúng một PageRank, số vòng biết trước. Nguồn: ghi chú HQ 03.16, VD 03.11, NX 03.17; Leskovec và cộng sự 2020, §5.1.2, tr. 179.
- **Quyết định:** thêm; chú giải (1), Trực quan, 21/86 vòng, việc $\beta=0{,}9$ (#48); câu nối sang mạch 4 đặt ở lead `s04-00` (#13); vòng 2: công thức $\Delta_{t+k}\le\beta^k\Delta_t$, Trực quan, dòng bốn trang và Kết luận theo bảng phân loại (#3); vòng 3: công thức hiển thị nói lý do ($\Delta_{t+1}\le\beta\Delta_t$ là co); $\tau$ thành công thức; $\varepsilon$ trên trang; Kết luận ghép số vòng với $4n+m$ (vòng 3, #26). **Số đếm:** 40/40. **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 5.

#### `lec03-s03-13` — Bài tập: nhóm trang liên kết đôi một và một trang đích chung

- **Bước:** bước 10 (bài tập cuối mạch; chỉ đề, lời giải ở ghi chú; #40).
- **Mục đích:** tính PageRank có bước dịch chuyển trên một họ đồ thị có nút cụt, dùng tính duy nhất của điểm cố định.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 03.2):** nhóm $N\ge2$ trang liên kết đôi một (clique); thêm trang $X$, đích của mọi trang trong nhóm, không có liên kết ra. Tính PageRank từng trang theo $N$ và $\beta$."
  - "**Gợi ý:** theo tính đối xứng và tính duy nhất, mọi trang của nhóm có cùng điểm $p$; điểm của $X$ là $x$, $\delta=x$."
- **Hình:** `nhom-x-slide.svg` (bốn trang của nhóm, mỗi cặp nối hai chiều, nhãn "mọi cặp: hai chiều"; mỗi trang một mũi tên tới X; X không có mũi tên ra, nhãn "X: nút cụt", vòng 2 #50), vẽ lại theo hình của ghi chú.
- **Ghi chú diễn giả:** MMDS Bài 5.1.3, §5.1.7, tr. 188. Mỗi trang của nhóm có bậc ra $N$; $\mathcal D=\{X\}$; $c=((1-\beta)+\beta x)/(N+1)$. Hai phương trình $p=\beta(N-1)p/N+c$, $x=\beta p+c$; trừ cho $x=p(N+\beta)/N$; với $Np+x=1$: $p=N/(N^2+N+\beta)$, $x=(N+\beta)/(N^2+N+\beta)$. Nhầm lẫn dễ gặp: quên rằng $X$ là nút cụt nên phần của $X$ cũng được bù vào $c$. Lời giải đầy đủ ở ghi chú. Nguồn: ghi chú Bài tập 03.2.
- **Quyết định:** thêm (#40; gộp trang cũ `s03-05` vào `s03-05` mới bù trang, mạch 3 giữ 14). **Số đếm:** 59/60 (đề chép từ sách, trần 60). **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 4.

### Mạch 4 — Tính trên đồ thị lớn: một vòng MapReduce (`#/4`, 12 trang, 22 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán 2: tính chất (`s04-01` danh sách liên kết ra, `s04-02` dung lượng), ý tưởng so với Thuật toán 02.27 (`s04-03`), listing (`s04-04`), chạy tay ▶ hai trang (`s04-05` tổng nút cụt, phát cặp và gộp, có câu hỏi của mạch; `s04-06` hoàn tất), cài đặt (`s04-07`), đánh giá: tính đúng (`s04-08`), chi phí (`s04-09`), giới hạn bộ nhớ trên một tỷ trang (`s04-10`). Bài tập cuối mạch: `s04-11` (câu hỏi tự kiểm tra 2 của mục 4 trong ghi chú; quyết định C3 của điều phối viên, vòng 2); recitation 03.6, 03.8 luyện thêm.

#### `lec03-s04-00` — Tính trên đồ thị lớn: một vòng MapReduce (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4."; `h2` "Tính trên đồ thị lớn: một vòng MapReduce"; `p.strand-lead` "Một tỷ trang, mười tỷ cạnh, tới một trăm mười tám vòng: mỗi vòng PageRank chạy bằng một công việc MapReduce." (25 âm tiết, số viết bằng chữ, không công thức, #13); `p.strand-keys` "danh sách liên kết ra · cặp khởi tạo · hàm hoàn tất · Combine · byte vào Reduce".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** mạch 3 để lại: tới 118 vòng $F$, mỗi vòng $4n+m$ phép toán và hai véc-tơ $1{,}6\cdot10^{10}$ byte trên một máy. Mạch này đặt một vòng $F$ lên cụm máy bằng nhân ma trận–véc-tơ của Bài 02, đếm $I$, $H$, và tìm giới hạn bộ nhớ mà mạch 5 gỡ.
- **Quyết định:** thêm; lead mang số kế thừa (#13). **Số đếm:** 0. **note-topic-id:** `lec-03-topic-13`. **Mục tiêu:** 6.

#### `lec03-s04-01` — Danh sách liên kết ra

- **Bước:** bước 4 (tính chất: ma trận thưa; Đ 03.18, VD 03.12).
- **Mục đích:** thay ma trận đặc bằng một bản ghi cho mỗi nguồn.
- **Việc của sinh viên; bằng chứng:** dựng lại cột A của $M_0$ từ bản ghi của A.
- **Mặt trang:**
  - "**Định nghĩa.** Danh sách liên kết ra (out-link list): mỗi nguồn $j$ một bản ghi $(j,d_j,[i_1,\ldots,i_{d_j}])$."
  - "Cột $j$ của $M_0$: ô khác 0 bằng $1/d_j$."
  - bảng `Nguồn | $d_j$ | Đích`:
    - A | 3 | B, C, D
    - B | 2 | A, D
    - C | 1 | A
    - D | 2 | B, C
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** $M_0$ là ma trận thưa (sparse matrix): một tỷ trang chỉ có tỷ lệ $10^{-8}$ ô khác 0 (mạch 1). Mọi ô khác 0 của cột $j$ bằng nhau, nên bậc ra và danh sách đích đủ dựng lại cột: bản ghi của A cho $1/3$ ở hàng B, C, D. Nút cụt có bản ghi $(j,0,[\,])$ (lý do ở `s04-07`). Mỗi đích một lần, nên danh sách khớp giả thiết của TL 03.6. MMDS Ví dụ 5.7, Hình 5.11, tr. 190. Nguồn: ghi chú §4.1, Đ 03.18, VD 03.12.
- **Quyết định:** thêm; bỏ câu $10^{-8}$, thêm dòng cột $j$ (#49). **Số đếm:** 39/40. **note-topic-id:** `lec-03-topic-14`. **Mục tiêu:** 6.

#### `lec03-s04-02` — Dung lượng: ma trận đặc và danh sách liên kết ra

- **Bước:** bước 4 (tính chất: dung lượng, MĐ 03.19), công thức có nhãn.
- **Mục đích:** so hai cách lưu bằng byte.
- **Việc của sinh viên; bằng chứng:** tính $S_{\text{adj}}$ cho bốn trang (48 byte).
- **Mặt trang:**
  - "**Mô hình:** số thực 8 byte; mã trang, bậc 4 byte."
  - $$S_{\text{dense}}=8n^2,\qquad S_{\text{adj}}=4(\underbrace{n}_{(1)}+\underbrace{m}_{(2)})$$ `.formula-legend` "(1) mỗi bản ghi một bậc, mã nguồn theo thứ tự · (2) mỗi cạnh một mã đích"
- **Hình:** `dung-luong-slide.svg` (thang log, một tỷ trang: thanh "ma trận đặc" $8\cdot10^{18}$, thanh "danh sách" $4{,}4\cdot10^{10}$ nhãn "L: chia, đọc dần", thanh thứ ba "véc-tơ r" $8\cdot10^9$ nhãn "giả thiết: giữ cả r" (vòng 3: `s04-10` xét lại giả thiết này) (#51, vòng 2 #53); khác `ma-tran-dac-slide.svg` của `s01-12` ở chỗ so hai cách lưu cạnh).
- **Ghi chú diễn giả:** mã nguồn suy ra từ thứ tự bản ghi, nên mỗi bản ghi chỉ cần bậc ra 4 byte cộng $4d_j$ byte đích; tổng $4n+4m$. Bốn trang: $8\cdot16=128$ và $4\cdot12=48$ byte. Một tỷ trang: $8\cdot10^{18}$ và $4{,}4\cdot10^{10}$ byte; danh sách nhỏ hơn ma trận đặc khoảng $10^8$ lần. Nguồn: ghi chú MĐ 03.19; Leskovec và cộng sự 2020, §5.2.1, tr. 190.
- **Quyết định:** thêm; chú giải (1) sửa theo MĐ 03.19 (bản cũ "một bậc, một mã" cho $4(2n+m)=64\ne48$, #51); số trên trang chuyển vào hình và ghi chú diễn giả (#4); vòng 3: nhãn hình báo "giữ cả $r$" là giả thiết, "L: chia" (vòng 3, #28). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-14`. **Mục tiêu:** 7.

#### `lec03-s04-03` — Như nhân ma trận–véc-tơ của Bài 02, khác ở ba điểm

- **Bước:** bước 5 (ý tưởng, so với thuật toán đã biết; Đ 03.20).
- **Mục đích:** nêu ba chỗ khác TL 02.27 và lý do của mỗi chỗ; cho thấy cặp đi từ đâu tới đâu.
- **Việc của sinh viên; bằng chứng:** nêu điều xảy ra với trang không có liên kết vào nếu bỏ cặp khởi tạo.
- **Mặt trang:** bảng `Thuật toán 02.27 | PageRank | Lý do`:
    - đọc phần tử $(i,j,m_{ij})$ | đọc bản ghi $(j,d_j,[\ldots])$ | giá trị từ $d_j$
    - Reduce: tổng | Reduce: $\beta z+c$ (hoàn tất) | cần $F(r)_i$
    - điền hàng vắng $z_i=0$ | phát cặp khởi tạo $(i,0)$ | nhận $c$
- **Hình:** `y-tuong-mapreduce-slide.svg` (bản ghi "A · 3 · B, C, D" phát ba cặp $\tfrac1{12}$ và cặp khởi tạo $(\mathrm A,0)$ viền đứt; ô Reduce của khóa A, đầu ô "chưa Combine", nhãn "chỉ thấy khóa A", nhận ba thẻ "0" viền đứt, "1/8 · từ B", "1/4 · từ C" → "z = 3/8" → "×4/5 + 1/20" → "7/20"; cặp khởi tạo nhãn "luôn tới Reduce"; nhãn "chia tại nguồn" ở phía Map, "cộng tại đích" ở phía Reduce; hộp nhỏ góc trên trái, trước phía Map, nhãn "lượt trước Map", trong hộp "δ = 0 → c = 1/20", mũi tên tới ô "+ 1/20" của Reduce, #52, vòng 2 #54, #55, vòng 3).
- **Ghi chú diễn giả:** hàng 1: $m_{ij}=1/d_j$ suy ra từ bậc, nên bản ghi đủ. Đ 03.20: cặp khởi tạo của trang $i$ là $(i,0)$, hàm hoàn tất $\phi(z)=\beta z+c$ với $c$ tính từ $r$ của vòng. Nhắc lại Bài 02: Combine đúng khi Reduce có dạng $\phi(\bigoplus L)$ (Mệnh đề 02.21); ở đây $\oplus=+$. Combine chỉ cộng; $\phi$ không áp ở Combine (lý do ở `s04-07`). $\delta$ tính bằng một lượt riêng trước công việc. Nguồn: ghi chú §4.1 đoạn cuối, Đ 03.20; Bài 02 TL 02.27, MĐ 02.21.
- **Quyết định:** thêm; hình ý tưởng, hàng 3 sửa, cột lý do hàng 1 và dòng Nhắc lại xuống ghi chú diễn giả, giữ tiêu đề (#52, #6); vòng 2: hình có thẻ của khóa A và các nhãn chia/cộng (#54); "δ tính trước" thành nhãn hình vì hàng bảng thứ tư làm trang vượt 30 (#55); vòng 3: ô lý do hàng 1 điền "giá trị từ $d_j$"; hình cho thấy vì sao $\delta$ tính trước (Reduce A chỉ thấy khóa A) (vòng 3, #29). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-15`. **Mục tiêu:** 6.

#### `lec03-s04-04` — Thuật toán: một vòng PageRank bằng MapReduce

- **Bước:** bước 6 (listing; TL 03.21).
- **Mục đích:** viết đủ ba thủ tục, tên trùng hàm Python.
- **Việc của sinh viên; bằng chứng:** chỉ dòng phát cặp khởi tạo và dòng áp $\phi$.
- **Mặt trang:**
  - "**Đầu vào:** $L$ chia thành $P_{\text{Map}}$ phần; $r$; $\beta$. **Đầu ra:** $n$ cặp $(i,F(r)_i)$. **Giả thiết:** mỗi tác vụ giữ cả $r$."
  - hai cột, mỗi dòng ≤ 40 ký tự:
    ```
    MỘT-VÒNG-MAPREDUCE(L, r, β)
    1 δ ← TỔNG-NÚT-CỤT(L, r)  ▷ tổng nút cụt
    2 c ← ((1 − β) + βδ)/n  ▷ phần chung
    3 chạy MapReduce trên L với
    4   Map: MAP-LIÊN-KẾT
    5   Combine: cộng cùng khóa  ▷ gộp
    6   Reduce: REDUCE-HOÀN-TẤT
    ```
    ```
    MAP-LIÊN-KẾT(j, dⱼ, đích, r)
    1 phát (j, 0)  ▷ phát cặp
    2 mỗi đích i: phát (i, rⱼ/dⱼ)

    REDUCE-HOÀN-TẤT(i, Lᵢ)
    1 z ← Σ x, x ∈ Lᵢ  ▷ hoàn tất
    2 trả (i, β z + c)
    ```
- **Hình:** không (listing).
- **Ghi chú diễn giả:** phép toán quyết định là dòng 2 của MAP-LIÊN-KẾT, một cặp mỗi cạnh; Combine là Thuật toán 02.20. Chi phí: $n$ cho tổng nút cụt, $n+m$ cặp phát, tới $n+m$ phép cộng khi gộp, $n$ phép hoàn tất. Hàm `mot_vong_mapreduce`, `map_lien_ket`, `combine_cong`, `reduce_hoan_tat` của gói. Nguồn: ghi chú TL 03.21.
- **Quyết định:** thêm; vòng 2: nhãn *phần chung* ở dòng 2 (#56). **Số đếm:** 22/40 (chữ ngoài `<pre>`). **note-topic-id:** `lec-03-topic-15`. **Mục tiêu:** 6.

#### `lec03-s04-05` — Ví dụ: một vòng MapReduce trên bốn trang, phát cặp và gộp ▶

- **Bước:** bước 6, chạy tay (VD 03.13, phần đầu); ví dụ tính tay của mạch; câu hỏi của mạch (NT33) đặt trên mặt trang, lời giải ở fragment cuối.
- **Mục đích:** cho thấy cặp nào tới Reduce và Combine gộp gì.
- **Việc của sinh viên; bằng chứng:** chọn danh sách của khóa A trước khi fragment *gộp* hiện.
- **Mặt trang (`data-handrun="true"`):**
  - "**Câu hỏi:** có Combine, Reduce của A nhận gì? (A) $[\tfrac18,\tfrac14]$ (B) $[0,\tfrac18,\tfrac14]$ (C) $[\tfrac38]$ (D) $[\tfrac18,\tfrac14,\tfrac1{20}]$"
  - "**Lời giải:** (A): tác vụ 1 gộp $0+\tfrac18$; tác vụ 2 gửi $\tfrac14$."
- **Hình:** `mapreduce-hai-tac-vu-run-0..4.svg` lớp 0–3: lớp 0 hai tác vụ ("bản ghi A, B", "bản ghi C, D", nhãn "r = u, β = 4/5"); lớp 1 "tổng nút cụt" với nhãn "không nút cụt", "δ = 0, c = 1/20"; lớp 2 "phát cặp" (7 và 5 cặp; nhãn phép chia "1/4 ÷ 3" trên cặp của A, "÷ 2" của B và D, "÷ 1" của C; cặp khởi tạo viền đứt); lớp 3 "gộp" (4 và 4 cặp; các cặp khóa A viền đậm, nhãn "khóa A") (#53).
- **Fragment:** 0: câu hỏi, lớp 0; 1: lớp 1 (*tổng nút cụt*, dòng 1–2 của listing); 2: lớp 2 (*phát cặp*); 3: lớp 3 (*gộp*); 4: dòng lời giải.
- **Ghi chú diễn giả (hiểu nhầm):** (B) quên Combine cộng cả cặp khởi tạo trong tác vụ 1; (C) nghĩ Combine gộp qua các tác vụ; (D) nghĩ $c$ là một cặp phát ở Map. Tác vụ 1 giữ bản ghi A, B; tác vụ 2 giữ C, D; $r=u$, $\beta=\tfrac45$. Cặp tác vụ 1 phát: $(\mathrm A,0)$, $(\mathrm B,\tfrac1{12})$, $(\mathrm C,\tfrac1{12})$, $(\mathrm D,\tfrac1{12})$, $(\mathrm B,0)$, $(\mathrm A,\tfrac18)$, $(\mathrm D,\tfrac18)$; tác vụ 2: $(\mathrm C,0)$, $(\mathrm A,\tfrac14)$, $(\mathrm D,0)$, $(\mathrm B,\tfrac18)$, $(\mathrm C,\tfrac18)$. Nguồn: ghi chú VD 03.13.
- **Quyết định:** thêm; câu hỏi thêm "có Combine" (một đáp án đúng), fragment *tổng nút cụt*, dòng phân tác vụ vào hình (#53); vòng 2: nhãn phép chia đủ bốn nguồn, "không nút cụt" (#57). **Số đếm:** 30/30. **note-topic-id:** `lec-03-topic-15`. **Mục tiêu:** 6.

#### `lec03-s04-06` — Ví dụ: một vòng MapReduce trên bốn trang, hoàn tất ▶

- **Bước:** bước 6, chạy tay (VD 03.13, phần sau).
- **Mục đích:** áp hàm hoàn tất ở Reduce và đếm cặp.
- **Việc của sinh viên; bằng chứng:** tính điểm của D từ $[\tfrac5{24},0]$.
- **Mặt trang (`data-handrun="true"`):**
  - bảng `Khóa | $L_i$ | $z$ | $\tfrac45z+\tfrac1{20}$`:
    - A | $[\tfrac18,\tfrac14]$ | $\tfrac38$ | $\tfrac7{20}$
    - B | $[\tfrac1{12},\tfrac18]$ | $\tfrac5{24}$ | $\tfrac{13}{60}$
    - C | $[\tfrac1{12},\tfrac18]$ | $\tfrac5{24}$ | $\tfrac{13}{60}$
    - D | $[\tfrac5{24},0]$ | $\tfrac5{24}$ | $\tfrac{13}{60}$
  - "Tổng: $\tfrac7{20}+3\cdot\tfrac{13}{60}=1$; trùng $r^1$ của PageRank trên bốn trang."
  - "Không Combine: $7+5=12$ cặp; có Combine: $4+4=8$ cặp."
- **Hình:** `mapreduce-hai-tac-vu-run-0..4.svg` lớp 3–4 (nhỏ, giữ, #54): lớp 4 "gom theo khóa": mỗi hộp Reduce ghi danh sách $L_i$ nhận từ hai tác vụ, hộp A viền đậm "khóa A: 2 cặp" (vòng 2 #58). Vòng 3 bỏ lớp 5 "hoàn tất": nó lộ điểm $\tfrac{13}{60}$ của D trước việc của sinh viên và lặp số của bảng (NT30); bảng lo phép tính hoàn tất.
- **Fragment:** 0: lớp 4 (danh sách $L_i$ trên hình); 1–4: một hàng mỗi khóa (*hoàn tất*); 5: hai dòng cuối. Fragment chỉ thêm.
- **Ghi chú diễn giả:** kết quả trùng $r^1$ ở `s03-08`; 12 và 8 cặp là $q$ dùng ở `s04-09`. Gói: `mot_vong_mapreduce(G, r, Fraction(4,5), [["A","B"],["C","D"]])`. Nguồn: ghi chú VD 03.13.
- **Quyết định:** thêm; dòng tổng, bỏ dòng nối bất biến (#54); vòng 2: thêm lớp gom theo khóa và lớp hoàn tất (#58); vòng 3: bỏ lớp 5 của hình (lộ đáp án, trùng bảng); sửa mô tả fragment 0 (vòng 3, #30). **Số đếm:** 22/30. **note-topic-id:** `lec-03-topic-15`. **Mục tiêu:** 6.

#### `lec03-s04-07` — Cài đặt: một vòng MapReduce

- **Bước:** bước 7 (điểm cần lưu ý, không mã).
- **Mục đích:** nêu bốn điểm dễ sai, mỗi điểm một hậu quả có số.
- **Việc của sinh viên; bằng chứng:** tính điểm B khi Combine áp $\phi$ ($\tfrac7{60}+\tfrac3{20}=\tfrac4{15}$ thay $\tfrac{13}{60}$, vòng 2 #12).
- **Mặt trang:** bảng `Điểm | Lưu ý`:
    - $\phi$ chỉ ở Reduce | Combine áp $\phi$: A nhận $\tfrac25$ thay $\tfrac7{20}$
    - bậc ra | toàn đồ thị; A tách hai phần: gửi $\tfrac12$, tổng $\tfrac65$
    - bản ghi nút cụt | giữ $(j,0,[\,])$; C cụt thiếu nó: $c=\tfrac1{20}$ thay $\tfrac1{10}$
    - mỗi vòng | một công việc, ghi $r$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** Combine áp $\phi$ thì $c=1/20$ bị cộng hai lần cho A: tác vụ 1 gửi $\tfrac45\cdot\tfrac18+\tfrac1{20}=\tfrac3{20}$, tác vụ 2 gửi $\tfrac45\cdot\tfrac14+\tfrac1{20}=\tfrac14$; Combine khi đó không phát $\bigoplus L$ như MĐ 02.21 đòi hỏi. Bậc cục bộ: bản ghi A chia hai phần cho hai tác vụ với bậc 2 và 1 thì tổng điểm mới là $\tfrac65$. Trên biến thể C cụt, thiếu bản ghi của C thì $\delta=0$, $c=\tfrac1{20}$ thay $\tfrac1{10}$, tổng điểm mới $\tfrac45$. Mỗi vòng ghi véc-tơ mới ra hệ thống tệp, vòng sau đọc lại. Gói mô phỏng pha chuyển dữ liệu trung gian (shuffle) bằng một từ điển. Bậc cục bộ: A có ba cạnh chia thành hai phần (bậc 2 và 1), gửi $\tfrac18+\tfrac18+\tfrac14=\tfrac12$ thay $\tfrac14$; tổng $z$ thành $\tfrac54$ và $\tfrac45\cdot\tfrac54+4\cdot\tfrac1{20}=\tfrac65$. Bậc cục bộ xuất hiện khi cạnh của một nguồn bị chia ra nhiều phần, như các khối của mạch 5. Nguồn: ghi chú §4.2 đoạn cuối, §4.3, NX 03.22.
- **Quyết định:** thêm; mỗi lưu ý một hậu quả có số, giữ ý "mỗi vòng một công việc" ở đây (#55, #56); vòng 2: "C cụt:" cho hậu quả thiếu bản ghi nút cụt, nguồn của tổng $\tfrac65$, hàng 4 rút gọn (#11); việc mới (#12); vòng 3: hàng bậc ra có tình huống ("A tách hai phần: gửi $\tfrac12$") thay một con số (vòng 3, #31). **Số đếm:** 38/40. **note-topic-id:** `lec-03-topic-16`. **Mục tiêu:** 6.

#### `lec03-s04-08` — Tính đúng: một vòng MapReduce

- **Bước:** bước 8 (đánh giá: tính đúng, MĐ 03.23; trần 50).
- **Mục đích:** chứng minh Reduce trả $F(r)_i$ cho mọi trang bằng bất biến qua ba bước trùng nhãn listing.
- **Việc của sinh viên; bằng chứng:** kiểm bất biến ở khóa D: $\tfrac1{12}+\tfrac18=\tfrac5{24}$ (vòng 2 #59).
- **Mặt trang:**
  - "**Mệnh đề.** Đủ bản ghi, bậc toàn đồ thị, Combine chỉ cộng: trả $n$ cặp $(i,F(r)_i)$."
  - "**Bất biến:** tổng giá trị khóa $i$, mọi tác vụ, bằng $(M_0r)_i$."
  - bảng `Bước | Vì sao`:
    - phát cặp | khóa $i$: $0$ và $r_j/d_j$, $j\to i$
    - gộp | tổng không đổi; Reduce nhận đủ khóa $i$
    - hoàn tất | $\delta$ đọc mọi bản ghi bậc 0; $\beta(M_0r)_i+c=F(r)_i$
- **Hình:** không.
- **Ghi chú diễn giả:** bước *gộp* dùng MĐ 02.13 (Reduce gọi đúng một lần mỗi khóa) và MĐ 02.21. Bước *tổng nút cụt* đọc mọi bản ghi bậc 0, nên $c$ đúng. Cặp khởi tạo bảo đảm mọi trang có khóa. Phi ví dụ bỏ cặp khởi tạo: trang không có liên kết vào nhận 0 thay $c$. Nguồn: ghi chú MĐ 03.23 và chứng minh; câu hỏi tự kiểm tra §4.
- **Quyết định:** thêm; dòng Bất biến, bỏ dòng "Bỏ cặp khởi tạo" (#57); vòng 2: hàng *gộp* và *hoàn tất* nêu lý do, hàng *phát cặp* rút gọn (#59). **Số đếm:** 50/50 (trang "Tính đúng:", trần 50). **note-topic-id:** `lec-03-topic-17`. **Mục tiêu:** 6.

#### `lec03-s04-09` — Chi phí: một vòng MapReduce

- **Bước:** bước 8 (đánh giá: chi phí, MĐ 03.24, VD 03.14; tốt nhất và xấu nhất), công thức có nhãn và màu $\tD{H}$ (bảng là biểu diễn thứ hai).
- **Mục đích:** đếm bộ nhớ một tác vụ, $I$, $H$, phép toán; số trên bốn trang.
- **Việc của sinh viên; bằng chứng:** tính $I$ cho hai tác vụ (112).
- **Mặt trang:**
  - "**Mô hình:** cặp 12 byte; $q$: số khóa phân biệt, cộng trên các tác vụ."
  - $$I=\underbrace{S_{\text{adj}}}_{(1)}+\underbrace{8n\,P_{\text{Map}}}_{(2)}$$ `.formula-legend` "(1) đọc $L$ một lần · (2) mỗi tác vụ đọc $r$"
  - bảng `Đại lượng | Không Combine | Có Combine`:
    - $B_{\text{task}}$ | $r$: $8n$ | $r$ và mảng tổng: $16n$
    - $\tD{H}$ | $12(n+m)$ | $12q$; tốt nhất $q=n$, xấu nhất $q=n+m$
    - bốn trang, $\tD{H}$ | 144 | 48 (1 tác vụ); 96 (2 tác vụ)
    - phép toán | $O(n+m)$ | $O(n+m)$
  - "**Trực quan.** Combine cần mảng tổng để gộp cặp cùng khóa."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** một cặp 12 byte: khóa 4, giá trị 8. $I=48+8\cdot4\cdot2=112$ byte. Có Combine, tác vụ giữ thêm mảng tổng $8n$ byte, nên $16n$. Tốt nhất: một tác vụ giữ mọi bản ghi, $q=n$; xấu nhất: $q=n+m$, khi không tác vụ nào có hai cặp cùng khóa (bài tập cuối mục). Lần chạy hai tác vụ ở ví dụ trước có $q=8$, $H=96$. Trường hợp trung bình phụ thuộc cách chia bản ghi, mô hình không cho cận chung. Màu của $H$ trùng thanh $H$ trên hình trang sau. Phép toán: $n+m$ cặp phát, tới $n+m$ phép cộng. Nguồn: ghi chú MĐ 03.24, VD 03.14.
- **Quyết định:** thêm; tách $H$ hai trường hợp, bỏ `\text{hay}`, hàng tốt nhất/xấu nhất, Trực quan (#58); trần 60 của bảng chi phí (NT-DSFA-7, ngoại lệ `SYLL40`, mục 11); vòng 2: hàng bốn trang thêm hai tác vụ 96, bỏ bốn tác vụ (thành bài tập cuối mạch), trường hợp trung bình ở ghi chú diễn giả; giữ `\tD` vì thanh $H$ ở hình trang sau cùng màu `term-d` (#60); vòng 3: gọi tên tốt nhất, xấu nhất của $q$; trường hợp trung bình ở mục 12 (vòng 3, #32). **Số đếm:** 58/60. **note-topic-id:** `lec-03-topic-17`. **Mục tiêu:** 7.

#### `lec03-s04-10` — Một tỷ trang: một tác vụ không giữ nổi $r$

- **Bước:** bước 8 (đánh giá: giới hạn), mở mạch 5 (câu hỏi của mạch trả lời ở `s04-08`).
- **Mục đích:** cho thấy bằng số vì sao cần chia véc-tơ.
- **Việc của sinh viên; bằng chứng:** so $16n$ với $B_{\max}$.
- **Mặt trang:**
  - "Giả sử $B_{\max}=4\cdot10^9$ byte."
  - "**Nhắc lại:** dải dọc (Bài 02) chỉ chia $r$, không chia các tổng."
  - "**Kết luận:** mảng tổng $8n>B_{\max}$: chia cả $r$ lẫn các tổng."
- **Hình:** `bo-nho-tac-vu-slide.svg`, hai phần (#59): trái là tác vụ 1 của `s04-05`, chỉ đọc $r_{\mathrm A}$, $r_{\mathrm B}$ (nhãn "chỉ cần nửa r"), nhưng mảng tổng đủ 4 ô $\tfrac18$, $\tfrac1{12}$, $\tfrac1{12}$, $\tfrac5{24}$ (nhãn "tổng cho cả 4 trang"), cột A, B viền nhãn "cột A, B: dải dọc"; mũi tên hai chiều giữa mảng tổng và hộp đĩa nhãn "đọc ghi lặp"; phải là các thanh một tỷ trang cùng thang: "giữ r" $8\cdot10^9$, "có Combine" $1{,}6\cdot10^{10}$, vạch $B_{\max}$ "giả sử"; sau một vạch ngăn, thanh "H không Combine" $1{,}32\cdot10^{11}$ nhãn "qua mạng", "nếu bỏ Combine", tô `term-d` như $H$ ở trang chi phí (vòng 2 #6, #60).
- **Ghi chú diễn giả:** $n=10^9$: giữ $r$ cần $8\cdot10^9$ byte, có Combine $1{,}6\cdot10^{10}$ byte. $B_{\max}$ là giả định của học phần, không phải số của một hệ thống. Dải dọc (Thuật toán 02.31) cho mỗi tác vụ một đoạn $r$, nhưng cạnh của dải cột tới đích ở mọi trang; khi bộ nhớ chỉ giữ một phần các tổng, mỗi cặp tới đích ngoài phần đó buộc đọc từ đĩa, gọi là đọc ghi lặp (thrashing). Không Combine, $H=12(n+m)=1{,}32\cdot10^{11}$ byte mỗi vòng. Nguồn: ghi chú §4.4 đoạn cuối; Leskovec và cộng sự 2020, §5.2.3, tr. 191–192.
- **Quyết định:** thêm; hình hai phần, bỏ dòng "một vòng là một công việc" (#55, #59); vòng 2: Kết luận khớp dòng Nhắc lại, dòng đầu rút gọn (#5); nhãn dải dọc, đọc ghi lặp, thanh $H$ tách riêng (#6); vòng 3: điều kiện đúng: dải dọc hỏng khi riêng mảng tổng $8n$ vượt $B_{\max}$, không phải $16n$ (vòng 3, #33). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-17`. **Mục tiêu:** 7.

#### `lec03-s04-11` — Bài tập: bốn tác vụ, mỗi tác vụ một bản ghi

- **Bước:** bước 10 (bài tập cuối mạch; chỉ đề, lời giải ở ghi chú diễn giả; quyết định C3 của điều phối viên, vòng 2).
- **Mục đích:** tính $I$ và $H$ ở trường hợp xấu nhất của Combine, dùng MĐ 03.24.
- **Việc của sinh viên; bằng chứng:** tính $I$ và $H$; nêu vì sao Combine không gộp được cặp nào.
- **Mặt trang:** "**Câu hỏi:** bốn tác vụ Map, mỗi tác vụ đọc một bản ghi của bốn trang. Tính $I$, $H$ có Combine; vì sao Combine không gộp được cặp nào?"
- **Hình:** không.
- **Ghi chú diễn giả (lời giải):** $I=48+8\cdot4\cdot4=176$ byte. Mỗi tác vụ phát khóa của nguồn và các đích: A phát A, B, C, D (4 khóa); B phát B, A, D (3); C phát C, A (2); D phát D, B, C (3). $q=12=n+m$, $H=144$ byte: mỗi tác vụ không có hai cặp cùng khóa, nên Combine không gộp được gì. Nhầm lẫn dễ gặp: tính $I$ với $8n$ một lần, quên mỗi tác vụ đọc cả $r$. Nguồn: ghi chú câu hỏi tự kiểm tra 2 của mục 4 và lời giải.
- **Quyết định:** thêm (vòng 2, C3; đề lấy nguyên từ ghi chú; phần giảng 71 ≤ 72, không trang bù); vòng 3: đề viết lại, không chép nguyên văn câu tự kiểm tra (NOTECOPY), nêu đủ câu hỏi (vòng 3, #34). **Số đếm:** 29/60 (đề bài tập, trần 60). **note-topic-id:** `lec-03-topic-17`. **Mục tiêu:** 7.

### Mạch 5 — Chia khối và gộp theo hàng khối (`#/5`, 12 trang, 22 phút)

Hai cải tiến của Thuật toán 03.21: chia $k^2$ khối (ý tưởng và định nghĩa `s05-01`, listing `s05-02`, chạy tay ▶ hai trang `s05-03` lập khối, có câu hỏi của mạch, và `s05-04` phát cặp, gộp, hoàn tất; đánh giá và chọn $k$ cho một tỷ trang `s05-05`) và một tác vụ cho mỗi hàng khối (ý tưởng `s05-06`, listing `s05-07`, chạy tay ▶ `s05-08`, đánh giá `s05-09`); so sánh ba cách trả lời câu hỏi của mạch (`s05-10`); bài tập (`s05-11`). Mỗi cải tiến đi quá vòng rút gọn (có chạy tay và tính đúng): ngoại lệ có chủ ý, mục 12.

#### `lec03-s05-00` — Chia khối và gộp theo hàng khối (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5."; `h2` "Chia khối và gộp theo hàng khối"; `p.strand-lead` "Một tác vụ cần mười sáu tỷ byte, giả sử máy có bốn tỷ: chia trang thành đoạn để mỗi tác vụ giữ một phần." (25 âm tiết, số viết bằng chữ, #13); `p.strand-keys` "đoạn · khối · hàng khối · bộ nhớ một tác vụ · byte vào Reduce".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** mạch 4 để lại: với $n=10^9$, một tác vụ cần $1{,}6\cdot10^{10}$ byte khi có Combine, vượt $B_{\max}=4\cdot10^9$ (giả sử); dải dọc gây đọc ghi lặp. Mạch này chia cả trang nguồn lẫn trang đích, chọn $k$ cho một tỷ trang, rồi giảm $H$ từ tới $12kn$ về $12n$.
- **Quyết định:** thêm; lead mang số kế thừa (#13). **Số đếm:** 0. **note-topic-id:** `lec-03-topic-18`. **Mục tiêu:** 7.

#### `lec03-s05-01` — Chia trang nguồn và trang đích thành $k$ đoạn

- **Bước:** bước 5 của cải tiến 1 (ý tưởng) cùng Đ 03.25.
- **Mục đích:** nêu vì sao chia hai chiều; định nghĩa đoạn và khối; viết một vòng theo khối.
- **Việc của sinh viên; bằng chứng:** liệt kê cạnh của $M_{21}$ trên bốn trang.
- **Mặt trang:**
  - "Tác vụ cần điểm nguồn, tổng đích: chia cả hai, bộ nhớ chia $k$."
  - "**Định nghĩa.** Đoạn $V_1,\ldots,V_k$ rời nhau, chia $V$; khối (block) $M_{ab}$: cạnh từ $V_b$ tới $V_a$."
  - $$z_a=\sum_{b=1}^k M_{ab}\,r_b$$
- **Hình:** `luoi-khoi-slide.svg` (bốn trang, $k=2$: lưới $2\times2$ của $M_0$ có ô số, nhãn "hàng: đích", "cột: nguồn"; số cạnh mỗi khối 2, 2, 3, 1; $M_{21}$ viền đậm nhãn "đọc r₁"; nhãn "A: 1/8 + 1/4" nối bằng hai đường dẫn tới ô của B và C trong hàng A, dưới hai số hạng thẻ "từ M₁₁", "từ M₁₂"; nhãn "r = 1/4 mỗi trang"; một dải dọc tô nhạt nhãn "dải dọc: giữ 4 tổng" đặt song song với khối $M_{21}$ nhãn "khối: giữ 2 tổng", #61, vòng 2 #62, vòng 3: bỏ nhãn trùng).
- **Ghi chú diễn giả:** tác vụ của $M_{ab}$ chỉ giữ $r_b$ và các tổng trên $V_a$, mỗi phần $8n/k$ byte. Biểu diễn của $M_{ab}$: mỗi nguồn $j\in V_b$ có đích trong $V_a$ một bản ghi gồm $j$, $d_j$ và danh sách đích trong $V_a$; $d_j$ là bậc toàn đồ thị (bảng bản ghi ở `s05-03`). Khác dải dọc của Bài 02: dải chỉ chia nguồn, khối chia cả đích nên các tổng của Combine cũng chia $k$. MMDS Hình 5.13–5.14, tr. 193–194. Nguồn: ghi chú §5.1, Đ 03.25; Leskovec và cộng sự 2020, §5.2.3, tr. 192–193.
- **Quyết định:** thêm; câu ý tưởng trước định nghĩa, lưới có ô số, dòng $z_1$ thành nhãn hình, bỏ nửa dải dọc (đã ở `s04-10`); định nghĩa hàng khối chuyển sang `s05-06`, nơi dùng nó (#61); vòng 2: nhãn hình "A: 1/8 + 1/4" thay "z₁", dải dọc so với khối (#62); vòng 3: "rời nhau" trong định nghĩa (tiền đề của "mỗi cạnh một khối"); một cặp nhãn "giữ 4 tổng" / "giữ 2 tổng"; thẻ "từ M₁₁", "từ M₁₂" (vòng 3, #35). **Số đếm:** 30/30. **note-topic-id:** `lec-03-topic-19`. **Mục tiêu:** 7.

#### `lec03-s05-02` — Thuật toán: một vòng theo khối

- **Bước:** bước 6 (listing của cải tiến 1; TL 03.26), đủ mọi bước.
- **Mục đích:** viết đủ bước hai thủ tục; viền ba chỗ khác TL 03.21.
- **Việc của sinh viên; bằng chứng:** giải thích vì sao mỗi trang cần đúng một cặp khởi tạo (vòng 2 #64).
- **Mặt trang:**
  - "**Đầu vào:** $L$, $k^2$ khối, đoạn $r_1,\ldots,r_k$, $\beta$. **Đầu ra:** $n$ cặp $(i,F(r)_i)$."
  - hai cột, mỗi dòng ≤ 40 ký tự; ba chỗ khác `s04-04` viền đậm, nhãn bên viền "$k^2$ tác vụ", "chỉ khối chéo", "đích trong $V_a$" (#62):
    ```
    MỘT-VÒNG-THEO-KHỐI(khối, r, β)
    1 δ ← TỔNG-NÚT-CỤT(L, r)  ▷ tổng nút cụt
    2 c ← ((1 − β) + βδ)/n
    3 chạy MapReduce, k² tác vụ Map:
    4   (a, b): MAP-KHỐI(a, b, M<sub>ab</sub>, r<sub>b</sub>)
    5   Combine: cộng cùng khóa  ▷ gộp
    6   Reduce: REDUCE-HOÀN-TẤT  ▷ hoàn tất
    ```
    ```
    MAP-KHỐI(a, b, M<sub>ab</sub>, r<sub>b</sub>)  ▷ phát cặp
    1 nếu a = b: phát (i, 0), i ∈ V<sub>a</sub>
    2 mỗi bản ghi (j, dⱼ, đích) của M<sub>ab</sub>,
    3   mỗi đích i: phát (i, rⱼ/dⱼ)
    ```
- **Hình:** không (listing).
- **Ghi chú diễn giả:** cặp khởi tạo của mỗi trang phát đúng một lần, ở khối chéo của đoạn chứa nó. $n+m$ cặp phát ra, $O(n+m)$ phép toán mỗi vòng, như TL 03.21. Bước *hoàn tất* là REDUCE-HOÀN-TẤT của mạch 4. Hàm `chia_khoi`, `map_khoi`, `mot_vong_theo_khoi` của gói. Nguồn: ghi chú TL 03.26.
- **Quyết định:** thêm; listing đủ năm bước như TL 03.26 nói (#62; đề xuất ghi chú viết đủ các bước ở mục 13); vòng 2: $L$ ở dòng Đầu vào (#10); lời gọi MAP-KHỐI đầy đủ, nhãn *hoàn tất* ở dòng Reduce (REDUCE-HOÀN-TẤT có trong TL 03.21 của ghi chú), mọi dòng ≤ 40 ký tự (#63); việc mới (#64); vòng 3: "▷ phát cặp" lên dòng tên thủ tục, hết dòng chú thích đứng riêng (vòng 3, #36). **Số đếm:** 22/40 (chữ ngoài `<pre>`). **note-topic-id:** `lec-03-topic-19`. **Mục tiêu:** 7.

#### `lec03-s05-03` — Ví dụ: bốn khối của bốn trang, lập khối ▶

- **Bước:** bước 6, chạy tay (VD 03.15, phần đầu); ví dụ tính tay của mạch; câu hỏi của mạch (NT33) trên mặt trang, lời giải ở fragment cuối.
- **Mục đích:** lập bốn khối và chỉ ra vai trò của bậc toàn cục.
- **Việc của sinh viên; bằng chứng:** chọn bậc ghi trong bản ghi của A ở $M_{11}$ trước lượt bấm đầu.
- **Mặt trang (`data-handrun="true"`):**
  - "**Câu hỏi:** trong $M_{11}$, bản ghi A ghi bậc nào: 1, 2 hay 3?"
  - "**Lời giải:** 3, bậc toàn đồ thị; ghi 1: A gửi B gấp ba."
- **Hình:** `lap-khoi-run-0..5.svg` (vòng 2 #66, vòng 3): lớp 0 lưới $2\times2$ rỗng, hàng và cột ghi "V₁ = {A, B}", "V₂ = {C, D}"; lớp 1–4 mỗi lớp tô một khối, ghi trong ô các cạnh và các bản ghi của nó: $M_{11}$: $(\mathrm A,3,[\mathrm B])$, $(\mathrm B,2,[\mathrm A])$; $M_{12}$: $(\mathrm C,1,[\mathrm A])$, $(\mathrm D,2,[\mathrm B])$; $M_{21}$: $(\mathrm A,3,[\mathrm C,\mathrm D])$, $(\mathrm B,2,[\mathrm D])$; $M_{22}$: $(\mathrm D,2,[\mathrm C])$; ở lớp 1–4 ô bậc của mọi bản ghi để trống, viền đậm, ví dụ "(A, □, [B])"; lớp 5, hiện cùng lời giải, phủ số bậc vào mọi ô trống: 3, 2, 1, 2, 3, 2, 2. Hình thay bảng bản ghi (NT30).
- **Fragment:** 0: câu hỏi, lớp 0; 1–4: một khối mỗi lớp hình (ô bậc trống); 5: lời giải, lớp 5 (bậc). Fragment chỉ thêm.
- **Ghi chú diễn giả (hiểu nhầm):** Chọn 1: số đích của A trong khối; chọn 2: số đích của A trong khối $M_{21}$, hay bậc của B. Ghi bậc 1: B nhận ba lần phần đúng, $\tfrac14$ từ A thay $\tfrac1{12}$, nên $z_{\mathrm B}=\tfrac14+\tfrac18$ và $\tfrac45\cdot\tfrac38+\tfrac1{20}=\tfrac7{20}$ thay $\tfrac{13}{60}$. Đoạn $V_1=\{\mathrm A,\mathrm B\}$, $V_2=\{\mathrm C,\mathrm D\}$ ghi trên hình. MMDS Ví dụ 5.8. Nguồn: ghi chú VD 03.15.
- **Quyết định:** tách từ trang chạy tay cũ (#63); vòng 2: lưới hiện dần thay cột Cạnh và dòng $k=2$ (#66, đo ≤ 30); lời giải nêu hậu quả bằng lời, số xuống ghi chú diễn giả (#65); vòng 3: phương án viết bằng số, không nhãn (A), (B), (C) dễ lẫn với trang A, B, C; ô bậc để trống tới lớp 5, hết lộ đáp án (vòng 3, #37). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-19`. **Mục tiêu:** 7.

#### `lec03-s05-04` — Ví dụ: bốn khối của bốn trang, phát cặp và hoàn tất ▶

- **Bước:** bước 6, chạy tay (VD 03.15, phần sau), theo nhãn bước *phát cặp*, *gộp*, *hoàn tất*.
- **Mục đích:** cho thấy mỗi khối gửi gì và Reduce của mỗi trang nhận bao nhiêu cặp.
- **Việc của sinh viên; bằng chứng:** tính cặp $M_{21}$ gửi cho D ($\tfrac1{12}+\tfrac18=\tfrac5{24}$).
- **Mặt trang (`data-handrun="true"`):**
  - "$r=u$, $\delta=0$, $\beta=\tfrac45$, $c=\tfrac1{20}$."
  - bảng `Khối | Gửi sau Combine`:
    - $M_{11}$ | $(\mathrm A,0+\tfrac18)$, $(\mathrm B,0+\tfrac1{12})$
    - $M_{12}$ | $(\mathrm A,\tfrac14)$, $(\mathrm B,\tfrac18)$
    - $M_{21}$ | $(\mathrm C,\tfrac1{12})$, $(\mathrm D,\tfrac1{12}+\tfrac18)$
    - $M_{22}$ | $(\mathrm C,0+\tfrac18)$, $(\mathrm D,0)$
  - "B nhận $[\tfrac1{12},\tfrac18]$: $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$."
  - "8 cặp $=k\cdot n$, nhiều nhất; ít nhất $n$ khi mọi cạnh trong khối chéo."
- **Hình:** `khoi-bon-trang-run-0..5.svg` (lớp 0: bốn hộp khối rỗng và bốn hộp Reduce A, B, C, D; lớp 1–4: mỗi lớp một khối với thẻ cặp chỉ ghi đích và dấu "+" (giá trị ở bảng, NT30), thẻ "0 + 1/8", "1/12 + 1/8", cặp khởi tạo viền đứt; lớp 5: mỗi hộp Reduce 2 thẻ, nhãn "mỗi trang 2 thẻ", "3/8 → 7/20", "5/24 → 13/60", #63, vòng 2 #67).
- **Fragment:** 0: dữ kiện, lớp 0; 1–4: một hàng mỗi khối (*phát cặp*, *gộp*), cùng lớp hình; 5: dòng B (*hoàn tất*), lớp 5.
- **Ghi chú diễn giả:** cặp khởi tạo $(\mathrm A,0)$, $(\mathrm B,0)$ phát ở $M_{11}$, $(\mathrm C,0)$, $(\mathrm D,0)$ ở $M_{22}$, đã gộp trong cột sau Combine. Mọi trang nhận hai cặp, một từ mỗi khối của hàng; điểm trùng `s04-06`. Gói: `mot_vong_theo_khoi(G, r, Fraction(4,5), [["A","B"],["C","D"]])`. Nguồn: ghi chú VD 03.15.
- **Quyết định:** tách từ trang chạy tay cũ, bù bằng gộp hai trang đánh giá thành `s05-05` (#63, #64); vòng 2: hộp Reduce từ lớp 0, nhãn lớp 5, dòng $k\cdot n$ cặp nêu giới hạn mở cải tiến thứ hai (#67); vòng 3: $\delta=0$ trong dữ kiện; tốt nhất, xấu nhất của số cặp đặt cạnh ví dụ; thẻ hình không lặp số của bảng (vòng 3, #38). **Số đếm:** 26/30. **note-topic-id:** `lec-03-topic-19`. **Mục tiêu:** 7.

#### `lec03-s05-05` — Tính đúng: một vòng theo khối

- **Bước:** bước 8 (đánh giá: tính đúng, chi phí và chọn $k$ cho một tỷ trang, MĐ 03.27; trang "Tính đúng:", trần 50); công thức có nhãn.
- **Mục đích:** nêu vì sao kết quả đúng, đếm bộ nhớ, $I$, $H$ trên bốn trang và một tỷ trang, chọn $k$.
- **Việc của sinh viên; bằng chứng:** với $k=10$, tính $16n/k$ ($1{,}6\cdot10^9$), phần véc-tơ của $I$ ($8kn=8\cdot10^{10}$), cận $H$ ($1{,}2\cdot10^{11}$) (câu tự kiểm tra 2 của mục 5 trong ghi chú; $I=152$ đã có trong bảng, vòng 3).
- **Mặt trang:**
  - "Mỗi cạnh một khối; bậc toàn cục; cặp khởi tạo ở khối chéo: mỗi khóa nhận cặp như MapReduce."
  - $$B_{\text{task}}=\underbrace{16n/k}_{(1)}+\underbrace{B_{\text{buf}}}_{(2)}$$ `.formula-legend` "(1) $r_b$ và tổng · (2) đệm $10^8$"
  - bảng `Đại lượng | Công thức | $k=2$, bốn trang | tỷ trang, $m=10^{10}$`:
    - chọn $k$ | $16n/k+B_{\text{buf}}\le B_{\max}$ | | $B_{\max}=4\cdot10^9$, $k\ge4{,}1$: $k=5$, $B_{\text{task}}=3{,}3\cdot10^9$
    - $S_{\text{blocks}}$ | $8R+4m$, $R$: số bản ghi | 88 | $\le8\cdot10^{10}$
    - $I$ | $S_{\text{blocks}}+8kn$ | 152 | $\le1{,}2\cdot10^{11}$
    - $H$ | $12q$, $n\le q\le\min(kn,n+m)$ | 96 ($q=8=kn$) | $\le6\cdot10^{10}$
  - "**Trực quan.** Bộ nhớ chia $k$; mỗi $r_b$ đọc $k$ lần."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** Câu tính đúng: mỗi khóa nhận đúng các cặp như Thuật toán 03.21, nên Reduce trả $F(r)$. $R$ là số bản ghi khối, mỗi bản ghi 8 byte mã và bậc; bốn trang $R=7$. Mỗi $r_b$ ($8n/k$ byte) đọc bởi $k$ tác vụ, tổng $8kn$. Phép toán: $n+m$ cặp, như một vòng MapReduce. Một tỷ trang, giả sử $B_{\max}=4\cdot10^9$, $B_{\text{buf}}=10^8$ byte: $k\ge1{,}6\cdot10^{10}/(3{,}9\cdot10^9)\approx4{,}10$, chọn $k=5$, 25 tác vụ Map. Mỗi trang nhận tới $k$ tổng bộ phận, một từ mỗi khối của hàng; chúng chỉ gặp nhau ở Reduce, nên $H$ có thể tới gấp $k$ lần $12n$. Khối nặng nhất của bốn trang có 3 cạnh (số cạnh 2, 2, 3, 1). Nguồn: ghi chú MĐ 03.27 và chứng minh, VD 03.15, §5.1 đoạn sau chứng minh.
- **Quyết định:** gộp trang cũ "Một tỷ trang: chọn $k$" vào đây; định nghĩa $R$, cận dưới của $q$, bỏ hàng thời gian Map và các ký hiệu chưa định nghĩa, bỏ biểu đồ tải (#64); vòng 2: câu tính đúng nối với một vòng MapReduce, giả định bộ nhớ vào ô bảng, cận của $R$, $q=kn$ (#68); giữ tiêu đề "Tính đúng:" vì trần 50 của NT-DSFA-16 c gọi tên tiêu đề này và `deck_lint.py` không có biểu thức trần 50 (C2, #69); vòng 3: hàng "chọn $k$" lên đầu, suy ra $k=5$ trước khi dùng; $R$ định nghĩa trong ô; $B_{\text{buf}}=10^8$ ở chú giải; việc của sinh viên không lộ đáp án (vòng 3, #39). **Số đếm:** 49/50 (trang "Tính đúng:", trần 50). **note-topic-id:** `lec-03-topic-19`. **Mục tiêu:** 7.

#### `lec03-s05-06` — Một tác vụ đọc cả hàng khối

- **Bước:** bước 5 của cải tiến 2 (ý tưởng; tiêu đề dạng câu 8 âm tiết).
- **Mục đích:** nêu cách gộp $k$ tổng bộ phận trước Reduce.
- **Việc của sinh viên; bằng chứng:** nêu số cặp mỗi tác vụ phát ($n/k$).
- **Mặt trang:**
  - "Hàng khối (row of blocks) $a$: các khối có đích trong $V_a$."
  - "Tác vụ của hàng $a$ cộng xong $z_a$ tại chỗ: mỗi trang một cặp tới Reduce."
- **Hình:** `hang-khoi-slide.svg`, hai nửa (#65): trái "$k^2$ khối": A nhận 2 mũi tên từ hai tác vụ, thẻ "từ M₁₁", "từ M₁₂"; phải "hàng khối": hộp bộ nhớ "z₁: giữ suốt", "r_b: đổi lần lượt", nhãn "bộ nhớ vẫn 16n/k", một mũi tên tới A, thẻ "đã cộng" (vòng 3).
- **Ghi chú diễn giả:** tác vụ của hàng $a$ giữ $z_a$ suốt tác vụ, đọc lần lượt $r_1,M_{a1}$, …, $r_k,M_{ak}$; các khối cùng hàng có chung đích $V_a$ nên tổng xong ngay trong tác vụ, không cần Combine. Đổi lại: $k$ tác vụ thay $k^2$. Cùng cách chia dùng được trên một máy có đĩa: với mỗi hàng khối, giữ $z_a$, đọc các khối và các đoạn $r_b$ từ đĩa (NX 03.30). Nguồn: ghi chú §5.2, NX 03.30; Leskovec và cộng sự 2020, §5.2.4, tr. 193–194.
- **Quyết định:** thêm; câu lý do thay "Đổi lại", ý bộ nhớ vào nhãn hình (#65). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s05-07` — Thuật toán: một vòng theo hàng khối

- **Bước:** bước 6 (listing của cải tiến 2; TL 03.28).
- **Mục đích:** viết đủ bước, nhãn trùng TL 03.21; viền các dòng khác `s05-02`.
- **Việc của sinh viên; bằng chứng:** chỉ dòng làm Combine thừa (dòng 7).
- **Mặt trang:**
  - "**Đầu vào:** như một vòng theo khối. **Giả thiết:** tác vụ giữ $z_a$, một $r_b$."
  - một cột; dòng 3, 7, 8, 9 viền đậm, nhãn bên viền "mỗi hàng khối", "cộng tại chỗ", "hoàn tất trong Map", "Reduce chỉ ghép" (#66):
    ```
    MỘT-VÒNG-THEO-HÀNG-KHỐI(các khối, r, β)
    1 δ ← TỔNG-NÚT-CỤT(L, r)  ▷ tổng nút cụt
    2 c ← ((1 − β) + βδ)/n
    3 mỗi hàng khối a, một tác vụ Map:
    4   zᵢ ← 0, mọi i ∈ V<sub>a</sub>
    5   với b = 1, …, k: đọc r<sub>b</sub> (thay r<sub>b−1</sub>)
    6     mỗi bản ghi (j, dⱼ, đích) của M<sub>ab</sub>,
    7       mỗi đích i: zᵢ ← zᵢ + rⱼ/dⱼ  ▷ gộp
    8   phát (i, β zᵢ + c), mọi i ∈ V<sub>a</sub>  ▷ hoàn tất
    9 Reduce ghép các cặp thành véc-tơ mới
    ```
- **Hình:** không (listing).
- **Ghi chú diễn giả:** mỗi vòng $3n+m$ phép toán: $n$ tổng nút cụt, $n+m$ đặt 0 và gộp, $n$ hoàn tất. Chữ ký giữ như ghi chú và gói; "như một vòng theo khối" gồm cả $L$ cho bước tổng nút cụt. Hàm `mot_vong_theo_hang_khoi` của gói. Nguồn: ghi chú TL 03.28.
- **Quyết định:** thêm; viền và nhãn, "thay $r_{b-1}$"; không thêm $L$ vào chữ ký (#66); vòng 2: nhãn *gộp* ở dòng 7, nơi cộng (#70); ngoại lệ: không tách MAP-HÀNG-KHỐI, vì TL 03.28 của ghi chú và gói mã viết một thủ tục (mục 12). **Số đếm:** 28/40 (chữ ngoài `<pre>`). **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s05-08` — Ví dụ: hàng khối trên bốn trang ▶

- **Bước:** bước 6, chạy tay (VD 03.16), cùng bốn khối của `s05-03`.
- **Mục đích:** chạy tác vụ hàng khối 1, thấy tác vụ 2, so byte và khối lượng việc.
- **Việc của sinh viên; bằng chứng:** tính $z_{\mathrm A}$ sau khi đọc $M_{12}$.
- **Mặt trang (`data-handrun="true"`):**
  - "Tác vụ hàng khối 1, đích A, B."
  - bảng `Đọc | $z_{\mathrm A}$ | $z_{\mathrm B}$`:
    - $r_1$, $M_{11}$ | $\tfrac18$ | $\tfrac1{12}$
    - $r_2$, $M_{12}$ | $\tfrac18+\tfrac14=\tfrac38$ | $\tfrac1{12}+\tfrac18=\tfrac5{24}$
  - "*Hoàn tất:* phát $(\mathrm A,\tfrac7{20})$, $(\mathrm B,\tfrac{13}{60})$."
  - "$H=4\cdot12=48$ byte (so với 96); hàng khối nặng nhất 4 cạnh, khối nặng nhất 3."
- **Hình:** `hang-khoi-run-0..4.svg` (#67): hộp bộ nhớ hai ngăn; lớp 1 ngăn $r$ chứa $r_1=(\tfrac14,\tfrac14)$, ngăn $z$ "1/8, 1/12" (nhãn cột "z₁ sau M₁₁"); lớp 2 $r_2=(\tfrac14,\tfrac14)$ nhãn "thay r₁", $z$ "3/8, 5/24" (nhãn "sau M₁₁+M₁₂"); lớp 3 hai thẻ $(\mathrm A,\tfrac7{20})$, $(\mathrm B,\tfrac{13}{60})$; lớp 4 tác vụ 2 mờ phát $(\mathrm C,\tfrac{13}{60})$, $(\mathrm D,\tfrac{13}{60})$, nhãn "4 cặp".
- **Fragment:** 0: dữ kiện, lớp 0; 1–2: một hàng mỗi lần đọc (*gộp*), cùng lớp; 3: hoàn tất, lớp 3; 4: tác vụ 2, lớp 4; 5: dòng byte và khối lượng việc (vòng 2 #71).
- **Ghi chú diễn giả:** $I=88+2\cdot32=152$ byte, không đổi. Điểm của A, B trùng `s05-04` và `s04-06`. Hàng khối 1 gồm $M_{11}$, $M_{12}$ (2 + 2 cạnh), hàng khối 2 gồm $M_{21}$, $M_{22}$ (3 + 1); tác vụ nặng nhất có 4 cạnh, so với 3 khi mỗi khối một tác vụ. Nguồn: ghi chú VD 03.16.
- **Quyết định:** thêm; bộ lớp có tác vụ 2, thời gian Map nói bằng số cạnh (#67); vòng 2: ngăn $r$ ghi giá trị, so tác vụ nặng nhất hai cách, tác vụ 2 ở fragment riêng (#71). **Số đếm:** 29/30. **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s05-09` — Tính đúng: một vòng theo hàng khối

- **Bước:** bước 8 (đánh giá, MĐ 03.29; trần 50).
- **Mục đích:** nêu bất biến, tính đúng và các đại lượng chi phí.
- **Việc của sinh viên; bằng chứng:** tính $H$ cho một tỷ trang.
- **Mặt trang:**
  - "**Bất biến:** đọc xong $r_1,\ldots,r_b$: $z_i$ bằng phần điểm từ $V_1\cup\dots\cup V_b$; đọc $M_{ab}$ thêm đúng phần từ $V_b$, mỗi cạnh một lần."
  - "Hết hàng ($b=k$): $z_i=(M_0r)_i$; hoàn tất phát $F(r)_i$."
  - bảng `Đại lượng | Hàng khối`:
    - tác vụ Map | $k$
    - $B_{\text{task}}$, $I$ | như $k^2$ khối
    - $H$ | $12n$
    - phép toán | $\underbrace{n}_{1}+\underbrace{n}_{4}+\underbrace{m}_{7}+\underbrace{n}_{8}=3n+m$
    - thời gian Map | hàng khối nặng nhất (tổng cạnh)
- **Hình:** không.
- **Ghi chú diễn giả:** khởi tạo: $z_i=0$; duy trì: đọc $M_{ab}$ cộng đúng phần từ $V_b$; kết thúc khi $b=k$. Phép toán theo dòng của listing: dòng 1 tổng nút cụt $n$; dòng 4 đặt 0 $n$; dòng 7 mỗi cạnh một phép cộng, $m$; dòng 8 hoàn tất $n$; tổng $3n+m$. Mỗi tác vụ đọc $k$ đoạn $8n/k$ byte, tổng $8kn$, cộng mọi khối một lần. Ít tác vụ hơn thì ít song song hơn, tác vụ nặng nhất nặng hơn: thời gian Map ít nhất bằng tổng cạnh của hàng nặng nhất. Một tỷ trang, $k=5$: 5 tác vụ, $3{,}3\cdot10^9$ byte mỗi tác vụ, $H=1{,}2\cdot10^{10}$ byte. Nguồn: ghi chú MĐ 03.29 và chứng minh.
- **Quyết định:** thêm; dòng Bất biến, hàng phép toán, thời gian Map bằng lời, bỏ dòng một tỷ trang (trùng `s05-10`) (#68); vòng 2: hàng thời gian Map sửa theo MĐ 03.29(d) (#4); Bất biến có cách giữ (#72); vòng 3: nguồn của $3n+m$ là số dòng listing `s05-07` dưới ngoặc, không tốn số đếm (vòng 3, #41). **Số đếm:** 50/50 (trang "Tính đúng:", trần 50). **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s05-10` — So sánh ba cách tính một vòng

- **Bước:** bước 8, so sánh; trả lời câu hỏi của mạch; màu `\tD` cho $H$ (hình là biểu diễn thứ hai).
- **Mục đích:** đặt ba cách cạnh nhau trên cùng các đại lượng và trên một tỷ trang.
- **Việc của sinh viên; bằng chứng:** chọn cách cho một tỷ trang và nêu cái giá.
- **Mặt trang:**
  - bảng `Đại lượng | MapReduce, có Combine | $k^2$ khối | hàng khối`:
    - tác vụ Map | $P_{\text{Map}}$ | $k^2$ | $k$
    - $B_{\text{task}}$ | $16n+B_{\text{buf}}$ | $16n/k+B_{\text{buf}}$ | $16n/k+B_{\text{buf}}$
    - $I$ | $S_{\text{adj}}+8nP_{\text{Map}}$ | $S_{\text{blocks}}+8kn$ | $S_{\text{blocks}}+8kn$
    - $\tD{H}$ | $12q\le12(n+m)$ | $12n\le\tD{H}\le12kn$ | $12n$
    - phép toán | $O(n+m)$ | $O(n+m)$ | $O(n+m)$
    - tác vụ nặng nhất | phần $L$ nặng nhất | khối nặng nhất | hàng khối nặng nhất
    - bốn trang: $I$; $\tD{H}$ | 112; 96 | 152; 96 | 152; 48
    - một tỷ trang | $16n+B_{\text{buf}}>B_{\max}$ | $\tD{H}\le6\cdot10^{10}$, 25 tác vụ | $\tD{H}=1{,}2\cdot10^{10}$, 5 tác vụ
  - "**Kết luận:** chia theo hàng khối, $k=5$: $3{,}3\cdot10^9$ byte mỗi tác vụ, $\tD H=12n$; đổi lại ít song song hơn."
- **Hình:** `h-ba-cach-slide.svg` (thang log: thanh "MapReduce, có Combine ≤" $1{,}32\cdot10^{11}$ gạch chéo, nhãn "không vừa bộ nhớ", "$k^2$ khối ≤" $6\cdot10^{10}$, "hàng khối" $1{,}2\cdot10^{10}$; thanh cận trên vẽ nét đứt với "≤", #69, vòng 2 #73).
- **Ghi chú diễn giả:** $H_{k^2}=12q\ge12n=H_{\text{hàng}}$, nên hàng khối không truyền nhiều hơn $k^2$ khối trên mọi đồ thị. $I$ của hai cách chia khối lớn hơn $I$ của MapReduce vì $S_{\text{blocks}}$ ghi bậc lại trong mỗi khối và mỗi $r_b$ đọc $k$ lần. Không Combine, một tỷ trang: $1{,}32\cdot10^{11}$ byte. Đây là câu trả lời câu hỏi của mạch: chọn hàng khối với $k=5$. Nguồn: ghi chú §5.2 đoạn cuối, Tình huống 03.1.
- **Quyết định:** thêm; nhãn thống nhất, "≤" cho cận trên, cột $I$ và cột một tỷ trang, bỏ dòng câu hỏi đầu trang (#69); vòng 2: bảng chuyển vị, thêm hàng phép toán, tác vụ nặng nhất, bốn trang, một tỷ trang (#74); hình bỏ thanh không Combine (#73); Kết luận mở bằng cách chia (#61); vòng 3: ô MapReduce nêu tiêu chí $16n+B_{\text{buf}}>B_{\max}$ (chữ "không vừa bộ nhớ" đã là nhãn hình); Kết luận nêu cả cái được ($\tD H=12n$) (vòng 3, #42). **Số đếm:** 55/60 (tiêu đề "So sánh", trần 60). **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s05-11` — Bài tập: biểu diễn khối của biến thể C cụt

- **Bước:** bước 10 (bài tập; chỉ đề).
- **Mặt trang:** "**Câu hỏi (Bài tập 03.3):** biến thể C cụt: $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm D\to\mathrm B,\mathrm C$; C không có liên kết ra. Với $k=2$, $V_1=\{\mathrm A,\mathrm B\}$, $V_2=\{\mathrm C,\mathrm D\}$, lập biểu diễn bốn khối $M_{11}$, $M_{12}$, $M_{21}$, $M_{22}$." "**Gợi ý:** C không có bản ghi trong khối nào; bậc ghi là bậc toàn đồ thị."
- **Hình:** không.
- **Ghi chú diễn giả:** MMDS Bài 5.2.3, §5.2.6, tr. 195. Lời giải ở ghi chú: $M_{11}$: $(\mathrm A,3,[\mathrm B])$, $(\mathrm B,2,[\mathrm A])$; $M_{12}$: $(\mathrm D,2,[\mathrm B])$; $M_{21}$: $(\mathrm A,3,[\mathrm C,\mathrm D])$, $(\mathrm B,2,[\mathrm D])$; $M_{22}$: $(\mathrm D,2,[\mathrm C])$. Nhầm lẫn dễ gặp: ghi bậc trong khối thay bậc toàn đồ thị; tạo bản ghi rỗng cho C. Bài 03.4 ở bảng bài tập về nhà. Nguồn: ghi chú Bài tập 03.3.
- **Quyết định:** thêm; cạnh viết trong KaTeX (#4). **Số đếm:** 48/60 (đề chép từ sách, trần 60). **note-topic-id:** `lec-03-topic-19`. **Mục tiêu:** 7.

### Mạch 6 — Tổng kết (`#/6`, 8 trang, 8 phút)

NT15 và mẫu mạch kết luận của học phần: hai bảng tổng kết xếp theo bài toán (`s06-01` bài toán xếp hạng, `s06-02` bài toán tính một vòng; mỗi trang một bảng kết quả và một bảng thuật toán theo P4), vấn đề trung tâm có hình (`s06-03`), bài tập tổng hợp có lời giải (`s06-04`, `s06-05`), câu hỏi tự kiểm tra (`s06-06`), tài liệu tham khảo (`s06-07`). Không khái niệm mới. Fragment ở `s06-03` (ba lớp hình), `s06-05`, `s06-06` (NT-DSFA-16 c).

#### `lec03-s06-00` — Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6."; `h2` "Tổng kết"; `p.strand-lead` "PageRank là véc-tơ điểm duy nhất mà một vòng giữ nguyên; tính một tỷ trang bằng hàng khối, 118 vòng." (25 âm tiết khi đọc; vòng 3: bỏ chữ "điểm" hai nghĩa); `p.strand-keys` "điểm cố định · số vòng · hàng khối · byte vào Reduce".
- **Ghi chú diễn giả (khoảng 50 âm tiết):** mạch 2–3 trả lời phần chấm điểm, mạch 4–5 phần tính; mạch này đặt hai phần cạnh nhau với số của một tỷ trang.
- **Quyết định:** thêm; lead nói cả hai phần (#77); vòng 3: lead dùng một nghĩa của "điểm" (vòng 3, #1). **Số đếm:** 0. **note-topic-id:** `lec-03-topic-23`. **Mục tiêu:** —.

#### `lec03-s06-01` — Bảng tổng kết

- **Mặt trang:** hai bảng của bài toán xếp hạng (NT15, P4):
  - bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`:
    - bất biến: tổng 1 | mọi $d_j>0$ | $\sum_i(M_0r)_i=\sum_jr_j$
    - PageRank: sai số $\le2\beta^t$ | $0<\beta<1$ | $F(r)=\beta\bar Mr+(1-\beta)u$
    - dừng theo $\tau$ | $\tau\le(1-\beta)\varepsilon/\beta$ | $\lVert r^{t+1}-r^*\rVert_1\le\tfrac{\beta}{1-\beta}\Delta_t$
  - bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`:
    - phép lặp lũy thừa (cộng $r_j/d_j$) | $G$, $\tau$, $K$ | rò (cụt), hút (bẫy), dao động (chu kỳ) | $2n+m$
    - bù nút cụt (chia đều $\delta$) | $G$, $\tau$, $K$ | tổng 1; bẫy, chu kỳ hỏng | $4n+m$
    - PageRank ($1-\beta$: nhảy) | $G$, $\beta$, $\tau$, $K$ | duy nhất; bẫy C giữ 64% | $4n+m$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** mỗi giả thiết có một phi ví dụ khi bỏ: tổng $3/4$ trên C cụt; $\beta=1$ trên đồ thị đường, khoảng cách giữ $2/3$. Bẫy C giữ $95/148\approx64\%$: lý do của PageRank theo chủ đề ở Bài 04. Ngưỡng ở hàng "dừng theo $\tau$" cho sai số $\le\varepsilon$. Cột chi phí đếm phép toán mỗi vòng. Ô Bảo đảm của phép lặp nêu biểu hiện cùng nguyên nhân: nút cụt làm rò điểm, bẫy hút điểm, chu kỳ làm dãy dao động. Bù nút cụt là PageRank với $\beta=1$. Nguồn: ghi chú Tóm tắt chương, TL 03.6, 03.12.
- **Quyết định:** thêm; tên trang khớp `cap60`, xếp theo bài toán, thêm hàng bù nút cụt, cột ba bằng công thức (#2, #71); vòng 2: ý tưởng ≤ 4 từ trong ô Thuật toán, ô Bảo đảm của PageRank "duy nhất; bẫy C giữ 64%" (#76); vòng 3: ý tưởng cho hàng phép lặp và hàng bù; "rò, hút, dao động"; "bất biến", "dừng theo $\tau$" (vòng 3, #2). **Số đếm:** 59/60 (bảng tổng kết, trần 60). **note-topic-id:** `lec-03-topic-23`. **Mục tiêu:** 1–5.

#### `lec03-s06-02` — Bảng tổng kết (tiếp)

- **Mặt trang:** hai bảng của bài toán tính một vòng:
  - "**Mô hình:** byte; giả sử $B_{\max}=4\cdot10^9$."
  - bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`:
    - một vòng trả $F(r)$ | cặp khởi tạo; $\delta$ tính trước; bậc toàn cục | $F(r)_i=\beta\underbrace{\textstyle\sum_{j\to i}r_j/d_j}_{z_i}+c$, $c=\tfrac{(1-\beta)+\beta\delta}{n}$
  - bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`:
    - MapReduce: giữ cả $r$ | $L$, $r$, $\beta$ | $n$ cặp $(i,F(r)_i)$ | $16n+B_{\text{buf}}>B_{\max}$; $H\le12(n+m)$
    - $k^2$ khối: giữ một khối | $M_{ab}$, $r_b$ | $n$ cặp $(i,F(r)_i)$ | $16n/k+B_{\text{buf}}$; $12n\le H\le12kn$; đọc $r$ $k$ lần
    - hàng khối: cộng xong một hàng | $M_{a1},\ldots,M_{ak}$, $r_1,\ldots,r_k$ | $n$ cặp $(i,F(r)_i)$ | $16n/k+B_{\text{buf}}$; $H=12n$; đọc $r$ $k$ lần; chỉ $k$ tác vụ
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** mỗi giả thiết có phi ví dụ: bỏ cặp khởi tạo thì trang không có liên kết vào nhận 0; Combine áp $\phi$ cho A $2/5$; ghi bậc trong khối cho B $7/20$. Map phát $(i,r_j/d_j)$ tại nguồn, Reduce cộng thành $z_i$ tại đích rồi áp $\beta z_i+c$; $\delta$ cần mọi bản ghi bậc 0, nên tính ở lượt trước Map. Ô "$16n+B_{\text{buf}}>B_{\max}$" là lý do bỏ MapReduce một khối. $k^2$ khối có cùng bộ nhớ với hàng khối nhưng $H$ tới $12kn$; cái giá của hàng khối ở cột Chi phí: chỉ $k$ tác vụ, ít song song hơn. Nguồn: ghi chú Tóm tắt chương, TL 03.21, 03.26, 03.28.
- **Quyết định:** thêm; tên trang khớp `cap60`, thêm hàng $k^2$ khối (#2, #71); vòng 2: giữ bốn cột P4; "một tác vụ làm gì" trong ô Thuật toán, "đổi lại" thay hai ô "như trên", $B_{\max}$ ở dòng Mô hình, $\beta z+c$ thay $\phi$ (#75); vòng 3: cột Đầu vào ghi bằng ký hiệu, bỏ hai ô "như trên"; cái giá ("đọc $r$ $k$ lần", "chỉ $k$ tác vụ") sang cột Chi phí; $z_i$, $c$ có nghĩa trong công thức; "$\delta$ tính trước" ở cột giả thiết; $16n+B_{\text{buf}}>B_{\max}$ nói lý do bỏ MapReduce (vòng 3, #3). **Số đếm:** 60/60 (bảng tổng kết, trần 60). **note-topic-id:** `lec-03-topic-23`. **Mục tiêu:** 6, 7.

#### `lec03-s06-03` — Vấn đề trung tâm

- **Mặt trang:** chỉ câu hỏi; ba câu trả lời có điều kiện do ba lớp hình mang (#77):
  - "**Câu hỏi:** chấm điểm một tỷ trang chỉ từ liên kết thế nào, và tính thế nào khi một máy không giữ nổi đồ thị?"
- **Hình:** `mot-ty-trang-run-0..2.svg`, ba lớp, mỗi lớp một tiêu đề ≤ 5 âm tiết (#77, #9): lớp 0 "chấm: duy nhất": đồ thị bốn trang, nhãn góc "β = 4/5", "÷ 3" trên ba cạnh ra của A, PageRank $\tfrac9{28}$, $\tfrac{19}{84}$ kèm thanh điểm dưới mỗi số, nhãn chung "tỷ lệ thời gian", nhánh "1 − β: nhảy", nhãn "khi 0 < β < 1"; lớp 1 "số vòng: 118": đường $2\cdot0{,}85^t$ nhãn "β = 0,85", tại $t=0$ nhãn "≤ 2: xa nhất", cắt vạch $10^{-8}$ ở "118" kèm nhãn "mọi đồ thị", một chấm sớm hơn nhãn "Δ ≤ τ: dừng"; lớp 2 "tính: hàng khối": trục byte tuyến tính từ 0 tới $2\cdot10^{10}$, vạch $B_{\max}$ "giả sử"; dưới lưới $5\times5$ "cả ma trận" thanh MapReduce $1{,}6\cdot10^{10}$ viền đứt vượt vạch; lưới "một ô"; dưới lưới "một hàng" (phần một tác vụ giữ tô đậm) năm thanh tác vụ $3{,}3\cdot10^9$ dưới vạch, nhãn "k ≥ 4,1 nên 5"; nhãn "H = 1,2·10¹⁰" rồi "× 118: 1,4·10¹²" (vòng 3).
- **Fragment:** 0: câu hỏi, lớp 0; 1: lớp 1; 2: lớp 2 (Tổng kết, NT-DSFA-16 c).
- **Ghi chú diễn giả:** $n=10^9$, $m=10^{10}$, giả sử $B_{\max}=4\cdot10^9$: theo hàng khối, $k=5$, mỗi tác vụ $3{,}3\cdot10^9$ byte, $H=1{,}2\cdot10^{10}$ byte mỗi vòng; $118\cdot1{,}2\cdot10^{10}\approx1{,}4\cdot10^{12}$ byte là $H$ cộng qua 118 vòng, không tính $I$. Ba lớp hình trả lời ba vế: PageRank $r^*=F(r^*)$ duy nhất khi $0<\beta<1$; $\beta=0{,}85$, sai số $10^{-8}$: 118 vòng theo cận $2\beta^t$; theo hàng khối, $k=5$. Danh sách liên kết ra $4{,}4\cdot10^{10}$ byte so với ma trận đặc $8\cdot10^{18}$. Ngưỡng $\tau\approx1{,}76\cdot10^{-9}$ có thể cho dừng sớm hơn 118 vòng. Giới hạn: thời gian mỗi vòng phụ thuộc hàng khối nặng nhất và băng thông mạng, mô hình không cho. Bẫy vẫn giữ nhiều điểm: bẫy C giữ $95/148$. Nguồn: ghi chú Tình huống 03.1, 03.2.
- **Quyết định:** thêm; trần 40 (tiêu đề không thuộc `cap60`), có hình nên trần 30; số do hình mang rút khỏi chữ (#2, #72); vòng 2: câu hỏi đủ hai vế theo câu hỏi trung tâm của ghi chú, ba dòng trả lời thành ba lớp hình (#77, #9); vòng 3: nhãn $\beta$ ở hai lớp, "tỷ lệ thời gian", "mọi đồ thị", thanh MapReduce vượt vạch, trục tuyến tính; mọi nhãn ≤ 5 âm tiết (vòng 3, #4). **Số đếm:** 25/30. **note-topic-id:** `lec-03-topic-22`. **Mục tiêu:** 5, 7.

#### `lec03-s06-04` — Bài tập: byte theo số đoạn

- **Bước:** bài tập tổng hợp (Bài tập 03.12(b)).
- **Mặt trang:** "**Câu hỏi (Bài tập 03.12(b)):** đồ thị bốn trang. Với $k=1,2,4$, lập bảng $R$, $S_{\text{blocks}}$, $I$, bộ nhớ một tác vụ không kể bộ đệm, và $H$ cho $k^2$ khối và cho hàng khối. So với các mệnh đề về hai cách." "**Gợi ý:** $16n/k=64/k$; $I=S_{\text{blocks}}+32k$; $H\le12\min(4k,12)$." "**Nhắc lại:** $R$ là số bản ghi khối, $S_{\text{blocks}}=8R+4m$."
- **Hình:** không.
- **Ghi chú diễn giả:** đề gốc chạy `python3 mot_vong_mapreduce.py k`; trên lớp tính tay. $k=2$ là bốn khối của `s05-03`, `s05-04`; với $k=4$ mỗi trang một đoạn. MMDS Bài 5.2.3 mở rộng, Ví dụ 5.8. Nguồn: `exercises.md` Bài tập 03.12(b).
- **Quyết định:** thêm; nhiệm vụ và gợi ý giữ như `exercises.md` (#74); vòng 3: dòng "Nhắc lại:" ngoài đề định nghĩa $R$; đề và gợi ý giữ (vòng 3, #5). **Số đếm:** 56/60 (đề bài tập, trần 60). **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s06-05` — Bài tập: byte theo số đoạn, lời giải

- **Mặt trang:**
  - "**Lời giải:**"
  - bảng `$k$ | $R$ | $S_{\text{blocks}}$ | $I$ | bộ nhớ | $H$, $k^2$ khối | $H$, hàng khối`:
    - 1 | 4 | 64 | 96 | 64 | 48 | 48
    - 2 | 7 | 88 | 152 | 32 | 96 | 48
    - 4 | 8 | 96 | 224 | 16 | 144 | 48
  - "**Kết luận:** tăng $k$: hai cách cùng bộ nhớ và $I$; $H$ hàng khối giữ $12n$, $k^2$ khối tăng tới $12(n+m)$."
- **Hình:** `luoi-k-1-2-4-slide.svg` (ba lưới bốn trang chia $k=1,2,4$, ô có cạnh tô; trong mỗi khối, các chấm cùng cột (cùng nguồn) gom bằng một ngoặc mảnh: mỗi ngoặc một bản ghi, đếm được $R=4,7,8$; bên phải mỗi hàng khối, mỗi trang đích nhận một cặp từ khối đó có một thẻ nhỏ, đếm được $q=4,8,12$; riêng $k=4$ nhãn "khối chéo: cặp (i, 0)"; dưới mỗi lưới "R = 4", "R = 7", "R = 8" và "q = 4", "q = 8", "q = 12 = n + m"; lưới $k$ hiện cùng hàng $k$ của bảng, #78, vòng 3).
- **Fragment:** từng hàng $k$ cùng lưới của nó, rồi dòng Kết luận (Tổng kết, #75, #78).
- **Ghi chú diễn giả:** kiểm $S_{\text{blocks}}=8R+4m$: $32+32$, $56+32$, $64+32$; $S_{\text{blocks}}$ tăng theo $R$. $I=S_{\text{blocks}}+8kn$ tăng 56 rồi 72: $24+32$ và $8+64$. $H$ của $k^2$ khối tăng tới 144; với $k=4$ khối chéo không có cạnh, Combine không gộp được, $H=12(n+m)=144$. Nhầm lẫn dễ gặp: tính $I$ với $8n$ cố định, quên mỗi đoạn $r_b$ đọc $k$ lần. Nguồn: `exercises.md` lời giải 03.12(b).
- **Quyết định:** thêm; sửa câu sai "$I$ thêm $8n=32$ byte mỗi đơn vị $k$" ($I$ tăng 56 rồi 72, kiểm bằng `chk-tl-1.py`), fragment từng hàng; không thêm hình (#75); vòng 2: thêm hình lưới $k=1,2,4$, dòng Kết luận mới (#78); vòng 3: ngoặc bản ghi và thẻ cặp trên hình cho đếm $R$, $q$; Kết luận nêu bài học thay vì chép số (vòng 3, #6). **Số đếm:** 28/30. **note-topic-id:** `lec-03-topic-20`. **Mục tiêu:** 7.

#### `lec03-s06-06` — Câu hỏi tự kiểm tra

- **Mặt trang:** "**Câu hỏi:** trả lời và nêu kết quả đã dùng." ba câu:
  1. "C cụt, $\beta=\tfrac45$, bỏ phần bù: tổng điểm $F(u)$?"
  2. "Bẫy C, không dịch chuyển: lâu dài C có bao nhiêu điểm?"
  3. "$\beta=0{,}9$, sai số $10^{-6}$: số vòng theo cận $2\beta^t$?"
- **Fragment:** từng câu.
- **Ghi chú diễn giả (lời giải):** (1) $r^1=(3/20,13/60,13/60,13/60)$, tổng $4/5=1-\beta\delta$; MĐ 03.13. (2) Tiến về 1: C chỉ trỏ vào chính nó, mọi trang khác có đường tới C, nên mỗi vòng một phần điểm chảy vào C và không ra; ba vòng đầu C có $\tfrac{11}{24}$, $\tfrac{29}{48}$, $\tfrac{205}{288}$; MĐ 03.4, Ví dụ 03.7. (3) $2\cdot0{,}9^t\le10^{-6}$ khi $t\ge138$; ĐL 03.15; với hàng khối, $k=5$, tổng $H\approx138\cdot1{,}2\cdot10^{10}\approx1{,}66\cdot10^{12}$ byte. Nguồn: ghi chú câu hỏi tự kiểm tra §3, §4, câu hỏi ôn số 2.
- **Quyết định:** thêm; câu 3 rút gọn, trần 40 (#2, #76); vòng 2: câu 2 ôn bẫy liên kết thay câu cặp khởi tạo (đã ở cột giả thiết của bảng tổng kết) (#80). **Số đếm:** 40/40. **note-topic-id:** `lec-03-topic-23`. **Mục tiêu:** 3, 4, 5.

#### `lec03-s06-07` — Tài liệu tham khảo

- **Mặt trang:**
  - "Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, Chương 5 (mmds.org); Blum, Hopcroft, Kannan, *Foundations of Data Science*, Chương 4; NetworkX, Neo4j, Spark GraphX, Google Search Central."
  - "Ghi chú bài giảng · Bài tập" (hai liên kết: `material-viewer.html?doc=materials/lec-03/lecture-note.md&deck=…` và `…/exercises.md`)
  - bảng `Mục | Trên lớp | Về nhà`:
    - 2 | 03.1, 03.7 | 03.10(a)
    - 3 | 03.2, 03.9(a)–(c) | 03.9(e), 03.11
    - 4 | 03.6, 03.8 | 03.9(d)
    - 5 | 03.3, 03.12(b) | 03.4, 03.12(a)
    - đọc thêm | | 03.5, 03.10(b)
  - "Bài 04: PageRank theo chủ đề, đổi phân phối dịch chuyển đều."
- **Hình:** không.
- **Ghi chú diễn giả:** bài trên lớp: 03.1, 03.2, 03.3, câu hỏi tự kiểm tra 2 của mục 4, 03.12(b), 03.6, 03.7, 03.8, 03.9(a)–(c). 03.11 là bài thực hành với gói mã. Bài 04 dùng $F$ và bước dịch chuyển cho PageRank theo chủ đề (`sources/source.md`). Nguồn: ghi chú Hướng dẫn đọc thêm và tài liệu tham khảo; `exercises.md`.
- **Quyết định:** thêm; tên trang khớp `cap60`, bảng đủ 03.1–03.12 theo mục, liên kết ghi chú và bài tập, Google Search Central (#2, #78); vòng 2: dòng Bài 04 nêu phân phối dịch chuyển (#82); cột Mục ghi số mục cho vừa trần. **Số đếm:** 58/60 (tài liệu tham khảo, trần 60). **note-topic-id:** `lec-03-topic-23`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 11 trang, 60 phút)

Bốn bài của `exercises.md`, mỗi bài "Câu hỏi (Bài tập 03.k):" rồi "Lời giải:" ở trang kế cùng tiêu đề (NT-DSFA-10, BT-DSFA). Đề dịch và cắt, không đổi dữ kiện hay nhiệm vụ; số bài, mục, trang của sách ghi ở ghi chú diễn giả. Trần 60 cho trang đề chép từ sách; trang lời giải trần 40.

#### `lec03-s07-00` — Bài tập trên lớp (trang tiêu đề mạch, điểm vào mạch 7)

- **Mặt trang:** "7."; `h2` "Bài tập trên lớp"; `p.strand-lead` "Luyện lập ma trận, chạy phép lặp và tính dung lượng trên hai đồ thị của sách." (16 âm tiết); `p.strand-keys` "danh sách liên kết ra · phép lặp lũy thừa · PageRank · ngưỡng lưu thưa".
- **Ghi chú diễn giả:** thứ tự: 03.6, 03.7, 03.8, 03.9(a)–(c); 03.9(d)(e) tự làm. Hai đồ thị: MMDS Hình 5.4 (năm trang, một nút cụt) và Hình 5.7 (ba trang, hai khuyên).
- **Quyết định:** thêm; thời gian (chỉ ở storyboard, NT27): 03.6 10 phút, 03.7 18, 03.8 10, 03.9 20. **Số đếm:** 0. **note-topic-id:** —. **Mục tiêu:** 1, 2, 4, 7.

#### `lec03-s07-01` — Bài tập: danh sách liên kết ra của hai đồ thị

- **Mặt trang:** "**Câu hỏi (Bài tập 03.6):** lập danh sách liên kết ra (nguồn, bậc ra, đích) và tính $S_{\text{dense}}$, $S_{\text{adj}}$ cho hai đồ thị." Hai hình cạnh nhau, nhãn "(a)", "(b)".
- **Hình:** `ex-fig-54.svg`, `ex-fig-57.svg` (thay danh sách cạnh bằng chữ).
- **Ghi chú diễn giả:** MMDS Bài 5.2.2, §5.2.6, tr. 195; hình 5.4 (tr. 184) và 5.7 (tr. 188). Cạnh: (a) $\mathrm A\to\mathrm B,\mathrm C,\mathrm D$; $\mathrm B\to\mathrm A,\mathrm D$; $\mathrm C\to\mathrm E$; $\mathrm D\to\mathrm B,\mathrm C$; E không có liên kết ra. (b) $\mathrm a\to\mathrm a,\mathrm b,\mathrm c$; $\mathrm b\to\mathrm a,\mathrm c$; $\mathrm c\to\mathrm b,\mathrm c$. Gợi ý khi sinh viên kẹt: nút cụt vẫn có bản ghi bậc 0; khuyên tính vào bậc.
- **Quyết định:** thêm. **Số đếm:** 25/60 (đề bài tập có hình: trần 60 của tiêu đề, mục 11). **note-topic-id:** `lec-03-topic-14`. **Mục tiêu:** 7.

#### `lec03-s07-02` — Bài tập: danh sách liên kết ra của hai đồ thị, lời giải

- **Mặt trang:** "**Lời giải:**" hai bảng cạnh nhau `Nguồn | Bậc ra | Đích`: (a) A 3 B, C, D; B 2 A, D; C 1 E; D 2 B, C; E 0 (rỗng) — (b) a 3 a, b, c; b 2 a, c; c 2 b, c; dòng "(a) $n=5$, $m=8$: $S_{\text{dense}}=200$, $S_{\text{adj}}=52$ byte. (b) $n=3$, $m=7$: $72$ và $40$ byte."
- **Ghi chú diễn giả:** kiểm: tổng bậc ra 8 và 7 bằng số cạnh; mỗi bản ghi $4+4d_j$ byte: $16+12+8+12+4=52$. Bản ghi $(\mathrm E,0,[\,])$ cần cho $\delta$. Nhầm lẫn dễ gặp: bỏ bản ghi của E; không tính khuyên vào bậc. Nguồn: `exercises.md` lời giải 03.6.
- **Quyết định:** thêm. **Số đếm:** 15/40. **note-topic-id:** `lec-03-topic-14`. **Mục tiêu:** 7.

#### `lec03-s07-03` — Bài tập: PageRank của ba trang không có bước dịch chuyển

- **Mặt trang:** "**Câu hỏi (Bài tập 03.7):** đồ thị (b) của Bài tập 03.6. (a) Lập $M_0$, thứ tự a, b, c. (b) Từ $r^0=u$, chạy hai vòng phép lặp lũy thừa: $r^1$, $r^2$, $\Delta_0$, $\Delta_1$. (c) Giải $r=M_0r$, tổng bằng 1."
- **Hình:** `ex-fig-57.svg` (nhỏ).
- **Ghi chú diễn giả:** MMDS Bài 5.1.1, §5.1.7, tr. 187–188. Gợi ý câu (c): biểu diễn $r_{\mathrm b}$, $r_{\mathrm c}$ theo $r_{\mathrm a}$ bằng hai phương trình đầu.
- **Quyết định:** thêm. **Số đếm:** 40/60 (đề bài tập có hình: trần 60 của tiêu đề, mục 11). **note-topic-id:** `lec-03-topic-06`. **Mục tiêu:** 1, 2.

#### `lec03-s07-04` — Bài tập: PageRank của ba trang không có bước dịch chuyển, lời giải (a), (b)

- **Mặt trang:** "**Lời giải:**" $$M_0=\begin{pmatrix}1/3&1/2&0\\1/3&0&1/2\\1/3&1/2&1/2\end{pmatrix}$$ bảng `$t$ | $r_{\mathrm a}$ | $r_{\mathrm b}$ | $r_{\mathrm c}$`: 1 | $\tfrac19+\tfrac16=\tfrac5{18}$ | $\tfrac5{18}$ | $\tfrac19+\tfrac16+\tfrac16=\tfrac49$ ; 2 | $\tfrac5{54}+\tfrac5{36}=\tfrac{25}{108}$ | $\tfrac5{54}+\tfrac29=\tfrac{17}{54}$ | $\tfrac{49}{108}$ ; dòng "$\Delta_0=\tfrac1{18}+\tfrac1{18}+\tfrac19=\tfrac29$; $\Delta_1=\tfrac5{108}+\tfrac4{108}+\tfrac1{108}=\tfrac5{54}$."
- **Ghi chú diễn giả:** công thức một vòng: $r'_{\mathrm a}=r_{\mathrm a}/3+r_{\mathrm b}/2$, $r'_{\mathrm b}=r_{\mathrm a}/3+r_{\mathrm c}/2$, $r'_{\mathrm c}=r_{\mathrm a}/3+r_{\mathrm b}/2+r_{\mathrm c}/2$. Không có nút cụt, nên $r^1$, $r^2$ là phân phối. Nguồn: `exercises.md` lời giải 03.7.
- **Quyết định:** thêm. **Số đếm:** 3/40. **note-topic-id:** `lec-03-topic-06`. **Mục tiêu:** 1, 2.

#### `lec03-s07-05` — Bài tập: PageRank của ba trang không có bước dịch chuyển, lời giải (c)

- **Mặt trang:** "**Lời giải:**" ba dòng: "Phương trình a: $r_{\mathrm b}=\tfrac43r_{\mathrm a}$." "Phương trình b: $r_{\mathrm c}=2r_{\mathrm a}$." "Tổng: $\tfrac{13}3r_{\mathrm a}=1$, nên $r^*=(\tfrac3{13},\tfrac4{13},\tfrac6{13})$." Dòng kiểm: "Phương trình c: $\tfrac1{13}+\tfrac2{13}+\tfrac3{13}=\tfrac6{13}$."
- **Ghi chú diễn giả:** cộng ba phương trình được đồng nhất thức vì mỗi cột tổng 1; điều kiện tổng chọn một nghiệm. So với $r^2$: c đã lớn nhất. Nguồn: `exercises.md` lời giải 03.7(c).
- **Quyết định:** thêm. **Số đếm:** 18/40. **note-topic-id:** `lec-03-topic-08`. **Mục tiêu:** 2.

#### `lec03-s07-06` — Bài tập: ngưỡng lưu ma trận thưa

- **Mặt trang:** "**Câu hỏi (Bài tập 03.8):** ma trận Boolean $n\times n$, $n\ge2$. Cách 1 lưu mọi bit. Cách 2 liệt kê vị trí các phần tử 1 thành cặp số nguyên, mỗi số $\lceil\log_2n\rceil$ bit. Tỷ lệ phần tử 1 dưới ngưỡng nào thì cách 2 tốn ít bit hơn?"
- **Hình:** không.
- **Ghi chú diễn giả:** MMDS Bài 5.2.1, §5.2.6, tr. 195. Gợi ý: đặt $m$ là số phần tử 1, $\rho=m/n^2$.
- **Quyết định:** thêm. **Số đếm:** 48/60 (đề chép từ sách, trần 60). **note-topic-id:** `lec-03-topic-14`. **Mục tiêu:** 7.

#### `lec03-s07-07` — Bài tập: ngưỡng lưu ma trận thưa, lời giải

- **Mặt trang:** "**Lời giải:**" "Cách 1: $n^2$ bit. Cách 2: $2m\lceil\log_2n\rceil$ bit." $$2m\lceil\log_2n\rceil<n^2\iff\rho<\frac1{2\lceil\log_2n\rceil}$$ "$n=4$: $\rho<\tfrac14$. $n=10^9$: $\lceil\log_2n\rceil=30$, $\rho<\tfrac1{60}$; ma trận liên kết có $\rho=10^{-8}$."
- **Ghi chú diễn giả:** kiểm $n=4$: $m=3$ tốn 12 bit < 16; $m=4$ đúng 16. $2^{29}<10^9\le2^{30}$. Nguồn: `exercises.md` lời giải 03.8.
- **Quyết định:** thêm. **Số đếm:** 21/40. **note-topic-id:** `lec-03-topic-14`. **Mục tiêu:** 7.

#### `lec03-s07-08` — Bài tập: PageRank của ba trang với $\beta=0{,}8$

- **Mặt trang:** "**Câu hỏi (Bài tập 03.9):** đồ thị (b); $M_0u=(\tfrac5{18},\tfrac5{18},\tfrac49)$; $\beta=0{,}8$. (a) Tính $r^*$, so với $(\tfrac3{13},\tfrac4{13},\tfrac6{13})$. (b) Tính $r^1=F(u)$ và $\Delta_0$. (c) Tính $\lVert r^0-r^*\rVert_1$, $\lVert r^1-r^*\rVert_1$; so với cận của định lý co và của hệ quả." "Câu (d), (e): tự làm."
- **Hình:** `ex-fig-57.svg` (nhỏ).
- **Ghi chú diễn giả:** MMDS Bài 5.1.2, §5.1.7, tr. 188. Gợi ý: $\delta=0$, $c=1/15$; thay $r_{\mathrm c}=1-r_{\mathrm a}-r_{\mathrm b}$. Câu (d): một vòng MapReduce trên danh sách 03.6(b), $H=120$ byte không Combine, 96 có Combine; câu (e): 66 vòng, $\tau=2{,}5\cdot10^{-7}$.
- **Quyết định:** thêm. **Số đếm:** 41/60 (đề chép từ sách, trần 60). **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 4, 5.

#### `lec03-s07-09` — Bài tập: PageRank của ba trang với $\beta=0{,}8$, lời giải (a)

- **Mặt trang:** "**Lời giải:**" "$\delta=0$, $c=\tfrac1{15}$; nhân 15 hai phương trình đầu:" $$\begin{aligned}11r_{\mathrm a}-6r_{\mathrm b}&=1\\2r_{\mathrm a}+21r_{\mathrm b}&=7\end{aligned}$$ "$81r_{\mathrm a}=21$: $r^*=(\tfrac{21}{81},\tfrac{25}{81},\tfrac{35}{81})$." "So với $(\tfrac3{13},\tfrac4{13},\tfrac6{13})$: dịch chuyển kéo điểm về gần $\tfrac13$."
- **Ghi chú diễn giả:** phương trình 2 có được sau khi thay $r_{\mathrm c}=1-r_{\mathrm a}-r_{\mathrm b}$. $r_{\mathrm b}=(11r_{\mathrm a}-1)/6=25/81$. Kiểm tổng $81/81$. Nguồn: `exercises.md` lời giải 03.9(a).
- **Quyết định:** thêm. **Số đếm:** 22/40. **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 4.

#### `lec03-s07-10` — Bài tập: PageRank của ba trang với $\beta=0{,}8$, lời giải (b), (c)

- **Mặt trang:** "**Lời giải:**" "(b) $r^1=\tfrac45(\tfrac5{18},\tfrac5{18},\tfrac49)+\tfrac1{15}=(\tfrac{13}{45},\tfrac{13}{45},\tfrac{19}{45})$; $\Delta_0=\tfrac2{45}+\tfrac2{45}+\tfrac4{45}=\tfrac8{45}$." "(c) $\lVert r^0-r^*\rVert_1=\tfrac{16}{81}$; $\lVert r^1-r^*\rVert_1=\tfrac{24}{405}=\tfrac8{135}$." "Cận định lý co: $\tfrac45\cdot\tfrac{16}{81}=\tfrac{64}{405}$; cận hệ quả: $4\cdot\tfrac8{45}=\tfrac{288}{405}$; cả hai lớn hơn $\tfrac{24}{405}$."
- **Ghi chú diễn giả:** với mẫu 405: $r^1=(117,117,171)/405$, $r^*=(105,125,175)/405$; hiệu $12+8+4=24$. Cận hệ quả lỏng hơn vì chỉ dùng $\Delta_0$. Nhầm lẫn dễ gặp: so cận hệ quả với $\lVert r^0-r^*\rVert_1$ thay $\lVert r^1-r^*\rVert_1$. Nguồn: `exercises.md` lời giải 03.9(b)(c).
- **Quyết định:** thêm. **Số đếm:** 22/40. **note-topic-id:** `lec-03-topic-12`. **Mục tiêu:** 4, 5.

## 7. Bản đồ mục tiêu (NT34)

Mỗi mục tiêu của `s01-03` có trang dạy, trang luyện và bài tập; không ô trống. Mọi trang nội dung phục vụ ít nhất một mục tiêu (trường "Mục tiêu" ở mục 6); trang khung NT11 và trang tài liệu ghi "—".

| Mục tiêu | Trang | Bài tập |
|---|---|---|
| 1. Lập ma trận liên kết của đồ thị web | `s02-01`, `s02-02`; luyện `s07-03`, `s07-04` | 03.7(a) (trên lớp); 03.6 (danh sách liên kết ra, trên lớp) |
| 2. Chạy tay phép lặp lũy thừa | `s01-06` … `s01-10`, `s02-04` … `s02-09`, `s02-12`; luyện `s07-04`, `s07-05` | 03.7(b)(c) (trên lớp); 03.1 (`s02-12`); 03.10(a); 03.11(a) |
| 3. Chỉ ra hậu quả của nút cụt và bẫy liên kết | `s02-03`, `s02-10`, `s02-11`, `s03-01` … `s03-04` | 03.10(a); 03.5 và 03.10(b) (đọc thêm); câu hỏi tự kiểm tra `s06-06` câu 1, 2 |
| 4. Tính PageRank có bước dịch chuyển | `s03-05` … `s03-09`, `s03-13`; luyện `s07-08` … `s07-10` | 03.9(a)(b) (trên lớp); 03.2 (`s03-13`); 03.11(b) |
| 5. Chọn số vòng lặp từ định lý co | `s03-10` … `s03-12`, `s06-03` | 03.9(c) (trên lớp), 03.9(e); 03.11(c); câu hỏi tự kiểm tra `s06-06` câu 3 |
| 6. Viết một vòng PageRank bằng một công việc MapReduce | `s01-11`, `s04-01`, `s04-03` … `s04-08`, `s04-11` | 03.6 (trên lớp); câu hỏi tự kiểm tra 2 của mục 4 (`s04-11`); 03.9(d) |
| 7. Tính bộ nhớ và byte một vòng khi chia khối | `s01-12`, `s04-02`, `s04-09` … `s04-11`, `s05-01` … `s05-11`, `s06-04`, `s06-05`; luyện `s07-01`, `s07-02`, `s07-06`, `s07-07` | 03.6, 03.8, 03.12(b) (trên lớp); 03.3 (`s05-11`); 03.4; 03.12(a) |

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang câu hỏi | Câu hỏi | Phương án và hiểu nhầm | Trả lời |
|---|---|---|---|---|
| 1 | `s01-08` | liên kết $\mathrm A\to\mathrm B$ mang bao nhiêu điểm? | (A) $1/12$ đúng; (B) $1/8$: chia theo bậc vào; (C) $1/16$: chia cho $n$; (D) $1/4$: mỗi liên kết mang trọn điểm | `s01-09` (fragment) |
| 2 | `s02-10` | tổng điểm của $r^1$ trên biến thể C cụt? | (A) 1: dùng MĐ 03.4(c) bỏ giả thiết; (B) $3/4$ đúng; (C) $1/4$: chỉ phần của C còn; (D) 0: nút cụt mất hết ngay | `s02-11` |
| 3 | `s03-04` | bẫy C, phép bù, từ $u$: về lâu dài C có bao nhiêu? | (A) 0: phép bù lấy điểm từ C; (B) gần hết đúng; (C) $1/4$: phép bù làm đều; (D) dao động: lẫn với đồ thị đường | đầu `s03-05` (dòng "Lời giải:" và nhãn hình) |
| 4 | `s04-05` ▶ | có Combine, Reduce của A nhận gì? | (A) $[\tfrac18,\tfrac14]$ đúng; (B) $[0,\tfrac18,\tfrac14]$: quên Combine cộng cặp khởi tạo; (C) $[\tfrac38]$: Combine gộp qua tác vụ; (D) thêm $\tfrac1{20}$: $c$ là một cặp | fragment cuối `s04-05` |
| 5 | `s05-03` ▶ | trong $M_{11}$, bản ghi A ghi bậc nào? | (A) 1: số đích trong khối; (B) 2: số đích trong $M_{21}$ hay bậc của B; (C) 3 đúng, bậc toàn đồ thị | fragment cuối `s05-03`, kèm hậu quả "A gửi B gấp ba" |
| 6 | `s06-06` | ba câu tự kiểm tra | — (NT15) | ghi chú diễn giả |

Câu hỏi chung của mạch (bảng mục 1) được trả lời ở `s01-10` ("Kết luận:"), `s02-11` ("Kết luận:"), `s03-12` ("Kết luận:"), `s04-08` (Mệnh đề tính đúng; giới hạn ở "Kết luận:" của `s04-10`), `s05-10` ("Kết luận:").

## 9. Số đã tính lại

Mọi số trên mặt trang và trong hình được tính lại bằng gói `materials/lec-03/code/` (`scratchpad/lec03/sb/verify.py`; số mới của vòng 1 kiểm bằng `scratchpad/lec03/chk-tl-1.py`, 40 phép so, 0 lệch; số mới của vòng 2 bằng `scratchpad/lec03/chk-tl-2.py`, 40/40 khớp, và các phép kiểm ghi ở bảng dưới; `Fraction` cho số tay, `float` cho số vòng) hoặc bằng tay khi gói không có hàm; tất cả khớp ghi chú da4dbec và `exercises.md` ac641f7.

| Trang | Số | Cách kiểm |
|---|---|---|
| `s01-09`, `s01-10`, `s02-02` | $M_0u=(3/8,5/24,5/24,5/24)$; vòng hai A $5/16$; ghi đè A, B, C, D cho tổng $9/8$ (ghi chú diễn giả) | `mot_vong`; `chk-tl-1.py` |
| `s01-12` | $8n^2=8\cdot10^{18}$, $16n=1{,}6\cdot10^{10}$, $m/n^2=10^{-8}$; 8/16 ô | tay |
| `s02-04` | $r^*=(1/3,2/9,2/9,2/9)$; B, C, D vòng 0–2: $\tfrac14$, $\tfrac5{24}$, $\tfrac{11}{48}$; $\tfrac14\cdot\tfrac13=\tfrac1{12}$ | `giai_diem_co_dinh`; `chk-tl-2.py` |
| `s02-06` | phần gửi ba vòng; $r^1,r^2,r^3$; $\Delta=1/4,1/8,1/16$; vòng thứ 9 $\Delta=2^{-10}$, $r_{\mathrm A}=683/2048$; độ lệch $-\tfrac1{12},\tfrac1{24},-\tfrac1{48},\tfrac1{96}$ | `lap_luy_thua(G, 1/1000, 100)`; `chk-tl-1.py` |
| `s02-07` | ghi đè theo D, C, B, A: tổng $83/96$ | tay (khớp lời giải tự kiểm tra §2 câu 3) |
| `s02-09` | $2n+m=16$; $9\cdot16=144$; $\lVert r^t-r^*\rVert_1=2^{-t}/6$; $1{,}2\cdot10^{10}$; 100 vòng $1{,}2\cdot10^{12}$; $16n$; khử Gauss cỡ $n^3=10^{27}$ | tay; `chk-tl-1.py`, `chk-tl-2.py` |
| `s02-11` | C cụt: tổng $3/4,13/24,19/48$; bẫy C: $11/24,29/48,205/288$; đường: $(1/6,2/3,1/6)$, $\Delta=2/3$, $r^*=(\tfrac14,\tfrac12,\tfrac14)$ | `mot_vong` trên `bien_the_c_cut`, `bien_the_bay_c`, `do_thi_duong_ba_trang`; `chk-tl-2.py` |
| `s03-01`, `s03-03` | $\delta=1/4,13/48,17/64$; $r^t$; $\Delta=1/8,1/32,1/128$; giới hạn $(1/5,4/15,4/15,4/15)$ | `mot_vong_bu`, kiểm tay giới hạn |
| `s03-05` | $1/(1-\beta)=5$; $\beta=0{,}85$: $\approx6{,}7$; đường có dịch chuyển vẫn $\Delta=2/3$ khi chưa dịch chuyển | `chk-tl-1.py`, `chk-tl-2.py` |
| `s03-06`, `s03-08` | $F(u)=(7/20,13/60,\ldots)$, $\Delta=1/5$; $r^2=(31/100,23/100,\ldots)$, $\Delta=2/25$; trả $(r^2,2)$; C cụt: ba phần $\tfrac1{10}$ hay $\tfrac16$, $\tfrac1{20}$, $\tfrac1{20}$ | `pagerank(G, 4/5, 1/10, 100)`; `chk-tl-1.py` |
| `s03-06` (hình) | C cụt: tổng cột A $\tfrac1{10}+\tfrac1{20}+\tfrac1{20}=\tfrac15$, B $\tfrac16+\tfrac1{20}+\tfrac1{20}=\tfrac4{15}$ | tay; `chk-tl-2.py` |
| `s03-09` | bẫy C: $r^1_{\mathrm C}=5/12$, $0{,}42$, $0{,}51$, $0{,}57$, $95/148\approx64\%$; đường: $\Delta_t=\tfrac8{15},\tfrac{32}{75},\tfrac{128}{375}$; $r^*$ ba đồ thị; 81 vòng | `mot_vong_dich_chuyen`; `giai_diem_co_dinh`; `chk-tl-1.py` |
| `s03-10` | $2\cdot0{,}8^{86}\approx9{,}3\cdot10^{-9}$, $2\cdot0{,}8^{85}\approx1{,}2\cdot10^{-8}$; $\beta=0{,}85$: 118; $\varepsilon=10^{-6}$: 66; đường $\tfrac8{27}0{,}8^t$; bốn trang $\tfrac17 0{,}4^t$, $\tfrac4{175}$ | Python `math`; `chk-tl-1.py` |
| `s03-11` | hai lần chạy $F$, $\beta=\tfrac45$, đồ thị đường, từ $(\tfrac23,0,\tfrac13)$ và $(0,\tfrac23,\tfrac13)$: khoảng cách $\tfrac43$, $\tfrac{16}{15}$, $\tfrac{64}{75}$ | `Fraction`, lặp tay; `chk-tl-2.py` |
| `s03-12` | $\tau=\varepsilon/4$; 21 vòng; $\beta=0{,}9$, $\varepsilon=10^{-6}$: $\tau\approx1{,}11\cdot10^{-7}$ | `pagerank` số thực; `chk-tl-1.py` |
| `s03-13` | $p=N/(N^2+N+\beta)$, $x=(N+\beta)/(N^2+N+\beta)$ | ghi chú lời giải 03.2; lặp số với $N=2,3,5$, $\beta=4/5$ |
| `s04-02` | $4(n+m)=48$ (chú giải cũ cho $4(2n+m)=64$, đã sửa); 128; $8\cdot10^{18}$, $4{,}4\cdot10^{10}$ | tay; `chk-tl-1.py` |
| `s04-05`, `s04-06` | cặp hai tác vụ; $L_i$; kết quả $=r^1$; tổng $\tfrac7{20}+3\cdot\tfrac{13}{60}=1$; 12 và 8 cặp | `mot_vong_mapreduce(..., combine=True/False)`; `chk-tl-1.py` |
| `s04-07` | Combine áp $\phi$: A $=3/20+1/4=2/5$, B $=7/60+3/20=4/15$; bậc cục bộ: tổng $6/5$; C cụt thiếu bản ghi C: $c=1/20$ thay $1/10$, tổng $4/5$ | tay; `chk-tl-1.py`, `chk-tl-2.py` |
| `s04-08` | khóa D: $\tfrac1{12}+\tfrac18=\tfrac5{24}$ | tay |
| `s04-09` | $I=112$; $H=144$; một tác vụ $q=4$, $H=48$; hai tác vụ $q=8$, $H=96$ | `DemByte`; `chk-tl-1.py`, `chk-tl-2.py` |
| `s04-10` | mảng tổng tác vụ 1: $\tfrac18,\tfrac1{12},\tfrac1{12},\tfrac5{24}$; $8\cdot10^9$, $1{,}6\cdot10^{10}$, $1{,}32\cdot10^{11}$ | VD 03.13; `chk-tl-1.py` |
| `s04-11` | bốn tác vụ: $I=48+8\cdot4\cdot4=176$; $q=12$, $H=144$ | ghi chú lời giải câu hỏi tự kiểm tra 2 của mục 4 |
| `s05-03`, `s05-04` | bốn khối, số cạnh 2, 2, 3, 1; cặp sau Combine; $8=k\cdot n$ cặp; ghi bậc 1: A gửi B $\tfrac14$ thay $\tfrac1{12}$, $\tfrac7{20}$ | `chia_khoi`, `mot_vong_theo_khoi` |
| `s05-05` | $R=7$, $S_{\text{blocks}}=88$, $I=152$, $H=96$; $k\ge4{,}10$, $k=5$, 25 tác vụ; $3{,}3\cdot10^9$; $\le8\cdot10^{10}$, $\le1{,}2\cdot10^{11}$, $\le6\cdot10^{10}$ | `DemByte`; tay |
| `s05-08`, `s05-09` | $H=48$; hàng khối nặng nhất 4 cạnh, khối nặng nhất 3; $3n+m$ theo dòng; $k=5$: $H=1{,}2\cdot10^{10}$ | `mot_vong_theo_hang_khoi`, `DemByte`; tay |
| `s05-10` | bốn trang: $I$ 112, 152, 152; $H$ 96, 96, 48; một tỷ trang: 25 và 5 tác vụ | `DemByte`; tay |
| `s06-03` | $118\cdot1{,}2\cdot10^{10}\approx1{,}4\cdot10^{12}$ | `chk-tl-1.py` |
| `s06-05` | bảng $k=1,2,4$; $I$ tăng 56 rồi 72; $R=4,7,8$; $q=4,8,12$ | `DemByte` (khớp `exercises.md`); `chk-tl-1.py`, `chk-tl-2.py` |
| `s06-06` | $(3/20,13/60,\ldots)$, tổng $4/5$; bẫy C không dịch chuyển: C → 1; 138 vòng, $1{,}66\cdot10^{12}$ | tay; `chk-tl-1.py`, `chk-tl-2.py` |
| `s07-02` … `s07-10` | 52, 40, 200, 72; $r^1,r^2,\Delta$ của 03.7, $r^*=(3,4,6)/13$; $\rho<1/60$; $r^*=(21,25,35)/81$, $r^1=(13,13,19)/45$, $\Delta_0=8/45$, $16/81$, $8/135$, $64/405$, $288/405$ | `hinh_5_4`, `hinh_5_7` với `mot_vong`, `mot_vong_dich_chuyen`, `giai_diem_co_dinh`; tay |

## 10. Ngân sách và mật độ

- **Thời gian:** 15 + 25 + 28 + 22 + 22 + 8 = 120 phút giảng; recitation 60 phút (mục 1).
- **Số trang:** 71 trang giảng (trần 72), 11 trang recitation (trần 14), 82 tổng; mạch 12, 13, 14, 12, 12, 8. Vòng 1 giữ số trang mỗi mạch (mạch 1, 3, 5 mỗi mạch +1 −1); vòng 2 thêm `s04-11` theo quyết định C3 của điều phối viên (bước 10 của NT-DSFA-14), không trang bù.
- **Số đếm đo (vòng 3, `scratchpad/lec03/chk-sb-dem2.py`):** 65 trang giảng được đếm (trừ bìa và năm trang tiêu đề mạch), trung vị 29; cả deck 75 trang, trung vị 29 (v1: 37,5; vòng 1, 2: 29). Không trang nào vượt trần theo quy tắc của học phần. Bộ mô phỏng gắn trần 40 (hay 30 khi có hình) cho bảy trang có trần riêng: `s02-08` 47, `s04-08` 50, `s05-05` 49, `s05-09` 50 ("Tính đúng:") và `s03-11` 50 ("Ý tưởng chứng minh:", có hình) theo trần 50 (NT-DSFA-16 c, kể cả khi có hình; quyết định C1), bảng chi phí `s02-09` 59 và `s04-09` 58 theo trần 60 (NT-DSFA-7); cả bảy ghi ở mục 11. Bốn trang có hình mang tiêu đề trần 60 (`s03-13` 59, `s05-10` 55, `s07-03` 40, `s07-08` 41) giữ trần 60 của tiêu đề (mục 11). Bộ mô phỏng là cận dưới của `deck_lint.py` (không tính nhãn SVG; mọi nhãn hình dự kiến ≤ 5 âm tiết).
- **Trang chạm trần (vòng 3):** `s02-07`, `s03-04`, `s03-12`, `s06-06` (40/40); `s03-06`, `s04-05`, `s05-01` (30/30, có hình); `s03-11`, `s04-08`, `s05-09` (50/50); `s06-02` (60/60); sát trần: `s02-09` 59/60, `s06-01` 59/60, `s05-05` 49/50. Người viết deck không thêm chữ ở các trang này; nếu `deck_lint.py` đo vượt, chuyển chữ sang hình hay ghi chú diễn giả (NT30), không bỏ hình.
- **Trang dùng trần 60:** `s01-03` (mục tiêu), `s01-04` (nội dung), `s06-01`, `s06-02` (bảng tổng kết), `s06-07` (tài liệu tham khảo), `s05-10` (so sánh), `s02-12`, `s03-13`, `s04-11`, `s05-11`, `s06-04`, `s07-01`, `s07-03`, `s07-06`, `s07-08` (đề bài tập); `s02-09`, `s04-09` (bảng chi phí, `SYLL40`). "Vấn đề trung tâm" (`s06-03`, có hình, 30/30) và "Câu hỏi tự kiểm tra" (`s06-06`, 40/40) giữ trần của trang thường.
- **Trang có hình:** 34 trang giảng và 3 trang recitation; mọi mạch nội dung và Tổng kết có hình (NT29): mạch 1 `s01-06` … `s01-10`, `s01-12`; mạch 2 `s02-01`, `s02-03`, `s02-04`, `s02-06`, `s02-10`, `s02-11`; mạch 3 `s03-01`, `s03-03`, `s03-05`, `s03-06`, `s03-08` … `s03-11`, `s03-13`; mạch 4 `s04-02`, `s04-03`, `s04-05`, `s04-06`, `s04-10`; mạch 5 `s05-01`, `s05-03`, `s05-04`, `s05-06`, `s05-08`, `s05-10`; mạch 6 `s06-03`, `s06-05`.
- **Listing:** sáu trang, mọi thủ tục ≤ 10 dòng, mọi cột ≤ 10 dòng, dòng ≤ 40 ký tự ở bố cục hai cột (mục 4).

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| `STRUCT` (bìa) | `s01-01` | bìa không có trang tiêu đề mạch; mạch 1 mở ở bìa theo mẫu học phần (NT11) |
| `STRUCT` (mạch cuối, trang cuối, số mạch) | `s07-00` … `s07-10` | mạch cuối là recitation, không phải "Tổng kết"; trang cuối là lời giải bài tập; 7 phần ngoài cùng, recitation không tính vào 5–7 mạch (NT-DSFA-10) |
| `STRUCT` (fragment ngoài trang chạy tay) | `s01-07`, `s01-09`, `s01-10`, `s06-03`, `s06-05`, `s06-06` | mạch mở đầu và Tổng kết được dùng fragment (NT-DSFA-16 c) |
| `SYLL40` (trần 50) | `s02-08`, `s04-08`, `s05-05`, `s05-09` ("Tính đúng:"); `s03-11` ("Ý tưởng chứng minh:") | trần 50 của NT-DSFA-16 c; số đo 47–50 (vòng 3) |
| `FIG30` | `s03-11` | trang "Ý tưởng chứng minh:" có hình `co-hai-lan-chay-slide.svg`: NT-DSFA-16 c cho trần 50 "kể cả khi có hình", đứng trên trần 30 của NT17 cho trang có hình (quyết định C1 của điều phối viên, vòng 2); số đo 50 (vòng 3) |
| `FIG30` (trần 60 của tiêu đề) | `s03-13` (59), `s05-10` (55), `s07-03` (40), `s07-08` (41) | đề bài tập và trang so sánh có hình: tiêu đề thuộc nhóm trần 60 của NT17 (`cap60`, đề bài tập chép sách), giữ trần 60 khi có hình; ghi ở vòng 3 theo nhận xét toàn bài (trước đây mục 10 không nêu bốn trang này) |
| `SYLL40` (trần 60) | `s02-09` (59), `s04-09` (58) | bảng chi phí, trần 60 của NT-DSFA-7 |
| `STRANDFIG` | không cần | mạch 6 có hình ở `s06-03` và `s06-05` |
| `NOTECOPY` | `s01-04` | tên mạch trên trang "Nội dung" trùng tên mục `##` của ghi chú (mục 0 điểm 1) |
| `NOTECOPY`, `DUPNOTE` | trang định nghĩa và mệnh đề | phát biểu rút gọn từ ghi chú; người viết deck viết lại nếu công cụ báo câu ≥ 8 từ trùng nguyên văn (NT4) |
| NT23 | `s03-03`, `s05-08` | chạy tay sau listing của cải tiến dùng biến thể C cụt (`s03-03`) và bốn khối của `s05-03` (`s05-08`); bước 6 của NT-DSFA-14 đứng trên NT23 (mục 0 điểm 6) |

## 12. Chỗ lệch kế hoạch và nguồn

| Chỗ lệch | Kế hoạch (`outline.md`) | Storyboard | Lý do |
|---|---|---|---|
| Số trang mỗi mạch | §4.3: 12, 13, 14, 13, 11, 7; R12 | 12, 13, 14, 12, 12, 8; R11 | mạch 4 gộp ý tưởng và so sánh với TL 02.27 vào một bảng có hình, bỏ trang hình luồng, thêm trang bài tập (vòng 2, C3); mạch 5 có chạy tay hai trang và trang bài tập; Tổng kết tách hai bảng theo bài toán; recitation 11 trang theo bản giao việc (03.6–03.9) |
| Tên mạch 1 | "Xếp hạng trang web và tính trên đồ thị lớn" | "Mở đầu" | theo mẫu Bài 13; nội dung vẫn là §1 của ghi chú |
| Cấu trúc mạch 1 (vòng 1, #15) | một trang bài toán chung | bài toán 1 → ví dụ → ứng dụng 1 (`s01-06` … `s01-10`), bài toán 2 → ví dụ và ứng dụng 2 (`s01-11`, `s01-12`) | đúng chữ "bài toán → ví dụ → ứng dụng" của NT-DSFA-14; ngược tiền lệ một bảng ứng dụng của Bài 13 |
| Chỗ đặt $M_0$ | §1.2 | mạch 2 (`s02-01`) | ghi chú đã commit đặt Đ 03.3 ở §2.1 |
| Số hiệu | §4.2 | theo ghi chú da4dbec | ghi chú là nguồn nội dung (P1) |
| Luận điểm bìa | "Mỗi trang chia điểm cho các trang nó trỏ tới, lặp lại tới khi điểm không đổi." | "Một trang quan trọng khi được các trang quan trọng trỏ tới." | câu cũ gần như trùng dòng dẫn mạch 2; câu mới nêu ý của bài, 12 âm tiết, chỉ từ sinh viên đã có (NT11) |
| Câu hỏi mạch 3 | phép bù có sửa bẫy C không | giữ, thành câu nhiều lựa chọn; lời giải ở đầu `s03-05` | NT33; gộp lời giải với ý tưởng dịch chuyển để thêm trang bài tập (#40) |
| Câu hỏi mạch 5 | cách nào có $H=12n$ | bậc ghi trong bản ghi khối | $H=12n$ đã ở trang ý tưởng hàng khối; bậc toàn cục là hiểu nhầm có số trong ghi chú (VD 03.15) |
| Ví dụ của mạch 3 | biến thể bẫy C | bốn trang (VD 03.9, 03.10) | dòng thay số của $F$ và chạy tay dùng chung một đối tượng (NT23); bẫy C và C cụt ở hình `s03-05`, `s03-06`, `s03-09` |
| Cải tiến đi quá vòng rút gọn (vòng 1, #9) | vòng rút gọn: ý tưởng, thuật toán, độ phức tạp | bốn cải tiến có chạy tay; PageRank có Định lý co và ý tưởng chứng minh; hai cải tiến của mạch 5 có trang tính đúng | NT-DSFA-14 bước 6 đòi chạy tay ngay sau mỗi listing; PAGERANK là kết quả cuối của bài toán 1, "bao nhiêu vòng" là độ phức tạp của nó; bất biến là mục bắt buộc của bước 8; tiền lệ Bài 13; không đổi số trang |
| Chi phí của cải tiến ở trang mã giả (vòng 2, #44) | trang chi phí riêng | `s03-02`, `s03-07` ghi chi phí một vòng ngay dưới listing | cải tiến đi vòng rút gọn (ý tưởng, thuật toán, độ phức tạp); chi phí chỉ một dòng nên không cần trang |
| Bài tập cuối mạch 3 (vòng 1, #40) | chỉ ở bảng bài tập về nhà | `s03-13` (Bài tập 03.2, chỉ đề) | bước 10 của NT-DSFA-14; bù trang bằng gộp lời giải câu hỏi mạch 3 vào `s03-05` (đo 27/30, không cần phương án lùi) |
| Bài tập của mạch 4 (vòng 1, #50; vòng 2, C3) | — | `s04-11`: câu hỏi tự kiểm tra 2 của mục 4 trong ghi chú, chỉ đề | bước 10 của NT-DSFA-14; điều phối viên cho thêm trang không bù (71 ≤ 72); vòng 3: đề viết lại, không chép nguyên văn (NT4), thêm vế "vì sao Combine không gộp được cặp nào"; hàng "bốn tác vụ" của `s04-09` bỏ để không lộ lời giải |
| Chạy tay mạch 5 (vòng 1, #63, #64) | một trang | `s05-03` lập khối, `s05-04` phát cặp và hoàn tất; trang chọn $k$ gộp vào `s05-05` | trang cũ đo 59/40; giữ 12 trang |
| Không tách MAP-HÀNG-KHỐI (vòng 2, #70) | — | MỘT-VÒNG-THEO-HÀNG-KHỐI một cột, mười dòng | TL 03.28 của ghi chú và hàm `mot_vong_theo_hang_khoi` của gói viết một thủ tục; tách làm listing lệch ghi chú (GC29, v1 #12) |
| Thứ tự ghi đè ở `s02-07` (vòng 2, #13; vòng 3, #14) | — | "theo hàng D, C, B, A, ghi ngay: tổng $83/96$" | ghi chú dùng thứ tự D, C, B, A và tính mỗi đích theo hàng; thứ tự A, B, C, D cho $9/8$ (ghi chú diễn giả `s01-09`) đúng nhưng lệch lời giải của ghi chú (NT3); "theo hàng" nói rõ phản ví dụ không phải MỘT-VÒNG ghi đè |
| Hình trên trang ý tưởng chứng minh (vòng 2, C1, #38) | — | `s03-11` có hình hai lần chạy, trần 50 | NT-DSFA-16 c (trần 50 kể cả khi có hình) đứng trên FIG30 của NT17 |
| Tiêu đề `s05-05` (vòng 2, C2, #69) | — | giữ "Tính đúng: một vòng theo khối" | trần 50 của NT-DSFA-16 c gọi tên tiêu đề "Tính đúng: …"; `deck_lint.py` không có biểu thức trần 50 cho tiêu đề "Tính đúng và chi phí:"; phần chi phí là bảng dưới mệnh đề |
| Bảng bản ghi khối của `s05-03` (vòng 2, #66) | bảng `Khối \| Cạnh \| Bản ghi` | bản ghi nằm trong ô lưới của bộ lớp `lap-khoi-run` | trang có hình trần 30; giữ bảng thì 37/30 (NT30: hình thay chữ) |
| Tên hệ số $\beta$ (vòng 1, #41) | định nghĩa ở trang ý tưởng dịch chuyển | `s03-05` dùng $\beta$ như xác suất; tên "hệ số đi theo liên kết (damping factor)" ở `s03-06` | `s03-05` sau gộp lời giải đã 27/30; thêm tên làm vượt trần |
| Động cơ thư rác theo từ (vòng 1, #16) | dòng trên `s01-06` | ở ghi chú diễn giả `s01-06` | thêm dòng làm `s01-06` vượt 30 (28 + 10) |
| Mã trang (vòng 1) | v1: `s03-05` … `s03-13`, `s05-03` … `s05-05` | bản này đánh số lại liền nhau (bảng đối chiếu ở mục 16) | ID `lec03-sKK-mm` liền nhau trong mạch (P7) |
| Trường hợp trung bình của `s04-09` (vòng 3, #32) | bước 8: tốt nhất, xấu nhất, trung bình | tốt nhất $q=n$, xấu nhất $q=n+m$ trên mặt trang; trung bình ở ghi chú diễn giả | trung bình phụ thuộc cách chia bản ghi, ghi chú không cho cận; lệch có chủ ý |
| Mục tiêu 1, 3, 7 | lời của ghi chú | rút gọn ≤ 12 âm tiết, trang ≤ 60 từ | NT11, NT34 |
| Bài tập 03.12(b) | recitation | Tổng kết, có lời giải | bài tổng hợp hai cải tiến của mạch 5; recitation giữ 03.6–03.9 theo bản giao việc |
| Hình | §13 của dàn ý | 33 hình mới `-slide` | hình cũ dùng "d⁺", "bẫy nhện", "bước nhảy"; vẽ lại theo NT25; hình thay chữ theo NT30 |

## 13. Đề xuất sửa ghi chú

Không thấy lỗi toán hay số trong ghi chú da4dbec và `exercises.md` ac641f7: mọi số dùng trên deck khớp gói mã (mục 9). Đề xuất (NT3; tác giả quyết định):

| Mức độ | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|
| nhẹ | ghi chú, câu hỏi trung tâm ở phần mở đầu (dòng 3) | câu hỏi chỉ nói chấm điểm; deck `s01-05` hỏi cả cách tính khi một máy không giữ nổi đồ thị và các véc-tơ điểm (vòng 1, #14) | thêm vế "và tính các điểm đó thế nào trên một tỷ trang, khi một máy không giữ nổi đồ thị và các véc-tơ điểm" |
| nhẹ | ghi chú, Thuật toán 03.26 | khối thuật toán viết "như MỘT-VÒNG-MAPREDUCE" thay vì đủ bước; listing `s05-02` viết đủ năm bước (tổng nút cụt, phần chung, $k^2$ tác vụ MAP-KHỐI, Combine, REDUCE-HOÀN-TẤT) (vòng 1, #62) | viết đủ năm dòng như listing deck, nhãn bước *tổng nút cụt*, *phát cặp*, *gộp*, *hoàn tất* |
| nhẹ | ghi chú, mục "Bài tập củng cố" (dòng 1526) | chỉ nêu 03.1–03.5 của ghi chú, chưa trỏ tới 03.6–03.12 của `exercises.md` | thêm một câu nêu `exercises.md` có 03.6–03.12 |
| nhẹ | `code/check_practice.py` | chưa kiểm các số của 03.6–03.12 | thêm kiểm cho các số ở mục 9 hàng `s07-*` và `s06-05` |
| nhẹ | README của gói mã | chưa nhắc `python3 mot_vong_mapreduce.py k` dùng cho 03.12(b) | thêm một dòng |

## 14. Điểm chờ tác giả hay điều phối viên

1. **Trung vị số đếm** đo 29 bằng bộ mô phỏng (cận dưới); 12 trang chạm trần (mục 10); nếu `deck_lint.py` đo trên 30, các trang này rút trước.
2. **Ba thay đổi cấu trúc theo phương án mặc định của bảng phân loại** (#15 mạch 1, #40 bài tập 03.2, #63 chạy tay mạch 5 hai trang): chờ tác giả xác nhận; phương án kia ghi ở bảng phân loại.
3. **Bài tập 03.12(b) ở Tổng kết** thay vì recitation (#73 bác bỏ việc chuyển): cần tác giả chấp nhận (mục 12).
4. **Câu hỏi mạch 5** đổi so với dàn ý: cần điều phối viên chấp nhận.
5. **Hình `ex-fig-54.svg`, `ex-fig-57.svg`** dùng lại nguyên trạng; nếu nhãn của chúng dưới 16 px ở 390 px, cần bản `-slide`.
6. **Hai đề xuất sửa ghi chú mới** (mục 13, #14, #62): chờ tác giả.
7. **Quyết định C1–C3 của điều phối viên (vòng 2)** đã làm: hình trên `s03-11` theo trần 50, giữ tiêu đề `s05-05`, thêm `s04-11` (71 trang giảng). Cần tác giả xác nhận C3 vì nó đổi số trang của mạch 4.
8. **Đề xuất vòng 3 chưa làm** (mục 19): đề xuất cấu trúc và đề xuất lệch ghi chú, chờ tác giả.

## 15. Nhật ký

| Ngày | Việc | Người làm |
|---|---|---|
| 2026-12-23 | Viết lại toàn bộ storyboard theo NT-DSFA-14, NT-DSFA-16, NT1–NT34, mẫu Bài 13; ghi chú da4dbec, bài tập ac641f7; tính lại mọi số bằng gói mã | tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` Edit |
| 2026-12-23 | Vòng 1: sửa theo bảng phân loại `scratchpad/lec03/phan-loai-sb-v1.md` (cổng NT, bảy báo cáo `nhan-xet-claude-storyboard-*-vong1.md`); đo lại mọi trang bằng `chk-sb-dem2.py` (trung vị 37,5 → 29, 30 trang vượt → 0); sửa hai lỗi số (`s04-02` chú giải, `s06-05` mức tăng của $I$); đánh số lại mạch 3 và mạch 5 | tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` Edit |
| 2026-12-23 | Vòng 2: sửa theo bảng phân loại `scratchpad/lec03/phan-loai-sb-v2.md` (bảy báo cáo `nhan-xet-claude-storyboard-*-vong2.md`) và quyết định C1–C3 của điều phối viên; thêm `s04-11`, 5 hình mới hay đổi thành bộ lớp; sửa lỗi nội dung `s01-12`, `s04-10`, `s05-01`, `s05-09`; đo lại (trung vị 29, 0 trang vượt trần quy tắc) | tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` Edit |
| 2026-12-23 | Vòng 3 (lượt sửa cuối, không rà lại): đọc bảy báo cáo `nhan-xet-claude-storyboard-*-vong3.md`; sửa lỗi nội dung và số (`s01-09` nhãn "hạng 1" sớm, `s01-12` "cỡ 50 vòng" gắn sai thanh, `s03-10` điểm sai số 0 trên trục log, `s03-11` thứ tự lập luận, `s04-10` điều kiện $8n$, `s04-06` lớp hình lộ đáp án, `s06-02` cột Bảo đảm chứa chi phí); làm các đề xuất không thêm trang, không vượt trần, ưu tiên mạch 6; đồng bộ mục 0, 1, 4, 5, 7, 10–12; đo lại (trung vị 29, 0 trang vượt trần quy tắc); đề xuất cấu trúc ở mục 19 | tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` Edit |

## 16. Phản hồi vòng 1

Nguồn: cổng NT `scratchpad/lec03/cong-storyboard.md` (G), báo cáo toàn bài (TB) và sáu báo cáo mạch (M1–M6) `nhan-xet-claude-storyboard-*-vong1.md`; bảng phân loại đã duyệt `scratchpad/lec03/phan-loai-sb-v1.md`. Làm mọi dòng "chấp nhận" và "yêu cầu sửa" theo cột đề nghị; không làm dòng "bác bỏ".

**Đối chiếu mã trang (v1 → bản này).** Mạch 1: `s01-10` (bài toán 2) → `s01-11`; `s01-11` (ma trận đặc) → `s01-12`, gộp với ứng dụng bài toán 2; `s01-12` (bảng ứng dụng) → tách thành `s01-10` (ứng dụng bài toán 1) và phần ứng dụng của `s01-12`. Mạch 3: `s03-05` (lời giải) và `s03-06` → `s03-05`; `s03-07` … `s03-13` → `s03-06` … `s03-12`; `s03-13` mới là Bài tập 03.2. Mạch 5: `s05-03` → `s05-03` (lập khối) và `s05-04` (phát cặp, hoàn tất); `s05-04` và `s05-05` → `s05-05`; `s05-06` … `s05-11` giữ mã. Các mạch khác giữ mã.

| # | Việc | Đã làm / lý do |
|---|---|---|
| 1 | đếm lại, cắt theo NT30 | đã làm: đo mọi trang bằng `chk-sb-dem2.py`, bảng viết theo cú pháp bộ đếm nhận; chữ sang hình và ghi chú diễn giả; trung vị 37,5 → 29, không trang nào vượt trần quy tắc (mục 10) |
| 2 | tiêu đề Tổng kết khớp `cap60` | đã làm: "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tài liệu tham khảo"; `s06-03` trần 30 (có hình), `s06-06` trần 40; bỏ chữ "nếu `cap60` nhận" |
| 3 | mục 11 thành bảng | đã làm (mục 11) |
| 4 | bỏ chữ hình đã mang; cạnh trong KaTeX | đã làm: `s01-06`, `s02-03`, `s02-10`, `s03-10`, `s04-10`, `s05-11`; quy ước ở mục 2 |
| 5 | dòng listing ≤ 40 ký tự ở hai cột | đã làm (mục 4) |
| 6 | một số hiệu kết quả mỗi trang | đã làm: `s01-02`, `s04-03` |
| 7 | tách đoạn dài | đã làm cùng lượt cắt: `s01-02`, `s01-05`, `s02-02`, `s03-05`, `s05-03` |
| 8 | "tỷ lệ" thống nhất | đã làm: `s01-12`, `s07-06` |
| 9 | cải tiến quá vòng rút gọn là ngoại lệ có chủ ý | đã làm: mục 0 điểm 3, mục 12 |
| 10 | bỏ "nếu vượt thì bỏ hình" | đã làm ở mọi trang; mục 5, mục 10 |
| 11 | hình thay danh sách "Nội dung" | không làm: bác bỏ (NT11, NT12) |
| 12 | PAGERANK một dòng gọi | đã làm (`s03-07`); listing khác giữ, trừ `s05-02` (#62) và `s05-07` (#66) |
| 13 | lead mang số kế thừa | đã làm: `s04-00`, `s05-00`, `s06-00` là câu khẳng định, số viết bằng chữ |
| 14 | câu hỏi trung tâm | đã làm: `s01-05` dùng câu của M1; đề xuất sửa ghi chú ở mục 13 |
| 15 | mạch 1 tách ứng dụng theo bài toán | đã làm theo phương án mặc định: `s01-10`, `s01-11`, `s01-12`; mục 12; chờ tác giả xác nhận (mục 14) |
| 16 | `s01-06` | đã làm phần bỏ dòng cạnh và "thứ tự trang theo điểm giảm"; dòng động cơ thư rác theo từ ở ghi chú diễn giả vì thêm vào làm vượt 30 (mục 12) |
| 17 | `s01-07` kết luận, nhãn, fragment | đã làm |
| 18 | `s01-08` "?" mờ | đã làm (hình) |
| 19 | `s01-09` bốn fragment, nhãn số hạng | đã làm: nhãn $\mathrm B$, $\mathrm C$; "vòng hai $5/16$" ở `s01-10` |
| 20 | `s01-11` đầu ra, $B_{\max}<16n$ | đã làm |
| 21 | `s01-12` hình lưới và thanh log | đã làm |
| 22 | đồng bộ thuật ngữ, câu hỏi mạch 1 | đã làm: mục 0 điểm 9, mục 1, mục 3 |
| 23 | "Mục tiêu học tập" | đã làm |
| 24 | `s02-04` vì sao cần điểm cố định | đã làm: nhãn hình, dòng $r^*$; "tỷ lệ thời gian" là nhãn hình; câu khử Gauss sang `s02-09` |
| 25 | $r^t=M_0^tu$ | đã làm (`s02-04`) |
| 26 | chứng minh (c) bằng công thức | đã làm (`s02-02`); dòng thuật ngữ sang `s03-04` |
| 27 | dời nút cụt, bẫy | không làm: bác bỏ (bước 4 NT-DSFA-14) |
| 28 | thuật ngữ lặp lũy thừa, ngưỡng dừng | đã làm: dòng "Đầu vào:" của `s02-05` |
| 29 | chạy tay cột phần gửi | đã làm (`s02-06`), so $\Delta$ với $\tau$ trong ô |
| 30 | `s02-07` bốn hàng bằng lời | đã làm; không định danh mã, không hàng NetworkX |
| 31 | số trung gian ghi đè | không làm: bác bỏ (trang chạm trần; số ở ghi chú diễn giả) |
| 32 | `s02-09` cả thuật toán, số vòng | đã làm |
| 33 | `s02-11` hình ba ô | đã làm: bỏ bảng, giữ "Lời giải:" và "Kết luận:" |
| 34 | `cot-a` hàng tổng cột | đã làm (hình) |
| 35 | `s03-01` dải hình | đã làm; giữ dòng Trực quan |
| 36 | `s03-02` so với $2n+m$ | đã làm |
| 37 | `s03-02` việc mới | đã làm; không dải Nhắc lại |
| 38 | lượt bấm theo nhãn bước | đã làm: `s03-03`, `s03-08` |
| 39 | `s03-04` Bảo đảm | đã làm; thuật ngữ ngẫu nhiên theo cột ở đây; không hình |
| 40 | Bài tập 03.2 cuối mạch 3 | đã làm theo phương án mặc định: `s03-13`; lời giải gộp vào `s03-05` (27/30, không cần phương án lùi) |
| 41 | `s03-05` câu viết lại | đã làm câu viết lại, hình bẫy C, dải đường, "trung bình 5 bước" là nhãn hình, đánh thuế xuống ghi chú diễn giả; định nghĩa và tên $\beta$ ở `s03-06` vì `s03-05` đã gần trần (mục 12) |
| 42 | `ba-phan-f` thêm C cụt | đã làm; dòng thay số giữ bốn trang; Trực quan "nhận" |
| 43 | "thường chọn 0,85" | không làm: bác bỏ |
| 44 | $\beta=1$ trở lại MỘT-VÒNG-BÙ | đã làm (`s03-07`) |
| 45 | `s03-09` hình trước / sau | đã làm |
| 46 | `s03-10` chú giải, hình `co-l1` | đã làm; 86, 118 là nhãn giao điểm |
| 47 | `s03-11` $r^*\ge0$, "Duy nhất" qua co | đã làm; bỏ "(Bổ đề 03.14)"; phản ví dụ $\beta=1$ ở ghi chú diễn giả |
| 48 | `s03-12` | đã làm; câu nối sang mạch 4 ở lead `s04-00` |
| 49 | `s04-01` | đã làm: bỏ "$10^{-8}$", thêm dòng cột $j$; lý do bản ghi nút cụt ở `s04-07` |
| 50 | gộp `s04-01`, `s04-02` | không làm: bác bỏ; ghi bài tập của mạch 4 ở mục 0 điểm 10, mục 12 |
| 51 | chú giải `s04-02` | đã làm: "(1) mỗi bản ghi một bậc, mã nguồn theo thứ tự · (2) mỗi cạnh một mã đích" ($4(n+m)=48$) |
| 52 | `s04-03` hình ý tưởng | đã làm; giữ tiêu đề; bỏ dòng Nhắc lại |
| 53 | `s04-05` | đã làm |
| 54 | `s04-06` | đã làm: giữ lớp 3, dòng tổng; không dòng nối bất biến |
| 55 | "một vòng một công việc" một chỗ | đã làm: giữ ở `s04-07` |
| 56 | `s04-07` hậu quả có số | đã làm ($\tfrac65$; $c=\tfrac1{20}$, tổng $\tfrac45$), 40/40 |
| 57 | `s04-08` Bất biến | đã làm; không ô số khóa A |
| 58 | `s04-09` | đã làm; $1{,}32\cdot10^{11}$ ở hình `s04-10` |
| 59 | `s04-10` hình hai phần | đã làm |
| 60 | giả thiết $n$ cỡ $10^8$ | không làm: bác bỏ |
| 61 | `s05-01` câu ý tưởng, lưới có số | đã làm; $z_1$ là nhãn hình |
| 62 | `s05-02` listing đủ bước | đã làm; đề xuất sửa TL 03.26 ở mục 13 |
| 63 | chạy tay mạch 5 hai trang | đã làm theo phương án mặc định: `s05-03`, `s05-04` |
| 64 | `s05-05` (cũ `s05-04`) | đã làm: bỏ $T_{\text{map}}$, $W$, $P$, $w_{\max}$, $c_e$; định nghĩa $R$; giả sử $B_{\max}$ ở ghi chú diễn giả |
| 65 | `s05-06` câu lý do, hình | đã làm |
| 66 | `s05-07` viền, nhãn | đã làm; chữ ký giữ như ghi chú |
| 67 | `s05-08` bộ lớp | đã làm |
| 68 | `s05-09` Bất biến | đã làm |
| 69 | `s05-10` nhãn, "≤", cột $I$ | đã làm; $H_{k^2}\ge H_{\text{hàng}}$ ở ghi chú diễn giả; bỏ dòng câu hỏi đầu trang |
| 70 | gợi ý thành câu hỏi | không làm: bác bỏ (gợi ý trùng `exercises.md`) |
| 71 | bảng tổng kết theo bài toán | đã làm: `s06-01`, `s06-02` |
| 72 | `s06-03` | đã làm: câu hỏi nhắc lại, hình `mot-ty-trang-slide.svg`, $1{,}4\cdot10^{12}$; "có thể dừng sớm hơn" ở ghi chú diễn giả |
| 73 | 03.12(b) sang recitation | không làm: bác bỏ |
| 74 | `s06-04` | đã làm phần $k=2$ trỏ về `s05-03`, `s05-04` ở ghi chú diễn giả; gợi ý giữ như `exercises.md` |
| 75 | `s06-05` câu sai | đã làm câu sửa và fragment từng hàng; không thêm hình `luoi-k-1-2-4` vì trang có hình trần 30 mà trang đo 30 khi chưa có hình |
| 76 | câu 3 tự kiểm tra | đã làm (138 vòng) |
| 77 | lead `s06-00` | đã làm, đếm lại âm tiết |
| 78 | `s06-07` bảng bài tập | đã làm phần của G, gồm "(trên lớp)" cho 03.2 (`s03-13` giữ); không thêm câu hỏi ôn |
| 79 | "Chấm:" → "Nhầm lẫn dễ gặp:" | đã làm: `s07-02`, `s07-10` |

## 17. Phản hồi vòng 2

Nguồn: bảy báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..mach6}-2026-12-23-vong2.md`; bảng phân loại `scratchpad/lec03/phan-loai-sb-v2.md`; quyết định của điều phối viên: C1 (trang "Ý tưởng chứng minh:"/"Tính đúng:" có hình giữ trần 50, thêm hình cho `s03-11`, ngoại lệ `FIG30`), C2 (#69 theo mặc định), C3 (thêm `s04-11`, phần giảng 71). Làm mọi dòng "chấp nhận" và "yêu cầu sửa"; không làm dòng "bác bỏ". Mã trang không đổi; trang mới `s04-11`.

| # | Việc | Đã làm / lý do |
|---|---|---|
| 1 | câu hỏi mạch 1, trang trả lời mạch 4 | đã làm (bảng mục 1, mục 8) |
| 2 | Đầu ra `s01-11` | đã làm: "véc-tơ điểm sau một vòng", không tên mạch |
| 3 | `s03-12` | đã làm: $\Delta_{t+k}\le\beta^k\Delta_t$, Trực quan "quãng tới $r^*$", dòng bốn trang, Kết luận theo cận $2\beta^t$; rút chữ tới 40/40 |
| 4 | thời gian Map `s05-09` | đã làm: "hàng khối nặng nhất (tổng cạnh)" |
| 5 | Kết luận `s04-10` | đã làm: "chia cả $r$ lẫn các tổng"; dòng đầu rút gọn |
| 6 | nhãn hình `s04-10` | đã làm |
| 7 | nhãn hình `s03-10` | đã làm: "co đúng β", "× 0,4: nhanh hơn", "r² chạy tay", đường $0{,}85$, "mọi trang cụt: 1 vòng"; chú thích cận 2 chỉ bằng ký hiệu |
| 8 | `s01-12` | đã làm: câu ứng dụng GraphX, "cỡ 50 vòng" trên hình (số của MMDS), nhãn trục lưới, bỏ thanh "các cạnh", việc "kiểm lại" |
| 9 | $1{,}4\cdot10^{12}$ là $H$ | đã làm: nhãn "H × 118" trên hình `s06-03`, ghi chú diễn giả nói rõ |
| 10 | $L$ ở Đầu vào `s05-02` | đã làm |
| 11 | `s04-07` | đã làm: "C cụt thiếu nó"; "bản ghi A chia hai phần" xuống ghi chú diễn giả vì trang vượt 40; hàng 4 rút gọn (38/40) |
| 12 | việc `s04-07` | đã làm: điểm B $\tfrac4{15}$ |
| 13 | $83/96$ ở `s02-07` | đã làm theo phương án lùi: ghi "D, C, B, A"; mục 12 |
| 14 | hai thẻ trên hình `s01-06` | đã làm |
| 15 | hình `s01-10` | đã làm; bác nhãn "tính trên một máy" theo bảng phân loại |
| 16 | `s01-10` mặt trang | đã làm: bỏ dòng đường ống, Kết luận nối luận điểm ở bìa, $\tfrac5{16}$ hiện bằng fragment; `s01-10` thêm vào danh sách fragment (mục 2, mục 11) |
| 17 | `s01-07` | đã làm |
| 18 | nhãn bậc ra `s01-08` | đã làm |
| 19 | `s01-09` | đã làm: $z_{\mathrm B}$ lớp và fragment riêng, nhãn thứ hạng, Trực quan "cùng lúc" |
| 20 | cụm cột trước/sau `s01-09` | không làm: bác bỏ |
| 21 | giải nghĩa $16n$ ở `s01-11` | đã làm (39/40) |
| 22 | lead `s02-00` | đã làm: "Tìm điểm mà một vòng chia điểm giữ nguyên bằng cách lặp, …" (21 âm tiết), không mã trang |
| 23 | `s02-09` | đã làm: hàng trung bình, ô xấu nhất, "cỡ $10^{27}$", việc 100 vòng; không "mạch 3" |
| 24 | hình `s02-04` | đã làm |
| 25 | mặt `s02-04` | đã làm câu "mỗi trang giữ phần nó nhận"; giá trị $r^*$ ở đường đứt và ghi chú diễn giả; không nhãn "câu ở bìa" |
| 26 | `s02-06` | đã làm |
| 27 | `s02-11` | đã làm Kết luận, đường đứt, "dừng nhưng sai"; không thêm ô thứ tư; mục 8 sửa theo |
| 28 | ô đường `s03-09` | đã làm |
| 29 | `s02-03` | đã làm; câu "dòng 2 bỏ qua C" thành việc của `s02-05` |
| 30 | `s02-02` | đã làm: `\overset{(b)}{=}`, việc hàng D |
| 31 | dòng 4 `s02-05` | đã làm: 40 ký tự |
| 32 | việc có đáp án in sẵn | đã làm: `s02-01`, `s02-05`, `s02-08` |
| 33 | lead `s03-00` | đã làm, bỏ "của mạch 2" (20 âm tiết) |
| 34 | dải tình trạng | đã làm: `s03-05`, `s03-09` |
| 35 | nhãn năm bước, việc $\beta=0{,}85$ | đã làm |
| 36 | phá nhịp chẵn lẻ | đã làm bản M3 (hai hàng vị trí) |
| 37 | "không cụt: bù = 0" | đã làm |
| 38 | hình hai lần chạy `s03-11` | đã làm theo C1: `co-hai-lan-chay-slide.svg`, trần 50, ngoại lệ `FIG30` (mục 11); số kiểm bằng `Fraction` |
| 39 | dòng Có nghiệm `s03-11` | đã làm: ghi chú chứng minh theo đường $(\mathrm I-\beta\bar M)$ khả nghịch; nhãn ở legend (48/50) |
| 40 | lớp `pagerank-bon-trang-run` | đã làm |
| 41 | lớp `bu-c-cut-run` | đã làm |
| 42 | nhãn *đo thay đổi* ở ô $\Delta$ | đã làm: `s03-03`, `s03-08` |
| 43 | Nhắc lại ở `s03-07` | đã làm (38/40) |
| 44 | chi phí ở trang mã giả | đã làm: mục 12 |
| 45 | `s03-01` | đã làm |
| 46 | tổng cột C cụt | đã làm |
| 47 | việc `s03-07` | đã làm |
| 48 | nhãn ô bẫy C `s03-09` | đã làm |
| 49 | Trực quan `s03-10` | đã làm |
| 50 | nhãn "X: nút cụt" | đã làm |
| 51 | ghi chú diễn giả `s03-04`, `s03-11` | đã làm, gọi bằng tên hình |
| 52 | lead thành câu hỏi | không làm: bác bỏ |
| 53 | thanh véc-tơ $r$ `s04-02` | đã làm |
| 54 | hình `s04-03` | đã làm |
| 55 | hàng thứ tư `s04-03` | đã làm phương án lùi: "δ tính trước" là nhãn hình (trang 29/30) |
| 56 | "▷ phần chung" | đã làm |
| 57 | lớp `s04-05` | đã làm |
| 58 | lớp gom và hoàn tất `s04-06` | đã làm: bộ lớp thành `-run-0..5` |
| 59 | `s04-08` | đã làm; mệnh đề và bất biến rút gọn tới 50/50 |
| 60 | `s04-09` | đã làm: thêm hai tác vụ 96, bỏ bốn tác vụ (thành bài tập `s04-11`); trường hợp trung bình ở ghi chú diễn giả; giữ `\tD` vì thanh $H$ ở `s04-10` cùng màu `term-d` |
| 61 | Kết luận `s05-10` | đã làm |
| 62 | nhãn `s05-01` | đã làm |
| 63 | `s05-02` | đã làm: lời gọi MAP-KHỐI đầy đủ; dòng Reduce giữ REDUCE-HOÀN-TẤT vì tên này có trong TL 03.21 của ghi chú; mọi dòng ≤ 40 ký tự |
| 64 | việc `s05-02` | đã làm |
| 65 | lời giải `s05-03` | đã làm; số xuống ghi chú diễn giả |
| 66 | lưới hiện dần `s05-03` | đã làm: bộ lớp `lap-khoi-run-0..4`; bản ghi vào ô lưới, bỏ bảng và dòng $k=2$ (30/30) |
| 67 | `s05-04` | đã làm |
| 68 | `s05-05` | đã làm, "như một vòng MapReduce" (50/50) |
| 69 | tiêu đề `s05-05` (C2) | giữ "Tính đúng:" theo mặc định: `deck_lint.py` không có biểu thức trần 50 nào, và NT-DSFA-16 c gọi tên "Tính đúng: …" |
| 70 | ngoại lệ MAP-HÀNG-KHỐI | đã làm: mục Quyết định `s05-07`, mục 12; "▷ gộp" ở dòng 7 |
| 71 | `s05-08` | đã làm (29/30): ngăn $r$ có giá trị, tác vụ 2 ở fragment riêng |
| 72 | Bất biến `s05-09` | đã làm (50/50); phép toán theo dòng ở ghi chú diễn giả |
| 73 | hình `s05-10` | đã làm |
| 74 | bảng `s05-10` | đã làm: chuyển vị, thêm bốn hàng (58/60) |
| 75 | `s06-02` | đã làm: giữ bốn cột P4 (cột chi phí ghi "Chi phí" như P4); "làm gì" trong ô Thuật toán; "đổi lại" thay "như trên"; $B_{\max}$ ở dòng Mô hình; $\beta z+c$; ô công thức thành $F(r)_i=\beta z_i+c$ cho vừa trần (60/60) |
| 76 | `s06-01` | đã làm phương án lùi: ý tưởng chỉ ở hàng PageRank ("$1-\beta$: nhảy bất kỳ"), ô Bảo đảm "duy nhất; bẫy C giữ 64%"; ý tưởng hai hàng kia làm trang vượt 60 |
| 77 | `s06-03` | đã làm: câu hỏi đủ hai vế, ba lớp hình theo ba fragment (`mot-ty-trang-run-0..2`), ba dòng trả lời xuống hình và ghi chú diễn giả (25/30) |
| 78 | hình lưới `s06-05` | đã làm, Kết luận mới (28/30) |
| 79 | Nhắc lại ở `s06-04` | không làm: bác bỏ |
| 80 | câu 2 tự kiểm tra | đã làm: bẫy C không dịch chuyển (lời giải: C tiến về 1); mục tiêu của trang thành 3, 4, 5 |
| 81 | "118" bằng chữ số | đã làm |
| 82 | dòng Bài 04 | đã làm; cột Mục chỉ ghi số mục cho vừa trần (58/60) |
| 83 | bản đồ hai cột ở `s01-11` | không làm: bác bỏ |
| C3 | trang bài tập cuối mạch 4 | đã làm: `s04-11` "Bài tập: bốn tác vụ, mỗi tác vụ một bản ghi", đề nguyên văn câu hỏi tự kiểm tra 2 của mục 4 trong ghi chú, lời giải ($I=176$, $H=144$) ở ghi chú diễn giả; mục 0, 1, 7, 9, 10, 12 sửa theo |

## 18. Phản hồi vòng 3

Nguồn: bảy báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md` (toàn bài, mạch 1–6). Lượt sửa cuối, không rà lại: làm đề xuất sửa lỗi nội dung hay số và đề xuất trình bày không thêm trang, không vượt trần (đo bằng `chk-sb-dem2.py`), không đổi cấu trúc mạch; ưu tiên mạch 6. Đề xuất cấu trúc và đề xuất lệch ghi chú ở mục 19. "Đ" là số đề xuất của báo cáo toàn bài.

| # | Việc (báo cáo) | Đã làm / lý do |
|---|---|---|
| 1 | `s06-00`: "điểm" hai nghĩa trong lead (mạch 6) | đã làm: "PageRank là véc-tơ điểm duy nhất mà một vòng giữ nguyên; …" (25 âm tiết) |
| 2 | `s06-01`: ý tưởng cho hàng phép lặp và hàng bù; "hỏng ra sao"; "bất biến", "dừng theo $\tau$" (mạch 6) | đã làm: "(cộng $r_j/d_j$)", "(chia đều $\delta$)", "rò (cụt), hút (bẫy), dao động (chu kỳ)"; "nhảy bất kỳ" rút thành "nhảy" để giữ trần 60 (đo 59). Không làm ngoặc nhãn chữ trong công thức $F$: NT26 cấm tiếng Việt trong `\text{}` |
| 3 | `s06-02`: nội dung đúng cột P4; hai ô "như trên"; $z$, $c$ chưa có nghĩa; bước Map bị xóa; "$\delta$ tính trước" (mạch 6, ưu tiên 1) | đã làm: cột Đầu vào bằng ký hiệu; cái giá ("đọc $r$ $k$ lần", "chỉ $k$ tác vụ") sang cột Chi phí; $16n+B_{\text{buf}}>B_{\max}$ nói lý do bỏ MapReduce; công thức có $\underbrace{\cdot}_{z_i}$ và $c$; bước Map ở ghi chú diễn giả; đo 60/60 |
| 4 | `s06-03`: nhãn còn thiếu ở ba lớp hình; thanh MapReduce vượt vạch; thang (mạch 6) | đã làm: "β = 4/5", "÷ 3", "tỷ lệ thời gian", "β = 0,85", "≤ 2: xa nhất", "mọi đồ thị", "Δ ≤ τ: dừng", thanh MapReduce viền đứt, "k ≥ 4,1 nên 5", "H = 1,2·10¹⁰"; lớp 2 trục tuyến tính |
| 5 | `s06-04`: dòng nối ngoài đề (mạch 6) | đã làm: "**Nhắc lại:** $R$ là số bản ghi khối, $S_{\text{blocks}}=8R+4m$" (đo 56/60); vế "$k=2$ là bốn khối" bỏ vì đã ở ghi chú diễn giả |
| 6 | `s06-05`: hình đếm được $R$, $q$; Kết luận nêu bài học (mạch 6) | đã làm: ngoặc bản ghi, thẻ cặp, "khối chéo: cặp (i, 0)"; Kết luận "tăng $k$: hai cách cùng bộ nhớ và $I$; $H$ hàng khối giữ $12n$, $k^2$ khối tăng tới $12(n+m)$" |
| 7 | `s01-06`: thẻ không có phán quyết, "tự chép"; mục tiêu 1 không khớp (mạch 1) | đã làm: ✗/✓, "tự viết"; mục tiêu 2, mục 7 cập nhật |
| 8 | `s01-07`: nhãn "vào: 2" lộ việc đếm (mạch 1) | đã làm: đồ thị trơn lúc đầu, Kết luận ở fragment riêng; ghi chú diễn giả nêu $(1-\beta)/n$ cho trang giả |
| 9 | `s01-09`: "hạng 1" đặt sớm; "điểm mới"; đề mục lớp (mạch 1) | đã làm (lỗi nội dung: thứ hạng chỉ biết khi đủ bốn điểm) |
| 10 | `s01-10`: tiêu đề, thứ tự fragment, "còn đổi", nhãn "không theo truy vấn" (Đ10, mạch 1) | đã làm |
| 11 | `s01-12`: "cỡ 50 vòng" gắn sai thanh; ô và byte khác đơn vị; "đọc dần"; "$16n$" (mạch 1, ưu tiên 1) | đã làm (lỗi gán nguồn và đơn vị); đo 29/30 |
| 12 | Trường "Ghi chú diễn giả" cho mạch 1, mạch 5 (mạch 1, mạch 5) | không cần: mọi trang của hai mạch đã có trường này (kiểm lại `s01-01` … `s01-12`, `s05-03`, `s05-05`, `s05-10`) |
| 13 | `s02-06`: quy luật $\Delta$, việc vòng 3, ba lượt bấm, ngoặc "B = C = D" (mạch 2) | đã làm; tiêu đề cột hai dòng (tùy chọn) không làm |
| 14 | `s02-07`: "theo hàng" (mạch 2) | đã làm; bù chữ ở hàng "đồ thị", "kiểm tổng" (40/40) |
| 15 | `s02-08`: ký hiệu $\Delta_t$ (mạch 2) | đã làm theo cách không tốn chữ: $\Delta_t=\lVert r^{t+1}-r^t\rVert_1=0$ trong Mệnh đề |
| 16 | `s02-09`: số phép toán ở mọi ô; dòng một tỷ trang (mạch 2) | đã làm; "(hai véc-tơ" rút để giữ 59/60 |
| 17 | `s02-11`: "có, nếu", ƯCLN (mạch 2, Đ11) | đã làm: "có, khi … ước chung lớn nhất độ dài chu trình bằng 1". Dải đối chứng trên hình không làm: vòng 2 đã quyết không thêm ô; mục 19 |
| 18 | `s02-01`, `s02-03`, `s02-04`: việc của sinh viên, câu diễn giải $r^*$ (mạch 2, Đ6) | đã làm: hàng A tổng $\tfrac32$; dự đoán bẫy C; kiểm hàng A của $r^*$; "điểm mỗi trang bằng phần nó nhận". Bỏ $r^2$ trên hình `s02-04` không làm: sửa việc ở `s02-06` thay (phương án của báo cáo) |
| 19 | `s03-03`: "còn 3/4", "không bù", dòng kiểm giới hạn (mạch 3) | đã làm (24/30) |
| 20 | `s03-05`: hình quá tải, thiếu $\beta$, thiếu chỉ số bước (mạch 3, Đ9a) | đã làm: bỏ ô đồ thị đường nhỏ, thêm "β = 4/5", hàng chỉ số bước, nhãn hai hàng vị trí, "tới 1". Giữ dải năm bước (Đ9a đề nghị bỏ): nó mang ý "≈ 1 lần mỗi 5 bước"; Đ9b ở mục 19 |
| 21 | `s03-06`, `s03-09`: trùng hợp $r^1$ trên C cụt (mạch 3) | đã làm: nhóm "C cụt: vòng 1", ghi chú diễn giả hai trang; nhãn "r* ≠ giới hạn bù" không thêm vì ô C cụt của `s03-09` không có đường $r^*$ |
| 22 | `s03-08`: cột $\beta z+c$, "giữ 4/5, nộp 1/5", hộp quỹ (mạch 3) | đã làm (14/30) |
| 23 | `s03-09`: nhãn "× 4/5 mỗi vòng" (mạch 3) | đã làm |
| 24 | `s03-10`: điểm "mọi trang cụt" trên trục log (sai số 0) (mạch 3) | đã làm: thẻ "tốt nhất: 1 vòng" ngoài khung. Câu Trực quan giữ như trang, mục 4 sửa theo trang (Đ11). Nhãn "xấu nhất", "thường gặp", "0,85: thường dùng" không thêm: cần nguồn trên mặt trang; ghi chú diễn giả `s03-12` nêu cỡ 50 vòng trên web và giá trị mặc định |
| 25 | `s03-11`: lập luận vòng ở gạch cuối; hình ba cột, ô "trái dấu: triệt" (mạch 3) | đã làm (lỗi thứ tự lập luận); đo 50/50 nên không chèn "$v=\beta\bar Mv$ nên"; số mới kiểm tay: $F(x^0)=(\tfrac1{15},\tfrac{13}{15},\tfrac1{15})$, $F(y^0)=u$, vòng 2 $(\tfrac{31}{75},\tfrac{13}{75},\tfrac{31}{75})$, $(\tfrac15,\tfrac35,\tfrac15)$, khoảng cách $\tfrac{64}{75}$ |
| 26 | `s03-12`: lý do của công thức $\Delta$, $\varepsilon$ trên trang, thời gian của PAGERANK (mạch 3, Đ4) | đã làm: $\Delta_{t+1}=\lVert F(r^{t+1})-F(r^t)\rVert_1\le\beta\Delta_t$; $\tau$ thành công thức; Kết luận "tới 118 vòng theo cận $2\beta^t$, mỗi vòng $4n+m$" (40/40) |
| 27 | `s03-00`: "đúng một" (mạch 3) | đã làm |
| 28 | `s04-02`: nhãn "giả thiết: giữ cả r", "L: chia, đọc dần" (mạch 4) | đã làm. Chú giải "mã nguồn không lưu" (Đ3) không đổi: chú giải hiện có "mã nguồn theo thứ tự" nói cùng ý |
| 29 | `s04-03`: ô lý do trống; vì sao $\delta$ tính trước (mạch 4) | đã làm |
| 30 | `s04-06`: lớp 5 lộ đáp án; mô tả fragment 0 (mạch 4) | đã làm: bỏ lớp 5, bộ hình còn `run-0..4`; `s04-05` sửa "lớp 0–3" |
| 31 | `s04-07`: kịch bản cho $\tfrac65$ (Đ1, mạch 4) | đã làm: "A tách hai phần: gửi $\tfrac12$, tổng $\tfrac65$"; số kiểm: $z$ tổng $\tfrac54$, $\tfrac45\cdot\tfrac54+\tfrac15=\tfrac65$ |
| 32 | `s04-09`: tốt nhất, xấu nhất (Đ8); tách 12 byte; trung bình (mạch 4) | đã làm Đ8 (58/60); "12 = 4 + 8" đã ở ghi chú diễn giả, thêm lên trang thì vượt 60; trung bình ghi ở mục 12 |
| 33 | `s04-10`: điều kiện $16n$ sai, phải là mảng tổng $8n$; nhãn "nếu bỏ Combine"; trường Bước (mạch 4) | đã làm (lỗi nội dung) |
| 34 | `s04-11`: đề chép nguyên văn (NOTECOPY), thiếu vế hỏi (mạch 4) | đã làm |
| 35 | `s05-01`: "rời nhau"; nhãn trùng; thẻ "từ M₁₁", "từ M₁₂" (mạch 5) | đã làm (30/30). Nhãn "ô hàng a, cột b" (Đ11) không thêm: hình vừa bớt nhãn, "hàng: đích", "cột: nguồn" đã có |
| 36 | `s05-02`: "▷ phát cặp" đứng riêng (mạch 5) | đã làm |
| 37 | `s05-03`: nhãn phương án lẫn với trang A, B, C; lớp 1 lộ đáp án (mạch 5) | đã làm: phương án bằng số, ô bậc trống tới lớp 5 (`lap-khoi-run-0..5`) |
| 38 | `s05-04`: $\delta=0$; tốt nhất, xấu nhất của số cặp; số trùng giữa bảng và hình (mạch 5) | đã làm |
| 39 | `s05-05`: $k=5$ dùng trước khi suy ra; $R$, $B_{\text{buf}}$; việc lộ đáp án (mạch 5) | đã làm: hàng "chọn $k$" lên đầu, "$R$: số bản ghi", "đệm $10^8$", việc với $k=10$; câu tính đúng rút để giữ 49/50, kết luận "trả $F(r)$" ở ghi chú diễn giả. "ghi mã nguồn" (Đ3) không thêm: trần 50 |
| 40 | `s05-06`: thẻ "từ M₁₁", "từ M₁₂", "đã cộng" (mạch 5) | đã làm |
| 41 | `s05-09`: nguồn của $3n+m$ (Đ2, mạch 5) | đã làm, trong KaTeX |
| 42 | `s05-10`: Kết luận nêu cái được; ô MapReduce (mạch 5) | đã làm (55/60). Khoảng tải tác vụ nặng nhất, bỏ hàng (Đ9): mục 19 |
| 43 | `s05-08` dòng cuối; `s05-11` gợi ý dạng câu hỏi (mạch 5) | không làm: `s05-08` chỉ đổi lời, ý "số cạnh đo thời gian" đứng ở `s05-09`; gợi ý của `s05-11` giữ như `exercises.md` |
| 44 | Sổ sách: mục 0 điểm 5, 8; mục 1 mạch 3, 4; mục 4 (Trực quan, dòng thay số, số đếm listing); mục 5; FIG30 của `s03-13`, `s05-10`, `s07-03`, `s07-08` (toàn bài §6, mạch 1, 3, 5) | đã làm: mục 0, 1, 4, 5, 7, 10, 11; trường "Số đếm" của `s07-01`, `s07-03` |
| 45 | Lead dạng câu hỏi `s02-00`, `s04-00`, `s05-00` (mạch 2, 4, 5) | không làm: NT12 đòi dòng dẫn là câu trần thuật; `s02-00` sửa chữ "điểm" hai nghĩa. Mục 19 |
| 46 | Mã giả gọi lại có tham số hàm con (Đ7); COMBINE-CỘNG có tên (mạch 4); hình bất biến `s04-08` (mạch 4); tách `s03-05` (Đ9b) | không làm: lệch ghi chú hay đổi cấu trúc, trần; mục 19 |
| 47 | `s04-09` tô `\tD` khi $H$ chỉ có một biểu diễn trên trang (toàn bài §6) | giữ theo mục 0 điểm 13; mục 19 |

Đo sau lượt sửa: 65 trang giảng, trung vị 29; cả deck 75 trang, trung vị 29; 0 trang vượt trần quy tắc; số trang giữ 71 + 11.

## 19. Đề xuất vòng 3 chưa làm

Các đề xuất dưới đây đổi cấu trúc, đổi số trang, lệch ghi chú hay đụng quy tắc, nên chờ tác giả.

| # | Đề xuất (báo cáo) | Trang | Vì sao chưa làm |
|---|---|---|---|
| 1 | LẶP-LŨY-THỪA nhận hàm con làm tham số: chữ ký `LẶP-LŨY-THỪA(G, τ, K, VÒNG)`; MỘT-VÒNG-BÙ và PAGERANK chỉ đổi đối số; khớp `lap_luy_thua(..., mot_vong=...)` của gói (Đ7) | `s02-05`, `s03-02`, `s03-07` | TL 03.6, 03.12 của ghi chú gọi cứng MỘT-VÒNG; listing phải khớp ghi chú (P1, GC29). Cần sửa ghi chú trước (đề xuất sửa ghi chú kèm theo) |
| 2 | Thủ tục COMBINE-CỘNG có tên, hai dòng, khớp `combine_cong` (mạch 4) | `s04-04` | TL 03.21 không đặt tên Combine; thêm thủ tục là lệch ghi chú |
| 3 | Hình bất biến `bat-bien-slide.svg` (ba cột phát cặp, gộp, Reduce; dải "tổng giữ 3/8"; hàng "trang X: không ai trỏ") (mạch 4) | `s04-08` | trang 50 chữ; thêm hình thì trần hình 30 áp vào, cần ngoại lệ FIG30 mới như `s03-11` (quyết định C1) |
| 4 | Tách `s03-05` thành hai trang: lời giải câu hỏi mạch 3, và trang mới "Đôi khi người lướt dịch chuyển tới trang bất kỳ" (Đ9b) | `s03-05` | thêm trang (72/72, hết dự phòng); vòng 3 đã bớt một mảng hình; làm nếu bản vẽ ở 390 px đọc không được |
| 5 | Bảng so sánh: bỏ hàng "một tỷ trang" (hình mang) và hàng "phép toán" (ba ô như nhau); thêm khoảng tải "cạnh của tác vụ nặng nhất" $[m/P_{\text{Map}},m]$, $[m/k^2,m]$, $[m/k,m]$ (Đ9, mạch 5) | `s05-10` | đổi nội dung bảng so sánh của câu hỏi mạch 5; thêm khoảng làm trang chạm trần 60 |
| 6 | Dòng dẫn dạng câu hỏi của mạch (mạch 2, 4, 5) | `s02-00`, `s04-00`, `s05-00` | NT12: dòng dẫn là câu trần thuật; cần tác giả đổi quy tắc nếu muốn |
| 7 | Dải đối chứng trên hình: bốn trang thu nhỏ, chu trình dài 2 và 3, "ước chung: 1", "lệch × (−1/2)" (mạch 2) | `s02-11` | vòng 2 đã quyết không thêm ô đối chứng; hình ba ô đã dày |
| 8 | Nhãn "xấu nhất", "thường gặp", "0,85: thường dùng" trên hình (mạch 3) | `s03-10` | nhãn nêu nhận định không có nguồn trên mặt trang (VP1); đường đồ thị đường đạt tốc độ $\beta$ nhưng không phải trường hợp xấu nhất của cận |
| 9 | Tiêu đề "Tính đúng:" khi phần lớn trang là chi phí và chọn $k$ (toàn bài) | `s05-05` | quyết định C2; đổi tiêu đề cần thêm biểu thức trần 50 cho `deck_lint.py` |
| 10 | Màu `\tD` cho $H$ trên `s04-09`, nơi $H$ chỉ có một biểu diễn (toàn bài §6) | `s04-09` | mục 0 điểm 13 tính bảng hai cột là biểu diễn thứ hai; nếu tác giả đọc NT32 chặt hơn, bỏ `\tD` ở trang này |
