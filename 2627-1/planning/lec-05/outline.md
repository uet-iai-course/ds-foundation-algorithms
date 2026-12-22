# Bài 05: Biểu diễn tương đồng: shingling và chữ ký MinHash — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 05 (còn trong git). Ghi chú cũ `materials/lec-05/lecture-note.md` (21 720 từ `wc -w`, 1 549 dòng, không có khối mã Python), `exercises.md` (5 079 từ, Bài tập 05.15–05.28) và deck `lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` (81 trang) là nguồn nội dung đã qua rà soát 2026-11; bản dựng lại giữ nội dung đúng của chúng và đổi thứ tự, độ dài, văn phong theo quy định mới. Bài 05 chưa có gói mã: gói `materials/lec-05/code/` viết mới (mục 10).
>
> Căn cứ: yêu cầu người dùng 2026-12-23 (NT-DSFA-16); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-15, NT-DSFA-16 a–g, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md` BT1–BT13; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `sources/source.md` (dòng Bài 5: "Tạo shingle, tính độ tương đồng Jaccard và giải thích vì sao chữ ký MinHash bảo toàn xác suất tương đồng", tiên quyết "Băm, tập hợp, vector và xác suất cơ bản", MMDS 3e Chương 3 §3.1–3.3; tình huống mở bài "Phát hiện tài liệu hoặc trang web gần trùng trong một kho văn bản lớn | So sánh từng cặp tạo số phép so sánh bậc hai"; dòng 472 "chuyển MinHash khỏi bài lấy mẫu và đặt sau Shingling"; Bài 6 "dùng chữ ký MinHash của buổi 5"); `sources/reference-slides/README.md` hàng 5; mẫu `planning/lec-13/outline.md`, dàn ý mới `planning/lec-04/outline.md` (cùng đợt) và `planning/lec-02/outline.md` §7.1 (số hiệu Bài 02 mới).
>
> Người lập: tác tử lập kế hoạch. Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), Chương 3, tệp `sources/textbooks/mmds-3e-ch03-finding-similar-items.pdf` ("tr. X" là trang in; trang PDF $p$ = trang in $71+p$; §3.1 tr.74–78, §3.2 tr.78–81, §3.3 tr.81–91, §3.4 tr.91–92); **SL-MMDS** = trang chiếu chính thức `sources/reference-slides/mmds/ch03-lsh.pdf` (59 trang); **CS246** = `sources/reference-slides/stanford-cs246/03-lsh.pdf` (54 trang). So sánh cụm (số trang PDF): bài toán và quy mô (SL-MMDS tr.14–15, 24 ≡ CS246 tr.14), shingling (SL-MMDS tr.19–23 ≡ CS246 tr.18–20), ma trận đặc trưng (SL-MMDS tr.26–28 ≡ CS246 tr.21–22), MinHash và xác suất trùng (SL-MMDS tr.29–37 ≡ CS246 tr.24–32), quét hàng một lượt và họ hàm $((a x+b)\bmod p)\bmod N$ (SL-MMDS tr.39 ≡ CS246 tr.33): nội dung trùng, chọn MMDS theo quy tắc học phần. CS246 tr.28 ("giá trị MinHash là số hàng gốc hay số theo thứ tự hoán vị: không quan trọng, miễn nhất quán") là điểm riêng có ích, dùng cho Nhận xét ở Mục 4.2; ghi `review-log.md`.
>
> **Số hiệu Bài 02** ghi theo dàn ý mới `planning/lec-02/outline.md` §7.1, kèm dấu **[B02 mới]**: Định nghĩa 02.6 (phép gộp kết hợp, giao hoán), Định nghĩa 02.8 (Map), Định nghĩa 02.9 (Reduce), Thuật toán 02.11 (một công việc MapReduce, `CÔNG-VIỆC-MAPREDUCE`), Định nghĩa 02.19 (Combine), Mệnh đề 02.21. Người soạn đối chiếu lại với ghi chú Bài 02 đã duyệt trước khi đẩy (tìm "[B02 mới]"). Bài 01 không dựng lại trong đợt này: số hiệu Bài 01 giữ (Định nghĩa 01.4 lượt quét, 01.8 hàm băm, 01.9 Jaccard, 01.10 bài toán cặp gần trùng, 01.13 mô hình chi phí; Ví dụ 01.8 kho một triệu). Mọi con số đánh dấu [tính lại ✓] đã được tính lại bằng phân số đúng trong `scratchpad/lec05/calc/check.py`, `mr.py`, `sw.py` (2026-12-23); người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16), kể cả nhãn trong chứng minh (bản cũ có "**Bước 1 (khởi tạo).**", "**Bước 2 (duy trì).**", "**Bước 3 (kết thúc).**" trong chứng minh Mệnh đề 05.19 cũ và nhãn bước trong chứng minh Mệnh đề 05.14 cũ: đổi thành nhãn nội dung, ví dụ "**Khởi tạo.** **Duy trì.** **Kết thúc.**").

## 0. Tóm tắt quyết định

- **Hai bài toán** (theo gợi ý của điều phối viên, khớp hai nửa của MMDS §3.2 và §3.3; mỗi bài toán có đầu vào, đầu ra và giới hạn riêng):
  - Bài toán 1 (biểu diễn tài liệu để đo tương đồng): cho một tài liệu là chuỗi ký tự, lập một tập hữu hạn sao cho hai tài liệu có nhiều đoạn văn chung thì hai tập có độ tương đồng Jaccard (Định nghĩa 01.9) lớn; giới hạn: bộ nhớ của tập tỷ lệ với độ dài tài liệu và thời gian lập tập tuyến tính theo độ dài (MMDS §3.2, tr.78–81).
  - Bài toán 2 (ước lượng Jaccard nhanh): cho $C$ tập trên một vũ trụ $R$ phần tử, lập cho mỗi tập một véc-tơ ngắn $n$ số (chữ ký) sao cho tỷ lệ tọa độ trùng của hai chữ ký ước lượng Jaccard của hai tập; giới hạn: $n\ll$ kích thước tập, một lượt đọc dữ liệu, bộ nhớ $\Theta(nC)$ (MMDS §3.3, tr.81–87).
  - Lý do hai bài toán: hai đầu ra khác nhau (một tập; một véc-tơ số nguyên độ dài cố định), hai giới hạn khác nhau (độ dài tài liệu $\ell$; số tập $C$ và số hàng $R$). Bài toán 1 cho đầu vào của bài toán 2.
- **Thuật toán chính** (vòng đầy đủ bước 5–8):
  - Bài toán 1: **tạo tập $k$-shingle** `TẠO-TẬP-SHINGLE` (Thuật toán 05.3 cũ; MMDS §3.2.1). Lý do: là thao tác cơ bản, mọi cải tiến (chuẩn hóa khoảng trắng, chọn $k$, băm) giữ khung của nó.
  - Bài toán 2: **chữ ký MinHash theo hoán vị** `CHỮ-KÝ-HOÁN-VỊ` (MMDS §3.3.2–3.3.4). Lý do: định lý xác suất trùng (Định lý 05.10 cũ) được phát biểu và chứng minh trên hoán vị; tính đúng của phiên bản hàm băm dẫn về nó. Bản cũ không có mã giả cho phiên bản hoán vị (chỉ có định nghĩa); bản mới thêm một listing ngắn (≤ 10 dòng) để có vòng đầy đủ.
- **Chuỗi cải tiến** (giới hạn có số của bước trước mở bước sau):
  1. Bài toán 1, cải tiến (mạch 3, Mục 3): chuẩn hóa khoảng trắng và chọn $k$ (quy tắc $20^k\gg$ độ dài; $k=5$ cho thư điện tử, $k=9$ cho bài báo), rồi **băm shingle thành mã 4 byte** `TẠO-TẬP-MÃ`. Giới hạn mở: tài liệu $50\,000$ ký tự, $k=9$ có $49\,992$ cửa sổ; lưu nguyên văn tối đa $9\cdot49\,992=449\,928$ byte, gấp $\approx9$ lần tài liệu [tính lại ✓]; mã 4 byte còn $\le4\cdot49\,992=199\,968$ byte [tính lại ✓], vẫn $\approx4$ lần tài liệu (MMDS tr.81).
  2. Từ bài toán 1 sang bài toán 2 (mở mạch 4): so hai tập mã $\approx10^5$ phần tử cho mỗi cặp, kho $10^6$ tài liệu có $499\,999\,500\,000$ cặp [tính lại ✓]: $\approx5\cdot10^{16}$ phép so; chữ ký $n=250$ còn $\approx1{,}25\cdot10^{14}$ (Ví dụ 05.1 cũ, MMDS Ví dụ 3.10, tr.92).
  3. Bài toán 2, cải tiến (mạch 5, Mục 5): **hàm băm thay hoán vị, quét hàng một lượt** `TÍNH-CHỮ-KÝ` (Thuật toán 05.18 cũ; MMDS §3.3.5). Giới hạn mở: một hoán vị của $R=2^{32}$ hàng cần lưu $2^{32}$ số 4 byte $=17\,179\,869\,184$ byte $=16$ GiB; $n=250$ hoán vị cần $\approx4{,}3\cdot10^{12}$ byte [tính lại ✓]; ngoài ra quét theo thứ tự hoán vị là truy cập ngẫu nhiên.
  4. Bài toán 2, cải tiến tiếp (mạch 5, Mục 5.4): **một hàm băm cho cả chữ ký bằng cách chia nhóm hàng** `TÍNH-CHỮ-KÝ-THEO-NHÓM` (MMDS §3.3.6–3.3.7, tr.86–90, Ví dụ 3.9). Giới hạn mở: `TÍNH-CHỮ-KÝ` cần $nR=250\cdot2^{32}\approx1{,}07\cdot10^{12}$ phép băm và $nL\le250\cdot10^6\cdot49\,992\approx1{,}25\cdot10^{13}$ phép $\min$ cho kho một triệu tài liệu [tính lại ✓]; chia nhóm còn $R\approx4{,}3\cdot10^9$ phép băm và $L\le4{,}9992\cdot10^{10}$ phép $\min$, đổi lại mỗi tọa độ chỉ dựa trên một nhóm hàng và ước lượng có thể lệch ($1/3$ so với $1/2$ ở MMDS Ví dụ 3.9) [tính lại ✓]. Tính chữ ký bằng MapReduce khi ma trận chia theo hàng (MMDS Bài 3.3.7 (!)) giữ làm bài tập, dẫn số Bài 02 mới (mục 3.5, Q2).
  - Điều kiện của họ hàm băm (affine là hoán vị khi và chỉ khi $\gcd(\alpha,R)=1$; họ affine mod 5 cho tần suất trùng $13/20$ thay vì $2/3$) là kết quả phụ của cải tiến 3, không phải cải tiến riêng.
- **Thuật toán và kết quả phụ** (vòng rút gọn hoặc đọc thêm, GC-DSFA-15): Jaccard đa tập (MMDS §3.1.3) và shingle theo từ dừng (MMDS §3.2.4): vùng đọc thêm gập; không mục tiêu nào gắn với chúng. Chia nhóm hàng (đọc thêm ở bản cũ) chuyển vào thân bài làm cải tiến 4.
- **Ví dụ xuyên suốt** (giữ ví dụ cũ, VP-DSFA-6):
  - chuỗi `abcdabd` và `abcxabd` ($k=2$: Jaccard $3/7$; MMDS Ví dụ 3.3 cho `abcdabd`) cho bài toán 1;
  - **bốn tập đặc trưng** $S_1=\{\mathrm a,\mathrm d\}$, $S_2=\{\mathrm c\}$, $S_3=\{\mathrm b,\mathrm d,\mathrm e\}$, $S_4=\{\mathrm a,\mathrm c,\mathrm d\}$ (MMDS Hình 3.2) cho bài toán 2: hoán vị, hai hàm băm hàng, vết quét (và lời giải MapReduce hai khối hàng của bài tập); **tám hàng của MMDS Hình 3.5** cho chia nhóm hàng;
  - **kho một triệu tài liệu** (MMDS Ví dụ 3.10) cho quy mô, nhắc lại trong Tổng kết và Tình huống 05.1.
- **Độ dài dự kiến:** ghi chú $\approx15\,900$ từ `wc -w` không kể khối mã (mục 7.1; trần mục tiêu 16 000), giảm từ 21 720; `exercises.md` $\approx5\,000$ từ (không tính vào ghi chú).
- **Số trang deck dự kiến:** 66 trang giảng (trần 72) + 13 trang recitation (trần 14), sáu mạch (mục 4.3).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

- **Tên bài:** "Bài 05 — Biểu diễn tương đồng: shingling và chữ ký MinHash". Giữ hai từ tiếng Anh theo VP-DSFA-10 với lý do ghi ở bảng thuật ngữ (mục 5): "shingle" chưa có thuật ngữ tiếng Việt thông dụng (bản cũ và các bài 06, 08 đã dùng "shingle"); "MinHash" là tên riêng của phương pháp (Broder 1997, Broder và cộng sự 1998). Tên tệp deck giữ (NT-DSFA-16 g). Thêm "chữ ký" so với tên cũ để tên nêu đủ hai đầu ra.
- **Câu hỏi trung tâm (một ý, chỉ dùng từ sinh viên đã có, VP25):** "Làm thế nào để đo nhanh mức giống nhau của hai tài liệu trong một kho rất nhiều tài liệu?" (từ "Jaccard", "tập", "kho" sinh viên đã có từ Bài 01).
- **Luận điểm bìa (NT11, ≤ 22 âm tiết, không `<br>`):** "Chữ ký ngắn giữ được mức giống nhau của hai tài liệu." (12 âm tiết; "chữ ký" giải nghĩa ở ghi chú diễn giả của bìa).
- **Đối tượng của đoạn dẫn (GC-DSFA-2, ba đến năm):** tập $k$-shingle; mã băm của shingle; ma trận đặc trưng; MinHash và chữ ký MinHash; thuật toán quét hàng tính ma trận chữ ký. Đoạn dẫn không có bản đồ chủ đề, không hình cấu trúc chương (bỏ `note-cau-truc-chuong-05.svg`).

## 2. Hai bài toán (bước 1–4)

### 2.1 Bài toán 1: biểu diễn tài liệu bằng tập để đo tương đồng

- **Đầu vào:** tài liệu $D$ là chuỗi $\ell$ ký tự trên bảng chữ cái $\Sigma$; tham số $k\ge1$.
- **Đầu ra:** tập hữu hạn $S(D)$ sao cho $\mathrm{SIM}(S(D_1),S(D_2))$ (Định nghĩa 01.9) lớn khi $D_1$, $D_2$ có nhiều đoạn văn chung, bất kể thứ tự các đoạn; tính được cho từng tài liệu độc lập.
- **Giới hạn:** thời gian kỳ vọng $O(\ell k)$; bộ nhớ $O(\ell)$ phần tử mỗi tài liệu.
- **Ví dụ có số (bước 2; Ví dụ 05.1 mới, dữ kiện học phần dựng, đã ghi ở review-log cũ):** `abcdabd` và `abcxabd` khác đúng một ký tự. Ba cách chọn phần tử:
  - tập ký tự: $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d\}$ và $\{\mathrm a,\mathrm b,\mathrm c,\mathrm d,\mathrm x\}$, Jaccard $4/5$ [tính lại ✓] (quá thô: mọi văn bản tiếng Anh dài có gần đủ bảng chữ cái);
  - tập cả chuỗi: hai tập một phần tử khác nhau, Jaccard $0$ [tính lại ✓] (quá mịn: một ký tự đổi làm mất mọi tương đồng);
  - tập đoạn 2 ký tự liên tiếp: $\{\mathrm{ab},\mathrm{bc},\mathrm{cd},\mathrm{da},\mathrm{bd}\}$ và $\{\mathrm{ab},\mathrm{bc},\mathrm{cx},\mathrm{xa},\mathrm{bd}\}$, Jaccard $3/7$ [tính lại ✓]. Với đoạn 3 ký tự: $1/4$ [tính lại ✓].
  - Nhắc Jaccard trên MMDS Ví dụ 3.1 (Hình 3.1, $3/8$, tr.74) một dòng trong phần tiên quyết, không làm lại.
- **Ứng dụng (bước 3):** bảng U1 (mục 2.3).
- **Tính chất (bước 4; đặt sau định nghĩa shingle ở Mục 2.1 vì cần khái niệm cửa sổ):**
  - (a) $\lvert S_k(D)\rvert\le w=\max(0,\ell-k+1)$ (Mệnh đề 05.4 cũ).
  - (b) **Mới:** đổi một ký tự (thay thế) làm $\lvert S_k(D)\setminus S_k(D')\rvert\le k$ và $\lvert S_k(D')\setminus S_k(D)\rvert\le k$, nên $\mathrm{SIM}\ge(\lvert S_k(D)\rvert-k)/(\lvert S_k(D)\rvert+k)$. Chứng minh: chỉ $k$ cửa sổ chứa vị trí bị đổi; mọi shingle của $D'$ không có trong $D$ đến từ các cửa sổ đó, và ngược lại; với $x=\lvert A\cap B\rvert\ge\lvert A\rvert-k$ và $\lvert A\cup B\rvert=\lvert A\rvert+\lvert B\setminus A\rvert\le\lvert A\rvert+k$ suy ra cận. Ví dụ: `abcdabd`, $\lvert A\rvert=5$, $k=2$: cận $3/7$, đúng bằng giá trị thật [tính lại ✓]. Ý nghĩa: sửa ít làm Jaccard giảm ít; $k$ lớn làm một lần sửa phá nhiều shingle.
  - (c) Phản ví dụ (GC9): Jaccard bằng 1 không kéo theo hai tài liệu bằng nhau: `abab` và `baba` cùng tập 2-shingle $\{\mathrm{ab},\mathrm{ba}\}$ [tính lại ✓].
  - Hai tính chất (b), (c) thay ba phản ví dụ cũ quanh Mệnh đề 05.4 (danh sách nối thêm, so với mọi phần tử) — chúng chuyển vào phần chi phí một câu.

### 2.2 Bài toán 2: ước lượng Jaccard nhanh bằng chữ ký

- **Đầu vào:** $C$ tập $S_1,\dots,S_C$ trên vũ trụ $U$ gồm $R$ phần tử (hàng), lưu thưa theo hàng (ma trận đặc trưng, $L$ ô khác 0); số nguyên $n$.
- **Đầu ra:** ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$ sao cho với mọi cặp $(c,c')$, tỷ lệ $\widehat s$ tọa độ trùng của hai cột có kỳ vọng bằng $\mathrm{SIM}(S_c,S_{c'})$ và phương sai giảm theo $n$.
- **Giới hạn:** chữ ký $n$ số mỗi tập ($n$ vài trăm, MMDS tr.83–84), một lượt đọc ma trận, bộ nhớ $\Theta(nC)$; so một cặp $n$ phép so.
- **Ví dụ có số (bước 2; Ví dụ 05.2 mới = Ví dụ 05.1 cũ, MMDS Ví dụ 3.10, tr.92 và tr.81):** kho $10^6$ tài liệu; số cặp $\binom{10^6}{2}=499\,999\,500\,000$ [tính lại ✓]; so tập mã $\approx10^5$ phép mỗi cặp: $\approx5\cdot10^{16}$; so chữ ký $n=250$: $\approx1{,}25\cdot10^{14}$; ở một micro giây mỗi cặp, chỉ riêng việc so chữ ký mất $499\,999{,}5$ giây $\approx5{,}79$ ngày [tính lại ✓]. Câu cuối của ví dụ chỉ nêu con số, không nhắc bài sau (GC-DSFA-16; một dòng nối Bài 06 chỉ ở trang cuối deck).
- **Tính chất (bước 4):** với ba loại hàng X (cả hai tập có), Y (đúng một tập có), Z (không tập nào có), $\mathrm{SIM}=x/(x+y)$; hàng Z không ảnh hưởng (MMDS §3.3.3, tr.83). Đặt ở Mục 4.3 làm Ví dụ 05.10 trước Bổ đề (đúng như bản cũ).
- **Ứng dụng (bước 3):** bảng U2 (mục 2.3).

### 2.3 Ứng dụng thực tế (bước 3; mỗi nhận định có nguồn; không số liệu hiệu năng)

Nguồn web đã kiểm bằng WebFetch ngày 2026-12-23 ("đã kiểm"; PDF tải về scratchpad và trích văn bản bằng `pdftotext`). Trong ghi chú, U1 ở đoạn ứng dụng của Mục 1.1, U2 ở Mục 1.2; mỗi `##` tối đa một khối "Trong thực hành" (GC-DSFA-13). Trích dẫn tại chỗ theo GC25; trên deck nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo".

