# Bài 13: Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối — dàn ý ghi chú (dựng mới 2026-12-22)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 13 (chỉ mục truyền thống và băm tĩnh, nay thuộc Bài 12; bản cũ còn trong git). Mọi tệp cũ của Bài 13 (`planning/lec-13/*`, `materials/lec-13/lecture-note.md`, `img/lec-13/*`, `lecture-13-chi-muc-truyen-thong-va-bam-tinh.html`) không dùng làm nguồn nội dung.
>
> Căn cứ: `NGUYEN-TAC-HOC-PHAN.md` (mục 0 "Chương trình 13 bài"; GC-DSFA-1–16; BT-DSFA-1–11; NT-DSFA-14 kèm "Bố cục mạch"; VP-DSFA-1–10), `NGUYEN-TAC-GHI-CHU.md` GC1–GC30, `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25, `NGUYEN-TAC-BAI-TAP.md` BT8–BT9, `AGENTS.md` mục "Tham số trang chiếu của học phần"; `sources/source.md` mục "Điều chỉnh 2026-12-19" (bảng "Bài 13", "Quan hệ tiên quyết của mạch 5 mới"); kế hoạch dựng lại Bài 12 (`scratchpad/lec13/ke-hoach-bai12-v2.md`, §4.3 bảng đánh số mới) làm mẫu tổ chức; quyết định của tác giả 2026-12-22 qua điều phối viên (bố cục mạch, thuật toán chính của bài toán kết nối, bước "ứng dụng" là ứng dụng thực, VP-DSFA-10).
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1). Viết tắt nguồn: **DSC** = Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019); "tr. X" là trang in (tệp đầy đủ: trang PDF = X + 29; tệp chương 15 tách sẵn: trang trong tệp = X − 688). **PE** = Practice Exercises, **Ex** = Exercises cuối Chương 15. **CS764** = slide Wisconsin CS 764, Lecture 2 "Join" (Xiangyao Yu, 2021), `sources/reference-slides/wisconsin-cs764/L2-external-sort-replacement-selection.pdf`, số trang chiếu in ở góc slide. **MMDS** = Leskovec, Rajaraman, Ullman, ấn bản 3. Số hiệu Bài 12 ghi theo §4.3 của kế hoạch dựng lại, kèm dấu **(số mới, chờ Bài 12 dựng lại)**, viết gọn **[B12 mới]**. Mọi con số trong tệp đã tính lại bằng script `scratchpad/lec13/calc/check.py`, `check2.py` (đánh dấu [tính lại ✓]); tác tử soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → giả mã → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16).

## 0. Tóm tắt quyết định

- **Hai bài toán.** Bài toán 1: sắp xếp một quan hệ lớn hơn bộ nhớ chính. Bài toán 2: kết nối hai quan hệ lưu trên đĩa. Bài toán 2 dùng lại lời giải của bài toán 1 (kết nối trộn), và cả hai dùng mô hình chi phí, B+-Tree, chỉ mục băm, phép trộn và cấu trúc heap của Bài 12.
- **Thuật toán chính.**
  - Bài toán 1: **sắp xếp–trộn ngoài bộ nhớ** (external sort–merge), vòng đầy đủ bước 5–8 ở mạch 2. Lý do: là kỹ thuật "thông dụng nhất" theo DSC §15.4.1 (tr. 701), có bất biến rõ (mỗi đoạn đã sắp, các đoạn phân hoạch quan hệ), có định lý chi phí với chứng minh, và được kết nối trộn dùng lại.
  - Bài toán 2: **kết nối vòng lặp lồng theo khối** (block nested-loop join), vòng đầy đủ ở mạch 4. **Quyết định của tác giả 2026-12-22**, không còn là điểm mở. **Kết nối vòng lặp lồng** (nested-loop join) là cách làm thô, đặt ở ví dụ của bài toán 2 trong mạch 1.
- **Chuỗi cải tiến** (bước 9, mỗi cải tiến vòng ngắn: ý tưởng, giả mã, chạy tay, chi phí; giới hạn của bước trước mở bước sau):
  - Bài toán 1 (mạch 3): sắp xếp–trộn ngoài bộ nhớ tốn rất nhiều lần định vị (takes, $M=3$: $6\,268$ lần định vị, $25{,}1$ s trong tổng $25{,}75$ s [tính lại ✓]) → **đọc $b_b$ khối mỗi lần cho mỗi đoạn** (DSC tr. 702–704) bớt lần định vị nhưng giảm số đường trộn, có thể thêm lượt → **chọn thay thế** (replacement selection; CS764 tr. 16–21) tạo ít đoạn hơn, dài hơn, bù lại số lượt. Thứ tự này (khối đệm trước, chọn thay thế sau) chọn vì giới hạn của bước khối đệm (số đường trộn giảm) chính là điều chọn thay thế bù; điều phối viên gợi ý thứ tự ngược, xem R5. Giáo trình không có cải tiến nào khác cho sắp xếp ngoài trong phạm vi bài.
  - Bài toán 2 (mạch 5, theo quyết định của tác giả): **kết nối vòng lặp lồng dùng chỉ mục** (indexed nested-loop join; dùng B+-Tree, chỉ mục băm Bài 12) → **kết nối trộn** (merge join, sort-merge join; dùng sắp xếp của bài toán 1) → **kết nối băm** (hash join) → **kết nối băm lai** (hybrid hash join). Giới hạn nối các bước ở mục 1.3.
- **Chọn thuật toán kết nối** theo kích thước, bộ nhớ, chỉ mục: một mục `## 6` ngắn trong mạch 6 "Tổng kết", như Mục 6 "Chọn cấu trúc theo loại truy vấn" của Bài 12 (R4).
- **Ví dụ xuyên suốt** (VP-DSFA-6 gọi bằng tên đối tượng):
  - "bảng sinh viên và bảng đăng ký học": *student* $n=5\,000$, $b=100$; *takes* $n=10\,000$, $b=400$; kết nối theo `ID` (DSC §15.5, tr. 704). Bảng đăng ký học đã có ở Bài 12 (Ví dụ 12.2, cùng $n_r$, $b_r$), nên khớp.
  - "mười hai bản ghi của Hình 15.4" (DSC tr. 703) cho chạy tay sắp xếp và chọn thay thế; "hai quan hệ của Hình 15.8" (DSC tr. 710) cho chạy tay mọi thuật toán kết nối.
- **Số liệu thiết bị**: $t_S=4$ ms, $t_T=0{,}1$ ms, khối 4 KB (DSC §15.2, tr. 692–693), như Bài 12.
- **Số liệu sách lệch khi tính lại** (R2): chi phí kết nối trộn khi chưa sắp, $M=3$: sách in $8\,932$ lần định vị, tính lại $8\,436$; $M=25$: sách in $1\,640$, tính lại $1\,540$; con số $251$ của sách không tái lập được; kết nối băm lai "rẻ hơn gần 20%" chỉ đúng cho phần phân hoạch. Ghi chú dùng số tính lại; độ lệch ghi `review-log.md`, không vào ghi chú (VP18).
- **Quyết định khác của tác giả (2026-12-22)**: tác giả duyệt dàn ý này một lần, sau đó điều phối viên tự chạy; kết nối trộn lai (§15.5.4.3) và điều kiện kết nối phức hợp (§15.5.6) vào vùng đọc thêm; loại trùng, gom nhóm bằng sắp xếp hoặc băm (§15.6) chỉ nêu ở bảng ứng dụng; độ dài đoạn trung bình $2M$ của chọn thay thế phát biểu có dẫn Knuth (TAOCP Vol. 3, §5.4.1) và giải thích trực quan "xe ủi tuyết", không chứng minh; tính chất "mỗi đoạn trừ đoạn cuối dài ít nhất $M$ khối" và "đầu vào đã sắp cho một đoạn" chứng minh trong phần đánh giá.
- **Thuật ngữ**: tiếng Việt chủ đạo theo VP-DSFA-10; bảng thuật ngữ ở mục 5 của tệp này.
- **Độ dài**: phần chữ khoảng 15 950 từ `wc -w` (nhắm 12 000–16 000, trần 20 000); khối mã khoảng 230 dòng, tính riêng (mục 11).
- **Trang chiếu**: trần 72 trang giảng và 14 trang recitation (quyết định của tác giả 2026-12-22).

## 1. Tên bài, câu hỏi trung tâm, hai bài toán

### 1.1 Tên bài và câu hỏi trung tâm (dòng đi vào ghi chú; `no-ai-slop` Edit)

- Tiêu đề cấp một: `# Bài 13 — Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối` (giữ tên trong `sources/source.md` và `NGUYEN-TAC-HOC-PHAN.md` mục 0; toàn tiếng Việt).
- Câu hỏi trung tâm (một câu, một ý; chỉ dùng từ sinh viên có trước bài, VP25):

  > Sắp xếp một bảng lớn hơn bộ nhớ chính, hay ghép hai bảng như vậy theo một thuộc tính chung, phải đọc và ghi đĩa bao nhiêu lần?

  "Kết nối" là thuật ngữ mới của bài nên câu hỏi dùng "ghép … theo một thuộc tính chung". Số liệu ($400$ khối, $M$ khối bộ nhớ) đi vào đoạn mở Mục 1, không vào câu hỏi.
- Danh sách đối tượng của đoạn dẫn (GC16, bằng lời, không ký hiệu, không số hiệu):
  - sắp xếp–trộn ngoài bộ nhớ: tạo các đoạn đã sắp vừa bộ nhớ rồi trộn chúng qua vài lượt;
  - hai cải tiến của sắp xếp ngoài: đọc nhiều khối liền nhau mỗi lần, và chọn thay thế để có đoạn dài hơn;
  - kết nối vòng lặp lồng theo khối, cách kết nối dùng được với mọi điều kiện;
  - các cách kết nối nhanh hơn khi điều kiện là phép so bằng: dùng chỉ mục, trộn hai quan hệ đã sắp, phân hoạch bằng hàm băm.

### 1.2 Hai bài toán (bước 1)

**Bài toán 1: sắp xếp một quan hệ lớn hơn bộ nhớ.**
- Đầu vào: quan hệ $r$ trên $b_r$ khối (Định nghĩa 12.2 [B12 mới]); khóa sắp xếp $A$; bộ nhớ $M$ khối dành cho phép toán, $M<b_r$ (DSC tr. 694, 701).
- Đầu ra: các bản ghi của $r$ theo $A$ không giảm, đọc được tuần tự (thứ tự vật lý, không chỉ thứ tự logic qua chỉ mục, DSC tr. 701).
- Giới hạn tài nguyên: thời gian I/O $b\,t_T+S\,t_S$ (Định nghĩa 12.3 [B12 mới]); không tính ghi kết quả cuối (DSC tr. 693, 703).
- Ví dụ (bước 2): sắp *takes* (400 khối) theo `ID` với $M=3$ và $M=25$. Cách làm thô của sách: đọc theo thứ tự lá của một chỉ mục B+-Tree không phân cụm, mỗi bản ghi một lần đọc ngẫu nhiên: $10\,000\cdot4{,}1=41\,000$ ms, so với một lượt quét $44$ ms (Ví dụ 12.3 [B12 mới]) [tính lại ✓]. Đây là Ví dụ 13.2.

**Bài toán 2: kết nối hai quan hệ.**
- Đầu vào: quan hệ $r$ ($n_r$ bản ghi, $b_r$ khối) và $s$ ($n_s$, $b_s$); điều kiện kết nối $\theta$, trường hợp chính là kết nối bằng $r.A=s.A$ (equi-join) và kết nối tự nhiên (DSC tr. 704); $M$ khối bộ nhớ.
- Đầu ra: mọi cặp $t_r\cdot t_s$ thỏa $\theta$ (DSC tr. 704).
- Giới hạn: như bài toán 1; không tính ghi kết quả.
- Ví dụ (bước 2): *student* ⋈ *takes*; $5\,000\cdot10\,000=5\cdot10^7$ cặp bản ghi (DSC tr. 705). Cách làm thô **kết nối vòng lặp lồng** (DSC Hình 15.5, tr. 705): xấu nhất $5\,000\cdot400+100=2\,000\,100$ lần truyền, $5\,100$ lần định vị, $220{,}41$ s; đổi vòng ngoài thành *takes*: $1\,000\,400$ lần truyền, $10\,400$ lần định vị, $141{,}64$ s; tốt nhất (cả hai vừa bộ nhớ) $500$ lần truyền, 2 lần định vị, $58$ ms (DSC tr. 705) [tính lại ✓]. Đây là Thuật toán 13.4 và Ví dụ 13.4.

### 1.3 Thuật toán chính, cải tiến và giới hạn nối các bước

| Bài toán | Thuật toán | Vai | Giới hạn mở bước sau (có số) |
|---|---|---|---|
| 1 | sắp xếp–trộn ngoài bộ nhớ | chính, vòng đầy đủ | mỗi khối đọc ở lượt trộn là một lần định vị: takes, $M=3$, $6\,268$ lần định vị ($25\,072$ ms) so với $6\,800$ lần truyền ($680$ ms) |
| 1 | đọc $b_b$ khối mỗi lần | cải tiến 1, vòng ngắn | số đường trộn giảm còn $\lfloor M/b_b\rfloor-1$; takes, $M=25$: $b_b=2$ tốn $2\,728$ ms, chậm hơn $b_b=1$ ($1\,848$ ms) vì thêm một lượt |
| 1 | chọn thay thế | cải tiến 2, vòng ngắn | độ dài đoạn phụ thuộc thứ tự đầu vào: đầu vào giảm dần cho đoạn dài đúng $M$; trên Hình 15.4: 3 đoạn thay vì 4 nhưng vẫn 2 lượt |
| 2 | vòng lặp lồng | cách làm thô, mạch 1 | quét $s$ một lần cho mỗi bản ghi của $r$: $2\,000\,100$ lần truyền |
| 2 | vòng lặp lồng theo khối | chính, vòng đầy đủ | vẫn quét cả $s$ $\lceil b_r/(M-2)\rceil$ lần, xét mọi cặp kể cả cặp không khớp |
| 2 | vòng lặp lồng dùng chỉ mục | cải tiến 1 | mỗi bản ghi ngoài một lần tra ngẫu nhiên: $25\,100$ lần truy cập, $102{,}9$ s, chậm hơn theo khối ($4{,}81$ s, $M=3$); cần sẵn chỉ mục |
| 2 | kết nối trộn | cải tiến 2 | phải sắp cả hai quan hệ trước: $M=3$, $9\,100$ lần truyền và $8\,436$ lần định vị |
| 2 | kết nối băm | cải tiến 3 | phân hoạch ghi và đọc lại cả hai quan hệ; khi quan hệ dựng chỉ lớn hơn bộ nhớ một chút, phần bộ nhớ dư không được dùng; khóa lệch gây tràn |
| 2 | kết nối băm lai | cải tiến 4 | lợi ích nhỏ khi $M\ll\sqrt{b_s\,b_b}$ (DSC tr. 718) |

