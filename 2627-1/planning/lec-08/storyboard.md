# Storyboard Bài 08 — Dòng dữ liệu: mô hình, lấy mẫu và lọc (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 08 (bản cũ, mã trang P/K/R/B/C/X, còn trong lịch sử git). Deck dựng lại toàn bộ, `data-slide-id` mới dạng `lec08-sKK-mm` (NT-DSFA-16 g); deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` (giữ tên tệp; dựng lại toàn bộ nội dung).
- **Nguồn nội dung (P1):** `materials/lec-08/lecture-note.md` (bản công bố 2929819, dải bài tập cập nhật ở d7c7cd0); `materials/lec-08/exercises.md` (d7c7cd0, Bài tập 08.8–08.18); gói thực hành `materials/lec-08/code/` (`mo_hinh_dong.py`, `lay_mau_theo_khoa.py`, `nguong_giam_dan.py`, `ho_chua.py`, `bloom.py`, `chon_k.py`, `du_lieu.py`, `bo_dem.py`, `check_practice.py`). Sách: MMDS ấn bản 3, Chương 4 (Leskovec, Rajaraman, Ullman 2020); BHK §6.1, §6.6 (Blum, Hopcroft, Kannan 2018). Khi ghi chú khác `outline.md`, dùng ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-6 … NT-DSFA-16 (đặc biệt NT-DSFA-14: trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"; NT-DSFA-16: trần 72 + 14, trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết), VP-DSFA-1, -4, -6, -8, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-08/outline.md` §2–§4, §6, §9, §11 (dàn ý dựng lại 2026-12-23). Chỗ storyboard lệch dàn ý ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại: gói mã chạy `check_practice.py` ("Mọi phép kiểm của Bài 08 đều đạt.") cùng phép tính bổ sung ở mục 9.

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14** (hai bài toán): 1 Mở đầu (khung NT11 cộng mô hình dòng một lượt của ghi chú §1.1–§1.3 và bước 1–3 của hai bài toán, §1.4); 2 Lấy mẫu theo đơn vị thống kê: mẫu theo khóa; 3 Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa; 4 Lọc thành viên: bộ lọc Bloom; 5 Chọn số hàm băm và cỡ mảng bit; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú (NT2, NT10); tên mạch 1 trên trang "Nội dung" là "Mở đầu: dòng dữ liệu một lượt và hai bài toán" (ghép "Mở đầu" của khung với tên mục `##` 1).
2. **Số trang: 72 + 11** (≤ 72 + 14 của NT-DSFA-16 a). Mạch 1: 15; mạch 2: 13; mạch 3: 15; mạch 4: 13; mạch 5: 9; mạch 6: 7; recitation 11. Dàn ý §4.2 dự kiến 12, 15, 15, 14, 9, 5 (70) và 12 trang recitation; chỗ lệch và lý do ở mục 12.1.
3. **Bài toán, thuật toán chính, cải tiến (NT-DSFA-16 d):**
   - bài toán lấy mẫu theo đơn vị thống kê (Định nghĩa 08.4): lời giải đơn giản không hợp là lấy mẫu từng bộ (Mệnh đề 08.6, chỉ là bước tính chất); thuật toán chính LẤY-MẪU-THEO-KHÓA (TRÍCH-KHÓA, SO-NGƯỠNG), vòng đầy đủ; cải tiến 1 LẤY-MẪU-NGƯỠNG-GIẢM (HẠ-NGƯỠNG), vòng rút gọn có bất biến; cải tiến 2 HỒ-CHỨA (NẠP-HỒ, RÚT-VỊ-TRÍ), vòng gần đầy đủ vì có định lý chính (Định lý 08.17);
   - bài toán lọc thành viên (Định nghĩa 08.5): thuật toán chính XÂY-BLOOM (BĂM-K, ĐẶT-BIT) và KIỂM-TRA-BLOOM (ĐỌC-BIT), vòng đầy đủ; cải tiến CHỌN-K (Định lý 08.28, Hệ quả 08.29) và ĐỊNH-CỠ-BLOOM (Mệnh đề 08.31, Thuật toán 08.32), vòng rút gọn;
   - thuật toán phụ GIÁ-TRỊ-LỚN-NHẤT (KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI; Thuật toán 08.2) ở mạch 1, vòng rút gọn: ý tưởng, listing, chạy tay, chi phí.
4. **Listing (NT-DSFA-14 bước 6):** sáu trang listing (`s01-08`, `s02-07`, `s03-03`, `s03-10`, `s04-04`, `s05-05`), mỗi thủ tục của ghi chú một listing, tên viết hoa trùng khối thuật toán của ghi chú và trùng tên hàm Python của gói (mục 4). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ; chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên.
5. **Ví dụ chạy tay (▶):** bảy trang, mỗi trang ngay sau listing của nó: `s01-09` (Ví dụ 08.2), `s02-08` (Ví dụ 08.6), `s03-04` (Ví dụ 08.8), `s03-11` (Ví dụ 08.10), `s04-05` (Ví dụ 08.12), `s04-06` (Ví dụ 08.13), `s05-06` (Ví dụ 08.18). Dữ liệu chỉ lấy từ ghi chú: dòng cảm biến tám số, năm bộ của An, Bình, Chi, dòng `a, x, c, y, z`, mảng 11 bit với $S=\{25,159,585\}$, ví dụ lọc thư. Các trang này mang `data-handrun="true"`; ngoài chúng, fragment chỉ ở mạch 1 (`s01-06`, `s01-12`, `s01-14`, `s01-15`; vòng 2, 3) và mạch 6 (`s06-04`) theo NT-DSFA-16 c.
6. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" cho hai thuật toán chính (`s02-09`, `s04-07`), lấy từ ghi chú §2.3, §4.3 và mã gói; không mã Python trên mặt trang (NT-DSFA-16 e). Các cải tiến đi vòng rút gọn, điểm cài đặt của chúng (chỉ mục có thứ tự cho HẠ-NGƯỠNG, ô đánh số từ 0 và bộ sinh có hạt giống cho HỒ-CHỨA, `p_xap_xi` cho ĐỊNH-CỠ-BLOOM) ở ghi chú diễn giả.
7. **Ứng dụng (bước 3):** một bảng `s01-15` cho cả hai bài toán, mỗi hàng một hệ thống mà ghi chú dẫn: OpenTelemetry `TraceIdRatioBased`, Dropwizard Metrics `UniformReservoir`, Apache Cassandra và RocksDB (bộ lọc mỗi tệp dữ liệu); máy tìm kiếm của MMDS §4.2.1 là ví dụ chạy suốt bài, không là hàng của bảng (vòng 1); nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo". Không số liệu hiệu năng; không dùng các hệ thống dàn ý đã loại (ClickHouse, PostgreSQL `ANALYZE`, PostgreSQL `bloom`) vì ghi chú công bố không dẫn chúng (NT1, P8).
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-12` (lời giải ở fragment); mạch 2 `s02-05` (lời giải `s02-06`); mạch 3 `s03-04` ▶ (một bước chạy tay); mạch 4 `s04-06` ▶ (một bước chạy tay); mạch 5 `s05-06` ▶ (một bước chạy tay); mạch 6 `s06-04` (câu hỏi tổng hợp, lời giải ở fragment) và `s06-05` (tự kiểm tra, đáp án ở ghi chú diễn giả); recitation mỗi bài một "Câu hỏi (Bài tập 08.k):".
9. **Bài tập cuối mạch (bước 10):** 08.2 (`s02-12`), 08.4 (`s03-14`), 08.6 (`s04-12`), 08.7 (`s05-08`), mỗi bài có "Lời giải:" trên mặt trang; 08.1, 08.3, 08.5 chỉ ở dòng bài tập về nhà (`s06-06`); recitation 08.15, 08.9, 08.10, 08.12, 08.14 (dàn ý §11.3 xếp 08.10 trước 08.9; vòng 1 đổi theo thứ tự mục của ghi chú, mục 12.1).
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ nguyên: **Bloom** (tên người), tên hệ thống, tên lớp và tham số (`TraceIdRatioBased`, `UniformReservoir`, `bloom_filter_fp_chance`), SSTable, SST.
11. **Hình:** 21 hình, 21 trang có hình, 30 tệp trong `2627-1/img/lec-08/` (18 tệp `*-slide.svg` và ba chồng lớp `-run-0..3.svg`), đặc tả ở mục 5; chưa vẽ ở bước này. Hình cũ của deck cũ (`mo-hinh-dong.svg`, `cau-truc-chuong.svg`, `bloom-pipeline.svg`, …) có nhãn dài hơn 5 âm tiết nên không dùng lại trên trang chiếu; hình của ghi chú (`note-*.svg`, `bai-toan-*.svg`, `reservoir-step.svg`, `phi-tieu-8-bia.svg`, `fpr-curve.svg`, `chia-mang-bit.svg`, `grades-hai-truong.svg`) giữ nguyên cho ghi chú và tệp bài tập (NT25: không sửa SVG của ghi chú). Hình của deck cũ không còn được trang nào dùng sẽ được điều phối viên quyết giữ hay xóa ở commit deck (mục 14).
12. **Mật độ (bộ đếm mô phỏng quy tắc `deck_lint.py`, mục 10; đo lại sau vòng 1, 2026-12-23):** 0 trang vượt trần (trần 50 cho trang tính đúng và ý tưởng chứng minh không hình); trung vị phần giảng 30, cả deck 30; 39 trên 76 trang được đếm ≤ 30. Khẳng định của mọi hình đã nằm trên mặt trang và được đếm.
13. **Màu (NT32):** bốn đại lượng giữ màu cố định cả deck: `\tA` ngưỡng ($a$, $\tau$); `\tB` mật độ bit 1 ($q$, $X/n$); `\tC` số hàm băm $k$; `\tD` sức chứa $s$ của hồ chứa. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình, bảng, dòng thay số).
14. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí và điều kiện dừng; `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trang "Nội dung": "Mở đầu: dòng dữ liệu một lượt và hai bài toán") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; trạng thái theo câu hỏi; thuật toán dòng một lượt, GIÁ-TRỊ-LỚN-NHẤT (listing, chạy tay), chi phí; bài toán lấy mẫu, ví dụ; bài toán lọc, ví dụ (`s01-14`); ứng dụng | Bài 01 (Ví dụ 01.4: $1/29$ thay $1/2$; hàm băm; mô hình chi phí; bất biến) | khuôn ba thủ tục; bốn đại lượng chi phí; hai bài toán có đầu vào, đầu ra, giới hạn | đặt câu hỏi: giữ trạng thái nào | mở đầu, Mục tiêu, Tiên quyết, §1.1–§1.4; `topic-01` … `-06` | — (bìa `s01-01`) | 15 | 22 | mẫu có bộ $r=1,3$, thiếu $r=4$: tỷ lệ lặp của An (`s01-12`) / fragment của `s01-12` |
| 2 | Lấy mẫu theo đơn vị thống kê: mẫu theo khóa | thuật toán | tính chất (Mệnh đề 08.6, Nhận xét 08.7); ý tưởng bảng nhãn → hàm băm; Định nghĩa 08.8; listing, chạy tay, cài đặt; tính đúng (Mệnh đề 08.10); chi phí, Hệ quả 08.12; Bài tập 08.2 | $1/29$ thay $1/2$; Định nghĩa 08.4 | mẫu trọn khóa, xác suất $a/b$, một phép băm mỗi bộ; cỡ mẫu kỳ vọng $ar/b$ tăng theo $r$ | trả lời "đo tỷ lệ lặp" khi có tỷ lệ cho trước | §2.1–§2.4; `topic-07` … `-11` | `s02-00` | 13 | 24 | $a=3$: An được giữ với những $\omega$ nào (`s02-05`) / `s02-06` |
| 3 | Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa | thuật toán (cải tiến) | giới hạn cỡ mẫu; ngưỡng giảm dần (ý tưởng, listing, chạy tay, bất biến, khấu hao, khóa nhiều bộ dễ bị bỏ); mẫu đúng $s$ phần tử (Ví dụ 08.9, Định nghĩa 08.15); hồ chứa (ý tưởng, listing, chạy tay, Định lý 08.17, Mệnh đề 08.18, 08.19); Bài tập 08.4 | Hệ quả 08.12: $3\cdot10^8>G=10^8$ bộ mỗi tháng | mẫu trọn khóa $\le G$ bộ; hồ chứa $s$ phần tử, xác suất $s/r$; trong các cách của mạch này, không cách nào vừa trọn khóa vừa cùng xác suất dưới ngân sách cố định (ghi chú: "không cách nào của mục") | trả lời "đo tỷ lệ lặp" dưới ngân sách; mẫu cho câu hỏi theo từng bộ | §3.1–§3.4; `topic-12` … `-16` | `s03-00` | 15 | 28 | $r=5$, Chi ($h=4$): $\tau$ bằng 6, 4 hay 3 (`s03-04` ▶) / fragment 4 của `s03-04` |
| 4 | Lọc thành viên: bộ lọc Bloom | thuật toán | hai tính chất (phải sai, chọn sai một phía); ý tưởng một rồi $k$ hàm băm; Định nghĩa 08.22; listing, hai trang chạy tay, cài đặt; Định lý 08.25; mô hình phi tiêu, Bổ đề 08.26, Mệnh đề 08.27 và ý tưởng chứng minh; Bài tập 08.6 | $10^9$ địa chỉ, 1 GB: 8 bit mỗi địa chỉ | không âm giả; $p(k)\le q^k\le p_{FP}$; mảng 11 bit: $0{,}1768\le0{,}1897\le0{,}1951$ | trả lời "lọc thư trong 1 GB" | §4.1–§4.4; `topic-17` … `-21` | `s04-00` | 13 | 24 | khóa 29 đọc bit 7, 2: kết quả (`s04-06` ▶) / fragment 4 của `s04-06` (sau khóa 159, vòng 3) |
| 5 | Chọn số hàm băm và cỡ mảng bit | thuật toán (cải tiến) | $p(k)$ giảm rồi tăng; Định lý 08.28 và ý tưởng chứng minh; Mệnh đề 08.31; listing ĐỊNH-CỠ-BLOOM, CHỌN-K; chạy tay; tính đúng; Bài tập 08.7 | $p(1)\approx0{,}1175$, $p(2)\approx0{,}0489$ ở 8 bit mỗi khóa | $k^*=\beta\ln2$, CHỌN-K trả 6 ở $\beta=8$; $p_0=0{,}01$: $\beta=10$, $k=7$, 1,25 GB | chọn tham số của trạng thái lọc thư | §5.1–§5.3; `topic-22` … `-25` | `s05-00` | 9 | 14 | $p_0=0{,}0215$: $\beta=8$ đạt không (`s05-06` ▶) / fragment 5 của `s05-06` (vòng 1) |
| 6 | Tổng kết | tổng kết | vấn đề trung tâm (vòng 1: đặt trước); hai bảng tổng kết, mỗi bảng một bài toán; câu hỏi tổng hợp có lời giải; câu hỏi tự kiểm tra; tài liệu và bài tập về nhà | đầu ra mạch 2–5 | chọn khóa và cấu trúc theo câu hỏi; giả thiết không được bỏ | trả lời | Tóm tắt chương, Tình huống 08.1–08.3; `topic-27`, `-28`, `-29`, `-30` | `s06-00` | 7 | 8 | câu hỏi tổng hợp (`s06-04`) / fragment 5 của `s06-04` |
| 7 | Bài tập trên lớp | thực hành | Bài tập 08.15, 08.9, 08.10, 08.12, 08.14 | mạch 2–5 | lời giải khớp `exercises.md` | luyện | `exercises.md`; `topic-29` | `s07-00` | 11 | 60 | mỗi bài một "Câu hỏi (Bài tập 08.k):" / trang lời giải kế tiếp |

Phần giảng 15 + 13 + 15 + 13 + 9 + 7 = 72 trang; 22 + 24 + 28 + 24 + 14 + 8 = 120 phút. Recitation 11 trang, 60 phút (trang tiêu đề 2; 08.15: 10; 08.9: 10; 08.10: 14; 08.12: 10; 08.14: 14).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Lấy mẫu từng bộ là một thuật toán dòng một lượt nhưng cho An tỷ số $1/29$ thay cho tỷ lệ lặp $1/2$ (câu cuối §1, Ví dụ 01.4). Mạch 2 mở bằng tính chất này.
- **2 → 3.** Mẫu theo khóa trọn khóa với xác suất $a/b$, nhưng cỡ mẫu kỳ vọng $ar/b$ tăng theo $r$: tỷ lệ $1/10$ cho $3\cdot10^8$ bộ mỗi tháng, vượt kho $G=10^8$ bộ (câu cuối §2, Hệ quả 08.12).
- **3 → 4.** Dưới ngân sách cố định, ngưỡng giảm dần giữ An với xác suất $1/3$, Bình $1/2$; hồ chứa giữ đủ 10 bộ của An với xác suất khoảng $6{,}6\cdot10^{-11}$ (câu cuối §3). Bài toán lấy mẫu xong; bài toán lọc còn 8 bit cho mỗi địa chỉ $160$ bit.
- **4 → 5.** Bộ lọc không có âm giả; xác suất dương giả ở 8 bit mỗi địa chỉ đổi theo số hàm băm: khoảng $0{,}1175$ với $k=1$, khoảng $0{,}0489$ với $k=2$ (câu cuối §4, Ví dụ 08.15).
- **5 → 6.** $k=6$ ở $\beta=8$; $p_0=0{,}01$ cần $\beta=10$, $k=7$; mảng đã xây không gỡ được khóa và không đổi được cỡ (câu cuối §5). Mạch 6 đặt bốn cấu trúc cạnh nhau theo câu hỏi.
- **6 → 7.** Recitation chọn khóa trên lược đồ `Grades`, lấy mẫu theo trọng số và theo số lần xuất hiện, tính dương giả với ba và bốn hàm băm, so bộ lọc chia mảng với mảng chung.

Câu hỏi trọng tâm của mạch (NT13) và trang trả lời trên mặt trang (theo NT-DSFA-14 bước 10, trang cuối mạch là bài tập, nên câu trả lời nằm ở trang ngay trước):

- **Mạch 2.** Giữ bộ nào để thống kê theo người dùng đúng? Trả lời ở `s02-10` (trọn khóa, xác suất $a/b$) và `s02-11` (cỡ mẫu kỳ vọng).
- **Mạch 3.** Giữ mẫu nào khi kho cố định? Trả lời ở `s03-07` (ngưỡng giảm dần: trọn khóa, khác xác suất) và dòng kết `s03-14` (hồ chứa: cùng xác suất, không trọn khóa).
- **Mạch 4.** Lọc thế nào trong 1 GB mà không loại nhầm? Trả lời ở `s04-08` (không âm giả), `s04-10` (vì sao $p_{FP}\ge q^k$) và `s04-11` (khoảng chứa $p_{FP}$, $k=2$).
- **Mạch 5.** Chọn số hàm băm và số bit thế nào cho một tỷ lệ mục tiêu? Trả lời ở `s05-06` và `s05-07`.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="08">`, lớp gốc `course-deck lecture-08`; không `<style>`. `data-slide-id` dạng `lec08-sKK-mm`; trang tiêu đề mạch `lec08-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 08".
- **Fragment (trang ▶, `data-handrun="true"`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của ghi chú (*khởi tạo*, *cập nhật*, *trích khóa*, *so ngưỡng*, *ghi vào mẫu*, *hạ ngưỡng*, *nạp hồ*, *rút vị trí*, *thay ô*, *băm*, *đặt bit*, *đọc bit*, *cho qua*, *làm tròn lên*, *chọn k*, *kiểm lại*);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 3, 4, 5 đứng sẵn trên mặt trang ▶, bước trả lời hiện ở fragment kế và dòng "**Lời giải:**" là fragment cuối (NT33).
- **Fragment ngoài trang ▶ (NT-DSFA-16 c):** mạch mở đầu `s01-06`, `s01-14`, `s01-15` (hiện ô theo hàng, vòng 2, 3), `s01-12` (lời giải câu hỏi của mạch 1); Tổng kết `s06-04` (lời giải câu hỏi tổng hợp). Không trang nào khác dùng fragment.
- **Số đếm (NT17), theo `deck_lint.py`:** token có chữ hay số tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần của công cụ: 40 (trang chữ), 30 (trang có hình), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tổng kết…", "So sánh…", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng: …" và "Ý tưởng chứng minh: …" không hình được trần 50 theo NT-DSFA-16 c; `deck_lint.py` chỉ biết trần 40, nên trang nào vượt 40 có ngoại lệ `SYLL40` ghi ở mục 11. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số đo của bộ đếm mô phỏng (mục 10) trên chữ trong ngoặc kép của trường "Mặt trang" cộng chữ của bảng; người viết deck đo lại bằng `deck_lint.py`.
- **Quy ước ghi mặt trang trong tệp này:** chữ trên mặt trang đặt trong ngoặc kép thẳng `"…"`; ngoặc kép bên trong chữ sinh viên đọc viết `“…”`; bảng ghi `bảng \`Cột 1 | Cột 2\`: ô | ô; ô | ô` (mỗi hàng ngăn bằng `;`) hay dòng con `    - ô | ô`.
- **Chỉ số ngoài KaTeX:** trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`xᵣ`, `h₁`, `hₖ`, `cᵢ`, `p₀`); chỉ số chạy trong ngoặc vuông (`W[j]`, `B[c]`).
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (bảng ở mục 4).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 08, §k (…); …</p>`. Mục 6 ghi tóm tắt ghi chú diễn giả; người viết deck viết đủ câu theo tóm tắt, không chép nguyên văn câu của ghi chú từ 8 từ (NOTECOPY) và không lặp câu của mặt trang (DUPNOTE). Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang. Không "Hướng dẫn chấm", không tiêu chí chấm (NT-DSFA-12), không thời lượng (NT27), không câu quy trình hay chỉ dẫn cho người giảng; ghi chú của trang tiêu đề mạch là câu thường, không nhãn "Kế thừa:", "Nhiệm vụ:" (NT12).
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bảo đảm:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Bổ đề.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Ý tưởng chứng minh.`, `Điều kiện dừng:`; bước của chứng minh hay tính đúng là danh sách đánh số, tên bước in nghiêng (không in đậm), như nhãn bước của ghi chú (NT6, GC29); không nhãn "Ý tưởng": bước ý tưởng là câu thường hay tiêu đề dạng câu ≤ 16 âm tiết; dấu thập phân phẩy (`0{,}1175` trong KaTeX, "0,1175" trong chữ); không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu từ 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY) hay ghi chú diễn giả (DUPNOTE); ví dụ gọi bằng tên đối tượng (VP-DSFA-6): "dòng cảm biến", "năm bộ", "dòng bảy phần tử", "mảng 11 bit", "ví dụ lọc thư".
- **Bốn dữ liệu xuyên suốt** (ghi chú, tính lại ở mục 9):
  - dòng cảm biến $1,5,2,7,4,0,3,5$ (Ví dụ 08.1, 08.2; MMDS Hình 4.1);
  - năm bộ (An, “đồ thị”), (Bình, “lọc”), (An, “đệ quy”), (An, “đồ thị”), (Chi, “lọc”) ở $r=1..5$; họ $h_\omega$(tên) = (mã + $\omega$) mod 10 (chữ ngoài KaTeX, NT26) với mã An 7, Bình 4, Chi 1; $\omega=3$ cho $h$(An) = 0, $h$(Bình) = 7, $h$(Chi) = 4 (Ví dụ 08.3, 08.5, 08.6, 08.8);
  - dòng bảy phần tử `a, x, c, y, z, k, c` (Ví dụ 08.9; năm phần tử đầu ở Ví dụ 08.10 với $j=2,4,1$);
  - mảng 11 bit, $k=2$, $S=\{25,159,585\}$, truy vấn 118, 29, 159 (Ví dụ 08.4, 08.12, 08.13; CS246 2017); ví dụ lọc thư $m=10^9$, $n=8\cdot10^9$ bit, $\beta=8$ (Ví dụ 08.15, 08.17, 08.18).

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang nội dung đầu tiên mà thuật ngữ xuất hiện trong thân trang; tiêu đề trang, trang "Nội dung" và trang tiêu đề mạch không mang tiếng Anh. Theo NT21 ("như ghi chú"), mặt trang chỉ mang tên tiếng Anh mà ghi chú dùng (data stream, one-pass streaming algorithm, working store, archival store, machine word, reservoir sampling, false positive, false negative, amortized cost, Bloom filter); các tên còn lại của cột 2 (key-based sampling, threshold, decreasing threshold, budget, darts model, fraction of 1 bits, standard approximation, bits per key, optimal number of hash functions, target false positive rate, partitioned Bloom filter, per-tuple sampling, key-consistent sample, membership filtering, slot) chỉ ở ghi chú diễn giả của trang ghi ở cột 3. Giữ nguyên tiếng Anh: **Bloom**, tên hệ thống, tên lớp và tham số, SSTable, SST.

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên | Ký hiệu | Màu |
|---|---|---|---|---|
| dòng; phần tử của dòng; bộ | data stream; stream element; tuple | `s01-07` | $x_r$, $r$ | |
| thuật toán dòng một lượt | one-pass streaming algorithm | `s01-07` | | |
| trạng thái; phép cập nhật; phép trả lời | state; update; query | `s01-07` | $M$, $T$ | |
| bộ nhớ làm việc; kho lưu trữ | working store; archival store | `s01-07` (nhãn hình; tiếng Anh ở ghi chú diễn giả) | | |
| từ máy | machine word | `s01-10` | | |
| tỷ lệ lặp | — | `s01-02` (chú giải (2), vòng 1; nhãn H2 ở `s01-11`) | $\mu_1$, $\mu_2$ | |
| khóa; mẫu trọn khóa | key; key-consistent sample | `s01-11` | $\kappa(x)$, $\kappa$ | |
| bài toán lấy mẫu theo đơn vị thống kê | — | `s01-11` | $W_r$, $a/b$ | |
| bài toán lọc thành viên; cho qua; loại | membership filtering | `s01-13` | $S$, $m$, $y$ | |
| lấy mẫu từng bộ | per-tuple sampling | `s02-01` | $\eta$ | |
| bảng nhãn | — | `s02-04` | | |
| hàm băm; thùng | hash function; bucket | `s01-02` (Nhắc lại) | $h$, $b$, $h_\omega$, $\omega$ | |
| mẫu theo khóa; ngưỡng | key-based sampling; threshold | `s02-06` | $a$ | $\tA{a}$ |
| ngưỡng giảm dần; ngân sách | decreasing threshold; budget | `s03-02` | $\tau$, $G$ | $\tA{\tau}$ |
| chi phí khấu hao | amortized cost | `s03-06` | | |
| mẫu hồ chứa cỡ $s$; lấy mẫu hồ chứa; ô | reservoir sample; reservoir sampling; slot | `s03-08`; `s03-09` | $s$, $j$, $W[1..s]$ | $\tD{s}$ |
| bộ lọc Bloom | Bloom filter | `s04-03` | $B$, $n$, $k$, $h_1..h_k$ | $\tC{k}$ (ở `s05-02`: công thức và dòng thay số; hình H15) |
| dương giả; âm giả | false positive; false negative | `s04-02` | | |
| mô hình phi tiêu; mật độ bit 1 | darts model; fraction of 1 bits | `s04-09` | $X$, $q$ | $\tB{q}$ |
| xác suất dương giả; xấp xỉ chuẩn | false positive probability; standard approximation | `s04-10` | $p_{FP}$, $p(k)$ | |
| số bit mỗi khóa; số hàm băm tối ưu | bits per key; optimal number of hash functions | `s05-01`; `s05-02` | $\beta$, $k^*$ | |
| tỷ lệ dương giả mục tiêu | target false positive rate | `s05-04` | $p_0$, $\beta^*$ | |
| bộ lọc chia mảng | partitioned Bloom filter | `s07-09` | $p_{\parallel}$ | |

Ký hiệu nhắc tại chỗ (NT9, quá năm trang nội dung): ngưỡng $a$ nhắc ở `s03-02` qua $a=\tau+1$ trong khẳng định dưới hình (vòng 2); $\beta=n/m$ mở bằng "Đặt" ở `s05-01`, cùng dạng $p(k)$ theo $\beta$; $\mu_1$, $\mu_2$ có nghĩa trên mặt trang `s01-02`, `s02-02`; $X$ (số bit 1) trên `s04-09`; $U$ trong đề `s03-14`; $s$, $r$ của hồ chứa và $p_{FP}$ trong recitation dùng lại đúng ký hiệu của mạch 3, 4. Lưu ý về $B$: Bài 01 dùng $B$ cho số thùng, bài này dùng $b$ cho số thùng và $B$ cho mảng bit; dòng "Ký hiệu:" ở `s01-02` chỉ nêu "$b$ số thùng"; việc $B$ đổi nghĩa nói ở ghi chú diễn giả `s01-02` (vòng 2).

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục).

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Khối ghi chú | Hàm Python |
|---|---|---|---|---|---|
| `s01-08` | GIÁ-TRỊ-LỚN-NHẤT (6), KHỞI-TẠO (1), CẬP-NHẬT (3), TRẢ-LỜI (1); một cột 11 dòng | — | 6 | Thuật toán 08.2 | `gia_tri_lon_nhat`, `khoi_tao`, `cap_nhat`, `tra_loi` (`mo_hinh_dong.py`) |
| `s02-07` | LẤY-MẪU-THEO-KHÓA (7), TRÍCH-KHÓA, SO-NGƯỠNG (1 + 1); một cột 9 dòng | — | 7 | Thuật toán 08.9 | `lay_mau_theo_khoa`, `trich_khoa`, `so_nguong` |
| `s03-03` | LẤY-MẪU-NGƯỠNG-GIẢM (6), HẠ-NGƯỠNG (6); một cột 12 dòng | — | 6 | Thuật toán 08.13 | `lay_mau_nguong_giam`, `ha_nguong` |
| `s03-10` | HỒ-CHỨA (9), NẠP-HỒ, RÚT-VỊ-TRÍ (1 + 1); một cột 11 dòng | — | 9 | Thuật toán 08.16 | `ho_chua`, `nap_ho`, `rut_vi_tri` |
| `s04-04` | XÂY-BLOOM (6), BĂM-K, ĐẶT-BIT (1 + 1); 8 dòng | KIỂM-TRA-BLOOM (5), ĐỌC-BIT (1); 6 dòng | 6 | Thuật toán 08.23, 08.24 | `xay_bloom`, `bam_k`, `dat_bit`, `kiem_tra_bloom`, `doc_bit` |
| `s05-05` | ĐỊNH-CỠ-BLOOM (7); 7 dòng | CHỌN-K (5), dòng định nghĩa $p(k)$ (1); 6 dòng | 7 | Thuật toán 08.32, Hệ quả 08.29 | `dinh_co_bloom`, `chon_k`, `p_xap_xi` |

**Công thức trung tâm** (NT31: nhãn ≤ 4, mỗi nhãn ≤ 6 âm tiết, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\dfrac{\underbrace{\eta^2\mu_2}_{(1)}}{\underbrace{\eta^2\mu_2}_{(1)}+\underbrace{\eta\mu_1}_{(2)}+\underbrace{2\eta(1-\eta)\mu_2}_{(3)}}=\dfrac{\eta\mu_2}{\mu_1+(2-\eta)\mu_2}<\dfrac{\mu_2}{\mu_1+\mu_2}$ (Mệnh đề 08.6) | `s02-02` | (1) mỗi cặp giữ đủ · (2) mỗi truy vấn đơn · (3) mỗi cặp bị tách (vòng 2) | An, $\eta=1/10$, $\mu_1=\mu_2=1$: $\dfrac{0{,}01}{0{,}01+0{,}1+0{,}18}=\dfrac1{29}<\dfrac12$ (khớp nhánh $1/100$ và $18/100$ của hình `s02-01`) | "Trực quan. Cặp bị tách làm lệch." |
| $W_r=\{x_i:\ i\le r,\ \underbrace{h(\kappa(x_i))}_{(1)}<\underbrace{\tA a}_{(2)}\}$ (Định nghĩa 08.8) | `s02-06` | (1) thùng của khóa · (2) số thùng giữ, trên $b$ thùng | $\omega=9$, $\tA a=5$: Chi $0<5$, Bình $3<5$ giữ; An $6\ge5$ bỏ (hình `s02-06`, ngoặc $a=5$; vòng 2 đổi từ $\omega=3$ để không lộ đáp án của `s02-08`) | "Trực quan. Tăng $a$ chỉ thêm khóa." |
| $\Pr_h[h(\kappa)<a]=\underbrace{\textstyle\sum_{c=0}^{a-1}}_{(1)}\underbrace{\Pr_h[h(\kappa)=c]}_{(2)}=\dfrac{a}{b}$ (Mệnh đề 08.10(b)) | `s02-10` | (1) $a$ thùng được giữ · (2) mỗi thùng $1/b$ | $a=3$, $b=10$: $3\cdot\frac1{10}=\frac3{10}$ (An giữ khi $\omega\in\{3,4,5\}$, lời giải `s02-06`) | "Trực quan. Ba ô dưới 3 trong mười." (cùng hàng An của bảng $h_\omega$, vòng 2) |
| $\mathbb E_h\bigl[\lvert W_r\rvert\bigr]=\dfrac{a\,r}{b}$ (Hệ quả 08.12) | `s02-11` | dạng (c): "$ar/b$: $r$ kỳ vọng $a/b$ cộng lại; xấu nhất $r$" | năm bộ, $a=5$: $5\cdot5/10=2{,}5$ bộ (một dòng hiển thị), cùng bảng $\lvert W_5\rvert$ theo $\omega$ và hàng An (vòng 2) | "Trực quan. Có An: 3–4 bộ; không: 1–2; trung bình 2,5." |
| $\Pr[x_i\in W_{r+1}]=\underbrace{\dfrac{\tD s}{r}}_{(1)}\cdot\underbrace{\Bigl(1-\dfrac1{r+1}\Bigr)}_{(2)}=\dfrac{\tD s}{r+1}$ (Định lý 08.17) | `s03-12` | (1) có mặt sau $r$ · (2) $j\ne$ ô của $x_i$ (vòng 2) | $\tD 2$, $r=4$: $\frac{\tD 2}4\cdot\frac45=\frac{\tD 2}5$ (khớp hình `s03-09`) | "Trực quan. $j$ không nhìn hồ: mỗi ô bị trúng $1/(r+1)$." |
| $\underbrace{\tD s}_{(1)}+\underbrace{\sum_{i=s+1}^{r}\dfrac{\tD s}{i}}_{(2)}$ lần ghi kỳ vọng, hai cận viết bằng `aligned` với $\le$ (Mệnh đề 08.19) | `s03-13` | (1) nạp hồ · (2) thay ô | $\tD{100}$, $r=10^6$: $100+920{,}5\approx1\,020{,}5$; hai cận $1\,020{,}0$ và $1\,021{,}0$ | "Trực quan. Phần tử thứ $i$ được ghi với xác suất $s/i$." |
| $\Pr[B[c]=0]=\bigl(\underbrace{1-1/n}_{(1)}\bigr)^{\underbrace{km}_{(2)}}$, $\tB q=1-(1-1/n)^{km}$ (Bổ đề 08.26) | `s04-09` | (1) tránh $c$ · (2) số phi tiêu | mảng 11 bit, $km=6$: $(10/11)^6\approx0{,}5645$, $\tB q\approx0{,}4355$; hình: 5 bit 1 | "Trực quan. Trùng bia làm $X<km$." |
| $\underbrace{p(k)=(1-e^{-km/n})^k}_{(1)}\le\underbrace{\tB q^{k}}_{(2)}\le\underbrace{p_{FP}=\mathbb E\bigl[(X/n)^{k}\bigr]}_{(3)}$ (Mệnh đề 08.27(a)(b); dấu ngặt của Bose và cộng sự chỉ ở ghi chú diễn giả) | `s04-10` | (1) dạng mũ · (2) mảng trung bình · (3) trung bình mảng (vòng 3) | mảng 11 bit, $k=2$, $m=3$: $0{,}1768\le0{,}1897\le0{,}1951$ (dòng hiển thị) | "Trực quan. Chấm rỗng trung bình $q^2$; chấm đặc cao hơn." (H14, vòng 3) |
| $p(\tC k)=\bigl(\underbrace{1-e^{-\tC k/\beta}}_{(1)}\bigr)^{\underbrace{\tC k}_{(2)}}$, nhỏ nhất tại $\tC{k^*}=\beta\ln2$ (Định lý 08.28) | `s05-02` | (1) mật độ bit 1 · (2) số bit thử (vòng 2) | $\beta=8$: $k^*\approx5{,}545$, $(1/2)^{5{,}545}\approx0{,}02142$; $p(5)\approx0{,}021679>p(6)\approx0{,}021577$; Hệ quả 08.29 cho $k=6$ | "Trực quan. Tại $k^*$, nửa mảng là bit 1." |
| $\beta^*=\underbrace{\log_2(1/p_0)}_{(1)}\cdot\underbrace{1/\ln2}_{(2)}=\dfrac{\ln(1/p_0)}{(\ln2)^2}$ (Mệnh đề 08.31) | `s05-04` | (1) số bit thử, mỗi bit lọt $1/2$ · (2) bit mỗi bit thử (vòng 3: công thức viết dạng tích $\log_2(1/p_0)\cdot1/\ln2$, nhãn (2) đúng với số hạng $1/\ln2$) | $p_0=0{,}01$: $\log_2100\approx6{,}644$, $1/\ln2\approx1{,}4427$, $\beta^*\approx6{,}644\cdot1{,}4427\approx9{,}585$ | "Trực quan. Chia $p_0$ cho 10: thêm $3{,}32\cdot1{,}44\approx4{,}8$ bit." |

Số 4,8 bit: $\ln10/(\ln2)^2\approx2{,}3026/0{,}48045\approx4{,}79$ (mục 9).

**Kết quả chính và trang** (NT6: kết quả chính có trang tính đúng hay ý tưởng chứng minh riêng; kết quả phụ một dòng hay ghi chú diễn giả):

| Kết quả | Loại | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|---|
| Mệnh đề 08.6 | chính (tính chất của bài toán 1) | `s02-02` | ghi chú diễn giả (biến chỉ báo, tuyến tính của kỳ vọng); mặt trang: ba số hạng đánh số, chú giải, dòng thay số; đủ ở ghi chú |
| Nhận xét 08.7 | phụ | `s02-03` | hai dòng trên trang |
| Thuật toán 08.2 tính đúng | phụ | `s01-08` | ghi chú diễn giả (bất biến $M=\max$) và một dòng "Bất biến:" trên `s01-09` |
| Mệnh đề 08.10 | chính | `s02-10` | "Tính đúng: lấy mẫu theo khóa" (khởi tạo, ghi vào mẫu, trọn khóa, xác suất) |
| Hệ quả 08.12 | phụ | `s02-11` | ghi chú diễn giả; mặt trang: bảng $|W_5|$ theo $\omega$ và trung bình 2,5 (vòng 1) |
| Mệnh đề 08.14 | chính (cải tiến 1) | `s03-05` | "Tính đúng: ngưỡng giảm dần" |
| Định lý 08.17 | chính (cải tiến 2) | `s03-12` | "Ý tưởng chứng minh: xác suất có mặt $s/r$" |
| Mệnh đề 08.18 | phụ | dòng "Lời giải:" của `s03-14` dùng phát biểu; phát biểu đủ ở ghi chú diễn giả `s03-12` | ghi chú diễn giả |
| Mệnh đề 08.19 | phụ | `s03-13` | ghi chú diễn giả (so tổng với tích phân) |
| Định lý 08.25 | chính | `s04-08` | "Tính đúng: không âm giả" (lúc xây, lúc kiểm tra, vai bốn giả thiết) |
| Bổ đề 08.26 | phụ | `s04-09` | ghi chú diễn giả (tổng chỉ báo); mặt trang: dòng thay số có $\mathbb E[X]\approx4{,}79$ (vòng 1) |
| Mệnh đề 08.27 | chính | `s04-10` | "Ý tưởng chứng minh: ba mức của xác suất dương giả" (`s04-11`) |
| Định lý 08.28 | chính | `s05-02` | "Ý tưởng chứng minh: số hàm băm tối ưu" (`s05-03`) |
| Hệ quả 08.29 | phụ | listing `s05-05` (CHỌN-K) | ghi chú diễn giả |
| Mệnh đề 08.31, Thuật toán 08.32 | chính (cải tiến) | `s05-04`, `s05-05` | "Tính đúng: định cỡ bộ lọc Bloom" (`s05-07`) |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới là SVG trong `2627-1/img/lec-08/`, script sinh ở `/data/tqlong/lectures/tools/courses/ds-foundation-algorithms/2627-1/img/lec-08/`; chữ trong hình ≥ 16 px ở kích thước hiển thị thật (đo theo `object-fit: contain` ở 1600×900 và 390×844), mọi nhãn ≤ 5 âm tiết, đặt sát phần tử; ≤ 7 phần tử có nhãn mỗi khung; `role="img"`, `<title>`, `<desc>`, `alt` nêu khẳng định và các số then chốt. Màu theo NT32 (mục 0, điểm 13) và luôn kèm nhãn hay kiểu nét. Số trên hình lấy từ ghi chú và mục 9.

| Mã | Tệp | Trang | Loại NT30 | Nội dung và nhãn (mỗi nhãn ≤ 5 âm tiết) | Phần tô | Khẳng định trên mặt trang |
|---|---|---|---|---|---|---|
| H1 | `mo-hinh-dong-slide.svg` | `s01-07` | cấu trúc, quá trình | trái: dải ô `x₁ … xᵣ` có mũi tên thời gian, nhãn "dòng"; giữa: hộp "cập nhật" nhận ô `xᵣ` và trạng thái cũ; hộp "trạng thái" trong khung nét liền nhãn "bộ nhớ làm việc"; phải: hộp "trả lời" chỉ đọc trạng thái; dưới: hộp "kho lưu trữ" nhận bản sao dòng, mũi tên từ kho tới "trả lời" bị gạch chéo, nhãn "không đọc lại"; vòng 1: nhãn "dòng: 3,5 TB/ngày", "vài từ", dải dòng tràn mép khung, hộp trạng thái vẽ nhỏ; vòng 2: "trạng thái" và "vài từ" gộp thành một nhãn "trạng thái: vài từ" (7 phần tử có nhãn) | trạng thái (viền đậm); mũi tên gạch chéo (nét đứt đỏ sẫm kèm dấu ×) | "Phần tử đã qua không đọc lại được." |
| H2 | `bai-toan-ty-le-lap-slide.svg` | `s01-11` | cấu trúc (dữ liệu) | năm ô bộ theo thứ tự đến, nhãn trên "r = 1" … "r = 5": (An, đồ thị), (Bình, lọc), (An, đệ quy), (An, đồ thị), (Chi, lọc); ngoặc nối ô 1 và ô 4 nhãn "cùng truy vấn"; dưới ô 1 mũi tên nhãn "giữ hay bỏ?"; góc phải nhãn "An: 1/2"; vòng 1: thêm nhãn "khóa: người dùng", "trọn khóa: đủ ba bộ", "chỉ lưu 1/10"; vòng 2: năm nhãn "r = 1" … "r = 5" gộp thành một trục "r = 1 … 5"; "trọn khóa: đủ ba bộ" thành "trọn khóa: ba hoặc không" (5 âm tiết; đủ hai vế của trọn khóa); 7 phần tử có nhãn | ba ô của An viền đậm | tiêu đề `s01-11`: "… giữ hay bỏ ngay khi bộ đến" |
| H3 | `bai-toan-loc-thu-slide.svg` | `s01-13` | so sánh, cấu trúc | trái: hai cột chung đáy, tỷ lệ 20 : 1, nhãn "S: từ 20 GB" và "bộ nhớ: 1 GB"; phải: ba ô thư vào ô hỏi "y ∈ S?", mũi tên nét đứt xuống ô "đĩa" nhãn "chỉ khi cho qua" (giới hạn tài nguyên trên hình); vòng 1: thêm "10⁹ địa chỉ", "8·10⁹ bit", "địa chỉ: 160 bit" (căn cứ của 8 bit mỗi địa chỉ); vòng 2: "bộ nhớ: 1 GB" và "8·10⁹ bit" gộp thành "1 GB = 8·10⁹ bit" (7 phần tử có nhãn) | cột bộ nhớ (nền nhạt) | tiêu đề `s01-13`: "Lọc thành viên: 8 bit cho mỗi địa chỉ" |
| H4 | `cay-hai-bo-slide.svg` | `s02-01` | quá trình (cây xác suất) | cây hai tầng, tầng 1 là bộ $r=1$, tầng 2 là bộ $r=4$; nhánh tầng 1 nhãn "giữ: η", "bỏ: 1 − η", nhánh tầng 2 không nhãn (cùng xác suất); bốn lá "hai lần: η² = 1/100", "một lần: η(1−η) = 9/100" (hai lá), "vắng: (1−η)² = 81/100"; ô góc "An thật: 1/2"; ngoặc dưới hai lá "một lần" nhãn "trông không lặp"; hai lá "một lần" cùng nền nhạt với số hạng (3) và số $0{,}18$ trên `s02-02` (vòng 2); 7 phần tử có nhãn (vòng 3: bỏ hai nhãn tầng và nhãn nhánh tầng 2) | hai lá "một lần" (nền nhạt, viền đậm) | "Mẫu thấy “đồ thị” đúng một lần với xác suất $18/100$." |
| H5 | `thung-nguong-slide.svg` | `s02-06` | quan hệ không gian | vẽ lại ở vòng 2 với $\omega=9$ (lệch hình `note-thung-va-nguong.svg` của ghi chú, mục 12.1): mười ô thùng "0" … "9"; tên "Chi" trên ô 0, "Bình" trên ô 3, "An" trên ô 6; nhãn "ω = 9 cố định"; ba ngoặc từ ô 0, nhãn "a = 1" (giữ Chi), "a = 5" (Chi, Bình), "a = 8" (cả ba), ngoặc ngắn nằm trong ngoặc dài; An bị bỏ trọn ở hai ngưỡng đầu | ba ngoặc `term-a` (màu của $a$) với ba kiểu nét (liền, gạch, chấm) | "Tăng $a$ chỉ thêm khóa." (dòng "Trực quan." ngay dưới hình) |
| H6 | `mau-tang-theo-r-slide.svg` | `s03-01` | quan hệ không gian (đồ thị) | trục ngang "tháng" 0–3, trục dọc "bộ" tới $10^9$; đường thẳng nhãn "tỷ lệ 1/10" (đi qua $3\cdot10^8$, $6\cdot10^8$, $9\cdot10^8$); đường thứ hai nét khác nhãn "tỷ lệ 1/30" (vòng 1; vòng 2 đổi nhãn từ "kỳ vọng r/…" vì trục ngang là tháng); đường ngang nhãn "kho G = 10⁸"; hai chấm giao nhãn "1/3 tháng", "1 tháng" | đường ngang của $G$ (nét đứt, `term-a`) | "Tỷ lệ nào cố định thì mẫu rồi cũng vượt kho." |
| H7 | `nguong-giam-dan-run-0..3.svg` (chồng lớp) | `s03-04` | trạng thái cấu trúc, quá trình | đặc tả duy nhất (vòng 3, thay các ghi chú vòng trước): lớp 0: trục thùng 0 … 9; tên An, Chi, Bình trên thùng 0, 4, 7; vạch "τ = 9" nét mảnh ở mép phải thùng 9; đầu cột đếm bên phải trục: "G = 3"; lớp 1: hai bộ An trên thùng 0, một bộ Bình trên thùng 7, cột đếm thêm dòng "3"; lớp 2: bộ An thứ ba, bộ Bình chuyển nét đứt, vạch "τ = 6: bỏ Bình" (`term-a`, đậm) ở mép phải thùng 6, cột đếm thêm "4 → 3"; lớp 3: bộ Chi trên thùng 4, nét đứt, vạch "τ = 3: bỏ Chi", cột đếm thêm "4 → 3"; vạch ở mép phải thùng $\tau$ vì điều kiện là $h\le\tau$; khung cuối 7 nhãn: An, Bình, Chi, "τ = 9", "G = 3", "τ = 6: bỏ Bình", "τ = 3: bỏ Chi" | bộ vừa bỏ (nét đứt) và vạch $\tau$ mới (`term-a`, đậm) ở mỗi lớp | "Vạch $\tau$ chỉ dời sang trái." |
| H8 | `bai-toan-mau-co-dinh-slide.svg` | `s03-08` | quan hệ không gian, so sánh | dải bảy ô `a x c y z k c`, số vị trí 1–7, nhãn "mỗi ô: một bộ" dưới dải (vòng 3; ý độ dài truy vấn ở dòng chữ trên mặt trang); bên phải hồ hai ô nhãn "s = 2 ô"; dải bậc thang xác suất phần tử `a` còn trong hồ theo $r$, bảy bậc $1, 1, 2/3, 2/4, 2/5, 2/6, 2/7$; nhãn "phải tụt: 1/3" ở bậc $r=2\to3$ (chỗ phần tử đã giữ phải bị đẩy ra); nhãn "r = 5: 2/5", "r = 7: 2/7" trùng hai bậc; nhãn "giữ độc lập 2/5", "tràn: 0,32"; 7 phần tử có nhãn (vẽ lại ở vòng 1, nhãn sửa ở vòng 2); bố cục (vòng 3): bậc thang ở nửa trái, giá trị các bậc đọc trên vạch chia trục dọc, không gắn nhãn từng bậc; nửa phải là hồ hai ô, dưới hồ một hàng năm ô ($r=5$) có ba ô tô và mũi tên tràn ra ngoài hồ, mang hai nhãn "giữ độc lập 2/5", "tràn: 0,32"; hai lý do tách riêng: xác suất cần đạt giảm dần, giữ với xác suất cố định thì hồ tràn | hai ô của hồ (`term-d`) | tiêu đề `s03-08`: "Mẫu đúng $s$ phần tử: phần tử đã giữ phải có lúc bị thay" |
| H9 | `buoc-ho-chua-slide.svg` | `s03-09` | quá trình | trên: hồ hai ô "ô 1", "ô 2" và phần tử mới "x₅"; dưới: hàng năm ô "j = 1" … "j = 5", nhãn "rút j đều"; ô 1, 2 nền `term-d` nhãn "nhận: 2/5"; ô 3–5 nhãn "bỏ: 3/5"; mũi tên từ ô $j=1$ lên "ô 1" nhãn "ô 1 bị thay: 1/5" | ô $j=1$ viền đậm | tiêu đề `s03-09`: "Mẫu hồ chứa: một số rút gộp hai quyết định" (vòng 2; dòng 2 của mặt trang nay so với ngưỡng giảm dần) |
| H10 | `loc-hai-tang-slide.svg` | `s04-01` | quá trình (dòng dữ liệu) | vẽ lại ở vòng 1, không lộ cơ chế bit: ô "địa chỉ y" vào hộp "bộ lọc: 1 GB"; nhánh trái "loại" dừng luôn, nhãn nét đứt "y ∈ S: mất thư"; nhánh phải "cho qua" vào hộp "tra đĩa", nhãn "đĩa sửa sai" (7 nhãn) | nhánh "loại" nét đứt đỏ sẫm kèm nhãn | "Loại phải luôn đúng; cho qua được sai." (dòng 3 của `s04-01`, vòng 2) |
| H11 | `bloom-xay-run-0..3.svg` (chồng lớp) | `s04-05` | trạng thái cấu trúc | hàng chỉ số "0" … "10"; lớp 0: mảng toàn 0 nhãn "ban đầu", cùng dải "cách băm" của 25 (vòng 1): chữ số `1 1 0 0 1`, dưới mỗi chữ số số vị trí 5 4 3 2 1, vị trí lẻ nền nhạt, vị trí chẵn viền; lớp 1 thêm "lẻ: 101₂ = 5", "chẵn: 10₂ = 2"; lớp 2 thêm "1011₂ = 11 → 0"; mỗi bit 1 tô theo kiểu gạch của khóa đã đặt nó, bit 7 chia đôi; lớp 1: mảng `00100100000` nhãn "25: (5, 2)"; lớp 2: `10100101000` nhãn "159: (7, 0)"; lớp 3: `10100101010` nhãn "585: (9, 7)", bit 7 nhãn "đã là 1"; vòng 2: dải cách băm đặt trong khung riêng nhãn "25"; lớp 3 thêm "10010₂ = 18 → 7" cạnh nhãn của 585 (chỗ trùng bit sinh từ phép lấy dư); bỏ nhãn "BĂM-K, ĐẶT-BIT" trên lớp nếu khung cuối quá 7 nhãn, lẻ và chẵn phân biệt bằng nền; vòng 3 (thay mọi ghi chú vòng trước về nhãn): khung cuối 7 nhãn: khung "25" của dải cách băm, "lẻ", "chẵn", "25 = 11001₂: (5, 2)", "159 = 10011111₂: (7, 0)", "585 = 1001001001₂: (9, 7)", "đã là 1"; bỏ "ban đầu", "BĂM-K, ĐẶT-BIT", "11 → 0", "18 → 7" (phép lấy dư ở ghi chú diễn giả) | ô vừa đặt viền đậm ở mỗi lớp | "Ba khóa đặt 5 bit 1 thay cho 6." |
| H12 | `bloom-kiem-run-0..3.svg` (chồng lớp) | `s04-06` | trạng thái, quá trình | lớp 0: mảng `10100101010`; lớp 1: hàng "118: (3, 5)", ô 3 nét đứt nhãn "bit 3 = 0"; lớp 2: hàng "29: (7, 2)", ô 7, 2 viền đậm, nhãn "bit 7: 159", "bit 2: 25" (vòng 1); lớp 3: hàng "159: (7, 0)"; vòng 2: nhãn "bit 7: 159, 585", "bit 2: 25" thay "bit 7: 159", bit 1 gạch theo khóa đã đặt như H11; lớp 0 thêm hàng "đúng: loại · loại · cho qua" (Ví dụ 08.4); vòng 3: khung cuối 7 nhãn: "118: (3, 5)", "loại ✓", "29: (7, 2)", "bit 7: 159, 585", "cho qua ✗", "159: (7, 0)", "cho qua ✓"; ô 3 nét đứt mang số 0 thay nhãn "bit 3 = 0"; bỏ hàng "đúng: …" và nhãn "bit 2: 25" | ô được đọc viền đậm; ô bit 0 nét đứt | dòng lời giải `s04-06`: "hai bit do hai khóa khác đặt" (lượt 4, sau khi 159 cũng cho qua) |
| H13 | `phi-tieu-slide.svg` | `s04-09` | trạng thái (một kết cục) | mười một ô "0" … "10" của mảng 11 bit; sáu phi tiêu rơi vào bit 5, 2, 7, 0, 9, 7 (ba khóa 25, 159, 585); nhãn "trùng bit 7", "X = 5" | năm bit 1 nền `term-b` | "Trực quan. Trùng bia làm $X<km$." |
| H14 | `ba-muc-loi-slide.svg` (bỏ ở cổng 2026-12-23, làm lại ở vòng 1 với nội dung mới) | `s04-10` | quan hệ không gian (đồ thị) | trục ngang "X: số bit 1" từ 2 đến 7; trục dọc "lọt: (X/11)²" từ 0 đến 0,32; đường cong lồi $z=(X/11)^2$; bốn chấm trên đường cong, cỡ chấm tỷ lệ với $\Pr[X]$ (sáu phi tiêu vào 11 bit, mục 9): $X=3$: 5%, $X=4$: 29%, $X=5$: 47%, $X=6$: 19%; vạch đứng nét đứt tại $\mathbb E[X]\approx4{,}79$ cắt đường cong ở $q^2\approx0{,}190$; vạch ngang tại $p_{FP}\approx0{,}195$; nhãn "X = 3: 5%", "X = 4: 29%", "X = 5: 47%", "X = 6: 19%", "q² ≈ 0,190", "p_FP ≈ 0,195", "mảng ví dụ" (chấm $X=5$); vòng 2: tiếp tuyến nét chấm của $(X/11)^2$ tại $\mathbb E[X]\approx4{,}79$ (độ dốc khoảng 0,079); từ tiếp tuyến lên mỗi chấm một đoạn đứng ngắn, dài $(X-4{,}79)^2/121$: 0,0265, 0,0052, 0,0004, 0,0121, đoạn nào cũng hướng lên; ô phóng to quanh $X\approx4{,}79$, trục dọc 0,185–0,200, hai vạch "q² ≈ 0,190" và "p_FP ≈ 0,195"; bốn nhãn % thay bằng nhãn "cỡ chấm: Pr[X]" và số nhỏ dưới vạch chia trục; nhãn "tiếp tuyến", "mảng ví dụ: 0,207" (chấm $X=5$), "phóng to"; vòng 3: dưới mỗi chấm đặc một chấm rỗng cùng cỡ nằm trên tiếp tuyến, nối bằng đoạn đứng; trung bình có trọng số của các chấm rỗng đúng tại điểm tiếp xúc $(4{,}79;\ q^2)$; khung có 7 nhãn: "X: số bit 1", "lọt: (X/11)²", "tiếp tuyến", "cỡ chấm: Pr[X]", "mảng ví dụ: 0,207", "q² ≈ 0,190", "p_FP ≈ 0,195" (hai nhãn cuối chỉ trong ô phóng to; bỏ nhãn "phóng to") | chấm $X=5$ viền đậm; vạch $q^2$ và mọi số của $q$ `term-b` | "Chấm rỗng trung bình $q^2$; chấm đặc cao hơn." (dòng "Trực quan.", vòng 3) |
| H15 | `fpr-curve-slide.svg` | `s05-01` | quan hệ không gian (đồ thị) | vẽ lại ở vòng 2, hai dải chung trục $k$ (không hai trục tung): dải trên đường $p(k)$, $\beta=8$, $k=1..10$, chấm tại các $k$ nguyên, chấm thấp nhất nhãn "k = 6", hai nhãn vùng "thêm bit thử" (trái), "mảng đầy hơn" (phải); dải dưới (khoảng 1/3 chiều cao) đường $1-e^{-k/8}$ nét chấm `term-b` từ 0,12 qua 0,5 tới 0,71, vạch ngang mảnh tại 1/2, nhãn trục "mật độ bit 1"; vạch đứng nét đứt "k* ≈ 5,545" xuyên hai dải, chấm giao với đường mật độ nhãn "nửa mảng 1" (6 nhãn, mỗi nhãn ≤ 5 âm tiết); vòng 3: ô phóng to góc phải dải trên, trục dọc 0,0213–0,0218, ba chấm: đáy $k$ thực $0{,}02142$ trên vạch $k^*$, $k=5$ ở $0{,}021679$, $k=6$ ở $0{,}021577$; vạch ngang mảnh tại đáy; nhãn "hai số kề k*"; tổng 7 nhãn | trục $k$ và vạch $k^*$ `term-c` | tiêu đề `s05-01`: "Dương giả giảm rồi tăng theo số hàm băm" |
| H16 | `g-doi-xung-slide.svg` | `s05-03` | quan hệ không gian (đồ thị) | vẽ lại ở vòng 2: đường $g(\theta)=\ln\theta\ln(1-\theta)$ trên $(0,1)$; trục ngang "θ: tỷ lệ bit 0"; trục đối xứng nét đứt "θ = 1/2"; hai mũi tên đối xứng "g(θ) = g(1 − θ)"; ba chấm trên đường $g$, mỗi chấm một nhãn mang $k$ và $p$ ($\beta=8$, mục 9): $\theta\approx0{,}88$ "k = 1: p ≈ 0,12", $\theta=0{,}5$ "k* ≈ 5,5: p ≈ 0,021", $\theta\approx0{,}29$ "k = 10: p ≈ 0,034"; mũi tên "k tăng" sang trái; bỏ trục phụ và nhãn "p nhỏ nhất" (7 nhãn) | đỉnh tại $\theta=1/2$ | bước 3 của `s05-03`: "$g$ tăng trên $(0,1/2]$ (hình)." |
| H17 | `hai-trang-thai-slide.svg` | `s06-01` | so sánh | vẽ lại ở vòng 1 (A3): hai cột song song, mỗi cột ba tầng đọc từ trên xuống, bảy nhãn; cột trái (tỷ lệ lặp, cùng thứ tự với dòng 2 của mặt trang): thanh dài "dòng: 3·10⁹ bộ", thanh ngắn "mẫu: ≤ 10⁸ bộ", dưới là chấm "giữ trọn: 1/30 số người" (vòng 2; 3,3·10⁶ trên 10⁸ người); cột phải (lọc thư): thanh dài "S: từ 20 GB", thanh ngắn "mảng: 1 GB", dưới là hai chấm so sánh "thư lạ: 10⁶" (nét đứt) và "tra đĩa: 21 600" (viền đậm); mỗi cột một tỷ lệ riêng | hai thanh trạng thái (nền nhạt, viền đậm); chấm "tra đĩa" viền đậm | "Trạng thái nhỏ hơn dữ liệu từ 20 lần." |
| H18 | `grades-hai-truong-slide.svg` | `s07-01` | cấu trúc | hai khối "trường U1", "trường U2"; mỗi khối hai hộp "CS101" và "SV 123"; nét nối hai hộp CS101 nhãn "hai học phần"; nét nối hai hộp 123 nhãn "hai sinh viên" | hai nét nối (nét đứt) | "Mã chỉ duy nhất trong trường." (dòng dưới hình `s07-01`, vòng 2, 3) |
| H19 | `chia-mang-bit-slide.svg` | `s07-09` | so sánh | trường hợp $n=8$, $m=2$, $k=2$ của lời giải (vòng 1), không ghi đáp số: trái: mảng 8 bit chung, hai khóa $v$, $w$, bốn mũi tên "h₁", "h₂", hai mũi tên trúng cùng một ô, nhãn "trùng ô", nhãn "một mảng"; phải: hai mảng 4 bit, "h₁" của $v$, $w$ vào mảng 1, "h₂" vào mảng 2, nhãn "hai mảng con" | ô bị trúng nền `term-b` | "Mảng chia: mỗi hàm băm một mảng con." |
| H20 | `bloom-dinh-nghia-slide.svg` | `s04-03` | cấu trúc, trạng thái cấu trúc dữ liệu | vẽ lại ở vòng 1 với hai khóa: mảng $n$ ô bit (vẽ 11 ô, không số liệu của ví dụ); hai khóa $v_1$, $v_2\in S$, mỗi khóa một kiểu gạch nền trên các ô nó đặt, không nhãn $h_i$; dưới mảng hai khóa hỏi: "y₁: có bit 0", "loại"; "y₂" đọc các ô đều bằng 1, một phần do $v_1$, một phần do $v_2$ đặt, nhãn "y₂: đều là 1", "cho qua", "dương giả" (7 nhãn) | ô của $v_1$, $v_2$ hai kiểu gạch; ô bit 0 của $y_1$ nét đứt | tiêu đề `s04-03`: "Bộ lọc Bloom: khóa lạ chỉ lọt khi cả $k$ bit là 1" |
| H21 | `ha-nguong-slide.svg` | `s03-02` | quá trình (quy tắc hạ ngưỡng) | trục ô thùng "0" … "9", bộ xếp chồng trên thùng của khóa (dữ liệu khái quát, không phải năm bộ); vạch "τ cũ"; nhãn "vượt G" trên đống bộ; cột giá trị băm lớn nhất gạch chéo nhãn "bỏ giá trị c"; vạch mới nhãn "τ ← c − 1" lệch trái; vòng 1: nhãn "nhảy qua ô trống" giữa vạch τ cũ và $c$ | cột bị bỏ (nét đứt) và vạch $\tau$ mới (`term-a`, đậm) | "Bỏ trọn giá trị băm lớn nhất: mẫu vẫn trọn khóa." |

Chồng lớp (H7, H11, H12) dùng `figure.handrun-stack` (mục 2). Trang có hình: 21 trang (`s01-07`, `s01-11`, `s01-13`, `s02-01`, `s02-06`, `s03-01`, `s03-02`, `s03-04`, `s03-08`, `s03-09`, `s04-01`, `s04-03`, `s04-05`, `s04-06`, `s04-09`, `s04-10`, `s05-01`, `s05-03`, `s06-01`, `s07-01`, `s07-09`). Mỗi mạch nội dung có ít nhất một hình (NT29): mạch 1 ba, mạch 2 hai, mạch 3 năm, mạch 4 sáu, mạch 5 hai, mạch 6 một, recitation hai (tổng 21). Khẳng định của mỗi hình nằm trên mặt trang (NT25): là tiêu đề (`s01-11`, `s01-13`, `s05-01`) hoặc một dòng ngay trên hay dưới hình, và được tính vào số đếm. Các trang chạy tay `s01-09`, `s02-08`, `s03-11`, `s05-06` dùng bảng vết hiện dần theo hàng (NT30: bảng vết là bảng tính của NT23), không hình.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên; loại nội dung NT30; nguồn trong ghi chú; mặt trang (chữ cuối hay gần cuối); hình hay fragment; ghi chú diễn giả (tóm tắt); quyết định; số đếm dự kiến (bộ đếm mô phỏng, mục 10); `note-topic-id`; mục tiêu (NT34). Trang không có trường "Hình" là trang không hình.

### Mạch 1 — Mở đầu (`#/1`, 15 trang, 22 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng mô hình dòng một lượt của ghi chú §1.1–§1.3 (trạng thái theo câu hỏi, Định nghĩa 08.1, Thuật toán 08.2 với listing và chạy tay, Định nghĩa 08.3) và bước 1–3 của NT-DSFA-14 cho hai bài toán (§1.4): bài toán lấy mẫu (`s01-11`), ví dụ có câu hỏi (`s01-12`); bài toán lọc (`s01-13`), ví dụ (`s01-14`); bảng ứng dụng (`s01-15`). Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán. Ví dụ tính tay chính của mạch: vết chạy trên dòng cảm biến (`s01-09`).

#### `lec08-s01-01` — Bìa

- **Mục đích; việc của sinh viên:** nêu luận đề của bài; đọc.
- **Mặt trang:**
  - tiêu đề "Dòng dữ liệu: mô hình, lấy mẫu và lọc", "Bài 08"
  - luận đề "Chọn đúng đơn vị lấy mẫu và chấp nhận sai một phía để trạng thái vừa bộ nhớ." (18 âm tiết ≤ 22, một câu, không `<br>`, `THESIS22`)
  - tên học phần, học kỳ, trường; ghi công "Theo *Mining of Massive Datasets*, http://www.mmds.org" (NT-DSFA-6, NT-DSFA-8)
- **Ghi chú diễn giả:** hai bài toán của bài là đo tỷ lệ lặp của người dùng trên dòng truy vấn và lọc thư theo $10^9$ địa chỉ trong 1 GB. "Đơn vị lấy mẫu" là khóa: giữ hay bỏ cả người dùng, không từng bộ. "Sai một phía": bộ lọc có thể cho qua nhầm, không loại nhầm. Cụ thể: mẫu theo khóa giữ bộ khi $h(\kappa)<a$, bộ lọc Bloom dùng 8 bit mỗi địa chỉ và sáu hàm băm. Nguồn: ghi chú, đoạn mở đầu.
- **Quyết định:** thêm; luận đề theo `outline.md` §1.2, đổi "để dòng vừa bộ nhớ" thành "để trạng thái vừa bộ nhớ" (dòng không cần vừa; trạng thái phải vừa; mục 12). Các từ "đơn vị lấy mẫu", "sai một phía", "trạng thái" đã có ở Bài 01 (Ví dụ 01.4, bảng nhóm bài Mục 4.1).
- **Số đếm:** không tính (bìa). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec08-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** mạch 1, khung NT11.
- **Mục đích:** nhắc hai kết quả dùng ngay (Ví dụ 01.4, hàm băm) và quy ước $b$; kỳ vọng của tổng nhắc ở `s02-02`, nơi dùng nó (vòng 3).
- **Việc của sinh viên:** tính tỷ số trên mẫu khi $\mu_1=0$, $\mu_2=10$ (đáp số $1/19$ so với 1: mọi truy vấn đều lặp mà mẫu vẫn đo ra rất thấp).
- **Loại NT30:** không thuộc năm loại (nhắc lại).
- **Nguồn:** ghi chú, Kiến thức tiên quyết; Ví dụ 01.4, Định nghĩa 01.8, Mệnh đề 01.20.
- **Mặt trang:**
  - "**Nhắc lại:** giữ mỗi bản ghi với $1/10$:"
  - công thức hiển thị $\underbrace{\dfrac{\mu_2}{10\mu_1+19\mu_2}}_{(1)}<\underbrace{\dfrac{\mu_2}{\mu_1+\mu_2}}_{(2)}$, rồi dòng thay số hiển thị $\mu_1=\mu_2=10:\ \tfrac1{29}<\tfrac12$
  - `.formula-legend`: "(1) trên mẫu · (2) tỷ lệ lặp; $\mu_1$, $\mu_2$: số truy vấn một người gõ một, hai lần."
  - "**Nhắc lại:** cùng khóa, cùng thùng."
  - "**Ký hiệu:** $b$ số thùng."
- **Ghi chú diễn giả:** $\mu_1$, $\mu_2$ đếm các truy vấn phân biệt mà một người dùng gõ đúng một lần, đúng hai lần; vế trái là tỷ số trên mẫu, vế phải là tỷ lệ lặp thật. Với $\mu_1=\mu_2=10$: $10/(100+190)=1/29$ so với $1/2$. Tuyến tính của kỳ vọng: kỳ vọng của tổng bằng tổng kỳ vọng. Bài 01 ký hiệu số thùng là $B$; bài này đổi sang $b$ để dành $B$ cho mảng bit. Tuyến tính của kỳ vọng không cần độc lập; tích xác suất cho phép thử độc lập (Định lý 06.8) dùng ở mạch 4. Bất biến vòng lặp (Mệnh đề 01.12) dùng ở các trang "Tính đúng:". Cây tìm kiếm cân bằng (chèn, xóa, tìm lớn nhất $O(\log G)$) dùng ở mạch 3. Nguồn: ghi chú, Kiến thức tiên quyết.
- **Quyết định:** thêm; tỷ số đưa ra dòng hiển thị và thêm dòng nghĩa của $\mu_1$, $\mu_2$ (NT9, cổng 2026-12-23); vòng 1: nhãn (1), (2) cho hai vế và dòng thay số $1/29<1/2$ (NT31), tỷ lệ lặp có định nghĩa ở lần đầu xuất hiện.
- **Số đếm:** 37. **note-topic-id:** `lec-08-topic-01`. **Mục tiêu:** 2, 6.

#### `lec08-s01-03` — Mục tiêu học tập

- **Mặt trang:** sáu dòng, mỗi dòng động từ cộng đối tượng, ≤ 12 âm tiết (NT11, NT34), theo sáu mục tiêu của ghi chú:
  1. "Đặc tả thuật toán dòng một lượt" (7)
  2. "Chứng minh mẫu theo khóa giữ trọn mỗi khóa" (10)
  3. "Duy trì mẫu theo khóa dưới ngân sách" (8)
  4. "Chứng minh xác suất có mặt của hồ chứa" (9)
  5. "Xây, kiểm tra bộ lọc Bloom; chứng minh không âm giả" (11)
  6. "Tính dương giả, chọn số hàm băm và số bit" (10)
- **Ghi chú diễn giả:** đủ câu của sáu mục tiêu (ghi chú, Mục tiêu học tập), mỗi mục tiêu kèm mạch và bài tập theo mục 7: 1 ở mạch 1, Bài tập 08.1, 08.10, 08.11; 2 ở mạch 2, Bài tập 08.2, 08.3, 08.15; 3 ở mạch 3, Bài tập 08.5; 4 ở mạch 3, Bài tập 08.4, 08.8–08.11, 08.16; 5 ở mạch 4, Bài tập 08.6; 6 ở mạch 4–5, Bài tập 08.7, 08.12–08.14, 08.17, 08.18. Mục tiêu 1 đủ: trạng thái, phép cập nhật, chi phí theo phần tử; mục tiêu 6 đủ: định cỡ mảng bit. Nguồn: ghi chú Bài 08, Mục tiêu học tập; `exercises.md`, bảng mục tiêu.
- **Quyết định:** thêm; dạng ngắn theo `outline.md` §6.1, sửa dòng 2, 4, 5, 6 để giữ đủ động từ của ghi chú (mục 12).
- **Số đếm:** 54 (trần 60). **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả sáu.

#### `lec08-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`:
  1. "Mở đầu: dòng dữ liệu một lượt và hai bài toán"
  2. "Lấy mẫu theo đơn vị thống kê: mẫu theo khóa"
  3. "Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa"
  4. "Lọc thành viên: bộ lọc Bloom"
  5. "Chọn số hàm băm và cỡ mảng bit"
  6. "Tổng kết"
  7. "Bài tập trên lớp"
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán lấy mẫu, mạch 4–5 giải bài toán lọc; mạch 2, 4 là thuật toán chính, mạch 3, 5 là cải tiến khi giới hạn của thuật toán chính lộ ra. Đọc trước: ghi chú Bài 08, Mục 1. Nguồn: ghi chú Bài 08, tên các mục `##`.
- **Quyết định:** thêm; tên mạch 2–5 trùng tên mục `##` của ghi chú (`NOTECOPY` dự kiến, mục 11).
- **Số đếm:** 53 (trần 60). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec08-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** mạch 1, khung NT11: một hộp duy nhất nêu câu hỏi trung tâm của ghi chú.
- **Việc của sinh viên:** đoán trạng thái cần giữ cho mỗi yêu cầu trước khi học.
- **Mặt trang:**
  - "**Mô hình:** mỗi bản ghi chỉ đọc một lần." "**Câu hỏi:** giữ gì để đo tỷ lệ lặp và lọc thư theo $10^9$ địa chỉ trong 1 GB?" (một hộp, hai đoạn `<p>`, mỗi đoạn ≤ 20; vòng 1: nhãn mô hình cho câu mô tả, nhãn câu hỏi cho câu hỏi; vòng 2: "giữ gì" trùng tiêu đề `s06-01`)
- **Ghi chú diễn giả:** câu trả lời theo mạch, chỉ ở đây: mạch 2: tham số của một hàm băm và ngưỡng $a$, cùng mẫu trọn khóa; mạch 3: ngưỡng giảm dần giữ mẫu ≤ $G$ bộ, hồ chứa giữ đúng $s$ phần tử; mạch 4: mảng 8 bit mỗi địa chỉ, không âm giả; mạch 5: $k=6$ hàm băm, $p_{FP}$ khoảng $0{,}0216$; $p_0=0{,}01$ cần 10 bit mỗi địa chỉ. Hai yêu cầu: máy tìm kiếm nhận bộ (người dùng, truy vấn, thời điểm), chỉ lưu được khoảng $1/10$; máy chủ thư đối chiếu mỗi thư với $10^9$ địa chỉ được phép. Nguồn: ghi chú, đoạn mở đầu.
- **Quyết định:** thêm; câu hỏi theo `outline.md` §1.2 (bản biên tập v1).
- **Số đếm:** 30. **note-topic-id:** đoạn mở đầu. **Mục tiêu:** —.

#### `lec08-s01-06` — Trạng thái do câu hỏi quyết định

- **Mạch / bước:** mạch 1; vấn đề mở mô hình dòng (ghi chú §1.1).
- **Mục đích:** cho thấy mỗi câu hỏi cần một phần riêng của lịch sử, chọn trước khi dòng bắt đầu; hàng cuối (vòng 1): câu hỏi không tính được từ trạng thái thì không có câu trả lời.
- **Việc của sinh viên:** điền cột "Sau 8 số" của mỗi hàng trước khi bấm.
- **Loại NT30:** so sánh ba câu hỏi trên cùng dòng: bảng.
- **Nguồn:** ghi chú §1.1, Ví dụ 08.1 (MMDS §4.1.2, Hình 4.1).
- **Mặt trang:**
  - "Dòng cảm biến $1,5,2,7,4,0,3,5$; hỏi sau mỗi số."
  - bảng `Câu hỏi | Giữ | Sau 8 số`: lớn nhất | $M$ | $7$; trung bình | tổng $T$, $r$ | $27/8$; trung bình 24 số cuối | 24 số cuối | $27/8$; số thứ ba | chỉ $M$, $T$, $r$ | không còn
- **Fragment** (NT-DSFA-16 c, mạch mở đầu; bốn lượt): dòng cảm biến, cột "Câu hỏi" và "Giữ" đứng sẵn; mỗi lượt hiện ô "Sau 8 số" của một hàng (`td.fragment`), theo thứ tự lớn nhất, trung bình, 24 số cuối, số thứ ba; ô "không còn" vừa hiện viền đậm.
- **Ghi chú diễn giả:** một triệu cảm biến, mỗi cảm biến 10 số đo 4 byte mỗi giây: $10\cdot4\cdot86\,400=3\,456\,000$ byte mỗi ngày một cảm biến, khoảng 3,5 TB cả mạng (MMDS §4.1.2). Hai câu hỏi đầu giữ một hay hai số dù dòng dài bao nhiêu; câu thứ ba giữ không quá 24 số. Câu hỏi “số đo thứ ba là bao nhiêu” không trả lời được từ hai trạng thái đầu; từ trạng thái thứ ba thì mất khi đã đọc từ 27 số. Nguồn: ghi chú §1.1, Ví dụ 08.1.
- **Quyết định:** thêm. Vòng 2: thêm fragment theo hàng (điều phối viên cho phép, NT-DSFA-16 c).
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-03`. **Mục tiêu:** 1.

#### `lec08-s01-07` — Thuật toán dòng một lượt

- **Mạch / bước:** mạch 1; định nghĩa mô hình (Định nghĩa 08.1).
- **Mục đích:** định nghĩa trạng thái, phép cập nhật, phép trả lời; mỗi phần tử đọc một lần.
- **Việc của sinh viên:** chỉ trên hình đường đi của $x_r$; giải thích vì sao đọc lại kho thì không là thuật toán dòng một lượt.
- **Loại NT30:** cấu trúc, quá trình: hình H1.
- **Nguồn:** ghi chú §1.1, Định nghĩa 08.1 và đoạn sau.
- **Mặt trang:**
  - "**Định nghĩa 08.1.** Thuật toán dòng một lượt (one-pass streaming algorithm): trạng thái ban đầu, phép cập nhật, phép trả lời."
  - "Phần tử đã qua không đọc lại được." (khẳng định của hình, ngay dưới hình)
- **Hình:** `mo-hinh-dong-slide.svg` (H1, mục 5); nhãn "dòng: 3,5 TB/ngày", "cập nhật", "trạng thái: vài từ", "trả lời", "kho lưu trữ", "không đọc lại" (vòng 2 gộp hai nhãn, 6 nhãn); dải dòng chạy tràn mép khung, hộp trạng thái vẽ nhỏ (vòng 1).
- **Ghi chú diễn giả:** trạng thái có giá trị ban đầu trước phần tử thứ nhất. Phép cập nhật nhận trạng thái sau $r-1$ phần tử và $x_r$, trả trạng thái sau $r$ phần tử; phép trả lời chỉ thấy trạng thái. Bộ nhớ làm việc (working store) có dung lượng giới hạn; kho lưu trữ (archival store) có thể ghi dòng nhưng không được đọc để trả lời. Câu hỏi đăng ký trước và được trả lời sau mỗi phần tử là truy vấn thường trực (standing query). Phản ví dụ: tính trung bình bằng cách đọc lại kho sau mỗi số đọc mỗi phần tử nhiều lần. Nguồn: ghi chú Định nghĩa 08.1; MMDS §4.1.1–4.1.2.
- **Quyết định:** thêm; khẳng định của hình ở dòng 2, viết lại để không chép câu của ghi chú (NOTECOPY, cổng 2026-12-23).
- **Số đếm:** 29 (trần 30, có hình). **note-topic-id:** `lec-08-topic-03`. **Mục tiêu:** 1.

#### `lec08-s01-08` — Thuật toán: giá trị lớn nhất

- **Mạch / bước:** mạch 1; thuật toán phụ, vòng rút gọn: ý tưởng (dòng đầu), listing.
- **Mục đích:** viết khuôn ba thủ tục mà mọi thuật toán dòng của bài theo.
- **Việc của sinh viên:** chỉ ra trạng thái, dòng cập nhật, dòng trả lời.
- **Loại NT30:** quá trình: listing (số bước là danh sách trong `<pre>`).
- **Nguồn:** ghi chú §1.2, Thuật toán 08.2.
- **Mặt trang:**
  - "So số mới với $M$, giữ số lớn hơn; ba thủ tục là khuôn chung của bài."
  - "**Đầu vào:** dòng số thực $x_1,x_2,\ldots$. **Đầu ra:** sau mỗi phần tử, $M=\max\{x_1,\ldots,x_r\}$."

```
GIÁ-TRỊ-LỚN-NHẤT(x₁, x₂, …)
  M ← KHỞI-TẠO()                ▷ khởi tạo
  khi xᵣ đến:
    M ← CẬP-NHẬT(M, xᵣ)         ▷ cập nhật
  khi có truy vấn:
    trả TRẢ-LỜI(M)              ▷ trả lời

KHỞI-TẠO(): trả −∞
CẬP-NHẬT(M, x):
  nếu x > M: trả x
  trả M
TRẢ-LỜI(M): trả M
```

- **Ghi chú diễn giả:** mật độ trang listing: một cột 11 dòng, thủ tục dài nhất 6 dòng. Truy vấn trước phần tử đầu ($r=0$) trả $-\infty$, nghĩa là chưa có số đo. Mỗi lần cập nhật một phép so và tối đa một phép gán; mỗi lần trả lời một phép đọc. Mã: `khoi_tao`, `cap_nhat`, `tra_loi`, `gia_tri_lon_nhat` trong `mo_hinh_dong.py`. Nguồn: ghi chú Thuật toán 08.2.
- **Quyết định:** thêm; trang cài đặt riêng không có (thuật toán phụ).
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-04`. **Mục tiêu:** 1.

#### `lec08-s01-09` — Ví dụ: vết chạy trên dòng cảm biến ▶

- **Mạch / bước:** mạch 1; chạy tay ngay sau listing (ví dụ tính tay chính của mạch, NT23).
- **Mục đích:** chạy *cập nhật* tám lần cho $M$ và song song cho tổng $T$; thấy trạng thái thay cho lịch sử.
- **Việc của sinh viên:** đoán $M$, $T$ trước mỗi lượt bấm.
- **Loại NT30:** quá trình: bảng vết hiện dần theo hàng.
- **Nguồn:** ghi chú Ví dụ 08.2, đoạn "Tính đúng." sau mã.
- **Mặt trang:**
  - "*khởi tạo*: $M=-\infty$, $T=0$; $T\leftarrow T+x_r$ mỗi lượt."
  - bảng `r | xᵣ | M | T`: 1 | 1 | 1 | 1; 2 | 5 | 5 | 6; 3 | 2 | 5 | 8; 4 | 7 | 7 | 15; 5 | 4 | 7 | 19; 6 | 0 | 7 | 19; 7 | 3 | 7 | 22; 8 | 5 | 7 | 27
  - "**Bất biến:** sau $x_r$, $M=\max\{x_1,\ldots,x_r\}$; mỗi lượt so $x_r$ với $M$."
  - "*trả lời*: $M=7$, $T/r=3{,}375$; tám số đã bỏ."
  - lớp phủ ở lượt *trả lời* (vòng 2), không chữ: cột $x_r$ nền xám (đã bỏ), cột $M$, $T$ viền đậm (trạng thái)
- **Fragment** (lượt 0 *khởi tạo* hiện dòng đầu; 8 lượt *cập nhật*, rồi 1 lượt *trả lời* cùng lớp phủ): mỗi lượt hiện một hàng $r$ của bảng (hàng $r$ vừa hiện viền đậm ô đổi: $M$ đổi ở $r=1,2,4$); lượt 9 hiện dòng *trả lời*. Dòng "Bất biến:" đứng sẵn.
- **Ghi chú diễn giả:** bất biến chứng minh bằng quy nạp như Mệnh đề 01.12: $r=1$ cho $x_1>-\infty$; nếu đúng sau $x_r$ thì CẬP-NHẬT trả số lớn hơn trong $\max\{x_1..x_r\}$ và $x_{r+1}$. Trạng thái sau tám phần tử là ba số $M$, $T$, $r$. Nguồn: ghi chú Ví dụ 08.2 và đoạn tính đúng sau Thuật toán 08.2.
- **Quyết định:** thêm; tám hàng (trần 8 hàng của NT-DSFA-7).
- **Số đếm:** 30 (khi mọi fragment đã hiện). **note-topic-id:** `lec-08-topic-04`. **Mục tiêu:** 1.

#### `lec08-s01-10` — Ba câu hỏi đủ trạng thái cỡ hằng; hai bài toán sau thì không

- **Mạch / bước:** mạch 1; đánh giá (Định nghĩa 08.3) cho thuật toán phụ và ba câu hỏi.
- **Mục đích:** nêu bốn đại lượng chi phí của thuật toán dòng, đếm cho ba câu hỏi đầu của `s01-06`, và vì sao hai bài toán không có trạng thái cỡ hằng.
- **Việc của sinh viên:** nêu vì sao ô bộ nhớ của hai hàng cuối không thể là vài từ.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú §1.3, Định nghĩa 08.3 và bảng sau.
- **Mặt trang:**
  - "**Mô hình:** bộ nhớ: từ máy (machine word); thời gian: phép."
  - bảng `Câu hỏi | Bộ nhớ | Phép mỗi số | Lượt đọc | Sai số`: lớn nhất | $1$ | $1$ | $1$ | $0$; trung bình | $2$ | $2$ | $1$ | $0$; 24 số cuối | 24 số; tổng, vị trí, đếm | $4$ | $1$ | $0$; tỷ lệ lặp | mẫu: ? | ? | $1$ | ?; lọc thư | thay $S$: ? | ? | $1$ | ?
  - hình thức bảng (vòng 3): hai hàng có "?" nền nhạt, viền đậm
- **Ghi chú diễn giả:** Vòng 3: hai hàng cuối không có trạng thái cỡ hằng: tỷ lệ lặp không biết trước truy vấn nào sẽ được gõ lại, nên phải giữ một mẫu bộ; lọc thư cần một trạng thái thay cho cả danh sách $S$ (ghi chú §1.4). Hàng 24 số cuối: 4 phép là trừ số cũ, cộng số mới, ghi đè, tăng vị trí. Định nghĩa 08.3: bộ nhớ là số từ của trạng thái, nhỏ hơn lịch sử; cập nhật là số phép mỗi phần tử, không tăng theo $r$; lượt đọc bằng 1; sai số nêu đại lượng nào xấp xỉ, theo tỷ lệ hay xác suất, dưới giả thiết nào. Hàng cuối dùng bộ đệm vòng 24 ô (ring buffer) cùng tổng, vị trí ghi, số đếm $\min(r,24)$; bốn phép: trừ số cũ, cộng số mới, ghi đè, tăng vị trí theo modulo 24. Bộ đếm $r$ tính là 1 từ (mọi $r<2^{64}$). Cả ba câu hỏi đọc mỗi phần tử một lần và có trạng thái cỡ hằng trả lời chính xác; hai bài toán sau thì không: chúng có sai số khác không. Câu hỏi "tổng mọi số": 1 từ, 1 phép cộng, 1 lượt, không sai số. Nguồn: ghi chú §1.3.
- **Quyết định:** thêm.
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-05`. **Mục tiêu:** 1.

#### `lec08-s01-11` — Lấy mẫu theo đơn vị thống kê: giữ hay bỏ ngay khi bộ đến

- **Mạch / bước:** mạch 1, bước 1 của bài toán 1 (Định nghĩa 08.4).
- **Mục đích:** phát biểu bài toán với đầu vào, đầu ra, giới hạn; nêu nghĩa của "giữ", "bỏ".
- **Việc của sinh viên:** chỉ trên hình các bộ phải cùng có mặt.
- **Loại NT30:** cấu trúc dữ liệu: hình H2.
- **Nguồn:** ghi chú §1.4, Định nghĩa 08.4 và đoạn trước (MMDS §4.2.1).
- **Mặt trang:**
  - tiêu đề là khẳng định của hình H2 (NT16, NT25; 14 âm tiết, một dòng)
  - "**Đầu vào:** dòng bộ, khóa $\kappa(x)$; tỷ lệ $a/b$."
  - "**Đầu ra:** mỗi khóa đủ mọi bộ hoặc vắng, có mặt với $a/b$."
  - "**Mô hình:** một lượt; ngoài mẫu, vài từ."
- **Hình:** `bai-toan-ty-le-lap-slide.svg` (H2; vòng 1: nhãn "khóa: người dùng", "trọn khóa: đủ ba bộ", "chỉ lưu 1/10"; vòng 2: "trọn khóa: ba hoặc không", năm nhãn $r$ gộp thành một trục "r = 1 … 5", mục 5).
- **Ghi chú diễn giả:** giữ là ghi bộ vào mẫu; bỏ là không ghi, và bộ đã bỏ không đọc lại được. Tỷ lệ lặp của một người dùng là số truy vấn phân biệt gõ từ hai lần chia cho số truy vấn phân biệt. Khóa là đơn vị mà câu hỏi gộp, ở đây là người dùng. Trọn khóa: với mỗi khóa, hoặc mọi bộ đã đến của nó nằm trong $W_r$, hoặc không bộ nào. Mẫu sau $r$ bộ ký hiệu $W_r$. Xác suất lấy theo nguồn ngẫu nhiên của thuật toán, dòng cố định. Giới hạn đủ: đọc dòng đúng một lần; bộ nhớ ngoài mẫu chỉ vài từ, không có bảng theo khóa; số phép mỗi bộ không tăng theo $r$. Câu hỏi lấy từng bộ làm đơn vị (trung vị độ dài truy vấn) cần mẫu đúng $s$ bộ, không thuộc định nghĩa này (mạch 3). Nguồn: ghi chú Định nghĩa 08.4; MMDS §4.2.1.
- **Quyết định:** thêm; NT-DSFA-14: mở bằng trang bài toán có hình (phản hồi tác giả trong `outline.md`); cổng 2026-12-23: khẳng định của hình thành tiêu đề, thêm dòng "Mô hình:" (NT-DSFA-5).
- **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-08-topic-06`. **Mục tiêu:** 2.

#### `lec08-s01-12` — Ví dụ: mẫu đúng có đủ ba bộ của An hoặc không bộ nào

- **Mạch / bước:** mạch 1, bước 2 của bài toán 1; câu hỏi của mạch (NT33).
- **Mục đích:** cho thấy mẫu thiếu một bộ của An làm sai tỷ lệ lặp.
- **Việc của sinh viên:** chọn một phương án trước khi bấm.
- **Loại NT30:** so sánh theo người dùng: bảng.
- **Nguồn:** ghi chú Ví dụ 08.3.
- **Mặt trang:**
  - bảng `Mẫu | 1: “đồ thị” | 3: “đệ quy” | 4: “đồ thị” | Tỷ lệ lặp | Đúng?` (số đầu cột là vị trí $r$): đủ ba | ✓ | ✓ | ✓ | $1/2$ | ✓; thiếu một | ✓ | ✓ | ✗ | ? | ✗; vắng | ✗ | ✗ | ✗ | — | ✓
  - "**Câu hỏi:** hàng giữa: giữ từng bộ với $1/10$. Tỷ lệ lặp: $1/2$, $1/3$ hay $0$?"
  - "**Lời giải:** $0$: “đồ thị” còn một lần."
- **Fragment** (NT-DSFA-16 c, mạch mở đầu): một lượt hiện dòng "Lời giải:" cùng cột "Đúng?" (vòng 3).
- **Ghi chú diễn giả:** phương án sai và hiểu nhầm: $1/2$ (coi mẫu nào có An cũng giữ tỷ lệ của An), $1/3$ (chia số bộ lặp cho số bộ thay cho số truy vấn phân biệt). Đầu ra đúng với $a/b=1/10$: An có mặt với xác suất $1/10$, và khi có mặt thì đủ ba bộ. Nguồn: ghi chú Ví dụ 08.3.
- **Quyết định:** thêm; câu hỏi của mạch 1 (thay câu "cửa sổ 4 số" của câu hỏi tự kiểm tra §1 vì câu này đi thẳng vào bài toán của bài; mục 12).
- **Số đếm:** 40 (khi fragment đã hiện). **note-topic-id:** `lec-08-topic-06`. **Mục tiêu:** 2.

#### `lec08-s01-13` — Lọc thành viên: 8 bit cho mỗi địa chỉ

- **Mạch / bước:** mạch 1, bước 1 của bài toán 2 (Định nghĩa 08.5).
- **Mục đích:** phát biểu bài toán lọc với đầu vào, đầu ra, giới hạn.
- **Việc của sinh viên:** nêu vì sao hai cột trên hình lệch 20 : 1 (đáp: $10^9\cdot160$ bit là 20 GB, tức 160 : 8).
- **Loại NT30:** so sánh cỡ (hình H3).
- **Nguồn:** ghi chú §1.4, Định nghĩa 08.5 (MMDS §4.3.1).
- **Mặt trang:**
  - tiêu đề là khẳng định của hình H3 (NT16, NT25; 9 âm tiết)
  - "**Đầu vào:** danh sách cho phép $S$ gồm $m$ khóa (địa chỉ); dòng truy vấn $y$."
  - "**Đầu ra:** cho qua mọi $y\in S$, cho qua càng ít $y\notin S$ càng tốt."
  - giới hạn tài nguyên là nhãn trên hình (NT-DSFA-5; nhãn ≤ 5 âm tiết, không tính số đếm): S: từ 20 GB · 1 GB = 8·10⁹ bit · đĩa · chỉ khi cho qua · 10⁹ địa chỉ · địa chỉ: 160 bit (vòng 1: căn cứ của 8 bit mỗi địa chỉ; vòng 2 gộp nhãn bộ nhớ)
- **Hình:** `bai-toan-loc-thu-slide.svg` (H3).
- **Ghi chú diễn giả:** $10^9$ địa chỉ, mỗi địa chỉ từ 20 byte, tức từ 20 GB; bộ nhớ 1 GB là $8\cdot10^9$ bit, 8 bit cho mỗi địa chỉ cần từ 160 bit. Giới hạn đủ: trạng thái $n$ bit, nhỏ hơn số bit để lưu $S$; một lượt; số phép mỗi truy vấn không tăng theo $m$; đĩa chỉ được đọc để xác minh khóa đã được cho qua. "Cho qua" nghĩa là thư chuyển tới bước tra đĩa; chỉ bước này quyết định nhận thư. Nguồn: ghi chú Định nghĩa 08.5; MMDS §4.3.1.
- **Quyết định:** thêm; cổng 2026-12-23: khẳng định của hình thành tiêu đề, giới hạn tài nguyên thành nhãn hình, Ví dụ 08.4 tách sang `s01-14`.
- **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-08-topic-06`. **Mục tiêu:** 5.

#### `lec08-s01-14` — Ví dụ: đầu ra đúng trên ba truy vấn

- **Mạch / bước:** mạch 1, bước 2 của bài toán 2 (Ví dụ 08.4).
- **Mục đích:** cho dữ liệu nhỏ tính tay được, dùng lại ở mạch 4; phân biệt sai được phép và sai không được phép.
- **Việc của sinh viên:** điền cột "Đầu ra đúng" của mỗi truy vấn trước khi bấm.
- **Loại NT30:** so sánh theo truy vấn: bảng.
- **Nguồn:** ghi chú Ví dụ 08.4 (CS246 2017).
- **Mặt trang:**
  - "$S=\{25,159,585\}$; truy vấn 118, 29, 159."
  - bảng `Truy vấn | Thuộc $S$ | Đầu ra đúng | Trả sai`: 118 | không | loại | tra đĩa: được; 29 | không | loại | tra đĩa: được; 159 | có | cho qua | mất thư: cấm
- **Fragment** (NT-DSFA-16 c, mạch mở đầu; ba lượt): dòng $S$, cột "Truy vấn" và "Thuộc $S$" đứng sẵn; mỗi lượt hiện hai ô "Đầu ra đúng" và "Trả sai" của một truy vấn (`td.fragment` cùng `data-fragment-index`), theo thứ tự 118, 29, 159; ô "mất thư: cấm" vừa hiện viền đậm.
- **Ghi chú diễn giả:** dòng thư mang ba địa chỉ; mỗi địa chỉ thay bằng một số nguyên để tính tay. Bộ lọc nào cũng phải cho qua 159; cho qua 29 là sai được phép. Đầu ra đúng là loại, loại, cho qua. Định nghĩa 08.5 chỉ đòi cho qua mọi khóa thuộc $S$; một khóa ngoài $S$ được cho qua là sai nhưng được phép, chỉ tốn một lần tra đĩa. Mạch 4 chạy bộ lọc Bloom trên đúng ba truy vấn này. Nguồn: ghi chú Ví dụ 08.4.
- **Quyết định:** thêm (tách từ `s01-13` theo cổng 2026-12-23: khẳng định của hình H3 cần chỗ trên mặt trang; phần giảng lên 72, trong trần NT-DSFA-16 a). Vòng 2: thêm fragment theo truy vấn (điều phối viên cho phép, NT-DSFA-16 c).
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-06`. **Mục tiêu:** 5.

#### `lec08-s01-15` — Ứng dụng của hai bài toán

- **Mạch / bước:** mạch 1, bước 3 của hai bài toán.
- **Mục đích:** nêu vai của thuật toán trong hệ thống thật mà ghi chú dẫn.
- **Việc của sinh viên:** xếp mỗi hệ thống vào một bài toán và chỉ khóa hay tập $S$ của nó.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú §1.4 (hai đoạn "Ứng dụng.", đoạn Dropwizard), §3.3 (Dropwizard cài Thuật toán 08.16), Nhận xét 08.33 (Cassandra).
- **Mặt trang:**
  - bảng `Hệ thống | Bài toán | Khóa hay tập $S$ | Quyết định`: OpenTelemetry | theo khóa | mã vết (trace) | cả vết hoặc không; Dropwizard | theo bộ, cỡ cố định | số đo | phân vị; Cassandra, RocksDB | lọc | khóa trong tệp | vắng: không đọc tệp
- **Fragment** (NT-DSFA-16 c, mạch mở đầu; ba lượt, vòng 3): cột "Hệ thống" đứng sẵn; mỗi lượt hiện ba ô còn lại của một hàng (`td.fragment`), để sinh viên xếp trước khi bấm.
- **Ghi chú diễn giả:** khóa của OpenTelemetry là mã vết của một yêu cầu, chung cho mọi máy: mọi thao tác của một vết cùng được giữ hay bỏ, máy nào cũng quyết định như nhau, đó là trọn khóa trong hệ thống thật. Dropwizard `UniformReservoir` giữ một mẫu đúng $s$ số đo để tính phân vị: câu hỏi theo từng bộ, cỡ mẫu cố định. Hai lớp cài đặt là `TraceIdRatioBased` (OpenTelemetry) và `UniformReservoir` (Dropwizard). OpenTelemetry: quyết định là hàm tất định của mã vết, nên mọi thao tác của một vết (trace) nhận cùng quyết định trên mọi máy (OpenTelemetry, "Tracing SDK"). Dropwizard Metrics: `UniformReservoir` giữ mẫu đúng $s$ số đo thời gian chạy để tính phân vị (Dropwizard Metrics, "Uniform Reservoirs"; thuật toán R của Vitter, mạch 3). Cassandra và RocksDB: mỗi tệp SSTable hay SST có một bộ lọc trả "chắc chắn không có" hay "có thể có", chỉ tệp nhận câu thứ hai được đọc (Apache Cassandra, "Bloom Filters"; RocksDB Wiki, "RocksDB Bloom Filter"). Máy tìm kiếm: MMDS §4.2.1–4.2.2. Không số liệu hiệu năng. Nguồn: ghi chú §1.4, §3.3; tài liệu hệ thống mở ngày 23/12/2026.
- **Quyết định:** thêm; một bảng cho hai bài toán (như Bài 13 `s01-11`); vòng 3: hai ngoại lệ NT-DSFA-14 ghi ở mục 12.1 và mục 22: ứng dụng của bài toán 1 đứng sau bài toán 2 để có một bảng so sánh; mạch mở đầu không có bài tập cuối mạch (Bài tập 08.1 về nhà).
- **Số đếm:** 39. **note-topic-id:** `lec-08-topic-06`. **Mục tiêu:** 2, 5.

### Mạch 2 — Lấy mẫu theo đơn vị thống kê: mẫu theo khóa (`#/2`, 13 trang, 24 phút)

Bước NT-DSFA-14: tính chất (lời giải đơn giản lệch, `s02-01`–`s02-03`) → ý tưởng (`s02-04`–`s02-06`) → listing (`s02-07`) → chạy tay (`s02-08`) → cài đặt (`s02-09`) → đánh giá (`s02-10`, `s02-11`) → bài tập (`s02-12`). Bài toán, ví dụ và ứng dụng đã ở mạch 1 (`s01-11`–`s01-15`). Ví dụ tính tay chính: năm bộ với $h_3$ (Ví dụ 08.6). Câu hỏi của mạch: `s02-05`.

#### `lec08-s02-00` — Lấy mẫu theo đơn vị thống kê: mẫu theo khóa

- **Vị trí:** điểm vào mạch 2, `section.strand-title`, `id="mach-2"`.
- **Mặt trang:**
  - số "2."; tên mạch
  - lead: "Một hàm băm chọn trước dòng quyết định giữ hay bỏ cả người dùng, nên mẫu trọn khóa." (18 âm tiết)
  - keys: "$1/29$ thay $1/2$ · khóa · hàm băm · ngưỡng · cỡ mẫu kỳ vọng"
- **Ghi chú diễn giả:** mạch 1 đặt bài toán lấy mẫu, và Ví dụ 01.4 cho tỷ số $1/29$ thay cho $1/2$. Mạch này chứng minh lấy mẫu từng bộ lệch, thay bảng nhãn bằng một hàm băm, rồi chứng minh mẫu theo khóa trọn khóa với xác suất $a/b$. Cỡ mẫu kỳ vọng $ar/b$ tăng theo $r$, và giới hạn đó mở mạch 3. Nguồn: ghi chú §2.
- **Số đếm:** không tính (trang tiêu đề mạch). **note-topic-id:** `lec-08-topic-07`. **Mục tiêu:** 2.

#### `lec08-s02-01` — Lấy mẫu từng bộ tách cặp “đồ thị” của An

- **Mạch / bước:** mạch 2, bước 4 (tính chất: lời giải đơn giản không hợp).
- **Mục đích:** đếm trên cây hai bộ “đồ thị” của An: mẫu thấy một lần thường hơn thấy hai lần.
- **Việc của sinh viên:** cộng hai lá "một lần" trên hình.
- **Loại NT30:** quá trình (cây xác suất): hình H4.
- **Nguồn:** ghi chú §2.1, đoạn trước Mệnh đề 08.6.
- **Mặt trang:**
  - "Mỗi bộ được giữ độc lập, xác suất $1/10$."
  - "“Đồ thị” thấy hai lần: $1/100$; thấy một lần: $18/100$."
- **Hình:** `cay-hai-bo-slide.svg` (H4); khẳng định trên mặt trang là dòng 2; vòng 1: ô góc "An thật: 1/2", ngoặc dưới hai lá "một lần" nhãn "trông không lặp" (mục 5).
- **Ghi chú diễn giả:** hai bộ “đồ thị” ở $r=1$ và $r=4$ được giữ độc lập, mỗi bộ với xác suất $1/10$. Cùng giữ: $\frac1{10}\cdot\frac1{10}$. Đúng một bộ: hai nhánh, mỗi nhánh $\frac1{10}\cdot\frac9{10}$. Khi chỉ một bộ được giữ, mẫu ghi “đồ thị” như truy vấn không lặp, nên tỷ lệ lặp trên mẫu bị kéo xuống. Lấy mẫu từng bộ vẫn là một thuật toán dòng một lượt hợp lệ; lỗi nằm ở đơn vị lấy mẫu. Nguồn: ghi chú §2.1.
- **Quyết định:** thêm; mở mạch bằng giới hạn có số (NT14, CLAUDE.md "Algorithm clusters").
- **Số đếm:** 19 (trần 30). **note-topic-id:** `lec-08-topic-08`. **Mục tiêu:** 2.

#### `lec08-s02-02` — Lấy mẫu từng bộ làm lệch tỷ lệ lặp

- **Mạch / bước:** mạch 2, bước 4 (Mệnh đề 08.6, kết quả chính về tính chất của bài toán).
- **Mục đích:** tổng quát phép đếm của `s02-01` cho mọi $\eta$; tỷ số luôn nhỏ hơn tỷ lệ thật.
- **Việc của sinh viên:** thay $\eta=1/10$, $\mu_1=\mu_2=1$ vào công thức.
- **Loại NT30:** công thức trung tâm (NT31), không hình.
- **Nguồn:** ghi chú Mệnh đề 08.6 và chứng minh.
- **Mặt trang:**
  - "**Mệnh đề 08.6.** $\mu_1\ge0$, $\mu_2>0$ truy vấn gõ một, hai lần, không quá hai."
  - "Giữ độc lập, $\eta\in(0,1)$:"
  - công thức hiển thị $\dfrac{\underbrace{\eta^2\mu_2}_{(1)}}{\underbrace{\eta^2\mu_2}_{(1)}+\underbrace{\eta\mu_1}_{(2)}+\underbrace{2\eta(1-\eta)\mu_2}_{(3)}}=\dfrac{\eta\mu_2}{\mu_1+(2-\eta)\mu_2}<\dfrac{\mu_2}{\mu_1+\mu_2}$
  - chú giải (`formula-legend`) "(1) mỗi cặp giữ đủ · (2) mỗi truy vấn đơn · (3) mỗi cặp bị tách"
  - công thức hiển thị (dòng thay số) $\eta=\tfrac1{10},\ \mu_1=\mu_2=1:\ \dfrac{0{,}01}{0{,}01+0{,}1+0{,}18}=\dfrac1{29}<\dfrac12$
  - công thức hiển thị (vòng 3, dòng so sánh) $\eta(\mu_1+\mu_2)<\mu_1+(2-\eta)\mu_2\iff0<(1-\eta)(\mu_1+2\mu_2)$
  - hình thức (vòng 3): số hạng (3) và số $0{,}18$ cùng nền nhạt với hai lá một lần của H4
  - "**Trực quan.** Cặp bị tách làm lệch."
- **Ghi chú diễn giả:** số hạng (3) ứng với hai lá $9/100$ của cây ở trang trước; vế phải $\mu_2/(\mu_1+\mu_2)$ là tỷ lệ lặp thật, $1/2$ với An. Vế trái là tỷ số của hai số đếm kỳ vọng trên mẫu: số truy vấn thấy hai lần chia cho số truy vấn thấy ít nhất một lần. $\mu_1\ge0$; $\mu_2>0$ để tỷ lệ thật khác 0. Chứng minh ở ghi chú: biến chỉ báo cho mỗi truy vấn, tuyến tính của kỳ vọng; truy vấn một lần đóng góp $\eta\mu_1$; truy vấn hai lần đóng góp $\eta^2\mu_2$ và $2\eta(1-\eta)\mu_2$. So sánh bằng nhân chéo: bất đẳng thức tương đương $0<(1-\eta)(\mu_1+2\mu_2)$. Với $\mu_1=\mu_2=10$ và $\eta=1/10$: $1/29$, như Ví dụ 01.4. Khi $\eta$ tiến tới 1, tỷ số về $\mu_2/(\mu_1+\mu_2)$. Nguồn: ghi chú Mệnh đề 08.6.
- **Quyết định:** thêm; dòng "Chứng minh." chuyển sang ghi chú diễn giả để giữ ≤ 3 công thức hiển thị và trần; cổng 2026-12-23: đủ giả thiết của ghi chú trên mặt trang (NT2, NT5), nghĩa của $\mu_1$, $\mu_2$ tại chỗ (NT9).
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-08`. **Mục tiêu:** 2.

#### `lec08-s02-03` — Quyết định chỉ nhìn khóa thì mẫu trọn khóa

- **Mạch / bước:** mạch 2, bước 4 (Nhận xét 08.7): tính chất mà lời giải phải có.
- **Mục đích:** chỉ ra điều kiện đủ: quyết định chỉ phụ thuộc khóa thì mẫu trọn khóa, và thống kê theo khóa đúng.
- **Việc của sinh viên:** nêu thống kê nào còn đúng với khóa (người dùng, thời điểm); chuẩn bị cho Bài tập 08.2 cuối mạch.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Nhận xét 08.7 và bảng ba khóa.
- **Mặt trang:**
  - "Khóa có mặt giữ đủ bộ: thống kê của khóa đúng."
  - bảng `Thống kê | Khóa`: tỷ lệ lặp | người dùng; người gõ | truy vấn; lần gõ lại | (người dùng, truy vấn)
- **Ghi chú diễn giả:** thống kê chỉ phụ thuộc các bộ của một khóa thì tính đúng trên mẫu trọn khóa: với mỗi khóa có mặt, các bộ của khóa trong mẫu là mọi bộ của nó, nên tỷ lệ lặp hay số truy vấn của người đó tính trên mẫu bằng giá trị thật. Hai bộ cùng khóa nhận cùng quyết định vì quyết định là hàm của khóa. Khóa quyết định thống kê nào đúng: cùng dòng có thể lấy theo ba khóa của bảng. Nguồn: ghi chú Nhận xét 08.7.
- **Quyết định:** thêm.
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-08`. **Mục tiêu:** 2.

#### `lec08-s02-04` — Bảng nhãn đúng nhưng vượt bộ nhớ; hàm băm tính lại nhãn

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng, nửa đầu): cách trực tiếp và giới hạn của nó.
- **Mục đích:** cho thấy một quyết định cho mỗi khóa cần bảng tăng theo số khóa; hàm băm tính lại quyết định thay vì tra.
- **Việc của sinh viên:** tính cỡ bảng với $10^8$ người dùng.
- **Loại NT30:** trạng thái cấu trúc dữ liệu: bảng nhãn ba hàng (một hàng mỗi người), không bảng vết.
- **Nguồn:** ghi chú §2.2, Ví dụ 08.5 và đoạn sau.
- **Mặt trang:**
  - "Người mới: rút $\{0..9\}$, giữ khi là 0; người cũ: tra bảng."
  - bảng `Người | Số rút | Nhãn`: An | $0$ | giữ; Bình | $7$ | bỏ; Chi | $4$ | bỏ; ⋮ | ⋮ | ⋮
  - hình thức bảng (vòng 2): hàng cuối nền xám, ngoặc đứng bên phải bảng ghi $10^8$
  - "$10^8$ người, 16 byte mỗi hàng: $1{,}6\cdot10^9$ byte."
- **Ghi chú diễn giả:** trên năm bộ, An gặp ở $r=1$, Bình ở $r=2$, Chi ở $r=5$; bộ thứ ba và thứ tư của An tra bảng và được giữ. Mỗi hàng 16 byte. Bảng nhãn cho đúng đầu ra: An có đủ ba bộ, mỗi người có mặt với xác suất $1/10$. Nó vi phạm giới hạn bộ nhớ của Định nghĩa 08.4: số hàng tăng theo số người dùng, đưa bảng ra đĩa thì không kịp tra cho mỗi bộ. Một hàm băm cho cùng số thùng mỗi khi gặp lại cùng khóa, nên quyết định được tính lại ở mỗi bộ, không lưu hàng nào. Với $h$(An) = 0, $h$(Bình) = 7, $h$(Chi) = 4, hàm băm cho đúng mẫu của bảng nhãn. Nguồn: ghi chú Ví dụ 08.5.
- **Quyết định:** thêm; cổng 2026-12-23: bảng vết năm hàng thay bằng bảng trạng thái và một dòng kết quả (NT23: một ví dụ có chuỗi tính mỗi mạch).
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-09`. **Mục tiêu:** 2.

#### `lec08-s02-05` — Xác suất nằm ở phép chọn hàm băm

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng, nửa sau); câu hỏi của mạch (NT33).
- **Mục đích:** cho thấy ngẫu nhiên nằm ở một lần rút $\omega$ trước dòng; với $\omega$ cố định, mọi bộ của An cùng giá trị băm.
- **Việc của sinh viên:** đọc bảng, tìm các $\omega$ giữ An với $a=3$ trước khi sang trang sau.
- **Loại NT30:** so sánh mười hàm trong họ: bảng (vòng 1: đủ mười cột, để thấy mỗi khóa rơi vào mỗi thùng đúng một lần và cột $\omega=3$ trùng bảng nhãn).
- **Nguồn:** ghi chú §2.2, họ $h_\omega$, bảng ba cột, đoạn sau Định nghĩa 08.8.
- **Mặt trang:**
  - công thức hiển thị $h_\omega(u)=(u+\omega)\bmod10$
  - "$u$: mã của người; rút $\omega$ đều, một lần." (vòng 3: $u$ thay $c$, vì $c$ là chỉ số thùng ở `s02-10`)
  - bảng mười cột `Người (mã) | ω = 0 | 1 | 2 | ω = 3 (bảng nhãn) | 4 | 5 | 6 | 7 | 8 | 9`: An (7) | 7 | 8 | 9 | **0** | 1 | 2 | 3 | 4 | 5 | 6; Bình (4) | 4 | 5 | 6 | 7 | 8 | 9 | **0** | 1 | 2 | 3; Chi (1) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | **0** (số 0 viền đậm thành đường chéo; cột $\omega=3$ nền nhạt)
  - "Cột cố định: An cùng thùng." (vòng 2: cách đọc theo cột; cách đọc theo hàng do đường chéo số 0 viền đậm chở)
  - "**Câu hỏi:** giữ khi $h_\omega<3$. An được giữ với $\omega\in\{3\}$, $\{0,1,2\}$ hay $\{3,4,5\}$?"
- **Ghi chú diễn giả:** phương án sai và hiểu nhầm: $\{3\}$ (chỉ nhìn thùng $0$, quên ngưỡng nhận ba thùng); $\{0,1,2\}$ (lấy chính các thùng được nhận làm giá trị $\omega$). Khi $\omega$ chạy qua $\{0..9\}$, hàng của mỗi người đi qua mỗi thùng đúng một lần, nên mỗi người có giá trị $0$ với xác suất $1/10$. Hai người có mã cùng số dư khi chia 10 luôn cùng quyết định: giá trị băm của hai khóa khác nhau không độc lập trong họ này. Nguồn: ghi chú §2.2.
- **Quyết định:** thêm; câu hỏi của mạch 2; cổng 2026-12-23: công thức họ hàm băm viết bằng chữ HTML, không `\text{}` tiếng Việt (NT26).
- **Số đếm:** 28. **note-topic-id:** `lec-08-topic-09`. **Mục tiêu:** 2.

#### `lec08-s02-06` — Mẫu theo khóa với tỷ lệ $a/b$

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng thành định nghĩa: Định nghĩa 08.8) và lời giải câu hỏi.
- **Mục đích:** định nghĩa mẫu theo khóa bằng một ngưỡng trên giá trị băm; trả lời câu hỏi của `s02-05`.
- **Việc của sinh viên:** đọc trên hình khóa nào nằm dưới mỗi ngoặc.
- **Loại NT30:** quan hệ không gian: hình H5; công thức trung tâm (NT31).
- **Nguồn:** ghi chú Định nghĩa 08.8 và đoạn sau; hình `note-thung-va-nguong.svg` (vẽ lại nhãn ngắn).
- **Mặt trang:**
  - công thức hiển thị $W_r=\{x_i:\ i\le r,\ \underbrace{h(\kappa(x_i))}_{(1)}<\underbrace{\tA a}_{(2)}\}$
  - chú giải (`formula-legend`) "(1) thùng của khóa · (2) số thùng giữ, trên $b$ thùng"
  - "**Lời giải:** hàng An: 0, 1, 2 ở $\omega=3,4,5$; xác suất $3/10$."
  - "**Trực quan.** Tăng $a$ chỉ thêm khóa." (ngay dưới hình; là khẳng định của hình H5: ngoặc ngắn nằm trong ngoặc dài)
- **Hình:** `thung-nguong-slide.svg` (H5, vẽ lại ở vòng 2 với $\omega=9$ để không lộ đáp án của `s02-08`; nhãn "ω = 9 cố định"; ba ngoặc $a=1,5,8$).
- **Ghi chú diễn giả:** $h$ chọn một lần trước dòng, đi từ miền khóa vào $\{0,\ldots,b-1\}$; $0\le a\le b$. Dấu “<” nhận đúng $a$ thùng $0..a-1$; $a=0$ cho mẫu rỗng, $a=b$ giữ mọi bộ. Thùng chỉ là một giá trị của $h$, không chứa dữ liệu. Trên hình với $\omega=3$: An ở thùng 0, Chi ở thùng 4, Bình ở thùng 7; ngoặc dài chứa ngoặc ngắn nên khóa đã giữ ở ngưỡng nhỏ vẫn được giữ ở ngưỡng lớn. Tên tiếng Anh: key-based sampling; threshold. Nguồn: ghi chú Định nghĩa 08.8.
- **Quyết định:** thêm; lời giải câu hỏi của mạch ở trang kế (NT33); cổng 2026-12-23: khẳng định của hình là dòng "Trực quan." ngay dưới hình, không thêm chữ (NT25).
- **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-08-topic-09`. **Mục tiêu:** 2.

#### `lec08-s02-07` — Thuật toán: lấy mẫu theo khóa

- **Mạch / bước:** mạch 2, bước 6 (listing đầy đủ, Thuật toán 08.9).
- **Mục đích:** viết thuật toán với hai thủ tục con có tên; phép quyết định là SO-NGƯỠNG.
- **Việc của sinh viên:** chỉ dòng mang phép quyết định và dòng duy nhất ghi trạng thái.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 08.9.
- **Mặt trang:**
  - "**Đầu vào:** dòng bộ; $b$ thùng; $h$ vào $\{0..b-1\}$, chọn trước dòng; ngưỡng $a$."
  - "**Đầu ra:** mẫu $W_r$ của định nghĩa."

```
LẤY-MẪU-THEO-KHÓA(x₁, x₂, …; h, a)
  W ← ∅                          ▷ khởi tạo
  khi bộ xᵣ đến:
    κ ← TRÍCH-KHÓA(xᵣ)           ▷ trích khóa
    nếu SO-NGƯỠNG(κ, h, a):      ▷ so ngưỡng
      W ← W ∪ {xᵣ}               ▷ ghi vào mẫu
    không thì: bỏ xᵣ
  khi có truy vấn: tính trên W   ▷ trả lời

TRÍCH-KHÓA(x): trả người dùng của x
SO-NGƯỠNG(κ, h, a): trả h(κ) < a
```

- **Ghi chú diễn giả:** mật độ trang listing: một cột 9 dòng, thủ tục dài nhất 7 dòng. Bộ không được ghi là bị bỏ; thuật toán không lưu gì theo khóa. Trường hợp biên: $a=0$ không giữ bộ nào; $a=b$ giữ mọi bộ; khóa nhiều thành phần như (người dùng, truy vấn) thì $h$ tính trên cả cặp. Giả thiết cho xác suất $a/b$: với mỗi khóa cố định, $h(\kappa)$ đều trên $\{0..b-1\}$ theo phép chọn $h$. Nguồn: ghi chú Thuật toán 08.9.
- **Quyết định:** thêm.
- **Số đếm:** 21. **note-topic-id:** `lec-08-topic-10`. **Mục tiêu:** 2.

#### `lec08-s02-08` — Ví dụ: ba ngưỡng trên năm bộ ▶

- **Mạch / bước:** mạch 2, chạy tay ngay sau listing (ví dụ tính tay chính, NT23).
- **Mục đích:** chạy *trích khóa*, *so ngưỡng*, *ghi vào mẫu* trên năm bộ với $h_3$ cho ba ngưỡng.
- **Việc của sinh viên:** đoán ô "giữ" hay "bỏ" trước mỗi lượt bấm; tính $\lvert W_5\rvert$ cho $a=1$, $a=8$ (đáp: 3 và 5, ở ghi chú diễn giả).
- **Loại NT30:** quá trình: bảng vết hiện dần.
- **Nguồn:** ghi chú Ví dụ 08.6.
- **Mặt trang:**
  - "$h=h_3$." (giá trị băm của từng khóa đọc ở cột $h$ của bảng)
  - bảng `r | Khóa | h | a = 5 | W sau bước`: 1 | An | 0 | giữ | $\{1\}$; 2 | Bình | 7 | bỏ | $\{1\}$; 3 | An | 0 | giữ | $\{1,3\}$; 4 | An | 0 | giữ | $\{1,3,4\}$; 5 | Chi | 4 | giữ | $\{1,3,4,5\}$
  - "*trả lời*: $\lvert W_5\rvert=4$; An lặp $1/2$, đúng tỷ lệ thật."
- **Fragment** (5 lượt *trích khóa* rồi *so ngưỡng*, *ghi vào mẫu*; 1 lượt *trả lời*): hai cột $r$ và "Khóa" đứng sẵn; mỗi lượt hiện ba ô $h$, $a=5$, $W$ của một hàng (`td.fragment`, vòng 2), để sinh viên nhìn khóa mà đoán; ba ô $h=0$ của An cùng viền nét đứt; ô "giữ" vừa hiện có nền nhạt và viền đậm; lượt 6 hiện dòng *trả lời*. Dòng "$h=h_3$." đứng sẵn.
- **Ghi chú diễn giả:** mỗi hàng là một bộ: *trích khóa* cho cột "Khóa", *so ngưỡng* so cột $h$ với $a=5$, *ghi vào mẫu* là ô "giữ". Cùng cột $h$ với hai ngưỡng khác: $a=1$ chỉ giữ hàng có $h=0$; $a=8$ giữ cả năm. An có đủ ba bộ hoặc không bộ nào ở cả ba ngưỡng. Với $a=1$ mẫu có ba bộ của An; $a=5$ thêm Chi; $a=8$ thêm Bình. Hàm `lay_mau_theo_khoa(dong, h_omega(3), a)` của gói cho 3, 4, 5. Nguồn: ghi chú Ví dụ 08.6.
- **Quyết định:** thêm; năm hàng (≤ 8).
- **Số đếm:** 28 (khi mọi fragment đã hiện). **note-topic-id:** `lec-08-topic-10`. **Mục tiêu:** 2.

#### `lec08-s02-09` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** mạch 2, bước 7 (cài đặt, chỉ điểm cần lưu ý, NT-DSFA-16 e).
- **Mục đích:** nêu ba điểm khiến cài đặt sai dù listing đúng.
- **Việc của sinh viên:** với mỗi điểm, nêu phần nào của tính đúng bị mất nếu làm sai.
- **Loại NT30:** danh sách song song (≤ 4 mục).
- **Nguồn:** ghi chú Nhận xét 08.11, đoạn trước Hệ quả 08.12, câu hỏi tự kiểm tra 3 của §2; mã `lay_mau_theo_khoa.py`.
- **Mặt trang:**
  - "Hạt giống $\omega$ của $h$: rút một lần, chung mọi máy; thay bảng $1{,}6\cdot10^9$ byte."
  - "Đổi hạt giống giữa tháng: mất trọn khóa."
  - "Khóa nhiều thành phần: băm cả cặp."
- **Ghi chú diễn giả:** $h$ là hàm băm có tham số, như một hạt giống, chọn ngẫu nhiên một lần. Tính đều theo từng khóa là giả thiết về phép chọn hàm, không kiểm được trên một hàm đã chọn. Máy khởi động lại giữa tháng với hạt giống mới: hai bộ của cùng người, trước và sau, có thể nhận hai quyết định. Trong gói, `h` là tham số truyền vào `lay_mau_theo_khoa`. Nguồn: ghi chú Nhận xét 08.11; câu hỏi tự kiểm tra §2.
- **Quyết định:** thêm.
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-11`. **Mục tiêu:** 2.

#### `lec08-s02-10` — Tính đúng: lấy mẫu theo khóa

- **Mạch / bước:** mạch 2, bước 8 (Mệnh đề 08.10, kết quả chính).
- **Mục đích:** chứng minh trọn khóa bằng quy nạp theo $r$ và xác suất $a/b$ bằng hợp rời.
- **Việc của sinh viên:** chỉ bước dùng "$h$ cố định" và bước dùng "$h(\kappa)$ đều".
- **Loại NT30:** không thuộc năm loại (chứng minh); công thức trung tâm.
- **Nguồn:** ghi chú Mệnh đề 08.10 và chứng minh.
- **Mặt trang:**
  - "**Bất biến:** $W_0=\varnothing$; sau mỗi bộ,"
  - công thức hiển thị $W_r=\{x_i:\ i\le r,\ h(\kappa(x_i))<a\}$
  - danh sách đánh số, tên bước in nghiêng (NT6, GC29):
    1. "*Ghi vào mẫu:* thêm $x_r$ khi so đúng; không xóa bộ cũ."
    2. "*Trọn khóa:* $h$ cố định: cùng khóa, cùng kết quả so."
    3. "*Xác suất:* $h(\kappa)$ đều:" cùng công thức hiển thị $\Pr_h[h(\kappa)<a]=\underbrace{\textstyle\sum_{c=0}^{a-1}}_{(1)}\underbrace{\Pr_h[h(\kappa)=c]}_{(2)}=\dfrac{a}{b}$
  - chú giải (`formula-legend`) "(1) $a$ thùng giữ · (2) mỗi thùng $1/b$"
  - công thức hiển thị (dòng thay số) $a=3,\ b=10:\ 3\cdot\tfrac1{10}=\tfrac3{10}$
  - bảng một hàng `ω | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9`: An | 7 | 8 | 9 | **0** | **1** | **2** | 3 | 4 | 5 | 6
  - hình thức bảng (vòng 2, NT9): ba ô dưới 3 nền nhạt
  - "**Trực quan.** Ba ô dưới 3 trong mười."
- **Ghi chú diễn giả:** khởi tạo: $W=\varnothing$ trước bộ đầu. Duy trì: nếu đẳng thức đúng với $r-1$ thì SO-NGƯỠNG thêm $x_r$ khi và chỉ khi $h(\kappa(x_r))<a$, nên đúng với $r$. Trọn khóa: $\kappa(x_i)=\kappa(x_{i'})$ kéo theo cùng giá trị băm. Xác suất: biến cố $h(\kappa)<a$ là hợp rời của $a$ biến cố $h(\kappa)=c$, mỗi biến cố $1/b$ theo giả thiết của phần (b). Thay số: $a=3$, $b=10$, An được giữ khi $\omega\in\{3,4,5\}$, $3/10$. Ghép với Nhận xét 08.7: tỷ lệ lặp của người có mặt bằng tỷ lệ thật. Nguồn: ghi chú Mệnh đề 08.10.
- **Quyết định:** thêm; trần 50 (NT-DSFA-16 c); cổng 2026-12-23: nhãn "Trọn khóa:" thành bước đánh số in nghiêng (NT19), thêm dòng thay số và "Trực quan." (NT31), bỏ `\tA` vì trang không có biểu diễn thứ hai của $a$ (NT32).
- **Số đếm:** 49. **note-topic-id:** `lec-08-topic-11`. **Mục tiêu:** 2.

#### `lec08-s02-11` — Chi phí và cỡ mẫu kỳ vọng

- **Mạch / bước:** mạch 2, bước 8 (chi phí, Hệ quả 08.12) và bước 9 (giới hạn mở mạch 3).
- **Mục đích:** đếm chi phí mỗi bộ; chỉ ra cỡ mẫu kỳ vọng tăng theo $r$ và một lần chạy có thể xa kỳ vọng.
- **Việc của sinh viên:** lấy trung bình hàng $\lvert W_5\rvert$ và so với $ar/b$.
- **Loại NT30:** so sánh: bảng cỡ mẫu theo $\omega$ (vòng 1, thay bảng chi phí lặp lại listing); công thức.
- **Nguồn:** ghi chú bảng chi phí của Thuật toán 08.9, Hệ quả 08.12, Ví dụ 08.7, câu cuối §2.
- **Mặt trang:**
  - "**Mô hình:** mỗi bộ 1 băm, 1 so, ≤ 1 ghi; ngoài mẫu: $h$, $a$, $b$."
  - công thức hiển thị $\mathbb E_h\bigl[\lvert W_r\rvert\bigr]=\dfrac{a\,r}{b}$
  - chú giải dạng (c): "$ar/b$: $r$ kỳ vọng $a/b$ cộng lại, không cần độc lập; xấu nhất $r$"
  - công thức hiển thị (dòng thay số, năm bộ) $a=5,\ b=10,\ r=5:\ \dfrac{5\cdot5}{10}=2{,}5$
  - bảng `ω | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9`: $\lvert W_5\rvert$ | 2 | 1 | 1 | 4 | 3 | 3 | 4 | 4 | 1 | 2; An | | | | ✓ | ✓ | ✓ | ✓ | ✓ | |
  - hình thức bảng (vòng 2): cột có An nền nhạt; cột $\omega=3$, lần chạy của `s02-08`, viền đậm
  - "**Trực quan.** Có An: 3–4 bộ; không: 1–2."
- **Ghi chú diễn giả:** chi phí mỗi bộ ở mọi trường hợp: *trích khóa* một phép đọc, *so ngưỡng* một phép băm và một phép so, *ghi vào mẫu* tối đa một phép ghi. Hàng $\lvert W_5\rvert$ tính từ họ $h_\omega$ với $a=5$ (mục 9): tổng 25, trung bình 2,5; không lần chạy nào cho 2,5 vì ba bộ của An đi cùng nhau; lần chạy với $h_3$ cho 4 bộ. Tỷ lệ $1/10$ trên $3\cdot10^9$ bộ mỗi tháng cho kỳ vọng $3\cdot10^8$ bộ. Chứng minh hệ quả: cỡ mẫu là tổng $r$ biến chỉ báo, mỗi biến kỳ vọng $a/b$; cộng kỳ vọng không cần độc lập. Ví dụ 08.7: $r=1\,001\,000$, kỳ vọng $200\,200$, nhưng khóa lớn được giữ trọn với xác suất $1/5$, nên cỡ thực không bao giờ gần kỳ vọng. Trường hợp xấu nhất cỡ mẫu bằng $r$. Ngoài mẫu, trạng thái gồm tham số của $h$, $a$, $b$: cỡ hằng. Giới hạn: kho $10^8$ bộ đầy sau khoảng 10 ngày; mạch 3 giữ mẫu dưới ngân sách cố định. Nguồn: ghi chú Thuật toán 08.9 (chi phí), Hệ quả 08.12, Ví dụ 08.7.
- **Quyết định:** thêm; cổng 2026-12-23: thêm chú giải, dòng thay số trên năm bộ và "Trực quan." như mục 4 (NT31); bỏ `\tA` (NT32).
- **Số đếm:** 39. **note-topic-id:** `lec-08-topic-11`. **Mục tiêu:** 2, 3.

#### `lec08-s02-12` — Bài tập: khóa người dùng và thời điểm

- **Mạch / bước:** mạch 2, bước 10 (bài tập cuối mạch, Bài tập 08.2 của ghi chú).
- **Mục đích:** áp Mệnh đề 08.6 và 08.10 vào một khóa chọn sai.
- **Việc của sinh viên:** giải trước khi xem lời giải.
- **Loại NT30:** không thuộc năm loại (bài tập).
- **Nguồn:** ghi chú Bài tập 08.2 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.2):** khóa (người dùng, thời điểm), $a/b=1/10$, khóa băm độc lập. Tỷ số khi $\mu_1=\mu_2=10$?" (một hộp, hai đoạn `<p>`)
  - "**Lời giải:** mỗi bộ một khóa: lấy mẫu từng bộ, $\eta=0{,}1$:"
  - công thức hiển thị $\dfrac{\eta\mu_2}{\mu_1+(2-\eta)\mu_2}=\dfrac{0{,}1\cdot10}{10+1{,}9\cdot10}=\dfrac1{29}$
- **Ghi chú diễn giả:** hai khóa khác nhau nhận giá trị băm độc lập, nên mỗi bộ được giữ độc lập với xác suất $1/10$. Mệnh đề 08.10(a) chỉ ràng buộc các bộ cùng khóa; thời điểm tách một người thành nhiều khóa, nên giả thiết của Mệnh đề 08.6 thỏa với $\eta=1/10$. Kết quả $1/29$ thay cho $1/2$. Nhầm lẫn dễ gặp: coi hai bộ của An là cùng khóa vì cùng người dùng. Bài tập 08.3 (ngưỡng $<20$ và $\le20$ trên 100 thùng: 20% và 21%) để tự làm. Nguồn: ghi chú Bài tập 08.2, 08.3.
- **Quyết định:** thêm.
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-11`. **Mục tiêu:** 2.

### Mạch 3 — Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa (`#/3`, 15 trang, 28 phút)

Hai cải tiến của mẫu theo khóa, mỗi cải tiến một vòng: ngưỡng giảm dần (giới hạn `s03-01` → ý tưởng `s03-02` → listing `s03-03` → chạy tay `s03-04` → tính đúng `s03-05` → chi phí `s03-06` → giới hạn `s03-07`); hồ chứa (bài toán con theo từng bộ `s03-08` → định nghĩa và ý tưởng `s03-09` → listing `s03-10` → chạy tay `s03-11` → ý tưởng chứng minh `s03-12` → chi phí `s03-13` → bài tập `s03-14`). Ví dụ tính tay chính: năm bộ với $G=3$ (Ví dụ 08.8); vết hồ chứa trên `a, x, c, y, z` là vết chạy tay bắt buộc của listing thứ hai (NT-DSFA-14 bước 6), không phải ví dụ thứ hai của cùng ý. Câu hỏi của mạch: một bước của `s03-04`.

#### `lec08-s03-00` — Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa

- **Vị trí:** điểm vào mạch 3, `section.strand-title`, `id="mach-3"`.
- **Mặt trang:**
  - số "3."; tên mạch
  - lead: "Ngưỡng hạ dần giữ mẫu trọn khóa dưới ngân sách; hồ chứa giữ $s$ bộ, mỗi bộ cùng xác suất." (21 âm tiết; vòng 3: cố định đơn vị là bộ)
  - keys: "ngưỡng giảm dần · chi phí khấu hao · hồ chứa · xác suất có mặt"
- **Ghi chú diễn giả:** mẫu theo khóa trọn khóa với xác suất $a/b$, nhưng cỡ kỳ vọng $ar/b$ tăng theo $r$. Mạch này hạ ngưỡng khi mẫu vượt ngân sách $G$, và với câu hỏi theo từng bộ thì giữ đúng $s$ phần tử bằng hồ chứa. Cuối mạch, bài toán lấy mẫu có hai cấu trúc, mỗi cấu trúc giữ một trong hai yêu cầu. Nguồn: ghi chú §3.
- **Số đếm:** không tính. **note-topic-id:** `lec-08-topic-12`. **Mục tiêu:** 3, 4.

#### `lec08-s03-01` — Tỷ lệ cố định làm mẫu vượt kho

- **Mạch / bước:** mạch 3; giới hạn của thuật toán chính, có số (mở cải tiến 1).
- **Mục đích:** cho thấy mọi tỷ lệ cố định đều cho mẫu vượt kho, vì $r$ không bị chặn; không chọn được $a$ trước khi biết số bộ của tháng.
- **Việc của sinh viên:** đọc trên hình ngày mẫu vượt kho.
- **Loại NT30:** quan hệ không gian (đồ thị): hình H6.
- **Nguồn:** ghi chú câu cuối §2, đoạn mở §3.
- **Mặt trang:**
  - "Tỷ lệ $1/10$: kỳ vọng $3\cdot10^8$ bộ mỗi tháng; kho $G=10^8$ bộ."
  - "Tỷ lệ nào cố định thì mẫu rồi cũng vượt kho." (khẳng định của hình, ngay dưới hình)
- **Hình:** `mau-tang-theo-r-slide.svg` (H6, mục 5; vòng 2, 3: đường thứ hai nhãn "tỷ lệ 1/30", hai giao điểm với kho "1/3 tháng", "1 tháng").
- **Ghi chú diễn giả:** theo Hệ quả 08.12, mẫu tăng tuyến tính theo $r$; kho đầy sau khoảng 10 ngày ở tỷ lệ $1/10$, và mỗi tháng cộng thêm $3\cdot10^8$ bộ. Đầu ra cần có: mẫu trọn khóa không vượt $G$ bộ ở mọi thời điểm. Nguồn: ghi chú §2 (câu cuối), §3 (đoạn mở).
- **Quyết định:** thêm.
- **Số đếm:** 23 (trần 30). **note-topic-id:** `lec-08-topic-12`. **Mục tiêu:** 3.

#### `lec08-s03-02` — Hạ ngưỡng khi mẫu vượt ngân sách

- **Mạch / bước:** mạch 3, bước 5 (ý tưởng của cải tiến 1), so với mẫu theo khóa.
- **Mục đích:** nêu quy tắc: ngưỡng thay đổi, chỉ giảm; giảm bằng cách bỏ cả một giá trị băm.
- **Việc của sinh viên:** giải thích vì sao bỏ giá trị băm lớn nhất giữ được trọn khóa.
- **Loại NT30:** quá trình (quy tắc hạ ngưỡng): hình H21.
- **Nguồn:** ghi chú đoạn mở §3.1.
- **Mặt trang:**
  - "Giữ ngưỡng $\tA\tau$, ban đầu $b-1$ (nhận mọi bộ); nhận bộ khi $h(\kappa)\le\tA\tau$."
  - "Bỏ trọn giá trị băm lớn nhất: $W$ vẫn là mẫu theo khóa, $\tA a=\tA\tau+1$." (khẳng định của hình, ngay dưới hình)
- **Hình:** `ha-nguong-slide.svg` (H21, mục 5; vòng 1: nhãn "nhảy qua ô trống" giữa vạch $\tau$ cũ và $c$); quy tắc "vượt $G$ bộ: bỏ giá trị $c$, đặt $\tau\leftarrow c-1$" do hình chở, không viết lại bằng chữ (NT30).
- **Ghi chú diễn giả:** nhắc lại từ Ví dụ 08.6: hạ ngưỡng chỉ bỏ khóa, không thêm khóa. "Bỏ giá trị băm $c$" là bỏ mọi bộ trong mẫu có giá trị băm $c$. Giống mẫu theo khóa ở phép so, với $a=\tau+1$; khác ở chỗ ngưỡng không cố định mà giảm khi mẫu vượt ngân sách. Bỏ một giá trị băm là bỏ trọn mọi khóa mang giá trị đó, nên mẫu vẫn trọn khóa. $\tau$ có thể giảm nhiều đơn vị một lần, qua các giá trị băm không có bộ nào. Tên tiếng Anh: decreasing threshold; budget. Nguồn: ghi chú §3.1.
- **Quyết định:** thêm; cổng 2026-12-23: thêm hình H21, xóa dòng quy tắc mà hình chở (NT30); $\tau$ tô `term-a` vì hình có vạch $\tau$ cùng màu (NT32).
- **Số đếm:** 27 (trần 30, có hình). **note-topic-id:** `lec-08-topic-13`. **Mục tiêu:** 3.

#### `lec08-s03-03` — Thuật toán: lấy mẫu với ngưỡng giảm dần

- **Mạch / bước:** mạch 3, bước 6 (listing, Thuật toán 08.13).
- **Mục đích:** viết thuật toán; dùng lại TRÍCH-KHÓA, SO-NGƯỠNG, thêm HẠ-NGƯỠNG.
- **Việc của sinh viên:** chỉ vòng lặp có thể bỏ nhiều bộ trong một lần.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 08.13.
- **Mặt trang:**
  - "**Đầu vào:** dòng bộ, $h$, ngân sách $G$. **Đầu ra:** mẫu trọn khóa, $\lvert W\rvert\le G$."

```
LẤY-MẪU-NGƯỠNG-GIẢM(x₁, x₂, …; h, G)
  W ← ∅;  τ ← b − 1                       ▷ khởi tạo
  khi bộ xᵣ đến:
    nếu SO-NGƯỠNG(TRÍCH-KHÓA(xᵣ), h, τ+1): ▷ so ngưỡng
      W ← W ∪ {xᵣ}                         ▷ ghi vào mẫu
    (W, τ) ← HẠ-NGƯỠNG(W, τ, G)            ▷ hạ ngưỡng

HẠ-NGƯỠNG(W, τ, G)
  trong khi |W| > G:
    c ← giá trị băm lớn nhất trong W
    bỏ khỏi W mọi bộ có giá trị băm c
    τ ← c − 1
  trả (W, τ)
```

- **Ghi chú diễn giả:** mật độ trang listing: một cột 12 dòng, thủ tục dài nhất 6 dòng; dòng dài nhất 56 ký tự, người viết deck kiểm không tràn ở 1280 px. $W$ có chỉ mục có thứ tự theo giá trị băm (cây tìm kiếm cân bằng), mỗi giá trị trỏ tới danh sách bộ. Mỗi vòng của HẠ-NGƯỠNG bỏ ít nhất một bộ nên vòng lặp dừng. Trường hợp biên: khóa có hơn $G$ bộ buộc $\tau$ xuống dưới giá trị băm của nó; mẫu có thể rỗng. Mã: `ha_nguong`, `lay_mau_nguong_giam` (bản trong gói quét $W$ thay cho chỉ mục). Nguồn: ghi chú Thuật toán 08.13.
- **Quyết định:** thêm.
- **Số đếm:** 14. **note-topic-id:** `lec-08-topic-13`. **Mục tiêu:** 3.

#### `lec08-s03-04` — Ví dụ: ngưỡng giảm dần trên năm bộ ▶

- **Mạch / bước:** mạch 3, chạy tay ngay sau listing (ví dụ tính tay chính của mạch, NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *ghi vào mẫu*, *hạ ngưỡng* với $G=3$; thấy vạch ngưỡng chỉ dời sang trái.
- **Việc của sinh viên:** trả lời câu hỏi trước bước cuối.
- **Loại NT30:** trạng thái cấu trúc, quá trình: chồng lớp H7.
- **Nguồn:** ghi chú Ví dụ 08.8; hình `note-nguong-giam-dan.svg` (vẽ lại thành chồng lớp nhãn ngắn).
- **Mặt trang:**
  - "Vạch $\tau$ chỉ dời sang trái." (khẳng định của hình, ngay dưới hình, đứng sẵn)
  - "**Câu hỏi:** sau Chi ($r=5$), $\tau$ bằng $6$, $4$ hay $3$?" (đứng sẵn)
  - "**Lời giải:** $c=4$ nên $\tau=3$: mẫu theo khóa $a=4$."
- **Hình:** `nguong-giam-dan-run-0.svg` … `-run-3.svg` (chồng lớp H7, `figure.handrun-stack`, bốn tệp); lớp 0: trục thùng, tên khóa trên thùng 0, 4, 7, nhãn "G = 3", vạch "τ = 9" nét mảnh; vòng 1: mỗi lớp một ô đếm cạnh "G = 3" ("|W| = 3"; "|W| = 4 > 3"), nhãn vạch gộp với bước ("τ = 6: bỏ Bình", "τ = 3: bỏ Chi"), bỏ nhãn "ghi vào mẫu"; vòng 2: "G = 3" đứng đầu một cột đếm bên phải trục, mỗi lớp thêm một dòng bên dưới dòng trước (lớp 1 "3", lớp 2 "4 → 3", lớp 3 "4 → 3"), không dòng nào đè dòng nào; bỏ nhãn r1 … r5, thứ tự đến đọc theo thứ tự xếp chồng. Hai dòng vết cũ ($r\le3$; $r=4$) do lớp 1, 2 chở với nhãn bước, không viết bằng chữ (NT30).
- **Fragment** (bốn lượt): lượt 1 lớp 1 (*ghi vào mẫu* ba bộ đầu); lượt 2 lớp 2 (An $r=4$, *hạ ngưỡng* bỏ Bình, vạch về $\tau=6$); lượt 3 lớp 3 (Chi $r=5$, *hạ ngưỡng* bỏ Chi, vạch về $\tau=3$); lượt 4 dòng "Lời giải:".
- **Ghi chú diễn giả:** phương án sai: $6$ (chạy *so ngưỡng* rồi quên HẠ-NGƯỠNG: mẫu có 4 bộ); $4$ (đặt $\tau\leftarrow c$, giữ lại giá trị vừa bỏ). Ở $r=4$ ngưỡng nhảy từ 9 xuống 6, qua 9 và 8 không có bộ. Sau năm bộ, $W$ là mẫu theo khóa với $a=\tau+1=4$: giữ trọn An, bỏ trọn Bình và Chi. Nguồn: ghi chú Ví dụ 08.8.
- **Quyết định:** thêm; câu hỏi của mạch là một bước của vết chạy (NT33); cổng 2026-12-23: khẳng định của hình lên mặt trang, hai dòng vết chuyển vào nhãn lớp; chốt bốn lớp, bốn tệp.
- **Số đếm:** 26 (trần 30; khi mọi fragment đã hiện). **note-topic-id:** `lec-08-topic-13`. **Mục tiêu:** 3.

#### `lec08-s03-05` — Tính đúng: ngưỡng giảm dần

- **Mạch / bước:** mạch 3, bước 8 (Mệnh đề 08.14).
- **Mục đích:** chứng minh bất biến qua hai bước *ghi vào mẫu* và *hạ ngưỡng*.
- **Việc của sinh viên:** chỉ vì sao không bộ đã đọc nào có giá trị băm trong $(c,\tau]$.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Mệnh đề 08.14 và chứng minh.
- **Mặt trang:**
  - "**Bất biến:** $W=\varnothing$ lúc đầu; sau mỗi bộ,"
  - công thức hiển thị $W=\{x_i:\ i\le r,\ h(\kappa(x_i))\le\tau\},\qquad \lvert W\rvert\le G$
  - danh sách đánh số, tên bước in nghiêng (NT6, GC29):
    1. "*Ghi vào mẫu:* thêm $x_r$ khi và chỉ khi $h(\kappa(x_r))\le\tau$."
    2. "*Hạ ngưỡng:* $c$ lớn nhất trong $W$; $W$ chứa mọi bộ đã đọc có băm $\le\tau$: $(c,\tau]$ trống."
    3. "Bỏ $c$, đặt $\tau\leftarrow c-1$: bất biến còn đúng."
    4. "*Trọn khóa:* $h(\kappa)\le\tau$ chỉ theo khóa."
- **Ghi chú diễn giả:** khởi tạo: $W$ rỗng. Ghi vào mẫu: nếu đẳng thức đúng trước $x_r$ thì đúng sau phép so. Hạ ngưỡng: $c$ là giá trị lớn nhất trong $W$ nên $c\le\tau$; theo đẳng thức, không bộ đã đọc nào có giá trị trong $(c,\tau]$; bỏ các bộ có giá trị $c$ để lại đúng các bộ có giá trị $\le c-1$. Vòng lặp chỉ dừng khi $\lvert W\rvert\le G$. Quy nạp theo số bộ; trọn khóa theo Nhận xét 08.7. Thay số: $r=4$, $c=7$, không bộ nào có giá trị 8 hay 9. Nguồn: ghi chú Mệnh đề 08.14.
- **Quyết định:** thêm; trần 50 (NT-DSFA-16 c; ngoại lệ `SYLL40` ở mục 11); cổng 2026-12-23: nhãn "Trọn khóa:" thành bước đánh số in nghiêng (NT19).
- **Số đếm:** 50. **note-topic-id:** `lec-08-topic-13`. **Mục tiêu:** 3.

#### `lec08-s03-06` — Chi phí khấu hao của ngưỡng giảm dần

- **Mạch / bước:** mạch 3, bước 8 (chi phí).
- **Mục đích:** đếm chi phí theo bước; giải thích chi phí khấu hao $O(\log G)$ dù một lần hạ ngưỡng có thể bỏ nhiều bộ.
- **Việc của sinh viên:** đếm số lần một bộ có thể bị chèn và bị bỏ.
- **Loại NT30:** so sánh: bảng chi phí.
- **Nguồn:** ghi chú bảng chi phí của Thuật toán 08.13, đoạn sau Mệnh đề 08.14.
- **Mặt trang:**
  - "**Mô hình:** chỉ mục có thứ tự, $G+1$ bộ."
  - bảng `Bước | Số lần | Năm bộ | Chi phí`: *so ngưỡng* | $r$ | 5 | $O(1)$; *ghi vào mẫu* | $\le r$ | 5 | $O(\log G)$; vòng HẠ-NGƯỠNG | $\le$ lần bỏ | 2 | $O(\log G)$; bỏ một bộ | $\le r$ | 2 | $O(1)$
  - "Khấu hao (amortized cost): tổng chi phí chia $r$: $O(\log G)$ mỗi bộ."
- **Ghi chú diễn giả:** Vòng 3: một lần hạ có thể bỏ nhiều bộ, nên chi phí một bộ không bị chặn bởi $O(\log G)$; tổng trên $r$ bộ thì bị chặn, vì mỗi bộ bị bỏ tối đa một lần. mỗi bộ được chèn một lần và bị bỏ nhiều nhất một lần ($O(1)$ trên danh sách của $c$, tổng $O(r)$); mỗi vòng HẠ-NGƯỠNG loại hẳn một giá trị băm vì $\tau$ xuống dưới nó và không tăng lại. Tổng sau $r$ bộ là $O(r\log G)$. Chi phí khấu hao là tổng chi phí của cả dãy thao tác chia cho số thao tác. Bộ nhớ: tối đa $G+1$ bộ cùng chỉ mục. Nguồn: ghi chú Thuật toán 08.13 (chi phí), đoạn sau Mệnh đề 08.14.
- **Quyết định:** thêm.
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-13`. **Mục tiêu:** 3.

#### `lec08-s03-07` — Khóa nhiều bộ dễ bị bỏ: tỷ lệ lặp nghiêng về người gõ ít

- **Mạch / bước:** mạch 3, bước 9 (giới hạn của cải tiến 1).
- **Mục đích:** cho thấy ngưỡng giảm dần giữ trọn khóa nhưng mất điều kiện cùng xác suất.
- **Việc của sinh viên:** kiểm một hàng của bảng: An có $3=G$ bộ, nên khóa nào băm nhỏ hơn An thì An bị bỏ.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú đoạn sau Mệnh đề 08.14 và bảng sáu thứ tự.
- **Mặt trang:**
  - "$G=3$; $A$, $B$, $C$: băm ba khóa."
  - bảng `Thứ tự băm (6, đều) | Mẫu cuối`: $A<B<C$, $A<C<B$ | An; $B<A<C$ | Bình; $B<C<A$, $C<B<A$ | Bình, Chi; $C<A<B$ | Chi
  - "**Kết luận:** $\tau$ cuối do giá trị băm quyết định: An ($G$ bộ) còn khi $A$ nhỏ nhất, $2/6$; Bình, Chi $3/6$."
  - hình thức bảng (vòng 3): thứ tự $A<C<B$ in đậm, kèm chữ năm bộ trong ngoặc: đúng vết chạy `s03-04`
- **Ghi chú diễn giả:** mẫu cuối gồm các giá trị băm nhỏ nhất theo thứ tự tăng, mỗi giá trị cùng mọi khóa mang nó, tới khi giá trị kế tiếp làm vượt $G$ bộ. An có mặt ở 2 trong 6 thứ tự (An đứng đầu); Bình có mặt ở 3 thứ tự (Bình đứng trước An). Một khóa có hơn $G$ bộ luôn bị bỏ (Bài tập 08.5 với $G=2$: $\tau$ về $-1$, mẫu rỗng). Trọn khóa vẫn giữ; cùng xác suất thì mất. Nguồn: ghi chú §3.1, bảng sáu thứ tự.
- **Quyết định:** thêm; bảng sáu thứ tự của ghi chú gộp thành ba hàng theo khóa (cùng kết luận, ít chữ hơn).
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-13`. **Mục tiêu:** 3.

#### `lec08-s03-08` — Mẫu đúng $s$ phần tử: phần tử đã giữ phải có lúc bị thay

- **Mạch / bước:** mạch 3; bài toán con cho câu hỏi theo từng bộ (mở cải tiến 2), có số.
- **Mục đích:** cho thấy xác suất cần đạt $s/r$ giảm theo $r$, nên phần tử đã giữ phải có lúc bị thay.
- **Việc của sinh viên:** đọc trên hình xác suất cần đạt ở $r=5$ và $r=7$.
- **Loại NT30:** quan hệ không gian, so sánh: hình H8.
- **Nguồn:** ghi chú Ví dụ 08.9; hình `bai-toan-mau-co-dinh.svg` (vẽ lại nhãn ngắn).
- **Mặt trang:**
  - tiêu đề là khẳng định của hình H8 (NT16, NT25; 14 âm tiết)
  - "Trung vị độ dài truy vấn: đơn vị là bộ, không là khóa."
  - "**Định nghĩa 08.15.** Mẫu hồ chứa (reservoir sample) cỡ $\tD s$: $s$ phần tử, cùng xác suất $s/r$."
- **Hình:** `bai-toan-mau-co-dinh-slide.svg` (H8, vẽ lại ở vòng 1: dải bậc thang xác suất phần tử `a` phải còn trong hồ; nhãn "giữ độc lập 2/5", "tràn: 0,32"; vòng 2: thêm "độ dài truy vấn" dưới dải bảy ô và "phải tụt: 1/3" ở bậc $r=2\to3$, mục 5).
- **Ghi chú diễn giả:** câu hỏi theo từng bộ, như trung vị độ dài truy vấn, chọn theo vị trí. Dòng `a, x, c, y, z, k, c` (MMDS, slide "Mining Data Streams" phần 1, tr. 18); hai `c` là hai phần tử khác nhau. Số phần tử được giữ $Y\sim\mathrm{Bin}(5,2/5)$: $\Pr[Y>2]=0{,}2304+0{,}0768+0{,}01024=0{,}31744$; ở $r=7$ khoảng $0{,}58$, và mỗi phần tử vẫn có xác suất $2/5\ne2/7$. Nguồn: ghi chú Ví dụ 08.9.
- **Quyết định:** thêm.
- **Số đếm:** 30 (trần 30). **note-topic-id:** `lec-08-topic-14`. **Mục tiêu:** 4.

#### `lec08-s03-09` — Mẫu hồ chứa: một số rút gộp hai quyết định

- **Mạch / bước:** mạch 3, bước 5 (Định nghĩa 08.15 và ý tưởng của cải tiến 2).
- **Mục đích:** nêu quy tắc: rút $j$ đều, $j\le s$ thì thay ô $j$; so với mẫu theo khóa (định nghĩa đã ở `s03-08`, vòng 1).
- **Việc của sinh viên:** đọc trên hình xác suất nhận $x_5$ và xác suất ô 1 bị thay.
- **Loại NT30:** quá trình: hình H9.
- **Nguồn:** ghi chú Định nghĩa 08.15, đoạn sau; hình `reservoir-step.svg` (vẽ lại nhãn ngắn).
- **Mặt trang:**
  - "Rút $j$ đều; $j\le s$ thì $x_r$ thay ô $j$."
  - "Khác ngưỡng giảm dần: $j$ rút mới, không băm từ khóa; chỉ một ô bị thay."
- **Hình:** `buoc-ho-chua-slide.svg` (H9; mục 5, sửa ở dòng H9: trang `s03-09`).
- **Ghi chú diễn giả:** mảng $W[1..s]$; sau $r\le s$ phần tử chứa đủ $r$ phần tử; sau $r\ge s$ chứa đúng $s$ phần tử, mỗi phần tử có mặt với xác suất $s/r$; xác suất theo bộ sinh số, dòng cố định. Giống mẫu theo khóa ở quy tắc ngưỡng ($j\le s$ thay cho $h(\kappa)<a$); khác ở hai chỗ: số được rút mới cho mỗi vị trí, và phần tử đã giữ có thể bị thay. Một số $j$ đều trên $\{1..r\}$ gộp hai quyết định: nhận $x_r$ với xác suất $s/r$; khi được nhận, ô bị thay đều trên $\{1..s\}$. Trên hình: $s=2$, $r=5$. Tên tiếng Anh: reservoir sampling; slot. Nguồn: ghi chú Định nghĩa 08.15 và đoạn sau.
- **Quyết định:** thêm.
- **Số đếm:** 25 (trần 30). **note-topic-id:** `lec-08-topic-14`. **Mục tiêu:** 4.

#### `lec08-s03-10` — Thuật toán: lấy mẫu hồ chứa

- **Mạch / bước:** mạch 3, bước 6 (listing, Thuật toán 08.16).
- **Mục đích:** viết thuật toán với NẠP-HỒ và RÚT-VỊ-TRÍ; *thay ô* là phép quyết định.
- **Việc của sinh viên:** chỉ nguồn ngẫu nhiên duy nhất.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 08.16.
- **Mặt trang:**
  - "**Đầu vào:** dòng, sức chứa $s$. **Đầu ra:** $W$ có $\min(r,s)$ phần tử đã đọc."
  - "**Giả thiết:** mỗi lần rút đều, độc lập với lần trước."

```
HỒ-CHỨA(x₁, x₂, …; s)
  r ← 0;  W rỗng                    ▷ khởi tạo
  khi phần tử đến:
    r ← r + 1
    nếu r ≤ s: NẠP-HỒ(W, xᵣ)        ▷ nạp hồ
    ngược lại:
      j ← RÚT-VỊ-TRÍ(r)             ▷ rút vị trí
      nếu j ≤ s: W[j] ← xᵣ          ▷ thay ô
      nếu j > s: bỏ xᵣ

NẠP-HỒ(W, xᵣ): W[r] ← xᵣ
RÚT-VỊ-TRÍ(r): trả số nguyên đều trên {1, …, r}
```

- **Ghi chú diễn giả:** mật độ trang listing: một cột 11 dòng, thủ tục dài nhất 9 dòng. Giả thiết: mỗi lần gọi RÚT-VỊ-TRÍ trả $j$ đều, độc lập với các lần trước nên độc lập với nội dung $W$. Trường hợp biên $s=1$: phần tử thứ $r$ thay ô duy nhất với xác suất $1/r$. Mã: `nap_ho`, `rut_vi_tri`, `ho_chua`; danh sách Python đánh số ô từ 0, ô $j$ là `W[j - 1]`. Dropwizard `UniformReservoir` cài đúng thuật toán này (thuật toán R của Vitter). Nguồn: ghi chú Thuật toán 08.16; Vitter (1985).
- **Quyết định:** thêm; listing tách *rút vị trí* và *thay ô* thành hai dòng để khớp nhãn bước của ghi chú.
- **Số đếm:** 26. **note-topic-id:** `lec-08-topic-15`. **Mục tiêu:** 4.

#### `lec08-s03-11` — Ví dụ: hồ hai ô trên năm phần tử ▶

- **Mạch / bước:** mạch 3, chạy tay ngay sau listing thứ hai.
- **Mục đích:** chạy *nạp hồ*, *rút vị trí*, *thay ô* với các số rút cho trước.
- **Việc của sinh viên:** đoán $W$ trước mỗi lượt bấm.
- **Loại NT30:** quá trình: bảng vết hiện dần.
- **Nguồn:** ghi chú Ví dụ 08.10.
- **Mặt trang:**
  - "$s=2$; RÚT-VỊ-TRÍ trả $j=2,4,1$."
  - bảng `r | xᵣ | $s/r$ (nhận) | j | Bước | W`: 1 | a | — | — | *nạp hồ* | [a]; 2 | x | — | — | *nạp hồ* | [a, x]; 3 | c | $2/3$ | 2 | *thay ô* | [a, c]; 4 | y | $2/4$ | 4 | bỏ | [a, c]; 5 | z | $2/5$ | 1 | *thay ô* | [z, c]
  - "Hồ luôn có $\min(r,2)$ phần tử."
- **Fragment** (5 lượt, mỗi lượt một hàng; lượt 6 hiện dòng cuối): ô $W$ đổi viền đậm ở hàng 3 và 5.
- **Ghi chú diễn giả:** theo quy tắc, `c` được nhận với xác suất $2/3$, `y` với $2/4$, `z` với $2/5$; lần rút này nhận `c` và `z`, bỏ `y`. Lớp `BoSinhCoDinh` trong gói trả lần lượt 2, 4, 1 để chạy lại vết này. Nguồn: ghi chú Ví dụ 08.10.
- **Quyết định:** thêm.
- **Số đếm:** 39 (khi mọi fragment đã hiện). **note-topic-id:** `lec-08-topic-15`. **Mục tiêu:** 4.

#### `lec08-s03-12` — Ý tưởng chứng minh: xác suất có mặt $s/r$

- **Mạch / bước:** mạch 3, bước 8 (Định lý 08.17, kết quả chính).
- **Mục đích:** chứng minh bằng quy nạp; phần tử cũ ở lại khi có mặt và không bị thay.
- **Việc của sinh viên:** giải thích vì sao xác suất bị thay là $1/(r+1)$ chứ không phải $s/(r+1)$.
- **Loại NT30:** công thức trung tâm (NT31), không hình.
- **Nguồn:** ghi chú Định lý 08.17 và chứng minh; đoạn dưới hình `reservoir-step.svg`.
- **Mặt trang:**
  - "**Định lý 08.17.** Với $r\ge s$, mỗi $x_i$ đã đến nằm trong hồ với xác suất $\tD s/r$."
  - "Cơ sở $r=s$: xác suất $1$. *Phần tử mới:* $j\le s$, xác suất $s/(r+1)$."
  - công thức hiển thị $\Pr[x_i\in W_{r+1}]=\underbrace{\dfrac{\tD s}{r}}_{(1)}\cdot\underbrace{\Bigl(1-\dfrac1{r+1}\Bigr)}_{(2)}=\dfrac{\tD s}{r+1}$
  - chú giải (`formula-legend`) "(1) có mặt sau $r$ · (2) $j\ne$ ô của $x_i$"
  - công thức hiển thị (dòng thay số, cùng màu) $\tD{s}=\tD{2},\ r=4:\ \dfrac{\tD 2}{4}\cdot\dfrac45=\dfrac{\tD 2}{5}$
  - "**Trực quan.** $j$ không nhìn hồ: mỗi ô bị trúng $1/(r+1)$."
- **Ghi chú diễn giả:** phần tử mới $x_{r+1}$ vào hồ khi $j\le s$: xác suất $s/(r+1)$. Phần tử cũ ở một ô cố định, bị thay khi $j$ bằng đúng số hiệu ô đó: $1/(r+1)$, độc lập với lần rút trước; $s/(r+1)$ là xác suất có một ô nào đó bị thay. Cỡ: mỗi bước giữ nguyên hay ghi đè đúng một ô. Mệnh đề 08.18: mọi tập $s$ vị trí có xác suất $1/\binom rs$, mạnh hơn định lý. Thay số khớp hình ở `s03-09`: $x_5$ đến, phần tử cũ ở lại với $\frac24\cdot\frac45$. Nguồn: ghi chú Định lý 08.17, Mệnh đề 08.18.
- **Quyết định:** thêm; trần 50 (ngoại lệ `SYLL40` ở mục 11); $s$ tô `term-d` ở công thức và dòng thay số (NT32).
- **Số đếm:** 50. **note-topic-id:** `lec-08-topic-16`. **Mục tiêu:** 4.

#### `lec08-s03-13` — Chi phí: số lần ghi của hồ chứa

- **Mạch / bước:** mạch 3, bước 8 (chi phí, Mệnh đề 08.19).
- **Mục đích:** đếm số lần ghi kỳ vọng và hai cận logarit.
- **Việc của sinh viên:** tính phần trăm số phần tử được ghi.
- **Loại NT30:** công thức trung tâm.
- **Nguồn:** ghi chú bảng chi phí Thuật toán 08.16, Mệnh đề 08.19, Ví dụ 08.11.
- **Mặt trang:**
  - "**Mô hình:** đếm lần ghi; $O(1)$ mỗi phần tử, $s$ ô nhớ."
  - công thức hiển thị (`aligned`, hai dòng) $\begin{aligned}\tD s\bigl(1+\ln\tfrac{r+1}{s+1}\bigr)&\le\underbrace{\tD s}_{(1)}+\underbrace{\sum_{i=s+1}^{r}\dfrac{\tD s}{i}}_{(2)}\\&\le\tD s\bigl(1+\ln\tfrac r{\tD s}\bigr)\end{aligned}$
  - chú giải (`formula-legend`) "(1) nạp hồ · (2) thay ô"
  - công thức hiển thị (dòng thay số, cùng màu) $\tD{s}=\tD{100},\ r=10^6:\ \tD{100}+920{,}5\approx1\,020{,}5\in[1\,020{,}0;\ 1\,021{,}0]\approx0{,}1\%\cdot r$
  - công thức hiển thị (dòng thay số theo vết chạy hai ô) $\tD{s}=\tD{2},\ r=5:\ \tD 2+\tfrac23+\tfrac24+\tfrac25\approx3{,}57\in[3{,}39;\ 3{,}83]$
  - "**Trực quan.** Phần tử thứ $i$ được ghi với xác suất $s/i$."
- **Ghi chú diễn giả:** bộ nhớ: $s$ ô và bộ đếm $r$. *Nạp hồ* ghi $s$ lần; phần tử thứ $i>s$ được ghi khi $j\le s$, xác suất $s/i$; cộng kỳ vọng. Hai cận: so tổng $\sum1/i$ với tích phân của $1/z$. Hồ ghi khoảng $0{,}1\%$ số phần tử; trường hợp xấu nhất (mọi lần rút $j\le s$) ghi $r$ lần. *Rút vị trí* chạy $r-s$ lần, mỗi lần 1 phép. Nguồn: ghi chú Mệnh đề 08.19, Ví dụ 08.11.
- **Quyết định:** thêm; hai công thức hiển thị (cận viết bằng `aligned` với $\le$, không chữ tiếng Việt trong KaTeX, NT26; thay số); $s$ tô `term-d` ở cả hai (NT32).
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-16`. **Mục tiêu:** 4.

#### `lec08-s03-14` — Bài tập: bộ của An trong hồ chứa

- **Mạch / bước:** mạch 3, bước 10 (Bài tập 08.4 của ghi chú, câu (b)).
- **Mục đích:** dùng Mệnh đề 08.18 để thấy hồ chứa không giữ trọn khóa.
- **Việc của sinh viên:** đếm số tập 100 vị trí chứa cả 10 vị trí của An.
- **Loại NT30:** không thuộc năm loại (bài tập).
- **Nguồn:** ghi chú Bài tập 08.4, Nhận xét 08.20.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.4):** $r=1\,000$, An 10 bộ, $s=100$; $U$: bộ của An trong hồ." "(a) $\mathbb E[U]$; (b) $\Pr[U=0]$, $\Pr[U=10]$." (một hộp, hai đoạn `<p>`)
  - "**Lời giải:** mọi tập 100 vị trí như nhau:"
  - công thức hiển thị (`aligned`, ba dòng) $\begin{aligned}\mathbb E[U]&=10\cdot\tfrac{100}{1000}=1\\\Pr[U=0]&=\binom{1000-10}{100}\Big/\binom{1000}{100}\approx0{,}347\\\Pr[U=10]&=\binom{1000-10}{100-10}\Big/\binom{1000}{100}\approx6{,}6\cdot10^{-11}\end{aligned}$
  - "Cùng xác suất; An không trọn khóa."
- **Ghi chú diễn giả:** Mệnh đề 08.18: mọi tập 100 vị trí đồng khả năng. Câu (a): mỗi bộ của An có mặt với xác suất $s/r=0{,}1$, nên $\mathbb E[U]=1$. Câu (b): $\Pr[U=0]\approx0{,}347$ nằm giữa $0{,}8991^{10}\approx0{,}345$ và $0{,}9^{10}\approx0{,}349$. Kết luận nối mạch: dưới ngân sách cố định, ngưỡng giảm dần giữ trọn khóa nhưng không cùng xác suất ($1/3$ và $1/2$); hồ chứa giữ cùng xác suất $s/r$ nhưng không trọn khóa. Bài tập 08.5 (ngưỡng giảm dần với $G=2$) để tự làm. Nguồn: ghi chú Bài tập 08.4, 08.5, Nhận xét 08.20.
- **Quyết định:** thêm; cổng 2026-12-23: số hiệu bài và đủ hai câu (a), (b) của đề (NT24), lời giải câu (a) ở ghi chú diễn giả; $U$ định nghĩa trong đề (NT9).
- **Số đếm:** 37. **note-topic-id:** `lec-08-topic-16`. **Mục tiêu:** 4.

### Mạch 4 — Lọc thành viên: bộ lọc Bloom (`#/4`, 13 trang, 24 phút)

Bước NT-DSFA-14: tính chất (phải sai, chọn phía sai, `s04-01`; tên hai loại lỗi `s04-02`, vòng 1) → ý tưởng và định nghĩa (`s04-03`) → listing (`s04-04`) → hai trang chạy tay (`s04-05` xây, `s04-06` kiểm tra; cùng một ví dụ mảng 11 bit) → cài đặt và chi phí (`s04-07`) → tính đúng (`s04-08`) → xác suất dương giả (`s04-09`–`s04-11`) → bài tập (`s04-12`). Bài toán, ví dụ $S=\{25,159,585\}$ và ứng dụng đã ở mạch 1 (`s01-13`–`s01-15`). Ví dụ tính tay chính: mảng 11 bit (Ví dụ 08.12, 08.13, 08.16). Câu hỏi của mạch: một bước của `s04-06`.

#### `lec08-s04-00` — Lọc thành viên: bộ lọc Bloom

- **Vị trí:** điểm vào mạch 4, `section.strand-title`, `id="mach-4"`.
- **Mặt trang:**
  - số "4."; tên mạch
  - lead: "Quay lại lọc thư, 8 bit mỗi địa chỉ: loại nhầm thì mất thư, cho qua nhầm chỉ tốn một lần tra đĩa." (23 âm tiết; vòng 2: cầu nối 3 → 4; vòng 3: nêu hai cái giá thay cho đáp án)
  - keys: "sai một phía · nhiều hàm băm · không loại nhầm · mô hình phi tiêu"
- **Ghi chú diễn giả:** mạch 1 đặt bài toán lọc thành viên với ví dụ $S=\{25,159,585\}$; mạch 2 đã dùng hàm băm thay cho bảng lưu khóa. Mạch này chứng minh 8 bit mỗi địa chỉ buộc phải sai, chọn sai về phía cho qua, xây và kiểm tra bộ lọc, rồi tính xác suất dương giả. Ở 8 bit mỗi địa chỉ, $p_{FP}$ đổi theo $k$, và câu hỏi chọn $k$ mở mạch 5. Nguồn: ghi chú §4.
- **Số đếm:** không tính. **note-topic-id:** `lec-08-topic-17`. **Mục tiêu:** 5.

#### `lec08-s04-01` — Tám bit mỗi địa chỉ buộc phải chọn phía sai

- **Mạch / bước:** mạch 4, bước 4 (tính chất của bài toán: không lời giải đúng hoàn toàn).
- **Mục đích:** chứng minh bằng đếm rằng mọi trạng thái $n$ bit đều sai với một tập $S$ nào đó; chọn để "loại" luôn đúng.
- **Việc của sinh viên:** nêu vì sao thư hợp lệ bị loại đắt hơn một lần tra đĩa thừa.
- **Loại NT30:** quá trình (đường đi của thư): hình H10.
- **Nguồn:** ghi chú §4.1 và hình `note-bloom-hai-tang.svg` (vẽ lại nhãn ngắn).
- **Mặt trang:**
  - công thức hiển thị $N=2^{160},\ m=10^9,\ n=8\cdot10^9:\quad \underbrace{\binom Nm}_{(1)}\ge(N/m)^m\approx2^{1{,}3\cdot10^{11}}>\underbrace{2^{n}}_{(2)}$
  - chú giải (`formula-legend`) "(1) số tập $S$ · (2) số trạng thái"
  - "Hai tập chung một trạng thái: với $y\in S\setminus S'$, một câu trả lời sai."
  - "Loại phải luôn đúng; cho qua được sai."
- **Hình:** `loc-hai-tang-slide.svg` (H10).
- **Ghi chú diễn giả:** địa chỉ 160 bit, $N=2^{160}$; số tập $S$ cỡ $m$ là $\binom Nm\ge(N/m)^m$, và $\log_2(N/m)^m=m(160-\log_2m)\approx1{,}3\cdot10^{11}>n=8\cdot10^9$. Hai tập $S\ne S'$ cho cùng trạng thái; với $y\in S\setminus S'$, câu trả lời chung sai với một trong hai tập. Thư hợp lệ bị loại thì mất hẳn; thư ngoài danh sách được cho qua chỉ tốn thêm một lần tra $S$ trên đĩa. Số lần tra đĩa bằng số thư thuộc $S$ cộng số thư ngoài $S$ được cho qua. Nguồn: ghi chú §4.1.
- **Quyết định:** thêm.
- **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-08-topic-18`. **Mục tiêu:** 5.

#### `lec08-s04-02` — Dương giả và âm giả

- **Mạch / bước:** mạch 4, bước 4 (tính chất: tên hai loại lỗi).
- **Mục đích:** gọi tên hai loại lỗi bằng bảng 2×2; bộ lọc chỉ được phép có dương giả.
- **Việc của sinh viên:** 159 bị loại thì rơi vào ô nào? 118 được cho qua thì rơi vào ô nào?
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Định nghĩa 08.22 (đoạn cuối) và bảng 2×2.
- **Mặt trang:**
  - bảng `Thực tế | trả loại (âm) | trả cho qua (dương) | Sửa được?`: $y\in S$ | âm giả (false negative) | đúng | không: mất thư; $y\notin S$ | đúng | dương giả (false positive) | tra đĩa
  - hàng là thực tế, cột là câu trả lời: hai ô sai mang tên lỗi, nên bảng là định nghĩa (vòng 2: hai dòng định nghĩa thành ô bảng, NT30)
- **Ghi chú diễn giả:** chữ “dương” chỉ câu trả lời “cho qua”, chữ “âm” chỉ câu trả lời “loại”, chữ “giả” chỉ câu trả lời sai so với thực tế. Khóa 118 bị loại: ô đúng; khóa 29 được cho qua: dương giả (sẽ tính ở trang chạy tay). Yêu cầu của bài toán lọc là ô âm giả rỗng. Nguồn: ghi chú Định nghĩa 08.22.
- **Quyết định:** thêm.
- **Số đếm:** 26. **note-topic-id:** `lec-08-topic-19`. **Mục tiêu:** 5.

#### `lec08-s04-03` — Bộ lọc Bloom: khóa lạ chỉ lọt khi cả $k$ bit là 1

- **Mạch / bước:** mạch 4, bước 5 (ý tưởng) và Định nghĩa 08.22.
- **Mục đích:** nêu ý tưởng bit 0 chứng minh vắng mặt; $k$ bit làm khóa ngoài $S$ khó lọt hơn.
- **Việc của sinh viên:** ở ví dụ lọc thư, $k=2$ tốt hơn hay kém hơn $k=1$? (lời giải ở `s04-11`)
- **Loại NT30:** cấu trúc và trạng thái cấu trúc dữ liệu (mảng bit, quy tắc loại hay cho qua): hình H20.
- **Nguồn:** ghi chú §4.2, Định nghĩa 08.22.
- **Mặt trang:**
  - "**Định nghĩa 08.22.** Bộ lọc Bloom (Bloom filter): mảng $n$ bit; mỗi khóa $v$ của $S$ đặt $k$ bit $h_1(v),\dots,h_k(v)$."
  - tiêu đề là khẳng định của hình H20 (NT16, NT25; 13 âm tiết)
  - "$k=1$: $\le1/8$ số bit là 1, khóa lạ lọt $\le1/8$."
- **Hình:** `bloom-dinh-nghia-slide.svg` (H20, mục 5); quy tắc "có bit 0: loại; đều là 1: cho qua" là nhãn trên hình (NT30).
- **Ghi chú diễn giả:** bắt đầu từ một hàm băm $h$ vào $\{0..n-1\}$: mỗi địa chỉ của $S$ đặt bit $h(v)$. Bit của địa chỉ gửi bằng 0 thì địa chỉ chắc chắn không thuộc $S$; bằng 1 thì có thể thuộc, vì nhiều địa chỉ băm vào cùng bit. $10^9$ địa chỉ trên $8\cdot10^9$ bit: không quá $1/8$ số bit bằng 1, khóa ngoài $S$ lọt với xác suất không quá $1/8$. Với $k$ hàm băm, khóa ngoài $S$ chỉ lọt khi cả $k$ bit bằng 1. Giống chỉ mục băm (Định nghĩa 01.8), khác ở chỗ thùng là một bit, không lưu khóa. Mảng chỉ phụ thuộc tập vị trí, không phụ thuộc thứ tự thêm khóa. Nguồn: ghi chú §4.2, Định nghĩa 08.22.
- **Quyết định:** thêm; cổng 2026-12-23: tiêu đề cụm danh từ thay cho khuôn "Từ … đến …" (NT16); thêm hình H20, quy tắc kiểm tra thành nhãn hình (NT29, NT30); vòng 1: bước một hàm băm trở lại mặt trang (dòng $k=1$), H20 vẽ lại với hai khóa; vòng 2: việc của sinh viên thành câu hỏi treo, trả lời ở `s04-11`.
- **Số đếm:** 30 (trần 30, có hình). **note-topic-id:** `lec-08-topic-19`. **Mục tiêu:** 5.

#### `lec08-s04-04` — Thuật toán: xây và kiểm tra bộ lọc Bloom

- **Mạch / bước:** mạch 4, bước 6 (listing, Thuật toán 08.23 và 08.24).
- **Mục đích:** viết hai thuật toán cạnh nhau; phép quyết định là ĐỌC-BIT; bit chỉ đổi từ 0 sang 1.
- **Việc của sinh viên:** chỉ dòng cho phép dừng sớm.
- **Loại NT30:** quá trình: listing hai cột.
- **Nguồn:** ghi chú Thuật toán 08.23, 08.24.
- **Mặt trang:**
  - "**Đầu vào:** $S$, $n$, $h_1..h_k$; khóa $y$. **Đầu ra:** mảng $B$; “loại” hay “cho qua”."
  - "**Bất biến:** bit chỉ đổi 0 sang 1: ĐẶT-BIT chỉ ghi 1, KIỂM-TRA chỉ đọc." (vòng 2, 3; ghi chú §4.3)
  - `div.ex-grid2`, cột trái:

```
XÂY-BLOOM(S; n, h₁, …, hₖ)
  B[0..n−1] ← 0                ▷ khởi tạo
  với mỗi v ∈ S:
    với mỗi c trong BĂM-K(v):  ▷ băm
      ĐẶT-BIT(B, c)            ▷ đặt bit
  trả B

BĂM-K(v): trả lần lượt h₁(v), …, hₖ(v)
ĐẶT-BIT(B, c): B[c] ← 1
```

  - cột phải:

```
KIỂM-TRA-BLOOM(y; B, h₁, …, hₖ)
  với mỗi c trong BĂM-K(y):    ▷ đọc bit
    nếu ĐỌC-BIT(B, c) = 0:
      trả “loại”
  trả “cho qua”                ▷ cho qua

ĐỌC-BIT(B, c): trả B[c]
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột 8 và 6 dòng, thủ tục dài nhất 6 dòng. Giả thiết: các $h_i$ tất định, giữ nguyên giữa lúc xây và lúc kiểm tra; mảng chỉ được đọc khi kiểm tra. Trường hợp biên: $S=\varnothing$ cho mảng toàn 0; hai khóa đặt cùng bit thì bit không đổi; khóa bị loại dừng ở bit 0 đầu tiên, khóa thuộc $S$ và khóa dương giả đọc đủ $k$ bit. Mã: `bam_k`, `dat_bit`, `xay_bloom`, `doc_bit`, `kiem_tra_bloom`. Nguồn: ghi chú Thuật toán 08.23, 08.24.
- **Quyết định:** thêm; hai thuật toán một trang hai cột.
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-20`. **Mục tiêu:** 5.

#### `lec08-s04-05` — Ví dụ: xây mảng 11 bit ▶

- **Mạch / bước:** mạch 4, chạy tay XÂY-BLOOM ngay sau listing (ví dụ tính tay chính, NT23).
- **Mục đích:** chạy *băm*, *đặt bit* cho ba khóa; thấy hai khóa dùng chung bit 7.
- **Việc của sinh viên:** tính $h_1(25)$, $h_2(25)$ trước lượt 1.
- **Loại NT30:** trạng thái cấu trúc: chồng lớp H11.
- **Nguồn:** ghi chú Ví dụ 08.12 (CS246 2017, tr. 5–8); hình `note-bloom-11bit.svg` (vẽ lại thành chồng lớp).
- **Mặt trang:**
  - "$h_1$, $h_2$: ghép các chữ số nhị phân vị trí lẻ, chẵn; lấy dư cho 11."
  - "Ba khóa đặt 5 bit 1 thay cho 6: bit 7 dùng chung."
- **Hình:** `bloom-xay-run-0.svg` … `bloom-xay-run-3.svg` (chồng lớp H11, `figure.handrun-stack`); khung cuối 7 nhãn (vòng 3): khung "25" của dải cách băm, "lẻ", "chẵn", "25 = 11001₂: (5, 2)", "159 = 10011111₂: (7, 0)", "585 = 1001001001₂: (9, 7)", "đã là 1"; bỏ "ban đầu", "BĂM-K, ĐẶT-BIT", "11 → 0", "18 → 7" (phép lấy dư nói ở ghi chú diễn giả); đặc tả này thay cho dòng H11 cũ ở mục 5.
- **Fragment** (3 lượt của vòng ngoài XÂY-BLOOM, mỗi lượt *băm* rồi *đặt bit* cho một khóa; lượt 4 hiện dòng cuối): ô vừa đặt viền đậm; bit 7 ở lượt 3 nhãn "đã là 1".
- **Ghi chú diễn giả:** Vòng 3: phép lấy dư sinh bit trùng: 159 cho $1011_2=11$, $11\bmod11=0$; 585 cho $10010_2=18$, $18\bmod11=7$, trùng bit 7 của 159. đánh số chữ số từ phải sang trái từ 1. $25=11001_2$: vị trí 5, 3, 1 cho $101_2=5$; vị trí 4, 2 cho $10_2=2$. $159=10011111_2$: lẻ $0111_2=7$, chẵn $1011_2=11\bmod11=0$. $585=1001001001_2$: lẻ $01001_2=9$, chẵn $10010_2=18\bmod11=7$. Mảng sau ba lượt: `00100100000`, `10100101000`, `10100101010`. Nguồn: ghi chú Ví dụ 08.12.
- **Quyết định:** thêm.
- **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-08-topic-20`. **Mục tiêu:** 5.

#### `lec08-s04-06` — Ví dụ: kiểm tra ba khóa trên mảng 11 bit ▶

- **Mạch / bước:** mạch 4, chạy tay KIỂM-TRA-BLOOM; câu hỏi của mạch (NT33).
- **Mục đích:** chạy *đọc bit*, *cho qua* cho 118, 29, 159; gặp một dương giả.
- **Việc của sinh viên:** nêu kết quả cho khóa 29 trước lượt 2.
- **Loại NT30:** trạng thái, quá trình: chồng lớp H12.
- **Nguồn:** ghi chú Ví dụ 08.13.
- **Mặt trang:**
  - "**Câu hỏi:** 29 đọc bit 7, 2: bộ lọc trả gì, có sai không?"
  - "**Lời giải:** 29 cho qua, $29\notin S$: dương giả; hai bit do hai khóa khác đặt."
- **Hình:** `bloom-kiem-run-0.svg` … `bloom-kiem-run-3.svg` (chồng lớp H12); nhãn (vòng 3, khung cuối 7 nhãn): "118: (3, 5)", "loại ✓"; "29: (7, 2)", "bit 7: 159, 585", "cho qua ✗"; "159: (7, 0)", "cho qua ✓"; ô 3 nét đứt mang số 0 thay nhãn "bit 3 = 0"; bỏ hàng "đúng: …" và nhãn "bit 2: 25" (gạch theo khóa đã chở); bit 1 gạch theo khóa đã đặt như H11 (mục 5, vòng 2).
- **Fragment** (lượt 1: lớp 1, khóa 118, *đọc bit* dừng ở bit 3; lượt 2: lớp 2, khóa 29, *đọc bit* hai lần, *cho qua*; lượt 3: lớp 3, khóa 159; lượt 4: dòng "Lời giải:", vòng 3). Dòng "Câu hỏi:" đứng sẵn.
- **Ghi chú diễn giả:** phương án sai: “loại” (cho rằng khóa không thuộc $S$ thì bị loại); “đúng” (cho rằng được cho qua nghĩa là thuộc $S$). $118=1110110_2$: $(1110_2\bmod11,\ 101_2)=(3,5)$, $B[3]=0$, dừng sau một lần đọc. $29=11101_2$: $(7,2)$, bit 7 do 159 và 585 đặt, bit 2 do 25 đặt. Bộ lọc sai đúng một trong ba truy vấn so với đầu ra đúng của mạch 1. Nguồn: ghi chú Ví dụ 08.13.
- **Quyết định:** thêm; câu hỏi của mạch là một bước của vết chạy.
- **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-08-topic-20`. **Mục tiêu:** 5.

#### `lec08-s04-07` — Cài đặt và chi phí: điểm cần lưu ý

- **Mạch / bước:** mạch 4, bước 7 (cài đặt, chỉ điểm cần lưu ý) và bước 8 (chi phí).
- **Mục đích:** đếm chi phí xây và kiểm tra; nêu một điểm cài đặt (vòng 3: khớp mặt trang).
- **Việc của sinh viên:** tính số phép băm khi xây với $m=10^9$, $k=2$; nêu khi nào kiểm tra chỉ tốn một phép đọc.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú bảng chi phí Thuật toán 08.23, 08.24; đoạn mã Python §4.3.
- **Mặt trang:**
  - bảng `Thao tác | Phép băm | Phép đọc, ghi`: xây | $km$ | $n+km$; loại ở lượt $i$ | $i$ | $i$; cho qua | $k$ | $k$
  - "**Bộ nhớ:** $n$ bit, mọi độ dài khóa."
  - "**Lưu ý:** gặp bit 0 thì không băm tiếp."
- **Ghi chú diễn giả:** bộ nhớ không phụ thuộc độ dài khóa. Kiểm tra dừng ở bit 0 đầu tiên. Khóa bị loại ở lượt $i$ tốn $i$ phép băm và $i$ phép đọc. Trong gói, `bam_k` trả vị trí lần lượt nên `kiem_tra_bloom` không băm thêm sau bit 0 đầu tiên; danh sách `ham` chứa $h_1..h_k$ và phải là cùng một danh sách khi xây và khi kiểm tra. Thay số: $m=10^9$, $k=2$: $2\cdot10^9$ phép băm khi xây. Tốt nhất: bit đầu tiên là 0, một phép băm, một phép đọc; xấu nhất ($y\in S$ hay dương giả): $k$ phép băm, $k$ phép đọc. Nguồn: ghi chú Thuật toán 08.23, 08.24; `bloom.py`.
- **Quyết định:** thêm; gộp cài đặt và chi phí vì cả hai ngắn.
- **Số đếm:** 30. **note-topic-id:** `lec-08-topic-20`. **Mục tiêu:** 5.

#### `lec08-s04-08` — Tính đúng: không âm giả

- **Mạch / bước:** mạch 4, bước 8 (Định lý 08.25, kết quả chính).
- **Mục đích:** chứng minh không âm giả không dùng xác suất; nêu bốn giả thiết.
- **Việc của sinh viên:** với mỗi giả thiết, chỉ bước chứng minh dùng nó.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Định lý 08.25, chứng minh và đoạn sau.
- **Mặt trang:**
  - "**Định lý 08.25.** Mọi $y\in S$ được cho qua, khi:"
  - "(1) không xóa bit; (2) cùng hàm, cùng mảng; (3) hàm tất định; (4) xây xong trước truy vấn."
  - danh sách đánh số, tên bước in nghiêng (NT6, GC29):
    1. "*Lúc xây:* $B[h_i(y)]\leftarrow1$ với mọi $i$."
    2. "*Lúc kiểm tra:* bất biến giữ chúng là 1; *đọc bit* đọc đúng chúng."
- **Ghi chú diễn giả:** định lý không dùng xác suất. Vai từng giả thiết, trên mảng 11 bit: truy vấn với $(h_1(v)+1)\bmod11$ làm 25 đọc bit 6, bằng 0 (sai hàm); hàm có phần ngẫu nhiên mỗi lần gọi trả vị trí khác lúc xây (không tất định); truy vấn 159 khi mới đặt bit 7 của nó, mảng tạm `00100101000`, đọc $B[0]=0$ (đặt chưa xong); xóa bit để gỡ khóa vi phạm giả thiết đầu (bài tập cuối mạch). “Cho qua” không có nghĩa khóa thuộc $S$: khóa 29. Nguồn: ghi chú Định lý 08.25 và đoạn sau.
- **Quyết định:** thêm; trần 50 (ngoại lệ `SYLL40` ở mục 11); cổng 2026-12-23: nhãn đậm "Lúc xây:", "Lúc kiểm tra:" thành bước đánh số in nghiêng (NT19).
- **Số đếm:** 48. **note-topic-id:** `lec-08-topic-21`. **Mục tiêu:** 5.

#### `lec08-s04-09` — Khóa lạ lọt khi trúng $k$ bit 1: cần mật độ bit 1

- **Mạch / bước:** mạch 4, bước 8 (mô hình cho xác suất; Bổ đề 08.26).
- **Mục đích:** đặt mô hình phi tiêu; tính xác suất một bit còn 0 và mật độ bit 1 kỳ vọng.
- **Việc của sinh viên:** đếm bit 1 trên hình, so với kỳ vọng $11\cdot0{,}4355\approx4{,}79$.
- **Loại NT30:** trạng thái (một kết cục): hình H13; công thức trung tâm.
- **Nguồn:** ghi chú mô hình phi tiêu, Bổ đề 08.26, Ví dụ 08.16 (mảng 11 bit); Ví dụ 08.14 chỉ ở ghi chú diễn giả.
- **Mặt trang:**
  - "**Mô hình:** $km$ phi tiêu rơi đều, độc lập vào $n$ bit; $X$: số bit 1."
  - công thức hiển thị $\Pr[B[c]=0]=\bigl(\underbrace{1-1/n}_{(1)}\bigr)^{\underbrace{km}_{(2)}},\qquad \tB q=1-(1-1/n)^{km}$
  - chú giải (`formula-legend`) "(1) tránh $c$ · (2) số phi tiêu"
  - công thức hiển thị (dòng thay số, mảng 11 bit) $n=11,\ km=6:\ (10/11)^6\approx0{,}5645,\quad \tB q\approx0{,}4355,\quad \mathbb E[X]=n\tB q\approx4{,}79$
  - "**Trực quan.** Trùng bia làm $X<km$." (khẳng định của hình H13, ngay dưới hình)
- **Hình:** `phi-tieu-slide.svg` (H13).
- **Ghi chú diễn giả:** mô hình phi tiêu (darts model): mỗi giá trị $h_i(v)$, $v\in S$, rơi đều vào một trong $n$ bit, độc lập. Bổ đề 08.26: bit $c$ bằng 0 khi không phi tiêu nào rơi vào $c$; $\mathbb E[X]=nq$ bằng tổng chỉ báo. Mảng 11 bit: sáu phi tiêu rơi vào bit 5, 2, 7, 0, 9, 7; bit 7 trúng hai lần nên $X=5<6$; kỳ vọng $11\cdot0{,}4355\approx4{,}79$. Ví dụ 08.14 của ghi chú (tám bia, bốn phi tiêu) cho $(7/8)^4\approx0{,}5862$. Với $n$ lớn, $q\approx1-e^{-km/n}$. Tên tiếng Anh: fraction of 1 bits. Nguồn: ghi chú Ví dụ 08.14, Bổ đề 08.26.
- **Quyết định:** thêm; nhãn "Bổ đề 08.26" chỉ ở ghi chú diễn giả để giữ trần 30; cổng 2026-12-23: dòng thay số và hình dùng mảng 11 bit, ví dụ của mạch (NT23, NT31); $X$ định nghĩa trên mặt trang (NT9).
- **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-08-topic-21`. **Mục tiêu:** 5, 6.

#### `lec08-s04-10` — Lọt trên mảng trung bình chỉ là cận dưới: $q^k\le p_{FP}$

- **Mạch / bước:** mạch 4, bước 8 (Mệnh đề 08.27(a)(b), kết quả chính).
- **Mục đích:** đặt xấp xỉ chuẩn $p(k)$, $q^k$ ($k$ bit, mỗi bit 1 với mật độ kỳ vọng $q$) và xác suất thật $p_{FP}$ theo thứ tự; $p(k)$ là cận dưới.
- **Việc của sinh viên:** đọc trên hình chấm nào kéo trung bình lên trên $q^2$; nêu mức nào là xác suất thật.
- **Loại NT30:** quan hệ không gian: hình H14 (làm lại ở vòng 1: đường cong lồi $(X/11)^2$ với bốn chấm theo phân bố của $X$, cho thấy vì sao trung bình nằm trên $q^2$); công thức trung tâm.
- **Nguồn:** ghi chú Mệnh đề 08.27, Ví dụ 08.16.
- **Mặt trang:**
  - tiêu đề là khẳng định của hình H14 (NT16, NT25; 13 âm tiết)
  - "**Giả thiết:** phi tiêu; $y$ đều, độc lập."
  - công thức hiển thị $\underbrace{p(k)=(1-e^{-km/n})^k}_{(1)}\le\underbrace{\tB q^{k}}_{(2)}\le\underbrace{p_{FP}=\mathbb E\bigl[(X/n)^{k}\bigr]}_{(3)}$
  - chú giải (`formula-legend`) "(1) dạng mũ · (2) mảng trung bình · (3) trung bình mảng"
  - công thức hiển thị (dòng thay số, mảng 11 bit) $n=11,\ k=2,\ m=3:\ 0{,}1768\le\tB{0{,}1897}\le0{,}1951$
  - "**Trực quan.** Chấm rỗng trung bình $q^2$; chấm đặc cao hơn."
- **Hình:** `ba-muc-loi-slide.svg` (H14, mục 5; vòng 2: tiếp tuyến tại $\mathbb E[X]$ và ô phóng to).
- **Ghi chú diễn giả:** Vòng 3: đây là Mệnh đề 08.27(a)(b). $q^k$ là xác suất lọt trên một mảng "trung bình", có đúng mật độ $q$; $p_{FP}$ là trung bình mức lọt trên các mảng có thể xảy ra. Tiếp tuyến là đường thẳng, nên trung bình các chấm rỗng đúng bằng $q^2$; đường cong lồi nằm trên tiếp tuyến, nên mỗi chấm đặc cao hơn chấm rỗng của nó và trung bình lớn hơn $q^2$: đó là Jensen. khóa lạ lọt khi cả $k$ lần đọc trúng bit 1; với $k=1$, $q=p_{FP}$. Trên hình: sáu phi tiêu vào 11 bit cho $X=3,4,5,6$ với xác suất khoảng 5%, 29%, 47%, 19%; mỗi chấm là $(X/11)^2$; $p_{FP}$ là trung bình có trọng số, nằm trên giá trị tại $\mathbb E[X]$ vì đường cong lồi. Giả thiết đủ (như Bổ đề 08.26): $km$ giá trị băm của $S$ độc lập, đều; với $y\notin S$ cố định, $k$ giá trị $h_i(y)$ độc lập, đều và độc lập với các giá trị băm của $S$. Mệnh đề 08.27 nêu hai bất đẳng thức không ngặt và đẳng thức $q=p_{FP}$ khi $k=1$. Kết quả riêng của Bose và cộng sự (2008), không thuộc mệnh đề: với $k\ge2$, $m\ge1$, $n\ge2$, $q^k<p_{FP}$ ngặt. $p(k)$ là cận dưới của xác suất thật, không phải giá trị đúng. Mảng 11 bit, $k=2$, $m=3$: $q=1-(10/11)^6\approx0{,}4355$, $q^2\approx0{,}1897$, $p(2)\approx0{,}1768$, $p_{FP}=\mathbb E[X^2]/121\approx0{,}1951$. Mảng cụ thể có $X=5$: một khóa có hai vị trí đều, độc lập lọt với xác suất $(5/11)^2\approx0{,}2066$. Trên dòng có $Q_1$ truy vấn thuộc $S$ và $Q_0$ ngoài $S$, số lần tra đĩa kỳ vọng $Q_1+Q_0p_{FP}$. Mảng nhiều bit 1 hơn kỳ vọng lọt nhiều hơn mức mảng ít bit 1 bù lại, vì $z^k$ lồi. Nguồn: ghi chú Mệnh đề 08.27, Ví dụ 08.16; Bose và cộng sự (2008).
- **Quyết định:** thêm; cận trên (c) ở trang sau; cổng 2026-12-23: tách điều Mệnh đề 08.27 nói khỏi kết quả ngặt của Bose và cộng sự (chỉ ở ghi chú diễn giả, có nguồn và điều kiện), thêm giả thiết (NT2), sửa nhãn (2); vòng 1: H14 làm lại với nội dung mới (đường cong lồi, phân bố của $X$), trang có hình, trần 30, giữ màu `\tB` vì hình có vạch $q^2$ cùng màu; vòng 2: tiếp tuyến tại $\mathbb E[X]$ cho thấy vì sao trung bình vượt $q^2$. Vòng 3: tiêu đề nêu Jensen bằng lời; chấm rỗng trên tiếp tuyến; nhãn Mệnh đề 08.27 ở ghi chú diễn giả (tiền lệ Bổ đề 08.26 ở `s04-09`).
- **Số đếm:** 30 (trần 30, có hình H14). **note-topic-id:** `lec-08-topic-21`. **Mục tiêu:** 6.

#### `lec08-s04-11` — Ý tưởng chứng minh: ba mức của xác suất dương giả

- **Mạch / bước:** mạch 4, bước 8 (chứng minh Mệnh đề 08.27, 4 bước).
- **Mục đích:** nêu bốn bước đánh số: điều kiện theo mảng, Jensen, dạng mũ, cận trên qua phương sai; hai cận sát nhau ở ví dụ lọc thư.
- **Việc của sinh viên:** chỉ bước cho dấu "$\le$" thứ nhất và thứ hai.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú chứng minh Mệnh đề 08.27 và đoạn sau.
- **Mặt trang:**
  - danh sách đánh số 1–4, tên bước in nghiêng (NT6, GC29):
    1. "*Điều kiện theo mảng:* $X$ bit 1 cố định, $y$ lọt với xác suất $(X/n)^k$; lấy kỳ vọng."
    2. "*Jensen:* $(X/n)^k$ lồi theo $X$, nên $\mathbb E[(X/n)^k]\ge q^k$."
    3. "*Dạng mũ:* $1-1/n\le e^{-1/n}$, nên $q\ge1-e^{-km/n}$."
    4. "*Cận trên:* $X$ ít lệch khỏi $nq$ ($\operatorname{Var}X\le n/4$): $p_{FP}\le q^k+k/(2\sqrt n)$."
  - công thức hiển thị $n=8\cdot10^9,\ m=10^9,\ k=1:\quad q\approx0{,}1175,\ \ 0{,}117503\le p_{FP}\le0{,}117509$
  - công thức hiển thị $k=2:\quad q\approx0{,}2212,\ \ 0{,}048929\le p_{FP}\le0{,}048941$
  - "Hai cận ($k=2$) cách nhau $1{,}1\cdot10^{-5}$: $p(k)$ đủ để định cỡ."
- **Ghi chú diễn giả:** Vòng 3: mảng ở $k=2$ đầy gần gấp đôi ($q\approx0{,}2212$ so với $0{,}1175$) mà dương giả giảm hơn một nửa. cận trên đầy đủ: $p_{FP}\le(1-e^{-km/(n-1)})^k+k/(2\sqrt n)$ với $n\ge2$. Phương sai: hai bit khác nhau cùng bằng 1 với xác suất không quá $q^2$, nên $\operatorname{Var}X\le nq(1-q)\le n/4$; $\lvert z^k-q^k\rvert\le k\lvert z-q\rvert$ và $\mathbb E\lvert Z-q\rvert\le\sqrt{\operatorname{Var}X}/n$. Ví dụ lọc thư với $k=6$: $0{,}021577\le p_{FP}\le0{,}021611$ (Tình huống 08.2); $p(1)\approx0{,}1175$ (khoảng $[0{,}117503;\ 0{,}117509]$), $p(2)\approx0{,}0489$ (khoảng $[0{,}048929;\ 0{,}048941]$); mật độ bit 1 tăng từ $0{,}1175$ lên $0{,}2212$ mà dương giả vẫn giảm. Tên tiếng Anh: standard approximation. Nguồn: ghi chú Mệnh đề 08.27, Ví dụ 08.15.
- **Quyết định:** thêm; trần 50 (ngoại lệ `SYLL40` ở mục 11); cổng 2026-12-23: bốn nhãn đậm thành bước đánh số in nghiêng (NT6, NT19); câu kết có từ nối.
- **Số đếm:** 50. **note-topic-id:** `lec-08-topic-21`. **Mục tiêu:** 6.

#### `lec08-s04-12` — Bài tập: gỡ khóa bằng cách xóa bit

- **Mạch / bước:** mạch 4, bước 10 (Bài tập 08.6 của ghi chú).
- **Mục đích:** thấy âm giả xuất hiện khi vi phạm giả thiết không xóa bit.
- **Việc của sinh viên:** giải trước khi xem lời giải.
- **Loại NT30:** không thuộc năm loại (bài tập).
- **Nguồn:** ghi chú Bài tập 08.6 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.6):** gỡ 159: xóa bit 7, 0." "(a) Mảng mới? (b) 585, 29? (c) Giả thiết nào?" (một hộp, hai đoạn `<p>`)
  - "**Lời giải:** (a) `00100100010`; (b) 585 âm giả; 29 loại; (c) không xóa bit; 585 cũng đặt bit 7."
- **Ghi chú diễn giả:** mảng là `10100101010` của mạch này. 585 đọc $B[9]=1$ rồi $B[7]=0$, bị loại dù thuộc $S$; bit 7 do cả 159 và 585 đặt. Câu (b), khóa 29: đọc $B[7]=0$ và bị loại, đúng vì $29\notin S$. Câu (c): giả thiết không xóa bit của Định lý 08.25. Kiểm tra lại: xây từ đầu với $S=\{25,585\}$ cho `00100101010`, khác mảng sau khi xóa ở bit 7. Nguồn: ghi chú Bài tập 08.6.
- **Quyết định:** thêm; cổng 2026-12-23: số hiệu bài, đủ ba câu (NT24); vòng 1: lời giải khóa 29 lên mặt trang; vòng 2: câu (c) nêu vì sao 585 hỏng.
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-21`. **Mục tiêu:** 5.

### Mạch 5 — Chọn số hàm băm và cỡ mảng bit (`#/5`, 9 trang, 14 phút)

Cải tiến của bộ lọc Bloom, vòng rút gọn: giới hạn có số (`s05-01`) → kết quả chính và ý tưởng chứng minh (`s05-02`, `s05-03`) → định cỡ theo mục tiêu (`s05-04`) → listing (`s05-05`) → chạy tay (`s05-06`) → tính đúng (`s05-07`) → bài tập (`s05-08`). Ví dụ tính tay chính: định cỡ cho $p_0=0{,}01$ và $p_0=0{,}0215$ (Ví dụ 08.18). Câu hỏi của mạch: một bước của `s05-06`.

#### `lec08-s05-00` — Chọn số hàm băm và cỡ mảng bit

- **Vị trí:** điểm vào mạch 5, `section.strand-title`, `id="mach-5"`.
- **Mặt trang:**
  - số "5."; tên mạch
  - lead: "Dương giả nhỏ nhất khi khoảng nửa mảng là bit 1, và tỷ lệ mục tiêu quyết định số bit mỗi khóa." (22 âm tiết)
  - keys: "số hàm băm tối ưu · chọn số hàm băm · bài toán ngược · tỷ lệ mục tiêu · định cỡ bộ lọc"
- **Ghi chú diễn giả:** $p(k)$ là xấp xỉ chuẩn, cận dưới của $p_{FP}$; ở 8 bit mỗi địa chỉ, $p(1)\approx0{,}1175$, $p(2)\approx0{,}0489$. Mạch này tìm $k$ cho $p(k)$ nhỏ nhất, rồi với $p_0$ cho trước tìm số bit mỗi khóa nhỏ nhất. Tổng kết nhận tham số của bộ lọc thư và giới hạn của mảng đã xây. Nguồn: ghi chú §5.
- **Số đếm:** không tính. **note-topic-id:** `lec-08-topic-22`. **Mục tiêu:** 6.

#### `lec08-s05-01` — Dương giả giảm rồi tăng theo số hàm băm

- **Mạch / bước:** mạch 5, bước 1–2 (giới hạn có số mở cải tiến; bài toán chọn $k$, ví dụ $\beta=8$).
- **Mục đích:** cho thấy thêm hàm băm không luôn giảm dương giả; nêu hai hiệu ứng ngược chiều.
- **Việc của sinh viên:** đọc trên đồ thị $k$ cho $p$ nhỏ nhất.
- **Loại NT30:** quan hệ không gian (đồ thị): hình H15.
- **Nguồn:** ghi chú đoạn mở §5, bảng $p(k)$ với $\beta=8$, Nhận xét 08.30; hình `fpr-curve.svg` (vẽ lại nhãn ngắn); CS246 2026, tr. 32–33.
- **Mặt trang:**
  - "Đặt $\beta=n/m$, số bit mỗi khóa: $p(k)=(1-e^{-k/\beta})^k$."
  - công thức hiển thị (dòng thay số) $\beta=8:\ p(1)\approx0{,}1175,\ p(6)\approx0{,}0216,\ p(10)\approx0{,}0342$
  - "Thêm hàm băm: thêm một bit thử phải là 1, $p$ giảm; mảng đầy hơn, $p$ tăng."
- **Hình:** `fpr-curve-slide.svg` (H15, mục 5; vòng 2: hai dải chung trục $k$, dải dưới là mật độ bit 1 chạm $1/2$ tại $k^*$; vòng 3: ô phóng to quanh $k^*$ với ba chấm $0{,}02142$, $0{,}021679$ ($k=5$), $0{,}021577$ ($k=6$), nhãn "hai số kề k*").
- **Ghi chú diễn giả:** bảng đủ: $k=1..7$ cho $0{,}1175$; $0{,}0489$; $0{,}0306$; $0{,}0240$; $0{,}0217$; $0{,}0216$; $0{,}0229$; $k=10$ cho $0{,}0342$. Nhầm lẫn thường gặp: thêm hàm băm luôn giảm dương giả; với $n=8\cdot10^9$, $p_{FP}\le0{,}02162$ ở $k=6$ và $p_{FP}\ge p(10)\approx0{,}03419$ ở $k=10$ (so cận trên của $k=6$ với cận dưới của $k=10$). Cassandra đặt $p_0$ cho mỗi bảng bằng `bloom_filter_fp_chance`, mặc định $0{,}01$, hoặc $0{,}1$ với LeveledCompactionStrategy (Apache Cassandra, "Bloom Filters"). Tên tiếng Anh: bits per key. Nguồn: ghi chú §5, Nhận xét 08.30.
- **Quyết định:** thêm; tiêu đề là khẳng định của hình H15 (NT16, NT25); cổng 2026-12-23: $\beta$ là ký hiệu mới, mở bằng "Đặt" (NT9, NT18).
- **Số đếm:** 24 (trần 30). **note-topic-id:** `lec-08-topic-22`. **Mục tiêu:** 6.

#### `lec08-s05-02` — Số hàm băm tối ưu

- **Mạch / bước:** mạch 5, bước 4–5 (Định lý 08.28, kết quả chính; ý tưởng CHỌN-K qua Hệ quả 08.29, vòng 2).
- **Mục đích:** phát biểu $k^*=\beta\ln2$, $p(k^*)=2^{-k^*}$; thay số với $\beta=8$.
- **Việc của sinh viên:** tính $k^*$ cho $\beta=10$.
- **Loại NT30:** công thức trung tâm (NT31).
- **Nguồn:** ghi chú Định lý 08.28, đoạn sau, Ví dụ 08.17.
- **Mặt trang:**
  - "**Định lý 08.28.** $p$ giảm tới $k^*=\beta\ln2$ rồi tăng."
  - công thức hiển thị $p(\tC k)=\bigl(\underbrace{1-e^{-\tC k/\beta}}_{(1)}\bigr)^{\underbrace{\tC k}_{(2)}}$
  - chú giải (`formula-legend`) "(1) mật độ bit 1 · (2) số bit thử"
  - công thức hiển thị (dòng thay số, $k$ thực) $p(\tC{k^*})=(1/2)^{\tC{k^*}};\quad \beta=8:\ \tC{k^*}=8\ln2\approx5{,}545,\ p(\tC{k^*})\approx0{,}02142$
  - công thức hiển thị (dòng thay số, $k$ nguyên) $p(5)\approx0{,}021679>p(6)\approx0{,}021577$
  - "**Trực quan.** Tại $k^*$, nửa mảng là bit 1."
  - "**Hệ quả 08.29.** Vì vậy chỉ so hai số nguyên kề $k^*$: $k=6$."
- **Ghi chú diễn giả:** $k$ xét trên số thực $k>0$. Tại $k^*$, mỗi bit bằng 0 với xác suất xấp xỉ $e^{-k^*/\beta}=1/2$: khoảng nửa mảng là bit 1, mỗi bit mà khóa ngoài $S$ đọc bằng 1 với xác suất khoảng $1/2$. Hệ quả 08.29: số nguyên tốt nhất là số cho $p$ nhỏ hơn trong $\lfloor k^*\rfloor$, $\lceil k^*\rceil$ (bằng 1 nếu $k^*<1$); ở đây $k=6$. Giá trị liên tục nhỏ nhất $2^{-5{,}545}\approx0{,}02142$; làm tròn $k$ tốn khoảng $0{,}0002$. Tên tiếng Anh: optimal number of hash functions. Nguồn: ghi chú Định lý 08.28, Hệ quả 08.29, Ví dụ 08.17.
- **Quyết định:** thêm.
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-23`. **Mục tiêu:** 6.

#### `lec08-s05-03` — Ý tưởng chứng minh: số hàm băm tối ưu

- **Mạch / bước:** mạch 5, bước 4 (chứng minh Định lý 08.28, 3 bước).
- **Mục đích:** đổi biến đưa bài toán về cực đại một hàm đối xứng quanh $\theta=1/2$.
- **Việc của sinh viên:** chỉ trên hình: $g$ đối xứng và tăng ở nửa trái, nên đỉnh nằm ở $1/2$.
- **Loại NT30:** quan hệ không gian (đồ thị): hình H16.
- **Nguồn:** ghi chú chứng minh Định lý 08.28.
- **Mặt trang:**
  - danh sách đánh số 1–3, tên bước in nghiêng (NT6, GC29); dòng trở lại $k$ ở công thức hiển thị của bước 3:
    1. "*Đổi biến:* $\theta=e^{-k/\beta}$; $p$ nhỏ nhất khi $g$ lớn nhất." cùng công thức hiển thị $\ln p=k\ln(1-\theta)\overset{k=-\beta\ln\theta}{=}-\beta\,\ln\theta\cdot\ln(1-\theta)=-\beta\,g(\theta)$
    2. "*Đối xứng:* đổi vai bit 0 và bit 1, $g$ không đổi."
    3. "*Đơn điệu:* $g$ tăng trên $(0,1/2]$ (hình)." (khẳng định của hình H16), cùng công thức hiển thị $\theta=\tfrac12\ \Rightarrow\ k^*=\beta\ln2$
- **Hình:** `g-doi-xung-slide.svg` (H16; vòng 2: trục "θ: tỷ lệ bit 0", ba chấm trên đường $g$ mang cả $k$ và $p$, không trục phụ, mục 5).
- **Ghi chú diễn giả:** khi $k$ tăng từ 0 tới vô cùng, $\theta$ giảm chặt từ 1 về 0, $k=-\beta\ln\theta$, $\ln p=k\ln(1-\theta)$. $g'(\theta)=\varphi(\theta)/(\theta(1-\theta))$ với $\varphi(\theta)=(1-\theta)\ln(1-\theta)-\theta\ln\theta$; $\varphi(0)=\varphi(1/2)=0$ và $\varphi''<0$ trên $(0,1/2)$, nên $\varphi>0$ ở giữa và $g$ tăng chặt; theo đối xứng, $g$ giảm chặt trên $[1/2,1)$. Trở lại $k$: $p$ giảm trên $(0,k^*]$, tăng trên $[k^*,\infty)$, $p(k^*)=(1/2)^{k^*}$. Nguồn: ghi chú chứng minh Định lý 08.28.
- **Quyết định:** thêm; trần 30 vì có hình (công cụ xếp trần hình trước trần 50); vòng 2: ba bước, dòng trở lại $k$ ở công thức hiển thị; cổng 2026-12-23: bốn bước đánh số (NT6), bỏ $\varphi$ khỏi mặt trang (NT9; lý do $g$ tăng ở ghi chú diễn giả).
- **Số đếm:** 29 (trần 30). **note-topic-id:** `lec-08-topic-23`. **Mục tiêu:** 6.

#### `lec08-s05-04` — Bài toán ngược: số bit mỗi khóa nhỏ nhất cho tỷ lệ mục tiêu

- **Mạch / bước:** mạch 5, bước 4–5 (tính chất của bài toán ngược, Mệnh đề 08.31; ý tưởng định cỡ).
- **Mục đích:** lật bài toán: cho $p_0$, tìm $\beta$ nhỏ nhất.
- **Việc của sinh viên:** tính $\beta^*$ cho $p_0=0{,}001$.
- **Loại NT30:** công thức trung tâm (NT31; vòng 1: dẫn từ $p(k^*)=2^{-k^*}$ của trang trước, chú giải đánh số).
- **Nguồn:** ghi chú Mệnh đề 08.31 và chứng minh.
- **Mặt trang:**
  - "**Mệnh đề 08.31.** Đặt $p_0$: mức thư lạ cho qua tối đa. Có $k$ thực, $p(k)\le p_0$ $\iff$ $\beta\ge\beta^*$:"
  - công thức hiển thị $2^{-k^*}\le p_0\iff k^*=\beta\ln2\ge\log_2(1/p_0)$, rồi $\beta^*=\underbrace{\log_2(1/p_0)}_{(1)}\cdot\underbrace{1/\ln2}_{(2)}=\dfrac{\ln(1/p_0)}{(\ln2)^2}$
  - chú giải (`formula-legend`) "(1) số bit thử, mỗi bit lọt $1/2$ · (2) bit mỗi bit thử"
  - công thức hiển thị (dòng thay số) $p_0=0{,}01:\ \beta^*\approx\underbrace{6{,}644}_{(1)}\cdot\underbrace{1{,}4427}_{(2)}\approx9{,}585$
  - "**Trực quan.** Chia $p_0$ cho 10: thêm $3{,}32\cdot1{,}44\approx4{,}8$ bit."
- **Ghi chú diễn giả:** chứng minh: theo Định lý 08.28, $\min_k p(k)=2^{-\beta\ln2}=e^{-\beta(\ln2)^2}$; lấy $\ln$ hai vế của $e^{-\beta(\ln2)^2}\le p_0$. $\beta^*$ đúng với $k$ thực; với $k$ nguyên phải kiểm lại (trang chạy tay). Số 4,8: $\ln10/(\ln2)^2\approx4{,}79$. Tên tiếng Anh: target false positive rate. Nguồn: ghi chú Mệnh đề 08.31.
- **Quyết định:** thêm.
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-25`. **Mục tiêu:** 6.

#### `lec08-s05-05` — Thuật toán: định cỡ bộ lọc Bloom

- **Mạch / bước:** mạch 5, bước 6 (listing, Thuật toán 08.32 với CHỌN-K của Hệ quả 08.29).
- **Mục đích:** viết hai thủ tục; *kiểm lại* với $k$ nguyên là phép quyết định.
- **Việc của sinh viên:** chỉ vì sao cần vòng lặp tăng $\beta$.
- **Loại NT30:** quá trình: listing hai cột.
- **Nguồn:** ghi chú Thuật toán 08.32, Hệ quả 08.29.
- **Mặt trang:**
  - "$\beta^*$ chỉ đủ khi $k$ thực; $k$ nguyên thì kiểm lại, thiếu thì tăng $\beta$."
  - "**Đầu vào:** $m$, $p_0$. **Đầu ra:** $n=\beta m$ với $\beta$ nguyên nhỏ nhất đạt, và $k$."
  - `div.ex-grid2`, cột trái:

```
ĐỊNH-CỠ-BLOOM(m, p₀)
  β ← ⌈ln(1/p₀) / (ln 2)²⌉      ▷ làm tròn lên
  lặp:
    k ← CHỌN-K(β)               ▷ chọn k
    nếu p(k) ≤ p₀:              ▷ kiểm lại
      trả (n = β·m, k)
    β ← β + 1
```

  - cột phải:

```
CHỌN-K(β)
  k* ← β·ln 2                   ▷ tính k*
  nếu k* < 1: trả 1
  so p(⌊k*⌋) với p(⌈k*⌉)        ▷ so hai số kề
  trả số cho p nhỏ hơn

p(k) = (1 − e^(−k/β))ᵏ
```

  - dưới listing: "**Chi phí:** mỗi vòng $O(1)$, bộ nhớ $O(1)$; $\beta-\lceil\beta^*\rceil+1$ vòng."
- **Ghi chú diễn giả:** mật độ trang listing: hai cột 7 và 6 dòng, thủ tục dài nhất 7 dòng. Dòng ý tưởng (vòng 1): $\beta^*$ đúng cho $k$ thực; CHỌN-K chỉ so hai số kề vì $p$ giảm rồi tăng (Hệ quả 08.29). Định cỡ theo xấp xỉ chuẩn $p(k)$, cận dưới của $p_{FP}$; bảo đảm cho $p_{FP}$ lấy từ cận trên (trang tính đúng). Chi phí: mỗi lần tính $p$ là một phép mũ và một phép lũy thừa; số vòng $\beta-\lceil\beta^*\rceil+1$, mỗi vòng $O(1)$. Mã: `dinh_co_bloom`, `chon_k`, `p_xap_xi`. Nguồn: ghi chú Thuật toán 08.32.
- **Quyết định:** thêm; cài đặt và chi phí của cải tiến ở ghi chú diễn giả (vòng rút gọn).
- **Số đếm:** 40. **note-topic-id:** `lec-08-topic-25`. **Mục tiêu:** 6.

#### `lec08-s05-06` — Ví dụ: định cỡ bộ lọc thư cho hai tỷ lệ mục tiêu ▶

- **Mạch / bước:** mạch 5, chạy tay ngay sau listing (ví dụ tính tay chính, NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *làm tròn lên*, *chọn k*, *kiểm lại* cho $p_0=0{,}01$ và $p_0=0{,}0215$; thấy bước *kiểm lại* bác $\beta=8$.
- **Việc của sinh viên:** trả lời câu hỏi trước hàng *kiểm lại*, dùng dòng thay số $k$ nguyên của `s05-02`.
- **Loại NT30:** quá trình: bảng vết hai cột hiện dần.
- **Nguồn:** ghi chú Ví dụ 08.18.
- **Mặt trang:**
  - "**Câu hỏi:** với $p_0=0{,}0215$, $\beta=8$ đạt hay phải tăng?"
  - bảng `Bước | p₀ = 0,01 | p₀ = 0,0215`: *làm tròn lên* | $\beta^*\approx9{,}585$, $\beta=10$ | $\beta^*\approx7{,}99$, $\beta=8$; *chọn k* | $k^*\approx6{,}93$; $p(6)\approx0{,}008436$, $p(7)\approx0{,}008194$; $k=7$ | $k^*\approx5{,}545$; $p(5)>p(6)$: $k=6$, $p(6)\approx0{,}021577$; *kiểm lại* | $0{,}008194\le0{,}01$: trả $n=10^{10}$ bit, 1,25 GB thay 1 GB, $k=7$ | $0{,}021577>0{,}0215$: $\beta=9$; *chọn k*, *kiểm lại* (vòng 2, $\beta=9$) | — | $k^*\approx6{,}24$; $p(6)\approx0{,}013272<p(7)\approx0{,}013489$: đạt
  - "**Lời giải:** tăng lên $\beta=9$; $p_0$ nằm giữa hai mức:"
  - công thức hiển thị (cùng fragment với dòng lời giải) $\underbrace{0{,}02142}_{k^*}<\underbrace{0{,}0215}_{p_0}<\underbrace{0{,}021577}_{k=6}<\underbrace{0{,}021679}_{k=5}$
- **Fragment** (lượt 1–3: hàng *làm tròn lên*, *chọn k*, *kiểm lại*; lượt 4: hàng vòng hai; lượt 5: dòng "Lời giải:", vòng 1). Câu hỏi đứng sẵn. Phần tô (vòng 3): lượt 3, ô *kiểm lại* cột $0{,}0215$ viền đậm, kèm dấu $>$; lượt 4, hàng vòng hai nền nhạt.
- **Ghi chú diễn giả:** phương án sai: “đạt” (dùng $\beta^*\approx7{,}99<8$ với $k$ thực, quên $k$ phải nguyên). Cột $p_0=0{,}01$: $p(6)\approx0{,}008436$, $p(7)\approx0{,}008194$, nên $k=7$; $n=10^{10}$ bit, tức $1{,}25$ GB; cận trên cho $p_{FP}\le0{,}008229<0{,}01$. Cột $p_0=0{,}0215$ vòng hai: $k^*\approx6{,}24$, $p(6)\approx0{,}013272<p(7)\approx0{,}013489$. Nguồn: ghi chú Ví dụ 08.18.
- **Quyết định:** thêm; bốn hàng (≤ 8).
- **Số đếm:** 40 (khi mọi fragment đã hiện). **note-topic-id:** `lec-08-topic-25`. **Mục tiêu:** 6.

#### `lec08-s05-07` — Tính đúng: ĐỊNH-CỠ-BLOOM trả số bit nhỏ nhất

- **Mạch / bước:** mạch 5, bước 8 (tính đúng của Thuật toán 08.32).
- **Mục đích:** chứng minh $\beta$ trả về là số nguyên nhỏ nhất đạt; thuật toán dừng; bảo đảm cho $p_{FP}$ qua cận trên.
- **Việc của sinh viên:** chỉ cận nào được dùng để kết luận $p_{FP}<p_0$.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú đoạn "Tính đúng." sau Thuật toán 08.32, mục "Dừng." của thuật toán, Ví dụ 08.18 (Diễn giải).
- **Mặt trang:**
  - danh sách đánh số, tên bước in nghiêng (GC29):
    1. "*Bất biến:* mọi số nguyên dưới $\beta$ không đạt."
    2. "*Lúc đầu:* $\beta<\beta^*$ thì không $k$ thực nào đạt."
    3. "*Khi tăng:* bác $\beta$ với $k$ tốt nhất: không $k$ nguyên nào đạt."
    4. "*Điều kiện dừng:* với $\beta\ge2$, $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$, về 0."
  - "**Lưu ý:** $p(k)$ là cận dưới; $p_0=0{,}01$: cận trên $p_{FP}\le0{,}008229$ đạt."
- **Ghi chú diễn giả:** bước 2 dùng Mệnh đề 08.31, bước 3 dùng Hệ quả 08.29. Thuật toán thử $\beta$ tăng dần từ $\lceil\beta^*\rceil$, nên $\beta$ trả về là số nguyên nhỏ nhất đạt. Dừng: với $\beta\ge2$, $k_0=\lfloor\beta\ln2\rfloor\ge1$ có $1-e^{-k_0/\beta}\le1/2$, nên $p(k)\le p(k_0)\le2^{-k_0}$; bước *kiểm lại* đạt khi $\lfloor\beta\ln2\rfloor\ge\log_2(1/p_0)$. Kết luận "$p_{FP}<p_0$" phải dùng cận trên $(1-e^{-km/(n-1)})^k+k/(2\sqrt n)$, không dùng $p(k)$, vì $p(k)\le p_{FP}$. Nguồn: ghi chú Thuật toán 08.32 (Dừng, Tính đúng), Ví dụ 08.18.
- **Quyết định:** thêm; trần 50 (ngoại lệ `SYLL40` ở mục 11); cổng 2026-12-23: nhãn "Không nhỏ hơn được:", "Dừng:" thành bước đánh số in nghiêng (NT19), thêm điều kiện $\beta\ge2$ (NT2).
- **Số đếm:** 50. **note-topic-id:** `lec-08-topic-25`. **Mục tiêu:** 6.

#### `lec08-s05-08` — Bài tập: danh sách cho phép tăng gấp đôi

- **Mạch / bước:** mạch 5, bước 10 (Bài tập 08.7 của ghi chú).
- **Mục đích:** áp CHỌN-K khi $\beta$ đổi.
- **Việc của sinh viên:** giải trước khi xem lời giải.
- **Loại NT30:** không thuộc năm loại (bài tập).
- **Nguồn:** ghi chú Bài tập 08.7 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.7):** $2\cdot10^9$ địa chỉ, mảng $8\cdot10^9$ bit. (a) Giữ $k=6$: tính $p(6)$. (b) Chọn lại $k$ bằng CHỌN-K, tính $p$." (một hộp)
  - "**Lời giải:** $\beta=4$. (a) $p(6)\approx0{,}2198$, gấp khoảng 10 lần $0{,}0216$. (b) $k^*\approx2{,}77$:"
  - công thức hiển thị $p(2)\approx0{,}1548,\qquad p(3)\approx0{,}1469$
  - "CHỌN-K trả $k=3$."
- **Ghi chú diễn giả:** câu (a): giữ $k=6$ với $\beta=4$ cho $p(6)=(1-e^{-3/2})^6\approx0{,}2198$, gấp khoảng mười lần $0{,}0216$. Câu (b): $p(2)=(1-e^{-1/2})^2$, $p(3)=(1-e^{-3/4})^3$. Mảng đã xây không đổi cỡ tại chỗ: Cassandra chỉ áp tỷ lệ mới khi tệp SSTable được ghi lại (Nhận xét 08.33; với $p_0=0{,}1$: $\beta=5$, $k=3$, $p(3)\approx0{,}0918$). Nguồn: ghi chú Bài tập 08.7, Nhận xét 08.33.
- **Quyết định:** thêm; cổng 2026-12-23: số hiệu bài, đủ hai câu (NT24).
- **Số đếm:** 39. **note-topic-id:** `lec-08-topic-25`. **Mục tiêu:** 6.

### Mạch 6 — Tổng kết (`#/6`, 7 trang, 8 phút)

Không khái niệm mới (NT15). Thứ tự (vòng 1, đề xuất A1): vấn đề trung tâm có số và hình trước; rồi hai bảng tổng kết, mỗi bảng một bài toán, mỗi hàng kể đủ một thuật toán (giữ khi nào hay làm gì, bảo đảm và giới hạn, giả thiết không được bỏ, chi phí), hàng xếp theo chuỗi cải tiến; câu hỏi tổng hợp có các bước tính hiện dần; câu hỏi tự kiểm tra; tài liệu. Ví dụ tính tay của mạch: hàng 3 của `s06-04`.

#### `lec08-s06-00` — Tổng kết

- **Vị trí:** điểm vào mạch 6, `section.strand-title`, `id="mach-6"`.
- **Mặt trang:**
  - số "6."; tên mạch
  - lead: "Câu hỏi quyết định phải giữ gì: trọn khóa, từng bộ hay chỉ bit; giả thiết không được bỏ." (19 âm tiết)
  - keys: "khuôn ba thủ tục · mẫu theo khóa · ngưỡng giảm dần và hồ chứa · bộ lọc Bloom · định cỡ"
- **Ghi chú diễn giả:** mạch 1 cho khuôn ba thủ tục; mạch 2–5 cho bốn cấu trúc, mỗi cấu trúc một bảo đảm có điều kiện. Mạch này trả lời lại vấn đề trung tâm bằng số, rồi đặt các cấu trúc theo hai bài toán, mỗi cấu trúc sửa một giới hạn của cấu trúc trước. Bài 09 tiếp tục với đếm phần tử phân biệt, mômen và cửa sổ trên dòng. Nguồn: ghi chú Tóm tắt chương.
- **Quyết định:** sửa ở vòng 1 (A2): lead cũ "Câu hỏi chọn khóa…" không đúng với hồ chứa và bộ lọc, hai cấu trúc không có bước chọn khóa; keys thêm khuôn ba thủ tục (mục tiêu 1) và định cỡ.
- **Số đếm:** không tính. **note-topic-id:** `lec-08-topic-28`. **Mục tiêu:** cả sáu.

#### `lec08-s06-01` — Vấn đề trung tâm: đọc một lần, giữ gì?

- **Mạch / bước:** mạch 6; trả lời câu hỏi trung tâm của `s01-05` cho cả bài, có điều kiện, có số (NT15); đứng đầu mạch (vòng 1, A1, A3).
- **Mục đích:** nhắc lại câu hỏi trung tâm và đáp số của hai bài toán trước khi đọc hai bảng.
- **Việc của sinh viên:** đọc trên hình phần phải giữ và phần nhận được của mỗi bài toán.
- **Loại NT30:** so sánh: hình H17.
- **Nguồn:** ghi chú Tình huống 08.1, 08.2.
- **Mặt trang:**
  - câu hỏi trung tâm nằm ở tiêu đề (vòng 2, B1)
  - "Tỷ lệ lặp: giữ trọn khóa (ngưỡng giảm); ai có mặt đo đúng."
  - "Lọc thư: chỉ giữ bit (Bloom); không loại nhầm."
  - dòng khẳng định dưới hình: "Trạng thái nhỏ hơn dữ liệu $\ge20$ lần."
- **Hình:** `hai-trang-thai-slide.svg` (H17, vẽ lại ở vòng 1): hai cột, mỗi cột ba tầng; số của hai tình huống (cỡ dòng, cỡ mẫu, số người giữ trọn, số thư tra đĩa) nằm trên nhãn (mục 5).
- **Ghi chú diễn giả:** Vòng 3: mỗi người có mặt trong mẫu được đo đúng tỷ lệ lặp; trung bình trên mẫu vẫn nghiêng về người gõ ít, vì người gõ nhiều dễ vắng (`s03-07`). điều kiện: $h$ chọn một lần, dùng chung mọi máy; mảng chỉ được đọc sau khi xây, cùng sáu hàm băm tất định, nên không thư hợp lệ nào bị loại. Tình huống 08.1: $b=2^{32}$, ngưỡng cuối $\tau+1\approx1{,}43\cdot10^8$, khoảng $3{,}3\cdot10^6$ người được giữ trọn; người gõ nhiều dễ bị bỏ hơn. Tình huống 08.2: $0{,}021577\le p_{FP}\le0{,}021611$, nên trong $10^6$ thư ngoài danh sách mỗi ngày, kỳ vọng từ $21\,577$ tới $21\,611$ thư đi tới bước tra đĩa thay cho $10^6$; bộ nhớ 1 GB thay cho từ 20 GB. Hai cận dựa trên mô hình phi tiêu. Nguồn: ghi chú Tình huống 08.1, 08.2.
- **Quyết định:** vòng 2 (B1): câu hỏi lên tiêu đề; hai dòng nêu giữ gì và bảo đảm gì; nhãn H17 "giữ trọn: 1/30 số người". Sửa ở vòng 1 (A1, A3): chuyển lên đầu mạch (mã cũ `s06-03`); câu hỏi trung tâm lên mặt trang; hệ quả thực tế (số thư phải tra đĩa) lên mặt trang; $0{,}021611$ xuống ghi chú diễn giả.
- **Số đếm:** 30 (trần 30, có hình). **note-topic-id:** `lec-08-topic-27`. **Mục tiêu:** —.

#### `lec08-s06-02` — Tổng kết: lấy mẫu theo đơn vị thống kê

- **Mạch / bước:** mạch 6; bảng tổng kết của bài toán lấy mẫu (NT15, P4; hai bảng của P4 gộp thành một bảng mỗi bài toán, mục 12.1).
- **Mục đích:** mỗi hàng kể đủ một cách giữ; giới hạn của hàng trên là lý do có hàng dưới.
- **Việc của sinh viên:** $r$ tăng gấp đôi: trạng thái của hàng nào tăng theo?
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Tóm tắt chương; Mệnh đề 08.6, 08.10, Hệ quả 08.12, Mệnh đề 08.14, Định lý 08.17.
- **Mặt trang:**
  - bảng `Thuật toán | Cập nhật | Bảo đảm, giới hạn | Giả thiết không được bỏ | Trạng thái`: từng bộ | xác suất $\eta$ | lệch: An $1/29$ thay $1/2$ | — | $\mathbb E=\eta r$ · $O(1)$; LẤY-MẪU-THEO-KHÓA | $h(\kappa)<\tA a$ | trọn khóa, mỗi khóa $\tA a/b$; cỡ tăng theo $r$ | $h$ cố định, đều | $\mathbb E=\tA ar/b$ · $O(1)$; LẤY-MẪU-NGƯỠNG-GIẢM | $h(\kappa)\le\tA\tau$; vượt $G$: bỏ mọi bộ có $h=c_{\max}$, $\tA\tau\gets c_{\max}-1$ | trọn khóa; An (3 bộ) $1/3$, Bình $1/2$ | | $\le G$ · $O(\log G)$; HỒ-CHỨA (theo bộ) | $r\le\tD s$: nạp; rút $j\le r$, $j\le\tD s$: thay ô $j$ | $\tD s/r$ mỗi bộ; không trọn khóa | $j$ đều, độc lập | $\tD s$ ô · $O(1)$
  - ô giả thiết của hàng 2 và 3 gộp làm một (`rowspan`, vòng 3); tô theo cặp (mỗi cặp một kiểu nền hay viền, không mũi tên, NT18): ô lệch của hàng 1 với ô cập nhật của hàng 2; ô cỡ tăng theo $r$ của hàng 2 với ô vượt $G$ của hàng 3; ô An, Bình của hàng 3 và ô không trọn khóa của hàng 4 cùng viền đứt (hai mặt của một giới hạn dưới kho cố định)
  - hàng HỒ-CHỨA có viền trên đậm và ô tên nền nhạt: lời giải cho câu hỏi theo từng bộ, không phải bậc tiếp của chuỗi; ô bảo đảm, giới hạn của ba hàng đầu nền nhạt để mắt đi từ giới hạn sang hàng dưới (vòng 2, B2; không dùng mũi tên giữa hai cụm chữ, NT18); trạng thái ghi $\mathbb E=\dots$ khi là kỳ vọng, ghi cận khi chắc chắn
- **Ghi chú diễn giả:** Vòng 3: cột "Cập nhật" là CẬP-NHẬT, cột "Trạng thái" là KHỞI-TẠO cùng cỡ trạng thái, cột "Bảo đảm, giới hạn" là điều TRẢ-LỜI cho được: cùng khuôn ba thủ tục của GIÁ-TRỊ-LỚN-NHẤT ở mạch 1. hàng xếp theo chuỗi cải tiến: giới hạn ở cột thứ ba của hàng trên là lý do có hàng dưới. Hàng 1 (Mệnh đề 08.6): tỷ số trên mẫu $\eta\mu_2/(\mu_1+(2-\eta)\mu_2)$ nhỏ hơn tỷ lệ thật $\mu_2/(\mu_1+\mu_2)$ khi $\eta<1$. Hàng 2: Mệnh đề 08.10, Hệ quả 08.12; mỗi khóa có mặt với xác suất $a/b$; mỗi bộ một phép băm, một phép so. Hàng 3: Mệnh đề 08.14; hạ ngưỡng là bỏ mọi bộ mang giá trị băm lớn nhất $c$ rồi đặt $\tau=c-1$; $O(\log G)$ khấu hao mỗi bộ; khóa nhiều bộ ít có mặt hơn. Hàng 4: Định lý 08.17; mỗi bộ một phép rút, tối đa một phép ghi. Câu hỏi cho sinh viên: chỉ hàng 2 tăng gấp đôi, hai hàng sau đứng yên, hàng 1 cũng tăng nhưng lệch. Nguồn: ghi chú Tóm tắt chương.
- **Quyết định:** vòng 2 (B2): tiêu đề nêu bài toán; cột "Cập nhật", "Trạng thái" theo khuôn ba thủ tục; "mỗi khóa $a/b$"; "bỏ thùng lớn nhất"; "An (3 bộ) $1/3$"; hàng HỒ-CHỨA tách bằng viền; $\mathbb E$ phân biệt kỳ vọng với cận chắc chắn. Sửa ở vòng 1 (A4): thay hai bảng theo cấu trúc bằng hai bảng theo bài toán; cột "Giữ khi" kể cơ chế, cột "Bảo đảm, giới hạn" cho chuỗi cải tiến, cột bộ nhớ trả lời câu hỏi trung tâm; nhắc ký hiệu (NT9).
- **Số đếm:** 60 (trần 60). **note-topic-id:** `lec-08-topic-28`. **Mục tiêu:** 2, 3, 4.

#### `lec08-s06-03` — Tổng kết: lọc thành viên

- **Mạch / bước:** mạch 6; bảng tổng kết của bài toán lọc thành viên (NT15, P4; mục 12.1).
- **Mục đích:** bộ lọc và hai cải tiến, mỗi thủ tục làm gì, bảo đảm gì, cần giả thiết nào.
- **Việc của sinh viên:** nêu điều gì hỏng khi bỏ "không xóa bit"; đọc trên công thức vì sao $p(k)$ giảm rồi tăng.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Tóm tắt chương; Định lý 08.25, Mệnh đề 08.27, Định lý 08.28, Hệ quả 08.29, Mệnh đề 08.31, Thuật toán 08.32, Tình huống 08.3.
- **Mặt trang:**
  - bảng `Thủ tục | Việc | Bảo đảm | Giả thiết không được bỏ | Chi phí`: XÂY-BLOOM, KIỂM-TRA-BLOOM | bật $\tC k$ bit; đều 1: cho qua | không âm giả; dương giả $\approx p(\tC k)$ | không xóa bit, cùng $h_i$; ≈: phi tiêu | $n=\beta m$; $\le\tC k$ băm; CHỌN-K | so $p(\lfloor\tC{k^*}\rfloor)$, $p(\lceil\tC{k^*}\rceil)$ | $p$ giảm rồi tăng; $\tC{k^*}=\beta\ln2$ | phi tiêu | $\beta=8$: $\tC k=6$; ĐỊNH-CỠ-BLOOM | làm tròn $\beta^*$ lên, chọn $\tC k$, kiểm lại; $p>p_0$: $\beta+1$ | $\beta$ nhỏ nhất, $p\le p_0$ | | $p_0=0{,}01$: 10 bit, $\tC k=7$
  - ô giả thiết của hàng 2 và 3 gộp làm một (`rowspan`, vòng 3); tô theo cặp như `s06-02`: ô $\approx p(\tC k)$ của hàng 1 với ô so hai số của hàng 2; ô $\tC{k^*}=\beta\ln2$ ($\beta$ cho sẵn) với ô làm tròn $\beta^*$ lên của hàng 3
  - công thức hiển thị (`aligned`, hai dòng) $\begin{aligned}&p(\tC k)=\bigl(\underbrace{1-e^{-\tC k/\beta}}_{(1)}\bigr)^{\underbrace{\tC k}_{(2)}}\\&\tC{k^*}=\beta\ln2:\ \underbrace{1-e^{-\tC{k^*}/\beta}}_{(1)}=\tfrac12,\ p=2^{-\tC{k^*}};\qquad 2^{-\tC{k^*}}=p_0:\ \beta^*=\dfrac{\log_2(1/p_0)}{\ln2}=\dfrac{\ln(1/p_0)}{(\ln2)^2}\end{aligned}$
  - chú giải (`formula-legend`) "(1) mật độ bit 1 · (2) số bit thử · $\beta$: bit/khóa"
- **Ghi chú diễn giả:** 8 bit mỗi địa chỉ không đủ để luôn trả lời đúng (Mục 4.1), nên bộ lọc chỉ cho sai một phía. Hàng 1: Định lý 08.25, Mệnh đề 08.27; xấp xỉ chuẩn $p(k)$ là cận dưới, bảo đảm lấy từ cận trên $q^k+k/(2\sqrt n)$; với $\beta=8$, $k=6$: $0{,}021577\le p_{FP}\le0{,}021611$; bộ nhớ $n$ bit. Hàng 2: Định lý 08.28 xét $k$ thực, $p(k^*)=2^{-k^*}$; với $k$ nguyên, Hệ quả 08.29. Hàng 3: Mệnh đề 08.31, Thuật toán 08.32; trong $\beta^*$, $\ln(1/p_0)$ lớn khi $p_0$ nhỏ, $(\ln2)^2$ đến từ $k^*=\beta\ln2$ (mỗi bit thử lọt với xác suất $1/2$); $p_0=0{,}01$ cho $\beta=10$, $k=7$; thiếu thì tăng $\beta$ rồi chọn lại $k$. Dòng cuối: Tình huống 08.3, kỳ vọng khoảng 4,5 phi tiêu của địa chỉ hợp lệ khác trên sáu bit bị xóa; cách sửa là xây lại mảng. Câu hỏi cho sinh viên: bỏ giả thiết 1 của Định lý 08.25 làm xuất hiện âm giả. Nguồn: ghi chú Tóm tắt chương, Tình huống 08.3.
- **Quyết định:** vòng 2 (B3): tiêu đề nêu bài toán; công thức $p(k)$ đánh số hai thành phần; hàng 1 thêm bộ nhớ và "cùng $h_i$"; hàng CHỌN-K nêu "$p$ giảm rồi tăng"; hàng ĐỊNH-CỠ-BLOOM có nhánh "thiếu: $\beta+1$". Sửa ở vòng 1 (A5): hàng CHỌN-K và ĐỊNH-CỠ-BLOOM được thêm; tính chất bài toán 2 và Tình huống 08.3 ở ghi chú diễn giả (trần 60; mục 18); hàng CHỌN-K giữ "$k$ thực" theo Định lý 08.28, $k$ nguyên xuất hiện ở ĐỊNH-CỠ-BLOOM (Thuật toán 08.32).
- **Số đếm:** 59 (trần 60). **note-topic-id:** `lec-08-topic-28`. **Mục tiêu:** 5, 6.

#### `lec08-s06-04` — Tổng kết: chọn cấu trúc cho ba yêu cầu

- **Mạch / bước:** mạch 6; câu hỏi tổng hợp có lời giải trên mặt trang, các bước tính hiện dần (NT-DSFA-16 c).
- **Mục đích:** vận dụng cả bài: chọn khóa, cấu trúc, tham số; hàng 3 là ví dụ tính tay của mạch.
- **Việc của sinh viên:** làm từng hàng trước khi lời giải hiện.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú câu hỏi ôn cuối chương 1 và 4, Định nghĩa 08.4.
- **Mặt trang:**
  - "**Câu hỏi:** chọn khóa, cấu trúc, tham số."
  - bảng `Yêu cầu | Lời giải`: số người mỗi truy vấn, kho $G$ | khóa: truy vấn; ngưỡng giảm dần; truy vấn nhiều người dễ bị bỏ; trung vị độ dài, kho $1\,000$ | câu hỏi theo từng bộ: hồ chứa $\tD s=1\,000$; lọc $10^6$ khóa, $p_0=0{,}05$ | *làm tròn lên:* $\beta^*=\ln(1/0{,}05)/(\ln2)^2=\ln20/(\ln2)^2\approx6{,}24$, nên $\beta=7$ · *chọn k:* $\tC{k^*}=7\ln2\approx4{,}85$; $p(4)\approx0{,}0359$, $p(5)\approx0{,}0347$, nên $\tC k=5$ · *kiểm lại:* $0{,}0347\le0{,}05$: $n=\beta m=7\cdot10^6$ bit
- **Fragment:** năm lượt, chỉ thêm: ô lời giải hàng 1; ô hàng 2; ba bước của hàng 3 (làm tròn $\beta^*$; chọn $k$; kiểm lại và $n$), mỗi bước một `<span class="fragment">` trong ô. Cột "Yêu cầu" đứng sẵn.
- **Ghi chú diễn giả:** yêu cầu 1: thống kê gộp theo truy vấn, nên khóa là truy vấn; kho cố định nên dùng ngưỡng giảm dần. Yêu cầu 2: trung vị độ dài lấy từng bộ làm đơn vị, không cần khóa; cần mẫu đúng $s$ bộ, mỗi bộ $s/r$. Yêu cầu 3: ĐỊNH-CỠ-BLOOM, $\beta^*=\ln20/(\ln2)^2\approx6{,}235$; $k^*=7\ln2\approx4{,}85$; đạt ở vòng đầu; $n=7\cdot10^6$ bit, khoảng $0{,}875$ MB. Đối chiếu: $p_0=0{,}01$ cho $\beta=10$, $k=7$, $1{,}25$ GB (Ví dụ 08.18). Thứ tự lập luận: đơn vị thống kê, rồi cấu trúc, rồi tham số. Nguồn: ghi chú câu hỏi ôn cuối chương 1, 4.
- **Quyết định:** vòng 2 (B4): ba bước hàng 3 mang tên bước của ĐỊNH-CỠ-BLOOM và phép thay số; ô "Yêu cầu" ≤ 6 chữ; "kho $1\,000$" thay "1 000 ô" để không lộ hồ chứa. Sửa ở vòng 1 (A6): hàng 3 đổi từ Ví dụ 08.18 (đã giải ở mạch 5) sang câu hỏi ôn 4 với ba bước hiện dần; bỏ "kho cố định" khỏi câu chung, $G$ vào hàng 1; tiêu đề bắt đầu "Tổng kết" (trần 60, tiền lệ Bài 13 `lec13-s06-04`); câu hỏi lấy từ câu hỏi ôn cuối chương, không từ `exercises.md` (mục 12.1); fragment theo NT-DSFA-16 c (ngoại lệ `STRUCT` ở mục 11); ô "Yêu cầu" ≤ 6 chữ (`CELL6`).
- **Số đếm:** 55 (trần 60). **note-topic-id:** `lec-08-topic-28`. **Mục tiêu:** 2–6.

#### `lec08-s06-05` — Câu hỏi tự kiểm tra

- **Mạch / bước:** mạch 6; câu hỏi tự kiểm tra (NT15), đáp án ở ghi chú diễn giả.
- **Mặt trang:**
  - "**Câu hỏi:** trả lời và nêu kết quả đã dùng."
  - "1. Bộ lọc cho qua địa chỉ: kết luận gì?"
  - "2. Vì sao hồ chứa không đo được tỷ lệ lặp?"
  - "3. GIÁ-TRỊ-LỚN-NHẤT: bất biến sau mỗi phần tử?"
- **Ghi chú diễn giả:** 1. Chỉ biết địa chỉ có thể thuộc $S$; có thể là dương giả, cần tra đĩa; bị loại thì chắc chắn không thuộc $S$ (Định lý 08.25). 2. Hồ chọn theo vị trí, tách các bộ của một người: 10 bộ của An trong $1\,000$ bộ, $s=100$, đủ 10 bộ với xác suất khoảng $6{,}6\cdot10^{-11}$ (Bài tập 08.4). 3. Sau phần tử $x_r$, $M=\max\{x_1,\ldots,x_r\}$; giữ qua mỗi bước vì CẬP-NHẬT lấy số lớn hơn trong $M$ và $x_{r+1}$ (Thuật toán 08.2). Cùng khuôn: cột "Cập nhật" và "Trạng thái" của `s06-02`; bất biến tương ứng là $W=\{x_i: h(\kappa(x_i))\le\tau\}$ của ngưỡng giảm dần và xác suất có mặt $s/r$ của hồ chứa. Nguồn: ghi chú câu hỏi ôn cuối chương 2, 3; Mục 1.2.
- **Quyết định:** sửa ở vòng 1 (A7): câu 3 cũ (định cỡ $p_0=0{,}05$) lên hàng 3 của `s06-04`; câu 3 mới phủ mục tiêu 1. Câu "gỡ địa chỉ" của A7 không dùng vì trùng Bài tập 08.6 ở `s04-12` (mục 18).
- **Số đếm:** 39. **note-topic-id:** `lec-08-topic-28`. **Mục tiêu:** 1, 4, 5.

#### `lec08-s06-06` — Tài liệu tham khảo

- **Mạch / bước:** mạch 6; trang tài liệu (NT15, NT-DSFA-6), gộp dòng bài tập về nhà như Bài 13.
- **Mặt trang:**
  - "Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, Chương 4; http://www.mmds.org; CS246 (2017, 2026)"
  - "Bloom (1970); Vitter (1985); Bose và cộng sự (2008); Blum, Hopcroft, Kannan (2018)"
  - "Tài liệu OpenTelemetry, Dropwizard, Cassandra, RocksDB"
  - "Về nhà: 08.1, 08.3, 08.5, 08.8, 08.11, 08.13, 08.16–08.18."
  - liên kết cố định "Ghi chú bài giảng · Bài tập" (hai liên kết tới trình xem: `lecture-note.md`, `exercises.md`)
  - "Bài 09: đếm phân biệt, mômen, cửa sổ."
- **Ghi chú diễn giả:** tài liệu hệ thống mở ngày 23/12/2026, đường dẫn đầy đủ như ở cuối ghi chú; MMDS ấn bản 3; CS246 là bộ trang "Mining Data Streams" (2026, tr. 32–33; 2017, tr. 5–8); BHK §6.1, §6.6. Bài tập 08.1–08.7 ở cuối các mục của ghi chú, 08.8–08.18 ở tệp bài tập; các bài không ở dòng "Về nhà" đã làm trên lớp: 08.2, 08.4, 08.6, 08.7 ở cuối mạch 2–5; 08.9, 08.10, 08.12, 08.14, 08.15 ở mạch 7. Bài 09 ước lượng số phần tử phân biệt, mômen và giữ cửa sổ trên dòng. Hai liên kết mở `material-viewer.html?doc=materials/lec-08/lecture-note.md&deck=lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` và `doc=materials/lec-08/exercises.md` cùng tham số `deck`. Nguồn: ghi chú, Hướng dẫn đọc thêm và tài liệu tham khảo.
- **Quyết định:** thêm; trang cuối của phần giảng; cổng 2026-12-23: liên kết cố định, dòng sang Bài 09 trên mặt trang (NT15, NT-DSFA-10; như Bài 13 `lec13-s06-06`). Vòng 1 (A8): danh sách bài làm trên lớp chỉ ở ghi chú diễn giả, không trên mặt trang.
- **Số đếm:** 55 (trần 60). **note-topic-id:** `lec-08-topic-30`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 11 trang, 60 phút)

Năm bài của `exercises.md`, xếp theo thứ tự mạch và, trong mạch 3, trường hợp riêng trước tổng quát (vòng 1; dàn ý §11.3 đặt 08.10 trước 08.9, mục 12.1): 08.15 (MMDS bài 4.2.1, §4.2.5, tr. 138), 08.9 (BHK bài 6.2, §6.6, tr. 204), 08.10 (BHK bài 6.1 câu 2, §6.6, tr. 204), 08.12 (MMDS bài 4.3.1, §4.3.4, tr. 141), 08.14 (MMDS bài 4.3.2, §4.3.4, tr. 141). Mỗi bài một trang đề (nhãn "Câu hỏi (Bài tập 08.k):", trần 60) và một trang lời giải cùng tiêu đề, các bước có tên khớp `exercises.md` (BT-DSFA-11). Số trang trong sách tra từ bản `sources/textbooks/mmds/ch4-mining-data-streams.pdf` (đầu trang 138, 141).

#### `lec08-s07-00` — Bài tập trên lớp

- **Vị trí:** điểm vào mạch 7, `section.strand-title`, `id="mach-7"`.
- **Mặt trang:**
  - số "7."; tên mạch
  - lead: "Năm bài luyện ba quyết định về trạng thái: giữ bộ nào, nhận với xác suất nào, lọt bao nhiêu." (20 âm tiết)
  - keys: "giữ bộ nào: khóa nhiều thành phần · nhận với xác suất nào: hồ một ô, theo trọng số · lọt bao nhiêu: ba hay bốn hàm băm, chia mảng"
- **Ghi chú diễn giả:** năm bài lấy từ MMDS và BHK, theo thứ tự mạch 2, 3, 4–5: chọn khóa trên lược đồ `Grades` (giữ bộ nào), chọn một từ theo số lần xuất hiện rồi chọn theo bình phương giá trị (nhận với xác suất nào), dương giả với ba và bốn hàm băm, bộ lọc chia mảng (lọt bao nhiêu). Bài tập 08.8, 08.11, 08.13, 08.16–08.18 làm ở nhà. Nguồn: `exercises.md`.
- **Số đếm:** không tính. **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 1, 2, 4, 6.

#### `lec08-s07-01` — Bài tập 08.15: chọn khóa lấy mẫu

- **Mục đích:** chọn khóa nhiều thành phần cho ba thống kê.
- **Loại NT30:** cấu trúc: hình H18.
- **Nguồn:** `exercises.md` Bài tập 08.15 (MMDS bài 4.2.1, §4.2.5, tr. 138).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.15):** dòng `Grades(university, courseID, studentID, grade)`, mẫu $1/20$. Chọn khóa để ước lượng:"
  - "(a) mỗi trường, số sinh viên trung bình của một học phần;"
  - "(b) tỷ lệ sinh viên có điểm trung bình từ 3,5;"
  - "(c) tỷ lệ học phần có ít nhất nửa số sinh viên đạt “A”."
  - "Mã chỉ duy nhất trong trường." (khẳng định của H18, ngay dưới hình, NT25; vòng 2)
- **Hình:** `grades-hai-truong-slide.svg` (H18): mã học phần và mã sinh viên chỉ duy nhất trong một trường. Trang đề có hình vẫn theo trần 60 của đề bài tập.
- **Ghi chú diễn giả:** mã trường duy nhất; mã học phần và mã sinh viên chỉ duy nhất trong một trường (hình). Gợi ý: xác định thống kê gộp theo đơn vị nào. Nguồn: MMDS bài 4.2.1, tr. 138.
- **Số đếm:** 60 (trần 60, trang đề). **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 2.

#### `lec08-s07-02` — Bài tập 08.15: chọn khóa lấy mẫu

- **Mục đích:** lời giải theo đơn vị thống kê; vì sao khóa phải là đơn vị; vai của `university`.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** `exercises.md` lời giải Bài tập 08.15.
- **Mặt trang:**
  - "**Lời giải:**"
  - bảng `Câu | Đơn vị cần đủ bộ | Khóa`: (a) | học phần | `(university, courseID)`; (b) | sinh viên | `(university, studentID)`; (c) | học phần | `(university, courseID)`
  - bảng nhỏ cạnh bảng chính (vòng 3) `Học phần | CS101 | CS102 | CS103`: Điểm | 4 | 4 | 3; Trong mẫu | — | — | ✓
  - "Khóa học phần cho (b): trung bình $3$ thay $3{,}67$, rớt dưới $3{,}5$."
- **Ghi chú diễn giả:** Vòng 2: phản ví dụ của khóa sai: lấy mẫu theo học phần, một sinh viên có điểm $4, 4, 3$ (trung bình $3{,}67$) có thể chỉ còn bộ điểm $3$ trong mẫu và rớt khỏi nhóm từ $3{,}5$. mọi khóa chứa `university`, vì mã học phần và mã sinh viên chỉ duy nhất trong một trường (hình của trang đề): thiếu `university`, hai học phần cùng mã ở hai trường thành một khóa. Câu (a): mọi bộ của một học phần cùng có mặt hay cùng vắng (Mệnh đề 08.10(a)), số sinh viên của học phần có mặt đếm đúng; khóa `university` cũng trọn khóa nhưng chỉ khoảng $1/20$ số trường có ước lượng; lấy mẫu từng bộ làm số đếm nhỏ đi khoảng 20 lần. Kiểm tra lại trên hình: (U1, 123) và (U2, 123) là hai khóa; khóa `studentID` gộp hai người. Nguồn: `exercises.md` Bài tập 08.15.
- **Số đếm:** 37. **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 2.

#### `lec08-s07-03` — Bài tập 08.9: chọn một từ theo số lần xuất hiện

- **Mục đích:** nhận ra hồ chứa một ô là lời giải.
- **Loại NT30:** — (trang đề, chữ).
- **Nguồn:** `exercises.md` Bài tập 08.9 (BHK bài 6.2, §6.6, tr. 204).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.9):** một cuốn sách rất lớn được đọc một lượt."
  - "Chọn một từ với xác suất tỷ lệ với số lần xuất hiện; nêu bộ nhớ."
- **Ghi chú diễn giả:** gợi ý: coi mỗi lần xuất hiện là một phần tử của dòng; mỗi phần tử có trọng số bằng nhau. Nguồn: BHK §6.6, bài 6.2, tr. 204.
- **Số đếm:** 30 (trần 60, trang đề). **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 4.

#### `lec08-s07-04` — Bài tập 08.9: chọn một từ theo số lần xuất hiện

- **Mục đích:** lời giải theo ba bước có tên và kiểm tra lại trên dòng bảy phần tử, mỗi thừa số một ô bảng.
- **Loại NT30:** vết: bảng.
- **Nguồn:** `exercises.md` lời giải Bài tập 08.9.
- **Mặt trang:**
  - "**Lời giải:** *Thuật toán.* HỒ-CHỨA, $s=1$: thay ô với $1/r$."
  - "*Tính đúng.* ở lại bước $\ell$: $1-1/\ell$; $f_w$ vị trí: $f_w/r$."
  - "*Bộ nhớ.* từ và $r$."
  - "*Kiểm tra lại.* `c` ở vị trí 3, 7:"
  - công thức hiển thị (dòng dữ liệu, vòng 3) $x_1..x_7=\texttt{a, x, c, y, z, k, c}$
  - bảng `$x_i$ | Vé | $\ell=3$ | $\ell=4$ | $\ell=5$ | $\ell=6$ | $\ell=7$ | Tích`: $x_3$ | 1 | nhận $\tfrac13$ | $\tfrac34$ | $\tfrac45$ | $\tfrac56$ | $\tfrac67$ | $\tfrac17$; $x_7$ | 1 | — | — | — | — | nhận $\tfrac17$ | $\tfrac17$
  - công thức hiển thị $\Pr[\texttt{c}]=\tfrac17+\tfrac17=\tfrac27=f_{\mathrm c}/r$
  - mã hóa ô (vòng 2, cùng kiểu với `s07-06`): ô nhận viền đậm và mang chữ nhận, ô ở lại nền nhạt; không thêm dòng chú giải
- **Ghi chú diễn giả:** mỗi lần xuất hiện là một phần tử của dòng; phần tử thứ $r$ thay ô duy nhất với xác suất $1/r$ (HỒ-CHỨA, trường hợp biên $s=1$). $f_w$ là số lần từ $w$ xuất hiện; theo Định lý 08.17 với $s=1$, mỗi vị trí có mặt với xác suất $1/r$; cộng xác suất của $f_w$ vị trí (Bài tập 08.8). Mỗi phần tử một phép rút, tối đa một phép ghi. Bộ đếm cần $\lceil\log_2(r+1)\rceil$ bit. Kiểm tra lại trên dòng `a, x, c, y, z, k, c`: vị trí 3 được nhận với $\frac13$ và ở lại với $\frac37$; vị trí 7 được nhận với $\frac17$. Nguồn: `exercises.md` Bài tập 08.9.
- **Số đếm:** 39. **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 4.

#### `lec08-s07-05` — Bài tập 08.10: chọn theo bình phương giá trị

- **Mục đích:** mở rộng hồ chứa một ô của Bài tập 08.9 sang xác suất theo trọng số.
- **Nguồn:** `exercises.md` Bài tập 08.10 (BHK bài 6.1 câu 2, §6.6, tr. 204).
- **Loại NT30:** — (trang đề, chữ).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.10):** dòng số nguyên trong $\{1,\ldots,d\}$, độ dài chưa biết."
  - "Xây thuật toán một lượt: sau $r$ phần tử, chọn vị trí $i$ với xác suất tỷ lệ với $x_i^2$."
  - "Chứng minh tính đúng và nêu bộ nhớ."
- **Ghi chú diễn giả:** gợi ý: Bài tập 08.9 nhận với xác suất $1/r$; ở đây thay bằng một xác suất theo $x_r^2$. Viết xác suất giữ vị trí $i$ thành xác suất nhận ở bước $i$ nhân các xác suất không bị thay ở các bước sau, rồi chọn xác suất nhận để tích rút gọn. Nguồn: BHK §6.6, bài 6.1 câu 2, tr. 204.
- **Số đếm:** 42 (trần 60, trang đề). **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 1, 4.

#### `lec08-s07-06` — Bài tập 08.10: chọn theo bình phương giá trị

- **Mục đích:** lời giải theo ba bước có tên; bảng ở lại cho thấy tích rút gọn; nối về hồ chứa một ô của Bài tập 08.9.
- **Loại NT30:** vết: bảng (ô "nhận" trên đường chéo viền đậm, các ô ở lại nền nhạt).
- **Nguồn:** `exercises.md` lời giải Bài tập 08.10.
- **Mặt trang:**
  - "**Lời giải:** *Thuật toán.* như 08.9, nhưng $x_i$ có $x_i^2$ vé:" (ngay dưới là khối `<pre>`)
  - "*Tính đúng.* ở lại bước $\ell$: $1-x_\ell^2/V_\ell=V_{\ell-1}/V_\ell$:"
  - công thức hiển thị $\Pr[I=i]=\dfrac{x_i^2}{V_i}\prod_{\ell=i+1}^{r}\dfrac{V_{\ell-1}}{V_\ell}=\dfrac{x_i^2}{V_r}$
  - công thức hiển thị (vòng 3) $x_i=1\ \forall i:\ V_\ell=\ell,\ \tfrac{V_{\ell-1}}{V_\ell}=1-\tfrac1\ell$
  - "*Bộ nhớ.* $V_r$, $r$, $I$, $y$; $O(1)$ mỗi phần tử."
  - "*Kiểm tra lại.* $1,5,2$; $V=1,26,30$:"
  - bảng `$i$ | Vé | $\ell=1$ | $\ell=2$ | $\ell=3$ | Tích`: 1 | 1 | nhận $1$ | $\tfrac1{26}$ | $\tfrac{26}{30}$ | $\tfrac1{30}$; 2 | 25 | — | nhận $\tfrac{25}{26}$ | $\tfrac{26}{30}$ | $\tfrac{25}{30}$; 3 | 4 | — | — | nhận $\tfrac4{30}$ | $\tfrac4{30}$
  - mã hóa ô (vòng 2): ô nhận viền đậm và mang chữ nhận, ô ở lại nền nhạt; không thêm dòng chú giải

```
V ← 0                            ▷ khởi tạo
với mỗi xᵣ đến:
  V ← V + xᵣ²                    ▷ cộng vé
  J ← RÚT-VỊ-TRÍ(V)              ▷ J đều trên {1, …, V}
  nếu J ≤ xᵣ²: I ← r; y ← xᵣ     ▷ thay ô
trả (I, y)
```

- **Ghi chú diễn giả:** Vòng 2: mỗi $x_i$ là $x_i^2$ vé, tức hồ một ô trên $V_r$ vé; mọi $x_i=1$ cho lại HỒ-CHỨA một ô với $1/r$. Dữ liệu $1,5,2$ là ba số đầu của dòng cảm biến ở `s01-06`. Mỗi phần tử một phép nhân, một phép cộng, một lần rút. RÚT-VỊ-TRÍ($V_r$) trả $J$ đều trên $\{1..V_r\}$, nên $x_r$ được nhận với xác suất $x_r^2/V_r$; ở $r=1$ xác suất nhận là 1; nhận thì $I\leftarrow r$, $x_I\leftarrow x_r$. Bị thay ở bước $\ell$ với xác suất $x_\ell^2/V_\ell$, nên ở lại với $V_{\ell-1}/V_\ell$; các lần rút độc lập, tích rút gọn từng cặp. Bốn từ: $V_r\le rd^2$, $r$, $I$, $x_I$, tức $O(\log r+\log d)$ bit; mỗi phần tử một phép nhân, một phép cộng, một phép rút, tối đa một phép ghi. Mọi $x_i^2$ bằng nhau thì $x_r^2/V_r=1/r$, và thuật toán trùng HỒ-CHỨA với $s=1$ của Bài tập 08.9. Trong bảng, hai số 26 kề nhau triệt tiêu. Kiểm tra lại trên ba số đầu của dòng cảm biến. Nguồn: `exercises.md` Bài tập 08.10.
- **Số đếm:** 38. **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 1, 4.

#### `lec08-s07-07` — Bài tập 08.12: ba và bốn hàm băm

- **Mục đích:** tính xác suất dương giả với ba và bốn hàm băm bằng hai cận đúng chiều (đề `exercises.md` chỉ hỏi tính; phần so sánh ở lời giải `s07-08` là mở rộng, ghi ở ghi chú diễn giả).
- **Loại NT30:** — (trang đề, chữ).
- **Nguồn:** `exercises.md` Bài tập 08.12 (MMDS bài 4.3.1, §4.3.4, tr. 141).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.12):** lọc thư, $n=8\cdot10^9$ bit, $m=10^9$ địa chỉ."
  - "Tính xác suất dương giả với (a) ba, (b) bốn hàm băm."
- **Ghi chú diễn giả:** gợi ý: $km/n=k/8$; kẹp $p_{FP}$ giữa hai cận của Mệnh đề 08.27. Nguồn: MMDS bài 4.3.1, tr. 141.
- **Số đếm:** 24 (trần 60, trang đề). **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 6.

#### `lec08-s07-08` — Bài tập 08.12: ba và bốn hàm băm

- **Mục đích:** lời giải với hai khoảng, so sánh đúng chiều.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** `exercises.md` lời giải Bài tập 08.12.
- **Mặt trang:**
  - "**Nhắc lại:** $p(k)=(1-e^{-k/\beta})^k$, $\beta=8$; $p$ giảm khi $k<k^*=\beta\ln2\approx5{,}545$."
  - "**Lời giải:**"
  - công thức hiển thị $\underbrace{p(k)}_{(1)}\le p_{FP}\le\underbrace{\bigl(1-e^{-km/(n-1)}\bigr)^k}_{(2)}+\underbrace{\dfrac{k}{2\sqrt n}}_{(3)}$
  - chú giải (`formula-legend`) "(1) cận dưới · (2) $n-1$ thay $n$ · (3) bit 1 thật $X/n$ lệch $q$"
  - bảng `$k$ | $p(k)$ | $k/(2\sqrt n)$ | Khoảng chứa $p_{FP}$`: 3 | $0{,}030579$ | $1{,}7\cdot10^{-5}$ | $[0{,}03057;\ 0{,}03060]$; 4 | $0{,}023969$ | $2{,}2\cdot10^{-5}$ | $[0{,}02396;\ 0{,}02400]$
  - công thức hiển thị $0{,}03057-0{,}02400\approx6{,}6\cdot10^{-3}\gg2{,}2\cdot10^{-5}$
  - "Cận trên $k=4$ dưới cận dưới $k=3$: bốn hàm băm tốt hơn."
- **Ghi chú diễn giả:** Vòng 3: đề `exercises.md` chỉ hỏi tính; dòng so sánh là phần mở rộng. $X$ là số bit 1 thật của mảng, $q$ là kỳ vọng của $X/n$. Vòng 2: hai khoảng cách nhau $6{,}6\cdot10^{-3}$, gấp khoảng 300 lần phần cộng thêm $k/(2\sqrt n)$, nên kết luận đúng cho xác suất thật, không chỉ cho xấp xỉ. Số hạng (3) chặn độ lệch của $X/n$ khỏi $q$ (Mệnh đề 08.27(c)). $1-e^{-3/8}\approx0{,}312711$; $1-e^{-1/2}\approx0{,}393469$. Số hạng thêm: $3/(2\sqrt{8\cdot10^9})\approx1{,}68\cdot10^{-5}$, $4/(2\sqrt{8\cdot10^9})\approx2{,}24\cdot10^{-5}$; thay $n$ bằng $n-1$ đổi số hạng đầu không quá $10^{-10}$. So sánh phải dùng cận trên của bên nhỏ với cận dưới của bên lớn; so hai xấp xỉ $p(3)$, $p(4)$ không đủ để kết luận về $p_{FP}$. Mỗi khoảng rộng khoảng $3\cdot10^{-5}$, hai khoảng cách nhau khoảng $6{,}6\cdot10^{-3}$, nên so sánh không phụ thuộc phép xấp xỉ. Bốn hàm băm tốt hơn khớp Định lý 08.28: $4<k^*$. Kiểm tra Taylor của $e^{-3/8}$ ở `exercises.md`. Nguồn: `exercises.md` Bài tập 08.12.
- **Số đếm:** 38. **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 6.

#### `lec08-s07-09` — Bài tập 08.14: chia mảng bit

- **Mục đích:** so bộ lọc chia mảng với mảng chung.
- **Loại NT30:** so sánh: hình H19.
- **Nguồn:** `exercises.md` Bài tập 08.14 (MMDS bài 4.3.2, §4.3.4, tr. 141).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 08.14):** chia $n$ bit thành $k$ mảng con."
  - "Mỗi khóa băm một lần vào mỗi mảng con, theo mô hình phi tiêu."
  - "(a) Tính xác suất dương giả $p_{\parallel}$ theo $n$, $m$, $k$."
  - "(b) So sánh với $k$ hàm băm vào một mảng chung."

```
KHỞI TẠO: Bᵢ[0..n/k−1] ← 0 với mọi i
XÂY:      Bᵢ[hᵢ(v)] ← 1 với mọi v ∈ S, mọi i
KIỂM-TRA: cho qua y khi Bᵢ[hᵢ(y)] = 1 với mọi i   ▷ k phép băm, k phép đọc
```

- **Hình:** `chia-mang-bit-slide.svg` (H19); khẳng định của hình do dòng "Mỗi khóa băm một lần vào mỗi mảng con" chở (vòng 2). Trang đề có hình vẫn theo trần 60 của đề bài tập.
- **Ghi chú diễn giả:** giả sử $k$ chia hết $n$. Gợi ý: một mảng con có $n/k$ bit và nhận $m$ phi tiêu. Tên tiếng Anh: partitioned Bloom filter. Nguồn: MMDS bài 4.3.2, tr. 141.
- **Số đếm:** 48 (trần 60, trang đề). **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 6.

#### `lec08-s07-10` — Bài tập 08.14: chia mảng bit

- **Mục đích:** lời giải (a) chính xác, (b) qua hai hiệu ứng ngược chiều: mảng con dày bit 1 hơn, mảng chung có các phép đọc phụ thuộc nhau.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** `exercises.md` lời giải Bài tập 08.14.
- **Mặt trang:**
  - "**Lời giải:** mảng con độc lập:"
  - công thức hiển thị $p_{\parallel}=\bigl[1-(1-k/n)^m\bigr]^k$
  - "Bit còn 0:"
  - công thức hiển thị (Bernoulli) $\underbrace{(1-1/n)^{km}}_{(1)}\ge\underbrace{(1-k/n)^m}_{(2)};\quad n=8,\ m=2,\ k=2$
  - chú giải (`formula-legend`) "(1) chung: trùng ô, thưa hơn · (2) mảng con"
  - bảng `Cách | $q$ | $q^k$ | Dương giả`: chung, $n=8$ | $0{,}414$ | $0{,}1712$ | $0{,}1778$; chia, $n=8$ | $0{,}4375$ | $0{,}1914$ | $0{,}1914$; chung, lọc thư | $0{,}3935$ | $0{,}02397$ | $\le0{,}02400$; chia, lọc thư | $0{,}3935$ | $0{,}02397$ | $0{,}02397$
  - hình thức bảng (vòng 2, 3): chỉ ô $q$ màu `term-b` (NT32); ô dương giả của hàng chung, $n=8$ viền đậm
  - "**Kết luận:** $n=8$: chung tốt hơn; lọc thư: gần bằng."
- **Ghi chú diễn giả:** Vòng 3: với lọc thư, $m=10^9$, $k=4$, hiệu số mũ của hai cách là $mk(k-1)/(2n^2)\approx10^{-10}$, nên hai giá trị $q$ trùng tới chữ số thứ chín; mảng chung nằm trong khoảng $[0{,}02396;\ 0{,}02400]$ của `s07-08`. Hai hiệu ứng ở $n=8$: mảng chia dày bit 1 hơn (cột $q$), mảng chung đọc phụ thuộc ($0{,}1778>q^k$). Vòng 2: đọc bảng theo hàng: cột $q^k$ cho thấy mảng chia thua khoảng $0{,}020$ vì dày bit 1 hơn; cột dương giả của hàng chung cho thấy mảng chung mất khoảng $0{,}0066$ vì $k$ phép đọc phụ thuộc; lợi lớn hơn hại nên mảng chung tốt hơn ở $n=8$. Với lọc thư, $k=4$, hai cách lệch nhau không quá $2{,}24\cdot10^{-5}$. $0{,}1778=\mathbb E[(X/8)^2]$, cách tính như mảng 11 bit của mạch 4. (a) mảng con $n/k$ bit nhận $m$ phi tiêu, một bit cố định còn 0 với xác suất $(1-k/n)^m$; $k$ phép đọc rơi vào $k$ mảng con độc lập. (b) Bất đẳng thức Bernoulli cho $p_{\parallel}\ge q^k$, với $q=1-(1-1/n)^{km}$ là mật độ bit 1 kỳ vọng của mảng chung; $p_{FP}$ cũng $\ge q^k$, nên phải tính cả hai. Hai cách cùng $n$ bit, cùng $k$ phép băm và $k$ phép đọc; chỉ dương giả khác. Mảng tám bit: mảng chung tốt hơn. Mảng nhỏ: $\Pr[X=1..4]=8,392,2016,1680$ phần 4096, $\mathbb E[X^2]=46\,600/4096$, $p_{FP}=5825/32\,768$; $p_{\parallel}=(1-(3/4)^2)^2=49/256$. Lọc thư: $q^4\le p_{\parallel}<q^4+10^{-10}$ và $q^4\le p_{FP}\le q^4+4/(2\sqrt n)$, cả hai trong khoảng dài $2{,}24\cdot10^{-5}$. Nguồn: `exercises.md` Bài tập 08.14.
- **Số đếm:** 39. **note-topic-id:** `lec-08-topic-29`. **Mục tiêu:** 6.

## 7. Bản đồ mục tiêu (NT34)

| Mục tiêu (dòng trên `s01-03`) | Trang | Bài tập |
|---|---|---|
| 1. Đặc tả thuật toán dòng một lượt | `s01-06`, `s01-07`, `s01-08`, `s01-09` ▶, `s01-10`; câu tự kiểm tra 3 của `s06-05` (vòng 1) | 08.1 (ghi chú, về nhà); 08.10 (`s07-05`, `s07-06`); 08.11 (về nhà) |
| 2. Chứng minh mẫu theo khóa giữ trọn mỗi khóa | `s01-11`, `s01-12`, `s01-15`, `s02-01` … `s02-12` | 08.2 (`s02-12`); 08.3 (về nhà); 08.15 (`s07-01`, `s07-02`) |
| 3. Duy trì mẫu theo khóa dưới ngân sách | `s03-01` … `s03-07` | 08.5 (ghi chú, về nhà; không có bài giáo trình, dàn ý §9) |
| 4. Chứng minh xác suất có mặt của hồ chứa | `s03-08` … `s03-14` | 08.4 (`s03-14`); 08.9 (`s07-03`, `s07-04`); 08.10 (`s07-05`, `s07-06`); 08.8, 08.11, 08.16 (về nhà) |
| 5. Xây, kiểm tra bộ lọc Bloom; chứng minh không âm giả | `s01-13`, `s01-14`, `s01-15`, `s04-01` … `s04-08`, `s04-12` | 08.6 (`s04-12`; không có bài giáo trình, dàn ý §9) |
| 6. Tính dương giả, chọn số hàm băm và số bit | `s04-09`, `s04-10`, `s04-11`, `s05-01` … `s05-08` | 08.7 (`s05-08`); 08.12 (`s07-07`, `s07-08`); 08.14 (`s07-09`, `s07-10`); 08.13, 08.17, 08.18 (về nhà) |

Trang không phục vụ mục tiêu riêng: khung NT11 (`s01-01`, `s01-02`, `s01-04`, `s01-05`) và trang của Tổng kết (`s06-01` … `s06-06`, phục vụ cả sáu mục tiêu); không trang nội dung nào nằm ngoài bảng. Ánh xạ bài tập khớp bảng mục tiêu của `exercises.md` (08.8–08.18) và Bài tập 08.1–08.7 của ghi chú.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi trên mặt trang | Phương án sai và hiểu nhầm (ghi chú diễn giả) | Lời giải trên mặt trang |
|---|---|---|---|---|
| 1 | `s01-12` | mẫu có $r=1,3$, thiếu $r=4$: tỷ lệ lặp của An trên mẫu $1/2$, $1/3$ hay $0$ | $1/2$: coi mẫu nào có An cũng giữ tỷ lệ; $1/3$: chia cho số bộ thay cho số truy vấn phân biệt | fragment: $0$ |
| 2 | `s02-05` | $a=3$: An được giữ với $\omega\in\{3\}$, $\{0,1,2\}$ hay $\{3,4,5\}$ | $\{3\}$: quên ngưỡng nhận ba thùng; $\{0,1,2\}$: lẫn thùng với $\omega$ | `s02-06`: $\{3,4,5\}$, xác suất $3/10$ |
| 3 | `s03-04` ▶ | Chi đến với $\tau=6$: $\tau$ mới $6$, $4$ hay $3$ | $6$: quên HẠ-NGƯỠNG; $4$: đặt $\tau\leftarrow c$ | fragment cuối: $\tau=3$ |
| 4 | `s04-06` ▶ | 29 đọc bit 7, 2: loại, đúng hay dương giả | “loại”: khóa ngoài $S$ luôn bị loại; “đúng”: cho qua nghĩa là thuộc $S$ | fragment 4 (sau khóa 159, vòng 3): dương giả |
| 5 | `s05-06` ▶ | $p_0=0{,}0215$: $\beta=8$ đạt hay phải tăng | “đạt”: dùng $\beta^*\approx7{,}99$ với $k$ thực | fragment 5 (vòng 1: sau hàng vòng hai): tăng lên $\beta=9$ |
| 6 | `s06-04` | chọn khóa, cấu trúc, tham số cho ba yêu cầu; hàng 3 tính $\beta$, $k$, $n$ cho $m=10^6$, $p_0=0{,}05$ (vòng 1) | — (câu hỏi tổng hợp, kết quả cụ thể) | fragment từng ô |
| 7 | `s07-01`, `s07-03`, `s07-05`, `s07-07`, `s07-09` | "Câu hỏi (Bài tập 08.k):" | — | trang lời giải kế tiếp |

## 9. Số đã tính lại

- `materials/lec-08/code/check_practice.py` chạy bằng `/data/tqlong/lectures/.venv/bin/python -B` (2026-12-23): "Mọi phép kiểm của Bài 08 đều đạt."; phủ mọi số của ghi chú và của 08.16–08.18.
- Tệp `/tmp/claude-1000/s/763206321260/scratchpad/lec08/verify08.py` tính lại mọi số trên mặt trang và trong ghi chú diễn giả của storyboard; kết quả khớp:
  - $1/29$ (hai cách); $1{,}6\cdot10^9$ byte; $3\cdot10^8$ bộ mỗi tháng;
  - $\Pr[Y>2]=0{,}31744$ ($r=5$), $0{,}580$ ($r=7$); thay ô $920{,}53$, ghi $1\,020{,}53$, cận $1\,020{,}04$ và $1\,021{,}03$; $\Pr[U=10]=6{,}57\cdot10^{-11}$, $\Pr[U=0]=0{,}3469$;
  - $(7/8)^4=0{,}58618$, $q=0{,}41382$, kỳ vọng $3{,}31$; mảng 11 bit: $q=0{,}43553$, $q^2=0{,}18968$, $p(2)=0{,}17675$, $p_{FP}=0{,}19508$, $(5/11)^2=0{,}2066$; năm cặp băm $(5,2)$, $(7,0)$, $(9,7)$, $(3,5)$, $(7,2)$;
  - $\beta=8$: $p(1)=0{,}117503$ (cận trên $0{,}117509$), $p(2)=0{,}048929$ ($0{,}048941$), $p(6)=0{,}021577$ ($0{,}021611$), $p(5)=0{,}021679$, $p(10)=0{,}034191$, $k^*=5{,}5452$, $2^{-k^*}=0{,}021416$;
  - $\beta^*(0{,}01)=9{,}585$, $p(6),p(7)$ ở $\beta=10$: $0{,}008436$, $0{,}008194$, cận trên $0{,}008229$; $\beta^*(0{,}0215)=7{,}992$, $\beta=9$: $0{,}013272<0{,}013489$; $\beta^*(0{,}05)=6{,}235$, $\beta=7$: $p(4)=0{,}0359$, $p(5)=0{,}0347$; $\ln10/(\ln2)^2=4{,}79$; $(\ln2)^2=0{,}48045$; $\beta=4$: $k^*=2{,}77$, $p(2)=0{,}1548$, $p(3)=0{,}1469$, $p(6)=0{,}2198$; $p_0=0{,}1$: $p(3)$ ở $\beta=5$ là $0{,}0918$;
  - Bài tập 08.12: $p(3)=0{,}030579$, cận trên $0{,}030596$; $p(4)=0{,}023969$, cận trên $0{,}023991$; Bài tập 08.14: $5825/32\,768$, $q^2=0{,}171246$, $49/256$; Bài tập 08.9: $2/7$; Bài tập 08.10: $V=1,26,30$;
  - Tình huống 08.1: $2^{32}/30=1{,}43\cdot10^8$; Tình huống 08.2: $21\,577$ và $21\,611$.
  - Vòng 1 (tính lại bằng Python, 2026-12-23): $|W_5|$ theo $\omega=0..9$ là $2,1,1,4,3,3,4,4,1,2$, tổng 25, trung bình 2,5 (`s02-11`); sáu thứ tự băm của An, Bình, Chi với $G=3$: An có mặt 2/6, Bình và Chi 3/6 (`s03-07`); hồ chứa $s=2$, $r=5$: số lần ghi $2+2/3+2/4+2/5\approx3{,}57$, giữa $3{,}39$ và $3{,}83$ (`s03-13`); sáu phi tiêu vào 11 bit: $\Pr[X=2..6]=0{,}19\%$, $5{,}03\%$, $29{,}06\%$, $46{,}94\%$, $18{,}78\%$, $\mathbb E[(X/11)^2]=0{,}19508$ (H14); $\beta=8$, $k=2$: $0{,}048929\le p_{FP}\le0{,}048941 (cận thật $0{,}0489403$, làm tròn lên như Ví dụ 08.15)$ (`s04-11`); $\log_2100=6{,}644$, $1/\ln2=1{,}4427$, tích $9{,}585$ (`s05-04`); $1-e^{-k/8}$: $0{,}1175$ ($k=1$), $0{,}5$ ($k^*$), $0{,}7135$ ($k=10$) (H15); $g$ tại $\theta=0{,}8825$, $0{,}5$, $0{,}2865$: $0{,}268$, $0{,}480$, $0{,}422$ (H16); $m=10^6$, $p_0=0{,}05$: $\beta^*=6{,}235$, $\beta=7$, $k^*=4{,}852$, $p(4)=0{,}03590$, $p(5)=0{,}03466$, $n=7\cdot10^6$ bit (`s06-04`); Bài tập 08.9: tích nhận và sống sót của $x_3$ là $\tfrac13\cdot\tfrac34\cdot\tfrac45\cdot\tfrac56\cdot\tfrac67=\tfrac17$; Bài tập 08.14, $n=8$, $m=2$, $k=2$: chung $(7/8)^4\approx0{,}586$, $p=0{,}1778$; chia $0{,}5625$, $p_\parallel=0{,}1914$.
  - Vòng 2 (tính lại bằng Python, 2026-12-23): $\log_2100\approx6{,}644$, $1/\ln2\approx1{,}4427$, tích $9{,}585$ (`s05-04`); $9\ln2\approx6{,}238$, $p(6)=0{,}013272<p(7)=0{,}013489$ ở $\beta=9$ (`s05-06`); chuỗi $0{,}02142<0{,}0215<0{,}021577<0{,}021679$; $\mu_1=0$, $\mu_2=10$: $1/19$ (`s01-02`); $\omega=9$: Chi 0, Bình 3, An 6 (H5); An có mặt ở $\omega=3..7$, $\lvert W_5\rvert$ là 3–4 khi có An, 1–2 khi không (`s02-11`); $1\,020{,}5/10^6\approx0{,}1\%$ (`s03-13`); $p(1)$: $0{,}117503\le p_{FP}\le0{,}117509$, $p(2)$: $0{,}048929\le p_{FP}\le0{,}048941$ (giá trị thật của cận trên $0{,}0489403$, làm tròn lên) (`s04-11`); $3{,}3\cdot10^6/10^8\approx1/30$ (H17); Bài tập 08.14: $0{,}1914-0{,}1712\approx0{,}020$, $0{,}1778-0{,}1712\approx0{,}0066$; Bài tập 08.12: $0{,}03057-0{,}02400\approx6{,}6\cdot10^{-3}$, gấp khoảng 300 lần $2{,}2\cdot10^{-5}$; Bài tập 08.15: điểm $4,4,3$ có trung bình $3{,}67$; H14: $p_{FP}-q^2=0{,}19508-0{,}18968\approx0{,}0054=\operatorname{Var}X/121$, $\operatorname{Var}X\approx0{,}653$; H16 ($\beta=8$): $g=\ln\theta\ln(1-\theta)$ bằng $0{,}268$, $0{,}480$, $0{,}422$ ở $k=1,6,10$ (tại $k^*$: $g(1/2)=(\ln2)^2\approx0{,}4805$, $p\approx0{,}02142$), ứng với $p=e^{-\beta g}\approx0{,}1175$, $0{,}0216$, $0{,}0342$.
- Số trang sách của recitation: `sources/textbooks/mmds/ch4-mining-data-streams.pdf`, đầu trang chứa bài 4.2.1 là "138", chứa bài 4.3.1, 4.3.2 là "141"; BHK tr. 204 theo `exercises.md`.

## 10. Ngân sách và mật độ

**Thời gian (NT27, chỉ ở storyboard).** Mạch 1: 22 phút; mạch 2: 24; mạch 3: 28; mạch 4: 24; mạch 5: 14; mạch 6: 8; tổng 120. Recitation 60 phút. Trang tiêu đề mạch 0,5 phút lấy từ trang đầu mạch.

**Số đo bằng máy.** Bộ đếm mô phỏng `/tmp/claude-1000/s/763206321260/scratchpad/lec08/chk-sb-dem-08.py` (bản của `lec03/chk-sb-dem2.py`, đổi đường dẫn, tiền tố `lec08`, mạch recitation `s07`, thêm trần 50 cho tiêu đề "Tính đúng:" và "Ý tưởng chứng minh:" không có hình). Đếm chữ trong ngoặc kép của "Mặt trang" theo quy tắc `deck_lint.py` (token có chữ hay số ngoài KaTeX, cộng 1 mỗi `$…$`; ô bảng chỉ từ có chữ cái); không đếm nhãn hình vì mọi nhãn ≤ 5 âm tiết. Trần: 60 (tiêu đề khớp `CAP60_TITLE`, trang đề "Bài tập …" không có "Lời giải:"), 30 (có hình), 50 ("Tính đúng:", "Ý tưởng chứng minh:"), 40 (còn lại). Trang bìa và trang tiêu đề mạch không tính.

| Trang | Số đếm | Trần công cụ | Hình |
|---|---:|---:|---|
| `lec08-s01-02` | 37 | 40 | — |
| `lec08-s01-03` | 54 | 60 | — |
| `lec08-s01-04` | 53 | 60 | — |
| `lec08-s01-05` | 30 | 40 | — |
| `lec08-s01-06` | 30 | 40 | — |
| `lec08-s01-07` | 29 | 30 | có |
| `lec08-s01-08` | 30 | 40 | — |
| `lec08-s01-09` | 30 | 40 | — |
| `lec08-s01-10` | 40 | 40 | — |
| `lec08-s01-11` | 30 | 30 | có |
| `lec08-s01-12` | 40 | 40 | — |
| `lec08-s01-13` | 29 | 30 | có |
| `lec08-s01-14` | 30 | 40 | — |
| `lec08-s01-15` | 39 | 40 | — |
| `lec08-s02-01` | 19 | 30 | có |
| `lec08-s02-02` | 40 | 40 | — |
| `lec08-s02-03` | 30 | 40 | — |
| `lec08-s02-04` | 30 | 40 | — |
| `lec08-s02-05` | 28 | 40 | — |
| `lec08-s02-06` | 30 | 30 | có |
| `lec08-s02-07` | 21 | 40 | — |
| `lec08-s02-08` | 28 | 40 | — |
| `lec08-s02-09` | 30 | 40 | — |
| `lec08-s02-10` | 49 | 50 | — |
| `lec08-s02-11` | 39 | 40 | — |
| `lec08-s02-12` | 30 | 40 | — |
| `lec08-s03-01` | 23 | 30 | có |
| `lec08-s03-02` | 27 | 30 | có |
| `lec08-s03-03` | 14 | 40 | — |
| `lec08-s03-04` | 26 | 30 | có |
| `lec08-s03-05` | 50 | 50 | — |
| `lec08-s03-06` | 40 | 40 | — |
| `lec08-s03-07` | 40 | 40 | — |
| `lec08-s03-08` | 30 | 30 | có |
| `lec08-s03-09` | 25 | 30 | có |
| `lec08-s03-10` | 26 | 40 | — |
| `lec08-s03-11` | 39 | 40 | — |
| `lec08-s03-12` | 50 | 50 | — |
| `lec08-s03-13` | 30 | 40 | — |
| `lec08-s03-14` | 37 | 40 | — |
| `lec08-s04-01` | 29 | 30 | có |
| `lec08-s04-02` | 26 | 40 | — |
| `lec08-s04-03` | 30 | 30 | có |
| `lec08-s04-04` | 30 | 40 | — |
| `lec08-s04-05` | 29 | 30 | có |
| `lec08-s04-06` | 29 | 30 | có |
| `lec08-s04-07` | 30 | 40 | — |
| `lec08-s04-08` | 48 | 50 | — |
| `lec08-s04-09` | 29 | 30 | có |
| `lec08-s04-10` | 30 | 30 | có |
| `lec08-s04-11` | 50 | 50 | — |
| `lec08-s04-12` | 40 | 40 | — |
| `lec08-s05-01` | 24 | 30 | có |
| `lec08-s05-02` | 40 | 40 | — |
| `lec08-s05-03` | 29 | 30 | có |
| `lec08-s05-04` | 40 | 40 | — |
| `lec08-s05-05` | 40 | 40 | — |
| `lec08-s05-06` | 40 | 40 | — |
| `lec08-s05-07` | 50 | 50 | — |
| `lec08-s05-08` | 39 | 40 | — |
| `lec08-s06-01` | 30 | 30 | có |
| `lec08-s06-02` | 60 | 60 | — |
| `lec08-s06-03` | 59 | 60 | — |
| `lec08-s06-04` | 55 | 60 | — |
| `lec08-s06-05` | 39 | 40 | — |
| `lec08-s06-06` | 55 | 60 | — |
| `lec08-s07-01` | 60 | 60 | có |
| `lec08-s07-02` | 37 | 40 | — |
| `lec08-s07-03` | 30 | 60 | — |
| `lec08-s07-04` | 39 | 40 | — |
| `lec08-s07-05` | 42 | 60 | — |
| `lec08-s07-06` | 38 | 40 | — |
| `lec08-s07-07` | 24 | 60 | — |
| `lec08-s07-08` | 38 | 40 | — |
| `lec08-s07-09` | 48 | 60 | có |
| `lec08-s07-10` | 39 | 40 | — |

**Kết quả (2026-12-23, sau vòng 2):** 76 trang được đếm (66 phần giảng, 10 recitation). Trung vị phần giảng 30, trung vị cả deck 30 (≤ 30). Số trang vượt trần (trần 50 cho "Tính đúng:", "Ý tưởng chứng minh:" không hình): 0. Trang ≤ 30: 39 trên 76. Sáu trang tính đúng hay ý tưởng chứng minh có số đếm 48–50 (ngoại lệ `SYLL40`, mục 11). Nhãn hình không vào bộ đếm; mọi nhãn hình giữ ≤ 5 âm tiết nên không cộng thêm (NT17). Bộ đếm là cận dưới gần đúng của số `deck_lint.py` sẽ đo (không thấy chữ do người viết thêm); người viết deck đo lại và ghi vào `review-log.md`.

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do | Căn cứ |
|---|---|---|---|
| `STRUCT` | `lec08-s01-01` | mã trang bìa theo quy ước `lec08-s01-01` thay cho mã bìa của mẫu | ngoại lệ học phần đã chấp nhận (`NGUYEN-TAC-HOC-PHAN.md` §5) |
| `STRUCT` | toàn deck | mạch cuối là recitation, không phải "Tổng kết"; trang cuối là trang lời giải Bài tập 08.14, không phải "Tài liệu tham khảo" | NT-DSFA-10, ngoại lệ đã chấp nhận |
| `STRUCT` | toàn deck | 7 mạch ngoài (mở đầu, bốn mạch nội dung, Tổng kết, recitation) | ngoại lệ số mạch đã chấp nhận; CLAUDE.md học phần cho 5–7 mạch |
| `STRUCT` | trang có `style=""` tĩnh nếu người viết cần | chỉ khi không có lớp CSS sẵn | ngoại lệ đã chấp nhận |
| `NOTECOPY` | `s01-04`, `s02-00`, `s03-00`, `s04-00`, `s05-00` | tên mạch trùng nguyên văn tên mục `##` của ghi chú (NT2, NT10 yêu cầu trùng) | NT10 |
| `NOTECOPY` | `s07-01`, `s07-03`, `s07-05`, `s07-07`, `s07-09` | đề bài dịch từ sách, trùng câu đề của `exercises.md` | BT-DSFA-11; trang đề recitation |
| `NOTECOPY` | `s01-05`, `s01-07` | "mỗi bản ghi chỉ được đọc một lần" là nguyên văn câu hỏi trung tâm của ghi chú; `s01-07` mở bằng số và tên Định nghĩa 08.1 | NT11: trang "Vấn đề trung tâm" nêu đúng câu hỏi trung tâm của ghi chú (vòng 2: `s01-05` viết lại, bộ kiểm không còn báo; dòng giữ cho người viết deck đo lại) |
| `SYLL40` | `s02-10` (49), `s03-05` (50), `s03-12` (50), `s04-08` (48), `s04-11` (50), `s05-07` (50); bảng Tổng kết `s06-02` (60), `s06-03` (60), `s06-04` (55) có trần 60 (số sau vòng 2) | trang "Tính đúng: …" hay "Ý tưởng chứng minh: …" không hình, trần 50; `deck_lint.py` chỉ biết trần 40 | NT-DSFA-16 c |
| `STRUCT` | `s01-06`, `s01-12`, `s01-14`, `s01-15`, `s06-04` | fragment ngoài trang chạy tay (mạch mở đầu và Tổng kết; `s01-06`, `s01-14`, `s01-15` hiện ô theo hàng, vòng 2, 3) (lời giải câu hỏi của mạch mở đầu; năm bước lời giải câu hỏi tổng hợp của Tổng kết, vòng 1); `courses.json` đặt `"fragments": "handrun-only"` | NT-DSFA-16 c |
| `LABEL` | trang có "**Câu hỏi (Bài tập 08.k):**" (`s02-12`, `s03-14`, `s04-12`, `s05-08`, `s07-01`, `s07-03`, `s07-05`, `s07-07`, `s07-09`) | nhãn "Câu hỏi" kèm số hiệu bài (NT24), như recitation Bài 13 | NT24; tiền lệ Bài 13 |
| `NOTES150` | `s02-10`, `s03-05`, `s03-12`, `s04-08`, `s04-11`, `s05-07` và trang lời giải recitation | ghi chú diễn giả của chứng minh, lời giải tới khoảng 250 âm tiết | ngoại lệ đã chấp nhận (NT22, CLAUDE.md học phần) |
| `INLINEREL`, `PARA2`, `STRANDFIG`, `DUPNOTE`, `LABEL` (ngoài hàng trên), `CELL6` | — | không dự kiến: công thức có hai quan hệ trở lên đã đưa ra dòng hiển thị (`s02-10`, `s03-05`, `s04-11`); mọi dòng "Câu hỏi:" hai câu nằm trong một hộp; mạch 1–6 và recitation đều có hình; ghi chú diễn giả không lặp câu mặt trang; bước của chứng minh là tên in nghiêng, không nhãn đậm ngoài danh sách; ô "Yêu cầu" của `s06-04` ≤ 6 chữ | — |

Trang "Câu hỏi:" có hai câu (`s01-12`, `s02-12`, `s03-04`, `s03-14`, `s04-12`, `s05-08`, `s07-01`) đặt dòng câu hỏi trong đúng một hộp (lớp hộp sẵn của học phần), để không phạm `PARA2`; đề dài hơn 20 chữ tách hai đoạn `<p>` trong hộp (`s02-12`, `s03-14`, `s04-12`).

## 12. Chỗ lệch kế hoạch và nguồn

### 12.1 Lệch dàn ý §4.2 và §11.3

| Dàn ý | Storyboard | Lý do |
|---|---|---|
| Mạch 1: 12 trang | 15 | NT-DSFA-14 bước 1–3 cho hai bài toán ở mạch mở đầu: thêm listing và chạy tay GIÁ-TRỊ-LỚN-NHẤT (`s01-08`, `s01-09`, Thuật toán 08.2 của ghi chú); cổng 2026-12-23 tách Ví dụ 08.4 khỏi trang bài toán lọc (`s01-14`) |
| Mạch 2: 15 trang | 13 | bài toán, ví dụ, ứng dụng đã ở mạch 1; gộp cài đặt vào một trang |
| Mạch 4: 14 trang | 13 | gộp cài đặt và chi phí (`s04-07`) |
| Mạch 6: 5 trang | 7 | bài học rà soát Bài 02–04: thêm bảng so sánh P4 riêng và câu hỏi tổng hợp có lời giải |
| Recitation 12 trang (§4.2) | 11 | theo §11.3 và bản giao việc: trang tiêu đề + 5 × 2 |
| Tên mạch 2–5 trong §4.2 ("Lấy mẫu theo khóa", "Ngưỡng giảm dần và lấy mẫu hồ chứa", "Bộ lọc Bloom") | tên mục `##` của ghi chú | NT10: tên mạch trùng tên mục của ghi chú đã công bố |
| Luận đề "… để dòng vừa bộ nhớ." | "… để trạng thái vừa bộ nhớ." | dòng không cần vừa bộ nhớ; trạng thái là thứ được giữ (mạch 1). 18 âm tiết. Giữ một câu có hai lựa chọn nối bằng "và": hai lựa chọn cùng phục vụ một ý (trạng thái vừa bộ nhớ), mỗi lựa chọn là lời đáp của một bài toán; tách thành câu một vế sẽ bỏ mất một trong hai bài toán (NT11, cổng 2026-12-23) |
| Mục tiêu dạng ngắn §6.1 (dòng 2, 4, 5, 6) | giữ đủ động từ của ghi chú | dòng 2 dàn ý chỉ "chứng minh tính đúng"; ghi chú gồm cả độ lệch của lấy mẫu từng bộ |
| Ứng dụng U1 ClickHouse, U4 PostgreSQL `ANALYZE`, U8 PostgreSQL `bloom` | không dùng | ghi chú công bố không dẫn (P1, P8); bảng `s01-15` chỉ dùng bốn hệ thống của ghi chú cùng máy tìm kiếm của MMDS |
| Câu hỏi mạch 1 trong dàn ý (cửa sổ 4 số) | đầu ra đúng trên năm bộ (`s01-12`) | đi thẳng vào bài toán chính của bài; cửa sổ chỉ ở ghi chú diễn giả `s01-10` |
| Câu hỏi tổng hợp của Tổng kết lấy từ `exercises.md` (NT-DSFA-10) | câu hỏi ôn cuối chương 1 và 4 của ghi chú (`s06-04`), tiêu đề "Tổng kết: …" | câu hỏi ôn 1 là bài tổng hợp duy nhất phủ cả hai bài toán, câu 4 cho hàng tính tay có các bước (vòng 1, A6); tiêu đề và trần 60 theo tiền lệ Bài 13 `lec13-s06-04`; bài của `exercises.md` đã ở recitation |
| Recitation 08.10 trước 08.9 (§11.3) | 08.9 (`s07-03`, `s07-04`) trước 08.10 (`s07-05`, `s07-06`) | vòng 1, mạch 7 mục 3.1: theo thứ tự mục của ghi chú, hồ chứa một ô trước hồ chứa có trọng số; 08.10 dùng lại HỒ-CHỨA một ô |
| Hai bảng NT15 và P4 riêng (`s06-01`, `s06-02`) | mỗi bảng một bài toán, cột gộp cả hai bảng (`s06-02` lấy mẫu, `s06-03` lọc); "Vấn đề trung tâm" lên `s06-01` | vòng 1, mạch 6 A1, A4, A5: hai bảng chồng nhau mà thiếu cơ chế; nay mỗi hàng kể đủ một thuật toán: giữ khi nào, bảo đảm, giả thiết không được bỏ, chi phí |
| Hình H14 bỏ ở cổng | làm lại ở `s04-10` với nội dung khác: đường cong lồi và phân bố của $X$ | vòng 1, mạch 4: dòng thay số không cho biết vì sao $p_{FP}\ge q^k$; hình chở lý do, trang vẫn ≤ 30 |
| `s04-02` định nghĩa Bloom, `s04-03` dương giả và âm giả | đổi chỗ: tên hai loại lỗi trước định nghĩa | vòng 1, toàn bài mục 3 và mạch 4: tên lỗi thuộc bước bài toán, đứng trước ý tưởng |
| Ví dụ 08.4 cùng trang bài toán lọc | trang riêng `s01-14` | cổng 2026-12-23: khẳng định của hình H3 phải lên mặt trang (NT25), trang gộp vượt trần 30 |
| NT-DSFA-14: bài tập cuối mỗi mạch | mạch 1 không có bài tập cuối mạch | mạch mở đầu chỉ đặt hai bài toán và mô hình dòng; Bài tập 08.1 để về nhà (vòng 2, toàn bài mục 4) |
| H5 trong ghi chú (`note-thung-va-nguong.svg`, $\omega=3$) | H5 của deck vẽ với $\omega=9$ | vòng 2, mạch 2: hình $\omega=3$ lộ đáp án của lần chạy `s02-08`; cột $\omega=9$ có trong bảng của ghi chú |
| NT-DSFA-14: cài đặt (bước 7) rồi đánh giá (bước 8) | mạch 4: chi phí trên `s04-07` (cùng trang cài đặt) đứng trước tính đúng `s04-08` | theo thứ tự §4.3–§4.4 của ghi chú; đổi chỗ hai trang thì tính đúng đứng trước cài đặt (vòng 3, toàn bài mục 6) |
| NT-DSFA-14: tên hai loại lỗi thuộc bước bài toán (mạch 1) | tên "dương giả", "âm giả" ở `s04-02`, sau ví dụ lọc thư `s01-14` | dời tên lên `s01-14` (phương án A) là đổi nội dung giữa hai mạch; chờ tác giả (mục 22) |
| Mạch 1 gieo cả hai câu hỏi của mạch 3 | câu hỏi theo từng bộ chỉ gieo qua hàng Dropwizard của `s01-15` | vòng 3: thêm trang bài toán riêng ở mạch 1 vượt 72 trang |

### 12.2 Nguồn ngoài ghi chú

Không thêm nội dung ngoài ghi chú. Số trang sách lấy từ bản PDF MMDS Chương 4 trong `sources/`; câu "mở ngày 23/12/2026" của tài liệu hệ thống lấy từ ghi chú.

## 13. Đề xuất sửa ghi chú (NT3; không sửa ở bước này)

| Vị trí | Vấn đề | Đề xuất |
|---|---|---|
| §1.4, đoạn "Ứng dụng." của OpenTelemetry | tài liệu OpenTelemetry đánh dấu `TraceIdRatioBased` là cũ (dàn ý Q5) | tác giả quyết giữ một câu nêu trạng thái hay giữ nguyên; deck chỉ nêu vai của khóa |
| Hướng dẫn đọc thêm | không ghi số trang MMDS của bài 4.2.1 (tr. 138), 4.3.1–4.3.2 (tr. 141) | thêm số trang vào `exercises.md` nếu tác giả muốn khớp ghi chú diễn giả |

| `exercises.md` Bài tập 08.14 | ký hiệu $p_{\text{chia}}$ đặt chữ trong KaTeX; deck dùng $p_{\parallel}$ (NT26) | tác giả quyết đổi tệp bài tập sang $p_{\parallel}$ để deck và tệp bài tập cùng ký hiệu, hay giữ hai ký hiệu |

| §4.3 (cài đặt bộ lọc Bloom) | vòng 1, mạch 4 đề xuất nêu trên `s04-07` chi phí trung bình của kiểm tra và việc nén mảng 8 bit mỗi byte; ghi chú không có hai ý này | tác giả quyết thêm vào ghi chú một câu về chi phí kiểm tra khi khóa ngoài $S$ (dừng ở bit 0 đầu tiên, kỳ vọng $\le1/(1-q)$ phép đọc) và một câu về nén bit; deck chỉ nêu tốt nhất, xấu nhất |
| Thuật toán 08.32 (Dừng) | vòng 1, mạch 5: vòng lặp ĐỊNH-CỠ-BLOOM dừng chậm nhất ở $\lceil\beta^*\rceil+2$; ghi chú chưa viết hệ quả này | tác giả quyết thêm một câu vào mục "Dừng"; deck giữ số vòng $\beta-\lceil\beta^*\rceil+1$ |

Không thấy lỗi toán trong ghi chú; mọi số khớp mục 9.

## 14. Điểm chờ điều phối viên hay tác giả

1. Recitation 11 trang (bản giao việc, §11.3) thay cho 12 (§4.2 dàn ý): đề nghị sửa §4.2.
2. Hình cũ của deck cũ không còn trang nào dùng (`bai-toan-cam-bien.svg`, `bam-theo-nguoi-dung.svg`, `bang-theo-nguoi-dung.svg`, `bloom-11bit-mang.svg`, `bloom-11bit-mini.svg`, `bloom-11bit-them.svg`, `bloom-pipeline.svg`, `cau-truc-chuong.svg`, `cay-hai-bo-do-thi.svg`, `hai-dong-ba-cau-hoi.svg`, `mau-truy-van-tuc-thoi.svg`, `mo-hinh-dong.svg`, `ngan-va-nguong.svg`, `reservoir-mini.svg`, `reservoir-trace.svg`, `trang-thai-cap-nhat.svg`): giữ hay xóa ở commit deck. Hình của ghi chú và của `exercises.md` giữ nguyên.
3. `s03-03`: dòng listing dài nhất 56 ký tự; người viết deck kiểm tràn ngang ở 1280 px và 390 px.
4. Sau vòng 1, trung vị deck và phần giảng do bộ đếm mô phỏng đều là 30, đúng trần 30; 39 trên 76 trang ≤ 30. Người viết deck không thêm chữ ngoài mặt trang đã ghi, đo lại bằng `deck_lint.py` và báo nếu trung vị thật vượt 30. Các trang 34–37 có thể rút thêm nếu cần: `s01-06`, `s05-04`, `s05-06`.
5. M3 và M5 không có bài giáo trình (dàn ý §9); trên deck chúng dựa vào Bài tập 08.5 (về nhà) và 08.6 (`s04-12`).
6. Trang `s05-03` (ý tưởng chứng minh có hình) chịu trần 30 của công cụ, không phải 50.
7. Phần giảng 72 trang, đúng trần 72 của NT-DSFA-16 a, sau khi tách `s01-14` theo cổng.

## 15. Nhật ký

| Ngày | Việc | Người |
|---|---|---|
| 2026-12-23 | Ghi đè storyboard cũ; dựng lại theo NT-DSFA-14, NT-DSFA-16, mẫu Bài 13; 71 + 11 trang; đo mật độ bằng bộ đếm mô phỏng; tính lại số bằng `check_practice.py` và `verify08.py` | tác tử viết storyboard (Opus 5.5, `high`) |
| 2026-12-23 | Sửa theo cổng storyboard (`cong-storyboard.md`, 0/6/13/9): mọi điểm nghiêm trọng, trung bình, nhẹ; tách `s01-14` (72 + 11 trang); thêm H20, H21, bỏ H14; đo lại: 0 vượt trần, trung vị phần giảng 29, cả deck 30; mục 16 "Phản hồi cổng" | tác tử viết storyboard (Opus 5.5, `high`) |
| 2026-12-23 | Sửa theo vòng 1 (tám báo cáo `nhan-xet-claude-storyboard-*-vong1.md`, bản phân loại của điều phối viên): mạch 6 theo A1–A8, mạch 7 đổi thứ tự 08.9 trước 08.10 và lời giải trực quan, mạch 1–5 sửa mọi chỗ "không rút ra được từ trang chiếu"; đổi chỗ `s04-02`, `s04-03`; H14 làm lại, H8, H10, H17, H19, H20 vẽ lại; vẫn 72 + 11 trang, 0 vượt trần, trung vị phần giảng 30, cả deck 30; mục 17 "Phản hồi vòng 1", mục 18 "Đề xuất vòng 1 chưa làm" | tác tử viết storyboard (Opus 5.5, `high`) |
| 2026-12-23 | Sửa theo vòng 2 (tám báo cáo `nhan-xet-claude-storyboard-*-vong2.md`, `phan-loai-sb-v2.md`): mạch 6 B1–B4, B6; mạch 5, 4, 1, 2, 3, 7 mọi chỗ "không rút ra được"; toàn bài 3–10 và mục 6; đo lại: 72 + 11 trang, 0 vượt trần, trung vị 30/30; theo lệnh tiếp của điều phối viên: fragment ở `s01-06`, `s01-14` (đổi chỗ `s04-07`, `s04-08` đã làm rồi hoàn lại); mục 19 "Phản hồi vòng 2", mục 20 "Đề xuất vòng 2 chưa làm" | người viết storyboard |
| 2026-12-23 | Sửa theo vòng 3, vòng cuối (tám báo cáo `nhan-xet-claude-storyboard-*-vong3.md`, `phan-loai-sb-v3.md`): mọi chỗ "không rút ra được", nhãn hình (H4, H7, H8, H11, H12, H14, H15 về ≤ 7), khẳng định của hình, trực quan hóa mạch 6 và mạch 5; không đổi cấu trúc; đo lại: 72 + 11 trang, 0 vượt trần, trung vị 30/30, 39 trên 76 trang ≤ 30; mục 21 "Phản hồi vòng 3", mục 22 "Đề xuất cho tác giả"; storyboard chốt | tác tử viết storyboard (Opus 5.5, `high`) |

## 16. Phản hồi cổng (2026-12-23)

Cổng `cong-storyboard.md` (0 chặn bàn giao, 6 nghiêm trọng, 13 trung bình, 9 nhẹ). Mọi điểm được nhận; cột "Việc" nêu chỗ sửa. Đo lại bằng `chk-sb-dem-08.py`: 0 trang vượt trần, trung vị phần giảng 29, cả deck 30.

| Mức | Phát hiện | Quyết định | Việc |
|---|---|---|---|
| nghiêm trọng | khẳng định của hình không trên mặt trang (`s01-11`, `s01-13`, `s02-06`, `s03-04`) | chấp nhận | `s01-11`, `s01-13`: khẳng định thành tiêu đề (NT16); `s02-06`: dòng "Trực quan." ngay dưới hình là khẳng định của H5; `s03-04`: dòng khẳng định dưới hình, hai dòng vết chuyển vào nhãn lớp. Bốn trang 30, 24, 23, 25 (trần 30). Mục 5 ghi khẳng định đúng như mặt trang |
| nghiêm trọng | `s02-02` thiếu giả thiết Mệnh đề 08.6 | chấp nhận | thêm $\mu_2>0$, "không truy vấn nào quá hai lần", nghĩa của $\mu_1$, $\mu_2$; bỏ câu "chỉ để công thức gọn"; 39 (trần 40) |
| nghiêm trọng | `s04-10` gán "ngặt khi $k\ge2$" cho Mệnh đề 08.27 | chấp nhận | mặt trang: giả thiết, $p(k)$, $q=p_{FP}$ khi $k=1$, ba mức không ngặt; kết quả ngặt của Bose và cộng sự (2008) với $k\ge2$, $m\ge1$, $n\ge2$ chỉ ở ghi chú diễn giả, ghi rõ không thuộc mệnh đề; nhãn (2) "$k$ bit theo $q$"; bỏ H14, trang trần 40, 39 |
| nghiêm trọng | `s06-01` ghi "$k$ nguyên" cho $k^*$ | chấp nhận | hàng "số hàm băm \| xấp xỉ chuẩn $p(k)$, $k$ thực \| $k^*=\beta\ln2$, $p(k^*)=2^{-k^*}$"; $k$ nguyên và CHỌN-K ở ghi chú diễn giả; 56 (trần 60) |
| nghiêm trọng | `s04-02` không hình, 38 | chấp nhận | thêm H20 (`bloom-dinh-nghia-slide.svg`), quy tắc loại/cho qua thành nhãn hình, tiêu đề bỏ khuôn "Từ … đến …"; 28 (trần 30) |
| nghiêm trọng | NOTECOPY `s01-07`, `s01-05` | chấp nhận | `s01-07`: "Phần tử đã qua không đọc lại được." (7 từ); `s01-05`: giữ câu hỏi trung tâm, ngoại lệ ở mục 11 |
| trung bình | dòng dẫn sáu trang tiêu đề mạch cùng khuôn "Sau mạch này, bạn …"; keys có công thức | chấp nhận | sáu câu trần thuật nêu ý cốt lõi, sáu khuôn khác nhau, 17–24 âm tiết, không "bạn"; keys chỉ cụm danh từ bằng chữ |
| trung bình | nhãn ngoài danh sách; `s04-11`, `s05-03` không đánh số | chấp nhận | bước đánh số, tên in nghiêng ở `s02-10`, `s03-05`, `s04-08`, `s04-11` (4 bước), `s05-03` (4 bước), `s05-07`; "Điều kiện dừng" có $\beta\ge2$; "Kiểm tra lại." in nghiêng ở `s07-04`, `s07-06`, `s07-08` |
| trung bình | mâu thuẫn mục 2 và mục 11 về `SYLL40`; fragment `s01-12`, `s06-04` | chấp nhận | sửa câu mục 2; mục 11 thêm `SYLL40` (sáu trang 44–49) và `STRUCT` (hai trang), cùng `LABEL` cho "Câu hỏi (Bài tập 08.k):" theo tiền lệ Bài 13 |
| trung bình | chữ tiếng Việt trong KaTeX | chấp nhận | `s02-05`: họ hàm băm viết bằng chữ HTML, được đếm; `s02-08`: chỉ "$h=h_3$.", giá trị ở cột bảng; `s03-13`: cận bằng `aligned` với $\le$; $p_{\parallel}$ thay $p_{\text{chia}}$ (định nghĩa trong đề `s07-09`; đề xuất cho `exercises.md` ở mục 13); ghi chú diễn giả `s02-04` viết $h$(An) |
| trung bình | NT9: ký hiệu không có nghĩa trên mặt trang | chấp nhận | $\mu_1$, $\mu_2$ trên `s01-02`, `s02-02`; $X$ trên `s04-09`; "Đặt $\beta=n/m$" ở `s05-01`; bỏ $\varphi$ ở `s05-03`; $U$ trong đề `s03-14` |
| trung bình | NT31 không khớp mục 4 (`s02-11`, `s02-10`, `s04-09`, `s04-10`, `s05-04`) | chấp nhận | `s02-11`: chú giải, dòng thay số năm bộ, "Trực quan."; `s02-10`: dòng thay số và "Trực quan."; `s04-09`: mảng 11 bit ($n=11$, $km=6$), H13 vẽ lại theo mảng này, Ví dụ 08.14 xuống ghi chú diễn giả; `s05-04`: mỗi ký hiệu một dòng; mục 4 đồng bộ |
| trung bình | `s02-04` có ví dụ tính thứ hai của mạch | chấp nhận | bảng vết thay bằng bảng trạng thái ba hàng (một hàng mỗi người) và dòng cỡ bảng |
| trung bình | `s06-06` thiếu đánh dấu bài trên lớp, liên kết, dòng sang Bài 09 | chấp nhận | dòng "Về nhà: …" (các bài khác đã làm trên lớp, liệt kê ở ghi chú diễn giả), liên kết cố định "Ghi chú bài giảng · Bài tập", dòng Bài 09; danh mục rút gọn; 55 (trần 60) |
| trung bình | "Hướng dẫn chấm", thời lượng, câu quy trình trong ghi chú diễn giả | chấp nhận | bỏ ở mười trang, bỏ thời lượng `s07-00`, câu quy trình `s07-03`, `s07-05`, câu cho người viết `s06-06`, "nêu khi giảng" `s01-15`, "Lời giải ở trang sau." `s02-05`; mục 2 ghi quy định |
| trung bình | trang bài tập cuối mạch thiếu số hiệu, cắt đề | chấp nhận | "Câu hỏi (Bài tập 08.k):" và đủ các câu ở `s02-12`, `s03-14`, `s04-12`, `s05-08`; câu không giải trên mặt trang có lời giải ở ghi chú diễn giả |
| trung bình | `s01-11`, `s01-13` thiếu giới hạn tài nguyên | chấp nhận | `s01-11`: dòng "Mô hình:"; `s01-13`: giới hạn thành nhãn hình H3 ("bộ nhớ: 1 GB", "chỉ khi cho qua"); Ví dụ 08.4 tách sang `s01-14`, phần giảng 72 trang |
| trung bình | `s03-02` không hình | chấp nhận | thêm H21 (`ha-nguong-slide.svg`), xóa dòng quy tắc mà hình chở; 28 (trần 30) |
| trung bình | NT32: `\tA` ở `s02-10`, `s02-11`; `\tD` ở dòng thay số `s03-12`, `s03-13` | chấp nhận | bỏ `\tA` ở hai trang; `\tD{2}`, `\tD{100}` ở dòng thay số; `\tA\tau` ở `s03-02` nhờ hình H21; bỏ màu ở `s04-10` |
| nhẹ | cột tiếng Anh mục 3 khác mục 6 | chấp nhận | mục 3 ghi: mặt trang chỉ mang tên tiếng Anh mà ghi chú dùng; tên còn lại ở ghi chú diễn giả |
| nhẹ | `s03-04` thứ tự fragment, danh sách tệp | chấp nhận | bốn lượt, bốn tệp `-run-0..3`; mục 5 H7 khớp |
| nhẹ | `s06-04` nguồn câu hỏi, `CELL6` | chấp nhận | lý do ở mục 12.1 (tiền lệ Bài 13); ô "Yêu cầu" ≤ 6 chữ, "kho cố định" lên dòng câu hỏi |
| nhẹ | `s01-02`, `s06-01`, `s06-06` sát trần | chấp nhận | 38, 56, 55 |
| nhẹ | `s01-03` dòng 2, 5 | chấp nhận | "Chứng minh mẫu theo khóa giữ trọn mỗi khóa" (10); "Xây, kiểm tra bộ lọc Bloom; chứng minh không âm giả" (11); mục 7 đồng bộ |
| nhẹ | `s01-01` số âm tiết, hai ý | chấp nhận một phần | sửa thành 18 âm tiết; giữ câu, lý do ở mục 12.1 (hai lựa chọn cùng phục vụ một ý, mỗi lựa chọn là lời đáp của một bài toán) |
| nhẹ | `s01-13` đầu ra mạnh hơn ghi chú | chấp nhận | "cho qua càng ít $y\notin S$ càng tốt" |
| nhẹ | NT13 câu hỏi trọng tâm của mạch | chấp nhận | mục 1 thêm câu hỏi trọng tâm và trang trả lời; trang cuối mạch là bài tập theo NT-DSFA-14 bước 10 |
| nhẹ | `s05-07` thiếu $\beta\ge2$ | chấp nhận | thêm vào bước "Điều kiện dừng" |
| nhẹ | `s04-11` câu "hai chấm" tóm ý | chấp nhận | "Hai cận cách nhau khoảng $3\cdot10^{-5}$, nên $p(k)$ đủ để định cỡ." (số $3\cdot10^{-5}$ là của $k=6$; từ vòng 1 trang dùng $k=2$, câu kết nay là "Hai cận cách nhau $k/(2\sqrt n)\approx1{,}1\cdot10^{-5}$…") |

## 17. Phản hồi vòng 1 (2026-12-23)

Nguồn: tám báo cáo `nhan-xet-claude-storyboard-{toan-bai,mach1..7}-2026-12-23-vong1.md` và bản phân loại của điều phối viên. Ràng buộc giữ nguyên: 72 + 11 trang; 0 trang vượt trần; trung vị phần giảng 30, cả deck 30 (bộ đếm mô phỏng, mục 10). "Làm" nghĩa là đã sửa mặt trang, hình hay ghi chú diễn giả của trang nêu; "không làm" kèm lý do, mục nào cần tác giả thì có ở mục 18.

### 17.1 Mạch 6 (Tổng kết)

| Đề xuất | Làm? | Chỗ sửa hoặc lý do |
|---|---|---|
| A1 thứ tự mới, không đổi số trang | làm | `s06-01` Vấn đề trung tâm, `s06-02` bảng lấy mẫu, `s06-03` bảng lọc, `s06-04` câu hỏi tổng hợp, `s06-05` tự kiểm tra, `s06-06` tài liệu |
| A2 lead, keys | làm | lead "giữ gì: trọn khóa, từng bộ hay chỉ bit"; keys theo năm cấu trúc |
| A3 vấn đề trung tâm có câu hỏi, hệ quả thực tế, vẽ lại H17 | làm | câu hỏi, hai dòng trả lời có cấu trúc và tham số, khẳng định "nhỏ hơn dữ liệu ít nhất 20 lần"; H17 hai cột, bảy nhãn |
| A4 bảng lấy mẫu, mỗi hàng kể đủ một thuật toán | làm | cột `Giữ khi | Bảo đảm, giới hạn | Giả thiết không được bỏ | Bộ nhớ`; hàng ngưỡng giảm dần ghi An 1/3, Bình 1/2 như ghi chú |
| A5 bảng lọc có cả hai cải tiến | làm | ba hàng XÂY-BLOOM/KIỂM-TRA-BLOOM, CHỌN-K, ĐỊNH-CỠ-BLOOM; Tình huống 08.3 và câu "8 bit không đủ" vào ghi chú diễn giả để giữ trần 60 |
| A6 câu hỏi tổng hợp có bước tính hiện dần | làm | hàng 3 thành bài định cỡ $m=10^6$, $p_0=0{,}05$, năm bước fragment (NT-DSFA-16 c cho phép ở Tổng kết) |
| A7 thay câu tự kiểm tra 3 | làm, khác đề xuất | câu 3 hỏi bất biến của GIÁ-TRỊ-LỚN-NHẤT (phủ mục tiêu 1); câu gỡ địa chỉ không dùng vì trùng Bài tập 08.6 ở `s04-12` |
| A8 `s06-06` | làm | danh sách bài tập trên lớp vào ghi chú diễn giả |

### 17.2 Mạch 7 (recitation)

| Đề xuất | Làm? | Chỗ sửa hoặc lý do |
|---|---|---|
| 3.1 đổi 08.9 lên trước 08.10 | làm | `s07-03`, `s07-04` là 08.9; `s07-05`, `s07-06` là 08.10; mục 1, 7, 12.1 sửa theo |
| 3.2 lời giải 08.10: mã giả có tên, dòng sống sót, bộ nhớ, bảng 3 × 3 | làm một phần | dòng thuật toán, dòng sống sót, công thức tích, "Bộ nhớ: $V_r$, $r$, $I$, $x_I$", bảng sống sót 3 × 3, dòng "$x_i$ bằng nhau: HỒ-CHỨA một ô"; không đặt tên thủ tục mới vì `exercises.md` không có tên (BT-DSFA-11) |
| 3.3 lời giải 08.9 | làm | bốn bước Thuật toán, Tính đúng, Bộ nhớ, Kiểm tra lại; bảng tích nhận và sống sót của $x_3$, $x_7$ |
| 3.4 lời giải 08.15: vì sao khóa là đơn vị | làm | dòng "mỗi đại lượng cần mọi bộ của một đơn vị" và bảng `Câu | Đại lượng | Khóa` |
| 3.5 lời giải 08.12 | làm | dòng "Nhắc lại" có $p(k)$, $k^*\approx5{,}545$ và hướng biến thiên; dạng cận trên |
| 3.6 lời giải 08.14 quanh hai hiệu ứng | làm | (a) độc lập, (b) mảng con dày bit 1 hơn, bảng ba hàng có trường hợp $n=8$, $m=2$, $k=2$; H19 vẽ lại theo trường hợp này |
| 3.7 trang tiêu đề và trang đề | làm một phần | lead và keys mới; không sửa câu đề `s07-07` vì đề phải trung thành với `exercises.md` (BT-DSFA-11) |

### 17.3 Mạch 1–5 và toàn bài

| Báo cáo | Đề xuất | Làm? | Chỗ sửa hoặc lý do |
|---|---|---|---|
| mạch 1 | `s01-02` nhãn hai vế | làm | (1) trên mẫu · (2) tỷ lệ lặp, dòng thay số $1/29<1/2$ |
| mạch 1, toàn bài 1 | `s01-05` tách Mô hình và Câu hỏi | làm | hai dòng; câu hỏi nêu tỷ lệ lặp và lọc thư |
| mạch 1 | `s01-06` hàng đối chứng | làm | hàng "số thứ ba | chỉ $M$, $T$, $r$ | không còn" |
| mạch 1 | `s01-06` dòng quy mô 3,5 TB, ghi "(mới 8 số)" | không làm | quy mô đã là nhãn H1 ở `s01-07`; ghi chú ô làm trang vượt trung vị |
| mạch 1 | `s01-07` nhãn H1, Định nghĩa 08.1 ba dòng | làm một phần | nhãn "dòng: 3,5 TB/ngày", "vài từ"; định nghĩa giữ một dòng, vai từng thành phần do nhãn hình chở |
| mạch 1 | `s01-08` ý tưởng, khuôn ba thủ tục | làm | "So số mới với $M$, giữ số lớn hơn; ba thủ tục là khuôn chung của bài." |
| mạch 1 | `s01-09` bất biến có lý do | làm | "mỗi lượt so $x_r$ với $M$"; tô cột và ngoặc không làm vì bảng vết không có fragment ngoài lượt chạy tay đã định |
| mạch 1 | `s01-10` ô bộ nhớ 24 số, "từ máy" | làm | "24 ô; tổng, vị trí, đếm"; "(machine word)" |
| mạch 1, toàn bài 10 | `s01-10` hai hàng "?", câu nối sang hai bài toán, số phép gán | không làm | trang ở trần 40; câu nối "trạng thái cỡ hằng trả lời chính xác; hai bài toán sau thì không" đặt ở ghi chú diễn giả `s01-10` |
| mạch 1, toàn bài 1 | `s01-11` nhãn H2 định nghĩa trọn khóa | làm | "khóa: người dùng", "trọn khóa: đủ ba bộ", "chỉ lưu 1/10" |
| mạch 1 | `s01-12` câu hỏi, cột "Mẫu đúng" | làm một phần | câu hỏi viết lại; cột mới không làm vì trang ở 39/40 |
| mạch 1 | `s01-13` nhãn H3, "(địa chỉ)" | làm | ba nhãn mới; dòng 160 bit là nhãn hình |
| mạch 1 | `s01-14` cột "Nếu bộ lọc sai" | làm | cột "Nếu trả sai": tra đĩa thừa, mất thư |
| mạch 1, toàn bài 3 | `s01-15` cột vai của thuật toán | làm | `Hệ thống | Bài toán | Khóa hay tập $S$ | Quyết định`; hàng máy tìm kiếm bỏ để giữ trần |
| mạch 2 | `s02-01` nhãn H4 | làm | "An thật: 1/2", "trông không lặp" |
| mạch 2, toàn bài 7 | `s02-02` giả thiết, chú giải ba số hạng, Trực quan | làm | đủ giả thiết của ghi chú; dòng "Chứng minh." giữ ở ghi chú diễn giả, mục 4 sửa theo |
| mạch 2 | `s02-03` đến `s02-06`, `s02-08` | làm | bảng ω đủ mười cột, cột "Bộ sau", cột "W sau bước", câu trả lời "An lặp 1/2" |
| mạch 2, toàn bài 7 | `s02-04` cột $h_3$ hay hình H22 | không làm | trang thêm cột vượt trung vị; ghi chú diễn giả nêu $h$(An) = 0, $h$(Bình) = 7, $h$(Chi) = 4 trùng cột rút |
| mạch 2 | `s02-07` sửa "Đầu vào"; `s02-09` dòng thứ tư về bộ nhớ | không làm | `s02-07` đã đủ ba đầu vào của Thuật toán 08.9; `s02-09` giữ ba điểm cài đặt, bộ nhớ ở `s02-11` (vòng 2 sửa: dòng "Mô hình:" của `s02-11` nay ghi "ngoài mẫu: $h$, $a$, $b$"; `s02-09` ghi hạt giống thay bảng $1{,}6\cdot10^9$ byte) |
| mạch 2, toàn bài 7 | `s02-10`, `s02-11`, `s02-12` | làm | bất biến có $W_0$; bảng $|W_5|$ theo $\omega$, trung bình 2,5, một lần chạy 1 đến 4; dạng ký hiệu đầy đủ ở `s02-12` |
| mạch 3 | `s03-01`, `s03-02` | làm | khẳng định "Tỷ lệ nào cố định thì mẫu rồi cũng vượt kho" và đường $r/30$ trên H6; "tức $a=\tau+1$", nhãn H21 "nhảy qua ô trống" |
| mạch 3 | `s03-04` câu hỏi không lộ đáp án, ô đếm trên H7 | làm | "τ bằng 6, 4 hay 3?"; ô "|W|" mỗi lớp |
| mạch 3 | `s03-05`, `s03-06` lý do bước, khấu hao | làm | lý do "$(c,\tau]$ trống"; câu khấu hao "chèn một lần, bị bỏ tối đa một lần" |
| mạch 3, toàn bài 5 | `s03-07` hình sáu thứ tự | làm khác đề xuất | bảng sáu thứ tự băm và dòng kết luận; hình sáu hàng có quá năm nhãn mỗi hàng và đẩy trang lên trần 30 của trang có hình |
| mạch 3, toàn bài 4 | `s03-08` đơn vị đổi sang từng bộ, định nghĩa lên trước, H8 | làm | tiêu đề mới, Định nghĩa 08.15 dời từ `s03-09`, H8 vẽ lại |
| mạch 3, toàn bài 6 | `s03-09`, `s03-11`, `s03-12` | làm | dòng so với mẫu theo khóa; cột $s/r$; cơ sở và phần tử mới, Trực quan "chỉ $j$ bằng ô của $x_i$ đẩy nó ra" |
| mạch 3 | `s03-13` dòng thay số theo vết | làm | $s=2$, $r=5$: $\approx3{,}57\in[3{,}39;\ 3{,}83]$ |
| mạch 3 | `s03-13` dòng bộ nhớ trên mặt trang | không làm | bộ nhớ $s$ ô và $r$ ở ghi chú diễn giả; trang đã ba công thức hiển thị (giới hạn của học phần) |
| mạch 3 | `s03-14` chú giải cho tỷ số nhị thức | không làm | trang ở 40/40; ý "mọi tập 100 vị trí đồng khả năng" nằm trên mặt trang |
| toàn bài 2.2 | câu hỏi riêng cho hồ chứa ở `s03-11` | không làm | NT33 một câu hỏi mỗi mạch; câu hỏi của mạch 3 ở `s03-04` |
| mạch 4, toàn bài 2 | `s04-01` phép đếm có số, H10 không lộ cơ chế | làm | công thức hiển thị $\binom Nm\ge(N/m)^m\approx2^{1{,}3\cdot10^{11}}>2^{8\cdot10^9}$ và dòng hai tập chung trạng thái; H10 vẽ lại |
| mạch 4, toàn bài 3 | đưa dương giả, âm giả lên trước định nghĩa | làm | đổi chỗ trong mạch: `s04-02` tên hai loại lỗi, `s04-03` bộ lọc Bloom |
| mạch 4, toàn bài 2 | `s04-03` bước một hàm băm | làm, gọn hơn đề xuất | dòng "$k=1$: $\le1/8$ số bit là 1, khóa lạ lọt $\le1/8$"; H20 vẽ lại với hai khóa $v_1$, $v_2$ cho thấy nguồn của dương giả; không gộp `s04-03` cũ vào `s01-14` (mục 18) |
| mạch 4, toàn bài 9 | `s04-05` dải cách băm trên H11; `s04-06` nguồn hai bit của 29 | làm | dải chữ số của 25 với vị trí lẻ, chẵn; nhãn "bit 7: 159", "bit 2: 25" |
| mạch 4 | `s04-07` tốt nhất, xấu nhất; $k=2$ ở việc của sinh viên | làm | ghi chú diễn giả; chi phí trung bình và nén bit không có trong ghi chú (mục 13) |
| toàn bài 9 | đổi chỗ `s04-07` và `s04-08` | không làm | `s04-07` gộp cài đặt (bước 7) với chi phí; tính đúng đứng sau cài đặt như mạch 2 (`s02-09`, `s02-10`); tách chi phí ra cần thêm một trang |
| mạch 4 | `s04-08` bốn giả thiết đánh số | làm | "(1) không xóa bit; (2) cùng hàm, cùng mảng; (3) hàm tất định; (4) xây xong trước truy vấn" |
| mạch 4 | `s04-09` tiêu đề khẳng định, $\mathbb E[X]$ | làm | tiêu đề "Khóa lạ lọt khi trúng $k$ bit 1: cần mật độ bit 1"; dòng thay số thêm $\mathbb E[X]\approx4{,}79$ |
| mạch 4 | `s04-10` hình cho vì sao $q^k\le p_{FP}$ | làm | H14 làm lại: đường cong lồi $(X/11)^2$, bốn chấm theo phân bố của $X$; tiêu đề là khẳng định; trang 29/30 |
| mạch 4 | `s04-11` cận trên có dạng, số $k=2$ | làm | bước 4 nêu $p_{FP}\le q^k+k/(2\sqrt n)$; dòng thay số $k=2$: $0{,}048929\le p_{FP}\le0{,}048940$; số $k=6$ vào ghi chú diễn giả |
| mạch 4 | `s04-12` lời giải đủ ba phần | làm | "(a) `00100100010`; (b) 585 âm giả, 29 loại đúng; (c) không xóa bit" |
| mạch 5 | `s05-01` hai hiệu ứng có chiều, số thành công thức hiển thị, H15 thêm mật độ | làm | dòng hiệu ứng mới; H15 thêm đường $1-e^{-k/8}$ chạm $1/2$ tại $k^*$; dòng "Hai câu hỏi" không thêm vì đã ở lead `s05-00` và tiêu đề `s05-04` |
| mạch 5 | `s05-02` $p(k^*)\approx0{,}02142$; Trực quan; ý tưởng CHỌN-K | làm một phần | số vào dòng thay số; Trực quan giữ một vế; ý tưởng hai số kề ở ghi chú diễn giả `s05-02`, `s05-05` |
| mạch 5, toàn bài 8 | `s05-03` nghĩa của $\theta$, $g$; H16 | làm | chuỗi đẳng thức đủ; bước đối xứng "đổi vai bit 0 và bit 1"; $\theta=\tfrac12\Rightarrow k^*=\beta\ln2$ vào công thức hiển thị; H16 trục "θ: tỷ lệ bit 0" và trục phụ $k$ |
| mạch 5, toàn bài 8 | `s05-04` bài toán ngược, $(\ln2)^2$ | làm | dòng $2^{-k^*}\le p_0\iff k^*\ge\log_2(1/p_0)$, chú giải (1) số bit thử, (2) từ $k^*=\beta\ln2$ |
| mạch 5, toàn bài 8 | `s05-05` ý tưởng trước listing, chi phí sau listing | làm | hai dòng; "xấu nhất 3 vòng" không làm vì ghi chú chưa có (mục 13) |
| mạch 5 | `s05-06` lời giải là fragment cuối, ô trả $n$, $k$ | làm | lượt 5 là "Lời giải:"; ô kiểm lại ghi $n=10^{10}$, $k=7$ |
| mạch 5 | `s05-06` hình H22 khe $k$ nguyên | không làm | trang thành trang có hình, trần 30, đang 37; lời giải trên mặt trang đã so $k$ thực $0{,}02142$ với $k=6$ |
| mạch 5 | `s05-07` "Bảo đảm" thành "Lưu ý" | làm | nhãn đổi; bất biến đánh số giữ ba bước hiện có, trang 49/50 |
| mạch 5 | `s05-08` "gấp khoảng 10 lần" | làm | thêm vào lời giải (a); nửa câu "mảng đã xây không đổi cỡ" ở ghi chú diễn giả, trang 39/40 |
| toàn bài 5 | chỗ không khớp bên trong storyboard | làm | mục 4 hết dòng "Chứng minh." không có trên trang; bảng mạch hàng 3 "fragment 4"; đầu ra mạch 3 thêm "trong các cách của mạch này"; mục 3 "tỷ lệ lặp" ở `s01-02` |

## 18. Đề xuất vòng 1 chưa làm (cho tác giả)

| Đề xuất | Báo cáo | Lý do chưa làm |
|---|---|---|
| Gộp `s04-03` cũ (dương giả, âm giả) vào `s01-14`, dùng trang trống làm trang ý tưởng một hàm băm có hình mới | toàn bài 2, mạch 4 | đổi nội dung giữa hai mạch (cấu trúc); vòng 1 chỉ đổi chỗ trong mạch 4 và thêm dòng $k=1$ trên `s04-03` |
| Hình H22 "khe $k$ nguyên" ở `s05-06` | mạch 5 | trang lên trần 30 của trang có hình; cần thêm trang hay cắt bảng vết |
| Câu "xấu nhất 3 vòng" của ĐỊNH-CỠ-BLOOM; chi phí trung bình của kiểm tra và nén bit | mạch 4, mạch 5 | ngoài ghi chú đã commit (P1); đề xuất sửa ghi chú ở mục 13 |
| Hai hàng "?" và câu nối sang hai bài toán trên `s01-10`; cột "Mẫu đúng" ở `s01-12`; ghi "(mới 8 số)" ở `s01-06` | mạch 1, toàn bài 10 | vượt trần 40 hoặc đẩy trung vị lên trên 30 |
| Câu hỏi riêng cho hồ chứa ở `s03-11` | toàn bài 2.2 | câu hỏi thứ hai trong một mạch (NT33) |
| Đổi chỗ `s04-07` và `s04-08`, tách chi phí khỏi cài đặt | toàn bài 9 | tách cần thêm một trang (72 trang là trần) |
| Tên thủ tục mới cho lời giải 08.10; sửa câu đề `s07-07` | mạch 7 | `exercises.md` không có tên thủ tục; đề trung thành với sách (BT-DSFA-11) |

## 19. Phản hồi vòng 2 (2026-12-23)

Nguồn: tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong2.md` và bản phân loại `phan-loai-sb-v2.md` của điều phối viên (cùng quy tắc vòng 1). Đo lại bằng `chk-sb-dem-08.py` sau mọi sửa: 72 + 11 trang, 0 trang vượt trần, trung vị phần giảng 30, cả deck 30, 39 trên 76 trang ≤ 30. Nhãn hình mới đều ≤ 5 âm tiết, nên NT17 không cộng thêm.

### 19.1 Mạch 6 (Tổng kết)

| Đề xuất | Làm | Chỗ sửa hay lý do |
|---|---|---|
| B1 `s06-01` | làm | tiêu đề "Vấn đề trung tâm: đọc một lần, giữ gì?"; hai dòng giữ gì (tỷ lệ lặp, lọc thư); khẳng định "Trạng thái nhỏ hơn dữ liệu từ 20 lần."; nhãn H17 "giữ trọn: 1/30 số người" |
| B2 `s06-02` | làm | tiêu đề "Tổng kết: lấy mẫu theo đơn vị thống kê"; cột "Cập nhật", "Trạng thái"; ô bảo đảm có $a/b$, An $1/3$, Bình $1/2$; hàng HỒ-CHỨA (theo bộ) tách bằng viền đậm và nền nhạt; trạng thái bằng KaTeX ($\mathbb E=\eta r$, $\mathbb E=ar/b$, $\le G$, $s$ ô); tên cột "Giả thiết không được bỏ" giữ (tên cột của NT15) |
| B3 `s06-03` | làm | tiêu đề "Tổng kết: lọc thành viên"; công thức $p(k)$ có ngoặc dưới (1), (2) và chú giải; giả thiết tách "phi tiêu"; chi phí $n=\beta m$, ≤ $k$ băm; hàng CHỌN-K có "p giảm rồi tăng"; ĐỊNH-CỠ-BLOOM có nhánh $\beta+1$; nghĩa các thành phần của $\beta^*$ ở ghi chú diễn giả (trần 60) |
| B4 `s06-04` | làm | ba fragment mang tên bước *làm tròn lên*, *chọn k*, *kiểm lại* với phép thay số; câu hỏi "chọn khóa, cấu trúc, tham số."; ô "người gõ mỗi truy vấn, kho $G$", "trung vị độ dài, kho $1\,000$" |
| B5, B7 | không cần sửa | báo cáo không đề xuất |
| B6 `s06-05` | làm | ghi chú diễn giả nối bất biến $M=\max$ với $W=\{h\le\tau\}$ và xác suất $s/r$ |
| Trực quan hóa ngoài H17 | làm | viền và nền nhạt nối giới hạn của hàng với hàng dưới; giữ màu cố định của $a$, $\tau$, $k$, $s$; không fragment ở `s06-02`, `s06-03` |

### 19.2 Mạch 5

| Trang | Làm | Chỗ sửa hay lý do |
|---|---|---|
| `s05-00` | làm một phần | keys thêm "bài toán ngược"; lead giữ dạng khẳng định (NT12), không thành câu hỏi |
| `s05-01` | làm | thuật ngữ "bit thử" thống nhất; H15 vẽ lại hai dải chung trục $k$ (mục 5) |
| `s05-02` | làm | chú giải "(1) mật độ bit 1 · (2) số bit thử"; hai dòng thay số ($k$ thực, $k$ nguyên); Hệ quả 08.29 trên mặt trang |
| `s05-03` | làm | chú thích $k=-\beta\ln\theta$ trên dấu bằng; H16 ba chấm mang $k$ và $p$, bỏ trục phụ |
| `s05-04` | làm | Mệnh đề 08.31 phát biểu bài toán ngược, $p_0$ có nghĩa; dòng thay số $6{,}644\cdot1{,}4427\approx9{,}585$; "Chia $p_0$ cho 10: thêm 4,8 bit mỗi khóa." |
| `s05-05` | làm | dòng ý tưởng nêu lý do *kiểm lại*; chi phí mỗi vòng và số vòng |
| `s05-06` | làm | tiêu đề "Ví dụ: định cỡ bộ lọc thư cho hai tỷ lệ mục tiêu"; chuỗi $0{,}02142<0{,}0215<0{,}021577<0{,}021679$ trong công thức hiển thị thay hình H22; ô "1,25 GB" |
| `s05-07` | làm | bất biến "mọi số nguyên nhỏ hơn $\beta$ đều không đạt." đứng đầu bốn bước |
| `s05-08` | không làm | báo cáo xếp ưu tiên thấp; trang 39/40 |
| Nhãn bước | làm | trường "Mạch / bước" đánh số lại theo mục 3 của báo cáo |

### 19.3 Mạch 4

| Trang | Làm | Chỗ sửa hay lý do |
|---|---|---|
| `s04-10` | làm | H14 vẽ lại: tiếp tuyến tại $\mathbb E[X]$, ô phóng to, cỡ chấm $\Pr[X]$; "Trực quan. Mọi chấm nằm trên tiếp tuyến."; chú giải "(1) dạng mũ · (2) theo $q$ · (3) thật"; trường Quyết định viết lại (trần 30, có hình, `\tB`) |
| `s04-11` | làm | hai dòng hiển thị cho $k=1$, $k=2$; cận trên làm tròn lên $0{,}048941$; câu kết "Hai cận cách nhau $k/(2\sqrt n)\approx1{,}1\cdot10^{-5}$…" |
| `s04-06` | làm | câu hỏi "29 đọc bit 7, 2: bộ lọc trả gì, có sai không?"; nhãn H12 mới |
| `s04-04`, `s04-05`, `s04-07`, `s04-08` | làm | "BĂM-K(v): trả lần lượt …", bất biến bit chỉ đổi 0 sang 1; bảng phép băm và phép đọc ghi ở `s04-07`, "gặp bit 0 thì không băm tiếp"; bước 2 của `s04-08` nối bất biến |
| `s04-01`, `s04-02`, `s04-03` | làm | công thức có $N$, $m$, $n$ và ngoặc dưới; bảng tên lỗi có tên tiếng Anh; `s04-03` để câu hỏi treo, trả lời ở `s04-11` |
| `s04-00` | làm | lead nối lại mạch 3 → 4 (toàn bài 4) |
| `s04-12` | làm | lời giải (c) giữ "không xóa bit." |

### 19.4 Mạch 1

| Trang | Làm | Chỗ sửa hay lý do |
|---|---|---|
| `s01-10` | làm | tiêu đề "Ba câu hỏi đủ trạng thái cỡ hằng; hai bài toán sau thì không" (toàn bài 3); ô chỉ còn số; thêm cột "Lượt đọc" (đủ bốn đại lượng của bảng mạch) và hàng "tỷ lệ lặp, lọc thư" với ô "?" |
| `s01-11` | làm | Đầu ra "mỗi khóa đủ mọi bộ hoặc vắng, có mặt với $a/b$"; Mô hình "một lượt; ngoài mẫu, vài từ"; H2 gộp trục $r$, nhãn "trọn khóa: ba hoặc không" (toàn bài 9) |
| `s01-12` | làm | bỏ hàng Bình, Chi; câu hỏi gọn; Lời giải thêm "Mẫu đúng: đủ $r=1,3,4$ hoặc vắng An." |
| `s01-15` | làm | OpenTelemetry "mã vết (trace)", "cả vết, như nhau mọi máy"; Dropwizard "mẫu đúng $s$ bộ", "$s$ số đo cho phân vị" (toàn bài 8); ô Cassandra gọn |
| H1, H3 | làm | "trạng thái: vài từ"; "1 GB = 8·10⁹ bit" |
| `s01-14` | làm | cột "Trả sai": "tra đĩa: được", "mất thư: cấm" |
| `s01-02` | làm | Việc: $\mu_1=0$, $\mu_2=10$ cho $1/19$; chú giải "số truy vấn một người gõ một, hai lần" (toàn bài 9); dòng nhắc lại gọn |
| `s01-09` | làm | dòng *khởi tạo* thành lượt 0 của fragment; lớp phủ không chữ ở lượt *trả lời* (cột $x_r$ nền xám, cột $M$, $T$ viền đậm) |
| Fragment `s01-06`, `s01-14` | làm | điều phối viên cho phép (NT-DSFA-16 c, mạch mở đầu): `s01-06` bốn lượt theo hàng, `s01-14` ba lượt theo truy vấn; mật độ không đổi |
| Mục 0 điểm 7, mục 3 | làm | máy tìm kiếm là ví dụ chạy suốt bài, không là hàng của `s01-15`; "từ máy" trang đầu `s01-10`; ghi chú về $B$ |

### 19.5 Mạch 2

| Trang | Làm | Chỗ sửa hay lý do |
|---|---|---|
| `s02-00` | làm | keys mở bằng "$1/29$ thay $1/2$" |
| `s02-02` | làm | chú giải "(1) mỗi cặp giữ đủ · (2) mỗi truy vấn đơn · (3) mỗi cặp bị tách"; H4 có nhánh $\eta$, $1-\eta$ và số hạng (3) cùng nền với hai lá "một lần" (toàn bài 7) |
| `s02-03` | làm | tiêu đề "Quyết định chỉ nhìn khóa thì mẫu trọn khóa" (chuỗi nhân quả ở tiêu đề, không tốn chữ) |
| `s02-04` | làm | tiêu đề nêu giới hạn và câu nối "hàm băm tính lại nhãn"; "người cũ: tra bảng"; hàng ⋮ nền xám và ngoặc $10^8$; bỏ cột "Bộ sau" |
| `s02-05` | làm | $h_\omega(c)=(c+\omega)\bmod10$ thành công thức hiển thị; "Cột cố định: An cùng thùng." |
| `s02-06` | làm | H5 vẽ lại với $\omega=9$ (An bị bỏ trọn ở hai ngưỡng đầu, không lộ đáp án `s02-08`); lời giải đọc theo hàng An; lệch hình ghi chú ghi ở mục 12.1 |
| `s02-07` | làm | Đầu vào có $b$ thùng và miền của $h$ |
| `s02-08` | làm | cột $r$, Khóa đứng sẵn; mỗi lượt hiện ba ô $h$, $a=5$, $W$; ba ô $h=0$ của An cùng viền nét đứt |
| `s02-09` | làm | "Hạt giống $\omega$ của $h$: …; thay bảng $1{,}6\cdot10^9$ byte." (toàn bài 7); dòng SO-NGƯỠNG dùng < không thêm (trang 30, giữ trung vị) |
| `s02-10` | làm | "thêm $x_r$ đúng khi …"; hàng An của bảng $h_\omega$ thay câu trực quan, "Ba ô dưới 3 trong mười." |
| `s02-11` | làm | hàng An đánh dấu $\omega=3..7$; Mô hình có bộ nhớ ngoài mẫu $h$, $a$, $b$; chú giải "…; xấu nhất $r$"; "Có An: 3–4 bộ; không: 1–2; trung bình 2,5." |
| `s02-12` | làm | Lời giải "mỗi bộ một khóa: lấy mẫu từng bộ, $\eta=0{,}1$:" |

### 19.6 Mạch 3

| Trang | Làm | Chỗ sửa hay lý do |
|---|---|---|
| `s03-00` | không làm | lead giữ dạng khẳng định (NT12); câu hỏi treo được `s03-14` khép bằng "Hồ cùng xác suất, không trọn khóa." |
| `s03-01` | làm | nhãn H6 "tỷ lệ 1/10", "tỷ lệ 1/30" |
| `s03-02` | làm | khẳng định "Bỏ trọn giá trị băm lớn nhất: $W$ vẫn là mẫu theo khóa, $a=\tau+1$."; mục 3 sửa theo |
| `s03-04` | làm | cột đếm H7 không đè lớp; bỏ nhãn r1 … r5; câu hỏi "sau Chi ($r=5$)…"; lời giải "$c=4$ nên $\tau=3$: mẫu theo khóa $a=4$." |
| `s03-06` | làm | bộ nhớ $G+1$ bộ; bảng hai cột; định nghĩa khấu hao trên mặt trang; ví dụ năm bộ ở ghi chú diễn giả |
| `s03-07` | làm | kết luận nêu cơ chế (An có $G$ bộ: còn khi $A$ nhỏ nhất); cột "Thứ tự băm (6, đều)" (toàn bài 5) |
| `s03-08` | làm | "Trung vị độ dài truy vấn: đơn vị là bộ, không là khóa." (toàn bài 8; tránh chép câu ghi chú); định nghĩa "cùng xác suất $s/r$"; H8 thêm "độ dài truy vấn", "phải tụt: 1/3" |
| `s03-09` | làm | so với ngưỡng giảm dần; khẳng định H9 do tiêu đề chở |
| `s03-10` | làm | Giả thiết: mỗi lần rút đều, độc lập |
| `s03-12` | làm | chú giải "(2) $j\ne$ ô của $x_i$" |
| `s03-13` | làm một phần | Mô hình có $O(1)$ mỗi phần tử và $s$ ô; $\approx0{,}1\%\cdot r$ trong KaTeX; "xấu nhất $r$ lần ghi" ở ghi chú diễn giả (trang 30, giữ trung vị) |
| `s03-14` | làm | tử số $\binom{1000-10}{100}$, $\binom{1000-10}{100-10}$; câu kết "Hồ cùng xác suất, không trọn khóa." |

### 19.7 Mạch 7

| Trang | Làm | Chỗ sửa hay lý do |
|---|---|---|
| `s07-00` | làm | keys nhóm theo ba quyết định của lead |
| `s07-01` | làm | khẳng định H18 "Mã chỉ duy nhất trong trường." (60/60); trần 60 của trang đề có hình ghi rõ |
| `s07-02` | làm | cột "Đơn vị cần đủ bộ"; phản ví dụ "Khóa học phần cho (b): điểm $4, 4, 3$ có thể chỉ còn $3$, rớt dưới $3{,}5$." |
| `s07-04` | làm | *Thuật toán.* nêu "$x_r$ thay ô với $1/r$"; "$f_w$ vị trí: $f_w/r$"; mã hóa ô cùng kiểu `s07-06` |
| `s07-05` | làm | thêm "Loại NT30: — (trang đề, chữ)" |
| `s07-06` | làm | câu ý tưởng "như 08.9, nhưng $x_i$ có $x_i^2$ vé."; mã giả đủ bước trong `<pre>` (không tên thủ tục mới, theo mục 18); cột "Vé"; thời gian $O(1)$ mỗi phần tử; nguồn dữ liệu và trường hợp $x_i=1$ ở ghi chú diễn giả |
| `s07-07` | không làm | câu (c) không có trong đề `exercises.md` (BT-DSFA-11; đã bác ở vòng 1) |
| `s07-08` | làm | cận trên viết tường minh bằng công thức có ba ngoặc dưới; cột $k/(2\sqrt n)$; dòng $6{,}6\cdot10^{-3}\gg2{,}2\cdot10^{-5}$ |
| `s07-09` | làm | `<pre>` XÂY, KIỂM-TRA theo mảng con với chi phí $k$ phép băm, $k$ phép đọc; khẳng định H19 do dòng 2 chở |
| `s07-10` | làm | bảng bốn cột (cách, $q$, $q^k$, dương giả); Bernoulli có ngoặc dưới; kết luận cân hai hiệu ứng; mức lệch của lọc thư và cách tính $0{,}1778$ ở ghi chú diễn giả |

### 19.8 Toàn bài

| Đề xuất | Làm | Chỗ sửa hay lý do |
|---|---|---|
| 1. Gộp `s04-02` vào `s01-14`, trang mới một hàm băm với H22 | không làm | chuyển nội dung giữa hai mạch, thêm hình; chờ tác giả (mục 20) |
| 2. Đổi chỗ `s04-07`, `s04-08` | không làm | mục 20 (đã làm theo lệnh điều phối viên rồi hoàn lại) |
| 3. Tiêu đề `s01-10` | làm | mục 19.4 |
| 4. Lead `s04-00` | làm | mục 19.3 |
| 5. Giá của ngưỡng giảm dần | làm | `s03-07`, H17 |
| 6. `s04-01` cho $N$ một nghĩa | làm | $N=2^{160}$ đứng đầu công thức hiển thị |
| 7. Bộ nhớ ngoài mẫu, chứng minh 08.6 | làm | `s02-09`, `s02-11`, H4, chú giải `s02-02` |
| 8. Câu hỏi theo từng bộ trước khi dùng | làm | `s01-15`, `s03-08` |
| 9. Trọn khóa đủ hai nửa | làm | H2, `s01-02`, `s01-11`, `s01-12` |
| 10. Lời giải `s05-06` | làm | chuỗi bốn số trong công thức hiển thị |
| Mục 6 (chỗ không khớp) | làm | `s04-10`, `s04-03` Quyết định; mục 12.1 bỏ hàng H14 cũ, thêm "mạch 1 không có bài tập cuối mạch"; mục 4 bảng công thức trung tâm đồng bộ `s02-02`, `s02-06`, `s02-10`, `s02-11`, `s03-12`, `s04-10`, `s05-02`, `s05-04`; mục 10, 11 số mới; mục 16 câu $3\cdot10^{-5}$; mục 17 hàng mạch 2; bảng mạch hàng 1 nay đúng bốn đại lượng (`s01-10` có cột "Lượt đọc") |
| Số kiểm lại | làm | mục 9, dòng "Vòng 2" |

## 20. Đề xuất vòng 2 chưa làm (cho tác giả)

| Đề xuất | Báo cáo | Lý do chưa làm |
|---|---|---|
| Gộp `s04-02` (tên lỗi) vào `s01-14`, dùng trang trống làm trang "Một hàm băm: bit 0 chứng minh vắng mặt" với hình H22 | toàn bài 1, mạch 4 | đổi nội dung giữa hai mạch và thêm hình: đề xuất cấu trúc, chờ tác giả (như mục 18) |
| Đổi chỗ `s04-07` (cài đặt và chi phí) và `s04-08` (tính đúng) | toàn bài 2 | NT-DSFA-14 đặt cài đặt (bước 7) trước đánh giá (bước 8); đưa tính đúng lên trước cài đặt là lệch bước, nặng hơn việc chi phí đứng trước tính đúng trên cùng một trang (điều phối viên, 2026-12-23) |
| Lead `s03-00`, `s05-00` dạng câu hỏi | mạch 3, mạch 5 | NT12 đòi lead khẳng định; keys và câu kết `s03-14` mang ý đó |
| Hình H22 "khe $k$ nguyên" ở `s05-06` | mạch 5 | chuỗi bốn số trong công thức hiển thị thay hình; trang có hình xuống trần 30 |
| "Xấu nhất 3 vòng" của ĐỊNH-CỠ-BLOOM, chi phí trung bình, nén bit | mạch 4, mạch 5 | ngoài ghi chú đã commit (P1); mục 13 |
| Ví dụ chạy trọn ĐỊNH-CỠ-BLOOM ở `s05-04` ($\beta=15$, $k=10$) | mạch 5 | ví dụ thứ hai trong mạch (NT23) |
| Dòng "SO-NGƯỠNG dùng <: ≤ nhận $a+1$ thùng." ở `s02-09` | mạch 2 | trang đang 30; thêm dòng đẩy trung vị lên 31 |
| "Xấu nhất: $r$ lần ghi" trên mặt trang `s03-13` | mạch 3 | cùng lý do (trang 30); ở ghi chú diễn giả |
| Nghĩa các thành phần của $\beta^*$ trên `s06-03` | mạch 6 B3 | trang 60/60; ở ghi chú diễn giả |
| Tên cột "Không được bỏ" thay "Giả thiết không được bỏ" | mạch 6 B2, B3 | tên cột của NT15 |
| Câu (c) "Cách nào tốt hơn?" ở đề `s07-07` | mạch 7 | đề trung thành với `exercises.md` (BT-DSFA-11) |

## 21. Phản hồi vòng 3 (2026-12-23, vòng cuối)

Nguồn: tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md` và bản phân loại `phan-loai-sb-v3.md` của điều phối viên. Lượt sửa gọn: chỉ các mục rẻ và chắc chắn, không đổi cấu trúc. Đo lại bằng `chk-sb-dem-08.py`: 72 + 11 trang, 0 trang vượt trần, trung vị phần giảng 30, cả deck 30, 39 trên 76 trang ≤ 30. Sau lượt này storyboard chốt; mục chưa làm của ba vòng gom ở mục 22.

| Báo cáo | Làm | Chỗ sửa |
|---|---|---|
| Toàn bài | đề xuất 1, 2, 4–9; mục 6 | `s03-07` tiêu đề và Kết luận; `s06-01` hai dòng song song (giữ trọn khóa, người có mặt đo đúng; chỉ giữ bit, không loại nhầm); `s05-04` công thức dạng tích, nhãn (2) đúng với $1/\ln2$; `s01-15` hàng Dropwizard "theo bộ, cỡ cố định"; lead `s04-00` không lộ ý tưởng; `s01-10` hai hàng "?" có loại trạng thái; H4 mang $\eta$, 7 nhãn; `s03-14` về 37/40; fragment `s04-06` (lời giải là lượt 4); mục 4, mục 5 câu đếm hình (mạch 4 sáu), mục 12.1 ba hàng mới |
| Mạch 1 | mọi chỗ "không rút ra được" (`s01-10`, `s01-12`, `s01-15`); `s01-07`, `s01-13` | `s01-12` bảng ✓/✗ ba bộ "đồ thị", "đệ quy", "đồ thị"; `s01-15` fragment theo hàng, ghi chú "chung mọi máy"; `s01-07` định nghĩa đủ ba phần; `s01-13` Đầu vào, Việc "vì sao hai cột lệch 20 : 1"; Mục đích `s01-02`, `s01-10`; mục 0, mục 2, mục 11 liệt kê fragment `s01-06`, `s01-14`, `s01-15` |
| Mạch 2 | N1–N4, `s02-07`, `s02-10`, `s02-11` | $u$ thay $c$ ở `s02-05`; mục 4 chú giải `s02-06` "trên $b$ thùng"; `s02-02` dòng so sánh hiển thị và dòng hình thức tô; `s02-04` lý do "16 byte mỗi hàng"; listing thêm "không thì: bỏ xᵣ"; `s02-10` bước 1 "không xóa bộ cũ"; `s02-11` chú giải "không cần độc lập", bỏ việc "sau một tháng" |
| Mạch 3 | T3, T6, T8, T10, T12; `s03-00`, `s03-02`, `s03-04`, `s03-08`, `s03-11`, `s03-12` | `s03-06` bảng số lần từng bước và khấu hao; `s03-07` quy luật của mẫu cuối; `s03-14` Câu hỏi, Lời giải ba dòng, câu kết có đơn vị; lead `s03-00` "mỗi bộ cùng xác suất"; H7 đặc tả duy nhất theo khung cuối; H8 nhãn "mỗi ô: một bộ", bố cục hai nửa; `s03-12` "Trực quan." mang giả thiết; cột "$s/r$ (nhận)" |
| Mạch 4 | `s04-10` trước hết; `s04-00`, `s04-02`–`s04-06`, `s04-11`, `s04-12`; lỗi nhất quán 1–6 | `s04-10` tiêu đề, chú giải ba mức, H14 chấm rỗng trên tiếp tuyến, câu Jensen ở ghi chú; `s04-11` hai giá trị $q$; `s04-12` câu (c) có lý do; đầu cột "trả loại (âm)", "trả cho qua (dương)"; bất biến nêu cách giữ; H11, H12 khung cuối 7 nhãn; Mục đích `s04-07` "một điểm cài đặt" |
| Mạch 5 | 1–4; `s05-01`, `s05-02`, `s05-03`, `s05-06`, `s05-07` | `s05-04` tiêu đề "Bài toán ngược", "Đặt $p_0$: mức … tối đa", dòng thay số đặt cạnh nhãn, "$3{,}32\cdot1{,}44$"; `s05-02` dạng tổng quát $p(k^*)=(1/2)^{k^*}$, "Vì vậy"; `s05-07` tiêu đề nêu kết luận, bước 3 có lý do, Lưu ý có $p_0=0{,}01$; H15 ô phóng to "hai số kề k*"; `s05-06` phần tô theo lượt, "1,25 GB thay 1 GB"; Quyết định `s05-03` ba bước |
| Mạch 6 | C1–C4, phần trực quan hóa | `s06-01` hai vế song song, "$\ge20$ lần"; `s06-02` hàng ngưỡng giảm dần nêu đúng phép hạ $\tau$, HỒ-CHỨA có *nạp hồ*, $O(\cdot)$ trong ô trạng thái, ô giả thiết gộp, tô theo cặp, ghi chú nối ba thủ tục; `s06-03` hai dòng hiển thị cho $k^*$ và $\beta^*$, "mật độ bit 1", ĐỊNH-CỠ-BLOOM gọi $\beta^*$, chi phí có $k=7$, tô theo cặp; `s06-04` ô "số người mỗi truy vấn", dòng $\beta^*$ đủ phép tính |
| Mạch 7 | 4.1–4.5, 4.7; một phần 4.6 | `s07-10` hai hàng lọc thư, chú giải nối "trùng ô" của H19, chỉ ô $q$ màu `term-b`, Kết luận cho cả $n$ lớn; `s07-04`, `s07-06` cùng khuôn bảng (cột Vé, dòng dữ liệu hiển thị, nhãn *Thuật toán.*, `<pre>` trả $(I,y)$, trường hợp $x_i=1$ nối với 08.9); `s07-09` dòng khởi tạo mảng con; `s07-08` chú giải (3) gọi tên $X$, $q$, câu kết gọn; `s07-02` bảng phản ví dụ CS101–CS103; Mục đích `s07-07`; H18 khẳng định |

Không làm ở vòng 3 (lý do ở mục 22): phương án A, B của toàn bài đề xuất 3; toàn bài đề xuất 10; `s01-06` "(mới 8 số)" và "$r$: số đã đến"; `s01-09` "giữ $M$, $T$, $r$"; `s01-14` "(địa chỉ thay bằng số)"; `s02-04` dòng "Nhắc lại"; `s02-05` câu "ω cố định"; `s02-08` cột $h$ đứng sẵn; `s02-12` câu "thời điểm tách một người"; `s03-13` xấu nhất; `s04-01` `\text{địa chỉ}`; `s04-06` "159 cũng cho qua"; `s04-07` hàng trung bình, "(xấu nhất)"; `s05-00` lead câu hỏi; `s05-05` $\beta_{\text{trả}}$, "xấu nhất 3 vòng"; câu (c) của đề `s07-07`; đổi chỗ `s04-07`, `s04-08`.

## 22. Đề xuất cho tác giả (gom ba vòng)

Mục này thay mục 18 và mục 20 làm danh sách chờ tác giả; hai mục đó giữ làm nhật ký.

| Đề xuất | Vòng, báo cáo | Lý do chưa làm |
|---|---|---|
| Dời tên "dương giả", "âm giả" lên `s01-14`; `s04-02` thành trang "Một hàm băm: bit 0 chứng minh vắng mặt" có hình H22 (phương án A) | vòng 1, 2, 3; toàn bài, mạch 4 | đổi nội dung giữa hai mạch và thêm hình: cấu trúc, chờ tác giả |
| `s04-02` thêm dòng "Một hàm băm: bit 0 thì chắc vắng; …, dương giả $\le1/8$", `s04-03` bỏ dòng $k=1$ (phương án B) | vòng 3, toàn bài 3 | `s04-02` lên 38–40, trang ≤ 30 còn 38: trung vị phần giảng lên trên 30 |
| Đổi chỗ `s04-07` (cài đặt, chi phí) và `s04-08` (tính đúng), tách chi phí khỏi cài đặt | vòng 1, 2; toàn bài | NT-DSFA-14 đặt cài đặt (bước 7) trước đánh giá (bước 8); tách cần trang thứ 73 |
| Thêm trang bài toán "câu hỏi theo từng bộ" ở mạch 1 | vòng 3, toàn bài 3.1 | thêm trang vượt 72; nay gieo qua hàng Dropwizard của `s01-15` (mục 12.1) |
| Lead `s03-00`, `s05-00` dạng câu hỏi | vòng 2, 3; mạch 3, mạch 5 | NT12 đòi lead khẳng định |
| Hình H22 "khe $k$ nguyên" ở `s05-06`; hình cho `s05-04` và `s02-03` | vòng 1, 2, 3; mạch 5, mạch 2 | trang có hình xuống trần 30; `s05-06` đã có chuỗi bốn số trong công thức hiển thị thay hình |
| "Xấu nhất 3 vòng" của ĐỊNH-CỠ-BLOOM ($\beta\ge\beta^*+1/\ln2$ đủ), chi phí trung bình của KIỂM-TRA ($16/11\approx1{,}45$ ở mảng 11 bit), nén bit | vòng 1, 2, 3; mạch 4, mạch 5 | ngoài ghi chú đã commit (P1); cần sửa ghi chú trước (mục 13) |
| Ví dụ chạy trọn ĐỊNH-CỠ-BLOOM ở `s05-04` ($\beta=15$, $k=10$) | vòng 2, mạch 5 | ví dụ thứ hai trong mạch (NT23) |
| Tên cột "Không được bỏ" thay "Giả thiết không được bỏ" | vòng 2, mạch 6 | tên cột của NT15 |
| Câu (c) "Cách nào tốt hơn?" ở đề `s07-07` | vòng 2, 3; mạch 7 | đề trung thành với `exercises.md` (BT-DSFA-11); nay phần so sánh của `s07-08` ghi là mở rộng ở ghi chú diễn giả |
| Tên thủ tục mới cho lời giải 08.10 (CHỌN-BÌNH-PHƯƠNG) | vòng 1, 2; mạch 7 | `exercises.md` không có tên thủ tục; mục 18 đã bác tên mới |
| $\text{địa chỉ}$ trong công thức `s04-01`; $\beta_{\text{trả}}$ ở `s05-05` | vòng 2, 3; mạch 4, mạch 5 | NT26: không có tiếng Việt trong `\text{}` |
| Câu hỏi riêng cho hồ chứa ở `s03-11` | vòng 1, toàn bài | câu hỏi thứ hai trong một mạch (NT33) |
| `s01-06` ô "$27/8$ (mới 8 số)" và "$r$: số đã đến"; `s01-09` "giữ $M$, $T$, $r$; bỏ tám số"; `s01-14` "(địa chỉ thay bằng số)" | vòng 1, 3; mạch 1 | mỗi trang lên 33–36: trang ≤ 30 còn dưới 39, trung vị lên trên 30; ý này ở ghi chú diễn giả |
| `s02-09` dòng "SO-NGƯỠNG dùng <: ≤ nhận $a+1$ thùng"; `s03-13` "Xấu nhất: mọi $j\le s$, $r$ lần ghi" và chú giải "tổng $1/i\approx\ln$" | vòng 2, 3; mạch 2, mạch 3, toàn bài 10 | trang đang 30: thêm dòng đẩy trung vị lên trên 30; ý này ở ghi chú diễn giả |
| `s04-06` "159 cũng cho qua: chỉ đĩa phân biệt"; `s04-07` "cho qua (xấu nhất)" và hàng trung bình | vòng 3; toàn bài 9, mạch 4 | `s04-06` là trang có hình, đang ở trần 30; hàng trung bình cần ghi chú trước (P1) |
| `s02-04` dòng "Nhắc lại: ngoài mẫu, bộ nhớ cỡ hằng"; `s02-05` "ω cố định: ba bộ của An cùng thùng"; `s02-12` "Thay $1/2$: thời điểm tách một người thành nhiều khóa" | vòng 3, mạch 2 | ba trang ở 28–30: mỗi dòng đẩy trang lên trên 30, trung vị lên trên 30 |
| `s02-08` cột $h$ đứng sẵn | vòng 3, mạch 2 | fragment hiện $h$ theo lượt để sinh viên đoán; đứng sẵn thì lộ đáp án |
| Dời bài tập recitation về từng mạch; thêm bài tập cuối mạch 1 | vòng 1–3; toàn bài | cấu trúc (NT-DSFA-10, mục 12.1) |
