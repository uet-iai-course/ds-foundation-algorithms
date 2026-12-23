# Bài 01: Bài toán dữ liệu lớn và mô hình thuật toán — dàn ý dựng lại (2026-12-24)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 01 (các mục ER-001 … "Sửa deck theo bảng phát hiện 2026-11-13"; bản cũ còn trong git). Ghi chú cũ (`materials/lec-01/lecture-note.md`, 20 050 từ, trình tự cũ) là nguồn nội dung đã rà 2026-11; deck cũ không dùng làm khung.
>
> Căn cứ: **NT-DSFA-18** (người dùng 2026-12-24, "Duyệt, cho dựng lại bài 1"; nhật ký yêu cầu hàng 76: thứ tự mở đầu → bài toán dữ liệu → đo chi phí → cặp gần trùng đủ mười bước → giới hạn khác và bản đồ 13 bài → đọc thêm chỉ trong ghi chú → tổng kết, bài tập trên lớp); NT-DSFA-14 (trình tự, "Bố cục mạch", "Mật độ trang listing"), NT-DSFA-16 (a)–(g), NT-DSFA-17; GC-DSFA-1–16; BT-DSFA-10 (Bài 01 không thêm bài tập); VP-DSFA-1–10; `NGUYEN-TAC-GHI-CHU.md` GC1–GC30, `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25, `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; mẫu cấu trúc `planning/lec-13/outline.md`; quyết định cũ của tác giả trong `planning/lec-01/review-log.md` (2026-11-11: không thêm bài tập, đọc thêm thu gọn; 2026-11-13: trang "Nhắc lại:" mở phần bài tập trên lớp) còn hiệu lực khi không trái NT-DSFA-18.
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2 gộp). Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), trang in (tệp chương 3: trang in = trang tệp + 71; chương 1: trang in = trang tệp); **DSC** = Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019), trang in (tệp chương 15: trang in = trang tệp + 688); **BHK** = Blum, Hopcroft, Kannan, *Foundations of Data Science*; **CS246** = Stanford CS246 bài 01-intro; **BIODS 271** = Stanford BIODS 271 L12; **CLRS** = Cormen và cộng sự, ấn bản 4. Mọi số trong tệp đã tính lại bằng `scratchpad/lec01/calc/check01.py` và `fold_draft.py` (đánh dấu [tính lại ✓]); người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16). Các chứng minh cũ dùng nhãn "**Bước 1**, **Bước 2** …" (Mệnh đề 01.5, Mệnh đề 01.20 cũ, Bổ đề 01.21 cũ) phải đổi sang nhãn mô tả, như "**Lượt đọc tốn $F$.**".

## 0. Tóm tắt quyết định

- **Một bài toán trung tâm** (NT-DSFA-18): tìm mọi cặp tài liệu gần trùng theo độ tương đồng Jaccard. Hai mục khung đứng trước nó (bài toán dữ liệu; đo chi phí) và một mục bản đồ đứng sau (các giới hạn khác và chương trình 13 bài) là phần giới thiệu học phần, không đi trọn mười bước.
- **Thuật toán chính: xét mọi cặp** (Thuật toán 01.11, vòng đủ bước 5–8). Lý do: là cách làm trực tiếp mà MMDS (tr. 73) gọi là "naive approach", có bất biến vòng lặp rõ (mọi bài sau dẫn chứng minh này làm mẫu bất biến: Bài 02, 03, 04, 05, 08, 10 dẫn Mệnh đề 01.12), có chi phí đếm chính xác bằng thủ tục trộn, và có giới hạn bằng số mở cải tiến.
- **Hàm con** (GC29, NT-DSFA-14 bước 6): XÉT-MỌI-CẶP gọi TRỘN-ĐẾM-GIAO (thủ tục trộn hai danh sách đã sắp, trả $\gamma=\lvert C\cap C'\rvert$) và ĐẠT-NGƯỠNG (phép so số nguyên $\gamma c\ge a(\lvert C\rvert+\lvert C'\rvert-\gamma)$ khi $\tau=a/c$). Cải tiến XÁC-MINH gọi lại hai hàm con đó.
- **Chuỗi cải tiến** (một bước, vòng rút gọn ý tưởng, mã giả, chạy tay, độ phức tạp; NT-DSFA-14 bước 9): xét mọi cặp với $N=10^6$ tốn $499\,999\,500\,000$ vòng, khoảng $5{,}79$ ngày khi so một cặp chữ ký mất 1 micro giây (MMDS Ví dụ 3.10, tr. 92) [tính lại ✓] → **ứng viên và xác minh**: chỉ xác minh tập $A$; $\widehat R=A\cap R$, đủ $R$ khi và chỉ khi $R\subseteq A$; chi phí $\le2L\lvert A\rvert$ phép so; giới hạn còn lại: cặp của $R\setminus A$ mất hẳn, đo bằng độ thu hồi. Cách tạo $A$ (MinHash, LSH) không trình bày (Bài 05–06), chỉ một câu "chọn ứng viên bằng băm" theo MMDS tr. 73.
- **Thuật toán phụ:** không có. Thủ tục trộn là hàm con của thuật toán chính, đánh giá bằng Bổ đề 01.13.
- **Ví dụ xuyên suốt** (VP-DSFA-6; giữ ví dụ cũ, chỉ cụ thể hóa phần tử):
  - "bốn bản ghi của tệp siêu dữ liệu" (a.vn 40, b.vn 25, a.vn 15, c.vn 0; CS246 trang chiếu 62) cho Mục 1;
  - "tệp 1 TB" ($F=15\,258\,790$ khối) cho Mục 2;
  - "hai tập có ba phần tử chung" (MMDS Ví dụ 3.1, tr. 74: $3/8$), nay có phần tử cụ thể để chạy tay thủ tục trộn: $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$, $C_3=C_1$; Mục 4 thêm $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$ (gọi chung "bốn tập đặc trưng"; dữ kiện do học phần đặt, MMDS chỉ cho số phần tử; ghi `review-log.md`);
  - "kho một triệu tài liệu" (MMDS tr. 73, Ví dụ 3.10, tr. 92);
  - "bảng sinh viên và bảng đăng ký học" (DSC §15.5, tr. 704; cùng tên với Bài 12–13) cho Mục 5 và Tình huống 01.2.
- **Bố cục:** năm mục nội dung `##` ứng với năm mạch nội dung của deck (mạch 2–6), cộng mạch mở đầu và mạch "Tổng kết": **bảy mạch giảng** và phần bài tập trên lớp (Q1 ở mục 12). Bài toán trung tâm chia hai mạch theo "Bố cục mạch" của NT-DSFA-14: mạch 4 "tên bài toán + thuật toán chính", mạch 5 "tên cải tiến".
- **Độ dài** (GC-DSFA-6, NT-DSFA-16 b): phần chữ dự kiến **15 550 từ** `wc -w` (ghi chú cũ 20 050; cắt khoảng 4 500 từ, chủ yếu ở Mục 5 mới); khối mã khoảng 75 dòng, khoảng 330 từ, tính riêng (mục 7.2, 10).
- **Trang chiếu:** **70 trang giảng** (trần 72) + **9 trang bài tập trên lớp** (trần 14) (mục 4.3).
- **Số hiệu:** giữ số cũ tối đa (01.1–01.6, Thuật toán 01.11, Mệnh đề 01.12 giữ nguyên số); đổi số làm 67 dòng ở Bài 02–13 phải sửa sau (mục 7.3).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

### 1.1 Tên bài (VP-DSFA-10)

`# Bài 01 — Bài toán dữ liệu lớn và mô hình thuật toán` — giữ tên trong `sources/source.md` (bảng "Thứ tự đề xuất", hàng 1) và tên tệp deck; toàn tiếng Việt, không tên riêng. Tên trên `index.html` không đổi (NT-DSFA-16 g).

### 1.2 Câu hỏi trung tâm (một câu, một ý, chỉ từ sinh viên đã có; VP25; `no-ai-slop` Edit khi đưa vào ghi chú)

> Tìm đúng mọi cặp tài liệu gần giống nhau trong một kho một triệu tài liệu tốn bao nhiêu phép so sánh?

"Gần trùng", "Jaccard", "lượt quét" là thuật ngữ mới của bài nên không vào câu hỏi. Số $499\,999\,500\,000$ đi vào đoạn mở Mục 3 và trang "Vấn đề trung tâm", không vào câu hỏi.

Luận điểm bìa deck (NT11, `THESIS22`, 13 âm tiết, storyboard chốt): "Đặc tả bài toán và đếm chi phí trước khi chọn thuật toán."

### 1.3 Đối tượng của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu)

- bài toán dữ liệu: đầu vào, đầu ra và ngân sách tài nguyên;
- khối, lượt quét và mô hình chi phí, để đếm tài nguyên khi dữ liệu nằm trên đĩa;
- độ tương đồng Jaccard và thuật toán xét mọi cặp, kèm chứng minh tính đúng và phép đếm chi phí;
- ứng viên và xác minh: khi nào xét ít cặp hơn mà vẫn trả đủ kết quả;
- các giới hạn khác (dòng dữ liệu, nén, dữ liệu trên đĩa) và nhóm bài của học phần xử lý từng giới hạn.

Phần đọc thêm (mẫu trùng ngẫu nhiên) không vào danh sách; đoạn dẫn có một câu riêng về nó như ghi chú cũ (dòng 3).

## 2. Các bài toán: đầu vào, đầu ra, giới hạn, ví dụ, ứng dụng, tính chất

### 2.1 Khung: bài toán dữ liệu (Mục 1; không đi mười bước)

- **Định nghĩa 01.1 (Bài toán dữ liệu)** giữ nguyên: miền đầu vào $\mathcal I$ (thể hiện), quan hệ đầu vào–đầu ra $\mathrm{Out}(I)$, ngân sách tài nguyên. Hai thành phần đầu theo CLRS §1.1, thành phần thứ ba là phần dữ liệu lớn thêm vào. Ba phản ví dụ (bỏ từng thành phần) giữ dạng danh sách ngắn (GC9).
- **Ví dụ 01.1 (Bốn bản ghi của tệp siêu dữ liệu)** giữ: đầu ra $\{(\text{a.vn},55),(\text{b.vn},25),(\text{c.vn},0)\}$; kiểm $55+25+0=80=40+25+15+0$ [tính lại ✓]. Đặt trước định nghĩa (vấn đề → ví dụ → định nghĩa, GC18).
- **Ứng dụng** (bước 3 cho bài toán dữ liệu; bảng trong ghi chú rút còn 6 hàng, bỏ cột "Bài" vì bản đồ ở Mục 5 mang thông tin đó; bỏ đoạn giải thích hàng 2–5 cũ, khoảng 230 từ):

| Hệ thống thật | Bài toán dữ liệu | Vai trò; trở ngại của cách trực tiếp | Nguồn |
|---|---|---|---|
| kho thu thập web | tổng kích thước theo máy chủ | thống kê kho; tệp lớn hơn bộ nhớ, bảng tổng phải vừa bộ nhớ | CS246 01-intro, trang chiếu 62 |
| kho tài liệu chia trên nhiều máy | đếm từ | chỉ mục, thống kê; gom cả kho về một máy tốn đường truyền | MMDS §2.2, Ví dụ 2.1, tr. 25 [kiểm ✓]; CS246 trang chiếu 32–33 |
| máy tìm kiếm | điểm quan trọng của trang (PageRank) | xếp hạng kết quả; mỗi vòng đọc mọi liên kết | MMDS §5.1, tr. 175–177 [kiểm ✓] |
| máy tìm kiếm | xếp hạng theo chủ đề, hạn chế liên kết rác | cá nhân hóa, chống thao túng; không lưu được một véc-tơ điểm cho mỗi người dùng | MMDS §5.3.1, tr. 195–196; Hình 5.16, tr. 200 |
| máy tìm kiếm, trang tổng hợp tin | cặp tài liệu gần trùng | tránh hiện hai trang gần giống nhau trong trang kết quả đầu; $499\,999\,500\,000$ cặp khi $N=10^6$ | MMDS tr. 73, §3.1.2 tr. 75–76 |
| kho truy hồi ngữ nghĩa | $k$ hàng xóm gần nhất | tìm đoạn tài liệu gần câu hỏi; quét hết kho cho mỗi truy vấn | BIODS 271 L12, tr. 16–17 |

