# Bài 12: Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ — dàn ý ghi chú (dựng mới 2026-12-19)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ về mô hình I/O và sắp xếp ngoài bộ nhớ (bản cũ còn trong git). Căn cứ: `planning/lec-12/prompt-xay-dung-bai-12.md` (Q1–Q9 chốt "theo đề xuất", người dùng 2026-12-19), `NGUYEN-TAC-HOC-PHAN.md` (mục 0 "Chương trình 13 bài", GC-DSFA, VP-DSFA, NT-DSFA), `sources/source.md` mục "Điều chỉnh 2026-12-19", báo cáo phân tích nguồn `planning/lec-12/phan-tich-nguon.md` (viết tắt **PTN**, đã được điều phối viên chấp nhận, `review-log.md` mục "Duyệt phân tích nguồn (I.2)"). Mẫu: `planning/lec-11/outline.md`, `materials/lec-11/lecture-note.md`.
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1). Sửa ngày 2026-12-20 theo bộ nguyên tắc mới: `NGUYEN-TAC-GHI-CHU.md` GC1–GC30 (sửa 2026-12-19), `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25, `NGUYEN-TAC-HOC-PHAN.md` GC-DSFA-1…15 (sửa 2026-12-20; tác giả chọn E1 = A, E2 = A). Mọi quyết định đã duyệt (Q1–Q9; O1–O8 ở `review-log.md` mục "Duyệt dàn ý (I.3)"), ví dụ xuyên suốt, ký hiệu và các phép tính đã đánh dấu [tính lại ✓] được giữ; danh sách thay đổi ở mục 19. Thứ tự khối trong mỗi khái niệm trọng tâm theo GC18: vấn đề đứng đầu, định nghĩa trước mọi chỗ dùng, chứng minh ngay sau kết quả, vết chạy tay đứng trước khối `algorithm` (GC-DSFA-9); các bước khác được đổi chỗ khi dễ theo hơn. Tệp nguyên tắc thắng dàn ý ở mọi chỗ về hình thức.
>
> Viết tắt nguồn: **DSC** = Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019); "tr. X" là trang in (PDF tệp đầy đủ = X + 29; tệp chương tách sẵn: trang trong tệp = X − mốc + 1, mốc ch12 = 559, ch13 = 587, ch14 = 623, ch15 = 689, ch24 = 1175). **Ch.31** = chương trực tuyến, trang riêng 1–28. **PE** = Practice Exercises. Mọi con số trong tệp này đã được người lập tính lại; tác tử soạn và vai rà thuật toán vẫn phải tự tính lại.

## 0. Tóm tắt quyết định của dàn ý

- Bốn mục nội dung `## 1.`–`## 4.`, ứng với bốn mạch nội dung 2–5 của deck; một mục tổng hợp ngắn `## 5. Chọn cấu trúc theo loại truy vấn` (như Mục 5 của Bài 08, Mục 7 của Bài 09) đi vào mạch 6 "Tổng kết" cùng Tình huống và Tóm tắt; mạch 1 "Mở đầu" chỉ gồm các trang khung (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) lấy chữ từ phần mở đầu ghi chú và đoạn mở Mục 1; recitation là `<section>` ngoài thứ bảy (NT-DSFA-10). Tổng 6 mạch, khớp bảng "Bài 12" của `sources/source.md`.
- **Ví dụ xuyên suốt**: quan hệ `instructor` đúng như Hình 14.1 (DSC tr. 625), 12 bản ghi. Các Hình 14.8, 14.9, 24.7 của sách đổi lương của El Said và Califieri; các Hình 14.4, 24.6 in ID của Gold là 33465 (PTN §2.2 số 7). Ghi chú lấy dữ liệu bản ghi **chỉ** từ Hình 14.1; từ các hình kia chỉ lấy cấu trúc (khóa trong nút, thùng), không lấy lương hay ID in sai.
- **Quan hệ lớn cho phép tính chi phí**: §15.2–15.3 không có ví dụ có số khối (PTN §6, Q6). Dùng ba nguồn có số:
  - quan hệ `takes`: $n_r = 10\,000$ bản ghi, $b_r = 400$ khối, $f_r = 25$ (DSC §15.5, tr. 704); chỉ mục B+-Tree phân cụm trên ID của `takes` có chiều cao 4 (tr. 705);
  - tệp chỉ mục một triệu bộ: 100 mục mỗi khối 4 KB, 10 000 khối; một trăm triệu bộ: 1 000 000 khối (DSC §14.2.2, tr. 628–630);
  - hệ đăng ký môn học: quét quan hệ 1 giây so với 10 ms nhờ chỉ mục; 1 000 sinh viên mỗi giờ, mỗi sinh viên 10 truy vấn (DSC §14.7, tr. 664–665).
- **Số liệu thiết bị**: $t_S = 4$ ms, $t_T = 0{,}1$ ms cho đĩa từ, khối 4 KB (DSC §15.2, tr. 692–693); mọi thời gian ở phần chính tính bằng cặp số này. Cặp số SSD SATA $t_S \approx 90$ µs, $t_T \approx 10$ µs (cùng trang) chỉ dùng ở vùng đọc thêm (mục 7, "Đọc thêm"; GC30).
- **Giả sử $f_r = 3$** cho `instructor` (4 khối) ở các ví dụ tính tay của Mục 1–2, viết thẳng "Giả sử mỗi khối chứa 3 bản ghi". Với bản ghi 53 byte và khối 4 KB, sách cho $\lfloor 4096/53 \rfloor = 77$ bản ghi mỗi khối (tr. 589); giả thiết nhỏ chỉ để thấy tìm nhị phân và chỉ mục thưa trên vài khối. Lý do ghi vào `review-log.md`, không vào ghi chú.
- **Tìm nhị phân**: Hình 15.3 của ấn bản 7 (tr. 696) không còn dòng tìm nhị phân; ghi chú tự phát biểu và chứng minh chi phí, dựa §14.2.2 (tr. 628–629). Cận đúng cho số lần đọc xấu nhất trên $b$ khối là $\lfloor \log_2 b \rfloor + 1 = \lceil \log_2(b+1) \rceil$; công thức $\lceil \log_2 b \rceil$ của sách thiếu 1 khi $b$ là lũy thừa của 2 (ví dụ $b = 4$ của `instructor`: 3 lần đọc). Ghi chú chỉ nêu cận đúng; so sánh với sách ghi ở `review-log.md`.
- **Cận chiều cao B+-Tree** phát biểu với $n \ge 4$, $N \ge 2$ (PTN §2.2 số 3; phản ví dụ $n = 3$). **Số lá của truy vấn khoảng** dùng $\lceil (n-1)/2 \rceil$ khóa tối thiểu mỗi lá, đúng cả khi $n$ lẻ (PTN §2.2 số 4).
- **Băm mở rộng**: thuật toán chèn có luật dừng: khi mọi bản ghi của thùng cùng bản ghi mới có chung giá trị băm 32 bit (hoặc độ sâu cục bộ của thùng đã bằng 32), dùng thùng tràn thay vì tách (PTN §2.1; slide ch24 tr. 43).
- **Bitmap**: ví dụ dẫn là truy vấn "Finance và lương 80 000" của §14.6.1 (tr. 661) trên `instructor`; ví dụ `instructor_info` 5 bản ghi của sách (Hình 14.28) không nhắc trong ghi chú (sửa 2026-12-20: câu so sánh nguồn, GC17); ví dụ tính tay của mạch dùng `instructor` với bitmap `dept_name` và bitmap lương hai khoảng (dưới 80 000; từ 80 000 trở lên), để Bài tập 14.13 (bốn khoảng lương, khoa Finance) còn nguyên cho recitation.
- **Chỉ mục đảo**: dữ liệu có nguồn nhỏ nhất là ba tài liệu của DSC Bài tập 10.13 (tr. 515): tài liệu 1 "data clean", 2 "data base", 3 "clean base". Không TF-IDF (Q4).
- **Phần đọc thêm** thu gọn: một vùng `## Đọc thêm: Xóa trên B+-Tree, B-Tree và số liệu bổ sung` với bốn tiểu mục `###` (Q2; GC30, GC-DSFA-15): xóa trên B+-Tree; B-Tree, nạp hàng loạt và độ đầy nút; SSD và số liệu quy mô lớn; Bloom Filter trước thùng băm và băm tuyến tính. Băm tuyến tính chỉ nêu tên trong vùng này (Q3). Bloom Filter giữ một câu theo O7, đặt trong vùng này vì không gắn mục tiêu học tập nào.
- **Độ dài** (GC30, GC-DSFA-6): tổng dự kiến khoảng 15 300 từ `wc -w`, trong khoảng 12 000–16 000, trần 20 000 (mục 11).
- **Khái niệm trọng tâm** (GC18): B+-Tree; băm mở rộng; Bitmap Index; chỉ mục đảo và trộn danh sách đảo (mục 3.2). **Nhầm lẫn có nguồn** dùng trong ghi chú: bốn (mục 15).

## 1. Câu hỏi trung tâm (NT-DSFA-5)

Nguồn của tình huống: `sources/source.md` dòng 441 ("Tra cứu khóa, khoảng giá trị hoặc từ khóa trong một bảng lớn lưu trên thiết bị khối"; khó khăn: "Quét toàn bộ bảng cho mỗi truy vấn gây quá nhiều thao tác I/O").

**Dữ liệu.**

- Một quan hệ lưu trên đĩa theo khối: `takes` có $10\,000$ bản ghi trong $400$ khối (DSC tr. 704); `instructor` có 12 bản ghi (Hình 14.1) làm mẫu tính tay.
- Một kho tài liệu văn bản, mỗi tài liệu là một tập từ khóa (DSC §8.3.1, tr. 383).

**Đầu ra.** Đúng tập bản ghi thỏa một trong bốn loại điều kiện:

- bằng trên một khóa (ID $= 22222$);
- khoảng trên một thuộc tính có thứ tự (tên từ "El Said" tới "Kim"; lương từ 60 000 tới 80 000);
- hội, tuyển, phủ định của vài điều kiện trên thuộc tính ít giá trị (`dept_name = 'Finance' and salary = 80000`, DSC §14.6.1, tr. 661);
- tài liệu chứa mọi từ khóa, một trong các từ khóa, hoặc ít nhất $k$ trong $q$ từ khóa.

**Giới hạn tài nguyên.** Thời gian I/O đo bằng $b \cdot t_T + S \cdot t_S$. Một lượt quét `takes` mất $t_S + 400\, t_T = 44$ ms. Hệ đăng ký của DSC (tr. 664–665) nhận $1\,000 \times 10 = 10\,000$ truy vấn mỗi giờ; nếu mỗi truy vấn quét một quan hệ mất 1 giây thì cần $10\,000$ giây truy vấn trong một giờ $3\,600$ giây; với chỉ mục 10 ms mỗi truy vấn chỉ cần 100 giây.

**Câu hỏi trung tâm (dự kiến cho hộp "Câu hỏi:" và đoạn mở Mục 1; chỉ dùng từ sinh viên có trước bài):**

> Cần thêm cấu trúc nào để tìm các bản ghi thỏa một điều kiện trong một bảng nằm trên 400 khối đĩa mà chỉ phải đọc vài khối?

Câu hỏi một câu, một ý (GC16, VP25). Bốn loại điều kiện (một giá trị, một khoảng, nhiều điều kiện, nhiều từ khóa) và số $10\,000$ bản ghi đi vào đoạn mở Mục 1 và danh sách đối tượng của đoạn dẫn, không vào câu hỏi.

Câu trả lời có điều kiện của chương (đoạn kết Mục 5, trang "Vấn đề trung tâm" của Tổng kết; số hiệu khối là số dự kiến ở mục 7 của dàn ý):

- truy vấn bằng trên khóa: B+-Tree đọc $h_i + 1$ khối, với `takes` là $5 \times 4{,}1 = 20{,}5$ ms, hay $8{,}2$ ms khi nút trong nằm sẵn trong bộ đệm (Mệnh đề 12.19); băm đọc một thùng, cộng chuỗi tràn nếu có (Mệnh đề 12.27, 12.32);
- truy vấn khoảng: chỉ B+-Tree, $h_i + \lfloor m/\lceil (n-1)/2\rceil \rfloor + 1$ nút cộng khối bản ghi (Mệnh đề 12.19); chỉ mục băm phải đọc mọi thùng (Tình huống 12.2);
- nhiều điều kiện trên thuộc tính ít giá trị: Bitmap Index, mỗi bitmap $n_r$ bit; với `takes` một bitmap dài $10\,000$ bit $= 1\,250$ byte, nằm trong một khối, và phép AND hai bitmap cần $\lceil 10\,000/32\rceil = 313$ lệnh từ máy 32 bit (Mệnh đề 12.37) [tính lại ✓];
- từ khóa: chỉ mục đảo, trộn danh sách đã sắp, số bước tỉ lệ tổng độ dài các danh sách (Mệnh đề 12.41, 12.43);
- giả thiết không được bỏ: ít bản ghi khớp (Tình huống 12.3), thuộc tính ít giá trị (Tình huống 12.4), hàm băm phân bố đều.

## 2. Cấu trúc chương, mạch và `note-topic-id`

Mẫu chương GC-DSFA-2, như ghi chú Bài 11 (chỉ bố cục, không độ dài hay câu khung). Đoạn dẫn theo GC16: câu hỏi trung tâm một câu, một ý (mục 1) và danh sách bốn đối tượng chính bằng lời (mô hình chi phí đọc khối; B+-Tree; chỉ mục băm; Bitmap Index và chỉ mục đảo), không ký hiệu, không số hiệu. Mỗi mục `##` nội dung (1–5) có tối đa bốn tiểu mục `###` (GC30) và một khối "**Câu hỏi tự kiểm tra.**" (GC27, mục 16). Tên mục là cụm danh từ (VP7). Chú thích `note-topic-id` đặt ngay trước tiêu đề `###` (hoặc `##` khi mục không chia tiểu mục). `## Đọc thêm: …` đứng sau Mục 5 và trước Tình huống, có `<!-- note-collapsed -->` ngay trước tiêu đề (như Bài 07, dòng 1644).

**Bản đồ chủ đề theo thứ tự trình bày mới (2026-12-22, NT-DSFA-14, GC-DSFA-16, VP-DSFA-9, VP-DSFA-10; thay bảng trước đây).** Mục `##` 1 giới thiệu hai bài toán; Mục 2–3 là bài toán tìm bản ghi theo khóa (thuật toán chính, rồi cải tiến); Mục 4–5 là bài toán chọn bản ghi theo nhiều điều kiện (thuật toán chính, rồi cải tiến); Mục 6 kết luận.

| Phần của ghi chú | Tiêu đề | `note-topic-id` | Mạch deck |
|---|---|---|---|
| Giới thiệu, mục tiêu | (không tiêu đề), `## Mục tiêu học tập` | — | 1 Mở đầu |
| Kiến thức tiên quyết | `## Kiến thức tiên quyết` | `lec-12-topic-01` | 1 |
| Bảng ký hiệu | `## Bảng ký hiệu` | — | 1 |
| Mục 1 | `## 1. Hai bài toán tra cứu trên đĩa` | — | 1 |
| 1.1 | `### 1.1 Quan hệ, bản ghi và tệp trên khối` | `lec-12-topic-02` | 1 |
| 1.2 | `### 1.2 Thời gian đọc khối tuần tự và ngẫu nhiên` | `lec-12-topic-03` | 1 |
| 1.3 | `### 1.3 Tìm bản ghi theo khóa` (bài toán, ví dụ, ứng dụng) | `lec-12-topic-04` | 1 |
| 1.4 | `### 1.4 Chọn bản ghi theo nhiều điều kiện` (bài toán, ví dụ, ứng dụng) | `lec-12-topic-05` | 1 |
| Mục 2 | `## 2. Tìm bản ghi theo khóa trên đĩa và B+-Tree` | — | 2 |
| 2.1 | `### 2.1 Định vị, tệp xếp theo khóa và tìm nhị phân` (tính chất; QUÉT, TÌM-NHỊ-PHÂN-KHỐI) | `lec-12-topic-06` | 2 |
| 2.2 | `### 2.2 Chỉ mục thưa và chỉ mục nhiều mức` | `lec-12-topic-07` | 2 |
| 2.3 | `### 2.3 Cấu trúc B+-Tree, tìm và chèn` (ý tưởng; mã giả CHỌN-CON, TÌM-LÁ, TÌM, TÌM-KHOẢNG, CHÈN, TÁCH-LÁ, CHÈN-VÀO-CHA, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI; ví dụ chạy tay) | `lec-12-topic-08` | 2 |
| 2.4 | `### 2.4 Cài đặt, tính đúng và chi phí của B+-Tree` (mã `bplus_tree.py`; đánh giá; Bài tập 12.1–12.2) | `lec-12-topic-09` | 2 |
| Mục 3 | `## 3. Băm tĩnh và băm mở rộng` | — | 3 |
| 3.1 | `### 3.1 Băm tĩnh` (TRA-BĂM-TĨNH, CHÈN-BĂM-TĨNH) | `lec-12-topic-10` | 3 |
| 3.2 | `### 3.2 Băm mở rộng` (TRA-BẢNG, CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG) | `lec-12-topic-11` | 3 |
| 3.3 | `### 3.3 Cài đặt, tính đúng và chi phí của băm mở rộng` (mã `bam_mo_rong.py`) | `lec-12-topic-12` | 3 |
| 3.4 | `### 3.4 Chỉ mục băm và truy vấn khoảng` (Bài tập 12.3) | `lec-12-topic-13` | 3 |
| Mục 4 | `## 4. Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp` | — | 4 |
| 4.1 | `### 4.1 Tính chất của phép chọn nhiều điều kiện` | `lec-12-topic-14` | 4 |
| 4.2 | `### 4.2 Trộn hai danh sách đã xếp` (TRỘN, Ví dụ 12.20) | `lec-12-topic-15` | 4 |
| 4.3 | `### 4.3 Cài đặt, tính đúng và chi phí của phép trộn` (mã `tron_danh_sach.tron`) | `lec-12-topic-16` | 4 |
| Mục 5 | `## 5. Chỉ mục bitmap, chỉ mục đảo và trộn bằng cấu trúc heap` | — | 5 |
| 5.1 | `### 5.1 Chỉ mục bitmap` (VÀ, HOẶC, KHÔNG) | `lec-12-topic-17` | 5 |
| 5.2 | `### 5.2 Chỉ mục đảo` | `lec-12-topic-18` | 5 |
| 5.3 | `### 5.3 Ít nhất $k$ trong $q$ từ khóa` (TRỘN-LẦN-LƯỢT; K-TRONG-Q với VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO; Bài tập 12.4) | `lec-12-topic-19` | 5 |
| Mục 6 | `## 6. Chọn cấu trúc theo loại truy vấn` | `lec-12-topic-20` | 6 Tổng kết |
| Đọc thêm | `## Đọc thêm: Xóa trên B+-Tree, B-Tree và băm tuyến tính` | `lec-12-topic-21` | không vào deck chính |
| Tình huống | `## Tình huống áp dụng và ứng dụng` | `lec-12-topic-22` | 6 |
| Tóm tắt | `## Tóm tắt chương` | `lec-12-topic-23` | 6 |
| Bài tập củng cố | `## Bài tập củng cố` (trỏ `exercises.md`) | `lec-12-topic-24` | recitation |
| Tham khảo | `## Hướng dẫn đọc thêm và tài liệu tham khảo` | `lec-12-topic-25` | 6 |

Đánh số lại (2026-12-22): Định nghĩa, Định lý, Mệnh đề, Thuật toán, Nhận xét dùng chung bộ đếm 12.1–12.41; Ví dụ 12.1–12.26 theo thứ tự xuất hiện; Bài tập 12.1–12.18 và Tình huống 12.1–12.2 giữ số. Khối mới: Ví dụ 12.5 (Finance và lương 80 000), Ví dụ 12.20 (TRỘN trên Comp. Sci. và lương từ 90 000), Ví dụ 12.21 (hai hàng bit của Ví dụ 12.5), Thuật toán 12.24 (băm tĩnh), Thuật toán 12.39 (TRỘN-LẦN-LƯỢT). Bảng mạch, mục 3 và mục 7 bên dưới mô tả thứ tự và số hiệu cũ (2026-12-19), giữ để đối chiếu.

**Bảng mạch (để storyboard dùng lại; recitation không tính vào 120 phút, NT-DSFA-10):**

