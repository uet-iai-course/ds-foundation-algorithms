# Storyboard Bài 05 — Biểu diễn tương đồng: tập shingle và chữ ký MinHash (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 05 (bản 2026-11-13, còn trong lịch sử git). Deck dựng lại toàn bộ, `data-slide-id` mới dạng `lec05-sKK-mm` (NT-DSFA-16 g); deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` (giữ tên tệp; dựng lại toàn bộ nội dung).
- **Nguồn nội dung (P1):** `materials/lec-05/lecture-note.md` (bản công bố 9455921); `materials/lec-05/exercises.md` (8bf00e8, Bài tập 05.7–05.22); gói thực hành `materials/lec-05/code/` (`shingle.py`, `minhash.py`, `quet_hang.py`, `mapreduce_chu_ky.py`, `du_lieu.py`, `bo_dem.py`, `check_practice.py`). Sách: MMDS ấn bản 3, Chương 3 (Leskovec, Rajaraman, Ullman 2020); trang chiếu MMDS Chương 3 và Stanford CS246 03-lsh (so cụm ở `outline.md`, đầu tệp: chọn MMDS mọi cụm). Khi ghi chú khác `outline.md`, dùng ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-6 … NT-DSFA-16 (đặc biệt NT-DSFA-14: trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"; NT-DSFA-16: trần 72 + 14, trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết), VP-DSFA-1, -3, -4, -6, -8, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-05/outline.md` §1, §2.3, §3, §4.3, §5, §6, §11.4, §13. Chỗ storyboard lệch dàn ý ghi ở mục 12.
- **Trạng thái:** chốt sau 3 vòng rà storyboard (2026-12-23); đề xuất còn lại cho tác giả ở mục 17, 19, 21.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại: gói mã chạy `check_practice.py` ("Mọi phép kiểm của Bài 05 đều đạt.") cùng phép tính bổ sung ở mục 9.

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14** (hai bài toán): 1 Mở đầu (khung NT11 và bước 1–3 của hai bài toán, ghi chú §1); 2 Biểu diễn bằng tập: thuật toán tạo tập shingle; 3 Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle; 4 Ước lượng Jaccard: chữ ký MinHash; 5 Hàm băm thay hoán vị và chia nhóm hàng; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú (NT2, NT10); tên mạch 1 trên trang "Nội dung" là "Mở đầu: hai bài toán về tài liệu gần trùng". Sáu mạch giảng (NT10: 5–7) cộng recitation (NT-DSFA-10).
2. **Số trang: 72 + 13** (≤ 72 + 14 của NT-DSFA-16 a). Mạch 1: 11; mạch 2: 11; mạch 3: 11; mạch 4: 14; mạch 5: 16; mạch 6: 9; recitation 13 (vòng 1: lời giải Bài tập 05.17 tách thành ba trang, `s07-10` listing, `s07-12` tính đúng và cận, `s07-11` chạy tay có hình). Trang "Bài tập về nhà" thuộc mạch Tổng kết (`s06-07`, NT-DSFA-10), trước trang "Tài liệu tham khảo" (`s06-08`). Dàn ý §4.3 dự kiến 9, 11, 8, 16, 16, 6 (66) và 13 trang recitation; chỗ lệch và lý do ở mục 12.2. Vòng 2 giữ số trang mỗi mạch: mạch 3 gộp hai trang ý tưởng và thêm trang cài đặt `s03-06`; mạch 5 gộp trang cài đặt vào listing `s05-04` và thêm trang cải tiến `s05-13` (chia nhóm theo giá trị băm); mạch 7 đổi chỗ `s07-11` (chạy tay) và `s07-12` (tính đúng).
3. **Bài toán, thuật toán chính, cải tiến (NT-DSFA-16 d):**
   - bài toán 1, biểu diễn tài liệu bằng tập (Định nghĩa 05.1): tính chất Mệnh đề 05.4; thuật toán chính TẠO-TẬP-SHINGLE (Thuật toán 05.5), vòng đầy đủ; cải tiến TẠO-TẬP-MÃ với thủ tục con CHUẨN-HÓA-KHOẢNG-TRẮNG (Thuật toán 05.8), vòng gần đầy đủ (vòng 2): ý tưởng, listing, chạy tay, cài đặt, Mệnh đề 05.9 thay trang tính đúng, chi phí;
   - bài toán 2, ước lượng Jaccard bằng chữ ký (Định nghĩa 05.2): tính chất ba loại hàng, $\mathrm{SIM}=x/(x+y)$; thuật toán chính CHỮ-KÝ-HOÁN-VỊ với MINHASH, ƯỚC-LƯỢNG-JACCARD (Thuật toán 05.14), vòng đầy đủ, tính đúng là Định lý 05.16; cải tiến 1 TÍNH-CHỮ-KÝ với CẬP-NHẬT-HÀNG (Thuật toán 05.23), vòng gần đầy đủ (Bài 06, 08–12 dẫn tính đúng của nó); cải tiến 2 TÍNH-CHỮ-KÝ-THEO-NHÓM với ƯỚC-LƯỢNG-BỎ-VÔ-CỰC (Thuật toán 05.29), vòng rút gọn có tính đúng và chi phí;
   - kết quả phụ: điều kiện $\gcd(\alpha,R)=1$ (Mệnh đề 05.27, Nhận xét 05.28) đặt trong vòng của TÍNH-CHỮ-KÝ.
4. **Listing (NT-DSFA-14 bước 6):** năm trang listing phần giảng (`s02-05`, `s03-04`, `s04-05`, `s05-04`, `s05-10`) và một trang listing recitation (`s07-10`, MAP và REDUCE của lời giải Bài tập 05.17), mỗi thủ tục của ghi chú một listing, tên viết hoa trùng khối thuật toán của ghi chú và trùng tên hàm Python của gói (mục 4). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ; chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên.
5. **Ví dụ chạy tay (▶):** sáu trang, mỗi trang đứng ngay sau listing của nó: `s02-06` (Ví dụ 05.4, hình chồng lớp), `s03-05` (Ví dụ 05.6, hình chồng lớp), `s04-06` và `s04-07` (Ví dụ 05.11, hai trang cùng tiêu đề; `s04-06` hình chồng lớp H29 từ vòng 3, `s04-07` bảng), `s05-05` (Ví dụ 05.15, bảng vết), `s05-11` (Ví dụ 05.17, bảng theo nhóm); recitation có hai trang lời giải là vết chạy tay, `s07-06` (Bài tập 05.14(a), bảng vết) và `s07-11` (Bài tập 05.17, hình chồng lớp). Dữ liệu chỉ lấy từ ghi chú và `exercises.md`: chuỗi `abcdabd`, chuỗi `ab␣␣↵ab`, bốn tập đặc trưng với hai hoán vị và hai hàm băm, tám hàng hai nhóm. Các trang này mang `data-handrun=true`; ngoài chúng, fragment chỉ ở mạch 1 (`s01-05`, `s01-07`, `s01-10`) và mạch 6 (`s06-02`, `s06-05`) theo NT-DSFA-16 c.
6. **Cài đặt (bước 7):** ba trang "điểm cần lưu ý": `s02-07`, `s04-08` cho thuật toán chính của hai bài toán (ghi chú §2.3, §4.2 và mã gói) và `s03-06` cho TẠO-TẬP-MÃ (vòng 2: chuẩn hóa trước khi cắt, H27; $g$ cố định như CRC32; §3.2 và câu tự kiểm tra 2 của §3.3); điểm cài đặt của TÍNH-CHỮ-KÝ (§5.1–§5.2) gộp vào trang listing `s05-04` (dòng "Lưu ý:" về khởi tạo 0 và ghi chú diễn giả, vòng 2); không mã Python trên mặt trang (NT-DSFA-16 e). Điểm cài đặt của TÍNH-CHỮ-KÝ-THEO-NHÓM (`i = r // m`) ở ghi chú diễn giả của trang listing.
7. **Ứng dụng (bước 3):** hai bảng, mỗi bài toán một bảng ngay sau ví dụ của nó (`s01-08`, `s01-11`), mỗi hàng một hệ thống mà ghi chú dẫn: MOSS, Elasticsearch `shingle`, Lee và cộng sự 2022, Broder 1997 (bài toán 1); datasketch `MinHash`, Spark `MinHashLSH`, Elasticsearch `min_hash`, Lee và cộng sự 2022 (bài toán 2). Nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo". Không số liệu hiệu năng; con số "30 triệu trang", "50%" của Broder chỉ ở ghi chú diễn giả (ghi chú §1.1 dẫn có nguồn).
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-07` (lời giải ở fragment); mạch 2 `s02-06` ▶ (lượt nào không chèn, danh sách có mấy phần tử); mạch 3 `s03-05` ▶ (Jaccard sau chuẩn hóa); mạch 4 `s04-07` ▶ (ba phương án của $\widehat s$); mạch 5 `s05-05` ▶ (hàng d đổi ô nào); mạch 6 `s06-02` (mỗi cải tiến sửa giới hạn nào, lời giải ở fragment), `s06-05` (bài tập tổng hợp, lời giải ở fragment) và `s06-06` (tự kiểm tra, lời giải ở ghi chú diễn giả); recitation mỗi bài một "Câu hỏi (Bài tập 05.k):".
9. **Bài tập cuối mạch (bước 10):** 05.1 (`s02-10`), 05.2 (`s03-10`), 05.3 (`s04-13`), 05.5 (`s05-15`), mỗi bài có "Lời giải:" trên mặt trang; 05.4, 05.6 ở trang "Bài tập về nhà" của Tổng kết (`s06-07`, bảng đủ 05.1–05.22, bài trên lớp ghi "(trên lớp)"); bài tổng hợp của Tổng kết 05.16 (`s06-05`); recitation 05.7, 05.12, 05.14, 05.17 (dàn ý §11.4, `exercises.md` dòng 5).
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ nguyên: **shingle**, **MinHash**, **Jaccard** (lý do ở `outline.md` §5), tên hệ thống, lớp và tham số (`MinHash`, `MinHashLSH`, `min_hash`, `num_perm`).
11. **Hình:** 28 trang có hình, mỗi trang một hình mới `*-slide.svg` trong `2627-1/img/lec-05/` (H1, H3–H14, H16–H30; H2 bỏ ở vòng 1, H15 bỏ theo cổng T6; H26–H28 thêm ở vòng 2, H29–H30 ở vòng 3; đặc tả ở mục 5): 24 hình phần giảng, 4 hình recitation (H20–H22, H28); tám hình chồng lớp (H1, H3, H5, H8, H18, H19, H22, H29) với 32 tệp lớp; chưa vẽ ở bước này. Mỗi mạch nội dung có ít nhất hai hình (NT29). Hình của ghi chú giữ nguyên cho ghi chú (NT25); bản `-slide.svg` vẽ lại cùng dữ liệu, mỗi nhãn ≤ 5 âm tiết (đếm token như `deck_lint.py`, từng nhãn liệt kê ở mục 5), nên nhãn hình không cộng vào số đếm NT17.
12. **Mật độ (bộ đếm mô phỏng quy tắc `deck_lint.py`, mục 10):** đo ở mục 10; mọi trang ≤ trần của công cụ (50 cho "Tính đúng:", "Ý tưởng chứng minh:" không hình), trung vị phần giảng ≤ 30 và cả deck ≤ 30.
13. **Màu (NT32):** bốn đại lượng giữ màu cố định cả deck: `\tA` hàng loại X, $x$, phần giao; `\tB` hàng loại Y, $y$; `\tC` độ dài shingle $k$; `\tD` độ dài chữ ký $n$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình, bảng, dòng thay số).
14. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí và điều kiện dừng; `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trang "Nội dung": "Mở đầu: hai bài toán về tài liệu gần trùng") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; bài toán 1, ví dụ ba cách chọn phần tử, ứng dụng; bài toán 2, ví dụ kho một triệu tài liệu, ứng dụng | Bài 01 (Jaccard, Định nghĩa 01.9; xét mọi cặp, Thuật toán 01.11; Bổ đề 01.14); Bài 02 (nhóm theo khóa, gộp min) | hai bài toán có đầu vào, đầu ra, giới hạn; $3/7$ với đoạn hai ký tự; tới $5\cdot10^{16}$ so với $1{,}28\cdot10^{14}$ phép so | đặt câu hỏi: tập nào, dãy ngắn nào | mở đầu, Mục tiêu, Tiên quyết, Ký hiệu, §1.1–§1.2; `topic-01` … `-03` | — (bìa `s01-01`) | 11 | 16 | cách chọn phần tử nào đạt cả hai chiều của đầu ra (`s01-07`) / fragment của `s01-07` |
| 2 | Biểu diễn bằng tập: thuật toán tạo tập shingle | thuật toán | cửa sổ, $S_k(D)$; tính chất (Mệnh đề 05.4) và ý tưởng chứng minh; listing, chạy tay, cài đặt; tính đúng (Mệnh đề 05.6); chi phí; Bài tập 05.1 | $3/7$; Định nghĩa 05.1 | $S_k(D)$, $\lvert S_k(D)\rvert\le w$; một lần thay giữ $\mathrm{SIM}\ge(\lvert A\rvert-k)/(\lvert A\rvert+k)$; $O(1+wk)$ kỳ vọng; $449\,928$ byte | trả lời "biến tài liệu thành tập nào" | §2.1–§2.4; `topic-04` … `-08` | `s02-00` | 11 | 20 | lượt nào không chèn; $S$ là danh sách thì có mấy phần tử (`s02-06` ▶) / fragment 7 |
| 3 | Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle | thuật toán (cải tiến) | khoảng trắng tách hai bản (Jaccard $1/3$); chọn $k$ (Nhận xét 05.7); ba quyết định và quy trình; listing, chạy tay, cài đặt; trùng mã (Ví dụ 05.7, Mệnh đề 05.9); chi phí $4w$ byte; Bài tập 05.2 | $449\,928$ byte, gấp chín tài liệu; dấu cách là ký tự | tập mã 4 byte, Jaccard giữ khi $g$ đơn ánh; $199\,968$ byte; vẫn $10^5$ phép so mỗi cặp | trả lời "tập nhỏ và bền với cách ngắt dòng" | §3.1–§3.3; `topic-09` … `-12` | `s03-00` | 11 | 16 | sau chuẩn hóa, Jaccard của hai bản (`s03-05` ▶) / "Lời giải:" sau năm lớp H8 |
| 4 | Ước lượng Jaccard: chữ ký MinHash | thuật toán | ma trận đặc trưng; ba loại hàng, $x/(x+y)$; ý tưởng phần tử đứng đầu; Định nghĩa 05.12, 05.13; listing, chạy tay hai trang, cài đặt; Định lý 05.16 và ý tưởng chứng minh; kỳ vọng, phương sai, $1/(2\sqrt n)$; chi phí, giới hạn hoán vị; Bài tập 05.3 | $5\cdot10^{16}$ phép so trên tập mã | $\Pr[h_\pi(S)=h_\pi(T)]=\mathrm{SIM}$; $\widehat s$ không chệch, độ lệch chuẩn $\le1/(2\sqrt n)$; một hoán vị của $2^{32}$ hàng tốn $1{,}7\cdot10^{10}$ byte | trả lời "dãy ngắn nào ước lượng Jaccard" | §4.1–§4.4; `topic-13` … `-17` | `s04-00` | 14 | 28 | $\widehat s(S_1,S_4)$ với hai hoán vị: $2/3$, $1/2$ hay $1$ (`s04-07` ▶) / fragment 2 |
| 5 | Hàm băm thay hoán vị và chia nhóm hàng | thuật toán (cải tiến) | hàm băm cảm sinh hoán vị; Định nghĩa 05.22; quét hàng; listing kèm điểm cài đặt, chạy tay (bảng lưới); tính đúng (Mệnh đề 05.24, Hệ quả 05.25); chi phí (Mệnh đề 05.26); điều kiện $\gcd$; chia nhóm: ý tưởng, listing, chạy tay, tính đúng, chia theo giá trị băm; so sánh ba cách; Bài tập 05.5 | hoán vị $1{,}7\cdot10^{10}$ byte, đọc không theo hàng | $\mathrm{SIG}$ trong một lượt với $nC+nR'+nL$ thao tác ($R'$: số hàng có ô 1); chia nhóm $nC+R'+L$; chia theo mã hàng thì chệch, chia theo giá trị băm thì không chệch (`s05-12`, `s05-13`) | trả lời "tính chữ ký cho kho trong một lượt" | §5.1–§5.4; `topic-18` … `-22` | `s05-00` | 16 | 30 | hàng d ($r=3$), $v=(4,0)$, đổi ô nào của $\mathrm{SIG}$ (`s05-05` ▶) / "Lời giải:" sau năm hàng lưới |
| 6 | Tổng kết | tổng kết | vấn đề trung tâm có hình và số; bản đồ H18 và một bảng tổng kết; bất biến và chi phí; bài tập tổng hợp 05.16 có lời giải hiện dần; câu hỏi tự kiểm tra; bài tập về nhà; tài liệu tham khảo | đầu ra mạch 2–5 | chuỗi tài liệu → tập mã → chữ ký; giả thiết không được bỏ | trả lời | Tóm tắt chương, Tình huống 05.1, 05.2; `topic-24`, `-25` | `s06-00` | 9 | 10 | mỗi cải tiến sửa giới hạn nào (`s06-02`) và bài tập tổng hợp (`s06-05`) / fragment của hai trang |
| 7 | Bài tập trên lớp | thực hành | Bài tập 05.7, 05.12, 05.14, 05.17 | mạch 1–5 | lời giải khớp `exercises.md` | luyện | `exercises.md` | `s07-00` | 13 | 60 | mỗi bài một "Câu hỏi (Bài tập 05.k):" / trang lời giải kế tiếp |

Phần giảng 11 + 11 + 11 + 14 + 16 + 9 = 72 trang; 16 + 20 + 16 + 28 + 30 + 10 = 120 phút. Recitation 13 trang, 60 phút (trang tiêu đề 2; 05.7: 6; 05.12: 12; 05.14: 22; 05.17: 18).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Đoạn hai ký tự liên tiếp cho `abcdabd`, `abcxabd` Jaccard $3/7$, giữa $4/5$ của tập ký tự và $0$ của cả chuỗi (Ví dụ 05.1). Mạch 2 hỏi: một lần sửa phá bao nhiêu đoạn với mọi $k$, và lập tập tốn bao nhiêu thao tác (câu cuối §1).
- **2 → 3.** Tập 9-shingle của tài liệu $50\,000$ ký tự có tới $49\,992$ chuỗi, $449\,928$ byte, gấp chín tài liệu; TẠO-TẬP-SHINGLE coi dấu cách, tab, xuống dòng là ký tự (câu cuối §2).
- **3 → 4.** Tập mã còn $199\,968$ byte, nhưng so hai tập mã bằng thủ tục trộn vẫn tới $10^5$ phép so; kho một triệu tài liệu cần $5\cdot10^{16}$ phép so (câu cuối §3).
- **4 → 5.** Một hoán vị tường minh của $2^{32}$ hàng tốn $1{,}7\cdot10^{10}$ byte; $n=256$ hoán vị tốn $4{,}4\cdot10^{12}$ byte; CHỮ-KÝ-HOÁN-VỊ đọc theo thứ tự hoán vị, không theo hàng lưu trữ (câu cuối §4).
- **5 → 6.** Chữ ký theo nhóm lập chữ ký cả kho bằng khoảng $5{,}4\cdot10^{10}$ thao tác, nhưng so mọi cặp chữ ký vẫn $499\,999\,500\,000$ cặp, $1{,}28\cdot10^{14}$ phép so (câu cuối §5).
- **6 → 7.** Recitation luyện Jaccard trên ba tập, đếm 120 hoán vị, quét hàng với hàm không song ánh, và chia khối hàng bằng MapReduce.

Câu hỏi trọng tâm của mạch (NT13) và trang trả lời trên mặt trang (theo NT-DSFA-14 bước 10, trang cuối mạch là bài tập, nên câu trả lời nằm ở trang ngay trước):

- **Mạch 2.** Biến tài liệu thành tập nào để một lần sửa chỉ làm Jaccard giảm ít? Trả lời ở `s02-03` (cận $(\lvert A\rvert-k)/(\lvert A\rvert+k)$) và `s02-09` (chi phí và cái giá $449\,928$ byte).
- **Mạch 3.** Làm tập nhỏ hơn và không phụ thuộc cách ngắt dòng thế nào? Trả lời ở `s03-08` (mã đơn ánh giữ Jaccard, trùng mã kỳ vọng khoảng 1) và `s03-09` ($199\,968$ byte).
- **Mạch 4.** Dãy $n$ số nào có tỷ lệ tọa độ trùng ước lượng được Jaccard? Trả lời ở `s04-09` (xác suất trùng bằng Jaccard) và `s04-11` (sai số $\le1/(2\sqrt n)$).
- **Mạch 5.** Tính chữ ký trong một lượt đọc theo hàng thế nào? Trả lời ở `s05-06` (bất biến), `s05-07` (chi phí) và `s05-14` (so sánh ba cách).
- **Mạch 1.** Cách chọn phần tử nào đạt cả hai chiều của đầu ra trong Định nghĩa 05.1? Trả lời ở fragment "Lời giải:" của `s01-07`, có cột "khác hẳn" (`ab`, `ba`) cho chiều thứ hai.
- **Mạch 6.** Mỗi cải tiến sửa giới hạn nào của bước trước? Trả lời ở fragment của `s06-02` (bản đồ H18, mũi tên "giới hạn").

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="05">`, lớp gốc `course-deck lecture-05`; không `<style>`. `data-slide-id` dạng `lec05-sKK-mm`; trang tiêu đề mạch `lec05-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 05".
- **Fragment (trang ▶, `data-handrun=true`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của ghi chú (*khởi tạo*, *cắt cửa sổ*, *tra và chèn*, *trả tập*, *chuẩn hóa*, *băm*, *duyệt theo thứ tự*, *phần tử đầu*, *ghi chữ ký*, *đếm trùng*, *khởi tạo $+\infty$*, *băm hàng*, *giữ giá trị nhỏ hơn*, *trả chữ ký*, *chọn nhóm*, *bỏ tọa độ rỗng*);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình chồng lớp dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 2–5 đứng sẵn trên mặt trang ▶, bước trả lời hiện ở fragment kế và dòng "**Lời giải:**" là fragment cuối (NT33).
- **Chú thích bước dài trong listing:** khi câu lệnh cộng chú thích `▷ …` vượt 34 ký tự (cột của `div.ex-grid2`, `pre.ex-code` 24 px; trần 34 từ vòng 3, vì deck Bài 08 cắt chữ ở dòng 38 ký tự), chú thích đứng trên dòng riêng ngay trước câu lệnh, cùng mức thụt lề; không căn lề bằng khoảng trắng trước `▷` (kiểm bằng `chk-sb-listing-05.py`).
- **Fragment ngoài trang ▶ (NT-DSFA-16 c):** mạch mở đầu `s01-05` (bốn lớp H1), `s01-07` (bốn lớp H3 và lời giải câu hỏi của mạch 1), `s01-10` (hai lớp H19); mạch Tổng kết `s06-02` (ba lớp H18 và lời giải), `s06-05` (lời giải bài tập tổng hợp). Trang lời giải recitation là vết chạy tay (`s07-06`, `s07-11`) mang ▶ và `data-handrun=true`. Không trang nào khác dùng fragment.
- **Số đếm (NT17), theo `deck_lint.py`:** token có chữ hay số tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết (mọi nhãn của mục 5 ≤ 5 âm tiết, nên không cộng); trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần của công cụ: 40 (trang chữ), 30 (trang có hình), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tổng kết…", "So sánh…", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng: …" và "Ý tưởng chứng minh: …" không hình được trần 50 theo NT-DSFA-16 c; `deck_lint.py` chỉ biết trần 40, nên trang nào vượt 40 có ngoại lệ `SYLL40` ở mục 11. Trang "Chi phí: …" trần 40. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số đo của bộ đếm mô phỏng (mục 10) trên chữ trong ngoặc kép của trường "Mặt trang" cộng chữ của bảng; người viết deck đo lại bằng `deck_lint.py`.
- **Quy ước ghi mặt trang trong tệp này:** chữ trên mặt trang đặt trong ngoặc kép thẳng `"…"`; ngoặc kép bên trong chữ sinh viên đọc viết `“…”`; bảng ghi `bảng \`Cột 1 | Cột 2\`: ô | ô; ô | ô` (mỗi hàng ngăn bằng `;`) hay dòng con `    - ô | ô`. Mô tả không thuộc mặt trang không đặt trong ngoặc kép thẳng.
- **Ký tự trắng:** chuỗi có khoảng trắng viết `␣` cho dấu cách và `↵` cho xuống dòng, như ghi chú §3 (phông máy, `<code>`).
- **Chỉ số ngoài KaTeX:** trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`f₁`, `fₙ`, `πᵢ`, `vᵢ`); chỉ số chạy hay chữ hoa làm chỉ số trong ngoặc vuông (`S[c]`, `σ[c][i]`, `SIG[i][c]`).
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (bảng ở mục 4).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 05, §k (…); …</p>`. Mục 6 ghi tóm tắt ghi chú diễn giả; người viết deck viết đủ câu theo tóm tắt, không chép nguyên văn câu của ghi chú từ 8 từ (NOTECOPY) và không lặp câu của mặt trang (DUPNOTE). Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang. Không "Hướng dẫn chấm", không tiêu chí chấm (NT-DSFA-12), không thời lượng (NT27), không câu quy trình hay chỉ dẫn cho người giảng; ghi chú của trang tiêu đề mạch là câu thường, không nhãn "Kế thừa:", "Nhiệm vụ:" (NT12).
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Giới hạn:` (không; dùng `Mô hình:` hay dòng thường), `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bảo đảm:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Bổ đề.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Ý tưởng chứng minh.`, `Kỹ thuật.`, `Điều kiện dừng:`; giới hạn tài nguyên của bài toán viết dưới dòng "**Mô hình:**" (nhãn của P3). Bước của chứng minh hay tính đúng là danh sách đánh số, tên bước in nghiêng (không in đậm), như nhãn bước của ghi chú (NT6, GC29); không nhãn "Ý tưởng": bước ý tưởng là câu thường hay tiêu đề dạng câu ≤ 16 âm tiết; dấu thập phân phẩy (`1{,}28` trong KaTeX, "1,28" trong chữ); không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); ví dụ gọi bằng tên đối tượng (VP-DSFA-6): "hai chuỗi bảy ký tự", "bốn tập đặc trưng", "kho một triệu tài liệu", "tám hàng".
- **Bốn dữ liệu xuyên suốt** (ghi chú, tính lại ở mục 9):
  - hai chuỗi bảy ký tự `abcdabd`, `abcxabd` (Ví dụ 05.1, 05.3, 05.4; MMDS Ví dụ 3.3);
  - hai bản `ab␣ab`, `ab␣␣↵ab` của một tài liệu (đầu §3, Ví dụ 05.6);
  - bốn tập đặc trưng $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$ với mã hàng $0..4$, hai hoán vị $\pi_1=(\mathrm e,\mathrm a,\mathrm b,\mathrm c,\mathrm d)$, $\pi_2=(\mathrm d,\mathrm a,\mathrm c,\mathrm e,\mathrm b)$ và hai hàm băm $f_1(r)=(r+1)\bmod5$, $f_2(r)=(3r+1)\bmod5$ (Ví dụ 05.8–05.16; MMDS Hình 3.2–3.4);
  - tám hàng hai nhóm, $S_1=\{4,5,6\}$, $S_2=\{3,4,5\}$, $S_3=\{2,3,4\}$, $f(r)=(3r+1)\bmod8$ (Ví dụ 05.17; MMDS Ví dụ 3.9);
  - quy mô: kho một triệu tài liệu, $50\,000$ ký tự mỗi tài liệu, $k=9$, $n=256$ (Ví dụ 05.2, Tình huống 05.1).

## 3. Thuật ngữ, ký hiệu và màu

Ký hiệu theo bảng ký hiệu của ghi chú (mục "Ký hiệu"): $\ell$ là số ký tự của tài liệu, $n$ là độ dài chữ ký, $f_i$ là hàm băm hàng, $h_\pi$ là MinHash (MMDS viết $n$ cho độ dài tài liệu và $h_i$ cho hàm băm hàng; dòng "Ký hiệu:" của `s01-02` nêu quy ước này). Mã hàng và vị trí ký tự đếm từ 0; chỉ số cột, tọa độ chữ ký, hạng đếm từ 1.

| Tiếng Việt | Tiếng Anh (lần đầu trên mặt trang) | Trang đầu tiên | Ký hiệu | Màu |
|---|---|---|---|---|
| tài liệu gần trùng | near-duplicate | `s01-05` | — | — |
| độ tương đồng Jaccard | Jaccard similarity | `s01-02` (Nhắc lại) | $\mathrm{SIM}(S,T)$, $s$ | — |
| cửa sổ | window | `s02-01` | $D[j{:}j+k]$, $w$ | — |
| tập $k$-shingle | $k$-shingle | `s02-01` | $S_k(D)$, $k$ | $k$: `\tC` |
| chuẩn hóa khoảng trắng | whitespace normalization | `s03-03` | $D^*$, $w^*$ | — |
| hàm băm shingle, mã | hash function | `s03-03` | $g$, $B=2^{32}$ | — |
| trùng mã | collision | `s03-07` | — | — |
| ma trận đặc trưng | characteristic matrix | `s04-01` | $M$, $R$, $C$, $L$, $K(r)$ | — |
| hàng loại X, Y, Z | — | `s04-02` | $x$, $y$ | $x$: `\tA`; $y$: `\tB` |
| hoán vị, hạng | permutation, rank | `s04-04` | $\pi$, $\operatorname{rank}_\pi$ | — |
| MinHash | minhash | `s04-03` | $h_\pi(S)$ | — |
| chữ ký | signature | `s01-09` | $\sigma(S)$, $n$ | $n$: `\tD` |
| ma trận chữ ký | signature matrix | `s04-04` | $\sigma$ theo cột; $\mathrm{SIG}$ ở mạch 5 | — |
| ước lượng không chệch | unbiased estimator | `s04-11` | $\widehat s$ | — |
| hàm băm hàng | row hash function | `s05-01` | $f_i$ | — |
| giá trị canh | sentinel | `s05-02` | $+\infty$ | — |
| song ánh | bijection | `s05-08` | $\gcd(\alpha,R)=1$ | — |
| chia nhóm hàng | — | `s05-09` | $m$ | — |

## 4. Listing, công thức trung tâm, kết quả chính

### 4.1 Listing

| Trang | Thủ tục (tên trên listing và trong ghi chú) | Khối ghi chú | Hàm Python của gói | Số dòng | Bố cục |
|---|---|---|---|---|---|
| `s02-05` | TẠO-TẬP-SHINGLE | Thuật toán 05.5 | `shingle.tao_tap_shingle` | 6 | một cột |
| `s03-04` | CHUẨN-HÓA-KHOẢNG-TRẮNG; TẠO-TẬP-MÃ | Thuật toán 05.8 | `shingle.chuan_hoa_khoang_trang`, `shingle.tao_tap_ma` | 5; 11 | hai cột |
| `s04-05` | MINHASH; CHỮ-KÝ-HOÁN-VỊ; ƯỚC-LƯỢNG-JACCARD | Thuật toán 05.14 | `minhash.minhash`, `minhash.chu_ky_hoan_vi`, `minhash.uoc_luong_jaccard` | 5; 5; 4 | hai cột (vòng 3: MINHASH và CHỮ-KÝ-HOÁN-VỊ cột trái theo luồng gọi, 11 dòng; ƯỚC-LƯỢNG-JACCARD cột phải) |
| `s05-04` | CẬP-NHẬT-HÀNG; TÍNH-CHỮ-KÝ | Thuật toán 05.23 | `quet_hang.cap_nhat_hang`, `quet_hang.tinh_chu_ky` | 5; 8 | hai cột |
| `s05-10` | TÍNH-CHỮ-KÝ-THEO-NHÓM; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC | Thuật toán 05.29 | `quet_hang.tinh_chu_ky_theo_nhom`, `quet_hang.uoc_luong_bo_vo_cuc` | 8; 4 | một cột, 13 dòng (cổng T7) |
| `s07-10` | MAP; REDUCE | lời giải Bài tập 05.17 | — | 5; 2 | một cột, 8 dòng |

Người viết deck chép listing từ khối thuật toán của ghi chú, giữ tên thủ tục, tên biến và chú thích bước `▷ …`; số dòng ở bảng là số dòng của listing trong mục 6 (dòng tiêu đề thủ tục và dòng chú thích riêng tính); mọi listing ≤ 14 dòng mỗi cột; listing hai cột ghi thành hai khối "Cột trái:", "Cột phải:", mỗi dòng ≤ 34 ký tự (`chk-sb-listing-05.py` với trần 34, vòng 3); listing một cột (`s02-05`, `s05-10`) dài tới 60 ký tự, vừa bề rộng khung.

### 4.2 Công thức trung tâm (NT31)

| Công thức | Trang | Chú giải (`\underbrace` hay dòng "$X$: …") | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\mathrm{SIM}(A,A')\ge\dfrac{\lvert A\rvert-\tC{k}}{\lvert A\rvert+\tC{k}}$ | `s02-03` | (1) giao mất tối đa $k$ phần tử; (2) hợp thêm tối đa $k$ phần tử | $\lvert A\rvert=49\,992$, $k=9$: $49\,983/50\,001\approx0{,}9996$ | $k$ nhỏ giữ Jaccard gần 1 sau một lần sửa |
| $\mathbb E[N]\le\binom{u}{2}\cdot\dfrac1B$, $u=\lvert S\cup T\rvert$, $N$ là số cặp trùng mã | `s03-08` | $N$: tổng chỉ báo trùng của từng cặp (ý tưởng chứng minh, vòng 2); (1) số cặp; (2) xác suất trùng | $u\le2\cdot49\,992$, $B=2^{32}$: $99\,984\cdot99\,983/2^{33}\approx1{,}16$ | khoảng một lần trùng; Jaccard đổi cỡ $10^{-5}$ ở ghi chú diễn giả |
| $\mathrm{SIM}(S,T)=\dfrac{\tA{x}}{\tA{x}+\tB{y}}$ | `s04-02` | $x=\lvert S\cap T\rvert$: hàng X; $y$: hàng Y | $S_1,S_4$: $2/(2+1)=2/3$ | hàng bốc đều từ hợp rơi vào X với xác suất $x/(x+y)$ |
| $\Pr[h_\pi(S)=h_\pi(T)]=\mathrm{SIM}(S,T)$ | `s04-09` | (1) biến cố trùng MinHash; (2) Jaccard | $80/120=2/3$ | phần tử nào của hợp cũng đứng đầu như nhau (vòng 2) |
| $\operatorname{Var}\widehat s=\dfrac{s(1-s)}{\tD{n}}\le\dfrac1{4\tD{n}}$ | `s04-11` | (1) một tọa độ, lớn nhất $1/4$; (2) số hoán vị độc lập; thêm $\sqrt{\operatorname{Var}}\le1/(2\sqrt n)$ | $s=2/3$, $n=256$: $1/1\,152$, độ lệch chuẩn $\approx0{,}029$, dưới $1/32$ | gấp bốn $n$ để giảm nửa sai số |
| $\mathrm{SIG}(i,c)=\min\{f_i(r):M(r,c)=1\}$ | `s05-02` | (1) giá trị băm của hàng; (2) chỉ các hàng có ô 1 | cột $S_1$, $f_1$: $\min(1,4)=1$ | quét hàng nào cũng được, giữ số nhỏ nhất |
| $nC+nR'+nL$ và $nC+R'+L$ | `s05-07`, `s05-14` | (1) khởi tạo; (2) băm hàng; (3) so ô 1 | $nC+nR'+nL=8+10+18=36$ ở bốn tập; ma trận đầy đủ thêm $RC=20$ phép đọc, $56$ (Ví dụ 05.16) | "Trực quan." ở `s05-14`: theo nhóm, mỗi ô 1 cập nhật một tọa độ thay vì $n$ |

### 4.3 Kết quả chính

| Kết quả | Trang | Giả thiết không được bỏ |
|---|---|---|
| Mệnh đề 05.4 (số phần tử, hai hiệu, cận Jaccard; (c) phản ví dụ `abab`, `baba`) | `s02-01`, `s02-03`, `s02-04` | một lần thay một ký tự; $\ell\ge k$ |
| Mệnh đề 05.6 (tính đúng, chi phí TẠO-TẬP-SHINGLE) | `s02-08`, `s02-09` | tập là bảng băm; kỳ vọng theo hàm băm |
| Mệnh đề 05.9 (mã đơn ánh giữ Jaccard; số cặp trùng kỳ vọng) | `s03-07`, `s03-08` | (a) $g$ đơn ánh trên $S\cup T$; (b) $g$ ngẫu nhiên, hai shingle khác nhau trùng mã với xác suất $\le1/B$, viết thành vế "Nếu" trên mặt trang (cổng N4) |
| Định lý 05.16 (xác suất trùng bằng Jaccard) | `s04-09`, `s04-10` | $\pi$ đều trên $R!$ hoán vị; $S\cup T\ne\varnothing$ |
| Mệnh đề 05.17, 05.18, Hệ quả 05.19 | `s04-11` | 05.18: $n$ hoán vị độc lập |
| Mệnh đề 05.24, Hệ quả 05.25 (bất biến quét hàng) | `s05-06` | khởi tạo $+\infty$ |
| Mệnh đề 05.27 (song ánh affine) | `s05-08` | $\gcd(\alpha,R)=1$ |
| Mệnh đề 05.30, 05.31 (chữ ký theo nhóm) | `s05-12`, `s05-13` | 05.30(b): $f$ đơn ánh, thứ tự trong nhóm đều; 05.31: nhóm theo giá trị băm, $f$ đều trong mọi song ánh |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới là SVG `*-slide.svg` trong `2627-1/img/lec-05/`, `role="img"`, `<title>` và `alt`, nhãn ≤ 5 âm tiết đặt trên phần tử, chữ ≥ 18 px ở kích thước hiển thị; bộ sinh ở `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-05/`. Phần tô dùng viền đậm và nhãn chữ, không chỉ màu; màu đại lượng theo mục 3. Hình của ghi chú giữ nguyên (NT25); bản `-slide.svg` vẽ lại cùng dữ liệu. Hình chồng lớp dùng `figure.handrun-stack`: các lớp `-run-k.svg` cùng `viewBox` với lớp 0, nền trong suốt, mỗi lớp chỉ thêm phần mới của một bước.

| Mã | Tệp | Trang | Loại NT30 | Nội dung và nhãn | Phần tô | Khẳng định (trên hình hay trên trang) |
|---|---|---|---|---|---|---|
| H1 | `van-de-trung-tam-slide.svg` + `-run-1..4.svg` | `s01-05` | cấu trúc, chồng lớp | chỉ bài toán, không lời giải (NT11): lớp 0 kho "$10^6$ tài liệu", "$50\,000$ ký tự"; lớp 1 "mọi cặp", "$5\cdot10^{11}$ cặp"; lớp 2 "tới $10^5$ phép so", "tập ~$50\,000$ mã", "trộn: $\lvert S\rvert+\lvert T\rvert$"; lớp 3 "tới $5\cdot10^{16}$ phép so", "1 ns mỗi phép so", "tới 579 ngày"; lớp 4 "tài liệu", "? tập", "? dãy ngắn", "bài toán 1", "bài toán 2"; vòng 2: lớp 2 "mỗi vị trí: một phần tử" thay "tập ~$50\,000$ mã"; lớp 4 thêm "để đo Jaccard", "để so nhanh"; vòng 3: lớp 0 ba thẻ "đạo văn", "trang phản chiếu", "bản tin đăng lại"; lớp 4 thêm "giữ Jaccard" dưới "? dãy ngắn" | ô tổng phép so; hai hộp bài toán | so mọi cặp tập quá chậm; hai việc phải làm |
| H2 | bỏ (vòng 1) | — | — | hình bản tin đăng lại chỉ lặp chữ của ghi chú diễn giả; trang `s01-06` dành chỗ cho đầu ra hai chiều và mô hình (NT30) | — | — |
| H3 | `ba-cach-chon-slide.svg` + `-run-1..4.svg` | `s01-07` | so sánh, chồng lớp | cột "gần trùng" (`abcdabd`, `abcxabd`) và "khác hẳn" (`ab`, `ba`); ba hàng "(A) ký tự", "(B) cả chuỗi", "(C) đoạn hai ký tự"; lớp 1–3 cột "gần trùng": $4/5$, $0$, $3/7$, nhãn "2 đoạn bị phá"; lớp 4 cột "khác hẳn": $1$ ("khác mà bằng 1"), $0$, $0$, nhãn "tách được?": "không", "không", "có"; vòng 2: lớp 3 thêm "hợp: 7", "`ab` ở 0 và 4", "tập giữ một"; đầu cột "gần trùng lớn hơn?"; vòng 3: nhãn cuối hàng "không: hỏng (2)", "không: hỏng (1)", "có: đạt cả hai"; "tập không ghi vị trí" | ký tự thứ tư; `cd`, `da`, `cx`, `xa` viền đứt; giao ở hàng C | chỉ đoạn hai ký tự tách được hai cặp |
| H4 | `cua-so-mot-ky-tu-slide.svg` | `s02-02` | cấu trúc | thước $0..6$, "vị trí $p$"; khối "$k=2$": sáu cửa sổ mỗi chuỗi, "bị đổi" trên `cd`/`cx`, `da`/`xa`, "giữ nguyên" trên bốn cửa sổ; khối "$k=3$": năm cửa sổ, ba cửa sổ đổi | cửa sổ chứa vị trí 3 | "hai cửa sổ đổi", "ba cửa sổ đổi"; trên trang: nhiều nhất $k$ cửa sổ |
| H5 | `cua-so-shingle-slide.svg` + `cua-so-shingle-run-1..6.svg` | `s02-06` | trạng thái, chồng lớp | chuỗi `abcdabd`, chỉ số 0..6, hộp $S$, nhãn "*khởi tạo*"; lớp $j+1$ thêm khung cửa sổ $j$, nhãn "mới" hay "đã có", nền "đã quét", bộ đếm "$\lvert S\rvert$", phần tử mới của $S$; lớp $j=4$ mũi tên "từ $j=0$"; lớp cuối "danh sách: 6"; vòng 2: bố cục bậc thang, mỗi lượt một hàng mới với ngoặc, $q$, "mới: chèn" hay "đã có: bỏ qua", "$\lvert S\rvert=$"; tô đúng ô $j$; hộp $S$ năm ô trống điền dần | khung đang xét; khung $j=4$ "đã có" | sáu cửa sổ cho năm shingle |
| H6 | `khoang-trang-slide.svg` | `s03-01` | so sánh | hai bản `ab␣ab`, `ab␣␣↵ab` và tập 2-shingle; giao hai phần tử; ba shingle viền đứt "do ngắt dòng"; vòng 2: `␣a` của bản thứ nhất viền đứt "bản kia: `↵a`"; hai thanh "tài liệu: $50\,000$ byte", "tập 9-shingle: $449\,928$ byte", nhãn "$49\,992\times9$ byte" | `␣␣`, `␣↵`, `↵a` | Jaccard $1/3$ dù cùng nội dung |
| H7 | `quy-trinh-ma-slide.svg` | `s03-03` | quá trình | "chuỗi", "chuẩn hóa", "cửa sổ", "băm", "tập mã"; kích thước dưới mỗi ô; nhãn "mới" trên hai bước thêm; vòng 2 (trang gộp `s03-03`): nhãn quyết định "sửa ngắt dòng", "$k=9$ đủ lớn", "9 byte thành 4"; số của bài báo dưới mỗi ô; hàng xám "mạch 2" tới $449\,928$ byte | "chuẩn hóa", "băm" | mỗi mã 4 byte |
| H8 | `ma-chay-tay-slide.svg` + `ma-chay-tay-run-1..5.svg` | `s03-05` | trạng thái, chồng lớp | chuỗi `ab␣␣↵ab`, bảng chỉ số "a 0", "b 1", "␣ 2", "↵ 3", "$g$ đơn ánh", "$B=16$"; lớp 1 chuẩn hóa thành `ab␣ab`; lớp 2–5 bốn cửa sổ với mã $1$, $6$, $8$, $1$ "đã có"; hộp $S$ tới $\{1,6,8\}$; vòng 2: lưới $4\times4$ của $g$ (mã 0–15), nhãn "16 mã khác nhau" thay bảng chỉ số; lớp 1 "giữ"/"bỏ" dưới ký tự, ô 10, 11, 12 xám "chưa chuẩn hóa"; lớp 2–5 viền ô 1, 6, 8, 1 | cửa sổ đang xét, mã mới | tập mã của hai bản trùng nhau |
| H9 | `ma-tran-dac-trung-slide.svg` | `s04-01` | cấu trúc | ma trận 5 hàng (a..e, $r=0..4$) × 4 cột; cột $K(r)$; nhãn "20 ô, 9 ô 1"; quy mô "kho: $2^{32}$ hàng", "cột: $\le49\,992$ ô 1"; vòng 2: nhãn lề "$R=5$ hàng", "$U$: a … e", "lưu theo hàng" | ô 1 | ma trận thưa, đọc theo hàng |
| H10 | `ba-loai-hang-slide.svg` | `s04-02` | cấu trúc | cột $S_1$, $S_4$; nhãn "X" (a, d), "Y" (c), "Z" (b, e); ngoặc "hợp: $x+y$", "Z: không tính"; vòng 3: vẽ cả bốn cột, $S_1$, $S_4$ khung đậm, $S_2$, $S_3$ nhạt | X viền `\tA`, Y viền `\tB` | trên trang: hàng bốc đều từ hợp rơi vào X với xác suất $x/(x+y)$ |
| H11 | `minhash-hoan-vi-slide.svg` | `s04-03` | quá trình | thứ tự (b, e, a, d, c) thành cột, nhãn "thứ tự ví dụ"; bốn hàng tập; chấm đầu tiên mỗi hàng viền đậm: a, c, b, a; dải loại hàng cho $S_1,S_4$ ("Z: bỏ qua", "X", "cùng a: trùng") và cho $S_3,S_4$ ("Y", "b đầu: khác"); vòng 2: số hạng 1..5 trên đầu cột, nhãn "hạng"; vòng 3: nhãn "đầu hợp: bốc đều" cạnh dải $S_1,S_4$ | chấm đầu tiên; X, Y | "$S_1$, $S_4$ cùng a"; trên trang: trùng khi phần tử đầu của hợp thuộc giao |
| H12 | `phan-tu-dau-hop-slide.svg` | `s04-09` | cấu trúc | hợp $\{\mathrm a,\mathrm c,\mathrm d\}$; ba nhánh "a đứng đầu", "d đứng đầu" (trùng), "c đứng đầu" (khác); "40 hoán vị" mỗi nhánh; "đổi chỗ a, c"; "b, e: không tính"; vòng 2: nhánh a, d viền `\tA`, nhánh c viền `\tB` | hai nhánh trong giao | "$80/120=2/3$" |
| H13 | `bam-thay-hoan-vi-slide.svg` | `s05-01` | so sánh | bảng $r$, $f_1(r)$, $f_2(r)$; hai thứ tự cảm sinh, nhãn "đúng $\pi_1$", "đúng $\pi_2$"; ô a, d của $S_1$; vòng 2: dải nhạt "mạch 4: $\pi_1$", "mạch 4: $\pi_2$"; "a trước d"; dải $f_2$ để trống cho sinh viên; góc "hoán vị: lưu $R$ số", "$f_i$: lưu $\alpha,\beta$" | cột $f_1$, "$\min=1$" | hàm băm cho lại hai hoán vị |
| H14 | `quet-ma-tran-thua-slide.svg` | `s05-03` | quá trình | một hàng $r$, danh sách $K(r)$ trỏ tới cột; véc-tơ $v$ "tính một lần"; ô $\mathrm{SIG}$ của các cột trong $K(r)$ "giữ min"; vòng 2: số thật ở hàng c ($r=2$): danh sách theo hàng, "đang đọc", "$v=(3,2)$", "băm một lần", lưới "trước"/"sau", "giảm", "so, giữ", "không xét" | các cột trong $K(r)$ | mỗi ô 1 đọc một lần |
| H15 | bỏ (cổng T6) | — | — | bảng vết của `s05-05` mang trạng thái, một hàng một lượt; hình lặp lại cùng trạng thái nên bỏ (NT30) | — | — |
| H16 | `nhom-hang-slide.svg` | `s05-09` | cấu trúc | tám hàng, hai khối "nhóm 1", "nhóm 2"; cột $f(r)$; ba cột tập; chữ ký $(\infty,0)$, $(2,0)$, $(2,5)$; ô $\infty$ "nhóm rỗng"; vòng 2: "ba tập mới", "MinHash nhỏ"; chỉ cột $S_1$ tính trọn, ô chữ ký $S_2$, $S_3$ để trống | ô $\infty$ của $S_1$ | một hàm băm, $n$ nhóm |
| H17 | `kich-thuoc-slide.svg` | `s06-01` | so sánh | "$10^6$ tài liệu"; bốn thanh cùng tỷ lệ: "tài liệu" $50\,000$ byte, "tập shingle" $449\,928$ byte (viền đứt, "mạch 2"), "tập mã" $199\,968$ byte, "chữ ký" $1\,024$ byte ("$1/195$ tập mã"); cột "mỗi cặp": "tới $10^5$ phép so", "256 phép so"; cột "cả kho", "$5\cdot10^{11}$ cặp": "tới 579 ngày", "1,48 ngày"; "Bài 06: cặp ứng viên"; vòng 2: "$\lvert A\rvert=49\,992$" cạnh thanh tập shingle; "1 ns mỗi phép so" ở cột cả kho; vòng 3: "vẫn 1,48 ngày"; "theo nhóm: không cận" cạnh thanh chữ ký | thanh chữ ký | trên trang: một lần sửa giữ Jaccard $\ge0{,}9996$; độ lệch chuẩn $\le1/32$; mọi cặp chữ ký vẫn $1{,}48$ ngày |
| H18 | `ban-do-bai-slide.svg` + `-run-1..3.svg` | `s06-02` | quá trình, chồng lớp | lớp 0: "tài liệu", "tập shingle", "tập mã", "chữ ký"; mũi tên tên thủ tục (TẠO-TẬP-SHINGLE, TẠO-TẬP-MÃ, CHỮ-KÝ-HOÁN-VỊ, TÍNH-CHỮ-KÝ, THEO-NHÓM) kèm nhãn ý tưởng; lớp 1 bảo đảm dưới mũi tên và ba mũi tên đỏ "giới hạn"; lớp 2 số của ví dụ xuyên suốt dưới mỗi hộp; vòng 2: kích thước dưới hộp, ngoặc "bài toán 1"/"bài toán 2", tên thủ tục con, nhánh theo nhóm có H16 thu nhỏ; lớp 1 bảo đảm tách theo nhánh và bốn mũi tên "giới hạn?"; lớp 2 số ví dụ dưới mũi tên; lớp 3 nhãn giới hạn; vòng 3: cải tiến là nhánh song song, TẠO-TẬP-MÃ đi từ "tài liệu" ("chuẩn hóa, cắt, băm", "chuẩn hóa trước"); "$w$ cửa sổ", "dài $k$ ký tự"; lưới "hàng: một mã", "cột: tài liệu", "ô 1: mã thuộc"; "$m$ hàng mỗi nhóm"; lớp 1 "$\le k$ cửa sổ đổi", "$\widehat s$: tỷ lệ ô trùng", "theo mã: có thể lệch"; lớp 2 "$\lvert A\rvert=5$, $k=2$", "đúng bằng cận", "giao 2, hợp 3"; lớp 3 "$1{,}7\cdot10^{10}$ byte/hoán vị", "$1{,}1\cdot10^{12}$ phép băm" | mũi tên "giới hạn" viền đậm | trên trang: câu hỏi "mỗi cải tiến sửa giới hạn nào?" và lời giải |
| H19 | `chu-ky-vi-du-slide.svg` + `-run-1..2.svg` | `s01-10` | so sánh, chồng lớp | ba tập $S_1$, $S_2$, $S_3$, chữ ký cho sẵn $(1,0)$, $(3,2)$, $(0,0)$; cặp $S_1,S_3$: "trùng", "$\widehat s=1/2$", "$\mathrm{SIM}=1/4$"; cặp $S_1,S_2$: "$\widehat s=0$", "$\mathrm{SIM}=0$"; thanh "tới $10^5$ phép so" và "256 phép so"; cả kho "tới 579 ngày", "1,48 ngày"; vòng 2: "tập: cố định", "chữ ký: ngẫu nhiên", "$n$ lớn: lệch ít", "cho sẵn (mạch 5)", "giá trị băm" trên ô chữ ký; chồng lớp ba lớp; vòng 3: "ví dụ: $n=2$", "giao: d", "hợp: a, b, d, e", "tập ~$50\,000$ phần tử", "vẫn mọi cặp" | tọa độ trùng | ước lượng lệch khi $n$ nhỏ; mọi cặp chữ ký: 1,48 ngày thay 579 ngày |
| H20 | `ma-tran-ba-tap-slide.svg` | `s07-02` | cấu trúc | ma trận 0/1 bảy hàng × ba cột $S_A$, $S_B$, $S_C$; nhãn loại hàng của cặp $S_A,S_C$: "X" (2, 4), "Y" (1, 3, 6), "Z" (5, 7); "X: cả hai", "Y: một tập", "Z: bỏ qua" | cột $S_A$, $S_C$; X `\tA`, Y `\tB` | trên trang: $\mathrm{SIM}(S_A,S_C)=2/5$, lớn nhất |
| H21 | `bam-gom-hang-slide.svg` | `s07-07` | so sánh | ba dải $f_1$, $f_2$, $f_3$, sáu hàng $0..5$ với tập chứa mỗi hàng; mũi tên hàng tới giá trị; "$\gcd=2$", "ba giá trị"; "$\gcd=3$", "hai giá trị"; "$\gcd=1$", "song ánh"; ô 2 của $f_2$: "$S_1$, $S_3$ trùng"; vòng 2: dải $f_3$ xếp sáu ô 0..5, "đọc ra hoán vị", "$S_1$: hàng 2 đầu"; ô gộp "hòa: không xếp" | ô gộp hàng | trên trang: chỉ $f_3$ song ánh; $f_2$ cho $S_1$, $S_3$ rời nhau cùng giá trị 2 |
| H23 | `hai-hieu-venn-slide.svg` | `s02-04` | cấu trúc | hai bầu dục "$A$", "$A'$" ($k=2$); "chỉ ở $A$: $\le k$" (`cd`, `da`), "chỉ ở $A'$: $\le k$" (`cx`, `xa`), "giao: 3" (`ab`, `bc`, `bd`); "hợp: 7", "$3/7$"; vòng 2: mũi tên "giao: bỏ phần này", "hợp: thêm phần này" | hai phần riêng viền đậm | trên trang: đẳng thức giao, hợp |
| H24 | `do-dai-k-slide.svg` | `s03-02` | so sánh | trục logarit $10^3..10^{13}$; "bài báo: $49\,992$"; vạch $20^4$ ("$k=4$: quá sát"), $27^5$ ("$k=5$: thư"), $27^9$ ("$k=9$: bài báo"); "chỉ gấp 3,2"; vạch đứt $2^{32}$ "số mã 4 byte", vùng "phải băm"; vòng 2: một cơ số 20 ($20^4$, $20^5$, $20^9$), chấm "thư: $2\,000$", ngoặc "gấp 1 600", vùng "băm có thể trùng", nhãn trục "20 ký tự thường gặp" | vạch $k=4$ và ngoặc "chỉ gấp 3,2" | trên trang: chọn $k$ để $20^k$ lớn hơn nhiều số shingle |
| H25 | `trung-ma-slide.svg` | `s03-07` | cấu trúc | `ab` ("$S$, $T$"), `bc`, `cd` ("chỉ $S$") → mã 0, 1; "trùng"; "trước: $1/3$", "sau: $1/2$", "hợp mất một"; vòng 2: cột đối chứng đơn ánh "giữ nguyên"; nhãn "đổi $1/6$" | hai mũi tên vào mã 0 | trên trang: $\mathrm{SIM}=1/3$, sau băm $1/2$ |
| H22 | `mapreduce-khoi-hang-slide.svg` + `-run-1..3.svg` | `s07-11` | trạng thái, chồng lớp | hộp "Map $P_1$" (a, b), "Map $P_2$" (c, d, e), "Reduce: lấy min"; lớp 1 lưới của $P_1$, "không phát", "6 cặp"; lớp 2 lưới của $P_2$, "từ hai hàng", "8 cặp"; lớp 3 "khóa $(i,c)$", $\mathrm{SIG}$ $(1,0)$, $(3,2)$, $(0,0)$, $(1,0)$, "khớp quét hàng"; vòng 2: nhãn giá trị băm và lưới chấm tập dưới mỗi hàng; "3 cột × 2", "4 cột × 2"; vòng 3: bỏ nhãn "6 cặp", "8 cặp" (thay bằng "3 cột × 2", "4 cột × 2") | ô $\infty$ xám; ô $(0,0)$ viền đậm | trên trang: $6+8=14$ cặp so với $nL=18$; cận $16$ ở `s07-12` |
| H26 | `nhom-theo-gia-tri-slide.svg` | `s05-13` | so sánh | vòng 2: hai dải cho $S_1=\{4,5,6\}$, $S_2=\{3,4,5\}$; dải "theo mã hàng": "nhóm 1" chứa 3 (Y), "phiếu: 0"; "nhóm 2" chứa 4, 5 (X), 6 (Y), "phiếu: 2/3"; "trung bình 1/3"; dải "theo giá trị": "rơi ngẫu nhiên", "bốc đều từ hợp", "trung bình 1/2", "bằng SIM"; vòng 3: dải dưới vẽ một lần bốc với $f(r)=(3r+1)\bmod8$: trục 0..7 cắt ở 4, chấm hàng 5 (0, X), 3 (2, Y), 6 (3, Y), 4 (5, X), "nhỏ nhất: phiếu", "đổi f: chấm đổi chỗ", "lần này: 2/2"; dải trên "nhóm 1 chỉ có Y" | X `\tA`, Y `\tB` | trên trang: mỗi nhóm không rỗng chứa một phần ngẫu nhiên của hợp, $\mathbb E[\widehat s]=s$ |
| H27 | `thu-tu-chuan-hoa-slide.svg` | `s03-06` | so sánh | vòng 2: chuỗi `ab␣␣↵ab`, $k=2$; hàng "chuẩn hóa rồi cắt": `ab`, `b␣`, `␣a`, `ab`, $\{1,6,8\}$; hàng "cắt rồi chuẩn hóa": sáu cửa sổ, ba cửa sổ giữa thành `␣`, `␣`, `␣a`; "chỉ một ký tự"; "CRC32 cố định"; vòng 3: hộp kết quả {`ab`, `b␣`, `␣`, `␣a`}, nhãn "thừa `␣`", "Jaccard 3/4" | ô `␣` viền đỏ đậm | trên trang: chuẩn hóa trước khi cắt cửa sổ |
| H28 | `phan-tu-dau-hop-s1s3-slide.svg` | `s07-04` | cấu trúc | vòng 2: hợp a, b, d, e của $S_1,S_3$, mỗi ô "30 hoán vị"; d "giao: trùng"; a, b, e "khác"; c "ngoài hợp"; "đổi chỗ a, d"; "$30/120=1/4$" | d viền `\tA`; a, b, e viền `\tB` | trên trang: Trùng$/120=\mathrm{SIM}$ |
| H29 | `minhash-chay-tay-slide.svg` + `-run-1..5.svg` | `s04-06` | trạng thái, chồng lớp | vòng 3: dải "$\pi_1$" (e, a, b, c, d) và "$\pi_2$" (d, a, c, e, b), số hạng 1..5, bốn hàng $S_1..S_4$; lớp 1–4 mỗi lớp một tập: nền nhạt tới chấm đầu, "2 + 1", "4 + 3" ("tập nhỏ: quét dài"), "1 + 1", "2 + 1"; lớp 5 ma trận chữ ký a, c, e, a / d, c, d, d, "15 kiểm tra", "đầu ra $n\times C$" | ô đã quét, chấm đầu | trên trang: dòng *ghi chữ ký*, 15 phép kiểm tra |
| H30 | `sai-so-theo-n-slide.svg` | `s04-11` | so sánh | vòng 3: trục $n$ logarit 2..1 024, trục "độ lệch chuẩn" 0..0,5; đường liền "$s=2/3$" với chấm "chạy tay" (0,33), "bài tập" (0,27), "$n=256$: $0{,}029$"; đường đứt "cận $1/(2\sqrt n)$", chấm "$1/32$"; đường ngang 0,47 "cùng một $\pi$", "không giảm"; ngoặc "gấp bốn: nửa" | đường $s=2/3$; đường ngang | trên trang: "Trực quan. Gấp bốn $n$: nửa sai số." |

Hai mươi tám hình mới (vòng 3: thêm H29 ở `s04-06` thay bảng vết, H30 ở `s04-11`; 32 tệp lớp: H1: 4, H3: 4, H5: 6, H8: 5, H18: 3, H19: 2, H22: 3, H29: 5). Trước vòng 3: hai mươi sáu hình mới (vòng 2: thêm H26 ở `s05-13`, H27 ở `s03-06`, H28 ở `s07-04`; H18 thêm lớp 3, H19 thành hình chồng lớp hai lớp; 27 tệp lớp: H1: 4, H3: 4, H5: 6, H8: 5, H18: 3, H19: 2, H22: 3). Trước vòng 2: hai mươi ba hình mới (vòng 1: bỏ H2; thêm H18–H25; H1, H3 thành hình chồng lớp; H4, H5, H8–H12, H17 thêm nhãn): 23 tệp lớp 0 và 24 tệp lớp (H1: 4, H3: 4, H5: 6, H8: 5, H18: 2, H22: 3). Trang ▶ `s04-07`, `s05-05`, `s05-11`, `s07-06` dùng bảng HTML có ô công thức, không có hình. Mỗi hình có khẳng định trên mặt trang, nằm trong số đếm (NT30); cột cuối ghi "trên trang:" khi khẳng định là dòng chữ của trang.

**Nhãn hình (NT17, cổng N2).** Mỗi nhãn trong bảng trên là một `<text>` riêng và có ≤ 5 âm tiết theo cách đếm token của `deck_lint.py` (công thức như `5·10¹⁶` là một token). Nhãn dài nhất: "(C) đoạn hai ký tự", "Bài 06: cặp ứng viên", "1 ns mỗi phép so", "khác mà bằng 1" (5); tên thủ tục viết hoa là một token. Dãy phần tử như `ab, bc, cd, da, bd` của H3 là năm `<text>` riêng. Người vẽ hình kiểm lại bằng `SVGLABEL5` của `deck_lint.py`; nhãn nào vượt 5 âm tiết thì rút gọn, không cộng vào trang.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên; loại NT30; nguồn trong ghi chú; mặt trang (chữ trong ngoặc kép thẳng là chữ trên trang); hình hay fragment; tóm tắt ghi chú diễn giả; quyết định; số đếm (số đo của bộ đếm mục 10), `note-topic-id`, mục tiêu phục vụ.

### Mạch 1 — Mở đầu: hai bài toán về tài liệu gần trùng

#### `lec05-s01-01` — Bìa

- **Mạch / bước:** 1, khung NT11.
- **Mặt trang:**
  - tiêu đề `h1`: "Bài 05 — Biểu diễn tương đồng: tập shingle và chữ ký MinHash"
  - luận điểm (một dòng, 21 âm tiết): "Tập các đoạn ngắn đo mức giống nhau của hai tài liệu, và dãy số ngắn ước lượng được mức đó."
  - dòng nguồn: "Theo MMDS, Chương 3 (mmds.org)"
- **Ghi chú diễn giả:** luận điểm nêu cả hai bước của bài: tập shingle và tập mã biến tài liệu thành tập để Jaccard đo phần văn bản chung; chữ ký MinHash là dãy $n$ số có tỷ lệ tọa độ trùng ước lượng Jaccard đó; quét hàng và chia nhóm hàng tính cùng dãy số trong một lượt. Điều kiện của ước lượng (hoán vị chọn đều, tập khác rỗng) ở mạch 4. Nguồn: ghi chú Bài 05, phần mở đầu; MMDS §3.1–§3.3.
- **Quyết định:** thêm. **Số đếm:** không tính (bìa). **Mục tiêu:** —.

#### `lec05-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** 1, khung NT11.
- **Mục đích:** nhắc kết quả Bài 01 dùng lại; ký hiệu độ dài.
- **Việc của sinh viên:** nhớ lại Jaccard và chi phí thủ tục trộn.
- **Loại NT30:** chữ (danh sách nhắc lại).
- **Nguồn:** ghi chú, mục "Kiến thức tiên quyết", "Ký hiệu".
- **Mặt trang:**
  - "**Nhắc lại:** $\mathrm{SIM}(S,T)=\lvert S\cap T\rvert/\lvert S\cup T\rvert$; thủ tục trộn: $\lvert S\rvert+\lvert T\rvert$ phép so."
  - "Phương sai chỉ báo: $p(1-p)$, cộng khi độc lập."
  - "**Ký hiệu:** $\ell$ ký tự; $C$ tài liệu (Bài 01: $N$)."
- **Ghi chú diễn giả:** Jaccard là Định nghĩa 01.9, thủ tục trộn là Bổ đề 01.14, xét mọi cặp là Thuật toán 01.11. MMDS viết $n$ cho độ dài tài liệu và $h_i$ cho hàm băm hàng; bài này dùng $\ell$ và $f_i$ vì $n$ là độ dài chữ ký và $h_\pi$ là MinHash. $C$ tài liệu cho $\binom C2$ cặp. Theo MMDS, chữ $R$ ở bài này là số phần tử của vũ trụ và $L$ là số ô 1 của ma trận đặc trưng, khác nghĩa ở Bài 01; cả hai được định nghĩa lại ở trang đầu tiên dùng chúng. Biến chỉ báo xác suất $p$ có kỳ vọng $p$; phương sai của tổng các biến độc lập là tổng phương sai. Dòng này dùng ở sai số của chữ ký: mỗi tọa độ trùng là một biến chỉ báo xác suất $s$, và các hoán vị độc lập cho phương sai $s(1-s)/n$. Nguồn: ghi chú Bài 05, "Kiến thức tiên quyết", "Ký hiệu"; Bài 01, Định nghĩa 01.9, Bổ đề 01.14.
- **Quyết định:** sửa dòng ký hiệu: chữ đổi nghĩa so với Bài 01; $k$ định nghĩa ở `s01-06` (vòng 1, mạch 1 ưu tiên 7). **Số đếm:** 29. **note-topic-id:** `lec-05-topic-01`. **Mục tiêu:** —.

#### `lec05-s01-03` — Mục tiêu học tập

- **Mạch / bước:** 1, khung NT11, NT34.
- **Mặt trang:** danh sách đánh số (`<ol>`), mỗi dòng ≤ 12 âm tiết:
  - "Lập tập shingle và tính Jaccard"
  - "Chọn độ dài và cách băm shingle"
  - "Tính chữ ký MinHash, chọn độ dài chữ ký"
  - "Chứng minh xác suất trùng MinHash bằng Jaccard"
  - "Lập vết thuật toán quét hàng tính chữ ký"
  - "Đánh giá chi phí các cách tính chữ ký"
- **Ghi chú diễn giả:** mục tiêu 3 gồm việc chọn $n$ theo sai số mong muốn, qua cận $1/(2\sqrt n)$. Mỗi mục tiêu có trang giảng và bài tập riêng; bài tập của ghi chú và `exercises.md` ghi mục tiêu chúng luyện. Nguồn: ghi chú Bài 05, "Mục tiêu học tập".
- **Quyết định:** thêm; mục tiêu 3 rút từ 14 xuống 10 âm tiết (mục 12). **Số đếm:** 48. **Mục tiêu:** 1–6.

#### `lec05-s01-04` — Nội dung

- **Mạch / bước:** 1, khung NT11.
- **Mặt trang:** danh sách đánh số (`<ol>`) khớp `#/N`:
  - "Mở đầu: hai bài toán về tài liệu gần trùng"
  - "Biểu diễn bằng tập: thuật toán tạo tập shingle"
  - "Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle"
  - "Ước lượng Jaccard: chữ ký MinHash"
  - "Hàm băm thay hoán vị và chia nhóm hàng"
  - "Tổng kết"
  - "Bài tập trên lớp"
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán 1 (biến tài liệu thành tập), mạch 4–5 giải bài toán 2 (thay tập bằng chữ ký); tập mã của mạch 3 là đầu vào của mạch 4. Đọc trước: ghi chú Bài 05, Mục 1–2. Nguồn: ghi chú Bài 05, hình cấu trúc chương.
- **Quyết định:** thêm. **Số đếm:** 50. **Mục tiêu:** —.

#### `lec05-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** 1, khung NT11 (câu hỏi trung tâm).
- **Mục đích:** đặt bài toán dữ liệu lớn với số, chưa nêu lời giải (NT11).
- **Việc của sinh viên:** nhân số cặp với số phép so một cặp trên hình.
- **Loại NT30:** cấu trúc (H1).
- **Nguồn:** ghi chú, mở đầu Mục 1; Ví dụ 05.2.
- **Mặt trang:**
  - hộp, dòng 1: "Kho $10^6$ tài liệu, $50\,000$ ký tự."
  - hộp, dòng 2: "**Câu hỏi:** đo nhanh mức giống nhau của mọi cặp để tìm tài liệu gần trùng (near-duplicate) thế nào?"
- **Hình:** `van-de-trung-tam-slide.svg` + `van-de-trung-tam-run-1..4.svg` (H1), `figure.handrun-stack`, chỉ bài toán, không lời giải (NT11): lớp 0 ô kho "$10^6$ tài liệu", "$50\,000$ ký tự", dưới ô ba thẻ "đạo văn", "trang phản chiếu", "bản tin đăng lại" (ghi chú §1.1, vòng 3); lớp 1 mũi tên "mọi cặp" tới "$5\cdot10^{11}$ cặp"; lớp 2 "tới $10^5$ phép so" kèm hai nhãn phụ "mỗi vị trí: một phần tử" và "trộn: $\lvert S\rvert+\lvert T\rvert$"; lớp 3 "tới $5\cdot10^{16}$ phép so", "1 ns mỗi phép so", "tới 579 ngày"; lớp 4 đường "tài liệu", hộp "? tập" (nhãn dưới "để đo Jaccard"), hộp "? dãy ngắn" (nhãn dưới "để so nhanh", "giữ Jaccard"), hai hộp nhãn "bài toán 1", "bài toán 2" (việc phải làm, chưa nêu cách làm; mỗi nhãn ≤ 5 âm tiết).
- **Fragment:** bốn lớp hình lần lượt (mạch mở đầu được dùng fragment, NT-DSFA-16 c).
- **Ghi chú diễn giả:** kho có $499\,999\,500\,000$ cặp; thủ tục trộn tốn tới $10^5$ phép so mỗi cặp, nên so mọi cặp bằng tập tốn tới $5\cdot10^{16}$ phép so, tức tới 579 ngày với 1 ns mỗi phép so. Mạch 2–3 trả lời phần "biến tài liệu thành tập nào"; mạch 4–5 trả lời phần "thay tập bằng dãy ngắn nào và tính nó ra sao". Nguồn: ghi chú Bài 05, Mục 1; Ví dụ 05.2.
- **Quyết định:** sửa: H1 thành hình chồng lớp, nêu nguồn của $10^5$ (tập khoảng $50\,000$ mã, thủ tục trộn), giả thiết 1 ns và hai bài toán (vòng 1, mạch 1 ưu tiên 3). **Số đếm:** 26. **note-topic-id:** `lec-05-topic-01`. **Mục tiêu:** —.

#### `lec05-s01-06` — Bài toán 1: biểu diễn tài liệu bằng tập

- **Mạch / bước:** 1, bài toán 1, bước 1 (bài toán).
- **Mục đích:** nêu đầu vào, đầu ra, giới hạn của bài toán biểu diễn.
- **Việc của sinh viên:** nêu một cặp tài liệu cho mỗi chiều của đầu ra.
- **Loại NT30:** chữ (định nghĩa bài toán); H2 bỏ ở vòng 1 (trần 30 của trang có hình không đủ cho đầu ra hai chiều và mô hình; ví dụ bản tin ở ghi chú diễn giả).
- **Nguồn:** §1.1, Định nghĩa 05.1.
- **Mặt trang:**
  - "**Đầu vào:** chuỗi $D$, $\ell$ ký tự."
  - "**Đầu ra:** tập $S(D)$; (1) nhiều đoạn chung, bất kể thứ tự: Jaccard lớn; (2) ít: nhỏ."
  - "**Mô hình:** từ riêng $D$; $\le\ell$ phần tử dài $\le k$; $O(\ell k)$."
- **Ghi chú diễn giả:** so từng ký tự chỉ nhận ra hai bản giống hệt: một bản tin đăng lại có chèn thêm một câu thì khác bản gốc từ chỗ chèn, dù hai trong ba câu chung (hình bản tin của ghi chú). Ba dạng gần trùng thường gặp: bài đạo văn, trang phản chiếu, bản tin đăng lại. Tập được tính từ riêng một tài liệu, nên mỗi tài liệu lập tập một lần rồi dùng cho mọi cặp. Mỗi phần tử là một chuỗi không quá $k$ ký tự, nên một lượt tốn $O(\ell k)$. Nguồn: ghi chú Bài 05, §1.1, Định nghĩa 05.1.
- **Quyết định:** sửa: đánh số hai chiều của đầu ra, trả lại "bất kể vị trí" và "tính từ riêng $D$"; $k$ là cận độ dài phần tử (vòng 1, mạch 1 ưu tiên 5). **Số đếm:** 35. **note-topic-id:** `lec-05-topic-02`. **Mục tiêu:** 1.

#### `lec05-s01-07` — Ví dụ: hai chuỗi bảy ký tự

- **Mạch / bước:** 1, bài toán 1, bước 2 (ví dụ); câu hỏi của mạch 1 (NT33); ví dụ tính tay của mạch (NT23).
- **Mục đích:** so ba cách chọn phần tử trên cùng hai chuỗi.
- **Việc của sinh viên:** tính ba giá trị Jaccard, kiểm mỗi cách theo hai chiều của đầu ra trên `s01-06`.
- **Loại NT30:** so sánh (H3, hình chồng lớp).
- **Nguồn:** Ví dụ 05.1.
- **Mặt trang:**
  - "**Câu hỏi:** cách nào đạt hai chiều đầu ra?"
  - "**Lời giải:** (C), tập 2-shingle; (A) hỏng (2), (B) hỏng (1)."
- **Hình:** `ba-cach-chon-slide.svg` + `ba-cach-chon-run-1..4.svg` (H3), `figure.handrun-stack`: hai cột "gần trùng" (`abcdabd`, `abcxabd`, ký tự thứ tư tô) và "khác hẳn" (`ab`, `ba`); ba hàng "(A) ký tự", "(B) cả chuỗi", "(C) đoạn hai ký tự"; lớp 1–3 điền cột "gần trùng": $4/5$; $0$; tập `ab, bc, cd, da, bd` và `ab, bc, cx, xa, bd`, giao ba phần tử tô, `cd`, `da`, `cx`, `xa` viền đứt nhãn "2 đoạn bị phá", $3/7$ kèm nhãn "hợp: 7"; hai lần `ab` của `abcdabd` nối về một phần tử của tập, nhãn "`ab` ở 0 và 4", "tập giữ một"; lớp 4 điền cột "khác hẳn": $1$ (nhãn "khác mà bằng 1"), $0$, $0$, và cuối mỗi hàng nhãn "gần trùng lớn hơn?": "không: hỏng (2)", "không: hỏng (1)", "có: đạt cả hai" (vòng 3); cạnh "tập giữ một" nhãn "tập không ghi vị trí".
- **Fragment:** bốn lớp hình hiện lần lượt, rồi dòng "Lời giải:" (mạch mở đầu được dùng fragment, NT-DSFA-16 c).
- **Ghi chú diễn giả:** hai chiều của đầu ra: nhiều đoạn chung thì Jaccard lớn, ít đoạn chung thì Jaccard nhỏ. (A) hỏng chiều thứ hai: `ab` và `ba` khác hẳn mà có cùng tập ký tự; văn bản tiếng Anh dài chứa gần đủ bảng chữ cái, nên hai văn bản không liên quan cũng có Jaccard gần 1. Cách tốt là cách tách được hai cột, không phải cách cho số lớn nhất: $3/7$ thấp vì chuỗi chỉ có năm đoạn; với tài liệu dài, một lần sửa chỉ phá vài đoạn trong hàng chục nghìn. (B) hỏng chiều thứ nhất: một ký tự đổi làm mất mọi phần chung. Đoạn hai ký tự: hợp $5+5-3=7$, Jaccard $3/7$; với đoạn ba ký tự, Jaccard là $2/8=1/4$. Ngưỡng có nghĩa theo dữ liệu: trang phản chiếu thường trên $0{,}9$, tập mặt hàng của hai khách hàng $0{,}2$ đã đáng chú ý (MMDS §3.1.3, tr.76). Nguồn: ghi chú Bài 05, Ví dụ 05.1; MMDS Ví dụ 3.3.
- **Quyết định:** sửa: thêm cột "khác hẳn" để (A) lộ chỗ hỏng, tô hai đoạn bị phá, gọi tên 2-shingle (vòng 1, mạch 1 ưu tiên 2; toàn bài). **Số đếm:** 20. **note-topic-id:** `lec-05-topic-02`. **Mục tiêu:** 1.

#### `lec05-s01-08` — Ứng dụng: tập các đoạn liên tiếp

- **Mạch / bước:** 1, bài toán 1, bước 3 (ứng dụng).
- **Mục đích:** cho thấy quy tắc "đoạn $k$ đơn vị liên tiếp" có trong hệ thống thật.
- **Việc của sinh viên:** đọc đơn vị và độ dài đoạn của mỗi hệ thống.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** §1.1, đoạn "Ứng dụng".
- **Mặt trang:**
  - bảng `Hệ thống | Đơn vị đoạn | Vai trò`: MOSS | ký tự | đạo văn: băm đoạn; Elasticsearch `shingle` | 5 từ | đầu vào bài toán 2; Lee và cộng sự 2022 | 5 từ | lọc dữ liệu huấn luyện; Broder 1997 | ký tự, từ, dòng | gom trang giống nhau
- **Ghi chú diễn giả:** mỗi hệ thống lấy tập các đoạn $k$ đơn vị liên tiếp của tài liệu. MOSS, dịch vụ phát hiện đạo văn chủ yếu cho bài lập trình, băm mọi chuỗi con $k$ ký tự sau một lượt chuẩn hóa, thay mọi tên biến bằng một hằng chung (Schleimer, Wilkerson, Aiken 2003, §2, §5.2). Elasticsearch: bộ lọc `shingle`, cấu hình mẫu cụm 5 từ (tài liệu "MinHash token filter"). Lee và cộng sự 2022 tách theo khoảng trắng, lấy cụm 5 từ (§4.2, Phụ lục A). Broder 1997 gom hơn 30 triệu trang do AltaVista thu thập thành cụm trang giống nhau ít nhất 50% (§1–§2). Nguồn: ghi chú Bài 05, §1.1.
- **Quyết định:** sửa: cột "Vai trò" thay "Dùng để"; Elasticsearch ghi vai trò ghi chú nêu (vòng 1, mạch 1 ưu tiên 6). **Số đếm:** 40. **note-topic-id:** `lec-05-topic-02`. **Mục tiêu:** 1.

#### `lec05-s01-09` — Bài toán 2: ước lượng Jaccard bằng chữ ký

- **Mạch / bước:** 1, bài toán 2, bước 1 (bài toán).
- **Mục đích:** nêu đầu vào, đầu ra, giới hạn của bài toán chữ ký.
- **Việc của sinh viên:** phân biệt "kỳ vọng bằng Jaccard" và "bằng Jaccard".
- **Loại NT30:** chữ (định nghĩa bài toán).
- **Nguồn:** §1.2, Định nghĩa 05.2.
- **Mặt trang:**
  - "**Đầu vào:** $C$ tập, đọc theo phần tử kèm tập chứa nó."
  - "**Đầu ra:** chữ ký (signature) $n$ số; tỷ lệ *tọa độ* trùng $\widehat s$: kỳ vọng $\mathrm{SIM}$."
  - "**Mô hình:** $n\ll\lvert S\rvert$; một lượt; nhớ $O(nC)$; một cặp: $n$ phép so."
- **Ghi chú diễn giả:** mỗi cặp chữ ký so bằng $n$ phép so. Đầu vào lưu theo phần tử: với mỗi phần tử, danh sách các tập chứa nó; tổng độ dài danh sách là $L$. Mỗi tập có một chữ ký; tỷ lệ tọa độ trùng của hai chữ ký là $\widehat s$. Kỳ vọng và phương sai lấy theo cách chọn ngẫu nhiên hoán vị hay hàm băm, các tập cố định. Một chữ ký cụ thể có thể cho $\widehat s$ khác hẳn Jaccard; chỉ trung bình qua các lần chọn mới bằng Jaccard, và phương sai giảm khi $n$ tăng. Nguồn: ghi chú Bài 05, §1.2, Định nghĩa 05.2.
- **Quyết định:** sửa: giải thích "lưu theo phần tử", "tọa độ", chi phí so một cặp (vòng 1, mạch 1 ưu tiên 4); phương sai chuyển xuống ghi chú diễn giả. **Số đếm:** 40. **note-topic-id:** `lec-05-topic-03`. **Mục tiêu:** 3.

#### `lec05-s01-10` — Ví dụ: chữ ký của ba tập và kho một triệu tài liệu

- **Mạch / bước:** 1, bài toán 2, bước 2 (ví dụ: một thể hiện đầu vào, đầu ra và quy mô).
- **Mục đích:** cho thấy chữ ký trông ra sao, so theo tọa độ thế nào, và lợi ích tính bằng phép so.
- **Việc của sinh viên:** đếm tọa độ trùng của hai cặp, phân biệt "kỳ vọng bằng Jaccard" với "bằng Jaccard".
- **Loại NT30:** so sánh (H19).
- **Nguồn:** Ví dụ 05.2; chữ ký của bốn tập đặc trưng ở Ví dụ 05.15 (dùng ba tập).
- **Mặt trang:**
  - "**Giả thiết:** kho $n=256$, 1 ns mỗi phép so."
  - "**Diễn giải:** $\widehat s=1/2$ nhưng $\mathrm{SIM}=1/4$: chỉ kỳ vọng của $\widehat s$ bằng $\mathrm{SIM}$."
  - "Một cặp: 256 phép so thay tới $10^5$."
- **Hình:** `chu-ky-vi-du-slide.svg` (H19): nửa trái ba tập $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, dưới mỗi tập chữ ký $n=2$ vẽ thành hai ô số $(1,0)$, $(3,2)$, $(0,0)$, nhãn "ví dụ: $n=2$", "cho sẵn (mạch 5)", "giá trị băm" trên ô chữ ký; dưới cặp $S_1,S_3$ nhãn "giao: d", "hợp: a, b, d, e" (vòng 3); nhãn "tập: cố định" cạnh ba tập, "chữ ký: ngẫu nhiên" cạnh ba chữ ký; cặp $S_1,S_3$: ô tọa độ 2 của hai chữ ký viền đậm, nhãn "trùng", "$\widehat s=1/2$", "$\mathrm{SIM}=1/4$"; cặp $S_1,S_2$: nhãn "$\widehat s=0$", "$\mathrm{SIM}=0$"; cạnh cặp $S_1,S_3$ nhãn "$n$ lớn: lệch ít". Hình chồng lớp `chu-ky-vi-du-slide.svg` + `chu-ky-vi-du-run-1..2.svg`, `figure.handrun-stack` (mạch mở đầu được dùng fragment, NT-DSFA-16 c): lớp 0 ba tập và ba chữ ký; lớp 1 hai cặp, ô trùng viền đậm, $\widehat s$, $\mathrm{SIM}$, nhãn "$n$ lớn: lệch ít"; lớp 2 nửa phải. Nửa phải hai thanh "mỗi cặp": "tới $10^5$ phép so" (tập mã, nhãn "tập ~$50\,000$ phần tử") và "256 phép so" (chữ ký); hai nhãn cả kho "$5\cdot10^{11}$ cặp" (cạnh đó "vẫn mọi cặp"): "tới 579 ngày", "1,48 ngày" (mỗi nhãn ≤ 5 âm tiết). Không dùng $S_4$, để không lộ câu hỏi của mạch 4.
- **Ghi chú diễn giả:** chữ ký của ba tập lấy từ cách tính của mạch 5, ở đây chỉ dùng để thấy dạng đầu ra: mỗi tập hai số, so tọa độ 1 với tọa độ 1, tọa độ 2 với tọa độ 2. Cặp $S_1,S_3$ trùng ở tọa độ 2 nên $\widehat s=1/2$, trong khi Jaccard là $1/4$: một chữ ký cụ thể có thể lệch, và đầu ra của bài toán chỉ đòi kỳ vọng theo lựa chọn ngẫu nhiên của phương pháp, các tập cố định. Quy mô: $\binom{10^6}2=499\,999\,500\,000$ cặp; dòng tập là cận trên, thủ tục trộn tốn không quá $\lvert S\rvert+\lvert T\rvert=10^5$ phép so và ít nhất khoảng $5\cdot10^4$, vẫn gấp khoảng 195 lần 256. $5\cdot10^{16}$ ns là $5\cdot10^7$ giây, tức khoảng 579 ngày; $1{,}28\cdot10^{14}$ ns là $1{,}28\cdot10^5$ giây, tức khoảng $1{,}48$ ngày. Mỗi tọa độ 4 byte, nên một chữ ký $1\,024$ byte. Nguồn: ghi chú Bài 05, Ví dụ 05.2, Ví dụ 05.15.
- **Quyết định:** sửa: ví dụ quy mô thành ví dụ thể hiện đầu ra (chữ ký của ba tập) cộng quy mô trên hình; bảng số phép so thành nhãn hình (vòng 1, mạch 1 ưu tiên 1; toàn bài D1). **Số đếm:** 29. **note-topic-id:** `lec-05-topic-03`. **Mục tiêu:** 3.

#### `lec05-s01-11` — Ứng dụng: chữ ký MinHash trong thư viện

- **Mạch / bước:** 1, bài toán 2, bước 3 (ứng dụng).
- **Mục đích:** gắn chữ ký với thư viện sinh viên dùng được và với vai trò trong một quy trình thật.
- **Việc của sinh viên:** nhận ra tham số độ dài chữ ký trong thư viện; nêu khâu chữ ký đảm nhận trong quy trình lọc trùng.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** §1.2, đoạn "Ứng dụng"; Nhận xét 05.21 (`num_perm=128`).
- **Mặt trang:**
  - bảng `Thư viện | Lớp hay bộ lọc`: datasketch | `MinHash`; Spark MLlib | `MinHashLSH`; Elasticsearch | bộ lọc `min_hash`
  - "datasketch: $n$ là `num_perm`, mặc định 128."
  - "Lee và cộng sự 2022: chữ ký chọn cặp; giữ cặp Jaccard thật trên $0{,}8$."
- **Ghi chú diễn giả:** chữ ký của bài toán 2 có trong các thư viện này dưới tên MinHash (datasketch, "MinHash"; Apache Spark, "MinHash for Jaccard Distance"; Elasticsearch, "MinHash token filter"). Lee và cộng sự lập chữ ký của tập cụm 5 từ, lấy các cặp ứng viên từ chữ ký, tính Jaccard thật cho từng cặp ứng viên và giữ cặp trên $0{,}8$, rồi lọc tiếp bằng độ tương đồng chỉnh sửa (§4.2, Phụ lục A). Nguồn: ghi chú Bài 05, §1.2; Nhận xét 05.21, 05.32.
- **Quyết định:** sửa: thêm vai trò của chữ ký trong quy trình của Lee và cộng sự (vòng 1, mạch 1 ưu tiên 6; toàn bài D2). **Số đếm:** 37. **note-topic-id:** `lec-05-topic-03`. **Mục tiêu:** 3.

### Mạch 2 — Biểu diễn bằng tập: thuật toán tạo tập shingle

#### `lec05-s02-00` — Biểu diễn bằng tập: thuật toán tạo tập shingle

- **Vị trí:** điểm vào mạch 2, `section.strand-title`, `id="mach-2"`.
- **Mặt trang:**
  - số "2."; tên mạch
  - lead: "Tập các đoạn $k$ ký tự liên tiếp chịu được một lần thay ký tự và lập được trong một lượt." (21 âm tiết)
  - keys: "cửa sổ · tập $k$-shingle · cận Jaccard · bảng băm · bất biến"
- **Ghi chú diễn giả:** mạch 1 cho đoạn hai ký tự Jaccard $3/7$ trên hai chuỗi bảy ký tự, giữa $4/5$ của tập ký tự và $0$ của cả chuỗi. Mạch này định nghĩa tập $k$-shingle, chứng minh một lần thay ký tự chỉ phá tới $k$ phần tử, rồi lập tập bằng một bảng băm trong một lượt. Cái giá là $449\,928$ byte cho tài liệu $50\,000$ ký tự, và giới hạn đó mở mạch 3. Nguồn: ghi chú Bài 05, §2.
- **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-05-topic-04`. **Mục tiêu:** 1.

#### `lec05-s02-01` — Định nghĩa: cửa sổ và tập $k$-shingle

- **Mạch / bước:** 2, bước 4 (tính chất: định nghĩa đối tượng trước, đổi chỗ với trang trực quan ở vòng 1).
- **Mục đích:** định nghĩa đối tượng của bài toán 1 và nối nó với hai cách của mạch 1.
- **Việc của sinh viên:** lập $S_2(\texttt{abab})$ và $S_2(\texttt{baba})$.
- **Loại NT30:** chữ và công thức.
- **Nguồn:** Định nghĩa 05.3 và đoạn sau nó; Mệnh đề 05.4(a)(c).
- **Mặt trang:**
  - "**Định nghĩa.** $D$ có $\ell$ ký tự; cửa sổ (window) tại $j$ là $D[j{:}j+k]$; tập $k$-shingle là"
  - công thức hiển thị: $S_k(D)=\{D[j{:}j+k]:0\le j\le\ell-k\},\qquad\lvert S_k(D)\rvert\le w=\max(0,\ell-k+1)$
  - "$k=1$: mọi văn bản gần giống; $k=\ell$: một lần thay mất hết."
  - "$S_2(\texttt{abab})=S_2(\texttt{baba})$: tập bỏ thứ tự, số lần lặp."
- **Ghi chú diễn giả:** vị trí đếm từ 0, nên $D$ có ký tự $0,\ldots,\ell-1$; khi $\ell<k$ không có cửa sổ nào và $S_k(D)=\varnothing$. Cả hai tập $S_2(\texttt{abab})$, $S_2(\texttt{baba})$ là $\{\texttt{ab},\texttt{ba}\}$. Tập $k$-shingle nằm giữa hai cách hỏng của mạch 1: $k=1$ quá dễ trùng, $k=\ell$ quá khắt khe. Cặp `abab`, `baba` là phần (c) của Mệnh đề 05.4: Jaccard 1 không kéo theo hai chuỗi bằng nhau. Thay "ký tự" bằng "từ" được tập các cụm $k$ từ liên tiếp, như Elasticsearch và Lee và cộng sự. Nguồn: ghi chú Bài 05, Định nghĩa 05.3, Mệnh đề 05.4.
- **Quyết định:** sửa và đổi chỗ: định nghĩa đứng trước trang trực quan; bỏ $S_2(\texttt{abcdabd})$ (lộ đáp số của `s02-06`), thêm nối với mạch 1 và phản ví dụ `abab`, `baba` (vòng 1, mạch 2). **Số đếm:** 38. **note-topic-id:** `lec-05-topic-05`. **Mục tiêu:** 1.

#### `lec05-s02-02` — Một ký tự đổi chỉ chạm $k$ cửa sổ

- **Mạch / bước:** 2, bước 4 (tính chất, trực quan trước mệnh đề).
- **Mục đích:** thấy vì sao đoạn liên tiếp chịu được một lần sửa, với hai giá trị của $k$.
- **Việc của sinh viên:** với chỗ thay ở vị trí 6, cuối chuỗi, đếm cửa sổ đổi khi $k=2$ (đáp số 1).
- **Loại NT30:** cấu trúc (H4).
- **Nguồn:** §2.1, Ví dụ 05.3, câu hỏi tự kiểm tra 1 của §1, hình `cua-so-mot-ky-tu.svg`.
- **Mặt trang:**
  - "Thay ký tự ở vị trí $p$ chỉ chạm cửa sổ bắt đầu từ $p-k+1$ tới $p$: tối đa $k$."
  - "Gần hai đầu chuỗi, ít hơn $k$."
- **Hình:** `cua-so-mot-ky-tu-slide.svg` (H4): hai chuỗi `abcdabd`, `abcxabd` có thước chỉ số $0..6$, ô vị trí 3 viền đậm, nhãn "vị trí $p$"; khối "$k=2$": sáu ngoặc cửa sổ dưới mỗi chuỗi, ngoặc `cd`/`cx` và `da`/`xa` viền đậm, nhãn "bị đổi", bốn ngoặc còn lại nhãn "giữ nguyên", bên phải nhãn "hai cửa sổ đổi"; khối "$k=3$": năm ngoặc, `bcd`/`bcx`, `cda`/`cxa`, `dab`/`xab` viền đậm, bên phải nhãn "ba cửa sổ đổi" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** các cửa sổ chứa $p$ bắt đầu từ $\max(0,p-k+1)$ đến $\min(p,\ell-k)$; với $p=3$, $k=2$ là vị trí 2 và 3, với $k=3$ là 1, 2, 3. Số cửa sổ đổi bằng $k$ khi $p$ không sát đầu hay cuối chuỗi, và chỉ do $k$ quyết định, không do $p$. Với $k=2$, hai cửa sổ đổi sinh hai phần tử của $A\setminus A'$ và hai của $A'\setminus A$, nên Jaccard là $3/7$; với $k=3$ là $2/8=1/4$. Nguồn: ghi chú Bài 05, §2.1, Ví dụ 05.3.
- **Quyết định:** sửa và đổi chỗ: nêu khoảng vị trí bắt đầu, H4 thêm khối $k=3$ (vòng 1, mạch 2). **Số đếm:** 27. **note-topic-id:** `lec-05-topic-05`. **Mục tiêu:** 1.

#### `lec05-s02-03` — Tính chất: một lần thay ký tự

- **Mạch / bước:** 2, bước 4 (tính chất: Mệnh đề 05.4).
- **Mục đích:** nêu cận Jaccard sau một lần sửa, công thức trung tâm của mạch.
- **Việc của sinh viên:** thay số của hai chuỗi bảy ký tự vào cận, với $k=1,2,3$.
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** Mệnh đề 05.4 và đoạn sau chứng minh.
- **Mặt trang:**
  - "**Mệnh đề.** $D'$: thay một ký tự của $D$, $\ell\ge k$."
  - công thức hiển thị: $\mathrm{SIM}(A,A')\ge\dfrac{\underbrace{\lvert A\rvert-\tC{k}}_{(1)}}{\underbrace{\lvert A\rvert+\tC{k}}_{(2)}}$, với $A=S_k(D)$, $A'=S_k(D')$
  - `.formula-legend`: "(1) giao mất $\le k$; (2) hợp thêm $\le k$."
  - bảng `k | $\lvert A\rvert$ | Cận | SIM`: 1 | 4 | $3/5$ | $4/5$; 2 | 5 | $3/7$ | $3/7$; 3 | 5 | $1/4$ | $1/4$
  - "$k=1$: `d` còn ở vị trí 6, nên giao không mất."
  - "**Trực quan.** $\lvert A\rvert=49\,992$, $k=9$: cận $\approx0{,}9996$."
- **Ghi chú diễn giả:** hai hiệu $A\setminus A'$ và $A'\setminus A$ có không quá $k$ phần tử mỗi hiệu. Với hai chuỗi bảy ký tự, cận đạt dấu bằng vì hai cửa sổ đổi đều sinh phần tử mới. Khi $\lvert A\rvert<k$, vế phải âm và cận hiển nhiên đúng. Một lần sửa đổi tới $2k$ phần tử của giao và hợp, rất ít so với $\lvert A\rvert$ ở tài liệu thật. Với $k=1$ cận chưa chặt vì chỉ một ký tự đổi chuỗi và ký tự mới `x` không làm mất ký tự nào. $k$ lớn hơn làm cận thấp hơn ở chuỗi ngắn, nhưng với tài liệu $50\,000$ ký tự cận vẫn gần 1. Nguồn: ghi chú Bài 05, Mệnh đề 05.4, Bài tập 05.1(c).
- **Quyết định:** sửa: bảng ba giá trị $k$ và dòng quy mô thật thay dòng thay số (vòng 1, mạch 2; toàn bài 13). **Số đếm:** 38. **note-topic-id:** `lec-05-topic-05`. **Mục tiêu:** 1.

#### `lec05-s02-04` — Ý tưởng chứng minh: cận Jaccard sau một lần thay

- **Mạch / bước:** 2, bước 4 (tính chất: chứng minh).
- **Mục đích:** hai bước của chứng minh Mệnh đề 05.4(b), có đẳng thức giao, hợp.
- **Việc của sinh viên:** với phép chèn `abcxdabd`, kiểm bước *Hai hiệu* còn đúng nguyên văn không.
- **Loại NT30:** danh sách đánh số các bước và cấu trúc (H23).
- **Nguồn:** chứng minh Mệnh đề 05.4 (nhãn *hai hiệu*, *cận Jaccard*; *phản ví dụ* lên trang định nghĩa `s02-01`).
- **Mặt trang:** danh sách đánh số, tên bước in nghiêng:
  - "*Hai hiệu.* Chỉ $\le k$ cửa sổ chứa $p$ đổi chuỗi: $\lvert A\setminus A'\rvert\le k$; đổi vai: $\lvert A'\setminus A\rvert\le k$."
  - "*Cận Jaccard.* Chia giao cho hợp; $\ell\ge k$ nên hợp khác rỗng:"
  - công thức hiển thị: $\lvert A\cap A'\rvert=\lvert A\rvert-\lvert A\setminus A'\rvert\ge\lvert A\rvert-k,\qquad\lvert A\cup A'\rvert=\lvert A\rvert+\lvert A'\setminus A\rvert\le\lvert A\rvert+k$
- **Hình:** `hai-hieu-venn-slide.svg` (H23): hai hình bầu dục chồng nhau "$A$", "$A'$" của hai chuỗi bảy ký tự, $k=2$; phần chỉ thuộc $A$ chứa `cd`, `da` (viền đậm), nhãn "chỉ ở $A$: $\le k$"; phần chỉ thuộc $A'$ chứa `cx`, `xa` (viền đậm), nhãn "chỉ ở $A'$: $\le k$"; phần giao chứa `ab`, `bc`, `bd`, nhãn "giao: 3"; mũi tên nhỏ vào vùng chỉ ở $A$ nhãn "giao: bỏ phần này", vào vùng chỉ ở $A'$ nhãn "hợp: thêm phần này"; dưới hình "hợp: 7", "$3/7$" (mỗi nhãn ≤ 5 âm tiết). Khẳng định của hình là hai đẳng thức giao, hợp trên mặt trang.
- **Ghi chú diễn giả:** bước đầu của chứng minh là *số phần tử*: mỗi vị trí bắt đầu cho một chuỗi, nên $\lvert S_k(D)\rvert\le w$. Cửa sổ không chứa $p$ giữ nguyên chuỗi, nên mỗi phần tử của $A\setminus A'$ đến từ một cửa sổ chứa $p$. Đổi vai $D$, $D'$ cho hiệu thứ hai. Giao bằng $\lvert A\rvert-\lvert A\setminus A'\rvert$, hợp bằng $\lvert A\rvert+\lvert A'\setminus A\rvert$; $\ell\ge k$ cho $A\ne\varnothing$ nên mẫu số dương. Với phép chèn thay cho phép thay, cửa sổ sau chỗ chèn dịch một vị trí; so theo chuỗi, cận vẫn đúng (câu hỏi tự kiểm tra 1 của §2). Nguồn: ghi chú Bài 05, chứng minh Mệnh đề 05.4.
- **Quyết định:** sửa: đủ hai chiều của hai hiệu, đẳng thức giao và hợp, hình Venn H23; phản ví dụ chuyển sang `s02-01` (vòng 1, mạch 2; toàn bài D3). **Số đếm:** 25. **note-topic-id:** `lec-05-topic-05`. **Mục tiêu:** 1.

#### `lec05-s02-05` — Thuật toán: TẠO-TẬP-SHINGLE

- **Mạch / bước:** 2, bước 5 (ý tưởng) và bước 6 (listing).
- **Mục đích:** nêu ý tưởng trượt cửa sổ và mã giả đầy đủ.
- **Việc của sinh viên:** đếm số lượt của vòng lặp với `abcdabd`, $k=2$ và với `abc`, $k=5$ (6 và 0).
- **Loại NT30:** listing.
- **Nguồn:** §2.2, Thuật toán 05.5.
- **Mặt trang:**
  - "Trượt cửa sổ một lượt; bảng băm báo $q$ đã có, không so với từng chuỗi đã giữ."
  - "**Đầu vào:** $D$ ($\ell$ ký tự), $k\ge1$."
  - "**Đầu ra:** $S_k(D)$."
  - "**Giả thiết:** $S$ là bảng băm, tra và chèn $O(k)$ kỳ vọng."

```
TẠO-TẬP-SHINGLE(D, k)
  S ← bảng băm rỗng ▷ khởi tạo
  với j = 0, 1, …, ℓ − k:
    q ← D[j : j+k] ▷ cắt cửa sổ
    nếu q ∉ S: chèn q vào S ▷ tra và chèn
  trả S ▷ trả tập
```

- **Ghi chú diễn giả:** ý tưởng giống bước nhóm theo khóa của Bài 02 (Định nghĩa 02.10), mỗi khóa phân biệt một nhóm; khác ở hai chỗ: các khóa là chuỗi chồng lên nhau, và không giữ danh sách giá trị. Bảng băm bỏ được cửa sổ trùng mà không so với từng phần tử đã có. Vòng lặp chạy đúng $w$ lần; khi $\ell<k$ nó không chạy và thuật toán trả tập rỗng. Nguồn: ghi chú Bài 05, §2.2, Thuật toán 05.5.
- **Quyết định:** thêm; listing 6 dòng. **Số đếm:** 40. **note-topic-id:** `lec-05-topic-06`. **Mục tiêu:** 1.

#### `lec05-s02-06` — Ví dụ: tạo tập shingle của `abcdabd` ▶

- **Mạch / bước:** 2, chạy tay ngay sau listing; câu hỏi của mạch 2; ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy TẠO-TẬP-SHINGLE từng lượt.
- **Việc của sinh viên:** đoán nhãn "mới" hay "đã có" trước mỗi lượt bấm.
- **Loại NT30:** trạng thái (H5, hình chồng lớp; mỗi lớp một lượt, thay bảng vết).
- **Nguồn:** Ví dụ 05.4, hình `cua-so-shingle.svg`.
- **Mặt trang:** `data-handrun=true`.
  - "**Câu hỏi:** lượt nào không chèn, và danh sách nối vào cuối có mấy phần tử?"
  - "**Lời giải:** $j=4$, `ab` có từ $j=0$; tập 5, danh sách 6."
- **Hình:** `cua-so-shingle-slide.svg` (H5), `figure.handrun-stack`, bố cục bậc thang (vòng 2: tránh in chồng): lớp 0 là chuỗi `abcdabd` trong bảy ô với thước chỉ số 0..6, tiêu đề nhỏ "$k=2$", bên phải hộp "$S$" với năm ô trống xếp dọc, nhãn "*khởi tạo*"; lớp $j+1$ (`cua-so-shingle-run-1..6.svg`, $j=0..5$) thêm đúng một hàng mới ở hàng thứ $j$ dưới chuỗi: ngoặc dưới hai ô $j$, $j+1$ viền đậm, chuỗi $q$, nhãn "mới: chèn" hay "đã có: bỏ qua", cuối hàng ô "$\lvert S\rvert=$" với số của lượt (1, 2, 3, 4, 4, 5); cùng lớp tô nền nhạt đúng ô $j$ của chuỗi (nhãn "đã quét" chỉ ở lớp 1), và nếu mới thì điền $q$ vào ô trống kế tiếp của hộp $S$; lớp $j=4$ thêm mũi tên đứt từ khung "đã có" tới `ab` trong hộp, nhãn "từ $j=0$"; lớp cuối thêm hàng nhỏ "danh sách: 6". Trạng thái cuối: sáu khung, hộp $S=\{$`ab`, `bc`, `cd`, `da`, `bd`$\}$, khung $j=4$ nhãn "đã có".
- **Fragment:** sáu lớp hình, mỗi lớp một lượt; fragment thứ bảy là dòng "Lời giải:".
- **Ghi chú diễn giả:** nhầm lẫn thường gặp: trả 6, tức đếm số cửa sổ thay vì số chuỗi khác nhau. Khung $j=0$ thêm `ab` vào $S$; khung $j=4$ gặp lại `ab` nên $S$ giữ nguyên. Nếu *tra và chèn* thay bằng nối vào cuối danh sách, `ab` xuất hiện hai lần: đó là lý do dùng bảng băm (câu hỏi tự kiểm tra 2 của §2). Nguồn: ghi chú Bài 05, Ví dụ 05.4.
- **Quyết định:** sửa: câu hỏi kiểm vai của *tra và chèn*, không lộ từ trang trước (vòng 1, mạch 2). **Số đếm:** 28. **note-topic-id:** `lec-05-topic-06`. **Mục tiêu:** 1.

#### `lec05-s02-07` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** 2, bước 7 (cài đặt).
- **Mục đích:** ba điểm khi cài TẠO-TẬP-SHINGLE bằng Python, không mã.
- **Việc của sinh viên:** giải thích vì sao trường hợp $\ell<k$ không cần lệnh riêng.
- **Loại NT30:** bảng.
- **Nguồn:** §2.3; `materials/lec-05/code/shingle.py` (`tao_tap_shingle`).
- **Mặt trang:**
  - bảng `Bước | Cần lưu ý`: *khởi tạo* | `set` là bảng băm; *cắt cửa sổ* | lát cắt tốn $k$ ký tự; *tra và chèn* | `add` giữ một bản; $\ell<k$ | `range` rỗng
- **Ghi chú diễn giả:** hàm `tao_tap_shingle` của gói thực hành cài đúng listing; lời gọi trên `abcdabd` với $k=2$ trả năm chuỗi, trên `abc` với $k=5$ trả tập rỗng. Phép kiểm của gói chạy bằng `check_practice.py`. Nguồn: ghi chú Bài 05, §2.3; gói `materials/lec-05/code/`.
- **Quyết định:** thêm. **Số đếm:** 27. **note-topic-id:** `lec-05-topic-07`. **Mục tiêu:** 1.

#### `lec05-s02-08` — Tính đúng: TẠO-TẬP-SHINGLE

- **Mạch / bước:** 2, bước 8 (đánh giá: bất biến).
- **Mục đích:** chứng minh thuật toán trả $S_k(D)$.
- **Việc của sinh viên:** kiểm bất biến trước lượt $j=5$ trên hình của `s02-06`: $S=\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da}\}$.
- **Loại NT30:** danh sách đánh số các bước.
- **Nguồn:** Mệnh đề 05.6(a) và chứng minh (nhãn *khởi tạo*, *duy trì*, *kết thúc*).
- **Mặt trang:**
  - "**Bất biến:** trước lượt $j$, mỗi chuỗi một bản:"
  - công thức hiển thị: $S=\{D[i{:}i+k]:i<j\}$
  - danh sách đánh số:
    - "*Khởi tạo.* $S=\varnothing$, không có $i<0$."
    - "*Duy trì.* Lượt $j$ chèn $q$ khi chưa có: một bản; sau lượt, $S$ gồm cửa sổ $i\le j$."
    - "*Kết thúc.* $j=\ell-k+1$: $S=S_k(D)$; $\ell<k$: $S=\varnothing$."
  - "Danh sách hỏng ở *duy trì*: `ab` hai lần."
- **Ghi chú diễn giả:** trong cả hai trường hợp của bước duy trì, sau lượt $j$ tập là $\{D[i:i+k]:i<j+1\}$, mỗi chuỗi một bản. Khi $\ell<k$ vòng lặp không chạy và $S=\varnothing=S_k(D)$. Nếu *tra và chèn* thay bằng nối vào cuối danh sách, `ab` xuất hiện hai lần và phần *duy trì* hỏng (câu hỏi tự kiểm tra 2 của §2). Nguồn: ghi chú Bài 05, Mệnh đề 05.6, chứng minh.
- **Quyết định:** thêm. **Số đếm:** 48. **note-topic-id:** `lec-05-topic-08`. **Mục tiêu:** 1.

#### `lec05-s02-09` — Chi phí: TẠO-TẬP-SHINGLE

- **Mạch / bước:** 2, bước 8 (đánh giá: chi phí).
- **Mục đích:** đếm thao tác và bộ nhớ, trường hợp tốt nhất, kỳ vọng và xấu nhất; đối chiếu giới hạn của bài toán 1; nêu giới hạn mở mạch 3.
- **Việc của sinh viên:** tính $w$ và $wk$ cho $\ell=50\,000$, $k=9$.
- **Loại NT30:** bảng chi phí.
- **Nguồn:** bảng chi phí của Thuật toán 05.5, Mệnh đề 05.6(b)(c), câu cuối §2.
- **Mặt trang:**
  - "**Mô hình:** ký tự: một phép, một byte."
  - bảng `Bước | Số lần | Chi phí`: *khởi tạo* | 1 | $O(1)$; *cắt cửa sổ* | $w$ | $k$; *tra và chèn* | $w$ | $O(k)$
  - "Tốt nhất, kỳ vọng $\Theta(1+wk)$, trong $O(\ell k)$; một thùng: $O(w^2k)$."
  - "Bộ nhớ $449\,928$ byte, gấp chín tài liệu."
- **Ghi chú diễn giả:** đọc, so hay băm một ký tự là một thao tác (Định nghĩa 01.13). $449\,928$ byte gấp chín tài liệu. Kỳ vọng lấy theo hàm băm của bảng, cộng theo tuyến tính của kỳ vọng cho $w$ phép tra và chèn. Xấu nhất khi mọi khóa rơi vào cùng một thùng: lượt $j$ so với tới $j$ chuỗi, mỗi lần tới $k$ thao tác, tổng $\sum_{j<w}jk$. Bộ nhớ: không quá $w$ chuỗi, $wk$ ký tự. Tập còn coi dấu cách, tab, xuống dòng là ký tự như mọi ký tự khác; hai giới hạn này mở mạch 3. Tra và chèn tốn $O(k)$ kỳ vọng theo hàm băm của bảng; xấu nhất khi mọi khóa rơi vào một thùng. Chi phí nằm trong giới hạn $O(\ell k)$ một lượt của bài toán 1. Mọi đầu vào đều cắt đủ $w$ cửa sổ, mỗi lần đọc $k$ ký tự, nên không đầu vào nào tốn ít hơn $wk$: tốt nhất bằng kỳ vọng. $w=49\,992$ chuỗi chín ký tự cho $9\cdot49\,992=449\,928$ byte. Nguồn: ghi chú Bài 05, Mệnh đề 05.6, §2.4.
- **Quyết định:** sửa: thêm hàng *khởi tạo*, trường hợp tốt nhất, điều kiện xấu nhất, đối chiếu $O(\ell k)$, "gấp chín tài liệu" (vòng 1, mạch 2). **Số đếm:** 39. **note-topic-id:** `lec-05-topic-08`. **Mục tiêu:** 1, 6.

#### `lec05-s02-10` — Bài tập: chuỗi `abcdabc`

- **Mạch / bước:** 2, bước 10 (bài tập).
- **Mục đích:** áp dụng định nghĩa và cận Jaccard khi chỗ đổi ở cuối chuỗi.
- **Việc của sinh viên:** lập hai tập, tính Jaccard, so với cận.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 05.1 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 05.1):** $D=\texttt{abcdabd}$, $D'=\texttt{abcdabc}$; Jaccard và cận, $k=2,3$."
  - "**Lời giải:**"
  - bảng `k | Tập của D' | SIM | Cận`: 2 | $\{\texttt{ab},\texttt{bc},\texttt{cd},\texttt{da}\}$ | $4/5$ | $3/7$; 3 | $\{\texttt{abc},\texttt{bcd},\texttt{cda},\texttt{dab}\}$ | $4/5$ | $1/4$
  - "Cửa sổ chứa vị trí 6 cho chuỗi đã có."
- **Ghi chú diễn giả:** với $k=2$, cửa sổ cuối `bd` thành `bc`, đã có từ vị trí 1; với $k=3$, `abd` thành `abc`, trùng cửa sổ đầu. Hợp vẫn năm phần tử, giao bốn. Cận nhỏ hơn giá trị thật vì chỉ một cửa sổ đổi, ít hơn $k$. Câu (c) của bài: $\lvert A\rvert=49\,992$, $k=9$ cho cận $49\,983/50\,001\approx0{,}99964$. Nguồn: ghi chú Bài 05, Bài tập 05.1.
- **Quyết định:** thêm. **Số đếm:** 29. **note-topic-id:** `lec-05-topic-08`. **Mục tiêu:** 1.

### Mạch 3 — Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle

#### `lec05-s03-00` — Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle

- **Vị trí:** điểm vào mạch 3, `section.strand-title`, `id="mach-3"`.
- **Mặt trang:**
  - số "3."; tên mạch
  - lead: "Chuẩn hóa khoảng trắng và mã 4 byte cho tập nhỏ hơn, không phụ thuộc cách ngắt dòng." (19 âm tiết)
  - keys: "khoảng trắng · độ dài $k$ · mã 4 byte · trùng mã"
- **Ghi chú diễn giả:** mạch 2 lập tập $k$-shingle trong một lượt, nhưng tập 9-shingle của tài liệu $50\,000$ ký tự chiếm tới $449\,928$ byte, và dấu cách, tab, xuống dòng được coi như mọi ký tự. Mạch này thêm hai bước vào TẠO-TẬP-SHINGLE: chuẩn hóa trước vòng lặp, băm mỗi cửa sổ thành mã 4 byte. Tập mã còn $199\,968$ byte, nhưng so hai tập mã vẫn tốn tới $10^5$ phép so, và giới hạn đó mở mạch 4. Nguồn: ghi chú Bài 05, §3.
- **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-05-topic-09`. **Mục tiêu:** 2.

#### `lec05-s03-01` — Khoảng trắng tách hai bản của một tài liệu

- **Mạch / bước:** 3, bước 1–2 (giới hạn của thuật toán chính, ví dụ).
- **Mục đích:** nêu hai giới hạn của TẠO-TẬP-SHINGLE: nhạy với cách ngắt dòng, và tập lớn gấp chín tài liệu.
- **Việc của sinh viên:** đếm giao và hợp của hai tập 2-shingle.
- **Loại NT30:** so sánh (H6).
- **Nguồn:** đoạn mở đầu §3.
- **Mặt trang:**
  - "Viết `␣` cho dấu cách, `↵` cho xuống dòng; $k=2$."
  - "Hai bản chung hai trong sáu shingle của hợp: Jaccard $2/6=1/3$."
  - "Tập 9-shingle: $449\,928$ byte, gấp chín tài liệu."
- **Hình:** `khoang-trang-slide.svg` (H6): bản `ab␣ab` với tập $\{$`ab`, `b␣`, `␣a`$\}$; bản `ab␣␣↵ab` với năm shingle; giao `ab`, `b␣` khoanh đậm; ba shingle `␣␣`, `␣↵`, `↵a` viền đứt, nhãn "do ngắt dòng"; `␣a` của bản thứ nhất viền đứt, nhãn "bản kia: `↵a`"; góc phải hai thanh cùng tỷ lệ "tài liệu: $50\,000$ byte" và "tập 9-shingle: $449\,928$ byte", nhãn "$49\,992\times9$ byte" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** hai bản có cùng nội dung, chỉ khác ở chỗ bản sau có thêm một dấu cách và một ký tự xuống dòng. Ba trong năm shingle của bản sau chứa `␣␣` hay `↵`, và chỉ chúng làm Jaccard rơi xuống $1/3$. Nguồn: ghi chú Bài 05, mở đầu §3.
- **Quyết định:** thêm. **Số đếm:** 27. **note-topic-id:** `lec-05-topic-09`. **Mục tiêu:** 2.

#### `lec05-s03-02` — Chọn độ dài $k$ theo số chuỗi có thể

- **Mạch / bước:** 3, bước 4 (tính chất: Nhận xét 05.7).
- **Mục đích:** chọn $k$ bằng một phép đếm.
- **Việc của sinh viên:** so số chuỗi $k$ ký tự với số shingle của một tài liệu và với $2^{32}$.
- **Loại NT30:** so sánh (H24).
- **Nguồn:** Nhận xét 05.7 (MMDS §3.2.2–3.2.3, tr.79–80).
- **Mặt trang:**
  - "Chọn $k$ để $20^k$ lớn hơn nhiều số shingle."
  - "$k$ nhỏ: tài liệu lạ chung nhiều shingle; `ab`, `ba` với $k=1$: Jaccard 1."
- **Hình:** `do-dai-k-slide.svg` (H24), một cơ số 20: trục ngang logarit từ $10^3$ tới $10^{13}$, nhãn trục "20 ký tự thường gặp"; dưới trục hai chấm "thư: $2\,000$" và "bài báo: $49\,992$" (số shingle, $k=9$); trên trục ba vạch "$20^4=1{,}6\cdot10^5$" nhãn "$k=4$: quá sát", "$20^5=3{,}2\cdot10^6$" nhãn "$k=5$: thư", "$20^9=5{,}1\cdot10^{11}$" nhãn "$k=9$: bài báo"; ngoặc từ chấm bài báo tới vạch $20^4$, nhãn "chỉ gấp 3,2"; ngoặc từ chấm thư tới vạch $20^5$, nhãn "gấp 1 600"; vạch đứt dọc "$2^{32}\approx4{,}3\cdot10^9$", nhãn "số mã 4 byte", vùng bên phải tô nhạt, nhãn "băm có thể trùng" (mỗi nhãn ≤ 5 âm tiết). Khẳng định của hình là dòng đầu của mặt trang. Số $27^5$, $27^9$ của Nhận xét 05.7 ở ghi chú diễn giả; $20^5$, $20^9$ là quy tắc $20^k$ của cùng nhận xét, tính lại.
- **Ghi chú diễn giả:** 27 ký tự gồm 26 chữ cái và dấu cách; vì chữ cái không xuất hiện đều nhau, quy tắc thực hành coi văn bản tiếng Anh có khoảng 20 ký tự thường dùng. $27^5$ nhiều hơn số ký tự của một thư thông thường; $27^9$ vượt $2^{32}$, nên mã 4 byte của 9-shingle trải gần hết các giá trị. Lưu thẳng 4-shingle cũng tốn 4 byte, nhưng $160\,000$ chuỗi thường gặp chỉ chiếm khoảng $3{,}7\cdot10^{-5}$ số giá trị 4 byte, nên hai tài liệu không liên quan vẫn chung nhiều 4-shingle; mã của 9-shingle trải gần hết $2^{32}=4\,294\,967\,296$ giá trị. Nguồn: ghi chú Bài 05, Nhận xét 05.7; MMDS §3.2.2–3.2.3.
- **Quyết định:** sửa: hình H24 thay bảng ba hàng (vòng 1, mạch 3 (B)); dòng "$k$ nhỏ" nêu vì sao Jaccard cao giả; vòng 2: trang đứng trước trang ý tưởng (tính chất trước ý tưởng), H24 chỉ một cơ số 20, thêm chấm thư, vùng "băm có thể trùng", ví dụ `ab`, `ba` của mạch 1. **Số đếm:** 23. **note-topic-id:** `lec-05-topic-10`. **Mục tiêu:** 2.

#### `lec05-s03-03` — Ý tưởng: ba quyết định trước khi cắt cửa sổ

- **Mạch / bước:** 3, bước 5 (ý tưởng của cải tiến: ba quyết định và quy trình); vòng 2 gộp trang bảng ba quyết định và trang quy trình băm, đặt sau trang chọn $k$.
- **Mục đích:** nêu ba quyết định, giới hạn mỗi quyết định sửa, và vị trí của hai bước mới trong quy trình.
- **Việc của sinh viên:** ghép mỗi ô viền đậm với giới hạn nó sửa; đọc kích thước sau mỗi bước.
- **Loại NT30:** quá trình (H7).
- **Nguồn:** §3.1–§3.2.
- **Mặt trang:**
  - "Ba quyết định sửa ba giới hạn: ngắt dòng, tài liệu lạ Jaccard cao, bộ nhớ."
  - "$g$ chung cả kho: cùng shingle, cùng mã; $g(q)\in\{0,\ldots,B-1\}$, $B=2^{32}$."
- **Hình:** `quy-trinh-ma-slide.svg` (H7): năm ô "chuỗi", "chuẩn hóa", "cửa sổ", "băm", "tập mã"; trên ba ô quyết định nhãn "sửa ngắt dòng" (chuẩn hóa), "$k=9$ đủ lớn" (cửa sổ), "9 byte thành 4" (băm); dưới mỗi ô số của bài báo: "$50\,000$ ký tự", "$\le50\,000$", "$49\,992$ cửa sổ", "4 byte mỗi mã", "$\le199\,968$ byte", dưới số một dòng xám nhỏ ký hiệu "$\ell$", "$\ell^*$", "$w^*$", "4", "$4w^*$"; dưới cùng một hàng xám nhãn "mạch 2": "cửa sổ", "tập shingle", "9 byte mỗi shingle", "$449\,928$ byte"; ô "chuẩn hóa" và "băm" viền đậm, nhãn "mới" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** ba quyết định sửa ba giới hạn đã thấy: khoảng trắng tách hai bản (trang đầu mạch), $k$ nhỏ làm tài liệu lạ chung nhiều shingle (trang chọn $k$), tập 9-shingle gấp chín tài liệu. Hai ô viền đậm là hai bước thêm vào TẠO-TẬP-SHINGLE. Hàm $g$ dùng chung cho cả kho, để cùng một shingle có cùng mã ở mọi tài liệu; khóa của bảng băm thành số 4 byte thay cho chuỗi $k$ ký tự, nên bộ nhớ của tập là $4\lvert S\rvert$ byte bất kể $k$. Lưu thẳng 4-shingle cũng tốn 4 byte, nhưng mã của 9-shingle trải gần hết $2^{32}$ giá trị. Bỏ hẳn mọi khoảng trắng là lựa chọn mạnh hơn: "touch down" và "touchdown" với $k=9$ có Jaccard $0$ khi giữ dấu cách, $1/41\approx0{,}024$ khi bỏ, nhưng mất ranh giới giữa các từ (Ví dụ 05.5). Nguồn: ghi chú Bài 05, §3.1–§3.2, Ví dụ 05.5.
- **Quyết định:** gộp (vòng 2, mạch 3 đề xuất 1): trang bảng ba quyết định và trang quy trình thành một trang có hình; bảng thành nhãn trên H7. **Số đếm:** 26. **note-topic-id:** `lec-05-topic-10`. **Mục tiêu:** 2.

#### `lec05-s03-04` — Thuật toán: TẠO-TẬP-MÃ

- **Mạch / bước:** 3, bước 6 (listing).
- **Mục đích:** mã giả đầy đủ của cải tiến, hai thủ tục.
- **Việc của sinh viên:** chỉ hai bước mới (*chuẩn hóa*, *băm*) so với TẠO-TẬP-SHINGLE.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 05.8.
- **Mặt trang:**
  - "**Đầu vào:** $D$, $k$, hàm $g$ chung cho kho."
  - "**Đầu ra:** $g(S_k(D^*))$, $D^*$ là $D$ đã chuẩn hóa."
  - "Vòng lặp chạy $w^*=\max(0,\ell^*-k+1)$ lần; 0 lần khi $\ell^*<k$."

Cột trái:

```
CHUẨN-HÓA-KHOẢNG-TRẮNG(D)
  đọc D từ trái sang phải;
  thay mỗi dãy ký tự trắng
    liên tiếp bằng một dấu cách
  trả D*
```

Cột phải:

```
TẠO-TẬP-MÃ(D, k, g)
  ▷ chuẩn hóa
  D* ← CHUẨN-HÓA-KHOẢNG-TRẮNG(D)
  ℓ* ← số ký tự của D*
  S ← bảng băm rỗng ▷ khởi tạo
  với j = 0, 1, …, ℓ* − k:
    q ← D*[j : j+k] ▷ cắt cửa sổ
    v ← g(q) ▷ băm
    ▷ tra và chèn
    nếu v ∉ S: chèn v vào S
  trả S ▷ trả tập
```

- **Ghi chú diễn giả:** hai cột là hai `<pre>` trong `div.ex-grid2`. So với TẠO-TẬP-SHINGLE chỉ thêm bước *chuẩn hóa* (hai dòng) và dòng *băm*; các dòng $D^*$, $\ell^*$, $v\leftarrow g(q)$ và *chèn $v$* tô nền nhạt, khớp nhãn "mới" của H7. Điểm cài đặt ở trang sau. Nguồn: ghi chú Bài 05, Thuật toán 05.8, §3.2; `shingle.py` (`chuan_hoa_khoang_trang`, `tao_tap_ma`).
- **Quyết định:** thêm; listing 5 và 11 dòng, mỗi dòng ≤ 34 ký tự (vòng 3). **Số đếm:** 27. **note-topic-id:** `lec-05-topic-11`. **Mục tiêu:** 2.

#### `lec05-s03-05` — Ví dụ: tập mã của `ab␣␣↵ab` ▶

- **Mạch / bước:** 3, chạy tay ngay sau listing; câu hỏi của mạch 3; ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy TẠO-TẬP-MÃ và thấy chuẩn hóa sửa Jaccard.
- **Việc của sinh viên:** tính mã của bốn cửa sổ và tập cuối.
- **Loại NT30:** trạng thái (H8, hình chồng lớp; mỗi lớp một bước).
- **Nguồn:** Ví dụ 05.6.
- **Mặt trang:** `data-handrun=true`.
  - "$k=2$, $g(xy)=4\,\mathrm{idx}(x)+\mathrm{idx}(y)$."
  - "**Câu hỏi:** sau chuẩn hóa, Jaccard của hai bản là bao nhiêu?"
  - "**Lời giải:** $\{1,6,8\}$, như `ab␣ab`: Jaccard $1$; chưa chuẩn hóa $\{1,6,10,11,12\}$: $1/3$."
- **Hình:** `ma-chay-tay-slide.svg` (H8), `figure.handrun-stack`: lớp 0 là chuỗi `ab␣␣↵ab` và lưới $4\times4$ của $g$: hàng là ký tự đầu, cột là ký tự sau, cùng thứ tự a, b, `␣`, `↵`; ô ghi mã 0–15 theo hàng (a: 0, 1, 2, 3; b: 4, 5, 6, 7; `␣`: 8, 9, 10, 11; `↵`: 12, 13, 14, 15), nhãn "16 mã khác nhau"; lớp 1 (*chuẩn hóa*) mũi tên dưới từng ký tự "giữ" ở a, b và ký tự trắng đầu, "bỏ" ở hai ký tự trắng sau, ghi $D^*=$ `ab␣ab`, ô 10, 11, 12 của lưới tô xám, nhãn "chưa chuẩn hóa"; lớp 2–5 (*cắt cửa sổ*, *băm*, *tra và chèn*, $j=0..3$) thêm khung cửa sổ và viền đậm ô 1, 6, 8, 1 của lưới, nhãn `ab`: $4\cdot0+1=1$; `b␣`: $4\cdot1+2=6$; `␣a`: $4\cdot2+0=8$; `ab`: $1$, "đã có"; hộp $S$ lớn dần tới $\{1,6,8\}$.
- **Fragment:** năm lớp hình, rồi dòng "Lời giải:".
- **Ghi chú diễn giả:** $g$ đơn ánh trên các chuỗi hai ký tự của bảng chữ bốn ký tự này. Không chuẩn hóa, chuỗi cho năm mã $\{1,6,10,11,12\}$, gồm mã của `␣␣`, `␣↵`, `↵a`. Nhầm lẫn thường gặp: trả $1/3$, quên rằng bước chuẩn hóa chạy trước vòng lặp. Lời gọi `tao_tap_ma` của gói với hàm $g$ này trả `{1, 6, 8}`. Nguồn: ghi chú Bài 05, Ví dụ 05.6.
- **Quyết định:** thêm. **Số đếm:** 26. **note-topic-id:** `lec-05-topic-11`. **Mục tiêu:** 2.

#### `lec05-s03-06` — Cài đặt: chuẩn hóa trước khi cắt

- **Mạch / bước:** 3, bước 7 (cài đặt); thêm ở vòng 2 bằng chỗ của trang gộp.
- **Mục đích:** hai điểm khi cài TẠO-TẬP-MÃ: thứ tự chuẩn hóa và cắt, hàm $g$ cố định.
- **Việc của sinh viên:** chỉ trên hình chuỗi nào không phải 2-shingle của $D^*$.
- **Loại NT30:** so sánh (H27, hai hàng).
- **Nguồn:** §3.2 (đoạn cài đặt), câu tự kiểm tra 2 của §3.3; `shingle.py`.
- **Mặt trang:**
  - "**Lưu ý:** chuẩn hóa trước khi cắt cửa sổ."
  - "$g$ cố định cho cả kho, như CRC32: cùng chuỗi, cùng mã ở mọi lần chạy."
- **Hình:** `thu-tu-chuan-hoa-slide.svg` (H27), hai hàng cùng chuỗi `ab␣␣↵ab`, $k=2$: hàng trên nhãn "chuẩn hóa rồi cắt": $D^*=$ `ab␣ab`, bốn cửa sổ `ab`, `b␣`, `␣a`, `ab`, hộp kết quả $\{1,6,8\}$; hàng dưới nhãn "cắt rồi chuẩn hóa": sáu cửa sổ `ab`, `b␣`, `␣␣`, `␣↵`, `↵a`, `ab`, mũi tên dưới ba cửa sổ giữa thành `␣`, `␣`, `␣a`; ô `␣` viền đỏ đậm, nhãn "chỉ một ký tự"; hộp kết quả {`ab`, `b␣`, `␣`, `␣a`}, nhãn "thừa `␣`", "Jaccard 3/4" so với hàng trên (vòng 3); bên phải nhãn "CRC32 cố định" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** cắt trước rồi chuẩn hóa từng cửa sổ, ba cửa sổ `␣␣`, `␣↵`, `↵a` thành `␣`, `␣`, `␣a`; tập có thêm chuỗi `␣` một ký tự, không phải 2-shingle của $D^*$. Biểu thức chính quy `re.sub(r"\s+", " ", D)` thay mọi dãy ký tự trắng trong một lượt đọc. Với $g$ có thể dùng CRC32 của chuỗi mã UTF-8, cho cùng giá trị ở mọi lần chạy; CRC32 là hàm cố định, không được chọn ngẫu nhiên, nên phần (b) của mệnh đề trùng mã không áp dụng cho nó. Nguồn: ghi chú Bài 05, §3.2, câu tự kiểm tra 2 của §3.3; `shingle.py` (`chuan_hoa_khoang_trang`, `tao_tap_ma`).
- **Quyết định:** thêm (vòng 2, mạch 3 đề xuất 5). **Số đếm:** 25. **note-topic-id:** `lec-05-topic-11`. **Mục tiêu:** 2.

#### `lec05-s03-07` — Trùng mã đổi Jaccard

- **Mạch / bước:** 3, bước 8 (đánh giá: phản ví dụ trước mệnh đề).
- **Mục đích:** cho thấy mã không đơn ánh làm sai Jaccard.
- **Việc của sinh viên:** tính Jaccard trước và sau khi băm.
- **Loại NT30:** cấu trúc (H25).
- **Nguồn:** Ví dụ 05.7, Mệnh đề 05.9(a).
- **Mặt trang:**
  - "$S=\{\texttt{ab},\texttt{bc},\texttt{cd}\}$, $T=\{\texttt{ab}\}$: $\mathrm{SIM}=1/3$; sau băm $1/2$."
  - "**Mệnh đề.** Nếu $g$ đơn ánh trên $S\cup T$ thì $\mathrm{SIM}(g(S),g(T))=\mathrm{SIM}(S,T)$."
  - "Đơn ánh: giao, hợp giữ số phần tử."
- **Hình:** `trung-ma-slide.svg` (H25): cột trái ba shingle `ab` (nhãn "$S$, $T$"), `bc` ("chỉ $S$"), `cd` ("chỉ $S$"); cột phải hai mã 0, 1; mũi tên `ab`→0, `bc`→0 viền đậm, nhãn "trùng"; `cd`→1; dưới hai thanh "trước: $1/3$", "sau: $1/2$", nhãn "hợp mất một", "đổi $1/6$"; bên phải cột đối chứng cùng $S$, $T$ với `ab`→0, `bc`→1, `cd`→2, hai thanh "trước: $1/3$", "sau: $1/3$", nhãn "giữ nguyên" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** đơn ánh nghĩa là mỗi mã ứng với nhiều nhất một shingle. Hai shingle chỉ thuộc $S$ trùng mã, nên hợp mất một phần tử và Jaccard tăng từ $1/3$ lên $1/2$. Khi $g$ đơn ánh trên $S\cup T$, một mã thuộc cả hai tập mã khi và chỉ khi shingle duy nhất có mã đó thuộc cả $S$ và $T$; $g$ là song ánh từ giao lên giao và từ hợp lên hợp. Trùng mã giữa một shingle của $S$ và một của $T$ làm Jaccard tăng từ $0$, như câu (c) của Bài tập 05.2. Nguồn: ghi chú Bài 05, Ví dụ 05.7, Mệnh đề 05.9(a).
- **Quyết định:** sửa: hình H25 thay dòng $g(\cdot)$ (vòng 1, mạch 3 (C)); dòng lý do đơn ánh. **Số đếm:** 24. **note-topic-id:** `lec-05-topic-12`. **Mục tiêu:** 2.

#### `lec05-s03-08` — Tính chất: số cặp trùng mã kỳ vọng

- **Mạch / bước:** 3, bước 8 (đánh giá: Mệnh đề 05.9(b)).
- **Mục đích:** đo số lần trùng mã ở quy mô thật.
- **Việc của sinh viên:** thay $\lvert S\cup T\rvert=99\,984$, $B=2^{32}$.
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** Mệnh đề 05.9(b), đoạn sau chứng minh.
- **Mặt trang:**
  - "**Mệnh đề.** Nếu mỗi cặp shingle khác nhau trùng mã với xác suất $\le1/B$ thì"
  - công thức hiển thị: $\mathbb E[N]\le\underbrace{\binom{u}{2}}_{(1)}\cdot\underbrace{\frac1B}_{(2)},\qquad u=\lvert S\cup T\rvert$
  - `.formula-legend`: "$N$: tổng chỉ báo trùng của từng cặp; (1) số cặp; (2) xác suất trùng."
  - "$u\le2\cdot49\,992$, $B=2^{32}$: $\mathbb E[N]\le1{,}16$."
  - "**Trực quan.** Khoảng một lần trùng."
- **Ghi chú diễn giả:** mỗi cặp không thứ tự gồm hai shingle khác nhau cho một biến chỉ báo có kỳ vọng không quá $1/B$; tuyến tính của kỳ vọng cộng $\binom{\lvert S\cup T\rvert}2$ chỉ báo. Hai tài liệu $50\,000$ ký tự với $k=9$ có hợp không quá $2\cdot49\,992$ phần tử. Mỗi lần trùng đổi giao và hợp nhiều nhất một phần tử trên hợp khoảng $10^5$ phần tử; với ba shingle `ab`, `bc`, `cd`, hợp chỉ có ba phần tử nên Jaccard đổi $1/6$. Giả thiết xác suất $\le1/B$ chỉ có nghĩa khi $g$ được chọn ngẫu nhiên; CRC32 cố định (trang cài đặt) không thỏa nó. Ý tưởng chứng minh nằm ở chú giải: $N$ là tổng các chỉ báo, kỳ vọng của tổng là tổng các kỳ vọng. Khoảng một lần trùng trên hợp cỡ $10^5$ đổi Jaccard cỡ $1/u\approx10^{-5}$. Nguồn: ghi chú Bài 05, Mệnh đề 05.9(b), §3.3.
- **Quyết định:** thêm. **Số đếm:** 39. **note-topic-id:** `lec-05-topic-12`. **Mục tiêu:** 2.

#### `lec05-s03-09` — Chi phí: TẠO-TẬP-MÃ

- **Mạch / bước:** 3, bước 8 (đánh giá: chi phí) và giới hạn mở mạch 4.
- **Mục đích:** so bộ nhớ tập mã với tập shingle; nêu chi phí so một cặp.
- **Việc của sinh viên:** tính $4w$ cho $\ell=50\,000$, $k=9$.
- **Loại NT30:** bảng chi phí.
- **Nguồn:** bảng chi phí Thuật toán 05.8, đoạn "Chi phí" §3.3, câu cuối §3.
- **Mặt trang:**
  - "**Mô hình:** như TẠO-TẬP-SHINGLE."
  - bảng `Bước | Số lần | Chi phí`: *chuẩn hóa* | 1 | $\ell$; *cắt cửa sổ*, *băm* | $w^*$ | $O(k)$; *tra và chèn* | $w^*$ | $O(1)$
  - "Kỳ vọng $O(\ell+w^*k)$; bộ nhớ $\le4w$ byte: $199\,968$ thay $9\cdot49\,992=449\,928$."
  - "So hai tập mã vẫn tới $10^5$ phép so; cả kho $5\cdot10^{16}$."
- **Ghi chú diễn giả:** số liệu với $\ell=50\,000$, $k=9$: $4\cdot49\,992=199\,968$ byte, so với tập shingle của mạch 2. So hai tập mã bằng thủ tục trộn vẫn tốn tới $10^5$ phép so một cặp, và kho một triệu tài liệu cần khoảng $5\cdot10^{16}$ phép so; giới hạn đó mở mạch 4. Trong thực hành, MOSS chỉ giữ một phần mã làm dấu vân tay (fingerprint), mã nhỏ nhất trong mỗi đoạn mã liên tiếp (winnowing; Schleimer, Wilkerson, Aiken 2003, §1, §4); tỷ lệ mã chung trên tập con đó không còn là Jaccard. Nguồn: ghi chú Bài 05, Thuật toán 05.8, §3.3, Nhận xét 05.10.
- **Quyết định:** thêm. **Số đếm:** 40. **note-topic-id:** `lec-05-topic-12`. **Mục tiêu:** 2, 6.

#### `lec05-s03-10` — Bài tập: độ dài shingle và trùng mã

- **Mạch / bước:** 3, bước 10 (bài tập).
- **Mục đích:** áp dụng quy tắc $20^k$ và đếm byte.
- **Việc của sinh viên:** so lũy thừa và đếm cửa sổ.
- **Loại NT30:** chữ, mỗi dòng một phép tính.
- **Nguồn:** Bài tập 05.2 (a), (b).
- **Mặt trang:**
  - "**Câu hỏi:** (a) $k$ nhỏ nhất với $20^k>2^{32}$; (c) $S=\{\texttt{ab},\texttt{bc}\}$, $T=\{\texttt{cd},\texttt{de}\}$: $g$ nào cho Jaccard $1/3$?"
  - "**Lời giải:** (a) $20^7<2^{32}$, $2^{32}<20^8$: $k=8$."
  - "(c) `ab`, `cd` cùng mã: $\{0,1\}$, $\{0,2\}$."
- **Ghi chú diễn giả:** câu (a): $20^7=1{,}28\cdot10^9$, $2^{32}\approx4{,}29\cdot10^9$, $20^8=2{,}56\cdot10^{10}$. Câu (c): $S$, $T$ rời nhau, Jaccard $0$; một lần trùng mã giữa một shingle của mỗi tập tạo một phần tử chung và hợp còn ba mã. Câu (b) giao về nhà: thư $2\,000$ ký tự, $k=5$ cho $2\,000-5+1=1\,996$ cửa sổ, tới $4\cdot1\,996=7\,984$ byte. Nguồn: ghi chú Bài 05, Bài tập 05.2.
- **Quyết định:** thêm. **Số đếm:** 29. **note-topic-id:** `lec-05-topic-12`. **Mục tiêu:** 2.

### Mạch 4 — Ước lượng Jaccard: chữ ký MinHash

#### `lec05-s04-00` — Ước lượng Jaccard: chữ ký MinHash

- **Vị trí:** điểm vào mạch 4, `section.strand-title`, `id="mach-4"`.
- **Mặt trang:**
  - số "4."; tên mạch
  - lead: "Chữ ký $n$ số thay tập mã: so một cặp tốn $n$ thay $10^5$ phép so, tỷ lệ tọa độ trùng ước lượng Jaccard." (25 âm tiết)
  - keys: "ma trận đặc trưng · ba loại hàng · MinHash · chữ ký · sai số theo $n$"
- **Ghi chú diễn giả:** mạch 3 cho tập mã $199\,968$ byte, nhưng so mọi cặp tập mã của kho một triệu tài liệu vẫn tốn khoảng $5\cdot10^{16}$ phép so. Mạch này lập chữ ký $n$ thành phần bằng $n$ hoán vị, chứng minh xác suất trùng một tọa độ bằng Jaccard và đo sai số theo $n$. Lưu $n$ hoán vị của $2^{32}$ mã tốn $4{,}4\cdot10^{12}$ byte, và giới hạn đó mở mạch 5. Nguồn: ghi chú Bài 05, §4.
- **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-05-topic-13`. **Mục tiêu:** 3, 4.

#### `lec05-s04-01` — Ma trận đặc trưng của bốn tập

- **Mạch / bước:** 4, bước 4 (tính chất: định nghĩa đối tượng).
- **Mục đích:** biểu diễn $C$ tập thành ma trận 0–1 thưa, đọc theo hàng.
- **Việc của sinh viên:** đếm ô 1 của cột $S_3$ và so với nhãn quy mô (vòng 3: cột $K(r)$ của H9 đã in sẵn kết quả).
- **Loại NT30:** cấu trúc (H9).
- **Nguồn:** Ví dụ 05.8, Định nghĩa 05.11 và bảng sau nó.
- **Mặt trang:**
  - "**Định nghĩa.** Ma trận đặc trưng (characteristic matrix): $M(r,c)=1$ khi phần tử $r$ thuộc $S_c$; $L$ là số ô 1."
  - "$K(r)$: các cột có ô 1 ở hàng $r$."
- **Hình:** `ma-tran-dac-trung-slide.svg` (H9): bảng năm hàng $r=0..4$ (phần tử a..e) × bốn cột $S_1..S_4$, ô 1 tô nền; cột phải ghi $K(r)$: $\{1,4\}$, $\{3\}$, $\{2,4\}$, $\{1,3,4\}$, $\{3\}$; nhãn dưới "20 ô, 9 ô 1"; hai nhãn quy mô bên phải "kho: $2^{32}$ hàng", "cột: $\le49\,992$ ô 1"; nhãn lề "$R=5$ hàng", "$U$: a … e", mũi tên dọc nhãn "lưu theo hàng" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** bốn tập $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$ là ví dụ chung của mạch 4 và mạch 5 (MMDS Hình 3.2). Mã hàng đếm từ 0. Với kho tài liệu, $U$ là $2^{32}$ mã và mỗi cột có tới $49\,992$ ô 1, nên $M$ rất thưa và chỉ lưu được theo hàng, tổng độ dài các danh sách $K(r)$ là $L$. Jaccard của sáu cặp: $0$, $1/4$, $2/3$, $0$, $1/3$, $1/5$ (Ví dụ 05.8). Nguồn: ghi chú Bài 05, Ví dụ 05.8, Định nghĩa 05.11.
- **Quyết định:** thêm. **Số đếm:** 29. **note-topic-id:** `lec-05-topic-14`. **Mục tiêu:** 3.

#### `lec05-s04-02` — Ba loại hàng của một cặp cột

- **Mạch / bước:** 4, bước 4 (tính chất: $\mathrm{SIM}=x/(x+y)$).
- **Mục đích:** viết Jaccard theo số hàng mỗi loại, công thức trung tâm thứ nhất của mạch.
- **Việc của sinh viên:** đọc ba loại hàng của $S_1$, $S_4$ trên hình, rồi phân loại năm hàng của cặp $S_1$, $S_3$ ($x=1$, $y=3$, $1/4$; dùng lại ở hàng $1/(1+3)$ của trang so ước lượng).
- **Loại NT30:** cấu trúc (H10) và công thức có chú giải.
- **Nguồn:** §4.1 (ba loại hàng), Ví dụ 05.9.
- **Mặt trang:**
  - công thức hiển thị: $\mathrm{SIM}(S,T)=\dfrac{\tA{x}}{\tA{x}+\tB{y}}$
  - `.formula-legend`: "$x=\lvert S\cap T\rvert$: hàng X; $y$: hàng Y, đúng một ô 1."
  - "$S_1,S_4$: $x=2$, $y=1$: $2/3$."
  - "**Trực quan.** Hàng bốc đều từ hợp rơi vào X với xác suất $x/(x+y)$."
- **Hình:** `ba-loai-hang-slide.svg` (H10): bốn cột $S_1..S_4$ của năm hàng, cột $S_1$, $S_4$ khung đậm, cột $S_2$, $S_3$ nhạt (vòng 3: sinh viên phân loại cặp $S_1,S_3$ trên cùng hình); nhãn hàng "X" trên a, d (viền màu `\tA`), "Y" trên c (viền màu `\tB`), "Z" trên b, e (xám); ngoặc trên a, c, d nhãn "hợp: $x+y$", nhãn "Z: không tính" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** hàng Z là hàng có hai ô 0. $\lvert S\cap T\rvert=x$, $\lvert S\cup T\rvert=x+y$. Phần tử ngoài cả hai tập không vào giao, cũng không vào hợp; chứng minh xác suất trùng của mạch này dùng đúng điều đó. Nguồn: ghi chú Bài 05, §4.1, Ví dụ 05.9.
- **Quyết định:** thêm. **Số đếm:** 28. **note-topic-id:** `lec-05-topic-14`. **Mục tiêu:** 3, 4.

#### `lec05-s04-03` — Ý tưởng: phần tử đứng đầu theo một thứ tự

- **Mạch / bước:** 4, bước 5 (ý tưởng).
- **Mục đích:** nêu ý tưởng MinHash trên một thứ tự cụ thể.
- **Việc của sinh viên:** tìm phần tử đầu của hợp cho cặp $S_2,S_4$ theo $(\mathrm b,\mathrm e,\mathrm a,\mathrm d,\mathrm c)$ (a, loại Y, khác).
- **Loại NT30:** quá trình (H11).
- **Nguồn:** đoạn mở §4.2, Ví dụ 05.10, hình `minhash-hoan-vi.svg`.
- **Mặt trang:**
  - "Sắp $U$ theo thứ tự ngẫu nhiên, mỗi tập ghi phần tử đầu."
  - "Hai tập trùng khi phần tử đầu của hợp là hàng X."
- **Hình:** `minhash-hoan-vi-slide.svg` (H11): thứ tự $(\mathrm b,\mathrm e,\mathrm a,\mathrm d,\mathrm c)$ thành năm cột, trên đầu mỗi cột số hạng 1..5, nhãn "hạng"; bốn hàng $S_1..S_4$ chấm ở phần tử thuộc tập; chấm đầu tiên mỗi hàng viền đậm, nhãn "a", "c", "b", "a"; dải nhãn trên đầu cột cho cặp $S_1,S_4$: b, e "Z: bỏ qua", a "X" (viền `\tA`), mũi tên xuống hai chấm a nhãn "cùng a: trùng"; dải thứ hai cho cặp $S_3,S_4$: b "Y" (viền `\tB`), nhãn "b đầu: khác"; cạnh dải cặp $S_1,S_4$ nhãn "đầu hợp: bốc đều" (vòng 3); nhãn góc "thứ tự ví dụ" (không phải $\pi_1$, $\pi_2$ của chạy tay); dòng khẳng định "$S_1$, $S_4$ cùng a".
- **Ghi chú diễn giả:** với cặp $S_1$, $S_4$, b và e là hàng loại Z và bị bỏ qua; a là hàng loại X đứng trước hàng loại Y duy nhất c. Chữ ký lặp phép chọn này với $n$ thứ tự độc lập; tỷ lệ thứ tự cho hai tập cùng phần tử đầu là ước lượng. Nguồn: ghi chú Bài 05, §4.2, Ví dụ 05.10.
- **Quyết định:** thêm. **Số đếm:** 25. **note-topic-id:** `lec-05-topic-15`. **Mục tiêu:** 3.

#### `lec05-s04-04` — Định nghĩa: MinHash và chữ ký

- **Mạch / bước:** 4, bước 5 (hình thức hóa ý tưởng).
- **Mục đích:** định nghĩa $h_\pi$, $\sigma(S)$, $\widehat s$.
- **Việc của sinh viên:** với $n=3$, nêu các giá trị $\widehat s$ có thể nhận (kiểm ở câu (c) của bài tập cuối mạch).
- **Loại NT30:** chữ và công thức.
- **Nguồn:** Định nghĩa 05.12, 05.13 và đoạn sau.
- **Mặt trang:**
  - "**Định nghĩa.** Theo hoán vị (permutation) $\pi$:"
  - công thức hiển thị: $h_\pi(S)=\operatorname*{arg\,min}_{u\in S}\operatorname{rank}_\pi(u),\qquad h_\pi(\varnothing)=+\infty$
  - "$\operatorname{rank}_\pi(u)$: vị trí của $u$ trong dãy $\pi$."
  - "Một hoán vị chỉ cho trùng hay khác; $n$ hoán vị cho tỷ lệ:"
  - công thức hiển thị: $\sigma(S)=(h_{\pi_1}(S),\ldots,h_{\pi_n}(S)),\qquad\widehat s(S,T)=\dfrac1{\tD{n}}\sum_{i=1}^{\tD{n}}\underbrace{\mathbf 1\bigl[h_{\pi_i}(S)=h_{\pi_i}(T)\bigr]}_{(1)}$
  - `.formula-legend`: "(1) 1 khi tọa độ $i$ trùng; $n=2$: $\widehat s\in\{0,1/2,1\}$."
- **Ghi chú diễn giả:** MinHash là phần tử có hạng nhỏ nhất; hạng của $u$ là vị trí của nó trong dãy $\pi$. Ghi phần tử hay ghi hạng cho cùng kết quả so. Ma trận chữ ký có cột $c$ là $\sigma(S_c)$. Hai chữ ký $(\mathrm a,\mathrm b)$, $(\mathrm b,\mathrm a)$ có cùng tập giá trị nhưng tọa độ $i$ chỉ so hai kết quả của cùng hoán vị $\pi_i$. Nguồn: ghi chú Bài 05, Định nghĩa 05.12, 05.13.
- **Quyết định:** thêm. **Số đếm:** 38. **note-topic-id:** `lec-05-topic-15`. **Mục tiêu:** 3.

#### `lec05-s04-05` — Thuật toán: CHỮ-KÝ-HOÁN-VỊ

- **Mạch / bước:** 4, bước 6 (listing).
- **Mục đích:** mã giả đầy đủ, ba thủ tục.
- **Việc của sinh viên:** chỉ thủ tục nào duyệt hoán vị, thủ tục nào so chữ ký.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 05.14.
- **Mặt trang:**
  - "**Đầu vào:** $C$ tập trên $U$, $\lvert U\rvert=R$; $n$ hoán vị lưu tường minh."
  - "**Đầu ra:** ma trận chữ ký $n\times C$; $\widehat s$ một cặp."
  - "**Bất biến:** $\pi_1,\ldots,\pi_{j-1}\notin S$, giữ vì chỉ đi tiếp khi $u\notin S$; nên $u$ trả về đứng đầu $S$."

Cột trái:

```
MINHASH(S, π)
  với j = 1, …, R:
    u ← πⱼ ▷ duyệt theo thứ tự
    nếu u ∈ S: trả u ▷ phần tử đầu
  trả +∞

CHỮ-KÝ-HOÁN-VỊ(S₁…S_C, π₁…πₙ)
  với c = 1..C và i = 1..n:
    ▷ ghi chữ ký
    σ[c][i] ← MINHASH(S_c, πᵢ)
  trả ma trận cột σ[1], …, σ[C]
```

Cột phải:

```
ƯỚC-LƯỢNG-JACCARD(σ(S), σ(T))
  ▷ đếm trùng
  đếm các i có σ(S)ᵢ = σ(T)ᵢ
  trả số đếm được / n
```

- **Ghi chú diễn giả:** cột trái 10 dòng, cột phải 5 dòng (`div.ex-grid2`). Giả thiết: kiểm tra $u\in S$ tốn $O(1)$. Bất biến giữ vì MINHASH chỉ đi tiếp khi phần tử vừa xét không thuộc $S$; khi trả $u$, mọi phần tử hạng nhỏ hơn đều ngoài $S$, nên $u$ có hạng nhỏ nhất trong $S$. Tập nhiều phần tử thường dừng sớm; tập ít phần tử có thể duyệt gần hết $\pi$. Thuật toán cho đúng đầu ra của bài toán 2 nhưng đọc theo tập và lưu $n$ hoán vị, nên chưa đạt giới hạn tài nguyên của bài toán. Nguồn: ghi chú Bài 05, Thuật toán 05.14.
- **Quyết định:** thêm; vòng 3: cột theo luồng gọi (MINHASH rồi CHỮ-KÝ-HOÁN-VỊ bên trái, 11 dòng; ƯỚC-LƯỢNG-JACCARD bên phải, 4 dòng), mỗi dòng ≤ 34 ký tự; bất biến nêu cách giữ. **Số đếm:** 40. **note-topic-id:** `lec-05-topic-15`. **Mục tiêu:** 3.

#### `lec05-s04-06` — Ví dụ: chữ ký của bốn tập ▶

- **Mạch / bước:** 4, chạy tay ngay sau listing (phần *duyệt theo thứ tự*, *ghi chữ ký*); ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy MINHASH tám lần.
- **Việc của sinh viên:** duyệt mỗi hoán vị đến phần tử đầu tiên thuộc tập.
- **Loại NT30:** trạng thái (hình chồng lớp H29; vòng 3 thay bảng vết, cùng ngôn ngữ hình với H11).
- **Nguồn:** Ví dụ 05.11, bảng thứ nhất.
- **Mặt trang:** `data-handrun=true`.
  - "$\pi_1=(\mathrm e,\mathrm a,\mathrm b,\mathrm c,\mathrm d)$, $\pi_2=(\mathrm d,\mathrm a,\mathrm c,\mathrm e,\mathrm b)$; nền nhạt: phần tử MINHASH đã kiểm tra."
  - "*Ghi chữ ký:* $\sigma(S_1)=(\mathrm a,\mathrm d)$, $\sigma(S_2)=(\mathrm c,\mathrm c)$, $\sigma(S_3)=(\mathrm e,\mathrm d)$, $\sigma(S_4)=(\mathrm a,\mathrm d)$; 15 phép kiểm tra."
- **Hình:** `minhash-chay-tay-slide.svg` + `minhash-chay-tay-run-1..5.svg` (H29), `figure.handrun-stack`: lớp 0 hai dải chồng nhau, dải "$\pi_1$" năm cột e, a, b, c, d và dải "$\pi_2$" năm cột d, a, c, e, b, số hạng 1..5 trên mỗi cột; bốn hàng $S_1..S_4$, chấm ở phần tử thuộc tập; lớp 1–4 mỗi lớp một tập (hai lời gọi MINHASH, *duyệt theo thứ tự*): nền nhạt phủ các ô đã quét tới chấm đầu tiên, chấm đầu viền đậm, nhãn số ô đã kiểm tra "2 + 1" ($S_1$), "4 + 3" ($S_2$, thêm nhãn "tập nhỏ: quét dài"), "1 + 1" ($S_3$), "2 + 1" ($S_4$); lớp 5 (*ghi chữ ký*) ma trận chữ ký $2\times4$ bên phải, hàng $\pi_1$: a, c, e, a; hàng $\pi_2$: d, c, d, d; nhãn "15 kiểm tra", "đầu ra $n\times C$" (mỗi nhãn ≤ 5 âm tiết).
- **Fragment:** lớp 1–4 lần lượt, rồi lớp 5 cùng dòng *ghi chữ ký*.
- **Ghi chú diễn giả:** tổng cộng 15 phép kiểm tra thuộc tập: 2 + 1 cho $S_1$, 4 + 3 cho $S_2$, 1 + 1 cho $S_3$, 2 + 1 cho $S_4$. $S_2$ chỉ có một phần tử nên duyệt lâu nhất. Lời gọi `chu_ky_hoan_vi` của gói trả đúng bốn chữ ký này. Nguồn: ghi chú Bài 05, Ví dụ 05.11.
- **Quyết định:** thêm. **Số đếm:** 21. **note-topic-id:** `lec-05-topic-15`. **Mục tiêu:** 3.

#### `lec05-s04-07` — Ví dụ: chữ ký của bốn tập ▶

- **Mạch / bước:** 4, chạy tay (phần *đếm trùng*); câu hỏi của mạch 4.
- **Mục đích:** so ước lượng hai hoán vị với Jaccard thật.
- **Việc của sinh viên:** đếm tọa độ trùng của bốn cặp.
- **Loại NT30:** trạng thái (bảng).
- **Nguồn:** Ví dụ 05.11, bảng thứ hai và đoạn sau.
- **Mặt trang:** `data-handrun=true`.
  - "**Câu hỏi:** $\widehat s(S_1,S_4)$: (A) $2/3$, (B) $1/2$, (C) $1$?"
  - bảng `Cặp | Tọa độ trùng | ŝ | SIM`:
    - $S_1,S_4$ | cả hai | $1$ | $2/(2+1)$
    - $S_1,S_3$ | tọa độ 2 | $1/2$ | $1/(1+3)$
    - $S_3,S_4$ | tọa độ 2 | $1/2$ | $1/(1+4)$
    - $S_2,S_4$ | không | $0$ | $1/(1+2)$
  - "**Lời giải:** (C); $\widehat s\in\{0,1/2,1\}$ không chứa $2/3$."
- **Fragment:** bốn hàng bảng lần lượt (*đếm trùng*), rồi dòng "Lời giải:".
- **Ghi chú diễn giả:** với hai hoán vị, $\widehat s$ không bằng được $2/3$. (A) nhầm ước lượng với giá trị thật; (B) đếm một tọa độ. Hai cặp còn lại $S_1,S_2$ và $S_2,S_3$ rời nhau, $\widehat s=0=\mathrm{SIM}$: hai tập rời nhau, không cùng rỗng, không bao giờ cho cùng MinHash. Sai lệch lớn ở các cặp khác là do $n=2$; mạch này đo sai lệch đó theo $n$. Nguồn: ghi chú Bài 05, Ví dụ 05.11.
- **Quyết định:** thêm. **Số đếm:** 29. **note-topic-id:** `lec-05-topic-15`. **Mục tiêu:** 3.

#### `lec05-s04-08` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** 4, bước 7 (cài đặt).
- **Mục đích:** ba điểm khi cài ba thủ tục bằng Python, không mã.
- **Việc của sinh viên:** giải thích vì sao $(\mathrm a,\mathrm b)$ và $(\mathrm b,\mathrm a)$ cho $\widehat s=0$.
- **Loại NT30:** bảng.
- **Nguồn:** §4.2 (đoạn cài đặt); `minhash.py`.
- **Mặt trang:**
  - bảng `Đối tượng | Cách lưu`: hoán vị | danh sách các phần tử; $+\infty$ | `math.inf`; tập | `set`, kiểm tra $O(1)$ kỳ vọng; *đếm trùng* | ghép theo chỉ số: $(\mathrm a,\mathrm b)$, $(\mathrm b,\mathrm a)$ cho $\widehat s=0$; $n$ hoán vị | sinh độc lập
- **Ghi chú diễn giả:** đếm trùng ghép hai chữ ký theo chỉ số: $(\mathrm a,\mathrm b)$ và $(\mathrm b,\mathrm a)$ có cùng tập giá trị nhưng khác ở cả hai tọa độ, vì tọa độ $i$ chỉ so hai kết quả của cùng $\pi_i$. $n$ hoán vị được sinh độc lập, không dùng lại một hoán vị. `minhash`, `chu_ky_hoan_vi`, `uoc_luong_jaccard` của gói cài ba thủ tục; `uoc_luong_jaccard` trên chữ ký của $S_1$, $S_4$ trả `1.0`. Thư viện datasketch từ phiên bản 2.0.0 không lưu hoán vị mà dùng song ánh $(\alpha_ih'+\beta_i)\bmod2^{32}$ với $\alpha_i$ lẻ trên mã băm đã trộn $h'$; họ hàm này không cảm sinh hoán vị đều (datasketch, "MinHash"). Nguồn: ghi chú Bài 05, §4.2, Nhận xét 05.21.
- **Quyết định:** thêm. **Số đếm:** 30. **note-topic-id:** `lec-05-topic-15`. **Mục tiêu:** 3.

#### `lec05-s04-09` — Định lý: xác suất trùng bằng Jaccard

- **Mạch / bước:** 4, bước 8 (đánh giá: tính đúng của ước lượng một tọa độ).
- **Mục đích:** phát biểu Định lý 05.16 với hai giả thiết.
- **Việc của sinh viên:** đọc ba khả năng phần tử đứng đầu hợp trên hình.
- **Loại NT30:** cấu trúc (H12) và công thức có chú giải.
- **Nguồn:** Định lý 05.16, Ví dụ 05.12, hình `phan-tu-dau-hop.svg`, `mot-phep-thu.svg`.
- **Mặt trang:**
  - "**Định lý.** Nếu $\pi$ chọn đều trong $R!$ hoán vị, $S\cup T\ne\varnothing$, thì"
  - công thức hiển thị: $\Pr\bigl[\underbrace{h_\pi(S)=h_\pi(T)}_{(1)}\bigr]=\underbrace{\mathrm{SIM}(S,T)}_{(2)}$
  - `.formula-legend`: "(1) MinHash trùng; (2) Jaccard."
  - "**Trực quan.** Mỗi phần tử hợp đứng đầu như nhau; X chiếm $x/(x+y)$."
- **Hình:** `phan-tu-dau-hop-slide.svg` (H12): hợp $\{\mathrm a,\mathrm c,\mathrm d\}$ của $S_1$, $S_4$; ba nhánh "a đứng đầu" (X, "trùng", viền `\tA`), "d đứng đầu" (X, "trùng", viền `\tA`), "c đứng đầu" (Y, "khác", viền `\tB`), màu đúng nghĩa X, Y của trang ba loại hàng; mỗi nhánh nhãn "40 hoán vị"; mũi tên hai chiều giữa nhánh a và nhánh c, nhãn "đổi chỗ a, c"; hộp xám "b, e: không tính"; dòng khẳng định "$80/120=2/3$".
- **Ghi chú diễn giả:** "chọn đều" nghĩa là mỗi hoán vị trong $R!$ hoán vị có cùng xác suất $1/R!$. Đếm của Ví dụ 05.12: chọn 3 trong 5 vị trí cho a, c, d ($\binom53=10$ cách), xếp chúng sao cho a hoặc d trước (4 trong 6 cách), xếp b, e (2 cách): $10\cdot4\cdot2=80$. Phần tử đầu của hợp thuộc giao với xác suất $x/(x+y)$, đúng công thức ba loại hàng. Một tọa độ chỉ cho trùng hay khác; tỷ lệ $2/3$ hiện ra khi lặp trên nhiều tọa độ. Nguồn: ghi chú Bài 05, Định lý 05.16, Ví dụ 05.12; MMDS §3.3.3.
- **Quyết định:** thêm. **Số đếm:** 30. **note-topic-id:** `lec-05-topic-16`. **Mục tiêu:** 4.

#### `lec05-s04-10` — Ý tưởng chứng minh: xác suất trùng bằng Jaccard

- **Mạch / bước:** 4, bước 8 (đánh giá: chứng minh).
- **Mục đích:** ba bước chứng minh Định lý 05.16 và chỗ dùng mỗi giả thiết.
- **Việc của sinh viên:** chỉ bước dùng giả thiết $\pi$ chọn đều.
- **Loại NT30:** danh sách đánh số các bước.
- **Nguồn:** Bổ đề 05.15, chứng minh Định lý 05.16 (nhãn *phần tử đầu thuộc giao*, *phần tử đầu ngoài giao*, *xác suất*), hai phản ví dụ sau Ví dụ 05.12.
- **Mặt trang:** danh sách đánh số:
  - "*Phần tử đầu thuộc giao.* $u=h_\pi(S\cup T)\in S\cap T$: hai MinHash bằng $u$."
  - "*Phần tử đầu ngoài giao.* $u\in S\setminus T$: chỉ $h_\pi(S)$ bằng $u$."
  - "*Xác suất.* Đổi chỗ: mỗi phần tử hợp đứng đầu với xác suất $1/(x+y)$; cộng trên giao."
  - "**Lưu ý:** $\pi=(\mathrm a,\ldots,\mathrm e)$ cố định: $S_1,S_3$ không trùng; hai tập rỗng trùng."
- **Ghi chú diễn giả:** ở bước *phần tử đầu ngoài giao*, $h_\pi(S)=u$ vì $u$ đứng đầu cả $S$. Phản ví dụ cụ thể: $\pi$ cố định cho $S_1,S_3$ xác suất trùng $0\ne1/4$; hai tập rỗng cho $1$. Bước *xác suất* là Bổ đề 05.15 với $W=S\cup T$: phép đổi chỗ $u$, $u'$ là song ánh trên tập hoán vị và đưa biến cố "$u$ đứng đầu $W$" thành "$u'$ đứng đầu $W$". Chỉ bước này dùng giả thiết chọn đều; hai bước đầu không cần giả thiết ngẫu nhiên nào. Phản ví dụ: $\pi=(\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm e)$ cố định cho $h_\pi(S_1)=\mathrm a$, $h_\pi(S_3)=\mathrm b$ ở mọi lần chạy; với $S=T=\varnothing$, quy ước $+\infty$ cho xác suất trùng 1 trong khi Jaccard của hai tập rỗng không được định nghĩa. Chứng minh không dùng hàng loại Z. Nguồn: ghi chú Bài 05, Bổ đề 05.15, chứng minh Định lý 05.16.
- **Quyết định:** thêm. **Số đếm:** 49. **note-topic-id:** `lec-05-topic-16`. **Mục tiêu:** 4.

#### `lec05-s04-11` — Sai số của ước lượng theo độ dài chữ ký

- **Mạch / bước:** 4, bước 8 (đánh giá: kỳ vọng, phương sai).
- **Mục đích:** chọn $n$ theo sai số; công thức trung tâm thứ hai của mạch.
- **Việc của sinh viên:** tính độ lệch chuẩn cho $s=2/3$, $n=256$.
- **Loại NT30:** so sánh (H30) và công thức có chú giải.
- **Nguồn:** Mệnh đề 05.17, 05.18, Hệ quả 05.19, Ví dụ 05.13.
- **Mặt trang:**
  - "Tọa độ trùng với xác suất $s$:"
  - công thức hiển thị: $\mathbb E[\widehat s]=s,\qquad\operatorname{Var}(\widehat s)=\dfrac{\underbrace{s(1-s)}_{(1)}}{\underbrace{\tD{n}}_{(2)}}\le\dfrac1{4\tD{n}},\qquad\sqrt{\operatorname{Var}(\widehat s)}\le\dfrac1{2\sqrt{\tD{n}}}$
  - `.formula-legend`: "(1) phương sai một tọa độ, $\le1/4$; (2) hoán vị độc lập."
  - "$s=2/3$, $n=256$: $0{,}029$."
  - "**Trực quan.** Gấp bốn $n$: nửa sai số."
- **Hình:** `sai-so-theo-n-slide.svg` (H30, vòng 3): trục ngang $n$ thang logarit từ 2 tới $1\,024$, trục dọc "độ lệch chuẩn" từ 0 tới $0{,}5$; đường liền "$s=2/3$" ($\sqrt{(2/9)/n}$) với chấm "chạy tay" ($n=2$: $0{,}33$), "bài tập" ($n=3$: $0{,}27$), "$n=256$: $0{,}029$"; đường đứt "cận $1/(2\sqrt n)$" với chấm "$1/32$" ở $n=256$; đường ngang chấm chấm ở $0{,}47$ nhãn "cùng một $\pi$" và "không giảm"; ngoặc từ $n=256$ tới $n=1\,024$ nhãn "gấp bốn: nửa" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** dòng "Nhắc lại" của trang tiên quyết cho phương sai $s(1-s)$ của một tọa độ. Kỳ vọng là tuyến tính, không cần độc lập; phương sai của tổng chỉ bằng tổng phương sai khi các tọa độ độc lập. Nếu mọi $\pi_i$ là một hoán vị, $\widehat s\in\{0,1\}$ và phương sai không giảm theo $n$. $s(1-s)=1/4-(s-1/2)^2\le1/4$ cho cận độ lệch chuẩn $1/(2\sqrt n)$, không phụ thuộc $s$, nên chọn được $n$ trước khi có dữ liệu. Với $s=2/3$: $\operatorname{Var}=(2/9)/256=1/1\,152$. datasketch mặc định $n=128$: cận khoảng $0{,}044$. Nguồn: ghi chú Bài 05, Mệnh đề 05.17–05.18, Hệ quả 05.19, Ví dụ 05.13.
- **Quyết định:** thêm. **Số đếm:** 30. **note-topic-id:** `lec-05-topic-17`. **Mục tiêu:** 3, 4.

#### `lec05-s04-12` — Chi phí: CHỮ-KÝ-HOÁN-VỊ

- **Mạch / bước:** 4, bước 8 (đánh giá: chi phí) và giới hạn mở mạch 5.
- **Mục đích:** đếm thao tác, bộ nhớ hoán vị; chỉ ra vì sao thuật toán không chạy được ở quy mô kho.
- **Việc của sinh viên:** tính bộ nhớ một hoán vị của $2^{32}$ mã.
- **Loại NT30:** bảng chi phí.
- **Nguồn:** Mệnh đề 05.20, câu cuối §4.
- **Mặt trang:**
  - "**Mô hình:** kiểm tra thuộc tập, phép so: một thao tác."
  - bảng `Việc | Tốt nhất | Chạy tay | Xấu nhất`: lập chữ ký | $nC=8$ | $15$ | $nRC=40$; so một cặp | $n$ | $2$ | $n$; bộ nhớ | $nR+nC$ | $10+8$ | $nR+nC$
  - "Một hoán vị: $2^{32}\cdot4\approx1{,}7\cdot10^{10}$ byte; đọc theo $\pi$, không theo hàng lưu."
- **Ghi chú diễn giả:** lập chữ ký tốn tới $nRC$ phép kiểm tra thuộc tập; các hoán vị chiếm $nR$ phần tử; $n=256$ hoán vị của $2^{32}$ mã chiếm $4{,}4\cdot10^{12}$ byte. So một cặp tốn $n$ phép so. Xấu nhất: một tập chỉ có một phần tử, và phần tử đó đứng cuối mọi hoán vị. So mọi cặp tốn $nC(C-1)/2$ phép so; ma trận chữ ký chiếm $nC$ giá trị. Một hoán vị tường minh: $2^{32}\cdot4=17\,179\,869\,184$ byte. Đọc theo thứ tự của từng hoán vị nghĩa là không chạy được trong một lượt quét như bài toán 2 đòi; giới hạn đó mở mạch 5. Nguồn: ghi chú Bài 05, Mệnh đề 05.20, §4.4.
- **Quyết định:** thêm. **Số đếm:** 38. **note-topic-id:** `lec-05-topic-17`. **Mục tiêu:** 6.

#### `lec05-s04-13` — Bài tập: hoán vị thứ ba

- **Mạch / bước:** 4, bước 10 (bài tập).
- **Mục đích:** thêm một tọa độ và đo lại ước lượng.
- **Việc của sinh viên:** chạy MINHASH theo $\pi_3$ và đếm trùng với $n=3$.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 05.3.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 05.3):** (a) MinHash theo $\pi_3=(\mathrm c,\mathrm e,\mathrm b,\mathrm a,\mathrm d)$; (b) $\widehat s$ với $n=3$ cho $S_1,S_4$; $S_2,S_4$; $S_1,S_3$; (c) $\mathbb E$, $\operatorname{Var}$ của $\widehat s(S_1,S_3)$."
  - "**Lời giải:** (a) $\mathrm a,\mathrm c,\mathrm e,\mathrm c$; (b) bảng:"
  - bảng `Cặp | Tọa độ trùng | ŝ | SIM`: $S_1,S_4$ | 1, 2 | $2/3$ | $2/3$; $S_2,S_4$ | 3 | $1/3$ | $1/3$; $S_1,S_3$ | 2 | $1/3$ | $1/4$
  - "(c) $\mathbb E=1/4$, $\operatorname{Var}=1/16$; $\widehat s\in\{0,1/3,2/3,1\}$."
- **Ghi chú diễn giả:** chữ ký mới $(\mathrm a,\mathrm d,\mathrm a)$, $(\mathrm c,\mathrm c,\mathrm c)$, $(\mathrm e,\mathrm d,\mathrm e)$, $(\mathrm a,\mathrm d,\mathrm c)$. Với $n=3$, $\widehat s$ chỉ nhận $0$, $1/3$, $2/3$, $1$, nên $1/4$ không đạt được. Câu (c): $n=3$ hoán vị chọn đều, độc lập cho $\mathbb E[\widehat s(S_1,S_3)]=1/4$, $\operatorname{Var}=\tfrac14\cdot\tfrac34/3=1/16$. Nguồn: ghi chú Bài 05, Bài tập 05.3.
- **Quyết định:** thêm. **Số đếm:** 38. **note-topic-id:** `lec-05-topic-17`. **Mục tiêu:** 3.

### Mạch 5 — Hàm băm thay hoán vị và chia nhóm hàng

#### `lec05-s05-00` — Hàm băm thay hoán vị và chia nhóm hàng

- **Vị trí:** điểm vào mạch 5, `section.strand-title`, `id="mach-5"`.
- **Mặt trang:**
  - số "5."; tên mạch
  - lead: "Hoán vị $2^{32}$ mã tốn $1{,}7\cdot10^{10}$ byte và đọc lệch thứ tự lưu; hàm băm hàng thay nó, quét một lượt." (21 âm tiết)
  - keys: "hàm băm hàng · quét hàng · khởi tạo $+\infty$ · song ánh · chia nhóm hàng"
- **Ghi chú diễn giả:** mạch 4 chứng minh chữ ký theo hoán vị ước lượng không chệch Jaccard, nhưng một hoán vị của $2^{32}$ mã chiếm $1{,}7\cdot10^{10}$ byte và thuật toán đọc theo thứ tự hoán vị. Mạch này thay mỗi hoán vị bằng một hàm băm hàng, tính chữ ký trong một lượt quét theo hàng, rồi dùng một hàm băm cho cả chữ ký bằng cách chia hàng thành nhóm. Lập chữ ký cả kho còn khoảng $5{,}4\cdot10^{10}$ thao tác, nhưng so mọi cặp chữ ký vẫn tốn $1{,}28\cdot10^{14}$ phép so; Tổng kết nêu giới hạn đó. Nguồn: ghi chú Bài 05, §5.
- **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-05-topic-18`. **Mục tiêu:** 5, 6.

#### `lec05-s05-01` — Hàm băm hàng cảm sinh một hoán vị

- **Mạch / bước:** 5, bước 5 (ý tưởng của cải tiến 1).
- **Mục đích:** thấy một song ánh $f_i$ thay được hoán vị $\pi_i$.
- **Việc của sinh viên:** sắp năm hàng theo $f_1(r)$ tăng dần.
- **Loại NT30:** so sánh (H13).
- **Nguồn:** đoạn mở §5.1, Ví dụ 05.14, hình `bam-thay-hoan-vi.svg`.
- **Mặt trang:**
  - "Sắp các hàng theo $f_i(r)$ tăng dần: song ánh $f_i$ cho một hoán vị."
  - "Hàng có $f_i$ nhỏ nhất trong cột là MinHash theo hoán vị đó."
- **Hình:** `bam-thay-hoan-vi-slide.svg` (H13): bảng hàng a..e, $r=0..4$, $f_1(r)=(r+1)\bmod5$: 1, 2, 3, 4, 0 và $f_2(r)=(3r+1)\bmod5$: 1, 4, 2, 0, 3; mũi tên xuống dải thứ tự cảm sinh của $f_1$ "e, a, b, c, d", bên dưới dải nhạt nhãn "mạch 4: $\pi_1$" ghi e, a, b, c, d, nhãn "đúng $\pi_1$"; trong dải $f_1$ chữ a viền đậm, nhãn "a trước d"; dải của $f_2$ chỉ có năm khung trống, dải nhạt "mạch 4: $\pi_2$" ghi d, a, c, e, b; ô a, d của $S_1$ tô, nhãn "$\min=1$"; hai ô nhỏ ở góc "hoán vị: lưu $R$ số", "$f_i$: lưu $\alpha,\beta$" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** $S_1=\{\mathrm a,\mathrm d\}$: $\min(f_1(0),f_1(3))=\min(1,4)=1=f_1(\mathrm a)$, và $h_{\pi_1}(S_1)=\mathrm a$. Giá trị nhỏ nhất tính được khi đọc hàng theo thứ tự bất kỳ: chỉ cần giữ một giá trị nhỏ nhất tạm thời cho mỗi cặp tọa độ, cột. Nguồn: ghi chú Bài 05, §5.1, Ví dụ 05.14.
- **Quyết định:** thêm. **Số đếm:** 27. **note-topic-id:** `lec-05-topic-19`. **Mục tiêu:** 5.

#### `lec05-s05-02` — Định nghĩa: ma trận giá trị băm nhỏ nhất

- **Mạch / bước:** 5, bước 4 (tính chất: định nghĩa đầu ra mới), công thức trung tâm của mạch.
- **Mục đích:** định nghĩa $\mathrm{SIG}$ và nối nó với chữ ký MinHash.
- **Việc của sinh viên:** tính $\mathrm{SIG}(1,1)$ của $S_1$.
- **Loại NT30:** công thức có chú giải.
- **Nguồn:** Định nghĩa 05.22 và đoạn sau.
- **Mặt trang:**
  - công thức hiển thị: $\mathrm{SIG}(i,c)=\min\bigl\{\underbrace{f_i(r)}_{(1)}:\underbrace{M(r,c)=1}_{(2)}\bigr\},\qquad\min\varnothing=+\infty$
  - `.formula-legend`: "(1) giá trị băm của hàng; (2) hàng của cột $c$."
  - "Cột $S_1$: $\min(1,4)$ là $f_1(\mathrm a)$; a là MinHash."
  - "$f_i$ song ánh: ô trùng đúng khi MinHash trùng; tỷ lệ là $\widehat s$."
  - "**Trực quan.** Ô là $f_i$ của MinHash."
- **Ghi chú diễn giả:** với $f_i$ song ánh và $\pi_i$ là thứ tự nó cảm sinh, ô $\mathrm{SIG}(i,c)$ bằng $f_i$ tại hàng $h_{\pi_i}(S_c)$; $f_i$ đơn ánh nên so hai ô cho cùng kết quả như so hai MinHash. Vì vậy ước lượng $\widehat s$ trên các cột của $\mathrm{SIG}$ bằng ước lượng trên chữ ký MinHash theo $\pi_1,\ldots,\pi_n$. $+\infty$ là giá trị canh (sentinel) của cột không có ô 1. Nguồn: ghi chú Bài 05, Định nghĩa 05.22.
- **Quyết định:** thêm. **Số đếm:** 39. **note-topic-id:** `lec-05-topic-19`. **Mục tiêu:** 5.

#### `lec05-s05-03` — Ý tưởng: quét hàng, giữ giá trị nhỏ hơn

- **Mạch / bước:** 5, bước 5 (ý tưởng: quét ma trận thưa).
- **Mục đích:** nêu một lượt đọc theo hàng, với ba khả năng của một ô: giảm, so mà giữ, không xét.
- **Việc của sinh viên:** dự đoán lưới "sau" từ lưới "trước" và $v$.
- **Loại NT30:** quá trình (H14).
- **Nguồn:** hình `quet-ma-tran-thua.svg` và đoạn sau.
- **Mặt trang:**
  - "**Nhắc lại:** $K(r)$: các cột có ô 1 ở hàng $r$."
  - "Min không phụ thuộc thứ tự: đọc mỗi hàng một lần, giữ số nhỏ hơn ở cột $c\in K(r)$."
- **Hình:** `quet-ma-tran-thua-slide.svg` (H14), số thật của bốn tập đặc trưng, hàng c ($r=2$): trái là danh sách theo hàng "a: {1,4}", "b: {3}", "c: {2,4}", "d: {1,3,4}", "e: {3}", dòng c viền đậm, nhãn "đang đọc"; giữa ô "$v=(3,2)$", nhãn "băm một lần"; phải hai lưới $\mathrm{SIG}$ $2\times4$ nhãn "trước" (cột $S_1..S_4$: $(1,1)$, $(\infty,\infty)$, $(2,4)$, $(1,1)$) và "sau"; cột $S_2$ thành $(3,2)$, viền đậm, nhãn "giảm"; cột $S_4$ giữ $(1,1)$, nét đứt, nhãn "so, giữ"; cột $S_1$, $S_3$ nền xám, nhãn "không xét" (mỗi nhãn ≤ 5 âm tiết). Không dùng hàng d, để không lộ câu hỏi của trang chạy tay.
- **Ghi chú diễn giả:** $v$ dùng cho mọi cột trong $K(r)$; mỗi ô 1 chỉ được dùng một lần, khi quét tới hàng chứa nó. Phép giữ giá trị nhỏ hơn giống gộp min theo khóa của Bài 02, với khóa là cặp tọa độ, cột. Nguồn: ghi chú Bài 05, §5.1.
- **Quyết định:** thêm. **Số đếm:** 29. **note-topic-id:** `lec-05-topic-19`. **Mục tiêu:** 5.

#### `lec05-s05-04` — Thuật toán: TÍNH-CHỮ-KÝ

- **Mạch / bước:** 5, bước 6–7 (listing; điểm cài đặt ở dòng "Lưu ý:" và ghi chú diễn giả; vòng 2 gộp trang cài đặt cũ vào đây).
- **Mục đích:** mã giả đầy đủ của cải tiến 1, hai thủ tục.
- **Việc của sinh viên:** chỉ bước chạy một lần mỗi hàng và bước chạy một lần mỗi ô 1.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 05.23.
- **Mặt trang:**
  - "**Đầu vào:** các cặp $(r,K(r))$ của $R'$ hàng có ô 1, thứ tự bất kỳ; $f_1,\ldots,f_n$; $C$."
  - "**Đầu ra:** $\mathrm{SIG}$."
  - "**Lưu ý:** khởi tạo 0 cho mọi $\widehat s=1$."

Cột trái:

```
CẬP-NHẬT-HÀNG(SIG, v, K)
  với mỗi c ∈ K và i = 1, …, n:
    ▷ giữ giá trị nhỏ hơn
    nếu vᵢ < SIG[i][c]:
      SIG[i][c] ← vᵢ
```

Cột phải:

```
TÍNH-CHỮ-KÝ((r, K(r)); f₁…fₙ; C)
  ▷ khởi tạo +∞
  SIG[i][c] ← +∞ với mọi i, c
  với mỗi cặp (r, K(r)) đọc được:
    ▷ băm hàng
    v ← (f₁(r), …, fₙ(r))
    CẬP-NHẬT-HÀNG(SIG, v, K(r))
  trả SIG ▷ trả chữ ký
```

- **Ghi chú diễn giả:** cột trái 5 dòng, cột phải 7 dòng. Vòng ngoài chạy đúng $R'$ lượt; một cột không có ô 1 nào không bao giờ được cập nhật, nên giữ $+\infty$. Thuật toán giả thiết tính một giá trị $f_i(r)$ tốn $O(1)$ và $\mathrm{SIG}$ nằm trong bộ nhớ trong. Khi cài đặt: đầu vào là danh sách cặp `(r, K)`; khởi tạo bằng `math.inf`, vì khởi tạo bằng 0 làm mọi ô giữ 0 và mọi cặp có $\widehat s=1$; mã đánh chỉ số cột từ 0, nên cột $c$ trên trang là `c - 1` trong mã. Với năm hàng và hai hàm của ví dụ, `tinh_chu_ky(hang, cac_f, 4)` trả `[[1, 3, 0, 1], [0, 2, 0, 0]]`. Nguồn: ghi chú Bài 05, Thuật toán 05.23, §5.1–§5.2; `quet_hang.py`.
- **Quyết định:** thêm; listing 5 và 8 dòng, mỗi dòng ≤ 34 ký tự (vòng 3: chú thích *băm hàng* lên dòng riêng); $R'$ định nghĩa ở dòng "Đầu vào" (cổng T4). **Số đếm:** 28. **note-topic-id:** `lec-05-topic-19`. **Mục tiêu:** 5.

#### `lec05-s05-05` — Ví dụ: quét năm hàng của bốn tập ▶

- **Mạch / bước:** 5, chạy tay ngay sau listing; câu hỏi của mạch 5; ví dụ tính tay của mạch (NT23).
- **Mục đích:** lập vết TÍNH-CHỮ-KÝ từng hàng.
- **Việc của sinh viên:** tính $v$ và cập nhật các ô của $K(r)$.
- **Loại NT30:** trạng thái (bảng vết, một hàng một lượt).
- **Nguồn:** Ví dụ 05.15.
- **Mặt trang:** `data-handrun=true`.
  - "**Câu hỏi:** hàng d, $v=(4,0)$, đổi ô nào?"
  - bảng lưới `$r$ | $v$ | $K(r)$ | $S_1$ | $S_2$ | $S_3$ | $S_4$`; mỗi ô $S_c$ hai tầng $\begin{smallmatrix}f_1\\f_2\end{smallmatrix}$; số vừa giảm in đậm `\mathbf` và đóng khung; số được so mà giữ gạch dưới; ô ngoài $K(r)$ để trống (giữ như hàng trên):
    - *khởi tạo $+\infty$* | — | — | $\infty,\infty$ | $\infty,\infty$ | $\infty,\infty$ | $\infty,\infty$
    - $0\ (\mathrm a)$ | $(1,1)$ | $\{1,4\}$ | $\mathbf1,\mathbf1$ | | | $\mathbf1,\mathbf1$
    - $1\ (\mathrm b)$ | $(2,4)$ | $\{3\}$ | | | $\mathbf2,\mathbf4$ |
    - $2\ (\mathrm c)$ | $(3,2)$ | $\{2,4\}$ | | $\mathbf3,\mathbf2$ | | $\underline1,\underline1$
    - $3\ (\mathrm d)$ | $(4,0)$ | $\{1,3,4\}$ | $\underline1,\mathbf0$ | | $\underline2,\mathbf0$ | $\underline1,\mathbf0$
    - $4\ (\mathrm e)$ | $(0,3)$ | $\{3\}$ | | | $\mathbf0,\underline0$ |
    - *trả chữ ký* | | | $1,0$ | $3,2$ | $0,0$ | $1,0$
    - MinHash mạch 4 | | | a/d | c/c | e/d | a/d
  - "**Lời giải:** tọa độ 2 của $S_1$, $S_3$, $S_4$ thành 0."
- **Hình:** không (H15 bỏ theo cổng T6); bảng lưới một cột mỗi tập thay bảng bộ bốn số (vòng 2), ô giảm in đậm và đóng khung, ô so mà giữ gạch dưới, không chỉ màu.
- **Fragment:** hàng *khởi tạo $+\infty$* hiện sẵn; năm bước, mỗi bước hiện hàng $r$ của lưới (*băm hàng*, *giữ giá trị nhỏ hơn*); rồi dòng "Lời giải:"; rồi hàng *trả chữ ký* (ba cột đầu là ba chữ ký cho sẵn của H19 ở mạch 1, vòng 3); cuối cùng hàng "MinHash mạch 4" (MinHash theo $\pi_1$/$\pi_2$, đổi từ giá trị về phần tử).
- **Ghi chú diễn giả:** nhầm lẫn thường gặp: đổi cả tọa độ 1 thành 4, quên rằng chỉ giữ giá trị nhỏ hơn. Ở hàng d, $4>1,2,1$ nên tọa độ 1 không đổi; $0$ nhỏ hơn mọi giá trị nên ba ô tọa độ 2 giảm. Kết quả $\mathrm{SIG}=\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix}$; đổi giá trị về phần tử: tọa độ 1 cho a, c, e, a, tọa độ 2 cho d, c, d, d, đúng chữ ký $\sigma(S_1),\ldots,\sigma(S_4)$ của mạch 4. Có $2\cdot9=18$ phép so. Nguồn: ghi chú Bài 05, Ví dụ 05.15.
- **Quyết định:** thêm. **Số đếm:** 30. **note-topic-id:** `lec-05-topic-19`. **Mục tiêu:** 5.

#### `lec05-s05-06` — Tính đúng: TÍNH-CHỮ-KÝ

- **Mạch / bước:** 5, bước 8 (đánh giá: bất biến).
- **Mục đích:** chứng minh thuật toán trả $\mathrm{SIG}$ với mọi thứ tự đọc.
- **Việc của sinh viên:** kiểm bất biến sau hàng d của bảng vết.
- **Loại NT30:** danh sách đánh số các bước.
- **Nguồn:** Mệnh đề 05.24 và chứng minh, Hệ quả 05.25.
- **Mặt trang:**
  - "**Bất biến:** $\mathrm{SIG}(i,c)=\min\{f_i(r):r\in P,\ c\in K(r)\}$, $P$: các hàng đã đọc."
  - danh sách đánh số:
    - "*Khởi tạo.* $P=\varnothing$; mọi ô $+\infty=\min\varnothing$."
    - "*Duy trì.* Hàng $r$: ô của $c\in K(r)$ giữ $\min(\cdot,f_i(r))$; cột ngoài $K(r)$ không có ô 1 ở $r$."
    - "*Kết thúc.* $P$ là mọi hàng có ô 1: đúng định nghĩa, với mọi thứ tự đọc."
- **Ghi chú diễn giả:** ở bước *kết thúc*, bất biến với $P$ là mọi hàng có ô 1 chính là Định nghĩa 05.22. Với $c\notin K(r)$, tập bên phải không đổi vì hàng $r$ không có ô 1 ở cột $c$. Vế phải của định nghĩa chỉ phụ thuộc tập các hàng có ô 1, nên kết quả không phụ thuộc thứ tự. Với các khối rời nhau phủ mọi hàng, giá trị nhỏ nhất trên hợp bằng giá trị nhỏ nhất của các giá trị nhỏ nhất trên từng khối (Bổ đề 02.7(c) với phép min); hệ quả này cho phép chia kho cho nhiều máy rồi gộp như Combine của Bài 02. Khởi tạo bằng 0 phá bước *khởi tạo*: $0\ne\min\varnothing$. Nguồn: ghi chú Bài 05, Mệnh đề 05.24, Hệ quả 05.25.
- **Quyết định:** thêm. **Số đếm:** 49. **note-topic-id:** `lec-05-topic-20`. **Mục tiêu:** 5.

#### `lec05-s05-07` — Chi phí: TÍNH-CHỮ-KÝ

- **Mạch / bước:** 5, bước 8 (đánh giá: chi phí).
- **Mục đích:** đếm thao tác theo từng bước; so biểu diễn theo hàng và ma trận đầy đủ.
- **Việc của sinh viên:** đếm $nC+nR'+nL$ cho bốn tập.
- **Loại NT30:** bảng chi phí.
- **Nguồn:** bảng chi phí Thuật toán 05.23, Mệnh đề 05.26, Ví dụ 05.16.
- **Mặt trang:**
  - "**Mô hình:** băm, so, gán: một phép."
  - bảng `Bước | Lần | Mỗi lần`: *khởi tạo $+\infty$* | $nC$ | $1$; *băm hàng* | $R'$ | $n$; *giữ giá trị nhỏ hơn* | $L$ | $n$
  - "$L$ ô 1: $nL$ phép so mọi thứ tự; bộ nhớ $nC+n$."
  - "Ma trận đầy đủ: thêm $RC$ phép đọc."
- **Ghi chú diễn giả:** một phép băm, một phép so và gán là một thao tác; $R'\le R$ là số hàng có ô 1. Bốn tập, theo hàng: $8+10+18=36$. Ma trận đầy đủ phải đọc $C$ ô mỗi hàng để biết $K(r)$, thêm $RC$ thao tác; với $R=2^{32}$ hàng, số hạng đó làm việc đọc ma trận đầy đủ không khả thi. Bộ nhớ ngoài dữ liệu: $nC$ giá trị của $\mathrm{SIG}$ và $n$ giá trị của $v$. Với $n=2$, $C=4$, $R=R'=5$, $L=9$: $nC+nR'+RC+nL=8+10+20+18=56$. Mỗi ô 1 cập nhật $n$ tọa độ, nên số hạng $nL$ lớn nhất khi $L$ lớn; dòng "Trực quan." của công thức này ở trang so sánh ba cách. Nguồn: ghi chú Bài 05, Mệnh đề 05.26, Ví dụ 05.16.
- **Quyết định:** thêm. **Số đếm:** 40. **note-topic-id:** `lec-05-topic-20`. **Mục tiêu:** 6.

#### `lec05-s05-08` — Ý tưởng chứng minh: hàm affine là song ánh

- **Mạch / bước:** 5, bước 8 (đánh giá: điều kiện song ánh của $f_i$, kết quả phụ của TÍNH-CHỮ-KÝ; nhãn bước sửa ở vòng 3).
- **Mục đích:** chọn hệ số cho $f_i$; hậu quả khi $f_i$ không song ánh; giới hạn của họ hàm affine.
- **Việc của sinh viên:** kiểm $\alpha=2$, $R=4$ và chỉ hai hàng chung giá trị.
- **Loại NT30:** chữ, danh sách hai bước.
- **Nguồn:** §5.3, Mệnh đề 05.27, Nhận xét 05.28.
- **Mặt trang:**
  - "**Mệnh đề.** $f(r)=(\alpha r+\beta)\bmod R$ là song ánh khi và chỉ khi $\gcd(\alpha,R)=1$."
  - danh sách:
    - "$\gcd=1$: $f(r)=f(r')$ buộc $R$ chia hết $\alpha(r-r')$, nên $r=r'$."
    - "$d=\gcd(\alpha,R)$, $d>1$: $f(R/d)=f(0)$."
  - "Hai hàng chung giá trị: ô $\mathrm{SIG}$ trùng dù MinHash khác."
  - "**Lưu ý:** 20 hàm mod 5 chỉ cho 20 trong 120 hoán vị: $S_1,S_4$ trùng $13/20\ne2/3$."
- **Ghi chú diễn giả:** với $R=2^{32}$, $\alpha$ lẻ là đủ; không cần $R$ nguyên tố. Chứng minh: nếu $\gcd(\alpha,R)=1$ và $f(r)=f(r')$, $R$ chia hết $r-r'$, nên $r=r'$; nếu $d=\gcd(\alpha,R)>1$, $f(R/d)=f(0)$. Cặp $S_2,S_4$ trùng ở 7 trong 20 hàm, $7/20$ so với $1/3$; bốn cặp còn lại đúng Jaccard. Chọn đều một hàm trong họ không phải chọn đều một hoán vị, nên Định lý 05.16 không áp dụng nguyên vẹn. Spark dùng $((1+r)\alpha+\beta)\bmod p$ với $p=2\,038\,074\,743$ nguyên tố; datasketch chọn $\alpha$ lẻ modulo $2^{32}$. Nguồn: ghi chú Bài 05, Mệnh đề 05.27, Nhận xét 05.28, §5.3.
- **Quyết định:** thêm. **Số đếm:** 50. **note-topic-id:** `lec-05-topic-21`. **Mục tiêu:** 5.

#### `lec05-s05-09` — Ý tưởng: một hàm băm, $n$ nhóm hàng

- **Mạch / bước:** 5, bước 9 (cải tiến 2: giới hạn và ý tưởng).
- **Mục đích:** bỏ thừa số $n$ ở phép băm và phép so.
- **Việc của sinh viên:** đọc tọa độ của mỗi nhóm trên hình.
- **Loại NT30:** cấu trúc (H16).
- **Nguồn:** đoạn mở §5.4, hình `note-nhom-hang.svg`.
- **Mặt trang:**
  - "$n=256$, $R=2^{32}$: băm mỗi hàng $n$ lần, tới $2^{40}$ phép băm."
  - "Một hàm $f$, $n$ nhóm $m=R/n$ hàng; tọa độ $i$: MinHash của phần tập trong nhóm $i$."
- **Hình:** `nhom-hang-slide.svg` (H16): tám hàng chia hai khối "nhóm 1" (hàng 0–3), "nhóm 2" (hàng 4–7); cột giá trị $f(r)$: 1, 4, 7, 2, 5, 0, 3, 6; ba cột $S_1..S_3$ với ô 1, nhãn đầu cột "ba tập mới"; nhãn "MinHash nhỏ" trên mỗi khối nhóm; chỉ cột $S_1$ tính trọn: nhóm 1 cho $\infty$ (viền đứt, nhãn "nhóm rỗng"), nhóm 2 cho $\min(5,0,3)=0$; ô chữ ký của $S_2$, $S_3$ để trống cho trang chạy tay.
- **Ghi chú diễn giả:** kho một triệu tài liệu, $n=256$: TÍNH-CHỮ-KÝ tốn tới $nR=2^8\cdot2^{32}=2^{40}\approx1{,}10\cdot10^{12}$ phép băm và tới $nL\approx1{,}28\cdot10^{13}$ phép so, vì mỗi ô 1 cập nhật $n$ tọa độ. Chia nhóm: mỗi hàng băm một lần, mỗi ô 1 cập nhật một tọa độ. Nhóm không chứa phần tử nào của tập cho tọa độ $+\infty$. Nguồn: ghi chú Bài 05, §5.4.
- **Quyết định:** thêm. **Số đếm:** 28. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 6.

#### `lec05-s05-10` — Thuật toán: TÍNH-CHỮ-KÝ-THEO-NHÓM

- **Mạch / bước:** 5, bước 9 (cải tiến 2: listing).
- **Mục đích:** mã giả của chữ ký theo nhóm và ước lượng bỏ tọa độ rỗng.
- **Việc của sinh viên:** chỉ dòng khác TÍNH-CHỮ-KÝ.
- **Loại NT30:** listing một cột (hai thủ tục).
- **Nguồn:** Thuật toán 05.29.
- **Mặt trang:**
  - "**Đầu ra:** $\mathrm{SIG}(i,c)$ là min của $f$ trên các hàng của cột $c$ thuộc nhóm $i$; $+\infty$ khi không có hàng nào."
  - "*Chọn nhóm:* nhóm $i$ gồm hàng $(i-1)m,\ldots,im-1$."

```
TÍNH-CHỮ-KÝ-THEO-NHÓM((r, K(r)); f; m; n; C)
  SIG[i][c] ← +∞ với mọi i, c ▷ khởi tạo +∞
  với mỗi cặp (r, K(r)) đọc được:
    i ← ⌊r/m⌋ + 1 ▷ chọn nhóm
    v ← f(r) ▷ băm hàng
    với mỗi c ∈ K(r):
      nếu v < SIG[i][c]: SIG[i][c] ← v ▷ giữ giá trị nhỏ hơn
  trả SIG ▷ trả chữ ký

ƯỚC-LƯỢNG-BỎ-VÔ-CỰC(a, b)
  J ← {i : aᵢ < +∞ hoặc bᵢ < +∞} ▷ bỏ tọa độ rỗng
  nếu J = ∅: trả “không xác định”
  trả |{i ∈ J : aᵢ = bᵢ}| / |J| ▷ đếm trùng
```

- **Ghi chú diễn giả:** một `<pre>` một cột, 13 dòng (8, dòng trống, 4), dòng dài nhất 60 ký tự, vừa bề rộng khung. Tọa độ mà cả hai cột đều $+\infty$ ứng với nhóm không chứa phần tử nào của hai tập; đếm nó là trùng làm ước lượng tăng mà không dựa trên phần tử chung nào. Cài đặt: nhóm đánh chỉ số từ 0, `i = r // m`; `tinh_chu_ky_theo_nhom` và `uoc_luong_bo_vo_cuc` của gói. Nguồn: ghi chú Bài 05, Thuật toán 05.29, §5.4.
- **Quyết định:** thêm; listing một cột 13 dòng (cổng T7). **Số đếm:** 29. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 6.

#### `lec05-s05-11` — Ví dụ: tám hàng chia hai nhóm ▶

- **Mạch / bước:** 5, chạy tay ngay sau listing của cải tiến 2.
- **Mục đích:** chạy TÍNH-CHỮ-KÝ-THEO-NHÓM và ƯỚC-LƯỢNG-BỎ-VÔ-CỰC.
- **Việc của sinh viên:** lấy min theo từng nhóm, rồi đếm trùng.
- **Loại NT30:** trạng thái (bảng vết).
- **Nguồn:** Ví dụ 05.17.
- **Mặt trang:** `data-handrun=true`.
  - "Ba tập mới, tám hàng; $n=2$; $f(r)=(3r+1)\bmod8$: $1,4,7,2,5,0,3,6$."
  - bảng `Lượt | $S_1=\{4,5,6\}$ | $S_2=\{3,4,5\}$ | $S_3=\{2,3,4\}$`:
    - $i=1$, hàng 0–3 | $\infty$ | $f(3)=2$ | $\min(7,2)=2$
    - $i=2$, hàng 4–7 | $\min(5,0,3)=0$ | $\min(5,0)=0$ | $f(4)=5$
    - *trả chữ ký* | $(\infty,0)$ | $(2,0)$ | $(2,5)$
  - "*Bỏ tọa độ rỗng*, *đếm trùng*: $1/2$, $0$, $1/2$; Jaccard $1/2$, $1/5$, $1/2$."
  - "$S_4=\{7\}$, $(\infty,6)$: đếm $\infty$ cho $1/2$; bỏ: $0=\mathrm{SIM}$."
- **Fragment:** theo thứ tự của listing (cổng T10): lượt 1 là hàng $r=0..3$ (*chọn nhóm* $i=1$, *băm hàng*, *giữ giá trị nhỏ hơn*), hiện hàng "$i=1$" của bảng; lượt 2 là hàng $r=4..7$ ($i=2$), hiện hàng "$i=2$"; rồi hàng *trả chữ ký*; dòng *bỏ tọa độ rỗng*, *đếm trùng* kèm Jaccard; dòng $S_4$.
- **Ghi chú diễn giả:** $f$ là song ánh vì $\gcd(3,8)=1$. Không cặp nào có tọa độ mà cả hai là $\infty$, nên $J=\{1,2\}$ ở cả ba cặp. Ước lượng $0$ của cặp $S_1,S_3$ lệch xa $1/5$; ước lượng $1/2$ của $S_1,S_2$ trùng Jaccard chỉ do hàm $f$ đã chọn. Lời gọi của gói trả `[[inf, 2, 2], [0, 0, 5]]`. Với $S_4=\{7\}$, $f(7)=22\bmod8=6$; cặp $S_1,S_4$ có tọa độ 1 cùng $\infty$ ở nhóm không chứa phần tử nào của hai tập, nên đếm nó là trùng cho $1/2$ dù hai tập rời nhau; $J=\{2\}$ và $0\ne6$ cho $0$. Nguồn: ghi chú Bài 05, Ví dụ 05.17; MMDS Ví dụ 3.9.
- **Quyết định:** thêm. **Số đếm:** 35. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 6.

#### `lec05-s05-12` — Tính đúng: TÍNH-CHỮ-KÝ-THEO-NHÓM

- **Mạch / bước:** 5, bước 9 (cải tiến 2: tính đúng, độ chệch).
- **Mục đích:** nêu điều chữ ký theo nhóm bảo đảm và điều kiện để không chệch.
- **Việc của sinh viên:** đọc kỳ vọng theo nhóm so với Jaccard.
- **Loại NT30:** bảng và chữ.
- **Nguồn:** Mệnh đề 05.30, bảng kỳ vọng sau chứng minh, Mệnh đề 05.31.
- **Mặt trang:**
  - "**Mệnh đề.** Nếu $f$ đơn ánh, thứ tự cảm sinh trên nhóm đều, nhóm $i$ không rỗng, thì"
  - công thức hiển thị: $\Pr\bigl[\mathrm{SIG}(i,c)=\mathrm{SIG}(i,c')\bigr]=\mathrm{SIM}\bigl(S^{(i)},T^{(i)}\bigr)$
  - "$S^{(i)}$: phần của $S$ trong nhóm $i$."
  - bảng `Cặp | Kỳ vọng: trung bình | SIM: theo cỡ hợp`: $S_1,S_2$ | $(0+2/3)/2=1/3$ | $(1\cdot0+3\cdot2/3)/4=1/2$; $S_1,S_3$ | $(0+1/3)/2=1/6$ | $(2\cdot0+3\cdot1/3)/5=1/5$; $S_2,S_3$ | $(1/2+1/2)/2=1/2$ | $(2\cdot1/2+2\cdot1/2)/4=1/2$
  - "Chia theo mã hàng: nhóm nhỏ vẫn được một phiếu, nên kỳ vọng lệch SIM."
- **Ghi chú diễn giả:** $c$, $c'$ là cột của $S$, $T$. Cột "Kỳ vọng" lấy trung bình đều Jaccard của hai nhóm; cột SIM lấy trung bình với trọng số là cỡ hợp trong nhóm: ở cặp $S_1,S_2$, nhóm 1 có hợp $\{3\}$, Jaccard 0, nhóm 2 có hợp $\{4,5,6\}$, Jaccard $2/3$. Dòng cuối đổi cách chia nhóm: theo $\lfloor f(r)/m\rfloor$ thay cho $\lfloor r/m\rfloor$ của listing. Hai điều kiện của phần xác suất là nguồn ngẫu nhiên: $f$ đơn ánh trên nhóm và thứ tự cảm sinh trên nhóm có phân phối đều. Kỳ vọng lấy trung bình các Jaccard theo nhóm với trọng số bằng nhau, còn Jaccard lấy trọng số là cỡ hợp trong nhóm; vì vậy $\mathrm{SIM}(S,T)$ nằm giữa giá trị nhỏ nhất và lớn nhất của các Jaccard theo nhóm. Sai lệch đến từ cách chia cố định theo mã hàng. Chia theo giá trị băm với $f$ chọn đều trong mọi song ánh cho ước lượng không chệch và luôn xác định (Li, Owen, Zhang 2012, Bổ đề 6; MMDS §3.3.7, tr.88). Chi phí $nC+R'+L$, bộ nhớ $nC$. Nguồn: ghi chú Bài 05, Mệnh đề 05.30, 05.31.
- **Quyết định:** thêm. **Số đếm:** 49. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 6.

#### `lec05-s05-13` — Cải tiến: chia nhóm theo giá trị băm

- **Mạch / bước:** 5, bước 9 (cải tiến của cải tiến 2: bỏ độ chệch của cách chia theo mã hàng); thêm ở vòng 2, nhãn bước sửa ở vòng 3.
- **Mục đích:** cho thấy vì sao chia theo mã hàng làm lệch và một dòng sửa làm hết lệch.
- **Việc của sinh viên:** đếm phiếu của hai nhóm ở dải trên, so với dải dưới.
- **Loại NT30:** so sánh (H26, hai dải).
- **Nguồn:** Mệnh đề 05.30, 05.31 và bảng kỳ vọng của §5.4.
- **Mặt trang:**
  - "Thay *chọn nhóm* bằng $i\leftarrow\lfloor f(r)/m\rfloor+1$."
  - "Phần tử có giá trị nhỏ nhất mỗi khoảng: bốc đều từ hợp, nên $\mathbb E[\widehat s]=s$."
  - "Cận $1/(2\sqrt n)$ của mạch 4 không áp dụng."
- **Hình:** `nhom-theo-gia-tri-slide.svg` (H26), hai dải cho cặp $S_1=\{4,5,6\}$, $S_2=\{3,4,5\}$, hợp $\{3,4,5,6\}$; hàng X (thuộc cả hai) viền `\tA`, hàng Y (thuộc một tập) viền `\tB`, thêm chữ X, Y trên mỗi ô. Dải trên nhãn "theo mã hàng": hộp "nhóm 1" chứa 3 (Y), nhãn "phiếu: 0"; hộp "nhóm 2" chứa 4, 5 (X) và 6 (Y), nhãn "phiếu: 2/3"; bên phải "trung bình 1/3". Dải trên thêm nhãn "nhóm 1 chỉ có Y". Dải dưới nhãn "theo giá trị" (vòng 3: một lần bốc với $f(r)=(3r+1)\bmod8$ của Ví dụ 05.17): trục giá trị 0..7 cắt ở 4, hai khoảng "nhóm 1: 0–3", "nhóm 2: 4–7"; bốn chấm của hợp tại giá trị băm: hàng 5 ở 0 (X), hàng 3 ở 2 (Y), hàng 6 ở 3 (Y), hàng 4 ở 5 (X); chấm nhỏ nhất mỗi khoảng (hàng 5, hàng 4) khoanh đậm, nhãn "nhỏ nhất: phiếu"; bên phải "đổi f: chấm đổi chỗ", "bốc đều từ hợp", "lần này: 2/2", "trung bình 1/2", "bằng SIM". Luận điểm của hình là dòng thứ hai trên mặt trang; một hàm cố định chỉ cho một lần bốc, nhãn "đổi f" nêu phần ngẫu nhiên.
- **Ghi chú diễn giả:** chia theo mã hàng, nhóm 1 chỉ chứa phần tử 3, thuộc riêng $S_2$, nên tọa độ 1 luôn khác, phiếu 0; nhóm 2 chứa 4, 5, 6 với hai phần tử chung, phiếu trung bình $2/3$. Kỳ vọng $(0+2/3)/2=1/3$, trong khi $\mathrm{SIM}=2/4=1/2$: nhóm chỉ có một phần tử của hợp vẫn nặng như nhóm có ba. Khi nhóm theo $\lfloor f(r)/m\rfloor$ với $f$ chọn đều trong mọi song ánh, phần tử nào rơi vào nhóm nào là ngẫu nhiên và mọi phần tử như nhau; với mỗi cỡ nhóm $k$, số phần tử chung trong nhóm có kỳ vọng $k\cdot\mathrm{SIM}$, nên mỗi tọa độ không rỗng trùng với xác suất $\mathrm{SIM}$. Listing chỉ đổi dòng *chọn nhóm*; chi phí vẫn $nC+R'+L$. Nguồn: ghi chú Bài 05, Mệnh đề 05.30, 05.31; Li, Owen, Zhang 2012, Bổ đề 6.
- **Quyết định:** thêm (vòng 2, mạch 5 mục 4.1; chỗ lấy từ trang cài đặt cũ gộp vào listing). **Số đếm:** 28. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 6.

#### `lec05-s05-14` — So sánh ba cách tính chữ ký

- **Mạch / bước:** 5, bước 8–9 (đánh giá tổng hợp ba thuật toán của bài toán 2).
- **Mục đích:** đặt ba thuật toán cạnh nhau theo hàm băm, thao tác, số lượt đọc, bảo đảm.
- **Việc của sinh viên:** chọn cách tính cho kho một triệu tài liệu.
- **Loại NT30:** bảng so sánh.
- **Nguồn:** Mệnh đề 05.20, 05.26, 05.30, 05.31; §5.4 (số cho kho).
- **Mặt trang:**
  - bảng `Cách | Cần lưu | Thao tác | Một lượt | Không chệch khi | Kho, $n=256$ (cận trên)`:
    - CHỮ-KÝ-HOÁN-VỊ | $n$ hoán vị | tới $nRC$ | không | $\pi_i$ đều | $4{,}4\cdot10^{12}$ byte
    - TÍNH-CHỮ-KÝ | $n$ hàm băm | $nC+nR'+nL$ | có | $f_i$ cảm sinh hoán vị đều | $1{,}1\cdot10^{12}$ băm, $1{,}3\cdot10^{13}$ so
    - TÍNH-CHỮ-KÝ-THEO-NHÓM | một hàm băm | $nC+R'+L$ | có | chệch theo $r$; không chệch theo $f(r)$ | $4{,}3\cdot10^9$ băm, $5\cdot10^{10}$ so
  - "**Trực quan.** Theo nhóm, mỗi ô 1 cập nhật một tọa độ thay vì $n$."
- **Ghi chú diễn giả:** các số của kho là cận trên, tính với $R=2^{32}$ hàng và $L\le10^6\cdot49\,992$ ô 1: quét hàng tới $1{,}10\cdot10^{12}$ phép băm và $1{,}28\cdot10^{13}$ phép so; chúng không phải thời gian đo. Dòng "Trực quan." giải thích hai công thức chi phí: ở $nC+nR'+nL$, mỗi hàng băm $n$ lần và mỗi ô 1 cập nhật $n$ tọa độ. Theo nhóm, mỗi nhóm của một tài liệu có khoảng $49\,992/256\approx195$ mã. Trong thực hành, bộ lọc `min_hash` của Elasticsearch tính chữ ký theo nhóm giá trị băm (mặc định `hash_count` 1, `bucket_count` 512); với `with_rotation`, nhóm rỗng nhận giá trị của nhóm khác rỗng đầu tiên bên phải. `MinHashLSH` của Spark dùng $n$ hàm băm như TÍNH-CHỮ-KÝ và đòi mỗi véc-tơ có ít nhất một ô khác 0 (tài liệu "MinHash token filter", "MinHash for Jaccard Distance"). Nguồn: ghi chú Bài 05, §5.4, Nhận xét 05.32.
- **Quyết định:** thêm. **Số đếm:** 58. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 6.

#### `lec05-s05-15` — Bài tập: hàm băm thứ ba

- **Mạch / bước:** 5, bước 10 (bài tập).
- **Mục đích:** lập vết CẬP-NHẬT-HÀNG cho một hàm băm mới.
- **Việc của sinh viên:** tính $f_3$, kiểm song ánh, chạy năm hàng.
- **Loại NT30:** bảng vết.
- **Nguồn:** Bài tập 05.5.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 05.5):** $f_3(r)=(4r+2)\bmod5$; tính $\mathrm{SIG}(3,\cdot)$ và số phép so đổi giá trị."
  - "**Lời giải:** $f_3$: $2,1,0,4,3$, thứ tự c, b, a, e, d; $\gcd(4,5)=1$."
  - bảng `$r$ | $v$ | $K(r)$ | $\mathrm{SIG}(3,\cdot)$ sau lượt`: $0$ | $2$ | $\{1,4\}$ | $(2,\infty,\infty,2)$; $1$ | $1$ | $\{3\}$ | $(2,\infty,1,2)$; $2$ | $0$ | $\{2,4\}$ | $(2,0,1,0)$; $3$ | $4$ | $\{1,3,4\}$ | $(2,0,1,0)$; $4$ | $3$ | $\{3\}$ | $(2,0,1,0)$
  - "$5/9$ phép so đổi giá trị; MinHash a, c, b, c."
- **Ghi chú diễn giả:** thứ tự cảm sinh c, b, a, e, d; đổi giá trị về phần tử: $2\to\mathrm a$, $0\to\mathrm c$, $1\to\mathrm b$, $0\to\mathrm c$, khớp MinHash theo thứ tự đó. Năm phép đổi: hai ở $r=0$, một ở $r=1$, hai ở $r=2$. Nguồn: ghi chú Bài 05, Bài tập 05.5.
- **Quyết định:** thêm. **Số đếm:** 40. **note-topic-id:** `lec-05-topic-22`. **Mục tiêu:** 5.

### Mạch 6 — Tổng kết

#### `lec05-s06-00` — Tổng kết

- **Vị trí:** điểm vào mạch 6, `section.strand-title`, `id="mach-6"`.
- **Mặt trang:**
  - số "6."; tên mạch
  - lead: "Tài liệu thành tập mã, tập mã thành chữ ký; tập mã giữ Jaccard, chữ ký ước lượng nó." (21 âm tiết)
  - keys: "tập shingle · tập mã · chữ ký · quét hàng · giả thiết"
- **Ghi chú diễn giả:** mạch 5 lập chữ ký cả kho trong một lượt, khoảng $5{,}4\cdot10^{10}$ thao tác theo nhóm. Mạch này trả lời câu hỏi trung tâm có điều kiện, vẽ lại đường đi từ tài liệu tới chữ ký cùng giới hạn mà mỗi cải tiến sửa, xếp năm thuật toán trong một bảng, nhắc bất biến và chi phí, luyện trường hợp tập rỗng, rồi giao bài tập về nhà. Nguồn: ghi chú Bài 05, Tóm tắt chương, Tình huống 05.1, 05.2.
- **Quyết định:** sửa lead: bước tập mã thành chữ ký ước lượng, không giữ, Jaccard (vòng 1, mạch 6). **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-05-topic-25`. **Mục tiêu:** 1–6.

#### `lec05-s06-01` — Vấn đề trung tâm

- **Mạch / bước:** 6, trả lời câu hỏi trung tâm (NT15).
- **Mục đích:** nhắc bài toán với số, trả lời có điều kiện cho cả hai bài toán, nêu giới hạn còn lại.
- **Việc của sinh viên:** đọc kích thước bốn biểu diễn và số phép so trên hình.
- **Loại NT30:** so sánh (H17).
- **Nguồn:** Tình huống 05.1, Mệnh đề 05.4, Hệ quả 05.19, hình `note-kich-thuoc-bieu-dien.svg`.
- **Mặt trang:**
  - hộp "**Câu hỏi:** tập nào giữ Jaccard của bản gần trùng, đo nhanh mọi cặp?"
  - "Tập mã: thay một ký tự, Jaccard $\ge0{,}9996$."
  - "Hoán vị đều, $n=256$: độ lệch chuẩn $\le1/32$."
- **Hình:** `kich-thuoc-slide.svg` (H17): nhãn đầu hình "$10^6$ tài liệu"; bốn thanh cùng tỷ lệ, từ trên xuống "tài liệu" $50\,000$ byte, "tập shingle" $449\,928$ byte (viền đứt, nhãn "mạch 2"), "tập mã" $199\,968$ byte, "chữ ký" $1\,024$ byte (viền đậm, mũi tên chỉ vào, nhãn "$1/195$ tập mã"); cột "mỗi cặp": "tới $10^5$ phép so" (tập mã), "256 phép so" (chữ ký); cột "cả kho", đầu cột nhãn "$5\cdot10^{11}$ cặp": "tới 579 ngày" (tập mã), "vẫn 1,48 ngày" (chữ ký; vòng 3 thay dòng mặt trang "Mọi cặp chữ ký: 1,48 ngày"), đầu cột thêm nhãn "1 ns mỗi phép so"; cạnh thanh chữ ký nhãn "theo nhóm: không cận" (vòng 3); cạnh thanh tập shingle nhãn "$\lvert A\rvert=49\,992$"; dưới thanh chữ ký nhãn "Bài 06: cặp ứng viên" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** chuỗi kích thước $449\,928$, $199\,968$, $1\,024$ byte cho thấy mỗi bước làm biểu diễn nhỏ đi; tập mã vẫn gấp bốn tài liệu nhưng so được bằng số 4 byte và không phụ thuộc cách ngắt dòng. Dòng thứ nhất là Mệnh đề 05.4 với $\lvert A\rvert=49\,992$, $k=9$. Cận $1/32$ của TÍNH-CHỮ-KÝ cần các $f_i$ độc lập và cảm sinh hoán vị đều; với họ affine giả thiết này chỉ đúng gần đúng. Chữ ký theo nhóm không chệch khi chia theo giá trị băm, nhưng cận $1/(2\sqrt n)$ không áp dụng cho nó. $1{,}28\cdot10^{14}$ phép so ở 1 ns là khoảng $1{,}48$ ngày trên một máy; Bài 06 chỉ so các cặp có khả năng vượt ngưỡng. Nguồn: ghi chú Bài 05, Tình huống 05.1, Mệnh đề 05.4, Hệ quả 05.19.
- **Quyết định:** sửa: thêm câu trả lời cho bài toán 1, gắn cận với TÍNH-CHỮ-KÝ, đưa giới hạn còn lại lên mặt trang; H17 thêm thanh tập shingle, số cặp, tỷ lệ $1/195$, nối Bài 06 (vòng 1, mạch 6; toàn bài). **Số đếm:** 30. **note-topic-id:** `lec-05-topic-24`. **Mục tiêu:** 3, 6.

#### `lec05-s06-02` — Tổng kết: từ tài liệu tới chữ ký

- **Mạch / bước:** 6, bản đồ của bài: năm thuật toán theo thứ tự, giới hạn mà mỗi cải tiến sửa (hiện dần, NT-DSFA-16 c).
- **Mục đích:** cho thấy mỗi cải tiến lặp lại từ ý tưởng để sửa một giới hạn có số của bước trước.
- **Việc của sinh viên:** đọc mỗi mũi tên giới hạn thành một câu trước lượt bấm cuối.
- **Loại NT30:** quá trình, chồng lớp (H18).
- **Nguồn:** Tóm tắt chương; câu cuối §2, §3, §4; Mệnh đề 05.26.
- **Mặt trang:**
  - "**Câu hỏi:** mỗi cải tiến sửa giới hạn nào?"
  - "**Lời giải:** mỗi bước sau bỏ chi phí trên mũi tên đỏ, đổi lại một giả thiết."
- **Hình:** `ban-do-bai-slide.svg` + `ban-do-bai-run-1..3.svg` (H18), `figure.handrun-stack`:
  - lớp 0 (vòng 3: cải tiến là nhánh song song thay nhánh cũ, mũi tên đỏ đi từ nhánh cũ xuống nhánh mới): bài toán 1 bên trái, hàng trên "tài liệu" → "TẠO-TẬP-SHINGLE" (nhãn "trượt cửa sổ") → "tập shingle" (viền đứt, "mạch 2"), hàng dưới "tài liệu" → "TẠO-TẬP-MÃ" (nhãn "chuẩn hóa, cắt, băm", nhãn đỏ "chuẩn hóa trước", dòng nhỏ "gọi CHUẨN-HÓA-KHOẢNG-TRẮNG") → "tập mã"; dưới hộp kích thước "$\ell$ ký tự", "$w$ cửa sổ", "dài $k$ ký tự", "$\le w$ mã 4 byte"; cạnh hộp "tập mã" lưới $3\times2$ nhãn "hàng: một mã", "cột: tài liệu", một ô tô đậm "ô 1: mã thuộc"; ba nhánh chữ ký bên phải, hộp "chữ ký" nhãn "$n$ số"; ngoặc "bài toán 1" trên khối trái, "bài toán 2" trên ba nhánh; mũi tên cuối tách ba nhánh xếp dọc: "CHỮ-KÝ-HOÁN-VỊ" (nhãn "phần tử đầu", "gọi MINHASH"), "TÍNH-CHỮ-KÝ" (nhãn "quét hàng", "gọi CẬP-NHẬT-HÀNG"), "THEO-NHÓM" (nhãn "một hàm băm", "$n$ nhóm hàng", "gọi ƯỚC-LƯỢNG-BỎ-VÔ-CỰC", kèm bản thu nhỏ của H16: hai khối bốn hàng, nhãn "$m$ hàng mỗi nhóm", hai ô chữ ký không ghi số, một ô "$\infty$: nhóm rỗng");
  - lớp 1: dải bảo đảm dưới mỗi mũi tên, tách theo nhánh: "$\le k$ cửa sổ đổi", "giữ nếu đơn ánh", "không chệch, $\le1/(2\sqrt n)$" và "$\widehat s$: tỷ lệ ô trùng", "như hoán vị đều", "theo mã: có thể lệch" và "theo giá trị: đúng"; bốn mũi tên đỏ viền đậm, mỗi mũi tên chỉ ghi "giới hạn?": tập shingle sang tập mã, tập mã sang chữ ký, hoán vị sang quét hàng, quét hàng sang theo nhóm;
  - lớp 2: số của ví dụ xuyên suốt, đặt dưới mũi tên hay nhánh của nó: "`abcdabd`, `abcxabd`: $3/7$", "$\lvert A\rvert=5$, $k=2$", "đúng bằng cận"; "`ab␣ab`, `ab␣␣↵ab`", "$1/3$ thành $1$"; "$S_1,S_4$: giao 2, hợp 3", "80/120 hoán vị trùng"; "$f_1,f_2$ cho đúng $\pi_1,\pi_2$"; "$S_1,S_3$ chia theo mã", "kỳ vọng $1/6$, SIM $1/5$";
  - lớp 3: nhãn giới hạn trên bốn mũi tên đỏ: "gấp chín; ngắt dòng", "$10^5$ phép so/cặp", "$1{,}7\cdot10^{10}$ byte/hoán vị", "$1{,}1\cdot10^{12}$ phép băm" (mỗi nhãn ≤ 5 âm tiết; tên thủ tục là một token).
- **Fragment:** lớp 1, lớp 2, rồi lớp 3 cùng dòng "Lời giải:".
- **Ghi chú diễn giả:** tập 9-shingle chiếm $449\,928$ byte, gấp chín tài liệu, và tách hai bản chỉ khác cách ngắt dòng; tập mã sửa cả hai. Một hoán vị tường minh của $2^{32}$ hàng tốn $1{,}7\cdot10^{10}$ byte và buộc đọc theo thứ tự hoán vị; quét hàng thay hoán vị bằng hàm băm. TÍNH-CHỮ-KÝ băm mỗi hàng $n$ lần; theo nhóm băm một lần, đổi lại phải bỏ tọa độ rỗng và chia theo giá trị băm để không chệch. Ví dụ dưới mỗi hộp: Jaccard của hai chuỗi bảy ký tự; hai bản của một tài liệu trước và sau chuẩn hóa; xác suất trùng của bốn tập đặc trưng; kỳ vọng $1/3$ so với Jaccard $1/2$ khi chia tám hàng theo mã hàng. Nguồn: ghi chú Bài 05, Tóm tắt chương, §2–§5.
- **Quyết định:** sửa: thay bảng tổng kết thứ nhất bằng bản đồ có hình (vòng 1, mạch 6: mạch "cải tiến sửa giới hạn của bước trước"); cột "Ý tưởng" của bảng cũ thành nhãn mũi tên. **Số đếm:** 26. **note-topic-id:** `lec-05-topic-25`. **Mục tiêu:** 1–6.

#### `lec05-s06-03` — Bảng tổng kết

- **Mạch / bước:** 6, bảng tổng kết: mỗi hàng một thuật toán, bảo đảm và lý do đúng; khi giả thiết là lý do, cột "Vì sao đúng" nêu giả thiết (quyết định điều phối viên, cổng T2).
- **Mục đích:** năm thuật toán của bài trong một bảng.
- **Việc của sinh viên:** đọc mỗi hàng thành một câu: bảo đảm gì, nhờ giả thiết nào.
- **Loại NT30:** bảng tổng kết.
- **Nguồn:** Tóm tắt chương; Mệnh đề 05.4, 05.6, 05.9, Định lý 05.16, Hệ quả 05.19, Mệnh đề 05.24, 05.27, 05.30, 05.31.
- **Mặt trang:**
  - bảng `Thuật toán | Bảo đảm | Vì sao đúng`:
    - TẠO-TẬP-SHINGLE | $S_k(D)$; thay một ký tự: $\mathrm{SIM}\ge\frac{\lvert A\rvert-k}{\lvert A\rvert+k}$ | giao mất, hợp thêm $\le k$ cửa sổ
    - TẠO-TẬP-MÃ | giữ Jaccard | $g$ đơn ánh trên $S\cup T$
    - CHỮ-KÝ-HOÁN-VỊ | $\mathbb E\widehat s=s$; độ lệch chuẩn $\le\frac1{2\sqrt n}$ | đầu hợp thuộc giao; $\pi_i$ đều, độc lập; $S\cup T\ne\varnothing$
    - TÍNH-CHỮ-KÝ | $\mathrm{SIG}$ bằng chữ ký MinHash | $f_i$ như hoán vị đều, độc lập; $\gcd(\alpha,R)=1$
    - TÍNH-CHỮ-KÝ-THEO-NHÓM | theo mã: lệch; theo $\lfloor f(r)/m\rfloor$: không chệch, không cận | Jaccard từng nhóm; $f$ đều; bỏ $+\infty$
- **Ghi chú diễn giả:** cận Jaccard là cận dưới. TẠO-TẬP-MÃ dùng cho mọi kho thật; CHỮ-KÝ-HOÁN-VỊ chỉ dùng khi $R$ nhỏ đủ để lưu hoán vị, như bốn tập của bài; TÍNH-CHỮ-KÝ dùng khi cần cận sai số $1/(2\sqrt n)$; theo nhóm dùng khi $nR$ phép băm quá lớn, đổi lại cận đó không còn áp dụng. Chia theo mã hàng, như listing của mạch 5, có thể lệch: tám hàng cho kỳ vọng $1/3$ so với Jaccard $1/2$. Bỏ "chọn đều": hoán vị cố định cho $S_1,S_3$ xác suất trùng 0; bỏ $S\cup T\ne\varnothing$: hai tập rỗng cho $\widehat s=1$; khởi tạo 0: mọi cặp $\widehat s=1$; $\gcd(\alpha,R)>1$: hai hàng trùng giá trị. Nguồn: ghi chú Bài 05, Tóm tắt chương.
- **Quyết định:** sửa: gộp hai bảng thành một bảng năm hàng, giữ cột "Vì sao đúng" (cổng T2), chi phí chuyển sang `s06-04`, ý tưởng sang H18; hàng theo nhóm ghi rõ điều kiện không chệch (vòng 1, mạch 6). **Số đếm:** 60. **note-topic-id:** `lec-05-topic-25`. **Mục tiêu:** 1–6.

#### `lec05-s06-04` — Tổng kết: bất biến và chi phí

- **Mạch / bước:** 6, trang tổng hợp tính đúng và chi phí.
- **Mục đích:** bất biến, chi phí và bộ nhớ của năm thuật toán trong một bảng.
- **Việc của sinh viên:** phân biệt chi phí kỳ vọng, cố định, tốt nhất và xấu nhất.
- **Loại NT30:** bảng.
- **Nguồn:** Mệnh đề 05.6, 05.9, 05.20, 05.24, 05.26, 05.30.
- **Mặt trang:**
  - bảng `Thuật toán | Bất biến | Chi phí | Bộ nhớ`:
    - TẠO-TẬP-SHINGLE | trước lượt $j$: đã có cửa sổ $i<j$ | $O(1+wk)$ kỳ vọng; $O(w^2k)$ xấu nhất | $\le w$ chuỗi
    - TẠO-TẬP-MÃ | như trên | $O(\ell+wk)$ kỳ vọng | $\le4w$ byte
    - CHỮ-KÝ-HOÁN-VỊ | MINHASH: đã duyệt $\notin S$ | từ $nC$ tới $nRC$ | $nR+nC$
    - TÍNH-CHỮ-KÝ | min hàng đã đọc | $nC+\boxed{nR'+nL}$, cố định | $nC+n$
    - TÍNH-CHỮ-KÝ-THEO-NHÓM | min mỗi nhóm | $nC+\boxed{R'+L}$, cố định | $nC$
  - "**Ký hiệu:** $C$ cột, $R$ hàng, $R'$ hàng có ô 1, $L$ ô 1."
- **Ghi chú diễn giả:** xấu nhất của TẠO-TẬP-SHINGLE là khi mọi khóa rơi vào một thùng. Bất biến của MINHASH: mọi phần tử đã duyệt nằm ngoài $S$, nên phần tử đầu tiên thuộc $S$ có hạng nhỏ nhất. CHỮ-KÝ-HOÁN-VỊ tốn $nC$ phép kiểm tra khi phần tử đầu của mỗi hoán vị thuộc mọi tập, $nRC$ khi phần tử duy nhất của một tập đứng cuối mọi hoán vị. Hai thuật toán quét hàng có số thao tác cố định theo $n$, $C$, $R'$, $L$, không phụ thuộc giá trị băm. So một cặp chữ ký tốn $n$ phép so, cả kho $nC(C-1)/2$. Nguồn: ghi chú Bài 05, Mệnh đề 05.6, 05.20, 05.24, 05.26, 05.30.
- **Quyết định:** sửa: thêm hàng TẠO-TẬP-MÃ, cột bộ nhớ, trường hợp tốt nhất, dòng ký hiệu; bất biến MINHASH viết bằng lời (vòng 1, mạch 6). **Số đếm:** 59. **note-topic-id:** `lec-05-topic-25`. **Mục tiêu:** 6.

#### `lec05-s06-05` — Tổng kết: xử lý tập rỗng

- **Mạch / bước:** 6, bài tập tổng hợp có lời giải hiện dần (fragment cho phép ở Tổng kết, NT-DSFA-16 c).
- **Mục đích:** dùng giả thiết $S\cup T\ne\varnothing$, giá trị canh $+\infty$ và ƯỚC-LƯỢNG-BỎ-VÔ-CỰC trên một trường hợp thật.
- **Việc của sinh viên:** so ước lượng với Jaccard cho ba loại cặp.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 05.16 (MMDS Bài 3.3.8, tr.91), Tình huống 05.2.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 05.16, mở rộng):** ƯỚC-LƯỢNG-JACCARD sai ở cặp nào?"
  - "“Giá sốc”: 7 ký tự, ít hơn $k=9$."
  - bảng `Cặp | Hai cột | ŝ | SIM`:
    - khác rỗng | hữu hạn | không chệch | $s$
    - một tập rỗng | $+\infty$, hữu hạn | $0$ | $0$
    - hai tập rỗng | toàn $+\infty$ | $1$ | không xác định
    - theo nhóm, $S_1=\{4,5,6\}$, $S_4=\{7\}$ | $(\infty,0)$, $(\infty,6)$ | $1/2$; bỏ: $0$ | $0$
  - "**Lời giải:** sai ở hai tập rỗng và nhóm rỗng; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC sửa cả hai."
- **Fragment:** mỗi hàng hai lượt: lượt một hai ô "Cặp", "Hai cột"; lượt hai hai ô $\widehat s$, SIM (`td.fragment`); bốn hàng lần lượt, rồi dòng "Lời giải:".
- **Ghi chú diễn giả:** tài liệu ngắn hơn $k$ không có cửa sổ ($w=0$), nên tập rỗng. Cột của tập rỗng giữ $+\infty$ ở mọi tọa độ (Mệnh đề 05.24), cột của tập khác rỗng hữu hạn ở mọi tọa độ. $+\infty$ khác mọi giá trị trong $\{0,\ldots,R-1\}$, nên cặp một tập rỗng cho $0=\mathrm{SIM}$. Hai cột toàn $+\infty$ trùng ở mọi tọa độ: $\widehat s=1$, trong khi $0/0$ không xác định; hai mẩu "Mua ngay" và "Giá sốc" vì thế bị coi là trùng. Hàng 4 lấy từ câu tự kiểm tra 3 của §5.4: tập khác rỗng vẫn có ô $+\infty$ ở nhóm không chứa phần tử nào của nó; hai tập rời nhau trùng ở tọa độ 1 nếu đếm $\infty$, cho $1/2$. ƯỚC-LƯỢNG-BỎ-VÔ-CỰC trả "không xác định" cho cặp hai tập rỗng và bỏ tọa độ 1 ở hàng 4. Điểm cài đặt cùng gốc: khởi tạo $+\infty$, không phải $0$ (ghi chú §5.2). `MinHashLSH` của Spark không nhận véc-tơ không có ô khác 0. Hai cách xử lý: tách tài liệu có $\ell<k$ và so trực tiếp, hoặc dùng $k$ nhỏ hơn cho nhóm tài liệu ngắn. Nguồn: ghi chú Bài 05, Tình huống 05.2; `exercises.md`, Bài tập 05.16.
- **Quyết định:** sửa: thêm trường hợp thật và lý do tập rỗng lên mặt trang, rút câu hỏi (vòng 1, mạch 6). **Số đếm:** 60. **note-topic-id:** `lec-05-topic-24`. **Mục tiêu:** 3, 4.

#### `lec05-s06-06` — Câu hỏi tự kiểm tra

- **Mạch / bước:** 6, câu hỏi tự kiểm tra (NT15).
- **Mục đích:** bốn câu ôn cuối chương, lời giải ở ghi chú diễn giả (NT15).
- **Việc của sinh viên:** trả lời và nêu kết quả đã dùng.
- **Loại NT30:** chữ.
- **Nguồn:** Câu hỏi ôn cuối chương 1, 2, 3; câu hỏi tự kiểm tra 3 của §4.
- **Mặt trang:**
  - "**Câu hỏi:** trả lời và nêu kết quả đã dùng."
  - danh sách đánh số:
    - "Thay một ký tự, $\lvert A\rvert=9\,992$, $k=9$: cận?"
    - "$n$ nhỏ nhất để $1/(2\sqrt n)\le0{,}01$?"
    - "$f(r)=(2r+1)\bmod5$: chữ ký bốn tập đặc trưng?"
    - "Quét hàng: chi phí theo $n$ và điều kiện không chệch?"
- **Ghi chú diễn giả:** câu 1: tài liệu $10\,000$ ký tự cho $\lvert A\rvert=9\,992$; Mệnh đề 05.4(b) cho $9\,983/10\,001\approx0{,}9982$. Câu 2: Hệ quả 05.19 cần $1/(2\sqrt n)\le0{,}01$, tức $n\ge2\,500$. Câu 3: bốn tập $\{\mathrm a,\mathrm d\}$, $\{\mathrm c\}$, $\{\mathrm b,\mathrm d,\mathrm e\}$, $\{\mathrm a,\mathrm c,\mathrm d\}$; $f$ cho $1,3,0,2,4$, song ánh vì $\gcd(2,5)=1$; hàng chữ ký $(1,0,2,0)$, ứng với MinHash a, c, d, c theo thứ tự cảm sinh c, a, d, b, e (Mệnh đề 05.27, Định nghĩa 05.22). Câu 4: TÍNH-CHỮ-KÝ tăng theo $n$ ở cả ba số hạng $nC+nR'+nL$; theo nhóm chỉ ở phần khởi tạo $nC$. TÍNH-CHỮ-KÝ có kỳ vọng $s$ khi các $f_i$ cảm sinh hoán vị đều (Định lý 05.16); theo nhóm chỉ không chệch khi chia theo $\lfloor f(r)/m\rfloor$ với $f$ đều (Mệnh đề 05.31), còn chia theo mã hàng có thể lệch (Mệnh đề 05.30). Nguồn: ghi chú Bài 05, Câu hỏi ôn cuối chương.
- **Quyết định:** sửa: thêm câu 4, viết đủ dữ liệu câu 1 và 3 (vòng 1, mạch 6); lời giải giữ ở ghi chú diễn giả theo NT15 (mục "Đề xuất vòng 1 chưa làm"). **Số đếm:** 40. **note-topic-id:** `lec-05-topic-25`. **Mục tiêu:** 1, 3, 5, 6.

#### `lec05-s06-07` — Bài tập về nhà

- **Mạch / bước:** 6, bài tập về nhà (NT-DSFA-10, cổng T1): bảng xếp mọi bài của ghi chú và `exercises.md` theo mục tiêu, bài recitation ghi "(trên lớp)".
- **Mục đích:** giao bài theo mục tiêu học tập, như bảng "Mục tiêu và bài tập" của `exercises.md`.
- **Việc của sinh viên:** chọn bài theo mục tiêu còn yếu.
- **Loại NT30:** bảng.
- **Nguồn:** ghi chú Bài 05 (Bài tập 05.1–05.6); `exercises.md` (05.7–05.22), bảng "Mục tiêu và bài tập".
- **Mặt trang:**
  - bảng `Mục tiêu | Ghi chú | Bài tập thêm`:
    - 1 | 05.1 | 05.7 (trên lớp), 05.8, 05.11
    - 2 | 05.2 | —
    - 3 | 05.3, 05.4 | 05.12 (trên lớp), 05.13, 05.14, 05.16, 05.20
    - 4 | 05.3 | 05.12, 05.15, 05.18, 05.19
    - 5 | 05.5 | 05.14 (trên lớp), 05.21
    - 6 | 05.6 | 05.17 (trên lớp), 05.21, 05.22
    - đọc thêm | — | 05.9, 05.10
  - "Đã chữa: 05.1, 05.2, 05.3, 05.5, 05.16; thực hành: `materials/lec-05/code/`."
- **Ghi chú diễn giả:** 05.4 chọn $n$ theo sai số ($556$ và $625$); 05.6 so cách chia nhóm và tọa độ rỗng. 05.21 chạy gói trên ma trận của MMDS Hình 3.6, 05.22 chạy MapReduce trên bốn tập đặc trưng. Bài 05.9, 05.10 thuộc phần đọc thêm, không gắn mục tiêu. Mức của từng bài (nhận biết, tính toán hoặc chứng minh, vận dụng, thực hành) ghi trong `exercises.md`. Nguồn: ghi chú Bài 05; `exercises.md`.
- **Quyết định:** sửa: xếp theo mục tiêu thay theo mức, để chọn được bài theo mục tiêu (vòng 1, mạch 6); vẫn đủ 05.1–05.22. **Số đếm:** 27. **Mục tiêu:** 1–6.

#### `lec05-s06-08` — Tài liệu tham khảo

- **Mạch / bước:** 6, nguồn và liên kết (NT15, NT-DSFA-10: trang cuối của mạch Tổng kết).
- **Mặt trang:**
  - "MMDS ấn bản 3, Chương 3, mmds.org; Stanford CS246, bài 03."
  - "Broder 1997; Broder và cộng sự 1998."
  - "MOSS: Schleimer, Wilkerson, Aiken 2003."
  - "Li, Owen, Zhang 2012."
  - "Lee và cộng sự 2022."
  - "Tài liệu datasketch `MinHash`, Spark `MinHashLSH`, Elasticsearch `min_hash`, `shingle`."
  - hai liên kết: "Ghi chú bài giảng · Bài tập" (`material-viewer.html?doc=materials/lec-05/lecture-note.md&deck=…` và `material-viewer.html?doc=materials/lec-05/exercises.md&deck=…`, như `lec08-s06-06`)
  - "Bài 06: chỉ so các cặp ứng viên."
- **Ghi chú diễn giả:** tên đầy đủ: Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3, Chương 3 (§3.1–§3.3); Broder, "On the resemblance and containment of documents", 1997; Broder, Charikar, Frieze, Mitzenmacher, "Min-wise independent permutations", STOC 1998; Schleimer, Wilkerson, Aiken, "Winnowing", SIGMOD 2003; Li, Owen, Zhang, "One permutation hashing", NIPS 2012; Lee và cộng sự, "Deduplicating training data makes language models better", ACL 2022; tài liệu datasketch "MinHash", Apache Spark "MinHash for Jaccard Distance", Elasticsearch "MinHash token filter" (truy cập 23/12/2026). Bài 06 dùng chữ ký này để chỉ so các cặp có khả năng vượt ngưỡng. Nguồn: ghi chú Bài 05, "Hướng dẫn đọc thêm và tài liệu tham khảo".
- **Quyết định:** thêm; mã trang đổi từ `s06-07` thành `s06-08` (cổng T1). **Số đếm:** 55. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp

Bốn bài theo thứ tự mục của `exercises.md` và của bài giảng (dàn ý §11.4): 05.7 (§1, MMDS Bài 3.1.1), 05.12 (§4, MMDS Bài 3.3.1), 05.14 (§5, MMDS Bài 3.3.3), 05.17 (§5, MMDS Bài 3.3.7). Mỗi trang đề có một dòng "**Nhắc lại:**" nêu kết quả bài luyện (không lộ đáp số); mỗi lời giải có bảng hay hình có nhãn (vòng 1, mạch 7); lời giải khớp `exercises.md` (BT-DSFA-11), bước gọi theo tên thủ tục. Hai trang lời giải là vết chạy tay (`s07-06`, `s07-11`), mang `data-handrun=true` và hiện dần từng lượt (NT-DSFA-16 c). 13 trang (≤ 14 của NT-DSFA-16 a).

#### `lec05-s07-00` — Bài tập trên lớp

- **Vị trí:** điểm vào phần bài tập trên lớp, `section.strand-title`, `id="mach-7"`.
- **Mặt trang:**
  - số "7."; tên "Bài tập trên lớp"
  - lead: "Kiểm lại từng bước của bài: Jaccard, MinHash bằng đếm, hàm băm kém làm lệch, chia hàng cho nhiều máy." (23 âm tiết)
  - keys: "Jaccard · $80/120=\mathrm{SIM}$ · $\gcd$ và độ lệch · Map gộp min"
- **Ghi chú diễn giả:** bốn bài đi theo chuỗi của bài giảng. Bài 05.7 tính đại lượng cần ước lượng và cách đọc nó theo hàng loại X, Y. Bài 05.12 kiểm Định lý 05.16 bằng cách đếm, nhờ Bổ đề 05.15. Bài 05.14 cho thấy cái giá khi hàm băm không song ánh (Mệnh đề 05.27). Bài 05.17 chia hàng cho nhiều máy và gộp bằng Hệ quả 05.25, trên mô hình MapReduce của Bài 02. Số bài và trang của MMDS ghi trên từng trang đề. Nguồn: `exercises.md`, Bài tập 05.7, 05.12, 05.14, 05.17.
- **Quyết định:** sửa lead và keys (vòng 1, mạch 7: ý đồ của mạch trên mặt trang). **Số đếm:** không tính (trang tiêu đề mạch). **Mục tiêu:** 1, 3, 4, 5, 6.

#### `lec05-s07-01` — Bài tập: Jaccard của ba tập

- **Mạch / bước:** 7, đề Bài tập 05.7.
- **Việc của sinh viên:** lập giao, hợp, tỷ số cho ba cặp.
- **Nguồn:** Bài tập 05.7 (MMDS Bài 3.1.1, §3.1.4, tr.78).
- **Mặt trang:**
  - "**Nhắc lại:** phần tử (hàng) loại X thuộc cả hai tập, loại Y thuộc đúng một tập; $\mathrm{SIM}=x/(x+y)$."
  - "**Câu hỏi (Bài tập 05.7; MMDS Bài 3.1.1, tr.78):** cho $S_A=\{1,2,3,4\}$, $S_B=\{2,3,5,7\}$, $S_C=\{2,4,6\}$."
  - "Tính Jaccard của từng cặp; trình bày giao, hợp và tỷ số trong một bảng."
- **Ghi chú diễn giả:** dùng Định nghĩa 01.9; mỗi phần tử của hợp đếm một lần. Dòng nhắc lại đặt sẵn cách đọc theo ba loại hàng của mạch 4, mà bài 05.12 ngay sau dùng. Nguồn: `exercises.md`, Bài tập 05.7.
- **Quyết định:** sửa, thêm dòng "Nhắc lại:" (vòng 1, mạch 7 đề xuất 13). **Số đếm:** 46. **Mục tiêu:** 1.

#### `lec05-s07-02` — Bài tập: Jaccard của ba tập

- **Mạch / bước:** 7, lời giải Bài tập 05.7.
- **Loại NT30:** bảng và hình ma trận có nhãn (H20).
- **Nguồn:** lời giải Bài tập 05.7.
- **Mặt trang:**
  - "**Lời giải:**"
  - bảng `Cặp | Giao | Hợp | SIM`: $S_A,S_B$ | $\{2,3\}$ | $\{1,2,3,4,5,7\}$ | $2/6=1/3$; $S_A,S_C$ | $\{2,4\}$ | $\{1,2,3,4,6\}$ | $2/5$; $S_B,S_C$ | $\{2\}$ | $\{2,3,4,5,6,7\}$ | $1/6$
  - "Cặp $S_A,S_C$: $\tA{x}=2$ hàng X, $\tB{y}=3$ hàng Y, nên $\mathrm{SIM}=2/5$, lớn nhất."
- **Hình:** `ma-tran-ba-tap-slide.svg` (H20): ma trận 0/1 bảy hàng $1..7$ × ba cột $S_A$, $S_B$, $S_C$; hai cột $S_A$, $S_C$ khung đậm; bên phải nhãn loại hàng của cặp này: hàng 2, 4 "X" viền `\tA`, hàng 1, 3, 6 "Y" viền `\tB`, hàng 5, 7 "Z" xám; dưới hình "X: cả hai", "Y: một tập", "Z: bỏ qua" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** lỗi thường gặp: lấy tổng cỡ hai tập làm mẫu số, tức đếm hai lần phần giao. Kiểm cột hợp bằng cỡ hai tập trừ cỡ giao: $4+4-2=6$, $4+3-2=5$, $4+3-1=6$. Hàng 5 và 7 không thuộc tập nào của cặp $S_A,S_C$ nên không vào tỷ số, đúng vai hàng loại Z. Nguồn: `exercises.md`, lời giải Bài tập 05.7; ghi chú Bài 05, §4.1.
- **Quyết định:** sửa: thêm H20, dòng đọc theo loại hàng thay dòng kiểm (vòng 1, mạch 7 đề xuất 14). **Số đếm:** 18. **Mục tiêu:** 1.

#### `lec05-s07-03` — Bài tập: Jaccard và 120 hoán vị

- **Mạch / bước:** 7, đề Bài tập 05.12.
- **Việc của sinh viên:** đếm, không liệt kê, số hoán vị làm hai MinHash trùng.
- **Nguồn:** Bài tập 05.12 (MMDS Bài 3.3.1, §3.3.8, tr.90).
- **Mặt trang:**
  - "**Nhắc lại:** MinHash theo $\pi$ là phần tử của tập đứng trước nhất trong $\pi$."
  - "**Câu hỏi (Bài tập 05.12; MMDS Bài 3.3.1, tr.90):** bốn tập đặc trưng $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$."
  - "(a) Tính Jaccard của mọi cặp cột."
  - "(b) Với mỗi cặp, tính tỷ lệ trong $5!=120$ hoán vị làm hai MinHash bằng nhau; so với (a)."
- **Ghi chú diễn giả:** gợi ý câu (b): không liệt kê 120 hoán vị; theo Bổ đề 05.15, đếm cho mỗi phần tử của hợp số hoán vị đặt nó trước mọi phần tử khác của hợp. Nguồn: `exercises.md`, Bài tập 05.12.
- **Quyết định:** sửa: thêm "Nhắc lại:", gộp câu đối chiếu vào (b). **Số đếm:** 58. **Mục tiêu:** 1, 4.

#### `lec05-s07-04` — Bài tập: Jaccard và 120 hoán vị

- **Mạch / bước:** 7, lời giải Bài tập 05.12.
- **Loại NT30:** bảng có nhãn (cột giao, cột hợp, cột trùng) và cấu trúc (H28).
- **Nguồn:** lời giải Bài tập 05.12.
- **Hình:** `phan-tu-dau-hop-s1s3-slide.svg` (H28, vòng 2), cặp $S_1,S_3$: bốn ô a, b, d, e của hợp, mỗi ô nhãn "30 hoán vị"; ô d viền đậm `\tA`, nhãn "giao: trùng"; a, b, e viền `\tB`, nhãn "khác"; ô c nền xám tách riêng, nhãn "ngoài hợp"; mũi tên hai chiều giữa a và d, nhãn "đổi chỗ a, d"; dòng dưới "$30/120=1/4$" (mỗi nhãn ≤ 5 âm tiết). Cột "Giao" của bảng tô `\tA`. Hình khái quát H12 của mạch 4 sang hợp bốn phần tử có thêm phần tử ngoài hợp; lý do chia đều nằm ở nhãn "30 hoán vị" và mũi tên đổi chỗ.
- **Mặt trang:**
  - "**Lời giải:** trùng khi phần tử *đứng đầu hợp* thuộc giao."
  - "Mỗi phần tử hợp đứng đầu $120/\lvert S\cup T\rvert$ lần."
  - bảng `Cặp | Giao | Hợp | Trùng | SIM`: $S_1,S_2$ | $\varnothing$ | $3$ | $0$ | $0$; $S_1,S_3$ | $\{\mathrm d\}$ | $4$ | $30$ | $1/4$; $S_1,S_4$ | $\{\mathrm a,\mathrm d\}$ | $3$ | $80$ | $2/3$; $S_2,S_3$ | $\varnothing$ | $4$ | $0$ | $0$; $S_2,S_4$ | $\{\mathrm c\}$ | $3$ | $40$ | $1/3$; $S_3,S_4$ | $\{\mathrm d\}$ | $5$ | $24$ | $1/5$
  - "Trùng$/120=\mathrm{SIM}$: Định lý 05.16."
- **Ghi chú diễn giả:** cột "Trùng" là số hoán vị trong 120 có hai MinHash bằng nhau, nên Trùng$/120$ là tỷ lệ cần kiểm. "Đứng đầu hợp", tức đứng trước mọi phần tử khác của hợp, khác "đứng ở vị trí 1": mỗi phần tử đứng ở vị trí 1 trong 24 hoán vị, nhưng trong hợp ba phần tử nó đứng trước hai phần tử kia ở 40 hoán vị. Phần tử ngoài hợp đứng đâu cũng không đổi hai MinHash. Đổi chỗ hai phần tử của hợp trong mỗi hoán vị là một song ánh, nên mọi phần tử của hợp chia đều 120 hoán vị. Cột "Trùng" là cỡ giao nhân $120/\lvert S\cup T\rvert$. Với $S_1,S_4$: 40 hoán vị cho a, 40 cho d, 40 cho c, đúng $80/120$ của mạch 4. Nguồn: `exercises.md`, lời giải Bài tập 05.12; ghi chú Bài 05, Bổ đề 05.15, Định lý 05.16.
- **Quyết định:** sửa: bỏ ký hiệu $x$, $y$ chưa định nghĩa, thêm cột "Giao", lý do chia đều và câu kết luận (vòng 1, mạch 7 đề xuất 4–7); vòng 2 thêm H28 (cặp $S_1,S_3$): trang 29 vẫn dưới trần 30 của trang có hình, giữ bảng sáu cặp. **Số đếm:** 29. **Mục tiêu:** 4.

#### `lec05-s07-05` — Bài tập: chữ ký với ba hàm modulo 6

- **Mạch / bước:** 7, đề Bài tập 05.14.
- **Việc của sinh viên:** lập bảng giá trị ba hàm trước khi quét.
- **Nguồn:** Bài tập 05.14 (MMDS Bài 3.3.3, §3.3.8, tr.90–91, Hình 3.6).
- **Mặt trang:**
  - "**Nhắc lại:** TÍNH-CHỮ-KÝ giữ ở mỗi ô giá trị băm nhỏ nhất; song ánh thay được hoán vị."
  - "**Câu hỏi (Bài tập 05.14; MMDS Bài 3.3.3, tr.90–91):** ma trận sáu hàng, $f_1(r)=(2r+1)\bmod6$, $f_2(r)=(3r+2)\bmod6$, $f_3(r)=(5r+2)\bmod6$."
  - bảng `$r$ | $S_1$ | $S_2$ | $S_3$ | $S_4$`: 0 | 0 | 1 | 0 | 1; 1 | 0 | 1 | 0 | 0; 2 | 1 | 0 | 0 | 1; 3 | 0 | 0 | 1 | 0; 4 | 0 | 0 | 1 | 1; 5 | 1 | 0 | 0 | 0
  - danh sách:
    - "(a) Tính chữ ký của mỗi cột."
    - "(b) Hàm nào là song ánh?"
    - "(c) So ước lượng với Jaccard thật của sáu cặp."
- **Ghi chú diễn giả:** ma trận là MMDS Hình 3.6. Gợi ý: lập bảng giá trị của ba hàm trước, rồi chạy TÍNH-CHỮ-KÝ theo thứ tự hàng $r=0,\ldots,5$. Bài này thay hoán vị của bài 05.12 bằng ba hàm băm cụ thể, hai trong đó không song ánh. Nguồn: `exercises.md`, Bài tập 05.14.
- **Quyết định:** sửa: thêm "Nhắc lại:", tên hình MMDS chuyển xuống ghi chú diễn giả. **Số đếm:** 57. **Mục tiêu:** 3, 5.

#### `lec05-s07-06` — Bài tập: chữ ký với ba hàm modulo 6 ▶

- **Mạch / bước:** 7, lời giải Bài tập 05.14(a), vết chạy tay (`data-handrun=true`).
- **Việc của sinh viên:** đoán ô nào giảm trước mỗi lượt bấm.
- **Loại NT30:** trạng thái (bảng vết, ô vừa giảm in đậm và viền).
- **Nguồn:** lời giải Bài tập 05.14(a).
- **Mặt trang:**
  - "**Lời giải:** (a) TÍNH-CHỮ-KÝ: *khởi tạo $+\infty$*; mỗi hàng *băm hàng* rồi CẬP-NHẬT-HÀNG *giữ giá trị nhỏ hơn*."
  - "$K(r)$: cột có ô 1 ở hàng $r$; $\infty=(\infty,\infty,\infty)$."
  - bảng `$r$ | $v=(f_1,f_2,f_3)(r)$ | $K(r)$ | $S_1$ | $S_2$ | $S_3$ | $S_4$`:
    - — | — | — | $\infty$ | $\infty$ | $\infty$ | $\infty$
    - $0$ | $(1,2,2)$ | $\{2,4\}$ | $\infty$ | $\mathbf{(1,2,2)}$ | $\infty$ | $\mathbf{(1,2,2)}$
    - $1$ | $(3,5,1)$ | $\{2\}$ | $\infty$ | $(1,2,\mathbf 1)$ | $\infty$ | $(1,2,2)$
    - $2$ | $(5,2,0)$ | $\{1,4\}$ | $\mathbf{(5,2,0)}$ | $(1,2,1)$ | $\infty$ | $(1,2,\mathbf 0)$
    - $3$ | $(1,5,5)$ | $\{3\}$ | $(5,2,0)$ | $(1,2,1)$ | $\mathbf{(1,5,5)}$ | $(1,2,0)$
    - $4$ | $(3,2,4)$ | $\{3,4\}$ | $(5,2,0)$ | $(1,2,1)$ | $(1,\mathbf2,\mathbf4)$ | $(1,2,0)$
    - $5$ | $(5,5,3)$ | $\{1\}$ | $(5,2,0)$ | $(1,2,1)$ | $(1,2,4)$ | $(1,2,0)$
    - *trả chữ ký* | — | — | $(5,2,0)$ | $(1,2,1)$ | $(1,2,4)$ | $(1,2,0)$
- **Fragment:** hàng *khởi tạo* và ba cột $r$, $v$, $K(r)$ của mọi hàng hiện sẵn (sinh viên đã lập bảng giá trị ở trang trước); bốn ô $S_1..S_4$ của mỗi hàng $r=0..5$ hiện lần lượt (`td.fragment`, lời giải là vết chạy tay, NT-DSFA-16 c), mỗi lượt là CẬP-NHẬT-HÀNG; cuối cùng hàng *trả chữ ký*; ô vừa giảm in đậm và viền đậm (không chỉ màu); ô $S_3$ ở hàng 4 có chú thích nhỏ dưới bảng "tọa độ 1 từ hàng 3, tọa độ 2, 3 từ hàng 4" hiện cùng hàng 4. Hàng 5 không đổi ô nào; hàng cuối là chữ ký *trả chữ ký*.
- **Ghi chú diễn giả:** mỗi ô của cột $S_c$ là chữ ký của $S_c$ sau khi đọc hàng $r$; hàng "—" là trạng thái *khởi tạo $+\infty$*. Bảng giá trị: $f_1$ cho $1,3,5,1,3,5$; $f_2$ cho $2,5,2,5,2,5$; $f_3$ cho $2,1,0,5,4,3$. Biểu diễn theo hàng: $K(0)=\{2,4\}$, $K(1)=\{2\}$, $K(2)=\{1,4\}$, $K(3)=\{3\}$, $K(4)=\{3,4\}$, $K(5)=\{1\}$. CẬP-NHẬT-HÀNG lấy min theo từng tọa độ: $(1,2,2)$ gặp $(3,5,1)$ thành $(1,2,1)$. Ở hàng 5, $(5,5,3)$ không nhỏ hơn $(5,2,0)$ ở tọa độ nào. Hàng cuối là $\mathrm{SIG}$ trả về: các cột $(5,2,0)$, $(1,2,1)$, $(1,2,4)$, $(1,2,0)$. Nguồn: `exercises.md`, lời giải Bài tập 05.14(a).
- **Quyết định:** sửa: thành trang ▶ có hàng *khởi tạo*, ô vừa giảm in đậm, định nghĩa $K(r)$ và ô $\infty$, gọi tên TÍNH-CHỮ-KÝ và *giữ giá trị nhỏ hơn* (vòng 1, mạch 7 đề xuất 9). **Số đếm:** 30. **Mục tiêu:** 5.

#### `lec05-s07-07` — Bài tập: chữ ký với ba hàm modulo 6

- **Mạch / bước:** 7, lời giải Bài tập 05.14(b).
- **Loại NT30:** so sánh (H21).
- **Nguồn:** lời giải Bài tập 05.14(b); Mệnh đề 05.27.
- **Mặt trang:**
  - "**Lời giải:** (b) chỉ $f_3$ song ánh: $\gcd(5,6)=1$ (Mệnh đề 05.27)."
  - "Song ánh: giá trị nhỏ nhất là MinHash."
  - "$f_2$: $S_1$, $S_3$ rời nhau, cùng nhận 2."
- **Hình:** `bam-gom-hang-slide.svg` (H21): ba dải $f_1$, $f_2$, $f_3$; mỗi dải sáu chấm hàng $0..5$, dưới mỗi chấm tên các tập chứa nó (0: $S_2,S_4$; 1: $S_2$; 2: $S_1,S_4$; 3: $S_3$; 4: $S_3,S_4$; 5: $S_1$); mũi tên từ chấm tới ô giá trị: $f_1$: hàng 0, 3 vào ô 1, hàng 1, 4 vào ô 3, hàng 2, 5 vào ô 5, nhãn "$\gcd=2$", "ba giá trị"; $f_2$: hàng 0, 2, 4 vào ô 2, hàng 1, 3, 5 vào ô 5, nhãn "$\gcd=3$", "hai giá trị"; $f_3$: sáu ô giá trị 0..5 xếp trái sang phải, mỗi ô một hàng, đọc ra 2, 1, 0, 5, 4, 3, nhãn "$\gcd=1$", "song ánh", "đọc ra hoán vị"; chấm hàng 2 của $S_1$ ở ô 0 viền đậm, nhãn "$S_1$: hàng 2 đầu"; ở dải $f_1$, $f_2$ ô gộp nhiều hàng nhãn "hòa: không xếp"; ô 2 của $f_2$ viền đậm, nhãn "$S_1$, $S_3$ trùng" (mỗi nhãn ≤ 5 âm tiết).
- **Ghi chú diễn giả:** theo Mệnh đề 05.27, hàm $(\alpha r+\beta)\bmod6$ là song ánh khi $\gcd(\alpha,6)=1$; 6 là hợp số nhưng hệ số 5 vẫn cho song ánh. Hàng $f_2$ của $\mathrm{SIG}$ toàn 2 vì mỗi cột chứa ít nhất một hàng chẵn. $S_1=\{2,5\}$ và $S_3=\{3,4\}$ rời nhau, nhưng $f_2(2)=f_2(4)=2$, nên tọa độ 2 của hai cột bằng nhau dù hai MinHash khác nhau. Nguồn: `exercises.md`, lời giải Bài tập 05.14(b); ghi chú Bài 05, Mệnh đề 05.27.
- **Quyết định:** sửa: bỏ ma trận $\mathrm{SIG}$ (trùng hàng cuối của `s07-06`), thêm H21 và lý do cần song ánh (vòng 1, mạch 7 đề xuất 10). **Số đếm:** 27. **Mục tiêu:** 5.

#### `lec05-s07-08` — Bài tập: chữ ký với ba hàm modulo 6

- **Mạch / bước:** 7, lời giải Bài tập 05.14(c).
- **Loại NT30:** bảng có nhãn (tọa độ trùng, độ lệch).
- **Nguồn:** lời giải Bài tập 05.14(c).
- **Mặt trang:**
  - "**Lời giải:** (c) ƯỚC-LƯỢNG-JACCARD *đếm trùng*, chia cho $n=3$; $S_1=\{2,5\}$, $S_2=\{0,1\}$, $S_3=\{3,4\}$, $S_4=\{0,2,4\}$."
  - bảng `Cặp | $f_1$ | $f_2$ | $f_3$ | ŝ | SIM | ŝ − SIM` (ô "=" viền đậm): $S_1,S_2$ | $5\ne1$ | $2=2$ | $0\ne1$ | $1/3$ | $0$ | $1/3$; $S_1,S_3$ | $5\ne1$ | $2=2$ | $0\ne4$ | $1/3$ | $0$ | $1/3$; $S_1,S_4$ | $5\ne1$ | $2=2$ | $0=0$ | $2/3$ | $1/4$ | $5/12$; $S_2,S_3$ | $1=1$ | $2=2$ | $1\ne4$ | $2/3$ | $0$ | $2/3$; $S_2,S_4$ | $1=1$ | $2=2$ | $1\ne0$ | $2/3$ | $1/4$ | $5/12$; $S_3,S_4$ | $1=1$ | $2=2$ | $4\ne0$ | $2/3$ | $1/4$ | $5/12$
  - "Ba cặp rời nhau: cột $f_3$ không trùng lần nào."
  - "$f_1$, $f_2$ vẫn trùng: hai hàng khác nhau cùng giá trị."
- **Ghi chú diễn giả:** mọi ước lượng lớn hơn giá trị thật. Ba cặp rời nhau vẫn có tọa độ trùng, vì hai hàng khác nhau có cùng giá trị băm. Hàng $f_3$, của một song ánh, cho hai tập rời $S_1$, $S_2$ hai giá trị khác nhau $0$ và $1$. Ô bằng nhau tương đương MinHash trùng chỉ khi $f_i$ song ánh. Nguồn: `exercises.md`, lời giải Bài tập 05.14(c).
- **Quyết định:** sửa: gọi tên ƯỚC-LƯỢNG-JACCARD và *đếm trùng*, dòng cuối nêu chiều của độ lệch (vòng 1, mạch 7 đề xuất 11). **Số đếm:** 39. **Mục tiêu:** 3, 5.

#### `lec05-s07-09` — Bài tập: tính chữ ký bằng MapReduce

- **Mạch / bước:** 7, đề Bài tập 05.17.
- **Việc của sinh viên:** nêu khóa trung gian và phép gộp trước khi xem lời giải.
- **Nguồn:** Bài tập 05.17 (MMDS Bài 3.3.7 (!), §3.3.8, tr.91).
- **Mặt trang:**
  - "**Nhắc lại:** Map phát cặp (khóa, giá trị); Reduce gộp giá trị cùng khóa."
  - "**Câu hỏi (Bài tập 05.17; MMDS Bài 3.3.7, tr.91):** ma trận chia thành khối hàng rời $P_1,\ldots,P_q$, mỗi Map một khối."
  - "(a) Thiết kế Map, Reduce trả $\mathrm{SIG}$; (b) chứng minh đúng."
  - "(c) Đếm cặp Map phát; so với $nL$, phát mỗi ô 1."
- **Ghi chú diễn giả:** mỗi tác vụ Map nhận mọi hàm $f_1,\ldots,f_n$, số cột $C$ và một khối ở dạng biểu diễn theo hàng, các cặp $(r,K(r))$ với $r\in P_j$; hợp các khối là mọi hàng có ô 1. Hệ thống nhóm các cặp theo khóa; Combine chạy ở tác vụ Map, trên các cặp chờ gửi. Nhắc lại từ Bài 02: Định nghĩa 02.8 (Map), 02.10 (nhóm theo khóa), 02.9 (Reduce), Mệnh đề 02.13 (mỗi khóa phân biệt một lần), Định nghĩa 02.19 (Combine). Gợi ý: trên một khối, TÍNH-CHỮ-KÝ cho giá trị nhỏ nhất trên riêng các hàng của khối; Hệ quả 05.25 cho cách gộp. Nguồn: `exercises.md`, Bài tập 05.17.
- **Quyết định:** sửa: rút "Nhắc lại:", viết rõ mốc $nL$ của câu (c) (vòng 1, mạch 7 đề xuất 1). **Số đếm:** 58. **Mục tiêu:** 5, 6.

#### `lec05-s07-10` — Bài tập: tính chữ ký bằng MapReduce

- **Mạch / bước:** 7, lời giải Bài tập 05.17(a): mã giả Map và Reduce.
- **Loại NT30:** listing.
- **Nguồn:** lời giải Bài tập 05.17(a).
- **Mặt trang:**
  - "**Lời giải:** (a) MAP chạy TÍNH-CHỮ-KÝ trên khối; khóa $(i,c)$ gom min cục bộ về REDUCE."
  - "**Đầu vào:** $\mathcal B_j$: các cặp $(r,K(r))$, $r\in P_j$."

```
MAP(j, Bⱼ)
  SIGⱼ ← TÍNH-CHỮ-KÝ(Bⱼ; f₁, …, fₙ; C) ▷ chữ ký trên khối
  với mỗi tọa độ i và cột c:
    ▷ phát cặp
    nếu SIGⱼ[i][c] < +∞: phát ((i, c), SIGⱼ[i][c])

REDUCE((i, c), V)
  phát ((i, c), min V) ▷ gộp min
```

  - "**Trường hợp biên:** cột rỗng không nhận khóa; khi ghép $\mathrm{SIG}$, ô đặt $+\infty$."
- **Ghi chú diễn giả:** $V$ là danh sách giá trị của khóa $(i,c)$, viết $L_{(i,c)}$ trong lời giải của `exercises.md`. MAP gọi lại TÍNH-CHỮ-KÝ của mạch 5 trên riêng các hàng của khối, nên một ô hữu hạn khi khối chứa một hàng của cột đó. Ô $+\infty$ không phát, vì Reduce lấy min và $+\infty$ không đổi min. Nguồn: `exercises.md`, lời giải Bài tập 05.17(a).
- **Quyết định:** thêm (vòng 1, mạch 7 đề xuất 2: mã giả gọi lại TÍNH-CHỮ-KÝ, trường hợp biên); listing 8 dòng, một cột. **Số đếm:** 37. **Mục tiêu:** 5, 6.

#### `lec05-s07-11` — Bài tập: tính chữ ký bằng MapReduce ▶

- **Mạch / bước:** 7, kiểm lời giải Bài tập 05.17(a) trên dữ liệu của mạch 5, vết chạy tay (`data-handrun=true`), ngay sau mã giả (vòng 2: đổi chỗ với trang tính đúng).
- **Việc của sinh viên:** tính chữ ký cục bộ của mỗi khối trước lượt bấm.
- **Loại NT30:** quá trình, chồng lớp (H22).
- **Nguồn:** "Kiểm tra lại" của lời giải Bài tập 05.17; Ví dụ 05.15.
- **Mặt trang:**
  - "**Lời giải:** chạy MAP, REDUCE trên bốn tập đặc trưng; $f_1(r)=(r+1)\bmod5$, $f_2(r)=(3r+1)\bmod5$; $P_1=\{0,1\}$, $P_2=\{2,3,4\}$."
  - "Hai khối phát $6+8=14$ cặp; phát riêng mỗi ô 1 cần $nL$ cặp: $2\cdot9=18$."
- **Hình:** `mapreduce-khoi-hang-slide.svg` + `mapreduce-khoi-hang-run-1..3.svg` (H22), `figure.handrun-stack`: lớp 0 là hai hộp "Map $P_1$" (hàng a, b) và "Map $P_2$" (hàng c, d, e) và hộp "Reduce" trống; dưới tên mỗi hàng nhãn giá trị băm "a $(1,1)$", "b $(2,4)$", "c $(3,2)$", "d $(4,0)$", "e $(0,3)$" và một lưới chấm bốn cột đánh dấu tập chứa hàng đó (a: $S_1,S_4$; b: $S_3$; c: $S_2,S_4$; d: $S_1,S_3,S_4$; e: $S_3$); lớp 1 điền lưới $2\times4$ của $P_1$: cột $S_1..S_4$ là $(1,1)$, $\infty$, $(2,4)$, $(1,1)$, ô $\infty$ nền xám, nhãn "không phát", nhãn "3 cột × 2"; lớp 2 điền lưới của $P_2$: $(4,0)$, $(3,2)$, $(0,0)$, $(3,0)$, ô $(0,0)$ của $S_3$ viền đậm, nhãn "từ hai hàng", nhãn "4 cột × 2"; lớp 3 vẽ mũi tên gom theo nhãn "khóa $(i,c)$" vào hộp "Reduce: lấy min", điền $\mathrm{SIG}$ $(1,0)$, $(3,2)$, $(0,0)$, $(1,0)$, nhãn "khớp quét hàng" (mỗi nhãn ≤ 5 âm tiết).
- **Fragment:** ba lớp hình lần lượt (*chữ ký trên khối* $P_1$, $P_2$, rồi *gộp min*), rồi dòng đếm cặp.
- **Ghi chú diễn giả:** $f_1$, $f_2$ là hai hàm modulo 5 của mạch 5; $v(r)$ cho $r=0..4$ là $(1,1)$, $(2,4)$, $(3,2)$, $(4,0)$, $(0,3)$. Khối $P_1$ có ba cột có ô 1, khối $P_2$ có bốn, nên $2(3+4)=14$ cặp. Ở cột $S_3$ của $P_2$, tọa độ 1 lấy từ hàng e, tọa độ 2 từ hàng d. Số ô 1 là $L=9$, nên cận là $2\min(8,9)=16$; phát theo từng ô 1 tốn $nL=18$ cặp. Nguồn: `exercises.md`, lời giải Bài tập 05.17, "Kiểm tra lại"; ghi chú Bài 05, Ví dụ 05.15.
- **Quyết định:** thêm (vòng 1, mạch 7 đề xuất 3: dữ liệu và kết quả Reduce lên mặt trang). **Số đếm:** 28. **Mục tiêu:** 5, 6.

#### `lec05-s07-12` — Bài tập: tính chữ ký bằng MapReduce

- **Mạch / bước:** 7, lời giải Bài tập 05.17(b)(c): tính đúng và số cặp, sau trang chạy tay (vòng 2).
- **Loại NT30:** danh sách đánh số các bước.
- **Nguồn:** lời giải Bài tập 05.17(b)(c); Mệnh đề 05.24, Hệ quả 05.25, Mệnh đề 02.13, Bổ đề 02.7(c).
- **Mặt trang:**
  - "**Lời giải:** (b) REDUCE trên $(i,c)$ trả"
  - công thức hiển thị: $\min_j\underbrace{\mathrm{SIG}_j(i,c)}_{(1)}=\underbrace{\min_{r\in S_c}f_i(r)}_{(2)}=\mathrm{SIG}(i,c)$
  - `.formula-legend`: "(1) MAP: min trên $P_j\cap S_c$; (2) min của các min."
  - "(c) Khối phát $n$ cặp mỗi cột có ô 1 trong khối: tổng $\le n\min(qC,L)$."
  - "Bốn tập: $2\min(8,9)=16$, không dưới $14$."
- **Ghi chú diễn giả:** phép min kết hợp, giao hoán và không phụ thuộc thứ tự danh sách, nên Reduce được gọi một lần cho mỗi khóa (Mệnh đề 02.13). Khi $S_c$ rỗng, không khối nào phát khóa $(i,c)$ và ô giữ $+\infty$, đúng Định nghĩa 05.22. Cận của câu (c): $C_j\le C$, và mỗi cột phát cần ít nhất một ô 1 trong khối, nên $C_j$ không vượt số ô 1 của khối. Combine bằng min không đổi đầu ra (Mệnh đề 02.21); Map theo từng ô 1 kèm Combine gửi cùng số cặp như Map theo khối. Nguồn: `exercises.md`, lời giải Bài tập 05.17(b)(c).
- **Quyết định:** thêm (vòng 1, mạch 7 đề xuất 2: lý do "min trên hợp bằng min của các min" và ý nghĩa phép đếm trên mặt trang). **Số đếm:** 37. **Mục tiêu:** 5, 6.

## 7. Bản đồ mục tiêu (NT34)

Bảng sinh từ trường "Mục tiêu" của từng trang ở mục 6 (cổng L1), bỏ `s01-03` và trang tiêu đề mạch.

| Mục tiêu | Trang | Bài tập |
|---|---|---|
| 1. Lập tập shingle và tính Jaccard | `s01-06`, `s01-07`, `s01-08`, `s02-01` … `s02-10`, `s06-02`, `s06-03`, `s06-06`, `s06-07`, `s07-01` … `s07-03` | 05.1; `exercises.md` 05.7, 05.8, 05.11 |
| 2. Chọn độ dài và cách băm shingle | `s03-01` … `s03-10`, `s06-02`, `s06-03`, `s06-07` | 05.2 |
| 3. Tính chữ ký MinHash, chọn độ dài chữ ký | `s01-09`, `s01-10`, `s01-11`, `s04-01` … `s04-08`, `s04-11`, `s04-13`, `s06-01` … `s06-03`, `s06-05` … `s06-07`, `s07-05`, `s07-08` | 05.3, 05.4; `exercises.md` 05.12, 05.13, 05.14, 05.16, 05.20 |
| 4. Chứng minh xác suất trùng MinHash bằng Jaccard | `s04-02`, `s04-09`, `s04-10`, `s04-11`, `s06-02`, `s06-03`, `s06-05`, `s06-07`, `s07-03`, `s07-04` | 05.3; `exercises.md` 05.12, 05.15, 05.18, 05.19 |
| 5. Lập vết thuật toán quét hàng tính chữ ký | `s05-01` … `s05-06`, `s05-08`, `s05-15`, `s06-02`, `s06-03`, `s06-06`, `s06-07`, `s07-05` … `s07-12` | 05.5; `exercises.md` 05.14, 05.21 |
| 6. Đánh giá chi phí các cách tính chữ ký | `s02-09`, `s03-09`, `s04-12`, `s05-07`, `s05-09` … `s05-14`, `s06-01` … `s06-04`, `s06-06`, `s06-07`, `s07-09` … `s07-12` | 05.6; `exercises.md` 05.17, 05.21, 05.22 |

Trang không phục vụ mục tiêu riêng nào chỉ là khung NT11 và NT15: bìa, `s01-02`, `s01-04`, `s01-05`, `s06-08`; `s01-03` liệt kê cả sáu mục tiêu. Bài đọc thêm 05.9, 05.10 không gắn mục tiêu (dàn ý §11.3).

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi | Phương án và quan niệm sai | Trả lời trên mặt trang |
|---|---|---|---|---|
| 1 | `s01-07` | cách nào đạt hai chiều của đầu ra (Định nghĩa 05.1, `s01-06`) | (A) ký tự: đạt chiều "nhiều đoạn chung thì lớn" nhưng hỏng chiều "ít thì nhỏ" (`ab`, `ba` cho 1); (B) cả chuỗi: hỏng chiều thứ nhất, đổi một ký tự đã về 0; (C) đoạn hai ký tự | fragment "Lời giải: (C), tập 2-shingle; (A) cho 1 với `ab`, `ba`; (B) về 0 khi đổi một ký tự." sau bốn lớp H3 (cột "gần trùng" $4/5$, $0$, $3/7$; cột "khác hẳn" $1$, $0$, $0$) |
| 2 | `s02-06` ▶ | lượt nào không chèn; $S$ là danh sách thì có mấy phần tử | 6 cho tập: đếm cửa sổ thay vì chuỗi khác nhau; quên vai của *tra và chèn* | fragment "Lời giải: $j=4$, `ab` có từ $j=0$; tập 5, danh sách 6.", lớp $j=4$ "đã có: bỏ qua", "từ $j=0$" |
| 3 | `s03-05` ▶ | sau chuẩn hóa, Jaccard của hai bản | $1/3$: quên chuẩn hóa chạy trước vòng lặp | fragment "$\{1,6,8\}$, Jaccard $1$" |
| 4 | `s04-07` ▶ | $\widehat s(S_1,S_4)$ với hai hoán vị | (A) $2/3$: nhầm ước lượng với giá trị thật; (B) $1/2$: đếm một tọa độ; (C) $1$ | fragment "(C); $\widehat s\in\{0,1/2,1\}$" |
| 5 | `s05-05` ▶ | hàng d, $v=(4,0)$, đổi ô nào | đổi cả hàng 1 thành 4: quên "giữ giá trị nhỏ hơn" | fragment "tọa độ 2 của $S_1$, $S_3$, $S_4$ thành 0" (hàng $r=3$ của bảng vết) |
| 6 | `s06-02` | mỗi cải tiến sửa giới hạn nào | nghĩ cải tiến chỉ làm nhanh hơn, không sửa giới hạn cụ thể | lớp 3 của H18 (nhãn giới hạn trên bốn mũi tên đỏ: "gấp chín; ngắt dòng", "$10^5$ phép so/cặp", "lưu hoán vị", "$n$ băm mỗi hàng") cùng "Lời giải: mỗi bước sau bỏ chi phí trên mũi tên đỏ, đổi lại một giả thiết." (vòng 3) |
| 6 | `s06-05` | ƯỚC-LƯỢNG-JACCARD sai ở loại cặp nào | một tập rỗng: nghĩ $+\infty$ làm sai mọi cặp có tập rỗng | mỗi hàng hai lượt (cặp và hai cột, rồi $\widehat s$ và SIM), bốn hàng kể cả nhóm rỗng chung (vòng 2), rồi "Lời giải:" |
| 7 | `s07-01`, `s07-03`, `s07-05`, `s07-09` | bốn bài của MMDS | — | trang lời giải kế tiếp (05.14 và 05.17 có trang vết chạy tay ▶) |

## 9. Số đã tính lại

Gói `materials/lec-05/code/`: `check_practice.py` báo "Mọi phép kiểm của Bài 05 đều đạt." (gồm Ví dụ 05.1–05.17, Bài tập 05.1–05.6, Tình huống 05.1–05.2, câu ôn cuối chương, bài tập củng cố 05.7, 05.9, 05.13, 05.14, 05.15, 05.17, 05.20, 05.21, 05.22). Phép tính bổ sung ở `scratchpad/lec05/sb/so.py`, `so2.py`:

| Số trên trang | Trang | Phép tính | Kết quả |
|---|---|---|---|
| số cặp, phép so cả kho | `s01-05`, `s01-10` | $\binom{10^6}2$; $\cdot10^5$; $\cdot256$; ns sang ngày | $499\,999\,500\,000$; $5\cdot10^{16}$ (578,7 ngày, ghi chú làm tròn 579); $1{,}28\cdot10^{14}$ (1,48 ngày) |
| cận dưới của thủ tục trộn | `s01-10` (ghi chú diễn giả) | $\min(\lvert S\rvert,\lvert T\rvert)$; $49\,992/256$ | khoảng $5\cdot10^4$ phép so một cặp, gấp khoảng 195 lần 256 |
| bộ nhớ chữ ký | `s01-10`, `s06-01` | $256\cdot4$; $\cdot10^6$ | $1\,024$ byte; $1{,}024\cdot10^9$ byte |
| cận Jaccard | `s02-03`, `s02-10` | $(5-2)/(5+2)$; $(49\,992-9)/(49\,992+9)$ | $3/7$; $49\,983/50\,001\approx0{,}99964$ |
| $w$, $wk$, $4w$ | `s02-09`, `s03-09` | $50\,000-9+1$; $\cdot9$; $\cdot4$ | $49\,992$; $449\,928$; $199\,968$ |
| $27^5$, $27^9$, $20^4$ | `s03-02` (ghi chú diễn giả, H24 trước vòng 2) | lũy thừa | $14\,348\,907$; $7{,}6\cdot10^{12}$; $160\,000$ ($3{,}7\cdot10^{-5}$ của $2^{32}$) |
| $20^5$, $20^9$, tỷ lệ với số shingle | `s03-02` (H24, vòng 2) | lũy thừa; $160\,000/49\,992$; $3{,}2\cdot10^6/2\,000$ | $3{,}2\cdot10^6$; $5{,}12\cdot10^{11}$; $3{,}2$; $1\,600$ |
| lưới $g$, cắt trước khi chuẩn hóa | `s03-05`, `s03-06` (H8, H27) | $g(xy)=4\,\mathrm{idx}(x)+\mathrm{idx}(y)$; cửa sổ `␣␣`, `␣↵`, `↵a` | mã 0–15 khác nhau; $10$, $11$, $12$; chuẩn hóa thành `␣`, `␣`, `␣a` (câu tự kiểm tra 2 của §3.3) |
| lưới quét hàng | `s05-03`, `s05-05` (H14, bảng lưới) | $v(\mathrm c)=(3,7\bmod5)$; chạy lại năm hàng | $(3,2)$; trước hàng c: $(1,1)$, $(\infty,\infty)$, $(2,4)$, $(1,1)$; sau: $S_2=(3,2)$; cuối $(1,0)$, $(3,2)$, $(0,0)$, $(1,0)$, phần tử a/d, c/c, e/d, a/d |
| số phép kiểm tra của chạy tay | `s04-12` | $\pi_1$: $2+4+1+2$; $\pi_2$: $1+3+1+1$ | $9+6=15$, giữa $nC=8$ và $nRC=40$ |
| $S_1,S_3$ với 120 hoán vị | `s07-04` (H28) | $120/4$ | $30$ hoán vị mỗi phần tử của hợp; $30/120=1/4$ |
| nhóm rỗng chung | `s06-05` | $S_1=\{4,5,6\}$: $(\infty,0)$; $S_4=\{7\}$: $(\infty,6)$ | đếm $\infty$: $1/2$; bỏ: $0$ |
| thứ tự cảm sinh của $f_3$ | `s05-15` | sắp a..e theo $2,1,0,4,3$ | c, b, a, e, d; MinHash a, c, b, c |
| $20^7$, $2^{32}$, $20^8$ | `s03-10` | lũy thừa | $1{,}28\cdot10^9$; $4\,294\,967\,296\approx4{,}29\cdot10^9$; $2{,}56\cdot10^{10}$ |
| số cặp trùng mã | `s03-08` | $99\,984\cdot99\,983/2^{33}$ | $1{,}164$ |
| mã của `ab␣ab` | `s03-05` | $4\cdot0+1$, $4\cdot1+2$, $4\cdot2+0$ | $\{1,6,8\}$ |
| 80/120 | `s04-09`, `s07-04` | liệt kê 120 hoán vị (`so2.py`) | 0, 30, 80, 0, 40, 24 |
| phương sai | `s04-11` | $(2/9)/256$; căn | $1/1\,152$; $0{,}0295\le1/32=0{,}03125$ |
| đường của H30 | `s04-11` (H30, vòng 3) | $\sqrt{(2/9)/n}$ với $n=2,3,256,1\,024$; $\sqrt{2/9}$; $1/(2\sqrt n)$ | $0{,}333$; $0{,}272$; $0{,}0295$; $0{,}0147$; cùng một $\pi$: $0{,}471$; cận $0{,}354$, $0{,}289$, $1/32$, $1/64$ |
| số ô kiểm tra của H29 | `s04-06` (H29, vòng 3) | MINHASH theo $\pi_1$, $\pi_2$ cho từng tập | $2+1$, $4+3$, $1+1$, $2+1$; tổng $15$ |
| bộ nhớ hoán vị | `s04-12` | $2^{32}\cdot4$; $\cdot256$ | $17\,179\,869\,184$; $2^{42}\approx4{,}4\cdot10^{12}$ |
| vết quét hàng | `s05-05` | chạy lại năm hàng (`so.py`) | đúng năm trạng thái của Ví dụ 05.15 |
| đếm thao tác | `s05-07` | $8+10+18$; $8+10+20+18$ | $36$; $56$ |
| họ affine mod 5 | `s05-08` | 20 hàm (`so.py`) | $13/20$ cho $S_1,S_4$; $7/20$ cho $S_2,S_4$ |
| phép băm, phép so cả kho | `s05-09`, `s05-14` | $2^8\cdot2^{32}$; $256\cdot10^6\cdot49\,992$; $2^{32}$; $10^6\cdot49\,992$; $256\cdot2^{32}\cdot4$ | $1{,}0995\cdot10^{12}$ (bảng `s05-14` làm tròn $1{,}1\cdot10^{12}$); $1{,}28\cdot10^{13}$ (bảng: $1{,}3\cdot10^{13}$); $4{,}29\cdot10^9$; $5\cdot10^{10}$; $4{,}4\cdot10^{12}$ byte |
| tám hàng | `s05-11` | $(3r+1)\bmod8$ | $1,4,7,2,5,0,3,6$; chữ ký $(\infty,0)$, $(2,0)$, $(2,5)$ |
| một lần bốc theo giá trị | `s05-13` (H26, vòng 3) | $f(3), f(4), f(5), f(6)$ của $(3r+1)\bmod8$; $m=4$ | $2, 5, 0, 3$; khoảng $[0,4)$: nhỏ nhất hàng 5 (X); $[4,8)$: hàng 4 (X); lần này $2/2$ |
| họ affine mod 5 | `s05-08` (Lưu ý, vòng 3) | $\alpha\in\{1,..,4\}$, $\beta\in\{0,..,4\}$; $5!$ | 20 hàm, 20 hoán vị khác nhau trong 120 |
| cắt rồi chuẩn hóa | `s03-06` (H27, vòng 3) | $\{\texttt{ab},\texttt{b␣},\texttt{␣},\texttt{␣a}\}$ so với $\{\texttt{ab},\texttt{b␣},\texttt{␣a}\}$ | giao 3, hợp 4: $3/4$ |
| hàm thứ ba | `s05-15` | $(4r+2)\bmod5$ | $2,1,0,4,3$; $(2,0,1,0)$ |
| tự kiểm tra | `s06-06` | $9\,983/10\,001$; $(2r+1)\bmod5$ | $0{,}9982$, $n\ge2\,500$; $(1,0,2,0)$ |
| 195 lần | H17 | $199\,968/1\,024$ | $195{,}3$ |
| Bài tập 05.14 | `s07-06` … `s07-08` | chạy lại sáu hàng (`so2.py`) | $\mathrm{SIG}$ ba hàng $(5,1,1,1)$, $(2,2,2,2)$, $(0,1,4,0)$; ước lượng $1/3,1/3,2/3,2/3,2/3,2/3$ |
| Bài tập 05.17 | `s07-10` | Map trên $P_1$, $P_2$ (`so2.py`) | 6 và 8 cặp; $14\le16$; $nL=18$ |
| bảng $k$ của cận | `s02-03` | $\lvert S_1(D)\rvert=4$: $(4-1)/(4+1)$; $k=2$: $3/7$; $k=3$: $(5-3)/(5+3)$; Jaccard thật $4/5$, $3/7$, $2/8$ | $3/5$ vs $4/5$; $3/7$; $1/4$ vs $1/4$ |
| $u\le2\cdot49\,992$ | `s03-08` | $2\cdot49\,992$ | $99\,984$; $\binom{99\,984}{2}/2^{32}\approx1{,}164$ |
| bộ nhớ $9w$ | `s02-09`, `s03-01` | $9\cdot49\,992$ | $449\,928$ |
| $S_4=\{7\}$ | `s05-11` | $f(7)=22\bmod8$; $J=\{2\}$ | $(\infty,6)$; đếm $\infty$: $1/2$; bỏ: $0$ |
| kỳ vọng theo nhóm | `s05-12` | $(0+2/3)/2$; $(1\cdot0+3\cdot2/3)/4$; $(0+1/3)/2$; $(2\cdot0+3\cdot1/3)/5$; $(1/2+1/2)/2$ | $1/3$ vs $1/2$; $1/6$ vs $1/5$; $1/2$ vs $1/2$ |
| Bài tập 05.7 | `s07-02` | hàng X, Y của $S_A,S_C$ | $x=2$, $y=3$, $2/5$ |
| Bài tập 05.14(b) | `s07-07` | $\gcd(2,6)$, $\gcd(3,6)$, $\gcd(5,6)$ | 2, 3, 1; chỉ $f_3$ song ánh |
| Bài tập 05.17 | `s07-12`, `s07-11` | khối $P_1=\{0,1\}$, $P_2=\{2,3,4\}$; SIG cục bộ; min theo khóa | $P_1$: $(1,1)$, $\infty$, $(2,4)$, $(1,1)$; $P_2$: $(4,0)$, $(3,2)$, $(0,0)$, $(3,0)$; Reduce $(1,0)$, $(3,2)$, $(0,0)$, $(1,0)$; 14, 16, 18 |
| Bài tập 05.3(c) | `s04-13` | $s=1/4$; $s(1-s)/3$ | $\mathbb E=1/4$; $\operatorname{Var}=1/16$ |
| ít nhất của CHỮ-KÝ-HOÁN-VỊ | `s06-04` | mỗi lời gọi MINHASH kiểm tra ít nhất một phần tử | $nC$ phép kiểm tra (suy ra từ Thuật toán 05.14, ghi chú không ghi số này) |

## 10. Ngân sách và mật độ (đo bằng bộ đếm)

Bộ đếm `scratchpad/lec05/chk-sb-dem-05.py` mô phỏng quy tắc NT17 của `deck_lint.py` trên chữ trong ngoặc kép của trường "Mặt trang" và chữ của bảng (chỉ từ có chữ cái; ô công thức không tính); không đếm `<pre>`, tiêu đề, công thức hiển thị. Bộ đếm không đọc nhãn hình; mọi nhãn của mục 5 đã kiểm từng nhãn và ≤ 5 âm tiết (cổng N2: nhãn câu đầy đủ của H2 thay bằng khối ≤ 5 âm tiết), nên nhãn hình cộng 0 và số dưới đây là số đầy đủ, không phải cận dưới. Trần: 30 trang có hình, 40 trang chữ, 50 "Tính đúng:"/"Ý tưởng chứng minh:", 60 tiêu đề khớp `CAP60_TITLE` hay trang "Bài tập …" không có "Lời giải:". Trang tiêu đề mạch và bìa không tính. Người viết deck đo lại bằng `deck_lint.py` (`SVGLABEL5`, `FIG30`) sau khi vẽ hình.

| Trang | Số đếm | Trần | Hình | Tiêu đề |
|---|---:|---:|---|---|
| `s01-02` | 29 | 40 | — | Tiên quyết và quy ước |
| `s01-03` | 48 | 60 | — | Mục tiêu học tập |
| `s01-04` | 50 | 60 | — | Nội dung |
| `s01-05` | 26 | 30 | có | Vấn đề trung tâm |
| `s01-06` | 35 | 40 | — | Bài toán 1: biểu diễn tài liệu bằng tập |
| `s01-07` | 20 | 30 | có | Ví dụ: hai chuỗi bảy ký tự |
| `s01-08` | 40 | 40 | — | Ứng dụng: tập các đoạn liên tiếp |
| `s01-09` | 40 | 40 | — | Bài toán 2: ước lượng Jaccard bằng chữ ký |
| `s01-10` | 29 | 30 | có | Ví dụ: chữ ký của ba tập và kho một triệu tài liệu |
| `s01-11` | 37 | 40 | — | Ứng dụng: chữ ký MinHash trong thư viện |
| `s02-01` | 38 | 40 | — | Định nghĩa: cửa sổ và tập $k$-shingle |
| `s02-02` | 27 | 30 | có | Một ký tự đổi chỉ chạm $k$ cửa sổ |
| `s02-03` | 38 | 40 | — | Tính chất: một lần thay ký tự |
| `s02-04` | 25 | 30 | có | Ý tưởng chứng minh: cận Jaccard sau một lần thay |
| `s02-05` | 40 | 40 | — | Thuật toán: TẠO-TẬP-SHINGLE |
| `s02-06` | 28 | 30 | có | Ví dụ: tạo tập shingle của `abcdabd` |
| `s02-07` | 27 | 40 | — | Cài đặt: điểm cần lưu ý |
| `s02-08` | 48 | 50 | — | Tính đúng: TẠO-TẬP-SHINGLE |
| `s02-09` | 39 | 40 | — | Chi phí: TẠO-TẬP-SHINGLE |
| `s02-10` | 29 | 40 | — | Bài tập: chuỗi `abcdabc` |
| `s03-01` | 27 | 30 | có | Khoảng trắng tách hai bản của một tài liệu |
| `s03-02` | 23 | 30 | có | Chọn độ dài $k$ theo số chuỗi có thể |
| `s03-03` | 26 | 30 | có | Ý tưởng: ba quyết định trước khi cắt cửa sổ |
| `s03-04` | 27 | 40 | — | Thuật toán: TẠO-TẬP-MÃ |
| `s03-05` | 26 | 30 | có | Ví dụ: tập mã của `ab␣␣↵ab` |
| `s03-06` | 25 | 30 | có | Cài đặt: chuẩn hóa trước khi cắt |
| `s03-07` | 24 | 30 | có | Trùng mã đổi Jaccard |
| `s03-08` | 39 | 40 | — | Tính chất: số cặp trùng mã kỳ vọng |
| `s03-09` | 40 | 40 | — | Chi phí: TẠO-TẬP-MÃ |
| `s03-10` | 29 | 40 | — | Bài tập: độ dài shingle và trùng mã |
| `s04-01` | 29 | 30 | có | Ma trận đặc trưng của bốn tập |
| `s04-02` | 28 | 30 | có | Ba loại hàng của một cặp cột |
| `s04-03` | 25 | 30 | có | Ý tưởng: phần tử đứng đầu theo một thứ tự |
| `s04-04` | 38 | 40 | — | Định nghĩa: MinHash và chữ ký |
| `s04-05` | 40 | 40 | — | Thuật toán: CHỮ-KÝ-HOÁN-VỊ |
| `s04-06` | 21 | 30 | có | Ví dụ: chữ ký của bốn tập |
| `s04-07` | 29 | 40 | — | Ví dụ: chữ ký của bốn tập |
| `s04-08` | 30 | 40 | — | Cài đặt: điểm cần lưu ý |
| `s04-09` | 30 | 30 | có | Định lý: xác suất trùng bằng Jaccard |
| `s04-10` | 49 | 50 | — | Ý tưởng chứng minh: xác suất trùng bằng Jaccard |
| `s04-11` | 30 | 30 | có | Sai số của ước lượng theo độ dài chữ ký |
| `s04-12` | 38 | 40 | — | Chi phí: CHỮ-KÝ-HOÁN-VỊ |
| `s04-13` | 38 | 40 | — | Bài tập: hoán vị thứ ba |
| `s05-01` | 27 | 30 | có | Hàm băm hàng cảm sinh một hoán vị |
| `s05-02` | 39 | 40 | — | Định nghĩa: ma trận giá trị băm nhỏ nhất |
| `s05-03` | 29 | 30 | có | Ý tưởng: quét hàng, giữ giá trị nhỏ hơn |
| `s05-04` | 28 | 40 | — | Thuật toán: TÍNH-CHỮ-KÝ |
| `s05-05` | 30 | 40 | — | Ví dụ: quét năm hàng của bốn tập |
| `s05-06` | 49 | 50 | — | Tính đúng: TÍNH-CHỮ-KÝ |
| `s05-07` | 40 | 40 | — | Chi phí: TÍNH-CHỮ-KÝ |
| `s05-08` | 50 | 50 | — | Ý tưởng chứng minh: hàm affine là song ánh |
| `s05-09` | 28 | 30 | có | Ý tưởng: một hàm băm, $n$ nhóm hàng |
| `s05-10` | 29 | 40 | — | Thuật toán: TÍNH-CHỮ-KÝ-THEO-NHÓM |
| `s05-11` | 35 | 40 | — | Ví dụ: tám hàng chia hai nhóm |
| `s05-12` | 49 | 50 | — | Tính đúng: TÍNH-CHỮ-KÝ-THEO-NHÓM |
| `s05-13` | 28 | 30 | có | Cải tiến: chia nhóm theo giá trị băm |
| `s05-14` | 58 | 60 | — | So sánh ba cách tính chữ ký |
| `s05-15` | 40 | 40 | — | Bài tập: hàm băm thứ ba |
| `s06-01` | 30 | 30 | có | Vấn đề trung tâm |
| `s06-02` | 26 | 60 | có | Tổng kết: từ tài liệu tới chữ ký |
| `s06-03` | 60 | 60 | — | Bảng tổng kết |
| `s06-04` | 59 | 60 | — | Tổng kết: bất biến và chi phí |
| `s06-05` | 60 | 60 | — | Tổng kết: xử lý tập rỗng |
| `s06-06` | 40 | 40 | — | Câu hỏi tự kiểm tra |
| `s06-07` | 27 | 60 | — | Bài tập về nhà |
| `s06-08` | 55 | 60 | — | Tài liệu tham khảo |
| `s07-01` | 46 | 60 | — | Bài tập: Jaccard của ba tập |
| `s07-02` | 18 | 30 | có | Bài tập: Jaccard của ba tập |
| `s07-03` | 58 | 60 | — | Bài tập: Jaccard và 120 hoán vị |
| `s07-04` | 29 | 30 | có | Bài tập: Jaccard và 120 hoán vị |
| `s07-05` | 57 | 60 | — | Bài tập: chữ ký với ba hàm modulo 6 |
| `s07-06` | 30 | 40 | — | Bài tập: chữ ký với ba hàm modulo 6 |
| `s07-07` | 27 | 30 | có | Bài tập: chữ ký với ba hàm modulo 6 |
| `s07-08` | 39 | 40 | — | Bài tập: chữ ký với ba hàm modulo 6 |
| `s07-09` | 58 | 60 | — | Bài tập: tính chữ ký bằng MapReduce |
| `s07-10` | 37 | 40 | — | Bài tập: tính chữ ký bằng MapReduce |
| `s07-11` | 28 | 30 | có | Bài tập: tính chữ ký bằng MapReduce |
| `s07-12` | 37 | 40 | — | Bài tập: tính chữ ký bằng MapReduce |

Kết quả đo (2026-12-23, sau phản hồi vòng 3, bản chốt):

- trung vị phần giảng 30 (66 trang được đếm), cả deck 30 (78 trang được đếm);
- 0 trang vượt trần; mười bốn trang chạm trần (`s01-08`, `s01-09`, `s02-05`, `s03-09`, `s04-05`, `s05-07`, `s05-15`, `s06-06` ở 40/40; `s04-09`, `s04-11`, `s06-01` ở 30/30; `s05-08` ở 50/50; `s06-03`, `s06-05` ở 60/60); 28 trang có hình, cao nhất 30/30;
- kiểm dòng (`chk-sb-dong-05.py`): không còn LINE20, PARA2, INLINEREL, TITLE16, CELL6; kiểm listing: mọi cột của listing hai cột ≤ 34 ký tự và ≤ 14 dòng (ba listing một cột ở mục 11); kiểm chép (`chk-sb-chep-05.py`): không câu mặt trang nào chép ghi chú, một câu ghi chú diễn giả ngắn còn báo (`s05-07`, mô hình chi phí, đã có từ cổng);
- kiểm số (`chk-sb-so-05.py`): $\mathbb E[N]\approx1{,}1638$, độ lệch chuẩn $0{,}0295$, 120 hoán vị (0, 30, 80, 0, 40, 24), cận Jaccard $3/7$, $1/4$, Jaccard $1/3$ của hai bản khớp mục 9;
- số trang: phần giảng 72 (bìa, 5 trang tiêu đề mạch, 66 trang được đếm), recitation 13 (1 trang tiêu đề, 12 trang được đếm); tổng 85 ≤ 72 + 14;
- phút: 16 + 20 + 16 + 28 + 30 + 10 = 120 phút giảng; recitation 2 + 6 + 12 + 22 + 18 = 60 phút.

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| `SYLL40` | `s02-08` (48), `s04-10` (49), `s05-06` (49), `s05-08` (50), `s05-12` (49) | trang "Tính đúng:" và "Ý tưởng chứng minh:" không hình có trần 50 theo NT-DSFA-16 c; `deck_lint.py` chỉ biết trần 40. `s02-04` có hình, 25/30, không cần ngoại lệ |
| `STRUCT` | `s01-05`, `s01-07`, `s01-10`, `s02-06`, `s03-05`, `s04-06`, `s06-02`, `s07-11` | hình chồng lớp `figure.handrun-stack` gồm nhiều `<img>` trong một `figure`; `s05-05` không còn hình (cổng T6) |
| `INLINEREL` | ô bảng `s06-03` ($\mathrm{SIM}\ge\ldots$, $\mathbb E\widehat s=s$), `s06-04` ($\pi_1,\ldots,\pi_{j-1}\notin S$); dòng `s02-01` (công thức hiển thị $0\le j\le\ell-k$), `s07-12` (cận $\le n\min(qC,L)$) | mỗi công thức nội dòng có đúng một quan hệ trên các dòng chữ (đã tách theo cổng T5); nếu công cụ vẫn báo trên ô bảng tổng kết, đó là kết quả của bài, không thay chữ |
| `NOTECOPY` | khối phát biểu (`s02-01`, `s02-03`, `s03-07`, `s03-08`, `s04-09`, `s05-08`, `s05-12`, `s05-13`) | khối phát biểu được miễn; ba câu ngoài khối cổng nêu (`s02-03`, `s04-06`, `s05-01`) đã viết lại; nếu công cụ báo câu khác, người viết deck đổi câu |
| `CELL6` | không dự kiến ngoài trang được miễn | ô dài nhất ngoài bảng tổng kết, "Bài tập về nhà" và "Tổng kết: …" có 6 từ (`s04-08` "ghép theo chỉ số: …", `s05-14` "chệch theo $r$; không chệch theo $f(r)$") |
| `PARA2`, `LINE20` | không dự kiến | "Đầu vào:" và "Đầu ra:" trên hai dòng; đề recitation (a)(b)(c) thành danh sách hay dòng riêng; câu dài đã tách (cổng T5) |
| `STRANDFIG`, `STRANDQ`, `THESIS22`, `OBJ12`, `TITLE16`, `LEAD25`, `SVGLABEL5`, `FIG30` | không dự kiến | mỗi mạch nội dung có ít nhất hai hình và một "Câu hỏi:"; luận điểm 21 âm tiết; mục tiêu ≤ 10 âm tiết; tiêu đề ≤ 12 âm tiết; lead ≤ 20 âm tiết; mọi nhãn hình ≤ 5 âm tiết; mọi trang có hình ≤ 30/30 |
| `LISTW` | `s02-05` (dòng 41 ký tự, một cột), `s05-10` (60), `s07-10` (57) | listing một cột, vừa bề rộng khung (mục 4.1); `chk-sb-listing-05.py` chỉ áp trần 37 cho cột của listing hai cột |

## 12. Chỗ lệch kế hoạch và nguồn

1. **Tên bài và tên mạch** theo ghi chú công bố 9455921 (NT2): "tập shingle" thay "shingling"; tên mạch 2–5 là tên mục `##` 2–5 của ghi chú.
2. **Số trang 72 + 13** thay 66 + 13 (dàn ý §4.3; 72 + 11 ở cổng, recitation 13 từ vòng 1):
   - mạch 1: 11 thay 9, vì NT-DSFA-14 đòi bước ví dụ và ứng dụng cho cả hai bài toán (thêm `s01-08`, `s01-11`); `s01-10` là ví dụ quy mô của bài toán 2, ngoài ví dụ tính tay `s01-07` của mạch;
   - mạch 3: 11 thay 8, vì cải tiến có listing, chạy tay, cài đặt (vòng 2), phản ví dụ trùng mã, mệnh đề, chi phí và bài tập riêng;
   - mạch 4: 14 thay 16, vì ví dụ 120 hoán vị nằm trên hình của `s04-09` và recitation 05.12, Bổ đề 05.15 gộp vào bước *xác suất* của `s04-10`;
   - mạch 6: 9 thay 6, vì bài học của Bài 02–04, 08–09 thêm trang tổng hợp bất biến và chi phí (`s06-04`) và bài tập tổng hợp có lời giải hiện dần (`s06-05`), và trang "Bài tập về nhà" chuyển từ recitation vào Tổng kết (`s06-07`, NT-DSFA-10, quyết định điều phối viên theo cổng T1);
   - recitation 13 bằng dàn ý: Bài tập 05.12 dùng hai trang (một bảng gồm giao, hợp, số hoán vị trùng và Jaccard); Bài tập 05.17 dùng bốn trang (đề, listing MAP/REDUCE, tính đúng và cận, chạy tay có hình, vòng 1); trang bài tập về nhà không còn ở recitation.
3. **Số và khối** theo ghi chú: $n=256$ (dàn ý ghi 250); số ví dụ, mệnh đề theo ghi chú (Ví dụ 05.8 là bốn tập, 05.11 là hai hoán vị, 05.15 là vết quét hàng, 05.17 là tám hàng; Mệnh đề 05.31 và Nhận xét 05.32 có trong ghi chú, không có trong dàn ý).
4. **Mục tiêu 3** trên mặt trang rút thành "Tính chữ ký MinHash, chọn độ dài chữ ký" (10 âm tiết), vì OBJ12 giới hạn 12; ghi chú giữ câu 14 âm tiết.
5. **Câu hỏi của mạch 3, 4, 5** lệch dàn ý, đặt trên trang ▶ (NT33 cho phép câu hỏi là một bước của ví dụ):
   - mạch 3: dàn ý hỏi chiều thay đổi của Jaccard khi trùng mã; storyboard hỏi Jaccard sau chuẩn hóa. Chiều "tăng" có ở `s03-07` và ghi chú diễn giả của `s03-10`; chiều "giảm" (hai phần tử của giao trùng mã) không có trên mặt trang (mục 14);
   - mạch 4: dàn ý hỏi $\Pr[h(S_1)=h(S_4)]$; số $80/120$ nằm trên hình `s04-09` và recitation 05.12, câu hỏi chuyển sang $\widehat s$ với hai hoán vị để bắt nhầm lẫn ước lượng với giá trị thật;
   - mạch 5: dàn ý hỏi khởi tạo bằng 0; điểm này nằm trên mặt trang `s05-04` (dòng "Lưu ý:", vòng 2; trước đó ở trang cài đặt đã gộp) và ghi chú diễn giả `s05-06`, câu hỏi chuyển sang bước *giữ giá trị nhỏ hơn* ở hàng d.
6. **Ví dụ 05.5** ("touch down" và "touchdown") chỉ ở ghi chú diễn giả `s03-03`; Tình huống 05.2 ở ghi chú diễn giả `s06-05`; phần Đọc thêm của ghi chú (đa tập, shingle theo từ dừng) không vào deck.
7. **Trang ▶ của TẠO-TẬP-SHINGLE và TẠO-TẬP-MÃ** dùng hình chồng lớp thay bảng vết, vì bảng vết chứa nhiều chuỗi chữ làm vượt trần 30; mỗi lớp là một lượt, nên vẫn một bước một dòng (NT23). Trang ▶ của TÍNH-CHỮ-KÝ (`s05-05`) chỉ dùng bảng vết; hình H15 bỏ vì lặp trạng thái của bảng (cổng T6, NT30).
8. **Bảng tổng kết** giữ cột "Vì sao đúng" (một dòng mỗi ô), không đổi thành cột "Giả thiết không được bỏ" của dàn ý §4.3 và tiền lệ Bài 08 (quyết định điều phối viên, cổng T2). Khi giả thiết là lý do đúng, ô nêu giả thiết trước dấu hai chấm: "$\pi_i$ đều, độc lập: đầu hợp thuộc giao", "khởi tạo $+\infty$: bất biến trên $P$"; giả thiết của bảo đảm nằm trong ô "Bảo đảm" ("một lần thay:", "$g$ đơn ánh", "$f_i$ song ánh", "khi chia theo $\lfloor f(r)/m\rfloor$"); dòng "Giả thiết không được bỏ" cuối `s06-03` giữ các giả thiết còn lại. Bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí` của P4 gộp vào hai bảng này (cột "Ý tưởng" thay cột "Đầu vào", vì năm thuật toán có hai loại đầu vào, đã nêu ở `s01-06`, `s01-09`); cột "dùng khi" ở ghi chú diễn giả `s06-02`, `s06-03` để giữ trần 60.
9. **Nguồn ngoài ghi chú:** không. Mọi ứng dụng có nguồn trong ghi chú (§1.1, §1.2, Nhận xét 05.10, 05.21, 05.32); số "ít nhất $nC$" của `s06-04` suy ra từ Thuật toán 05.14 (mục 9).
10. **NT23 ở mạch 5** (cổng L2): mạch 5 có hai trang chạy tay, `s05-05` (Ví dụ 05.15, TÍNH-CHỮ-KÝ) và `s05-11` (Ví dụ 05.17, TÍNH-CHỮ-KÝ-THEO-NHÓM), vì NT-DSFA-14 bước 6 đòi mỗi listing một trang chạy tay ngay sau nó và quy tắc học phần đứng trên NT23. Ví dụ tính tay của mạch theo NT23 là `s05-05`; `s05-11` là chạy tay của cải tiến 2. Tương tự ở mạch 3, phản ví dụ trùng mã `s03-07` là phép tính hai dòng của mệnh đề, không phải ví dụ thứ hai.
11. **Cách viết cận** (cổng N3): mọi cận trên viết "tới" hay "không quá" (`s01-05`, `s01-10`, H1, H17, `s05-14` "cận trên" ở tiêu đề cột); số chính xác viết không kèm từ đó (dòng chữ ký của `s01-10`).
12. **Bất biến của MINHASH ở trang listing `s04-05`** (vòng 3): trang chi phí `s04-12` ở trần 40, nên bất biến và cách giữ đứng ở bước 6 thay bước 8 của NT-DSFA-14; bất biến cũng có ở bảng `s06-04`.

## 13. Đề xuất sửa ghi chú

Không phát hiện lỗi toán hay số trong ghi chú 9455921 khi tính lại (mục 9). Một điểm nhẹ:

| Mức độ | Vị trí | Vấn đề | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| nhẹ | Tóm tắt chương, gạch đầu dòng 2 | ghi thời gian TẠO-TẬP-MÃ là $O(\ell+wk)$, còn bảng chi phí Thuật toán 05.8 và §3.3 ghi $O(\ell+w^\ast k)$ | §3.3, đoạn "Chi phí" | viết $O(\ell+w^\ast k)$, hoặc giữ $wk$ kèm "$w^\ast\le w$" |
| nhẹ | Thuật toán 05.8 (CHUẨN-HÓA-KHOẢNG-TRẮNG), 05.14 (ƯỚC-LƯỢNG-JACCARD) | hai thủ tục con viết bằng một câu mô tả, không có vòng lặp và biến đếm; listing của deck chép theo nên thiếu bước (báo cáo vòng 2, vòng 3) | dòng 440 của ghi chú; listing `s03-04`, `s04-05` | viết thành vòng lặp: "$D^\ast\leftarrow$ chuỗi rỗng; với mỗi ký tự $x$ của $D$: nếu $x$ trắng, nối `␣` khi $D^\ast$ chưa kết thúc bằng `␣`; ngược lại nối $x$" và "$t\leftarrow0$; với $i=1..n$: nếu tọa độ $i$ trùng thì $t\leftarrow t+1$; trả $t/n$" (vòng 3, chờ tác giả) |

## 14. Điểm chờ điều phối viên

1. Chiều "giảm" của Jaccard khi trùng mã (dàn ý, câu hỏi mạch 3) không có trên mặt trang; điều phối viên đã quyết định không thêm ví dụ này (bản cổng, mục "Quyết định điều phối viên đã có"). Không mở lại.
2. Mạch 1 có hai ví dụ (`s01-07` tính tay, `s01-10` quy mô) vì mạch mở đầu chứa bước 1–3 của hai bài toán (NT-DSFA-14); `s01-10` là phép nhân quy mô. Mạch 5: mục 12.10.
3. Trần 50 của năm trang tính đúng và ý tưởng chứng minh cần ghi ngoại lệ `SYLL40` trong `review-log.md` khi dựng deck (mục 11).
4. Các trang lời giải recitation `s07-02`, `s07-04`, `s07-06` … `s07-08`, `s07-10` … `s07-11` mở bằng "Lời giải:" nên chịu trần 40, trang có hình trần 30 (mục 10).

## 15. Phản hồi cổng

Bản cổng `scratchpad/lec05/cong-storyboard.md` (0 chặn bàn giao, 4 nghiêm trọng, 12 trung bình, 10 nhẹ) và quyết định của điều phối viên (2026-12-23). Mọi mục đã xử lý; không mục nào bác bỏ.

| Mục | Xử lý |
|---|---|
| N1 `s01-07` câu hỏi mâu thuẫn lời giải | hỏi theo hai chiều đầu ra của Định nghĩa 05.1: "**Câu hỏi:** cách nào đạt hai chiều đầu ra?"; "**Lời giải:** (C); (A) gần 1 với văn bản dài, (B) về 0 khi đổi một ký tự."; ghi chú diễn giả nêu chiều nào mỗi phương án hỏng; mục 1, 8 sửa theo |
| N2 nhãn hình dài | H2 vẽ khối câu rút gọn ≤ 5 âm tiết ("Mưa lớn ở Hà Nội", "Phố ngập sâu", "Giao thông ùn tắc", nhãn "câu chèn"); rà mọi nhãn H1–H17 ở mục 5 (nhãn dài nhất 5 âm tiết), tách nhãn khẳng định của H4 thành hai nhãn; sửa câu của mục 0.11, 2, 10 |
| N3 cận viết như giá trị | `s01-10`: "tới $10^5$", "tới $5\cdot10^{16}$", "tới 579 ngày"; H1, H17: "tới …"; ghi chú diễn giả `s01-10` thêm cận dưới $\approx5\cdot10^4$ phép so một cặp; mục 12.11 |
| N4 `s03-08` giả thiết thành kết luận | "**Mệnh đề.** Nếu $g$ ngẫu nhiên, hai shingle khác nhau trùng mã với xác suất $\le1/B$, thì" + công thức; chú giải định nghĩa $N$; mục 4.3 sửa theo |
| T1 bài tập về nhà | chuyển thành `s06-07` "Bài tập về nhà", bảng `Mức | Bài tập` đủ 05.1–05.22, bài trên lớp ghi "(trên lớp)"; tham khảo thành `s06-08` với hai liên kết `lecture-note.md`, `exercises.md`; phần giảng 72, recitation 11; mục 0.2, 0.9, 1, 7, 10, 12.2 |
| T2 bảng tổng kết | theo quyết định điều phối viên: giữ cột "Vì sao đúng", nêu giả thiết trong ô khi giả thiết là lý do; ô TẠO-TẬP-SHINGLE "một lần thay: $\mathrm{SIM}\ge\ldots$"; mục 12.8 ghi lý do lệch dàn ý |
| T3 `s06-04` | cột `Kỳ vọng hay cố định | Xấu nhất`; bất biến của CHỮ-KÝ-HOÁN-VỊ: "MINHASH, trước lượt $j$: $\pi_1,\ldots,\pi_{j-1}\notin S$"; bất biến TẠO-TẬP-SHINGLE viết lời |
| T4 $R'$ | định nghĩa ở dòng "Đầu vào" của `s05-04` và ở ô bảng `s05-07` ("$R'$ hàng có ô 1"); mục 1 sửa thành $nC+nR'+nL$ |
| T5 lint | INLINEREL: tách quan hệ ở `s01-10`, `s02-02`, `s02-08`, `s03-04`, `s03-07`, `s03-08`, `s03-10`, `s04-10`, `s04-11`, `s07-10`; PARA2: "Đầu vào:"/"Đầu ra:" hai dòng ở bốn trang listing, đề và lời giải recitation tách dòng (`s07-01`, `s07-05` danh sách, `s07-06`, `s07-10`); LINE20: `s01-05` (20), `s02-04` (bước 1 viết lại), `s05-14` (số kho vào cột bảng), `s07-03`, `s07-05`, `s05-12` (vế xác suất thành công thức hiển thị); NOTECOPY: viết lại ba câu mặt trang và các câu ghi chú diễn giả kiểm ra; mục 11 cập nhật. Kiểm lại bằng ba script của người gác cổng: không còn báo |
| T6 biên trần | mọi trang cổng nêu nay cách trần ≥ 3 (mục 10); `s05-05` bỏ H15, giữ bảng vết (trần 40, đang 30) |
| T7 listing rộng | `s05-10` một cột 13 dòng; listing hai cột viết thành hai khối, chú thích dài đứng dòng riêng trước câu lệnh, mọi dòng ≤ 37 ký tự; thêm "ℓ* ← số ký tự của D*" vào TẠO-TẬP-MÃ (bước *chuẩn hóa*); quy ước ở mục 2 |
| T8 H1 lộ lời giải | H1 chỉ vẽ bài toán (kho, cặp, phép so mỗi cặp, tổng, ngày); tập mã và chữ ký để cho H17 |
| T9 "đáp án" | ghi chú diễn giả `s02-06`, `s03-05`, `s05-05` viết "nhầm lẫn thường gặp: …"; mục 0.8 sửa "đáp án" thành "lời giải" |
| T10 `s05-11` | bảng chuyển thành hàng theo nhóm ($i=1$: hàng 0–3; $i=2$: hàng 4–7; *trả chữ ký*); fragment theo thứ tự listing |
| T11 nhắc lại phương sai | `s01-02` thêm "Chỉ báo xác suất $p$: phương sai $p(1-p)$; biến độc lập: phương sai cộng." (đo 38/40; "$\binom C2$ cặp" chuyển sang ghi chú diễn giả, đã có trên `s01-10`) |
| T12 nguồn ngẫu nhiên | `s05-12`: "Nếu $f$ đơn ánh, thứ tự trong nhóm đều, thì" và "$f$ đều trong mọi song ánh"; `s06-01`: "hàm băm độc lập, cảm sinh hoán vị đều"; `s04-09`: "Nếu $\pi$ chọn đều và $S\cup T\ne\varnothing$ thì" |
| L1 bản đồ mục tiêu | mục 7 sinh lại từ trường "Mục tiêu" của từng trang |
| L2 NT23 mạch 5 | mục 12.10 |
| L3 luận điểm bìa | "Tập các đoạn ngắn đo mức giống nhau của hai tài liệu, và dãy số ngắn ước lượng được mức đó." (21 âm tiết, nêu cả hai bước) |
| L4 chữ hoa sau "Trực quan." | sửa ở `s03-08`, `s04-02`, `s04-09`, `s04-11`, `s05-02` |
| L5 `s03-02` | hàng xếp theo $k$ (4, 5, 9); dòng chú giải "27: chữ cái và dấu cách; 20: ký tự thường gặp."; bỏ so sánh với $2^{32}$ khỏi ô (chuyển sang ghi chú diễn giả) |
| L6 dữ kiện thay số | `s05-09`: "$n=256$, $R=2^{32}$:"; `s05-08`: "$\beta=0$" |
| L7 "Trực quan." của chi phí | `s05-07` không còn chỗ (36/40 sau khi thêm $R'$); dòng đặt ở `s05-14`: "**Trực quan.** Theo nhóm, mỗi ô 1 cập nhật một tọa độ thay vì $n$."; ghi chú diễn giả `s05-07` nối tới nó bằng tên trang, không chỉ hướng |
| L8 ghi chú diễn giả chép ghi chú, chỉ hướng | bỏ "chứng minh ở trang sau", "trang trước"; viết lại các câu `chk-sb-chep-05.py` báo ở `s01-10`, `s02-06`, `s04-02`, `s04-03`, `s04-05`, `s04-09`, `s04-10`, `s04-12`, `s05-02`, `s05-03`, `s05-04`, `s06-01`, `s06-05`; ba câu còn báo (`s01-09`, `s05-06`, `s05-07`) là định nghĩa mô hình ngắn, người viết deck diễn đạt lại khi viết đủ câu (quy ước mục 2) |
| L9 `s01-09` | Đầu vào "lưu theo phần tử"; Đầu ra "phương sai giảm theo $n$"; đo 37/40 |
| L10 giới hạn còn lại | nhãn H17 "cả kho: $1{,}28\cdot10^{14}$ phép so" trên mặt trang `s06-01`; ghi chú diễn giả nêu $1{,}48$ ngày |

## 16. Phản hồi vòng 1

Tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong1.md` và phân loại của điều phối viên (2026-12-23). Thứ tự xử lý: mạch 7, mạch 6, mạch 1, rồi mọi chỗ "không rút ra được từ trang chiếu" của mạch 2–5. Mỗi hình có khẳng định trên mặt trang, đã đếm (NT30); nhãn ≤ 5 âm tiết.

| Báo cáo | Mục | Quyết định | Trang |
|---|---|---|---|
| mạch 7 | lead không nêu ý đồ | chấp nhận: lead "Tính Jaccard, kiểm MinHash bằng đếm, xem hàm băm kém làm lệch, rồi chia hàng cho nhiều máy."; keys theo bốn bài | `s07-00` |
| mạch 7 | lời giải 05.7 chỉ là số | chấp nhận: hình H20 (ma trận 0/1, nhãn X, Y, Z), dòng khẳng định $\mathrm{SIM}=2/5$; "Nhắc lại:" $x/(x+y)$ ở đề | `s07-01`, `s07-02` |
| mạch 7 | 05.12: bốn chỗ không rút ra được (vai "đứng đầu hợp", 120 hoán vị, nối Định lý 05.16) | chấp nhận: bảng `Cặp | Giao | Hợp | Trùng | SIM`, dòng "trùng khi phần tử đứng đầu hợp thuộc giao", "$120/\lvert S\cup T\rvert$ lần", "Trùng$/120=\mathrm{SIM}$: Định lý 05.16"; "Nhắc lại:" MinHash ở đề | `s07-03`, `s07-04` |
| mạch 7 | 05.14: vết không trực quan; vì sao song ánh cần | chấp nhận: `s07-06` thành ▶ (hàng *khởi tạo*, ô giảm in đậm, mỗi hàng một fragment); H21 (ba hàm gộp hàng, $\gcd$), "Song ánh cho một hoán vị: giá trị nhỏ nhất là MinHash.", phản ví dụ $f_2$; `s07-08` đếm trùng có cột độ lệch | `s07-05` … `s07-08` |
| mạch 7 | 05.17: "min trên hợp bằng min của các min" không rút ra được; không có hình | chấp nhận: dùng hai trang còn trống: listing MAP/REDUCE (`s07-10`), công thức có chú giải và cận (`s07-11`), chạy tay H22 ba lớp (`s07-12`); số khớp `exercises.md` ("Kiểm tra lại") | `s07-09` … `s07-12` |
| mạch 6 | A1 vấn đề trung tâm trước bảng | chấp nhận: `s06-01` mở bằng câu hỏi trung tâm, ba dòng kết quả có số, H17 mở rộng (tập shingle, $1/195$, "Bài 06: cặp ứng viên") | `s06-01` |
| mạch 6 | A2–A4 bảng không kể đủ một thuật toán; cải tiến sửa gì | chấp nhận trong số trang hiện có: bảng thứ nhất thay bằng bản đồ H18 hiện dần, câu hỏi "mỗi cải tiến sửa giới hạn nào?"; "Bảng tổng kết" một bảng năm hàng `Thuật toán | Bảo đảm | Vì sao đúng`, giả thiết trong ô | `s06-02`, `s06-03` |
| mạch 6 | A5–A6 bất biến, chi phí, ký hiệu | chấp nhận: năm hàng `Thuật toán | Bất biến | Chi phí | Bộ nhớ`, dòng "Ký hiệu:" | `s06-04` |
| mạch 6 | A7 tập rỗng gắn tình huống thật; A8 câu hỏi tự kiểm tra và bài về nhà theo mục tiêu | chấp nhận: mẩu tin 7 ký tự, $k=9$; bốn câu hỏi mới (lời giải ở ghi chú diễn giả); bảng bài về nhà theo mục tiêu | `s06-05` … `s06-07` |
| mạch 1 | $10^5$ phép so, 1 ns, hai bài toán không rút ra được | chấp nhận: H1 bốn lớp (tập ~$50\,000$ mã, trộn, 1 ns, hai hộp bài toán) | `s01-05` |
| mạch 1 | (A) có vẻ tốt hơn; (C) vì sao đạt; $3/7$ có lớn không | chấp nhận: H3 thêm cột "khác hẳn" (`ab`, `ba`), "2 đoạn bị phá", "tách được?"; lời giải nêu chiều hỏng của (A), (B) | `s01-07` |
| mạch 1 | đầu ra bài toán 1, ký hiệu đổi so với Bài 01, ứng dụng | chấp nhận: đầu ra hai chiều; bỏ H2 (lặp ghi chú diễn giả); dòng "Ký hiệu:" có "(Bài 01: $N$)"; bảng ứng dụng có cột "Vai trò" | `s01-02`, `s01-06`, `s01-08` |
| mạch 1 | chữ ký và $\widehat s$ không rút ra được | chấp nhận: đầu ra "tỷ lệ tọa độ trùng $\widehat s$: kỳ vọng $\mathrm{SIM}$"; H19 chữ ký ba tập, $\widehat s=1/2$ so với $1/4$, hai thanh phép so | `s01-09`, `s01-10`, `s01-11` |
| mạch 2 | vì sao tập, khác tập ký tự và cả chuỗi | chấp nhận: định nghĩa lên trước trang trực quan; dòng "$k=1$: tập ký tự; $k=\ell$: cả chuỗi."; phản ví dụ `abab`, `baba` | `s02-01` |
| mạch 2 | vì sao luôn "nhiều nhất $k$" | chấp nhận: khoảng vị trí bắt đầu $p-k+1..p$; H4 thêm khối $k=3$ | `s02-02` |
| mạch 2 | hình Venn cho hai hiệu | chấp nhận: H23, trang có hình 28/30 | `s02-04` |
| mạch 2 | chịu được một lần sửa đến mức nào; chứng minh thiếu chiều | chấp nhận: bảng $k=1,2,3$ và dòng quy mô $0{,}9996$; hai hiệu cả hai chiều, đẳng thức giao, hợp | `s02-03`, `s02-04` |
| mạch 2 | vì sao bảng băm; câu hỏi lộ đáp số | chấp nhận: dòng ý tưởng nêu vai bảng băm; câu hỏi "lượt nào không chèn, danh sách có mấy phần tử"; H5 thêm bộ đếm, "từ $j=0$" | `s02-05`, `s02-06` |
| mạch 2 | tính đúng, chi phí chưa đối chiếu bài toán; giới hạn mở mạch 3 | chấp nhận: *kết thúc* gồm $\ell<k$; hàng *khởi tạo*, tốt nhất, "gấp chín tài liệu"; đối chiếu $O(\ell k)$ ở ghi chú diễn giả | `s02-08`, `s02-09` |
| mạch 3 | tập lớn cỡ nào; "Jaccard cao giả" chưa minh họa; vì sao $k=9$ không như $k=4$ | chấp nhận: "Tập 9-shingle: $449\,928$ byte, gấp chín tài liệu."; ô "Jaccard cao, tài liệu lạ"; "$k$ nhỏ: tài liệu lạ chung nhiều shingle."; "Cùng 4 byte như 4-shingle, …" | `s03-01` … `s03-04` |
| mạch 3 | vì sao $g$ chung cả kho; chuẩn hóa phải đứng trước | chấp nhận: "cùng shingle, cùng mã ở mọi tài liệu"; lời giải `s03-06` so với tập mã khi chưa chuẩn hóa ($1/3$) | `s03-04`, `s03-06` |
| mạch 3 | (B) trục số cho $k$; (C) hình ánh xạ trùng mã | chấp nhận: H24 thay bảng ba hàng (27/30); H25 thay dòng $g(\cdot)$ (24/30) | `s03-03`, `s03-07` |
| mạch 4 | bài tập bỏ câu (c) của 05.3 | chấp nhận: dòng (c) $\mathbb E=1/4$, $\operatorname{Var}=1/16$ (phép tính ở ghi chú diễn giả) | `s04-13` |
| mạch 3 | vì sao đơn ánh giữ Jaccard; số cặp trùng; giới hạn mở mạch 4 | chấp nhận: "Đơn ánh: giao, hợp giữ số phần tử."; công thức $\binom u2\cdot\frac1B$, $u\le2\cdot49\,992$; "So hai tập mã vẫn tới $10^5$ phép so." | `s03-07` … `s03-09` |
| mạch 4 | lead, quy mô ma trận, vai $x$ và hàng Z | chấp nhận: lead nêu bài toán 2; H9 thêm quy mô; chú giải "$x=\lvert S\cap T\rvert$", "Trực quan." xác suất $x/(x+y)$; H10 thêm "hợp: $x+y$" | `s04-00` … `s04-02` |
| mạch 4 | ý tưởng chưa gắn loại hàng; hạng chưa định nghĩa; vì sao nhiều hoán vị | chấp nhận: H11 dải loại hàng cho hai cặp; dòng định nghĩa $\operatorname{rank}_\pi$; "Một hoán vị chỉ cho trùng hay khác; chữ ký … cho tỷ lệ tọa độ trùng" | `s04-03`, `s04-04` |
| mạch 4 | bất biến MINHASH; SIM của bảng chạy tay | chấp nhận: dòng "**Bất biến:**"; cột SIM viết $x/(x+y)$ | `s04-05`, `s04-07` |
| mạch 4 | giả thiết "đều", bước đổi chỗ, phản ví dụ hoán vị cố định | chấp nhận: "chọn đều trong $R!$ hoán vị"; bước *xác suất* nêu đổi chỗ; "**Lưu ý:**" $\pi$ cố định; H12 "đổi chỗ a, c" | `s04-09`, `s04-10` |
| mạch 4 | sai số: vai từng số hạng, độc lập | chấp nhận: chú giải mới, $\sqrt{\operatorname{Var}}\le1/(2\sqrt n)$, phản ví dụ một hoán vị dùng $n$ lần | `s04-11` |
| mạch 4 | chi phí chỉ xấu nhất | chấp nhận: cột tốt nhất $nC$ | `s04-12` |
| mạch 5 | lead chưa nêu giới hạn hoán vị | chấp nhận: lead "Hoán vị của $2^{32}$ mã quá lớn để lưu; …" | `s05-00` |
| mạch 5 | "hàng" của SIG lẫn với hàng ma trận; nối chữ ký mạch 4 | chấp nhận: "tọa độ" trên mặt trang và ghi chú; fragment cuối "Đổi giá trị về phần tử: chữ ký của mạch 4." | `s05-05` |
| mạch 5 | vì sao $+\infty$ | chấp nhận: ô "với 0, mọi $\widehat s=1$" | `s05-06` |
| mạch 5 | chọn nhóm; tọa độ rỗng làm lệch | chấp nhận: dòng *chọn nhóm*; fragment $S_4=\{7\}$: $1/2$ khi đếm $\infty$, $0$ khi bỏ | `s05-11`, `s05-12` |
| mạch 5 | sai lệch theo nhóm không rút ra được | chấp nhận: bảng hai cột "Kỳ vọng: trung bình" và "SIM: theo cỡ hợp" có phép tính | `s05-13` |
| mạch 5 | cột "không chệch khi" mơ hồ | chấp nhận: "nhóm theo $f(r)$, không theo $r$" | `s05-14` |
| toàn bài | trung vị và trần sau khi thêm chữ | chấp nhận: đo lại; dời chữ phụ sang ghi chú diễn giả ở `s01-02`, `s01-06`, `s02-10`, `s03-07`, `s05-06`, `s05-15`, `s06-07`, `s07-04`, `s07-06`; trung vị 29,5 và 30 | mục 10 |

## 17. Đề xuất vòng 1 chưa làm

Các đề xuất dưới đây thuộc loại điều phối viên giữ lại cho tác giả.

| Đề xuất | Báo cáo | Lý do chưa làm |
|---|---|---|
| dời từng bài recitation về cuối mạch tương ứng; bỏ hay đổi chỗ mạch 7 | mạch 7, toàn bài | đổi cấu trúc mạch; chờ tác giả |
| lead mạch viết thành câu hỏi | mạch 4, toàn bài | NT12 và CLAUDE.md của học phần: lead là câu khẳng định |
| gộp `s03-02` với `s03-04` và thêm trang cài đặt cho TẠO-TẬP-MÃ | mạch 3 | gộp/thêm trang; phần giảng đã 72; điểm cài đặt ở ghi chú diễn giả `s03-05` (đã làm ở vòng 2, mục 18) |
| gộp `s04-01` với `s04-02`; tách `s04-12` thành hai trang | mạch 4 | đổi số trang; phần giảng đã 72 |
| bỏ `s05-06`, thêm trang ví dụ sai lệch theo nhóm; dời `s05-09` lên sau `s05-02` | mạch 5 | gộp/thêm/đổi mã trang; nội dung sai lệch đã vào bảng `s05-13`; dời `s05-09` đổi thứ tự bước NT-DSFA-14 (kết quả phụ đặt sau chi phí) |
| hình phân phối của $\widehat s$ theo $n$ ở `s04-11` | mạch 4 | xác suất nhị thức của hình không có trong ghi chú (P1, báo cáo cũng nêu); trang chữ 37/40, thêm hình hạ trần xuống 30; cần tác giả thêm câu vào ghi chú §4.4 |
| tách `s04-12` thành trang "Giới hạn: hoán vị tường minh" có hình | mạch 4 | thêm trang; phần giảng đã 72 |
| hình 120 hoán vị cho `s07-04` | mạch 7 | trang 29/40; hình hạ trần xuống 30 và bảng sáu cặp phải bỏ |
| lời giải câu hỏi tự kiểm tra trên mặt trang | mạch 6 | NT15: lời giải ở ghi chú diễn giả |
| bỏ `s06-04` để dành chỗ | mạch 6 | cổng đã quyết giữ trang bất biến và chi phí |
| đổi cột "Vì sao đúng" thành "Giả thiết không được bỏ" | mạch 6 | cổng T2 đã quyết giữ cột |
| ví dụ Jaccard giảm khi trùng mã | mạch 3 | cổng đã quyết không thêm |
| đổi bài cuối mạch 5 từ 05.5 sang 05.6(b) (tọa độ rỗng), đưa 05.5 về nhà | mạch 5 | báo cáo nêu là tùy chọn và giữ 05.5; đổi bài cuối mạch đổi bản đồ bài tập (mục 0.9, `s06-07`); chờ tác giả |

## 18. Phản hồi vòng 2

Tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong2.md` và phân loại `phan-loai-sb-v2.md` của điều phối viên (2026-12-23). Thứ tự xử lý: mạch 5, mạch 6, mạch 3, mạch 4, rồi mạch 1, 2, 7 và mọi chỗ "không rút ra được từ trang chiếu". Điều phối viên cho gộp trang để thêm trang trong trần 72 + 14; nhờ đó hai đề xuất gộp mà vòng 1 để "chưa làm" chỉ vì "phần giảng đã 72" được làm ở vòng này (mạch 3, mạch 5). Mã trang dưới đây là mã mới (bảng đổi mã ở mục 20).

| Báo cáo | Mục | Quyết định | Trang |
|---|---|---|---|
| mạch 5, toàn bài | chia theo giá trị băm không kể lại được vì sao hết chệch | chấp nhận: trang mới "Cải tiến: chia nhóm theo giá trị băm" với H26 (hai dải "theo mã hàng" / "theo giá trị" trên $S_1,S_2$ của tám hàng; $1/3$ so với $1/2$); mặt trang nêu phép thay *chọn nhóm*, kết luận $\mathbb E[\widehat s]=s$ và cận $1/(2\sqrt n)$ không áp dụng | `s05-13` |
| mạch 5, toàn bài | trang cài đặt chỉ có chữ | chấp nhận: bỏ trang cài đặt; dòng "**Lưu ý:** khởi tạo 0 cho mọi $\widehat s=1$." lên listing, `math.inf`, chỉ số từ 0, đầu ra `tinh_chu_ky` vào ghi chú diễn giả | `s05-04` |
| mạch 5 | lead và trang mở không nêu giá phải trả | chấp nhận: lead nêu $1{,}7\cdot10^{10}$ byte; H13 thêm dải mờ "mạch 4: $\pi$", "a trước d", dải $f_2$ để trống, hai hộp góc lưu trữ | `s05-00`, `s05-01` |
| mạch 5 | định nghĩa SIG không nối với MinHash | chấp nhận: dòng "Cột $S_1$: $\min(1,4)$ là $f_1(\mathrm a)$; a là MinHash", "Trực quan. Ô là $f_i$ của MinHash." | `s05-02` |
| mạch 5 | ý tưởng quét hàng chỉ là chữ | chấp nhận: H14 vẽ lại trên hàng c với lưới trước/sau thật; "Nhắc lại: $K(r)$" | `s05-03` |
| mạch 5, toàn bài | bảng vết bộ bốn số khó đọc, không nối với chữ ký mạch 1 | chấp nhận: bảng lưới theo cột $S_1..S_4$, ô vừa giảm in đậm có viền, ô đã so mà giữ gạch dưới, hàng *khởi tạo* và hàng "chữ ký mạch 4" | `s05-05` |
| mạch 5 | tính đúng không khép bất biến với định nghĩa | chấp nhận: duy trì và kết thúc viết lại theo Định nghĩa 05.22 | `s05-06` |
| mạch 5, toàn bài | chi phí thiếu bộ nhớ và trường hợp | chấp nhận: bảng `Bước \| Lần \| Mỗi lần`; dòng $nL$ mọi thứ tự, bộ nhớ $nC+n$; "Ma trận đầy đủ: thêm $RC$ phép đọc." | `s05-07` |
| mạch 5 | trang $\gcd$ chỉ có chữ | chấp nhận một phần: tiêu đề "Ý tưởng chứng minh: hàm affine là song ánh", hai bước $\gcd=1$ / $d>1$ với phản ví dụ $\alpha=2$, $R=4$, dòng hệ quả lên SIG, Lưu ý $13/20$; dời trang lên sau `s05-02` ở mục 19 | `s05-08` |
| mạch 5 | một nhóm là một MinHash nhỏ | chấp nhận: H16 chỉ tính trọn cột $S_1$, nhãn "MinHash nhỏ", "ba tập mới" | `s05-09` |
| mạch 5 | trùng tên tập giữa hai ví dụ | chấp nhận: "Ba tập mới, tám hàng…", dòng $S_4=\{7\}$ | `s05-11` |
| mạch 5, toàn bài | đầu ra mạch nói "không chệch" khi thuật toán chia theo mã hàng | chấp nhận: điều kiện Mệnh đề 05.31 viết lại, hàng "$=1/2$", dòng "Chia theo mã hàng: nhóm nhỏ vẫn được một phiếu, nên kỳ vọng lệch SIM."; bảng mạch sửa theo | `s05-12`, mục 1 |
| mạch 5 | so sánh không khớp listing | chấp nhận: "chệch theo $r$; không chệch theo $f(r)$" | `s05-14` |
| mạch 5 | bài tập không khép vòng | chấp nhận: lời giải nêu thứ tự cảm sinh c, b, a, e, d và MinHash a, c, b, c | `s05-15` |
| mạch 6 | vấn đề trung tâm không nêu lại bài toán 1 | chấp nhận: hộp hai câu hỏi; "Tập mã: thay một ký tự, Jaccard $\ge0{,}9996$"; "$n=256$: …$\le1/32$"; H17 thêm $\lvert A\rvert$, "1 ns" | `s06-01` |
| mạch 6 | bản đồ H18 không tự kể được | chấp nhận: ba lớp (kích thước, ngoặc "bài toán 1/2", tên thủ tục con, H16 thu nhỏ; bảo đảm theo nhánh và bốn mũi tên đỏ "giới hạn?" kể cả mũi tên nối hai bài toán; số ví dụ; nhãn giới hạn); lời giải "mỗi mũi tên đỏ là giới hạn của bước trước; bước sau sửa nó." | `s06-02` |
| mạch 6 | ô bảng tổng kết lẫn tính chất với bảo đảm | chấp nhận: sửa ô, bỏ "bền với khoảng trắng" | `s06-03` |
| mạch 6 | ký hiệu chi phí chưa đủ | chấp nhận: "$O(w^2k)$ xấu nhất"; số hạng đóng khung; "Ký hiệu: $C$ cột, $R$ mã, $R'$ hàng có ô 1, $L$ ô 1." | `s06-04` |
| mạch 6 | bài tập tổng hợp thiếu nhóm rỗng, lộ lời giải | chấp nhận: mỗi hàng hai lượt fragment, hàng thứ tư nhóm rỗng chung ($S_1$, $S_4$ tám hàng); lời giải "sai ở hai tập rỗng và nhóm rỗng; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC sửa cả hai." | `s06-05` |
| mạch 6 | câu 4 mất vế không chệch | chấp nhận: Q4 "Quét hàng: chi phí theo $n$ và điều kiện không chệch?"; Q3 hàm $(2r+1)\bmod5$; lời giải ở ghi chú diễn giả | `s06-06` |
| mạch 3, toàn bài | thứ tự "được báo" thay vì "thấy"; hai trang ý tưởng tách rời | chấp nhận: gộp thành "Ý tưởng: ba quyết định trước khi cắt cửa sổ" với H7 mang số của bài báo; trang chọn $k$ lên trước; thêm trang cài đặt "Cài đặt: chuẩn hóa trước khi cắt" với H27 (câu tự kiểm tra 2 của §3.3) | `s03-02`, `s03-03`, `s03-06` |
| mạch 3 | H6 không cho thấy cái giá bộ nhớ | chấp nhận: dấu "bản kia: `↵a`", hai thanh kích thước | `s03-01` |
| mạch 3, toàn bài | H24 hai cơ số gây nhầm, thiếu điểm so | chấp nhận: một cơ số 20, chấm "thư: $2\,000$", "gấp 1 600", vùng "băm có thể trùng"; dòng `ab`, `ba` với $k=1$ | `s03-02` |
| mạch 3 | chạy tay dùng bảng chỉ số, không thấy $g$ đơn ánh | chấp nhận: H8 lưới $4\times4$ "16 mã khác nhau"; lời giải nêu cả Jaccard trước chuẩn hóa $1/3$ | `s03-05` |
| mạch 3 | trùng mã thiếu đối chứng; $N$ không định nghĩa | chấp nhận: H25 cột đơn ánh, "đổi $1/6$"; Mệnh đề nêu giả thiết xác suất $\le1/B$, chú giải $N$, dòng thay số $B=2^{32}$, "Trực quan. Khoảng một lần trùng." | `s03-07`, `s03-08` |
| mạch 3 | bài tập | chấp nhận: tiêu đề "Bài tập: độ dài shingle và trùng mã", câu (a), (c) trên lớp, (b) về nhà ở ghi chú diễn giả | `s03-10` |
| mạch 4 | lead, ma trận đặc trưng, ba loại hàng không rút ra được | chấp nhận: lead nêu $n$ thay $10^5$ phép so; H9 nhãn "$R=5$ hàng", "lưu theo hàng"; nhiệm vụ trên cặp $S_1,S_3$ và $S_2,S_4$; nhãn hạng H11 | `s04-00` … `s04-03` |
| mạch 4 | định nghĩa chữ ký, listing | chấp nhận: $\sigma$ thành công thức hiển thị có `\underbrace`; Đầu vào $\lvert U\rvert=R$; Bất biến mới; Giả thiết vào ghi chú diễn giả | `s04-04`, `s04-05` |
| mạch 4 | chạy tay, cài đặt, định lý | chấp nhận: "không chứa $2/3$"; "ghép theo chỉ số: (a,b), (b,a) cho $\widehat s=0$"; "Trực quan." mới, màu H12; bước ý tưởng chứng minh ngắn lại, Lưu ý hai phản ví dụ | `s04-07` … `s04-10` |
| mạch 4 | sai số, chi phí, bài tập | chấp nhận: chú giải và dòng thay số; bảng `Việc \| Tốt nhất \| Chạy tay \| Xấu nhất` có hàng "so một cặp", 15 phép kiểm tra; "$\widehat s\in\{0,1/3,2/3,1\}$" | `s04-11` … `s04-13` |
| mạch 1 | H1, H3, H19 nhãn | chấp nhận: "mỗi vị trí: một phần tử", "để đo Jaccard", "để so nhanh"; "`ab` ở 0 và 4", "tập giữ một", "hợp: 7"; H19 chồng lớp với "tập: cố định", "chữ ký: ngẫu nhiên", "$n$ lớn: lệch ít", "giá trị băm" | `s01-05`, `s01-07`, `s01-10` |
| mạch 1, toàn bài | định nghĩa $k$, đầu ra bị cắt | chấp nhận: Mô hình "phần tử dài $\le k$; $O(\ell k)$"; Đầu vào bài toán 2 "đọc theo phần tử kèm tập chứa nó" | `s01-06`, `s01-09` |
| mạch 2 | lead, định nghĩa, cửa sổ | chấp nhận: lead "thay ký tự"; định nghĩa $\ell$, $\lvert S_k\rvert\le w$, dòng $k=1$ / $k=\ell$; "Gần hai đầu chuỗi, ít hơn $k$." | `s02-00` … `s02-02` |
| mạch 2 | mệnh đề, ý tưởng chứng minh | chấp nhận: dòng $k=1$ ở vị trí 6; hai hiệu, cận Jaccard; mũi tên H23 | `s02-03`, `s02-04` |
| mạch 2 | H5 có lớp ẩn lớp; câu hỏi hai nghĩa | chấp nhận: H5 bậc thang, mỗi lượt chỉ thêm; câu hỏi nêu "danh sách nối vào cuối"; lời giải "`ab` có từ $j=0$" | `s02-06` |
| mạch 2 | tính đúng, chi phí ghi "đã làm" mà mặt trang chưa có | chấp nhận: Bất biến thành công thức hiển thị, duy trì, kết thúc, dòng "Danh sách hỏng ở *duy trì*"; chi phí tốt nhất, kỳ vọng, một thùng $O(w^2k)$, bộ nhớ $449\,928$ byte | `s02-08`, `s02-09` |
| mạch 7 | lead, đọc đề, lời giải 05.12 | chấp nhận: lead mới; "phần tử (hàng)"; H28 (hợp $S_1,S_3$, $30/120=1/4$) | `s07-00`, `s07-01`, `s07-04` |
| mạch 7 | vết 05.14 và hàm kém | chấp nhận: cột $v=(f_1,f_2,f_3)(r)$, ô hiện dần, hàng *trả chữ ký*; "(Mệnh đề 05.27)", dải $f_3$ trong H21; bảng theo $f_1/f_2/f_3$; câu (c) | `s07-06` … `s07-09` |
| mạch 7 | MapReduce: chạy tay sau tính đúng, cận không có số | chấp nhận: đổi chỗ, chạy tay `s07-11` (H22 nhãn giá trị, "3 cột × 2", "4 cột × 2", dòng $14$ so với $nL=18$) trước tính đúng `s07-12` ("Bốn tập: $2\min(8,9)=16$, không dưới $14$."); lời giải (a) gọi TÍNH-CHỮ-KÝ, trường hợp biên cột rỗng | `s07-10` … `s07-12` |
| toàn bài | chỗ không nhất quán trong storyboard | chấp nhận: mục 12.2 ghi 72 + 13; mục 4.2 tách $36$ và $56$; mục 11 `INLINEREL` ở `s06-03`; đầu ra mạch 5; mục 0.3 cải tiến 1 của bài toán 1 thành vòng gần đầy đủ | mục 0, 1, 4, 11, 12 |
| kiểm máy | `INLINEREL`, `PARA2`, `LINE20` sau khi sửa | chấp nhận: tách quan hệ ở `s03-10`, `s04-10`, `s04-11`, `s05-08`, `s06-05`, `s07-11`, `s07-12`; một câu hỏi mỗi dòng ở `s02-06`, `s06-01`, `s06-06`; `s07-08` hai dòng | các trang nêu |

## 19. Đề xuất vòng 2 chưa làm

Đề xuất vòng 1 đã ghi ở mục 17 không xét lại. Các đề xuất dưới đây chờ tác giả hay trái ràng buộc của điều phối viên.

| Đề xuất | Báo cáo | Lý do chưa làm |
|---|---|---|
| gộp `s04-01` với `s04-02`, tách `s04-12`; trang mới "Chọn $n$ theo sai số" (đồ thị độ lệch chuẩn theo $n=4..256$) sau `s04-11` | mạch 4, toàn bài | chỗ trống do gộp mạch 3 đã dùng cho trang cài đặt `s03-06`; phần giảng giữ 72; đồ thị cần câu tính sẵn trong ghi chú §4.4 (P1); sửa trong trang thay thế (`s04-01`, `s04-02`, `s04-12`) |
| viết CHUẨN-HÓA-KHOẢNG-TRẮNG và ƯỚC-LƯỢNG-JACCARD thành vòng lặp trên listing | toàn bài, mạch 3, mạch 4 | listing chép khối thuật toán của ghi chú (P1, GC29); cần tác giả sửa Thuật toán 05.8, 05.14 trước |
| `s05-10` gọi CẬP-NHẬT-HÀNG thay vòng trong | mạch 5 | CẬP-NHẬT-HÀNG cập nhật cả $n$ tọa độ, bản theo nhóm cập nhật một; Thuật toán 05.29 viết trong dòng (P1) |
| thêm "; chưa có cận độ lệch" vào ô bảo đảm TÍNH-CHỮ-KÝ-THEO-NHÓM | toàn bài | `s06-03` 58/60, thêm bốn từ vượt trần; ý này ở dòng "Cận $1/(2\sqrt n)$ của mạch 4 không áp dụng." của `s05-13` (vòng 3: làm bằng cách đổi chữ cùng độ dài, "theo mã: lệch; …: không chệch, không cận") |
| ô "Vai trò" của MOSS thành "băm đoạn sau chuẩn hóa" | toàn bài | `s01-08` 39/40, thêm hai từ vượt trần; ghi chú diễn giả nêu MOSS băm đoạn (vòng 3: ô thành "đạo văn: băm đoạn", 40/40) |
| Bất biến trên trang chi phí `s03-09` | mạch 3 | ghi chú §3.3 không phát biểu bất biến riêng cho TẠO-TẬP-MÃ (P1); trang đã 40/40 |
| đặt listing TẠO-TẬP-SHINGLE cạnh hình chạy tay trong `ex-grid2` | mạch 2 | đổi bố cục trang chạy tay: H5 sáu lớp chiếm cả khung, trang có hình trần 30; listing ở trang ngay trước |
| "(dùng ở mạch 4)" trên `s01-02` | mạch 1 | chỉ hướng tới phần sau (VP, NT13) |
| dòng nối ở `s04-07` viết thành câu hỏi | mạch 4 | câu hỏi tu từ (VP17); dòng nối giữ dạng khẳng định |
| rút gọn dòng "Câu hỏi: trả lời và nêu kết quả đã dùng." | mạch 6 | dòng bắt buộc của trang tự kiểm tra (CLAUDE.md của học phần) |
| "đầu hợp $\in$ giao" trong ô bảng | mạch 6 | đổi chữ thành ký hiệu để giảm số đếm (NT17) |
| `\underbrace` có nhãn tiếng Việt trong `\text{}` | mạch 3, mạch 4 | không tiếng Việt trong `\text{}` (NT32); dùng dấu `(k)` và dòng chú giải |
| đổi bài cuối mạch 5 sang 05.6 | toàn bài | đã ghi chờ tác giả ở mục 17 |
| dời trang $\gcd$ lên sau `s05-02` | mạch 5, toàn bài | đã ghi ở mục 17 (thứ tự bước NT-DSFA-14 theo quyết định vòng 1) |

## 20. Phản hồi vòng 3

Tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong3.md` (toàn bài 8,5–9; mạch 1–7: 7,5–9). Lượt sửa gọn cuối, chỉ mục nhỏ: chỗ "không rút ra được" trên mặt trang, nhãn hình, câu khẳng định của hình, giả thiết còn thiếu, số liệu (chỉ đạo của điều phối viên). Thứ tự: mạch 4, mạch 6, mạch 1, rồi các mục nhỏ của mạch 3, 5, 7. Không thêm, cắt, gộp hay đổi thứ tự trang; đề xuất cấu trúc ở mục 21.

| Báo cáo | Mục | Quyết định | Trang |
|---|---|---|---|
| mạch 4 | chạy tay chỉ có bảng, không hình hiện dần | chấp nhận: H29 chồng lớp (hai dải $\pi_1$, $\pi_2$, nền nhạt tới phần tử đầu, số ô kiểm tra mỗi tập, lớp cuối ma trận chữ ký $2\times4$) thay bảng vết; dòng *ghi chữ ký* nêu 15 phép kiểm tra, làm gốc cho cột "Chạy tay" của `s04-12` | `s04-06` |
| mạch 4 | chú giải $s(1-s)$ sai nghĩa; thiếu lý do kỳ vọng và "phương sai không giảm" | chấp nhận: dòng "Tọa độ trùng với xác suất $s$:"; chú giải "(1) phương sai một tọa độ, $\le1/4$; (2) hoán vị độc lập."; H30 (độ lệch chuẩn theo $n$, đường ngang "cùng một $\pi$", "không giảm", ngoặc "gấp bốn: nửa") mang phần chữ cũ; trang từ 38/40 thành 30/30 | `s04-11` |
| mạch 4 | mất câu "một hoán vị chỉ cho trùng hay khác" | chấp nhận: "Một hoán vị chỉ cho trùng hay khác; $n$ hoán vị cho tỷ lệ:"; việc của sinh viên chuyển sang $n=3$ | `s04-04` |
| mạch 4, toàn bài | bất biến không nói cách giữ; listing ngược luồng gọi | chấp nhận: "**Bất biến:** $\pi_1,\ldots,\pi_{j-1}\notin S$, giữ vì chỉ đi tiếp khi $u\notin S$; nên $u$ trả về đứng đầu $S$."; cột trái MINHASH rồi CHỮ-KÝ-HOÁN-VỊ, cột phải ƯỚC-LƯỢNG-JACCARD; vị trí bước 6 ghi ở mục 12.12 | `s04-05` |
| mạch 4, toàn bài | giới hạn "đọc lệch thứ tự lưu" và 4 byte không rút ra được; thiếu bộ nhớ chữ ký | chấp nhận: "Một hoán vị: $2^{32}\cdot4\approx1{,}7\cdot10^{10}$ byte; đọc theo $\pi$, không theo hàng lưu."; hàng "bộ nhớ" $nR+nC$ | `s04-12` |
| mạch 4 | định nghĩa ma trận, H10, H11, "Trực quan." của định lý, cài đặt, bài tập | chấp nhận: "khi phần tử $r$ thuộc $S_c$"; H10 vẽ bốn cột; câu 2 của `s04-03` bỏ phần chêm, nhãn H11 "đầu hợp: bốc đều"; "Mỗi phần tử hợp đứng đầu như nhau; X chiếm $x/(x+y)$."; hàng "$n$ hoán vị \| sinh độc lập"; nhãn (a), (b), (c) theo Bài tập 05.3 | `s04-01` … `s04-03`, `s04-08`, `s04-09`, `s04-13` |
| mạch 6 | H18 dẫn tới thứ tự "cắt rồi chuẩn hóa"; ký hiệu không định nghĩa | chấp nhận: cải tiến vẽ thành nhánh song song, TẠO-TẬP-MÃ đi từ "tài liệu" ("chuẩn hóa, cắt, băm", "chuẩn hóa trước"); nhãn "$w$ cửa sổ", "dài $k$ ký tự", lưới ma trận đặc trưng, "$m$ hàng mỗi nhóm" | `s06-02` |
| mạch 6 | bảo đảm và ví dụ trên H18 không nối với công thức | chấp nhận: "$\le k$ cửa sổ đổi", "$\widehat s$: tỷ lệ ô trùng", "theo mã: có thể lệch"; "$\lvert A\rvert=5$, $k=2$", "đúng bằng cận", "giao 2, hợp 3"; giới hạn có số "$1{,}7\cdot10^{10}$ byte/hoán vị", "$1{,}1\cdot10^{12}$ phép băm"; lời giải "mỗi bước sau bỏ chi phí trên mũi tên đỏ, đổi lại một giả thiết." | `s06-02` |
| mạch 6 | bài toán 1 không nêu đủ; cận $1/32$ không kèm điều kiện; 1,48 ngày không rõ là giới hạn | chấp nhận: câu hỏi "tập nào giữ Jaccard của bản gần trùng, đo nhanh mọi cặp?"; "Hoán vị đều, $n=256$: …"; H17 "vẫn 1,48 ngày", "theo nhóm: không cận" thay dòng mặt trang | `s06-01` |
| mạch 6, toàn bài | ô bảng tổng kết và bảng chi phí | chấp nhận: "$f_i$ như hoán vị đều, độc lập"; "theo mã: lệch; …: không chệch, không cận"; bất biến "đã có cửa sổ $i<j$"; $w^*$ thành $w$ (cận trên, $w^*\le w$); "$R$ hàng" | `s06-03`, `s06-04` |
| mạch 1 | đầu ra không đánh số, "vị trí" lệch Định nghĩa 05.1; mô hình không giải thích $O(\ell k)$ | chấp nhận: "(1) nhiều đoạn chung, bất kể thứ tự: Jaccard lớn; (2) ít: nhỏ."; "**Mô hình:** từ riêng $D$; $\le\ell$ phần tử dài $\le k$; $O(\ell k)$." | `s01-06` |
| mạch 1 | H3 không gắn "không" với chiều hỏng | chấp nhận: "không: hỏng (2)", "không: hỏng (1)", "có: đạt cả hai", "tập không ghi vị trí"; lời giải "(C), tập 2-shingle; (A) hỏng (2), (B) hỏng (1)." | `s01-07` |
| mạch 1 | "gần trùng" chưa nói; $n=2$ lẫn $n=256$; đọc ra $1/4$ | chấp nhận: câu hỏi nêu "để tìm tài liệu gần trùng (near-duplicate)", ba thẻ động cơ của §1.1 trên H1, "giữ Jaccard"; "**Giả thiết:** kho $n=256$, …"; H19 "ví dụ: $n=2$", "giao: d", "hợp: a, b, d, e", "tập ~$50\,000$ phần tử", "vẫn mọi cặp"; mô hình `s01-09` "$n\ll\lvert S\rvert$" | `s01-05`, `s01-09`, `s01-10` |
| mạch 1, toàn bài | ô MOSS; nguồn `num_perm` | chấp nhận: "đạo văn: băm đoạn" (đổi chữ cùng độ dài); nguồn `s01-11` thêm Nhận xét 05.21 | `s01-08`, `s01-11` |
| toàn bài, mạch 5 | chia theo giá trị: thiếu cơ chế; Lưu ý $13/20$; hàng *trả chữ ký* | chấp nhận: dải dưới H26 vẽ một lần bốc với $f(r)=(3r+1)\bmod8$, mặt trang "Phần tử có giá trị nhỏ nhất mỗi khoảng: bốc đều từ hợp, nên $\mathbb E[\widehat s]=s$."; "20 hàm mod 5 chỉ cho 20 trong 120 hoán vị"; bước 2 của `s05-08` gọn lại; hàng *trả chữ ký* nối với H19; nhãn bước `s05-08`, `s05-13` sửa | `s05-05`, `s05-08`, `s05-13` |
| mạch 3 | H27 thiếu kết quả của thứ tự sai | chấp nhận: hộp {`ab`, `b␣`, `␣`, `␣a`}, "thừa `␣`", "Jaccard 3/4" | `s03-06` |
| mạch 7 | nguồn `s07-12`; hàng H22 của mục 5 | chấp nhận: thêm Bổ đề 02.7(c) (Mệnh đề 02.13 đúng theo `exercises.md`); hàng H22 khớp trang | `s07-11`, `s07-12`, mục 5 |
| toàn bài, mạch 1, 6 | chỗ không nhất quán trong storyboard | chấp nhận: mục 2 thêm `s01-10`, "ba lớp H18"; bảng mạch hàng 6; mục 5 hàng H19; mục 11 `CELL6`, `STRUCT`; mục 17, 19 ghi việc đã làm; mục 13 thêm đề xuất sửa ghi chú về hai thủ tục con | mục 2, 5, 11, 13, 17, 19 |
| điều phối viên | listing hai cột ≤ 34 ký tự | chấp nhận: `s04-05` (đầu thủ tục CHỮ-KÝ-HOÁN-VỊ), `s05-04` (đầu TÍNH-CHỮ-KÝ, chú thích *băm hàng* lên dòng riêng); quy ước ở mục 2 | `s04-05`, `s05-04` |

## 21. Đề xuất cho tác giả

Storyboard chốt sau 3 vòng; các đề xuất dưới đây không làm ở lượt chốt. Đề xuất ở mục 17, 19 vẫn giữ.

| Đề xuất | Báo cáo | Lý do không làm |
|---|---|---|
| thêm trang "Chọn $n$ theo sai số" sau `s04-11`, bù bằng gộp `s03-06` vào `s03-04` | toàn bài | cấu trúc (thêm và gộp trang); đồ thị đã đặt trên `s04-11` (H30) |
| dời trang $\gcd$ `s05-08` lên sau `s05-02` | toàn bài, mạch 5 | đổi thứ tự cụm; đã chờ tác giả từ vòng 1 |
| đổi bài cuối mạch 5 sang Bài tập 05.6, đưa 05.5 về nhà | toàn bài | đổi bản đồ bài tập (`s05-15`, `s06-07`); đã chờ tác giả từ vòng 1 |
| bỏ dòng $K(r)$ khỏi `s04-01`, chuyển sang mạch 5 | mạch 4 | chuyển nội dung giữa mạch; việc của sinh viên đã đổi để không đọc lại kết quả in sẵn |
| bỏ dòng phương sai chỉ báo ở `s01-02`, chuyển sang `s04-11`; thêm "$\ell$ ký tự (MMDS: $n$)" | mạch 1 | chuyển nội dung giữa mạch; `s04-11` đã ở 30/30 |
| ghi "mạch 1 miễn bước 10"; mở `s02-00` bằng câu hỏi | mạch 1, mạch 2 | đổi quy tắc trình tự; lead là câu khẳng định (NT12) |
| đổi tiêu đề `s06-01` thành "Tổng kết: vấn đề trung tâm" để được trần 60 | mạch 6 | trang có hình trần 30 (NT17); quy tắc học phần đặt tên trang "Vấn đề trung tâm"; dòng "1,48 ngày" chuyển thành nhãn H17 thay vì nới trần |
| câu tốt nhất, xấu nhất trên `s04-12` | mạch 4 | trang 39/40; ghi chú diễn giả nêu "tập lớn dừng sớm, tập nhỏ duyệt gần hết $\pi$"; nhãn H29 "tập nhỏ: quét dài" |
| "Lưu ý:" của `s04-10` thêm "$0\ne1/4$", "Jaccard không xác định"; bước 3 "Đổi chỗ như a, c" | mạch 4 | trang 49/50 |
| câu dẫn "Trung bình trên mọi hoán vị có bằng SIM?" ở `s04-07` | mạch 4 | câu hỏi tu từ, trả lời ở trang sau (VP17, mục 19) |
| hàng 3 của `s06-05` dùng hai mẩu tin, ô $\widehat s$ "bỏ: không xác định"; câu 4 của `s06-06` | mạch 6 | hai trang 60/60 và 40/40; dòng mở đầu của trang tự kiểm tra bắt buộc |
| `s02-09` đưa ba độ phức tạp vào công thức hiển thị; `s02-07` nhận phần hàm băm | mạch 2 | đổi bố cục hai trang; lượt chốt ưu tiên mạch 4, 6, 1 |
| listing CHUẨN-HÓA-KHOẢNG-TRẮNG, ƯỚC-LƯỢNG-JACCARD thành vòng lặp | toàn bài, mạch 3, 4 | cần sửa Thuật toán 05.8, 05.14 trước (P1, GC29); đề xuất sửa ghi chú ở mục 13 |

**Trạng thái:** chốt sau 3 vòng (2026-12-23). Chưa phần nào đạt điều kiện dừng (mọi tiêu chí ≥ 9); điểm vòng 3: toàn bài 8,5–9, mạch 1–7 7,5–9. Các mục còn lại ở mục 17, 19, 21 chuyển tác giả.

## 22. Nhật ký

- 2026-12-23: tác tử viết storyboard (Opus 5.5, `high`) viết lại toàn bộ tệp theo NT-DSFA-14, NT-DSFA-16 và bản giao việc Bài 05; đọc ghi chú 9455921, `exercises.md` 8bf00e8, dàn ý, mẫu Bài 08; chạy `check_practice.py` (đạt) và `so.py`, `so2.py`; đo mật độ bằng `chk-sb-dem-05.py`: 0 trang vượt trần, trung vị phần giảng 29. Chưa vẽ hình, chưa dựng deck; không commit.
- 2026-12-23: tác tử viết storyboard sửa theo bản cổng `cong-storyboard.md` (0/4/12/10) và quyết định điều phối viên (T1, T2); ghi mục 15 "Phản hồi cổng". Đo lại bằng `chk-sb-dem-05.py` và đồng bộ trường "Số đếm": 72 + 11 trang, trung vị phần giảng 29, 0 trang vượt trần, biên ≥ 2 mọi trang và ≥ 3 ở các trang cổng nêu; `chk-sb-dong-05.py`, `chk-sb-listing-05.py`, `chk-sb-chep-05.py` không còn báo trên mặt trang; `chk-sb-so-05.py` cho lại mọi số. Không commit.
- 2026-12-23: tác tử viết storyboard sửa theo tám báo cáo rà vòng 1 và phân loại `phan-loai-sb-v1.md`; mạch 7 viết lại (13 trang, ba hình mới H20–H22, hai trang ▶), mạch 6 theo A1–A8 trong chín trang (H17 mở rộng, H18 mới), mạch 1 (H1, H3 chồng lớp, H19 mới, bỏ H2), mạch 2–5 sửa mọi chỗ "không rút ra được" (thêm H23–H25 theo đề xuất hình của báo cáo mạch 2, 3); thêm mục 16 "Phản hồi vòng 1", mục 17 "Đề xuất vòng 1 chưa làm". Đo lại và đồng bộ "Số đếm": 72 + 13 trang, 0 trang vượt trần, trung vị phần giảng 29,5, cả deck 30; `chk-sb-dong-05.py`, `chk-sb-listing-05.py`, `chk-sb-chep-05.py`, `chk-sb-so-05.py` chạy lại. Không commit.
- 2026-12-23: tác tử viết storyboard sửa theo tám báo cáo rà vòng 2 và phân loại `phan-loai-sb-v2.md` (mục 18, 19). Đổi mã trang: mạch 5 bỏ trang cài đặt cũ `s05-06` (gộp vào `s05-04`), `s05-07` … `s05-13` cũ thành `s05-06` … `s05-12`, thêm `s05-13` (chia theo giá trị băm); mạch 3 gộp hai trang ý tưởng `s03-02`, `s03-04` cũ thành `s03-03`, `s03-03` cũ thành `s03-02`, `s03-05`, `s03-06` cũ thành `s03-04`, `s03-05`, thêm `s03-06` (cài đặt); mạch 7 đổi chỗ `s07-11` và `s07-12`. Mục 0–15 dùng mã mới; mục 16–17 giữ mã của vòng 1. Ba hình mới H26–H28, H18 thêm lớp 3, H19 thành hình chồng lớp (26 trang có hình, 27 tệp lớp). Đo bằng `chk-sb-dem-05.py` và đồng bộ "Số đếm": 72 + 13 trang, 0 trang vượt trần, trung vị phần giảng 29, cả deck 29,5; kiểm dòng, listing, chép, số đạt (mục 10). Không commit.
- 2026-12-23: tác tử viết storyboard làm lượt sửa gọn cuối theo tám báo cáo rà vòng 3 (mục 20, 21); không đổi mã trang. Hai hình mới H29 (`s04-06`, chồng lớp, thay bảng vết) và H30 (`s04-11`); 28 trang có hình, 32 tệp lớp. Listing hai cột ≤ 34 ký tự. Đo bằng `chk-sb-dem-05.py` và đồng bộ "Số đếm": 72 + 13 trang, 0 trang vượt trần, trung vị phần giảng 30, cả deck 30; kiểm dòng, listing, chép, số đạt. Trạng thái: chốt sau 3 vòng. Không commit.