Mọi số của bảng [tính lại ✓]. Thứ tự mạch 5 bám thứ tự §15.5.3–15.5.5 của DSC.

## 2. Cấu trúc chương, mạch và `note-topic-id` (GC-DSFA-2, GC-DSFA-4, NT-DSFA-14 "Bố cục mạch")

Tiêu đề mục `##` đặt như tiêu đề mạch: mạch 2 và 4 mang tên bài toán kèm tên thuật toán chính; mạch 3 và 5 mang tên các cải tiến. Tên tiếng Việt theo VP-DSFA-10. Ranh giới mục trùng ranh giới mạch. Mỗi mục `##` tối đa 4 tiểu mục `###` (GC30), một khối "**Câu hỏi tự kiểm tra.**" (GC27). Thứ tự khối trong mỗi mục theo NT-DSFA-14/GC-DSFA-16: tính chất (kèm chứng minh) → ý tưởng → khối `algorithm` → ví dụ chạy tay → cài đặt (khối ```` ```python fold ````) → đánh giá (bất biến, chi phí; định lý và chứng minh ở đây) → giới hạn mở cải tiến. Ghi chú không có "Bước 1, Bước 2".

| Phần của ghi chú | Tiêu đề dự kiến | `note-topic-id` | Mạch deck |
|---|---|---|---|
| Đoạn dẫn, liên kết deck | (không tiêu đề) | — | 1 |
| Mục tiêu học tập | `## Mục tiêu học tập` | — | 1 |
| Tiên quyết | `## Kiến thức tiên quyết` | `lec-13-topic-01` | 1 |
| Ký hiệu | `## Bảng ký hiệu` | — | 1 |
| Mục 1 | `## 1. Sắp xếp và kết nối quan hệ lớn hơn bộ nhớ` | — | 1 (bước 1–3 của hai bài toán, trong khung NT11) |
| 1.1 | `### 1.1 Bộ nhớ của phép toán và hai quan hệ mẫu` | `lec-13-topic-02` | 1 |
| 1.2 | `### 1.2 Sắp xếp một quan hệ lớn hơn bộ nhớ` | `lec-13-topic-03` | 1 |
| 1.3 | `### 1.3 Kết nối hai quan hệ` | `lec-13-topic-04` | 1 |
| Mục 2 | `## 2. Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ` | — | 2 |
| 2.1 | `### 2.1 Tính chất của bài toán sắp xếp ngoài` | `lec-13-topic-05` | 2 |
| 2.2 | `### 2.2 Tạo đoạn đã sắp và trộn nhiều đường` | `lec-13-topic-06` | 2 |
| 2.3 | `### 2.3 Cài đặt sắp xếp–trộn ngoài bộ nhớ` | `lec-13-topic-07` | 2 |
| 2.4 | `### 2.4 Tính đúng và chi phí` | `lec-13-topic-08` | 2 |
| Mục 3 | `## 3. Khối đệm cho mỗi đoạn và chọn thay thế` | — | 3 |
| 3.1 | `### 3.1 Đọc nhiều khối liền nhau cho mỗi đoạn` | `lec-13-topic-09` | 3 |
| 3.2 | `### 3.2 Chọn thay thế` | `lec-13-topic-10` | 3 |
| Mục 4 | `## 4. Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối` | — | 4 |
| 4.1 | `### 4.1 Tính chất của bài toán kết nối` | `lec-13-topic-11` | 4 |
| 4.2 | `### 4.2 Ghép từng nhóm khối của quan hệ ngoài với quan hệ trong` | `lec-13-topic-12` | 4 |
| 4.3 | `### 4.3 Cài đặt kết nối vòng lặp lồng theo khối` | `lec-13-topic-13` | 4 |
| 4.4 | `### 4.4 Tính đúng, chi phí và chọn quan hệ ngoài` | `lec-13-topic-14` | 4 |
| Mục 5 | `## 5. Kết nối dùng chỉ mục, kết nối trộn, kết nối băm và kết nối băm lai` | — | 5 |
| 5.1 | `### 5.1 Kết nối vòng lặp lồng dùng chỉ mục` | `lec-13-topic-15` | 5 |
| 5.2 | `### 5.2 Kết nối trộn` | `lec-13-topic-16` | 5 |
| 5.3 | `### 5.3 Kết nối băm` | `lec-13-topic-17` | 5 |
| 5.4 | `### 5.4 Kết nối băm lai` | `lec-13-topic-18` | 5 |
| Mục 6 | `## 6. Chọn thuật toán kết nối theo kích thước, bộ nhớ và chỉ mục` | `lec-13-topic-19` | 6 Tổng kết |
| Đọc thêm | `## Đọc thêm: Kết nối trộn lai, điều kiện kết nối phức hợp và bộ lọc bit` (có `<!-- note-collapsed -->`) | `lec-13-topic-20` | không vào deck chính |
| Tình huống | `## Tình huống áp dụng và ứng dụng` | `lec-13-topic-21` | 6 |
| Tóm tắt | `## Tóm tắt chương` | `lec-13-topic-22` | 6 |
| Bài tập củng cố | `## Bài tập củng cố` (một câu, liên kết `exercises.md`, BT-DSFA-3) | `lec-13-topic-23` | recitation |
| Tham khảo | `## Hướng dẫn đọc thêm và tài liệu tham khảo` | `lec-13-topic-24` | 6 |

Ánh xạ mục ↔ mạch (GC-DSFA-4): `## 1` → mạch 1; `## 2` → 2; `## 3` → 3; `## 4` → 4; `## 5` → 5; `## 6` cùng Tình huống, Tóm tắt, Tham khảo → 6; `exercises.md` → recitation.

Chú ý tiêu đề: tiêu đề Mục 5 dài (khoảng 20 âm tiết); deck có thể dùng dạng ngắn "5. Kết nối dùng chỉ mục, kết nối trộn và kết nối băm" khi tiêu đề tràn (R10). Tiêu đề Mục 4.2 nói ý tưởng thay vì lặp tên thuật toán.

## 3. Mục tiêu học tập, khái niệm trọng tâm, kiến thức tiên quyết

### 3.1 Mục tiêu học tập (dòng đi vào ghi chú; `no-ai-slop` Edit; GC16, GC26, NT34)

Sau chương này, người học có thể:

1. Tính số lượt trộn và chi phí của sắp xếp–trộn ngoài bộ nhớ (Mục 1, 2). **Mức: áp dụng.**
2. Chọn số khối đệm cho mỗi đoạn và giải thích vì sao chọn thay thế tạo đoạn dài hơn (Mục 3). **Mức: phân tích.**
3. Chứng minh tính đúng và tính chi phí của kết nối vòng lặp lồng theo khối (Mục 1, 4). **Mức: phân tích** (bất biến), áp dụng (chi phí).
4. Tính chi phí của kết nối dùng chỉ mục, kết nối trộn và kết nối băm (Mục 5). **Mức: áp dụng.**
5. Chọn thuật toán kết nối theo kích thước quan hệ, bộ nhớ và chỉ mục sẵn có (Mục 6). **Mức: phân tích (đánh giá).**

Dạng ngắn ≤ 12 âm tiết cho trang mục tiêu của deck (NT34), storyboard chốt: "Tính chi phí sắp xếp–trộn ngoài bộ nhớ"; "Chọn số khối đệm và cách tạo đoạn"; "Chứng minh tính đúng của kết nối theo khối"; "Tính chi phí các thuật toán kết nối"; "Chọn thuật toán kết nối theo bộ nhớ".

### 3.2 Khái niệm trọng tâm (GC18) và mục tiêu tương ứng

Ba khái niệm trọng tâm; mỗi khái niệm đủ bước bắt buộc của GC18 (vấn đề, trực quan, định nghĩa với ví dụ và phi ví dụ theo GC9, ví dụ có lời giải). Khái niệm không trọng tâm (bộ nhớ của phép toán, kết nối bằng và kết nối tự nhiên, khối đệm, chọn thay thế, kết nối dùng chỉ mục, kết nối trộn, kết nối băm lai) có định nghĩa và một ví dụ tại chỗ dùng.

| Khái niệm | Mục tiêu | Vấn đề | Định nghĩa; ví dụ; phi ví dụ vi phạm đúng một điều kiện | Kết quả |
|---|---|---|---|---|
| **K1. Đoạn đã sắp và lượt trộn** (Mục 2) | 1, 2 | sắp takes 400 khối với $M=3$; đọc qua chỉ mục tốn $41$ s | Định nghĩa 13.5 (đoạn đã sắp, lượt trộn $K$ đường); ví dụ: 4 đoạn của Hình 15.4 sau bước tạo đoạn; phi ví dụ: chia 12 bản ghi thành 4 nhóm 3 bản ghi liền nhau mà không sắp trong nhóm (vi phạm "mỗi đoạn đã sắp"): trộn hai nhóm đầu [g24, a19, d31] và [c33, b14, e16] cho dãy c, b, … không sắp [phi ví dụ do người lập dựng; người soạn tính lại vết] | Mệnh đề 13.6, Bổ đề 13.7, Thuật toán 13.8, Mệnh đề 13.9, Định lý 13.10 |
| **K2. Kết nối vòng lặp lồng theo khối** (Mục 4) | 3, 5 | kết nối vòng lặp lồng trên sinh viên và đăng ký học: $2\,000\,100$ lần truyền | Định nghĩa 13.3 (kết nối, quan hệ ngoài, quan hệ trong) cùng Thuật toán 13.20; ví dụ: hai quan hệ Hình 15.8, mỗi khối 2 bản ghi, $M=4$; phi ví dụ: quét quan hệ trong đúng một lần và chia các khối trong cho các nhóm ngoài theo thứ tự (vi phạm "mỗi nhóm ngoài gặp mọi khối trong"): khối ngoài [a3, b1], [d8, d13], [f7, m5], [q6], khối trong [aA, bG], [cL, dN], [mB]; nhóm 1 (hai khối ngoài đầu) chỉ gặp khối trong 1, nhóm 2 gặp khối trong 2–3; mất hai cặp $(d,8,N)$, $(d,13,N)$ [tính lại ✓] | Mệnh đề 13.18, 13.21, 13.22, Hệ quả 13.23 |
| **K3. Phân hoạch băm và kết nối băm** (Mục 5.3) | 4, 5 | kết nối trộn phải sắp cả hai quan hệ: $9\,100$ lần truyền, $8\,436$ lần định vị khi $M=3$ | Định nghĩa 13.29 (phân hoạch theo $h$, quan hệ dựng, quan hệ dò); ví dụ: Hình 15.8 với $h(v)=$ (thứ tự chữ cái của $v$) mod 3: $s_0=\{c\}$, $s_1=\{a,d,m\}$, $s_2=\{b\}$; $r_0=\{f\}$, $r_1=\{a,d,d,m\}$, $r_2=\{b,q\}$ [tính lại ✓]; phi ví dụ: phân hoạch $r$ bằng $h$ nhưng $s$ bằng hàm khác (vi phạm "cùng hàm băm"): cặp khớp nằm ở hai chỉ số khác nhau và bị bỏ sót | Mệnh đề 13.19, Hệ quả 13.30, Thuật toán 13.31, Mệnh đề 13.32 |

Câu hỏi về lý do một bước trong chứng minh trọng tâm (GC27): bước "mỗi lượt chia số đoạn cho $K$" của Bổ đề 13.7, và bước "cặp khớp nằm cùng chỉ số" của Hệ quả 13.30.

### 3.3 Kiến thức tiên quyết (GC16, GC-DSFA-5; câu quy ước: "Số hiệu `01.k` chỉ ghi chú Bài 01; tương tự `02.k`, `12.k`")

| Nhóm kiến thức | Số hiệu | Phát biểu lại bằng ký hiệu Bài 13 | Dùng ở |
|---|---|---|---|
| Khối, lượt quét, bộ nhớ $M$ khối | Định nghĩa 01.4, Mệnh đề 01.5 (Bài 01) | một lượt đọc và ghi tệp $b$ khối tốn $2b$ lần truyền; $p$ lượt tốn $2pb$ | Mục 2 |
| Quan hệ, tệp trên khối | Định nghĩa 12.1, 12.2 [B12 mới] | $r$ có $n_r$ bản ghi, $f_r$ bản ghi mỗi khối, $b_r=\lceil n_r/f_r\rceil$ khối | mọi mục |
| Mô hình chi phí I/O | Định nghĩa 12.3, Ví dụ 12.3 [B12 mới] | truyền $b$ khối, định vị $S$ lần tốn $b\,t_T+S\,t_S$; 400 khối liền nhau $44$ ms, rải rác $1\,640$ ms | mọi mục |
| Bộ đệm | Nhận xét 12.4 [B12 mới] | khối đã có trong bộ đệm không tốn lần đọc | Mục 5.1 |
| B+-Tree và tra cứu | Định nghĩa 12.13, Thuật toán 12.14 (TÌM-LÁ, TÌM), 12.15 (TÌM-KHOẢNG), Mệnh đề 12.18 [B12 mới] | truy vấn điểm đọc $h_i$ nút và 1 khối bản ghi, tốn $(h_i+1)(t_S+t_T)$ | Mục 5.1 |
| Cận chiều cao, nút trong trong bộ đệm | Định lý 12.19, Nhận xét 12.20, Ví dụ 12.15 [B12 mới] | takes với B+-Tree bậc 20 có $h_i=4$: $20{,}5$ ms mỗi lần tra, $8{,}2$ ms khi nút trong ở bộ đệm | Mục 5.1 |
| Chỉ mục băm tĩnh, hệ số dự phòng, khóa lệch | Định nghĩa 12.23, Mệnh đề 12.25, Nhận xét 12.26 [B12 mới] | $n_B=(n_r/f_r)(1+d)$; tra cứu đọc $1+c$ khối; khóa lệch làm chuỗi dài | Mục 5.1, 5.3 |
| Trộn hai danh sách đã sắp | Thuật toán 12.32 (TRỘN), Mệnh đề 12.33 [B12 mới] | một lượt song song, $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so | Mục 2, 5.2 |
| Trộn $q$ danh sách bằng cấu trúc heap | Thuật toán 12.40 (VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO), Mệnh đề 12.41 [B12 mới] | $O(q+T\log(q+1))$ phép toán; heap giữ phần tử nhỏ nhất chưa lấy của mỗi danh sách | Mục 2, 3.2 |
| Sắp xếp trong bộ nhớ | CTDL | sắp $M$ khối bản ghi trong bộ nhớ bằng sắp xếp nhanh hay sắp xếp trộn, không tốn I/O | Mục 2 |
| Hàm phân phối theo khóa | Định nghĩa 02.8 (Bài 02) | hàm $h$ đưa mỗi khóa tới một trong $r$ tác vụ; mọi cặp cùng khóa tới cùng tác vụ | Mục 5.3 (một câu móc nối, không bắt buộc; R12) |

"**Câu hỏi ôn nhanh.**" (dự kiến, lời giải gập): (1) tính $\lceil\log_2(400/3)\rceil$ [$=8$]; (2) đọc 100 khối liền nhau rồi 400 khối liền nhau ở chỗ khác: tính thời gian [$2\cdot4+500\cdot0{,}1=58$ ms]; (3) B+-Tree $h_i=4$, không bộ đệm: thời gian một lần tra điểm [$20{,}5$ ms] [tính lại ✓].

## 4. Bảng ký hiệu (GC7, GC-DSFA-5; khớp Bài 12)

| Ký hiệu | Ý nghĩa | Miền hoặc kiểu | Ghi chú khớp Bài 12 |
|---|---|---|---|
| $r$, $s$ | quan hệ; trong kết nối: $r$ ngoài (hoặc dò), $s$ trong (hoặc dựng) | | DSC dùng $s$ làm quan hệ dựng (tr. 713) |
| $A$ | thuộc tính sắp xếp; thuộc tính kết nối chung của $r$ và $s$ | | Bài 12: khóa tìm kiếm |
| $n_r$, $f_r$, $b_r$ (và $n_s$, $f_s$, $b_s$) | số bản ghi, hệ số khối, số khối | số nguyên dương | như Bài 12 |
| $t_T$; $t_S$ | thời gian truyền một khối; thời gian định vị | ms | như Bài 12 |
| $b$; $S$ | số lần truyền; số lần định vị của một phép toán | số nguyên không âm | như Bài 12 |
| $M$ | số khối bộ nhớ dành cho phép toán | số nguyên, $M\ge3$ | như Bài 01 |
| $D$ | số đoạn đã sắp sau bước tạo đoạn, $D=\lceil b_r/M\rceil$ | số nguyên dương | DSC không đặt tên; không dùng $N$ vì Bài 12 dùng $N$ cho số khóa ở lá (R9) |
| $b_b$ | số khối đọc hay ghi liền nhau mỗi lần cho một đoạn hay một phân hoạch | $1\le b_b\le M/2$ | DSC tr. 702 |
| $K$ | số đường trộn của một lượt, $K=\lfloor M/b_b\rfloor-1$ | số nguyên $\ge2$ | |
| $p$ | số lượt trộn | số nguyên không âm | |
| $\theta$; $t_r\cdot t_s$ | điều kiện kết nối; bản ghi ghép từ $t_r$, $t_s$ | | DSC tr. 704 |
| $h_i$ | chiều cao B+-Tree | | như Bài 12 |
| $c_s$ | thời gian một lần tìm trên $s$ các bản ghi khớp một bản ghi ngoài | ms | DSC gọi $c$; Bài 12 dùng $c$ cho số thùng tràn (R9) |
| $h$; $n_h$ | hàm băm phân hoạch; số phân hoạch | $h:\text{miền của }A\to\{0,\ldots,n_h-1\}$ | DSC: $\{0,\ldots,n_h\}$, tức $n_h+1$ phân hoạch (tr. 712); chọn $n_h$ phân hoạch đánh số từ 0 cho khớp Bài 12 ($n_B$ thùng); ghi lệch ở `review-log.md` (R9) |
| $r_i$, $s_i$ | phân hoạch thứ $i$ của $r$, $s$ | | |
| $d$ | hệ số dự phòng | $d>0$ | như Định nghĩa 12.23 [B12 mới] |

16 dòng (GC7 "khoảng 15"): ghi lý do trong `review-log.md` (cả hai bài toán và năm thuật toán kết nối dùng chung). $G_s$ (nhóm bản ghi cùng giá trị $A$ của $s$ trong kết nối trộn; DSC gọi $S_s$, đổi để khỏi trùng $S$ số lần định vị) chỉ dùng ở Mục 5.2, gọi tên tại chỗ.

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10, VP2, VP4)