| Mạch | Tên mạch dự kiến | Mục | Loại (AGENTS.md) | Đầu vào | Đầu ra | Phút | Trang |
|---:|---|---|---|---|---|---:|---:|
| 1 | Mở đầu | khung | giới thiệu và động lực | Bài 01 (khối, chỉ mục băm), Bài 08 (phép toán bit trên từ máy), Bài 10 (đống) | câu hỏi trung tâm có số: 400 khối, 44 ms mỗi lượt quét | 7 | 5 |
| 2 | Chi phí I/O và phép chọn | 1 | khái niệm/mô hình; chi phí | khối, $t_T$, $t_S$ của Bài 01 | Định nghĩa 12.3, Mệnh đề 12.7; giới hạn: tìm nhị phân vẫn đọc $\lceil\log_2(b_r+1)\rceil$ khối ngẫu nhiên và chỉ dùng được cho khóa sắp xếp tệp | 17 | 8 |
| 3 | Chỉ mục có thứ tự và B+-Tree | 2 | thuật toán; chi phí | Mệnh đề 12.7, tệp tuần tự | Định lý 12.16, Mệnh đề 12.19, 12.22, 12.23; giới hạn: truy vấn điểm vẫn đọc $h_i + 1$ khối | 33 | 14 |
| 4 | Chỉ mục băm | 3 | thuật toán; chi phí | hàm băm Bài 01, chi phí $h_i+1$ của mạch 3 | Mệnh đề 12.27, 12.30, 12.32, bảng so sánh 3.3; giới hạn: mỗi chỉ mục chỉ phục vụ một thuộc tính, không trả lời khoảng | 27 | 11 |
| 5 | Bitmap Index và chỉ mục đảo | 4 | thuật toán; chi phí | phép chọn hội/tuyển trên một chỉ mục mỗi thuộc tính | Thuật toán 12.36, Mệnh đề 12.37, 12.41, 12.43 | 28 | 12 |
| 6 | Tổng kết | 5 + Tình huống + Tóm tắt | tổng kết | mọi kết quả | bảng chọn cấu trúc, trả lời câu hỏi trung tâm | 8 | 5 |
| — | **Giảng** | | | | | **120** | **55** |
| 7 | Bài tập trên lớp (recitation) | `exercises.md` | bài tập | mạch 2–5 | bốn bài sách (mục 14) | 60 | 6–10 |

Số trang là trần dự kiến theo NT17 mới (nhắm 30, trần 40 âm tiết mỗi trang): 42–55 trang giảng. Mạch 3 nặng nhất (cây, hai thuật toán tìm, chèn có tách, cận chiều cao): mỗi trạng thái cây là một hình SVG để giữ mật độ, không dồn chữ.

**Phương án dự phòng** (chờ tác giả, mục 13): nếu storyboard thấy mạch 5 quá tải hoặc NT23 (đúng một ví dụ làm mẫu mỗi mạch) làm mất ví dụ trộn danh sách đảo, tách mạch 5 thành "Bitmap Index" (4.1) và "Chỉ mục đảo" (4.2–4.3); tổng thành 7 mạch, vẫn trong khoảng 5–7 của AGENTS.md, nhưng lệch 6 mạch của `sources/source.md`.

## 3. Mục tiêu học tập (dự kiến cho ghi chú và trang mục tiêu)

### 3.1 Mục tiêu và mức nhận thức (GC16, GC26)

Sau chương này, người học có thể:

1. Tính thời gian đọc khối của quét tuyến tính và tìm nhị phân, tách số lần truyền khối và số lần định vị (Mục 1, 2). **Mức: áp dụng.**
2. Thực hiện tra cứu và chèn trên B+-Tree, chứng minh cận chiều cao của nó (Mục 2). **Mức: phân tích** (chứng minh cận chiều cao, tính đúng của phép chèn); phần tra cứu và chèn ở mức áp dụng.
3. Thực hiện chèn trên băm tĩnh và băm mở rộng, chứng minh bất biến của bảng địa chỉ thùng (Mục 3). **Mức: phân tích** (chứng minh bất biến); phần tra cứu và chèn ở mức áp dụng.
4. Tính giao, hợp, hiệu của các tập định danh bằng phép trộn, phép toán trên bitmap và danh sách đảo, kèm chi phí (Mục 4, 5). **Mức: áp dụng.**
5. Chọn B+-Tree, chỉ mục băm, chỉ mục bitmap hay chỉ mục đảo cho một loại truy vấn và nêu giả thiết làm lựa chọn đó hỏng (Mục 6). **Mức: phân tích.**

Khớp `sources/source.md` dòng 461 (ba kết quả học tập của Bài 12). Mục tiêu không chứa ký hiệu mới và số hiệu khối (GC16, VP21); bản trước có $b\,t_T + S\,t_S$ và "trên đĩa từ và SSD" ở mục tiêu 1, nay bỏ: ký hiệu thuộc Định nghĩa 12.3, SSD chuyển vào vùng đọc thêm. Mức của từng câu hỏi tự kiểm tra, câu hỏi ôn và bài tập ghi ở mục 16 và mục 14; mục tiêu mức phân tích có ít nhất một câu hỏi về lý do của một bước chứng minh (GC26, GC27).

### 3.2 Khái niệm trọng tâm (GC18) và mục tiêu tương ứng

Bốn khái niệm trọng tâm, mỗi khái niệm đủ các bước bắt buộc của GC18 (1 vấn đề, 2 trực quan, 3 định nghĩa với ví dụ và phi ví dụ theo GC9, 6 ví dụ có lời giải) và các bước có điều kiện khi có nội dung. Khái niệm không trọng tâm (quan hệ và tệp, mô hình chi phí đọc khối, chỉ mục dày và thưa, băm tĩnh) có định nghĩa và một ví dụ ở chỗ dùng. Mục tiêu 1 và 5 dựa trên khái niệm không trọng tâm và phần tổng hợp, không cần khái niệm trọng tâm riêng.

| Khái niệm | Mục tiêu | Vấn đề (bước 1) | Trực quan (bước 2, nói thẳng, không lời mở cố định) | Định nghĩa; ví dụ; phi ví dụ vi phạm đúng một điều kiện (bước 3) | Kết quả, thuật toán, chứng minh (bước 4–5) | Ví dụ (bước 6) | Nhận xét (bước 7) | Luyện tập (bước 8) |
|---|---|---|---|---|---|---|---|---|
| **K1. B+-Tree** (2.2–2.4) | 2, 5 | chỉ mục nhiều mức $10^6$ mục cần 3 khối mỗi lần tra nhưng là cấu trúc tĩnh: chèn làm khối chỉ mục tràn như tệp tuần tự (kết 2.1) | một chỉ mục nhiều mức mà mỗi nút được phép đầy từ một nửa tới đầy hẳn; nút nào quá đầy thì chia đôi, nên mọi lá luôn ở cùng độ sâu | Định nghĩa 12.15; Ví dụ 12.8 (cây `instructor` khóa `name`, $n = 4$, chỉ từng điều kiện được thỏa ở đâu); phi ví dụ: cùng cây nhưng đổi chỗ hai lá con $P_2$, $P_3$ của nút [Einstein \| Gold] (độ đầy và độ sâu vẫn đúng, chỉ tính chất khoảng hỏng): tìm Katz đi theo $P_3$ tới lá [Einstein, El Said] và báo không có [tính lại ✓] | Định lý 12.16 (chứng minh đầy đủ); Thuật toán 12.17, 12.18, 12.21; Mệnh đề 12.19, 12.22, 12.23 (đầy đủ) | Ví dụ 12.10, 12.11, 12.13 (giải đủ), 12.14 (rút dần, mục 18) | nhầm lẫn N3 (mục 15); Nhận xét 12.20 (Trong thực hành) | câu hỏi 2.1–2.3 (mục 16); Bài tập 14.18, 14.7, 15.6(a)(b) |
| **K2. Băm mở rộng** (3.2) | 3 | `takes` tăng lên $100\,000$ bản ghi với 480 thùng: chuỗi trung bình 9 khối; băm lại cả tệp phải đọc và ghi mọi khối (kết 3.1) | số thùng tăng dần bằng cách đọc thêm một bit của giá trị băm; chỉ thùng tràn bị tách, còn nhân đôi bảng địa chỉ chỉ chép con trỏ | Định nghĩa 12.29; ví dụ: trạng thái sau Ví dụ 12.17 ($g = 1$; thùng 0 [Mozart], thùng 1 [Srinivasan, Wu], mỗi thùng $g_j = 1$, đúng $2^{g-g_j} = 1$ mục trỏ tới); phi ví dụ: cùng bảng nhưng thùng 0 [Srinivasan], thùng 1 [Mozart, Wu] (chỉ (I3) hỏng: Mozart có bit đầu 0): tra Mozart đọc thùng 0 và báo không có [tính lại ✓] | Mệnh đề 12.30 (đầy đủ, quy nạp theo số lần chèn); Thuật toán 12.31; Mệnh đề 12.32 (đầy đủ, đếm) | Ví dụ 12.17 (giải đủ), 12.18 (rút dần, mục 18) | nhầm lẫn N4 ở 3.3; Nhận xét 12.28 (Trong thực hành) ở 3.1 | câu hỏi 3.1–3.2; Bài tập 24.13, 13.5 |
| **K3. Bitmap Index** (4.1) | 4, 5 | Finance và lương 80 000: hai chỉ mục, mỗi chỉ mục trả một tập con trỏ, rồi giao hai tập; với $10^6$ bản ghi mỗi tập có hàng trăm nghìn con trỏ | mỗi giá trị của thuộc tính là một hàng bit, mỗi bản ghi một cột; điều kiện hội, tuyển, phủ định thành phép AND, OR, NOT trên các hàng | Định nghĩa 12.35; Ví dụ 12.20; phi ví dụ: "bitmap theo khối" một bit cho mỗi khối của `instructor` ($f_r = 3$; chỉ điều kiện "một bit cho mỗi bản ghi" hỏng): Comp. Sci. 1011, lương từ 80 000 1111, AND 1011 chỉ cho ba khối ứng viên phải đọc, trong khi AND bitmap theo bản ghi 000000000010 cho đúng Brandt [tính lại ✓] | Thuật toán 12.36; Mệnh đề 12.37 (đầy đủ, đếm) | Ví dụ 12.19 (giải đủ), 12.21 (rút dần, mục 18) | Nhận xét 12.38 (Trong thực hành) | câu hỏi 4.2; Bài tập 14.24 |
| **K4. Chỉ mục đảo và trộn danh sách đảo** (4.2–4.3) | 4, 5 | kho văn bản có hàng trăm nghìn từ, mỗi từ chỉ có trong ít tài liệu: một bitmap $n_r$ bit cho mỗi từ gần như toàn bit 0 (kết 4.1) | mỗi từ khóa giữ danh sách tài liệu chứa nó, đã sắp; hai danh sách đã sắp được giao hay hợp bằng một lượt đi song song, như bước trộn của sắp xếp trộn | Định nghĩa 12.39; Ví dụ 12.23; phi ví dụ: $L(\text{data}) = [2, 1]$ không tăng (chỉ điều kiện "tăng nghiêm ngặt" hỏng): trộn với $L(\text{clean}) = [1, 3]$ cho tập rỗng thay vì $\{1\}$ [tính lại ✓] | Thuật toán 12.40, 12.42; Mệnh đề 12.41, 12.43 (đầy đủ) | Ví dụ 12.24 (rút dần ở câu OR, mục 18), 12.25 (giải đủ) | — | câu hỏi 4.1, 4.3; Bài tập 10.13 |

Vết của phi ví dụ K4: $2 > 1$ nên tăng con trỏ $L(\text{clean})$ tới 3; $2 < 3$ nên tăng con trỏ $L(\text{data})$ tới 1; $1 < 3$ nên tăng tiếp, hết danh sách; kết quả rỗng. Vết của phi ví dụ K3, khối theo Ví dụ 12.2: khối 1 [Srinivasan, Wu, Mozart], khối 2 [Einstein, El Said, Gold], khối 3 [Katz, Califieri, Singh], khối 4 [Crick, Brandt, Kim]; Comp. Sci. ở khối 1, 3, 4; lương từ 80 000 ở cả bốn khối (Wu, Einstein và Gold, Singh, Brandt và Kim).

## 4. Kiến thức tiên quyết (nhắc lại đúng phát biểu, kèm số bài)

Câu quy ước (GC16): số hiệu `01.k`, `05.k`, `06.k`, `10.k` trỏ tới ghi chú các bài trước. Mỗi mục phát biểu lại kết quả trong một đến hai câu bằng ký hiệu của Bài 12 (ví dụ $F$, $B$ của Bài 01 viết thành $b_r$, $n_B$ ngay trong câu phát biểu lại; không câu riêng so sánh ký hiệu, GC7). Danh sách viết ngắn (VP21), không ghi chỗ mục được dùng.

1. **Khối và chi phí đọc ghi** (Định nghĩa 01.4, Nhận xét 01.6): khối, lần truyền khối, lượt quét; $t_T$, $t_S$ và lần dịch chuyển đầu đọc.
2. **Hàm băm, thùng, chỉ mục băm** (Định nghĩa 01.8).
3. **Bảng băm dùng chuỗi và hệ số tải** (Bài 06, Bài 11; người soạn tra số hiệu khối): với băm đều, số khóa kỳ vọng trong một thùng bằng hệ số tải.
4. **Tìm nhị phân, cây tìm kiếm cân bằng và làm tròn logarit** (môn Cấu trúc dữ liệu và giải thuật): mỗi bước so sánh loại một nửa đoạn còn lại; $\lceil \log_2(b+1)\rceil = \lfloor \log_2 b\rfloor + 1$ với $b \ge 1$.
5. **Đống nhị phân** (Bài 10, người soạn tra số hiệu khối): lấy phần tử nhỏ nhất và chèn trong $O(\log q)$ với $q$ phần tử.
6. **Phép toán bit trên từ máy** (Bài 08, đoạn về từ máy; Bài 09, véc-tơ bit): AND, OR, NOT trên một từ $w$ bit là một lệnh.
7. **Quy nạp và bất biến vòng lặp** (chứng minh Mệnh đề 05.19).

Bloom Filter (Bài 08) không còn trong danh sách: Nhận xét về Bloom Filter đã chuyển vào vùng đọc thêm, nơi câu đó tự phát biểu lại Hệ quả 08.29 (GC3) và nêu rằng $n$, $m$, $k$ ở đó là số bit, số khóa, số hàm băm của Bài 08. Không nhắc lại kiến thức cơ sở dữ liệu nào: người học chưa học môn này (GC-DSFA-1); quan hệ, bản ghi, khóa, tệp được định nghĩa trong Mục 1.1.

**Câu hỏi ôn nhanh** (cuối mục tiên quyết, lời giải trong một khối `solution` gập; GC16):

1. Tính $\lfloor \log_2 400\rfloor + 1$. Lời giải: $2^8 = 256 \le 400 < 512 = 2^9$, nên $\lfloor\log_2 400\rfloor = 8$ và kết quả là $9$ [tính lại ✓].
2. Tính AND của hai từ 8 bit `10110010` và `01100110`. Lời giải: `00100010` [tính lại ✓].
3. Băm đều $10\,000$ khóa vào $480$ thùng dùng chuỗi; tính số khóa kỳ vọng trong một thùng. Lời giải: hệ số tải $10\,000/480 \approx 20{,}8$ [tính lại ✓].

## 5. Bảng ký hiệu (15 dòng, GC7, GC-DSFA-5)

Bảng chỉ gồm ký hiệu dùng ở ít nhất hai mục (Mục 1–5, Tình huống) hoặc trong danh sách giả thiết. Câu dẫn của ghi chú, tối đa ba dòng: mỗi chữ giữ một nghĩa trong cả chương; $i$, $j$ còn làm chỉ số chạy; ký hiệu chỉ dùng trong một mục được gọi tên, kiểu và miền tại lần đầu (GC7). Cột "Ghi chú nguồn" chỉ để người soạn tra, không vào ghi chú (GC17).

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu | Dùng ở | Ghi chú nguồn |
|---|---|---|---|---|
| $r$; $A$ | quan hệ; thuộc tính dùng làm khóa tìm kiếm | | Mục 1–4 | sách |
| $n_r$ | số bản ghi của $r$ | số nguyên dương | Mục 1, 3, 4 | §16.3.1 tr. 758 |
| $f_r$ | hệ số khối: số bản ghi trong một khối | số nguyên dương | Mục 1, 3 | §16.3.1 tr. 758 |
| $b_r$ | số khối chứa $r$; $b_r = \lceil n_r/f_r \rceil$ khi các khối đầy | số nguyên dương | Mục 1, 2, 5 | §15.2, §16.3.1 |
| $t_T$; $t_S$ | thời gian truyền một khối; thời gian định vị một khối | ms | mọi mục | §15.2 tr. 692 |
| $b$; $S$ | số khối truyền; số lần định vị trong một phép toán | số nguyên không âm | Mục 1, 2, 4 | §15.2 tr. 692 |
| $v$ | giá trị cần tìm của khóa tìm kiếm | miền của $A$ | Mục 1–3 | Hình 14.11 |
| $m$ | số bản ghi thỏa truy vấn | số nguyên không âm | Mục 2, 5, Tình huống | đổi tên: sách dùng $n$ (Hình 15.3) và $M$ (tr. 640) |
| $n$ | số con trỏ tối đa của một nút B+-Tree | số nguyên, $n \ge 3$ | Mục 2, 5 | tr. 634 |
| $h_i$ | chiều cao B+-Tree: số nút trên đường từ gốc tới lá | số nguyên dương | Mục 2, 3, 5, Tình huống | Hình 15.3 tr. 695–696 |
| $h$ | hàm băm | từ miền của $A$ vào tập địa chỉ thùng | Mục 3, Tình huống | §24.5.1 |
| $n_B$ | số thùng | số nguyên dương | Mục 3, Tình huống | tr. 660, 1194 |
| $B_a$ | bitmap của giá trị $a$: bit thứ $j$ bằng 1 khi bản ghi $j$ có giá trị $a$ | véc-tơ $n_r$ bit | Mục 4, Tình huống | §14.9 |
| $w$ | số bit của một từ máy | 32 hoặc 64 | Mục 4, 5 | tr. 1184 |
| $x_1, \dots, x_q$; $q$ | các từ khóa của truy vấn; số từ khóa | | Mục 4, 5 | đổi tên: sách dùng $n$ (PE 15.13) |

Ký hiệu rút khỏi bảng, gọi tên tại lần đầu trong mục dùng chúng (GC7): $[lb, ub]$ (Thuật toán 12.18), $K_i$, $P_i$ và $N$ (Định nghĩa 12.15, Định lý 12.16), $d$ (Định nghĩa 12.25), $g$, $g_j$ với $0 \le g_j \le g \le 32$ (Định nghĩa 12.29; tên theo O2), $E$ (Định nghĩa 12.35), $L(x)$, $k$, $T = \sum_i \lvert L(x_i)\rvert$ (Mục 4.2–4.3). Không còn xung đột với $n$ của Bài 08 trong phần chính; chữ $T$ chỉ xuất hiện ở Mục 4.3, khác chỉ số dưới của $t_T$.

## 6. Thuật ngữ Việt–Anh (bảng thuật ngữ của bài, VP-DSFA-6)

Giữ thuật ngữ đã dùng ở Bài 1–11 (PTN §5.1). Tiếng Anh chỉ trong ngoặc ở lần đầu trong mỗi tài liệu (VP2, VP-DSFA-10); cột thứ ba ghi những tên giữ nguyên tiếng Anh, mỗi tên một lý do.