**U1. Bài toán 1: biểu diễn tài liệu bằng tập đoạn liên tiếp** (Mục 1.1; "Trong thực hành" Mục 3)

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| Phát hiện đạo văn, trang phản chiếu, bản tin đăng lại (mô tả của giáo trình) | so tài liệu theo văn bản, không theo nghĩa; đoạn chép có thể đổi thứ tự, đổi vài từ; trang phản chiếu khác nhau ở phần đầu trang và quảng cáo; bản tin của cùng hãng thông tấn đăng ở nhiều báo kèm đoạn riêng | MMDS §3.1.2, tr.74–76 |
| MOSS (dịch vụ phát hiện đạo văn, chủ yếu cho bài lập trình) | chia tài liệu thành các $k$-gram (chuỗi con liên tiếp độ dài $k$), băm mỗi $k$-gram, giữ một phần các mã băm làm dấu vân tay; yêu cầu bỏ qua khoảng trắng, chữ hoa thường | Schleimer, Wilkerson, Aiken (2003), "Winnowing: Local Algorithms for Document Fingerprinting", SIGMOD 2003, tr.76–85, §1–§2, §5.2 (đã kiểm, bản `https://www.cs.princeton.edu/courses/archive/spring05/cos598E/bib/p76-schleimer.pdf`) |
| Elasticsearch, bộ lọc `min_hash` | tài liệu chính thức nói đầu vào của bộ lọc "thường là shingle $k$ từ" do bộ lọc `shingle` sinh; ví dụ cấu hình dùng shingle 5 từ | `https://www.elastic.co/docs/reference/text-analysis/analysis-minhash-tokenfilter` (đã kiểm) |
| Lọc dữ liệu huấn luyện mô hình ngôn ngữ (NearDup) | tách tài liệu theo khoảng trắng, lấy tập các 5-gram từ liên tiếp, băm mỗi 5-gram | Lee và cộng sự (2022), "Deduplicating Training Data Makes Language Models Better", ACL 2022, §4.2 và Phụ lục A (đã kiểm, `https://arxiv.org/abs/2107.06499`) |
| Gom cụm trang web (bài báo gốc) | tài liệu là tập các đoạn liên tiếp ("shingle"), độ giống nhau là Jaccard của hai tập; thử trên các trang do máy tìm kiếm AltaVista thu thập | Broder (1997), "On the resemblance and containment of documents", Compression and Complexity of Sequences, tr.21–29, §1–§2 (đã kiểm, bản `https://www.cs.princeton.edu/courses/archive/spring13/cos598C/broder97resemblance.pdf`; MMDS tài liệu [2]) |

**U2. Bài toán 2: chữ ký MinHash** (Mục 1.2; "Trong thực hành" Mục 4 và Mục 5)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| Thư viện datasketch (Python) | lớp `MinHash` ước lượng Jaccard; tham số `num_perm` (số hoán vị, mặc định 128) điều chỉnh độ chính xác; tài liệu nêu sai số chuẩn tối đa $1/(2\sqrt{\texttt{num\_perm}})$ — trùng Hệ quả 05.19 (= 05.15 cũ) | `https://ekzhu.com/datasketch/minhash.html` (đã kiểm) |
| Apache Spark MLlib, `MinHashLSH` | tập biểu diễn bằng véc-tơ nhị phân thưa (chỉ số khác 0 là phần tử, đúng biểu diễn theo hàng của Định nghĩa 05.11 = 05.7 cũ); $h(A)=\min_{a\in A}g(a)$ với $g$ là hàm băm ngẫu nhiên; **tập rỗng không biến đổi được**, véc-tơ đầu vào phải có ít nhất một phần tử khác 0 (dùng ở Tình huống 05.2) | `https://spark.apache.org/docs/latest/ml-features.html#minhash-for-jaccard-distance` (đã kiểm) |
| Elasticsearch, bộ lọc `min_hash` | sinh chữ ký MinHash cho luồng token để ước lượng độ tương đồng tài liệu; tham số `hash_count`, `bucket_count`, `hash_set_size` | URL ở U1 (đã kiểm) |
| Lọc dữ liệu huấn luyện mô hình ngôn ngữ (NearDup) | MinHash xấp xỉ Jaccard của hai tập 5-gram; với cặp ứng viên tính Jaccard thật, giữ khi trên 0,8, rồi lọc tiếp bằng khoảng cách sửa | Lee và cộng sự (2022), §4.2, Phụ lục A (đã kiểm). Không dùng số $9\,000$, $b=20$, $r=450$ trong chữ sinh viên đọc (thuộc chia dải của Bài 06) |
| Khách hàng, sản phẩm, đánh giá phim (mô tả của giáo trình) | khách hàng là tập sản phẩm đã mua, phim là tập người xem; tương đồng Jaccard thấp (ví dụ 20%) vẫn có nghĩa | MMDS §3.1.3, tr.76–77 |

Không dùng số tài liệu, dung lượng hay ngưỡng của Broder (1997) trong thân bài (chỉ dẫn ở tài liệu tham khảo). Không viết "Google dùng MinHash" (MMDS §3.1.2 chỉ nói Google News gom bản tin, không nói phương pháp).

## 3. Thuật toán (bước 5–9)

Quy ước chung: tên hàm con trong mã giả viết HOA-NỐI-GẠCH; hàm Python cùng tên không dấu, chữ thường, gạch dưới (GC29, NT-DSFA-16 e). Mỗi listing ≤ 20 dòng (NT-DSFA-14 "Mật độ trang listing"). Mô hình chi phí: Định nghĩa 01.13 (thao tác cơ bản: đọc một ký tự, một phép băm số nguyên, một phép so hay $\min$; tra và chèn bảng băm $O(1+k)$ kỳ vọng cho khóa dài $k$). Mã giả dùng `algorithm` với khối ```` ```text ```` như bản cũ (GC-DSFA-9).

### 3.1 Thuật toán chính bài toán 1: tạo tập shingle (vòng đầy đủ, mạch 2, Mục 2)

- **Vai:** chính. **Nguồn:** MMDS §3.2.1, tr.78, Ví dụ 3.3; SL-MMDS tr.19–20 (CS246 tr.18–19 tương đương; chọn MMDS).
- **Ý tưởng (bước 5):** trượt một cửa sổ độ dài $k$ dọc tài liệu, mỗi vị trí cho một chuỗi con; bỏ trùng bằng bảng băm. Tương tự đếm từ trong một tài liệu (một lượt, bảng băm; ví dụ đếm từ của Bài 02), khác ở phần tử: chuỗi con chồng lấn thay cho từ tách bởi khoảng trắng, và chỉ ghi có hay không, không đếm.
- **Định nghĩa (giữ Định nghĩa 05.2 cũ):** cửa sổ $D[j:j+k]$ (ký tự $j,\dots,j+k-1$), $0\le j\le\ell-k$; $S_k(D)=\{D[j:j+k]\}$ (giữ ký hiệu bản cũ); $w=\max(0,\ell-k+1)$; $S_k(D)=\varnothing$ khi $\ell<k$ (dùng ở Tình huống 05.2).
- **Mã giả (bước 6; ~8 dòng, một thủ tục):**
  - `TẠO-TẬP-SHINGLE(D, k)`: $S\leftarrow$ bảng băm rỗng; với $j=0,\dots,\ell-k$: $s\leftarrow D[j:j+k]$; nếu $s\notin S$ thì chèn $s$; trả $S$.
  - Nhãn bước dùng chung (GC29): **[khởi tạo] [cắt cửa sổ] [tra và chèn] [trả tập]**.
- **Chạy tay (ngay sau mã giả; `abcdabd`, $k=2$; bảng một hàng mỗi cửa sổ; Ví dụ 05.4 mới = Ví dụ 05.2 cũ):**

  | $j$ | cửa sổ | đã có? | $S$ sau bước |
  |---|---|---|---|
  | 0 | ab | không | {ab} |
  | 1 | bc | không | {ab, bc} |
  | 2 | cd | không | {ab, bc, cd} |
  | 3 | da | không | {ab, bc, cd, da} |
  | 4 | ab | có | không đổi |
  | 5 | bd | không | {ab, bc, cd, da, bd} |

  Sáu cửa sổ, năm shingle [tính lại ✓]; khớp MMDS Ví dụ 3.3.
- **Cài đặt (bước 7):** ghi chú: hàm `tao_tap_shingle(D, k)` (≈ 10 dòng, gập; dùng `set`); deck: điểm cần chú ý (`range(len(D) - k + 1)` rỗng khi $\ell<k$; `set` của Python là bảng băm; cắt chuỗi tốn $k$ thao tác).
- **Đánh giá (bước 8):**
  - Bất biến và tính đúng (Mệnh đề 05.6 mới = Mệnh đề 05.4 cũ, chứng minh bằng bất biến): trước cửa sổ $j$, $S$ là tập các chuỗi của cửa sổ $0..j-1$, không phần tử trùng. Nhãn chứng minh **Khởi tạo. Duy trì. Kết thúc.**
  - Chi phí: $w$ lần cắt và băm khóa dài $k$: thời gian kỳ vọng $O(1+wk)$; bộ nhớ $\lvert S\rvert\le w$ chuỗi, tối đa $wk$ ký tự. Xấu nhất của bảng băm: va chạm dồn, $O(w^2k)$ (một câu, thay phản ví dụ "so với mọi phần tử" cũ).
  - **Giới hạn có số mở mạch 3:** `touch down` và `touchdown` có tập 9-shingle khác nhau vì khoảng trắng (MMDS Ví dụ 3.4, tr.78); tài liệu $50\,000$ ký tự, $k=9$: $49\,992$ cửa sổ, lưu nguyên văn tới $449\,928$ byte [tính lại ✓].

### 3.2 Cải tiến bài toán 1: chuẩn hóa, chọn $k$ và băm shingle (vòng rút gọn, mạch 3, Mục 3)

- **Vai:** cải tiến. **Nguồn:** MMDS §3.2.2–3.2.3, tr.79–80; SL-MMDS tr.21.
- **Ý tưởng:** (i) thay mọi dãy khoảng trắng bằng một dấu cách trước khi cắt; (ii) chọn $k$ đủ lớn để xác suất một shingle bất kỳ xuất hiện trong một tài liệu là thấp: với 27 ký tự có $27^5=14\,348\,907$ chuỗi 5 ký tự [tính lại ✓], nhưng chữ cái thông dụng chỉ khoảng 20, quy tắc của MMDS là so $20^k$ với độ dài tài liệu: $k=5$ cho thư điện tử, $k=9$ cho bài báo dài (Nhận xét 05.7 mới = Nhận xét 05.5 cũ); (iii) băm mỗi 9-shingle về một số 4 byte: $27^9\approx7{,}6\cdot10^{12}>2^{32}=4\,294\,967\,296$, nên phải có va chạm [tính lại ✓]; nhưng $20^4=160\,000$ chuỗi 4 ký tự thông dụng chỉ dùng $\approx3{,}7\cdot10^{-5}$ không gian 4 byte, còn 9-shingle băm về 4 byte phân biệt tốt hơn (MMDS tr.80) [tính lại ✓].
- **Mã giả (~8 dòng):** `TẠO-TẬP-MÃ(D, k, g)`: $D\leftarrow$ `CHUẨN-HÓA-KHOẢNG-TRẮNG(D)`; với mỗi cửa sổ $s$: chèn $g(s)$ vào tập; trả tập. Nhãn **[chuẩn hóa] [cắt cửa sổ] [băm] [tra và chèn]** (dùng lại nhãn của 3.1, thêm hai nhãn).
- **Chạy tay (rút gọn; Ví dụ 05.5 mới = Ví dụ 05.4 cũ, MMDS Ví dụ 3.4, tr.78):** hai câu `The plane was ready for touch down` và `The quarterback scored a touchdown`, $k=9$. Giữ dấu cách: 26 và 26 shingle, không shingle chung (`touch dow`, `ouch down` so với `touchdown`), Jaccard $0$; bỏ mọi khoảng trắng: 20 và 22 shingle, chung đúng `touchdown`, Jaccard $1/41$ [tính lại ✓]. Bảng hai dòng (quy ước | số chung | Jaccard).
- **Kết quả (Mệnh đề 05.9 mới = Mệnh đề 05.6 cũ):** nếu $g$ đơn ánh trên $S_k(D_1)\cup S_k(D_2)$ thì $\mathrm{SIM}(g(S_1),g(S_2))=\mathrm{SIM}(S_1,S_2)$; va chạm có thể làm tăng hay giảm Jaccard. Phản ví dụ cũ ($1/3\to1/2$) giữ; kiểm thêm trên `abcdabd`/`abcxabd`: mã $(5\cdot\mathrm{idx}_1+\mathrm{idx}_2)\bmod7$ đưa Jaccard $3/7$ thành $1$ [tính lại ✓] — dùng làm câu hỏi tự kiểm tra Mục 3.
- **Chi phí:** thêm $w$ phép băm khóa dài $k$; bộ nhớ $4\lvert S\rvert\le4w$ byte: $199\,968$ byte cho tài liệu $50\,000$ ký tự [tính lại ✓]. Nhận xét 05.10 "Trong thực hành" (thay đoạn in đậm cũ): tập mã vẫn khoảng 4 lần tài liệu (MMDS tr.81).
- **Giới hạn có số mở mạch 4:** Ví dụ 05.2 ($5\cdot10^{16}$ phép so cho kho một triệu tài liệu).
- **Đọc thêm (GC-DSFA-15):** shingle theo từ dừng (MMDS §3.2.4, Ví dụ 3.5 Sudzo, chín shingle [tính lại ✓ bằng `sw.py`]) và Jaccard đa tập (MMDS §3.1.3, Ví dụ 3.2, $1/3$).

### 3.3 Thuật toán chính bài toán 2: chữ ký MinHash theo hoán vị (vòng đầy đủ, mạch 4, Mục 4)

- **Vai:** chính. **Nguồn:** MMDS §3.3.1–3.3.4, tr.81–84, Ví dụ 3.6–3.7, Hình 3.2–3.3; SL-MMDS tr.26–38 (CS246 tr.21–32 tương đương; chọn MMDS; CS246 tr.28 cho Nhận xét về giá trị trả về).
- **Ý tưởng (bước 5):** sắp các hàng theo một hoán vị ngẫu nhiên; MinHash của một tập là phần tử đứng đầu của nó theo thứ tự đó. Hai tập cùng phần tử đứng đầu khi phần tử đứng đầu của hợp nằm trong giao. Tương tự chọn ngẫu nhiên một phần tử đại diện cho mỗi tập, khác ở chỗ hai tập dùng chung một thứ tự nên hai phần tử đại diện trùng nhau đúng khi phần tử đầu của hợp nằm trong giao.
- **Định nghĩa:** ma trận đặc trưng và biểu diễn theo hàng (Định nghĩa 05.11 mới = 05.7 cũ; $L=9$, $RC=20$ trên bốn tập [tính lại ✓]); hạng $\mathrm{rank}_\pi$, $h_\pi(S)=\arg\min_{u\in S}\mathrm{rank}_\pi(u)$ (Định nghĩa 05.12 = 05.8 cũ); chữ ký $\sigma(S)=(h_{\pi_1}(S),\dots,h_{\pi_n}(S))$, ma trận chữ ký, $\widehat s$ (Định nghĩa 05.13 = 05.11 cũ). Quy ước tập rỗng: $h_\pi(\varnothing)=+\infty$ (dùng ở Tình huống 05.2).
- **Công thức trung tâm (deck: nhãn số hạng NT31):** $\Pr[h_\pi(S)=h_\pi(T)]=\dfrac{\underbrace{\lvert S\cap T\rvert}_{(1)\ \text{hàng X}}}{\underbrace{\lvert S\cup T\rvert}_{(2)\ \text{hàng X và Y}}}$ và $\widehat s=\frac1n\sum_{i=1}^n\mathbf 1[h_{\pi_i}(S)=h_{\pi_i}(T)]$. Màu `\tA` cho X, `\tB` cho Y trong cả deck (NT32); hàng Z không tô.
- **Mã giả (bước 6; ~10 dòng, ba thủ tục ngắn; Thuật toán 05.14 mới):**
  - `MINHASH(S, π)`: với $u$ theo thứ tự $\pi$: nếu $u\in S$ trả $u$; trả $+\infty$.
  - `CHỮ-KÝ-HOÁN-VỊ(S_1..S_C, π_1..π_n)`: với $i=1..n$, với $c=1..C$: $\mathrm{SIG}[i][c]\leftarrow$ `MINHASH(S_c, π_i)`; trả $\mathrm{SIG}$.
  - `ƯỚC-LƯỢNG-JACCARD(SIG, c, c')`: đếm $i$ có $\mathrm{SIG}[i][c]=\mathrm{SIG}[i][c']$, chia $n$.
  - Nhãn bước dùng chung: **[duyệt theo thứ tự] [phần tử đầu] [ghi chữ ký] [đếm trùng]**.