- **Định nghĩa 01.2 ($k$ hàng xóm gần nhất chính xác)** giữ (Bài 07 dẫn 8 lần), cùng **Ví dụ 01.2 (Quy mô của một kho véc-tơ)**: $10^{10}\cdot3072\cdot4=1{,}2288\times10^{14}$ byte $=122{,}88$ TB [tính lại ✓]; ví dụ phá hòa ($n=3$, $k=1$) giữ một câu.
- **Nhận xét 01.3 (Trong thực hành: nhiều máy và máy hỏng)** giữ (Bài 02 dẫn 5 lần), rút còn hai câu; khối "Trong thực hành" duy nhất của Mục 1 (GC-DSFA-13).

### 2.2 Khung: đo chi phí (Mục 2; không đi mười bước)

- Đoạn mở (GC-DSFA-3): tệp siêu dữ liệu 1 TB, bộ nhớ 1 GB; ba số liệu đĩa của MMDS §1.3.4, tr. 13 (khối $2^{16}=65\,536$ byte; khoảng 10 ms một lần truy cập và đọc khối; $\le10^8$ byte/giây).
- **Định nghĩa 01.4 (Khối, lần truyền khối và lượt quét)** giữ; $F=\lceil\beta/65\,536\rceil$.
- **Ví dụ 01.3 (Tệp 1 TB)** giữ: $F=15\,258\,790$ ($10^{12}/65\,536=15\,258\,789{,}0625$); đọc tuần tự $10^4$ s $\approx2{,}78$ giờ; đọc từng khối $152\,587{,}9$ s $\approx1{,}77$ ngày [tính lại ✓].
- **Mệnh đề 01.5 (Chi phí của lượt quét)**: $F$, $2F$, $2mF$; giữ chứng minh, đổi nhãn "Bước 1/2/3" thành "Lượt đọc tốn $F$.", "Đọc và ghi tốn $2F$.", "$m$ lượt tốn $2mF$."; bỏ nhãn "Điều kiện áp dụng." (GC-DSFA-8), chuyển vào "Giả thiết."; "Phạm vi." viết dạng khẳng định hoặc bỏ. Ba phản ví dụ giả thiết giữ.
- **Nhận xét 01.6 (Trong thực hành: số khối và thời gian)** giữ ($t_T$, $t_S$ của DSC; Bài 12 dẫn). Nguồn đổi từ trang chiếu DSC sang sách: DSC §15.2, tr. 692–693 (khớp Bài 12–13).
- **Định nghĩa 01.7 (Mô hình chi phí)** = Định nghĩa 01.13 cũ chuyển lên (NT-DSFA-18). Đặt sau Mệnh đề 01.5 để đi từ cụ thể tới tổng quát và giữ số 01.4–01.6 (mục 7.3). Bảng chín đại lượng giữ; bốn gạch ví dụ cũ (bộ nhớ làm việc với phép kết nối; độ trễ; chi phí xây dựng; chi phí cập nhật) rút thành một cột "Ví dụ trong chương" của bảng, chỉ dẫn đối tượng đã có (Ví dụ 01.1–01.3) hoặc nêu bằng một cụm từ; bỏ ví dụ kết nối bảng ở đây vì nó thuộc Mục 5 (không dẫn tới chỗ đứng sau, GC3). Hai cặp dễ nhầm (bộ nhớ làm việc / dung lượng lưu trữ; độ trễ / thông lượng) giữ một câu.

### 2.3 Bài toán trung tâm: tìm mọi cặp tài liệu gần trùng (Mục 3–4; mười bước)

**Bước 1 — bài toán.**
- Đoạn mở Mục 3 (GC-DSFA-3): trang sao chép sang máy chủ khác chỉ đổi phần thông tin máy chủ (MMDS tr. 73); so từng ký tự chỉ nhận ra bản giống hệt (MMDS tr. 75); biểu diễn mỗi tài liệu bằng tập **đoạn ký tự** (shingle; Bài 05 giữ tiếng Anh "shingle", mục 5); giả sử các tập $C_i$ đã có. Số cặp $\binom{10^6}{2}=499\,999\,500\,000$ (MMDS tr. 73: "half a trillion pairs") [tính lại ✓].
- **Định nghĩa 01.8 (Độ tương đồng Jaccard)** = Định nghĩa 01.9 cũ.
- **Định nghĩa 01.9 (Bài toán tìm cặp gần trùng)** = Định nghĩa 01.10 cũ: đầu vào $N\ge0$, tập hữu hạn không rỗng $C_1,\ldots,C_N$, $\tau\in[0,1]$; đầu ra $R=\{(i,j):1\le i<j\le N,\ \mathrm{SIM}(C_i,C_j)\ge\tau\}$, mỗi cặp một lần; **giới hạn tài nguyên**: mọi tập nằm trong bộ nhớ, chi phí đếm bằng số phép so sánh phần tử (khối lượng tính toán của Định nghĩa 01.7). Bảng năm tầng (đặc tả, biểu diễn, thuật toán, cài đặt, kết quả thực nghiệm) giữ, rút còn một câu dẫn.

**Bước 2 — ví dụ.** **Ví dụ 01.4 (Hai tập có ba phần tử chung)** = Ví dụ 01.6 cũ, nay có phần tử: $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$; giao $\{\mathrm c,\mathrm d,\mathrm g\}$, $\lvert C_1\cup C_2\rvert=5+6-3=8$, $\mathrm{SIM}=3/8$ (cùng số với MMDS Ví dụ 3.1, Hình 3.1, tr. 74–75) [tính lại ✓]. Hình `danh-gia-jaccard-c.svg` vẽ lại với nhãn phần tử.

**Bước 3 — ứng dụng thực tế** (bảng U2; ghi chú: đoạn văn kèm bảng ba cột, trích dẫn theo GC25; deck: ghi chú diễn giả và trang "Tài liệu tham khảo"; không số liệu hiệu năng):

| Hệ thống / ứng dụng thật | Vai trò của bài toán và của thuật toán | Nguồn (đã kiểm 2026-12-24) |
|---|---|---|
| máy tìm kiếm (trang gương), trang tổng hợp tin (Google News) | tìm các trang gần trùng để chỉ hiện một bản trong trang kết quả đầu; tìm mọi phiên bản của một bài báo đăng lại | MMDS §3.1.2, tr. 75 ("Mirror Pages"), tr. 76 ("Articles from the Same Source") |
| phát hiện đạo văn | tìm văn bản chép một phần, đổi vài từ hoặc thứ tự câu | MMDS §3.1.2, tr. 75 ("Plagiarism") |
| gom cụm trang web của máy tìm kiếm AltaVista (30 triệu tài liệu, 1996) | độ giống nhau của hai tài liệu tính trên tập shingle; tác giả ghi so từng cặp cần cỡ $10^{15}$ phép so, "clearly infeasible", nên dùng cách khác | Broder, Glassman, Manasse, Zweig (1997), "Syntactic clustering of the Web", *Computer Networks* 29, tr. 1157–1166; bản WWW6 `https://archives.iw3c2.org/www6/proceedings/Technical/Paper205/Paper205.html` |
| làm sạch dữ liệu huấn luyện mô hình ngôn ngữ (C4) | tập 5-gram của mỗi tài liệu; cặp ứng viên được tính Jaccard thật và giữ khi trên 0,8 (đúng mẫu ứng viên rồi xác minh của Mục 4) | Lee và cộng sự (2022), "Deduplicating Training Data Makes Language Models Better", ACL 2022, §4.2 và Phụ lục A; `https://arxiv.org/abs/2107.06499` |
| Apache Spark MLlib, `approxSimilarityJoin` | trả các cặp hàng của hai tập dữ liệu có khoảng cách Jaccard $1-\mathrm{SIM}$ nhỏ hơn ngưỡng; thêm cột khoảng cách thật của mỗi cặp trả về | `https://spark.apache.org/docs/latest/ml-features.html#locality-sensitive-hashing` |

Hàng Spark và Lee dùng "nhỏ hơn"/"trên" (ngặt), còn Định nghĩa 01.9 dùng $\ge$: ghi chú viết đúng chiều so của nguồn. Spark viết theo khoảng cách $1-\mathrm{SIM}$; một câu đổi. Không nhắc MinHash, LSH quá một cụm danh từ (thuộc Bài 05–06). Câu "$\mathrm{SIM}\ge\tau$ chưa đủ căn cứ kết luận có hành vi sao chép" (quyết định tác giả 2026-11-11) đặt ở đây, sau hàng đạo văn, và giữ ở Nhận xét 01.26 của đọc thêm.

**Bước 4 — tính chất của bài toán** (dùng để chọn cách giải):
- **Mệnh đề 01.10 (Tính chất của độ tương đồng Jaccard và của tập kết quả)** (mới; gom các câu văn sau Định nghĩa 01.9, 01.10 cũ và phép so số nguyên của chứng minh 01.12 cũ). Giả thiết: $C,C'$ hữu hạn, $C\cup C'\ne\varnothing$; $N\ge0$. Kết luận: (a) $0\le\mathrm{SIM}\le1$; (b) $\mathrm{SIM}=1\iff C=C'$, $\mathrm{SIM}=0\iff C\cap C'=\varnothing$; (c) $\mathrm{SIM}(C,C')=\mathrm{SIM}(C',C)$, nên chỉ cần xét cặp $i<j$; (d) $\lvert R\rvert\le\binom N2$, và bằng khi $\tau=0$; (e) với $\tau=a/c$ ($a,c$ nguyên, $c>0$): $\mathrm{SIM}(C,C')\ge\tau\iff\lvert C\cap C'\rvert\,c\ge a\,\lvert C\cup C'\rvert$. **Chứng minh đầy đủ, ngắn** (mỗi phần một đến hai câu; (e) nhân hai vế với $c\lvert C\cup C'\rvert>0$).
- Đoạn "tính chất dẫn tới cách giải" (VP11, danh sách): (c) và (d) cho biết thuật toán xét đủ $\binom N2$ cặp không thiếu cặp nào; (e) cho phép kiểm ngưỡng chính xác bằng số nguyên; $\lvert C\cup C'\rvert=\lvert C\rvert+\lvert C'\rvert-\lvert C\cap C'\rvert$ (tiên quyết) cho biết chỉ cần đếm giao.
- Phi ví dụ (GC9): $C=C'=\varnothing$ cho $0/0$ (vi phạm $C\cup C'\ne\varnothing$).

**Bước 5–8** ở mục 3 của tệp này (Thuật toán 01.11). **Bước 9** (cải tiến) ở mục 3.2. **Bước 10** (bài tập) ở mục 11.

### 2.4 Các giới hạn khác (Mục 5; mỗi giới hạn đúng một ví dụ, gắn với thành phần ngân sách bị vi phạm)

| Giới hạn | Thành phần ngân sách bị vi phạm | Đầu vào, đầu ra (một câu) | Ví dụ duy nhất | Định nghĩa giữ | Phần cũ bị bỏ |
|---|---|---|---|---|---|
| dòng dữ liệu | bộ nhớ làm việc và số lượt đọc: mỗi bản ghi đọc một lần khi đến, trạng thái phải vừa bộ nhớ | bản ghi `(user, query, time)` đến liên tục; tỷ lệ truy vấn lặp của người dùng điển hình; chỉ lưu $1/10$ (MMDS §4.2.1, tr. 136) | **Ví dụ 01.8 (Mẫu theo từng truy vấn)** = Ví dụ 01.4 cũ: tỷ số $\mu_2/(10\mu_1+19\mu_2)$, $1/29$ thay cho $1/2$ khi $\mu_1=\mu_2=10$ [tính lại ✓]; một câu về đơn vị mẫu đúng (MMDS §4.2.2, tr. 137) | — | lọc thư theo danh sách $10^9$ địa chỉ (chuyển thành một ô của bảng bản đồ, hàng Bài 08); cửa sổ và đếm người dùng; hình `ung-dung-dong-truy-van.svg` vẽ lại chỉ nửa trái |
| nén | dung lượng lưu trữ | dữ liệu $x$; bản mã nhỏ hơn mà vẫn khôi phục được | **Ví dụ 01.9 (Chuỗi có cụm lặp)**: `aabaacabcabcb` 13 ký tự, cụm lặp `ab`, `abc`; bộ giải mã phải trả đủ 13 ký tự đúng thứ tự (CMU 15-499 compression3-lz, trang chiếu 13–14, 17, 19) | **Định nghĩa 01.19** = Định nghĩa 01.7 cũ (bộ nén; không mất thông tin; có mất thông tin; dung lượng tính cả thông tin giải mã) | đoạn lượng tử hóa ảnh và hình `ung-dung-nen-anh.svg` (vế "có mất thông tin" của định nghĩa đủ cho Bài tập 01.7(b)) |
| dữ liệu trên đĩa | số lần truyền khối của mỗi truy vấn; bộ nhớ $M$ khối | tệp $F$ khối lớn hơn bộ nhớ; sắp xếp, tra cứu, kết nối mà không quét lại cả tệp (DSC §15.4–15.5) | **Ví dụ 01.10 (Chỉ mục băm theo số điện thoại)** = Ví dụ 01.5 cũ (MMDS Ví dụ 1.6, tr. 12): tra 800-555-1212 chỉ duyệt thùng 17 | **Định nghĩa 01.20** = Định nghĩa 01.8 cũ (hàm băm, chỉ mục, chỉ mục băm; Bài 02, 05, 06, 08, 09, 12 dẫn) | ba gạch sắp xếp ngoài, bốn kiểu tra cứu (chỉ mục đảo, hộp bao); kết nối bảng còn một câu nêu số khối ($100$, $400$, $M=20$; DSC tr. 704, 716), phép đếm ở Tình huống 01.2; hình `ung-dung-noi-bang.svg` chuyển sang Tình huống 01.2 |

