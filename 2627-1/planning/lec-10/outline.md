# Bài 10: Nén dữ liệu không mất thông tin — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 10 (bản cũ còn trong git). Ghi chú cũ `materials/lec-10/lecture-note.md` (30 453 từ phần chữ theo `scratchpad/lec10/chk-dem.py`) là nguồn để rút gọn: giữ ví dụ, chứng minh và kết quả gắn mục tiêu; bỏ hoặc chuyển phần còn lại theo §7.
>
> Căn cứ: yêu cầu của người dùng 2026-12-23 ("làm lại lần lượt Bài 02 → 10 … không hỏi lại tác giả"); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch", NT-DSFA-15, NT-DSFA-16, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md`; `sources/source.md` (Bài 10 = Buổi 8 "Huffman, Adaptive Huffman và Arithmetic Coding", đọc NG Chương 3–5; hoạt động "Cài đặt Huffman cho dữ liệu văn bản đầu vào"; thảo luận "Tại sao Huffman hiệu quả với dữ liệu có phân phối lệch?"); `sources/reference-slides/README.md` hàng 10; dàn ý mẫu `planning/lec-13/outline.md` và `planning/lec-09/outline.md` (Count-Min: **Định lý 09.29**, "theo bản biên tập Bài 09"); dàn ý Bài 08 ("Bài 08, Mục 1.4" cũ thành **Mục 1.3**); quyết định còn hiệu lực trong `planning/lec-10/review-log.md` (NG là nguồn trục; không MMDS, không ghi công mmds.org; ngoại lệ 2026-08-28 cho hai ví dụ NG làm bài tập; biến thể Huffman thích nghi của NG, không gắn tên NYT/FGK/Vitter; không dùng NG Hình 4.1; không raster).
>
> Người lập: tác tử lập kế hoạch. Viết tắt nguồn: **NG** = Nelson, Gailly, *The Data Compression Book*, ấn bản 2 (`sources/textbooks/the-data-compression-book-2e.pdf`); "tr. X" là **trang PDF** (bản quét không in số trang; nhật ký cũ cũng dùng trang PDF). **CMU** = CMU 15-499 *Algorithms in the Real World: Compression*, phần 1–2 (`sources/reference-slides/cmu-15-499/compression1-2.pdf`), số trang chiếu; **CMU-A1** = Assignment 1a và lời giải (`assign1a.pdf`, `assign1a-solution.pdf`). **EE1**, **EE3** = Stanford EE398A *Entropy and Lossless Coding*, *Arithmetic Coding* (`stanford-compression/01-…`, `03-…`), số trang chiếu. Mọi con số trong tệp đã tính lại bằng `scratchpad/lec10/chk-so.py` (63 dòng `OK`, đánh dấu [tính lại ✓]); tác tử soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → giả mã → cài đặt → đánh giá → cải tiến → bài tập); không xuất hiện trong chữ sinh viên đọc (GC-DSFA-16). "Gk" là giới hạn đánh số mở bước cải tiến kế tiếp.

## 0. Tóm tắt quyết định

- **Hai bài toán** (NT-DSFA-16(d)).
  - **B1. Mã tiền tố tối ưu cho một bảng tần suất**: cho bảng chữ cái $\Sigma$ ($k$ ký hiệu) và số lần xuất hiện $f_s$, tìm mã tiền tố có tổng số bit $\sum_s f_s\ell_s$ nhỏ nhất. Đây là bài toán "bộ mã cho từng ký hiệu" của mô hình tĩnh.
  - **B2. Mã cả một thông điệp sát lượng tin của nó**: cho thông điệp $x$ và mô hình xác suất $P$ dùng chung hai phía, phát một chuỗi bit giải mã được duy nhất, dài gần $I(x)=-\log_2P(x)$, kể cả khi $I(x)$ nhỏ hơn số ký hiệu (dưới 1 bit mỗi ký hiệu).
- **Thuật toán chính.**
  - B1: **Huffman tĩnh** (Thuật toán 10.14), vòng đầy đủ ở mạch 2. Lý do: NG Chương 3 (tr. 34–37) là nguồn trục; bài toán có ba tính chất chứng minh được (Kraft, cận dưới entropy, cận trên Shannon) đặt trước thuật toán; định lý tối ưu có chứng minh đổi chỗ–quy nạp đầy đủ; chi phí đếm theo phép heap dùng lại ở Bài 12; DEFLATE (RFC 1951) và HPACK (RFC 7541) dùng mã Huffman (§2.2). Đề cương có hoạt động "cài đặt Huffman".
  - B2: **mã số học với số thực** (Thuật toán 10.32), vòng đầy đủ ở mạch 4. Lý do: là lời giải duy nhất của B2 trong NG Chương 5 (tr. 96–104); có bất biến khoảng lồng nhau (Mệnh đề 10.31), định lý độ dài $I(x)\le\lambda<I(x)+2$ (Định lý 10.34) có chứng minh đầy đủ; ví dụ "BILL GATES" của NG tính tay được.
- **Chuỗi cải tiến** (bước 9, vòng ngắn; mỗi bước mở bằng một giới hạn đánh số của bước trước):
  - B1 (mạch 3): **G1** Huffman tĩnh cần hai lượt đọc và một đầu mục chứa bảng tần suất: mô hình bậc 0 cần 256 byte đầu mục, bậc 1 cần 65 536 byte; nếu bậc 1 chỉ bớt thêm 5 % số byte so với bậc 0 thì tệp phải dài hơn 1 305 600 byte mới bù được 65 280 byte đầu mục chênh lệch [tính lại ✓]; trang `pack(1)` ghi "it is usually not worthwhile to pack files smaller than three blocks" vì cây giải mã đứng đầu tệp nén → **Huffman thích nghi** (biến thể NG Chương 4, tr. 66–95): tính chất anh em, tăng–đổi, `ESCAPE`/`EOS`, co trọng số và dựng lại.
  - B2 (mạch 5): **G2** số chữ số của cận khoảng tăng theo độ dài thông điệp: "BILL GATES" đã cần 10 chữ số thập phân, tức 32 bit, cho độ rộng $4\cdot10^{-10}$ [tính lại ✓]; một thông điệp vài nghìn ký hiệu vượt mọi kiểu số thực phần cứng → **mã số học nguyên với thanh ghi hữu hạn** (NG tr. 100–104; EE3 trang chiếu 10–16): chuẩn hóa ba nhánh, bit chờ, giải mã nguyên, kết thúc dòng.
  - Giới hạn giữa hai bài toán (nối mạch 3 sang mạch 4): **Hệ quả 10.19** chỉ bảo đảm $\bar\ell<H+1$; mỗi ký hiệu tốn ít nhất 1 bit, nên "bảy chữ A và ký hiệu kết thúc" với $P(\mathrm A)=0{,}9$ tốn 8 bit Huffman trong khi $I(x)\approx4{,}386$ bit [tính lại ✓]. Đây là lý do B2 là bài toán riêng (Ví dụ 10.5 ở Mục 1, nhắc lại ở đầu Mục 4).
  - Ngoài phạm vi, chỉ nêu ở Đọc thêm hoặc một câu: mã Huffman giới hạn độ dài (RFC 1951 §3.2.1 nói có giới hạn), mã ANS/FSE (RFC 8878 §4.1), ngưỡng Fibonacci của cây thích nghi.
- **Thuật toán phụ trợ**: Shannon–Fano chỉ còn một đoạn trong phần ý tưởng của Mục 2 (89 bit trên A–E, chia từ trên xuống, so với Huffman ghép từ dưới lên) [tính lại ✓]; dựng mã từ bộ độ dài (cách dựng trong chứng minh Kraft (b), trùng thuật toán ba bước của RFC 1951 §3.2.2, kiểm trên 5 bộ độ dài [tính lại ✓]) là một phần của chứng minh, không có khối thuật toán riêng.
- **Ví dụ xuyên suốt** (VP-DSFA-6; giữ từ ghi chú cũ, gọi bằng tên đối tượng):
  - "thông điệp A–E" (NG Chương 3): A 15, B 7, C 6, D 6, E 5, $n=39$. Dãy số bit: ASCII 312; mã 3 bit 117; độ dài Shannon 102; Shannon–Fano 89; Huffman 87; lượng tin $I(x)\approx85{,}25$; $H\approx2{,}186$ bit/ký hiệu [tính lại ✓]. Dùng ở Mục 1 (đặc tả), Mục 2 (Kraft, entropy, chạy tay, tối ưu), Tóm tắt.
  - "bảy chữ A và ký hiệu kết thúc" ($P(\mathrm A)=0{,}9$, $P(\mathrm{END})=0{,}1$): khoảng $[0{,}43046721;\,0{,}4782969)$, $I\approx4{,}386$; mã của Định lý 10.34 `011101` (6 bit), mã ngắn nhất trong khoảng `01110` (5 bit), Huffman 8 bit [tính lại ✓]. Dùng ở Mục 1 (dẫn B2) và Mục 4.
  - "BILL GATES" (NG tr. 97–99): khoảng cuối $[0{,}2572167752;\,0{,}2572167756)$, $w=4\cdot10^{-10}$, $I\approx31{,}22$ bit; Huffman 32 bit, $\lambda=33$ [tính lại ✓]. Dùng ở Mục 4 (mã hóa, giải mã) và Mục 5 (thanh ghi năm chữ số).
  - "cây năm lá A1, B2, C2, D2, E10" (NG Hình 4.2, tr. 70) cho Huffman thích nghi; "vết 16 bit cbb" ($f=(1,2,7)$, $N=10$; dòng `011001`) cho Mục 5 [tính lại ✓].
- **Độ dài dự kiến**: khoảng 13 650 từ phần chữ (`wc -w`, không tính khối mã; nhắm 12 000–16 000, trần 20 000), giảm từ 30 453 (§7.2). Khối mã khoảng 200 dòng, tính riêng.
- **Trang chiếu**: 66 trang giảng (trần 72) + 13 trang recitation (trần 14); 6 mạch (§4.2). Tên tệp deck giữ: `lecture-10-nen-du-lieu-khong-mat-thong-tin.html` (NT-DSFA-16(g)).
- **Đánh số**: đánh lại nhưng **giữ số cũ cho 32 khối có tên** (10.1–10.5, 10.12–10.19, 10.21–10.27, 10.30–10.41), vì Bài 01, 11, 12, 13 trích các số này (§7.3). Chỉ 10.6–10.11, 10.20, 10.28, 10.29 đổi nghĩa; không số nào được trích ngoài Bài 10 thuộc nhóm đổi, trừ Định nghĩa 10.11 (Bài 11 trích một lần → 10.7).

## 1. Tên bài, câu hỏi trung tâm, đối tượng

### 1.1 Tên bài và câu hỏi trung tâm (dòng đi vào ghi chú; `no-ai-slop` Edit)

- Tiêu đề cấp một: `# Bài 10 — Nén dữ liệu không mất thông tin` (giữ tên trong `sources/source.md`, `NGUYEN-TAC-HOC-PHAN.md` mục 0 và tên tệp deck; toàn tiếng Việt, VP-DSFA-10).
- Câu hỏi trung tâm (một câu, một ý; chỉ dùng từ sinh viên có trước bài, VP25):

  > Khi biết ký hiệu nào hay gặp, một tệp có thể ghi bằng ít bit nhất là bao nhiêu mà vẫn đọc lại đúng từng ký hiệu?

  Tránh "entropy", "mã tiền tố", "mô hình" (thuật ngữ mới của bài). Số liệu (A–E: 312 bit ASCII, 117 bit mã 3 bit, 87 bit Huffman [tính lại ✓]) vào đoạn mở Mục 1, không vào câu hỏi.
- Đối tượng của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu):
  - mã mà không từ mã nào là phần đầu của từ mã khác, vẽ thành cây, và giới hạn của độ dài các từ mã;
  - lượng tin của một thông điệp, đo bằng bit, làm cận dưới cho mọi mã như vậy;
  - thuật toán Huffman ghép dần hai ký hiệu ít gặp nhất, cho mã ngắn nhất khi bảng tần suất cố định;
  - cây Huffman cập nhật sau từng ký hiệu, để nén một lượt mà không gửi bảng tần suất;
  - mã số học biểu diễn cả thông điệp bằng một khoảng con của $[0;1)$, cài bằng số nguyên có số bit cố định.

### 1.2 Thuật toán chính, cải tiến và giới hạn nối các bước

| Bài toán | Thuật toán | Vai | Giới hạn mở bước sau |
|---|---|---|---|
| B1 | **Huffman tĩnh** (Thuật toán 10.14) | chính | G1: hai lượt và đầu mục (256 B bậc 0; 65 536 B bậc 1; `pack(1)`) |
| B1 | **Huffman thích nghi** (Thuật toán 10.23 tăng–đổi; 10.26 mã/giải mã; 10.28 co và dựng lại) | cải tiến | nối sang B2: mỗi ký hiệu ít nhất 1 bit (Hệ quả 10.19; bảy chữ A: 8 bit so với 4,386) |
| B2 | **Mã số học với số thực** (Thuật toán 10.32) | chính | G2: số chữ số tăng theo độ dài thông điệp (BILL GATES: 10 chữ số, 32 bit) |
| B2 | **Mã số học nguyên** (Thuật toán 10.37 mã hóa một ký hiệu; 10.40 giải mã và kết thúc) | cải tiến | ngoài phạm vi: mô hình bậc cao, ANS (Đọc thêm, một câu) |

## 2. Hai bài toán: đặc tả, ví dụ, ứng dụng, tính chất (bước 1–4)

### 2.1 Đặc tả và ví dụ (Mục 1 của ghi chú)