- **Chạy tay (ngay sau mã giả; bốn tập đặc trưng; hai hoán vị $\pi_1=(\mathrm e,\mathrm a,\mathrm b,\mathrm c,\mathrm d)$, $\pi_2=(\mathrm d,\mathrm a,\mathrm c,\mathrm e,\mathrm b)$ là hai thứ tự cảm sinh bởi hai hàm băm của MMDS Ví dụ 3.8, chọn để mạch 5 dùng lại cùng số; Ví dụ 05.9 cũ):**

  | | $S_1=\{a,d\}$ | $S_2=\{c\}$ | $S_3=\{b,d,e\}$ | $S_4=\{a,c,d\}$ |
  |---|---|---|---|---|
  | $\pi_1$ | a | c | e | a |
  | $\pi_2$ | d | c | d | d |

  $\widehat s(S_1,S_4)=1$ so với $\mathrm{SIM}=2/3$; $\widehat s(S_1,S_3)=1/2$ so với $1/4$; $\widehat s(S_2,S_4)=0$ so với $1/3$ [tính lại ✓]. Thứ tự $(\mathrm b,\mathrm e,\mathrm a,\mathrm d,\mathrm c)$ của MMDS Ví dụ 3.7 cho $h=(\mathrm a,\mathrm c,\mathrm b,\mathrm a)$ [tính lại ✓]: giữ làm Ví dụ 05.8 trước Định nghĩa 05.12 (một hoán vị, hình `minhash-hoan-vi.svg`).
- **Cài đặt (bước 7):** ghi chú: `minhash`, `chu_ky_hoan_vi`, `uoc_luong_jaccard` (≈ 15 dòng, gập); deck: điểm cần chú ý (hoán vị lưu dưới dạng mảng hạng `rank[u]`; giá trị trả về là phần tử hay hạng đều được, miễn nhất quán — CS246 tr.28).
- **Đánh giá (bước 8):**
  - Bổ đề 05.15 (= Bổ đề 05.9 cũ; phần tử đứng đầu của tập $A$ dưới hoán vị đều là đều trên $A$; chứng minh song ánh) → **Định lý 05.16** (= Định lý 05.10 cũ; xác suất trùng bằng Jaccard; giả thiết: $\pi$ đều trên mọi hoán vị, $S\cup T\ne\varnothing$). Ví dụ 05.11 kiểm trên cả 120 hoán vị cho cặp $S_1,S_4$: 80 hoán vị cho trùng, $80/120=2/3$ [tính lại ✓]; năm cặp còn lại ($0,30,0,40,24$ [tính lại ✓]) để cho MMDS Bài 3.3.1 (b) trong `exercises.md` (Q4). Giữ một phản ví dụ (tập rỗng: hai cột toàn $+\infty$ luôn trùng); bỏ hai phản ví dụ còn lại (hai $\pi$ độc lập; $\pi$ cố định) vào câu hỏi tự kiểm tra (GC28).
  - Mệnh đề 05.17 (= 05.12 cũ; $\mathbb E[\widehat s]=s$, không cần các $\pi_i$ độc lập). Mệnh đề 05.18 (= 05.14 cũ; $\mathrm{Var}[\widehat s]=s(1-s)/n$ khi các $\pi_i$ độc lập). Hệ quả 05.19 (= 05.15 cũ; độ lệch chuẩn $\le1/(2\sqrt n)$). Ví dụ 05.12 (= 05.10 cũ; $s=2/3$: $n=100$ cho $\approx0{,}047$ so với cận $0{,}05$; $n=250$ cho $\approx0{,}030$ so với $\approx0{,}032$ [tính lại ✓]).
  - Chi phí (Mệnh đề 05.20 = 05.13 cũ, thêm chi phí tính): so một cặp $n$ phép so; mọi cặp $nC(C-1)/2$; tính bằng hoán vị: `MINHASH` duyệt tới phần tử đầu, xấu nhất $R$ bước mỗi tập mỗi hoán vị, tức $nRC$.
  - **Giới hạn có số mở mạch 5:** lưu một hoán vị của $R=2^{32}$ hàng: $2^{32}\cdot4=17\,179\,869\,184$ byte (16 GiB); $n=250$: $\approx4{,}3\cdot10^{12}$ byte [tính lại ✓]; duyệt theo thứ tự hoán vị là truy cập ngẫu nhiên vào ma trận lưu theo hàng.
- **Nhận xét 05.21 "Trong thực hành" (một khối, Mục 4):** datasketch mặc định 128 hoán vị và nêu sai số chuẩn tối đa $1/(2\sqrt{n})$ (U2): với $n=128$ cận là $\approx0{,}044$ [tính lại ✓: $1/(2\sqrt{128})=0{,}0442$]. Thay đoạn in đậm "Trong thực hành" cũ của Mục 3 và 4.

### 3.4 Cải tiến bài toán 2: hàm băm thay hoán vị, quét hàng một lượt (vòng rút gọn có đủ tính đúng và chi phí, mạch 5, Mục 5.1–5.3)

- **Vai:** cải tiến (thuật toán dùng thật; vòng rút gọn ở phần ý tưởng vì dùng lại Định lý 05.16, nhưng giữ đủ chạy tay, tính đúng, chi phí vì Bài 06, 08, 09, 10, 11, 12 dẫn tính đúng của nó). **Nguồn:** MMDS §3.3.5, tr.84–86, Ví dụ 3.8, Hình 3.4; SL-MMDS tr.39 (CS246 tr.33 tương đương).
- **Ý tưởng:** thay hoán vị bằng hàm băm hàng $f:\{0,\dots,R-1\}\to\{0,\dots,R-1\}$; nếu $f$ là song ánh thì $f$ cảm sinh một hoán vị, và giá trị $\min_{r\in S}f(r)$ là hạng của phần tử đứng đầu. Lấy min thì không cần duyệt theo thứ tự hoán vị: đọc hàng theo thứ tự lưu trữ, mỗi ô khác 0 cập nhật $n$ ô chữ ký bằng phép $\min$.
- **Ví dụ dẫn (Ví dụ 05.13 mới = 05.11 cũ):** $f_1(r)=(r+1)\bmod5$, $f_2(r)=(3r+1)\bmod5$ với hàng $\mathrm a,\dots,\mathrm e$ đánh số $0..4$: $f_1=(1,2,3,4,0)$, $f_2=(1,4,2,0,3)$; thứ tự cảm sinh $\pi_1=(\mathrm e,\mathrm a,\mathrm b,\mathrm c,\mathrm d)$, $\pi_2=(\mathrm d,\mathrm a,\mathrm c,\mathrm e,\mathrm b)$ — đúng hai hoán vị của chạy tay mục 3.3 [tính lại ✓].
- **Định nghĩa 05.22 (= 05.17 cũ):** bài toán tính $\mathrm{SIG}$: đầu vào biểu diễn theo hàng và $n$ hàm băm; đầu ra $\mathrm{SIG}[i][c]=\min_{r\in S_c}f_i(r)$, bằng $+\infty$ khi $S_c=\varnothing$; giá trị canh $+\infty$.
- **Mã giả (bước 6; ~14 dòng, hai thủ tục; Thuật toán 05.23 = 05.18 cũ):**
  - `TÍNH-CHỮ-KÝ(hàng, f_1..f_n, C)`: $\mathrm{SIG}\leftarrow n\times C$ ô $+\infty$; với mỗi hàng $r$ (theo thứ tự lưu): $v\leftarrow(f_1(r),\dots,f_n(r))$; `CẬP-NHẬT-HÀNG(SIG, v, cột khác 0 của r)`; trả $\mathrm{SIG}$.
  - `CẬP-NHẬT-HÀNG(SIG, v, K)`: với mỗi $c\in K$, với $i=1..n$: $\mathrm{SIG}[i][c]\leftarrow\min(\mathrm{SIG}[i][c],v_i)$.
  - Nhãn bước dùng chung: **[khởi tạo $+\infty$] [băm hàng] [cập nhật min] [trả chữ ký]**.
- **Chạy tay (Ví dụ 05.14 mới = 05.12 cũ; bảng một hàng mỗi hàng ma trận, ô đổi tô đậm; deck dùng `fragment`):**

  | hàng | $f_1,f_2$ | cột khác 0 | $\mathrm{SIG}$ sau hàng (dòng $f_1$; dòng $f_2$) |
  |---|---|---|---|
  | a (0) | 1, 1 | $S_1,S_4$ | $(1,\infty,\infty,1)$; $(1,\infty,\infty,1)$ |
  | b (1) | 2, 4 | $S_3$ | $(1,\infty,2,1)$; $(1,\infty,4,1)$ |
  | c (2) | 3, 2 | $S_2,S_4$ | $(1,3,2,1)$; $(1,2,4,1)$ |
  | d (3) | 4, 0 | $S_1,S_3,S_4$ | $(1,3,2,1)$; $(0,2,0,0)$ |
  | e (4) | 0, 3 | $S_3$ | $(1,3,0,1)$; $(0,2,0,0)$ |

  Kết quả $\mathrm{SIG}=\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix}$, 18 phép $\min$ [tính lại ✓]; khớp MMDS Ví dụ 3.8 (Hình 3.4). $\widehat s(S_1,S_4)=1$ so với $2/3$, $\widehat s(S_1,S_3)=1/2$ so với $1/4$ [tính lại ✓]. Bài 06 dẫn ma trận này (lec-06:221).
- **Cài đặt:** ghi chú: `cap_nhat_hang`, `tinh_chu_ky` (≈ 20 dòng, gập; `math.inf`); deck: điểm cần chú ý (khởi tạo bằng `inf` chứ không bằng $R$; tính $v$ một lần mỗi hàng; hàng không có ô khác 0 có thể bỏ khi dữ liệu lưu thưa).
- **Đánh giá:**
  - Mệnh đề 05.24 (= Mệnh đề 05.19 cũ) và Hệ quả 05.25 (= Hệ quả 05.20 cũ, thứ tự quét; Mục 5.4 dùng): bất biến "sau khi xử lý tập hàng $H$, $\mathrm{SIG}[i][c]=\min_{r\in S_c\cap H}f_i(r)$ (bằng $+\infty$ khi giao rỗng)"; nhãn **Khởi tạo. Duy trì. Kết thúc.**; thứ tự quét không đổi kết quả. Giữ một phản ví dụ (khởi tạo bằng 0 thay vì $+\infty$ cho mọi ô bằng 0); hai phản ví dụ cũ còn lại vào câu hỏi tự kiểm tra. **Bài 09, 10, 11, 12 dẫn Mệnh đề 05.19 cũ** (mục 7.3).
  - Mệnh đề 05.26 (= 05.21 cũ): thời gian $nC+nR+RC+nL$ với ma trận đặc, $nC+nR+nL$ với biểu diễn theo hàng; bộ nhớ $\Theta(nC)$ ngoài dữ liệu; một lượt (Định nghĩa 01.4). Ví dụ 05.15 (= 05.13 cũ): $n=2$, $C=4$, $R=5$, $L=9$: $8+10+20+18=56$ và $8+10+18=36$ [tính lại ✓].
  - **Kết quả phụ: điều kiện của hàm băm** (Mệnh đề 05.27 = 05.22 cũ): $r\mapsto(\alpha r+\beta)\bmod R$ là hoán vị khi và chỉ khi $\gcd(\alpha,R)=1$; ví dụ $R=4$, $\alpha=2$ không phải hoán vị. Sửa câu sai của MMDS tr.85 ("chỉ vì 5 là số nguyên tố") một lần, không ghi "MMDS sai" (quyết định review-log cũ: không đính chính trong thân bài, chỉ phát biểu đúng). Nhận xét 05.28 (= 05.23 cũ): song ánh chưa đủ; họ 20 hàm affine mod 5 ($\alpha\in\{1,..,4\}$, $\beta\in\{0,..,4\}$) cho tần suất trùng $13/20$ với $(S_1,S_4)$ so với $2/3$ và $7/20$ với $(S_2,S_4)$ so với $1/3$, bốn cặp còn lại đúng [tính lại ✓]; họ $((\alpha r+\beta)\bmod p)\bmod R$ của SL-MMDS tr.39 có thêm tầng va chạm khi $p>R$. Bảng sáu cặp của Tình huống 05.3 cũ đưa vào nhận xét này (bỏ tình huống).
  - **Giới hạn có số mở Mục 5.4:** kho $10^6$ tài liệu, $n=250$: $nR\approx1{,}07\cdot10^{12}$ phép băm, $nL\le1{,}25\cdot10^{13}$ phép $\min$ [tính lại ✓: $1{,}2498\cdot10^{13}$]; mỗi hàng được băm $n$ lần.