Quy tắc: tên tiếng Việt dùng trong mọi tiêu đề, khối và mục tiêu; tiếng Anh trong ngoặc ở lần đầu trong mỗi tài liệu, kèm mọi tên tiếng Anh thông dụng; sau đó chỉ tên tiếng Việt. Cột "Giữ tiếng Anh?" chỉ "có" khi thuộc ngoại lệ của VP-DSFA-10, kèm lý do.

| Tiếng Việt (dùng trong bài) | Mọi tên tiếng Anh thông dụng | Giữ tiếng Anh? | Ghi chú; lệch so với Bài 12 hay `source.md` |
|---|---|---|---|
| xử lý truy vấn | query processing | không | |
| sắp xếp ngoài bộ nhớ (sắp xếp ngoài) | external sorting | không | |
| sắp xếp–trộn ngoài bộ nhớ | external sort–merge (algorithm), external merge sort | không | `source.md`, mục 0 của `NGUYEN-TAC-HOC-PHAN.md` viết "External Sort-Merge"; đổi theo VP-DSFA-10 |
| đoạn đã sắp (gọi tắt "đoạn" khi rõ) | run, sorted run | không | `source.md` viết "run"; phương án khác "đường chạy" (R1) |
| tạo đoạn; giai đoạn tạo đoạn | run generation | không | |
| lượt trộn; trộn $K$ đường | merge pass; $K$-way merge ($N$-way merge, $k$-way merge) | không | DSC viết $N$-way merge; Bài 13 dùng $K$ vì Bài 12 dùng $N$, $k$ với nghĩa khác (mục 4) |
| khối đệm (của một đoạn); bộ đệm ra | buffer block; output buffer | không | "bộ đệm" như Nhận xét 12.4 |
| chọn thay thế | replacement selection | không | `source.md` viết "Replacement Selection" |
| bản ghi để dành (cho đoạn sau) | (CS764 tr. 19: "save new tuple for next run"; không có tên riêng) | không | tên mô tả của học phần |
| kết nối (phép kết nối) | join | không | tiêu đề bài đã dùng "kết nối"; ghi chú Bài 15 cũ dùng "phép nối" (không còn hiệu lực) |
| kết nối theta; kết nối bằng; kết nối tự nhiên | theta join; equi-join; natural join | không | |
| điều kiện kết nối; thuộc tính kết nối | join condition; join attribute(s) | không | |
| quan hệ ngoài; quan hệ trong | outer relation; inner relation | không | |
| kết nối vòng lặp lồng | nested-loop join | không | `source.md` viết "Nested-Loop" |
| kết nối vòng lặp lồng theo khối | block nested-loop join | không | `source.md` viết "Block Nested-Loop" |
| kết nối vòng lặp lồng dùng chỉ mục | indexed nested-loop join, index nested-loop join | không | `source.md` viết "Indexed Nested-Loop" |
| chỉ mục tạm | temporary index | không | |
| kết nối trộn | merge join, sort-merge join | không | `source.md` viết "Merge Join" |
| nhóm cùng giá trị kết nối | group of tuples with the same join-attribute value | không | ký hiệu $G_s$ (DSC $S_s$) |
| kết nối trộn lai (đọc thêm) | hybrid merge join | không | |
| kết nối băm | hash join | không | `source.md` viết "Hash Join" |
| phân hoạch; phân hoạch băm; phân hoạch đệ quy | partition, partitioning; hash partitioning; recursive partitioning | không | "phân hoạch" đã dùng ở Bài 10 (Mệnh đề 10.31) và các bài khác (69 lần) |
| quan hệ dựng; quan hệ dò; pha dựng; pha dò | build input (build relation); probe input (probe relation); build phase; probe phase | không | ghi chú Bài 15 cũ dùng "phía xây/dò" (không còn hiệu lực) |
| tràn bảng băm; giải quyết tràn; tránh tràn | hash-table overflow; overflow resolution; overflow avoidance | không | "tràn" như "tràn thùng" ở Bài 12 |
| phân hoạch lệch; khóa lệch | skewed partitioning; skew | không | "khóa lệch" như Nhận xét 12.26 |
| hệ số dự phòng | fudge factor | không | như Định nghĩa 12.23 [B12 mới] |
| kết nối băm lai | hybrid hash join | không | `source.md` viết "Hybrid Hash Join" |
| kết nối băm GRACE (chỉ một câu, đọc thêm) | GRACE hash join | có, cho chữ "GRACE" | tên riêng của hệ thống GRACE; đề cương (`source.md` Buổi 15) nhắc "Grace Hash Join"; kết nối băm của DSC §15.5.5 chính là thuật toán này |
| bộ tối ưu truy vấn; kế hoạch thực thi | query optimizer; query-evaluation plan | không | |
| bộ lọc bit (đọc thêm) | bit-vector filter, Babb array, bitmap filter | không | CS764 tr. 51; móc với bộ lọc Bloom (Bài 08) |
| B+-Tree | B+-tree | có | từ quá thông dụng, như Bài 12; quyết định của Bài 12 giữ |
| I/O; SQL; CPU; `ORDER BY`, `GROUP BY` | — | có | viết tắt chuẩn; từ khóa SQL là mã |
| MapReduce; Hadoop; PostgreSQL | — | có | tên riêng, phần mềm |
| cấu trúc heap; VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | heap | "heap" có | VP-DSFA-9, như Bài 12 |

Lệch cần thống nhất với Bài 12 (R1): Bài 12 dựng lại viết "danh sách đã xếp" (Thuật toán 12.32, 2 lần trong ghi chú hiện tại); các ghi chú khác của học phần viết "đã sắp" (16 lần). Bài 13 dùng "đã sắp".

## 6. Khối nội dung theo mục (thứ tự NT-DSFA-14; vai, số hiệu dự kiến, mức chứng minh, nguồn)

Bộ đếm (GC19, GC-DSFA-11): một bộ đếm chung `13.k` cho Định nghĩa, Định lý, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán; bộ đếm riêng cho Ví dụ (VD), Bài tập (BT), Tình huống (TH). Cột "Bước" là vị trí trong NT-DSFA-14, chỉ dùng để lập kế hoạch. "Đầy đủ" nghĩa là chứng minh viết hết các bước; "phát biểu có dẫn nguồn" theo GC22 và GC25.

### Mục 1. Sắp xếp và kết nối quan hệ lớn hơn bộ nhớ (mạch 1; bước 1–3 của hai bài toán)

Đoạn mở Mục 1 (GC-DSFA-3): một câu nhắc Bài 12 (Định nghĩa 12.3, Mệnh đề 12.18 [B12 mới]: tìm vài bản ghi tốn vài lần đọc khối); bài toán có số mà công cụ cũ chưa giải: liệt kê *takes* theo `ID` và ghép mỗi bản ghi đăng ký với bản ghi sinh viên. Hình cấu trúc chương (H1, mục 12) có đoạn đọc hình.

| `###` | Khối theo thứ tự | Vai | Bước | Chứng minh | Nguồn |
|---|---|---|---|---|---|
| 1.1 | VD 13.1 Bảng sinh viên và bảng đăng ký học ($n$, $b$, $f$: 5 000, 100, 50; 10 000, 400, 25; thuộc tính chung `ID`); nhắc Bài 01 §2.4 đã dùng bảng sinh viên với $M=20$ | Ví dụ | — | — | DSC §15.5, tr. 704; lược đồ *takes*, *student* ở DSC Ch. 2 (người soạn kiểm trang hình) |
| 1.1 | Định nghĩa 13.1 (Bộ nhớ của một phép toán): $M$ khối; hệ thống cấp theo phép toán | Định nghĩa | — | — | DSC §15.2, tr. 694 |
| 1.2 | Định nghĩa 13.2 (Bài toán sắp xếp ngoài bộ nhớ): đầu vào, đầu ra thứ tự vật lý, giới hạn $M<b_r$ | Định nghĩa (bài toán) | 1 | — | DSC §15.4, tr. 701 |
| 1.2 | VD 13.2 (Sắp bảng đăng ký học qua chỉ mục): $10\,000$ lần đọc ngẫu nhiên, $41$ s, so với một lượt quét $44$ ms | Ví dụ | 2 | — | lập luận DSC tr. 701; số tính từ Định nghĩa 12.3 |
| 1.2 | đoạn ứng dụng và bảng U1 (mục 7) | văn xuôi, bảng | 3 | — | mục 7 |
| 1.3 | Định nghĩa 13.3 (Kết nối): kết nối theta, kết nối bằng, kết nối tự nhiên, $t_r\cdot t_s$, quan hệ ngoài, quan hệ trong | Định nghĩa | 1 | — | DSC §15.5, §15.5.1, tr. 704 |
| 1.3 | VD 13.3 (Một bản ghi sinh viên và các bản ghi đăng ký của người đó): ghép theo `ID`; bản ghi lấy từ hình dữ liệu mẫu của DSC Ch. 2 | Ví dụ | 2 | — | người soạn kiểm trang hình |
| 1.3 | Thuật toán 13.4 (Kết nối vòng lặp lồng), 4 dòng, cách làm thô; VD 13.4 (chi phí trên sinh viên và đăng ký học: xấu nhất với hai cách chọn quan hệ ngoài, tốt nhất) | Thuật toán, Ví dụ | 2 | — (chi phí đếm thẳng trong ví dụ) | DSC Hình 15.5, tr. 705 |
| 1.3 | đoạn ứng dụng và bảng U2 (mục 7) | văn xuôi, bảng | 3 | — | mục 7 |
| cuối mục | Bài tập 13.1 (PE 15.3, phần vòng lặp lồng: $b_1$, $b_2$, số lần truyền và lần định vị với hai cách chọn quan hệ ngoài; tr. 736; lời giải chính thức thiếu số lần định vị) | Bài tập | 10 | — | DSC tr. 736 |