Mục 1 mở bằng Ví dụ 10.1 (thông điệp A–E: 312 bit ASCII, 117 bit mã 3 bit [tính lại ✓]), rồi các khái niệm chung cho cả hai bài toán, giữ số cũ: Định nghĩa 10.1 (mã ký hiệu, giải mã duy nhất; phản ví dụ $\mathrm a=1$, $\mathrm b=01$, $\mathrm c=101$, $\mathrm d=011$: chuỗi `1011` đọc được thành aba, ad, ca [tính lại ✓], CMU trang chiếu 22); Mệnh đề 10.2 (không mã nào rút ngắn mọi thông điệp; $n=3$: 8 chuỗi, 7 chuỗi ngắn hơn [tính lại ✓]); Ví dụ 10.2 (chữ 'u': $6{,}64$ bit khi mô hình không nhìn ký tự trước gán xác suất $0{,}01$, $0{,}074$ bit khi ký tự trước là 'q' và xác suất là $0{,}95$ [tính lại ✓]; NG tr. 21); Định nghĩa 10.3 (mô hình tĩnh, thích nghi, bậc; bộ mã); Nhận xét 10.4 (bốn thành phần dùng chung của một giao thức nén, NG Hình 2.3, tr. 25: "Update Model has to work exactly the same way for both"); Định nghĩa 10.5 (mã tiền tố và cây mã, chuyển từ Mục 2 cũ lên, cần cho đặc tả B1) với Ví dụ 10.3 (mã Huffman A–E `0,100,101,110,111`, Shannon–Fano `00,01,10,110,111`; `0101100111` → ACBE [tính lại ✓]).

**B1. Mã tiền tố tối ưu (Định nghĩa 10.6, mới).**
- Đầu vào: bảng chữ cái $\Sigma$ có $k\ge2$ ký hiệu; số lần xuất hiện $f_s\ge0$ của mỗi ký hiệu (mô hình tĩnh bậc 0, Định nghĩa 10.3).
- Đầu ra: một mã tiền tố $c:\Sigma\to\{0,1\}^+$ (Định nghĩa 10.5) cực tiểu $\mathrm{cost}(c)=\sum_s f_s\,\ell_s$ với $\ell_s=|c(s)|$; tương đương, một cây mã cực tiểu $\mathrm{cost}(T)=\sum_s f_s\,\mathrm{độ\ sâu}_T(s)$. Gọi mã đó là **mã tiền tố tối ưu**.
- Giới hạn: thời gian $O(k\log k)$ cho $k$ ký hiệu; bảng tần suất phải đến bộ giải mã (đầu mục) — giới hạn này mở G1.
- Ví dụ (bước 2): A–E với bốn mã có tổng 117, 102, 89, 87 bit [tính lại ✓] (bảng một hàng mỗi mã); câu hỏi "87 có nhỏ nhất không" được trả lời ở Định lý 10.18.
- Ứng dụng (bước 3): U1–U3, U6 (§2.2).

**B2. Mã cả một thông điệp (Định nghĩa 10.8, mới; sau Định nghĩa 10.7 tự thông tin và entropy, số cũ 10.11).**
- Định nghĩa 10.7 (chuyển lên Mục 1): $I(s)=-\log_2p_s$; $I(x)=\sum_t I(x_t)$ dưới mô hình độc lập cùng phân phối; $H(P)=\sum_sp_sI(s)$; độ dài trung bình $\bar\ell=\sum_sp_s\ell_s$. Ví dụ 10.4 (cũ 10.5): A–E $I(x)\approx85{,}247$, $H\approx2{,}186$; ba phân phối CMU trang chiếu 14: $2{,}25$; $2$; $1{,}31$ [tính lại ✓].
- Đầu vào: thông điệp $x=x_1\cdots x_n$ kết thúc bằng ký hiệu `EOS`; mô hình $P$ (xác suất từng ký hiệu, có thể đổi theo vị trí) mà bộ mã và bộ giải mã cùng biết.
- Đầu ra: một chuỗi bit $c(x)$ sao cho tập các $c(x)$ là mã tiền tố trên tập thông điệp, và $|c(x)|\le I(x)+\text{hằng số}$.
- Giới hạn: mỗi ký hiệu $O(1)$ phép tính số nguyên trên thanh ghi cố định (mở G2); không đòi mỗi ký hiệu một từ mã nguyên bit.
- Ví dụ (bước 2): Ví dụ 10.5 (mới, số từ Ví dụ 10.19 cũ) "bảy chữ A và ký hiệu kết thúc": Huffman cho A và END mỗi ký hiệu 1 bit, tổng 8 bit; $I(x)\approx4{,}386$ bit [tính lại ✓]. Thêm một dòng: $p=0{,}999$ lặp 1 000 lần có $I\approx1{,}44$ bit (CMU trang chiếu 37) [tính lại ✓].
- Ứng dụng (bước 3): U4, U5 (§2.2).

### 2.2 Ứng dụng thực (bước 3; tài liệu chính thức đã mở 2026-12-23; chỉ tả đúng điều tài liệu nói, không dẫn số hiệu năng)

| Mã | Hệ thống | Vai trò của thuật toán (đúng lời tài liệu) | Nguồn |
|---|---|---|---|
| U1 | DEFLATE (định dạng của gzip, zlib, PNG), RFC 1951 | §3.2.1: "Given an alphabet with known symbol frequencies, the Huffman algorithm allows the construction of an optimal prefix code"; §3.2.2: mã trong DEFLATE được xác định chỉ bằng dãy độ dài từ mã ("this is sufficient to determine the actual codes"), dựng bằng thuật toán ba bước `bl_count`/`next_code`; §3.2.7: khối mã động gửi độ dài từ mã ở đầu khối. Khớp B1, cách dựng của Định lý 10.11(b) (độ dài A–E $(1,3,3,3,3)$ cho đúng `0,100,101,110,111` [tính lại ✓]) và đầu mục ở G1. | https://www.rfc-editor.org/rfc/rfc1951 |
| U2 | HPACK (nén đầu mục HTTP/2), RFC 7541 | §5.2: chuỗi có bit H = 1 được mã "with the Huffman code defined in Appendix B"; Phụ lục B: bảng "generated from statistics obtained on a large sample of HTTP headers", "a canonical Huffman code"; bảng cố định trong đặc tả, hai phía không gửi đầu mục. Khớp mô hình tĩnh dùng chung (Định nghĩa 10.3). Bảng có 257 từ mã, tổng Kraft đúng bằng 1, độ dài 5–30 bit [tính lại ✓ từ văn bản RFC]. | https://www.rfc-editor.org/rfc/rfc7541 |
| U3 | Zstandard, RFC 8878 | §4.2.1: literal được mã bằng mã tiền tố mô tả qua trọng số; "This specification limits the maximum code length to 11 bits"; §4.2.1.3: "Symbols are sorted by Weight". Dùng ở Đọc thêm (độ dài bị giới hạn, ngoài phạm vi). §4.1: "FSE … is an entropy codec based on [ANS]" — không gọi FSE là mã số học. | https://www.rfc-editor.org/rfc/rfc8878 |
| U4 | LZMA (7-Zip, xz), đặc tả của I. Pavlov | "LZMA algorithm uses Range Encoding … as entropy coding method"; bộ giải mã giữ `Range` và `Code` 32 bit, `Normalize()` đọc thêm một byte khi `Range` < $2^{24}$; "The Range Decoder increases estimated probability of the symbol that was decoded" (mô hình thích nghi). Khớp Mục 5 (thanh ghi hữu hạn, chuẩn hóa) và Nhận xét 10.4 (cập nhật mô hình giống nhau hai phía). | `DOC/lzma-specification.txt` của LZMA SDK (bản 2015-06-14), https://raw.githubusercontent.com/jljusten/LZMA-SDK/master/DOC/lzma-specification.txt (bản sao trên GitHub của SDK; tác tử soạn ghi nguồn là "LZMA specification, I. Pavlov") |
| U5 | AV1, đặc tả AOMedia, chương "Parsing process for symbol decoder" | Bộ giải mã ký hiệu nhận "an array cdf … which specifies the cumulative distribution for a symbol with N possible values" và "also modifies the input array cdf to adapt the probabilities to the content of the stream"; khoảng giữ trong `SymbolRange` 16 bit, chuẩn hóa bằng phép dịch; xác suất tích lũy nhân $2^{15}$ (mục "Terms": "CDF: Cumulative distribution function representing the probability times 32768"). Khớp Định nghĩa 10.30 (xác suất tích lũy) và Mục 5 (số đếm nguyên, thanh ghi cố định). | https://aomediacodec.github.io/av1-spec/ (nguồn `09.parsing.process.md` trong kho `AOMediaCodec/av1-spec`) |
| U6 | `compact(1)`, 4.3BSD (1985) | "Compact compresses the named files using an adaptive Huffman code … Each time a byte is read, it is encoded immediately according to the current prefix code … an optimal Huffman code for the set of frequencies seen so far … unnecessary to prepend a decoding tree … since the encoder and the decoder start in the same state and stay synchronized." Khớp Mục 3 (Định lý 10.25, Mệnh đề 10.27). Ứng dụng lịch sử; ghi chú nói rõ đây là công cụ Unix cũ, không phải hệ thống đang dùng. | https://www.retro11.de/ouxr/43bsd/usr/man/mano/compact.1 |
| U7 | `pack(1)` (illumos, kế thừa System V) | "pack uses Huffman (minimum redundancy) codes on a byte-by-byte basis"; "Because a decoding tree forms the first part of each .z file, it is usually not worthwhile to pack files smaller than three blocks, unless the character frequency distribution is very skewed". Dùng mở G1 (đầu mục). Không dẫn "60-75%" (số hiệu năng). | https://illumos.org/man/1/pack |

Ghi rõ: Huffman thích nghi không có hệ thống đang dùng nào công bố tài liệu; ngoài `compact(1)` (U6, lịch sử) chỉ dùng NG làm ví dụ giáo trình (VP6). Không dẫn JPEG ITU-T T.81 (trang W3C trả 403, chưa kiểm được lời văn; tác tử soạn không tự thêm). Không dẫn tỷ lệ nén của bất kỳ hệ thống nào.

### 2.3 Tính chất của bài toán (bước 4; đặt đầu mục thuật toán chính, có chứng minh)

| Mã | Tính chất | Đặt ở | Chứng minh |
|---|---|---|---|
| T0 | **Mệnh đề 10.2** (giữ số): không mã giải mã duy nhất nào làm ngắn mọi thông điệp độ dài $n$; nén chỉ có lợi khi mô hình gán xác suất lệch. | Mục 1.1 (chung cho B1, B2; Bài 11 trích 8 lần) | Đầy đủ, Dirichlet ($2^n$ chuỗi, $2^n-1$ chuỗi ngắn hơn). |
| T1 | **Mệnh đề 10.9** (cũ 10.6): (a) mã tiền tố ⇔ đơn ánh và các từ mã đúng là các lá của cây mã; (b) mã tiền tố thì giải mã duy nhất; (c) giải mã tức thời bằng cách đi từ gốc theo từng bit (giữ ba phần của bản cũ). | đầu Mục 2.1 | Đầy đủ, ngắn (đọc theo cây). |
| T2 | **Định lý 10.11** (Kraft, cũ 10.9; khoảng mã Định nghĩa 10.10 cũ 10.7): (a) mã tiền tố thì $K=\sum_s2^{-\ell_s}\le1$; (b) mọi bộ độ dài có $K\le1$ dựng được mã tiền tố (sắp tăng, $z_i=\sum_{j<i}2^{-\ell_j}$). Bổ đề 10.8 cũ (tiền tố ⇔ khoảng mã rời nhau) thành bước 1 của chứng minh. Bất đẳng thức McMillan (Nhận xét 10.10 cũ) thành một câu sau định lý, không khối. | Mục 2.1 | Đầy đủ, rút từ năm bước còn ba. Ví dụ 10.6 (cũ 10.4): $K(1,1,2)=1{,}25$; $K(1,3,3,3,3)=1$; $K(2,2,2,3,3)=1$; $K(2,3,3,3,3)=0{,}75$; dựng `00,010,011,100,101` [tính lại ✓]. Phản ví dụ cạnh phát biểu: mã `1,01,101,011` có $K=1$ nhưng không giải mã duy nhất [tính lại ✓] — $K\le1$ không đủ để một mã cho sẵn là tiền tố. |
| T3 | **Định lý 10.12** (giữ số): mọi mã tiền tố có $\bar\ell\ge H(P)$, dấu bằng khi và chỉ khi $p_s=2^{-\ell_s}$. | Mục 2.1 | Đầy đủ, bốn bước ($\ln\xi\le\xi-1$ và Kraft). Phản ví dụ cho giả thiết "tiền tố": mã `0,01,10,11` trên $(1/2,1/4,1/8,1/8)$ có $\bar\ell=1{,}5<H=1{,}75$, $K=1{,}25$ [tính lại ✓]. |
| T4 | **Định lý 10.13** (giữ số): độ dài Shannon $\ell_s=\lceil I(s)\rceil$ cho mã tiền tố với $H\le\bar\ell<H+1$. | Mục 2.1 | Đầy đủ, ba dòng (Kraft (b)). Ví dụ 10.7 (cũ 10.6): A–E độ dài $(2,3,3,3,3)$, 102 bit; $85{,}25\le102<124{,}25$ [tính lại ✓]. |
| T5 | B2: mọi mã tiền tố trên các thông điệp độ dài $n$ có $\mathbb E\,\lvert c(x)\rvert\ge nH$ (Định lý 10.12 áp cho bảng chữ cái gồm các thông điệp) — câu nối, không khối mới. | đầu Mục 4 | Một dòng: thông điệp độ dài $n$ là một "ký hiệu" có entropy $nH$ dưới mô hình độc lập. |

## 3. Thuật toán (bước 5–8 cho thuật toán chính; vòng rút gọn cho cải tiến)

Tên hàm con viết hoa có gạch nối, dùng chung với tên hàm Python (`lay_dinh` ↔ LẤY-ĐỈNH) và với nhãn bước trong bảng vết và chứng minh (GC29). Các phép heap dùng đúng tên của Bài 12 (VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO; "cấu trúc heap", VP-DSFA-9), vì Bài 12 dòng 31 trích Thuật toán 10.14 cho ba phép này.

### 3.1 Huffman tĩnh — chính, B1 (Mục 2.2–2.3; NG Chương 3 tr. 34–37, 52–54; CMU trang chiếu 18–24; EE1 trang chiếu 18)