### 3.5 Cải tiến tiếp bài toán 2: một hàm băm cho cả chữ ký, chia nhóm hàng (vòng rút gọn, mạch 5, Mục 5.4)

- **Vai:** cải tiến. **Nguồn:** MMDS §3.3.6–3.3.7, tr.86–90, Ví dụ 3.9, Hình 3.5 (bản cũ để ở đọc thêm; bản mới đưa vào thân bài vì đây là cải tiến của chính giáo trình, có giới hạn có số và ví dụ tính tay; nguồn gốc: Li, Owen, Zhang (2012), "One permutation hashing", NIPS 2012, MMDS tài liệu [10]). Ghi `review-log.md` lý do đổi vùng.
- **Giới hạn mở (từ mục 3.4):** `TÍNH-CHỮ-KÝ` tính $n$ giá trị băm cho mỗi hàng: $nR=250\cdot2^{32}\approx1{,}07\cdot10^{12}$ phép băm, và $nL\le250\cdot10^6\cdot49\,992\approx1{,}25\cdot10^{13}$ phép $\min$ cho kho một triệu tài liệu [tính lại ✓].
- **Ý tưởng:** chia $R$ hàng thành $n$ nhóm liên tiếp, mỗi nhóm $m=R/n$ hàng; dùng **một** hàm băm $f$; tọa độ $i$ của chữ ký là $\min f$ trên các hàng của nhóm $i$. Một lượt, mỗi hàng một phép băm, mỗi ô 1 một phép $\min$. Tọa độ mà cả hai cột đều $+\infty$ (hai tập không có phần tử trong nhóm) bị bỏ khi ước lượng (MMDS tr.88).
- **Mã giả (~12 dòng; Thuật toán 05.29 mới):**
  - `TÍNH-CHỮ-KÝ-THEO-NHÓM(hàng, f, m, C)`: $\mathrm{SIG}\leftarrow n\times C$ ô $+\infty$; với mỗi hàng $r$: $i\leftarrow\lfloor r/m\rfloor$; $v\leftarrow f(r)$; với mỗi cột $c$ khác 0 của $r$: $\mathrm{SIG}[i][c]\leftarrow\min(\mathrm{SIG}[i][c],v)$; trả $\mathrm{SIG}$.
  - `ƯỚC-LƯỢNG-BỎ-VÔ-CỰC(SIG, c, c')`: chỉ xét $i$ có ít nhất một trong hai ô hữu hạn; trả tỷ lệ trùng trên các $i$ đó.
  - Nhãn dùng lại của mục 3.4, thêm **[chọn nhóm]** và **[bỏ tọa độ rỗng]**.
- **Chạy tay (Ví dụ 05.16 mới = Ví dụ 05.16 cũ ở đọc thêm, đổi số và bổ sung vết; MMDS Ví dụ 3.9, Hình 3.5):** tám hàng $0..7$; $S_1=\{4,5,6\}$, $S_2=\{3,4,5\}$, $S_3=\{2,3,4\}$; $m=4$, $n=2$; $f(r)=(3r+1)\bmod8$ (hoán vị vì $\gcd(3,8)=1$, Mệnh đề 05.27), $f=(1,4,7,2,5,0,3,6)$. Chữ ký: $S_1=(\infty,0)$, $S_2=(2,0)$, $S_3=(2,5)$; ước lượng $1/2$, $0$, $1/2$ so với $\mathrm{SIM}=1/2,1/5,1/2$ [tính lại ✓]. Jaccard trong từng nửa: nửa đầu $0,0,1/2$, nửa sau $2/3,1/3,1/2$; kỳ vọng tỷ lệ trùng (hoán vị đều trong mỗi nhóm) $1/3,1/6,1/2$ như MMDS [tính lại ✓]. Hàm $f$ do học phần chọn (MMDS không cho hàm cụ thể); ghi `review-log.md`.
- **Đánh giá (Mệnh đề 05.30 mới):**
  - Tính đúng: bất biến của Mệnh đề 05.24 áp cho từng nhóm (Hệ quả 05.25: kết quả chỉ phụ thuộc tập hàng đã xử lý), nên $\mathrm{SIG}[i][c]=\min_{r\in S_c\cap P_i}f(r)$.
  - Xác suất: nếu $f$ thứ tự các hàng của nhóm $P_i$ như một hoán vị đều thì tọa độ $i$ trùng với xác suất $\mathrm{SIM}(S\cap P_i,T\cap P_i)$ (Định lý 05.16 trên $P_i$). Trung bình các Jaccard theo nhóm nói chung khác $\mathrm{SIM}(S,T)$; $\mathrm{SIM}(S,T)=\sum_i x_i/\sum_i(x_i+y_i)$ nằm giữa Jaccard nhỏ nhất và lớn nhất của các nhóm (bất đẳng thức trung bình phân số, chứng minh ba dòng). Không nêu chiều lệch (đó là MMDS Bài 3.3.9 (!!) trong `exercises.md`).
  - Chi phí: $R$ phép băm thay vì $nR$; $L$ phép $\min$ thay vì $nL$; khởi tạo $nC$; bộ nhớ $\Theta(nC)$. Với kho một triệu tài liệu: $2^{32}\approx4{,}3\cdot10^9$ phép băm và $\le4{,}9992\cdot10^{10}$ phép $\min$ [tính lại ✓]. Đổi lại: mỗi tọa độ chỉ dựa trên $m$ hàng; tài liệu $49\,992$ mã chia đều vào $n=250$ nhóm có trung bình $\approx200$ mã mỗi nhóm [tính lại ✓: $49\,992/250=199{,}97$], nên tọa độ $+\infty$ hiếm (giả thiết mã băm shingle phân bố đều trên $2^{32}$ giá trị, ghi rõ).
- **Nhận xét 05.31 "Trong thực hành" (một khối, Mục 5):** datasketch biến đổi mỗi giá trị băm bằng hàm affine $a_kh'+b_k\bmod2^{32}$ sau một hàm trộn (U2, đã kiểm); theo Mệnh đề 05.27 hàm này là hoán vị của $\{0,\dots,2^{32}-1\}$ khi và chỉ khi $a_k$ lẻ. Không khẳng định datasketch chọn $a_k$ lẻ (chưa kiểm).
- **Tính chữ ký bằng MapReduce** không vào thân bài: MMDS để ở Bài 3.3.7 (!) "thiết kế Map và Reduce khi ma trận chia theo hàng"; giữ làm bài tập vận dụng trong `exercises.md` và recitation (mục 11), dẫn Định nghĩa 02.6, 02.8, 02.9, 02.19, Thuật toán 02.11 [B02 mới]; Hệ quả 05.25 là gợi ý. Lời giải học phần đã kiểm: khối hàng a–c cho $\begin{pmatrix}1&3&2&1\\1&2&4&1\end{pmatrix}$, khối d–e cho $\begin{pmatrix}4&\infty&0&4\\0&\infty&0&0\end{pmatrix}$, gộp $\min$ theo ô ra đúng Ví dụ 05.14; $8+6=14$ cặp trung gian [tính lại ✓]. Lý do: đưa lời giải vào thân bài sẽ làm mất một bài tập (!) có sẵn của giáo trình; Q2 ghi phương án ngược lại.

### 3.6 Thuật toán và kết quả phụ (đọc thêm, GC-DSFA-15; vùng gập, không mục tiêu)

| Nội dung | Nguồn | Số hiệu mới | Ghi chú |
|---|---|---|---|
| Jaccard đa tập, Ví dụ 3.2 ($1/3$) | MMDS §3.1.3, tr.77 | Định nghĩa 05.32, Ví dụ 05.17 | giữ, rút gọn |
| Shingle theo từ dừng, câu Sudzo (chín shingle) | MMDS §3.2.4, Ví dụ 3.5, tr.80 | Định nghĩa 05.33, Ví dụ 05.18 | giữ, rút gọn; MMDS Bài 3.1.2, 3.2.2 trong `exercises.md` thuộc vùng này |
| Quét $m$ hàng đầu với $n$ hàm băm (MMDS §3.3.6) | MMDS §3.3.6, tr.86–87 | một đoạn trong Mục 5.4, không khối riêng | ba trường hợp $+\infty$ của MMDS gộp vào `ƯỚC-LƯỢNG-BỎ-VÔ-CỰC` |
| Bài tập 05.13 cũ (ba cách đo hai đa tập) | học phần dựng | bỏ | trùng MMDS 3.1.2 trong `exercises.md` |

## 4. Bố cục ghi chú và ánh xạ sang mạch trang chiếu

### 4.1 Đề mục `##`/`###` (GC-DSFA-2, GC-DSFA-16; ≤ 4 `###` mỗi `##`)

| Đề mục | Nội dung (bước NT-DSFA-14) | `note-topic-id` | Mạch |
|---|---|---|---|
| `#` Bài 05 — Biểu diễn tương đồng: shingling và chữ ký MinHash; đoạn dẫn | câu hỏi trung tâm, năm đối tượng (mục 1) | — | 1 |
| `## Mục tiêu học tập` | bảng M1–M6 (mục 6.1) | — | 1 |
| `## Kiến thức tiên quyết` | bảng tiên quyết (mục 6.2), kết bằng "**Câu hỏi ôn nhanh.**" | — | 1 |
| `## Bảng ký hiệu` | ≤ 12 dòng (mục 6.3) | — | 1 |
| `## 1. Hai bài toán về tài liệu gần trùng` | | lec-05-topic-01 | 1 |
| `### 1.1 Biểu diễn tài liệu bằng tập` | bài toán 1 (Định nghĩa 05.1), Ví dụ 05.1 (ba cách chọn phần tử), ứng dụng U1 (bước 1–3) | | 1 |
| `### 1.2 Ước lượng Jaccard bằng chữ ký` | bài toán 2 (Định nghĩa 05.2), Ví dụ 05.2 (kho một triệu tài liệu), ứng dụng U2 (bước 1–3); câu hỏi tự kiểm tra Mục 1 | lec-05-topic-02 | 1 |
| `## 2. Tập shingle` | | lec-05-topic-03 | 2 |
| `### 2.1 Cửa sổ và tập $k$-shingle` | Định nghĩa 05.3, Ví dụ 05.3 (`abcxabd`, $3/7$), Mệnh đề 05.4 (ba tính chất, chứng minh) (bước 4) | | 2 |
| `### 2.2 Thuật toán tạo tập shingle` | ý tưởng, Thuật toán 05.5, Ví dụ 05.4 (chạy tay), khối `python fold` (bước 5–7) | | 2 |
| `### 2.3 Tính đúng và chi phí` | Mệnh đề 05.6 (bất biến, chi phí kỳ vọng và xấu nhất), giới hạn có số (bước 8); Bài tập 05.1; câu hỏi tự kiểm tra Mục 2 | lec-05-topic-04 | 2 |
| `## 3. Chuẩn hóa, độ dài và mã băm của shingle` | | lec-05-topic-05 | 3 |
| `### 3.1 Khoảng trắng và độ dài shingle` | Ví dụ 05.5 (touchdown), Nhận xét 05.7 (chọn $k$) (bước 9) | | 3 |
| `### 3.2 Băm shingle thành mã 4 byte` | Thuật toán 05.8, Mệnh đề 05.9, Ví dụ 05.6 (va chạm), Nhận xét 05.10 "Trong thực hành"; Bài tập 05.2; câu hỏi tự kiểm tra Mục 3 | lec-05-topic-06 | 3 |
| `## 4. Chữ ký MinHash` | | lec-05-topic-07 | 4 |
| `### 4.1 Ma trận đặc trưng` | Ví dụ 05.7 (bốn tập đặc trưng), Định nghĩa 05.11 | | 4 |
| `### 4.2 MinHash và chữ ký` | Ví dụ 05.8 (một hoán vị), Định nghĩa 05.12, Định nghĩa 05.13, Thuật toán 05.14, Ví dụ 05.9 (chạy tay hai hoán vị), khối `python fold` (bước 5–7) | lec-05-topic-08 | 4 |
| `### 4.3 Xác suất trùng bằng Jaccard` | Ví dụ 05.10 (ba loại hàng), Bổ đề 05.15, Định lý 05.16, Ví dụ 05.11 (120 hoán vị) (bước 8: tính đúng) | lec-05-topic-09 | 4 |
| `### 4.4 Kỳ vọng, phương sai và chi phí` | Mệnh đề 05.17, 05.18, Hệ quả 05.19, Ví dụ 05.12, Mệnh đề 05.20, Nhận xét 05.21 "Trong thực hành"; Bài tập 05.3, 05.4; câu hỏi tự kiểm tra Mục 4 | lec-05-topic-10 | 4 |
| `## 5. Tính chữ ký bằng hàm băm` | | lec-05-topic-11 | 5 |
| `### 5.1 Hàm băm thay hoán vị và thuật toán quét hàng` | Ví dụ 05.13, Định nghĩa 05.22, Thuật toán 05.23, Ví dụ 05.14 (vết), khối `python fold` (bước 9: cải tiến) | | 5 |
| `### 5.2 Tính đúng và chi phí của phép quét` | Mệnh đề 05.24, Hệ quả 05.25, Mệnh đề 05.26, Ví dụ 05.15 | lec-05-topic-12 | 5 |
| `### 5.3 Điều kiện đối với hàm băm hàng` | Mệnh đề 05.27, Nhận xét 05.28 | lec-05-topic-13 | 5 |
| `### 5.4 Một hàm băm cho cả chữ ký` | Thuật toán 05.29 (chia nhóm hàng), Ví dụ 05.16 (Hình 3.5), Mệnh đề 05.30, Nhận xét 05.31 "Trong thực hành"; Bài tập 05.5, 05.6; câu hỏi tự kiểm tra Mục 5 | lec-05-topic-14 | 5 |
| `## Đọc thêm` (vùng gập, GC-DSFA-15) | Định nghĩa 05.32, Ví dụ 05.17 (đa tập), Định nghĩa 05.33, Ví dụ 05.18 (từ dừng) | lec-05-topic-15 | — |
| `## Tình huống áp dụng` | Tình huống 05.1, 05.2 (mục 9.1) | lec-05-topic-16 | 6 |
| `## Tóm tắt chương` | 5–8 gạch đầu dòng và câu hỏi ôn (GC-DSFA-14) | lec-05-topic-17 | 6 |
| `## Bài tập củng cố` | một dòng trỏ `exercises.md` | — | R |
| `## Tài liệu tham khảo` | MMDS Chương 3, SL-MMDS, CS246, Broder 1997, Broder và cộng sự 1998, Schleimer và cộng sự 2003, Lee và cộng sự 2022, tài liệu datasketch, Spark, Elasticsearch; ghi công `http://www.mmds.org` | — | 6 |

`note-topic-id` đánh lại từ 01 đến 17 (bản cũ 01–16; không trang nào ngoài Bài 05 dẫn id này — người soạn `grep` lại trước khi đổi). Mục 1 không có bài tập cuối mục (mục giới thiệu hai bài toán; như dàn ý Bài 02); câu hỏi tự kiểm tra Mục 1 có một bài tính (số cặp của kho $10^4$ tài liệu: $49\,995\,000$ [tính lại ✓]).

### 4.2 Đánh số kết quả dự kiến (GC19: một bộ đếm chung cho định nghĩa, mệnh đề, bổ đề, định lý, hệ quả, thuật toán, nhận xét; bộ đếm riêng cho Ví dụ, Bài tập, Tình huống)

