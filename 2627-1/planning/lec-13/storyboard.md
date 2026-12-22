# Storyboard Bài 13 — Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối (dựng mới theo NT-DSFA-14)

Tệp này thay toàn bộ storyboard của Bài 13 cũ (chỉ mục truyền thống và băm tĩnh), đã hết hiệu lực từ 2026-12-19; bản cũ còn trong lịch sử git. Deck dựng mới, không có bản v cũ để giữ mặt trang.

- **Deck:** `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` (chưa có).
- **Nguồn nội dung (P1):** `materials/lec-13/lecture-note.md` (bản công bố e1f7819, 19 671 từ không kể mã); `materials/lec-13/exercises.md` (Bài tập 13.6–13.15; bản v3 đang sửa, mạch recitation viết theo bản đọc lại ngay trước khi viết); gói thực hành `materials/lec-13/code/` (`chi_phi.py`, `dem_khoi.py`, `sap_xep_ngoai.py`, `ket_noi.py`, `check_practice.py`). Sách: Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019), viết tắt DSC; Knuth (1998) cho độ dài đoạn $2M$. Khi ghi chú khác sách hay khác `outline.md`, dùng số của ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md`: NT-DSFA-14 (trình tự mười bước, listing, chạy tay bằng fragment), NT-DSFA-15 (72 + 14 trang; P5, khung NT11 mặc định), NT-DSFA-7, -8, -10, -12, VP-DSFA-1, -4, -9, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-13/outline.md` §3, §5, §7, §10, §12–§15 và các quyết định của người dùng, điều phối viên trong `review-log.md` mục "Bài 13 mới" (D1–D15, K1–K11). Chỗ storyboard lệch kế hoạch ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại bằng gói mã (mục 9).

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14:** 1 Mở đầu (khung NT11 cộng bài toán, ví dụ, ứng dụng của hai bài toán sắp xếp và kết nối; vòng lặp lồng là cách làm thô của bài toán kết nối); 2 Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ; 3 Khối đệm cho mỗi đoạn và chọn thay thế; 4 Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối; 5 Kết nối dùng chỉ mục, trộn, băm và băm lai; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–4 trùng tên mục `##` 2–4 của ghi chú; tên mạch 5 là dạng ngắn của tên mục `##` 5 ("Kết nối dùng chỉ mục, kết nối trộn, kết nối băm và kết nối băm lai"), theo `outline.md` R10 (mục 12).
2. **Số trang (v6b): 72 + 14, đúng trần NT-DSFA-15.** Mạch 1: 11; mạch 2: 13; mạch 3: 11; mạch 4: 12; mạch 5: 18; mạch 6: 7; recitation 14. v6 dời Bài tập 13.6 về cuối mạch 3 (`s03-10`) và đặt lưu đồ chọn thuật toán kết nối vào chỗ cũ của nó ở mạch 6 (`s06-04`); v6b gộp "Bài tập về nhà" vào "Tài liệu tham khảo" (`s06-06`; mục 12.24). Phân bổ v5: mạch 1: 11; mạch 2: 13; mạch 3: 10; mạch 4: 12; mạch 5: 18; mạch 6: 8; recitation 14. So với khung `outline.md` §14 (12, 13, 9, 12, 19, 7): mạch 1 gộp hai bảng ứng dụng thành một (như Bài 12), mạch 3 thêm trang lời giải tách khỏi câu hỏi $b_b$, mạch 5 bớt một trang của cụm băm (tràn bảng băm thành một dòng), mạch 6 thêm bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí` của P4 (mục 12). Điều phối viên chấp nhận phân bổ này ngày 2026-12-22 (mục 14, điểm 2; lý do ở mục 12.1).
3. **Bài toán, thuật toán chính, cải tiến:**
   - bài toán sắp xếp ngoài: thuật toán chính sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN, TRỘN-NHIỀU-ĐƯỜNG), vòng đầy đủ; cải tiến: khối đệm $b_b$ (ĐỌC-LÔ) và chọn thay thế (CHỌN-THAY-THẾ), vòng ngắn (ý tưởng, mã giả, chạy tay, chi phí hay tính chất);
   - bài toán kết nối: cách làm thô VÒNG-LẶP-LỒNG ở mạch 1; thuật toán chính kết nối vòng lặp lồng theo khối (KẾT-NỐI-THEO-KHỐI, NẠP-NHÓM, GHÉP-KHỐI), vòng đầy đủ; bốn cải tiến theo thứ tự của người dùng: dùng chỉ mục → trộn → băm → băm lai, mỗi cái một vòng ngắn.
4. **Listing (NT-DSFA-14 bước 6):** mỗi thủ tục của ghi chú có một listing trên deck, tên viết hoa trùng tên trong khối thuật toán của ghi chú và trùng tên hàm Python của gói (`sap_xep_ngoai`, `tao_doan`, `mot_luot_tron`, `tron_nhieu_duong`, `doc_lo`, `chon_thay_the`, `ket_noi_theo_khoi`, `nap_nhom`, `ghep_khoi`, `ket_noi_dung_chi_muc`, `ket_noi_tron`, `lay_nhom`, `phan_hoach`, `dung`, `do`, `ket_noi_bam`, `phan_hoach_lai`, `ket_noi_bam_lai`). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ 24 px, không thu nhỏ; mật độ theo quy tắc tạm "Mật độ trang listing" (mục 2). Chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên.
5. **Ví dụ chạy tay (▶):** 8 trang (`s02-05`, `s02-07`, `s03-06`, `s03-07`, `s04-05`, `s05-03`, `s05-07`, `s05-12`; recitation không có trang ▶), mỗi trang ngay sau listing của nó; dữ liệu chỉ lấy từ ghi chú (mười hai bản ghi chữ–số của DSC Hình 15.4; hai quan hệ nhỏ $r$, $s$ của DSC Hình 15.8). Đây là các trang duy nhất có `fragment` và mang `data-handrun="true"`.
6. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" (`s02-08` cho sắp xếp–trộn, `s04-06` cho kết nối theo khối), lấy từ §2.3, §4.3 của ghi chú và mã gói; không mã Python trên mặt trang. Bốn cải tiến của mạch 5 và hai cải tiến của mạch 3 đi vòng ngắn, không có trang cài đặt.
7. **Ứng dụng (bước 3):** một bảng `s01-11` cho cả hai bài toán, mỗi hàng một hệ thống thật có nguồn ở ghi chú diễn giả (DSC §15.1–15.2, §15.4; PostgreSQL 19; MySQL 8.0; bộ thực thi truy vấn, ghi chú §1.3; Spark SQL 4.3.0 và MapReduce chỉ ở ghi chú diễn giả từ v5). Không số hiệu năng ngoài nguồn.
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-07` (lời giải `s01-08`); mạch 2 `s02-05` ▶ (một bước chạy tay); mạch 3 `s03-03` (lời giải `s03-04`); mạch 4 `s04-09` (lời giải `s04-10`); mạch 5 `s05-12` ▶ (một bước chạy tay); mạch 6 `s06-05` (NT15); recitation mỗi bài một "Câu hỏi (Bài tập 13.k):".
9. **Bài tập cuối mạch (bước 10):** 13.2 (`s02-12`), 13.4 (`s04-11`) chỉ đề; 13.5 câu (a) ở cuối `s05-17` với đủ dữ kiện ($M=45$, $b_b=1$, $s_0$ 40 khối, bốn phân hoạch khác 15 khối; v4, v5), lời giải ở ghi chú diễn giả; 13.3 chỉ ở bảng "Bài tập về nhà" (v3); 13.6 ở cuối mạch 3 (`s03-10`, v6; trước v6 ở Tổng kết `s06-04`) có "Lời giải:" trên mặt trang; recitation 13.7, 13.8, 13.9. Bài tập 13.1 (PE 15.3 phần vòng lặp lồng) chỉ ở bảng "Bài tập về nhà".
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả trong tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3); giữ tiếng Anh cho B+-Tree, heap ("cấu trúc heap", VP-DSFA-9), I/O, SQL, tên hệ thống và tên tham số (`work_mem`, `join_buffer_size`).
11. **Hình của Bài 13 cũ** (`bplus-*`, `static-hash*`, `bitmap-query*`, `btree-compare*`, `index-cost*` trong `img/lec-13/`) sẽ bị xóa trong commit deck (điều phối viên 2026-12-22, mục 14, điểm 4).
12. **Mật độ (v6, đo bằng `deck_lint.py` trên deck):** trung vị 30 của 80 trang được đếm (trần deck 30), 39 trang trên 30, mọi trang ≤ trần; 26 trang có hình, trung vị 27. **Mật độ (v5, ước trên storyboard):** trung vị số đếm ước của 79 trang là 28 (v4: 28; v3: 28; v2: 27), 40 trang ≤ 28, mọi trang không vượt trần của nó, không trang nào cần ngoại lệ `SYLL40` (mục 10, 11).
13. **Hình (v5):** 26 trang có hình (v4: 25; v3: 20); bảy hình mới: `sap-xep-thoi-gian-slide.svg` (`s02-11`, v5) và sáu hình của v4 `sap-xep-vao-ra-slide.svg` (`s01-06`), `phan-ra-nhom-khoi-slide.svg` (`s04-02`), `chon-ket-noi-slide.svg` (`s06-03`, thay `so-sanh-ket-noi.svg`), `nhom-13-9a-slide.svg` (`s07-07`), `nguong-bo-nho-slide.svg` (`s07-09`), `mien-m-slide.svg` (`s07-11`), và các hình sửa (mục 5; v5 sửa `sap-xep-vao-ra-slide.svg`, `bo-nho-lo-slide.svg`, `xe-ui-tuyet-slide.svg`, `bo-nho-theo-khoi-slide.svg`, `phan-hoach-bam-run-0..3.svg`, `chon-ket-noi-slide.svg`, `nhom-13-9a-slide.svg`). Người dựng deck vẽ theo đặc tả ở mục 5; mọi số lấy từ ghi chú hay `exercises.md`, mọi nhãn ≤ 5 âm tiết.
14. **Màu (NT32, v4, v5):** chỉ trang có hình mang cùng đại lượng giữ `\tA`…`\tD` (`s01-08`, `s02-03`, `s02-05`, `s04-05`, `s07-05`, `s07-07`); các trang công thức hay bảng không hình bỏ màu. v5 bỏ `\tC` ở `s07-03` (R7-4); hình mới `s02-11` dùng `term-a`, `term-b` như `s01-08`.
15. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí, điều kiện dừng và các tiêu chí đã miễn (mạch 1: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán; mạch 6: Hiểu trực quan thuật toán). `--ask` nên thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; hai bài toán (đầu vào, đầu ra, mô hình chi phí), ví dụ, ứng dụng; vòng lặp lồng | Bài 01 (khối, $M$), Bài 12 ($b\,t_T+S\,t_S$, B+-Tree, heap, TRỘN) | sắp qua chỉ mục 41 000 ms so với quét 44 ms; vòng lặp lồng 220 410 và 141 640 ms so với 58 ms | đặt câu hỏi: đọc ghi đĩa bao nhiêu lần | Mở đầu, Mục tiêu, Tiên quyết, §1.1–§1.3; `topic-01` … `-04` | — (bìa `s01-01`) | 11 | 15 | sắp qua chỉ mục tốn mấy lần định vị (`s01-07`) / `s01-08` |
| 2 | Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ | thuật toán | bốn tính chất; đoạn, trộn $K$ đường; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí; Bài tập 13.2 | VD 13.2 (41 000 ms), $M=3$, $M=25$ | $p=\lceil\log_{M-1}(b_r/M)\rceil$, $b_r(2p+1)$, $2\lceil b_r/M\rceil+b_r(2p-1)$; bảng đăng ký học 25 752 ms ($M=3$), 1 848 ms ($M=25$) | trả lời nửa "sắp một bảng" | §2.1–§2.4; `topic-05` … `-08` | `s02-00` | 13 | 25 | bốn đoạn, $K=2$: mấy lượt (`s02-05` ▶) / lượt 4 của `s02-05` |
| 3 | Khối đệm cho mỗi đoạn và chọn thay thế | thuật toán (cải tiến) | khối đệm $b_b$ (ĐỌC-LÔ, MĐ 13.13, VD 13.7); chọn thay thế (listing, chạy tay, MĐ 13.15, độ dài $2M$ theo Knuth); Bài tập 13.6 có lời giải (`s03-10`, v6) (Bài tập 13.3 chỉ ở bảng "Bài tập về nhà", v3) | 1 848 ms, trong đó 1 728 ms định vị; $M=3$ cần 8 lượt | $b_b=5$: 1 288 ms; ba đoạn dài 6, 4, 2; đoạn trung bình $2M$ | rút ngắn "sắp một bảng" | §3.1–§3.2, Bài tập 13.6; `topic-09`, `-10`, `-23` | `s03-00` | 11 | 15 | $b_b=2$ nhanh hay chậm hơn $b_b=1$ (`s03-03`) / `s03-04` |
| 4 | Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối | thuật toán | ba tính chất; phân rã theo nhóm khối; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí, chọn quan hệ ngoài; Bài tập 13.4 | vòng lặp lồng 220 410 ms (VD 13.4) | $\ell b_s+b_r$, $2\ell$; 4 810 ms ($M=3$), 298 ms ($M=20$) | trả lời nửa "ghép hai bảng" cho mọi $\theta$ | §4.1–§4.4; `topic-11` … `-14` | `s04-00` | 12 | 20 | $M=3$: bảng nào làm quan hệ ngoài (`s04-09`) / `s04-10` |
| 5 | Kết nối dùng chỉ mục, trộn, băm và băm lai | thuật toán (cải tiến) | bốn vòng ngắn: dùng chỉ mục → trộn → băm → băm lai; mỗi vòng có ý tưởng, listing, chạy tay (trừ băm lai), chi phí, ví dụ trên hai bảng mẫu | 40 100 lần truyền cho 10 000 bản ghi ghép; 2 bản ghi vẫn quét 44 ms | 123 410; 2 050, 34 654; 1 576, 24 650; 3 762 ms; điều kiện của mỗi cách | trả lời "ghép hai bảng" nhanh hơn khi có thêm điều kiện | §5.1–§5.4; `topic-15` … `-18` | `s05-00` | 18 | 35 | phân hoạch của quan hệ nào phải vừa bộ nhớ (`s05-12` ▶) / lượt 2 của `s05-12` |
| 6 | Tổng kết | tổng kết | hai bảng tổng kết; vấn đề trung tâm; lưu đồ chọn thuật toán kết nối (`s06-04`, v6); ba câu hỏi tự kiểm tra; bài tập về nhà; tài liệu | đầu ra mạch 2–5 | chọn thuật toán theo kích thước, bộ nhớ, chỉ mục; giả thiết không được bỏ | trả lời | §6, Tóm tắt; `topic-19`, `-22`, `-23`, `-24` | `s06-00` | 7 | 10 | ba câu tự kiểm tra (`s06-05`) / ghi chú diễn giả (NT15) |
| 7 | Bài tập trên lớp | thực hành | Bài tập 13.7, 13.8 (DSC Ex 15.17), 13.9 (PE 15.3(b)–(d)) | mạch 2–5 | lời giải khớp `exercises.md` | luyện | `exercises.md`; `topic-23` | `s07-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 13.k):" / trang lời giải kế tiếp |

Phần giảng 11 + 13 + 11 + 12 + 18 + 7 = 72 trang (v6b; v5: 11 + 13 + 10 + 12 + 18 + 8); 15 + 25 + 15 + 20 + 35 + 10 = 120 phút. Recitation 14 trang, 60 phút (13.7: 20; 13.8: 10; 13.9: 28; trang tiêu đề: 2).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Sắp qua chỉ mục tốn một lần định vị cho mỗi bản ghi: $10\,000\cdot4{,}1=41\,000$ ms, so với một lượt quét 44 ms (VD 13.2). Mạch 2 mở bằng tính chất "khối liền rẻ hơn khối rải rác".
- **2 → 3.** Với $M=25$, sắp xếp–trộn tốn 1 848 ms, trong đó $432\cdot4=1\,728$ ms là thời gian định vị; với $M=3$ cần 8 lượt (VD 13.6, câu mở §3).
- **3 → 4.** Bài toán sắp xếp xong với 1 288 ms ($b_b=5$); bài toán kết nối còn cách làm thô 220 410 ms của mạch 1, quét bảng đăng ký học $5\,000$ lần.
- **4 → 5.** Kết nối theo khối đọc 40 100 khối, 4 810 ms với $M=3$, cho 10 000 bản ghi ghép; khi quan hệ ngoài còn 2 bản ghi, nó vẫn quét trọn 400 khối (câu cuối §4.4, câu mở §5).
- **5 → 6.** Mỗi cải tiến cần một điều kiện mà kết nối theo khối không cần (chỉ mục; thứ tự; phép so bằng và $M$ cỡ $\sqrt{b_s b_b}$), và thắng nó trong một trường hợp riêng (câu cuối §5.4). Mạch 6 đặt năm thuật toán lên cùng hai bảng mẫu.
- **6 → 7.** Recitation tính chi phí sắp một quan hệ 40 GB trên đĩa từ và flash, rồi so ba chiến lược kết nối dưới dạng hàm của $M$.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="13">`, lớp gốc `course-deck lecture-13`; không `<style>`. `data-slide-id` dạng `lec13-sKK-mm`; trang tiêu đề mạch `lec13-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 13".
- **Fragment (chỉ trên trang ▶, `data-handrun="true"`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục trong listing hay nhãn bước in nghiêng của ghi chú (*tạo đoạn*, *lượt trộn j*, *lượt cuối*, *lấy bản ghi nhỏ nhất*, *nạp khối kế tiếp*, *xuất*, *nhận vào đoạn hiện tại*, *để dành*, *mở đoạn mới*, *nạp nhóm j*, *quét s*, *ghép khối*, *tra*, *ghép*, *lấy nhóm*, *bỏ qua*, *ghép nhóm*, *phân hoạch*, *dựng*, *dò*);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu, không dùng bốn màu `term-a` … `term-d`;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 2 và 5 đứng sẵn trên mặt trang ▶, lời giải hiện ở fragment kế (NT33).
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái hay số đứng riêng, tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang chữ), 30 (trang có hình; nhắm 20), 60 (mục tiêu, nội dung, "Bảng tổng kết", "Bảng tổng kết (tiếp)", tài liệu tham khảo, trang "Bài tập …" không có "Lời giải:"). Trang có tiêu đề ngoài biểu thức `cap60` của công cụ giữ trần 40, kể cả bảng chi phí, bảng ứng dụng và bảng so sánh; v2 không dùng ngoại lệ `SYLL40`. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số ước bằng một bộ đếm mô phỏng `deck_lint.py` chạy trên chữ của mặt trang (v2), cộng tiêu đề bảng; người viết deck đo lại.
- **Chỉ số ngoài KaTeX (A4, điều phối viên 2026-12-22):** trong `<pre>`, $b_b$ viết `b<sub>b</sub>` (thẻ `<sub>` hợp lệ trong `<pre>`). Ở chỗ khác ngoài KaTeX, theo quy ước của Bài 12: dùng chữ chỉ số Unicode khi có (`Lᵢ`, `tᵣ`, `nₕ`), chỉ số chạy viết trong ngoặc vuông (`L[q]`, `s[nₕ−1]`).
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (bảng ở mục 4).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 13, §k (…); Silberschatz và cộng sự 2019, …</p>`. Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`; không có nhãn "Ý tưởng": bước ý tưởng là câu thường mở bằng động từ hay tiêu đề dạng câu ≤ 16 âm tiết; dấu thập phân phẩy; không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu từ 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY) hay ghi chú diễn giả (DUPNOTE).
- **Hai bảng mẫu** (VD 13.1, dùng ở mọi mạch): bảng sinh viên `student` 5 000 bản ghi, 50 bản ghi mỗi khối, 100 khối; bảng đăng ký học `takes` 10 000 bản ghi, 25 bản ghi mỗi khối, 400 khối; lưu theo thứ tự chèn; B+-Tree không phân cụm trên `ID` của bảng đăng ký học, bậc 20, $h_i=4$; $t_S=4$ ms, $t_T=0{,}1$ ms. Gọi tên "bảng sinh viên", "bảng đăng ký học" (VP-DSFA-6), tên SQL trong `code` ở lần đầu.
- **Hai dữ liệu nhỏ:** mười hai bản ghi chữ–số g24, a19, d31, c33, b14, e16, r16, d21, m3, p2, d7, a14 (DSC Hình 15.4), mỗi khối một bản ghi; hai quan hệ nhỏ $r$: a3, b1, d8, d13, f7, m5, q6 và $s$: aA, bG, cL, dN, mB (DSC Hình 15.8).
- **Bảng màu (NT32), giữ của Bài 12:** `\tA` (term-a) cho $t_T$ và mọi số hạng truyền; `\tB` (term-b) cho $t_S$ và mọi số hạng định vị; `\tC` (term-c) cho số lượt trộn $p$; `\tD` (term-d) cho số nhóm $\ell$ (số lần quét quan hệ trong). Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình hay bảng); không bao giờ chỉ dựa vào màu.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang nội dung đầu tiên mà thuật ngữ xuất hiện trong thân trang; tiêu đề trang, trang "Nội dung" và trang tiêu đề mạch không mang tiếng Anh. Giữ nguyên tiếng Anh: **B+-Tree**, **heap** trong "cấu trúc heap", **I/O**, **SQL** và từ khóa SQL (`ORDER BY`, `DISTINCT`, `GROUP BY`), tên hệ thống, tên tham số (`work_mem`, `join_buffer_size`) và tên tệp mã nguồn (`tuplesort.c`, `nodeHashjoin.c`).

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên | Ký hiệu |
|---|---|---|---|
| lần truyền khối; lần định vị | block transfer; seek | `s01-02` | $\tA{t_T}$, $\tB{t_S}$; $b$, $S$ |
| cấu trúc heap nhỏ nhất | min-heap | `s01-02` | VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO |
| bộ nhớ của phép toán | — | `s01-06` | $M$ |
| sắp xếp ngoài bộ nhớ | external sorting | `s01-06` | |
| chỉ mục không phân cụm | nonclustering index | `s01-07` | $h_i$ |
| kết nối; bản ghi ghép | join; — | `s01-09` | $r\bowtie_\theta s$; $t_r\cdot t_s$ |
| kết nối tự nhiên; kết nối bằng | natural join; equi-join | `s01-09`; `s04-01` | $\theta$, $A$ |
| kết nối vòng lặp lồng; quan hệ ngoài; quan hệ trong | nested-loop join; outer relation; inner relation | `s01-10` | $n_r$, $b_r$, $b_s$ |
| đoạn đã sắp (đoạn); trộn $K$ đường; lượt trộn | run, sorted run; $K$-way merge; merge pass | `s02-01` | $D$, $K$, $\tC{p}$, $L$ |
| sắp xếp–trộn ngoài bộ nhớ | external sort–merge | `s02-04` | |
| khối đệm; lô | buffer block; — | `s03-01` | $b_b$ |
| chọn thay thế; để dành | replacement selection; — | `s03-05` | $m=Mf_r$, $H$, $E$ |
| xe ủi tuyết | snowplow | `s03-09` (ghi chú diễn giả; mặt trang không cần tiếng Anh) | |
| kết nối vòng lặp lồng theo khối (kết nối theo khối) | block nested-loop join | `s04-03` | $\tD{\ell}$, $B_j$, $C_k$ |
| kết nối dùng chỉ mục | indexed nested-loop join | `s05-01` | $c_s$ |
| kết nối trộn | merge join | `s05-05` | $u_r$, $u_s$, $G_s$ |
| phân hoạch băm; phân hoạch | hash partitioning; partition | `s05-10` | $h$, $n_h$, $r_i$, $s_i$ |
| kết nối băm; quan hệ dựng; quan hệ dò | hash join; build input; probe input | `s05-11` | $W_i$, $h'$ |
| phân hoạch đệ quy; tràn bảng băm | recursive partitioning; hash-table overflow | `s05-14` (lệch, hệ số dự phòng chỉ ở ghi chú diễn giả) | |
| kết nối băm lai | hybrid hash join | `s05-15` | $b_{r_0}$, $b_{s_0}$ |

Ký hiệu khác: $n_r$, $f_r$, $b_r$ (`s01-02`, "Ký hiệu:"); $g$ (`s04-02`). Trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode khi có (`Lᵢ`, `Bⱼ`, `Cₖ`, `tᵣ`, `tₛ`, `uᵣ`, `uₛ`, `Gₛ`, `rᵢ`, `sᵢ`, `Wᵢ`, `W₀`, `s₀`, `r₀`, `bᵣ`, `bₛ`, `nₕ`, `L₁`); chỉ số chạy viết trong ngoặc vuông (`L[q]`, `s[nₕ−1]`); $b_b$ viết `b<sub>b</sub>` (mục 2; mục 14, điểm 3). Trong bảng vết và hình của trang ▶, bản ghi viết như ghi chú: a19, (d, 8, N).

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục). Mọi listing đạt quy tắc tạm "Mật độ trang listing", không cần tách thêm thủ tục con.

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Chữ ngoài `<pre>` | Khối ghi chú | Hàm Python |
|---|---|---|---|---|---|---|
| `s01-10` | VÒNG-LẶP-LỒNG (5) | bảng chi phí | 5 | ≈ 37 | TL 13.4 | `vong_lap_long` |
| `s02-04` | SẮP-XẾP-NGOÀI (6), TẠO-ĐOẠN (7) | MỘT-LƯỢT-TRỘN (6) | 7 | ≈ 16 | TL 13.8 | `sap_xep_ngoai`, `tao_doan`, `mot_luot_tron` |
| `s02-06` | TRỘN-NHIỀU-ĐƯỜNG (12, một cột) | — | 12 | ≈ 24 | TL 13.8, MĐ 13.6 | `tron_nhieu_duong` |
| `s03-02` | ĐỌC-LÔ (3) | TRỘN-NHIỀU-ĐƯỜNG theo lô (4); công thức MĐ 13.13 dưới hai cột | 4 | ≈ 24 | TL 13.12 | `doc_lo`, `tron_nhieu_duong(…, b_b)` |
| `s03-05` | CHỌN-THAY-THẾ (12, một cột) | — | 12 | ≈ 26 | TL 13.14 | `chon_thay_the` |
| `s04-04` | KẾT-NỐI-THEO-KHỐI (8) | NẠP-NHÓM (4), GHÉP-KHỐI (4) | 8 | ≈ 21 | TL 13.20 | `ket_noi_theo_khoi`, `nap_nhom`, `ghep_khoi` |
| `s05-02` | KẾT-NỐI-DÙNG-CHỈ-MỤC (6, một cột) | — | 6 | ≈ 24 | TL 13.25 | `ket_noi_dung_chi_muc` |
| `s05-06` | KẾT-NỐI-TRỘN (7), LẤY-NHÓM (4) | BỎ-QUA-NHỎ-HƠN (3), GHÉP-NHÓM (5) | 7 | ≈ 21 | TL 13.27 | `ket_noi_tron`, `lay_nhom` (hai vòng `while` trong `ket_noi_tron`) |
| `s05-11` | KẾT-NỐI-BĂM (6), PHÂN-HOẠCH (5) | DỰNG (4), DÒ (4) | 6 | ≈ 23 | TL 13.31 | `ket_noi_bam`, `phan_hoach`, `dung`, `do` |
| `s05-16` | PHÂN-HOẠCH-LAI (8, một cột; v5 theo TL 13.34) | công thức MĐ 13.35 | 8 | ≈ 28 | TL 13.34 | `phan_hoach_lai`, `ket_noi_bam_lai` |

**Công thức trung tâm** (NT31: nhãn ≤ 4, mỗi nhãn ≤ 6 âm tiết, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$ (Đ 12.3, Đ 13.2) | `s01-08` (nhắc lại không nhãn, không màu ở `s01-02`, `s01-06`) | (1) truyền · (2) định vị | bảng `Truyền $b$ | Định vị $S$ | ms`, hai hàng: qua chỉ mục 10 000, 10 000, $1\,000+40\,000=41\,000$; quét, chưa sắp 400, 1, $40+4=44$ | "Trực quan. Khối liền nhau chung một lần định vị." |
| $\underbrace{n_r\,b_s}_{(1)}+\underbrace{b_r}_{(2)}$ lần truyền, xấu nhất (TL 13.4) | `s01-10` (v5: thêm $\underbrace{n_r}_{(3)}+\underbrace{b_r}_{(4)}$ lần định vị) | (1) quét $s$ · (2) đọc $r$ · (3) mỗi lần quét · (4) về $r$ | bảng ba hàng, ô ms tách truyền + định vị: sinh viên ngoài 2 000 100, 5 100, $200\,010+20\,400=220\,410$; đăng ký học ngoài 1 000 400, 10 400, $100\,040+41\,600=141\,640$; $s$ vừa bộ nhớ 500, 2, 58 | không có dòng "Trực quan." (trang listing chạm trần 40); ý tưởng "mỗi $t_r$ quét cả $s$" ở tiêu đề |
| $\tC{p}=\lceil\log_{M-1}\underbrace{D}_{(1)}\rceil$, $D=\lceil b_r/M\rceil$ (BĐ 13.7) | `s02-03` | (1) số đoạn ban đầu | bảng đăng ký học, $M=3$: $D=134$, $\tC p=8$ (v4 bỏ dòng mười hai bản ghi: lời giải câu hỏi `s02-05`) | "Trực quan. Mỗi lượt chia số đoạn cho $M-1$." |
| $\underbrace{2b_r}_{(1)}+\underbrace{2b_r(p-1)}_{(2)}+\underbrace{b_r}_{(3)}=b_r(2p+1)$ lần truyền; $2\lceil b_r/M\rceil+b_r(2p-1)$ lần định vị (ĐL 13.10) | `s02-10` | bảng thành phần `Phần | Số lần | Truyền | Định vị`: (1) *tạo đoạn* · (2) *lượt trộn j* · (3) *lượt cuối*, hàng tổng | mười hai bản ghi: $12\cdot5=60$ lần truyền, $2\cdot4+12\cdot3=44$ lần định vị (khớp số đếm của gói) | "Trực quan. Mỗi lượt đọc, ghi mỗi khối một lần." |
| $K=\lfloor M/b_b\rfloor-1$ (TL 13.12), công thức phụ | `s03-01` | không nhãn; hình `bo-nho-lo-slide.svg` chỉ các lô ("$b_b$"), lô ra và nhãn "K: 24 → 4" | v5: $b_b=1$: $K=24\ge D=16$, $p=1$; $b_b=5$: $K=4<16$, $p=2$; nhãn hình "400 lô/lượt", "80 lô/lượt" | không có dòng "Trực quan." (công thức phụ; trang chạm trần hình) |
| $\underbrace{2\lceil b_r/M\rceil}_{(1)}+\underbrace{\lceil b_r/b_b\rceil}_{(2)}\,(2p-1)$ lần định vị (MĐ 13.13) | `s03-02` | (1) tạo đoạn · (2) số lô mỗi lượt | $M=25$, $b_b=5$: $K=4$, $p=2$; $b=2\,000$, $S=32+80\cdot3=272$; $200+1\,088=1\,288$ ms (không màu, v4) | "Trực quan. Mỗi lô một lần định vị." |
| $r\bowtie_\theta s=\bigcup_{j}\bigcup_{k}\underbrace{(B_j\bowtie_\theta C_k)}_{(1)}$ (MĐ 13.18) | `s04-02` | (1) nhóm $B_j$, khối $C_k$; $\ell$ nhóm | $M=4$: 6 ô chia 35 cặp; 5 cặp khớp (hình `phan-ra-nhom-khoi-slide.svg`: 8, 8, 4 / 6, 6, 3) | "Trực quan. Mỗi cặp ở đúng một ô." |
| $\underbrace{\ell\,b_s}_{(1)}+\underbrace{b_r}_{(2)}$ lần truyền, $2\ell$ lần định vị, $\ell=\lceil b_r/(M-2)\rceil$ (MĐ 13.22) | `s04-08` | chú giải "lần truyền: (1) *quét s*, (2) *nạp nhóm*; định vị: $\ell$ *nạp nhóm* + $\ell$ *quét s*" thay bảng thành phần (v2, v5) | sinh viên ngoài, $M=3$: $100\cdot400+100=40\,100$, 200 lần định vị, 4 810 ms; so với vòng lặp lồng 2 000 100, 5 100, 220 410 ms và tốt nhất ($b_r\le M-2$) 500, 2, 58 ms (v5; VD 13.9 ở `s04-05`) | "Trực quan. Mỗi nhóm quét $s$ một lần." |
| $\underbrace{b_r(t_T+t_S)}_{(1)}+\underbrace{n_r\,c_s}_{(2)}$ (MĐ 13.26) | `s05-04` | (1) đọc $r$ · (2) $n_r$ lần tra, mỗi lần $c_s=(h_i+2)(t_S+t_T)$ | bảng hai hàng: 5 000 sinh viên, đệm rỗng, $c_s=(4+2)\cdot4{,}1=24{,}6$, $410+123\,000=123\,410$ ms; 2 sinh viên, đệm nút trong, $c_s=12{,}3$, $2\cdot12{,}3=24{,}6$ ms | "Trực quan. Mỗi bản ghi ngoài một lần tra; thắng quét 44 ms khi $n_r\le3$, đệm nút trong." |
| $\underbrace{b_r+b_s}_{(1)}$, $\underbrace{\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil}_{(2)}$ (MĐ 13.28(b)); chưa sắp: bảng thành phần (MĐ 13.28(c)) | `s05-09` | "đã sắp: (1) lần truyền · (2) lần định vị"; bảng `Chưa sắp, $M=3$ | Truyền | Định vị` bốn hàng | đã sắp: $500\cdot0{,}1+500\cdot4=2\,050$ ms; chưa sắp, $M=3$: $9\,100$, $8\,436$, $34\,654$ ms | "Trực quan. Chưa sắp: phần sắp chiếm 8 600 trong 9 100 lần truyền." |
| $r\bowtie s=\bigcup_i\underbrace{(r_i\bowtie s_i)}_{(1)}$ (HQ 13.30) | `s05-10` | (1) chỉ cặp cùng $i$ | hai quan hệ nhỏ: hình ba cặp $h=0,1,2$ | không có dòng "Trực quan." (trang có hình, trần 30); nhãn hình "cùng h", "vừa bộ nhớ" mang trực giác |
| $\underbrace{(b_r+b_s)}_{(1)}+\underbrace{(b_r+b_s+2n_h)}_{(2)}+\underbrace{(b_r+b_s+2n_h)}_{(3)}$ (MĐ 13.32(b)) | `s05-13` | bảng thành phần ba hàng: (1) *phân hoạch*, đọc · (2) *phân hoạch*, ghi · (3) *dựng*, *dò*; hàng tổng $\le3(b_r+b_s)+4n_h$; dòng Mô hình có "$M$ cỡ $\sqrt{b_s b_b}$" (v4) | $M=20$, $n_h=5$, $b_b=3$: $500+510+510=1\,520$; $356$ lần định vị; $1\,576$ ms | "Trực quan. Mỗi khối: đọc, ghi, đọc lại." |
| $3(b_r+b_s)-\underbrace{2(b_{r_0}+b_{s_0})}_{(1)}$ (MĐ 13.35(b)) | `s05-16` | "lần truyền; (1) $r_0$, $s_0$ không ghi ra, không đọc lại" | $b_{r_0}=400/5=80$, $b_{s_0}=100/5=20$: $1\,500-2(80+20)=1\,300$ | "Trực quan. Phân hoạch 0 không ra đĩa." |

**Kết quả chính và trang:**

| Kết quả | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|
| MĐ 13.6 (trộn $q$ đoạn với $q+1$ khối) | `s02-06` | hai vế, mỗi vế một lý do (v4): đầu ra không giảm vì heap giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn; mỗi khối đọc một lần vì chỉ đọc khi khối trước của đoạn đã hết |
| BĐ 13.7 (số lượt) | `s02-03` | dòng thay số; quy nạp ở ghi chú diễn giả |
| MĐ 13.9 (tính đúng sắp xếp–trộn) | `s02-09` | bất biến ba vế (đã sắp, rời nhau, phủ $r$); bảng khởi tạo, duy trì, kết thúc theo nhãn bước |
| ĐL 13.10, NX 13.11 | `s02-10`, `s02-11` | bảng chi phí ba hàng (tên hàng ghi cách đọc: liền hay xen kẽ); v5: hình ba thanh `sap-xep-thoi-gian-slide.svg`, dòng "Định vị chiếm 97% khi $M=3$", "Không phụ thuộc thứ tự đầu vào; $M\ge21$: một lượt" |
| MĐ 13.13, VD 13.7 | `s03-02`, `s03-04` | — |
| MĐ 13.15, NX 13.16 (độ dài $2M$, Knuth 1998 §5.4.1) | `s03-08`, `s03-09` | bảng ba hàng (a), (b), (c) (v4): (a) với "**Bất biến:**" và lý do của *xuất*, *nhận*; (b) đoạn mở với $\lvert H\rvert=m$, đếm chỗ; (c) đầu vào đã sắp: không lần *để dành* nào (v5); chi phí ở ghi chú diễn giả; $2M$ không chứng minh, hình xe ủi tuyết |
| MĐ 13.18; MĐ 13.19 | `s04-02`; hàng ba của bảng `s04-01` | công thức có nhãn và hình `phan-ra-nhom-khoi-slide.svg` (v4), chứng minh ở ghi chú diễn giả; phi ví dụ (quét $s$ một lần, chia khối cho nhóm: nhóm 1 chỉ gặp $C_1$) trên mặt trang `s04-07` (v5) |
| MĐ 13.21 (tính đúng kết nối theo khối) | `s04-07` | bất biến có "mỗi cặp một lần" (v4); bảng khởi tạo, duy trì, kết thúc |
| MĐ 13.22, HQ 13.23 | `s04-08`, `s04-10` | bảng chi phí ba hàng, cùng cách xếp sinh viên ngoài (vòng lặp lồng, theo khối, tốt nhất; v5); bảng bốn hàng chọn quan hệ ngoài; phản ví dụ 91 so với 74 ở ghi chú diễn giả |
| MĐ 13.26 | `s05-04` | dòng "**Tính đúng:**" ở `s05-02` (v3) |
| MĐ 13.28 | `s05-08`, `s05-09` | bảng bất biến, ô duy trì và kết thúc có lý do (v4); bảng chi phí |
| Đ 13.29, HQ 13.30 | `s05-10`, `s05-11` | công thức hợp rời có nhãn; dòng "**Tính đúng:** cặp khớp có cùng $h$, nên cùng $i$." ở `s05-11` (v4); phi ví dụ $h_2$ ở ghi chú diễn giả |
| MĐ 13.32, NX 13.33 | `s05-13`, `s05-14` | tính đúng theo HQ 13.30 (`s05-11`); điều kiện bộ nhớ $M$ cỡ $\sqrt{b_s b_b}$ ở dòng Mô hình `s05-13` (v4) |
| MĐ 13.35 | `s05-16`, `s05-17` | tính đúng một câu ở ghi chú diễn giả `s05-16` |
| Bảng 1, Bảng 2, VD 13.18 (§6) | `s05-14` (VD 13.18, v4), `s06-02`, `s06-03` | — ; `s06-02`, `s06-03` chỉ nhắc lại (NT15) |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Bộ sinh hình: `tools/courses/ds-foundation-algorithms/2627-1/img/lec-13/generate_note_svg.py` (thêm hàm cho bản `-slide` và các lớp `-run-k`). Mọi nhãn ≤ 5 âm tiết (nhãn dài hơn tính đủ âm tiết vào số đếm), chữ ≥ 16 px khi deck rộng 390 px, `role="img"`, `<title>`, `alt` nêu khẳng định và số then chốt. Phần đổi trong lớp chạy tay tô bằng viền đậm kèm nhãn chữ; bốn màu `term-a` … `term-d` giữ cho truyền, định vị, $p$, $\ell$. Hình của ghi chú (không đuôi `-slide`) giữ nguyên vì ghi chú dùng; bản trang chiếu bỏ tiêu đề trong hình (tiêu đề và câu khẳng định đã ở mặt trang).

| Tệp | Trang | Trạng thái | Nội dung |
|---|---|---|---|
| `sap-xep-vao-ra-slide.svg` | `s01-06` | mới (v4, sửa v5 theo R1-1; biến thể cột đầu và cột cuối của `sap-xep-12-ban-ghi.svg`) | cột "đầu vào": 12 ô, mỗi ô một bản ghi, cũng là một khối; khung bao 3 ô đầu, nhãn "M = 3"; cột "đầu ra": cùng các bản ghi theo $A$ không giảm, nhãn "ra: chuyển thẳng" |
| `sap-qua-chi-muc-slide.svg` | `s01-07` | mới | hàng lá B+-Tree với tám mã `ID` tăng dần; mỗi mã một mũi tên tới một khối khác nhau trong dải 400 khối của bảng đăng ký học (thứ tự chèn), mũi tên cắt chéo nhau; nhãn "thứ tự lá", "khối rải rác"; không ghi số lần định vị (lời giải ở `s01-08`); v4: thêm "cao 4" cạnh cây, "lá: ở bộ đệm" trên hàng lá, nhãn "theo thứ tự lá" rút còn "thứ tự lá" |
| `sap-qua-chi-muc-thoi-gian-slide.svg` | `s01-08` | mới (v4 đổi trục) | hai thanh ngang, trục tuyến tính 0 tới 41 000 ms: "qua chỉ mục" chồng hai phần "định vị 40 000" (`term-b`) và "truyền 1 000" (`term-a`); "quét, chưa sắp" 44 ms vẽ tối thiểu 2 px, nhãn "44 ms"; nhãn "932 lần" giữa hai thanh (v3 dùng trục logarit, vẽ sai tỉ lệ khi chồng hai phần) |
| `sap-xep-thoi-gian-slide.svg` | `s02-11` | mới (v5, R2-4; cùng trục tuyến tính với `sap-qua-chi-muc-thoi-gian-slide.svg`) | ba thanh ngang chồng "định vị" (`term-b`) và "truyền" (`term-a`): "qua chỉ mục" 40 000 + 1 000; "M = 3" 25 072 + 680, nhãn "p = 8"; "M = 25" 1 728 + 120, nhãn "p = 1"; tổng ms ở đầu thanh |
| `ket-noi-hai-quan-he-slide.svg` | `s01-09` | mới | cột $r$ (a3, b1, d8, d13, f7, m5, q6) và cột $s$ (aA, bG, cL, dN, mB); năm đường nối cùng giá trị $A$, nhãn bản ghi ghép ở đầu đường; f7, q6, cL tô xám, nhãn "không ghép" |
| `bo-nho-tron-slide.svg` | `s02-03` | sửa (từ `bo-nho-tron.svg`) | bỏ tiêu đề trong hình; giữ "Đĩa", "Bộ nhớ M khối", đoạn 1 … đoạn K, "vào", "ra", "đoạn mới"; thêm ngoặc "K = M − 1" ở cột khối vào |
| `sap-xep-12-run-0..3.svg` | `s02-05` ▶ | mới (từ `sap-xep-12-ban-ghi.svg`) | lớp 0: cột "Đầu vào" mười hai bản ghi; lớp 1: cột "Tạo đoạn" bốn đoạn, nhãn "sắp 3 khối"; lớp 2: cột "Lượt 1" hai đoạn, mỗi đoạn cùng màu nền nhạt với hai đoạn đã trộn thành nó, nhãn "trộn 2 đường"; lớp 3: cột "Lượt cuối" dãy đã sắp, nhãn "chuyển thẳng ra"; đầu cột bộ đếm chú giải "truyền · định vị", lớp 1–3 ghi bộ đếm cộng dồn "24 · 8", "48 · 32", "60 · 44" (v3) |
| `bo-nho-lo-slide.svg` | `s03-01` | sửa (từ `bo-nho-lo.svg`, v3, v4, v5) | nhãn "đoạn 1", "đoạn K", "đoạn mới", "$b_b$" trên mỗi lô (v4 thay "b"); "K: 24 → 4" cạnh số đường (v4 thay "K giảm"); "400 lô/lượt" ($b_b=1$), "80 lô/lượt" ($b_b=5$) cạnh dải đoạn (v5, R3-3); mọi nhãn ≤ 5 âm tiết |
| `thoi-gian-theo-bb-slide.svg` | `s03-04` | sửa (từ `thoi-gian-theo-bb.svg`) | trục ngang ghi "$b_b$" thay "số khối đệm mỗi đoạn b" (7 âm tiết); cột $b_b=2$ viền đậm, nhãn "thêm 1 lượt"; các cột $b_b=2,4,6,8$ nhãn "số đếm" (v3); giữ số trên cột và "p = …" |
| `chon-thay-the-run-a-0..6.svg` | `s03-06` ▶ | mới (từ hàng trên của `chon-thay-the.svg`) | lớp 0: $H$ = {a19, d31, g24}, hàng đầu vào còn chín bản ghi, $E$ rỗng; lớp $k=1..6$ thêm hàng trạng thái thứ $k$: bản ghi *xuất* viền đậm, $y$ với mũi tên "nhận" hay "để dành", $H$, $E$ sau bước; lớp 6 có nhãn "mở đoạn mới"; v4: dưới mỗi lớp một dải ba ô cùng tỉ lệ, ô trắng "H", ô xám "E" ($H$ và $E$ chung $m=3$ chỗ) |
| `chon-thay-the-run-b-0..6.svg` | `s03-07` ▶ | mới | lớp 0: trạng thái cuối của `s03-06`; lớp 1–6: sáu lần *xuất* còn lại, hai lần "mở đoạn mới", nhãn "hết đầu vào"; lớp 6: ba đoạn dài 6, 4, 2 viền đậm; v4: dưới mỗi lớp một dải ba ô cùng tỉ lệ, ô trắng "H", ô xám "E" ($H$ và $E$ chung $m=3$ chỗ) |
| `xe-ui-tuyet-slide.svg` | `s03-09` | mới (hàng dưới của `chon-thay-the.svg`; sửa v5 theo R3-6) | đường tròn, xe ủi, lớp tuyết hình nêm dày dần tới trước xe; chú giải ánh xạ "xe: vừa xuất", "trước xe: đoạn này", "sau xe: để dành"; dưới: dải duỗi thẳng một vòng, nêm "tuyết: m" nằm trong hình chữ nhật viền đứt "mỗi vòng: 2m" |
| `phan-ra-nhom-khoi-slide.svg` | `s04-02` | mới (v4; dùng lại làm lớp 0 của `luoi-theo-khoi-run`) | lưới 7 × 5 chấm (hàng: a3, b1, d8, d13, f7, m5, q6; cột: aA, bG, cL, dN, mB) chia 6 ô theo $B_1$, $B_2$ ($M=4$, nhóm 2 khối) và $C_1$, $C_2$, $C_3$; số cặp trong ô "8", "8", "4" / "6", "6", "3"; 5 chấm khớp tô đậm; nhãn "B₁", "B₂", "C₁", "C₂", "C₃" |
| `bo-nho-theo-khoi-slide.svg` | `s04-03` | mới | hai hàng cùng tỉ lệ. Trên: vòng lặp lồng, bộ nhớ 3 khối, khối $r$ vẽ 50 ô bản ghi, một ô tô đậm "1 bản ghi" (v5), mũi tên "quét s: 5 000 lần". Dưới: kết nối theo khối, bộ nhớ $M$ khối chia "nhóm của r: M − 2", "đệm s", "ra"; mũi tên "quét s: ℓ lần"; v4: hàng dưới cùng $M=3$ với hàng trên: "nhóm: 1 khối", "đệm s", "ra", "quét s: 100 lần" |
| `luoi-theo-khoi-run-0..6.svg` | `s04-05` ▶ | mới (từ `luoi-theo-khoi.svg`) | lớp 0: lưới 2 hàng (nhóm 1: a3, b1, d8, d13; nhóm 2: f7, m5, q6) × 3 cột ($C_1$: aA, bG; $C_2$: cL, dN; $C_3$: mB), ô trống; lớp 1–3: ô (1, $C_1$), (1, $C_2$), (1, $C_3$) điền a3A, b1G / d8N, d13N / —, mũi tên "quét s" dọc hàng 1; lớp 4–6: hàng 2, ô (2, $C_3$) điền m5B; ô vừa điền viền đậm; mỗi lớp bộ đếm "truyền · định vị": "3 · 2", "4 · 2", "5 · 2", "8 · 4", "9 · 4", "10 · 4" (v3) |
| `tra-chi-muc-slide.svg` | `s05-01` | mới (v4 thêm bộ đếm) | trái: hai bản ghi sinh viên sau phép chọn; mỗi bản ghi một mũi tên "tra" qua B+-Tree cao 4, ba tầng trong tô xám, nhãn "ở bộ đệm", tới lá và 2 khối của bảng đăng ký học; bộ đếm "6 lần đọc", "24,6 ms"; phải, cùng tỉ lệ: dải 400 khối, nhãn "quét: 44 ms" |
| `ket-noi-tron-slide.svg` | `s05-05` | sửa (từ `ket-noi-tron.svg`) | giữ hai cột đã sắp, ngoặc $G_s$ = {dN}, con trỏ $u_r$ ở d8, $u_s$ ở mB, nhãn "sau nhóm"; nhãn "ghép nhóm" thay câu dài; hàng a, b nhãn "đã ghép"; cL xám, nhãn "không ghép" (v3) |
| `phan-hoach-bam-slide.svg` | `s05-10` | sửa (từ `phan-hoach-bam.svg`) | bỏ tiêu đề trong hình; giữ ba cặp $s_i$, $r_i$ với nhãn "h = 0", "h = 1", "h = 2", mũi tên "dựng rồi dò"; nhãn "cùng h" trên mũi tên phân hoạch, "vừa bộ nhớ" trên $s_i$ (v3); không mũi tên chéo; v4: nhãn "h: chữ cái mod 3"; trong ô chữ cái của bản ghi: c, f / a, d, m / b, q; bỏ nhãn "vừa bộ nhớ" (lộ lời giải `s05-12`) |
| `phan-hoach-bam-run-0..3.svg` | `s05-12` ▶ | mới (từ `phan-hoach-bam.svg`) | lớp 0: ba cặp $s_i$, $r_i$, hộp "bộ nhớ" chưa chia ngăn (v5, R5-2: không lộ lời giải); lớp 1: hộp chia hai ngăn "$W_i$" và "đệm dò", $r_i$ qua ngăn "đệm dò" từng khối, $W_0$ = {cL} trong ngăn $W_i$, f7 dò, nhãn "không khớp"; lớp 2: $W_1$ = {aA, dN, mB}, a3, d8, d13, m5 dò, bốn bản ghi xuất, nhãn "a3: chỉ khớp aA"; lớp 3: $W_2$ = {bG}, b1 xuất (b, 1, G), q6 "không khớp"; phần đổi viền đậm; v4: nhãn "dựng" trên $s_i$, "dò" trên $r_i$ |
| `bo-nho-bam-lai-slide.svg` | `s05-15` | sửa (từ `bo-nho-bam-lai.svg`, v4) | ba dải 25 ô cùng tỉ lệ: "trống 19" ($b_b=1$: 1 ô vào, 5 ô ra, 19 ô trắng); "lô 5" ($b_b=5$: 5 lô 5 ô); "giữ s₀" (20 ô $s_0$, 1 ô vào, 4 ô ra) |
| `chon-ket-noi-slide.svg` | `s06-03` | mới (v4, thay `so-sanh-ket-noi.svg`; sửa v5 theo R6-1) | dải trên: thang sắp, bốn thanh ngang cùng tỉ lệ "qua chỉ mục" 41 000, "M = 3" 25 752 nhãn "17 lần", "M = 25" 1 848 nhãn "3 lần", "lô 5" 1 288 ms nhãn "5 lần"; dưới: ba ô khớp câu hỏi của `s01-05`, mỗi ô hai thanh chồng "truyền" (`term-a`) và "định vị" (`term-b`), trục tuyến tính riêng, tổng ms trên đầu thanh, thanh thắng viền đậm nhãn "thắng": "M = 3": theo khối 4 010 + 800 = 4 810 ("quét s: 100 lần"), băm 650 + 24 000 = 24 650 ("13 lần"); "M = 25": theo khối 210 + 40 = 250 ("quét s: 5 lần"), băm lô 5 151,6 + 864 = 1 015,6 ("3 lần"); "gấp 100, M = 400": theo khối 105 000 + 208 = 105 208 ("quét s: 26 lần"), băm 15 010 + 27 072 = 42 082 ("3 lần", "lô 15"); bỏ nhãn "ℓ + 1 lần"; không vẽ cây quyết định |
| `sap-40gb-slide.svg` | `s07-03` | mới | hai thanh ngang chồng hai phần (định vị `term-b`, truyền `term-a`), cùng tỉ lệ: $b_b=1$: 50 010 s + 3 000 s = 53 010 s; $b_b=100$: 1 510 s + 5 000 s = 6 510 s; nhãn "đĩa từ" |
| `sap-40gb-flash-slide.svg` | `s07-05` | mới | như `sap-40gb-slide.svg` cho flash: $b_b=1$: 200,04 s + 300 s; $b_b=100$: 6,04 s + 500 s; nhãn "flash"; vạch so sánh "chênh 6 s"; v4: nhãn "+200 s" (lượt thêm của $b_b=100$), "−194 s" (định vị bớt được), số của `exercises.md` dòng 122 |
| `nhom-13-9a-slide.svg` | `s07-07` | mới (v4) | hai dải cùng tỉ lệ chia nhóm 6 khối ($M=8$): $r_1$ 800 khối, "134 nhóm", nhóm cuối viền đậm "2 khối"; $r_2$ 1 500 khối, "250 nhóm", mọi nhóm đủ; nhãn $\ell_1$, $\ell_2$ màu `term-d`; v5: "quét r₂: 134 lần" trên dải $r_1$, "quét r₁: 250 lần" trên dải $r_2$, khung phóng to đuôi dải $r_1$; số của `exercises.md` dòng 146 |
| `nguong-bo-nho-slide.svg` | `s07-09` | mới (v4) | hai hàng ô cùng tỉ lệ: "M = 28": "ra 29", "vào 1" vượt khung 28 ô, 2 ô tô đỏ, "thiếu 2"; "M = 29": "ra 28", "vào 1" vừa khung, "vừa"; số của `exercises.md` dòng 160 |
| `mien-m-slide.svg` | `s07-11` | mới (v4) | trục $M$ từ 3 tới 799, ba đoạn 3–28, 29–201, ≥ 202, vạch "29", "202"; nhãn "băm ít hơn" trên hai đoạn đầu, "theo khối" trên đoạn cuối; số khớp bảng `s07-11` và `exercises.md` |

Hình của ghi chú không lên deck: `cau-truc-bai-13.svg` (trang "Nội dung" là danh sách đánh số khớp `#/N`; hình hai cột ghi "Mục k" của ghi chú), `chon-thay-the.svg` (hàng trên thành các lớp `chon-thay-the-run-a-k`, hàng dưới thành `xe-ui-tuyet-slide.svg`). Hình của Bài 13 cũ (`bplus-*`, `static-hash*`, `bitmap-query*`, `btree-compare*`, `index-cost*`) không dùng và sẽ bị xóa khỏi `img/lec-13/` trong commit deck (điều phối viên 2026-12-22; mục 0, điểm 11).

Mạch có hình (NT29), v5: 1 (`s01-06`, `s01-07`, `s01-08`, `s01-09`), 2 (`s02-03`, `s02-05`, `s02-11`), 3 (`s03-01`, `s03-04`, `s03-06`, `s03-07`, `s03-09`), 4 (`s04-02`, `s04-03`, `s04-05`), 5 (`s05-01`, `s05-05`, `s05-10`, `s05-12`, `s05-15`), 6 (`s06-03`), 7 (`s07-03`, `s07-05`, `s07-07`, `s07-09`, `s07-11`). Tổng 26 trang có hình (v4: 25; v3: 20). `so-sanh-ket-noi.svg` của ghi chú không lên deck (v4).

## 6. Từng trang

Mỗi trang ghi: mạch và vị trí trong trình tự NT-DSFA-14; mục đích; việc của sinh viên; đối tượng trung tâm; dữ kiện và ký hiệu kế thừa; kiến thức đầu vào; sản phẩm học tập và bằng chứng kiểm; mặt trang; hình; fragment (trang ▶); ghi chú diễn giả; quyết định (`thêm` cho mọi trang, vì deck dựng mới) kèm lý do khi cần; số đếm dự kiến; `note-topic-id` và mục tiêu (NT34). Trang tiêu đề mạch và trang khung ghi ít trường hơn.

### Mạch 1 — Mở đầu (`#/1`, 11 trang, 15 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng bước 1–3 của NT-DSFA-14 cho hai bài toán: bài toán sắp xếp (`s01-06`), ví dụ có câu hỏi (`s01-07`, `s01-08`); bài toán kết nối kèm ví dụ (`s01-09`), cách làm thô VÒNG-LẶP-LỒNG trên hai bảng mẫu (`s01-10`); bảng ứng dụng của cả hai (`s01-11`). Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán. Nguồn DSC của bài toán và ứng dụng chỉ ở ghi chú diễn giả.

#### `lec13-s01-01` — Bìa

- **Mục đích; việc của sinh viên:** nêu luận đề của bài; đọc.
- **Mặt trang:** tiêu đề "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", "Bài 13"; luận đề "Sắp xếp và ghép hai bảng lớn hơn bộ nhớ chỉ cần đọc mỗi khối vài lần." (17 âm tiết ≤ 22, một câu, một ý, không `<br>`, `THESIS22`); tên học phần, học kỳ, trường.
- **Ghi chú diễn giả:** Thời gian do lần định vị quyết định: đọc một dãy khối liền nhau chỉ tốn một lần định vị, đọc khối rải rác tốn một lần mỗi khối. Hai bài toán của bài: sắp một bảng lớn hơn bộ nhớ, ghép hai bảng theo một điều kiện. "Vài lần" có điều kiện: bộ nhớ không quá nhỏ ($M\ge\sqrt{b}$, vài lượt); với $M=3$, sắp bảng đăng ký học đọc ghi mỗi khối 17 lần (mạch 2). Cụ thể, sắp xếp–trộn đọc ghi mỗi khối $2p+1$ lần với $p=\lceil\log_{M-1}(b_r/M)\rceil$, một lượt trộn khi $M$ cỡ $\sqrt{b_r}$; kết nối băm đọc ghi mỗi khối ba lần khi $M$ cỡ $\sqrt{b_s b_b}$; kết nối theo khối quét quan hệ trong $\lceil b_r/(M-2)\rceil$ lần. Nguồn: ghi chú, đoạn mở đầu và Tóm tắt chương.
- **Quyết định:** thêm; luận đề theo `outline.md` §14, chỉ dùng từ sinh viên đã có ("bảng", "khối", "bộ nhớ"); điều kiện chuyển xuống ghi chú diễn giả (NT11).
- **Số đếm:** 16. **note-topic-id:** —. **Mục tiêu:** —.

#### `lec13-s01-02` — Tiên quyết và quy ước

- **Mục đích:** nhắc bốn kiến thức dùng ngay: mô hình chi phí I/O, tra cứu B+-Tree, cấu trúc heap, TRỘN; ký hiệu $n_r$, $f_r$, $b_r$.
- **Việc của sinh viên:** đọc bảng nhắc lại; tính $b_r$ của hai bảng mẫu.
- **Mặt trang (v7, khớp deck):**
  - "**Nhắc lại:** $b$ lần truyền khối (block transfer), $S$ lần định vị (seek):"
  - $$b\,t_T+S\,t_S,\qquad t_T=0{,}1\ \text{ms},\quad t_S=4\ \text{ms}=40\,t_T$$
  - "**Nhắc lại:** B+-Tree; khối ở bộ đệm không tốn I/O; cấu trúc heap nhỏ nhất (min-heap); TRỘN hai dãy."
  - "**Ký hiệu:** $r$: $n_r$ bản ghi, $b_r=\lceil n_r/f_r\rceil$ khối."
- **Ghi chú diễn giả:** $f_r$ là số bản ghi mỗi khối; bảng ở trang vấn đề trung tâm ghi $f_r$ của hai bảng mẫu. B+-Tree của bảng đăng ký học cao $h_i=4$, truy vấn điểm 20,5 ms. TRỘN gộp hai dãy đã sắp trong một lượt. Bảng sinh viên $5\,000/50=100$ khối; bảng đăng ký học $10\,000/25=400$ khối. Hai bảng mẫu là `student` và `takes` của DSC, lưu theo thứ tự chèn; bảng đăng ký học có B+-Tree không phân cụm trên `ID`, bậc 20, $h_i=4$; mỗi sinh viên trung bình 2 lượt đăng ký. VUN-HEAP tốn $O(q)$, LẤY-ĐỈNH và ĐẨY-VÀO tốn $O(\log(q+1))$ trên heap $q$ phần tử (CTDL; Thuật toán 12.40). Bất biến vòng lặp (Mệnh đề 05.19) dùng ở các trang "Tính đúng:". Nguồn: ghi chú, Kiến thức tiên quyết, VD 13.1; DSC §15.5, tr. 704.
- **Số đếm:** 40 (`deck_lint`, v7, trước 40; trần 40). **note-topic-id:** `lec-13-topic-01`, `-02`. **Mục tiêu:** 1, 4.
- **Sửa v7:** D1-1: thêm $t_S=4\ \text{ms}=40\,t_T$ vào công thức hiển thị.

#### `lec13-s01-03` — Mục tiêu học tập

- **Mặt trang:** năm dòng, mỗi dòng một động từ cộng đối tượng, ≤ 12 âm tiết (NT34), theo năm mục tiêu của ghi chú:
  1. "Tính chi phí sắp xếp–trộn ngoài bộ nhớ" (9);
  2. "Chọn số khối đệm, giải thích chọn thay thế" (9);
  3. "Chứng minh đúng, tính chi phí kết nối theo khối" (10);
  4. "Tính chi phí các thuật toán kết nối" (8);
  5. "Chọn thuật toán kết nối theo kích thước, bộ nhớ, chỉ mục" (12).
- **Ghi chú diễn giả:** mỗi mục tiêu gắn mạch và bài tập theo mục 7: mục tiêu 1 ở mạch 2 và Bài tập 13.2, 13.7; mục tiêu 2 ở mạch 3 và Bài tập 13.3, 13.6, 13.8; mục tiêu 3 ở mạch 4 (kèm chi phí) và Bài tập 13.4, 13.9(a); mục tiêu 4 ở mạch 5 và Bài tập 13.5, 13.9; mục tiêu 5 ở mạch 6, theo kích thước, bộ nhớ và chỉ mục sẵn có, và Bài tập 13.9(d), 13.14.
- **Quyết định:** thêm; dạng ngắn của `outline.md` §3.1; mục tiêu 5 giữ đủ ba yếu tố "kích thước, bộ nhớ, chỉ mục", đúng 12 âm tiết.
- **Số đếm:** khoảng 47 ≤ 60. **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả năm.

#### `lec13-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`: "Mở đầu"; "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ"; "Khối đệm cho mỗi đoạn và chọn thay thế"; "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối"; "Kết nối dùng chỉ mục, trộn, băm và băm lai"; "Tổng kết"; "Bài tập trên lớp". Không có dòng "Đọc trước:" (ghi chú diễn giả).
- **Quyết định:** thêm; tên mạch 5 dạng ngắn (`outline.md` R10) vì tên đủ của ghi chú đẩy trang quá 60 (mục 12).
- **Số đếm:** khoảng 54 (trần 60).  **note-topic-id:** —. **Mục tiêu:** —.

#### `lec13-s01-05` — Vấn đề trung tâm

- **Mục đích:** nêu câu hỏi trung tâm của ghi chú dưới dạng bài toán dữ liệu lớn: dữ liệu, đầu ra, giới hạn bộ nhớ (NT11, NT-DSFA-5).
- **Việc của sinh viên:** ước đoán một con số trước khi học.
- **Mặt trang (v7, khớp deck):**
  - "**Câu hỏi:** bộ nhớ $M=3$ hay 25 khối: sắp một bảng, ghép hai bảng theo `ID` tốn mấy lần truyền, định vị?"
  - bảng `Bảng | Bản ghi | Mỗi khối ($f_r$) | Khối ($b_r$)`: sinh viên (`student`) | 5 000 | 50 | 100; đăng ký học (`takes`) | 10 000 | 25 | 400
- **Ghi chú diễn giả:** câu trả lời theo mạch, chỉ ở đây: mạch 2: sắp xếp–trộn đọc ghi mỗi khối $2p+1$ lần, 25 752 ms với $M=3$, 1 848 ms với $M=25$; mạch 3: lô $b_b=5$ còn 1 288 ms; mạch 4: kết nối theo khối quét bảng đăng ký học $\lceil100/(M-2)\rceil$ lần, 4 810 ms với $M=3$, 298 ms với $M=20$; mạch 5: chỉ mục, thứ tự hay phép so bằng cho cách nhanh hơn trong từng trường hợp; mạch 6: chọn theo kích thước, bộ nhớ, chỉ mục. Nguồn: ghi chú, đoạn mở đầu, §1.
- **Sửa v6:** D1-1: tiêu đề cột "Mỗi khối ($f_r$)", "Khối ($b_r$)".
- **Sửa v7:** Câu hỏi đưa lên đầu hộp, rút gọn (LINE20).
- **Quyết định:** thêm; đặt ngay sau "Nội dung" theo khung NT11 mặc định (NT-DSFA-15), khác Bài 12 (mục 12).
- **Số đếm:** 35 (`deck_lint`, v7, trước 36; trần 40). **note-topic-id:** mở đầu ghi chú. **Mục tiêu:** —.

#### `lec13-s01-06` — Bài toán: sắp xếp ngoài bộ nhớ (external sorting)

- **Mạch / bước:** mạch 1, bước 1 của bài toán sắp xếp.
- **Mục đích:** phát biểu bộ nhớ của phép toán và bài toán sắp xếp ngoài với đầu vào, đầu ra, mô hình chi phí.
- **Việc của sinh viên:** đọc ba dòng; tính tỉ lệ bảng giữ được khi $M=3$.
- **Đối tượng trung tâm:** bài toán (Đ 13.1, Đ 13.2).
- **Dữ kiện, ký hiệu kế thừa:** $b_r=400$, $t_T$, $t_S$ từ `s01-02`.
- **Kiến thức đầu vào:** Đ 12.3; Bài 01 (bộ nhớ $M$ khối).
- **Sản phẩm; bằng chứng:** nêu đúng đầu vào, đầu ra; ở `s01-07` nhận ra $M<b_r$.
- **Mặt trang:**
  - "**Đầu vào:** $r$ trên $b_r$ khối; bộ nhớ $M<b_r$ khối."
  - "**Đầu ra:** $r$ theo $A$ không giảm."
  - "**Mô hình:** $b\,t_T+S\,t_S$; dãy khối liền nhau: một lần định vị."
- **Hình:** `sap-xep-vao-ra-slide.svg` (mới, mục 5): cột "đầu vào" 12 ô, mỗi ô một bản ghi (một khối), khung bao 3 ô đầu, nhãn "M = 3"; cột "đầu ra" cùng các bản ghi đã sắp, nhãn "ra: chuyển thẳng".
- **Ghi chú diễn giả:** $M$ tính cả khối vào và khối ra. "bộ nhớ của phép toán" là $M$ khối được cấp, phần còn lại ghi ra đĩa; không tính lần ghi kết quả cuối, vì kết quả chuyển thẳng cho phép toán kế. Với $M=3$, phép toán giữ $3/400=0{,}75\%$ bảng đăng ký học; với $M=25$, giữ $6{,}25\%$. Đầu ra phát ra tuần tự cho phép toán kế tiếp hay ghi ra khối liền nhau. Mô hình đếm một lần định vị cho mỗi lần đọc hay ghi rời một khối, hay một lô khối liền nhau; đọc trọn một đoạn liền một mạch tốn một lần định vị. Lần ghi kết quả cuối không tính vì kết quả có thể chuyển thẳng cho phép toán kế. Nguồn: ghi chú Đ 13.1, Đ 13.2, đoạn "Mô hình đếm lần định vị"; DSC §15.4, tr. 701.
- **Sửa v6:** D1-4: mặt trang giữ nguyên; hình H1 (nhãn "A: chữ, rồi số", "chuyển thẳng", "không ghi đĩa"); `alt` theo `<desc>` mới; ghi chú diễn giả thêm câu về khóa (chữ cái, số) và lượt cuối chuyển thẳng.
- **Quyết định:** thêm; NT31 cho công thức $b\,t_T+S\,t_S$ (nhãn, thay số, "Trực quan.") đặt ở `s01-08`, nơi có số của VD 13.2, để trang này dưới trần.
- **Số đếm:** 30 (`deck_lint`, v6, trước 30; trần 30). **note-topic-id:** `lec-13-topic-02`, `-03`. **Mục tiêu:** 1.

#### `lec13-s01-07` — Ví dụ: sắp bảng đăng ký học qua chỉ mục, câu hỏi

- **Mạch / bước:** mạch 1, bước 2 của bài toán sắp xếp; câu hỏi của mạch (NT33).
- **Mục đích:** cho sinh viên đoán chi phí của cách dùng sẵn công cụ Bài 12; lộ hiểu nhầm "chỉ mục cho sẵn thứ tự nên rẻ".
- **Việc của sinh viên:** chọn một phương án.
- **Đối tượng trung tâm:** B+-Tree không phân cụm trên `ID` và 400 khối theo thứ tự chèn.
- **Kiến thức đầu vào:** `s01-06`; B+-Tree (Bài 12).
- **Sản phẩm; bằng chứng:** câu trả lời có lý do, kiểm ở `s01-08`.
- **Mặt trang (v7, khớp deck):**
  - "`ID` có B+-Tree không phân cụm (nonclustering index)."
  - "400 khối theo thứ tự chèn."
  - "**Câu hỏi:** đọc theo thứ tự lá: mấy lần định vị, 4, 400 hay $10\,000$?"
- **Hình:** `sap-qua-chi-muc-slide.svg` (mục 5): tám mã `ID` tăng dần ở hàng lá, mũi tên tới các khối rải rác, cắt chéo nhau; nhãn "thứ tự lá", "khối rải rác", "cao 4" cạnh cây, "lá: ở bộ đệm" trên hàng lá; không ghi số lần định vị.
- **Ghi chú diễn giả:** các nút lá đã ở bộ đệm. Đọc bản ghi theo thứ tự lá; B+-Tree trên `ID` của bảng đăng ký học. Bảng có 10 000 bản ghi trên 400 khối, lưu theo thứ tự chèn; lá đã ở bộ đệm. Phương án sai và hiểu nhầm: 4 (lẫn số lần định vị với chiều cao $h_i$ của cây), 400 (coi các bản ghi cùng khối được đọc liền nhau, như khi tệp phân cụm). Đi qua các lá từ trái sang phải cho các con trỏ theo `ID` tăng dần; với chỉ mục không phân cụm, hai con trỏ kề nhau thường trỏ tới hai khối khác nhau. Nguồn: ghi chú §1.2, VD 13.2.
- **Sửa v7:** `alt` theo `<desc>` của hình H mới.
- **Quyết định:** thêm; câu hỏi của mạch 1 theo `outline.md` §14.
- **Số đếm:** 29 (`deck_lint`, v7, trước 29; trần 30). **note-topic-id:** `lec-13-topic-03`. **Mục tiêu:** 1.

#### `lec13-s01-08` — Ví dụ: sắp bảng đăng ký học qua chỉ mục, lời giải

- **Mạch / bước:** mạch 1, bước 2; lời giải câu hỏi của mạch; công thức trung tâm của mô hình chi phí (NT31).
- **Mục đích:** tách thời gian thành phần truyền và phần định vị; cho thấy mỗi bản ghi một lần định vị.
- **Việc của sinh viên:** điền $b$, $S$ cho hai cách đọc và so.
- **Đối tượng trung tâm:** $b\,t_T+S\,t_S$ với hai bộ số.
- **Dữ kiện kế thừa:** `s01-07`; $t_T$, $t_S$ (`s01-02`).
- **Sản phẩm; bằng chứng:** hai dòng thay số đúng; giải thích được hệ số khoảng 932.
- **Mặt trang (v10, khớp deck):**
  - "**Lời giải:** $10\,000$ lần truyền, $10\,000$ lần định vị."
  - "**Trực quan.** Khối liền: một lần định vị."
  - $$\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$$
  - chú giải `.formula-legend`: "(1) truyền · (2) định vị"
  - $$10\,000\,(t_S+t_T)=41\,000\ \text{ms}$$
  - "qua chỉ mục: $\tA{10\,000\cdot0{,}1}+\tB{10\,000\cdot4}=41\,000\ \text{ms}$"
  - "quét: $\tA{400\cdot0{,}1}+\tB{1\cdot4}=44\ \text{ms}$"
- **Hình:** `sap-qua-chi-muc-thoi-gian-slide.svg` (sửa, v4): trục tuyến tính; thanh "qua chỉ mục" chồng hai phần "định vị 40 000" (`term-b`) và "truyền 1 000" (`term-a`); thanh "quét, chưa sắp" vẽ tối thiểu 2 px, nhãn "44 ms"; nhãn "932 lần" giữa hai thanh.
- **Ghi chú diễn giả:** hàng "một lượt quét" đọc bảng chưa sắp theo thứ tự lưu. Mỗi con trỏ dẫn tới một khối ở vị trí mới, nên mỗi bản ghi một lần định vị. Đọc theo chỉ mục chậm hơn một lượt quét $41\,000/44\approx932$ lần. Nếu bảng lưu phân cụm theo `ID`, đọc theo thứ tự lá là một lượt quét 44 ms (câu tự kiểm tra 1 của §1). Bài toán đòi đầu ra theo thứ tự trên khối liền nhau; chỉ mục chỉ cho thứ tự logic. Nguồn: ghi chú VD 13.2; DSC §15.4, tr. 701.
- **Sửa v6:** D1-7, D1-8, D1-9: Lời giải thêm "mỗi bản ghi một lần định vị"; bảng hai hàng thay bằng hai dòng thay số giữ `\tA`, `\tB` (điều phối viên duyệt); "ms" vào trong công thức, nhãn "quét:", "Trực quan." rút gọn để giữ trần 30; hình H2; ghi chú diễn giả thêm câu "mốc dưới".
- **Sửa v7:** Lời giải nêu lý do: mỗi con trỏ tới một khối mới.
- **Sửa v8:** F1-1: thêm $10\,000\,(t_S+t_T)=41\,000$ ms dưới công thức chi phí ở cột phải (bản đủ có ·4,1 tràn cột, bỏ bước giữa).
- **Sửa v10:** Lời giải "$10\,000$ lần truyền, $10\,000$ lần định vị" (VD 13.2).
- **Quyết định:** thêm; công thức NT31 đặt ở đây vì dòng thay số là chính lời giải.
- **Số đếm:** 28 (`deck_lint`, v10, trước 29; trần 30). **note-topic-id:** `lec-13-topic-03`. **Mục tiêu:** 1.

#### `lec13-s01-09` — Bài toán: kết nối hai quan hệ

- **Mạch / bước:** mạch 1, bước 1 và 2 của bài toán kết nối.
- **Mục đích:** phát biểu bài toán kết nối và cho một ví dụ tính tay.
- **Việc của sinh viên:** tìm năm bản ghi ghép trên hai quan hệ nhỏ.
- **Đối tượng trung tâm:** $r\bowtie_\theta s$ trên $r$ (7 bản ghi), $s$ (5 bản ghi).
- **Kiến thức đầu vào:** quan hệ, bản ghi (Bài 12).
- **Sản phẩm; bằng chứng:** năm bản ghi ghép; chỉ ra f7, q6, cL không ghép.
- **Mặt trang (v7, khớp deck):**
  - "**Đầu vào:** $r$, $s$, điều kiện $\theta$ trên mỗi cặp, bộ nhớ $M$."
  - "**Đầu ra:** kết nối (join) $r\bowtie_\theta s$: mọi $t_r\cdot t_s$ thỏa $\theta$."
  - "Kết nối tự nhiên (natural join): $r.A=s.A$."
- **Hình:** `ket-noi-hai-quan-he-slide.svg`: hai cột, năm đường nối, ba bản ghi xám "không ghép".
- **Ghi chú diễn giả:** $\theta$ là điều kiện kết nối, $M$ là bộ nhớ của phép toán. $\theta$ có dạng $r.A=s.A$ là kết nối bằng; kết nối tự nhiên là kết nối bằng trên mọi thuộc tính chung, mỗi thuộc tính chung giữ một lần. Năm bản ghi: (a, 3, A), (b, 1, G), (d, 8, N), (d, 13, N), (m, 5, B). Chi phí đo như bài toán sắp xếp và không tính lần ghi kết quả. Bài 01 gọi phép toán này là phép nối. Nguồn: ghi chú Đ 13.3, VD 13.3; DSC Hình 15.8, tr. 710.
- **Sửa v6:** D1-10: Đầu vào "điều kiện $\theta$ trên mỗi cặp"; bỏ nhãn "Ví dụ."; hình H3.
- **Sửa v7:** `alt` theo `<desc>` của hình mới.
- **Quyết định:** thêm; "kết nối bằng (equi-join)" lên mặt trang lần đầu ở `s04-01`, nơi tính chất phép so bằng được dùng (mục 3 ghi `s01-09` là trang của "kết nối", "kết nối tự nhiên").
- **Số đếm:** 30 (`deck_lint`, v7, trước 30; trần 30). **note-topic-id:** `lec-13-topic-04`. **Mục tiêu:** 3.

#### `lec13-s01-10` — Thuật toán: vòng lặp lồng, mỗi $t_r$ quét cả $s$

- **Mạch / bước:** mạch 1, bước 2 của bài toán kết nối: cách làm thô làm mốc (quyết định của tác giả).
- **Mục đích:** viết cách xét mọi cặp và đếm chi phí của nó trên hai bảng mẫu.
- **Việc của sinh viên:** thay số vào $n_r\,b_s+b_r$ cho hai cách đặt quan hệ ngoài.
- **Đối tượng trung tâm:** VÒNG-LẶP-LỒNG và bảng chi phí ba hàng.
- **Dữ kiện kế thừa:** hai bảng mẫu (`s01-05`); $t_T$, $t_S$ (`s01-02`).
- **Sản phẩm; bằng chứng:** hai dòng chi phí đúng; giải thích vì sao đổi vai giảm truyền nhưng tăng định vị.
- **Mặt trang (v10, khớp deck):**
  - "**Giả thiết:** xấu nhất, $M=3$."

```
VÒNG-LẶP-LỒNG(r, s, θ)  ▷ kết nối vòng lặp lồng (nested-loop join)
  với mỗi khối của r: định vị, đọc   ▷ (4), (2)
    với mỗi tᵣ trong khối:           ▷ r: quan hệ ngoài (outer relation)
      định vị về đầu s; đọc từng khối ▷ (3), (1)
      với mỗi tₛ của s:              ▷ s: quan hệ trong (inner relation)
        nếu θ(tᵣ, tₛ): thêm tᵣ·tₛ vào khối ra
          ▷ θ tùy ý: xét mọi cặp, mỗi cặp một lần
```

  - $$\underbrace{n_r\,b_s}_{(1)}+\underbrace{b_r}_{(2)}\qquad\underbrace{n_r}_{(3)}+\underbrace{b_r}_{(4)}$$
  - chú giải `.formula-legend`: "truyền: (1) quét $s$ · (2) đọc $r$ / định vị: (3) mỗi lần quét · (4) về $r$"
  - bảng `Ngoài | Truyền | Định vị | ms`: sinh viên | 2 000 100 | 5 100 | 220 410; đăng ký học | 1 000 400 | 10 400 | 141 640; tốt nhất: $s$ vừa $M$, đọc liền | 500 | 2 | 58
  - $$n_r\,b_s:\ 5\,000\cdot400\ >\ 10\,000\cdot100$$
- **Ghi chú diễn giả:** Hai bảng mẫu ghép theo $\theta$: `takes.ID = student.ID`. Ý tưởng: mỗi $t_r$ quét cả $s$, nên xét mọi cặp. Xấu nhất: $n_r\,b_s+b_r$ lần truyền, $n_r+b_r$ lần định vị; tốt nhất, $s$ vừa bộ nhớ: $b_r+b_s$ lần truyền, 2 lần định vị (TL 13.4). Khi quan hệ trong vừa bộ nhớ, mỗi quan hệ chỉ đọc một lần: 500 lần truyền, 2 lần định vị, 58 ms. Mỗi lần quét $s$ tốn một lần định vị, mỗi khối của $r$ cũng vậy vì đầu đọc vừa rời khỏi $s$. Đặt bảng đăng ký học ngoài: số hạng chính $n_r b_s$ là $10\,000\cdot100=10^6$, nhỏ hơn $5\,000\cdot400=2\cdot10^6$, nhưng số lần định vị $n_r+b_r$ tăng theo $n_r$. Cách tốt hơn vẫn chậm hơn trường hợp tốt nhất $141\,640/58\approx2\,442$ lần. Nguồn: ghi chú TL 13.4, VD 13.4; DSC §15.5.1, tr. 704–705.
- **Mật độ trang listing:** một cột 5 dòng; chữ ngoài `<pre>` khoảng 38.
- **Sửa v6:** D1-12, D1-13: Giả thiết "xấu nhất, $M=3$"; hàng "tốt nhất: $s$ vừa bộ nhớ"; lớp `jn-nowrap` (cột số không xuống dòng); cột ms chỉ ghi kết quả, phép cộng xuống ghi chú diễn giả để bảng vừa cột phải không ngắt số; ghi chú diễn giả thêm câu xấu nhất / tốt nhất.
- **Sửa v7:** Listing mới có lý do ở chú thích `▷`: (1)–(4) của công thức chi phí, quan hệ ngoài/trong, mỗi cặp xét một lần.
- **Sửa v9:** G1-1: chú thích "▷ θ tùy ý: xét mọi cặp, mỗi cặp một lần" ở dòng riêng (dòng cuối đã chạm bề rộng 1224).
- **Sửa v10:** ô tốt nhất "$s$ vừa $M$, đọc liền"; công thức $n_r\,b_s$: $5\,000\cdot400>10\,000\cdot100$ dưới bảng. Dòng chú thích cuối của mã gộp lên dòng "nếu θ": "▷ θ tùy ý: xét mỗi cặp một lần" (bù chiều cao).
- **Quyết định:** thêm; listing và bảng chung một trang vì listing chỉ 5 dòng. v5 (R1-2): công thức đủ hai phần, bốn nhãn; ô ms tách truyền + định vị; hàng tốt nhất trở lại; thuật ngữ vào chú thích `▷` của listing; tiêu đề không tiếng Anh. v4: công thức có nhãn (NT31) và dòng giả thiết trở lại mặt trang, ý tưởng lên tiêu đề; hàng "tốt nhất: $s$ vừa bộ nhớ" (500, 2, 58 ms) xuống ghi chú diễn giả để giữ trần.
- **Số đếm:** 36 (`deck_lint`, v10, trước 36; trần 40). **note-topic-id:** `lec-13-topic-04`. **Mục tiêu:** 3, 4.

#### `lec13-s01-11` — Ứng dụng của sắp xếp ngoài và kết nối

- **Mạch / bước:** mạch 1, bước 3 của cả hai bài toán.
- **Mục đích:** cho thấy hai phép toán chạy trong hệ thống thật, mỗi hàng một nguồn.
- **Việc của sinh viên:** đọc bảng; nêu một truy vấn SQL cần sắp và một truy vấn cần kết nối.
- **Đối tượng trung tâm:** bảng `Hệ thống | Sắp xếp ngoài | Kết nối`.
- **Mặt trang (v9, khớp deck):**
  - bảng `Hệ thống | Cần | Thuật toán`: PostgreSQL | ORDER BY vượt bộ nhớ | sắp ngoài; Hadoop | trước Reduce | sắp ngoài; bộ thực thi truy vấn | mọi phép kết nối | chọn theo chi phí
  - "**Kết luận:** đọc khối liền nhau, ít lần."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** Hai cách thô trả giá theo từng bản ghi; cách nhanh đọc mỗi khối ít lần, theo dãy khối liền nhau. Hệ quản trị cơ sở dữ liệu dùng sắp xếp ngoài cho `ORDER BY`, `DISTINCT`, `GROUP BY` và nạp hàng loạt B+-Tree. Bộ thực thi truy vấn chọn cho mỗi phép kết nối một thuật toán theo chi phí ước lượng bằng số lần truyền và số lần định vị. PostgreSQL 19 có vòng lặp lồng, trộn, băm; `work_mem` mặc định 4 MB. MySQL từ 8.0.20 dùng kết nối băm thay kết nối vòng lặp lồng theo khối. Spark SQL 4.3.0 gửi bảng dưới 10 MB tới mọi máy và băm tại chỗ. MapReduce lấy thuộc tính chung làm khóa. Nguồn từng hàng: DSC §15.1–15.2, tr. 690–692; §15.4, tr. 701; §15.6, tr. 719–723; §14.4.4, tr. 653–654; tài liệu PostgreSQL 19, §19.4.1, §51.5.1, mã nguồn `tuplesort.c`; tài liệu MySQL 8.0, §10.2.1.7 và "Hash Join Optimization"; tài liệu Spark SQL 4.3.0, "Performance Tuning"; Leskovec và cộng sự 2020, §2.2, tr. 25; §2.3.7, tr. 37; tài liệu Hadoop MapReduce.
- **Sửa v7:** Hàng Hadoop thay MySQL; câu MySQL 8.0.18/8.0.20 vào ghi chú diễn giả; nguồn thêm Hadoop.
- **Sửa v8:** F1-6: `ORDER&nbsp;BY`.
- **Sửa v9:** G1-2: ORDER BY chữ thường, bỏ `<code>`.
- **Quyết định:** thêm; v5 (R1-3): hàng bộ thực thi truy vấn (ghi chú dòng 205) thay hàng Spark SQL, hàng MapReduce xuống ghi chú diễn giả, thêm dòng Kết luận, để trang ≤ 40; hai danh sách ứng dụng của ghi chú (§1.2, §1.3) gộp một bảng như Bài 12 `s01-10`, để mạch 1 còn 11 trang (mục 12).
- **Số đếm:** 39 (`deck_lint`, v9, trước 39; trần 40). **note-topic-id:** `lec-13-topic-03`, `-04`. **Mục tiêu:** 5.

### Mạch 2 — Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ (`#/2`, 13 trang, 25 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán sắp xếp: định nghĩa và tính chất (`s02-01`, `s02-02`), ý tưởng (`s02-03`), listing SẮP-XẾP-NGOÀI (`s02-04`) rồi chạy tay các lượt ▶ (`s02-05`), listing TRỘN-NHIỀU-ĐƯỜNG (`s02-06`) rồi chạy tay trộn nhóm đầu ▶ (`s02-07`), cài đặt (`s02-08`), bất biến (`s02-09`), chi phí (`s02-10`, `s02-11`), bài tập (`s02-12`). Không có cải tiến trong mạch này (cải tiến ở mạch 3).

#### `lec13-s02-00` — Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." trong `span.strand-number`; `h2` "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ"; `p.strand-lead` "Sắp một bảng lớn hơn bộ nhớ bằng các đoạn đã sắp và vài lượt trộn, đếm được mọi lần đọc ghi." (22 âm tiết ≤ 25); `p.strand-keys` "đoạn đã sắp · trộn nhiều đường · lượt trộn · bất biến · chi phí".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** mạch 1 để lại con số: sắp bảng đăng ký học qua chỉ mục tốn 41 000 ms vì mỗi bản ghi một lần định vị. Sắp xếp–trộn ngoài bộ nhớ chỉ đọc khối liền nhau; ở đây chứng minh nó đúng và đếm chi phí; mạch 3 dùng hai số 1 848 ms và 8 lượt của nó.
- **Quyết định:** thêm. **Số đếm:** 0 (trang tiêu đề). **note-topic-id:** `lec-13-topic-05`. **Mục tiêu:** 1.

#### `lec13-s02-01` — Đoạn đã sắp và trộn $K$ đường

- **Mạch / bước:** mạch 2, bước 4, phần định nghĩa (đứng trước tính chất từ v5, R2-5), kèm ví dụ và phi ví dụ.
- **Mục đích:** định nghĩa ba đối tượng của thuật toán trên mười hai bản ghi.
- **Việc của sinh viên:** kiểm một dãy có là đoạn đã sắp không; giải thích vì sao phi ví dụ cho dãy sai thứ tự.
- **Đối tượng trung tâm:** bảng `Khái niệm | Trên mười hai bản ghi` ba hàng.
- **Dữ kiện kế thừa:** mười hai bản ghi chữ–số (`s02-05` dùng lại).
- **Sản phẩm; bằng chứng:** chỉ ra c33 ra trước b14 trong phi ví dụ.
- **Mặt trang (v7, khớp deck):**
  - "**Nhắc lại:** $r$ có $b_r$ khối, $M<b_r$; sắp theo $A$."
  - bảng không hàng tiêu đề: đoạn đã sắp (run) | sắp theo $A$, khối liền | [a19, d31, g24]; trộn $K$ đường ($K$-way merge) | $K$ đoạn thành 1 | 2 đoạn thành 1; lượt trộn (merge pass) | trộn mọi nhóm $K$ đoạn | 4 đoạn thành 2
- **Hình:** không.
- **Ghi chú diễn giả:** phi ví dụ: trộn hai nhóm chưa sắp [g24, a19, d31] và [c33, b14, e16] cho c33 trước b14, vì điều kiện "mỗi đoạn đã sắp" bị vi phạm. Ví dụ trộn hai đường: [a19, d31, g24] và [b14, c33, e16] cho [a19, b14, c33, d31, e16, g24]. Mỗi lượt trộn đọc mỗi khối của quan hệ một lần; nhóm cuối của một lượt có thể ít hơn $K$ đoạn. Phi ví dụ vi phạm điều kiện "theo $A$ không giảm": phép trộn chỉ so bản ghi đầu của mỗi dãy, nên dãy đầu vào chưa sắp cho kết quả chưa sắp: c33, b14, e16, g24, a19, d31. Nguồn: ghi chú Đ 13.5, ví dụ và phi ví dụ sau Đ 13.5; DSC §15.4.1, tr. 702.
- **Sửa v7:** Dòng "Nhắc lại" nêu giả thiết $M<b_r$ và đích sắp theo $A$.
- **Quyết định:** thêm.
- **Số đếm:** 39 (`deck_lint`, v7, trước 29; trần 40). **note-topic-id:** `lec-13-topic-05`. **Mục tiêu:** 1.

#### `lec13-s02-02` — Bốn tính chất của bài toán sắp xếp ngoài

- **Mạch / bước:** mạch 2, bước 4, phần tính chất (dùng "đoạn", $D$, $K$ của `s02-01`).
- **Mục đích:** nêu bốn tính chất của bài toán và thiết bị mà thuật toán khai thác, mỗi tính chất kèm một con số hay một lý do.
- **Việc của sinh viên:** nối mỗi tính chất với một bước sẽ thấy ở listing.
- **Đối tượng trung tâm:** bảng `Tính chất | Hệ quả` bốn hàng.
- **Dữ kiện kế thừa:** 44 ms và 1 640 ms (Bài 12, VD 12.3; `s01-08`).
- **Sản phẩm; bằng chứng:** ở `s02-04` chỉ đúng dòng listing dùng mỗi tính chất.
- **Mặt trang (v8, khớp deck):**
  - bảng không hàng tiêu đề: khối liền rẻ hơn | 400 khối liền: 44 ms; rải rác: $400\cdot(t_S+t_T)=400\cdot4{,}1=1\,640$ ms; sắp được $M$ khối | đoạn đầu: sắp trong bộ nhớ; trộn chỉ cần đầu dãy | một khối mỗi dãy; trộn $K$ đoạn: số đoạn chia cho $K$ | số lượt cỡ $\log_K D$, $D$: số đoạn đầu
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** tính chất 1: khối liền nhau rẻ hơn khối rải rác; tính chất 2: sắp $M$ khối trong bộ nhớ không tốn I/O; tính chất 3: trộn $K$ dãy đã sắp chỉ cần bản ghi đầu của mỗi dãy, nên mỗi dãy một khối bộ nhớ; tính chất 4: mỗi lần trộn $K$ dãy thành một. Tính chất 1 cho lý do đọc theo khối liền nhau thay cho theo chỉ mục; tính chất 2 cho bước *tạo đoạn*; tính chất 3 cho bộ nhớ của TRỘN-NHIỀU-ĐƯỜNG (một khối đệm mỗi đoạn); tính chất 4 cho số lượt. Tính chất 3 là ý của Mệnh đề 12.41: một cấu trúc heap giữ phần tử nhỏ nhất chưa lấy của mỗi danh sách. Nguồn: ghi chú §2.1.
- **Sửa v6:** D2-3: hàng 1 ghi phép tính $400\cdot4{,}1=1\,640$; hàng 4 "số đoạn chia cho $K$", "$D$: số đoạn đầu".
- **Sửa v7:** Ô "đoạn đầu: sắp trong bộ nhớ".
- **Sửa v8:** F2-1: ô rải rác ghi $400\cdot(t_S+t_T)=400\cdot4{,}1$.
- **Quyết định:** thêm.
- **Số đếm:** 40 (`deck_lint`, v8, trước 40; trần 40). **note-topic-id:** `lec-13-topic-05`. **Mục tiêu:** 1.

#### `lec13-s02-03` — Tạo đoạn $M$ khối, rồi trộn $M-1$ đoạn một lúc

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng; tiêu đề dạng câu 12 âm tiết).
- **Mục đích:** nêu ý tưởng bằng so sánh với sắp xếp trộn trong bộ nhớ; đặt công thức số lượt.
- **Việc của sinh viên:** tính $D$ và $p$ cho bảng đăng ký học với $M=3$; số lượt của mười hai bản ghi để dành cho câu hỏi ở `s02-05`.
- **Đối tượng trung tâm:** bộ nhớ $M$ khối khi trộn và $p=\lceil\log_{M-1}D\rceil$.
- **Dữ kiện kế thừa:** bốn tính chất (`s02-02`); $b_r=400$.
- **Kiến thức đầu vào:** sắp xếp trộn (CTDL).
- **Sản phẩm; bằng chứng:** $D=134$, $p=8$ (v4 bỏ dòng $D=4$, $p=2$: lộ lời giải câu hỏi `s02-05`, NT33).
- **Mặt trang (v8, khớp deck):**
  - $$\tC{p}=\bigl\lceil\log_{M-1}\underbrace{D}_{(1)}\bigr\rceil,\qquad D=\lceil b_r/M\rceil$$
  - chú giải `.formula-legend`: "(1) số đoạn ban đầu · $p$: số lượt trộn, kể cả lượt cuối"
  - $$b_r=400,\ M=3:\quad D=134,\ \tC p=8$$
  - "**Trực quan.** Như sắp xếp trộn: mỗi lượt chia số đoạn cho $M-1$."
- **Hình:** `bo-nho-tron-slide.svg`: $M-1$ khối vào nối với các đoạn trên đĩa, một khối ra nối với đoạn mới; ngoặc "K = M − 1".
- **Ghi chú diễn giả:** sắp xếp trộn trong bộ nhớ bắt đầu từ đoạn một phần tử và trộn hai đoạn một lúc; ở đây đoạn đầu dài $M$ khối vì $M$ khối sắp được trong bộ nhớ, đoạn nằm trên đĩa, và bộ nhớ có $M-1$ khối vào cộng một khối ra. Bổ đề 13.7: sau lượt $j$ còn $\lceil D/K^j\rceil$ đoạn, chứng minh bằng quy nạp với $\lceil\lceil x\rceil/K\rceil=\lceil x/K\rceil$. $2^7=128<134\le256=2^8$ nên $p=8$. Nguồn: ghi chú §2.2, BĐ 13.7, MĐ 13.6 (hình bộ nhớ).
- **Sửa v6:** D2-4: mặt trang giữ nguyên; hình H4 (thang 134 → 1, 8 lượt); `alt` theo `<desc>`.
- **Sửa v7:** Hình `bo-nho-tron-slide.svg` (1200×440) lên lớp `jn-h310`, chữ trong hình ≈ 22 px ở 1600×900; câu "Như sắp xếp trộn…" gộp vào dòng Trực quan để có chỗ.
- **Sửa v8:** F2-3: chú giải thêm "$p$: số lượt trộn, kể cả lượt cuối"; dòng Trực quan rút "Như sắp xếp trộn: …" để giữ trần 30; hình H30 vẽ lại, `alt` theo `<desc>`.
- **Quyết định:** thêm; tên tiếng Anh "external sort–merge" lên mặt trang ở `s02-04` để trang này dưới trần 30.
- **Số đếm:** 26 (`deck_lint`, v8, trước 23; trần 30). **note-topic-id:** `lec-13-topic-06`. **Mục tiêu:** 1.

#### `lec13-s02-04` — Thuật toán: sắp xếp–trộn ngoài bộ nhớ

- **Mạch / bước:** mạch 2, bước 6 (listing, phần điều khiển).
- **Mục đích:** viết đủ bước của thủ tục chính và hai thủ tục con; nhãn bước trùng ghi chú.
- **Việc của sinh viên:** đọc listing; chỉ ra dòng dùng tính chất 2 (sắp trong bộ nhớ) và dòng dùng tính chất 4 (vòng lặp lượt).
- **Đối tượng trung tâm:** SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN.
- **Sản phẩm; bằng chứng:** chạy được ba nhãn *tạo đoạn*, *lượt trộn j*, *lượt cuối* ở `s02-05`.
- **Mặt trang (v8, khớp deck):**
  - "Sắp xếp–trộn ngoài bộ nhớ (external sort–merge); **Đầu vào:** $r$, $M\ge3$; **Đầu ra:** $r$ theo $A$."

```
SẮP-XẾP-NGOÀI(r, M)
  nếu bᵣ ≤ M: sắp r trong bộ nhớ; dừng
  K ← M − 1; L ← TẠO-ĐOẠN(r, M) ▷ tạo đoạn
  trong khi L có hơn K đoạn:
    L ← MỘT-LƯỢT-TRỘN(L, K)   ▷ lượt trộn j
  TRỘN-NHIỀU-ĐƯỜNG(L)         ▷ lượt cuối:
    ▷ chuyển thẳng ra, không ghi đĩa

TẠO-ĐOẠN(r, M)
  L ← dãy rỗng
  lặp tới khi đọc hết r:
    đọc M khối kế tiếp (hay phần còn lại)
    sắp theo A; ghi liền: đoạn mới vào L
  trả L
```


```
MỘT-LƯỢT-TRỘN(L, K)
  L′ ← dãy rỗng
  với mỗi nhóm K đoạn liền nhau của L
      (nhóm cuối có thể ít hơn K):
    đoạn mới ← TRỘN-NHIỀU-ĐƯỜNG(nhóm)
      ▷ nhỏ nhất trong các đầu đoạn
    thêm đoạn mới vào L′
  trả L′
```

- **Mật độ trang listing:** cột trái 14 dòng (6 + dòng trống + 7), cột phải 6 dòng; thủ tục dài nhất 7 dòng; chữ ngoài `<pre>` khoảng 16.
- **Ghi chú diễn giả:** $r$ nằm trên $b_r$ khối liền nhau. Trường hợp biên: $b_r\le M$ cho một đoạn, một lần sắp trong bộ nhớ là xong. Lượt cuối không ghi ra đĩa: bản ghi chuyển thẳng cho phép toán kế, khớp đầu ra của bài toán. Dừng: mỗi lượt đưa $D$ đoạn về $\lceil D/K\rceil<D$ đoạn vì $K\ge2$. Nhóm cuối của MỘT-LƯỢT-TRỘN có thể ít hơn $K$ đoạn. Nguồn: ghi chú TL 13.8; DSC §15.4.1, tr. 702–703.
- **Sửa v6:** Vòng chân trang: dòng tên thuật toán gộp với dòng Đầu vào/Đầu ra (một đoạn, tránh PARA2).
- **Sửa v7:** Thêm trường hợp $b_r\le M$; hai dòng TẠO-ĐOẠN gộp để giữ 14 dòng.
- **Sửa v8:** F2-8: dòng lượt cuối thành chú thích `▷`; thêm "▷ nhỏ nhất trong các đầu đoạn" dưới lời gọi TRỘN-NHIỀU-ĐƯỜNG; lề trong khung mã (CSS).
- **Quyết định:** thêm; TRỘN-NHIỀU-ĐƯỜNG tách sang `s02-06` để mỗi cột ≤ 14 dòng; v3 đặt chạy tay các lượt (`s02-05`) ngay sau listing này, trước TRỘN-NHIỀU-ĐƯỜNG (NT-DSFA-14).
- **Số đếm:** 16 (`deck_lint`, v8, trước 16; trần 40). **note-topic-id:** `lec-13-topic-06`. **Mục tiêu:** 1.

#### `lec13-s02-05` — Ví dụ: sắp mười hai bản ghi, các lượt ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay SẮP-XẾP-NGOÀI ngay sau listing); câu hỏi của mạch (NT33).
- **Mục đích:** chạy ba nhãn bước trên mười hai bản ghi; phân biệt số lần trộn và số lượt.
- **Việc của sinh viên:** dự đoán số lượt trước khi bấm; viết bốn đoạn của *tạo đoạn*.
- **Đối tượng trung tâm:** dãy $L$ sau *tạo đoạn*, sau lượt 1, sau lượt cuối.
- **Dữ kiện kế thừa:** mười hai bản ghi (`s02-01`); listing (`s02-04`); công thức $p=\lceil\log_{M-1}D\rceil$ (`s02-03`); $D=4$, $p=2$ tính lại trên mười hai bản ghi.
- **Sản phẩm; bằng chứng:** bốn đoạn, hai đoạn, dãy đã sắp; trả lời đúng 2 lượt.
- **Mặt trang (v8, khớp deck):**
  - "$M=3$, mỗi khối một bản ghi."
  - "**Câu hỏi:** bốn đoạn, $K=2$: mấy lượt trộn kể cả lượt cuối, 1, 2 hay 3?"
  - "**Lời giải:** 2 lượt, $\tC p=\lceil\log_24\rceil$."
- **Hình:** chồng lớp `sap-xep-12-run-0..3.svg` (mục 5); đầu cột bộ đếm có chú giải "truyền · định vị", mỗi lớp ghi bộ đếm cộng dồn.
- **Fragment** (4 lượt):
  1. *tạo đoạn*: lớp 1, bốn đoạn [a19, d31, g24], [b14, c33, e16], [d21, m3, r16], [a14, d7, p2], nhãn "sắp 3 khối", bộ đếm "24 · 8";
  2. *lượt trộn 1*: lớp 2, hai đoạn [a19, b14, c33, d31, e16, g24], [a14, d7, d21, m3, p2, r16], nhãn "trộn 2 đường", bộ đếm "48 · 32";
  3. *lượt cuối*: lớp 3, dãy a14, a19, b14, c33, d7, d21, d31, e16, g24, m3, p2, r16, nhãn "chuyển thẳng ra", bộ đếm "60 · 44";
  4. dòng "**Lời giải:**".
- **Ghi chú diễn giả:** phương án sai: 1 (nghĩ một lần trộn nhận mọi đoạn, quên $K=M-1=2$), 3 (đếm số lần trộn $D-1=3$ thay cho số lượt). Lượt 1 có hai lần trộn hai đường; còn 2 đoạn, không còn hơn $K$, nên lượt cuối trộn chúng mà không ghi ra đĩa. Số đoạn giảm $4\to2\to1$ như Bổ đề 13.7. Nguồn: ghi chú VD 13.5; DSC Hình 15.4, tr. 703.
- **Sửa v6:** D2-6: hình H5 (nhãn phần cộng thêm của bộ đếm); `alt` theo `<desc>`.
- **Sửa v7:** `alt` theo `<desc>` của hình mới.
- **Sửa v8:** H31: `alt` theo `<desc>` mới.
- **Quyết định:** thêm; câu hỏi của mạch 2 là một bước của chạy tay (E9, NT33) thay câu "$M=3$ cần mấy lượt" của `outline.md` §14, vì câu đó là phép thay số ở `s02-03`, `s02-11` (mục 12).
- **Số đếm:** 27 (`deck_lint`, v8, trước 27; trần 30). **note-topic-id:** `lec-13-topic-06`. **Mục tiêu:** 1.

#### `lec13-s02-06` — Thuật toán: trộn nhiều đường

- **Mạch / bước:** mạch 2, bước 6 (listing của thủ tục trộn).
- **Mục đích:** viết TRỘN-NHIỀU-ĐƯỜNG với ba nhãn bước dùng ở chạy tay `s02-07`.
- **Việc của sinh viên:** chỉ ra khi nào một khối được đọc (chỉ khi khối trước của cùng đoạn đã hết).
- **Đối tượng trung tâm:** TRỘN-NHIỀU-ĐƯỜNG và heap.
- **Kiến thức đầu vào:** VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO (`s01-02`).
- **Sản phẩm; bằng chứng:** nêu đúng mệnh đề "mỗi khối đầu vào đọc đúng một lần".
- **Mặt trang (v10, khớp deck):**

```
TRỘN-NHIỀU-ĐƯỜNG(L₁, …, L[q])
  ▷ đoạn đã sắp ⇒ nhỏ nhất ở một đầu đoạn
  với i ← 1..q: đọc khối đầu của Lᵢ
  H ← VUN-HEAP(đầu mỗi Lᵢ)  ▷ H giữ q bản ghi, mỗi đoạn một
  trong khi H khác rỗng:
    (t, i) ← LẤY-ĐỈNH(H)  ▷ O(log(q+1))
    thêm t vào khối ra
    khối ra đầy: ghi ra đĩa (lượt cuối: chuyển thẳng)
    nếu khối đệm của Lᵢ hết, Lᵢ còn khối:
      đọc khối kế của Lᵢ  ▷ nạp khối kế tiếp
    nếu Lᵢ còn bản ghi:
      ĐẨY-VÀO(H, bản ghi kế của Lᵢ)
  ghi khối ra cuối nếu còn bản ghi
  ▷ bộ nhớ q + 1 khối; mỗi khối đọc một lần
```

  - "**Mệnh đề.** $q$ đoạn, $q+1$ khối bộ nhớ:"
  - mục: "đầu ra không giảm: heap giữ bản ghi nhỏ nhất chưa lấy mỗi đoạn;"
  - mục: "mỗi khối đọc một lần, khi khối trước đã hết."
- **Mật độ trang listing:** một cột 12 dòng; chữ ngoài `<pre>` khoảng 37.
- **Ghi chú diễn giả:** heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn còn bản ghi; khi đỉnh thuộc đoạn $i$ được lấy, bản ghi kế của đoạn $i$ được đẩy vào, và vì đoạn $i$ đã sắp, đó là bản ghi nhỏ nhất còn lại của đoạn $i$. Mỗi phần còn lại đã sắp, nên đỉnh heap nhỏ nhất trong mọi bản ghi chưa lấy. Mỗi lần LẤY-ĐỈNH bớt một bản ghi chưa xuất, nên vòng lặp dừng. Nguồn: ghi chú TL 13.8, MĐ 13.6 và chứng minh.
- **Sửa v7:** Chú thích LẤY-ĐỈNH nêu lý do và chi phí $O(\log(q+1))$.
- **Sửa v8:** F2-7: chú thích ý tưởng ở dòng 2, chú thích bộ nhớ ở dòng cuối; gộp dòng LẤY-ĐỈNH và dòng lượt cuối để giữ 14 dòng.
- **Sửa v10:** chú thích "▷ H giữ q bản ghi, mỗi đoạn một".
- **Quyết định:** thêm; dòng "(t, i) ← LẤY-ĐỈNH(H)" viết rõ đoạn $L_i$ của bản ghi lấy ra, như phần tử heap (khóa, chỉ số đoạn, bản ghi) của gói.
- **Số đếm:** 32 (`deck_lint`, v10, trước 32; trần 40). **note-topic-id:** `lec-13-topic-06`. **Mục tiêu:** 1.

#### `lec13-s02-07` — Ví dụ: sắp mười hai bản ghi, trộn nhóm đầu ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay TRỘN-NHIỀU-ĐƯỜNG).
- **Mục đích:** chạy từng lần LẤY-ĐỈNH và ĐẨY-VÀO khi trộn [a19, d31, g24] với [b14, c33, e16].
- **Việc của sinh viên:** dự đoán bản ghi lấy ra và bản ghi đẩy vào kế tiếp.
- **Đối tượng trung tâm:** bảng vết sáu hàng.
- **Dữ kiện kế thừa:** hai đoạn đầu của `s02-05` lượt 1; listing `s02-06`.
- **Sản phẩm; bằng chứng:** sáu hàng đúng; nói được vì sao khối của đoạn 2 chỉ được đọc khi b14 ra.
- **Mặt trang (v10, khớp deck):**
  - $$L_1=[\mathrm{a19},\mathrm{d31},\mathrm{g24}],\quad L_2=[\mathrm{b14},\mathrm{c33},\mathrm{e16}]$$
  - bảng `Heap | Lấy, ghi | Nạp`: — | — | a19 (1), b14 (2); a19 (1), b14 (2) | a19 (1) | d31 (1); b14 (2), d31 (1) | b14 (2) | c33 (2); c33 (2), d31 (1) | c33 (2) | e16 (2); d31 (1), e16 (2) | d31 (1) | g24 (1); e16 (2), g24 (1) | e16 (2) | —; g24 (1) | g24 (1) | —
  - "Đọc 6, ghi 6 xen kẽ: 12 định vị, mô hình xấu nhất."
- **Hình:** không (bảng vết).
- **Fragment** (6 lượt): mỗi lượt một hàng `<tr class="fragment">`, theo nhãn *lấy bản ghi nhỏ nhất* rồi *nạp khối kế tiếp*; ô "Lấy ra" của hàng mới viền đậm.
- **Ghi chú diễn giả:** Hàng 5: đoạn 2 hết; hàng 6: đoạn 1 hết. Cột "Lấy ra" đọc từ trên xuống là đoạn mới [a19, b14, c33, d31, e16, g24]. Mỗi khối một bản ghi, nên mỗi lần lấy một bản ghi làm khối đệm của đoạn đó hết và *nạp khối kế tiếp* đọc đúng một khối; tổng cộng mỗi khối đọc một lần. Nhóm sau trộn [d21, m3, r16] với [a14, d7, p2] thành [a14, d7, d21, m3, p2, r16]. Nguồn: ghi chú VD 13.5, bảng vết.
- **Sửa v7:** Tiêu đề cột "Lấy, ghi"; ô "hết" thành "—"; dòng cuối "Đọc 6, ghi 6: 12 định vị".
- **Sửa v8:** F2-5: dòng cuối "Đọc 6, ghi 6 xen kẽ: 12 định vị, mô hình xấu nhất."; caption thành công thức hiển thị $L_1$, $L_2$.
- **Sửa v10:** bỏ lớp `jn-cell-box` ở bảy ô.
- **Quyết định:** thêm; bỏ cột "Đoạn mới đến lúc này" của ghi chú (lặp lại cột "Lấy ra") để bảng dưới trần 40.
- **Số đếm:** 40 (`deck_lint`, v10, trước 40; trần 40). **note-topic-id:** `lec-13-topic-06`. **Mục tiêu:** 1.

#### `lec13-s02-08` — Cài đặt sắp xếp–trộn ngoài bộ nhớ

- **Mạch / bước:** mạch 2, bước 7 (chỉ các điểm cần lưu ý; mã ở ghi chú §2.3 và gói).
- **Mục đích:** nêu bốn chỗ dễ sai khi cài đặt (v5: "nhóm cuối có thể ít hơn $K$ đoạn" chuyển vào listing `s02-04`).
- **Việc của sinh viên:** chạy `sap_xep_ngoai.py` và đối chiếu số đếm với `s02-10`.
- **Đối tượng trung tâm:** bốn điểm cài đặt.
- **Mặt trang (v7, khớp deck):**
  - mục: "Khóa trùng: heap giữ (khóa, đoạn, bản ghi)."
  - mục: "Đọc, ghi một khối: một lần định vị."
  - mục: "$b_r\le M$: sắp một lần."
  - mục: "Lượt cuối: chuyển thẳng, không ghi đĩa."
- **Ghi chú diễn giả:** chỉ số đoạn đứng giữa để `heapq` không so hai bản ghi; số đếm của gói khớp công thức. `doc_lo`, `ghi_lo` gọi `dinh_vi` cho mỗi lô, kể cả khi lô nằm ngay sau lô trước; khóa trùng thì `heapq` so chỉ số đoạn. Chạy trên mười hai bản ghi, gói đếm 60 lần truyền, 44 lần định vị. `heapq` so bộ theo thứ tự thành phần; nếu bộ chỉ có (khóa, bản ghi), hai khóa bằng nhau buộc Python so hai bản ghi, có thể lỗi khi bản ghi không so được, nên chỉ số đoạn đứng giữa. `doc_ngau_nhien`, `ghi_ngau_nhien` luôn tính một lần định vị, đúng mô hình đếm của mạch 1. `doc_lo`, `ghi_lo` đọc ghi một lô $b_b$ khối; ở đây $b_b=1$. Nguồn: ghi chú §2.3; `dem_khoi.py`, `sap_xep_ngoai.py`.
- **Sửa v7:** Thêm "Lượt cuối: chuyển thẳng, không ghi đĩa."; bỏ dòng "Gói đếm" (trùng `s02-10`, còn ở ghi chú diễn giả).
- **Quyết định:** thêm.
- **Số đếm:** 27 (`deck_lint`, v7, trước 29; trần 40). **note-topic-id:** `lec-13-topic-07`. **Mục tiêu:** 1.

#### `lec13-s02-09` — Tính đúng: sắp xếp–trộn ngoài bộ nhớ

- **Mạch / bước:** mạch 2, bước 8 (bất biến).
- **Mục đích:** chứng minh thuật toán dừng và xuất mọi bản ghi theo thứ tự, mỗi bản ghi một lần.
- **Việc của sinh viên:** kiểm bất biến trên ba cột của hình `s02-05`.
- **Đối tượng trung tâm:** bất biến của dãy $L$.
- **Kiến thức đầu vào:** MĐ 13.6 (`s02-06`), BĐ 13.7 (`s02-03`); bất biến vòng lặp (Mệnh đề 05.19).
- **Sản phẩm; bằng chứng:** nêu đủ ba vế; chỉ ra vế dùng MĐ 13.6.
- **Mặt trang (v10, khớp deck):**
  - "**Bất biến:** các đoạn của $L$ đã sắp, rời nhau, phủ $r$."
  - bảng không hàng tiêu đề: khởi tạo | *tạo đoạn* | sắp từng $M$ khối; duy trì | *lượt j* | đoạn mới sắp, đủ bản ghi; kết thúc | *lượt cuối* | trộn $\le K$ đoạn còn lại: $r$ theo $A$
  - $$K\ge2:\ \lceil D/K\rceil<D;\qquad M=2:\ K=1,\ \lceil D/1\rceil=D$$
- **Ghi chú diễn giả (khoảng 180 âm tiết):** duy trì dùng Mệnh đề 13.6. "phân hoạch" nghĩa là mỗi bản ghi nằm trong đúng một đoạn. Duy trì: Mệnh đề 13.6 cho đoạn mới đã sắp và chứa đúng các bản ghi của nhóm; các nhóm rời nhau, nên các đoạn mới vẫn rời nhau và phủ $r$. Kết thúc: Bổ đề 13.7 cho $\lceil D/K^{p-1}\rceil$ đoạn sau $p-1$ lượt, không quá $K$ và hơn một khi $b_r>M$; *lượt cuối* là một lần TRỘN-NHIỀU-ĐƯỜNG nên dãy ra đã sắp, mỗi bản ghi một lần. Dừng sau $p=\lceil\log_{M-1}D\rceil$ lượt. Trên mười hai bản ghi: bốn đoạn, hai đoạn, một dãy. Nguồn: ghi chú MĐ 13.9 và chứng minh.
- **Sửa v7:** "lượt j"; ô kết thúc nêu vì sao số đoạn giảm.
- **Sửa v8:** F2-12: công thức hiển thị dừng và phi ví dụ $M=2$.
- **Sửa v10:** ô kết thúc "trộn $\le K$ đoạn còn lại: $r$ theo $A$".
- **Quyết định:** thêm; `NOTES150` dự kiến (mục 11).
- **Số đếm:** 38 (`deck_lint`, v10, trước 38; trần 40). **note-topic-id:** `lec-13-topic-08`. **Mục tiêu:** 1.

#### `lec13-s02-10` — Chi phí: sắp xếp–trộn ngoài bộ nhớ

- **Mạch / bước:** mạch 2, bước 8 (chi phí; công thức trung tâm của mạch, NT31 bằng bảng thành phần, NT-DSFA-3).
- **Mục đích:** đếm lần truyền và lần định vị theo từng bước của listing.
- **Việc của sinh viên:** điền từng hàng; thay số cho mười hai bản ghi và so với số đếm của gói.
- **Đối tượng trung tâm:** bảng chi phí ba bước và hàng tổng.
- **Dữ kiện kế thừa:** $p$, $D$ (`s02-03`); 60 và 44 (`s02-08`).
- **Sản phẩm; bằng chứng:** hai công thức tổng; $60$ và $44$.
- **Mặt trang (v7, khớp deck):**
  - "**Mô hình:** $b_r>M$; một khối đệm mỗi đoạn."
  - bảng `Phần | Lần | Truyền | Định vị`: (1) *tạo đoạn*, khối liền | $1$ | $2b_r$ | $2\lceil b_r/M\rceil$; (2) *lượt trộn j*, xen kẽ | $p-1$ | $2b_r$ | $2b_r$; (3) *lượt cuối*, chỉ đọc | $1$ | $b_r$ | $b_r$; Tổng |  | $b_r(2p+1)$ | $2\lceil b_r/M\rceil+b_r(2p-1)$
  - $$b_r=12,\ p=2:\qquad 12\cdot5=60,\qquad 2\cdot4+12\cdot3=44$$
  - "**Trực quan.** Đọc, ghi xen kẽ: mỗi khối một lần định vị."
- **Ghi chú diễn giả:** tạo đoạn đọc và ghi mỗi đoạn $M$ khối liền nhau, nên mỗi đoạn tốn hai lần định vị; lượt trộn đọc xen kẽ giữa các đoạn, nên mỗi khối đọc hay ghi tốn một lần định vị. Không tính lần ghi kết quả cuối. Dòng thay số: mười hai bản ghi cho 60 lần truyền và 44 lần định vị, khớp số đếm của gói. Lượt trộn đọc xen kẽ các đoạn và ghi xen kẽ với các lần đọc, nên mỗi khối đọc vào, mỗi khối ghi ra tốn một lần định vị; *tạo đoạn* đọc liền một mạch và ghi liền một mạch mỗi đoạn. $p=\lceil\log_{M-1}(b_r/M)\rceil$ bằng $\lceil\log_{M-1}\lceil b_r/M\rceil\rceil$ vì $(M-1)^p$ là số nguyên. Chi phí không phụ thuộc thứ tự đầu vào. Nguồn: ghi chú ĐL 13.10 và chứng minh; DSC §15.4.2, tr. 703–704.
- **Sửa v6:** D2-11: Mô hình "một khối đệm mỗi đoạn"; hàng (3) "lượt cuối, chỉ đọc"; "Trực quan." nói cơ chế xen kẽ (rút "Trộn" để giữ trần 40); ghi chú diễn giả thêm câu lượt cuối chỉ đọc.
- **Sửa v7:** Mô hình nêu $b_r>M$ và một khối đệm mỗi đoạn; Trực quan nêu lý do định vị.
- **Quyết định:** thêm; công thức ĐL 13.10 trình bày bằng bảng thành phần (NT31 cho phép), ba nhãn (1)–(3) trùng ba nhãn bước của listing.
- **Số đếm:** 39 (`deck_lint`, v7, trước 40; trần 40). **note-topic-id:** `lec-13-topic-08`. **Mục tiêu:** 1.

#### `lec13-s02-11` — Ví dụ: chi phí sắp bảng đăng ký học

- **Mạch / bước:** mạch 2, bước 8 (thay số trên bảng mẫu).
- **Mục đích:** tính chi phí với $M=3$ và $M=25$; so với 41 000 ms của mạch 1; nêu khi nào một lượt là đủ.
- **Việc của sinh viên:** tính hàng $M=25$ trước khi xem.
- **Đối tượng trung tâm:** bảng hai hàng.
- **Dữ kiện kế thừa:** $b_r=400$; bảng `s02-10`; 41 000 ms (`s01-08`).
- **Sản phẩm; bằng chứng:** 25 752 và 1 848 ms; ngưỡng $M\ge21$.
- **Mặt trang (v9, khớp deck):**
  - bảng `Cách | $D$ | $K$ | $p$ | Truyền | Định vị | ms`: qua chỉ mục | — | — | — | 10 000 | 10 000 | 41 000; $M=3$ | 134 | 2 | 8 | 6 800 | 6 268 | 25 752; $M=25$ | 16 | 24 | 1 | 1 200 | 432 | 1 848
  - $$T=0{,}1\,b+4\,S;\qquad 20\cdot19=380<400\le420=21\cdot20$$
  - "Định vị chiếm 97% khi $M=3$."
  - "**Nhận xét.** Không phụ thuộc thứ tự đầu vào; một lượt khi $b_r\le M(M-1)$: $M\ge21$."
- **Hình:** `sap-xep-thoi-gian-slide.svg` (mới, v5; biến thể của `sap-qua-chi-muc-thoi-gian-slide.svg` `s01-08`, cùng trục tuyến tính): ba thanh chồng "định vị" (`term-b`) và "truyền" (`term-a`): "qua chỉ mục" $40\,000+1\,000$; "M = 3" $25\,072+680$, nhãn "p = 8"; "M = 25" $1\,728+120$, nhãn "p = 1".
- **Ghi chú diễn giả:** Với $M=3$, định vị chiếm $25\,072/25\,752\approx97\%$. Qua chỉ mục tốn 41 000 ms; một lượt khi $b_r\le M(M-1)$. So với 41 000 ms qua chỉ mục, sắp xếp–trộn nhanh hơn 1,6 lần khi $M=3$ và 22 lần khi $M=25$. Hàng $M=3$: $400\cdot17=6\,800$; $268+6\,000=6\,268$; $680+25\,072=25\,752$. Hàng $M=25$: $D=16\le K=24$ nên một lượt; $120+1\,728=1\,848$. $M=20$ cho $20\cdot19=380<400$, nên vẫn 2 lượt (Tình huống 13.1: 5 160 ms so với 1 880 ms khi $M=21$). Nguồn: ghi chú VD 13.6, NX 13.11, Tình huống 13.1.
- **Sửa v7:** Nhận xét nêu điều kiện một lượt $b_r\le M(M-1)$: $M\ge21$.
- **Sửa v8:** F2-14: công thức $T=0{,}1\,b+4\,S$ và phép thử $M\ge21$.
- **Sửa v9:** G2-1: hình lớp `jn-h230` (lớp có sẵn; trước `jn-short`).
- **Quyết định:** thêm; v5 (R2-4): hình ba thanh, cột đầu "Cách", dòng 97%.
- **Số đếm:** 28 (`deck_lint`, v9, trước 28; trần 30). **note-topic-id:** `lec-13-topic-08`. **Mục tiêu:** 1.

#### `lec13-s02-12` — Bài tập: các đoạn qua từng lượt

- **Mạch / bước:** mạch 2, bước 10 (bài tập cuối mạch; chỉ đề).
- **Mục đích:** luyện TẠO-ĐOẠN và MỘT-LƯỢT-TRỘN trên dữ liệu của sách.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 13.2):** mỗi khối một bản ghi, bộ nhớ ba khối. Viết các đoạn sau mỗi lượt, sắp theo thuộc tính thứ nhất."
  - bảng hai hàng × sáu cột, không hàng tiêu đề: (kangaroo, 17) | (wallaby, 21) | (emu, 1) | (wombat, 13) | (platypus, 3) | (lion, 8); (warthog, 4) | (zebra, 11) | (meerkat, 6) | (hyena, 9) | (hornbill, 2) | (baboon, 12).
- **Ghi chú diễn giả:** Bài tập 13.2, DSC Practice Exercise 15.1, tr. 736. Gợi ý: $K=M-1=2$; viết bốn đoạn của *tạo đoạn* trước. Lời giải tóm tắt: bốn đoạn [emu, kangaroo, wallaby], [lion, platypus, wombat], [meerkat, warthog, zebra], [baboon, hornbill, hyena]; lượt 1 cho hai đoạn sáu tên; lượt 2 cho dãy theo thứ tự chữ cái. Sách trộn ba đường nên lượt 1 cho đoạn 9 và 3 bản ghi; cả hai cách cần 2 lượt. Nguồn: ghi chú Bài tập 13.2.
- **Quyết định:** thêm; số bài sách chỉ ở ghi chú diễn giả (NT-DSFA-8).
- **Số đếm:** khoảng 26 (trang "Bài tập" không có "Lời giải:", trần 60). **note-topic-id:** `lec-13-topic-08`. **Mục tiêu:** 1.

### Mạch 3 — Khối đệm cho mỗi đoạn và chọn thay thế (`#/3`, 11 trang, 15 phút)

Hai cải tiến của sắp xếp–trộn, mỗi cái một vòng ngắn của NT-DSFA-14 bước 9: khối đệm $b_b$ (ý tưởng `s03-01`, listing và chi phí `s03-02`, ví dụ có câu hỏi `s03-03`, `s03-04`); chọn thay thế (listing `s03-05`, chạy tay ▶ `s03-06`, `s03-07`, tính đúng `s03-08`, độ dài $2M$ theo Knuth kèm trực quan xe ủi tuyết `s03-09`, không chứng minh). Không có trang cài đặt (vòng ngắn). Bài tập 13.3 chỉ ở bảng "Bài tập về nhà" (mục 0, điểm 9); người dựng deck có thể thêm một dòng câu hỏi ở `s03-07` (mục 12, R0-4).

#### `lec13-s03-00` — Khối đệm cho mỗi đoạn và chọn thay thế (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3."; `h2` "Khối đệm cho mỗi đoạn và chọn thay thế"; `p.strand-lead` "Bớt lần định vị bằng lô khối liền nhau, bớt số đoạn bằng chọn thay thế." (16 âm tiết); `p.strand-keys` "lô khối liền nhau · số đường trộn · chọn thay thế · để dành · xe ủi tuyết".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** mạch 2 để lại hai giới hạn: với $M=25$, 1 728 trong 1 848 ms là thời gian định vị; với $M=3$, phép sắp cần 8 lượt. Khối đệm đổi lần định vị lấy đường trộn; chọn thay thế làm đoạn dài hơn $M$ khối. Mạch 4 chuyển sang bài toán kết nối.
- **Quyết định:** thêm. **Số đếm:** 0. **note-topic-id:** `lec-13-topic-09`. **Mục tiêu:** 2.

#### `lec13-s03-01` — Một lần định vị đọc cả lô $b_b$ khối

- **Mạch / bước:** mạch 3, cải tiến 1, ý tưởng (tiêu đề dạng câu 10 âm tiết).
- **Mục đích:** nêu giới hạn bằng con số, ý tưởng lô khối liền nhau và cái giá: ít đường trộn hơn.
- **Việc của sinh viên:** tính $K$ cho $b_b=1$ và $b_b=5$ khi $M=25$.
- **Đối tượng trung tâm:** bộ nhớ chia thành lô $b_b$ khối; $K=\lfloor M/b_b\rfloor-1$.
- **Dữ kiện kế thừa:** 1 848 ms, 432 lần định vị (`s02-11`); hình bộ nhớ `s02-03`.
- **Sản phẩm; bằng chứng:** $K=24$ và $K=4$.
- **Mặt trang (v8, khớp deck):**
  - "Mỗi lần nạp một lô $b_b$ khối đệm (buffer block) liền nhau: một lần định vị."
  - "Định vị mỗi lượt chia cho $b_b$; $K$ giảm nên $p$ có thể tăng."
  - $$\begin{aligned}K&=\lfloor M/b_b\rfloor-1\\ b_b=1\colon\ K&=24\ge D=16,\ p=1\\ b_b=5\colon\ K&=4<16,\ p=\lceil\log_4 16\rceil=2\end{aligned}$$
- **Hình:** `bo-nho-lo-slide.svg` (mới, từ `bo-nho-lo.svg`): mỗi đoạn nối với một lô $b_b$ khối, khối ra $b_b$ khối, "đoạn mới"; nhãn "$b_b$" trên mỗi lô (thay "b"), "K: 24 → 4" cạnh số đường ($M=25$, $b_b=1$ và $b_b=5$); "400 lô/lượt" ($b_b=1$), "80 lô/lượt" ($b_b=5$) cạnh dải đoạn (v5); mọi nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** khối ra cũng gồm $b_b$ khối. Với $b_b=5$ còn 4 đường thay cho 24. Cùng bộ nhớ $M$, mỗi đoạn và khối ra chiếm $b_b$ khối, nên chỉ còn $\lfloor M/b_b\rfloor-1$ đoạn trộn được cùng lúc; số lượt $\lceil\log_K(b_r/M)\rceil$ có thể tăng. Đổi lại, một lần định vị phục vụ $b_b$ khối. Phép đổi này có lợi khi lượt không tăng hay khi định vị chiếm phần lớn thời gian. Nguồn: ghi chú §3.1; DSC §15.4.2, tr. 703–704.
- **Sửa v6:** D3-2, D3-3, D3-25: bỏ dòng 1 728/1 848 ms xuống ghi chú diễn giả; thêm dòng tính chất đánh đổi (không nhãn: "Tính chất:" không thuộc danh sách nhãn); hình H6 ("p: 1 → 2"); ghi chú diễn giả thêm câu PostgreSQL `tuplesort.c`.
- **Sửa v7:** "chia cho $b_b$".
- **Sửa v8:** F3-6: $p=\lceil\log_4 16\rceil=2$.
- **Quyết định:** thêm; $K$ là công thức phụ (không có dòng "Trực quan."), hình `bo-nho-lo-slide.svg` mang ý của hai số hạng; công thức trung tâm của cải tiến là MĐ 13.13 ở `s03-02`.
- **Số đếm:** 30 (`deck_lint`, v8, trước 30; trần 30). **note-topic-id:** `lec-13-topic-09`. **Mục tiêu:** 2.

#### `lec13-s03-02` — Thuật toán: trộn nhiều đường theo lô

- **Mạch / bước:** mạch 3, cải tiến 1, mã giả và chi phí (vòng ngắn).
- **Mục đích:** chỉ hai chỗ đổi của TRỘN-NHIỀU-ĐƯỜNG; đặt công thức số lần định vị.
- **Việc của sinh viên:** thay $b_b=5$ vào công thức; kiểm $1\,288$ ms.
- **Đối tượng trung tâm:** ĐỌC-LÔ; MĐ 13.13.
- **Dữ kiện kế thừa:** listing `s02-06`; bảng chi phí `s02-10`.
- **Sản phẩm; bằng chứng:** $272$ lần định vị, $1\,288$ ms.
- **Mặt trang (v9, khớp deck):**

```
ĐỌC-LÔ(Lᵢ)
  định vị tới khối kế của Lᵢ
  đọc tối đa b<sub>b</sub> khối liền nhau

SẮP-XẾP-NGOÀI(r, M; b<sub>b</sub>):
  như cũ, với K ← ⌊M/b<sub>b</sub>⌋ − 1
```


```
TRỘN-NHIỀU-ĐƯỜNG(L₁, …, L[q]; b<sub>b</sub>)
<strong>  với i ← 1..q: ĐỌC-LÔ(Lᵢ)  ▷ nạp lô đầu</strong>
  H ← VUN-HEAP(bản ghi đầu của mỗi Lᵢ)
  trong khi H khác rỗng:
    (t, i) ← LẤY-ĐỈNH(H)
<strong>    thêm t vào lô ra</strong>
<strong>    lô ra đủ b<sub>b</sub> khối: ghi liền</strong>
<strong>    nếu lô của Lᵢ hết, Lᵢ còn khối:</strong>
<strong>      ĐỌC-LÔ(Lᵢ)  ▷ nạp lô kế</strong>
    nếu Lᵢ còn bản ghi:
      ĐẨY-VÀO(H, bản ghi kế của Lᵢ)
<strong>  ghi lô ra cuối nếu còn bản ghi</strong>
```

  - "**Giả thiết:** $b_b$ chia hết độ dài đoạn."
  - "Chữ đậm: khác trộn nhiều đường từng khối."
- **Mật độ trang listing:** cột trái 5, cột phải 12 dòng (v7); chữ ngoài `<pre>` 16.
- **Ghi chú diễn giả:** $b_b=1$ cho lại Thuật toán 13.8. Số lần truyền vẫn là $b_r(2p+1)$, không đổi vì mỗi khối vẫn được đọc và ghi đúng một lần mỗi lượt; bước tạo đoạn giữ $2\lceil b_r/M\rceil$ lần định vị. Với $b_b=5$: $K=4$, $p=\lceil\log_416\rceil=2$, $400\cdot5=2\,000$ lần truyền. Khi độ dài đoạn không chia hết cho $b_b$, lô cuối của mỗi đoạn ngắn hơn và tốn thêm lần định vị (câu tự kiểm tra 1 của §3: $b_b=3$ cho 434 theo công thức, gói đếm 446). Nguồn: ghi chú TL 13.12, MĐ 13.13, VD 13.7.
- **Sửa v6:** D0-6, D3-6: dòng `ĐỌC-LÔ(Lᵢ) ▷ nạp khối kế tiếp; …`; chú giải thêm "$2p-1$: $p-1$ lượt đọc, ghi; lượt cuối chỉ đọc", ba mục xuống dòng; dòng thay số có $b=400\cdot5=2\,000$, ba dòng `aligned` đặt dưới công thức ở cột phải; lớp `jn-split-r2` (cột phải rộng hơn) để dòng thay số không cuộn ngang; Giả thiết viết "$b_b$ chia hết độ dài đoạn".
- **Sửa v7:** Listing đầy đủ TRỘN-NHIỀU-ĐƯỜNG, dòng đổi in đậm, lý do ở chú thích `▷`; công thức $S$ chuyển sang `s03-03`; lưới `jn-code-left`.
- **Sửa v8:** F3-3: in đậm "thêm t vào lô ra"; dòng Trực quan thay bằng "Chữ đậm: khác trộn nhiều đường từng khối."; lề trong khung mã.
- **Sửa v9:** G3-3: "định vị tới khối kế của Lᵢ".
- **Quyết định:** thêm. v4 (N3-2, N3-3, N0-6, N0-2): listing ghi đủ các dòng đổi, dòng giữ nguyên thay bằng "…", thêm dòng gọi của SẮP-XẾP-NGOÀI; dòng thay số có 2 000 lần truyền; bỏ màu. Dòng thay số giữ $b_b=5$ thay cho $b_b=2$ mà bảng phân loại đề xuất, vì $b_b=2$ là câu hỏi của `s03-03` (NT33).
- **Số đếm:** 16 (`deck_lint`, v9, trước 16; trần 40). **note-topic-id:** `lec-13-topic-09`. **Mục tiêu:** 2.

#### `lec13-s03-03` — Ví dụ: chọn $b_b$ khi $M=25$, câu hỏi

- **Mạch / bước:** mạch 3, cải tiến 1, ví dụ; câu hỏi của mạch (NT33).
- **Mục đích:** lộ hiểu nhầm "lô gấp đôi thì định vị giảm nửa nên nhanh hơn".
- **Việc của sinh viên:** tính $K$ với $b_b=2$, so với $D=16$, chọn phương án.
- **Đối tượng trung tâm:** $b_b=1$ so với $b_b=2$ trên bảng đăng ký học.
- **Dữ kiện kế thừa:** $b_r=400$, $M=25$, $D=16$, 1 848 ms (`s02-11`); công thức `s03-02`.
- **Sản phẩm; bằng chứng:** câu trả lời có lý do, kiểm ở `s03-04`.
- **Mặt trang (v8, khớp deck):**
  - "Bảng đăng ký học, $M=25$, $D=16$ đoạn."
  - $$b_b=1:\ K=24,\ p=1,\ 1\,848\ \text{ms}$$
  - $$S=\underbrace{2\lceil b_r/M\rceil}_{(1)}+\underbrace{\lceil b_r/b_b\rceil(2p-1)}_{(2)}$$
  - chú giải `.formula-legend`: "(1) tạo đoạn · (2) mỗi lô: $2p-1$ lần"
  - $$\begin{aligned}&b=b_r(2p+1);\quad b_b=1:\ S=32+400\cdot1=432\\ &T=1\,200\cdot0{,}1+432\cdot4=1\,848\ \text{ms}\end{aligned}$$
  - "**Câu hỏi:** $b_b=2$ thì thời gian sắp giảm gần nửa, không đổi hay tăng?"
- **Hình:** không.
- **Ghi chú diễn giả:** gợi ý nói nếu lớp cần: so $K$ với $D$. Phương án sai: "giảm gần một nửa" (chỉ thấy mỗi lô một lần định vị, quên $K$ giảm); "không đổi" (nghĩ mỗi khối vẫn đọc ghi một lần mỗi lượt nên chi phí như cũ, quên số lượt có thể tăng). Nguồn: ghi chú VD 13.7.
- **Sửa v7:** Thêm $b_b=1$: $K=24$, $p=1$, 1 848 ms và công thức $S$ có nhãn (1), (2).
- **Sửa v8:** F3-1: ngoặc (2) bao cả $(2p-1)$, chú giải "(2) mỗi lô: $2p-1$ lần"; dòng kiểm $b_b=1$ hai dòng `aligned` (không cuộn ở 390).
- **Quyết định:** thêm; câu hỏi của mạch 3 theo `outline.md` §14, số theo ghi chú (2 768 ms, mục 12).
- **Số đếm:** 29 (`deck_lint`, v8, trước 28; trần 40). **note-topic-id:** `lec-13-topic-09`. **Mục tiêu:** 2.

#### `lec13-s03-04` — Ví dụ: chọn $b_b$ khi $M=25$, lời giải

- **Mạch / bước:** mạch 3, cải tiến 1, ví dụ; lời giải câu hỏi của mạch.
- **Mục đích:** cho thấy hai thành phần đi ngược chiều; chọn $b_b$ tốt nhất (giới hạn khi $M=3$ ở ghi chú diễn giả, v3).
- **Việc của sinh viên:** đọc biểu đồ; chỉ ra cột thấp nhất và vì sao.
- **Đối tượng trung tâm:** thời gian theo $b_b=1,2,4,5,6,8$.
- **Sản phẩm; bằng chứng:** $2\,768>1\,848$; $b_b=5$ cho $1\,288$ ms.
- **Mặt trang (v10, khớp deck):**
  - "**Lời giải:** tăng: $K=11$, dưới $D=16$, thêm một lượt; $2\,768$ (số đếm, $b_b\nmid25$) so với $1\,848$ ms."
  - "$b_b=5$: lớn nhất còn 2 lượt; 272 lần định vị, $1\,288$ ms."
  - $$b=400(2\cdot2+1)=2\,000,\qquad S=32+80\cdot3=272$$
- **Hình:** `thoi-gian-theo-bb-slide.svg`: sáu cột (1 848, 2 768, 1 600, 1 288, 1 832, 2 008 ms), mỗi cột hai phần định vị (`term-b`) và truyền (`term-a`) kèm nhãn chữ, "p = …" trên đầu cột; cột $b_b=2$ viền đậm "thêm 1 lượt"; các cột $b_b=2,4,6,8$ thêm nhãn "số đếm" (đoạn 25 khối không chia hết cho $b_b$).
- **Ghi chú diễn giả:** công thức Mệnh đề 13.13 cho $b_b=2$: 632 lần định vị, 2 728 ms; gói đếm 642 lần định vị, 2 768 ms, vì đoạn 25 khối không chia hết cho 2. $M=3$: $b_b\ge2$ cho $K<2$, vẫn 8 lượt. $K=\lfloor25/2\rfloor-1=11$. Trong các $b_b$ cùng $p=2$, $b_b=5$ nhanh nhất. Với $b_b=2,4,6,8$, đoạn 25 khối không chia hết cho $b_b$, nên số lần định vị là số đếm của gói (642, 350, 388, 412), không theo công thức. $b_b=2$: $2\,000$ lần truyền, $642$ lần định vị, $200+2\,568=2\,768$ ms. Từ $b_b=6$, $K=3$ cho 3 lượt và thời gian lại tăng. Với $M=3$, $\lfloor3/b_b\rfloor-1<2$ khi $b_b\ge2$; số đoạn $D$ chỉ giảm khi mỗi đoạn dài hơn $M$ khối, việc của chọn thay thế. Nguồn: ghi chú VD 13.7 và câu sau hình.
- **Sửa v6:** D0-7, D3-11: dòng 2 "$b_b=5$: lớn nhất còn 2 lượt; …"; "(đếm)" cạnh 2 768 (rà độ chính xác); hình H7, `alt` theo `<desc>` ($p=\ldots,3,4$; vạch đứt; nền nhóm); ghi chú diễn giả thêm "$p=2$ cần $K\ge4$, tức $b_b\le5$".
- **Sửa v7:** Thêm dòng $b=400\cdot5=2\,000$, $S=32+80\cdot3=272$; hình lớp `jn-h430` để không chạm chân trang.
- **Sửa v8:** F3-2: $b=400(2\cdot2+1)$; "(số đếm)".
- **Sửa v10:** dòng số đếm thêm "$b_b\nmid25$"; nhãn hình chuyển người vẽ.
- **Quyết định:** thêm; lời giải tách khỏi câu hỏi để hình không lộ đáp án trước (mạch 3 thêm một trang so với `outline.md` §14, mục 12).
- **Số đếm:** 29 (`deck_lint`, v10, trước 28; trần 30). **note-topic-id:** `lec-13-topic-09`. **Mục tiêu:** 2.

#### `lec13-s03-05` — Thuật toán: chọn thay thế

- **Mạch / bước:** mạch 3, cải tiến 2, ý tưởng và mã giả (vòng ngắn).
- **Mục đích:** nêu ý tưởng giữ heap $m$ bản ghi và để dành bản ghi nhỏ hơn; viết listing với bốn nhãn bước.
- **Việc của sinh viên:** chỉ ra dòng quyết định một bản ghi vào đoạn hiện tại hay đoạn sau.
- **Đối tượng trung tâm:** CHỌN-THAY-THẾ.
- **Dữ kiện kế thừa:** VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO (`s01-02`); giới hạn $D$ (`s03-04`).
- **Sản phẩm; bằng chứng:** chạy được ở `s03-06`.
- **Mặt trang (v9, khớp deck):**
  - "TẠO-ĐOẠN, $M=3$: 134 đoạn, 8 lượt."
  - "Chọn thay thế (replacement selection): heap giữ $m=Mf_r$ bản ghi."
  - "Bản ghi đọc vào không nhỏ hơn bản ghi vừa xuất thì nối vào đoạn hiện tại."
  - $$p=\Bigl\lceil\log_{\underbrace{K}_{(1)}}\underbrace{D}_{(2)}\Bigr\rceil$$
  - chú giải `.formula-legend`: "(1) lô · (2) chọn thay thế"

```
CHỌN-THAY-THẾ(r, m)
  H ← VUN-HEAP(m bản ghi đầu); E ← ∅
  mở đoạn 1
  trong khi H khác rỗng:
    x ← LẤY-ĐỈNH(H); ghi x vào đoạn ▷ xuất
    nếu r còn bản ghi: đọc bản ghi kế y
      nếu y.A ≥ x.A: ĐẨY-VÀO(H, y)
                 ▷ nhận vào đoạn hiện tại
      ngược lại: thêm y vào E    ▷ để dành
    nếu H rỗng và E khác rỗng: ▷ mở đoạn mới
      đóng đoạn; H ← VUN-HEAP(E); E ← ∅
      mở đoạn mới
  đóng đoạn cuối; trả các đoạn
SẮP-XẾP-NGOÀI: CHỌN-THAY-THẾ thay TẠO-ĐOẠN
```

- **Mật độ trang listing:** một cột 12 dòng; chữ ngoài `<pre>` khoảng 38.
- **Ghi chú diễn giả:** TẠO-ĐOẠN cho đoạn dài $M$ khối. Bản ghi đọc vào nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau. Đầu ra là các đoạn đã sắp, tính chất ở trang tính đúng. Heap và ngăn để dành $E$ cùng nằm trong $m$ chỗ bản ghi; bỏ qua khối đệm vào và khối ra khi đếm bộ nhớ. Đoạn hiện tại chỉ dừng khi heap không còn bản ghi nào dùng được, nên có thể dài hơn $M$ khối. Chi phí: đọc $r$ một lần, ghi các đoạn một lần, khoảng $2b_r$ lần truyền, nhiều nhất $2b_r+D$; $O(n_r\log m)$ phép toán trên heap. Nguồn: ghi chú §3.2, TL 13.14; Knuth 1998, §5.4.1.
- **Sửa v6:** D3-13, D3-15: dòng định nghĩa thêm tính chất nối vào đoạn hiện tại (tách hai dòng, LINE20); listing "đóng đoạn cuối; trả các đoạn".
- **Sửa v7:** Cột phải xếp lại: định nghĩa, ý tưởng, TẠO-ĐOẠN, công thức $p$.
- **Sửa v8:** F3-5: đổi cột (chữ trái, mã phải, lớp `jn-code-right`); dòng TẠO-ĐOẠN lên đầu.
- **Sửa v9:** G3-3: "ghi x vào đoạn ▷ xuất".
- **Quyết định:** thêm; câu ý tưởng và listing chung một trang (vòng ngắn).
- **Số đếm:** 39 (`deck_lint`, v9, trước 39; trần 40). **note-topic-id:** `lec-13-topic-10`. **Mục tiêu:** 2.

#### `lec13-s03-06` — Ví dụ: chọn thay thế trên mười hai bản ghi, đoạn 1 ▶

- **Mạch / bước:** mạch 3, cải tiến 2, chạy tay CHỌN-THAY-THẾ (6 lần *xuất* đầu).
- **Mục đích:** chạy từng lần *xuất* tới khi heap rỗng; thấy đoạn 1 dài 6, gấp đôi đoạn của TẠO-ĐOẠN.
- **Việc của sinh viên:** dự đoán "nhận" hay "để dành" cho mỗi bản ghi đọc vào.
- **Đối tượng trung tâm:** trạng thái $H$, bản ghi xuất, $y$, $E$ qua sáu bước.
- **Dữ kiện kế thừa:** mười hai bản ghi (`s02-05`); listing `s03-05`.
- **Sản phẩm; bằng chứng:** đoạn 1 = [a19, c33, d31, e16, g24, r16]; $E$ = {b14, d21, m3}.
- **Mặt trang (khi hiện hết):** "Heap giữ $m=3$ bản ghi; khóa là cặp (chữ cái, số)." và "Đoạn 1 dài 6 bản ghi, gấp đôi $m=3$." (hiện cùng lượt 6), và hình.
- **Hình:** chồng lớp `chon-thay-the-run-a-0..6.svg` (mục 5): lớp 0: $H$ = {a19, d31, g24}, đầu vào còn c33 … a14, $E$ rỗng; mỗi lớp $k=1..6$ thêm một hàng trạng thái dưới hàng trước: bản ghi *xuất* viền đậm, $y$ đọc vào với mũi tên "nhận" vào $H$ hay "để dành" vào $E$, $H$ và $E$ sau bước; hàng 6: $H$ rỗng, nhãn "mở đoạn mới". Dưới mỗi lớp một dải ba ô cùng tỉ lệ (v4): ô trắng nhãn "H", ô xám nhãn "E", cho thấy $H$ và $E$ dùng chung $m=3$ chỗ.
- **Fragment** (6 lượt), mỗi lượt một hàng: (1) xuất a19, c33 nhận; (2) xuất c33, b14 để dành; (3) xuất d31, e16 nhận; (4) xuất e16, r16 nhận; (5) xuất g24, d21 để dành; (6) xuất r16, m3 để dành, $H$ rỗng.
- **Ghi chú diễn giả:** b14 nhỏ hơn c33 vừa xuất nên không vào được đoạn 1 mà không phá thứ tự; e16 lớn hơn d31 (so chữ cái trước) nên nhận. Sau lần *xuất* thứ sáu, $\lvert H\rvert+\lvert E\rvert=0+3=3=m$: ba chỗ đều là bản ghi để dành. Nguồn: ghi chú VD 13.8, bảng vết hàng 1–6.
- **Sửa v6:** D3-17: hình H8 (nhãn "cuối", một nhãn "mở đoạn mới"/"H ← E" mỗi lần mở đoạn); `alt` theo `<desc>`.
- **Quyết định:** thêm; bảng vết 12 hàng của ghi chú vượt 8 hàng (NT-DSFA-7) và vượt trần chữ (bản ghi trong ô được đếm), nên tách hai trang và vẽ trạng thái thành hình (NT30: trạng thái cấu trúc dữ liệu vẽ thành hình).
- **Số đếm:** 20 (`deck_lint`, v6, trước 20; trần 30). **note-topic-id:** `lec-13-topic-10`. **Mục tiêu:** 2.

#### `lec13-s03-07` — Ví dụ: chọn thay thế trên mười hai bản ghi, đoạn 2 và 3 ▶

- **Mạch / bước:** mạch 3, cải tiến 2, chạy tay (6 lần *xuất* sau) và so với TẠO-ĐOẠN.
- **Mục đích:** chạy *mở đoạn mới* và phần còn lại; so số đoạn, số lượt.
- **Việc của sinh viên:** dự đoán đoạn 2; đếm số đoạn và số lượt.
- **Đối tượng trung tâm:** trạng thái qua sáu bước còn lại.
- **Sản phẩm; bằng chứng:** đoạn 2 = [b14, d21, m3, p2], đoạn 3 = [a14, d7]; 3 đoạn, 2 lượt.
- **Mặt trang (v7, khớp deck):**
  - "Ba đoạn dài 6, 4, 2; TẠO-ĐOẠN: 4 đoạn dài 3; $K=2$: vẫn $\lceil\log_23\rceil=2$ lượt."
  - "Đọc, ghi mỗi khối một lần; heap: $O(n_r\log m)$ phép so."
- **Hình:** chồng lớp `chon-thay-the-run-b-0..6.svg`: lớp 0: trạng thái cuối của `s03-06`; lớp 1: *mở đoạn mới*: $H$ ← {b14, d21, m3}, xuất b14, p2 nhận; lớp 2: xuất d21, d7 để dành; lớp 3: xuất m3, a14 để dành; lớp 4: xuất p2, "hết đầu vào"; lớp 5: *mở đoạn mới*: $H$ ← {a14, d7}, xuất a14; lớp 6: xuất d7; ba đoạn kết quả viền đậm. Dưới mỗi lớp một dải ba ô cùng tỉ lệ (v4): ô trắng nhãn "H", ô xám nhãn "E", cho thấy $H$ và $E$ dùng chung $m=3$ chỗ.
- **Fragment** (6 lượt), mỗi lượt một hàng như trên; dòng kết quả hiện cùng lượt 6.
- **Ghi chú diễn giả:** đoạn 2 mở khi đầu vào còn bản ghi nên bắt đầu với $\lvert H\rvert=3$ và dài ít nhất 3; đoạn 3 mở sau khi đầu vào đã hết nên là đoạn cuối, được phép ngắn hơn $m$. Trên mười hai bản ghi, số lượt chưa giảm; với $M=3$ trên bảng đăng ký học ngẫu nhiên, đoạn trung bình 6 khối cho khoảng 67 đoạn và 7 lượt thay cho 8. Nguồn: ghi chú VD 13.8, câu cuối §3.
- **Sửa v6:** D3-17: hình H8; `alt` theo `<desc>`.
- **Sửa v7:** `alt` theo `<desc>` của hình mới.
- **Quyết định:** thêm.
- **Số đếm:** 25 (`deck_lint`, v7, trước 25; trần 30). **note-topic-id:** `lec-13-topic-10`. **Mục tiêu:** 2.

#### `lec13-s03-08` — Tính đúng: chọn thay thế

- **Mạch / bước:** mạch 3, cải tiến 2, bất biến và tính chất (MĐ 13.15).
- **Mục đích:** chứng minh mỗi đoạn đã sắp và đoạn không ngắn hơn $m$, mỗi ý bằng một lý do một dòng.
- **Việc của sinh viên:** kiểm bất biến trên hàng 2 của `s03-06`; kiểm $\lvert H\rvert+\lvert E\rvert=3$.
- **Đối tượng trung tâm:** bất biến của $H$ và phép đếm chỗ.
- **Sản phẩm; bằng chứng:** nêu đúng vì sao bước *nhận vào đoạn hiện tại* giữ bất biến.
- **Mặt trang (v9, khớp deck):**
  - "**Bất biến:** $H$ không nhỏ hơn bản ghi cuối của đoạn."
  - bảng không hàng tiêu đề: (a) đoạn đã sắp | *xuất* nhỏ nhất; *nhận* khi $y.A\ge x.A$; (b) đoạn không cuối: $\ge m$ bản ghi; $D\le\lceil n_r/m\rceil$ | $\lvert H\rvert+\lvert E\rvert=m\Rightarrow\lvert H\rvert=m$ khi mở; chỉ rời $H$ khi *xuất*; (c) đầu vào đã sắp | $E$ luôn rỗng
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 170 âm tiết):** Bất biến đầy đủ: mọi bản ghi trong $H$ không nhỏ hơn bản ghi cuối của đoạn hiện tại; *mở đoạn mới* giữ bất biến vì đoạn mới rỗng. (c): đầu vào đã sắp thì bước *để dành* không xảy ra. Chi phí: $O(n_r\log m)$ phép so; đọc, ghi mỗi khối một lần. Độ dài đo bằng số bản ghi. (a) khi mở đoạn, đoạn rỗng nên bất biến đúng; *xuất* lấy $x$ nhỏ nhất trong $H$, nên phần còn lại không nhỏ hơn $x$, bản ghi cuối mới; *nhận vào đoạn hiện tại* chỉ đẩy $y$ với $y.A\ge x.A$. (b) mỗi lần *xuất* khi đầu vào còn bản ghi đi kèm một lần đọc, nên $\lvert H\rvert+\lvert E\rvert=m$; một đoạn mở khi đầu vào còn bản ghi bắt đầu với $m$ bản ghi trong $H$ và xuất hết chúng; vì vậy số đoạn không quá $\lceil n_r/m\rceil$, không quá số đoạn của TẠO-ĐOẠN. Mệnh đề 13.15(c): đầu vào đã sắp cho một đoạn, vì bản ghi đọc vào không nhỏ hơn bản ghi vừa xuất, nên không bao giờ *để dành*. Nguồn: ghi chú MĐ 13.15 và chứng minh.
- **Sửa v6:** D3-19: mặt trang giữ nguyên; ghi chú diễn giả viết (a) theo khung khởi tạo, duy trì, kết thúc; câu (b) đã có.
- **Sửa v7:** Ba ô cột phải nêu lý do của từng bước bất biến.
- **Sửa v9:** G3-1: ô (b) "đoạn không cuối: $\ge m$ bản ghi; $D\le\lceil n_r/m\rceil$" và "$\lvert H\rvert+\lvert E\rvert=m\Rightarrow\lvert H\rvert=m$ khi mở; chỉ rời $H$ khi xuất".
- **Quyết định:** thêm; `NOTES150` dự kiến (mục 11).
- **Số đếm:** 39 (`deck_lint`, v9, trước 39; trần 40). **note-topic-id:** `lec-13-topic-10`. **Mục tiêu:** 2.

#### `lec13-s03-09` — Đoạn dài trung bình $2M$ khối

- **Mạch / bước:** mạch 3, cải tiến 2, chi phí kỳ vọng (phát biểu, dẫn nguồn, trực quan; không chứng minh).
- **Mục đích:** nêu kết quả độ dài đoạn $2M$ của Knuth và trực giác xe ủi tuyết.
- **Việc của sinh viên:** giải thích vì sao lớp tuyết hình nêm bằng nửa lượng dọn mỗi vòng.
- **Đối tượng trung tâm:** đường tròn, xe ủi, lớp tuyết.
- **Dữ kiện kế thừa:** đoạn 6 = $2m$ của `s03-06`; $M=3$, 8 lượt (`s03-04`).
- **Sản phẩm; bằng chứng:** số đoạn khoảng $b_r/(2M)$; $M=3$: 67 đoạn, 7 lượt thay cho 8 (mặt trang, v3).
- **Mặt trang (v8, khớp deck):**
  - "**Nhận xét.** Khóa ngẫu nhiên: đoạn trung bình $2M$ khối (Knuth 1998)."
  - "$M=3$, đoạn $2M$: 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền."
- **Hình:** `xe-ui-tuyet-slide.svg` (mục 5, sửa v5): đường tròn, xe ủi, nhãn chú giải ánh xạ "xe: vừa xuất", "trước xe: đoạn này", "sau xe: để dành"; bên dưới dải duỗi thẳng một vòng: nêm tuyết nhãn "tuyết: m", hình chữ nhật viền đứt nhãn "mỗi vòng: 2m" (nêm chiếm nửa hình chữ nhật, nên một vòng đẩy ra $2m$).
- **Ghi chú diễn giả:** tuyết rơi đều lên đường tròn; xe chạy vòng với tốc độ đều. Tuyết rơi trước xe được dọn trong vòng này, như bản ghi nhận vào đoạn hiện tại; tuyết rơi sau xe chờ vòng sau, như bản ghi để dành. Khi ổn định, độ dày tại một điểm tỉ lệ với thời gian từ lúc xe đi qua, nên lớp tuyết trên đường là tam giác, bằng nửa lượng rơi trong một vòng; lớp tuyết ứng với $m$ bản ghi trong bộ nhớ, nên mỗi vòng dọn khoảng $2m$. PostgreSQL 9.6 và 10 dùng chọn thay thế cho đoạn đầu qua `replacement_sort_tuples`; bản 11 bỏ (NX 13.17). Nguồn: ghi chú NX 13.16, NX 13.17, câu cuối §3; Knuth 1998, §5.4.1.
- **Sửa v6:** D3-21, D3-25: hình H9 (nhãn tĩnh trục khóa, dày 0, dày nhất, nêm: nửa vòng); `alt` theo `<desc>`; ghi chú diễn giả thêm câu `replacement_sort_tuples`.
- **Sửa v7:** `alt` theo `<desc>` của hình mới.
- **Sửa v8:** H32: `alt` theo `<desc>` mới.
- **Quyết định:** thêm; theo quyết định của người dùng: phát biểu, dẫn Knuth, trực quan, không chứng minh; dòng $M=3$ trên mặt trang (v3); Bài tập 13.3 chỉ ở bảng "Bài tập về nhà" `s06-06` (v3); câu "Trực quan." ở ghi chú diễn giả, hình mang trực giác (NT30), để trang dưới trần hình.
- **Số đếm:** 27 (`deck_lint`, v8, trước 27; trần 30). **note-topic-id:** `lec-13-topic-10`. **Mục tiêu:** 2.

#### `lec13-s03-10` — Bài tập 13.3 và 13.6: chọn thay thế, khối đệm

- **Mạch / bước:** mạch 3, bài tập cuối mạch có lời giải trên mặt trang (NT-DSFA-14 bước 10; điều phối viên 2026-12-22, v6: dời từ mạch 6).
- **Mục đích:** gom mạch 2 và 3 trong một câu hỏi về $b_b$.
- **Việc của sinh viên:** trả lời ba câu trước khi xem lời giải.
- **Mặt trang (v7, khớp deck):**
  - "**Câu hỏi (Bài tập 13.3):** heap ba bản ghi, chọn thay thế trên dữ liệu của Bài tập 13.2."
  - "(a) Các đoạn; (b) số đoạn, số lượt trộn hai đường so với Bài tập 13.2."
  - "**Câu hỏi (Bài tập 13.6):** tăng $b_b$, giữ $M$: (a) truyền, định vị một lượt trộn; (b) số đường, số lượt; (c) chọn $b_b$."
- **Hình:** không.
- **Ghi chú diễn giả:** đề đầy đủ: tăng số khối đệm $b_b$ cho mỗi đoạn, giữ bộ nhớ $M$; xác định tác động lên số lần định vị và lần truyền của một lượt trộn, lên số đường và số lượt, và nêu cách chọn $b_b$. Bài tập 13.6, DSC Practice Exercise 15.9, tr. 738. (a) lượt không phải lượt cuối tốn $2b_r$ lần truyền và $2\lceil b_r/b_b\rceil$ lần định vị. (b) $K=\lfloor M/b_b\rfloor-1$; mỗi lượt thêm tốn thêm $2b_r$ lần truyền. (c) với mỗi $p=1,2,\ldots$, lấy $b_b$ lớn nhất có $K^p\ge\lceil b_r/M\rceil$, tính thời gian của Mệnh đề 13.13 và lấy giá trị nhỏ nhất; với $b_r=400$, $M=25$: $b_b=1$ cho 1 848 ms, $b_b=5$ cho 1 288 ms, $b_b=6$ cho 1 748 ms, $b_b=8$ cho 1 888 ms theo công thức (số đếm của Ví dụ 13.7 cho 1 832 và 2 008 ms vì 25 không chia hết cho $b_b$), nên chọn $b_b=5$. Ý (c): hai thành phần đi ngược chiều, $b_b$ lớn bớt lần định vị mỗi lượt nhưng có thể thêm lượt. Nguồn: `exercises.md` Bài tập 13.6.
- **Sửa v6:** Dời từ `s06-04` về cuối mạch 3 (điều phối viên, D3-26 = D6-14). Gỡ chỗ trùng với `s03-04`: bỏ hàng "$b_b=2$: $K=11<16$"; ô (c) chỉ còn quy tắc "mỗi $p$: $b_b$ lớn nhất; chọn nhanh nhất", số của $M=25$ ở ghi chú diễn giả.
- **Sửa v7:** Gộp đề Bài tập 13.3 lên mặt trang; lời giải 13.3 và 13.6 ở ghi chú diễn giả.
- **Quyết định:** thêm; chọn 13.6 vì không trùng recitation (13.7–13.9) và ôn cả mạch 2, 3 (phương án thay 13.11 ở mục 14).
- **Số đếm:** 59 (`deck_lint`, v7, trước 39; trần 60). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 2.

### Mạch 4 — Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối (`#/4`, 12 trang, 20 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán kết nối (quyết định của người dùng: kết nối vòng lặp lồng theo khối): tính chất (`s04-01`, `s04-02`), ý tưởng (`s04-03`), listing (`s04-04`), chạy tay ▶ (`s04-05`), cài đặt (`s04-06`), bất biến (`s04-07`), chi phí (`s04-08`), chọn quan hệ ngoài có câu hỏi (`s04-09`, `s04-10`), bài tập (`s04-11`). Cải tiến ở mạch 5.

#### `lec13-s04-00` — Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4."; `h2` "Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối"; `p.strand-lead` "Ghép hai bảng với mọi điều kiện, mỗi nhóm khối của quan hệ ngoài quét quan hệ trong một lần." (20 âm tiết); `p.strand-keys` "phân rã theo nhóm khối · nhóm M − 2 khối · bất biến · chọn quan hệ ngoài".
- **Ghi chú diễn giả (khoảng 75 âm tiết):** bài toán sắp xếp đã xong với 1 288 ms. Bài toán kết nối còn cách làm thô của mạch 1: vòng lặp lồng quét bảng đăng ký học 5 000 lần, 220 410 ms. Kết nối theo khối đúng với mọi điều kiện, quét quan hệ trong một lần cho mỗi nhóm khối; mạch 5 dùng con số 4 810 ms của nó làm mốc.
- **Quyết định:** thêm. **Số đếm:** 0. **note-topic-id:** `lec-13-topic-11`. **Mục tiêu:** 3.

#### `lec13-s04-01` — Hai tính chất của bài toán kết nối

- **Mạch / bước:** mạch 4, bước 4.
- **Mục đích:** nêu ba tính chất; tính chất 2 dẫn tới kết nối theo khối, tính chất 3 dẫn tới các cải tiến của mạch 5.
- **Việc của sinh viên:** nói tính chất nào đúng cho mọi $\theta$, tính chất nào chỉ cho kết nối bằng.
- **Đối tượng trung tâm:** bảng `Tính chất | Hệ quả` ba hàng.
- **Sản phẩm; bằng chứng:** ở `s04-03`, chỉ ra tính chất 2 trong ý tưởng.
- **Mặt trang (v8, khớp deck):**
  - "**Nhắc lại:** $r\bowtie_\theta s$, bộ nhớ $M$ khối."
  - "Vòng lặp lồng, $M=3$: quét $s$ 5 000 lần, 220 410 ms."
  - bảng không hàng tiêu đề: $\theta$ tùy ý | xét mọi cặp; $\theta(t_r,t_s)$ chỉ xét hai bản ghi | khối $s$ ghép cả nhóm $r$ đã nạp
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** tính chất 1: không chỉ mục hay thứ tự nào trả lời được một $\theta$ tùy ý, nên một cặp chỉ loại được sau khi xét chính nó. Tính chất 2: $\theta$ không phụ thuộc vị trí, nên một khối của $s$ ghép được với mọi bản ghi của $r$ đang ở bộ nhớ. Ví dụ của tính chất 1: $\theta$ là một hàm $f(t_r,t_s)$ do người dùng viết. Tính chất 2 viết thành Mệnh đề 13.18 (trang kế); tính chất 3 viết thành Mệnh đề 13.19: với hàm $g$ bất kỳ trên miền của $A$, kết nối bằng là hợp rời của các $r_i\bowtie s_i$ với $r_i$, $s_i$ gồm bản ghi có $g(A)=i$; mạch 5 dùng nó với $g(v)=v$ (chỉ mục) và $g=h$ (băm). Nguồn: ghi chú §4.1, MĐ 13.19.
- **Sửa v6:** D4-1: hàng 2 "khối $s$ ghép cả nhóm $r$ đã nạp" (giữ ô ≤ 6 chữ, CELL6); hàng 3 thêm "$g$ tùy ý".
- **Sửa v8:** F4-1: bỏ hàng $g(A)$; thêm dòng vòng lặp lồng 5 000 lần, 220 410 ms; tiêu đề "Hai tính chất…"; ghi chú diễn giả sửa câu Tính chất 3.
- **Quyết định:** thêm; MĐ 13.19 lên mặt trang ở hàng ba của bảng ("chỉ cặp cùng $g(A)$ khớp"), dùng lại qua HQ 13.30 ở `s05-10`.
- **Số đếm:** 35 (`deck_lint`, v8, trước 33; trần 40). **note-topic-id:** `lec-13-topic-11`. **Mục tiêu:** 3.

#### `lec13-s04-02` — Phân rã theo nhóm khối

- **Mạch / bước:** mạch 4, bước 4 (tính chất 2 thành công thức; công thức trung tâm, NT31).
- **Mục đích:** cho công thức mà tính đúng của kết nối theo khối dùng.
- **Việc của sinh viên:** đếm số tập $B_j\bowtie_\theta C_k$ trên hai quan hệ nhỏ.
- **Đối tượng trung tâm:** MĐ 13.18.
- **Dữ kiện kế thừa:** $r$, $s$ nhỏ (`s01-09`).
- **Sản phẩm; bằng chứng:** 6 ô chia 35 cặp, 5 cặp khớp.
- **Mặt trang (v6, khớp deck):**
  - "**Mệnh đề.**"
  - $$r\bowtie_\theta s=\bigcup\nolimits_{j}\bigcup\nolimits_{k}\underbrace{B_j\bowtie_\theta C_k}_{(1)}$$
  - chú giải `.formula-legend`: "(1) nhóm $B_j$, khối $C_k$"
  - "35 cặp, 5 cặp khớp."
  - "**Trực quan.** Nhóm rời nhau phủ $r$, khối rời nhau phủ $s$: mỗi cặp ở đúng một ô."
- **Hình:** `phan-ra-nhom-khoi-slide.svg` (mới, v4; dùng lại làm lớp 0 của `luoi-theo-khoi-run`): lưới 7 × 5 chấm (hàng: bản ghi của $r$, cột: bản ghi của $s$) chia 6 ô theo nhóm $B_1$ (a3, b1, d8, d13), $B_2$ (f7, m5, q6) và khối $C_1$ (aA, bG), $C_2$ (cL, dN), $C_3$ (mB); số cặp trong ô "8", "8", "4" / "6", "6", "3"; 5 chấm khớp tô đậm; nhãn "B₁", "B₂", "C₁", "C₂", "C₃".
- **Ghi chú diễn giả:** với $M=4$: $\ell=2$ nhóm, $b_s=3$ khối, nên $2\cdot3=6$ ô; $7\cdot5=35$ cặp, 5 cặp khớp. Các khối của $r$ chia thành nhóm rời nhau $B_1,\ldots,B_\ell$, các khối của $s$ là $C_1,\ldots,C_{b_s}$; các tập trong hợp đôi một rời nhau. Mỗi $t_r$ nằm trong đúng một nhóm, mỗi $t_s$ trong đúng một khối, nên mỗi cặp thuộc đúng một tích $B_j\times C_k$; bản ghi ghép thuộc vế trái khi và chỉ khi nó thuộc $B_j\bowtie_\theta C_k$ của đúng cặp $(j,k)$ đó. Mệnh đề không cần $\theta$ là phép so bằng, nên kết nối theo khối dùng được với mọi $\theta$. Nguồn: ghi chú MĐ 13.18 và chứng minh.
- **Sửa v6:** D4-2, D4-3, D4-4: công thức `\bigcup\nolimits_j\bigcup\nolimits_k`, không `\substack`, không $\ell$; "Trực quan." thành lập luận phủ và rời; dòng thay số "35 cặp, 5 cặp khớp" (bỏ "6 ô" để giữ trần 30, hình ghi sáu ô); hình H10.
- **Quyết định:** thêm.
- **Số đếm:** 30 (`deck_lint`, v6, trước 26; trần 30). **note-topic-id:** `lec-13-topic-11`. **Mục tiêu:** 3.

#### `lec13-s04-03` — Một lần quét $s$ phục vụ cả nhóm $M-2$ khối của $r$

- **Mạch / bước:** mạch 4, bước 5 (ý tưởng; tiêu đề dạng câu 14 âm tiết).
- **Mục đích:** nêu giới hạn của vòng lặp lồng bằng con số và ý tưởng so với nó.
- **Việc của sinh viên:** so số lần quét $s$ của hai cách trên hình.
- **Đối tượng trung tâm:** bộ nhớ $M$ khối: $M-2$ cho nhóm của $r$, 1 cho $s$, 1 ra.
- **Dữ kiện kế thừa:** 220 410 ms (`s01-10`); tính chất 2 (`s04-01`).
- **Sản phẩm; bằng chứng:** nói được số lần quét $s$ là $\lceil b_r/(M-2)\rceil$ thay cho $n_r$.
- **Mặt trang (v8, khớp deck):**
  - "Vòng lặp lồng, $M=3$: quét $s$ 5 000 lần."
  - "Kết nối theo khối (block nested-loop join): mỗi nhóm $M-2$ khối quét $s$ một lần."
  - $$\tD\ell=\Bigl\lceil\frac{b_r}{M-2}\Bigr\rceil,\qquad M=3:\ \tD\ell=100,\quad M=20:\ \tD\ell=6$$
  - $$5\,000\xrightarrow{\ \div50\ }100\xrightarrow{\ \div18\ }6$$
- **Hình:** `bo-nho-theo-khoi-slide.svg` (mục 5): hai hàng cùng tỉ lệ, vòng lặp lồng: một khối $r$ vẽ 50 ô bản ghi, một ô tô đậm nhãn "1 bản ghi", và "quét s: 5 000 lần" (v5); kết nối theo khối với cùng $M=3$: "nhóm: 1 khối", "đệm s", "ra" và "quét s: 100 lần" (v4, cùng $M$ với hàng trên).
- **Ghi chú diễn giả:** vòng lặp lồng tốn 220 410 ms. Bộ nhớ chia $M-2$ khối cho nhóm của $r$, một khối cho $s$, một khối ra. Tương tự vòng lặp lồng, nhưng mỗi lần quét $s$ phục vụ cả một nhóm $M-2$ khối của $r$ thay cho một bản ghi. Theo Mệnh đề 13.18, ghép mỗi nhóm với mọi khối của $s$ là đủ. Với $M=20$, bộ nhớ giữ 18 khối, tức 900 bản ghi sinh viên cùng lúc. Gọi tắt là kết nối theo khối. Nguồn: ghi chú §4.2, câu mở §4.
- **Sửa v6:** D4-5: hình H11 (ngoặc $(M-2)+1+1=M$); `alt` theo `<desc>`.
- **Sửa v7:** Thêm $M=20$: $\ell=6$.
- **Sửa v8:** F4-3: công thức $5\,000\to100\to6$; hình lớp `jn-h310` (điều phối viên kiểm chữ ≥ 18 px).
- **Quyết định:** thêm.
- **Số đếm:** 24 (`deck_lint`, v8, trước 24; trần 30). **note-topic-id:** `lec-13-topic-12`. **Mục tiêu:** 3.

#### `lec13-s04-04` — Thuật toán: kết nối theo khối

- **Mạch / bước:** mạch 4, bước 6 (listing).
- **Mục đích:** viết ba thủ tục với ba nhãn bước dùng ở `s04-05` và `s04-07`.
- **Việc của sinh viên:** chỉ ra dòng định vị của mỗi nhóm và của mỗi lần quét $s$.
- **Đối tượng trung tâm:** KẾT-NỐI-THEO-KHỐI, NẠP-NHÓM, GHÉP-KHỐI.
- **Sản phẩm; bằng chứng:** chạy được ở `s04-05`; đếm được $2\ell$ lần định vị ở `s04-08`.
- **Mặt trang (v8, khớp deck):**
  - "**Đầu vào:** $r$ (ngoài), $s$ (trong), $\theta$, $M\ge3$; **Đầu ra:** $r\bowtie_\theta s$."

```
KẾT-NỐI-THEO-KHỐI(r, s, θ, M)
  ℓ ← ⌈bᵣ/(M − 2)⌉
  với j ← 1..ℓ:
    Bⱼ ← NẠP-NHÓM(r, j) ▷ nạp nhóm j
    định vị tới khối đầu của s
    với k ← 1..bₛ:          ▷ quét s
      đọc khối Cₖ vào đệm của s
      GHÉP-KHỐI(Bⱼ, Cₖ)    ▷ ghép khối
  chuyển khối ra cuối nếu còn bản ghi
```


```
NẠP-NHÓM(r, j)
  định vị tới khối kế tiếp của r
  đọc tối đa M − 2 khối liền nhau
  trả các bản ghi đã đọc

GHÉP-KHỐI(B, C)
  với mỗi tᵣ ∈ B, mỗi tₛ ∈ C:
    nếu θ(tᵣ, tₛ):
      thêm tᵣ·tₛ vào khối ra
      khối ra đầy: chuyển đi
```

  - "**Trường hợp biên:** $b_r\le M-2$: một nhóm, quét $s$ một lần."
- **Mật độ trang listing:** cột trái 9, cột phải 8 dòng (4 + 4); v3 sửa thụt lề GHÉP-KHỐI: kiểm khối ra đầy ngay sau mỗi lần thêm; thủ tục dài nhất 9 dòng; chữ ngoài `<pre>` khoảng 26.
- **Ghi chú diễn giả:** $r$ và $s$ nằm trên các khối liền nhau. Dừng: vòng ngoài chạy đúng $\ell$ lần, vòng trong đúng $b_s$ lần. GHÉP-KHỐI là vòng lặp lồng trong bộ nhớ, không tốn I/O. Với $M=3$, mỗi lần quét $s$ phục vụ một khối của quan hệ ngoài, vẫn tốt hơn một bản ghi. Nguồn: ghi chú TL 13.20; DSC §15.5.2, tr. 705–706.
- **Sửa v6:** D4-6: `NẠP-NHÓM(r)` không tham số $j$; "▷ quét s" cuối dòng `với k ← 1..bₛ:`.
- **Sửa v6c:** `deck-acc-v3.md` điểm 2: `NẠP-NHÓM(r, j)` ở lời gọi và tiêu đề thủ tục, như Thuật toán 13.20 (đảo lại D4-6 của v6); không trang chạy tay nào khác gọi tên này.
- **Sửa v7:** D4-6 (điều phối viên): giữ `NẠP-NHÓM(r, j)`; dòng cuối "chuyển khối ra cuối nếu còn bản ghi".
- **Sửa v8:** F4-4: bác phần bỏ $j$ (điều phối viên, NT3); chỉ thêm lề trong khung mã.
- **Quyết định:** thêm; tiêu đề dùng tên gọi tắt của ghi chú.
- **Số đếm:** 21 (`deck_lint`, v8, trước 21; trần 40). **note-topic-id:** `lec-13-topic-12`. **Mục tiêu:** 3.

#### `lec13-s04-05` — Ví dụ: kết nối theo khối trên hai quan hệ nhỏ ▶

- **Mạch / bước:** mạch 4, bước 6 (chạy tay ngay sau listing).
- **Mục đích:** điền sáu ô của lưới theo thứ tự thuật toán đi; đếm 10 lần truyền, 4 lần định vị.
- **Việc của sinh viên:** dự đoán bản ghi xuất ở mỗi ô trước khi bấm.
- **Đối tượng trung tâm:** lưới 2 nhóm × 3 khối.
- **Dữ kiện kế thừa:** $r$, $s$ nhỏ (`s01-09`); MĐ 13.18 (`s04-02`); listing (`s04-04`).
- **Sản phẩm; bằng chứng:** năm bản ghi đúng ô; hai số đếm.
- **Mặt trang (v7, khớp deck):**
  - "Mỗi khối 2 bản ghi, $M=4$: nhóm 2 khối, $\tD\ell=2$; $b_r=4$, $b_s=3$."
  - "$2\cdot3+4=10$ lần truyền; $2\cdot2=4$ lần định vị."
- **Hình:** chồng lớp `luoi-theo-khoi-run-0..6.svg` (mục 5); mỗi lớp ghi bộ đếm cộng dồn "truyền · định vị": lớp 1–6 lần lượt "3 · 2", "4 · 2", "5 · 2", "8 · 4", "9 · 4", "10 · 4".
- **Fragment** (7 lượt): (1) *nạp nhóm 1*, *quét s*, *ghép khối* với $C_1$: a3A, b1G; (2) $C_2$: d8N, d13N; (3) $C_3$: trống; (4) *nạp nhóm 2*, $C_1$: trống; (5) $C_2$: trống; (6) $C_3$: m5B; (7) dòng số đếm.
- **Ghi chú diễn giả:** bộ đếm sau từng lần đọc: (1, 1), (2, 1) khi *nạp nhóm 1*; (3, 2), (4, 2), (5, 2) khi quét $s$; (6, 3), (7, 3) khi *nạp nhóm 2*; (8, 4), (9, 4), (10, 4). $r$ chia thành [a3, b1], [d8, d13], [f7, m5], [q6], nên $b_r=4$, $\ell=\lceil4/2\rceil=2$; $s$ thành $C_1$ = [aA, bG], $C_2$ = [cL, dN], $C_3$ = [mB]. Đọc $r$ một lần (4 khối) và quét $s$ hai lần ($2\cdot3$); mỗi nhóm một lần định vị để nạp nhóm và một lần để bắt đầu quét $s$. Năm bản ghi xuất khớp kết quả ở mạch 1. Nguồn: ghi chú VD 13.9; DSC Hình 15.8, tr. 710.
- **Sửa v6:** D4-7: dòng đầu thêm "$b_r=4$, $b_s=3$"; hình H12 (dải bộ nhớ, nhãn bước); `alt` theo `<desc>`.
- **Sửa v7:** `alt` theo `<desc>` của hình mới.
- **Quyết định:** thêm.
- **Số đếm:** 19 (`deck_lint`, v7, trước 19; trần 30). **note-topic-id:** `lec-13-topic-12`. **Mục tiêu:** 3.

#### `lec13-s04-06` — Cài đặt kết nối theo khối

- **Mạch / bước:** mạch 4, bước 7 (điểm cần lưu ý; mã ở ghi chú §4.3 và `ket_noi.py`).
- **Mục đích:** nêu hai chỗ dễ sai khi cài đặt và một ứng dụng của nhóm $M-2$ khối (MySQL, NX 13.24).
- **Việc của sinh viên:** chạy `ket_noi_theo_khoi` với `vet` và đối chiếu với lưới.
- **Đối tượng trung tâm:** `nap_nhom`, `ghep_khoi`, `ket_noi_theo_khoi`.
- **Mặt trang (v7, khớp deck):**
  - mục: "Nhóm cuối có thể dưới $M-2$ khối."
  - mục: "Mỗi nhóm định vị về $C_1$ rồi quét trọn $s$: $2\ell$ lần định vị."
  - mục: "MySQL trước 8.0.20: `join_buffer_size` là nhóm $M-2$ khối."
  - mục: "Khối ra đầy: chuyển cho phép toán kế, không tính."
- **Ghi chú diễn giả:** `bang` là `theta` của kết nối bằng trên thành phần đầu; `vet` ghi bộ (nhóm, khối của $s$, bản ghi xuất). `ket_noi_theo_khoi` gọi `dia.dinh_vi(tep_s[0])` trước mỗi lần quét $s$, nên số lần định vị đếm được là $2\ell$, khớp Mệnh đề 13.22. Bản ghi ghép của kết nối tự nhiên bỏ thành phần đầu của $t_s$ (thuộc tính chung giữ một lần). Chạy trên hai quan hệ nhỏ với $M=4$ cho 10 lần truyền, 4 lần định vị. Nguồn: ghi chú §4.3; `ket_noi.py`, `check_practice.py`.
- **Sửa v6:** Rà độ chính xác (điểm 2): bỏ vế "thiếu bước này, nhóm sau sót $C_1$", thay bằng "rồi quét trọn $s$: $2\ell$ lần định vị" (MĐ 13.22).
- **Sửa v7:** Thêm "Khối ra đầy: chuyển cho phép toán kế, không tính."
- **Quyết định:** thêm.
- **Số đếm:** 39 (`deck_lint`, v7, trước 29; trần 40). **note-topic-id:** `lec-13-topic-13`. **Mục tiêu:** 3.

#### `lec13-s04-07` — Tính đúng: kết nối theo khối

- **Mạch / bước:** mạch 4, bước 8 (bất biến).
- **Mục đích:** chứng minh thuật toán xuất đúng $r\bowtie_\theta s$, mỗi bản ghi một lần, với mọi $\theta$.
- **Việc của sinh viên:** kiểm bất biến sau nhóm 1 trên lưới `s04-05`.
- **Đối tượng trung tâm:** bất biến theo $j$.
- **Kiến thức đầu vào:** MĐ 13.18 (`s04-02`).
- **Sản phẩm; bằng chứng:** chỉ ra vế duy trì cần "mỗi nhóm gặp mọi khối của $s$".
- **Mặt trang (v9, khớp deck):**
  - "**Bất biến:** sau nhóm $j$, đã xuất $(B_1\cup\cdots\cup B_j)\bowtie_\theta s$."
  - bảng không hàng tiêu đề: khởi tạo | $j=0$: rỗng; duy trì | mọi $k$: hàng $j$ hợp thành $B_j\bowtie_\theta s$; kết thúc | $B_1\cup\cdots\cup B_{\ell}=r$
  - "Phi ví dụ: đọc $s$ một lượt, chia cho hai nhóm."
- **Ghi chú diễn giả (khoảng 160 âm tiết):** Kết thúc: mỗi bản ghi ghép xuất đúng một lần. Phi ví dụ: d8N, d13N là bản ghi ghép (d, 8, N), (d, 13, N). Vế duy trì dùng Mệnh đề 13.18. Đầu ra chứa mỗi bản ghi đúng một lần. Duy trì: hợp các $B_j\bowtie_\theta C_k$ theo $k$ là $B_j\bowtie_\theta s$ chỉ khi $k$ chạy qua mọi khối của $s$, và rời với phần của các nhóm trước, nên không bản ghi nào xuất hai lần. Phi ví dụ: quét $s$ đúng một lần và chia khối của $s$ cho các nhóm theo thứ tự (nhóm 1 chỉ gặp $C_1$, nhóm 2 gặp $C_2$, $C_3$) vi phạm điều kiện "mỗi nhóm gặp mọi khối của $s$" và bỏ sót (d, 8, N), (d, 13, N) ở ô (1, $C_2$). Không bước nào dùng dạng của $\theta$. Nguồn: ghi chú MĐ 13.21 và chứng minh; phi ví dụ sau VD 13.9.
- **Sửa v6:** D4-10: ô duy trì dẫn lại phân rã.
- **Sửa v7:** Phi ví dụ nêu cặp bị mất (d8N, d13N).
- **Sửa v8:** F4-7: hình mới `phi-vi-du-theo-khoi.svg` (H33, lớp `jn-h230`), dòng "Phi ví dụ: quét $s$ một lần cho cả hai nhóm."
- **Sửa v9:** G4-2: "Phi ví dụ: đọc $s$ một lượt, chia cho hai nhóm." (nhãn "bất biến vỡ" là việc của người vẽ hình, chưa làm).
- **Quyết định:** thêm; v3 đưa phi ví dụ của ghi chú lên mặt trang: nó cho thấy vì sao mỗi nhóm phải quét lại toàn bộ $s$; `NOTES150` dự kiến.
- **Số đếm:** 30 (`deck_lint`, v9, trước 30; trần 30). **note-topic-id:** `lec-13-topic-14`. **Mục tiêu:** 3.

#### `lec13-s04-08` — Chi phí: kết nối theo khối

- **Mạch / bước:** mạch 4, bước 8 (chi phí; công thức trung tâm, NT31, NT-DSFA-3).
- **Mục đích:** đếm lần truyền và lần định vị theo hai nhãn bước; thay số.
- **Việc của sinh viên:** điền bảng; thay số cho hai bảng mẫu với $M=3$, sinh viên ngoài.
- **Đối tượng trung tâm:** $\ell\,b_s+b_r$ và $2\ell$.
- **Dữ kiện kế thừa:** 10 và 4 (`s04-05`, v5 không lặp lại trên trang này); 220 410 ms (`s01-10`).
- **Sản phẩm; bằng chứng:** 40 100, 200, 4 810 ms; so với 220 410 ms và 58 ms.
- **Mặt trang (v10, khớp deck):**
  - $$\underbrace{\tD\ell\,b_s}_{(1)}+\underbrace{b_r}_{(2)}\qquad\qquad 2\tD\ell$$
  - chú giải `.formula-legend`: "truyền: (1) *quét s*, (2) *nạp nhóm* · định vị: $\tD\ell$ nạp, $\tD\ell$ quét"
  - bảng `Cách (sinh viên ngoài) | Truyền | Định vị | ms`: vòng lặp lồng | $2\,000\,100$ | $5\,100$ | $220\,410$; theo khối, $M=3$ | $100\cdot400+100=40\,100$ | $200$ | $4\,810$; tốt nhất: $b_r\le M-2$ ($M\ge102$) | $500$ | $2$ | $58$
  - $$T=0{,}1\,b+4\,S:\quad 40\,100\cdot0{,}1+200\cdot4=4\,810$$
  - "**Trực quan.** Một lần quét $s$ cho cả $M-2$ khối của $r$."
- **Ghi chú diễn giả:** mô hình: $r$, $s$ trên khối liền nhau, không tính lần ghi kết quả. Mỗi nhóm một lần định vị để nạp và một lần để bắt đầu quét $s$; *nạp nhóm j* đọc tối đa $M-2$ khối, tổng $b_r$. Khi $b_r\le M-2$, $\ell=1$: $b_r+b_s$ lần truyền và 2 lần định vị, ít nhất có thể vì mỗi khối phải được đọc ít nhất một lần. Thời gian hai bảng mẫu, $M=3$: $4\,010+800=4\,810$ ms, nhanh hơn vòng lặp lồng khoảng 46 lần vì bảng đăng ký học được quét 100 lần thay cho 5 000 lần. Bộ đệm kết nối `join_buffer_size` của MySQL trước 8.0.20 đóng vai $M-2$ khối (NX 13.24). Nguồn: ghi chú MĐ 13.22, VD 13.10, NX 13.24; DSC §15.5.2, tr. 706.
- **Sửa v6:** D4-12: tiêu đề cột "Cách (sinh viên ngoài)"; "Trực quan." nói cơ chế $M-2$.
- **Sửa v7:** Hàng $b_r\le M-2$ ($M\ge102$).
- **Sửa v8:** F4-8: "tốt nhất: $b_r\le M-2$".
- **Sửa v10:** công thức $T=0{,}1\,b+4\,S$: $40\,100\cdot0{,}1+200\cdot4=4\,810$.
- **Quyết định:** thêm; v5 (R4-1): hàng vòng lặp lồng cùng cách xếp (sinh viên ngoài), hàng tốt nhất có ms ($M\ge102$), chú giải tách $2\ell$, bỏ hàng quan hệ nhỏ.
- **Số đếm:** 40 (`deck_lint`, v10, trước 40; trần 40). **note-topic-id:** `lec-13-topic-14`. **Mục tiêu:** 3, 4.

#### `lec13-s04-09` — Ví dụ: chọn quan hệ ngoài, câu hỏi

- **Mạch / bước:** mạch 4, bước 8 (đánh giá trên bảng mẫu); câu hỏi của mạch (NT33).
- **Mục đích:** lộ hai hiểu nhầm: "lần truyền gần bằng nhau nên như nhau" và "quan hệ nhiều bản ghi nên ở ngoài như vòng lặp lồng".
- **Việc của sinh viên:** tính $\ell$, lần truyền, lần định vị cho hai cách và chọn.
- **Đối tượng trung tâm:** hai cách đặt quan hệ ngoài với $M=3$.
- **Dữ kiện kế thừa:** công thức `s04-08`; hàng "đăng ký học ngoài" của `s01-10`.
- **Sản phẩm; bằng chứng:** câu trả lời có số, kiểm ở `s04-10`.
- **Mặt trang:**
  - "$M=3$: sinh viên 100 khối, đăng ký học 400 khối."
  - "Vòng lặp lồng: sinh viên ngoài 220 410 ms, đăng ký học ngoài 141 640 ms."
  - "**Câu hỏi:** bảng ngoài nào nhanh hơn? sinh viên · đăng ký học · như nhau"
- **Hình:** không.
- **Ghi chú diễn giả:** Với $M=3$, mỗi nhóm một khối. Gợi ý nói nếu lớp cần: so cả lần truyền lẫn lần định vị; bảng sinh viên 100 khối, bảng đăng ký học 400 khối. Phương án "như nhau" đến từ số lần truyền gần bằng nhau ($40\,100$ và $40\,400$); phương án "bảng đăng ký học" mang sang kết quả của vòng lặp lồng ở mạch 1, nơi đặt bảng nhiều bản ghi ngoài giảm lần truyền. Nguồn: ghi chú VD 13.10, câu tự kiểm tra 2 của §4.
- **Quyết định:** thêm; câu hỏi của mạch 4 theo `outline.md` §14.
- **Số đếm:** khoảng 40 (trần 40). **note-topic-id:** `lec-13-topic-14`. **Mục tiêu:** 3, 5.

#### `lec13-s04-10` — Ví dụ: chọn quan hệ ngoài, lời giải

- **Mạch / bước:** mạch 4, bước 8; lời giải câu hỏi của mạch; HQ 13.23.
- **Mục đích:** cho bảng bốn hàng ($M=3$, $M=20$, hai cách) và quy tắc chọn quan hệ ngoài kèm giả thiết.
- **Việc của sinh viên:** đọc bảng; nêu giả thiết của quy tắc.
- **Đối tượng trung tâm:** bảng `$M$ | Quan hệ ngoài | $\ell$ | Lần truyền | Lần định vị | ms`.
- **Sản phẩm; bằng chứng:** 4 810 so với 7 240 ms; 298 so với 454 ms.
- **Mặt trang (v10, khớp deck):**
  - bảng `$M$ | Ngoài | $\ell$ | Truyền | Định vị | ms`: 3 | sinh viên | 100 | 40 100 | 200 | 4 810; 3 | đăng ký học | 400 | 40 400 | 800 | 7 240; 20 | sinh viên | 6 | 2 500 | 12 | 298; 20 | đăng ký học | 23 | 2 700 | 46 | 454
  - "**Lời giải:** sinh viên; truyền gần bằng, định vị 200, 800."
  - $$\ell\,b_s:\ 100\cdot400=400\cdot100=40\,000$$
  - "**Hệ quả.** $b_r\le b_s$ và $M-2$ chia hết $b_r$: $r$ làm ngoài."
  - "**Chứng minh.**"
  - $$\frac{b_rb_s}{M-2}+b_r\ \le\ \Bigl\lceil\frac{b_s}{M-2}\Bigr\rceil b_r+b_s,\qquad \frac{2b_r}{M-2}\le2\Bigl\lceil\frac{b_s}{M-2}\Bigr\rceil$$
  - $$\lceil x\rceil\ge x,\quad b_r\le b_s;\qquad M-2\mid b_r\ \Rightarrow\ \lceil b_r/(M-2)\rceil=b_r/(M-2)$$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** $M=3$: lần truyền gần bằng nhau, $40\,100$ và $40\,400$; $M=20$: $2\,500$, 12 lần định vị so với $2\,700$, 46. Hệ quả 13.23 cũng đúng khi $b_r\le M-2$. So với vòng lặp lồng (220 410 ms), $M=3$ nhanh hơn khoảng 46 lần. Với $M=3$, mỗi nhóm một khối, nên số lần quét quan hệ trong bằng số khối của quan hệ ngoài: 400 lần quét 100 khối thay cho 100 lần quét 400 khối. Không có giả thiết chia hết, quy tắc có thể sai: $b_r=19$, $b_s=36$, $M=20$: đặt $r$ ngoài cần 2 nhóm, $2\cdot36+19=91$ lần truyền; đặt $s$ ngoài cũng 2 nhóm, $2\cdot19+36=74$. Với $M=20$, 2 500 lần truyền là con số của Tình huống 01.2. Nguồn: ghi chú HQ 13.23, VD 13.10.
- **Sửa v6:** D4-13: Lời giải rút gọn; Hệ quả phát biểu lại; "Chứng minh." một dòng hiển thị; ghi chú diễn giả thêm câu giải nghĩa hai vế.
- **Sửa v7:** Lời giải nêu lý do: truyền gần bằng, định vị 200 và 800.
- **Sửa v8:** F4-11: hai công thức hiển thị $\ell\,b_s$ và $\lceil x\rceil\ge x$, $b_r\le b_s$.
- **Sửa v10:** công thức thêm $M-2\mid b_r\Rightarrow\lceil b_r/(M-2)\rceil=b_r/(M-2)$.
- **Quyết định:** thêm.
- **Số đếm:** 39 (`deck_lint`, v10, trước 39; trần 40). **note-topic-id:** `lec-13-topic-14`. **Mục tiêu:** 3, 5.

#### `lec13-s04-11` — Bài tập: kết nối với bộ nhớ không giới hạn

- **Mạch / bước:** mạch 4, bước 10 (bài tập cuối mạch; chỉ đề).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 13.4):** $r$, $s$ không chỉ mục, chưa sắp; bộ nhớ không giới hạn."
  - danh sách hai mục: "(a) cách tính ít thao tác I/O nhất;" "(b) bộ nhớ cần dùng."
- **Ghi chú diễn giả:** Bài tập 13.4, DSC Practice Exercise 15.5, tr. 737. Gợi ý: trường hợp $\ell=1$ của Mệnh đề 13.22 và Hệ quả 13.23. Lời giải tóm tắt: giữ cả quan hệ nhỏ hơn trong bộ nhớ, đọc quan hệ lớn hơn từng khối; $b_r+b_s$ lần truyền, nhỏ nhất có thể; bộ nhớ $\min(b_r,b_s)+2$ khối. Hai bảng mẫu: $M=102$, 58 ms. Nguồn: ghi chú Bài tập 13.4.
- **Quyết định:** thêm.
- **Số đếm:** khoảng 30 (trần 60). **note-topic-id:** `lec-13-topic-14`. **Mục tiêu:** 3.

### Mạch 5 — Kết nối dùng chỉ mục, trộn, băm và băm lai (`#/5`, 18 trang, 35 phút)

Bốn cải tiến của kết nối theo khối theo thứ tự của người dùng, mỗi cái một vòng ngắn của NT-DSFA-14 bước 9 (ý tưởng, mã giả, chạy tay, chi phí, ví dụ trên hai bảng mẫu): kết nối dùng chỉ mục (`s05-01` … `s05-04`), kết nối trộn (`s05-05` … `s05-09`), kết nối băm (`s05-10` … `s05-14`), kết nối băm lai (`s05-15` … `s05-17`, không chạy tay: chạy tay trên hai quan hệ nhỏ chỉ khác kết nối băm ở phân hoạch 0, một câu ở ghi chú diễn giả `s05-16`). Mỗi cụm mở bằng giới hạn có số của cách trước. Tên mạch dạng ngắn (`outline.md` R10, mục 12).

#### `lec13-s05-00` — Kết nối dùng chỉ mục, trộn, băm và băm lai (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang (v8, khớp deck):**
  - "Ba cách tìm cặp khớp không quét lại quan hệ trong; mỗi cách cần một điều kiện."
  - "chỉ mục trả lời θ · hai bảng đã sắp · so bằng, hàm băm · quan hệ dựng · giữ phân hoạch 0"
- **Ghi chú diễn giả (khoảng 80 âm tiết):** với $M=3$, kết nối theo khối đọc 40 100 khối, 4 810 ms, để lấy 10 000 bản ghi ghép, vì mỗi lượt đăng ký khớp đúng một sinh viên. Bốn cách sau tìm các cặp khớp mà không quét lại quan hệ trong: tra chỉ mục, sắp cả hai quan hệ, phân hoạch bằng hàm băm; mỗi cách cần một điều kiện. Mạch 6 đặt cả năm thuật toán lên cùng hai bảng.
- **Sửa v7:** Lời dẫn mạch nêu điều kiện chung của ba cách.
- **Sửa v8:** F5-1: dòng từ khóa nêu điều kiện của từng cách.
- **Quyết định:** thêm. **Số đếm:** 0. **note-topic-id:** `lec-13-topic-15`. **Mục tiêu:** 4.

#### `lec13-s05-01` — Tra chỉ mục thay cho quét lại quan hệ trong

- **Mạch / bước:** mạch 5, cải tiến 1 (dùng chỉ mục), giới hạn và ý tưởng (tiêu đề dạng câu 10 âm tiết).
- **Mục đích:** nêu trường hợp kết nối theo khối thua (quan hệ ngoài còn vài bản ghi) và ý tưởng tra chỉ mục.
- **Việc của sinh viên:** so hai cách đọc trên hình: 2 lần tra so với một lượt quét 400 khối.
- **Đối tượng trung tâm:** một lần tra cho mỗi $t_r$.
- **Dữ kiện kế thừa:** B+-Tree $h_i=4$ trên bảng đăng ký học (`s01-07`); 44 ms một lượt quét.
- **Sản phẩm; bằng chứng:** nêu được điều kiện "chỉ mục trả lời được $\theta$".
- **Mặt trang:**
  - "Còn 2 sinh viên: theo khối vẫn quét 400 khối, 44 ms."
  - "Kết nối dùng chỉ mục (indexed nested-loop join): mỗi $t_r$ một lần tra trên $s$."
- **Hình:** `tra-chi-muc-slide.svg` (sửa, v4; mục 5): B+-Tree cao 4, ba tầng trong tô xám, nhãn "ở bộ đệm"; mỗi lần tra đọc 1 lá và 2 khối dữ liệu; bộ đếm "6 lần đọc", "24,6 ms"; bên phải, cùng tỉ lệ, dải 400 khối, nhãn "quét: 44 ms".
- **Ghi chú diễn giả:** phép chọn theo tên; hai sinh viên còn lại sau một phép chọn. Tương tự vòng lặp lồng, nhưng thay việc quét $s$ bằng một lần tra cho mỗi bản ghi $t_r$. Với kết nối bằng, đây là Mệnh đề 13.19 với $g(v)=v$: chỉ mục trả đúng phần $s_i$ cùng giá trị. Gọi tắt là kết nối dùng chỉ mục. Nguồn: ghi chú §5.1; DSC §15.5.3, tr. 707–708.
- **Sửa v6:** D5-12: hình H13 ("sau phép chọn", "2 lượt đăng ký"); `alt` theo `<desc>`.
- **Quyết định:** thêm.
- **Số đếm:** 27 (`deck_lint`, v6, trước 27; trần 30). **note-topic-id:** `lec-13-topic-15`. **Mục tiêu:** 4.

#### `lec13-s05-02` — Thuật toán: kết nối dùng chỉ mục

- **Mạch / bước:** mạch 5, cải tiến 1, mã giả.
- **Mục đích:** viết listing với hai nhãn *tra*, *ghép*; nêu loại $\theta$ chỉ mục trả lời được.
- **Việc của sinh viên:** chọn thủ tục tra cho $r.A=s.A$ và cho $s.A\le t_r.B$.
- **Đối tượng trung tâm:** KẾT-NỐI-DÙNG-CHỈ-MỤC.
- **Kiến thức đầu vào:** TÌM, TÌM-KHOẢNG, TRA-BĂM-TĨNH (Bài 12).
- **Sản phẩm; bằng chứng:** chạy được ở `s05-03`.
- **Mặt trang:**
  - "**Đầu vào:** $r$; chỉ mục trên $s$ trả lời được $\theta$: so bằng hay so khoảng (B+-Tree)."
  - một cột `<pre>`:

```
KẾT-NỐI-DÙNG-CHỈ-MỤC(r, s)
  với mỗi khối của r, mỗi tᵣ trong khối:
    T ← các tₛ ∈ s thỏa θ(tᵣ, tₛ)       ▷ tra
        bằng TÌM, TÌM-KHOẢNG hay TRA-BĂM-TĨNH
    với mỗi tₛ ∈ T:
      thêm tᵣ·tₛ vào khối ra             ▷ ghép
```

  - "**Nhắc lại:** TÌM, TÌM-KHOẢNG, TRA-BĂM-TĨNH (Bài 12)."
  - "**Tính đúng:** mỗi $t_r$ tra một lần; *tra* trả đủ các $t_s$ thỏa $\theta$."
- **Mật độ trang listing:** một cột 6 dòng; chữ ngoài `<pre>` khoảng 38.
- **Ghi chú diễn giả:** phép so bằng dùng B+-Tree hay chỉ mục băm, phép so khoảng chỉ dùng B+-Tree. TÌM, TÌM-KHOẢNG là Thuật toán 12.14, 12.15; TRA-BĂM-TĨNH là Thuật toán 12.24. Với phép so bằng trên khóa của $s$, *tra* là TÌM(gốc, $t_r.A$); khi nhiều bản ghi của $s$ cùng giá trị, TÌM-KHOẢNG với $lb=ub=t_r.A$; với $s.A\le t_r.B$, TÌM-KHOẢNG(gốc, $-\infty$, $t_r.B$). Kết nối trộn và kết nối băm không dùng được cho phép so khoảng (câu tự kiểm tra 3 của §5). Dừng: mỗi bản ghi của $r$ được tra đúng một lần. Nguồn: ghi chú TL 13.25.
- **Quyết định:** thêm.
- **Số đếm:** khoảng 38 (trần 40). **note-topic-id:** `lec-13-topic-15`. **Mục tiêu:** 4.

#### `lec13-s05-03` — Ví dụ: kết nối dùng chỉ mục trên hai quan hệ nhỏ ▶

- **Mạch / bước:** mạch 5, cải tiến 1, chạy tay ngay sau listing.
- **Mục đích:** chạy bảy lần *tra*; thấy cL của $s$ không bao giờ được đọc.
- **Việc của sinh viên:** dự đoán kết quả *tra* cho f7 và q6.
- **Đối tượng trung tâm:** bảng vết bảy hàng.
- **Dữ kiện kế thừa:** $r$, $s$ nhỏ (`s01-09`); listing `s05-02`.
- **Sản phẩm; bằng chứng:** 7 lần tra, 5 có kết quả.
- **Mặt trang (v6, khớp deck):**
  - bảng `$t_r$ | *tra* trả | *ghép*`: a3 | aA | a3A; b1 | bG | b1G; d8 | dN | d8N; d13 | dN | d13N; f7 | — | —; m5 | mB | m5B; q6 | — | —
  - "7 lần tra, $n_r=7$; cL không được đọc."
- **Hình:** không (bảng vết).
- **Fragment** (8 lượt): bảy hàng `<tr class="fragment">` theo *tra* rồi *ghép*; lượt 8 dòng kết quả.
- **Ghi chú diễn giả:** *tra* trả rỗng cho f7, q6; 5 bản ghi ghép. Bản ghi ghép viết gọn như hình chạy tay: a3A là (a, 3, A). *tra* trả aA, bG, dN, dN, rỗng, mB, rỗng; *ghép* nối $t_r$ với bản ghi trả về. Chỉ mục trên $s.A$ trả đúng các bản ghi cùng giá trị; d8 và d13 cùng tra ra dN. Kết quả là năm bản ghi của mạch 1. Số lần tra bằng $n_r$, không phụ thuộc kích thước của $s$, nên cách này có lợi khi $r$ nhỏ. Nguồn: ghi chú VD 13.11.
- **Sửa v6:** D5-22: dòng cuối "7 lần tra, $n_r=7$; cL không được đọc."
- **Quyết định:** thêm; bảy hàng ≤ 8 hàng (NT-DSFA-7).
- **Số đếm:** 28 (`deck_lint`, v6, trước 27; trần 40). **note-topic-id:** `lec-13-topic-15`. **Mục tiêu:** 4.

#### `lec13-s05-04` — Chi phí: kết nối dùng chỉ mục

- **Mạch / bước:** mạch 5, cải tiến 1, tính đúng và chi phí (MĐ 13.26; công thức trung tâm, NT31).
- **Mục đích:** đếm chi phí và chỉ ra khi nào cách này thắng kết nối theo khối.
- **Việc của sinh viên:** thay số cho ba trường hợp.
- **Đối tượng trung tâm:** $b_r(t_T+t_S)+n_r\,c_s$.
- **Dữ kiện kế thừa:** $h_i=4$ (`s01-07`), 2 lượt đăng ký mỗi sinh viên (`s01-05`); 4 810 ms, 44 ms.
- **Sản phẩm; bằng chứng:** 123 410, 61 910 ms; 24,6 so với 44 ms.
- **Mặt trang (v6, khớp deck):**
  - $$\underbrace{b_r(t_S+t_T)}_{(1)}+\underbrace{n_r\,c_s}_{(2)}$$
  - chú giải `.formula-legend`: "(1) đọc $r$ · (2) $n_r$ lần tra $c_s=(h_i+2)(t_S+t_T)$"
  - bảng `$r$ | Bộ đệm | $c_s$ | Tổng (ms)`: 5 000 sinh viên | rỗng | $(4+2)\cdot4{,}1=24{,}6$ | $410+123\,000=123\,410$; 2 sinh viên ở bộ nhớ | nút trong | $3\cdot4{,}1=12{,}3$ | $2\cdot12{,}3=24{,}6$
  - "**Trực quan.** Mỗi $t_r$ một lần tra; thắng quét khi $n_r\le3$ (đệm nút trong), $n_r\le1$ (đệm rỗng)."
- **Ghi chú diễn giả:** hai sinh viên đã ở bộ nhớ sau phép chọn, nên không có số hạng đọc $r$. Mô hình: mỗi khối của $r$ đọc ở vị trí riêng. Bảng sinh viên với nút trong ở bộ đệm: 61 910 ms. Hai sinh viên: 24,6 ms so với 44 ms của một lượt quét. Mỗi lần tra ít nhất một lần định vị. Tính đúng: mỗi lần tra trả đúng $\{t_s\in s:\theta(t_r,t_s)\}$ và bước *ghép* xuất mọi bản ghi ghép của tập đó; mỗi $t_r$ xét một lần. Một lần tra đọc 4 nút và trung bình 2 khối bản ghi, mỗi khối một lần định vị: $c_s=(h_i+2)(t_S+t_T)$. Với cả bảng sinh viên, kết nối theo khối $M=3$ (4 810 ms) nhanh hơn cả hai trường hợp, vì 5 000 lần tra, mỗi lần ba lần định vị trở lên. Nguồn: ghi chú MĐ 13.26, VD 13.12, NX 12.20.
- **Sửa v6:** D5-12 và rà độ chính xác (điểm 1): bảng thêm cột "Bộ đệm" (giữ ô ≤ 6 chữ); hàng "2 sinh viên ở bộ nhớ"; "Trực quan." ghi hai mốc $n_r\le3$ (đệm nút trong), $n_r\le1$ (đệm rỗng).
- **Quyết định:** thêm; số 123 410 ms theo ghi chú (`outline.md` ghi 102 910, mục 12).
- **Số đếm:** 39 (`deck_lint`, v6, trước 40; trần 40). **note-topic-id:** `lec-13-topic-15`. **Mục tiêu:** 4.

#### `lec13-s05-05` — Hai quan hệ đã sắp: ghép từng nhóm cùng giá trị

- **Mạch / bước:** mạch 5, cải tiến 2 (kết nối trộn), giới hạn và ý tưởng (tiêu đề dạng câu 11 âm tiết).
- **Mục đích:** nêu giới hạn của hai cách trước bằng số; ý tưởng một lượt song song như TRỘN.
- **Việc của sinh viên:** chỉ trên hình nhóm $G_s$ và vị trí hai con trỏ.
- **Đối tượng trung tâm:** hai cột đã sắp, nhóm cùng giá trị.
- **Dữ kiện kế thừa:** TRỘN (`s01-02`); sắp xếp–trộn (mạch 2); 100 lần quét (`s04-10`).
- **Sản phẩm; bằng chứng:** nói được vì sao mỗi quan hệ chỉ đọc một lần.
- **Mặt trang (v8, khớp deck):**
  - "Theo khối, $M=3$: bảng đăng ký học bị quét 100 lần, $4\,810$ ms."
  - "Kết nối trộn (merge join): một lượt như TRỘN qua $r$, $s$ đã sắp."
- **Hình:** `ket-noi-tron-slide.svg` (mục 5): nhóm $G_s$ = {dN}, $u_r$ ở d8, $u_s$ ở mB với nhãn "sau nhóm", đường "ghép nhóm" d8–dN, d13–dN; hàng a, b nhãn "đã ghép"; cL xám, nhãn "không ghép".
- **Ghi chú diễn giả:** hai quan hệ đã sắp theo $A$; lượt đi song song qua cả hai. Kết nối dùng chỉ mục trả ít nhất một lần định vị cho mỗi bản ghi ngoài, 123,41 s ở `s05-04`. Nếu cả hai quan hệ đã sắp theo $A$, các bản ghi cùng giá trị nằm liền nhau; lượt song song đi qua các giá trị theo thứ tự tăng, tại mỗi giá trị ghép nhóm của $r$ với nhóm của $s$. Quan hệ chưa sắp được sắp trước bằng sắp xếp–trộn của mạch 2. Nguồn: ghi chú §5.2; DSC §15.5.4, tr. 708–709.
- **Sửa v8:** F5-3: thêm $4\,810$ ms.
- **Quyết định:** thêm.
- **Số đếm:** 27 (`deck_lint`, v8, trước 25; trần 30). **note-topic-id:** `lec-13-topic-16`. **Mục tiêu:** 4.

#### `lec13-s05-06` — Thuật toán: kết nối trộn

- **Mạch / bước:** mạch 5, cải tiến 2, mã giả.
- **Mục đích:** viết bốn thủ tục với ba nhãn *lấy nhóm*, *bỏ qua*, *ghép nhóm*.
- **Việc của sinh viên:** chỉ ra vì sao $u_r$ không bao giờ lùi.
- **Đối tượng trung tâm:** KẾT-NỐI-TRỘN, LẤY-NHÓM, BỎ-QUA-NHỎ-HƠN, GHÉP-NHÓM.
- **Sản phẩm; bằng chứng:** chạy được ở `s05-07`.
- **Mặt trang (v7, khớp deck):**
  - "**Đầu vào:** $r$, $s$ theo $A$ (sắp trước nếu chưa); **Giả thiết:** mỗi nhóm $G_s$ vừa bộ nhớ."

```
KẾT-NỐI-TRỘN(r, s)
  uᵣ, uₛ ← bản ghi đầu của r, s
  trong khi r và s còn bản ghi:
    (Gₛ, uₛ) ← LẤY-NHÓM(s, uₛ)
                         ▷ lấy nhóm
    v ← giá trị A của Gₛ
      ▷ vₖ: A của nhóm thứ k
    uᵣ ← BỎ-QUA-NHỎ-HƠN(r, uᵣ, v)
                         ▷ bỏ qua
    uᵣ ← GHÉP-NHÓM(r, uᵣ, Gₛ, v)
      ▷ ghép nhóm
      ▷ Gₛ duyệt lại cho mỗi tᵣ
```


```
LẤY-NHÓM(s, uₛ)
  Gₛ ← bản ghi liên tiếp từ uₛ
       cùng A với bản ghi tại uₛ
  trả Gₛ, vị trí ngay sau nhóm

BỎ-QUA-NHỎ-HƠN(r, uᵣ, v)
  khi bản ghi tại uᵣ có A < v:
    tăng uᵣ
  trả uᵣ

GHÉP-NHÓM(r, uᵣ, Gₛ, v)
  khi bản ghi tᵣ tại uᵣ có A = v:
    với mỗi tₛ ∈ Gₛ: xuất tᵣ·tₛ
    tăng uᵣ
  trả uᵣ
```

- **Mật độ trang listing:** cột trái 12 dòng (7 + dòng trống + 4), cột phải 9 dòng (3 + dòng trống + 5); thủ tục dài nhất 7 dòng; chữ ngoài `<pre>` khoảng 21.
- **Ghi chú diễn giả:** dừng: mỗi vòng tăng $u_s$ ít nhất 1, $u_r$ không giảm. Nhóm $G_s$ không vừa bộ nhớ thì được ghép với các bản ghi cùng giá trị của $r$ bằng kết nối theo khối. Trong `ket_noi_tron`, hai vòng `while` sau `lay_nhom` là BỎ-QUA-NHỎ-HƠN và GHÉP-NHÓM. Nguồn: ghi chú TL 13.27; `ket_noi.py`.
- **Sửa v6:** D5-14: chú thích `▷ vₖ: nhóm thứ k`.
- **Sửa v7:** Chú thích `▷` cho $v$ và cho GHÉP-NHÓM, mỗi dòng một lý do.
- **Quyết định:** thêm.
- **Số đếm:** 18 (`deck_lint`, v7, trước 18; trần 40). **note-topic-id:** `lec-13-topic-16`. **Mục tiêu:** 4.

#### `lec13-s05-07` — Ví dụ: kết nối trộn hai quan hệ nhỏ ▶

- **Mạch / bước:** mạch 5, cải tiến 2, chạy tay ngay sau listing.
- **Mục đích:** chạy năm vòng; thấy *bỏ qua* vượt f7 và q6 không được xét.
- **Việc của sinh viên:** dự đoán $u_r$ sau mỗi vòng.
- **Đối tượng trung tâm:** bảng vết năm hàng.
- **Dữ kiện kế thừa:** $r$ ở vị trí 1 tới 7: a3, b1, d8, d13, f7, m5, q6; listing `s05-06`.
- **Sản phẩm; bằng chứng:** năm hàng đúng; năm bản ghi.
- **Mặt trang (khi hiện hết):**

| $G_s$ | $u_r$ | *bỏ qua* tới | *ghép nhóm* | $u_r$ sau |
|---|---:|---:|---|---:|
| aA | 1 | 1 | a3A | 2 |
| bG | 2 | 2 | b1G | 3 |
| cL | 3 (d8) | 3 | — (d8 > c) | 3 |
| dN | 3 | 3 | d8N, d13N | 5 |
| mB | 5 | 6 | m5B | 7 |

  - "$s$ hết: q6 không xét; 5 bản ghi ghép."
- **Hình:** không (bảng vết; hình `s05-05` là ảnh của hàng 4).
- **Fragment** (6 lượt): năm hàng `<tr class="fragment">`; lượt 6 dòng cuối.
- **Ghi chú diễn giả:** hàng mB: *bỏ qua* bỏ f7. Cột $G_s$ là kết quả của *lấy nhóm*; vị trí 3 của $r$ là d8. Hàng 3: nhóm cL không có bản ghi của $r$ cùng giá trị, nên *ghép nhóm* không xuất gì và $u_r$ đứng yên ở d8. Hàng 4: cả hai bản ghi d của $r$ ghép với nhóm chỉ có dN, nên $u_r$ tăng 2. Kết quả: năm bản ghi của mạch 1. Nguồn: ghi chú VD 13.13, hình `ket-noi-tron.svg`.
- **Quyết định:** thêm.
- **Số đếm:** khoảng 28 (trần 40; bản ghi trong ô được đếm). **note-topic-id:** `lec-13-topic-16`. **Mục tiêu:** 4.

#### `lec13-s05-08` — Tính đúng: kết nối trộn

- **Mạch / bước:** mạch 5, cải tiến 2, bất biến (MĐ 13.28(a)).
- **Mục đích:** chứng minh kết nối trộn xuất đúng $r\bowtie s$, dùng hai giả thiết "đã sắp".
- **Việc của sinh viên:** chỉ ra vế dùng "$r$ đã sắp" và vế dùng "$s$ đã sắp".
- **Đối tượng trung tâm:** bất biến theo giá trị $v_k$ của $s$.
- **Sản phẩm; bằng chứng:** kiểm bất biến ở hàng 4 của `s05-07`.
- **Mặt trang:**
  - "**Bất biến:** đầu ra đủ cặp khớp có $A<v_k$; trước $u_r$: $A<v_k$."
  - bảng hai cột, không hàng tiêu đề:
    - "khởi tạo" | "rỗng";
    - "duy trì" | "*bỏ qua*: $s$ không có giá trị giữa $v_{k-1}$, $v_k$ ($s$ đã sắp); *ghép nhóm*: $A=v_k$ liền nhau ($r$ đã sắp)";
    - "kết thúc" | "$s$ hết: $r$ còn lại không khớp".
- **Ghi chú diễn giả (khoảng 160 âm tiết):** Kết thúc khi hết một quan hệ: mọi giá trị còn lại của quan hệ kia không khớp. $v_k$ là giá trị $A$ của nhóm thứ $k$; nhóm cùng giá trị của $r$ nằm liền nhau vì $r$ đã sắp. $v_k$ là giá trị thứ $k$ của $s$; khởi tạo với $k=1$; kết thúc: khi một quan hệ hết, không còn cặp khớp. Bất biến đầy đủ còn vế: mọi bản ghi của $r$ trước $u_r$ có $A\le v_{k-1}$, từ $u_r$ trở đi có $A>v_{k-1}$. Duy trì: *bỏ qua* vượt các bản ghi có $v_{k-1}<A<v_k$, không khớp bản ghi nào của $s$; *ghép nhóm* xuất đúng các cặp giá trị $v_k$ và để $u_r$ ở bản ghi đầu có $A>v_k$. Kết thúc: nếu $s$ hết, mọi giá trị của $s$ đã xử lý; nếu $r$ hết, các giá trị còn lại của $s$ không còn bản ghi để ghép. Không khối nào đọc lại vì $G_s$ ở bộ nhớ và $u_r$ không lùi. Nguồn: ghi chú MĐ 13.28 và chứng minh.
- **Quyết định:** thêm; `NOTES150` dự kiến.
- **Số đếm:** khoảng 39 (trần 40). **note-topic-id:** `lec-13-topic-16`. **Mục tiêu:** 4.

#### `lec13-s05-09` — Chi phí: kết nối trộn trên hai bảng mẫu

- **Mạch / bước:** mạch 5, cải tiến 2, chi phí (MĐ 13.28(b)(c); NT31 bằng bảng thành phần) và ví dụ trên hai bảng mẫu.
- **Mục đích:** cộng chi phí sắp, ghi, trộn; cho thấy phần sắp chiếm gần hết khi $M=3$.
- **Việc của sinh viên:** cộng từng cột; so với 4 810 ms của kết nối theo khối.
- **Đối tượng trung tâm:** bảng năm phần và hàng tổng, $M=3$.
- **Dữ kiện kế thừa:** 6 800 và 6 268 (`s02-11`); Định lý 13.10.
- **Sản phẩm; bằng chứng:** 9 100, 8 436, 34 654 ms.
- **Mặt trang (v8, khớp deck):**
  - "**Mô hình:** $b_b=1$; $r$: đăng ký học."
  - $$\underbrace{b_r+b_s}_{(1)},\qquad \underbrace{\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil}_{(2)}\qquad b_r=400,\ b_s=100$$
  - chú giải `.formula-legend`: "đã sắp: (1) lần truyền · (2) lần định vị"
  - $$500\cdot0{,}1+500\cdot4=2\,050\ \text{ms}$$
  - bảng `Chưa sắp, $M=3$ | Truyền | Định vị`: sắp, ghi $r$ | 7 200 | 6 668; sắp, ghi $s$ | 1 400 | 1 268; trộn | 500 | 500; Tổng, $34\,654$ ms | 9 100 | 8 436
  - "**Trực quan.** Sắp chiếm 8 600 trong 9 100 lần truyền."
- **Ghi chú diễn giả:** $r$ là bảng đăng ký học, $s$ là bảng sinh viên, nên mỗi nhóm $G_s$ một bản ghi. Đã sắp: $b_r+b_s$ lần truyền, cùng số lần định vị, $50+2\,000=2\,050$ ms, nhanh hơn kết nối theo khối (4 810 ms với $M=3$). Chưa sắp: cộng chi phí sắp và ghi bản đã sắp. Bảng sinh viên với $M=3$: $D=34$, $p=6$; $1\,300$ lần truyền, $2\cdot34+100\cdot11=1\,168$ lần định vị. Tổng $910+33\,744=34\,654$ ms. $M=25$: 6 410 ms. Trộn thẳng: khi tổng số đoạn của hai phép sắp trước lượt cuối không quá $M-1$, lượt cuối đưa bản ghi thẳng vào kết nối trộn, bớt $2(b_r+b_s)$ lần truyền; $M=25$: $16+4=20\le24$, còn 1 500 lần truyền, 2 310 ms (Yu 2021, trang chiếu 22–23). Nguồn: ghi chú MĐ 13.28, VD 13.14.
- **Sửa v6:** D5-15: ghi chú diễn giả thêm $7\,200=6\,800+400$, $1\,400=1\,300+100$ (kiểm: $D=34$, $p=6$, $100\cdot13=1\,300$).
- **Sửa v8:** F5-4: "$r$: đăng ký học".
- **Quyết định:** thêm; bảng thành phần thay công thức có nhãn (NT31).
- **Số đếm:** 39 (`deck_lint`, v8, trước 35; trần 40). **note-topic-id:** `lec-13-topic-16`. **Mục tiêu:** 4.

#### `lec13-s05-10` — Phân hoạch băm

- **Mạch / bước:** mạch 5, cải tiến 3 (kết nối băm), giới hạn, định nghĩa và tính chất (Đ 13.29, HQ 13.30).
- **Mục đích:** định nghĩa phân hoạch băm; cho thấy cặp khớp nằm trong cùng cặp phân hoạch.
- **Việc của sinh viên:** tính $h$ của a, d, m, q; xếp sáu bản ghi vào ba cặp phân hoạch.
- **Đối tượng trung tâm:** ba cặp $(s_i, r_i)$.
- **Dữ kiện kế thừa:** 8 600 trong 9 100 lần truyền dành cho việc sắp (`s05-09`); MĐ 13.19 (hàng ba của bảng `s04-01`).
- **Sản phẩm; bằng chứng:** $s_1$ = {aA, dN, mB}, $r_1$ = {a3, d8, d13, m5}.
- **Mặt trang (v8, khớp deck):**
  - "Trộn, $M=3$: sắp tốn 8 600 lần truyền."
  - "**Định nghĩa.** Phân hoạch băm (hash partitioning): $r_i$ gồm $t\in r$ có $h(t.A)=i$; $s_i$: cùng $h$."
  - $$r\bowtie_{r.A=s.A}s=\bigcup_{i=0}^{n_h-1}\underbrace{\bigl(r_i\bowtie_{r.A=s.A}s_i\bigr)}_{(1)}$$
  - $$t_r.A=t_s.A\ \Rightarrow\ h(t_r.A)=h(t_s.A);\quad i\ne j:\ r_i\cap r_j=\varnothing=s_i\cap s_j$$
  - chú giải `.formula-legend`: "(1) chỉ cặp cùng $i$"
- **Hình:** `phan-hoach-bam-slide.svg`: ba cặp $s_i$, $r_i$ với nhãn "h = 0", "h = 1", "h = 2"; nhãn "cùng h" trên mũi tên phân hoạch; nhãn "h: chữ cái mod 3" trên đầu hình; trong ô chữ cái của bản ghi: $s_0$, $r_0$: c, f; $s_1$, $r_1$: a, d, m; $s_2$, $r_2$: b, q; mũi tên "dựng rồi dò", không mũi tên chéo; v4 bỏ nhãn "vừa bộ nhớ" (lộ lời giải câu hỏi `s05-12`, NT33).
- **Ghi chú diễn giả:** kết nối trộn trên hai bảng chưa sắp, $M=3$, tốn 9 100 lần truyền, 8 600 trong số đó để sắp và ghi. Công thức chỉ ghép cặp có cùng chỉ số $i$. Hình dùng $h$ = thứ tự chữ cái mod 3. Kết nối bằng chỉ cần các bản ghi cùng giá trị gặp nhau, không cần thứ tự giữa các giá trị: Mệnh đề 13.19 với $g=h$. $h(a)=1$, $h(b)=2$, $h(c)=0$, $h(d)=1$, $h(f)=0$, $h(m)=13\bmod3=1$, $h(q)=17\bmod3=2$. Phi ví dụ: phân hoạch $s$ bằng $h_2$ = thứ tự mod 2 vi phạm "cùng hàm $h$": bG vào $s_0$, b1 vào $r_2$, mất (b, 1, G), (d, 8, N), (d, 13, N). Chiều ngược của hệ quả không đúng: a, d, m cùng ở $s_1$ nhưng khác giá trị. Nguồn: ghi chú Đ 13.29, HQ 13.30; DSC §15.5.5, tr. 710–711.
- **Sửa v6:** D5-13, D5-25: hình H14 ("a = 1, d = 4", "cùng A, cùng h"); `alt` theo `<desc>`.
- **Sửa v7:** Thêm $t_r.A=t_s.A\Rightarrow h(t_r.A)=h(t_s.A)$; hình lớp `jn-h230`.
- **Sửa v8:** F5-6: thêm $i\ne j:\ r_i\cap r_j=\varnothing=s_i\cap s_j$ cùng dòng kéo theo.
- **Quyết định:** thêm; "quan hệ dựng", "quan hệ dò" lên mặt trang ở `s05-11` để trang này dưới trần.
- **Số đếm:** 28 (`deck_lint`, v8, trước 28; trần 30). **note-topic-id:** `lec-13-topic-17`. **Mục tiêu:** 4.

#### `lec13-s05-11` — Thuật toán: kết nối băm

- **Mạch / bước:** mạch 5, cải tiến 3, mã giả.
- **Mục đích:** viết bốn thủ tục với ba nhãn *phân hoạch*, *dựng*, *dò*.
- **Việc của sinh viên:** chỉ ra quan hệ nào nằm trọn trong bộ nhớ ở bước *dựng*.
- **Đối tượng trung tâm:** KẾT-NỐI-BĂM, PHÂN-HOẠCH, DỰNG, DÒ.
- **Sản phẩm; bằng chứng:** chạy được ở `s05-12`.
- **Mặt trang (v8, khớp deck):**
  - "Kết nối băm (hash join): quan hệ dựng (build input) $s$ (bảng nhỏ hơn), quan hệ dò (probe input) $r$."
  - "**Giả thiết:** $(n_h+1)\,b_b\le M$; không tràn: mỗi $s_i$ vừa bộ nhớ."

```
KẾT-NỐI-BĂM(r, s)
  s₀, …, s[nₕ−1] ← PHÂN-HOẠCH(s)
                        ▷ phân hoạch
  r₀, …, r[nₕ−1] ← PHÂN-HOẠCH(r)
  với i ← 0..nₕ − 1:  ▷ hợp: r ⋈ s
    Wᵢ ← DỰNG(sᵢ)       ▷ dựng
    DÒ(rᵢ, Wᵢ)  ▷ dò: xuất đúng rᵢ ⋈ sᵢ

PHÂN-HOẠCH(x)
  đọc x theo lô b<sub>b</sub> khối
  mỗi bản ghi t: thêm vào lô ra h(t.A)
    lô ra đầy: ghi nối vào phân hoạch
  ghi các lô ra còn bản ghi
```


```
DỰNG(sᵢ)
  W ← bảng băm rỗng theo h′
      ▷ h′ ≠ h: mọi bản ghi của sᵢ cùng h
  đọc sᵢ, chèn mỗi bản ghi vào W
  trả W

DÒ(rᵢ, Wᵢ)
  đọc rᵢ từng khối; với mỗi tᵣ:
    mỗi tₛ ở thùng h′(tᵣ.A) của Wᵢ:
      nếu tₛ.A = tᵣ.A: xuất tᵣ·tₛ
```

- **Mật độ trang listing:** cột trái 12 dòng (6 + dòng trống + 5), cột phải 9 dòng (4 + dòng trống + 4); thủ tục dài nhất 6 dòng; chữ ngoài `<pre>` khoảng 31.
- **Ghi chú diễn giả:** $h'$ khác $h$ vì mọi bản ghi của $s_i$ có cùng $h(A)=i$: bảng băm dùng lại $h$ dồn cả phân hoạch vào một thùng. DÒ so chính giá trị $A$, vì một phân hoạch chứa nhiều giá trị. Dừng: PHÂN-HOẠCH đọc mỗi quan hệ một lần; vòng dựng, dò chạy đúng $n_h$ lần. Gói thực hành dùng từ điển Python làm bảng băm. Nguồn: ghi chú TL 13.31; `ket_noi.py`.
- **Sửa v6:** D5-10: chú thích `▷ h′ ≠ h: mọi bản ghi của sᵢ cùng h` ở dòng riêng.
- **Sửa v7:** Giả thiết $(n_h+1)\,b_b\le M$; bảo đảm đúng đưa vào chú thích `▷` (hợp, dò).
- **Sửa v8:** F5-7: Giả thiết định nghĩa "không tràn"; "(bảng nhỏ hơn)"; DÒ "đọc rᵢ từng khối".
- **Quyết định:** thêm.
- **Số đếm:** 30 (`deck_lint`, v8, trước 22; trần 40). **note-topic-id:** `lec-13-topic-17`. **Mục tiêu:** 4.

#### `lec13-s05-12` — Ví dụ: kết nối băm hai quan hệ nhỏ ▶

- **Mạch / bước:** mạch 5, cải tiến 3, chạy tay ngay sau listing; câu hỏi của mạch (NT33).
- **Mục đích:** chạy *dựng*, *dò* cho ba cặp phân hoạch; lộ hiểu nhầm "cả hai phân hoạch phải vừa bộ nhớ".
- **Việc của sinh viên:** trả lời câu hỏi sau cặp 0; dự đoán bản ghi xuất ở cặp 1, 2.
- **Đối tượng trung tâm:** $W_0$, $W_1$, $W_2$ và các lần dò.
- **Dữ kiện kế thừa:** ba cặp phân hoạch (`s05-10`); listing `s05-11`.
- **Sản phẩm; bằng chứng:** chọn $s_i$ có lý do; năm bản ghi.
- **Mặt trang (v8, khớp deck):**
  - "**Câu hỏi:** phân hoạch nào phải vừa bộ nhớ: $r_i$, $s_i$ hay cả hai?"
  - "**Lời giải:** $s_i$ (cùng bảng băm) phải vừa bộ nhớ; DÒ đọc $r_i$ từng khối."
- **Hình:** chồng lớp `phan-hoach-bam-run-0..3.svg` (mục 5): lớp 0: ba cặp như `s05-10`, nhãn "dựng" trên mỗi $s_i$, "dò" trên mỗi $r_i$ (v4), hộp "bộ nhớ" chưa chia ngăn (v5: không lộ lời giải); lớp 1: hộp bộ nhớ hiện hai ngăn "$W_i$" và "đệm dò", $W_0$ = {cL} trong ngăn $W_i$, $r_i$ đi qua ngăn "đệm dò" từng khối, f7 dò, nhãn "không khớp"; lớp 2: $W_1$ = {aA, dN, mB}, a3, d8, d13, m5 dò, bốn bản ghi xuất, nhãn "a3: chỉ khớp aA"; lớp 3: $W_2$ = {bG}, b1 xuất (b, 1, G), q6 "không khớp".
- **Fragment** (4 lượt): (1) lớp 1, *dựng* $W_0$, *dò* $r_0$; (2) dòng "**Lời giải:**"; (3) lớp 2; (4) lớp 3.
- **Ghi chú diễn giả:** $n_h=3$. DỰNG giữ cả $s_i$ trong bảng băm. Phương án sai: $r_i$ (nghĩ quan hệ dò lớn hơn nên nặng hơn); "cả hai" (nghĩ DÒ cũng nạp trọn $r_i$). Trong $W_1$, a3 chỉ ghép aA dù dN, mB cùng phân hoạch, vì DÒ so chính giá trị $A$. Kết quả năm bản ghi như mạch 1. Vì vậy quan hệ nhỏ hơn nên làm quan hệ dựng. Nguồn: ghi chú VD 13.15, MĐ 13.32 (giả thiết).
- **Sửa v6:** D5-24: hình H15; `alt` theo `<desc>`.
- **Sửa v8:** F5-8: lời giải ở lượt bấm cuối (fragment 4); hình H34, `alt` theo `<desc>`; ghi chú diễn giả sửa thứ tự lượt.
- **Quyết định:** thêm; câu hỏi của mạch 5 theo `outline.md` §14, đặt như một bước của chạy tay (E9); bảng vết của ghi chú vượt trần chữ (bản ghi trong ô được đếm), nên vẽ thành hình chồng lớp (NT30).
- **Số đếm:** 29 (`deck_lint`, v8, trước 29; trần 30). **note-topic-id:** `lec-13-topic-17`. **Mục tiêu:** 4.

#### `lec13-s05-13` — Chi phí: kết nối băm

- **Mạch / bước:** mạch 5, cải tiến 3, tính đúng và chi phí (MĐ 13.32; công thức trung tâm, NT31 bằng bảng thành phần có nhãn).
- **Mục đích:** đếm ba lần đọc ghi mỗi khối; nêu điều kiện bộ nhớ.
- **Việc của sinh viên:** thay số cho $M=20$.
- **Đối tượng trung tâm:** $\le3(b_r+b_s)+4n_h$ lần truyền.
- **Dữ kiện kế thừa:** listing `s05-11`.
- **Sản phẩm; bằng chứng:** 1 520 lần truyền, 356 lần định vị, 1 576 ms.
- **Mặt trang (v8, khớp deck):**
  - "**Mô hình:** băm đều, không tràn, bỏ qua khối đệm dò."
  - $$n_h\ge\lceil b_s/M\rceil,\quad \bigl(\lceil b_s/M\rceil+1\bigr)\,b_b\le M\ \Rightarrow\ M^2\ge b_s b_b+M b_b$$
  - bảng `Phần | Truyền | Định vị`: (1) *phân hoạch*, đọc | $b_r+b_s$ | $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$; (2) *phân hoạch*, ghi | $\le b_r+b_s+2n_h$ | $\le\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil+2n_h$; (3) *dựng*, *dò* | $\le b_r+b_s+2n_h$ | $2n_h$; Tổng | $\le3(b_r+b_s)+4n_h$ | $\le2(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil)+4n_h$
  - $$\begin{aligned}&b_r=400,\ b_s=100,\ M=20,\ n_h=5,\ b_b=3:\\ &500+510+510=1\,520,\qquad 2(134+34)+20=356\\ &M\gtrsim\sqrt{b_s b_b}=\sqrt{300}\approx17{,}3\le20\end{aligned}$$
  - "**Trực quan.** Mỗi khối: đọc, ghi, đọc lại."
- **Ghi chú diễn giả:** một lượt phân hoạch đủ khi $M$ cỡ $\sqrt{b_s b_b}$. $n_h=\lceil b_s/M\rceil$; điều kiện một lượt: $\lceil b_s/M\rceil+1\le\lfloor M/b_b\rfloor$. $M=20$: $152+1\,424=1\,576$ ms. Tính đúng: hai quan hệ chia bằng cùng $h$, nên theo hệ quả ở `s05-10`, $r\bowtie s$ là hợp rời các $r_i\bowtie s_i$; DỰNG đưa mọi bản ghi của $s_i$ vào $W_i$, DÒ xuất đúng $r_i\bowtie s_i$. Số hạng $2n_h$ là khối chưa đầy cuối mỗi phân hoạch. Khi mọi phân hoạch gồm khối đầy và chia hết cho $b_b$, số lần truyền đúng bằng $3(b_r+b_s)$ (MĐ 13.32(d)). $M=20$: lô vào và năm lô ra cần $6b_b\le20$, nên $b_b=\lfloor20/6\rfloor=3$; điều kiện $5+1\le6$. Nguồn: ghi chú MĐ 13.32, VD 13.16; DSC §15.5.5, tr. 712–713.
- **Sửa v6:** D5-8, D5-9: dòng Mô hình có $n_h$, $(n_h+1)b_b\le M$, $M$ cỡ $\sqrt{b_sb_b}$; ghi chú diễn giả thêm điều kiện $M^2\ge b_sb_b+Mb_b$, $\sqrt{300}\approx17{,}3$ và giả thiết bỏ qua bảng băm, khối đệm dò.
- **Sửa v6c:** `deck-acc-v3.md` điểm 3: Mô hình ghi $n_h\ge\lceil b_s/M\rceil$ như Mệnh đề 13.32; ghi chú diễn giả giữ $n_h=\lceil b_s/M\rceil=5$ là giá trị chọn trong ví dụ.
- **Sửa v7:** Mô hình rút gọn; điều kiện bộ nhớ thành công thức hiển thị $M^2\ge b_sb_b+Mb_b$.
- **Sửa v8:** F5-11: thêm dòng $M\gtrsim\sqrt{300}\approx17{,}3\le20$.
- **Quyết định:** thêm; số theo cận trên của ghi chú (1 576 ms, mục 12).
- **Số đếm:** 32 (`deck_lint`, v8, trước 32; trần 40). **note-topic-id:** `lec-13-topic-17`. **Mục tiêu:** 4.

#### `lec13-s05-14` — Ví dụ: kết nối băm trên hai bảng mẫu

- **Mạch / bước:** mạch 5, cải tiến 3, ví dụ, so sánh và trường hợp hỏng (NX 13.33).
- **Mục đích:** so kết nối băm với kết nối theo khối ở ba mức bộ nhớ; nêu phân hoạch đệ quy và tràn.
- **Việc của sinh viên:** giải thích vì sao với $M=20$ kết nối theo khối vẫn nhanh hơn.
- **Đối tượng trung tâm:** bảng ba hàng.
- **Dữ kiện kế thừa:** 298 ms (`s04-10`); công thức `s05-13`.
- **Sản phẩm; bằng chứng:** 1 576 so với 298 ms; 24 650 ms ($M=3$); dữ liệu gấp 100 lần, $M=400$: 42 082 so với 105 208 ms (VD 13.18, v4).
- **Mặt trang (v10, khớp deck):**
  - "Phân hoạch đệ quy (recursive partitioning): mỗi lượt chia mỗi phần thành $\lfloor M/b_b\rfloor-1$ phần."
  - "Tràn bảng băm (hash-table overflow): $s_i$ lệch, quá lớn; chia tiếp bằng hàm băm khác."
  - bảng `Cách | $M$ | $n_h$ | $b_b$ | Truyền | Định vị | ms`: băm | 20 | 5 | 3 | ≤ 1 520 | ≤ 356 | ≤ 1 576; theo khối | 20 | — | — | 2 500 | 12 | 298; băm, đệ quy | 3 | — | 1 | 6 500 | 6 000 | 24 650; theo khối | 3 | — | — | 40 100 | 200 | 4 810; băm, gấp 100 | 400 | $\lceil10\,000/400\rceil=25$ | $\lfloor400/26\rfloor=15$ | ≤ 150 100 | ≤ 6 768 | ≤ 42 082; theo khối | 400 | — | — | 1 050 000 | 52 | 105 208
  - $$\begin{aligned}&M=3:\ q=\lceil\log_2(100/3)\rceil=6\\ &2\cdot500\cdot6+500=6\,500,\quad 2\cdot500\cdot6=6\,000\end{aligned}$$
  - "**Diễn giải:** $M=20$: băm thua ở định vị; gấp 100: băm nhanh 2,5 lần."
- **Ghi chú diễn giả:** Hàng $M=3$: phân hoạch đệ quy 6 lượt; mỗi lượt chia mỗi phần thành $\lfloor M/b_b\rfloor-1=2$ phần, $\lceil\log_2(100/3)\rceil=6$ lượt, $2\cdot500\cdot6+500=6\,500$ lần truyền, $6\,000$ lần định vị. Hàng $M=25$ ($n_h=4$, $b_b=5$, 1 015,6 ms) ở `s05-17`. Gấp 100 lần (VD 13.18): $b_r=40\,000$, $b_s=10\,000$, $M=400$; theo khối $\ell=26$: $1\,050\,000$ lần truyền, 52 lần định vị, $105\,208$ ms; băm $n_h=25$, $b_b=15$: nhiều nhất $150\,100$ lần truyền, $6\,768$ lần định vị, $42\,082$ ms. Kết nối băm đọc ghi mỗi khối ba lần; kết nối theo khối quét quan hệ trong $\ell$ lần, nên băm ít lần truyền hơn khi $\ell$ lớn hơn nhiều 3, còn thời gian phụ thuộc thêm lần định vị. Tràn: chia tiếp $s_i$ quá lớn, hay thêm khoảng 20% phân hoạch (hệ số dự phòng, fudge factor); nhiều bản ghi cùng giá trị thì cả hai cách thất bại (Tình huống 13.2). Nguồn: ghi chú VD 13.16, VD 13.18, NX 13.33, Tình huống 13.2; DSC §15.5.5.2–15.5.5.3, tr. 714–715.
- **Sửa v6:** D5-11, D7-4 (điều phối viên duyệt đổi tiêu đề, trần 60): tiêu đề "So sánh: …"; cột "Cách"; dòng phân hoạch đệ quy; dòng tràn rút gọn ("$s_i$ lệch, quá lớn; chia tiếp bằng hàm băm khác"), câu đầy đủ và hệ số dự phòng ở ghi chú diễn giả; hàng "theo khối" của $M=400$ bỏ "gấp 100" (hàng ngay trên ghi) để giữ trần 60; ghi chú diễn giả gọi tên hai quan hệ như VD 13.18 (rà độ chính xác, điểm 6).
- **Sửa v7:** Hai định nghĩa lên trên bảng; thêm dòng $M=3$: $q=6$, $6\,500$.
- **Sửa v8:** F5-12: thêm $2\cdot500\cdot6=6\,000$; công thức hai dòng `aligned` (không cuộn ở 390).
- **Sửa v10:** ô bảng $\lceil10\,000/400\rceil=25$, $\lfloor400/26\rfloor=15$ (VD 13.18).
- **Quyết định:** thêm; NX 13.33 thành hai dòng ở đây thay cho một trang riêng (mạch 5 bớt một trang so với `outline.md` R6, mục 12).
- **Số đếm:** 60 (`deck_lint`, v10, trước 60; trần 60). **note-topic-id:** `lec-13-topic-17`, `lec-13-topic-19`. **Mục tiêu:** 4, 5.

#### `lec13-s05-15` — Giữ $s_0$ trong bộ nhớ còn trống

- **Mạch / bước:** mạch 5, cải tiến 4 (kết nối băm lai), giới hạn và ý tưởng (tiêu đề dạng câu 8 âm tiết).
- **Mục đích:** nêu chỗ phí bộ nhớ của kết nối băm và ý tưởng giữ phân hoạch 0.
- **Việc của sinh viên:** đếm khối bộ nhớ trên hình: $20+1+4=25$.
- **Đối tượng trung tâm:** bộ nhớ 25 khối của kết nối băm lai.
- **Dữ kiện kế thừa:** $M=25$, $b_b=1$, $n_h=5$: 1 500 lần truyền, 1 010 lần định vị, 4 190 ms.
- **Sản phẩm; bằng chứng:** nói được hai thao tác *giữ $s_0$*, *dò $r_0$*.
- **Mặt trang:**
  - "$M=25$, $n_h=5$, $b_b=1$: trống 19 khối; băm: 4 190 ms."
  - "Kết nối băm lai (hybrid hash join): giữ $s_0$ trong bộ nhớ, $r_0$ dò ngay."
- **Hình:** `bo-nho-bam-lai-slide.svg` (sửa, v4; mục 5): ba dải 25 ô cùng tỉ lệ: "trống 19" (1 ô vào, 5 ô ra, 19 ô trắng); "lô 5" (5 lô 5 ô); "giữ s₀" (20 ô $s_0$, 1 ô vào, 4 ô ra).
- **Ghi chú diễn giả:** Phân hoạch dùng 6 khối: 1 khối vào, 5 khối ra. $b_b=1$; phân hoạch dùng 1 khối vào và 5 khối ra; kết nối băm thường tốn 1 500 lần truyền, 4 190 ms. $n_h=5$, $b_b=1$; $r_0$ không ghi ra đĩa. Với $b_b=1$ và năm phân hoạch 20 khối gồm khối đầy, kết nối băm tốn $1\,500$ lần truyền và $2\cdot500+2\cdot5=1\,010$ lần định vị, $4\,190$ ms; bước phân hoạch chỉ cần 1 khối vào và 5 khối ra. Kết nối băm lai dùng 20 khối giữ $s_0$, 1 khối vào, 4 khối ra cho $s_1,\ldots,s_4$. PostgreSQL cài kết nối băm dựa trên kết nối băm lai: đợt đầu giữ trong bộ nhớ (`nodeHashjoin.c`, NX 13.36). Nguồn: ghi chú §5.4, câu mở; DSC §15.5.5.5, tr. 716.
- **Sửa v6:** D5-19: hình H16; `alt` theo `<desc>`.
- **Quyết định:** thêm.
- **Số đếm:** 24 (`deck_lint`, v6, trước 24; trần 30). **note-topic-id:** `lec-13-topic-18`. **Mục tiêu:** 4.

#### `lec13-s05-16` — Thuật toán: kết nối băm lai

- **Mạch / bước:** mạch 5, cải tiến 4, mã giả và chi phí (vòng ngắn).
- **Mục đích:** chỉ chỗ đổi của PHÂN-HOẠCH; đặt công thức số lần truyền.
- **Việc của sinh viên:** thay $b_{r_0}=80$, $b_{s_0}=20$.
- **Đối tượng trung tâm:** PHÂN-HOẠCH-LAI; MĐ 13.35(b).
- **Sản phẩm; bằng chứng:** 1 300 lần truyền.
- **Mặt trang (v8b, khớp deck):**

```
PHÂN-HOẠCH-LAI(s)
  như PHÂN-HOẠCH, nhưng t có h(t.A) = 0: chèn vào bảng băm W₀   ▷ giữ s₀
PHÂN-HOẠCH-LAI(r)
  như PHÂN-HOẠCH, nhưng tᵣ có h(tᵣ.A) = 0: tra W₀, xuất tᵣ·tₛ   ▷ dò r₀
KẾT-NỐI-BĂM với PHÂN-HOẠCH-LAI:
  W₀, s₁, …, s[nₕ−1] ← PHÂN-HOẠCH-LAI(s)
  r₁, …, r[nₕ−1] ← PHÂN-HOẠCH-LAI(r)
  với i ← 1..nₕ − 1: Wᵢ ← DỰNG(sᵢ); DÒ(rᵢ, Wᵢ)
```

  - "**Giả thiết:** $s_0$ cùng bảng băm vừa ${M-n_h\,b_b}$ khối."
  - "**Trực quan.** Phân hoạch 0 không ra đĩa: bớt phần $b_{s_0}/b_s$ của lượt ghi, đọc lại."
  - $$3(b_r+b_s)-\underbrace{2(b_{r_0}+b_{s_0})}_{(1)}$$
  - chú giải `.formula-legend`: "lần truyền; (1) $r_0$, $s_0$"
  - $$b_{r_0}=400/5=80,\ b_{s_0}=100/5=20:\qquad 1\,500-2(80+20)=1\,300$$
- **Mật độ trang listing:** một cột 8 dòng; chữ ngoài `<pre>` khoảng 28.
- **Ghi chú diễn giả:** trên hai quan hệ nhỏ với $h$ của `s05-12`, $s_0$ = {cL} ở lại bộ nhớ, f7 dò ngay và không khớp; hai cặp phân hoạch 1, 2 cho năm bản ghi như trước. Tính đúng: khi đọc $r$, mọi bản ghi của $s_0$ đã ở $W_0$, nên phần $r_0\bowtie s_0$ được xuất đủ; các cặp $i\ge1$ như kết nối băm. Số lần định vị (MĐ 13.35(c)): $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil+\lceil(b_r-b_{r_0})/b_b\rceil+\lceil(b_s-b_{s_0})/b_b\rceil+2(n_h-1)$. Nguồn: ghi chú TL 13.34, MĐ 13.35.
- **Sửa v6:** D5-4: thân chính bốn dòng, giữ tên Thuật toán 13.34; hai thủ tục PHÂN-HOẠCH-LAI viết mỗi cái hai dòng để trang không chạm chân trang; Giả thiết và Trực quan ở cột trái của `jn-split`.
- **Sửa v8:** F5-14, F5-15: Trực quan nêu phần bớt; tên `KẾT-NỐI-BĂM-LAI`, `PHÂN-HOẠCH-GIỮ`, `PHÂN-HOẠCH-DÒ`; chú giải rút còn "(1) $r_0$, $s_0$" để giữ trung vị deck 30.
- **Quyết định:** thêm; không có trang chạy tay riêng (mô tả chạy tay ở ghi chú diễn giả). v5 (R5-3): listing theo Thuật toán 13.34 của ghi chú: hai lời gọi PHÂN-HOẠCH-LAI, rồi KẾT-NỐI-BĂM với PHÂN-HOẠCH thay bằng PHÂN-HOẠCH-LAI.
- **Số đếm:** 30 (`deck_lint`, v8b, trước 28; trần 40). **note-topic-id:** `lec-13-topic-18`. **Mục tiêu:** 4.

#### `lec13-s05-17` — Ví dụ: kết nối băm lai, $M=25$

- **Mạch / bước:** mạch 5, cải tiến 4, ví dụ và so sánh; bài tập cuối mạch (một dòng).
- **Mục đích:** so băm lai với băm cùng $b_b=1$, với băm lô $b_b=5$ và với kết nối theo khối.
- **Việc của sinh viên:** giải thích vì sao trên hai bảng mẫu băm lai không phải cách nhanh nhất.
- **Đối tượng trung tâm:** bảng bốn hàng.
- **Sản phẩm; bằng chứng:** 3 762 so với 4 190 ms; 1 015,6 và 250 ms.
- **Mặt trang (v10, khớp deck):**
  - bảng ` | Truyền | Định vị | ms`: băm, $b_b=1$ | 1 500 | 1 010 | 4 190; băm lai, $b_b=1$ | 1 300 | 908 | 3 762; băm, $n_h=4$, $b_b=5$ | ≤ 1 516 | ≤ 216 | ≤ 1 015,6; theo khối | 2 100 | 10 | 250
  - $$908=(400+100)+(320+80)+2\cdot4$$
  - $$1\,010-216=794\ \gg\ 1\,010-908=102$$
  - "**Diễn giải:** lô 5 lợi hơn; băm lai lợi khi $M\gg\sqrt{b_s b_b}$."
  - "**Câu hỏi (Bài tập 13.5):** $M=45$, $b_b=1$, $b_{s_0}=40$; bốn phân hoạch khác 15 khối: kiểm tra $M$ đủ."
- **Ghi chú diễn giả:** Băm lai bớt 13,3% lần truyền (1 300 so với 1 500), nhưng định vị vẫn chiếm gần hết thời gian. Câu hỏi theo Bài tập 13.5(a): bốn phân hoạch còn lại mỗi phân hoạch 15 khối. Băm lai đáng dùng khi $M$ lớn hơn nhiều $\sqrt{b_s b_b}$. Bài tập 13.5 lặp lại phép tính với $M=45$. Lần định vị của băm lai: $400+100$ để đọc, $320+80$ để ghi các phân hoạch 1 tới 4, $2\cdot4$ cho *dựng*, *dò*: 908; thời gian $130+3\,632=3\,762$ ms. Nếu băm lai cũng dùng lô $b_b=5$, ngưỡng $\sqrt{100\cdot5}\approx22{,}4$, gần $M=25$, nên lợi ích nhỏ. Theo khối $M=25$: $\lceil100/23\rceil=5$ nhóm, $5\cdot400+100=2\,100$ lần truyền, 10 lần định vị. Bài tập 13.5: (a) $40+4+1=45\le M$, đủ; (b) $1\,100$ lần truyền (giảm 26,7%), (c) 808 lần định vị, 3 342 ms. Đề đầy đủ ở bảng bài tập về nhà. Nguồn: ghi chú VD 13.17, Bài tập 13.5.
- **Sửa v6:** Rà độ chính xác (điểm 4): nhãn hàng "băm, $n_h=4$, $b_b=5$".
- **Sửa v7:** Thêm $908=(400+100)+(320+80)+2\cdot4$; Diễn giải "lô 5 lợi hơn giữ $s_0$".
- **Sửa v8:** F5-16: Diễn giải "lô 5 bớt 794 định vị, giữ $s_0$ bớt 102".
- **Sửa v10:** công thức $1\,010-216=794\gg1\,010-908=102$; Diễn giải "băm lai lợi khi $M\gg\sqrt{b_s b_b}$".
- **Quyết định:** thêm; Bài tập 13.5 một dòng thay cho trang đề riêng.
- **Số đếm:** 39 (`deck_lint`, v10, trước 40; trần 40). **note-topic-id:** `lec-13-topic-18`. **Mục tiêu:** 4, 5.

### Mạch 6 — Tổng kết (`#/6`, 7 trang, 10 phút)

Khung NT15: hai bảng tổng kết (`s06-01`, `s06-02` theo P4), "Vấn đề trung tâm" cho cả bài (`s06-03`), lưu đồ chọn thuật toán kết nối (`s06-04`, v6; Bài tập 13.6 dời về `s03-10`), câu hỏi tự kiểm tra (`s06-05`), tài liệu tham khảo kèm dòng bài tập và liên kết viewer là trang cuối (`s06-06`, v6b gộp trang bài tập về nhà). Không khái niệm mới. Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán.

#### `lec13-s06-00` — Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang (v9, khớp deck):**
  - "Chọn thuật toán sắp xếp và kết nối theo kích thước, bộ nhớ, chỉ mục và điều kiện kết nối."
  - "θ khác so bằng, ℓ nhỏ hay băm đệ quy: theo khối · ngoài vài bản ghi: chỉ mục · đã sắp: trộn · so bằng, ℓ ≫ 3, lô lớn, một lượt: băm"
- **Ghi chú diễn giả (khoảng 60 âm tiết):** mạch 2–5 cho một thuật toán sắp xếp với hai cải tiến và năm thuật toán kết nối, mỗi cái kèm giả thiết. Tổng kết đặt các kết quả cạnh nhau, trả lời vấn đề trung tâm có điều kiện, rồi giao bài tập.
- **Sửa v6:** D6-2: dòng từ khóa thay bằng quy tắc chọn rút gọn (tóm tắt ghi chú, Bảng 2).
- **Sửa v7:** Bốn khóa chọn thuật toán ở dòng mạch.
- **Sửa v8:** F6-11: "so bằng, ℓ ≫ 3, đủ bộ nhớ: băm".
- **Sửa v9:** G6-3: dòng từ khóa khớp `s06-04`.
- **Quyết định:** thêm. **Số đếm:** 0. **note-topic-id:** `lec-13-topic-22`. **Mục tiêu:** 5.

#### `lec13-s06-01` — Bảng tổng kết

- **Mạch / bước:** mạch 6, bảng NT15 `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`.
- **Mục đích:** gom năm kết quả chính với giả thiết không được bỏ.
- **Việc của sinh viên:** chỉ ra giả thiết nào bị vi phạm khi khóa lệch hay khi điều kiện là $r.A<s.B$.
- **Mặt trang (v7, khớp deck):**
  - bảng `Kết quả | Giả thiết không được bỏ | Công thức`: sắp xếp–trộn | một khối mỗi đoạn; bỏ lần ghi cuối | $p=\lceil\log_{M-1}(b_r/M)\rceil$; $b_r(2p+1)$; $2\lceil b_r/M\rceil+b_r(2p-1)$; khối đệm | đoạn chia hết cho $b_b$ | $K=\lfloor M/b_b\rfloor-1$; $2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$; chọn thay thế | mọi đầu vào; trung bình: khóa ngẫu nhiên | đoạn trừ đoạn cuối $\ge M$ khối; trung bình $2M$ khối; phân rã theo nhóm khối | mọi $\theta$ | $r\bowtie_\theta s=\bigcup_j\bigcup_k B_j\bowtie_\theta C_k$; phân hoạch băm | so bằng; cùng $h$ | $r\bowtie s=\bigcup_i r_i\bowtie s_i$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** cột giả thiết ghi giả thiết không được bỏ; hàng "phân hoạch băm" là phân rã kết nối bằng theo cùng hàm băm $h$ (HQ 13.30). Số hiệu: Định lý 13.10; Mệnh đề 13.13; Mệnh đề 13.15 và Nhận xét 13.16 (khóa ngẫu nhiên chỉ cần cho độ dài trung bình $2M$); Mệnh đề 13.21, 13.22; Hệ quả 13.30; Mệnh đề 13.32, 13.35 (băm lai bớt $2(b_{r_0}+b_{s_0})$, cần $(n_h+1)b_b\le M$). Khóa lệch làm một $s_i$ vượt bộ nhớ, vi phạm giả thiết của hàng băm (tràn bảng băm, NX 13.33). Điều kiện $r.A<s.B$ vi phạm giả thiết của hàng phân rã, nên chỉ còn vòng lặp lồng, kết nối theo khối và kết nối dùng B+-Tree. Định lý 13.10 cần $b_r>M$; khi $b_r\le M$, sắp trong bộ nhớ một lần đọc. Nguồn: ghi chú Tóm tắt chương.
- **Sửa v6:** D6-5: tiêu đề cột "Công thức"; "bỏ lần ghi cuối"; "đoạn trừ đoạn cuối".
- **Sửa v7:** "mọi đầu vào; trung bình: khóa ngẫu nhiên".
- **Quyết định:** thêm.
- **Số đếm:** 56 (`deck_lint`, v7, trước 54; trần 60). **note-topic-id:** `lec-13-topic-22`. **Mục tiêu:** 1–4.

#### `lec13-s06-02` — Bảng tổng kết (tiếp)

- **Mạch / bước:** mạch 6, bảng P4 `Thuật toán | Đầu vào | Bảo đảm | Chi phí` cho năm thuật toán kết nối (Bảng 2 của ghi chú).
- **Mục đích:** đặt năm thuật toán kết nối cạnh nhau theo đòi hỏi và chi phí.
- **Việc của sinh viên:** đọc cột Đầu vào để loại thuật toán không dùng được, rồi so cột Chi phí (dùng ở câu 3 của `s06-05`: bộ đệm rỗng thì dùng chỉ mục tốn 73,8 ms, hơn 44 ms của một lượt quét).
- **Mặt trang (v8b, khớp deck):**
  - bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí: truyền · định vị`: vòng lặp lồng | mọi $\theta$ | đúng | $n_r\,b_s+b_r$; $n_r+b_r$; theo khối | mọi $\theta$; $M\ge3$ | đúng | $\lceil b_r/(M-2)\rceil\,b_s+b_r$; $2\ell$; dùng chỉ mục | chỉ mục trả lời được $\theta$ | đúng | $b_r(t_T+t_S)+n_r\,c_s$ (ms); trộn | so bằng; đã sắp; $G_s$ vừa | đúng; sắp theo $A$ | $b_r+b_s$ cộng chi phí sắp; $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ (đã sắp); băm, băm lai | so bằng; một lượt phân hoạch khi $M$ cỡ $\sqrt{b_s b_b}$ | đúng | $\le3(b_r+b_s)+4n_h$; $\le2(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil)+4n_h$; lai bớt $2(b_{r_0}+b_{s_0})$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** chỉ mục phải trả lời được $\theta$; kết nối trộn cần mỗi $G_s$ vừa bộ nhớ; băm lai cần $s_0$ vừa phần bộ nhớ dư. Một số hệ chọn giữa dùng chỉ mục và băm lúc chạy, sau khi đếm bản ghi của quan hệ ngoài; SQL Server từ 2017 có phép kết nối thích ứng (adaptive join) (NX 13.37; DSC tr. 717; tài liệu SQL Server, "Joins"). Nguồn: ghi chú Bảng 2.
- **Sửa v6:** D6-7: ô đầu vào hàng băm "một lượt phân hoạch khi $M$ cỡ $\sqrt{b_s b_b}$".
- **Sửa v8:** F6-6: cột "Chi phí: truyền · định vị", thêm định vị mỗi hàng; giữ cột Bảo đảm.
- **Quyết định:** thêm; P4 cho bài nhiều thuật toán.
- **Số đếm:** 59 (`deck_lint`, v8b, trước 55; trần 60). **note-topic-id:** `lec-13-topic-19`. **Mục tiêu:** 4, 5.

#### `lec13-s06-03` — Vấn đề trung tâm: sắp, ghép tốn bao nhiêu lần đọc ghi đĩa

- **Mạch / bước:** mạch 6, trả lời câu hỏi trung tâm cho cả bài (NT15), có điều kiện.
- **Mục đích:** trả lời "đọc ghi đĩa bao nhiêu lần" bằng số trên hai bảng mẫu và trên hai quan hệ gấp 100 lần.
- **Việc của sinh viên:** đọc hình; nêu vì sao thuật toán thắng đổi theo kích thước.
- **Dữ kiện kế thừa:** 41 000 ms (`s01-08`); 141 640, 220 410 ms (`s01-10`); Bảng 1 của ghi chú.
- **Mặt trang (v10, khớp deck):**
  - "$M=3$: theo khối $40\,100\cdot0{,}1+200\cdot4=4\,810$ ms; / băm đệ quy $6\,500\cdot0{,}1+6\,000\cdot4=24\,650$ ms."
  - "Bảng mẫu: theo khối thắng ở $M=3$, 25; gấp 100, $M=400$: băm nhanh 2,5 lần."
- **Hình:** `chon-ket-noi-slide.svg` (mới, v4, sửa v5 theo R6-1; mục 5): dải trên là thang sắp, bốn thanh ngang cùng tỉ lệ: "qua chỉ mục" 41 000 ms; "M = 3" 25 752 ms, nhãn "17 lần"; "M = 25" 1 848 ms, nhãn "3 lần"; "lô 5" 1 288 ms, nhãn "5 lần"; dưới là ba ô khớp câu hỏi "3 hay 25 khối" của `s01-05`, mỗi ô hai thanh chồng "truyền" (`term-a`) và "định vị" (`term-b`), tổng ms trên đầu thanh, trục tuyến tính riêng từng ô, thanh thắng viền đậm nhãn "thắng": ô "bảng mẫu, M = 3": theo khối 4 010 + 800 = 4 810, nhãn "quét s: 100 lần"; băm 650 + 24 000 = 24 650, nhãn "13 lần"; ô "bảng mẫu, M = 25": theo khối 210 + 40 = 250, nhãn "quét s: 5 lần"; băm, $b_b=5$: 151,6 + 864 = 1 015,6, nhãn "3 lần"; ô "gấp 100, M = 400": theo khối 105 000 + 208 = 105 208, nhãn "quét s: 26 lần"; băm 15 010 + 27 072 = 42 082, nhãn "3 lần", "lô 15". Không vẽ cây quyết định (chờ tác giả, mục 14).
- **Ghi chú diễn giả:** Số lần đọc ghi mỗi khối: sắp xếp–trộn $2p+1$ (17 với $M=3$, 3 với $M=25$, 5 với lô $b_b=5$); băm 3, hay 13 khi phải phân hoạch đệ quy ($M=3$); theo khối đọc $r$ một lần và quét $s$ $\ell$ lần. Trên bảng mẫu, theo khối thắng ở $M=3$ và $M=25$ vì bảng sinh viên chỉ 100 khối, nên $\ell$ nhỏ; băm thua ở lần định vị. Với quan hệ $10\,000$ và $40\,000$ khối (VD 13.18): $M=200$, theo khối 205 408 ms, băm 149 164 ms; $M=400$, $\ell=26$, theo khối 105 208 ms, băm 42 082 ms, nhanh hơn 2,5 lần. Theo khối quét quan hệ lớn $\ell$ lần, $\ell$ tỉ lệ với $10\,000/M$; băm đọc ghi mỗi khối ba lần, không phụ thuộc $M$. Cột "Chọn khi" của Bảng 2: theo khối khi $\theta$ không là phép so bằng hay quan hệ nhỏ hơn vừa vài nhóm $M-2$ khối; dùng chỉ mục khi quan hệ ngoài còn ít bản ghi; trộn khi hai quan hệ đã sắp hay kết quả cần sắp; băm cho hai quan hệ lớn, chưa sắp, không chỉ mục. Nguồn: ghi chú §6, Bảng 1, VD 13.18.
- **Sửa v6:** D6-9, D6-10: dòng 1 ghi số truyền và định vị của hai cách ở $M=3$; hình H17; `alt` theo `<desc>`.
- **Sửa v7:** Dòng đầu nêu số liệu $M=3$; `alt` theo `<desc>`.
- **Sửa v8:** H35: `alt` theo `<desc>`; ghi chú diễn giả thay "vì ℓ nhỏ" bằng lý do đệ quy ($M<11$), bỏ câu trùng `s06-04` (NOTES150).
- **Sửa v9:** G6-1: dòng 1 đổi ra ms bằng hai công thức nội dòng, ngắt `<br/>` (bản hiển thị có ngoặc tràn chân trang và tràn ngang ở 390; trần hình giữ nguyên).
- **Sửa v10:** `alt` có "≤" cho hai giá trị băm; ghi chú diễn giả "băm nhiều nhất 42 082 ms".
- **Sửa v10b:** ghi chú diễn giả thêm cận dưới ở $M=25$: băm ≥ 1 500 lần truyền, 200 lần định vị, ≥ 950 ms > 250 ms (`deck-acc-v7.md` §2).
- **Quyết định:** thêm.
- **Số đếm:** 25 (`deck_lint`, v10, trước 25; trần 30). **note-topic-id:** `lec-13-topic-19`. **Mục tiêu:** 5.


#### `lec13-s06-04` — Tổng kết: điều kiện chọn bốn thuật toán kết nối

- **Mạch / bước:** mạch 6, tổng kết; bảng so sánh điều kiện chọn thuật toán (v6c; v6 là lưu đồ; điều phối viên 2026-12-22, trả lời D6-1 = N6-7 = R6-4 theo phương án (b)).
- **Mục đích:** đặt cạnh nhau điều kiện "Đòi hỏi" và "Chọn khi" của Bảng 2; không khái niệm mới (NT15).
- **Việc của sinh viên:** đối chiếu từng hàng với câu 3 của `s06-05` và với hai bảng mẫu; khi hai hàng cùng thỏa, so chi phí ở `s06-02`.
- **Đối tượng trung tâm:** bảng bốn hàng `Thuật toán | Đòi hỏi | Chọn khi` (Bảng 2 của ghi chú), không thứ tự ưu tiên.
- **Dữ kiện kế thừa:** `s05-01` … `s05-17`, `s06-02`; Bảng 1, Bảng 2, VD 13.18 của ghi chú.
- **Sản phẩm; bằng chứng:** chọn đúng thuật toán cho câu 3 của `s06-05` (theo khối, 44 ms so với 73,8 ms).
- **Mặt trang (v9, khớp deck):**
  - bảng `Thuật toán | Đòi hỏi | Chọn khi`: theo khối | $M\ge3$ | $\theta$ khác so bằng, hay $\ell$ nhỏ, hay băm phải đệ quy (bảng mẫu, $M=3$); dùng chỉ mục | chỉ mục trả lời được $\theta$ | $n_r\,c_s\le44$ ms: $n_r\le1$ (đệm rỗng), $n_r\le3$ (nút trong); trộn | so bằng; mỗi $G_s$ vừa bộ nhớ | hai quan hệ đã sắp; băm, băm lai | so bằng; một lượt: $M\gtrsim\sqrt{b_s b_b}$; không lệch | chưa sắp, không chỉ mục; $\ell\gg3$, $b_b$ lớn
- **Hình:** không; bảng `.ex-table`.
- **Ghi chú diễn giả:** cột "Đòi hỏi" và "Chọn khi" của Bảng 2; $r$ là quan hệ ngoài, quan hệ nhỏ hơn; theo khối nhận mọi $\theta$; dùng chỉ mục kể cả phép so khoảng trên B+-Tree; băm cần phân hoạch không lệch. Hai điều kiện có thể cùng thỏa, khi đó so chi phí: hai bảng mẫu đã sắp, $M=20$: theo khối 298 ms, trộn 2 050 ms; theo khối thắng ở cả ba mức bộ nhớ (Bảng 1); gấp 100 lần, $M=400$: băm nhanh hơn 2,5 lần (VD 13.18).
- **Đối chiếu ghi chú:** mỗi ô lấy từ Bảng 2: cột "Đòi hỏi" (dùng chỉ mục, trộn, băm; theo khối $M\ge3$) và "Chọn khi" (theo khối: $\theta$ không là phép so bằng, quan hệ nhỏ hơn vừa vài nhóm $M-2$ khối; dùng chỉ mục: quan hệ ngoài còn ít bản ghi; trộn: hai quan hệ đã sắp; băm: hai quan hệ lớn, chưa sắp, không chỉ mục). Hàng vòng lặp lồng của Bảng 2 không đưa lên vì là cách làm thô của mạch 1.
- **Sửa v6:** Trang mới (điều phối viên, D6-1): lưu đồ chọn thuật toán kết nối dạng bảng, thay chỗ Bài tập 13.6 đã dời về `s03-10`.
- **Sửa v6c:** `deck-acc-v3.md` điểm 1 (điều phối viên chọn bảng không thứ tự, NT3): bỏ cột "Kiểm tra lần lượt" và câu "dừng ở hàng đầu tiên thỏa"; bảng `Thuật toán | Đòi hỏi | Chọn khi` theo Bảng 2 của ghi chú, không thứ tự ưu tiên; thêm "chỉ mục trả lời được $\theta$" (dùng chỉ mục) và "mỗi $G_s$ vừa bộ nhớ" (trộn); bỏ hàng "còn lại"; tiêu đề "So sánh: …" để dùng trần 60. Lý do bỏ thứ tự: bản v6 đặt trộn trước theo khối, nhưng hai bảng mẫu đã sắp với $M=20$ hay $25$ cho theo khối 298 hay 250 ms, trộn 2 050 ms; ghi chú diễn giả nêu ví dụ này.
- **Sửa v7:** Ô "Chọn khi" nêu điều kiện: theo khối "$\theta$ khác so bằng; $\ell$ nhỏ", chỉ mục $n_r\le1$/$n_r\le3$, băm "chưa sắp, không chỉ mục, $\ell$ lớn" (CELL6).
- **Sửa v8:** F6-1, F6-2: "θ khác so bằng, hay ℓ nhỏ, hay băm phải đệ quy"; băm "chưa sắp, không chỉ mục; ℓ ≫ 3". Tiêu đề "Tổng kết: …" (trần 60, miễn CELL6 như bảng tổng kết) vì ô theo khối 9 chữ.
- **Sửa v9:** G6-2: chỉ mục "$n_r\,c_s\le44$ ms: …"; băm Đòi hỏi "so bằng; một lượt: $M\gtrsim\sqrt{b_sb_b}$; không lệch"; Chọn khi "$\ell\gg3$, $b_b$ lớn" (điều phối viên, lời giải 13.9). Giữ "(bảng mẫu, $M=3$)" ở ô theo khối theo `deck-acc-v5.md`; bỏ "(một lần quét $s$)" vào ghi chú diễn giả để giữ 60. Ghi chú diễn giả thêm lý do lô lớn (13.9, $M=29$: 4 820 so với ≥ 19 090 ms).
- **Quyết định:** thêm (điều phối viên, v6).
- **Số đếm:** 60 (`deck_lint`, v9, trước 60; trần 60). **note-topic-id:** `lec-13-topic-19`. **Mục tiêu:** 5.

#### `lec13-s06-05` — Câu hỏi tự kiểm tra

- **Mạch / bước:** mạch 6, câu hỏi tự kiểm tra (NT15); câu hỏi của mạch (NT33), đáp án ở ghi chú diễn giả.
- **Mặt trang (v10, khớp deck):**
  - "**Câu hỏi:** nêu kết quả đã dùng."
  - mục: "$b_r=400$, $M=10$: số đoạn, số lượt?"
  - mục: "$r.A<s.B$, $b_r=1\,000$, $b_s=1\,000$, $M=12$, không chỉ mục: thuật toán, số lần truyền?"
  - mục: "3 sinh viên ở bộ nhớ; B+-Tree $h_i=4$, đệm rỗng: chọn cách nào?"
- **Ghi chú diễn giả:** mỗi câu trả lời kèm kết quả đã dùng. 1. $D=\lceil400/10\rceil=40$ đoạn, $K=9$, $p=2$ vì $9<40\le81$; $2\,000$ lần truyền, $1\,280$ lần định vị, $5\,320$ ms (Định lý 13.10). 2. Không là phép so bằng và không chỉ mục trên $s.B$: chỉ vòng lặp lồng và kết nối theo khối; chọn kết nối theo khối, $\ell=\lceil1\,000/10\rceil=100$ nhóm, $100\cdot1\,000+1\,000=101\,000$ lần truyền, 200 lần định vị (Bảng tổng kết, hàng phân rã). 3. Ba sinh viên đã ở bộ nhớ nên không đọc $r$; dùng chỉ mục, bộ đệm rỗng: 3 lần tra, mỗi lần $(4+2)\cdot4{,}1=24{,}6$ ms, $3\cdot24{,}6=73{,}8$ ms; theo khối: một lượt quét $400\cdot0{,}1+4=44$ ms; chọn theo khối (Mệnh đề 13.26, 13.22). Nguồn: ghi chú câu hỏi ôn cuối chương 1–2, câu tự kiểm tra 2 của §6.
- **Sửa v6:** Thêm "**Câu hỏi:** nêu kết quả đã dùng." (khung NT15 và STRANDQ, vì "Câu hỏi:" của mạch 6 trước đây nằm ở trang Bài tập 13.6); câu 1–3 rút gọn để giữ trần 40; câu 3 hỏi "chọn cách nào?" để dùng lưu đồ `s06-04`.
- **Sửa v10:** câu 1 "$b_r=400$, $M=10$".
- **Quyết định:** thêm.
- **Số đếm:** 38 (`deck_lint`, v10, trước 40; trần 40). **note-topic-id:** `lec-13-topic-22`. **Mục tiêu:** 1, 5.

#### `lec13-s06-06` — Tài liệu tham khảo

- **Mạch / bước:** mạch 6, trang cuối của Tổng kết (NT-DSFA-10); v6b gộp trang "Bài tập về nhà" vào đây (điều phối viên 2026-12-22, để phần giảng còn 72 trang; như Bài 12).
- **Mặt trang (v6c, khớp deck):**
  - mục: "Silberschatz, Korth, Sudarshan (2019). *Database System Concepts*, ấn bản 7, §15.1–15.6."
  - mục: "Knuth (1998). *The Art of Computer Programming*, Vol. 3, §5.4.1."
  - mục: "Leskovec, Rajaraman, Ullman (2020). *Mining of Massive Datasets*, http://www.mmds.org."
  - "Bài tập 13.1–13.5 ở cuối các mục của ghi chú; 13.6–13.15 trong tệp bài tập (13.7–13.9 làm trên lớp)."
  - "Ghi chú bài giảng · Bài tập"
- **Ghi chú diễn giả:** bảng bài tập theo mục (vòng lặp lồng 13.1; sắp xếp–trộn 13.2, 13.7; khối đệm và chọn thay thế 13.3, 13.6, 13.8, 13.13; kết nối theo khối 13.4; chỉ mục, trộn, băm 13.5, 13.9–13.12, 13.15; chọn thuật toán 13.14); 13.7–13.9 làm trên lớp; 13.13–13.15 chạy gói mã `materials/lec-13/code/`. Tài liệu khác: Yu (2021), CS 764, Lecture 2: Join, University of Wisconsin–Madison; tài liệu PostgreSQL 19, MySQL 8.0, SQL Server, Spark SQL 4.3.0, Hadoop; Cormen và cộng sự (2022), Chương 2, 6; DSC tr. 689–723; MMDS ấn bản 3, §2.2, §2.3.7. Phần đọc thêm của ghi chú: kết nối trộn lai, bộ lọc bit, điều kiện kết nối phức hợp. Bài 13 là bài cuối của học phần. Nguồn: ghi chú, mục tài liệu tham khảo; tệp bài tập.
- **Sửa v6b:** gộp `s06-06` (Bài tập về nhà, khoảng 36) với `s06-07` (Tài liệu tham khảo, 58); bảng bài tập, Yu (2021), tài liệu hệ thống và dòng "Đọc thêm." xuống ghi chú diễn giả để giữ trần 60 (bản đầu đo 62).
- **Sửa v6c:** `deck-acc-v3.md` điểm 4: dòng bài tập thêm "(13.7–13.9 làm trên lớp)" (BT-DSFA-11).
- **Quyết định:** gộp (điều phối viên, v6b); ghi công MMDS (http://www.mmds.org) theo quy tắc của học phần.
- **Số đếm:** 55 (`deck_lint`, v6c; v6b: 51; trần 60). **note-topic-id:** `lec-13-topic-23`, `-24`. **Mục tiêu:** 1–5.

### Mạch 7 — Bài tập trên lớp (`#/7`, 14 trang, 60 phút)

Recitation sau Tổng kết (NT-DSFA-10), viết theo `exercises.md` v3 đọc lại ngày 2026-12-22 ngay trước khi viết mạch này: Bài tập 13.7 = DSC Exercise 15.17(a)(b), tr. 739, với (a) thời gian sắp khi $b_b=1$ và $b_b=100$, (b) số lượt trộn; Bài tập 13.8 = Exercise 15.17(c), cùng phép sắp trên bộ nhớ flash; Bài tập 13.9 = Practice Exercise 15.3(b)–(d), tr. 736–737, câu (a)–(d) của tệp bài tập. Mỗi bài mở bằng trang đề có "**Câu hỏi (Bài tập 13.k):**" và một dòng "Nguồn:" (NT-DSFA-8); lời giải trên mặt trang, mỗi phép tính một dòng, công thức rồi số (NT23). Ghi chú diễn giả chỉ gồm gợi ý, lời giải, nhầm lẫn thường gặp, nguồn (NT-DSFA-12). Số khớp lời giải của `exercises.md` (mục 9). Phân bổ (v3, giữ ở v4): 13.7 ba trang (20 phút), 13.8 hai trang (10 phút), 13.9 tám trang (28 phút), trang tiêu đề (2 phút). Lời giải recitation nằm trên mặt trang theo thiết kế (NT-DSFA-12); trường "Việc của sinh viên" của các trang lời giải ghi việc kiểm từng dòng (mục 12).

#### `lec13-s07-00` — Bài tập trên lớp (trang tiêu đề mạch, điểm vào mạch 7)

- **Mặt trang:** "7."; `h2` "Bài tập trên lớp"; `p.strand-lead` "Tính chi phí sắp một quan hệ 40 GB và so ba chiến lược kết nối trên cùng hai quan hệ." (21 âm tiết); `p.strand-keys` "đổi dữ kiện · số lượt trộn · đĩa từ và flash · ngưỡng bộ nhớ".
- **Ghi chú diễn giả (khoảng 60 âm tiết):** ba bài lấy từ bài tập Chương 15 của Silberschatz và cộng sự (2019). Bài 13.7 và 13.8 dùng Định lý 13.10 và Mệnh đề 13.13 trên một quan hệ $10^7$ khối; bài 13.9 dùng Mệnh đề 13.22, 13.28, 13.32 trên hai quan hệ 800 và 1 500 khối.
- **Quyết định:** thêm. **Số đếm:** 0. **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 1, 2, 4, 5.

#### `lec13-s07-01` — Bài tập: sắp quan hệ 40 GB trên đĩa từ

- **Mạch / bước:** mạch 7, đề Bài tập 13.7.
- **Mục đích:** giao bài; sinh viên tự đổi dữ kiện trước khi xem lời giải.
- **Việc của sinh viên:** đổi dữ kiện ra $b_r$, $M$, $t_T$, $t_S$; tính (a), (b).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 13.7):** sắp quan hệ 40 GB bằng sắp xếp–trộn; khối 4 KB, bộ nhớ 40 MB; đĩa định vị 5 ms, truyền 40 MB/s. Đơn vị thập phân; bỏ lần ghi kết quả cuối."
  - danh sách hai mục: "(a) Thời gian sắp (giây) với $b_b=1$, $b_b=100$." "(b) Số lượt trộn."
  - "Nguồn: Silberschatz, bài 15.17(a)(b), tr. 739."
- **Ghi chú diễn giả:** gợi ý: đổi dữ kiện ra $b_r$, $M$ và $t_T$ trước; với $b_b=1$ dùng Định lý 13.10, với $b_b=100$ dùng Mệnh đề 13.13. Nhầm lẫn thường gặp: dùng đơn vị nhị phân (số lượt vẫn 1 và 2, số đếm lệch); tính $K=M-1$ cho cả $b_b=100$; quên rằng $p$ tăng khi $K$ giảm. Nguồn: `exercises.md` Bài tập 13.7; DSC Exercise 15.17, tr. 739.
- **Quyết định:** thêm.
- **Số đếm:** khoảng 56 (đề recitation, trần 60). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 1, 2.

#### `lec13-s07-02` — Bài tập: sắp quan hệ 40 GB trên đĩa từ, $b_b=1$

- **Mạch / bước:** mạch 7, lời giải Bài tập 13.7: đổi dữ kiện, rồi câu (a) với $b_b=1$.
- **Mục đích:** đưa dữ kiện về ký hiệu của Định lý 13.10, rồi tính $p$, lần truyền, lần định vị, thời gian.
- **Việc của sinh viên:** đối chiếu bốn đại lượng với phép đổi của mình; thay số từng dòng.
- **Mặt trang (v6, khớp deck):**
  - "**Lời giải:**"
  - bảng `Đại lượng | Phép tính | Kết quả`: $b_r$ | $4\cdot10^{10}/(4\cdot10^3)$ | $10^7$; $M$ | $4\cdot10^7/(4\cdot10^3)$ | $10^4$; $D$ | $\lceil b_r/M\rceil$ | $1\,000$; $\tA{t_T}$ | $4\cdot10^3/(4\cdot10^7)$ s | $0{,}1$ ms; $\tB{t_S}$ | đề cho | $5$ ms
  - $$\begin{aligned}p&=1\quad(K=9\,999\ge D)\\ b&=\underbrace{2b_r}_{(1)}+\underbrace{b_r}_{(2)}=3\cdot10^7\\ S&=\underbrace{2D}_{(1)}+\underbrace{b_r}_{(2)}=10\,002\,000\\ T&=3\cdot10^7\cdot\tA{0{,}1}+10\,002\,000\cdot\tB{5}\\ &=3\cdot10^6+50\,010\,000\ \text{ms}\end{aligned}$$
  - chú giải `.formula-legend`: "(1) *tạo đoạn* · (2) *lượt cuối*"
  - "**Kết luận:** (a), $b_b=1$: $53\,010$ s; định vị chiếm khoảng 94%."
- **Hình:** không (bảng và công thức).
- **Ghi chú diễn giả:** Mệnh đề 13.13 với $b_b=1$ cho $K=M-1$. Mỗi đoạn $10^4$ khối; $t_S=5$ ms cho trong đề. Dùng $1$ GB $=10^9$ B, $1$ MB $=10^6$ B, $1$ KB $=10^3$ B như đề. $K=M-1=9\,999\ge1\,000$ nên một lượt trộn; số lần định vị gồm $2D$ của *tạo đoạn* và $b_r$ của lượt cuối, mỗi khối một lần vì $b_b=1$. Thời gian $3\cdot10^6+50\,010\,000$ ms; phần định vị $50\,010/53\,010\approx94\%$. Nhầm lẫn: chia 40 GB cho 40 MB ra 1 000 rồi gọi là số khối, đó là số đoạn $D$; tính thêm lần ghi kết quả cuối, đề đã loại. Nguồn: `exercises.md` Bài tập 13.7, phần đổi dữ kiện và câu (a).
- **Sửa v6:** D7-8: hàng $\tB{t_S}$ "đề cho"; dòng $T$ viết đủ hai thừa số.
- **Quyết định:** thêm; v3 gộp trang đổi dữ kiện với trang $b_b=1$ (hai bước liền nhau của cùng câu (a)) để có chỗ cho trang đề câu (d) của Bài tập 13.9 trong trần 14; NT23: một đại lượng một hàng, một phép tính một dòng; hàng $t_S$ bỏ vì đề cho sẵn.
- **Số đếm:** 30 (`deck_lint`, v6, trước 27; trần 40). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 1.

#### `lec13-s07-03` — Bài tập: sắp quan hệ 40 GB trên đĩa từ, $b_b=100$

- **Mạch / bước:** mạch 7, lời giải Bài tập 13.7 (a) với $b_b=100$ và (b).
- **Mục đích:** tính lại với $K=99$; so hai cách; trả lời (b).
- **Việc của sinh viên:** tính $p$; so thời gian hai cách trên hình.
- **Mặt trang (v10, khớp deck):**
  - $$\begin{aligned}K&=\lfloor10^4/100\rfloor-1=99,\quad p=2\quad(99<1\,000\le9\,801=99^2)\\ b&=b_r(2p+1)=5\cdot10^7\\ S&=\underbrace{2D}_{(1)}+\underbrace{\lceil b_r/b_b\rceil(2p-1)}_{(2)}=302\,000\\ T&=5\cdot10^6+302\,000\cdot5=6\,510\,000\ \text{ms}\end{aligned}$$
  - chú giải `.formula-legend`: "(1) tạo đoạn · (2) mỗi lô: $2(p-1)$ đọc ghi, $+1$ lượt cuối"
  - "**Lời giải:** (a) $6\,510$ s, nhanh hơn $b_b=1$ khoảng $8{,}1$ lần; (b) $p=1$ và $p=2$."
- **Hình:** `sap-40gb-slide.svg` (mục 5): hai thanh cùng tỉ lệ, phần định vị và phần truyền.
- **Ghi chú diễn giả:** lời giải: mỗi đoạn $10^4$ khối, chia hết cho 100, nên Mệnh đề 13.13 áp dụng được. Thêm một lượt tốn thêm $2\cdot10^7$ lần truyền (2 000 s) nhưng bớt gần $9{,}7\cdot10^6$ lần định vị (khoảng 48 500 s). Nhầm lẫn: giữ $p=1$ cho $b_b=100$ vì nhìn $K=99$ lớn; $99<1\,000$ nên cần lượt thứ hai. Nguồn: `exercises.md` Bài tập 13.7 (a), (b).
- **Sửa v6:** D7-10 và vòng chân trang: hình H18 ("+2 000 s", "−48 500 s"); `alt` theo `<desc>`; dòng $K$, $p$ gộp một dòng `aligned`.
- **Sửa v7:** $9\,801=99^2$; $S$ có nhãn (1), (2) và chú giải; hình lớp `jn-h185`.
- **Sửa v8:** F7-5: ngoặc (2) bao $(2p-1)$, chú giải "(2) mỗi lô: $2p-1$ lần"; hình lớp `jn-h175`.
- **Sửa v10:** chú giải (2) "$2(p-1)$ đọc ghi, $+1$ lượt cuối".
- **Quyết định:** thêm; (b) gộp vào dòng lời giải vì số lượt đã tính ở hai trang (a).
- **Số đếm:** 27 (`deck_lint`, v10, trước 23; trần 30). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 1, 2.

#### `lec13-s07-04` — Bài tập: cùng phép sắp trên bộ nhớ flash

- **Mạch / bước:** mạch 7, đề Bài tập 13.8.
- **Mục đích:** giao bài; đổi thiết bị, giữ số đếm.
- **Việc của sinh viên:** tính $t_T$, $t_S$ của flash; tính hai thời gian.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 13.8):** sắp quan hệ của Bài tập 13.7 trên bộ nhớ flash: độ trễ 20 µs mỗi lần truy cập không liền khối trước, truyền 400 MB/s."
  - danh sách hai mục: "(a) Thời gian sắp (giây) với $b_b=1$." "(b) Thời gian sắp (giây) với $b_b=100$."
  - "Nguồn: Silberschatz, bài 15.17(c), tr. 739."
- **Ghi chú diễn giả:** gợi ý: số lần truyền và số lần định vị chỉ phụ thuộc $b_r$, $M$, $b_b$, nên giữ số đếm của Bài tập 13.7; chỉ đổi $t_T$ và $t_S$. Nhầm lẫn: tính lại số lượt cho flash; đổi 20 µs thành 20 ms. Nguồn: `exercises.md` Bài tập 13.8; DSC Exercise 15.17(c), tr. 739.
- **Quyết định:** thêm.
- **Số đếm:** khoảng 51 (đề recitation, trần 60). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 2.

#### `lec13-s07-05` — Bài tập: cùng phép sắp trên bộ nhớ flash, lời giải

- **Mạch / bước:** mạch 7, lời giải Bài tập 13.8.
- **Mục đích:** cho thấy kết luận của 13.7 đảo chiều khi $t_S/t_T$ nhỏ.
- **Việc của sinh viên:** điền bảng; giải thích vì sao đảo chiều.
- **Mặt trang (v7, khớp deck):**
  - $$\tA{t_T}=\frac{4\cdot10^3}{4\cdot10^8}\ \text{s}=0{,}01\ \text{ms},\qquad \tB{t_S}=0{,}02\ \text{ms}$$
  - bảng `$b_b$ | Truyền (s) | Định vị (s) | Tổng (s)`: 1 | $3\cdot10^7\cdot10^{-5}=300$ | $10\,002\,000\cdot2\cdot10^{-5}=200{,}04$ | $500{,}04$; 100 | $5\cdot10^7\cdot10^{-5}=500$ | $302\,000\cdot2\cdot10^{-5}=6{,}04$ | $506{,}04$
  - "**Lời giải:** $b_b=1$ nhanh hơn khoảng $1{,}2\%$: $\tB{t_S}/\tA{t_T}=2$, so với 50 ở đĩa từ."
- **Hình:** `sap-40gb-flash-slide.svg` (mục 5); v4 thêm nhãn "+200 s" trên phần lượt thêm của $b_b=100$ và "−194 s" trên phần định vị bớt được.
- **Ghi chú diễn giả:** cột truyền, định vị tính bằng giây; trên đĩa từ $t_S/t_T=50$. Trong bảng, $t_T=0{,}01$ ms $=10^{-5}$ s và $t_S=0{,}02$ ms $=2\cdot10^{-5}$ s. Lời giải: lượt thêm của $b_b=100$ tốn $2\cdot10^7\cdot0{,}01=200\,000$ ms, phần định vị bớt được là $9\,700\,000\cdot0{,}02=194\,000$ ms, hiệu $6\,000$ ms đúng bằng $506{,}04-500{,}04$ s. Một lần định vị trên flash chỉ bằng hai lần truyền khối, nên bớt lần định vị không bù được lượt trộn thêm. Nhầm lẫn: kết luận "$b_b$ lớn luôn tốt hơn" từ Bài tập 13.7. Nguồn: `exercises.md` Bài tập 13.8.
- **Sửa v7:** `alt` theo `<desc>` của hình mới.
- **Quyết định:** thêm.
- **Số đếm:** 21 (`deck_lint`, v7, trước 21; trần 30). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 2.

#### `lec13-s07-06` — Bài tập: ba chiến lược kết nối trên cùng hai quan hệ

- **Mạch / bước:** mạch 7, đề Bài tập 13.9 (câu (a)–(c); đề câu (d) ở `s07-10`).
- **Mục đích:** giao bài; đổi dữ kiện ra số khối.
- **Việc của sinh viên:** tính $b_1$, $b_2$; viết chi phí từng câu theo $M$.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 13.9):** số lần truyền, lần định vị của $r_1\bowtie r_2$ theo $M$ (3 tới 799), $b_b=1$."
  - bảng `Quan hệ | Bản ghi | Mỗi khối`: $r_1(A,B,C)$ | 20 000 | 25; $r_2(C,D,E)$ | 45 000 | 30.
  - danh sách ba mục:
    - "(a) theo khối, $r_1$ hay $r_2$ ngoài;"
    - "(b) trộn, chưa sắp theo $C$; mỗi nhóm cùng giá trị $C$ vừa bộ nhớ;"
    - "(c) băm, $r_1$ dựng: $M$ nào không cần đệ quy."
- **Ghi chú diễn giả:** đề đầy đủ: (a) kết nối vòng lặp lồng theo khối, lần lượt với $r_1$ và $r_2$ làm quan hệ ngoài; (b) kết nối trộn khi hai quan hệ chưa sắp theo $C$; (c) kết nối băm, $r_1$ quan hệ dựng, $r_2$ quan hệ dò, tìm các $M$ không cần phân hoạch đệ quy. Gợi ý: $b_1=800$, $b_2=1\,500$ khối; câu (a) dùng Mệnh đề 13.22, câu (b) Định lý 13.10 và Mệnh đề 13.28(c), câu (c) Mệnh đề 13.32 và Nhận xét 13.33. Nguồn: Silberschatz, bài 15.3, tr. 736–737. Nhầm lẫn: dùng số bản ghi thay cho số khối trong công thức chi phí. Nguồn: `exercises.md` Bài tập 13.9; DSC Practice Exercise 15.3(b)–(d), tr. 736–737.
- **Sửa v6:** Rà độ chính xác (điểm 3): dòng nguồn ghi câu (a)–(c) là PE 15.3(b)–(d), câu (d) do học phần thêm.
- **Quyết định:** thêm; câu (d) có trang đề riêng `s07-10` (v3); giả thiết của câu (b) trả lên mặt trang (lỗi nghiêm trọng của vòng rà 1); dòng nguồn chuyển xuống ghi chú diễn giả để trang dưới trần 60.
- **Số đếm:** 57 (`deck_lint`, v6, trước 57; trần 60). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 3, 4.

#### `lec13-s07-07` — Bài tập: ba chiến lược kết nối, câu (a)

- **Mạch / bước:** mạch 7, lời giải 13.9 (a).
- **Mục đích:** viết chi phí theo $M$ cho hai cách đặt quan hệ ngoài; cho thấy Hệ quả 13.23 cần giả thiết chia hết.
- **Việc của sinh viên:** kiểm từng dòng lời giải: thay $M=8$ vào hai biểu thức (lời giải trên mặt trang là thiết kế của recitation, mục 12).
- **Mặt trang (v9, khớp deck):**
  - $$b_1=20\,000/25=800,\quad b_2=45\,000/30=1\,500$$
  - bảng `Ngoài | $\tD\ell$ | Truyền | Định vị`: $r_1$ | $\lceil800/(M-2)\rceil$ | $1\,500\,\tD{\ell_1}+800$ | $2\tD{\ell_1}$; $r_2$ | $\lceil1\,500/(M-2)\rceil$ | $800\,\tD{\ell_2}+1\,500$ | $2\tD{\ell_2}$
  - "**Lời giải:** $M=8$: $\tD{\ell_1}=134$ cho $201\,800$; $\tD{\ell_2}=250$ cho $201\,500$, ít hơn."
  - $$1\,500\,\tD{\ell_1}+800\ \approx\ 800\,\tD{\ell_2}+1\,500\ \approx\ 1\,200\,000/(M-2)$$
  - "Hệ quả 13.23: $r_1$ ngoài không tốn hơn khi $M-2$ chia hết 800."
- **Hình:** `nhom-13-9a-slide.svg` (mới, v4; mục 5): hai dải cùng tỉ lệ chia thành nhóm 6 khối ($M=8$); dải $r_1$ 800 khối, nhãn "134 nhóm", nhóm cuối viền đậm, nhãn "2 khối"; dải $r_2$ 1 500 khối, nhãn "250 nhóm", mọi nhóm đủ; nhãn $\ell_1$, $\ell_2$ màu `term-d` như $\tD\ell$ trong bảng; nhãn "quét r₂: 134 lần" trên dải $r_1$, "quét r₁: 250 lần" trên dải $r_2$; khung phóng to đuôi dải $r_1$ cho nhóm cuối 2 khối (v5).
- **Ghi chú diễn giả:** lời giải: số hạng chính bằng nhau, nên phần làm tròn quyết định. Hệ quả 13.23 chỉ bảo đảm $r_1$ ngoài không tốn hơn khi $M-2$ chia hết 800; $M=8$ cho $M-2=6$, không chia hết. Số lần định vị luôn ít hơn khi $r_1$ ngoài: $2\ell_1<2\ell_2$. Nhầm lẫn: áp Hệ quả 13.23 mà quên giả thiết. Nguồn: `exercises.md` Bài tập 13.9 (a).
- **Sửa v7:** Thêm "Số hạng chính đều gần $1\,200\,000/(M-2)$: phần làm tròn quyết định."; hình lớp `jn-h300`.
- **Sửa v8:** F7-6: công thức $b_1$, $b_2$; hình lớp `jn-h230`; `alt` theo `<desc>` mới.
- **Sửa v9:** G7-1: công thức $1\,500\,\ell_1+800\approx800\,\ell_2+1\,500\approx1\,200\,000/(M-2)$ và dòng Hệ quả 13.23; nhãn "Lời giải:" chuyển vào dòng $M=8$ để vừa khung.
- **Quyết định:** thêm.
- **Số đếm:** 28 (`deck_lint`, v9, trước 26; trần 30). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 3.

#### `lec13-s07-08` — Bài tập: ba chiến lược kết nối, câu (b)

- **Mạch / bước:** mạch 7, lời giải 13.9 (b).
- **Mục đích:** cộng chi phí sắp, ghi, trộn theo $p_1$, $p_2$.
- **Việc của sinh viên:** cộng hai cột; thay $M=30$.
- **Mặt trang (v8, khớp deck):**
  - $$p_1=\Bigl\lceil\log_{M-1}\frac{800}{M}\Bigr\rceil,\qquad p_2=\Bigl\lceil\log_{M-1}\frac{1\,500}{M}\Bigr\rceil$$
  - "**Lời giải:**"
  - bảng `Phần | Truyền | Định vị`: sắp $r_1$ | $1\,600p_1+800$ | $2\lceil800/M\rceil+1\,600p_1-800$; ghi $r_1$ đã sắp | $800$ | $800$; sắp $r_2$ | $3\,000p_2+1\,500$ | $2\lceil1\,500/M\rceil+3\,000p_2-1\,500$; ghi $r_2$ đã sắp | $1\,500$ | $1\,500$; trộn | $2\,300$ | $2\,300$; Tổng | $1\,600p_1+3\,000p_2+6\,900$ | $2\lceil800/M\rceil+2\lceil1\,500/M\rceil+1\,600p_1+3\,000p_2+2\,300$
  - "Sắp bỏ lần ghi cuối; trộn đọc lại $r_1$, $r_2$ đã ghi."
  - $$M=30:\ p_1=1,\ p_2=2;\quad b=14\,500,\ S=10\,054$$
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** kiểm với $M=30$: $p_1=1$, $p_2=2$, 14 500 lần truyền, 10 054 lần định vị (bảng ở `s07-13`). Lời giải: vì $M<800$, cả hai quan hệ lớn hơn bộ nhớ. Theo Mệnh đề 13.28(c), mỗi quan hệ tốn chi phí sắp của Định lý 13.10 cộng một lần ghi bản đã sắp; bước trộn đọc mỗi khối một lần, mỗi khối một lần định vị khi $b_b=1$. Tổng: $1\,600p_1+3\,000p_2+6\,900$ lần truyền. $M=30$: $29\ge800/30\approx26{,}7$ nên $p_1=1$; $29<50\le841$ nên $p_2=2$; $41\,666$ ms. Nhầm lẫn: quên lần ghi bản đã sắp trước bước trộn. Nguồn: `exercises.md` Bài tập 13.9 (b).
- **Sửa v6:** D7-14: ô tổng định vị theo `exercises.md` dòng 156 (kiểm $M=30$: 10 054).
- **Sửa v8:** F7-11: dòng "Sắp bỏ lần ghi cuối; …"; dòng kiểm $M=30$ thành công thức hiển thị để giữ ≤ 40.
- **Quyết định:** thêm.
- **Số đếm:** 28 (`deck_lint`, v8, trước 29; trần 40). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 4.

#### `lec13-s07-09` — Bài tập: ba chiến lược kết nối, câu (c)

- **Mạch / bước:** mạch 7, lời giải 13.9 (c).
- **Mục đích:** tìm ngưỡng $M\ge29$; viết chi phí hai miền của $M$.
- **Việc của sinh viên:** kiểm điều kiện tại $M=28$ và $M=29$.
- **Mặt trang (v8, khớp deck):**
  - "**Lời giải:** $r_1$ dựng, $n_h=\lceil800/M\rceil$; một lượt khi và chỉ khi $n_h+1\le M$, tức $M\ge29$."
  - bảng `$M$ | Truyền | Định vị`: $M\ge29$ | $\le6\,900+4\lceil800/M\rceil$ | $\le4\,600+4\lceil800/M\rceil$; $3\le M\le28$ | $4\,600q+2\,300$ | $4\,600q$
  - $$\begin{aligned}&q=\lceil\log_{M-1}(800/M)\rceil;\ \ M=10:\ q=\lceil\log_9 80\rceil=2\ \ (9<80\le81)\\ &M\le28:\ \lceil800/M\rceil+1\ge30>M\\ &M\ge29:\ \lceil800/M\rceil+1\le29\le M;\quad 6\,900=3\cdot2\,300\end{aligned}$$
- **Ghi chú diễn giả:** $M=10$: $q=2$. Lời giải: với $M>29$, $\lceil800/M\rceil\le28$ nên điều kiện vẫn thỏa. Miền $M\ge29$ theo Mệnh đề 13.32(b)(c); miền $M\le28$ theo Nhận xét 13.33, mỗi lượt đọc và ghi cả hai quan hệ, bỏ khối chưa đầy và lần định vị của bước dựng, dò. $M=10$: $9<80\le81$ nên $q=2$: $11\,500$ lần truyền, $9\,200$ lần định vị. Nhầm lẫn: dùng điều kiện $n_h\le M$ mà quên khối vào. Nguồn: `exercises.md` Bài tập 13.9 (c).
- **Hình:** `nguong-bo-nho-slide.svg` (mới, v4; mục 5): hai hàng ô cùng tỉ lệ; hàng "M = 28": 29 ô "ra" và 1 ô "vào" vượt khung 28 ô, 2 ô thừa tô đỏ, nhãn "thiếu 2"; hàng "M = 29": 28 ô "ra" và 1 ô "vào" vừa khung, nhãn "vừa".
- **Sửa v6:** Vòng chân trang: phép thử $M=28$, $M=29$ vào dòng Lời giải; dòng $q$ thành văn bản thường.
- **Sửa v7:** Thêm $M>29$ và $M=10$: $q=2$ ($9<80\le81$) thành công thức ba dòng `aligned`; hình `jn-h185` trên bảng.
- **Sửa v8:** F7-3: dòng $M\le28$; hai dòng chữ gộp thành một Lời giải ("một lượt khi và chỉ khi $n_h+1\le M$, tức $M\ge29$"), dòng $M\ge29$ thay $M>29$; hình lớp `jn-h175`; `alt` theo `<desc>` mới.
- **Quyết định:** thêm.
- **Số đếm:** 17 (`deck_lint`, v8, trước 24; trần 30). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 4.

#### `lec13-s07-10` — Bài tập: ba chiến lược kết nối, câu (d)

- **Mạch / bước:** mạch 7, đề câu (d) của Bài tập 13.9.
- **Mục đích:** đặt câu so sánh sau khi đã có chi phí của (a), (c).
- **Việc của sinh viên:** dự đoán miền $M$ mà mỗi cách ít lần truyền hơn, rồi so theo thời gian.
- **Mặt trang:**
  - "**Câu hỏi (d):** so kết nối theo khối, $r_1$ ngoài, với kết nối băm của (c):"
  - danh sách hai mục: "(1) theo số lần truyền, với mọi $M$ từ 3 tới 799;" "(2) theo thời gian, với $t_S=4$ ms, $t_T=0{,}1$ ms."
- **Hình:** không.
- **Ghi chú diễn giả:** gợi ý: viết số lần truyền của theo khối là $1\,500\,\ell_1+800$ với $\ell_1=\lceil800/(M-2)\rceil$; băm theo hai miền của câu (c). Tìm $M$ nhỏ nhất có $1\,500\,\ell_1+800\le6\,900$. Nhầm lẫn: so tại một giá trị $M$ rồi kết luận cho mọi $M$. Nguồn: `exercises.md` Bài tập 13.9 (d).
- **Sửa v6:** Rà độ chính xác (điểm 3): ghi chú diễn giả và dòng nguồn ghi câu (d) do học phần thêm.
- **Quyết định:** thêm (v3, điều phối viên 2026-12-22): đề câu (d) có trang riêng, hai trang lời giải theo sau cùng tiêu đề "câu (d)"; chỗ lấy từ việc gộp `s07-02` với trang $b_b=1$.
- **Số đếm:** 41 (`deck_lint`, v6, trước 41; trần 60). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 5.

#### `lec13-s07-11` — Bài tập: ba chiến lược kết nối, câu (d) theo số lần truyền

- **Mạch / bước:** mạch 7, lời giải 13.9 (d), phần số lần truyền (đề ở `s07-10`).
- **Mục đích:** tìm ngưỡng $M\ge202$ bằng cách so hai miền.
- **Việc của sinh viên:** so hai chiến lược ở mỗi miền của $M$.
- **Mặt trang (v8, khớp deck):**
  - bảng `Miền | Theo khối | Băm`: $M\le28$ | $\ge47\,300$ ($\ell_1\ge31$) | $\le43\,700$ ($q\le9$); $29\le M\le201$ | $\ge8\,300$ ($\ell_1\ge5$) | $\le7\,012$ ($6\,900+4\cdot28$); $M\ge202$ | $\le6\,800$ ($\ell_1\le4$) | $\ge6\,900$ (đọc, ghi, đọc lại)
  - "**Lời giải:** băm ít hơn khi $M\le201$, theo khối khi $M\ge202$."
- **Hình:** `mien-m-slide.svg` (mới, v4; mục 5): trục $M$ từ 3 tới 799, ba đoạn 3–28, 29–201, ≥ 202; nhãn "băm ít hơn" trên hai đoạn đầu, "theo khối" trên đoạn cuối; vạch "29" và "202".
- **Ghi chú diễn giả:** lời giải: $\ell_1\le4$ khi và chỉ khi $800/(M-2)\le4$, tức $M\ge202$. $M=201$: $\ell_1=\lceil800/199\rceil=5$ cho $8\,300$, băm $n_h=4$ cho $6\,916$. $M=202$: $\ell_1=4$ cho $6\,800$. Giá trị $q=9$ ở $M=3$ là lớn nhất của miền $M\le28$. Nhầm lẫn: so tại một giá trị $M$ rồi kết luận cho mọi $M$. Nguồn: `exercises.md` Bài tập 13.9 (d).
- **Sửa v6:** D7-16: cột Băm "$\le7\,012$" ($29\le M\le201$), "$\ge6\,900$" ($M\ge202$); ghi chú diễn giả thêm câu cận trên, cận dưới.
- **Sửa v7:** "$\le7\,012$ ($M=29$)", "$\ge6\,900$ (đọc, ghi, đọc lại)".
- **Sửa v8:** F7-4: "$\le7\,012$ ($6\,900+4\cdot28$)".
- **Quyết định:** thêm; v3: đề câu (d) ở trang riêng `s07-10`.
- **Số đếm:** 19 (`deck_lint`, v8, trước 19; trần 30). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 5.

#### `lec13-s07-12` — Bài tập: ba chiến lược kết nối, câu (d) theo thời gian

- **Mạch / bước:** mạch 7, lời giải 13.9 (d), phần thời gian.
- **Mục đích:** cho thấy kết luận theo lần truyền đảo chiều khi tính thời gian với $b_b=1$.
- **Việc của sinh viên:** kiểm từng dòng lời giải; tự tính hàng $M=4$ rồi so (lời giải trên mặt trang là thiết kế của recitation, mục 12).
- **Mặt trang (v6, khớp deck):**
  - "Theo khối:"
  - $$0{,}1(1\,500\,\ell_1+800)+4\cdot2\ell_1=158\,\ell_1+80\ \text{ms}$$
  - "Băm, mọi $M$:"
  - $$\ge0{,}1\cdot6\,900+4\cdot4\,600=19\,090\ \text{ms}$$
  - bảng `$M$ | $\ell_1$ | Theo khối (ms) | $q$ | Băm (ms)`: 3 | 800 | 126 480 | 9 | 169 970; 4 | 400 | 63 280 | 5 | 94 530; 5 | 267 | 42 266 | 4 | 75 670; 6 | 200 | 31 680 | 4 | 75 670; 7 | 160 | 25 360 | 3 | 56 810; 8 | 134 | 21 252 | 3 | 56 810
  - "**Lời giải:** theo khối nhanh hơn ở mọi $M$; $M\ge9$: $\le18\,250$ ms."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** lời giải: băm với $M\ge29$: $690+18\,400=19\,090$ ms ít nhất; với $M\le28$: $18\,860q+230\ge19\,090$ ms. $M\ge9$: $\ell_1\le\lceil800/7\rceil=115$, nên theo khối tốn nhiều nhất $158\cdot115+80=18\,250$ ms. Kết nối băm trả một lần định vị cho mỗi khối đọc, ghi ở bước phân hoạch. Nhầm lẫn: lấy kết luận theo lần truyền làm kết luận theo thời gian. Nguồn: `exercises.md` Bài tập 13.9 (d).
- **Sửa v6:** D0-5, D7-18: nhãn "Theo khối:", "Băm, mọi $M$:" ra ngoài công thức; "$\ge19\,090$".
- **Quyết định:** thêm; bảng sáu hàng ≤ 8 (NT-DSFA-7).
- **Số đếm:** 22 (`deck_lint`, v6, trước 17; trần 40). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 5.

#### `lec13-s07-13` — Bài tập: ba chiến lược kết nối, kiểm tra với $M=30$

- **Mạch / bước:** mạch 7, kiểm tra lại Bài tập 13.9 bằng một giá trị $M$; kết luận chung của mạch.
- **Mục đích:** thế $M=30$ vào ba câu; nối kết luận của 13.7, 13.8, 13.9.
- **Việc của sinh viên:** đối chiếu với kết quả gói mã (Bài tập 13.14).
- **Mặt trang (v10, khớp deck):**
  - "**Lời giải:**"
  - bảng `$M=30$ | Truyền | Định vị | ms`: (a) $r_1$, $\ell_1=29$ | 44 300 | 58 | 4 662; (a) $r_2$, $\ell_2=54$ | 44 700 | 108 | 4 902; (b) trộn | 14 500 | 10 054 | 41 666; (c) băm, $n_h=27$ | ≤ 7 008 | ≤ 4 708 | ≤ 19 532,8
  - $$6\,900\cdot0{,}1+4\,600\cdot4=19\,090\ >\ 4\,662\ \text{ms}$$
  - "**Kết luận ($M=30$):** băm ít lần truyền nhất ($\le7\,008$ so với $14\,500$), theo khối nhanh nhất."
  - "Trên đĩa từ, đếm lần truyền chọn sai khi $M\le201$."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** Kết luận trên mặt trang gộp 13.7, 13.9 (đĩa từ) và 13.8 (flash). Kết luận riêng của Bài tập 13.9 theo `exercises.md`: theo số lần truyền, băm ít hơn khi $M\le201$; theo thời gian, theo khối nhanh hơn ở mọi $M$, vì băm tốn nhiều lần định vị. Với $M=30$: theo khối, $r_1$ ngoài, nhanh nhất (4 662 ms). Đoạn cuối câu (d): $M=100$, lô $b_b=11$, băm $2\,501{,}2$ ms, theo khối $1\,502$ ms. Lời giải: (c) $n_h=\lceil800/30\rceil=27$, $28\le30$; $6\,900+108=7\,008$ lần truyền, $4\,600+108=4\,708$ lần định vị. Với $M=100$: $n_h=8$, $(8+1)\cdot11=99\le100$; băm nhiều nhất $6\,932$ lần truyền, $452$ lần định vị; theo khối $\ell_1=\lceil800/98\rceil=9$: $14\,300$ lần truyền, $18$ lần định vị. $r_1$ chỉ có 800 khối, nên trên hai quan hệ này kết nối theo khối vẫn nhanh hơn. Thời gian hàng $r_2$ ngoài: $4\,470+432=4\,902$ ms. Nguồn: `exercises.md` Bài tập 13.9, "Kiểm tra lại" và đoạn cuối câu (d).
- **Sửa v6:** D7-19: ghi chú diễn giả thêm tỉ số $t_S/t_T$ của ba bài.
- **Sửa v7:** Kết luận nêu điều kiện $t_S\ge40\,t_T$ và flash $t_S=2\,t_T$.
- **Sửa v8:** F7-1: dòng $4\,662-19\,532{,}8=37\,292\cdot0{,}1-4\,650\cdot4=-14\,870{,}8$ ms (tính lại từ bảng); Kết luận giới hạn $M=30$, bỏ câu flash; ghi chú diễn giả sửa câu đầu.
- **Sửa v10:** công thức bỏ $T_h$ và chú giải; dòng cuối "chọn sai khi $M\le201$".
- **Sửa v10b:** theo `deck-acc-v7.md` §1: trả lại $T_h\ \ge$ và chú giải "$T_h$: thời gian băm"; Kết luận bỏ "so với $14\,500$" để giữ ≤ 40 (39).
- **Quyết định:** thêm.
- **Số đếm:** 38 (`deck_lint`, v10, trước 40; trần 40). **note-topic-id:** `lec-13-topic-23`. **Mục tiêu:** 3, 4, 5.

## 7. Bản đồ mục tiêu (NT34)

Năm mục tiêu trên `s01-03` (mỗi dòng động từ cộng đối tượng, ≤ 12 âm tiết), mỗi mục tiêu gắn trang và bài tập. Trang khung (`s01-01`, `s01-04`, `s06-06`, trang tiêu đề mạch) không gắn mục tiêu; mọi trang nội dung khác phục vụ ít nhất một mục tiêu.

| Mục tiêu | Trang | Bài tập |
|---|---|---|
| 1. Tính chi phí sắp xếp–trộn ngoài bộ nhớ | `s01-05` … `s01-08`, `s02-02` … `s02-12`, `s06-05` (câu 1), `s07-01` … `s07-03` | 13.2, 13.7 |
| 2. Chọn số khối đệm và cách tạo đoạn | `s03-01` … `s03-10`, `s07-03` … `s07-05` | 13.3, 13.6, 13.8, 13.13 |
| 3. Chứng minh tính đúng của kết nối theo khối | `s01-09`, `s01-10`, `s04-01` … `s04-11`, `s07-06`, `s07-07` | 13.1, 13.4, 13.9(a) |
| 4. Tính chi phí các thuật toán kết nối | `s05-01` … `s05-17`, `s06-02`, `s07-08`, `s07-09` | 13.5, 13.9(b)(c), 13.10, 13.11, 13.12, 13.15 |
| 5. Chọn thuật toán kết nối theo bộ nhớ | `s01-11`, `s04-09`, `s04-10`, `s05-14`, `s05-17`, `s06-02`, `s06-03`, `s06-04`, `s06-05` (câu 2, 3), `s07-10` … `s07-13` | 13.9(d), 13.14 |

Đối chiếu với bảng "Mục tiêu và bài tập" của `exercises.md` v3: khớp mọi hàng; deck thêm 13.9(a) cho mục tiêu 3 (tệp bài tập ghi "13.9 (phần chi phí)") và 13.11, 13.12, 13.15 cho mục tiêu 4 như tệp bài tập.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi | Phương án | Hiểu nhầm mà phương án sai bắt | Lời giải trên mặt trang |
|---|---|---|---|---|---|
| 1 | `s01-07` | đọc mọi bản ghi theo thứ tự lá tốn bao nhiêu lần định vị | 4 · 400 · 10 000 | 4: lẫn với chiều cao $h_i$; 400: coi bản ghi cùng khối được đọc liền nhau như tệp phân cụm | `s01-08`: khoảng 10 000 lần, 41 000 ms so với 44 ms |
| 2 | `s02-05` ▶ | bốn đoạn, $K=2$: mấy lượt trộn | 1 · 2 · 3 | 1: quên $K=M-1$; 3: đếm số lần trộn $D-1$ thay cho số lượt | fragment 4 của `s02-05`: 2 lượt |
| 3 | `s03-03` | đổi $b_b=1$ thành $b_b=2$ khi $M=25$ | giảm gần một nửa · không đổi · tăng | chỉ thấy định vị giảm, quên $K$ giảm; quên số lượt có thể tăng | `s03-04`: tăng, $K=11<16$, 2 768 so với 1 848 ms |
| 4 | `s04-09` | $M=3$: bảng nào làm quan hệ ngoài | bảng sinh viên · bảng đăng ký học · như nhau | "như nhau" vì lần truyền gần bằng; mang kết quả của vòng lặp lồng sang | `s04-10`: bảng sinh viên, 4 810 so với 7 240 ms |
| 5 | `s05-12` ▶ | phân hoạch của quan hệ nào phải vừa bộ nhớ | $r_i$ · $s_i$ · cả hai | $r_i$ vì quan hệ dò lớn hơn; "cả hai" vì nghĩ DÒ nạp trọn $r_i$ | fragment 2 của `s05-12`: $s_i$ |
| 6 | `s06-05` | ba câu tự kiểm tra | kết quả một số hay một lựa chọn | — | ghi chú diễn giả (NT15) |
| 7 | `s07-01`, `s07-04`, `s07-06`, `s07-10` | Bài tập 13.7, 13.8, 13.9 (a)–(c), 13.9 (d) | — | ghi ở ghi chú diễn giả trang đề | `s07-02`, `s07-03`, `s07-05`, `s07-07` … `s07-09`, `s07-11` … `s07-13` |

**Ví dụ chính của mỗi mạch (NT23, v3):** mạch 1: hai bảng mẫu; mạch 2: mười hai bản ghi; mạch 3: bảng đăng ký học với $M=25$; mạch 4: hai quan hệ nhỏ; mạch 5: hai quan hệ nhỏ. Các lần chạy tay thêm mà NT-DSFA-14 đòi (mỗi listing một chạy tay ngay sau) và các trang chi phí trên hai bảng mẫu ghi thành ngoại lệ NT23 ở mục 11. v4: dữ liệu gấp 100 lần (VD 13.18) vào `s05-14` thành hai hàng kết quả và một vế của dòng Diễn giải, không thành ví dụ thứ hai; `s06-03` chỉ nhắc lại (NT15).

## 9. Số đã tính lại

Gói mã chép vào scratchpad của phiên và chạy bằng `python -B`; không sửa gói.

- `check_practice.py`: "Mọi phép kiểm của Bài 13 đều đạt." (Mục 1: 41 000 ms; 220 410, 141 640, 58 ms. Mục 2: 60 lần truyền, 44 lần định vị; $M=3$: 6 800, 6 268, 25 752 ms; $M=25$: 1 200, 432, 1 848 ms. Mục 3: bảng $b_b$, nhỏ nhất 1 288 ms ở $b_b=5$; đoạn 6, 4, 2; Bài tập 13.3: 7, 3, 2. Mục 4: 10 và 4; 4 810, 7 240, 298, 454, 250 ms. Mục 5: 123 410, 61 910; 34 654, 6 410, 2 310; 1 520, 356, 1 576; băm lai 1 300 (13,3%). Mục 6: 205 408, 149 164; 105 208, 42 082. Tình huống 13.1: 5 160 so với 1 880 ms.)
- `sap_xep_ngoai.py`: bốn đoạn [a19, d31, g24], [b14, c33, e16], [d21, m3, r16], [a14, d7, p2]; lượt 1 cho hai đoạn; 2 lượt; 60 lần truyền, 44 lần định vị; chọn thay thế cho 3 đoạn dài 6, 4, 2.
- Tính tay bằng Python trong scratchpad, khớp ghi chú và `exercises.md`:
  - vòng lặp lồng: $5\,000\cdot400+100=2\,000\,100$ lần truyền, $5\,100$ lần định vị, $220\,410$ ms; bảng đăng ký học ngoài $1\,000\,400$, $10\,400$, $141\,640$ ms;
  - sắp xếp–trộn: $M=20$: $p=2$, $2\,000$, $1\,240$, $5\,160$ ms; $M=21$: $1\,200$, $440$, $1\,880$ ms; $M=10$: $D=40$, $p=2$, $2\,000$, $1\,280$, $5\,320$ ms; $b_b=5$: $272$ lần định vị, $1\,288$ ms; $M=3$ với đoạn trung bình 6 khối: 67 đoạn, 7 lượt, 6 000 lần truyền;
  - kết nối theo khối: $M=3$ sinh viên ngoài $40\,100$, $200$, $4\,810$ ms; đăng ký học ngoài $40\,400$, $800$, $7\,240$ ms; $M=20$: $2\,500$, $12$, $298$ ms và $2\,700$, $46$, $454$ ms; $M=25$: $2\,100$, $10$, $250$ ms; phản ví dụ $b_r=19$, $b_s=36$, $M=20$: 91 so với 74;
  - kết nối dùng chỉ mục: $123\,410$, $61\,910$ ms; 2 sinh viên $24{,}6$ ms; 3 sinh viên $73{,}8$ ms so với 44 ms;
  - kết nối băm: $M=3$: 6 lượt, $6\,500$, $6\,000$, $24\,650$ ms; $M=25$, $b_b=1$: $1\,500$, $1\,010$, $4\,190$ ms; băm lai $1\,300$, $908$, $3\,762$ ms; Bài tập 13.5 ($M=45$): $1\,100$, $808$, $3\,342$ ms;
  - Bài tập 13.7: $b_b=1$: $p=1$, $3\cdot10^7$, $10\,002\,000$, $53\,010$ s, định vị chiếm khoảng 94%; $b_b=100$: $K=99$, $p=2$, $5\cdot10^7$, $302\,000$, $6\,510$ s; tỉ số khoảng $8{,}1$;
  - Bài tập 13.8: $500{,}04$ s và $506{,}04$ s; hiệu $6$ s $=200\,000-194\,000$ ms; khoảng $1{,}2\%$;
  - Bài tập 13.9: $M=8$: $201\,800$ so với $201\,500$; $M=30$: $\ell_1=29$: $44\,300$, $58$, $4\,662$ ms; $\ell_2=54$: $44\,700$, $108$, $4\,902$ ms (số $4\,902$ do storyboard tính, tệp bài tập không ghi); trộn $p_1=1$, $p_2=2$: $14\,500$, $10\,054$, $41\,666$ ms; băm $n_h=27$: $7\,008$, $4\,708$, $19\,532{,}8$ ms; ngưỡng không đệ quy $M\ge29$; $\ell_1\le4$ khi $M\ge202$; $M=201$: $8\,300$ so với $6\,916$; bảng $M=3..8$ (126 480 / 169 970; 63 280 / 94 530; 42 266 / 75 670; 31 680 / 75 670; 25 360 / 56 810; 21 252 / 56 810 ms); $M\ge9$: theo khối $\le18\,250$ ms; băm $\ge19\,090$ ms; $M=100$, $b_b=11$: băm $6\,932$, $452$, $2\,501{,}2$ ms; theo khối $14\,300$, $18$, $1\,502$ ms.

## 10. Ngân sách và mật độ

| Mạch | Trang | Phút | Trang có hình | Trung vị ước | Số đếm ước lớn nhất (trần) |
|---|---|---|---|---|---|
| 1 | 11 | 15 | 4 | 37 | 54 (`s01-04`, 60); trang trần 40: 39 (`s01-11`) |
| 2 | 13 | 25 | 3 | 31,5 | 40 (`s02-08`, `s02-10`, 40) |
| 3 | 11 | 15 | 5 | 27 | 40 (`s03-08`, 40) |
| 4 | 12 | 20 | 3 | 30 | 40 (`s04-09`, 40) |
| 5 | 18 | 35 | 5 | 28 | 40 (`s05-09`, `s05-14`, `s05-17`, 40) |
| 6 | 7 | 10 | 1 | 37 | 59 (`s06-02`, 60); trang trần 40: 37 (`s06-05`) |
| 7 | 14 | 60 | 5 | 28 | 57 (`s07-06`, 60); trang trần 40: 40 (`s07-02`) |
| Tổng | 72 + 14 (v6b) | 120 + 60 | 26 | 28 | |

**Số đo v6 trên deck** (`deck_lint.py`, trang được đếm, không kể bìa và trang tiêu đề mạch): mạch 1: 10 trang đếm, 4 có hình, trung vị 36, lớn nhất 52 (`s01-04`, 60), trang trần 40: 40 (`s01-02`); mạch 2: 12, 3, 30,5, 40 (`s02-07`); mạch 3: 10, 5, 28,5, 39 (`s03-05`); mạch 4: 11, 3, 32, 40 (`s04-09`); mạch 5: 17, 5, 29, 60 (`s05-14`, trang so sánh, trần 60), trang trần 40: 40 (`s05-07`); mạch 6 (v6b): 6, 1, 39,5, 55 (`s06-02`, 60), trang trần 40: 40 (`s06-05`), `s06-06` gộp: 51; mạch 7: 13, 5, 29, 59 (`s07-01`, 60). Cả deck (v6b): trung vị 30, 38/79 trang trên 30, không trang nào vượt trần. Số đếm trước và sau của từng trang sửa ở v6 ghi trong trường "Số đếm" của trang.

- Trung vị của 79 trang được `deck_lint.py` đếm (trừ bìa và bảy trang tiêu đề mạch): 28 (v5; v4: 28; v3: 28; v2: 27; v1 ghi 31–32). 40 trang có số ước ≤ 28. Số ước lấy bằng bộ đếm mô phỏng `deck_lint.py` (mục 2); nhãn hình không được bộ đếm tính, nên mọi nhãn mới giữ ≤ 5 âm tiết (mục 5).
- Mọi trang có số đếm ước ≤ trần của nó; trang có hình ≤ 30; không trang nào cần ngoại lệ mật độ. Tám trang chạm đúng trần 40 (`s02-08`, `s02-10`, `s03-08`, `s04-09`, `s05-09`, `s05-14`, `s05-17`, `s07-02`) và `s06-02` (59) sát trần 60: người viết deck đo trước các trang này (v5).
- Dự phòng khi số đo của deck vượt 30: chuyển xuống ghi chú diễn giả theo thứ tự: dòng nối không mang số, dòng thứ hai của trang ý tưởng (`s04-03`, `s05-05`), dòng "Trường hợp biên:" (`s04-04`), mục thứ ba của danh sách cài đặt (`s02-08`, `s04-06`); không cắt dòng thay số, dòng "Trực quan." hay lời giải câu hỏi.

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| `STRUCT` (ID bìa) | `s01-01` | ID `lec13-s01-01` theo mẫu học phần; công cụ nhận bìa theo trang đầu |
| `STRUCT` (mạch cuối, trang cuối, số mạch) | `s06-06`, mạch 7 | recitation đứng sau Tổng kết (NT-DSFA-10), nên mạch cuối không mang tên "Tổng kết" và trang cuối của deck là trang recitation; bảy mạch |
| `NOTES150` | `s02-09`, `s03-08`, `s04-07`, `s05-08`, `s06-03` | ghi chú diễn giả của trang tính đúng hay vấn đề trung tâm tới khoảng 250 âm tiết (CLAUDE.md học phần); v2 chuyển thêm chữ từ mặt trang xuống ghi chú diễn giả, người viết deck giữ mỗi ghi chú ≤ 250 âm tiết |
| NT23 (một ví dụ mỗi mạch) | `s02-07`, `s02-11`; `s03-06`, `s03-07`; `s04-08` … `s04-10`; `s05-03`, `s05-04`, `s05-07`, `s05-09`, `s05-12`, `s05-14`, `s05-17` | ví dụ chính ở mục 8; NT-DSFA-14 đòi một chạy tay ngay sau mỗi listing, và mỗi chi phí thay số trên hai bảng mẫu để nối với vấn đề trung tâm (v3, vòng rà 1, G-1) |
| `NOTECOPY` | `s01-04` | tên mạch 2–4 trùng tên mục `##` của ghi chú (bắt buộc, NT10) |

v2 bỏ ngoại lệ `SYLL40`: mọi trang trần 60 đều có tiêu đề khớp biểu thức `cap60` ("Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tài liệu tham khảo", trang "Bài tập …" không có "Lời giải:"); các trang bảng chi phí, bảng ứng dụng, bảng so sánh và lời giải recitation nay dưới 40.

## 12. Chỗ lệch kế hoạch và nguồn

1. **Phân bổ trang** 11/13/10/12/18/8 so với `outline.md` §14 12/13/9/12/19/7: mạch 1 gộp hai bảng ứng dụng; mạch 3 tách lời giải $b_b$ khỏi câu hỏi; mạch 5 gộp tràn bảng băm vào `s05-14`; mạch 6 thêm bảng P4 (`s06-02`). Tổng vẫn 72 + 14 (đến v5; v6 thành 73 + 14, v6b về 72 + 14 với mạch 3: 11, mạch 6: 7; mục 12.24). Điều phối viên chấp nhận ngày 2026-12-22 vì ba lý do: tổng đúng trần NT-DSFA-15; mỗi lần lệch giữ đủ trình tự NT-DSFA-14 của mạch (mạch 1 vẫn có bài toán, ví dụ, ứng dụng, cách làm thô; mạch 5 vẫn đủ bốn vòng ngắn); và trang thêm ở mạch 3, mạch 6 là trang lời giải và bảng P4 mà NT33, P4 đòi trên mặt trang.
2. **"Vấn đề trung tâm"** đặt ngay sau "Nội dung" (`s01-05`) theo khung NT11 mặc định, khác Bài 12.
3. **Tên mạch 5** dạng ngắn "Kết nối dùng chỉ mục, trộn, băm và băm lai" (`outline.md` R10); tên mục `##` 5 của ghi chú dài hơn.
4. **Câu hỏi mạch 2 và 5** là một bước của trang chạy tay, hiện ở lượt kế tiếp (NT33 cho phép; điều phối viên giữ ngày 2026-12-22). Khi hiện hết, lời giải nằm trên mặt trang: `s02-05` "**Lời giải:** 2 lượt", `s05-12` "**Lời giải:** $s_i$".
5. **Thời gian $b_b=2$:** 2 768 ms theo ghi chú (số đếm của gói); `outline.md` ghi 2 728.
6. **Ví dụ 13.12:** 123 410 ms theo ghi chú; `outline.md` ghi 102 910.
7. **Chi phí kết nối băm** dùng cận trên của Mệnh đề 13.32 (1 576 ms) như Bảng 1 của ghi chú.
8. **Bài tập cuối mạch 5:** Bài tập 13.5 (kết nối băm lai, $M=45$) theo ghi chú; `outline.md` ghi 13.7 (đánh số cũ). v3: câu (a) của 13.5 thành "**Câu hỏi (Bài tập 13.5):**" ở cuối `s05-17`, viết dạng mệnh lệnh "kiểm tra bộ nhớ đủ" thay cho "có … không?" (BT-DSFA-5); Bài tập 13.3 rời `s03-09`, chỉ còn ở bảng "Bài tập về nhà".
9. **Bảng vết `s02-07`** bỏ cột "Đoạn mới đến lúc này" của ghi chú; bảng vết chọn thay thế và kết nối băm vẽ thành hình chồng lớp (NT30) thay cho bảng của ghi chú.
10. **Bài tập tổng hợp** của Tổng kết là 13.6 (không trùng recitation): ngắn, ở mức nhận biết, không đưa khái niệm mới (NT15; điều phối viên chốt 2026-12-22). v6: 13.6 dời về cuối mạch 3 (`s03-10`, NT-DSFA-14 bước 10); chỗ của nó ở Tổng kết thành lưu đồ chọn thuật toán kết nối (`s06-04`).
11. **Recitation theo `exercises.md` v3:** 13.7 = Exercise 15.17(a)(b) với (a) thời gian, (b) số lượt; 13.8 = 15.17(c) flash; 13.9 = Practice Exercise 15.3(b)–(d), câu (a)–(d). v3: đề câu (d) của 13.9 có trang riêng `s07-10`; chỗ lấy từ việc gộp trang đổi dữ kiện với trang $b_b=1$ của 13.7 (`s07-02`), nên recitation giữ 14 trang. Giả thiết câu (b) của 13.9 ("các bản ghi cùng một giá trị $C$ luôn vừa bộ nhớ") nằm trên mặt trang `s07-06`. Hàng $r_2$ ngoài ở `s07-13` có thời gian 4 902 ms do storyboard tính; trang tự trình bày phép tính, `exercises.md` không đổi.
12. **Công thức $K=\lfloor M/b_b\rfloor-1$** ở `s03-01` là công thức phụ, không nhãn và không dòng "Trực quan." (trang chạm trần hình); công thức trung tâm của cải tiến là MĐ 13.13 ở `s03-02`.
13. **Cắt mật độ v2** (điều phối viên 2026-12-22, mục 14 điểm 6), theo NT30 trước, không tách trang, không thu chữ, không thay chữ bằng ký hiệu:
    - bảng thay chữ: `s01-08` (hai hàng thay số), `s01-11` (bốn hàng `Hệ thống | Sắp xếp | Kết nối`), `s03-08` (Mệnh đề (a), (b)), `s04-08` (bảng thay số hai hàng, chú giải thay bảng thành phần), `s05-03` (cột *tra* rồi *ghép*), `s05-04` (bảng $c_s$ hai hàng), `s05-08` (bảng bất biến), `s05-09` (bảng thành phần, thời gian vào hàng tổng), `s05-13` (bảng thành phần), `s05-14` (phân hoạch đệ quy vào ô bảng), `s05-17`, `s06-01`, `s06-02` (bảng tổng kết rút gọn cột);
    - chữ xuống ghi chú diễn giả: số hiệu mệnh đề, số phụ ($61\,910$ ms; $M=25$: 6 410 ms; $M=10$: $q=2$; kiểm $M=30$ ở `s07-08`), phi ví dụ `s02-02`, dòng "Đọc trước" `s01-04`, dòng "Trực quan." của `s03-09` (hình xe ủi tuyết mang trực giác), "Diễn giải" `s05-09`, chi tiết đề recitation (`s07-01`, `s07-04`, `s07-06` giữ dữ kiện cần để giải, phần diễn đạt đầy đủ ở ghi chú diễn giả), chi tiết tài liệu `s06-07`;
    - thuật ngữ tiếng Anh *outer relation*, *inner relation* chuyển lên `s01-10`, nơi hai từ xuất hiện lần đầu.

14. **Sửa v3 theo phân loại vòng 1** (`sb-triage-v1.md`, 57 chấp nhận, 30 yêu cầu sửa; điều phối viên 2026-12-22). Mạch 2 đổi thứ tự: listing SẮP-XẾP-NGOÀI `s02-04` → chạy tay các lượt `s02-05` → TRỘN-NHIỀU-ĐƯỜNG `s02-06` → chạy tay trộn nhóm đầu `s02-07`. Recitation gộp trang đổi dữ kiện với trang $b_b=1$ (`s07-02`) để đề câu (d) của 13.9 có trang riêng `s07-10`; vẫn 14 trang. Bài tập 13.6 (`s06-04`) giữ một trang: tiêu đề mang số bài, đề đủ (a)(b)(c), lời giải chỉ kết quả trong bảng ba hàng, lập luận ở ghi chú diễn giả, không `\tC` cho $K$; không cần gộp trang khác của mạch 6.
15. **Mục được áp có rút gọn để giữ trần** (chỉ thị chung của bảng phân loại: trang vượt trần thì cắt theo §10; phần bỏ đều nằm trong ghi chú diễn giả):
    - `s01-11`: ô bảng rút gọn ("sắp ngoài; lồng, trộn, băm"; "băm"; "gửi bảng nhỏ"); dòng "Hai cách thô trả giá theo từng bản ghi…" xuống ghi chú diễn giả, vì bảng và dòng cộng lại khoảng 48 > 40;
    - `s01-02` ($f_r$), `s01-06` ("kể cả khối vào và ra"), `s01-07` ("lá ở bộ đệm"), `s01-09` (`takes.ID = student.ID` thành "cùng `ID`"), `s04-03` (220 410 ms), `s05-01` ("theo tên"), `s05-09` (vai $r$, $s$; "đã sắp thắng theo khối"), `s05-15` ($b_b=1$, 1 500 lần truyền): dữ kiện phụ xuống ghi chú diễn giả;
    - `s02-08`: mục khóa trùng bỏ vế "`heapq` không so bản ghi"; `s02-11`: dòng Diễn giải bỏ "định vị chiếm 97%" và hai nhãn $M$; `s02-10`: dòng Mô hình rút còn "mỗi khối một lần định vị; bỏ lần ghi cuối";
    - `s03-04`: dòng $M=3$ xuống ghi chú diễn giả; `s03-05`: dòng mở viết "TẠO-ĐOẠN, $M=3$: 134 đoạn, 8 lượt.", câu để dành rút gọn; `s03-08`: "(b) mọi đoạn trừ đoạn cuối dài ít nhất $m$";
    - `s04-02`: dòng thay số còn "6 tập chứa 35 cặp", $\ell=2$, $b_s=3$ ở ghi chú diễn giả; `s04-07`: vế "mỗi bản ghi ghép đúng một lần" xuống ghi chú diễn giả, phi ví dụ viết bản ghi gọn d8N, d13N; `s04-09`, `s04-10`: gộp, rút dòng;
    - `s05-03`, `s05-07`: bản ghi ghép viết gọn a3A như hình chạy tay; `s05-04`: bỏ dòng Mô hình (phương án dự phòng của chỉ thị), câu "thắng một lượt quét…" gộp vào dòng Trực quan; `s05-14`: "đệ quy (recursive partitioning), 6 lượt";
    - `s06-05`: bỏ dòng "trả lời và nêu kết quả đã dùng"; `s07-13`: dòng $M=100$ xuống ghi chú diễn giả.
16. **Mục không làm:** hình đầu đọc ở `s02-10` (bảng phân loại ghi "không làm"); ba mục chờ tác giả còn lại ở mục 13.

17. **Sửa v4 theo phân loại vòng 2** (`sb-triage-v2.md`; điều phối viên 2026-12-22). Bảy lỗi do chỉ thị vòng 1 sinh ra đã sửa đúng chữ của bảng phân loại: `s01-09` ($\theta$: $r.A=s.A$, định nghĩa bản ghi ghép), `s02-08` (mỗi lô một lần định vị, kể cả lô liền sau), `s02-10` (Mô hình $b_b=1$; tên hàng ghi đọc liền hay xen kẽ), `s03-04` ("cũng 2 lượt như $b_b=2$"), `s03-08` (nhãn "**Bất biến:**" đứng với phát biểu bất biến), `s04-02` (6 ô chia 35 cặp; 5 cặp khớp), `s06-03` (theo khối thắng vì bảng sinh viên chỉ 100 khối). Câu hỏi trung tâm lên tiêu đề `s06-03`; $\sqrt{b_s b_b}$ về `s05-13`; VD 13.18 về `s05-14` (thay hàng $M=25$ trùng `s05-17`), nên mạch 6 chỉ nhắc lại (NT15). Các trang không hình bỏ màu (NT32).
18. **Mục v4 áp có điều chỉnh** (lý do kèm theo; phần chuyển đi nằm ở ghi chú diễn giả của trang):
    - `s03-02` (N3-2): dòng thay số giữ $b_b=5$ và thêm 2 000 lần truyền, không dùng $b_b=2$ như đề xuất, vì $b_b=2$ là câu hỏi của `s03-03` (NT33, cùng lý do với N0-3);
    - `s05-17` (N5-12): đủ dữ kiện của đề, nhưng viết "kiểm tra bộ nhớ đủ" thay cho "bộ nhớ đủ?" (BT-DSFA-5);
    - `s06-02` (N6-5): ô chi phí của "dùng chỉ mục" giữ công thức $b_r(t_T+t_S)+n_r\,c_s$ thay cho lời của Bảng 2, cột Bảo đảm của hai hàng đầu rút còn "đúng", để trang không vượt trần 60 (đang 60);
    - `s03-08` (N3-6): bảng ba hàng (a), (b), (c); câu "đoạn mới rỗng" (lý do của *mở đoạn mới*), lý do của (c) và dòng chi phí xuống ghi chú diễn giả để trang ≤ 40;
    - `s01-10` (N1-2): hàng "tốt nhất: $s$ vừa bộ nhớ" và câu "ghép theo `ID`" xuống ghi chú diễn giả; `s01-06` (N1-5): thuật ngữ lên tiêu đề, "thuộc tính $A$" bỏ khỏi dòng Đầu vào (hình mang); `s01-09`: "$M$ khối" rời dòng Đầu vào (ghi chú diễn giả giữ);
    - `s02-08` (N2-3): tên `doc_lo` xuống ghi chú diễn giả; `s02-11` (N2-5): dòng Diễn giải bỏ vì hàng tham chiếu "qua chỉ mục" trong bảng đã mang so sánh; `s02-07`: cột "Đọc vào", ô "hết" (đoạn nào hết ở ghi chú diễn giả);
    - `s04-09`: "mỗi nhóm một khối" xuống ghi chú diễn giả; `s05-14`: "6 lượt" của phân hoạch đệ quy xuống ghi chú diễn giả; `s05-15`: "phân hoạch dùng 6 khối" xuống ghi chú diễn giả (hình mang);
    - `s07-13` (N7-2): mặt trang giữ hai vế của kết luận; vế lý do "vì băm tốn nhiều lần định vị" nằm ở ghi chú diễn giả và ở cột định vị của bảng.
19. **Mục v4 không làm:** N2-7 (chi phí CPU $O(n_r\log K)$): §2 của ghi chú không có (NT3). N1-6: không thêm hàng "bộ tối ưu" vì §1 của ghi chú không có (lý do sai: ghi chú dòng 205 có câu bộ thực thi truy vấn chọn thuật toán kết nối theo chi phí; v5 thêm hàng này ở `s01-11`, mục 12.21); không viết câu nối sang mạch sau (VP). Các mục bác bỏ của bảng phân loại; không thêm trang (NT-DSFA-15).
20. **Ngoại lệ NT-DSFA-12 cho recitation (N7-10):** lời giải của Bài tập 13.7–13.9 nằm trên mặt trang theo thiết kế của mạch 7; trường "Việc của sinh viên" của các trang lời giải ghi "kiểm từng dòng lời giải" thay cho việc tự tính trước khi xem.

21. **Sửa v5 theo phân loại vòng 3** (`sb-triage-v3.md`, chỉ thị v5; điều phối viên 2026-12-22). Bảy lỗi số và lập luận do chỉ thị vòng 2 sinh ra: `s01-06` (12 khối, mỗi khối một bản ghi; R1-1), `s02-08` (không dùng "lô" trước mạch 3; R2-1), `s04-06` ($2\ell$ gồm $\ell$ lần nạp nhóm và $\ell$ lần quét $s$; định vị về $C_1$ là điều kiện đúng; R4-2), `s04-08` (vòng lặp lồng cùng cách xếp sinh viên ngoài: $5\,000\cdot400+100=2\,000\,100$, $5\,100$, $200\,010+20\,400=220\,410$ ms; R4-1), `s05-16` (PHÂN-HOẠCH-LAI như TL 13.34; R5-3), `s05-17` ($b_b=1$ trong đề 13.5; R5-1), `s06-03` (bỏ nhãn "ℓ + 1 lần"; R6-1). Lỗi nội dung: `s06-02` (Bảo đảm của băm và dùng chỉ mục ghi "đúng", điều kiện sang cột Đầu vào hay Chi phí; R6-3), `s03-08` (ô (c) "không *để dành*"; R3-1), `s05-11`/`s05-12` (Giả thiết không còn "$s_i$ vừa bộ nhớ", điều kiện đó vào Lời giải; lớp 0 của hình chưa chia ngăn; R5-2), `s02-10` (Mô hình "mỗi đoạn một khối đệm"; R2-2). Các trang tác động lớn: `s01-10` (công thức truyền và định vị, bốn nhãn, ô ms tách hai phần, hàng 58 ms; R1-2), `s01-11` (hàng bộ thực thi truy vấn; R1-3), `s02-01` ↔ `s02-02` (định nghĩa trước tính chất; R2-5; mã trang ở mục 12.1–20, 13, 15 là mã cũ), listing `s02-04`, `s02-06` (R2-3), `s02-09` (R2-8), `s02-11` (hình ba thanh; R2-4), `s03-01` (R3-3), `s03-07` (R3-2), `s03-09` (R3-6), `s04-03` (R4-5), `s04-07` (R4-3), `s05-08` (R5-4), `s05-14` (hàng theo khối $M=3$; R5-5), `s06-03` (R6-1, R6-2), `s07-02` (R7-3), `s07-07` (R7-5), `s07-13` (R7-2).
22. **Mục v5 áp có điều chỉnh** (để giữ trần; phần bỏ nằm ở ghi chú diễn giả):
    - `s01-11`: ba hàng (PostgreSQL, MySQL 8.0, bộ thực thi truy vấn); MapReduce và Spark SQL xuống ghi chú diễn giả; ô "chọn theo chi phí" (chi phí = lần truyền, lần định vị ở ghi chú diễn giả);
    - `s04-07`: phi ví dụ rút còn "nhóm 1 chỉ gặp $C_1$, nhóm 2 gặp $C_2$, $C_3$"; vế "quét $s$ một lần, chia khối cho nhóm" ở ghi chú diễn giả;
    - `s04-08`: bỏ dòng Mô hình ($\ell$ đã ở `s04-03`); tiêu đề cột đầu "Sinh viên ngoài", hàng "theo khối, $M=3$";
    - `s05-09`: không thêm "2 050 < 4 810 ms" (trang 40/40); mốc 4 810 ms nằm ở hàng mới của `s05-14`;
    - `s05-11`: "**Tính đúng:**" giữ "cặp khớp cùng $h$, nên cùng $i$" (R5-8 để người dựng deck);
    - `s05-17`: dòng Diễn giải giữ "định vị 3 632 trong 3 762 ms"; "bớt 13,3% lần truyền" xuống ghi chú diễn giả;
    - `s06-03`: hai dòng "Lần truyền: …" và "Bảng mẫu: …" (≤ 30); không vẽ cây quyết định (chờ tác giả, mục 14);
    - `s07-13`: Kết luận viết tỉ số bằng ký hiệu đã có ($t_S\ge40\,t_T$, $t_S=2\,t_T$); số bài (13.7–13.9) ở ghi chú diễn giả;
    - `s02-06`: dòng ghi khối ra tách hai dòng (12 dòng), để `<pre>` không tràn ngang.
23. **Mục nhỏ để người dựng deck xử lý** (chỉ thị v5, mục N; chữ đề xuất ở `sb-triage-v3.md` mục B; người dựng deck áp khi trang còn dưới trần):
    - Toàn bài: R0-4 (`s03-07`: "**Câu hỏi (Bài tập 13.3):** chạy CHỌN-THAY-THẾ, $m=3$, trên dữ liệu Bài tập 13.2.", rồi sửa mục 0, điểm 9).
    - Mạch 1: R1-4 (`s01-09`: Đầu vào thêm "bộ nhớ $M$ khối"; nhãn hình "$r(A,B)$", "$s(A,C)$", "xét 35 cặp"); R1-5 (`s01-02`: "**Nhắc lại:** khối ở bộ đệm không tốn I/O"); R1-7 (`s01-10`: v5 đã đưa hàng 58 ms trở lại, lệch có chủ ý với mục 12.18 của v4).
    - Mạch 2: R2-6 (`s02-07`: số đoạn trong ngoặc ở mọi ô, hàng *nạp khối đầu*, dòng chân "Đọc 6, ghi 6."); R2-7 (`s02-05`: "kể cả lượt cuối"; nhãn "D = 4/2/1" dưới ba cột).
    - Mạch 3: R3-5 (`s03-04`: vạch đứt 1 848 ms, nhãn "$b_b=1$"); R3-7 (`s03-06`, `s03-07`: ô trống từ lớp 4 của `run-b`, viền đứt cho $y$ kế tiếp); R3-8 (`s03-05`: "$p=\lceil\log_K D\rceil$, $M=3$: $\lceil\log_2134\rceil=8$", nhãn (1) lô, (2) chọn thay thế).
    - Mạch 4: R4-4 (`s04-02`: "2 nhóm × 3 khối: 6 ô, 35 cặp; 5 cặp khớp."); R4-7 (`s04-05`: dùng lưới chấm của `s04-02`; "2·3 + 4"); R4-9 (`s04-01`: đầu vào có $M$).
    - Mạch 5: R5-6 (`s05-09`, `s05-13`: "$b_r=400$, $b_s=100$" trong công thức hiển thị); R5-7 (`s05-07`: "m5 (bỏ f7)"); R5-8 (`s05-10`, `s05-11`: tiêu đề "Chia hai quan hệ bằng cùng hàm băm", nhãn "cùng A ⇒ cùng h"); R5-10 (`s05-06`: "$r$, $s$ theo $A$ (sắp trước nếu chưa)"); R5-11 (`s05-00`: ≤ 25 âm tiết, khóa là kết quả); R5-13 (`s05-01`, `s05-15`: bộ đếm "2 × 3 lần đọc", "2 × 12,3 ms"; tên dải "băm, b_b = 1", "băm, b_b = 5", "băm lai"); R5-14 (viết "a3A" ở `s05-03`, `s05-07`, `s05-12`).
    - Mạch 6: R6-6 (`s06-01`: "đoạn ≥ $M$ khối; trung bình $2M$ khối", tiêu đề cột "Công thức (truyền; định vị)"); R6-8 (`s06-04`: đề giữ chữ của `exercises.md`; (b) thêm "$b_b=2$: $K=11<16$, thêm một lượt").
    - Mạch 7: phần khóa của R7-1 (`s07-00`: "đĩa từ: định vị đắt · flash: định vị rẻ · lần truyền hay thời gian"; lời dẫn vẫn bác, NT12); R7-4 (`s07-03`: bỏ `\tC`, v5 đã áp); R7-6 (`s07-09`: $6\,900=3\cdot2\,300$ có nhãn số, "**Giả thiết:** khối đầy"); R7-7 (`s07-12`: $4\cdot2(800+1\,500)+0{,}1\cdot6\,900=19\,090$; hình `s07-11` thêm chấm "M = 30", "quét ≤ 4 lần", "băm: 3 lần"); R7-8 (`s07-05`: phần gạch chéo 200 s, khung đứt 194 s; "$t_S/t_T$ bằng 2, so với 50 ở đĩa từ"); R7-10 (`s07-06`: thêm nếu ≤ 60, không rút chữ đề); R7-11 (`s07-08`, `s07-12`: hàng tổng, "kiểm hàng $M=4$").
24. **Sửa v6 theo phân loại deck vòng 1** (`deck-triage-v1.md` §2, §4; điều phối viên 2026-12-22, quyết định 1–7):
    - **Số trang.** Chỉ thị ghi "mạch 6 giữ 8 trang; tổng vẫn 72 + 14", nhưng mạch 3 tăng từ 10 lên 11 trang (`s03-10`) còn mạch 6 giữ 8, nên phần giảng là 73 trang, quá trần NT-DSFA-15 một trang. Phương án bớt một trang (chờ điều phối viên): gộp `s06-05` (câu hỏi tự kiểm tra) với `s06-06` (bài tập về nhà) như `deck-triage-v1.md` đã nêu, hay bỏ một trang chạy tay khác. Deck v6 chưa gộp. **v6b (điều phối viên):** gộp "Bài tập về nhà" vào "Tài liệu tham khảo" thành `s06-06`, giữ `s06-05` riêng; mạch 6 còn 7 trang, tổng 72 + 14. Liên kết `#/N` của trang Nội dung trỏ tới mạch, không đổi.
    - **Mã trang.** Lưu đồ chọn thuật toán đặt vào đúng chỗ `s06-04` cũ, nên `s06-05` không đổi mã (v6b: `s06-07` cũ thành `s06-06`); Bài tập 13.6 mang mã `s03-10`.
    - **Lưu đồ `s06-04`.** Điều phối viên nêu bốn quy tắc theo thứ tự chỉ mục → đã sắp → băm → còn lại. Bản v6 thêm hàng thứ ba "quan hệ nhỏ vừa vài nhóm → theo khối", trước hàng băm, lấy từ tóm tắt chương của ghi chú và cột "Chọn khi" của Bảng 2 (theo khối hợp khi một quan hệ vừa vài nhóm $M-2$ khối); thiếu hàng này thì hai bảng mẫu đi vào hàng băm, ngược với Bảng 1 (theo khối thắng băm ở cả ba mức bộ nhớ). Nếu điều phối viên muốn đúng bốn hàng, bỏ hàng thứ ba và ghi câu này vào ghi chú diễn giả. **v6b:** điều phối viên chấp nhận năm hàng (có trong Bảng 2 và tóm tắt của ghi chú); lớp `jn-flow` bỏ khỏi HTML vì `.ex-table` hiển thị đúng. **v6c (`deck-acc-v3.md` điểm 1):** bỏ thứ tự kiểm tra; trang thành bảng `Thuật toán | Đòi hỏi | Chọn khi` theo Bảng 2, không hàng "còn lại" (NT3).
    - **Trang `s05-14`** đổi tiêu đề "So sánh: …" để dùng trần 60 (điều phối viên duyệt); `s01-08` thay bảng bằng hai dòng thay số (điều phối viên duyệt).
    - **CSS.** Hai dòng thêm vào cuối khối `.lecture-joins` của `lecture-course.css`: `.ex-table.jn-nowrap` (cột số không xuống dòng, `s01-10`) và `.jn-split.jn-split-r2` (cột phải rộng 1,9 phần, `s03-02`).
    - **Hình.** Mười tám hình H1–H18 do tác tử vẽ hình làm lại cùng tên tệp; `alt` của 19 trang lấy theo `<desc>` mới của SVG.

## 13. Đề xuất sửa ghi chú

Không có đề xuất chặn. Deck không cần ghi chú đổi. Số trên deck giữ đúng số của ghi chú.

1. (v1, rút ở v3) Ví dụ 13.7: ghi chú đã nói các dòng $b_b=2,4,6,8$ là số đếm, nên đề xuất được rút (điều phối viên 2026-12-22).
2. (v1) Thêm 4 902 ms vào "Kiểm tra lại" của Bài tập 13.9: điều phối viên không làm (2026-12-22), vì `exercises.md` đã công bố và `s07-13` tự trình bày phép tính.
3. (v3, hàng chờ tác giả, NT3) Ví dụ 13.16: dòng Diễn giải nói thêm rằng với $M=20$ kết nối băm ít lần truyền hơn kết nối theo khối (1 520 so với 2 500) nhưng nhiều lần định vị hơn (356 so với 12), nên chậm hơn. Deck đã nêu ý này ở `s05-14`.
4. (v3, hàng chờ tác giả, NT3) Tiêu đề Bài tập 13.3 và 13.5 (ghi chú, `exercises.md`) thiếu nguồn sách (BT-DSFA-1).

## 14. Điểm chờ tác giả hay điều phối viên

Điều phối viên quyết cả sáu điểm ngày 2026-12-22:

1. Bài tập tổng hợp của Tổng kết dùng 13.6: ngắn, ở mức nhận biết, không đưa khái niệm mới (NT15). Đã áp ở `s06-04`.
2. Chấp nhận phân bổ 11/13/10/12/18/8 = 72 trang; lý do ở mục 12.1.
3. **A4:** trong `<pre>` viết `b<sub>b</sub>`; ở chỗ khác theo quy ước của Bài 12: chữ chỉ số Unicode khi có, chỉ số chạy trong ngoặc vuông. Đã ghi ở mục 2, mục 3 và sửa các listing `s03-02`, `s05-11`.
4. Hình cũ của Bài 13 (`bplus-*`, `static-hash*`, `bitmap-query*`, `btree-compare*`, `index-cost*`) sẽ bị xóa trong commit deck. Đã ghi ở mục 0, mục 5.
5. Giữ câu hỏi mạch 2 và mạch 5 ở dạng một bước chạy tay, hiện ở lượt kế tiếp (NT33); mỗi câu có lời giải trên mặt trang khi hiện hết (mục 8, mục 12.4).
6. Cắt thêm ngay trong storyboard tới trung vị ước ≤ 28: v2 đạt 27, mọi trang dưới trần (mục 10, mục 12.13).

Quyết định v3 (điều phối viên 2026-12-22, khi duyệt phân loại vòng 1):

7. Chấp nhận các quyết định trong mạch của người phân loại: đổi thứ tự mạch 2 (`s02-04` → chạy tay các lượt → TRỘN-NHIỀU-ĐƯỜNG → chạy tay trộn); bác đề xuất dời trang ứng dụng ở mạch 1; giữ Ví dụ 13.18 ở Tổng kết (ghi chú diễn giả `s06-03`); bác hai số không có trong ghi chú.
8. `s06-04`: giữ một trang, dưới trần 40; đề đủ (a)(b)(c); lời giải chỉ kết quả, lập luận ở ghi chú diễn giả; không `\tC` cho $K$. Đã áp (39).
9. 13.9(d): giữ trần 14; gộp `s07-02` với trang $b_b=1$, đề (d) có trang riêng `s07-10`, rồi hai trang lời giải `s07-11`, `s07-12`.
10. Ví dụ 13.16 và nguồn Bài tập 13.3, 13.5 vào hàng chờ tác giả (mục 13, điểm 3, 4); rút đề xuất Ví dụ 13.7 (mục 13, điểm 1).
11. `s07-06`: trả giả thiết câu (b) lên mặt trang. `s06-05` câu 3: thêm "đã ở bộ nhớ; B+-Tree $h_i=4$, bộ đệm rỗng".

Quyết định v4 (điều phối viên 2026-12-22, khi duyệt phân loại vòng 2):

12. **N0-1 bác bỏ:** giữ luận đề "Sắp xếp và ghép hai bảng lớn hơn bộ nhớ chỉ cần đọc mỗi khối vài lần." (17 âm tiết). Luận đề đề xuất gộp hai ý (ít lượt, dãy khối liền nhau), trái NT11; vai trò của lần định vị nêu ở ghi chú diễn giả của bìa và ở các mạch. Đã áp ở `s01-01` (v3 dùng luận đề của vòng 1, nay trả lại).
13. **M6-9 đã giải quyết:** `s06-04` một trang (điểm 8), lời giải (c) có thêm "$M=25$: $b_b=5$, 1 288 ms" (N6-8). Rút khỏi danh sách chờ.
14. **G-3 đã rút** (mục 13, điểm 1). **X9, G-4** giữ, chờ tác giả (mục 13, điểm 3, 4).
15. Ví dụ 13.18 chuyển về `s05-14` (N5-9), thay phần "giữ Ví dụ 13.18 ở Tổng kết" của điểm 7; `s06-03` chỉ nhắc lại.

Quyết định v5 (điều phối viên 2026-12-22, khi duyệt phân loại vòng 3; lượt sửa cuối, không còn vòng chấm storyboard):

16. `s01-11`: chấp nhận hàng "bộ thực thi truy vấn chọn thuật toán theo chi phí" (ghi chú dòng 205); quyết định "ghi chú không có" của vòng trước sai (mục 12.19, 12.21).
17. Luận đề giữ nguyên; điều kiện "bộ nhớ không quá nhỏ ($M\ge\sqrt{b}$, vài lượt)" vào ghi chú diễn giả của bìa, ví dụ $M=3$ (17 lần) ở mạch 2 cho thấy điều kiện. Là điểm để tác giả xem (R0-2, bảng dưới).
18. Cột "Chọn khi" hay cây quyết định chờ tác giả; hình `s06-03` không vẽ cây quyết định.

**Điểm chờ tác giả** (v5):

| Mã | Câu hỏi cho tác giả |
|---|---|
| R0-2 | Luận đề "Sắp xếp và ghép hai bảng lớn hơn bộ nhớ chỉ cần đọc mỗi khối vài lần." hứa quá khi bộ nhớ nhỏ: $M=3$ cho 17 lần đọc ghi mỗi khối khi sắp, theo khối quét $s$ 100 lần. Điều phối viên giữ luận đề và đặt điều kiện ở ghi chú diễn giả của bìa (điểm 17). Giữ, hay thêm điều kiện vào luận đề? |
| N6-7 (= R6-4) | Thêm cột "Chọn khi" (Bảng 2 của ghi chú) vào bảng P4 `Thuật toán \| Đầu vào \| Bảo đảm \| Chi phí` ở `s06-02` (đổi tham số P4; trang 59/60), hay một cây quyết định trong hình `s06-03`? Hiện nội dung cột này ở ghi chú diễn giả `s06-03`. |
| X9 | Đề xuất sửa ghi chú VD 13.16 (mục 13, điểm 3). |
| G-4 | Tiêu đề Bài tập 13.3, 13.5 thiếu nguồn sách (mục 13, điểm 4). |

**Điểm còn thiếu cho tác giả, theo mạch** (từ `sb-triage-v3.md` mục C, điểm chấm vòng 3; [nội dung]: lý do ở nội dung; [giới hạn]: lý do ở việc chấm storyboard bằng chữ; "v5" ghi phần đã sửa trong lượt này):

- **Toàn bài** (8,0–8,5): [giới hạn] mười một hình mới chỉ có mô tả; [nội dung] kế hoạch lệch mặt trang (v5 sửa, R0-1); luận đề hứa quá (chờ tác giả, R0-2).
- **Mạch 1** (7–7,5): [nội dung] `s01-10` chỉ nửa chi phí, mất mốc 58 ms (v5 sửa); thiếu "vì sao cần" và kết mạch do hàng bộ thực thi bị bác sai (v5 thêm hàng); [giới hạn] hình vào/ra `s01-06` chỉ có mô tả (v5 sửa số khối).
- **Mạch 2** (6,5–8,5): [nội dung] định nghĩa đứng sau tính chất, listing mơ hồ chỗ ghi đĩa, bất biến không có cách giữ, trang chi phí không hình (v5 sửa cả bốn); [giới hạn] hai lần chạy tay `s02-05`, `s02-07` chỉ có mô tả lớp và bảng.
- **Mạch 3** (7–8): [nội dung] ô (c) trống, độ phức tạp chọn thay thế bị cắt, cái giá $K<D$ của lô, hệ số 2 (v5 sửa ở `s03-08`, `s03-07`, `s03-01`, `s03-09`); [giới hạn] hình xe ủi và các lớp chọn thay thế chỉ có mô tả.
- **Mạch 4** (8–8,5): [nội dung] phi ví dụ, mục cài đặt, hàng vòng lặp lồng (v5 sửa); phản ví dụ của Hệ quả 13.23 vẫn ở ghi chú diễn giả vì trang chạm trần; [giới hạn] lưới chạy tay chỉ có mô tả.
- **Mạch 5** (7,5–8,5): [nội dung] mốc 4 810 ms (v5 thêm ở `s05-14`), lý do ở `s05-08`, Giả thiết lộ đáp án ở `s05-11`, $b_b=1$ trong đề 13.5 (v5 sửa); [giới hạn] vết trộn, các lớp băm chỉ có mô tả.
- **Mạch 6** (6–7,5): [nội dung] không có quy tắc chọn ("Chọn khi" chờ tác giả, N6-7); nhãn "ℓ + 1" và Bảo đảm của băm (v5 sửa); NT15 cấm dạy lại, nên "Hiểu trực quan thuật toán" và "Từ lý thuyết đến thuật toán" có trần cấu trúc ("Hiểu trực quan thuật toán" được miễn khỏi điều kiện dừng); [giới hạn] câu trả lời của câu hỏi trung tâm nằm trong một hình chỉ có mô tả.
- **Mạch 7** (6,5–7,5): [nội dung] kết luận chung nối ba bài, số hạng chi phí gắn bước thuật toán (v5 sửa `s07-13`, `s07-02`); BT-DSFA-11 loại ứng dụng và số ngoài `exercises.md`; [giới hạn] năm hình chỉ có mô tả.

## 15. Nhật ký

| Ngày | Phiên bản | Việc |
|---|---|---|
| 2026-12-22 | v1 | Tạo mới theo NT-DSFA-14, thay storyboard Bài 13 cũ; 72 + 14 trang; mạch recitation viết theo `exercises.md` v3 đọc lại ngay trước khi viết. |
| 2026-12-22 | v2 | Ghi sáu quyết định của điều phối viên (mục 14). Đếm lại mọi mặt trang bằng bộ đếm mô phỏng `deck_lint.py`; cắt theo NT30 (bảng thay chữ, chữ xuống ghi chú diễn giả), không tách trang; trung vị ước 31–32 xuống 27, bỏ ngoại lệ `SYLL40`. Quy ước A4 (`b<sub>b</sub>` trong `<pre>`). Đổi tiêu đề cột "Bước" thành "Phần" ở `s02-10`, `s05-13`. Thêm dòng "Trực quan." ở `s05-09`. Sửa mục 0, 2, 3, 4, 5, 10–15. |
| 2026-12-22 | v3 | Sửa theo phân loại vòng 1 (`sb-triage-v1.md`) và các quyết định của điều phối viên (mục 14, điểm 7–11): áp mọi mục chấp nhận và yêu cầu sửa, phần rút gọn để giữ trần ghi ở mục 12.15; đổi thứ tự mạch 2 (`s02-05` ↔ `s02-06`); recitation gộp `s07-02` với trang $b_b=1$, thêm trang đề câu (d) `s07-10`, đánh lại `s07-03` … `s07-09`; bỏ "Mạch này" ở ghi chú diễn giả trang tiêu đề mạch; nhãn hình mới ≤ 5 âm tiết (mục 5); đo lại toàn bộ: trung vị 28, mọi trang ≤ trần. Mục 0, 1, 3, 4, 5, 8, 10–15 cập nhật. |
| 2026-12-22 | v4 | Sửa theo phân loại vòng 2 (`sb-triage-v2.md`) và quyết định của điều phối viên (mục 14, điểm 12–15): sửa bảy lỗi do chỉ thị vòng 1 sinh ra; câu hỏi trung tâm lên tiêu đề `s06-03`, hình mới `chon-ket-noi-slide.svg`; $\sqrt{b_s b_b}$ về `s05-13`, VD 13.18 về `s05-14`; sáu hình mới, tám hình sửa (25 trang có hình); bỏ màu ở trang không hình; listing thêm dòng gọi (N0-6); luận đề giữ như v2; trường kế hoạch khớp mặt trang (N0-4). Đo lại toàn bộ: trung vị 28, 40 trang ≤ 28, mọi trang ≤ trần. Mục 0, 1, 4, 5, 8, 10, 12, 14 cập nhật; phần điều chỉnh và phần không làm ở mục 12.18–12.19. |
| 2026-12-22 | v5 | Lượt sửa cuối theo phân loại vòng 3 (`sb-triage-v3.md`, chỉ thị v5) và quyết định của điều phối viên (mục 14, điểm 16–18): sửa bảy lỗi số và lập luận của v4 và các lỗi nội dung (mục 12.21); `s01-10`, `s01-11`, `s06-03`, `s07-13` và các trang của chỉ thị; đổi chỗ `s02-01` (định nghĩa) với `s02-02` (tính chất); hình mới `sap-xep-thoi-gian-slide.svg` (`s02-11`), 26 trang có hình; sửa các trường kế hoạch lệch mặt trang (R0-1), §4, §5, §10; điều kiện của luận đề vào ghi chú diễn giả bìa; mục nhỏ cho người dựng deck ở mục 12.23; điểm còn thiếu cho tác giả theo mạch ở mục 14. Trung vị ước 28, 40 trang ≤ 28, mọi trang ≤ trần; 86 trang. |
| 2026-12-22 | v6 | Khớp deck sau lượt biên tập vòng 1 (`deck-triage-v1.md` §2, §4, §7; quyết định 1–7 của điều phối viên): mặt trang các trang sửa chép lại từ deck (trường "Mặt trang (v6, khớp deck)"), mỗi trang thêm trường "Sửa v6" và số đếm `deck_lint` trước và sau; Bài tập 13.6 dời từ `s06-04` về `s03-10`; trang mới `s06-04` "Chọn thuật toán kết nối"; mạch 3: 11 trang; 73 + 14 trang, quá trần một trang (mục 12.24); mục 0, 1, 7, 10, 12 cập nhật; mục 14 giữ nguyên. Đo trên deck: trung vị 30, 39/80 trang trên 30, mọi trang ≤ trần; 87 trang. |
| 2026-12-22 | v6b | Quyết định của điều phối viên: gộp "Bài tập về nhà" vào "Tài liệu tham khảo" (`s06-06`; bảng bài tập, Yu, tài liệu hệ thống và dòng đọc thêm xuống ghi chú diễn giả; 51 ≤ 60); mạch 6: 7 trang; 72 + 14 = 86 trang. Lưu đồ năm hàng được chấp nhận; bỏ lớp `jn-flow`. Mục 0, 1, 7, 10, 11, 12.24 cập nhật. |
| 2026-12-22 | v6c | Bốn sửa của `deck-acc-v3.md` (điều phối viên chấp nhận): `s06-04` thành bảng so sánh `Thuật toán | Đòi hỏi | Chọn khi` theo Bảng 2, không thứ tự ưu tiên (52 ≤ 60); `s04-04` `NẠP-NHÓM(r, j)`; `s05-13` $n_h\ge\lceil b_s/M\rceil$; `s06-06` ghi 13.7–13.9 làm trên lớp. Mục các trang đó và mục 12.24 cập nhật. |
| 2026-12-22 | v7 | Lượt biên tập 2 theo `deck-triage-v2.md` §2, §5: lý do lên mặt trang (công thức hiển thị, chú thích `▷` trong listing, nhãn hình), 52 trang sửa; hình H19–H29 vẽ lại, `alt` theo `<desc>`; D4-6 giữ `NẠP-NHÓM(r, j)` (Thuật toán 13.20); lớp chiều cao hình `jn-h185`…`jn-h430` trong `.lecture-joins`; `s02-03` hình lên `jn-h310` (chữ ≈ 22 px). Trung vị mật độ 30, 39/79 trang trên 30. Các mục "chờ tác giả" ở §14 giữ nguyên. |
| 2026-12-22 | v7b | Bốn sửa của `deck-acc-v4.md`: `s01-08` Lời giải "mỗi con trỏ một lần định vị" (hình có 2 và 6 cùng một khối); `s02-07` ghi chú diễn giả gọi cột "Lấy, ghi"; `s03-10` ghi chú diễn giả thêm "(công thức; số đếm 1 832 ms như hình ở trang khối đệm)", mặt trang giữ dạng bài tập (NT-DSFA-14 bước 10); `s06-04` ngưỡng $n_r$ ghi "bảng mẫu", ô Đòi hỏi của băm thêm "phân hoạch không lệch" (Bảng 2), $M\gtrsim\sqrt{b_sb_b}$ thay "cỡ … trở lên" để qua CELL6; 53 ≤ 60. |
| 2026-12-22 | v8 | Vòng 3, chu kỳ 2 theo `deck-triage-v3.md` §5: 42 trang sửa (F1-…F7-), hình H30–H35 vẽ lại, `alt` theo `<desc>`. Quyết định điều phối viên: F4-4 giữ `NẠP-NHÓM(r, j)` (lần hai); F7-1 tính lại $-14\,870{,}8$ ms từ bảng `s07-13`, kết luận chỉ $M=30$; mạch 6 theo ghi chú (dòng 1524, câu sau Bảng 1), không đưa $\ell^*$; định vị vào ô Chi phí `s06-02`. Lệch: `s06-04` tiêu đề "Tổng kết: …" (CELL6); `s01-08` bỏ bước $\cdot4{,}1$; `s02-06` gộp dòng giữ 14 dòng; `s05-16` chú giải rút; `s07-08` dòng kiểm thành công thức; `s07-09` gộp hai dòng chữ. CSS: `jn-h175`, `jn-code-right`, lề trong `code` của listing. Trung vị 30, 39/79 trang trên 30. Mục chờ tác giả (F1-10, F3-7, F5-20, F6-4, F6-5, F7-8) giữ nguyên. |
| 2026-12-22 | v8b | Sáu sửa của `deck-acc-v5.md`: `s07-13` công thức thành cận dưới $T_h\ge6\,900\cdot0{,}1+4\,600\cdot4=19\,090>4\,662$ ms (Bài tập 13.9 (d)), chú giải "$T_h$: thời gian băm", Kết luận hai vế ($\le7\,008$ so với $14\,500$; theo khối nhanh nhất), tách dòng "Trên đĩa từ, …" (LINE20), bỏ "($t_S=40\,t_T$)" để giữ 40; ghi chú diễn giả "nhiều nhất", hiệu $-14\,428$ ms. `s06-04` "(bảng mẫu, $M=3$)", ghi chú diễn giả: trường hợp chung băm đệ quy vẫn có thể thắng (60 ≤ 60). `s05-16` trả tên PHÂN-HOẠCH-LAI($s$), PHÂN-HOẠCH-LAI($r$), "KẾT-NỐI-BĂM với PHÂN-HOẠCH-LAI" (Thuật toán 13.34). `s06-02` "(đã sắp)". `s07-03` `alt` theo `<desc>`. `s04-01` ghi chú diễn giả chỉ $g=h$. |
| 2026-12-22 | v9 | Vòng 4, cuối chu kỳ 2, theo `deck-triage-v4.md` §2: 11 trang (G1-1, G1-2, G2-1, G3-1, G3-3, G6-1…G6-3, G7-1, G4-2 phần chữ). G4-1 bác lần ba (điều phối viên: giữ `NẠP-NHÓM(r, j)`, hỏi tác giả). G3-2 và nhãn "bất biến vỡ" của G4-2 sửa SVG, chuyển người vẽ hình. Không sửa CSS, không đổi trần hình trừ `s02-11` (`jn-short` → `jn-h230`, lớp có sẵn). Trung vị 30, 39/79. |
| 2026-12-22 | v9b | Ba sửa của `deck-acc-v6.md`: `s06-00` dòng khóa bỏ vế "băm đệ quy" (bốn cụm: "θ khác so bằng hay ℓ nhỏ: theo khối · …"); `s06-04` ô chỉ mục "$n_r\,c_s\le$ một lần quét $s$ (bảng mẫu: $44$ ms)", ngưỡng $n_r\le1$/$\le3$ chuyển vào ghi chú diễn giả, câu đầu ghi chú diễn giả rút (NOTES150), 60 ≤ 60; `s02-11` `alt` theo `<desc>` mới của `sap-xep-thoi-gian-slide.svg` (trang duy nhất dùng hình này). |
| 2026-12-22 | v10 | Vòng 5, chu kỳ 3, theo `deck-triage-v5.md` §1: 14 trang. `s04-04` giữ `NẠP-NHÓM(r, j)` (D4-6 đã rút). `s07-13` "chọn sai khi $M\le201$" tính lại: $\ell_1=\lceil800/(M-2)\rceil\ge5\iff M\le201$, $1\,500\cdot5+800=8\,300>7\,012$, $1\,500\cdot4+800=6\,800<6\,900$; khớp Lời giải 13.9 (dòng 175, 450). Lệch chỉ thị: `s01-10` ô "$s$ vừa $M$" (CELL6), công thức hiển thị bỏ hai tích, đặt dưới bảng, dòng chú thích cuối của mã gộp lên dòng trên (trang tràn chân); `s03-04` "$b_b\nmid25$" vào dòng số đếm, không thêm chú giải (FIG30; nhãn hình là SVG, chuyển người vẽ); `s07-03` chú giải rút "(2) mỗi lô: $2(p-1)$ đọc ghi, $+1$ lượt cuối" (FIG30); `s05-14` $n_h$, $b_b$ vào ô bảng thay dòng `aligned` (tràn chân, tràn 390 px). `s06-03` `alt` nguyên văn điều phối viên. Không sửa CSS, không đổi trần hình. Trung vị 30, 39/79. |\n
| 2026-12-22 | v10b | Theo `deck-acc-v7.md`: `s07-13` trả lại $T_h\ \ge$ và chú giải "$T_h$: thời gian băm" (cách (a); cách (b) vướng INLINEREL), Kết luận bỏ "so với $14\,500$", 39 ≤ 40; `s06-03` ghi chú diễn giả thêm cận dưới băm ở $M=25$ ($\ge150+800=950$ ms $>250$ ms). Trung vị 30, 39/79. |