Câu hỏi tự kiểm tra Mục 1 (2 câu): vì sao đọc theo chỉ mục không phân cụm tốn một lần đọc cho mỗi bản ghi; vì sao đặt *takes* (nhiều bản ghi hơn) làm quan hệ ngoài lại giảm số lần truyền ($n_r b_s$: $10\,000\cdot100<5\,000\cdot400$) nhưng tăng số lần định vị. Kết mục (GC15): vòng lặp lồng đọc $s$ $n_r$ lần; sắp xếp qua chỉ mục tốn một lần định vị mỗi bản ghi.

### Mục 2. Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ (mạch 2)

| `###` | Khối theo thứ tự | Vai | Bước | Chứng minh | Nguồn |
|---|---|---|---|---|---|
| 2.1 | Danh sách bốn tính chất, mỗi dòng một tính chất kèm số (VP11): đọc tuần tự rẻ hơn đọc rải rác 37 lần (Ví dụ 12.3 [B12 mới]); $M$ khối sắp được trong bộ nhớ không tốn thêm I/O; trộn $K$ đoạn đã sắp chỉ cần khối đầu chưa đọc của mỗi đoạn; mỗi lượt trộn giảm số đoạn $K$ lần | văn xuôi | 4 | — | DSC §15.4.1, tr. 701–702 |
| 2.1 | Định nghĩa 13.5 (Đoạn đã sắp, lượt trộn $K$ đường); ví dụ và phi ví dụ của K1 (mục 3.2) | Định nghĩa | 4 | — | DSC tr. 701–702 |
| 2.1 | Mệnh đề 13.6 (Trộn $K$ đoạn với $K+1$ khối bộ nhớ): một khối cho mỗi đoạn vào, một khối ra; mỗi khối vào đọc đúng một lần | Mệnh đề | 4 | đầy đủ, dẫn bất biến của Mệnh đề 12.41 [B12 mới] | DSC tr. 702 |
| 2.1 | Bổ đề 13.7 (Số lượt trộn): từ $D$ đoạn, trộn $K$ đường cần $p=\lceil\log_K D\rceil$ lượt | Bổ đề | 4 | đầy đủ, quy nạp: sau lượt $j$ còn $\lceil D/K^j\rceil$ đoạn | DSC tr. 702 (phát biểu bằng lời) |
| 2.2 | Ý tưởng (một đoạn văn: tương tự sắp xếp trộn trong bộ nhớ, khác ở chỗ mỗi đoạn nằm trên đĩa và một lượt trộn $M-1$ đường); Thuật toán 13.8 (Sắp xếp–trộn ngoài bộ nhớ): SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN, TRỘN-NHIỀU-ĐƯỜNG (mục 8) | Thuật toán | 5–6 | — | DSC §15.4.1, giả mã trong thân bài tr. 701–702 |
| 2.2 | VD 13.5 (Sắp mười hai bản ghi với ba khối bộ nhớ), ngay sau khối thuật toán: $f_r=1$, $M=3$, $K=2$; 4 đoạn [a19, d31, g24], [b14, c33, e16], [d21, m3, r16], [a14, d7, p2]; lượt 1 còn 2 đoạn, lượt 2 còn 1; bảng vết, cột đặt theo tên hàm con (GC29) | Ví dụ (chạy tay) | 6 | — | DSC Hình 15.4, tr. 703 (vẽ lại; dẫn trong chú thích hình, GC25) |
| 2.3 | Danh sách ≤ 5 điểm cài đặt (sắp trong bộ nhớ bằng `sorted`, heap của `heapq`, đếm khối bằng `Dia`) + khối ```` ```python fold ```` `tao_doan`, `tron_nhieu_duong`, `mot_luot_tron`, `sap_xep_ngoai` (mục 8) | cài đặt | 7 | — | mã do học phần viết |
| 2.4 | Mệnh đề 13.9 (Tính đúng): bất biến "sau mỗi lượt, mỗi đoạn đã sắp và các đoạn phân hoạch tập bản ghi của $r$"; dừng sau $p$ lượt với một đoạn | Mệnh đề | 8 | đầy đủ (khởi tạo, duy trì, kết thúc; nhãn bước chung với giả mã, GC29) | DSC tr. 702; dạng bất biến theo CLRS |
| 2.4 | Định lý 13.10 (Chi phí của sắp xếp–trộn ngoài bộ nhớ): $b_b=1$, $p=\lceil\log_{M-1}(b_r/M)\rceil$; số lần truyền $b_r(2p+1)$; số lần định vị $2\lceil b_r/M\rceil+b_r(2p-1)$; không tính ghi kết quả cuối | Định lý | 8 | đầy đủ, đếm theo lượt, dẫn Mệnh đề 01.5 và Bổ đề 13.7 | DSC §15.4.2, tr. 702–704 |
| 2.4 | VD 13.6 (Chi phí sắp bảng đăng ký học): $M=3$: $p=8$, $6\,800$ lần truyền, $6\,268$ lần định vị, $25\,752$ ms; $M=25$: $p=1$, $1\,200$, $432$, $1\,848$ ms; kiểm lại Hình 15.4: 60 lần truyền, 44 lần định vị [tính lại ✓] | Ví dụ | 8 | — | DSC tr. 703–704, 711 |
| 2.4 | Nhận xét 13.11 (Một lượt trộn là đủ khi nào): chi phí không phụ thuộc thứ tự đầu vào; $b_r\le M$ thì không có lượt trộn; $b_r\le M(M-1)$ thì một lượt | Nhận xét | 8 | lập luận ngắn trong khối | suy từ Định lý 13.10 |
| cuối mục | Bài tập 13.2 (PE 15.1, tr. 736; có lời giải chính thức nhưng lời giải trộn 3 đường, lệch §15.4.1; lời giải của học phần trộn 2 đường, ghi lệch ở `review-log.md`) | Bài tập | 10 | — | DSC tr. 736 |

Câu hỏi tự kiểm tra Mục 2 (3 câu): lý do bước "mỗi lượt chia số đoạn cho $K$" (GC27); số lượt khi $b_r=400$, $M=21$ [$\lceil\log_{20}(400/21)\rceil=1$]; vì sao trộn $M-1$ đường chứ không $M$. Kết mục (giới hạn mở Mục 3): với $M=3$, lần định vị chiếm $25\,072$ trong $25\,752$ ms (97%).

### Mục 3. Khối đệm cho mỗi đoạn và chọn thay thế (mạch 3; mỗi cải tiến một vòng ngắn ý tưởng, giả mã, chạy tay, chi phí)

| `###` | Khối theo thứ tự | Vai | Bước | Chứng minh | Nguồn |
|---|---|---|---|---|---|
| 3.1 | Ý tưởng: đọc và ghi $b_b$ khối liền nhau mỗi lần, đổi lại số đường trộn còn $K=\lfloor M/b_b\rfloor-1$ | văn xuôi | 9 (5) | — | DSC tr. 702 |
| 3.1 | Thuật toán 13.12 (Trộn nhiều đường theo lô): TRỘN-NHIỀU-ĐƯỜNG gọi ĐỌC-LÔ thay cho đọc một khối | Thuật toán (phụ) | 9 (6) | — | DSC tr. 702 |
| 3.1 | Mệnh đề 13.13 (Chi phí với $b_b$ khối đệm): $p=\lceil\log_K(b_r/M)\rceil$; số lần truyền $b_r(2p+1)$; số lần định vị $2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$ | Mệnh đề | 9 (8) | đầy đủ, sửa phép đếm của Định lý 13.10 | DSC tr. 702–704 |
| 3.1 | VD 13.7 (Chọn $b_b$ cho bảng đăng ký học, $M=25$): bảng $b_b\in\{1,2,4,5,6,8\}$: $p=1,2,2,2,3,4$; thời gian $1\,848$; $2\,728$; $1\,528$; $1\,288$; $1\,748$; $1\,888$ ms; nhỏ nhất ở $b_b=5$ [tính lại ✓] | Ví dụ (chạy tay ở mức chi phí) | 9 (6, 8) | — | công thức DSC; số do học phần tính |
| 3.2 | Ý tưởng: giữ một cấu trúc heap chiếm $M$ khối (bỏ qua khối đệm vào, ra như CS764; ghi giả thiết); bản ghi mới không nhỏ hơn bản ghi vừa ghi ra thì vào đoạn hiện tại, nhỏ hơn thì để dành cho đoạn sau | văn xuôi | 9 (5) | — | CS764 tr. 18–20 |
| 3.2 | Thuật toán 13.14 (Chọn thay thế): CHỌN-THAY-THẾ gọi VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO của Thuật toán 12.40 [B12 mới]; đủ các bước CS764 bỏ qua: lấy đỉnh ra bộ đệm ra, đọc bản ghi mới sau mỗi lần lấy, mở đoạn mới bằng các bản ghi để dành khi heap của đoạn hiện tại rỗng | Thuật toán (phụ) | 9 (6) | — | CS764 tr. 19 (giả mã thiếu bước) |
| 3.2 | VD 13.8 (Chọn thay thế trên mười hai bản ghi của Hình 15.4, heap 3 bản ghi): 3 đoạn dài 6, 4, 2: [a19, c33, d31, e16, g24, r16], [b14, d21, m3, p2], [a14, d7]; vẫn 2 lượt trộn hai đường [tính lại ✓] | Ví dụ (chạy tay) | 9 (6) | — | dữ liệu DSC Hình 15.4 |
| 3.2 | Mệnh đề 13.15 (Tính chất của chọn thay thế): (a) mỗi đoạn đã sắp; (b) mọi đoạn trừ đoạn cuối dài ít nhất $M$ khối; (c) đầu vào đã sắp cho đúng một đoạn | Mệnh đề | 9 (8) | đầy đủ (bất biến của heap; đếm bản ghi để dành) — quyết định của tác giả 2026-12-22 | do học phần chứng minh |
| 3.2 | Nhận xét 13.16 (Độ dài đoạn trung bình $2M$): khi khóa đến theo thứ tự ngẫu nhiên, đoạn dài trung bình $2M$ khối, nên số đoạn khoảng $b_r/(2M)$; phát biểu có dẫn Knuth, *The Art of Computer Programming*, Vol. 3, §5.4.1, kèm giải thích trực quan "xe ủi tuyết" (snowplow); không chứng minh — quyết định của tác giả 2026-12-22. Đầu vào giảm dần cho mọi đoạn dài đúng $M$ khối (một câu, suy từ thuật toán) | Nhận xét | 9 (8) | phát biểu có dẫn nguồn (GC22, GC25) | Knuth TAOCP 3 §5.4.1 (không có trong repo, R3); CS764 tr. 16–21 |
| 3.2 | Nhận xét 13.17 (Trong thực hành): PostgreSQL đến bản 10 dùng chọn thay thế cho đoạn đầu khi bảng nhỏ, từ bản 11 bỏ, chỉ tạo đoạn bằng sắp xếp nhanh | Nhận xét (Trong thực hành), một khối của Mục 3 (GC14) | 3 | — | tài liệu PostgreSQL 9.6, ghi chú phát hành 11 (bảng U4) |
| cuối mục | Bài tập 13.3 (PE 15.9, tr. 738; có lời giải chính thức, định tính); Bài tập 13.4 (học phần dựng, BT-DSFA-1: mục tiêu không có bài giáo trình): chạy chọn thay thế trên mười hai bản ghi của PE 15.1, heap 3 bản ghi; kết quả 3 đoạn dài 7, 3, 2 so với 4 đoạn của Bài tập 13.2 [tính lại ✓] | Bài tập | 10 | — | DSC tr. 736, 738 |

Câu hỏi tự kiểm tra Mục 3 (2 câu): vì sao $b_b=2$ chậm hơn $b_b=1$ ở VD 13.7; đầu vào giảm dần 12 bản ghi với heap 3 bản ghi cho bao nhiêu đoạn [4]. Kết mục (giới hạn mở Mục 4): hai cải tiến giảm số lần định vị hoặc số đoạn, nhưng mỗi lượt vẫn đọc và ghi cả quan hệ.

### Mục 4. Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối (mạch 4)