| Tiếng Việt (dùng trong bài) | English | Giữ tiếng Anh? (lý do) | Ghi chú, biến thể cũ |
|---|---|---|---|
| quan hệ; bản ghi (bộ); thuộc tính | relation; record (tuple); attribute | không | §2.1; "bản ghi", "tệp" theo Bài 01–03 |
| khóa chính; khóa tìm kiếm | primary key; search key | không | §2.3, §14.1 |
| tệp; tệp tuần tự | file; sequential file | không | "tệp không thứ tự" (heap file) bỏ khỏi ghi chú 2026-12-22: không đoạn nào dùng |
| khối; lần truyền khối; lần dịch chuyển đầu đọc; độ trễ quay | block; block transfer; seek; rotational latency | không | giữ Bài 01 |
| thời gian định vị khối; thời gian truyền khối | block-access (seek) time $t_S$; transfer time $t_T$ | không | §15.2 |
| truy cập tuần tự; truy cập ngẫu nhiên | sequential access; random access | không | |
| hệ số khối | blocking factor | không | §16.3.1 |
| bộ đệm | buffer | không | Bài 03, 08 |
| khối tràn | overflow block | không | §13.3.2 |
| phép chọn; quét tuyến tính; tìm nhị phân | selection; linear search; binary search | không | §15.3 |
| phép chọn hội; phép chọn tuyển | conjunctive selection; disjunctive selection | không | §15.3.3 |
| chỉ mục; mục chỉ mục; chỉ mục có thứ tự | index; index entry; ordered index | không | Bài 01 |
| chỉ mục phân cụm (chỉ mục chính); chỉ mục không phân cụm (chỉ mục phụ) | clustering (primary) index; nonclustering (secondary) index | không | "chính" ở đây không phải khóa chính |
| chỉ mục dày; chỉ mục thưa; chỉ mục nhiều mức | dense index; sparse index; multilevel index | không | |
| B+-Tree; nút lá; nút trong; gốc | B+-tree; leaf node; nonleaf (internal) node; root | giữ "B+-Tree": tên chuẩn của cấu trúc, chưa có dạng tiếng Việt thông dụng (VP-DSFA-10 lấy làm ví dụ); "nút lá", "nút trong", "gốc" không | giữ chữ "B+-Tree" như `source.md` |
| hệ số phân nhánh | fanout | không | |
| truy vấn điểm; truy vấn khoảng | point query; range query | không | |
| tách nút | node split | không | gộp nút, phân phối lại chỉ ở Đọc thêm |
| nạp hàng loạt | bulk loading | không | bỏ khỏi vùng đọc thêm 2026-12-22 (độ dài) |
| thùng; tràn thùng; thùng tràn; chuỗi tràn | bucket; bucket overflow; overflow bucket; overflow chaining | không | **thùng** theo Bài 01, 06, 09; bỏ "ngăn" (Bài 08, 11) và "xô" (ghi chú Bài 12 cũ) |
| hệ số dự phòng | fudge factor | không | |
| băm tĩnh; băm động; băm mở rộng; băm tuyến tính | static hashing; dynamic hashing; extendable hashing; linear hashing | không | không dùng "băm đóng/băm mở" (sách dùng ngược CLRS) |
| bảng địa chỉ thùng; tiền tố băm | bucket address table; hash prefix | không | |
| độ sâu toàn cục; độ sâu cục bộ | global depth; local depth | không | sách chỉ gọi $i$, $i_j$ là số bit; tên này là cách gọi thông dụng |
| lệch (phân bố lệch) | skew | không | |
| chỉ mục bitmap; bitmap; bitmap tồn tại | bitmap index (Bitmap Index); bitmap; existence bitmap | giữ "bitmap": cách gọi đã quen trong giáo trình cơ sở dữ liệu tiếng Việt cho hàng bit theo một giá trị; "hàng bit" dùng cho đối tượng chung; "Bitmap Index" chỉ trong ngoặc ở lần đầu (VP-DSFA-10, 2026-12-22) | `source.md` ghi "Bitmap Index"; ghi chú dùng "chỉ mục bitmap" từ 2026-12-22 |
| giao; hợp; bù | intersection (AND); union (OR); complement (NOT) | không | |
| chỉ mục đảo; danh sách đảo | inverted index; inverted (posting) list | không | **chỉ mục đảo** theo Bài 01 dòng 358; bỏ "chỉ mục ngược" (Bài 03 dòng 1699, Bài 04 dòng 1525); "danh sách đảo" theo Bài 07 |
| định danh tài liệu; truy vấn từ khóa | document identifier; keyword query | không | |
| trộn danh sách đã sắp | merge of sorted lists | không | |
| dương giả; âm giả | false positive; false negative | không | Bài 08 |
| cấu trúc heap; heap nhị phân; heap nhỏ nhất; đỉnh heap | heap; binary heap; min-heap; heap top | giữ "heap": quyết định của tác giả (VP-DSFA-9, 2026-12-22), "đống" dễ nhầm với "tệp không thứ tự (heap file)"; dạng đầy đủ "cấu trúc heap" ở lần đầu mỗi mục `##` | thay "đống"; thủ tục VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO |
| hàng đợi ưu tiên | priority queue | không | Bài 10 |
| B-Tree | B-tree | giữ: tên chuẩn cùng họ với B+-Tree, chưa có dạng tiếng Việt thông dụng | chỉ ở Đọc thêm |
| AND, OR, NOT (truy vấn từ khóa, phép trên từ máy) | AND, OR, NOT | giữ: từ khóa chuẩn của ngôn ngữ truy vấn và tên lệnh bit (Bài 08); tên thủ tục trong mã giả là VÀ, HOẶC, KHÔNG | |
| I/O, SSD, KB, MB, ms | input/output, solid-state drive | giữ: chữ viết tắt chuẩn và đơn vị | |
| MapReduce; hàm map, reduce | MapReduce; map, reduce | giữ: tên khung phần mềm và tên hàm API (Bài 02) | Bài tập 12.18 |
| web; máy tìm kiếm web | web; web search engine | giữ "web": từ quá thông dụng | Mục 1.4 |
| IBM Model 204; tên giảng viên, tên khoa (Finance, Comp. Sci.…), từ khóa data, clean, base | | giữ: tên riêng và giá trị dữ liệu chép từ bảng của sách | |
| tìm bản ghi theo khóa; chọn bản ghi theo nhiều điều kiện | key lookup; multi-condition selection | không | tên hai bài toán của chương (2026-12-22) |
| trộn hai danh sách đã xếp; trộn lần lượt | merge of two sorted lists; iterative merging | không | thủ tục TRỘN và TRỘN-LẦN-LƯỢT |

## 7. Khối nội dung theo mục

Số hiệu là số tạm của bản 2026-12-19, giữ để các mục khác của dàn ý dẫn được: một bộ đếm chung cho Định nghĩa/Định lý/Mệnh đề/Bổ đề/Hệ quả/Nhận xét/Thuật toán; bộ đếm riêng cho Ví dụ, Tình huống, Bài tập (GC19, GC-DSFA-11). Bản 2026-12-20 bỏ hoặc chuyển vào vùng đọc thêm một số khối (đánh dấu "→ Đọc thêm" hoặc "bỏ"); người soạn đánh số lại liên tục theo thứ tự đọc, kể cả các khối trong vùng đọc thêm sau Mục 5, rồi sửa mọi chỗ dẫn. Cột "Vai trò" ghi chức năng của khối trong mạch lập luận; "Mức chứng minh": **đầy đủ** (từng bước, kết thúc $\square$), **phác** (ý chính, kèm lý do không cần đầy đủ), **dẫn nguồn** (chỉ nêu, có trang sách).

Quy ước của bản 2026-12-20:

- Mỗi mục `##` mở bằng bài toán dữ liệu có số (GC5, GC-DSFA-3). Dòng "Bài toán mở" của một tiểu mục `###` là vấn đề của bước 1 (GC18) khi tiểu mục mở một khái niệm trọng tâm; ở tiểu mục khác, nó được viết thành câu đầu của tiểu mục hoặc gộp vào câu nối, không thành đoạn khuôn.
- Dòng "Nối" cuối mỗi tiểu mục là ý cần chuyển sang tiểu mục sau, viết ở một phía của ranh giới (GC15); chỉ tiểu mục cuối của mỗi `##` có câu kết mục một đến hai câu nêu giới hạn cụ thể (dòng "Kết mục"). Không nhãn "Kết mục", không câu mở chung lặp ở mọi tiểu mục (GC28).
- Kết quả theo GC21, GC-DSFA-8: "**Giả thiết.**", "**Kết luận.**"; không nhãn "Điều kiện áp dụng."; không "Phạm vi." phủ định. Thuật toán theo GC-DSFA-9 với nhãn bước chung (mục 17).
- Mỗi mục `##` có tối đa một khối `remark` "Trong thực hành" (GC14, GC-DSFA-13) và một khối "**Câu hỏi tự kiểm tra.**" đặt trước câu kết mục (GC27, mục 16).
- Ngân sách từ của từng tiểu mục ở mục 11.

**Ví dụ làm mẫu của từng mạch (NT23):** mạch 2 = Ví dụ 12.4 (tìm ID 76766 trên bốn khối); mạch 3 = Ví dụ 12.14 (chèn Lamport sau Adams); mạch 4 = Ví dụ 12.18 (chèn bảy bản ghi đầu vào bảng băm mở rộng); mạch 5 = Ví dụ 12.21 (ba phép toán bitmap). Các ví dụ khác lên deck chỉ bằng một dòng kết quả hoặc vào ghi chú diễn giả.

### Mục 1. Mô hình chi phí I/O và phép chọn

**Mở Mục 1** (GC-DSFA-3, GC15; khoảng 200 từ, trước 1.1): kết quả bài trước có số hiệu và một câu phát biểu lại (Định nghĩa 01.4: dữ liệu trên đĩa được đọc theo khối, mỗi lần truyền khối tốn $t_T$, mỗi lần định vị tốn $t_S$); bài toán có số mà công cụ cũ chưa giải được (`takes` $10\,000$ bản ghi trong 400 khối, một lượt quét 44 ms, hệ đăng ký $10\,000$ truy vấn mỗi giờ); điều chương xây dựng (bốn loại điều kiện của mục 1 dàn ý, mỗi loại một cấu trúc); hình cấu trúc chương `chapter-structure.svg` kèm đoạn đọc hình. Không dùng ký hiệu trước Định nghĩa 12.3 ngoài $t_T$, $t_S$ của Bài 01.

**1.1 Quan hệ, bản ghi và tệp trên khối** (`lec-12-topic-02`)

Bài toán mở: bảng giảng viên của một trường gồm 12 bản ghi, mỗi bản ghi 53 byte; một khối 4 KB chứa được $\lfloor 4096/53\rfloor = 77$ bản ghi (DSC §13.2.1, tr. 589). Câu hỏi: tìm một bản ghi theo mã giảng viên phải đọc bao nhiêu khối. Số của `takes` đã nêu ở đoạn mở Mục 1, không nhắc lại ở đây.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.1 Quan hệ `instructor` | dữ liệu xuyên suốt: bảng 12 dòng đúng Hình 14.1, 4 cột ID, name, dept_name, salary; bản ghi 53 byte | — | Hình 14.1 tr. 625; §13.2.1 tr. 589 |
| Định nghĩa 12.1 Quan hệ, bản ghi, thuộc tính, khóa | đặt từ vựng cơ sở dữ liệu tối thiểu: quan hệ là tập bản ghi cùng lược đồ; khóa chính xác định duy nhất bản ghi; khóa tìm kiếm là thuộc tính (hoặc tập thuộc tính) dùng để tra cứu, không nhất thiết duy nhất | — | §2.1 tr. 37–39; §2.3 tr. 43–44; §14.1 tr. 624 |
| Định nghĩa 12.2 Tệp trên khối | $n_r$, $f_r$, $b_r = \lceil n_r/f_r\rceil$; tệp không thứ tự (heap file); tệp tuần tự sắp theo một khóa tìm kiếm; con trỏ bản ghi = (số khối, vị trí trong khối) | — | §13.3.1–13.3.2 tr. 596–599; §16.3.1 tr. 758 |
| Ví dụ 12.2 Số khối | `instructor` giả sử $f_r = 3$: $b_r = 4$, bốn khối [10101, 12121, 15151], [22222, 32343, 33456], [45565, 58583, 76543], [76766, 83821, 98345]; `takes`: $10\,000/25 = 400$ | — | tr. 704 |

Nối: một tệp tuần tự chỉ sắp theo một khóa; mọi phép tính sau đếm khối, không đếm bản ghi.

**1.2 Thời gian đọc khối tuần tự và ngẫu nhiên** (`lec-12-topic-03`)

Bài toán mở: đọc 400 khối của `takes` liền nhau và đọc 400 khối rải rác trên đĩa mất thời gian khác nhau bao nhiêu.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Định nghĩa 12.3 Mô hình chi phí I/O | thời gian $= b\,t_T + S\,t_S$; $t_S$ gồm dịch chuyển đầu đọc và độ trễ quay; bỏ qua thời gian CPU và chi phí ghi kết quả; đọc lời: mỗi lần nhảy tới vị trí mới trả $t_S$, mỗi khối truyền trả $t_T$ | — | §15.2 tr. 692–693 |
| Ví dụ 12.3 Tuần tự và ngẫu nhiên | 400 khối trên đĩa: $4 + 400 \times 0{,}1 = 44$ ms tuần tự; $400 \times 4{,}1 = 1\,640$ ms ngẫu nhiên. Phần SSD ($0{,}09 + 400 \times 0{,}01 = 4{,}09$ ms; $400 \times 0{,}1 = 40$ ms) → Đọc thêm | — | số thiết bị tr. 692–693 |
| Nhận xét 12.4 (Trong thực hành) | khối đã nằm trong bộ đệm không tốn lần đọc nào; dùng ở Ví dụ 12.12 (nút trong nằm sẵn trong bộ đệm, 8,2 ms), Tình huống 12.1 (82 s) và Bài tập 13.5. Bỏ câu "ghi tốn hơn đọc" (không chỗ nào dùng) và câu "số điển hình, không phải số đo" (câu rào đón, VP18) | — | tr. 693–694 |

Nối: trên đĩa, một lần truy cập ngẫu nhiên tốn bằng 41 khối đọc tuần tự ($4{,}1/0{,}1$); thuật toán tốt phải giảm cả $b$ lẫn $S$.

**1.3 Phép chọn bằng quét tuyến tính và tìm nhị phân** (`lec-12-topic-04`)

Bài toán mở: tìm bản ghi có ID $= 76766$ trong `instructor`.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.4 Tìm ID 76766 (**ví dụ làm mẫu mạch 2**) | quét: đọc khối 1, 2, 3, 4, dừng ở khối 4: $4 + 4\times0{,}1 = 4{,}4$ ms. Tìm nhị phân: khối giữa 2 (khóa cuối $33456 < 76766$) → khối 3 ($76543 < 76766$) → khối 4, thấy: $3 \times 4{,}1 = 12{,}3$ ms. Kết luận: trên tệp 4 khối, quét thắng vì đọc tuần tự | — | tự tính trên Hình 14.1 |
| Thuật toán 12.5 Quét tuyến tính | đọc lần lượt mọi khối, kiểm từng bản ghi; dừng sớm khi điều kiện bằng trên khóa đã thấy bản ghi; không có "Trường hợp biên." (GC28) | tính đúng: một câu (mọi bản ghi được kiểm) | A1, Hình 15.3 tr. 696; §15.3.1 tr. 695 |
| Thuật toán 12.6 Tìm nhị phân trên khối | tệp tuần tự sắp theo $A$, không có khối tràn (trong "**Giả thiết.**"); giữ đoạn khối $[lo, hi]$; các bước mang nhãn chung của mục 17; "**Trường hợp biên.**": khóa trùng trải qua nhiều khối thì tìm khối đầu chứa $v$ rồi đọc tiếp tuần tự | — | §14.2.2 tr. 628–629 (Hình 15.3 ấn bản 7 không còn dòng này) |
| Mệnh đề 12.7 Tính đúng và chi phí của hai phép chọn | (a) quét: $t_S + b_r\,t_T$; điều kiện bằng trên khóa, vị trí bản ghi phân bố đều trên các khối: kỳ vọng $t_S + \frac{b_r+1}{2}\,t_T$; (b) tìm nhị phân: đúng, và đọc nhiều nhất $\lfloor\log_2 b_r\rfloor + 1 = \lceil \log_2(b_r+1)\rceil$ khối, mỗi khối $t_S + t_T$ | **đầy đủ**: bất biến "nếu $v$ có trong tệp thì nằm ở khối thuộc $[lo, hi]$" với khởi tạo, duy trì, kết thúc (GC29); truy hồi $R(s) \le 1 + R(\lfloor s/2\rfloor)$, $R(0) = 0$ | sách chỉ nêu $\lceil\log_2 b_r\rceil$ (tr. 628), thiếu 1 khi $b_r$ là lũy thừa của 2; so sánh này chỉ ghi ở `review-log.md` (VP18) |
| Ví dụ 12.5 Chi phí trên `takes` | quét 44 ms; tìm nhị phân $\lceil\log_2 401\rceil = 9$ khối, $36{,}9$ ms. Phần tệp chỉ mục $10\,000$ khối của bản trước chuyển sang Ví dụ 12.7 (nơi nó mở chỉ mục nhiều mức); phép quét $1\,004$ ms của tệp đó → Đọc thêm | — | tr. 628–629, 704 |
| Nhận xét 12.8 Giới hạn của tìm nhị phân | giới hạn cụ thể chưa nêu ở bước khác (GC18 bước 7): bản ghi chèn sau vào khối tràn (Hình 13.8, chèn (32222, Verdi, Music, 48000)) làm thứ tự vật lý hỏng; tệp chỉ sắp theo một khóa, nên tìm theo `dept_name` trên tệp sắp theo ID phải quét. Viết ngắn, khoảng 100 từ | — | §13.3.2 tr. 597–599 |

**Câu hỏi tự kiểm tra** của Mục 1: câu 1.1–1.2, mục 16.

Kết mục: trên 400 khối, tìm nhị phân chỉ nhanh hơn quét $44 - 36{,}9 = 7{,}1$ ms vì mỗi lần đọc là ngẫu nhiên; nó cần tệp sắp theo đúng khóa truy vấn và hỏng khi có khối tràn.

Bài tập cuối mục (sách): 12.7 (vì sao không lưu cả tệp lớn trên khối liên tiếp; NB; lời giải chính thức tr. 90). Bài 15.6(a)(b) chuyển xuống cuối Mục 2 vì cần B+-Tree (điều kiện "nếu 15.6 đòi kiến thức Mục 2" của bản trước); ở đó nó là bài trộn Mục 1 và Mục 2 của BT9.

### Mục 2. Chỉ mục có thứ tự và B+-Tree

**2.1 Chỉ mục dày, chỉ mục thưa và chỉ mục nhiều mức** (`lec-12-topic-05`)

Bài toán mở: với `instructor` sắp theo ID, giữ một bảng nhỏ "khóa đầu mỗi khối → số khối" thì tìm 58583 cần đọc mấy khối dữ liệu.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Định nghĩa 12.9 Chỉ mục có thứ tự | mục chỉ mục = (giá trị khóa, con trỏ); các mục sắp theo khóa; chỉ mục phân cụm: tệp sắp theo cùng khóa; chỉ mục không phân cụm: ngược lại. Ngay sau định nghĩa: nhầm lẫn N1 (chỉ mục chính và khóa chính, mục 15), khoảng 80 từ | — | §14.2 tr. 625–626 |
| Định nghĩa 12.10 Chỉ mục dày và chỉ mục thưa | dày: một mục cho mỗi giá trị khóa; thưa: một mục cho một số giá trị (thường mỗi khối một mục) | — | §14.2.1 tr. 626–627, Hình 14.2–14.3 |
| Ví dụ 12.6 Hai chỉ mục trên ID | dày: 12 mục. Thưa với $f_r = 3$: 10101 → khối 1, 22222 → 2, 45565 → 3, 76766 → 4. Tìm 58583: mục lớn nhất $\le 58583$ là 45565, đọc khối 3: một khối dữ liệu | — | tự tính; Hình 14.3 của sách có khối cỡ khác |
| Thuật toán 12.11 Tra chỉ mục thưa | tìm mục có khóa lớn nhất $\le v$; đọc khối nó trỏ tới và quét tiếp theo thứ tự | — | tr. 627 |
| Mệnh đề 12.12 Tính đúng của chỉ mục thưa | "**Giả thiết.**" tệp sắp theo khóa của chỉ mục; "**Kết luận.**" Thuật toán 12.11 tìm được mọi bản ghi khóa $v$. Phản ví dụ có số cho giả thiết dễ bỏ (GC9), cũng là phần "vì sao sai" của nhầm lẫn N2 (mục 15): chỉ mục thưa theo `dept_name` trên tệp sắp theo ID có các mục (Biology, 4), (Comp. Sci., 1), (Comp. Sci., 3), (Physics, 2); tìm Finance: mục lớn nhất $\le$ Finance là (Comp. Sci., 3), quét từ khối 3 thấy Singh nhưng bỏ sót Wu ở khối 1 | **đầy đủ** (ngắn) | tr. 627, 631 |
| Ví dụ 12.7 Chỉ mục lớn | $10^6$ bản ghi, 100 mục mỗi khối: chỉ mục $10\,000$ khối, tìm nhị phân $\lceil\log_2 10\,001\rceil = 14$ lần đọc ngẫu nhiên, $57{,}4$ ms; thêm mức ngoài thưa: 100 khối; mức trên cùng: 1 khối; tra cứu 3 lần đọc. Dãy $10^8$ bản ghi ($10^6$, $10^4$, $100$, $1$ khối) → Đọc thêm | — | §14.2.2 tr. 628–630 |
| Định nghĩa 12.13 Chỉ mục nhiều mức | chỉ mục thưa trên chính tệp chỉ mục; mỗi mức đọc một khối | — | tr. 629, Hình 14.5 |
| Nhận xét 12.14 Chỉ mục phụ và chi phí cập nhật | phần "cách hiểu đúng" của N2: chỉ mục không phân cụm phải dày (Hình 14.6, `dept_name`); mỗi lần chèn hoặc xóa bản ghi phải sửa mọi chỉ mục. Gộp với N2 thành một khối, không lặp phản ví dụ của Mệnh đề 12.12 | — | §14.2.3–14.2.4 tr. 630–633 |

Nối: chỉ mục nhiều mức tra cứu bằng số mức (3 khối với $10^6$ bản ghi), nhưng là cấu trúc tĩnh: chèn nhiều làm khối chỉ mục tràn như tệp tuần tự.

**2.2 Cấu trúc B+-Tree và cận chiều cao** (`lec-12-topic-06`)