- Mục 1: Định nghĩa 05.1 (bài toán biểu diễn), Định nghĩa 05.2 (bài toán ước lượng bằng chữ ký); Ví dụ 05.1, 05.2.
- Mục 2: Định nghĩa 05.3 (cửa sổ, $S_k(D)$), Mệnh đề 05.4 (kích thước; đổi một ký tự; Jaccard 1 không kéo theo bằng nhau), Thuật toán 05.5 (`TẠO-TẬP-SHINGLE`), Mệnh đề 05.6 (tính đúng, chi phí); Ví dụ 05.3, 05.4; Bài tập 05.1.
- Mục 3: Nhận xét 05.7 (chọn $k$, khoảng trắng), Thuật toán 05.8 (`TẠO-TẬP-MÃ`), Mệnh đề 05.9 (mã đơn ánh bảo toàn Jaccard), Nhận xét 05.10 (Trong thực hành); Ví dụ 05.5, 05.6; Bài tập 05.2.
- Mục 4: Định nghĩa 05.11 (ma trận đặc trưng, biểu diễn theo hàng), Định nghĩa 05.12 (hạng, MinHash), Định nghĩa 05.13 (chữ ký, ma trận chữ ký, $\widehat s$), Thuật toán 05.14 (`CHỮ-KÝ-HOÁN-VỊ`), Bổ đề 05.15, Định lý 05.16, Mệnh đề 05.17 (không chệch), Mệnh đề 05.18 (phương sai), Hệ quả 05.19 ($1/(2\sqrt n)$), Mệnh đề 05.20 (chi phí so và tính), Nhận xét 05.21 (Trong thực hành); Ví dụ 05.7–05.12; Bài tập 05.3, 05.4.
- Mục 5: Định nghĩa 05.22 (bài toán tính $\mathrm{SIG}$), Thuật toán 05.23 (`TÍNH-CHỮ-KÝ`), Mệnh đề 05.24 (tính đúng), Hệ quả 05.25 (thứ tự quét), Mệnh đề 05.26 (chi phí), Mệnh đề 05.27 (affine, $\gcd$), Nhận xét 05.28 (họ hàm không đều), Thuật toán 05.29 (`TÍNH-CHỮ-KÝ-THEO-NHÓM`), Mệnh đề 05.30 (tính đúng, xác suất theo nhóm, chi phí), Nhận xét 05.31 (Trong thực hành); Ví dụ 05.13–05.16; Bài tập 05.5, 05.6.
- Đọc thêm: Định nghĩa 05.32 (Jaccard đa tập), Định nghĩa 05.33 (shingle theo từ dừng); Ví dụ 05.17, 05.18; không bài tập cuối mục (bài sách của vùng này nằm trong `exercises.md`).
- Tình huống 05.1, 05.2 (bộ đếm riêng, GC-DSFA-11). `exercises.md`: Bài tập 05.7–05.22 (mục 11.2).
- Người soạn có thể đổi số nếu giữ đúng bộ đếm, rồi cập nhật bảng 7.3 (số cũ → mới cho các bài khác).

### 4.3 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch", NT-DSFA-16 a–d)

Mạch 1 giới thiệu hai bài toán (bước 1–3, khung NT11); mỗi bài toán một mạch "tên bài toán + thuật toán chính" và một mạch cải tiến; mạch cuối "Tổng kết"; recitation sau Tổng kết. Sáu mạch (NT-DSFA-16 d: ≤ 8; `CLAUDE.md` 5–7). Số trang dự kiến; storyboard chốt.

| Mạch | Tiêu đề mạch (danh từ, khác trang nội dung đầu) | Mục ghi chú | Nội dung chính (bước) | "Câu hỏi:" NT33 (đáp trên mặt trang) | Hình (mục 13) | Trang | Phút |
|---|---|---|---|---|---|---|---|
| 1 | (không trang tiêu đề mạch) | mở đầu, 1.1–1.2 | bìa, tiên quyết và quy ước, mục tiêu, nội dung, vấn đề trung tâm; bài toán 1 với ba cách chọn phần tử ($4/5$, $0$, $3/7$), ứng dụng; bài toán 2 với kho một triệu tài liệu, ứng dụng | trắc nghiệm: cách chọn phần tử nào cho Jaccard phản ánh "khác một ký tự" (tập ký tự $4/5$, cả chuỗi $0$, đoạn 2 ký tự $3/7$)? | H1, H2, H3 | 9 | 14 |
| 2 | Biểu diễn tài liệu: tập shingle | 2 | cửa sổ, $S_k(D)$; tính chất (cận $3/7$, `abab`/`baba`); ý tưởng; mã giả; chạy tay `abcdabd` (fragment); điểm cần chú ý khi cài đặt; tính đúng (bất biến); chi phí; giới hạn có số (touchdown, $449\,928$ byte) | kết quả cụ thể: số cửa sổ và số shingle của `abcdabd`, $k=2$ (6 và 5) | H4, H5 | 11 | 20 |
| 3 | Chuẩn hóa, độ dài và mã băm của shingle | 3 | touchdown ($0$ và $1/41$); quy tắc $20^k$; mã giả `TẠO-TẬP-MÃ`; Mệnh đề mã đơn ánh, phản ví dụ va chạm; $199\,968$ byte; giới hạn mở mạch 4 ($5\cdot10^{16}$) | trắc nghiệm: va chạm của mã băm có thể làm Jaccard (chỉ tăng, chỉ giảm, tăng hay giảm, không đổi)? | H6, H7 | 8 | 12 |
| 4 | Ước lượng Jaccard: chữ ký MinHash | 4 | ma trận đặc trưng; ý tưởng phần tử đứng đầu; hoán vị `beadc`; mã giả `CHỮ-KÝ-HOÁN-VỊ`; chạy tay hai hoán vị (fragment); ba loại hàng; Định lý xác suất trùng (ý tưởng chứng minh, trang riêng); 120 hoán vị; không chệch, phương sai, $1/(2\sqrt n)$ có nhãn số hạng; chi phí; giới hạn 16 GiB mỗi hoán vị | kết quả cụ thể: $\Pr[h_\pi(S_1)=h_\pi(S_4)]$ (bằng $2/3$; 80 trên 120 hoán vị) | H8, H9, H10 | 16 | 28 |
| 5 | Hàm băm thay hoán vị và chia nhóm hàng | 5 | hai hàm băm cảm sinh hai hoán vị; bài toán $\mathrm{SIG}$; mã giả `TÍNH-CHỮ-KÝ`; vết năm hàng (fragment); tính đúng (bất biến); chi phí 56 và 36; điều kiện $\gcd$, họ $13/20$; giới hạn $nR\approx1{,}07\cdot10^{12}$; chia nhóm hàng trên tám hàng của Hình 3.5 (kết quả từng bước gọn, không fragment); ước lượng $1/2$ so với kỳ vọng $1/3$; chi phí $R+L$ | trắc nghiệm: khởi tạo $\mathrm{SIG}$ bằng 0 thay vì $+\infty$ cho kết quả gì (đúng; sai ở cột rỗng; toàn 0)? | H11, H12, H13 | 16 | 28 |
| 6 | Tổng kết | tóm tắt, tình huống | bảng kết quả (`Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`); bảng thuật toán (`Thuật toán | Đầu vào | Bảo đảm | Chi phí`); vấn đề trung tâm (trả lời có điều kiện, nhắc kho một triệu tài liệu: chữ ký 1 000 byte, vẫn $5\cdot10^{11}$ cặp); câu hỏi tự kiểm tra (fragment); tài liệu tham khảo; một dòng nối Bài 06 theo `source.md` | — | — | 6 | 10 |
| R | Bài tập (recitation) | `exercises.md` | MMDS 3.1.1, 3.3.1, 3.3.3, 3.3.7 (mục 11.4) | — | H14 | 13 | 60 |

Tổng 66 trang giảng (trần 72) + 13 trang recitation (trần 14). Phút: 14 + 20 + 12 + 28 + 28 + 10 = 112 (còn 8 phút dự phòng). Mỗi mạch nội dung có ít nhất một hình (NT29) và đúng một ví dụ tính được từng bước (NT23): mạch 2 chạy tay `abcdabd`; mạch 3 touchdown; mạch 4 hai hoán vị trên bốn tập đặc trưng; mạch 5 vết năm hàng (ví dụ chia nhóm trên tám hàng ghi dạng bảng kết quả, không tính từng dòng trên mặt trang; tính đủ ở ghi chú và ghi chú diễn giả). Mạch 1 chỉ dùng kết quả một dòng. Nếu storyboard vượt 72: chuyển Ví dụ 05.11 (120 hoán vị) và phản ví dụ va chạm sang ghi chú diễn giả trước khi cắt nội dung khác. Fragment chỉ ở chạy tay (mạch 2, 4, 5), mạch mở đầu và Tổng kết (NT-DSFA-16 c).

## 5. Bảng thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10; tiếng Anh trong ngoặc ở lần đầu)

Thống nhất với ghi chú Bài 01, 06, 08 hiện có (`grep` 2026-12-23) và dàn ý Bài 02 mới.

| Tiếng Việt | Tiếng Anh | Ghi chú |
|---|---|---|
| tài liệu gần trùng | near-duplicate documents | Bài 01 |
| độ tương đồng Jaccard | Jaccard similarity | "Jaccard" là tên riêng; không định nghĩa lại (Định nghĩa 01.9) |
| shingle, $k$-shingle | shingle, $k$-shingle ($k$-gram) | **giữ tiếng Anh**: chưa có thuật ngữ tiếng Việt thông dụng; Bài 06, 08 dùng "shingle"; giải nghĩa "đoạn $k$ ký tự liên tiếp" ở lần đầu |
| shingling | shingling | chỉ trong tên bài; trong thân bài viết "lập tập shingle" |
| cửa sổ | window | |
| chuẩn hóa khoảng trắng | whitespace normalization | |
| mã băm (của shingle) | hash value | |
| va chạm | collision | |
| ma trận đặc trưng | characteristic matrix | |
| biểu diễn theo hàng | row-wise (sparse) representation | thuật ngữ học phần; nguồn: MMDS §3.3.1 "sparse matrix" |
| hoán vị | permutation | |
| hạng | rank | vị trí trong thứ tự hoán vị |
| MinHash | minhash, min-hashing | **giữ**: tên riêng của phương pháp (MMDS viết thường "minhash"; học phần viết "MinHash" như bản cũ và Bài 06) |
| chữ ký MinHash; ma trận chữ ký | minhash signature; signature matrix | |
| ước lượng không chệch | unbiased estimator | VP-DSFA-8 |
| phương sai; độ lệch chuẩn | variance; standard deviation | |
| biến chỉ báo | indicator variable | |
| hàm băm hàng | row hash function | MMDS §3.3.5 |
| giá trị canh | sentinel | $+\infty$ |
| quét hàng | row scan, one-pass implementation | SL-MMDS tr.39 "one-pass implementation" |
| hàm affine | affine function | |
| họ hàm băm phổ quát | universal hash family | chỉ trong Nhận xét 05.28 |
| đa tập; bội | multiset (bag); multiplicity | đọc thêm |
| từ dừng | stop word | đọc thêm |
| dấu vân tay (của tài liệu) | fingerprint | chỉ ở ứng dụng MOSS |

Không dùng: "đáp án", "vector" (dùng "véc-tơ", VP-DSFA-3), "shingle hóa", "chữ ký số" (dễ nhầm với chữ ký điện tử).

## 6. Mục tiêu, tiên quyết, ký hiệu

### 6.1 Mục tiêu (động từ + đối tượng, ≤ 12 âm tiết, NT34; mỗi mục tiêu một trang chiếu và một bài tập, mục 11.3)

| # | Mục tiêu | Âm tiết | Từ (`deck_lint`) | Mục | Mạch |
|---|---|---|---|---|---|
| M1 | Lập tập shingle và tính Jaccard | 8 | 6 | 1, 2 | 1, 2 |
| M2 | Chọn độ dài và cách băm shingle | 8 | 7 | 3 | 3 |
| M3 | Tính chữ ký MinHash và chọn độ dài chữ ký theo sai số | 14 | 11 | 4.1–4.2, 4.4 | 4 |
| M4 | Chứng minh xác suất trùng MinHash bằng Jaccard | 10 | 8 | 4.3 | 4 |
| M5 | Lập vết thuật toán quét hàng tính chữ ký | 10 | 9 | 5.1–5.2 | 5 |
| M6 | Đánh giá chi phí các cách tính chữ ký | 9 | 9 | 4.4, 5.2–5.4 | 5 |

Biên tập v2 ghi chú (2026-12-23, quyết định gộp 10, GC16 ≤ 6): M3 cũ và M5 cũ gộp thành M3; M6, M7 cũ thành M5, M6. Các dòng dưới đây đã đổi nhãn theo bảng mới.

Đếm âm tiết: "shingle", "MinHash", "Jaccard" mỗi từ 2 âm tiết; `deck_lint` đếm mỗi từ một. Tổng 55 từ: trang mục tiêu dưới trần 60 (NT17) chỉ khi không có câu dẫn dài; storyboard đếm lại. Bảy mục tiêu như bản cũ, viết lại theo NT34 (bản cũ mỗi mục tiêu 30–45 từ). Mục tiêu "kiểm điều kiện affine" cũ gộp vào M6 (điều kiện của hàm băm là một phần của đánh giá phép tính chữ ký).

### 6.2 Tiên quyết (có số hiệu; [B02 mới] = số theo dàn ý Bài 02 mới)

| Kiến thức | Số hiệu | Dùng ở |
|---|---|---|
| Độ tương đồng Jaccard, $0\le\mathrm{SIM}\le1$ | Định nghĩa 01.9; Ví dụ 01.6 | mọi mục |
| Bài toán tìm cặp gần trùng, ngưỡng | Định nghĩa 01.10 | Mục 1 |
| Xét mọi cặp: $\binom C2$ cặp, kho một triệu tài liệu | Thuật toán 01.11; Mệnh đề 01.15; Ví dụ 01.8 | Mục 1.2 |
| Hàm băm | Định nghĩa 01.8 | Mục 2–3, 5 |
| Mô hình chi phí; lượt quét | Định nghĩa 01.13; Định nghĩa 01.4 | Mục 2.3, 4.4, 5.2 |
| Bất biến vòng lặp | chứng minh Mệnh đề 01.12 | Mục 2.3, 5.2 |
| Kỳ vọng của tổng, biến chỉ báo, phương sai của tổng biến độc lập | học phần Xác suất thống kê | Mục 4.4 |
| Nhóm theo khóa; phép gộp kết hợp, giao hoán; Combine giữ nguyên kết quả | Định nghĩa 02.6, 02.10, 02.19; Bổ đề 02.7(c); Mệnh đề 02.21 (ghi chú v2) | Mục 2.2, 5.2; `exercises.md` (MMDS 3.3.7) tự phát biểu lại Map, Reduce (02.8, 02.9, 02.11 không còn trong ghi chú); không dùng trong thân ghi chú |

Phần tiên quyết phát biểu lại mỗi kết quả trong một câu (bản cũ 462 từ; mục tiêu ≈ 330 từ) và kết bằng "**Câu hỏi ôn nhanh.**" (hai câu: Jaccard của MMDS Hình 3.1 là $3/8$; số cặp của $10^6$ tài liệu), lời giải gập.

### 6.3 Bảng ký hiệu (GC7; ≤ 14 dòng; rút từ 880 từ còn ≈ 400)

| Ký hiệu | Ý nghĩa |
|---|---|
| $C$; $c$ | số tập (số cột); chỉ số cột |
| $S_c$; $S$, $T$ | tập của tài liệu $c$; hai tập của một cặp |
| $\mathrm{SIM}(S,T)$; $s$; $\widehat s$ | Jaccard; Jaccard của cặp đang xét; ước lượng từ chữ ký |
| $D$; $\ell$; $k$; $w$ | tài liệu; độ dài; độ dài shingle; số cửa sổ $\max(0,\ell-k+1)$ |
| $S_k(D)$; $g$ | tập $k$-shingle; hàm băm shingle về mã 4 byte |
| $U$; $R$; $r$ | vũ trụ phần tử; $R=\lvert U\rvert$; mã hàng |
| $M$; $L$ | ma trận đặc trưng; số ô 1 |
| $\pi$; $\operatorname{rank}_\pi$; $h_\pi(S)$ | hoán vị; hạng; MinHash |
| $n$; $\sigma(S)$; $\mathrm{SIG}$ | độ dài chữ ký; chữ ký; ma trận chữ ký |
| $x$, $y$; X, Y, Z | số hàng loại X, Y; ba loại hàng |
| $f_i$; $+\infty$ | hàm băm hàng thứ $i$; giá trị canh |
| $\alpha$, $\beta$ | hệ số affine |
| $\mathbf 1[E]$ | chỉ báo |