| `###` | Khối theo thứ tự | Vai | Bước | Chứng minh | Nguồn |
|---|---|---|---|---|---|
| 4.1 | Danh sách tính chất (VP11): mọi cặp phải được xét khi $\theta$ tùy ý; một khối của $s$ trong bộ nhớ ghép được với mọi khối của $r$ đang ở bộ nhớ; với kết nối bằng, cặp khớp có cùng giá trị kết nối | văn xuôi | 4 | — | DSC tr. 704–707, 718 |
| 4.1 | Mệnh đề 13.18 (Phân rã theo nhóm khối): chia $r$ thành các nhóm khối $B_1,\ldots,B_g$ và $s$ thành các khối $C_1,\ldots,C_{b_s}$; $r\bowtie_\theta s=\bigcup_{j,k}(B_j\bowtie_\theta C_k)$, các phần rời nhau | Mệnh đề | 4 | đầy đủ (phân phối của kết nối với hợp rời) | học phần phát biểu; nền của DSC Hình 15.6 |
| 4.1 | Mệnh đề 13.19 (Phân rã kết nối bằng theo một hàm của giá trị kết nối): với mọi hàm $g$ trên miền của $A$, đặt $r_i=\{t\in r: g(t[A])=i\}$, $s_i$ tương tự; $r\bowtie_{r.A=s.A}s=\bigcup_i(r_i\bowtie s_i)$ | Mệnh đề | 4 | đầy đủ (hai bản ghi khớp có cùng $A$ nên cùng $g$) | DSC tr. 712–713 (lập luận cho phân hoạch băm), phát biểu tổng quát do học phần đặt để Mục 5 dùng ba lần: $g$ đồng nhất cho kết nối dùng chỉ mục, thứ tự cho kết nối trộn, $h$ cho kết nối băm |
| 4.2 | Ý tưởng (một đoạn: tương tự vòng lặp lồng, khác ở chỗ mỗi lần quét $s$ phục vụ cả nhóm $M-2$ khối của $r$); Thuật toán 13.20 (Kết nối vòng lặp lồng theo khối): KẾT-NỐI-THEO-KHỐI gọi NẠP-NHÓM và GHÉP-KHỐI (mục 8); viết thẳng dạng $M-2$ khối ngoài của tr. 707, dạng một khối của Hình 15.6 là trường hợp $M=3$ | Thuật toán | 5–6 | — | DSC Hình 15.6 tr. 706; tr. 707 |
| 4.2 | VD 13.9 (Kết nối hai quan hệ của Hình 15.8 theo khối), ngay sau khối thuật toán: 2 bản ghi mỗi khối, $M=4$, nhóm 2 khối; $r$: [a3, b1], [d8, d13], [f7, m5], [q6]; $s$: [aA, bG], [cL, dN], [mB]; 2 nhóm, mỗi nhóm quét 3 khối của $s$; 5 bản ghi kết quả (a,3,A), (b,1,G), (d,8,N), (d,13,N), (m,5,B); $2\cdot3+4=10$ lần truyền, 4 lần định vị [tính lại ✓] | Ví dụ (chạy tay) | 6 | — | dữ liệu DSC Hình 15.8 tr. 710; cách chia khối do học phần đặt |
| 4.3 | Danh sách ≤ 5 điểm cài đặt + khối ```` ```python fold ```` `ket_noi_theo_khoi` (mục 8) | cài đặt | 7 | — | mã do học phần viết |
| 4.4 | Mệnh đề 13.21 (Tính đúng): bất biến "sau nhóm thứ $j$, đầu ra là $(B_1\cup\cdots\cup B_j)\bowtie_\theta s$"; dùng Mệnh đề 13.18 | Mệnh đề | 8 | đầy đủ (khởi tạo, duy trì, kết thúc) | học phần |
| 4.4 | Mệnh đề 13.22 (Chi phí): $\lceil b_r/(M-2)\rceil\,b_s+b_r$ lần truyền, $2\lceil b_r/(M-2)\rceil$ lần định vị; $s$ vừa bộ nhớ thì $b_r+b_s$ lần truyền, 2 lần định vị | Mệnh đề | 8 | đầy đủ (đếm số nhóm) | DSC tr. 706–707 |
| 4.4 | Hệ quả 13.23 (Chọn quan hệ ngoài): khi không quan hệ nào vừa bộ nhớ, quan hệ ít khối hơn làm quan hệ ngoài; khi một quan hệ vừa bộ nhớ, đặt nó làm quan hệ trong | Hệ quả | 8 | đầy đủ (so hai biểu thức) | DSC tr. 705, 706 |
| 4.4 | VD 13.10 (Chi phí trên bảng sinh viên và bảng đăng ký học): $M=3$, sinh viên ngoài: $40\,100$ lần truyền, $200$ lần định vị, $4\,810$ ms; đăng ký học ngoài: $40\,400$, $800$, $7\,240$ ms; $M=20$, sinh viên ngoài: $2\,500$, $12$, $298$ ms; đăng ký học ngoài: $2\,700$, $46$, $454$ ms [tính lại ✓]; phi ví dụ của K2 (mục 3.2) | Ví dụ | 8 | — | DSC tr. 706–707; số $M=20$ do học phần tính |
| 4.4 | Nhận xét 13.24 (Trong thực hành): MySQL 5.7 gom bản ghi của quan hệ ngoài vào bộ đệm kết nối (join buffer) theo cách này; MySQL 8.0.20 thay bằng kết nối băm cho kết nối bằng. Kèm một câu: khi $A$ là khóa của $s$, dừng quét ở lần khớp đầu (DSC tr. 707) | Nhận xét (Trong thực hành) | 3 | — | bảng U5 |
| cuối mục | Bài tập 13.5 (PE 15.5, tr. 737; có lời giải chính thức, tr. 114) | Bài tập | 10 | — | DSC tr. 737 |

Câu hỏi tự kiểm tra Mục 4 (2 câu): bước nào của chứng minh Mệnh đề 13.21 cần "mỗi nhóm gặp mọi khối của $s$"; với $M=3$, vì sao đặt bảng đăng ký học làm quan hệ ngoài tốn $7\,240$ ms so với $4\,810$ ms. Kết mục (giới hạn mở Mục 5): mọi cặp được xét, kể cả $5\cdot10^7$ cặp không khớp; với kết nối bằng, Mệnh đề 13.19 cho phép chỉ xét các cặp cùng giá trị.

### Mục 5. Kết nối dùng chỉ mục, kết nối trộn, kết nối băm và kết nối băm lai (mạch 5; mỗi cải tiến một vòng ngắn)

Mỗi tiểu mục mở bằng giới hạn của bước trước có số (bảng mục 1.3), dùng Mệnh đề 13.19 với một hàm $g$ khác, rồi ý tưởng, giả mã, chạy tay trên Hình 15.8, chi phí trên bảng sinh viên và bảng đăng ký học.

| `###` | Khối theo thứ tự | Vai | Bước | Chứng minh | Nguồn |
|---|---|---|---|---|---|
| 5.1 | Ý tưởng: có chỉ mục trên $s.A$ thì tra các bản ghi khớp thay cho quét $s$ | văn xuôi | 9 (5) | — | DSC §15.5.3 tr. 707 |
| 5.1 | Thuật toán 13.25 (Kết nối vòng lặp lồng dùng chỉ mục): gọi TÌM, TÌM-KHOẢNG (Thuật toán 12.14, 12.15 [B12 mới]) hoặc tra chỉ mục băm (Mệnh đề 12.25 [B12 mới]); VD 13.11 chạy tay trên Hình 15.8: 7 lần tra, 5 lần có kết quả | Thuật toán, Ví dụ | 9 (6) | — | DSC tr. 707 |
| 5.1 | Mệnh đề 13.26 (Chi phí): $b_r(t_T+t_S)+n_r\,c_s$, $c_s$ là thời gian một lần tra trên $s$ | Mệnh đề | 9 (8) | đầy đủ (đếm) | DSC tr. 707 |
| 5.1 | VD 13.12 (Bảng sinh viên ngoài, B+-Tree trên `takes.ID`, $h_i=4$): $c_s=5(t_S+t_T)$; $100+5\,000\cdot5=25\,100$ lần truy cập, $102{,}91$ s; nút trong ở bộ đệm (Nhận xét 12.20 [B12 mới]): $10\,100$ lần, $41{,}41$ s; so với theo khối $4{,}81$ s ($M=3$); có lợi khi quan hệ ngoài sau phép chọn chỉ còn vài bản ghi [tính lại ✓] | Ví dụ | 9 (8) | — | DSC tr. 708; Ví dụ 12.15 [B12 mới] |
| 5.2 | Ý tưởng: sắp cả hai quan hệ theo $A$ (Mục 2), các bản ghi cùng giá trị nằm liền nhau, một lượt song song như TRỘN (Thuật toán 12.32 [B12 mới]) | văn xuôi | 9 (5) | — | DSC §15.5.4 tr. 708 |
| 5.2 | Thuật toán 13.27 (Kết nối trộn): KẾT-NỐI-TRỘN gọi LẤY-NHÓM, BỎ-QUA-NHỎ-HƠN, GHÉP-NHÓM | Thuật toán | 9 (6) | — | DSC Hình 15.7 tr. 709 |
| 5.2 | VD 13.13 (Kết nối trộn hai quan hệ của Hình 15.8): bảng vết con trỏ $p_r$, $p_s$, nhóm $G_s$; 5 bản ghi kết quả [tính lại ✓] | Ví dụ (chạy tay) | 9 (6) | — | DSC Hình 15.8 tr. 710 |
| 5.2 | Mệnh đề 13.28 (Tính đúng và chi phí): giả thiết mỗi nhóm $G_s$ vừa bộ nhớ; đầu ra đúng $r\bowtie s$; đã sắp: $b_r+b_s$ lần truyền, $\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil$ lần định vị; chưa sắp: cộng chi phí Định lý 13.10 và ghi bản đã sắp | Mệnh đề | 9 (8) | tính đúng: bất biến của hai con trỏ, đầy đủ; chi phí: đếm | DSC tr. 708–711 |
| 5.2 | VD 13.14 (Chi phí trên bảng sinh viên và bảng đăng ký học): đã sắp, $b_b=1$: $500$ lần truyền, $500$ lần định vị, $2\,050$ ms; chưa sắp, $M=3$: $9\,100$ lần truyền, $8\,436$ lần định vị, $34\,654$ ms; $M=25$: $2\,500$, $1\,540$, $6\,410$ ms [tính lại ✓; sách in 8 932 và 1 640, ghi `review-log.md`] | Ví dụ | 9 (8) | — | DSC tr. 710–711 (số tính lại) |
| 5.3 | Định nghĩa 13.29 (Phân hoạch băm; quan hệ dựng, quan hệ dò): $h$ vào $\{0,\ldots,n_h-1\}$, $s$ là quan hệ dựng, $r$ là quan hệ dò; ví dụ và phi ví dụ của K3 (mục 3.2) | Định nghĩa | 9 (5) | — | DSC §15.5.5 tr. 712–713 |
| 5.3 | Hệ quả 13.30 (Cặp khớp nằm trong cùng cặp phân hoạch): Mệnh đề 13.19 với $g=h$ | Hệ quả | 9 (4) | đầy đủ, hai dòng | DSC tr. 712–713 |
| 5.3 | Thuật toán 13.31 (Kết nối băm): KẾT-NỐI-BĂM gọi PHÂN-HOẠCH (hai lần), DỰNG, DÒ; hàm băm $h'$ của chỉ mục trong bộ nhớ khác $h$ | Thuật toán | 9 (6) | — | DSC Hình 15.10 tr. 714; tr. 713 |
| 5.3 | VD 13.15 (Kết nối băm hai quan hệ của Hình 15.8, $h(v)=$ thứ tự chữ cái của $v$ mod 3): $s_0=\{c\}$, $s_1=\{a,d,m\}$, $s_2=\{b\}$; $r_0=\{f\}$, $r_1=\{a,d,d,m\}$, $r_2=\{b,q\}$; 5 bản ghi kết quả [tính lại ✓] | Ví dụ (chạy tay) | 9 (6) | — | dữ liệu DSC Hình 15.8; hàm băm do học phần chọn |
| 5.3 | Mệnh đề 13.32 (Chi phí khi không cần phân hoạch đệ quy): $n_h\ge\lceil b_s/M\rceil$, $(n_h+1)b_b\le M$; $3(b_r+b_s)+4n_h$ lần truyền; $2(\lceil b_r/b_b\rceil+\lceil b_s/b_b\rceil)+2n_h$ lần định vị; điều kiện $M>\sqrt{b_s}$ (gần đúng) | Mệnh đề | 9 (8) | đầy đủ (đếm ba lần đọc hoặc ghi mỗi khối) | DSC tr. 714–716 |
| 5.3 | VD 13.16 (Chi phí trên bảng sinh viên và bảng đăng ký học, $M=20$): $n_h=5$, $b_b=3$; $1\,500$ lần truyền, $346$ lần định vị, $1\,534$ ms [tính lại ✓; sách in 336, bỏ $2n_h$]; $M=25$: $n_h=4$, $b_b=5$: $1\,500$, $208$, $982$ ms | Ví dụ | 9 (8) | — | DSC tr. 716–717 (số tính lại) |
| 5.3 | Nhận xét 13.33 (Phân hoạch đệ quy, tràn và khóa lệch): 12 MB bộ nhớ đủ cho quan hệ dựng 36 GB; hệ số dự phòng khoảng 20% như $d$ của Định nghĩa 12.23 [B12 mới]; giải quyết tràn, tránh tràn bằng lời; nhiều bản ghi cùng khóa thì dùng kết nối theo khối cho phân hoạch đó | Nhận xét | 9 (8) | — | DSC tr. 714–715 |
| 5.4 | Ý tưởng: khi $M$ lớn hơn nhiều $\sqrt{b_s b_b}$, giữ $s_0$ trong phần bộ nhớ dư $M-(n_h+1)b_b$ và dò $r_0$ ngay khi phân hoạch $r$ | văn xuôi | 9 (5) | — | DSC §15.5.5.5 tr. 717–718 |
| 5.4 | Thuật toán 13.34 (Kết nối băm lai): PHÂN-HOẠCH-LAI thay PHÂN-HOẠCH, các bước còn lại như 13.31 | Thuật toán (phụ) | 9 (6) | — | DSC tr. 717 |
| 5.4 | Mệnh đề 13.35 (Chi phí): $3(b_r+b_s)-2(b_{r_0}+b_{s_0})$ lần truyền (bỏ $4n_h$) | Mệnh đề | 9 (8) | đầy đủ ($r_0$, $s_0$ không ghi, không đọc lại) | công thức do học phần dẫn; khớp trang chiếu 41 của `db-book-7e/ch15.pptx` |
| 5.4 | VD 13.17 (Kết nối băm lai trên bảng sinh viên và bảng đăng ký học, $M=25$): 5 phân hoạch 20 khối, $s_0$ giữ trong bộ nhớ (20 khối + 1 vào + 4 ra); $3(80+320)+20+80=1\,300$ lần truyền thay cho $1\,500$, giảm 13,3% [tính lại ✓; DSC tr. 718 nói "gần 20%" cho một ví dụ khác, ghi `review-log.md`]; lần định vị: người soạn tính theo $b_b=1$ và ghi giả thiết | Ví dụ | 9 (6, 8) | — | trang chiếu 41 `ch15.pptx` (bộ trang chiếu chính thức của DSC) |
| 5.4 | Nhận xét 13.36 (Trong thực hành): PostgreSQL `nodeHashjoin.c` dựa trên kết nối băm lai, chia lô và gấp đôi số lô khi tràn; SQL Server chọn đầu vào nhỏ hơn làm quan hệ dựng, đổi vai khi ước lượng sai | Nhận xét (Trong thực hành) | 3 | — | bảng U6 |
| cuối mục | Bài tập 13.6 (PE 15.4, tr. 737; có lời giải, tr. 113; phần kết nối trộn lai để ở đọc thêm); Bài tập 13.7 (học phần dựng, BT-DSFA-1): kết nối băm lai trên bảng sinh viên và bảng đăng ký học với $M=45$, $b_b=1$, giữ $s_0$ 40 khối, 4 phân hoạch 15 khối ($40+1+4=45$); $3\cdot500-2(160+40)=1\,100$ lần truyền [tính lại ✓] | Bài tập | 10 | — | DSC tr. 737; công thức Mệnh đề 13.35 |

