# Storyboard Bài 02 — Mô hình tính toán MapReduce (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 02 (deck 102 trang, bản 2026-11-13; còn trong lịch sử git, commit 32cab74). Deck dựng lại toàn bộ, `data-slide-id` mới (NT-DSFA-16 g); hình và ý của deck cũ chỉ để tham khảo.

- **Deck:** `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` (giữ tên tệp, NT-DSFA-16 g; viết lại toàn bộ).
- **Nguồn nội dung (P1):** `materials/lec-02/lecture-note.md` (bản công bố 0882624); `materials/lec-02/exercises.md` (Bài tập 02.6–02.14, bản 33ea063); gói thực hành `materials/lec-02/code/` (`mapreduce_mo_phong.py`, `dem_tu.py`, `ma_tran_vec_to.py`, `nhan_ma_tran.py`, `mapper.py`, `reducer.py`, `check_practice.py`). Sách: Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), viết tắt MMDS; Dean và Ghemawat (2004), viết tắt DG04. Khi ghi chú khác dàn ý, dùng ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md`: NT-DSFA-14 (trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"), NT-DSFA-16 (a) 72 + 14 trang, (c) trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết, (d) ba bài toán thì ba cặp mạch, tối đa tám mạch, NT-DSFA-6 (ghi công MMDS), -7, -8, -10, -12, VP-DSFA-1, -3, -4, -8, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-02/outline.md` §0, §2.4 (ứng dụng), §4.3 (mạch), §5 (thuật ngữ), §6.1 (mục tiêu), §7.3 (hình), §11.4 (recitation). Chỗ lệch ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`; bản 1 và hai bản sửa theo phân loại vòng 1 `lec02/phan-loai-sb-v1.md`, vòng 2 `lec02/phan-loai-sb-v2.md`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại bằng gói mã (mục 9).

## 0. Tóm tắt quyết định

1. **Tám mạch theo bố cục NT-DSFA-14 cho ba bài toán** (NT-DSFA-16 d), cộng phần recitation. Tên trên deck là cụm danh từ ngắn, trùng giữa trang tiêu đề mạch và mục "Nội dung": 1 Ba bài toán trên nhiều máy; 2 Đếm từ bằng MapReduce; 3 Hàm Combine và trạng thái gộp; 4 Nhân ma trận–véc-tơ theo hàng; 5 Chia dải véc-tơ; 6 Nhân hai ma trận theo ô; 7 Nhóm hàng–cột và khối vuông; 8 Tổng kết; 9 Bài tập trên lớp. Ánh xạ sang tên mục `##` của ghi chú ở mục 1 (quyết định của điều phối viên, vòng 1 #7).
2. **Số trang: 72 + 14, đúng trần NT-DSFA-16 (a).** Mạch 1: 11; mạch 2: 12; mạch 3: 10; mạch 4: 8; mạch 5: 5; mạch 6: 7; mạch 7: 11; mạch 8: 8 (kể trang tiêu đề mạch); recitation 14. Vòng 1: mạch 2 gộp hai trang ý tưởng thành một (`s02-02`) và tách trang thời gian pha thành hai (`s02-09`, `s02-10`); mạch 4 đổi trang cài đặt thành trang tính đúng, trang chi phí riêng có hình; mạch 6 xếp lại theo thứ tự ý tưởng → mã giả → chạy tay → tính đúng → chi phí; mạch 7 đổi trang chi phí nhóm hàng–cột thành trang chạy tay có chi phí.
3. **Bài toán, thuật toán chính, cải tiến:**
   - đếm từ: thuật toán chính CÔNG-VIỆC-MAPREDUCE (CHIA-ĐẦU-VÀO, CHẠY-MAP, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE) với MAP-ĐẾM-TỪ, REDUCE-CỘNG, vòng đầy đủ; cải tiến: CHẠY-MAP-CÓ-COMBINE và trung bình cộng bằng trạng thái tổng–số lượng (MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH), vòng ngắn có chạy tay;
   - nhân ma trận–véc-tơ: thuật toán chính NHÂN-MA-TRẬN-VÉC-TƠ (MAP-TÍCH), vòng đầy đủ có trang tính đúng `s04-05`; cải tiến NHÂN-THEO-DẢI (CHIA-DẢI), vòng ngắn có chạy tay;
   - nhân hai ma trận: thuật toán chính NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC (MAP-NHÂN-BẢN, REDUCE-TÍCH-VÔ-HƯỚNG), vòng đầy đủ có trang tính đúng `s06-04`; hai cải tiến NHÂN-MA-TRẬN-THEO-NHÓM (MAP-THEO-NHÓM, REDUCE-KHỐI) và NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC (MAP-KHỐI-VUÔNG, REDUCE-TỔNG-BỘ-PHẬN, MAP-ĐỒNG-NHẤT), cả hai có chạy tay; cận dưới $\rho\ge2N^2/q$ (Nhận xét 02.39) có trang ý tưởng chứng minh `s07-04`, bước cuối là Bài tập 02.5 (`s07-10`).
4. **Listing (NT-DSFA-14 bước 6):** chín trang listing (mục 4.1), tên thủ tục và chữ ký trùng khối thuật toán của ghi chú (GC29): CÔNG-VIỆC-MAPREDUCE giữ sáu tham số; lời gọi có Combine dùng chú thích `▷ có Combine: COMBINE là …` như ghi chú; không đặt thêm thủ tục mới. Dòng nối của một bước không đánh số. Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, không thu cỡ chữ; chú thích `▷ …` mang nhãn bước in nghiêng của ghi chú.
5. **Trang chạy tay (▶), tám trang:** `s02-05`, `s03-03`, `s03-09`, `s04-04`, `s05-03`, `s06-03`, `s07-03`, `s07-07`; mỗi trang ngay sau listing của nó, mang `data-handrun="true"`; dữ liệu chỉ lấy từ ghi chú. Bốn trang dùng hình xếp lớp `figure.handrun-stack` (bốn lớp SVG): `s02-05`, `s03-03`, `s05-03`, `s06-03`.
6. **Fragment ngoài trang ▶** (NT-DSFA-16 c): `s01-10` (mạch mở đầu), `s08-03`, `s08-04` (Tổng kết). Ngoại lệ `STRUCT` ở mục 11.
7. **Cài đặt (bước 7), không mã và không tên tệp trên mặt trang:** trang `s02-06` (dãy chứ không tập; $h$ là tham số, bản mô phỏng dùng CRC-32; Hadoop Streaming); dòng "**Lưu ý:**" ở `s04-03` (trước chạy tay `s04-04`) và dòng *chạy Map* "mỗi tác vụ một khối" ở `s04-04`; dòng "**Lưu ý:**" ở `s06-02` (trước chạy tay `s06-03`; hai chỗ cài đặt trước chạy tay, ngoại lệ ở mục 11). Điểm cài đặt của Combine ở ghi chú diễn giả `s03-05`, `s03-08`.
8. **Ứng dụng (bước 3) và giới hạn tài nguyên (bước 1):** bảng so sánh `s01-11` (Bài toán · Số hạng ở · Góp vào · Giới hạn · Hệ thống), nguồn ở ghi chú diễn giả.
9. **Câu hỏi của mạch (NT33), mỗi mạch một, trả lời trên mặt trang:** bảng ở mục 8.
10. **Bài tập cuối mạch (bước 10):** 02.1 (`s02-11`), 02.2 (`s04-07`), 02.4 (`s06-06`), 02.5 (`s07-10`), có "Lời giải:" trên mặt trang; phép tính của 02.3 (trên lớp) nằm trên `s05-04`. Mạch 3 không có bài tập cuối mạch: recitation 02.6, 02.7 đảm nhận, câu kiểm ở fragment `s03-09` (mặc định C3, ngoại lệ ở mục 11). Bài tập tổng hợp: 02.14(b)(c) (`s08-04`). Recitation: 02.6, 02.7, 02.8, 02.9 (14 trang, chốt ở vòng 1 #71).
11. **VP-DSFA-10:** tên tiếng Việt đứng trước; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3), không trong tiêu đề.
12. **Hình:** 21 hình mới `*-slide.svg` (33 tệp: bốn hình xếp lớp bốn lớp), mục 5; chưa vẽ. Mọi mạch nội dung có ít nhất một hình (NT29). Nhãn hình trong storyboard viết trong «…» (chữ trong SVG, ≤ 5 âm tiết, không tính vào số đếm); chữ trong "…" là chữ HTML của mặt trang.
13. **Mật độ (đo bằng bộ đếm của cổng `lec02/chk-sb-dem.py`):** 77 trang được đếm, trung vị 30, 40 trang ≤ 30, không trang nào vượt trần quy tắc (mục 10). Không ngoại lệ `SYLL60` (trần không có ngoại lệ từ 2026-12-19).
14. **Màu (NT32):** `\tA` cho $I$, `\tB` cho $H$, `\tC` cho $\rho$, `\tD` cho $q$; chỉ tô ở trang có biểu diễn thứ hai của cùng đại lượng.
15. **Rà soát:** cổng NT và chín báo cáo vòng 1 đã xử lý theo bảng phân loại của điều phối viên (mục 15 "Phản hồi vòng 1"); vòng 2 (66 dòng, ba câu C1–C3 theo mặc định) ở mục 16 "Phản hồi vòng 2"; vòng 3 (cuối, chín báo cáo) chỉ sửa nội dung, số, nhãn, câu khẳng định, ở mục 17 "Phản hồi vòng 3"; đề xuất cấu trúc của vòng 3 chờ tác giả ở mục 18 "Đề xuất vòng 3 chưa làm".

## 1. Bảng mạch

| Mạch | Tên trên deck (trang tiêu đề và "Nội dung") | Tên mục `##` của ghi chú | Loại | Chức năng | Đầu vào | Đầu ra | `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Ba bài toán trên nhiều máy | 1. Ba bài toán trên dữ liệu nằm ở nhiều máy (cùng Mở đầu, Mục tiêu, Tiên quyết) | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; cụm máy, $C=I+H$; ba bài toán; so sánh và ứng dụng | Bài 01 (lượt quét, hàm băm) | ba bài toán; $C=I+H$; hai văn bản, ma trận $4\times4$, hai ma trận $2\times2$ | `topic-01` | — (bìa `s01-01`) | 11 | 15 | $b_{21}$ góp vào ô nào (`s01-10`) / fragment `s01-10` |
| 2 | Đếm từ bằng MapReduce | 2. Đếm từ bằng một công việc MapReduce | thuật toán | Bổ đề 02.7; ý tưởng có hình; hai trang listing; chạy tay; cài đặt; tính đúng; chi phí; thời gian pha; lệch tải; Bài tập 02.1 | hai văn bản | CÔNG-VIỆC-MAPREDUCE; MĐ 02.13; $C=5+5$; $T_P=(n/P+P-2)\tau$ | `topic-02` | `s02-00` | 12 | 25 | REDUCE được gọi mấy lần (`s02-05` ▶) / fragment 5 |
| 3 | Hàm Combine và trạng thái gộp | 3. Gộp cục bộ: hàm Combine và trạng thái gộp | thuật toán (cải tiến) | Combine: giới hạn, ý tưởng, listing, chạy tay, tính đúng, lượng trung gian; trung bình cục bộ sai; trạng thái tổng–số lượng, listing, chạy tay | $H=\sum\ell_i$; tác vụ Map 1 gửi (mèo, 1) hai lần | $H$: 5 còn 4; $(6,2)\oplus(9,1)=(15,3)$, $\mu=5$ | `topic-03` | `s03-00` | 10 | 20 | trung bình cục bộ: Reduce trả gì (`s03-06`) / `s03-07` |
| 4 | Nhân ma trận–véc-tơ theo hàng | 4. Nhân ma trận–véc-tơ theo hàng | thuật toán | tính chất và chọn khóa; khóa hàng; listing có lưu ý cài đặt; chạy tay; tính đúng; chi phí; Bài tập 02.2 | ma trận $4\times4$ | $I=n+mN$: 32; $H$: 16 còn 8; bộ nhớ $N$ | `topic-04` | `s04-00` | 8 | 12 | khóa nào gom đủ $y_4$ (`s04-01`) / `s04-02` |
| 5 | Chia dải véc-tơ | 5. Chia dải khi véc-tơ không vừa bộ nhớ | thuật toán (cải tiến) | giới hạn 8 TB, ý tưởng, listing có dòng tính đúng, chạy tay, chi phí | $v$ 8 TB, bộ nhớ 64 GB | $I=n+mN/\beta$: 24; $\beta\ge125$; $H$ có Combine không giảm | `topic-05` | `s05-00` | 5 | 8 | $\beta=2$: bốn tác vụ đọc bao nhiêu số ($I$) (`s05-03` ▶) / fragment 5 |
| 6 | Nhân hai ma trận theo ô | 6. Nhân hai ma trận bằng một công việc | thuật toán | tính chất và khóa là ô; listing có lưu ý cài đặt; chạy tay; tính đúng; $q$, $\rho$ và chi phí; Bài tập 02.4 | hai ma trận $2\times2$ | $\rho=N$, $q=2N$, $H=2N^3$ | `topic-06` | `s06-00` | 7 | 12 | cấp 2: Map phát mấy cặp (`s06-01`) / fragment 1 `s06-03` |
| 7 | Nhóm hàng–cột và khối vuông | 7. Nhóm hàng–nhóm cột và hai công việc với khối vuông | thuật toán (cải tiến) | nhóm hàng–cột: ý tưởng, listing, chạy tay có chi phí, cận dưới; khối vuông: ý tưởng, listing, chạy tay, chi phí; đồ thị so sánh; Bài tập 02.5 | $H=2\cdot10^9$ ở $q=2N$ | $H=4N^4/q$; $\rho\ge2N^2/q$; $3\sqrt2N^3/\sqrt q$ | `topic-07` | `s07-00` | 11 | 20 | cùng $q$, hai công việc hơn khi nào (`s07-08`) / `s07-09` |
| 8 | Tổng kết | Tóm tắt chương; câu hỏi ôn cuối chương | tổng kết | hai bảng tổng kết; vấn đề trung tâm; bài tập tổng hợp 02.14(b)(c); câu hỏi tự kiểm tra; bài tập về nhà; tài liệu tham khảo | đầu ra mạch 2–7 | khóa, giả thiết, lượng đọc và gửi của ba bài toán | — | `s08-00` | 8 | 8 | ba thuật toán nhân hai ma trận ở cấp 12 (`s08-04`) / fragment 1–5, lời giải trên mặt trang |
| 9 | Bài tập trên lớp | `exercises.md` | thực hành | Bài tập 02.6, 02.7, 02.8, 02.9 | mạch 2, 3, 7 | lời giải khớp `exercises.md` | — | `s09-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 02.k):" |

Phần giảng 72 trang, 120 phút; recitation 14 trang, 60 phút.

Liên kết giữa các mạch (NT13); số kế thừa nằm trong dòng dẫn của trang tiêu đề mạch sau (NT12) hay dòng mở của trang đầu mạch:

- **1 → 2.** Không máy nào có đủ hai lần chó (`s01-08`); dòng dẫn `s02-00` nêu số đếm 2.
- **2 → 3.** Tác vụ Map 1 gửi (mèo, 1) hai lần (`s02-05`, `s03-01`); dòng dẫn `s03-00` "4 cặp thay 5".
- **3 → 4.** Dòng dẫn `s04-00`: bản ghi của một hàng nằm rải như một từ.
- **4 → 5.** Bộ nhớ $N$ mỗi tác vụ (`s04-06`); dòng dẫn `s05-00`: 8 TB.
- **5 → 6.** Mạch 4–5 gửi mỗi bản ghi một lần; dòng dẫn `s06-00`: mỗi phần tử góp vào $N$ ô.
- **6 → 7.** $H=2\cdot10^9$ ở $N=1000$ (bảng `s06-05`); dòng dẫn `s07-00` "2 tỷ cặp".
- **7 → 8.** Bảng `s07-09` ($N=4$, $q=8$: 128 và 96) và cận $q=16$: 64 đi vào hình ba bài toán `s08-03`; đồ thị: $2\cdot10^8$ và $3\cdot10^7$ ở $q=2\cdot10^4$.
- **8 → 9.** Recitation dùng Mệnh đề 02.13, 02.21 và bước 2 của cận dưới (`s07-04`).

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="02">`, lớp gốc `course-deck lecture-02`; không `<style>`. `data-slide-id` dạng `lec02-sKK-mm`; trang tiêu đề mạch `lec02-sKK-00` với `id="mach-K"`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 02".
- **Lớp CSS:** chỉ lớp có sẵn (`ex-code`, `ex-grid2`, `handrun-stack`, `formula-legend`, `ex-table`). Đề xuất ở mục 14.
- **Fragment (trang ▶):** mỗi fragment một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng; phần đổi tô viền đậm hay nền nhạt kèm nhãn chữ; fragment chỉ thêm, không ẩn; hàng bảng dùng `<tr class="fragment">`; lời giải câu hỏi của mạch ở fragment cuối hay fragment 1 của trang ▶ sau (NT33).
- **Công thức nội dòng (`INLINEREL`, vòng 1 #3):** công thức nội dòng có từ hai quan hệ ($=$, $<$, $\le$, $\ge$, $\ne$, $\approx$) ngoài bảng phải thành công thức hiển thị (`aligned` ≤ 5 dòng) hay ô bảng. Mọi dòng thay số của storyboard đã viết theo quy tắc này.
- **Đoạn và nhãn (`PARA2`, `LINE20`, `CELL6`, vòng 1 #4):** mỗi nhãn ("Đầu vào:", "Đầu ra:", "Giả thiết:", "Lưu ý:", "Trường hợp biên:") là một `<p>` riêng; mỗi `<p>` ngoài hộp một câu; mỗi dòng ≤ 20 từ; mỗi ô bảng ≤ 6 chữ (trừ bảng tổng kết, bài tập về nhà, mục tiêu, nội dung, tham khảo).
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái hay số ngoài KaTeX, cộng 1 mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (chữ), 30 (có hình; nhắm 20), 50 ("Tính đúng: …", "Ý tưởng chứng minh: …"), 60 (tiêu đề khớp `cap60`, "Bài tập …" không có "Lời giải:"). Trang ▶ đếm khi mọi fragment đã hiện. Số ở mục 6 là số đo bằng bộ đếm của cổng (`lec02/chk-sb-dem.py`).
- **Chỉ số trong `<pre>`:** ký tự chỉ số Unicode khi có; chỉ số khác trong ngoặc vuông hay `<sub>`.
- **Mật độ trang listing** (NT-DSFA-14): chữ trong `<pre>` không tính; mỗi thủ tục ≤ 20 dòng; tối đa hai cột, mỗi cột ≤ 14 dòng. Dòng mã giả dài tách "phát …" xuống dòng nối không số (vòng 1 #76).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta"; không mã trang, không biểu thức Python; kết bằng dòng nguồn.
- **Văn phong mặt trang:** nhãn theo NT19 và P3; không "Bài toán:" làm nhãn; dấu thập phân phẩy; không "→" nối hai cụm chữ; không mã nội bộ, không tên tệp mã (VP8); không câu từ 8 từ chép nguyên văn ghi chú hay ghi chú diễn giả; không chữ Việt trong `\text{}`.
- **Ví dụ xuyên suốt:** "kho web"; "hai văn bản" $d_1=$ "mèo chó mèo", $d_2=$ "chó chim", $h$ gửi mèo, chim tới tác vụ Reduce 0, chó tới tác vụ 1; "dãy 2, 4, 9"; "ma trận $4\times4$" của Ví dụ 02.3 với $v=(1,2,3,4)$, $y=(9,8,9,11)$; "hai ma trận $2\times2$" với $AB=\begin{bmatrix}19&22\\43&50\end{bmatrix}$.
- **Bảng màu (NT32):** `\tA` $I$; `\tB` $H$; `\tC` $\rho$; `\tD` $q$; không bao giờ chỉ dựa vào màu.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ trong ngoặc, một lần, ở trang nội dung đầu tiên có thuật ngữ; tiêu đề, "Nội dung" và trang tiêu đề mạch không mang tiếng Anh. Giữ tiếng Anh: MapReduce, Map, Reduce, Combine, reducer, Hadoop, HDFS, Hadoop Streaming, Spark, Docker, tên API.

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên trên mặt trang | Ký hiệu, màu |
|---|---|---|---|
| cụm máy; tủ máy | computing cluster; rack | `s01-06` | |
| hệ thống tệp phân tán; khối; bản sao | — (DFS chỉ ở ghi chú diễn giả, vòng 1 #9); chunk; replica | `s01-06` | |
| tác vụ | task | `s01-02` (dòng Ký hiệu) | $m$, $r$ |
| chi phí truyền thông | communication cost | `s01-07` | $C$, $\tA{I}$, $\tB{H}$ |
| phép gộp kết hợp, giao hoán | associative, commutative | `s02-01` (bảng) | $\oplus$ |
| cặp khóa–giá trị; hàm phân phối; reducer | key-value pair; partitioning function; — | `s02-02` | $(\kappa,x)$, $L_\kappa$, $h$ |
| công việc | job | `s02-03` (dòng dưới listing) | |
| thời gian pha; mức tăng tốc | —; speedup | `s02-09` (cả hai) | $T_P$, $S_P$, $\tau$, $P$ |
| lệch tải | skew | `s02-10` | $c(w^\ast)$ |
| hàm Combine | combiner | `s03-01` | $W_\kappa$ (bất biến `s03-04`) |
| trạng thái gộp | — | `s03-07` | $(s,c)$, $\kappa_0$; $\phi$ dùng lần đầu ở `s03-04` |
| dải | stripe | `s05-01` | $\beta$, $v^{(\delta)}$ |
| kích thước reducer; tỷ lệ nhân bản | reducer size; replication rate | `s06-05` | $\tD{q}$, $\tC{\rho}$, $\mathcal I$ |
| nhóm hàng; nhóm cột | — | `s07-01` | $g$, $\gamma(i)$ (`s07-02`), $\hat\imath$, $\hat k$ |
| cận dưới | — | `s07-04` | $q_\omega$, $s$, $t$ |
| khối vuông; tổng bộ phận | — | `s07-05` | $x_{i\hat\jmath k}$, $\hat\jmath$ |
| bộ; loại bản trùng | tuple; duplicate elimination | `s09-04` | $\eta$, $\mathcal F$, $\Delta$ |

Chỉ ở ghi chú diễn giả: thời gian thực (wall-clock time, `s01-07`), shuffle (`s02-02`), hàm hoàn tất (finalizer, `s03-07`), hệ thống tệp phân tán (distributed file system, DFS; `s01-06`).

Ký hiệu khác và trang đầu tiên: $d_i$, $c(w)$, $c_i(w)$ (`s01-08`); $N$, $a_{ij}$, $v_j$, $y_i$, $n$ (`s01-09`); $b_{jk}$, $(AB)_{ik}$ (`s01-10`); $X$, $X_p$, $Z_p$, $G_z$, $Y_z$ (listing `s02-03`); $\ell_i$ (`s02-08`); $\mathcal K(Z_p)$ (`s03-05`); $\mu$ (`s03-06`). Ký hiệu bất biến của Combine là $W_\kappa$ (ghi chú dùng $M_\kappa$, mục 12, 13). Nhắc nghĩa khi dùng lại sau năm trang (NT9): $I$, $H$ ở `s02-08`; $I$ ở chú giải `s04-06`; $\rho$, $q$ ở `s07-03` (công thức có nhãn); $I$, $H$, $q$ ở dòng chú giải `s08-02`.

## 4. Listing, công thức trung tâm, kết quả chính

### 4.1 Trang listing (NT-DSFA-14 bước 6, "Mật độ trang listing")

| Trang | Cột trái | Cột phải | Dòng (trái / phải) | Khối ghi chú |
|---|---|---|---|---|
| `s02-03` | CÔNG-VIỆC-MAPREDUCE, CHIA-ĐẦU-VÀO | CHẠY-MAP, CHẠY-REDUCE | 13 / 9 | TT 02.11 |
| `s02-04` | PHÂN-PHỐI-VÀ-NHÓM | MAP-ĐẾM-TỪ, REDUCE-CỘNG | 7 / 8 | TT 02.11 |
| `s03-02` | CHẠY-MAP-CÓ-COMBINE | — | 7 | TT 02.20 |
| `s03-08` | lời gọi có Combine, MAP-TRẠNG-THÁI | COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH | 6 / 6 | TT 02.24 |
| `s04-03` | NHÂN-MA-TRẬN-VÉC-TƠ (lời gọi sáu tham số, *chạy công việc*, *điền hàng vắng*) | MAP-TÍCH | 8 / 3 | TT 02.27 |
| `s05-02` | CHIA-DẢI | NHÂN-THEO-DẢI (gọi CHIA-DẢI, CHIA-ĐẦU-VÀO, CHẠY-MAP-CÓ-COMBINE, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE) | 5 / 12 | TT 02.31 |
| `s06-02` | NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC, MAP-NHÂN-BẢN | REDUCE-TÍCH-VÔ-HƯỚNG | 12 / 5 | TT 02.34 |
| `s07-02` | NHÂN-MA-TRẬN-THEO-NHÓM, MAP-THEO-NHÓM | REDUCE-KHỐI | 11 / 6 (REDUCE-KHỐI ba dòng bước, hai dòng nối) | TT 02.37 |
| `s07-06` | NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC, MAP-ĐỒNG-NHẤT | MAP-KHỐI-VUÔNG, REDUCE-TỔNG-BỘ-PHẬN | 9 / 11 | TT 02.40 |

Mọi cột ≤ 14 dòng, mọi thủ tục ≤ 20 dòng. Không thêm tham số COMBINE vào chữ ký (vòng 1 #18, #34, #39).

### 4.2 Công thức trung tâm (NT31, NT32)

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $C=\tA I+\tB H$ | `s01-07` | hai nhãn trên hình (đọc vào Map; gửi tới Reduce) | kho web $\tA I\ge4\cdot10^{14}$ B | đọc đĩa của chính máy cũng tính vào $I$ |
| $\tA I=\tB H=\sum_i\ell_i$ | `s02-08` | "$I$: từ đọc vào; $H$: cặp gửi đi" | `aligned`: $5$, $5$, $C=10$ | mỗi từ một cặp qua mạng |
| $T_P=(n/P-1+P-1)\tau$ | `s02-10` | (1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng | bảng $n=16$ | hai pha bằng nhau khi $P=\sqrt n$ |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le\tB H\le\lvert Z\rvert$ | `s03-05` | (1) khóa ở tác vụ $p$; (2) cặp Map phát | bảng: 5; $m$; $\lvert Z\rvert$ | Combine không gộp qua hai tác vụ |
| $(s,c)\oplus(s',c')$, $\phi=s/c$ | `s03-07` | "$(s,c)$ là trạng thái gộp: tổng, số phần tử" | $(2,1)\oplus(4,1)=(6,2)$, $\phi=3$ | cộng từng thành phần: kết hợp, giao hoán |
| $\tA I=n+mN$ | `s04-06` | (1) bản ghi; (2) bản sao $v$ | $16+4\cdot4=32$ | mỗi tác vụ đọc một bản $v$ |
| $\tA I=n+m\cdot N/\beta$ | `s05-04` | (1) bản ghi; (2) tác vụ; (3) đoạn $v$ | bảng $\beta=1,2,4$; $C=40$ | mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp |
| $\tB H=\tC\rho\,\lvert\mathcal I\rvert$ | `s06-05` | định nghĩa $q$, $\rho$, $\lvert\mathcal I\rvert$ dạng "$X$: nghĩa" | bảng cấp 2, cấp 1000 ($2\cdot10^9$) | mỗi giá trị qua mạng dùng cho 1 phép nhân ($H$ gấp $N$ lần $I$ ở `s06-06`) |
| $\tC\rho=g$, $\tD q=\frac NgN+\frac NgN$, $\tB H=4N^4/\tD q$ | `s07-03` | (1) hàng $A$; (2) cột $B$ | $\rho=g=2$, $q=16$, $H=64$ | mỗi giá trị gửi đi dùng cho $N/g=q/(2N)$ phép nhân |
| $\tC\rho\ge2N^2/\tD q$ | `s07-04` | ba bước; `aligned` ba dòng ($st\le q_\omega^2/4N^2$, $\sum q_\omega=H$, tổng bình phương) | $N=1000$: $\rho\ge100$, $g=100$; hình: $q_\omega=16$ | (trang ý tưởng chứng minh) |
| $\tD q=(N/g)^2+(N/g)^2$, $\tB{H_1}+\tB{H_2}=2gN^2+gN^2$ | `s07-08` | ngoặc dưới $A$, $B$; (1) $2N^2\cdot g$ bản sao; (2) $N^2\cdot g$ tổng bộ phận | $16+8=24$ ở chạy tay `s07-07` (fragment 4) | mỗi giá trị dùng cho $N/g=\sqrt{q/2}$ phép nhân; thêm (2) |

### 4.3 Kết quả chính và trang

| Kết quả của ghi chú | Trang phát biểu | Tính đúng hay ý tưởng chứng minh |
|---|---|---|
| Bổ đề 02.7 | `s02-01` | dải chứng minh trên hình («đổi chỗ kề», «đổi nhóm», «mỗi số một lần») |
| Mệnh đề 02.13, Hệ quả 02.14 | `s02-07` | `s02-07` (bảng ba nhãn bước, dòng Kết luận) |
| Mệnh đề 02.15 | `s02-08` | dòng thay số |
| Định nghĩa 02.16, Mệnh đề 02.17, Nhận xét 02.18 | `s02-09`, `s02-10` | bảng $n=16$ |
| Mệnh đề 02.21 | `s03-04` | bất biến $W_\kappa$, bảng khởi tạo–duy trì–kết thúc |
| Mệnh đề 02.22 | `s03-05` | bảng trường hợp |
| Hệ quả 02.25 | `s03-09` (dòng kết) | ghi chú diễn giả |
| Mệnh đề 02.29 | `s04-05` | bất biến, bảng bốn bước |
| Mệnh đề 02.30 | `s04-06` | hình ba lưới |
| Mệnh đề 02.32 | `s05-04` | dòng tính đúng dưới listing `s05-02` |
| Mệnh đề 02.35 | `s06-04` | bất biến |
| Mệnh đề 02.36 | `s06-05` | bảng |
| Mệnh đề 02.38 | `s07-03` | dòng dưới listing `s07-02` |
| Nhận xét 02.39 | `s07-04` | ba bước; bước cuối Bài tập 02.5 |
| Mệnh đề 02.41, Ví dụ 02.17 | `s07-08`, `s07-09` | đồ thị và tỷ số |

## 5. Kế hoạch hình

Mọi hình mới đặt ở `2627-1/img/lec-02/`, tên `*-slide.svg`, bộ sinh ở `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-02/`; `role="img"`, `<title>`, `<desc>`, chữ ≥ 18 px ở 1280 × 720, nhãn ≤ 5 âm tiết, phần đổi tô viền đậm kèm nhãn chữ. Nhãn ghi trong «…».

| Tệp | Trang | Nội dung, nhãn, phần tô; khẳng định trên mặt trang |
|---|---|---|
| `tu-may-ban-sao-slide.svg` | `s01-06` | hai ô con cùng sơ đồ hai tủ, bốn máy (khối A ở máy 1, 3, 4; B ở máy 1, 2, 3): «khi hỏng»: X trên máy 1 «máy hỏng», tủ 1 nét đứt «mất cả tủ», bản còn lại viền đậm «vẫn còn»; «khi đọc»: tác vụ ngay trên máy 3 «đọc tại chỗ», «đọc một bản», hai bản kia tô xám «đọc thêm: đếm trùng». Không fragment. Khẳng định: "Mất máy 1 hay cả tủ 1, hai khối vẫn còn." |
| `chi-phi-i-h-slide.svg` | `s01-07` | ba hộp «đợt 1: Map» («$m=3$»), hai hộp «đợt 2: Reduce» («$r=2$»); mũi tên từ đĩa «đĩa vào bộ nhớ»; ngoặc $I$ «ít nhất cả kho»; dải ngang «mạng», mũi tên $H$ màu `\tB` cắt qua; ngoặc $H$ «tùy thiết kế»; đầu ra gạch «không tính». Khẳng định ở dòng Trực quan. |
| `hai-van-ban-slide.svg` | `s01-08` | hai máy, hai văn bản; «$c_1$(chó) = 1», «$c_2$(chó) = 1», mũi tên màu `\tB` «qua mạng», «$c$(chó) = 2». Khẳng định: "Không máy nào có đủ hai lần chó." |
| `ma-tran-nhieu-may-slide.svg` | `s01-09` | bốn phần $2\times2$ «máy 1»…«máy 4», «16 bản ghi»; hàng 4 viền, bốn số hạng về «$y_4=11$»; «cần $v_1, v_2$», «cần $v_3, v_4$». Khẳng định: "Hàng 4 nằm ở hai máy; máy nào cũng cần một phần $v$." |
| `cong-sau-so-slide.svg` | `s02-01` | ba máy giữ (2, 1), (4, 3), (9, 5); tổng bộ phận 3, 7, 14; hai thứ tự gộp ra 24; dải chứng minh: «đổi chỗ kề» (chuỗi $3,7,14=7,3,14=7,14,3$, «mọi thứ tự», «Reduce dùng»), «đổi nhóm», «bản sao: 26» kèm «mỗi số một lần». Khẳng định: Bổ đề trên mặt trang. |
| `y-tuong-mapreduce-slide.svg` | `s02-02` | ba cột Map, nhóm theo khóa, Reduce; «người viết», «hệ thống»; «cùng khóa, cùng đích» cạnh $h$; dải trên «một máy», «tách từ», «sắp xếp», «đếm» nối nét đứt với ba cột; reducer chó «$L_\kappa$: [1, 1]»; tác vụ 0 hai reducer cho $\kappa_2$, $\kappa_3$. |
| `vet-hai-van-ban-run-1…4-slide.svg` | `s02-05` | bốn lớp theo bốn nhãn bước kèm dòng listing: «tác vụ Map 1», «tác vụ Map 2»; lớp 2 «5 cặp» (câu hỏi sau lớp này); lớp 3 «giữ $c(w)$ số», tô hai cặp chó; lớp 4 «chó đủ 2»; không tô lần gọi REDUCE (tô ở fragment 5). |
| `thoi-gian-pha-slide.svg` | `s02-09` | trên: bốn thanh 1, 1, 1, 5 «pha xong»; dưới, «một khóa», ba dải cùng trục $\tau$: «một máy» $5\tau$ «6 số, 5 lần cộng»; «Map không cộng» «vẫn $5\tau$»; «Map cộng tại máy», «Combine làm việc này»: 3, 7, 14 rồi 10, 24, «$T_3=3\tau$». |
| `combine-y-tuong-slide.svg` | `s03-01` | tác vụ Map phát bốn (the, 1) «từ phổ biến», hai (a, 1); Combine ra (the, 4), (a, 2) «6 cặp còn 2»; dải năm ô, ô Combine viền đậm «chèn sau Map». |
| `combine-run-1…4-slide.svg` | `s03-03` | bốn lớp «CHẠY-MAP» («5 cặp»), «COMBINE» (danh sách $M_\kappa$ «mèo: [1, 1]», «chó: [1]»; «gộp mèo», «không gộp»), «PHÂN-PHỐI-VÀ-NHÓM» («từ hai tác vụ», «4 cặp gửi»), «CHẠY-REDUCE» («đầu ra như cũ»), mỗi lớp kèm dòng listing. |
| `trang-thai-slide.svg` | `s03-07` | thẻ rộng theo $c$; nhánh sai: 3 và 9 ra 6, «mất số lượng», «chia quá sớm»; nhánh đúng (6, 2), (9, 1) ra (15, 3), 5. |
| `khoa-hang-slide.svg` | `s04-02` | $v_j$ trên đầu cột; phần tử $a_{ij}$ của hàng 4, cột 4; vạch bốn khối $A_{11}$…$A_{22}$; hai cụm «1, 2», «0, 8» về «khóa 4: 11»; cột 4 nét đứt, bốn tích 4, 0, 4, 8 về «tổng 16». |
| `ba-luoi-h-slide.svg` | `s04-06` | thanh $I$ «16 bản ghi», «bản sao $v$» («8 số không dùng»), «nửa là bản sao $v$»; ba lưới theo hàng, khối, cột: «tốt nhất», «ví dụ», «xấu nhất» («như không Combine»); «1 hàng», «2 hàng», «4 hàng»; «$H=4$», «$H=8$», «$H=16$»; «cùng $I=32$». |
| `chia-dai-slide.svg` | `s05-01` | ba phần: «trước»: $A_{11}$ nối cả bốn ô $v$, $v_3$, $v_4$ gạch «đọc thừa», «chỉ dùng $v_1,v_2$»; «sau»: đường cắt giữa cột 2 và 3, «dải 1», «dải 2», mỗi dải nối đoạn của nó «giữ 2 số»; dải dưới: «$v$: 8 TB», «125 đoạn», một đoạn vừa «bộ nhớ 64 GB». |
| `chia-dai-run-1…4-slide.svg` | `s05-03` | bốn lớp *chia dải* (dòng 1, «$\lceil3\cdot2/4\rceil=2$»), *chia đầu vào* (dòng 2–3, «4 bản ghi», «đọc (1, 2)», «đọc (3, 4)»), *chạy Map* (dòng 4, «$0\cdot3+1\cdot4=4$», «8 cặp»), *phân phối*, *Reduce* (dòng 5–7, $L_1$…$L_4$ «từ hai dải», $y$). |
| `bon-reducer-run-1…4-slide.svg` | `s06-03` | $A$, $B$ ở góc, ô 2 và 7 viền đậm; bốn reducer xếp như ô của $AB$; lớp 1 Map, mũi tên từ ô 2, ô 7 («16 cặp»); lớp 2 «phân phối và nhóm», đủ bốn danh sách xáo trộn; lớp 3 ô (1,1) hai hàng ô «j = 1», «j = 2», «$a'$», «$b'$», tích 5, 14 «19»; lớp 4 ba ô còn lại 22, 43, 50, «= AB». |
| `nhom-hang-cot-slide.svg` | `s07-01` | vẽ phẳng: $A$ trái, $B$ trên, lưới $AB$ giữa; $N=4$, $g=2$; chỉ số hàng, cột; «nhóm hàng 1», «nhóm hàng 2», «nhóm cột 1», «nhóm cột 2», «g = 2»; reducer (1, 2) tô; $a_{12}$ hai mũi tên tới (1,1), (1,2) «2 bản sao», $b_{23}$ tới (1,2), (2,2); «8 + 8 = 16», «4 ô riêng: 32». |
| `can-duoi-slide.svg` | `s07-04` | cùng bố cục phẳng; $s\times t$ ô; «phải trọn hàng», «s hàng», «t cột», «st ô», phần hàng không trọn tô xám «phần hàng: bỏ»; số của chạy tay ($N=4$, $q_\omega=16$): «sN số», «tN số», «tổng ≤ $q_\omega$»; ô phụ «16 giá trị»: «2 hàng, 2 cột: 4 ô», «3 hàng, 1 cột: 3 ô», «lớn nhất khi s = t». |
| `khoi-vuong-slide.svg` | `s07-05` | cùng bố cục phẳng, $N=4$, $g=2$; «nhóm thêm $j$»; khối $A$ hàng 1–2, cột 3–4 và khối $B$ hàng 3–4, cột 1–2 cùng màu «reducer (1,2,1)», «2 × 2», «4 + 4 = 8»; khối của (1,1,1) màu nhạt; khối (1,1) của $AB$ «4 tổng bộ phận»; «$x_{1\hat11}$», «$x_{1\hat21}$» về ô (1,1), ngoặc «công việc 2». |
| `h-theo-q-slide.svg` | `s07-09` | log–log, $N=1000$, trục hoành $2\cdot10^3$…$2\cdot10^6$: $4N^4/q$ «một công việc» bắt đầu ở chấm $q=2N$ «theo ô, $g=N$», «$u=q/2N$», «$q$ ×2: $H$ ÷2», vùng dưới «ngoài tầm một việc»; $3\sqrt2N^3/\sqrt q$ «hai công việc», «$u=\sqrt{q/2}$», «$q$ ×4: $H$ ÷2»; giao điểm $8N^2/9$; chấm $q=2\cdot10^4$. Hình $H$ theo $q$ duy nhất của bài. |
| `khoa-ba-bai-toan-slide.svg` | `s08-03` | dải ba ô, ô $k$ hiện cùng hàng $k$ của bảng: đếm từ «gộp tại máy», «gom qua mạng», «khóa: từ», «5 còn 4 cặp»; $Av$ «2 dải», «$v_1, v_2$», «$v_3, v_4$», hàng 4 «tích hàng 4» về «$y_4$ = 11», «khóa: hàng», «$I$: 32 còn 24»; $AB$ hai lớp: «khóa: khối ô», «$q$ = 16: 64 = cận»; «thêm nhóm $j$», «$q$ = 8: 96 < 128». |

21 hình mới, 33 tệp (17 hình đơn, bốn hình xếp lớp bốn lớp). Không dùng: `luong-mapreduce`, `phan-phoi-h`, `nhan-ban` của bản 1 (thay bằng `y-tuong-mapreduce`, `bon-reducer`), hình của deck cũ (`sys-*`, `cost-*`, `lab-*`, `web-scan`, `two-docs*`, `matvec-row`, `hdfs-racks`).

## 6. Từng trang

Mỗi mục ghi: mạch và bước NT-DSFA-14; mục đích; mặt trang (chữ HTML trong "…", nhãn hình trong «…»); fragment; ghi chú diễn giả (tóm tắt); quyết định (kèm số phân loại vòng 1); số đếm đo bằng bộ đếm của cổng; mục tiêu; mục ghi chú, `note-topic-id`.

### Mạch 1 — Ba bài toán trên nhiều máy (`#/1`, 11 trang, 15 phút)