Quy ước giữ của bản cũ, rút gọn: vị trí ký tự, mã hàng đếm từ 0, chỉ số cột và hàm đếm từ 1; tên phần tử chữ đứng; chuỗi phông máy. Bỏ các dòng chỉ dùng một lần ($A$, $u$, $I_i$, $V$, $v_i$, $m$, $P$: giới thiệu tại chỗ) và đoạn so ký hiệu với Bài 01 và MMDS (giữ một câu: MMDS viết độ dài tài liệu $n$ và hàm băm hàng $h_i$; ở đây $\ell$ và $f_i$ vì $n$ là độ dài chữ ký, $h_\pi$ là MinHash).

## 7. Đối chiếu cũ → mới và ngân sách độ dài

### 7.1 Ngân sách theo mục (`wc -w`, không kể khối mã; GC30, NT-DSFA-16 b)

| Phần | Cũ | Mới | Cách giảm |
|---|---|---|---|
| Đoạn dẫn, mục tiêu, tiên quyết, ký hiệu | ≈ 1 730 | 1 130 | mục tiêu một dòng; tiên quyết mỗi kết quả một câu; ký hiệu 13 dòng |
| Mục 1 | 1 615 | 1 700 | thêm ứng dụng có nguồn; bỏ Bài tập 05.1, 05.2 cũ và Nhận xét 05.1 cũ (một câu trong 1.1) |
| Mục 2 | 1 611 | 2 300 | thêm tính chất có chứng minh (Mệnh đề 05.4), mã giả có nhãn, khối mã; bỏ ba phản ví dụ; chuyển đoạn "Trong thực hành" sang Mục 3 |
| Mục 3 | 1 760 | 1 700 | một phản ví dụ va chạm; Nhận xét "Trong thực hành" ngắn |
| Mục 4 | 5 869 | 3 700 | gộp §3 và §4 cũ; bỏ hai phản ví dụ của Định lý (vào câu hỏi tự kiểm tra), bỏ Nhận xét 05.16 cũ (một câu sau Ví dụ 05.12), bỏ Bài tập 05.6, 05.7, 05.9 cũ; chứng minh giữ nguyên |
| Mục 5 | 4 672 | 3 100 | bỏ hai phản ví dụ của Mệnh đề 05.19 cũ, rút đoạn "Trong thực hành"; thêm 5.4 (chia nhóm, ≈ 650 từ, chuyển từ đọc thêm) |
| Đọc thêm | 1 956 | 900 | còn đa tập và từ dừng |
| Tình huống | 1 225 | 700 | hai tình huống; bỏ Tình huống 05.3 cũ |
| Tóm tắt | 847 | 400 | 5–8 gạch đầu dòng và câu hỏi ôn; bỏ "Giả thiết hay bị bỏ quên", bỏ mục "dùng lại ở các bài sau" |
| Bài tập củng cố, tham khảo | 254 | 250 | |
| **Tổng** | **21 720** | **≈ 15 880** | dưới 16 000 |

Khối mã Python (≈ 70 dòng gập: `tao_tap_shingle`, `tao_tap_ma`, `minhash`, `chu_ky_hoan_vi`, `uoc_luong_jaccard`, `cap_nhat_hang`, `tinh_chu_ky`, `tinh_chu_ky_theo_nhom`) không tính (NT-DSFA-16 b). Người soạn chạy `../.venv/bin/python ../tools/docs/note_checks.py` sau mỗi mục; vượt 16 000 thì rút Mục 4 trước (ví dụ 120 hoán vị còn một bảng).

### 7.2 Đối chiếu khối cũ → mới (giữ số mới | rút gọn | đọc thêm | bỏ, kèm lý do an toàn)

| Khối cũ | Mới | Quyết định, lý do |
|---|---|---|
| Ví dụ 05.1 (kho một triệu) | Ví dụ 05.2 | giữ số; câu cuối không nhắc bài sau |
| Nhận xét 05.1 (phần tử và ngưỡng) | một câu ở 1.1 | rút gọn; ngưỡng 90% và 20% của MMDS §3.1.2–3.1.3 giữ trong bảng U1, U2 |
| Bài tập 05.1, 05.2 | bỏ; ý chính vào câu hỏi tự kiểm tra Mục 1 | học phần dựng, không gắn mục tiêu riêng |
| — | Ví dụ 05.1 (ba cách chọn phần tử) | mới; dùng lại số của Ví dụ 05.3 cũ |
| Định nghĩa 05.2 | Định nghĩa 05.3 | giữ |
| Ví dụ 05.2 (`abcdabd`) | Ví dụ 05.4 (chạy tay sau mã giả) | giữ số, đổi vị trí theo NT-DSFA-14 |
| Ví dụ 05.3 (`abcxabd`) | Ví dụ 05.3 (kèm cận của Mệnh đề 05.4) | giữ |
| Thuật toán 05.3 | Thuật toán 05.5 | giữ; thêm nhãn bước GC29 |
| Mệnh đề 05.4 và ba phản ví dụ | Mệnh đề 05.6; phản ví dụ "so với mọi phần tử" thành một câu chi phí xấu nhất | rút gọn; đổi nhãn "Bước k" của chứng minh |
| — | Mệnh đề 05.4 (tính chất bài toán 1) | mới, có chứng minh (mục 2.1) |
| Đoạn in đậm "Trong thực hành" Mục 2.2 | Nhận xét 05.10 (Mục 3) | đổi dạng theo GC-DSFA-13 |
| Ví dụ 05.4 (touchdown) | Ví dụ 05.5 | giữ; thêm số $0$ và $1/41$ |
| Nhận xét 05.5 | Nhận xét 05.7 | giữ |
| Mệnh đề 05.6 và phản ví dụ | Mệnh đề 05.9, Ví dụ 05.6 | giữ |
| Đoạn in đậm "Trong thực hành" Mục 2.4 | gộp vào Nhận xét 05.10 | một khối mỗi `##` |
| Bài tập 05.3, 05.4 | Bài tập 05.1, 05.2 | giữ (học phần dựng; đã có lời giải) |
| Ví dụ 05.5 (bốn tập đặc trưng) | Ví dụ 05.7 | giữ |
| Định nghĩa 05.7 | Định nghĩa 05.11 | giữ |
| Ví dụ 05.6 (`beadc`) | Ví dụ 05.8 | giữ |
| Định nghĩa 05.8 | Định nghĩa 05.12 | giữ; thêm quy ước $h_\pi(\varnothing)=+\infty$ |
| Ví dụ 05.9 (hai hoán vị) | Ví dụ 05.9 (chạy tay của Thuật toán 05.14) | giữ số; đặt sau mã giả mới |
| Định nghĩa 05.11 | Định nghĩa 05.13 | giữ; đặt trước Thuật toán 05.14 |
| — | Thuật toán 05.14 (`CHỮ-KÝ-HOÁN-VỊ`) | mới (vòng đầy đủ cho thuật toán chính) |
| Ví dụ 05.7 (ba loại hàng) | Ví dụ 05.10 | giữ |
| Bổ đề 05.9 | Bổ đề 05.15 | giữ chứng minh |
| Định lý 05.10 và ba phản ví dụ | Định lý 05.16; giữ phản ví dụ tập rỗng; hai phản ví dụ còn lại vào câu hỏi tự kiểm tra | GC28 |
| Ví dụ 05.8 (kiểm trên $S_1,S_4$) | Ví dụ 05.11 (120 hoán vị, chỉ $S_1,S_4$: 80) | giữ phạm vi cũ để không lộ lời giải MMDS 3.3.1 (b) (Q4) |
| Mệnh đề 05.12 | Mệnh đề 05.17 | giữ |
| Mệnh đề 05.13 | Mệnh đề 05.20 | giữ; thêm chi phí tính $nRC$ |
| Mệnh đề 05.14, Hệ quả 05.15 | Mệnh đề 05.18, Hệ quả 05.19 | giữ chứng minh; đổi nhãn bước thành nhãn nội dung |
| Ví dụ 05.10 | Ví dụ 05.12 | giữ |
| Nhận xét 05.16 (hai cách đọc sai) | một câu sau Ví dụ 05.12 | rút gọn |
| Đoạn in đậm "Trong thực hành" Mục 3, 4 | Nhận xét 05.21 | GC-DSFA-13; thêm datasketch (đã kiểm) |
| Bài tập 05.5 | Bài tập 05.3 | giữ |
| Bài tập 05.6, 05.7, 05.9 | câu hỏi tự kiểm tra Mục 4 (05.7: $n=250$, $s=2/3$) và Mục 1 (05.9: $49\,995\,000$ cặp) | rút gọn |
| Bài tập 05.8 | Bài tập 05.4 | giữ ($556$; $625$ [tính lại ✓]) |
| Ví dụ 05.11 | Ví dụ 05.13 | giữ |
| Định nghĩa 05.17 | Định nghĩa 05.22 | giữ |
| Ví dụ 05.12 | Ví dụ 05.14 | giữ số; đặt ngay sau mã giả |
| Thuật toán 05.18 | Thuật toán 05.23 | giữ; tách hàm con `CẬP-NHẬT-HÀNG` |
| Mệnh đề 05.19 và ba phản ví dụ | Mệnh đề 05.24; giữ phản ví dụ khởi tạo 0 | GC28; nhãn **Khởi tạo. Duy trì. Kết thúc.** |
| Hệ quả 05.20 | Hệ quả 05.25 | giữ (Mục 5.4 và bài MapReduce dùng) |
| Mệnh đề 05.21 | Mệnh đề 05.26 | giữ |
| Ví dụ 05.13 | Ví dụ 05.15 | giữ |
| Đoạn in đậm "Trong thực hành" Mục 5.4 | bỏ; số 1 000 byte, $10^9$ byte chuyển vào Tình huống 05.1 | một khối mỗi `##` (khối của Mục 5 là Nhận xét 05.31) |
| Mệnh đề 05.22 | Mệnh đề 05.27 | giữ |
| Nhận xét 05.23 | Nhận xét 05.28 (gộp bảng sáu cặp của Tình huống 05.3 cũ) | giữ |
| Bài tập 05.10 | Bài tập 05.5 | giữ ($f_3=(4r+2)\bmod5$: hàng chữ ký $(2,0,1,0)$ [tính lại ✓]) |
| Bài tập 05.11 (74/54; quét ngược) | câu hỏi tự kiểm tra Mục 5 (quét ngược) | rút gọn; $12+15+20+27=74$, $12+15+27=54$ [tính lại ✓] |
| Bài tập 05.12 ($(4r+1)\bmod6$) | bỏ | trùng ý MMDS 3.3.3 (ba hàm mod 6) trong `exercises.md` |
| Định nghĩa 05.24, Ví dụ 05.14 | Định nghĩa 05.32, Ví dụ 05.17 (đọc thêm) | giữ, rút gọn |
| Định nghĩa 05.25, Ví dụ 05.15 | Định nghĩa 05.33, Ví dụ 05.18 (đọc thêm) | giữ, rút gọn |
| Bài tập 05.13 | bỏ | trùng MMDS 3.1.2 |
| Nhận xét 05.26, Ví dụ 05.16 | Thuật toán 05.29, Mệnh đề 05.30, Ví dụ 05.16 (Mục 5.4, thân bài) | đổi vùng: cải tiến của giáo trình |
| Bài tập 05.14 (hai cách chia khác) | Bài tập 05.6 | giữ; (a) $1/2,1/2$ trung bình $1/2$; $1/3,0$ trung bình $1/6$; (b) $1/2$, đếm $\infty$ trùng cho $3/4$ [tính lại ✓]; câu (b) dẫn `ƯỚC-LƯỢNG-BỎ-VÔ-CỰC` thay cho "trường hợp thứ ba của Nhận xét 05.26" |
| Tình huống 05.1, 05.2 | Tình huống 05.1, 05.2 | giữ số |
| Tình huống 05.3 | bỏ; bảng vào Nhận xét 05.28 | trùng nội dung |
| Mục "dùng lại ở các bài sau" | bỏ | câu điều hướng (GC-DSFA-16) |
| Tóm tắt kiểu cũ, "Giả thiết hay bị bỏ quên" | Tóm tắt mới | GC-DSFA-14 |
| Hình `note-cau-truc-chuong-05.svg` | bỏ | không hình cấu trúc chương |
| `exercises.md` 05.15–05.28 | 05.7–05.20, thêm Thực hành 05.21, 05.22 | đánh số lại (mục 11.2) |

### 7.3 Kết quả Bài 05 mà các bài khác dẫn (`grep` 2026-12-23) và số mới

**Danh sách Bài 06 (LSH, dựng lại sau) cần từ Bài 05** — người soạn Bài 06 dẫn theo cột "mới":

| Nội dung | Cũ | Mới |
|---|---|---|
| cửa sổ, tập $k$-shingle | Định nghĩa 05.2 | Định nghĩa 05.3 |
| mã băm shingle 4 byte (Jaccard giữ khi đơn ánh) | Mệnh đề 05.6 | Mệnh đề 05.9 |
| ma trận đặc trưng, biểu diễn theo hàng | Định nghĩa 05.7 | Định nghĩa 05.11 |
| hạng, MinHash | Định nghĩa 05.8 | Định nghĩa 05.12 |
| chữ ký, ma trận chữ ký, $\widehat s$ | Định nghĩa 05.11 | Định nghĩa 05.13 |
| xác suất trùng bằng Jaccard | Định lý 05.10 | Định lý 05.16 |
| không chệch; phương sai; $1/(2\sqrt n)$ | Mệnh đề 05.12, 05.14; Hệ quả 05.15 | Mệnh đề 05.17, 05.18; Hệ quả 05.19 |
| chi phí so chữ ký | Mệnh đề 05.13 | Mệnh đề 05.20 |
| bài toán tính $\mathrm{SIG}$ với $+\infty$ | Định nghĩa 05.17 | Định nghĩa 05.22 |
| thuật toán quét hàng `TÍNH-CHỮ-KÝ` | Thuật toán 05.18 | Thuật toán 05.23 |
| tính đúng (bất biến); thứ tự quét | Mệnh đề 05.19; Hệ quả 05.20 | Mệnh đề 05.24; Hệ quả 05.25 (dẫn Bổ đề 02.7(c)) |
| chi phí quét | Mệnh đề 05.21 | Mệnh đề 05.26 |
| affine là hoán vị khi và chỉ khi $\gcd(\alpha,R)=1$ | Mệnh đề 05.22 | Mệnh đề 05.27 |
| họ affine không cho mọi hoán vị ($13/20$, $7/20$); biến thể của Spark, datasketch cũ (đoạn sau nhận xét) | Nhận xét 05.23 | Nhận xét 05.28 |
| hai hàm băm $(r+1)\bmod5$, $(3r+1)\bmod5$ cho lại hai hoán vị | Ví dụ 05.11 | Ví dụ 05.14 |
| ma trận $\mathrm{SIG}=\begin{pmatrix}1&3&0&1\\0&2&0&0\end{pmatrix}$ (lec-06:221), vết quét năm hàng | Ví dụ 05.12 | Ví dụ 05.15 |
| bốn tập đặc trưng (ví dụ chung của bài toán 2) | Ví dụ 05.5 | Ví dụ 05.8 |
| đếm thao tác 56 và 36 | — | Ví dụ 05.16 |
| kho một triệu tài liệu, chữ ký $n=256$ (đổi từ 250 để $n\mid2^{32}$), 1 ns mỗi phép so: $\approx579$ ngày trên tập, $\approx1{,}48$ ngày trên chữ ký | Ví dụ 05.1; Tình huống 05.1 | Ví dụ 05.2; Tình huống 05.1 |
| tài liệu ngắn hơn $k$, cột toàn $+\infty$ | Tình huống 05.2 | Tình huống 05.2 |
| chia nhóm hàng, một hàm băm; Ví dụ tám hàng (kỳ vọng $1/3$, $1/6$, $1/2$) | Nhận xét 05.26 (đọc thêm) | Thuật toán 05.29, Mệnh đề 05.30, Ví dụ 05.17 |
| ước lượng bỏ vô cực không chệch khi chia nhóm theo giá trị băm (Li, Owen, Zhang 2012, Bổ đề 6) | — | Mệnh đề 05.31 |
| Elasticsearch `min_hash`, Spark `MinHashLSH` (Trong thực hành) | — | Nhận xét 05.32 |
| Jaccard đa tập; shingle theo từ dừng (đọc thêm) | Định nghĩa 05.24, 05.25 | Định nghĩa 05.33, 05.34 |
| bài tập MMDS 3.3.2 (hai hàng chữ ký thêm) | Bài tập 05.21 (`exercises.md` cũ) | Bài tập 05.13 (`exercises.md` mới: dải 05.7–05.22, 05.21 và 05.22 là thực hành) |