Bài toán mở (GC18 bước 1, khái niệm trọng tâm K1, mục 3.2): cần một chỉ mục nhiều mức tự giữ cân bằng khi chèn, với mọi nút nằm trong một khối. Trực quan (bước 2) theo mục 3.2, nói thẳng, không lời mở cố định.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Định nghĩa 12.15 B+-Tree | nút chứa tối đa $n$ con trỏ $P_1, \dots, P_n$ và $n-1$ khóa $K_1 < \dots < K_{n-1}$; lá: $\lceil (n-1)/2\rceil$ tới $n-1$ khóa, $P_n$ trỏ lá kế tiếp; nút trong không phải gốc: $\lceil n/2\rceil$ tới $n$ con; gốc: ít nhất 2 con (trừ khi cây chỉ có một nút); mọi lá cùng độ sâu; tính chất khoảng: mọi khóa trong cây con $P_i$ thỏa $K_{i-1} \le$ khóa $< K_i$. Định nghĩa có từ ba điều kiện trở lên nên viết thành danh sách có nhãn đậm (GC13); chiều cao $h_i$ là số nút trên đường gốc–lá, nêu trong định nghĩa (thay nhãn "Điều kiện áp dụng." của bản trước); $N$ (số mục ở các lá) gọi tên tại đây | — | §14.3.1 tr. 634–637, Hình 14.7 |
| Ví dụ 12.8 Cây `instructor` khóa `name`, $n = 4$ | gốc [Mozart]; nút trong [Einstein \| Gold], [Srinivasan]; lá [Brandt, Califieri, Crick], [Einstein, El Said], [Gold, Katz, Kim], [Mozart, Singh], [Srinivasan, Wu]; chỉ từng điều kiện của Định nghĩa 12.15 được thỏa ở đâu (lá 2–3 khóa, nút trong 2–4 con, gốc 2 con, ba mức). Phi ví dụ vi phạm đúng tính chất khoảng (mục 3.2, K1) đặt ngay sau, kèm hình | — | Hình 14.9 tr. 636 (chỉ lấy cấu trúc; lương in trong hình khác Hình 14.1) |
| Định lý 12.16 Cận chiều cao | "**Giả thiết.**" $n \ge 4$, $N \ge 2$. "**Kết luận.**" $h_i \le \lceil \log_{\lceil n/2\rceil} N\rceil$. Sau chứng minh: phản ví dụ có số cho giả thiết dễ bỏ $n \ge 4$ (GC9): $n = 3$, gốc 2 con, hai nút trong 2 con, bốn lá 1 khóa: $N = 4$, $h_i = 3 > \lceil\log_2 4\rceil = 2$. Không viết nhãn "Phạm vi." cho phản ví dụ này (GC21) | **đầy đủ**: cây có $h_i \ge 2$ mức có ít nhất $2\lceil n/2\rceil^{h_i-2}$ lá, mỗi lá ít nhất $\lceil (n-1)/2\rceil$ khóa; $2\lceil (n-1)/2\rceil > \lceil n/2 \rceil$ khi $n \ge 4$ nên $N > \lceil n/2\rceil^{h_i-1}$; trường hợp $h_i = 1$ dùng $N \ge 2$. Các bước có nhãn đậm theo điều bước thiết lập (GC22) | tr. 639 (sách không nêu điều kiện; so sánh chỉ ở `review-log.md`); PTN §2.2 số 3 |
| Ví dụ 12.9 Cận chiều cao bằng số | $n = 100$, $N = 10^6$: $50^3 < 10^6 < 50^4$ nên $h_i \le 4$; cây nhị phân cân bằng cần khoảng 20 mức. Cây Ví dụ 12.8: cận $\lceil\log_2 12\rceil = 4$, thực tế 3 | — | tr. 640 |

Nối: một triệu khóa nằm trong cây cao 4 nút; số nút trên đường đi, không phải số khóa, quyết định chi phí tra cứu.

**2.3 Truy vấn điểm và truy vấn khoảng trên B+-Tree** (`lec-12-topic-07`)

Bài toán mở: tìm giảng viên tên Katz, rồi mọi giảng viên có tên trong khoảng từ El Said tới Kim, trên cây Ví dụ 12.8.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.10 Tìm Katz (vết chạy tay đứng trước Thuật toán 12.17, GC-DSFA-9) | gốc [Mozart]: Katz < Mozart → trái; [Einstein \| Gold]: Katz $\ge$ Gold → $P_3$; lá [Gold, Katz, Kim]: thấy. 3 nút + 1 khối bản ghi: $4 \times 4{,}1 = 16{,}4$ ms. Mỗi dòng của vết mang nhãn bước "chọn con" hoặc "tìm trong lá" của mục 17 | — | tự tính |
| Thuật toán 12.17 Tìm một khóa (`find`) | từ gốc, tại mỗi nút trong chọn con trỏ theo tính chất khoảng (khóa nhỏ nhất $K_i \ge v$; bằng thì sang phải); tới lá, tìm $v$; nhãn bước ở mục 17 | tính đúng gộp vào Mệnh đề 12.19(a), bất biến ở mục 17 | Hình 14.11 tr. 638 |
| Ví dụ 12.11 Tên từ El Said tới Kim (vết chạy tay đứng trước Thuật toán 12.18) | khoảng $[lb, ub]$ gọi tên tại đây. Đường: gốc → [Einstein \| Gold] → lá [Einstein, El Said] (xuất El Said) → lá [Gold, Katz, Kim] (xuất cả ba) → lá [Mozart, Singh] (Mozart > Kim, dừng). 5 nút; $m = 4$; cận $3 + \lfloor 4/2\rfloor + 1 = 6$. Phần "tìm lá đầu" là một dòng dẫn bước của Ví dụ 12.10, không giải lại | — | tự tính |
| Thuật toán 12.18 Tìm khoảng (`findRange`) | tìm lá chứa khóa nhỏ nhất $\ge lb$; đi theo con trỏ lá kế tiếp, xuất khóa tới khi gặp khóa $> ub$ hoặc hết lá. Đổi tên "$n$ = số khóa trong $C$" của Hình 14.12 để không đè $n$ của cây; nhãn bước ở mục 17 | — | Hình 14.12 tr. 639 |
| Mệnh đề 12.19 Tính đúng và chi phí tra cứu | (a) `find` tới đúng lá duy nhất có thể chứa $v$; `findRange` xuất đúng các khóa trong $[lb, ub]$; (b) truy vấn điểm trên khóa: $h_i$ nút + 1 khối bản ghi, $(h_i+1)(t_T + t_S)$; (c) truy vấn khoảng: số nút đọc $\le h_i + \lfloor m/\lceil (n-1)/2\rceil\rfloor + 1$; cộng khối bản ghi: chỉ mục phân cụm $t_S + b\,t_T$ cho $b$ khối liền nhau, chỉ mục không phân cụm $m$ lần đọc ngẫu nhiên | **đầy đủ**: (a) quy nạp theo mức dùng tính chất khoảng; lá nối theo thứ tự tăng. (c) các lá đọc là một dãy liên tiếp; mọi lá ở giữa (không phải đầu, không phải cuối) chỉ chứa khóa khớp và có ít nhất $\lceil (n-1)/2\rceil$ khóa, nên số lá $j$ thỏa $(j-2)\lceil (n-1)/2\rceil \le m$ | A2–A4 Hình 15.3 tr. 696; tr. 638–640. Sách dùng $\lceil M/(n/2)\rceil + 1$ lá thêm, sai khi $n$ lẻ (PTN §2.2 số 4; phản ví dụ $n = 5$, $m = 10$: 6 lá) |
| Ví dụ 12.12 Chi phí trên `takes` | chỉ mục phân cụm theo ID, $h_i = 4$: $(4+1) \times 4{,}1 = 20{,}5$ ms so với quét 44 ms; ba mức trên đã ở bộ đệm: $2 \times 4{,}1 = 8{,}2$ ms | — | tr. 705; giả thiết bộ đệm tr. 694–695 |
| Nhận xét 12.20 (Trong thực hành; khối "Trong thực hành" duy nhất của Mục 2) | nút trong của cây lớn nằm sẵn trong bộ đệm nên một truy vấn điểm tốn 1–2 lần đọc; dùng ở Ví dụ 12.12 và Tình huống 12.1. Phần "chỉ mục không phân cụm thua quét khi $m$ lớn" của bản trước chuyển thành nhầm lẫn N3 | — | tr. 649 |
| Nhận xét (nhầm lẫn N3, mục 15) Chỉ mục và quét | đặt sau Mệnh đề 12.19(c): cách hiểu sai, vì sao sai (mỗi bản ghi khớp qua chỉ mục không phân cụm là một lần đọc ngẫu nhiên: $(h_i + m)(t_S + t_T)$ so với $t_S + b_r\,t_T$), cách hiểu đúng. Viết bằng ký hiệu; số của `takes` ($m = 2\,000$, hòa vốn $m \le 6$) để ở Tình huống 12.3, tình huống đó dẫn ngược số hiệu nhận xét này (GC14) | — | tr. 696–698 (A4: "could become even worse than that of linear search") |

Nối: cùng một cây trả lời cả truy vấn điểm lẫn truy vấn khoảng, với chi phí $h_i$ cộng số lá chứa kết quả.

**2.4 Chèn và tách nút** (`lec-12-topic-08`)

Bài toán mở: thêm giảng viên Adams; lá [Brandt, Califieri, Crick] đã đủ $n - 1 = 3$ khóa.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.13 Chèn Adams (chạy tay một bước trước thuật toán; ví dụ giải đủ đầu tiên của thủ tục chèn, GC23) | 4 khóa Adams, Brandt, Califieri, Crick; lá cũ giữ $\lceil n/2\rceil = 2$: [Adams, Brandt]; lá mới [Califieri, Crick]; chép khóa nhỏ nhất Califieri lên cha: [Califieri \| Einstein \| Gold], 4 con, chưa tràn. Các dòng mang nhãn "tìm lá", "tách lá" của mục 17 | — | Hình 14.13–14.14 tr. 642 |
| Thuật toán 12.21 Chèn vào B+-Tree | tìm lá; còn chỗ thì chèn; lá đầy thì tách (lá trái giữ $\lceil n/2\rceil$ khóa, khóa nhỏ nhất của lá phải **chép** lên cha); nút trong đầy thì tách ($n + 1$ con trỏ: trái giữ $\lceil (n+1)/2\rceil$, khóa $K_{\lceil (n+1)/2\rceil}$ **chuyển** lên cha, phải giữ phần còn lại); gốc tách thì tạo gốc mới. Nhãn bước và bất biến của vòng đi lên ở mục 17 | — | Hình 14.16–14.17 tr. 643–644 |
| Mệnh đề 12.22 Tính đúng của phép chèn | sau chèn cây vẫn là B+-Tree: (a) thứ tự khóa và tính chất khoảng giữ nguyên; (b) độ đầy: hai lá được $\lceil n/2\rceil$ và $\lfloor n/2\rfloor = \lceil (n-1)/2\rceil$ khóa; hai nút trong được $\lceil (n+1)/2\rceil$ và $\lfloor (n+1)/2\rfloor = \lceil n/2\rceil$ con; (c) cân bằng: độ sâu mọi lá chỉ tăng khi gốc tách, và tăng cùng lúc | **đầy đủ**; các bước chứng minh gọi theo nhãn "tách lá", "tách nút trong", "tạo gốc mới" (GC29) | sách chỉ có giả mã; PTN §2.1 |
| Ví dụ 12.14 Chèn Lamport sau Adams (**ví dụ làm mẫu mạch 3**; ví dụ rút dần, mục 18) | lá [Gold, Katz, Kim] đầy → [Gold, Katz], [Kim, Lamport], chép Kim lên cha; cha [Califieri \| Einstein \| Gold] đã 4 con → 5 con trỏ; trái giữ 3 con trỏ: [Califieri \| Einstein]; Gold chuyển lên gốc; phải [Kim]; gốc thành [Gold \| Mozart]. Kiểm độ đầy từng nút. Bước "tách lá" để người đọc làm, lời giải trong khối `solution` gập ngay sau ví dụ; bước "tách nút trong" giải đủ | — | Hình 14.15 tr. 643 [tính lại ✓] |
| Mệnh đề 12.23 Chi phí chèn | đọc $h_i$ nút; ghi nhiều nhất $2h_i + 1$ nút (mỗi mức tách ghi 2 nút, gốc mới thêm 1) | **đầy đủ** (đếm) | tr. 647 chỉ "tỉ lệ với $\log_{\lceil n/2\rceil} N$" |
| Nhận xét 12.24 | → Đọc thêm (tiểu mục "B-Tree, nạp hàng loạt và độ đầy nút"): Mục 2 chỉ giữ một khối "Trong thực hành" (Nhận xét 12.20); Bài tập 14.7 tự mang câu hỏi về độ đầy lá | — | tr. 649; PE 14.7 tr. 680 |

**Câu hỏi tự kiểm tra** của Mục 2: câu 2.1–2.3, mục 16 (câu 2.1 về một bước của chứng minh Định lý 12.16).

Kết mục: B+-Tree giữ chi phí $O(h_i)$ cho tra cứu và chèn khi tệp lớn dần; truy vấn điểm vẫn đọc $h_i + 1 = 5$ khối trên `takes` khi không có bộ đệm.

Bài tập cuối mục (sách): 14.18 (các bước tìm khóa 11 và khoảng $[7, 17]$ trên cây của 14.3; tự viết lời giải; bài tương tự sau Ví dụ 12.10–12.11, BT2); 14.7 (độ đầy lá khi chèn tăng dần; lời giải chính thức tr. 104); 15.6(a)(b) (phép chọn có phủ định với B+-Tree trên `branch_city`; tự viết lời giải; không dùng câu (c) vì lời giải chính thức sai dấu, PTN §2.2 số 14; bài trộn Mục 1–2 của BT9).

### Mục 3. Chỉ mục băm

**3.1 Băm tĩnh và tràn thùng** (`lec-12-topic-09`)

Bài toán mở: truy vấn điểm theo ID trên `takes` đọc 5 khối với B+-Tree; nếu tính thẳng được số khối chứa bản ghi từ giá trị khóa thì chỉ đọc 1 khối.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Định nghĩa 12.25 Chỉ mục băm và tràn thùng | nhắc hàm băm, thùng, chỉ mục băm (Định nghĩa 01.8); thùng là một hoặc vài khối; thùng đầy thì nối thùng tràn thành chuỗi tràn; $n_B = (n_r/f_r)(1+d)$, $d \approx 0{,}2$ | — | §14.5 tr. 658–660; §24.5.1 tr. 1190–1194 |
| Ví dụ 12.15 Chỉ mục băm theo ID | $h$ = tổng chữ số mod 8, 8 thùng, mỗi thùng 2 mục: thùng 0 {76766}; 1 {45565, 76543}; 2 {22222}; 3 {10101}; 4 rỗng; 5 {15151, 33456} và thùng tràn {58583, 98345}; 6 {83821}; 7 {12121, 32343}. Tìm 98345: 2 lần đọc; tìm 22222: 1 lần | — | Hình 24.6 tr. 1191 [tính lại ✓ cả 12 tổng chữ số]; sách in ID Gold là 33465 và văn bản nói "ba khóa", dùng ID của Hình 14.1 |
| Thuật toán 12.26 Tra cứu và chèn trên băm tĩnh | tính $h(v)$, đọc thùng và chuỗi tràn; chèn vào khối cuối còn chỗ, hết chỗ thì thêm thùng tràn | — | tr. 1190–1192 |
| Mệnh đề 12.27 Tính đúng và chi phí băm tĩnh | (a) mọi bản ghi khóa $v$ nằm trong chuỗi của thùng $h(v)$; (b) tra cứu đọc $1 + c$ khối, $c$ là số thùng tràn của chuỗi; xấu nhất $\lceil n_r/f_r\rceil$ khối khi mọi khóa rơi vào một thùng; (c) "**Giả thiết.**" băm đều; "**Kết luận.**" số bản ghi kỳ vọng mỗi thùng là $n_r/n_B = f_r/(1+d) < f_r$ (kỳ vọng, không phải xấu nhất; GC21) | (a)(b) **đầy đủ**; (c) **phác**, dựa kỳ vọng tuyến tính như bảng băm dùng chuỗi (tiên quyết 3) | sách chỉ "average-case constant" tr. 1194 |
| Ví dụ 12.16 `takes` | $n_B = 400 \times 1{,}2 = 480$; trung bình $10\,000/480 \approx 20{,}8 < 25$ bản ghi mỗi thùng; tra cứu $4{,}1$ ms so với $20{,}5$ ms của B+-Tree. Viết gọn, vài dòng | — | tự tính |
| Nhận xét 12.28 (Trong thực hành; khối duy nhất của Mục 3) | tràn do nhiều bản ghi cùng khóa hoặc hàm băm phân bố lệch; dùng ở Ví dụ 12.18 (ba bản ghi Comp. Sci. cùng giá trị băm, luật dừng) và Bài tập 24.13. Câu Bloom Filter → Đọc thêm (O7 giữ một câu, nay ở vùng đọc thêm) | — | tr. 1192–1193 |

Nối: $n_B$ cố định khi tạo chỉ mục; nếu `takes` tăng lên $100\,000$ bản ghi mà vẫn 480 thùng thì mỗi chuỗi trung bình $\lceil 208{,}3/25\rceil = 9$ khối.

**3.2 Băm mở rộng** (`lec-12-topic-10`)

Bài toán mở (GC18 bước 1, khái niệm trọng tâm K2, mục 3.2): con số 9 khối mỗi chuỗi ở cuối 3.1; băm lại toàn bộ tệp với $n_B$ mới phải đọc và ghi mọi khối. Cần số thùng tăng dần, mỗi lần chỉ tách một thùng. Trực quan (bước 2) theo mục 3.2. Thứ tự: Ví dụ 12.17 (vết chạy tay) → Định nghĩa 12.29 với ví dụ và phi ví dụ → Thuật toán 12.31 → Mệnh đề 12.30 và chứng minh → Ví dụ 12.18 → Mệnh đề 12.32. Thuật toán đứng trước mệnh đề bất biến để chứng minh quy nạp dẫn các bước của nó mà không dẫn tới khối phía sau (GC3); người soạn đánh số lại theo thứ tự này.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.17 Ba lần chèn đầu (chạy tay trước định nghĩa) | khóa `dept_name`, thùng chứa 2 bản ghi, 4 bit đầu của giá trị băm 32 bit: Biology 0010, Comp. Sci. 1111, Elec. Eng. 0100, Finance 1010, History 1100, Music 0011, Physics 1001. Srinivasan, Wu vào một thùng; Mozart làm tràn: dùng 1 bit đầu, thùng 0 [Mozart], thùng 1 [Srinivasan, Wu] | — | Hình 24.9 tr. 1198; Hình 24.10–24.11 tr. 1199 |
| Định nghĩa 12.29 Bảng địa chỉ thùng, độ sâu toàn cục và cục bộ | bảng $2^g$ mục đánh chỉ số bằng $g$ bit đầu của $h(v)$; thùng $j$ có độ sâu cục bộ $g_j \le g$; số mục trỏ tới thùng $j$ là $2^{g - g_j}$; $g$, $g_j$ gọi tên, kiểu, miền tại đây (GC7). Ngay sau: ví dụ (trạng thái cuối Ví dụ 12.17) và phi ví dụ vi phạm đúng (I3) theo mục 3.2, K2 | — | §24.5.2 tr. 1195–1196, Hình 24.8 |
| Mệnh đề 12.30 Bất biến của băm mở rộng | "**Giả thiết.**" bảng tạo rỗng với $g = 0$ và chỉ thay đổi bằng Thuật toán 12.31; "**Kết luận.**" (I1) $g_j \le g$; (I2) các mục trỏ tới thùng $j$ là đúng $2^{g-g_j}$ mục liên tiếp chung $g_j$ bit đầu; (I3) mọi bản ghi trong thùng $j$ có $g_j$ bit đầu của giá trị băm bằng tiền tố đó. Hệ quả: tra cứu đúng. | **đầy đủ**: quy nạp theo số lần chèn, xét hai trường hợp "nhân đôi bảng" và "tách thùng" (nhãn mục 17) | sách chỉ nêu $2^{i - i_j}$ tr. 1196; PTN §2.1 |
| Thuật toán 12.31 Chèn vào bảng băm mở rộng | thùng còn chỗ: chèn. Thùng đầy: (i) **luật dừng**: nếu mọi bản ghi của thùng cùng bản ghi mới có chung giá trị băm 32 bit, hoặc $g_j = 32$, thêm thùng tràn rồi dừng; (ii) $g_j = g$: nhân đôi bảng, $g \leftarrow g + 1$; (iii) tạo thùng mới, tăng $g_j$, chia lại các mục bảng và băm lại các bản ghi của thùng $j$; thử chèn lại. Nhãn bước ở mục 17 | dừng: mỗi lần thử lại $g_j$ tăng 1 và $g_j \le 32$ | tr. 1197–1198; luật dừng: tr. 1201–1202 và slide ch24 tr. 43 (văn bản thuật toán của sách thiếu; so sánh chỉ ở `review-log.md`) |
| Ví dụ 12.18 Chèn Einstein, El Said, Gold, Katz (**ví dụ làm mẫu mạch 4**; ví dụ rút dần, mục 18) | mở bằng đoạn "Dữ kiện" chép trạng thái cuối Ví dụ 12.17 và bảng bốn bit đầu của bảy khoa (GC23). Einstein (1001) → thùng 1 đầy, $g_j = g = 1$: nhân đôi, $g = 2$: 10 [Wu, Einstein], 11 [Srinivasan], 00 và 01 cùng trỏ [Mozart]. El Said (1100) → 11 [Srinivasan, El Said]. Gold (1001) → 10 đầy, $g_j = g = 2$: nhân đôi, $g = 3$: 100 [Einstein, Gold], 101 [Wu]. Katz (1111) → 11x đầy, $g_j = 2 < g = 3$: tách không nhân đôi: 110 [El Said], 111 [Srinivasan, Katz]. Bước chèn Gold để người đọc làm (lời giải trong khối `solution` gập ngay sau ví dụ); Einstein và Katz giải đủ. Ghi chú viết tiếp năm bản ghi còn lại thành một đoạn ngắn: Califieri, Singh, Crick không tràn; Brandt là bản ghi Comp. Sci. thứ ba, cùng giá trị băm 32 bit với hai bản ghi trong thùng → luật dừng, thùng tràn; Kim (0100) làm tách 0xx thành 00 [Mozart, Crick] và 01 [Kim] | — | Hình 24.12–24.16 tr. 1200–1202 [tính lại ✓ cả 12 lần chèn] |
| Mệnh đề 12.32 Chi phí của băm mở rộng | bảng trong bộ nhớ (trong "**Giả thiết.**"): tra cứu 1 lần đọc thùng; chèn không tách: 1 đọc, 1 ghi; tách: băm lại chỉ $\le f_r + 1$ bản ghi của một thùng, ghi 2 thùng; nhân đôi: ghi lại $2^{g+1}$ mục bảng | **đầy đủ** (đếm) | tr. 1198, 1202–1203 |
| Nhận xét 12.33 | bỏ thành khối riêng: "bảng địa chỉ thùng có thể lớn hơn bộ nhớ khi $g$ lớn" vào câu nối cuối 3.2; băm tuyến tính và việc xóa, gộp thùng, thu nhỏ bảng (Bài tập 24.8–24.9) → Đọc thêm | — | tr. 1198, 1203 |