- **Ý tưởng.** Trong cây tối ưu, hai ký hiệu ít gặp nhất nằm sâu nhất và là anh em; ghép chúng thành một "ký hiệu" mới có số đếm bằng tổng, rồi lặp lại trên bảng chữ cái ít hơn một ký hiệu. Đoạn so sánh (một đoạn, không khối, không ví dụ riêng): Shannon–Fano (NG tr. 32–33) chia bảng thành hai nửa gần bằng nhau **từ trên xuống** và cho 89 bit trên A–E; Huffman ghép **từ dưới lên** và cho 87 [tính lại ✓]. Quyết định ở ghép là lấy hai nút nhẹ nhất; đó là phép cần một cấu trúc heap nhỏ nhất.
- **Giả mã (Thuật toán 10.14, giữ số).**
  - HUFFMAN$(\Sigma,f)$: VUN-HEAP các lá $(f_s,s)$ → lặp $k-1$ lần: $a\gets$ LẤY-ĐỈNH, $b\gets$ LẤY-ĐỈNH, ĐẨY-VÀO GHÉP$(a,b)$ → gốc $T\gets$ LẤY-ĐỈNH → $\ell\gets$ ĐỘ-SÂU-LÁ$(T)$ → trả DỰNG-MÃ$(\ell)$.
  - GHÉP$(a,b)$: nút trong trọng số $w_a+w_b$, hai con $a,b$.
  - ĐỘ-SÂU-LÁ$(T)$: duyệt cây, độ sâu mỗi lá.
  - DỰNG-MÃ$(\ell)$: cách dựng của chứng minh Định lý 10.11(b): sắp ký hiệu theo (độ dài, thứ tự chữ cái), từ mã thứ $i$ là $\ell_i$ bit đầu của $z_i=\sum_{j<i}2^{-\ell_j}$. Trùng thuật toán ba bước của RFC 1951 §3.2.2 (kiểm trên ví dụ ABCDEFGH của RFC và bốn bộ độ dài khác [tính lại ✓]); trên A–E cho đúng mã của NG `0,100,101,110,111` [tính lại ✓]. Lý do chọn: mã do hai phía dựng chỉ từ độ dài, không phụ thuộc cách vẽ cây; nối Kraft với DEFLATE.
  - Khóa của heap là (trọng số, số thứ tự nút); quy tắc phá hòa ghi trong giả mã. Khoảng 12 dòng.
