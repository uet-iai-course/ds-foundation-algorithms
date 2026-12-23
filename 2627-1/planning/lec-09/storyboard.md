# Storyboard Bài 09 — Dòng dữ liệu: đếm, mômen và cửa sổ (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 09 (bản cũ còn trong lịch sử git). Deck dựng lại toàn bộ, `data-slide-id` mới dạng `lec09-sKK-mm` (NT-DSFA-16 g); deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` (giữ tên tệp; dựng lại toàn bộ nội dung).
- **Nguồn nội dung (P1):** `materials/lec-09/lecture-note.md` (bản công bố e399cc5, câu dẫn bài tập điền ở 168253a); `materials/lec-09/exercises.md` (168253a, Bài tập 09.7–09.21); gói thực hành `materials/lec-09/code/` (`flajolet_martin.py`, `ams.py`, `count_min.py`, `dgim.py`, `suy_giam.py`, `bam.py`, `du_lieu.py`, `bo_dem.py`, `check_practice.py`). Sách: MMDS ấn bản 3, Chương 4, §4.4–4.7 (Leskovec, Rajaraman, Ullman 2020); Stanford CS246 2017 *Mining Data Streams* phần 1, 2; UMass CS514 bài 8, 10 (Musco 2021); BHK §6.2, §6.6. Khi ghi chú khác `outline.md`, dùng ghi chú (mục 12): số hiệu khối lấy theo ghi chú đã commit (Định lý 09.27 là bảo đảm Count-Min, Thuật toán 09.31 là DGIM, Định lý 09.39 là số điểm được giữ).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-6 … NT-DSFA-16 (đặc biệt NT-DSFA-14: trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"; NT-DSFA-16: trần 72 + 14, trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết), VP-DSFA-1, -4, -6, -8, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-09/outline.md` §0–§1, §4.2, §5, §6, §11.3 (dàn ý dựng lại 2026-12-23). Chỗ storyboard lệch dàn ý ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại: gói mã chạy `check_practice.py` ("Mọi phép kiểm của Bài 09 đều đạt.") cùng phép tính bổ sung ở mục 9.

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14** (hai bài toán): 1 Mở đầu (khung NT11 cộng bước 1–3 của hai bài toán, ghi chú §1); 2 Đếm phần tử phân biệt: thuật toán Flajolet–Martin; 3 Gộp ước lượng, biến AMS và phác thảo Count-Min; 4 Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM; 5 Cửa sổ suy giảm mũ và phần tử phổ biến; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú (NT2, NT10); tên mạch 1 trên trang "Nội dung" là "Mở đầu: đếm trên dòng dữ liệu với bộ nhớ nhỏ" (ghép "Mở đầu" của khung với tên mục `##` 1).
2. **Số trang: 72 + 14** (đúng trần 72 + 14 của NT-DSFA-16 a, sau phản hồi vòng 1). Mạch 1: 13; mạch 2: 13; mạch 3: 18; mạch 4: 13; mạch 5: 8; mạch 6: 7; recitation 14. Dàn ý §4.2 dự kiến 11, 13, 20, 15, 7, 4 (70) và 13 trang recitation; chỗ lệch và lý do ở mục 12.1.
3. **Bài toán, thuật toán chính, cải tiến, thuật toán phụ (NT-DSFA-16 d):**
   - bài toán đếm trên toàn dòng (Định nghĩa 09.2): tính chất Mệnh đề 09.5 (đếm chính xác tất định cần $\lvert\mathcal U\rvert$ bit); thuật toán chính FLAJOLET-MARTIN (KHỞI-TẠO-FM, CẬP-NHẬT-FM, ĐỘ-DÀI-ĐUÔI, ƯỚC-LƯỢNG-FM), vòng đầy đủ ở mạch 2; cải tiến GỘP-ƯỚC-LƯỢNG (TRUNG-BÌNH-NHÓM, TRUNG-VỊ), vòng rút gọn có định lý (Bổ đề 09.15, Hệ quả 09.16); hai thuật toán phụ cho hai đại lượng còn lại của cùng bài toán, vòng rút gọn nhưng giữ listing, chạy tay và định lý chính: AMS-BIẾT-ĐỘ-DÀI (TĂNG-ĐẾM, MỞ-BIẾN, ƯỚC-LƯỢNG-AMS; Định lý 09.19) và COUNT-MIN (KHỞI-TẠO-CM, CẬP-NHẬT-CM, TRUY-VẤN-CM; Định lý 09.27);
   - bài toán đếm bit 1 trong cửa sổ trượt (Định nghĩa 09.4): tính chất Mệnh đề 09.29 (đếm chính xác cần $N$ bit); thuật toán chính DGIM (CẬP-NHẬT-DGIM, XÓA-THÙNG-HẾT-HẠN, THÊM-THÙNG, GỘP-DÂY-CHUYỀN, TRUY-VẤN-DGIM), vòng đầy đủ ở mạch 4; cải tiến PHẦN-TỬ-PHỔ-BIẾN (NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG) trên cửa sổ suy giảm mũ, vòng rút gọn có định lý (Định lý 09.39).
4. **Listing (NT-DSFA-14 bước 6):** sáu trang listing (`s02-05`, `s03-02`, `s03-07`, `s03-13`, `s04-04`, `s05-04`), mỗi khối thuật toán của ghi chú một listing, tên viết hoa trùng khối thuật toán của ghi chú; tên hàm Python của gói ở ghi chú diễn giả (mục 4). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ; chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên.
5. **Ví dụ chạy tay (▶):** bảy trang, mỗi trang ngay sau listing của nó: `s02-06` (Ví dụ 09.5), `s03-03` (Ví dụ 09.7), `s03-08` (Ví dụ 09.8), `s03-14` (Ví dụ 09.9), `s04-05` (Ví dụ 09.11), `s04-06` (Ví dụ 09.12), `s05-05` (Ví dụ 09.15). Dữ liệu chỉ lấy từ ghi chú: dòng mười lăm phần tử `a, b, c, b, d, a, c, d, a, b, d, c, a, a, b` (MMDS Ví dụ 4.7), sáu hàm băm của Ví dụ 09.7, cửa sổ hai mươi lăm bit của MMDS Hình 4.2. Các trang này mang `data-handrun="true"`; ngoài chúng, fragment chỉ ở mạch 1 (`s01-06`, `s01-12`) và mạch 6 (`s06-02`, `s06-05`) theo NT-DSFA-16 c.
6. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" cho hai thuật toán chính (`s02-07` gộp với chi phí của Flajolet–Martin, `s04-07`), lấy từ ghi chú §2.2, §4.3 và mã gói; không mã Python trên mặt trang (NT-DSFA-16 e). Điểm cài đặt của cải tiến và thuật toán phụ (nhóm liên tiếp và $g$ lẻ của GỘP-ƯỚC-LƯỢNG; *tăng đếm* trước *mở biến*; hàng đánh số từ 0 của Count-Min; bảng băm cho điểm) ở ghi chú diễn giả của trang listing.
7. **Ứng dụng (bước 3):** mỗi bài toán một bảng ngay sau ví dụ của nó (phản hồi vòng 1): `s01-10` cho bài toán đếm trên toàn dòng (Redis `PFCOUNT`, `PFMERGE`; Google BigQuery, Apache Spark SQL; Redis `CMS.QUERY`), `s01-13` cho bài toán cửa sổ (Apache Flink `ProcessWindowFunction` so với `AggregateFunction`; nhân Linux, tải trung bình); nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo". Không số liệu hiệu năng. DGIM không có hệ thống thật trong ghi chú: hàng cửa sổ chỉ nêu bài toán mà Flink gặp, không gán DGIM cho Flink (quyết định dàn ý, mục "Ứng dụng" của `quyet-dinh-ke-hoach.md`). Tình huống 09.1 (số đỉnh lân cận) và 09.2 (vị trí AMS chọn một lần) của ghi chú ở ghi chú diễn giả `s03-03` và `s03-10`.
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-12` (lời giải ở fragment); mạch 2 `s02-06` ▶; mạch 3 `s03-14` ▶; mạch 4 `s04-05` ▶; mạch 5 `s05-05` ▶ (mỗi câu là một bước chạy tay, lời giải ở fragment kế); mạch 6 `s06-02` (câu hỏi tổng hợp, lời giải ở fragment theo hàng) và `s06-05` (bảng giả thiết, cột "Bỏ đi thì" hiện theo hàng thay cho trang tự kiểm tra); recitation mỗi bài một "Câu hỏi (Bài tập 09.k):".
9. **Bài tập cuối mạch (bước 10):** 09.2 (`s02-12`), 09.4 (`s03-17`), 09.5 (`s04-12`), 09.6 (`s05-07`), mỗi bài có "Lời giải:" trên mặt trang; 09.1, 09.3 và câu hỏi ôn cuối chương 1 chỉ ở dòng bài tập về nhà (`s06-06`); recitation 09.7, 09.15, 09.8, 09.9, 09.11, 09.12 (bản giao việc; thứ tự theo mạch).
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ nguyên: tên riêng **Flajolet–Martin**, **AMS** (Alon–Matias–Szegedy), **Count-Min**, **DGIM** (Datar–Gionis–Indyk–Motwani), **HyperLogLog**; tên hệ thống, lệnh và hàm (`PFCOUNT`, `HLL_COUNT.*`, `approx_count_distinct`, `CMS.INITBYPROB`, `ProcessWindowFunction`); IPv4, URL.
11. **Hình:** 20 trang có hình; 19 hình mới trong `2627-1/img/lec-09/` (15 tệp `*-slide.svg` và bốn chồng lớp: ba chồng `-run-0..2.svg`, một chồng `-run-0..3.svg`; tổng 28 tệp), đặc tả ở mục 5; chưa vẽ ở bước này. Hình của ghi chú (`note-*.svg`, `fm-nguong-hai-phia.svg`, `ams-ba-bien.svg`, `dgim-trang-thai.svg`, `suy-giam-hai-phim.svg`, `cua-so-suy-giam.svg`) giữ nguyên cho ghi chú (NT25: không sửa SVG của ghi chú). Hình của deck cũ (`*-trang-chieu.svg`, `cau-truc-bai-09.svg`, `decision-map.svg`, `nam-yeu-cau.svg`, …) có nhãn dài hơn 5 âm tiết hay ký hiệu cũ nên không dùng lại; giữ hay xóa ở commit deck (mục 14).
12. **Mật độ (bộ đếm mô phỏng quy tắc `deck_lint.py`, mục 10):** 79 trang đếm (trừ bìa và sáu trang tiêu đề mạch); sau phản hồi vòng 1 (mục 17): trung vị cả deck 30, phần giảng 30; 0 trang vượt trần của công cụ; sáu trang tính đúng hay ý tưởng chứng minh từ 41 tới 50 (ngoại lệ `SYLL40`, mục 11).
13. **Màu (NT32):** bốn đại lượng giữ màu cố định cả deck: `\tA` độ dài đuôi lớn nhất $R$ (cả trong $2^R$); `\tB` bộ đếm hậu tố $v$ của biến AMS; `\tC` nhiễu va chạm $Z_j$ của Count-Min; `\tD` cỡ thùng biên $\lvert b^*\rvert$ của DGIM. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình, bảng, dòng thay số).
14. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí và điều kiện dừng; `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trang "Nội dung": "Mở đầu: đếm trên dòng dữ liệu với bộ nhớ nhỏ") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; dòng mười lăm phần tử; tần suất và mômen; bài toán đếm trên toàn dòng, ví dụ, ứng dụng; bài toán cửa sổ trượt, ví dụ có câu hỏi, ứng dụng | Bài 08 (Định nghĩa 08.1, hồ chứa $s/r$, bộ lọc Bloom); Markov, cận hợp | năm con số của một dòng; hai bài toán có đầu vào, đầu ra, giới hạn; lời giải chính xác tốn 512 MiB và 125 MB | đặt câu hỏi: đếm gì, trong bao nhiêu byte | mở đầu, Mục tiêu, Tiên quyết, §1.1–§1.3; `topic-01`, `-02` | — (bìa `s01-01`) | 13 | 18 | bit 16, 17 là 0: $y_8$ sau mỗi bit (`s01-12`) / fragment của `s01-12` |
| 2 | Đếm phần tử phân biệt: thuật toán Flajolet–Martin | thuật toán | tính chất (Mệnh đề 09.5, ý tưởng chứng minh); độ dài đuôi, mô hình băm lý tưởng, Bổ đề 09.8, Ví dụ 09.4; listing, chạy tay, cài đặt và chi phí; tính đúng (Mệnh đề 09.10); Định lý 09.11, ý tưởng chứng minh, Ví dụ 09.6; Bài tập 09.2 | Nhận xét 09.3: $F_0$ chính xác cần $d$ phần tử hay $\lvert\mathcal U\rvert$ bit | một số $R$ trong 7 bit; $2^R$ trong $(d/4,4d)$ với xác suất $\ge0{,}615$ | trả lời "đếm địa chỉ khác nhau" với một hàm băm | §2.1–§2.3; `topic-03` | `s02-00` | 13 | 24 | $r=4$, $\mathrm b$ lặp: $R$ mới 0, 2 hay 3 (`s02-06` ▶) / fragment của `s02-06` |
| 3 | Gộp ước lượng, biến AMS và phác thảo Count-Min | thuật toán (cải tiến và hai thuật toán phụ) | giới hạn của một hàm băm (Mệnh đề 09.13, trung vị kẹt ở lũy thừa của 2); GỘP-ƯỚC-LƯỢNG (listing, chạy tay, mẹo trung vị, ý tưởng chứng minh); biến AMS (ý tưởng, listing, chạy tay, Định lý 09.19, Hệ quả 09.20, Nhận xét 09.21); Count-Min (ý tưởng, định nghĩa, listing, chạy tay, Định lý 09.27, ý tưởng chứng minh); Bài tập 09.4 | ba hàm băm khác cho 2, 8, 16 khi $d=4$; hai dòng cùng $d=11$, $F_2$ là 910 và $8\,110$ | trung vị lệch quá 8 lần với xác suất $\le0{,}0029$ (21 hàm, 147 bit); $\mathbb E[X]=F_2$; $\widehat f_u\ge f_u$, thừa quá $\varepsilon r/\kappa$ với xác suất $\le\delta$ | trả lời đủ ba đại lượng của bài toán 1 | §3.1–§3.3; `topic-04` | `s03-00` | 18 | 34 | $\widehat f_{\mathrm a}$ trên bảng $2\times3$ (`s03-14` ▶) / fragment cuối của `s03-14` |
| 4 | Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM | thuật toán | tính chất (Mệnh đề 09.29); nhóm bit 1 (Ví dụ 09.10), sáu quy tắc (Định nghĩa 09.30); listing, hai trang chạy tay, cài đặt; Định lý 09.32; Mệnh đề 09.33, 09.35; Định lý 09.34, ý tưởng chứng minh; Bài tập 09.5 | cửa sổ $N=10^9$ cần 125 MB mỗi URL | 60 thùng, $2\,130$ bit; $\tfrac12y_k\le\widehat y_k\le\tfrac32y_k$ tất định; khấu hao một lượt gộp mỗi bit 1 | trả lời "đếm lượt truy cập gần đây" | §4.1–§4.4; `topic-05` | `s04-00` | 13 | 24 | ba thùng cỡ 1: gộp hai thùng nào (`s04-05` ▶) / fragment 3 của `s04-05` |
| 5 | Cửa sổ suy giảm mũ và phần tử phổ biến | thuật toán (cải tiến) | giới hạn của DGIM ($10^8$ sản phẩm, 26,6 GB; biên cứng; Ví dụ 09.13); Định nghĩa 09.36, Mệnh đề 09.37; điểm bốn phần tử và bài toán phần tử phổ biến; listing, chạy tay; Định lý 09.39 và chi phí; Bài tập 09.6 | 266 byte mỗi phần tử; cửa sổ cứng | ít hơn $1/(c\theta)$ điểm được giữ, mỗi điểm không vượt điểm thật | trả lời "phần tử nào đang phổ biến" với bộ nhớ không theo $d$ | §5; `topic-06` | `s05-00` | 8 | 12 | $r=14$, $\mathrm a$ đang có điểm 1: điểm mới 1, $3/2$ hay 2 (`s05-05` ▶) / lượt 9 của `s05-05` |
| 6 | Tổng kết | tổng kết | vấn đề trung tâm; câu hỏi tổng hợp có lời giải; hai bảng thuật toán; bảng giả thiết (cũng là tự kiểm tra); tài liệu và bài tập về nhà | đầu ra mạch 2–5 | chọn cấu trúc theo đại lượng; giả thiết không được bỏ | trả lời | Tóm tắt chương, câu hỏi ôn cuối chương; `topic-09`, `-10`, `-11` | `s06-00` | 7 | 8 | ba yêu cầu của một trang web (`s06-02`) / fragment theo hàng của `s06-02` |
| 7 | Bài tập trên lớp | thực hành | Bài tập 09.7, 09.15, 09.8, 09.9, 09.11, 09.12 | mạch 1–4 | lời giải khớp `exercises.md` | luyện | `exercises.md`; `topic-10` | `s07-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 09.k):" / trang lời giải kế tiếp |

Phần giảng 13 + 13 + 18 + 13 + 8 + 7 = 72 trang; 18 + 24 + 34 + 24 + 12 + 8 = 120 phút. Recitation 14 trang, 60 phút (trang tiêu đề 2; 09.7: 8; 09.15: 10; 09.8: 10; 09.9: 10; 09.11: 10; 09.12: 10).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Lời giải chính xác cho $F_0$ giữ $d$ phần tử hay $\lvert\mathcal U\rvert$ bit: $2^{32}$ bit, tức 512 MiB cho mỗi trang web (Nhận xét 09.3, đoạn mở §1). Mạch 2 mở bằng tính chất: thuật toán tất định đếm đúng không làm tốt hơn.
- **2 → 3.** Một hàm băm cho $2^R$ là lũy thừa của 2 và chỉ bảo đảm $(d/4,4d)$ với xác suất $\ge0{,}615$; ba hàm băm khác trên cùng dòng cho 2, 8, 16 khi $d=4$ (câu cuối §2, đoạn mở §3). $F_0$ cũng không phân biệt hai dòng cùng $d$ khác mức lặp (Ví dụ 09.2), và không cho tần suất từng phần tử.
- **3 → 4.** Ba cấu trúc của mạch 3 đếm trên toàn dòng: $f_{\mathrm a}=5$ trên cả dòng, nhưng $\mathrm a$ chỉ xuất hiện 3 lần trong 8 vị trí cuối (câu cuối §3). Mạch 4 giải bài toán thứ hai đã nêu ở mạch 1.
- **4 → 5.** DGIM cần một biểu diễn cho mỗi phần tử: $10^8$ sản phẩm tốn 26,6 GB; cửa sổ có biên cứng (câu cuối §4).
- **5 → 6.** Phần tử phổ biến giữ ít hơn $1/(c\theta)$ điểm; điểm được giữ có thể nhỏ hơn điểm thật ($3/4$ so với $0{,}768$). Mạch 6 trả lời câu hỏi trung tâm bằng số, rồi đặt năm cấu trúc cạnh nhau theo đại lượng cần đếm.
- **6 → 7.** Recitation tính mômen, cận của $F_2$ theo $d$ và $r$, độ dài đuôi dưới ba hàm băm, giá trị các biến AMS, hai truy vấn và ba lần cập nhật DGIM.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="09">`, lớp gốc `course-deck lecture-09`; không `<style>`. `data-slide-id` dạng `lec09-sKK-mm`; trang tiêu đề mạch `lec09-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 09".
- **Fragment (trang ▶, `data-handrun="true"`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của ghi chú (*khởi tạo*, *băm*, *đo đuôi*, *giữ đuôi dài nhất*, *trung bình nhóm*, *trung vị*, *tăng đếm*, *mở biến*, *ước lượng*, *cộng ô*, *lấy cực tiểu*, *xóa thùng hết hạn*, *thêm thùng*, *gộp dây chuyền*, *tìm thùng biên*, *cộng thùng*, *nhân suy giảm*, *cộng điểm*, *xóa dưới ngưỡng*);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 2–5 đứng sẵn trên mặt trang ▶, bước trả lời hiện ở fragment kế và dòng "**Lời giải:**" là fragment cuối (NT33).
- **Fragment ngoài trang ▶ (NT-DSFA-16 c):** mạch mở đầu `s01-06` (đáp số bốn câu đếm) và `s01-12` (lời giải câu hỏi của mạch 1); mạch Tổng kết `s06-02` (lời giải câu hỏi tổng hợp, theo hàng) và `s06-05` (cột "Bỏ đi thì", theo hàng). Không trang nào khác dùng fragment.
- **Số đếm (NT17), theo `deck_lint.py`:** token có chữ hay số tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần của công cụ: 40 (trang chữ), 30 (trang có hình), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tổng kết…", "So sánh…", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng: …" và "Ý tưởng chứng minh: …" không hình được trần 50 theo NT-DSFA-16 c; `deck_lint.py` vẫn báo `SYLL40` khi số đếm từ 41 tới 50 (ngoại lệ ở mục 11). Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số đo của bộ đếm mô phỏng (mục 10) trên chữ trong ngoặc kép của trường "Mặt trang" cộng chữ của bảng; người viết deck đo lại bằng `deck_lint.py`.
- **Quy ước ghi mặt trang trong tệp này:** chữ trên mặt trang đặt trong ngoặc kép thẳng `"…"`; ngoặc kép bên trong chữ sinh viên đọc viết `“…”`; bảng ghi `bảng \`Cột 1 | Cột 2\`: ô | ô; ô | ô` (mỗi hàng ngăn bằng `;`) hay dòng con `    - ô | ô`; công thức hiển thị ghi "công thức hiển thị …" (không đếm).
- **Chỉ số ngoài KaTeX:** trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`xᵣ`, `hⱼ`, `Aⱼ`, `Iₛ`); chỉ số chạy trong ngoặc vuông (`Y[1..q]`, `điểm[u]`).
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (bảng ở mục 4).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; không dòng hướng dẫn chấm; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 09, §k (…); …</p>`. Mục 6 ghi tóm tắt ghi chú diễn giả; người viết deck viết đủ câu theo tóm tắt, không chép nguyên văn câu của ghi chú từ 8 từ (NOTECOPY) và không lặp câu của mặt trang (DUPNOTE). Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bảo đảm:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Bổ đề.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Chứng minh.`, `Ý tưởng chứng minh.`; không nhãn "Ý tưởng": bước ý tưởng là câu thường hay tiêu đề dạng câu ≤ 16 âm tiết; dấu thập phân phẩy (`0{,}615` trong KaTeX, "0,615" trong chữ); không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu từ 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY) hay ghi chú diễn giả (DUPNOTE); ví dụ gọi bằng tên đối tượng (VP-DSFA-6): "dòng mười lăm phần tử", "hai dòng một trăm phần tử", "dòng bit của $\mathrm a$", "cửa sổ hai mươi lăm bit", "hai phim"; tên phần tử viết chữ đứng $\mathrm a,\mathrm b,\mathrm c,\mathrm d$.
- **Năm dữ liệu xuyên suốt** (ghi chú, tính lại ở mục 9):
  - dòng mười lăm phần tử $\mathrm a,\mathrm b,\mathrm c,\mathrm b,\mathrm d,\mathrm a,\mathrm c,\mathrm d,\mathrm a,\mathrm b,\mathrm d,\mathrm c,\mathrm a,\mathrm a,\mathrm b$; $f=(5,4,3,3)$, $F_0=4$, $F_1=15$, $F_2=59$; $\mathrm a$ ba lần trong 8 vị trí cuối (Ví dụ 09.1; MMDS Ví dụ 4.7);
  - dòng bit của $\mathrm a$: `100001001000110`, $N=8$, $y_8=3$ (Ví dụ 09.3);
  - sáu hàm băm 5 bit trên bốn phần tử, $h^{(1)}$: $\mathrm a\mapsto10110$, $\mathrm b\mapsto01011$, $\mathrm c\mapsto11100$, $\mathrm d\mapsto00111$; $Y=4,4,2,8,16,4$ (Ví dụ 09.4, 09.5, 09.7);
  - cửa sổ hai mươi lăm bit `1011011000101110110010110` với sáu thùng $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$ (Ví dụ 09.10–09.12; MMDS Hình 4.2);
  - hai dòng một trăm phần tử ($d=11$; $F_2=910$ và $8\,110$; Ví dụ 09.2) và hai phim (Ví dụ 09.13).

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang nội dung đầu tiên mà thuật ngữ xuất hiện trong thân trang; tiêu đề trang, trang "Nội dung" và trang tiêu đề mạch không mang tiếng Anh. Giữ nguyên tiếng Anh: tên riêng của thuật toán (Flajolet–Martin, AMS, Count-Min, DGIM, HyperLogLog), tên hệ thống, lệnh và hàm.

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên | Ký hiệu | Màu |
|---|---|---|---|---|
| dòng; tập vũ trụ | — (Bài 08); universal set | `s01-02` (Ký hiệu) | $x_r$, $r$, $\mathcal U$ | |
| tần suất; mômen bậc $p$ | frequency; moment | `s01-07` | $f_u$, $F_p$ | |
| số phần tử phân biệt; số bất ngờ | —; surprise number (ghi chú diễn giả `s01-07`) | `s01-07` | $d=F_0$, $F_2$ | |
| bài toán đếm trên toàn dòng | — | `s01-08` | $\delta$ | |
| cửa sổ trượt; bộ đệm vòng | sliding window; circular buffer (ghi chú diễn giả) | `s01-11` | $N$, $k$, $y_k$, $\widehat y_k$ | |
| độ dài đuôi; độ dài đuôi lớn nhất | tail length | `s02-03` | $\rho$, $R$ | $\tA{R}$, $2^{\tA R}$ |
| mô hình băm lý tưởng | ideal hash model | `s02-04` | $h$, $L$, $\ell$ | |
| nguyên lý chuồng bồ câu | pigeonhole principle | `s02-01` (ghi chú diễn giả), `s02-02` | | |
| cận hợp | union bound | `s01-02` (Nhắc lại, không tiếng Anh); tiếng Anh ở `s02-10` | | |
| trung bình trong nhóm; mẹo trung vị | —; median trick | `s03-02`; `s03-04` | $q$, $g$, $Y_j$, $\bar Y_\gamma$, $\eta$ | |
| biến AMS; số lần xuất hiện ở hậu tố | AMS variable | `s03-06` | $I$, $v_i$, $X$, $s$ | $\tB{v}$ |
| phác thảo Count-Min | Count-Min Sketch | `s03-11` | $A_j$, $h_j$, $m$, $t$, $\widehat f_u$ | |
| họ băm phổ dụng | universal hash family | `s03-12` | $\mathcal H$ | |
| nhiễu va chạm | — | `s03-12` | $Z_j$ | $\tC{Z_j}$ |
| thùng; mốc phải; cỡ thùng | bucket; right end | `s04-02` | $b$, $\tau_b$, $\lvert b\rvert$ | |
| biểu diễn DGIM | DGIM representation | `s04-03` | | |
| gộp dây chuyền | cascading merge | `s04-04` (tên thủ tục; tiếng Anh ở ghi chú diễn giả) | $\chi$ | |
| thùng biên | — | `s04-06` | $b^*$, $T$ | $\tD{\lvert b^*\rvert}$ |
| chi phí khấu hao | amortized cost | `s04-09` | | |
| cửa sổ suy giảm mũ; hằng số suy giảm | exponentially decaying window; decay constant (ghi chú diễn giả) | `s05-02` | $c$, $D_r$ | |
| điểm; phần tử phổ biến | score; popular elements | `s05-03` | $D_r(u)$, $\widehat D_r(u)$, $\theta$, $\Lambda$ | |

Ký hiệu nhắc tại chỗ (NT9, quá năm trang nội dung): $F_0=d$ và $F_2$ nhắc ở `s03-06` ("Nhắc lại:"); dòng bit và $y_k$ nhắc ở `s04-01` ("Nhắc lại:"); $f_u$ nhắc ở `s03-11`. Hai nghĩa của $h$: mạch 2 dùng $h$, $h^{(j)}$ cho Flajolet–Martin, mạch 3 dùng $h_j$ cho hàng $j$ của Count-Min (bảng ký hiệu của ghi chú); trang `s03-12` ghi "**Ký hiệu:** hàng $j$ dùng $h_j$, $m$ ô". Chữ $b$ là thùng (mạch 4); tên phần tử viết đứng $\mathrm b$.

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục).

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Khối ghi chú | Hàm Python (gói `code/`) |
|---|---|---|---|---|---|
| `s02-05` | FLAJOLET-MARTIN (6), KHỞI-TẠO-FM (1), CẬP-NHẬT-FM (4); 12 dòng kể một dòng trống | ĐỘ-DÀI-ĐUÔI (3), ƯỚC-LƯỢNG-FM (3); 7 dòng kể một dòng trống | 6 | Thuật toán 09.9 | `FlajoletMartin.khoi_tao`, `.cap_nhat`, `.uoc_luong`, `do_dai_duoi` (`flajolet_martin.py`) |
| `s03-02` | GỘP-ƯỚC-LƯỢNG (3), TRUNG-BÌNH-NHÓM (5), TRUNG-VỊ (3); một cột 13 dòng | — | 5 | Thuật toán 09.14 | `gop_uoc_luong`, `trung_binh_nhom`, `trung_vi` (`flajolet_martin.py`) |
| `s03-07` | AMS-BIẾT-ĐỘ-DÀI (8); 8 dòng | TĂNG-ĐẾM (3), MỞ-BIẾN (3), ƯỚC-LƯỢNG-AMS (3); 9 dòng | 8 | Thuật toán 09.18 | `ams_biet_do_dai`, `tang_dem`, `mo_bien`, `uoc_luong_ams` (`ams.py`) |
| `s03-13` | COUNT-MIN (4), KHỞI-TẠO-CM (2), CẬP-NHẬT-CM (3), TRUY-VẤN-CM (2); một cột 12 dòng | — | 4 | Thuật toán 09.24 | `CountMin.__init__`, `.cap_nhat`, `.truy_van` (`count_min.py`) |
| `s04-04` | dòng giả thiết (1), CẬP-NHẬT-DGIM (7), XÓA-THÙNG-HẾT-HẠN (3), THÊM-THÙNG (2); 13 dòng | GỘP-DÂY-CHUYỀN (7), TRUY-VẤN-DGIM (7); 14 dòng | 7 | Thuật toán 09.31 | `DGIM.cap_nhat`, `.xoa_thung_het_han`, `.them_thung`, `.gop_day_chuyen`, `.truy_van` (`dgim.py`) |
| `s05-04` | PHẦN-TỬ-PHỔ-BIẾN (9); 9 dòng | NHÂN-SUY-GIẢM (3), CỘNG-ĐIỂM (4), XÓA-DƯỚI-NGƯỠNG (2); 9 dòng | 9 | Thuật toán 09.38 | `phan_tu_pho_bien`, `nhan_suy_giam`, `cong_diem`, `xoa_duoi_nguong` (`suy_giam.py`) |

**Công thức trung tâm** (NT31: nhãn ≤ 4, mỗi nhãn ≤ 6 âm tiết, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $F_p=\sum_{u\in\mathcal U}\underbrace{f_u}_{(1)}^{\ \underbrace{p}_{(2)}}$ (Định nghĩa 09.1) | `s01-07` | (1) tần suất · (2) bậc | dòng mười lăm phần tử: $F_0=4$, $F_1=15$, $F_2=5^2+4^2+3^2+3^2=59$ | "Trực quan. Bậc cao nhấn phần tử lặp nhiều." |
| $\Pr[\rho(h(u))\ge\ell]=2^{-\ell}$; $\underbrace{d}_{(1)}\cdot\underbrace{2^{-\ell}}_{(2)}$ phần tử có đuôi $\ge\ell$ (Bổ đề 09.8) | `s02-04` | (1) số phần tử · (2) xác suất đuôi dài | $d=4$: $\ell=1,2,3$ cho kỳ vọng $2,1,0{,}5$, quan sát $2,1,0$ (bảng Ví dụ 09.4) | "Trực quan. Đuôi dài nhất thường gần $\log_2d$." |
| $\Pr[R<\ell]=\bigl(\underbrace{1-2^{-\ell}}_{(1)}\bigr)^{\underbrace{d}_{(2)}}$ (Định lý 09.11) | `s02-09` | (1) một phần tử có đuôi ngắn · (2) số phần tử độc lập | $d=1\,000$, $\ell=8$: $(1-2^{-8})^{1\,000}\approx0{,}020$ | "Trực quan. Phía thấp giảm theo hàm mũ; phía cao chỉ như $1/\lambda$." |
| $\mathbb E[2^{\tA R}]=\sum_{\ell=0}^{L-1}2^\ell\cdot2^{-(\ell+1)}+2^L\cdot2^{-L}=\dfrac L2+1$ (Mệnh đề 09.13) | `s03-01` | không nhãn: dòng hiển thị là chứng minh một dòng của kết quả phụ | $L=64$: 33 thay cho $d=1$ | không dòng riêng; khẳng định của hình H7 |
| $\Pr[M\notin G]\le\underbrace{\tbinom{g}{g_0}}_{(1)}\underbrace{\eta^{g_0}}_{(2)}\le(4\eta)^{g/2}$ (Bổ đề 09.15) | `s03-05` | (1) cách chọn $g_0$ chỉ số · (2) cùng ra ngoài | $\lambda=8$: $\eta\approx0{,}1433$, $4\eta\approx0{,}573$; $q=21$: $0{,}573^{10{,}5}\approx0{,}0029$ | không dòng riêng (trang ý tưởng chứng minh; trực quan ở `s03-04`) |
| $X=\underbrace{r}_{(1)}\bigl(2\underbrace{\tB v_I}_{(2)}-1\bigr)$ (Định nghĩa 09.17) | `s03-07` | (1) độ dài dòng · (2) số lần ở hậu tố | `s03-08`: vị trí 3 mang $\mathrm c$, $\tB v=3$: $15\cdot(2\cdot3-1)=75$ | "Trực quan. Phần tử lặp nhiều dễ được chọn, bộ đếm lớn." |
| $\mathbb E[X]=\sum_u\underbrace{\sum_{\tB v=1}^{f_u}(2\tB v-1)}_{(1)}=\sum_uf_u^2=F_2$ (Định lý 09.19) | `s03-09` | (1) các vị trí của $u$ | $2v_i-1$ ở vị trí 1–15: $9,7,5,5,5,7,3,3,5,3,1,1,3,1,1$, tổng 59 | không dòng riêng (trang tính đúng; trực quan ở `s03-07`) |
| $A_j[h_j(u)]=\underbrace{f_u}_{(1)}+\underbrace{\tC{Z_j}}_{(2)}$, $\widehat f_u=\min_jA_j[h_j(u)]$ (Định nghĩa 09.23, Bổ đề 09.25) | `s03-12` | (1) tần suất · (2) nhiễu va chạm | `s03-14`: $\mathrm a$ có $8=5+3$ ở cả hai hàng | "Trực quan. Ô nhỏ nhất ít nhiễu nhất." |
| $\Pr\bigl[\widehat f_u\ge f_u+\varepsilon r/\kappa\bigr]\le\underbrace{\prod_{j=1}^{t}\Pr[Z_j\ge2r/m]}_{(1)}\le2^{-t}\le\delta$ (Định lý 09.27) | `s03-16` | (1) mọi hàng cùng thất bại | $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$: $m=2\,000$, $t=7$, $2^{-7}\approx0{,}0078$ | không dòng riêng (trang ý tưởng chứng minh); "Trực quan." ở `s03-15`: "Thêm một hàng, xác suất thừa nhiều giảm một nửa." |
| $\widehat y_k=\underbrace{T}_{(1)}+\underbrace{\tD{\lvert b^*\rvert}/2}_{(2)}$ (Thuật toán 09.31, TRUY-VẤN-DGIM) | `s04-06` | (1) thùng mới hơn · (2) nửa thùng biên | $k=10$: $T=2+1+1=4$, $\widehat y_{10}=4+4/2=6$, thật 5 | "Trực quan. Chỉ thùng biên bị đoán." |
| $y_k=\underbrace{T}_{(1)}+\underbrace{\pi}_{(2)}$, $T\ge2^\mu-1$, $\lvert\widehat y_k-y_k\rvert\le2^{\mu-1}$ (Định lý 09.34) | `s04-11` | (1) thùng mới hơn · (2) phần của $b^*$ trong hậu tố | $k=10$: $T=4$, $\pi=1$, sai 1 | "Trực quan. Phần cộng đủ ít nhất gấp đôi phần đoán, trừ một." |
| $\Lambda\theta\le\underbrace{\sum_{\widehat D_r(u)\ge\theta}\widehat D_r(u)}_{(1)}\le\underbrace{\sum_uD_r(u)}_{(2)}<1/c$ (Định lý 09.39) | `s05-06` | (1) $\Lambda$ điểm, mỗi điểm $\ge\theta$ · (2) tổng trọng số | $c=10^{-6}$, $\theta=1/2$: $\Lambda<2\cdot10^6$ | "Trực quan. Tổng trọng số bị chặn, nên ít điểm lớn." |
| $D_r=\underbrace{(1-c)\,D_{r-1}}_{(1)}+\underbrace{x_r}_{(2)}$ (Mệnh đề 09.37(a)) | `s05-02` | (1) tổng cũ giảm · (2) phần tử mới | $c=0{,}1$, mọi $x_i=1$: $D_r=10(1-0{,}9^r)<10$ | "Trực quan. Không cắt; tuổi 10 còn $0{,}35$." |

**Kết quả chính và trang** (NT6: kết quả chính có trang tính đúng hay ý tưởng chứng minh riêng; kết quả phụ một dòng hay ghi chú diễn giả):

| Kết quả | Loại | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|---|
| Mệnh đề 09.5 | chính (tính chất bài toán 1) | `s02-01` | "Ý tưởng chứng minh: đếm chính xác cần $\lvert\mathcal U\rvert$ bit" (`s02-02`) |
| Bổ đề 09.8 | phụ | `s02-04` | chứng minh một dòng ở ghi chú diễn giả |
| Mệnh đề 09.10 | chính (bất biến FM) | `s02-08` | "Tính đúng: bất biến và phép gộp của $R$" (quy nạp, phép gộp, phản ví dụ) |
| Định lý 09.11 | chính | `s02-09` | "Ý tưởng chứng minh: ngưỡng hai phía" (`s02-10`) |
| Mệnh đề 09.13 | phụ (giới hạn mở cải tiến) | `s03-01` | công thức hiển thị là chứng minh |
| Bổ đề 09.15, Hệ quả 09.16 | chính (cải tiến) | `s03-04` | "Ý tưởng chứng minh: mẹo trung vị" (`s03-05`) |
| Định lý 09.19 | chính (thuật toán phụ AMS) | `s03-09` | "Tính đúng: biến AMS không chệch" (ba bước của ghi chú) |
| Hệ quả 09.20, Nhận xét 09.21 | phụ | `s03-10` | một dòng mỗi kết quả; đủ ở ghi chú diễn giả |
| Bổ đề 09.25, 09.26 | phụ | 09.25 là công thức của `s03-12`; 09.26 là bước Markov của `s03-16` | đủ ở ghi chú diễn giả `s03-15` |
| Định lý 09.27 | chính (thuật toán phụ Count-Min) | `s03-15` | "Ý tưởng chứng minh: bảo đảm của Count-Min" (`s03-16`) |
| Mệnh đề 09.29 | chính (tính chất bài toán 2) | `s04-01` | bước chuồng bồ câu là một dòng trên mặt trang; hình chở bước đẩy chỗ khác nhau tới biên trái; chi tiết ở ghi chú diễn giả |
| Định lý 09.32 | chính | `s04-08` | "Tính đúng: CẬP-NHẬT-DGIM giữ sáu quy tắc" (xóa, thêm, bất biến vòng gộp, kết thúc) |
| Mệnh đề 09.33, 09.35 | phụ (chi phí) | `s04-09` | bảng chi phí; lập luận một dòng mỗi hàng ở ghi chú diễn giả |
| Định lý 09.34 | chính | `s04-10` | "Ý tưởng chứng minh: cận sai số 50%" (`s04-11`) |
| Mệnh đề 09.37 | phụ | `s05-02` (a), `s05-03` (c) | (a) là dòng hiển thị; (b), (c) ở ghi chú diễn giả |
| Định lý 09.39 | chính (cải tiến) | `s05-06` | "Tính đúng: số điểm được giữ" (quy nạp, đếm) |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới là SVG trong `2627-1/img/lec-09/`, script sinh ở `/data/tqlong/lectures/tools/courses/ds-foundation-algorithms/2627-1/img/lec-09/`; chữ trong hình ≥ 16 px ở kích thước hiển thị thật (đo theo `object-fit: contain` ở 1600×900 và 390×844), mọi nhãn ≤ 5 âm tiết, đặt sát phần tử; ≤ 7 phần tử có nhãn mỗi khung; mỗi ô, mỗi số trên trục, mỗi nhãn là một `<text>` riêng (không ghi cả dòng ô vào một `<text>`), và hai `<text>` xếp chồng cùng $x$ (±2) cách nhau hơn 1,5 lần cỡ chữ hay lệch $x$, vì `deck_lint.py` gộp chúng thành một nhãn và tính đủ âm tiết khi nhãn gộp dài hơn 5 (`SVGLABEL5`); `role="img"`, `<title>`, `<desc>`, `alt` nêu khẳng định và các số then chốt. Tên phần tử trong hình viết đứng (a, b, c, d). Màu theo NT32 (mục 0, điểm 13) và luôn kèm nhãn hay kiểu nét. Số trên hình lấy từ ghi chú và mục 9.

| Mã | Tệp | Trang | Loại NT30 | Nội dung và nhãn (mỗi nhãn ≤ 5 âm tiết) | Phần tô | Khẳng định trên mặt trang |
|---|---|---|---|---|---|---|
| H1 | `dong-muoi-lam-run-0..2.svg` (chồng lớp, vòng 3: lớp 0 không tô; lớp 1 năm ô `a`; lớp 2 ba ô `a` trong ngoặc) | `s01-06` | cấu trúc (dữ liệu) | mười lăm ô `a b c b d a c d a b d c a a b`, số vị trí 1–15 phía trên; ngoặc dưới ô 8–15 nhãn "8 vị trí cuối"; không cột đếm (bốn đáp số nằm ở danh sách đánh số, hiện dần) | năm ô `a` nền nhạt viền đậm; ba ô `a` trong ngoặc viền đậm hơn | "Câu cuối cần vị trí." |
| H2 | `hai-dong-tram-slide.svg` | `s01-09` | so sánh | mỗi phần tử một hình vuông cạnh $f_u$, xếp sát trên một đường đáy, hai bảng cùng tỉ lệ: trái một vuông $10\times10$ và mười vuông $9\times9$, phải một vuông $90\times90$ và mười ô $1\times1$; nhãn "đều nhất", "lệch nhất", "rộng 100", "diện tích 910", "diện tích 8 110" (5 nhãn) | vuông $90\times90$ nền nhạt viền đậm | "Số hình: $F_0$; bề rộng: $F_1$; diện tích: $F_2$." |
| H3 | `cua-so-bit-a-run-0..2.svg` (chồng lớp) | `s01-12` | trạng thái, quá trình | ba hàng xếp dọc như bảng vết; lớp 0: hàng số vị trí 1–17 (ô 16, 17 nét đứt có "?"), mười lăm ô `100001001000110` nhãn "a ↦ 1", khung phủ vị trí 8–15 nhãn "N = 8", "y₈ = 3"; lớp 1: hàng $r=16$, khung 9–16, nhãn "y₈ = 3"; lớp 2: hàng $r=17$, khung 10–17, ô 9 nét đứt nhãn "rời", nhãn "y₈ = 2" và "tổng vẫn 5" lệch $x$ (7 nhãn) | bit 1 ở vị trí 9 (viền đậm) ở mọi lớp; khung mới ở mỗi lớp | "**Lời giải:** 3, rồi 2: bit 9 rời; bộ đếm tổng không biết, phải nhớ vị trí." (fragment cuối) |
| H4 | `hai-tap-mot-trang-thai-slide.svg` | `s02-02` | cấu trúc, quá trình | trái: hai hộp "S = {a, b}" và "S′ = {b, c}" (cách nhau hơn 1,5 cỡ chữ theo chiều dọc); hai mũi tên hội tụ vào hộp "trạng thái σ"; phải: mũi tên "đọc thêm a" tới hai ô "đúng: 2" và "đúng: 3"; một ô chung "trả một số" | hộp σ viền đậm | "Thêm $\mathrm a\in S\setminus S'$: một trong hai đáp số sai." |
| H5 | `duoi-bam-slide.svg` | `s02-03` | cấu trúc | bốn chuỗi 5 bit chồng dọc, giá trị $h^{(1)}$ của dòng mười lăm phần tử: `10110`, `01011`, `11100`, `00111`; nhãn bên phải "a: ρ = 1", "b: ρ = 0", "c: ρ = 2", "d: ρ = 0" (mỗi nhãn một `<text>`, bước dọc hơn 1,5 cỡ chữ); ngoặc ở chuỗi của c nhãn "R = 2" (5 nhãn) | chỉ đuôi `00` của c nền `term-a` viền đậm; bit 0 cuối của a nền xám nhạt | "Đuôi dài nhất ở $\mathrm c$: $2^{\tA R}=4$." |
| H6 | `fm-nguong-slide.svg` | `s02-11` | quan hệ không gian (biểu đồ cột) | tám cột $\Pr[2^R=\cdot]$, $d=1\,000$, trục hoành ghi giá trị $2^R$: ≤ 128 (gộp $R\le7$) $0{,}020$; 256 $0{,}122$; 512 $0{,}235$; 1 024 $0{,}237$; 2 048 $0{,}170$; 4 096 $0{,}102$; 8 192 $0{,}056$; ≥ 16 384 $0{,}059$; vạch nét đứt nhãn "d = 1 000"; hai vạch nét đứt mảnh "d/4" (250) và "4d" (4 000) làm ranh giới ba vùng; ba vùng nền khác kiểu nét, nhãn "thấp: 0,020", "giữa: 0,763", "cao: 0,217" (6 nhãn ngoài số trục) | vùng giữa (256–2 048) nền `term-a` nhạt | "Giá trị đúng $0{,}763$; định lý chỉ bảo đảm $0{,}615$." |
| H7 | `trung-vi-ket-slide.svg` | `s03-01` | quan hệ không gian (trục số) | trục số log từ 128 tới 1 024; mốc "256", "512" là lũy thừa của 2 (chấm đặc); mốc "d = 400" (vạch đứng nét đứt); hai đoạn "144" và "112" từ 400 tới hai mốc; nhãn "sai ≥ 28%" | đoạn 112 (viền đậm) | "Trung vị cũng là lũy thừa của 2: sai $\ge28\%$ khi $d=400$." |
| H8 | `gop-nhom-run-0..2.svg` (chồng lớp) | `s03-03` | quá trình | lớp 0: sáu ô 4, 4, 2, 8, 16, 4 xếp ngang (mỗi ô một nhãn số), nhãn "một hàm: 2 … 16", ba khung nhóm nét liền; lớp 1: dưới mỗi khung ô trung bình "4", "5", "10"; lớp 2: ô "5" viền đậm nhãn "trung vị" và "không là 2^k", ô "10" gạch chéo nhãn "bị bỏ"; bên phải "thật: 4" | ô 16 và ô 10 nền nhạt cùng kiểu (vết của giá trị hiếm), ô 5 viền đậm | "16 chỉ làm hỏng một nhóm, trung vị bỏ nhóm đó; 5 không là lũy thừa của 2." |
| H9 | `ams-hau-to-slide.svg` | `s03-06` | cấu trúc (dữ liệu) | mười lăm ô của dòng; ô 6 (`a`) viền đậm nhãn "vị trí I = 6"; cung từ ô 6 tới ô 9, 13, 14; ô 1 (`a`) nét đứt nhãn "không đếm"; nhãn "v = 4", "f_a = 5" | ô 6, 9, 13, 14 nền `term-b` nhạt | "Biến AMS (AMS variable): vị trí $I$ đều; bộ đếm $\tB v_I$ đếm $x_I$ từ $I$ về sau." |
| H10 | `cm-ba-o-slide.svg` | `s03-11` | cấu trúc | ba hàng ô (mỗi hàng 6 ô), ô của $u$ ở mỗi hàng là một cột chồng: đáy "f_u" cao bằng nhau ở cả ba hàng, phần trên "nhiễu" khác nhau; tổng "104", "78", "90"; bên phải nhãn "f_u ≤ 78"; nhãn "mỗi hàng một hàm" (vòng 3, 7 nhãn) | ô 78 viền đậm | "Ô = tần suất + phần chung: $f_u\le78$." |
| H11 | `hai-cua-so-slide.svg` | `s04-01` | so sánh, quá trình | trên cùng "2^N cửa sổ" và "< 2^N trạng thái"; hai hàng "1001" và "0101" cùng hộp "trạng thái σ"; mũi tên "thêm bit 0"; hai hàng "0010" và "1010" cùng hộp "vẫn chung σ"; không nhãn đếm bit 1; bit khác nhau đầu tiên viền đậm, nhãn "khác ở ν = 3", mũi tên chỉ bit đó bị đẩy tới mép trái (6 nhãn) | bit ở vị trí $\nu$ (viền đậm) | "Chung $\sigma$; thêm bit 0, đáp số lệch 1." |
| H12 | `dgim-thung-slide.svg` | `s04-02`, `s07-10` | trạng thái cấu trúc | 25 ô bit `1011011000101110110010110`; dấu "…" ở mép trái nhãn "+6 bit 1"; sáu khung thùng từ cũ sang mới, mỗi khung một chấm ở mốc phải và nhãn cặp ngay dưới chấm "(8, r−22)", "(4, r−14)", "(4, r−8)", "(2, r−4)", "(1, r−2)", "(1, r−1)"; 7 nhãn | mốc phải (chấm đặc) | "Về quá khứ, cỡ là $1,1,2,4,4,8$ (không giảm); truy vấn cắt tối đa một thùng." |
| H13 | `dgim-cap-nhat-run-0..3.svg` (chồng lớp) | `s04-05` | trạng thái, quá trình | dải 25 bit của H12 thêm ô $r+1$; lớp 0: sáu khung cỡ 8, 4, 4, 2, 1, 1 (mỗi khung một nhãn số), ô $r+1$ trống; lớp 1: ô mới "1" nhãn "thêm thùng", ba khung cỡ 1 viền nét đứt, nhãn "ba thùng cỡ 1", chip $(2,r-4)$, $(1,r-2)$, $(1,r-1)$, $(1,r+1)$; lớp 2: hai khung cũ nhất thành một khung "2" phủ đúng hai ô `11` ở $r-2$, $r-1$, nhãn "gộp", chip $(2,r-4)$, $(2,r-1)$, $(1,r+1)$; lớp 3: nhãn "hai thùng cỡ 2: dừng" | khung vừa đổi ở mỗi lớp (viền đậm) | "**Lời giải:** hai thùng cũ nhất, thành $(2,r-1)$; gộp hai mới nhất phá quy tắc 6." (fragment cuối) |
| H14 | `dgim-truy-van-run-0..3.svg` (chồng lớp) | `s04-06` | trạng thái, quan hệ không gian | dựng từ H12 (trạng thái trước bit mới); lớp 0: dải bit và vạch nét đứt trước "r−9" nhãn "k = 10"; lớp 1 (*tìm thùng biên*): thùng $(4,r-8)$ nền `term-d` nhạt nhãn "thùng biên", ô bên trong xám nhãn "không biết", chỉ chấm mốc phải rõ; lớp 2 (*cộng thùng*): ngoặc trên các thùng mới hơn nhãn "T = 4"; lớp 3: bốn bit thật của thùng, ba bit ngoài đoạn hỏi nét đứt nhãn "ngoài" (5 nhãn) | thùng biên (`term-d`) | "**Trực quan.** Chỉ biết mốc phải của $b^*$: thật 5, đoán thừa 1." |
| H15 | `dgim-sai-so-slide.svg` | `s04-10` | cấu trúc (phân rã) | thanh hậu tố chia hai đoạn: đoạn phải nhãn "T ≥ 2^μ − 1" (các thùng cỡ $1,2,\ldots,2^{\mu-1}$, mỗi cỡ một khung); đoạn trái nhãn "π bit 1", nằm trong khung thùng biên cỡ $2^\mu$ (`term-d`) nhãn "cỡ 2^μ", "đoán 2^(μ−1)" | thùng biên (`term-d`), đoạn $\pi$ viền đậm | "Phần đoán sai $\le\tD{2^{\mu-1}}$, còn $y_k\ge\tD{2^\mu}$." |
| H16 | `hai-phim-slide.svg` | `s05-01` | so sánh | cột theo tuần "−9" … "nay": phim A mười cột cao 1, phim B một cột cao 2 ở tuần "nay"; khung nét đứt bao tuần "nay" nhãn "một tuần"; dưới các cột một dải hồ sơ trọng số hai hàng mảnh: hàng cửa sổ cao 1 trong khung, 0 ngoài khung, vạch dốc đứng nhãn "cắt", cuối hàng "A 1 < B 2"; hàng "trọng số 0,9^i" thấp dần về bên trái, cuối hàng "A 6,51 > B 2" | khung một tuần (nét đứt); tổng của A (viền đậm) | "Cửa sổ một tuần chọn B; trọng số $0{,}9^i$ chọn A." |
| H17 | `trong-so-tuoi-slide.svg` | `s05-02` | quan hệ không gian (biểu đồ cột) | cột trọng số theo tuổi 0…30 với $c=0{,}1$: "1" ở tuổi 0, "0,35" ở tuổi 10, "0,04" ở tuổi 30; khung nét đứt cao 1 phủ tuổi 0–9 nhãn "cửa sổ 10"; nhãn "cùng tổng 10" đặt cạnh cả khung lẫn các cột | cột tuổi 10 (viền đậm) | "**Trực quan.** Không cắt; tuổi 10 còn $0{,}35$." |
| H18 | `bo-nho-slide.svg` | `s06-01` | so sánh | hai khung xếp dọc chung một trục log theo bit (vạch $10^2$ … $10^{10}$); khung trên "IPv4 khác nhau": "FM, 21 hàm: 147 bit", "đếm đúng: 2^32 bit", ngoặc "≈ 29 triệu lần", "lệch > 8 lần: ≤ 0,0029"; khung dưới "10^9 yêu cầu cuối": "DGIM: 2 130 bit", "đếm đúng: 10^9 bit", ngoặc "≈ 469 nghìn lần", "sai ≤ 50%: chắc chắn" (5 nhãn mỗi khung) | hai thanh cấu trúc nhỏ (viền đậm) | "Nhỏ hơn đếm đúng hơn 469 nghìn lần." |
| H19 | `dgim-hai-truy-van-slide.svg` | `s07-11` | trạng thái, quan hệ không gian | hai hàng, mỗi hàng 25 ô bit của H12; hàng (a): vạch nét đứt trước $r-4$ nhãn "k = 5", thùng $(2,r-4)$ nền `term-d` nhạt nhãn "1 trong 2", bit 1 ở $r-7$ nét đứt; hàng (b): vạch trước $r-14$ nhãn "k = 15", thùng $(4,r-14)$ nền `term-d` nhãn "1 trong 4", ba bit 1 ở $r-21$, $r-19$, $r-18$ nét đứt; ngoặc "T = 2", "T = 8", một nhãn "thùng biên" (7 nhãn) | hai thùng biên (`term-d`) | không dòng riêng: công thức có nhãn và hai dòng thay số $y_5=2+1$, $y_{15}=8+1$ của mặt trang đọc trên hình |
| H20 | `tk-fm.svg`, `tk-ams.svg`, `tk-cm.svg`, `tk-dgim.svg`, `tk-pho-bien.svg` (năm hình nhỏ, cao khoảng hai dòng chữ) | `s06-03`, `s06-04` | quá trình (mỗi thuật toán một hình bước) | fm: chuỗi `11100`, đuôi `00` nền `term-a`, nhãn "R = 2"; ams: 15 ô của dòng, ô 6 viền đậm, cung tới ô 9, 13, 14, nhãn "v = 4"; cm: ba cột chồng "f_u + nhiễu", ô 78 viền đậm; dgim: khung 8, 4, 4, 2, 1, 1, vạch cắt nét đứt trong khung biên, nhãn "nửa thùng biên"; pho-bien: cột điểm giảm dần, vạch ngưỡng θ nét đứt, cột dưới vạch gạch chéo nhãn "xóa" (mỗi hình ≤ 2 nhãn) | phần quyết định của mỗi thuật toán (đuôi dài nhất, bộ đếm, ô nhỏ nhất, thùng biên, ngưỡng) | không dòng riêng: cột "Cách chạy" và "Vì sao đúng" của bảng là lời của hình; mỗi hình dùng lại ví dụ chính của mạch nó (H5, H9, H10, H12) |

Vòng 3 đổi nhãn (chi tiết ở trường "Hình:" của từng trang): H2 "rộng 100" dưới cả hai bảng và "mười ô cạnh 1"; H4 "σ: dưới |U| bit" thay "trạng thái σ"; H5 thêm "h⁽¹⁾, 5 bit"; H11 "chung σ′" và "cùng đáp số"; H14 "1 tới 4 bit", chip $(4,r-8)$ chỉ từ lớp 1; H18 khung dưới "một IP, 10^9 cuối", nhãn đơn vị "= 512 MiB", "= 125 MB"; H20 nhãn "h(c)", "15·7 = 105", "T = 4", "+ 4/2", "× (1 − c)". Mọi nhãn ≤ 5 âm tiết, mỗi khung ≤ 7 nhãn.

Chồng lớp (H1, H3, H8, H13, H14) dùng `figure.handrun-stack` (mục 2). Trang có hình: 22 trang (`s01-06`, `s01-09`, `s01-12`, `s02-02`, `s02-03`, `s02-11`, `s03-01`, `s03-03`, `s03-06`, `s03-11`, `s04-01`, `s04-02`, `s04-05`, `s04-06`, `s04-10`, `s05-01`, `s05-02`, `s06-01`, `s06-03`, `s06-04`, `s07-10`, `s07-11`). Mỗi mạch nội dung có ít nhất một hình (NT29): mạch 1 ba, mạch 2 ba, mạch 3 bốn, mạch 4 năm, mạch 5 hai, mạch 6 ba (H18, H20 trên hai bảng), recitation hai (H12 dùng lại, H19). Hai trang bảng `s06-03`, `s06-04` giữ trần 60 của bảng tổng kết (tiêu đề "Bảng tổng kết"); hình nhỏ H20 không mang chữ ngoài hai nhãn mỗi hình. Các trang chạy tay `s02-06`, `s03-08`, `s03-14`, `s05-05` dùng bảng vết hiện dần theo hàng (NT30: bảng vết là bảng tính của NT23), không hình.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên; loại nội dung NT30; nguồn trong ghi chú; mặt trang (chữ cuối hay gần cuối); hình hay fragment; ghi chú diễn giả (tóm tắt); quyết định; số đếm dự kiến (bộ đếm mô phỏng, mục 10); `note-topic-id`; mục tiêu (NT34). Trang không có trường "Hình" là trang không hình.

### Mạch 1 — Mở đầu (`#/1`, 13 trang, 18 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng bước 1–3 của NT-DSFA-14 cho hai bài toán (ghi chú §1), mỗi bài toán đi đúng thứ tự bài toán → ví dụ → ứng dụng: dòng mười lăm phần tử (`s01-06`) và tần suất, mômen (`s01-07`); bài toán đếm trên toàn dòng (`s01-08`), ví dụ (`s01-09`), ứng dụng (`s01-10`); bài toán đếm bit 1 trong cửa sổ trượt (`s01-11`), ví dụ có câu hỏi (`s01-12`), ứng dụng (`s01-13`). Giá của lời giải chính xác (512 MiB, $d$ bộ đếm, 125 MB) đứng trên mặt trang ngay từ `s01-05`, rồi ở trang đặc tả của từng bài toán. Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán. Ví dụ tính tay chính của mạch: cửa sổ trên dòng bit của $\mathrm a$ (`s01-12`).

#### `lec09-s01-01` — Bìa

- **Mục đích; việc của sinh viên:** nêu luận đề của bài; đọc.
- **Mặt trang:**
  - tiêu đề "Dòng dữ liệu: đếm, mômen và cửa sổ", "Bài 09"
  - luận đề "Bộ nhớ nhỏ hơn dòng dữ liệu rất nhiều vẫn đủ để đếm gần đúng có bảo đảm." (18 âm tiết ≤ 22, một câu, không `<br>`, `THESIS22`)
  - tên học phần, học kỳ, trường; ghi công "Theo *Mining of Massive Datasets*, http://www.mmds.org" (NT-DSFA-6, NT-DSFA-8)
- **Ghi chú diễn giả:** "bộ nhớ nhỏ" có số: Flajolet–Martin với 21 hàm băm giữ 147 bit; DGIM cho cửa sổ $10^9$ bit giữ $2\,130$ bit, khoảng 266 byte; Count-Min với $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$ giữ $14\,000$ bộ đếm, không phụ thuộc độ dài dòng. "Gần đúng" có cận: xác suất (Flajolet–Martin, AMS, Count-Min) hay tất định (DGIM, sai không quá 50%). Lời giải chính xác cần 512 MiB cho số địa chỉ IPv4 khác nhau và 125 MB cho một cửa sổ $10^9$ lượt. Nguồn: ghi chú, đoạn mở đầu; Mệnh đề 09.33; Hệ quả 09.16.
- **Quyết định:** thêm; luận đề do điều phối viên chọn (2026-12-23, đóng điểm chờ 8), đúng cho cả bốn cấu trúc. Các từ "bộ nhớ", "đếm gần đúng", "dòng dữ liệu" đã có ở Bài 08.
- **Số đếm:** không tính (bìa). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec09-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** mạch 1, khung NT11.
- **Mục đích:** nhắc các công cụ dùng ngay: mô hình đọc một lượt và giá của một bộ đếm (dùng ngay ở `s01-05`, `s01-08`), Markov, cận hợp và độc lập; quy ước tên phần tử.
- **Việc của sinh viên:** tính số bit của một bộ đếm tới $10^9$.
- **Loại NT30:** không thuộc năm loại (nhắc lại).
- **Nguồn:** ghi chú, Kiến thức tiên quyết (Định nghĩa 08.1, 08.3); Bổ đề 01.21.
- **Mặt trang:**
  - "**Nhắc lại:** thuật toán dòng đọc một lượt; đếm tới $r$ cần $\lceil\log_2(r+1)\rceil$ bit."
  - "Cận hợp, độc lập, Markov:"
  - công thức hiển thị $\Pr[A\cup B]\le\Pr[A]+\Pr[B];\qquad\Pr[A\cap B]=\Pr[A]\Pr[B];\qquad\Pr[Z\ge\alpha]\le\dfrac{\mathbb E[Z]}{\alpha},\ Z\ge0$
  - "**Ký hiệu:** dòng $x_1,x_2,\ldots$ trên tập vũ trụ (universal set) $\mathcal U$."
- **Ghi chú diễn giả:** thuật toán dòng một lượt đọc mỗi phần tử đúng một lần (Định nghĩa 08.1); chi phí gồm bộ nhớ, số phép mỗi phần tử, số lượt đọc và sai số (Định nghĩa 08.3). Bộ đếm tới $10^9$ cần $\lceil\log_2(10^9+1)\rceil=30$ bit. Tên phần tử viết đứng $\mathrm a,\mathrm b,\mathrm c,\mathrm d$ để không lẫn với thùng $b$ của mạch 4. Cận hợp (union bound): xác suất của hợp không vượt tổng các xác suất, dùng ở Định lý 09.11 và mẹo trung vị. Biến chỉ báo có kỳ vọng bằng xác suất của biến cố. Với $\mathbb E[Z]=4$, Markov cho $\Pr[Z\ge8]\le1/2$. Hồ chứa của Bài 08 được nhắc tại chỗ ở `s03-10`; chi phí khấu hao ở mạch 4; nguyên lý chuồng bồ câu ở `s02-02`. Nguồn: ghi chú, Kiến thức tiên quyết và câu hỏi ôn nhanh.
- **Quyết định:** sửa ở vòng 1: dòng hồ chứa (không dùng ở mạch 1) thay bằng mô hình đọc một lượt và giá của một bộ đếm; Markov ở dòng hiển thị (INLINEREL); vòng 2: cận hợp và độc lập (hai biến cố độc lập) cùng dòng hiển thị, theo thứ tự của dòng chữ, để dòng "Trực quan." ở `s02-10` (cộng xác suất, nhân xác suất) dựa vào trang này; số 30 bit dùng lại ở bảng giá `s01-05`.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-01`. **Mục tiêu:** —.

#### `lec09-s01-03` — Mục tiêu học tập

- **Mặt trang:** sáu dòng, mỗi dòng động từ cộng đối tượng, ≤ 12 âm tiết (NT11, NT34), theo sáu mục tiêu của ghi chú:
  1. "Đặc tả hai bài toán đếm, chọn thuật toán" (9)
  2. "Chạy Flajolet–Martin, chứng minh cận sai số" (10)
  3. "Chạy biến AMS, chứng minh không chệch" (7)
  4. "Chọn tham số Count-Min, chứng minh bảo đảm" (10)
  5. "Duy trì DGIM, chứng minh bộ nhớ, sai số" (9)
  6. "Cập nhật điểm suy giảm, chặn số điểm" (8)
- **Ghi chú diễn giả:** đủ câu của sáu mục tiêu (ghi chú, Mục tiêu học tập), mỗi mục tiêu kèm mạch và bài tập theo mục 7: 1 ở mạch 1 và Tổng kết, Bài tập 09.1, 09.7, 09.15; 2 ở mạch 2 và đầu mạch 3, Bài tập 09.2, 09.3, 09.8, 09.14, 09.16–09.18; 3 ở mạch 3, Bài tập 09.9, 09.10, 09.19; 4 ở mạch 3, Bài tập 09.4, 09.20; 5 ở mạch 4, Bài tập 09.5, 09.11–09.13, 09.21; 6 ở mạch 5, Bài tập 09.6. Mục tiêu 2 gồm cả gộp nhiều hàm băm; mục tiêu 5 gồm bộ nhớ $O(\log^2N)$ bit và sai số tương đối 50%. Nguồn: ghi chú Bài 09, Mục tiêu học tập; `exercises.md`, bảng mục tiêu.
- **Quyết định:** thêm; dạng ngắn theo `outline.md` §6.1, sửa dòng 1, 2, 5, 6 để giữ đủ động từ của ghi chú và không chép 8 từ liền của ghi chú (NT4, mục 12).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả sáu.

#### `lec09-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`, xếp trong lưới HTML (không ảnh): mục 1 ở hàng trên; hai cột `div.ex-grid2` có tiêu đề cột "Trên toàn dòng" (mục 2, 3) và "Trong cửa sổ" (mục 4, 5); mục 6, 7 ở hàng dưới.
  1. "Mở đầu: đếm trên dòng dữ liệu với bộ nhớ nhỏ"
  2. "Đếm phần tử phân biệt: thuật toán Flajolet–Martin"
  3. "Gộp ước lượng, biến AMS và phác thảo Count-Min"
  4. "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM"
  5. "Cửa sổ suy giảm mũ và phần tử phổ biến"
  6. "Tổng kết"
  7. "Bài tập trên lớp"
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán đếm trên toàn dòng, mạch 4–5 giải bài toán đếm trong cửa sổ trượt; mạch 2, 4 là thuật toán chính, mạch 3, 5 là cải tiến và thuật toán phụ khi giới hạn của thuật toán chính lộ ra: $2^R$ kẹt ở lũy thừa của 2 và không cho tần suất; DGIM cần một biểu diễn cho mỗi phần tử và có biên cứng. Bố cục hai cột lấy từ hình cấu trúc chương của ghi chú (`note-cau-truc-chuong-09.svg`), dựng lại bằng HTML. Đọc trước: ghi chú Bài 09, Mục 1. Nguồn: ghi chú Bài 09, tên các mục `##`.
- **Quyết định:** sửa ở vòng 1: lưới hai cột cho thấy hai nhánh của bài; tên mạch 2–5 trùng tên mục `##` của ghi chú (`NOTECOPY` dự kiến, mục 11).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec09-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** mạch 1, khung NT11: một hộp duy nhất nêu câu hỏi trung tâm của ghi chú, nói bằng ba yêu cầu của một trang web và giá của lời giải chính xác.
- **Việc của sinh viên:** đoán, trước khi học, bộ nhớ nhỏ đến đâu thì đếm vẫn còn dùng được.
- **Mặt trang:**
  - một hộp: bảng `Yêu cầu | Đếm đúng giữ`: IPv4 khác nhau | $2^{32}$ bit, 512 MiB; yêu cầu của từng IP | mỗi IP một bộ đếm 30 bit; như trên, $10^9$ yêu cầu cuối | mỗi IP $10^9$ bit, 125 MB
  - "**Câu hỏi:** nhớ ít hơn nhiều thì sai bao nhiêu?" (trong cùng hộp, dưới bảng)
- **Ghi chú diễn giả:** ba yêu cầu là ba bài toán của bài: $F_0$ trên toàn dòng; tần suất $f_u$; số bit 1 trong cửa sổ của dòng bit "yêu cầu là của địa chỉ này". Lời giải chính xác: véc-tơ bit đánh dấu từng địa chỉ IPv4; một bộ đếm cho mỗi địa chỉ đã gặp (Nhận xét 09.3); bộ đệm vòng giữ $N$ bit cuối, $10^9/8$ byte $=125$ MB cho mỗi dòng bit (ghi chú §1.3). Câu trả lời theo mạch, chỉ ở đây: mạch 2: một số $R$ trong 7 bit, $2^R$ trong $(d/4,4d)$ với xác suất ít nhất $0{,}615$; mạch 3: trung vị của 21 hàm băm, 147 bit, lệch quá 8 lần với xác suất không quá $0{,}0029$; biến AMS cho $F_2$, Count-Min cho tần suất với $14\,000$ bộ đếm; mạch 4: DGIM giữ 266 byte cho cửa sổ $10^9$ bit, sai không quá 50%; mạch 5: điểm suy giảm giữ ít hơn $1/(c\theta)$ phần tử. Ba yêu cầu này trở lại ở câu hỏi tổng hợp của mạch 6. Nguồn: ghi chú, đoạn mở đầu, Nhận xét 09.3, §1.3, câu hỏi ôn 2 cuối chương.
- **Quyết định:** sửa ở vòng 1: bảng giá lời giải chính xác thay cho "vài trăm byte" (Count-Min cần $14\,000$ bộ đếm); ba yêu cầu trùng câu hỏi tổng hợp `s06-02`, nên bài có một tình huống xuyên suốt; vòng 2: cột "Đếm đúng giữ" nói lời giải chính xác giữ gì (véc-tơ $2^{32}$ bit; bộ đếm 30 bit của `s01-02` cho từng IP; $10^9$ bit cuối cho từng IP), bỏ $d$ chưa định nghĩa; `s06-01` khép đủ ba hàng.
- **Số đếm:** đo ở mục 10. **note-topic-id:** đoạn mở đầu. **Mục tiêu:** —.

#### `lec09-s01-06` — Dòng mười lăm phần tử: bốn câu hỏi đếm

- **Mạch / bước:** mạch 1; dữ liệu mở bài toán 1 (ghi chú §1.1, Ví dụ 09.1), bước 1.
- **Mục đích:** cho bốn câu hỏi đếm trên một dòng nhỏ; ba câu chỉ cần số lần, câu cuối cần vị trí.
- **Việc của sinh viên:** trả lời bốn câu trên hình trước khi đáp số hiện ra.
- **Loại NT30:** cấu trúc (dữ liệu): hình H1.
- **Nguồn:** ghi chú Ví dụ 09.1 (MMDS Ví dụ 4.7).
- **Mặt trang:**
  - danh sách đánh số (`<ol>`): "phần tử khác nhau: 4" "số lần của $\mathrm a$: 5" "tổng bình phương số lần: 59" "$\mathrm a$ trong 8 vị trí cuối: 3"
  - "Câu cuối cần vị trí." (khẳng định của hình, ngay dưới hình)
- **Hình:** `dong-muoi-lam-run-0..2.svg` (H1, chồng lớp `figure.handrun-stack`, vòng 3); nhãn "8 vị trí cuối" và số vị trí 1–15; không cột đếm. Lớp 0: mười lăm ô, không tô; lớp 1 (cùng fragment đáp số câu 2): năm ô $\mathrm a$ nền nhạt; lớp 2 (cùng fragment câu 4): ba ô $\mathrm a$ trong ngoặc viền đậm. Hình không lộ đáp số trước khi sinh viên đếm.
- **Fragment** (mạch mở đầu, NT-DSFA-16 c): bốn lượt, mỗi lượt hiện đáp số sau dấu hai chấm của một câu; lượt cuối hiện thêm dòng khẳng định.
- **Ghi chú diễn giả:** vị trí của $\mathrm a$: 1, 6, 9, 13, 14; $\mathrm b$: 2, 4, 10, 15; $\mathrm c$: 3, 7, 12; $\mathrm d$: 5, 8, 11. Câu (3): $5^2+4^2+3^2+3^2=59$, phép tính đứng ở trang sau. Câu (4): vị trí 9, 13, 14. Hai dòng có cùng số lần của mỗi phần tử mà khác thứ tự cho ba đáp số đầu như nhau, đáp số thứ tư khác (Bài tập 09.1(b)). Nguồn: ghi chú Ví dụ 09.1.
- **Quyết định:** sửa ở vòng 1: bốn câu và bốn đáp số trên mặt trang, đáp số hiện dần; bỏ cột đếm khỏi H1 để không lộ đáp số.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-07` — Tần suất và mômen

- **Mạch / bước:** mạch 1; định nghĩa đại lượng của bài toán 1 (Định nghĩa 09.1).
- **Mục đích:** gọi tên ba số đầu của `s01-06` bằng một công thức.
- **Việc của sinh viên:** tính $F_0$, $F_1$, $F_2$ của dòng mười lăm phần tử từ số lần.
- **Loại NT30:** không thuộc năm loại (định nghĩa có công thức).
- **Nguồn:** ghi chú Định nghĩa 09.1 và đoạn sau.
- **Mặt trang:**
  - "**Định nghĩa.** Tần suất (frequency) $f_u$: số vị trí mang $u$; mômen (moment) bậc $p$:"
  - công thức hiển thị $F_p=\displaystyle\sum_{u\in\mathcal U}\underbrace{f_u}_{(1)}{}^{\underbrace{p}_{(2)}},\qquad0^0=0$
  - "(1) tần suất · (2) bậc." (`.formula-legend`)
  - "$F_0=d$ phần tử khác nhau; $F_1=r$, độ dài dòng."
  - công thức hiển thị (dòng thay số, dòng mười lăm phần tử) (`aligned`, ba dòng; số hạng theo $\mathrm a,\mathrm b,\mathrm c,\mathrm d$) $F_0=\underbrace{1}_{\mathrm a}+1+1+1=4,\quad F_1=\underbrace{5}_{\mathrm a}+4+3+3=15,\quad F_2=\underbrace{5^2}_{\mathrm a}+4^2+3^2+3^2=\underbrace{25}_{\mathrm a}+16+9+9=59$
  - "**Trực quan.** Phần của $\mathrm a$: $1/4$, $5/15$, $25/59$, tăng theo bậc."
- **Ghi chú diễn giả:** quy ước $0^0=0$ làm phần tử không xuất hiện góp 0 vào $F_0$, nên $F_0$ chỉ đếm phần tử đã gặp chứ không đếm cả $\lvert\mathcal U\rvert$. $F_2=59$ khác $F_1^2=225$. $F_2$ còn gọi là số bất ngờ (surprise number, tên của MMDS): $F_2$ lớn khi vài phần tử chiếm phần lớn dòng. Ba bài toán của mạch 2–3 ước lượng $F_0$, $F_2$ và từng $f_u$. Nguồn: ghi chú Định nghĩa 09.1.
- **Quyết định:** sửa ở vòng 1: quy ước $0^0=0$ và $F_1=r$ lên mặt trang; dạng chú giải (a) với hai nhãn (NT31); vòng 2: dòng thay số đánh dấu phần của $\mathrm a$ ($5/15$ của $F_1$, $25/59$ của $F_2$), để dòng "Trực quan." có số để nhìn.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-08` — Bài toán đếm trên toàn dòng

- **Mạch / bước:** mạch 1; bước 1 của bài toán 1 (Định nghĩa 09.2).
- **Mục đích:** đặc tả đầu vào, đầu ra kèm bảo đảm, giới hạn bộ nhớ và giá của lời giải chính xác.
- **Việc của sinh viên:** đọc giá của lời giải chính xác và so với giới hạn.
- **Loại NT30:** không thuộc năm loại (đặc tả).
- **Nguồn:** ghi chú §1.2, Định nghĩa 09.2, Nhận xét 09.3.
- **Mặt trang:**
  - "**Đầu vào:** dòng trên $\mathcal U$."
  - "**Đầu ra:** ước lượng $F_0$, $F_2$ hay $f_u$, sai quá mức cho trước với xác suất $\le\delta$."
  - "Bộ nhớ ít hơn nhiều so với đếm chính xác: bảng băm $d$ phần tử hay $2^{32}$ bit."
- **Ghi chú diễn giả:** "sai quá mức cho trước" là sai quá một hệ số hay một lượng cho trước; $\delta\in(0,1)$ cho trước. Truy vấn có thể đến sau mỗi phần tử; số phép toán mỗi phần tử không tăng theo $r$. Lời giải chính xác (Nhận xét 09.3): bảng băm chứa các phần tử đã gặp, $d$ phần tử; hay véc-tơ bit đánh dấu từng phần tử của $\mathcal U$, $\lvert\mathcal U\rvert$ bit; tần suất và $F_2$ cần $d$ bộ đếm. Địa chỉ IPv4: $2^{32}$ bit, 512 MiB mỗi trang web, 500 GiB cho một nghìn trang. Nguồn: ghi chú §1.2, đoạn mở §1.
- **Quyết định:** sửa ở vòng 1: giá của lời giải chính xác lên mặt trang (việc của sinh viên có đáp số trên trang); bảng đủ của Nhận xét 09.3 ở ghi chú diễn giả để trang ≤ 40; vòng 2: hai lời giải chính xác (bảng băm, véc-tơ bit) gộp vào dòng giới hạn bộ nhớ, bỏ vẻ mâu thuẫn giữa "$d$ phần tử" và "512 MiB" (câu hỏi tự kiểm tra 3 của §1).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-09` — Ví dụ: hai dòng cùng $d$, khác $F_2$

- **Mạch / bước:** mạch 1; bước 2 của bài toán 1 (Ví dụ 09.2).
- **Mục đích:** cho thấy với cùng đầu vào cỡ $r$, $d$, chỉ đầu ra $F_2$ phân biệt được hai dòng.
- **Việc của sinh viên:** đọc số hình, bề rộng, diện tích trên hình và kiểm hai dòng thay số.
- **Loại NT30:** so sánh: hình H2.
- **Nguồn:** ghi chú Ví dụ 09.2 (MMDS Ví dụ 4.6).
- **Mặt trang:**
  - "Hai dòng một trăm phần tử, mỗi dòng $d=11$."
  - công thức hiển thị (dòng thay số) $F_2=10^2+10\cdot9^2=910,\qquad F_2=90^2+10\cdot1^2=8\,110$
  - "Số hình: $F_0$; bề rộng: $F_1$; diện tích: $F_2$." (khẳng định của hình)
  - "Chỉ $F_2$ tách hai dòng: một vuông gần trọn diện tích."
- **Hình:** `hai-dong-tram-slide.svg` (H2), vẽ lại ở vòng 2: mỗi phần tử một hình vuông cạnh $f_u$, xếp sát trên một đường đáy, hai bảng cùng tỉ lệ (khoảng 4 px mỗi đơn vị); trái: một vuông $10\times10$ và mười vuông $9\times9$; phải: một vuông $90\times90$ và mười ô $1\times1$; nhãn "đều nhất", "lệch nhất", "rộng 100" (dưới cả hai bảng, mỗi bảng một nhãn), "diện tích 910", "diện tích 8 110", "mười ô cạnh 1" (đường dẫn mảnh chỉ vào mười ô $1\times1$) (7 nhãn). Vuông $90\times90$ cao khoảng 360 px: đo trang ở 1600×900; nếu chật, hạ tỉ lệ còn 3,5 px mỗi đơn vị cho cả hai bảng.
- **Ghi chú diễn giả:** dòng đều nhất: một phần tử 10 lần, mười phần tử 9 lần; dòng lệch nhất: một phần tử 90 lần, mười phần tử 1 lần. Bài tập 09.15 chứng minh hai dòng này cho $F_2$ nhỏ nhất và lớn nhất khi $r=100$, $d=11$. Nguồn: ghi chú Ví dụ 09.2.
- **Quyết định:** sửa ở vòng 1: nhãn chiều cao cột và hai dòng thay số để sinh viên tự kiểm; câu nối về đầu ra của bài toán; vòng 2: cột thay bằng hình vuông cạnh $f_u$, nên ba mômen thấy cùng lúc: cùng 11 hình, cùng bề rộng 100, diện tích chênh gần 9 lần.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-10` — Ứng dụng của bài toán đếm trên toàn dòng

- **Mạch / bước:** mạch 1; bước 3 của bài toán 1.
- **Mục đích:** nêu hệ thống thật gặp bài toán 1, đại lượng nó đếm và cấu trúc gần đúng nó dùng.
- **Việc của sinh viên:** ghép mỗi hàng với đại lượng $F_0$ hay $f_u$.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú §1.2 "Ứng dụng.", Nhận xét 09.12, 09.28.
- **Mặt trang:**
  - bảng `Hệ thống | Đếm gì | Cấu trúc gần đúng`: Redis `PFCOUNT`, `PFMERGE` | khách khác nhau, gộp ngày | HyperLogLog; BigQuery, Spark SQL | giá trị khác nhau | HyperLogLog++; Redis `CMS.QUERY` | lượt mỗi khóa | Count-Min
  - "HyperLogLog: mỗi nhóm giá trị băm một Flajolet–Martin."
- **Ghi chú diễn giả:** Redis (`PFADD`, `PFCOUNT`, `PFMERGE`), BigQuery (`HLL_COUNT.*`), Spark SQL (`approx_count_distinct`) dùng HyperLogLog hay HyperLogLog++; ca mẫu của Redis là đếm người khác nhau ghé một trang; `PFMERGE` và `HLL_COUNT.MERGE_PARTIAL` gộp cấu trúc từng ngày thành cấu trúc cả tháng (Nhận xét 09.12). HyperLogLog chia các giá trị băm thành nhiều nhóm theo vài bit đầu và giữ một độ dài đuôi lớn nhất cho mỗi nhóm, như Flajolet–Martin. Redis kiểu Count-min sketch (`CMS.INCRBY`, `CMS.QUERY`) ước lượng tần suất, có thể đếm thừa do va chạm. Nguồn: tài liệu Redis *HyperLogLog*, *Count-min sketch*; BigQuery *HyperLogLog++ functions*; Spark SQL *Aggregate functions* (đọc ngày 2026-12-23); ghi chú §2.4.
- **Quyết định:** thêm ở vòng 1 (tách từ bảng ứng dụng chung): ứng dụng của bài toán 1 đứng ngay sau ví dụ của nó; phép gộp `PFMERGE` chỉ nêu ở đây. Không số liệu hiệu năng. Vòng 2: cột "Cấu trúc gần đúng" và dòng HyperLogLog nói vai của cấu trúc (giữ độ dài đuôi như thuật toán của mạch 2); không câu chỉ đường tới mạch sau (VP).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-11` — Bài toán đếm bit 1 trong cửa sổ trượt

- **Mạch / bước:** mạch 1; bước 1 của bài toán 2 (Định nghĩa 09.4).
- **Mục đích:** đặc tả bài toán thứ hai từ câu hỏi (4) của `s01-06`, kèm giá của lời giải chính xác.
- **Việc của sinh viên:** đổi câu hỏi "$\mathrm a$ trong 8 vị trí cuối" thành đếm bit 1.
- **Loại NT30:** không thuộc năm loại (đặc tả); hình cửa sổ ở trang kế.
- **Nguồn:** ghi chú §1.3, Định nghĩa 09.4 và đoạn sau.
- **Mặt trang:**
  - "**Đầu vào:** dòng bit; cửa sổ trượt (sliding window) $N$ bit; truy vấn $k\le N$."
  - "**Đầu ra:** $\widehat y_k$ sai tương đối chặn trước; $y_k$: bit 1 trong $k$ vị trí cuối."
  - "Nhớ ít hơn nhiều so với $N$ bit."
- **Ghi chú diễn giả:** thay phần tử bằng bit 1 nếu là $\mathrm a$, bit 0 nếu không: câu hỏi (4) của `s01-06` thành $y_8$. Vị trí $i$ còn trong cửa sổ khi $r-N+1\le i\le r$; $N$ cố định trước khi dòng bắt đầu; mỗi bit được xử lý trước bit sau; bộ nhớ phải ít hơn nhiều so với $N$ bit. Truy vấn nhận mọi $k\le N$, không chỉ $k=N$: cùng một cấu trúc trả lời "8 vị trí cuối" lẫn "5 vị trí cuối". Lời giải chính xác giữ $N$ bit cuối trong một bộ đệm vòng (circular buffer), bit mới ghi đè ô của bit cũ nhất; với $N=10^9$ lượt truy cập, mỗi URL cần $10^9/8$ byte $=125$ MB (CS246 2017, phần 1, trang chiếu 13). Nguồn: ghi chú §1.3.
- **Quyết định:** sửa ở vòng 1: "gần" thành sai tương đối chặn trước; giá của bộ đệm vòng lên mặt trang. Không hình để giữ ≤ 40 (hình cửa sổ ở `s01-12`). Vòng 2: giá 125 MB và nguồn gốc của nó ($10^9$ bit cuối cho từng IP) đã ở bảng `s01-05`, nên dòng giá bỏ khỏi trang này; trang về 30, bù cho `s01-10` lên 40 (trung vị phần giảng).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-12` — Ví dụ: cửa sổ trên dòng bit của $\mathrm a$

- **Mạch / bước:** mạch 1; bước 2 của bài toán 2 (Ví dụ 09.3); câu hỏi của mạch (NT33), fragment theo NT-DSFA-16 c; ví dụ tính tay chính của mạch (NT23).
- **Mục đích:** thấy cửa sổ trượt làm số đếm giảm dù bit mới là 0, nên trạng thái phải nhớ vị trí bit 1.
- **Việc của sinh viên:** trả lời câu hỏi trước khi bấm.
- **Loại NT30:** trạng thái, quá trình: chồng lớp H3, ba hàng xếp dọc như một bảng vết.
- **Nguồn:** ghi chú Ví dụ 09.3; câu hỏi tự kiểm tra 2 của §1.
- **Mặt trang:**
  - "**Câu hỏi:** bit 16, 17 đều là 0; $y_8$ sau mỗi bit?" (một hộp; $N=8$, $y_8=3$ ở nhãn hình)
  - "**Lời giải:** 3, rồi 2: bit 9 rời; bộ đếm tổng không biết, phải nhớ vị trí." (fragment cuối)
- **Hình:** `cua-so-bit-a-run-0..2.svg` (H3), `figure.handrun-stack`; nhãn "a ↦ 1", "N = 8", "y₈ = 3", "y₈ = 3", "y₈ = 2", "rời", "tổng vẫn 5" (7 nhãn); lớp 0 có hàng số vị trí 1–17, ô 16 và 17 nét đứt có dấu "?"; lớp 2 đặt "tổng vẫn 5" cạnh "y₈ = 2" (lệch $x$); hai nhãn "y₈ = 3" ở hai hàng cách nhau hơn 1,5 cỡ chữ.
- **Fragment:** lớp 1 (hàng $r=16$ dưới hàng $r=15$, khung 9–16, nhãn "y₈ = 3"); lớp 2 (hàng $r=17$, khung 10–17, ô 9 nét đứt "rời", nhãn "y₈ = 2"); dòng "Lời giải:".
- **Ghi chú diễn giả:** dòng bit `100001001000110`; cửa sổ vị trí 8–15 là `01000110`. Sau bit 16 cửa sổ 9–16 là `10001100`, vẫn 3; sau bit 17, bit 1 ở vị trí 9 rời, còn 2. Phương án sai thường gặp: "3, 3", coi bit 0 không đổi số đếm; "2, 2", trừ ngay bit cũ nhất. Một bộ đếm tổng không biết bit 1 nào rời cửa sổ: `10` và `01` cùng tổng 1, khác đáp số với $k=1$. Nguồn: ghi chú Ví dụ 09.3, câu hỏi tự kiểm tra 2 của §1.
- **Quyết định:** sửa ở vòng 1: H3 vẽ thành ba hàng (không chồng ba khung lên một dải), hàng chữ $\mathrm{a\,b\,c\,b\,d}\ldots$ và nhãn "a ↦ 1" ở lớp 0; kết luận "phải nhớ vị trí" lên mặt trang.
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

#### `lec09-s01-13` — Ứng dụng của bài toán cửa sổ

- **Mạch / bước:** mạch 1; bước 3 của bài toán 2 và của biến thể suy giảm (mạch 5).
- **Mục đích:** nêu hệ thống thật đếm trên phần gần đây của dòng và cái giá của cách làm chính xác.
- **Việc của sinh viên:** đọc chi phí của hàm cửa sổ cần mọi phần tử.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú §1.3 đoạn Flink, Nhận xét 09.40.
- **Mặt trang:**
  - bảng `Hệ thống | Cửa sổ | Cách làm`: Flink `ProcessWindowFunction` | một ngày, trượt mỗi giây | lưu mỗi phần tử $86\,400$ lần; Flink `AggregateFunction` | như trên | một giá trị mỗi cửa sổ: $86\,400$ giá trị; nhân Linux | tải trung bình | trọng số giảm theo tuổi
- **Ghi chú diễn giả:** Apache Flink: hàm cửa sổ cần mọi phần tử (`ProcessWindowFunction`) lưu một bản của mỗi phần tử cho mỗi cửa sổ chứa nó; hàm gộp dần (`ReduceFunction`, `AggregateFunction`) giữ một giá trị mỗi cửa sổ. Ghi chú không gán DGIM cho hệ thống nào. Nhân Linux tính tải trung bình bằng truy hồi `a1 = a0 * e + a * (1 - e)`, với `e` là $1-c$ (`kernel/sched/loadavg.c`, Nhận xét 09.40). Nguồn: tài liệu Apache Flink *Windows*; mã nguồn Linux (đọc ngày 2026-12-23); ghi chú §1.3, Nhận xét 09.40.
- **Quyết định:** sửa ở vòng 1: chỉ còn ứng dụng của bài toán 2 và biến thể suy giảm; cột "Cách làm" nói cách lưu, không gợi rằng Flink dùng DGIM; vòng 2: ô `AggregateFunction` ghi $86\,400$ giá trị mỗi khóa (một cho mỗi cửa sổ đang mở), để thấy hàm gộp dần chưa đóng bài toán; câu chuyển sang mạch 2 không thêm (VP: không câu chỉ đường).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-02`. **Mục tiêu:** 1.

### Mạch 2 — Đếm phần tử phân biệt: thuật toán Flajolet–Martin (`#/2`, 13 trang, 24 phút)

Bước 4–8 và 10 của NT-DSFA-14 cho bài toán 1 với thuật toán chính Flajolet–Martin (ghi chú §2): tính chất (Mệnh đề 09.5), ý tưởng (độ dài đuôi, Bổ đề 09.8), listing, chạy tay, cài đặt và chi phí, tính đúng (Mệnh đề 09.10), Định lý 09.11 với ý tưởng chứng minh và số, Bài tập 09.2. Ví dụ tính tay chính của mạch: chạy Flajolet–Martin với $h^{(1)}$ (`s02-06`).

#### `lec09-s02-00` — Đếm phần tử phân biệt: thuật toán Flajolet–Martin

- **Vị trí:** điểm vào mạch 2, `section.strand-title`, `id="mach-2"`.
- **Mặt trang:**
  - số "2."; tên mạch
  - lead: "Một số chiếm 7 bit cho đúng bậc độ lớn của số phần tử phân biệt, với xác suất có cận." (21 âm tiết)
  - keys: "độ dài đuôi · mô hình băm lý tưởng · ngưỡng hai phía"
- **Ghi chú diễn giả:** kế thừa: bài toán đếm trên toàn dòng; lời giải chính xác giữ $d$ phần tử hay $2^{32}$ bit cho địa chỉ IPv4. Nhiệm vụ: chứng minh rằng không thuật toán tất định đếm đúng nào làm tốt hơn, rồi dựng Flajolet–Martin, chạy tay và chặn sai số. Đầu ra: một hàm băm cho $2^R$ trong $(d/4,4d)$ với xác suất ít nhất $0{,}615$. Nguồn: ghi chú §2.
- **Số đếm:** không tính. **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-01` — Đếm chính xác cần $\lvert\mathcal U\rvert$ bit

- **Mạch / bước:** mạch 2; bước 4, tính chất của bài toán (Mệnh đề 09.5).
- **Mục đích:** cho thấy muốn ít bộ nhớ hơn $\lvert\mathcal U\rvert$ bit thì phải chấp nhận sai.
- **Việc của sinh viên:** đọc đủ giả thiết; nêu phần nào của giả thiết thuật toán Flajolet–Martin sẽ bỏ.
- **Loại NT30:** không thuộc năm loại (mệnh đề); hình ý chứng minh ở trang kế.
- **Nguồn:** ghi chú §2.1, Mệnh đề 09.5; đoạn mở §1.
- **Mặt trang:**
  - "**Mệnh đề.** Thuật toán tất định luôn trả đúng $d$ thì có lúc giữ $\ge\lvert\mathcal U\rvert$ bit."
  - "Ít bộ nhớ hơn thì phải cho phép sai, băm ngẫu nhiên."
- **Ghi chú diễn giả:** thuật toán dòng một lượt; IPv4 có $\lvert\mathcal U\rvert=2^{32}$. Cận đúng với véc-tơ bit đánh dấu, lời giải chính xác thứ hai của Nhận xét 09.3; bảng băm dùng $d$ phần tử, ít hơn khi $d$ nhỏ, nhưng $d$ có thể lớn tới $\lvert\mathcal U\rvert$. Một nghìn trang web cần 500 GiB. Hai giả thiết có thể bỏ: tất định (Flajolet–Martin chọn hàm băm ngẫu nhiên) và trả đúng (Flajolet–Martin trả ước lượng). Nguồn: ghi chú Mệnh đề 09.5, đoạn mở §1, đoạn đầu §2.2.
- **Quyết định:** thêm; phát biểu đủ giả thiết (bài học cổng Bài 08).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-02` — Ý tưởng chứng minh: đếm chính xác cần $\lvert\mathcal U\rvert$ bit

- **Mạch / bước:** mạch 2; bước 4, chứng minh tính chất (NT6).
- **Mục đích:** lập luận chuồng bồ câu trên tập con, hai trường hợp.
- **Việc của sinh viên:** chỉ trên hình phần tử nào phân biệt hai tập cùng cỡ.
- **Loại NT30:** cấu trúc, quá trình: hình H4.
- **Nguồn:** ghi chú chứng minh Mệnh đề 09.5 và hình `note-fm-dem-tap-con.svg`.
- **Mặt trang:**
  - "Có $2^{\lvert\mathcal U\rvert}$ tập con, ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái."
  - "Chuồng bồ câu (pigeonhole principle): $S\ne S'$ cùng $\sigma$."
  - "Khác cỡ: sai ngay; cùng cỡ: thêm $\mathrm a\in S\setminus S'$, một đáp số sai." (khẳng định của hình)
- **Hình:** `hai-tap-mot-trang-thai-slide.svg` (H4); nhãn "S = {a, b}", "S′ = {b, c}", "σ: dưới |U| bit", "đọc thêm a", "đúng: 2", "đúng: 3", "trả một số".
- **Ghi chú diễn giả:** phản chứng: mọi trạng thái dưới $\lvert\mathcal U\rvert$ bit. Cho thuật toán đọc mỗi tập con theo một thứ tự cố định. Hai tập khác cỡ: cùng trạng thái, cùng một số cho hai đáp số khác nhau. Hai tập cùng cỡ: chọn $u\in S\setminus S'$; đọc thêm $u$, dòng thứ nhất vẫn có $\lvert S\rvert$ phần tử, dòng thứ hai có $\lvert S\rvert+1$; thuật toán tất định đi tới cùng trạng thái, trả cùng một số. Trên hình: $S=\{\mathrm a,\mathrm b\}$, $S'=\{\mathrm b,\mathrm c\}$, thêm $\mathrm a$ cho đáp số 2 và 3. Nguyên lý chuồng bồ câu: $n+1$ vật vào $n$ ngăn thì một ngăn có hai vật. Nguồn: ghi chú chứng minh Mệnh đề 09.5.
- **Quyết định:** thêm; trường hợp cùng cỡ do hình chở (NT30); vòng 2: cả hai trường hợp (khác cỡ, cùng cỡ) lên dòng khẳng định.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-03` — Đuôi dài $\ell$ hiếm: cần cỡ $2^\ell$ phần tử khác nhau

- **Mạch / bước:** mạch 2; bước 5, ý tưởng (Định nghĩa 09.6).
- **Mục đích:** định nghĩa đại lượng mà thuật toán giữ, và vì sao hàm băm phải có bit cuối ngẫu nhiên.
- **Việc của sinh viên:** đọc $\rho$ của bốn chuỗi trên hình; giải thích vì sao $2x\bmod32$ hỏng (lời giải ở dòng cuối).
- **Loại NT30:** cấu trúc: hình H5.
- **Nguồn:** ghi chú Định nghĩa 09.6 và đoạn sau.
- **Mặt trang:**
  - "Độ dài đuôi (tail length) $\rho(\mathbf s)$: số bit 0 cuối của $\mathbf s$."
  - "$\tA R=\max_i\rho(h(x_i))$; ước lượng $2^{\tA R}$."
  - "Đuôi dài nhất ở $\mathrm c$: $2^{\tA R}=4$." (khẳng định của hình)
  - "Băm $2x\bmod32$ luôn chẵn: $2^{\tA R}\ge2$ dù $d=1$."
- **Hình:** `duoi-bam-slide.svg` (H5); bốn chuỗi 5 bit của $h^{(1)}$ (bỏ chuỗi $0^5$: trường hợp biên ở listing và `s02-07`); nhãn "h⁽¹⁾, 5 bit" (đầu cột), "a: ρ = 1", "b: ρ = 0", "c: ρ = 2", "d: ρ = 0", "R = 2" (6 nhãn); chỉ đuôi `00` của c nền `term-a` viền đậm, bit 0 cuối của a nền xám nhạt.
- **Ghi chú diễn giả:** chuỗi bit viết bit cao bên trái, nên đuôi là các bit bên phải. Ước lượng của dòng rỗng là 0. $2^R$ luôn là lũy thừa của 2. Phản ví dụ $2x\bmod32$ trên mã số nguyên: bit cuối luôn 0, nên $R\ge1$; mô hình băm lý tưởng ở trang sau loại trường hợp này. Thuật toán bỏ giả thiết tất định của Mệnh đề 09.5 bằng một hàm băm chọn ngẫu nhiên, và bỏ giả thiết trả đúng. Nguồn: ghi chú Định nghĩa 09.6.
- **Quyết định:** thêm; vòng 2: khẳng định của hình là dòng 3 (đuôi dài nhất, màu `term-a` chỉ cho $R$, NT32); ý "phần tử lặp" để dành cho câu hỏi của mạch ở `s02-06`; phản ví dụ $2x\bmod32$ lên mặt trang.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-04` — Số phần tử có đuôi dài: kỳ vọng $d\,2^{-\ell}$

- **Mạch / bước:** mạch 2; bước 5, ý tưởng định lượng (Định nghĩa 09.7, Bổ đề 09.8, Ví dụ 09.4).
- **Mục đích:** giải thích vì sao $R$ gần $\log_2d$.
- **Việc của sinh viên:** so hàng "đuôi $\ge\ell$" với hàng kỳ vọng.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Định nghĩa 09.7, Bổ đề 09.8, đoạn sau, Ví dụ 09.4.
- **Mặt trang:**
  - "**Giả thiết:** băm lý tưởng (ideal hash model): $h(u_1),\ldots,h(u_d)$ độc lập, đều."
  - "**Bổ đề.**"
  - công thức hiển thị $\Pr[\rho(h(u))\ge\ell]=\dfrac{2^{L-\ell}}{2^L}=2^{-\ell},\qquad\mathbb E\bigl[\#\{i:\rho(h(u_i))\ge\ell\}\bigr]=\underbrace{d}_{(1)}\cdot\underbrace{2^{-\ell}}_{(2)}$
  - "(1) số phần tử khác nhau · (2) xác suất đuôi dài." (`.formula-legend`)
  - bảng `$\ell$ ($h^{(1)}$, $d=4$) | 0 | 1 | 2 | 3`: đuôi $\ge\ell$ | $\mathrm{a\,b\,c\,d}$ | $\mathrm{a\,c}$ | $\mathrm c$ | —; kỳ vọng $4\cdot2^{-\ell}$ | 4 | 2 | 1 | $0{,}5$
  - trình bày: cột $\ell=2$ viền đậm `term-a`, dưới cột ghi $\tA R=2$; tên phần tử trong ô cùng kiểu nhãn của H5
  - "**Trực quan.** Mỗi bậc còn nửa; còn 1 khi $2^\ell\approx d$, nên $\tA R\approx\log_2d$."
- **Ghi chú diễn giả:** "đều" là đều trên $\{0,1\}^L$; $\ell$ từ 0 tới $L$. Mô hình nói về các phần tử khác nhau; cùng một phần tử luôn cho cùng giá trị. Chứng minh bổ đề: $\ell$ bit cuối bằng 0, có $2^{L-\ell}$ chuỗi như vậy trong $2^L$. Kỳ vọng xấp xỉ 1 khi $2^\ell\approx d$. Ví dụ $h^{(1)}$: $\mathrm a\mapsto10110$ (đuôi 1), $\mathrm b\mapsto01011$ (0), $\mathrm c\mapsto11100$ (2), $\mathrm d\mapsto00111$ (0); đuôi dài nhất 2, $2^2=4=d$. Phần tử lặp cho cùng giá trị băm nên không làm $R$ tăng. Nguồn: ghi chú Định nghĩa 09.7, Bổ đề 09.8, Ví dụ 09.4.
- **Quyết định:** thêm; ví dụ của ghi chú làm dòng thay số dạng bảng (NT31); vòng 2: lý do của $2^{-\ell}$ ($2^{L-\ell}$ chuỗi trong $2^L$) trong công thức hiển thị; cột $\ell=0$ và tên phần tử trong ô cho dãy 4, 2, 1; vế kết luận $R\approx\log_2d$.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-05` — Thuật toán: Flajolet–Martin

- **Mạch / bước:** mạch 2; bước 5 (dòng ý tưởng) và bước 6, listing.
- **Mục đích:** viết thuật toán theo khuôn khởi tạo, cập nhật, trả lời của Bài 08.
- **Việc của sinh viên:** chỉ dòng giữ trạng thái và dòng duy nhất đổi trạng thái.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 09.9.
- **Mặt trang:**
  - "Trạng thái là một số: độ dài đuôi lớn nhất $R$."
  - "**Đầu vào:** dòng; $h:\mathcal U\to\{0,1\}^L$ chọn trước. **Đầu ra:** $2^{R}$, hay 0 với dòng rỗng."

```
FLAJOLET-MARTIN(x₁, x₂, …; h)          │ ĐỘ-DÀI-ĐUÔI(s):
  R ← KHỞI-TẠO-FM()      ▷ khởi tạo    │   nếu s = 0ᴸ: trả L
  khi xᵣ đến:                          │   trả số bit 0 liên tiếp
    R ← CẬP-NHẬT-FM(R, xᵣ)             │       ở cuối s
  khi có truy vấn:                     │
    trả ƯỚC-LƯỢNG-FM(R)                │ ƯỚC-LƯỢNG-FM(R):
                                       │   nếu R = −1: trả 0
KHỞI-TẠO-FM(): trả −1                  │   trả 2ᴿ
CẬP-NHẬT-FM(R, x):                     │
  s ← h(x)               ▷ băm         │
  ℓ ← ĐỘ-DÀI-ĐUÔI(s)     ▷ đo đuôi     │
  trả max(R, ℓ)  ▷ giữ đuôi dài nhất   │
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột (`div.ex-grid2`), 12 và 7 dòng (mỗi cột một dòng trống), thủ tục dài nhất 6 dòng. $R=-1$ nghĩa là chưa đọc phần tử nào. Mỗi phần tử qua đúng một lần CẬP-NHẬT-FM; ĐỘ-DÀI-ĐUÔI đọc không quá $L$ bit, nên thuật toán dừng ở mỗi phần tử. Mã: `do_dai_duoi`, lớp `FlajoletMartin` với `khoi_tao`, `cap_nhat`, `uoc_luong` trong `flajolet_martin.py`. Nguồn: ghi chú Thuật toán 09.9.
- **Quyết định:** thêm; khung `│` chỉ để ghi hai cột trong tệp này, deck dùng hai `<pre>` trong `div.ex-grid2`.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-06` — Ví dụ: chạy Flajolet–Martin với $h^{(1)}$ ▶

- **Mạch / bước:** mạch 2; chạy tay ngay sau listing (ví dụ tính tay chính của mạch, NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *băm*, *đo đuôi*, *giữ đuôi dài nhất* năm lần; thấy phần tử lặp không đổi $R$.
- **Việc của sinh viên:** trả lời câu hỏi ở hàng $r=4$ (phần tử lặp) trước khi bấm.
- **Loại NT30:** quá trình: bảng vết hiện dần theo hàng.
- **Nguồn:** ghi chú Ví dụ 09.5.
- **Mặt trang:**
  - bảng `r | xᵣ | băm | đuôi ℓ | R | $2^R$ | $d$ thật`: 0 | — | — | — | $-1$ | 0 | 0; 1 | $\mathrm a$ | $10110$ | 1 | 1 | 2 | 1; 2 | $\mathrm b$ | $01011$ | 0 | 1 | 2 | 2; 3 | $\mathrm c$ | $11100$ | 2 | 2 | 4 | 3; 4 | $\mathrm b$ | $01011$ | 0 | 2 | 4 | 3; 5 | $\mathrm d$ | $00111$ | 0 | 2 | 4 | 4; 6–15 | lặp | như trên | $\le2$ | 2 | 4 | 4
  - trình bày: các bit 0 cuối trong cột *băm* nền nhạt, cùng kiểu H5; ô $R$ viền đậm ở mỗi hàng $R$ đổi ($r=1$: từ $-1$ lên 1; $r=3$)
  - "**Câu hỏi:** $r=4$, $\mathrm b$ lặp. $R$: 0, 2 hay 3?" (một hộp, đứng sẵn)
  - "**Lời giải:** cùng băm, cùng đuôi: $R$ giữ 2."
- **Fragment** (10 lượt): lượt 1 hiện hàng 0 (*khởi tạo*); lượt 2–4 hiện hàng $r=1$ theo ba bước: cột *băm*, cột đuôi (*đo đuôi*), cột $R$, $2^R$ (*giữ đuôi dài nhất*); lượt 5–6 hiện hàng $r=2,3$; lượt 7 hiện hàng $r=4$; lượt 8 hiện dòng "Lời giải:"; lượt 9 hiện hàng $r=5$; lượt 10 hiện hàng 6–15. Bảng tiêu đề và hộp "Câu hỏi:" đứng sẵn.
- **Ghi chú diễn giả:** phương án sai: 0, thay $R$ bằng đuôi mới thay cho max; 3, nhầm $R$ với số phần tử đã đọc. Ở $r=5$, $\mathrm d$ có đuôi 0: $\max(2,0)=2$, ước lượng $2^2=4=d$. Cột $2^R$ bám theo $d$ thật, chỉ nhảy theo lũy thừa của 2 và không giảm. Ba hàm băm khác trên cùng dòng cho 2, 8, 16 (Ví dụ 09.7). Từ $r=3$, $R$ không đổi: mười phần tử từ $r=6$ đều đã gặp, cùng giá trị băm. Bất biến: $R$ là đuôi dài nhất trên tập phần tử đã gặp (trang tính đúng). Nguồn: ghi chú Ví dụ 09.5.
- **Quyết định:** sửa ở vòng 1: câu hỏi chuyển sang phần tử lặp (ý chính của Flajolet–Martin), hàng $r=1$ tách ba bước, thêm cột $2^R$ và $d$ thật, câu nối sang mạch 3 ở ghi chú diễn giả và keys của `s03-00`; 7 hàng (≤ 8, NT-DSFA-7).
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-07` — Cài đặt và chi phí: điểm cần lưu ý

- **Mạch / bước:** mạch 2; bước 7 (cài đặt) và chi phí của bước 8.
- **Mục đích:** nêu hai điểm cài đặt và chi phí mỗi phần tử, bộ nhớ.
- **Việc của sinh viên:** tính số bit của $R$ khi $L=32$.
- **Loại NT30:** không thuộc năm loại (danh sách điểm).
- **Nguồn:** ghi chú Thuật toán 09.9 (bảng chi phí), đoạn trước mã, `flajolet_martin.py`.
- **Mặt trang:**
  - "Hạt giống cố định: phần tử lặp cùng băm."
  - "*Đo đuôi:* tốt nhất 1 bit, xấu nhất $0^L$: $L$ bit."
  - "$R\in\{-1,\ldots,L\}$: $\lceil\log_2(L+2)\rceil$ bit, 7 bit khi $L=64$."
- **Ghi chú diễn giả:** đuôi đếm bằng phép chia cho 2 tới khi gặp số lẻ. Bảng chi phí sau $r$ phần tử: *băm* $r$ phép băm; *đo đuôi* tối đa $rL$ phép đọc bit; *giữ đuôi dài nhất* $r$ phép so. Truy vấn $O(1)$. $R$ nhận $L+2$ giá trị $\{-1,0,\ldots,L\}$; với $L=32$: 6 bit. Giữ hạt giống để mọi lần xuất hiện của một phần tử cho cùng giá trị băm (giả thiết của tính đúng). Mã kiểm bằng bộ đếm phép băm trong `bo_dem.py`. Nguồn: ghi chú Thuật toán 09.9; gói `code/`.
- **Quyết định:** thêm; gộp cài đặt và chi phí như Bài 08 `s04-07`, nên chi phí đứng trước tính đúng (mục 12); vòng 2: thêm tốt nhất (bit cuối là 1); dòng $R=-1$ bỏ vì listing đã có (KHỞI-TẠO-FM trả $-1$; nhãn "▷ chưa đọc gì" bị bác ở vòng 1, GC29); trung bình của *đo đuôi* không nêu vì ghi chú không có số.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-08` — Tính đúng: bất biến và phép gộp của $R$

- **Mạch / bước:** mạch 2; bước 8, bất biến (Mệnh đề 09.10).
- **Mục đích:** chứng minh $R$ chỉ phụ thuộc tập phần tử đã gặp; suy ra phép gộp bằng max.
- **Việc của sinh viên:** kiểm bất biến trên hàng $r=4$ của bảng vết.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Mệnh đề 09.10 và chứng minh; đoạn sau chứng minh.
- **Mặt trang:**
  - "**Bất biến:** với $\mathcal S_r$ là các phần tử đã gặp,"
  - công thức hiển thị $R=\max_{u\in\mathcal S_r}\rho(h(u))$
  - "*khởi tạo*: $\mathcal S_0=\varnothing$, $R=-1$."
  - "*giữ đuôi dài nhất*: thêm $x_r$ vào $\mathcal S$, lấy max với đuôi mới."
  - công thức hiển thị (dòng thay số, hàng $r=4$ của bảng vết) $\mathcal S_4=\{\mathrm a,\mathrm b,\mathrm c\}:\quad\max(1,0,2)=2=R$
  - "Gộp hai dòng cùng $h$: $\max(R',R'')$."
  - "$h$ cho chuỗi mới mỗi lần gọi: $R$ theo độ dài dòng, không theo $d$."
- **Ghi chú diễn giả:** quy nạp theo $r$; max trên tập rỗng quy ước là $-1$; bước cập nhật: $\max(R,\rho(h(x_r)))=\max_{u\in\mathcal S_{r-1}\cup\{x_r\}}\rho(h(u))$. Vế phải là hàm của tập $\mathcal S_r$ vì $h$ tất định: không phụ thuộc thứ tự hay số lần lặp. Phép gộp: tập của dòng ghép là $\mathcal S'\cup\mathcal S''$. Phản ví dụ khi bỏ tính tất định: băm mới ở mỗi lần gọi làm $R$ đo độ dài dòng; một phần tử xuất hiện $10^6$ lần có $10^6$ cơ hội cho đuôi dài nếu mỗi lần gọi trả chuỗi mới. Phép gộp ứng với `PFMERGE` của Redis và `HLL_COUNT.MERGE_PARTIAL` của BigQuery: cấu trúc từng ngày gộp thành cấu trúc cả tháng (Nhận xét 09.12). Nguồn: ghi chú Mệnh đề 09.10, Nhận xét 09.12.
- **Quyết định:** thêm; vòng 2: dòng cuối thành phản ví dụ khi bỏ tính tất định (bảng mục 4 hứa), "không phụ thuộc thứ tự" ở ghi chú diễn giả.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-09` — Ngưỡng hai phía của $2^R$

- **Mạch / bước:** mạch 2; bước 8, cận sai số (Định lý 09.11).
- **Mục đích:** phát biểu phân phối của $R$ và hai cận với đủ giả thiết.
- **Việc của sinh viên:** nêu vì sao chọn $\ell=8$ khi $\lambda=4$, $d=1\,000$.
- **Loại NT30:** không thuộc năm loại (định lý có công thức).
- **Nguồn:** ghi chú Định lý 09.11, đoạn sau chứng minh.
- **Mặt trang:**
  - "**Định lý.** $d\le2^L$, băm lý tưởng, lệch $\lambda\ge2$ lần:"
  - công thức hiển thị $\Pr[R<\ell]=\bigl(\underbrace{1-2^{-\ell}}_{(1)}\bigr)^{\underbrace{d}_{(2)}}$
  - "(1) một phần tử đuôi ngắn · (2) độc lập, mũ $d$." (`.formula-legend`)
  - công thức hiển thị (`aligned`, hai dòng) $\text{(a)}\ \Pr\bigl[2^{R}\ge\lambda d\bigr]\le\dfrac1\lambda,\quad\text{(b)}\ \Pr\bigl[2^{R}\le d/\lambda\bigr]\le e^{-\lambda/2};\qquad\text{(c)}\ \Pr\bigl[d/\lambda<2^R<\lambda d\bigr]\ge1-\dfrac1\lambda-e^{-\lambda/2}$
  - công thức hiển thị (dòng thay số) $\lambda=4,\ d=1\,000:\quad2^R\le250\iff R<8;\qquad\Pr[R<8]=(1-2^{-8})^{1\,000}\approx0{,}020$
  - "**Trực quan.** Phía thấp giảm mũ, phía cao như $1/\lambda$."
- **Ghi chú diễn giả:** "$1\le d\le2^L$" nói số phần tử phân biệt từ 1 tới số giá trị băm có thể. Phần (c): $2^R$ nằm trong $(d/\lambda,\lambda d)$ với xác suất ít nhất $1-1/\lambda-e^{-\lambda/2}$. Phần (a) chỉ dùng tính đều của từng giá trị băm; phần (b) dùng thêm độc lập. Với $d=1\,000$, $\ell=8$: $\Pr[R<8]\approx0{,}020$, tức $2^R\le128$ hiếm. Nguồn: ghi chú Định lý 09.11.
- **Quyết định:** thêm; vòng 2: (c) vào khối hiển thị `aligned` (công thức hiển thị không tính số đếm); dòng thay số nối $\lambda$ với ngưỡng $\ell=8$.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-10` — Ý tưởng chứng minh: ngưỡng hai phía

- **Mạch / bước:** mạch 2; bước 8, chứng minh (NT6).
- **Mục đích:** ba bước: phân phối, cận hợp cho (a), độc lập và $1-z\le e^{-z}$ cho (b).
- **Việc của sinh viên:** chỉ ra bước dùng độc lập.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú chứng minh Định lý 09.11.
- **Mặt trang:**
  - "**Trực quan.** Cao quá cần *một* đuôi dài: cộng xác suất. Thấp quá cần *mọi* đuôi ngắn: nhân xác suất."
  - "(a) Cận hợp (union bound); $\ell_1=\lceil\log_2(\lambda d)\rceil$, ngưỡng của $R$ cho $2^R\ge\lambda d$:"
  - công thức hiển thị $\Pr[R\ge\ell_1]\le d\,2^{-\ell_1}\le\dfrac{d}{\lambda d}=\dfrac1\lambda$
  - "(b) Độc lập; $\ell_2=\lfloor\log_2(d/\lambda)\rfloor+1$, ngưỡng cho $2^R\le d/\lambda$; dùng $1-z\le e^{-z}$:"
  - công thức hiển thị (`aligned`, hai dòng) $2^{\ell_2}\le2d/\lambda\ \Rightarrow\ d\,2^{-\ell_2}\ge\lambda/2;\qquad\Pr[R<\ell_2]=(1-2^{-\ell_2})^d\le e^{-d\,2^{-\ell_2}}\le e^{-\lambda/2}$
  - "(c) Phần bù của hợp hai biến cố, cận hợp."
- **Ghi chú diễn giả:** (a): $R$ nguyên nên $2^R\ge\lambda d$ khi và chỉ khi $R\ge\ell_1$; nếu $\ell_1>L$ biến cố không xảy ra; bất đẳng thức thứ hai dùng $2^{\ell_1}\ge\lambda d$. (b): nếu $d/\lambda<1$ xác suất bằng 0; ngược lại $\ell_2\le\log_2d\le L$ vì $\lambda\ge2$, và $2^{\ell_2}\le2d/\lambda$ cho $d\,2^{-\ell_2}\ge\lambda/2$. Câu hỏi tự kiểm tra của ghi chú: khi các giá trị băm đều nhưng không độc lập, (a) còn đúng, (b) có thể sai: mọi phần tử cùng một giá trị băm thì $R$ như khi $d=1$; với $d=1\,024$, $\lambda=4$, $\Pr[2^R\le256]\approx0{,}998$. Nguồn: ghi chú chứng minh Định lý 09.11, câu hỏi tự kiểm tra 2 của §2.
- **Quyết định:** thêm; hai quan hệ trở lên đưa ra dòng hiển thị (INLINEREL).
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-11` — Ví dụ: cận và giá trị đúng khi $d=1\,000$, $\lambda=4$

- **Mạch / bước:** mạch 2; bước 8, số cho định lý (Ví dụ 09.6).
- **Mục đích:** so cận với giá trị đúng tính từ công thức phân phối; giới hạn mở mạch 3.
- **Việc của sinh viên:** đọc tổng ba vùng trên hình và so với cận.
- **Loại NT30:** quan hệ không gian (biểu đồ cột): hình H6.
- **Nguồn:** ghi chú Ví dụ 09.6, hình `fm-nguong-hai-phia.svg`, câu cuối §2.
- **Mặt trang:**
  - "Cận: cao $\le0{,}25$, thấp $\le0{,}135$, nằm giữa $\ge0{,}615$."
  - "Đúng: cao $0{,}217$, thấp $0{,}020$, nằm giữa $0{,}763$."
  - "Giá trị đúng $0{,}763$; định lý chỉ bảo đảm $0{,}615$." (khẳng định của hình)
- **Hình:** `fm-nguong-slide.svg` (H6); nhãn "d = 1 000", "thấp: 0,020", "giữa: 0,763", "cao: 0,217", "d/4", "4d" (6 nhãn); hai vạch đứng nét đứt mảnh tại 250 (giữa cột ≤ 128 và cột 256) và 4 000 (giữa cột 2 048 và cột 4 096), nên ranh giới ba vùng trùng $d/\lambda$, $\lambda d$ của định lý; trục hoành ghi giá trị $2^R$.
- **Ghi chú diễn giả:** "cao" là $2^R\ge4\,000$, tức $R\ge12$; "thấp" là $2^R\le250$, tức $R<8$. $\Pr[R\ge12]=1-(1-2^{-12})^{1\,000}\approx0{,}217$; $\Pr[R<8]=(1-2^{-8})^{1\,000}\approx0{,}020$. Các cột của hình là phân phối của $2^R$: $\Pr[R=\ell]=\Pr[R<\ell+1]-\Pr[R<\ell]$, cộng lại bằng 1; đỉnh ở 512 và 1 024, quanh $d=1\,000$; mọi ước lượng là lũy thừa của 2, nên một hàm băm cho ước lượng thô. Giới hạn mở mạch 3: xác suất $0{,}615$ chưa đủ và ước lượng chỉ là lũy thừa của 2. Nguồn: ghi chú Ví dụ 09.6, câu cuối §2.
- **Quyết định:** sửa ở vòng 1: H6 vẽ phân phối của $2^R$ trên trục giá trị $2^R$, ba vùng mang giá trị đúng (thay nhãn "thấp" đặt trên cột $0{,}98$ của bản cũ); so cận với giá trị đúng, không so hai cận (bài học Bài 12–13).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

#### `lec09-s02-12` — Bài tập: phần tử lặp

- **Mạch / bước:** mạch 2; bước 10, bài tập cuối mạch (Bài tập 09.2).
- **Mục đích:** dùng bất biến để giải thích vì sao lặp không làm $R$ tăng.
- **Việc của sinh viên:** viết $\mathcal S_r$ trước và sau $10^6$ lần $u$ đến, rồi dùng bất biến.
- **Loại NT30:** không thuộc năm loại.
- **Nguồn:** ghi chú Bài tập 09.2; Ví dụ 09.7 (dòng nối).
- **Mặt trang:**
  - "**Câu hỏi:** $u$ lặp $10^6$ lần. Vì sao $R$ chỉ tính $u$ một lần?" (một hộp)
  - "**Lời giải:** $h$ tất định: mọi lần xuất hiện cho cùng $\rho(h(u))$, max không đổi."
  - "Năm hàm băm khác cho 4, 2, 8, 16, 4." (câu nối sang mạch 3: cùng các số của hình gộp sáu ước lượng)
- **Ghi chú diễn giả:** $R$ là max trên tập phần tử đã gặp, trong đó $u$ có mặt một lần. Gợi ý của ghi chú: dùng bất biến (Mệnh đề 09.10(a)). Liên hệ: Flajolet–Martin đếm phần tử khác nhau, không đếm độ dài dòng. Bài tập 09.3 (gộp chín ước lượng) giao về nhà sau mạch 3. Nguồn: ghi chú Bài tập 09.2.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-03`. **Mục tiêu:** 2.

### Mạch 3 — Gộp ước lượng, biến AMS và phác thảo Count-Min (`#/3`, 18 trang, 34 phút)

Bước 9 của NT-DSFA-14 cho bài toán 1: cải tiến GỘP-ƯỚC-LƯỢNG (giới hạn có số, ý tưởng, listing, chạy tay, mẹo trung vị và ý tưởng chứng minh) và hai thuật toán phụ cho hai đại lượng còn lại của Định nghĩa 09.2: biến AMS cho $F_2$ (ý tưởng, listing, chạy tay, tính đúng, mở rộng và chi phí) và phác thảo Count-Min cho $f_u$ (ý tưởng, định nghĩa, listing, chạy tay, định lý, ý tưởng chứng minh); Bài tập 09.4 (ghi chú §3). Ví dụ tính tay chính của mạch: bảng $2\times3$ của Count-Min (`s03-14`), có câu hỏi của mạch.

#### `lec09-s03-00` — Gộp ước lượng, biến AMS và phác thảo Count-Min

- **Vị trí:** điểm vào mạch 3, `section.strand-title`, `id="mach-3"`.
- **Mặt trang:**
  - số "3."; tên mạch
  - lead: "Một hàm băm cho 2, 8 hay 16 khi $d=4$; gộp nhiều hàm thu hẹp sai số, rồi đo mức lặp và tần suất." (24 âm tiết)
  - keys: "trung bình nhóm · mẹo trung vị · biến AMS · phác thảo Count-Min"
- **Ghi chú diễn giả:** kế thừa: một hàm băm cho $2^R$ là lũy thừa của 2, trong $(d/4,4d)$ với xác suất ít nhất $0{,}615$; $F_0$ không thấy mức lặp và không cho tần suất từng phần tử. Nhiệm vụ: gộp $q$ hàm băm; ước lượng $F_2$ bằng biến AMS; ước lượng $f_u$ bằng Count-Min. Đầu ra: đủ ba đại lượng của bài toán đếm trên toàn dòng, mỗi đại lượng một bảo đảm. Nguồn: ghi chú §3.
- **Số đếm:** không tính. **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 2, 3, 4.

#### `lec09-s03-01` — Trung bình bị kéo, trung vị bị kẹt

- **Mạch / bước:** mạch 3; bước 9, giới hạn có số mở cải tiến (đoạn mở §3, Mệnh đề 09.13, đoạn trung vị).
- **Mục đích:** cho thấy cả trung bình lẫn trung vị thuần của các $Y_j$ đều không đủ.
- **Việc của sinh viên:** đọc trên hình vì sao $d=400$ không thể đạt.
- **Loại NT30:** quan hệ không gian (trục số): hình H7.
- **Nguồn:** ghi chú đoạn mở §3, Mệnh đề 09.13 và chứng minh, hai đoạn sau.
- **Mặt trang:**
  - "**Mệnh đề.** Mô hình băm lý tưởng, $d=1$:"
  - công thức hiển thị $\mathbb E[2^{\tA R}]=\displaystyle\sum_{\ell=0}^{L-1}\underbrace{2^\ell}_{(1)}\cdot\underbrace{2^{-(\ell+1)}}_{(2)}+2^L\cdot2^{-L}=\frac L2+1$
  - "(1) ước lượng · (2) xác suất đuôi đúng $\ell$." (`.formula-legend`)
  - công thức hiển thị (dòng thay số) $L=64:\quad\mathbb E[2^R]=33,\quad d=1$
  - "Trung vị cũng là lũy thừa của 2: sai $\ge28\%$ khi $d=400$." (khẳng định của hình)
- **Hình:** `trung-vi-ket-slide.svg` (H7); nhãn "256", "512", "d = 400", "144", "112", "sai ≥ 28%".
- **Ghi chú diễn giả:** ba hàm băm khác $h^{(1)}$ trên dòng mười lăm phần tử cho 2, 8, 16 khi $d=4$. Với $d=1$, $R=\ell$ với xác suất $2^{-(\ell+1)}$ khi $\ell<L$, nên mỗi độ dài đuôi góp $1/2$ vào kỳ vọng; giá trị lớn hiếm gặp kéo trung bình của nhiều $Y_j$ về 33, không về $d$. Trung vị của một số lẻ giá trị là một trong các giá trị, nên là lũy thừa của 2; $\min(144,112)/400=28\%$ dù dùng bao nhiêu hàm. Ý tưởng: trung bình trong nhóm nhỏ thoát khỏi lũy thừa của 2; trung vị của các nhóm bỏ qua nhóm bị giá trị lớn làm hỏng. Nguồn: ghi chú Mệnh đề 09.13 và hai đoạn sau.
- **Quyết định:** thêm; công thức hiển thị là chứng minh một dòng của mệnh đề phụ.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 2.

#### `lec09-s03-02` — Thuật toán: gộp ước lượng

- **Mạch / bước:** mạch 3; bước 9 lặp 5–6: ý tưởng một dòng, listing.
- **Mục đích:** viết phép gộp hai tầng.
- **Việc của sinh viên:** nêu kết quả khi $g=1$ và khi $g=q$.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 09.14.
- **Mặt trang:**
  - "Trung vị: hiếm lệch quá $\lambda$ lần; trung bình nhóm: thoát lũy thừa của 2."
  - "**Đầu vào:** $Y_1,\ldots,Y_q$ độc lập, $g$ lẻ chia hết $q$. **Đầu ra:** $\widehat d$."

```
GỘP-ƯỚC-LƯỢNG(Y[1..q]; g)
  Ȳ[1..g] ← TRUNG-BÌNH-NHÓM(Y; g)      ▷ trung bình nhóm
  trả TRUNG-VỊ(Ȳ)                      ▷ trung vị

TRUNG-BÌNH-NHÓM(Y[1..q]; g):
  c ← q/g
  với γ = 1, …, g:
    Ȳ[γ] ← (Y[(γ−1)c+1] + … + Y[γc])/c
  trả Ȳ[1..g]

TRUNG-VỊ(Z[1..g]):
  sắp Z tăng dần
  trả Z[(g+1)/2]
▷ chi phí: q lần CẬP-NHẬT-FM mỗi phần tử; 7q bit
```

- **Ghi chú diễn giả:** mật độ trang listing: một cột 14 dòng (dòng cuối là chú thích chi phí), thủ tục dài nhất 5 dòng. Trường hợp biên: $g=1$ cho trung bình thuần, $g=q$ cho trung vị thuần. Chi phí mỗi truy vấn: $q$ phép cộng và sắp $g$ số, $O(g\log g)$; trên dòng, mỗi phần tử qua $q$ lần CẬP-NHẬT-FM. Cài đặt: nhóm liên tiếp, kiểm $g$ lẻ và $g$ chia hết $q$ (`gop_uoc_luong`, `trung_binh_nhom`, `trung_vi` trong `flajolet_martin.py`). Nguồn: ghi chú Thuật toán 09.14.
- **Quyết định:** thêm; vòng 2: dòng ý tưởng chia việc của hai tầng (trung vị lo độ tin cậy, trung bình nhóm lo độ mịn), để Hệ quả ở `s03-04` (trung vị thuần) không có vẻ trái với `s03-01`; chi phí của vòng rút gọn thành dòng chú thích `▷` cuối listing (chữ trong `<pre>` không tính NT17; trang giữ ≤ 30 cho trung vị phần giảng).
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 2.

#### `lec09-s03-03` — Ví dụ: gộp sáu ước lượng ▶

- **Mạch / bước:** mạch 3; chạy tay ngay sau listing (Ví dụ 09.7).
- **Mục đích:** chạy *trung bình nhóm*, *trung vị* trên sáu ước lượng; thấy giá trị 16 bị bỏ qua.
- **Việc của sinh viên:** tính ba trung bình nhóm trước khi bấm.
- **Loại NT30:** quá trình: chồng lớp H8.
- **Nguồn:** ghi chú Ví dụ 09.7, hình `note-gop-nhom-trung-vi.svg`.
- **Mặt trang:**
  - "Sáu hàm băm, $d=4$, $g=3$."
  - "16 chỉ làm hỏng một nhóm, trung vị bỏ nhóm đó; 5 không là lũy thừa của 2." (khẳng định của hình, fragment cuối)
  - "Trung bình thuần $38/6\approx6{,}33$; gộp cho 5."
- **Hình:** `gop-nhom-run-0..2.svg` (H8), `figure.handrun-stack`; nhãn "một hàm: 2 … 16", "trung vị", "bị bỏ", "không là 2^k", "thật: 4".
- **Fragment:** lớp 1 (*trung bình nhóm*: 4, 5, 10); lớp 2 (*trung vị*: 5 viền đậm, 10 gạch chéo); dòng khẳng định và dòng "Trung bình thuần …".
- **Ghi chú diễn giả:** sáu ước lượng $Y=4,4,2,8,16,4$ của $h^{(1)},\ldots,h^{(6)}$ (bảng giá trị băm của Ví dụ 09.7 ở ghi chú). Ba nhóm $(4,4)$, $(2,8)$, $(16,4)$. Giá trị 16 đến từ đuôi dài 4 của $\mathrm c$ dưới $h^{(5)}$, biến cố có xác suất $1/16$ cho một phần tử. Kết quả 5 không phải lũy thừa của 2. Tình huống 09.1 của ghi chú dùng cùng phép max và phép gộp để ước lượng số đỉnh lân cận trong mạng xã hội: một hàm băm cho $2,2,4,8$ so với $1,3,5,7$ đỉnh. Nguồn: ghi chú Ví dụ 09.7, Tình huống 09.1.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 2.

#### `lec09-s03-04` — Mẹo trung vị (median trick)

- **Mạch / bước:** mạch 3; bước 9 lặp 8, kết quả của cải tiến (Bổ đề 09.15, Hệ quả 09.16).
- **Mục đích:** chặn xác suất trung vị lệch, giảm theo hàm mũ của số hàm băm.
- **Việc của sinh viên:** tính $\eta$ khi $\lambda=6$ và kiểm $\eta<1/4$ (lời giải: $1/6+e^{-3}\approx0{,}216$); trường hợp $q=11$ để cho Bài tập 09.3 (về nhà).
- **Loại NT30:** không thuộc năm loại (định lý có công thức).
- **Nguồn:** ghi chú Bổ đề 09.15, Hệ quả 09.16, đoạn sau.
- **Mặt trang:**
  - "**Bổ đề.** $W_1,\ldots,W_g$ độc lập, $g$ lẻ, trung vị $M$; mỗi $W_\gamma$ ra ngoài khoảng $G$ xác suất $\le\eta$:"
  - công thức hiển thị $\Pr[M\notin G]\le(4\eta)^{g/2}$
  - "**Hệ quả.** Trung vị $M$ của $q$ ước lượng Flajolet–Martin, $\lambda\ge6$:"
  - công thức hiển thị $G=(d/\lambda,\lambda d),\qquad\eta=\underbrace{1/\lambda}_{(1)}+\underbrace{e^{-\lambda/2}}_{(2)}<\dfrac14$
  - công thức hiển thị (dòng thay số) $\Pr[M\notin G]\le(4\eta)^{q/2};\qquad\lambda=8:\ 4\eta\approx0{,}573;\quad q=21:\ 0{,}573^{10{,}5}\approx0{,}0029$
  - "(1) cao quá $\lambda$ lần · (2) thấp quá $\lambda$ lần." (`.formula-legend`)
- **Ghi chú diễn giả:** hệ quả áp cho các $Y_j$ của Flajolet–Martin với $g=q$: các $Y_j$ độc lập vì các hàm băm độc lập; mỗi $Y_j$ nằm ngoài $G=(d/\lambda,\lambda d)$ với xác suất không quá $\eta$ theo Định lý 09.11 và cận hợp; $\eta(6)\approx0{,}216<1/4$. Với $\lambda=8$: $\eta\approx0{,}1433$, $4\eta\approx0{,}573$; 21 hàm băm, $L=64$, chiếm $21\cdot7=147$ bit. Cận có nội dung khi $\eta<1/4$. Với nhóm nhiều hơn một ước lượng, bổ đề cho cùng cận khi mỗi trung bình nhóm ra ngoài $G$ với xác suất không quá $\eta<1/4$. Nguồn: ghi chú Bổ đề 09.15, Hệ quả 09.16.
- **Quyết định:** thêm; hai quan hệ của $\eta$ đưa ra dòng hiển thị (INLINEREL); vòng 2: Hệ quả nói rõ trung vị của $q$ ước lượng ($g=q$), cùng cận cho trung bình nhóm ở ghi chú diễn giả; hai hạng tử của $\eta$ có nhãn (hai phía của Định lý 09.11); "mẹo trung vị (median trick)" lên tiêu đề; dòng "Trực quan." (quá nửa hỏng) để ở `s03-05`, nơi nó là bước đầu của chứng minh.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 2.

#### `lec09-s03-05` — Ý tưởng chứng minh: mẹo trung vị

- **Mạch / bước:** mạch 3; chứng minh kết quả của cải tiến (NT6).
- **Mục đích:** hai bước: trung vị ra ngoài kéo theo nửa số giá trị ra ngoài; cận hợp và độc lập.
- **Việc của sinh viên:** chỉ bước dùng "$G$ là một khoảng".
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú chứng minh Bổ đề 09.15, đoạn sau.
- **Mặt trang:**
  - "$M$ bên trái khoảng $G$ kéo theo $g_0=(g+1)/2$ giá trị cũng bên trái."
  - "Cận hợp trên các tập $g_0$ chỉ số; độc lập nhân xác suất:"
  - công thức hiển thị $\Pr[M\notin G]\le\underbrace{\dbinom{g}{g_0}}_{(1)}\underbrace{\eta^{g_0}}_{(2)}\le2^g\eta^{g/2}=(4\eta)^{g/2}$
  - "(1) cách chọn $g_0$ chỉ số · (2) cùng ra ngoài." (`.formula-legend`)
  - "Bỏ độc lập: mọi $W_\gamma$ bằng nhau, cận không giảm theo $g$."
- **Ghi chú diễn giả:** các giá trị không lớn hơn $M$ nằm bên trái $G$ vì $G$ là một khoảng; trường hợp bên phải đối xứng. Rút gọn: $\binom g{g_0}\le2^g$, và $\eta\le1$, $g_0\ge g/2$ cho $\eta^{g_0}\le\eta^{g/2}$. Phản ví dụ khi bỏ độc lập: mọi $W_\gamma$ bằng nhau thì $\Pr[M\notin G]=\Pr[W_1\notin G]$. Phản ví dụ khi bỏ "$G$ là khoảng": $G$ là hợp hai khoảng rời, một giá trị nằm giữa có thể là trung vị trong khi các giá trị khác thuộc $G$ (câu hỏi tự kiểm tra 1 của §3). Nguồn: ghi chú chứng minh Bổ đề 09.15.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 2.

#### `lec09-s03-06` — Biến AMS: đếm từ một vị trí ngẫu nhiên

- **Mạch / bước:** mạch 3; giới hạn có số mở thuật toán phụ thứ nhất, ý tưởng (đoạn mở §3.2, Định nghĩa 09.17).
- **Mục đích:** nêu vì sao cần $F_2$ riêng và đại lượng mà biến AMS giữ.
- **Việc của sinh viên:** đếm $v_6$ trên hình; giải thích vì sao vị trí 1 không được đếm.
- **Loại NT30:** cấu trúc (dữ liệu): hình H9.
- **Nguồn:** ghi chú đoạn mở §3.2, Định nghĩa 09.17, đoạn sau.
- **Mặt trang:**
  - "**Nhắc lại:** hai dòng cùng $F_0=11$, khác $F_2$: 910 và $8\,110$."
  - "Biến AMS (AMS variable): vị trí $I$ đều; bộ đếm $\tB v_I$ đếm $x_I$ từ $I$ về sau." (khẳng định của hình)
- **Hình:** `ams-hau-to-slide.svg` (H9); nhãn "vị trí I = 6", "không đếm", "v = 4", "f_a = 5".
- **Ghi chú diễn giả:** Flajolet–Martin cho hai dòng một trăm phần tử cùng ước lượng; lời giải chính xác cho $F_2$ giữ $d$ bộ đếm. Ý tưởng của Alon–Matias–Szegedy: phần tử xuất hiện nhiều vừa chiếm nhiều vị trí nên dễ được chọn, vừa có bộ đếm lớn. Số $v_i$ đếm cả vị trí $i$: lần xuất hiện cuối có $v_i=1$, lần đầu có $v_i=f_{x_i}$. Trên hình: vị trí 6 mang $\mathrm a$, các lần về sau ở 9, 13, 14, nên $v_6=4$ dù $f_{\mathrm a}=5$. Nguồn: ghi chú §3.2, Định nghĩa 09.17.
- **Quyết định:** thêm; công thức $X$ đặt ở trang listing kế tiếp để trang có hình ≤ 30.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 3.

#### `lec09-s03-07` — Thuật toán: AMS khi biết độ dài dòng

- **Mạch / bước:** mạch 3; ước lượng của biến (Định nghĩa 09.17) và listing (Thuật toán 09.18).
- **Mục đích:** nêu ước lượng $X$ và viết thuật toán giữ $s$ biến.
- **Việc của sinh viên:** đổi thứ tự hai lời gọi: biến mở ở vị trí 3 kết thúc với bộ đếm bao nhiêu? (lời giải: $(\mathrm c,4)$, $X=105$ thay cho 75)
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Định nghĩa 09.17, Thuật toán 09.18, đoạn bất biến sau mã.
- **Mặt trang:**
  - công thức hiển thị $X=\underbrace{r}_{(1)}\bigl(2\underbrace{\tB{v_I}}_{(2)}-1\bigr)$
  - "(1) bù xác suất $1/r$ · (2) số lần ở hậu tố." (`.formula-legend`)
  - "**Trực quan.** Các vị trí của $u$ cho $2v-1=1,3,\ldots,2f_u-1$; cộng lại được $f_u^2$."
  - "**Đầu vào:** dòng dài $r$ biết trước, $s$ biến. **Đầu ra:** trung bình các $X$."

```
AMS-BIẾT-ĐỘ-DÀI(x₁, …, xᵣ; s)       │ TĂNG-ĐẾM(V, x):
  rút I₁, …, Iₛ độc lập,            │   với mỗi (u, v) ∈ V có u = x:
      đều trên {1, …, r}            │     v ← v + 1
  V ← danh sách rỗng                │ MỞ-BIẾN(V, i, x):
  với i = 1, …, r:                  │   với mỗi j có Iⱼ = i:
    TĂNG-ĐẾM(V, xᵢ)   ▷ tăng đếm    │     thêm (x, 1) vào V
    MỞ-BIẾN(V, i, xᵢ) ▷ mở biến     │ ƯỚC-LƯỢNG-AMS(V, r):  ▷ ước lượng
      ▷ tăng trước: không đếm đôi   │   trả r(2v − 1) cho mỗi (u, v) ∈ V
  trả ƯỚC-LƯỢNG-AMS(V, r)           │       và trung bình của chúng
                                    │ ▷ chi phí: s cặp; ≤ 2s phép so
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột 9 và 10 dòng (dòng chú thích thứ tự gọi ở cột trái, chú thích chi phí ở cột phải), thủ tục dài nhất 8 dòng. Bất biến của vòng đọc: sau $x_1..x_i$, biến mở ở vị trí $I\le i$ giữ $x_I$ và số lần $x_I$ xuất hiện trong $x_I..x_i$; *tăng đếm* chạy trước *mở biến*, nên biến mới không tự đếm hai lần. Hai vị trí rút trùng nhau cho hai biến giống nhau. Chi phí: mỗi phần tử tối đa $2s$ phép so; bộ nhớ $s$ cặp, mỗi bộ đếm $\lceil\log_2(r+1)\rceil$ bit. Mã: `ams_biet_do_dai`, `tang_dem`, `mo_bien`, `uoc_luong_ams` trong `ams.py`. Dòng thay số của $X$ ở trang chạy tay kế tiếp: $15\cdot(2\cdot3-1)=75$. Nguồn: ghi chú Định nghĩa 09.17, Thuật toán 09.18.
- **Quyết định:** thêm; công thức trung tâm của biến AMS đặt trên trang listing, dòng thay số ở trang chạy tay ngay sau (NT31); vòng 2: chú giải (1) nói vai của $r$ (bù xác suất chọn $1/r$); lý do *tăng đếm* trước *mở biến* và chi phí ($s$ cặp, tối đa $2s$ phép so mỗi phần tử) thành chú thích `▷` trong listing.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 3.

#### `lec09-s03-08` — Ví dụ: ba biến trên dòng mười lăm phần tử ▶

- **Mạch / bước:** mạch 3; chạy tay ngay sau listing (Ví dụ 09.8).
- **Mục đích:** chạy *tăng đếm*, *mở biến* với ba vị trí 3, 8, 13; tính *ước lượng*.
- **Việc của sinh viên:** đoán bộ đếm của biến 1 khi dòng kết thúc.
- **Loại NT30:** quá trình: bảng vết hiện dần theo hàng.
- **Nguồn:** ghi chú Ví dụ 09.8, hình `ams-ba-bien.svg`.
- **Mặt trang:**
  - công thức hiển thị (cả dòng, số vị trí dưới mỗi chữ, ba vị trí đã rút gạch dưới) $\underset{1}{\mathrm a}\,\underset{2}{\mathrm b}\,\underset{3}{\underline{\mathrm c}}\,\underset{4}{\mathrm b}\,\underset{5}{\mathrm d}\,\underset{6}{\mathrm a}\,\underset{7}{\mathrm c}\,\underset{8}{\underline{\mathrm d}}\,\underset{9}{\mathrm a}\,\underset{10}{\mathrm b}\,\underset{11}{\mathrm d}\,\underset{12}{\mathrm c}\,\underset{13}{\underline{\mathrm a}}\,\underset{14}{\mathrm a}\,\underset{15}{\mathrm b}$
  - bảng `i | xᵢ | bước | biến 1 | biến 2 | biến 3`: 3 | $\mathrm c$ | *mở biến* | $(\mathrm c,1)$ | — | —; 7 | $\mathrm c$ | *tăng đếm* | $(\mathrm c,2)$ | — | —; 8 | $\mathrm d$ | *mở biến* | $(\mathrm c,2)$ | $(\mathrm d,1)$ | —; 11 | $\mathrm d$ | *tăng đếm* | $(\mathrm c,2)$ | $(\mathrm d,2)$ | —; 12 | $\mathrm c$ | *tăng đếm* | $(\mathrm c,3)$ | $(\mathrm d,2)$ | —; 13 | $\mathrm a$ | *mở biến* | $(\mathrm c,3)$ | $(\mathrm d,2)$ | $(\mathrm a,1)$; 14 | $\mathrm a$ | *tăng đếm* | $(\mathrm c,3)$ | $(\mathrm d,2)$ | $(\mathrm a,2)$
  - trình bày: chỉ ghi vị trí làm đổi một biến
  - "*ước lượng*: $15\cdot(2\cdot3-1)=75$, $45$, $45$; trung bình 55, còn $F_2=59$."
- **Fragment** (7 lượt *mở biến* hay *tăng đếm*, rồi 1 lượt *ước lượng*): mỗi lượt hiện một hàng; ô vừa mở viền đậm nét liền (*mở biến*: hàng 3, 8, 13), ô vừa tăng viền đậm nét đứt (*tăng đếm*); lượt 8 hiện dòng *ước lượng*.
- **Ghi chú diễn giả:** chỉ ghi các vị trí làm đổi một biến. Biến 3 chỉ đếm $\mathrm a$ ở vị trí 13, 14, không đếm 1, 6, 9. Trung bình 55 khác 59; trung bình trên mọi cách chọn vị trí bằng đúng 59 (trang kế). Nguồn: ghi chú Ví dụ 09.8 (MMDS Ví dụ 4.7).
- **Quyết định:** thêm; 7 hàng (≤ 8).
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 3.

#### `lec09-s03-09` — Tính đúng: biến AMS không chệch

- **Mạch / bước:** mạch 3; đánh giá của thuật toán phụ (Định lý 09.19).
- **Mục đích:** chứng minh $\mathbb E[X]=F_2$ bằng hai cách nhóm tổng.
- **Việc của sinh viên:** cộng mười lăm số $2v_i-1$ của dòng thay số.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Định lý 09.19, chứng minh, đoạn sau.
- **Mặt trang:**
  - "**Định lý.** Dòng cố định, $I$ đều trên $\{1,\ldots,r\}$: $\mathbb E[X]=F_2$."
  - "Theo vị trí: $\mathbb E[X]=\sum_i\frac1r\cdot r(2v_i-1)$. Theo phần tử: các vị trí của $u$ có $\tB v=f_u,\ldots,1$."
  - công thức hiển thị $\mathbb E[X]=\displaystyle\sum_u\underbrace{\sum_{\tB v=1}^{f_u}(2\tB v-1)}_{(1)}=\sum_uf_u^2=F_2$
  - "(1) các vị trí của $u$: $1+3+\cdots+(2f_u-1)=f_u^2$." (`.formula-legend`)
  - công thức hiển thị (dòng thay số, mười lăm số $2v_i-1$ ghép theo phần tử) $\underbrace{9+7+5+3+1}_{\mathrm a:\ 25}+\underbrace{7+5+3+1}_{\mathrm b:\ 16}+\underbrace{5+3+1}_{\mathrm c:\ 9}+\underbrace{5+3+1}_{\mathrm d:\ 9}=59$
  - "Một biến lệch chuẩn khoảng 61% của $F_2$; 100 biến độc lập: khoảng 6%."
- **Ghi chú diễn giả:** nhóm theo phần tử: vị trí thứ $\iota$ của $u$ có $v=f_u-\iota+1$, nên $v$ chạy từ 1 tới $f_u$. Tổng các số lẻ đầu tiên bằng $f^2$ (quy nạp: $f^2+(2f+1)=(f+1)^2$). Độ lệch chuẩn một biến khoảng 61% của $F_2$. Câu hỏi tự kiểm tra của ghi chú: dùng tần suất của cả dòng thay cho $v_I$ cho kỳ vọng $2F_2-F_1=103$, không bằng 59. Nguồn: ghi chú Định lý 09.19, đoạn sau, câu hỏi tự kiểm tra 2 của §3.
- **Quyết định:** thêm; hai câu "Theo vị trí… Theo phần tử…" đặt trong một hộp chứng minh để không phạm `PARA2`.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 3.

#### `lec09-s03-10` — Biến AMS khi chưa biết độ dài dòng

- **Mạch / bước:** mạch 3; mở rộng và chi phí của thuật toán phụ (Nhận xét 09.21, Hệ quả 09.20).
- **Mục đích:** bỏ giả thiết biết $r$ bằng hồ chứa của Bài 08; nêu mômen bậc $p$ và chi phí.
- **Việc của sinh viên:** nêu kết quả của Bài 08 được dùng.
- **Loại NT30:** không thuộc năm loại.
- **Nguồn:** ghi chú Nhận xét 09.21, Hệ quả 09.20, Tình huống 09.2.
- **Mặt trang:**
  - "Chưa biết $r$: vị trí giữ như hồ chứa $s$ ô; trúng ô $j$ thì biến $j$ thành $(x_r,1)$."
  - "Mỗi vị trí ở lại với xác suất $s/r$: kỳ vọng vẫn là $F_2$."
  - "**Hệ quả.** Vì $2v-1=v^2-(v-1)^2$: $\mathbb E\bigl[r(v_I^{\,p}-(v_I-1)^p)\bigr]=F_p$."
- **Ghi chú diễn giả:** phần tử thứ $r\le s$ mở biến thứ $r$; với $r>s$, RÚT-VỊ-TRÍ($r$) trả $j$, và khi $j\le s$ biến $j$ được thay bằng $(x_r,1)$; *tăng đếm* chạy trước. Theo Định lý 08.17 và tuyến tính của kỳ vọng, trung bình $s$ biến có kỳ vọng $F_2$ dù các biến không độc lập. Tình huống 09.2: chọn vị trí đều trong 5 phần tử đầu rồi giữ mãi cho kỳ vọng 93 so với $F_2=59$, lệch 58%, và trung bình nhiều biến không sửa được. Hệ quả: tổng lồng nhau $v^p-(v-1)^p$ cho $f_u^p$. Nguồn: ghi chú Nhận xét 09.21, Hệ quả 09.20, Tình huống 09.2.
- **Quyết định:** thêm; theo quyết định Q2 của dàn ý, hồ chứa vị trí còn một trang.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 3.

#### `lec09-s03-11` — Phác thảo Count-Min: ô chung, lấy cực tiểu

- **Mạch / bước:** mạch 3; giới hạn có số mở thuật toán phụ thứ hai, ý tưởng (đoạn mở §3.3).
- **Mục đích:** cho nhiều phần tử dùng chung bộ đếm; mỗi ô là cận trên.
- **Việc của sinh viên:** đọc trên hình cận tốt nhất của $f_u$.
- **Loại NT30:** cấu trúc: hình H10.
- **Nguồn:** ghi chú đoạn mở §3.3 (UMass CS514 bài 10, trang chiếu 16).
- **Mặt trang:**
  - "**Nhắc lại:** $F_2$ không chỉ ra phần tử lặp; $f_u$ đúng cần $d$ bộ đếm."
  - "Phác thảo Count-Min (Count-Min Sketch): bộ đếm dùng chung."
  - "Ô = tần suất + phần chung: $f_u\le78$." (khẳng định của hình)
- **Hình:** `cm-ba-o-slide.svg` (H10); nhãn "104", "78", "90", "f_u", "nhiễu", "f_u ≤ 78", "mỗi hàng một hàm" (7 nhãn); ba cột chồng, đáy $f_u$ cao bằng nhau ở cả ba hàng.
- **Ghi chú diễn giả:** $F_2$ không chỉ ra phần tử nào lặp; dòng có $10^6$ phần tử khác nhau cần $10^6$ bộ đếm cho mọi $f_u$. Ô của $u$ bằng $f_u$ cộng tần suất của các phần tử va chạm với $u$, nên không nhỏ hơn $f_u$; nhiều hàng với hàm băm khác nhau cho nhiều cận trên, và lấy cực tiểu. Phân tích cần cận cho xác suất hai phần tử trùng ô: tính đều của từng giá trị băm không đủ, vì gán cùng một ô ngẫu nhiên cho mọi phần tử vẫn đều mà mọi cặp trùng nhau. Nguồn: ghi chú §3.3.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

#### `lec09-s03-12` — Họ băm phổ dụng và phác thảo Count-Min

- **Mạch / bước:** mạch 3; định nghĩa (Định nghĩa 09.22, 09.23; Bổ đề 09.25).
- **Mục đích:** định nghĩa bảng $t\times m$, ô và ước lượng; tách ô thành tần suất cộng nhiễu.
- **Việc của sinh viên:** nêu vì sao họ một hàm hằng không phổ dụng.
- **Loại NT30:** không thuộc năm loại (định nghĩa có công thức).
- **Nguồn:** ghi chú Định nghĩa 09.22, 09.23, Bổ đề 09.25.
- **Mặt trang:**
  - "**Định nghĩa.** Họ băm phổ dụng (universal hash family): $u\ne u'$ trùng ô với xác suất $\le1/m$."
  - "**Ký hiệu:** hàng $j$ dùng $h_j$, $m$ ô."
  - công thức hiển thị $A_j[h_j(u)]=\underbrace{f_u}_{(1)}+\underbrace{\tC{Z_j}}_{(2)},\qquad\widehat f_u=\min_{j}A_j[h_j(u)]$
  - "(1) tần suất · (2) nhiễu va chạm." (`.formula-legend`)
  - "**Trực quan.** Ô nhỏ nhất ít nhiễu nhất."
- **Ghi chú diễn giả:** phổ dụng: $\Pr_h[h(u)=h(u')]\le1/m$ với mọi $u\ne u'$, xác suất theo việc chọn $h$ đều từ họ. Họ mọi hàm $\mathcal U\to\{0..m-1\}$ là phổ dụng; với $m\ge2$, họ chỉ gồm một hàm hằng không phổ dụng. Ô $a$ của hàng $j$ là tổng tần suất của các phần tử có $h_j(u)=a$; tổng các ô của một hàng bằng $r$. Nhiễu $Z_j$ là tổng tần suất của các phần tử khác $u$ trùng ô với $u$ ở hàng $j$ (Bổ đề 09.25), nên $Z_j\ge0$ và $\widehat f_u\ge f_u$. Bảng có $t$ hàng, mỗi hàng $m$ ô. Ký hiệu $h_j$ ở đây là hàm của hàng $j$, khác $h^{(j)}$ của Flajolet–Martin. Dòng thay số ở trang chạy tay: $\mathrm a$ có $8=5+3$ ở cả hai hàng. Nguồn: ghi chú Định nghĩa 09.22, 09.23, Bổ đề 09.25.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

#### `lec09-s03-13` — Thuật toán: Count-Min

- **Mạch / bước:** mạch 3; listing (Thuật toán 09.24).
- **Mục đích:** viết khởi tạo, cập nhật, truy vấn.
- **Việc của sinh viên:** đếm số phép băm cho mỗi phần tử và mỗi truy vấn.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 09.24.
- **Mặt trang:**
  - "Mỗi hàng cộng một ô; lấy ô nhỏ nhất."
  - "**Đầu vào:** dòng; $m$, $t$, $h_1,\ldots,h_t$. **Đầu ra:** $\widehat f_u$."
  - "Chi phí: $mt$ bộ đếm, $t$ phép băm mỗi lượt." (sau `<pre>`)

```
COUNT-MIN(x₁, x₂, …; m, t, h₁, …, hₜ)
  KHỞI-TẠO-CM(m, t)              ▷ khởi tạo
  khi xᵣ đến: CẬP-NHẬT-CM(xᵣ)
  khi được hỏi về u: trả TRUY-VẤN-CM(u)

KHỞI-TẠO-CM(m, t):
  Aⱼ[a] ← 0 với mọi j ≤ t, a < m
CẬP-NHẬT-CM(x):
  với j = 1, …, t:
    Aⱼ[hⱼ(x)] ← Aⱼ[hⱼ(x)] + 1      ▷ cộng ô
TRUY-VẤN-CM(u):
  trả min{Aⱼ[hⱼ(u)] : j = 1, …, t}  ▷ lấy cực tiểu
```

- **Ghi chú diễn giả:** mật độ trang listing: một cột 12 dòng, thủ tục dài nhất 4 dòng. Giả thiết: mỗi phần tử cộng đúng 1 vào tần suất của nó. Chi phí: *khởi tạo* $mt$ phép ghi; *cộng ô* $t$ phép băm và cộng mỗi phần tử; *lấy cực tiểu* $t$ phép băm và so mỗi truy vấn; bộ nhớ $mt$ bộ đếm, mỗi bộ đếm $\lceil\log_2(r+1)\rceil$ bit. Phần tử chưa xuất hiện có thể nhận ước lượng dương do va chạm. Cài đặt: hàng đánh số từ 0 trong lớp `CountMin` của `count_min.py` (`cap_nhat`, `truy_van`). Nguồn: ghi chú Thuật toán 09.24.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

#### `lec09-s03-14` — Ví dụ: bảng $2\times3$ trên dòng mười lăm phần tử ▶

- **Mạch / bước:** mạch 3; chạy tay ngay sau listing (Ví dụ 09.9); ví dụ tính tay chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *cộng ô* năm bước, đọc bảng cuối, *lấy cực tiểu*; thấy va chạm làm thừa.
- **Việc của sinh viên:** trả lời câu hỏi trước khi bấm.
- **Loại NT30:** trạng thái cấu trúc: bảng vết hiện dần theo hàng.
- **Nguồn:** ghi chú Ví dụ 09.9.
- **Mặt trang:**
  - công thức hiển thị $h_1:\ \mathrm a,\mathrm d\mapsto0,\ \mathrm b\mapsto1,\ \mathrm c\mapsto2;\qquad h_2:\ \mathrm d\mapsto0,\ \mathrm a,\mathrm c\mapsto1,\ \mathrm b\mapsto2$
  - bảng `r | xᵣ | A₁ | A₂`: 1 | $\mathrm a$ | $[1,0,0]$ | $[0,1,0]$; 2 | $\mathrm b$ | $[1,1,0]$ | $[0,1,1]$; 3 | $\mathrm c$ | $[1,1,1]$ | $[0,2,1]$; 4 | $\mathrm b$ | $[1,2,1]$ | $[0,2,2]$; 5 | $\mathrm d$ | $[2,2,1]$ | $[1,2,2]$; 15 | — | $[\mathrm a{+}\mathrm d,\mathrm b,\mathrm c]=[8,4,3]$ | $[\mathrm d,\mathrm a{+}\mathrm c,\mathrm b]=[3,8,4]$
  - "**Câu hỏi:** $\widehat f_{\mathrm a}$ bằng 5, 3 hay 8?" (một hộp, đứng sẵn)
  - "**Lời giải:** $\min(8,8)=8$, tức $5+3$: nhiễu từ $\mathrm d$, $\mathrm c$."
  - "$\mathrm b,\mathrm c,\mathrm d$ đúng: có hàng không va chạm."
  - trình bày: ở hàng 15, hai ô của $\mathrm a$ (ô 0 của $A_1$, ô 1 của $A_2$) viền đậm, để bước *lấy cực tiểu* thấy được trên bảng
- **Fragment** (5 lượt *cộng ô*, 1 lượt bảng cuối, 1 lượt *lấy cực tiểu*): mỗi lượt hiện một hàng (ô vừa cộng viền đậm); lượt 6 hiện hàng 15; lượt 7 hiện dòng "Lời giải:" cùng dòng "$\mathrm b,\mathrm c,\mathrm d$ đúng" (dòng này không đứng sẵn, để không lộ đáp số).
- **Ghi chú diễn giả:** $\mathrm a$ trùng ô với $\mathrm d$ ở hàng 1, với $\mathrm c$ ở hàng 2. Cuối dòng $A_1=[f_{\mathrm a}+f_{\mathrm d},f_{\mathrm b},f_{\mathrm c}]$, $A_2=[f_{\mathrm d},f_{\mathrm a}+f_{\mathrm c},f_{\mathrm b}]$. Ước lượng của $\mathrm b,\mathrm c,\mathrm d$ là $4,3,3$, đều đúng: mỗi phần tử có một hàng không va chạm, và cực tiểu chọn đúng hàng đó. Phương án sai: 5, coi Count-Min trả đúng; 3, lấy ô nhỏ nhất của cả bảng thay cho ô của $\mathrm a$. Nhiễu của $\mathrm a$ là $Z_1=Z_2=3$; nếu hàm băm chọn từ họ phổ dụng, $\mathbb E[Z_j]\le(15-5)/3=10/3$. Nguồn: ghi chú Ví dụ 09.9, đoạn sau Bổ đề 09.26.
- **Quyết định:** thêm; 6 hàng (≤ 8); dòng thay số của công thức trung tâm `s03-12` (NT31).
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

#### `lec09-s03-15` — Bảo đảm của Count-Min

- **Mạch / bước:** mạch 3; đánh giá của thuật toán phụ (Bổ đề 09.26, Định lý 09.27).
- **Mục đích:** phát biểu bảo đảm một phía với đủ giả thiết và cách chọn $m$, $t$.
- **Việc của sinh viên:** trên bảng $2\times3$ ($r=15$, $m=3$): tính $2r/m$; $\widehat f_{\mathrm a}=8$ có vượt $f_{\mathrm a}+2r/m$ không? (lời giải: 10; $8<15$)
- **Loại NT30:** không thuộc năm loại (định lý có công thức).
- **Nguồn:** ghi chú Bổ đề 09.26, Định lý 09.27, đoạn trước định lý.
- **Mặt trang:**
  - "**Định lý.** Dòng cố định, mỗi phần tử cộng 1; $h_j$ độc lập, phổ dụng:"
  - công thức hiển thị $m=\lceil2\kappa/\varepsilon\rceil,\ t=\lceil\log_2(1/\delta)\rceil:\qquad\widehat f_u\ge f_u,\qquad\Pr\Bigl[\widehat f_u\ge f_u+\dfrac{\varepsilon r}{\kappa}\Bigr]\le2^{-t}\le\delta$
  - "$r/\kappa$: mức phần tử chiếm $1/\kappa$ dòng; $\varepsilon$: phần được sai của mức đó."
  - "**Trực quan.** Thêm một hàng: xác suất thừa nhiều giảm nửa."
- **Ghi chú diễn giả:** với $\kappa=1\,000$, $\varepsilon=0{,}5$: sai cho phép $0{,}0005\,r$, bằng nửa ngưỡng $0{,}1\%$ của dòng; khi đó $m=4\,000$, $t=7$ với $\delta=0{,}01$, $mt=28\,000$ bộ đếm, không phụ thuộc $d$. $r/\kappa$ là ngưỡng của những phần tử chiếm từ $1/\kappa$ dòng trở lên; $\varepsilon$ là tỷ lệ sai cho phép so với ngưỡng đó. Các giả thiết còn lại: $u$ cố định trước khi chọn hàm băm, $\kappa\ge1$, $0<\varepsilon\le1$, $0<\delta<1$. Bổ đề 09.26: $\mathbb E[Z_j]\le(r-f_u)/m$ và $\Pr[Z_j\ge2r/m]\le1/2$. Sai số tính theo $r$, nên phần tử có $f_u$ nhỏ hơn nhiều $\varepsilon r/\kappa$ có thể bị ước lượng gấp nhiều lần. Redis `CMS.INITBYPROB` có hai tham số `error` và `probability`, đúng vai của $\varepsilon/\kappa$ và $\delta$; `CMS.MERGE` cộng từng ô của hai phác thảo cùng kích thước (Nhận xét 09.28). Với $\kappa=1\,000$, $\varepsilon=0{,}5$, $\delta=0{,}01$: $m=4\,000$, $t=7$. Nguồn: ghi chú Định lý 09.27, Nhận xét 09.28.
- **Quyết định:** thêm; ví dụ số của ghi chú ($\kappa=1\,000$, $\varepsilon=0{,}5$) ở ghi chú diễn giả để trang ≤ 40; vòng 2: việc của sinh viên nối định lý với ví dụ chính của mạch (bảng $2\times3$), không trùng Bài tập 09.4.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

#### `lec09-s03-16` — Ý tưởng chứng minh: bảo đảm của Count-Min

- **Mạch / bước:** mạch 3; chứng minh (NT6).
- **Mục đích:** ba bước: cận dưới, đổi về nhiễu từng hàng, tích trên các hàng.
- **Việc của sinh viên:** chỉ bước dùng tính phổ dụng và bước dùng độc lập.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú chứng minh Bổ đề 09.26, Định lý 09.27, đoạn sau.
- **Mặt trang:**
  - "Ô của $u$ là $f_u+Z_j$ với $Z_j\ge0$: không bao giờ thấp."
  - "Phổ dụng cho $\mathbb E[Z_j]\le r/m$; Markov cho mỗi hàng:"
  - công thức hiển thị $\Pr[Z_j\ge2r/m]\le\dfrac12,\qquad\dfrac{2r}{m}\le\dfrac{\varepsilon r}{\kappa}$
  - "Bảng $2\times3$, $\mathrm a$: $r/m$ là 5, thực tế $Z_1$, $Z_2$ bằng 3."
  - "Thừa quá $\varepsilon r/\kappa$ cần mọi hàng thất bại; các hàng độc lập:"
  - công thức hiển thị $\Pr\Bigl[\widehat f_u\ge f_u+\dfrac{\varepsilon r}{\kappa}\Bigr]\le\underbrace{\prod_{j=1}^{t}\Pr[Z_j\ge2r/m]}_{(1)}\le2^{-t}$
  - "(1) mọi hàng cùng thất bại." (`.formula-legend`)
- **Ghi chú diễn giả:** cận dưới: Bổ đề 09.25, bất biến ô quy nạp theo $r$. Kỳ vọng: tuyến tính của kỳ vọng, mỗi $u'\ne u$ trùng ô với xác suất không quá $1/m$. Markov dùng được vì $Z_j\ge0$. $m\ge2\kappa/\varepsilon$ cho $2r/m\le\varepsilon r/\kappa$, nên $Z_j\ge\varepsilon r/\kappa$ kéo theo $Z_j\ge2r/m$. Bỏ độc lập giữa các hàng: nếu hàng 2 dùng lại $h_1$, các ước lượng của bảng $2\times3$ thành $8,4,3,8$, và xác suất không giảm theo $t$. Nguồn: ghi chú chứng minh Bổ đề 09.26, Định lý 09.27, đoạn sau.
- **Quyết định:** thêm; quan hệ kép đưa ra dòng hiển thị (INLINEREL); vòng 2: câu dẫn "Markov cho mỗi hàng:" đứng liền công thức nó dẫn, dòng số của bảng $2\times3$ sau công thức.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

#### `lec09-s03-17` — Bài tập: chọn tham số Count-Min

- **Mạch / bước:** mạch 3; bước 10, bài tập cuối mạch (Bài tập 09.4).
- **Mục đích:** áp công thức định cỡ của Định lý 09.27.
- **Việc của sinh viên:** làm tại lớp.
- **Loại NT30:** không thuộc năm loại.
- **Nguồn:** ghi chú Bài tập 09.4.
- **Mặt trang:**
  - "**Câu hỏi:** $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$: $m$, $t$, $mt$, sai cho phép?" (một hộp)
  - "**Lời giải:**"
  - công thức hiển thị $m=\lceil200/0{,}1\rceil=2\,000,\qquad t=\lceil\log_2100\rceil=7$
  - "$mt=14\,000$ bộ đếm; sai cho phép $0{,}001\,r$."
  - "Đếm cả dòng: $f_{\mathrm a}=5$; 8 vị trí cuối: 3." (câu nối sang mạch 4, sau lời giải)
- **Ghi chú diễn giả:** $2^6=64<100\le128=2^7$ cho $t=7$. Kiểm tra lại: $2^{-7}=1/128\approx0{,}0078\le0{,}01$. Với Redis, `error` bằng $0{,}001$ cho $2\,000$ ô mỗi hàng. Bài tập 09.3 (gộp chín ước lượng) và 09.20 (Count-Min với các hàm hằng) giao về nhà. Nguồn: ghi chú Bài tập 09.4, Nhận xét 09.28.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-04`. **Mục tiêu:** 4.

### Mạch 4 — Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM (`#/4`, 13 trang, 24 phút)

Bước 4–8 và 10 của NT-DSFA-14 cho bài toán 2 với thuật toán chính DGIM (ghi chú §4): tính chất (Mệnh đề 09.29), ý tưởng (Ví dụ 09.10, sáu quy tắc của Định nghĩa 09.30), listing, hai trang chạy tay (cập nhật, truy vấn), cài đặt, tính đúng (Định lý 09.32), chi phí (Mệnh đề 09.33, 09.35), Định lý 09.34 với ý tưởng chứng minh, Bài tập 09.5. Ví dụ tính tay chính của mạch: một bit 1 mới trên cửa sổ hai mươi lăm bit (`s04-05`); trang truy vấn `s04-06` là dòng thay số của công thức trung tâm.

#### `lec09-s04-00` — Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM

- **Vị trí:** điểm vào mạch 4, `section.strand-title`, `id="mach-4"`.
- **Mặt trang:**
  - số "4."; tên mạch
  - lead: "Vài chục thùng thay cho cả cửa sổ, sai không quá một nửa đáp số." (16 âm tiết)
  - keys: "thùng · sáu quy tắc · gộp dây chuyền · thùng biên"
- **Ghi chú diễn giả:** kế thừa: bài toán đếm bit 1 trong cửa sổ trượt của mạch 1; bộ đệm vòng giữ $N$ bit, 125 MB cho mỗi IP với $N=10^9$; ba cấu trúc của mạch 3 đếm trên toàn dòng, nên $f_{\mathrm a}=5$ trong khi $\mathrm a$ chỉ có 3 lần trong 8 vị trí cuối. Nhiệm vụ: chứng minh cần $N$ bit để đếm đúng, dựng DGIM, chạy tay, chứng minh tính đúng, chặn bộ nhớ và sai số. Đầu ra: 60 thùng, $2\,130$ bit cho $N=10^9$, sai số tương đối không quá 50%. Nguồn: ghi chú §4.
- **Số đếm:** không tính. **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-01` — Đếm chính xác trong cửa sổ cần $N$ bit

- **Mạch / bước:** mạch 4; bước 4, tính chất của bài toán (Mệnh đề 09.29).
- **Mục đích:** cho thấy muốn ít hơn $N$ bit thì phải chấp nhận sai.
- **Việc của sinh viên:** đếm bit 1 của bốn cửa sổ trên hình.
- **Loại NT30:** so sánh, quá trình: hình H11.
- **Nguồn:** ghi chú Mệnh đề 09.29 và chứng minh.
- **Mặt trang:**
  - "**Nhắc lại:** $y_k$: bit 1 trong $k$ vị trí cuối."
  - "**Mệnh đề.** Tất định, dưới $N$ bit: có dòng sai $y_N$."
  - "Chung $\sigma$; thêm bit 0, đáp số lệch 1." (khẳng định của hình)
- **Hình:** `hai-cua-so-slide.svg` (H11); nhãn "2^N cửa sổ", "< 2^N trạng thái", "trạng thái σ", "thêm bit 0", "chung σ′", "cùng đáp số", "khác ở ν = 3" (7 nhãn); hộp trạng thái thứ hai "chung σ′" (trạng thái mới, chung cho hai cửa sổ mới), mũi tên ra từ hộp nhãn "cùng đáp số"; không nhãn đếm bit 1 (việc của sinh viên); mũi tên chỉ bit khác bị đẩy tới mép trái.
- **Ghi chú diễn giả:** chứng minh hai bước theo ghi chú. Hai cửa sổ cùng trạng thái: có $2^N$ cửa sổ $N$ bit, ít hơn $2^N$ trạng thái, nên theo nguyên lý chuồng bồ câu có $\mathbf w\ne\mathbf w'$ cùng trạng thái. Đẩy chỗ khác nhau: gọi $\nu$ là vị trí tính từ phải của bit khác nhau đầu tiên; đọc thêm $N-\nu$ bit 0, hai dòng vẫn cùng trạng thái vì phép cập nhật chỉ phụ thuộc trạng thái và bit mới; nay bit khác nhau nằm ở biên trái, $N-1$ bit còn lại trùng nhau, nên hai đáp số hơn kém 1 mà thuật toán trả một số. Trên hình, $N=4$: $1001$ và $0101$ cùng 2 bit 1; thêm một bit 0 thành $0010$ (1 bit 1) và $1010$ (2 bit 1). Sai ở $y_N$ cũng là sai ở một truy vấn $k\le N$. Nhắc lại $y_k$: số bit 1 trong $k$ vị trí cuối (Định nghĩa 09.4). Nguồn: ghi chú Mệnh đề 09.29.
- **Quyết định:** thêm; vòng 2: H11 bỏ bốn nhãn đếm (lộ đáp số, vượt 7 nhãn), thêm hộp "vẫn chung σ" chở bước "cập nhật chỉ phụ thuộc trạng thái và bit mới"; dòng "Nhắc lại:" của $y_k$ (phản hồi vòng 1); phép đếm chuồng bồ câu thành hai nhãn hình; hai dòng "Chứng minh." của dàn ý chuyển sang ghi chú diễn giả để trang có hình ≤ 30; hình chở bước đẩy chỗ khác nhau.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-02` — Nhóm bit 1: gần thì nhỏ, xa thì lớn

- **Mạch / bước:** mạch 4; bước 5, ý tưởng (Ví dụ 09.10, đầu Định nghĩa 09.30).
- **Mục đích:** cho thấy một cửa sổ được tóm bằng vài nhóm bit 1, nhóm càng cũ càng lớn.
- **Việc của sinh viên:** khung $(2,r-4)$ phủ mấy ô, có mấy bit 1? (lời giải: 4 ô, 2 bit 1; cỡ là số bit 1)
- **Loại NT30:** trạng thái cấu trúc: hình H12.
- **Nguồn:** ghi chú §4.2 đoạn ý tưởng, Ví dụ 09.10, Định nghĩa 09.30 (thùng).
- **Mặt trang:**
  - "Thùng (bucket) lưu (cỡ, mốc phải (right end)); cỡ đếm bit 1, không đếm ô."
  - "Về quá khứ, cỡ là $1,1,2,4,4,8$; truy vấn cắt tối đa một thùng." (khẳng định của hình)
- **Hình:** `dgim-thung-slide.svg` (H12); nhãn cặp (cỡ, mốc phải) dưới chấm mốc của từng khung: "(8, r−22)", "(4, r−14)", "(4, r−8)", "(2, r−4)", "(1, r−2)", "(1, r−1)", và "+6 bit 1" ở dấu "…" mép trái (7 nhãn; vị trí $r$ suy từ chip $(1,r-1)$).
- **Ghi chú diễn giả:** cỡ của thùng là số bit 1 trong đoạn. Cửa sổ hai mươi lăm bit `1011011000101110110010110`, vị trí $r-24$ tới $r$ (MMDS Hình 4.2). Sáu nhóm từ mới về cũ: $\{r-1\}$, $\{r-2\}$, $\{r-7,r-4\}$, $\{r-12,r-11,r-10,r-8\}$, $\{r-21,r-19,r-18,r-14\}$, và $\{r-24,r-22\}$ cùng 6 bit 1 cũ hơn. Cỡ là số bit 1, không phải số ô: khung cỡ 2 phủ bốn ô $1001$. Gần hiện tại thùng nhỏ nên truy vấn ngắn cắt ít; về quá khứ thùng lớn dần nên số thùng chỉ cỡ $\log_2N$. Thùng lưu $\tau_b\bmod N$ và $\log_2\lvert b\rvert$; đầu trái không lưu. Truy vấn cắt ngang nhiều nhất một thùng; các thùng mới hơn được cộng đủ. Nguồn: ghi chú §4.2, Ví dụ 09.10.
- **Quyết định:** thêm; bảng sáu nhóm của ghi chú thay bằng hình; trang ý tưởng đứng trước định nghĩa ở `s04-03` (phản hồi vòng 1); vòng 2: "cỡ đếm bit 1, không đếm ô" lên mặt trang (chỗ hiểu sai thường gặp); bỏ "6 cặp thay 25 bit" (số tiết kiệm ở `s04-09`); nhãn "+6 bit 1" cho dấu "…".
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-03` — Thùng và sáu quy tắc

- **Mạch / bước:** mạch 4; bước 5, định nghĩa (Định nghĩa 09.30).
- **Mục đích:** nêu sáu điều kiện mà thuật toán phải giữ sau mỗi bit.
- **Việc của sinh viên:** kiểm sáu quy tắc trên hình của trang trước.
- **Loại NT30:** so sánh (danh mục điều kiện): bảng.
- **Nguồn:** ghi chú Định nghĩa 09.30, đoạn sau.
- **Mặt trang:**
  - "**Định nghĩa.** Biểu diễn DGIM (DGIM representation): thùng (cỡ, mốc) $(\lvert b\rvert,\tau)$ thỏa:"
  - bảng `# | Quy tắc`: 1 | mốc ở bit 1; 2 | mọi bit 1 có thùng; 3 | không chồng nhau; 4 | mỗi cỡ từ 1 tới lớn nhất: 1 hay 2 thùng; 5 | cỡ là $2^j$; 6 | về quá khứ, cỡ không giảm
- **Ghi chú diễn giả:** mọi thùng có mốc phải trong cửa sổ. Quy tắc 2: mọi bit 1 trong cửa sổ thuộc một thùng; quy tắc 3: không vị trí nào thuộc hai thùng. Quy tắc 4 đủ: mỗi cỡ từ 1 tới cỡ lớn nhất có một hay hai thùng. Phản ví dụ: ba thùng cỡ 1 vi phạm quy tắc 4; một thùng cỡ 2 mới hơn một thùng cỡ 1 vi phạm quy tắc 6. Hệ quả của quy tắc 2 và 3: giữa hai thùng liền nhau không có bit 1, và chỉ thùng cũ nhất có thể vắt qua biên trái. Cửa sổ hai mươi lăm bit thỏa cả sáu quy tắc với các cỡ $1,1,2,4,4,8$. Nguồn: ghi chú Định nghĩa 09.30.
- **Quyết định:** thêm; danh sách sáu quy tắc thành bảng hai cột (NT30), số quy tắc dùng lại ở `s04-08`, `s04-11`; quy tắc 4 viết đủ "từ 1 tới lớn nhất" (phản hồi vòng 1), vì `s04-09`, `s04-11` dựa vào vế không thiếu cỡ; vòng 2: tiêu đề tiếng Việt, tên "biểu diễn DGIM" và ký hiệu $\lvert b\rvert$ (listing dùng $\lvert b^*\rvert$) trong dòng định nghĩa; "thùng là đoạn kết ở bit 1" là quy tắc 1 và hình `s04-02`.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-04` — Thuật toán: DGIM

- **Mạch / bước:** mạch 4; bước 5 (dòng ý tưởng) và bước 6, listing (Thuật toán 09.31).
- **Mục đích:** viết cập nhật như phép nhớ khi cộng 1 vào số nhị phân, và truy vấn.
- **Việc của sinh viên:** chỉ dòng làm vòng gộp dừng.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú §4.3 đoạn mở, Thuật toán 09.31.
- **Mặt trang:**
  - "Như cộng 1 vào số nhị phân: ba thùng một cỡ thì nhớ lên cỡ gấp đôi."
  - "**Đầu vào:** dòng bit, $N$, $k$. **Đầu ra:** $\widehat y_k$."

```
▷ ban đầu r = 0, danh sách thùng rỗng │ GỘP-DÂY-CHUYỀN():
CẬP-NHẬT-DGIM(x):                     │   χ ← 0
  r ← r + 1                           │   trong khi có ba thùng cỡ 2^χ:
  XÓA-THÙNG-HẾT-HẠN(r)                │     thay hai thùng cũ nhất trong ba
      ▷ xóa thùng hết hạn             │       bằng thùng cỡ 2^(χ+1),
  nếu x = 1:                          │       mốc của thùng mới hơn
    THÊM-THÙNG(r)     ▷ thêm thùng    │     χ ← χ + 1
    GỘP-DÂY-CHUYỀN() ▷ gộp dây chuyền │ TRUY-VẤN-DGIM(k):
XÓA-THÙNG-HẾT-HẠN(r):                 │   ▷ tìm thùng biên
  nếu thùng cũ nhất có τ ≤ r − N:     │   b* ← thùng cũ nhất có τ ≥ r−k+1
    xóa nó                            │   nếu không có: trả 0
THÊM-THÙNG(r):                        │   ▷ cộng thùng
  thêm (1, r) vào cuối danh sách      │   T ← tổng cỡ các thùng mới hơn b*
                                      │   trả T + |b*|/2
```

- **Ghi chú diễn giả:** bit 1 mới là một thùng cỡ 1. Mật độ trang listing: hai cột 13 và 14 dòng, thủ tục dài nhất 7 dòng; dòng chú thích đầu là giả thiết của ghi chú ($r=0$, danh sách rỗng); mỗi thùng ghi (cỡ, mốc phải $\tau$). Danh sách thùng từ cũ sang mới, ban đầu rỗng. Mỗi lượt gộp giảm số thùng đi 1, nên GỘP-DÂY-CHUYỀN dừng; tên tiếng Anh: cascading merge. Mỗi bước có nhiều nhất một thùng hết hạn, vì các mốc phải khác nhau. Giống phép nhớ khi cộng 1 vào một số nhị phân: ba thùng cỡ $2^\chi$ để lại một thùng cỡ $2^\chi$ và đẩy một thùng cỡ $2^{\chi+1}$ lên. Mã: lớp `DGIM` với `cap_nhat`, `xoa_thung_het_han`, `them_thung`, `gop_day_chuyen`, `truy_van` trong `dgim.py`. Nguồn: ghi chú Thuật toán 09.31.
- **Quyết định:** thêm; nhãn bước `▷` đặt trên dòng riêng khi dòng gọi dài, để mỗi cột ≤ 40 ký tự.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-05` — Ví dụ: một bit 1 mới ▶

- **Mạch / bước:** mạch 4; chạy tay ngay sau listing (Ví dụ 09.11); ví dụ tính tay chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *xóa thùng hết hạn*, *thêm thùng*, *gộp dây chuyền* trên sáu thùng.
- **Việc của sinh viên:** trả lời câu hỏi trước lượt gộp.
- **Loại NT30:** trạng thái, quá trình: chồng lớp H13.
- **Nguồn:** ghi chú Ví dụ 09.11, đoạn sau, hình `note-dgim-cap-nhat.svg`.
- **Mặt trang:**
  - "**Câu hỏi:** ba thùng cỡ 1: gộp hai cũ nhất hay hai mới nhất?" (một hộp, đứng sẵn)
  - "**Lời giải:** hai thùng cũ nhất, thành $(2,r-1)$; gộp hai mới nhất phá quy tắc 6." (fragment cuối; khẳng định của hình)
- **Hình:** `dgim-cap-nhat-run-0..3.svg` (H13), `figure.handrun-stack`; nhãn "thêm thùng", "ba thùng cỡ 1", "gộp", "hai thùng cỡ 2: dừng"; dải 25 bit của H12 thêm ô $r+1$, khung mới phủ đúng hai ô `11` ở $r-2$, $r-1$; dưới dải, chip cặp đang đổi: lớp 1 $(2,r-4)$, $(1,r-2)$, $(1,r-1)$, $(1,r+1)$; lớp 2 $(2,r-4)$, $(2,r-1)$, $(1,r+1)$.
- **Fragment** (3 lượt): lượt 1 *xóa thùng hết hạn* không có, *thêm thùng* $(1,r+1)$ (lớp 1, ba khung cỡ 1 nét đứt); lượt 2 *gộp dây chuyền*, $\chi=0$ (lớp 2, hai khung cũ nhất thành $(2,r-1)$); lượt 3 $\chi=1$, hai thùng cỡ 2, dừng (lớp 3) và dòng "Lời giải:".
- **Ghi chú diễn giả:** sáu thùng của cửa sổ hai mươi lăm bit; bit 1 đến ở $r+1$ (nhãn trên hình). Trước bit mới: $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$; $N$ đủ lớn để không thùng nào hết hạn. Ba thùng cỡ 1 có mốc $r-2$, $r-1$, $r+1$. Sau cập nhật, theo $r'=r+1$: $(8,r'-23)$, $(4,r'-15)$, $(4,r'-9)$, $(2,r'-5)$, $(2,r'-2)$, $(1,r')$; các cỡ từ mới về cũ $1,2,2,4,4,8$. Phương án sai: gộp hai thùng mới nhất; với các cỡ từ cũ sang mới $2,2,2,1$, gộp hai thùng cỡ 2 mới nhất cho $2,4,1$, và cỡ giảm khi đi về quá khứ, phá quy tắc 6. Nguồn: ghi chú Ví dụ 09.11 (MMDS Ví dụ 4.13) và đoạn sau.
- **Quyết định:** thêm; vòng 2: câu hỏi nêu hai lựa chọn; ô bit mới và nhãn "thêm thùng" chuyển sang lớp 1 của H13 để lớp 0 không lộ lượt 1.
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-06` — Ví dụ: truy vấn mười vị trí cuối ▶

- **Mạch / bước:** mạch 4; chạy tay truy vấn (Ví dụ 09.12); công thức trung tâm của mạch với dòng thay số (NT31).
- **Mục đích:** chạy *tìm thùng biên*, *cộng thùng*; thấy chỉ thùng biên bị đoán.
- **Việc của sinh viên:** chỉ thùng biên trên hình trước khi bấm.
- **Loại NT30:** trạng thái, quan hệ không gian: hình H14.
- **Nguồn:** ghi chú Ví dụ 09.12, Thuật toán 09.31 (TRUY-VẤN-DGIM).
- **Mặt trang:**
  - công thức hiển thị $\widehat y_k=\underbrace{T}_{(1)}+\underbrace{\tD{\lvert b^*\rvert}/2}_{(2)}$
  - "(1) thùng mới hơn · (2) nửa thùng biên." (`.formula-legend`)
  - công thức hiển thị (dòng thay số, $k=10$) $T=2+1+1=4,\qquad\widehat y_{10}=4+\tD{4}/2=6,\qquad y_{10}=5$
  - "$b^*=(4,r-8)$: thùng cũ nhất có mốc $\ge r-9$."
  - "**Trực quan.** Chỉ biết mốc phải của $b^*$: đoán nửa, thừa 1." (khẳng định của hình)
- **Hình:** `dgim-truy-van-run-0..3.svg` (H14), `figure.handrun-stack`, dựng từ H12 (trạng thái trước bit mới; trong H14 chỉ giữ chip $(4,r-8)$); nhãn "k = 10", "thùng biên", "không biết", "1 tới 4 bit", "T = 4", "ngoài" (6 nhãn; "1 tới 4 bit" ở lớp 1, trên phần thùng biên trong đoạn hỏi; lớp 0 có sáu khung cỡ nhưng chưa có chip, chip $(4,r-8)$ hiện ở lớp 1).
- **Fragment** (2 lượt *tìm thùng biên*, *cộng thùng*, rồi 1 lượt kiểm tra): công thức đứng sẵn, hình lớp 0 (dải bit, vạch "k = 10"); lượt 1 (*tìm thùng biên*) hiện lớp 1 (thùng $(4,r-8)$ tô `term-d`, các ô bên trong xám nhãn "không biết", chỉ chấm mốc phải $r-8$ rõ), dòng chú giải và dòng $b^*$; lượt 2 (*cộng thùng*) hiện lớp 2 (ngoặc "T = 4") và dòng thay số; lượt 3 hiện lớp 3 (bốn bit thật của thùng, ba bit ngoài đoạn hỏi nét đứt "ngoài") và dòng "Trực quan.".
- **Ghi chú diễn giả:** các thùng có mốc phải $\ge r-9$: $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$; thùng cũ nhất trong số đó là $b^*=(4,r-8)$. Mười bit cuối `0110010110` có 5 bit 1. Thùng biên có bit 1 ở $r-12$, $r-11$, $r-10$ ngoài hậu tố và chỉ mốc phải $r-8$ trong hậu tố; phần đoán $4/2=2$ thừa 1. Bài tập 09.11 trên lớp hỏi $k=5$ và $k=15$ trên cùng trạng thái. Nguồn: ghi chú Ví dụ 09.12 (MMDS Ví dụ 4.12).
- **Quyết định:** thêm; công thức trung tâm của DGIM đặt ở trang chạy tay truy vấn, nơi có đủ số để thay; hình hiện dần (phản hồi vòng 1); vòng 2: H14 thêm lớp 3 tách cái thuật toán biết (mốc phải) với bit thật; dòng "Thật: …" thành dòng "Trực quan." (NT31, khớp bảng mục 4).
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-07` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** mạch 4; bước 7, cài đặt.
- **Mục đích:** nêu bốn điểm để mỗi bước đúng chi phí của bảng.
- **Việc của sinh viên:** nêu vì sao mốc phải theo modulo $N$ vẫn khôi phục được vị trí thật.
- **Loại NT30:** không thuộc năm loại (danh sách điểm).
- **Nguồn:** ghi chú Thuật toán 09.31 (Trường hợp biên), đoạn sau mã, Mệnh đề 09.33; `dgim.py`.
- **Mặt trang:**
  - "Mốc lưu theo modulo $N$, kèm $r\bmod N$."
  - "Mỗi cỡ một danh sách: gộp $O(1)$."
  - "Xếp cũ trước: hết hạn chỉ xét đầu, tối đa một thùng mỗi bước."
- **Ghi chú diễn giả:** cửa sổ có đúng $N$ vị trí liên tiếp, nên $\tau_b\bmod N$ cùng $r\bmod N$ xác định vị trí thật. Hàm `gop_day_chuyen` của gói duyệt cả danh sách ở mỗi lượt gộp, đủ cho ví dụ nhỏ; bảng chi phí giả thiết mỗi lượt $O(1)$, đạt khi giữ một danh sách cho mỗi cỡ. Một thùng hết hạn khi $\tau_b\le r-N$; trước bước $r$ mọi mốc phải đều $\ge r-N$ và khác nhau. Trên dòng bit của $\mathrm a$ ở mạch 1 (`100001001000110`, $N=8$): ở $r=9$ thùng $(1,1)$ hết hạn; ở $r=13$ gộp $(1,6)$, $(1,9)$ thành $(2,9)$; ở $r=15$ còn $(2,9)$, $(1,13)$, $(1,14)$ và $\widehat y_8=2+1=3$, đúng; ở $r=17$ thùng $(2,9)$ hết hạn đúng lúc bit 9 rời cửa sổ (câu hỏi của mạch 1), còn $(1,13)$, $(1,14)$, $\widehat y_8=1+1/2=1{,}5$ so với $y_8=2$. Modulo: lưu $13\bmod8=5$ và $r\bmod8=1$, khôi phục $17-((1-5)\bmod8)=13$. Nguồn: ghi chú Thuật toán 09.31, đoạn sau mã, Mệnh đề 09.33.
- **Quyết định:** thêm; vòng 2: điểm 3 và 4 gộp một dòng; ví dụ thùng hết hạn trên dòng bit của $\mathrm a$ ở ghi chú diễn giả (thêm lên mặt trang thì trang vượt 30, mất chỗ trong trung vị phần giảng).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-08` — Tính đúng: CẬP-NHẬT-DGIM giữ sáu quy tắc

- **Mạch / bước:** mạch 4; bước 8, tính đúng (Định lý 09.32): khởi tạo, duy trì, kết thúc.
- **Mục đích:** chứng minh mỗi bước giữ sáu quy tắc, với bất biến của vòng gộp; sáu quy tắc là bất biến của cấu trúc qua các bit, $\mathcal I_\chi$ là bất biến của vòng gộp.
- **Việc của sinh viên:** kiểm bất biến trên lớp 2 của hình `s04-05`.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Định lý 09.32 và chứng minh.
- **Mặt trang:**
  - "**Định lý.** Sau CẬP-NHẬT-DGIM, sáu quy tắc vẫn đúng."
  - "**Bất biến:** cỡ dưới $2^\chi$: một, hai thùng; cỡ $2^\chi$: một tới ba."
  - "**Khởi tạo:** sau *thêm thùng*: $\chi=0$ đúng."
  - "**Duy trì:** gộp hai cũ nhất: cỡ $2^\chi$ còn một, $2^{\chi+1}$ thêm một."
  - "**Kết thúc:** cỡ $2^\chi$ tối đa hai thùng."
- **Ghi chú diễn giả:** phát biểu đủ: nếu trước bước $r$ các thùng là biểu diễn DGIM của cửa sổ $r-N,\ldots,r-1$, thì sau CẬP-NHẬT-DGIM chúng là biểu diễn DGIM của cửa sổ $r-N+1,\ldots,r$. *xóa thùng hết hạn*: mọi bit 1 của thùng có $\tau_b=r-N$ nằm ngoài cửa sổ mới, nên quy tắc 2 giữ; thùng cũ nhất có cỡ lớn nhất (quy tắc 6), nên quy tắc 4 giữ. *thêm thùng*: $(1,r)$ là thùng mới nhất với cỡ nhỏ nhất, thỏa quy tắc 1, 2, 3, 5, 6; bit 0 không đổi gì. Bất biến đầy đủ $\mathcal I_\chi$: quy tắc 1, 2, 3, 5, 6 thỏa; mỗi cỡ $2^i$ với $i<\chi$ có một hoặc hai thùng; cỡ $2^\chi$ có một đến ba thùng; cỡ lớn hơn giữ số thùng. Duy trì: ba thùng cỡ $2^\chi$ liền nhau theo thời gian (quy tắc 6), giữa hai thùng cũ nhất không có bit 1 (quy tắc 2), nên thùng gộp chứa đúng $2^{\chi+1}$ bit 1, mốc phải là bit 1; mọi thùng cũ hơn có cỡ ít nhất $2^{\chi+1}$. Kết thúc: vòng dừng vì số thùng giảm; khi dừng, cỡ $2^\chi$ có một hay hai thùng, nên quy tắc 4 thỏa. Nguồn: ghi chú chứng minh Định lý 09.32; CLRS §2.1.
- **Quyết định:** thêm; vòng 2: dòng "Duy trì:" nêu bước chuyển từ $\mathcal I_\chi$ sang $\mathcal I_{\chi+1}$; lý do "liền nhau" ở ghi chú diễn giả.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-09` — Chi phí: bộ nhớ và thời gian của DGIM

- **Mạch / bước:** mạch 4; bước 8, chi phí (Mệnh đề 09.33, 09.35).
- **Mục đích:** đếm thùng, bit, lượt gộp; số cho $N=10^9$.
- **Việc của sinh viên:** tính số thùng và số bit với $N=10^9$.
- **Loại NT30:** so sánh: bảng chi phí.
- **Nguồn:** ghi chú Mệnh đề 09.33, đoạn sau, Mệnh đề 09.35.
- **Mặt trang:**
  - bảng `Đại lượng | Cận | $N=10^9$`: số thùng | $2(\lfloor\log_2N\rfloor+1)$ | 60; bit mỗi thùng (mốc, mũ của cỡ) | $\lceil\log_2N\rceil+\lceil\log_2(\lfloor\log_2N\rfloor+1)\rceil$ | $30+5$; bộ nhớ, thêm $r\bmod N$ | $O(\log^2N)$ | $60\cdot35+30=2\,130$ bit; bit 0 | $O(1)$ | $O(1)$; gộp, xấu nhất | $\lfloor\log_2N\rfloor+1$ | 30; gộp, khấu hao | 1 | 1; truy vấn | $O(\log N)$ | 60
  - "Chi phí khấu hao (amortized cost): bit 1 thêm một thùng, lượt gộp bớt một."
- **Ghi chú diễn giả:** cột cuối: số thùng, số bit, số bit, số lượt gộp mỗi bit 1, số thùng duyệt. Số thùng: thùng cỡ lớn nhất $2^J$ cùng các thùng cỡ nhỏ hơn mới hơn nó cho ít nhất $2^J$ bit 1 trong cửa sổ, nên $2^J\le N$, có nhiều nhất $\lfloor\log_2N\rfloor+1$ cỡ, mỗi cỡ hai thùng. Với $N=10^9$: $\lfloor\log_2N\rfloor=29$, 60 thùng, mỗi thùng $30+5=35$ bit, cộng 30 bit cho $r\bmod N$: $2\,130$ bit, khoảng 266 byte so với 125 MB. Khấu hao: mỗi bit 1 tạo đúng một thùng, mỗi lượt gộp và mỗi lần hết hạn bớt một thùng, số thùng không âm, nên số lượt gộp không vượt số bit 1. Xấu nhất một bit 1 gây tới 30 lượt gộp; bit 0 chỉ xét hết hạn, $O(1)$. Khấu hao là cận xấu nhất chia đều trên cả dòng, không phải trung bình theo xác suất. Mỗi lượt gộp $O(1)$ khi giữ một danh sách cho mỗi cỡ (`s04-07`). Nguồn: ghi chú Mệnh đề 09.33, 09.35; CLRS Chương 16.
- **Quyết định:** thêm; tiêu đề "Chi phí: …", trần 40.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-10` — Cận sai số 50%

- **Mạch / bước:** mạch 4; bước 8, cận sai số (Định lý 09.34).
- **Mục đích:** phát biểu bảo đảm tất định với đủ giả thiết.
- **Việc của sinh viên:** đọc trên hình phần cộng đủ và phần đoán.
- **Loại NT30:** cấu trúc (phân rã): hình H15.
- **Nguồn:** ghi chú Định lý 09.34, đoạn sau.
- **Mặt trang:**
  - "**Ký hiệu:** $\tD{\lvert b^*\rvert}=2^\mu$."
  - "**Định lý.** Tất định; mọi dòng, mọi $k\le N$: $y_k=0$ thì $\widehat y_k=0$; $y_k>0$ thì"
  - công thức hiển thị $\tfrac12\,y_k\le\widehat y_k\le\tfrac32\,y_k$
  - "Đoán sai $\le\tD{2^{\mu-1}}$, còn $y_k\ge\tD{2^\mu}$." (khẳng định của hình)
  - "Thừa nhất khi $\pi=1$, thiếu nhất khi $\pi=2^\mu$."
- **Hình:** `dgim-sai-so-slide.svg` (H15); nhãn "T ≥ 2^μ − 1", "π bit 1", "cỡ 2^μ", "đoán 2^(μ−1)", "thùng biên".
- **Ghi chú diễn giả:** $\lvert b^*\rvert=2^\mu$. Ước lượng thừa nhiều nhất khi $\pi=1$ (chỉ mốc phải của thùng biên trong hậu tố, như $k=10$), thiếu nhiều nhất khi $\pi=2^\mu$. Bảo đảm không phụ thuộc phép chọn ngẫu nhiên nào, khác Flajolet–Martin và Count-Min. Sai số có thể giảm bằng cách cho mỗi cỡ $\omega-1$ tới $\omega$ thùng (Nhận xét 09.41, đọc thêm), sai số tương đối $\le1/(\omega-1)$, bộ nhớ $O(\omega\log^2N)$. Nguồn: ghi chú Định lý 09.34, Nhận xét 09.41.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-11` — Ý tưởng chứng minh: cận sai số 50%

- **Mạch / bước:** mạch 4; chứng minh (NT6).
- **Mục đích:** ba bước: phân rã hậu tố, phần cộng đủ lớn, phần đoán sai ít.
- **Việc của sinh viên:** chỉ quy tắc dùng ở mỗi bước.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú chứng minh Định lý 09.34; câu hỏi tự kiểm tra 2 của §4.
- **Mặt trang:**
  - công thức hiển thị $y_k=\underbrace{T}_{(1)}+\underbrace{\pi}_{(2)},\qquad\widehat y_k=T+2^{\mu-1}$
  - "(1) thùng mới hơn · (2) bit 1 của $b^*$ trong $k$ vị trí cuối." (`.formula-legend`)
  - "Quy tắc 4, 6: $T\ge2^\mu-1$; quy tắc 1: $\pi\ge1$; nên $y_k\ge2^\mu$:"
  - công thức hiển thị $T+\pi\ge2^\mu,\qquad\lvert\widehat y_k-y_k\rvert=\lvert2^{\mu-1}-\pi\rvert\le2^{\mu-1}\le\tfrac12\,y_k$
  - "$k=10$: $T=4$, $\pi=1$, sai 1."
  - "**Trực quan.** Phần cộng đủ ít nhất gấp đôi phần đoán, trừ một."
- **Ghi chú diễn giả:** phân rã: mỗi bit 1 trong hậu tố thuộc một thùng có mốc phải sau nó (quy tắc 2), nên $b^*$ tồn tại khi $y_k>0$; các thùng mới hơn $b^*$ nằm trọn trong hậu tố, các thùng cũ hơn ở ngoài; quy tắc 1 cho $1\le\pi\le\lvert b^*\rvert=2^\mu$. Phần cộng đủ: $T\ge1+2+\cdots+2^{\mu-1}=2^\mu-1$, nên $y_k=T+\pi\ge2^\mu$. Phần đoán: $\widehat y_k-y_k=2^{\mu-1}-\pi$, giữa $-2^{\mu-1}$ và $2^{\mu-1}-1$. Phản ví dụ khi bỏ quy tắc 4: hậu tố chứa thùng cỡ 1 và đúng mốc phải của thùng cỡ 8 cho $y_k=2$ mà $\widehat y_k=1+4=5$, sai 150%. Nguồn: ghi chú chứng minh Định lý 09.34, lời giải câu hỏi tự kiểm tra 2 của §4.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

#### `lec09-s04-12` — Bài tập: hai bit 1 liên tiếp

- **Mạch / bước:** mạch 4; bước 10, bài tập cuối mạch (Bài tập 09.5).
- **Mục đích:** chạy *gộp dây chuyền* qua hai mức.
- **Việc của sinh viên:** làm tại lớp.
- **Loại NT30:** không thuộc năm loại.
- **Nguồn:** ghi chú Bài tập 09.5.
- **Mặt trang:**
  - "**Câu hỏi:** thùng $(4,r-9)$, $(2,r-6)$, $(2,r-3)$, $(1,r-1)$; bit 1 đến ở $r+1$, $r+2$. Thùng sau mỗi bit?" (một hộp)
  - "**Lời giải:**"
  - bảng `sau | bước | thùng`: $r+1$ | *thêm thùng* | $(4,r-9),(2,r-6),(2,r-3),(1,r-1),(1,r+1)$; $r+2$ | *thêm thùng*, *gộp dây chuyền* hai lượt | $(4,r-9),(4,r-3),(2,r+1),(1,r+2)$
  - "Kiểm tra: tổng cỡ 9 thành 11."
- **Ghi chú diễn giả:** cửa sổ đủ dài để không thùng nào hết hạn. Sau $r+2$: ba thùng cỡ 1 mốc $r-1$, $r+1$, $r+2$ gộp hai thùng cũ nhất thành $(2,r+1)$; ba thùng cỡ 2 mốc $r-6$, $r-3$, $r+1$ gộp thành $(4,r-3)$; hai thùng cỡ 4, dừng. Kiểm tra: tổng cỡ từ 9 lên 11, đúng hai bit 1 mới. Bài tập 09.13 (các cách chia một dòng bit thành thùng) và 09.21 giao về nhà. Nguồn: ghi chú Bài tập 09.5.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-05`. **Mục tiêu:** 5.

### Mạch 5 — Cửa sổ suy giảm mũ và phần tử phổ biến (`#/5`, 8 trang, 12 phút)

Bước 9 của NT-DSFA-14 cho bài toán 2: cải tiến PHẦN-TỬ-PHỔ-BIẾN trên cửa sổ suy giảm mũ (ghi chú §5): giới hạn có số, ý tưởng và định nghĩa, ví dụ điểm, listing, chạy tay, định lý có chứng minh, Bài tập 09.6. Ví dụ tính tay chính của mạch: chạy với $c=\theta=1/2$ trên dòng mười lăm phần tử (`s05-05`).

#### `lec09-s05-00` — Cửa sổ suy giảm mũ và phần tử phổ biến

- **Vị trí:** điểm vào mạch 5, `section.strand-title`, `id="mach-5"`.
- **Mặt trang:**
  - số "5."; tên mạch
  - lead: "Lượt mua cũ nhẹ dần; chỉ giữ ít điểm, bất kể số sản phẩm." (15 âm tiết)
  - keys: "trọng số theo tuổi · truy hồi một bước · ngưỡng điểm"
- **Ghi chú diễn giả:** kế thừa: DGIM đếm bit 1 của một phần tử trong 266 byte; cửa sổ có biên cứng. Nhiệm vụ: thay biên cứng bằng trọng số giảm theo tuổi, giữ điểm của các phần tử đang phổ biến. Đầu ra: ít hơn $1/(c\theta)$ điểm, mỗi điểm không vượt điểm thật. Nguồn: ghi chú §5.
- **Số đếm:** không tính. **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-01` — Một DGIM cho mỗi sản phẩm: quá tốn và biên cứng

- **Mạch / bước:** mạch 5; bước 9, giới hạn có số mở cải tiến (câu cuối §4, Ví dụ 09.13).
- **Mục đích:** nêu hai giới hạn của DGIM cho bài toán sản phẩm phổ biến.
- **Việc của sinh viên:** so hai phim trên hình theo hai cách cân.
- **Loại NT30:** so sánh: hình H16.
- **Nguồn:** ghi chú câu cuối §4, đoạn mở §5, Ví dụ 09.13.
- **Mặt trang:**
  - "**Câu hỏi:** sản phẩm nào đang được mua nhiều?"
  - "Mỗi sản phẩm một DGIM: $10^8$ sản phẩm, 26,6 GB."
  - "Cửa sổ một tuần chọn B; trọng số $0{,}9^i$ chọn A." (khẳng định của hình)
- **Hình:** `hai-phim-slide.svg` (H16); nhãn "A", "B", "một tuần", "A 1 < B 2" (cuối hàng cửa sổ), "A 6,51 > B 2" (cuối hàng $0{,}9^i$), "trọng số 0,9^i", "cắt"; dưới các cột một dải hồ sơ trọng số hai hàng mảnh: hàng cửa sổ cao 1 trong khung "một tuần", bằng 0 ngoài khung, vạch dốc đứng nhãn "cắt"; hàng $0{,}9^i$ thấp dần về bên trái.
- **Ghi chú diễn giả:** một cửa hàng có $10^8$ sản phẩm muốn biết sản phẩm nào đang được mua nhiều; bộ nhớ không được tăng theo số sản phẩm. Biên cứng: bit ở vị trí $r-N+1$ nặng như bit mới nhất. Phim A bán 1 nghìn vé mỗi tuần trong 10 tuần, phim B 2 nghìn vé tuần gần nhất: $1+0{,}9+\cdots+0{,}9^9=(1-0{,}9^{10})/0{,}1\approx6{,}51$. Cửa sổ một tuần xếp B trên A, còn trọng số theo tuổi xếp A trên B vì A bán đều. Nguồn: ghi chú §4 câu cuối, Ví dụ 09.13.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-02` — Cửa sổ suy giảm mũ

- **Mạch / bước:** mạch 5; bước 5 của cải tiến, ý tưởng và định nghĩa (Định nghĩa 09.36, Mệnh đề 09.37(a)(b)).
- **Mục đích:** định nghĩa tổng có trọng số và truy hồi một bước.
- **Việc của sinh viên:** chọn $c$ để có cùng tổng với cửa sổ 100 (lời giải: $c=0{,}01$).
- **Loại NT30:** quan hệ không gian (biểu đồ cột): hình H17.
- **Nguồn:** ghi chú Định nghĩa 09.36, Mệnh đề 09.37, hai đoạn sau.
- **Mặt trang:**
  - "**Định nghĩa.** Cửa sổ suy giảm mũ (exponentially decaying window): tuổi $i$ nặng $(1-c)^i$."
  - công thức hiển thị $D_r=\displaystyle\sum_{i=0}^{r-1}x_{r-i}(1-c)^i=\underbrace{(1-c)\,D_{r-1}}_{(1)}+\underbrace{x_r}_{(2)}$
  - "(1) tổng cũ giảm · (2) mới." (`.formula-legend`)
  - công thức hiển thị (dòng thay số, hai phim) $c=0{,}1,\ x_i=1:\quad D_r=10\,(1-0{,}9^r)<10=1/c$
  - "**Trực quan.** Không cắt, không nhớ phần tử rời đi." (khẳng định của hình)
- **Hình:** `trong-so-tuoi-slide.svg` (H17); nhãn "1", "0,35", "0,04", "cửa sổ 10", "cùng tổng 10" (đặt cạnh cả khung lẫn các cột).
- **Ghi chú diễn giả:** hằng số suy giảm (decay constant) $c\in(0,1)$; dòng số thực không âm; $D_0=0$. Truy hồi (Mệnh đề 09.37(a)): tách số hạng $i=0$, rút thừa số $1-c$; cập nhật tốn một phép nhân và một phép cộng, không cần biết phần tử nào rời đi. Tổng trọng số $\bigl(1-(1-c)^r\bigr)/c<1/c$ (cấp số nhân). Với cùng tổng 10, cửa sổ trượt cho trọng số 1 trong 10 tuổi cuối và 0 bên ngoài; cửa sổ suy giảm trải tổng đó lên mọi tuổi, $0{,}9^{10}\approx0{,}35$, $0{,}9^{30}\approx0{,}04$. Khi $c\to0$, điểm tiến về tần suất. Nguồn: ghi chú Định nghĩa 09.36, Mệnh đề 09.37.
- **Quyết định:** thêm; vòng 2: dòng "Trực quan." nói lợi ích so với DGIM (không biên, không nhớ phần tử rời đi; số $0{,}35$ ở nhãn H17); "$=1/c$" vào dòng thay số để `s05-03` dùng $1/c$.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-03` — Điểm của bốn phần tử và bài toán phần tử phổ biến

- **Mạch / bước:** mạch 5; ví dụ và đặc tả bài toán con (Ví dụ 09.14, Mệnh đề 09.37(c), đoạn bài toán).
- **Mục đích:** tính điểm trên dòng mười lăm phần tử; nêu vì sao ít phần tử đạt ngưỡng.
- **Việc của sinh viên:** giải thích vì sao $\mathrm b$ đứng đầu dù $f_{\mathrm a}$ lớn hơn.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Định nghĩa 09.36 (điểm), Ví dụ 09.14, Mệnh đề 09.37(c), đoạn "Bài toán phần tử phổ biến".
- **Mặt trang:**
  - "Điểm (score) $D_r(u)$: $D_r$ của dòng bit “$x_i=u$”."
  - "Phần tử phổ biến (popular elements): điểm $\ge\theta$."
  - công thức hiển thị (dòng mười lăm phần tử) $\mathrm{a\,b\,c\,b\,d\,a\,c\,d\,a\,b\,d\,c\,a\,a\,b}$
  - bảng `Phần tử | a | b | c | d`: $f_u$ | 5 | 4 | 3 | 3; tuổi | 1, 2, 6, 9, 14 | 0, 5, 11, 13 | 3, 8, 12 | 4, 7, 10; $D_{15}(u)$, $c=1/2$, $\theta=1/2$ | $0{,}768$ | $1{,}032$ | $0{,}129$ | $0{,}071$
  - trình bày: hai ô $0{,}768$ và $1{,}032$ (điểm $\ge\theta=1/2$) viền đậm
  - "Mỗi vị trí góp cho một phần tử: tổng $<1/c$, dưới $1/(c\theta)$ phần tử đạt."
- **Ghi chú diễn giả:** $\mathrm a$ ở vị trí 1, 6, 9, 13, 14, tuổi 14, 9, 6, 2, 1: $D_{15}(\mathrm a)=2^{-1}+2^{-2}+2^{-6}+2^{-9}+2^{-14}=12\,577/16\,384\approx0{,}768$. $\mathrm b$ ở tuổi 13, 11, 5, 0: $8\,453/8\,192\approx1{,}032$; $\mathrm b$ đứng đầu vì vừa xuất hiện ở vị trí cuối. Tổng bốn điểm $2(1-2^{-15})<2=1/c$ (Mệnh đề 09.37(c)): mỗi vị trí góp đúng 1 trọng số vào tổng các điểm. Giữ điểm cho mọi phần tử tốn $d$ số (lý do của bài toán); thuật toán chỉ giữ các điểm đạt ngưỡng và chấp nhận mất phần điểm nhỏ. Nguồn: ghi chú Ví dụ 09.14, Mệnh đề 09.37(c).
- **Quyết định:** thêm; bốn điểm thành bảng cạnh tần suất (NT30) (phản hồi vòng 1); vòng 2: thứ tự định nghĩa điểm, bài toán, dòng, bảng, tính chất; "dòng bit “$x_i=u$”" (đã quen từ mạch 1, 4) thay ký hiệu chỉ báo chưa giới thiệu; hàng "tuổi" ghi đủ các tuổi, nên $0{,}768=2^{-1}+2^{-2}+2^{-6}+2^{-9}+2^{-14}$ tính lại được từ bảng.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-04` — Thuật toán: phần tử phổ biến

- **Mạch / bước:** mạch 5; listing (Thuật toán 09.38).
- **Mục đích:** viết ba bước mỗi phần tử: nhân, cộng, xóa.
- **Việc của sinh viên:** nêu vì sao phần tử vừa tạo không bị xóa ngay.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 09.38.
- **Mặt trang:**
  - "Chỉ giữ điểm $\ge\theta$; xóa rồi tạo lại thì mất phần cũ."
  - "**Đầu vào:** dòng; $c,\theta\in(0,1)$. **Đầu ra:** điểm giữ $\widehat D_r(u)$."
  - "Mỗi phần tử $O(\Lambda)$, $\Lambda$ điểm đang giữ." (sau `<pre>`)

```
PHẦN-TỬ-PHỔ-BIẾN(x₁, x₂, …; c, θ)  │ NHÂN-SUY-GIẢM(c):
  điểm ← bảng băm rỗng              │   với mỗi u trong điểm:
  khi xᵣ đến:                       │     điểm[u] ← (1 − c)·điểm[u]
    NHÂN-SUY-GIẢM(c)                │ CỘNG-ĐIỂM(x):
        ▷ nhân suy giảm, (1)        │   nếu x trong điểm:
    CỘNG-ĐIỂM(xᵣ)                   │     điểm[x] ← điểm[x] + 1
        ▷ cộng điểm, (2)            │   ngược lại: điểm[x] ← 1
    XÓA-DƯỚI-NGƯỠNG(θ)              │ XÓA-DƯỚI-NGƯỠNG(θ):
        ▷ xóa dưới ngưỡng (mới)     │   xóa mọi u có điểm[u] < θ
  khi có truy vấn: trả điểm         │
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột 10 và 9 dòng, thủ tục dài nhất 10 dòng; ba chú thích bước cùng đặt trên dòng riêng. Nhãn (1), (2) cạnh hai dòng gọi đầu trùng chú giải của truy hồi ở `s05-02`; *xóa dưới ngưỡng* là phần mới. Phần tử vừa tạo có điểm $1>\theta$, nên không bị xóa ở bước của nó. Chi phí với $\Lambda$ điểm đang giữ: *nhân suy giảm* $\Lambda$ phép nhân, *cộng điểm* một phép tra và cộng, *xóa dưới ngưỡng* $\Lambda+1$ phép so; bộ nhớ nhiều nhất $\Lambda+1$ cặp trong một bước. Cài đặt: bảng băm cho điểm (`dict` trong `suy_giam.py`: `phan_tu_pho_bien`, `nhan_suy_giam`, `cong_diem`, `xoa_duoi_nguong`). Nguồn: ghi chú Thuật toán 09.38.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-05` — Ví dụ: chạy với $c=1/2$, $\theta=1/2$ ▶

- **Mạch / bước:** mạch 5; chạy tay ngay sau listing (Ví dụ 09.15); ví dụ tính tay chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *nhân suy giảm*, *cộng điểm*, *xóa dưới ngưỡng* trên dòng mười lăm phần tử.
- **Việc của sinh viên:** trả lời câu hỏi trước khi hàng $r=14$ hiện.
- **Loại NT30:** quá trình: bảng vết hiện dần theo hàng.
- **Nguồn:** ghi chú Ví dụ 09.15.
- **Mặt trang:**
  - bảng `r | xᵣ | nhân, cộng | xóa | giữ`: 1–2 | $\mathrm a,\mathrm b$ | $\mathrm a{:}\,1$, rồi $\mathrm a{:}\,1/2$, $\mathrm b{:}\,1$ | — | $\mathrm a$, $\mathrm b$; 3 | $\mathrm c$ | $\mathrm a{:}\,1/4$, $\mathrm b{:}\,1/2$, $\mathrm c{:}\,1$ | $\mathrm a$ | $\mathrm b$, $\mathrm c$; 4 | $\mathrm b$ | $\mathrm b{:}\,5/4$, $\mathrm c{:}\,1/2$ | — | $\mathrm b$, $\mathrm c$; 5 | $\mathrm d$ | $\mathrm b{:}\,5/8$, $\mathrm c{:}\,1/4$, $\mathrm d{:}\,1$ | $\mathrm c$ | $\mathrm b$, $\mathrm d$; 6 | $\mathrm a$ | $\mathrm b{:}\,5/16$, $\mathrm d{:}\,1/2$, $\mathrm a{:}\,1$ | $\mathrm b$ | $\mathrm d$, $\mathrm a$; 7–13 | $\mathrm{c,d,a,b,d,c,a}$ | $x_{r-2}{:}\,1/4$, $x_{r-1}{:}\,1/2$, $x_r{:}\,1$ | $x_{r-2}$ | $x_{r-1}$, $x_r$; 14 | $\mathrm a$ | $\mathrm c{:}\,1/4$, $\mathrm a{:}\,3/2$ | $\mathrm c$ | $\mathrm a$; 15 | $\mathrm b$ | $\mathrm a{:}\,3/4$, $\mathrm b{:}\,1$ | — | $\mathrm a$, $\mathrm b$
  - "**Câu hỏi:** $r=14$, $\mathrm a$ có điểm 1. Điểm mới: 1, $3/2$ hay 2?" (một hộp, đứng sẵn)
  - "**Lời giải:** $3/2=1\cdot\frac12+1$."
  - "$r=15$: $\mathrm a{:}\,3/4<0{,}768$, $\mathrm b{:}\,1<1{,}032$; giữ nhiều nhất 2."
- **Fragment** (12 lượt; ô bị xóa viền đậm): lượt 1 hiện hàng 1–2; lượt 2–4 hiện hàng 3 theo ba bước: *nhân suy giảm* ($\mathrm a{:}\,1/4$, $\mathrm b{:}\,1/2$), *cộng điểm* ($\mathrm c{:}\,1$), *xóa dưới ngưỡng* ($\mathrm a$); lượt 5–8 hiện hàng 4, 5, 6, 7–13; lượt 9–11 hiện hàng 14 theo ba bước: *nhân suy giảm* ($\mathrm a{:}\,1/2$, $\mathrm c{:}\,1/4$), *cộng điểm* ($\mathrm a{:}\,3/2$) cùng dòng "Lời giải:", *xóa dưới ngưỡng* ($\mathrm c$); lượt 12 hiện hàng 15 và dòng "Cuối dòng: …". Hộp câu hỏi đứng sẵn.
- **Ghi chú diễn giả:** cuối dòng giữ $\mathrm a{:}\,3/4$ và $\mathrm b{:}\,1$, so với điểm thật $0{,}768$ và $1{,}032$. Hàng 7–13: mỗi bước, phần tử trước có điểm $1/2$, phần tử cũ hơn xuống $1/4$ và bị xóa, phần tử vừa đến có điểm 1; thuật toán giữ nhiều nhất 2 điểm, dưới cận $1/(c\theta)=4$. Điểm của $\mathrm a$ bị xóa sau $r=3$, 8, 11, rồi tạo lại bằng 1; $3/4=2^{-2}+2^{-1}$ chỉ còn phần của vị trí 13, 14. Phương án sai của câu hỏi: 1, coi điểm cũ bị xóa rồi tạo lại; 2, quên *nhân suy giảm*. Hàng 7–13 xóa $\mathrm a$ ở $r=8$ và $r=11$. Nguồn: ghi chú Ví dụ 09.15, lời giải câu hỏi tự kiểm tra 2 của §5.
- **Quyết định:** thêm; gộp hàng 1 và 2 để bảng ≤ 8 hàng (NT-DSFA-7); vòng 2: hàng 7–13 viết theo $x_{r-2}$, $x_{r-1}$, $x_r$ (phần tử bị xóa ở mỗi $r$ từ 7 tới 13 đúng là $x_{r-2}$; $\mathrm a$ bị xóa ở $r=8$, 11); hàng 14 chia ba lượt như hàng 3; ngoại lệ NT33 có chủ ý: "Lời giải:" hiện cùng bước *cộng điểm* của hàng 14, sau đó còn hàng 15.
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-06` — Tính đúng: số điểm được giữ

- **Mạch / bước:** mạch 5; đánh giá của cải tiến (Định lý 09.39).
- **Mục đích:** chứng minh điểm được giữ không vượt điểm thật, rồi đếm.
- **Việc của sinh viên:** với $c=10^{-6}$, $\theta=1/10$: cận bao nhiêu, bằng mấy phần trăm của $10^8$ sản phẩm? (lời giải: $10^7$, 10%; ngưỡng thấp thì tốn bộ nhớ hơn)
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Định lý 09.39, chứng minh, đoạn sau.
- **Mặt trang:**
  - "**Định lý.** (a) $\widehat D_r(u)\le D_r(u)$; (b) dưới $1/(c\theta)$ điểm được giữ."
  - "**Bất biến:** điểm giữ $\le$ điểm thật: nhân, cộng như truy hồi; tạo mới bằng $1\le D_r(u)$."
  - công thức hiển thị $\Lambda\,\theta\le\underbrace{\displaystyle\sum_{\widehat D_r(u)\ge\theta}\widehat D_r(u)}_{(1)}\le\underbrace{\sum_{u\in\mathcal U}D_r(u)}_{(2)}<\frac1c$
  - "(1) $\Lambda$ điểm, mỗi điểm $\ge\theta$ · (2) cả điểm không giữ." (`.formula-legend`)
  - "$c=1/2$, $\theta=1/2$: cận 4, chạy tay giữ 2; $c=10^{-6}$: dưới $2\cdot10^6$ điểm."
- **Ghi chú diễn giả:** (a) quy nạp: *nhân suy giảm* và *cộng điểm* theo đúng truy hồi, điểm mới tạo bằng 1. Nếu $u$ đã được theo dõi, $\widehat D_r(u)=(1-c)\widehat D_{r-1}(u)+\mathbf 1[x_r=u]\le(1-c)D_{r-1}(u)+\mathbf 1[x_r=u]=D_r(u)$; nếu $u$ tạo ở bước $r$, $\widehat D_r(u)=1\le D_r(u)$; *xóa dưới ngưỡng* không đổi các điểm còn lại. (b): tổng các điểm thật nhỏ hơn $1/c$ theo Mệnh đề 09.37(c). Với $10^8$ sản phẩm, $2\cdot10^6$ là dưới 2%. Bỏ *nhân suy giảm*: điểm thành tần suất, dòng gồm $r$ phần tử phân biệt giữ $r$ điểm. Câu hỏi tự kiểm tra của ghi chú: trọng số $w_r$ tùy ý thay cho 1 làm hỏng bước đếm, vì tổng không còn bị chặn bởi $1/c$. Trong thực hành, nhân Linux tính tải trung bình bằng truy hồi `a1 = a0 * e + a * (1 - e)`, với `e` là $1-c$ (Nhận xét 09.40, `kernel/sched/loadavg.c`). Nguồn: ghi chú Định lý 09.39, Nhận xét 09.40.
- **Quyết định:** thêm; chi phí mỗi phần tử $O(\Lambda)$ ở mặt trang `s05-04`; bất biến thay dòng "Trực quan." (phản hồi vòng 1). Vòng 2: dòng bất biến nêu lý do của (a) (giữ từ trước: cùng truy hồi; tạo mới: $1\le D_r(u)$); dòng số nối cận 4 với chạy tay giữ 2; dòng "Diễn giải:" bỏ (ý "báo thì đúng, có thể sót" ở dòng cuối `s05-05` và bảng `s06-04`); $2\cdot10^6$ là dưới 2% của $10^8$ sản phẩm (ghi chú diễn giả).
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

#### `lec09-s05-07` — Bài tập: ngưỡng $1/4$

- **Mạch / bước:** mạch 5; bước 10, bài tập cuối mạch (Bài tập 09.6).
- **Mục đích:** chạy thuật toán với ngưỡng thấp hơn; điểm bằng ngưỡng được giữ.
- **Việc của sinh viên:** làm tại lớp.
- **Loại NT30:** không thuộc năm loại.
- **Nguồn:** ghi chú Bài tập 09.6.
- **Mặt trang:**
  - "**Câu hỏi:** $c=1/2$, $\theta=1/4$, dòng $\mathrm a,\mathrm b,\mathrm c,\mathrm b,\mathrm d$. Điểm được giữ sau mỗi bước?" (một hộp)
  - "**Lời giải:**"
  - bảng `r | điểm giữ | xóa`: 1–2 | $\mathrm a{:}\,1/2$, $\mathrm b{:}\,1$ | —; 3 | $\mathrm a{:}\,1/4$, $\mathrm b{:}\,1/2$, $\mathrm c{:}\,1$ | —; 4 | $\mathrm b{:}\,5/4$, $\mathrm c{:}\,1/2$ | $\mathrm a{:}\,1/8$; 5 | $\mathrm b{:}\,5/8$, $\mathrm c{:}\,1/4$, $\mathrm d{:}\,1$ | —
  - trình bày: hai ô bằng ngưỡng ($\mathrm a{:}\,1/4$ ở $r=3$, $\mathrm c{:}\,1/4$ ở $r=5$) viền đậm
  - "Kiểm tra: 3 điểm, dưới $1/(c\theta)=8$; điểm bằng $\theta$ được giữ."
- **Ghi chú diễn giả:** đủ các bước: $r=1$: $\mathrm a{:}\,1$; $r=2$: $\mathrm a{:}\,1/2$, $\mathrm b{:}\,1$; $r=3$: $\mathrm a{:}\,1/4$, $\mathrm b{:}\,1/2$, $\mathrm c{:}\,1$; $r=4$: $\mathrm a{:}\,1/8$ bị xóa, $\mathrm b{:}\,5/4$, $\mathrm c{:}\,1/2$; $r=5$ như trên mặt trang. Kiểm tra: tổng $15/8<2=1/c$; 3 điểm, dưới cận $1/(c\theta)=8$. Nguồn: ghi chú Bài tập 09.6.
- **Quyết định:** thêm.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-06`. **Mục tiêu:** 6.

### Mạch 6 — Tổng kết (`#/6`, 7 trang, 8 phút)

Khung NT15, thứ tự sau phản hồi vòng 1: vấn đề trung tâm có số, câu hỏi tổng hợp có lời giải trên mặt trang, hai bảng thuật toán, bảng giả thiết (cũng là câu hỏi tự kiểm tra), tài liệu và bài tập về nhà. Vòng 2: H18 khép đủ ba yêu cầu của `s01-05`; mỗi hàng của hai bảng thuật toán có hình nhỏ H20 của trang chạy tay, cột "Cách chạy" và "Vì sao đúng", để sinh viên kể lại từng thuật toán từ bảng. Không khái niệm mới. Ví dụ tính tay của mạch: câu hỏi tổng hợp `s06-02` (câu hỏi ôn 2 của ghi chú).

#### `lec09-s06-00` — Tổng kết

- **Vị trí:** điểm vào mạch 6, `section.strand-title`, `id="mach-6"`.
- **Mặt trang:**
  - số "6."; tên mạch
  - lead: "Mỗi đại lượng một cấu trúc, mỗi bảo đảm một giả thiết không được bỏ." (16 âm tiết)
  - keys: "năm cấu trúc · giả thiết · bộ nhớ"
- **Ghi chú diễn giả:** kế thừa: năm cấu trúc của mạch 2–5 cùng bảo đảm và chi phí. Nhiệm vụ: đặt chúng cạnh nhau theo đại lượng cần đếm, nêu giả thiết của từng bảo đảm, trả lời câu hỏi trung tâm bằng số. Đầu ra: cách chọn cấu trúc cho một yêu cầu mới. Nguồn: ghi chú, Tóm tắt chương.
- **Số đếm:** không tính. **note-topic-id:** `lec-09-topic-09`. **Mục tiêu:** 1.

#### `lec09-s06-01` — Vấn đề trung tâm

- **Mạch / bước:** mạch 6; trả lời câu hỏi trung tâm có điều kiện (NT15), đứng trước các bảng (phản hồi vòng 1).
- **Mục đích:** trả lời ba yêu cầu của `s01-05` bằng số của bài, trên một thang chung.
- **Việc của sinh viên:** đọc trên hình cấu trúc, bộ nhớ, bảo đảm của mỗi yêu cầu; so với ba hàng của bảng giá ở trang vấn đề trung tâm của mạch 1.
- **Loại NT30:** so sánh: hình H18.
- **Nguồn:** ghi chú đoạn mở, Hệ quả 09.16, Bài tập 09.4, Định lý 09.27, Mệnh đề 09.33, Định lý 09.34.
- **Mặt trang:**
  - "IP hỏi sau: Count-Min $14\,000$ ô; thừa quá 0,1% số yêu cầu: xác suất $\le0{,}01$."
  - "**Giả thiết:** FM: băm lý tưởng."
  - "Nhỏ hơn đếm đúng hơn 469 nghìn lần." (khẳng định của hình)
- **Hình:** `bo-nho-slide.svg` (H18); hai khung xếp dọc theo yêu cầu, chung một trục log theo bit (vạch $10^2$ … $10^{10}$); khung trên "IPv4 khác nhau": thanh viền đậm "FM, 21 hàm: 147 bit", thanh nền nhạt "đếm đúng: 2^32 bit" và nhãn đơn vị "= 512 MiB", ngoặc "≈ 29 triệu lần", nhãn bảo đảm "lệch > 8 lần: ≤ 0,0029"; khung dưới "một IP, 10^9 cuối": thanh "DGIM: 2 130 bit", thanh "đếm đúng: 10^9 bit" và nhãn "= 125 MB", ngoặc "≈ 469 nghìn lần", nhãn "sai ≤ 50%: chắc chắn" (mỗi khung 6 nhãn kể cả tên khung; hai nhãn đơn vị khớp bảng giá `s01-05`; nhãn đặt ở đầu thanh, mỗi nhãn một $x$ khác).
- **Ghi chú diễn giả:** điều kiện của từng câu trả lời: 147 bit là 21 hàm băm độc lập theo mô hình băm lý tưởng, $L=64$, $\lambda=8$, mỗi hàm 7 bit; $2\,130$ bit (khoảng 266 byte) là DGIM với $N=10^9$ cho một URL, bảo đảm tất định. Lời giải chính xác: véc-tơ $2^{32}$ bit (512 MiB) và $10^9$ bit cuối (125 MB). Tỷ lệ: $2^{32}/147\approx2{,}9\cdot10^7$; $10^9/2\,130\approx469\,484$, nên "hơn 469 nghìn". Count-Min với $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$: $m=2\,000$, $t=7$ (Bài tập 09.4); thừa quá $\varepsilon r/\kappa=0{,}001\,r$ với xác suất không quá $0{,}01$, chắc chắn không thấp; lời giải chính xác giữ $d$ bộ đếm. Mỗi URL một DGIM: $10^8$ URL tốn 26,6 GB, lý do của mạch 5. Nguồn: ghi chú Hệ quả 09.16, Bài tập 09.4, Mệnh đề 09.33.
- **Quyết định:** sửa ở vòng 2: đủ ba yêu cầu của `s01-05` (Count-Min ở dòng chữ, không có thanh vì giá theo bit của bộ đếm không có trong ghi chú); tên cấu trúc, số và bảo đảm thành nhãn trên thanh của H18 (hai khung, mỗi khung ≤ 7 nhãn); giả thiết của cận $0{,}0029$ lên mặt trang; câu khẳng định sửa số ($469\,484<470\,000$).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-09`. **Mục tiêu:** 1.

#### `lec09-s06-02` — Câu hỏi tổng hợp: chọn thuật toán cho ba yêu cầu

- **Mạch / bước:** mạch 6; câu hỏi tổng hợp có lời giải trên mặt trang (bài học Bài 02–04), fragment theo hàng (NT-DSFA-16 c); đứng trước các bảng để sinh viên tự nhớ lại.
- **Mục đích:** chọn cấu trúc theo đại lượng cần đếm và phạm vi.
- **Việc của sinh viên:** điền cột "Đếm gì" và "Thuật toán" trước khi bấm.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú, câu hỏi ôn cuối chương 2 và lời giải; Tóm tắt chương (bảng thuật toán). Câu hỏi của mạch (NT33), không gắn số bài tập.
- **Mặt trang:**
  - "**Câu hỏi:** Flajolet–Martin, AMS, Count-Min, DGIM hay phần tử phổ biến?" (một hộp)
  - bảng `Yêu cầu | Đếm gì | Chọn`: IPv4 khác nhau | $F_0$, toàn dòng | Flajolet–Martin; lượt một IP, hỏi sau | $f_u$, toàn dòng | Count-Min; như trên, $10^9$ lượt cuối | $y_k$ của dòng bit “IP này” | DGIM
- **Fragment:** cột "Yêu cầu" đứng sẵn; mỗi hàng một lượt hiện hai ô "Đếm gì", "Thuật toán" (ba lượt).
- **Ghi chú diễn giả:** một trang web cần ba số: số địa chỉ IP khác nhau trong một tháng; số lần một địa chỉ cho trước gửi yêu cầu; số yêu cầu của địa chỉ đó trong $10^9$ yêu cầu gần nhất. (a) là $F_0$ trên toàn dòng, các ngày gộp bằng max; (b) là $f_u$ trên toàn dòng, ước lượng không bao giờ thấp; (c) là $y_k$ của dòng bit “yêu cầu là của địa chỉ này”, DGIM chạy trên dòng bit đó, bảo đảm tất định. Phương án sai thường gặp: AMS cho (b), nhầm $F_2$ với tần suất của một phần tử; Count-Min cho (c), quên rằng Count-Min đếm trên cả dòng. Nguồn: ghi chú câu hỏi ôn cuối chương 2.
- **Quyết định:** thêm; lời giải thành bảng hiện theo hàng, cột "Đếm gì" nêu lý do (phản hồi vòng 1); vòng 2: ô (c) nêu dòng bit “yêu cầu của IP này”, bước biến yêu cầu thành bit của lời giải ghi chú; (b) bỏ "cho trước" (ghi chú câu hỏi ôn 2 ghi "cho trước", Count-Min cần khi IP được hỏi sau; đề xuất sửa ghi chú ở mục 13).
- **Số đếm:** đo ở mục 10 (trần 40: trang hộp câu hỏi; tiêu đề "Câu hỏi tổng hợp: …" để `deck_lint.py` không áp trần 60 của "Tổng kết…"). **note-topic-id:** `lec-09-topic-09`. **Mục tiêu:** 1.

#### `lec09-s06-03` — Tổng kết: đếm trên toàn dòng

- **Mạch / bước:** mạch 6; bảng thuật toán trên toàn dòng (NT15, bài học Bài 02–04).
- **Mục đích:** mỗi hàng kể lại một thuật toán: cấu trúc giữ gì và trả gì (hình nhỏ của trang chạy tay), vì sao đúng, bảo đảm với số của bài.
- **Việc của sinh viên:** kể lại từng hàng từ hình nhỏ trước khi đọc chữ; chỉ phần nào của mỗi bảo đảm là chắc chắn.
- **Loại NT30:** so sánh: bảng có hình nhỏ (H20) ở cột "Cách chạy".
- **Nguồn:** ghi chú bảng cuối Tóm tắt chương; Mệnh đề 09.10, Bổ đề 09.8, Hệ quả 09.16, Định lý 09.19, Bổ đề 09.25, Định lý 09.27.
- **Mặt trang:**
  - bảng `Thuật toán | Cách chạy | Vì sao đúng | Bảo đảm`: Flajolet–Martin ($F_0$) | băm, giữ đuôi dài nhất $R$; 21 hàm: trung vị | lặp không đổi $R$; đuôi $\ell$: khoảng $2^\ell$ phần tử | lệch quá 8 lần: $\le0{,}0029$; AMS ($F_2$) | vị trí đều, đếm tiếp; trả độ dài × $(2v-1)$ | $u$ góp $1+3+\cdots=f_u^2$ | không chệch; Count-Min ($f_u$) | cộng ô mỗi hàng; trả ô nhỏ nhất | ô: $f_u$ + va chạm; 7 hàng lớn: $\le2^{-7}$ | không thấp; thừa quá 0,1% độ dài: $\le0{,}01$
- **Hình:** năm hình nhỏ H20 (mục 5), mỗi hình đứng đầu một ô của cột "Cách chạy" (không chữ kèm), `role="img"` và `alt` kể bước của thuật toán; ba hình ở trang này: `tk-fm.svg` (nhãn "h(c)" trái chuỗi `11100`, "R = 2"), `tk-ams.svg` (15 ô không chữ, chỉ ô 6, 9, 13, 14 nền `term-b`, để nhãn đạt 16 px; nhãn "v = 4", "15·7 = 105"), `tk-cm.svg`.
- **Ghi chú diễn giả:** cả ba đếm trên toàn dòng. Flajolet–Martin là thuật toán chính của bài toán $F_0$, trung vị của 21 hàm là cải tiến, 147 bit; AMS ($F_2$) và Count-Min ($f_u$) là hai thuật toán phụ, $s$ cặp (phần tử, bộ đếm) và $14\,000$ bộ đếm. Thời gian mỗi phần tử: Flajolet–Martin $q$ phép băm; AMS tối đa $2s$ phép so; Count-Min $t$ phép băm và cộng. Bảo đảm xác suất lấy theo phép chọn hàm băm hay vị trí, không theo dòng. Các cận không dùng để so hai cấu trúc với nhau: mỗi cấu trúc đếm một đại lượng khác. Nguồn: ghi chú Tóm tắt chương.
- **Quyết định:** thêm; vòng 1: bảng năm hàng cũ tách theo phạm vi thành hai trang; vòng 2: cột "Cách chạy" có hình nhỏ của trang chạy tay và cột "Vì sao đúng" thay cột "Ý tưởng" (nhãn gợi nhớ không đủ để dựng lại thuật toán); bộ nhớ chuyển lên H18 ở `s06-01` và ghi chú diễn giả để giữ ≤ 60; tiêu đề khớp `CAP60_TITLE`, nên trần vẫn 60 dù có hình.
- **Số đếm:** đo ở mục 10 (trần 60, có hình). **note-topic-id:** `lec-09-topic-09`. **Mục tiêu:** 1–4.

#### `lec09-s06-04` — Tổng kết: đếm trong cửa sổ

- **Mạch / bước:** mạch 6; bảng thuật toán trong cửa sổ (NT15).
- **Mục đích:** kể lại DGIM và phần tử phổ biến: giữ gì, trả gì (hình nhỏ), vì sao đúng, bảo đảm với số của bài.
- **Việc của sinh viên:** kể lại hai hàng từ hình nhỏ; nêu vì sao phần tử phổ biến có thể sót (lời giải ở ô "Bảo đảm").
- **Loại NT30:** so sánh: bảng có hình nhỏ (H20) ở cột "Cách chạy".
- **Nguồn:** ghi chú bảng cuối Tóm tắt chương; Thuật toán 09.31, Mệnh đề 09.33, Định lý 09.34, Mệnh đề 09.37, Định lý 09.39, Ví dụ 09.15.
- **Mặt trang:**
  - bảng `Thuật toán | Cách chạy | Vì sao đúng | Bảo đảm`: DGIM ($y_k$) | gộp hai thùng cũ nhất khi ba thùng một cỡ; trả $T+\lvert b^*\rvert/2$, $T$: thùng mới hơn | mới hơn đủ mọi cỡ nhỏ hơn: phần đoán $\le$ nửa đáp số | sai $\le50\%$, chắc chắn; phần tử phổ biến | nhân điểm với $1-c$, cộng 1, xóa dưới ngưỡng $\theta$ | tổng $<1/c$: dưới $1/(c\theta)$ điểm | không thừa; xóa rồi tạo lại: sót, $3/4<0{,}768$
- **Hình:** hai hình nhỏ H20 ở cột "Cách chạy": `tk-dgim.svg` (trạng thái H14, $k=10$; nhãn "T = 4", "+ 4/2"), `tk-pho-bien.svg` (số hàng 3 của `s05-05`: $\mathrm a{:}\,1/4$ dưới vạch $\theta=1/2$; nhãn "× (1 − c)", "xóa").
- **Ghi chú diễn giả:** DGIM là thuật toán chính của bài toán cửa sổ, 60 thùng cho $N=10^9$; phần tử phổ biến là cải tiến khi biên cứng không hợp: một bảng cho mọi sản phẩm thay cho một DGIM mỗi sản phẩm (26,6 GB), với $c=10^{-6}$, $\theta=1/2$ giữ dưới $2\cdot10^6$ điểm. Thời gian: DGIM khấu hao một lượt gộp mỗi bit 1; phần tử phổ biến tỷ lệ với số điểm đang giữ. Bảo đảm tất định đúng cho mọi dòng; phần tử phổ biến chắc chắn về bộ nhớ và về chiều điểm, nhưng điểm bị xóa rồi tạo lại mất phần cũ: $\mathrm a$ giữ $3/4$, điểm thật $0{,}768$ ở trang chạy tay của mạch 5. Nguồn: ghi chú Tóm tắt chương, Ví dụ 09.15.
- **Quyết định:** thêm; dùng chỗ của trang tự kiểm tra cũ (gộp vào `s06-05`); vòng 2: như `s06-03`, ô "Bảo đảm" của phần tử phổ biến trả lời việc của sinh viên.
- **Số đếm:** đo ở mục 10 (trần 60, có hình). **note-topic-id:** `lec-09-topic-09`. **Mục tiêu:** 5, 6.

#### `lec09-s06-05` — Tổng kết: giả thiết không được bỏ

- **Mạch / bước:** mạch 6; bảng kết quả và giả thiết (NT15), đồng thời là câu hỏi tự kiểm tra: cột "Bỏ đi thì" hiện theo hàng.
- **Mục đích:** mỗi kết quả một giả thiết mà bỏ đi thì kết quả sai, với phản ví dụ đã gặp.
- **Việc của sinh viên:** đoán cột "Bỏ đi thì" trước mỗi lượt.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú §2.2 (sau Mệnh đề 09.10), Bổ đề 09.15, Định lý 09.19, 09.27, 09.34, 09.39; câu hỏi tự kiểm tra của §3, §4, §5; Tóm tắt chương.
- **Mặt trang:**
  - bảng `Giả thiết | Bỏ đi`: Flajolet–Martin: $h$ cố định | băm lại: $R$ theo độ dài; trung vị: ước lượng độc lập | trùng: sai không giảm; AMS: vị trí đều | 5 vị trí đầu: kỳ vọng 93, thật 59; Count-Min: hàng độc lập | chung hàm băm: thêm hàng vô ích; DGIM: đủ cỡ, không giảm | thùng 8 cạnh 1: đoán $1+8/2=5$, thật 2; phổ biến: mỗi lượt cộng 1 | tổng không chặn
- **Fragment:** cột "Giả thiết" đứng sẵn; mỗi hàng một lượt hiện ô "Bỏ đi thì" (sáu lượt).
- **Ghi chú diễn giả:** Flajolet–Martin: nếu mỗi lần gọi $h$ cho một chuỗi mới, một phần tử lặp $10^6$ lần có $10^6$ cơ hội cho đuôi dài, nên $R$ đo độ dài dòng thay cho $d$; phía cao và thấp của ngưỡng hai phía còn cần băm lý tưởng. Trung vị: mọi ước lượng bằng nhau thì trung vị không giảm sai; Bổ đề 09.15 còn cần $G$ là một khoảng. AMS: vị trí chọn trong 5 phần tử đầu cho kỳ vọng 93 thay cho 59. Count-Min: mọi hàng dùng chung $h_1$ thì các hàng cho cùng ô, xác suất thừa nhiều không giảm theo $t$; hàng 2 dùng lại $h_1$ cho ước lượng $\mathrm d$ bằng 8; tính chất không thấp còn cần mỗi phần tử cộng 1. DGIM: quy tắc 4 (mỗi cỡ từ 1 tới lớn nhất có một hay hai thùng) và quy tắc 6 (về quá khứ cỡ không giảm); thùng cỡ 8 cạnh thùng cỡ 1 cho $\widehat y_k=5$ khi $y_k=2$. Phần tử phổ biến: bước đếm dùng Mệnh đề 09.37(c), mỗi vị trí góp đúng 1 vào tổng điểm; trọng số lớn tùy ý làm tổng không bị chặn bởi $1/c$. Lời giải chính xác (hàng ngoài bảng): tất định và luôn đúng thì cần $\lvert\mathcal U\rvert$ bit và $N$ bit (Mệnh đề 09.5, 09.29), lý do của `s06-01`. Nguồn: ghi chú §2–§5, Tình huống 09.2.
- **Quyết định:** thêm; cột công thức thay bằng cột "Bỏ đi thì" hiện dần; trang tự kiểm tra cũ gộp vào đây (câu 2, 3 trùng hai hàng), câu 1 thành câu hỏi ôn ở `s06-06` (phản hồi vòng 1); vòng 2: mỗi ô "Bỏ đi thì" có đủ số của phản ví dụ (kỳ vọng 93 so với 59; thùng 8 cạnh thùng 1); bảo đảm bị hỏng đọc ở hai bảng tổng kết; cột thứ ba "Bảo đảm" không thêm vì vượt trần 60.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-09`. **Mục tiêu:** 1–6.

#### `lec09-s06-06` — Tài liệu tham khảo

- **Mạch / bước:** mạch 6; tài liệu, bài tập về nhà, liên kết ghi chú (NT15).
- **Mặt trang:**
  - "Leskovec, Rajaraman, Ullman (2020), *Mining of Massive Datasets*, Chương 4, http://www.mmds.org."
  - "Ullman (2017), CS246; Musco (2021), CS514."
  - "Flajolet, Martin (1985); Cormode, Muthukrishnan (2005)."
  - "Về nhà: câu 1 của câu hỏi ôn cuối chương; 09.1, 09.3, 09.10, 09.13, 09.14, 09.16–09.21."
  - "Bài 10: nén khôi phục đúng từng bit."
  - hai liên kết "Ghi chú bài giảng · Bài tập": `material-viewer.html?doc=materials/lec-09/lecture-note.md&deck=lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` và `material-viewer.html?doc=materials/lec-09/exercises.md&deck=lecture-09-dong-du-lieu-dem-momen-va-cua-so.html`
- **Ghi chú diễn giả:** đủ tài liệu: MMDS ấn bản 3, Chương 4, §4.4–4.7 (sườn, ví dụ, bài tập của bài); Stanford CS246 2017 *Mining Data Streams* phần 1, 2 (bài toán URL, cận 50%, số đỉnh lân cận); UMass CS514 bài 8, 10 (mẹo trung vị, Count-Min); Blum, Hopcroft, Kannan *Foundations of Data Science* §6.2; Flajolet–Martin 1985; HyperLogLog (Flajolet và cộng sự 2007; Heule, Nunkesser, Hall 2013); Cormode–Muthukrishnan 2005; CLRS ấn bản 4 §2.1, Chương 16. Ứng dụng: Redis *HyperLogLog*, *Count-min sketch*; BigQuery *HyperLogLog++ functions*; Spark SQL *Aggregate functions*; Flink *Windows*; Linux `kernel/sched/loadavg.c` (đọc ngày 2026-12-23). Bài tập theo mục (bảng `Mục | Bài tập`): §1 | 09.1, 09.7, 09.15; §2 | 09.2, 09.8, 09.14, 09.17; §3.1 | 09.3, 09.16, 09.18; §3.2 | 09.9, 09.10, 09.19; §3.3 | 09.4, 09.20; §4 | 09.5, 09.11, 09.12, 09.13, 09.21; §5 | 09.6. Bài 10 đổi yêu cầu: dữ liệu phải khôi phục đúng từng bit, không còn đếm gần đúng. Nguồn: ghi chú, Hướng dẫn đọc thêm và tài liệu tham khảo; `exercises.md`, bảng mục tiêu; `sources/source.md`, bảng bài toán của Bài 10.
- **Quyết định:** thêm; ghi công MMDS ở bìa và ở đây; vòng 2: bài về nhà ghi thẳng danh sách (09.1–09.6 trừ 09.2, 09.4, 09.5, 09.6 cuối mạch; 09.7–09.21 trừ sáu bài của mạch 7).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-11`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 14 trang, 60 phút)

Sáu bài của `exercises.md`, mỗi bài một trang đề và một trang lời giải cùng tiêu đề, riêng 09.15 hai trang lời giải (BT-DSFA-11): 09.7 (MMDS bài 4.5.1, §4.5.6, tr. 149), 09.15 (bài 4.5.2, §4.5.6, tr. 150), 09.8 (bài 4.4.1, §4.4.5, tr. 145), 09.9 (bài 4.5.3, §4.5.6, tr. 150), 09.11 (bài 4.6.1, §4.6.8, tr. 157), 09.12 (bài 4.6.3, §4.6.8, tr. 157). Thứ tự theo mạch 1 → 2 → 3 → 4. Lời giải khớp `exercises.md` (đã tính lại, mục 9). **Quyết định** (vòng 2): sợi chỉ chung của mạch là "đáp số đúng, rồi ước lượng của cấu trúc, rồi so"; mục tiêu 4 (Count-Min) và 6 (phần tử phổ biến) có bài luyện cuối mạch 3, 5 (Bài tập 09.4, 09.6), recitation giữ sáu bài MMDS §4.4–4.6 vì MMDS không có bài Count-Min; đổi 09.12 lấy 09.20 (Count-Min với các hàm hằng, BHK) là đổi lựa chọn bài, chờ tác giả (mục 20). Ghi chú diễn giả của trang đề nêu số bài MMDS, mục và trang; trang lời giải nêu bước kiểm tra lại của `exercises.md`.

#### `lec09-s07-00` — Bài tập trên lớp

- **Vị trí:** điểm vào mạch 7, `section.strand-title`, `id="mach-7"`.
- **Mặt trang:**
  - số "7."; tên mạch
  - lead: "Tính đáp số đúng, rồi chạy tay Flajolet–Martin, AMS, DGIM và so." (16 âm tiết)
- **Ghi chú diễn giả:** sáu bài theo thứ tự mạch: mômen (mạch 1), cận của $F_2$ theo $d$ và $r$ (mạch 1), độ dài đuôi dưới ba hàm băm (mạch 2), biến AMS (mạch 3), truy vấn và cập nhật DGIM (mạch 4). Mỗi bài: đề, sinh viên làm, rồi lời giải. Bài và listing: 09.7, 09.15 dùng Định nghĩa 09.1; 09.8 dùng ĐỘ-DÀI-ĐUÔI, CẬP-NHẬT-FM; 09.9 dùng AMS-BIẾT-ĐỘ-DÀI; 09.11 dùng TRUY-VẤN-DGIM; 09.12 dùng CẬP-NHẬT-DGIM. Nguồn: `exercises.md`; MMDS §4.4.5, §4.5.6, §4.6.8.
- **Số đếm:** không tính. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 1, 2, 3, 5.

#### `lec09-s07-01` — Bài tập: mômen của một dòng

- **Nguồn:** Bài tập 09.7 (MMDS bài 4.5.1, §4.5.6, tr. 149).
- **Mặt trang:**
  - "**Nhắc lại:** $f_u$: số lần $u$ xuất hiện; $F_p=\sum_uf_u^{\,p}$."
  - "**Câu hỏi (Bài tập 09.7):** dòng $3,1,4,1,3,4,2,1,2$. Tính (a) số bất ngờ $F_2$; (b) mômen bậc ba $F_3$." (một hộp)
- **Ghi chú diễn giả:** MMDS bài 4.5.1, §4.5.6, trang 149. Gợi ý: lập bảng tần suất của bốn phần tử. Nguồn: `exercises.md` Bài tập 09.7.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 1.

#### `lec09-s07-02` — Bài tập: mômen của một dòng

- **Nguồn:** lời giải Bài tập 09.7.
- **Mặt trang:**
  - bảng `Phần tử | 1 | 2 | 3 | 4`: $f_u$ | 3 | 2 | 2 | 2
  - "**Lời giải:**"
  - công thức hiển thị $F_2=3^2+3\cdot2^2=21,\qquad F_3=3^3+3\cdot2^3=51$
  - "Kiểm tra: cặp có thứ tự $(i,i')$ cùng phần tử:"
  - công thức hiển thị $\underbrace{9}_{i=i'}+\underbrace{6+3\cdot2}_{i\ne i'}=21$
  - "Phần tử 1 góp $9/21$ của $F_2$, $27/51$ của $F_3$: bậc cao nhấn phần tử lặp."
- **Ghi chú diễn giả:** vị trí của 1, 2, 3, 4: $\{2,4,8\}$, $\{7,9\}$, $\{1,5\}$, $\{3,6\}$. Kiểm tra: $F_2=\sum_uf_u^2$ đếm mọi cặp vị trí $(i,i')$, tính cả thứ tự, mang cùng một phần tử; 9 cặp $(i,i)$, một cho mỗi vị trí; phần tử 1 cho $2\binom32=6$ cặp $i\ne i'$, mỗi phần tử còn lại 2 cặp. Tương tự $f^3=f+6\binom f2+6\binom f3$ cho $F_3=9+36+6=51$. Nguồn: `exercises.md` lời giải Bài tập 09.7.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 1.

#### `lec09-s07-03` — Bài tập: $F_2$ nhỏ nhất và lớn nhất

- **Nguồn:** Bài tập 09.15 (MMDS bài 4.5.2, §4.5.6, tr. 150).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 09.15):** dòng $r$ phần tử, $d$ phân biệt, $d\in\{1,\ldots,r\}$." (một hộp)
  - danh sách: "(a) $F_2$ lớn nhất theo $d$, $r$;" "(b) nhỏ nhất;" "(c) áp với $(r,d)=(100,11)$ và $(15,4)$."
- **Ghi chú diễn giả:** MMDS bài 4.5.2, §4.5.6, trang 150. Gợi ý: so $F_2$ trước và sau khi một lần xuất hiện của $u$ đổi thành $u'$. Liên hệ: hai dòng một trăm phần tử của mạch 1. Nguồn: `exercises.md` Bài tập 09.15.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 1.

#### `lec09-s07-04` — Bài tập: $F_2$ nhỏ nhất và lớn nhất

- **Nguồn:** lời giải Bài tập 09.15, phép chuyển và câu (a).
- **Mặt trang:**
  - "**Lời giải:** chuyển một lần $u\to u'$:"
  - công thức hiển thị $\Delta F_2=(f_u-1)^2+(f_{u'}+1)^2-f_u^2-f_{u'}^2=2(f_{u'}-f_u)+2$
  - "Dồn về phần tử đông hơn: tăng; san khi hơn ít nhất 2: giảm."
  - "(a) dồn $r-d$ lần lặp vào một phần tử:"
  - công thức hiển thị $F_2^{\max}=\underbrace{(r-d+1)^2}_{(1)}+\underbrace{(d-1)}_{(2)}$
  - "(1) phần tử đông · (2) mỗi phần tử khác 1 lần." (`.formula-legend`)
- **Ghi chú diễn giả:** gợi ý khi lớp chưa có hướng: so $F_2$ trước và sau khi một lần xuất hiện của $u$ đổi thành $u'$. Phép chuyển giữ $d$ khi $f_u\ge2$. (a): nếu hai phần tử có tần suất từ 2 trở lên, chuyển từ phần tử nhỏ sang phần tử lớn tăng $F_2$ ít nhất 2, mâu thuẫn với cực đại; vậy nhiều nhất một phần tử có tần suất lớn hơn 1, tần suất đó là $r-(d-1)$. Nguồn: `exercises.md` lời giải Bài tập 09.15.
- **Quyết định:** tách lời giải 09.15 thành hai trang (phản hồi vòng 1): trang này phép chuyển và câu (a), trang sau câu (b), (c), kiểm tra; phép chuyển thành công thức hiển thị, công thức có nhãn hạng tử.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 1.

#### `lec09-s07-05` — Bài tập: $F_2$ nhỏ nhất và lớn nhất

- **Nguồn:** lời giải Bài tập 09.15, câu (b), (c) và kiểm tra lại.
- **Mặt trang:**
  - "**Lời giải:** (b) tần suất lệch nhau tối đa 1:"
  - công thức hiển thị $F_2^{\min}=\underbrace{Q'(Q+1)^2}_{(1)}+\underbrace{(d-Q')Q^2}_{(2)},\qquad Q=\lfloor r/d\rfloor,\ Q'=r-Qd$
  - "(1) $Q'$ phần tử, $Q+1$ lần · (2) còn lại, $Q$ lần." (`.formula-legend`)
  - công thức hiển thị $\text{(c)}\quad(100,11):\ F_2^{\max}=8\,110,\ F_2^{\min}=910;\qquad(15,4):\ 147,\ 57$
  - "**Diễn giải:** hai dòng một trăm phần tử là hai cực."
  - "Kiểm tra: $d=1$: $r^2$; $d=r$: $r$."
- **Ghi chú diễn giả:** (b): nếu $f_u\ge f_{u'}+2$, chuyển từ $u$ sang $u'$ giảm $F_2$ ít nhất 2, mâu thuẫn với cực tiểu; phép chia có dư $r=Qd+Q'$. (c): $r=100$, $d=11$: $Q=9$, $Q'=1$, $1\cdot10^2+10\cdot9^2=910$, $90^2+10=8\,110$, khớp hai dòng của mạch 1; $r=15$, $d=4$: $Q=Q'=3$, $3\cdot4^2+3^2=57$, $12^2+3=147$. Kiểm tra: dòng mười lăm phần tử có $F_2=59$, nằm giữa 57 và 147; $d=1$ cho cả hai bằng $r^2$, $d=r$ cho cả hai bằng $r$. Với cùng $r$ và $d$, $F_2$ đi từ khoảng $r^2/d$ tới khoảng $r^2$: nó đo độ lệch của các tần suất mà $F_0$, $F_1$ không thấy. Nguồn: `exercises.md` lời giải Bài tập 09.15.
- **Quyết định:** thêm (phản hồi vòng 1); recitation thành 14 trang, đúng trần; vòng 2: số của (c) vào công thức hiển thị, dòng "Diễn giải:" nối với hai dòng một trăm phần tử của mạch 1 (đều nhất và lệch nhất là hai cực của $F_2$).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 1.

#### `lec09-s07-06` — Bài tập: độ dài đuôi dưới ba hàm băm

- **Nguồn:** Bài tập 09.8 (MMDS bài 4.4.1, §4.4.5, tr. 145).
- **Mặt trang:**
  - "**Nhắc lại:** độ dài đuôi: số bit 0 cuối của $h(x)$ viết 5 bit; $R$: đuôi dài nhất trên dòng."
  - "**Câu hỏi (Bài tập 09.8):** dòng $3,1,4,1,5,9,2,6,5$, giá trị băm 5 bit. Tìm độ dài đuôi và ước lượng $2^R$ của số phần tử phân biệt khi" (một hộp)
  - danh sách: "(a) $h(x)=2x+1\bmod32$;" "(b) $h(x)=3x+7\bmod32$;" "(c) $h(x)=4x\bmod32$."
- **Ghi chú diễn giả:** MMDS bài 4.4.1, §4.4.5, trang 145. Gợi ý: phần tử lặp có cùng giá trị băm, nên chỉ cần bảy phần tử phân biệt. Nguồn: `exercises.md` Bài tập 09.8.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 2.

#### `lec09-s07-07` — Bài tập: độ dài đuôi dưới ba hàm băm

- **Nguồn:** lời giải Bài tập 09.8.
- **Mặt trang:**
  - trình bày: cột theo thứ tự dòng; mỗi ô là giá trị băm · độ dài đuôi; bit 0 cuối nền nhạt, ô đạt $R$ màu `\tA`; hai cột lặp (1 ở vị trí 4, 5 ở vị trí 9) tiêu đề nét đứt, cùng ô với lần đầu
  - bảng `x | 3 | 1 | 4 | 1 | 5 | 9 | 2 | 6 | 5`: (a) | 00111 · 0 | 00011 · 0 | 01001 · 0 | 00011 · 0 | 01011 · 0 | 10011 · 0 | 00101 · 0 | 01101 · 0 | 01011 · 0; (b) | 10000 · 4 | 01010 · 1 | 10011 · 0 | 01010 · 1 | 10110 · 1 | 00010 · 1 | 01101 · 0 | 11001 · 0 | 10110 · 1; (c) | 01100 · 2 | 00100 · 2 | 10000 · 4 | 00100 · 2 | 10100 · 2 | 00100 · 2 | 01000 · 3 | 11000 · 3 | 10100 · 2
  - "**Lời giải:** *đo đuôi* từng giá trị, *giữ đuôi dài nhất*:"
  - công thức hiển thị $R=0,4,4;\qquad2^R=1,16,16;\qquad(d/4,\,4d)=(1{,}75;\,28)$
  - "**Diễn giải:** $d=7$; (a) $2x+1$ luôn lẻ, (c) $4x$ chia hết cho 4: khác băm lý tưởng."
- **Ghi chú diễn giả:** (b) đạt $R=4$ ở phần tử 3, (c) ở phần tử 4. Cột lặp cho cùng giá trị băm và cùng đuôi, nên $R$ không đổi (bất biến của mạch 2). Băm lý tưởng cho khoảng nửa số giá trị đuôi từ 1 trở lên; (a) không cho giá trị nào, (c) cho mọi giá trị đuôi từ 2 trở lên. Ước lượng 1 nằm ngoài $(d/4,4d)$; 16 nằm trong. Bảng ghi độ dài đuôi; giá trị băm 5 bit, chẳng hạn (b) $3\cdot3+7=16=10000_2$, (c) $4\cdot4=16$. Dòng có 7 phần tử phân biệt. Kiểm tra (b): đuôi 5 cần $x\equiv19\pmod{32}$, không phần tử nào thỏa; (c): đuôi 5 cần $8\mid x$, không phần tử nào thỏa. Hai hàm (b), (c) cho cùng ước lượng 16 mà $d=7$; (a) cho 1 vì $2x+1$ luôn lẻ, như phản ví dụ $2x\bmod32$ của mạch 2. Giá trị 1 và 5 lặp lại cho cùng đuôi. Trung vị của 1, 16, 16 là 16: trung vị không sửa được hàm băm hỏng có hệ thống. Nguồn: `exercises.md` lời giải Bài tập 09.8.
- **Quyết định:** sửa ở vòng 2: bảng chín cột theo thứ tự dòng (phần tử lặp thấy trên bảng); tên bước *đo đuôi*, *giữ đuôi dài nhất*; ước lượng và khoảng $(d/4,4d)$ vào công thức hiển thị; lý do hai hàm hỏng (lẻ, chia hết cho 4). Đo bề ngang bảng mười cột ở 1600×900 khi dựng deck; nếu tràn, bỏ độ dài đuôi trong ô vì bit 0 cuối đã tô.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 2.

#### `lec09-s07-08` — Bài tập: giá trị các biến AMS

- **Nguồn:** Bài tập 09.9 (MMDS bài 4.5.3, §4.5.6, tr. 150).
- **Mặt trang:**
  - "**Nhắc lại:** biến AMS chọn vị trí $I$ đều; $v_I$: số lần $x_I$ xuất hiện từ $I$ về sau, kể cả $I$; báo $r(2v_I-1)$."
  - "**Câu hỏi (Bài tập 09.9):** dòng chín số của bài mômen, $3,1,4,1,3,4,2,1,2$, $r=9$, một biến AMS ở mỗi vị trí." (một hộp)
  - danh sách: "(a) bộ đếm $v_i$ khi dòng kết thúc;" "(b) ước lượng $9(2v_i-1)$ và trung bình."
- **Ghi chú diễn giả:** MMDS bài 4.5.3, §4.5.6, trang 150. Gợi ý: bộ đếm đếm cả vị trí mở biến. Cùng dòng với Bài tập 09.7. Nguồn: `exercises.md` Bài tập 09.9.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 3.

#### `lec09-s07-09` — Bài tập: giá trị các biến AMS

- **Nguồn:** lời giải Bài tập 09.9.
- **Mặt trang:**
  - bảng `i | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9`: $x_i$ | 3 | 1 | 4 | 1 | 3 | 4 | 2 | 1 | 2; $\tB{v_i}$ | 2 | 3 | 2 | 2 | 1 | 1 | 2 | 1 | 1; $2\tB{v_i}-1$ | 3 | 5 | 3 | 3 | 1 | 1 | 3 | 1 | 1; ước lượng $9(2\tB{v_i}-1)$ | 27 | 45 | 27 | 27 | 9 | 9 | 27 | 9 | 9
  - "**Lời giải:** vị trí chọn đều, nên kỳ vọng là trung bình chín ước lượng, $\sum_i(2v_i-1)=21$, đúng $F_2$."
  - công thức hiển thị $2v_i-1=\underbrace{1}_{(i,i)}+\underbrace{2(v_i-1)}_{(i,i'),\,(i',i),\ i'>i}$
  - bảng `Phần tử | Vị trí | 2v − 1 | Tổng $=f_u^2$`: 1 | 2, 4, 8 | 5, 3, 1 | 9; 2 | 7, 9 | 3, 1 | 4; 3 | 1, 5 | 3, 1 | 4; 4 | 3, 6 | 3, 1 | 4
  - "Kiểm tra: $9+4+4+4=21$."
- **Ghi chú diễn giả:** $v=1,2,3$ cho ước lượng $9,27,45$; số 9 triệt tiêu khi lấy trung bình; một biến lẻ cho 9, 27 hay 45, chỉ trung bình bằng 21. Bảng thứ hai là chứng minh Định lý 09.19 chạy trên số: mỗi phần tử góp $1+3+\cdots+(2f_u-1)=f_u^2$. Trung bình trên mọi vị trí là kỳ vọng của $X$ khi $I$ đều, nên bằng đúng $F_2=21$ của Bài tập 09.7. Kiểm tra: các vị trí của $u$ có bộ đếm $f_u,\ldots,1$, nên $\sum_iv_i=\sum_uf_u(f_u+1)/2=6+3+3+3=15$. Công thức hiển thị nối với dòng kiểm tra của Bài tập 09.7: vị trí $i$ nhận cặp $(i,i)$ và hai cặp với mỗi lần lặp về sau của $x_i$; ví dụ vị trí 2 nhận $(2,2)$, $(2,4)$, $(4,2)$, $(2,8)$, $(8,2)$, tức $5=2\cdot3-1$; cộng mọi vị trí được đủ các cặp, tức $F_2$. Bước của listing: *tăng đếm* tới cuối dòng, rồi *ước lượng*. Nguồn: `exercises.md` lời giải Bài tập 09.9.
- **Quyết định:** sửa ở vòng 2: lý do "vị trí chọn đều" của phép lấy trung bình; công thức đếm cặp cho $2v_i-1$; cột "Tổng $=f_u^2$".
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 3.

#### `lec09-s07-10` — Bài tập: hai truy vấn DGIM

- **Nguồn:** Bài tập 09.11 (MMDS bài 4.6.1, §4.6.8, tr. 157).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 09.11):** ước lượng số bit 1 trong (a) $k=5$, (b) $k=15$ vị trí cuối của cửa sổ hai mươi lăm bit; so với giá trị đúng." (một hộp)
  - công thức hiển thị (công cụ của bài, không tính số đếm) $\widehat y_k=T+\tD{\lvert b^*\rvert}/2$
- **Hình:** `dgim-thung-slide.svg` (H12, dùng lại).
- **Ghi chú diễn giả:** gợi ý của `exercises.md`: ước lượng chỉ dùng các thùng, giá trị đúng đếm trực tiếp trên hai mươi lăm bit. MMDS bài 4.6.1, §4.6.8, trang 157. Trạng thái là sáu thùng của cửa sổ hai mươi lăm bit trên hình: các thùng $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$. Gợi ý: giá trị đúng đếm trực tiếp trên hai mươi lăm bit; ước lượng chỉ dùng các thùng. Nguồn: `exercises.md` Bài tập 09.11.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 5.

#### `lec09-s07-11` — Bài tập: hai truy vấn DGIM

- **Nguồn:** lời giải Bài tập 09.11.
- **Mặt trang:**
  - công thức hiển thị $\widehat y_k=\underbrace{T}_{(1)}+\underbrace{\tD{\lvert b^*\rvert}/2}_{(2)}$
  - "(1) thùng mới hơn · (2) nửa thùng biên · (3) phần thật của $b^*$." (`.formula-legend`)
  - "**Lời giải:** (a) $b^*=(2,r-4)$, $T=2$; (b) $b^*=(4,r-14)$, $T=8$ (*tìm thùng biên*, *cộng thùng*):"
  - công thức hiển thị (`aligned`, hai dòng) $\widehat y_5=2+\tD{2}/2=3,\quad y_5=2+\underbrace{1}_{(3)}=3;\qquad\widehat y_{15}=8+\tD{4}/2=10,\quad y_{15}=8+\underbrace{1}_{(3)}=9$
  - "Kiểm tra, cận 50%:"
  - công thức hiển thị $\tfrac12y\le\widehat y\le\tfrac32y:\qquad1{,}5\le3\le4{,}5,\qquad4{,}5\le10\le13{,}5$
- **Hình:** `dgim-hai-truy-van-slide.svg` (H19); nhãn "k = 5", "k = 15", "T = 2", "T = 8", "thùng biên", "1 trong 2", "1 trong 4" (7 nhãn; bit ngoài đoạn nét đứt, giải thích trong `alt`); ngoặc nét liền trên các thùng mới hơn ở mỗi hàng, gắn nhãn $T$.
- **Ghi chú diễn giả:** (a): vị trí $r-4..r$ là `10110`, $y_5=3$; thùng có mốc phải $\ge r-4$ là $(2,r-4)$, $(1,r-2)$, $(1,r-1)$. (b): vị trí $r-14..r$ là `101110110010110`, 9 bit 1; trong thùng biên chỉ mốc phải nằm trong hậu tố. Kiểm tra: $3\in[1{,}5;\,4{,}5]$, $10\in[4{,}5;\,13{,}5]$; $y_5=2+1$, $y_{15}=8+1$. (a) đúng khít vì thùng biên còn đúng một nửa trong đoạn (1 trong 2); (b) thừa 1 vì chỉ mốc phải của thùng cỡ 4 nằm trong đoạn (1 trong 4), trường hợp thừa nhiều nhất của cận 50%. Nguồn: `exercises.md` lời giải Bài tập 09.11.
- **Quyết định:** sửa ở vòng 2: công thức truy vấn có nhãn hạng tử thay dòng "Nhắc lại:" (định nghĩa $T$); số hạng "+1" có nhãn (3); dòng kiểm tra gọi tên cận 50%; hai nhãn "1 trong 2", "1 trong 4" trên H19 cho thấy đúng khít và thừa 1; ba công thức hiển thị.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 5.

#### `lec09-s07-12` — Bài tập: ba bit 1 sau một cập nhật

- **Nguồn:** Bài tập 09.12 (MMDS bài 4.6.3, §4.6.8, tr. 157).
- **Mặt trang:**
  - "**Nhắc lại:** ba thùng một cỡ: gộp hai cũ nhất, giữ mốc mới hơn."
  - "**Câu hỏi (Bài tập 09.12):** các thùng sau một bit 1 mới: $(8,r-23),(4,r-15),(4,r-9),(2,r-5),(2,r-2),(1,r)$; bit 1 đến ở $r+1,r+2,r+3$; không thùng hết hạn." (một hộp)
  - danh sách: "(a) các thùng sau mỗi bit, nếu $(8,r-23)$ là thùng cỡ 8 duy nhất;" "(b) khi còn một thùng cỡ 8 cũ hơn."
- **Ghi chú diễn giả:** MMDS bài 4.6.3, §4.6.8, trang 157. Trạng thái là kết quả của trang chạy tay một bit 1 mới. Gợi ý: các bit 0 xen giữa chỉ dời mốc phải. Nguồn: `exercises.md` Bài tập 09.12.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 5.

#### `lec09-s07-13` — Bài tập: ba bit 1 sau một cập nhật

- **Nguồn:** lời giải Bài tập 09.12.
- **Mặt trang:**
  - bảng `Bước | Lượt gộp | Các cỡ`: $r+1$, *thêm thùng* | — | 8, 4, 4, 2, 2, 1, 1; $r+2$, *thêm thùng*, *gộp dây chuyền* | $(1,r),(1,r+1)\to(2,r+1)$ | 8, 4, 4, 2, 2, 2, 1; | $(2,r-5),(2,r-2)\to(4,r-2)$ | 8, 4, 4, 4, 2, 1; | $(4,r-15),(4,r-9)\to(8,r-9)$ | 8, 8, 4, 2, 1; dừng; $r+3$, *thêm thùng* | — | 8, 8, 4, 2, 1, 1
  - "**Lời giải:** (a)"
  - công thức hiển thị $(8,r-23),\ (8,r-9),\ (4,r-2),\ (2,r+1),\ (1,r+2),\ (1,r+3)$
  - "(b) ở $r+2$ có ba thùng cỡ 8: gộp hai cũ nhất:"
  - công thức hiển thị $(16,r-23),\ (8,r-9),\ (4,r-2),\ (2,r+1),\ (1,r+2),\ (1,r+3)$
  - "Kiểm tra: (a) tổng cỡ 21 thành 24."
- **Ghi chú diễn giả:** cột "Lượt gộp" ghi hai thùng gộp và thùng thành; cột "Các cỡ" xếp từ cũ sang mới. Bit ở $r+2$: ba thùng cỡ 1 mốc $r$, $r+1$, $r+2$ thành $(2,r+1)$; ba thùng cỡ 2 mốc $r-5$, $r-2$, $r+1$ thành $(4,r-2)$; ba thùng cỡ 4 mốc $r-15$, $r-9$, $r-2$ thành $(8,r-9)$. (b): ba thùng cỡ 8 thì hai thùng cũ nhất thành thùng cỡ 16 mốc $r-23$; phần cũ hơn phụ thuộc các thùng đề không cho. Kiểm tra (a): tổng cỡ từ 21 lên 24, đúng ba bit 1 mới, số thùng vẫn 6. Ba bit 1 gây ba lượt gộp: khớp cận khấu hao một lượt mỗi bit 1 (Mệnh đề 09.35), như phép nhớ khi cộng 1 vào số nhị phân. (b): từ mốc $r-23$ về hiện tại, trạng thái là $(16,r-23)$, $(8,r-9)$, $(4,r-2)$, $(2,r+1)$, $(1,r+2)$, $(1,r+3)$. Nguồn: `exercises.md` lời giải Bài tập 09.12.
- **Quyết định:** sửa ở vòng 2: lượt gộp cỡ 8 của (b) đặt ở bước $r+2$, trạng thái cuối của (a), (b) thành hai công thức hiển thị; ô "dừng"; dòng kiểm tra ghi rõ áp cho (a) (ở (b) tổng cỡ thành 32 khi tính cả thùng cỡ 8 cũ hơn).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-09-topic-10`. **Mục tiêu:** 5.

## 7. Ánh xạ mục tiêu → trang → bài tập (NT34)

| Mục tiêu (trang `s01-03`) | Trang | Bài tập |
|---|---|---|
| 1. Đặc tả hai bài toán đếm, chọn thuật toán | `s01-06` – `s01-13`; `s06-01` – `s06-04` | 09.1 (về nhà); 09.7 (`s07-01`, `s07-02`); 09.15 (`s07-03` – `s07-05`); câu hỏi tổng hợp `s06-02` |
| 2. Chạy Flajolet–Martin, chứng minh cận sai số | `s02-01` – `s02-12`; `s03-01` – `s03-05` | 09.2 (`s02-12`); 09.8 (`s07-06`, `s07-07`); 09.3, 09.14, 09.16, 09.17, 09.18 (về nhà); câu hỏi ôn cuối chương 1 (`s06-06`); hàng Flajolet–Martin, trung vị của `s06-05` |
| 3. Chạy biến AMS, chứng minh không chệch | `s03-06` – `s03-10` | 09.9 (`s07-08`, `s07-09`); 09.10, 09.19 (về nhà); hàng AMS của `s06-05` |
| 4. Chọn tham số Count-Min, chứng minh bảo đảm | `s03-11` – `s03-17` | 09.4 (`s03-17`); 09.20 (về nhà); hàng Count-Min của `s06-05` |
| 5. Duy trì DGIM, chứng minh bộ nhớ, sai số | `s04-01` – `s04-12` | 09.5 (`s04-12`); 09.11 (`s07-10`, `s07-11`); 09.12 (`s07-12`, `s07-13`); 09.13, 09.21 (về nhà) |
| 6. Cập nhật điểm suy giảm, chặn số điểm | `s05-01` – `s05-07` | 09.6 (`s05-07`); hàng phần tử phổ biến của `s06-05`; `exercises.md` không có bài cho mục tiêu này (bảng mục tiêu của tệp bài tập) |

Trang không thuộc mục tiêu nào: bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm (`s01-01` – `s01-05`), các trang tiêu đề mạch, tài liệu tham khảo (`s06-06`); đều là khung NT11, NT15.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi trên mặt trang | Lời giải trên mặt trang | Nhầm lẫn mà phương án sai nhắm tới (ghi chú diễn giả) |
|---|---|---|---|---|
| 1 | `s01-12` | bit 16, 17 là 0: $y_8$ sau mỗi bit | 3, rồi 2 (fragment) | "3, 3": coi bit 0 không đổi số đếm; "2, 2": trừ ngay bit cũ nhất |
| 2 | `s02-06` ▶ | $r=4$, $\mathrm b$ lặp: $R$ mới 0, 2 hay 3 | cùng băm, cùng đuôi: $R$ giữ 2 (fragment) | 0: thay max bằng đuôi mới; 3: coi lần lặp là phần tử mới, nhầm $R$ với số lần đọc |
| 3 | `s03-14` ▶ | $\widehat f_{\mathrm a}$ bằng 5, 3 hay 8 | $\min(8,8)=8$, nhiễu 3 (fragment cuối) | 5: coi Count-Min trả đúng; 3: lấy ô nhỏ nhất của cả bảng |
| 4 | `s04-05` ▶ | ba thùng cỡ 1: gộp hai cũ nhất hay hai mới nhất | hai thùng cũ nhất, $(2,r-1)$ (fragment cuối) | gộp hai thùng mới nhất, phá quy tắc 6 |
| 5 | `s05-05` ▶ | $r=14$, $\mathrm a$ đang có điểm 1: điểm mới 1, $3/2$ hay 2 | $3/2=1\cdot\frac12+1$ (lượt 10, bước *cộng điểm*) | 1: coi điểm cũ bị xóa rồi tạo lại; 2: quên *nhân suy giảm* |
| 6 | `s06-02` | Flajolet–Martin, AMS, Count-Min, DGIM hay phần tử phổ biến cho ba yêu cầu | bảng "Yêu cầu | Đếm gì | Thuật toán": $F_0$ toàn dòng, Flajolet–Martin; $f_u$ toàn dòng, IP hỏi sau, Count-Min; $y_k$ của dòng bit “IP này”, DGIM (fragment theo hàng) | AMS cho tần suất một phần tử; Count-Min cho cửa sổ |
| 7 | `s07-01` … `s07-12` | sáu "Câu hỏi (Bài tập 09.k):" | trang lời giải kế tiếp | theo gợi ý của `exercises.md` |

Ngoài câu hỏi của mạch, trang bài tập cuối mạch 2–5 (`s02-12`, `s03-17`, `s04-12`, `s05-07`) có "Câu hỏi:" và "Lời giải:" trên mặt trang (NT-DSFA-14 bước 10); `s06-05` là bảng giả thiết kiêm tự kiểm tra, cột "Bỏ đi thì" hiện theo hàng (NT15).

## 9. Số liệu đã tính lại

- Gói mã: `materials/lec-09/code/check_practice.py` chạy bằng venv chung: "Mọi phép kiểm của Bài 09 đều đạt." (2026-12-23).
- Phép tính bổ sung `scratchpad/lec09/sb/verify09.py` (tệp nháp, không thuộc repo): mọi số dưới đây khớp ghi chú.
  - Dòng mười lăm phần tử: $f=(5,4,3,3)$, $F_0=4$, $F_1=15$, $F_2=59$, $F_3=243$; $\mathrm a$ ba lần trong 8 vị trí cuối; hai dòng một trăm phần tử $F_2=910$, $8\,110$.
  - Dòng bit của $\mathrm a$: `100001001000110`; $y_8=3$; sau bit 16 và 17 (đều 0): 3, rồi 2.
  - $h^{(1)}$: đuôi 1, 0, 2, 0; $R=2$; $Y=4,4,2,8,16,4$; $g=3$: 4, 5, 10, trung vị 5; trung bình thuần $38/6\approx6{,}33$.
  - $d=1\,000$, $\lambda=4$: cận $0{,}25$, $e^{-2}\approx0{,}135$, $\ge0{,}615$; đúng $\Pr[R\ge12]\approx0{,}217$, $\Pr[R<8]\approx0{,}020$, giữa $0{,}763$; tám cột H6 $\Pr[2^R=2^\ell]=(1-2^{-(\ell+1)})^{1000}-(1-2^{-\ell})^{1000}$: $\le128$: $0{,}020$; 256: $0{,}122$; 512: $0{,}235$; 1 024: $0{,}237$; 2 048: $0{,}170$; 4 096: $0{,}102$; 8 192: $0{,}056$; $\ge16\,384$: $0{,}059$ (tổng 1,001 do làm tròn; ba vùng $0{,}020$, $0{,}763$, $0{,}217$); $\mathbb E[2^R]=33$ khi $L=64$, $d=1$; $d=400$: sai ít nhất 28%.
  - $\lambda=8$: $\eta\approx0{,}1433$, $4\eta\approx0{,}573$, $0{,}573^{10{,}5}\approx0{,}0029$; $21\cdot7=147$ bit; $\eta(6)\approx0{,}216$; $\lambda=16$: $1/16=0{,}0625$, $e^{-8}\approx0{,}00034$, $\ge0{,}937$.
  - AMS vị trí 3, 8, 13: 75, 45, 45, trung bình 55; $2v_i-1$ tổng 59; phương sai một biến $1\,304$; $2F_2-F_1=103$; Tình huống 09.2: 93.
  - Count-Min $2\times3$: các hàng $r=1..5$ và bảng cuối $A_1=[8,4,3]$, $A_2=[3,8,4]$; ước lượng 8, 4, 3, 3; $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$: $m=2\,000$, $t=7$, $14\,000$ bộ đếm, $0{,}001\,r$; $\kappa=1\,000$, $\varepsilon=0{,}5$: $m=4\,000$.
  - DGIM: thùng $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$; cập nhật ra $(8,r'-23)$, $(4,r'-15)$, $(4,r'-9)$, $(2,r'-5)$, $(2,r'-2)$, $(1,r')$; $k=10$: $\widehat y=6$, đúng 5; $N=10^9$: 60 thùng, 35 bit, $2\,130$ bit; $10^8$ phần tử: 26,6 GB; Bài tập 09.5: $(4,r-9)$, $(4,r-3)$, $(2,r+1)$, $(1,r+2)$.
  - Suy giảm: A $6{,}51$; $0{,}9^{10}\approx0{,}35$, $0{,}9^{30}\approx0{,}04$; $D_{15}$: $0{,}768$, $1{,}032$, $0{,}129$, $0{,}071$, tổng $2(1-2^{-15})$; vết $c=\theta=1/2$ theo Ví dụ 09.15, cuối $\mathrm a{:}\,3/4$, $\mathrm b{:}\,1$; Bài tập 09.6: $\mathrm b{:}\,5/8$, $\mathrm c{:}\,1/4$, $\mathrm d{:}\,1$, tổng $15/8$, cận 8.
  - Tỷ lệ của `s06-01`: $2^{32}/147\approx2{,}9\cdot10^7$; $10^9/2\,130\approx469\,484$.
  - Bổ sung vòng 1: dòng bit của $\mathrm a$ qua DGIM với $N=8$: $r=9$ thùng $(1,1)$ hết hạn; $r=15$: $(2,9)$, $(1,13)$, $(1,14)$, $\widehat y_8=3$; $r=17$: $(2,9)$ hết hạn. Câu hỏi `s02-06`: $\mathrm b$ lặp ở $r=4$ cho lại `01011`, đuôi 0, $R$ giữ 2. Câu hỏi `s05-05`: ở $r=14$, $\mathrm a$ có điểm 1 sau $r=13$, nhân $1/2$ rồi cộng 1 cho $3/2$. Bảng Count-Min `s03-14`: $\mathrm b$, $\mathrm c$, $\mathrm d$ có ước lượng đúng (4, 3, 3). Bài tập 09.12: tổng cỡ $21\to24$, ba lượt gộp. Bài tập 09.15: $\Delta F_2=2(f_{u'}-f_u)+2$.
  - Bổ sung vòng 2: H2 diện tích $10^2+10\cdot9^2=910$, $90^2+10\cdot1^2=8\,110$, bề rộng 100 cả hai; $5^2=25$ của $F_2=59$. $\Pr[\rho\ge\ell]=2^{L-\ell}/2^L$; đuôi $\ge\ell$ với $h^{(1)}$: $\ell=0$: a b c d; 1: a c; 2: c; 3: không. $\lambda=4$, $d=1\,000$: $2^R\le250\iff R<8$. Mẹo trung vị $\lambda=6$: $1/6+e^{-3}\approx0{,}216<1/4$. AMS đổi thứ tự hai lời gọi: biến ở vị trí 3 kết thúc $(\mathrm c,4)$, $X=15\cdot7=105$. Count-Min $2\times3$: $2r/m=10$, $\widehat f_{\mathrm a}=8<15$. DGIM trên dòng bit của $\mathrm a$, $N=8$: $r=13$ gộp $(1,6)$, $(1,9)$ thành $(2,9)$; $r=17$: còn $(1,13)$, $(1,14)$, $\widehat y_8=1{,}5$, $y_8=2$; $13\bmod8=5$, $17-((1-5)\bmod8)=13$. Tuổi ở $r=15$: a 1, 2, 6, 9, 14; b 0, 5, 11, 13; c 3, 8, 12; d 4, 7, 10; $2^{-1}+2^{-2}+2^{-6}+2^{-9}+2^{-14}\approx0{,}768$. Vết `s05-05`: với $r=7..13$, ba phần tử cuối khác nhau, phần tử bị xóa là $x_{r-2}$ ($\mathrm a$ ở $r=8$, 11). `s05-07`: điểm bằng ngưỡng $1/4$: $\mathrm a$ ở $r=3$, $\mathrm c$ ở $r=5$. `s06-02`: $1/(c\theta)=4$ khi $c=\theta=1/2$. Recitation 09.8 theo thứ tự dòng $3,1,4,1,5,9,2,6,5$: (a) $2x+1$, (c) $4x$ ($\bmod 32$), khớp mọi ô cũ; 09.9: vị trí 2 nhận năm cặp có thứ tự, $5=2\cdot3-1$; 09.12 (b): tổng cỡ 32 kể cả thùng cỡ 8 cũ hơn.
- Recitation, khớp `exercises.md` và MMDS ấn bản 3 (số trang theo bản PDF chương 4): 09.7 (bài 4.5.1, tr. 149): $F_2=21$, $F_3=51$; 09.15 (bài 4.5.2, tr. 150): 910, $8\,110$; 57, 147; 09.8 (bài 4.4.1, tr. 145): $R=0,4,4$, ước lượng 1, 16, 16; 09.9 (bài 4.5.3, tr. 150): $v_i=2,3,2,2,1,1,2,1,1$, $2v_i-1$ tổng 21, ước lượng tổng 189, trung bình 21; theo phần tử $9+4+4+4$; 09.11 (bài 4.6.1, tr. 157): $\widehat y_5=3=y_5$, $\widehat y_{15}=10$, $y_{15}=9$; 09.12 (bài 4.6.3, tr. 157): (a) $(8,r-23)$, $(8,r-9)$, $(4,r-2)$, $(2,r+1)$, $(1,r+2)$, $(1,r+3)$; (b) $(16,r-23)$ thay hai thùng cỡ 8 cũ nhất.

## 10. Thời gian và mật độ

**Thời gian (chỉ ở tệp này, NT27):** mạch 1: 18 phút; mạch 2: 24; mạch 3: 34; mạch 4: 24; mạch 5: 12; mạch 6: 8; tổng 120. Recitation 60 phút (14 trang): trang tiêu đề 2; 09.7: 8; 09.15: 10 (hai trang lời giải); 09.8: 10; 09.9: 10; 09.11: 10; 09.12: 10.

**Mật độ** đo bằng `scratchpad/lec09/chk-sb-dem-09.py` (bản sao quy tắc đếm của `deck_lint.py`: token có chữ hay số ngoài KaTeX, cộng 1 mỗi `$…$` nội dòng; trong bảng chỉ từ có chữ cái; không đếm tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả; trang ▶ đếm khi mọi fragment đã hiện). Ghi theo dạng `trang số/trần`, "h" là trang có hình.

- Mạch 1: s01-02 30/40; s01-03 48/60; s01-04 60/60; s01-05 40/40; s01-06 28/30h; s01-07 40/40; s01-08 40/40; s01-09 29/30h; s01-10 39/40; s01-11 38/40; s01-12 29/30h; s01-13 40/40.
- Mạch 2: s02-01 28/40; s02-02 29/30h; s02-03 29/30h; s02-04 40/40; s02-05 25/40; s02-06 29/40; s02-07 27/40; s02-08 48/50; s02-09 30/40; s02-10 50/50; s02-11 26/30h; s02-12 39/40.
- Mạch 3: s03-01 29/30h; s03-02 28/40; s03-03 30/30h; s03-04 40/40; s03-05 48/50; s03-06 28/30h; s03-07 39/40; s03-08 30/40; s03-09 45/50; s03-10 38/40; s03-11 30/30h; s03-12 39/40; s03-13 28/40; s03-14 28/40; s03-15 40/40; s03-16 49/50; s03-17 29/40.
- Mạch 4: s04-01 30/30h; s04-02 28/30h; s04-03 40/40; s04-04 26/40; s04-05 30/30h; s04-06 27/30h; s04-07 28/40; s04-08 50/50; s04-09 40/40; s04-10 29/30h; s04-11 43/50; s04-12 38/40.
- Mạch 5: s05-01 30/30h; s05-02 30/30h; s05-03 38/40; s05-04 29/40; s05-05 30/40; s05-06 49/50; s05-07 29/40.
- Mạch 6: s06-01 29/30h; s06-02 40/40; s06-03 60/60; s06-04 60/60; s06-05 60/60; s06-06 53/60.
- Recitation: s07-01 27/60; s07-02 30/40; s07-03 29/60; s07-04 40/40; s07-05 38/40; s07-06 53/60; s07-07 32/40; s07-08 59/60; s07-09 30/40; s07-10 30/60h; s07-11 30/30h; s07-12 59/60; s07-13 38/40.

Tổng kết đo (sau phản hồi vòng 3, 2026-12-23): 79 trang; **trung vị cả deck 30** (40 trên 79 trang ≤ 30), **phần giảng 30** (34 trên 66 trang ≤ 30); **0 trang vượt trần**; 0 trang vượt 1,5 lần trần. Trang đúng trần: s01-04, s01-05, s01-07, s01-08, s01-13, s02-04, s02-10, s03-03, s03-04, s03-11, s03-15, s04-01, s04-03, s04-05, s04-08, s04-09, s05-01, s05-02, s06-02, s06-03, s06-04, s06-05, s07-04, s07-11; người viết deck đo lại bằng `deck_lint.py` và chuyển chữ sang ghi chú diễn giả nếu số thật vượt. Chữ trong `<pre>` (kể cả các dòng chú thích `▷` chi phí thêm ở vòng 2) không tính. Bộ đếm chưa tính nhãn SVG dài hơn 5 âm tiết: `chk-nhan-09.py` đo mọi nhãn trong các trường "Hình:" ≤ 5 âm tiết, nên không cộng thêm.

## 11. Ngoại lệ dự kiến của `deck_lint.py`

- `STRUCT`: bìa có `data-slide-id` `lec09-s01-01` (mạch 1 không có trang tiêu đề mạch, NT11); recitation là mạch thứ bảy, sau Tổng kết; deck có bảy `section` ngoài (NT-DSFA-14, CLAUDE.md "Strands").
- `SYLL40`: tám trang "Tính đúng: …" hay "Ý tưởng chứng minh: …" không hình đo 41–50 (s02-08 42, s02-10 48, s03-05 48, s03-09 45, s03-16 49, s04-08 48, s04-11 43, s05-06 49), trần 50 theo NT-DSFA-16 c; s07-06 45, s07-08 51, s07-12 59 là đề bài từ giáo trình (trần 60, CLAUDE.md "Density") nếu công cụ không nhận tiêu đề "Bài tập …".
- Trần của `s06-02`: tiêu đề "Câu hỏi tổng hợp: …" để công cụ áp trần 40 của trang hộp câu hỏi (NT17), không trần 60 của "Tổng kết…".
- `NOTECOPY`: tiêu đề deck và tên mạch trên trang "Nội dung" trùng tên mục `##` của ghi chú (NT2, NT10); dòng định nghĩa "Cửa sổ suy giảm mũ (exponentially decaying window)" ở `s05-02` là tên thuật ngữ kèm tiếng Anh, trùng ghi chú vì cùng thuật ngữ; đề sáu bài recitation dịch từ `exercises.md` (BT-DSFA-11).
- `NOTES150`: ghi chú diễn giả của trang tính đúng, ý tưởng chứng minh và lời giải (s02-08, s02-10, s03-05, s03-09, s03-16, s04-01, s04-08, s04-09, s04-11, s05-06, s06-05, s06-06, s07-04, s07-05) dài tới khoảng 250 âm tiết (CLAUDE.md "Speaker notes").
- `PRE`: chú thích `▷` chi phí thêm ở vòng 2 cuối listing `s03-02` (14 dòng) và cột phải listing `s03-07` (10 dòng), chú thích thứ tự gọi ở cột trái `s03-07`, `s05-04` (10 dòng); mọi listing ≤ 14 dòng mỗi cột, dòng dài nhất ≤ 38 ký tự; chữ trong `<pre>` không tính NT17.
- `LINES8`: không dự kiến; bảng vết ≤ 8 hàng (`s02-06` 7, `s03-08` 7, `s03-14` 6, `s05-05` 8, `s07-13` 5).
- `INLINEREL`: không dự kiến; mọi chuỗi quan hệ kép đặt ở dòng hiển thị. Ô bảng của `s04-09` có $60\cdot35+30=2\,130$ (bảng không bị kiểm); câu hỏi `s07-03` viết $d\in\{1,\ldots,r\}$ thay cho chuỗi hai bất đẳng thức.
- NT23 so với NT-DSFA-14: mạch 3 có bốn trang chạy tay (`s03-03`, `s03-08`, `s03-14` và bài tập `s03-17`), mạch 4 có hai (`s04-05`, `s04-06`), vì NT-DSFA-14 bước 6 đòi chạy tay sau mỗi listing; ví dụ tính tay chính của mỗi mạch ghi ở đầu mạch trong mục 6.

## 12. Chỗ lệch

### 12.1 Lệch dàn ý (`outline.md` §4.2, §11.3)

- Mạch 1: 13 trang thay cho 11: thêm trang ví dụ cửa sổ có câu hỏi (`s01-12`) theo NT-DSFA-16 c; ứng dụng thành hai bảng, mỗi bài toán một bảng ngay sau ví dụ của nó (`s01-10`, `s01-13`; phản hồi vòng 1).
- Mạch 3: 18 thay cho 20: gộp hai trang giới hạn của một hàm băm thành `s03-01` (hình trục số chở phần trung vị); chạy tay Count-Min trên một trang ▶ với bảng vết 6 hàng; hệ quả mômen bậc $p$ và hồ chứa vị trí gộp vào `s03-10`.
- Mạch 4: 13 thay cho 15: chứng minh Mệnh đề 09.29 chuyển sang ghi chú diễn giả, hình `s04-01` chở bước đẩy chỗ khác nhau; Mệnh đề 09.33 và 09.35 chung một trang chi phí.
- Mạch 5: 8 thay cho 7: tách "điểm của bốn phần tử và bài toán phần tử phổ biến" (`s05-03`) khỏi trang định nghĩa để trang có hình ≤ 30.
- Mạch 6: 7 thay cho 4: thêm bảng tổng kết thứ hai, câu hỏi tổng hợp có lời giải trên mặt trang (`s06-02`) và bảng giả thiết hiện dần thay cho trang tự kiểm tra, theo bài học cổng Bài 02–04 trong bản giao việc; thứ tự vòng 1: vấn đề trung tâm, câu hỏi, bảng.
- Recitation: 09.7, 09.15, 09.8, 09.9, 09.11, 09.12 theo bản giao việc, thay cho danh sách ở `outline.md` §11.3; 14 trang (09.15 hai trang lời giải, phản hồi vòng 1).
- Hình: bỏ hình cửa sổ trượt tổng quát của dàn ý ở `s01-11` (trang chữ ≤ 40); hình cửa sổ trên dòng bit của $\mathrm a$ (`s01-12`) chở cùng ý.
- Số hiệu khối theo ghi chú đã commit, không theo dàn ý: bảo đảm Count-Min là Định lý 09.27; DGIM là Thuật toán 09.31; cận 50% là Định lý 09.34; số điểm được giữ là Định lý 09.39.

### 12.2 Nguồn ngoài ghi chú

Không có nội dung ngoài ghi chú và `exercises.md`, trừ dòng nối "Bài 10: nén khôi phục đúng từng bit." ở `s06-06`, lấy từ bảng bài toán của Bài 10 trong `sources/source.md` (NT15). Tỷ lệ "hơn 469 nghìn lần" và hai ngoặc "≈ 29 triệu lần", "≈ 469 nghìn lần" ở `s06-01` tính từ hai cặp số của ghi chú ($2^{32}$ bit và 147 bit; $10^9$ bit và $2\,130$ bit), không phải số liệu mới.

### 12.3 Lệch nhỏ sau phản hồi cổng

- (đã thay ở vòng 1: hai bảng `s06-03`, `s06-04` có cột "Thuật toán | Ý tưởng | Bảo đảm | Bộ nhớ, số của bài"; câu hỏi `s06-02` giữ cột "Đại lượng") bảng thuật toán cũ giữ cột hai là "Đại lượng" thay cho "Đầu vào" của P4: mọi thuật toán của bài nhận một dòng, nên cột "Đầu vào" lặp một chữ; đại lượng cần đếm là căn cứ chọn thuật toán và khớp cột "Đại lượng và đầu vào" của bảng Tóm tắt chương. Cột cuối đổi thành "Chi phí" (bộ nhớ và thời gian mỗi phần tử, theo bảng đó).
- Các trang có hình đo 26–30 (s01-06, s01-09, s01-12, s02-02, s02-03, s02-11, s03-01, s03-03, s03-06, s03-11, s04-01, s04-02, s04-05, s04-06, s04-10, s05-01, s05-02, s06-01, s07-11) giữ chữ: mỗi dòng là định nghĩa, phát biểu hay khẳng định của hình; không còn dòng nào chuyển được sang ghi chú diễn giả mà trang vẫn đứng được. Người viết deck đo bằng `deck_lint.py` ngay khi dựng mạch 1 và chuyển chữ khi số thật vượt 30.
- Luận đề bìa đổi thành "Bộ nhớ nhỏ hơn dòng dữ liệu rất nhiều vẫn đủ để đếm gần đúng có bảo đảm." (18 âm tiết), lệch câu của `outline.md` §4.2: câu cũ "vài trăm byte" sai với Count-Min ($14\,000$ bộ đếm); các số 147 bit, 266 byte, $14\,000$ bộ đếm ở ghi chú diễn giả bìa.

## 13. Đề xuất sửa ghi chú (cho tác giả; không sửa ghi chú ở bước này)

1. `outline.md` còn dùng số hiệu cũ (Định lý 09.29 cho Count-Min); đề xuất đồng bộ dàn ý với ghi chú đã commit. Mức nhẹ, chỉ tệp kế hoạch.
2. (vòng 2) Câu hỏi ôn cuối chương 2 của ghi chú hỏi tần suất của "một IP"; bảng `s06-02` đọc yêu cầu là "IP cho trước" (Count-Min trả $f_u$ cho $u$ được hỏi, không liệt kê IP gửi nhiều). Đề xuất thêm "cho trước" vào câu hỏi ôn để khớp. Mức nhẹ.

Không thấy lỗi toán trong ghi chú: mọi số dùng trên deck đã tính lại (mục 9).

## 14. Điểm chờ điều phối viên

1. **Số trang 72 + 14** sau vòng 1 và vòng 2, đúng trần: trang thứ 72 là bảng ứng dụng `s01-10`, trang recitation thứ 14 là trang lời giải thứ hai của 09.15. Không còn chỗ cho trang mới (mục 18).
2. **Trung vị phần giảng 30, cả deck 30**: đúng trần NT17, không còn dư (34 trên 66 và 40 trên 79 trang ≤ 30). Nếu `deck_lint.py` đo cao hơn bộ đếm mô phỏng, cần chuyển thêm chữ sang ghi chú diễn giả ở các trang 31–40 (danh sách mục 10).
3. **Tám trang 41–50** (`SYLL40`) theo trần 50 của NT-DSFA-16 c; `deck_lint.py` vẫn báo.
4. **Mục tiêu 6** không có bài trong `exercises.md` và không có bài recitation (bảng mục tiêu của tệp bài tập); chỉ Bài tập 09.6 của ghi chú và hàng phần tử phổ biến của `s06-05`.
5. **Hình của deck cũ** (`*-trang-chieu.svg`, `cau-truc-bai-09.svg`, `decision-map.svg`, `nam-yeu-cau.svg`, …) không dùng lại: giữ hay xóa ở commit deck.
6. **Listing DGIM** (`s04-04`) hai cột 13 và 14 dòng, dòng dài nhất 38 ký tự; cần kiểm ở 1600 × 900 và 390 × 844 rằng chữ trong `<pre>` không phải cuộn ngang.
7. **`s04-08`** đo 50 sau vòng 2: nếu `deck_lint.py` đo cao hơn 50, chuyển dòng "**Kết thúc:** …" sang ghi chú diễn giả.
8. **Luận đề bìa:** đã đóng (điều phối viên, 2026-12-23): "Bộ nhớ nhỏ hơn dòng dữ liệu rất nhiều vẫn đủ để đếm gần đúng có bảo đảm." Không giữ câu cũ vì "vài trăm byte" sai với Count-Min ($14\,000$ bộ đếm); không thu về $F_0$ vì bài có bốn cấu trúc; câu mới đúng cho cả bốn, số cụ thể ở ghi chú diễn giả bìa.
9. **`s06-03`, `s06-04`, `s06-05` 60/60 sau vòng 2:** nếu `deck_lint.py` đo cao hơn, rút cột "Bảo đảm" của `s06-03`, `s06-04` về số (cận có ở cột "Vì sao đúng") và cột "Bỏ đi thì" của `s06-05` về phản ví dụ bằng số; `s06-06` 51/60; và chuyển dòng "Ullman (2017), CS246; Musco (2021), CS514." của `s06-06` sang ghi chú diễn giả.

## 15. Nhật ký

- 2026-12-23: tác tử viết storyboard (Opus 5.5, `high`, `no-ai-slop` Edit) viết lại toàn bộ storyboard theo `brief-storyboard-09.md`: 71 + 13 trang, 18 hình mới (25 tệp), sáu listing, bảy trang chạy tay; đo bằng `chk-sb-dem-09.py` (0 vượt trần, trung vị 29) và `chk-sb-notecopy-09.py` (chỉ còn các trùng lặp dự kiến ở mục 11).
- 2026-12-23: cùng tác tử sửa theo cổng storyboard (`cong-storyboard.md`, 0/1/11/11): mọi điểm ở mục 16; đo lại bằng `chk-sb-dem-09.py` (0 vượt trần, trung vị phần giảng 30, cả deck 30) và `chk-sb-notecopy-09.py` (không DUPNOTE, chỉ NOTECOPY dự kiến ở mục 11); giữ 71 + 13 trang.
- 2026-12-23: cùng tác tử sửa theo tám báo cáo rà độc lập vòng 1 (`nhan-xet-claude-storyboard-*-2026-12-23-vong1.md`) và bản phân loại của điều phối viên: mục 17 (đã làm) và mục 18 (chưa làm, cho tác giả); 72 + 14 trang; đo lại bằng `chk-sb-dem-09.py` (0 vượt trần, trung vị phần giảng 30, cả deck 30) và `chk-sb-notecopy-09.py` (không DUPNOTE, chỉ NOTECOPY dự kiến ở mục 11). Bản trước vòng 1 lưu ở `scratchpad/lec09/storyboard-truoc-vong1.md`.
- 2026-12-23: cùng tác tử rà mọi nhãn hình dự kiến theo quy tắc `SVGLABEL5` của `deck_lint.py` (nhãn dài hơn 5 âm tiết tính đủ vào NT17): 106 nhãn trong ngoặc kép ở các trường "Hình:", không nhãn nào quá 5 âm tiết, số đo không đổi; mục 5 thêm quy tắc mỗi ô, mỗi nhãn một `<text>` và khoảng cách dọc của nhãn xếp chồng, ghi rõ ở H4, H5, H8, H11, H13, H18 nơi công cụ có thể gộp nhãn.
- 2026-12-23: cùng tác tử sửa theo tám báo cáo rà độc lập vòng 2 (`nhan-xet-claude-storyboard-*-2026-12-23-vong2.md`) và bản phân loại `phan-loai-sb-v2.md`: mạch 6 (H18 hai khung, H20 năm hình bước, cột "Cách chạy", "Vì sao đúng"), mạch 7, mạch 1, rồi mạch 2–5; mục 19 (đã làm) và mục 20 (chưa làm, cho tác giả); giữ 72 + 14 trang; đo lại bằng `chk-sb-dem-09.py` (0 vượt trần, trung vị phần giảng 30, cả deck 30), `chk-nhan-09.py` (mọi nhãn ≤ 5 âm tiết), `chk-sb-notecopy-09.py`, `chk-inlinerel.py`. Bản trước vòng 2 lưu ở `scratchpad/lec09/storyboard-truoc-vong2.md`.
- 2026-12-23: cùng tác tử, lượt sửa gọn cuối theo tám báo cáo vòng 3 (`nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`): chỉ mục nhỏ (mục 21); đề xuất cấu trúc ở mục 22; giữ 72 + 14 trang; đo lại bằng `chk-sb-dem-09.py` (0 vượt trần, trung vị phần giảng 30, cả deck 30; 34 trên 66 và 40 trên 79 trang ≤ 30), `chk-nhan-09.py`, `chk-sb-notecopy-09.py`, `chk-inlinerel.py`. Storyboard chốt sau 3 vòng. Bản trước vòng 3 lưu ở `scratchpad/lec09/storyboard-truoc-vong3.md`.

## 16. Phản hồi cổng (2026-12-23)

| mức độ | trang | điểm của cổng | đã làm |
|---|---|---|---|
| nghiêm trọng | `s06-04` | hộp câu hỏi đếm 58, trần NT17 là 40; câu ôn của ghi chú không phải bài tập | chấp nhận: rút về 40 (câu hỏi, ba ý ngắn, lời giải một dòng); tình huống đủ ở ghi chú diễn giả; tiêu đề "Câu hỏi tổng hợp: …" để công cụ áp trần 40; nguồn ghi là câu hỏi của mạch (NT33), không gắn số bài tập; bài tập tổng hợp của NT15 ở `s06-06` |
| trung bình | H6, `s02-11` | cột $\ell=13$ là $0{,}11$ | sửa ở mục 5 và ghi chú diễn giả; mục 9 thêm chín cột $1-(1-2^{-\ell})^{1000}$, $\ell=6..14$ (tính lại: 0,11 từ 0,1149; 0,06 từ 0,0592) |
| trung bình | `s06-06` | bài tập về nhà thiếu, không "(trên lớp)", thiếu liên kết "Bài tập" | mặt trang: "Bài tập 09.1–09.6 ở cuối các mục của ghi chú; 09.7–09.21 trong tệp bài tập (09.7–09.9, 09.11, 09.12, 09.15 làm trên lớp)"; hai liên kết "Ghi chú bài giảng · Bài tập" (`doc=materials/lec-09/exercises.md`); bảng `Mục | Bài tập` ở ghi chú diễn giả, khớp bảng mục tiêu của `exercises.md`; dòng tham khảo Redis, BigQuery, Spark SQL, Flink, Linux chỉ còn ở ghi chú diễn giả |
| nhẹ | `s06-06` | thiếu dòng nối sang bài sau | thêm "Bài 10: nén khôi phục đúng từng bit." theo bảng bài toán của Bài 10 trong `sources/source.md`; ghi ở mục 12.2 |
| trung bình | `s07-01`…`s07-11` | thời lượng trong ghi chú diễn giả | bỏ sáu câu; thời gian chỉ còn ở mục 10 |
| trung bình | `s01-03`, mục 7 | mục tiêu 3, 5 thiếu động từ của ghi chú | "Chạy biến AMS, chứng minh không chệch" (7 âm tiết); "Duy trì DGIM, chứng minh bộ nhớ, sai số" (9) |
| trung bình | `s06-01` | thiếu Mệnh đề 09.5, 09.29; vế phải không có biến cố; tên cột | thêm hàng "đếm đúng $F_0$, $y_N$ | tất định, mọi tiền tố | $\ge\lvert\mathcal U\rvert$ bit, $\ge N$ bit" (gộp hai mệnh đề một hàng để giữ ≤ 60); viết đủ $\Pr[M\notin G]\le(4\eta)^{g/2}$ và $\Pr[\widehat f_u\ge f_u+\varepsilon r/\kappa]\le2^{-t}$; cột "Công thức hoặc thuật toán"; rút chữ các ô khác; 60/60 |
| trung bình | `s03-02`, `s03-13`, `s05-04` | chi phí chỉ ở ghi chú diễn giả | thêm một dòng ngoài `<pre>`: "Mỗi truy vấn: $q$ phép cộng, sắp $g$ số."; "Chi phí: $mt$ bộ đếm; $t$ phép băm mỗi phần tử, truy vấn."; "Chi phí: $O(\Lambda)$ mỗi phần tử, $\Lambda$ điểm đang giữ."; rút dòng ý tưởng và đầu vào để giữ trung vị |
| trung bình | `s03-17` | câu nối 3 → 4 chỉ ở ghi chú diễn giả | thêm "Ba cấu trúc đếm cả dòng: $f_{\mathrm a}=5$; 8 vị trí cuối chỉ có 3 lần $\mathrm a$." (37/40) |
| trung bình | `s03-15` | thiếu giả thiết trên mặt trang | phát biểu có "Dòng cố định, mỗi phần tử cộng 1"; "nửa ngưỡng 0,1% của dòng" và "$u$ cố định trước khi chọn hàm băm" sang ghi chú diễn giả |
| trung bình | `s03-09`, `s03-07` | thiếu "độc lập" | "trung bình $s$ biến độc lập: $1\,304/s$"; listing "rút I₁, …, Iₛ độc lập, đều trên {1, …, r}" (cột trái 8 dòng) |
| trung bình | `s04-01` | thiếu bước chuồng bồ câu | thêm "$2^N$ cửa sổ, dưới $2^N$ trạng thái: có hai chung $\sigma$."; phát biểu rút thành "Tất định, dưới $N$ bit: có dòng sai $y_N$."; 30/30h; mục 4 cập nhật |
| trung bình | `s05-06`, mục 4 | chuỗi kết luận Định lý 09.39 không nhãn, không "Trực quan." | nhãn (1) "$\Lambda$ điểm, mỗi điểm $\ge\theta$", (2) "tổng trọng số" với `.formula-legend`; "Trực quan. Tổng trọng số bị chặn, nên ít điểm lớn."; chỉ số tổng viết $\widehat D_r(u)\ge\theta$ thay cho chữ trong `\text{}`; dòng "(a) quy nạp …" sang ghi chú diễn giả (44/50); thêm hàng ở bảng công thức trung tâm |
| nhẹ | `s04-04`, mục 4 | cột phải listing DGIM 15 dòng; số dòng ghi sai | bỏ dòng trống trước TRUY-VẤN-DGIM: hai cột 14 dòng; sửa bảng listing mục 4 (`s02-05` 12/7, `s03-07` 8/9, `s04-04` 14/14, `s05-04` 9/9) và ghi chú diễn giả các trang listing |
| nhẹ | `s02-05`, `s02-06`, `s02-08`, `s02-09`, `s03-14`, `s03-16`, `s04-11`, `s07-10` | tô màu không có biểu diễn thứ hai (NT32) | bỏ macro `\tA`, `\tC`, `\tD` ở các trang này và ở hàng tương ứng của mục 4; giữ màu ở trang có hình hay bảng cùng màu |
| nhẹ | `s04-11`, mục 4 | nhãn 7 âm tiết; tham chiếu trực quan | "(2) phần của $b^*$ trong hậu tố"; ô trực quan của Định lý 09.19 trỏ `s03-07` |
| nhẹ | `s04-10`, H15 | $\mu$ chưa có ký hiệu trên mặt trang | thêm "**Ký hiệu:** $\tD{\lvert b^*\rvert}=2^\mu$" và nhãn "cỡ 2^μ" trên H15 |
| nhẹ | `s07-11` | đề thiếu điều kiện | thêm "không bit 1 nào của các thùng này rời cửa sổ" vào hộp đề; bỏ câu đó khỏi ghi chú diễn giả |
| nhẹ | H12 | khoảng 10 nhãn | bỏ "r−24", "r", "6 bit 1 cũ hơn": 7 nhãn; vị trí và 6 bit 1 cũ hơn ở ghi chú diễn giả |
| nhẹ | mục 10 | trung vị sát trần; trang có hình 26–30 | trung vị giữ 30/30 sau mọi dòng thêm; trang có hình giữ chữ, lý do ở mục 12.3; điểm chờ 2, 9 ở mục 14 |
| nhẹ | `s01-06`, `s01-07` | phép tính 59 lặp hai trang | `s01-06` chỉ còn "Số phần tử khác nhau: 4; $\mathrm a$ ba lần trong 8 vị trí cuối."; 59 ở `s01-07` |
| nhẹ | `s06-02` | cột lệch P4 | cột cuối "Chi phí" (bộ nhớ và thời gian mỗi phần tử); cột "Đại lượng" giữ, lý do ở mục 12.3 |
| nhẹ | `s01-01` | số âm tiết luận đề; câu khái quát | chấp nhận: luận đề mới do điều phối viên chọn, "Bộ nhớ nhỏ hơn dòng dữ liệu rất nhiều vẫn đủ để đếm gần đúng có bảo đảm." (18 âm tiết); ghi chú diễn giả bìa thêm số của Count-Min; điểm chờ 8 đóng |

## 17. Phản hồi vòng 1 (2026-12-23)

Nguồn: tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong1.md` và bản phân loại của điều phối viên. Mọi chỗ "không rút ra được từ trang chiếu" đã sửa trên mặt trang dự kiến; số đo sau sửa ở mục 10 (0 vượt trần, trung vị phần giảng 30, cả deck 30; 72 + 14 trang).

| báo cáo | trang | góp ý | đã làm |
|---|---|---|---|
| mạch 1, toàn bài Đ1 | `s01-05` | câu hỏi trung tâm không có giá của lời giải chính xác | bảng hai cột "Yêu cầu", "Đếm chính xác cần" (512 MiB, $d$ bộ đếm, 125 MB) và câu hỏi "ít bộ nhớ hơn rất nhiều thì đếm sai bao nhiêu?" |
| mạch 1, Đ2 | `s01-06` | bốn câu hỏi và đáp số rời hình | danh sách đánh số, đáp số hiện dần (mạch mở đầu); khẳng định "Câu cuối cần vị trí." |
| mạch 1, Đ3 | `s01-07`, `s01-08` | $0^0=0$; $F_0$, $F_1$ là gì; giá của đếm chính xác | quy ước trong công thức hiển thị; "$F_0=d$ phần tử khác nhau; $F_1=r$, độ dài dòng."; "Đếm chính xác: IPv4 cần 512 MiB." |
| mạch 1, Đ4, Đ14 | `s01-04`, `s01-10`, `s01-13` | ứng dụng tách khỏi bài toán; trang "Nội dung" không cho thấy hai bài toán | lưới hai cột "Trên toàn dòng" / "Trong cửa sổ"; mỗi bài toán một bảng ứng dụng ngay sau ví dụ của nó (trang mới `s01-10`; `s01-13` thêm nhân Linux) |
| mạch 1 | `s01-11`, `s01-12` | đầu ra của bài toán 2 không có giá; câu hỏi thiếu lý do | "Đếm chính xác: $N=10^9$ cần 125 MB."; H3 xếp ba hàng như bảng vết; lời giải "bộ đếm tổng không biết, phải nhớ vị trí" |
| mạch 2, Đ5 | `s02-01`, `s02-03`, `s02-04` | tính chất không nối sang ý tưởng; đuôi dài hiếm vì sao | dòng "Ít bộ nhớ hơn thì phải cho phép sai, băm ngẫu nhiên."; tiêu đề `s02-03` dạng câu; giả thiết băm lý tưởng ghi rõ $h(u_1),\ldots,h(u_d)$; dòng "Trực quan." về mỗi bậc còn một nửa |
| mạch 2, Đ6 | `s02-06` | câu hỏi lộ đáp án, không nhắm hiểu sai thật | câu hỏi mới ở $r=4$ ($\mathrm b$ lặp: 0, 2 hay 3); cột $2^R$ và $d$ thật; câu nối sang mạch 3 ở ghi chú diễn giả và keys `s03-00` |
| mạch 2 | `s02-07` – `s02-11` | điểm cài đặt rời; $\lambda$ chưa nghĩa; H6 là đường $\Pr[R\ge\ell]$ khó đọc | bốn điểm cài đặt ngắn; "lệch $\lambda\ge2$ lần"; H6 thành phân phối của $2^R$ tám cột với ba vùng (mục 9) |
| mạch 3, Đ7, Đ10 | `s03-01` – `s03-04`, `s03-15` | vai trò của trung bình và trung vị; $G$, $\eta$; $\kappa$, $\varepsilon$ chỉ có số | chú giải hạng tử ở `s03-01`; câu ý tưởng "Trung bình nhóm thoát lũy thừa của 2; trung vị bỏ nhóm lệch."; H8 thêm "không là 2^k"; $G=(d/\lambda,\lambda d)$ và $\eta$ trong công thức hiển thị; dòng diễn giải $r/\kappa$, $\varepsilon$ thay dòng số |
| mạch 3 | `s03-06` – `s03-10` | vì sao $2v-1$; ví dụ thiếu bước; hồ chứa không rõ | "Trực quan." về $1+3+\cdots+(2f_u-1)=f_u^2$; cả dòng với ba vị trí gạch dưới, cột bước *mở biến* / *tăng đếm*; dòng thay số ghép theo phần tử $25+16+9+9$; lệch chuẩn 61% và 6%; hồ chứa ghi đủ phép thay biến; lý do của $F_p$ |
| mạch 3 | `s03-11` – `s03-17` | ô chung không thấy trên hình; câu hỏi thiếu kết luận | H10 thành cột chồng $f_u$ + nhiễu; công thức hai hàm băm ở dòng hiển thị; ô bảng ghi thành phần; "$\mathrm b,\mathrm c,\mathrm d$ đúng"; dòng thay số $r/m=5$, $Z=3$ |
| mạch 4, Đ11 | `s04-01` – `s04-04` | $y_k$ chưa nhắc; ý tưởng sau định nghĩa; quy tắc 4 thiếu vế; thiếu khởi tạo | "Nhắc lại:" $y_k$; `s04-02` thành trang ý tưởng (6 cặp thay 25 bit; truy vấn cắt tối đa một thùng), H12 ghi cặp (cỡ, mốc phải); định nghĩa ở `s04-03`, quy tắc 4 viết đủ; dòng ý tưởng phép nhớ nhị phân; dòng giả thiết đầu listing |
| mạch 4 | `s04-05` – `s04-07` | lý do gộp hai thùng cũ nhất; H14 lộ đáp án; điểm cài đặt thứ tư | lời giải nêu quy tắc 6; H13 có dải bit và chip cặp; H14 thành chồng lớp dựng từ H12, dòng $b^*$ và "Thật: …"; điểm "Mỗi bước hết hạn tối đa một thùng."; vết DGIM trên dòng bit của $\mathrm a$ ở ghi chú diễn giả |
| mạch 4 | `s04-08` – `s04-12` | bất biến thiếu nửa; thiếu khởi tạo, kết thúc; lý do các cận; tốt nhất, xấu nhất; kiểm tra | **Bất biến**, **Khởi tạo**, **Duy trì**, **Kết thúc**; bảng chi phí ghi mốc 30 + mũ 5, $60\cdot35+30$, hàng bit 0, lý do khấu hao; trường hợp thừa nhất, thiếu nhất; $\pi\ge1$ ở `s04-11`; lời giải bài tập thành bảng, dòng kiểm tra |
| mạch 5, Đ12 | `s05-00` – `s05-04` | câu hỏi đến sau giới hạn; lợi ích truy hồi; điểm khó tự tính | lead mới; câu hỏi đứng đầu `s05-01`, H16 thêm hồ sơ trọng số và vạch "cắt"; H17 "cùng tổng 10"; bài toán trước ví dụ, hàng "tuổi cuối"; câu ý tưởng hai nửa; nhãn (1), (2) trong listing nối truy hồi |
| mạch 5 | `s05-05` – `s05-07` | câu hỏi lộ đáp án; hàng 7–13 chung chung; thiếu bất biến | câu hỏi ở $r=14$ (1, $3/2$ hay 2); hàng 3 ba lượt theo bước; hàng 7–13 cụ thể; dòng "Cuối dòng"; bất biến và dòng "Diễn giải:"; lời giải bài tập thành bảng, dòng kiểm tra |
| mạch 6, A1–A8 | `s06-01` – `s06-05` | vấn đề trung tâm sau bảng; bảng không kể đủ thuật toán; H18 hai thang; câu hỏi lời giải không lý do | thứ tự mới: vấn đề trung tâm (H18 một trục log, hai ngoặc tỷ số), câu hỏi tổng hợp (bảng hiện theo hàng, cột "Đại lượng"), hai bảng thuật toán (ý tưởng, bảo đảm, bộ nhớ với số của bài), bảng giả thiết với cột "Bỏ đi thì" hiện dần (gộp trang tự kiểm tra; câu ôn 1 sang `s06-06`) |
| mạch 7 | `s07-00` – `s07-13` | lời giải thiếu hình, bảng, tên thủ tục; thiếu "Nhắc lại" | lead mới; "Nhắc lại:" ở trang đề 09.7, 09.8, 09.9, 09.12; 09.15 hai trang lời giải (phép chuyển ở dòng hiển thị, dấu của lượng đổi, nhãn hạng tử, thứ tự (c), kiểm tra); 09.8 bảng giá trị băm nhị phân và dòng "Diễn giải:"; 09.9 hàng $2v_i-1$ và bảng theo phần tử; 09.11 gọi tên *tìm thùng biên*, *cộng thùng*, phân rã $T+\pi$, hình H19; 09.12 bảng theo bước có *thêm thùng*, *gộp dây chuyền*, dòng kiểm tra |

## 18. Đề xuất vòng 1 chưa làm (cho tác giả)

| báo cáo | trang | đề xuất | lý do chưa làm |
|---|---|---|---|
| toàn bài Đ8, mạch 3 | `s03-06b`, `s03-10` | trang mới "Vì sao $2v-1$" (hình vuông lớp), bỏ `s03-10` | thêm và bỏ trang là thay đổi cấu trúc; phần giảng đã 72 trang; ý $2v-1$ nằm ở dòng "Trực quan." `s03-07` và dòng thay số `s03-09` |
| mạch 3 | `s03-01`, `s03-12` | tách `s03-01` thành hai trang; gộp `s03-12` với trang khác | thêm, gộp trang (cấu trúc; trần 72) |
| mạch 2 | `s02-09`, `s02-11` | gộp hai trang ngưỡng, thêm trang chi phí riêng | cấu trúc; chi phí đã ở `s02-07` |
| mạch 2 | `s02-07` | chi phí trung bình "dưới 2" phép mỗi phần tử | ghi chú không có số này (P1); cần tác giả bổ sung ghi chú trước |
| mạch 2 | `s02-05` | nhãn bước "▷ chưa đọc gì" cho khởi tạo | nhãn bước phải trùng nhãn in nghiêng của ghi chú (GC29); ghi chú không có nhãn này |
| mạch 2, Đ13 | `s02-12` | thêm ý (b) "mỗi lần gọi $h$ trả chuỗi mới thì $R$ đo gì?" | Bài tập 09.2 của ghi chú không có ý (b); ý này đã ở hàng Flajolet–Martin của `s06-05` |
| mạch 4 | `s04-10`, `s04-11`, trang mới | gộp hai trang sai số, thêm trang "Cải tiến: nhiều thùng hơn mỗi cỡ" (Nhận xét 09.41) | cấu trúc; ghi chú xếp Nhận xét 09.41 vào đọc thêm; nội dung ở ghi chú diễn giả `s04-10` |
| mạch 4 | H15, `s04-08` | tầng thứ hai $k=10$ trên H15; H13 lớp 2 thu nhỏ trên `s04-08` | H15 vượt 7 phần tử có nhãn; hình trên `s04-08` hạ trần xuống 30 trong khi trang đo 48 |
| mạch 4 | `s04-07` | vết DGIM trên dòng bit của $\mathrm a$ trên mặt trang | trang sẽ vượt trần và thêm ví dụ thứ hai trong mạch (NT23); số ở ghi chú diễn giả và mục 9 |
| mạch 5 | `s05-03` | hình H19 điểm của bốn phần tử | trang đo 40/40; có hình thì trần 30; thay bằng hàng "tuổi cuối" của bảng |
| mạch 5 | `s05-06` | dòng "Bỏ *nhân suy giảm*: giữ $r$ điểm" trên mặt trang | trang đo 49/50; dòng ở ghi chú diễn giả |
| mạch 6 | trang mới H19 | trang "Năm cấu trúc trong một hình" | thêm trang (trần 72); cột "Ý tưởng" của `s06-03`, `s06-04` chở cùng ý |
| mạch 6 | `s06-02` | (b) "IP bất kỳ, hỏi sau"; thêm (d) "IP nào đang gửi nhiều gần đây" | lời văn ba yêu cầu theo câu hỏi ôn cuối chương 2 của ghi chú ("một địa chỉ cho trước"); đổi (b) và thêm (d) cần sửa ghi chú trước (đề xuất cho tác giả: ghi rõ (b) là địa chỉ được hỏi sau, thêm (d) phần tử phổ biến) |
| toàn bài Đ9 | `s03-14` | chồng hình H20 `cm-bang-run-0..6.svg` thay bảng vết | trang ▶ dùng bảng vết theo NT30; hình hạ trần xuống 30, trang đo 28 nhưng thêm bảy tệp; giữ bảng vết, ô bảng ghi thành phần |
| mạch 7 | `s07-04`, `s07-05` | hình H19 hai biểu đồ cột "đều nhất" / "lệch nhất" cho 09.15 | hình hạ trần xuống 30; hai trang đo 39/40; H2 ở `s01-09` đã vẽ cùng ý cho $r=100$ |
| mạch 7 | `s07-01`, `s07-02` | thay 09.7 bằng một bài chạy Count-Min | đổi danh sách recitation của bản giao việc; `exercises.md` chỉ có Count-Min ở phần thực hành 09.20 |
| mạch 7 | `s07-06` | thêm câu (d) "so với số phần tử phân biệt" | đề phải khớp `exercises.md` (BT-DSFA-11); phép so với $d=7$ ở dòng "Diễn giải:" của lời giải |

## 19. Phản hồi vòng 2 (2026-12-23)

Nguồn: tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong2.md` và bản phân loại `phan-loai-sb-v2.md` của điều phối viên. Thứ tự sửa: mạch 6, mạch 7, mạch 1, rồi mọi chỗ "không rút ra được" ở mạch 2–5. Số đo sau sửa ở mục 10 (0 vượt trần, trung vị phần giảng 30, cả deck 30; 72 + 14 trang; mọi nhãn hình ≤ 5 âm tiết).

| báo cáo | trang | góp ý | đã làm |
|---|---|---|---|
| mạch 6, toàn bài | `s06-01` | H18 chưa kể bảo đảm; tỷ số không gắn yêu cầu | H18 hai khung theo yêu cầu, mỗi khung có thanh cấu trúc, thanh đếm đúng, ngoặc tỷ số và bảo đảm ("lệch > 8 lần: ≤ 0,0029", "sai ≤ 50%: chắc chắn"); dòng Count-Min $14\,000$ bộ đếm; khẳng định "Nhỏ hơn đếm đúng hơn 469 nghìn lần." |
| mạch 6 | `s06-02` | câu hỏi không nói chọn trong những gì; cột "Đại lượng" không cho lý do | "chọn trong năm thuật toán"; bảng "Yêu cầu, Đếm gì, Thuật toán" ($F_0$ toàn dòng; $f_u$ toàn dòng; $y_k$ của dòng bit “IP này”) |
| mạch 6 (trực quan hóa 6) | `s06-03`, `s06-04` | bảng không kể lại cách chạy và vì sao đúng | cột "Cách chạy" (tên bước của listing) và "Vì sao đúng" (bất biến hay cận một dòng); năm hình bước H20 ở đầu ô "Cách chạy", mỗi hình dùng lại ví dụ chính của mạch nó |
| mạch 6 | `s06-05` | phản ví dụ không có số | cột "Bỏ đi thì" bằng số của bài (kỳ vọng 93, thật 59; đoán 5, thật 2; …) |
| mạch 6 | `s06-06` | bài về nhà rời mục tiêu | danh sách bài về nhà theo thứ tự mục |
| mạch 7 | `s07-00` – `s07-13` | sợi chỉ chung; lời giải thiếu tên bước, bảng, công thức | lead "Tính đáp số đúng, rồi chạy tay ba cấu trúc và so với đáp số đó."; Quyết định về mục tiêu 4, 6 ở đầu mạch; 09.7 công thức đếm cặp có thứ tự; 09.15 số của (c) vào công thức hiển thị và dòng "Diễn giải:"; 09.8 bảng chín cột theo thứ tự dòng, *đo đuôi*, *giữ đuôi dài nhất*, khoảng $(d/4,4d)$, lý do hai hàm hỏng; 09.9 "Nhắc lại:" đủ biến AMS, lý do của trung bình, công thức $2v_i-1$ theo cặp; 09.11 công thức có nhãn (1)–(3), cận 50% gọi tên, H19 nhãn "1 trong 2", "1 trong 4"; 09.12 lượt gộp ở $r+2$, hai trạng thái cuối hiển thị |
| mạch 1 | `s01-02`, `s01-05`, `s01-07` – `s01-13` | giá đếm đúng không rõ giữ gì; $d$ chưa định nghĩa; H2 chỉ thấy $F_2$; H3 không thấy vị trí 16, 17 | cận hợp và độc lập vào dòng hiển thị; bảng "Đếm đúng giữ" ($2^{32}$ bit; bộ đếm 30 bit mỗi IP; $10^9$ bit mỗi IP); dòng thay số đánh dấu phần của $\mathrm a$; hai lời giải chính xác trong dòng giới hạn bộ nhớ; H2 hình vuông cạnh $f_u$ ("Số hình: $F_0$; bề rộng: $F_1$; diện tích: $F_2$."); dòng HyperLogLog; H3 hàng vị trí 1–17 và "tổng vẫn 5"; $86\,400$ giá trị của `AggregateFunction` |
| mạch 2 | `s02-02` – `s02-12` | khẳng định H5 không là kết luận của hình; $2^{-\ell}$ vì sao; ngưỡng không gắn $\lambda$ | hai trường hợp chuồng bồ câu; H5 bốn chuỗi, khẳng định đuôi dài nhất, phản ví dụ $2x\bmod32$; công thức $2^{L-\ell}/2^L$, bảng có cột $\ell=0$ và tên phần tử; tốt nhất của *đo đuôi*; dòng cuối `s02-08` là phản ví dụ khi bỏ tính tất định; (a)(b)(c) và dòng thay số $\lambda=4$ ở `s02-09`; H6 vạch "d/4", "4d"; dòng nối 4, 2, 8, 16, 4 |
| mạch 3 | `s03-00` – `s03-16` | vai trò của hai tầng gộp; hệ quả không nói trung vị của gì; chi phí AMS, thứ tự gọi | lead nêu 2, 8, 16; dòng ý tưởng chia việc trung vị / trung bình nhóm; chú thích chi phí `▷` trong listing; "mẹo trung vị (median trick)" lên tiêu đề, Hệ quả "trung vị $M$ của $q$ ước lượng", nhãn hạng tử của $\eta$; chú giải (1) "bù xác suất $1/r$", chú thích "tăng trước: không đếm đôi"; vị trí dưới chữ ở `s03-08`; "Nhắc lại:" `s03-11`; câu dẫn Markov liền công thức; việc của sinh viên có lời giải |
| mạch 4 | `s04-01` – `s04-10` | H11 lộ đáp số; "cỡ" dễ hiểu là số ô; H14 chỉ một lớp kết quả | H11 bỏ nhãn đếm, thêm "vẫn chung σ"; "cỡ là số bit 1, không phải số ô", H12 "+6 bit 1"; tiêu đề "Thùng và sáu quy tắc", tên "biểu diễn DGIM" trong định nghĩa; câu hỏi hai lựa chọn, ô mới sang lớp 1; H14 lớp 3 tách mốc phải và bit thật, dòng "Trực quan."; điểm cài đặt gộp; bước duy trì $\mathcal I_\chi\to\mathcal I_{\chi+1}$; "Tất định" trong định lý |
| mạch 5 | `s05-01` – `s05-07` | so sánh A, B không đọc được trên hình; điểm không tính lại được; bất biến thiếu lý do | H16 "A 1 < B 2", "A 6,51 > B 2"; "Trực quan." về không biên, không nhớ phần tử rời đi, "$=1/c$"; định nghĩa điểm trước bài toán, dòng hiển thị, hàng tuổi đủ; "bảng băm rỗng", chú thích bước trên dòng riêng; hàng 7–13 theo $x_{r-2}$, $x_{r-1}$, $x_r$, hàng 14 ba lượt, dòng cuối so với điểm thật; lý do của bất biến, cận 4 so với chạy tay giữ 2; hàng 1–2 và ô bằng ngưỡng viền đậm |

## 20. Đề xuất vòng 2 chưa làm (cho tác giả)

| báo cáo | trang | đề xuất | lý do chưa làm |
|---|---|---|---|
| mạch 1 | `s01-13`, cuối mạch 1 | dòng chuyển "(mạch 5)" cho nhân Linux; câu chuyển sang mạch 2 | câu chỉ đường trên mặt trang (VP: không câu chỉ đường); liên hệ ở ghi chú diễn giả |
| mạch 1 | `s01-06` | đánh số "Câu 1–3" và tách câu thứ tư | trang có hình đo 28/30; đánh số đã có ở danh sách, tách là thêm trang (trần 72) |
| mạch 2 | `s02-07` | chi phí trung bình "dưới 2" phép mỗi phần tử | ghi chú không có số này (P1); đã bác ở vòng 1 |
| mạch 3 | `s03-10` | viết lại trang hồ chứa thành hình | trang đo 38/40; có hình thì trần 30; đổi trang là cấu trúc |
| mạch 3 | `s03-12` | dòng "đều chưa đủ" kèm phản ví dụ | phản ví dụ thứ hai trong mạch (NT23); trang đo 39/40 |
| mạch 3 | `s03-05` | thêm "vì $G$ là khoảng" vào bước đầu | trang ý tưởng chứng minh đo 48/50; lý do ở ghi chú diễn giả |
| mạch 3 | `s03-06b` | trang mới "Vì sao $2v-1$" | thêm trang (trần 72); đã bác ở vòng 1; ý ở `s03-07` và công thức đếm cặp `s07-09` |
| mạch 4 | `s04-09` | đưa chi phí lên trước tính đúng | thứ tự NT-DSFA-14 (thuật toán, ví dụ, cài đặt, tính đúng, chi phí) |
| mạch 4 | `s04-11` | dòng cải tiến "nhiều thùng hơn mỗi cỡ" | Nhận xét 09.41 thuộc đọc thêm của ghi chú; đã bác ở vòng 1 |
| mạch 4 | `s04-05` | bảng nhớ (carry) cạnh hình | trang có hình đo 30/30 |
| mạch 4 | `s04-07` | ví dụ thùng hết hạn trên mặt trang | vượt trần 30 cho trung vị phần giảng, ví dụ thứ hai trong mạch (NT23); đã bác ở vòng 1; số ở ghi chú diễn giả |
| mạch 4 | `s04-12` | dòng kiểm tra theo chữ số nhị phân | trang đo 38/40; kiểm tra tổng cỡ đã có |
| mạch 5 | `s05-01` | câu hỏi và dòng kết luận thêm | trang có hình đo 30/30 |
| mạch 5 | `s05-04` | ý tưởng hai câu | NT17: không đoạn hai câu ngoài hộp; ý ở nhãn (1), (2) của listing |
| mạch 6 | `s06-05` | cột thứ ba "Dùng ở đâu" | trang đo 60/60 |
| mạch 7 | `s07-12`, `s07-13` | đổi 09.12 lấy 09.20 (Count-Min) | đổi danh sách recitation của bản giao việc; 09.20 là nhiệm vụ thực hành chạy mã |
| toàn bài | `s03-04` | việc của sinh viên với $q=11$ | trùng Bài tập 09.3 (b) giao về nhà; thay bằng $\eta(6)$ |

## 21. Phản hồi vòng 3 (2026-12-23) — chốt sau 3 vòng

**Trạng thái: chốt sau 3 vòng.** Điểm vòng 3: toàn bài 8,5–9; mạch 1–5: 7,5–8,5; mạch 6: 7,5–8,5; mạch 7: 8–8,5; chưa phần nào đạt điều kiện dừng. Lượt này chỉ sửa mục nhỏ theo tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong3.md`: chỗ "không rút ra được" trên mặt trang, nhãn hình, khẳng định của hình, giả thiết thiếu, số liệu. Ưu tiên mạch 6 và mạch 1. Đề xuất cấu trúc ở mục 22. Số đo ở mục 10: 0 vượt trần, trung vị phần giảng 30, cả deck 30; 72 + 14 trang; mọi nhãn ≤ 5 âm tiết; listing hai cột ≤ 37 ký tự mỗi dòng, mỗi cột ≤ 14 dòng (hai listing một cột `s03-02`, `s03-13` rộng tới 56 ký tự, như các vòng trước).

| báo cáo | trang | chỗ "không rút ra được" hay góp ý | đã làm |
|---|---|---|---|
| mạch 6 | `s06-01` | $r$ không nhắc; vì sao Count-Min; giả thiết chung chung; đơn vị khác mạch 1 | "IP hỏi sau: Count-Min $14\,000$ ô; thừa quá 0,1% số yêu cầu: xác suất $\le0{,}01$."; "**Giả thiết:** FM: băm lý tưởng." (Count-Min dùng họ phổ dụng); H18 khung dưới "một IP, 10^9 cuối", nhãn "= 512 MiB", "= 125 MB" khớp bảng giá `s01-05`; "Mục đích" thành ba yêu cầu |
| mạch 6 | `s06-02` | hộp không kể năm tên; lý do (b) | hộp kể năm thuật toán; hàng (b) "lượt một IP, hỏi sau"; cột "Chọn" |
| mạch 6 | `s06-03` | bước băm, bước trung vị; $r$, $t$; "đuôi $\ell$ cần $2^\ell$" đọc như chắc chắn | tiêu đề "Tổng kết: đếm trên toàn dòng"; "băm, giữ đuôi dài nhất $R$; 21 hàm: trung vị"; "đuôi $\ell$: khoảng $2^\ell$ phần tử"; "trả độ dài × $(2v-1)$"; "7 hàng lớn: $\le2^{-7}$"; "thừa quá 0,1% độ dài"; H20 nhãn "h(c)", "15·7 = 105", ô AMS không chữ |
| mạch 6 | `s06-04` | $T$ không nhắc; hình phổ biến không dùng ví dụ của mạch | tiêu đề "Tổng kết: đếm trong cửa sổ"; "$T$: thùng mới hơn"; "ngưỡng $\theta$"; H20 dựng từ H14 ("T = 4", "+ 4/2") và hàng 3 của `s05-05` ("× (1 − c)", "xóa") |
| mạch 6 | `s06-05` | $Y_j$, $h_1$ đứng một mình; "đoán 5" từ đâu | "ước lượng độc lập", "chung hàm băm", "băm lại: $R$ theo độ dài", "đoán $1+8/2=5$" |
| mạch 6 | `s06-06` | "cuối chương 1" đọc sai | "câu 1 của câu hỏi ôn cuối chương" |
| mạch 1 | `s01-06` | H1 lộ đáp số | H1 thành chồng lớp ba lớp, ô tô hiện cùng fragment đáp số |
| mạch 1 | `s01-07` | "bậc cao nhấn phần tử lặp nhiều" không thấy được | dòng thay số có phần của $\mathrm a$ ở cả ba mômen; "**Trực quan.** Phần của $\mathrm a$: $1/4$, $5/15$, $25/59$, tăng theo bậc." |
| mạch 1 | `s01-09` | vai của $F_2$; mười ô nhỏ không đếm được | "Chỉ $F_2$ tách hai dòng: một vuông gần trọn diện tích."; H2 "rộng 100" dưới cả hai bảng, "mười ô cạnh 1" |
| mạch 1 | `s01-10`, `s01-11`, `s01-13` | "đuôi" chưa định nghĩa; đặc tả bài toán 2 thiếu giới hạn bộ nhớ; cột "Bài toán" ghi tham số cửa sổ | "HyperLogLog: mỗi nhóm giá trị băm một Flajolet–Martin."; "Nhớ ít hơn nhiều so với $N$ bit."; cột "Cửa sổ" (bù trung vị: `s05-05` về 30) |
| mạch 2 | `s02-02`, `s02-03`, `s02-10`, `s02-11` | giả sử phản chứng; hệ quả của $2x\bmod32$; bước sinh ra $\lambda/2$ | H4 "σ: dưới |U| bit"; "$2^{\tA R}\ge2$ dù $d=1$", H5 "h⁽¹⁾, 5 bit"; dòng $d\,2^{-\ell_2}\ge\lambda/2$ trong khối hiển thị; việc của sinh viên đọc ba vùng |
| mạch 3 | `s03-04`, `s03-11` | kết luận $(4\eta)^{q/2}$ chỉ có số | dòng thay số $\Pr[M\notin G]\le(4\eta)^{q/2}$, $4\eta\approx0{,}573$; H10 "mỗi hàng một hàm" |
| mạch 4 | `s04-01`, `s04-06`, `s04-00` | "vẫn chung σ" sai nghĩa; vì sao một nửa; "thật 5" trong chữ | H11 "chung σ′", "cùng đáp số"; H14 "1 tới 4 bit", chip chỉ từ lớp 1; $y_{10}=5$ vào dòng thay số, "đoán nửa, thừa 1"; ghi chú diễn giả `s04-00` "mỗi IP" thay "mỗi URL" |
| mạch 5 | `s05-03`, `s05-05`, `s05-06` | $\theta$ không có giá trị; việc của sinh viên có đáp số in sẵn | nhãn hàng "$c=1/2$, $\theta=1/2$"; câu hỏi `s05-05` gọn; việc mới $c=10^{-6}$, $\theta=1/10$ (cận $10^7$, 10%) |
| mạch 7 | `s07-00`, `s07-10`, `s07-13` | lead không nêu cấu trúc; trang đề thiếu công cụ; ô "—" che dây chuyền | lead nêu Flajolet–Martin, AMS, DGIM; công thức truy vấn hiển thị ở `s07-10`; ô "8, 4, 4, 2, 2, 2, 1" và "8, 4, 4, 4, 2, 1" |

## 22. Đề xuất cho tác giả (sau vòng 3, không làm)

| báo cáo | trang | đề xuất | lý do không làm |
|---|---|---|---|
| mạch 6 | `s06-01`, `s06-02` | đổi chỗ: câu hỏi tổng hợp trước vấn đề trung tâm | đổi thứ tự cụm; thứ tự hiện tại là quyết định vòng 1 (NT15: vấn đề trung tâm trả lời trước các bảng) |
| mạch 6 | `s06-02` | thêm hàng (d) "IP nào gửi nhiều gần đây", phần tử phổ biến | trang 40/40; câu hỏi ôn 2 của ghi chú không có ý này, cần sửa ghi chú trước |
| mạch 6 | `s06-03`, `s06-04` | vai "chính, phụ, cải tiến", thời gian mỗi phần tử, $2\cdot10^6$ điểm trong bảng | hai trang đo 60/60; thời gian ở bảng chi phí từng mạch; $2\cdot10^6$ ở `s05-06` |
| mạch 1 | `s01-05`, `s01-08` | đổi "IP" thành "URL"; "mỗi địa chỉ một bit"; "Đầu vào:" và câu hỏi $d=1\,000$ ở `s01-08` | đổi tình huống xuyên suốt (mạch 1, 6); hai trang đo 40/40 |
| mạch 1 | `s01-06` | "Câu 1–3: số lần; câu 4: vị trí." | trang có hình đo 28/30, câu mới thêm 4 |
| mạch 1 | `s01-13` | hàng Linux theo truy hồi, dòng "Kết luận:" | trang 40/40 |
| mạch 2 | `s02-04`, `s02-07`, `s02-08` | nhãn (3) cho $2^{L-\ell}$; hai điểm cài đặt mới; mục đích phép gộp | `s02-04` 40/40, `s02-08` 48/50; điểm "kiểm $0^L$" cần tác giả xác nhận theo mã |
| mạch 3 | `s03-05`, `s03-08`/`s03-09`, `s03-10`, `s03-12`, `s03-16` | "trái hoặc phải"; nối 55 với 59; viết đủ hồ chứa; $Z_j$ bằng lời, lý do họ phổ dụng | các trang 38–49 trên trần 40–50; viết lại `s03-10` là đổi cụm |
| mạch 4 | `s04-02`, `s04-08`, `s04-09`, `s04-00` | dòng "gấp đôi: khoảng $\log_2N$ cỡ"; bất biến đủ vế và bước xóa; lý do cận trong bảng chi phí; lead có 125 MB | `s04-02` 30/30, `s04-08` 50/50, `s04-09` 40/40; lead mới cần đo trần 16 âm tiết |
| mạch 5 | `s05-01`, `s05-02`, `s05-04`, `s05-06`, `s05-07` | câu thường thay "Câu hỏi:"; dòng "Trực quan." mới; dòng ý tưởng và chi phí; bảng $c$, $\theta$; dòng kiểm tra mới | hai trang có hình 30/30; `s05-06` 49/50; thay "Câu hỏi:" đổi câu hỏi của mạch |
| mạch 7 | `s07-02` | hình mới H21 lưới cặp $9\times9$ | thêm hình và hạ trần trang xuống 30 |
| mạch 7 | `s07-05` | đặt H2 lên trang lời giải 09.15 | trang thành trang có hình, trần 30, trang đo 38 |
| mạch 7 | `s07-07`, `s07-09`, `s07-11` | kết luận trong khối hiển thị, Diễn giải dài hơn, phép tính $189/9$, dòng sai số | `s07-11` đã ba công thức hiển thị; `s07-07`, `s07-09` sát trần; đổi Diễn giải cần đo khi dựng deck |