Nối: băm mở rộng giữ tra cứu một lần đọc khi tệp tăng, với cái giá là bảng địa chỉ thùng (có $2^g$ mục, có thể vượt bộ nhớ khi $g$ lớn) và trường hợp nhiều bản ghi cùng giá trị băm.

**3.3 Chỉ mục có thứ tự và chỉ mục băm** (`lec-12-topic-11`)

Bài toán mở: truy vấn lương từ 60 000 tới 80 000 trên một chỉ mục băm theo `salary`: hàm băm rải các giá trị kề nhau ra các thùng khác nhau.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Nhận xét (nhầm lẫn N4, mục 15) Chỉ mục băm và truy vấn khoảng | mở tiểu mục, ngay sau bài toán: cách hiểu sai, vì sao sai trên Ví dụ 12.15 (khoảng ID từ 10 000 tới 20 000 gồm 10101, 12121, 15151, rơi vào thùng 3, 7, 5 [tính lại ✓]; hàm băm không cho biết thùng nào chứa giá trị của khoảng, nên phải đọc mọi thùng), cách hiểu đúng (B+-Tree, Mệnh đề 12.19). Số chi phí $480 \times 4{,}1 = 1\,968$ ms để ở Tình huống 12.2 | — | tr. 1190–1191 ("cannot efficiently answer range queries … no simple notion of next bucket in sorted order"); §24.5.3 tr. 1203 |
| Nhận xét 12.34 So sánh theo loại truy vấn | bảng bốn hàng: truy vấn bằng ($h_i + 1$ so với 1 lần đọc); truy vấn khoảng (B+-Tree theo Mệnh đề 12.19; chỉ mục băm đọc mọi $n_B$ thùng, dẫn nhầm lẫn N4 ở trên, không giải thích lại); tệp tăng (B+-Tree tự cân bằng, băm tĩnh chuỗi dài, băm mở rộng tách thùng); xóa khi khóa trùng nhiều | — | §24.5.3 tr. 1202–1203 |

**Câu hỏi tự kiểm tra** của Mục 3: câu 3.1–3.2, mục 16 (câu 3.1 về một bước của chứng minh Mệnh đề 12.30).

Kết mục: cả hai loại chỉ mục phục vụ một thuộc tính; truy vấn hội trên hai thuộc tính phải dùng hai chỉ mục rồi giao hai tập con trỏ (A9, tr. 699–700).

Bài tập cuối mục (sách): 24.13 (nguyên nhân tràn thùng; tự viết lời giải); 13.5 (cấu trúc trong bộ nhớ để biết một khối có ở bộ đệm; lời giải chính thức tr. 95). Bài 24.14 (vì sao băm không hợp truy vấn khoảng) bỏ khỏi ghi chú: nhầm lẫn N4 đã trả lời đúng câu hỏi của bài, giữ bài thì lời giải lặp đoạn N4.

### Mục 4. Bitmap Index và chỉ mục đảo

**4.1 Bitmap Index** (`lec-12-topic-12`)

Bài toán mở (GC18 bước 1, khái niệm trọng tâm K3, mục 3.2): chọn giảng viên khoa Finance có lương 80 000 (DSC §14.6.1, tr. 661). Chỉ mục trên `dept_name` trả 2 bản ghi (Wu, Singh), chỉ mục trên `salary` trả 2 bản ghi (Singh, Kim); mỗi chỉ mục đọc riêng rồi giao hai tập con trỏ. Với $10^6$ bản ghi và vài khoa, mỗi tập con trỏ có hàng trăm nghìn phần tử. Trực quan (bước 2) theo mục 3.2.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.19 Finance và lương 80 000 (dẫn nhập; ví dụ giải đủ đầu tiên của phép AND, GC23) | đánh số bản ghi 1–12 theo Hình 14.1; Finance: 010000001000; lương 80 000: 000000001001; AND: 000000001000, bản ghi 9 (Singh) | — | tự tính trên Hình 14.1 |
| Định nghĩa 12.35 Bitmap và Bitmap Index | bản ghi đánh số liên tiếp, đổi được số thứ tự thành (khối, vị trí); bitmap $B_a$ của giá trị $a$ có $n_r$ bit, một bit cho mỗi bản ghi; Bitmap Index của $A$ là tập $B_a$ với mọi giá trị $a$; bitmap tồn tại $E$ (gọi tên tại đây); bitmap cho giá trị rỗng. Ngay sau Ví dụ 12.20: phi ví dụ "bitmap theo khối" (mục 3.2, K3) | — | §14.9 tr. 670–672, Hình 14.28; §24.3 tr. 1182–1185 |
| Ví dụ 12.20 Bitmap của `instructor` | `dept_name`: Comp. Sci. 100000100010; Physics 000101000000; Finance 010000001000; History 000010010000; Music 001000000000; Biology 000000000100; Elec. Eng. 000000000001. Lương hai khoảng: dưới 80 000: 101010110100; từ 80 000: 010101001011. Kiểm: mỗi cột có đúng một bit 1 trong mỗi nhóm. Câu chỉ điều kiện của Định nghĩa 12.35 được thỏa ở đâu (GC9). Không nhắc ví dụ `instructor_info` của sách (câu so sánh nguồn, GC17) | — | tự tính trên Hình 14.1 |
| Thuật toán 12.36 Phép toán trên bitmap | AND, OR từng từ máy; NOT: $\overline{B_a} \wedge E$ (và loại bitmap rỗng nếu có); đếm bit 1 bằng bảng 256 phần tử tra theo từng byte; đổi bit 1 thành con trỏ bản ghi. Nhãn bước ở mục 17 | tính đúng: từng bit, một câu | tr. 1184–1185 |
| Ví dụ 12.21 Ba truy vấn bitmap (**ví dụ làm mẫu mạch 5**; ví dụ rút dần, mục 18) | (a) Comp. Sci. OR Physics: 100101100010. (b) AND với lương từ 80 000: 000101000010 → Einstein, Gold, Brandt; đếm 3. (c) xóa bản ghi 4: $E$ = 111101111111; NOT Comp. Sci. = 011111011101; AND $E$: 011011011101; đếm 8 = 11 bản ghi còn lại − 3 Comp. Sci. Câu (b) để người đọc làm, lời giải gập ngay sau ví dụ; (a) và (c) giải đủ | — | tự tính [tính lại ✓]. Ví dụ không dùng bốn khoảng lương của Bài tập 14.13, để bài đó còn nguyên cho recitation |
| Mệnh đề 12.37 Kích thước và chi phí của Bitmap Index | (a) thuộc tính có $a$ giá trị: $a\,n_r$ bit, cộng $n_r$ bit của $E$; (b) AND hoặc OR hai bitmap: $\lceil n_r/w\rceil$ lệnh từ máy, đọc $\lceil n_r/(8 \cdot 4096)\rceil$ khối mỗi bitmap; (c) đếm: $\lceil n_r/8\rceil$ lần tra bảng. Sau chứng minh, một câu số với `takes`: $n_r = 10\,000$, $w = 32$: $313$ lệnh mỗi phép AND, bitmap $1\,250$ byte trong một khối [tính lại ✓] | **đầy đủ** (đếm) | tr. 1184–1185 |
| Ví dụ 12.22 Số liệu sách | → Đọc thêm (tiểu mục "SSD và số liệu quy mô lớn"): $n_r = 10^6$, $w = 32$: $31\,250$ lệnh; một bitmap $125\,000$ byte, 31 khối 4 KB; bản ghi 100 byte: một bitmap bằng $1/800$ quan hệ [tính lại ✓]. Câu "sách ghi 128 KB" chỉ ở `review-log.md` (VP18) | — | tr. 1184 |
| Nhận xét 12.38 (Trong thực hành; khối duy nhất của Mục 4) | danh sách số thứ tự 64 bit gọn hơn bitmap khi ít hơn 1/64 số bản ghi khớp; Bitmap Index hợp với thuộc tính ít giá trị; trên khóa duy nhất thì tốn chỗ; dùng ở Tình huống 12.4 | — | tr. 1186 |

Nối: bitmap biến truy vấn nhiều điều kiện thành vài phép toán từ máy, nhưng mỗi giá trị cần một véc-tơ $n_r$ bit; một kho văn bản có hàng trăm nghìn từ khác nhau, mỗi từ chỉ có trong ít tài liệu.

**4.2 Chỉ mục đảo và trộn danh sách đảo** (`lec-12-topic-13`)

Bài toán mở (GC18 bước 1, khái niệm trọng tâm K4, mục 3.2): kho tài liệu và truy vấn "tài liệu chứa cả data và clean"; quét mọi tài liệu đọc toàn bộ kho cho mỗi truy vấn. Trực quan (bước 2) theo mục 3.2.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.23 Ba tài liệu | tài liệu 1 "data clean", 2 "data base", 3 "clean base"; danh sách: $L(\text{data}) = [1, 2]$, $L(\text{clean}) = [1, 3]$, $L(\text{base}) = [2, 3]$ | — | Bài tập 10.13 tr. 515 |
| Định nghĩa 12.39 Chỉ mục đảo | ánh xạ từ khóa $x$ → danh sách đảo $L(x)$ các định danh tài liệu chứa $x$, tăng nghiêm ngặt; truy vấn hội, tuyển, phủ định (hiệu). $L(x)$ gọi tên tại đây. Ngay sau: câu chỉ Ví dụ 12.23 thỏa định nghĩa ở đâu, rồi phi ví dụ $L(\text{data}) = [2, 1]$ (mục 3.2, K4). Một câu móc nối (GC14): từ điển từ khóa lưu bằng một B+-Tree theo từ khóa, mỗi mục trỏ tới vị trí danh sách trên đĩa (thay Nhận xét 12.44) | — | §31.5 Ch.31 tr. 13–14; Note 15.1 tr. 721; §8.3.1 tr. 383 |
| Ví dụ 12.24 Ba truy vấn (vết chạy tay đứng trước Thuật toán 12.40; ví dụ rút dần, mục 18) | data AND clean: so 1 = 1 → xuất 1; 2 < 3 → tăng; hết → {1}. data OR base: {1, 2, 3}. data AND NOT clean: {2}. Bảng vết có cột $i$, $j$, $L_1[i]$, $L_2[j]$, xuất (GC29). Câu OR để người đọc làm, lời giải gập ngay sau ví dụ; AND và AND NOT giải đủ | — | tự tính trên Bài tập 10.13 |
| Thuật toán 12.40 Trộn hai danh sách đã sắp | hai con trỏ; giao: xuất khi bằng, tăng cả hai; hợp: xuất phần tử nhỏ hơn; hiệu $L_1 \setminus L_2$. Nhãn bước ở mục 17 | — | Note 15.1 tr. 721; §15.6.3 tr. 720 |
| Mệnh đề 12.41 Tính đúng và chi phí trộn | bất biến: mọi phần tử nhỏ hơn cả hai con trỏ đã được xử lý đúng (khởi tạo, duy trì, kết thúc; GC29); $\lvert L_1\rvert + \lvert L_2\rvert$ phép so sánh; I/O: $b_1 + b_2$ lần truyền và 2 lần định vị, với "mỗi danh sách lưu liền nhau trên đĩa" trong "**Giả thiết.**" | **đầy đủ** | chi phí trộn $b_r + b_s$ tr. 720 |

Thứ tự đổi so với bản trước: Ví dụ 12.24 (vết chạy tay) đứng trước Thuật toán 12.40 theo GC-DSFA-9.

Nối: hai từ khóa trộn trong thời gian tuyến tính theo tổng độ dài hai danh sách; truy vấn nhiều từ khóa với ngưỡng cần trộn $q$ danh sách một lúc.

**4.3 Ít nhất $k$ trong $q$ từ khóa** (`lec-12-topic-14`)

Bài toán mở: tìm tài liệu chứa ít nhất 2 trong 3 từ data, clean, base.

| Khối | Vai trò | Mức chứng minh | Nguồn |
|---|---|---|---|
| Ví dụ 12.25 Ba từ khóa, $k = 2$ (vết chạy tay đứng trước Thuật toán 12.42; ví dụ giải đủ đầu tiên của thủ tục) | lấy ra 1, 1 (data, clean) → đếm 2, xuất 1; 2, 2 → xuất 2; 3, 3 → xuất 3; kết quả {1, 2, 3}; với $k = 3$: rỗng. Bảng vết có cột "đống", "lấy ra", "đếm", "xuất" mang tên biến của giả mã | — | tự tính trên Bài tập 10.13 |
| Thuật toán 12.42 Ít nhất $k$ trong $q$ bằng đống | đống nhỏ nhất (Bài 10) giữ phần tử đầu của mỗi danh sách; lấy ra liên tiếp các phần tử bằng nhau, đếm; đếm $\ge k$ thì xuất; đẩy phần tử kế của danh sách vừa lấy. $k$ và $T$ gọi tên tại đây; nhãn bước ở mục 17 | — | PE 15.13 = Ch.31 Bài tập 31.2; Note 15.1 ("easily modified") |
| Mệnh đề 12.43 Tính đúng và chi phí | định danh lấy ra theo thứ tự không giảm, mọi lần xuất hiện của một định danh lấy ra liền nhau, số đếm bằng số danh sách chứa nó; $O(q + T \log q)$ phép toán; I/O $\sum_i b_i$ lần truyền, $q$ lần định vị | **đầy đủ**; bất biến của vòng lặp ở mục 17 | lời giải chính thức 15.13 (tr. 118–119) đếm bằng danh sách đếm, $\le q \cdot T$; ghi chú chỉ nêu cách đống, không chép lời giải |
| Nhận xét 12.44 | bỏ: "lưu liền nhau, một lần định vị mỗi danh sách" đã nằm trong "Giả thiết." của Mệnh đề 12.41 và 12.43; câu B+-Tree từ điển chuyển lên sau Định nghĩa 12.39; câu "xếp hạng nằm ngoài chương" là phạm vi phủ định (GC21, VP19). Mục 4 chỉ giữ một khối "Trong thực hành" (Nhận xét 12.38) | — | §31.5 Ch.31 tr. 13–14 |

Thứ tự đổi so với bản trước: Ví dụ 12.25 (vết chạy tay) đứng trước Thuật toán 12.42 theo GC-DSFA-9.

**Câu hỏi tự kiểm tra** của Mục 4: câu 4.1–4.3, mục 16 (câu 4.1 về một bước của chứng minh Mệnh đề 12.41).

Kết mục: chỉ mục đảo trả lời truy vấn từ khóa với chi phí tỉ lệ tổng độ dài các danh sách liên quan, không phụ thuộc cỡ kho.

Bài tập cuối mục (sách): 14.24 (tính bitmap tồn tại từ các bitmap khác; tự viết lời giải); 10.13 (giả mã dựng chỉ mục đảo; tự viết lời giải; bài dùng lại kết quả bài trước của BT9: mô hình MapReduce của Bài 02, phát biểu lại một câu trong đề hoặc gợi ý, GC3).

Rủi ro dữ liệu: ví dụ ba tài liệu nhỏ đến mức ngưỡng $k = 2$ cho mọi tài liệu. Nếu người soạn cần ví dụ phân biệt hơn, dùng một kho "Giả sử" bốn tài liệu và ghi lý do ở `review-log.md` (mục 13).

### Mục 5. Chọn cấu trúc theo loại truy vấn (`lec-12-topic-15`)

Mục ngắn, chỉ tổng hợp, không có khái niệm mới. Mở bằng câu hỏi trung tâm với số của `takes`. Một bảng:

| Loại truy vấn | Cấu trúc | Chi phí (khối đọc) | Giả thiết không được bỏ |
|---|---|---|---|
| bằng trên khóa | chỉ mục băm; B+-Tree | $1$ (+ chuỗi tràn); $h_i + 1$ | băm phân bố đều; chỉ mục cập nhật cùng tệp |
| khoảng | B+-Tree phân cụm | $h_i + \lfloor m/\lceil(n-1)/2\rceil\rfloor + 1$ nút + $b$ khối liền nhau | số bản ghi khớp $m$ nhỏ so với $n_r$ nếu chỉ mục không phân cụm |
| nhiều điều kiện trên thuộc tính ít giá trị | Bitmap Index | $\lceil n_r/w\rceil$ lệnh mỗi phép toán | ít giá trị khác nhau; bản ghi đánh số liên tiếp |
| từ khóa | chỉ mục đảo | $\sum_i b_i$ lần truyền, $q$ lần định vị | danh sách lưu liền nhau, sắp theo định danh |
| khớp phần lớn quan hệ | quét tuyến tính | $b_r$ lần truyền, 1 lần định vị | — |

Đoạn văn sau bảng trả lời câu hỏi trung tâm có điều kiện (mục 1 của dàn ý), nhắc lại 44 ms của một lượt quét và 10 000 truy vấn mỗi giờ của hệ đăng ký. Ô "—" của dòng cuối bảng viết thành giả thiết khẳng định ("số bản ghi khớp lớn") hoặc bỏ cột cho dòng đó.

**Câu hỏi tự kiểm tra** của Mục 5: câu 5.1, mục 16. Mục 5 là mục tổng hợp cuối mạch nội dung: câu kết mục (GC15) là câu trả lời có điều kiện cho câu hỏi trung tâm, không thêm câu nối sang phần sau.

### Đọc thêm: Xóa trên B+-Tree, B-Tree và số liệu bổ sung (`lec-12-topic-16`)

Một vùng `## Đọc thêm: …` duy nhất, đặt sau Mục 5, có `<!-- note-collapsed -->` ngay trước tiêu đề (GC-DSFA-15). Bốn tiểu mục `###` (trần GC30). Không phải tiên quyết: Mục 1–5, Tình huống, `exercises.md` và Bài 13 chỉ dùng tìm và chèn trên B+-Tree, đĩa từ, băm tĩnh và băm mở rộng. Không có câu hỏi tự kiểm tra (vùng này không phải mục nội dung đánh số). Tổng khoảng 1 300 từ, không ví dụ làm mẫu, không vào deck chính.

**Đ.1 Xóa trên B+-Tree** (khoảng 450 từ)

- Xóa Srinivasan, rồi Singh và Wu, rồi Gold từ cây sau khi chèn Adams (Ví dụ 12.13, ứng với Hình 14.14 của sách); nút thiếu thì gộp với anh em hoặc phân phối lại; sau khi xóa Gold, khóa Gold còn ở nút trong mà không còn ở lá: khóa nút trong là khóa phân cách, có thể không còn trong cây (DSC §14.3.3, tr. 644–648, Hình 14.18–14.21). Hình vẽ lại từ cây của ghi chú, không lấy lương trong hình sách. Khối dữ kiện chép lại cây xuất phát (GC23).

**Đ.2 B-Tree, nạp hàng loạt và độ đầy nút** (khoảng 350 từ)

- **B-Tree**: mỗi khóa xuất hiện một lần, nút trong mang con trỏ bản ghi; tiết kiệm chỗ nhưng hệ số phân nhánh nút trong nhỏ hơn và truy vấn khoảng phức tạp hơn (§14.4.5 tr. 655–656, Hình 14.23–14.24).
- **Nạp hàng loạt**: sắp các mục theo khóa rồi dựng cây từ lá lên, chỉ đọc ghi tuần tự (§14.4.4 tr. 653–655). Con số $2 \times 10^7$ lần truy cập ngẫu nhiên, $\approx 55{,}6$ giờ của bản trước là lời giải PE 14.8(b), bài nằm trong `exercises.md`; vùng đọc thêm không nêu con số đó để khỏi lộ lời giải (chỉ nêu hai cách nạp và loại truy cập của mỗi cách).
- **Độ đầy nút** (nội dung Nhận xét 12.24 cũ): tách nút xảy ra khoảng 1/100 tới 1/50 lần chèn với $n$ cỡ 100; chèn theo thứ tự ngẫu nhiên nút đầy khoảng 2/3 (tr. 649). Câu "chèn tăng dần thì lá chỉ đầy một nửa" bỏ, vì đó là lời giải của Bài tập 14.7 ở cuối Mục 2.

**Đ.3 SSD và số liệu quy mô lớn** (khoảng 250 từ)

- SSD SATA $t_S \approx 90$ µs, $t_T \approx 10$ µs (tr. 692–693): đọc 400 khối của `takes` tuần tự $0{,}09 + 400 \times 0{,}01 = 4{,}09$ ms, ngẫu nhiên $400 \times 0{,}1 = 40$ ms; tỉ lệ ngẫu nhiên trên tuần tự khoảng 10 so với khoảng 37 của đĩa từ ($1\,640/44$) [tính lại ✓].
- Chỉ mục nhiều mức của $10^8$ bản ghi: $10^6$, $10^4$, $100$, $1$ khối, tra cứu 4 lần đọc (tr. 628–630); quét tệp chỉ mục $10\,000$ khối: $4 + 10\,000 \times 0{,}1 = 1\,004$ ms.
- Bitmap của $10^6$ bản ghi (Ví dụ 12.22 cũ): $31\,250$ lệnh từ máy 32 bit cho một phép AND; một bitmap $125\,000$ byte, 31 khối 4 KB; với bản ghi 100 byte, một bitmap bằng $1/800$ quan hệ (tr. 1184) [tính lại ✓].