Câu hỏi tự kiểm tra Mục 5 (3 câu): bước "cặp khớp nằm cùng chỉ số" của Hệ quả 13.30 dùng giả thiết nào (GC27); vì sao chỉ phân hoạch của quan hệ dựng phải vừa bộ nhớ (DSC tr. 714); hai bản ghi cùng giá trị $h$ có chắc khớp không (DSC tr. 713). Kết mục: bốn cải tiến, mỗi cách đòi một điều kiện (chỉ mục, thứ tự, bộ nhớ $\sqrt{b_s}$).

### Mục 6. Chọn thuật toán kết nối theo kích thước, bộ nhớ và chỉ mục (mạch 6 "Tổng kết")

Đặt ở mạch 6, không ở cuối mạch 5 (R4): mạch 5 đã khít ngân sách, và việc chọn cần đủ năm thuật toán. Không khái niệm mới; chỉ so sánh trên số đã có.

| Khối theo thứ tự | Vai | Chứng minh | Nguồn |
|---|---|---|---|
| Bảng 1 (thời gian trên bảng sinh viên và bảng đăng ký học, ms): $M=3$: vòng lặp lồng $220\,410$; theo khối $4\,810$; dùng chỉ mục $102\,910$ ($41\,410$ khi nút trong ở bộ đệm); trộn chưa sắp $34\,654$; băm (phân hoạch đệ quy 6 lượt) $24\,650$. $M=20$: theo khối $298$; trộn $9\,730$; băm $1\,534$. $M=25$: theo khối $250$; trộn $6\,410$; băm $982$ [tính lại ✓] | bảng | — | công thức DSC, số do học phần tính |
| VD 13.18 (Hai quan hệ gấp 100 lần): $b_s=10\,000$, $b_r=40\,000$; $M=200$: theo khối $2\,050\,000$ lần truyền, $102$ lần định vị, $205{,}4$ s; băm $n_h=50$, $b_b=3$: $150\,000$, $33\,436$, $148{,}7$ s; $M=400$: theo khối $105{,}2$ s; băm $n_h=25$, $b_b=15$: $41{,}9$ s [tính lại ✓]. Dữ kiện do học phần dựng (R8) | Ví dụ | — | học phần |
| Bảng 2 `Thuật toán | Điều kiện kết nối | Đòi hỏi | Số lần truyền | Chọn khi` cho năm thuật toán | bảng | — | DSC tr. 705–718, 734–735 |
| Nhận xét 13.37 (Sắp xếp và băm đối ngẫu): mỗi thuật toán dựa trên sắp xếp có bản dựa trên băm: tạo đoạn ↔ phân hoạch, trộn ↔ ghép cặp phân hoạch | Nhận xét | — | DSC tr. 735 |
| Nhận xét 13.38 (Trong thực hành): chọn lúc chạy giữa kết nối dùng chỉ mục và kết nối băm sau khi biết số bản ghi của quan hệ ngoài (SQL Server Adaptive Join; DSC tr. 717) | Nhận xét (Trong thực hành) | — | bảng U7 |
| Bài tập 13.8 (PE 15.3, phần kết nối theo khối, kết nối trộn, kết nối băm; tr. 736; có lời giải chính thức nhưng thiếu số lần định vị và dùng $M-1$ cho theo khối; giữ $M$ dạng ký hiệu, BT-DSFA-6) | Bài tập | — | DSC tr. 736 |

Câu hỏi tự kiểm tra Mục 6 (2 câu): với $M=20$, vì sao theo khối nhanh hơn băm trên bảng sinh viên và bảng đăng ký học; quan hệ ngoài sau phép chọn còn 2 bản ghi thì chọn thuật toán nào.

### Đọc thêm (gập, GC-DSFA-15; quyết định của tác giả 2026-12-22)

Không gắn mục tiêu nào; mỗi đề mục một đoạn ≤ 150 từ, không khối đánh số mới ngoài một Nhận xét nếu cần:
- kết nối trộn lai (hybrid merge join): một quan hệ đã sắp, quan hệ kia có chỉ mục B+-Tree phụ; sắp theo địa chỉ bản ghi (DSC §15.5.4.3, tr. 712; Ex 15.19–15.20);
- điều kiện kết nối phức hợp: hội dùng một điều kiện con rồi lọc; tuyển lấy hợp (DSC §15.5.6, tr. 718);
- chi phí phân hoạch đệ quy: $\lceil\log_{\lfloor M/b_b\rfloor-1}(b_s/M)\rceil$ lượt (DSC tr. 716);
- bộ lọc bit trong kết nối băm: liên hệ bộ lọc Bloom của Bài 08 (CS764 tr. 51).

### Tình huống áp dụng và ứng dụng (GC-DSFA-12)

| Số | Tình huống | Giả thiết được kiểm hoặc bị vi phạm | Căn cứ |
|---|---|---|---|
| TH 13.1 | Truy vấn `ORDER BY` trên bảng đăng ký học trong PostgreSQL với `work_mem` nhỏ: `EXPLAIN ANALYZE` báo sắp trên đĩa; `work_mem` đóng vai $M$; tính số lượt theo Định lý 13.10 cho hai giá trị $M$ | giả thiết $b_b=1$, đọc và ghi cùng giá | tài liệu PostgreSQL §19.4.1, §14.1.2 (bảng U3); không nêu số đo |
| TH 13.2 | Kết nối bảng đăng ký học với bảng môn học theo `course_id` khi một môn có rất nhiều lượt đăng ký: một phân hoạch của quan hệ dựng vượt $M$ | **vi phạm** giả thiết phân hoạch đều của Mệnh đề 13.32 (GC-DSFA-12); cách xử lý: phân hoạch lại bằng hàm khác, hoặc kết nối theo khối cho phân hoạch đó | DSC tr. 715 |
| TH 13.3 | Truy vấn lấy các lượt đăng ký của sinh viên một khoa nhỏ: sau phép chọn quan hệ ngoài còn vài bản ghi, nên dùng chỉ mục thay cho băm | giả thiết "có chỉ mục trên $s.A$" | DSC tr. 708, 717 |

### Tóm tắt, tham khảo

Tóm tắt (GC-DSFA-14): danh sách gạch đầu dòng, mỗi dòng một kết quả kèm giả thiết; câu hỏi ôn cuối chương 3–4 câu. Tham khảo: DSC Ch. 15; CS764 Lecture 2; Knuth TAOCP 3 §5.4.1 (chỉ cho Nhận xét 13.16); tài liệu chính thức PostgreSQL, MySQL, SQL Server, SQLite, Spark (bảng mục 7); MMDS §2.3.7 kèm ghi công `http://www.mmds.org` nếu dùng.

## 7. Ứng dụng thực (bước 3; mỗi bài toán và mỗi thuật toán một bảng)

Nguồn trang web đã được tác tử phân tích nguồn đọc ngày 2026-12-22 (`scratchpad/lec13/phan-tich-nguon.md` mục 10, điều phối viên chấp nhận). "Cần kiểm" là nguồn chưa đối chiếu. Không số liệu hiệu năng. Trong ghi chú, các bảng này nằm ở đoạn ứng dụng của Mục 1 (U1, U2) và rải theo mục (U3–U7, mỗi mục tối đa một "Trong thực hành").

**U1. Bài toán 1: sắp xếp quan hệ lớn hơn bộ nhớ**

| Hệ thống / ứng dụng thật | Thuật toán | Vai trò trong hệ thống | Nguồn |
|---|---|---|---|
| Hệ CSDL quan hệ | sắp xếp ngoài | thực hiện `ORDER BY`; chuẩn bị đầu vào cho kết nối trộn | DSC §15.4, tr. 701 |
| PostgreSQL | sắp xếp ngoài | phép sắp cho `ORDER BY`, `DISTINCT`, kết nối trộn dùng tối đa `work_mem`, vượt thì ghi tệp tạm | `https://www.postgresql.org/docs/current/runtime-config-resource.html` §19.4.1 |
| Hệ CSDL quan hệ | sắp xếp, băm | loại bản ghi trùng và gom nhóm (`DISTINCT`, `GROUP BY`) bằng sắp xếp hoặc băm | DSC §15.6, tr. 719, 723 (quyết định của tác giả: chỉ nêu ở bảng ứng dụng) |
| Hệ CSDL quan hệ | sắp xếp ngoài | nạp hàng loạt B+-Tree: sắp các mục theo khóa rồi dựng cây từ dưới lên | DSC §14.4.4, tr. 653–654 (cần kiểm trang) |
| MapReduce | sắp xếp ngoài | khung xử lý sắp các cặp khóa–giá trị theo khóa trước bước Reduce | MMDS §2.2 (cần kiểm trang); `https://hadoop.apache.org/docs/current/hadoop-mapreduce-client/hadoop-mapreduce-client-core/MapReduceTutorial.html` (cần kiểm) |
| GNU coreutils `sort` | sắp xếp ngoài | sắp tệp văn bản lớn hơn bộ nhớ bằng tệp tạm | `https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html` (cần kiểm) |

**U2. Bài toán 2: kết nối hai quan hệ**

| Hệ thống / ứng dụng thật | Thuật toán | Vai trò trong hệ thống | Nguồn |
|---|---|---|---|
| Hệ CSDL quan hệ | cả nhóm | bộ thực thi chọn thuật toán kết nối cho từng phép kết nối theo chi phí ước lượng | DSC §15.1, tr. 690–691; §15.2, tr. 692 |
| PostgreSQL | vòng lặp lồng, trộn, băm | bộ lập kế hoạch có ba nút kết nối: Nested Loop, Merge Join, Hash Join | `https://www.postgresql.org/docs/current/planner-optimizer.html` §51.5.1 |
| MapReduce | kết nối băm phân tán | kết nối tự nhiên hai quan hệ theo khóa chung | MMDS §2.3.7, tr. 37, chú thích 5; Bài 02 |

**U3. Sắp xếp–trộn ngoài bộ nhớ**

| Hệ thống | Thuật toán | Vai trò | Nguồn |
|---|---|---|---|
| PostgreSQL `tuplesort.c` | sắp xếp–trộn ngoài bộ nhớ | tạo đoạn bằng sắp xếp nhanh khi vượt bộ nhớ; trộn $k$ đường cân bằng; heap giữ bản ghi đầu của mỗi đoạn | `https://doxygen.postgresql.org/tuplesort_8c_source.html` (mã nguồn chính thức) |
| PostgreSQL `EXPLAIN ANALYZE` | sắp xếp–trộn ngoài bộ nhớ | báo phép sắp chạy trong bộ nhớ hay trên đĩa | `https://www.postgresql.org/docs/current/using-explain.html` §14.1.2 |

**U4. Khối đệm cho mỗi đoạn và chọn thay thế**

| Hệ thống | Thuật toán | Vai trò | Nguồn |
|---|---|---|---|
| PostgreSQL `tuplesort.c` | đọc trước nhiều khối mỗi đoạn | đọc trước khoảng workMem/M cho mỗi đoạn khi trộn (vai $b_b$) | mã nguồn `tuplesort.c` như trên |
| PostgreSQL 9.6–10 | chọn thay thế | tham số `replacement_sort_tuples`: đoạn đầu tạo bằng chọn thay thế, có thể thành một đoạn dài không cần trộn | `https://www.postgresql.org/docs/9.6/runtime-config-resource.html` |
| PostgreSQL 11 | (bỏ chọn thay thế) | bỏ chọn thay thế, chỉ tạo đoạn bằng sắp xếp nhanh | `https://www.postgresql.org/docs/release/11.0/` |

**U5. Kết nối vòng lặp lồng theo khối**

| Hệ thống | Thuật toán | Vai trò | Nguồn |
|---|---|---|---|
| MySQL 5.7 | vòng lặp lồng theo khối | gom bản ghi của toán hạng đầu vào bộ đệm kết nối (join buffer) để giảm số lần đọc bảng trong | `https://dev.mysql.com/doc/refman/5.7/en/bnl-bka-optimization.html` |
| MySQL 8.0.20 | (thay bằng kết nối băm) | bỏ vòng lặp lồng theo khối, dùng kết nối băm ở mọi chỗ trước đây dùng nó | `https://dev.mysql.com/doc/refman/8.0/en/hash-joins.html` |
| Hệ CSDL quan hệ | vòng lặp lồng, theo khối | thuật toán dùng được cho mọi điều kiện kết nối | DSC tr. 718 |

**U6. Kết nối dùng chỉ mục, kết nối trộn, kết nối băm, kết nối băm lai**