Mạch mở đầu theo NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm), rồi bước 1–3 của NT-DSFA-14 cho cả ba bài toán: mô hình cụm máy và chi phí truyền thông, mỗi bài toán một trang (đầu vào, đầu ra, ví dụ nhỏ có hình), cuối cùng một bảng so sánh ba bài toán kèm giới hạn tài nguyên và ứng dụng. Không thuật toán, không listing. Tên mạch trên deck rút gọn; ứng với mục `##` 1 của ghi chú "Ba bài toán trên dữ liệu nằm ở nhiều máy" (mục 1). Ví dụ chính của mạch: dòng $y_4$ ở `s01-09` (NT23).

#### `lec02-s01-01` — Mô hình tính toán MapReduce

- **Mạch / bước:** 1, bìa (NT11).
- **Mục đích:** đặt luận điểm của bài.
- **Mặt trang:** tiêu đề "Mô hình tính toán MapReduce"; phụ đề "Bài 02 · Giải thuật nền tảng của Khoa học dữ liệu"; luận điểm (15 âm tiết): "Tính đúng tổng theo khóa trên nhiều máy, chuyển ít dữ liệu qua mạng nhất." Dòng nguồn (NT-DSFA-8): "Dựa trên Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, Chương 2, http://www.mmds.org".
- **Ghi chú diễn giả:** bài học có ba bài toán (đếm từ, nhân ma trận–véc-tơ, nhân hai ma trận) và một khuôn thuật toán cho cả ba; thước đo là số cặp gửi qua mạng. Nguồn: ghi chú §mở đầu; MMDS Chương 2.
- **Quyết định:** luận điểm dùng "khóa" và "tổng", hai từ sinh viên có từ Bài 01 (băm theo khóa, Đ 01.8); điều kiện "phép gộp kết hợp, giao hoán" để ở ghi chú diễn giả và mạch 2 (NT11, 2026-11-20). Vòng 2 (#1): thêm "tính đúng", giữ "qua mạng" theo câu trung tâm của ghi chú ("đi qua mạng").
- **Số đếm:** không tính (bìa). **Mục tiêu:** —. note: mở đầu.

#### `lec02-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** 1, NT11.
- **Mục đích:** nhắc hai kết quả Bài 01 được dùng lại và nêu ký hiệu kích thước dùng trong cả bài.
- **Mặt trang:**
  - "**Nhắc lại:**" rồi danh sách hai mục: "quét $F$ khối: $F$ lần truyền." và "hàm băm: cùng khóa, cùng thùng."
  - "**Ký hiệu:** $m$ tác vụ (task) Map, $r$ tác vụ Reduce; mỗi tác vụ một máy."
- **Ghi chú diễn giả:** số hiệu kết quả Bài 01: Mệnh đề 01.5 (lượt quét), Định nghĩa 01.8 (hàm băm), chứng minh Mệnh đề 01.12 (bất biến); máy chủ hỏng sau khoảng 1 000 ngày (Nhận xét 01.3). Ba câu ôn nhanh: 1 TB / 64 MB cho 15 625 lần truyền khối; $(AB)_{21}=3\cdot5+4\cdot7=43$; $h(\kappa)=\kappa\bmod3$ đưa 4 và 7 vào thùng 1, 9 vào thùng 0. Nguồn: ghi chú, Kiến thức tiên quyết.
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** —. note: Kiến thức tiên quyết.
- **Quyết định:** giữ dòng "Ký hiệu:" theo NT11 (vòng 1, #11); dòng máy hỏng ở ghi chú diễn giả. Vòng 2 (#5): "tác vụ" có nghĩa tại trang đầu dùng nó ("mỗi tác vụ một máy"); "(task)" chuyển từ trang chi phí truyền thông về đây. Bù chữ: hai dòng "Nhắc lại:" gộp một nhãn, viết gọn. Vòng 3: đề xuất "mỗi tác vụ chạy trên một máy" không làm (trang lên 32, trung vị cả deck vượt 30); ý một máy chạy nhiều tác vụ ở ghi chú diễn giả.

#### `lec02-s01-03` — Mục tiêu học tập

- **Mạch / bước:** 1, NT11, NT34.
- **Mặt trang** (danh sách đánh số, mỗi dòng ≤ 12 âm tiết, động từ + đối tượng):
  1. Lập vết một công việc MapReduce trên dữ liệu nhỏ.
  2. Chứng minh tính đúng của công việc và hàm Combine.
  3. Tính chi phí truyền thông, thời gian pha, mức tăng tốc.
  4. Thiết kế Map, Combine, Reduce với trạng thái gộp.
  5. Thiết kế nhân ma trận–véc-tơ theo hàng và theo dải.
  6. So sánh ba thuật toán nhân hai ma trận.
- **Ghi chú diễn giả:** mục tiêu 5 kèm lượng đọc, lượng truyền, bộ nhớ; mục tiêu 6 đo bằng tỷ lệ nhân bản và kích thước reducer. Nguồn: ghi chú, Mục tiêu học tập.
- **Số đếm:** ≈ 59 (trần 60). **Mục tiêu:** cả sáu. note: Mục tiêu học tập.
- **Quyết định:** rút gọn mục tiêu ghi chú để ≤ 12 âm tiết (NT34); mục tiêu 1 và 6 trùng câu ghi chú, ngoại lệ `NOTECOPY` ở mục 11.

#### `lec02-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số, mỗi dòng là liên kết `#/k`, trùng tên trang tiêu đề mạch:
  1. Ba bài toán trên nhiều máy
  2. Đếm từ bằng MapReduce
  3. Hàm Combine và trạng thái gộp
  4. Nhân ma trận–véc-tơ theo hàng
  5. Chia dải véc-tơ
  6. Nhân hai ma trận theo ô
  7. Nhóm hàng–cột và khối vuông
  8. Tổng kết
  9. Bài tập trên lớp
- **Ghi chú diễn giả:** ba bài toán, mỗi bài một thuật toán chính và cải tiến: mạch 2–3 đếm từ, 4–5 nhân ma trận–véc-tơ, 6–7 nhân hai ma trận. Đọc trước: ghi chú Bài 02, mục 1. Nguồn: ghi chú, các mục 1–7.
- **Số đếm:** ≈ 41 (trần 60). **Mục tiêu:** —.
- **Quyết định:** vòng 1 (#7, quyết định của điều phối viên): bỏ dòng "Đọc trước:" (sang ghi chú diễn giả); tên mạch trên deck rút thành cụm danh từ ngắn, ánh xạ sang tên mục `##` của ghi chú ở mục 1; không ghi ngoại lệ `SYLL60`.

#### `lec02-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** 1, NT11; bước 1 của NT-DSFA-14 (bài toán gốc).
- **Mục đích:** đặt câu hỏi trung tâm của ghi chú trên quy mô kho web.
- **Mặt trang:**
  - bảng thời gian đọc kho web 400 TB:

    | $400\ \mathrm{TB}$, $35\ \mathrm{MB/s}$ | một máy | $1\,000$ máy |
    |---|---|---|
    | đọc tại chỗ | $400\ \mathrm{TB}$ | $400\ \mathrm{GB}$ |
    | thời gian | 132 ngày | 3,2 giờ |
  - hộp "**Câu hỏi:** tính đúng tổng có số hạng ở nhiều máy, ít dữ liệu qua mạng nhất, bằng cách nào?"
- **Ghi chú diễn giả:** ba phép tính: $2\cdot10^{10}$ trang × $2\cdot10^4$ B $=4\cdot10^{14}$ B; chia cho $3{,}5\cdot10^7$ B/s được khoảng $1{,}14\cdot10^7$ s, tức 132 ngày; 1 000 máy, mỗi máy $4\cdot10^{11}$ B, khoảng $1{,}14\cdot10^4$ s, tức 3,2 giờ (30 MB/s cho khoảng 154 ngày). 1 000 máy đọc song song, mỗi máy phần của mình, tại chỗ. Phép chia cho 1 000 cần dữ liệu đặt sẵn trên các máy và phép tính chạy tại máy giữ dữ liệu. Trả lời theo mạch: mạch 2 đếm từ gửi một cặp mỗi lần xuất hiện; mạch 3 Combine gửi một cặp mỗi khóa mỗi tác vụ; mạch 4–5 nhân ma trận–véc-tơ đọc $n+mN/\beta$; mạch 6–7 nhân hai ma trận gửi $3\sqrt2N^3/\sqrt q$ cặp. Nguồn: ghi chú Ví dụ 02.1; MMDS trang chiếu Chương 2, tr. 4.
- **Fragment:** không.
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** 3 (một phần). note: §1.1, Ví dụ 02.1; `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#8): hộp theo câu trung tâm của ghi chú (giữ vế "tính đúng"); ba dòng tính sang ghi chú diễn giả; ví dụ tính tay của mạch là dòng $y_4$ ở `s01-09`. Vòng 2 (#3): bảng có tốc độ 35 MB/s và lượng mỗi máy đọc, để sinh viên tự kiểm 132 ngày và 3,2 giờ bằng phép chia; đại lượng có đơn vị viết bằng công thức. Vòng 3: hàng "đọc tại chỗ" (cột "1 000 máy" cho biết mỗi máy) nêu việc đọc không qua mạng (dòng riêng "cùng lúc" đo vượt 40; ý song song ở hàng thời gian và ghi chú diễn giả).

#### `lec02-s01-06` — Cụm máy và hệ thống tệp phân tán

- **Mạch / bước:** 1, bước 1 (mô hình của bài toán).
- **Mục đích:** cho sinh viên mô hình nơi dữ liệu nằm: khối, bản sao, tủ máy.
- **Mặt trang:** hình `tu-may-ban-sao-slide.svg` (trái, 60 %), hai ô con cùng sơ đồ hai tủ, bốn máy (khối A ở máy 1, 3, 4; khối B ở máy 1, 2, 3): ô trái «khi hỏng»: X trên máy 1 «máy hỏng»; tủ 1 nét đứt «mất cả tủ»; A ở máy 3, 4 và B ở máy 3 viền đậm «vẫn còn»; ô phải «khi đọc»: hộp tác vụ ngay trên máy 3, mũi tên ngắn từ bản A ở máy 3 vào tác vụ «đọc tại chỗ», «đọc một bản»; bản A ở máy 1 và máy 4 tô xám «đọc thêm: đếm trùng». Cột phải:
  - "Cụm máy (computing cluster): nút trong tủ (rack)."
  - "Hệ thống tệp phân tán: khối (chunk), ba bản sao (replica)."
  - dòng khẳng định: "Mất máy 1 hay cả tủ 1, hai khối vẫn còn."
- **Ghi chú diễn giả:** nút chủ ghi vị trí các khối; khối DFS là đơn vị lưu và nhân bản, khác khối đĩa của Bài 01; một phép tính đọc mỗi khối đúng một bản (nhãn "đọc một bản" trên hình); đọc ba bản thì mỗi từ được đếm ba lần. Máy hỏng là chuyện thường: một máy chủ hỏng trung bình sau khoảng 1 000 ngày, nên cụm một triệu máy có khoảng 1 000 máy hỏng mỗi ngày (Nhận xét 01.3). Nguồn: ghi chú Định nghĩa 02.1; MMDS §2.1.1–2.1.2, tr. 22–25.
- **Số đếm:** ≈ 30 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 3. note: §1.1, Đ 02.1; `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#9): rút dòng cụm máy; hình đặt khối A ở máy 1, 3, 4 và khối B ở máy 1, 2, 3, tủ 1 gồm máy 1, 2, nên mất tủ 1 vẫn còn cả hai khối; thêm nhãn "đọc một bản". Vòng 2 (#6): chỉ thêm nhãn hình (máy hỏng, mất cả tủ, vẫn đọc được, đếm trùng); mặt trang giữ nguyên. Vòng 3: hình tách hai ô con «khi hỏng», «khi đọc» (bản cũ có hộp vừa viền đậm vừa tô xám); ô «khi đọc» có «đọc tại chỗ», nối sang dòng Trực quan của trang chi phí; không dùng fragment.

#### `lec02-s01-07` — Chi phí truyền thông

- **Mạch / bước:** 1, bước 1 (thước đo của cả ba bài toán).
- **Mục đích:** định nghĩa $C=I+H$ và luật đếm đầu vào.
- **Mặt trang:** hình `chi-phi-i-h-slide.svg` (trái): ba hộp «đợt 1: Map», hai hộp «đợt 2: Reduce»; mũi tên từ đĩa ngay dưới một hộp Map ghi «đĩa vào bộ nhớ»; ngoặc dưới nhóm mũi tên $I$ ghi «ít nhất cả kho»; dải ngang «mạng» giữa hai đợt, các mũi tên $H$ (màu `\tB`) cắt qua dải; dưới ba hộp Map «$m=3$», dưới hai hộp Reduce «$r=2$»; ngoặc dưới nhóm mũi tên $H$ ghi «tùy thiết kế»; mũi tên đầu ra gạch, «không tính», nhãn phụ xám «đếm ở tác vụ sau». Cột phải:
  - "**Định nghĩa.** Chi phí truyền thông (communication cost): tổng đầu vào các tác vụ."
  - công thức hiển thị $C=\underbrace{\tA{I}}_{(1)}+\underbrace{\tB{H}}_{(2)}$; chú giải là hai nhãn trên hình, đặt trên hai mũi tên: «(1) đọc vào Map», «(2) gửi tới Reduce».
  - "Kho web: $\tA I\ge4\cdot10^{14}$ B."
  - "**Trực quan.** Đọc đĩa của chính máy cũng tính vào $\tA I$."
- **Ghi chú diễn giả:** $H$ do thiết kế quyết định, phần còn lại của bài đo nó. Đầu ra không tính vì nó là đầu vào của tác vụ sau hay của người dùng. Quy ước CS246 (Bài 01) đếm thêm đầu ra và đếm dữ liệu trung gian hai lần, $I+2H+O$; bài này đếm $H$ một lần. Ngoài $C$, ba bài toán còn bị giới hạn bởi bộ nhớ mỗi tác vụ và thời gian thực (wall-clock time). Nguồn: ghi chú Định nghĩa 02.2, câu hỏi tự kiểm tra 1 của §1; MMDS §2.5.1, tr. 53–54; CS246 bài 01-intro, trang chiếu 67–68.
- **Fragment:** không.
- **Số đếm:** ≈ 29 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 3. note: §1.1, Đ 02.2; `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#10): thêm hình (đĩa → Map: $I$, kể cả đĩa của máy mình; Map → mạng → Reduce: $H$; đầu ra gạch "không tính"); dòng thay số kho web; "Trực quan." mang ý của câu tự kiểm tra 1. Vòng 2 (#4, #5): lý do của dấu $\ge$ ở $I$, của "chỉ $H$ chọn được" và của việc không tính đầu ra nằm trên nhãn hình; bỏ "(task)" (đã ở trang tiên quyết); mặt trang giữ 30. Vòng 3: nhãn «ít nhất cả kho» khớp dấu $\ge$ của dòng kho web; dải «mạng» cho thấy $H$ là phần qua mạng; «$m=3$», «$r=2$» dùng ngay ký hiệu của trang tiên quyết.

#### `lec02-s01-08` — Bài toán 1: đếm từ

- **Mạch / bước:** 1, bước 1–2 cho bài toán đếm từ.
- **Mục đích:** nêu đầu vào, đầu ra và ví dụ hai văn bản.
- **Mặt trang:** cột trái:
  - "**Đầu vào:** văn bản $d_1,\ldots,d_n$ trên nhiều máy."
  - "**Đầu ra:** $c(w)$ mỗi từ $w$."
  - công thức hiển thị $c(w)=\sum_ic_i(w)$
  - "$c_i(w)$: số lần $w$ trong $d_i$."
  - cột phải: hình `hai-van-ban-slide.svg`; dòng khẳng định: "Không máy nào có đủ hai lần chó."
- **Ghi chú diễn giả:** tổng theo $i$ có số hạng ở nhiều máy, như kho 400 TB; giới hạn: một máy đọc kho mất 132 ngày. Nguồn: ghi chú Định nghĩa 02.3, Ví dụ 02.2.
- **Số đếm:** ≈ 28 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 1. note: §1.2, Đ 02.3, VD 02.2; `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#13): nhãn hình «$c_1$(chó) = 1», «$c_2$(chó) = 1», «qua mạng», «$c$(chó) = 2»; định nghĩa $c_i(w)$ tại chỗ. Giới hạn tài nguyên của ba bài toán ở bảng `s01-11` (#12). Vòng 3: mũi tên «qua mạng» tô màu `\tB` như $H$ (biểu diễn thứ hai của $H$, NT32).

#### `lec02-s01-09` — Bài toán 2: nhân ma trận–véc-tơ

- **Mạch / bước:** 1, bước 1–2 cho bài toán nhân ma trận–véc-tơ; ví dụ tính tay của mạch 1 (NT23).
- **Mặt trang:** cột trái:
  - "**Đầu vào:** $n$ bản ghi $(i,j,a_{ij})$ của $A$ cấp $N$; $v\in\mathbb R^N$."
  - "**Đầu ra:** $y=Av$."
  - công thức hiển thị $y_i=\sum_{j=1}^Na_{ij}v_j$
  - công thức hiển thị $A=\begin{bmatrix}1&2&0&1\\0&1&2&0\\2&0&1&1\\1&1&0&2\end{bmatrix},\ v=\begin{bmatrix}1\\2\\3\\4\end{bmatrix}$
  - công thức hiển thị `aligned`: $y_4=1\cdot1+1\cdot2+0\cdot3+2\cdot4$ / $=11$
  - cột phải: hình `ma-tran-nhieu-may-slide.svg` (bốn phần ghi «máy 1»…«máy 4», không gọi là khối; nhãn «16 bản ghi» cạnh ma trận); dòng khẳng định: "Hàng 4 nằm ở hai máy; máy nào cũng cần một phần $v$."
- **Ghi chú diễn giả:** ma trận thưa chỉ lưu số khác 0; ví dụ lưu cả số 0, nên $n=16$; $y=(9,8,9,11)$. PageRank nhân ma trận của đồ thị web, $N$ cỡ $10^{12}$, 10–15 phần tử khác 0 mỗi hàng; giới hạn: $v$ có thể không vừa bộ nhớ một máy. Nguồn: ghi chú Định nghĩa 02.4, Ví dụ 02.3; MMDS §2.3.1, tr. 31.
- **Số đếm:** ≈ 27 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 5. note: §1.3, Đ 02.4, VD 02.3; `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#14): hình bốn khối $2\times2$ ở bốn máy, hàng 4 viền, bốn số hạng về «$y_4=11$», $v$ nối tới bốn máy (nhãn «cần $v_j$»); không lộ tổng bộ phận của `s04-04`. Vòng 2 (#7): nhãn «cần $v_1, v_2$», «cần $v_3, v_4$» theo cột khối; khẳng định "một phần $v$" đúng với khối $2\times2$, mở ý chia dải về sau. Vòng 3: bốn phần của hình ghi «máy 1»…«máy 4» (chữ "khối" đã mang nghĩa khối DFS ở trang hệ thống tệp); nhãn «16 bản ghi» cho $n=16=N^2$.

#### `lec02-s01-10` — Bài toán 3: nhân hai ma trận

- **Mạch / bước:** 1, bước 1–2 cho bài toán nhân hai ma trận; câu hỏi của mạch 1 (NT33).
- **Mặt trang:**
  - "**Đầu vào:** $(\mathrm A,i,j,a_{ij})$, $(\mathrm B,j,k,b_{jk})$."
  - "**Đầu ra:** $AB$."
  - công thức hiển thị $(AB)_{ik}=\sum_{j=1}^Na_{ij}b_{jk}$, và $\begin{bmatrix}1&2\\3&4\end{bmatrix}\begin{bmatrix}5&6\\7&8\end{bmatrix}=\begin{bmatrix}19&22\\43&50\end{bmatrix}$
  - hộp "**Câu hỏi:** $b_{21}=7$ góp vào ô nào? (A) $(AB)_{21}$ (B) $(AB)_{11}$, $(AB)_{21}$ (C) cả bốn ô"
  - fragment 1: "**Lời giải:** (B), $N=2$ ô." và công thức hiển thị `aligned`: $(AB)_{11}=1\cdot5+2\cdot\boxed{7}=19$ / $(AB)_{21}=3\cdot5+4\cdot\boxed{7}=43$ / $(AB)_{i1}=a_{i1}\cdot5+a_{i2}\cdot\boxed{7},\quad i=1,\ldots,N$, rồi "Mỗi ô tính một nơi thì $b_{21}$ tới $N$ nơi."; tô ô 7 của $B$ cùng màu với hai ô 19 và 43 của tích.
- **Ghi chú diễn giả:** mỗi phần tử của $A$ góp vào $N$ ô của một hàng, mỗi phần tử của $B$ vào $N$ ô của một cột; ở $y=Av$ mỗi $a_{ij}$ chỉ góp vào một thành phần. Giới hạn: lượng gửi qua mạng tăng theo số ô mỗi phần tử góp vào. Nguồn: ghi chú Định nghĩa 02.5, Ví dụ 02.4, câu hỏi tự kiểm tra 2 của §1.
- **Fragment:** 1 bước (lời giải); ngoại lệ lint `STRUCT` ở mục 11.
- **Hiểu nhầm của phương án sai:** (A) ghép chỉ số hàng 2 của $b_{21}$ với hàng của tích; (C) nghĩ mỗi phần tử góp vào mọi ô.
- **Số đếm:** ≈ 38 (trần 40). **Mục tiêu:** 6. note: §1.4, Đ 02.5, VD 02.4; `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#15): lời giải viết thành công thức hiển thị có ô tô; câu "$N=2$ ô" ngắn; phần "ở $y=Av$ chỉ một" ở ghi chú diễn giả. Vòng 2 (#8): dòng "$b_{21}$ phải gửi tới hai nơi" trong fragment lời giải (không đặt trước câu hỏi), mở tỷ lệ nhân bản về sau. Vòng 3: dòng tổng quát $(AB)_{i1}$ cho thấy 7 nằm trong cả cột 1 của tích; câu kết nêu điều kiện "mỗi ô tính một nơi" (thiết kế của nhân theo ô; nhóm ô ở cải tiến về sau gỡ điều kiện này).

#### `lec02-s01-11` — So sánh ba bài toán và ứng dụng

- **Mạch / bước:** 1, bước 1 (giới hạn tài nguyên) và bước 3 (ứng dụng); tiêu đề khớp `cap60`.
- **Mặt trang:** bảng (mỗi ô ≤ 6 chữ):

  | Bài toán | Giới hạn | Hệ thống | Số hạng ở | Bản ghi góp vào |
  |---|---|---|---|---|
  | đếm từ | vượt đĩa một máy | Zeitgeist: đếm truy vấn | văn bản chứa $w$ | 1 |
  | ma trận–véc-tơ | $A$ vượt bộ nhớ | PageRank: lặp $y=Av$, $N\approx10^{12}$ | bản ghi hàng $i$ | 1 |
  | hai ma trận | $A$, $B$ vượt bộ nhớ | MLlib: khối con, chia cả $j$ | hàng $i$, cột $k$ | $N$ |
  - dòng khẳng định: "Mỗi đầu ra: một tổng, số hạng ở nhiều máy."
- **Ghi chú diễn giả:** cột "Góp vào": mỗi số hạng góp vào mấy tổng; 1 ở hai bài đầu, $N$ ở tích hai ma trận, nên bài 3 gửi nhiều hơn. Giới hạn theo Định nghĩa 02.3–02.5: kho vượt đĩa và thời gian đọc của một máy; bộ nhớ mỗi tác vụ nhỏ hơn nhiều so với $A$ (thuật toán theo hàng vẫn giữ cả $v$; trường hợp $v$ không vừa bộ nhớ để dành cho phần chia dải). Chi phí truyền thông và thời gian thực là giới hạn chung của cả ba bài toán. Google Zeitgeist cần số lần mỗi truy vấn xuất hiện, một phép đếm theo khóa; hệ thống lập chỉ mục chạy 5–10 công việc MapReduce trên hơn 20 TB; $v$ của PageRank cỡ $10^{12}$ thành phần; Spark MLlib `BlockMatrix.multiply` gửi mỗi khối tới các khối kết quả cần nó. Nguồn từng hàng: DG04 §6 (Zeitgeist), §6.1 (indexing, 5–10 công việc MapReduce, hơn 20 TB); MMDS §2.3, tr. 31, chú thích 3; Spark, mã nguồn `BlockMatrix.scala`, `BlockMatrix.multiply` gửi mỗi khối tới các khối kết quả cần nó. Không nêu số hiệu năng ngoài nguồn.
- **Số đếm:** ≈ 59 (trần 60). **Mục tiêu:** —(bối cảnh; NT34: phục vụ bước 1 và 3 bắt buộc của NT-DSFA-14). note: §1.2–§1.4 (đoạn ứng dụng, dòng giới hạn của Định nghĩa 02.3–02.5); `lec-02-topic-01`.
- **Quyết định:** vòng 1 (#12): đổi thành bảng so sánh có cột giới hạn và vai trò trong hệ thống; giới hạn không thêm dòng ở `s01-08`–`s01-10` (trang có hình đã sát trần). Vòng 2 (#9): sửa lỗi gõ `$N\approx10^{12}$`; thêm cột "Góp vào" (1, 1, $N$), tách tính chất khỏi cột Giới hạn; giới hạn của bài 2 là "$A$ vượt bộ nhớ", khớp bộ nhớ $N$ của thuật toán theo hàng; bỏ "132 ngày một máy"; cột Hệ thống gộp vai trò (Zeitgeist, PageRank, MLlib); "bản ghi hàng $i$". Vòng 3: ô MLlib "khối, chia cả $j$" báo trước khối vuông (`numMidDimSplits`). Vòng 3: cột theo thứ tự bài toán → giới hạn → hệ thống → số hạng → "Bản ghi góp vào" (tiêu đề nói rõ đếm gì); "khối con" (ma trận); dòng khẳng định rút để bù.

### Mạch 2 — Đếm từ bằng MapReduce (`#/2`, 12 trang, 25 phút)

Vòng đầy đủ NT-DSFA-14 cho thuật toán chính của bài toán đếm từ: tính chất (bước 4: Bổ đề 02.7), ý tưởng (bước 5: Map, nhóm theo khóa, Reduce, hàm phân phối, một trang có hình), mã giả (bước 6: hai trang listing), chạy tay (▶ Ví dụ 02.6), cài đặt (bước 7), đánh giá (bước 8: tính đúng, chi phí truyền thông, thời gian pha, trường hợp xấu nhất do lệch tải), bài tập (bước 10: Bài tập 02.1). Ứng với mục `##` 2 của ghi chú "Đếm từ bằng một công việc MapReduce". Ví dụ chính: hai văn bản ở `s02-05`. Câu hỏi của mạch: số lần gọi REDUCE, trả lời ở fragment 5 của `s02-05`.

#### `lec02-s02-00` — Đếm từ bằng MapReduce (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 2; `section.strand-title`, `id="mach-2"`.
- **Mặt trang:** số "2."; tên "Đếm từ bằng MapReduce"; lead (24 âm tiết): "Không máy nào tự có số đếm 2 của chó; mỗi từ là một tổng riêng, gom số hạng về một chỗ rồi cộng."; keys: "tổng bộ phận · nhóm theo khóa · hàm phân phối · thời gian pha".
- **Ghi chú diễn giả (40–100 âm tiết):** kế thừa từ mạch 1 bài toán đếm từ, hai văn bản và $C=I+H$; nhiệm vụ: một khuôn thuật toán cho mọi tổng theo khóa; đầu ra giao cho mạch 3: $H=\sum_i\ell_i$, một cặp mỗi lần xuất hiện. Nguồn: ghi chú §2.
- **Số đếm:** không tính. **Mục tiêu:** 1, 2, 3.

#### `lec02-s02-01` — Tổng bộ phận gộp theo thứ tự bất kỳ

- **Mạch / bước:** 2, bước 4 (tính chất của bài toán mà thuật toán dựa vào).
- **Mục đích:** phát biểu Bổ đề 02.7 trên sáu số và chỉ hai giả thiết của nó.
- **Việc của sinh viên:** cộng ba tổng bộ phận; kiểm phản ví dụ trung bình.
- **Đối tượng trung tâm:** dãy 2, 4, 9, 1, 3, 5 trên ba máy (Ví dụ 02.5).
- **Mặt trang:** hình `cong-sau-so-slide.svg` (trái), thêm dải mảnh dưới cùng mang ý chứng minh: ô «đổi chỗ kề»: chuỗi $3,7,14=7,3,14=7,14,3$, mỗi dấu bằng một lần đổi chỗ kề, nhãn cuối «mọi thứ tự», nhãn nhỏ «Reduce dùng»; ô «đổi nhóm» ((3 + 7) + 14 và 3 + (7 + 14), cùng 24); ô «bản sao: 26» kèm nhãn «mỗi số một lần». Cột phải:
  - công thức hiển thị $\underbrace{(x\oplus y)\oplus z=x\oplus(y\oplus z)}_{(1)}\qquad\underbrace{x\oplus y=y\oplus x}_{(2)}$, `.formula-legend` "(1) kết hợp (associative); (2) giao hoán (commutative)".
  - "**Bổ đề.** $\oplus$ có (1), (2), mỗi số góp một lần: mọi cách gộp cùng kết quả."
  - "Trung bình không kết hợp:" công thức hiển thị $\mathrm{tb}(x,x')=\dfrac{x+x'}{2}:\qquad\mathrm{tb}(\mathrm{tb}(2,4),9)=6\ne4{,}25=\mathrm{tb}(2,\mathrm{tb}(4,9))$ (ký hiệu của ghi chú)
- **Ghi chú diễn giả:** Bổ đề 02.7: (a) gộp từng đoạn rồi gộp kết quả bằng gộp cả dãy; (b) hoán vị không đổi kết quả; ý chứng minh: mọi hoán vị là chuỗi đổi chỗ hai phần tử kề nhau. Trung bình của 3 và 9 là 6; của 2 và 6,5 là 4,25. Phép "lấy phần tử đầu" kết hợp nhưng không giao hoán. Đếm $a_1$ hai lần (bản sao) cho 26: mỗi số hạng phải góp đúng một lần. "Mọi cách gộp" gồm mọi cách chia thành đoạn và mọi thứ tự; dải dưới hình đi đúng hai bước chứng minh. Trung bình là 5. Nguồn: ghi chú Ví dụ 02.5, Định nghĩa 02.6, Bổ đề 02.7; MMDS §2.2.4, tr. 27.
- **Số đếm:** ≈ 30 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 2. note: §2.1; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#16): Bổ đề lên mặt trang; phản ví dụ trung bình viết bằng lời; hình thêm ô «bản sao: 26»; ý chứng minh ở ghi chú diễn giả (trang đã ở trần 30); ý "mỗi từ một tổng riêng" ở dòng dẫn `s02-00`. Vòng 2 (#10): Bổ đề có giả thiết "mỗi số góp một lần"; phản ví dụ ghi dãy 2, 4, 9 trong công thức hiển thị, bỏ "đúng 5"; ý chứng minh thành dải nhãn trên hình; bảng hai tính chất thành công thức hiển thị có chú giải để bù chữ (đo vượt 30 nếu giữ bảng). Vòng 3: Bổ đề nêu đủ giả thiết "$\oplus$ có (1), (2)" (câu cũ đọc theo nghĩa đen bị phản ví dụ trung bình bác); định nghĩa $\mathrm{tb}$ vào công thức hiển thị để bù chữ. Dải chứng minh thành chuỗi đổi chỗ kề «mọi thứ tự», nhãn «Reduce dùng» báo trước chỗ dùng Bổ đề (nhãn không tính số đếm).

#### `lec02-s02-02` — Map, nhóm theo khóa, Reduce

- **Mạch / bước:** 2, bước 5 (ý tưởng và phần hệ thống).
- **Mục đích:** đặt ba pha và hàm phân phối trên đường đi của một khóa trước khi viết mã giả.
- **Việc của sinh viên:** theo dõi cặp (chó, 1) từ hai máy về một tác vụ Reduce.
- **Mặt trang:** hình `y-tuong-mapreduce-slide.svg` (toàn chiều ngang, cao 55 %): ba cột Map, nhóm theo khóa, Reduce; «người viết» trên hai cột Map, Reduce, «hệ thống» trên cột giữa; «cùng khóa, cùng đích» cạnh $h$; dải trên bốn nhãn rời «một máy», «tách từ», «sắp xếp», «đếm», ba nhãn sau đứng thẳng trên cột Map, nhóm theo khóa, Reduce, nối bằng nét đứt; reducer của chó ở tác vụ 1 mang nhãn «$L_\kappa$: [1, 1]»; tác vụ 0 có hai hộp reducer riêng cho hai khóa xám $\kappa_2$, $\kappa_3$. Dưới hình:
  - "Map phát cặp khóa–giá trị (key-value pair)."
  - "Hàm phân phối (partitioning function) $h$ gửi khóa $\kappa$ tới tác vụ Reduce $h(\kappa)$."
  - "Reducer: một lần gọi Reduce trên $(\kappa,L_\kappa)$."
- **Ghi chú diễn giả:** dải trên cùng của hình là lệnh một máy `tách từ | sort | uniq -c`; ba cột dưới là cùng việc trên nhiều máy, nhãn «người viết» trên Map và Reduce, «hệ thống» trên nhóm theo khóa. Thường $h(\kappa)$ là băm của $\kappa$ lấy dư cho $r$; hàm băm của Bài 01 là một hàm phân phối. Một tác vụ Reduce chạy nhiều reducer. Trong Hadoop pha chuyển dữ liệu trung gian gọi là shuffle. Nguồn: ghi chú Định nghĩa 02.8, 02.9, 02.10; MMDS §2.2.1–2.2.4, tr. 25–27.
- **Số đếm:** ≈ 28 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 1. note: §2.2, Đ 02.8–02.10; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#17): gộp hai trang ý tưởng cũ; hình chỉ tô đường của chó (các khóa khác xám, nhãn «cùng khóa, cùng đích»), nên câu hỏi số lần gọi REDUCE ở `s02-05` còn giá trị. Vòng 2 (#11): nhãn «$L_\kappa$: [1, 1]» giới thiệu $L_\kappa$; nhãn 7 âm tiết tách thành bốn nhãn; hai hộp reducer ở tác vụ 0 (một tác vụ, nhiều reducer) mà không lộ số lần gọi. Vòng 3: mặt trang tả đủ hình (ba cột, «người viết», «hệ thống», «cùng khóa, cùng đích»); nhãn dải trên đứng thẳng trên cột tương ứng để đọc được phép ánh xạ một máy sang nhiều máy.

#### `lec02-s02-03` — Thuật toán: công việc MapReduce

- **Mạch / bước:** 2, bước 6 (mã giả), trang 1/2.
- **Mặt trang:** "**Đầu vào:** dãy cặp $X$; $m$, $r$ tác vụ Map, Reduce; $h$." "**Đầu ra:** dãy $Y$." (hai `<p>`). Hai cột `div.ex-grid2`:

  Cột trái:
  ```
  CÔNG-VIỆC-MAPREDUCE(X, MAP, REDUCE, m, r, h)
  1  X₁,…,Xₘ ← CHIA-ĐẦU-VÀO(X, m)       ▷ chia đầu vào
  2  song song với p = 1,…,m:          ▷ chạy Map
  3      Zₚ ← CHẠY-MAP(Xₚ, MAP)
  4  G₀,…,G[r−1] ← PHÂN-PHỐI-VÀ-NHÓM(Z₁,…,Zₘ, h, r)
                                       ▷ phân phối và nhóm
  5  song song với z = 0,…,r−1:        ▷ chạy Reduce
  6      Y_z ← CHẠY-REDUCE(G_z, REDUCE)
  7  trả dãy nối Y₀,…,Y[r−1]

  CHIA-ĐẦU-VÀO(X, m)
  1  chia các vị trí của X thành m đoạn liền nhau
       X₁,…,Xₘ (có thể rỗng), mỗi vị trí đúng một đoạn
  2  trả X₁,…,Xₘ
  ```
  Cột phải:
  ```
  CHẠY-MAP(Xₚ, MAP)
  1  Zₚ ← dãy rỗng
  2  với mỗi cặp (κ, x) của Xₚ:
  3      nối MAP(κ, x) vào Zₚ
  4  trả Zₚ

  CHẠY-REDUCE(G_z, REDUCE)
  1  Y_z ← dãy rỗng
  2  với mỗi (κ, L_κ) ∈ G_z:
  3      nối REDUCE(κ, L_κ) vào Y_z
  4  trả Y_z
  ```
- **Dòng dưới listing:** "Người viết MAP, REDUCE; hệ thống làm phần còn lại của công việc (job)."
- **Ghi chú diễn giả:** đọc listing theo bốn nhãn bước; hai vòng "song song" là các tác vụ chạy đồng thời trên nhiều máy; MAP và REDUCE là tham số, nên cùng khuôn dùng cho mạch 3–7. Nguồn: ghi chú Thuật toán 02.11.
- **Số đếm:** ≈ 30 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 13 dòng, cột phải 9 dòng. **Mục tiêu:** 1. note: §2.2, TT 02.11; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#18): dòng nối của CHIA-ĐẦU-VÀO không đánh số, thêm vế "mỗi vị trí đúng một đoạn" (tính đúng `s02-07` dùng vế này); chữ ký giữ sáu tham số như Thuật toán 02.11 (không thêm COMBINE). Vòng 2 (#12): dòng Đầu vào nhắc nghĩa $m$, $r$ (NT9); bù chữ: MAP, REDUCE rời khỏi dòng Đầu vào (đã ở chữ ký và dòng dưới listing), "Người lập trình" thành "Người viết". Vòng 3: "dãy cặp" ở Đầu vào, "dãy" ở Đầu ra; $m$, $r$ viết gộp (giữ trung vị ≤ 30).

#### `lec02-s02-04` — Thuật toán: công việc MapReduce (tiếp)

- **Mạch / bước:** 2, bước 6, trang 2/2.
- **Mặt trang:** hai cột:

  Cột trái:
  ```
  PHÂN-PHỐI-VÀ-NHÓM(Z₁,…,Zₘ, h, r)
  1  với mỗi p, mỗi cặp (κ, x) của Zₚ:
  2      gửi (κ, x) tới tác vụ Reduce h(κ)
  3      nếu gặp κ lần đầu: L_κ ← dãy rỗng
  4      thêm x vào cuối L_κ
  5  với mỗi z: G_z ← các (κ, L_κ) có h(κ) = z
  6  trả G₀,…,G[r−1]
  ```
  Cột phải:
  ```
  MAP-ĐẾM-TỪ(i, dᵢ)
  1  với mỗi vị trí của dᵢ, theo thứ tự:
  2      phát (w, 1), w là từ ở vị trí đó
     ▷ dᵢ rỗng: không phát cặp nào

  REDUCE-CỘNG(κ, L)
     ▷ L khác rỗng: từ vắng không có nhóm
  1  tổng ← phần tử đầu của L
  2  với mỗi phần tử x còn lại của L:
  3      tổng ← tổng + x
  4  phát (κ, tổng)
  ```
- **Dòng dưới listing:** "**Diễn giải:** đếm từ gọi CÔNG-VIỆC-MAPREDUCE với $X=((1,d_1),\ldots,(n,d_n))$, MAP-ĐẾM-TỪ, REDUCE-CỘNG." "Map không cộng trước; khóa là từ $w$, Reduce cộng $L_w$ theo thứ tự bất kỳ, nhờ Bổ đề." (hai `<p>`). Trường hợp biên nằm ở hai chú thích trong listing.
- **Ghi chú diễn giả:** bảng chi phí của ghi chú: $\sum_i\ell_i$ lần phát, $\sum_i\ell_i$ cặp gửi, $\sum_i\ell_i-\lvert\mathcal W\rvert$ phép cộng. REDUCE-CỘNG lấy phần tử đầu của $L$, nên cần $L$ khác rỗng: một từ không xuất hiện không có nhóm. Phép cộng trước ở Map là cải tiến của mạch sau. Nguồn: ghi chú Thuật toán 02.11.
- **Số đếm:** ≈ 29 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 7 dòng, cột phải 10 dòng. **Mục tiêu:** 1, 4. note: §2.2, TT 02.11.
- **Quyết định:** vòng 1 (#19): dòng "Diễn giải:" nêu lời gọi của đếm từ (NT-DSFA-14 bước 6, gọi lại hàm con) và ý "Map không cộng trước". Vòng 2 (#13, #14): nối Bổ đề vào REDUCE-CỘNG; trường hợp biên thêm "từ vắng không có nhóm"; không ghi "mạch 3" trên mặt trang (VP8). Bù chữ: hai trường hợp biên thành chú thích ▷ trong listing, cạnh đúng thủ tục chúng nói tới. Vòng 3: "khóa là từ $w$" nối ký hiệu $L_\kappa$ của listing với $L_w$.

#### `lec02-s02-05` — Ví dụ: hai văn bản, chạy tay ▶

- **Mạch / bước:** 2, bước 6 (chạy tay ngay sau listing); `data-handrun="true"`; câu hỏi của mạch 2 (NT33); ví dụ chính của mạch (NT23).
- **Mục đích:** chạy CÔNG-VIỆC-MAPREDUCE trên hai văn bản theo bốn nhãn bước.
- **Việc của sinh viên:** dự đoán số lần gọi REDUCE; người giảng dừng hỏi sau lớp 2 (nhãn «5 cặp» vừa hiện, trước khi lớp 3 lộ ba nhóm).
- **Mặt trang:** "**Ví dụ.** $m=2$, $r=2$." Hộp "**Câu hỏi:** REDUCE được gọi mấy lần? (A) 2 (B) 3 (C) 5". Hình xếp lớp `figure.handrun-stack` gồm bốn lớp `vet-hai-van-ban-run-1-slide.svg` … `-run-4-slide.svg`, mỗi lớp mang nhãn bước kèm dòng listing (nhãn ≤ 5 âm tiết trong SVG, không tính vào số đếm):
  1. *chia đầu vào* («dòng 1»): «tác vụ Map 1» giữ "mèo chó mèo", «tác vụ Map 2» giữ "chó chim";
  2. *chạy Map* («dòng 2–3»): $Z_1$ = (mèo,1) (chó,1) (mèo,1); $Z_2$ = (chó,1) (chim,1); nhãn «5 cặp»;
  3. *phân phối và nhóm* («dòng 4»): $h$ gửi mèo, chim tới tác vụ 0, chó tới tác vụ 1; $G_0$ = mèo: [1,1], chim: [1]; $G_1$ = chó: [1,1]; nhãn «giữ $c(w)$ số» cạnh chó: [1,1]; tô hai cặp chó từ hai máy;
  4. *chạy Reduce* («dòng 5–6»): $Y_0$ = (mèo,2) (chim,1); $Y_1$ = (chó,2); nhãn «chó đủ 2», viền đậm cạnh (chó, 2); không tô số lần gọi.
  - fragment 5: "**Lời giải:** (B), một lần mỗi khóa: mèo, chim, chó." và tô ba lần gọi REDUCE trên lớp 4.
- **Fragment:** 1–4 bốn lớp; 5 lời giải.
- **Hiểu nhầm của phương án sai:** (A) nhầm số reducer với số tác vụ Reduce $r=2$; (C) nhầm với số cặp trung gian.
- **Ghi chú diễn giả:** 5 cặp đi qua mạng; mỗi tác vụ Reduce nhận đủ danh sách của khóa nó giữ; đổi $h$ thành hằng 0 thì tác vụ 1 không nhận gì và đầu ra không đổi (câu hỏi tự kiểm tra 1 của §2). Nguồn: ghi chú Ví dụ 02.6.
- **Số đếm:** ≈ 27 (trang có hình: nhắm 20, trần 30; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1. note: §2.2, VD 02.6; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#20): lớp 4 không tô số lần gọi (để không lộ đáp án), nhãn lớp kèm dòng listing, nhãn "5 cặp" ở lớp 2; "$m=2$, $r=2$" tách hai công thức (`INLINEREL`). Vòng 2 (#15): lớp 4 có nhãn «khớp bài toán 1» (không ghi "mạch 1"). Vòng 3: lớp 3 thêm nhãn «giữ $c(w)$ số» cạnh «chó: [1, 1]» (bộ nhớ của reducer, NT-DSFA-14 bước 8; nhãn không tính số đếm). Vòng 3: lớp 1 ghi «tác vụ Map 1», «tác vụ Map 2» (khớp $p$ của listing; "máy" để dành cho $P$ ở trang thời gian pha); lớp 4 «chó đủ 2» khép câu của dòng dẫn mạch; câu hỏi đặt sau lớp 2.

#### `lec02-s02-06` — Cài đặt công việc MapReduce: điểm cần lưu ý

- **Mạch / bước:** 2, bước 7 (cài đặt; không mã).
- **Mặt trang:** danh sách ba mục, mỗi mục một hậu quả:
  - "Map trả dãy: tập gộp hai (mèo, 1), mèo đếm 1."
  - "$h$ là tham số, mặc định băm CRC-32 lấy dư $r$: chạy lại cùng kết quả."
  - "Hadoop Streaming sắp theo khóa: Reduce cộng các dòng cùng từ liền nhau."
- **Ghi chú diễn giả:** $h$ là tham số để vết chạy dùng được $h$ của Ví dụ 02.6; hàm mặc định dùng mã CRC-32 của khóa, lấy dư cho $r$, nên mọi lần chạy cho cùng kết quả. Nhóm theo khóa dùng một từ điển mỗi tác vụ Reduce. Tệp mô phỏng in `[('mèo', 2), ('chim', 1), ('chó', 2)]`, đúng $Y_0$ rồi $Y_1$. Bộ mã `examples/lec-02/hadoop-compose/` dựng một cụm Hadoop nhỏ trong Docker, chạy đếm từ trên hai tệp $d_1$, $d_2$ với $r=2$, cho chim 1, chó 2, mèo 2. Nguồn: ghi chú §2.3, Nhận xét 02.12; Hadoop 3.4.2, "Hadoop Streaming".
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 1. note: §2.3, NX 02.12; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#21): mỗi điểm nêu hậu quả; CRC-32 là lựa chọn của bản mô phỏng; không tên tệp mã trên mặt trang. Vòng 2 (#16): nêu hậu quả "mèo đếm 1"; CRC-32 giới thiệu là hàm băm lấy dư $r$; vế "để chạy lại vết của ví dụ" ở ghi chú diễn giả (đo vượt 40); điểm 1 viết gọn để bù.

#### `lec02-s02-07` — Tính đúng: công việc MapReduce

- **Mạch / bước:** 2, bước 8 (đánh giá: tính đúng); trần 50 (NT-DSFA-16 c).
- **Mục đích:** chứng minh mỗi khóa được Reduce đúng một lần trên đủ danh sách, theo ba nhãn bước.
- **Mặt trang:**
  - bảng theo ba nhãn bước:

    | Bước | Dùng | Bất biến |
    |---|---|---|
    | *chạy Map* | mỗi văn bản một đoạn | mỗi từ một cặp |
    | *phân phối* | $h$ là hàm | $L_w$ đủ $c(w)$ số 1 |
    | *chạy Reduce* | khóa ở một nhóm | một lần gọi mỗi khóa |
    | *cộng $L_w$* | Bổ đề: thứ tự tùy ý | ra đúng $c(w)$ |
  - "**Kết luận:** mỗi từ đúng một cặp $(w,c(w))$."
- **Ghi chú diễn giả:** chứng minh của Mệnh đề 02.13 đi theo ba bước của listing (GC29). Ba phản ví dụ: đọc hai bản sao của văn bản 1 cho mèo 4; $h$ gửi chó lúc tới tác vụ 0 lúc tới tác vụ 1 thì chó có hai lần gọi, mỗi lần 1; gọi Reduce trên một nửa danh sách mèo cho mèo 1. Hệ quả 02.14: $L_w$ gồm $c(w)$ số 1, và theo Bổ đề 02.7(b) REDUCE-CỘNG không phụ thuộc thứ tự của $L_w$. Mỗi phản ví dụ ứng với một hàng của bảng. Nguồn: ghi chú Mệnh đề 02.13, Hệ quả 02.14.
- **Số đếm:** ≈ 49 (trần 50, NT-DSFA-16 c). **Mục tiêu:** 2. note: §2.4, MĐ 02.13, HQ 02.14; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#23): hàng 3 sửa lỗi lập luận (một lần mỗi khóa vì mỗi khóa ở đúng một nhóm, không vì thứ tự); dòng Kết luận mang Hệ quả 02.14; cột phản ví dụ đo vượt 50 nên ở ghi chú diễn giả. Vòng 2 (#17): thêm hàng *cộng $L_w$* dùng Bổ đề (Bổ đề thành một bước của chứng minh); hàng 2 ghi "$L_w$ đủ $c(w)$ số 1"; dòng Kết luận rút gọn để bù. Vòng 3: hàng 1 bỏ chữ "vị trí" hai nghĩa: "mỗi văn bản một đoạn", "mỗi từ một cặp".

#### `lec02-s02-08` — Chi phí: đếm từ

- **Mạch / bước:** 2, bước 8 (đánh giá: chi phí truyền thông).
- **Mặt trang:**
  - "**Mệnh đề.** $\ell_i$: số từ của $d_i$." công thức hiển thị $\tA I=\sum_i\ell_i,\qquad\tB H=\sum_i\ell_i$
  - "$\tA I$: từ đọc vào; $\tB H$: cặp gửi đi."
  - công thức hiển thị `aligned`: $\tA I=3+2=5$ / $\tB H=5$ / $C=\tA I+\tB H=10$
  - "Reduce cộng $c(w)-1$ lần mỗi từ: $5-3=2$."
  - "**Trực quan.** Mỗi từ một cặp qua mạng."
- **Ghi chú diễn giả:** mỗi văn bản đọc một lần; mỗi từ phát một cặp và mỗi cặp tới đúng một tác vụ Reduce (Mệnh đề 02.13). Trên kho web, $H$ bằng số từ của 400 TB. Chi phí truyền thông không đo thời gian xong của công việc. Tổng số phép cộng ở Reduce là $\sum_i\ell_i-\lvert\mathcal W\rvert$. Nguồn: ghi chú Mệnh đề 02.15 và đoạn sau nó.
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** 3. note: §2.4, MĐ 02.15; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#24): nhắc nghĩa $I$, $H$ (NT9); dòng thay số `aligned`; "máy 1 gửi (mèo, 1) hai lần" là giới hạn mở mạch 3 (NT13); câu kho web ở ghi chú diễn giả (đo vượt 30). Vòng 2 (#18): dòng `aligned` có $C=I+H$; thêm số phép cộng ở Reduce ($\sum_i\ell_i-\lvert\mathcal W\rvert=5-3$), là thời gian của thuật toán chính; dòng móc nối nói "tác vụ Map 1" như trang mở mạch sau. Vòng 3: "$c(w)-1$ lần mỗi từ" cho số 3 có nghĩa (ba từ); hình chi phí riêng cho trang này ghi ở mục đề xuất vòng 3; bỏ dòng "Tác vụ Map 1 gửi (mèo, 1) hai lần." để bù (dòng mở trang đầu mạch Combine mang đúng câu này làm số kế thừa, NT13). Giữ trung vị ≤ 30: bỏ "Với" ở dòng Mệnh đề.

#### `lec02-s02-09` — Thời gian pha

- **Mạch / bước:** 2, bước 8 (đánh giá: thời gian thực).
- **Mục đích:** định nghĩa thời gian pha trên sáu số của Ví dụ 02.5.
- **Mặt trang:** hình `thoi-gian-pha-slide.svg` (trái): trên, bốn thanh 1, 1, 1, 5 giây, nhãn «pha xong»; dưới, trục thời gian đơn vị $\tau$, sáu số 2, 4, 9, 1, 3, 5 trên ba máy, coi là giá trị của một khóa (nhãn «một khóa»), ba dải cùng trục: (1) «một máy»: thanh $5\tau$, nhãn «6 số, 5 lần cộng», «$T_1=5\tau$»; (2) «Map không cộng»: một reducer nhận 6 giá trị, thanh $5\tau$, nhãn «vẫn $5\tau$»; (3) «Map cộng tại máy», dưới đó «Combine làm việc này»: pha Map ba thanh song song dài $1\tau$ ra 3, 7, 14, pha Reduce một máy hai phép cộng ra 10 rồi 24, thanh dài $2\tau$, nhãn «$T_3=3\tau$». Cột phải:
  - "**Mô hình:** mỗi phép cộng $\tau$; một pha xong khi máy chậm nhất xong; $T_P$ cộng các pha."
  - "Mức tăng tốc (speedup) $S_P=T_1/T_P$."
  - "Sáu số: $T_1=5\tau$, $T_3=3\tau$, $S_3=5/3$."
- **Ghi chú diễn giả:** bốn máy mất 1, 1, 1, 5 giây thì pha mất 5 giây. Một máy cộng sáu số bằng 5 phép cộng; ba máy: pha Map mỗi máy một phép cộng, pha Reduce hai phép cộng ($3+7$, rồi $10+14$), tổng $3\tau$. Mô hình này là một tổng như ở trang Bổ đề: Map cộng số của máy mình, khác Map của đếm từ. Nguồn: ghi chú Định nghĩa 02.16, Ví dụ 02.5, Ví dụ 02.7; MMDS §2.5.2, tr. 55–56.
- **Số đếm:** ≈ 28 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 3. note: §2.4, Đ 02.16; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#22): tách trang thời gian pha cũ thành hai trang; trang này lấy mã sau khi gộp `s02-02` và `s02-03` cũ. Vòng 2 (#13): hình có nhãn «Map cộng tại máy», «$T_1=5\tau$», «$T_3=3\tau$» và thanh một máy, nên $T_1$, $T_3$ đọc được từ hình; định nghĩa mức tăng tốc chuyển từ bảng trang sau sang đây. Vòng 3: hình thêm nhãn «Combine làm việc này» dưới «Map cộng tại máy» (Combine định nghĩa ở trang đầu mạch sau). Hình có ba dải cùng trục: một máy, Map không cộng (thuật toán chính, vẫn $5\tau$), Map cộng tại máy ($3\tau$); thời gian của thuật toán chính đứng trước, cộng tại máy hiện ra như điều kiện dẫn sang Combine.

#### `lec02-s02-10` — Cộng $n$ số trên $P$ máy và lệch tải

- **Mạch / bước:** 2, bước 8 (thời gian: tốt nhất, xấu nhất).
- **Mặt trang:**
  - công thức hiển thị $T_P=\big(\underbrace{n/P-1}_{(1)}+\underbrace{P-1}_{(2)}\big)\tau$, `.formula-legend` "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng".
  - bảng $n=16$ (số trong ô không tính):

    | $P$ | 1 | 2 | 4 | 8 | 16 |
    |---|---|---|---|---|---|
    | Map | 15 | 7 | 3 | 1 | 0 |
    | Reduce | 0 | 1 | 3 | 7 | 15 |
    | $T_P/\tau$ | 15 | 8 | 6 | 8 | 15 |
    | $S_P$ | 1 | 1,875 | 2,5 | 1,875 | 1 |
    | $T_P/\tau$, Map không cộng | 15 | 15 | 15 | 15 | 15 |
  - "**Trực quan.** Hai pha bằng nhau khi $P=\sqrt n$."
  - "**Nhận xét.** Lệch tải (skew): Map không cộng, pha Reduce $\ge(c(w^\ast)-1)\tau$, $w^\ast$ từ nhiều nhất."
- **Ghi chú diễn giả:** cộng $k$ số cần $k-1$ phép, nên có hai số hạng "$-1$". Ở $n=16$ hai pha bằng nhau tại $P=4$. Hàng cuối: Map không cộng trước, như đếm từ ở mạch này, thì reducer của một từ xuất hiện 16 lần cộng 15 lần ở mọi $P$ (Nhận xét 02.18 với $c(w^\ast)=16$); cộng trước ở Map là cải tiến kế tiếp. Bộ nhớ: reducer nhận $c(w)$ giá trị, REDUCE-CỘNG chỉ giữ một biến tổng. Trường hợp trung bình: giao khóa ngẫu nhiên cho nhiều tác vụ làm các thời gian Reduce gần nhau hơn (Nhận xét 02.18). Tổng phép cộng vẫn là $n-1$; theo AM–GM, $n/P+P\ge2\sqrt n$. Lệch tải làm pha Reduce kéo dài theo reducer chậm nhất (Nhận xét 02.18); bộ nhớ một reducer chứa $L_{w^\ast}$. Nguồn: ghi chú Mệnh đề 02.17, Nhận xét 02.18; MMDS §2.5.2.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 3. note: §2.4, MĐ 02.17, NX 02.18; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#22): thêm hai hàng pha (thay biểu đồ cột chồng), trường hợp xấu nhất do lệch tải; "lệch tải (skew)" vào bảng thuật ngữ. Vòng 2 (#13): chú giải hai số hạng theo việc của máy; đầu hàng $S_P$ rút gọn (định nghĩa ở trang trước); thêm hàng "Map không cộng"; câu lệch tải nêu hậu quả lên pha Reduce; bộ nhớ và trường hợp trung bình ở ghi chú diễn giả. Vòng 3: câu lệch tải nêu điều kiện "Map không cộng" (khi cộng tại máy, reducer của $w^\ast$ chỉ nhận $P$ tổng); vế "dù thêm máy" do hàng "Map không cộng: 15 mọi $P$" nói thay. Trường hợp trung bình (Nhận xét 02.18) ở ghi chú diễn giả, ngoại lệ ở mục 11. Định nghĩa $w^\ast$ trên mặt trang; đầu hàng "Map", "Reduce" rút để bù; hàng cuối là trường hợp xấu nhất (một từ 16 lần), nêu ở ghi chú diễn giả.

#### `lec02-s02-11` — Bài tập: chi phí truyền thông của gộp nhóm

- **Mạch / bước:** 2, bước 10 (bài tập cuối mục, có lời giải trên mặt trang).
- **Mặt trang:**
  - "**Câu hỏi:** $n$ bản ghi; Map phát $(a,b)$, gộp theo $a$. Tính $C$ khi Map không gộp."
  - "**Lời giải:** $I=n$; một cặp mỗi bản ghi: $H=n$; $C=2n$."
  - "$(1,5),(1,7),(2,4)$: $H=3$, $C=6$."
- **Ghi chú diễn giả:** cùng lập luận với Mệnh đề 02.15; nguồn: MMDS Exercise 2.5.1(c), tr. 59 (Bài tập 02.1 của ghi chú). Quy ước CS246 của Bài 01 tính thêm đầu ra; Định nghĩa 02.2 không tính.
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** 3. note: §2.4, Bài tập 02.1; `lec-02-topic-02`.
- **Quyết định:** vòng 1 (#26): giữ; người giảng dừng trước dòng "Lời giải:" để sinh viên tự tính (ghi ở đây, không ghi vào ghi chú diễn giả, VP). Vòng 3: câu hỏi bỏ "Combine" (chưa học ở mạch này), dùng "Map không gộp trước" như trang listing. Giữ trung vị ≤ 30: "gộp theo $a$", "Map không gộp".

### Mạch 3 — Hàm Combine và trạng thái gộp (`#/3`, 10 trang, 20 phút)

Vòng ngắn của cải tiến (NT-DSFA-14 bước 9) cho bài toán đếm từ, hai lượt: (a) Combine: giới hạn có số, ý tưởng, mã giả, chạy tay, tính đúng, lượng trung gian; (b) trung bình cộng: bài toán mới, giới hạn của Combine khi Reduce không có dạng gộp (câu hỏi của mạch), trạng thái tổng–số lượng, mã giả, chạy tay. Ứng với mục `##` 3 của ghi chú "Gộp cục bộ: hàm Combine và trạng thái gộp". Ví dụ chính: hai văn bản có Combine (`s03-03`); dãy 2, 4, 9 là chạy tay thứ hai (ngoại lệ NT23, mục 11). Điểm cài đặt của Combine (Hadoop có thể gọi Combine nhiều lượt; Spark `reduceByKey`, `aggregateByKey`) nằm ở ghi chú diễn giả `s03-05`, `s03-08`, vì vòng cải tiến không đòi bước cài đặt riêng. Bài tập của mạch là recitation 02.6, 02.7 (mục 12).

#### `lec02-s03-00` — Hàm Combine và trạng thái gộp (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 3; `id="mach-3"`.
- **Mặt trang:** "3."; tên "Hàm Combine và trạng thái gộp"; lead (23 âm tiết): "Combine gộp trước ở tác vụ Map: 4 cặp thay 5; trung bình theo khóa cũng gom theo khóa như đếm từ."; keys: "hàm Combine · bất biến · lượng trung gian · trạng thái tổng–số lượng".
- **Ghi chú diễn giả:** kế thừa $H=\sum_i\ell_i$ của mạch 2 và câu của Dean, Ghemawat: mỗi tác vụ Map phát hàng trăm cặp (the, 1) (DG04 §4.3); nhiệm vụ: gộp trước khi gửi, giữ đúng kết quả; đầu ra: $H$ còn một cặp mỗi khóa mỗi tác vụ, và cách thiết kế trạng thái gộp dùng lại ở mạch 4 và recitation. Nguồn: ghi chú §3.
- **Số đếm:** không tính. **Mục tiêu:** 2, 4.
- **Quyết định:** vòng 3: lead "gom theo khóa như đếm từ" thay "là tổng theo khóa" (trung bình là $\phi$ của một tổng cặp, không phải tổng; câu cũ còn đẩy về phương án (A) của câu hỏi mạch).
- **Quyết định:** vòng 2 (#19): lead không lộ đáp án câu hỏi của mạch; trung bình là biến thể của đếm từ.

#### `lec02-s03-01` — Hàm Combine gộp trước khi gửi

- **Mạch / bước:** 3, bước 9 (giới hạn kế thừa có số và ý tưởng của cải tiến).
- **Mặt trang:** dòng mở: "Tác vụ Map 1 gửi (mèo, 1) hai lần." Hình `combine-y-tuong-slide.svg` (trái): một tác vụ Map phát sáu cặp, bốn (the, 1) và hai (a, 1); hộp Combine gộp thành (the, 4), (a, 2), viền đậm, nhãn «6 cặp còn 2»; nhãn «từ phổ biến» cạnh bốn thẻ (the, 1); dưới hình, dải năm ô «Map», «Combine», «phân phối», «nhóm», «Reduce», ô «Combine» viền đậm, nhãn «chèn sau Map». Cột phải:
  - "**Định nghĩa.** Hàm Combine (combiner) gộp cặp cùng khóa tại tác vụ Map; được gọi 0, 1 hay nhiều lần."
- **Ghi chú diễn giả:** Bổ đề 02.7 cho phép gộp các giá trị cùng khóa theo nhóm bất kỳ, kể cả nhóm nằm ở một tác vụ Map (nhãn hình «gộp nhóm nào cũng được»). Combine khác Reduce ở chỗ chỉ thấy cặp của một tác vụ, nên hai cặp (chó, 1) từ hai tác vụ chỉ gặp nhau ở Reduce. Ví dụ trên hình theo DG04 §4.3: từ "the" lặp nhiều lần trong một tác vụ. Nguồn: ghi chú Định nghĩa 02.19; MMDS §2.2.4, tr. 27.
- **Số đếm:** ≈ 29 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 4. note: §3.1, Đ 02.19; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#27): thêm dòng giới hạn kế thừa và vế "0, 1 hay nhiều lần" (giả thiết của tính đúng); hình vẽ lại, nhãn «6 cặp còn 2» và dải năm bước; giữ "the" để không lộ chạy tay `s03-03`. Vòng 2 (#20): dòng mở nói "tác vụ Map", không "máy"; mô tả hình đủ thành phần; nguồn DG04 ở ghi chú diễn giả. Vòng 3: nhãn «từ phổ biến» cạnh bốn thẻ (the, 1), cho thấy vì sao một khóa có nhiều cặp (ghi chú §2.4).

#### `lec02-s03-02` — Thuật toán: công việc có Combine

- **Mạch / bước:** 3, bước 9 (mã giả).
- **Mặt trang:** "**Đầu vào:** thêm COMBINE; với đếm từ, COMBINE là REDUCE-CỘNG." (một `<p>`)

  ```
  CHẠY-MAP-CÓ-COMBINE(Xₚ, MAP, COMBINE)
     ▷ thay CHẠY-MAP ở bước chạy Map
  1  Zₚ ← CHẠY-MAP(Xₚ, MAP)
  2  với mỗi khóa κ của Zₚ:      ▷ chỉ các cặp của tác vụ p
  3      M_κ ← dãy các giá trị của κ trong Zₚ
  4  Z'ₚ ← dãy nối các COMBINE(κ, M_κ)
          qua mọi khóa κ của Zₚ
  5  trả Z'ₚ
  ```
- **Dòng dưới listing:** "Mã giả gọi COMBINE một lần mỗi khóa; hệ thống thật gọi 0, 1 hay nhiều lần."
- **Ghi chú diễn giả:** đây là cách gọi đơn giản nhất; hệ thống thật có thể gọi khác (Nhận xét 02.26), và chứng minh tính đúng phủ mọi cách gọi. Chi phí thêm ở đếm từ: $\lvert Z_p\rvert-\lvert\mathcal W(X_p)\rvert$ phép cộng mỗi tác vụ. Nguồn: ghi chú Thuật toán 02.20.
- **Số đếm:** ≈ 27 (trang listing: chữ ngoài `pre`, trần 40). Một cột, 8 dòng. **Mục tiêu:** 4. note: §3.1, TT 02.20; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#28, #5): dòng "Đầu vào:" nêu COMBINE của đếm từ; chú thích "chỉ các cặp của tác vụ p"; câu dưới listing viết lại (tránh `NOTECOPY`); dòng nối không đánh số. Vòng 2 (#21): dòng dưới listing gỡ mâu thuẫn với "gọi 0, 1 hay nhiều lần" của trang trước, nối sang giả thiết 2 của trang tính đúng. Bù chữ: dòng "Bước *chạy Map* gọi …" thành chú thích ▷ dưới chữ ký; dòng Đầu vào viết gọn. Vòng 3: "với đếm từ, COMBINE là REDUCE-CỘNG" (bản trước đọc được thành "Reduce là REDUCE-CỘNG"); "0, 1 hay nhiều lần" trùng chữ định nghĩa ở trang trước.

#### `lec02-s03-03` — Ví dụ: hai văn bản có Combine, chạy tay ▶

- **Mạch / bước:** 3, chạy tay ngay sau listing; `data-handrun="true"`; ví dụ chính của mạch.
- **Mặt trang:** "**Ví dụ.** hai văn bản, $m=2$, $r=2$; COMBINE là REDUCE-CỘNG." Hình xếp lớp `figure.handrun-stack` gồm bốn lớp `combine-run-1-slide.svg` … `-run-4-slide.svg`, mỗi lớp mang tên thủ tục và dòng listing (nhãn ≤ 5 âm tiết, không tính vào số đếm):
  1. «CHẠY-MAP» («dòng 1»): tác vụ 1 phát (mèo, 1), (chó, 1), (mèo, 1); tác vụ 2 phát (chó, 1), (chim, 1); nhãn «5 cặp»;
  2. «COMBINE» («dòng 2–4»): ở tác vụ 1, giữa ba thẻ Map và hai thẻ gửi, hai ô nhỏ «mèo: [1, 1]», «chó: [1]» (danh sách $M_\kappa$ của dòng 3); hai thẻ (mèo, 1) chập thành (mèo, 2), viền đậm, nhãn «gộp mèo»; tác vụ 2 có «chó: [1]», «chim: [1]», nhãn «không gộp»;
  3. «PHÂN-PHỐI-VÀ-NHÓM»: $h$ gửi mèo, chim tới tác vụ Reduce 0; hai thẻ (chó, 1) từ hai tác vụ về tác vụ Reduce 1, viền đậm, nhãn «từ hai tác vụ»; bộ đếm «4 cặp gửi»;
  4. «CHẠY-REDUCE»: mèo: [2] ra (mèo, 2); chó: [1, 1] ra (chó, 2); chim: [1] ra (chim, 1); nhãn «đầu ra như cũ».

  dòng dưới hình (fragment 4, cùng lớp 4): "$\tB H$: 5 cặp còn 4; đầu ra như cũ."
- **Fragment:** 1–4 bốn lớp; dòng $H$ hiện cùng lớp 4.
- **Ghi chú diễn giả:** Combine ở tác vụ 2 không giảm gì vì $d_2$ không có từ lặp; hai cặp (chó, 1) vẫn đi qua mạng vì nằm ở hai tác vụ, chỉ gặp nhau ở Reduce. Tệp mã in `[('mèo', 2), ('chó', 1)]` cho $Z'_1$. Phương án lùi nếu hình xếp lớp không đọc được ở 390 px: bảng ba cột "Map phát | Gom theo khóa | Gửi đi", mỗi hàng một fragment, đo ≤ 40. Nguồn: ghi chú Ví dụ 02.8.
- **Số đếm:** ≈ 19 (trang có hình: nhắm 20, trần 30; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 4. note: §3.1, VD 02.8; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#29): sửa nghĩa cột (Map phát, Combine gửi đi; Reduce gom, phát); nhấn chó vẫn hai cặp. Vòng 2 (#22): bảng thành hình xếp bốn lớp, nhãn lớp theo tên thủ tục; mặt trang chỉ giữ dòng ví dụ và dòng $H$. Vòng 3: lớp 2 hiện danh sách $M_\kappa$ (chạy tay đi qua đủ ba dòng của COMBINE); bộ đếm «4 cặp gửi» ở lớp phân phối (nơi đo $H$); tên lớp 3, 4 theo tên thủ tục; mặt trang nêu COMBINE là REDUCE-CỘNG.

#### `lec02-s03-04` — Tính đúng: Combine giữ nguyên kết quả

- **Mạch / bước:** 3, bước 8 trong vòng cải tiến (tính đúng); trần 50.
- **Mặt trang:**
  - "**Giả thiết:**" rồi danh sách:
    - "$\oplus$ kết hợp, giao hoán; Reduce phát $\phi(\bigoplus L)$, $\phi$: bước cuối."
    - "Combine thay nhóm $G$ chờ gửi bằng $\bigoplus G$."
  - "**Bất biến:** $W_\kappa$, giá trị chờ gửi ở mọi tác vụ, $\bigoplus W_\kappa=\bigoplus L_\kappa$."
  - bảng ba bước, hai hàng cuối là khóa mèo và khóa chó của hai văn bản:

    | Khởi tạo | Duy trì | Kết thúc |
    |---|---|---|
    | $W_\kappa=L_\kappa$: Map vừa phát | gộp nhóm nào: tổng giữ | phát $\phi(\bigoplus L_\kappa)$ |
    | mèo: $[1,1]$ | $[2]$ | $2$ |
    | chó: $[1]$, $[1]$ | $[1]$, $[1]$ | $2$ |
- **Ghi chú diễn giả:** $\phi$ là bước cuối ở Reduce; ở đếm từ $\phi$ đồng nhất. $W_\kappa$ khác rỗng vì Combine thay mỗi nhóm bằng một giá trị; Combine gọi mấy lần cũng được (đã nói ở trang đầu mạch và dòng dưới listing). $W_\kappa$ là dãy các giá trị khóa $\kappa$ đang chờ gửi, gom ở mọi tác vụ; khởi tạo là đúng các giá trị Map vừa phát, nên $\bigoplus W_\kappa=\bigoplus L_\kappa$ nhờ Bổ đề 02.7. Khóa chó: hai tác vụ mỗi nơi một giá trị, Combine không gộp được, tổng vẫn 2. Duy trì dùng Bổ đề 02.7(c) cho phân hoạch gồm nhóm vị trí bị thay và các nhóm một phần tử, rồi Bổ đề 02.7(b); số lần gọi hữu hạn nên vòng dừng. Đếm từ là $E=\mathbb N$, $\oplus=+$, $\phi$ đồng nhất. Reduce đếm số phần tử thì hỏng: không Combine mèo 2, có Combine mèo 1. Ghi chú viết $M_\kappa$ cho cả danh sách ở CHẠY-MAP-CÓ-COMBINE và trong bất biến; trang này dùng $W_\kappa$ cho bất biến (mục 12). Nguồn: ghi chú Mệnh đề 02.21; CLRS Chương 2 (bất biến vòng lặp).
- **Số đếm:** ≈ 50 (trần 50, NT-DSFA-16 c). **Mục tiêu:** 2. note: §3.1, MĐ 02.21; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#30): định nghĩa $\phi$ ($\phi$ là bước cuối ở Reduce), vế "gọi mấy lần cũng được"; đổi ký hiệu bất biến thành $W_\kappa$; ba bước thành bảng có hàng mèo. Vòng 2 (#23): giả thiết 2 nói Combine thay *một phần*, gọi mấy lần cũng được; $W_\kappa$ "ở mọi tác vụ"; ô Khởi tạo, ô Duy trì viết lại; thêm hàng chó; bù bằng cách bỏ "($\phi$ đồng nhất ở đếm từ)" (xuống ghi chú diễn giả), gộp hai nhãn "Giả thiết:", ô Kết thúc chỉ ghi số; "gọi tùy ý" thay "mấy lần cũng được"; ô Duy trì "tổng không đổi" (đo vượt 50 với "gộp một phần: tổng không đổi"). Vòng 3: giả thiết 1 nhắc lại "$\phi$: bước cuối" (lần dùng đầu của $\phi$); giả thiết 2 dùng $G$ (nhóm chờ gửi) thay $L$ để $L$ chỉ còn một nghĩa; ô Duy trì "gộp nhóm nào: tổng giữ" đặt Bổ đề vào đúng chỗ dùng; ô Kết thúc "phát $\phi(\bigoplus L_\kappa)$". Bù chữ: "khác rỗng" và "gọi tùy ý" sang ghi chú diễn giả.

#### `lec02-s03-05` — Lượng dữ liệu trung gian khi có Combine

- **Mạch / bước:** 3, bước 9 (độ phức tạp của cải tiến: tốt nhất, xấu nhất).
- **Mặt trang:**
  - công thức hiển thị $\sum_{p=1}^m\underbrace{\lvert\mathcal K(Z_p)\rvert}_{(1)}\le\tB{H}\le\underbrace{\lvert Z\rvert}_{(2)}$, `.formula-legend` "(1) số khóa khác nhau ở tác vụ $p$; (2) cặp Map phát".
  - bảng:

    | Trường hợp | $\tB H$ | Cộng thêm ở Map |
    |---|---|---|
    | $d_1$, $d_2$, Combine đủ | $2+2=4$ | 1 |
    | $d_1$, $d_2$, tác vụ 1 bỏ Combine | 5 | 0 |
    | tốt nhất, $\lvert\mathcal K(Z_p)\rvert=1$ | $m$ | $\lvert Z\rvert-m$ |
    | xấu nhất, $\lvert\mathcal K(Z_p)\rvert=\lvert Z_p\rvert$ | $\lvert Z\rvert$ | 0 |
  - "**Trực quan.** Combine không gộp qua hai tác vụ."
- **Ghi chú diễn giả:** tài liệu Hadoop không bảo đảm mỗi bản ghi qua Combine; Combine có thể chạy nhiều lượt ghi tràn, kể cả ở phía Reduce, và chứng minh ở trang trước vẫn áp dụng vì mỗi lần gọi thay một phần bằng $\bigoplus$ của nó. Tốt nhất: mỗi tác vụ chỉ một khóa; xấu nhất: không từ nào lặp trong một tác vụ. Bộ đếm Hadoop trên hai văn bản: Map output 5, Combine output 4, Reduce output 3. Spark dùng `reduceByKey` cho cùng việc. Nguồn: ghi chú Mệnh đề 02.22, Nhận xét 02.26, câu hỏi tự kiểm tra 3 của §3.1; Hadoop 3.4.2 "MapReduce Tutorial"; Spark "RDD Programming Guide".
- **Số đếm:** ≈ 38 (trần 40). **Mục tiêu:** 3, 4. note: §3.1, MĐ 02.22, NX 02.26; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#31): hai đầu khoảng bằng tình huống cụ thể, tốt nhất và xấu nhất, câu Trực quan mới; dòng phép cộng ở Map và hình hai thanh không lên mặt trang. Vòng 2 (#24): bảng bốn hàng có nhãn trường hợp và cột "Cộng thêm ở Map" (1 phép cộng mèo; 0 khi bỏ Combine); tốt nhất, xấu nhất viết bằng $\lvert\mathcal K(Z_p)\rvert$ để ô ≤ 6 chữ. Vòng 3: chú giải (1) "số khóa khác nhau"; ô $H$ ghi $2+2=4$ (cận dưới đạt được, chó tính hai lần).

#### `lec02-s03-06` — Combine phát trung bình cục bộ

- **Mạch / bước:** 3, bước 1 cho bài toán mới (trung bình) và giới hạn của Combine; câu hỏi của mạch 3 (NT33).
- **Mặt trang:**
  - "**Đầu vào:** $n\ge1$ số, chung khóa $\kappa_0$."
  - "**Đầu ra:** trung bình $\mu$."
  - "$\mu=5$ trên:"

    | tác vụ 1 | tác vụ 2 |
    |---|---|
    | $[2,4]$ | $[9]$ |
  - hộp "**Câu hỏi:** tác vụ gửi trung bình cục bộ, Reduce lấy trung bình của chúng: ra? (A) 5 (B) 6 (C) 4,25"
- **Hiểu nhầm của phương án sai:** (A) tin rằng Reduce nào cũng dùng làm Combine được; (C) nhớ nhầm phản ví dụ thứ tự gộp của `s02-01` (trung bình lồng trên cùng dãy cho 4,25).
- **Ghi chú diễn giả:** Map phát $(\kappa_0,a_i)$, Reduce lấy trung bình; trung bình không kết hợp (Ví dụ 02.5), nên Reduce này không có dạng $\phi(\bigoplus L)$ với cùng $\oplus$. Nguồn: ghi chú Ví dụ 02.9.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 4. note: §3.2, VD 02.9; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#32): phát biểu bài toán trung bình bằng "Đầu vào:", "Đầu ra:" (mỗi nhãn một `<p>`). Vòng 2 (#25): câu hỏi nói rõ Reduce lấy trung bình; giữ phương án 4,25; bỏ nhãn "Ví dụ." và chữ "chung" để bù. Vòng 3: "chung khóa $\kappa_0$" cho thấy bài cùng dạng đếm từ; giữ (C) 4,25 (trang Bổ đề tính đúng $\mathrm{tb}(2,\mathrm{tb}(4,9))=4{,}25$).

#### `lec02-s03-07` — Trạng thái tổng–số lượng

- **Mạch / bước:** 3, bước 9 (ý tưởng của cải tiến thứ hai); lời giải câu hỏi của mạch.
- **Mặt trang:** "**Lời giải:** (B)." và công thức hiển thị $\dfrac{3+9}{2}=6\ne5$. Hình `trang-thai-slide.svg` (trái): thẻ rộng theo $c$; nhánh sai 3 và 9 ra 6, thẻ 3 hẹp như một số, nhãn «mất số lượng», «chia quá sớm»; nhánh đúng (6, 2), (9, 1) ra (15, 3), 5. Cột phải:
  - công thức hiển thị $(s,c)\oplus(s',c')=(s+s',\,c+c'),\qquad\phi(s,c)=s/c$
  - "Trạng thái gộp: gộp tiếp được; $(s,c)$: tổng, số phần tử."
  - "$(2,1)\oplus(4,1)=(6,2)$, $\phi(6,2)=3$."
  - "**Trực quan.** $\oplus$ cộng từng thành phần: kết hợp, giao hoán, Combine dùng được."
- **Ghi chú diễn giả:** trung bình cục bộ 3 thay hai số nhưng được Reduce tính như một (nhãn hình «mất số lượng»). $\oplus$ cộng từng thành phần nên thỏa giả thiết tính đúng của Combine; trạng thái gộp là giá trị trung gian đủ để gộp hai nhóm rời nhau, kèm hàm hoàn tất (finalizer) $\phi$ chia ở Reduce. Nguồn: ghi chú Định nghĩa 02.23.
- **Số đếm:** ≈ 30 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 4. note: §3.2, Đ 02.23; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#33): giữ dòng thay số (NT31); lời giải viết thành công thức hiển thị (`INLINEREL`); hình mang ý «mất số lượng»; câu Trực quan mới. Vòng 2 (#26): dòng thay số là phép gộp cục bộ ở tác vụ 1, $(6,2)\oplus(9,1)$ để dành cho chạy tay; câu Trực quan nối tới giả thiết tính đúng của Combine ("Combine dùng được", bản dài hơn đo vượt 30); thẻ rộng theo $c$ trên hình. Vòng 3: dòng chú giải nêu khái niệm chung "gộp tiếp được"; hình thêm «chia quá sớm» (nhánh sai), «gộp tiếp được» trên (6, 2), «chia ở cuối» trước 5.

#### `lec02-s03-08` — Thuật toán: trung bình cộng bằng trạng thái

- **Mạch / bước:** 3, bước 9 (mã giả).
- **Mặt trang:** "**Đầu vào:** $n\ge1$ cặp $(i,a_i)$." "**Đầu ra:** $(\kappa_0,\mu)$." (hai `<p>`)

  Cột trái:
  ```
  Gọi CÔNG-VIỆC-MAPREDUCE(X, MAP-TRẠNG-THÁI,
        REDUCE-TRUNG-BÌNH, m, r, h)
        ▷ có Combine: COMBINE-TRẠNG-THÁI

  MAP-TRẠNG-THÁI(i, aᵢ)
  1  phát (κ₀, (aᵢ, 1))     ▷ mọi số chung khóa κ₀
     ▷ Combine có thể không chạy:
       Reduce nhận thẳng (aᵢ, 1)
  ```
  Cột phải:
  ```
  COMBINE-TRẠNG-THÁI(κ₀, L)
  1  phát (κ₀, ⊕L)

  REDUCE-TRUNG-BÌNH(κ₀, L)
     ▷ dãy rỗng: không nhóm, đầu ra rỗng
  1  (s*, c*) ← ⊕L
  2  phát (κ₀, s*/c*)
  ```
  - "Không Combine: $\tB H=n$; có Combine: $\tB H\le m$; $n-1$ phép $\oplus$, một phép chia." "Mỗi trạng thái chỉ hai số."
- **Ghi chú diễn giả:** đúng theo Hệ quả 02.25: ba hàm thỏa các giả thiết của Mệnh đề 02.21. Combine không chạy thì Reduce nhận thẳng các $(a_i,1)$, nên Map phải phát trạng thái chứ không phát $a_i$. Trong Spark, `aggregateByKey` cho trạng thái khác kiểu giá trị như $(s,c)$. Nguồn: ghi chú Thuật toán 02.24, Hệ quả 02.25, Nhận xét 02.26.
- **Số đếm:** ≈ 26 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 8 dòng, cột phải 7 dòng. **Mục tiêu:** 4. note: §3.2, TT 02.24; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#34): dòng gọi đúng như ghi chú (không đặt tên thủ tục mới); chú thích MAP-TRẠNG-THÁI; dòng chi phí. Vòng 2 (#27): ý "Combine có thể không chạy" (Reduce khi đó nhận thẳng $(a_i,1)$, nên Map phát trạng thái) và trường hợp biên "dãy rỗng: đầu ra rỗng" thành hai chú thích ▷ trong listing, cạnh MAP-TRẠNG-THÁI và REDUCE-TRUNG-BÌNH (bù chữ, trang ≤ 30). Vòng 3: chú thích "mọi số chung khóa κ₀"; dòng bộ nhớ "mỗi trạng thái chỉ hai số" (NT-DSFA-14 bước 8). Giữ trung vị ≤ 30: dòng bộ nhớ rút còn "Mỗi trạng thái chỉ hai số."; vế "dù gộp bao nhiêu phần tử" ở ghi chú diễn giả.

#### `lec02-s03-09` — Ví dụ: dãy 2, 4, 9, chạy tay ▶

- **Mạch / bước:** 3, chạy tay ngay sau listing; `data-handrun="true"` (chạy tay thứ hai của mạch, ngoại lệ NT23).
- **Mặt trang:** bảng, mỗi hàng một fragment (một công thức mỗi ô):

  | Bước | Cặp |
  |---|---|
  | MAP-TRẠNG-THÁI, $p=1$ | $(\kappa_0,(2,1)),\ (\kappa_0,(4,1))$ |
  | MAP-TRẠNG-THÁI, $p=2$ | $(\kappa_0,(9,1))$ |
  | COMBINE-TRẠNG-THÁI, $p=1$ | $(\kappa_0,(2+4,1+1))=(\kappa_0,(6,2))$ |
  | COMBINE-TRẠNG-THÁI, $p=2$ | $(\kappa_0,(9,1))$ |
  | REDUCE-TRUNG-BÌNH, nhận 2 cặp | $(6+9,2+1)=(15,3)$, phát $(\kappa_0,5)$ |

  fragment 6: "Chia $[2]\,\vert\,[4,9]$: Combine phát gì?"
  fragment 7: "$(2,1)$, $(13,2)$: vẫn $(15,3)$; bỏ Combine: ba cặp, vẫn $(15,3)$."
  fragment 8: "Đủ giả thiết của Combine: mọi cách chia, mọi cách gọi cho $\mu=5$."
- **Fragment:** 1–5 theo hàng bảng; 6 câu hỏi cách chia khác; 7 lời giải; 8 dòng kết.
- **Ghi chú diễn giả:** $H=2$, bằng $m$. Ba hàm thỏa giả thiết tính đúng của Combine, nên mọi cách chia cho cùng $\mu$. Tác vụ giữ 1, 3, 8 thì Combine phát $(12,3)$ (câu hỏi tự kiểm tra 1 của §3). Phương sai cần trạng thái $(s,s_2,c)$ (câu ôn cuối chương 2, dùng ở Tổng kết). Nguồn: ghi chú Ví dụ 02.10.
- **Số đếm:** ≈ 38 (trần 40; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 4. note: §3.2, VD 02.10; `lec-02-topic-03`.
- **Quyết định:** vòng 1 (#35): thêm cách chia khác làm bằng chứng trên số; dòng kết ngắn, không mã trang. Vòng 2 (#28): cột Bước theo tên thủ tục, tác vụ ghi bằng chỉ số $p$ của listing (bù chữ); "nhận 2 cặp"; cách chia khác thành câu hỏi rồi lời giải; dòng kết nối Hệ quả 02.25 trên mặt trang, bù một phần cho việc mạch không có trang bài tập (C3). Vòng 3: fragment 7 kiểm trường hợp không gọi Combine; fragment 8 "mọi cách gọi".

### Mạch 4 — Nhân ma trận–véc-tơ theo hàng (`#/4`, 8 trang, 12 phút)

Vòng đầy đủ NT-DSFA-14 cho thuật toán chính của bài toán thứ hai: tính chất (bước 4: $y_i$ có dạng $c(w)$) kèm câu hỏi chọn khóa, ý tưởng (bước 5: khóa hàng, Map đọc $v$), mã giả có dòng "Lưu ý:" của bước 7 (cài đặt), chạy tay (▶ Ví dụ 02.11), tính đúng có bất biến (bước 8), chi phí có hình (bước 8), bài tập (Bài tập 02.2). Ứng với mục `##` 4 của ghi chú, cùng tên. Ví dụ chính: ma trận $4\times4$ ở `s04-04`.

#### `lec02-s04-00` — Nhân ma trận–véc-tơ theo hàng (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 4; `id="mach-4"`.
- **Mặt trang:** "4."; tên "Nhân ma trận–véc-tơ theo hàng"; lead (23 âm tiết): "Bản ghi của một hàng nằm rải ở nhiều máy, như các lần gặp một từ; chọn khóa để gom đủ mỗi $y_i$."; keys: "chọn khóa · tích từng phần tử · Combine theo hàng · lượng đọc".
- **Ghi chú diễn giả:** kế thừa khuôn công việc, Combine và Mệnh đề 02.21 của mạch 2–3, ma trận $4\times4$ của mạch 1; nhiệm vụ: chọn khóa cho tổng $y_i$; đầu ra: $I=n+mN$, giới hạn bộ nhớ $N$ mỗi tác vụ cho mạch 5. Nguồn: ghi chú §4.
- **Số đếm:** không tính. **Mục tiêu:** 5.
- **Quyết định:** vòng 3: lead không nói trước đáp án câu hỏi khóa ở trang sau ("chọn khóa" thay "khóa hàng"); "như các lần gặp một từ" gỡ cách đọc nhầm "hàng như một từ"; giữ câu khẳng định (câu dẫn dạng câu hỏi đã bác ở vòng 2, #29).

#### `lec02-s04-01` — Thành phần $y_i$ là một tổng theo khóa

- **Mạch / bước:** 4, bước 4 (tính chất); câu hỏi của mạch 4 (NT33).
- **Mặt trang:**
  - bảng đặt hai tổng cạnh nhau:

    | | $c(w)$ | $y_i$ |
    |---|---|---|
    | tổng | $c(w)=\sum_ic_i(w)$ | $y_i=\sum_ja_{ij}v_j$ |
    | chạy theo | $i$ | $j$ |
    | số hạng | $c_i(w)$ | $a_{ij}v_j$ |
    | khóa | $w$ | ? |
    | số hạng cần | $d_i$ | $a_{ij}$, $v_j$ |
  - "Mỗi bản ghi góp vào đúng một $y_i$."
  - hộp "**Câu hỏi:** khóa nào gom đủ $y_4$? (A) cột (B) hàng (C) $(i,j)$"
- **Hiểu nhầm của phương án sai:** (A) nhóm theo cột vì $v_j$ đi theo cột; (C) nghĩ khóa phải xác định duy nhất bản ghi.
- **Ghi chú diễn giả:** Map phát cặp (khóa, $a_{ij}v_j$). Chỉ số $i$ ở hai tổng chỉ hai thứ khác nhau: văn bản ở đếm từ, hàng ở nhân ma trận; hàng "chạy theo" tách hai nghĩa. Mỗi bản ghi góp vào đúng một $y_i$, và số hạng của nó cần $v_j$. Một phần đầu vào có thể chứa bản ghi ở mọi cột, nên mọi tác vụ có thể cần mọi $v_j$. Nguồn: ghi chú §4.1 (đoạn mở).
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** 5. note: §4.1; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#37): thêm hàng "chạy theo"; dòng tính chất và vế "phần đầu vào có thể chứa mọi cột" ở ghi chú diễn giả (đo vượt 40 khi lên mặt trang). Vòng 2 (#30): thêm hàng "khóa" ($w$ ở đếm từ, ô hỏi ở ma trận–véc-tơ); câu tính chất "Mỗi bản ghi góp vào đúng một $y_i$" lên mặt trang; hộp câu hỏi rút vế "Map phát …" để bù; tiêu đề cột viết bằng hai tổng $c(w)$, $y_i$. Giữ trung vị ≤ 30: hàng "chạy theo" chỉ ghi chỉ số ($d_i$, $a_{ij}$ ở hàng "số hạng cần" nói đối tượng).

#### `lec02-s04-02` — Khóa hàng, mỗi tác vụ Map đọc $v$

- **Mạch / bước:** 4, bước 5 (ý tưởng); lời giải câu hỏi của mạch 4.
- **Mặt trang:** "**Lời giải:** (B)." Hình `khoa-hang-slide.svg` (trái): $v_j$ ghi trên đầu mỗi cột; lưới ghi các phần tử $a_{ij}$ của hàng 4 và cột 4; vạch bốn khối, nhãn $A_{11}$, $A_{12}$, $A_{21}$, $A_{22}$; hai cụm «1, 2», «0, 8» về «khóa 4: 11»; cột 4 nét đứt với bốn tích 4, 0, 4, 8 về «tổng 16». Cột phải:
  - "Khóa cột 4: tổng 16, không phải $y_4$."
  - "Khóa $(i,j)$: không cộng gì."
  - "Khóa hàng: phần nào cũng có thể chứa mọi cột: Map đọc cả $v$."
- **Ghi chú diễn giả:** khóa cột 4 gom $[4,0,4,8]$; khóa $(i,j)$ cho mỗi nhóm một số hạng. Khóa cột cho tổng các tích trong cột, $\sum_ia_{i4}v_4$, không phải thành phần nào của $y$. Combine và Reduce là REDUCE-CỘNG. Nguồn: ghi chú §4.1, câu hỏi tự kiểm tra 3 của §4.
- **Số đếm:** ≈ 30 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 5. note: §4.1; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#38): hình kẻ ranh giới bốn khối, nhãn $A_{21}$, $A_{22}$, hai cụm «1, 2» và «0, 8» về «khóa 4: 11»; ba dòng bác bỏ (A), (C) và nêu ý tưởng. Vòng 2 (#31): hình ghi $v_j$ và bốn tích của cột 4 cạnh «khóa 4: 11»; dòng 3 nêu lý do Map đọc cả $v$.

#### `lec02-s04-03` — Thuật toán: nhân ma trận–véc-tơ theo hàng

- **Mạch / bước:** 4, bước 6 (mã giả) và bước 7 (một dòng "Lưu ý:" của cài đặt).
- **Mặt trang:** "**Đầu vào:** $X$: cặp $((i,j),(i,j,a_{ij}))$; $v$." "**Đầu ra:** $y=Av$." "**Giả thiết:** $v$ vừa bộ nhớ." (ba `<p>`)

  Cột trái:
  ```
  NHÂN-MA-TRẬN-VÉC-TƠ(X, v, m, r, h)
  1  Y ← CÔNG-VIỆC-MAPREDUCE(X, MAP-TÍCH,
          REDUCE-CỘNG, m, r, h)    ▷ chạy công việc
          ▷ có Combine: COMBINE là REDUCE-CỘNG
  2  y ← (0,…,0) ∈ ℝᴺ             ▷ điền hàng vắng
         ▷ hàng không bản ghi (thưa, bỏ số 0): không cặp trong Y
  3  với mỗi cặp (i, x) của Y:
  4      yᵢ ← x
  5  trả y
  ```
  Cột phải:
  ```
  MAP-TÍCH((i, j), (i, j, aᵢⱼ))
  1  nếu là lần gọi đầu trong tác vụ:
  2      đọc v vào bộ nhớ   ▷ m tác vụ: m bản sao v
  3  phát (i, aᵢⱼ·vⱼ)
  ```
- **Dòng dưới listing:** "**Lưu ý:** giữ $v$ dạng bảng $j\mapsto v_j$, nên bảng một đoạn $v$ vẫn dùng được." Trường hợp biên là chú thích ▷ ở dòng 2.
- **Ghi chú diễn giả:** cùng khuôn của mạch 2, chỉ thay MAP và REDUCE; $v$ phải vừa bộ nhớ một tác vụ Map; hàng không có bản ghi thì không có cặp trong $Y$; $n$ phép nhân ở tác vụ Map. Spark MLlib lưu dạng này là `CoordinateMatrix` (bộ hàng, cột, giá trị). Nguồn: ghi chú Thuật toán 02.27, Nhận xét 02.28; Spark "Data Types – RDD-based API".
- **Số đếm:** ≈ 30 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 9 dòng, cột phải 3 dòng. **Mục tiêu:** 5. note: §4.1, TT 02.27, NX 02.28; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#39, #41): dòng 1 là lời gọi sáu tham số, chú thích "có Combine" như ghi chú; dòng nối không đánh số; bước 7 thành dòng "Lưu ý:" (trang cài đặt riêng bỏ, như `s06-02`). Vòng 2 (#32): Đầu vào gọi tên $X$; trường hợp biên "hàng toàn 0 hay vắng"; Lưu ý thêm "giữ được cả một đoạn $v$" (mở chia dải); ghi chú diễn giả bỏ câu lặp; trường hợp biên thành chú thích ▷ ở dòng 2 (bù chữ). Giữ trung vị ≤ 30: "bảng một đoạn $v$".

#### `lec02-s04-04` — Ví dụ: ma trận $4\times4$, chạy tay ▶

- **Mạch / bước:** 4, chạy tay ngay sau listing; `data-handrun="true"`; ví dụ chính của mạch.
- **Mặt trang:** công thức hiển thị: $A$ dạng `array` có vạch chia bốn khối, $v_j$ ghi trên đầu cột, bên phải $\begin{bmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{bmatrix}$. Fragment 1: "*Chạy Map:* mỗi tác vụ một khối, đọc cả $v$." Bảng, hàng 1–4 hiện cùng fragment 1–4 (một công thức mỗi ô; cột giữa là tích của hàng trên và hàng dưới của khối):

  | Tác vụ | hàng trên | hàng dưới | Sau Combine |
  |---|---|---|---|
  | $A_{11}$ | $(1,1\cdot1),\ (1,2\cdot2)$ | $(2,0\cdot1),\ (2,1\cdot2)$ | $(1,5),(2,2)$ |
  | $A_{12}$ | $(1,0\cdot3),\ (1,1\cdot4)$ | $(2,2\cdot3),\ (2,0\cdot4)$ | $(1,4),(2,6)$ |
  | $A_{21}$ | $(3,2\cdot1),\ (3,0\cdot2)$ | $(4,1\cdot1),\ (4,1\cdot2)$ | $(3,2),(4,3)$ |
  | $A_{22}$ | $(3,1\cdot3),\ (3,1\cdot4)$ | $(4,0\cdot3),\ (4,2\cdot4)$ | $(3,7),(4,8)$ |

  fragment 5: "*Phân phối và nhóm:*" công thức hiển thị $L_1=[5,4],\ L_2=[2,6],\ L_3=[2,7],\ L_4=[3,8]$
  fragment 6: "*Chạy Reduce*, *điền hàng vắng:* đủ bốn khóa, không hàng nào vắng." công thức hiển thị `aligned`: $y=(9,8,9,11)$ / $y_4=1+2+0+8=3+8=11$; dòng "$\tB H$ (cặp gửi đi): $16\to8$."
- **Fragment:** 1–4 bốn tác vụ Map (tô hàng 4 ở $A_{21}$, $A_{22}$); 5 nhóm, tô viền $L_4=[3,8]$; 6 Reduce, điền hàng vắng, tô viền $y_4$.
- **Ghi chú diễn giả:** mỗi tác vụ đọc 4 bản ghi và cả $v$; Combine đưa 16 cặp xuống 8. Mỗi khóa hàng nhận đúng hai tổng bộ phận, một từ mỗi khối mà hàng cắt qua; không hàng nào vắng nên dòng 2 không đổi gì. Tệp `ma_tran_vec_to.py` in `[9, 8, 9, 11]`. Nguồn: ghi chú Ví dụ 02.11, Nhận xét 02.28.
- **Số đếm:** ≈ 39 (trần 40; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 5. note: §4.1, VD 02.11; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#40, #41): ma trận có vạch khối, cột tích gom theo hàng, fragment *điền hàng vắng*, dòng $y_4$ `aligned`; dòng *chạy Map* mang điểm cài đặt "liệt kê theo khối" (mỗi tác vụ một khối). Vòng 2 (#33): ô bảng ghi cặp có khóa như $(3,2\cdot1)$; fragment 6 nói rõ đủ bốn khóa; nhắc nghĩa $H$ (NT9).

#### `lec02-s04-05` — Tính đúng: nhân theo hàng

- **Mạch / bước:** 4, bước 8 (tính đúng); trần 50 (NT-DSFA-16 c).
- **Mặt trang:**
  - "**Bất biến:** từ sau Map, tổng các giá trị khóa $i$ trên mọi máy luôn bằng $y_i$."
  - bảng theo hai nhãn bước (ba hàng đầu thuộc *chạy công việc*):

    | Bước | Lý do |
    |---|---|
    | Map | phát $a_{ij}v_j$ khóa $i$ một lần |
    | Combine | cộng cùng khóa, tổng không đổi |
    | Phân phối | chỉ chuyển chỗ |
    | Reduce | một lần gọi mỗi khóa, đủ $L_i$ |
    | *điền hàng vắng* | tổng rỗng, $y_i=0$ |
  - công thức hiển thị $y_4:\ 1+2+0+8\ \xrightarrow{\text{Combine}}\ 3+8\ \xrightarrow{\text{Reduce}}\ 11$
- **Ghi chú diễn giả:** chứng minh Mệnh đề 02.29 theo hai nhãn bước *chạy công việc* (Mệnh đề 02.13 và 02.21 với $\oplus=+$, $\phi$ đồng nhất) và *điền hàng vắng*; tọa độ không có bản ghi có $a_{ij}=0$, nên tổng trên các bản ghi bằng $\sum_{j=1}^Na_{ij}v_j$. Nguồn: ghi chú Mệnh đề 02.29.
- **Số đếm:** ≈ 49 (trần 50, NT-DSFA-16 c). **Mục tiêu:** 2, 5. note: §4.2, MĐ 02.29; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#41): trang cài đặt cũ đổi vai thành trang tính đúng có bất biến (Chờ tác giả, mặc định chấp nhận). Vòng 2 (#34): bất biến bắt đầu "từ sau Map"; thêm hàng Phân phối; nhãn "Kiểm tra $y_4$:" vào công thức hiển thị; ô *điền hàng vắng* rút "không bản ghi" (ở ghi chú diễn giả) để bù.

#### `lec02-s04-06` — Chi phí: nhân theo hàng

- **Mạch / bước:** 4, bước 8 (chi phí, bộ nhớ, tốt nhất và xấu nhất của $H$).
- **Mặt trang:** hình `ba-luoi-h-slide.svg` (trái): thanh $I$ hai đoạn «16 bản ghi», «bản sao $v$» (trên đoạn sau nhãn «8 số không dùng»), nhãn «nửa là bản sao $v$»; ba lưới $4\times4$ chia theo hàng, theo khối, theo cột, nhãn «tốt nhất», «ví dụ», «xấu nhất» (dưới đó «như không Combine»), dưới mỗi lưới số hàng mỗi phần chạm tới («1 hàng», «2 hàng», «4 hàng») và «$H=4$», «$H=8$», «$H=16$»; ngoặc chung ba lưới «cùng $I=32$». Cột phải:
  - công thức hiển thị $\tA I=\underbrace{n}_{(1)}+\underbrace{mN}_{(2)}$, `.formula-legend` "(1) bản ghi; (2) bản sao $v$".
  - công thức hiển thị $\tA I=16+4\cdot4=32\quad(m=4)$
  - "Có Combine, $\tB H$: cộng số hàng mỗi phần chạm tới."
  - "Bộ nhớ $N$ mỗi tác vụ; $n$ phép nhân."
- **Ghi chú diễn giả:** Mệnh đề 02.30: (a) $I=n+mN$, không phụ thuộc cách chia, chỉ phụ thuộc $m$: $m=8$ cho 48; (b) có Combine, $H$ bằng tổng số hàng phân biệt của các phần: mỗi phần trọn hàng thì $H=4$ (tốt nhất), mỗi phần một cột thì $H=16$ (xấu nhất). $n$ phép nhân. Nguồn: ghi chú Mệnh đề 02.30, Ví dụ 02.12.
- **Số đếm:** ≈ 26 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 3, 5. note: §4.2, MĐ 02.30, VD 02.12; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#41): trang chi phí có hình ba lưới; dòng thay số `aligned` (`INLINEREL`). Vòng 2 (#35): hình mang nhãn tốt nhất, ví dụ, xấu nhất, số hàng mỗi phần chạm tới, «cùng $I=32$», «nửa là bản sao $v$»; cột phải nêu cách tính $H$ có Combine, bộ nhớ và số phép nhân; dòng Trực quan bỏ (ý "mỗi tác vụ đọc một bản $v$" nằm ở nhãn thanh $I$).

#### `lec02-s04-07` — Bài tập: ma trận chữ nhật

- **Mạch / bước:** 4, bước 10.
- **Mặt trang:**
  - "**Câu hỏi:** tổng quát hóa nhân theo hàng cho $A$ cỡ $N_1\times N_2$."
  - "**Lời giải:** $v\in\mathbb R^{N_2}$, $y\in\mathbb R^{N_1}$; MAP-TÍCH, REDUCE-CỘNG giữ nguyên."
  - "Dòng 2 tạo $N_1$ số 0, không phải $N_2$; $\tA I=n+mN_2$."
- **Ghi chú diễn giả:** nguồn MMDS Exercise 2.3.2, tr. 40 (Bài tập 02.2 của ghi chú). Khóa $i$ chạy tới $N_1$, còn $v$ có $N_2$ thành phần. Ví dụ: $A=\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}$, $v=(1,1,1)$ cho $y=(6,15)$.
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** 5. note: §4.2, Bài tập 02.2; `lec-02-topic-04`.
- **Quyết định:** vòng 1 (#42): giữ đề của ghi chú; lời giải chỉ vào dòng listing; ví dụ $2\times3$ ở ghi chú diễn giả. Vòng 2 (#36): thêm "không phải $N_2$"; không thêm ví dụ tự dựng lên mặt trang.

### Mạch 5 — Chia dải véc-tơ (`#/5`, 5 trang, 8 phút)

Vòng ngắn của cải tiến (bước 9): giới hạn có số, ý tưởng, mã giả có dòng tính đúng, chạy tay bằng hình xếp lớp (câu hỏi của mạch), chi phí. Ứng với mục `##` 5 của ghi chú "Chia dải khi véc-tơ không vừa bộ nhớ". Mạch không có trang bài tập riêng: phép tính của Bài tập 02.3 nằm trên `s05-04` (cột $H$ không Combine và dòng $C=40$), bài 02.3 ghi "(trên lớp)" ở bảng bài tập về nhà (ngoại lệ ở mục 11, lý do ở mục 12; C1 theo mặc định). Ví dụ chính: hai dải trên ma trận $4\times4$ (`s05-03`).

#### `lec02-s05-00` — Chia dải véc-tơ (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 5; `id="mach-5"`.
- **Mặt trang:** "5."; tên "Chia dải véc-tơ"; lead (21 âm tiết): "Véc-tơ một nghìn tỷ thành phần cần 8 TB; chia dải để mỗi tác vụ chỉ giữ một đoạn."; keys: "dải dọc · đoạn véc-tơ · lượng đọc · bộ nhớ mỗi tác vụ".
- **Ghi chú diễn giả:** kế thừa $I=n+mN$ và giả thiết bộ nhớ $N$ của mạch 4; nhiệm vụ: bỏ giả thiết đó; đầu ra: $I=n+mN/\beta$, $H$ không giảm, chuyển sang bài toán mà một phần tử góp vào nhiều ô. Nguồn: ghi chú §5.
- **Số đếm:** không tính. **Mục tiêu:** 5.

#### `lec02-s05-01` — Chia $A$ và $v$ thành dải

- **Mạch / bước:** 5, bước 9 (giới hạn có số và ý tưởng).
- **Mặt trang:** hình `chia-dai-slide.svg` (trái), ba phần: nửa trái «trước»: lưới $4\times4$ nhạt, $v_1,\dots,v_4$ trên đầu bốn cột (như hình khóa hàng), khối $A_{11}$ viền đậm, mũi tên từ khối tới cả bốn ô $v$, ô $v_3$, $v_4$ tô xám gạch chéo «đọc thừa», cạnh khung «chỉ dùng $v_1,v_2$»; nửa phải «sau»: cùng lưới, đường cắt dọc đậm giữa cột 2 và 3, hai dải hai màu «dải 1», «dải 2», $v$ cắt thành $(v_1,v_2)\,|\,(v_3,v_4)$ cùng màu dải, mỗi dải nối tới đúng đoạn của nó «giữ 2 số»; dải dưới: thanh «$v$: 8 TB» chia nhiều đoạn «125 đoạn», một đoạn tách ra vừa hộp «bộ nhớ 64 GB». Cột phải, theo thứ tự quan sát, lý do, cách chia, phép tính:
  - "Bản ghi cột $j$ chỉ nhân với $v_j$."
  - "Chia cột của $A$ thành $\beta$ dải (stripe) liền nhau, cùng bề rộng; cắt $v$ cùng chỗ thành $\beta$ đoạn."
  - công thức hiển thị $v:\ 10^{12}\cdot8\ \mathrm B=8\ \mathrm{TB},\qquad8\ \mathrm{TB}/\beta\le64\ \mathrm{GB}\iff\beta\ge125$
- **Ghi chú diễn giả:** $N=10^{12}$ thành phần, 8 byte mỗi thành phần; bộ nhớ một máy 64 GB. Khóa, giá trị, Map, Reduce giữ nguyên; chỉ bước *chạy Map* đổi. 32 GB cho $\beta\ge250$. Bản ghi thuộc dải $\lceil j\beta/N\rceil$ (dòng trong listing). Nguồn: ghi chú §5 (đoạn mở), Ví dụ 02.13 (quy mô); MMDS §2.3.2, tr. 31–32.
- **Số đếm:** ≈ 28 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 5. note: §5; `lec-02-topic-05`.
- **Quyết định:** vòng 1 (#43): bỏ dòng $\lceil j\beta/N\rceil$ (đã có ở listing); thêm phép tính 8 TB và 125, quan sát $A_{11}$; "dải (stripe)" ở lần dùng đầu. Vòng 2 (#37): thứ tự quan sát → lý do "bản ghi cột $j$ chỉ nhân với $v_j$" → chia dải → $\beta\ge125$; bộ nhớ 64 GB thành hộp trên hình (bỏ dòng "Bộ nhớ một máy 64 GB:" để bù); hình có «đọc thừa», «giữ 2 số». Vòng 3: hình ba phần ($v_j$ trên đầu cột như hình khóa hàng; «chỉ dùng $v_1,v_2$» thay câu quan sát $A_{11}$ để bù chữ; quy mô thật tách thành dải «125 đoạn», không trộn với ví dụ $4\times4$); dòng dải định nghĩa luôn $\beta$ (liền nhau, cùng bề rộng).

#### `lec02-s05-02` — Thuật toán: nhân theo dải dọc

- **Mạch / bước:** 5, bước 9 (mã giả) và tính đúng một dòng.
- **Mặt trang:** "**Đầu vào:** thêm $\beta$ chia hết $N$; $m_\delta$ phần cho dải $\delta$, $\sum_\delta m_\delta=m$." "**Giả thiết:** mỗi tác vụ Map giữ được $N/\beta$ số." (hai `<p>`)

  Cột trái:
  ```
  CHIA-DẢI(X, v, β)
  1  với δ = 1,…,β:
  2      X⁽ᵟ⁾ ← bản ghi có ⌈jβ/N⌉ = δ
  3      v⁽ᵟ⁾ ← (vⱼ) có ⌈jβ/N⌉ = δ
  4  trả các cặp (X⁽ᵟ⁾, v⁽ᵟ⁾)
  ```
  Cột phải:
  ```
  NHÂN-THEO-DẢI(X, v, β, m₁,…,m_β, r, h)
  1  các (X⁽ᵟ⁾, v⁽ᵟ⁾) ← CHIA-DẢI(X, v, β)
  2  với δ = 1,…,β:
  3    các Xₚ ← CHIA-ĐẦU-VÀO(X⁽ᵟ⁾, m_δ)
  4    với mỗi Xₚ đó, song song:
         Zₚ ← CHẠY-MAP-CÓ-COMBINE(Xₚ,
           MAP-TÍCH, REDUCE-CỘNG)
         ▷ MAP-TÍCH đọc v⁽ᵟ⁾ thay v
  5  G₀,…,G[r−1] ← PHÂN-PHỐI-VÀ-NHÓM(
         mọi Zₚ, h, r)
  6  Y ← nối CHẠY-REDUCE(G_z, REDUCE-CỘNG)
  7  y ← (0,…,0); với mỗi (i, x) của Y:
         yᵢ ← x              ▷ điền hàng vắng
  8  trả y
  ```
  Dòng 4 viền đậm, nhãn «đọc $v^{(\delta)}$, không cả $v$».
- **Dòng dưới listing:** "**Tính đúng.** Cột $j$ dùng $v_j$ của dải mình, nên cặp phát ra như nhân theo hàng."
- **Ghi chú diễn giả:** $v_j$ nằm trong đoạn của dải chứa cột $j$, nên mỗi bản ghi phát đúng cặp $(i,a_{ij}v_j)$ như mạch 4; theo Mệnh đề 02.29, thuật toán trả đúng $y$. Chỉ số dải của cột $j$ là $\lceil j\beta/N\rceil$. Nguồn: ghi chú Thuật toán 02.31.
- **Số đếm:** ≈ 40 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 5 dòng, cột phải 14 dòng, mỗi dòng ≤ 40 ký tự. **Mục tiêu:** 5. note: §5, TT 02.31; `lec-02-topic-05`.
- **Quyết định:** vòng 1 (#44, #46): listing gọi đủ CHIA-DẢI, CHIA-ĐẦU-VÀO, CHẠY-MAP-CÓ-COMBINE và bước 4 "như Thuật toán 02.27" viết ra tên thủ tục; "Giả thiết:" `<p>` riêng; dòng tính đúng dưới listing; ghi chú diễn giả không biểu thức Python. Vòng 2 (#38): bước 4 "như Thuật toán 02.27" trải ra bằng PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE và vòng điền hàng vắng (GC29); bỏ chú thích bước để mỗi dòng ≤ 40 ký tự; nhãn dòng 3 «đọc $v^{(\delta)}$, không cả $v$»; dòng tính đúng có lý do; Giả thiết có chủ ngữ. Vòng 3: dòng 2–4 nằm trong vòng "với $\delta$", CHIA-ĐẦU-VÀO thành lời gọi có gán (giữ $G_z$ để dòng 6 không quá 40 ký tự); "đọc $v^{(\delta)}$" ra khỏi danh sách đối số, thành chú thích ▷ (đối số chỉ là tên thủ tục). Dòng tính đúng giữ bản cũ (bản "$v_j$ nằm trong đoạn của dải chứa cột $j$" đo 44/40; câu đó ở ghi chú diễn giả).

#### `lec02-s05-03` — Ví dụ: hai dải, chạy tay ▶

- **Mạch / bước:** 5, chạy tay; `data-handrun="true"`; câu hỏi của mạch 5 (NT33); ví dụ chính.
- **Mặt trang:** "**Ví dụ.** $\beta=2$, bốn tác vụ." Hộp "**Câu hỏi:** bốn tác vụ đọc tổng cộng bao nhiêu số ($\tA I$)? (A) 32 (B) 24 (C) 20". Hình xếp lớp `figure.handrun-stack`, bốn lớp `chia-dai-run-1-slide.svg` … `-run-4-slide.svg`:
  1. *chia dải* («dòng 1»): $A$ đủ 16 số; cột 1–2 với $v^{(1)}=(1,2)$, cột 3–4 với $v^{(2)}=(3,4)$; dưới cột 3 nhãn «$\lceil3\cdot2/4\rceil=2$»;
  2. *chia đầu vào* («dòng 2–3»): dải 1 thành $A_{11}$, $A_{21}$; dải 2 thành $A_{12}$, $A_{22}$; mỗi tác vụ nhãn «4 bản ghi» và ô nhỏ đoạn nó đọc: «đọc (1, 2)» cho $A_{11}$, $A_{21}$, «đọc (3, 4)» cho $A_{12}$, $A_{22}$;
  3. *chạy Map* («dòng 4»): phép tính mẫu trên $A_{12}$ «$0\cdot3+1\cdot4=4$»; cặp sau Combine $(1,5),(2,2)$; $(3,2),(4,3)$; $(1,4),(2,6)$; $(3,7),(4,8)$; nhãn «8 cặp»;
  4. *phân phối*, *Reduce* («dòng 5–7»): $L_1=[5,4]$, $L_2=[2,6]$, $L_3=[2,7]$, $L_4=[3,8]$, nhãn «từ hai dải»; $y=(9,8,9,11)$.
  - fragment 5: "**Lời giải:** (B)." công thức hiển thị $\tA I=16+4\cdot2=24$. Các lớp chồng lên nhau, lớp sau không che số của $A$ ở lớp 1.
- **Fragment:** 1–4 bốn lớp; 5 lời giải.
- **Hiểu nhầm của phương án sai:** (A) tác vụ vẫn đọc cả $v$ như nhân theo hàng; (C) nghĩ mỗi đoạn $v$ chỉ đọc một lần cho cả dải ($16+4$), quên rằng hai tác vụ cùng dải đều đọc nó.
- **Ghi chú diễn giả:** 16 bản ghi, 4 tác vụ, mỗi tác vụ đọc 2 thành phần $v$. Cột 3 thuộc dải $\lceil3\cdot2/4\rceil=2$. Các cặp phát ra trùng chạy tay của nhân theo hàng; chỉ phần đọc $v$ đổi. Câu hỏi kiểm phần đọc $v$: mỗi tác vụ đọc đoạn của dải mình, hai tác vụ cùng dải đều đọc đoạn đó. Nguồn: ghi chú Ví dụ 02.13.
- **Số đếm:** ≈ 27 (trang có hình: nhắm 20, trần 30; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 5. note: §5, VD 02.13; `lec-02-topic-05`.
- **Quyết định:** vòng 1 (#45): bảng ba hàng thay bằng hình xếp lớp đủ bốn bước và đầu ra; lời giải viết công thức hiển thị (`INLINEREL`). Vòng 2 (#39): lớp mang số ($A$ đủ số, «4 bản ghi», «giữ 2 số», $L_1$…$L_4$ «từ hai dải», $y$); câu hỏi đổi sang số thành phần $v$ mỗi tác vụ giữ; lời giải so với 32 của nhân theo hàng. Vòng 3: câu hỏi đổi về $I$ (bản "giữ mấy số" lộ đáp án qua nhãn «giữ 2 số» ở trang trước và lớp 2); lớp 2 ghi đoạn mỗi tác vụ đọc; lớp 1 thay số $\lceil3\cdot2/4\rceil$; lớp 3 một phép tính mẫu; số dòng listing ở góc lớp; bỏ "Nhân theo hàng đọc 32" (phương án (A) mang số này).

#### `lec02-s05-04` — Chi phí: chia dải

- **Mạch / bước:** 5, bước 9 (độ phức tạp của cải tiến); phép tính của Bài tập 02.3.
- **Mặt trang:**
  - công thức hiển thị $\tA I=\underbrace{n}_{(1)}+\underbrace{m}_{(2)}\cdot\underbrace{N/\beta}_{(3)}$, `.formula-legend` "(1) bản ghi; (2) tác vụ; (3) đoạn $v$".
  - bảng trên ma trận $4\times4$, $m=4$ (số trong ô không tính):

    | $\beta$; phần | $\tA I$ theo hàng | $\tA I$ chia dải | $\tB H$ | $\tB H$, Combine | Bộ nhớ |
    |---|---|---|---|---|---|
    | 1; hàng | 32 | 32 | 16 | 4 | 4 |
    | 2; khối $2\times2$ | 32 | 24 | 16 | 8 | 2 |
    | 4; cột | 32 | 20 | 16 | 16 | 1 |
  - "**Trực quan.** Mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp."
  - "**Bài tập 02.3** (không Combine). **Lời giải:**" và công thức hiển thị `aligned`: $C=\tA I+\tB H=\big(n+mN/\beta\big)+n=2n+mN/\beta$ / $=24+16=40$
- **Ghi chú diễn giả:** ba hàng khớp ba lưới của trang chi phí nhân theo hàng: $\beta=1$ chia theo hàng cho $H=4$; $\beta=2$ chia thành bốn khối $2\times2$, $H=8$; $\beta=4$ mỗi phần là một cột, chứa một bản ghi của mỗi hàng, nên Combine không gộp được gì và $H=16$. Có Combine, $H$ là tổng số hàng phân biệt của các phần; mỗi hàng khác 0 ở mọi dải thì gửi ít nhất $\beta$ cặp, nên dải hẹp đọc ít $v$ mà gửi không ít hơn. "Ít nhất" là cận dưới, không dùng để so hai thuật toán. Chọn $\beta$ nhỏ nhất để $N/\beta$ vừa bộ nhớ: 125 với 64 GB, 250 với 32 GB. Nguồn: ghi chú Mệnh đề 02.32, câu hỏi tự kiểm tra 2 của §5, Bài tập 02.3; MMDS Exercise 2.5.1(a).
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 3, 5. note: §5, MĐ 02.32, Bài tập 02.3; `lec-02-topic-05`.
- **Quyết định:** vòng 1 (#46): chú giải đủ ba thành phần; bảng thêm cột $H$ không Combine; dòng $C=40$ của Bài tập 02.3; câu Trực quan cũ ("Combine gộp ít hơn") sai ở bước $\beta=1\to2$ ($H$ giữ 8), viết lại theo điều kiện "phần chỉ một cột". Vòng 2 (#40, #41, C1): thêm cột cách chia, hàng $\beta=1$ chia theo hàng ($H$ có Combine 4), ba hàng khớp ba lưới; câu Trực quan theo số dải mỗi hàng cắt; giữ $C=2n+mN/\beta=40$ (02.3 làm trên lớp). Vòng 3: cột "$I$ theo hàng" đặt cạnh "$I$ chia dải" (cùng cách chia khối, $I$ 32 còn 24, $H$ vẫn 8); câu Trực quan ngay dưới bảng; dòng Bài tập 02.3 có nhãn "Lời giải:", tách $C=I+H$ thành hai nguồn của $2n$. Bù chữ: tiêu đề cột rút ("phần", "$H$" là không Combine, "$H$, Combine"), nhãn hàng "hàng", "cột"; $\beta=2$ đọc từ hàng có $I=24$.

### Mạch 6 — Nhân hai ma trận theo ô (`#/6`, 7 trang, 12 phút)

Vòng đầy đủ NT-DSFA-14 cho thuật toán chính của bài toán thứ ba, theo thứ tự ý tưởng → mã giả → chạy tay → đánh giá: tính chất (mỗi phần tử góp vào $N$ ô) kèm câu hỏi, mã giả có dòng "Lưu ý:" của bước 7 (cài đặt), chạy tay có hình (▶ Ví dụ 02.14, lời giải câu hỏi ở fragment 1), tính đúng có bất biến (bước 8), chi phí qua $q$ và $\rho$ (bước 8), bài tập 02.4. Ứng với mục `##` 6 của ghi chú "Nhân hai ma trận bằng một công việc". Ví dụ chính: hai ma trận $2\times2$ (`s06-03`).

#### `lec02-s06-00` — Nhân hai ma trận theo ô (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 6; `id="mach-6"`.
- **Mặt trang:** "6."; tên "Nhân hai ma trận theo ô"; lead (21 âm tiết): "Nhân theo hàng gửi mỗi bản ghi một lần; trong tích hai ma trận, mỗi phần tử góp vào $N$ ô."; keys: "khóa là ô · kích thước reducer · tỷ lệ nhân bản · lượng truyền".
- **Ghi chú diễn giả:** kế thừa khuôn công việc và cách đo $I$, $H$; mạch 4–5 phát một cặp mỗi bản ghi, ở đây mỗi phần tử góp vào $N$ ô; đầu ra: $\rho=N$, $q=2N$, $H=2N^3$, giới hạn mở mạch 7. Nguồn: ghi chú §6.
- **Số đếm:** không tính. **Mục tiêu:** 6.
- **Quyết định:** vòng 2 (#42): sửa lỗi nội dung của lead ("cả một hàng ô" sai với $b_{jk}$, phần tử của $B$ góp vào một cột ô); lead mới nói "góp vào $N$ ô", đúng cho cả $a_{ij}$ và $b_{jk}$.

#### `lec02-s06-01` — Mỗi phần tử góp vào $N$ ô của tích

- **Mạch / bước:** 6, bước 4 (tính chất) và bước 5 (ý tưởng: khóa là ô); câu hỏi của mạch 6 (NT33).
- **Mặt trang:**
  - công thức hiển thị `aligned` năm dòng: $A=\begin{bmatrix}1&\boxed2\\3&4\end{bmatrix},\ B=\begin{bmatrix}5&6\\\boxed7&8\end{bmatrix}$ / $(AB)_{ik}=\sum_ja_{ij}b_{jk}$ / $(AB)_{11}=1\cdot5+\boxed{2}\cdot\boxed{7}=19$ / $(AB)_{12}=1\cdot6+\boxed{2}\cdot8=22$ / $(AB)_{21}=3\cdot5+4\cdot\boxed{7}=43$
  - "$a_{ij}$ có ở $N$ ô hàng $i$; $b_{jk}$ ở $N$ ô cột $k$."
  - "Khóa là ô $(i,k)$: gom hàng $i$ của $A$, cột $k$ của $B$."
  - hộp "**Câu hỏi:** cấp 2: Map phát mấy cặp? (A) 8 (B) 16 (C) 4"
- **Hiểu nhầm của phương án sai:** (A) một cặp mỗi bản ghi như nhân theo hàng; (C) một cặp mỗi ô của tích.
- **Ghi chú diễn giả:** cấp 2 có 8 bản ghi (4 của $A$, 4 của $B$). Lời giải ở fragment *chạy Map* của trang chạy tay. Nguồn: ghi chú §6.1–§6.2 (đoạn mở).
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 6. note: §6.1, §6.2; `lec-02-topic-06`.
- **Quyết định:** vòng 1 (#47, #48): trang chữ (hình nhân bản không lên vì trang vượt 30 khi có hình); ý đối chiếu với nhân theo hàng ở dòng dẫn `s06-00`; "giá trị mang $j$" dời sang listing. Vòng 2 (#43): công thức `aligned` bốn dòng, ô tô $a_{12}=2$ (ở 19, 22) và $b_{21}=7$ (ở 19, 43); câu khóa nêu reducer gom gì; bỏ "Nhắc lại:" và "8 bản ghi" để bù; bác hình riêng (trùng ý với `aligned` và lớp 1 của chạy tay). Vòng 3: dòng đầu `aligned` ghi $A$, $B$ có ô 2, 7 đóng khung, cho thấy 2 là $a_{12}$, 7 là $b_{21}$.

#### `lec02-s06-02` — Thuật toán: nhân hai ma trận bằng một công việc

- **Mạch / bước:** 6, bước 6 (mã giả) và bước 7 (dòng "Lưu ý:" của cài đặt).
- **Mặt trang:** "**Đầu vào:** bản ghi của $A$, $B$." "**Đầu ra:** $N^2$ ô của $AB$." (hai `<p>`)

  Cột trái:
  ```
  NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC(X, N, m, r, h)
  1  trả CÔNG-VIỆC-MAPREDUCE(X, MAP-NHÂN-BẢN,
        REDUCE-TÍCH-VÔ-HƯỚNG, m, r, h)
        ▷ gồm chạy Map, phân phối và nhóm,
          chạy Reduce; không Combine

  MAP-NHÂN-BẢN(khóa, bản ghi)
  1  nếu bản ghi là (A, i, j, aᵢⱼ):
  2      với k = 1,…,N:
           phát ((i, k), (A, j, aᵢⱼ))
  3  nếu bản ghi là (B, j, k, bⱼₖ):
  4      với i = 1,…,N:
           phát ((i, k), (B, j, bⱼₖ))
  ```
  Cột phải:
  ```
  REDUCE-TÍCH-VÔ-HƯỚNG((i, k), L)
  1  với mỗi (A, j, x) của L: a'ⱼ ← x
  2  với mỗi (B, j, x) của L: b'ⱼ ← x
       ▷ a', b' đánh chỉ số theo j
  3  phát ((i, k), Σⱼ a'ⱼ·b'ⱼ)
       ▷ ma trận thưa: chỉ các j có cả hai
  ```
  - "**Lưu ý:** giá trị mang tên ma trận và $j$, vì $L$ đến không theo thứ tự."
  - "$a_{ij}$, $b_{jk}$ ở hai bản ghi, chỉ gặp ở Reduce."
- **Ghi chú diễn giả:** bản cài đặt biểu diễn bản ghi bằng bộ (tên, chỉ số 1, chỉ số 2, giá trị) với tên "A" hay "B"; tệp `nhan_ma_tran.py` in `[[19, 22], [43, 50]]`. Spark MLlib nhân ma trận theo khối bằng `BlockMatrix.multiply`. Nguồn: ghi chú Thuật toán 02.34, §6.2; Spark `BlockMatrix.scala`.
- **Số đếm:** ≈ 40 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 13 dòng, cột phải 6 dòng. **Mục tiêu:** 6. note: §6.2, TT 02.34; `lec-02-topic-06`.
- **Quyết định:** vòng 1 (#50, #76): dòng "Lưu ý:" nêu lý do mang tên và $j$; chú thích ma trận thưa; dòng "phát …" tách xuống dòng nối không số. Vòng 2 (#44): chú thích dòng 1 nêu ba bước của công việc, chú thích "xếp theo $j$" ở REDUCE; Lưu ý dùng "vì". Vòng 3: dòng dưới listing nêu chỗ làm phép nhân (hai thừa số ở hai bản ghi, chỉ gặp ở Reduce; khác nhân theo hàng; nhãn "Không Combine:" bỏ để bù, listing đã ghi "không Combine"); chú thích "đánh chỉ số theo j" (không có bước sắp xếp). Ghi chú diễn giả: không nạp $B$ vào Map như $v$ vì $B$ có $N^2$ số.

#### `lec02-s06-03` — Ví dụ: hai ma trận $2\times2$, chạy tay ▶

- **Mạch / bước:** 6, chạy tay; `data-handrun="true"`; lời giải câu hỏi của mạch 6; ví dụ chính.
- **Mặt trang:** "**Ví dụ.**" Hình xếp lớp `figure.handrun-stack` `bon-reducer-run-1-slide.svg` … `-run-4-slide.svg`: $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $B=\begin{bmatrix}5&6\\7&8\end{bmatrix}$ vẽ trong SVG ở góc trái; bốn reducer xếp như các ô của $AB$; mỗi lớp ghi số dòng listing ở góc («MAP dòng 1–4», «dòng 4 của công việc», «REDUCE dòng 1–3»).
  1. *chạy Map*: trong hai lưới $A$, $B$ ở góc, ô 2 và ô 7 viền đậm; bản ghi $(\mathrm A,1,2,2)$ phát hai cặp, hai mũi tên từ ô 2 tới (1,1), (1,2); $b_{21}$: hai mũi tên từ ô 7 tới (1,1), (2,1); nhãn «16 cặp»; dòng chữ fragment 1: "**Lời giải:** (B), 8 bản ghi, mỗi bản ghi 2 cặp."
  2. *phân phối và nhóm* (nhãn góc «phân phối và nhóm»): bốn danh sách xáo trộn: (1,1) $[(\mathrm B,2,7),(\mathrm A,1,1),(\mathrm B,1,5),(\mathrm A,2,2)]$; (1,2) $[(\mathrm A,2,2),(\mathrm B,1,6),(\mathrm A,1,1),(\mathrm B,2,8)]$; (2,1) $[(\mathrm A,1,3),(\mathrm B,2,7),(\mathrm A,2,4),(\mathrm B,1,5)]$; (2,2) $[(\mathrm B,2,8),(\mathrm A,2,4),(\mathrm B,1,6),(\mathrm A,1,3)]$;
  3. *chạy Reduce* ở ô (1,1): dưới hộp hai hàng ô, đầu cột «j = 1», «j = 2»; hàng «$a'$» ô 1, 2; hàng «$b'$» ô 5, 7; mũi tên mảnh từ từng phần tử của danh sách lớp 2 vào đúng ô theo $j$; dưới mỗi cột tích 5 và 14, ngoặc gộp «19»;
  4. ba ô còn lại: 22, 43, 50; ngoặc quanh bốn hộp «= AB».
  - fragment 5: "Mỗi ô nhận $4=2N$ giá trị; mỗi phần tử ở $2=N$ ô."
- **Fragment:** 1–4 bốn lớp; 5 dòng đếm.
- **Ghi chú diễn giả:** $2N=4$, $N=2$. Bốn ô bằng $AB$ của bài toán 3; ô $(1,1)$ là chỗ duy nhất hàng 1 của $A$ gặp cột 1 của $B$; lớp 1 gọi lại câu hỏi của mạch 1 ($b_{21}$ góp vào (1,1) và (2,1)). Nguồn: ghi chú Ví dụ 02.14.
- **Số đếm:** ≈ 14 (trang có hình: nhắm 20, trần 30; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 6. note: §6.2, VD 02.14; `lec-02-topic-06`.
- **Quyết định:** vòng 1 (#51): bảng thay bằng hình bốn reducer xếp như $AB$; hình nhân bản cũ không dùng (hình này cho thấy cùng ý $\rho=N$). Vòng 2 (#45): lớp 2 ghi rõ danh sách xáo trộn; nhãn $a'$, $b'$ ở lớp 3; số dòng listing ở góc mỗi lớp; $A$, $B$ vẽ trong SVG; fragment 5 thay số $N=2$. Vòng 3: lớp 1 viền ô 2, 7 trong lưới $A$, $B$; lớp 2 ghi đủ bốn danh sách (đã kiểm với $A$, $B$); lớp 3 vẽ phép ghép theo $j$ thành hai hàng ô; lớp 4 «= AB». Số đếm không đổi (chỉ nhãn hình).

#### `lec02-s06-04` — Tính đúng: nhân bằng một công việc

- **Mạch / bước:** 6, bước 8 (tính đúng, thời gian); trần 50 (NT-DSFA-16 c).
- **Mặt trang:**
  - "**Bất biến:** $L_{(i,k)}$ gồm đúng hàng $i$ của $A$, cột $k$ của $B$."
  - "**Map giữ:** $a_{ij}$ tới mọi ô hàng $i$, $b_{jk}$ tới mọi ô cột $k$."
  - "Reduce ghép theo $j$ nên ra $(AB)_{ik}$, mọi thứ tự."
  - "Thời gian: $N^3$ phép nhân trên $N^2$ reducer; tốt nhất bằng xấu nhất."
- **Ghi chú diễn giả:** MAP-NHÂN-BẢN giữ bất biến: $a_{ij}$ tới cả hàng ô $i$, $b_{jk}$ tới cả cột ô $k$. Mỗi reducer $N$ phép nhân; mọi số đếm chỉ phụ thuộc $N$, nên tốt nhất và xấu nhất trùng nhau. Ma trận đặc nên mọi đầu vào cùng cấp cho cùng số đếm; ma trận thưa cho các số này là cận trên. Nguồn: ghi chú Mệnh đề 02.35; MMDS §2.3.10.
- **Số đếm:** ≈ 50 (trần 50, NT-DSFA-16 c). **Mục tiêu:** 2, 6. note: §6.3, MĐ 02.35; `lec-02-topic-06`.
- **Quyết định:** vòng 1 (#47, #52): trang tính đúng riêng, đặt sau chạy tay; có "Bất biến:". Vòng 2 (#46): ba bước bất biến, Map giữ (viết gọn, tên MAP-NHÂN-BẢN ở ghi chú diễn giả để về ≤ 50), Reduce ra $(AB)_{ik}$; câu thời gian thay mục tốt nhất, xấu nhất (số đếm chỉ phụ thuộc $N$, nên hai trường hợp trùng nhau ở ma trận đặc). Vòng 3: dòng thời gian trả lời thẳng tốt nhất / xấu nhất; lý do (số đếm chỉ phụ thuộc $N$) ở ghi chú diễn giả; "với mọi thứ tự" viết gọn để bù.

#### `lec02-s06-05` — Chi phí: tỷ lệ nhân bản và kích thước reducer

- **Mạch / bước:** 6, bước 8 (chi phí; thước đo của các cải tiến).
- **Mặt trang:**
  - "Kích thước reducer (reducer size) $\tD q$: số giá trị lớn nhất nhận vào bộ nhớ."
  - "Tỷ lệ nhân bản (replication rate) $\tC\rho$: cặp mỗi bản ghi."
  - công thức hiển thị $\tB H=\tC\rho\cdot\lvert\mathcal I\rvert$
  - bảng (số trong ô không tính):

    | | $\tC\rho$ | $\tD q$ | $\tB H$ | $\tA I=\lvert\mathcal I\rvert$ |
    |---|---|---|---|---|
    | cấp 2 | 2 | 4 | $2\cdot8=16$ | 8 |
    | cấp 1000 | 1000 | 2000 | $1000\cdot2\cdot10^6=2\cdot10^9$ | $2\cdot10^6$ |
  - "**Trực quan.** Mỗi giá trị qua mạng dùng cho 1 phép nhân."
- **Ghi chú diễn giả:** $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$, $\lvert L_\kappa\rvert\le q$ với mọi khóa. Nhân theo hàng có $\rho=1$, $q=4$ trên ví dụ $4\times4$. $H=2N^3$ gấp $N$ lần $I=2N^2$. $q=2N$ vừa bộ nhớ một máy. Một công việc: $\rho=N$, $q=2N$, $H=2N^3$, $I=2N^2$. $q$ nhỏ: danh sách vừa bộ nhớ một máy và nhiều reducer chạy song song. Đếm từ đo theo văn bản như ví dụ hai văn bản: $\rho=5/2$. Với $N=1000$, mỗi reducer chỉ dùng 2 000 giá trị của bộ nhớ một máy. Nguồn: ghi chú Định nghĩa 02.33, Mệnh đề 02.36; MMDS §2.6.1, tr. 61–62.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 3, 6. note: §6.1, §6.3, Đ 02.33, MĐ 02.36; `lec-02-topic-06`.
- **Quyết định:** vòng 1 (#47, #49): định nghĩa $q$, $\rho$ dời xuống sau tính đúng; định nghĩa đóng vai chú giải "$X$: nghĩa" của công thức $H$ (NT31); bảng có hàng cấp 2 khớp ví dụ; hàng nhân theo hàng ở ghi chú diễn giả (đo vượt 40); ý $\rho q=2N^2$ chuyển sang `s07-03`. Vòng 2 (#47): định nghĩa $\rho$ gộp $\lvert\mathcal I\rvert$; tiêu đề cột $I=\lvert\mathcal I\rvert$; ô $H$ ghi phép nhân $\rho\cdot\lvert\mathcal I\rvert$; "Không Combine:" ở dòng chữ, không trong `\text{}`; câu Trực quan mở dãy "mỗi giá trị gửi đi dùng cho $u$ phép nhân" ($u=1$ ở đây, $N/g$ ở hai thuật toán sau). $\rho$ viết thành công thức $\lvert Z\rvert/\lvert\mathcal I\rvert$ trong công thức hiển thị; vế "$q=2N$ vừa một máy" của câu Trực quan ở ghi chú diễn giả (đo vượt 40). Vòng 3: bỏ vế $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$ ($Z$ chưa định nghĩa trên mặt trang; "cặp mỗi bản ghi" đã định nghĩa $\rho$); $q$ là số giá trị reducer nhận "vào bộ nhớ"; Trực quan "qua mạng" nhắc nghĩa $H$ (NT9); ô $H$ cấp 1000 ghi $2\cdot10^9$ (số của dòng dẫn mạch sau). Bù chữ: bỏ nhãn "Không Combine:" (listing đã nói), "reducer" thứ hai trong định nghĩa $q$. Ghi chú diễn giả: $N^3$ phép nhân, mỗi phép hai giá trị gửi riêng, nên $H=2N^3$; công thức đúng khi không Combine.

#### `lec02-s06-06` — Bài tập: chi phí truyền thông của nhân bằng một công việc

- **Mạch / bước:** 6, bước 10.
- **Mặt trang:**
  - "**Câu hỏi:** tính $C$ của nhân theo ô, theo $N$."
  - "**Lời giải:** cấp 2 đọc 8, gửi 16: $C=24$; tổng quát:"
  - công thức hiển thị $C=\tA I+\tB H=2N^2+2N^3$
  - "$\tB H$ gấp $N$ lần $\tA I$."
- **Ghi chú diễn giả:** nguồn MMDS Exercise 2.5.1(d), tr. 59 (Bài tập 02.4 của ghi chú). $H=2N^3$ vì mỗi bản ghi phát $N$ cặp; $N^2$ ô đầu ra không tính vào $C$.
- **Số đếm:** ≈ 26 (trần 40). **Mục tiêu:** 3, 6. note: §6.3, Bài tập 02.4; `lec-02-topic-06`.
- **Quyết định:** vòng 1 (#53): lời giải hai bước, công thức tổng quát hiển thị (`INLINEREL`). Vòng 2 (#48): thêm "Phần lớn là $H$". Vòng 3: "gấp $N$ lần $I$" làm cầu sang cải tiến về sau; ghi chú diễn giả dặn dừng chờ sinh viên tính trước lời giải. Giữ trung vị ≤ 30: câu hỏi gọi tên "nhân theo ô" (tên dùng ở mạch sau); "Phần lớn là" bỏ, ý nằm trong "$H$ gấp $N$ lần $I$".

### Mạch 7 — Nhóm hàng–cột và khối vuông (`#/7`, 11 trang, 20 phút)

Hai vòng ngắn của cải tiến (bước 9) cho bài toán nhân hai ma trận: (a) nhóm hàng–nhóm cột: ý tưởng, mã giả, chạy tay kèm chi phí (▶ Ví dụ 02.15), rồi cận dưới cho mọi thuật toán một công việc (trang ý tưởng chứng minh); (b) hai công việc với khối vuông: ý tưởng (tổng bộ phận $x_{i\hat\jmath k}$), mã giả, chạy tay (▶ Ví dụ 02.16), chi phí kèm câu hỏi của mạch, so sánh ba thuật toán bằng đồ thị $H$ theo $q$; bài tập 02.5. Ứng với mục `##` 7 của ghi chú "Nhóm hàng–nhóm cột và hai công việc với khối vuông". Ví dụ chính: hai ma trận $2\times2$ với hai công việc (`s07-07`); `s07-03` là chạy tay thứ hai (ngoại lệ NT23, mục 11).

#### `lec02-s07-00` — Nhóm hàng–cột và khối vuông (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 7; `id="mach-7"`.
- **Mặt trang:** "7."; tên "Nhóm hàng–cột và khối vuông"; lead (24 âm tiết): "Nhân theo ô gửi 2 tỷ cặp ở cấp 1 000; reducer nhận nhiều hơn, mỗi phần tử ít bản sao hơn."; keys: "nhóm hàng · nhóm cột · cận dưới · khối vuông · tổng bộ phận".
- **Ghi chú diễn giả:** kế thừa $\rho=N$, $q=2N$, $H=2\cdot10^9$ ở $N=1000$ của mạch 6; nhiệm vụ: đổi $q$ lấy $\rho$, rồi vượt cận dưới bằng hai công việc; đầu ra cho Tổng kết: $H=4N^4/q$ và $3\sqrt2N^3/\sqrt q$. Nguồn: ghi chú §7.
- **Số đếm:** không tính. **Mục tiêu:** 6.
- **Quyết định:** vòng 3: "Nhân theo ô" thay "Một công việc" ở lead; từ đây "một công việc" chỉ dùng cho mọi thuật toán một công việc (cận dưới, đường trên đồ thị).

#### `lec02-s07-01` — Một reducer tính cả một khối của tích

- **Mạch / bước:** 7, bước 9 (giới hạn có số và ý tưởng của cải tiến 1).
- **Mặt trang:** dòng mở: "Theo ô: $q=2N$, $H=2\cdot10^9$ ở $N=1000$; cho phép $q=2\cdot10^4$." Hình `nhom-hang-cot-slide.svg` (trái; vẽ phẳng cùng bố cục với hình khối vuông và hình cận dưới: $A$ bên trái, $B$ phía trên, lưới $AB$ ở giữa; nhãn chỉ số hàng 1, 2 | 3, 4 cạnh $A$, chỉ số cột trên $B$; «nhóm hàng 1», «nhóm hàng 2», «nhóm cột 1», «nhóm cột 2»; reducer (1, 2) tô; $a_{12}$ đánh dấu, hai mũi tên tới khối (1,1), (1,2) «2 bản sao»; $b_{23}$ đánh dấu, hai mũi tên tới (1,2), (2,2), «g = 2», «2 bản sao», «8 + 8 = 16», ô «4 ô riêng: 32»); cột phải:
  - "Reducer (nhóm hàng $\hat\imath$, nhóm cột $\hat k$): một khối của $AB$."
  - dòng khẳng định: "$N=4$, $g=2$: 2 bản sao thay cho 4."
- **Ghi chú diễn giả:** nhóm $g$ hàng của $A$ và $g$ cột của $B$; reducer $(\hat\imath,\hat k)$ tính khối $(N/g)\times(N/g)$ của $AB$. Ô «4 ô riêng: 32» trên hình là số giá trị bốn reducer của thuật toán một công việc nhận cho cùng bốn ô. $g=N$ trở về thuật toán một công việc của mạch 6; $g=1$ cho một reducer nhận cả hai ma trận. Nguồn: ghi chú §7.1 (đoạn mở); MMDS §2.6.7, tr. 69–70.
- **Số đếm:** ≈ 28 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 6. note: §7.1; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#54): dòng mở khẳng định có số kế thừa; dòng $\gamma(i)$ sang "Đầu vào:" của listing; nhãn hình mới. Vòng 2 (#50): reducer gọi tên theo nhóm hàng, nhóm cột (NT9); hình vẽ phẳng cùng bố cục ba hình của mạch. Vòng 3: dòng mở "Theo ô" (tên thuật toán, không phải mọi thuật toán một công việc); hình ghi chỉ số hàng, cột, đủ tên bốn nhóm, đánh dấu $a_{12}$ và $b_{23}$ như chạy tay.

#### `lec02-s07-02` — Thuật toán: nhân theo nhóm hàng và nhóm cột

- **Mạch / bước:** 7, bước 9 (mã giả).
- **Mặt trang:** "**Đầu vào:** thêm số nhóm $g$, chia hết $N$; nhóm $\gamma(i)=\lceil ig/N\rceil$." "**Đầu ra:** $AB$." (hai `<p>`)

  Cột trái:
  ```
  NHÂN-MA-TRẬN-THEO-NHÓM(X, N, g, m, r, h)
     ▷ g = N là nhân theo ô
  1  trả CÔNG-VIỆC-MAPREDUCE(X, MAP-THEO-NHÓM,
        REDUCE-KHỐI, m, r, h)   ▷ không Combine

  MAP-THEO-NHÓM(khóa, bản ghi)
  1  nếu bản ghi là (A, i, j, aᵢⱼ):
  2      với k̂ = 1,…,g:
           phát ((γ(i), k̂), (A, i, j, aᵢⱼ))
  3  nếu bản ghi là (B, j, k, bⱼₖ):
  4      với î = 1,…,g:
           phát ((î, γ(k)), (B, j, k, bⱼₖ))
  ```
  Cột phải:
  ```
  REDUCE-KHỐI((î, k̂), L)
  1  với mỗi hàng i của nhóm î
        và mỗi cột k của nhóm k̂:
  2      L_ik ← các (A, j, aᵢⱼ) của hàng i
               và (B, j, bⱼₖ) của cột k lấy từ L
  3      REDUCE-TÍCH-VÔ-HƯỚNG((i, k), L_ik)
  ```
- **Dòng dưới listing:** "Ô $(i,k)$ ở reducer $(\gamma(i),\gamma(k))$, đủ hàng $i$, cột $k$." "$g^2$ reducer, vẫn $N^3$ phép nhân." (hai `<p>`)
- **Ghi chú diễn giả:** dòng dưới listing là lập luận tính đúng: $L_{ik}$ trùng danh sách của Mệnh đề 02.35. Mỗi reducer $N(N/g)^2$ phép nhân. Nhóm của chỉ số là $\lceil ig/N\rceil$. Nguồn: ghi chú Thuật toán 02.37, §7.1.
- **Số đếm:** ≈ 30 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 12 dòng, cột phải 6 dòng. **Mục tiêu:** 6. note: §7.1, TT 02.37; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#54, #56, #75, #76): $\gamma$ ở "Đầu vào:"; thêm dòng số reducer và phép nhân; dòng "phát" xuống dòng nối không số; ghi chú diễn giả không biểu thức Python. Vòng 2 (#50): ý "$g=N$ là nhân theo ô" nối với thuật toán một công việc, đặt thành chú thích ▷ dưới chữ ký (trang giữ ≤ 30). Vòng 3: REDUCE-KHỐI chỉ đánh số dòng bước, dòng nối không số (quy ước §0.4, như MAP-THEO-NHÓM); "số nhóm $g$" nêu nghĩa của $g$. Giữ trung vị ≤ 30: "ở reducer", "$g^2$ reducer, vẫn …".

#### `lec02-s07-03` — Ví dụ: nhóm hàng–cột với $N=4$, chạy tay ▶

- **Mạch / bước:** 7, chạy tay ngay sau listing; `data-handrun="true"`; chi phí của cải tiến 1.
- **Mục đích:** chạy MAP-THEO-NHÓM và REDUCE-KHỐI trên hai phần tử, rồi đọc ra $\rho$, $q$, $H$.
- **Mặt trang:** "**Ví dụ.** $N=4$, $g=2$." Bảng:

  | Hàm con | Vào | Ra |
  |---|---|---|
  | MAP-THEO-NHÓM | $a_{12}$ | $(1,1)$, $(1,2)$ |
  | MAP-THEO-NHÓM | $b_{23}$ | $(1,2)$, $(2,2)$ |
  | REDUCE-KHỐI $(1,2)$ | hàng 1–2 của $A$, cột 3–4 của $B$ | 4 ô $(1,3)$, $(1,4)$, $(2,3)$, $(2,4)$ |

  fragment 3: công thức hiển thị $\tC\rho=g=2,\qquad\tD q=\underbrace{\tfrac NgN}_{(1)}+\underbrace{\tfrac NgN}_{(2)}=16,\qquad g=\dfrac{2N^2}{\tD q}$, `.formula-legend` "(1) hàng $A$; (2) cột $B$"; công thức hiển thị $\tB H=\tC\rho\cdot2N^2=\dfrac{4N^4}{\tD q}=64$
  fragment 4: "**Trực quan.** Mỗi giá trị gửi đi dùng cho $N/g=\tD q/(2N)$ phép nhân; $\tD q$ gấp đôi, $\tB H$ còn nửa."
  fragment 2 (cùng hàng Reduce): công thức hiển thị $(AB)_{13}=a_{11}b_{13}+\boxed{a_{12}b_{23}}+a_{13}b_{33}+a_{14}b_{43}$
- **Fragment:** 1 hai hàng Map ($a_{12}$ và $b_{23}$ cùng tới reducer $(1,2)$, tô); 2 hàng Reduce và công thức $(AB)_{13}$; 3 công thức; 4 dòng Trực quan.
- **Ghi chú diễn giả:** hàng 1 và 2 cùng nhóm 1; cột 3 thuộc nhóm 2, nên $a_{12}$ và $b_{23}$ gặp nhau ở reducer $(1,2)$, góp $a_{12}b_{23}$ vào ô $(1,3)$; $b_{21}$ chỉ tới $(1,1)$, $(2,1)$. Lượng truyền không phụ thuộc giá trị phần tử: tốt nhất bằng xấu nhất. Mỗi giá trị tới reducer dùng cho $N/g=2$ phép nhân, nên $H=2N^3/(N/g)$. Mỗi phần tử phát $g$ cặp, nên $\rho=g$; reducer nhận $N/g$ hàng và $N/g$ cột, mỗi hàng, cột $N$ phần tử, nên $q=2N^2/g$ và $\rho q=2N^2$ như ở mạch 6. Reducer $(1,2)$ tính bốn ô $(1,3)$, $(1,4)$, $(2,3)$, $(2,4)$. $g=N=4$ cho $H=128$. Với $N=1000$, $q=2\cdot10^4$: $g=100$, $H=2\cdot10^8$. Nguồn: ghi chú Mệnh đề 02.38, Ví dụ 02.15.
- **Số đếm:** ≈ 40 (trần 40; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 3, 6. note: §7.1, MĐ 02.38, VD 02.15; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#55, #56; Chờ tác giả, mặc định chấp nhận): trang chi phí đổi thành trang chạy tay có chi phí, để listing `s07-02` có chạy tay ngay sau (NT-DSFA-14 bước 6); công thức $q$ có nhãn hai thành phần. Vòng 2 (#49, #57): sửa lỗi nội dung $b_{21}$ thành $b_{23}$ ($b_{21}$ không tới reducer $(1,2)$); hàng REDUCE-KHỐI ghi vào hàng 1–2 của $A$, cột 3–4 của $B$, ra bốn ô (16 giá trị đọc ra ở công thức $q$, để trang ≤ 40); $g=2N^2/q$ và $H=\rho\cdot2N^2$; câu Trực quan theo số phép nhân mỗi giá trị gửi đi (cùng một ý ở ba thuật toán). Vòng 3: đặc tả fragment thống nhất (hai hàng Map; hàng Reduce); fragment 2 có công thức $(AB)_{13}$ với số hạng $a_{12}b_{23}$ đóng khung, khép vòng hai phần tử vừa theo dõi.

#### `lec02-s07-04` — Ý tưởng chứng minh: cận dưới cho một công việc

- **Mạch / bước:** 7, bước 8 cho bài toán (giới hạn của mọi thuật toán một công việc); trần 50.
- **Mặt trang:** hình `can-duoi-slide.svg` (trái, 45 %; vẽ phẳng cùng bố cục: $A$ trái, $B$ trên, lưới $AB$ giữa; nhãn «phải trọn hàng», «s hàng», «t cột», «st ô», phần hàng không trọn tô xám nhãn «phần hàng: bỏ»; dùng số của chạy tay ($N=4$, $q_\omega=16$): ngoặc dọc $s$ hàng của $A$ «sN số», ngoặc theo $t$ cột của $B$ «tN số», hộp «tổng ≤ $q_\omega$»; ô phụ hai cột tiêu đề «16 giá trị»: «2 hàng, 2 cột: 4 ô» (đậm), «3 hàng, 1 cột: 3 ô» (nhạt); nhãn «lớn nhất khi s = t»); cột phải, ba bước đánh số:
  1. "Reducer tính ô $(i,k)$ chỉ khi đủ hàng $i$, cột $k$."
  2. "Reducer $\omega$ nhận $q_\omega$ giá trị, $q_\omega\le\tD q$; $s$ hàng trọn, $t$ cột trọn tốn $N(s+t)$ trong số đó."
  3. "Phủ đủ $N^2$ ô:" công thức hiển thị `aligned` ba dòng: $st\le\big(\tfrac{s+t}2\big)^2\le\dfrac{q_\omega^2}{4N^2}$ / $\sum_\omega q_\omega=\tB H=2N^2\tC\rho$ / $\sum_\omega\dfrac{q_\omega^2}{4N^2}\ge N^2\ \Longrightarrow\ \sum_\omega q_\omega^2\ge4N^4\ \Longrightarrow\ \tC\rho\ge\dfrac{2N^2}{\tD q}$, rồi "(bước cuối: Bài tập 02.5)".
  - "$N=1000$, $q=2\cdot10^4$: $\rho\ge100$, $H\ge2\cdot10^8$; nhóm hàng–cột, $g=100$, đạt cận."
- **Ghi chú diễn giả:** bước 2: $N(s+t)\le q_\omega$ ($s=t$: Bài tập 02.8), và theo bất đẳng thức giữa trung bình cộng và trung bình nhân $st\le q_\omega^2/(4N^2)$ (Bài tập 02.8, recitation). Cận chỉ áp cho reducer tính trọn ô; muốn $H$ nhỏ hơn ở cùng $q$ cần hơn một công việc. Nguồn: ghi chú Nhận xét 02.39; MMDS §2.6.7, tr. 70–71.
- **Số đếm:** ≈ 47 (trần 50, NT-DSFA-16 c). **Mục tiêu:** 6. note: §7.1, NX 02.39; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#57): bước 3 chỉ giữ tổng bình phương, bước cuối thành Bài tập 02.5 (`s07-10` không bị lộ); giữ tiêu đề "Ý tưởng chứng minh:" (trần 50). Vòng 2 (#51): bước 2 tách hai quan hệ (`INLINEREL`), ghi nguồn $s=t$; bước 3 thêm $\sum q_\omega=2N^2\rho$ và tổng số ô phủ; dòng cuối thêm $H\ge2\cdot10^8$; hình cùng bố cục với hai hình kia. Vòng 3: bước 2 nêu ngân sách của reducer ($s$ hàng trọn, $t$ cột trọn tốn $N(s+t)$ giá trị); bất đẳng thức $st\le q_\omega^2/(4N^2)$ và $\sum q_\omega=H$ vào `aligned` của bước 3 (`INLINEREL`); hình dùng số $N=4$, $q_\omega=16$ của chạy tay (thấy $s=t$ cho nhiều ô nhất); dòng cuối thêm $g=100$ (trả lời "cho phép $q=2\cdot10^4$"); "Bài tập 02.8" sang ghi chú diễn giả.

#### `lec02-s07-05` — Khối vuông và tổng bộ phận

- **Mạch / bước:** 7, bước 9 (ý tưởng của cải tiến 2).
- **Mặt trang:** dòng mở: "Cận dưới cần reducer tính trọn ô; ở đây reducer chỉ tính tổng bộ phận." Hình `khoi-vuong-slide.svg` (trái; vẽ phẳng $N=4$, $g=2$: $A$ bên trái, $B$ phía trên, lưới $AB$ ở giữa; nhãn «nhóm thêm $j$», «$x_{1\hat11}$», «$x_{1\hat21}$»; khối $A$ hàng 1–2, cột 3–4 và khối $B$ hàng 3–4, cột 1–2 cùng màu, nhãn chung «reducer (1,2,1)», mỗi khối «2 × 2»; hộp «4 + 4 = 8»; khối (1,1) của $AB$ viền «4 tổng bộ phận»; khối của reducer (1,1,1) màu thứ hai nhạt; ngoặc «công việc 2» quanh hai mũi tên; hai mũi tên từ hai tổng bộ phận tới ô (1,1)); cột phải:
  - công thức hiển thị $x_{i\hat\jmath k}=\sum_{\gamma(j)=\hat\jmath}a_{ij}b_{jk},\qquad(AB)_{ik}=\sum_{\hat\jmath=1}^gx_{i\hat\jmath k}$
  - công thức hiển thị $x_{1\hat21}=a_{13}b_{31}+a_{14}b_{41}$
  - dòng khẳng định: "Công việc 1 tính $x_{i\hat\jmath k}$; công việc 2 cộng theo $(i,k)$."
- **Ghi chú diễn giả:** nhóm hàng–cột vẫn cộng trọn tổng theo $j$ nên phải nhận cả hàng, cả cột; nhóm thêm $j$ giảm $q$, đổi lại cần công việc 2. Công việc 2 có thể thêm Combine là REDUCE-CỘNG theo Mệnh đề 02.21; thủ tục không dùng. Nguồn: ghi chú §7.2 (đoạn mở); MMDS §2.6.7, tr. 72–73.
- **Số đếm:** ≈ 26 (trang có hình: nhắm 20, trần 30). **Mục tiêu:** 6. note: §7.2; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#57, #58): dòng nối với cận dưới ở đầu trang; hình vẽ phẳng có hai nhãn tổng bộ phận. Vòng 2 (#52): dòng mở thay dòng cũ (nói rõ giả thiết của cận dưới bị bỏ); dòng số $x_{1\hat21}$ với $j=3,4$; hình $N=4$, $g=2$ có hai mũi tên tới ô (1,1). Vòng 3: hình cho thấy một reducer khối vuông nhận hai khối $2\times2$, «4 + 4 = 8» đặt song song «8 + 8 = 16» của nhóm hàng–cột ($q=8$ khớp bảng so sánh).

#### `lec02-s07-06` — Thuật toán: hai công việc với khối vuông

- **Mạch / bước:** 7, bước 9 (mã giả).
- **Mặt trang:** "**Đầu vào:** như nhân theo nhóm." "**Đầu ra:** $AB$." (hai `<p>`)

  Cột trái:
  ```
  NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC(X, N, g, m, r, h)
  1  Y₁ ← CÔNG-VIỆC-MAPREDUCE(X, MAP-KHỐI-VUÔNG,
        REDUCE-TỔNG-BỘ-PHẬN, m, r, h)   ▷ công việc 1
  2  trả CÔNG-VIỆC-MAPREDUCE(Y₁, MAP-ĐỒNG-NHẤT,
        REDUCE-CỘNG, m, r, h)
     ▷ công việc 2; REDUCE-CỘNG của đếm từ

  MAP-ĐỒNG-NHẤT(khóa, x)
  1  phát (khóa, x)
  ```
  Cột phải:
  ```
  MAP-KHỐI-VUÔNG(khóa, bản ghi)
     ▷ khác MAP-THEO-NHÓM: khóa thêm γ(j)
  1  nếu bản ghi là (A, i, j, aᵢⱼ):
  2      với k̂ = 1,…,g:
           phát ((γ(i), γ(j), k̂), (A, i, j, aᵢⱼ))
  3  nếu bản ghi là (B, j, k, bⱼₖ):
  4      với î = 1,…,g:
           phát ((î, γ(j), γ(k)), (B, j, k, bⱼₖ))

  REDUCE-TỔNG-BỘ-PHẬN((î, ĵ, k̂), L)
  1  REDUCE-KHỐI((î, k̂), L)
     ▷ L chỉ có j với γ(j) = ĵ:
       mỗi ô phát ((i, k), x_iĵk)
  ```
- **Dòng dưới listing:** "Công việc 2 cộng $g$ tổng bộ phận mỗi ô: $N^2(g-1)$ phép cộng." "$g^3$ reducer, vẫn $N^3$ phép nhân." (hai `<p>`)
- **Ghi chú diễn giả:** MAP-ĐỒNG-NHẤT là định nghĩa một dòng của ghi chú, viết thành thủ tục riêng để listing đủ. Mỗi ô nhận đủ $N$ số hạng qua $g$ tổng bộ phận. Tính đúng: reducer $(\hat\imath,\hat\jmath,\hat k)$ nhận đúng khối $(\hat\imath,\hat\jmath)$ của $A$ và $(\hat\jmath,\hat k)$ của $B$; các nhóm $\hat\jmath$ phân hoạch $\{1,\ldots,N\}$. Nguồn: ghi chú Thuật toán 02.40, §7.2.
- **Số đếm:** ≈ 28 (trang listing: chữ ngoài `pre`, trần 40). Cột trái 9 dòng, cột phải 11 dòng. **Mục tiêu:** 6. note: §7.2, TT 02.40; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#59): dòng dưới listing gọi lại REDUCE-CỘNG bằng việc nó làm (cộng $g$ tổng bộ phận). Vòng 2 (#56): dòng "phát" thành dòng nối không số, như listing nhóm hàng–cột; chú thích ▷ dưới chữ ký MAP-KHỐI-VUÔNG nêu chỗ khác MAP-THEO-NHÓM; dòng dưới listing nêu số phép cộng của công việc 2. Vòng 3: REDUCE-TỔNG-BỘ-PHẬN gọi thẳng REDUCE-KHỐI (gọi lại hàm con, NT-DSFA-14 bước 6), ý "chỉ có $j$ của nhóm $\hat\jmath$" thành chú thích ▷. Chú thích "REDUCE-CỘNG của đếm từ" (lần dùng trước cách năm mạch).

#### `lec02-s07-07` — Ví dụ: hai công việc trên hai ma trận $2\times2$, chạy tay ▶

- **Mạch / bước:** 7, chạy tay; `data-handrun="true"`; ví dụ chính của mạch.
- **Mặt trang:** "**Ví dụ.** $N=2$, $g=2$: mỗi khối một phần tử." Fragment 1: "MAP-KHỐI-VUÔNG: $a_{12}\to(1,2,1),(1,2,2)$; $b_{21}\to(1,2,1),(2,2,1)$." Bảng, cột 2–3 hiện cùng fragment 2 (REDUCE-TỔNG-BỘ-PHẬN), cột 4 cùng fragment 3 (REDUCE-CỘNG):

  | Ô $(i,k)$ | reducer $(i,1,k)$ | reducer $(i,2,k)$ | REDUCE-CỘNG |
  |---|---|---|---|
  | $(1,1)$ | $1\cdot5=5$ | $2\cdot7=14$ | $5+14=19$ |
  | $(1,2)$ | $1\cdot6=6$ | $2\cdot8=16$ | $6+16=22$ |
  | $(2,1)$ | $3\cdot5=15$ | $4\cdot7=28$ | $15+28=43$ |
  | $(2,2)$ | $3\cdot6=18$ | $4\cdot8=32$ | $18+32=50$ |

  Fragment 4: "$H_1=16$, $H_2=8$, $q=2$; theo ô: $H=16$ ở $q=4$: phải so cùng $q$."
- **Fragment:** 1 MAP-KHỐI-VUÔNG; 2 REDUCE-TỔNG-BỘ-PHẬN; 3 REDUCE-CỘNG; 4 dòng đếm.
- **Ghi chú diễn giả:** hai công việc gửi 24 cặp với $q=2$, một công việc 16 cặp với $q=4$: so $H$ ở hai $q$ khác nhau không cho biết thuật toán nào tốt hơn (câu hỏi tự kiểm tra 2 của §7). Tệp mã in `[[19, 22], [43, 50]]`. Nguồn: ghi chú Ví dụ 02.16.
- **Số đếm:** ≈ 28 (trần 40; đếm khi mọi fragment đã hiện). **Mục tiêu:** 1, 6. note: §7.2, VD 02.16; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#60): mỗi fragment một hàm con; bảng xếp theo ô $(i,k)$; dòng đếm nêu "khác $q$" (chặn hiểu nhầm (A) của câu hỏi `s07-08`). Vòng 2 (#53): "mỗi khối một phần tử"; fragment 1 thêm $b_{21}$, gặp $a_{12}$ ở $(1,2,1)$ cho $2\cdot7=14$; cột gọi tên reducer; fragment 4 nói $H_1$ bằng một công việc khi $N=g$. Vòng 3: fragment 4 nêu số của theo ô ($H=16$ ở $q=4$) và kết luận "phải so cùng $q$" (chặn hiểu nhầm (A) của câu hỏi mạch).

#### `lec02-s07-08` — Chi phí: hai công việc với khối vuông

- **Mạch / bước:** 7, bước 9 (độ phức tạp của cải tiến 2); câu hỏi của mạch 7 (NT33).
- **Mặt trang:**
  - công thức hiển thị $\tD q=\underbrace{(N/g)^2}_{A}+\underbrace{(N/g)^2}_{B}=\dfrac{2N^2}{g^2},\qquad g=N\sqrt{2/\tD q}$ (ngoặc dưới ghi khối của $A$, khối của $B$ bằng ký hiệu, không thêm dòng chú giải).
  - công thức hiển thị $\tB{H_1}+\tB{H_2}=\underbrace{2N^2\cdot g}_{(1)}+\underbrace{N^2\cdot g}_{(2)}=3gN^2=\dfrac{3\sqrt2\,N^3}{\sqrt{\tD q}}$, `.formula-legend` "(1) $g$ bản sao; (2) $g$ tổng bộ phận".
  - "**Trực quan.** Mỗi giá trị dùng cho $N/g=\sqrt{\tD q/2}$ phép nhân; thêm (2)."
  - hộp "**Câu hỏi:** cùng $q$, $\tB H$ hai công việc nhỏ hơn khi nào? (A) mọi $q$ (B) $q<8N^2/9$ (C) $q\le2N$"
- **Hiểu nhầm của phương án sai:** (A) suy rộng từ hai cỡ đã tính; (C) nghĩ hai công việc chỉ hơn thuật toán một công việc cơ bản $q=2N$.
- **Ghi chú diễn giả:** $N=2$, $g=2$: $16+8=24$ như chạy tay. Hai số hạng của $q$ là khối $(N/g)\times(N/g)$ của $A$ và của $B$. Chú giải $H$: (1) mỗi phần tử có $g$ bản sao; (2) mỗi ô nhận $g$ tổng bộ phận. Mỗi giá trị của khối $A$ nhân với $N/g$ phần tử của khối $B$, nên $H$ giảm theo $\sqrt q$: $q$ gấp 4 thì gửi một nửa. Đầu vào công việc 2 không phải truyền vì tác vụ Map của nó chạy tại nút đã chạy tác vụ Reduce của công việc 1 (MMDS §2.6.7, tr. 73), nên so $H_1+H_2$. $N=4$, $q=8$: $g=2$, $64+32=96$, một công việc 128. Nguồn: ghi chú Mệnh đề 02.41.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 3, 6. note: §7.2, MĐ 02.41; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#61): thêm công thức $g$, chú giải hai thành phần, câu Trực quan song song `s07-03`; dòng thay số dùng ví dụ chính; giả thiết "Map công việc 2 tại chỗ" ở ghi chú diễn giả (đo vượt 40 khi lên mặt trang); dòng $N=4$ sang bảng `s07-09`. Vòng 2 (#54): $q$ viết thành tổng hai khối; câu Trực quan theo số phép nhân mỗi giá trị (cùng ý với hai thuật toán trước); bỏ dòng $16+8=24$ (đã ở chạy tay) để bù. Đo vượt 40 nên: ngoặc dưới của $q$ mang nhãn $A$, $B$ trong công thức, không có dòng chú giải riêng, chú giải $H$ giữ bản ngắn, vế "$q$ gấp 4, gửi một nửa" ở ghi chú diễn giả. Vòng 3: ngoặc dưới của $H$ ghi thừa số $2N^2\cdot g$, $N^2\cdot g$ (phần tử, ô); câu Trực quan thêm giá phải trả "thêm (2)" (vế một mình đẩy về phương án (A)), bỏ "Khối vuông:" để bù; câu hỏi nêu $H$ (giả thiết không tính $I$ của công việc 2 nằm sẵn trong câu).

#### `lec02-s07-09` — So sánh ba thuật toán nhân hai ma trận

- **Mạch / bước:** 7, bước 8 cho bài toán (so sánh); lời giải câu hỏi của mạch 7. Tiêu đề khớp `cap60`; trang có hình, đo theo trần 30.
- **Mặt trang:** hình `h-theo-q-slide.svg` (trái, 55 %): đồ thị log–log $N=1000$, trục tung nhãn «$H_1=2N^3/u$»; đường $4N^4/q$ dốc −1, nhãn «một công việc», cạnh đó «$u=q/2N$», «$q$ ×2: $H$ ÷2», vùng dưới tô nhạt nhãn «ngoài tầm một việc»; đường $3\sqrt2N^3/\sqrt q$ dốc −1/2, nhãn «hai công việc», cạnh đó «$u=\sqrt{q/2}$», «$q$ ×4: $H$ ÷2»; giao điểm $q=8N^2/9$; chấm tại $q=2\cdot10^4$ trên hai đường ($2\cdot10^8$, $3\cdot10^7$); chấm $q=2N$ nhãn «theo ô, $g=N$», «$u=1$»; đường $4N^4/q$ bắt đầu ở chấm $q=2N$ (một công việc cần $q\ge2N$), trục hoành từ $2\cdot10^3$ tới $2\cdot10^6$. Cột phải:
  - bảng $N=4$, $q=8$:

    | Thuật toán | $g$ | $\tB H$ |
    |---|---|---|
    | một công việc ($g=N$) | 4 | 128 |
    | hai công việc | 2 | 96 |
  - công thức hiển thị $\dfrac{4N^4/q}{3\sqrt2\,N^3/\sqrt q}=\dfrac{2\sqrt2}{3}\cdot\dfrac{N}{\sqrt q}>1\iff q<\dfrac{8N^2}{9}$
  - "**Lời giải:** (B): bên trái giao điểm $q=8N^2/9$."
  - "**Giả thiết:** so $\tB H$; $\tA I$ của công việc 2 không tính."
- **Ghi chú diễn giả:** đường một công việc vừa là giá trị nhóm hàng–cột đạt, vừa là cận dưới của mọi thuật toán một công việc. $8N^2/9\approx8{,}9\cdot10^5$ ở $N=1000$. Tính đủ $C$, công việc 2 còn đọc $gN^2$ bản ghi: hai công việc $C=2N^2+4gN^2$, một công việc $C=2N^2+4N^4/q$; $N=4$, $q=8$ cả hai 160; $N=1000$, $q=2\cdot10^4$: $4{,}2\cdot10^7$ so với $2{,}02\cdot10^8$, khoảng 4,8 lần. Khi $q$ gần $2N^2$, một công việc gửi ít hơn. Nguồn: ghi chú Ví dụ 02.17 và đoạn sau nó.
- **Số đếm:** ≈ 27 (trang có hình: trần 30). **Mục tiêu:** 6. note: §7.2, VD 02.17; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#62): đồ thị $H$ theo $q$ thay ba hàng $N=1000$; đây là hình $H$ theo $q$ duy nhất của bài (`s08-04` không vẽ thêm); phương án lùi nếu hình không đọc được ở 390 px: bảng năm hàng cũ với nhãn "một công việc ($g=N$)". Vòng 2 (#55): dòng giả thiết của phép so sánh lên mặt trang, bù bằng dòng lời giải ngắn (tỷ số lớn hơn 1 đọc từ công thức hiển thị); nhãn vùng «ngoài tầm một việc»; phép tính cả $C$ ở ghi chú diễn giả. Vòng 3: nhãn $u$ (số phép nhân mỗi giá trị gửi đi được dùng) trên trục tung và cạnh ba thuật toán, nối độ dốc −1, −1/2 với vế "$q$ gấp 2 / gấp 4, gửi một nửa" (vế này đã xuống ghi chú diễn giả ở trang chi phí khối vuông); nhãn không tính số đếm. Vòng 3: công thức tỷ số thêm vế "$>1\iff q<8N^2/9$" (lời giải đọc được từ công thức); đường một công việc chỉ vẽ từ $q=2N$; chấm $q=2N$ nhãn «theo ô, $g=N$».

#### `lec02-s07-10` — Bài tập: từ tổng bình phương tới cận dưới

- **Mạch / bước:** 7, bước 10.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 02.5):** bước cuối của cận dưới: từ $q_\omega\le q$ và $\sum_\omega q_\omega^2\ge4N^4$, chứng minh $\rho\ge2N^2/q$."
  - "**Lời giải:** $\rho=\sum_\omega q_\omega/(2N^2)$ và $q_\omega^2\le q\,q_\omega$:"
  - công thức hiển thị $4N^4\le\sum_\omega q_\omega^2\le q\sum_\omega q_\omega=q\cdot2N^2\rho\ \Longrightarrow\ \rho\ge\dfrac{2N^2}{q}$
  - "Nhóm $N=4$, $g=2$: $\rho=2$, bằng cận."
  - công thức hiển thị $q_\omega=16:\quad\sum_\omega q_\omega^2=4\cdot16^2=1024=4\cdot4^4,\qquad\dfrac{2N^2}{q}=\dfrac{32}{16}=2=\rho$
- **Ghi chú diễn giả:** nguồn MMDS Exercise 2.6.2(b), tr. 74 (Bài tập 02.5 của ghi chú).
- **Số đếm:** ≈ 28 (trần 40). **Mục tiêu:** 6. note: §7.1, Bài tập 02.5; `lec-02-topic-07`.
- **Quyết định:** vòng 1 (#63): giữ đề; dòng kiểm tách thành công thức hiển thị (`INLINEREL`). Vòng 2 (#56): câu hỏi nêu tên bài tập và vai trò "bước cuối của cận dưới"; dòng kiểm ghi 1024; câu hỏi viết một câu (`PARA2`); dòng "Chia cho $2N^2q$" thành mũi tên trong công thức hiển thị (bù chữ). Vòng 3: dòng kiểm có $q_\omega=16$ và vế cận $2N^2/q=2=\rho$ cho "bằng cận".

### Mạch 8 — Tổng kết (`#/8`, 8 trang, 8 phút)

Đủ các trang của NT15 theo thứ tự: hai bảng tổng kết (P4: thêm bảng thuật toán vì bài có bảy thuật toán), "Vấn đề trung tâm" (hình ba ô khóa và bảng, hiện dần từng hàng), bài tập tổng hợp (Bài tập 02.14(b)(c), không trùng recitation, NT-DSFA-10), "Câu hỏi tự kiểm tra", "Bài tập về nhà", "Tài liệu tham khảo" (trang cuối của mạch). Không khái niệm mới. Ví dụ chính: bài tập tổng hợp ở cấp 12; câu hỏi của mạch là câu của trang bài tập này. Hình của mạch: ba ô khóa ở trang "Vấn đề trung tâm".

#### `lec02-s08-00` — Tổng kết (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 8; `id="mach-8"`.
- **Mặt trang:** "8."; tên "Tổng kết"; lead (17 âm tiết): "Mỗi bài toán: khóa gom đủ số hạng, giả thiết giữ tính đúng, lượng đọc và gửi."; keys: "bảng tổng kết · vấn đề trung tâm · bài tập tổng hợp".
- **Ghi chú diễn giả:** kế thừa đầu ra của mạch 2–7: từ, hàng, ô là ba khóa; $\oplus$ kết hợp, giao hoán là giả thiết của Combine; $H$ từ $2\cdot10^9$ xuống $3\cdot10^7$ ở cấp 1 000. Nhiệm vụ: trả lời câu hỏi trung tâm có điều kiện; đầu ra: bài tập về nhà và phần recitation. Nguồn: ghi chú, Tóm tắt chương.
- **Số đếm:** không tính.
- **Quyết định:** vòng 3: lead nói "giả thiết" không kèm "một" (mỗi kết quả ở bảng tiếp có nhiều giả thiết) và thêm "lượng đọc" (cải tiến của bài $Av$ giảm lượng đọc).

#### `lec02-s08-01` — Bảng tổng kết

- **Mặt trang:** bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán` (bốn hàng; lượng đọc và lượng truyền của từng thuật toán ở bảng tiếp):

  | Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán |
  |---|---|---|
  | tính đúng | phần rời nhau của $X$; $h$ là hàm; Reduce không phụ thuộc thứ tự | REDUCE$(\kappa,L_\kappa)$ một lần mỗi khóa |
  | cộng $n$ số | chia đều $P$ máy | $T_P=(n/P+P-2)\tau$, nhỏ nhất ở $P=\sqrt n$; $n=16$, $P=4$: $(4+4-2)\tau=6\tau$ |
  | Combine gọi mấy lần cũng đúng | $\oplus$ kết hợp, giao hoán; $\mathrm{Reduce}=\phi(\bigoplus L)$ | $(6,2)\oplus(9,1)=(15,3)$, $\phi=15/3=5$ |
  | số bản sao $\tC\rho$ | một công việc; reducer giữ trọn hàng $i$, cột $k$ | $\tC\rho\ge2N^2/\tD q$; $N=1000$, $\tD q=2\cdot10^4$: $\tC\rho\ge100$ |
- **Ghi chú diễn giả:** mỗi hàng ứng với Mệnh đề 02.13, 02.21, 02.17, Nhận xét 02.39. Hàng Combine: $(15,3)$ cho $\mu=15/3=5$ dù chia dãy 2, 4, 9 thế nào; lượng gửi $H$ của Combine (Mệnh đề 02.22) ở bảng tiếp. Hàng cận dưới: reducer tính trọn ô $(i,k)$ nên giữ trọn hàng $i$ của $A$ và cột $k$ của $B$. Nguồn: ghi chú, Tóm tắt chương.
- **Số đếm:** ≈ 60 (trần 60). **Mục tiêu:** 2, 3, 6.
- **Quyết định:** vòng 1 (#64): giữ cột NT15; ô $T_P$ thêm điểm nhỏ nhất. Vòng 2 (#62): hàng Combine chỉ giữ giả thiết tính đúng, ô công thức là ví dụ $(15,3)$, cận $H$ sang bảng tiếp; "gọi mấy lần cũng đúng" sang cột Kết quả; "phần rời nhau của $X$" (phần của gì); "cộng $n$ số" thay "thời gian pha"; "reducer giữ hàng $i$, cột $k$". Đề xuất "mỗi bản ghi một phần" và "đầu ra không đổi" đo vượt 60, nên viết gọn như trên. Vòng 3: hàng xếp theo thứ tự bài (cộng $n$ số trước Combine); ô $T_P$ thay số $n=16$, $P=4$ của bảng chạy tay $T_P$, ô Combine thêm $\phi=15/3=5$; "$\mathrm{Reduce}=\phi(\bigoplus L)$" viết trọn trong công thức (bù chữ); kết quả "số bản sao $\rho$" gọi tên $\rho$ (chiều cận đọc ở ô công thức) (NT9: lần dùng trước cách hơn năm trang); giả thiết cận dưới có chữ "trọn"; ô công thức thêm số $N=1000$ của trang ý tưởng chứng minh cận dưới.

#### `lec02-s08-02` — Bảng tổng kết (tiếp)

- **Mặt trang:** bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí` (P4), hàng xếp theo bài toán; khóa ghi trong ngoặc ở ô Thuật toán; ô Bảo đảm của mỗi cải tiến nêu giới hạn nó sửa; số trong ngoặc ở ô Chi phí là số của ví dụ xuyên suốt:

  | Thuật toán | Đầu vào | Bảo đảm | Chi phí |
  |---|---|---|---|
  | đếm từ ($w$) | $d_1,d_2,\dots$ | $(w,c(w))$ | $\tA I=\tB H=\sum_i\ell_i$ ($3+2=5$) |
  | có Combine ($w$) | $d_1,d_2,\dots$ | bớt cặp trùng | $\tB H$: tốt nhất $\sum_p\lvert\mathcal K(Z_p)\rvert$ ($2+2=4$), xấu nhất $\sum_i\ell_i$ |
  | trung bình ($\kappa_0$) | $a_1,a_2,\dots$ | $\mu$ đúng dù Combine | $\tB H\le m$; $(15,3)$, $\mu=5$ |
  | theo hàng ($i$) | $A$, $v$ | $y=Av$ | $\tA I=n+mN$ ($16+4\cdot4=32$); $\tB H=n$ ($16$), Combine ($8$); bộ nhớ $N$ |
  | theo dải ($i$) | $A$, $v$, $\beta$ | $y$, $v$ vượt bộ nhớ | $\tA I=n+mN/\beta$ ($16+4\cdot4/2=24$); bộ nhớ $N/\beta$ |
  | một công việc (ô $(i,k)$) | $A$, $B$ | $AB$ | $\tA I=2N^2$; $\tB H=2N^3$ ($N=2$: 16); $\tD q=2N$ |
  | nhóm hàng–cột (khối $(\hat\imath,\hat k)$) | $A$, $B$, $g$ nhóm | $AB$; $\tD q\ge2N$ | $\tB H=4N^4/\tD q$ ($N=4$, $\tD q=16$: 64); $\tD q=2N^2/g$ |
  | hai công việc (khối $(\hat\imath,\hat\jmath,\hat k)$) | $A$, $B$, $g$ | $AB$; $\tB H<4N^4/\tD q$ khi $\tD q<8N^2/9$ | $\tB H=3\sqrt2N^3/\sqrt{\tD q}$ ($N=4$, $\tD q=8$: 96); $\tD q=2N^2/g^2$ |
  - "Ngoặc sau tên: khóa; $\tA I$ đọc, $\tB H$ gửi, $\tD q$ cỡ reducer."
- **Ghi chú diễn giả:** chi phí là chi phí truyền thông theo Định nghĩa 02.2, đếm bản ghi và cặp; bộ nhớ đếm số thành phần mỗi tác vụ. Hàng có Combine: tốt nhất khi Combine gộp đủ trong mọi tác vụ, xấu nhất khi không cặp nào gộp được (Mệnh đề 02.22); hai văn bản gửi 4 thay 5. Theo hàng, $H$ có Combine bằng tổng số hàng phân biệt của các phần (8 ở ma trận $4\times4$); khi mọi hàng có bản ghi thì $N\le H\le n$ (Mệnh đề 02.30(b)). Nhóm hàng–cột: $g\le N$ nên $q=2N^2/g\ge2N$, chọn $g$ là chọn $q$. Hai công việc: công việc 1 gửi khối tới reducer $(\hat\imath,\hat\jmath,\hat k)$ tính tổng bộ phận, công việc 2 cộng tổng bộ phận theo ô $(i,k)$; ở $N=g=2$ gửi $16+8$. $\tC\rho$ là số bản sao mỗi phần tử, ở bảng trước. Nguồn: ghi chú, Mệnh đề 02.15, 02.22, 02.30, 02.32, 02.36, 02.38, 02.41; Thuật toán 02.24.
- **Số đếm:** ≈ 60 (trần 60). **Mục tiêu:** 3, 5, 6.
- **Quyết định:** vòng 1 (#65): giữ cột P4; ô Chi phí tách $I$, $H$, bộ nhớ hay $q$; thêm dòng "Ký hiệu:" ngắn (đo ≤ 60). Vòng 2 (#63, C2 mặc định): giữ bốn cột P4, khóa ghi trong ngoặc ở ô Thuật toán (dòng chú "Trong ngoặc: khóa" thay nhãn "Ký hiệu:"); thêm hàng "có Combine" nhận cận tốt nhất, xấu nhất từ bảng trước; $q=2N^2/g$, $q=2N^2/g^2$; "chọn được $q\ge2N$"; số ví dụ trong ô Chi phí; Đầu vào viết bằng ký hiệu để bù chữ. Dòng chú không thêm $\rho$: đo vượt 60, nên theo phương án lùi của #63 để $\rho$ ở ghi chú diễn giả (nó có ở bảng trước). Vòng 3: số trong ngoặc ghi cấu trúc ($3+2$, $16+4\cdot4$), nối về nghĩa của $\ell_i$, $n$, $m$; Đầu vào viết $d_1,d_2,\dots$ để $n$ chỉ còn nghĩa số bản ghi; ô Bảo đảm của hai cải tiến đếm từ nêu cái được sửa ("bớt cặp trùng", "$\mu$ đúng dù Combine"); hàng theo hàng bỏ cận "$H\ge N$" (chỉ đúng khi mọi hàng có bản ghi, điều kiện ở ghi chú diễn giả), ghi số 16 và 8; hàng hai công việc thêm số 96. Bù chữ: Đầu vào "$\beta$", "$g$" không kèm danh từ (nghĩa ở hàng trên và ở công thức $q$); "cỡ reducer"; dòng chú nói rõ ngoặc sau tên là khóa (ngoặc ở ô Chi phí là số); ô Bảo đảm của nhóm hàng–cột viết $AB$; $q\ge2N$ ($g\le N$, ở ghi chú diễn giả).

#### `lec02-s08-03` — Vấn đề trung tâm

- **Mặt trang:** "**Câu hỏi:** khóa nào gom đủ tổng; đọc, gửi ít nhất bao nhiêu?" Hình `khoa-ba-bai-toan-slide.svg` (dải ngang ba ô phía trên bảng, cao khoảng 240 px; ô thứ $k$ hiện cùng hàng thứ $k$ của bảng; phần đổi tô bằng viền đậm kèm nhãn, không chỉ dựa vào màu; chỉ ghép số đã có ở trang Bài toán 1, trang khóa hàng và trang khối của nhóm hàng–cột):
  - ô 1, đếm từ: máy 1 «mèo chó mèo» phát hai (mèo, 1), gộp ngay trong khung máy 1 thành (mèo, 2), viền đậm, nhãn «gộp tại máy»; hai mũi tên (chó, 1) từ hai máy hội về hộp «chó: 2», nhãn «gom qua mạng»; nhãn «khóa: từ»; dòng số «5 còn 4 cặp» ngay dưới (mèo, 2);
  - ô 2, $y=Av$: lưới $4\times4$ có vạch đứt dọc giữa cột 2 và cột 3, nhãn «2 dải»; trên hai nửa ghi «$v_1, v_2$», «$v_3, v_4$»; hàng 4 viền đậm; bốn tích 1, 2, 0, 8 chạy về hộp «$y_4$ = 11», nhãn «tích hàng 4»; nhãn «khóa: hàng»; dòng số «$I$: 32 còn 24»;
  - ô 3, $AB$, lớp thứ nhất (cùng hàng 3): lưới $4\times4$ chia bốn khối $2\times2$; khối (1, 2) viền đậm, bên trái dải «hàng 1–2 của $A$», bên trên dải «cột 3–4 của $B$»; nhãn «khóa: khối ô»; dòng số «$q$ = 16: 64 = cận»;
  - ô 3, lớp thứ hai (thêm vào, không ẩn lớp trước; cùng hàng 4): khối (1, 2) chia đôi theo $j$, hai nửa nét đứt, nhãn «thêm nhóm $j$»; dòng số «$q$ = 8: 96 < 128», nhãn phụ «hai việc» cạnh 96, «cận» cạnh 128.

  Bảng dưới hình, mỗi hàng một fragment:

  | Bài toán | $\tA I$ | $\tB H$ | Cách |
  |---|---|---|---|
  | đếm từ | $\sum_i\ell_i$ ($5$) | $\ge\sum_p\lvert\mathcal K(Z_p)\rvert$ ($4$) | có Combine |
  | $Av$ | $n+mN/\beta$ ($24$) | $\le n$ ($16$) | theo dải |
  | $AB$ | $2N^2$ | $\ge4N^4/\tD q$ ($64$) | một công việc |
  | | $2N^2+gN^2$ | $3\sqrt2N^3/\sqrt{\tD q}$ ($96$) | hai công việc, $\tD q<8N^2/9$ |
- **Fragment:** 1–3: ô $k$ của hình cùng hàng $k$ của bảng; 4: hàng 4 cùng lớp thứ hai của ô 3 (NT-DSFA-16 c).
- **Ghi chú diễn giả:** câu trả lời có điều kiện. Đếm từ: khóa là từ; kho web 400 TB, 1 000 máy đọc trong 3,2 giờ, nên mỗi cặp bớt được là bớt truyền qua mạng; Combine gộp cặp trùng trong một máy, còn cặp trùng giữa hai máy vẫn phải gửi; $H$ ít nhất bằng tổng số khóa khác nhau ở các tác vụ, đạt khi Combine gộp đủ; hai văn bản gửi 4 thay 5. Tích $Av$: khóa là hàng; chia dải thì mỗi tác vụ chỉ đọc một đoạn $v$, $I$ từ 32 còn 24 ở $\beta=2$; cải tiến này bớt lượng đọc, lượng gửi vẫn không quá $n$. Tích $AB$: khóa là nhóm ô; $4N^4/q$ là cận dưới của mọi thuật toán một công việc, nhóm hàng–cột đạt cận ($q=16$: 64); cùng $q=8$ ở $N=4$, một công việc gửi $4\cdot256/8=128$, hai công việc gửi $3\sqrt2\cdot64/\sqrt8=96$. Hai công việc ít hơn khi $q<8N^2/9$. Một công việc trên $10^4$ máy chạy một ngày gặp khoảng 10 lần máy hỏng; phục hồi ở mục Đọc thêm của ghi chú. Nguồn: ghi chú, Tóm tắt chương, đoạn cuối §7.
- **Số đếm:** ≈ 28 (trần 30). **Mục tiêu:** 3, 5, 6.
- **Quyết định:** vòng 1 (#66): bảng tách $I$, $H$; điều kiện $q<8N^2/9$. Vòng 2 (#59, #60): thêm hình ba ô khóa (hình duy nhất của mạch, trần 30), câu hỏi thay câu nhắc; hàng 1 là bản có Combine; hàng 3 "$\ge4N^4/q$, mọi một công việc"; cột Bài toán viết "tích $Av$", "tích $AB$" để bù chữ; giữ cột "Điều kiện" (bác cột "Khóa", khóa nằm trên hình); kho web lên mặt trang qua một nhãn hình; lead của mạch giữ chữ "khóa". Vòng 3: câu hỏi hỏi cả đọc và gửi (cải tiến của bài $Av$ bớt lượng đọc); ô 1 cho thấy Combine gộp trong máy, khác gom qua mạng; bỏ nhãn kho web (đo $I$, chỉ ở một ô; lý do giảm truyền ở ghi chú diễn giả); ô 2 vẽ hai dải; ô 3 hai lớp khớp hàng 3 ($q=16$: 64, đạt cận) và hàng 4 ($q=8$: 96 so với 128), sửa chỗ lệch số giữa ô 3 và hàng 3; cột cuối đổi "Điều kiện" thành "Cách" (cột trước trộn điều kiện với tên thuật toán), hàng 4 ghi "hai công việc"; hàng 1 ghi $H\ge\sum_p\lvert\mathcal K(Z_p)\rvert$ (cận dưới, đạt khi Combine gộp đủ); số ví dụ trong ngoặc. Bù chữ: bỏ "tích" ở cột Bài toán, ô Bài toán hàng 4 để trống (cùng bài với hàng 3), câu hỏi rút "mỗi".

#### `lec02-s08-04` — Bài tập: ba thuật toán nhân hai ma trận ở cấp 12

- **Mạch / bước:** 8, bài tập tổng hợp (NT15), ví dụ chính của mạch.
- **Mặt trang:**
  - "**Câu hỏi:** $N=12$, $g=3$: $\tB H$, $\tD q$; cận ở $\tD q=32$."
  - công thức hiển thị $2N^2=288,\qquad4N^4=82944$
  - "**Lời giải:**" rồi bảng, mỗi hàng một fragment:

    | Thuật toán | Công thức | $\tB H$ | $\tD q$ | $\tB H\cdot\tD q$ |
    |---|---|---|---|---|
    | theo ô, $g=N$ | $2gN^2$, $\tD q=2N^2/g$ | $3456$ | $24$ | $82944$ |
    | nhóm, $g=3$ | $2gN^2$, $\tD q=2N^2/g$ | $864$ | $96$ | $82944$ |
    | hai công việc, $g=3$ | $3gN^2$, $\tD q=2N^2/g^2$ | $864+432=1296$ | $32$ | $41472$ |
    | cận một công việc | $\tB H\tD q\ge4N^4$; $\tC\rho\ge2N^2/\tD q=288/32=9$ | $\ge\tC\rho\cdot2N^2=2592$ | $32$ | $\ge82944$ |
  - fragment 5: "**Kết luận:** theo ô, nhóm đạt cận; cùng $\tD q=32$, hai công việc gửi một nửa."
- **Ghi chú diễn giả:** nguồn Bài tập 02.14(b)(c) của `exercises.md` (MMDS Exercise 2.5.1(d), tr. 59, và Exercise 2.6.2, tr. 74); câu (a) chạy mã, để ở nhà. $2N^2=288$ phần tử; $H=\rho\cdot2N^2$. Theo ô là nhóm với $g=N$, nên hai hàng đầu cùng công thức: một công việc là cả một họ thuật toán, mọi thuật toán trong họ có $Hq\ge4N^4=82944$, theo ô và nhóm đạt dấu bằng. Hai công việc có tích bằng một nửa: nằm dưới đường cong ở trang so sánh. Ở cùng $q=72$: nhóm $g=4$ gửi 1 152, hai công việc $g=2$ gửi 864, tỷ số $4/3$.
- **Fragment:** 1–3 ba hàng thuật toán; 4 hàng cận; 5 kết luận.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 6.
- **Quyết định:** vòng 1 (#67): cột công thức, kết luận so với cận dưới ở cùng $q$; không vẽ hình (hình $H$ theo $q$ ở `s07-09`). Vòng 2 (#61): hàng 1 "theo ô, $g=N$"; cột $H\cdot q$; $q$ ghi cạnh công thức $H$; cận dưới thành hàng 4 với $Hq\ge4N^4$ (cận, không phải đẳng thức); bỏ dòng "Lời giải:" và công thức hiển thị để bù chữ; câu hỏi của mạch (NT33) là câu của trang này. Vòng 3: nhãn "**Lời giải:**" trước bảng (lời giải trên mặt trang, trần 40); công thức hiển thị $2N^2=288$, $4N^4=82944$ cho nguồn của 288; ô cận ghi $\rho\ge2N^2/q$ và $H\ge\rho\cdot2N^2$; kết luận "đạt cận" thay "đạt dấu bằng"; câu hỏi viết "cận" (bù chữ; chiều cận ở hàng cuối bảng).

#### `lec02-s08-05` — Câu hỏi tự kiểm tra

- **Mặt trang:** "**Câu hỏi:** nêu kết quả đã dùng." Danh sách:
  1. "$F_A$ khối $A$, $F_v$ khối $v$, $m$ tác vụ: mấy lần truyền khối?"
  2. "Trạng thái gộp nào cho phương sai?"
  3. "$N=10^6$, $n=10^7$, $m=100$, máy giữ $10^5$ thành phần $v$: $\beta$ nhỏ nhất, $I$?"
- **Ghi chú diễn giả (đáp án):** 1. $A$ có $F_A$ khối, $v$ có $F_v$ khối: $F_A+mF_v$, là $I=n+mN$ đếm theo khối (Mệnh đề 01.5, 02.30). 2. $(s,s_2,c)$; Map phát $(a_i,a_i^2,1)$, Combine và Reduce cộng từng thành phần, $\phi=s_2/c-(s/c)^2$ (Mệnh đề 02.21, Định nghĩa 02.23). 3. $\beta=10$, $I=10^7+100\cdot10^5=2\cdot10^7$ (Mệnh đề 02.32). Nguồn: ghi chú, câu hỏi ôn cuối chương 1–3.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 3, 4, 5.
- **Quyết định:** vòng 1 (#68): câu 3 nêu bộ nhớ bằng số thành phần; câu 1 rút. Vòng 2 (#64): câu 1 có đủ dữ kiện $F_A$, $F_v$; câu dẫn rút để bù; câu hỏi của mạch (NT33) chuyển sang trang bài tập cấp 12, lời giải ba câu ở đây vẫn ở ghi chú diễn giả theo NT15.

#### `lec02-s08-06` — Bài tập về nhà

- **Mặt trang:** bảng `Mục | Bài tập` (số mục trùng số mục ghi chú; mỗi bài xếp vào mục cung cấp kiến thức cuối cùng nó cần), rồi dòng liên kết "Ghi chú bài giảng · Bài tập" tới `material-viewer.html?doc=materials/lec-02/lecture-note.md&deck=lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` và `…doc=materials/lec-02/exercises.md…`:

  | Mục | Bài tập |
  |---|---|
  | 2 | 02.1 (trên lớp) |
  | 3 | 02.6, 02.7 (trên lớp), 02.10, 02.11 |
  | 4 | 02.2 (trên lớp) |
  | 5 | 02.3 (trên lớp), 02.13 |
  | 6 | 02.4 (trên lớp) |
  | 7 | 02.5 (trên lớp), 02.8 (trên lớp), 02.9 (trên lớp), 02.12, 02.14 (trên lớp: b, c) |
- **Ghi chú diễn giả:** 02.9 xếp vào mục 7 vì câu (b) nối hai công việc như thuật toán khối vuông; 02.12 chạy lời giải của 02.6 và 02.9. Bài thực hành 02.11–02.14 chạy gói `materials/lec-02/code/`. Nguồn: `exercises.md`.
- **Số đếm:** ≈ 29 (trần 60). **Mục tiêu:** tất cả.
- **Quyết định:** vòng 1 (#69 bác bỏ): giữ nhãn "(trên lớp)". Vòng 2 (#41, #65, C1 mặc định): 02.3 gắn "(trên lớp)", vì phép tính của nó làm ở trang chi phí chia dải. Giữ trung vị ≤ 30: 02.6, 02.7 chung một nhãn "(trên lớp)".

#### `lec02-s08-07` — Tài liệu tham khảo

- **Mặt trang:** danh sách:
  - "Leskovec, Rajaraman, Ullman (2020), *Mining of Massive Datasets*, ấn bản 3, Chương 2, §2.1–2.6; http://www.mmds.org."
  - "Dean, Ghemawat (2004), MapReduce: Simplified Data Processing on Large Clusters, OSDI."
  - "Apache Hadoop 3.4.2: MapReduce Tutorial, Hadoop Streaming; Apache Spark: RDD Programming Guide, MLlib."
  - dòng nối: "Bài 03, PageRank: mô hình và tính toán, lặp phép nhân ma trận–véc-tơ."
- **Ghi chú diễn giả:** trang chiếu Chương 2 của MMDS (tr. 4, 13, 34), CS246 bài 01-intro (trang chiếu 67–68), CLRS Chương 2 dùng cho các mục nêu ở ghi chú. Bộ mã Hadoop và gói thực hành ở trang Bài tập về nhà. Nguồn: ghi chú, Hướng dẫn đọc thêm và tài liệu tham khảo.
- **Số đếm:** ≈ 52 (trần 60). **Mục tiêu:** —.
- **Quyết định:** vòng 1 (#70): bỏ dòng bộ mã. Vòng 2: bỏ "của mạch 4–5" khỏi dòng nối (VP8).

### Mạch 9 — Bài tập trên lớp (`#/9`, 14 trang, 60 phút)

Recitation sau "Tổng kết" (NT-DSFA-10), bốn bài lấy nguyên từ `exercises.md` (MMDS, Chương 2): 02.6 Số nguyên lớn nhất (Exercise 2.3.1(a), tr. 40), 02.7 Phép loại bản trùng kết hợp và giao hoán (Exercise 2.3.6, tr. 41), 02.8 Reducer phủ nhiều ô nhất (Exercise 2.6.2(a), tr. 74), 02.9 Tập giá trị phân biệt và số giá trị phân biệt (Exercise 2.3.1(c), (d), tr. 40). Mỗi bài: trang đề có "Câu hỏi (Bài tập 02.k):", rồi trang lời giải cùng tiêu đề kèm tên câu. Ghi chú diễn giả chỉ gồm gợi ý, lời giải, sai lầm thường gặp lấy từ lời giải của `exercises.md`, nguồn (NT-DSFA-12). Lời giải trên trang trùng kết quả của `exercises.md` (BT-DSFA-11). Thứ tự theo độ khó của tệp bài tập: 02.6 (nhận biết), 02.7, 02.8 (tính toán, chứng minh), 02.9 (vận dụng, dùng 02.7).

#### `lec02-s09-00` — Bài tập trên lớp (trang tiêu đề mạch)

- **Vị trí:** điểm vào phần recitation; `id="mach-9"`.
- **Mặt trang:** "9."; tên "Bài tập trên lớp"; lead (21 âm tiết): "Thiết kế và chứng minh đúng ba thống kê theo khóa, rồi chứng minh bổ đề của cận dưới."; keys: "số lớn nhất · loại bản trùng · giá trị phân biệt · reducer phủ ô".
- **Ghi chú diễn giả:** dùng Mệnh đề 02.13, 02.21, 02.22 của mạch 2–3 và lập luận cận dưới của mạch 7. Nguồn: `exercises.md`.
- **Số đếm:** không tính.

#### `lec02-s09-01` — Bài tập: số nguyên lớn nhất

- **Mặt trang:** "**Câu hỏi (Bài tập 02.6):** tệp $n\ge0$ số nguyên, dãy cặp $X=((1,a_1),\ldots,(n,a_n))$ chia $m$ phần. Thiết kế thuật toán MapReduce trả số lớn nhất, bỏ khóa đầu ra." Danh sách:
  - "(a) Nêu Map, Combine, Reduce."
  - "(b) Với $n\ge1$, chứng minh đúng khi không, khi có Combine."
  - "(c) Đếm cặp gửi tới Reduce, không và có Combine; xử lý tệp rỗng."
- **Ghi chú diễn giả:** gợi ý: một khóa chung $\kappa_0$ như trung bình cộng, rồi kiểm $\max$ theo giả thiết của Mệnh đề 02.21. Nguồn: MMDS Exercise 2.3.1(a), tr. 40; `exercises.md`, Bài tập 02.6.
- **Số đếm:** ≈ 58 (trần 60). **Mục tiêu:** 2, 4.

#### `lec02-s09-02` — Bài tập: số nguyên lớn nhất, câu (a) và (b)

- **Mặt trang:**
  - "**Lời giải:** (a) Map phát $(\kappa_0,a_i)$; Combine, Reduce phát $(\kappa_0,\max L)$."
  - "(b) Không Combine: $L_{\kappa_0}$ là hoán vị của các $a_i$; $\max$ không theo thứ tự."
  - "Có Combine: $\max$ kết hợp, giao hoán, $\phi$ đồng nhất: giữ nguyên kết quả."
- **Ghi chú diễn giả:** kết hợp: $\max(\max(x,y),z)$ và $\max(x,\max(y,z))$ đều là số lớn nhất trong ba số. Chấm: nêu đủ ba giả thiết của Mệnh đề 02.21. Nguồn: `exercises.md`, lời giải 02.6.
- **Số đếm:** ≈ 39 (trần 40). **Mục tiêu:** 2, 4.

#### `lec02-s09-03` — Bài tập: số nguyên lớn nhất, câu (c)

- **Mặt trang:**
  - "**Lời giải:** (c) không Combine $H=n$; có Combine, mỗi phần khác rỗng một cặp: $H=m$."
  - "Tệp rỗng: Reduce không được gọi, báo không có giá trị lớn nhất."
  - "Kiểm tra: $[2,4]$, $[9]$: Reduce phát 9; $H=2$ thay cho 3."
- **Ghi chú diễn giả:** sai lầm thường gặp (theo lời giải): trả 0 cho tệp rỗng, hay khởi tạo phép lấy lớn nhất bằng 0, sai với tệp toàn số âm. $H=m$ dùng Mệnh đề 02.22(a). Nguồn: `exercises.md`, lời giải 02.6.
- **Số đếm:** ≈ 39 (trần 40). **Mục tiêu:** 3, 4.

#### `lec02-s09-04` — Bài tập: phép loại bản trùng kết hợp và giao hoán

- **Mặt trang:** "**Câu hỏi (Bài tập 02.7):** Map phát $(\eta,\eta)$ cho mỗi bộ (tuple) $\eta$; Reduce loại bản trùng (duplicate elimination). Chứng minh Reduce làm Combine được." Dòng "**Ký hiệu:** $\mathcal F$: tập hữu hạn khác rỗng; $\Delta(\mathbf u)$: bộ phân biệt của $\mathbf u$." Danh sách:
  - "(a) $\cup$ đóng, kết hợp, giao hoán trên $\mathcal F$."
  - "(b) $\Delta(\eta_1,\ldots,\eta_\lambda)=\bigoplus(\{\eta_1\},\ldots,\{\eta_\lambda\})$, $\oplus=\cup$; suy ra $\Delta(\mathbf u\cdot\mathbf u')=\Delta(\mathbf u)\cup\Delta(\mathbf u')$."
  - "(c) Đầu ra không đổi."
- **Ghi chú diễn giả:** gợi ý: (a) chứng minh hai tập bằng nhau qua "thuộc tập này khi và chỉ khi thuộc tập kia"; (b) quy nạp theo $\lambda$ rồi dùng Bổ đề 02.7. Nguồn: MMDS Exercise 2.3.6, tr. 41 (khẳng định ở §2.3.5, tr. 36); `exercises.md`, Bài tập 02.7.
- **Số đếm:** ≈ 59 (trần 60). **Mục tiêu:** 2, 4.

#### `lec02-s09-05` — Bài tập: phép loại bản trùng, câu (a)

- **Mặt trang:**
  - "**Lời giải:** đóng: hợp của hai tập hữu hạn khác rỗng là tập hữu hạn khác rỗng."
  - "Kết hợp, với $x$ một bộ:" công thức hiển thị `aligned`: $x\in(T\cup T')\cup T''\Leftrightarrow(x\in T\lor x\in T')\lor x\in T''\Leftrightarrow x\in T\lor(x\in T'\lor x\in T'')\Leftrightarrow x\in T\cup(T'\cup T'')$ (bốn dòng như lời giải).
  - "Giao hoán: $x\in T\cup T'\iff x\in T\lor x\in T'\iff x\in T'\cup T$."
- **Ghi chú diễn giả:** dòng giữa của chuỗi tương đương dùng tính kết hợp của phép "hoặc"; hai tập có cùng phần tử nên bằng nhau. Nguồn: `exercises.md`, lời giải 02.7(a).
- **Số đếm:** ≈ 26 (trần 40). **Mục tiêu:** 2.

#### `lec02-s09-06` — Bài tập: phép loại bản trùng, câu (b)

- **Mặt trang:**
  - "**Lời giải:** quy nạp theo $\lambda$; $\lambda=1$: $\bigoplus(\{\eta_1\})=\{\eta_1\}$."
  - công thức hiển thị `aligned`: $\bigoplus(\{\eta_1\},\ldots,\{\eta_\lambda\})=\bigoplus(\{\eta_1\},\ldots,\{\eta_{\lambda-1}\})\cup\{\eta_\lambda\}=\{\eta_1,\ldots,\eta_{\lambda-1}\}\cup\{\eta_\lambda\}=\{\eta_1,\ldots,\eta_\lambda\}$
  - "Theo (a), Bổ đề 02.7 áp dụng: (a) cho $\Delta(\mathbf u\cdot\mathbf u')=\Delta(\mathbf u)\cup\Delta(\mathbf u')$; (b) cho $\Delta$ không đổi khi hoán vị."
  - "Kiểm tra: $\mathbf u=(2,4,2)$, $\mathbf u'=(4)$:" công thức hiển thị $\Delta(\mathbf u)\cup\Delta(\mathbf u')=\{2,4\}\cup\{4\}=\{2,4\}=\Delta(2,4,2,4)$
- **Ghi chú diễn giả:** đặt $\mathbf s=(\{\eta_1\},\ldots)$, $\mathbf s'$ tương tự, thì $\Delta(\mathbf u\cdot\mathbf u')=\bigoplus(\mathbf s\cdot\mathbf s')=\bigoplus\mathbf s\cup\bigoplus\mathbf s'$. Nghĩa: loại bản trùng từng đoạn rồi loại trên kết quả cho cùng tập. Nguồn: `exercises.md`, lời giải 02.7(b).
- **Số đếm:** ≈ 30 (trần 40). **Mục tiêu:** 2.

#### `lec02-s09-07` — Bài tập: phép loại bản trùng, câu (c)

- **Mặt trang:**
  - "**Lời giải:** (c) Map phát $(\eta,\{\eta\})$; $\bigoplus L=\{\eta\}$ với mọi $L$ của $\eta$."
  - "Reduce phát $(\eta,\phi(\bigoplus L))$, $\phi$ đồng nhất; $\cup$ kết hợp, giao hoán nên Combine giữ đầu ra."
  - "Kiểm tra: khóa 4 nhận $[\{4\},\{4\}]$ từ hai tác vụ, phát $\{4\}$."
- **Ghi chú diễn giả:** miền trạng thái $E=\mathcal F$; làm Combine, Reduce phát một cặp $(\eta,\bigoplus L)$. Combine không thay được Reduce: hai bản của một bộ ở hai tác vụ Map chỉ gặp nhau ở Reduce. Nguồn: `exercises.md`, lời giải 02.7(c).
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 2, 4.

#### `lec02-s09-08` — Bài tập: reducer phủ nhiều ô nhất

- **Mặt trang:** "**Câu hỏi (Bài tập 02.8):** reducer nhận $s$ hàng của $A$, $t$ cột của $B$, $N(s+t)\le q$, tính $st$ ô. Chứng minh $st$ lớn nhất khi $s=t$, và $st\le q^2/(4N^2)$."
- **Ghi chú diễn giả:** gợi ý: viết $st$ theo tổng $\nu=s+t$ và hiệu $s-t$. Nguồn: MMDS Exercise 2.6.2(a), tr. 74; `exercises.md`, Bài tập 02.8.
- **Số đếm:** ≈ 28 (trần 60). **Mục tiêu:** 6.

#### `lec02-s09-09` — Bài tập: reducer phủ nhiều ô nhất, lời giải

- **Mặt trang:**
  - "**Lời giải:** đặt $\nu=s+t$:" công thức hiển thị $st=\dfrac{\nu^2-(s-t)^2}{4}$
  - "$\nu$ cố định: $st$ lớn nhất khi $\lvert s-t\rvert$ nhỏ nhất."
  - "Theo $\nu$: $st\le\nu^2/4$, và $\nu\le q/N$."
  - "Vậy $st\le q^2/(4N^2)$, dấu bằng khi $s$ và $t$ bằng $q/(2N)$."
  - "$N=1000$, $q=2\cdot10^4$: chia đều cho 100 ô; $s=5$, $t=15$ chỉ 75."
- **Ghi chú diễn giả:** chia đều là $s=t=10$. Chuyển một cột thành một hàng khi $s<t-1$ làm $\lvert s-t\rvert$ giảm 2 và $st$ tăng; $\nu$ lẻ thì $\lvert s-t\rvert=1$. Reducer của nhóm hàng–cột nhận $s=t=N/g$ nên đạt dấu bằng. Nguồn: `exercises.md`, lời giải 02.8.
- **Số đếm:** ≈ 40 (trần 40). **Mục tiêu:** 6.

#### `lec02-s09-10` — Bài tập: tập giá trị phân biệt và số giá trị phân biệt

- **Mặt trang:** "**Câu hỏi (Bài tập 02.9):** tệp $n$ số nguyên chia $m$ phần; $D$ là số giá trị phân biệt. Thiết kế thuật toán MapReduce:" Danh sách:
  - "(a) Trả tập các số, mỗi số một lần."
  - "(b) Trả $D$, kèm số cặp đầu ra."
  - "Mỗi câu: Map, Combine, Reduce, tính đúng, tệp rỗng, số cặp gửi đi; bỏ khóa đầu ra."
- **Ghi chú diễn giả:** gợi ý: (a) chính số nguyên làm khóa để bản trùng gặp nhau ở một reducer; khóa đầu ra bị bỏ nên giá trị phải mang số. (b) Đếm các cặp đầu ra của (a). Nguồn: MMDS Exercise 2.3.1(c), (d), tr. 40; `exercises.md`, Bài tập 02.9.
- **Số đếm:** ≈ 58 (trần 60). **Mục tiêu:** 2, 3, 4.
- **Quyết định:** vòng 1 (#72): "số cặp đầu ra" chuyển vào câu (b); đề tách thành danh sách (`LINE20`); không tách trang.

#### `lec02-s09-11` — Bài tập: giá trị phân biệt, câu (a)

- **Mặt trang:**
  - "**Lời giải:** (a) Map phát $(a_i,a_i)$; Combine, Reduce phát $(a,a)$."
  - "Mỗi giá trị một khóa, Reduce gọi một lần."
  - "Combine là loại bản trùng của Bài tập 02.7."
  - "Tệp rỗng: đầu ra rỗng; $H\le n$, đầu ra $D$ cặp."
- **Ghi chú diễn giả:** $H$ có Combine theo Mệnh đề 02.22(a). Nguồn: `exercises.md`, lời giải 02.9(a).
- **Số đếm:** ≈ 38 (trần 40). **Mục tiêu:** 2, 4.

#### `lec02-s09-12` — Bài tập: giá trị phân biệt, câu (b)

- **Mặt trang:**
  - "**Lời giải:** (b) công việc 1 là câu (a)."
  - "Công việc 2: Map đổi $(a,a)$ thành $(\kappa_0,1)$; Combine, Reduce là REDUCE-CỘNG."
  - "Tệp rỗng: $D=0$."
  - bảng số cặp:

    | Công việc | Không Combine | Có Combine | Đầu ra |
    |---|---|---|---|
    | 1 | $n$ | $\le n$ | $D$ |
    | 2 | $D$ | số phần khác rỗng | 1 |
- **Ghi chú diễn giả:** tính đúng: công việc 1 cho $D$ cặp; ở công việc 2, $L_{\kappa_0}$ gồm $D$ số 1, phép cộng kết hợp, giao hoán, nên theo Mệnh đề 02.21 Reduce phát $D$. Cách khác: một công việc với trạng thái là tập, gộp bằng $\cup$, $\phi(T)=\lvert T\rvert$; đúng, nhưng một reducer phải giữ cả $D$ giá trị. Nguồn: `exercises.md`, lời giải 02.9(b).
- **Số đếm:** ≈ 36 (trần 40). **Mục tiêu:** 2, 3, 4.

#### `lec02-s09-13` — Bài tập: giá trị phân biệt, kiểm tra và cách sai

- **Mặt trang:**
  - "**Lời giải:** tệp $2,4,2$, hai phần $[2,4]$ và $[2]$."
  - "Công việc 1: khóa 2 nhận $[2,2]$, khóa 4 nhận $[4]$; công việc 2: $D=2$."
  - "Cộng số phân biệt của hai phần cho $2+1=3$, sai, vì khi $T\cap T'\ne\varnothing$:" công thức hiển thị $\lvert T\cup T'\rvert<\lvert T\rvert+\lvert T'\rvert$
- **Ghi chú diễn giả:** số lượng không phải trạng thái gộp được bằng phép cộng; sai lầm này nêu trong lời giải của `exercises.md`. Nguồn: `exercises.md`, lời giải 02.9, Kiểm tra lại.
- **Số đếm:** ≈ 37 (trần 40). **Mục tiêu:** 2, 4.

## 7. Bản đồ mục tiêu (NT34)

Sáu mục tiêu của `s01-03`, mỗi dòng ≤ 12 âm tiết; mỗi mục tiêu có trang và bài tập. Trang không phục vụ mục tiêu riêng: khung NT11 (`s01-01`, `s01-02`, `s01-04`), `s01-11` (bước 1, 3 bắt buộc của NT-DSFA-14), `s08-07`; `s08-06` (bài tập về nhà) phục vụ cả sáu.

| Mục tiêu | Trang | Bài tập |
|---|---|---|
| 1. Lập vết một công việc MapReduce trên dữ liệu nhỏ. | `s01-08`, `s02-02`–`s02-05`, ▶ `s03-03`, `s03-09`, `s04-04`, `s05-03`, `s06-03`, `s07-03`, `s07-07` | 02.12 (về nhà); trên lớp: câu kiểm tra của 02.6, 02.9 |
| 2. Chứng minh tính đúng của công việc và hàm Combine. | `s02-01`, `s02-07`, `s03-04`, `s04-05`, `s06-04`, `s09-02`, `s09-05`–`s09-07`, `s09-11`–`s09-13` | 02.6, 02.7, 02.9 (trên lớp) |
| 3. Tính chi phí truyền thông, thời gian pha, mức tăng tốc. | `s01-05`, `s01-06`, `s01-07`, `s02-08`–`s02-11`, `s03-05`, `s04-06`, `s05-04`, `s06-05`, `s06-06`, `s07-03`, `s07-08`, `s08-01`–`s08-03`, `s08-05` | 02.1, 02.4 (trên lớp); 02.3, 02.10, 02.11, 02.13 (về nhà) |
| 4. Thiết kế Map, Combine, Reduce với trạng thái gộp. | `s03-01`–`s03-03`, `s03-06`–`s03-09`, `s08-05`, `s09-01`–`s09-04`, `s09-10`–`s09-13` | 02.6, 02.7, 02.9 (trên lớp); 02.12 (về nhà) |
| 5. Thiết kế nhân ma trận–véc-tơ theo hàng và theo dải. | `s01-09`, `s04-01`–`s04-07`, `s05-01`–`s05-04`, `s08-05` | 02.2 (trên lớp); 02.3, 02.13 (về nhà) |
| 6. So sánh ba thuật toán nhân hai ma trận. | `s01-10`, `s06-01`–`s06-06`, `s07-01`–`s07-10`, `s08-02`, `s08-04`, `s09-08`, `s09-09` | 02.4, 02.5, 02.8 (trên lớp); 02.14 (câu b, c trên lớp; câu a về nhà) |

## 8. Câu hỏi của mạch và ví dụ chính (NT33, NT23)

| Mạch | Câu hỏi (mặt trang) | Phương án | Lời giải, trang | Hiểu nhầm làm phương án sai | Ví dụ chính |
|---|---|---|---|---|---|
| 1 | $b_{21}=7$ góp vào ô nào? (`s01-10`) | (A) $(AB)_{21}$ (B) $(AB)_{11}$, $(AB)_{21}$ (C) cả bốn ô | (B), fragment `s01-10` | (A) ghép chỉ số hàng của $b_{21}$ với hàng của tích; (C) mỗi phần tử góp vào mọi ô | dòng $y_4$ (`s01-09`) |
| 2 | REDUCE được gọi mấy lần? (`s02-05`) | (A) 2 (B) 3 (C) 5 | (B), fragment 5 `s02-05` | (A) nhầm với $r=2$; (C) nhầm với 5 cặp | hai văn bản (`s02-05`) |
| 3 | Tác vụ gửi trung bình cục bộ, Reduce lấy trung bình của chúng: ra? (`s03-06`) | (A) 5 (B) 6 (C) 4,25 | (B), đầu `s03-07` | (A) Reduce nào cũng làm Combine được; (C) nhớ nhầm phản ví dụ `s02-01` | hai văn bản có Combine (`s03-03`); `s03-09` là chạy tay thứ hai |
| 4 | Khóa nào gom đủ $y_4$? (`s04-01`) | (A) cột (B) hàng (C) $(i,j)$ | (B), đầu `s04-02` | (A) $v_j$ đi theo cột; (C) khóa phải xác định duy nhất bản ghi | ma trận $4\times4$ (`s04-04`) |
| 5 | $\beta=2$: bốn tác vụ đọc tổng cộng bao nhiêu số ($I$)? (`s05-03`) | (A) 32 (B) 24 (C) 20 | (B), fragment 5 `s05-03` ($I=16+4\cdot2=24$) | (A) tác vụ vẫn đọc cả $v$ như nhân theo hàng; (C) mỗi đoạn $v$ đọc một lần cho cả dải ($16+4$) | hai dải (`s05-03`) |
| 6 | Cấp 2: Map phát mấy cặp? (`s06-01`) | (A) 8 (B) 16 (C) 4 | (B), fragment 1 `s06-03` | (A) một cặp mỗi bản ghi như nhân theo hàng; (C) một cặp mỗi ô | hai ma trận $2\times2$ (`s06-03`) |
| 7 | Cùng $q$, $H$ hai công việc nhỏ hơn khi nào? (`s07-08`) | (A) mọi $q$ (B) $q<8N^2/9$ (C) $q\le2N$ | (B), `s07-09` (đồ thị, tỷ số $>1\iff q<8N^2/9$) | (A) suy rộng từ hai cỡ đã tính; (C) chỉ so với thuật toán một công việc cơ bản | hai công việc trên hai ma trận $2\times2$ (`s07-07`); `s07-03` là chạy tay thứ hai |
| 8 | $N=12$, $g=3$: $H$, $q$; cận ở $q=32$ (`s08-04`, Bài tập 02.14(b)(c)) | một kết quả cụ thể (bảng năm cột) | "**Lời giải:**" trên mặt trang `s08-04`: bảng, mỗi hàng một fragment; hàng cận $\rho\ge288/32=9$, $H\ge2592$; kết luận "theo ô, nhóm đạt cận" | coi cận $Hq\ge4N^4$ là đẳng thức của mọi thuật toán; so $H$ khi $q$ khác nhau | Bài tập 02.14(b)(c) (`s08-04`); ba câu tự kiểm tra ở `s08-05` |

## 9. Số đã tính lại

`materials/lec-02/code/check_practice.py` ngày 2026-12-23: "Mọi phép kiểm của Bài 02 đều đạt." Số mới của vòng 1 kiểm bằng `lec02/chk-tl-1.py` (`Fraction`, 63 phép so, 0 lệch). Số trên mặt trang:

- Kho web: $4\cdot10^{14}$ B; 35 MB/s: ≈ 132 ngày; 1 000 máy: ≈ 3,2 giờ.
- Hai văn bản: $I=5$, $H=5$, $C=10$; có Combine $H=4$; bỏ Combine ở tác vụ 1: $H=5$; REDUCE gọi 3 lần; đọc hai bản sao văn bản 1 cho mèo 4.
- Sáu số 2, 4, 9, 1, 3, 5 trên ba máy: tổng bộ phận 3, 7, 14, tổng 24; bản sao $a_1$ cho 26; $T_3=3\tau$, $T_1=5\tau$.
- $T_P$, $n=16$: pha Map 15, 7, 3, 1, 0; pha Reduce 0, 1, 3, 7, 15; $T_P/\tau$ 15, 8, 6, 8, 15; $S_P$ 1; 1,875; 2,5; 1,875; 1.
- Trung bình 2, 4, 9: $\mu=5$; trung bình cục bộ 6; $\mathrm{tb}(2,\mathrm{tb}(4,9))=4{,}25$; chia khác $(2,1)$, $(13,2)$ ra $(15,3)$; 1, 3, 8 cho $(12,3)$.
- Ma trận $4\times4$: tổng bộ phận $(1,5),(2,2)$; $(1,4),(2,6)$; $(3,2),(4,3)$; $(3,7),(4,8)$; $y=(9,8,9,11)$; cột 4 cho 16; $I=32$ ($m=8$: 48); $H$ có Combine theo hàng, khối, cột: 4, 8, 16; dải $\beta=1,2,4$: $I=32,24,20$, $H$ không Combine 16, có Combine 8, 8, 16; bộ nhớ 4, 2, 1; $\beta=2$ không Combine: $C=40$; $v$ 8 TB: $\beta\ge125$ (64 GB), 250 (32 GB).
- Hai ma trận $2\times2$: $AB$; một công việc 16 cặp, $q=4$, $I=8$, $C=24$; hai công việc $H_1=16$, $H_2=8$, $q=2$.
- $N=4$, $g=2$: $\rho=2$, $q=16$, $H=64$; $g=N$: 128; $q=8$: hai công việc 96; tỷ số 4/3; $C$ cả hai 160.
- $N=1000$: một công việc $2\cdot10^9$, $q=2000$; $q=2\cdot10^4$: $\rho\ge100$, nhóm $2\cdot10^8$, hai công việc $3\cdot10^7$; $8N^2/9\approx8{,}9\cdot10^5$; $C$: $4{,}2\cdot10^7$ so với $2{,}02\cdot10^8$.
- $N=12$: 3456/24; 864/96; $864+432=1296$/32; $\rho\ge288/32=9$, $H\ge2592$; $H\cdot q$: 82944, 82944, 41472, cận $\ge82944$.
- $N=4$, $g=2$, reducer (1, 2): $a_{12}$ tới (1,1), (1,2); $b_{23}$ tới (1,2), (2,2); vào hàng 1–2 của $A$, cột 3–4 của $B$, ra bốn ô; hai công việc $N=g=2$: $b_{21}$ tới (1,2,1), (2,2,1).
- Chạy tay Combine `s03-03`: 5 cặp còn 4; trung bình: $(6,2)\oplus(9,1)=(15,3)$; $\sum_\omega q_\omega^2=4\cdot16^2=1024=4\cdot4^4$.
- Câu tự kiểm tra 3: $\beta=10$, $I=2\cdot10^7$. Bài tập 02.8: 100 ô và 75 ô.
- Vòng 3 (tính lại bằng tay và Python): cộng $n=16$ số, $P=4$: $(4+4-2)\tau=6\tau$; Combine trung bình $\phi=15/3=5$; $N=1000$, $q=2\cdot10^4$: $\rho\ge2N^2/q=100$; $I$ đếm từ $3+2=5$, $H$ có Combine $2+2=4$; $Av$ theo hàng $I=16+4\cdot4=32$, chia dải $16+4\cdot4/2=24$; dải của cột 3: $\lceil3\cdot2/4\rceil=2$; tích mẫu $A_{12}$: $0\cdot3+1\cdot4=4$; cấp 4: $q=16$, $H=4N^4/q=64$ (bằng cận); $q=8$: một công việc $4\cdot256/8=128$, hai công việc $3\sqrt2\cdot64/\sqrt8=96$; $N=4$, $q=8$: $q<8N^2/9=14{,}2$ nên hai công việc nhỏ hơn; cấp 1000: $H=1000\cdot2\cdot10^6=2\cdot10^9$; $g=100$ đạt $\rho=100$; $N=12$: $2N^2=288$, $4N^4=82944$, $\rho\ge288/32=9$, $H\ge9\cdot288=2592$; `s07-10`: $2N^2/q=32/16=2=\rho$; `s06-03` bốn danh sách khớp $A=\begin{bmatrix}1&2\\3&4\end{bmatrix}$, $B=\begin{bmatrix}5&6\\7&8\end{bmatrix}$, ra 19, 22, 43, 50.

## 10. Ngân sách và mật độ

Đo bằng bộ đếm của cổng `lec02/chk-sb-dem.py` (luật `deck_lint.py` trên chữ trong "…" và ô bảng của trường "Mặt trang"; nhãn hình trong «…» không tính; `s01-03`, `s01-04` cộng danh sách). Kiểm thêm bằng `chk-sb-lint.py` (`LINE20`, `INLINEREL`, `CELL6`: 0), `chk-sb-para.py` (`PARA2`: 0), `chk-sb-notecopy.py` (chỉ `s01-03`, ngoại lệ ở mục 11).

- **Trang được đếm:** 77 (64 giảng, 13 recitation).
- **Trung vị:** 30 cả deck; 30 phần giảng; 40 trang ≤ 30; 0 trang vượt trần quy tắc.
- **Trang sát trần:** `s01-03` 59/60, `s01-10` 38/40, `s01-11` 59/60, `s02-06` 40/40, `s02-07` 49/50, `s02-10` 40/40, `s03-04` 50/50, `s03-05` 38/40, `s03-06` 40/40, `s03-09` 38/40, `s04-04` 39/40, `s04-05` 49/50, `s05-02` 40/40, `s05-04` 40/40, `s06-01` 40/40, `s06-02` 40/40, `s06-04` 50/50, `s06-05` 40/40, `s07-03` 40/40, `s07-08` 40/40, `s08-01` 60/60, `s08-02` 60/60, `s08-04` 40/40, `s08-05` 40/40, `s09-01` 58/60, `s09-02` 39/40, `s09-03` 39/40, `s09-04` 59/60, `s09-07` 40/40, `s09-09` 40/40, `s09-10` 58/60, `s09-11` 38/40.
- **Trần 60:** `s01-03`, `s01-04`, `s01-11`, `s07-09` (có hình, đo theo 30), `s08-01`, `s08-02`, `s08-06`, `s08-07`, trang đề recitation `s09-01`, `s09-04`, `s09-08`, `s09-10`. **Trần 50:** `s02-07`, `s03-04`, `s04-05`, `s06-04`, `s07-04`.
- **Thời lượng:** 120 phút giảng, 60 phút recitation (mục 1).

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| `SYLL40` | `s02-07`, `s03-04`, `s04-05`, `s06-04` | trang "Tính đúng: …" trần 50 (NT-DSFA-16 c); `deck_lint` chưa biết trần này |
| `FIG30` | `s07-04` | trang "Ý tưởng chứng minh: …" có hình, trần 50 (NT-DSFA-16 c) |
| `STRUCT` fragment ngoài trang chạy tay | `s01-10`, `s08-03`, `s08-04` | NT-DSFA-16 c cho fragment ở mạch mở đầu và Tổng kết |
| `STRUCT` bìa | `s01-01` | bìa dùng `data-slide-id` của mạch 1 |
| `STRUCT` mạch cuối, số mạch | mạch 9 | recitation sau "Tổng kết" (NT-DSFA-10); tám mạch giảng (NT-DSFA-16 d) |
| `NT23` thêm chạy tay | `s03-09`, `s07-03` | mỗi listing có chạy tay ngay sau (NT-DSFA-14 bước 6); ví dụ chính của mạch là `s03-03`, `s07-07` |
| `NOTES150` | `s02-07`, `s03-04`, `s04-05`, `s06-04`, `s07-04`, trang lời giải recitation | ghi chú tính đúng và lời giải tới khoảng 250 âm tiết (NT22) |
| `NOTECOPY` | `s01-03` | hai mục tiêu trùng câu mục tiêu của ghi chú (NT11, NT34) |
| bước 10 không có trang bài tập cuối mạch | mạch 3 | mặc định C3 của điều phối viên (vòng 2): ghi chú §3 không có bài cuối mục; bài thiết kế Combine là recitation 02.6, 02.7; câu kiểm "Chia $[2]\,\vert\,[4,9]$" ở fragment `s03-09`; thêm trang thì vượt trần 72 |
| cài đặt (bước 7) trước chạy tay (bước 6 ▶) | `s04-03`, `s06-02` | dòng "**Lưu ý:**" cài đặt nằm dưới listing, nên đứng trước trang chạy tay ngay sau listing (NT-DSFA-14 bước 6 đặt chạy tay sát listing); không tách trang |
| bước 10 không có trang riêng | mạch 5 | phép tính của Bài tập 02.3 ($C=40$, cột $H$ không Combine) nằm trên `s05-04`; đề 02.3 ở bảng bài tập về nhà (mục 12) |

| `SYLL40` | `s08-04` | trang bài tập có "**Lời giải:**" trên mặt trang (vòng 3), đo theo trần 40: 40 |
| chi phí trước chạy tay | `s03-08` | dòng "Không Combine: $H=n$; có Combine: $H\le m$" dưới listing trạng thái gộp đứng trước chạy tay `s03-09`; tách trang thì vượt 72 (vòng 3, đề xuất dời ở mục 18) |
| trường hợp trung bình ở ghi chú diễn giả | `s02-10` | lệch tải chỉ nêu cận dưới trên mặt trang; trường hợp trung bình không có trong ghi chú (vòng 3, mục 18) |

Không ngoại lệ `SYLL60`: `s01-04` đo 41 sau khi bỏ "Đọc trước:" và rút tên mạch.

## 12. Chỗ lệch kế hoạch (`outline.md`) và lý do

1. **Số trang** 72 + 14 thay cho 69 + 10 của `outline.md` §4.3: NT-DSFA-16 (a) cho trần 72 + 14.
2. **Số trang từng mạch** (11, 12, 10, 8, 5, 7, 11, 8 so với 10, 13, 10, 8, 6, 8, 9, 5): mạch 5 không có trang bài tập riêng vì `s05-04` đã chứa phép tính của Bài tập 02.3 (vòng 1 #46; bản 1 ghi lý do "trùng phép tính" nhưng không đặt phép tính lên mặt trang); mạch 6 đưa cài đặt vào dòng "Lưu ý:" của listing; mạch 7 có chạy tay nhóm hàng–cột ở trang chi phí (`s07-03`), không thêm trang.
3. **Tên mạch trên deck rút gọn** (quyết định của điều phối viên, vòng 1 #7): tên trang tiêu đề mạch và mục "Nội dung" là cụm danh từ ngắn; ánh xạ sang tên mục `##` của ghi chú ở mục 1. `outline.md` §4.3 dùng tên mục ghi chú.
4. **Ký hiệu bất biến của Combine:** `s03-04` dùng $W_\kappa$ cho dãy giá trị khóa $\kappa$ đang chờ gửi; ghi chú dùng $M_\kappa$ cho cả danh sách ở CHẠY-MAP-CÓ-COMBINE và cho bất biến (đề xuất ở mục 13).
5. **Số hiệu bài tập:** theo ghi chú và `exercises.md` đã công bố (02.1–02.5 cuối mục; 02.6–02.14), không theo số hiệu cũ của `outline.md`.
6. **Recitation** 02.6, 02.7, 02.8, 02.9 (14 trang) thay bộ 10 trang của `outline.md` §11.4; điều phối viên chốt ở vòng 1 (#71).
7. **Mục 3 của ghi chú không có bài tập cuối mục:** bước 10 của mạch 3 do recitation 02.6, 02.7 đảm nhận (bài thiết kế Combine); câu hỏi của mạch `s03-06` và hai chạy tay phục vụ kiểm tra; câu kiểm chia khác ở fragment `s03-09`. Vòng 2 giữ ngoại lệ theo mặc định C3 (lý do ở mục 11).
8. **Hình:** `note-so-sanh-nhan-ma-tran.svg` (`outline.md` §7.3) không có trong `img/lec-02/`; `s07-09` dùng đồ thị mới `h-theo-q-slide.svg`.
9. **Bài tập tổng hợp** là 02.14(b)(c) (NT-DSFA-10), không phải câu ôn cuối chương; câu ôn cuối chương thành `s08-05`.
10. **Thứ tự mạch 6** theo ý tưởng → mã giả → chạy tay → tính đúng → chi phí (vòng 1 #47): định nghĩa $q$, $\rho$ (ghi chú §6.1) đặt sau tính đúng, ở trang chi phí `s06-05`.

## 13. Đề xuất sửa ghi chú (chờ tác giả, NT3)

| Mức | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|
| nhẹ | §3.1, Thuật toán 02.20 và chứng minh Mệnh đề 02.21 | $M_\kappa$ chỉ cả danh sách giá trị của khóa trong một tác vụ (CHẠY-MAP-CÓ-COMBINE) và dãy đang chờ gửi trong bất biến | đổi ký hiệu trong bất biến thành $W_\kappa$ như `s03-04` |
| nhẹ | §3 (Gộp cục bộ) | không có bài tập cuối mục như §2, §4, §6, §7 | thêm một bài cuối §3 (ví dụ Exercise 2.2.1(c) về lệch tải khi có Combine, đang là 02.10(c)), hay ghi trong `NGUYEN-TAC-HOC-PHAN.md` rằng mục cải tiến không bắt buộc bài cuối mục |
| nhẹ | tên mục `##` 1, 3, 5, 7 | dài so với dòng "Nội dung" của deck | không cần sửa ghi chú: deck dùng tên rút gọn, ánh xạ ở mục 1 của storyboard |
| nhẹ | §1.1, Định nghĩa 02.2 | "thời gian thực (wall-clock time)" chỉ dùng ở §2.4 | không cần sửa; deck để ở ghi chú diễn giả |

## 14. Điểm chờ điều phối viên và đề xuất CSS

1. **Hình xếp lớp** `s02-05`, `s03-03`, `s05-03`, `s06-03`: lớp `handrun-stack` sẵn có; kiểm ở 390 px.
2. **Dòng mã giả dài** (`s05-02` dòng 2–3, `s06-02` các dòng "phát", `s07-02` các dòng "phát", `s07-06` các dòng "phát", nay là dòng nối không số theo vòng 2 #56): bản ở mục 6 đã tách "phát …" xuống dòng nối không số (vòng 1 #76); nếu vẫn tràn `ex-grid2` ở 1280 px, đề xuất biến độ rộng cột cho `.lecture-02 .ex-grid2`, không thu cỡ chữ.
3. **Bảng `s07-07`** (năm cột) và `s04-04` (bốn cột): `ex-table`; ở 390 px chấp nhận cuộn ngang như Bài 11.
4. **Hình deck cũ:** điều phối viên quyết định xóa khỏi `img/lec-02/` khi commit deck mới.
5. **Fragment ngoài trang ▶** (mục 11): giữ `STRUCT` là ngoại lệ có lý do.
6. **Đồ thị `s07-09`:** nếu nhãn không đọc được ở 390 px, phương án lùi là bảng năm hàng (vòng 1 #62).

## 15. Phản hồi vòng 1

Nguồn: bảng phân loại đã duyệt `lec02/phan-loai-sb-v1.md`, cổng `lec02/cong-storyboard.md`, chín báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong1.md`. Dòng "bác bỏ" không làm.

| # | Đã làm / lý do |
|---|---|
| 1 | đã làm: mọi trang ≤ trần quy tắc theo bộ đếm cổng; trung vị 30; 44 trang ≤ 30 (mục 10) |
| 2 | đã làm: bảy dòng dẫn `s02-00`…`s08-00` là câu khẳng định, ≤ 25 âm tiết, có số kế thừa (4 cặp thay 5; 8 TB; 2 tỷ cặp) |
| 3 | đã làm: mọi công thức nội dòng hai quan hệ thành công thức hiển thị hay ô bảng; quy tắc ở mục 2; mô phỏng `INLINEREL` 0 |
| 4 | đã làm: nhãn mỗi `<p>`, câu thứ hai xuống dòng, dòng ≤ 20, ô ≤ 6 chữ; mô phỏng `PARA2`, `LINE20`, `CELL6` 0 |
| 5 | đã làm: câu dưới listing `s03-02` viết lại; "Giả thiết:" `s05-02` `<p>` riêng; `NOTECOPY` `s01-03` ở mục 11 |
| 6 | đã làm: mục 11 (`SYLL40`, `FIG30` cho trang trần 50; `NOTECOPY` `s01-03`; `s01-04` không còn `NOTECOPY` vì tên mạch rút gọn) |
| 7 | đã làm theo quyết định của điều phối viên: bỏ "Đọc trước:" (sang ghi chú diễn giả), rút tên mạch, ánh xạ ở mục 1; `s01-04` 41/60; không ngoại lệ `SYLL60` |
| 8 | đã làm: hộp câu hỏi theo câu trung tâm của ghi chú (bỏ "một", "gửi" để ≤ 20 từ); dữ kiện kho web thành bảng hai ô; ba phép tính ở ghi chú diễn giả; ví dụ tính tay là dòng $y_4$ `s01-09`; bác bỏ hình của M1 như phân loại |
| 9 | đã làm: bỏ "(DFS)", rút dòng cụm máy, khẳng định tủ 1 (bố cục hình kiểm ở mục 5), nhãn «đọc một bản» |
| 10 | đã làm: hình `chi-phi-i-h`, định nghĩa rút, chú giải là hai nhãn hình, dòng thay số kho web, "Trực quan." mang ý câu tự kiểm tra 1; vế "$H$ do thiết kế quyết định" ở ghi chú diễn giả (mật độ) |
| 11 | đã làm: giữ "Ký hiệu:", sửa "Mục đích"; bỏ "$n$ bản ghi" khỏi dòng Ký hiệu ($n$ định nghĩa ở `s01-09`) để ≤ 30 |
| 12 | đã làm: `s01-11` "So sánh ba bài toán và ứng dụng", cột theo phân loại; "20 TB" và "gửi khối tới khối kết quả" ở ghi chú diễn giả, ô thành "chỉ mục đảo", "nhân theo khối" (≤ 60) |
| 13 | đã làm |
| 14 | đã làm: hình `ma-tran-nhieu-may`, khẳng định, $y_4$ `aligned`; câu "ma trận thưa…, $n=16$" ở ghi chú diễn giả (đo vượt 30) |
| 15 | đã làm: lời giải hiển thị có ô tô; "(B), $N=2$ ô"; vế "ở $y=Av$ chỉ một" ở ghi chú diễn giả |
| 16 | đã làm: Bổ đề, bảng hai tính chất có tiếng Anh, ô «bản sao: 26», phản ví dụ bằng lời; ý chứng minh ở ghi chú diễn giả |
| 17 | đã làm (mặc định chấp nhận): gộp thành `s02-02` với `y-tuong-mapreduce`, đo 28/30 |
| 18 | đã làm hai sửa của cổng và dòng "người lập trình… công việc (job)"; bác bỏ tham số COMBINE |
| 19 | đã làm ("Diễn giải:" và "Map không cộng trước" hai `<p>`) |
| 20 | đã làm |
| 21 | đã làm: ba điểm nêu hậu quả; không tên tệp; từ điển ở ghi chú diễn giả |
| 22 | đã làm (mặc định): tách `s02-09` (hình thời gian pha) và `s02-10` (bảng thêm hai hàng pha, Trực quan, lệch tải); bộ nhớ ở ghi chú diễn giả; biểu đồ cột chồng không dùng (bảng đủ, mật độ) |
| 23 | đã làm: sửa lỗi hàng 3; "Bất biến"; dòng Kết luận mang Hệ quả 02.14; cột phản ví dụ ở ghi chú diễn giả (đo 76 > 50) |
| 24 | đã làm: dòng nghĩa $I$, $H$, thay số `aligned`, "máy 1 gửi (mèo, 1) hai lần", thêm "Trực quan." (NT31); câu kho web ở ghi chú diễn giả (đo vượt 30) |
| 25 | bác bỏ (không làm) |
| 26 | giữ; "dừng trước Lời giải" ghi ở Quyết định |
| 27 | đã làm: dòng giới hạn "Máy 1 gửi (mèo, 1) hai lần" (số 5 ở dòng dẫn `s03-00`), vế "0, 1 hay nhiều lần", nhãn «6 cặp còn 2», giữ "the" |
| 28 | đã làm |
| 29 | đã làm: cột gộp thành "Map phát hay Reduce gom · Gửi đi hay phát" (≤ 40), fragment 3 tô «chó: [1,1]», fragment 4 dòng $H$ |
| 30 | đã làm (mặc định chấp nhận $W_\kappa$): $\phi$, "gọi mấy lần cũng được", bảng ba bước có hàng mèo; mục 12 điểm 4, mục 13 |
| 31 | đã làm: bảng ba trường hợp (bỏ Combine ở tác vụ 1: 5; tốt nhất $m$; xấu nhất $\lvert Z\rvert$), Trực quan mới |
| 32 | đã làm; ví dụ thành bảng hai ô |
| 33 | đã làm |
| 34 | đã làm: dòng gọi theo ghi chú, dòng chi phí; bác bỏ tham số COMBINE |
| 35 | đã làm: fragment chia khác; dòng kết "Mọi cách chia cho $\mu=5$", lý do ở ghi chú diễn giả (mật độ) |
| 36 | bác bỏ (không làm) |
| 37 | đã làm: hàng "chạy theo", câu hỏi rút; câu tính chất ở ghi chú diễn giả (đo vượt 40) |
| 38 | đã làm |
| 39 | đã làm: lời gọi sáu tham số, chú thích, dòng nối không số, "Lưu ý:"; bác bỏ tham số COMBINE |
| 40 | đã làm: ma trận có vạch khối, bảng theo hàng trên/dưới của khối, *điền hàng vắng*, $y_4$ hiển thị |
| 41 | đã làm (mặc định chấp nhận): `s04-05` "Tính đúng: nhân theo hàng", `s04-06` "Chi phí: nhân theo hàng" có hình ba lưới; `CoordinateMatrix` ở ghi chú diễn giả `s04-03` |
| 42 | đã làm |
| 43 | đã làm: 8 TB và $\beta\ge125$ trong công thức hiển thị, quan sát $A_{11}$, "dải (stripe)" |
| 44 | đã làm |
| 45 | đã làm |
| 46 | đã làm: sửa lỗi Trực quan (đúng điều kiện "phần một cột"); chú giải ba thành phần; cột $H$ không Combine; $C=40$; "Nhắc lại:" cách đếm $H$ có Combine và quy tắc chọn $\beta$ ở ghi chú diễn giả (đo vượt 40); dòng tính đúng dưới listing `s05-02`; lý do không trang bài tập ở mục 11, 12 |
| 47 | đã làm (mặc định): thứ tự mới `s06-01`…`s06-06`; hình nhân bản bỏ (trang vượt 30), `s06-03` mang hình |
| 48 | đã làm |
| 49 | đã làm: định nghĩa $q$, $\rho$, $\lvert\mathcal I\rvert$ dạng "$X$: nghĩa" làm chú giải; bảng cấp 2, cấp 1000; Trực quan; hàng nhân theo hàng ở ghi chú diễn giả (đo vượt 40) |
| 50 | đã làm |
| 51 | đã làm |
| 52 | đã làm |
| 53 | đã làm |
| 54 | đã làm (dòng mở rút còn "cho phép $q=2\cdot10^4$") |
| 55 | đã làm (mặc định): `s07-03` thành trang ▶ có chi phí; ngoại lệ `NT23` ở mục 11 |
| 56 | đã làm |
| 57 | đã làm phần yêu cầu sửa; bác bỏ đổi tiêu đề |
| 58 | đã làm (vẽ phẳng) |
| 59 | đã làm |
| 60 | đã làm |
| 61 | đã làm: công thức $g$, chú giải, Trực quan song song `s07-03`, câu hỏi rút; dòng thay số dùng ví dụ chính ($16+8=24$), dòng $N=4$ sang bảng `s07-09`; giả thiết Map tại chỗ ở ghi chú diễn giả |
| 62 | đã làm: đồ thị log–log thay ba hàng $N=1000$, nhãn "một công việc ($g=N$)"; phương án lùi ở mục 14 |
| 63 | giữ; dòng kiểm tách hiển thị |
| 64 | đã làm phần yêu cầu sửa trong khung NT15; bác bỏ cột mới |
| 65 | đã làm phần yêu cầu sửa trong khung P4, thêm dòng "Ký hiệu:"; bác bỏ bộ cột mới |
| 66 | đã làm: câu nhắc ngắn, bảng tách $I$, $H$, điều kiện $q<8N^2/9$; không hình; câu kho web ở ghi chú diễn giả (đo vượt 40) |
| 67 | đã làm: cột công thức, dòng 288; fragment 4 gộp công thức cận dưới và Kết luận (≤ 40); bác bỏ hình |
| 68 | đã làm; bác bỏ dòng trỏ |
| 69 | bác bỏ (không làm) |
| 70 | đã làm |
| 71 | đã làm (mục 0, mục 12) |
| 72 | đã làm: "số cặp đầu ra" vào câu (b), đề tách danh sách, bỏ "dãy cặp $X$" (`LINE20`); "Tệp rỗng: $D=0$" dòng riêng; không tách trang |
| 73 | đã làm: dòng kiểm sang `s09-06` với $\mathbf u=(2,4,2)$, $\mathbf u'=(4)$; `s09-07` kiểm bằng khóa 4; `s09-13` thêm $T\cap T'\ne\varnothing$ |
| 74 | đã làm (mục 7) |
| 75 | đã làm |
| 76 | đã làm (mục 2, 14) |

## 16. Phản hồi vòng 2

Theo bảng phân loại `phan-loai-sb-v2.md` của điều phối viên (66 dòng: 39 chấp nhận, 24 yêu cầu sửa, 3 bác bỏ; ba câu C1–C3 theo mặc định). Mỗi trang đổi chữ được đo lại bằng `lec02/chk-sb-dem.py`; chữ thêm có phần bù ghi ở trường "Quyết định" của trang. Thứ tự làm: mạch 8, chạy tay `s03-03`, mạch 2, rồi các mạch còn lại.

| # | Trang | Đã làm | Ghi chú, phần bù |
|---|---|---|---|
| 1 | `s01-01` | luận điểm "Tính đúng tổng theo khóa trên nhiều máy, chuyển ít dữ liệu qua mạng nhất." (15 âm tiết) | bản M1 |
| 2 | `s01-05` | không làm | bác bỏ |
| 3 | `s01-05` | bảng ba hàng một máy / 1 000 máy, 400 TB / 400 GB, 132 ngày / 3,2 giờ | đại lượng có đơn vị viết bằng công thức |
| 4 | `s01-07` | nhãn hình «đợt 1: Map», «đợt 2: Reduce», «đĩa vào bộ nhớ», «mọi cách: 400 TB», «tùy thiết kế», «đếm ở tác vụ sau» | nhãn không tính số đếm |
| 5 | `s01-02`, `s01-07` | dòng Ký hiệu có "tác vụ (task)", "mỗi tác vụ một máy"; bỏ "(task)" ở `s01-07`; mục 3 sửa | hai dòng "Nhắc lại:" gộp một nhãn |
| 6 | `s01-06` | nhãn «máy hỏng», «mất cả tủ», «vẫn đọc được», «đọc thêm: đếm trùng» | — |
| 7 | `s01-09` | nhãn «cần $v_1, v_2$», «cần $v_3, v_4$»; khẳng định "máy nào cũng cần một phần $v$" | — |
| 8 | `s01-10` | fragment lời giải thêm "$b_{21}$ phải gửi tới hai nơi tính hai ô."; tô ô 7 cùng 19, 43 | — |
| 9 | `s01-11` | khôi phục `\approx`; bảng Bài toán · Số hạng ở · Góp vào · Giới hạn · Hệ thống; "$A$ vượt bộ nhớ"; Zeitgeist | sửa trước tiên |
| 10 | `s02-01` | Bổ đề "Mỗi số góp một lần thì mọi cách gộp cùng kết quả."; phản ví dụ $\mathrm{tb}$ trên dãy 2, 4, 9 ở công thức hiển thị; dải chứng minh trên hình | bảng hai tính chất thành công thức có chú giải |
| 11 | `s02-02` | nhãn «$L_\kappa$: [1, 1]»; nhãn 7 âm tiết tách bốn nhãn; tác vụ 0 hai hộp reducer | — |
| 12 | `s02-03` | Đầu vào nhắc $m$, $r$ | MAP, REDUCE rời dòng Đầu vào; "Người viết" |
| 13 | `s02-04`, `s02-09`, `s02-10` | "Reduce cộng $L_w$ theo thứ tự bất kỳ, nhờ Bổ đề"; pha Map ở `s02-09`, `s02-10` là phần cộng tại máy; hàng "Map không cộng" | — |
| 14 | `s02-04` | hai trường hợp biên | thành chú thích ▷ trong listing |
| 15 | `s02-05` | nhãn «khớp bài toán 1» | VP8 |
| 16 | `s02-06` | hậu quả của tập; $h$ là tham số, CRC-32 lấy dư $r$ | đo 40 |
| 17 | `s02-07` | bảng bốn hàng có *cộng $L_w$*; "$L_w$ đủ $c(w)$ số 1"; Kết luận "mỗi từ đúng một cặp $(w,c(w))$" | đo 50 |
| 18 | `s02-08` | `aligned` $I=3+2=5$, $H=5$, $C=10$; "Reduce cộng $5-3=2$ lần." | — |
| 19 | `s03-00` | câu dẫn "Combine gộp trước ở tác vụ Map: 4 cặp thay 5; trung bình theo khóa cũng là tổng theo khóa." | không lộ đáp án `s03-06` |
| 20 | `s03-01` | "Tác vụ Map 1 gửi (mèo, 1) hai lần."; mô tả hình đủ thành phần | — |
| 21 | `s03-02` | dòng "Mã giả gọi COMBINE một lần mỗi khóa; hệ thống thật gọi 0 hay nhiều lần." | dòng "Bước chạy Map …" thành chú thích ▷ |
| 22 | `s03-03` | chạy tay thành hình xếp lớp bốn lớp `combine-run-1…4`; mặt trang giữ dòng $H$; lớp mang tên thủ tục | đo 16 |
| 23 | `s03-04` | giả thiết 2 "thay một phần $L$; gọi tùy ý"; $W_\kappa$ "ở mọi tác vụ"; hàng mèo, chó | đo 50 |
| 24 | `s03-05` | bảng bốn hàng có nhãn trường hợp, cột "Cộng thêm ở Map" | đo 35 |
| 25 | `s03-06` | câu hỏi nói rõ Reduce lấy trung bình; giữ (C) 4,25 | — |
| 26 | `s03-07` | dòng thay số $(2,1)\oplus(4,1)=(6,2)$; Trực quan về giả thiết Combine; thẻ rộng theo $c$ | — |
| 27 | `s03-08` | ý "Combine có thể không chạy" và trường hợp biên | thành hai chú thích ▷ trong listing |
| 28 | `s03-09` | cột Bước theo tên thủ tục; "nhận 2 cặp"; fragment 6–8 chia khác | tác vụ ghi bằng $p$ |
| 29 | `s04-00` | không làm | bác bỏ |
| 30 | `s04-01` | hàng "khóa"; "Mỗi bản ghi góp vào đúng một $y_i$." | tiêu đề cột $c(w)$, $y_i$ |
| 31 | `s04-02` | $v_j$ trên cột, bốn tích «tổng 16»; dòng "Map đọc cả $v$" | đo 30 |
| 32 | `s04-03` | Đầu vào "$X$: cặp …"; trường hợp biên; Lưu ý bảng $j\mapsto v_j$ | trường hợp biên thành chú thích ▷ dòng 2 |
| 33 | `s04-04` | ô bảng ghi cặp có khóa; "đủ bốn khóa"; "$H$ (cặp gửi đi): $16\to8$" | đo 39 |
| 34 | `s04-05` | bất biến "từ sau Map"; hàng Phân phối; bỏ "Kiểm tra $y_4$:" | đo 49 |
| 35 | `s04-06` | nhãn «tốt nhất», «ví dụ», «xấu nhất», số hàng chạm tới, «cùng $I=32$», «nửa là bản sao $v$» | — |
| 36 | `s04-07` | "không phải $N_2$"; không thêm ví dụ $2\times3$ | phần bác của dòng |
| 37 | `s05-01` | thứ tự quan sát → lý do → chia dải → $\beta\ge125$; hộp «bộ nhớ 64 GB» | — |
| 38 | `s05-02` | listing ghi đủ lời gọi; tính đúng có lý do; giả thiết có chủ ngữ | đo 40 |
| 39 | `s05-03` | số trên bốn lớp; câu hỏi "mỗi tác vụ giữ mấy số của $v$?" | — |
| 40 | `s05-04` | cột cách chia; hàng $\beta=1$; Trực quan "mỗi hàng cắt $\beta$ dải" | — |
| 41 | `s05-04`, `s08-06` | giữ $C=2n+mN/\beta=40$; `s08-06` ghi 02.3 "(trên lớp)" | mặc định C1 |
| 42 | `s06-00` | "…mỗi phần tử góp vào $N$ ô." | sửa lỗi nội dung |
| 43 | `s06-01` | `aligned` bốn dòng tô $a_{12}$, $b_{21}$; câu khóa; bỏ "Nhắc lại:", "8 bản ghi" | — |
| 44 | `s06-02` | hai chú thích ▷; Lưu ý dùng "vì" | — |
| 45 | `s06-03` | danh sách xáo trộn ở lớp 2; nhãn $a'$, $b'$; số dòng listing; fragment 5 | — |
| 46 | `s06-04` | bất biến; Map giữ; Reduce ghép theo $j$; dòng thời gian | đo 50 |
| 47 | `s06-05` | $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$ trong công thức; ô $H$ ghi phép nhân; Trực quan "mỗi giá trị gửi đi dùng cho 1 phép nhân" | không có chữ Việt trong `\text{}` |
| 48 | `s06-06` | lời giải thêm "phần lớn là $H$" | — |
| 49 | `s07-03` | $b_{21}\to b_{23}$; hàng REDUCE-KHỐI vào hàng 1–2 của $A$, cột 3–4 của $B$, ra bốn ô; công thức $\rho=g=2$, $g=2N^2/q$, $H=\rho\cdot2N^2=64$ | "16 giá trị" ở công thức $q$, ghi chú diễn giả; đo 40 |
| 50 | `s07-01`, `s07-02` | reducer theo nhóm hàng, nhóm cột; hình phẳng; "$g=N$ là nhân theo ô" | thành chú thích ▷ dưới chữ ký |
| 51 | `s07-04` | bước 2 tách; $\sum q_\omega=2N^2\rho$; "($s=t$: Bài tập 02.8)"; dòng $N=1000$; nhãn hình | đo 47 |
| 52 | `s07-05` | dòng mở về tổng bộ phận; $x_{1\hat21}$; hình hai mũi tên | đo 26 |
| 53 | `s07-07` | "mỗi khối một phần tử"; $b_{21}$ ở fragment 1; cột "reducer $(i,1,k)$"; fragment 4 | đo 33 |
| 54 | `s07-08` | $q$ có ngoặc dưới $A$, $B$; chú giải $H$; Trực quan "Khối vuông: mỗi giá trị dùng cho $N/g=\sqrt{q/2}$ phép nhân."; bỏ dòng $16+8=24$ | chú giải $H$ bản ngắn và vế "$q$ gấp 4, gửi một nửa" ở ghi chú diễn giả (đủ chữ thì vượt 40) |
| 55 | `s07-09` | "**Giả thiết:** so $H$; $I$ của công việc 2 không tính."; nhãn «ngoài tầm một việc» | lời giải rút gọn |
| 56 | `s07-06`, `s07-10` | dòng "phát" không số; "khóa thêm $\gamma(j)$" (chú thích ▷); $N^2(g-1)$ phép cộng; câu hỏi "(Bài tập 02.5): bước cuối của cận dưới"; 1024 | — |
| 57 | `s07-03` | Trực quan "Mỗi giá trị gửi đi dùng cho $N/g=q/(2N)$ phép nhân; $q$ gấp đôi, $H$ còn nửa." | — |
| 58 | `s07-05`, `s07-09` | không làm | bác bỏ |
| 59 | `s08-03` | hình `khoa-ba-bai-toan-slide.svg` ba ô theo ba fragment; câu hỏi thay câu nhắc; hàng 1 có Combine; hàng 3 "$\ge4N^4/q$, mọi một công việc" | đo 30 (trần có hình) |
| 60 | `s08-00` | câu dẫn giữ "khóa" | — |
| 61 | `s08-04` | hàng "theo ô, $g=N$"; cột $H\cdot q$; $q$ cạnh công thức; cận viết $Hq\ge4N^4$ (không "="); Kết luận "cùng $q=32$, hai công việc gửi một nửa" | bỏ dòng "Lời giải:" |
| 62 | `s08-01` | ô Combine $(6,2)\oplus(9,1)=(15,3)$; "gọi mấy lần cũng đúng"; "cộng $n$ số"; "reducer giữ hàng $i$, cột $k$" | đo 60 |
| 63 | `s08-02` | khóa trong ô Thuật toán; hàng "có Combine"; $q=2N^2/g$, $2N^2/g^2$; dòng chú giải | mặc định C2: giữ bốn cột P4 |
| 64 | `s08-05` | câu 1 có $F_A$, $F_v$; câu hỏi của mạch là câu `s08-04` (mục 8) | — |
| 65 | `s08-06` | 02.3 "(trên lớp)" | gộp #41 |
| 66 | mục 0, 3, 11 | ngoại lệ mạch 3 và "cài đặt trước chạy tay"; $\phi$ ở `s03-04`; "mức tăng tốc" ở `s02-09`; "tác vụ" ở `s01-02` | — |
| C1 | `s05-04`, `s08-06` | 02.3 trên lớp | mặc định |
| C2 | `s08-02` | giữ bốn cột P4, khóa trong ô Thuật toán | mặc định |
| C3 | mạch 3 | giữ ngoại lệ không bài tập cuối mạch, lý do ở mục 11 | mặc định |

Lỗi điều phối viên nêu thêm, đã sửa: cận "mọi thuật toán một công việc có $Hq\ge4N^4$" (`s08-03`, `s08-04`, ghi chú diễn giả); $b_{21}\to b_{23}$ (`s07-03`); `\approx` (`s01-11`); câu dẫn `s06-00`. Sổ trang giữ 72 + 14.

## 17. Phản hồi vòng 3

Vòng 3 là vòng rà cuối (toàn bài 8,5–9; mạch 1–7: 8–9; mạch 8: 6–7,5). Lượt sửa này chỉ đổi nội dung, số, nhãn và câu khẳng định: không thêm trang, không đổi thứ tự, 72 + 14 trang; mọi trang ≤ trần theo `chk-sb-dem.py`, trung vị phần giảng 30. Để giữ trung vị, mười một trang 31–34 chữ được rút vài chữ (ghi ở "Quyết định" từng trang). Đề xuất cấu trúc ở mục 18.

| Báo cáo | Đã làm | Không làm, lý do |
|---|---|---|
| toàn bài | bảng mạch (câu hỏi mạch 5, mạch 8), liên kết 2 → 3, 5 → 6, 7 → 8; mục 4.2 (chú giải $T_P$, thay số $(2,1)\oplus(4,1)$, Trực quan $I=n+mN/\beta$ và $H=\rho\lvert\mathcal I\rvert$); mục 5 đồng bộ 21 hình với mục 6; Bổ đề `s02-01` và phản ví dụ trung bình; hình ba dải `s02-09`; nhãn Map/Reduce và lệch tải `s02-10`; dòng Reduce `s02-08`; dòng dẫn `s03-00` | đổi "the" ở `s03-01` (mục 18); dòng dẫn dạng câu hỏi (bác vòng 2 #29) |
| mạch 1 | «khi hỏng» / «khi đọc» `s01-06`; nhãn «ít nhất cả kho», «mạng», $m$, $r$ `s01-07`; màu $H$ `s01-08`; «máy 1»…«máy 4», «16 bản ghi» `s01-09`; dòng tổng quát `s01-10`; cột và MLlib `s01-11` | "cùng lúc" `s01-05` và "chạy trên một máy" `s01-02` (trang lên 32, trung vị vượt 30; ý ở ghi chú diễn giả); ba nghĩa của "khối" (mục 18) |
| mạch 2 | dải chứng minh `s02-01`; mô tả đủ hình `s02-02`; "dãy cặp" `s02-03`; "khóa là từ $w$" `s02-04`; nhãn và chỗ dừng hỏi `s02-05`; hàng một văn bản `s02-07`; câu hỏi `s02-11` | hình chi phí riêng cho `s02-08` (thêm hình, mục 18) |
| mạch 3 | COMBINE là REDUCE-CỘNG, "0, 1 hay nhiều lần" `s03-02`; lớp $M_\kappa$, «4 cặp gửi» `s03-03`; giả thiết và bảng bất biến `s03-04`; chú giải `s03-05`; "chung khóa $\kappa_0$" `s03-06`; trạng thái gộp `s03-07`; chú thích listing `s03-08`; fragment `s03-09` | dời dòng chi phí `s03-08` sau chạy tay (đổi thứ tự, mục 18) |
| mạch 4 | dòng dẫn `s04-00`; hàng "số hạng cần" `s04-01`; phần tử trên hình `s04-02`; hàng vắng, lưu ý bảng `s04-03`; viền $L_4$, $y_4$ `s04-04`; tên Combine/Reduce `s04-05`; nhãn `s04-06` | ví dụ $2\times3$ `s04-07` (bác vòng 1 #36); trường hợp trung bình 11,6 (không có trong ghi chú, mục 18) |
| mạch 5 | hình ba phần `s05-01`; listing `s05-02` (dòng 4 viền); câu hỏi $I$, nhãn lớp, hiểu nhầm mới `s05-03`; bảng năm cột, $C=40$ `s05-04` | câu tính đúng mới `s05-02` (vượt 40; ở ghi chú diễn giả); ký hiệu $G[z]$ (dòng > 40 ký tự, mục 18) |
| mạch 6 | $A$, $B$ có ô đóng khung `s06-01`; chỗ gặp nhau ở Reduce `s06-02`; đủ bốn danh sách, lưới $j$, «= AB» `s06-03`; "tốt nhất bằng xấu nhất" `s06-04`; bỏ $\rho=\lvert Z\rvert/\lvert\mathcal I\rvert$, "vào bộ nhớ", "qua mạng", $2\cdot10^9$ `s06-05`; "$H$ gấp $N$ lần $I$" `s06-06` | — |
| mạch 7 | Đ1 ngân sách reducer, `aligned` ba dòng, hình số $q_\omega=16$, $g=100$ `s07-04`; Đ2 "theo ô" `s07-00`, `s07-01`; Đ3 đánh số REDUCE-KHỐI, "số nhóm $g$", hình đánh dấu $a_{12}$, $b_{23}$; Đ4 công thức $(AB)_{13}$ `s07-03`; Đ5 hình khối vuông, thừa số $2N^2\cdot g$, "thêm (2)"; Đ6 câu hỏi nêu $H$, fragment 4 `s07-07`; Đ7 vế $>1\iff q<8N^2/9$, miền $q\ge2N$ `s07-09`; Đ8 chú thích REDUCE-CỘNG, dòng kiểm `s07-10`, ghi chú diễn giả `s07-03` | — |
| mạch 8 | dòng dẫn `s08-00`; bảng `s08-01` theo thứ tự tính đúng, cộng $n$ số, Combine, $\rho$ có số; bảng `s08-02` có số cụ thể mỗi ô; hình và bảng `s08-03` ($I$, $H$, cách; bỏ «kho web»); `s08-04` có "**Lời giải:**" trên mặt trang, hàng cận có số | liên kết lời giải câu tự kiểm tra `s08-06` (bác vòng 1 #68); câu tự kiểm tra thêm $N=100$, $q=200$ (thêm câu, mục 18) |

## 18. Đề xuất vòng 3 chưa làm (chờ tác giả)

Các đề xuất dưới đây thêm, bỏ, gộp hay dời trang, thêm hình, hay đổi trần; lượt sửa cuối không làm.

| Trang | Đề xuất | Lý do chưa làm |
|---|---|---|
| `s02-08` | hình chi phí riêng (`chi-phi-dem-tu-slide.svg`): $I$, $H$ của hai văn bản trên cùng sơ đồ | thêm hình mới; trang có hình thì trần 30, phải rút chữ |
| `s03-01` | đổi ví dụ the/a sang mèo của hai văn bản | đổi ví dụ giữa mạch; nguồn của the/a ở ghi chú diễn giả |
| `s03-08` | dời dòng chi phí xuống sau chạy tay `s03-09` | đổi thứ tự (NT-DSFA-14 bước 8 sau bước 6) |
| `s04-06` | thêm trường hợp trung bình $H\approx11{,}6$ | số không có trong ghi chú (NT3); cần tác giả thêm vào ghi chú trước |
| `s01-05`, `s01-02` | dòng riêng "cùng lúc"; "mỗi tác vụ chạy trên một máy" | trung vị phần giảng lên 31 |
| `s05-02` | viết $G[z]$ thay $G_z$; câu tính đúng mới trên mặt trang | dòng listing > 40 ký tự; trang ở trần 40 |
| mạch 1–8 | chữ "khối" mang ba nghĩa (khối lưu trữ, khối ma trận, khối của tích): đổi tên một nghĩa | đổi thuật ngữ của ghi chú (NT3) |
| `s08-05` | câu tự kiểm tra thêm $N=100$, $q=200$ | thêm câu hỏi; trang ở trần 40 |
| `s08-01`, `s08-02` | tách bảng so sánh thành hai trang hay nâng trần | thêm trang (vượt 72) hay đổi trần |

## 19. Nhật ký

| Ngày | Vai | Việc |
|---|---|---|
| 2026-12-23 | tác tử viết storyboard (Opus 5.5, `high`) | viết lại toàn bộ storyboard Bài 02 theo NT-DSFA-14, NT-DSFA-16, NT1–NT34; tính lại số bằng `check_practice.py` và Python |
| 2026-12-23 | tác tử viết storyboard (Opus 5.5, `high`) | sửa theo bảng phân loại vòng 1 (76 dòng; bác bỏ 25, 36, 69 và phần bác bỏ của 18, 34, 39, 57, 64, 65, 67, 68); quyết định của điều phối viên ở #7; đo bằng bộ đếm của cổng: trung vị 30, 0 trang vượt trần; chưa vẽ hình, chưa sửa deck |
| 2026-12-23 | tác tử viết storyboard (Opus 5.5, `high`) | sửa theo bảng phân loại vòng 2 (66 dòng; bác bỏ 2, 29, 58; C1–C3 theo mặc định); sửa cận $Hq\ge4N^4$, $b_{23}$, `\approx`, `s06-00`; hai hình mới (`khoa-ba-bai-toan`, `combine-run-1…4`); đo lại: trung vị 30, 0 trang vượt trần; 72 + 14 |
| 2026-12-23 | tác tử viết storyboard (Opus 5.5, `high`) | lượt sửa cuối theo chín báo cáo vòng 3: chỉ nội dung, số, nhãn, câu khẳng định; ưu tiên mạch 8 (bảng có số, lời giải trên mặt trang `s08-04`); mục 1, 4, 5 đồng bộ; mục 17 "Phản hồi vòng 3", mục 18 "Đề xuất vòng 3 chưa làm"; đo lại: trung vị 30 phần giảng, 0 trang vượt trần; 72 + 14 |