**Đ.4 Bloom Filter trước thùng băm, băm tuyến tính, xóa trên băm mở rộng** (khoảng 250 từ)

- Một câu về Bloom Filter (O7): đặt trước một tập lưu trên đĩa, nó tránh đọc thùng cho khóa không có; 10 bit mỗi khóa và 7 hàm băm cho tỉ lệ dương giả $(1 - e^{-0{,}7})^7 \approx 0{,}82\,\%$ theo Hệ quả 08.29, phát biểu lại tại chỗ với $n$, $m$, $k$ là số bit, số khóa, số hàm băm của Bài 08 (§24.1 tr. 1175–1176).
- Băm tuyến tính (linear hashing) tăng số thùng từng thùng một, không nhân đôi bảng; chỉ nêu tên và ý chính (Q3; tr. 1203).
- Xóa trên băm mở rộng: xóa bản ghi có thể dẫn tới gộp thùng và thu nhỏ bảng địa chỉ thùng (tr. 1198). Không nêu điều kiện thu nhỏ bảng: đó là nhiệm vụ của Bài tập 24.8–24.9 của sách.

## 8. Ví dụ xuyên suốt và dữ liệu

| Tên trong ghi chú (gọi theo đối tượng) | Dữ liệu | Dùng ở | Nguồn |
|---|---|---|---|
| bảng giảng viên mười hai bản ghi (`instructor`) | 12 bản ghi đúng Hình 14.1; giả sử 3 bản ghi mỗi khối | Ví dụ 12.1–12.2, 12.4, 12.6, 12.8, 12.10–12.11, 12.13–12.15, 12.17–12.21; phi ví dụ của K1–K3 (mục 3.2); nhầm lẫn N2, N4 (mục 15) | Hình 14.1 tr. 625; cấu trúc cây Hình 14.9, 14.14, 14.15; cấu trúc băm Hình 24.6, 24.9–24.16 |
| bảng đăng ký học mười nghìn bản ghi (`takes`) | $n_r = 10\,000$, $f_r = 25$, $b_r = 400$; B+-Tree phân cụm trên ID cao 4 | Câu hỏi trung tâm, Ví dụ 12.3, 12.5, 12.12, 12.16, câu số sau Mệnh đề 12.37, Tình huống, câu hỏi 1.2 | tr. 704–705; đã dùng ở Bài 01 |
| tệp chỉ mục một triệu mục | $10^6$ mục, 100 mục mỗi khối, $10\,000$ khối | Ví dụ 12.7, 12.9; Đọc thêm Đ.3 | §14.2.2 tr. 628–630; §14.3.2 tr. 640 |
| kho ba tài liệu | "data clean", "data base", "clean base" | Ví dụ 12.23–12.25 | Bài tập 10.13 tr. 515 |

Mỗi lần dùng lại trả lời một câu hỏi mới: `instructor` qua bốn cấu trúc (tệp tuần tự, B+-Tree, băm, bitmap) để so sánh trên cùng 12 bản ghi; `takes` mang mọi phép tính thời gian. Dữ liệu bản ghi luôn lấy từ Hình 14.1 (PTN §2.2 số 7). Mọi giá trị nhị phân và đường đi trên cây đã được người lập tính lại; người soạn tính lại lần nữa khi viết.

## 9. Tình huống áp dụng (`lec-12-topic-17`; ít nhất hai, một tình huống vi phạm giả thiết)

| Tình huống | Giả thiết | Bước chi phí | Nguồn |
|---|---|---|---|
| 12.1 Hệ đăng ký môn học | giữ: truy vấn điểm theo ID, B+-Tree phân cụm | $10\,000$ truy vấn mỗi giờ; quét: $10\,000 \times 44$ ms $= 440$ s; B+-Tree: $10\,000 \times 20{,}5$ ms $= 205$ s; nút trong trong bộ đệm: $82$ s. Số của sách: 1 s mỗi lần quét so với 10 ms, $10\,000$ s so với 100 s mỗi giờ | §14.7 tr. 664–665; tr. 704–705 |
| 12.2 Truy vấn khoảng trên chỉ mục băm | vi phạm: hàm băm không giữ thứ tự | quan hệ 400 khối, chỉ mục băm 480 thùng trên lương; truy vấn lương từ 60 000 tới 80 000 phải đọc mọi thùng: $480 \times 4{,}1 = 1\,968$ ms so với quét 44 ms | tr. 1191; §24.5.3 |
| 12.3 Chỉ mục không phân cụm khi nhiều bản ghi khớp | vi phạm: $m$ nhỏ | B+-Tree phụ $h_i = 4$, $m = 2\,000$ bản ghi rải trên các khối: $(4 + 2\,000) \times 4{,}1 = 8\,216{,}4$ ms so với quét 44 ms; hòa vốn khi $(4 + m) \times 4{,}1 \le 44$, tức $m \le 6$ | A4 Hình 15.3 tr. 696; §15.3.2 tr. 697–698 |
| 12.4 Bitmap trên khóa duy nhất | vi phạm: ít giá trị khác nhau | $10^4$ giá trị, mỗi bitmap $10^4$ bit: $10^8$ bit $= 12{,}5$ MB so với quan hệ $400 \times 4$ KB $\approx 1{,}6$ MB | tr. 1183, 1186 |

Mỗi tình huống có tối đa bốn nhãn (GC24, GC-DSFA-12): bài toán; mô hình hóa và kiểm giả thiết; áp dụng kết quả và bước chi phí; giới hạn nêu bằng nguyên nhân. Khoảng 200 từ mỗi tình huống. Ba tình huống vi phạm giả thiết là tình huống có thật trên dữ liệu của chương (thứ tự giá trị bị hàm băm xóa, nhiều bản ghi khớp, khóa duy nhất), không dựng giả định nhân tạo. Mỗi tình huống dẫn ngược số hiệu kết quả nó dùng (GC14): 12.1 dẫn Mệnh đề 12.19 và Nhận xét 12.20; 12.2 dẫn nhầm lẫn N4 và Mệnh đề 12.27; 12.3 dẫn nhầm lẫn N3 và Mệnh đề 12.19(c); 12.4 dẫn Mệnh đề 12.37 và Nhận xét 12.38. Không có danh sách tóm tắt các tình huống. Tình huống 12.3 đi vào trang "Vấn đề trung tâm" của Tổng kết.

## 10. Phân loại chủ đề (chỉ trong dàn ý, GC17; không vào ghi chú)

| Nhóm | Chủ đề | Nguồn |
|---|---|---|
| cốt lõi | mô hình chi phí $b\,t_T + S\,t_S$; quét tuyến tính và tìm nhị phân; chỉ mục dày, thưa, nhiều mức; B+-Tree: cấu trúc, cận chiều cao, tìm, tìm khoảng, chèn có tách (K1); băm tĩnh với chuỗi tràn; băm mở rộng (K2); Bitmap Index và phép toán bitmap (K3); chỉ mục đảo và trộn danh sách, ít nhất $k$ trong $q$ (K4) | §15.2–15.3; §14.2–14.3; §24.5.1–24.5.2; §14.9, §24.3; §31.5, Note 15.1, PE 15.13 |
| cầu nối | nhắc khối và chỉ mục băm (Bài 01); bảng băm dùng chuỗi (Bài 06, 11); đống (Bài 10); quan hệ `takes` (Bài 01, dùng lại ở Bài 13); so sánh chỉ mục có thứ tự và băm (Mục 3.3, Mục 5) làm đầu vào cho nối dùng chỉ mục ở Bài 13 | `sources/source.md` "Điều chỉnh 2026-12-19"; §24.5.3 |
| bổ sung (phần chính, gắn mục tiêu) | chỉ mục phụ, nhầm lẫn N3 và Tình huống 12.3; đếm bit bằng bảng 256 phần tử; ngưỡng 1/64; con trỏ bản ghi | tr. 697–698, 1185–1186 |
| đọc thêm (vùng thu gọn) | xóa trên B+-Tree; B-Tree; nạp hàng loạt; độ đầy nút; số liệu SSD; số liệu quy mô lớn ($10^8$ bản ghi, bitmap $10^6$ bit); Bloom Filter trước thùng; băm tuyến tính (chỉ tên); xóa trên băm mở rộng | §14.3.3, §14.4.4–14.4.5, tr. 649, 692–693, 628–630, 1184, 1175–1176, 1198, 1203 |
| ngoài chương | cây LSM và buffer tree (§14.8); chỉ mục không gian (§14.10); TF-IDF, PageRank (§8.3.2, Ch.31) | Q4 |

## 11. Ngân sách độ dài (GC30, GC-DSFA-6: từ `wc -w` của cả tệp Markdown, kể cả công thức, bảng, khối mã và vùng đọc thêm; nhắm 12 000–16 000, trần 20 000)

| Phần | Từ | Chi tiết |
|---|---:|---|
| Đoạn dẫn, mục tiêu, tiên quyết kèm câu hỏi ôn nhanh, bảng ký hiệu | 1 200 | đoạn dẫn 150; mục tiêu 120; tiên quyết 450; câu hỏi ôn nhanh 150; bảng ký hiệu 15 dòng và câu dẫn 300 |
| Mục 1 | 1 800 | mở Mục 1 (kết quả Bài 01, bài toán, hình cấu trúc chương): 200; 1.1: 400; 1.2: 300; 1.3: 700; câu hỏi tự kiểm tra 200 |
| Mục 2 | 3 400 | 2.1: 650 (kể cả N1, N2); 2.2: 750; 2.3: 850 (kể cả N3); 2.4: 950; câu hỏi tự kiểm tra 200 |
| Mục 3 | 2 300 | 3.1: 650; 3.2: 1 200; 3.3: 250 (kể cả N4); câu hỏi tự kiểm tra 200 |
| Mục 4 | 2 100 | 4.1: 900; 4.2: 550; 4.3: 450; câu hỏi tự kiểm tra 200 |
| Mục 5 | 500 | bảng 150; đoạn trả lời câu hỏi trung tâm 200; câu hỏi tự kiểm tra 150 |
| Bài tập cuối mục (đề, `hint`, `solution`) | 900 | tám bài, khoảng 110 từ mỗi bài: 12.7; 14.18, 14.7, 15.6(a)(b); 24.13, 13.5; 14.24, 10.13 |
| Đọc thêm (vùng thu gọn, bốn `###`) | 1 300 | Đ.1: 450; Đ.2: 350; Đ.3: 250; Đ.4: 250 |
| Tình huống (bốn) | 800 | khoảng 200 mỗi tình huống |
| Tóm tắt chương và câu hỏi ôn cuối chương | 650 | tóm tắt tám gạch 250; ba câu hỏi ôn và lời giải 400 |
| Bài tập củng cố (một câu và liên kết), tài liệu tham khảo | 350 | |
| **Tổng** | **15 300** | dư 700 tới 16 000, dư 4 700 tới trần 20 000 |

Ghi chú Bài 08–11 dài 26 600–30 700 theo mốc cũ; Bài 12 là ghi chú đầu tiên theo GC30 mới, mốc neo là ghi chú tác giả tự sửa (SLT Bài 01, 14 497 từ). Cách giữ ngân sách: mỗi khối nói một lần (không đọc lại công thức đã đọc, GC6; không câu khung, GC28); vết chạy dài đặt trong bảng; các ví dụ ngoài ví dụ làm mẫu viết gọn (Ví dụ 12.5, 12.9, 12.16). Nếu một mục vượt ngân sách quá 15 %, người soạn cắt câu trước (diễn giải lặp, câu nối thừa), sau đó chuyển nội dung không gắn mục tiêu vào vùng đọc thêm; không cắt chứng minh, ví dụ làm mẫu, kết quả gắn mục tiêu hay con số đúng (VP21, GC30). Điều phối viên đếm bằng `tools/docs/note_checks.py` trước lượt rà. `exercises.md` không tính vào độ dài.

## 12. Danh sách hình SVG (`2627-1/img/lec-12/`; mã sinh trong `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-12/`)

| Hình | Nội dung | Dùng ở | Ghi chú |
|---|---|---|---|
| `chapter-structure.svg` | bốn loại điều kiện (một giá trị, khoảng, nhiều điều kiện, từ khóa) nối với bốn cấu trúc và số khối đọc; không phân loại cốt lõi/cầu nối (GC17) | mở Mục 1 | mới (GC-DSFA-3) |
| `io-seq-random.svg` | 400 khối đọc tuần tự và ngẫu nhiên trên đĩa từ, hai thanh thời gian 44 ms và 1 640 ms | 1.2 | mới; phần SSD không vẽ (vùng đọc thêm chỉ có chữ) |
| `instructor-blocks-search.svg` | bốn khối `instructor`, đường quét và đường tìm nhị phân tới 76766 | 1.3 | mới |
| `dense-sparse-index.svg` | chỉ mục dày 12 mục và chỉ mục thưa 4 mục trên ID | 2.1 | mới; không chép Hình 14.2–14.3 |
| `multilevel-index.svg` | $10^6$ mục → $10\,000$ → 100 → 1 khối | 2.1 | mới |
| `bplus-instructor.svg` | cây Ví dụ 12.8 có nhãn độ đầy | 2.2 | mới; chỉ tên, không lương |
| `bplus-nonexample.svg` | phi ví dụ K1: hai lá con $P_2$, $P_3$ của [Einstein \| Gold] đổi chỗ, đường tìm Katz dừng sai ở [Einstein, El Said] | 2.2 | mới; đoạn đọc hình chỉ ra điều kiện bị vi phạm (GC12) |
| `bplus-find-range.svg` | đường tìm Katz và dãy lá của khoảng [El Said, Kim] | 2.3 | mới |
| `bplus-insert-adams.svg` | tách lá khi chèn Adams | 2.4 | mới |
| `bplus-insert-lamport.svg` | tách lá, tách nút trong, gốc [Gold \| Mozart] | 2.4 | mới; **không** dùng lại `img/lec-13/bplus-internal-split.svg` (sai chỉ số tách, PTN §4.4) |
| `static-hash-id.svg` | 8 thùng, thùng 5 có thùng tràn | 3.1 | mới; **không** dùng lại `img/lec-13/static-hash.svg` (10 thùng, "ngăn") |
| `extendable-hash-steps.svg` | bốn trạng thái sau 3, 4, 6, 7 lần chèn | 3.2 | mới; deck có thể tách thành 2 hình |
| `extendable-hash-final.svg` | trạng thái cuối, thùng tràn của Comp. Sci. | 3.2 | mới, theo Hình 24.16 |
| `bitmap-ops.svg` | bảng bitmap `dept_name`, lương hai khoảng, ba phép toán | 4.1 | mới |
| `posting-merge.svg` | hai con trỏ trên $L(\text{data})$, $L(\text{clean})$ | 4.2 | vẽ lại từ `img/lec-14/posting-merge.svg` với dữ liệu Bài tập 10.13 |
| `kofq-heap.svg` | đống giữ đầu ba danh sách | 4.3 | dựa `img/lec-14/kofn-heap.svg`, đổi $n$ thành $q$ |
| `bplus-delete.svg` | ba lần xóa của Đọc thêm | Đọc thêm Đ.1 | mới, tùy độ dài |

Hình `inverted-disk.svg` của bản trước bỏ cùng Nhận xét 12.44 (câu B+-Tree từ điển sau Định nghĩa 12.39 không cần hình). Hình bổ sung thêm `chapter-structure.svg` và `bplus-nonexample.svg`. Mỗi hình có đoạn đọc hình nói cần nhìn điều gì và ứng với công thức, bước thuật toán hay kết quả nào (GC12, GC29).

Lời giải Bài tập 14.13 trong `exercises.md` dùng lại được `img/lec-13/bitmap-query.svg` (đúng, PTN §4.4). Mọi SVG có `role="img"` và mô tả thay thế (VP10). Hình chịu phần chữ của trang quá trần 40 âm tiết (NT17 mới).

## 13. Quyết định, rủi ro và điểm mở

**Đã quyết trong dàn ý** (người lập, theo Q1–Q9 và báo cáo PTN đã duyệt):

1. Dữ liệu bản ghi chỉ lấy từ Hình 14.1; từ Hình 14.8–14.9, 14.14–14.15, 24.6–24.16 chỉ lấy cấu trúc.
2. Tìm nhị phân phát biểu với $\lceil\log_2(b_r+1)\rceil$ và chứng minh trong ghi chú (Hình 15.3 ấn bản 7 không có dòng này).
3. Định lý 12.16 có giả thiết $n \ge 4$, $N \ge 2$; phản ví dụ $n = 3$ là phản ví dụ cho giả thiết dễ bỏ (GC9), đặt sau chứng minh, không mang nhãn "Phạm vi." (GC21; sửa 2026-12-20).
4. Số lá của truy vấn khoảng dùng $\lceil (n-1)/2\rceil$, đúng cả khi $n$ lẻ.
5. Thuật toán chèn băm mở rộng có luật dừng; Brandt minh họa luật này.
6. Thuật ngữ "chỉ mục đảo" và "thùng"; bỏ "chỉ mục ngược", "ngăn", "xô".
7. Đổi tên các chữ $n$ phụ của sách: $m$ (số bản ghi khớp), $q$ (số từ khóa).
8. Không câu nguồn gốc hay đính chính sách trong ghi chú (VP18); mọi so sánh với sách ở trên ghi vào `review-log.md`.

**Điểm mở cho tác giả hoặc điều phối viên:**

| Số | Điểm mở | Đề xuất của người lập |
|---|---|---|
| O1 | Giả sử $f_r = 3$ cho `instructor` (sách tính được 77) | giữ, viết "Giả sử" trong ví dụ |
| O2 | Đổi $i$, $i_j$ của sách thành $g$, $g_j$ | đổi: $i$ là chỉ số chạy trong cả chương |
| O3 | 6 mạch hay 7 mạch (tách Bitmap và chỉ mục đảo) | giữ 6; tách nếu storyboard vượt 12 trang ở mạch 5 |
| O4 | "tệp không thứ tự (heap file)" hay "tệp đống" | "tệp không thứ tự", tránh nhầm với đống nhị phân Bài 10 |
| O5 | Dữ liệu chỉ mục đảo: ba tài liệu của Bài tập 10.13, hay thêm kho bốn tài liệu "Giả sử" cho ví dụ ít nhất $k$ trong $q$ | giữ Bài tập 10.13 |
| O6 | Recitation dùng 24.6 (sách không có lời giải chính thức trong `sources/exercises/`) | dùng, lời giải tự viết và rà thuật toán; đề mơ hồ chỗ bit bậc cao hay bậc thấp: chốt bit bậc cao theo §24.5.2 |
| O7 | Giữ Nhận xét Bloom filter ở 3.1 | giữ một câu; cắt đầu tiên nếu vượt độ dài. Sửa 2026-12-20: câu được giữ nhưng chuyển vào vùng đọc thêm Đ.4 (không gắn mục tiêu nào, GC30) |
| O8 | Có viết truy vấn bằng SQL không (sinh viên chưa học SQL) | không; viết điều kiện bằng lời và ký hiệu so sánh |

**Rủi ro:**

- Người học chưa học cơ sở dữ liệu (GC-DSFA-1): mỗi thuật ngữ cơ sở dữ liệu cần định nghĩa trước khi dùng; Định nghĩa 12.1–12.2 giữ tối thiểu, không lược đồ, không đại số quan hệ.
- Mạch 3 dày nhất (14 trang): các trạng thái cây phải là hình; chứng minh Định lý 12.16 và Mệnh đề 12.22 chỉ ý tưởng trên deck (NT4, NT6).
- Trần mật độ mới (nhắm 30, trần 40, không ngoại lệ): các chuỗi bit 12 ký tự và các bảng vết băm mở rộng phải nằm trong hình hoặc bảng.
- Ngân sách 15 300 từ chặt với bốn khái niệm trọng tâm đủ bước GC18: mục 11 ghi ngân sách từng tiểu mục; điều phối viên đếm sau từng đợt 150 dòng của người soạn, không đợi bản cuối.
- Câu khung lặp (GC28): bốn khái niệm trọng tâm cùng có bước vấn đề, trực quan, ví dụ và phi ví dụ; người soạn không mở các bước này bằng cùng một cụm (kể cả "Một cách trực quan", "Để làm rõ khái niệm này, xem ví dụ sau.", tối đa hai lần mỗi cụm trong cả chương, VP19).
- Bài 14.8(a)(b) trong `exercises.md` dựa trên chèn từng bản ghi vào B+-Tree phụ; vùng đọc thêm Đ.2 không nêu con số lời giải của bài.
- Liên kết cũ trỏ sai số bài: lec-01 (dòng 893–910, 1234, 1255–1260), lec-02 dòng 1767, lec-03 dòng 1699, lec-04 dòng 1525, lec-07 dòng 1722–1723 nhắc "Bài 12–15" theo chương trình cũ (PTN §5.1). Đề xuất sửa ghi chú cho tác giả, không sửa trong lượt này.
- Ghi chú cũ `materials/lec-13/` (B+-Tree, băm tĩnh, Bitmap) và `materials/lec-14/` (chỉ mục đảo) trùng nội dung Bài 12 mới; trang chỉ mục học kỳ cần được điều phối viên xử lý khi Bài 12 xong.
- Ví dụ chỉ mục đảo nhỏ (O5): ngưỡng $k = 2$ trả mọi tài liệu, ví dụ ít phân biệt.