| Hệ thống | Thuật toán | Vai trò | Nguồn |
|---|---|---|---|
| PostgreSQL | dùng chỉ mục | nút Nested Loop quét chỉ mục ở phía trong theo giá trị của bản ghi ngoài | planner-optimizer §51.5.1 |
| SQL Server | dùng chỉ mục | index nested loops; chỉ mục tạm dựng trong kế hoạch | `https://learn.microsoft.com/en-us/sql/relational-databases/performance/joins` |
| SQLite | vòng lặp lồng, dùng chỉ mục | mọi kết nối là vòng lặp lồng; tự tạo chỉ mục tạm (automatic index) cho phía trong | `https://www.sqlite.org/optoverview.html` §7, §14.1 |
| PostgreSQL, SQL Server | kết nối trộn | đầu vào sắp bằng bước sắp hoặc bằng chỉ mục | planner-optimizer §51.5.1; trang joins của SQL Server |
| Apache Spark SQL | kết nối trộn, kết nối băm phân tán | shuffle sort merge join; shuffle hash join chọn phía nhỏ làm phía dựng; broadcast hash join cho bảng nhỏ | `https://spark.apache.org/docs/latest/sql-ref-syntax-qry-select-hints.html`; `.../sql-performance-tuning.html` |
| MySQL 8.0.18 | kết nối băm | dùng cho kết nối bằng không có chỉ mục dùng được; vượt `join_buffer_size` thì dùng tệp trên đĩa | trang hash-joins MySQL 8.0 |
| PostgreSQL `nodeHashjoin.c` | kết nối băm lai, tràn | dựa trên kết nối băm lai; chia nhiều lô khi phía trong không vừa bộ nhớ; gấp đôi số lô khi một lô quá lớn | `https://doxygen.postgresql.org/nodeHashjoin_8c_source.html` |
| SQL Server | kết nối băm, phân hoạch đệ quy, băm lai | đầu vào nhỏ hơn làm phía dựng; in-memory, grace, recursive, hybrid hash join; đổi vai dựng và dò | trang joins của SQL Server |

**U7. Chọn thuật toán kết nối**

| Hệ thống | Thuật toán | Vai trò | Nguồn |
|---|---|---|---|
| SQL Server | dùng chỉ mục ↔ băm | Adaptive Join hoãn chọn tới khi đọc xong đầu vào thứ nhất | trang joins của SQL Server |
| Hệ CSDL quan hệ | dùng chỉ mục ↔ băm | chọn động lúc chạy sau khi biết số bản ghi của quan hệ ngoài | DSC tr. 717 |

## 8. Giả mã, hàm con, chạy tay và gói mã

### 8.1 Khối `algorithm` (GC-DSFA-9: giả mã tiếng Việt, các bước đánh số, "Đầu vào/Đầu ra/Giả thiết/Dừng/Trường hợp biên/Chi phí"; tên hàm con viết hoa có gạch nối như Bài 12; nhãn bước dùng chung giữa giả mã, bảng vết và chứng minh, GC29)

| Thuật toán | Hàm chính gọi hàm con | Dòng dự kiến | Chạy tay ngay sau | Nhãn bước chung |
|---|---|---|---|---|
| 13.4 vòng lặp lồng | VÒNG-LẶP-LỒNG | 4 | VD 13.4 (chỉ đếm chi phí) | — |
| 13.8 sắp xếp–trộn ngoài bộ nhớ | SẮP-XẾP-NGOÀI → TẠO-ĐOẠN; MỘT-LƯỢT-TRỘN → TRỘN-NHIỀU-ĐƯỜNG → VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO (Thuật toán 12.40 [B12 mới]) | 6 + 6 + 6 + 10 | VD 13.5 (Hình 15.4) | tạo đoạn; lượt trộn $j$; lấy bản ghi nhỏ nhất; nạp khối kế tiếp |
| 13.12 trộn theo lô | TRỘN-NHIỀU-ĐƯỜNG (bản sửa) → ĐỌC-LÔ | 4 (chỉ dòng đổi) | VD 13.7 (mức chi phí) | đọc lô |
| 13.14 chọn thay thế | CHỌN-THAY-THẾ → VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | 12 | VD 13.8 | xuất; nhận vào đoạn hiện tại; để dành; mở đoạn mới |
| 13.20 vòng lặp lồng theo khối | KẾT-NỐI-THEO-KHỐI → NẠP-NHÓM, GHÉP-KHỐI | 7 + 3 + 5 | VD 13.9 | nạp nhóm $j$; quét $s$; ghép khối |
| 13.25 dùng chỉ mục | KẾT-NỐI-DÙNG-CHỈ-MỤC → TÌM, TÌM-KHOẢNG (12.14, 12.15 [B12 mới]) | 6 | VD 13.11 | tra; ghép |
| 13.27 kết nối trộn | KẾT-NỐI-TRỘN → LẤY-NHÓM, BỎ-QUA-NHỎ-HƠN, GHÉP-NHÓM | 9 + 4 + 3 + 3 | VD 13.13 | lấy nhóm $G_s$; bỏ qua; ghép nhóm |
| 13.31 kết nối băm | KẾT-NỐI-BĂM → PHÂN-HOẠCH (hai lần), DỰNG, DÒ | 6 + 5 + 3 + 4 | VD 13.15 | phân hoạch; dựng; dò |
| 13.34 kết nối băm lai | PHÂN-HOẠCH-LAI | 7 (chỉ dòng đổi) | VD 13.17 (mức chi phí) | giữ $s_0$; dò $r_0$ |

Trên deck (NT-DSFA-14 bước 6): listing ≤ 8 dòng mỗi trang; listing dài tách theo hàm con; chạy tay hoạt hình bằng `fragment` ngay sau listing (cho phép bởi NT-DSFA-14, thay quy định cũ "No fragment" của `CLAUDE.md`).

### 8.2 Khối mã trong ghi chú (```` ```python fold ````; mỗi hàm 10–30 dòng; khoảng 230 dòng, tính riêng khỏi độ dài chữ)

`tao_doan`, `tron_nhieu_duong`, `mot_luot_tron`, `sap_xep_ngoai` (Mục 2); `chon_thay_the` (Mục 3); `ket_noi_theo_khoi` (Mục 4); `ket_noi_dung_chi_muc`, `ket_noi_tron`, `phan_hoach`, `ket_noi_bam` (Mục 5). Kết nối băm lai chỉ có giả mã.

### 8.3 Gói thực hành `materials/lec-13/code/` (đề xuất; quyết định gói mã còn mở ở `NGUYEN-TAC-HOC-PHAN.md` §7, R7)

| Tệp | Nội dung |
|---|---|
| `dem_khoi.py` | lớp `Dia` chép từ `materials/lec-12/code/dem_khoi.py` (bộ đếm lần truyền, lần định vị; $t_S=4$, $t_T=0{,}1$ ms) để gói tự chạy được |
| `sap_xep_ngoai.py` | sắp xếp–trộn ngoài bộ nhớ có tham số $b_b$; chọn thay thế |
| `ket_noi.py` | năm thuật toán kết nối và kết nối băm lai; chỉ mục trên $s$ là từ điển Python thay cho B+-Tree (ghi rõ trong chú thích) |
| `chi_phi.py` | công thức chi phí của Định lý 13.10, Mệnh đề 13.13, 13.22, 13.26, 13.28, 13.32, 13.35 |
| `check_practice.py` | kiểm lại mọi con số của ghi chú: 60/44 (Hình 15.4); $6\,800$/$6\,268$; bảng $b_b$; ba đoạn của VD 13.8; 5 bản ghi kết quả của Hình 15.8 cho mọi thuật toán; bảng Mục 6 |
| `practice-README.md` | cách chạy, như Bài 12 |

Phương án đề xuất cho câu hỏi §7: Python ≥ 3.10, chỉ thư viện chuẩn; chú thích và chuỗi in ra bằng tiếng Việt có dấu như gói Bài 12; tên biến theo ký hiệu ghi chú, không dấu (`b_r`, `b_b`, `n_h`); dấu chấm thập phân trong kết quả in (ngoại lệ VP-DSFA-4); kiểm bằng `python check_practice.py` với `assert`, không cần thư viện kiểm thử.

## 9. Ví dụ xuyên suốt và dữ liệu chạy tay

| Tên trong ghi chú (VP-DSFA-6) | Dữ kiện | Dùng ở |
|---|---|---|
| bảng sinh viên, bảng đăng ký học | *student* $n=5\,000$, $f=50$, $b=100$; *takes* $n=10\,000$, $f=25$, $b=400$; thuộc tính `ID`; $t_S=4$ ms, $t_T=0{,}1$ ms (DSC tr. 692, 704) | VD 13.1, 13.2, 13.4, 13.6, 13.7, 13.10, 13.12, 13.14, 13.16, 13.17, Mục 6, TH 13.1–13.3 |
| mười hai bản ghi của Hình 15.4 | g24 a19 d31 c33 b14 e16 r16 d21 m3 p2 d7 a14, $f_r=1$, $M=3$ (DSC tr. 703) | VD 13.5, 13.8; phi ví dụ K1 |
| hai quan hệ của Hình 15.8 | $r$: (a,3), (b,1), (d,8), (d,13), (f,7), (m,5), (q,6); $s$: (a,A), (b,G), (c,L), (d,N), (m,B) (DSC tr. 710); kết quả 5 bản ghi | VD 13.9, 13.11, 13.13, 13.15; phi ví dụ K2, K3 |
| hai quan hệ gấp 100 lần | $b_s=10\,000$, $b_r=40\,000$ (học phần dựng, R8) | VD 13.18 |

Mọi số trong bảng mục 6 đã tính lại bằng `scratchpad/lec13/calc/check.py`, `check2.py`. Số sách sai (8 932, 1 640, 251, 336, "gần 20%") không chép vào ghi chú (R2).

## 10. Nhầm lẫn thường gặp có nguồn (GC11) — đặt cạnh khối liên quan, không thành mục riêng

1. Quan hệ nào đặt ngoài: vòng lặp lồng đặt quan hệ vừa bộ nhớ ở trong (DSC tr. 705); theo khối đặt quan hệ nhỏ hơn ở ngoài (tr. 706). Cùng lý do: giảm số lần quét quan hệ trong (Hệ quả 13.23).
2. Ít lần truyền hơn chưa chắc nhanh hơn: vòng lặp lồng đổi vai (tr. 705); dùng chỉ mục (tr. 708); $b_b$ (VD 13.7).
3. Chỉ phân hoạch của quan hệ dựng phải vừa bộ nhớ (tr. 714) (Mục 5.3).
4. Cùng giá trị băm chưa chắc cùng giá trị kết nối (tr. 713) (VD 13.15: $a$, $d$, $m$ cùng $s_1$).
5. Kết nối trộn đòi mỗi nhóm $G_s$ vừa bộ nhớ; kết nối trộn và kết nối băm chỉ dùng cho kết nối bằng (tr. 708, 712, 718).
6. Tăng $b_b$ giảm lần định vị nhưng giảm số đường, có thể thêm lượt (lời giải PE 15.9, sách lời giải tr. 115; VD 13.7).

## 11. Ngân sách độ dài (GC30, GC-DSFA-6, GC-DSFA-16; `wc -w`, phần chữ, không tính khối mã)

| Phần | Từ |
|---|---:|
| Đoạn dẫn, mục tiêu, tiên quyết, ký hiệu | 1 300 |
| Mục 1 | 1 800 |
| Mục 2 | 2 600 |
| Mục 3 | 1 900 |
| Mục 4 | 2 200 |
| Mục 5 (900 mỗi tiểu mục, 5.4 ít hơn) | 3 400 |
| Mục 6 | 900 |
| Đọc thêm | 600 |
| Tình huống | 500 |
| Tóm tắt, câu hỏi ôn, bài tập củng cố, tham khảo | 750 |
| **Tổng phần chữ** | **15 950** |
| Khối mã (tính riêng) | khoảng 230 dòng, khoảng 1 100 từ |

Mục tiêu 12 000–16 000; trần 20 000. Khi vượt 16 000, cắt trước ở Mục 6 (bảng 1 thay đoạn văn) và đọc thêm.

## 12. Hình SVG (NT29: mỗi mạch nội dung có hình; bộ sinh hình ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-13/`)

| Mã | Hình | Mục, mạch | Nguồn |
|---|---|---|---|
| H1 | cấu trúc chương: hai bài toán, mỗi bài "thuật toán chính → cải tiến", mũi tên "kết nối trộn dùng sắp xếp ngoài" | Mục 1, mạch 1 | học phần |
| H2 | bộ nhớ $M$ khối khi trộn: $K$ khối vào, 1 khối ra; khi dùng $b_b$ | Mục 2–3 | DSC tr. 702; CS764 tr. 22–23 |
| H3 | sắp mười hai bản ghi: 4 đoạn, lượt 1, lượt 2 (vẽ lại Hình 15.4, tô đoạn đang trộn; deck hiện dần) | Mục 2, mạch 2 | DSC Hình 15.4 |
| H4 | biểu đồ thời gian theo $b_b$ (bảng $b_b$ của VD 13.7) | Mục 3, mạch 3 | số học phần tính |
| H5 | chọn thay thế: heap, đoạn hiện tại, bản ghi để dành; hình "xe ủi tuyết" cho độ dài $2M$ | Mục 3, mạch 3 | CS764 tr. 16–21; Knuth §5.4.1 (chỉ ý tưởng) |
| H6 | lưới nhóm khối ngoài × khối trong: mỗi ô một cặp khối được ghép (VD 13.9) | Mục 4, mạch 4 | học phần |
| H7 | kết nối trộn: hai con trỏ trên Hình 15.8, nhóm $G_s$ | Mục 5.2, mạch 5 | DSC Hình 15.8 |
| H8 | phân hoạch băm: $r_i$, $s_i$; quan hệ dựng, quan hệ dò (vẽ lại Hình 15.9) | Mục 5.3, mạch 5 | DSC Hình 15.9 |
| H9 | bộ nhớ của kết nối băm lai, $M=25$: $s_0$ 20 khối, 1 vào, 4 ra | Mục 5.4, mạch 5 | trang chiếu 41 `ch15.pptx` |
| H10 | biểu đồ so sánh thời gian năm thuật toán theo $M$ (bảng 1 Mục 6) | Mục 6, mạch 6 | số học phần tính |

Tài sản cũ `img/lec-15/*.svg` chỉ tham khảo bố cục; ký hiệu cũ ($p_h$, $\alpha$) không dùng.