**Các bài khác đang dẫn số cũ** (không sửa trong đợt Bài 05; Q1; ánh xạ chính: cũ Mệnh đề 05.19 → Mệnh đề 05.24, cũ Mệnh đề 05.14 → Mệnh đề 05.18; deck 06, 09, 11, 12, 13 cũng dẫn số cũ, theo rà mạch v1): Bài 06 (các số trên); Bài 08: Định nghĩa 05.17, Nhận xét 05.23, Mệnh đề 05.19, 05.12; Bài 09: Định nghĩa 05.17, Mệnh đề 05.19, "bước 2 của chứng minh Mệnh đề 05.14" (bản mới đổi nhãn bước: Bài 09 dẫn "phần tính phương sai của tổng trong chứng minh Mệnh đề 05.18"); Bài 10: Mệnh đề 05.19; Bài 11 (`lecture-note.md`:32, 1876): Mệnh đề 05.19; Bài 12 (`lecture-note.md`:33): Mệnh đề 05.19 — **Bài 12 thuộc phiên khác, không sửa**. Bài 02 mới không dẫn Bài 05.

## 8. Nguồn theo mục và lỗi nguồn

### 8.1 Nguồn theo mục (MMDS: trang in; đã đối chiếu với tệp PDF trích ra)

| Mục ghi chú | MMDS | Trang chiếu tham khảo | Nguồn khác |
|---|---|---|---|
| 1.1 | §3.1.1 tr.74 (Ví dụ 3.1, Hình 3.1); §3.1.2 tr.74–76 (đạo văn, trang phản chiếu, bản tin) | SL-MMDS tr.14–15, 18 | Broder 1997 §1–§2; Schleimer và cộng sự 2003; Elasticsearch; Lee và cộng sự 2022 |
| 1.2 | §3.3 tr.81 (tập ≈ 4 lần tài liệu, chữ ký 1 000 byte); §3.4 Ví dụ 3.10 tr.91–92; §3.1.3 tr.76–77 | SL-MMDS tr.24 | datasketch; Spark MLlib |
| 2.1–2.3 | §3.2.1 tr.78 (Ví dụ 3.3); Bài 3.2.3 tr.81 (cận số shingle) | SL-MMDS tr.19–20 | CLRS 4e Chương 2 (bất biến), Chương 11 (bảng băm) cho cách trình bày; không chép |
| 3.1 | §3.2.1 tr.78 (Ví dụ 3.4, khoảng trắng); §3.2.2 tr.79 ($27^5$, $20^k$, $k=5$, $k=9$) | SL-MMDS tr.20 | — |
| 3.2 | §3.2.3 tr.79–80 (băm 9-shingle về 4 byte, $20^4$) | SL-MMDS tr.21 | — |
| 4.1 | §3.3.1 tr.81–82 (Hình 3.2, Ví dụ 3.6, ma trận thưa) | SL-MMDS tr.26–27 | — |
| 4.2 | §3.3.2 tr.82–83 (Ví dụ 3.7, Hình 3.3) | SL-MMDS tr.32–34; CS246 tr.28 | Broder và cộng sự 1998 (MMDS tài liệu [3]) |
| 4.3 | §3.3.3 tr.83 (định lý, ba loại hàng) | SL-MMDS tr.35–37 | — |
| 4.4 | §3.3.4 tr.83–84 (chữ ký; 100 hay vài trăm hoán vị) | SL-MMDS tr.38 | phương sai: học phần chứng minh (MMDS không có công thức) |
| 5.1–5.2 | §3.3.5 tr.84–86 (Hình 3.4, Ví dụ 3.8, thuật toán quét) | SL-MMDS tr.39 | — |
| 5.3 | §3.3.5 tr.85 (câu về số nguyên tố, sửa ở 8.2 b) | SL-MMDS tr.39 (họ phổ quát) | — |
| 5.4 | §3.3.6–3.3.7 tr.86–90 (Ví dụ 3.9, Hình 3.5) | — | Li, Owen, Zhang 2012 (MMDS tài liệu [10]) |
| Đọc thêm | §3.1.3 tr.77 (Ví dụ 3.2); §3.2.4 tr.80 (Ví dụ 3.5) | — | Theobald và cộng sự 2008 (MMDS tài liệu [12]) |
| Tình huống | §3.4 Ví dụ 3.10 tr.91–92; Bài 3.3.8 tr.91 (tập rỗng) | — | Spark MLlib (tập rỗng) |

### 8.2 Lỗi và điểm lệch của nguồn (đã tính lại; ghi vào `review-log.md` khi soạn; trong thân bài chỉ phát biểu đúng, không đính chính, theo quyết định cũ của review-log)

- **(a) tr.84:** "the expected number of rows in which two columns agree equals the Jaccard similarity": đúng phải là **tỷ lệ** hàng trùng; kỳ vọng **số** hàng trùng là $ns$ (Mệnh đề 05.17). Đã có trong review-log cũ.
- **(b) tr.85:** "a true permutation is only possible because the number of rows, 5, is a prime": $r\mapsto(r+1)\bmod R$ là hoán vị với mọi $R$; $r\mapsto(3r+1)\bmod R$ là hoán vị khi và chỉ khi $\gcd(3,R)=1$ (Mệnh đề 05.27); $R$ nguyên tố là điều kiện đủ, không cần. Ví dụ $R=8$, $f(r)=(3r+1)\bmod8$ là hoán vị (dùng ở Ví dụ 05.16) [tính lại ✓]. Đã có trong review-log cũ.
- **(c) tr.89:** "the expected number of matches ... is ... 1/3" và "1/6": cũng là **tỷ lệ** (chữ ký hai giá trị, kỳ vọng số trùng là $2/3$ và $1/3$) [tính lại ✓]. Mới; ghi review-log.
- **(d) tr.88:** "As long as T is chosen to be a random subset ..., the expected value of this fraction will be the same as the Jaccard similarity": chỉ gần đúng (kỳ vọng của một tỷ số, có điều kiện giao khác rỗng); Ví dụ 3.9 của chính sách cho $1/3\ne1/2$. Thân bài không phát biểu câu này; Mệnh đề 05.30 chỉ nêu cận giữa Jaccard nhỏ nhất và lớn nhất của các nhóm. Mới; ghi review-log.
- **(e) SL-MMDS tr.24:** "$\binom{N}{2}\approx5\cdot10^{11}$ phép so, $10^5$ giây mỗi ngày, $10^6$ phép so mỗi giây: 5 ngày" — $5\cdot10^{11}/10^{6}=5\cdot10^5$ giây $\approx5{,}79$ ngày với $86\,400$ giây mỗi ngày; slide làm tròn ngày thành $10^5$ giây. Ghi chú dùng $5{,}79$ ngày (Ví dụ 05.2) [tính lại ✓].

## 9. Tình huống và nhầm lẫn

### 9.1 Tình huống áp dụng (GC-DSFA-12: ≥ 2, ≤ 4 nhãn mỗi tình huống, có bước chi phí; một tình huống có giả thiết bị vi phạm thật)

- **Tình huống 05.1 (Kho một triệu tài liệu, chữ ký 250 thành phần; giữ):** dữ kiện MMDS Ví dụ 3.10; các bước: tập mã $\le199\,968$ byte mỗi tài liệu; chữ ký $1\,000$ byte, cả kho $10^9$ byte (1 GB); quét hàng: $nR\le1{,}07\cdot10^{12}$ phép băm, $nL\le1{,}25\cdot10^{13}$ phép $\min$; chia nhóm hàng: $R\approx4{,}3\cdot10^9$ và $L\le5\cdot10^{10}$; độ lệch chuẩn $\le1/(2\sqrt{250})\approx0{,}032$; số cặp vẫn $\approx5\cdot10^{11}$ [tính lại ✓]. Giả thiết ghi rõ: có sẵn biểu diễn theo hàng; mã băm shingle phân bố đều. Kết luận dừng ở con số, không nhắc bài sau.
- **Tình huống 05.2 (Tài liệu ngắn hơn độ dài shingle; giữ; giả thiết bị vi phạm thật):** hai tin rác `Mua ngay` (8 ký tự) và `Gia soc` (7 ký tự), $k=9$: $S_9=\varnothing$, cột toàn $+\infty$, $\widehat s=1$ dù hai tài liệu khác hẳn [tính lại ✓]; giả thiết vi phạm: $S\cup T\ne\varnothing$ của Định lý 05.16. Thêm một câu có nguồn: Spark MLlib không biến đổi tập rỗng, đòi véc-tơ có ít nhất một phần tử khác 0 (U2, đã kiểm). Cách xử lý (MMDS Bài 3.3.8 để trong `exercises.md`; thân tình huống chỉ nêu hai lựa chọn: lọc tài liệu ngắn trước, hoặc dùng $k$ nhỏ hơn cho chúng), không giải trọn bài 3.3.8.

### 9.2 Nhầm lẫn có nguồn (GC11; mỗi nhầm lẫn một phản ví dụ số)

| Nhầm lẫn | Nguồn | Phản ví dụ |
|---|---|---|
| giá trị MinHash phải là số hàng theo thứ tự hoán vị (hay phải là số hàng gốc) | CS246 tr.28 ("Students sometimes ask ...") | hai cách cho cùng quan hệ trùng trên bốn tập đặc trưng (Ví dụ 05.9 và 05.14 cho cùng ước lượng) |
| hoán vị là bắt buộc vì $R$ phải nguyên tố | MMDS tr.85 (8.2 b) | $(3r+1)\bmod8$ là hoán vị |
| khoảng trắng không ảnh hưởng tập shingle | MMDS Ví dụ 3.4 | touchdown: $0$ so với $1/41$ |

Nhầm lẫn "ước lượng là Jaccard của hai tập giá trị trong chữ ký" (ghi ở review-log cũ, không có nguồn ngoài) không đưa vào thân bài (GC11); thành câu hỏi tự kiểm tra Mục 4: $\sigma(S)=(1,0)$, $\sigma(T)=(0,1)$ cho tỷ lệ tọa độ trùng $0$, còn hai tập giá trị $\{0,1\}$ bằng nhau, Jaccard $1$ [tính lại ✓].

## 10. Gói mã `materials/lec-05/code/` (NT-DSFA-14 bước 7, NT-DSFA-16 e)

**Quyết định: viết mới** (Bài 05 chưa có gói). Khuôn: gói Bài 13 và gói Bài 02 hiện có (`materials/lec-02/code/`): docstring tiếng Việt, "Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn", dấu chấm thập phân trong đầu ra chương trình (ngoại lệ VP-DSFA-4); `Fraction` để kiểm số tay.

| Tệp | Hàm (trùng tên hàm con trong mã giả) | Bộ đếm | Dùng ở |
|---|---|---|---|
| `shingle.py` | `chuan_hoa_khoang_trang(D)`, `tao_tap_shingle(D, k)`, `tao_tap_ma(D, k, g)`, `jaccard(S, T)` | lớp `BoDem`: số cửa sổ, số lần chèn, số ký tự đọc; kiểm $w$ và $\lvert S\rvert\le w$ | Mục 2, 3 |
| `minhash.py` | `minhash(S, pi)`, `chu_ky_hoan_vi(cac_tap, cac_pi)`, `uoc_luong_jaccard(a, b)` | đếm số phần tử duyệt trong `minhash` | Mục 4 |
| `quet_hang.py` | `cap_nhat_hang(SIG, v, K)`, `tinh_chu_ky(hang, cac_f, C)`, `tinh_chu_ky_theo_nhom(hang, f, m, n, C)`, `uoc_luong_bo_vo_cuc(a, b)`, `la_hoan_vi(alpha, beta, R)` | `BoDem`: phép khởi tạo, phép băm, phép $\min$; kiểm $nC+nR+nL=36$ trên Ví dụ 05.16; $R+L+nC$ cho chia nhóm | Mục 5 |
| `du_lieu.py` | `bon_tap_dac_trung()`, `tam_hang_hinh_3_5()`, `ma_tran_hinh_3_6()` (MMDS Bài 3.3.3) | — | mọi tệp |
| `mapreduce_chu_ky.py` | `map_chu_ky(khoi, cac_f, C)`, `reduce_min(khoa, gia_tri)`; chạy bằng `cong_viec_mapreduce` chép từ gói Bài 02 (cùng tên, cùng chữ ký; mỗi gói tự chạy được) | đếm cặp trung gian | Bài tập 3.3.7 (`exercises.md`, Thực hành); **không** in ra lời giải trong `practice-README.md` |
| `check_practice.py` | kiểm mọi con số của ghi chú | — | — |
| `practice-README.md` | môi trường, bản đồ tệp, bảng "thủ tục trong mã giả ↔ hàm", lệnh chạy, kết quả mong đợi | — | — |

`check_practice.py` kiểm (tất cả đã tính lại ✓ trong scratchpad): $3/7$ ($k=2$), $1/4$ ($k=3$), $4/5$; sáu cửa sổ, năm shingle; cận $3/7$ của Mệnh đề 05.4; `abab`/`baba`; touchdown $0$ và $1/41$; $49\,992$, $449\,928$, $199\,968$; $27^5$, $20^4$; Jaccard sáu cặp bốn tập; $h$ của `beadc`; chữ ký hai hoán vị; 120 hoán vị ($0,30,80,0,40,24$); $\sqrt{(2/9)/n}$ với $n=256$ ($1/1\,152$, $\approx0{,}029$; cận $1/32$); $556$, $625$; vết năm hàng và $\mathrm{SIG}$; 18 phép $\min$; 56 và 36; 74 và 54; họ 20 hàm ($13/20$, $7/20$); $(4r+2)\bmod5$ cho $(2,0,1,0)$; chia nhóm Hình 3.5 với $(3r+1)\bmod8$ (kỳ vọng chia cố định $1/3$, $1/6$, $1/2$; chia theo giá trị băm cho đúng $\mathrm{SIM}$, Mệnh đề 05.31); lời giải MapReduce hai khối (14 cặp); số của Tình huống 05.1 với $n=256$ ($2^{40}$, $1{,}28\cdot10^{13}$, $1\,024$ byte, $1{,}48$ ngày).

Khối mã trong ghi chú (gập, mỗi khối ≤ 30 dòng, chép nguyên văn từ tệp, bản rút không bộ đếm): Mục 2.3 `tao_tap_shingle`; Mục 3.2 `chuan_hoa_khoang_trang`, `tao_tap_ma`; Mục 4.2 `minhash`, `chu_ky_hoan_vi`, `uoc_luong_jaccard`; Mục 5.1 `cap_nhat_hang`, `tinh_chu_ky`; Mục 5.4 `tinh_chu_ky_theo_nhom`, `uoc_luong_bo_vo_cuc`. Bản ghi chú v2 (2026-12-23) đổi biến cửa sổ `s` → `q` trong `tao_tap_shingle`, `tao_tap_ma`, nhãn bước *cập nhật min* → *giữ giá trị nhỏ hơn* (chú thích trong `cap_nhat_hang`, `tinh_chu_ky`, `tinh_chu_ky_theo_nhom`) và docstring `tinh_chu_ky_theo_nhom`; gói cần chép lại năm hàm này.

## 11. Bài tập (BT-DSFA-1–11; `exercises.md` chỉ bài MMDS §3.1.4, §3.2.5, §3.3.8; không lời giải chính thức, người soạn tự viết và vai rà toán kiểm)

### 11.1 Bài tập cuối mục trong ghi chú (học phần dựng, giữ từ bản cũ đã duyệt 2026-11; mỗi mục `##` 2–5 một hoặc hai bài)