**Những chỗ prompt cần sửa:**

1. §15.2–15.3 không có cỡ quan hệ nào; số liệu lấy từ `takes` (§15.5 tr. 704) và §14.2.2.
2. $f_r$ định nghĩa ở §16.3.1 tr. 758, không ở Chương 15.
3. Hình 15.3 ấn bản 7 không có dòng tìm nhị phân; chi phí lấy từ §14.2.2 tr. 628–629 và phải tự chứng minh.
4. Cận chiều cao của sách cần $n \ge 4$, $N \ge 2$; sách dùng $N$, slide sách dùng $K$.
5. Ứng viên bài tập: 31.2 trùng nguyên văn 15.13 (có lời giải chính thức); 31.5 cần TF-IDF, ngoài phạm vi Q4; 14.6 không có lời giải chính thức; lời giải chính thức 14.4(a) và 15.6(c) sai.

## 14. Bài tập và độ phủ mục tiêu

**Recitation 60 phút (mạch 7; đề dịch từ sách, không đổi dữ liệu hay nhiệm vụ):**

| Bài | Đề | Phút | Lời giải |
|---|---|---:|---|
| 14.3(a) và 14.4(a) | dựng B+-Tree $n = 4$ cho 2, 3, 5, 7, 11, 17, 19, 23, 29, 31 chèn tăng dần; chèn 9, 10, 8 (không làm phần xóa) | 18 | tự viết: gốc [19]; nút trong [5 \| 11], [29]; lá [2, 3] [5, 7] [11, 17] [19, 23] [29, 31]; chèn 9 → [5, 7, 9]; chèn 10 → [5, 7], [9, 10], nút trong [5 \| 9 \| 11]; chèn 8 → [5, 7, 8] (lời giải chính thức 14.4(a) sai, PTN §2.2 số 15) |
| 24.6 | băm mở rộng cho cùng mười khóa, $h(x) = x \bmod 8$, thùng chứa 3 | 15 | tự viết theo PTN §3.3: $g = 3$; {17} ($g_j = 2$), {2} (3), {3, 11, 19} (3), {5, 29} (2), {7, 23, 31} (2); vai rà thuật toán tính lại |
| 14.13 | bitmap lương bốn khoảng trên `instructor`; Finance và lương từ 80 000 | 12 | chính thức tr. 108–109: dưới 50 000: 001000000000; 50 000–60 000: 000000000000; 60 000–70 000: 100010010000; từ 70 000: 010101101111; Finance AND khoảng cuối: 010000001000, bản ghi 2 và 9 (Wu 90 000, Singh 80 000); bitmap không tách được ngưỡng 80 000 nên phải đọc hai bản ghi để lọc lương $\ge 80\,000$, cả hai đạt |
| 15.13 | tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa | 15 | chính thức tr. 118–119 (danh sách đếm), cộng cách dùng đống của Thuật toán 12.42 |

Ghi chú về 14.13: ranh giới theo đề sách tr. 681 (dưới 50 000; 50 000 tới dưới 60 000; 60 000 tới dưới 70 000; từ 70 000); El Said 60 000 thuộc khoảng thứ ba. Bản ghi đánh số từ 1 như Ví dụ 12.19; lời giải chính thức đánh số từ 0 thì đổi cho khớp. [tính lại ✓]

**`exercises.md`** (ba mức, mỗi bài một gợi ý và một lời giải, bộ đếm Bài tập chung với ghi chú; chỉ bài trong sách, BT-DSFA):

- nhận biết: 14.1, 14.2, 24.12;
- tính toán–chứng minh: 14.3(b)(c), 14.4(b)(c) phần chèn, 24.7, 14.13 (recitation), 14.3(a)/14.4(a) (recitation), 24.6 (recitation);
- vận dụng: 14.8(a)(b), 14.10, 14.20, 15.13 (recitation).

Bài cuối mục trong ghi chú (mục 7): 12.7 (cuối Mục 1); 14.18, 14.7, 15.6(a)(b) (cuối Mục 2); 24.13, 13.5 (cuối Mục 3); 14.24, 10.13 (cuối Mục 4); không trùng `exercises.md`. Sửa 2026-12-20: 15.6(a)(b) chuyển từ cuối Mục 1 xuống cuối Mục 2 vì cần B+-Tree; 24.14 bỏ vì nhầm lẫn N4 trả lời đúng câu hỏi của bài.

**Bài trộn và bài dùng lại kết quả bài trước (BT9, BT-DSFA-1), từ sách:** bài trộn là 15.6(a)(b) (mô hình chi phí Mục 1 và B+-Tree Mục 2) trong ghi chú, cùng 14.20 (B+-Tree khóa ghép và nhiều điều kiện, Mục 2 và 4) trong `exercises.md`; bài dùng lại kết quả bài trước là 10.13 (dựng chỉ mục đảo bằng MapReduce của Bài 02). Câu hỏi ôn cuối chương thêm một câu trộn và một câu dùng đống của Bài 10 (mục 16).

**Độ phủ mục tiêu:**

| Mục tiêu (mức) | Câu hỏi tự kiểm tra và câu hỏi ôn (mục 16) | Bài trong ghi chú | Bài trong `exercises.md` |
|---|---|---|---|
| 1 Chi phí đọc khối của phép chọn (áp dụng) | 1.1 (phân tích), 1.2 (áp dụng) | 12.7 (nhớ), 15.6(a)(b) (áp dụng) | 14.8(a)(b) (áp dụng) |
| 2 B+-Tree (phân tích) | 2.1, 2.2 (phân tích), 2.3 (áp dụng); ôn 1 | 14.18 (áp dụng), 14.7 (phân tích), 15.6(a)(b) | 14.3, 14.4 (áp dụng), 14.20 (phân tích), 14.2 (hiểu) |
| 3 Chỉ mục băm (phân tích) | 3.1 (phân tích), 3.2 (hiểu); ôn 1 | 24.13 (hiểu), 13.5 (áp dụng) | 24.6, 24.7 (áp dụng), 24.12 (nhớ) |
| 4 Bitmap và chỉ mục đảo (áp dụng) | 4.1 (phân tích), 4.2, 4.3 (áp dụng); ôn 1, 2 | 14.24 (áp dụng), 10.13 (áp dụng) | 14.13, 15.13 (áp dụng) |
| 5 Chọn cấu trúc (phân tích) | 5.1 (phân tích); ôn 1, 3 | Tình huống 12.1–12.4 | 14.1 (hiểu), 14.10 (phân tích) |

Mức của bài là đề xuất của người lập để vai rà đối chiếu (GC26); mục tiêu mức phân tích (2, 3, 5) đều có ít nhất một câu hỏi hoặc bài ở mức phân tích.

## 15. Nhầm lẫn có nguồn (GC11)

Chỉ bốn nhầm lẫn dưới đây được viết trong ghi chú, mỗi nhầm lẫn một đoạn hay một khối `remark` ba phần (cách hiểu sai phát biểu thành khẳng định, có thể mở bằng "**Câu hỏi.**" theo VP17; vì sao sai, bằng phản ví dụ có số hoặc giả thiết bị vi phạm; cách hiểu đúng kèm lý do). Nguồn ghi vào `review-log.md`, không vào ghi chú (VP18). Không thêm nhầm lẫn nào khác.

| Mã | Nguồn | Cách hiểu sai | Vì sao sai | Cách hiểu đúng | Đặt ở |
|---|---|---|---|---|---|
| N1 | DSC §14.1 tr. 624 ("this definition of key differs from that used in primary key"); §14.2 tr. 625 ("the term primary index may appear to denote an index on a primary key, but such indices can in fact be built on any search key") | "Chỉ mục chính (chỉ mục phân cụm) là chỉ mục trên khóa chính; khóa tìm kiếm là khóa chính." | phân cụm là quan hệ giữa khóa tìm kiếm và thứ tự tệp, không phải tính duy nhất: tệp `instructor` sắp theo `dept_name` thì chỉ mục trên `dept_name` là chỉ mục phân cụm, dù nhiều bản ghi chung một khoa | chỉ mục phân cụm khi tệp sắp theo chính khóa tìm kiếm của chỉ mục; khóa tìm kiếm có thể không duy nhất | ngay sau Định nghĩa 12.9 (2.1), khoảng 80 từ |
| N2 | DSC §14.2.1 tr. 627; §14.2.4 tr. 632 ("Secondary indices must be dense … A clustering index may be sparse") | "Chỉ mục thưa dùng được trên mọi thuộc tính, chỉ cần ít mục hơn chỉ mục dày." | phản ví dụ của Mệnh đề 12.12: chỉ mục thưa theo `dept_name` trên tệp sắp theo ID tìm Finance bắt đầu ở khối 3, bỏ sót Wu ở khối 1 | chỉ mục thưa chỉ đúng khi tệp sắp theo khóa của chỉ mục; chỉ mục không phân cụm phải dày | phần "vì sao sai" là phản ví dụ của Mệnh đề 12.12; phần "cách hiểu đúng" gộp vào Nhận xét 12.14 (2.1) |
| N3 | DSC §15.3.1–15.3.2 tr. 696–698, thuật toán A4 ("The worst-case cost could become even worse than that of linear search if a large number of records are retrieved"; "the secondary index should be used only if very few records are selected") | "Có chỉ mục trên thuộc tính của điều kiện thì dùng chỉ mục luôn nhanh hơn quét." | qua chỉ mục không phân cụm, mỗi bản ghi khớp là một lần đọc ngẫu nhiên: chi phí $(h_i + m)(t_S + t_T)$ tăng theo $m$, trong khi quét tốn $t_S + b_r\,t_T$ không phụ thuộc $m$; Ví dụ 12.4 đã cho thấy quét thắng tìm nhị phân trên tệp nhỏ | chỉ mục không phân cụm chỉ thắng khi $m$ nhỏ; ngưỡng tính bằng cách so hai biểu thức trên | sau Mệnh đề 12.19(c) (2.3); số của `takes` ở Tình huống 12.3 |
| N4 | DSC §24.5.1 tr. 1190–1191 ("they cannot efficiently answer range queries … there is no simple notion of next bucket in sorted order"); §24.5.3 tr. 1203; đề Bài tập 24.14 của sách hỏi đúng điểm này | "Chỉ mục băm tra một giá trị trong một lần đọc, nên truy vấn khoảng cũng chỉ cần đọc vài thùng." | hàm băm rải các giá trị kề nhau ra các thùng không liền nhau: trên Ví dụ 12.15, ID 10101, 12121, 15151 (cùng khoảng 10 000–20 000) rơi vào thùng 3, 7, 5; không thùng nào cho biết thùng "kế tiếp theo thứ tự" | truy vấn khoảng trên chỉ mục băm phải đọc mọi $n_B$ thùng; dùng B+-Tree (Mệnh đề 12.19) | mở 3.3, trước Nhận xét 12.34; số chi phí ở Tình huống 12.2 |

Kiểm số N4: tổng chữ số 10101 là 3, 12121 là 7, 15151 là 13 ≡ 5 (mod 8) [tính lại ✓]. Kiểm N1: Hình 14.4 của sách (tr. 628) là chỉ mục thưa phân cụm trên `dept_name`, cho thấy chỉ mục phân cụm trên khóa không duy nhất; ghi chú chỉ dùng dữ liệu Hình 14.1, không chép hình.

**Không dùng** (không có nguồn kiểu GC11 hoặc thuộc vùng đọc thêm):

- "Cận chiều cao đúng với mọi $n$": đó là chỗ sách thiếu giả thiết, không phải nhầm lẫn của sinh viên được ghi nhận; xử lý bằng giả thiết $n \ge 4$ và phản ví dụ $n = 3$ theo GC9; so sánh với sách chỉ ở `review-log.md` (VP18).
- "Tìm nhị phân trên $b$ khối đọc $\lceil\log_2 b\rceil$ khối": sai số của sách, cùng cách xử lý.
- "Khóa ở nút trong luôn có trong lá": sách nêu ở phần xóa (tr. 645–648), nằm trong vùng đọc thêm; không viết thành đoạn nhầm lẫn.
- "Chèn tăng dần cho cây đầy nhất": chỉ là nội dung Bài tập 14.7, sách không nêu như nhầm lẫn; để bài tập tự trả lời.
- "Tệp đống là đống nhị phân": vấn đề thuật ngữ, đã xử lý bằng tên "tệp không thứ tự" (O4).
- Dàn ý bản 2026-12-19 không đặt đoạn "nhầm lẫn" nào khác; không có mục nào phải bỏ thêm.

## 16. Câu hỏi tự kiểm tra, tóm tắt và câu hỏi ôn (GC27, GC16, GC-DSFA-14)

Mỗi mục `##` nội dung có một khối "**Câu hỏi tự kiểm tra.**" đặt sau phần đã giải thích đủ để trả lời, trước câu kết mục; lời giải ngắn trong `::: solution Lời giải câu hỏi tự kiểm tra` gập. Câu hỏi đòi lý do; không hỏi tên, không câu có/không thiếu lý do, không trắc nghiệm. Câu hỏi về lý do một bước trong chứng minh trọng tâm: 2.1 (Định lý 12.16), 3.1 (Mệnh đề 12.30), 4.1 (Mệnh đề 12.41). Mọi số dưới đây đã được người lập tính lại [tính lại ✓]; vai rà thuật toán tính lại lần nữa.

**Mục 1**

- **1.1** (phân tích; bước của chứng minh Mệnh đề 12.7(b)). Đoạn khối đang xét có $s$ khối. Vì sao sau bước "đọc khối giữa" và "thu hẹp đoạn", đoạn còn lại có nhiều nhất $\lfloor s/2\rfloor$ khối? Lời giải: khối giữa $\lfloor (lo+hi)/2\rfloor$ bị loại; hai phía còn lại có $\lfloor (s-1)/2\rfloor$ và $\lceil (s-1)/2\rceil = \lfloor s/2\rfloor$ khối, và bước thu hẹp giữ một phía.
- **1.2** (áp dụng; dữ liệu khác). Với $t_S = 4$ ms, $t_T = 0{,}1$ ms, tìm số khối nhỏ nhất $b_r$ để tìm nhị phân trong trường hợp xấu nhất nhanh hơn quét cả tệp. Lời giải: với $256 \le b_r \le 511$, tìm nhị phân đọc 9 khối, $9 \times 4{,}1 = 36{,}9$ ms; quét tốn $4 + 0{,}1\,b_r$, lớn hơn $36{,}9$ khi $b_r \ge 330$. Với $b_r \le 255$, tìm nhị phân đọc $k \le 8$ khối và quét không chậm hơn (ví dụ $b_r = 255$: $29{,}5$ ms so với $32{,}8$ ms). Đáp số $b_r = 330$; `takes` có 400 khối nên tìm nhị phân thắng, khớp Ví dụ 12.5.

**Mục 2**

- **2.1** (phân tích; bước của chứng minh Định lý 12.16). Chứng minh dùng $n \ge 4$ ở bước nào, và kết luận hỏng thế nào khi $n = 3$? Lời giải: ở bước so sánh $2\lceil (n-1)/2\rceil > \lceil n/2\rceil$, bước biến chặn dưới số khóa $N \ge 2\lceil n/2\rceil^{h_i-2}\lceil (n-1)/2\rceil$ thành $N > \lceil n/2\rceil^{h_i-1}$. Với $n = 3$, hai vế bằng nhau ($2 = 2$) nên chỉ có $N \ge 2^{h_i-1}$; cây ba mức với bốn lá một khóa có $N = 4$, $h_i = 3 > \lceil\log_2 4\rceil = 2$.
- **2.2** (phân tích; bước của chứng minh Mệnh đề 12.22(b)). Vì sao bước "tách lá" luôn cho hai lá đủ số khóa tối thiểu? Lời giải: lá đầy có $n - 1$ khóa, thêm khóa mới thành $n$; lá trái giữ $\lceil n/2\rceil$, lá phải giữ $n - \lceil n/2\rceil = \lfloor n/2\rfloor = \lceil (n-1)/2\rceil$, đúng bằng số khóa tối thiểu của lá, và cả hai không quá $n - 1$.
- **2.3** (áp dụng; dữ liệu khác). Trên cây Ví dụ 12.8, truy vấn tên từ Gold tới Mozart đọc bao nhiêu nút, và cận của Mệnh đề 12.19(c) cho bao nhiêu? Lời giải: gốc [Mozart] → [Einstein \| Gold] (Gold bằng $K_2$ nên sang $P_3$) → lá [Gold, Katz, Kim] (xuất ba tên) → lá [Mozart, Singh] (xuất Mozart; Singh > Mozart, dừng): 4 nút, $m = 4$; cận $3 + \lfloor 4/2\rfloor + 1 = 6$.

**Mục 3**

- **3.1** (phân tích; bước của chứng minh Mệnh đề 12.30). Trong trường hợp "tách thùng" với $g_j < g$, vì sao sau khi tăng $g_j$ lên $g_j + 1$, thùng cũ và thùng mới vẫn thỏa (I2)? Lời giải: trước khi tách, theo (I2), các mục trỏ tới thùng $j$ là $2^{g-g_j}$ mục liên tiếp chung $g_j$ bit đầu. Bit thứ $g_j + 1$ bằng 0 ở nửa đầu và bằng 1 ở nửa sau của khối mục đó. Giao nửa đầu cho thùng cũ, nửa sau cho thùng mới thì mỗi thùng có $2^{g-(g_j+1)}$ mục liên tiếp chung $g_j + 1$ bit đầu. Điều kiện $g_j < g$ bảo đảm mỗi nửa có ít nhất một mục.
- **3.2** (hiểu; khi nào bước hỏng). Vì sao chèn Brandt vào thùng đang chứa hai bản ghi Comp. Sci. không giải quyết được bằng tách thùng, dù tách bao nhiêu lần? Lời giải: ba bản ghi cùng giá trị băm 32 bit nên trùng mọi tiền tố; mỗi lần tách cả ba rơi vào cùng một thùng và thùng vẫn tràn. Không có luật dừng, $g$ tăng tới 32 và bảng có $2^{32}$ mục; luật dừng thêm thùng tràn.

**Mục 4**

- **4.1** (phân tích; bước của chứng minh Mệnh đề 12.41). Trong phép giao, vì sao khi $L_1[i] < L_2[j]$ có thể tăng $i$ mà không bỏ sót phần tử chung? Lời giải: $L_2$ tăng nghiêm ngặt nên mọi phần tử từ vị trí $j$ trở đi lớn hơn hoặc bằng $L_2[j] > L_1[i]$; mọi phần tử trước $j$ đã bị vượt qua vì nhỏ hơn một phần tử của $L_1$ không lớn hơn $L_1[i]$. Vậy $L_1[i]$ không có trong $L_2$. Phi ví dụ $L(\text{data}) = [2, 1]$ cho thấy bước này hỏng khi danh sách không sắp.
- **4.2** (áp dụng; bỏ một thành phần). Ở Ví dụ 12.21(c), nếu tính NOT Comp. Sci. mà không AND với $E$ thì đếm được bao nhiêu và sai ở đâu? Lời giải: `011111011101` có 9 bit 1, gồm bit 4 của bản ghi đã xóa; AND với $E$ = `111101111111` bỏ bit đó, còn 8.
- **4.3** (áp dụng). Thuật toán 12.42 trả về gì khi $k = 1$ và khi $k = q$; với ba danh sách của Ví dụ 12.23 và $k = 3$, vì sao kết quả rỗng? Lời giải: $k = 1$ cho hợp, $k = q$ cho giao các danh sách. Mỗi tài liệu của kho chỉ chứa hai trong ba từ, nên không định danh nào được đếm 3 lần.

**Mục 5**

- **5.1** (phân tích). Hệ đăng ký cần ba truy vấn trên `takes`: (a) các bản ghi của một sinh viên theo ID; (b) các bản ghi có ID trong một khoảng; (c) các bản ghi thỏa đồng thời hai điều kiện trên hai thuộc tính chỉ có vài giá trị (học kỳ, điểm chữ). Chọn cấu trúc cho từng truy vấn và nêu một giả thiết làm lựa chọn đó hỏng. Lời giải: (a) chỉ mục băm, một lần đọc thùng (B+-Tree phân cụm: 5 khối), hỏng khi hàm băm lệch hay nhiều bản ghi cùng khóa làm chuỗi tràn dài; (b) B+-Tree phân cụm trên ID, hỏng khi chỉ mục không phân cụm và số bản ghi khớp lớn; (c) Bitmap Index, hỏng khi thuộc tính có nhiều giá trị khác nhau.

**Tóm tắt chương** (đúng một phần, tám gạch đầu dòng, mỗi dòng một kết quả có công thức hoặc thuật toán kèm tối đa hai số hiệu; không đoạn tường thuật; GC16, GC-DSFA-14, VP25):