## 13. Bài tập (BT-DSFA-1–11; nguồn: DSC Chương 15, Practice Exercises tr. 736–739 có lời giải chính thức ở `ch15-practice-solutions.pdf` tr. 111–120; Exercises tr. 739–740 không có lời giải)

### 13.1 Bài tập cuối mục trong ghi chú

| Số | Bài | Mục | Trang | Lời giải chính thức | Mục tiêu |
|---|---|---|---|---|---|
| 13.1 | PE 15.3, phần vòng lặp lồng | 1 | 736 | có, thiếu số lần định vị (20 800; 46 500) | 3 |
| 13.2 | PE 15.1 | 2 | 736 | có, tr. 111; trộn 3 đường, lệch §15.4.1; học phần giải với 2 đường, cùng 2 lượt | 1 |
| 13.3 | PE 15.9 | 3 | 738 | có, tr. 115 (định tính) | 2 |
| 13.4 | học phần dựng: chọn thay thế trên dữ liệu PE 15.1 (đoạn dài 7, 3, 2) | 3 | — | học phần viết | 2 |
| 13.5 | PE 15.5 | 4 | 737 | có, tr. 114 ($b_r+b_s$; $\min(b_r,b_s)+2$ khối) | 3 |
| 13.6 | PE 15.4 | 5 | 737 | có, tr. 113 | 4, 5 |
| 13.7 | học phần dựng: kết nối băm lai, $M=45$ ($1\,100$ lần truyền) | 5 | — | học phần viết | 4 |
| 13.8 | PE 15.3, phần theo khối, trộn, băm | 6 | 736 | có, tr. 112–113; dùng $M-1$ cho theo khối, thiếu số lần định vị, công thức đệ quy của băm lệch tr. 716 khi $M=10$ | 4, 5 |

### 13.2 `exercises.md` (chỉ bài giáo trình; BT-DSFA-1, BT-DSFA-4)

| Bài | Mục DSC | Trang | Lời giải chính thức | Mục tiêu | Ghi chú |
|---|---|---|---|---|---|
| PE 15.1 | §15.4.1 | 736 | có | 1 | |
| PE 15.3 (a)–(d) | §15.5 | 736 | có, thiếu | 4, 5 | **(trên lớp)**; giữ $M$ dạng ký hiệu; câu số lần định vị có trong đề |
| PE 15.4 | §15.5.3 | 737 | có | 4, 5 | |
| PE 15.5 | §15.5.1–15.5.2 | 737 | có | 3 | |
| PE 15.9 | §15.4.2 | 738 | có | 2 | |
| Ex 15.17 (a)–(c) | §15.4 | 739 | không | 1, 2 | **(trên lớp)**; quy ước đơn vị thập phân (R14): $b_r=10^7$, $M=10^4$, 1 000 đoạn; $b_b=1$: 1 lượt, $3\cdot10^7$ lần truyền, $10\,002\,000$ lần định vị, đĩa $53\,010$ s; $b_b=100$: 2 lượt, $5\cdot10^7$, $302\,000$, $6\,510$ s; bộ nhớ flash: $500{,}04$ s và $506{,}04$ s (số của phân tích nguồn mục 7; người soạn tính lại với $t_S=5$ ms của đề) |
| Ex 15.21 | §15.5.5 | 739 | không | 4 | vận dụng: kết nối băm cho kết nối ngoài |
| PE 15.10 | §15.6 | 738 | có, chưa hoàn chỉnh ("FILL IN") | 4 | bài trộn (sắp xếp, băm cho phép nửa kết nối); học phần viết lời giải |

Không dùng: 15.2, 15.7, 15.8, 15.11, 15.12, 15.14–15.16 (ngoài phạm vi); 15.6, 15.13 (Bài 12 đã dùng); 15.19–15.20, 15.22–15.25 (đọc thêm hoặc ngoài phạm vi theo quyết định của tác giả).

Độ phủ (BT-DSFA-7): mục tiêu 1: 15.1, 15.17; mục tiêu 2: 15.9, 15.17(a), Bài tập 13.4; mục tiêu 3: 15.5, 13.1 (phần chứng minh tính đúng chỉ có câu hỏi tự kiểm tra Mục 4, R15); mục tiêu 4: 15.3, 15.4, 15.21, Bài tập 13.7; mục tiêu 5: 15.3, 15.4. Mỗi mục nội dung có ít nhất một bài tính toán.

### 13.3 Recitation (60 phút, 14 trang)

Ex 15.17 (sắp xếp ngoài, $b_b$, đĩa từ và flash; 6 trang) và PE 15.3 (bốn thuật toán trên cùng dữ kiện, lời giải dạng hàm của $M$; 6 trang); trang tiêu đề và trang "Bài tập về nhà". PE 15.1 làm thêm nếu còn giờ (lời giải trong ghi chú diễn giả).

## 14. Mạch trang chiếu (khung; 72 trang giảng + 14 recitation, quyết định của tác giả 2026-12-22; thời gian chỉ ghi ở đây)

| Mạch | Tiêu đề mạch (VP-DSFA-10) | Mục ghi chú | Nội dung theo NT-DSFA-14 | Câu hỏi của mạch (NT33) | Hình | Trang | Phút |
|---|---|---|---|---|---|---:|---:|
| 1 | Sắp xếp và kết nối quan hệ lớn hơn bộ nhớ | 1 | khung NT11 (bìa, tiên quyết và quy ước, mục tiêu, nội dung, vấn đề trung tâm); bước 1–3 của hai bài toán; vòng lặp lồng là cách làm thô | Sắp bảng đăng ký học qua chỉ mục không phân cụm tốn bao nhiêu lần định vị? ($10\,000$) | H1 | 12 | 15 |
| 2 | Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ | 2 | tính chất và chứng minh; ý tưởng; listing tách hàm con; chạy tay Hình 15.4 hiện dần; điểm cài đặt; bất biến, chi phí; bài tập | Với $M=3$, sắp 400 khối cần bao nhiêu lượt trộn? (8) | H2, H3 | 13 | 25 |
| 3 | Khối đệm cho mỗi đoạn và chọn thay thế | 3 | hai vòng ngắn; tính chất chọn thay thế; độ dài $2M$ phát biểu có dẫn nguồn | Khi $M=25$, $b_b=2$ nhanh hơn hay chậm hơn $b_b=1$? (chậm hơn: $2\,728$ so với $1\,848$ ms) | H4, H5 | 9 | 15 |
| 4 | Kết nối hai quan hệ: kết nối vòng lặp lồng theo khối | 4 | tính chất (Mệnh đề 13.18, 13.19); listing; chạy tay Hình 15.8 hiện dần; bất biến, chi phí, chọn quan hệ ngoài | Không quan hệ nào vừa bộ nhớ: quan hệ nào nên làm quan hệ ngoài? (trắc nghiệm, nhầm lẫn 1) | H6 | 12 | 20 |
| 5 | Kết nối dùng chỉ mục, kết nối trộn, kết nối băm và kết nối băm lai | 5 | bốn vòng ngắn, mỗi vòng mở bằng giới hạn có số | Phân hoạch của quan hệ nào phải vừa bộ nhớ? (trắc nghiệm, nhầm lẫn 3) | H7, H8, H9 | 19 | 35 |
| 6 | Tổng kết | 6, Tóm tắt | chọn thuật toán (bảng 1, H10); bảng `Kết quả \| Giả thiết không được bỏ \| Công thức hoặc thuật toán`; bảng `Thuật toán \| Đầu vào \| Bảo đảm \| Chi phí`; vấn đề trung tâm; câu hỏi tự kiểm tra; tài liệu tham khảo | Với $M=20$, thuật toán nào nhanh nhất trên bảng sinh viên và bảng đăng ký học? (theo khối, $298$ ms) | H10 | 7 | 10 |
| R | Bài tập trên lớp | `exercises.md` | mục 13.3 | — | — | 14 | 60 |

Tổng: $12+13+9+12+19+7=72$ trang giảng, 120 phút. Luận đề bìa đề xuất (NT11, 17 âm tiết, storyboard chốt): "Sắp xếp và ghép hai bảng lớn hơn bộ nhớ chỉ cần đọc mỗi khối vài lần." Điều kiện ($M\ge\sqrt{b_s}$, vài lượt) đi vào ghi chú diễn giả.

## 15. Rủi ro và điểm quyết định

| Mã | Vấn đề | Đề xuất |
|---|---|---|
| R1 | Thuật ngữ. (a) run: "đoạn đã sắp" (điều phối viên), "dãy đã sắp" (Bài 01, một lần; phân tích nguồn), "đường chạy" (tên trong sách CTDL tiếng Việt cho sắp xếp trộn tự nhiên). (b) Bài 12 viết "danh sách đã xếp"; các ghi chú khác "đã sắp". (c) Bài 01, 02 viết "nối", "phép nối"; Bài 13 viết "kết nối" theo tên bài | (a) chọn **"đoạn đã sắp"**, gọi tắt "đoạn": gắn với vùng liên tục trên đĩa, không trùng "dãy" dùng chung; tác giả xác nhận. (b) dùng "đã sắp"; báo tác tử Bài 12. (c) giữ "kết nối"; sửa Bài 01, 02 trong một đợt có nhật ký |
| R2 | Số sách sai: tr. 711 (8 932 → 8 436; 1 640 → 1 540), tr. 712 (251 không tái lập, ra 923), tr. 717 (336 thiếu $2n_h$ → 346), tr. 718 ("gần 20%" → 13,3% tổng lần truyền); lời giải chính thức 15.1 (3 đường), 15.3 ($M-1$, thiếu định vị, công thức đệ quy); lệch định nghĩa $n_h$ (tr. 712) | ghi chú dùng số tính lại, không nhắc sách sai (VP18); ghi đủ ở `review-log.md` |
| R3 | Nhận xét 13.16 dẫn Knuth TAOCP 3 §5.4.1, sách không có trong repo; liên kết OpenDSA của CS764 trả 404 | dẫn Knuth theo quyết định của tác giả, ghi số mục không ghi trang; hỏi tác giả có bản để kiểm, nếu không thì ghi thêm "theo CS764 tr. 21" |
| R4 | Chọn thuật toán kết nối đặt ở mạch 6 hay cuối mạch 5 | mạch 6 (Mục 6), như Mục 6 của Bài 12; mạch 5 đã 19 trang |
| R5 | Thứ tự mạch 3: $b_b$ trước, chọn thay thế sau | giữ: giới hạn của thuật toán chính là lần định vị ($b_b$ giải); giới hạn của $b_b$ là ít đường hơn, chọn thay thế bù bằng ít đoạn hơn |
| R6 | Mạch 5 có 4 thuật toán trong 19 trang | vòng ngắn: dùng chỉ mục 4 trang, trộn 5, băm 6, băm lai 3, cộng trang tiêu đề; nếu tràn, chuyển phân hoạch đệ quy và tràn sang ghi chú diễn giả và ghi chú |
| R7 | Gói mã: câu hỏi mở §7 (chú thích, tên biến, phiên bản Python, cách kiểm); chép `Dia` hay nhập từ lec-12 | chép `Dia` để gói tự chạy; phương án mục 8.3; tác giả quyết §7 |
| R8 | Với số của sách, theo khối thắng băm ở $M=20$ (298 so với 1 534 ms); ví dụ gấp 100 lần do học phần dựng | giữ số sách (đúng và có ích cho chọn thuật toán) và thêm VD 13.18 có ghi "dữ kiện do học phần đặt"; phương án khác: dùng dữ kiện PE 15.3, nhưng trùng bài tập |
| R9 | Ký hiệu đổi so với sách: $c\to c_s$ (Bài 12 có $c$), số đoạn $D$ (sách không đặt; Bài 12 có $N$), $K$ số đường (sách $N$), $n_h$ phân hoạch đánh số $0..n_h-1$ (sách tr. 712 cho $n_h+1$), $G_s$ (sách $S_s$, trùng $S$) | theo bảng mục 4; ghi lệch ở `review-log.md` |
| R10 | Tiêu đề Mục 5 dài khoảng 20 âm tiết | ghi chú giữ đủ; deck dùng "Kết nối dùng chỉ mục, trộn, băm và băm lai" nếu tràn dòng |
| R11 | Ví dụ băm $M=20$ của sách bỏ chỗ cho chỉ mục băm trong bộ nhớ; 5 phân hoạch đúng 20 khối | theo sách, một câu nêu giả thiết; hệ số dự phòng $d$ của Định nghĩa 12.23 cho 6 phân hoạch, nêu trong Nhận xét 13.33 |
| R12 | Định nghĩa 02.8 (hàm phân phối theo khóa) móc với phân hoạch băm | một câu ở Mục 5.3, không bắt buộc |
| R13 | Số hiệu Bài 12 theo §4.3 kế hoạch dựng lại, Bài 12 đang dựng song song | người soạn đối chiếu lại khi Bài 12 xong; tìm "[B12 mới]" trong tệp này |
| R14 | Ex 15.17: đơn vị thập phân hay nhị phân (40 GB, 4 KB) | thập phân (khớp 40 MB/s ↔ $t_T=0{,}1$ ms); cùng số lượt với nhị phân; ghi quy ước trong lời giải |
| R15 | Không có bài giáo trình cho chọn thay thế, kết nối băm lai và chứng minh tính đúng của kết nối theo khối | Bài tập 13.4, 13.7 do học phần dựng ở cuối mục (BT-DSFA-1), câu hỏi tự kiểm tra Mục 4; ghi lý do ở `review-log.md` |
| R16 | Tham chiếu chéo cũ: Bài 01 (bảng 15 bài, "Bài 15 nối hai bảng", "băm tĩnh ở Bài 13"), Bài 02 ("sắp xếp ngoài là nội dung Bài 12", "Bài 15 phân tích"), Bài 07 ("Bài 14 dùng danh sách đảo") | chỉ báo; sửa trong một đợt có nhật ký |
| R17 | Deck dùng `fragment` cho chạy tay (NT-DSFA-14), `CLAUDE.md` còn ghi "No fragment" | NT-DSFA-14 mới hơn và thuộc `NGUYEN-TAC-HOC-PHAN.md`, nên thắng; đề nghị sửa `CLAUDE.md` khi tác giả cho phép |