| Số mới | Cũ | Mục | Nội dung | Lời giải ngắn để kiểm | Mục tiêu |
|---|---|---|---|---|---|
| 05.1 | 05.3 | 2 | cửa sổ, shingle và Jaccard của chuỗi ngắn | theo lời giải cũ; người soạn chạy `check_practice.py` | M1 |
| 05.2 | 05.4 | 3 | mã 4 byte và dung lượng tập mã | theo lời giải cũ | M2 |
| 05.3 | 05.5 | 4 | thêm một phần tử và đổi hoán vị | theo lời giải cũ | M3, M4 |
| 05.4 | 05.8 | 4 | độ dài chữ ký cần thiết | $n\ge(2/9)/0{,}0004=555{,}6$ nên $556$; cận xấu nhất $625$ [tính lại ✓] | M3 |
| 05.5 | 05.10 | 5 | hàng chữ ký thứ ba $f_3=(4r+2)\bmod5$ | $f_3=(2,1,0,4,3)$, hàng $(2,0,1,0)$ [tính lại ✓] | M5 |
| 05.6 | 05.14 | 5 | hai cách chia khác của tám hàng | mục 7.2 [tính lại ✓] | M6 |

Mục 1 không có bài tập cuối mục (mục giới thiệu hai bài toán); câu hỏi tự kiểm tra của Mục 1 có một bài tính (số cặp của $10^4$ tài liệu).

### 11.2 `exercises.md` (đánh số tiếp; khuôn Bài 10: Mức nhận biết, Mức tính toán hoặc chứng minh, Mức vận dụng, Thực hành; BT-DSFA-4, BT-DSFA-5)

| Số mới | Cũ | Mức | Bài MMDS (mục, trang in, đã kiểm trong PDF) | Mục, mục tiêu | Ghi chú |
|---|---|---|---|---|---|
| 05.7 | 05.15 | nhận biết | 3.1.1, §3.1.4, tr.78 | 1; M1 | **(trên lớp)**; $1/3$, $2/5$, $1/6$ [tính lại ✓] |
| 05.8 | 05.16 | nhận biết | 3.2.1, §3.2.5, tr.80 | 2–3; M1, M2 | |
| 05.9 | 05.17 | nhận biết | 3.1.2, §3.1.4, tr.78 | đọc thêm | đánh dấu "Đọc thêm" |
| 05.10 | 05.18 | nhận biết | 3.2.2, §3.2.5, tr.81 | đọc thêm | đánh dấu "Đọc thêm" |
| 05.11 | 05.19 | tính toán hoặc chứng minh | 3.2.3, §3.2.5, tr.81 | 2; M1 | cận $\max(0,\ell-k+1)$ |
| 05.12 | 05.20 | tính toán hoặc chứng minh | 3.3.1, §3.3.8, tr.90 | 4; M3, M4 | **(trên lớp)**; Jaccard $0,1/4,2/3,0,1/3,1/5$; hoán vị $0,30,80,0,40,24$ trên 120 [tính lại ✓] |
| 05.13 | 05.21 | tính toán hoặc chứng minh | 3.3.2, §3.3.8, tr.90 | 5; M5 | hàng $h_3$: $(0,3,0,0)$; hàng $h_4$: $(3,0,1,0)$ [tính lại ✓] |
| 05.14 | 05.22 | tính toán hoặc chứng minh | 3.3.3, §3.3.8, tr.90–91, Hình 3.6 | 4–5; M3, M5 | **(trên lớp)**; $\mathrm{SIG}$ $(5,1,1,1)$, $(2,2,2,2)$, $(0,1,4,0)$; chỉ $h_3$ là hoán vị; ước lượng $1/3,1/3,2/3,2/3,2/3,2/3$ so với Jaccard $0,0,1/4,0,1/4,1/4$ [tính lại ✓] |
| 05.15 | 05.23 | tính toán hoặc chứng minh | 3.3.5 (!), §3.3.8, tr.91 | 4; M4 | |
| 05.16 | 05.24 | vận dụng | 3.3.8 (!), §3.3.8, tr.91 | 4–5; M6 | tập rỗng; Tình huống 05.2 |
| 05.17 | 05.25 | vận dụng | 3.3.7 (!), §3.3.8, tr.91 | 5; M6 | **(trên lớp)**; MapReduce chia theo hàng; phát biểu lại Map, Reduce trong đề (ghi chú không còn dẫn 02.8, 02.9, 02.11); dẫn Định nghĩa 02.6, 02.8, 02.9, 02.19, Thuật toán 02.11, Mệnh đề 02.21 (Combine giữ nguyên kết quả) thay cho Đn 02.1, BĐ 02.2, Đn 02.6, 02.7, 02.14, MĐ 02.15 cũ (dòng 329, 345 của `exercises.md` cũ); gợi ý dẫn Hệ quả 05.25 |
| 05.18 | 05.26 | vận dụng | 3.3.6 (!!), §3.3.8, tr.91 | 5; M6 | hoán vị vòng |
| 05.19 | 05.27 | vận dụng | 3.1.3 (!!), §3.1.4, tr.78, và 3.3.4 (!), §3.3.8, tr.91 | 4; M4 | |
| 05.20 | 05.28 | vận dụng | 3.3.9 (!!), §3.3.8, tr.91 | 5.4; M6 | bỏ nhãn "Đọc thêm" (Mục 5.4 nay ở thân bài); lời giải: có thể vượt, ví dụ nhóm 1 $x=1,y=0$, nhóm 2 $x=0,y=3$: trung bình $1/2>1/4$ [tính lại ✓] |
| 05.21 | mới | Thực hành | 3.3.3, tr.90–91, chạy bằng `tinh_chu_ky` | 5; M5, M6 | so $\mathrm{SIG}$ và bộ đếm với lời giải tay của 05.14 |
| 05.22 | mới | Thực hành | 3.3.7, tr.91, chạy bằng `map_chu_ky`, `reduce_min`, `cong_viec_mapreduce` | 5; M6 | đếm cặp trung gian có và không Combine trên bốn tập đặc trưng |

Không dùng: không còn bài nào của MMDS §3.1.4, §3.2.5, §3.3.8. Bài trộn (BT9): 05.17 dùng lại Bài 02; câu hỏi ôn cuối chương nối Ví dụ 01.8 với Tình huống 05.1.

### 11.3 Mục tiêu → bài tập (BT-DSFA-7)

| Mục tiêu | Bài trong ghi chú | Bài trong `exercises.md` |
|---|---|---|
| M1 lập tập shingle, Jaccard | 05.1 | 05.7, 05.8, 05.11 |
| M2 độ dài và mã băm | 05.2 | — |
| M3 chữ ký MinHash, độ dài theo sai số | 05.3, 05.4 | 05.12, 05.13, 05.14, 05.16, 05.20 |
| M4 chứng minh xác suất trùng | 05.3 | 05.12, 05.15, 05.18, 05.19 |
| M5 vết quét hàng | 05.5 | 05.14, 05.21 |
| M6 chi phí các cách tính chữ ký | 05.6 | 05.17, 05.21, 05.22 |
| Đọc thêm: đa tập, shingle theo từ dừng | — | 05.9, 05.10 |

Bảng khớp bảng "Mục tiêu và bài tập" của `exercises.md` hiện hành (2026-12-23).

### 11.4 Recitation (13 trang, BT-DSFA-11; bài lấy từ `exercises.md`)

Trang tiêu đề; MMDS 3.1.1 = Bài tập 05.7 (đề, lời giải: 2 trang); MMDS 3.3.1 = Bài tập 05.12 (đề; Jaccard sáu cặp; đếm hoán vị cho một cặp và đối chiếu: 3 trang); MMDS 3.3.3 = Bài tập 05.14 (đề và ma trận Hình 3.6 dạng bảng; vết; $\mathrm{SIG}$; ước lượng so với Jaccard thật: 4 trang); MMDS 3.3.7 = Bài tập 05.17 (đề; Map, Reduce, Combine và ví dụ hai khối: 2 trang); trang "Bài tập về nhà". $1+2+3+4+2+1=13$. Bản cũ dùng 3.1.1, 3.2.3, 3.3.1, 3.3.2, 3.3.3; bản mới thay 3.2.3, 3.3.2 bằng 3.3.7 để luyện cải tiến song song và nối Bài 02.

## 12. Câu hỏi mở cho điều phối viên (mỗi câu có phương án đề xuất)

- **Q1. Số hiệu đổi làm hỏng dẫn chiếu ở bài khác** (Bài 06, 08, 09, 10, 11, 12; mục 7.3). Đề xuất: không sửa trong đợt Bài 05. Bài 06, 08, 09, 10 dùng bảng 7.3 khi được dựng lại trong đợt này; Bài 11 sửa một lượt nhỏ (hai chỗ "Mệnh đề 05.19" → "Mệnh đề 05.24") sau khi ghi chú 05 mới được duyệt; Bài 12 báo phiên đang giữ Bài 12. Phương án khác: giữ số cũ cho các kết quả bị dẫn (đánh số không liên tục) — không đề xuất vì trái GC19.
- **Q2. Tính chữ ký bằng MapReduce: thân bài hay bài tập.** Đề xuất: bài tập (MMDS 3.3.7 trong `exercises.md`, recitation, Thực hành 05.22), vì MMDS đặt nó là bài tập (!) và đưa lời giải vào thân bài làm mất bài đó; vẫn nối Bài 02 bằng số mới. Phương án khác: Mục 5.4 thành "tính song song" (≈ 650 từ, Thuật toán `TÍNH-CHỮ-KÝ-MAPREDUCE`, ví dụ hai khối đã tính) và chia nhóm hàng về đọc thêm.
- **Q3. Chia nhóm hàng (MMDS §3.3.6–3.3.7): thân bài hay đọc thêm.** Đề xuất: thân bài (Mục 5.4), vì đây là cải tiến của chính giáo trình có giới hạn có số ($nR$ phép băm → $R$) và ví dụ tính tay; phần lệch được nêu đúng (8.2 d). Phương án khác: giữ đọc thêm như bản cũ, mạch 5 còn ≈ 12 trang.
- **Q4. Ví dụ 120 hoán vị** lộ lời giải MMDS 3.3.1 (b). Đề xuất: ghi chú chỉ nêu cặp $S_1,S_4$ (như bản cũ); năm cặp còn lại để bài tập.
- **Q5. Tên bài thêm "chữ ký".** Đề xuất: "Biểu diễn tương đồng: shingling và chữ ký MinHash"; tên tệp giữ (NT-DSFA-16 g); `index.html` cập nhật tên khi đẩy (phiên điều phối, không phải người soạn).
- **Q6. Bài tập cuối mục học phần dựng.** Mọi bài MMDS của §3.1–3.3 đã nằm trong `exercises.md`; sáu bài cuối mục giữ từ bản cũ đã duyệt (học phần dựng, có lời giải). Đề xuất: giữ (như dàn ý Bài 13 có bài học phần dựng). Phương án khác: chuyển MMDS 3.2.3, 3.3.2, 3.3.5 vào cuối mục và để `exercises.md` 11 bài.
- **Q7. Nhận xét có nguồn ngoài giáo trình** (datasketch, Spark, Elasticsearch, Lee và cộng sự 2022, Schleimer và cộng sự 2003) chỉ ở đoạn ứng dụng và hai khối "Trong thực hành". Đề xuất: giữ, không số liệu hiệu năng; tài liệu tham khảo ghi URL và ngày truy cập 2026-12-23.

## 13. Hình SVG (NT29, NT30; nhãn ≤ 5 âm tiết, đo phông thật — bài học Bài 13)

Bộ sinh hình: `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-05/` (người soạn kiểm có sẵn chưa; nếu hình cũ không có bộ sinh, sửa trực tiếp SVG và ghi review-log); hình có sẵn trong `2627-1/img/lec-05/` dùng lại khi đúng số mới và thuật ngữ mới.

| # | Hình | Dùng ở | Có sẵn |
|---|---|---|---|
| H1 | ba cách chọn phần tử cho `abcdabd`/`abcxabd` ($4/5$, $0$, $3/7$) | 1.1; mạch 1 | mới |
| H2 | bản tin đăng lại ở ba báo | 1.1; mạch 1 | `ban-tin-dang-lai.svg` |
| H3 | kích thước ba biểu diễn (tài liệu, tập mã, chữ ký) theo byte | 1.2, 3.2; mạch 1, 3 | `kich-thuoc-bieu-dien.svg` (kiểm số $199\,968$, $1\,000$) |
| H4 | cửa sổ trượt trên `abcdabd` | 2.1; mạch 2 | `cua-so-shingle.svg` |
| H5 | $k$ cửa sổ chứa vị trí bị đổi | 2.1 (Mệnh đề 05.4); mạch 2 | `cua-so-mot-ky-tu.svg` |
| H6 | chuẩn hóa → cắt cửa sổ → băm → tập mã | 3.2; mạch 3 | `quy-trinh-bieu-dien.svg` |
| H7 | va chạm mã làm đổi Jaccard | 3.2; mạch 3 | mới |
| H8 | hoán vị `beadc` trên bốn tập đặc trưng, phần tử đầu tô đậm | 4.2; mạch 4 | `minhash-hoan-vi.svg` |
| H9 | ba loại hàng X, Y, Z; phần tử đầu của hợp | 4.3; mạch 4 | `phan-tu-dau-hop.svg`, `jaccard-ba-vung.svg` (chọn một) |
| H10 | một tọa độ là một phép thử; $\widehat s$ theo $n$ | 4.4; mạch 4 | `mot-phep-thu.svg` |
| H11 | hàm băm cảm sinh hoán vị | 5.1; mạch 5 | `bam-thay-hoan-vi.svg` |
| H12 | quét ma trận thưa, ô $\mathrm{SIG}$ đổi tô đậm | 5.1; mạch 5 | `quet-ma-tran-thua.svg` |
| H13 | tám hàng chia hai nhóm, chữ ký theo nhóm | 5.4; mạch 5 | mới |
| H14 | hai khối hàng, Map, gộp $\min$ | recitation (Bài tập 05.17) | mới |

Hình bỏ: `note-cau-truc-chuong-05.svg` (người soạn `grep` tham chiếu rồi đề xuất xóa trong commit của deck).

## 14. Rủi ro

| # | Rủi ro | Cách xử lý |
|---|---|---|
| R1 | deck vượt 72 (mạch 4 và 5 dài) | storyboard đếm trước; cắt theo thứ tự ở mục 4.3 |
| R2 | ghi chú vượt 16 000 từ | ngân sách 7.1; `note_checks.py` sau mỗi mục; không cắt chứng minh |
| R3 | số Bài 02 đổi khi ghi chú Bài 02 mới được duyệt | dấu [B02 mới]; chỉ `exercises.md` và recitation dùng |
| R4 | bài sau dẫn số cũ của Bài 05 | bảng 7.3; Q1 |
| R5 | viết "nhanh hơn $n$ lần" cho chia nhóm hàng | chỉ nêu số phép băm và phép $\min$ đếm được ($R$ so với $nR$); nêu cái giá (lệch $1/3$ so với $1/2$) |
| R6 | chép câu sai của MMDS (số nguyên tố; "expected number"; "expected value ... the same") | 8.2 a–d |
| R7 | lộ lời giải bài tập sách trong thân bài (3.3.1 (b), 3.3.7, 3.3.8, 3.3.9) | Q2, Q4; Tình huống 05.2 chỉ nêu hai lựa chọn; Mệnh đề 05.30 không nêu chiều lệch |
| R8 | nguồn ứng dụng nêu số liệu (Broder 1997, Lee và cộng sự 2022) | chỉ dẫn ở tài liệu tham khảo; không số hiệu năng |
| R9 | nhãn "Bước k" lọt vào chứng minh | đổi thành nhãn nội dung; `grep -n 'Bước [0-9]'` trước khi nộp |
| R10 | nhãn hình tràn ở 390 px (bài học Bài 13) | đo phông thật khi sinh hình |
| R11 | phiên khác đang sửa Bài 12–13; Bài 02–04 soạn song song | không chạm tệp Bài 02–04, 12, 13, `lecture-course.css`, `index.html`, `NGUYEN-TAC-*.md` |
| R12 | câu điều hướng sang Bài 06 (LSH) | GC-DSFA-16: ví dụ và tình huống dừng ở con số; chỉ trang Tổng kết của deck có một dòng nối Bài 06 theo `source.md` |
| R13 | lời giải sách tự viết sai (MMDS không có lời giải chính thức) | mọi số ở 11.2 đã tính lại; vai rà toán kiểm lại bằng `check_practice.py` |