Câu hỏi Q2 (mục 12): chọn chỉ mục băm hay kết nối bảng làm ví dụ duy nhất của giới hạn dữ liệu trên đĩa.

### 2.5 Bản đồ học phần theo chương trình 13 bài (Mục 5.4)

Tên và nội dung kiểm từ ghi chú hiện hành (`materials/lec-NN/lecture-note.md`, tiêu đề `#` và `##`, 2026-12-24). Bảng thay bảng 15 bài cũ (bỏ hàng 14, 15; hàng 12, 13 theo `NGUYEN-TAC-HOC-PHAN.md` mục 0):

| Nhóm (`sources/source.md`, "Năm mạch học tập") | Bài | Tên bài (ghi chú hiện hành) | Phương pháp chính (theo tiêu đề `##`) | Giới hạn của Bài 01 được xử lý |
|---|---:|---|---|---|
| Xử lý phân tán và xếp hạng | 02 | Mô hình tính toán MapReduce | đếm từ bằng một công việc MapReduce, hàm Combine, nhân ma trận–véc-tơ | dữ liệu mạng, nhiều máy (Nhận xét 01.3) |
| | 03 | PageRank: mô hình và tính toán | phép lặp lũy thừa, bù nút cụt, một vòng MapReduce, chia khối | khối lượng tính mỗi vòng, bộ nhớ |
| | 04 | PageRank theo chủ đề, liên kết rác và HITS | PageRank theo chủ đề, TrustRank, khối lượng rác, HITS | dung lượng lưu (véc-tơ điểm mỗi chủ đề) |
| Tương đồng và hàng xóm gần | 05 | Biểu diễn tương đồng: tập shingle và chữ ký MinHash | tập shingle, chữ ký MinHash | rút $L$; chữ ký vừa bộ nhớ |
| | 06 | Tìm cặp tương đồng bằng băm nhạy cảm cục bộ | phân dải chữ ký, chọn số dải, họ nhạy cảm | tạo tập ứng viên $A$; âm giả (Mệnh đề 01.17) |
| | 07 | Chỉ mục hàng xóm gần đúng | tìm kiếm chùm trên đồ thị, HNSW, lượng tử hóa tích, IVF-PQ | độ trễ, bộ nhớ; độ thu hồi tại $k$ (Định nghĩa 01.18) |
| Dòng dữ liệu và cửa sổ | 08 | Dòng dữ liệu: mô hình, lấy mẫu và lọc | mẫu theo khóa, lấy mẫu hồ chứa, bộ lọc Bloom (lọc thư theo danh sách $10^9$ địa chỉ) | một lượt, trạng thái vừa bộ nhớ (Ví dụ 01.8) |
| | 09 | Dòng dữ liệu: đếm, mômen và cửa sổ | Flajolet–Martin, AMS, Count-Min, DGIM, suy giảm mũ | bộ nhớ, sai số |
| Nén dữ liệu | 10 | Nén dữ liệu không mất thông tin | Huffman, Huffman thích nghi, mã số học | dung lượng; $\mathrm{dec}(\mathrm{enc}(x))=x$ |
| | 11 | Nén bằng từ điển và nén mất dữ liệu | LZ77, LZ78, LZW; biến đổi cosine rời rạc và lượng tử hóa | dung lượng; sai khác cho phép |
| Lưu trữ, chỉ mục và kết nối | 12 | Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ | B+-Tree, băm tĩnh và băm mở rộng, chỉ mục bitmap, chỉ mục đảo | số lần truyền khối mỗi truy vấn (Định nghĩa 01.4, 01.20) |
| | 13 | Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối | sắp xếp–trộn ngoài bộ nhớ, kết nối vòng lặp lồng theo khối, kết nối trộn, kết nối băm | bộ nhớ $M$ khối, số lượt (Mệnh đề 01.5) |

- Ghi chú dùng bảng ba cột `Bài | Phương pháp | Giới hạn và thuộc tính cần đánh giá` (12 hàng), không lặp tên bài; deck tách hai trang (02–07, 08–13).
- Câu ý tưởng: **một câu cho mỗi nhóm** (năm câu), thay danh sách cơ chế từng phương pháp cũ (khoảng 700 từ; Q8). Quan hệ tiên quyết: năm nhánh từ Bài 01 (02 → 03 → 04; 05 → 06 → 07; 08 → 09; 10 → 11; 12 → 13), theo `sources/source.md` "Quan hệ tiên quyết của mạch 5 mới"; thêm Bài 08 → 12 (bộ lọc Bloom) một cụm.
- Hình `ban-do-hoc-phan.svg` vẽ lại: năm nhánh, nhánh cuối "Bài 12–13 lưu trữ, chỉ mục và kết nối".
- Bảng kiến thức nền theo nhóm (5 hàng cũ) gộp thành cột thứ tư của bảng nhóm hoặc bỏ (người soạn chọn theo ngân sách); CLO1–CLO4, danh sách năm sản phẩm học tập cũ: **bỏ** (mục 7.1).

## 3. Thuật toán: vai, ý tưởng, hàm con, chạy tay, bất biến, kết quả, chi phí

### 3.1 Thuật toán chính: xét mọi cặp (Mục 3; vòng đủ bước 5–8)

**Bước 5 — ý tưởng** (một đoạn, VP25): hai vòng lặp lồng duyệt mọi cặp $i<j$, như đếm cặp trong toán rời rạc; tương tự đếm $\binom N2$ nhưng khác ở chỗ mỗi vòng còn tính giao bằng thủ tục trộn và kiểm ngưỡng chính xác. Thứ tự cặp với $N=4$: $(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)$, $3+2+1=6=\binom42$ [tính lại ✓] (phần (a) của Ví dụ 01.7 cũ; vào đoạn ý tưởng và hình `danh-gia-tinh-dung.svg`).

**Bước 6 — mã giả.** Một khối **Thuật toán 01.11 (Xét mọi cặp)** gồm ba thủ tục có tên (GC-DSFA-9: "Đầu vào.", "Đầu ra.", "Giả thiết.", các bước đánh số bằng câu tiếng Việt, "Dừng.", "Trường hợp biên." (có thật: $N<2$; $\tau=0$; $\tau=1$), "Chi phí." dạng bảng). Bỏ khối `~~~text` mã giả thứ hai của ghi chú cũ (trùng nội dung).