- **Chạy tay (Ví dụ 10.8, ngay sau giả mã; fragment trên deck).** A–E, lá đánh số theo thứ tự E, D, C, B, A của NG Hình 3.3: lượt ghép $(5,6)\to11$ (E, D), $(6,7)\to13$ (C, B), $(11,13)\to24$, $(15,24)\to39$ [tính lại ✓]; bảng một hàng mỗi lượt với nội dung heap trước lượt; cột cuối "độ sâu" A 1, còn lại 3; DỰNG-MÃ cho `0,100,101,110,111`; tổng 87 bit. Một câu: lá đánh số theo A…E thì lượt đầu ghép (E, C), lượt hai (D, B), cùng độ sâu, cùng mã sau DỰNG-MÃ [tính lại ✓]. Nhãn bước: "lấy hai đỉnh", "ghép", "đẩy vào".
- **Cài đặt (bước 7).** Khối Python 20–25 dòng dùng `heapq` (`vun_heap`, `lay_dinh`, `day_vao` bọc `heapify`, `heappop`, `heappush`), `ghep`, `do_sau_la`, `dung_ma`. Trên deck: điểm cần chú ý (khóa phá hòa phải khác nhau để không so sánh hai cây; trường hợp biên $k=1$).
- **Bất biến.** Sau mỗi lượt, các nút trong heap là gốc của một rừng; tồn tại một cây tối ưu chứa mọi cây con của rừng (dạng vòng lặp của chứng minh Định lý 10.18). Nêu trong ghi chú như hệ quả của Bổ đề 10.16–10.17, không thêm khối.
- **Kết quả (giữ số và nội dung).** Ví dụ 10.9 (đổi A với E: 107 bit, $\Delta=(15-5)(3-1)=20$ [tính lại ✓]) dẫn phép đổi; Bổ đề 10.15 (cây tối ưu là cây đầy đủ; chứng minh một đoạn: nút trong một con thì co lại được, chi phí giảm ngặt khi có $f_s>0$ bên dưới); Bổ đề 10.16 (hai ký hiệu nhẹ nhất là anh em sâu nhất; chứng minh đổi chỗ, rút từ sáu bước còn bốn); Bổ đề 10.17 (co một cặp anh em: $\mathrm{cost}(T)=\mathrm{cost}(T')+f_a+f_b$); **Định lý 10.18** (Huffman tối ưu; quy nạp theo $k$, đầy đủ); **Hệ quả 10.19** ($H\le\bar\ell<H+1$); Ví dụ 10.10 ($2{,}186\le2{,}231<3{,}186$; dư $1{,}75$ bit trên 39 ký hiệu [tính lại ✓]).
- **Chi phí (Mệnh đề 10.20, mới; thay Nhận xét 10.20 cũ).** Mô hình: đếm phép heap và phép so sánh. VUN-HEAP $O(k)$; $2(k-1)$ LẤY-ĐỈNH và $k-1$ ĐẨY-VÀO, mỗi phép $O(\log k)$ (A–E: 4 lượt, 8 LẤY-ĐỈNH, 4 ĐẨY-VÀO; $k=257$: 256, 512, 256 [tính lại ✓]); ĐỘ-SÂU-LÁ $O(k)$; DỰNG-MÃ $O(k\log k)$ do sắp xếp. Tổng dựng mã $O(k\log k)$ trong mọi trường hợp (xấu nhất = trung bình; không khấu hao). Cả quy trình nén: $O(n+k\log k+\mathrm{cost}(T))$, hai lượt đọc; bộ nhớ $2k-1$ nút. Chứng minh: đếm, đầy đủ. Cài bằng quét mảng (NG tr. 54) tốn $O(k^2)$ — một câu.
- **Trường hợp biên.** $k=1$: một từ mã 1 bit (cây đầy đủ không tồn tại); $f_s=0$: bỏ ký hiệu khỏi bảng (DEFLATE: độ dài 0, RFC 1951 §3.2.2 "Codes that are never used (which have a bit length of zero) must not be assigned a value").
- **Trong thực hành.** Mục 2 không có khối "Trong thực hành" (giữ số 10.21–10.27 cho Mục 3); DEFLATE và HPACK đã ở bảng ứng dụng Mục 1, đầu mục mở Mục 3.

### 3.2 Huffman thích nghi — cải tiến G1, B1 (Mục 3; NG Chương 4 tr. 66–95)

- **Giới hạn mở (G1).** Đầu mục và hai lượt (§0); `pack(1)` (U7). Ví dụ 10.11 (giữ số): danh sách nút của cây A1, B2, C2, D2, E10, vị trí #1–#9, trọng số $1,2,2,2,3,4,7,10,17$; quy ước bit E `0`, D `100`, C `101`, B `110`, A `111` [tính lại ✓].
- **Ý tưởng.** Cả hai phía bắt đầu từ cùng cây và cùng tăng số đếm sau mỗi ký hiệu (Nhận xét 10.4); thay vì dựng lại cây (Thuật toán 10.14, $O(k\log k)$ mỗi ký hiệu), sửa cây cục bộ sao cho nó vẫn là cây Huffman của các số đếm mới. Điều kiện kiểm được cục bộ là tính chất anh em.
- **Định nghĩa 10.21, Định lý 10.22 (giữ số).** Tính chất anh em: danh sách nút theo vị trí có trọng số không giảm và các cặp vị trí $(2i-1,2i)$ là anh em. Định lý 10.22: cây có trọng số là cây Huffman ⇔ có tính chất anh em. Chứng minh: chiều ⇒ đầy đủ ngắn; chiều ⇐ rút từ năm bước còn ba (quy nạp: hai nút đầu là anh em nhẹ nhất → Bổ đề 10.17). Phản ví dụ cạnh định nghĩa: cây A1 | (B2 | (C2, D2)) không có tính chất anh em, chi phí 17 so với Huffman 14 [tính lại ✓].
- **Giả mã (Thuật toán 10.23, giữ số).** CẬP-NHẬT-CÂY$(v)$: lặp khi $v$ chưa là gốc: $\hat v\gets$ NÚT-CUỐI-KHỐI$(w_v)$ (nút có vị trí lớn nhất trong các nút cùng trọng số); nếu $\hat v\ne v$ thì ĐỔI-NÚT$(v,\hat v)$ (đổi hai cây con, giữ vị trí); $w_v\gets w_v+1$; $v\gets$ cha$(v)$; cuối cùng tăng gốc. Khoảng 9 dòng.
- **Chạy tay (Ví dụ 10.12, 10.13, giữ số; fragment trên deck).** A 1→2: không đổi, danh sách $2,2,2,2,4,4,8,10,18$; A 2→3: đổi A với D, $2,2,2,3,4,5,9,10,19$; A 3→4: không đổi, $2,2,2,4,4,6,10,10,20$; A 4→5: đổi A với nút trong (D, B), rồi nút #7 với E; độ dài mới A 2, B 4, C 3, D 4, E 1, tổng Kraft 1 [tính lại ✓]. Hình: giữ `note-tang-doi-a.svg`, `tang-doi-a-lan-2-trang-chieu.svg`, `tang-doi-a-lan-4-trang-chieu.svg`. Nhãn bước: "tìm cuối khối", "đổi", "tăng", "lên cha".
- **Bất biến (Bổ đề 10.24, Định lý 10.25, giữ số).** Bổ đề 10.24: nút cuối khối $\hat v$ của $v$ không là tổ tiên, cũng không là hậu duệ thực sự của $v$ (giả thiết như bản cũ: mọi lá trọng số ≥ 1 trừ lá mới trọng số 0; mỗi nút đứng trước cha), nên ĐỔI-NÚT hợp lệ. Định lý 10.25: tăng–đổi giữ tính chất anh em; bất biến vòng lặp bốn điều của bản cũ (I1 trọng số không giảm theo vị trí; I2 cặp $\#(2j-1),\#2j$ là anh em; I3 nút trong khác $v$ bằng tổng hai con, $v$ nhỏ hơn đúng 1; I4 mỗi nút đứng trước cha); chứng minh khởi tạo–duy trì–kết thúc, rút còn khoảng 60 % độ dài; bỏ hai nhãn "Điều kiện áp dụng." (GC-DSFA-8), "Phạm vi." viết lại thành điều kiện dương. Bước "nếu gốc bằng $W_{\max}$ thì dựng lại" của Thuật toán 10.23 cũ chuyển vào MÃ-HÓA-THÍCH-NGHI (Thuật toán 10.26), để CẬP-NHẬT-CÂY chỉ làm một việc.
- **Ký hiệu mới và đồng bộ (Thuật toán 10.26, Mệnh đề 10.27, giữ số).** MÃ-HÓA-THÍCH-NGHI / GIẢI-MÃ-THÍCH-NGHI với `ESCAPE` (theo sau 8 bit ASCII) và `EOS`; THÊM-LÁ tách nút nhẹ nhất ở #1 thành nút trong có con cũ và lá mới trọng số 0 (NG tr. 82–83). Ví dụ 10.14 (giữ số): thêm E vào cây A1, B2, C2, D3: mã ESCAPE rồi `01000101` (ASCII 69); danh sách sau cập nhật $1,1,2,2,2,3,4,5,9$; E `111`, A `110` theo quy ước bit của Ví dụ 10.11 [tính lại ✓]. Mệnh đề 10.27: hai phía có cùng cây trước mỗi ký hiệu (quy nạp theo số ký hiệu; đầy đủ, ngắn).
- **Co và dựng lại (Thuật toán 10.28, cũ 10.29).** CO-VÀ-DỰNG-LẠI: khi gốc đạt $W_{\max}$ (NG: `0x8000` $=32\,768$, tr. 88), mỗi lá $\omega\gets\lfloor(\omega+1)/2\rfloor$ rồi gọi HUFFMAN (Thuật toán 10.14) trên các lá. Ví dụ 10.15 (cũ 10.16): A1, B3, C5, D7 → độ sâu D 1, C 2, A 3, B 3, gốc 16 [tính lại ✓]. Lý do phải dựng lại thay vì giữ hình dạng: Bài tập 10.5.
- **Chi phí (trong Mệnh đề 10.27 hoặc một đoạn ngay sau, không khối mới).** Mô hình: số nút trên đường đi. Mỗi ký hiệu: phát/đọc $\ell_s$ bit và $\le\ell_s+1$ lượt của CẬP-NHẬT-CÂY; NÚT-CUỐI-KHỐI $O(1)$ nếu giữ con trỏ tới cuối mỗi khối, $O(k)$ nếu quét danh sách như NG (một câu). Đường đi dài nhất $k-1$ nút (cây Fibonacci), nên xấu nhất mỗi ký hiệu $O(k)$ với con trỏ khối, $O(k^2)$ với quét danh sách. Khấu hao dựng lại: sau khi co, gốc $\le(W_{\max}+k)/2$; với $k\le258$ lá, gốc $\le16\,513$, nên giữa hai lần dựng lại có ít nhất $16\,255$ ký hiệu [tính lại ✓]; chi phí $O(k\log k)$ của một lần dựng lại chia đều cho các ký hiệu đó là $O(k\log k/W_{\max})$ mỗi ký hiệu. Chứng minh đầy đủ (đếm).
- **Trong thực hành (Nhận xét 10.29, mới).** `compact(1)` (U6) là bộ nén Huffman thích nghi một lượt không gửi cây; đồng bộ hai phía là điều kiện đúng duy nhất (Tình huống 10.3). Một câu về ngưỡng $W_{\max}$ và độ dài từ mã trong thanh ghi (chi tiết ở Đọc thêm, Nhận xét 10.43).

### 3.3 Mã số học với số thực — chính, B2 (Mục 4; NG tr. 96–99; EE3 trang chiếu 3–9; CMU trang chiếu 37–42)

- **Giới hạn mở (nối từ B1).** Hệ quả 10.19 và Ví dụ 10.5: mỗi ký hiệu ≥ 1 bit; nguồn nhị phân $P(0)=0{,}9$ có $H\approx0{,}469$ bit/ký hiệu [tính lại ✓]; $-\log_2(1/3)\approx1{,}585$, $-\log_20{,}9\approx0{,}152$ (Huffman tốn gấp $6{,}6$ lần lượng tin cho chữ A) [tính lại ✓].
- **Ý tưởng.** Gán cho mỗi thông điệp một khoảng con của $[0;1)$ có độ rộng đúng bằng xác suất của nó; các khoảng của các thông điệp cùng độ dài rời nhau. Một số nhị phân ngắn nằm trong khoảng đủ để nhận ra thông điệp; số bit cần khoảng $-\log_2(\text{độ rộng})=I(x)$.
- **Định nghĩa 10.30 (giữ số).** Xác suất tích lũy $F(s)=\sum_{s'<s}p_{s'}$; khoảng chuỗi $[a_t;a_t+w_t)$ với $a_t=a_{t-1}+w_{t-1}F(x_t)$, $w_t=w_{t-1}p_{x_t}$.
- **Giả mã (Thuật toán 10.32, giữ số).** MÃ-HÓA-SỐ-HỌC: $a\gets0$, $w\gets1$; với mỗi ký hiệu THU-HẸP$(a,w,s)$; cuối cùng CHỌN-ĐIỂM$(a,w)$: $\lambda=\lceil-\log_2w\rceil+1$, phát $\lambda$ bit đầu của trung điểm $a+w/2$. GIẢI-MÃ-SỐ-HỌC: $\zeta\gets$ số đọc được; lặp TÌM-KÝ-HIỆU$(\zeta)$ (ký hiệu $s$ có $F(s)\le\zeta<F(s)+p_s$), $\zeta\gets(\zeta-F(s))/p_s$, dừng ở `EOS`. Khoảng 12 dòng.
- **Chạy tay (Ví dụ 10.16, 10.17, cũ 10.17, 10.18; fragment).** BILL GATES (NG tr. 97 bảng mô hình: A ∈ $[0{,}1;0{,}2)$, L có xác suất $0{,}2$): $a$ qua các bước $0{,}2$; $0{,}25$; $0{,}256$; $0{,}2572$; …; $a_{10}=0{,}2572167752$, $w_{10}=4\cdot10^{-10}$ [tính lại ✓]; giải mã: $\zeta$ qua $0{,}2572167752$; …; $0{,}6083876$; $0{,}041938$; …; $0$ [tính lại ✓]. Nhãn bước: "thu hẹp", "tìm ký hiệu", "đưa về $[0;1)$".
- **Bất biến (Mệnh đề 10.31, giữ số; Bài 13 dàn ý dòng 214 trích "phân hoạch").** Sau $t$ ký hiệu: (a) các khoảng lồng nhau; (b) $w_t=P(x_1\cdots x_t)$; (c) các khoảng của mọi chuỗi độ dài $t$ phân hoạch $[0;1)$. Quy nạp theo $t$, đầy đủ.
- **Kết quả.** Mệnh đề 10.33 (giữ số): thông điệp kết thúc bằng `EOS` cho các khoảng rời nhau giữa các độ dài; phản ví dụ $P(\mathrm A)=0{,}9$, `EOS` $0{,}1$: A EOS → $[0{,}81;0{,}9)$; A EOS A EOS → $[0{,}8829;0{,}891)$ nằm trong khoảng trước; không có `EOS` thì A và AA lồng nhau [tính lại ✓]. Ví dụ 10.18 (cũ 10.19): bảy chữ A + END, khoảng $[0{,}43046721;0{,}4782969)$, $\lambda=6$, trung điểm cho `011101`; `01110` 5 bit cũng nằm trong khoảng; `0111` có khoảng mã $[0{,}4375;0{,}5)$ vượt cận trên [tính lại ✓]. **Định lý 10.34** (giữ số; Bài 11 trích 4 lần): khoảng mã của $\lambda$ bit đầu của trung điểm nằm trong khoảng chuỗi, nên mã là mã tiền tố trên các thông điệp và $I(x)\le\lambda<I(x)+2$; đầy đủ. **Hệ quả 10.35** (giữ số): $nH\le\mathbb E\lambda<nH+2$.
- **Chi phí.** Mô hình: số phép tính số học. $n$ lần THU-HẸP, mỗi lần một nhân, một cộng; nhưng $a$, $w$ cần khoảng $I(x)$ bit chính xác, nên chi phí bit của phép nhân tăng theo độ dài thông điệp (G2). Giải mã: TÌM-KÝ-HIỆU $O(k)$ quét hoặc $O(\log k)$ tìm nhị phân trên $F$.
- **Trường hợp biên.** $p_s=0$ cho ký hiệu xuất hiện: khoảng rỗng, không mã được (nối Bổ đề 10.39 ở Mục 5).

### 3.4 Mã số học nguyên — cải tiến G2, B2 (Mục 5; NG tr. 100–104; EE3 trang chiếu 10–16)

- **Giới hạn mở (G2).** BILL GATES cần 10 chữ số thập phân, 32 bit [tính lại ✓]; số chữ số tăng tuyến tính theo $I(x)$.
- **Ý tưởng (Ví dụ 10.19, cũ 10.20, rút còn bảng mười hàng).** Khi chữ số đầu của `low` và `high` trùng nhau, chữ số đó không còn đổi: phát ra và dịch thanh ghi. Thanh ghi năm chữ số thập phân cho BILL GATES phát `2,5,(không),7,2,1,6,7,7,5` rồi `20`, dòng $0{,}25721677520$ [tính lại ✓] (NG tr. 101–102). Tràn dưới: `low`, `high` kẹt quanh trung điểm (ví dụ NG 40344/39810 → 43449/38100 ở bản thập phân; giữ một dòng).
- **Định nghĩa 10.36 (giữ số).** Thanh ghi $R$ bit `low`, `high`, $\mathrm{range}=\mathrm{high}-\mathrm{low}+1$; $Q=2^{R-2}$; ba trường hợp chuẩn hóa: nửa dưới (`high` $<2Q$), nửa trên (`low` $\ge2Q$), khoảng giữa ($Q\le$ `low`, `high` $<3Q$).
- **Giả mã (Thuật toán 10.37, giữ số).** MÃ-HÓA-KÝ-HIỆU-NGUYÊN$(s)$: THU-HẸP-NGUYÊN (`high` ← `low` + ⌊range·$G(s{+}1)$/N⌋ − 1, `low` ← `low` + ⌊range·$G(s)$/N⌋); CHUẨN-HÓA: lặp ba nhánh — nửa dưới: PHÁT-BIT(0); nửa trên: PHÁT-BIT(1), trừ $2Q$; khoảng giữa: $m\gets m+1$, trừ $Q$; rồi nhân đôi (`low` ← 2·low, `high` ← 2·high + 1). PHÁT-BIT$(b)$: phát $b$ rồi $m$ bit $1-b$, $m\gets0$. KẾT-THÚC-DÒNG: phát bit thứ hai của `low` rồi $m+1$ bit ngược. Khoảng 16 dòng (một trang; NT-DSFA-16 cho phép ≤ 20).
- **Chạy tay (Ví dụ 10.20, cũ 10.21; fragment).** "cbb", $f=(1,2,7)$ cho (a, b, c), $N=10$, $R=16$: sau c: `low`/`high` 19660/65535; sau b thứ nhất: 24247/33421, khoảng giữa ($m=1$); sau b thứ hai: 17561/21230, rồi nửa dưới (phát `01`), nửa trên (phát `1`), nửa dưới (phát `0`); kết thúc phát `01`; dòng `011001` $=0{,}390625\in[0{,}384;0{,}412)$ [tính lại ✓]. Bảng một hàng mỗi phép chuẩn hóa (7 hàng, bit dạng nhị phân 16 chữ số). Giải mã hai ký hiệu đầu: code $=25\,600$, count $=3$ → c; range $45\,876$, count $=1$ → b [tính lại ✓].
- **Kết quả.** Bổ đề 10.38 (giữ số): bit phát ra và bit chờ đúng (ánh xạ $\psi$ giữa thanh ghi và khoảng thực) — **giữ phát biểu và ý tưởng chứng minh ba dòng; chứng minh đầy đủ chuyển Đọc thêm**. Bổ đề 10.39 (giữ số, chứng minh đầy đủ): nếu $f_s\ge1$ và $N\le Q$ thì khoảng con nguyên khác rỗng (sau chuẩn hóa range $>Q$, nên ⌊range·$f_s$/N⌋ ≥ 1); phản ví dụ $N=20\,000$, $Q=16\,384$, range $16\,386$: $\lfloor16\,386/20\,000\rfloor=0$ [tính lại ✓]. Thuật toán 10.40 (giữ số): GIẢI-MÃ-NGUYÊN với TÌM-SỐ-ĐẾM (count $=\lfloor((\text{code}-\text{low}+1)N-1)/\text{range}\rfloor$), cùng THU-HẸP-NGUYÊN và CHUẨN-HÓA như bộ mã, đọc bit thay vì phát. Mệnh đề 10.41 (giữ số): bộ giải mã đồng bộ với bộ mã — ý tưởng chứng minh (cùng `low`, `high` sau mỗi ký hiệu; code luôn trong $[\text{low};\text{high}]$), dẫn Witten–Neal–Cleary 1987 cho bản đầy đủ (GC25).
- **Chi phí (một đoạn sau Mệnh đề 10.41).** Mô hình: phép toán trên số nguyên $R$ bit. Mỗi ký hiệu: hai nhân, hai chia, $O(1)$ cộng; mỗi lượt CHUẨN-HÓA đóng góp đúng một bit vào dòng ra, ngay (nửa dưới, nửa trên) hoặc trễ qua bit chờ (khoảng giữa), nên tổng số lượt chuẩn hóa không quá $|c(x)|$ và tổng thời gian $O(n+|c(x)|)$ (đếm gộp, đầy đủ). Độ dài: so với Định lý 10.34 dư thêm một lượng nhỏ do làm tròn số đếm (chỉ nêu định tính, không số). TÌM-SỐ-ĐẾM $O(\log k)$ trên mảng tích lũy. Bộ nhớ $O(k)$ số đếm.
- **Trong thực hành (Nhận xét 10.42, mới).** LZMA (U4): thanh ghi 32 bit, chuẩn hóa theo byte, xác suất thích nghi; AV1 (U5): `SymbolRange` 16 bit, CDF nhân $2^{15}$ và cập nhật sau mỗi ký hiệu. Cả hai là mã số học nguyên với mô hình thích nghi, đúng ghép đôi Nhận xét 10.4 + Thuật toán 10.37. Không dẫn hiệu năng.

## 4. Cấu trúc chương, mạch và `note-topic-id` (GC-DSFA-2, GC-DSFA-16, NT-DSFA-14 "Bố cục mạch")

### 4.1 Mục của ghi chú

Tiêu đề `##` theo quy tắc: mạch 2/4 "tên bài toán + thuật toán chính", mạch 3/5 "tên cải tiến". Mỗi `##` từ 1 đến 5 kết thúc bằng một khối "**Câu hỏi tự kiểm tra.**" (2–3 câu, lời giải gập; GC27) và bài tập cuối mục (§11.1). Tối đa một `::: remark Nhận xét 10.k (Trong thực hành)` mỗi `##` (GC-DSFA-13): Mục 1 → Nhận xét 10.4 (bốn thành phần của giao thức, giữ số; viết lại thành "Trong thực hành" với DEFLATE/HPACK/LZMA làm ví dụ của từng thành phần), Mục 3 → 10.29, Mục 5 → 10.42; Mục 2, Mục 4 không có. Mục 1 mở bằng kết quả của bài trước (Định lý 09.29 của Bài 09, theo bản biên tập Bài 09: bảng Count-Min trả lời truy vấn tần suất nhưng không dựng lại được dòng — nén ở đây phải khôi phục đúng từng bit) và hình cấu trúc chương `note-cau-truc-chuong-10.svg` (vẽ lại theo hai bài toán, năm mục).

| `note-topic-id` | Tiêu đề trong ghi chú | Mạch deck | Nội dung |
|---|---|---|---|
| lec-10-topic-01 | ## Kiến thức tiên quyết (kết bằng "**Câu hỏi ôn nhanh.**") | 1 | §6.2 |
| lec-10-topic-02 | ## 1. Nén không mất thông tin: mô hình, bộ mã và hai bài toán | 1 | 1.1 Mã ký hiệu và giới hạn của nén (VD 10.1, ĐN 10.1, MĐ 10.2); 1.2 Mô hình và bộ mã (VD 10.2, ĐN 10.3, NX 10.4); 1.3 Bài toán mã tiền tố tối ưu (ĐN 10.5, VD 10.3, ĐN 10.6, bảng U1–U3, U6–U7); 1.4 Bài toán mã cả thông điệp (ĐN 10.7, VD 10.4, ĐN 10.8, VD 10.5, bảng U4–U5); Bài tập 10.1 |
| lec-10-topic-03 | ## 2. Mã tiền tố tối ưu: thuật toán Huffman | 2 | 2.1 Tính chất của bài toán (MĐ 10.9, ĐN 10.10, ĐL 10.11, VD 10.6, ĐL 10.12, ĐL 10.13, VD 10.7); 2.2 Ý tưởng, giả mã và chạy tay (đoạn Shannon–Fano, TT 10.14, VD 10.8, mã); 2.3 Đánh giá (VD 10.9, BĐ 10.15–10.17, ĐL 10.18, HQ 10.19, VD 10.10, MĐ 10.20); Bài tập 10.2–10.4 |
| lec-10-topic-04 | ## 3. Huffman thích nghi | 3 | 3.1 Tính chất anh em (VD 10.11, ĐN 10.21, ĐL 10.22); 3.2 Tăng–đổi (TT 10.23, VD 10.12, VD 10.13, BĐ 10.24, ĐL 10.25, mã); 3.3 Ký hiệu mới, đồng bộ, co và dựng lại (VD 10.14, TT 10.26, MĐ 10.27, TT 10.28, VD 10.15, chi phí, NX 10.29); Bài tập 10.5 |
| lec-10-topic-05 | ## 4. Mã cả thông điệp: mã số học | 4 | 4.1 Khoảng của một chuỗi (ĐN 10.30, VD 10.16, MĐ 10.31); 4.2 Giả mã, chạy tay và giải mã (TT 10.32, VD 10.17, mã); 4.3 Dừng và độ dài (MĐ 10.33, VD 10.18, ĐL 10.34, HQ 10.35, chi phí); Bài tập 10.6 |
| lec-10-topic-06 | ## 5. Mã số học với thanh ghi hữu hạn | 5 | 5.1 Phát chữ số chung và tràn dưới (VD 10.19, ĐN 10.36); 5.2 Mã hóa nguyên (TT 10.37, VD 10.20, BĐ 10.38 phát biểu, BĐ 10.39, mã); 5.3 Giải mã nguyên và kết thúc (TT 10.40, MĐ 10.41, chi phí, NX 10.42); Bài tập 10.7 |
| lec-10-topic-07 | ## Đọc thêm: ngưỡng Fibonacci, chứng minh bit chờ và các mở rộng (`<!-- note-collapsed -->`, GC-DSFA-15) | — | NX 10.43 (cây Fibonacci, $\mathrm{fib}(18)=4\,181$, $W_{\max}=$ `0x8000`, NG tr. 74–77 [tính lại ✓]); chứng minh đầy đủ Bổ đề 10.38; NX 10.44 (giới hạn độ dài từ mã: RFC 1951 §3.2.1, RFC 8878 §4.2.1 "11 bits"; McMillan; ANS là họ khác, RFC 8878 §4.1) |
| lec-10-topic-08 | ## Tình huống áp dụng và ứng dụng | 6 (một trang) | Tình huống 10.1–10.3 (§9.1) |
| lec-10-topic-09 | ## Tóm tắt chương (bảng chọn cặp mô hình–bộ mã + "Câu hỏi ôn cuối chương", GC-DSFA-14) | 6 | thay Mục 7 cũ; dãy A–E 312/117/102/89/87 so với 85,25; BILL GATES 32 so với 33 [tính lại ✓] |
| — | ## Bài tập củng cố; ## Tài liệu tham khảo | — | liên kết `exercises.md`; NG, CMU, EE398A, RFC 1951, 7541, 8878, đặc tả LZMA, AV1; Witten–Neal–Cleary 1987. Không ghi công mmds.org (Bài 10 không dùng MMDS) |

Bỏ khỏi bản cũ: mục 7 "Chọn cặp mô hình–bộ mã" (vào Tóm tắt), các `note-topic-id` cũ topic-10 … topic-24 (đánh lại theo bảng trên; tác tử soạn sửa `storyboard.md` theo bảng này).

### 4.2 Mạch trang chiếu (≤ 72 + 14; thời gian chỉ ghi ở đây)

| Mạch | Tên mạch (= `##`) | Kiểu | Nội dung chính | Trang | Phút |
|---|---|---|---|---|---|
| 1 | Nén không mất thông tin: mô hình, bộ mã và hai bài toán | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; hình cấu trúc chương; A–E 312/117 bit; `1011` ba cách đọc (hình giữ `ba-cach-doc-1011.svg`); Mệnh đề 10.2 (hình đếm chuỗi); mô hình–bộ mã và bốn thành phần; B1 + cây mã + bảng U1–U3; B2 + bảy chữ A (8 bit so với 4,386) + U4–U5; fragment cho phép | 11 | 18 |
| 2 | Mã tiền tố tối ưu: thuật toán Huffman | thuật toán | trang tiêu đề; Kraft (hình khoảng mã giữ `khoang-ma-a-e-trang-chieu.svg`; ý tưởng chứng minh); dựng mã từ độ dài; entropy và hai cận (ý tưởng chứng minh cận dưới); ý tưởng ghép từ dưới lên + Shannon–Fano 89; giả mã; chạy tay A–E (fragment, hình `huffman-a-e-trang-chieu.svg`); phép đổi chỗ 107; Bổ đề 10.16 (ý tưởng chứng minh); Định lý 10.18 (quy nạp); Hệ quả 10.19 trên A–E; chi phí; câu hỏi | 15 | 26 |
| 3 | Huffman thích nghi | thuật toán (cải tiến) | trang tiêu đề; G1 (đầu mục, `pack(1)`); danh sách nút và tính chất anh em (hình giữ); Định lý 10.22; giả mã tăng–đổi; A 1→3 và A 3→5 (fragment, hai hình giữ); tính đúng (Bổ đề 10.24, Định lý 10.25: ý tưởng chứng minh); `ESCAPE` và thêm E (hình `them-la-e-trang-chieu.svg`); đồng bộ; co và dựng lại + khấu hao; câu hỏi | 12 | 22 |
| 4 | Mã cả thông điệp: mã số học | thuật toán | trang tiêu đề; giới hạn 1 bit (0,152 so với 1 bit); khoảng chuỗi (hình `khoang-bill-gates-trang-chieu.svg`); Mệnh đề 10.31; giả mã; mã hóa BILL GATES (fragment); giải mã; `EOS` và phản ví dụ; bảy chữ A: khoảng mã (hình giữ); Định lý 10.34 (ý tưởng chứng minh); chi phí và G2; câu hỏi | 12 | 22 |
| 5 | Mã số học với thanh ghi hữu hạn | thuật toán (cải tiến) | trang tiêu đề; thanh ghi năm chữ số (bảng); tràn dưới; ba nhánh chuẩn hóa (hình giữ `ba-nhanh-chuan-hoa-trang-chieu.svg`); giả mã (một trang 16 dòng); vết cbb (hai trang, fragment); Bổ đề 10.39 + phản ví dụ $N=20\,000$; giải mã nguyên; chi phí; LZMA/AV1 một dòng; câu hỏi | 11 | 23 |
| 6 | Tổng kết | tổng kết | trang tiêu đề; bảng Thuật toán / Đầu vào / Bảo đảm / Chi phí (Huffman tĩnh, thích nghi, số học thực, số học nguyên); A–E qua các mã (hình `so-bit-a-e-tong-ket.svg` cập nhật); Vấn đề trung tâm (trả lời có điều kiện); câu hỏi tự kiểm tra; tài liệu tham khảo + nối Bài 11; fragment cho phép | 5 | 9 |
| R | Recitation | thực hành | §11.3 | 13 | 60 |

Tổng 66 trang giảng, 120 phút. Trang tính đúng ≤ 50 (NT-DSFA-16(c)): dự kiến 10 (10.2, 10.11, 10.12, 10.16, 10.18, 10.22, 10.25, 10.31, 10.34, 10.39). Mỗi mạch nội dung có ít nhất một hình (NT29) và một "Câu hỏi:" (NT33). Mạch 2 nặng nhất (15 trang) vì mang cả ba tính chất của B1; nếu vượt, chuyển trang "dựng mã từ độ dài" vào chạy tay Huffman (DỰNG-MÃ là bước cuối của Thuật toán 10.14). Bìa (NT11, ≤ 22 âm tiết, đề xuất): "Ký hiệu hay gặp nhận chuỗi bit ngắn, nên cả tệp tốn ít bit hơn." (15 âm tiết).

Trang tiêu đề mạch (dòng dẫn ≤ 25 âm tiết, không "Muốn …, phải …", NT12; đề xuất cho tác tử soạn deck):
- 2: "Bảng tần suất cố định cho một mã tiền tố ngắn nhất, dựng bằng phép ghép hai nút nhẹ nhất." · khóa: Kraft · entropy · heap · tối ưu
- 3: "Cây Huffman được sửa cục bộ sau mỗi ký hiệu, nên nén một lượt mà không gửi bảng tần suất." · khóa: tính chất anh em · tăng–đổi · `ESCAPE` · dựng lại
- 4: "Cả thông điệp thành một khoảng số; độ dài mã chỉ hơn lượng tin dưới hai bit." · khóa: khoảng chuỗi · `EOS` · trung điểm
- 5: "Thanh ghi số nguyên cố định đủ cho mã số học nhờ phát bit sớm và bit chờ." · khóa: chuẩn hóa · tràn dưới · bit chờ
- 6: "Bốn bộ mã đặt cạnh nhau theo giả thiết, bảo đảm và chi phí."

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10, VP2, VP4; khớp Bài 11–12)

Giữ bảng cũ (git, `outline.md` trước 2026-12-23) với các sửa sau; tiếng Việt trước, tiếng Anh trong ngoặc ở lần đầu.

| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| nén không mất thông tin; nén mất thông tin | lossless compression; lossy compression | nén mất thông tin chỉ nhắc làm mốc cho Bài 11 |
| bảng chữ cái; ký hiệu; thông điệp | alphabet; symbol; message | CMU gọi một ký hiệu là "message" |
| mã ký hiệu; từ mã; mở rộng | symbol code; codeword; extension | |
| mã giải mã duy nhất | uniquely decodable code | |
| mã tiền tố; cây mã; khoảng mã | prefix code (prefix-free, instantaneous code); code tree; code interval | |
| tổng Kraft; bất đẳng thức Kraft; bất đẳng thức McMillan | Kraft sum; Kraft inequality; McMillan inequality | |
| dựng mã từ độ dài | canonical code construction | mới; RFC 1951 không dùng chữ "canonical", RFC 7541 dùng "canonical Huffman code" |
| mô hình xác suất; bộ mã; mô hình tĩnh, thích nghi; bậc | statistical model; coder; static, adaptive model; order | |
| đầu mục | header (side information) | |
| tự thông tin; lượng tin của thông điệp; entropy | self-information; information content; entropy | |
| độ dài trung bình; mã tiền tố tối ưu | average code length; optimal prefix code | |
| mã Shannon–Fano; mã Huffman | Shannon–Fano code; Huffman code | |
| hàng đợi ưu tiên; cấu trúc heap; heap nhỏ nhất | priority queue; heap; min-heap | **sửa**: "đống nhị phân" → "cấu trúc heap" (VP-DSFA-9, khớp Bài 12); thủ tục VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO |
| cây nhị phân đầy đủ | full binary tree | |
| cây có trọng số; tính chất anh em; khối; nút cuối khối | weighted tree; sibling property; block; block leader | "nút cuối khối" thay "leader" |
| ký hiệu thoát; ký hiệu kết thúc dòng | escape symbol (`ESCAPE`); end of stream (`EOS`) | không dùng NYT (quyết định Q1–Q20 cũ) |
| co trọng số; dựng lại cây | rescaling; rebuilding | |
| mã số học; xác suất tích lũy; khoảng ký hiệu; khoảng chuỗi | arithmetic coding; cumulative probability; symbol interval; sequence interval | |
| mã khoảng | range coding | mới; chỉ ở U4 và Nhận xét 10.42 |
| thanh ghi; chuẩn hóa; nửa dưới, nửa trên, khoảng giữa | register; renormalization; lower, upper, middle half | không dùng nhãn E1/E2/E3 |
| tràn dưới; bit chờ | underflow; pending bits | |
| phân hoạch | partition | Mệnh đề 10.31; Bài 13 dùng cùng nghĩa |

Bỏ: "mã độ dài loạt" (không còn đoạn dùng; Tình huống fax cũ chỉ giữ số). Từ cấm: "đáp án", "đống" cho heap, "leader" để trần.

## 6. Mục tiêu, kiến thức tiên quyết, ký hiệu

### 6.1 Mục tiêu học tập (≤ 6; dạng ngắn ≤ 12 âm tiết cho deck, NT34)

| Mã | Mục tiêu (ghi chú) | Dạng ngắn (deck) | Mục | Bài tập |
|---|---|---|---|---|
| M1 | Đặc tả hai bài toán nén, tách mô hình khỏi bộ mã và tính lượng tin của một thông điệp | Đặc tả bài toán và tính lượng tin | 1 | 10.1; 10.8 |
| M2 | Kiểm tra và dựng mã tiền tố bằng bất đẳng thức Kraft, chặn độ dài trung bình bằng entropy | Dùng Kraft và entropy cho mã tiền tố | 2.1 | 10.2, 10.3; 10.9, 10.10, 10.11 |
| M3 | Chạy thuật toán Huffman bằng cấu trúc heap và chứng minh mã Huffman tối ưu | Chạy và chứng minh Huffman | 2.2–2.3 | 10.4; 10.12 |
| M4 | Cập nhật cây Huffman thích nghi và chứng minh phép tăng–đổi giữ tính chất anh em | Cập nhật cây thích nghi | 3 | 10.5; 10.13 |
| M5 | Mã hóa, giải mã bằng khoảng chuỗi và chặn độ dài mã số học | Mã hóa, giải mã số học | 4 | 10.6; 10.14 |
| M6 | Chạy bộ mã số học nguyên với chuẩn hóa, bit chờ và điều kiện số đếm | Chạy mã số học thanh ghi | 5 | 10.7 (không có bài giáo trình: CMU-A1 và NG không có bài cho thanh ghi) |

Khái niệm trọng tâm (GC18, ví dụ và phản ví dụ cạnh phát biểu): K1 mã tiền tố (ví dụ: mã A–E; phản ví dụ: `1,01,101,011` có `1011` ba cách đọc dù $K=1$); K2 entropy (ví dụ: A–E $2{,}186$; phản ví dụ: mã không tiền tố $\bar\ell=1{,}5<H=1{,}75$); K3 tính chất anh em (ví dụ: cây A1…E10; phản ví dụ: cây A1 | (B2 | (C2, D2)), 17 so với 14); K4 khoảng chuỗi (ví dụ: BILL GATES; phản ví dụ: không có `EOS`, khoảng của A chứa khoảng của AA) [tất cả tính lại ✓].

### 6.2 Kiến thức tiên quyết (câu quy ước: "Số hiệu `08.k` chỉ ghi chú Bài 08; tương tự `09.k`, `05.k`")

| Kết quả | Số hiệu | Dùng ở |
|---|---|---|
| Thuật toán dòng một lượt | Định nghĩa 08.1 | Mục 3 (bộ nén thích nghi), Mục 5 |
| Số bit của một bộ đếm $\lceil\log_2(r+1)\rceil$ | Bài 08, Mục 1.3 (theo dàn ý Bài 08; cũ "Mục 1.4") | Ví dụ 10.1 (mã 3 bit), Mục 3 (số đếm 16 bit) |
| Bảo đảm của Count-Min | Định lý 09.29 (theo bản biên tập Bài 09; cũ 09.37) | đoạn mở Mục 1 (một câu) |
| Cây nhị phân, cây đầy đủ | học phần CTDL | Mục 2 |
| Hàng đợi ưu tiên trên cấu trúc heap: VUN-HEAP $O(q)$, LẤY-ĐỈNH, ĐẨY-VÀO $O(\log q)$ | học phần CTDL (Bài 12 nhắc lại và trích Thuật toán 10.14) | Thuật toán 10.14, Mệnh đề 10.20 |
| Xác suất rời rạc, độc lập, kỳ vọng tuyến tính | học phần Xác suất | Mục 1.4, Định lý 10.12, Hệ quả 10.35 |
| $\ln\xi\le\xi-1$; phần nguyên; phân số nhị phân | Giải tích 1, Toán rời rạc | Định lý 10.12, 10.34 |
| Nguyên lý Dirichlet | Toán rời rạc | Mệnh đề 10.2 |
| Bất biến vòng lặp | Mệnh đề 05.19 (tác tử soạn tra lại số trong Bài 05 sau lượt dựng lại) | Định lý 10.25 |

"**Câu hỏi ôn nhanh.**" 3 câu: (1) 5 giá trị cần bao nhiêu bit cố định (3); (2) heap 5 phần tử: sau hai LẤY-ĐỈNH và một ĐẨY-VÀO còn mấy phần tử (4); (3) $\log_2(1/8)$ ($-3$).

### 6.3 Bảng ký hiệu (GC7; một nghĩa mỗi ký hiệu)

Giữ bảng cũ (26 hàng), rút còn khoảng 20 hàng: bỏ các ký hiệu chỉ dùng trong một mục ($\psi$, $\mathrm{fib}$, $W_{\max}$, $\zeta$ giới thiệu tại chỗ). Sửa: $N$ chỉ là tổng số đếm của mô hình nguyên (Mục 5); cỡ thông điệp là $n$; $Q=2^{R-2}$; $G(s)$ số đếm tích lũy nguyên, $F(s)$ xác suất tích lũy; $\mathrm{cost}(T)$ và $\bar\ell$ giữ. Dấu phẩy thập phân trong chữ; số nhị phân dạng `011001` trong mã.

## 7. Bản đồ cũ → mới, ngân sách độ dài, đánh số

### 7.1 Từng khối cũ

Ký hiệu: **giữ** (nội dung, có thể sửa câu), **rút** (giữ ý và số, bớt chữ), **ĐT** (chuyển vùng Đọc thêm), **bỏ** (lý do ở cột cuối). Không bỏ chứng minh nào gắn mục tiêu; mọi ví dụ mẫu của NG giữ.

| Khối cũ | Quyết định | Vị trí mới | Ghi chú |
|---|---|---|---|
| Đoạn mở, liên kết deck/bài tập | rút | Đoạn dẫn | câu hỏi trung tâm mới (§1.1); năm đối tượng |
| Mục tiêu 1–7 | rút | §6.1 M1–M6 | mục tiêu 7 cũ (chọn cặp) gộp vào M1 và Tóm tắt |
| Tiên quyết (11 gạch) | rút | §6.2 (9 hàng) | 09.37 → 09.29; "Mục 1.4" → Mục 1.3; "đống nhị phân" → cấu trúc heap |
| Bảng ký hiệu 26 hàng + quy ước | rút | §6.3 (~20 hàng) | |
| Ví dụ 10.1 (A–E mã cố định) | giữ | Mục 1.1, VD 10.1 | |
| Định nghĩa 10.1 + phản ví dụ `1011` | giữ | Mục 1.1, ĐN 10.1 | hình `ba-cach-doc-1011.svg` |
| Mệnh đề 10.2 + chứng minh Dirichlet | giữ | Mục 1.1, MĐ 10.2 | |
| Ví dụ 10.2 ('u'), Định nghĩa 10.3 | rút | Mục 1.2 | |
| Nhận xét 10.4 (bốn thành phần) | rút | Mục 1.2, NX 10.4 (Trong thực hành) | thêm ví dụ DEFLATE/HPACK/LZMA cho từng thành phần, một dòng mỗi thành phần |
| Bài tập 10.1 (hai quy tắc phá hòa) | giữ | Mục 1, BT 10.1 | |
| Định nghĩa 10.5, Ví dụ 10.3 | giữ | Mục 1.3 (chuyển lên) | cần cho đặc tả B1 |
| Mệnh đề 10.6 | rút | Mục 2.1, MĐ 10.9 | chứng minh rút còn một đoạn |
| Định nghĩa 10.7 (khoảng mã, tổng Kraft) | giữ | Mục 2.1, ĐN 10.10 | |
| Bổ đề 10.8 | rút | bước 1 của chứng minh ĐL 10.11 | bỏ khối riêng, giữ lập luận |
| Ví dụ 10.4 (bốn tổng Kraft) | giữ | Mục 2.1, VD 10.6 | thêm một câu "cùng cách dựng với RFC 1951" |
| Định lý 10.9 (Kraft) | rút | Mục 2.1, ĐL 10.11 | năm bước → ba |
| Nhận xét 10.10 (McMillan) | rút | một câu sau ĐL 10.11; phát biểu đầy đủ ở NX 10.44 (ĐT) | |
| Bài tập 10.2 (Kraft) | giữ | Mục 2, BT 10.2 | |
| Định nghĩa 10.11 (tự thông tin, entropy) | giữ | Mục 1.4, ĐN 10.7 (chuyển lên) | cần cho đặc tả B2 |
| Ví dụ 10.5 (entropy A–E, ba phân phối) | rút | Mục 1.4, VD 10.4 | |
| Định lý 10.12, 10.13 | giữ | Mục 2.1, cùng số | chứng minh 10.12 giữ bốn bước |
| Ví dụ 10.6 (Shannon A–E) | giữ | Mục 2.1, VD 10.7 | |
| Bài tập 10.3 (dấu bằng) | giữ | Mục 2, BT 10.3 | |
| Mục 3.1 Shannon–Fano, Ví dụ 10.7 | rút | một đoạn trong 2.2, không khối | số 89 giữ |
| Ví dụ 10.8 (chạy tay Huffman) | giữ | Mục 2.2, VD 10.8 | thêm cột "nội dung heap" |
| Thuật toán 10.14 (Huffman) | viết lại | Mục 2.2, TT 10.14 | EXTRACT-MIN/INSERT → LẤY-ĐỈNH/ĐẨY-VÀO; thêm VUN-HEAP, GHÉP, ĐỘ-SÂU-LÁ, DỰNG-MÃ |
| Bài tập 10.4 (E20 A20 X3 Y3 Z2) | giữ | Mục 2, BT 10.4 | 89 bit; $I\approx83{,}69$ [tính lại ✓] |
| Ví dụ 10.9 (đổi chỗ) | giữ | Mục 2.3, VD 10.9 | |
| Bổ đề 10.15–10.17, Định lý 10.18, Hệ quả 10.19 | rút | Mục 2.3, cùng số | 10.16: sáu bước → bốn |
| Ví dụ 10.10 | giữ | Mục 2.3, VD 10.10 | |
| Nhận xét 10.20 (bảng chi phí, đầu mục) | viết lại | Mục 2.3, MĐ 10.20 (chi phí, có chứng minh đếm); phần đầu mục → G1 đầu Mục 3 | |
| Mục 4.1: Ví dụ 10.11, ĐN 10.21, ĐL 10.22 | rút | Mục 3.1, cùng số | chứng minh 10.22 năm bước → ba |
| Mục 4.2: VD 10.12, 10.13, TT 10.23, BĐ 10.24, ĐL 10.25 | rút | Mục 3.2, cùng số | phần lớn nhất bị cắt (2 788 → ~900 từ); bảng chi phí của TT 10.23 → đoạn chi phí chung |
| Mục 4.3: VD 10.14, TT 10.26, MĐ 10.27 | rút | Mục 3.3, cùng số | |
| Mục 4.4: VD 10.15 (cây Fibonacci), NX 10.28 | ĐT | NX 10.43 | không gắn mục tiêu; giữ số liệu |
| VD 10.16, TT 10.29 (co và dựng lại) | rút | Mục 3.3, VD 10.15, TT 10.28 | thêm khấu hao |
| Bài tập 10.5 (chia đôi, làm tròn lên) | giữ | Mục 3, BT 10.5 | |
| Mục 5 đoạn mở (1,585; 0,152; 0,999) | rút | đầu Mục 4 (G nối) | 0,999 chuyển lên VD 10.5 |
| ĐN 10.30, VD 10.17, MĐ 10.31, TT 10.32, VD 10.18 | giữ | Mục 4.1–4.2, ĐN/MĐ/TT cùng số; VD 10.16, 10.17 | |
| MĐ 10.33, VD 10.19, ĐL 10.34, HQ 10.35 | giữ | Mục 4.3, cùng số; VD 10.18 | |
| Bài tập 10.6 (bac) | giữ | Mục 4, BT 10.6 | $[0{,}27;0{,}3)$, $\lambda=7$, `0100100`; ngắn nhất `010010`; $0{,}49$ → bbc [tính lại ✓] |
| ĐN 10.36, VD 10.20 (thập phân) | rút | Mục 5.1, ĐN 10.36, VD 10.19 | bảng mười hàng, bỏ lời giải thích từng hàng |
| Ví dụ tràn dưới thập phân | rút | một dòng trong 5.1 | |
| TT 10.37, VD 10.21 | giữ | Mục 5.2, TT 10.37, VD 10.20 | |
| BĐ 10.38 (bit chờ đúng) | rút / ĐT | phát biểu + ý tưởng ở 5.2; chứng minh đầy đủ ở ĐT | |
| BĐ 10.39 + phản ví dụ | giữ | Mục 5.2 | |
| Bài tập 10.7 (bảng số đếm) | giữ | Mục 5, BT 10.7 | count 7 → C, 13 → E [tính lại ✓] |
| TT 10.40, MĐ 10.41, bảng chi phí | rút | Mục 5.3 | bảng chi phí → một đoạn |
| Mục 7 (bảng cặp mô hình–bộ mã, dãy số bit A–E, BILL GATES) | rút | Tóm tắt chương | |
| Bài tập 10.8 (đầu mục bậc 1) | bỏ (thành số liệu G1) | đầu Mục 3 | trùng Tình huống 10.1 cũ |
| Tình huống 10.1 (đầu mục) | bỏ (thành G1) | đầu Mục 3 | |
| Tình huống 10.2 (nguồn nhị phân lệch) | rút | Tình huống 10.1 | |
| Tình huống 10.3(a) (Q/Z, bảng chung lệch) | viết lại | Tình huống 10.2 (HPACK với giá trị nhị phân, vi phạm giả thiết) | Q/Z không có nguồn; thay bằng HPACK có nguồn (§9.1) |
| Tình huống 10.3(b) (bộ giải mã bỏ phép đổi) | giữ | Tình huống 10.3 (vi phạm đồng bộ) | |
| Đoạn ứng dụng (fax, JPEG, gzip; CMU trang chiếu 2–3) | viết lại | bảng U1–U7 ở Mục 1 | chỉ hệ thống có tài liệu đã kiểm |
| Tóm tắt cũ | rút | Tóm tắt chương | |
| Hướng dẫn đọc thêm, tài liệu tham khảo | rút | Tài liệu tham khảo | thêm RFC và đặc tả |

### 7.2 Ngân sách độ dài (`wc -w`, phần chữ, không tính khối mã; đếm cũ bằng `scratchpad/lec10/chk-dem.py`)

| Phần | Cũ | Mới | Phần bớt chính |
|---|---:|---:|---|
| Đoạn mở, mục tiêu | 389 | 350 | mục tiêu 7 |
| Tiên quyết (+ câu hỏi ôn nhanh) | 520 | 450 | |
| Bảng ký hiệu, quy ước | 796 | 500 | ký hiệu cục bộ |
| Mục 1 | 2 169 | 1 900 | nhận thêm ĐN 10.5, 10.7, hai đặc tả, bảng ứng dụng |
| Mục 2 (cũ Mục 2 4 832 + Mục 3 4 069) | 8 901 | 3 000 | Bổ đề 10.8 và McMillan thành câu; Shannon–Fano thành đoạn; chứng minh rút; bảng chi phí |
| Mục 3 (cũ Mục 4) | 7 357 | 2 100 | Fibonacci → ĐT; chứng minh 10.22, 10.25 rút; ví dụ bớt lời |
| Mục 4 (cũ Mục 5) | 3 410 | 1 700 | |
| Mục 5 (cũ Mục 6) | 3 819 | 1 600 | chứng minh 10.38 → ĐT; ví dụ thập phân rút |
| Mục 7 cũ | 797 | — | vào Tóm tắt |
| Đọc thêm | — | 650 | |
| Tình huống | 1 136 | 500 | |
| Tóm tắt + câu hỏi ôn cuối chương | 754 | 600 | |
| Bài tập củng cố, tài liệu tham khảo | 405 | 300 | |
| **Tổng** | **30 453** | **13 650** | |

Dự phòng: ghi chú soạn thường vượt 15–25 %, tức 15 700–17 100. Nếu vượt 16 000, cắt theo thứ tự: (1) VD 10.19 thập phân còn ba hàng; (2) chứng minh ĐL 10.25 chuyển ĐT, giữ ý tưởng; (3) VD 10.13 chỉ giữ bảng. Khối mã: khoảng 200 dòng (§10), không tính.

### 7.3 Đánh số cũ → mới (cho bước dò chéo)

Bộ đếm chung cho Định nghĩa/Định lý/Mệnh đề/Bổ đề/Hệ quả/Nhận xét/Thuật toán: 10.1–10.44. Ví dụ: 10.1–10.20. Bài tập: 10.1–10.7 trong ghi chú, 10.8–10.14 ở `exercises.md`. Tình huống: 10.1–10.3.

| Số | Cũ | Mới |
|---|---|---|
| 10.1–10.5 | ĐN mã ký hiệu; MĐ không rút ngắn mọi thông điệp; ĐN mô hình; NX bốn thành phần; ĐN mã tiền tố | **giữ nguyên** |
| 10.6 | MĐ tiền tố–cây–giải mã | **ĐN bài toán mã tiền tố tối ưu (B1)**; MĐ cũ → 10.9 |
| 10.7 | ĐN khoảng mã, tổng Kraft | **ĐN tự thông tin, entropy** (cũ 10.11); khoảng mã → 10.10 |
| 10.8 | BĐ tiền tố ⇔ khoảng rời | **ĐN bài toán mã cả thông điệp (B2)**; bổ đề cũ vào chứng minh 10.11 |
| 10.9 | ĐL Kraft | MĐ tiền tố–cây–giải mã (cũ 10.6) |
| 10.10 | NX McMillan | ĐN khoảng mã, tổng Kraft (cũ 10.7); McMillan → câu + NX 10.44 |
| 10.11 | ĐN tự thông tin, entropy | ĐL Kraft (cũ 10.9) |
| 10.12–10.19 | ĐL cận dưới; ĐL Shannon; TT Huffman; BĐ 10.15–10.17; ĐL tối ưu; HQ cận | **giữ nguyên** |
| 10.20 | NX chi phí và đầu mục | MĐ chi phí Huffman tĩnh |
| 10.21–10.25, 10.27 | ĐN anh em … ĐL tăng–đổi; MĐ đồng bộ | **giữ nguyên** |
| 10.26 | TT mã/giải mã thích nghi | giữ nghĩa; biên tập v1 gộp thêm các thủ tục con THÊM-LÁ, CO-VÀ-DỰNG-LẠI |
| 10.28 | NX ngưỡng Fibonacci | **MĐ chi phí Huffman thích nghi** (biên tập v1); co và dựng lại vào TT 10.26; Fibonacci → NX 10.43 |
| 10.29 | TT co và dựng lại | NX Trong thực hành (Mục 3) |
| 10.30–10.39 | ĐN khoảng chuỗi … BĐ khoảng con nguyên | **giữ nguyên** (TT 10.37 gộp thêm giải mã nguyên, biên tập v1) |
| 10.40 | TT giải mã nguyên | **MĐ đồng bộ nguyên** (cũ 10.41, biên tập v1); giải mã nguyên vào TT 10.37 |
| 10.41 | MĐ đồng bộ nguyên | **MĐ chi phí và phần thừa do làm tròn** (biên tập v1) |
| 10.42–10.44 | — | NX Trong thực hành (Mục 5); NX ngưỡng Fibonacci (ĐT); NX giới hạn độ dài, McMillan, ANS (ĐT) |

Số hiệu được trích ngoài Bài 10 (điều phối viên giao sửa sau khi ghi chú mới được duyệt; không phải tác tử soạn Bài 10):

| Nơi trích | Số | Sau dựng lại | Sửa |
|---|---|---|---|
| `materials/lec-11/lecture-note.md` dòng 25, 140, 1440, 1876 | Định nghĩa 10.1 | giữ | không |
| như trên, dòng 26, 84, 163, 168, 211, 1758, 1760, 1876 | Mệnh đề 10.2 | giữ | không |
| như trên, dòng 27 / 27, 171, 270, 742, 1876 / 28 | Định nghĩa 10.3 / Nhận xét 10.4 / Định nghĩa 10.5 | giữ | không |
| như trên, dòng 29 | **Định nghĩa 10.11** (entropy) | **Định nghĩa 10.7** | thay số |
| như trên, dòng 29, 1876 / 29, 1876 / 29, 84, 99, 1876 | Thuật toán 10.14 / Định lý 10.18 / Hệ quả 10.19 | giữ | không |
| như trên, dòng 30, 84, 1440, 1876 | Định lý 10.34 | giữ | không |
| `lecture-11-…html` dòng 33, 34, 35, 39, 113 | MĐ 10.2, HQ 10.19, NX 10.4, ĐL 10.34 | giữ | không |
| `planning/lec-11/outline.md` dòng 27, 86, 114–119, 212; `planning/lec-11/storyboard.md` dòng 85, 125, 129, 194, 980 | như trên; dòng 118 có "Định nghĩa 10.11" | ĐN 10.11 → 10.7 | thay số ở dòng 118 |
| `materials/lec-12/lecture-note.md` dòng 31; `lecture-12-…html` dòng 42; `planning/lec-12/storyboard.md` dòng 279 | Thuật toán 10.14 (heap) | giữ; tên phép khớp | không |
| `lecture-01-…html` dòng 630 | Thuật toán 10.14 | giữ | không |
| `planning/lec-13/outline.md` dòng 214 | Mệnh đề 10.31 ("phân hoạch") | giữ | không |
| `materials/lec-12/…` "Bài tập 10.13" | bài của sách DSC, không phải Bài 10 | — | không |

Chỉ **một** chỗ phải sửa số ngoài Bài 10 (Bài 11, Định nghĩa 10.11 → 10.7, ở ghi chú dòng 29 và dàn ý dòng 118). Chiều ngược: Bài 10 trích Định lý 09.37 cũ ở dòng 28, 79, 2107 của ghi chú cũ; ghi chú mới viết thẳng Định lý 09.29.

## 8. Nguồn theo mục và chỗ sách lệch số

| Mục mới | Nguồn chính (trang) | Nguồn phụ |
|---|---|---|
| Mục 1 | NG Chương 2 tr. 18–25 (mô hình và bộ mã, Hình 2.3 tr. 25); NG Chương 3 tr. 30–31 (A–E) | CMU trang chiếu 7–8, 13–14, 22, 37; tài liệu U1–U7 |
| Mục 2.1 | CMU trang chiếu 20–30, 45–47 (Kraft, entropy, hai cận); EE1 trang chiếu 3–20 | RFC 1951 §3.2.2 (dựng mã từ độ dài) |
| Mục 2.2–2.3 | NG Chương 3 tr. 32–37 (Shannon–Fano tr. 32–33, Huffman tr. 34–37, Hình 3.3 tr. 36), tr. 52–54 (chi phí, đầu mục) | CMU trang chiếu 31–36 (tối ưu); `cs106b-huffman.pdf` (đối chiếu) |
| Mục 3 | NG Chương 4 tr. 66–95 (Hình 4.2–4.4 tr. 70–72; `ESCAPE` tr. 73; tràn và co tr. 74–77; mã tr. 83–91) | `compact(1)`, `pack(1)` |
| Mục 4 | NG Chương 5 tr. 96–99 (bảng mô hình tr. 97; giải mã tr. 99) | EE3 trang chiếu 2–9; CMU trang chiếu 37–44 |
| Mục 5 | NG tr. 100–104 (thanh ghi, tràn dưới tr. 102–103, "Where's the Beef?" tr. 104) | EE3 trang chiếu 10–16; CMU trang chiếu 53–55; Witten, Neal, Cleary (1987) cho Mệnh đề 10.41; đặc tả LZMA, AV1 |
| Đọc thêm | NG tr. 74–77 (Fibonacci), tr. 88 (`0x8000`) | RFC 1951 §3.2.1; RFC 8878 §4.1, §4.2.1 |
| Tình huống | NG tr. 104 (100 000 số 0); RFC 7541 §5.2, Phụ lục B | |

**Chỗ nguồn lệch khi tính lại** (ghi `review-log.md`, không vào ghi chú, VP18; ghi chú dùng số đúng):
- NG tr. 99 (bảng giải mã) in khoảng của A thành $[0{,}2;0{,}3)$ (khoảng của B); dùng bảng mô hình tr. 97: A ∈ $[0{,}1;0{,}2)$; giải mã BILL GATES với bảng đúng cho đúng thông điệp [tính lại ✓].
- NG tr. 52 nói từ mã Huffman (số đếm co về một byte) không quá 16 bit: sai. Phản ví dụ: 257 ký hiệu, số đếm $1,1,2,3,5,\ldots,233$ rồi 255 cho các ký hiệu còn lại, mọi số đếm trong $[1;255]$, Huffman có từ mã 18 bit [tính lại ✓] (khớp mô phỏng HUFF.C 17–18 bit trong nhật ký cũ). Ghi chú nói: co số đếm về một byte giữ đầu mục 256 byte, không chặn độ dài từ mã.
- NG tr. 74–77 với `0x8000` (tr. 88): ngưỡng $\mathrm{fib}(18)=4\,181$ chặn từ mã 16 bit, còn gốc dưới `0x8000` $=32\,768$ cho phép từ mã tới 21 bit ($\mathrm{fib}(22)=28\,657$) [tính lại ✓]; NG tích từ mã trong `unsigned long` nên cài đặt vẫn đúng. Nêu ở Nhận xét 10.43 (ĐT) bằng hai con số, không câu "sách sai".
- NG Hình 4.1 (tr. 69): hình và lời mô tả trọng số không khớp — không dùng (quyết định cũ còn hiệu lực).
- Lời giải CMU-A1 bài 4A in một bất đẳng thức đảo chiều (nhật ký cũ); lời giải Bài tập 10.10 viết lại chứng minh đếm lá, không chép.
- NG chia đôi số đếm bằng hai cách khác nhau ở lời và mã (cắt cụt và $\lfloor(\omega+1)/2\rfloor$, nhật ký cũ Q15): Thuật toán 10.28 dùng $\lfloor(\omega+1)/2\rfloor$ (giữ số đếm ≥ 1); Bài tập 10.5 so sánh hai cách: A3 B3 C6 D6 → cắt cụt 1,1,3,3 (giữ hình dạng thì mất tính chất anh em; dựng lại cho D1 C2 A3 B3), làm tròn lên 2,2,3,3 (danh sách $2,2,3,3,4,6,10$, giữ tính chất anh em) [tính lại ✓].
- RFC 8878 không dùng chữ "canonical" cho mã Huffman của Zstandard; không gán chữ đó cho RFC 8878. RFC 1951 cũng không dùng chữ "canonical".
- Không phát hiện lệch số trong NG Hình 3.3 (A–E, 87 bit), BILL GATES ($a_{10}$, $w_{10}$), ví dụ 100 000 số 0, CMU-A1 bài 1 và bài 3 [tính lại ✓].

## 9. Tình huống áp dụng và nhầm lẫn có nguồn

### 9.1 Tình huống (GC-DSFA-12)

| Số | Tình huống | Thuật toán | Giả thiết | Số liệu |
|---|---|---|---|---|
| 10.1 | Nguồn nhị phân lệch (dòng điểm ảnh fax đa số trắng): $P(0)=0{,}9$ | Huffman tĩnh, mã số học | thỏa (mô hình đúng, độc lập) | $H\approx0{,}469$ bit/ký hiệu; Huffman ≥ 1 bit/ký hiệu; NG tr. 104: 100 000 số 0 và `EOS` với số đếm $16\,382{:}1$: $I\approx22{,}81$ bit, Huffman ≥ 100 001 bit = 12 501 byte [tính lại ✓] |
| 10.2 | HPACK mã chuỗi đầu mục bằng bảng Huffman cố định (U2) lấy từ thống kê đầu mục HTTP; một giá trị đầu mục là byte ngẫu nhiên (ví dụ mã thông báo nhị phân) | Huffman tĩnh với mô hình dùng chung | **vi phạm** "mô hình khớp dữ liệu" | byte 128–255 có từ mã 19–30 bit, trung bình $23{,}52$ bit; 256 byte đều nhau trung bình $18{,}20$ bit/byte so với 8 bit nếu không mã [tính lại ✓ từ Phụ lục B]; chữ thường a–z trung bình $6{,}04$ bit. Lời giải của giao thức: bit H của §5.2 cho phép gửi chuỗi không mã (Mệnh đề 10.2 nói không mã nào rút ngắn mọi chuỗi). |
| 10.3 | Bộ giải mã thích nghi cài thiếu phép đổi nút | Huffman thích nghi | **vi phạm** "hai phía cùng thủ tục cập nhật" (Nhận xét 10.4, Mệnh đề 10.27) | trên cây A1, B2, C2, D2, E10, sau hai lần A bộ mã đã đổi A với D; bộ giải mã không đổi nên đọc sai từ ký hiệu kế tiếp (tác tử soạn giữ vết của bản cũ, tính lại bằng `huffman_thich_nghi.py`) |

### 9.2 Nhầm lẫn có nguồn (GC11; đặt cạnh khối liên quan, không thành mục riêng)

| Nhầm lẫn | Nguồn | Đặt ở |
|---|---|---|
| Tổng Kraft $\le1$ thì mã cho sẵn là mã tiền tố | CMU trang chiếu 22 (mã `1,01,101,011`, chuỗi `1011` có ba cách đọc) | sau Định lý 10.11 |
| Huffman luôn đạt entropy | CMU trang chiếu 37 (1 000 ký hiệu xác suất 0,999; lời trên trang chiếu chưa đọc được trong bản trích văn bản, tác tử soạn mở PDF để dẫn đúng); NG tr. 104 ("Where's the Beef?") | Hệ quả 10.19, đầu Mục 4 |
| Cây thích nghi chỉ cần tăng số đếm, không cần đổi nút | NG tr. 70–71 (Hình 4.2–4.3: tăng A làm hỏng thứ tự) | Ví dụ 10.12 |
| Mã số học cần số thực độ chính xác vô hạn | NG tr. 100 ("Practical Matters") | đầu Mục 5 |
| `pack` có lợi cho mọi tệp | `pack(1)`: "not worthwhile to pack files smaller than three blocks" | G1, đầu Mục 3 |

## 10. Gói mã `materials/lec-10/code/`, khối mã trong ghi chú, hình

### 10.1 Khối mã trong ghi chú (```` ```python fold ````; 10–30 dòng mỗi khối; khoảng 200 dòng, tính riêng)

`vun_heap`, `lay_dinh`, `day_vao`, `ghep`, `do_sau_la`, `dung_ma`, `huffman` (Mục 2); `nut_cuoi_khoi`, `doi_nut`, `cap_nhat_cay`, `them_la` (Mục 3); `thu_hep`, `chon_diem`, `tim_ky_hieu` với `fractions.Fraction` (Mục 4); `thu_hep_nguyen`, `chuan_hoa`, `phat_bit`, `ket_thuc_dong`, `tim_so_dem` (Mục 5). Tên hàm khớp tên hàm con giả mã (GC29).

### 10.2 Gói thực hành (mới; Bài 10 cũ không có gói mã)

| Tệp | Nội dung | Bộ đếm chi phí |
|---|---|---|
| `huffman_tinh.py` | Thuật toán 10.14 trên `heapq`; `ma_hoa`, `giai_ma`; chạy `python huffman_tinh.py <tệp văn bản>` in số byte, số bit Huffman, $nH$ và độ dài từ mã (hoạt động "Cài đặt Huffman cho dữ liệu văn bản đầu vào" của đề cương) | số LẤY-ĐỈNH, ĐẨY-VÀO, phép so sánh khóa |
| `huffman_thich_nghi.py` | Thuật toán 10.23, 10.26, 10.28 (biến thể NG; `ESCAPE`, `EOS`); kiểm tính chất anh em sau mỗi ký hiệu; vòng mã hóa–giải mã | số phép đổi, số nút trên đường, số lần dựng lại |
| `ma_so_hoc.py` | Thuật toán 10.32 với `Fraction`; BILL GATES, bảy chữ A | số chữ số nhị phân của $w$ (minh họa G2) |
| `ma_so_hoc_nguyen.py` | Thuật toán 10.37, 10.40, $R=16$; vết cbb; vòng mã hóa–giải mã trên văn bản ngẫu nhiên | số bit phát, số lần khoảng giữa, số lượt chuẩn hóa |
| `check_practice.py` | `assert` mọi con số của ghi chú (chuyển từ `scratchpad/lec10/chk-so.py`, bỏ phần đọc RFC) | |
| `practice-README.md` | cách chạy: `python check_practice.py` (Python ≥ 3.10, chỉ thư viện chuẩn) | |

Quy ước như gói Bài 13: chú thích và chuỗi in ra tiếng Việt có dấu; tên biến theo ký hiệu, không dấu; dấu chấm thập phân trong kết quả in. Không nhúng bảng HPACK (Phụ lục B) vào gói; Tình huống 10.2 chỉ dùng số đã tính.

### 10.3 Hình SVG (`2627-1/img/lec-10/`; bộ sinh ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-10/generate_note_svg.py`, `generate_deck_svg.py`)

Giữ: `ba-cach-doc-1011.svg`, `note-cay-ma-khoang-kraft.svg`, `khoang-ma-a-e-trang-chieu.svg`, `note-huffman-a-e.svg`, `huffman-a-e-trang-chieu.svg`, `cay-ma-a-e-trang-chieu.svg`, `note-tinh-chat-anh-em.svg`, `tinh-chat-anh-em-trang-chieu.svg`, `note-tang-doi-a.svg`, `tang-doi-a-lan-2-trang-chieu.svg`, `tang-doi-a-lan-4-trang-chieu.svg`, `note-them-la-trong-so-0.svg`, `them-la-e-trang-chieu.svg`, `note-khoang-bill-gates.svg`, `khoang-bill-gates-trang-chieu.svg`, `note-khoang-ma-trong-khoang-chuoi.svg`, `khoang-ma-bay-chu-a-trang-chieu.svg`, `note-ba-nhanh-chuan-hoa.svg`, `ba-nhanh-chuan-hoa-trang-chieu.svg`, `mot-bit-moi-ky-hieu.svg`. Vẽ lại: `note-cau-truc-chuong-10.svg` và `cau-truc-bai-10.svg` (hai bài toán, năm mục, sáu mạch); `so-bit-a-e.svg`, `so-bit-a-e-tong-ket.svg` (thêm cột "độ dài Shannon 102"). Kiểm lại nhãn nút của hình Huffman theo thứ tự ghép E+D, C+B (§3.1). Mới: `dem-chuoi-ngan-hon.svg` (Mệnh đề 10.2, $n=3$: 8 chuỗi, 7 chuỗi ngắn hơn), `heap-huffman-a-e.svg` (nội dung heap qua bốn lượt). ĐT: `bai-10-12-cay-hoan-hao.svg`, `bai-10-14-cay-dau.svg` thuộc `exercises.md`, giữ theo số bài mới (tác tử soạn đổi tên tệp khi đổi số). Không xóa tệp cũ khi chưa dò chéo deck cũ.

## 11. Bài tập

### 11.1 Bài tập cuối mục trong ghi chú (giữ số 10.1–10.7; bỏ 10.8)

| Số | Mục | Nội dung | Mục tiêu | Số liệu |
|---|---|---|---|---|
| 10.1 | 1 | hai quy tắc phá hòa: bên nén dùng `0,100,101,110,111`, bên nhận dùng A `0`, E `100`, C `101`, D `110`, B `111` | M1 | `100111` (BE) đọc thành EB; cả hai mã 87 bit [tính lại ✓]. Thêm một câu ở lời giải: DỰNG-MÃ của Thuật toán 10.14 bỏ được sai lệch này vì hai phía dựng mã chỉ từ độ dài |
| 10.2 | 2 | kiểm và dựng theo tổng Kraft: $(2,2,2,2,3)$, $(1,3,3,3,4)$, $(2,2,2,3,4,4)$ | M2 | $K=9/8$ (không có mã); $15/16$ → `0,100,101,110,1110`; $1$ → `00,01,10,110,1110,1111` [tính lại ✓]; "Bước 2 của chứng minh Định lý 10.9" → "DỰNG-MÃ (chứng minh Định lý 10.11(b))" |
| 10.3 | 2 | dấu bằng: $P=(1/2,1/4,1/8,1/8)$ (EE1 trang chiếu 17) | M2 | $H=1{,}75$; mã `0,10,110,111`, $\bar\ell=1{,}75$; mã 2 bit: 2 [tính lại ✓] |
| 10.4 | 2 | Huffman cho E20, A20, X3, Y3, Z2 | M3 | 89 bit; $I\approx83{,}69$; dư $5{,}3$ bit [tính lại ✓] |
| 10.5 | 3 | chia đôi bỏ phần lẻ và làm tròn lên trên A3, B3, C6, D6 (NG Hình 4.7, tr. 76) | M4 | (a) $1,1,2,3,3,5,8$ sau dựng lại; (b) $2,2,3,3,4,6,10$ [tính lại ✓] |
| 10.6 | 4 | bac với $p=(0{,}2;0{,}5;0{,}3)$ (CMU trang chiếu 39–44) | M5 | $[0{,}27;0{,}3)$; $\lambda=7$ → `0100100`; ngắn nhất `010010`; $0{,}49$ → bbc [tính lại ✓] |
| 10.7 | 5 | bảng số đếm tích lũy A5, B2, C3, D3, E8 (NG tr. 107, 113–114) | M6 | $N=21\le Q$; code $24\,576$ → count 7 → C; $40\,960$ → count 13 → E [tính lại ✓] |

Bỏ: Bài tập 10.8 cũ (đầu mục bậc 1) — số liệu thành G1 ở đầu Mục 3; bài cuối Mục 3 đã có 10.5. Tác tử soạn có thể thêm một câu (b) vào Bài tập 10.7: chạy hai bước chuẩn hóa của vết cbb, nếu M6 cần thêm luyện tập (không đổi số).

### 11.2 `exercises.md` (chỉ bài giáo trình: CMU-A1 theo BT-DSFA-2; hai ví dụ NG theo ngoại lệ 2026-08-28)

| Mới | Cũ | Nguồn | Mục tiêu | Lời giải kiểm |
|---|---|---|---|---|
| 10.8 | 10.9 | CMU-A1 bài 1, tr. 1 (xích Markov hai trạng thái) | M1 | $\pi=(2/3,1/3)$; $H(X_{t+1}\mid X_t)\approx0{,}553$; $H(X_t)\approx0{,}918$; tỷ số $1{,}66$ [tính lại ✓] |
| 10.9 | 10.10 | CMU-A1 bài 2, tr. 1 (giải mã duy nhất nhưng không tiền tố) | M2 | mã một-ngôi đảo (lời giải CMU) hoặc mã đảo của một mã tiền tố |
| 10.10 | 10.12 | CMU-A1 bài 4A, tr. 1 (Kraft bằng đếm lá) | M2 | chứng minh viết lại, không chép bất đẳng thức in ngược (§8) |
| 10.11 | 10.13 | CMU-A1 bài 4B, tr. 1 (một từ mã ngắn buộc hai từ mã dài) | M2 | đếm lá, như bản cũ |
| 10.12 | 10.11 | NG Chương 3, tr. 32–37 (Huffman A–E với quy tắc gán bit khác) | M3 | 87 bit, cùng độ dài; mã khác nhãn |
| 10.13 | 10.14 | NG Chương 4, Hình 4.2–4.4, tr. 69–72 (ba lần tăng A) | M4 | danh sách sau mỗi lần như Ví dụ 10.12–10.13 [tính lại ✓] |
| 10.14 | 10.15 | CMU-A1 bài 3, tr. 1 (giải mã `01001110110`) | M5 | caba; $I\approx9{,}48$; $\lambda=11$; $4H\approx4{,}63$ [tính lại ✓] |

Phủ mục tiêu (BT-DSFA-7): mọi mục tiêu có bài trong ghi chú; M1–M5 có bài giáo trình; M6 không có (CMU-A1 và NG không có bài cho thanh ghi) — ghi rõ trong bảng mục tiêu của `exercises.md`, như bản cũ. Hai hình `bai-10-12-cay-hoan-hao.svg`, `bai-10-14-cay-dau.svg` đổi tên theo số mới (10.10, 10.13) nếu nội dung khớp; tác tử soạn kiểm trước khi đổi.

### 11.3 Recitation (60 phút, 13 trang: trang tiêu đề + 6 bài × 2 trang đề/lời giải)

10.8 (CMU-A1 bài 1), 10.9 (CMU-A1 bài 2), 10.10 (CMU-A1 4A), 10.12 (NG A–E), 10.13 (NG ba lần tăng A), 10.14 (CMU-A1 bài 3). Bốn bài cũ giữ (4A, NG A–E, ba lần tăng, caba); thêm hai bài CMU-A1 ngắn để đủ 6 bài và phủ M1. Thời gian (chỉ ở storyboard): 8, 6, 12, 10, 14, 10 phút.

## 12. Câu hỏi mở cho điều phối viên (mỗi câu một phương án đề xuất)

1. **Giữ số cũ cho 32 khối.** Đề xuất: đánh số như §7.3 (hai định nghĩa bài toán chèn vào 10.6 và 10.8, các khối dồn vào chỗ trống 10.9–10.11, 10.20, 10.28–10.29), chỉ một chỗ ngoài Bài 10 phải sửa (Bài 11: Định nghĩa 10.11 → 10.7). Phương án khác: đánh lại liền theo thứ tự mới — sửa khoảng 40 chỗ ở Bài 01, 11, 12, 13, không có lợi cho người đọc.
2. **Ba tính chất của B1 (Kraft, hai cận entropy) nằm trong mạch 2** → mạch 2 có 15 trang, 26 phút. Đề xuất: giữ (NT-DSFA-14 đặt tính chất trước thuật toán chính). Phương án khác: tách "Mã tiền tố, Kraft và entropy" thành mạch riêng (7 mạch, như deck cũ) — trái "Bố cục mạch" của NT-DSFA-14.
3. **DỰNG-MÃ từ độ dài là bước cuối của Thuật toán 10.14** (thay việc đọc bit dọc cây). Đề xuất: dùng, vì nối Kraft (b) với DEFLATE, cho đúng mã NG trên A–E và làm mã không phụ thuộc quy tắc phá hòa. Phương án khác: gán bit theo cạnh trái/phải như bản cũ — cần nói rõ quy tắc vẽ cây, và Bài tập 10.12 (NG gán bit khác) vẫn đứng được.
4. **Bổ đề 10.38 (bit chờ đúng): chứng minh đầy đủ chuyển Đọc thêm**, giữ phát biểu và ý tưởng ba dòng. Đề xuất: chuyển (tiết kiệm khoảng 500 từ; M6 đánh giá bằng chạy vết, Bài tập 10.7). Phương án khác: giữ đầy đủ, bù bằng cắt Ví dụ 10.19 thập phân.
5. **Tình huống 10.2 thay ví dụ Q/Z không nguồn bằng HPACK** (số tính từ Phụ lục B của RFC 7541). Đề xuất: dùng; nêu đúng điều RFC nói (bit H cho phép gửi chuỗi không mã), không suy ra hành vi của trình duyệt cụ thể.
6. **Huffman thích nghi không có hệ thống đang dùng.** Đề xuất: dẫn `compact(1)` 4.3BSD như ứng dụng lịch sử, nói rõ là lịch sử; giữ biến thể NG. Phương án khác: chuyển cả Mục 3 sang Đọc thêm và dùng mạch 3 cho DEFLATE (đầu mục độ dài) — không đề xuất vì đề cương Buổi 8 ghi "Adaptive Huffman" và Bài 11 dùng ý mô hình thích nghi.
7. **JPEG T.81** không mở được (HTTP 403). Đề xuất: không dẫn JPEG trong bảng ứng dụng; LZMA và AV1 đủ cho mã số học nguyên.

### Rủi ro

- R1: vượt 16 000 từ ở Mục 2 (ba tính chất + tối ưu) → thứ tự cắt ở §7.2.
- R2: so cận như giá trị: $\lambda<I+2$ là cận, `01110` (5 bit) là giá trị ngắn nhất; Hệ quả 10.19 là cận, 87 là giá trị → ghi rõ "cận"/"giá trị" từng chỗ.
- R3: lặp câu sai của NG ("≤ 16 bit") → §8, phản ví dụ 18 bit.
- R4: gán "canonical" cho RFC 1951 hoặc RFC 8878 (hai RFC không dùng chữ đó; chỉ RFC 7541 dùng) → §5, §8.
- R5: gọi FSE/ANS của Zstandard là mã số học → U3 trích đúng "based on [ANS]".
- R6: hình Huffman cũ vẽ theo thứ tự ghép của NG; nếu đổi quy tắc phá hòa trong giả mã thì nhãn nút trong hình phải khớp (§3.1, §10.3).
- R7: chân trang deck và tên tệp giữ (NT-DSFA-16(g)); `data-slide-id` không cần giữ; `note-topic-id` đánh lại theo §4.1, storyboard phải theo.
- R8: Bài 11 đang được dựng lại song song có thể đã đổi dòng trích; điều phối viên dò lại "Định nghĩa 10.11" bằng `grep` trước khi sửa.
