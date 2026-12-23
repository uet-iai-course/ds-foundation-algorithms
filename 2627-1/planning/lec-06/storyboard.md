# Storyboard Bài 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ (dựng lại theo NT-DSFA-14, NT-DSFA-16)

**Trạng thái:** chốt sau 3 vòng rà độc lập (2026-12-23); mục còn lại ở "Đề xuất cho tác giả" cuối tệp.

Tệp này thay toàn bộ storyboard cũ của Bài 06 (bản 2026-11-13, còn trong lịch sử git). Deck dựng lại toàn bộ, `data-slide-id` mới dạng `lec06-sKK-mm` (NT-DSFA-16 g); deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-06-tim-cap-tuong-dong-bang-lsh.html` (giữ tên tệp; dựng lại toàn bộ nội dung).
- **Nguồn nội dung (P1):** `materials/lec-06/lecture-note.md` (bản công bố 1342335); `materials/lec-06/exercises.md` (48632b9, Bài tập 06.11–06.31); gói thực hành `materials/lec-06/code/` (`phan_dai.py`, `chon_tham_so.py`, `ho_nhay_cam.py`, `ba_ho.py`, `mo_phong.py`, `du_lieu.py`, `bo_dem.py`, `check_practice.py`). Sách: MMDS ấn bản 3, Chương 3, §3.4–§3.8 (Leskovec, Rajaraman, Ullman 2020); trang chiếu MMDS Chương 3 và Stanford CS246 "LSH I", "LSH II" (so cụm ở `outline.md`, đầu tệp: chọn MMDS mọi cụm, hình góc theo cách tổ chức của CS246b). Khi ghi chú khác `outline.md`, dùng ghi chú (mục 12).
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-6 … NT-DSFA-16 (đặc biệt NT-DSFA-14: trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"; NT-DSFA-16: trần 72 + 14, trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết), VP-DSFA-1, -3, -4, -6, -8, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-06/outline.md` §0, §1, §2.3, §3, §4.1, §4.3, §5, §6, §9, §11.4, §13. Chỗ storyboard lệch dàn ý ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại: gói mã chạy `check_practice.py` ("Mọi phép kiểm của Bài 06 đều đạt.") cùng phép tính bổ sung `scratchpad/lec06/sb-so.py` (mục 9).

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14** (hai bài toán): 1 Mở đầu (khung NT11 và bước 1–3 của hai bài toán, ghi chú §1); 2 Tìm cặp có Jaccard cao: phân dải chữ ký; 3 Chọn số dải và số hàng theo ngưỡng; 4 Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép; 5 Họ hàm băm cho khoảng cách Hamming, góc và Euclid; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú (NT2, NT10); tên mạch 1 trên trang "Nội dung" là "Hai bài toán tìm cặp gần", tên mục `##` 1. Sáu mạch giảng (NT10: 5–7) cộng recitation (NT-DSFA-10).
2. **Số trang: 72 + 13** (≤ 72 + 14 của NT-DSFA-16 a). Mạch 1: 11; mạch 2: 13; mạch 3: 10; mạch 4: 14; mạch 5: 14; mạch 6: 10 (gồm trang "Bài tập về nhà", NT15); recitation 13. Dàn ý §4.3 dự kiến 9, 15, 10, 13, 15, 6 (68) và 13 trang recitation; chỗ lệch và lý do ở mục 12.
3. **Bài toán, thuật toán chính, cải tiến (NT-DSFA-16 d):**
   - bài toán 1, tìm cặp có Jaccard cao trên chữ ký (Định nghĩa 06.1): tính chất Mệnh đề 06.4 (trùng cả một dải, $s^r$); thuật toán chính PHÂN-DẢI-VÀ-XÁC-MINH với KHÓA-DẢI, LẬP-THÙNG, PHÁT-CẶP, XÁC-MINH (Thuật toán 06.6), vòng đầy đủ: tính đúng Mệnh đề 06.7, xác suất Định lý 06.8, chi phí Mệnh đề 06.10; cải tiến CHỌN-SỐ-DẢI với NGƯỠNG-MỘT-NỬA (Thuật toán 06.13), vòng rút gọn có Mệnh đề 06.12, listing, chạy tay, chi phí, kỳ vọng $\mathbb E[K]$, $\mathbb E[Q]$ (Mệnh đề 06.14);
   - bài toán 2, tìm cặp gần theo một độ đo khoảng cách (Định nghĩa 06.2, 06.3): tính chất bốn độ đo (Định nghĩa 06.16, 06.18, 06.19, Mệnh đề 06.17), họ nhạy cảm (Định nghĩa 06.20, Hệ quả 06.21); thuật toán chính TẠO-ỨNG-VIÊN-THEO-HỌ với RÚT-HÀM, KHÓA-HỌ, gọi lại PHÁT-CẶP, XÁC-MINH (Thuật toán 06.23), vòng đầy đủ: tính đúng (chứng minh sau Ví dụ 06.12), bộ tham số Mệnh đề 06.24, chi phí theo bảng của Thuật toán 06.23; cải tiến là ba họ cơ sở cho ba độ đo khác Jaccard: họ chọn tọa độ (Mệnh đề 06.28), họ siêu phẳng ngẫu nhiên với CHỮ-KÝ-DẤU, ƯỚC-LƯỢNG-GÓC (Định lý 06.30, Thuật toán 06.31), họ chiếu có dịch (Bổ đề 06.33, Định lý 06.34); chi phí ba họ Mệnh đề 06.35.
4. **Listing (NT-DSFA-14 bước 6):** bốn trang listing (`s02-05`, `s03-04`, `s04-06`, `s05-06`), mỗi thủ tục của ghi chú một khối, tên viết hoa trùng khối thuật toán của ghi chú và trùng tên hàm Python của gói (mục 4.1). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ; chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (*lập khóa*, *chèn thùng*, *phát cặp*, *khử lặp*, *xác minh*, *duyệt ước*, *tính ngưỡng*, *giữ cấu hình gần nhất*, *rút hàm*, *tích vô hướng*, *lấy dấu*, *đếm vị trí khác*), để fragment của trang chạy tay gọi cùng tên (GC29).
5. **Ví dụ chạy tay (▶):** bốn trang, mỗi trang ngay sau listing của nó, `data-handrun=true`: `s02-06` (Ví dụ 06.4, bốn tập đặc trưng, $b=2$, $r=2$), `s03-05` (Ví dụ 06.8, $n=12$, $t=0{,}5$), `s04-07` (Ví dụ 06.12, bốn véc-tơ bit), `s05-07` (Ví dụ 06.15, ba pháp tuyến). Dữ liệu chỉ lấy từ ghi chú. Ngoài bốn trang này, fragment chỉ ở mạch 1 (`s01-07`) và mạch 6 (`s06-01`, ba lớp của H21; `s06-06`, lời giải bài tập tổng hợp) theo NT-DSFA-16 c.
6. **Cài đặt (bước 7):** hai trang "điểm cần lưu ý" cho hai thuật toán chính (`s02-07`, `s04-08`), lấy từ ghi chú §2.2, §4.3, §5.1 và mã gói; không mã Python trên mặt trang (NT-DSFA-16 e). Điểm cài đặt của CHỌN-SỐ-DẢI (hòa giữ $r$ nhỏ) và CHỮ-KÝ-DẤU ($\operatorname{sign}(0)=+1$, pháp tuyến dùng chung) ở ghi chú diễn giả của trang listing.
7. **Ứng dụng (bước 3):** hai bảng, mỗi bài toán một bảng ngay sau ví dụ của nó (`s01-08`: `Hệ thống | Tạo ứng viên | Xác minh`; `s01-11`: `Hệ thống | Dữ liệu | Tạo ứng viên | Xác minh`), mỗi hàng một hệ thống ghi chú dẫn: datasketch `MinHashLSH`, Spark `MinHashLSH` với `approxSimilarityJoin`, Lee và cộng sự 2022 (bài toán 1); Spark `BucketedRandomProjectionLSH`, đối sánh hồ sơ và truy vấn vân tay của MMDS §3.8 (bài toán 2). Nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo". Không số liệu hiệu năng.
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-07` (trắc nghiệm, lời giải ở fragment); mạch 2 `s02-06` ▶; mạch 3 `s03-05` ▶ (trắc nghiệm); mạch 4 `s04-07` ▶; mạch 5 `s05-07` ▶; mạch 6 `s06-06` (Bài tập 06.12, lời giải ở fragment) và `s06-07` (tự kiểm tra, lời giải ở ghi chú diễn giả); recitation mỗi bài một "Câu hỏi (Bài tập 06.k):".
9. **Bài tập cuối mạch (bước 10):** 06.1 (`s02-12`), 06.3 (`s03-09`), 06.6 (`s04-13`), 06.8 (`s05-13`), mỗi bài có "Lời giải:" trên mặt trang; 06.2, 06.4, 06.5, 06.7, 06.9 ở bảng "Bài tập về nhà" của Tổng kết; 06.10 chữa ở dòng "**Lưu ý:**" của `s05-12` (`s06-08`, cột `Mục | Bài tập | Đã chữa`); bài tổng hợp của Tổng kết là Bài tập 06.12 của tệp bài tập (`s06-06`: khoảng cách Jaccard, xác suất cùng MinHash, ghép đồng thời 2 rồi ít nhất một 2), không lấy từ tình huống của ghi chú và không trùng Bài tập 06.28; recitation 06.15–06.16, 06.17, 06.19, 06.20, 06.28 (dàn ý §11.4, `exercises.md` dòng 5).
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, kể cả tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3). Giữ nguyên: **MinHash**, **Jaccard**, **Hamming**, **Euclid** (tên riêng), chữ viết tắt **LSH** (chỉ ở bìa và trong ngoặc lần đầu), tên hệ thống, lớp và tham số (`MinHashLSH`, `approxSimilarityJoin`, `BucketedRandomProjectionLSH`, `bucketLength`, `numHashTables`).
11. **Hình:** 29 trang có hình, mỗi trang một hình mới `*-slide.svg` trong `2627-1/img/lec-06/` (H1–H17, H21–H26, H-R1b, H-R2, H-R3, H-R5, H-R6, H-R7, đặc tả ở mục 5; ba hình chồng lớp cho `s02-06`, `s04-07`, `s06-01`, thêm 10 tệp lớp); chưa vẽ ở bước này. Mỗi mạch nội dung có ít nhất hai hình (NT29): mạch 1 bốn (H1 chỉ vẽ bài toán), mạch 2 năm, mạch 3 hai, mạch 4 bốn, mạch 5 sáu; Tổng kết hai (H21 phễu trả lời, H22 cây chọn họ); recitation sáu (H-R1b thêm ở vòng 2). Câu khẳng định của mỗi hình nằm trên mặt trang và được đếm (NT30). Hình của ghi chú giữ nguyên cho ghi chú (NT25); bản `-slide.svg` vẽ lại cùng dữ liệu với nhãn ≤ 5 âm tiết.
12. **Mật độ (bộ đếm mô phỏng quy tắc `deck_lint.py`, mục 10):** mọi trang ≤ trần của công cụ (50 cho "Tính đúng:", "Ý tưởng chứng minh:" không hình), trung vị phần giảng và cả deck 30; số đo ở mục 10.
13. **Màu (NT32):** bốn đại lượng giữ màu cố định cả deck: `\tA` số hàng mỗi dải, bậc ghép đồng thời $r$; `\tB` số dải, bậc ghép ít nhất một $b$; `\tC` Jaccard của cặp $s$; `\tD` góc $\theta$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình, bảng, dòng thay số), và khi tô thì dòng thay số trên cùng trang tô cùng macro (`s02-01`, `s02-09`, `s03-02`, `s03-05`, `s03-07`, `s04-10`, `s05-04`, `s06-02`, `s06-03`, `s07-01`; vòng 3 đồng bộ với mặt trang).
14. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí và điều kiện dừng; `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trang "Nội dung": "Hai bài toán tìm cặp gần") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; bài toán 1, ví dụ bốn tập đặc trưng, ứng dụng; bài toán 2, ví dụ hai véc-tơ bốn chiều, ứng dụng | Bài 01 (Jaccard, xác minh, chỉ mục băm, thủ tục trộn); Bài 05 (chữ ký, Định lý 05.16, kho một triệu tài liệu) | hai bài toán có đầu vào, đầu ra, giới hạn; $499\,999\,500\,000$ cặp, $1{,}48$ ngày; $R_{1/2}=\{(1,4)\}$ sau sáu lần tính Jaccard; góc $38{,}05^\circ$, Euclid 6, Jaccard tập chỉ số 1 | đặt câu hỏi: chỉ so cặp nào | mở đầu, Mục tiêu, Tiên quyết, Ký hiệu, §1.1–§1.2; `topic-01`, `-02` | — (bìa `s01-01`) | 11 | 15 | giữ cặp theo (A) $\widehat s\ge t$ hay (B) $s\ge t$ (`s01-07`) / fragment của `s01-07` |
| 2 | Tìm cặp có Jaccard cao: phân dải chữ ký | thuật toán | Mệnh đề 06.4; ý tưởng $b$ chỉ mục; năm cột; Định nghĩa 06.5; listing, chạy tay, cài đặt; tính đúng (Mệnh đề 06.7); Định lý 06.8 và ý tưởng chứng minh; chi phí (Mệnh đề 06.10); Bài tập 06.1 | sáu lần tính Jaccard cho một cặp; một hàng: cặp $s=0{,}3$ vào $\mathcal C$ với xác suất $0{,}3$ | $\mathcal C$ đúng Định nghĩa 06.5; $P_{b,r}(s)=1-(1-s^r)^b$; $O(nC+Q+KT_J)$ kỳ vọng; bốn tập: $Q=K=1$ | trả lời "chỉ so cặp chung thùng ở một dải" | §2.1–§2.4; `topic-03` … `-06` | `s02-00` | 13 | 25 | với $b=2$, $r=2$: $Q$, $K$, $\widehat R$ (`s02-06` ▶) / fragment 5 |
| 3 | Chọn số dải và số hàng theo ngưỡng | thuật toán (cải tiến) | hai đường xác suất; Mệnh đề 06.12 và ý tưởng chứng minh; listing, chạy tay; chi phí và bất biến; Mệnh đề 06.14; kho một triệu tài liệu; Bài tập 06.3 | $(20,5)$ cố định: $s_{1/2}\approx0{,}5087$; với $t=0{,}8$, cặp $s=0{,}6$ vào $\mathcal C$ với xác suất $0{,}8019$ | $s_{1/2}=(1-2^{-1/b})^{1/r}<(1/b)^{1/r}$; $n=12$, $t=0{,}5$ cho $(4,3)$; $\mathbb E[K]$, $\mathbb E[Q]$; kỳ vọng ứng viên giả $\le10^8$ dưới giả thiết $s\le0{,}1$ | trả lời "chọn $(b,r)$ cho ngưỡng $t$" và đếm công việc của cả kho | §3.1–§3.3; `topic-07` … `-09` | `s03-00` | 10 | 16 | theo xấp xỉ $(1/b)^{1/r}$, cấu hình nào gần $0{,}5$ nhất (`s03-05` ▶) / fragment 7 |
| 4 | Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép | thuật toán | bảng bốn độ đo; Mệnh đề 06.17; Định nghĩa 06.20, Hệ quả 06.21; hai phép ghép; listing, chạy tay, cài đặt; tính đúng; Mệnh đề 06.24; hai thứ tự ghép; chi phí; Bài tập 06.6 | phân dải chỉ dùng xác suất trùng một hàng bằng $s$; hai véc-tơ của Ví dụ 06.2 có Jaccard tập chỉ số 1 | khung chung cho mọi họ nhạy cảm; $(0{,}8;0{,}4)\to(0{,}8785;0{,}0985)$; hiệu $p_1-p_2$ từ $0{,}4$ lên $0{,}58$ với $(2,2)$, $0{,}78$ với $4\times4$ hàm; bốn véc-tơ bit: $Q=4$, $K=4$, $\widehat R=\{(1,3),(1,4)\}$ | trả lời "cách làm cho mọi độ đo có họ nhạy cảm" | §4.1–§4.4; `topic-10` … `-13` | `s04-00` | 14 | 25 | $Q$, $K$, $\widehat R$ của bốn véc-tơ bit (`s04-07` ▶) / fragment 5 |
| 5 | Họ hàm băm cho khoảng cách Hamming, góc và Euclid | thuật toán (cải tiến) | họ chọn tọa độ (Mệnh đề 06.28); hàm dấu, Định lý 06.30 và ý tưởng chứng minh; listing, chạy tay; biên cố định; họ chiếu có dịch, Bổ đề 06.33, Định lý 06.34 và ý tưởng chứng minh; chi phí ba họ; Bài tập 06.8 | Thuật toán 06.23 cần một họ; MinHash không thấy góc $38{,}05^\circ$, Euclid 6 | $1-d_H/D$; $1-\theta/\pi$; $(a/2,2a,1/2,1/3)$ trong $\mathbb R^2$; $O(CmD)$ | trả lời "họ nào cho độ đo nào" | §5.1–§5.3; `topic-14` … `-16` | `s05-00` | 14 | 25 | góc ước lượng từ $(+,+,-)$, $(+,-,+)$ (`s05-07` ▶) / fragment 5 |
| 6 | Tổng kết | tổng kết | vấn đề trung tâm có số; hai bảng tổng kết; bất biến và chi phí; ba giả thiết bị vi phạm; bài tập tổng hợp 06.12 có lời giải hiện dần; câu hỏi tự kiểm tra; bài tập về nhà; tài liệu | đầu ra mạch 2–5 | kho một triệu tài liệu: $\le10^8$ ứng viên giả kỳ vọng, sót cặp $s=0{,}8$ với xác suất $0{,}000356$; giả thiết không được bỏ | trả lời | Tóm tắt chương, Tình huống 06.1–06.3; `topic-18`, `-19` | `s06-00` | 10 | 14 | Bài tập 06.12: khoảng cách Jaccard, xác suất cùng MinHash và xác suất sau ghép của một cặp tập (`s06-06`) / fragment của `s06-06` |
| 7 | Bài tập trên lớp | thực hành | Bài tập 06.15–06.16, 06.17, 06.19, 06.20, 06.28 | mạch 2–6 | lời giải khớp `exercises.md` | luyện | `exercises.md` | `s07-00` | 13 | 60 | mỗi bài một "Câu hỏi (Bài tập 06.k):" / trang lời giải kế tiếp |

Phần giảng 11 + 13 + 10 + 14 + 14 + 10 = 72 trang; 15 + 25 + 16 + 25 + 25 + 14 = 120 phút. Recitation 13 trang, 60 phút (trang tiêu đề 2; 06.15: 8; 06.16: 8; 06.17: 8; 06.19: 12; 06.20: 10; 06.28: 12).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Một hàng chữ ký đưa cặp $s=0{,}3$ vào tập ứng viên với xác suất $0{,}3$ và bỏ sót cặp $s=0{,}8$ với xác suất $0{,}2$ (câu cuối §1); xét mọi cặp tốn sáu lần tính Jaccard cho một cặp kết quả (Ví dụ 06.1).
- **2 → 3.** Cấu hình $(20,5)$ có $P=1/2$ tại $s\approx0{,}5087$, không theo ngưỡng $t$: với $t=0{,}8$, cặp $s=0{,}6$ dưới ngưỡng vẫn vào $\mathcal C$ với xác suất $0{,}80$, còn với $(10,10)$ chỉ $0{,}06$ (`s03-01`). Câu cuối §2 của ghi chú nêu cùng giới hạn với $t=0{,}3$: cặp $s=0{,}3$ đạt ngưỡng vắng khỏi $\mathcal C$ với xác suất $0{,}9525$.
- **3 → 4.** Mọi kết quả của phân dải dựa trên xác suất trùng một hàng bằng $s$ của MinHash; hai véc-tơ $(3,4,5,6)$, $(4,3,2,1)$ có Jaccard tập chỉ số 1 dù góc $38{,}05^\circ$ (câu cuối §3).
- **4 → 5.** Thuật toán 06.23 nhận một họ nhạy cảm; Hamming, góc và Euclid chưa có họ nào (câu cuối §4).
- **5 → 6.** Định lý 06.34 cho hằng số tường minh chỉ trong mặt phẳng; hai chuỗi khác một ký tự không có họ nào trong ba họ (câu cuối §5); Tổng kết trả lời câu hỏi trung tâm trên kho một triệu tài liệu.
- **6 → 7.** Recitation luyện đường xác suất của ba cấu hình, bốn chuỗi phép ghép, chữ ký dấu bốn pháp tuyến, chiếu lên ba trục và vân tay 2 048 hàm.

Câu hỏi trọng tâm của mạch (NT13) và trang trả lời trên mặt trang (trang cuối mạch là bài tập theo NT-DSFA-14 bước 10, nên câu trả lời nằm ở các trang trước đó):

- **Mạch 2.** Đọc ma trận chữ ký một lượt, chọn cặp nào để cặp $s=0{,}8$ gần như chắc vào và cặp $s=0{,}3$ hiếm khi vào? Trả lời ở `s02-08` ($\mathcal C$ đúng tập cặp trùng ở một dải), `s02-09` ($P_{b,r}(s)$), `s02-10` ($(20,5)$: cặp $0{,}8$ vào $0{,}9996$, cặp $0{,}3$ vào $0{,}0475$) và `s02-11` (chi phí).
- **Mạch 3.** Chọn $(b,r)$ nào cho ngưỡng $t$, và cả kho có bao nhiêu ứng viên giả? Trả lời ở `s03-02` ($s_{1/2}$), `s03-05` ▶ ($(4,3)$) và `s03-08` ($\le10^8$).
- **Mạch 4.** Khi dữ liệu không là tập, tạo ứng viên thế nào cho một độ đo bất kỳ? Trả lời ở `s04-09` (tính đúng) và `s04-10` (bộ tham số sau ghép).
- **Mạch 5.** Họ nào cho Hamming, góc, Euclid, và tốn bao nhiêu? Trả lời ở `s05-02`, `s05-04`, `s05-10` và `s05-12`.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="06">`, lớp gốc `course-deck lecture-lsh` như deck cũ (quy tắc riêng của bài đã có trong `lecture-course.css` dưới `.lecture-lsh`); không `<style>`. `data-slide-id` dạng `lec06-sKK-mm`; trang tiêu đề mạch `lec06-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 06".
- **Fragment (trang ▶, `data-handrun=true`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của ghi chú (mục 0.4);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình chồng lớp là một nhu cầu: lớp 0 và các lớp chạy tay chồng khít trong cùng khung, lớp sau hiện theo fragment; người viết deck đề xuất lớp CSS (kể cả việc dùng lại `handrun-stack`) cho điều phối viên duyệt, storyboard không chọn lớp. Lớp 0 là `<img>` (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 2–5 đứng sẵn trên mặt trang ▶, bước trả lời hiện ở fragment kế và dòng "**Lời giải:**" là fragment cuối (NT33).
- **Fragment ngoài trang ▶ (NT-DSFA-16 c):** `s01-07` (hàng bảng sáu cặp và lời giải câu hỏi của mạch 1), `s06-06` (ba bước lời giải Bài tập 06.12). Không trang nào khác dùng fragment.
- **Số đếm (NT17), theo `deck_lint.py`:** token có chữ hay số tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần của công cụ: 40 (trang chữ), 30 (trang có hình), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tổng kết…", "So sánh…", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng: …" và "Ý tưởng chứng minh: …" không hình được trần 50 theo NT-DSFA-16 c; `deck_lint.py` chỉ biết trần 40, nên trang nào vượt 40 có ngoại lệ `SYLL40` ở mục 11. Trang "Chi phí: …" trần 40. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số đo của bộ đếm mô phỏng (mục 10) trên chữ trong ngoặc kép của trường "Mặt trang" cộng chữ của bảng; người viết deck đo lại bằng `deck_lint.py`.
- **Quy ước ghi mặt trang trong tệp này:** chữ trên mặt trang đặt trong ngoặc kép thẳng `"…"`; ngoặc kép bên trong chữ sinh viên đọc viết `“…”`; bảng ghi `bảng \`Cột 1 | Cột 2\`: ô | ô; ô | ô` (mỗi hàng ngăn bằng `;`) hay dòng con `    - ô | ô`. Mô tả không thuộc mặt trang không đặt trong ngoặc kép thẳng. Nhãn hình viết trong «…» (chữ trong SVG, ≤ 5 âm tiết, không tính vào số đếm của bộ mô phỏng).
- **Chỉ số ngoài KaTeX:** trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`x₁`, `d₁`, `vᵢ`); chỉ số chạy hay biểu thức làm chỉ số trong ngoặc vuông (`SIG[i][c]`, `B[k]`, `h[j][i]`). Ký hiệu tập: `𝒞`, `𝓗`, `R̂`.
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng kể cả dòng trống ngăn thủ tục; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (mục 4.1).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 06, §k (…); …</p>`. Mục 6 ghi tóm tắt ghi chú diễn giả; người viết deck viết đủ câu theo tóm tắt, không chép nguyên văn câu của ghi chú từ 8 từ (NOTECOPY) và không lặp câu của mặt trang (DUPNOTE). Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang. Không "Hướng dẫn chấm", không tiêu chí chấm (NT-DSFA-12), không thời lượng (NT27), không câu quy trình hay chỉ dẫn cho người giảng; ghi chú của trang tiêu đề mạch là câu thường, không nhãn "Kế thừa:", "Nhiệm vụ:" (NT12).
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bảo đảm:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Bổ đề.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Ý tưởng chứng minh.`; giới hạn tài nguyên của bài toán viết dưới dòng "**Mô hình:**" (nhãn của P3). Bước của chứng minh hay tính đúng là danh sách đánh số, tên bước in nghiêng (không in đậm), như nhãn của ghi chú (*Khởi tạo.*, *Duy trì.*, *Kết thúc.*, *Một dải.*, *Mọi dải.*, *Biến cố bù.*, *Chiếu về mặt phẳng.*, *Hướng đều.*, *Đếm góc.*, *Cặp gần.*, *Cặp xa.*; NT6, GC29); không nhãn "Ý tưởng": bước ý tưởng là câu thường hay tiêu đề dạng câu ≤ 16 âm tiết; dấu thập phân phẩy (`0{,}8` trong KaTeX, "0,8" trong chữ); không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); ví dụ gọi bằng tên đối tượng (VP-DSFA-6): "bốn tập đặc trưng", "kho một triệu tài liệu", "hai véc-tơ bốn chiều", "bốn véc-tơ bit", "năm cột", "ba điểm trên trục thứ nhất".
- **Năm dữ liệu xuyên suốt** (ghi chú, tính lại ở mục 9):
  - bốn tập đặc trưng $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$, Jaccard sáu cặp $0,\ 1/4,\ 2/3,\ 0,\ 1/3,\ 1/5$, chữ ký bốn hàng $(1,3,0,1)$, $(0,2,0,0)$, $(0,3,0,0)$, $(3,0,1,0)$ (Ví dụ 06.1, 06.4, 06.6, 06.9; Bài tập 06.1, 06.2; MMDS Hình 3.2 và Bài 3.3.2);
  - kho một triệu tài liệu: $499\,999\,500\,000$ cặp, chữ ký 256 thành phần, tài liệu $50\,000$ ký tự (Ví dụ 05.2; §1, §3.3);
  - hai véc-tơ bốn chiều $x=(3,4,5,6)$, $y=(4,3,2,1)$ (Ví dụ 06.2, 06.15, Tình huống 06.3; MMDS Ví dụ 3.22);
  - bốn véc-tơ bit $x_1=10101$, $x_2=11110$, $x_3=10100$, $x_4=00101$ (Ví dụ 06.12; cặp $x_1,x_2$ cũng ở Định nghĩa 06.19 và Ví dụ 06.14);
  - năm cột của dải đầu ba hàng (Ví dụ 06.3; MMDS Ví dụ 3.11).

## 3. Thuật ngữ, ký hiệu và màu

Ký hiệu theo bảng ký hiệu của ghi chú: chỉ số cột, hàng chữ ký và dải đếm từ 1; góc đo bằng radian, độ chỉ để đọc; $\operatorname{sign}(0)=+1$; khoảng cách Hamming viết $d_H$ vì $h$ là hàm băm. MMDS viết khoảng cách Hamming là $h(x,y)$; cột "Công thức" của bảng `s04-01` ghi $d_H$ (vòng 2), lần đầu ký hiệu này lên mặt trang. Trong mã của gói, chỉ số đếm từ 0 (ghi chú diễn giả `s02-07`).

| Tiếng Việt | Tiếng Anh (lần đầu trên mặt trang) | Trang đầu tiên | Nhắc lại ở | Ký hiệu | Màu |
|---|---|---|---|---|---|
| băm nhạy cảm cục bộ | locality-sensitive hashing, LSH | `s01-01` (bìa) và `s04-03` | `s06-03` | — | — |
| tỉ lệ hàng trùng; chỉ mục băm | — (Bài 05, Bài 01) | `s01-02` (Nhắc lại) | `s01-07`, `s02-02` (chỉ mục) | $\widehat s$ | — |
| xác minh | verification | `s01-02` | `s02-05` (XÁC-MINH) | $\widehat R$ | — |
| ứng viên giả | false positive | `s01-02` (Nhắc lại) | `s03-08`, `s06-02` | — | — |
| tập ứng viên; cặp ứng viên; tạo ứng viên | candidate pair; candidate generation | `s01-06` (H23, công thức $\widehat R=\mathcal C\cap R_t$); `s01-08` (tiêu đề cột) | `s02-04` (định nghĩa $\mathcal C$), `s02-05` | $\mathcal C$; $K=\lvert\mathcal C\rvert$ (`s02-05`) | — |
| số lượt phát cặp | — | `s02-05` (Đầu ra) | `s02-06`, `s02-11`, `s03-07`, `s04-07` | $Q$ | — |
| cặp bỏ sót | false negative (ghi chú diễn giả `s01-02`) | `s01-06` ("xác suất sót") | `s02-09`, `s06-01`, `s07-11` | — | — |
| phân dải; dải | banding; band | `s02-04` (tiêu đề, định nghĩa); "dải" từ `s02-01` | `s02-05`, `s04-05`, `s06-03` | $b$, $r$, $j$ | $r$: `\tA`; $b$: `\tB` |
| bộ của cột; khóa dải | — | `s02-04` | `s02-05` (KHÓA-DẢI) | $z_{j,c}$, $(j,z_{j,c})$ | — |
| thùng; bảng băm | bucket (`s01-02`); hash table (ghi chú diễn giả) | `s01-02` (Nhắc lại) | `s02-02`, `s02-05`, `s04-06` | $B$ | — |
| thời gian một lần tính Jaccard | — | `s02-11` (Mô hình) | `s06-04` | $T_J$ | — |
| thời gian một hàm; một khoảng cách | — | `s04-11` (Mô hình) | `s06-04` | $T_h$; $T_d$ | — |
| xác suất thành ứng viên | — | `s02-09` | `s03-01`, `s03-07` | $P_{b,r}(s)$ | $s$: `\tC` |
| đường xác suất | S-curve | `s03-01` | `s07-02` | — | — |
| ngưỡng một nửa | — | `s03-02` | `s03-04`, `s06-02` | $s_{1/2}$ | — |
| độ đo khoảng cách | distance measure | `s01-09` | `s04-01` | $d$ | — |
| khoảng cách $L_q$, Euclid | $L_q$ distance, Euclidean distance | `s04-01` | `s05-08` | $\lVert x-y\rVert_q$ | — |
| khoảng cách Jaccard | Jaccard distance | `s04-01` | `s04-02`, `s06-06` | $d_J$ | — |
| khoảng cách góc | angular distance | `s04-01` | `s05-04` | $\theta$ | $\theta$: `\tD` |
| độ tương đồng cosin | cosine similarity (ghi chú diễn giả) | `s04-01` (ghi chú diễn giả) | — | $\cos\theta$ | — |
| khoảng cách Hamming | Hamming distance | `s04-01` | `s05-01` | $d_H$ | — |
| họ $(d_1,d_2,p_1,p_2)$-nhạy cảm | $(d_1,d_2,p_1,p_2)$-sensitive family | `s04-03` | `s04-04`, `s05-02` | $\mathcal H$, $p_1$, $p_2$ | — |
| phép ghép đồng thời; phép ghép ít nhất một | AND-construction; OR-construction | `s04-05` | `s04-10`, `s06-06` | $r$, $b$ | $r$: `\tA`; $b$: `\tB` |
| họ chọn tọa độ | bit-sampling family | `s05-02` | `s06-03` | $f_i$ | — |
| hàm dấu; họ siêu phẳng ngẫu nhiên; pháp tuyến | sign function; random hyperplane; normal vector | `s05-03` | `s05-04` | $h_v$, $v$ | — |
| đẳng hướng | isotropic | `s05-03` | `s05-04` | — | — |
| chữ ký dấu | — | `s05-06` | `s05-07` | $\sigma(x)$, $m$, $\kappa$ | — |
| họ chiếu có dịch; độ dài thùng | random projection with shift (tiêu đề); bucket width (ghi chú diễn giả) | `s05-09` | `s05-10` | $h_{u,\delta}$, $a$, $u$, $\delta$, $\ell$ | — |

Không dùng trên mặt trang: "đáp án", "vector" ngoài ngoặc, "bucket" và "band" ngoài ngoặc, "phân bố", "sketch", "AND-construction" trong tiêu đề.

## 4. Listing, công thức trung tâm, kết quả chính

### 4.1 Listing

| Trang | Thủ tục (tên trên listing và trong ghi chú) | Khối ghi chú | Hàm Python của gói | Số dòng | Bố cục |
|---|---|---|---|---|---|
| `s02-05` | PHÂN-DẢI-VÀ-XÁC-MINH; LẬP-THÙNG; KHÓA-DẢI; PHÁT-CẶP; XÁC-MINH | Thuật toán 06.6 | `phan_dai_va_xac_minh`, `lap_thung`, `khoa_dai`, `phat_cap`, `xac_minh` | 6; 7; 2; 4; 6 | hai cột: trái PHÂN-DẢI-VÀ-XÁC-MINH và LẬP-THÙNG (6 + 1 + 7 = 14 dòng, dài nhất 33 ký tự), phải KHÓA-DẢI, PHÁT-CẶP, XÁC-MINH (2 + 1 + 4 + 1 + 6 = 14 dòng, dài nhất 33 ký tự); mỗi cột ≤ 34 ký tự (vòng 3, bài học deck Bài 08) |
| `s03-04` | CHỌN-SỐ-DẢI; NGƯỠNG-MỘT-NỬA | Thuật toán 06.13 | `chon_so_dai`, `nguong_mot_nua` | 9; 2 | một cột, 12 dòng (9 + 1 + 2), dài nhất 63 ký tự |
| `s04-06` | TẠO-ỨNG-VIÊN-THEO-HỌ; RÚT-HÀM; KHÓA-HỌ | Thuật toán 06.23 | `tao_ung_vien_theo_ho`, `rut_ham`, `khoa_ho` (gọi lại `phat_cap`, `xac_minh`) | 10; 4; 3 | hai cột: trái TẠO-ỨNG-VIÊN-THEO-HỌ (10 dòng; XÁC-MINH một lời gọi), phải RÚT-HÀM, KHÓA-HỌ và hai dòng nối về PHÁT-CẶP, XÁC-MINH (4 + 1 + 3 + 1 + 2 = 11 dòng); dài nhất 34 và 33 ký tự, mỗi cột ≤ 34 ký tự (vòng 3) |
| `s05-06` | CHỮ-KÝ-DẤU; ƯỚC-LƯỢNG-GÓC | Thuật toán 06.31 | `chu_ky_dau`, `uoc_luong_goc` | 5; 3 | một cột, 9 dòng, dài nhất 46 ký tự (vòng 3) |

Người viết deck chép listing từ khối thuật toán của ghi chú, giữ tên thủ tục, tên biến và nhãn bước `▷ …` (chú thích đặt sát lệnh, không căn cột xa, để cột hai cột ≤ 34 ký tự, mỗi cột ≤ 14 dòng; khi chú thích làm dòng dài hơn, đặt nó ở dòng tiêu đề thủ tục); số dòng ở bảng là số dòng của listing trong mục 6 (dòng tiêu đề thủ tục tính); mọi cột ≤ 14 dòng kể cả dòng trống. Tên tệp Python của từng hàm kiểm bằng `grep -n "def " materials/lec-06/code/*.py` trước khi ghi vào ghi chú diễn giả.

### 4.2 Công thức trung tâm (NT31)

Mỗi mạch nội dung có ít nhất một công thức trung tâm (cột "Loại": trung tâm) đủ bốn thành phần: nhãn `\underbrace` (hay `\overbrace`) với dòng `.formula-legend`, dòng thay số từ ví dụ của mạch, dòng "**Trực quan.**", ≤ 4 thành phần có nhãn. Các công thức khác có nhãn và chú giải, không bắt buộc dòng trực quan.

| Công thức | Trang | Loại | Chú giải (mỗi nhãn ≤ 6 âm tiết) | Dòng thay số (ví dụ của mạch) | Trực quan |
|---|---|---|---|---|---|
| $\tC{s}\cdots\tC{s}=\tC{s}^{\,\tA{r}}$ | `s02-01` | phụ | (1): $r$ hàng độc lập, mỗi hàng trùng với xác suất $s$ (vòng 2; một nhãn, dài hơn 6 âm tiết vì mang lý do của chứng minh) | năm hàng: cặp $0{,}8$ gấp 135 lần cặp $0{,}3$, chỉ còn $1/3$ (H26) | — |
| $P_{b,r}(s)=1-\bigl(1-\tC{s}^{\,\tA{r}}\bigr)^{\tB{b}}$ | `s02-09` | trung tâm mạch 2 | (1): khác ở một dải; mũ $b$: dải độc lập | cặp $(1,4)$, $(2,2)$: $1-(5/9)^2=56/81$ | $r$ lớn hạ mọi cặp, cặp xa nhanh hơn; $b$ lớn nâng mọi cặp |
| $s_{1/2}=\bigl(1-2^{-1/\tB{b}}\bigr)^{1/\tA{r}}<(1/\tB b)^{1/\tA r}$ | `s03-02` | trung tâm mạch 3 | (1) một dải trùng, mũ $1/r$: về một hàng; (2) trung bình một dải trùng | $(20,5)$: $0{,}5087$; xấp xỉ $0{,}5493$ | $r$ tăng, dải khó trùng: $s_{1/2}$ từ $0{,}51$ lên $0{,}76$ |
| $\mathbb E[K]=\sum P_{b,r}(s_{cc'})$, $\mathbb E[Q]=\tB b\sum s_{cc'}^{\,\tA r}$ | `s03-07` | phụ | (1) vào $\mathcal C$; (2) trùng một dải; (3) mỗi dải một lượt | bốn tập, $(2,2)$: $1{,}1007$, $1{,}3161$ | $(1,4)$ góp $0{,}889$ vào $Q$, $0{,}691$ vào $K$ |
| $d_J=1-\mathrm{SIM}=\Pr[h_\pi(S)\ne h_\pi(T)]$ | `s04-02` | phụ | (1): khoảng cách; (2): xác suất khác MinHash | $S_1$, $S_4$: $1/3$ | MinHash khác khi $\mathrm c$ đứng đầu $S_1\cup S_4$ |
| $p\mapsto p^{\tA r}$; $p\mapsto1-(1-p)^{\tB b}$ | `s04-10` | trung tâm mạch 4 (có dòng "Chứng minh.") | (1) cả $r$ hàm trùng; (2) một trong $b$ trùng | bốn véc-tơ bit, $(2,2)$: $(1,3)$, $d_H=1$: $0{,}8\to0{,}64\to0{,}8704$; $(1,2)$, $d_H=3$: $0{,}4\to0{,}16\to0{,}2944$ | hiệu $0{,}4$ nở thành $0{,}58$ |
| $\Pr_i[f_i(x)=f_i(y)]=1-d_H(x,y)/D$ | `s05-02` | phụ | (1): số vị trí khác | $D=5$, $(1,3)$: $(1;\,3;\,0{,}8;\,0{,}4)$, bộ của bốn véc-tơ bit | mỗi vị trí khác tách cặp; RÚT-HÀM chọn $i$ đều, có hoàn lại |
| $\Pr_v[h_v(x)=h_v(y)]=1-\tD{\theta}/\pi$ | `s05-04` | trung tâm mạch 5 | (1): xác suất bị tách | hai véc-tơ bốn chiều, $\theta\approx0{,}664$ ($38{,}05^\circ$): $1-0{,}211=0{,}789$; bộ tham số $(\pi/6,\pi/2,5/6,1/2)$ | góc càng nhỏ, càng ít siêu phẳng tách |
| $(a/2,2a,1/2,1/3)$-nhạy cảm | `s05-10` | phụ | (1) gần: $\ge1/2$; (2) xa: $\le1/3$ | $a=2$: cặp cách $\le1$, cặp cách $\ge4$ (ghi chú diễn giả, vòng 2) | — (dòng *Cặp xa* của `s05-11` mang ý trực quan) |
| $h_{u,\delta}(x)=\lfloor(u\cdot x+\delta)/a\rfloor$ | `s05-09` | phụ | (1) hình chiếu; (2) dời biên | $(\pm0{,}25,0)$, $u=(1,0)$, $a=1$: $\delta=0{,}5$ chung thùng, $\delta=0{,}1$ tách | — (H16) |
| Bổ đề: $\max(0,1-\ell/a)$ | `s05-10` | phụ | câu bổ đề | $(\pm0{,}25,0)$, $u=(1,0)$, $a=1$: $\ell=0{,}5$, chung thùng $0{,}5$ (mặt trang, vòng 2) | — |

### 4.3 Kết quả chính

| Kết quả | Trang | Loại | Giả thiết không được bỏ |
|---|---|---|---|
| Mệnh đề 06.4 (trùng cả một dải) | `s02-01` | phụ | $r$ hoán vị chọn đều, độc lập |
| Mệnh đề 06.7 (tính đúng PHÂN-DẢI-VÀ-XÁC-MINH) | `s02-08` | chính | bảng so khóa đầy đủ $(j,z)$; tập khác rỗng |
| Định lý 06.8, Hệ quả 06.9 | `s02-09`, `s02-10` | chính | $n=br$ hoán vị đều, độc lập; cặp cố định |
| Mệnh đề 06.10 (chi phí) | `s02-11` | phụ | kỳ vọng theo hàm băm của bảng |
| Mệnh đề 06.12 (tăng, $s_{1/2}$, xấp xỉ) | `s03-02`, `s03-03` | chính | $b$, $r$ nguyên dương |
| Mệnh đề 06.14 ($\mathbb E[K]$, $\mathbb E[Q]$) | `s03-07` | phụ | như Định lý 06.8 |
| Mệnh đề 06.17, Định nghĩa 06.20, Hệ quả 06.21 | `s04-02` … `s04-04` | phụ | MinHash theo hoán vị đều; $d_1<d_2$, $p_1>p_2$ |
| tính đúng Thuật toán 06.23 | `s04-09` | chính | bảng $F$ rút một lần, dùng chung |
| Mệnh đề 06.24 (bộ tham số sau ghép) | `s04-10` | chính | các hàm rút độc lập |
| Mệnh đề 06.28 (họ chọn tọa độ) | `s05-02` | phụ | $i$ đều; rút có hoàn lại |
| Định lý 06.30 (xác suất cùng dấu) | `s05-04`, `s05-05` | chính | $v$ đẳng hướng, dùng chung cho $x$, $y$ |
| Bổ đề 06.33, Định lý 06.34 | `s05-10`, `s05-11` | chính | $\delta$ đều trên $[0,a)$ (cận gần); $D=2$; $u$ đều |
| Mệnh đề 06.35 (chi phí ba họ) | `s05-12` | phụ | hàm dùng chung cho mọi điểm |

Kết quả chính có trang tính đúng, trang ý tưởng chứng minh hay dòng "**Chứng minh.**" trên trang của nó (Mệnh đề 06.24 ở `s04-10`); kết quả phụ có dòng "**Chứng minh.**" (`s02-01`) hay lý do một câu ở ghi chú diễn giả.

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới là SVG `*-slide.svg` trong `2627-1/img/lec-06/`, `role="img"`, `<title>` và `alt`, chữ ≥ 18 px ở kích thước hiển thị (đo theo `object-fit: contain`, bài học Bài 13); bộ sinh ở `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-06/` (`generate_svg.py` có sẵn; thêm hàm mới, không sửa tay SVG). **Mọi nhãn trong SVG ≤ 5 âm tiết** (một công thức nội dòng tính một), vì NT17 cộng đủ âm tiết của nhãn dài hơn 5 vào số đếm; bộ kiểm nhãn của storyboard ở mục 10. Cột "Khẳng định" là câu trên mặt trang (chữ HTML, đã tính trong số đếm của mục 6), không phải chữ trong SVG. Phần tô dùng viền đậm và nhãn chữ, không chỉ màu; màu đại lượng theo mục 3; dấu thập phân phẩy trong mọi nhãn. Hình của ghi chú giữ nguyên (NT25); bản `-slide.svg` vẽ lại cùng dữ liệu. Hình chồng lớp (lớp CSS do người viết deck đề xuất, mục 2): các lớp `-run-k.svg` cùng `viewBox` với lớp 0, nền trong suốt, mỗi lớp chỉ thêm phần mới của một bước.

| Mã | Tệp | Trang | Loại NT30 | Nội dung và nhãn | Phần tô | Khẳng định (dòng trên mặt trang, mục 6) |
|---|---|---|---|---|---|---|
| H1 | `bai-toan-kho-slide.svg` | `s01-05` | quá trình | hàng nhạt «$10^5$ tài liệu» → «$5\cdot10^9$ cặp» → «21 phút»; hàng đậm «$10^6$ tài liệu» → «$5\cdot10^{11}$ cặp» → «1,48 ngày»; nhãn mũi tên «256 phép so», «1 ns mỗi phép»; ngoặc «gấp 100 lần» | ô «$5\cdot10^{11}$ cặp» | "So chữ ký mọi cặp: $1{,}48$ ngày, gấp 100 lần kho $10^5$ tài liệu." |
| H23 | `ba-vung-cap-slide.svg` | `s01-06` | cấu trúc | hai vòng «$\mathcal C$», «$R_t$»; giao «giữ»; $\mathcal C$ ngoài $R_t$ «ứng viên giả», «xác minh loại»; $R_t$ ngoài $\mathcal C$ «bỏ sót», «mất hẳn» | vùng bỏ sót (viền đứt) | công thức $\widehat R=\mathcal C\cap R_t$ và dòng "**Đầu ra:** $\widehat R$; xác suất sót tính từ $s$." |
| H24 | `truc-ba-vung-slide.svg` | `s01-09` | cấu trúc | trục «khoảng cách $d$», vạch «$d_1$», «$d_2$»; ba đoạn «hay vào $\mathcal C$», «không ràng buộc», «hiếm vào $\mathcal C$»; nhãn «ít lần tính $d$» | đoạn giữa (viền đứt) | "**Đầu ra:** $\widehat R$, các cặp của $\mathcal C$ có $d\le d_1$." |
| H25 | `ba-diem-goc-slide.svg` | `s01-10` | so sánh | gốc «$O$»; tia «$x$», «$2x$» nhãn «cùng hướng»; tia «$y$», góc «$38^\circ$»; đoạn «cách 6», «cách 9,27» (đúng tỉ lệ) | hai đoạn khoảng cách | "Góc: $2x$ gần $x$ hơn; Euclid: $y$ gần $x$ hơn; Jaccard không phân biệt." |
| H26 | `luy-thua-dai-slide.svg` | `s02-01` | so sánh | trục «$r$» 1..5, thang log; đường «$s=0{,}8$» qua $0{,}8$ … $0{,}33$, đường «$s=0{,}3$» (nét đứt) qua $0{,}3$ … $0{,}0024$; tại $r=5$ ngoặc «gấp 135 lần», chấm «chỉ còn 1/3» | ngoặc tại $r=5$ | "Một dải tách hai cặp 135 lần; cặp gần chỉ còn $1/3$." |
| H3 | `y-tuong-phan-dai-slide.svg` | `s02-02` | quá trình | ma trận $\mathrm{SIG}$ cắt thành «dải 1» … «dải $b$», mỗi dải «$r$ hàng»; mỗi dải một «bảng thùng»; mũi tên về «hợp», rồi «xác minh» | một thùng hai cột ở dải 1 | "Chung thùng ở một dải là đủ." |
| H2 | `nam-cot-dai-slide.svg` | `s02-03` | cấu trúc | năm cột bộ ba $(1,3,0)$, $(0,2,1)$, $(0,1,3)$, $(0,2,1)$, $(2,2,1)$, nhãn «cột 1» … «cột 5»; bốn thùng; thùng $(0,2,1)$ chứa «2», «4»; «khác hàng đầu» trên cột 5 | thùng $(0,2,1)$ | "Chỉ cột 2 và 4 trùng cả ba hàng: chung thùng, thành cặp ứng viên." |
| H4 | `thung-bon-tap-slide.svg` + `-run-1..4.svg` | `s02-06` | trạng thái, chồng lớp | lớp 0 chữ ký bốn hàng, «dải 1», «dải 2», hai bảng thùng rỗng; lớp 1 thùng dải 1; lớp 2 «phát cặp» $(1,4)$; lớp 3 thùng dải 2, «$(1,4)$ khác ở dải 2»; lớp 4 «xác minh», «1 lần Jaccard», «xét mọi cặp: 6» | thùng $(1,0)$ của dải 1 | fragment 3–5 và "**Lời giải:** $\widehat R=\{(1,4)\}$" |
| H5 | `ba-buoc-xac-suat-slide.svg` | `s02-10` | quá trình | hai hàng ô; mũi tên «5 hàng», «20 dải», «lấy phần bù»; hàng «$s=0{,}8$»: $0{,}33$ → $0{,}000356$ → $0{,}9996$; hàng «$s=0{,}3$»: $0{,}0024$ → $0{,}9525$ → $0{,}0475$; ô cuối «gần như chắc», «sót» | hai ô cuối | ba bước *Một dải*, *Mọi dải*, *Biến cố bù* |
| H6 | `duong-xac-suat-slide.svg` | `s03-01` | so sánh | trục $s$, $P$ từ 0 tới 1; vạch ngang nét đứt «$P=1/2$»; vạch đứng «$t=0{,}8$»; hai miền nhạt «nên ngoài $\mathcal C$», «nên trong $\mathcal C$»; bậc thang nét chấm «lý tưởng»; đường «$(20,5)$» nét liền, «$(10,10)$» nét đứt; tại $s=0{,}6$ chấm $0{,}80$, $0{,}06$ nhãn «ứng viên giả»; tại $s=0{,}8$ chấm $0{,}9996$, $0{,}68$ nhãn «sót 32%»; hai dấu «$s_{1/2}$» tại $0{,}51$, $0{,}76$ | hai chấm ở $s=0{,}6$ | "$t=0{,}8$: cặp $s=0{,}6$ vẫn vào $\mathcal C$ với xác suất $0{,}80$, $0{,}06$." |
| H7 | `kho-mot-trieu-slide.svg` | `s03-08` | so sánh | hai thanh thang log «mọi cặp» $5\cdot10^{11}$, «ứng viên giả» $\le10^8$ (viền đứt, «cận trên»); mũi tên «$\times2\cdot10^{-4}$»; nhãn «$10^5$ phép/cặp»; dưới thanh «tới 579 ngày», «tới 2,8 giờ» | thanh ứng viên giả | "Ứng viên giả kỳ vọng $\le10^8$, xác minh $2{,}8$ giờ." |
| H8 | `mien-gan-xa-slide.svg` | `s04-03` | so sánh (đồ thị) | trục ngang «$d$» trên $[0,1]$, trục dọc «xác suất trùng»; đường chéo xuống «MinHash: $1-d$»; vạch đứng «$d_1=0{,}3$», «$d_2=0{,}6$»; miền gần nền nhạt «$\ge0{,}7$», miền giữa viền đứt «không cận», miền xa «$\le0{,}4$»; chấm $(0{,}1;0{,}9)$ «cận, không phải giá trị» | miền giữa (viền đứt) | hai kéo theo của định nghĩa (công thức hiển thị) |
| H9 | `ghep-nhom-slide.svg` | `s04-05` | cấu trúc | dải trên «một hàm» với nhãn «gần $0{,}8$, xa $0{,}4$»; $b$ hàng, mỗi hàng $r$ ô «$h_{j,i}$» vào ô «một khóa» («đồng thời»); các khóa vào «ứng viên» («ít nhất một»); nhãn «nhóm = dải», «hàm = hàng» | ô «một khóa» của nhóm 1 | "Phân dải: đồng thời $r$ hàng, ít nhất một $b$." |
| H10 | `bon-vec-to-bit-slide.svg` + `-run-1..4.svg` | `s04-07` | trạng thái, chồng lớp | lớp 0 bốn véc-tơ bit, «hàm $i$: tọa độ $i$»; lớp 1 cột 1, 3 «nhóm 1», cột 2, 5 «nhóm 2»; lớp 2 thùng nhóm 1, mũi tên mẫu $x_4=00101$ → $(1,0,1)$; lớp 3 thùng nhóm 2; lớp 4 bốn cặp phát, $d_H$: 3, 1, 2, 1, hai cặp «giữ», hai cặp «giả» | hai thùng nhiều điểm | fragment 4–5 và "**Lời giải:** $\widehat R=\{(1,3),(1,4)\}$" |
| H11 | `hai-thu-tu-ghep-slide.svg` | `s04-12` | so sánh | hai đường «$1-(1-p^4)^4$», «$(1-(1-p)^4)^4$», đường chéo «một hàm» với chấm $0{,}8$, $0{,}4$; bốn chấm $0{,}8785$, $0{,}0985$, $0{,}9936$, $0{,}5740$ | hai chấm của thứ tự 1 | "Thứ tự 1 … cách $0{,}78$", "Thứ tự 2 … cách $0{,}42$" |
| H12 | `chon-toa-do-slide.svg` | `s05-01` | so sánh | $x=10101$, $y=11110$ xếp chồng, cột 1..5; cột 1, 3 «trùng»; cột 2, 4, 5 «khác» | hai cột trùng | "$x_i=y_i$ với xác suất $2/5=1-3/5$" |
| H13 | `phap-tuyen-dau-slide.svg` | `s05-03` | cấu trúc | đường «$v\cdot x=0$», pháp tuyến «$v$»; nửa «dấu $+$», nửa «dấu $-$»; cặp góc nhỏ cùng phía «cùng dấu»; cặp góc tù hai phía «bị tách» | cặp bị tách | định nghĩa $h_v(x)=\operatorname{sign}(v\cdot x)$ và dòng "mọi hướng như nhau" |
| H14 | `goc-tach-slide.svg` | `s05-05` | cấu trúc | đường tròn đơn vị, $x$, $y$, góc «$\theta$»; hai đường nét đứt «$\perp x$», «$\perp y$», cung nhỏ «$\theta$» giữa chúng; hai cung đối nhau «khác dấu»; phần còn lại «cùng dấu» | hai cung khác dấu | "**Lời giải:** $\perp x$, $\perp y$ lệch nhau $\theta$." |
| H15 | `bien-co-dinh-slide.svg` | `s05-08` | so sánh | trục chiếu, biên cách 1; biên tại 0 «biên cố định»; hình chiếu $-0{,}25$, $0{,}25$ hai bên, «cặp gần», «tách khi $u_1\ne0$» | biên tại 0 | "Biên cố định tại 0, $a=1$: $(\pm0{,}25,0)$, cách $0{,}5$, khác thùng khi $u_1\ne0$." |
| H16 | `chia-khoang-dich-slide.svg` | `s05-09` | cấu trúc | trục chiếu, biên dời theo «$\delta$», đoạn «rộng $a$»; hai hình chiếu cách «$\ell$», ngoặc «$\ell/a$: tách»; một biên ở hai vị trí dịch, trong và ngoài đoạn | đoạn $\ell$ | "Cặp $(\pm0{,}25,0)$ …: $\delta=0{,}5$ chung thùng, $\delta=0{,}1$ tách." |
| H17 | `hinh-chieu-euclid-slide.svg` | `s05-11` | cấu trúc | đoạn $x$–$y$ «$\rho$»; trục «$u$»; góc «$\varphi$»; «$\ell=\rho\cos\varphi$»; nửa vòng hướng $u$, vạch $\pi/3$, $\pi/2$, cung $(\pi/3,\pi/2]$ «một phần ba» | cung $\varphi>\pi/3$ | bước *Cặp xa*: "$\varphi$ đều trên $[0,\pi/2]$ nên xác suất $\le1/3$" |
| H21 | `pheu-tra-loi-slide.svg` + `-run-1..2.svg` | `s06-01` | quá trình, chồng lớp | lớp 0 «$5\cdot10^{11}$ cặp», nhánh «so chữ ký» → «1,48 ngày», «xác minh hết» → «579 ngày»; lớp 1 phễu «phân dải $(20,5)$» → «$\le10^8$ giả», «cận trên», thẻ «$s\le0{,}1$»; lớp 2 «xác minh» → «2,8 giờ», «sót 0,04%» | phễu và ô «$\le10^8$ giả» | "**Kết luận:** được, nếu hoán vị đều, độc lập và cặp xa có $s\le0{,}1$." |
| H22 | `cay-chon-ho-slide.svg` | `s06-03` | cấu trúc | gốc «dữ liệu»; nhánh «tập» → «MinHash»; «véc-tơ bit» → «chọn tọa độ»; «hướng» → «siêu phẳng»; «Euclid» → «chiếu có dịch», thẻ «chỉ $D=2$»; «chuỗi» → ô viền đứt «chưa có»; mỗi lá công thức xác suất và số của ví dụ trong bài | ô «chưa có» | "Phân dải là khung này với họ MinHash, $p=s$." |
| H-R1b | `ba-duong-de-slide.svg` | `s07-03` | so sánh | khung của H-R2; ba đường theo công thức, 27 chấm của `s07-02`, mức «1/2»; không chấm $s_{1/2}$ (vòng 2) | đoạn «dốc nhất» của $(50,5)$ | "**Nhắc lại:** $s_{1/2}$ là chỗ đường xác suất cắt mức một nửa; đọc trên hình rồi tính chính xác." |
| H-R2 | `nguong-mot-nua-bai-tap-slide.svg` | `s07-04` | so sánh | ba đường «(10,3)», «(20,6)», «(50,5)» khác kiểu nét, qua 27 giá trị của `s07-02`; mức «1/2»; chấm «$s_{1/2}$» và chấm «xấp xỉ» trên mỗi đường | ba đoạn trên trục $s$ giữa chân hai vạch đứng, nhãn «0,058», «0,038», «0,033» (vòng 2) | "Xấp xỉ cho ngưỡng cao hơn: CHỌN-SỐ-DẢI dùng NGƯỠNG-MỘT-NỬA." |
| H-R3 | `chuoi-ghep-de-slide.svg` | `s07-05` | quá trình | hộp «đồng thời $k$» ghi «$q^k$», «ít nhất một $k$» ghi «$1-(1-q)^k$»; bốn hàng (a)–(d) của đề; không chứa kết quả | — | "Áp từ trái sang phải; tìm xác suất trùng sau mỗi chuỗi (a)–(d) của hình." |
| H-R5 | `goc-uoc-luong-slide.svg` | `s07-08` | so sánh | trục góc $0^\circ$–$180^\circ$, năm vạch «$\kappa=0$» … «$\kappa=4$»; ba hàng cặp; chấm rỗng «thật», chấm đặc «ước lượng» | mũi tên từ góc thật tới ước lượng | "$m=4$: bậc $45^\circ$; mịn hơn cần thêm pháp tuyến." |
| H-R6 | `ba-truc-hai-thung-slide.svg` | `s07-10` | trạng thái | ba trục, biên $a=1$ mảnh, $a=2$ đậm; chấm «1», «2», «3» theo tọa độ; khung quanh nhóm chung thùng | nhóm chung thùng | "*phát cặp*, $a=1$: $(1,2)$, cách $\sqrt2$." và "$a=2$: cả ba; $(2,3)$ cách $\sqrt{21}$." |
| H-R7 | `luoi-van-tay-slide.svg` | `s07-11` | cấu trúc | lưới 6×6, ba ô «ba ô»; ảnh A đủ ba ô «vào thùng»; ảnh B thiếu một ô «không vào»; «mỗi ô: 0,2», «cùng ngón: 0,8» | ba ô của hàm | "Một hàm chọn ba ô; ảnh vào thùng khi có điểm ở cả ba ô." |

Hai mươi chín hình mới (vòng 1 và vòng 2, theo nhận xét vòng rà độc lập): H1–H17 (H6, H8, H15 vẽ lại; H15 đổi tệp thành `bien-co-dinh-slide.svg`), H21–H26 cho mạch 1, 2 và Tổng kết, H-R1b, H-R2, H-R3, H-R5, H-R6, H-R7 cho recitation. Cộng 10 tệp lớp chạy tay (H4: 4, H10: 4, H21: 2). Không vẽ: H18, H19, H20 của bản nháp (bỏ ở cổng); H27 (đường $P_{2,2}$ ở `s02-09`, vượt trần 30); H-R1 (gộp vào H-R2; vòng 2 tách lại phần đề thành H-R1b ở `s07-03`, không chấm lời giải); H-R4 và H-R8 (trang vượt trần khi có hình). Số hình mỗi mạch: 1: 4; 2: 5; 3: 2; 4: 4; 5: 6; Tổng kết: 2; recitation: 6.

**Vòng 2.** Bảng trên giữ đặc tả vòng 1; nhãn và phần vẽ thêm ở vòng 2 ghi trong trường **Hình:** của từng trang ở mục 6, và trường đó là bản người vẽ dùng: H1 (nhánh «Jaccard tập gốc» → «579 ngày»), H3 (vẽ lại: một dải trùng là đủ, «trượt: 0,67»), H4 («$Q$ giữ 1», «một lần rút»), H6 («$P=1-(1-s^r)^b$», «cách 0,04»), H7 («Jaccard tập gốc», «1 ns/phép»), H8 («xác suất theo $h$», ba vùng của H24), H9 (chuỗi ba cột «một hàm» → «đồng thời 2» → «ít nhất một 2», «hiệu 0,4», «hiệu 0,58»), H10 (khóa «$(1\mid0,1)$», «không cặp lặp», «không sót»), H11 (giá trị trung gian của cặp xa, «xa đã lên 0,87», «cài bằng giao»), H13 (quạt 12 đường, «2/12 tách», «9/12 tách»), H14 (pháp tuyến mẫu, «$v\cdot x>0$», «$v\cdot y<0$»), H15 («$\pm0{,}25u_1$»), H16 («$\delta=0{,}1$», «$\delta=0{,}5$», «một hàm: $(u,\delta)$», «khóa: $r$ số thùng»), H21 (thẻ chi phí từng nhánh), H22 (biểu tượng lá, bốn ô của TẠO-ỨNG-VIÊN-THEO-HỌ), H23 («mọi cặp $\binom C2$», «tạo ứng viên», «xác minh»), H24 («xác suất đổi dần»), H25 («0,664 rad»), H26 («gấp 2,7 lần», «một hàng»), H-R2 (sửa hình học), H-R5 («$\cos=7/27$», «$z=-y$»). H1 chỉ vẽ bài toán (số tài liệu, số cặp, thời gian), không vẽ khung tạo ứng viên (quyết định cổng). Trang ▶ `s03-05`, `s05-07` dùng bảng HTML có hàng fragment; `s01-07` dùng bảng sáu cặp có hàng fragment.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên; loại NT30; nguồn trong ghi chú; mặt trang (chữ trong ngoặc kép thẳng là chữ trên trang); hình hay fragment; tóm tắt ghi chú diễn giả; quyết định; số đếm (số đo của bộ đếm mục 10), `note-topic-id`, mục tiêu phục vụ.

### Mạch 1 — Mở đầu: hai bài toán tìm cặp gần

#### `lec06-s01-01` — Bìa

- **Mạch / bước:** 1, khung NT11.
- **Mặt trang:**
  - tiêu đề `h1`: "Bài 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ"
  - luận điểm (một dòng, 13 âm tiết): "Ghép nhiều hàm băm để cặp gần chung thùng, cặp xa thì không."
  - dòng nguồn: "Theo MMDS, Chương 3 (mmds.org)"
- **Ghi chú diễn giả:** luận điểm đúng cho mọi thuật toán của bài: phân dải băm mỗi cột $b$ lần, mỗi lần theo một dải; TẠO-ỨNG-VIÊN-THEO-HỌ băm mỗi điểm bằng $b$ nhóm hàm của một họ nhạy cảm; ba họ của mạch 5 là các hàm băm cho Hamming, góc và Euclid; CHỌN-SỐ-DẢI chọn số lần băm và độ dài khóa. Cơ chế: cặp gần có cùng giá trị băm với xác suất cao hơn cặp xa; ghép đồng thời nhiều hàm hạ xác suất của cặp xa, ghép ít nhất một nhiều nhóm giữ cặp gần, và cặp chỉ cần chung thùng một lần để được xác minh. Tên tiếng Anh: locality-sensitive hashing (LSH). Nguồn: ghi chú Bài 06, phần mở đầu; MMDS §3.4–§3.7.
- **Quyết định:** sửa (vòng 1: luận điểm nói cả hai vế, cặp gần và cặp xa). **Số đếm:** không tính (bìa). **Mục tiêu:** —.

#### `lec06-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** 1, khung NT11.
- **Mục đích:** nhắc kết quả Bài 01, Bài 05 dùng lại; quy ước ký hiệu.
- **Việc của sinh viên:** nhớ lại chữ ký, xác suất trùng MinHash và bước xác minh.
- **Loại NT30:** chữ (danh sách nhắc lại).
- **Nguồn:** ghi chú, "Kiến thức tiên quyết", "Bảng ký hiệu".
- **Mặt trang:**
  - "**Nhắc lại:**"
  - công thức hiển thị: $\mathrm{SIM}(S,T)=\frac{\lvert S\cap T\rvert}{\lvert S\cup T\rvert},\qquad\Pr_\pi\bigl[h_\pi(S)=h_\pi(T)\bigr]=\mathrm{SIM}(S,T)$
  - "Chữ ký $\mathrm{SIG}$ cỡ $n\times C$; xác minh (verification) loại ứng viên giả (false positive)."
  - "$\widehat s$: tỉ lệ hàng trùng; chỉ mục băm gom khóa trùng vào một thùng (bucket)."
  - "Chỉ số từ 1; góc theo radian."
- **Ghi chú diễn giả:** xác suất trùng là Định lý 05.16; chữ ký là Định nghĩa 05.12, 05.13; xác minh là Mệnh đề 01.16, với ứng viên giả (false positive) và cặp bỏ sót (false negative) theo đoạn sau Ví dụ 01.9. Chỉ mục băm (Định nghĩa 01.8, Ví dụ 01.5) gom bản ghi cùng khóa vào một thùng (bucket); mạch 2 dùng lại ý này. Thủ tục trộn (Bổ đề 01.14) tính Jaccard với không quá $\lvert S\rvert+\lvert T\rvert$ phép so. MMDS viết khoảng cách Hamming là $h(x,y)$; ở bài này $h$ luôn là hàm băm, khoảng cách Hamming là $d_H$. Quy ước $\operatorname{sign}(0)=+1$ dùng ở mạch 5. Nguồn: ghi chú Bài 06, "Kiến thức tiên quyết", "Bảng ký hiệu".
- **Quyết định:** thêm. **note-topic-id:** `lec-06-topic-01`. **Mục tiêu:** —.

#### `lec06-s01-03` — Mục tiêu học tập

- **Mạch / bước:** 1, khung NT11, NT34.
- **Mặt trang:** danh sách đánh số (`<ol>`), mỗi dòng ≤ 12 âm tiết (NT34); mục tiêu 1–4, 6 đúng nguyên văn ghi chú, mục tiêu 5 rút gọn (mục 13):
  - "Lập vết phân dải chữ ký và xác minh ứng viên"
  - "Tính xác suất, số ứng viên và chi phí"
  - "Chọn số dải và số hàng theo ngưỡng"
  - "Tính bộ tham số của họ sau phép ghép"
  - "Chứng minh xác suất cùng dấu theo góc"
  - "Chọn họ băm theo độ đo của dữ liệu"
- **Ghi chú diễn giả:** mục tiêu 1–3 thuộc bài toán 1 (mạch 2, 3), mục tiêu 4–6 thuộc bài toán 2 (mạch 4, 5). Mỗi mục tiêu có trang giảng và bài tập riêng (bảng "Mục tiêu và bài tập" của tệp bài tập). Mục tiêu 5 nói về hai véc-tơ khác 0 và góc giữa chúng (Định lý 06.30). Nguồn: ghi chú Bài 06, "Mục tiêu học tập".
- **Quyết định:** thêm. **Mục tiêu:** 1–6.

#### `lec06-s01-04` — Nội dung

- **Mạch / bước:** 1, khung NT11.
- **Mặt trang:** danh sách đánh số (`<ol>`) khớp `#/N`:
  - "Hai bài toán tìm cặp gần"
  - "Tìm cặp có Jaccard cao: phân dải chữ ký"
  - "Chọn số dải và số hàng theo ngưỡng"
  - "Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép"
  - "Họ hàm băm cho khoảng cách Hamming, góc và Euclid"
  - "Tổng kết"
  - "Bài tập trên lớp"
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán 1 trên chữ ký MinHash; mạch 4–5 giải bài toán 2 cho một độ đo bất kỳ, dùng lại các thủ tục con của mạch 2. Đọc trước: ghi chú Bài 06, Mục 1–2. Nguồn: ghi chú Bài 06, hình cấu trúc chương.
- **Quyết định:** thêm. **Mục tiêu:** —.

#### `lec06-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** 1, khung NT11 (câu hỏi trung tâm).
- **Mục đích:** đặt bài toán dữ liệu lớn với số; thời gian so mọi cặp tăng theo bình phương số tài liệu.
- **Việc của sinh viên:** đọc hai hàng của hình, tính lại $1{,}48$ ngày từ số cặp, 256 phép so và 1 ns mỗi phép.
- **Loại NT30:** quá trình (H1).
- **Nguồn:** ghi chú, mở đầu và đầu Mục 1; câu hỏi tự kiểm tra 1 của §1; hình `note-cau-truc-bai-06.svg`.
- **Mặt trang:**
  - hộp "**Câu hỏi:** tìm các cặp giống nhau trong $10^6$ tài liệu mà không so mọi cặp."
  - "Chữ ký rút ngắn một lần so, không giảm số cặp: $1{,}48$ ngày."
- **Hình:** `bai-toan-kho-slide.svg` (H1, chỉ vẽ bài toán). Hàng nhạt: «$10^5$ tài liệu» → «$5\cdot10^9$ cặp» → «21 phút». Hàng đậm: «$10^6$ tài liệu» → «$5\cdot10^{11}$ cặp» → «1,48 ngày». Nhãn trên mũi tên thứ hai «256 phép so», «1 ns mỗi phép»; ngoặc nối hai ô thời gian, nhãn «gấp 100 lần». Vòng 2: hàng đậm thêm nhánh thứ hai «Jaccard tập gốc», nhãn «$10^5$ phép/cặp» → «579 ngày»; H1 thành lớp 0 của H21 ở `s06-01`. Vòng 3: hai nhánh «so chữ ký» (nhãn «256 phép so») → «1,48 ngày» và «Jaccard tập gốc» (nhãn «$10^5$ phép/cặp») → «579 ngày» tách ra từ cùng ô «$5\cdot10^{11}$ cặp», để hình nói chữ ký không giảm số cặp; lớp 0 của H21 chỉ gồm hàng đậm này, cùng nhãn. Phần tô: ô «$5\cdot10^{11}$ cặp» viền đậm.
- **Ghi chú diễn giả:** kho có $499\,999\,500\,000$ cặp; chữ ký 256 thành phần rút một lần so xuống 256 phép so, tổng $1{,}28\cdot10^{14}$ phép so, khoảng $1{,}48$ ngày ở 1 ns mỗi phép; kho $10^5$ tài liệu có $4\,999\,950\,000$ cặp, hơn 21 phút. Số tài liệu gấp 10 thì số cặp gấp 100. Hình chỉ vẽ bài toán (quyết định cổng). Lời giải của bài tách hai bước: tạo ứng viên (candidate generation) chọn một phần nhỏ các cặp, rồi xác minh tính Jaccard hay khoảng cách thật trên phần đó. Mạch 2–3 trả lời phần "chọn cặp nào từ chữ ký"; mạch 4–5 trả lời cho dữ liệu là véc-tơ số hay chuỗi bit, không có chữ ký MinHash. Nguồn: ghi chú Bài 06, Mục 1, câu hỏi tự kiểm tra 1; Ví dụ 05.2.
- **Quyết định:** sửa (vòng 1: hàng $10^5$ và nhãn «1 ns mỗi phép» để sinh viên tính lại số; dải hướng giải không vẽ, theo cổng. Vòng 2: câu chữ ký rút ngắn một lần so; H1 thêm nhánh Jaccard tập gốc). Vòng 3: H1 tách hai nhánh từ cùng ô số cặp. **note-topic-id:** `lec-06-topic-01`. **Mục tiêu:** —.

#### `lec06-s01-06` — Bài toán 1: cặp có Jaccard cao trên chữ ký

- **Mạch / bước:** 1, bài toán 1, bước 1 (bài toán).
- **Mục đích:** nêu đầu vào, đầu ra, giới hạn của bài toán trên chữ ký; vì sao đầu ra được thiếu mà không được thừa.
- **Việc của sinh viên:** đọc ba vùng của hình: giữ, ứng viên giả bị loại, cặp bỏ sót mất hẳn.
- **Loại NT30:** cấu trúc (H23, hình Venn) và công thức.
- **Nguồn:** §1.1, Định nghĩa 06.1 và đoạn sau nó; Mệnh đề 01.16.
- **Mặt trang:**
  - "**Đầu vào:** $C$ tập, $\mathrm{SIG}$ từ $n$ hoán vị đều, độc lập, ngưỡng $t$."
  - công thức hiển thị: $R_t=\{(c,c'):c<c',\ \mathrm{SIM}(S_c,S_{c'})\ge t\},\qquad \widehat R=\mathcal C\cap R_t$
  - "**Đầu ra:** $\widehat R$; xác suất sót chỉ theo Jaccard $s$ của cặp."
- **Hình:** `ba-vung-cap-slide.svg` (H23; vòng 2: khung chữ nhật lớn «mọi cặp $\binom C2$» bao hai vòng nhỏ; ô «$\mathrm{SIG}$» với mũi tên «tạo ứng viên» vào vòng $\mathcal C$; mũi tên «xác minh» từ vùng giao ra ô «$\widehat R$»; hình thay dòng "Mô hình:"; vòng 3: trên mũi tên «tạo ứng viên» nhãn «một lượt đọc», cạnh vòng $\mathcal C$ nhãn «$\lvert\mathcal C\rvert\ll\binom C2$»). Hai vòng giao nhau «$\mathcal C$: ứng viên» và «$R_t$: đạt ngưỡng»; vùng giao «giữ»; vùng $\mathcal C$ ngoài $R_t$ «ứng viên giả», «xác minh loại»; vùng $R_t$ ngoài $\mathcal C$ viền đứt, tô đậm, «bỏ sót», «mất hẳn». Phần tô: vùng bỏ sót.
- **Ghi chú diễn giả:** mô hình chi phí: số lần tính Jaccard ít hơn nhiều $\binom C2$; hai vòng nhỏ trong khung «mọi cặp» của hình vẽ ý này. $\mathcal C$ do bước tạo ứng viên sinh ra từ $\mathrm{SIG}$, không phải $C$ (số tập). các tập khác rỗng, các hoán vị chọn đều, độc lập. Phương pháp gồm bộ tạo ứng viên đọc $\mathrm{SIG}$ trả tập $\mathcal C$ (tập ứng viên), rồi bước xác minh trên tập gốc. Theo Mệnh đề 01.16, $\widehat R=\mathcal C\cap R_t$: ứng viên giả bị loại, cặp bỏ sót không bước nào tìm lại; vì vậy $\widehat R\subseteq R_t$, đầu ra có thể thiếu nhưng không thừa. Xác suất lấy theo cách chọn hoán vị, các tập cố định. Bộ nhớ $O(nC)$ cho chữ ký cộng các bảng băm. Nguồn: ghi chú Bài 06, §1.1, Định nghĩa 06.1.
- **Quyết định:** sửa (vòng 1: $\widehat R=\mathcal C\cap R_t$ trên mặt trang, hình H23, "hoán vị chọn đều". Vòng 2: H23 khung mọi cặp, nhãn $\mathcal C$: ứng viên, hai mũi tên; dòng "Mô hình:" thành hình; $s$ gọi tên). Vòng 3: Đầu vào nêu "độc lập"; H23 thêm «một lượt đọc», «$\lvert\mathcal C\rvert\ll\binom C2$». **note-topic-id:** `lec-06-topic-01`. **Mục tiêu:** 1, 2.

#### `lec06-s01-07` — Ví dụ: bốn tập đặc trưng với ngưỡng một nửa

- **Mạch / bước:** 1, bài toán 1, bước 2 (ví dụ); câu hỏi của mạch 1 (NT33); ví dụ tính tay của mạch (NT23).
- **Mục đích:** xét mọi cặp trên dữ liệu nhỏ; thấy quyết định theo chữ ký giữ thêm ứng viên giả, nên quyết định cuối dùng tập gốc; cầu nối sang mạch 2.
- **Việc của sinh viên:** tính sáu Jaccard và sáu $\widehat s$, chọn số dùng để quyết định.
- **Loại NT30:** bảng (hàng hiện dần).
- **Nguồn:** Ví dụ 06.1; câu cuối §1.
- **Mặt trang:**
  - công thức hiển thị: $S_1=\{\mathrm a,\mathrm d\},\ S_2=\{\mathrm c\},\ S_3=\{\mathrm b,\mathrm d,\mathrm e\},\ S_4=\{\mathrm a,\mathrm c,\mathrm d\};\qquad \mathrm{SIG}=\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix};\qquad t=1/2$
  - bảng `Cặp | $s$ | $\widehat s$ | theo $\widehat s$`: $(1,2)$ | $0$ | $0$ | ; $(1,3)$ | $1/4$ | $1/2$ | giả; $(1,4)$ | $2/3$ | $1$ | giữ; $(2,3)$ | $0$ | $0$ | ; $(2,4)$ | $1/3$ | $0$ | ; $(3,4)$ | $1/5$ | $1/2$ | giả
  - "**Câu hỏi:** giữ cặp theo (A) $\widehat s\ge t$ hay (B) $s\ge t$?"
  - "**Lời giải:** (B); sáu lần tính Jaccard cho một cặp."
  - "Một hàng: cặp chung thùng thành ứng viên, xác suất $s$, không so từng đôi."
  - công thức hiển thị: $\mathrm{SIG}_{1,\cdot}=(1,3,0,1):\ \{1,4\};\qquad \mathrm{SIG}_{2,\cdot}=(0,2,0,0):\ \{1,3,4\}\ \Rightarrow\ \mathcal C=\{(1,3),(1,4),(3,4)\}$
  - công thức hiển thị: $\lvert\mathcal C\rvert=3<\tbinom42=6,\qquad \Pr\bigl[(c,c')\in\mathcal C\bigr]=s$
- **Fragment:** sáu hàng bảng lần lượt (cột "theo $\widehat s$" hiện cùng "Lời giải:"), rồi dòng "Lời giải:", rồi dòng cầu nối "Một hàng: …" cùng công thức hai hàng (mạch mở đầu được dùng fragment, NT-DSFA-16 c).
- **Ghi chú diễn giả:** $R_{1/2}=\{(1,4)\}$ vì chỉ $2/3\ge1/2$. Hai hàng chữ ký $(1,3,0,1)$, $(0,2,0,0)$ lập bằng $f_1$, $f_2$ của Ví dụ 05.14; cột 1 và 4 đều là $(1,0)$, nên $\widehat s(S_1,S_4)=1$. Phương án (A) dựa trên quan niệm chữ ký đủ để quyết định; theo (A), $(1,3)$ và $(3,4)$ là hai ứng viên giả của H23; $\widehat s$ chỉ có kỳ vọng bằng $s$, và hai hàng cho $\widehat s\in\{0,1/2,1\}$. Vì vậy chữ ký chỉ chọn ứng viên, tập gốc quyết định. So chữ ký mọi cặp để tính cột $\widehat s$ cũng tốn $1{,}48$ ngày như ở trang vấn đề trung tâm, nên $\widehat s$ không giải được bài toán; cần gom cặp theo giá trị mà không so từng đôi. Dòng cuối là đầu vào của mạch 2: chỉ mục băm gom các cột cùng giá trị ở một hàng (hàng 1 gom cột 1, 4; hàng 2 gom cột 1, 3, 4; với hàng 2, xác minh còn ba lần Jaccard thay sáu, nhưng hai cặp xa $(1,3)$, $(3,4)$ có $s=1/4$, $1/5$ vẫn vào $\mathcal C$); một hàng cho xác suất trùng bằng $s$ (Định lý 05.16), nên cặp $s=0{,}8$ sót với xác suất $0{,}2$ và cặp $s=0{,}3$ vào với xác suất $0{,}3$. Nguồn: ghi chú Bài 06, Ví dụ 06.1, câu cuối §1.
- **Quyết định:** sửa (vòng 1: chữ ký và cột $\widehat s$ trên mặt trang; câu hỏi có hệ quả; cầu nối sang mạch 2. Vòng 2: bỏ (C); cột "theo $\widehat s$" khớp nhãn H23; cầu nối nêu cơ chế một hàng và hai hàng ứng viên của ma trận). Vòng 3: dòng nối nêu cơ chế chung thùng; hai công thức thùng của hai hàng và $\lvert\mathcal C\rvert=3<6$. **note-topic-id:** `lec-06-topic-01`. **Mục tiêu:** 1.

#### `lec06-s01-08` — Ứng dụng: tạo ứng viên từ chữ ký trong hệ thống thật

- **Mạch / bước:** 1, bài toán 1, bước 3 (ứng dụng).
- **Mục đích:** cho thấy bộ tạo ứng viên từ chữ ký có trong hệ thống thật, và mỗi hệ thống xác minh ở đâu.
- **Việc của sinh viên:** đọc vai trò của bước xác minh trong mỗi hệ thống.
- **Loại NT30:** so sánh (bảng), cùng hai cột "Tạo ứng viên", "Xác minh" với `s01-11`.
- **Nguồn:** §1.1, đoạn "Ứng dụng".
- **Mặt trang:**
  - bảng `Hệ thống | Tạo ứng viên (dải: nhóm hàng) | Xác minh`: datasketch `MinHashLSH` | trùng ít nhất một dải | ứng dụng tự tính; Spark `MinHashLSH` | trùng ít nhất một hàng | thư viện tính; Lee và cộng sự 2022 | $450$ dải, $20$ hàng | Jaccard, chỉnh sửa
- **Ghi chú diễn giả:** datasketch, lớp `MinHashLSH`: truy vấn trả mọi tài liệu trùng truy vấn ở ít nhất một dải; ứng dụng cần ngưỡng chính xác phải tính lại Jaccard (tài liệu "MinHash LSH"), nếu không thì ứng viên giả còn trong kết quả. Apache Spark MLlib, `MinHashLSH` với phép nối `approxSimilarityJoin`: $r=1$, thư viện tính Jaccard thật của cặp chung thùng và chỉ trả cặp đạt ngưỡng (tài liệu "Locality Sensitive Hashing"). Lee và cộng sự 2022 lọc trùng dữ liệu huấn luyện mô hình ngôn ngữ: chữ ký $9\,000$ MinHash của tập cụm 5 từ, $450$ dải $20$ giá trị; ứng viên bị coi là trùng khi Jaccard thật và độ tương đồng chỉnh sửa (edit similarity) đều trên $0{,}8$ (§4.2, Phụ lục A). Dải là một đoạn hàng liên tiếp của chữ ký; mạch 2 định nghĩa. Nguồn: ghi chú Bài 06, §1.1.
- **Quyết định:** sửa (vòng 1: tiêu đề không gọi tên thuật toán của mạch 2; "ít nhất một dải hàng", "dải một hàng", "450 dải, 20 hàng" để chữ "dải" tự nói là đoạn hàng của chữ ký; ngưỡng $0{,}8$ và chữ ký $9\,000$ MinHash xuống ghi chú để giữ trần 40. Vòng 2: tiêu đề cột nói nghĩa của dải; ô có chữ "trùng"). Vòng 3: Spark "trùng ít nhất một hàng". **note-topic-id:** `lec-06-topic-01`. **Mục tiêu:** 1.

#### `lec06-s01-09` — Bài toán 2: cặp gần theo độ đo khoảng cách (distance measure)

- **Mạch / bước:** 1, bài toán 2, bước 1 (bài toán).
- **Mục đích:** vì sao cần bài toán 2; độ đo khoảng cách và bài toán với hai ngưỡng, cùng khung tạo ứng viên rồi xác minh.
- **Việc của sinh viên:** đọc ba vùng của trục, chỉ ra cặp nào không bị ràng buộc.
- **Loại NT30:** cấu trúc (H24, trục ba vùng) và công thức.
- **Nguồn:** §1.2, Định nghĩa 06.2, 06.3 và đoạn sau.
- **Mặt trang:**
  - "MinHash chỉ đo Jaccard; véc-tơ số đo mức gần bằng khoảng cách."
  - công thức hiển thị: $d(x,y)\ge0;\quad d(x,y)=0\iff x=y;\quad d(x,y)=d(y,x);\quad d(x,z)\le d(x,y)+d(y,z)$
  - "**Đầu vào:** $C$ điểm; ngưỡng $d_1<d_2$."
  - "**Đầu ra:** $\widehat R$, các cặp của $\mathcal C$ có $d\le d_1$."
- **Hình:** `truc-ba-vung-slide.svg` (H24). Trục ngang «khoảng cách $d$», hai vạch «$d_1$», «$d_2$»; ba đoạn «hay vào $\mathcal C$» (nền đậm), «không ràng buộc» (viền đứt), «hiếm vào $\mathcal C$»; vòng 2: đoạn giữa thêm nhãn «xác suất đổi dần»; nhãn dưới trục «ít lần tính $d$» thay bằng mũi tên từ đoạn «hay vào $\mathcal C$» tới ô «$\widehat R$», nhãn «chỉ tính $d$ trên $\mathcal C$». Hình là bản gốc của H8 ở `s04-03`, cùng trục, cùng màu. Phần tô: đoạn giữa viền đứt.
- **Ghi chú diễn giả:** MinHash chỉ đo Jaccard của tập; véc-tơ số hay chuỗi bit cần một hàm khoảng cách. Bốn tiên đề là không âm, bằng 0 đúng khi trùng điểm, đối xứng, bất đẳng thức tam giác. Tập ứng viên $\mathcal C$ chứa cặp $d\le d_1$ với xác suất cao, cặp $d\ge d_2$ với xác suất thấp; số lần tính $d$ nhỏ hơn nhiều $\binom C2$. Bước xác minh giữ cặp $d\le d_1$. Cặp có $d_1<d<d_2$ có thể thuộc hay không thuộc $\mathcal C$: khoảng hở giữa hai ngưỡng là nơi xác suất thành ứng viên đổi dần theo khoảng cách. Nguồn: ghi chú Bài 06, §1.2, Định nghĩa 06.2, 06.3.
- **Quyết định:** sửa (vòng 1: dòng lý do, $\widehat R$ trên mặt trang, hình H24 thay dòng "Đầu ra" về $\mathcal C$ và dòng "Mô hình:". Vòng 2: dòng lý do theo ghi chú; H24 nhãn «xác suất đổi dần», mũi tên «chỉ tính $d$ trên $\mathcal C$»). **note-topic-id:** `lec-06-topic-02`. **Mục tiêu:** 6.

#### `lec06-s01-10` — Ví dụ: hai véc-tơ bốn chiều theo góc và theo Euclid

- **Mạch / bước:** 1, bài toán 2, bước 2 (ví dụ).
- **Mục đích:** hai độ đo xếp hai cặp theo hai thứ tự ngược nhau; Jaccard của tập chỉ số không phân biệt; bài toán 2 phải nêu $d$.
- **Việc của sinh viên:** tính góc từ $x\cdot y$ và hai chuẩn, so hai cặp theo từng độ đo.
- **Loại NT30:** bảng và cấu trúc (H25).
- **Nguồn:** Ví dụ 06.2 và câu sau nó; câu hỏi tự kiểm tra 3 của §1.
- **Mặt trang:**
  - công thức hiển thị: $x=(3,4,5,6),\ y=(4,3,2,1):\quad \cos\theta=\frac{x\cdot y}{\lVert x\rVert\lVert y\rVert}=\frac{40}{\sqrt{86}\sqrt{30}}\approx0{,}7875,\qquad \lVert x-y\rVert=\sqrt{1+1+9+25}=6$
  - bảng `Đại lượng | $(x,y)$ | $(x,2x)$`: góc | $0{,}664$ rad | $0$; Euclid | $6$ | $\sqrt{86}\approx9{,}27$; Jaccard tập chỉ số khác 0 | $1$, như nhau | $1$, như nhau
  - "Góc: $2x$ gần $x$ hơn; Euclid: $y$ gần $x$ hơn; Jaccard không phân biệt."
- **Hình:** `ba-diem-goc-slide.svg` (H25, đúng tỉ lệ trong mặt phẳng sinh bởi $x$, $y$). Gốc «$O$»; tia qua «$x$» và «$2x$», nhãn «cùng hướng»; tia «$y$» lệch góc «$38^\circ$»; đoạn $x$–$y$ nhãn «cách 6», đoạn $x$–$2x$ nhãn «cách 9,27». Vòng 2: nhãn góc «0,664 rad»; dải dưới hai trục ngắn kiểu H24: trục «góc» chấm «$(x,2x)$» tại 0, «$(x,y)$» tại 0,664; trục «Euclid» chấm «$(x,y)$» tại 6, «$(x,2x)$» tại 9,27; chấm gần hơn của mỗi trục viền đậm; vòng 3: trục «góc» có hai vạch «$d_1=\pi/6$», «$d_2=\pi/2$» kiểu H24, đoạn giữa viền đứt nhãn «khoảng hở», nên $(x,2x)$ rơi vùng «hay vào $\mathcal C$», $(x,y)$ rơi khoảng hở. Phần tô: hai đoạn khoảng cách.
- **Ghi chú diễn giả:** $\cos\theta=40/(\sqrt{86}\sqrt{30})\approx0{,}7875$, $\theta\approx0{,}664$ rad, tức $38{,}05^\circ$. $x-y=(-1,1,3,5)$, $\lVert x-y\rVert=6$; tổng trị tuyệt đối $10$ ở bảng bốn độ đo của mạch 4. Bốn tọa độ đều khác 0 nên hai tập chỉ số đều là $\{1,2,3,4\}$. Với $2x$: góc $0$, Euclid $\lVert x\rVert=\sqrt{86}\approx9{,}27$; kiểm $86+30-2\cdot40=36=6^2$. Mạch 5 dùng lại hai véc-tơ $x$, $y$ để chạy tay chữ ký dấu. Nguồn: ghi chú Bài 06, Ví dụ 06.2, câu hỏi tự kiểm tra 3; MMDS Ví dụ 3.22.
- **Quyết định:** sửa (vòng 1: ví dụ ba điểm thay một cặp; tích vô hướng và hai chuẩn trên mặt trang; hàng tổng trị tuyệt đối chuyển xuống ghi chú; hình H25. Vòng 2: công thức góc và Euclid hiển thị; H25 thêm hai trục). Vòng 3: tiêu đề theo tên ví dụ; H25 thêm $d_1$, $d_2$ trên trục góc. **note-topic-id:** `lec-06-topic-02`. **Mục tiêu:** 6.

#### `lec06-s01-11` — Ứng dụng: tạo ứng viên bằng hàm băm khác MinHash

- **Mạch / bước:** 1, bài toán 2, bước 3 (ứng dụng).
- **Mục đích:** ba hệ thống tạo ứng viên bằng hàm băm khác MinHash, với vai trò của bước xác minh.
- **Việc của sinh viên:** đọc độ đo, hàm băm và bước xác minh của mỗi hệ thống.
- **Loại NT30:** so sánh (bảng), cùng hai cột "Tạo ứng viên", "Xác minh" với `s01-08`.
- **Nguồn:** §1.2, đoạn "Ứng dụng"; Tình huống 06.1, 06.2.
- **Mặt trang:**
  - bảng `Hệ thống | Dữ liệu | Tạo ứng viên | Xác minh`: Spark `BucketedRandomProjectionLSH` | véc-tơ, Euclid | chiếu ngẫu nhiên, chia đoạn | —; hồ sơ | ba trường | trùng ít nhất một trường | chấm điểm; vân tay | tập ô | đủ ba ô ngẫu nhiên | so ảnh
- **Ghi chú diễn giả:** Spark `BucketedRandomProjectionLSH`: chiếu mỗi véc-tơ lên một véc-tơ đơn vị ngẫu nhiên rồi chia trục chiếu thành đoạn dài `bucketLength`; hai véc-tơ có hình chiếu cùng đoạn là cùng thùng (tài liệu "Locality Sensitive Hashing"); ghi chú không nêu bước xác minh của lớp này. Đối sánh hồ sơ khách hàng của hai công ty, mỗi bên khoảng $10^6$ hồ sơ: cặp trùng hoàn toàn ít nhất một trong ba trường là ứng viên, mỗi ứng viên được chấm điểm theo khoảng cách chỉnh sửa, tối đa 300 (MMDS §3.8.2–§3.8.3). Truy vấn vân tay: một hàm chọn ba ô đều, độc lập; ảnh có điểm đặc trưng ở cả ba ô vào thùng chung, và ảnh truy vấn chỉ so với ảnh chung thùng (MMDS §3.8.4–§3.8.5). Hai tình huống MMDS quay lại ở Tổng kết và recitation. Nguồn: ghi chú Bài 06, §1.2; Tình huống 06.1, 06.2.
- **Quyết định:** sửa (vòng 1: cột "Dữ liệu" và "Xác minh"; "ba ô ngẫu nhiên" thay "ba ô cố định"; tên ba trường xuống ghi chú để giữ trần 40). Vòng 3: tiêu đề nói đúng mục đích; vân tay "đủ ba ô". **note-topic-id:** `lec-06-topic-02`. **Mục tiêu:** 6.

### Mạch 2 — Tìm cặp có Jaccard cao: phân dải chữ ký

#### `lec06-s02-00` — Tìm cặp có Jaccard cao: phân dải chữ ký

- **Vị trí:** điểm vào mạch 2; `section.strand-title`, `id="mach-2"`.
- **Mặt trang:** số "2."; tên "Tìm cặp có Jaccard cao: phân dải chữ ký"; lead (21 âm tiết) "Chỉ tính Jaccard cho cặp trùng trọn ít nhất một dải: cặp 0,8 gần chắc vào, 0,3 hiếm vào."; khóa "dải · khóa dải · thùng · xác suất thành ứng viên".
- **Ghi chú diễn giả:** xét mọi cặp của bốn tập đặc trưng tốn sáu lần tính Jaccard cho một cặp kết quả; một hàng chữ ký đưa cặp $s=0{,}3$ vào tập ứng viên với xác suất $0{,}3$ và sót cặp $s=0{,}8$ với xác suất $0{,}2$. Mạch này ghép $r$ hàng thành một dải để hạ xác suất của cặp xa, lặp trên $b$ dải để nâng xác suất của cặp gần, rồi chứng minh tập ứng viên đúng định nghĩa, tính $P_{b,r}(s)$ và chi phí. Mạch 3 nhận công thức $P_{b,r}(s)$ để chọn $(b,r)$. Nguồn: ghi chú Bài 06, cuối §1, §2.
- **Quyết định:** sửa (vòng 1: lead nêu vấn đề bằng số). Vòng 2: lead nêu mục tiêu bằng hai cặp 0,8 và 0,3. Vòng 3: lead "ít nhất một dải". **Mục tiêu:** 1, 2.

#### `lec06-s02-01` — Cặp Jaccard $s$ trùng cả một dải $r$ hàng: xác suất $s^r$

- **Mạch / bước:** 2, bước 4 (tính chất); kết quả phụ (không dòng "Trực quan.").
- **Mục đích:** tính chất mà phân dải khai thác: ghép $r$ hàng làm xác suất của cặp xa giảm nhanh hơn của cặp gần, nhưng cặp gần cũng giảm.
- **Việc của sinh viên:** đọc hai đường của hình tại $r=5$, so hai số.
- **Loại NT30:** so sánh (H26) và công thức có nhãn thành phần.
- **Nguồn:** Mệnh đề 06.4 và chứng minh; đoạn sau Mệnh đề 06.4.
- **Mặt trang:**
  - "**Mệnh đề.** Trùng cả $r$ hàng:"
  - công thức hiển thị: $\underbrace{\tC{s}\cdot\tC{s}\cdots\tC{s}}_{(1)}=\tC{s}^{\,\tA{r}}$
  - `.formula-legend`: "(1): $r$ hàng độc lập, mỗi hàng trùng với xác suất $s$."
  - "Năm hàng: cặp gần gấp 135 lần cặp xa, chỉ còn $1/3$."
- **Hình:** `luy-thua-dai-slide.svg` (H26). Trục hoành «$r$» từ 1 đến 5, trục tung thang log; hai đường «$s=0{,}8$» (nét liền) qua $0{,}8$; $0{,}64$; $0{,}51$; $0{,}41$; $0{,}33$ và «$s=0{,}3$» (nét đứt) qua $0{,}3$; $0{,}09$; $0{,}027$; $0{,}0081$; $0{,}0024$; tại $r=5$ ngoặc đứng nhãn «gấp 135 lần», chấm $0{,}33$ nhãn «chỉ còn 1/3»; vòng 3 trục tung nhãn «xác suất (log)»; vòng 2: tại $r=1$ ngoặc đứng nhãn «gấp 2,7 lần», dưới trục nhãn «một hàng»; chú thích hai đường «cặp gần $s=0{,}8$», «cặp xa $s=0{,}3$». Phần tô: chấm $0{,}33$ viền đậm.
- **Ghi chú diễn giả:** câu hỏi của mạch: đọc chữ ký một lượt, chọn cặp nào để cặp $s=0{,}8$ gần như chắc vào và cặp $s=0{,}3$ hiếm khi vào. Chứng minh: mỗi hàng trùng với xác suất $s$ theo Định lý 05.16, các hoán vị độc lập nên nhân $r$ thừa số. Hình mang dòng thay số; với $r=5$: $0{,}8^5=0{,}32768$, $0{,}3^5=0{,}00243$, tỉ số khoảng $135$. Hai cặp của bốn tập đặc trưng: $(1,4)$ có $s=2/3$, $(1,3)$ có $s=1/4$; với $r=2$: $4/9$ và $1/16$. Chính cặp gần chỉ trùng cả dải với xác suất khoảng $1/3$, nên cần nhiều dải. Nguồn: ghi chú Bài 06, §2.1, Mệnh đề 06.4.
- **Quyết định:** sửa (vòng 1: bỏ câu "Cặp $s=0{,}8$ hay vào", sai với một dải năm hàng; hình H26 mang dòng thay số $r=1,\ldots,5$; dòng chứng minh một câu xuống ghi chú để giữ trần 30). Vòng 2: tiêu đề mang câu khẳng định; chú giải nêu "độc lập"; dòng so 135 lần; H26 thêm mốc một hàng. Vòng 3: H26 trục «xác suất (log)». **note-topic-id:** `lec-06-topic-03`. **Mục tiêu:** 2.

#### `lec06-s02-02` — Cặp gần dễ trượt một dải: dựng $b$ chỉ mục băm

- **Mạch / bước:** 2, bước 5 (ý tưởng, so với thuật toán đã biết); vòng 1 dời lên trước ví dụ và định nghĩa.
- **Mục đích:** ý tưởng của thuật toán bằng lời và hình, so với chỉ mục băm Bài 01: không so từng đôi, một dải chưa đủ nên dùng $b$ dải.
- **Việc của sinh viên:** chỉ ra điểm giống và khác với chỉ mục số điện thoại.
- **Loại NT30:** quá trình (H3).
- **Nguồn:** §2.2, đoạn ý tưởng trước Thuật toán 06.6.
- **Mặt trang:**
  - "Như chỉ mục số điện thoại, khóa là bộ $r$ giá trị."
  - "Không so từng đôi: chỉ cột cùng thùng mới sinh cặp."
  - "Chung thùng ở một dải là đủ."
- **Hình:** `y-tuong-phan-dai-slide.svg` (H3; vòng 2 vẽ lại: ma trận SIG cắt thành «dải 1», «dải 2», «dải 3», «…», «dải $b$», mỗi dải ngoặc «$r$ hàng» và mũi tên sang một «bảng thùng»; hai cột của một cặp gần viền đậm, ở dải 1, dải 2 nhãn «khác», hai cột rơi vào hai thùng, ở dải 3 nhãn «trùng», chung một thùng viền đậm; mũi tên từ thùng đó tới «ứng viên» rồi «xác minh»; thẻ cạnh dải 1 «trượt: 0,67»; vòng 3 trên hai cột viền đậm nhãn «cặp gần», cạnh thẻ «trượt: 0,67» thẻ «$s=0{,}8$, $r=5$». Phần tô: thùng chung ở dải 3).
- **Ghi chú diễn giả:** chỉ mục băm của Bài 01 (Định nghĩa 01.8, Ví dụ 01.5) gom bản ghi cùng số điện thoại vào một thùng, chỉ so bản ghi trong cùng thùng. Phân dải lập $b$ chỉ mục, mỗi dải một chỉ mục, khóa là bộ $r$ giá trị chữ ký; thao tác quyết định là chèn cột vào thùng theo khóa, không có phép so từng đôi. Cặp nào chung thùng ở ít nhất một dải thì thành ứng viên; xác minh chỉ chạy trên các ứng viên. Đọc $\mathrm{SIG}$ một lượt theo dải. Nguồn: ghi chú Bài 06, §2.2.
- **Quyết định:** sửa (vòng 1: dời từ `s02-04` lên; dòng "không so từng đôi"; "một dải chưa đủ cho cặp gần" đã ở `s02-01`, $b$ chỉ mục do H3 mang). Vòng 2: tiêu đề nêu lý do cần $b$ dải; H3 vẽ lại để thấy một dải trùng là đủ. Vòng 3: H3 thêm «cặp gần», «$s=0{,}8$, $r=5$». **note-topic-id:** `lec-06-topic-04`. **Mục tiêu:** 1.

#### `lec06-s02-03` — Ví dụ: năm cột trên một dải ba hàng

- **Mạch / bước:** 2, bước 5 (ví dụ của ý tưởng: chỉ mục của một dải); vòng 1 dời từ `s02-02`.
- **Mục đích:** băm cả bộ $r$ giá trị: chỉ cột trùng mọi hàng của dải chung thùng.
- **Việc của sinh viên:** đọc năm bộ, chỉ ra thùng có hai cột.
- **Loại NT30:** cấu trúc (H2).
- **Nguồn:** Ví dụ 06.3; MMDS Ví dụ 3.11.
- **Mặt trang:**
  - "Mỗi cột băm theo bộ ba giá trị của dải."
  - "Chỉ cột 2 và 4 trùng cả ba hàng: chung thùng, thành cặp ứng viên."
- **Hình:** `nam-cot-dai-slide.svg` (H2).
- **Ghi chú diễn giả:** năm bộ $(1,3,0)$, $(0,2,1)$, $(0,1,3)$, $(0,2,1)$, $(2,2,1)$. Cột 5 trùng cột 2 ở hai hàng sau nhưng khác hàng đầu, nên khác thùng: trùng một phần dải không đủ. Cột 1 và 3 chung hàng nào cũng không đủ cả ba. Nguồn: ghi chú Bài 06, §2.1, Ví dụ 06.3.
- **Quyết định:** sửa (vòng 1: dời sau trang ý tưởng). **note-topic-id:** `lec-06-topic-03`. **Mục tiêu:** 1.

#### `lec06-s02-04` — Phân dải (banding): dải, khóa dải, tập ứng viên

- **Mạch / bước:** 2, bước 5 (định nghĩa); vòng 1 dời từ `s02-03`.
- **Mục đích:** định nghĩa đối tượng thuật toán tạo ra, thay số trên năm cột của trang trước.
- **Việc của sinh viên:** đọc bộ $z_{1,c}$ của năm cột, chỉ ra cặp thuộc $\mathcal C$.
- **Loại NT30:** công thức.
- **Nguồn:** Định nghĩa 06.5 và đoạn sau nó.
- **Mặt trang:**
  - "**Định nghĩa.** Chia $n=br$ hàng thành $b$ dải (band), mỗi dải $r$ hàng. Bộ của cột $c$ ở dải $j$:"
  - công thức hiển thị: $z_{j,c}=\bigl(\mathrm{SIG}_{(j-1)r+1,\,c},\ldots,\mathrm{SIG}_{jr,\,c}\bigr)$
  - "Khóa dải là $(j,z_{j,c})$; tập ứng viên:"
  - công thức hiển thị: $\mathcal C=\{(c,c'):c<c',\ \exists j:\ z_{j,c}=z_{j,c'}\}$
  - "Năm cột, $r=3$: $z_{1,2}$, $z_{1,4}$ cùng là $(0,2,1)$, nên $(2,4)\in\mathcal C$."
- **Ghi chú diễn giả:** khóa chứa chỉ số $j$ để hai bộ trùng nhau ở hai dải khác nhau không gom chung. $\mathcal C$ chỉ phụ thuộc chữ ký, không phụ thuộc cách cài bảng băm. Dải đầu của bốn tập đặc trưng với $r=2$: $z_{1,1}=(1,0)$, $z_{1,2}=(3,2)$, $z_{1,3}=(0,0)$, $z_{1,4}=(1,0)$; trang chạy tay dùng các bộ này. Nguồn: ghi chú Bài 06, §2.2, Định nghĩa 06.5.
- **Quyết định:** sửa (vòng 1: dời sau ví dụ năm cột; dòng thay số; vai của $j$ ở ghi chú và ở `s02-07`). **note-topic-id:** `lec-06-topic-04`. **Mục tiêu:** 1.

#### `lec06-s02-05` — Thuật toán: PHÂN-DẢI-VÀ-XÁC-MINH

- **Mạch / bước:** 2, bước 6 (mã giả).
- **Mục đích:** listing đầy đủ, thủ tục con trùng tên ghi chú và gói mã; nhãn bước đặt đúng dòng lệnh.
- **Việc của sinh viên:** chỉ ra thao tác quyết định (chèn theo khóa trong LẬP-THÙNG) và dòng chạy đúng $K$ lần.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 06.6; `phan_dai.py`.
- **Mặt trang:**
  - "**Đầu vào:** $\mathrm{SIG}$ cỡ $n\times C$, tập $S_1,\ldots,S_C$, $n=br$, ngưỡng $t$."
  - "**Đầu ra:** $\mathcal C$ và $\widehat R$; $Q$: số lần chạy dòng *phát cặp*, $K=\lvert\mathcal C\rvert$."
  - listing hai cột (`div.ex-grid2`), cột trái (14 dòng, dài nhất 33 ký tự; vòng 3: ≤ 34):

```text
PHÂN-DẢI-VÀ-XÁC-MINH(SIG,S,b,r,t)
1  𝒞 ← ∅           ▷ tập, khử lặp
2  với j = 1, …, b
3    B ← LẬP-THÙNG(SIG, j, r)
4    PHÁT-CẶP(B, 𝒞)
5  trả 𝒞, XÁC-MINH(𝒞, S, t)

LẬP-THÙNG(SIG, j, r)
1  B ← bảng băm rỗng
2  với c = 1, …, C
3    k ← KHÓA-DẢI(SIG, j, c, r)
4    nếu k ∉ B: B[k] ← []
5    nối c vào B[k] ▷ chèn thùng
6  trả B
```

  - cột phải (14 dòng, dài nhất 33 ký tự; nhãn bước của KHÓA-DẢI, PHÁT-CẶP, XÁC-MINH đặt ở dòng tiêu đề thủ tục để dòng ≤ 34):

```text
KHÓA-DẢI(SIG,j,c,r)  ▷ lập khóa
1  trả (j, SIG[(j−1)r+1…jr][c])

PHÁT-CẶP(B, 𝒞)      ▷ phát cặp
1  với danh sách L của B, |L| ≥ 2
2    với cặp c < c′ trong L
3      thêm (c, c′) vào 𝒞

XÁC-MINH(𝒞, S, t)   ▷ xác minh
1  R̂ ← ∅
2  với (c, c′) ∈ 𝒞    ▷ K lần
3    nếu SIM(S[c],S[c′]) ≥ t
4      thêm (c, c′) vào R̂
5  trả R̂
```

- **Ghi chú diễn giả:** thao tác quyết định là chèn theo khóa $(j,z)$ trong bảng băm: hai cột cùng danh sách khi và chỉ khi bộ của chúng trùng ở dải $j$. PHÁT-CẶP duyệt mọi cặp trong mỗi danh sách có từ hai cột; $\mathcal C$ là tập nên cặp phát lần hai không đổi gì (bước *khử lặp*). $Q$ đếm cả lượt phát lặp, nên $K\le Q$; vòng của XÁC-MINH chạy đúng $K$ lần, mỗi lần một Jaccard trên tập gốc bằng thủ tục trộn. Hàm Python cùng tên trong `phan_dai.py`: `phan_dai_va_xac_minh`, `lap_thung`, `khoa_dai`, `phat_cap`, `xac_minh`. Nguồn: ghi chú Bài 06, §2.2, Thuật toán 06.6.
- **Quyết định:** sửa (vòng 1: chú thích "tập, tự khử lặp"; nhãn *lập khóa*, *chèn thùng* đặt đúng dòng; XÁC-MINH tách vòng và phép thử; KHÓA-DẢI một dòng). Vòng 3: listing ≤ 34 ký tự; nhãn bước đặt ở dòng tiêu đề thủ tục. **note-topic-id:** `lec-06-topic-04`. **Mục tiêu:** 1.

#### `lec06-s02-06` — Ví dụ: bốn tập đặc trưng, hai dải hai hàng ▶

- **Mạch / bước:** 2, bước 6 (chạy tay); câu hỏi của mạch 2 (NT33); ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy từng thủ tục trên chữ ký bốn hàng, theo thứ tự dòng của listing.
- **Việc của sinh viên:** dự đoán thùng của mỗi dải, $Q$, $K$, $\widehat R$ trước mỗi fragment.
- **Loại NT30:** trạng thái cấu trúc dữ liệu, chồng lớp (H4).
- **Nguồn:** Ví dụ 06.4.
- **Mặt trang:**
  - "$(b,r)=(2,2)$, $t=1/2$."
  - "**Câu hỏi:** tính $Q$, $K$, $\widehat R$."
  - fragment 1: "*chèn thùng*, dải 1."
  - fragment 2: "*phát cặp*: $(1,4)$, $Q=1$."
  - fragment 3: "Dải 2: mọi thùng một cột."
  - fragment 4: "*xác minh*: $K=1$, $2/3\ge1/2$."
  - fragment 5: "**Lời giải:** $\widehat R=\{(1,4)\}$."
- **Hình:** `thung-bon-tap-slide.svg` + `thung-bon-tap-run-1..4.svg` (H4), lớp $k$ hiện cùng fragment $k$: lớp 1 thùng dải 1, khóa ghi trên từng thùng «$(1,0)$: 1, 4» (viền đậm), «$(3,2)$: 2», «$(0,0)$: 3»; lớp 2 mũi tên «phát cặp» $(1,4)$; lớp 3 thùng dải 2 «$(0,3)$: 1», «$(3,0)$: 2», «$(0,1)$: 3», «$(0,0)$: 4», nhãn «$(1,4)$ khác ở dải 2», «$Q$ giữ 1»; lớp 4 «xác minh», nhãn «1 lần Jaccard», «xét mọi cặp: 6», «một bộ hoán vị» (vòng 3 thay «một lần rút»).
- **Fragment:** năm bước, mỗi bước một dòng chữ; bốn bước đầu kèm một lớp hình.
- **Ghi chú diễn giả:** chữ ký bốn hàng $(1,3,0,1)$, $(0,2,0,0)$, $(0,3,0,0)$, $(3,0,1,0)$. Dải 1 cho các bộ $(1,0)$, $(3,2)$, $(0,0)$, $(1,0)$: thùng $(1,0)$ chứa cột 1, 4, phát $(1,4)$. Dải 2 cho $(0,3)$, $(3,0)$, $(0,1)$, $(0,0)$: bốn thùng một cột, không phát gì; một dải là đủ cho $(1,4)$. Xác minh một lần thay vì sáu, $\widehat R=R_{1/2}$. Lần chạy này không sót cặp; với hoán vị khác, cặp $(1,4)$ thành ứng viên với xác suất $P_{2,2}(2/3)=56/81\approx0{,}691$. Nguồn: ghi chú Bài 06, §2.2, Ví dụ 06.4.
- **Quyết định:** sửa (vòng 1: thứ tự fragment theo dòng của listing; nhãn lớp 3, lớp 4). Vòng 2: H4 thêm «$Q$ giữ 1», «một lần rút». Vòng 3: H4 ghi khóa trên từng thùng; «một bộ hoán vị». **note-topic-id:** `lec-06-topic-04`. **Mục tiêu:** 1.

#### `lec06-s02-07` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** 2, bước 7 (cài đặt).
- **Mục đích:** ba điểm làm sai kết quả nếu cài ẩu, mỗi điểm một số trên bốn tập đặc trưng; không mã.
- **Việc của sinh viên:** giải thích vì sao mỗi điểm cần.
- **Loại NT30:** chữ (danh sách).
- **Nguồn:** §2.2, phần Python; câu hỏi tự kiểm tra 1–2 của §2.
- **Mặt trang:**
  - "Chỉ so mã băm: $(1,0)$, $(3,2)$ va chạm, thêm $(1,2)$, $(2,4)$ ngoài $\mathcal C$."
  - "Bảng chung, bỏ $j$: cột 3 dải 1, cột 4 dải 2 cùng $(0,0)$, phát $(3,4)$ ngoài $\mathcal C$."
  - "$\mathcal C$ là tập; $Q$ đếm cả lượt phát lại."
- **Ghi chú diễn giả:** điểm một: nếu chỉ so mã băm và $(1,0)$, $(3,2)$ va chạm, thùng dải 1 thành $\{1,2,4\}$; xác minh loại hai cặp thêm nhưng tốn thêm phép Jaccard. `dict` của Python so khóa đầy đủ, `tuple` dùng được làm khóa. Điểm hai: $(3,4)$ không trùng ở dải nào, nên phát nó làm sai $\mathcal C$ và $P_{b,r}(s)$. Điểm ba: $Q$ đếm theo lượt phát, không theo $\lvert\mathcal C\rvert$. Mã của gói đếm cột và dải từ 0: cặp `(0, 3)` của mã là $(1,4)$. Mỗi dải một bảng, dùng xong bỏ: bộ nhớ $O(rC)$ cho bảng cộng $O(K)$ cho $\mathcal C$. Nguồn: ghi chú Bài 06, §2.2 (Python), câu hỏi tự kiểm tra §2.
- **Quyết định:** sửa (vòng 1: số trên bốn tập cho mỗi điểm; phản ví dụ $(3,4)$ khi bỏ $j$; điểm thứ ba về $Q$). Vòng 2: ba điểm nói hậu quả «ngoài $\mathcal C$»; điểm 2 nói rõ bảng dùng chung. **note-topic-id:** `lec-06-topic-04`. **Mục tiêu:** 1.

#### `lec06-s02-08` — Tính đúng: PHÂN-DẢI-VÀ-XÁC-MINH

- **Mạch / bước:** 2, bước 8 (bất biến).
- **Mục đích:** chứng minh tập trả về đúng định nghĩa; sai sót chỉ từ cặp đúng ngoài $\mathcal C$, nối sang xác suất.
- **Việc của sinh viên:** kiểm bất biến sau lượt 1 của bốn tập đặc trưng.
- **Loại NT30:** chữ (chứng minh ba bước), không hình.
- **Nguồn:** Mệnh đề 06.7 và chứng minh.
- **Mặt trang:**
  - "**Bất biến:** sau lượt $j$,"
  - công thức hiển thị: $\mathcal C=\{(c,c'):c<c',\ \exists j'\le j:\ z_{j',c}=z_{j',c'}\}$
  - danh sách đánh số:
    1. "*Khởi tạo.* $\mathcal C=\varnothing$."
    2. "*Duy trì.* Thùng $(j,z)$ chứa đúng cột có bộ $z$: lượt $j$ thêm đúng cặp trùng ở dải $j$."
    3. "*Kết thúc.* Sau lượt $b$, $\mathcal C$ đúng định nghĩa; *xác minh* cho $\widehat R=\mathcal C\cap R_t$."
  - "**Kết luận:** sai sót chỉ từ cặp đúng ngoài $\mathcal C$."
- **Ghi chú diễn giả:** bước duy trì: *chèn thùng* gom các cột cùng khóa $(j,z_{j,c})$ vì bảng so khóa đầy đủ, nên không chạm danh sách của khóa khác; *phát cặp* thêm mọi cặp trong mỗi danh sách; *khử lặp* giữ $\mathcal C$ là tập. Kết thúc: Mệnh đề 01.16(c) cho $\widehat R=R_t$ khi và chỉ khi $R_t\subseteq\mathcal C$; thiếu sót chỉ do cặp đạt ngưỡng không trùng dải nào, không do cài đặt. Bốn tập đặc trưng: sau lượt 1, $\mathcal C=\{(1,4)\}$, đúng tập cặp trùng ở dải 1; lượt 2 không thêm. Trang sau tính xác suất một cặp vào $\mathcal C$. Thuật toán dừng vì vòng $j$ chạy $b$ lần, mỗi lần $C$ lượt. Nguồn: ghi chú Bài 06, §2.3, Mệnh đề 06.7.
- **Quyết định:** sửa (vòng 1: dòng "Kết luận:"; mục *Duy trì* rút gọn, chi tiết xuống ghi chú; dòng bốn tập ở ghi chú để giữ trần 50). Vòng 2: *Duy trì* nêu cách giữ bất biến. **note-topic-id:** `lec-06-topic-05`. **Mục tiêu:** 1.

#### `lec06-s02-09` — Xác suất thành ứng viên $P_{b,r}(s)$

- **Mạch / bước:** 2, bước 8 (đánh giá: xác suất).
- **Mục đích:** công thức trung tâm với nhãn thành phần, thay số, trực quan.
- **Việc của sinh viên:** đọc vai trò của $r$ và $b$ trong công thức.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Định lý 06.8; Ví dụ 06.4, 06.9.
- **Mặt trang:**
  - "**Định lý.** $n=br$ hoán vị đều, độc lập:"
  - công thức hiển thị: $P_{\tB b,\tA r}(\tC s)=1-\Bigl(\underbrace{1-\tC{s}^{\,\tA{r}}}_{(1)}\Bigr)^{\tB{b}}$
  - `.formula-legend`: "(1): khác ở một dải; mũ $b$: dải độc lập."
  - "Cặp $(1,4)$, $(\tB b,\tA r)=(2,2)$: $1-(5/9)^{\tB2}=56/81$."
  - "**Trực quan.** $r$ lớn hạ mọi cặp, cặp xa nhanh hơn; $b$ lớn nâng mọi cặp."
- **Ghi chú diễn giả:** $P$ chỉ phụ thuộc $s$, $b$, $r$, không phụ thuộc kích thước tập. Lần chạy ở trang chạy tay là một lần rút hoán vị; $56/81$ là tỉ lệ các lần rút đưa $(1,4)$ vào $\mathcal C$. Sáu xác suất của bốn tập với $(2,2)$: $0$, $0{,}1211$, $0{,}6914$, $0$, $0{,}2099$, $0{,}0784$, tổng $1{,}1007$, là $\mathbb E[K]$ của mạch 3. Với $(20,5)$, $s=0{,}8$: $1-0{,}67232^{20}\approx0{,}999644$. Hệ quả 06.9: cặp đạt ngưỡng bị sót với xác suất đúng $(1-s^r)^b$; với $s=0{,}8$, $(20,5)$: $0{,}000356$, khoảng một cặp trong $2\,800$. Nguồn: ghi chú Bài 06, §2.3, Định lý 06.8, Hệ quả 06.9, Ví dụ 06.5, 06.9.
- **Quyết định:** sửa (vòng 1: dòng "Trực quan." nói $r$ hạ mọi cặp; đường $P_{2,2}$ sáu chấm chưa vẽ vì trần 30 của trang có hình, mục "Đề xuất vòng 1 chưa làm"). **note-topic-id:** `lec-06-topic-05`. **Mục tiêu:** 2.

#### `lec06-s02-10` — Ý tưởng chứng minh: xác suất thành ứng viên

- **Mạch / bước:** 2, bước 8 (chứng minh); trả lời câu hỏi của mạch bằng số.
- **Mục đích:** ba bước của chứng minh, cùng tên với nhãn của ghi chú; hình chạy ba bước cho cặp $s=0{,}8$ và $s=0{,}3$ với $(20,5)$.
- **Việc của sinh viên:** tính ba số theo ba bước cho cặp $(1,4)$ với $(2,2)$: $4/9$, $25/81$, $56/81$; đối chiếu hai hàng của hình.
- **Loại NT30:** quá trình (H5).
- **Nguồn:** chứng minh Định lý 06.8; Hệ quả 06.9; Ví dụ 06.5.
- **Mặt trang:** danh sách đánh số:
  1. "*Một dải.* $s^r$."
  2. "*Mọi dải.* Hàng rời nhau nên độc lập; khác cả $b$ dải: $(1-s^r)^b$."
  3. "*Biến cố bù.* $1-(1-s^r)^b$."
  - "$(20,5)$: cặp $0{,}8$ vào $0{,}9996$, cặp $0{,}3$ vào $0{,}0475$."
- **Hình:** `ba-buoc-xac-suat-slide.svg` (H5). Hai hàng ô nối bằng mũi tên; trên mũi tên «5 hàng», «20 dải», «lấy phần bù». Hàng «$s=0{,}8$»: «một dải» $0{,}33$ → «khác mọi dải» $0{,}000356$ → «ít nhất một» $0{,}9996$. Hàng «$s=0{,}3$»: $0{,}0024$ → $0{,}9525$ → $0{,}0475$. Ô cuối hai hàng viền đậm, nhãn «gần như chắc», «hiếm». Phần tô: hai ô cuối.
- **Ghi chú diễn giả:** bước *Mọi dải* dùng hai điều: các dải dùng tập hàng rời nhau, và các hoán vị độc lập, nên các biến cố "trùng ở dải $j$" độc lập; $(1-s^r)^b$ là xác suất bỏ sót của Hệ quả 06.9. Cặp $(1,4)$ với $(2,2)$: $4/9$, $(5/9)^2=25/81$, $56/81$. Hai hàng của hình: $0{,}67232^{20}\approx0{,}000356$, $(1-0{,}00243)^{20}\approx0{,}9525$; đó là câu trả lời của câu hỏi mạch: $(20,5)$ đưa cặp $s=0{,}8$ vào gần như chắc, cặp $s=0{,}3$ vào với xác suất khoảng $0{,}05$. Hàm băm của bảng không vào công thức vì bảng so khóa đầy đủ (Nhận xét 06.11 nói về hàm băm affine thay hoán vị: khi đó $P$ chỉ gần đúng). Nguồn: ghi chú Bài 06, §2.3, chứng minh Định lý 06.8.
- **Quyết định:** sửa (vòng 1: H5 vẽ lại theo Ví dụ 06.5 cho hai cặp; bước 2 nói "sót"). Vòng 2: ba bước rút gọn; thêm dòng trả lời câu hỏi mạch với $(20,5)$. Vòng 3: bước *Mọi dải* nêu lý do độc lập; H5 «khác mọi dải». **note-topic-id:** `lec-06-topic-05`. **Mục tiêu:** 2.

#### `lec06-s02-11` — Chi phí: PHÂN-DẢI-VÀ-XÁC-MINH

- **Mạch / bước:** 2, bước 8 (độ phức tạp).
- **Mục đích:** đếm bước × số lần × chi phí, tốt nhất, kỳ vọng, xấu nhất và bộ nhớ, với cột số của bốn tập.
- **Việc của sinh viên:** đối chiếu cột "Bốn tập" với lần chạy tay.
- **Loại NT30:** bảng đếm.
- **Nguồn:** Mệnh đề 06.10; Ví dụ 06.6.
- **Mặt trang:**
  - "**Mô hình:** băm $O(1)$ kỳ vọng; Jaccard $T_J$."
  - bảng `Bước | Số lần | Bốn tập | Đóng góp`: *lập khóa*, *chèn thùng* | $bC$ | $8$ | $O(nC)$; duyệt danh sách | $b$ | $2$ | $O(bC)$; *phát cặp* | $Q$ | $1$ | $O(Q)$; *xác minh* | $K$ | $1$ | $KT_J$
  - "Tốt nhất $O(nC)$; xấu nhất $Q=b\binom C2$; trung bình phụ thuộc $s$."
  - "Bộ nhớ: $O(rC+K)$."
- **Ghi chú diễn giả:** mỗi lượt *lập khóa*, *chèn thùng* tốn $O(r)$; duyệt danh sách tốn $O(C)$ mỗi dải. $Q=\sum_j\sum_L\binom{\lvert L\rvert}{2}$ là số lượt phát, $K=\lvert\mathcal C\rvert\le Q$; kỳ vọng $O(nC+Q+KT_J)$. Tốt nhất mọi thùng một cột: $Q=K=0$, chi phí $O(nC)$ của một lượt đọc chữ ký. Xấu nhất mọi cột trùng mọi dải: $Q=b\binom C2$, $K=\binom C2$, tốn hơn xét mọi cặp. Bộ nhớ ngoài $\mathrm{SIG}$: $O(rC)$ cho bảng một dải cộng $O(K)$ cho $\mathcal C$. Bốn tập đặc trưng: 8 lượt chèn đọc 16 giá trị; một Jaccard tốn không quá $\lvert S_1\rvert+\lvert S_4\rvert=5$ phép so. Bảng một dải bỏ trước dải sau. Số $Q$, $K$ phụ thuộc dữ liệu; mạch 3 tính kỳ vọng của chúng. Nguồn: ghi chú Bài 06, §2.4, Mệnh đề 06.10, Ví dụ 06.6.
- **Quyết định:** sửa (vòng 1: cột "Bốn tập" thay cột "Mỗi lần"; tốt nhất và bộ nhớ trên mặt trang). Vòng 2: tốt nhất và xấu nhất đọc được. Vòng 3: ba trường hợp trên một dòng. **note-topic-id:** `lec-06-topic-06`. **Mục tiêu:** 2.

#### `lec06-s02-12` — Bài tập: bốn dải một hàng

- **Mạch / bước:** 2, bước 10 (bài tập).
- **Mục đích:** chạy lại thuật toán với $(4,1)$, so công việc với $(2,2)$.
- **Việc của sinh viên:** lập thùng bốn dải, đếm $Q$, $K$.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 06.1 (ghi chú §2.4).
- **Mặt trang:**
  - "**Câu hỏi:** bốn tập, $(b,r)=(4,1)$, $t=1/2$: tìm $Q$, $\mathcal C$ và $\widehat R$."
  - bảng `Dải | Hàng | Thùng nhiều cột`: $1$ | $(1,3,0,1)$ | $1:\{1,4\}$; $2$ | $(0,2,0,0)$ | $0:\{1,3,4\}$; $3$ | $(0,3,0,0)$ | $0:\{1,3,4\}$; $4$ | $(3,0,1,0)$ | $0:\{2,4\}$
  - "**Lời giải:** $Q=8$; $\mathcal C=\{(1,3),(1,4),(2,4),(3,4)\}$; $\widehat R=\{(1,4)\}$."
  - "$Q=8$, $K=4$: ba ứng viên giả so với $(2,2)$."
- **Ghi chú diễn giả:** mỗi dải một hàng: khóa là cặp gồm $j$ và giá trị của hàng. Dải 2 và 3 đều có thùng giá trị 0 chứa cột 1, 3, 4, phát ba cặp mỗi dải; $(1,4)$ phát ở dải 1, 2, 3; $(1,3)$, $(3,4)$ phát hai lần, khử lặp giữ một. $Q=8$ lượt phát, $K=4$ ứng viên, ba ứng viên giả bị xác minh loại; bốn lần tính Jaccard thay vì một. Bài tập 06.2 (về nhà) tính $P_{2,2}$ và $P_{4,1}$ tại $s=1/4$ và $2/3$. Nguồn: ghi chú Bài 06, §2.4, Bài tập 06.1.
- **Quyết định:** sửa (vòng 1: dòng kết nói vì sao $Q$ gấp đôi $K$). Vòng 2: bảng có hàng chữ ký; dòng so với $(2,2)$. **note-topic-id:** `lec-06-topic-06`. **Mục tiêu:** 1, 2.

### Mạch 3 — Chọn số dải và số hàng theo ngưỡng

#### `lec06-s03-00` — Chọn số dải và số hàng theo ngưỡng

- **Vị trí:** điểm vào mạch 3; `section.strand-title`, `id="mach-3"`.
- **Mặt trang:** số "3."; tên "Chọn số dải và số hàng theo ngưỡng"; lead (21 âm tiết) "Chọn số dải, số hàng để đường xác suất vượt một nửa đúng tại ngưỡng, rồi đếm ứng viên kỳ vọng."; khóa "đường xác suất · ngưỡng một nửa · số ứng viên kỳ vọng".
- **Ghi chú diễn giả:** mạch 2 cho $P_{b,r}(s)$ với $(b,r)$ cho trước; cấu hình $(20,5)$ có $P=1/2$ tại $s\approx0{,}5087$, nên với $t=0{,}3$ cặp $s=0{,}3$ đạt ngưỡng vắng khỏi $\mathcal C$ với xác suất $0{,}9525$. Mạch này chọn $(b,r)$ theo $t$ và đếm công việc kỳ vọng trên kho một triệu tài liệu. Nguồn: ghi chú Bài 06, cuối §2, §3.
- **Quyết định:** thêm. **Mục tiêu:** 3.

#### `lec06-s03-01` — Ngưỡng 0,8: hai cấu hình cùng 100 hàng

- **Mạch / bước:** 3, bước 1–2 của cải tiến (giới hạn của cấu hình cố định, ví dụ).
- **Mục đích:** giới hạn bằng số: cấu hình cố định không hợp mọi ngưỡng; đường lý tưởng là bậc thang tại $t$, nên chỗ dốc nhất phải đặt tại $t$.
- **Việc của sinh viên:** đọc bốn chấm trên hình: ứng viên giả tại $s=0{,}6$, cặp sót tại $s=0{,}8$.
- **Loại NT30:** so sánh (H6).
- **Nguồn:** đầu §3; Ví dụ 06.7.
- **Mặt trang:**
  - "$t=0{,}8$, cặp $s=0{,}6$: $(20,5)$ đưa vào $\mathcal C$ với xác suất $0{,}80$, $(10,10)$ $0{,}06$."
  - "Đường xác suất (S-curve) tốt: thấp bên trái $t$, cao bên phải, vượt $1/2$ tại $t$."
- **Hình:** `duong-xac-suat-slide.svg` (H6, vẽ lại ở vòng 1; vòng 2 thêm nhãn trục dọc «$P=1-(1-s^r)^b$» và đoạn «cách 0,04» từ dấu $s_{1/2}=0{,}76$ tới vạch $t$; đặc tả ở mục 5).
- **Ghi chú diễn giả:** $n=100$ có chín cấu hình $(b,r)$ với $br=100$. Bảng của Ví dụ 06.7: $P_{20,5}$ bằng $0{,}047494$; $0{,}470051$; $0{,}999644$ và $P_{10,10}$ bằng $0{,}000059$; $0{,}009723$; $0{,}678860$ tại $s=0{,}3$; $0{,}5$; $0{,}8$. Với $t=0{,}8$, $(10,10)$ ít ứng viên giả hơn nhưng sót cặp $s=0{,}8$ với xác suất $0{,}321$, chấm «sót 32%» của hình. Hai số trên mặt trang là $0{,}8019$ theo $(20,5)$ và $0{,}0588$ theo $(10,10)$. Đường lý tưởng là bậc thang tại $t$; đường xác suất (S-curve) dốc nhất quanh ngưỡng một nửa, nên trang sau đặt ngưỡng một nửa tại $t$. Nguồn: ghi chú Bài 06, §3.1, Ví dụ 06.7.
- **Quyết định:** sửa (vòng 1: tiêu đề nói một ngưỡng; dòng "đường tốt"; H6 thêm bậc thang lý tưởng, hai miền và chấm $s=0{,}8$). Vòng 2: dòng thay số $t=0{,}8$, cặp $s=0{,}6$; H6 thêm nhãn. **note-topic-id:** `lec-06-topic-07`. **Mục tiêu:** 3.

#### `lec06-s03-02` — Ngưỡng một nửa của đường xác suất

- **Mạch / bước:** 3, bước 4 (tính chất).
- **Mục đích:** công thức trung tâm của mạch, với nhãn thành phần, thay số, trực quan.
- **Việc của sinh viên:** tính $s_{1/2}$ của $(20,5)$, so với xấp xỉ.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Mệnh đề 06.12; đoạn sau chứng minh.
- **Mặt trang:**
  - "**Mệnh đề.** $P_{b,r}$ tăng ngặt, bằng $1/2$ tại"
  - công thức hiển thị: $s_{1/2}=\Bigl(\underbrace{1-2^{-1/\tB b}}_{(1)}\Bigr)^{1/\tA r}<\Bigl(\underbrace{\frac{1}{\tB b}}_{(2)}\Bigr)^{1/\tA r}$
  - `.formula-legend`: "(1) một dải trùng · mũ $1/r$: về một hàng · (2) trung bình một dải trùng"
  - "$(\tB{20},\tA5)$: $s_{1/2}\approx0{,}5087$, xấp xỉ $0{,}5493$."
  - "**Trực quan.** $r$ tăng, dải khó trùng: $s_{1/2}$ từ $0{,}51$ lên $0{,}76$."
- **Ghi chú diễn giả:** (1) là xác suất một dải phải trùng để $(1-s^r)^b=1/2$; (2) lấy căn bậc $r$ đưa xác suất của dải về Jaccard của một hàng. Tăng $r$ dời ngưỡng sang phải, tăng $b$ dời sang trái. Tại xấp xỉ $0{,}5493$ của $(20,5)$, $Ppprox0{,}6415$. Xấp xỉ $(1/b)^{1/r}$ hay dùng luôn lớn hơn ngưỡng thật; $(16,4)$: $0{,}4538$ so với $0{,}5$; $(10,10)$: $0{,}7631$ so với $0{,}7943$. Ngưỡng một nửa (thuật ngữ của bài) là nơi đường xác suất cắt mức $1/2$; cặp có $s$ lớn hơn nó thành ứng viên với xác suất lớn hơn $1/2$. Nguồn: ghi chú Bài 06, §3.1, Mệnh đề 06.12.
- **Quyết định:** sửa (vòng 1: ba nhãn thành phần; dòng "Trực quan." dùng số của H6). Vòng 2: chú giải nói xấp xỉ đo gì; dòng trực quan có số. Vòng 3: ngoặc (2) dưới $1/b$. **note-topic-id:** `lec-06-topic-07`. **Mục tiêu:** 3.

#### `lec06-s03-03` — Ý tưởng chứng minh: ngưỡng một nửa

- **Mạch / bước:** 3, bước 4 (chứng minh).
- **Mục đích:** ba bước (a), (b), (c) của chứng minh.
- **Việc của sinh viên:** kiểm bước (b) bằng $(20,5)$.
- **Loại NT30:** chữ (chứng minh ba bước), không hình.
- **Nguồn:** chứng minh Mệnh đề 06.12.
- **Mặt trang:** danh sách đánh số:
  1. "(a) *Tăng ngặt.* $q=s^r$: một dải trùng; $s$ lớn thì $q$ lớn, ít nhất một dải trùng dễ hơn."
  2. "(b) *Đi ngược ba bước.* Mọi dải trượt: $(1-s^r)^b=1/2$; một dải trượt: $2^{-1/b}$; một dải trùng: $s^r=1-2^{-1/b}$."
  3. "(c) *Bernoulli.* $(1+1/b)^b\ge2$ cho $2^{-1/b}\ge b/(b+1)$, và $b/(b+1)>1-1/b$; lấy căn bậc $r$."
- **Ghi chú diễn giả:** (a) là hợp của hai hàm tăng ngặt $s\mapsto s^r$ và $q\mapsto1-(1-q)^b$. (b) đi ngược ba bước *Một dải*, *Mọi dải*, *Biến cố bù* của trang ý tưởng chứng minh ở mạch 2; nghiệm duy nhất theo (a); lấy căn bậc $r$ về một hàng. Ở (c), $\frac b{b+1}-\bigl(1-\frac1b\bigr)=\frac1{b(b+1)}>0$, nên $1-2^{-1/b}<1/b$; căn bậc $r$ là hàm tăng nên giữ chiều bất đẳng thức. Kiểm (b) với $(20,5)$: $2^{-1/20}\approx0{,}96594$, $1-0{,}96594=0{,}03406$, căn bậc 5 cho $0{,}5087$. Nguồn: ghi chú Bài 06, §3.1, chứng minh Mệnh đề 06.12.
- **Quyết định:** thêm. Vòng 2: (a), (b) viết theo trực giác, bản hình thức ở ghi chú diễn giả. **note-topic-id:** `lec-06-topic-07`. **Mục tiêu:** 3.

#### `lec06-s03-04` — Thuật toán: CHỌN-SỐ-DẢI

- **Mạch / bước:** 3, bước 5–6 (ý tưởng, mã giả).
- **Mục đích:** duyệt mọi ước của $n$, giữ cấu hình có ngưỡng gần $t$ nhất.
- **Việc của sinh viên:** nói ý tưởng bằng một câu, chỉ ra đầu ra đi vào đâu.
- **Loại NT30:** listing một cột.
- **Nguồn:** §3.2; Thuật toán 06.13; `chon_tham_so.py`.
- **Mặt trang:**
  - "Thử mọi cách chia $n$ hàng, giữ cách đặt $s_{1/2}$ gần $t$ nhất."
  - "**Đầu vào:** $n$ hàng chữ ký, ngưỡng Jaccard $t$."
  - "**Đầu ra:** $(b,r)$ cho PHÂN-DẢI-VÀ-XÁC-MINH."
  - listing:

```text
CHỌN-SỐ-DẢI(n, t)
1  tốt nhất ← chưa có; sai lệch ← +∞
2  với r = 1, …, n
3      nếu r không là ước của n: sang r kế  ▷ duyệt ước
4      b ← n / r
5      s½ ← NGƯỠNG-MỘT-NỬA(b, r)       ▷ tính ngưỡng
6      nếu |s½ − t| < sai lệch          ▷ giữ cấu hình gần nhất
7          tốt nhất ← (b, r); sai lệch ← |s½ − t|
8  trả tốt nhất

NGƯỠNG-MỘT-NỬA(b, r)
1  trả (1 − 2^(−1/b))^(1/r)
```

- **Ghi chú diễn giả:** thuật toán giống tìm phần tử nhỏ nhất của dãy, với khóa so $\lvert s_{1/2}-t\rvert$. Phép so ngặt "<" giữ cấu hình gặp trước khi hòa, tức cấu hình có $r$ nhỏ hơn. Hàm `chon_so_dai(100, 0.5)` của gói trả $(20,5)$. Biến thể khi sót cặp đắt: chỉ xét cấu hình có $s_{1/2}\le t$. Đường xác suất của một cấu hình vẽ bằng `duong_xac_suat`. Nguồn: ghi chú Bài 06, §3.2, Thuật toán 06.13.
- **Quyết định:** sửa (vòng 1: câu ý tưởng thay câu so sánh; đầu vào nói nghĩa của $n$, $t$; đầu ra nói nơi dùng). **note-topic-id:** `lec-06-topic-08`. **Mục tiêu:** 3.

#### `lec06-s03-05` — Ví dụ: chọn cấu hình cho 12 hàng, ngưỡng 0,5 ▶

- **Mạch / bước:** 3, bước 6 (chạy tay); câu hỏi của mạch 3 (NT33); ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy CHỌN-SỐ-DẢI trên sáu ước của 12; thấy xấp xỉ chọn sai.
- **Việc của sinh viên:** chọn đáp án trắc nghiệm trước khi hàng cuối hiện.
- **Loại NT30:** bảng vết (hàng hiện dần).
- **Nguồn:** Ví dụ 06.8.
- **Mặt trang:**
  - "**Câu hỏi:** dòng 5 dùng xấp xỉ $(1/b)^{1/r}$ thì trả (A) $(4,3)$, (B) $(6,2)$ hay (C) $(3,4)$?"
  - bảng `$(\tB b,\tA r)$ | $s_{1/2}$ | $\lvert s_{1/2}-t\rvert$ | $\lvert(1/b)^{1/r}-t\rvert$ | tốt nhất`: $(12,1)$ | $0{,}0561$ | $0{,}4439$ | $0{,}4167$ | $(12,1)$; $(6,2)$ | $0{,}3303$ | $0{,}1697$ | $0{,}0918$ | $(6,2)$; $(4,3)$ | $0{,}5419$ | $0{,}0419$ | $0{,}13$ | $(4,3)$; $(3,4)$ | $0{,}6739$ | $0{,}1739$ | $0{,}2598$ | $(4,3)$; $(2,6)$ | $0{,}8149$ | $0{,}3149$ | $0{,}3909$ | $(4,3)$; $(1,12)$ | $0{,}9439$ | $0{,}4439$ | $0{,}5$ | $(4,3)$
  - "**Lời giải:** (B): xấp xỉ luôn lớn hơn, lệch $0{,}09$ nhưng $s_{1/2}$ thật $0{,}33$; thuật toán trả $(4,3)$."
- **Fragment:** sáu hàng (mỗi hàng một lượt *duyệt ước*, *tính ngưỡng*, *giữ cấu hình gần nhất*), rồi dòng "Lời giải:". Ô "tốt nhất" đổi giá trị ở hàng 1–3 viền đậm.
- **Ghi chú diễn giả:** các $r=5,7,8,9,10,11$ không là ước của 12: *duyệt ước* bỏ qua. Hàng cuối hòa $0{,}4439$ với hàng đầu, phép so ngặt giữ $(12,1)$ ở lượt đó rồi đã thay. Theo xấp xỉ, sai lệch là $0{,}13$; $0{,}0918$; $0{,}2598$ cho (A), (B), (C), nên (B); xấp xỉ luôn lớn hơn $s_{1/2}$ (trang ngưỡng một nửa) nên đẩy lệch lựa chọn. (C) $(3,4)$ đảo vai $b$ và $r$, có $s_{1/2}=0{,}6739$. Cột "sai lệch" là $\lvert s_{1/2}-t\rvert$; *giữ cấu hình gần nhất* đổi tốt nhất ở hàng 1, 2, 3 rồi giữ $(4,3)$. Xấp xỉ $(1/6)^{1/2}=0{,}4082$ gần $0{,}5$ hơn $(1/4)^{1/3}=0{,}6300$, nên dùng xấp xỉ sẽ chọn $(6,2)$, ngưỡng thật $0{,}3303$ xa $t$. Với $(4,3)$: $P_{4,3}(0{,}3)\approx0{,}1037$, $P_{4,3}(0{,}8)\approx0{,}9433$. Nguồn: ghi chú Bài 06, §3.2, Ví dụ 06.8.
- **Quyết định:** sửa (vòng 1: cột cấu hình $(b,r)$ và cột "tốt nhất" sau mỗi lượt; lời giải nêu lý do). Vòng 2: câu hỏi về xấp xỉ; hai cột lệch thật, lệch xấp xỉ. Vòng 3: hai cột lệch viết bằng công thức; lời giải "xấp xỉ luôn lớn hơn". **note-topic-id:** `lec-06-topic-08`. **Mục tiêu:** 3.

#### `lec06-s03-06` — Chi phí: CHỌN-SỐ-DẢI

- **Mạch / bước:** 3, bước 8 (bất biến, chi phí).
- **Mục đích:** bất biến của vòng và số phép tính.
- **Việc của sinh viên:** đếm số lần *tính ngưỡng* khi $n=12$, $n=100$.
- **Loại NT30:** chữ.
- **Nguồn:** §3.2, đoạn sau Thuật toán 06.13.
- **Mặt trang:**
  - "**Bất biến:** sau lượt $r$, giữ ước $r'\le r$ gần $t$ nhất."
  - "*Khởi tạo* sai lệch $+\infty$; *kết thúc* tại $r=n$."
  - "$n=12$: 12 lượt, 6 lần *tính ngưỡng*; $O(n)$."
  - "**Nhận xét.** Sót đắt hơn: chỉ xét $s_{1/2}\le t$, để $P(t)\ge1/2$."
- **Ghi chú diễn giả:** $n$ lượt *duyệt ước*, $\nu(n)$ lần *tính ngưỡng*, với $\nu(n)$ là số ước của $n$: $\nu(12)=6$, $\nu(100)=9$; bộ nhớ $O(1)$; mọi đầu vào cùng $n$ lượt. Duy trì: lượt có ước chỉ thay tốt nhất khi sai lệch nhỏ hơn hẳn. Bất biến suy ra kết quả đúng khi $r=n$. Biến thể "chỉ xét $s_{1/2}\le t$" chỉ bảo đảm $P(t)\ge1/2$, tức sót tại $t$ không quá một nửa, chưa bảo đảm sót nhỏ; với $n=12$, $t=0{,}5$ nó trả $(6,2)$, trùng lựa chọn sai của xấp xỉ ở trang trước nhưng vì lý do khác (vòng 3 chuyển ví dụ này khỏi mặt trang). Chi phí không đáng kể so với lượt đọc chữ ký $O(nC)$; cái giá thật nằm ở $Q$ và $K$ mà cấu hình gây ra, xét ở trang sau. Nguồn: ghi chú Bài 06, §3.2.
- **Quyết định:** sửa (vòng 1: khởi tạo, kết thúc; số của $n=12$). Vòng 2: nhận xét chọn $s_{1/2}\le t$ khi sót đắt. Vòng 3: nhận xét nói đúng giới hạn của biến thể; ví dụ $(6,2)$ xuống ghi chú diễn giả. **note-topic-id:** `lec-06-topic-08`. **Mục tiêu:** 3.

#### `lec06-s03-07` — Kỳ vọng của phân dải: số ứng viên, số lượt phát

- **Mạch / bước:** 3, bước 8 (đánh giá công việc kỳ vọng).
- **Mục đích:** công thức kỳ vọng của $K$ và $Q$, thay số trên bốn tập đặc trưng.
- **Việc của sinh viên:** cộng cột của bảng; so $(2,2)$ với $(4,1)$.
- **Loại NT30:** công thức có nhãn thành phần và bảng.
- **Nguồn:** Mệnh đề 06.14; Ví dụ 06.9.
- **Mặt trang:**
  - "**Mệnh đề.** $s_{cc'}$: Jaccard của $(c,c')$."
  - công thức hiển thị: $\mathbb E[K]=\sum_{c<c'}\underbrace{P_{\tB b,\tA r}(s_{cc'})}_{(1)},\qquad\mathbb E[Q]=\underbrace{\tB b}_{(3)}\sum_{c<c'}\underbrace{s_{cc'}^{\,\tA r}}_{(2)},\qquad O\bigl(nC+\mathbb E[Q]+\mathbb E[K]\,T_J\bigr)$
  - `.formula-legend`: "(1) vào $\mathcal C$ · (2) trùng một dải · (3) mỗi dải một lượt"
  - bảng `Cặp | $s$ | $P_{\tB2,\tA2}(s)$ | $\tB2s^{\tA2}$`: $(1,2)$ | $0$ | $0$ | $0$; $(1,3)$ | $1/4$ | $0{,}121$ | $0{,}125$; $(1,4)$ | $2/3$ | $0{,}691$ | $0{,}889$; $(2,3)$ | $0$ | $0$ | $0$; $(2,4)$ | $1/3$ | $0{,}210$ | $0{,}222$; $(3,4)$ | $1/5$ | $0{,}078$ | $0{,}080$; tổng | | $1{,}1007$ | $1{,}3161$
  - "**Trực quan.** $(1,4)$ góp $0{,}889$ vào $Q$, $0{,}691$ vào $K$."
- **Ghi chú diễn giả:** chứng minh bằng tuyến tính của kỳ vọng: $K$ là tổng các chỉ báo "cặp thuộc $\mathcal C$", $Q$ là tổng theo dải các chỉ báo "cặp trùng ở dải $j$". $\mathbb E[Q]$ với $(2,2)$: $2(0+1/16+4/9+0+1/9+1/25)=2\,369/1\,800$. Hệ số $b$: mỗi dải một lần phát. Với $(4,1)$: $\mathbb E[K]\approx3{,}0641$, $\mathbb E[Q]=5{,}8$. Một lần chạy của Ví dụ 06.4 có $K=1$; kỳ vọng $1{,}1007$ là trung bình trên các lần chọn hoán vị. Nguồn: ghi chú Bài 06, §3.3, Mệnh đề 06.14, Ví dụ 06.9.
- **Quyết định:** sửa (vòng 1: bảng sáu cặp thay dòng thay số; hệ số $b$ (mỗi dải một lần phát) và số của $(4,1)$ ở ghi chú). Vòng 2: thêm nhãn (3) và chi phí trong công thức; dòng trực quan có số; bỏ dòng nhắc lại. **note-topic-id:** `lec-06-topic-09`. **Mục tiêu:** 2.

#### `lec06-s03-08` — Kho một triệu tài liệu với 20 dải 5 hàng

- **Mạch / bước:** 3, bước 9 (đánh giá trên dữ liệu lớn).
- **Mục đích:** cận trên của số ứng viên giả kỳ vọng và thời gian xác minh, với giả thiết nêu rõ.
- **Việc của sinh viên:** nhân số cặp với xác suất.
- **Loại NT30:** so sánh (H7).
- **Nguồn:** §3.3, đoạn kho một triệu tài liệu.
- **Mặt trang:**
  - "**Giả thiết:** mọi cặp ngoài kết quả có $s\le0{,}1$."
  - "$P$ tăng: mỗi cặp đó vào $\mathcal C$ với xác suất $\le P_{20,5}(0{,}1)$."
  - "Ứng viên giả kỳ vọng $\le10^8$, xác minh $2{,}8$ giờ."
- **Hình:** `kho-mot-trieu-slide.svg` (H7; vòng 1 thêm mũi tên «$\times2\cdot10^{-4}$» giữa hai thanh và nhãn «$10^5$ phép/cặp»; vòng 2 thêm nhãn «Jaccard tập gốc», «1 ns/phép»).
- **Ghi chú diễn giả:** $499\,999\,500\,000\times1{,}9998\cdot10^{-4}\approx10^8$; vì $P$ tăng, mọi cặp $s\le0{,}1$ có xác suất không quá $P_{20,5}(0{,}1)$, nên $10^8$ là cận trên của kỳ vọng, không phải số đếm. Một phép Jaccard trên hai tài liệu $50\,000$ ký tự tính khoảng $10^5$ ns: $10^8$ lần cho khoảng $10^{13}$ ns, so với $5\cdot10^{16}$ ns nếu xác minh mọi cặp. Lọc thêm bằng $\widehat s$ trên chữ ký (Nhận xét 06.15) giảm số Jaccard nhưng thêm cặp sót. Nguồn: ghi chú Bài 06, §3.3, Nhận xét 06.15.
- **Quyết định:** sửa (vòng 1: chuỗi lý lẽ "$P$ tăng, nên…" trên mặt trang; 579 ngày do nhãn H7 mang). Vòng 2: H7 thêm «Jaccard tập gốc». **note-topic-id:** `lec-06-topic-09`. **Mục tiêu:** 2, 3.

#### `lec06-s03-09` — Bài tập: hai cấu hình cho ngưỡng 0,8

- **Mạch / bước:** 3, bước 10 (bài tập).
- **Mục đích:** đổi ứng viên giả lấy cặp sót.
- **Việc của sinh viên:** tính bốn xác suất, chọn cấu hình theo mục tiêu.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 06.3 (ghi chú §3.3).
- **Mặt trang:**
  - "**Câu hỏi:** so $(20,5)$ với $(10,10)$."
  - bảng `$(b,r)$ | sót $s=0{,}8$ | vào $\mathcal C$, $s=0{,}3$`: $(20,5)$ | $0{,}000356$ | $0{,}047494$; $(10,10)$ | $0{,}321140$ | $0{,}000059$
  - "**Lời giải:** $(10,10)$ ít ứng viên giả hơn 800 lần, sót $0{,}32$."
  - "Chỉ xét $s_{1/2}\le t$ vẫn trả $(10,10)$; sót nhỏ cần $(20,5)$."
- **Ghi chú diễn giả:** sót $=(1-s^r)^b$: $0{,}67232^{20}$ và $(1-0{,}8^{10})^{10}=0{,}892626^{10}\approx0{,}321$. Vào $\mathcal C$ $=P_{b,r}(0{,}3)$, sót $=1-P$. $0{,}047494/0{,}000059\approx805$. CHỌN-SỐ-DẢI với $t=0{,}8$ trả $(10,10)$, sai lệch $0{,}0369$: tiêu chí $\lvert s_{1/2}-t\rvert$ không nói giá của cặp sót. Chọn $(10,10)$ khi xác minh đắt và sót được phép; chọn $(20,5)$ khi sót đắt. Biến thể "chỉ xét $s_{1/2}\le t$" cũng trả $(10,10)$, vì $s_{1/2}=0{,}7631\le0{,}8$; khi đó $P_{10,10}(0{,}8)\approx0{,}68$, sót $0{,}32$: biến thể chỉ giữ sót dưới một nửa. Sót nhỏ cần $s_{1/2}$ thấp hẳn dưới $t$, như $(20,5)$ với $s_{1/2}=0{,}5087$. Bài tập 06.4 (về nhà) tính cận số ứng viên giả của $(10,10)$ trên kho một triệu tài liệu. Nguồn: ghi chú Bài 06, §3.3, Bài tập 06.3.
- **Quyết định:** sửa (vòng 1: "vào $\mathcal C$" thay "nhận"; lời giải nối với CHỌN-SỐ-DẢI; dòng kết nêu lựa chọn). Vòng 2: dòng cuối nói lựa chọn. Vòng 3: dòng cuối gỡ mâu thuẫn với `s03-06`. **note-topic-id:** `lec-06-topic-09`. **Mục tiêu:** 2, 3.

### Mạch 4 — Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép

#### `lec06-s04-00` — Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép

- **Vị trí:** điểm vào mạch 4; `section.strand-title`, `id="mach-4"`.
- **Mặt trang:** số "4."; tên "Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép"; lead (22 âm tiết) "Véc-tơ không có MinHash: một họ hàm cho cặp gần trùng nhiều hơn cặp xa thay được vai đó."; khóa "độ đo khoảng cách · họ nhạy cảm · ghép đồng thời · ghép ít nhất một".
- **Ghi chú diễn giả:** mọi kết quả của mạch 2–3 chỉ dùng một tính chất của MinHash: một hàng trùng với xác suất $s$. Hai véc-tơ bốn chiều có Jaccard tập chỉ số 1 dù góc $38{,}05^\circ$. Mạch này tách tính chất đó thành định nghĩa họ nhạy cảm, viết lại phân dải cho một họ bất kỳ, và tính bộ tham số sau ghép. Mạch 5 cung cấp họ cho Hamming, góc, Euclid. Nguồn: ghi chú Bài 06, cuối §3, §4.
- **Quyết định:** sửa (vòng 1: lead nêu vấn đề). **Mục tiêu:** 4.

#### `lec06-s04-01` — So sánh bốn độ đo khoảng cách

- **Mạch / bước:** 4, bước 4 (tính chất của dữ liệu bài toán 2).
- **Mục đích:** bốn độ đo dùng trong bài trên một bảng, mỗi độ đo một ví dụ số.
- **Việc của sinh viên:** tính lại một ô mỗi hàng.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** Định nghĩa 06.16, 06.18, 06.19, Mệnh đề 06.17; Ví dụ 06.10, 06.11.
- **Mặt trang:**
  - bảng `Độ đo | Công thức | Ví dụ | Miền`: Euclid (Euclidean distance) | $\lVert x-y\rVert_2$ | $(2,7)$, $(6,4)$: $5$ | véc-tơ số; Jaccard (Jaccard distance) | $1-\mathrm{SIM}(S,T)$ | $S_1$, $S_4$: $1/3$ | tập; góc (angular distance) | $\arccos\frac{x\cdot y}{\lVert x\rVert_2\lVert y\rVert_2}$ | $(1,2,-1)$, $(2,1,1)$: $60^\circ$ | véc-tơ khác 0; Hamming (Hamming distance) | $d_H$: số vị trí khác | $x_1=10101$, $x_2=11110$: $3$ | véc-tơ bit
  - "$(3,4,5,6)$, $(4,3,2,1)$: tập chỉ số khác 0 như nhau nên $d_J=0$, dù góc $38{,}05^\circ$."
  - "**Nhắc lại:** cặp $d\le d_1$ hay vào $\mathcal C$, cặp $d\ge d_2$ hiếm vào."
- **Ghi chú diễn giả:** MinHash và phân dải chỉ phục vụ Jaccard; hai véc-tơ bốn chiều của mạch 1 có cùng tập chỉ số khác 0, nên MinHash coi chúng trùng nhau dù góc $38{,}05^\circ$. Mạch này tìm cho mỗi độ đo một họ hàm đóng vai MinHash. Cặp bit $x_1$, $x_2$ là hai véc-tơ của trang chạy tay. Cặp đầu: $L_1=7$, $L_\infty=4$. $L_q$ là $\bigl(\sum_i\lvert x_i-y_i\rvert^q\bigr)^{1/q}$, $q\ge1$; $L_\infty$ là độ lệch lớn nhất. Phản ví dụ $q=1/2$ với ba điểm $(0,0)$, $(1,0)$, $(1,1)$: khoảng cách $4$ giữa hai đầu lớn hơn tổng $2$. Góc nằm trong $[0,\pi]$; $\cos\theta$ là độ tương đồng cosin (cosine similarity), còn $1-\cos\theta$ không là độ đo ($1>0{,}586$ ở ghi chú). Hamming chỉ cho hai véc-tơ cùng độ dài. Nguồn: ghi chú Bài 06, §4.1, Định nghĩa 06.16–06.19, Ví dụ 06.10, 06.11.
- **Quyết định:** sửa (vòng 1: dòng cuối dùng hai véc-tơ của mạch 1). Vòng 2: dòng cuối nói $d_J=0$; cột công thức ghi $d_H$. Vòng 3: dòng nhắc lại bài toán 2; "tập chỉ số khác 0". **note-topic-id:** `lec-06-topic-10`. **Mục tiêu:** 6.

#### `lec06-s04-02` — Khoảng cách Jaccard là xác suất khác MinHash

- **Mạch / bước:** 4, bước 4 (tính chất nối hai bài toán).
- **Mục đích:** viết tính chất của MinHash theo khoảng cách, chuẩn bị định nghĩa họ.
- **Việc của sinh viên:** thay $S_1$, $S_4$.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Mệnh đề 06.17.
- **Mặt trang:**
  - "**Mệnh đề.** $d_J$ là độ đo khoảng cách:"
  - công thức hiển thị: $\underbrace{d_J(S,T)}_{(1)}=1-\mathrm{SIM}(S,T)=\underbrace{\Pr_\pi\bigl[h_\pi(S)\ne h_\pi(T)\bigr]}_{(2)}$
  - `.formula-legend`: "(1): khoảng cách; (2): xác suất khác MinHash."
  - "**Trực quan.** $S_1$, $S_4$: MinHash khác khi $\mathrm c$ đứng đầu $S_1\cup S_4$, xác suất $1/3$."
- **Ghi chú diễn giả:** $S_1\cup S_4=\{\mathrm a,\mathrm c,\mathrm d\}$; MinHash khác nhau đúng khi phần tử đứng đầu hợp theo hoán vị là $\mathrm c$, xác suất $1/3=1-2/3$. Đẳng thức thứ hai là Định lý 05.16 viết cho biến cố bù. Bất đẳng thức tam giác của $d_J$ suy từ đẳng thức này: nếu $h(S)\ne h(U)$ thì $h(S)\ne h(T)$ hoặc $h(T)\ne h(U)$, rồi lấy xác suất. Mạch 2 dùng đúng tính chất "xác suất trùng giảm theo khoảng cách"; định nghĩa họ nhạy cảm giữ lại tính chất này cho độ đo khác. Nguồn: ghi chú Bài 06, §4.1, Mệnh đề 06.17.
- **Quyết định:** sửa (vòng 1: cơ chế cụ thể trong "Trực quan."; hai bước chứng minh ở ghi chú). **note-topic-id:** `lec-06-topic-10`. **Mục tiêu:** 4.

#### `lec06-s04-03` — Họ hàm băm nhạy cảm cục bộ

- **Mạch / bước:** 4, bước 5 (định nghĩa).
- **Mục đích:** định nghĩa họ $(d_1,d_2,p_1,p_2)$-nhạy cảm; hai bảo đảm và miền giữa.
- **Việc của sinh viên:** chỉ ra miền không có bảo đảm.
- **Loại NT30:** cấu trúc (H8).
- **Nguồn:** Định nghĩa 06.20.
- **Mặt trang:**
  - "**Định nghĩa.** Họ $\mathcal H$ là $(d_1,d_2,p_1,p_2)$-nhạy cảm ($(d_1,d_2,p_1,p_2)$-sensitive), $d_1<d_2$, $p_1>p_2$, khi với mọi $x$, $y$:"
  - công thức hiển thị: $d(x,y)\le d_1\Rightarrow\Pr_h[h(x)=h(y)]\ge p_1;\qquad d(x,y)\ge d_2\Rightarrow\Pr_h[h(x)=h(y)]\le p_2$
  - "Băm nhạy cảm cục bộ (locality-sensitive hashing, LSH) dùng họ như vậy."
- **Hình:** `mien-gan-xa-slide.svg` (H8, vẽ lại ở vòng 1 thành đồ thị; vòng 2: trục dọc «xác suất theo $h$», đường MinHash nhãn «ví dụ: MinHash», dưới ba miền dùng lại nhãn và kiểu của H24 «hay vào $\mathcal C$», «không ràng buộc», «hiếm vào $\mathcal C$»; vòng 3 tách hai tầng: vùng đồ thị chỉ giữ cận của một hàm «$\ge0{,}7$», «không cận», «$\le0{,}4$» cùng đường «ví dụ: MinHash»; ba ô của H24 thành dải riêng dưới trục, tiêu đề nhỏ «đích bài toán»; mũi tên đứt từ «$\le0{,}4$» xuống «hiếm vào $\mathcal C$», nhãn «còn xa»; đặc tả ở mục 5).
- **Ghi chú diễn giả:** rút một $h$, băm cả hai điểm: xác suất lấy theo cách rút $h$ từ $\mathcal H$, cặp $x$, $y$ cố định. Đường «MinHash: $1-d$» trên hình là ví dụ của trang sau, với $d_1=0{,}3$, $d_2=0{,}6$; chấm $(0{,}1;0{,}9)$ cho thấy $p_1$ là cận, không phải giá trị. $p_1$ là cận dưới cho cả miền gần, $p_2$ là cận trên cho cả miền xa; giữa $d_1$ và $d_2$ định nghĩa không nói gì. Họ tốt khi $p_1$ lớn, $p_2$ nhỏ, khoảng $d_2-d_1$ hẹp. Nguồn: ghi chú Bài 06, §4.2, Định nghĩa 06.20.
- **Quyết định:** sửa (vòng 1: H8 vẽ thành đồ thị). Vòng 2: H8 dùng lại ba vùng của H24. Vòng 3: H8 tách cận của một hàm khỏi đích của bài toán. **note-topic-id:** `lec-06-topic-11`. **Mục tiêu:** 4.

#### `lec06-s04-04` — MinHash là một họ nhạy cảm, nhưng một hàm chưa đủ

- **Mạch / bước:** 4, bước 5 (ví dụ của định nghĩa).
- **Mục đích:** áp định nghĩa vào họ đã biết; cận khác giá trị.
- **Việc của sinh viên:** so cận $p_1=0{,}7$ với xác suất đúng của cặp $d_J=0{,}1$.
- **Loại NT30:** chữ và công thức.
- **Nguồn:** Hệ quả 06.21 và đoạn sau.
- **Mặt trang:**
  - "**Hệ quả.** Với $d_J$ và $d_1<d_2$ trong $[0,1]$, MinHash là họ $(d_1,d_2,1-d_1,1-d_2)$-nhạy cảm."
  - "Họ $(0{,}3;0{,}6;0{,}7;0{,}4)$: cặp gần có thể chỉ trùng $0{,}7$, cặp xa vẫn tới $0{,}4$."
  - "Cần nhiều hàm: gần lên sát 1, xa xuống sát 0."
- **Ghi chú diễn giả:** chứng minh từ Mệnh đề 06.17: $d_J\le d_1$ cho xác suất trùng $1-d_J\ge1-d_1$; $d_J\ge d_2$ cho $1-d_J\le1-d_2$. Lỗi hay gặp: đọc $p_1$ là xác suất của mọi cặp gần (câu hỏi tự kiểm tra 3 của §4). Nguồn: ghi chú Bài 06, §4.2, Hệ quả 06.21.
- **Quyết định:** thêm. Vòng 2: đổi vai: một hàm chưa đủ. **note-topic-id:** `lec-06-topic-11`. **Mục tiêu:** 4.

#### `lec06-s04-05` — Hai phép ghép: đồng thời và ít nhất một

- **Mạch / bước:** 4, bước 5 (ý tưởng của thuật toán, so với phân dải).
- **Mục đích:** hai phép ghép; phân dải là trường hợp riêng.
- **Việc của sinh viên:** chỉ ra $r$ và $b$ của phân dải trên hình.
- **Loại NT30:** cấu trúc (H9).
- **Nguồn:** Định nghĩa 06.22; Nhận xét 06.25.
- **Mặt trang:**
  - "**Định nghĩa.** Ghép đồng thời (AND-construction): cả $r$ hàm trùng."
  - "Ghép ít nhất một (OR-construction): một trong $b$ hàm trùng."
  - "Phân dải: đồng thời $r$ hàng, ít nhất một $b$."
- **Hình:** `ghep-nhom-slide.svg` (H9; vòng 1 nhãn «nhóm = dải», «hàm = hàng»; vòng 2 dải trên vẽ thành chuỗi ba cột ô «một hàm» → «đồng thời 2» → «ít nhất một 2», hai hàng «cặp gần» $0{,}8\to0{,}64\to0{,}8704$ và «cặp xa» $0{,}4\to0{,}16\to0{,}2944$; mũi tên nhãn «hạ», «nâng»; ngoặc dọc đầu «hiệu 0,4», cuối «hiệu 0,58», viền đậm; vòng 3 «hiệu» thay «cách», vì «cách» chỉ dùng cho $d$).
- **Ghi chú diễn giả:** một hàm quá hẹp để tách gần với xa: với hàm đọc một tọa độ, cặp bit gần $(x_1,x_3)$ trùng với xác suất $0{,}8$, cặp xa $(x_1,x_2)$ với $0{,}4$; cần nhiều hàm để cặp gần lên sát 1 và cặp xa xuống sát 0. Phân dải là ghép đồng thời $r$ MinHash trong một dải, rồi ghép ít nhất một trên $b$ dải. Thuật toán của mạch này làm đúng như phân dải, với hàng chữ ký thay bằng hàm rút từ một họ bất kỳ: một nhóm $r$ hàm cho một khóa, $b$ nhóm cho $b$ bảng thùng. Nguồn: ghi chú Bài 06, §4.3, Định nghĩa 06.22, Nhận xét 06.25.
- **Quyết định:** sửa (vòng 1: dòng phân dải; H9 thêm động lực "một hàm quá hẹp"). Vòng 2: H9 thành chuỗi ba bước có số. Vòng 3: H9 «hiệu» thay «cách». **note-topic-id:** `lec-06-topic-12`. **Mục tiêu:** 4.

#### `lec06-s04-06` — Thuật toán: TẠO-ỨNG-VIÊN-THEO-HỌ

- **Mạch / bước:** 4, bước 6 (mã giả).
- **Mục đích:** listing; gọi lại PHÁT-CẶP và XÁC-MINH.
- **Việc của sinh viên:** chỉ ra chỗ khác PHÂN-DẢI-VÀ-XÁC-MINH.
- **Loại NT30:** listing hai cột.
- **Nguồn:** Thuật toán 06.23; `ho_nhay_cam.py`.
- **Mặt trang:**
  - "KHÓA-HỌ ghép đồng thời $r$ hàm; hợp qua $b$ nhóm là ghép ít nhất một."
  - "**Đầu vào:** $x_1,\ldots,x_C$, $\mathcal H$, $b$, $r$, $d$, $d_1$."
  - "**Đầu ra:** $\mathcal C$, $\widehat R$."
  - listing hai cột, cột trái (10 dòng, dài nhất 34 ký tự; vòng 3: ≤ 34):

```text
TẠO-ỨNG-VIÊN-THEO-HỌ(x,𝓗,b,r,d,d₁)
1  F ← RÚT-HÀM(𝓗, b, r); 𝒞 ← ∅
2  với j = 1, …, b
3    B ← bảng băm rỗng
4    với c = 1, …, C
5      k ← KHÓA-HỌ(x[c], j, F)
6      nếu k ∉ B: B[k] ← []
7      nối c vào B[k] ▷ chèn thùng
8    PHÁT-CẶP(B, 𝒞) ▷ phát cặp
9  trả 𝒞, XÁC-MINH(𝒞, x, d, d₁)
```

  - cột phải (11 dòng, dài nhất 33 ký tự; nhãn bước của RÚT-HÀM, KHÓA-HỌ ở dòng tiêu đề thủ tục):

```text
RÚT-HÀM(𝓗, b, r)       ▷ rút hàm
1  với j = 1, …, b; i = 1, …, r
2    rút h[j][i] từ 𝓗, độc lập
3  trả F = (h[j][i])

KHÓA-HỌ(x, j, F)       ▷ lập khóa
1  z ← (h[j][1](x),…,h[j][r](x))
2  trả (j, z)

PHÁT-CẶP: như phân dải, khử lặp
XÁC-MINH: giữ cặp d ≤ d₁
```

- **Ghi chú diễn giả:** ba dòng khác phân dải là dòng 1 (*rút hàm*), dòng 5 (KHÓA-HỌ) và điều kiện của XÁC-MINH; $d_2$ chỉ dùng khi đánh giá bộ tham số. Khác phân dải ở hai chỗ: khóa tính bằng $r$ hàm của nhóm $j$ thay vì đọc $r$ hàng chữ ký, và xác minh dùng $d\le d_1$ thay vì Jaccard. PHÁT-CẶP và XÁC-MINH giữ nguyên tên và nhãn *phát cặp*, *khử lặp*, *xác minh* của mạch 2. Với $\mathcal H$ là MinHash và $r$ hàng mỗi dải, thuật toán là phân dải. Hàm Python: `tao_ung_vien_theo_ho`, `rut_ham`, `khoa_ho`. Nguồn: ghi chú Bài 06, §4.3, Thuật toán 06.23.
- **Quyết định:** sửa (vòng 1: dòng nối lý thuyết–mã; XÁC-MINH một lời gọi). Vòng 2: listing ≤ 38 ký tự mỗi dòng; PHÁT-CẶP, XÁC-MINH viết tách. Vòng 3: listing ≤ 34 ký tự. **note-topic-id:** `lec-06-topic-12`. **Mục tiêu:** 4.

#### `lec06-s04-07` — Ví dụ: bốn véc-tơ bit, hai nhóm hai tọa độ ▶

- **Mạch / bước:** 4, bước 6 (chạy tay); câu hỏi của mạch 4 (NT33); ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy TẠO-ỨNG-VIÊN-THEO-HỌ với khoảng cách Hamming.
- **Việc của sinh viên:** lập khóa từng nhóm, đếm $Q$, $K$, xác minh.
- **Loại NT30:** trạng thái cấu trúc dữ liệu, chồng lớp (H10).
- **Nguồn:** Ví dụ 06.12.
- **Mặt trang:**
  - "$d_H$, $d_1=1$, $(b,r)=(2,2)$."
  - "**Câu hỏi:** tính $Q$, $K$, $\widehat R$."
  - fragment 1: "*rút hàm*: tọa độ $\{1,3\}$, $\{2,5\}$."
  - fragment 2: "*chèn thùng*, nhóm 1: $Q=3$."
  - fragment 3: "nhóm 2: $Q=4$, $K=4$."
  - fragment 4: "*xác minh*: $d_H\le1$."
  - fragment 5: "**Lời giải:** $\widehat R=\{(1,3),(1,4)\}$."
- **Hình:** `bon-vec-to-bit-slide.svg` + `bon-vec-to-bit-run-1..4.svg` (H10), lớp $k$ hiện cùng fragment $k$; vòng 1: lớp 0 nhãn «hàm $i$: tọa độ $i$»; lớp 2 mũi tên mẫu $x_4=00101$ → khóa «$(1\mid0,1)$», dưới hai phần nhãn «nhóm», «bit»; lớp 2 và lớp 3 nhãn «phát cặp» trên mũi tên từ thùng vào $\mathcal C$ (vòng 3: mỗi lượt bấm một nhóm dòng của listing); lớp 3 nhãn «không cặp lặp»; lớp 4 tô hai cặp giả $(1,2)$, $(2,3)$, nhãn «giả», và cạnh $(2,4)$, $(3,4)$ nhãn «ngoài $\mathcal C$: 4, 2», «không sót».
- **Fragment:** năm bước; bốn bước đầu kèm một lớp hình.
- **Ghi chú diễn giả:** $x_1=10101$, $x_2=11110$, $x_3=10100$, $x_4=00101$; hàm của họ là "đọc tọa độ $i$" (họ chọn tọa độ của mạch 5). Nhóm 1 lấy tọa độ 1, 3: khóa $(1,1,1)$ cho $x_1$, $x_2$, $x_3$ và $(1,0,1)$ cho $x_4$. Nhóm 2 lấy tọa độ 2, 5: $(2,0,1)$, $(2,1,0)$, $(2,0,0)$, $(2,0,1)$, thùng $(2,0,1)$ chứa $x_1$, $x_4$. không cặp lặp nên $K=Q$; $Q=3+1=4$, $\mathcal C=\{(1,2),(1,3),(2,3),(1,4)\}$, $d_H$ lần lượt $3,1,2,1$. Hai cặp ngoài $\mathcal C$ có $d_H(x_2,x_4)=4$, $d_H(x_3,x_4)=2$, đều trên $d_1$: lần chạy này không sót; $(1,2)$, $(2,3)$ là hai ứng viên giả bị xác minh loại. Nguồn: ghi chú Bài 06, §4.3, Ví dụ 06.12.
- **Quyết định:** sửa (vòng 1: *rút hàm* nói tọa độ; lớp hình nhãn hàm, khóa mẫu, cặp giả). Vòng 2: tọa độ viết $\{1,3\}$; H10 thêm nhãn khóa, «không cặp lặp», «không sót». Vòng 3: fragment theo nhóm dòng của listing; *xác minh* thành lượt bấm riêng. **note-topic-id:** `lec-06-topic-12`. **Mục tiêu:** 4.

#### `lec06-s04-08` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** 4, bước 7 (cài đặt).
- **Mục đích:** ba điểm giữ cho xác suất đúng định nghĩa; không mã.
- **Việc của sinh viên:** giải thích hậu quả khi bỏ mỗi điểm.
- **Loại NT30:** chữ (danh sách).
- **Nguồn:** §4.3, đoạn sau bảng chi phí; Nhận xét 06.26.
- **Mặt trang:**
  - "Rút $F$ một lần: rút lại sai xác suất."
  - "Nhóm chung bảng: khóa chứa $j$."
  - "Không lấy “trùng một trong các hàm” làm khóa: $x$, $z$ chung thùng qua $y$."
- **Ghi chú diễn giả:** hai điểm băm bằng hai hàm khác nhau thì xác suất trùng không còn theo Định nghĩa 06.20. Spark dùng $r=1$, `numHashTables` là $b$, chỉ có ghép ít nhất một; muốn ghép đồng thời phải tự ghép khóa (Nhận xét 06.26). "Trùng ít nhất một hàm" không bắc cầu: $x$, $y$ trùng $h_1$, $y$, $z$ trùng $h_2$ thì một bảng thùng theo khóa đó kéo $x$, $z$ vào chung thùng dù hai điểm không trùng hàm nào; vì vậy thuật toán ghép đồng thời trong khóa và ít nhất một giữa các bảng, còn thứ tự ít nhất một trước phải giao các tập ứng viên (câu hỏi tự kiểm tra 1 của ghi chú §4.4). Mã gói đếm từ 0 như mạch 2. Nguồn: ghi chú Bài 06, §4.3, Nhận xét 06.26.
- **Quyết định:** sửa (vòng 1: mỗi điểm kèm hậu quả; điểm Spark xuống ghi chú). Vòng 2: điểm 3 tự đứng được, không nhắc thứ tự chưa học. **note-topic-id:** `lec-06-topic-12`. **Mục tiêu:** 4.

#### `lec06-s04-09` — Tính đúng: TẠO-ỨNG-VIÊN-THEO-HỌ

- **Mạch / bước:** 4, bước 8 (bất biến).
- **Mục đích:** cùng bất biến như mạch 2, với khóa họ.
- **Việc của sinh viên:** kiểm bất biến sau nhóm 1 của bốn véc-tơ bit.
- **Loại NT30:** chữ (chứng minh ba bước), không hình.
- **Nguồn:** chứng minh sau Ví dụ 06.12.
- **Mặt trang:**
  - "**Bất biến:** sau lượt $j$, $\mathcal C$ đúng bằng tập cặp trùng cả một nhóm $j'\le j$."
  - danh sách đánh số:
    1. "*Khởi tạo.* $\mathcal C=\varnothing$."
    2. "*Duy trì.* Cùng khóa đúng khi trùng cả $r$ hàm nhóm $j$."
    3. "*Kết thúc.* Sau nhóm $b$, *xác minh* giữ cặp $d\le d_1$."
  - "**Kết luận:** sai sót chỉ từ cặp gần ngoài $\mathcal C$."
- **Ghi chú diễn giả:** chứng minh lặp lại Mệnh đề 06.7 với khóa họ: bảng so khóa đầy đủ, $F$ cố định trong lần chạy, mỗi điểm một khóa; *chèn thùng* gom điểm cùng khóa nhóm $j$, *phát cặp* thêm cặp trùng cả nhóm $j$ và khử lặp. Tính đúng nói về tập $\mathcal C$; xác suất để cặp gần vào $\mathcal C$ là bộ tham số sau ghép. Đầu ra $\widehat R=\{(c,c')\in\mathcal C:d(x_c,x_{c'})\le d_1\}$; cặp gần bị sót chỉ khi không trùng cả nhóm nào. Sau nhóm 1 của bốn véc-tơ bit: $\mathcal C=\{(1,2),(1,3),(2,3)\}$. Nguồn: ghi chú Bài 06, §4.3, chứng minh tính đúng của Thuật toán 06.23.
- **Quyết định:** sửa (vòng 1: "đúng bằng"; dòng kiểm sau nhóm 1). Vòng 2: thêm dòng **Kết luận:**; bỏ dòng sau nhóm 1 (đã có ở H10). **note-topic-id:** `lec-06-topic-12`. **Mục tiêu:** 4.

#### `lec06-s04-10` — Bộ tham số sau phép ghép

- **Mạch / bước:** 4, bước 8 (đánh giá: xác suất).
- **Mục đích:** công thức trung tâm của mạch, nhãn thành phần, thay số, trực quan.
- **Việc của sinh viên:** tính xác suất của hai cặp bit sau ghép đồng thời 2 rồi ít nhất một 2.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Mệnh đề 06.24 và chứng minh.
- **Mặt trang:**
  - "**Mệnh đề.** Hàm độc lập:"
  - công thức hiển thị: $(d_1,d_2,p_1,p_2)\ \mapsto\ \bigl(d_1,d_2,\underbrace{p_1^{\tA r}}_{(1)},p_2^{\tA r}\bigr),\qquad p\ \mapsto\ \underbrace{1-(1-p)^{\tB b}}_{(2)}$
  - `.formula-legend`: "(1) cả $r$ hàm trùng · (2) một trong $b$ trùng"
  - "$(\tB b,\tA r)=(2,2)$, cặp $(1,3)$, $d_H=1$: $\tfrac45\to(\tfrac45)^{\tA2}\to0{,}8704$."
  - "$(1,2)$, $d_H=3$: $\tfrac25\to(\tfrac25)^{\tA2}\to0{,}2944$."
  - "**Chứng minh.** Nhân $r$ xác suất; bù $b$ lần trượt."
  - "**Trực quan.** Hiệu $0{,}4$ nở thành $0{,}58$."
- **Ghi chú diễn giả:** *Ghép đồng thời.* Cặp $d\le d_1$ trùng mỗi hàm với xác suất ít nhất $p_1$, độc lập, nên trùng cả $r$ hàm với xác suất ít nhất $p_1^r$; tương tự cận trên $p_2^r$. *Ghép ít nhất một.* Xác suất khác mọi hàm nhiều nhất $(1-p_1)^b$, nên trùng ít nhất một ít nhất $1-(1-p_1)^b$. Cặp $(1,3)$: $0{,}8^2=0{,}64$, $1-0{,}36^2=0{,}8704$; cặp $(1,2)$: $0{,}4^2=0{,}16$, $1-0{,}84^2=0{,}2944$. Chứng minh: các hàm độc lập nên đồng thời nhân $r$ xác suất; ít nhất một là biến cố bù của việc trượt cả $b$ nhóm. Hai ánh xạ áp cho cả $p_1$ và $p_2$, đều tăng trên $[0,1]$ nên cận đi đúng chiều. Cặp $(x_1,x_3)$ có $d_H=1$ trùng một hàm tọa độ với xác suất $0{,}8$, cặp $(x_1,x_2)$ có $d_H=3$ với $0{,}4$; nên việc $(1,2)$ vào $\mathcal C$ ở trang chạy tay là biến cố có xác suất $0{,}2944$. Ghép theo thuật toán cho $1-(1-p^r)^b$, chính là $P_{b,r}(s)$ khi $p=s$. Với $(4,4)$: $0{,}8\to0{,}8785$, $0{,}4\to0{,}0985$ (trang hai thứ tự ghép). Nguồn: ghi chú Bài 06, §4.4, Mệnh đề 06.24.
- **Quyết định:** sửa (vòng 1: thay số trên hai cặp bit với $(2,2)$; dòng "Trực quan." nói rõ). Vòng 2: thay số có $d_H$; dòng trực quan nói khoảng cách nở ra. Vòng 3: thay số bằng $4/5$, $2/5$; "Hiệu". **note-topic-id:** `lec-06-topic-13`. **Mục tiêu:** 4.

#### `lec06-s04-11` — Chi phí: TẠO-ỨNG-VIÊN-THEO-HỌ

- **Mạch / bước:** 4, bước 8 (độ phức tạp).
- **Mục đích:** bảng đếm, kỳ vọng và xấu nhất.
- **Việc của sinh viên:** đếm số lần tính hàm trên bốn véc-tơ bit.
- **Loại NT30:** bảng đếm.
- **Nguồn:** bảng chi phí của Thuật toán 06.23.
- **Mặt trang:**
  - "**Mô hình:** hàm $T_h$, khoảng cách $T_d$."
  - bảng `Bước | Số lần | Bốn véc-tơ | Đóng góp`: *rút hàm* | $br$ | $4$ | $O(br)$; *lập khóa*, *chèn thùng* | $bC$ | $8$ khóa, $16$ hàm | $brC\,T_h$; duyệt danh sách | $b$ | $2$ | $O(bC)$; *phát cặp* | $Q$ | $4$ | $O(Q)$; *xác minh* | $K$ | $4$ thay $6$ | $KT_d$
  - "**Bộ nhớ:** $O(br+rC+K)$."
  - "Tốt nhất $Q=0$; xấu nhất $Q=b\binom C2$."
- **Ghi chú diễn giả:** mỗi lượt *lập khóa* tốn $rT_h$. Bốn véc-tơ bit: $br=4$ hàm, $bC=8$ khóa, mỗi khóa $r=2$ lần đọc tọa độ, tức 16 lần tính hàm; $Q=K=4$, bốn lần tính $d_H$ thay vì sáu. Tốt nhất khi mọi thùng một điểm; xấu nhất $K=\binom C2$. Hàm có $D$ tham số (siêu phẳng, chiếu) tốn $O(brD)$ để rút. $Q$ và $K$ phụ thuộc dữ liệu như ở mạch 2. Nguồn: ghi chú Bài 06, §4.3, bảng chi phí Thuật toán 06.23.
- **Quyết định:** sửa (vòng 1: cột "Bốn véc-tơ"; tốt nhất). Vòng 2: thêm dòng bộ nhớ. Vòng 3: bộ nhớ $O(br+rC+K)$. **note-topic-id:** `lec-06-topic-12`. **Mục tiêu:** 4.

#### `lec06-s04-12` — Hai thứ tự ghép trên mười sáu hàm

- **Mạch / bước:** 4, bước 9 (so sánh hai cách ghép).
- **Mục đích:** thứ tự ghép quyết định cận nào được cải thiện.
- **Việc của sinh viên:** đọc bốn chấm trên hình.
- **Loại NT30:** so sánh (H11).
- **Nguồn:** Ví dụ 06.13.
- **Mặt trang:**
  - "Hai mức $0{,}8$, $0{,}4$ như hai cặp bit, $4\times4$ hàm:"
  - "Thứ tự 1, đồng thời trước: $(0{,}8785;0{,}0985)$, $p_1-p_2=0{,}78$."
  - "Thứ tự 2, ít nhất một trước: $(0{,}9936;0{,}5740)$, $p_1-p_2=0{,}42$."
- **Hình:** `hai-thu-tu-ghep-slide.svg` (H11; vòng 1 ghi công thức trên hai đường «$1-(1-p^4)^4$», «$(1-(1-p)^4)^4$» và hai chấm $0{,}8$, $0{,}4$ trên đường chéo; vòng 2 nhãn «thứ tự thuật toán» trên đường thứ tự 1, dọc đường của cặp xa giá trị trung gian «0,4 → 0,026 → 0,10» và «0,4 → 0,87 → 0,57», nhãn «xa đã lên 0,87» viền đậm, «giao tập ứng viên» (vòng 3 thay «cài bằng giao»)).
- **Ghi chú diễn giả:** "hiệu" là $p_1-p_2$: một hàm cho $0{,}4$; thứ tự 1 nới ra $0{,}78$, thứ tự 2 chỉ còn $0{,}42$. Thứ tự 1: $0{,}8^4=0{,}4096$, $1-0{,}5904^4\approx0{,}8785$; $0{,}4^4=0{,}0256$, $1-0{,}9744^4\approx0{,}0985$. Thứ tự 2: $1-0{,}2^4=0{,}9984$, $0{,}9984^4\approx0{,}9936$; $1-0{,}6^4=0{,}8704$, $0{,}8704^4\approx0{,}5740$. Thứ tự 2 không lập được bằng một bảng thùng, vì "trùng ít nhất một hàm" không bắc cầu; phải giao các tập ứng viên. Ví dụ hai cặp A, B của ghi chú cho thấy hai thứ tự quyết định ngược nhau. Nguồn: ghi chú Bài 06, §4.4, Ví dụ 06.13.
- **Quyết định:** sửa (vòng 1: khoảng cách $p_1-p_2$ của hai thứ tự; H11 ghi công thức). Vòng 2: hai mức gọi theo cặp bit; $p_1-p_2$; H11 thêm giá trị trung gian. Vòng 3: H11 «giao tập ứng viên». **note-topic-id:** `lec-06-topic-13`. **Mục tiêu:** 4.

#### `lec06-s04-13` — Bài tập: họ MinHash $(0{,}3;0{,}6;0{,}7;0{,}4)$

- **Mạch / bước:** 4, bước 10 (bài tập).
- **Mục đích:** đọc cận đúng chiều; tính bộ tham số sau ghép.
- **Việc của sinh viên:** ba cận, rồi hai phép ghép.
- **Loại NT30:** bảng.
- **Nguồn:** Bài tập 06.6 (ghi chú §4.4).
- **Mặt trang:**
  - "**Câu hỏi:** (a) cận của xác suất trùng khi $d_J=0{,}2$, $0{,}5$, $0{,}8$; (b) bộ tham số khi $(b,r)=(2,2)$."
  - bảng `$d_J$ | Cận`: $0{,}2$ | $\ge0{,}7$; $0{,}5$ | không có; $0{,}8$ | $\le0{,}4$
  - "**Lời giải:** (b) $1-(1-0{,}7^2)^2=0{,}7399$, $1-(1-0{,}4^2)^2=0{,}2944$: họ $(0{,}3;0{,}6;0{,}7399;0{,}2944)$."
  - "Kiểm: $d_J=0{,}2$: $0{,}8704\ge0{,}7399$, như cặp bit $(1,3)$; hiệu $0{,}45$ thay $0{,}3$."
- **Ghi chú diễn giả:** $0{,}5$ nằm giữa hai ngưỡng nên định nghĩa không cho cận. Kiểm: cặp $d_J=0{,}2$ trùng một hàm với xác suất đúng $0{,}8$, sau ghép $1-(1-0{,}64)^2=0{,}8704\ge0{,}7399$. Bài tập 06.5 (về nhà) tính Hamming và góc của ba véc-tơ bit. Nguồn: ghi chú Bài 06, §4.4, Bài tập 06.6.
- **Quyết định:** sửa (vòng 1: dòng kiểm). Vòng 2: dòng kiểm nối với cặp bit $(1,3)$ và khoảng cách $0{,}45$. Vòng 3: "hiệu" thay "cách". **note-topic-id:** `lec-06-topic-13`. **Mục tiêu:** 4.

### Mạch 5 — Họ hàm băm cho khoảng cách Hamming, góc và Euclid

#### `lec06-s05-00` — Họ hàm băm cho khoảng cách Hamming, góc và Euclid

- **Vị trí:** điểm vào mạch 5; `section.strand-title`, `id="mach-5"`.
- **Mặt trang:** số "5."; tên "Họ hàm băm cho khoảng cách Hamming, góc và Euclid"; lead (24 âm tiết) "TẠO-ỨNG-VIÊN-THEO-HỌ cần một họ cho mỗi độ đo: đọc một vị trí, lấy dấu, hay chiếu có dịch."; khóa "chọn tọa độ · hàm dấu · chiếu có dịch".
- **Ghi chú diễn giả:** TẠO-ỨNG-VIÊN-THEO-HỌ nhận một họ nhạy cảm bất kỳ, nhưng đến đây mới có họ cho Jaccard. Hai véc-tơ bốn chiều có góc $38{,}05^\circ$ và Euclid 6 mà MinHash không thấy. Mạch này cho ba họ: chọn tọa độ cho Hamming, siêu phẳng ngẫu nhiên cho góc, chiếu có dịch cho Euclid; mỗi họ một xác suất trùng có chứng minh và một chi phí. Nguồn: ghi chú Bài 06, cuối §4, §5.
- **Quyết định:** sửa (vòng 1: lead nối với thuật toán của mạch 4). **Mục tiêu:** 5, 6.

#### `lec06-s05-01` — Ví dụ: đọc một tọa độ ngẫu nhiên của hai chuỗi bit

- **Mạch / bước:** 5, bước 1–2 của họ thứ nhất (ví dụ dẫn).
- **Mục đích:** xác suất trùng của một tọa độ ngẫu nhiên đếm từ số vị trí khác.
- **Việc của sinh viên:** đếm vị trí trùng.
- **Loại NT30:** so sánh (H12).
- **Nguồn:** Ví dụ 06.14.
- **Mặt trang:**
  - "TẠO-ỨNG-VIÊN-THEO-HỌ cần một họ; MinHash chỉ cho tập."
  - "$x=10101$, $y=11110$ ($x_1$, $x_2$ của bốn véc-tơ bit): $d_H=3$, $D=5$."
  - "Chọn $i$ đều trong 5 vị trí: $x_i=y_i$ với xác suất $2/5=1-3/5$."
- **Hình:** `chon-toa-do-slide.svg` (H12).
- **Ghi chú diễn giả:** $x$, $y$ là $x_1$, $x_2$ của bốn véc-tơ bit ($d_H=3$ trên trang chạy tay). Hai vị trí trùng là 1 và 3. Xác suất trùng giảm tuyến tính theo $d_H$, đúng dạng của Định nghĩa 06.20. Bốn véc-tơ bit của mạch 4 đã dùng đúng loại hàm này. Nguồn: ghi chú Bài 06, §5.1, Ví dụ 06.14.
- **Quyết định:** sửa (vòng 1: dòng đầu nêu vấn đề). Vòng 3: nêu $x_1$, $x_2$ của bốn véc-tơ bit. **note-topic-id:** `lec-06-topic-14`. **Mục tiêu:** 6.

#### `lec06-s05-02` — Họ chọn tọa độ (bit-sampling) cho khoảng cách Hamming

- **Mạch / bước:** 5, bước 4 (tính chất, kết quả).
- **Mục đích:** họ thứ nhất và bộ tham số của nó.
- **Việc của sinh viên:** viết bộ tham số khi $D=5$, $d_1=1$, $d_2=3$.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Định nghĩa 06.27; Mệnh đề 06.28 và đoạn sau.
- **Mặt trang:**
  - "**Mệnh đề.** $f_i(x)=x_i$, $i$ đều trên $\{1,\ldots,D\}$:"
  - công thức hiển thị: $\Pr_i\bigl[f_i(x)=f_i(y)\bigr]=1-\frac{\overbrace{d_H(x,y)}^{(1)}}{D}$; họ $\bigl(d_1,d_2,1-\frac{d_1}{D},1-\frac{d_2}{D}\bigr)$-nhạy cảm
  - `.formula-legend`: "(1): số vị trí khác."
  - "$D=5$, $d_1=1$, $d_2=3$: $(1;\,3;\,0{,}8;\,0{,}4)$, như bốn véc-tơ bit."
  - "**Trực quan.** Mỗi vị trí khác: thêm $1/D$."
  - "RÚT-HÀM: $i$ đều, có hoàn lại; chỉ cho véc-tơ bit."
- **Ghi chú diễn giả:** RÚT-HÀM của TẠO-ỨNG-VIÊN-THEO-HỌ rút $i$ đều. Bộ $(1;3;0{,}8;0{,}4)$ là bộ mà ghép $(4,4)$ đưa thành $(0{,}8785;0{,}0985)$ ở trang hai thứ tự ghép. Họ chỉ có $D$ hàm, nên $m=br$ hàm rút có hoàn lại, và với $m>D$ hai hàm có thể trùng nhau. Họ chỉ dùng cho véc-tơ bit: với véc-tơ số, giá trị $3$ và $4$ khác nhau như $3$ và $300$. Bộ $(1,3,0{,}8;0{,}4)$ khớp hai số $0{,}8$, $0{,}4$ ở đầu Mục 4 của ghi chú. Nguồn: ghi chú Bài 06, §5.1, Mệnh đề 06.28.
- **Quyết định:** sửa (vòng 1: dòng thay số nối với bốn véc-tơ bit). Vòng 2: dòng RÚT-HÀM và giới hạn véc-tơ bit. Vòng 3: dòng trực quan "thêm $1/D$". **note-topic-id:** `lec-06-topic-14`. **Mục tiêu:** 6.

#### `lec06-s05-03` — Hàm dấu theo một siêu phẳng ngẫu nhiên

- **Mạch / bước:** 5, bước 5 (ý tưởng và định nghĩa họ thứ hai).
- **Mục đích:** băm véc-tơ theo phía của nó đối với một siêu phẳng qua gốc.
- **Việc của sinh viên:** xác định dấu của hai điểm trên hình.
- **Loại NT30:** cấu trúc (H13).
- **Nguồn:** Định nghĩa 06.29.
- **Mặt trang:**
  - "**Định nghĩa.** Hàm dấu (sign function) theo pháp tuyến (normal vector) $v$:"
  - công thức hiển thị: $h_v(x)=\operatorname{sign}(v\cdot x),\qquad\operatorname{sign}(0)=+1$
  - "Họ siêu phẳng ngẫu nhiên (random hyperplane): $v$ đẳng hướng (isotropic), mọi hướng như nhau."
- **Hình:** `phap-tuyen-dau-slide.svg` (H13; vòng 1 thêm một cặp góc nhỏ cùng phía, nhãn «cùng dấu», và một cặp góc tù, nhãn «bị tách»; vòng 2 thêm quạt 12 đường mảnh qua gốc cách đều $15^\circ$: cặp góc $30^\circ$ có 2 đường chen giữa, nhãn «2/12 tách», cặp góc $135^\circ$ có 9 đường, nhãn «9/12 tách»; vòng 3: số đo «$30^\circ$», «$135^\circ$» trên hai cặp; các tia lệch $7{,}5^\circ$ so với đường quạt để không đường nào trùng một tia; một đường quạt tô đậm làm đường «$v\cdot x=0$»).
- **Ghi chú diễn giả:** đẳng hướng nghĩa là hướng $v/\lVert v\rVert$ đều trên mặt cầu đơn vị; véc-tơ chuẩn tắc nhiều chiều là một cách sinh (Blum, Hopcroft, Kannan, §2.5). Dấu chỉ phụ thuộc hướng của $x$: $x$ và $2x$ luôn cùng dấu; chỉ hướng của $v$ có vai trò, nên siêu phẳng đi qua gốc. Cặp góc nhỏ ít bị tách hơn cặp góc tù. Nguồn: ghi chú Bài 06, §5.2, Định nghĩa 06.29.
- **Quyết định:** sửa (vòng 1: nghĩa của "đẳng hướng"; H13 thêm hai cặp). Vòng 2: H13 thêm quạt 12 đường. Vòng 3: H13 thêm số đo, tia lệch đường quạt. **note-topic-id:** `lec-06-topic-15`. **Mục tiêu:** 5.

#### `lec06-s05-04` — Xác suất cùng dấu theo góc

- **Mạch / bước:** 5, bước 8 (đánh giá: xác suất), kết quả chính của mạch.
- **Mục đích:** công thức trung tâm của mạch, nhãn, thay số, trực quan.
- **Việc của sinh viên:** thay $\theta$ của hai véc-tơ bốn chiều; đọc bộ tham số với $(\pi/6,\pi/2)$.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Định lý 06.30.
- **Mặt trang:**
  - "**Định lý.** $v$ đẳng hướng; $x$, $y$ khác 0, góc $\theta$:"
  - công thức hiển thị: $\Pr_v\bigl[h_v(x)=h_v(y)\bigr]=1-\underbrace{\tD\theta/\pi}_{(1)}$
  - `.formula-legend`: "(1): xác suất tách."
  - "Hai véc-tơ bốn chiều, $\tD\theta\approx0{,}664$ ($38{,}05^\circ$): $1-0{,}211=0{,}789$."
  - "Họ $(d_1,d_2,1-d_1/\pi,1-d_2/\pi)$; $(\pi/6,\pi/2)$ cho $(5/6,1/2)$."
  - "**Trực quan.** Quạt 12 đường: $30^\circ$ bị 2 tách, $135^\circ$ bị 9."
- **Ghi chú diễn giả:** số hạng (1) là xác suất siêu phẳng tách $x$ và $y$. Dòng thay số dùng hai véc-tơ bốn chiều của mạch: $\theta\approx0{,}664$ rad ($38{,}05^\circ$), $\theta/\pi\approx0{,}211$. Với $\theta=\pi/3$: $1-1/3=2/3$. Hệ quả: với khoảng cách góc, họ siêu phẳng ngẫu nhiên là $(\theta_1,\theta_2,1-\theta_1/\pi,1-\theta_2/\pi)$-nhạy cảm. Hai véc-tơ cùng phương: $\theta=0$ hay $\pi$, xác suất $1$ hay $0$ (trường hợp biên của ghi chú). Nguồn: ghi chú Bài 06, §5.2, Định lý 06.30.
- **Quyết định:** sửa (vòng 1: bộ tham số của họ). Vòng 2: ký hiệu $d_1$, $d_2$ như `s04-03`; góc ghi cả độ. Vòng 3: dòng trực quan đọc quạt 12 đường. **note-topic-id:** `lec-06-topic-15`. **Mục tiêu:** 5.

#### `lec06-s05-05` — Ý tưởng chứng minh: xác suất cùng dấu

- **Mạch / bước:** 5, bước 8 (chứng minh).
- **Mục đích:** ba bước của chứng minh, cùng tên với ghi chú.
- **Việc của sinh viên:** chỉ hai cung khác dấu trên hình; giải thích vì sao mỗi cung dài đúng $\theta$.
- **Loại NT30:** cấu trúc (H14).
- **Nguồn:** chứng minh Định lý 06.30.
- **Mặt trang:**
  - danh sách đánh số:
    1. "*Chiếu về mặt phẳng* $(x,y)$."
    2. "*Hướng đều* trên đường tròn."
    3. "*Đếm góc*: hai cung $\theta$."
  - "**Câu hỏi:** vì sao mỗi cung dài $\theta$?"
  - "**Lời giải:** $\perp x$, $\perp y$ lệch nhau $\theta$."
- **Hình:** `goc-tach-slide.svg` (H14; vòng 1 thêm hai đường nét đứt vuông góc với $x$ và với $y$, nhãn «$\perp x$», «$\perp y$», cung nhỏ «$\theta$» giữa hai đường, cạnh góc $\theta$ giữa $x$, $y$; vòng 2 thêm một pháp tuyến mẫu $v$ trong một cung tô, nhãn «$v\cdot x>0$», «$v\cdot y<0$», và nhãn «dấu đổi» trên hai đường $\perp x$, $\perp y$; vòng 3 hai nhãn này thành «$v\cdot x$ đổi dấu», «$v\cdot y$ đổi dấu»).
- **Ghi chú diễn giả:** $v=v_\Pi+v_\perp$; vì $x,y\in\Pi$, $v\cdot x=v_\Pi\cdot x$: phần của $v$ vuông góc với mặt phẳng không đổi hai tích. Đường vuông góc với $x$ và đường vuông góc với $y$ là $x$, $y$ quay $90^\circ$, nên lệch nhau đúng $\theta$; vì vậy mỗi cung khác dấu dài $\theta$, và cả vòng dài $2\pi$. Đẳng hướng cho hướng $v_\Pi$ đều trên đường tròn của $\Pi$. Siêu phẳng tách $x$, $y$ đúng khi đường thẳng $v_\Pi^\perp$ đi giữa hai véc-tơ, tức $v_\Pi$ rơi vào một trong hai cung đối nhau dài $\theta$: xác suất $2\theta/(2\pi)=\theta/\pi$. Bài tập 06.8 kiểm lại bằng cách tích phân theo góc cực. Nguồn: ghi chú Bài 06, §5.2, chứng minh Định lý 06.30.
- **Quyết định:** sửa (vòng 1: câu hỏi đổi thành vì sao mỗi cung dài $\theta$, lời giải đọc được trên H14). Vòng 2: H14 thêm pháp tuyến mẫu. Vòng 3: H14 nhãn «$v\cdot x$ đổi dấu», «$v\cdot y$ đổi dấu». **note-topic-id:** `lec-06-topic-15`. **Mục tiêu:** 5.

#### `lec06-s05-06` — Thuật toán: CHỮ-KÝ-DẤU và ƯỚC-LƯỢNG-GÓC

- **Mạch / bước:** 5, bước 6 (mã giả).
- **Mục đích:** listing; chữ ký dấu ước lượng góc.
- **Việc của sinh viên:** chỉ ra tham số dùng chung cho mọi điểm.
- **Loại NT30:** listing một cột.
- **Nguồn:** Thuật toán 06.31; `ba_ho.py`.
- **Mặt trang:**
  - "**Đầu vào:** $x$; pháp tuyến chung $v_1,\ldots,v_m$."
  - "**Đầu ra:** $\sigma(x)$; $\widehat\theta=\pi\kappa/m$."
  - "Một vị trí khác dấu có xác suất $\theta/\pi$: $\mathbb E[\widehat\theta]=\theta$."
  - "Làm họ: RÚT-HÀM rút $v$; KHÓA-HỌ ghép $r$ dấu."
  - listing:

```text
CHỮ-KÝ-DẤU(x, v₁, …, v_m)
1  với i = 1, …, m
2      p ← vᵢ · x           ▷ tích vô hướng
3      σᵢ ← +1 nếu p ≥ 0, khác −1 ▷ lấy dấu
4  trả σ = (σ₁, …, σ_m)

ƯỚC-LƯỢNG-GÓC(σ(x), σ(y))
1  κ ← số i có σᵢ(x) ≠ σᵢ(y) ▷ đếm vị trí khác
2  trả θ̂ = πκ / m
```

- **Ghi chú diễn giả:** mỗi vị trí khác dấu là một phép thử Bernoulli với xác suất $\theta/\pi$, nên $\mathbb E[\kappa]=m\theta/\pi$ và $\mathbb E[\widehat\theta]=\theta$. Tỉ lệ hàng trùng của chữ ký MinHash ước lượng Jaccard; ở đây $\pi$ nhân tỉ lệ vị trí khác dấu ước lượng góc. Chi phí $O(mD)$ mỗi điểm, như nhau ở mọi trường hợp. Quy ước $\operatorname{sign}(0)=+1$ ở dòng *lấy dấu*. Chữ ký dấu dùng làm $m=br$ hàm của TẠO-ỨNG-VIÊN-THEO-HỌ. Hàm Python: `chu_ky_dau`, `uoc_luong_goc`. Nguồn: ghi chú Bài 06, §5.2, Thuật toán 06.31.
- **Quyết định:** sửa (vòng 1: nối với TẠO-ỨNG-VIÊN-THEO-HỌ và $\mathbb E[\widehat\theta]=\theta$). Vòng 2: lý do $\mathbb E[\widehat\theta]=\theta$; dòng làm họ. Vòng 3: nhãn bước *đếm vị trí khác* trong listing. **note-topic-id:** `lec-06-topic-15`. **Mục tiêu:** 5.

#### `lec06-s05-07` — Ví dụ: chữ ký dấu của hai véc-tơ bốn chiều ▶

- **Mạch / bước:** 5, bước 6 (chạy tay); câu hỏi của mạch 5 (NT33); ví dụ tính tay của mạch (NT23).
- **Mục đích:** chạy hai thủ tục với ba pháp tuyến; thấy $m=3$ cho ước lượng thô.
- **Việc của sinh viên:** tính sáu tích vô hướng, đếm vị trí khác.
- **Loại NT30:** bảng vết (hàng hiện dần).
- **Nguồn:** Ví dụ 06.15.
- **Mặt trang:**
  - công thức hiển thị: $x=(3,4,5,6),\qquad y=(4,3,2,1)$
  - "**Câu hỏi:** so $\widehat\theta$ với $38{,}05^\circ$."
  - bảng `Pháp tuyến | $v\cdot x$ | $v\cdot y$ | khác`: $v_1=(1,-1,1,1)$ | $10\ (+)$ | $4\ (+)$ | không; $v_2=(-1,1,-1,1)$ | $2\ (+)$ | $-2\ (-)$ | có; $v_3=(1,1,-1,-1)$ | $-4\ (-)$ | $4\ (+)$ | có
  - "*đếm vị trí khác*: $\sigma(x)=(+,+,-)$, $\sigma(y)=(+,-,+)$, $\kappa=2$."
  - "**Lời giải:** ba dấu cho bước $60^\circ$; $\kappa=2$ nên $\widehat\theta=120^\circ$."
- **Fragment:** ba hàng bảng (mỗi hàng *tích vô hướng*, *lấy dấu*), rồi dòng *đếm vị trí khác*, rồi "Lời giải:".
- **Ghi chú diễn giả:** chữ ký $\sigma(x)=(+,+,-)$, $\sigma(y)=(+,-,+)$. Với $m=3$, $\widehat\theta$ chỉ nhận $0$, $60^\circ$, $120^\circ$, $180^\circ$: ước lượng nhảy theo bậc $180^\circ/m$. Ba pháp tuyến $\pm1$ này chỉ để tính tay; chúng cố định, không đẳng hướng, nên kỳ vọng $\mathbb E[\widehat\theta]=\theta$ của trang thuật toán không áp cho chúng; Tình huống 06.3 dùng 16 pháp tuyến $\pm1$ và được $45^\circ$. Với $2x$: chữ ký trùng $\sigma(x)$, $\widehat\theta=0$, dù Euclid $\sqrt{86}\approx9{,}27$. Nguồn: ghi chú Bài 06, §5.2, Ví dụ 06.15, Tình huống 06.3.
- **Quyết định:** sửa (vòng 1: cột dấu; hai dãy dấu trên mặt trang). Vòng 2: lời giải không còn "kỳ vọng đúng góc". Vòng 3: lời giải nói vì sao $120^\circ$. **note-topic-id:** `lec-06-topic-15`. **Mục tiêu:** 5.

#### `lec06-s05-08` — Euclid: biên cố định tách cặp gần

- **Mạch / bước:** 5, bước 1–2 của họ thứ ba (giới hạn, ví dụ dẫn).
- **Mục đích:** hàm dấu không thấy độ dài; chiếu và chia đoạn cố định thì sai với cặp gần.
- **Việc của sinh viên:** tính thùng của hai điểm $(\pm0{,}25,0)$ với biên cố định.
- **Loại NT30:** so sánh (H15).
- **Nguồn:** đầu §5.3; Ví dụ 06.16.
- **Mặt trang:**
  - "$x=(3,4,5,6)$, $2x$: cùng chữ ký dấu, cách $9{,}27$."
  - "Chiếu lên $u$, mỗi đoạn $a$ một thùng."
  - "Biên cố định tại 0, $a=1$: $(\pm0{,}25,0)$, cách $0{,}5$, khác thùng khi $u_1\ne0$."
- **Hình:** `bien-co-dinh-slide.svg` (H15, vẽ lại ở vòng 1). Trục chiếu, các biên cách 1, biên tại 0 tô đậm nhãn «biên cố định»; hai hình chiếu $-0{,}25$, $0{,}25$ hai bên biên, nhãn «cặp gần», «tách khi $u_1\ne0$» (vòng 3 sửa nhãn «luôn tách»: với $u=(0,\pm1)$ hai điểm chiếu về 0, chung thùng); vòng 2 dưới hai hình chiếu nhãn «$\pm0{,}25u_1$»; vòng 3 góc phải một hình nhỏ: hai điểm trên mặt phẳng, một hướng $u$ xiên, hai mũi tên chiếu xuống trục, nhãn «chiếu lên $u$».
- **Ghi chú diễn giả:** hai điểm $(\pm0{,}25,0)$ cách $0{,}5=a/2$, là cặp gần theo bộ tham số $(a/2,2a,1/2,1/3)$. Với mọi hướng $u$ có $u_1\ne0$, hai hình chiếu $\pm0{,}25u_1$ nằm hai phía biên $0$; không có gì ngẫu nhiên, nên xác suất chung thùng là $0$, dưới cận $1/2$. Dịch biên một lượng ngẫu nhiên sửa điều này. Ví dụ ba điểm $w_1$, $w_2$, $w_3$ của ghi chú (Ví dụ 06.16) dùng cặp cách $\sqrt2>a/2$, không phải cặp gần; đề xuất sửa ghi chú ở mục 13. Nguồn: ghi chú Bài 06, §5.3, đoạn sau Định lý 06.34.
- **Quyết định:** sửa (vòng 1: ví dụ sai số liệu thay bằng cặp $(\pm0{,}25,0)$ của ghi chú; H15 vẽ lại). Vòng 2: hai dòng gọn, "với mọi hướng"; H15 thêm nhãn. Vòng 3: sửa "với mọi hướng" thành "khi $u_1\ne0$"; dòng ý tưởng chiếu; H15 sửa nhãn. **note-topic-id:** `lec-06-topic-16`. **Mục tiêu:** 6.

#### `lec06-s05-09` — Họ chiếu có dịch (random projection with shift)

- **Mạch / bước:** 5, bước 5 (định nghĩa họ thứ ba) và bổ đề một hướng.
- **Mục đích:** định nghĩa họ, vai từng thành phần, thay số trên cặp $(\pm0{,}25,0)$.
- **Việc của sinh viên:** tính thùng của cặp với hai giá trị $\delta$.
- **Loại NT30:** cấu trúc (H16).
- **Nguồn:** Định nghĩa 06.32; Bổ đề 06.33.
- **Mặt trang:**
  - "**Định nghĩa.** $u$ đơn vị đẳng hướng; độ dài thùng $a$; $\delta$ đều trên $[0,a)$:"
  - công thức hiển thị: $h_{u,\delta}(x)=\Bigl\lfloor\frac{\underbrace{u\cdot x}_{(1)}+\underbrace{\delta}_{(2)}}{a}\Bigr\rfloor$
  - `.formula-legend`: "(1) hình chiếu · (2) dời biên"
  - "Cặp $(\pm0{,}25,0)$, $u=(1,0)$, $a=1$: $\delta=0{,}5$ chung thùng, $\delta=0{,}1$ tách."
- **Hình:** `chia-khoang-dich-slide.svg` (H16; vòng 1 thêm ngoặc trên đoạn $\ell$ nhãn «$\ell/a$: tách» và một biên ở hai vị trí dịch, một trong đoạn, một ngoài đoạn; vòng 2 hai vị trí đó nhãn «$\delta=0{,}1$», «$\delta=0{,}5$»; góc hình nhãn «một hàm: $(u,\delta)$», «khóa: $r$ số thùng»).
- **Ghi chú diễn giả:** phần nguyên của phép chia cho $a$ là số thứ tự đoạn. $\delta=0{,}5$: $\lfloor0{,}25\rfloor=\lfloor0{,}75\rfloor=0$; $\delta=0{,}1$: $\lfloor-0{,}15\rfloor=-1$, $\lfloor0{,}35\rfloor=0$; tách với xác suất $\ell/a=0{,}5$. Với $u$ cố định, hai hình chiếu cách nhau $\ell=\lvert u\cdot(x-y)\rvert$; một biên rơi giữa chúng với xác suất $\ell/a$ khi $\ell<a$, và luôn có biên khi $\ell\ge a$. Hình chiếu giữ thông tin độ dài: $x$ và $2x$ có hình chiếu khác nhau. Spark `BucketedRandomProjectionLSH` không dùng độ dịch (Nhận xét 06.36). Mã giả RÚT-HÀM-CHIẾU chưa có trong ghi chú (mục 13). Nguồn: ghi chú Bài 06, §5.3, Định nghĩa 06.32, Bổ đề 06.33.
- **Quyết định:** sửa (vòng 1: nhãn thành phần, thay số trên cặp mới; Bổ đề sang `s05-10`). Vòng 2: "đẳng hướng"; H16 thêm nhãn hai vị trí dịch và nhãn nối thuật toán. **note-topic-id:** `lec-06-topic-16`. **Mục tiêu:** 6.

#### `lec06-s05-10` — Bộ tham số của họ chiếu có dịch trong mặt phẳng

- **Mạch / bước:** 5, bước 8 (đánh giá: bộ tham số).
- **Mục đích:** họ chiếu là họ nhạy cảm với Euclid, hằng số tường minh trong $\mathbb R^2$.
- **Việc của sinh viên:** đọc bốn tham số với $a=2$.
- **Loại NT30:** công thức có nhãn thành phần.
- **Nguồn:** Định lý 06.34.
- **Mặt trang:**
  - "**Bổ đề.** Hình chiếu cách $\ell$: xác suất chung thùng $\max(0,1-\ell/a)$."
  - "Cặp $(\pm0{,}25,0)$, $u=(1,0)$, $a=1$: $\ell=0{,}5$, chung thùng $0{,}5$."
  - "**Định lý.** Euclid, trong $\mathbb R^2$:"
  - công thức hiển thị: $h_{u,\delta}:\ \bigl(\underbrace{a/2}_{(1)},\ \underbrace{2a}_{(2)},\ \tfrac12,\ \tfrac13\bigr)$-nhạy cảm
  - `.formula-legend`: "(1) gần: $\ge1/2$ · (2) xa: $\le1/3$"
- **Ghi chú diễn giả:** cặp $(\pm0{,}25,0)$ với $u=(1,0)$: tách khi $\delta<0{,}25$ (thùng $-1$, $0$) hay $\delta\ge0{,}75$ (thùng $0$, $1$), chung thùng khi $0{,}25\le\delta<0{,}75$; xác suất $0{,}5=1-\ell/a$, đúng biên $1/2$ của định lý vì cặp cách $a/2$. Một biên rơi vào đoạn $\ell$ với xác suất $\ell/a$; $\ell\ge a$ thì luôn có biên. Với $a=2$: cặp cách $\le1$ là cặp gần, cặp cách $\ge4$ là cặp xa; cặp cách $5$ chung thùng với xác suất $\le1/3$ (Bài tập 06.9(c)). RÚT-HÀM của họ này rút $u$ rồi $\delta$, mọi điểm dùng chung. Bổ đề 06.33 chuyển từ trang định nghĩa sang đây (vòng 1). Ví dụ của Bổ đề: $\ell=0{,}5$, $a=2$ cho $0{,}75$. Hằng số $1/3$ dùng hướng đều trên đường tròn; nhiều chiều ở phần Đọc thêm của ghi chú. Hai hằng số $1/2$, $1/3$ chỉ chứng minh cho $D=2$; trong $\mathbb R^D$ tổng quát, Datar và cộng sự (2004, §3.2) cho họ có dạng tương tự. Khoảng giữa $a/2$ và $2a$ không có cận; ghép đồng thời và ít nhất một (mạch 4) thu hẹp khoảng xác suất. Nguồn: ghi chú Bài 06, §5.3, Định lý 06.34.
- **Quyết định:** sửa (vòng 1: nhận Bổ đề; chú giải gọn). Vòng 2: dòng thay số của Bổ đề lên mặt trang; dòng $a=2$ xuống ghi chú diễn giả. **note-topic-id:** `lec-06-topic-16`. **Mục tiêu:** 6.

#### `lec06-s05-11` — Ý tưởng chứng minh: họ chiếu có dịch

- **Mạch / bước:** 5, bước 8 (chứng minh).
- **Mục đích:** hai bước *Cặp gần*, *Cặp xa*, cùng tên với ghi chú.
- **Việc của sinh viên:** chỉ cung $\varphi>\pi/3$ trên hình.
- **Loại NT30:** cấu trúc (H17).
- **Nguồn:** chứng minh Định lý 06.34.
- **Mặt trang:** danh sách đánh số:
  1. "*Cặp gần.* $\rho\le a/2$, nên Bổ đề cho $1-\ell/a\ge1/2$ với mọi $u$."
  2. "*Cặp xa.* $\rho\ge2a$; chung thùng cần $\rho\cos\varphi<a$, tức $\cos\varphi<1/2$, $\varphi>\pi/3$; $\varphi$ đều trên $[0,\pi/2]$ nên xác suất $\le1/3$."
- **Hình:** `hinh-chieu-euclid-slide.svg` (H17; vòng 1 thêm nửa vòng hướng $u$ với hai vạch $\pi/3$, $\pi/2$, cung $(\pi/3,\pi/2]$ tô đậm nhãn «một phần ba»).
- **Ghi chú diễn giả:** $\rho=\lVert x-y\rVert$, $\varphi$ là góc nhọn giữa đoạn nối và đường chiếu. Cặp gần: cận đúng với từng hướng $u$, lấy kỳ vọng theo $u$ giữ cận. Cặp xa: $\cos\varphi<a/\rho\le1/2$; $u$ đều trên đường tròn nên $\varphi$ đều trên $[0,\pi/2]$, và $\Pr[\varphi>\pi/3]=(\pi/2-\pi/3)/(\pi/2)=1/3$. Nguồn: ghi chú Bài 06, §5.3, chứng minh Định lý 06.34.
- **Quyết định:** sửa (vòng 1: vì sao $1/3$). Vòng 3: thêm $\cos\varphi<1/2$. **note-topic-id:** `lec-06-topic-16`. **Mục tiêu:** 6.

#### `lec06-s05-12` — So sánh ba họ

- **Mạch / bước:** 5, bước 8 (chi phí).
- **Mục đích:** bảng tóm tắt ba họ: cách rút, xác suất trùng, chi phí lập $m$ hàm cho $C$ điểm.
- **Việc của sinh viên:** tính số phép nhân cho kho một triệu véc-tơ.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** Mệnh đề 06.35; Bài tập 06.10.
- **Mặt trang:**
  - "**Mô hình:** $C$ điểm $D$ chiều, $m$ hàm dùng chung."
  - bảng `Họ | Độ đo | RÚT-HÀM rút | Xác suất trùng | Thao tác | Lưu`: chọn tọa độ | Hamming | $i$ | $1-d_H/D$ | $O(Cm)$ | $m$ chỉ số; siêu phẳng | góc | $v$ | $1-\theta/\pi$ | $O(CmD)$ | $mD$ số; chiếu có dịch | Euclid | $u$, $\delta$ | $\ge1/2$, $\le1/3$ | $O(CmD)$ | $mD+m$ số
  - "$C=10^6$, $D=1\,000$, $m=200$: $2\cdot10^{11}$ phép nhân cho chữ ký dấu."
  - "**Lưu ý:** hai chuỗi khác một ký tự: ba họ đều không đo được."
- **Ghi chú diễn giả:** xác suất của họ chiếu là hai cận trong mặt phẳng. Bài tập 06.10: $2\cdot10^5$ tham số; chữ ký $2\cdot10^8$ bit, tức $2{,}5\cdot10^7$ byte. Chi phí tạo ứng viên sau đó như mạch 4: $O(Q)$ phát cặp và $KT_d$ xác minh. Họ chọn tọa độ rẻ nhất nhưng chỉ cho véc-tơ bit. Nguồn: ghi chú Bài 06, §5.3, Mệnh đề 06.35, Bài tập 06.10.
- **Quyết định:** sửa (vòng 1: cột "Rút", "Xác suất trùng"; dòng chuỗi). Vòng 2: cột "RÚT-HÀM rút". Vòng 3: câu về chuỗi có động từ. **note-topic-id:** `lec-06-topic-16`. **Mục tiêu:** 6.

#### `lec06-s05-13` — Bài tập: xác suất cùng dấu trong mặt phẳng

- **Mạch / bước:** 5, bước 10 (bài tập).
- **Mục đích:** áp Định lý 06.30 cho góc tù.
- **Việc của sinh viên:** tính góc, rồi xác suất.
- **Loại NT30:** chữ và công thức.
- **Nguồn:** Bài tập 06.8 (ghi chú §5.2).
- **Mặt trang:**
  - "**Câu hỏi:** $x=(1,0)$, $y=(-1,1)$, $v$ đẳng hướng: tính góc và xác suất cùng dấu."
  - "**Lời giải:** $x\cdot y=-1$, $\lVert y\rVert_2=\sqrt2$, $\cos\theta=-1/\sqrt2$, $\theta=3\pi/4$."
  - "Xác suất cùng dấu $1-3/4=1/4$."
- **Ghi chú diễn giả:** kiểm bằng góc cực $\alpha$ của $v$: $v\cdot x=\cos\alpha$, $v\cdot y=\sin\alpha-\cos\alpha$; cùng dương khi $\alpha\in(\pi/4,\pi/2)$, cùng âm khi $\alpha\in(5\pi/4,3\pi/2)$, tổng $\pi/2$ trên $2\pi$. Bài tập 06.7, 06.9, 06.10 (về nhà) luyện ba họ và chi phí. Nguồn: ghi chú Bài 06, §5.2, Bài tập 06.8.
- **Quyết định:** thêm. **note-topic-id:** `lec-06-topic-15`. **Mục tiêu:** 5.

### Mạch 6 — Tổng kết

#### `lec06-s06-00` — Tổng kết

- **Vị trí:** điểm vào mạch 6; `section.strand-title`, `id="mach-6"`.
- **Mặt trang:** số "6."; tên "Tổng kết"; lead (21 âm tiết) "Trả lời câu hỏi trung tâm có điều kiện, rồi chọn thuật toán, họ băm và cách xác minh theo dữ liệu."; khóa "phân dải · chọn số dải · họ nhạy cảm · ba họ · xác minh".
- **Ghi chú diễn giả:** mạch 2–5 cho hai thuật toán chính, một thủ tục chọn tham số và ba họ hàm băm. Tổng kết trả lời câu hỏi trung tâm bằng số của kho một triệu tài liệu, đặt các kết quả cạnh nhau với giả thiết của từng kết quả, rồi nối ba kết quả của bài toán 2 trên một cặp tập. Nguồn: ghi chú Bài 06, Tóm tắt chương.
- **Quyết định:** sửa (vòng 1: khóa thêm "xác minh"). **Mục tiêu:** 1–6.

#### `lec06-s06-01` — Vấn đề trung tâm

- **Mạch / bước:** 6, trả lời câu hỏi trung tâm (NT15), trước mọi bảng (vòng 1, A1).
- **Mục đích:** câu trả lời có điều kiện, kể lại bằng phễu số của kho một triệu tài liệu: so mọi cặp, tạo ứng viên, xác minh.
- **Việc của sinh viên:** đọc từng tầng của phễu, chỉ ra giả thiết đứng sau mỗi số.
- **Loại NT30:** quá trình (H21, phễu hiện dần).
- **Nguồn:** Tóm tắt chương; §3.3; mở đầu Mục 1.
- **Mặt trang:**
  - hộp "**Câu hỏi:** tìm cặp giống nhau trong $10^6$ tài liệu, không so mọi cặp."
  - fragment 3: "**Kết luận:** được, nếu hoán vị đều, độc lập và cặp xa có $s\le0{,}1$."
- **Hình:** `pheu-tra-loi-slide.svg` + `pheu-tra-loi-run-1..2.svg` (H21). Thẻ chung «1 ns mỗi phép». Lớp 0, tầng trên: ô «$5\cdot10^{11}$ cặp»; hai nhánh «so chữ ký» (thẻ «256 phép/cặp») → «1,48 ngày», «Jaccard tập gốc» (thẻ «$10^5$ phép/cặp») → «579 ngày». Lớp 1, tầng giữa: phễu «20 dải × 5 hàng», thẻ «$\le10^8$ lượt phát» trên mũi tên, cạnh đó thẻ «$\times20\cdot0{,}1^5$» → ô «$\le10^8$ giả», nhãn viền đứt «cận trên», thẻ «$s\le0{,}1$» và thẻ «$s$: Jaccard». Lớp 2, tầng dưới: ô «xác minh» → «2,8 giờ», thẻ «$10^5$ phép/cặp»; nhánh bên «sót $0{,}000356$», thẻ «hoán vị độc lập» và nhãn «$s=0{,}8$»; ô cuối «giữ $s\ge0{,}8$». Phần tô: ô «$\le10^8$ giả» và ô «2,8 giờ» viền đậm.
- **Fragment:** lớp 1, lớp 2, rồi dòng "Kết luận:" (Tổng kết được dùng fragment, NT-DSFA-16 c).
- **Ghi chú diễn giả:** "cặp giống nhau" là cặp có Jaccard $s$ trên ngưỡng, ở đây $t=0{,}8$. Tầng trên: kho có $499\,999\,500\,000$ cặp; so chữ ký 256 thành phần của mọi cặp mất khoảng $1{,}48$ ngày, xác minh mọi cặp trên tập gốc, $10^5$ phép mỗi cặp ở 1 ns mỗi phép, mất khoảng 579 ngày. Tầng giữa: phân dải $(20,5)$ đọc chữ ký một lượt; số lượt phát kỳ vọng $\mathbb E[Q]=b\sum s^r\le20\cdot5\cdot10^{11}\cdot10^{-5}=10^8$; số ứng viên giả kỳ vọng không quá $10^8$ khi mọi cặp còn lại có $s\le0{,}1$ (Mệnh đề 06.14, §3.3); đó là cận trên. Tầng dưới: xác minh $10^8$ cặp mất khoảng $2{,}8$ giờ; một cặp $s=0{,}8$ bị sót với xác suất $0{,}000356$. Hai điều kiện: hoán vị đều, độc lập (Định lý 06.8) và giả thiết về phân bố Jaccard của các cặp còn lại. Dữ liệu là véc-tơ: thay MinHash bằng họ của độ đo và dùng TẠO-ỨNG-VIÊN-THEO-HỌ (trang sau). Nguồn: ghi chú Bài 06, §3.3, Tóm tắt chương.
- **Quyết định:** sửa (vòng 1, A1: dòng "thay $5\cdot10^{11}$ lần so" bỏ vì che bước xác minh; phễu H21 kể lại cả ba tầng. Vòng 2: thẻ «256 phép/cặp», «1 ns mỗi phép», «$\le10^8$ lượt phát», ô «giữ $s\ge0{,}8$»; câu hỏi giữ nguyên chữ của `s01-05`). Vòng 3: phễu ghi «20 dải × 5 hàng», thẻ «$\times20\cdot0{,}1^5$», «$s$: Jaccard». Vòng 3: H21 «20 dải × 5 hàng», «$\times20\cdot0{,}1^5$», «$s$: Jaccard». **Mục tiêu:** 2, 3.

#### `lec06-s06-02` — Tổng kết: tìm cặp có Jaccard cao

- **Mạch / bước:** 6, bảng tổng kết (NT15, P4), bài toán 1.
- **Mục đích:** mỗi hàng kể đủ một thuật toán: vai trò (chính hay cải tiến và chỗ yếu nó sửa), các bước theo tên thủ tục, ví dụ trong bài có bước trung gian, bảo đảm; dải công thức có nhãn nghĩa và dòng thay số.
- **Việc của sinh viên:** đọc một hàng, kể lại ví dụ của hàng đó bằng số.
- **Loại NT30:** so sánh (bảng) và công thức.
- **Nguồn:** Tóm tắt chương, ý 1–4; Ví dụ 06.4, 06.8, 06.9; Mệnh đề 06.12, 06.14.
- **Mặt trang:**
  - bảng `Thuật toán | Vai trò | Các bước | Ví dụ | Bảo đảm`: PHÂN-DẢI-VÀ-XÁC-MINH | chính: trùng một dải là đủ | KHÓA-DẢI, LẬP-THÙNG; PHÁT-CẶP; XÁC-MINH | bốn tập, $(2,2)$: $\mathbb E[K]=1{,}1007$, $K=1$, $\widehat R=\{(1,4)\}$ | sót $(1-s^r)^b$; $(20,5)$: cặp $0{,}8$ sót $0{,}000356$, cặp $0{,}3$ vào $0{,}0475$; CHỌN-SỐ-DẢI | cải tiến: một $(b,r)$ chỉ hợp một ngưỡng | duyệt ước $r$; NGƯỠNG-MỘT-NỬA; giữ gần $t$ nhất | $n=12$, $t=0{,}5$: $(4,3)$, $s_{1/2}=0{,}5419$ | $\lvert s_{1/2}-t\rvert$ nhỏ nhất
  - công thức hiển thị: $P_{b,r}(s)=1-\bigl(\underbrace{1-\tC s^{\tA r}}_{(1)}\bigr)^{\tB b}\qquad P_{b,r}\bigl(\underbrace{s_{1/2}}_{(2)}\bigr)=\tfrac12\iff s_{1/2}=\bigl(1-2^{-1/\tB b}\bigr)^{1/\tA r}\qquad \mathbb E[K]=\textstyle\sum\underbrace{P_{b,r}(s_{cc'})}_{(3)}$
  - `.formula-legend`: "(1) khác ở một dải · (2) ngưỡng một nửa · (3) mỗi cặp góp xác suất"
- **Ghi chú diễn giả:** nhãn (1): một dải khác với xác suất $1-s^r$; mũ $b$ vì các dải độc lập, cặp bị sót khi khác ở mọi dải. Nhãn (3): kỳ vọng tuyến tính, mỗi cặp góp xác suất thành ứng viên của nó; lần chạy của Ví dụ 06.4 cho $K=1$. "Sót đúng $(1-s^r)^b$" là giá trị, không phải cận, cho từng cặp cố định dưới giả thiết hoán vị đều, độc lập. Bất biến theo dải: sau dải $j$, mọi cặp trùng ở một dải $j'\le j$ đã vào $\mathcal C$ (Mệnh đề 06.7). CHỌN-SỐ-DẢI bảo đảm cấu hình có ngưỡng một nửa gần $t$ nhất trong các ước của $n$, vì $P_{b,r}$ tăng ngặt nên phương trình $P=1/2$ có đúng một nghiệm; nó không bảo đảm số ứng viên giả. Với $n=12$, $t=0{,}5$: $(4,3)$ cho $s_{1/2}=0{,}5419$. Dải công thức: $P_{b,r}$ là Định lý 06.8, $s_{1/2}$ là Mệnh đề 06.12, $\mathbb E[K]$ là Mệnh đề 06.14; $1{,}1007$ là tổng sáu xác suất của bốn tập với $(2,2)$. Nguồn: ghi chú Bài 06, Tóm tắt chương.
- **Quyết định:** sửa (vòng 1, A2: cột "Ví dụ trong bài"; dải công thức. Vòng 2: cột "Vai trò", "Các bước" theo tên thủ tục; cột "Vì sao đúng" bỏ vì bất biến ở `s06-04`; nhãn nghĩa và dòng thay số). Vòng 3: tiêu đề nói bài toán 1; vai trò nêu ý tưởng; công thức NGƯỠNG-MỘT-NỬA; số $(20,5)$ trong ô bảo đảm. **Mục tiêu:** 1, 2, 3.

#### `lec06-s06-03` — Tổng kết: chọn họ theo dữ liệu

- **Mạch / bước:** 6, bảng tổng kết (NT15), bài toán 2, dạng cây chọn (vòng 1, A3).
- **Mục đích:** kể lại thuật toán chính của bài toán 2 và cách chọn họ theo loại dữ liệu, mỗi nhánh với xác suất trùng và một số của bài.
- **Việc của sinh viên:** đi theo cây từ loại dữ liệu tới họ, đọc xác suất trùng của nhánh.
- **Loại NT30:** cấu trúc (H22, cây chọn).
- **Nguồn:** Tóm tắt chương, ý 5–7; Mệnh đề 06.17, 06.24, 06.28; Định lý 06.30, 06.34; đoạn cuối §5.3.
- **Mặt trang:**
  - "Bài toán 2: cặp $d\le d_1$ theo độ đo $d$."
  - "Họ $(d_1,d_2,p_1,p_2)$: cặp cách $\le d_1$ trùng với xác suất $\ge p_1$, cặp cách $\ge d_2$ với xác suất $\le p_2$."
  - "Dữ liệu khác tập: TẠO-ỨNG-VIÊN-THEO-HỌ với họ theo độ đo, xác minh bằng $d$."
  - "Phân dải: thuật toán này với MinHash, $p=s$."
  - "**Bảo đảm:** ghép đồng thời $\tA r$, ít nhất một $\tB b$ cho $(d_1,d_2,1-(1-p_1^{\tA r})^{\tB b},1-(1-p_2^{\tA r})^{\tB b})$."
- **Hình:** `cay-chon-ho-slide.svg` (H22, vòng 2 thêm biểu tượng nhỏ cho mỗi lá). Gốc «dữ liệu»; năm nhánh:
  - «tập» → «MinHash», «$1-d_J$», «$S_1,S_4$: 2/3»; biểu tượng hai tập chồng nhau;
  - «véc-tơ bit» → «chọn tọa độ», «$1-d_H/D$», «$x_1,x_2$: 2/5»; biểu tượng năm ô bit của $x_1=10101$, $x_2=11110$, một cột khoanh (thu nhỏ H12);
  - «hướng» → «siêu phẳng», «$1-\theta/\pi$», «$38^\circ$: 0,789»; biểu tượng đường tròn có $x$, $y$, đường nét đứt «$v\cdot x=0$» với pháp tuyến «$v$», nhãn «dấu của $v\cdot x$», hai cung đối nhau tô đậm «khác dấu», mỗi cung nhãn «$\theta$» (thu nhỏ H14);
  - «Euclid» → «chiếu có dịch», «cách $\le a/2$: $\ge1/2$», «cách $\ge2a$: $\le1/3$», thẻ «hằng số: $D=2$»; biểu tượng trục có đoạn «$a$» dời bởi «$\delta$», mũi tên «chiếu lên $u$», hai chấm hình chiếu cách «$\ell$», một biên giữa hai chấm nhãn «tách» (thu nhỏ H16);
  - «chuỗi» → ô viền đứt «chưa có trong bài».
  Bốn họ nối vào hộp TẠO-ỨNG-VIÊN-THEO-HỌ vẽ thành bốn ô nối nhau «RÚT-HÀM» → «KHÓA-HỌ» → «PHÁT-CẶP» → «XÁC-MINH», dòng phụ «$b$ nhóm, $r$ hàm», «khóa mỗi nhóm», «chung một khóa», «$d\le d_1$»; hai ô PHÁT-CẶP, XÁC-MINH cùng kiểu viền với thủ tục cùng tên của bài toán 1, nhãn «gọi lại» (vòng 3); cạnh hộp hai thẻ «nhóm là dải», «hàm là hàng» thay lưới của H9; dưới hộp thẻ ví dụ «bốn véc-tơ bit, $(2,2)$» → «giữ $(1,3)$, $(1,4)$». Phần tô: hộp TẠO-ỨNG-VIÊN-THEO-HỌ viền đậm.
- **Ghi chú diễn giả:** tính đúng của khung không cần độc lập: $\mathcal C$ đúng bằng tập cặp chung khóa ở một nhóm; độc lập chỉ cần cho xác suất trong dòng "Bảo đảm:", nên cặp gần bị sót với xác suất $\le(1-p_1^r)^b$. Số trên các lá là ví dụ của bài: $2/3$ cho $S_1$, $S_4$ của bốn tập (Mệnh đề 06.17), $2/5$ cho $x_1=10101$, $x_2=11110$ (Ví dụ 06.14), $1-0{,}21136\approx0{,}789$ cho hai véc-tơ bốn chiều (Định lý 06.30). Bảo đảm của TẠO-ỨNG-VIÊN-THEO-HỌ là cận: $p_1$ chặn dưới xác suất trùng của mọi cặp gần, $p_2$ chặn trên của mọi cặp xa (Mệnh đề 06.24); xác suất cùng dấu là giá trị với pháp tuyến đẳng hướng. Họ chiếu có dịch có hằng số tường minh chỉ trong mặt phẳng, với $d_2=4d_1$ (Định lý 06.34). Hai chuỗi khác nhau một ký tự không có họ nào trong ba họ của bài. Nguồn: ghi chú Bài 06, Tóm tắt chương, §5.3.
- **Quyết định:** sửa (vòng 1, A3: bảng sáu cột thay bằng cây chọn. Vòng 2: dòng định nghĩa họ; dòng ba họ mới; lá có biểu tượng "hàm làm gì"; số $3/5$ (đáp số của `s06-06`) đổi thành $2/3$ của $S_1$, $S_4$; hộp khung bốn bước). Vòng 3: dòng bài toán 2; tên thủ tục trong hộp; ví dụ bốn véc-tơ bit; bỏ lưới $b\times r$. **Mục tiêu:** 4, 5, 6.

#### `lec06-s06-04` — Tổng kết: bất biến và chi phí

- **Mạch / bước:** 6, tính đúng và chi phí của mọi thuật toán (bài học Bài 05).
- **Mục đích:** một trang đặt bất biến, chi phí kỳ vọng và xấu nhất cạnh nhau, với số của kho một triệu tài liệu.
- **Việc của sinh viên:** so chi phí xấu nhất với so mọi cặp; chỉ ra đại lượng làm nên lợi ích.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** Mệnh đề 06.7, 06.10, 06.14; §3.2; Thuật toán 06.23, 06.31; Mệnh đề 06.35.
- **Mặt trang:**
  - "**Ký hiệu:** $Q$ lượt phát, $K$ ứng viên; $T_J$, $T_d$ một khoảng cách, $T_h$ một hàm."
  - bảng `Thuật toán | Bất biến | Kỳ vọng | Xấu nhất | Bộ nhớ`: PHÂN-DẢI-VÀ-XÁC-MINH | $\mathcal C$: cặp trùng một dải $j'\le j$ | $O(nC+\mathbb E[Q]+\mathbb E[K]T_J)$ | $O(nC+b\binom C2+\binom C2T_J)$ | $O(rC+K)$; CHỌN-SỐ-DẢI | tốt nhất đã duyệt | $O(n)$ | $O(n)$ | $O(1)$; TẠO-ỨNG-VIÊN-THEO-HỌ | $\mathcal C$: cặp trùng một nhóm $j'\le j$ | $O(brC\,T_h+\mathbb E[Q]+\mathbb E[K]T_d)$ | $O(brC\,T_h+b\binom C2+\binom C2T_d)$ | $O(br+rC+K)$; ba họ, ƯỚC-LƯỢNG-GÓC | — | $O(Cm)$; $O(CmD)$; $\mathbb E[\widehat\theta]=\theta$ | $O(Cm)$; $O(CmD)$ | $m$; $mD$
  - "Tốt nhất: mọi thùng một cột."
  - "Kho $10^6$, $(20,5)$: $Q$ xấu nhất $10^{13}$, kỳ vọng $\le10^8$."
- **Ghi chú diễn giả:** $T_J$, $T_h$, $T_d$ là thời gian một lần tính Jaccard, một hàm, một khoảng cách. Bất biến đọc là: sau lượt $j$, $\mathcal C$ đúng bằng tập cặp trùng ở một dải (một nhóm) $j'\le j$. Kỳ vọng của kho: $\mathbb E[Q]=b\sum s^r\le10^8$ lượt phát và $\le10^8$ ứng viên giả khi các cặp còn lại có $s\le0{,}1$; xấu nhất $10^{13}$, gấp 20 lần số cặp. Chọn tọa độ tốn $O(Cm)$; siêu phẳng và chiếu tốn $O(CmD)$; ƯỚC-LƯỢNG-GÓC trả $\widehat\theta=\pi\kappa/m$, kỳ vọng đúng $\theta$. Tốt nhất khi mọi thùng một phần tử: $Q=0$, $K=0$. Xấu nhất khi mọi cột trùng mọi dải: $b\binom C2=20\cdot5\cdot10^{11}=10^{13}$ lượt phát cộng $\binom C2$ lần xác minh, tốn hơn cả xét mọi cặp (ghi chú §2.4, trường hợp (b)). Kỳ vọng tính từ Jaccard của các cặp (Mệnh đề 06.14); lợi ích nằm ở $\mathbb E[Q]$, $\mathbb E[K]$. Bộ nhớ của phân dải ngoài $\mathrm{SIG}$: $O(rC)$ cho bảng một dải cộng $O(K)$ cho $\mathcal C$. Ba họ lưu $m$ chỉ số hay $mD$ tham số (Mệnh đề 06.35). Nguồn: ghi chú Bài 06, Mệnh đề 06.10, §3.2, §4.3, §5.2.
- **Quyết định:** sửa (vòng 1, A4: cột kỳ vọng; dòng số của kho. Vòng 2: dòng "Ký hiệu:", cột bộ nhớ, dòng tốt nhất, xấu nhất viết đủ, hàng ba họ và ƯỚC-LƯỢNG-GÓC, dòng số cùng đơn vị lượt phát). Vòng 3: ký hiệu đủ $T_J$, $T_d$, $T_h$; ô bất biến của ba họ "—"; $\mathbb E[\widehat\theta]=\theta$ sang cột kỳ vọng; bộ nhớ $O(br+rC+K)$. **Mục tiêu:** 2.

#### `lec06-s06-05` — Tổng kết: giả thiết không được bỏ

- **Mạch / bước:** 6, bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán` (NT15, P4), thêm cột "Khi bỏ" (vòng 1, A5).
- **Mục đích:** mỗi xác suất của bài dựa trên một cách rút ngẫu nhiên; mỗi hàng một ví dụ của bài khi bỏ giả thiết.
- **Việc của sinh viên:** đọc cột "Khi bỏ", nối với Tình huống 06.1, 06.3.
- **Loại NT30:** so sánh (bảng).
- **Nguồn:** Định lý 06.8, Mệnh đề 06.24, Định lý 06.30, 06.34; Tình huống 06.1, 06.3; ví dụ $(\pm\varepsilon,0)$ của §5.3.
- **Mặt trang:**
  - bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán | Khi bỏ`: phân dải | hoán vị đều, độc lập | $1-(1-s^r)^b$ | hàm affine: $P_{b,r}$ chỉ xấp xỉ; sau ghép | hàm rút độc lập, dùng chung | $p^r$, $1-(1-p)^b$ | rút $F$ riêng từng điểm: $p^r$ sai; cùng dấu | pháp tuyến đẳng hướng | $1-\theta/\pi$ | 16 hướng $\pm1$: $45^\circ$, thật $38^\circ$; chiếu có dịch | $\delta$, $u$ đều; $D=2$ | $(a/2,2a,1/2,1/3)$ | biên cố định: $(\pm0{,}25,0)$ tách khi $u_1\ne0$
- **Ghi chú diễn giả:** Nhận xét 06.11: chữ ký lập bằng hàm băm hàng affine của Bài 05 không cho mọi hoán vị với xác suất bằng nhau, nên $P_{b,r}(s)$ chỉ là xấp xỉ. Tình huống 06.1: ba khóa tên, địa chỉ, điện thoại là ghép ít nhất một với $r=1$, nhưng hàm cố định nên không tính được xác suất sót; chất lượng đo gián tiếp bằng $f=(45-\bar\tau)/35$, ví dụ $\bar\tau=31$ cho $f=0{,}4$. Hai điểm băm bằng hai hàm khác nhau thì xác suất trùng không còn theo Định nghĩa 06.20. Tình huống 06.3: 16 pháp tuyến $\pm1$ cho $45^\circ$ so với $38{,}05^\circ$; độ lệch do pháp tuyến không đẳng hướng, không mất khi dùng hết 16 hướng. Con số $120^\circ$ của ví dụ ba pháp tuyến là sai số khác, do dùng ít bit, và giảm khi $m$ tăng. Một điểm cài đặt cũng là giả thiết của tính đúng: bảng so khóa đầy đủ $(j,z)$; chỉ so mã băm thì dải 1 của bốn tập phát thêm $(1,2)$, $(2,4)$. Chiếu với biên cố định: hai điểm $(\pm\varepsilon,0)$ với $\varepsilon\le a/4$, như $(\pm0{,}25,0)$ với $a=1$ của mạch 5, nằm hai phía biên $0$, luôn khác thùng dù là cặp gần. Nguồn: ghi chú Bài 06, Tình huống 06.1, 06.3, §5.3.
- **Quyết định:** sửa (vòng 1, A5: cột "Khi bỏ". Vòng 2: ô "Khi bỏ" nói kết quả nào hỏng; hàng cùng dấu sửa đúng nguồn sai số ($45^\circ$ của 16 pháp tuyến $\pm1$, không phải $120^\circ$); hàng phân dải theo Nhận xét 06.11; hàng chiếu dùng cặp $(\pm0{,}25,0)$). Vòng 3: "hàm rút độc lập"; ô "Khi bỏ" của hàng sau ghép không nhắc ứng dụng; biên cố định "khi $u_1\ne0$". **Mục tiêu:** 6.

#### `lec06-s06-06` — Bài tập: khoảng cách Jaccard và phép ghép

- **Mạch / bước:** 6, bài tập tổng hợp có lời giải hiện dần (NT15, NT-DSFA-16 c; bài học Bài 05).
- **Mục đích:** nối ba kết quả trên một bài của sách: $d_J$ (Mệnh đề 06.17), xác suất cùng MinHash, bộ tham số sau ghép (Mệnh đề 06.24).
- **Việc của sinh viên:** tính từng hàng của bảng cho cặp $S$, $T$ trước mỗi fragment.
- **Loại NT30:** bảng (hàng hiện dần).
- **Nguồn:** `exercises.md` Bài tập 06.12; MMDS Bài 3.5.4, §3.5.7, tr.102.
- **Mặt trang:**
  - "**Câu hỏi:** $S=\{1,2,3,4\}$, $T=\{2,3,4,5\}$; đối chứng $S_1$, $S_3$."
  - bảng `Đại lượng | Công thức | $S$, $T$ | $S_1$, $S_3$`: $d_J$ | $1-\lvert S\cap T\rvert/\lvert S\cup T\rvert$ | $2/5$ | $3/4$; cùng MinHash | $1-d_J$ | $3/5$ | $1/4$; ghép đồng thời 2 | $p^2$ | $9/25$ | $1/16$; ít nhất một 2 | $1-(1-p^2)^2$ | $369/625$ | $31/256$
  - "**Lời giải:** tỉ số tăng từ $2{,}4$ lên $4{,}9$."
- **Fragment:** cột "Đại lượng" và "Công thức" hiện từ đầu để câu hỏi đứng được trước lượt bấm (vòng 3); bốn hàng giá trị lần lượt (hai cột giá trị cùng hiện), rồi dòng "Lời giải:" (Tổng kết được dùng fragment, NT-DSFA-16 c).
- **Ghi chú diễn giả:** (a) $S\cap T=\{2,3,4\}$, $S\cup T$ có 5 phần tử, $\mathrm{SIM}=3/5$, $d_J=2/5$. (b) Mệnh đề 06.17: xác suất cùng MinHash là $1-d_J=3/5$. (c) một nhóm hai hàm trùng với xác suất $(3/5)^2=9/25$; hai nhóm độc lập cho $1-(16/25)^2=369/625$. Kiểm bằng công thức hợp hai biến cố độc lập: $9/25+9/25-(9/25)^2=369/625$. Cặp đối chứng $S_1=\{\mathrm a,\mathrm d\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$: $\mathrm{SIM}=1/4$, $d_J=3/4$; $1/16$; $1-(15/16)^2=31/256\approx0{,}121$, cũng là một số hạng của $\mathbb E[K]$ trong Ví dụ 06.9. Tỉ số $(3/5)/(1/4)=2{,}4$; $0{,}5904/0{,}1211\approx4{,}9$: phép ghép nới rộng khoảng cách giữa cặp gần và cặp xa. Hai phép ghép này chính là phân dải $(2,2)$; $31/256$ là số hạng của $\mathbb E[K]=1{,}1007$. Nguồn: `exercises.md`, Bài tập 06.12; MMDS Bài 3.5.4.
- **Quyết định:** sửa (vòng 1, A6: bảng bốn hàng. Vòng 2: cột cặp đối chứng $S_1$, $S_3$ trên mặt trang; lời giải nêu tỉ số). Vòng 3: cột Đại lượng hiện từ đầu. **Mục tiêu:** 4.

#### `lec06-s06-07` — Câu hỏi tự kiểm tra

- **Mạch / bước:** 6, câu hỏi tự kiểm tra (NT15).
- **Mục đích:** ba câu ngắn, mỗi câu đủ dữ kiện trên mặt trang, lời giải ở ghi chú diễn giả (AGENTS.md, mạch kết luận).
- **Việc của sinh viên:** trả lời và nêu kết quả đã dùng.
- **Loại NT30:** chữ.
- **Nguồn:** Câu hỏi ôn cuối chương 1–2.
- **Mặt trang:**
  - "**Câu hỏi:** trả lời và nêu kết quả đã dùng."
  - danh sách đánh số:
    1. "$(10,10)$ sót cặp $s=0{,}9$ với xác suất nào?"
    2. "Giữ góc $\le\pi/6$, loại góc $\ge\pi/2$: họ nào, bộ nào?"
    3. "Câu 2 sau đồng thời 4, ít nhất một 4: bộ nào?"
- **Ghi chú diễn giả:** lời giải. (1) $0{,}9^{10}\approx0{,}348678$, sót $(1-0{,}348678)^{10}\approx0{,}013739$ (Hệ quả 06.9). (2) So bằng góc nên chọn họ siêu phẳng ngẫu nhiên; Định lý 06.30 cho $(\pi/6,\pi/2,5/6,1/2)$. (3) Ghép đồng thời 4: $(5/6)^4\approx0{,}4823$ và $0{,}0625$; ít nhất một 4: $0{,}9281$ và $0{,}2275$, bộ $(\pi/6,\pi/2;0{,}9281;0{,}2275)$ (Mệnh đề 06.24). Câu ôn thứ ba của ghi chú (ba khóa hồ sơ) có lời giải ở trang giả thiết không được bỏ. Nguồn: ghi chú Bài 06, Câu hỏi ôn cuối chương.
- **Quyết định:** sửa (vòng 1, A7. Vòng 2: câu 3 không lộ đáp số câu 2). **Mục tiêu:** 2, 4, 6.

#### `lec06-s06-08` — Bài tập về nhà

- **Mạch / bước:** 6, bài tập về nhà trong Tổng kết (NT15, NT-DSFA-10; quyết định điều phối viên 2026-12-23).
- **Mục đích:** giao bài theo mục, đánh dấu bài đã chữa trên trang và bài làm trên lớp.
- **Loại NT30:** bảng.
- **Nguồn:** ghi chú Bài 06; `exercises.md`.
- **Mặt trang:**
  - bảng `Mục | Bài tập | Đã chữa`: §2 | 06.1, 06.2 | 06.1; §3 | 06.3, 06.4 | 06.3; §4 | 06.5, 06.6 | 06.6; §5 | 06.7–06.10 | 06.8, 06.10; tệp bài tập | 06.11–06.14, 06.18, 06.21–06.27, 06.29 | 06.12; trên lớp | 06.15–06.17, 06.19, 06.20, 06.28 | cả sáu; thực hành | 06.30, 06.31 | —
- **Ghi chú diễn giả:** 06.2 so $P_{2,2}$ với $P_{4,1}$; 06.4 cận số ứng viên giả của $(10,10)$; 06.5, 06.7 tính Hamming, góc, xác suất chọn tọa độ; 06.9 chiếu có dịch $a=2$, câu (b), (c); 06.24 phân dải bằng MapReduce; 06.27 tình huống đối sánh mục trích dẫn. Lời giải và gợi ý ở tệp bài tập Bài 06. Nguồn: ghi chú Bài 06; `exercises.md`.
- **Quyết định:** sửa (vòng 2: cột "Đã chữa" khớp trang: 06.10 ở `s05-12`; 06.9 về nhà). **Mục tiêu:** 1–6.

#### `lec06-s06-09` — Tài liệu tham khảo

- **Mạch / bước:** 6, tài liệu (NT15), nguồn của mọi ứng dụng.
- **Mặt trang:**
  - "Leskovec, Rajaraman, Ullman (2020), *Mining of Massive Datasets*, Chương 3."
  - "Datar và cộng sự (2004), SCG'04, §3.2."
  - "Blum, Hopcroft, Kannan (2020), *Foundations of Data Science*, §2.5."
  - "Lee và cộng sự (2022), ACL, arXiv:2107.06499."
  - "datasketch, “MinHash LSH”; Apache Spark, “Locality Sensitive Hashing”."
  - "Ghi chú bài giảng · Bài tập" (hai liên kết `material-viewer.html?doc=materials/lec-06/lecture-note.md&deck=lecture-06-tim-cap-tuong-dong-bang-lsh.html` và `…doc=materials/lec-06/exercises.md&deck=…`)
  - "Còn mở: chuỗi; hằng số khi $D>2$."
  - "Bài 07: hàng xóm gần đúng."
- **Ghi chú diễn giả:** sách MMDS và trang chiếu của các tác giả (mmds.org, Stanford CS246) là nguồn chính của Mục 1–5 và ba tình huống; Datar và cộng sự cho độ dịch đều; Blum, Hopcroft, Kannan cho cách sinh pháp tuyến đẳng hướng; Lee và cộng sự, datasketch và Spark là nguồn của các trang ứng dụng (truy cập 2026-12-23). Còn mở: ba họ của bài không đo được khoảng cách giữa hai chuỗi, và họ chiếu có dịch có hằng số tường minh chỉ khi $D=2$ (§5.3, Đọc thêm). Dòng Bài 07 theo `sources/source.md` (Bài 7: nối trực tiếp từ LSH, so LSH, HNSW và PQ). Nguồn: ghi chú Bài 06, tài liệu tham khảo.
- **Quyết định:** sửa (vòng 1, A8: dòng "Còn mở"; "Stanford CS246" chuyển xuống ghi chú). Vòng 3: "Còn mở" nêu hằng số khi $D>2$. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp

Mỗi bài một trang đề ("**Câu hỏi (Bài tập 06.k; MMDS Bài x, tr.y):**", đề dịch từ sách, giữ nguyên dữ liệu và nhiệm vụ) và một trang lời giải cùng tiêu đề, mở bằng "**Lời giải:**", bước gọi theo tên thủ tục hay nhãn bước của bài giảng, bảng có nhãn cột hoặc hình có nhãn trên phần tử (vòng 1: mỗi lời giải một bảng hay hình kể lại được cách giải), dòng cuối nói bài luyện lựa chọn nào. Lời giải khớp `exercises.md` (BT-DSFA-11). Không fragment: lời giải là bảng kết quả, không phải vết chạy tay. Thứ tự theo mục của sách: §3.4, §3.6, §3.7, §3.8.

#### `lec06-s07-00` — Bài tập trên lớp

- **Vị trí:** điểm vào phần bài tập trên lớp; `section.strand-title`, `id="mach-7"`.
- **Mặt trang:** số "7."; tên "Bài tập trên lớp"; lead (19 âm tiết) "Mỗi bài một lựa chọn: số dải, chuỗi ghép, số pháp tuyến, độ dài thùng, cách chia hàm."; khóa "MMDS §3.4 · §3.6 · §3.7 · §3.8".
- **Ghi chú diễn giả:** sáu bài của MMDS, mỗi bài một trang đề và một trang lời giải; mọi bài phục vụ câu hỏi trung tâm, tìm cặp gần mà không so mọi cặp, qua một lựa chọn tham số. Lời giải đầy đủ và gợi ý ở tệp bài tập Bài 06. Nguồn: `exercises.md`, Bài tập 06.15–06.17, 06.19, 06.20, 06.28.
- **Quyết định:** sửa (vòng 1: lead nói lựa chọn của từng bài; vòng 2: "số pháp tuyến" thay "góc từ dấu"). Vòng 2: lead "số pháp tuyến". Vòng 3: lead "cách chia hàm". **Mục tiêu:** 2–6.

#### `lec06-s07-01` — Bài tập: đường xác suất của ba cấu hình

- **Mạch / bước:** 7, đề Bài tập 06.15.
- **Việc của sinh viên:** chia ba nhóm, mỗi nhóm tính một cấu hình (tổ chức lớp, không đưa lên trang).
- **Nguồn:** `exercises.md` Bài tập 06.15; MMDS Bài 3.4.1, §3.4.4, tr.96.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 06.15; MMDS Bài 3.4.1, tr.96):** tính $P_{b,r}(s)$ tại $s=0{,}1;\,0{,}2;\,\ldots;\,0{,}9$ cho ba cấu hình $(b,r)=(10,3)$, $(20,6)$, $(50,5)$."
  - "**Nhắc lại:** $s$ là Jaccard, $b$ dải, $r$ hàng mỗi dải."
  - công thức hiển thị: $P_{b,r}(\tC s)=\underbrace{1-\underbrace{\bigl(1-\underbrace{\tC s^{\tA r}}_{(1)}\bigr)^{\tB b}}_{(2)}}_{(3)}$
  - dòng `.formula-legend`: "(1) một dải trùng · (2) mọi dải khác · (3) thành ứng viên"
- **Ghi chú diễn giả:** công thức là Định lý 06.8; mỗi giá trị tính theo ba bước *Một dải*, *Mọi dải*, *Biến cố bù*, đúng ba dấu ngoặc dưới của công thức. Sách viết cấu hình theo $(r,b)=(3,10)$, $(6,20)$, $(5,50)$; trang dùng thứ tự $(b,r)$ của bài giảng. Nguồn: `exercises.md`, Bài tập 06.15; MMDS Bài 3.4.1.
- **Quyết định:** sửa (vòng 1: dòng "Nhắc lại:" và công thức có dấu ngoặc dưới). **Mục tiêu:** 2.

#### `lec06-s07-02` — Bài tập: đường xác suất của ba cấu hình

- **Mạch / bước:** 7, lời giải Bài tập 06.15.
- **Loại NT30:** bảng (chuyển vị: cột là $s$); ba đường vẽ ở H-R2 của `s07-04`.
- **Nguồn:** lời giải Bài tập 06.15.
- **Mặt trang:**
  - "**Lời giải:** $s=0{,}5$, $(10,3)$:"
  - "*Một dải* $0{,}5^3=0{,}125$; *Mọi dải* $0{,}875^{10}\approx0{,}2631$; *Biến cố bù* $P\approx0{,}7369$."
  - bảng `$(b,r)$, $n$ | $0{,}1$ | $0{,}2$ | $0{,}3$ | $0{,}4$ | $0{,}5$ | $0{,}6$ | $0{,}7$ | $0{,}8$ | $0{,}9$`: $(10,3)$, $30$ | $0{,}0100$ | $0{,}0772$ | $0{,}2394$ | $0{,}4839$ | $0{,}7369$ | $0{,}9123$ | $0{,}9850$ | $0{,}9992$ | $>0{,}9999$; $(20,6)$, $120$ | $2\cdot10^{-5}$ | $0{,}0013$ | $0{,}0145$ | $0{,}0788$ | $0{,}2702$ | $0{,}6154$ | $0{,}9182$ | $0{,}9977$ | $>0{,}9999$; $(50,5)$, $250$ | $0{,}0005$ | $0{,}0159$ | $0{,}1145$ | $0{,}4023$ | $0{,}7956$ | $0{,}9825$ | $0{,}9999$ | $>0{,}9999$ | $>0{,}9999$
  - "$(10,3)$, $(50,5)$ cùng ngưỡng gần $0{,}4$; $(50,5)$ dốc hơn, cần 250 hàng, gấp 8."
- **Ghi chú diễn giả:** kiểm $s=0{,}1$, $(10,3)$: $0{,}999^{10}\approx0{,}99004488$, $P\approx0{,}00995512$. Giá trị chín chữ số ở tệp bài tập; tại $s=0{,}9$, $(50,5)$ cho $1-4{,}1\cdot10^{-20}$. Cột $n=br$ là số hàng chữ ký cần lập. Cấu hình $(20,6)$ có ngưỡng một nửa lớn nhất, nên đường dời sang phải. Nguồn: `exercises.md`, lời giải Bài tập 06.15.
- **Quyết định:** sửa (vòng 1: nhãn ba bước, cột $n$, vế chi phí của dòng kết). Vòng 2: dòng kết so hai cấu hình và giá bằng hàng. **Mục tiêu:** 2.

#### `lec06-s07-03` — Bài tập: ngưỡng một nửa so với xấp xỉ

- **Mạch / bước:** 7, đề Bài tập 06.16.
- **Nguồn:** `exercises.md` Bài tập 06.16; MMDS Bài 3.4.2, §3.4.4, tr.96.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 06.16; MMDS Bài 3.4.2, tr.96):** ba cấu hình của Bài tập 06.15: tính ngưỡng một nửa $s_{1/2}$, nghiệm của $1-(1-s^r)^b=1/2$, rồi so với $(1/b)^{1/r}$."
  - "**Nhắc lại:** $s_{1/2}$ là chỗ đường xác suất cắt mức một nửa; đọc trên hình rồi tính chính xác."
  - "$(1/b)^{1/r}$ là chỗ $s^r=1/b$: trung bình một dải trùng."
- **Hình:** `ba-duong-de-slide.svg` (H-R1b, vòng 2, cùng khung với H-R2). Trục «$s$» từ 0 đến 1, trục «$P$»; ba đường vẽ theo công thức với bước dày, «(10,3)» nét liền, «(20,6)» nét đứt, «(50,5)» nét chấm; 27 chấm của bảng `s07-02` đặt lên trên; đường ngang mảnh «mức 1/2»; đoạn $(50,5)$ từ $0{,}3$ đến $0{,}6$ viền đậm, nhãn «dốc nhất». Không có chấm $s_{1/2}$: đó là lời giải. Phần tô: đoạn «dốc nhất».
- **Ghi chú diễn giả:** dùng NGƯỠNG-MỘT-NỬA (Thuật toán 06.13) và Mệnh đề 06.12(b), (c). Bài có dấu (!) trong sách. Nguồn: `exercises.md`, Bài tập 06.16; MMDS Bài 3.4.2.
- **Quyết định:** sửa (vòng 1: dòng "Nhắc lại:"). Vòng 2: thêm H-R1b. Vòng 3: nghĩa của xấp xỉ. **Mục tiêu:** 3.

#### `lec06-s07-04` — Bài tập: ngưỡng một nửa so với xấp xỉ

- **Mạch / bước:** 7, lời giải Bài tập 06.16.
- **Loại NT30:** so sánh (H-R2; hình thay bảng, bảng ở ghi chú diễn giả).
- **Nguồn:** lời giải Bài tập 06.16.
- **Mặt trang:**
  - "**Lời giải:** NGƯỠNG-MỘT-NỬA, $(10,3)$:"
  - công thức hiển thị: $(1-s^r)^{10}=\tfrac12\ \Rightarrow\ s^r=1-2^{-1/10}\approx0{,}0670\ \Rightarrow\ s_{1/2}=0{,}0670^{1/3}\approx0{,}4061$
  - "Tại xấp xỉ, $s^r=1/b$:"
  - công thức hiển thị: $P=1-\bigl(1-\tfrac1b\bigr)^b>1-e^{-1}\approx0{,}63,\qquad 1-x<e^{-x}$
  - "$P$ tăng theo $s$: xấp xỉ nằm bên phải $s_{1/2}$."
  - "Chọn theo xấp xỉ: ngưỡng thật thấp hơn $t$; CHỌN-SỐ-DẢI dùng NGƯỠNG-MỘT-NỬA."
- **Hình:** `nguong-mot-nua-bai-tap-slide.svg` (H-R2, gộp ba đường của H-R1). Trục «$s$» từ 0 đến 1, trục «$P$»; ba đường «(10,3)» nét liền, «(20,6)» nét đứt, «(50,5)» nét chấm, qua 27 giá trị của `s07-02`; đường ngang mảnh «mức 1/2». Trên mỗi đường: chấm đặc «$s_{1/2}$» trên mức một nửa tại $0{,}4061$, $0{,}5694$, $0{,}4244$; chấm rỗng «xấp xỉ» tại $0{,}4642$, $0{,}6070$, $0{,}4573$, nhãn «$P=0{,}65$», «$0{,}64$», «$0{,}64$»; từ mỗi chấm một vạch đứng mảnh xuống trục $s$; đoạn viền đậm trên trục $s$ giữa hai chân vạch, nhãn «0,058», «0,038», «0,033»; ba đường vẽ theo công thức, không nối gấp khúc 27 chấm; bên phải khung phóng to $s\in[0{,}38;0{,}48]$ cho bốn chấm của $(10,3)$ và $(50,5)$; vòng 3: ba đoạn không chồng nhau, mỗi cấu hình một ray mảnh dưới trục $s$ cùng kiểu nét với đường của nó, xếp từ trên xuống $(10,3)$, $(20,6)$, $(50,5)$, vạch đứng kéo từ chấm xuống ray của nó, đoạn viền đậm trên ray. Phần tô: ba đoạn trên trục $s$ (vòng 2 sửa hình học: hai chấm ở hai mức $P$ khác nhau nên không nối ngang được).
- **Ghi chú diễn giả:** $(1-s^r)^{10}=1/2$ cho $s^r=1-2^{-1/10}\approx0{,}066967$; kiểm $0{,}406088^3\approx0{,}066967$. Bảng của lời giải: $s_{1/2}$ là $0{,}4061$, $0{,}5694$, $0{,}4244$; xấp xỉ $0{,}4642$, $0{,}6070$, $0{,}4573$; chênh $0{,}0581$, $0{,}0376$, $0{,}0329$; $P$ tại xấp xỉ $0{,}6513$, $0{,}6415$, $0{,}6358$. Tại xấp xỉ mỗi dải trùng với xác suất $1/b$, nên $P=1-(1-1/b)^b>1-1/e\approx0{,}632$ với mọi $b$; cột cuối không phụ thuộc $r$ và giảm dần về $0{,}632$. Vì $P$ tăng ngặt theo $s$ (Mệnh đề 06.12(a)), điểm có $P>1/2$ nằm bên phải $s_{1/2}$; đó là Mệnh đề 06.12(c). Dùng xấp xỉ để chọn cấu hình có thể sai như Ví dụ 06.8. Nguồn: `exercises.md`, lời giải Bài tập 06.16.
- **Quyết định:** sửa (vòng 1: phép biến đổi trên mặt trang, lý do thay "như Mệnh đề 06.12", hình H-R2 thay bảng). Vòng 2: tên NGƯỠNG-MỘT-NỬA, bước trung gian, $1-1/e$, dòng lựa chọn; H-R2 sửa hình học. Vòng 3: bước trung gian trong công thức; lý do $1-x<e^{-x}$; dòng lựa chọn; H-R2 mỗi cấu hình một ray. **Mục tiêu:** 3.

#### `lec06-s07-05` — Bài tập: bốn chuỗi phép ghép trên họ MinHash

- **Mạch / bước:** 7, đề Bài tập 06.17.
- **Nguồn:** `exercises.md` Bài tập 06.17; MMDS Bài 3.6.1, §3.6.4, tr.108.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 06.17; MMDS Bài 3.6.1, tr.108):** MinHash trùng với xác suất $p$."
  - "Áp từ trái sang phải; tìm xác suất trùng sau mỗi chuỗi (a)–(d) của hình."
  - "**Lưu ý:** lời giải tính thêm tại $p=0{,}8$ (cặp gần), $p=0{,}4$ (cặp xa)."
- **Hình:** `chuoi-ghep-de-slide.svg` (H-R3, không chứa kết quả). Hàng chú giải: hộp «đồng thời $k$» ghi «$q^k$», hộp «ít nhất một $k$» ghi «$1-(1-q)^k$». Bốn hàng là đề của sách, hình thay danh sách chữ (NT30): (a) «đồng thời 2» → «ít nhất một 3»; (b) «ít nhất một 3» → «đồng thời 2»; (c) «đồng thời 2» → «ít nhất một 2» → «đồng thời 2»; (d) «ít nhất một 2» → «đồng thời 2» → «ít nhất một 2» → «đồng thời 2»; mỗi hàng bắt đầu ở ô «$p$», kết thúc ở ô «?». Phần tô: hai hộp chú giải viền đậm.
- **Ghi chú diễn giả:** mỗi phép áp Mệnh đề 06.24 lên xác suất của phép trước: ghép đồng thời bậc $k$ thay $q$ bằng $q^k$, ghép ít nhất một bậc $k$ thay $q$ bằng $1-(1-q)^k$. Kết quả viết dạng hàm của $p$, kèm xác suất sau từng phép; hai giá trị $0{,}8$, $0{,}4$ là hai mức của Ví dụ 06.13. Nguồn: `exercises.md`, Bài tập 06.17; MMDS Bài 3.6.1.
- **Quyết định:** sửa (vòng 1: "xác suất trùng sau chuỗi ghép", thứ tự áp, dòng "Lưu ý:", hình H-R3). **Mục tiêu:** 4.

#### `lec06-s07-06` — Bài tập: bốn chuỗi phép ghép trên họ MinHash

- **Mạch / bước:** 7, lời giải Bài tập 06.17.
- **Loại NT30:** bảng.
- **Nguồn:** lời giải Bài tập 06.17.
- **Mặt trang:**
  - "**Lời giải:** (b) tại $p=0{,}8$: *ít nhất một* 3 cho $0{,}992$, *đồng thời* 2 cho $0{,}9841$."
  - bảng `Chuỗi | $f(p)$ | số hàm | $0{,}8$ | $0{,}4$ | chênh | sót gần`: (a) phân dải | $1-(1-p^2)^3$ | $6$ | $0{,}9533$ | $0{,}4073$ | $0{,}546$ | $0{,}047$; (b) | $\bigl[1-(1-p)^3\bigr]^2$ | $6$ | $0{,}9841$ | $0{,}6147$ | $0{,}369$ | $0{,}016$; (c) | $\bigl[1-(1-p^2)^2\bigr]^2$ | $8$ | $0{,}7576$ | $0{,}0867$ | $0{,}671$ | $0{,}242$; (d) | $\bigl[1-(1-q^2)^2\bigr]^2$, $q=1-(1-p)^2$ | $16$ | $0{,}9877$ | $0{,}4244$ | $0{,}563$ | $0{,}012$
  - "(c) chênh nhất, sót $24\%$; (d) sót $1\%$, tốn 16 hàm."
- **Ghi chú diễn giả:** chênh của bốn chuỗi: $0{,}546$; $0{,}369$; $0{,}671$; $0{,}563$. Số hàm là tích các bậc: $2\cdot3$, $3\cdot2$, $2\cdot2\cdot2$, $2\cdot2\cdot2\cdot2$. (c) tách xa nhất nhưng hạ cặp gần xuống $0{,}7576$; (d) giữ cặp gần ở $0{,}9877$ và đẩy cặp xa xuống $0{,}4244$ với 16 hàm. Phân dải là chuỗi "đồng thời $r$, ít nhất một $b$". Tại $p=1/2$: (a) $37/64$, (b) $49/64$, cùng sáu hàm, khác thứ tự. Kiểm (b) tại $0{,}8$: $1-0{,}984064=0{,}015936$. Nguồn: `exercises.md`, lời giải Bài tập 06.17.
- **Quyết định:** sửa (vòng 1: nhãn hai phép ghép, cột số hàm, dòng kết nêu lựa chọn; (d) ở ghi chú). Vòng 2: cột chênh, sót gần; dòng kết nói giá. Vòng 3: "(a) phân dải". **Mục tiêu:** 4.

#### `lec06-s07-07` — Bài tập: chữ ký dấu với bốn pháp tuyến

- **Mạch / bước:** 7, đề Bài tập 06.19.
- **Nguồn:** `exercises.md` Bài tập 06.19; MMDS Bài 3.7.2, §3.7.6, tr.113–114.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 06.19; MMDS Bài 3.7.2, tr.113–114):** pháp tuyến $v_1=(1,1,1,-1)$, $v_2=(1,1,-1,1)$, $v_3=(1,-1,1,1)$, $v_4=(-1,1,1,1)$; véc-tơ $x=(2,3,4,5)$, $y=(-2,3,-4,5)$, $z=(2,-3,4,-5)$."
  - "(a) Tính chữ ký dấu của ba véc-tơ theo CHỮ-KÝ-DẤU."
  - "(b) Với mỗi cặp, tính góc ước lượng $\widehat\theta$ theo ƯỚC-LƯỢNG-GÓC và góc thật."
- **Ghi chú diễn giả:** (a) dùng CHỮ-KÝ-DẤU (Thuật toán 06.31), (b) dùng ƯỚC-LƯỢNG-GÓC với $m=4$. Quy ước $\operatorname{sign}(0)=+1$ không cần ở đây: không tích vô hướng nào bằng 0. Nguồn: `exercises.md`, Bài tập 06.19; MMDS Bài 3.7.2.
- **Quyết định:** sửa (vòng 1: tên hai thủ tục và nghĩa của $\widehat\theta$ trong đề, như `exercises.md`). Vòng 2: $\operatorname{sign}(0)=+1$ xuống ghi chú diễn giả. **Mục tiêu:** 5.

#### `lec06-s07-08` — Bài tập: chữ ký dấu với bốn pháp tuyến

- **Mạch / bước:** 7, lời giải Bài tập 06.19.
- **Loại NT30:** bảng và so sánh (H-R5).
- **Nguồn:** lời giải Bài tập 06.19.
- **Mặt trang:**
  - "**Lời giải:** *tích vô hướng*, *lấy dấu*:"
  - bảng `Véc-tơ | $v_1$ | $v_2$ | $v_3$ | $v_4$ | Chữ ký`: $x$ | $4$ | $6$ | $8$ | $10$ | $(+,+,+,+)$; $y$ | $-8$ | $10$ | $-4$ | $6$ | $(-,+,-,+)$; $z$ | $8$ | $-10$ | $4$ | $-6$ | $(+,-,+,-)$
  - "*đếm vị trí khác*: $\kappa=2,2,4$ cho $(x,y)$, $(x,z)$, $(y,z)$; $\widehat\theta=45^\circ\cdot\kappa$."
  - "$m=4$: bậc $45^\circ$; mịn hơn cần thêm pháp tuyến."
- **Hình:** `goc-uoc-luong-slide.svg` (H-R5). Trục góc từ $0^\circ$ đến $180^\circ$, năm vạch đậm nhãn «$\kappa=0$» … «$\kappa=4$»; ba hàng «$(x,y)$», «$(x,z)$», «$(y,z)$»; chấm rỗng «thật» tại $74{,}97^\circ$, $105{,}03^\circ$, $180^\circ$; chấm đặc «ước lượng» tại $90^\circ$, $90^\circ$, $180^\circ$; mũi tên ngắn viền đậm từ góc thật về ước lượng; vòng 2 trên hàng «$(x,y)$» nhãn «$\cos=14/54$» (vòng 3 thay «$7/27$»), trên hàng «$(x,z)$» nhãn «$z=-y$»; vòng 3 cạnh hai mũi tên tô nhãn «lệch $15^\circ$». Phần tô: hai mũi tên lệch $15^\circ$.
- **Ghi chú diễn giả:** $\lVert x\rVert^2=\lVert y\rVert^2=\lVert z\rVert^2=54$; $x\cdot y=14$, nên $\cos=14/54=7/27$ và góc $\approx74{,}97^\circ$; $x\cdot z=-14$ cho $105{,}03^\circ$; $y\cdot z=-54$, nên $z=-y$: chữ ký đảo hết dấu và góc $180^\circ$ khớp đúng. Mỗi vị trí khác dấu với xác suất $\theta/\pi$ khi pháp tuyến đẳng hướng; bốn pháp tuyến $\pm1$ cố định không đẳng hướng, nên Định lý 06.30 không cho bảo đảm, như Tình huống 06.3. Dùng đủ 16 pháp tuyến $\pm1$ với $\operatorname{sign}(0)=+1$, có 6 pháp tuyến tách $x$ và $y$: ước lượng $67{,}5^\circ$, vẫn lệch $7{,}5^\circ$; thêm pháp tuyến chỉ làm mịn khi chúng đẳng hướng. Nguồn: `exercises.md`, lời giải Bài tập 06.19.
- **Quyết định:** sửa (vòng 1: công thức $\widehat\theta$ trên mặt trang, hình H-R5 thay dòng góc thật). Vòng 2: $45^\circ\cdot\kappa$; dòng lựa chọn số pháp tuyến; H-R5 thêm nhãn. Vòng 3: H-R5 «$\cos=14/54$», «lệch $15^\circ$»; ghi chú diễn giả có 16 pháp tuyến. **Mục tiêu:** 5.

#### `lec06-s07-09` — Bài tập: chiếu lên ba trục

- **Mạch / bước:** 7, đề Bài tập 06.20.
- **Nguồn:** `exercises.md` Bài tập 06.20; MMDS Bài 3.7.5(a–c), §3.7.6, tr.114.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 06.20; MMDS Bài 3.7.5(a–c), tr.114):** $w_1=(1,2,3)$, $w_2=(0,2,4)$, $w_3=(4,3,2)$; chiếu lên ba trục, biên cố định."
  - "Tọa độ thứ $i$ bằng $\xi$: thùng $\lfloor\xi/a\rfloor$ của trục $i$."
  - "Cặp là ứng viên khi cùng thùng ở ít nhất một trục."
  - "(a) Gán thùng với $a=1$; (b) với $a=2$; (c) tìm cặp ứng viên ở hai trường hợp."
- **Ghi chú diễn giả:** cùng ba điểm với Ví dụ 06.16; đây là ghép ít nhất một ba hàm, $r=1$. Chỉ so thùng trong cùng một trục; số hiệu trục là một phần của khóa. Nguồn: `exercises.md`, Bài tập 06.20; MMDS Bài 3.7.5.
- **Quyết định:** sửa (vòng 1: nghĩa của $\xi$). **Mục tiêu:** 6.

#### `lec06-s07-10` — Bài tập: chiếu lên ba trục

- **Mạch / bước:** 7, lời giải Bài tập 06.20.
- **Loại NT30:** bảng và so sánh (H-R6).
- **Nguồn:** lời giải Bài tập 06.20.
- **Mặt trang:**
  - "**Lời giải:** TẠO-ỨNG-VIÊN-THEO-HỌ, $r=1$, $b=3$; *lập khóa*:"
  - bảng `Điểm | $a=1$ | $a=2$`: $w_1$ | $(1,2,3)$ | $(0,1,1)$; $w_2$ | $(0,2,4)$ | $(0,1,2)$; $w_3$ | $(4,3,2)$ | $(2,1,1)$
  - "*phát cặp*, $a=1$: $(1,2)$, cách $\sqrt2$."
  - "$a=2$: cả ba; $(2,3)$ cách $\sqrt{21}$."
  - "$a$ cỡ cặp gần; gấp đôi nhận cặp xa nhất."
- **Hình:** `ba-truc-hai-thung-slide.svg` (H-R6). Ba trục ngang «trục 1», «trục 2», «trục 3», vạch 0 đến 5; biên $a=1$ vạch mảnh tại mọi số nguyên, biên $a=2$ vạch đậm tại 0, 2, 4; chấm «1», «2», «3» tại tọa độ (trục 1: 1, 0, 4; trục 2: 2, 2, 3, hai chấm trùng đặt lệch; trục 3: 3, 4, 2); khung viền đậm quanh nhóm chung thùng khi $a=2$ ({1,2} ở trục 1; {1,2,3} ở trục 2; {1,3} ở trục 3), khung viền đứt quanh {1,2} của $a=1$ ở trục 2. Phần tô: khung {1,2,3} ở trục 2.
- **Ghi chú diễn giả:** các bước *lập khóa*, *chèn thùng*, *phát cặp* của TẠO-ỨNG-VIÊN-THEO-HỌ, mỗi nhóm một hàm. Khoảng cách: $\lVert w_1-w_2\rVert=\sqrt2\approx1{,}41$, $\lVert w_1-w_3\rVert=\sqrt{11}\approx3{,}32$, $\lVert w_2-w_3\rVert=\sqrt{21}\approx4{,}58$. $a=1$ chỉ giữ cặp gần nhất; $a=2$ nhận cả cặp xa nhất. Ở trục 1 với $a=1$, biên cố định tại 1 tách $w_1$, $w_2$ như Ví dụ 06.16. Hàm cố định nên không có xác suất nào được bảo đảm; độ dịch ngẫu nhiên của Định nghĩa 06.32 sửa điều này. Nguồn: `exercises.md`, lời giải Bài tập 06.20.
- **Quyết định:** sửa (vòng 1: mở bằng "Lời giải:", gọi tên thủ tục, khoảng cách, hình H-R6). Vòng 2: nhãn bước; dòng chọn $a$. **Mục tiêu:** 6.

#### `lec06-s07-11` — Bài tập: vân tay với 2 048 hàm

- **Mạch / bước:** 7, đề Bài tập 06.28.
- **Nguồn:** `exercises.md` Bài tập 06.28; MMDS Bài 3.8.2, §3.8.7, tr.121.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 06.28; MMDS Bài 3.8.2, tr.121):**"
  - "**Mô hình:** ô có điểm: $0{,}2$; cùng ngón giữ điểm: $0{,}8$."
  - "Một hàm chọn ba ô; ảnh vào thùng khi có điểm ở cả ba ô."
  - "(a) Ít nhất một $2\,048$ hàm: ứng viên khác ngón, sót cùng ngón."
  - "(b) Đồng thời hai nhóm, mỗi nhóm ít nhất một $1\,024$ hàm."
- **Hình:** `luoi-van-tay-slide.svg` (H-R7, bản trang chiếu của `phep-thu-van-tay.svg` trong ghi chú, cùng dữ liệu, NT25). Lưới 6×6 ô, ba ô viền đậm nhãn «ba ô»; ảnh A có chấm ở đủ ba ô, nhãn «vào thùng»; ảnh B thiếu một ô, nhãn «không vào»; chú thích «điểm đặc trưng», «mỗi ô: 0,2», «giữ mỗi điểm: 0,8» (vòng 3 thay «cùng ngón: 0,8»); vòng 3 thêm ảnh A′ cùng ngón với A, giữ chấm ở cả ba ô, nhãn «giữ cả ba». Phần tô: ba ô của hàm.
- **Ghi chú diễn giả:** đề dùng các giả thiết độc lập của Tình huống 06.2. Một hàm đưa hai ảnh khác ngón vào thùng chung với xác suất $p_F=(0{,}2^3)^2$, hai ảnh cùng ngón với $p_T=0{,}2^3\cdot0{,}8^3$; dùng Mệnh đề 06.24. Hai cách dùng cùng $2\,048$ hàm. Nguồn: `exercises.md`, Bài tập 06.28; MMDS Bài 3.8.2.
- **Quyết định:** sửa (vòng 1: dòng "Mô hình:", điều kiện vào thùng, hai câu hỏi viết lại theo `exercises.md`, hình H-R7). Vòng 3: H-R7 thêm ảnh A′. **Mục tiêu:** 4.

#### `lec06-s07-12` — Bài tập: vân tay với 2 048 hàm

- **Mạch / bước:** 7, lời giải Bài tập 06.28.
- **Loại NT30:** bảng.
- **Nguồn:** lời giải Bài tập 06.28.
- **Mặt trang:**
  - "**Lời giải:** một hàm, $p_F$ khác ngón, $p_T$ cùng ngón:"
  - công thức hiển thị: $p_F=(0{,}2^3)^2=0{,}000064,\qquad p_T=0{,}2^3\cdot0{,}8^3=0{,}004096$
  - bảng `Cách ghép | Ứng viên khác ngón | Sót cùng ngón`: ít nhất một $1\,024$ | $1-(1-p_F)^{1024}\approx0{,}0634$ | $(1-p_T)^{1024}\approx0{,}01495$; ít nhất một $2\,048$ | $1-(1-p_F)^{2048}\approx0{,}1228$ | $(1-p_T)^{2048}\approx0{,}000224$; hai lần $1\,024$, giao | $0{,}0634^2\approx0{,}004024$ | $1-(1-0{,}01495)^2\approx0{,}0297$
  - "**Kết luận:** so đắt: hai nhóm; sót đắt: một nhóm."
- **Ghi chú diễn giả:** $p_F=(0{,}2^3)^2=0{,}000064$, $p_T=0{,}2^3\cdot0{,}8^3=0{,}004096$. Hàng mốc: một nhóm $1\,024$ hàm cho $1-(1-p_F)^{1024}\approx0{,}0634$ và $(1-p_T)^{1024}\approx0{,}01495$. Kiểm $e^{-0{,}131072}\approx0{,}87715$, nên $1-(1-p_F)^{2048}\approx0{,}1228$. Hai nhóm cho ứng viên giả ít hơn khoảng 30 lần ($0{,}122849/0{,}004024\approx30{,}5$); một nhóm $2\,048$ sót ít hơn khoảng 130 lần ($0{,}029680/0{,}000224\approx132$). Giá trị $0{,}000224$ là cận dưới của xác suất sót thật, theo bất đẳng thức Jensen như Tình huống 06.2. Nguồn: `exercises.md`, lời giải Bài tập 06.28.
- **Quyết định:** sửa (vòng 1: hàng mốc, tên phép ghép ở cột đầu, dòng "Kết luận:" nêu lựa chọn). Vòng 2: công thức $p_F$, $p_T$; số $0{,}01495$ thống nhất; cài bằng giao; cùng $2\,048$ hàm. Vòng 3: lời giải nói $p_F$, $p_T$ là gì; hàng "hai lần, giao". **Mục tiêu:** 4.

## 7. Bản đồ mục tiêu (NT34)

Mục tiêu 1–4, 6 đúng nguyên văn ghi chú; mục tiêu 5 rút gọn (mục 13). Cột "Bài tập" ghi bài trong ghi chú trước, bài của `exercises.md` sau dấu chấm phẩy (bảng "Mục tiêu và bài tập" của tệp bài tập). Cột "Trang sinh viên làm" là trang có "Câu hỏi:" hay bài tập kiểm đúng động từ của mục tiêu.

| Mục tiêu | Trang | Trang sinh viên làm | Bài tập |
|---|---|---|---|
| 1. Lập vết phân dải chữ ký và xác minh ứng viên | `s01-06`, `s01-07`, `s01-08`, `s02-02` … `s02-08`, `s02-12` | `s02-06` ▶, `s02-12` | 06.1; 06.24 |
| 2. Tính xác suất, số ứng viên và chi phí | `s02-01`, `s02-09`, `s02-10`, `s02-11`, `s03-07`, `s03-08`, `s03-09`, `s06-01`, `s06-04`, `s06-07`, `s07-02` | `s03-09`, `s06-07` (câu 1), `s07-02` | 06.1, 06.2, 06.4, 06.10; 06.15, 06.30 |
| 3. Chọn số dải và số hàng theo ngưỡng | `s03-01` … `s03-06`, `s03-09`, `s07-04` | `s03-05` ▶, `s07-04` | 06.3; 06.16, 06.30 |
| 4. Tính bộ tham số của họ sau phép ghép | `s04-02` … `s04-13`, `s06-06`, `s06-07`, `s07-06`, `s07-12` | `s04-13`, `s06-06`, `s06-07` (câu 3), `s07-06` | 06.6, 06.7; 06.12, 06.17, 06.28, 06.29 |
| 5. Chứng minh xác suất cùng dấu theo góc | `s05-03` … `s05-07`, `s05-13`, `s07-08` | `s05-05` ("Câu hỏi:" vì sao mỗi cung dài $\theta$), `s05-13` | 06.8; 06.13, 06.19, 06.22, 06.25, 06.31 |
| 6. Chọn họ băm theo độ đo của dữ liệu | `s01-09`, `s01-10`, `s01-11`, `s04-01`, `s05-01`, `s05-02`, `s05-08` … `s05-12`, `s06-03`, `s06-05`, `s06-07`, `s07-10` | `s06-07` (câu 2: giữ góc $\le\pi/6$, loại góc $\ge\pi/2$, chọn họ và bộ tham số), `s06-03` (H22), `s07-10` | 06.5, 06.7, 06.9, 06.10; 06.11, 06.14, 06.18, 06.20, 06.21, 06.26 |

Trang không phục vụ mục tiêu riêng: bìa, "Tiên quyết và quy ước", "Nội dung", "Vấn đề trung tâm" (`s01-05`), trang tiêu đề mạch, "Bài tập về nhà" (`s06-08`), "Tài liệu tham khảo" (khung NT11, NT15, NT-DSFA-10). Phần đọc thêm của ghi chú (khoảng cách chỉnh sửa, 06.37–06.39) không có trang; Bài tập 06.23 thuộc phần đó.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi | Loại | Lời giải trên mặt trang |
|---|---|---|---|---|
| 1 | `s01-07` | giữ cặp theo (A) $\widehat s\ge t$ hay (B) $s\ge t$ | trắc nghiệm; (A) "chữ ký đủ để quyết định" | fragment "Lời giải:": (B); cột "theo $\widehat s$" cho thấy (A) giữ thêm $(1,3)$, $(3,4)$ dù $s<t$ |
| 2 | `s02-06` ▶ | tính $Q$, $K$, $\widehat R$ với $(2,2)$ ($Q$, $K$ định nghĩa trên mặt trang `s02-05`) | một kết quả cụ thể, là bước của ví dụ | fragment 3–5: $Q=1$, $K=1$, $\widehat R=\{(1,4)\}$ |
| 3 | `s03-05` ▶ | dòng 5 dùng xấp xỉ $(1/b)^{1/r}$ thì trả (A) $(4,3)$, (B) $(6,2)$ hay (C) $(3,4)$ | trắc nghiệm; (A) "xấp xỉ cho cùng cấu hình", (C) "đảo vai $b$ và $r$" | cột "lệch xấp xỉ" và "Lời giải:" (B), $s_{1/2}$ thật $0{,}33$; thuật toán trả $(4,3)$ |
| 4 | `s04-07` ▶ | tính $Q$, $K$, $\widehat R$ của bốn véc-tơ bit | một kết quả cụ thể | fragment 2–5: $Q=3$ sau nhóm 1, $Q=4$, $K=4$, *xác minh* $d_H\le1$, $\widehat R=\{(1,3),(1,4)\}$ |
| 5 | `s05-07` ▶ | so $\widehat\theta$ với $38{,}05^\circ$ | một kết quả cụ thể | fragment 4–5: $\kappa=2$, $120^\circ$; ba dấu chỉ cho bốn giá trị |
| 5 | `s05-05` | vì sao mỗi cung khác dấu dài $\theta$ | một bước chứng minh (mục tiêu 5) | "Lời giải:" ngay dưới câu hỏi, đọc được trên H14 |
| 6 | `s06-06` | Bài tập 06.12: $d_J$, xác suất cùng MinHash, xác suất sau ghép, đối chứng $S_1$, $S_3$ | bài tổng hợp từ `exercises.md` | fragment 1–3; tỉ số hai cặp $2{,}4\to4{,}9$ |
| 6 | `s06-01` | tìm cặp giống nhau trong $10^6$ tài liệu, không so mọi cặp | câu hỏi trung tâm | fragment 3 "**Kết luận:**" trên H21 |
| 6 | `s06-07` | ba câu tự kiểm tra (sót của $(10,10)$ tại $s=0{,}9$; họ cho góc $\le\pi/6$ và $\ge\pi/2$; bộ sau ghép của họ $(\pi/6,\pi/2,5/6,1/2)$) | tự kiểm tra | ghi chú diễn giả (NT15, AGENTS.md:167) |

Mỗi mạch nội dung có một ví dụ tính tay (NT23): mạch 1 `s01-07` (bốn tập, sáu Jaccard), mạch 2 `s02-06`, mạch 3 `s03-05`, mạch 4 `s04-07`, mạch 5 `s05-07`. Ngoại lệ: mạch 1 có thêm bảng tính của Ví dụ 06.2 ở `s01-10`, vì mạch 1 mở hai bài toán và NT-DSFA-14 bước 2 cần một ví dụ cho bài toán 2; bảng chỉ ghi kết quả từng đại lượng, các bước ở ghi chú diễn giả. Các ví dụ khác chỉ để lại một dòng kết quả trên mặt trang (năm cột, bốn tập với $(4,1)$, hai thứ tự ghép, $10101$ và $11110$, ba điểm trên trục), số chi tiết ở ghi chú diễn giả. Dòng thay số của công thức trung tâm dùng ví dụ của mạch (bốn tập ở mạch 2, bốn véc-tơ bit ở mạch 4, hai véc-tơ bốn chiều ở mạch 5); $(20,5)$ với $s=0{,}8$ còn ở ghi chú diễn giả và ở trang kho một triệu tài liệu.

## 9. Số đã tính lại

Gói mã: `materials/lec-06/code/check_practice.py` chạy bằng venv chung, kết quả "Mọi phép kiểm của Bài 06 đều đạt." (mọi số của ghi chú, tệp bài tập và ba tình huống). Số bổ sung của storyboard tính lại bằng `scratchpad/lec06/sb-so.py`:

| Số | Trang | Giá trị tính lại |
|---|---|---|
| $P$ của ba cấu hình tại $s=0{,}1..0{,}9$ | `s07-02` | $(10,3)$: $0{,}0100$ … $0{,}9992$; $(20,6)$: $0{,}0000$ ($2{,}0\cdot10^{-5}$) … $0{,}9977$; $(50,5)$: $0{,}0005$ … $1{,}0000$ |
| $s_{1/2}$ và xấp xỉ | `s07-04` | $0{,}4061/0{,}4642$; $0{,}5694/0{,}6070$; $0{,}4244/0{,}4573$ |
| $P_{20,5}(0{,}6)$, $P_{10,10}(0{,}6)$ | `s03-01` | $0{,}80190$, $0{,}05885$ |
| sót $s=0{,}8$, $(20,5)$ | `s02-09`, `s06-01` | $0{,}000356$ |
| $P_{20,5}(0{,}1)$; $\binom{10^6}{2}P$ | `s03-08` | $1{,}9998\cdot10^{-4}$; $9{,}999\cdot10^{7}$ |
| giờ, ngày xác minh | `s03-08` | $10^{13}$ ns $=2{,}78$ giờ; $5\cdot10^{16}$ ns $=578{,}7$ ngày |
| $(20,5)$: $s_{1/2}$, xấp xỉ, $P$ tại xấp xỉ | `s03-02` | $0{,}50870$, $0{,}54928$, $0{,}64151$ |
| $P_{4,3}(0{,}3)$, $P_{4,3}(0{,}8)$ | `s03-05` (ghi chú diễn giả) | $0{,}10370$, $0{,}94329$ |
| bốn chuỗi ghép tại $0{,}8$ / $0{,}4$ | `s07-06` | $0{,}9533/0{,}4073$; $0{,}9841/0{,}6147$; $0{,}7576/0{,}0867$; $0{,}9877/0{,}4244$ |
| vân tay (Bài tập 06.28) | `s07-12` | $p_F=6{,}4\cdot10^{-5}$, $p_T=0{,}004096$; $1-(1-p_F)^{1024}=0{,}063437$, $(1-p_T)^{1024}=0{,}014952$; $0{,}004024$, $1-(1-0{,}014952)^2=0{,}029680\approx0{,}0297$ (với $0{,}015$ làm tròn trước: $0{,}029775\approx0{,}0298$); $0{,}122849$, $0{,}000224$ |
| Bài tập 06.12 | `s06-06` | $d_J=2/5$; $3/5$; $9/25$; $1-(16/25)^2=369/625=0{,}5904$; đối chứng $S_1$, $S_3$: $d_J=3/4$, $1/4$, $1/16$, $1-(15/16)^2=31/256\approx0{,}121$; tỉ số $(3/5)/(1/4)=2{,}4$, $0{,}5904/0{,}1211=4{,}9$ |
| bốn tập, $(2,2)$, cặp $(1,4)$ | `s02-01`, `s02-09`, `s02-10` | $(2/3)^2=4/9$; $(5/9)^2=25/81$; $56/81\approx0{,}691$; $(1/4)^2=1/16$; tỉ số $8/3\to64/9$ |
| góc của hai véc-tơ bốn chiều | `s05-04` | $\arccos(40/\sqrt{2580})=0{,}66406$ rad $=38{,}05^\circ$; $\theta/\pi=0{,}21136$; $1-\theta/\pi=0{,}78864$ |
| góc thật của $x$, $y$ (Bài tập 06.19) | `s07-08` | $\arccos(14/54)=74{,}974^\circ$ |
| tích vô hướng ba pháp tuyến | `s05-07` | $x$: $10$, $2$, $-4$; $y$: $4$, $-2$, $4$ (tính tay, khớp Ví dụ 06.15) |
| bốn véc-tơ bit | `s04-07` | khóa, $Q=4$, $K=4$, $d_H$ $3,1,2,1$ (tính tay, khớp Ví dụ 06.12) |
| bốn tập, $(4,1)$ | `s02-12` | thùng, $Q=8$, $K=4$ (tính tay, khớp Bài tập 06.1) |
| $\widehat s$ của sáu cặp | `s01-07` | $0$, $1/2$, $1$, $0$, $0$, $1/2$ (tính tay từ $\mathrm{SIG}$) |
| $s^r$, $r=1..5$ | `s02-01` (H26) | $0{,}8$: $0{,}8$; $0{,}64$; $0{,}512$; $0{,}4096$; $0{,}32768$; $0{,}3$: $0{,}3$; $0{,}09$; $0{,}027$; $0{,}0081$; $0{,}00243$; tỉ số tại $r=5$: $134{,}8$ |
| $(20,5)$ ba bước | `s02-10` (H5) | $s=0{,}8$: $0{,}32768$, $0{,}000356$, $0{,}999644$; $s=0{,}3$: $0{,}00243$, $0{,}95247$, $0{,}04753$ |
| CHỌN-SỐ-DẢI$(100;0{,}8)$ | `s03-05`, `s03-09` | $(10,10)$, sai lệch $0{,}0369$ |
| $P$ tại xấp xỉ | `s07-04` | $0{,}6513$; $0{,}6415$; $0{,}6358$, đều $>1-1/e\approx0{,}632$ |
| bốn véc-tơ bit, $(2,2)$ | `s04-10` | $0{,}8\to0{,}64\to0{,}8704$; $0{,}4\to0{,}16\to0{,}2944$ |
| khoảng cách hai thứ tự | `s04-12` | $0{,}8785-0{,}0985=0{,}78$; $0{,}9936-0{,}5740=0{,}42$ |
| họ góc | `s05-04` | $(\pi/6,\pi/2)$: $1-1/6=5/6$, $1-1/2=1/2$ |
| cặp $(\pm0{,}25,0)$, $a=1$ | `s05-08`, `s05-09` | cách $0{,}5=a/2$; biên tại 0: xác suất 0; $\delta=0{,}5$: thùng $0$, $0$; $\delta=0{,}1$: thùng $-1$, $0$; tách $\ell/a=0{,}5$ |
| $\varphi$ đều trên $[0,\pi/2]$ | `s05-11` | $(\pi/2-\pi/3)/(\pi/2)=1/3$ |
| bốn pháp tuyến (Bài tập 06.19) | `s07-08` | $\kappa=2,2,4$; $\widehat\theta=90^\circ$, $90^\circ$, $180^\circ$; góc thật $74{,}974^\circ$, $105{,}026^\circ$, $180^\circ$ |
| ba trục (Bài tập 06.20) | `s07-10` | khoảng cách $\sqrt2$, $\sqrt{11}$, $\sqrt{21}$ |
| vòng 2: NGƯỠNG-MỘT-NỬA $(10,3)$ | `s07-04` | $1-2^{-1/10}=0{,}066967$; căn bậc 3: $0{,}40609$ |
| vòng 2: chênh, sót gần của bốn chuỗi | `s07-06` | $0{,}546$, $0{,}047$; $0{,}369$, $0{,}016$; $0{,}671$, $0{,}242$; $0{,}563$, $0{,}012$ |
| vòng 2: $(4,1)$ so với $(2,2)$ | `s02-12` | $\mathcal C$ từ $\{(1,4)\}$ thành bốn cặp: thêm $(1,3)$, $(2,4)$, $(3,4)$ |
| vòng 2: $(20,5)$ tại $0{,}8$ và $0{,}3$ | `s02-10` | $0{,}99964$, $0{,}04753$ |
| vòng 2: chọn số dải, ba ứng viên | `s03-05` | $(4,3)$: $s_{1/2}=0{,}5419$, xấp xỉ $0{,}6300$; $(6,2)$: $0{,}3303$, $0{,}4082$; $(3,4)$: $0{,}6739$, $0{,}7598$ |
| vòng 2: khoảng cách sau ghép | `s04-10`, `s04-13` | $0{,}8704-0{,}2944=0{,}576\approx0{,}58$; $0{,}7399-0{,}2944=0{,}4455$ |
| vòng 2: cặp $(\pm0{,}25,0)$, Bổ đề | `s05-10` | $\delta<0{,}25$: thùng $-1$, $0$; $0{,}25\le\delta<0{,}75$: $0$, $0$; $\delta\ge0{,}75$: $0$, $1$; chung thùng $0{,}5$ |
| vòng 2: quạt 12 đường (H13) | `s05-03` | $30^\circ/180^\circ=2/12$, $135^\circ/180^\circ=9/12$ |
| vòng 2: góc thật $(x,y)$ | `s07-08` (H-R5) | $\cos=14/54=7/27$, $74{,}974^\circ$ |

## 10. Ngân sách và mật độ

Số đo của bộ đếm `scratchpad/lec06/chk-sb-dem-06.py` (mô phỏng quy tắc NT17 của `deck_lint.py` trên chữ trong ngoặc kép và bảng của trường "Mặt trang"; không đếm tiêu đề, công thức hiển thị, `<pre>`; "H": trang có hình, trần 30). Bìa và trang tiêu đề mạch không đếm. Nhãn hình kiểm riêng bằng `scratchpad/lec06/chk-nhan-06.py`: 343 nhãn (mục 5 và mục 6), không nhãn nào dài hơn 5 âm tiết. Các dòng của mặt trang kiểm thêm bằng `scratchpad/lec06/chk-sb-dong-06.py` (LINE20, PARA2, INLINEREL, TITLE16, CELL6): không cảnh báo. Độ dài dòng listing đo bằng ký tự: cột của listing hai cột ≤ 40, listing một cột ≤ 63.

| Mạch | Trang: số đo / trần của công cụ |
|---|---|
| 1 | `s01-02` 38/40; `s01-03` 54/60; `s01-04` 51/60; `s01-05` 29/30 H; `s01-06` 26/30 H; `s01-07` 40/40; `s01-08` 40/40; `s01-09` 27/30 H; `s01-10` 28/30 H; `s01-11` 40/40 |
| 2 | `s02-01` 30/30 H; `s02-02` 30/30 H; `s02-03` 25/30 H; `s02-04` 37/40; `s02-05` 23/40; `s02-06` 29/30 H; `s02-07` 40/40; `s02-08` 50/50; `s02-09` 38/40; `s02-10` 29/30 H; `s02-11` 40/40; `s02-12` 30/40 |
| 3 | `s03-01` 29/30 H; `s03-02` 40/40; `s03-03` 47/50; `s03-04` 27/40; `s03-05` 37/40; `s03-06` 38/40; `s03-07` 30/40; `s03-08` 30/30 H; `s03-09` 30/40 |
| 4 | `s04-01` 55/60; `s04-02` 30/40; `s04-03` 29/30 H; `s04-04` 39/40; `s04-05` 30/30 H; `s04-06` 27/40; `s04-07` 30/30 H; `s04-08` 30/40; `s04-09` 50/50; `s04-10` 40/40; `s04-11` 39/40; `s04-12` 27/30 H; `s04-13` 39/40 |
| 5 | `s05-01` 30/30 H; `s05-02` 38/40; `s05-03` 27/30 H; `s05-04` 39/40; `s05-05` 30/30 H; `s05-06` 30/40; `s05-07` 29/40; `s05-08` 29/30 H; `s05-09` 30/30 H; `s05-10` 30/40; `s05-11` 29/30 H; `s05-12` 60/60; `s05-13` 25/40 |
| 6 | `s06-01` 28/30 H; `s06-02` 59/60; `s06-03` 60/60 H; `s06-04` 60/60; `s06-05` 56/60; `s06-06` 29/40; `s06-07` 40/40; `s06-08` 14/60; `s06-09` 60/60 |
| 7 | `s07-01` 43/60; `s07-02` 28/40; `s07-03` 56/60 H; `s07-04` 30/30 H; `s07-05` 43/60 H; `s07-06` 39/40; `s07-07` 43/60; `s07-08` 29/30 H; `s07-09` 59/60; `s07-10` 30/30 H; `s07-11` 60/60 H; `s07-12` 38/40 |

Kết quả đo (sau vòng 3, bản chốt):

- phần giảng 72 trang (66 trang đếm), trung vị **30**; 36 trang ≤ 30; lớn nhất 60 (trang có trần 60);
- recitation 13 trang (12 trang đếm), trung vị 41; cả deck trung vị **30** (40 trên 78 trang ≤ 30, tối thiểu cần có); 29 trang có hình, trung vị 29;
- **0 trang vượt trần** của công cụ; hai trang tính đúng (`s02-08`, `s04-09`) vượt 40 của `deck_lint.py` (mục 11);
- trung vị đúng bằng 30, không còn dư: người viết deck đo lại bằng `deck_lint.py`; trang nào làm trung vị vượt 30 hay vượt trần thì chuyển một dòng sang ghi chú diễn giả hay vào hình, không thêm chữ vào trang ≤ 30;
- 47 trang còn cách trần ≤ 2 (danh sách in bởi bộ đếm);
- thời lượng: phần giảng 120 phút, recitation 60 phút (mục 1).

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| `SYLL40` | `s02-08`, `s04-09` (≤ 50) | trang "Tính đúng:" không hình, trần 50 theo NT-DSFA-16 c; `deck_lint.py` chỉ biết trần 40 (điều phối viên duyệt 2026-12-23) |
| `STRUCT` | `s02-06`, `s04-07`, `s06-01` | hình chồng lớp với lớp `-run-k.svg` `aria-hidden` và `alt=""`, nếu công cụ đọc ảnh lớp là ảnh thiếu `alt` |
| `STRANDFIG` | không dự kiến | mọi mạch nội dung có ≥ 2 hình; Tổng kết có H21, H22; recitation có năm hình |
| `NOTECOPY` | `s01-03` | năm mục tiêu chép nguyên văn ghi chú (NT34 yêu cầu trùng); mục tiêu 5 rút gọn |
| `NOTECOPY` | tiêu đề mạch 2–5, `s04-03`, `s07-02` | tên mạch trùng tên mục của ghi chú (NT2, NT10); định nghĩa họ nhạy cảm giữ nguyên văn; dòng ba bước của `s07-02` gồm nhãn bước và số, trùng lời giải mẫu (GC29) |
| `INLINEREL` | không dự kiến | các chuỗi quan hệ đã tách (`$Q=1$, $K=1$`; `$(b,r)=(2,2)$`; `$1-(5/9)^2=56/81$` không kèm `\approx`) |

## 12. Chỗ lệch kế hoạch

So với `outline.md`:

1. **Số trang:** 11, 13, 10, 14, 14, 10 (72) thay vì 9, 15, 10, 13, 15, 6 (68); recitation 13 như dàn ý. Mạch 1 thêm hai trang ứng dụng (một cho mỗi bài toán, bước 3 của NT-DSFA-14). Mạch 2 bớt hai trang: tính chất và năm cột gộp thành hai trang, hệ quả 06.9 nằm trên trang định lý. Mạch 4 thêm trang cài đặt (NT-DSFA-16 e). Mạch 5 bớt một trang: $x$ và $2x$ gộp vào trang dẫn của họ chiếu. Tổng kết thêm bốn trang theo bài học Bài 05 và cổng storyboard (bất biến và chi phí; giả thiết không được bỏ; bài tổng hợp 06.12; bài tập về nhà dạng bảng, chuyển từ recitation). Recitation tách 06.15 và 06.16 thành bốn trang đề, lời giải.
2. **Chữ ký 256 thành phần** theo ghi chú (dàn ý ghi 250); câu hỏi trắc nghiệm của mạch 1 trong dàn ý ("chữ ký 250 thành phần giải quyết điều gì") đổi thành câu hỏi về quyết định cuối trên bốn tập đặc trưng, vì mạch 1 có ví dụ tính tay là bốn tập.
3. **Ví dụ chạy tay của mạch 4** là Ví dụ 06.12 (bốn véc-tơ bit) theo ghi chú công bố; dàn ý ghi ví dụ 16 hàm, nay là Ví dụ 06.13 (`s04-12`, chỉ dòng kết quả). Câu hỏi trắc nghiệm AND4-OR4 của dàn ý thành dòng kết quả của `s04-12` và lời giải $(0{,}8785;0{,}0985)$.
4. **Câu hỏi mạch 5:** góc ước lượng $120^\circ$ so với $38{,}05^\circ$, như dàn ý; đặt trên trang ▶.
5. **Ký hiệu** $T_J$ (thời gian một lần tính Jaccard) theo ghi chú, dàn ý viết $T$.
6. **Tên mạch 1** trên trang "Nội dung" là "Hai bài toán tìm cặp gần" (tên mục 1 của ghi chú); mạch 1 không có trang tiêu đề (bìa là điểm vào).
7. **Tên mạch 4, 5** theo tên mục 4, 5 của ghi chú công bố ("Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép"; "Họ hàm băm cho khoảng cách Hamming, góc và Euclid").
8. **Hình:** 28 hình mới `*-slide.svg` (mục 5) thay cho việc dùng lại 13 tệp H1–H11 của dàn ý; các tệp cũ giữ cho ghi chú. Bỏ hình `chuan-vector.svg`, `ho-bam-theo-do-do.svg`, `quy-trinh-cap.svg`: nội dung thành bảng (`s04-01`) và cây chọn họ H22 (`s06-03`); H1 chỉ vẽ bài toán.
9. **Cascade 256 hàm** (Nhận xét 06.25) và Ví dụ 06.9 chi tiết chuyển vào ghi chú diễn giả, như dàn ý cho phép khi vượt 72 trang; Ví dụ 06.9 còn một dòng kết quả trên `s03-07`.
10. **Bảng bốn độ đo** theo dàn ý (`Độ đo | Công thức | Ví dụ | Miền`, tiêu đề "So sánh …", trần 60).
11. **Bài tổng hợp của Tổng kết** là Bài tập 06.12 (dàn ý và bản trước: Tình huống 06.2, truy vấn vân tay); vân tay chỉ còn ở ứng dụng `s01-11` và recitation 06.28.
12. **Thứ tự trang mạch 4:** bộ tham số sau ghép (`s04-10`), chi phí (`s04-11`), hai thứ tự ghép (`s04-12`), bài tập (`s04-13`): vòng đánh giá liền nhau, rồi so sánh cải tiến, theo NT-DSFA-14.
13. **Thứ tự cấu hình** viết $(b,r)$ khắp deck, kể cả bảng recitation ($(10,3)$, $(20,6)$, $(50,5)$); đề 06.15 ghi rõ "$r=3$, $b=10$" như sách.

## 13. Đề xuất sửa ghi chú

Không thấy lỗi lập luận trong ghi chú (gói kiểm đạt, các số của storyboard tính lại khớp). Đề xuất cho tác giả, không chặn deck:

1. Mục tiêu 5 của ghi chú "Chứng minh xác suất cùng dấu theo góc giữa hai véc-tơ" dài 13 âm tiết, vượt 12 của NT34 (điều phối viên, 2026-12-23: không phải ngoại lệ). Deck dùng "Chứng minh xác suất cùng dấu theo góc" (9 âm tiết); đề xuất sửa ghi chú cho khớp.
2. Thuật ngữ "băm nhạy cảm cục bộ" (Bài 06) và "băm theo tính cục bộ" (Bài 01) chưa thống nhất (câu hỏi Q1 của dàn ý); deck dùng tên của ghi chú Bài 06.
3. Tình huống 06.2 (ghi chú dòng 1544): "$1-(1-0{,}0150)^2\approx0{,}0297$" cho $0{,}029775\approx0{,}0298$ khi tính đúng biểu thức đã viết; giá trị đúng $0{,}029680\approx0{,}0297$ cần viết $1-(1-0{,}01495)^2$. Deck (`s07-12`) viết $1-(1-0{,}01495)^2\approx0{,}0297$.
4. Thuật toán 06.13 (ghi chú dòng 633): "nếu $r$ không chia hết $n$" đọc được theo hai chiều; đề xuất "nếu $r$ không là ước của $n$" như listing `s03-04`.
5. Mục tiêu 5 không có bài tập nào kiểm động từ "chứng minh" (`exercises.md`, bảng mục tiêu); đề xuất thêm một câu tự kiểm tra có lời giải đòi một bước chứng minh Định lý 06.30 (vì sao hai cung khác dấu cho $\theta/\pi$). Deck đặt câu hỏi đó ở `s05-05`.
6. **Ví dụ 06.16 (ghi chú §5.3):** ba điểm $w_1$, $w_2$, $w_3$ minh họa "biên cố định tách cặp gần" bằng cặp cách $\sqrt2$ với đoạn dài 1, nhưng $\sqrt2>a/2=0{,}5$, nên đó không phải cặp gần của Định lý 06.34 (nhận xét mạch 5 vòng 1, mức nghiêm trọng). Deck `s05-08` dùng cặp $(\pm\varepsilon,0)$ của chính ghi chú (đoạn sau Định lý 06.34) với $\varepsilon=0{,}25$, $a=1$. Đề xuất sửa ví dụ của ghi chú theo cặp này.
7. **Mã giả RÚT-HÀM-CHIẾU:** nhận xét mạch 5 đề xuất listing cho họ chiếu có dịch; ghi chú chưa có khối thuật toán này, nên deck chưa thêm (NT3). Đề xuất tác giả quyết định có thêm khối vào §5.3 không.
8. **LẬP-THÙNG, XÁC-MINH dùng chung cho hai bài toán** (nhận xét toàn bài vòng 3): đề xuất LẬP-THÙNG nhận hàm khóa và XÁC-MINH nhận điều kiện giữ, để Thuật toán 06.23 gọi lại đúng hai thủ tục của Thuật toán 06.6; hiện listing `s04-06` viết lại vòng lập thùng.
9. **Câu "sót đắt" ở §3.2 (dòng 652):** thêm vế "$s_{1/2}\le t$ chỉ bảo đảm $P(t)\ge1/2$"; với $n=100$, $t=0{,}8$ biến thể vẫn trả $(10,10)$, sót $0{,}32$ (deck `s03-06`, `s03-09` nói đúng điều này).
10. **Bước xác minh của Spark `BucketedRandomProjectionLSH` (§1.2):** một câu về cách thư viện tính khoảng cách và lọc ngưỡng, để ô "—" ở `s01-11` có nội dung.
11. **Ví dụ "một hàng: 3 lần Jaccard thay 6" (cuối §1):** deck `s01-07` suy số này từ hai hàng chữ ký của Ví dụ 06.1; đề xuất thêm một câu vào ghi chú (P1).

## 14. Điểm chờ điều phối viên

1. Ngoại lệ `SYLL40` (trang "Tính đúng:" 47/50, 46/50) đã duyệt (2026-12-23); mục tiêu 5 rút về 9 âm tiết, không còn `OBJ12`.
2. Lớp gốc `course-deck lecture-lsh` như deck cũ (quyết định 2026-12-23). Lớp CSS cho hình chồng lớp của `s02-06`, `s04-07` (kể cả việc mở rộng `handrun-stack`, hiện chỉ định nghĩa dưới lớp gốc của bài khác) do người viết deck đề xuất; storyboard chỉ ghi nhu cầu (mục 2).
3. Trung vị phần giảng và cả deck 30 theo bộ đếm, không còn dư (cả deck đúng 40 trên 78 trang ≤ 30); 47 trang còn cách trần ≤ 2 (mục 10).
4. Hai đề xuất sửa ghi chú mới (mục 13, mục 6–7): Ví dụ 06.16 và RÚT-HÀM-CHIẾU, chờ tác giả.

## 15. Nhật ký

- 2026-12-23: viết lại toàn bộ storyboard theo NT-DSFA-14, NT-DSFA-16, NT1–NT34 từ ghi chú 1342335 và tệp bài tập 48632b9; tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` Edit. Bộ đếm mật độ: 0 trang vượt trần, trung vị phần giảng 30; nhãn hình 94, không nhãn dài hơn 5 âm tiết; bộ kiểm dòng không cảnh báo. Chưa vẽ hình, chưa qua cổng NT và vòng rà Codex.
- 2026-12-23 (sau góp ý điều phối viên): `SYLL40` của `s02-08`, `s04-09` được duyệt; mục tiêu 5 rút thành "Chứng minh xác suất cùng dấu theo góc" (9 âm tiết) ở `s01-03`, mục 7, 11, 13, 14.
- 2026-12-23 (sau cổng storyboard `cong-storyboard.md`, 0/3/16/24): sửa mọi mục, ghi ở "Phản hồi cổng". Phần giảng 72, recitation 13; bộ đếm 0 trang vượt trần, trung vị phần giảng 29; 83 nhãn, không nhãn dài hơn 5 âm tiết; bộ kiểm dòng không cảnh báo.
- 2026-12-23 (sau vòng rà độc lập 1, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong1.md` và phân loại `phan-loai-sb-v1.md`): sửa mạch 6, 7, 1 trước, rồi các chỗ "không rút ra được" ở mạch 2–5; ghi ở "Phản hồi vòng 1" và "Đề xuất vòng 1 chưa làm". Vẫn 72 + 13 trang; 28 hình (11 hình mới); bộ đếm 0 trang vượt trần, trung vị phần giảng và cả deck 30; 343 nhãn, không nhãn dài hơn 5 âm tiết; bộ kiểm dòng không cảnh báo. Lỗi số liệu ở `s05-08` sửa theo cặp $(\pm0{,}25,0)$ của ghi chú.
- 2026-12-23 (sau vòng rà độc lập 2, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong2.md` và phân loại `phan-loai-sb-v2.md`): sửa mạch 6, 1, 3, 4, 7, rồi mạch 2, 5; thêm H-R1b; đồng bộ mục 0–10; ghi ở "Phản hồi vòng 2" và "Đề xuất vòng 2 chưa làm". Phần giảng 72, recitation 13; bộ đếm 0 trang vượt trần, trung vị phần giảng và cả deck 30; 502 nhãn, không nhãn dài hơn 5 âm tiết; listing hai cột ≤ 38 ký tự.
- 2026-12-23 (sau vòng rà độc lập 3, vòng cuối, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`): lượt sửa gọn theo thứ tự mạch 6, 1, 5, rồi 2, 3, 4, 7; sửa lỗi "khác thùng với mọi hướng" và mâu thuẫn "sót đắt" giữa `s03-06`, `s03-09`; hai listing hai cột ≤ 34 ký tự; ghi ở "Phản hồi vòng 3" và "Đề xuất cho tác giả". Phần giảng 72, recitation 13; 0 trang vượt trần, trung vị phần giảng và cả deck 30. **Chốt sau 3 vòng.**

## Phản hồi cổng

Cổng storyboard 2026-12-23 (`scratchpad/lec06/cong-storyboard.md`): 0 chặn bàn giao, 3 nghiêm trọng, 16 trung bình, 24 nhẹ. Mọi mục đã sửa; cột "Xử lý" ghi chỗ sửa.

| Mức độ | Trang | Vấn đề | Xử lý |
|---|---|---|---|
| nghiêm trọng | `s06-06` | trang có hình 54, bài tổng hợp từ Tình huống 06.2, trùng 06.28(b) | thay bằng "Bài tập: khoảng cách Jaccard và phép ghép" (Bài tập 06.12, cặp thứ nhất trên mặt trang, cặp thứ hai ở ghi chú diễn giả), không hình, 33/40; bỏ H19 |
| nghiêm trọng | `s06-04` | "Xấu nhất không hơn so mọi cặp" ngược ghi chú dòng 490 | "Xấu nhất tốn hơn cả so mọi cặp; lợi ích nằm ở kỳ vọng của $Q$, $K$."; ghi chú diễn giả dẫn trường hợp (b) |
| nghiêm trọng | `s02-06`, `s01-06`, `s01-09` | $Q$, $K$, $\mathcal C$ dùng trước định nghĩa | `s01-06` Đầu ra "$\mathcal C$ (tập ứng viên)"; `s02-05` Đầu ra "$Q$: số lượt *phát cặp*, $K=\lvert\mathcal C\rvert$"; mục 3 thêm $Q$, $T_J$, $T_h$, $T_d$ |
| trung bình | `s07-13` | bài tập về nhà ngoài Tổng kết | thành `s06-08` (bảng hai cột "Mục", "Bài tập"; đánh dấu "đã chữa", "trên lớp"), trước "Tài liệu tham khảo"; recitation 13 trang |
| trung bình | `s06-06`, `s07-11`, `s07-12` | bài tổng hợp phải lấy từ `exercises.md`, không trùng recitation | Bài tập 06.12 (mục 0.9, 12.11) |
| trung bình | `s04-10` … `s04-12` | trình tự đánh giá, cải tiến | chi phí thành `s04-11`, hai thứ tự ghép `s04-12` (mục 12.12) |
| trung bình | `s02-11`, `s04-11` | bảng chi phí thiếu cột "Đóng góp", hàng duyệt danh sách | hai bảng bốn cột "Bước", "Số lần", "Mỗi lần", "Đóng góp", thêm hàng "duyệt danh sách" $O(bC)$ |
| trung bình | `s01-07`, `s03-05` | trắc nghiệm hai phương án | thêm (C) "số lớn hơn" và (C) $(3,4)$, quan niệm sai ở ghi chú diễn giả và mục 8 |
| trung bình | `s02-01`, `s03-02`, `s03-07`, `s04-10`, `s05-04` | màu không có biểu diễn thứ hai | dòng thay số tô cùng macro (`\tA`, `\tB`, `\tD`); mục 0.13 |
| trung bình | `s02-01`, `s04-10`, `s05-04`, `s05-10` | nhãn chú giải dài | mỗi nhãn ≤ 6 âm tiết (mục 4.2) |
| trung bình | `s02-01`, `s04-01`, `s05-01` | câu hỏi, câu nối của mạch không trên mặt trang | dòng mở: "Cặp $s=0{,}8$ hay vào, cặp $s=0{,}3$ hiếm vào."; "Phân dải chỉ phục vụ Jaccard; mỗi độ đo khác cần một họ hàm thay vai MinHash."; "Hamming, góc, Euclid: mỗi độ đo một họ nhạy cảm." |
| trung bình | `s02-00` … `s05-00` | công thức trên trang tiêu đề; lead dạng danh sách việc | lead nêu ý cốt lõi bằng lời, khóa không công thức |
| trung bình | `s01-03`, mục 7 | mục tiêu 5, 6 không có trang sinh viên làm | `s05-05` thêm "Câu hỏi:" về $2\theta/2\pi$ có lời giải; `s06-07` câu 2 theo câu ôn của ghi chú (véc-tơ nhúng: chọn họ, bộ tham số); mục 7 thêm cột "Trang sinh viên làm"; đề xuất 13.5 |
| trung bình | `s02-01`, `s02-09`, `s02-10` | thay số không dùng ví dụ của mạch | cặp $(1,4)$, $s=2/3$, $(2,2)$: $4/9$, $25/81$, $56/81$; H5 vẽ lại; $(20,5)$ sang ghi chú diễn giả |
| trung bình | `s02-05`, `s04-06` | cột listing quá rộng | chú thích `▷` sát lệnh, chỉ số `x[c]`, cột ≤ 40 ký tự (mục 4.1) |
| trung bình | mục 2, 14.3 | lớp CSS | lớp gốc `lecture-lsh`; lớp chồng lớp do người viết deck đề xuất (mục 2, 14.2) |
| trung bình | `s06-02`, `s06-03`, `s06-05` | bảng tổng kết thiếu kết quả, tên cột | hàng $s_{1/2}$, $\mathbb E[K]$ ở `s06-02`, họ chọn tọa độ ở `s06-03`; cột "Công thức hoặc thuật toán", "Vì sao đúng" |
| trung bình | toàn deck | trang sát trần, trung vị 30 | 0 vượt trần, trung vị phần giảng 29; các trang được nêu hạ 2–12 đơn vị (mục 10) |
| trung bình | `s04-10`, `s04-13`, `s07-01` … `s07-04` | thứ tự $(r,b)$, $(b,r)$ lẫn | $(b,r)$ khắp deck; đề 06.15 ghi "$r=3$, $b=10$" (mục 12.13) |
| nhẹ | `s05-02` | "$(1,3,0{,}8;0{,}4)$" | "$(1;\,3;\,0{,}8;\,0{,}4)$" |
| nhẹ | `s05-05` | "hai cung dài $\theta$" | "hai cung, mỗi cung $\theta$" |
| nhẹ | `s06-06`, `s07-12` | làm tròn $0{,}0297$ | `s07-12` viết $1-(1-0{,}01495)^2\approx0{,}0297$ (biểu thức và giá trị khớp; viết $1-0{,}985^2$ thì phải là $0{,}0298$); mục 9; đề xuất 13.3 |
| nhẹ | `s03-04` | "không chia hết" | "nếu r không là ước của n"; đề xuất 13.4 |
| nhẹ | `s03-08`, H7 | cận viết như giá trị | "xác minh tới khoảng 2,8 giờ, so với tới 579 ngày"; nhãn «tới 2,8 giờ», «tới 579 ngày» |
| nhẹ | `s06-01` | thiếu cấu trúc và giả thiết | dòng "Phân dải $(20,5)$, hoán vị đều, độc lập: một lượt đọc chữ ký thay $5\cdot10^{11}$ lần so."; số ứng viên giả, sót sang ghi chú diễn giả |
| nhẹ | `s01-05`, H1 | hình vẽ sẵn lời giải | H1 chỉ vẽ bài toán (`bai-toan-kho-slide.svg`) |
| nhẹ | `s01-02` | thiếu "Nhắc lại" cho chỉ mục băm, $\widehat s$ | dòng "$\widehat s$: tỉ lệ hàng trùng; chỉ mục băm gom khóa trùng vào một thùng (bucket)." |
| nhẹ | `s02-01` | $z_c$ trước định nghĩa | mệnh đề nêu bằng lời, công thức không dùng $z$ |
| nhẹ | `s04-01` | $L_q$ chưa định nghĩa | dòng $L_1$, $L_\infty$, $L_q$ sang ghi chú diễn giả |
| nhẹ | `s07-01` | câu tổ chức lớp trong ghi chú diễn giả | chuyển sang trường "Việc của sinh viên" |
| nhẹ | `s07-11`, `s07-09` | đề recitation đổi dữ kiện, thiếu "(a–c)" | dữ kiện của sách (0,2; 0,8; ba ô); "MMDS Bài 3.7.5(a–c)" |
| nhẹ | `s06-08` cũ (nay `s06-09`) | thiếu liên kết "Bài tập", dòng Bài 07; 60/60 | hai liên kết "Ghi chú bài giảng · Bài tập" có `&deck=`, dòng "Bài 07: chỉ mục hàng xóm gần đúng."; 57/60 |
| nhẹ | `s05-06` | thiếu dòng ý tưởng | "Góc ước lượng bằng $\pi$ nhân tỉ lệ vị trí khác dấu."; so sánh với MinHash ở ghi chú diễn giả |
| nhẹ | mục 4.3; `s02-01`, `s04-10` | không phân kết quả chính, phụ; thiếu "Chứng minh." | cột "Loại" ở mục 4.3; dòng "**Chứng minh.**" trên hai trang |
| nhẹ | `s02-07` | "sinh ứng viên giả" | "Bỏ $j$ khỏi khóa: phát cặp ngoài tập ứng viên, $P_{b,r}(s)$ không còn đúng." |
| nhẹ | `s04-06` | chỉ số `x_c` | listing dùng `x[c]`, `x[c′]` theo quy ước mục 2 |
| nhẹ | `s01-08`, `s06-04` | ô mơ hồ; ô "—" | "ứng dụng tự tính", "thư viện tự tính", "Jaccard và tương đồng chỉnh sửa" (6 từ, CELL6); tiêu đề "… trong hệ thống thật"; bất biến CHỮ-KÝ-DẤU "sau lượt $i$, $\sigma_1,\ldots,\sigma_i$ đúng dấu" |
| nhẹ | mục 8, `s01-10` | hai phép tính ở mạch 1 | ghi ngoại lệ ở mục 8 |
| nhẹ | `s05-04` | thay số $\theta=\pi/3$ | hai véc-tơ bốn chiều, $\theta\approx0{,}664$: $1-0{,}211=0{,}789$; $\pi/3$ sang ghi chú diễn giả |
| nhẹ | mục 3 | thiếu trang nhắc lại, $Q$, $T_h$, $T_d$ | cột "Nhắc lại ở", thêm các ký hiệu |
| nhẹ | mục 10, 4.1 | số ghi lệch | bảng mục 10 sinh lại từ bộ đếm; listing 12 và 11 dòng (mục 4.1) |
| nhẹ | `s07-13` | tên tệp mã trên mặt trang | hàng "thực hành": 06.30, 06.31 (gói mã Bài 06) ở `s06-08`, không tên tệp |
| nhẹ | `s07-12` | "một nhóm sót ít hơn" | "Ít nhất một $2\,048$ hàm sót ít hơn khoảng 130 lần." |


## Phản hồi vòng 1

Vòng rà độc lập 1 (Claude CLI, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong1.md`), phân loại của điều phối viên `phan-loai-sb-v1.md`. Thứ tự sửa theo ưu tiên: mạch 6, mạch 7, mạch 1, rồi mọi chỗ "không rút ra được" ở mạch 2–5. Số trang giữ 72 + 13; câu khẳng định của mỗi hình nằm trên mặt trang và được đếm (NT30); mọi nhãn ≤ 5 âm tiết.

| Báo cáo | Chỗ "không rút ra được" hay đề xuất | Đã làm | Trang |
|---|---|---|---|
| mạch 6 | câu hỏi trung tâm không đứng trước bảng | `s06-01` mở bằng hộp câu hỏi, phễu H21 ba lớp, "**Kết luận:**" có điều kiện | `s06-01` |
| mạch 6 | bảng không kể lại được thuật toán, bảo đảm, vì sao đúng | cột "Thuật toán, Ý tưởng, Ví dụ trong bài, Bảo đảm, Vì sao đúng", dải công thức có nhãn $P$, $s_{1/2}$, $\mathbb E[K]$ | `s06-02` |
| mạch 6 | khung họ nhạy cảm không có hình | cây chọn họ H22, ba dòng khung, bảo đảm, lý do | `s06-03` |
| mạch 6 | A1–A8 | bất biến và chi phí bốn cột; cột "Khi bỏ"; bài tổng hợp có bảng bốn đại lượng; câu tự kiểm tra ngắn, câu 3 nêu họ; bảng bài tập về nhà có cột "Đã chữa"; dòng mở và Bài 07 | `s06-04` … `s06-09` |
| mạch 7 | lời giải không có hình hay bảng có nhãn | H-R2 (ba đường, $s_{1/2}$, xấp xỉ), H-R3 (bốn chuỗi), bảng năm cột của bốn chuỗi, H-R5 (năm giá trị $\widehat\theta$), H-R6 (ba trục), H-R7 (lưới vân tay), bảng $p_F$, $p_T$ | `s07-04` … `s07-12` |
| mạch 7 | "Nhắc lại:" và tên thủ tục | dòng nhắc lại có công thức nhãn; tên thủ tục trong lời giải | `s07-01`, `s07-03`, `s07-07`, `s07-10` |
| mạch 1 | bài toán, ví dụ, ứng dụng không kể lại được | luận đề ngắn; $\mathrm{SIM}$ trong công thức; H1 hai kho; H23 ba vùng cặp; bảng $s$, $\widehat s$ và trắc nghiệm (A)/(B)/(C); bảng ứng dụng "Hệ thống, Tạo ứng viên, Xác minh"; H24 trục ba vùng; H25 ba điểm | `s01-01` … `s01-11` |
| mạch 2 | vì sao cần một dải | H26 lũy thừa dải, câu "135 lần; còn $1/3$" | `s02-01` |
| mạch 2 | ý tưởng đứng sau định nghĩa | đổi thứ tự: ý tưởng (H3), năm cột (H2), định nghĩa có dòng thay số | `s02-02` … `s02-04` |
| mạch 2 | listing, chạy tay, cài đặt, tính đúng | nhãn bước khớp chạy tay; mỗi điểm cài đặt một số; "$\mathcal C$ là tập"; Kết luận của tính đúng; dòng "Trực quan." có số | `s02-05` … `s02-09` |
| mạch 2 | ý tưởng chứng minh, chi phí | H5 vẽ lại cho $(20,5)$; cột "Bốn tập", tốt nhất, bộ nhớ $O(rC+K)$ | `s02-10`, `s02-11` |
| mạch 3 | hai cấu hình, ngưỡng một nửa | H6 vẽ lại (bậc thang lý tưởng, hai miền, chấm «sót 32%»); ba nhãn công thức; dòng trực quan có số | `s03-01`, `s03-02` |
| mạch 3 | chạy tay không trả lời câu hỏi về thuật toán | cột $(b,r)$ và "tốt nhất"; lời giải nêu lý do | `s03-04` … `s03-06` |
| mạch 3 | kỳ vọng, kho một triệu, bài tập | tiêu đề "Kỳ vọng của phân dải"; bảng sáu cặp có hàng tổng; chuỗi "$P$ tăng"; H7 nhãn «$10^5$ phép/cặp»; dòng "Xác minh đắt / sót đắt" | `s03-07` … `s03-09` |
| mạch 4 | mở mạch không nêu vấn đề | lead nêu vấn đề; hai véc-tơ của mạch 1 trên `s04-01` | `s04-00`, `s04-01` |
| mạch 4 | họ nhạy cảm, MinHash | "Trực quan." nêu cơ chế $\mathrm c$ đứng đầu; H8 thành đồ thị với chấm «cận, không phải giá trị» | `s04-02`, `s04-03` |
| mạch 4 | một hàm quá hẹp; listing; chạy tay | H9 thêm dải «một hàm»; dòng nối lý thuyết–mã; XÁC-MINH một lời gọi; H10 nhãn «hàm $i$: tọa độ $i$», khóa mẫu, cặp giả | `s04-05` … `s04-07` |
| mạch 4 | cài đặt, tính đúng, bộ tham số, chi phí | mỗi điểm cài đặt kèm hậu quả; "đúng bằng" và dòng kiểm; thay số $(2,2)$ trên hai cặp bit; cột "Bốn véc-tơ", tốt nhất | `s04-08` … `s04-11` |
| mạch 4 | hai thứ tự ghép, bài tập | khoảng cách $0{,}78$, $0{,}42$; H11 ghi hai công thức; dòng kiểm $0{,}8704\ge0{,}7399$ | `s04-12`, `s04-13` |
| mạch 5 | ví dụ dẫn sai số liệu (nghiêm trọng) | cặp $(\pm0{,}25,0)$, $a=1$ của ghi chú; H15 vẽ lại; đề xuất sửa Ví dụ 06.16 (mục 13) | `s05-08` |
| mạch 5 | mở mạch, đẳng hướng, bộ tham số | lead và dòng đầu nối với TẠO-ỨNG-VIÊN-THEO-HỌ; "mọi hướng như nhau"; bộ $(\pi/6,\pi/2,5/6,1/2)$; H13 thêm hai cặp | `s05-00` … `s05-04` |
| mạch 5 | vì sao mỗi cung $\theta$ | câu hỏi và lời giải mới; H14 thêm hai đường vuông góc | `s05-05` |
| mạch 5 | chữ ký dấu không nối với khung | dòng $\mathbb E[\widehat\theta]=\theta$ và vai trong RÚT-HÀM; cột dấu, hai dãy dấu trên mặt trang | `s05-06`, `s05-07` |
| mạch 5 | họ chiếu không có chú giải; con số $1/3$ | nhãn (1) hình chiếu, (2) dời biên; thay số trên cặp mới; Bổ đề sang `s05-10`; "$\varphi$ đều" trên bước *Cặp xa*; H16, H17 thêm nhãn | `s05-09` … `s05-11` |
| mạch 5 | bảng ba họ | cột "Rút", "Xác suất trùng"; dòng chuỗi chưa có họ | `s05-12` |
| toàn bài | liên kết giữa các mạch không thấy trên mặt trang | lead `s02-00`, `s03-00`, `s04-00`, `s05-00` nêu giới hạn kế thừa | trang tiêu đề mạch |
| toàn bài | sửa câu chữ mục C | "xác suất sót tính từ $s$"; "$\mathcal C$ là tập"; tiêu đề `s03-07`; cột "Khi bỏ" của `s06-05` dùng ví dụ ba pháp tuyến đã học | `s01-06`, `s02-07`, `s03-07`, `s06-05` |

Đo sau vòng 1: 0 trang vượt trần; trung vị phần giảng và cả deck 30; 28 trang có hình, trung vị 29; 343 nhãn, không nhãn dài hơn 5 âm tiết; bộ kiểm dòng không cảnh báo (mục 10).

## Đề xuất vòng 1 chưa làm

| Báo cáo | Đề xuất | Lý do chưa làm |
|---|---|---|
| mạch 1, toàn bài | H1 vẽ thêm khung tạo ứng viên, xác minh (hộp "?") | cổng đã quyết H1 chỉ vẽ bài toán; `s06-01` có H21 là khung đã điền |
| toàn bài | câu hỏi trung tâm phủ cả hai bài toán ("chỉ so những cặp nào") | NT11 lấy câu hỏi trung tâm của ghi chú; đổi câu phải sửa ghi chú, chờ tác giả |
| toàn bài | thêm câu cho bài toán 2 trên `s06-01` | trang 28/30 có hình; bài toán 2 đã có ở H22 của `s06-03` |
| mạch 2, toàn bài | H27: đường $P_{2,2}$ với sáu chấm ở `s02-09` | trang thành trang có hình, trần 30, vượt trần |
| mạch 2, toàn bài | trang mới `s02-11b` (chi phí ba trường hợp, bộ nhớ) | vượt 72 trang; tốt nhất, bộ nhớ đã thêm vào `s02-11` |
| mạch 3, toàn bài | trang mới `s03-03b` (sáu đường của 12 hàng); gộp `s03-06`; bỏ `s06-04` | thay đổi cấu trúc và số trang, chờ điều phối viên |
| toàn bài | thanh thứ ba «1,48 ngày» trên H7 | H7 so mọi cặp với ứng viên giả theo cùng chi phí xác minh; mốc chữ ký nằm ở H1, H21 |
| toàn bài | `s01-08` đổi "dải" thành "khúc" | thêm một từ đồng nghĩa trái thuật ngữ thống nhất (VP); "dải" là tên tham số của hệ thống, định nghĩa ở `s02-04` |
| toàn bài | ô "Xác minh" của Spark BRP trên `s01-11` | ghi chú không nêu; ô để "—" |
| mạch 2 | "$j$ giữ các dải tách nhau" và dòng bốn tập trên `s02-08` | trang 49/50; hai ý ở ghi chú diễn giả |
| mạch 4 | gộp `s04-03` với `s04-04` và thêm trang "một hàm quá hẹp" | thay đổi cấu trúc; ý "một hàm quá hẹp" đặt vào H9 và ghi chú diễn giả `s04-05` |
| mạch 4 | đưa `s04-12` lên trước `s04-11` | cổng đã quyết thứ tự đánh giá rồi cải tiến (mục 12, ý 12) |
| mạch 4, toàn bài | lưới 4×4 của Ví dụ 06.13 thay H11 | mạch 4 đã có ví dụ tính tay (bốn véc-tơ bit, NT23); H11 nay ghi cả hai công thức |
| toàn bài | số sau ghép trên H9 («gần 0,41», «xa 0,026») | số của bộ $(4,4)$ thuộc `s04-10`, `s04-12`; H9 giữ cấu trúc phép ghép |
| mạch 5, toàn bài | listing RÚT-HÀM-CHIẾU | ghi chú chưa có khối thuật toán (NT3); đề xuất cho tác giả ở mục 13 |
| mạch 5 | lưu ý Spark `BucketedRandomProjectionLSH` không có $\delta$ trên `s05-08` | trang có hình 25/30; lưu ý ở ghi chú diễn giả `s05-09`, ứng dụng ở `s01-11` |
| mạch 6 | lời giải ngắn của câu tự kiểm tra hiện bằng fragment | AGENTS.md:167 đặt lời giải ở ghi chú diễn giả |
| mạch 7 | H-R1 riêng cho bảng 27 giá trị | gộp vào H-R2 |
| mạch 7 | H-R4, H-R8 | trang thành trang có hình, trần 30, vượt trần |
| mạch 7 | thêm trang recitation thứ 14 | điều phối viên giữ 13 |

## Phản hồi vòng 2

Vòng rà độc lập 2 (tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong2.md`, phân loại `scratchpad/lec06/phan-loai-sb-v2.md`). Thứ tự sửa: mạch 6, mạch 1, mạch 3, 4, 7, rồi mọi chỗ "không rút ra được" của mạch 2, 5. Số trang giữ 72 + 13; 0 trang vượt trần; trung vị phần giảng và cả deck 30; nhãn hình ≤ 5 âm tiết; listing hai cột ≤ 38 ký tự mỗi dòng.

| Báo cáo | Chỗ cần sửa | Đã làm | Trang |
|---|---|---|---|
| mạch 6 | bảng tổng kết không đủ để kể lại từng thuật toán, bảo đảm và lý do đúng | bảng năm cột "Thuật toán, Vai trò, Các bước, Ví dụ trong bài, Bảo đảm", ba công thức có nhãn, dòng thay số bốn tập | `s06-02` |
| mạch 6 | phễu trả lời thiếu chi phí từng nhánh | H21 thêm thẻ chi phí và hộp cuối «giữ $s\ge0{,}8$» | `s06-01` |
| mạch 6 | khung chung cho mọi họ chưa đọc được | dòng định nghĩa họ, dòng bảo đảm sau ghép, dòng véc-tơ; H22 thêm biểu tượng lá và bốn ô của TẠO-ỨNG-VIÊN-THEO-HỌ | `s06-03` |
| mạch 6 | bảng chi phí thiếu xấu nhất, bộ nhớ, bất biến | bảng năm cột có bất biến, kỳ vọng, xấu nhất, bộ nhớ; dòng thay số kho $10^6$ | `s06-04` |
| mạch 6, toàn bài | hàng "cùng dấu" gán sai nguyên nhân cho $120^\circ$ | ô "Khi bỏ" ghi 16 hướng $\pm1$: $45^\circ$, thật $38^\circ$ | `s06-05` |
| mạch 6 | bài tổng hợp chỉ một cặp, không thấy tác dụng ghép | thêm cột đối chứng $S_1$, $S_3$; lời giải nêu tỉ số $2{,}4\to4{,}9$ | `s06-06` |
| mạch 1 | ý tưởng trực quan của LSH chưa có trên mặt trang | dòng một hàng đưa cặp trùng giá trị vào $\mathcal C$ với xác suất $s$ và công thức thùng của hai hàng chữ ký | `s01-07` |
| mạch 1 | câu hỏi chưa đặt lựa chọn giữa $\widehat s$ và $s$ | câu hỏi (A) $\widehat s\ge t$ hay (B) $s\ge t$; cột "theo $\widehat s$" | `s01-07` |
| mạch 1 | chữ ký không giảm số cặp; khung tạo ứng viên, xác minh | dòng $1{,}48$ ngày; H1 nhánh «Jaccard tập gốc»; H23 thêm khung mọi cặp và hai mũi tên | `s01-05`, `s01-06` |
| mạch 1, toàn bài | chữ "dải" dùng trước định nghĩa | tiêu đề cột "Tạo ứng viên (dải: nhóm hàng)" | `s01-08` |
| mạch 1 | bài toán 2 thiếu lý do và số | dòng MinHash chỉ đo Jaccard; công thức góc và Euclid; H24, H25 thêm nhãn | `s01-09`, `s01-10` |
| mạch 3 | giới hạn của cấu hình cố định chưa có số | dòng $t=0{,}8$, cặp $s=0{,}6$: $0{,}80$ và $0{,}06$; H6 thêm nhãn | `s03-01` |
| mạch 3, toàn bài | xấp xỉ $(1/b)^{1/r}$ đo gì | chú giải "(2) trung bình một dải trùng"; dòng trực quan có số | `s03-02` |
| mạch 3 | chứng minh khó đọc | (a), (b) viết theo trực giác, bản hình thức ở ghi chú diễn giả | `s03-03` |
| mạch 3, toàn bài | bảng không đỡ câu hỏi về xấp xỉ | câu hỏi theo dòng 5 của thuật toán; hai cột "lệch thật", "lệch xấp xỉ" | `s03-05` |
| mạch 3 | chi phí, kỳ vọng thiếu nối | nhận xét chọn $s_{1/2}\le t$; nhãn (3) và chi phí trong công thức; dòng trực quan có số; H7 thêm nhãn; dòng cuối bài tập nói lựa chọn | `s03-06` … `s03-09` |
| mạch 4 | vì sao cần ghép chưa đứng trước listing | `s04-04` đổi vai "một hàm chưa đủ"; H9 thành chuỗi ba bước có số | `s04-04`, `s04-05` |
| mạch 4, toàn bài | nguồn của $0{,}8$, $0{,}4$ và mạch số | thay số có $d_H$; dòng trực quan "cách $0{,}4$ nở thành $0{,}58$"; `s04-12` gọi hai mức theo cặp bit, ghi $p_1-p_2$; `s04-13` nối với cặp bit $(1,3)$ và khoảng cách $0{,}45$ | `s04-10`, `s04-12`, `s04-13` |
| mạch 4, toàn bài | điểm cài đặt 3 nhắc thứ tự chưa học | câu tự đứng được về khóa "trùng một trong các hàm"; lý do bắc cầu ở ghi chú diễn giả | `s04-08` |
| mạch 4 | bài toán 2 và vai trò của $d_2$ | H8 dùng lại ba vùng của H24, trục «xác suất theo $h$» | `s04-03` |
| mạch 4 | listing, chạy tay, tính đúng, chi phí | listing ≤ 38 ký tự, PHÁT-CẶP khử lặp; H10 thêm nhãn khóa, «không cặp lặp», «không sót»; dòng **Kết luận:**; dòng bộ nhớ | `s04-06`, `s04-07`, `s04-09`, `s04-11` |
| mạch 4 | dòng cuối bảng bốn độ đo dễ hiểu sai | "tập chỉ số như nhau nên $d_J=0$"; cột công thức ghi $d_H$ | `s04-01` |
| mạch 5, toàn bài | lời giải "kỳ vọng đúng góc" sai với pháp tuyến $\pm1$ | "ba dấu chỉ cho bốn giá trị"; ghi chú diễn giả tách hai nguồn sai | `s05-07` |
| mạch 5 | mã giả của hai họ đi vòng rút gọn | dòng RÚT-HÀM ở `s05-02`, `s05-06`; cột "RÚT-HÀM rút" ở `s05-12`; H16 thêm «một hàm: $(u,\delta)$», «khóa: $r$ số thùng» | `s05-02`, `s05-06`, `s05-09`, `s05-12` |
| mạch 5 | lý do $\mathbb E[\widehat\theta]=\theta$ | dòng "mỗi vị trí khác dấu với xác suất $\theta/\pi$" | `s05-06` |
| mạch 5 | công thức $\theta/\pi$ chưa đếm được trên hình | H13 thêm quạt 12 đường, «2/12 tách», «9/12 tách»; H14 thêm pháp tuyến mẫu | `s05-03`, `s05-05` |
| mạch 5 | Bổ đề chưa có số | dòng thay số $(\pm0{,}25,0)$ lên mặt trang; dòng $a=2$ và ba khoảng $\delta$ ở ghi chú diễn giả | `s05-10` |
| mạch 5 | ký hiệu, thuật ngữ lệch | $d_1$, $d_2$ thay $\theta_1$, $\theta_2$; "đẳng hướng"; góc ghi cả độ; H15 thêm nhãn | `s05-04`, `s05-08`, `s05-09` |
| mạch 2 | điểm cài đặt sai tiền đề, thiếu hậu quả | ba điểm có "ngoài $\mathcal C$"; điểm 2 nói bảng dùng chung | `s02-07` |
| mạch 2 | mốc một hàng và lý do cần $b$ dải | lead nêu hai cặp; tiêu đề `s02-01`, `s02-02` mang câu khẳng định; chú giải "độc lập"; H26 mốc một hàng; H3 vẽ lại | `s02-00` … `s02-02` |
| mạch 2 | câu trả lời câu hỏi mạch, tốt nhất và xấu nhất, cách giữ bất biến | dòng $(20,5)$ ở `s02-10`; hai dòng tốt nhất, xấu nhất ở `s02-11`; *Duy trì* ở `s02-08` | `s02-08`, `s02-10`, `s02-11` |
| mạch 2 | bài tập cuối mạch không nối về $(2,2)$ | cột hàng chữ ký; dòng "ba ứng viên giả so với $(2,2)$"; H4 thêm nhãn | `s02-06`, `s02-12` |
| mạch 7 | ba đường xuất hiện sau câu hỏi về ngưỡng | H-R1b ở trang đề `s07-03`, không chấm lời giải (khác H-R1 của vòng 1: hình đề, không thay bảng 27 giá trị) | `s07-03` |
| mạch 7 | hình học của H-R2 sai; lời giải thiếu bước và lựa chọn | vạch đứng và đoạn trên trục $s$; tên NGƯỠNG-MỘT-NỬA, bước trung gian, $1-1/e$, dòng lựa chọn | `s07-04` |
| mạch 7 | dòng cuối các lời giải chưa nói lựa chọn | `s07-02` so hai cấu hình và giá bằng hàng; `s07-06` cột chênh, sót gần; `s07-08` bậc $45^\circ$; `s07-10` dòng chọn $a$; lead `s07-00` | `s07-00`, `s07-02`, `s07-06`, `s07-08`, `s07-10` |
| mạch 7 | số và cài đặt của bài vân tay | công thức $p_F$, $p_T$; $0{,}01495$ thống nhất; hàng "đồng thời hai nhóm, giao"; "cùng $2\,048$ hàm" | `s07-12` |
| toàn bài | phần chung lệch mặt trang | mục 0, 1, 3, 4.1, 4.2, 5, 8, 9, 10 sửa theo mặt trang | mục 0–10 |

## Đề xuất vòng 2 chưa làm

| Báo cáo | Đề xuất | Lý do chưa làm |
|---|---|---|
| toàn bài | D1: hình sáu chấm trên đường $P_{2,2}$ ở `s03-07` | trang có công thức ba vế và bảng bảy hàng; thêm hình thì khung 16:9 không đủ chỗ, còn bỏ bảng thì mất cột $Q$; trang đúng 30, mọi chữ thêm làm vượt trần 30 |
| mạch 3 | trang mới `s03-03b`, gộp `s03-06` | thay đổi cấu trúc; đã ghi ở vòng 1 |
| mạch 4 | lưới $4\times4$ của Ví dụ 06.13 trong H11 | đã ghi chưa làm ở vòng 1; H11 nhận giá trị trung gian của cặp xa thay cho lưới |
| mạch 4 | đưa `s04-12` lên ngay sau `s04-10` | đã ghi chưa làm ở vòng 1 (thứ tự đánh giá rồi cải tiến của cổng) |
| mạch 4 | "Băm nhạy cảm cục bộ … để cặp $d\le d_1$ hay vào $\mathcal C$" trên `s04-03` | trang có hình 29/30; ý đặt vào H8 bằng ba vùng của H24 |
| mạch 4 | tô viền ba dòng khác phân dải trên listing `s04-06`, chú thích "như LẬP-THÙNG" | chú thích làm cột vượt 38 ký tự; ba dòng khác phân dải nêu ở ghi chú diễn giả |
| mạch 4 | *Duy trì*, *Kết thúc* đầy đủ ở `s04-09` | trang 50/50; giữ bản gọn và thêm **Kết luận:** |
| mạch 4 | "Thứ tự 1 là thứ tự của thuật toán." trên `s04-12` | trang có hình; nhãn «thứ tự thuật toán» đặt trên H11 |
| mạch 5 | "**Lưu ý:** với số thực, 3 và 4 khác nhau như 3 và 300" ở `s05-02`; câu dẫn ở `s05-03` | `s05-02` 40/40; chỉ giữ vế "chỉ dùng cho véc-tơ bit" trong dòng RÚT-HÀM; `s05-03` có hình 27/30, câu dẫn làm vượt trần |
| mạch 5 | ba dòng chứng minh viết lại ở `s05-05` | trang có hình 30/30; lý do đặt vào H14 (pháp tuyến mẫu, nhãn «dấu đổi») |
| mạch 5 | dòng trực quan của Bổ đề, câu "hằng số $1/3$ dùng hướng đều trên đường tròn" ở `s05-10` | trang 30/40 giữ trung vị; hai ý ở ghi chú diễn giả |
| mạch 5 | sửa trường Nguồn, Mạch/bước của `s05-08` … `s05-10`, đổi nhãn bước ở `s05-03` … `s05-07` | siêu dữ liệu, không đổi mặt trang; người viết deck đọc theo ghi chú diễn giả |
| mạch 5 | ô "có" của bảng `s05-07` viền đậm | thuộc quy ước fragment của deck; người viết deck áp khi dựng |
| mạch 5, toàn bài | listing RÚT-HÀM-CHIẾU | đã ghi ở vòng 1; ghi chú chưa có khối thuật toán (mục 13) |
| mạch 2 | dòng $56/81$ "tỉ lệ lần rút" ở `s02-09` | trang 38/40; chỉ thêm nhãn «một lần rút» ở H4 (báo cáo cho phép) |
| mạch 2 | "Tổng $O(nC+Q+KT_J)$" và bất đẳng thức $b\binom C2>\binom C2$ ở `s02-11` | trang chạm trần 40; bất đẳng thức hai quan hệ trong một công thức inline (`INLINEREL`) |
| mạch 2 | nới quy ước chú giải ≤ 6 âm tiết | quy ước của mục 4.2; chú giải `s02-01` ghi ngoại lệ ở mục 4.2 |
| mạch 7 | khung phóng to riêng và so le nhãn ở H-R2 | đã làm khung phóng to; so le nhãn để người vẽ chọn |
| mạch 7 | "Góc thật: $\cos=14/54$ …" thành dòng chữ ở `s07-08` | trang có hình 29/30; đặt vào nhãn H-R5 |
| mạch 7 | tô $(b,r)$ ở `s07-02` hoặc bỏ tô ở `s07-01` | quy tắc màu NT32 của mục 0.13; người viết deck chọn khi dựng |
| mạch 7 | nhãn «$q$: vào hộp» ở H-R3 | nhãn phụ; người vẽ thêm nếu còn chỗ |
| toàn bài | câu hỏi trung tâm phủ cả hai bài toán | đã ghi ở vòng 1; câu hỏi lấy từ ghi chú, chờ tác giả |
| toàn bài | bỏ hàng Spark ở `s01-11` | đã ghi ở vòng 1 (ô "—"); ghi chú không nêu cách xác minh |

## Phản hồi vòng 3

Vòng rà độc lập 3, vòng cuối (tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`). Lượt sửa gọn: chỉ chỗ "không rút ra được", nhãn, câu khẳng định của hình, giả thiết thiếu, số; thứ tự mạch 6, mạch 1, mạch 5, rồi mạch 2, 3, 4, 7. Đề xuất cấu trúc ghi ở "Đề xuất cho tác giả". Kết quả: 72 + 13 trang; 0 trang vượt trần; trung vị phần giảng và cả deck 30 (40 trên 78 trang ≤ 30); nhãn hình ≤ 5 âm tiết; listing hai cột ≤ 34 ký tự và ≤ 14 dòng mỗi cột.

| Báo cáo | Chỗ cần sửa | Đã làm | Trang |
|---|---|---|---|
| mạch 6 | bảng tổng kết chưa nói bài toán 1, ý tưởng, công thức NGƯỠNG-MỘT-NỬA, số sót | tiêu đề "Tổng kết: tìm cặp có Jaccard cao"; ô vai trò nêu ý tưởng và chữ "chỉ"; công thức $s_{1/2}$; ô bảo đảm có số $(20,5)$; $\mathbb E[K]$ chuyển vào ô ví dụ | `s06-02` |
| mạch 6 | bài toán 2 chưa được nhắc; hộp thuật toán không gọi tên thủ tục; nhãn "Véc-tơ:" | dòng bài toán 2; câu "Dữ liệu khác tập"; hộp bốn ô RÚT-HÀM → KHÓA-HỌ → PHÁT-CẶP → XÁC-MINH, «gọi lại», thẻ ví dụ; lá siêu phẳng và chiếu có dịch có cơ chế; «hằng số: $D=2$»; bỏ lưới $b\times r$ | `s06-03` |
| mạch 6, toàn bài | ô bất biến của ba họ ghi tính không chệch; ký hiệu thiếu; bộ nhớ thiếu $F$ | ô "—", $\mathbb E[\widehat\theta]=\theta$ sang cột kỳ vọng; ký hiệu đủ $T_J$, $T_d$, $T_h$; $O(br+rC+K)$ ở `s04-11` và `s06-04` | `s04-11`, `s06-04` |
| mạch 6, toàn bài | ô "Khi bỏ" nhắc lại ứng dụng hồ sơ; giả thiết sau ghép | "rút $F$ riêng từng điểm: $p^r$ sai"; "hàm rút độc lập, dùng chung" | `s06-05` |
| mạch 6 | câu hỏi bài tổng hợp không đứng được trước lượt bấm | cột Đại lượng và Công thức hiện từ đầu; câu nối với phân dải $(2,2)$ ở ghi chú diễn giả | `s06-06` |
| mạch 6 | phễu chưa cho tự ra $10^8$ | «20 dải × 5 hàng», «$\times20\cdot0{,}1^5$», «$s$: Jaccard» | `s06-01` |
| mạch 1 | dòng nối "một hàng" thiếu cơ chế gom thùng và giá phía cặp xa | dòng "cặp chung thùng thành ứng viên, không so từng đôi"; công thức thùng của hai hàng, $\lvert\mathcal C\rvert=3<6$; ghi chú diễn giả nêu hai cặp xa vẫn vào | `s01-07` |
| mạch 1 | ứng dụng và ví dụ bài toán 2 | Spark "trùng ít nhất một hàng"; tiêu đề `s01-10`, `s01-11`; H25 có $d_1=\pi/6$, $d_2=\pi/2$ và khoảng hở | `s01-08`, `s01-10`, `s01-11` |
| mạch 1 | giới hạn tài nguyên, hình bài toán | Đầu vào nêu "độc lập"; H23 «một lượt đọc», «$\lvert\mathcal C\rvert\ll\binom C2$»; H1 hai nhánh từ cùng ô số cặp, nhãn khớp H21 | `s01-05`, `s01-06`, `s06-01` |
| mạch 5, toàn bài | "khác thùng với mọi hướng" sai khi $u=(0,\pm1)$ | "khác thùng khi $u_1\ne0$" trên `s05-08`, nhãn H15, mục 5, ô `s06-05`; dòng ý tưởng chiếu; H15 thêm hình nhỏ phép chiếu | `s05-08`, `s06-05` |
| mạch 5, toàn bài | vì sao $120^\circ$ | "ba dấu cho bước $60^\circ$; $\kappa=2$ nên $\widehat\theta=120^\circ$" | `s05-07` |
| mạch 5 | quạt 12 đường chưa nối với $\theta/\pi$; nhãn H14 | dòng trực quan `s05-04` đọc quạt; H13 số đo, tia lệch đường quạt, một đường là $v\cdot x=0$; H14 «$v\cdot x$ đổi dấu», «$v\cdot y$ đổi dấu» | `s05-03` … `s05-05` |
| mạch 5 | các chỗ nhỏ | dòng trực quan `s05-02` "thêm $1/D$"; `s05-01` nêu $x_1$, $x_2$; `s05-06` nhãn *đếm vị trí khác*; `s05-11` thêm $\cos\varphi<1/2$; `s05-12` câu về chuỗi có động từ | `s05-01`, `s05-02`, `s05-06`, `s05-11`, `s05-12` |
| mạch 3, toàn bài | `s03-06` và `s03-09` mâu thuẫn về "sót đắt" | `s03-06`: "chỉ xét $s_{1/2}\le t$, để $P(t)\ge1/2$", ví dụ $(6,2)$ xuống ghi chú diễn giả; `s03-09`: "Chỉ xét $s_{1/2}\le t$ vẫn trả $(10,10)$; sót nhỏ cần $(20,5)$" | `s03-06`, `s03-09` |
| mạch 3, toàn bài | ngoặc (2) không chỉ đúng $1/b$; cột lệch mơ hồ | ngoặc (2) dưới $1/b$; tiêu đề hai cột bằng công thức; "xấp xỉ luôn lớn hơn" | `s03-02`, `s03-05` |
| mạch 4 | nguồn của $0{,}8$, $0{,}4$; chữ "cách" dùng cho hai nghĩa | thay số bằng $4/5$, $2/5$ cạnh $d_H$; «hiệu» cho $p_1-p_2$ ở H9, `s04-10`, `s04-13`, ghi chú `s04-12` | `s04-05`, `s04-10`, `s04-12`, `s04-13` |
| mạch 4 | lượt bấm chạy tay chưa theo listing | f2 nhóm 1 $Q=3$; f3 nhóm 2 $Q=4$, $K=4$; f4 *xác minh* $d_H\le1$; H10 nhãn «phát cặp» ở lớp 2, 3 | `s04-07` |
| mạch 4 | H8 trộn cận một hàm với đích bài toán; bài toán 2 chưa nhắc | H8 hai tầng, «còn xa»; dòng nhắc lại bài toán 2 ở `s04-01`; «giao tập ứng viên» ở H11 | `s04-01`, `s04-03`, `s04-12` |
| mạch 2 | lead "một dải" lệch `s02-01`; lý do độc lập; chữ "sót" | lead "ít nhất một dải"; bước *Mọi dải* "hàng rời nhau nên độc lập"; H5 «khác mọi dải» | `s02-00`, `s02-10` |
| mạch 2 | hình chưa mang khóa và thang | H4 khóa trên từng thùng, «một bộ hoán vị»; H26 «xác suất (log)»; H3 «cặp gần», «$s=0{,}8$, $r=5$»; `s02-11` ba trường hợp | `s02-01`, `s02-02`, `s02-06`, `s02-11` |
| mạch 7 | lời giải và hình còn thiếu bước | `s07-04` bước trung gian và $1-x<e^{-x}$ trong công thức, dòng lựa chọn, H-R2 mỗi cấu hình một ray; `s07-03` nghĩa của xấp xỉ; `s07-06` "(a) phân dải"; H-R5 «$\cos=14/54$», «lệch $15^\circ$»; ghi chú diễn giả `s07-08` có 16 pháp tuyến ($67{,}5^\circ$); H-R7 ảnh A′; `s07-12` lời giải nói $p_F$, $p_T$; lead `s07-00` | `s07-00` … `s07-12` |
| deck Bài 08 | listing hai cột bị cắt chữ ở 38 ký tự | hai listing viết lại ≤ 34 ký tự, ≤ 14 dòng mỗi cột; nhãn bước đặt ở dòng tiêu đề thủ tục khi cần | `s02-05`, `s04-06` |
| toàn bài | phần chung lệch mặt trang | mục 0.13 (trang tô màu), bảng mạch (đầu ra mạch 4), 4.1, 4.2, 8, 10, 13 | mục 0–13 |

## Đề xuất cho tác giả

Các đề xuất dưới đây đổi cấu trúc, thêm trang, hoặc làm một trang vượt trần hay đẩy trung vị lên trên 30 (trung vị đúng 30, cả deck đúng 40 trên 78 trang ≤ 30, nên mọi chữ thêm vào một trang ≤ 30 phải được bù ở trang khác). Storyboard đã chốt; tác giả quyết định khi dựng deck hay ở lần sửa sau. Đề xuất sửa ghi chú ở mục 13, mục 8–11.

| Báo cáo | Đề xuất | Lý do chưa làm |
|---|---|---|
| mạch 3, toàn bài | trang mới `s03-03b` "Mười hai hàng, sáu đường xác suất" | thêm trang, vượt 72 |
| mạch 3 | hai hàng xám "bỏ qua" ở bảng vết `s03-05` (fragment 7 → 9) | trang 37/40; hai hàng thêm chữ làm vượt trần 40 |
| mạch 3 | viết lại `s03-06` thành danh sách *Khởi tạo*, *Duy trì*, *Kết thúc* | khoảng 41/40 theo chính báo cáo |
| mạch 3 | hai cột $(4,1)$, dòng "phát hai lần", nhãn (4) cho chi phí ở `s03-07`; câu "Mệnh đề." đầy đủ | trang 30: chữ thêm đẩy trung vị lên trên 30 |
| mạch 3 | "$\le P_{20,5}(0{,}1)\approx20\cdot0{,}1^5$" ở `s03-08` | hai quan hệ trong một công thức inline (`INLINEREL`); số này đã ở H7 |
| mạch 4 | đưa `s04-12` lên ngay sau `s04-10` | đổi thứ tự; cổng đã quyết thứ tự đánh giá rồi cải tiến, đã ghi ở vòng 1 và 2 |
| mạch 4 | dòng chứng minh tam giác ở `s04-02`; điểm cài đặt viết dài ở `s04-08` | hai trang đúng 30, giữ trung vị |
| mạch 4 | Hệ quả "xác suất trùng đúng bằng $1-d_J$" ở `s04-04`; vế ghép (3) và dòng trực quan dài ở `s04-10`; dòng trung bình $\mathbb E[Q]=4{,}4$ ở `s04-11` | ba trang 39–40/40 |
| mạch 4 | lead `s04-00` viết lại (22 âm tiết) | lead dài hơn các lead khác của bài; tác giả chọn câu |
| mạch 4 | viền «khác phân dải» trên ba dòng listing `s04-06` | thuộc cách dựng listing của deck; người viết deck áp khi dựng |
| mạch 5 | dòng RÚT-HÀM của họ chiếu trên mặt trang | `s05-09` 30/30 có hình, `s05-10` đúng 30; listing RÚT-HÀM-CHIẾU chờ ghi chú (mục 13, ý 7) |
| mạch 5 | câu dẫn "Véc-tơ số: so hướng" ở `s05-03`; "**Lưu ý:** 3 và 300" ở `s05-02` | `s05-03` 27/30 có hình thành 31; `s05-02` 38/40 |
| mạch 5 | ba dòng chứng minh viết lại ở `s05-05`; dòng ba trường hợp ở `s05-12` | `s05-05` 30/30; `s05-12` 60/60 |
| mạch 6 | tách hàng ba họ và CHỮ-KÝ-DẤU ở `s06-04`, dòng "cách giữ" bất biến, dòng tốt nhất và xấu nhất | trang 60/60 |
| mạch 6 | hàng "tính đúng" ở `s06-05`, bỏ cột "Công thức" | trang 60/60; cột "Công thức hoặc thuật toán" bắt buộc theo AGENTS.md:167 |
| mạch 6 | câu hỏi `s06-06` viết đủ đại lượng | trang 29: chữ thêm đẩy trung vị; câu hỏi đứng được nhờ cột Đại lượng hiện từ đầu |
| mạch 6 | trường "Số đếm" riêng cho từng trang | số đếm của mọi trang ở mục 10 |
| mạch 1 | tên bốn tiên đề bằng `\underbrace` ở `s01-09` | nhãn tiếng Việt trong công thức trái quy ước; chú giải tốn chữ trên trang có hình 27/30 |
| mạch 1 | ô Lee chi tiết và "nhóm hàng liên tiếp" ở `s01-08` | trang 40/40 |
| mạch 1 | dòng "**Mô hình:**" ở `s01-06` | quyết định vòng 2: H23 thay dòng này; tác giả xác nhận |
| mạch 2 | tiêu đề "Cài đặt: ba lỗi làm $\mathcal C$ lệch định nghĩa"; gạch 3 viết lại ở `s02-07` | tiêu đề "Cài đặt: điểm cần lưu ý" theo khung NT-DSFA-14; trang 40/40 |
| mạch 2 | dòng "$56/81$ số bộ hoán vị" ở `s02-09`; dòng kết dài ở `s02-12` | `s02-09` 38/40; `s02-12` đúng 30 |
| mạch 7 | dòng vai trò của $(20,6)$ ở `s07-02`; dòng thứ tự ghép ở `s07-06`; "đẳng hướng" ở `s07-08`; "không lọc được" ở `s07-10` | `s07-02` 28 và `s07-08` 29 giữ trung vị; `s07-06` 39/40; `s07-10` đúng 30 |
| mạch 7 | hình "bản đồ đánh đổi" ở `s07-06`; vạch «dời biên» ở H-R6 | hình hạ trần trang xuống 30; vạch phụ để người vẽ chọn |
| mạch 7 | tên thủ tục ở ô nhãn hàng và hai tỉ số 30 lần, 130 lần ở `s07-12` | trang 38/40 |
| toàn bài | câu hỏi trung tâm phủ cả hai bài toán | đã ghi ở vòng 1; câu hỏi lấy từ ghi chú |

**Trạng thái: chốt sau 3 vòng** (2026-12-23). Chưa phần nào đạt điều kiện dừng (vòng 3: toàn bài 8,5–9; mạch 1–5 và 7: 7,5–8,5; mạch 6: 7–8,5). Các mục còn lại chuyển cho tác giả theo bảng trên; storyboard là đầu vào của bước dựng deck.