| Thủ tục | Vào → ra | Các bước (nhãn bước chung, GC29) | Dòng |
|---|---|---|---:|
| XÉT-MỌI-CẶP$(C_1,\ldots,C_N,\tau)$ | $N$ danh sách tăng ngặt, $\tau=a/c$ → các cặp của $R$, xuất dần | **khởi tạo** (nếu $N<2$ thì dừng); với $i=1..N-1$, $j=i+1..N$: **đếm giao** $\gamma\leftarrow$ TRỘN-ĐẾM-GIAO$(C_i,C_j)$; **kiểm ngưỡng** nếu ĐẠT-NGƯỠNG$(\gamma,\lvert C_i\rvert,\lvert C_j\rvert,\tau)$ thì **xuất cặp** $(i,j)$ | 6 |
| TRỘN-ĐẾM-GIAO$(C,C')$ | hai danh sách tăng ngặt → $\gamma=\lvert C\cap C'\rvert$ | **khởi tạo** hai con trỏ ở đầu, $\gamma\leftarrow0$; trong khi cả hai chưa hết: **so hai phần tử đang trỏ** $w$, $w'$; nếu $w=w'$ thì $\gamma\leftarrow\gamma+1$, **tiến cả hai**; nếu $w<w'$ **tiến con trỏ trên $C$**; ngược lại **tiến con trỏ trên $C'$**; trả $\gamma$ | 8 |
| ĐẠT-NGƯỠNG$(\gamma,\ell,\ell',\tau)$ | $\tau=a/c$ → đúng/sai | trả đúng khi và chỉ khi $\gamma\,c\ge a\,(\ell+\ell'-\gamma)$ (Mệnh đề 01.10(e)) | 2 |

**Chạy tay ngay sau khối** (NT-DSFA-14; GC-DSFA-9 cho phép ví dụ một lượt trước khối; theo NT-DSFA-14/GC-DSFA-16 vết đủ đặt ngay sau khối): **Ví dụ 01.5 (Xét mọi cặp trên ba tập)** = Ví dụ 01.7(b) cũ, nay có phần tử; $N=3$, $C_1$, $C_2$ của Ví dụ 01.4, $C_3=C_1$, $\tau=1/2$ ($a=1$, $c=2$). Cột bảng vết mang tên biến của mã giả (GC29). Mọi số [tính lại ✓]:

Vết TRỘN-ĐẾM-GIAO$(C_1,C_2)$, 7 phép so:

| Lần so | $w$ | $w'$ | Kết quả | $\gamma$ sau |
|---:|---|---|---|---:|
| 1 | a | b | $w<w'$, tiến trên $C_1$ | 0 |
| 2 | c | b | $w>w'$, tiến trên $C_2$ | 0 |
| 3 | c | c | bằng, tiến cả hai | 1 |
| 4 | d | d | bằng | 2 |
| 5 | f | e | $w>w'$ | 2 |
| 6 | f | g | $w<w'$ | 2 |
| 7 | g | g | bằng; $C_1$ hết | 3 |

Vết XÉT-MỌI-CẶP:

| Vòng | $(i,j)$ | $\gamma$ | Phép so phần tử | ĐẠT-NGƯỠNG: $\gamma c$ so với $a(\ell+\ell'-\gamma)$ | Kết quả sau vòng |
|---:|---|---:|---:|---|---|
| 0 | | | | | $\varnothing$ |
| 1 | $(1,2)$ | 3 | 7 | $6<8$, không xuất | $\varnothing$ |
| 2 | $(1,3)$ | 5 | 5 | $10\ge5$, xuất | $\{(1,3)\}$ |
| 3 | $(2,3)$ | 3 | 7 | $6<8$, không xuất | $\{(1,3)\}$ |

Tổng 19 phép so, không quá cận $N(N-1)L=3\cdot2\cdot6=36$ của Mệnh đề 01.14 [tính lại ✓]; $R=\{(1,3)\}$ đúng Định nghĩa 01.9. Deck: hai trang chạy tay hiện dần (`fragment`), một cho TRỘN-ĐẾM-GIAO, một cho XÉT-MỌI-CẶP.

**Bước 7 — cài đặt** (ghi chú: danh sách ≤ 4 điểm cần lưu ý rồi khối ```` ```python fold ````; deck: chỉ các điểm cần lưu ý, không mã):
- mỗi $C_i$ lưu thành danh sách Python đã sắp, không lặp (`sorted(set(...))`), sắp một lần trước vòng lặp;
- ngưỡng lưu bằng `fractions.Fraction`, so bằng số nguyên `gamma * c >= a * (l1 + l2 - gamma)`, không chia số thực (Mệnh đề 01.10(e));
- xuất cặp ngay khi kiểm, không giữ cả $R$ trong bộ nhớ (chỉ số trong mã đếm từ 0, cặp xuất đổi về từ 1);
- bộ đếm phép so trả kèm $\gamma$ để kiểm cận của Mệnh đề 01.14.

Hàm (mỗi hàm 10–30 dòng kể chuỗi mô tả; tên trùng hàm con, GC29): `tron_dem_giao(C, D) -> (gamma, so_phep_so)`, `dat_nguong(gamma, l1, l2, tau) -> bool`, `xet_moi_cap(Cs, tau) -> (R, tong_phep_so)`. Bản nháp đã chạy: `scratchpad/lec01/calc/fold_draft.py` cho $([(1,3)],19)$ với $N=3$ và $([(1,3),(2,4)],39)$ với bốn tập [tính lại ✓].

**Bước 8 — đánh giá.**
- **Mệnh đề 01.12 (Tính đúng của Thuật toán 01.11)** giữ số. Giả thiết: đầu vào thuộc miền của Định nghĩa 01.9; bước kiểm ngưỡng quyết định đúng $\mathrm{SIM}(C_i,C_j)\ge\tau$. Kết luận: dừng sau đúng $\binom N2$ vòng, xuất đúng $R$, mỗi cặp một lần. Chứng minh đầy đủ bằng bất biến $\mathcal O_\ell=R\cap\mathcal S_\ell$ (khởi tạo, duy trì, kết thúc; nhãn bước chung với mã giả: "đếm giao", "kiểm ngưỡng", "xuất cặp"). Hình `danh-gia-tinh-dung.svg` giữ (trạng thái $\ell=3$, $N=4$). Phản ví dụ giả thiết: giữ ba gạch (tập rỗng, phép so làm tròn, $j\ge i$ không ngặt → Bài tập 01.4). Bỏ nhãn "Điều kiện áp dụng." (GC-DSFA-8).
- **Bổ đề 01.13 (Thủ tục trộn đếm đúng giao)** = Bổ đề 01.14 cũ: TRỘN-ĐẾM-GIAO dừng sau không quá $\lvert C\rvert+\lvert C'\rvert$ phép so và trả $\gamma=\lvert C\cap C'\rvert$; do đó ĐẠT-NGƯỠNG thỏa giả thiết kiểm chính xác của Mệnh đề 01.12 (câu nối ngược, không dẫn tới khối sau). Chứng minh đầy đủ bằng bất biến của thủ tục (giữ chứng minh cũ). Trường hợp tốt nhất: $\min(\lvert C\rvert,\lvert C'\rvert)$ phép so (một danh sách hết trước, ví dụ $C_1$ với $C_3=C_1$: 5 phép so) [tính lại ✓].
- **Mệnh đề 01.14 (Chi phí của xét mọi cặp)** = Mệnh đề 01.15 cũ: không quá $\binom N2\cdot2L=N(N-1)L$ phép so phần tử, $O(N^2L)$, xấu nhất; tốt nhất vẫn $\Omega(N^2)$ vòng vì số vòng không phụ thuộc dữ liệu (một câu); bộ nhớ làm việc $O(1)$ ngoài các tập (không giữ $R$). Bảng `Bước | Số lần | Chi phí mỗi lần | Đóng góp` giữ (bốn hàng; GC-DSFA-9).
- **Ví dụ 01.6 (Kho một triệu tài liệu)** = Ví dụ 01.8 cũ + đoạn mở Mục 3.4 cũ: $\binom{10^6}{2}=499\,999\,500\,000$ vòng; cận $999\,999\,000\,000\cdot L$; kho gấp đôi: $3\,999\,998/999\,999\approx4{,}000002$ lần; chữ ký 250 phần tử, 1000 byte, kho $10^9$ byte vừa bộ nhớ, $F=\lceil10^9/65\,536\rceil=15\,259$ khối một lượt quét; 1 micro giây mỗi cặp: $499\,999{,}5$ s $\approx5{,}79$ ngày (MMDS Ví dụ 3.10, tr. 92: "almost six days") [tính lại ✓]. Đây là giới hạn có số kết Mục 3 (GC15).
- **Nhận xét 01.15 (Trong thực hành: ghi $R$, dữ liệu trên đĩa và nhiều máy)** gộp hai đoạn in đậm "Trong thực hành." cũ (GC-DSFA-13; một khối duy nhất của Mục 3): (1) $R$ có thể chứa bậc $N^2$ cặp; (2) tập trên đĩa: đếm thêm lần truyền khối theo Mệnh đề 01.5; (3) nhiều máy: chi phí truyền thông của CS246 (đầu vào + 2 × dữ liệu trung gian + đầu ra; CS246 trang chiếu 67–69), một câu; Bài 02 dẫn đoạn này.

### 3.2 Cải tiến: ứng viên và xác minh (Mục 4; vòng rút gọn ý tưởng → mã giả → chạy tay → độ phức tạp)

- **Giới hạn mở** (một dòng có số; đoạn mở Mục 4 không nhắc lại thiếu hụt mà kết Mục 3 đã nêu, GC-DSFA-3): mỗi vòng của Thuật toán 01.11 tốn như nhau, nên chỉ giảm được tổng bằng giảm số cặp được kiểm.
- **Ý tưởng**: chọn trước tập **cặp ứng viên** $A$ nhỏ hơn nhiều $\binom N2$, chỉ **xác minh** (tính $\mathrm{SIM}$ chính xác) các cặp của $A$; tương tự XÉT-MỌI-CẶP nhưng khác ở chỗ vòng lặp chạy trên $A$ thay cho mọi cặp $i<j$. Một câu: MMDS (tr. 73) chọn ứng viên bằng băm, hai tài liệu thành ứng viên khi rơi vào cùng thùng của ít nhất một hàm băm (bảng băm là kiến thức tiên quyết).
- **Thuật toán 01.16 (Xác minh ứng viên)**: XÁC-MINH$(A,C_1,\ldots,C_N,\tau)$: với mỗi $(i,j)\in A$: **đếm giao** bằng TRỘN-ĐẾM-GIAO; **kiểm ngưỡng** bằng ĐẠT-NGƯỠNG; **xuất cặp**. 4 dòng; gọi lại hai hàm con của Thuật toán 01.11. "Chi phí.": $\le2L\lvert A\rvert$ phép so, cộng chi phí tạo $A$ (tính riêng).
- **Chạy tay: Ví dụ 01.7 (Xác minh trên bốn tập đặc trưng)** = Ví dụ 01.9 cũ làm cụ thể: thêm $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$; với $\tau=1/2$: $\mathrm{SIM}(C_2,C_4)=5/6$, $\mathrm{SIM}(C_1,C_4)=\mathrm{SIM}(C_3,C_4)=2/8=1/4$, nên $R=\{(1,3),(2,4)\}$; $A=\{(1,2),(1,3)\}$: $(1,2)$: $\gamma=3$, $6<8$, loại (ứng viên giả); $(1,3)$: $\gamma=5$, $10\ge5$, xuất; $\widehat R=\{(1,3)\}$; $(2,4)$ bỏ sót; 12 phép so thay cho 39 của xét mọi cặp trên bốn tập [tính lại ✓]. Deck: một trang hiện dần.
- **Mệnh đề 01.17 (Xác minh ứng viên)** = Mệnh đề 01.16 cũ: (a) $\widehat R=A\cap R$; (b) $\widehat R\subseteq R$; (c) $\widehat R=R\iff R\subseteq A$. Chứng minh đầy đủ (bốn dòng, giữ). Thuật ngữ **dương giả**/ứng viên giả và **âm giả**/cặp bỏ sót đặt ngay sau ví dụ (Bài 06 dẫn "đoạn sau Ví dụ 01.9", nay 01.7); câu MMDS tr. 73 về giảm âm giả bằng tăng số cặp xét giữ, không tên LSH ngoài một cụm.
- **Định nghĩa 01.18 (Độ thu hồi)** gộp: (a) với bài toán cặp, $\lvert\widehat R\cap R\rvert/\lvert R\rvert$ khi $R\ne\varnothing$, bằng $\lvert\widehat R\rvert/\lvert R\rvert$ khi xác minh chính xác (Mệnh đề 01.17(b)); (b) độ thu hồi tại $k$, $\lvert\widehat{\mathcal N}_k(\mathbf y)\cap\mathcal N_k(\mathbf y)\rvert/k$ (Định nghĩa 01.17 cũ, Bài 07 dẫn). Ví dụ trong một câu: Ví dụ 01.7 cho $1/2$; năm hàng xóm thật $\{\mathrm a,\ldots,\mathrm e\}$, trả $\{\mathrm c,\ldots,\mathrm g\}$ cho $3/5$ [tính lại ✓] (Ví dụ 01.10 cũ thành câu; hình `danh-gia-do-thu-hoi.svg` giữ cho deck, ghi chú bỏ nếu thiếu ngân sách).
- **Độ phức tạp**: thời gian $\le2L\lvert A\rvert$ phép so, tốt hơn $N(N-1)L$ khi $\lvert A\rvert<\binom N2$; bộ nhớ như Thuật toán 01.11; bảo đảm chỉ (b) của Mệnh đề 01.17 khi không biết $R\subseteq A$. Kết Mục 4 (GC15): mệnh đề nêu điều kiện $A$ phải thỏa, chưa cho cách tạo $A$ có $\lvert A\rvert$ nhỏ mà $R\setminus A$ nhỏ.
- **Hàm Python** `xac_minh(A, Cs, tau) -> list` (10–15 dòng, gọi lại `tron_dem_giao`, `dat_nguong`); chạy nháp cho $[(1,3)]$ [tính lại ✓].

## 4. Bố cục ghi chú, ánh xạ mục → mạch, đọc thêm

### 4.1 Mục `##`, tiêu đề, `note-topic-id` (GC-DSFA-2, GC-DSFA-4, GC-DSFA-15, NT-DSFA-14 "Bố cục mạch")

Mỗi mục `##` tối đa 4 `###`; một khối "**Câu hỏi tự kiểm tra.**" có lời giải gập (GC27); tối đa một `::: remark … (Trong thực hành)` (GC-DSFA-13). Ranh giới mạch trùng ranh giới mục. `note-topic-id` đánh lại từ 1.

| Phần của ghi chú | Tiêu đề dự kiến | `note-topic-id` | Mạch deck |
|---|---|---|---|
| đoạn dẫn, mục tiêu, tiên quyết (kèm "Câu hỏi ôn nhanh."), ký hiệu | `# Bài 01 — …`; `## Mục tiêu học tập`; `## Kiến thức tiên quyết`; `## Bảng ký hiệu` | `lec-01-topic-01` (tiên quyết) | 1 |
| Mục 1 | `## 1. Bài toán dữ liệu` | — | 2 |
| 1.1 | `### 1.1 Đầu vào, đầu ra và ngân sách tài nguyên` (Ví dụ 01.1, Định nghĩa 01.1) | `lec-01-topic-02` | 2 |
| 1.2 | `### 1.2 Các bài toán trên kho web` (bảng U1, Định nghĩa 01.2, Ví dụ 01.2, Nhận xét 01.3; Bài tập 01.1, 01.2) | `lec-01-topic-03` | 2 |
| Mục 2 | `## 2. Đo chi phí: khối, lượt quét và mô hình chi phí` | — | 3 |
| 2.1 | `### 2.1 Khối và lượt quét` (Định nghĩa 01.4, Ví dụ 01.3, Mệnh đề 01.5, Nhận xét 01.6) | `lec-01-topic-04` | 3 |
| 2.2 | `### 2.2 Các đại lượng tài nguyên` (Định nghĩa 01.7; Bài tập 01.3) | `lec-01-topic-05` | 3 |
| Mục 3 | `## 3. Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp` | — | 4 |
| 3.1 | `### 3.1 Độ tương đồng Jaccard và bài toán tìm cặp gần trùng` (bước 1–4: Định nghĩa 01.8, 01.9, Ví dụ 01.4, bảng U2, Mệnh đề 01.10) | `lec-01-topic-06` | 4 |
| 3.2 | `### 3.2 Xét mọi cặp bằng thủ tục trộn` (bước 5–6: ý tưởng, Thuật toán 01.11, Ví dụ 01.5) | `lec-01-topic-07` | 4 |
| 3.3 | `### 3.3 Cài đặt trên danh sách đã sắp` (bước 7: điểm lưu ý, khối `python fold`) | `lec-01-topic-08` | 4 |
| 3.4 | `### 3.4 Tính đúng và chi phí` (bước 8: Mệnh đề 01.12, Bổ đề 01.13, Mệnh đề 01.14, Ví dụ 01.6, Nhận xét 01.15; Bài tập 01.4, 01.5) | `lec-01-topic-09` | 4 |
| Mục 4 | `## 4. Ứng viên và xác minh` | — | 5 |
| 4.1 | `### 4.1 Xác minh một tập ứng viên` (Thuật toán 01.16, Ví dụ 01.7, Mệnh đề 01.17) | `lec-01-topic-10` | 5 |
| 4.2 | `### 4.2 Độ thu hồi` (Định nghĩa 01.18; Bài tập 01.6) | `lec-01-topic-11` | 5 |
| Mục 5 | `## 5. Các giới hạn khác và bản đồ học phần` | — | 6 |
| 5.1 | `### 5.1 Dòng dữ liệu` (Ví dụ 01.8) | `lec-01-topic-12` | 6 |
| 5.2 | `### 5.2 Nén dữ liệu` (Định nghĩa 01.19, Ví dụ 01.9) | `lec-01-topic-13` | 6 |
| 5.3 | `### 5.3 Dữ liệu trên đĩa` (Định nghĩa 01.20, Ví dụ 01.10) | `lec-01-topic-14` | 6 |
| 5.4 | `### 5.4 Bản đồ học phần` (hình, bảng 12 hàng, năm câu ý tưởng; Bài tập 01.7, 01.8) | `lec-01-topic-15` | 6 |
| Đọc thêm | `<!-- note-collapsed -->` `## Đọc thêm: Mẫu trùng ngẫu nhiên và suy luận` (hai `###` giữ) | `lec-01-topic-16` | không lên deck (NT-DSFA-18 (6)) |
| Tình huống | `## Tình huống áp dụng và ứng dụng` | `lec-01-topic-17` | 7 |
| Tóm tắt | `## Tóm tắt chương` (GC-DSFA-14) | `lec-01-topic-18` | 7 |
| Bài tập củng cố | `## Bài tập củng cố` (một câu và liên kết, BT-DSFA-3) | `lec-01-topic-19` | bài tập trên lớp |
| Tham khảo | `## Hướng dẫn đọc thêm và tài liệu tham khảo` | `lec-01-topic-20` | 7 |

Ánh xạ mục → mạch (GC-DSFA-4): mở đầu → 1; `## 1` → 2; `## 2` → 3; `## 3` → 4; `## 4` → 5; `## 5` → 6; Tình huống, Tóm tắt, Tham khảo → 7 "Tổng kết"; `exercises.md` → phần bài tập trên lớp. Tiêu đề mạch 4 và 5 theo NT-DSFA-14 (tên bài toán + thuật toán chính; tên cải tiến). Mục 1 mở bằng mô hình RAM của học phần Cấu trúc dữ liệu và giải thuật (BHK tr. 10; Bài 01 không có bài trước), bài toán có số và **hình cấu trúc chương** vẽ lại theo năm mục (`note-cau-truc-chuong-01.svg`; GC-DSFA-3), có đoạn đọc hình.

### 4.2 Đọc thêm (GC-DSFA-15; chỉ trong ghi chú)

Giữ toàn bộ khối, đổi số (mục 7.1): Định nghĩa 01.21 (mô hình lưu trú không phối hợp), Ví dụ 01.11 ($p=10^{-9}$, $p^2=10^{-18}$), Định nghĩa 01.22 (phép thử, $X$), Mệnh đề 01.23 ($\mathbb E[X]=\binom P2\binom T2p^2$), Ví dụ 01.12 ($249\,749{,}99975025\approx249\,750$), Ví dụ 01.13 (ba ngày, 3 biến cố), Bổ đề 01.24 (Markov), Hệ quả 01.25, Nhận xét 01.26 (Bonferroni; giữ câu "$\mathrm{SIM}\ge\tau$ chưa đủ căn cứ…"), Bài tập 01.9 [mọi số tính lại ✓: $\mathbb E[X]=998\,999\,999\,001/4\,000\,000$; ba ngày $0{,}0830834999\ldots$]. Cắt: đoạn đọc hai hình (giữ một câu mỗi hình), nhãn "Bước 1–4" của chứng minh đổi thành nhãn mô tả, nhãn "Điều kiện áp dụng." bỏ; mục tiêu: không gắn mục tiêu học tập, chỉ dòng "Phần đọc thêm: …" dưới danh sách mục tiêu như cũ. Ngân sách 1 700 từ (cũ 2 418).

### 4.3 Mạch trang chiếu (khung; NT-DSFA-18: bảy mạch giảng, trần 72 + 14; thời gian chỉ ghi ở đây, NT27)

| Mạch | Tiêu đề mạch (VP-DSFA-10) | Mục ghi chú | Nội dung theo NT-DSFA-14 | Câu hỏi của mạch (NT33) | Hình | Trang | Phút |
|---|---|---|---|---|---|---:|---:|
| 1 | (không trang tiêu đề mạch) | đoạn dẫn, mục tiêu, tiên quyết | bìa (luận điểm 13 âm tiết), "Tiên quyết và quy ước", mục tiêu (bảng NT34), "Nội dung", "Vấn đề trung tâm" ($N=10^6$, $499\,999\,500\,000$ cặp); hiện dần được dùng (NT-DSFA-16 c) | — | H1 | 5 | 8 |
| 2 | Bài toán dữ liệu | 1 | tệp siêu dữ liệu và bộ nhớ (hình); Ví dụ 01.1; Định nghĩa 01.1 và ba phản ví dụ; bảng U1; Định nghĩa 01.2 và Ví dụ 01.2; Nhận xét 01.3 | Đầu ra nào thuộc $\mathrm{Out}(I)$ của bốn bản ghi? (trắc nghiệm: bỏ c.vn; trả kích thước từng trang; đúng $\{(\text{a.vn},55),(\text{b.vn},25),(\text{c.vn},0)\}$) | H2, H3 | 9 | 15 |
| 3 | Đo chi phí: khối, lượt quét và mô hình chi phí | 2 | ba số liệu đĩa; Định nghĩa 01.4; Ví dụ 01.3; Mệnh đề 01.5 và ý tưởng chứng minh; Nhận xét 01.6; Định nghĩa 01.7 (bảng, trần 60); Bài tập 01.3 có "Lời giải:" | Ba lượt đọc và ghi tệp $F$ khối tốn bao nhiêu lần truyền khối? ($6F=91\,552\,740$ với tệp 1 TB) | H4 | 9 | 17 |
| 4 | Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp | 3 | bài toán (Jaccard, đặc tả $R$); Ví dụ 01.4 (hình); ứng dụng U2; Mệnh đề 01.10; ý tưởng; listing hai trang (XÉT-MỌI-CẶP với ĐẠT-NGƯỠNG; TRỘN-ĐẾM-GIAO); chạy tay hai trang hiện dần; điểm cài đặt; "Tính đúng: xét mọi cặp" (hai trang, trần 50); Bổ đề 01.13; bảng chi phí; Ví dụ 01.6 | Với $\tau=2/5$, cặp $(1,2)$ có $\mathrm{SIM}=3/8$ được xuất không? (không: $3\cdot5=15<8\cdot2=16$) | H5, H6, H7 | 19 | 35 |
| 5 | Ứng viên và xác minh | 4 | giới hạn $5{,}79$ ngày; ý tưởng; listing XÁC-MINH; chạy tay Ví dụ 01.7 hiện dần; Mệnh đề 01.17 và chứng minh; dương giả, âm giả; Định nghĩa 01.18 | Cặp $(2,4)\notin A$ có được bước xác minh tìm lại không? (không: $\widehat R=A\cap R$) | H8, H9 | 9 | 15 |
| 6 | Các giới hạn khác và bản đồ học phần | 5 | dòng dữ liệu (bài toán, Ví dụ 01.8: hai trang); nén (Định nghĩa 01.19, Ví dụ 01.9: hai trang); dữ liệu trên đĩa (Định nghĩa 01.20, Ví dụ 01.10, số khối kết nối bảng: hai trang); bản đồ (hình, bảng hai trang) | Bảng 400 khối, bộ nhớ 20 khối: thành phần ngân sách nào bị vi phạm? (bộ nhớ làm việc và số lần truyền khối; Bài 13) | H10, H11 | 11 | 18 |
| 7 | Tổng kết | Tình huống, Tóm tắt, Tham khảo | bảng `Kết quả \| Giả thiết không được bỏ \| Công thức hoặc thuật toán`; bảng `Thuật toán \| Đầu vào \| Bảo đảm \| Chi phí` (XÉT-MỌI-CẶP, TRỘN-ĐẾM-GIAO, XÁC-MINH); "Vấn đề trung tâm" trả lời có điều kiện; câu hỏi tự kiểm tra; bài tập tổng hợp (Q3); "Bài tập về nhà"; "Tài liệu tham khảo" (ghi công `http://www.mmds.org`) | — | — | 8 | 12 |
| R | Bài tập trên lớp | `exercises.md` | trang tiêu đề; trang "Nhắc lại:" mô hình lưu trú ($P,T,H,q$, $p=q^2/H$, $\mathbb E[X]=\binom P2\binom T2p^2$, $\Pr(X\ge1)\le\mathbb E[X]$; quyết định tác giả 2026-11-13, Q4); Bài tập 01.10 (đề, lời giải (a), (b), (c): 4 trang); Bài tập 01.11 (đề, lời giải hai trang: 3 trang); "Bài tập về nhà" đã ở Tổng kết | — | — | 9 | 60 |

Tổng: $5+9+9+19+9+11+8=70$ trang giảng ($\le72$), 120 phút; bài tập trên lớp 9 trang ($\le14$). Hình (vẽ lại hết, bộ sinh ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-01/`): H1 cấu trúc chương năm mục; H2 tệp lớn hơn bộ nhớ (`kho-nhat-ky-bo-nho.svg`); H3 truy hồi véc-tơ; H4 đọc tuần tự và đọc từng khối của tệp 1 TB; H5 hai tập $C_1$, $C_2$ có phần tử; H6 hai con trỏ của TRỘN-ĐẾM-GIAO (khung hiện dần); H7 bất biến $R\cap\mathcal S_\ell$ (`danh-gia-tinh-dung.svg`); H8 $A$, $R$, $\widehat R$ trên bốn tập (vùng $A\cap R$, ứng viên giả, cặp bỏ sót); H9 độ thu hồi tại $k$; H10 mẫu theo truy vấn (nửa trái `ung-dung-dong-truy-van.svg`); H11 bản đồ năm nhánh 13 bài. NT29: mỗi mạch nội dung 2–6 có ít nhất một hình.

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10, VP2; kiểm với `outline.md` Bài 02, 05, 06, 07, 08, 12, 13)

| Tiếng Việt (dùng trong bài) | Tiếng Anh (ngoặc, lần đầu) | Giữ tiếng Anh? Lý do | Thống nhất với |
|---|---|---|---|
| bài toán dữ liệu; thể hiện | data problem; instance | không | Bài 02 (Định nghĩa 01.1) |
| ngân sách tài nguyên | resource budget | không | |
| mô hình RAM | random-access machine model | "RAM" có: viết tắt chuẩn | |
| khối; lần truyền khối; lượt quét | block; block transfer; pass | không | Bài 02, 12, 13 |
| mô hình chi phí | cost model | không | Bài 02, 03, 04, 05, 08 |
| bộ nhớ làm việc; dung lượng lưu trữ | working memory; storage | không | |
| độ trễ; thông lượng | latency; throughput | không | Bài 07 |
| chi phí truyền thông | communication cost | không | Bài 02 (Định nghĩa 02.2) |
| đoạn ký tự (shingle) | shingle | "shingle" có: Bài 05 giữ tiếng Anh ("chưa có thuật ngữ tiếng Việt thông dụng"); Bài 01 viết "tập đoạn ký tự (tập shingle)" ở lần đầu rồi dùng "đoạn ký tự" như ghi chú cũ | Bài 05 |
| độ tương đồng Jaccard | Jaccard similarity | "Jaccard" có: tên riêng | Bài 05, 06 |
| tìm cặp gần trùng; cặp gần trùng | near-duplicate detection; near-duplicate pair | không | Bài 05, 06 |
| xét mọi cặp (thuật toán) | all-pairs (naive) algorithm | không | Bài 05 (Thuật toán 01.11) |
| thủ tục trộn | merge procedure | không | Bài 12 "trộn danh sách đã xếp" → dùng "đã sắp" (lec-13 R1) |
| danh sách đã sắp (tăng ngặt) | sorted list | không | Bài 13 |
| bất biến vòng lặp | loop invariant | không | mọi bài |
| cặp ứng viên; tập ứng viên | candidate pair | không | Bài 06 |
| xác minh | verification | không | Bài 06 |
| dương giả (ứng viên giả); âm giả (cặp bỏ sót) | false positive (FP); false negative (FN) | "FP", "FN" chỉ trong ngoặc | Bài 06, 08 ("âm giả") |
| độ thu hồi; độ thu hồi tại $k$ | recall; recall@k | ký hiệu $\operatorname{recall@}k$ | Bài 07 |
| $k$ hàng xóm gần nhất | $k$ nearest neighbors | không | Bài 07 |
| chữ ký | signature | không | Bài 05 |
| dòng dữ liệu | data stream | không | Bài 08, 09 |
| bộ nén; nén không mất thông tin; nén có mất thông tin | compressor; lossless; lossy compression | không | Bài 10, 11 |
| hàm băm; khóa băm; số thùng; chỉ mục; chỉ mục băm | hash function; hash-key; bucket number; index; hash index | không | Bài 02, 05, 06, 08, 09, 12 |
| kết nối (phép kết nối) | join | không | **đổi từ "nối" của ghi chú cũ** theo Bài 13 (lec-13 outline R1 c) |
| sắp xếp ngoài bộ nhớ | external sorting | không | Bài 13 |
| mô hình nền | null model | không (đọc thêm) | |
| nguyên lý Bonferroni; bất đẳng thức Markov | Bonferroni's principle; Markov's inequality | tên riêng | Bài 09 |
| MapReduce; PageRank; HITS; MinHash; HNSW; B+-Tree; bộ lọc Bloom | — | có: tên riêng, như bảng thuật ngữ các bài 02–13 | Bài 02–13 |
| I/O; CPU; SSD | — | có: viết tắt chuẩn | |

Chính tả: "phân phối" thay "phân bố" (Tình huống 01.3 cũ, VP-DSFA-8); "véc-tơ" (VP-DSFA-3); "Ký hiệu"; dấu thập phân phẩy.

## 6. Mục tiêu học tập, kiến thức tiên quyết, bảng ký hiệu

### 6.1 Mục tiêu học tập (`no-ai-slop` Edit; GC16; NT34: mỗi mục một dòng, động từ + đối tượng, gắn mục)

| # | Dòng trong ghi chú | Dạng ngắn trên deck (≤ 12 âm tiết) | Mục | Bài tập (BT-DSFA-10 không bắt buộc phủ) |
|---|---|---|---|---|
| 1 | Đặc tả một bài toán dữ liệu bằng đầu vào, đầu ra và ngân sách tài nguyên (Mục 1). | Đặc tả một bài toán dữ liệu (7) | 1 | 01.1, 01.2 |
| 2 | Tính số khối và số lần truyền khối của các lượt quét (Mục 2). | Đếm lần truyền khối của lượt quét (8) | 2 | 01.3 |
| 3 | Chứng minh thuật toán xét mọi cặp trả đúng tập $R$ và đếm chi phí của nó (Mục 3). | Chứng minh và đếm chi phí xét mọi cặp (9) | 3 | 01.4, 01.5 |
| 4 | Chứng minh bước xác minh trả đủ $R$ khi và chỉ khi $R\subseteq A$ (Mục 4). | Chứng minh điều kiện đủ của xác minh (8) | 4 | 01.6 |
| 5 | Gắn mỗi giới hạn tài nguyên với nhóm bài xử lý nó (Mục 5). | Ghép giới hạn với nhóm bài (6) | 5 | 01.7, 01.8 |

Dòng "Phần đọc thêm: tính kỳ vọng số biến cố trùng ngẫu nhiên, chỉ ra chỗ dùng độc lập và chỗ dùng tuyến tính của kỳ vọng, chặn $\Pr(X\ge1)$ bằng bất đẳng thức Markov." giữ (Bài tập 01.9–01.11).

### 6.2 Kiến thức tiên quyết (GC16, GC-DSFA-5; Bài 01 không có bài trước, dẫn học phần UET.CS1058 và học phần toán)

Giữ bảy gạch cũ (đếm cặp; tập hữu hạn; mô hình RAM và $O$; danh sách đã sắp; bất biến vòng lặp, CLRS §2.1; bảng băm; xác suất rời rạc), rút mỗi gạch còn một câu. Thêm "**Câu hỏi ôn nhanh.**" có lời giải gập: (1) $\binom52$ [$=10$]; (2) $\lvert C\rvert=5$, $\lvert C'\rvert=6$, $\lvert C\cap C'\rvert=3$: tính $\lvert C\cup C'\rvert$ [$=8$]; (3) hai biến cố độc lập, mỗi biến cố xác suất $1/10$: xác suất cả hai xảy ra [$=1/100$] [tính lại ✓].

### 6.3 Bảng ký hiệu (GC7: ký hiệu dùng ở ít nhất hai mục)

Giữ: $N$; $C_i$; $C,C'$; $\mathrm{SIM}$; $\tau$; $a$, $c$; $(i,j)$; $R$; $L$; $\gamma$ (mới: số phần tử chung do TRỘN-ĐẾM-GIAO trả, dùng ở Mục 3, 4); $A$, $\widehat R$; $F$; $m$; $M$; $h$, $B$; $n$, $D$; $\mathbf y$, $d$; $k$; $\mathcal N_k(\mathbf y)$, $\widehat{\mathcal N}_k(\mathbf y)$; $\mathbb E$, $\Pr$. Bỏ khỏi bảng (giới thiệu tại chỗ): $n_r$, $b_r$ (chỉ Tình huống 01.2); $P,T,H$, $u,v$, $s,t$, $q,p$, $X$, $\mathbb 1_e$, $\lambda$ (chỉ phần đọc thêm); $\operatorname{recall@}k$ (chỉ Mục 4). Khoảng 18 dòng (GC7 "khoảng 15"): ghi lý do ở `review-log.md` (ba bài toán khung và bài toán trung tâm dùng chung). Quy ước đọc: giữ năm dòng (dấu phẩy thập phân; 1 GB $=10^9$ byte; $F$, $M$ tính bằng khối; chữ đứng cho tên đối tượng; "lượt" và "vòng"); bỏ dòng đối chiếu ký hiệu Bài 05–07 (Bài 05–07 tự ghi đối chiếu trong tiên quyết của chúng).

## 7. Ánh xạ cũ → mới, ngân sách độ dài, kế hoạch cắt, đổi số hiệu

### 7.1 Ánh xạ từng khối của ghi chú cũ

| Khối cũ (mục, số) | Đi đâu | Việc phải làm |
|---|---|---|
| đoạn dẫn, câu hỏi trung tâm | đầu chương | câu hỏi mới (mục 1.2); danh sách đối tượng theo mục 1.3 |
| Mục tiêu (bốn dòng) | đầu chương | năm dòng (mục 6.1) |
| Tiên quyết (bảy gạch) | đầu chương | rút, thêm "Câu hỏi ôn nhanh." (mục 6.2) |
| Bảng ký hiệu (34 dòng) | đầu chương | khoảng 18 dòng (mục 6.3) |
| 1.1 Ví dụ 01.1, hình, Định nghĩa 01.1, ba phản ví dụ | Mục 1.1 | giữ; đoạn mô hình RAM rút |
| 1.2 bảng bảy bài toán và đoạn giải thích | Mục 1.2 | bảng U1 sáu hàng; bỏ đoạn hàng 2–5 |
| Định nghĩa 01.2, Ví dụ 01.2, Nhận xét 01.3 | Mục 1.2 | giữ; Nhận xét 01.3 rút hai câu |
| Bài tập 01.1, 01.2 | Mục 1 | giữ |
| 2.1 Định nghĩa 01.4, Ví dụ 01.3, Mệnh đề 01.5, Nhận xét 01.6 | Mục 2.1 | giữ; đổi nhãn chứng minh, bỏ "Điều kiện áp dụng." |
| 3.4 Định nghĩa 01.13 (mô hình chi phí) và bốn gạch ví dụ | Mục 2.2, Định nghĩa 01.7 | chuyển lên; ví dụ thành một cột |
| Bài tập 01.3 | Mục 2 | giữ |
| 2.2 dòng dữ liệu: Ví dụ 01.4; lọc thư; cửa sổ | Mục 5.1 | giữ ví dụ (Ví dụ 01.8); lọc thư → bảng bản đồ; bỏ cửa sổ |
| 2.3 Định nghĩa 01.7 nén, chuỗi `aabaacabcabcb`, ảnh | Mục 5.2 | Định nghĩa 01.19; chuỗi thành Ví dụ 01.9; bỏ ảnh |
| 2.4 sắp xếp, tra cứu, kết nối; Định nghĩa 01.8; Ví dụ 01.5 | Mục 5.3 | Định nghĩa 01.20, Ví dụ 01.10; sắp xếp và tra cứu còn hai câu; kết nối một câu |
| Bài tập 01.4 | Mục 5, Bài tập 01.7 | đổi số |
| 3.1 Ví dụ 01.6, Định nghĩa 01.9 | Mục 3.1 | Ví dụ 01.4 có phần tử; Định nghĩa 01.8 |
| 3.2 Định nghĩa 01.10, bảng tầng | Mục 3.1 | Định nghĩa 01.9; thêm giới hạn tài nguyên; thêm bảng U2 và Mệnh đề 01.10 |
| 3.3 Ví dụ 01.7, Thuật toán 01.11, Mệnh đề 01.12, hình, đoạn "Trong thực hành" | Mục 3.2–3.4 | Ví dụ 01.7(a) vào đoạn ý tưởng; (b) thành Ví dụ 01.5 sau khối; thuật toán ba thủ tục; thêm khối mã; đoạn thực hành vào Nhận xét 01.15 |
| 3.4 đoạn mở (MMDS Ví dụ 3.10), thủ tục trộn, Bổ đề 01.14, Mệnh đề 01.15, bảng chi phí, Ví dụ 01.8, đoạn "Trong thực hành" | Mục 3.4 | Bổ đề 01.13, Mệnh đề 01.14, Ví dụ 01.6 (gộp đoạn mở), Nhận xét 01.15 |
| Bài tập 01.5, 01.6 | Mục 3, Bài tập 01.4, 01.5 | đổi số |
| 3.5 Mệnh đề 01.16, Ví dụ 01.9, đoạn FP/FN, Định nghĩa 01.17, Ví dụ 01.10, hình | Mục 4 | thêm Thuật toán 01.16; Ví dụ 01.7 cụ thể; Mệnh đề 01.17; Định nghĩa 01.18 gộp; Ví dụ 01.10 cũ thành câu |
| Bài tập 01.7 | Mục 4, Bài tập 01.6 | đổi số |
| 4.1 bản đồ 15 bài, bảng, cơ chế, chuỗi tiên quyết, Ví dụ 01.11 (ghép giới hạn) | Mục 5.4 | 13 bài, bảng 12 hàng, năm câu ý tưởng; bỏ Ví dụ 01.11 cũ (Bài tập 01.8 giữ nhiệm vụ ghép giới hạn) |
| 4.2 CLO1–CLO4, bảng kiến thức nền, sản phẩm học tập, trách nhiệm | bỏ; câu trách nhiệm → Mục 3.1 và Nhận xét 01.26 | |
| Bài tập 01.8 | Mục 5, Bài tập 01.8 | sửa đề: 13 bài, số mục mới |
| Đọc thêm (Định nghĩa 01.18–Nhận xét 01.23, Ví dụ 01.12–01.14, Bài tập 01.9) | Đọc thêm | đổi số; rút đoạn đọc hình |
| Tình huống 01.1–01.3 | Tình huống | giữ số; 01.2 đổi "nối" → "kết nối", thêm hình `ung-dung-noi-bang.svg` (đổi tên tệp không cần) |
| Tóm tắt (đoạn văn), câu hỏi ôn | Tóm tắt | gạch đầu dòng theo GC-DSFA-14; câu hỏi ôn cuối chương giữ |
| Tham khảo | Tham khảo | thêm Broder 1997, Lee 2022, Spark; DSC dẫn sách thay trang chiếu |

### 7.2 Ngân sách độ dài (`wc -w`, phần chữ; khối mã tính riêng)

| Phần | Cũ | Mới | Ghi chú |
|---|---:|---:|---|
| đầu chương (dẫn, mục tiêu, tiên quyết, ký hiệu) | 1 300 | 1 250 | thêm câu hỏi ôn nhanh, rút ký hiệu |
| Mục 1 (kể câu hỏi tự kiểm tra) | 2 585 | 1 900 | |
| Mục 2 | 987 (+ khoảng 600 của Định nghĩa 01.13) | 1 700 | |
| Mục 3 | 3 780 (3.1–3.4 trừ Định nghĩa 01.13) | 3 600 | thêm U2, Mệnh đề 01.10, điểm cài đặt |
| Mục 4 | 1 425 | 1 300 | thêm Thuật toán 01.16, bỏ Ví dụ 01.10 cũ |
| Mục 5 | 5 059 (2.2–2.4, Mục 4 cũ) | 2 100 | cắt mạnh nhất (NT-DSFA-18) |
| Đọc thêm | 2 418 | 1 700 | |
| Tình huống | 1 202 | 900 | |
| Tóm tắt, bài tập củng cố, tham khảo | 1 243 | 1 100 | |
| **Tổng** | **20 050** | **15 550** | $\le16\,000$ |
| khối mã `python fold` | 0 | khoảng 75 dòng (khoảng 330 từ) | bốn hàm |

Kế hoạch cắt (lý do: NT-DSFA-18 (5) "mỗi giới hạn đúng một ví dụ", mục tiêu không gắn, GC30): lọc thư, cửa sổ (Bài 08–09 dạy lại); ảnh và lượng tử hóa (Bài 11); sắp xếp ngoài, bốn kiểu tra cứu (Bài 12–13); CLO, sản phẩm học tập (không gắn mục tiêu; có trong đề cương); danh sách cơ chế từng phương pháp (thay bằng năm câu); Ví dụ 01.11 cũ (trùng Bài tập 01.8); Ví dụ 01.10 cũ (thành câu); mã giả `~~~text` trùng; đoạn đọc hình dài. Không cắt chứng minh nào.

### 7.3 Bảng số cũ → số mới

Bộ đếm chung (Định nghĩa, Mệnh đề, Bổ đề, Hệ quả, Nhận xét, Thuật toán):

| Cũ | Mới | Cũ | Mới | Cũ | Mới |
|---|---|---|---|---|---|
| Định nghĩa 01.1 | 01.1 | Định nghĩa 01.9 | 01.8 | Định nghĩa 01.17 | 01.18 |
| Định nghĩa 01.2 | 01.2 | Định nghĩa 01.10 | 01.9 | Định nghĩa 01.18 | 01.21 |
| Nhận xét 01.3 | 01.3 | (mới) Mệnh đề | 01.10 | Định nghĩa 01.19 | 01.22 |
| Định nghĩa 01.4 | 01.4 | Thuật toán 01.11 | 01.11 | Mệnh đề 01.20 | 01.23 |
| Mệnh đề 01.5 | 01.5 | Mệnh đề 01.12 | 01.12 | Bổ đề 01.21 | 01.24 |
| Nhận xét 01.6 | 01.6 | Định nghĩa 01.13 | 01.7 | Hệ quả 01.22 | 01.25 |
| Định nghĩa 01.7 | 01.19 | Bổ đề 01.14 | 01.13 | Nhận xét 01.23 | 01.26 |
| Định nghĩa 01.8 | 01.20 | Mệnh đề 01.15 | 01.14 | (mới) Nhận xét | 01.15 |
| | | Mệnh đề 01.16 | 01.17 | (mới) Thuật toán | 01.16 |

Ví dụ: 01.1→01.1; 01.2→01.2; 01.3→01.3; 01.4→01.8; 01.5→01.10; 01.6→01.4; 01.7→01.5 (phần (a) vào đoạn ý tưởng); 01.8→01.6; 01.9→01.7; 01.10→bỏ (thành câu trong Định nghĩa 01.18); 01.11→bỏ; 01.12→01.11; 01.13→01.12; 01.14→01.13; (mới) Ví dụ 01.9 (chuỗi có cụm lặp).
Bài tập: 01.1, 01.2, 01.3 giữ; 01.4→01.7; 01.5→01.4; 01.6→01.5; 01.7→01.6; 01.8, 01.9, 01.10, 01.11 giữ. Tình huống 01.1–01.3 giữ.

Chỗ dẫn ở Bài 02–13 phải sửa sau khi ghi chú Bài 01 xong (67 dòng cần đổi trên 104 dòng dẫn; danh sách sinh bằng `scratchpad/lec01/calc/refs.py`, kiểm lại bằng `grep -rnP '\b01\.\d+'` trước khi sửa). Đường dẫn tương đối với `2627-1/materials/` (ghi chú, bài tập, mã) hoặc deck `2627-1/lecture-NN-*.html`:

| Tệp | Số dòng | Dòng (đổi) |
|---|---:|---|
| `lec-02/lecture-note.md` | 5 | 30 (Định nghĩa 01.8→01.20); 31 (Định nghĩa 01.13→01.7); 73 (Định nghĩa 01.13→01.7); 115 (Mệnh đề 01.15→01.14); 339 (Định nghĩa 01.8→01.20) |
| `lec-03/lecture-note.md` | 3 | 28 (Định nghĩa 01.13→01.7); 322 (Định nghĩa 01.13→01.7); 1535 (Định nghĩa 01.13→01.7) |
| `lec-04/lecture-note.md` | 2 | 36 (Định nghĩa 01.13→01.7); 1581 (Định nghĩa 01.13→01.7) |
| `lec-05/lecture-note.md` | 12 | 35 (Định nghĩa 01.9→01.8, Ví dụ 01.6→01.4); 36 (Định nghĩa 01.10→01.9); 37 (Bổ đề 01.14→01.13, Mệnh đề 01.15→01.14); 38 (Định nghĩa 01.8→01.20); 40 (Định nghĩa 01.13→01.7); 83 (Ví dụ 01.8→01.6, Bổ đề 01.14→01.13); 101 (Định nghĩa 01.9→01.8); 129 (Định nghĩa 01.10→01.9); 158 (Bổ đề 01.14→01.13); 204 (Định nghĩa 01.10→01.9); 274 (Định nghĩa 01.13→01.7); 1488 (Định nghĩa 01.8→01.20, Định nghĩa 01.9→01.8, Định nghĩa 01.10→01.9, Định nghĩa 01.13→01.7, Bổ đề 01.14→01.13, Mệnh đề 01.15→01.14, Ví dụ 01.6→01.4, Ví dụ 01.8→01.6) |
| `lec-05/exercises.md` | 2 | 32 (Định nghĩa 01.9→01.8); 330 (Định nghĩa 01.9→01.8) |
| `lec-05/code/shingle.py` | 1 | 60 (Định nghĩa 01.9→01.8) |
| `lec-06/lecture-note.md` | 9 | 28 (Định nghĩa 01.9→01.8, Định nghĩa 01.10→01.9); 29 (Mệnh đề 01.16→01.17, Ví dụ 01.9→01.7); 30 (Định nghĩa 01.8→01.20, Ví dụ 01.5→01.10); 31 (Định nghĩa 01.13→01.7, Bổ đề 01.14→01.13); 104 (Mệnh đề 01.16→01.17); 245 (Định nghĩa 01.8→01.20, Ví dụ 01.5→01.10); 252 (Bổ đề 01.14→01.13); 420 (Mệnh đề 01.16(c)→01.17(c)); 470 (Định nghĩa 01.13→01.7) |
| `lec-06/code/phan_dai.py` | 1 | 146 (Bổ đề 01.14→01.13) |
| `lec-07/lecture-note.md` | 6 | 29 (Mệnh đề 01.16→01.17); 30 (Định nghĩa 01.17→01.18); 79 (Mệnh đề 01.16→01.17); 110 (Định nghĩa 01.17→01.18); 305 (Định nghĩa 01.17→01.18); 1630 (Định nghĩa 01.17→01.18, Mệnh đề 01.16→01.17) |
| `lec-08/lecture-note.md` | 12 | 29 (Ví dụ 01.4→01.8); 30 (Định nghĩa 01.8→01.20); 31 (Định nghĩa 01.13→01.7); 33 (Mệnh đề 01.20→01.23); 39 (Ví dụ 01.4→01.8); 74 (Ví dụ 01.4→01.8); 199 (Định nghĩa 01.13→01.7); 333 (Ví dụ 01.4→01.8); 375 (Ví dụ 01.4→01.8); 411 (Định nghĩa 01.8→01.20); 578 (Mệnh đề 01.20→01.23); 1048 (Định nghĩa 01.8→01.20) |
| `lec-08/code/lay_mau_theo_khoa.py` | 1 | 56 (Ví dụ 01.4→01.8) |
| `lec-09/lecture-note.md` | 2 | 31 (Định nghĩa 01.8→01.20); 33 (Bổ đề 01.21→01.24) |
| `lec-12/lecture-note.md` | 1 | 28 (Định nghĩa 01.8→01.20) |
| `deck02` | 1 | 39 (Định nghĩa 01.8→01.20, Định nghĩa 01.8→01.20) |
| `deck05` | 3 | 36 (Định nghĩa 01.9→01.8, Bổ đề 01.14→01.13, Định nghĩa 01.9→01.8, Bổ đề 01.14→01.13); 297 (Định nghĩa 01.13→01.7); 1018 (Định nghĩa 01.9→01.8) |
| `deck06` | 4 | 37 (Mệnh đề 01.16→01.17, Định nghĩa 01.8→01.20, Bổ đề 01.14→01.13); 81 (Mệnh đề 01.16→01.17); 216 (Định nghĩa 01.8→01.20, Ví dụ 01.5→01.10); 326 (Mệnh đề 01.16(c)→01.17(c)) |
| `deck07` | 1 | 35 (Định nghĩa 01.17→01.18, Mệnh đề 01.16→01.17, Định nghĩa 01.17→01.18, Mệnh đề 01.16→01.17) |
| `deck08` | 4 | 39 (Ví dụ 01.4→01.8, Định nghĩa 01.8→01.20, Mệnh đề 01.20→01.23); 227 (Ví dụ 01.4→01.8); 248 (Ví dụ 01.4→01.8); 639 (Định nghĩa 01.8→01.20) |
| `deck09` | 1 | 37 (Bổ đề 01.21→01.24) |
| `deck12` | 1 | 42 (Định nghĩa 01.8→01.20) |

Phụ thuộc chữ (không phải số hiệu), sửa cùng đợt: `lec-08/lecture-note.md:74` ("Bài 01 còn đặt bài toán lọc thư": lọc thư nay chỉ còn ở bảng bản đồ); `lec-02/lecture-note.md:115` ("sau Mệnh đề 01.15": nay Nhận xét 01.15); `lec-06/lecture-note.md:29` ("đoạn sau Ví dụ 01.9": nay Ví dụ 01.7); `lec-13/lecture-note.md:80` ("Bài 01 (§2.4, Tình huống 01.2)": nay Mục 5.3); `lec-13/lecture-note.md:154` ("Bài 01 gọi phép toán này là phép nối": Bài 01 mới dùng "kết nối", câu này bỏ); `lec-07/lecture-note.md:28` (ký hiệu $n,k,\mathbf x_i,\mathbf y$ của Định nghĩa 01.2: giữ); `lec-12/lecture-note.md:76` (bảng 400 khối: giữ). Các dòng giữ số (Định nghĩa 01.1, 01.2, 01.4, Mệnh đề 01.5, 01.12, Thuật toán 01.11, Nhận xét 01.3, 01.6, Ví dụ 01.1–01.3, Tình huống 01.2) chỉ cần kiểm nội dung còn khớp. Không bài nào dẫn số bài tập của Bài 01.

## 8. Nguồn từng mục (trang in; lỗi in của sách)

| Mục | Nguồn chính | Nguồn phụ |
|---|---|---|
| đầu chương | CLRS §1.1 (bài toán, thể hiện), §2.1 (bất biến), §2.2 (mô hình RAM); BHK §1 tr. 10 | `sources/source.md` |
| 1 | CS246 01-intro trang chiếu 32–33, 62; MMDS §1.1 tr. 1–2 | BIODS 271 L12 tr. 16–17; MMDS §2.2 tr. 25, §3.1 tr. 73–76, §5.1 tr. 175–177, §5.3.1 tr. 195, Hình 5.16 tr. 200 |
| 2 | MMDS §1.3.4 tr. 13 | DSC §15.2 tr. 692–693 ($t_T$, $t_S$); CS246 trang chiếu 67–69 (chi phí truyền thông) |
| 3 | MMDS §3 tr. 73; §3.1.1 tr. 74 (Ví dụ 3.1, Hình 3.1 tr. 75); §3.1.2 tr. 75–76; Bài tập 3.10 tr. 92 | CLRS §2.1 (bất biến), §2.3.1 (thủ tục trộn); Broder và cộng sự 1997; Lee và cộng sự 2022; tài liệu Spark |
| 4 | MMDS §3 tr. 73 (ứng viên, âm giả) | CS246 trang chiếu "LSH" (chỉ một câu); BIODS 271 L12 (độ thu hồi tại $k$) |
| 5 | MMDS §4.2.1–4.2.2 tr. 136–137; CMU 15-499 compression3-lz trang chiếu 13–14, 17, 19; MMDS §1.3.2 Ví dụ 1.6 tr. 12; DSC §15.4–15.5 tr. 698–716 | `sources/source.md` "Năm mạch học tập", "Quan hệ tiên quyết của mạch 5 mới" |
| Đọc thêm | MMDS §1.2.3–1.2.4 tr. 5–8 (Bonferroni, ví dụ khách sạn) | CLRS phụ lục C.3 (kỳ vọng tuyến tính, Markov) |
| Tình huống | MMDS Bài tập 3.10 tr. 92 (01.1); DSC §15.5.1–15.5.2 tr. 704–706 (01.2: $5000\cdot400+100=2\,000\,100$; $100\cdot400+100=40\,100$ [kiểm ✓ với sách]); MMDS Ví dụ 1.5 tr. 10 (01.3) | |

Lỗi in, số tính lại: MMDS Ví dụ 3.10 viết "almost six days": $499\,999\,500\,000\times10^{-6}/86\,400=5{,}787$ ngày, khớp [tính lại ✓]; MMDS §1.2.4 ví dụ khách sạn làm tròn $\binom{10^9}{2}\approx5\times10^{17}$, $\binom{1000}{2}\approx5\times10^5$, ra 250 000; số chính xác $249\,749{,}99975025$ (giữ chú thích cũ) [tính lại ✓]; tệp 1 TB: sách dùng khối $2^{16}$ byte, $10^{12}/2^{16}$ không nguyên nên $F=15\,258\,790$ (làm tròn lên), giữ ghi chú cũ [tính lại ✓]. Không phát hiện lỗi in mới ở các trang đã kiểm.

## 9. Tình huống áp dụng (GC-DSFA-12) và nhầm lẫn có nguồn (GC11)

### 9.1 Tình huống (bộ đếm riêng, giữ số)

- **Tình huống 01.1 (Kho chữ ký trong bộ nhớ)**: một triệu chữ ký 1000 byte vừa bộ nhớ, xét mọi cặp hết khoảng 5,79 ngày; nếu thay phép kiểm chính xác bằng phép so chữ ký thì **giả thiết kiểm chính xác của Mệnh đề 01.12 bị vi phạm**: kết quả không còn bảo đảm bằng $R$ (giả thiết bị vi phạm theo GC-DSFA-12) [số tính lại ✓].
- **Tình huống 01.2 (Kết nối bảng sinh viên với bảng đăng ký học)**: $n_r=5000$, $b_r=100$, $b_s=400$, $M=20$; vòng lặp lồng theo bản ghi xấu nhất $5000\cdot400+100=2\,000\,100$ lần truyền khối; đổi vai hai bảng $10\,000\cdot100+400=1\,000\,400$; theo khối $100\cdot400+100=40\,100$; theo khối với $M-2=18$ khối cho bảng ngoài $\lceil100/18\rceil\cdot400+100=6\cdot400+100=2\,500$ (giữ bốn dòng của ghi chú cũ, dòng 1227–1230; DSC tr. 704–706 cho ba số đầu) [tính lại ✓]. Có hình `ung-dung-noi-bang.svg`. Dùng "kết nối" (mục 5).
- **Tình huống 01.3 (Hàm băm trên khóa toàn số chẵn)**: $h(x)=x\bmod10$, khóa chẵn chỉ rơi vào 5 trong 10 thùng: **giả thiết khóa phân phối đều bị vi phạm** (MMDS Ví dụ 1.5, tr. 10); giữ vì Mục 5.3 dùng Định nghĩa 01.20 (Q6). "phân bố" → "phân phối".

### 9.2 Nhầm lẫn có nguồn (đặt cạnh khái niệm, GC10–GC11)

| Nhầm lẫn | Nguồn | Chỗ đặt |
|---|---|---|
| so từng ký tự đủ để phát hiện gần trùng | MMDS §3.1.2 tr. 75 ("character-level similarity" khác "similar meaning") | Mục 3.1, trước Định nghĩa 01.8 |
| Jaccard của túi (bag) dùng công thức của tập | MMDS §3.1.4 tr. 77 | Mục 3.1, một câu phi ví dụ (GC9); tập đặc trưng là tập, không lặp |
| bước chọn ứng viên không bỏ sót cặp nào | MMDS tr. 73 ("false negatives") | Mục 4, sau Mệnh đề 01.17 |
| lấy mẫu theo bản ghi cho tỷ lệ truy vấn lặp đúng | MMDS §4.2.1 tr. 136–137 | Mục 5.1, chính là Ví dụ 01.8 |
| một kết quả "đáng ngờ" tìm được là có thật | MMDS §1.2.3 tr. 5–6 (Bonferroni) | Đọc thêm, Nhận xét 01.26 |

## 10. Mã

- Chỉ các khối ```` ```python fold ```` trong ghi chú: `tron_dem_giao`, `dat_nguong`, `xet_moi_cap` (Mục 3.3), `xac_minh` (Mục 4.1); mỗi hàm 10–30 dòng, chú thích tiếng Việt, tên trùng hàm con của mã giả (GC29); dòng cuối khối chạy trên ba tập của Ví dụ 01.5 và in `([(1, 3)], 19)`. Bản nháp đã chạy: `/tmp/claude-1000/s/763206321260/scratchpad/lec01/calc/fold_draft.py`.
- Không tạo gói `materials/lec-01/code/` (brief: chỉ khi điều phối viên duyệt; Q10).
- Deck không có mã (NT-DSFA-16 e); trang "Cài đặt" chỉ nêu bốn điểm của mục 3.1 bước 7.

## 11. Bài tập (BT-DSFA-10: không thêm bài)

| Số mới | Số cũ | Vị trí | Nội dung | Nguồn | Trên lớp? |
|---|---|---|---|---|---|
| 01.1 | 01.1 | Mục 1 | ba bài toán trên kho web: đầu vào, đầu ra, trở ngại theo Định nghĩa 01.1 | CS246; MMDS tr. 73 | không |
| 01.2 | 01.2 | Mục 1 | số đối tượng phải xét: mọi cặp của $10^6$ tài liệu so với một truy vấn kNN | MMDS tr. 73; BIODS 271 | không |
| 01.3 | 01.3 | Mục 2 | ba lượt sắp xếp ngoài: $6F=91\,552\,740$; năm lượt $5F=76\,293\,950$ [tính lại ✓] | MMDS §1.3.4 | không (deck mạch 3 dùng làm bài có lời giải) |
| 01.4 | 01.5 | Mục 3 | vòng lặp trong bắt đầu từ $j=1$: vi phạm phần nào của Định nghĩa 01.9 | MMDS §3.1 | không |
| 01.5 | 01.6 | Mục 3 | mọi ngưỡng giữ cặp có $\mathrm{SIM}=3/8$; phép so số nguyên (áp dụng Mệnh đề 01.10(e)) | MMDS Ví dụ 3.1 | không |
| 01.6 | 01.7 | Mục 4 | bộ lọc không bảo đảm chọn đủ, bước sau xác minh chính xác: có trả đúng $R$ không | MMDS tr. 73 | không (bài tập tổng hợp của Tổng kết, Q3) |
| 01.7 | 01.4 | Mục 5 | số đếm, bản nén và ảnh: chọn đại lượng phải báo | MMDS §4.2; CMU 15-499 | không |
| 01.8 | 01.8 | Mục 5 | giới hạn, nhóm bài và kiến thức nền (đổi sang 13 bài; "(Mục 2.3)" → "(Mục 5.2)") | `sources/source.md` | không |
| 01.9 | 01.9 | Đọc thêm | chỗ dùng độc lập và chỗ dùng tuyến tính trong $\mathbb E[X]$ | MMDS §1.2.4 | không |
| 01.10 | 01.10 | `exercises.md` | MMDS Bài tập 1.2.1, tr. 8 ((a) $999\,499{,}9990005$; (b) $249\,749{,}999875125$; (c) $0{,}0830834999169165$) [tính lại ✓] | MMDS | **có** |
| 01.11 | 01.11 | `exercises.md` | MMDS Bài tập 1.2.2, tr. 8 | MMDS | **có** |

Đề Bài tập 01.4–01.8 sửa số dẫn theo mục 7.3 (Bài tập 01.8 đổi bảng sang 13 bài). Lời giải của các bài đổi chỗ không đổi nội dung. Bài tập 01.5 trùng một phần với Mệnh đề 01.10(e) và câu hỏi mạch 4: giữ (BT-DSFA-10), lời giải dẫn Mệnh đề 01.10(e).

## 12. Câu hỏi mở cho điều phối viên (kèm phương án đề xuất)

- **Q1 (bảy mạch).** NT-DSFA-18 viết "bảy mạch" nhưng liệt kê sáu phần trước Đọc thêm. Đề xuất: bảy mạch giảng = mở đầu, bài toán dữ liệu, đo chi phí, xét mọi cặp, ứng viên và xác minh, các giới hạn khác, Tổng kết (bài toán trung tâm tách hai mạch theo "Bố cục mạch" NT-DSFA-14). Phương án khác: một mạch cho bài toán trung tâm (sáu mạch, mạch 4 khoảng 28 trang).
- **Q2 (ví dụ dữ liệu trên đĩa).** Đề xuất chỉ mục băm (Ví dụ 01.10; Bài 06, 12 dẫn Ví dụ 01.5 cũ và Định nghĩa 01.8 cũ); kết nối bảng chỉ còn trong Tình huống 01.2. Phương án khác: kết nối bảng làm ví dụ, Định nghĩa 01.20 không ví dụ.
- **Q3 (bài tập tổng hợp ở Tổng kết).** NT-DSFA-10 lấy bài tập tổng hợp từ `exercises.md`, không trùng bài trên lớp; Bài 01 chỉ có 01.10–01.11, cả hai trên lớp. Đề xuất: dùng Bài tập 01.6 của ghi chú (xác minh và độ thu hồi), ghi ngoại lệ ở `review-log.md`.
- **Q4 (bài tập trên lớp dựa vào phần không lên deck).** 01.10–01.11 cần mô hình lưu trú của Đọc thêm. Đề xuất: một trang "Nhắc lại:" mở phần bài tập (quyết định tác giả 2026-11-13), tính trong 9 trang.
- **Q5 ("shingle").** Đề xuất "tập đoạn ký tự (tập shingle)" lần đầu rồi "đoạn ký tự", khớp Bài 05 giữ "shingle". Phương án khác: dùng "shingle" từ đầu như Bài 05.
- **Q6 (Tình huống 01.3).** Đề xuất giữ (giả thiết phân phối đều bị vi phạm; GC-DSFA-12 cần ít nhất một tình huống vi phạm, đã có 01.1). Cắt được nếu vượt ngân sách (khoảng 250 từ).
- **Q7 ("kết nối").** Đề xuất đổi "nối/phép nối" thành "kết nối" theo Bài 13 R1(c); sửa câu `lec-13/lecture-note.md:154` cùng đợt.
- **Q8 (bản đồ).** Đề xuất năm câu ý tưởng theo nhóm thay danh sách cơ chế; bỏ CLO và sản phẩm học tập. Phương án khác: giữ một dòng cơ chế mỗi bài trong cột bảng.
- **Q9 (sửa chỗ dẫn).** 67 dòng ở Bài 02–13 (mục 7.3) sửa trong một đợt riêng sau khi ghi chú Bài 01 qua kiểm; deck đã công bố đổi số cần lượt sửa có ghi nhật ký. Đề xuất giao cho một tác tử sửa duy nhất, kiểm bằng `grep`.
- **Q10 (gói mã).** Đề xuất không tạo `materials/lec-01/code/`; khối fold đủ.
- **Q11 (độ thu hồi tại $k$).** Giữ trong Định nghĩa 01.18 vì Bài 07 dẫn 4 lần; phương án khác chuyển sang Bài 07 (đổi 6 dòng dẫn).