1. Thời gian đọc khối là $b\,t_T + S\,t_S$; quét tốn $t_S + b_r\,t_T$, tìm nhị phân tốn tối đa $\lceil\log_2(b_r+1)\rceil\,(t_S + t_T)$ (Định nghĩa 12.3, Mệnh đề 12.7).
2. B+-Tree với $n \ge 4$ và $N \ge 2$ có $h_i \le \lceil \log_{\lceil n/2\rceil} N\rceil$ (Định lý 12.16).
3. Truy vấn điểm đọc $h_i + 1$ khối; truy vấn khoảng đọc tối đa $h_i + \lfloor m/\lceil (n-1)/2\rceil\rfloor + 1$ nút (Mệnh đề 12.19).
4. Chèn đọc $h_i$ nút, ghi tối đa $2h_i + 1$ nút; tách lá chép khóa lên cha, tách nút trong chuyển khóa lên cha (Thuật toán 12.21, Mệnh đề 12.23).
5. Băm tĩnh đọc $1 + c$ khối; với băm đều, mỗi thùng có kỳ vọng $n_r/n_B < f_r$ bản ghi khi $n_B = (n_r/f_r)(1+d)$ (Mệnh đề 12.27).
6. Băm mở rộng giữ đúng $2^{g-g_j}$ mục trỏ tới thùng $j$; tra cứu đọc một thùng, mỗi lần tách chỉ băm lại tối đa $f_r + 1$ bản ghi (Mệnh đề 12.30, 12.32).
7. Bitmap Index trên thuộc tính $a$ giá trị dùng $a\,n_r$ bit; AND, OR hai bitmap tốn $\lceil n_r/w\rceil$ lệnh; NOT là $\overline{B_a} \wedge E$ (Thuật toán 12.36, Mệnh đề 12.37).
8. Trộn hai danh sách đảo tốn $\lvert L_1\rvert + \lvert L_2\rvert$ phép so sánh; ít nhất $k$ trong $q$ từ khóa tốn $O(q + T\log q)$ phép toán (Mệnh đề 12.41, 12.43).

**Câu hỏi ôn cuối chương** (sau tóm tắt, lời giải gập; mọi mục tiêu đã có câu hỏi tự kiểm tra, nên ba câu ôn dành cho câu trộn và câu dùng kết quả bài trước theo BT9 và BT-DSFA-1):

- **Ôn 1** (trộn mục tiêu 2, 3, 5; phân tích). Một bảng như `takes` nhận chủ yếu truy vấn bằng trên ID, thỉnh thoảng truy vấn khoảng ID, và tăng gấp mười trong một năm. So sánh B+-Tree phân cụm, băm tĩnh 480 thùng và băm mở rộng theo số khối đọc cho truy vấn bằng, khả năng trả lời truy vấn khoảng và chi phí khi bảng tăng. Lời giải: truy vấn bằng: B+-Tree 5 khối (20,5 ms), băm tĩnh $1 + c$ khối, băm mở rộng 1 thùng. Khi bảng lên $100\,000$ bản ghi, băm tĩnh 480 thùng có chuỗi trung bình $\lceil 208{,}3/25\rceil = 9$ khối, băm mở rộng chỉ tách thùng tràn, B+-Tree tách nút và giữ $h_i$ theo Định lý 12.16. Chỉ B+-Tree trả lời truy vấn khoảng mà không đọc mọi thùng. Lựa chọn: B+-Tree phân cụm; thêm băm mở rộng khi truy vấn bằng chiếm gần hết tải.
- **Ôn 2** (dùng kết quả Bài 10: đống nhị phân; phân tích). Cách trộn lần lượt từng danh sách vào một danh sách đếm tốn tới $q\,T$ phép so sánh. Dùng chi phí $O(\log q)$ mỗi phép lấy và chèn của đống nhị phân (Bài 10, phát biểu lại một câu) để so sánh với Thuật toán 12.42 khi $q = 1\,000$, $T = 10^6$. Lời giải: $q\,T = 10^9$; Thuật toán 12.42 tốn khoảng $T\log_2 q \approx 10^6 \times 10 = 10^7$ phép toán trên đống, ít hơn khoảng 100 lần.
- **Ôn 3** (mục tiêu 4 và 5; áp dụng). Trên `takes`, truy vấn "học kỳ là một giá trị cho trước và điểm chữ là một giá trị cho trước" dùng Bitmap Index trên hai thuộc tính. Tính số khối bitmap phải đọc và số lệnh AND, rồi so với quét. Lời giải: mỗi bitmap $10\,000$ bit $= 1\,250$ byte, nằm trong một khối 4 KB, nên đọc 2 khối; AND tốn $\lceil 10\,000/32\rceil = 313$ lệnh; sau đó chỉ đọc các khối chứa bản ghi khớp, so với quét 400 khối (44 ms).

Câu hỏi ôn nhanh ở cuối tiên quyết: mục 4. Mức của các câu ở bảng độ phủ, mục 14.

## 17. Nhãn bước chung và bất biến (GC29, GC-DSFA-9)

Mỗi thuật toán dưới đây dùng một bộ nhãn bước theo chức năng, giống nhau ở giả mã (các bước đánh số bằng câu tiếng Việt), ở vết chạy tay và ở lập luận tính đúng; cột của bảng vết mang tên biến của giả mã. Nhãn là cụm chữ thường trong giả mã, in đậm ở đầu dòng vết hay bước chứng minh; không dùng mã kiểu "(T1)" (VP8). Văn bản nêu ít nhất một tương ứng cụ thể giữa giả mã và vết chạy (GC29).

| Thuật toán | Nhãn bước | Biến (cột bảng vết) | Bất biến: khởi tạo; duy trì; kết thúc |
|---|---|---|---|
| 12.6 Tìm nhị phân trên khối | đọc khối giữa; so với khoảng khóa của khối; thu hẹp đoạn | $lo$, $hi$, $\mathit{mid}$, khóa đầu và khóa cuối của khối $\mathit{mid}$ | "nếu $v$ có trong tệp thì nằm ở khối thuộc $[lo, hi]$": đúng với $[1, b_r]$; bước "thu hẹp đoạn" chỉ bỏ các khối có khóa cuối $< v$ hoặc khóa đầu $> v$; dừng khi thấy $v$ hoặc $lo > hi$ (khi đó $v$ không có), số vòng theo truy hồi của Mệnh đề 12.7 |
| 12.17 Tìm một khóa (`find`) | chọn con; tìm trong lá | $C$ (nút hiện tại), $i$ (chỉ số con trỏ được chọn) | "nếu $v$ có trong cây thì $v$ nằm trong cây con gốc $C$": đúng tại gốc; bước "chọn con" giữ bất biến nhờ tính chất khoảng; kết thúc ở lá sau $h_i$ nút, bước "tìm trong lá" trả lời. Dùng trong Mệnh đề 12.19(a) |
| 12.18 Tìm khoảng (`findRange`) | tìm lá đầu; quét lá; sang lá kế | $C$, khóa đang xét, danh sách kết quả | "đã xuất đúng mọi khóa trong $[lb, ub]$ nhỏ hơn khóa đang xét": đúng sau "tìm lá đầu" (không khóa nào $\ge lb$ đứng trước); "quét lá" và "sang lá kế" giữ nhờ lá nối theo thứ tự tăng; dừng khi gặp khóa $> ub$ hay hết lá. Đếm lá cho Mệnh đề 12.19(c) |
| 12.21 Chèn vào B+-Tree | tìm lá; chèn vào lá; tách lá (chép khóa lên); tách nút trong (chuyển khóa lên); tạo gốc mới | $C$, $C'$ (nút mới sau tách), $K'$ (khóa đưa lên cha) | vòng đi lên: "mọi nút dưới mức đang xét thỏa Định nghĩa 12.15; nút đang xét có thể thừa đúng một khóa (lá) hay một con trỏ (nút trong)": đúng sau "chèn vào lá"; "tách lá", "tách nút trong" khôi phục độ đầy ở mức đó và chuyển phần thừa lên cha; dừng khi cha còn chỗ hoặc ở "tạo gốc mới". Ba phần (a)(b)(c) của Mệnh đề 12.22 gọi đúng các nhãn này |
| 12.31 Chèn vào bảng băm mở rộng (tra cứu là ba nhãn đầu) | lấy tiền tố; tra bảng; đọc thùng; chèn khi còn chỗ; kiểm luật dừng; nhân đôi bảng; tách thùng; thử lại | $g$, $g_j$, tiền tố $g$ bit, nội dung thùng | (I1)–(I3) của Mệnh đề 12.30: đúng với bảng rỗng $g = 0$; "nhân đôi bảng" và "tách thùng" giữ (I1)–(I3) (hai trường hợp của chứng minh, câu hỏi 3.1); dừng vì mỗi lần "thử lại" tăng $g_j$ thêm 1 và $g_j \le 32$, hoặc "kiểm luật dừng" thêm thùng tràn |
| 12.36 Phép toán trên bitmap | AND từng từ; OR từng từ; bù và AND với $E$; đếm theo byte | chỉ số từ $t$, từ kết quả | "sau từ $t$, $t\,w$ bit đầu của kết quả đúng": hiển nhiên theo từng bit; một câu, không bảng vết |
| 12.40 Trộn hai danh sách đã sắp | so hai đầu; xuất; tăng con trỏ | $i$, $j$, $L_1[i]$, $L_2[j]$, xuất | "mọi định danh nhỏ hơn $\min(L_1[i], L_2[j])$ đã được xử lý đúng": đúng khi $i = j = 1$; "so hai đầu" và "tăng con trỏ" giữ bất biến (câu hỏi 4.1); dừng khi một danh sách hết (giao) hoặc cả hai hết (hợp) |
| 12.42 Ít nhất $k$ trong $q$ bằng đống | lấy nhỏ nhất; đếm lần xuất hiện; xuất nếu đủ $k$; đẩy phần tử kế | đống, định danh lấy ra, biến đếm, xuất | "đống chứa đúng phần tử đầu chưa xử lý của mỗi danh sách chưa hết; mọi định danh nhỏ hơn đỉnh đống đã được đếm và quyết định": đúng sau khi nạp $q$ phần tử đầu; "lấy nhỏ nhất" và "đẩy phần tử kế" giữ; dừng khi đống rỗng. Dùng trong Mệnh đề 12.43 |

Thuật toán 12.5 (quét) và 12.11 (tra chỉ mục thưa) là thủ tục một vòng hiển nhiên; tính đúng một câu, không bảng nhãn riêng. Thuật toán 12.26 (băm tĩnh) dùng ba nhãn "tính $h(v)$", "đọc thùng", "đi theo chuỗi tràn".

## 18. Ví dụ rút dần (GC23)

Ví dụ đầu tiên của mỗi thủ tục giải đủ. Ví dụ sau của cùng thủ tục để một bước then chốt cho người đọc, lời giải bước đó trong khối `solution` gập ngay sau khối ví dụ; toàn bộ phép tính vẫn nằm trong ghi chú (trong khối gập), nên không con số [tính lại ✓] nào bị bỏ.

| Thủ tục | Ví dụ giải đủ | Ví dụ rút dần | Bước để người đọc làm | Bước vẫn giải đủ trong ví dụ sau (bước mới) |
|---|---|---|---|---|
| Chèn vào B+-Tree (Thuật toán 12.21) | Ví dụ 12.13 (Adams: tìm lá, tách lá, chép Califieri lên cha) | Ví dụ 12.14 (Lamport) | "tách lá": [Gold, Katz, Kim] cùng Lamport thành [Gold, Katz] và [Kim, Lamport], chép Kim lên cha | "tách nút trong" (5 con trỏ: trái [Califieri \| Einstein], Gold chuyển lên gốc, phải [Kim]); gốc còn chỗ nên chỉ nhận thêm Gold thành [Gold \| Mozart], không tạo gốc mới |
| Chèn vào bảng băm mở rộng (Thuật toán 12.31) | Ví dụ 12.17 (ba lần chèn đầu, lần nhân đôi đầu tiên từ $g = 0$ lên $g = 1$) | Ví dụ 12.18 | chèn Gold: thùng 10 đầy, $g_j = g = 2$, nhân đôi lên $g = 3$, thùng 100 [Einstein, Gold], 101 [Wu] | Einstein (nhân đôi, viết đủ vì là lần đầu trên bảng có $g \ge 1$) và Katz (tách không nhân đôi, $g_j < g$, trường hợp mới); đoạn năm bản ghi cuối, gồm luật dừng ở Brandt |
| Phép AND trên bitmap (Thuật toán 12.36) | Ví dụ 12.19 (Finance AND lương 80 000) | Ví dụ 12.21 | câu (b): AND của `100101100010` với `010101001011` cho `000101000010`, ba bản ghi Einstein, Gold, Brandt | câu (a) OR (phép mới) và câu (c) NOT với $E$ (phép mới) |
| Trộn hai danh sách (Thuật toán 12.40) | Ví dụ 12.24, câu AND (bảng vết đủ cột) | Ví dụ 12.24, câu OR | data OR base: so 1 < 2 xuất 1; so 2 = 2 xuất 2; còn 3 của $L(\text{base})$, xuất 3; kết quả {1, 2, 3} | câu AND NOT (hiệu, trường hợp mới) |

Thủ tục chỉ có một ví dụ (tìm nhị phân, tìm một khóa, tìm khoảng, băm tĩnh, ít nhất $k$ trong $q$) không rút dần; câu hỏi tự kiểm tra 1.2, 2.3 và 4.3 đóng vai bài tương tự (BT2). Câu dẫn của mỗi bước để trống không dùng chung một mẫu câu (GC28).

## 19. Thay đổi 2026-12-20 theo GC mới

1. **Độ dài** (GC30, GC-DSFA-6): ngân sách mục 11 từ 22 200 xuống 15 300 từ, chia tới từng tiểu mục; tổng trong khoảng 12 000–16 000, dư 4 700 tới trần 20 000.
2. **Vùng đọc thêm** đổi tên thành `## Đọc thêm: Xóa trên B+-Tree, B-Tree và số liệu bổ sung`, bốn `###`; chuyển vào: phần SSD của Ví dụ 12.3, phép quét tệp chỉ mục $10\,000$ khối của Ví dụ 12.5, dãy $10^8$ bản ghi của Ví dụ 12.7, Ví dụ 12.22 (số liệu bitmap $10^6$), Nhận xét 12.24 (độ đầy nút), câu Bloom Filter của Nhận xét 12.28 (O7 giữ một câu, nay ở vùng đọc thêm), băm tuyến tính và xóa trên băm mở rộng của Nhận xét 12.33. Bỏ khỏi vùng đọc thêm con số lời giải PE 14.8(b) và câu "chèn tăng dần, lá đầy một nửa" (lời giải của bài tập).
3. **Khối bỏ**: Nhận xét 12.33 (phần giới hạn vào câu nối cuối 3.2), Nhận xét 12.44 (câu B+-Tree từ điển chuyển lên sau Định nghĩa 12.39; câu "xếp hạng nằm ngoài chương" là phạm vi phủ định).
4. **Mục tiêu học tập** có mức nhận thức; mục tiêu 1 bỏ ký hiệu và "SSD" (mục 3.1).
5. **Khái niệm trọng tâm** K1–K4 với bảng tám bước GC18, ví dụ và phi ví dụ vi phạm đúng một điều kiện (mục 3.2); phi ví dụ đã tính lại.
6. **Nhầm lẫn có nguồn** N1–N4 với trang sách (mục 15); danh sách điều không dùng.
7. **Câu hỏi tự kiểm tra** cho Mục 1–5 (11 câu, ba câu về bước chứng minh trọng tâm), câu hỏi ôn nhanh, tóm tắt tám gạch, ba câu hỏi ôn cuối chương gồm một câu trộn và một câu dùng đống của Bài 10 (mục 4, 16).
8. **Ví dụ rút dần** cho chèn B+-Tree, chèn băm mở rộng, AND bitmap, trộn danh sách (mục 18).
9. **Nhãn bước chung và bất biến** cho tám thuật toán (mục 17); vết chạy tay Ví dụ 12.10, 12.11, 12.24, 12.25 đứng trước khối `algorithm` tương ứng; Thuật toán 12.31 đứng trước Mệnh đề 12.30.
10. **Bảng ký hiệu** từ 22 xuống 15 dòng (mục 5); các ký hiệu một mục gọi tên tại chỗ.
11. **Tiên quyết**: bỏ Bloom Filter, gộp logarit vào mục tìm nhị phân, thêm câu hỏi ôn nhanh (mục 4).
12. **"Trong thực hành"**: một khối mỗi mục `##` (12.4, 12.20, 12.28, 12.38), mỗi khối ghi chỗ dùng; bỏ câu rào đón "số điển hình, không phải số đo".
13. **"Điều kiện áp dụng." và "Phạm vi." phủ định** bỏ khỏi Định lý 12.16 (chiều cao vào Định nghĩa 12.15, phản ví dụ $n = 3$ thành phản ví dụ GC9); mục 13 sửa theo.
14. **Câu hỏi trung tâm** rút thành một câu, một ý (mục 1); câu trả lời dùng số bitmap của `takes` thay $10^6$.
15. **Bài tập cuối mục**: 15.6(a)(b) chuyển xuống cuối Mục 2 (bài trộn BT9); 24.14 bỏ (N4 đã trả lời); bảng độ phủ thêm mức nhận thức và câu hỏi (mục 14).
16. **Hình**: thêm `chapter-structure.svg` (mở Mục 1 theo GC-DSFA-3, bản trước thiếu) và `bplus-nonexample.svg`, bỏ `inverted-disk.svg`, `io-seq-random.svg` chỉ còn đĩa từ (mục 12).
17. **Mở Mục 1** theo GC-DSFA-3 (kết quả Bài 01, bài toán có số, điều chương xây dựng, hình cấu trúc chương), bản trước thiếu; ngân sách lấy từ 1.1–1.3.
18. **Quy ước viết** ở đầu mục 7: dòng "Đoạn kết" của tiểu mục đổi thành "Nối"; chỉ tiểu mục cuối mỗi `##` có "Kết mục"; tối đa bốn `###` mỗi `##`.

## Bài tập chuyển sang exercises.md (biên tập 2026-12-20)

Các bài dưới đây rời ghi chú (R17(e) và phần cắt thêm đã được điều phối viên duyệt, ghi trong `bien-tap-v1.md`). Ghi chú giữ bốn bài cuối mục theo BT-DSFA-3: Bài tập 12.1 (sách 12.7, Mục 1), 12.2 (14.7, Mục 2), 12.3 (24.15, Mục 3; thay 24.13 ở vòng sửa thứ hai để có bài trên mức nhớ, 24.6 giữ cho recitation theo O6), 12.4 (14.24, Mục 4). Số trang theo Silberschatz, Korth, Sudarshan (2019), ấn bản 7.

| Bài tập sách | Chương, mục bài tập | Trang | Số hiệu cũ trong ghi chú (bản v1) | Ghi chú khi đưa vào `exercises.md` |
|---|---|---|---|---|
| 14.3(a) và 14.18 | Chương 14, Practice Exercises (14.3) và Exercises (14.18) | 680, 682 | Bài tập 12.2 | Cắt thêm ngoài R17. R16: đề 14.18 dịch đúng nhiệm vụ của sách, "với mỗi cây của Bài tập 14.3, nêu các bước tìm (a) khóa 11, (b) các khóa từ 7 tới 17, kể cả hai đầu"; cây của 14.3 dựng từ các khóa 2, 3, 5, 7, 11, 17, 19, 23, 29, 31 với $n=4, 6, 8$. |
| 24.13 | Chương 24, Exercises | 1206 | Bài tập 12.5 (v1); Bài tập 12.3 (v2) | Rời ghi chú ở vòng sửa thứ hai, thay bằng 24.15. Lời giải v2 dùng được: thiếu thùng ($n_B<n_r/f_r$) và phân bố lệch; kiểm tra lại với Ví dụ 12.15, $n_B=8\ge12/2$. Mức nhớ và hiểu. |
| 15.6(a)(b) | Chương 15, Practice Exercises | 737 | Bài tập 12.4 | R17(e). R5 vẫn áp: `branch_city` không duy nhất, nên B+-Tree trên `branch_city` dùng khóa ghép với thuộc tính phân biệt (§14.3.5, tr. 649); lời giải nêu "không thỏa `branch_city` = Brooklyn" là hai khoảng của khóa ghép. Đề bài sách giữ nguyên. |
| 13.5 | Chương 13, Practice Exercises | 619 | Bài tập 12.6 | R17(e). R16: trang 619, không phải 620. |
| 10.13 | Chương 10, Exercises | 515 | Bài tập 12.8 | R17(e). R16: dịch đúng nhiệm vụ của sách: hàm map được gọi cho từng dòng của tài liệu và lấy định danh tài liệu bằng `context.getDocumentID()`; đầu ra là chỉ mục đảo; danh sách đảo không cần xếp theo định danh. |

## Số hiệu bài trong exercises.md (2026-12-20)

Sau vòng sửa thứ nhất, 14.1 lên cuối mức nhận biết thành Bài tập 12.8, và các bài sau dịch lên một số. Sau đó số hiệu được xếp lại theo thứ tự trong tệp. Bốn bài trên lớp (recitation) là 12.9, 12.11, 12.13 và 12.15.

| Mức | Số hiệu | Bài sách |
|---|---|---|
| nhận biết | 12.5, 12.6, 12.7, 12.8 | 14.2, 24.13, 13.5, 14.1 |
| tính toán hoặc chứng minh | 12.9 [R], 12.10, 12.11 [R], 12.12, 12.13 [R], 12.14, 12.15 [R] | 14.3(a) + 14.4(a)–(c), 14.3(b)(c) + 14.18, 24.6, 24.7, 14.13, 14.8(a)(b), 15.13 |
| vận dụng | 12.16, 12.17, 12.18 | 15.6(a)(b), 14.20, 10.13 |
