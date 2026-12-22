# Bài 06: Tìm cặp tương đồng bằng băm nhạy cảm cục bộ — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 06 (còn trong git). Ghi chú cũ `materials/lec-06/lecture-note.md` (25 967 từ `wc -w`, 1 724 dòng, không khối mã; giao việc ghi 25 832 chữ phần chữ), `exercises.md` (4 063 từ, Bài tập 06.15–06.30) và deck `lecture-06-tim-cap-tuong-dong-bang-lsh.html` là nguồn nội dung đã qua rà soát 2026-10/11; bản dựng lại giữ nội dung đúng và các sửa toán đã khóa trong `review-log.md` cũ (mục "Sai khác nguồn và sửa toán học đã khóa"), đổi thứ tự, độ dài, văn phong theo quy định mới. Bài 06 chưa có gói mã: gói `materials/lec-06/code/` viết mới (mục 10).
>
> Căn cứ: yêu cầu người dùng 2026-12-23 (NT-DSFA-16); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch" và "Mật độ trang listing", NT-DSFA-16 a–g, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md` BT1–BT13; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; `sources/source.md` (dòng 455 Bài 6: "Dùng Locality-Sensitive Hashing để tạo tập ứng viên và phân tích đánh đổi giữa bỏ sót với ứng viên giả", tiên quyết "Bài 5; xác suất của nhiều hàm băm và độ đo khoảng cách", MMDS 3e Chương 3 §3.4–3.8; dòng 435 tình huống "Tìm nhanh các cặp tài liệu có khả năng tương đồng cao | Không thể tính độ tương đồng chính xác cho mọi cặp ứng viên"; dòng 473 "dùng chữ ký MinHash của buổi 5 và bổ sung độ đo khoảng cách theo phạm vi sách"); `sources/reference-slides/README.md` hàng 6; mẫu `planning/lec-13/outline.md`; dàn ý đã duyệt `planning/lec-05/outline.md` (số hiệu Bài 05 mới, §7.3).
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2). Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3 (2020), Chương 3, tệp `sources/textbooks/mmds-3e-ch03-finding-similar-items.pdf` ("tr. X" là trang in; trang PDF = X − 71; §3.4 tr.91–96, §3.5 tr.96–103, §3.6 tr.103–108, §3.7 tr.108–114, §3.8 tr.114–122; đã đối chiếu từng trang bằng `pdftotext` 2026-12-23). **SL-MMDS** = `sources/reference-slides/mmds/ch03-lsh.pdf` (59 trang; trang PDF: tr.43–47 phân dải, tr.48–50 hai cặp $s=0{,}8$ và $0{,}3$, tr.54–57 đường xác suất). **CS246a** = `stanford-cs246/03-lsh.pdf` (54 trang; tr.39–40, 48–49 theo dàn ý cũ), **CS246b** = `stanford-cs246/04-lsh_theory.pdf` (60 trang; trang PDF: tr.17 độ đo, tr.18–22 họ nhạy cảm, tr.25–31 và 35–37 AND/OR, tr.33–34 chọn $r$, $b$ theo diện tích sai, tr.45–51 góc, tr.53–58 Euclid). So sánh cụm giữ như dàn ý cũ: nội dung trùng, chọn MMDS; riêng hình góc theo cách tổ chức của CS246b tr.48–49 (đã ghi review-log cũ).
>
> **Số hiệu Bài 05** ghi theo dàn ý đã duyệt `planning/lec-05/outline.md` §7.3, kèm dấu **[B05 mới]** (nghĩa là "theo dàn ý Bài 05"); người soạn `grep` "[B05 mới]" và đối chiếu với ghi chú Bài 05 đã duyệt trước khi nộp. Số hiệu Bài 02 theo `planning/lec-02/outline.md` §7.1, dấu **[B02 mới]**. Bài 01 không dựng lại: số hiệu giữ. Mọi con số đánh dấu [tính lại ✓] đã được tính lại bằng `scratchpad/lec06/calc/check.py`, `ex.py` (2026-12-23); người soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" trong tệp này là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → mã giả → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16). Mọi chứng minh cũ dùng nhãn "**Bước k (…)**" (Mệnh đề 06.5, Định lý 06.7, 06.32, 06.36 cũ…): đổi thành nhãn nội dung ("**Khởi tạo.** **Duy trì.** **Kết thúc.**", "**Một dải.** **Mọi dải.** **Biến cố bù.**").

## 0. Tóm tắt quyết định

- **Hai bài toán** (khớp hai nửa của MMDS: §3.4 trên chữ ký MinHash; §3.5–3.7 trên độ đo khoảng cách tổng quát; mỗi bài toán có đầu vào, đầu ra, giới hạn riêng):
  - Bài toán 1 (tìm cặp có Jaccard cao trên chữ ký): cho ma trận chữ ký MinHash $\mathrm{SIG}$ cỡ $n\times C$ (Định nghĩa 05.13 [B05 mới]) của $C$ tập và ngưỡng $t$, trả các cặp có $\mathrm{SIM}\ge t$ mà không xét đủ $\binom C2$ cặp; chấp nhận bỏ sót với xác suất nhỏ, tính được (MMDS §3.4, tr.91–96).
  - Bài toán 2 (tìm cặp gần theo một độ đo khoảng cách): cho $C$ điểm (véc-tơ số, véc-tơ bit, tập) với độ đo $d$ và hai ngưỡng $d_1<d_2$, trả các cặp có $d\le d_1$, hiếm khi xét cặp có $d\ge d_2$ (MMDS §3.5–3.7, tr.96–114).
  - Lý do hai bài toán, không ba: đầu vào khác (chữ ký số nguyên đã có so với dữ liệu thô với độ đo bất kỳ), bảo đảm khác (xác suất theo Jaccard $s$ so với cặp cận $(p_1,p_2)$ theo ngưỡng khoảng cách). Ba ứng dụng của MMDS §3.8 (đối sánh hồ sơ, vân tay, bản tin) không có đầu vào hay bảo đảm mới, nên thành bảng ứng dụng và tình huống, không thành bài toán thứ ba (Q2).
- **Thuật toán chính** (vòng đầy đủ bước 5–8):
  - Bài toán 1: **phân dải chữ ký và xác minh** `PHÂN-DẢI-VÀ-XÁC-MINH` (Thuật toán 06.4 cũ; MMDS §3.4.1–3.4.3). Lý do: là thuật toán duy nhất của sách cho bài toán; có tính đúng chứng minh được bằng bất biến, định lý xác suất $P_{b,r}(s)=1-(1-s^r)^b$ và mô hình chi phí $Q$, $K$; mọi phần sau dùng lại các hàm con của nó.
  - Bài toán 2: **tạo ứng viên theo họ nhạy cảm bằng phép ghép đồng thời rồi ít nhất một** `TẠO-ỨNG-VIÊN-THEO-HỌ` (MMDS §3.6.1–3.6.3). Lý do: là khung chung mà MMDS dùng cho mọi độ đo; nó tổng quát hóa phân dải (Nhận xét 06.27 cũ: phân dải là ghép đồng thời $r$ rồi ít nhất một $b$), dùng lại `LẬP-THÙNG`, `PHÁT-CẶP`, `XÁC-MINH` của bài toán 1, và có mệnh đề xác suất $p\mapsto1-(1-p^r)^b$ chứng minh được. Thuật toán chạy với họ MinHash (đã có) ở Mục 4; các họ cho độ đo khác là cải tiến ở Mục 5.
- **Chuỗi cải tiến** (bước 9; vòng rút gọn: ý tưởng, mã giả hoặc định nghĩa, ví dụ, kết quả, chi phí; giới hạn có số của bước trước mở bước sau):
  1. Bài toán 1, mạch 3 (Mục 3): **chọn số dải và số hàng theo ngưỡng** `CHỌN-SỐ-DẢI` (MMDS §3.4.2–3.4.3 bước 4, Hình 3.9). Giới hạn mở: cấu hình cố định $(b,r)=(20,5)$ có $s_{1/2}=0{,}508695962$ [tính lại ✓]; với ngưỡng $t=0{,}8$, cặp có $s=0{,}6$ thành ứng viên với xác suất $0{,}801902454$, cặp $s=0{,}5$ với $0{,}470050715$ [tính lại ✓]: phần lớn công việc xác minh rơi vào cặp dưới ngưỡng. Thêm: kỳ vọng số ứng viên $\mathbb E[K]$, $\mathbb E[Q]$ (Mệnh đề 06.13 cũ) để chọn $(b,r)$ theo chi phí, và bước lọc theo $\widehat s$ (MMDS §3.4.3 bước 6) như một nhận xét có cái giá (thêm bỏ sót).
  2. Bài toán 2, mạch 5 (Mục 5): ba **họ cơ sở** cho ba độ đo khác Jaccard. Giới hạn mở từ Mục 4: họ MinHash chỉ áp cho tập; hai véc-tơ $x=(3,4,5,6)$, $y=(4,3,2,1)$ có góc $38{,}047579^\circ$ và khoảng cách Euclid $6$, nhưng tập chỉ số khác 0 của chúng trùng nhau, Jaccard $1$ [tính lại ✓]. Thứ tự và giới hạn nối:
     - **họ chọn tọa độ** cho khoảng cách Hamming (MMDS §3.7.1): xác suất trùng $1-d_H/D$; giới hạn: chỉ $D$ hàm khác nhau (với $D=5$, mười sáu hàm của Ví dụ 06.13 phải lặp tọa độ) và chỉ cho véc-tơ bit;
     - **họ siêu phẳng ngẫu nhiên và chữ ký dấu** cho khoảng cách góc `CHỮ-KÝ-DẤU`, `ƯỚC-LƯỢNG-GÓC` (MMDS §3.7.2–3.7.3; Thuật toán 06.33 cũ); giới hạn: góc bỏ qua độ dài, $x$ và $2x=(6,8,10,12)$ có góc $0$ nhưng cách nhau $\|x\|_2=\sqrt{86}\approx9{,}27$ [tính lại ✓];
     - **họ chiếu có dịch** cho khoảng cách Euclid (MMDS §3.7.4; Datar và cộng sự 2004 §3.2 cho phép dịch đều); bộ tham số $(a/2,2a,1/2,1/3)$ chỉ chứng minh cho $D=2$ (giới hạn ghi ở Nhận xét, phần nhiều chiều vào đọc thêm).
  - Chi phí tính chữ ký của ba họ (Mệnh đề 06.38 cũ) là phần đánh giá của Mục 5, không phải cải tiến riêng.
- **Thuật toán và kết quả phụ:** khoảng cách chỉnh sửa (MMDS §3.5.5) và họ chiếu trong nhiều chiều (MMDS §3.7.5) vào vùng đọc thêm gập (GC-DSFA-15); không mục tiêu nào gắn với chúng. Ghép tầng 256 hàm (MMDS Ví dụ 3.21) một câu ở Mục 4.4. Bản tin gần trùng (MMDS §3.8.6): bỏ khỏi thân bài (shingle theo từ dừng đã ở vùng đọc thêm của Bài 05, Định nghĩa 05.33 [B05 mới]); chỉ một dòng ở bảng ứng dụng U1.
- **Ví dụ xuyên suốt** (giữ ví dụ cũ, VP-DSFA-6):
  - **bốn tập đặc trưng** $S_1=\{a,d\}$, $S_2=\{c\}$, $S_3=\{b,d,e\}$, $S_4=\{a,c,d\}$ (MMDS Hình 3.2; Jaccard sáu cặp $0,\ 1/4,\ 2/3,\ 0,\ 1/3,\ 1/5$ [tính lại ✓]) với **chữ ký bốn hàng**: hai hàng của Ví dụ 05.14 [B05 mới] $(1,3,0,1)$, $(0,2,0,0)$ và hai hàng của MMDS Bài 3.3.2 ($h_3=(2x+4)\bmod5$, $h_4=(3x-1)\bmod5$): $(0,3,0,0)$, $(3,0,1,0)$ [tính lại ✓] (Q3: lộ lời giải Bài tập 05.13 [B05 mới]);
  - **kho một triệu tài liệu** (MMDS Ví dụ 3.10; Ví dụ 05.2 [B05 mới]) cho quy mô, chặn số ứng viên giả ở Mục 3 và câu trả lời "Vấn đề trung tâm" ở Tổng kết;
  - **hai véc-tơ bốn chiều** $x=(3,4,5,6)$, $y=(4,3,2,1)$ (MMDS Ví dụ 3.22) cho bài toán 2 (Ví dụ 06.2), giới hạn mở Mục 5, chạy tay chữ ký dấu và Tình huống 06.3.
- **Độ dài dự kiến:** ghi chú $\approx15\,850$ từ `wc -w` không kể khối mã (mục 7.1; nhắm 12 000–16 000), giảm từ 25 967; khối mã $\approx190$ dòng tính riêng; `exercises.md` $\approx4\,600$ từ (không tính vào ghi chú).
- **Số trang deck dự kiến:** 68 trang giảng (trần 72) + 13 trang recitation (trần 14), sáu mạch (mục 4.3).

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn dẫn

- **Tên bài:** "Bài 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ". Tiếng Việt toàn phần theo VP-DSFA-10, trùng tên thẻ Bài 6 trên `index.html` hiện có; chữ viết tắt "LSH" chỉ ở lần dùng đầu trong ngoặc: "băm nhạy cảm cục bộ (locality-sensitive hashing, LSH)". Tên cũ "Tìm cặp tương đồng bằng LSH" có từ tiếng Anh ở tiêu đề, trái VP-DSFA-10. Tên tệp deck giữ (NT-DSFA-16 g). Thuật ngữ "băm nhạy cảm cục bộ" so với "băm nhạy cảm theo tính cục bộ" của Bài 01: Q1.
- **Câu hỏi trung tâm (một ý, chỉ dùng từ sinh viên đã có, VP25):** "Làm thế nào để tìm các cặp tài liệu giống nhau trong một kho rất lớn mà không phải so mọi cặp?" ("cặp", "kho", "giống nhau" có từ Bài 01, 05; không dùng "ứng viên", "dải", "băm nhạy cảm").
- **Luận điểm bìa (NT11, ≤ 22 âm tiết, không `<br>`):** "Băm nhiều lần để cặp giống nhau dễ rơi chung một thùng." (13 âm tiết; "thùng" có từ Định nghĩa 01.8; cơ chế nằm ở ghi chú diễn giả của bìa).
- **Đối tượng của đoạn dẫn (GC-DSFA-2, ba đến năm):** phân dải chữ ký và tập ứng viên; xác suất thành ứng viên $P_{b,r}(s)$ và cách chọn $(b,r)$; độ đo khoảng cách và họ hàm băm nhạy cảm; phép ghép đồng thời và ít nhất một; ba họ cho khoảng cách Hamming, góc và Euclid. Đoạn dẫn không có bản đồ chủ đề. Hình cấu trúc chương (H1, dùng lại `quy-trinh-cap.svg` sửa nhãn) đặt ở đầu Mục 1, không ở đoạn dẫn.

## 2. Hai bài toán (bước 1–4)

Mục 1 mở bằng kết quả bài trước có số hiệu (kinh nghiệm Bài 02–05): "Ví dụ 05.2 [B05 mới]: chữ ký 250 thành phần làm mỗi tài liệu còn $1\,000$ byte, cả kho $10^9$ byte, nhưng kho $10^6$ tài liệu vẫn có $499\,999\,500\,000$ cặp và so mọi cặp chữ ký mất $\approx5{,}79$ ngày ở một micro giây mỗi cặp [tính lại ✓: $499\,999{,}5$ s $/86\,400=5{,}787$]", rồi hình H1 (chữ ký → bộ tạo ứng viên → xác minh → kết quả; hai nhánh "chữ ký MinHash" và "dữ liệu với độ đo $d$"). Không lặp định nghĩa chữ ký (chỉ dẫn số).

### 2.1 Bài toán 1: tìm cặp có Jaccard cao trên chữ ký

- **Đầu vào:** $C$ tập hữu hạn **không rỗng** $S_1,\dots,S_C$ (giữ quyết định review-log cũ: Jaccard của hai tập rỗng chưa định nghĩa); ma trận chữ ký $\mathrm{SIG}$ cỡ $n\times C$ với các hàng là MinHash độc lập (Định nghĩa 05.13 [B05 mới]); ngưỡng $t\in(0,1]$.
- **Đầu ra:** tập $R_t=\{(c,c'):c<c',\ \mathrm{SIM}(S_c,S_{c'})\ge t\}$ (Định nghĩa 01.10 với $\tau=t$), hoặc một tập con $\widehat R\subseteq R_t$ do bước xác minh trả; xác suất một cặp của $R_t$ bị bỏ sót phải tính được theo $s$.
- **Giới hạn:** số phép tính Jaccard gốc nhỏ hơn nhiều $\binom C2$; bộ nhớ $O(nC)$ cho chữ ký cộng các bảng băm; một lượt đọc $\mathrm{SIG}$.
- **Định nghĩa (Định nghĩa 06.1 mới = Định nghĩa 06.1 cũ, rút gọn):** bộ tạo ứng viên (candidate generator) trả tập cặp $\mathcal C$; xác minh tính $\mathrm{SIM}$ gốc trên $\mathcal C$; ứng viên giả, cặp bỏ sót theo đoạn sau Ví dụ 01.9 (dẫn, không định nghĩa lại); kết quả $\widehat R=\mathcal C\cap R_t$ theo Mệnh đề 01.16.
- **Ví dụ có số (bước 2; Ví dụ 06.1 mới, học phần dựng trên dữ kiện MMDS Hình 3.2):** bốn tập đặc trưng, $t=1/2$: sáu cặp, Jaccard $0,\ 1/4,\ 2/3,\ 0,\ 1/3,\ 1/5$ [tính lại ✓], $R_{1/2}=\{(1,4)\}$; xét mọi cặp tốn sáu phép tính Jaccard cho một cặp kết quả. Nhắc Nhận xét 06.2 cũ một câu: $\widehat s(S_1,S_4)=1$ trên hai hàng đầu nhưng $s=2/3$, nên quyết định cuối dùng $s$ gốc.
- **Ứng dụng (bước 3):** bảng U1 (mục 2.3).
- **Tính chất (bước 4; đặt ở đầu Mục 2, không ở Mục 1):** **Mệnh đề 06.4 mới (Trùng cả một dải; tách từ chứng minh Định lý 06.7 cũ):** nếu $r$ hàng của $\mathrm{SIG}$ là MinHash độc lập thì $\Pr[\text{hai cột trùng cả }r\text{ hàng}]=s^r$. Chứng minh: Định lý 05.16 [B05 mới] cho mỗi hàng, độc lập cho tích. Số: $0{,}8^5=0{,}32768$, $0{,}3^5=0{,}00243$, tỷ số $\approx134{,}8$ [tính lại ✓]: đòi trùng cả khối làm tách xa cặp giống và cặp khác, nhưng cặp $s=0{,}8$ cũng chỉ trùng một khối với xác suất $\approx1/3$; nhiều khối độc lập bù lại. Đây là cầu nối sang ý tưởng phân dải.

### 2.2 Bài toán 2: tìm cặp gần theo một độ đo khoảng cách

- **Đầu vào:** $C$ điểm $x_1,\dots,x_C$ của một không gian có **độ đo khoảng cách** $d$ (Định nghĩa 06.2 mới: bốn tiên đề không âm, bằng 0 khi và chỉ khi trùng, đối xứng, tam giác; MMDS §3.5.1, tr.97; tách phần tiên đề của Định nghĩa 06.14 cũ); hai ngưỡng $d_1<d_2$.
- **Đầu ra (Định nghĩa 06.3 mới):** tập con của $R(d_1)=\{(c,c'):d(x_c,x_{c'})\le d_1\}$ chứa mỗi cặp của $R(d_1)$ với xác suất cao; mỗi cặp có $d\ge d_2$ thành ứng viên với xác suất thấp. Cặp có $d_1<d<d_2$ không ràng buộc (MMDS §3.6.1, tr.104).
- **Giới hạn:** như bài toán 1 (số phép tính $d$ nhỏ hơn nhiều $\binom C2$), thêm: không có chữ ký MinHash khi dữ liệu là véc-tơ số.
- **Ví dụ có số (bước 2; Ví dụ 06.2 mới, dữ kiện MMDS Ví dụ 3.22, tr.111):** hai véc-tơ bốn chiều $x=(3,4,5,6)$, $y=(4,3,2,1)$: $x\cdot y=40$, $\|x\|_2=\sqrt{86}\approx9{,}274$, $\|y\|_2=\sqrt{30}\approx5{,}477$, $\cos\theta\approx0{,}7875$, $\theta\approx38{,}05^\circ$; $\|x-y\|_2=6$, $\|x-y\|_1=10$ [tính lại ✓]. Câu kết: hai đại lượng khác nhau cho cùng một cặp, và cả hai không phải Jaccard của hai tập (giới hạn mở Mục 5 dùng lại số này).
- **Ứng dụng (bước 3):** bảng U2 (mục 2.3).
- **Tính chất (bước 4; đầu Mục 4):** bốn độ đo cụ thể ($L_q$, Jaccard, góc, Hamming) và việc họ MinHash là $(d_1,d_2,1-d_1,1-d_2)$-nhạy cảm (Hệ quả 06.23 cũ) là tính chất của bài toán 2 đặt ở Mục 4.1–4.2.

### 2.3 Ứng dụng thực tế (bước 3; mỗi nhận định có nguồn; không số liệu hiệu năng)

Nguồn web đã kiểm bằng WebFetch ngày 2026-12-23 ("đã kiểm"; PDF tải về scratchpad, trích bằng `pdftotext`). Trong ghi chú, U1 ở đoạn ứng dụng của Mục 1.1, U2 ở Mục 1.2; mỗi `##` tối đa một khối "Trong thực hành" (GC-DSFA-13). Trích dẫn tại chỗ theo GC25; trên deck nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo".

**U1. Bài toán 1: phân dải chữ ký MinHash** (Mục 1.1; "Trong thực hành" Mục 2 và Mục 3)

| Hệ thống | Vai trò của thuật toán | Nguồn |
|---|---|---|
| Thư viện datasketch (Python), lớp `MinHashLSH` | chia `num_perm` giá trị của chữ ký thành $b$ dải, mỗi dải $r$ giá trị; ngưỡng và `num_perm` cố định khi khởi tạo; truy vấn trả **ứng viên** ("everything that collided in some band"), ứng dụng cần ngưỡng chính xác phải xác minh lại; hàm dựng duyệt mọi cặp $(b,r)$ để đặt vùng chuyển tiếp tại ngưỡng, cực tiểu diện tích dương giả dưới ngưỡng và âm giả trên ngưỡng có trọng số (`weights`); `params=(b, r)` đặt tay; tài liệu dẫn MMDS Chương 3 | `https://ekzhu.com/datasketch/lsh.html` (đã kiểm) |
| Apache Spark MLlib, `MinHashLSH` với `approxSimilarityJoin` | phép nối tương đồng gần đúng trả các cặp hàng của hai tập dữ liệu có khoảng cách nhỏ hơn ngưỡng; `numHashTables` là số bảng băm, dùng cho phép khuếch đại OR; khuếch đại AND chưa có ("In future releases, we will implement AND-amplification"), tức mỗi bảng tương ứng một dải $r=1$ | `https://spark.apache.org/docs/latest/ml-features.html#locality-sensitive-hashing` (đã kiểm) |
| Lọc dữ liệu huấn luyện mô hình ngôn ngữ (NearDup) | chữ ký $9\,000$ MinHash của tập 5-gram, chia thành $450$ nhóm, mỗi nhóm $20$ giá trị; hai tài liệu trùng ở ít nhất một nhóm thành ứng viên; ứng viên được tính Jaccard thật, giữ khi trên $0{,}8$, rồi lọc bằng độ giống chỉnh sửa trên $0{,}8$; cấu hình thứ hai $40$ nhóm $20$ giá trị, chữ ký $800$, ngưỡng $0{,}9$. Bài báo viết $b=20$, $r=450$ với vai trò **ngược** MMDS (công thức $1-(1-s^{b})^{r}$): theo ký hiệu của ghi chú là $r=20$ hàng, $b=450$ dải (mục 8.2 c) | Lee và cộng sự (2022), "Deduplicating Training Data Makes Language Models Better", ACL 2022, §4.2 và Phụ lục A (đã kiểm, `https://arxiv.org/abs/2107.06499`) |
| Gom bản tin đăng lại (mô tả của giáo trình) | cùng một bản tin của hãng thông tấn xuất hiện ở nhiều báo với phần quanh khác nhau; tìm cặp trang có Jaccard cao trên tập shingle theo từ dừng (Định nghĩa 05.33 [B05 mới]) rồi phân dải như Mục 2 | MMDS §3.8.6, tr.120–121 |

Với NearDup, ghi chú chỉ dùng số cấu hình ($r=20$, $b=450$, ngưỡng $0{,}8$) để tính $P$ ở Nhận xét 06.15 (Trong thực hành): $P(0{,}8)=0{,}994583$, $P(0{,}7)=0{,}301771$, $s_{1/2}\approx0{,}7234$ [tính lại ✓]; không dùng số tài liệu, thời gian hay tỷ lệ trùng của bài báo.

**U2. Bài toán 2: họ nhạy cảm cho độ đo khác Jaccard** (Mục 1.2; "Trong thực hành" Mục 4 và Mục 5)

| Hệ thống | Vai trò | Nguồn |
|---|---|---|
| Apache Spark MLlib, `BucketedRandomProjectionLSH` | họ cho khoảng cách Euclid: $h(x)=\lfloor x\cdot v/r\rfloor$ với $v$ véc-tơ đơn vị ngẫu nhiên và $r$ độ dài thùng do người dùng đặt (Spark gọi là `bucketLength`; khác ký hiệu $r$ của ghi chú); **không có phép dịch** ngẫu nhiên như Định nghĩa 06.32; thùng dài làm tăng cả cặp đúng và cặp giả chung thùng; tài liệu định nghĩa họ $(r_1,r_2,p_1,p_2)$-nhạy cảm trên không gian metric | URL Spark ở U1 (đã kiểm) |
| Thư viện FAISS, `IndexLSH` | mã hóa mỗi véc-tơ thành mã nhị phân `nbits` bit, so bằng khoảng cách Hamming; dùng phép quay ngẫu nhiên thay chiếu ngẫu nhiên, tài liệu ghi "not vanilla-LSH" | `https://github.com/facebookresearch/faiss/wiki/Faiss-indexes` (đã kiểm) |
| Đối sánh hồ sơ khách hàng của hai công ty (mô tả của giáo trình) | ba "hàm băm" là trùng tên, trùng địa chỉ, trùng số điện thoại; cài bằng sắp xếp ba lần; cặp cùng thùng được chấm điểm tối đa 300 | MMDS §3.8.2–3.8.3, tr.115–117 (Tình huống 06.1) |
| Đối sánh vân tay (mô tả của giáo trình) | họ hàm ba ô lưới; OR 1024 hàm, hoặc AND hai nhóm OR 1024 | MMDS §3.8.4–3.8.5, tr.117–120 (Tình huống 06.2) |

Không viết "FAISS nhanh hơn", không số liệu hiệu năng; FAISS chỉ minh họa "chữ ký bit so bằng Hamming" của Mục 5.2. Không dùng `approxNearestNeighbors` của Spark (truy vấn hàng xóm gần thuộc Bài 07).

## 3. Thuật toán (bước 5–9)

Quy ước chung: tên hàm con trong mã giả viết HOA-NỐI-GẠCH; hàm Python cùng tên không dấu, chữ thường, gạch dưới (GC29, NT-DSFA-16 e). Mỗi listing ≤ 20 dòng (NT-DSFA-14 "Mật độ trang listing"). Mô hình chi phí: Định nghĩa 01.13 (thao tác cơ bản: đọc một ô chữ ký, một phép băm khóa $r$ số, một lần chèn hay tra bảng băm $O(r)$ kỳ vọng, một lần phát cặp; tính một $\mathrm{SIM}$ gốc tốn $T$ theo Bổ đề 01.14). Mã giả dùng khối `algorithm` với ```` ```text ```` như Bài 05 (GC-DSFA-9).

### 3.1 Thuật toán chính bài toán 1: phân dải chữ ký và xác minh (vòng đầy đủ, mạch 2, Mục 2)

- **Vai:** chính. **Nguồn:** MMDS §3.4.1 tr.92–93 (Ví dụ 3.11, Hình 3.7), §3.4.2 tr.93–95, §3.4.3 tr.95–96; SL-MMDS tr.45–46 (CS246a tr.39–40 tương đương; chọn MMDS).
- **Ví dụ dẫn ý tưởng (Ví dụ 06.3 mới = Ví dụ 06.2 cũ, MMDS Ví dụ 3.11):** năm cột, dải đầu ba hàng: $(1,3,0)$, $(0,2,1)$, $(0,1,3)$, $(0,2,1)$, $(2,2,1)$; chỉ cột 2 và 4 trùng cả bộ ba, nên chỉ cặp $(2,4)$ chung thùng của dải 1 [tính lại ✓ từ Hình 3.7: hàng 10002, 32122, 01311]. Hình H2.
- **Ý tưởng (bước 5):** cắt $n$ hàng chữ ký thành $b$ dải $r$ hàng; trong mỗi dải, băm bộ $r$ số của mỗi cột vào một bảng băm riêng; cặp chung thùng ở ít nhất một dải là ứng viên; chỉ ứng viên được tính Jaccard gốc. Tương tự chỉ mục băm theo khóa (Định nghĩa 01.8, ví dụ chỉ mục theo số điện thoại của Ví dụ 01.5), khác ở chỗ khóa là một khúc chữ ký và có $b$ chỉ mục độc lập, một cặp chỉ cần trùng ở một chỉ mục.
- **Định nghĩa (Định nghĩa 06.5 mới = Định nghĩa 06.3 cũ):** dải $j$ gồm hàng $(j-1)r+1..jr$; bộ của cột $c$ ở dải $j$ là $z_{j,c}$; khóa dải $(j,z_{j,c})$ (giữ $j$ trong khóa: mỗi dải một bảng, MMDS tr.92 "a separate bucket array for each band"); $\mathcal C=\{(c,c'):c<c',\ \exists j,\ z_{j,c}=z_{j,c'}\}$.
- **Mã giả (bước 6; Thuật toán 06.6 mới = Thuật toán 06.4 cũ; hai listing, mỗi listing ≤ 12 dòng):**
  - `PHÂN-DẢI-VÀ-XÁC-MINH(SIG, S_1..S_C, b, r, t)`: với $j=1..b$: `LẬP-THÙNG(SIG, j, r)`; `PHÁT-CẶP` cho mọi thùng có ít nhất hai cột, chèn vào tập $\mathcal C$ (khử lặp); `XÁC-MINH(𝒞, S, t)`; trả $\widehat R$.
  - `KHÓA-DẢI(SIG, j, c, r)` trả $(j,z_{j,c})$; `LẬP-THÙNG(SIG, j, r)`: bảng băm từ khóa đến danh sách cột; `PHÁT-CẶP(B, 𝒞)`: với mỗi danh sách $L$ có $\lvert L\rvert\ge2$, mọi cặp $c<c'$ trong $L$, chèn vào $\mathcal C$; `XÁC-MINH(𝒞, S, t)`: với mỗi cặp, tính $\mathrm{SIM}$ gốc (Bổ đề 01.14), giữ nếu $\ge t$.
  - Nhãn bước dùng chung giữa mã giả, bảng vết và chứng minh (GC29): **[lập khóa] [chèn thùng] [phát cặp] [khử lặp] [xác minh]**.
- **Chạy tay (ngay sau mã giả; Ví dụ 06.4 mới, thay Ví dụ 06.3 cũ hai hàng $b=2$, $r=1$):** bốn tập đặc trưng, chữ ký bốn hàng $(1,3,0,1)$, $(0,2,0,0)$, $(0,3,0,0)$, $(3,0,1,0)$, $b=2$, $r=2$, $t=1/2$. Bảng một hàng mỗi lần chèn:

  | Dải | Cột | Bộ | Thùng sau lần chèn |
  |---|---|---|---|
  | 1 | 1 | $(1,0)$ | $(1,0)\!:\{1\}$ |
  | 1 | 2 | $(3,2)$ | thêm $(3,2)\!:\{2\}$ |
  | 1 | 3 | $(0,0)$ | thêm $(0,0)\!:\{3\}$ |
  | 1 | 4 | $(1,0)$ | $(1,0)\!:\{1,4\}$ |
  | 2 | 1–4 | $(0,3)$, $(3,0)$, $(0,1)$, $(0,0)$ | bốn thùng một cột |

  Phát cặp: chỉ $(1,4)$ ở dải 1; $Q=1$, $K=1$; xác minh $\mathrm{SIM}(S_1,S_4)=2/3\ge1/2$; $\widehat R=\{(1,4)\}=R_{1/2}$; 8 lần chèn, 1 phép tính Jaccard thay cho 6 [tính lại ✓]. Đối chiếu $b=4$, $r=1$ (Bài tập 06.1): $Q=8$, $K=4$ ($\{(1,3),(1,4),(2,4),(3,4)\}$), cùng $\widehat R$ [tính lại ✓].
- **Cài đặt (bước 7):** ghi chú: `khoa_dai`, `lap_thung`, `phat_cap`, `xac_minh`, `phan_dai_va_xac_minh` (≈ 30 dòng, gập; `dict` từ `tuple` sang `list`, `set` cho $\mathcal C$); deck: điểm cần chú ý (khóa phải là bộ đầy đủ chứ không chỉ mã băm của bộ: hai bộ khác nhau cùng mã băm phải tách thùng — phản ví dụ va chạm ô của bản cũ; giữ $j$ trong khóa; cặp sắp $c<c'$ trước khi chèn).
- **Đánh giá (bước 8):**
  - **Mệnh đề 06.7 mới (Tính đúng; = Mệnh đề 06.5 cũ):** khi dừng, $\mathcal C$ đúng bằng tập của Định nghĩa 06.5 và $\widehat R=\mathcal C\cap R_t$; $\widehat R=R_t$ khi và chỉ khi $R_t\subseteq\mathcal C$ (Mệnh đề 01.16). Chứng minh bằng bất biến theo dải: sau dải $j$, $\mathcal C$ là tập cặp trùng ở ít nhất một trong $j$ dải đầu. Nhãn **Khởi tạo. Duy trì. Kết thúc.** Giữ hai phản ví dụ cũ quan trọng trong câu hỏi tự kiểm tra (bỏ $j$ khỏi khóa: hai cột trùng bộ ở hai dải khác nhau thành ứng viên sai; khóa chỉ là mã băm: va chạm); phản ví dụ tập rỗng chuyển vào giả thiết "không rỗng" (GC28).
  - **Định lý 06.8 mới (Xác suất thành ứng viên; = Định lý 06.7 cũ):** $\Pr[(c,c')\in\mathcal C]=P_{b,r}(s)=1-(1-s^r)^b$ khi $n=br$ hàng là MinHash độc lập (hoán vị đều, độc lập; MMDS tr.93–94). Chứng minh ba nhãn **Một dải.** (Mệnh đề 06.4) **Mọi dải.** (độc lập) **Biến cố bù.** Phạm vi: xác suất lấy theo cách chọn hàm, cặp cố định (sửa B 3.6.1 "for every f" của review-log cũ); họ hàm băm affine của Mệnh đề 05.27 [B05 mới] chỉ cho xấp xỉ (đoạn "Trong thực hành" cũ của 2.3 thành một câu trong Nhận xét 06.11).
  - **Hệ quả 06.9 mới (Xác suất bỏ sót; = Hệ quả 06.8 cũ):** $(1-s^r)^b$.
  - **Ví dụ 06.5 mới (= Ví dụ 06.4 cũ, MMDS Ví dụ 3.12, tr.94–95):** $s=0{,}8$, $(b,r)=(20,5)$: $0{,}8^5=0{,}32768$; $1-0{,}32768=0{,}67232$; $0{,}67232^{20}\approx0{,}000356058$; $P\approx0{,}999643942$; khoảng một trong $2\,800$ cặp $s=0{,}8$ bị bỏ sót [tính lại ✓: $1/0{,}000356058\approx2\,808$; sách ghi "roughly one in 3000"].
  - **Mệnh đề 06.10 mới (Chi phí; gộp Mệnh đề 06.11 và Nhận xét 06.12 cũ):** lập khóa và chèn $bC$ lần, mỗi lần $O(r)$ kỳ vọng: $O(nC)$; phát cặp $Q=\sum_{\text{thùng}}\binom{u}{2}$ lần; khử lặp còn $K=\lvert\mathcal C\rvert\le Q$; xác minh $K$ lần, mỗi lần $T$. Tổng kỳ vọng $O(nC+Q+KT)$. Xấu nhất: mọi cột trùng mọi dải, $Q=b\binom C2$, $K=\binom C2$ (không tốt hơn xét mọi cặp). Bộ nhớ $O(C)$ mỗi bảng nếu xử lý từng dải, cộng $O(K)$ cho $\mathcal C$.
  - **Ví dụ 06.6 mới (= Ví dụ 06.6 cũ, số mới):** bốn tập đặc trưng, $b=2$, $r=2$: 8 lần chèn, $Q=1$, $K=1$, 1 phép Jaccard [tính lại ✓].
  - **Nhận xét 06.11 mới (Trong thực hành; Mục 2):** khóa dải trong bảng băm thật là mã băm của bộ, va chạm phải giải bằng so bộ đầy đủ; datasketch trả ứng viên và yêu cầu xác minh (U1); Spark `numHashTables` chỉ có OR, mỗi bảng một hàm (U1); họ affine mod $p$ của Bài 05 không cho hoán vị đều nên $P_{b,r}$ chỉ là xấp xỉ. Thay ba đoạn in đậm "Trong thực hành" cũ của Mục 2.
  - **Giới hạn có số mở mạch 3:** cấu hình cố định $(20,5)$: $s_{1/2}=0{,}5087$; nếu ngưỡng là $t=0{,}8$, cặp $s=0{,}6$ thành ứng viên với xác suất $0{,}8019$; nếu $t=0{,}3$, cặp $s=0{,}3$ bị bỏ sót với xác suất $1-0{,}0475=0{,}9525$ [tính lại ✓]. Câu kết mục chỉ nêu số, không điều hướng.

### 3.2 Cải tiến bài toán 1: chọn số dải và số hàng theo ngưỡng (vòng rút gọn, mạch 3, Mục 3)

- **Vai:** cải tiến. **Nguồn:** MMDS §3.4.2 tr.94 (xấp xỉ $(1/b)^{1/r}$, ví dụ $b=16$, $r=4$), Hình 3.9 tr.95, §3.4.3 bước 4 tr.95 (chọn thấp hơn $t$ nếu ưu tiên tránh bỏ sót); SL-MMDS tr.54–56; datasketch (U1) cho tiêu chí diện tích có trọng số.
- **Ví dụ dẫn (Ví dụ 06.7 mới = Ví dụ 06.5 cũ, mở rộng):** cùng $n=100$: $(20,5)$ cho $P(0{,}3)=0{,}047494$, $P(0{,}5)=0{,}470051$, $P(0{,}8)=0{,}999644$; $(10,10)$ cho $0{,}000059$, $0{,}009723$, $0{,}678860$ [tính lại ✓]. Hình H5 (hai đường S, đánh dấu $s_{1/2}$). Bảng Hình 3.9 của MMDS ($s=0{,}2..0{,}8$: $0{,}006$; $0{,}047$; $0{,}186$; $0{,}470$; $0{,}802$; $0{,}975$; $0{,}9996$) khớp [tính lại ✓].
- **Kết quả (Mệnh đề 06.12 mới = Mệnh đề 06.9 cũ, thêm tính tăng):** $P_{b,r}$ tăng ngặt trên $[0,1]$, $P(0)=0$, $P(1)=1$; nghiệm duy nhất của $P=1/2$ là $s_{1/2}=(1-2^{-1/b})^{1/r}$; xấp xỉ của sách $(1/b)^{1/r}$ lớn hơn $s_{1/2}$ (vì $1-2^{-1/b}<1/b$ khi $b\ge1$). Số: $(20,5)$: $s_{1/2}=0{,}508695962$, $(1/20)^{1/5}=0{,}549280272$, $P(0{,}5493)=0{,}641514078$; $(16,4)$: $0{,}4538$ so với $0{,}5$ [tính lại ✓]. Chứng minh: $s\mapsto s^r$ và $q\mapsto1-(1-q)^b$ tăng ngặt trên $[0,1]$ nên hợp tăng ngặt; giải $P=1/2$ trực tiếp; so sánh với xấp xỉ: $(1+1/b)^b\ge2$ (bất đẳng thức Bernoulli) cho $2^{-1/b}\ge b/(b+1)>1-1/b$, tức $1-2^{-1/b}<1/b$, rồi lấy căn bậc $r$ (hàm tăng). Giữ ba đại lượng ngưỡng ($t$, $s_{1/2}$, $(1/b)^{1/r}$) tách nhau (review-log cũ: "không trộn điểm bất động").
- **Mã giả (Thuật toán 06.13 mới; ≈ 8 dòng):** `CHỌN-SỐ-DẢI(n, t)`: với mỗi ước $r$ của $n$: $b\leftarrow n/r$; $u\leftarrow$ `NGƯỠNG-MỘT-NỬA(b, r)`; giữ $(b,r)$ có $\lvert u-t\rvert$ nhỏ nhất; trả $(b,r)$. `NGƯỠNG-MỘT-NỬA(b, r)` trả $(1-2^{-1/b})^{1/r}$. Nhãn **[duyệt ước] [tính ngưỡng] [giữ cấu hình gần nhất]**. Biến thể của sách (ưu tiên tránh bỏ sót: chỉ xét $u\le t$) ghi một câu.
- **Chạy tay (Ví dụ 06.8 mới):** $n=12$ (số hàng của MMDS Hình 3.7), $t=0{,}5$; sáu hàng:

  | $r$ | $b$ | $s_{1/2}$ | $(1/b)^{1/r}$ | $\lvert s_{1/2}-t\rvert$ |
  |---|---|---|---|---|
  | 1 | 12 | 0,0561 | 0,0833 | 0,4439 |
  | 2 | 6 | 0,3303 | 0,4082 | 0,1697 |
  | 3 | 4 | 0,5419 | 0,6300 | 0,0419 |
  | 4 | 3 | 0,6739 | 0,7598 | 0,1739 |
  | 6 | 2 | 0,8149 | 0,8909 | 0,3149 |
  | 12 | 1 | 0,9439 | 1,0000 | 0,4439 |

  Chọn $(b,r)=(4,3)$; với cấu hình này $P(0{,}3)=0{,}1037$, $P(0{,}8)=0{,}9433$ [tính lại ✓]. Theo xấp xỉ của sách, cấu hình gần $0{,}5$ nhất là $(6,2)$ ($0{,}4082$): hai tiêu chí chọn khác nhau trên cùng dữ kiện — dùng làm câu hỏi NT33 của mạch 3 và câu hỏi tự kiểm tra Mục 3.
- **Cài đặt:** `nguong_mot_nua`, `chon_so_dai`, `duong_xac_suat` (≈ 15 dòng, gập).
- **Đánh giá (chi phí kỳ vọng; Mệnh đề 06.14 mới = Mệnh đề 06.13 cũ):** $\mathbb E[K]=\sum_{c<c'}P_{b,r}(s_{cc'})$, $\mathbb E[Q]=b\sum_{c<c'}s_{cc'}^{\,r}$ (tuyến tính kỳ vọng; chứng minh hai dòng). **Ví dụ 06.9 mới:** bốn tập đặc trưng: $(b,r)=(2,2)$ cho $\mathbb E[K]=14\,265\,439/12\,960\,000\approx1{,}1007$, $\mathbb E[Q]=2\,369/1\,800\approx1{,}3161$; $(4,1)$ cho $\mathbb E[K]\approx3{,}0641$, $\mathbb E[Q]=29/5=5{,}8$; so với giá trị thực của vết: $K=1$, $Q=1$ và $K=4$, $Q=8$ [tính lại ✓]. Kho một triệu tài liệu (giữ đoạn chặn của bản cũ, quyết định A3 trong review-log cũ): nếu ngoài $N$ cặp gần, mọi cặp có $s\le0{,}1$ thì với $(20,5)$, $P(0{,}1)=1-(1-10^{-5})^{20}\approx1{,}9998\cdot10^{-4}$ và số ứng viên giả kỳ vọng $\le499\,999\,500\,000\cdot1{,}9998\cdot10^{-4}\approx10^8$, tức $\approx100$ giây xác minh ở một micro giây mỗi cặp so với $5{,}79$ ngày [tính lại ✓: $9{,}999\cdot10^7$]. Giả thiết ghi rõ (phân phối $s$ của kho là giả định, không đo).
- **Nhận xét 06.15 mới (Trong thực hành; Mục 3):** datasketch chọn $(b,r)$ bằng diện tích có trọng số (U1); NearDup chọn $r=20$, $b=450$ cho ngưỡng $0{,}8$ (theo ký hiệu ghi chú; $P(0{,}8)\approx0{,}9946$, $s_{1/2}\approx0{,}723$) [tính lại ✓]; bước lọc theo $\widehat s$ trước khi xác minh (MMDS §3.4.3 bước 6, tr.95) rẻ hơn ($n$ phép so mỗi cặp) nhưng thêm bỏ sót, vì $\widehat s<t$ có thể xảy ra với $s\ge t$ (sửa xuất xứ MF07 của review-log cũ: ghi chú dùng biến thể bỏ bước 6, xác minh trên tập gốc). Thay Nhận xét 06.6, 06.10 cũ và hai đoạn in đậm.
- **Giới hạn có số mở mạch 4:** mọi kết quả của Mục 2–3 dựa trên $\Pr[\text{trùng một hàng}]=s$ của MinHash; hai véc-tơ của Ví dụ 06.2 không có chữ ký MinHash phản ánh góc $38{,}05^\circ$.

### 3.3 Thuật toán chính bài toán 2: tạo ứng viên theo họ nhạy cảm (vòng đầy đủ, mạch 4, Mục 4)

- **Vai:** chính. **Nguồn:** MMDS §3.5.1–3.5.4, §3.5.6 tr.97–101 (độ đo), §3.6 tr.103–108 (họ, phép ghép, Ví dụ 3.18–3.21); CS246b tr.19–20, 25–27 (tương đương; chọn MMDS).
- **Tính chất của bài toán (bước 4; Mục 4.1–4.2, đầu mục thuật toán chính):**
  - Định nghĩa 06.16 (Chuẩn $L_q$, $q\ge1$, và $L_\infty$; khoảng cách Euclid là $L_2$; tách từ Định nghĩa 06.14 cũ). Ví dụ 06.10 (= Ví dụ 06.7 cũ, MMDS Ví dụ 3.13, tr.98): $(2,7)$, $(6,4)$: $L_2=5$, $L_1=7$, $L_\infty=4$ [tính lại ✓]. Phản ví dụ $q=1/2$ (tam giác sai; review-log cũ "B 3.5.2 any constant r") giữ một câu.
  - Mệnh đề 06.17 (Khoảng cách Jaccard $d_J=1-\mathrm{SIM}$ là độ đo và $d_J(S,T)=\Pr[h(S)\ne h(T)]$; = Mệnh đề 06.15 cũ; chứng minh tam giác bằng chặn hợp trên biến cố MinHash, dẫn Định lý 05.16 [B05 mới]).
  - Định nghĩa 06.18 (Khoảng cách góc, radian, trên véc-tơ khác 0, là độ đo trên hướng; gộp Định nghĩa 06.16 và Nhận xét 06.17 cũ: $1-\cos\theta$ không phải góc; $x$ và $2x$ góc 0). Ví dụ 06.11 (= Ví dụ 06.8 cũ, MMDS Ví dụ 3.14, tr.99): $(1,2,-1)$, $(2,1,1)$: tích $3$, hai chuẩn $\sqrt6$, $\cos\theta=1/2$, $\theta=\pi/3=60^\circ$ [tính lại ✓].
  - Định nghĩa 06.19 (Khoảng cách Hamming; gộp Định nghĩa 06.20, Nhận xét 06.21 cũ): $10101$, $11110$: khác ở vị trí 2, 4, 5, $d_H=3$ (MMDS Ví dụ 3.17, tr.101) [tính lại ✓].
  - Định nghĩa 06.20 (Họ $(d_1,d_2,p_1,p_2)$-nhạy cảm; = Định nghĩa 06.22 cũ; cặp cố định, hàm $h\sim\mathcal H$; miền giữa không ràng buộc). Hệ quả 06.21 (Họ MinHash là $(d_1,d_2,1-d_1,1-d_2)$-nhạy cảm, $0\le d_1<d_2\le1$; = Hệ quả 06.23 cũ). Ví dụ 06.12 (= Ví dụ 06.11 cũ, MMDS Ví dụ 3.18, tr.105): $(0{,}3;\,0{,}6;\,0{,}7;\,0{,}4)$. Nhận xét 06.24 cũ ("bộ tham số là cận, không là xác suất của từng cặp") thành một câu sau Hệ quả.
- **Định nghĩa (Định nghĩa 06.22 mới = Định nghĩa 06.25 cũ):** phép ghép đồng thời bậc $r$ (AND-construction): $f=(f_1,\dots,f_r)$ nhận cặp khi mọi $f_i$ trùng; phép ghép ít nhất một bậc $b$ (OR-construction): nhận khi ít nhất một $f_i$ trùng; các $f_i$ rút độc lập từ họ.
- **Ý tưởng (bước 5):** ghép đồng thời hạ mọi xác suất, kéo $p_2$ về gần 0; ghép ít nhất một nâng mọi xác suất, kéo $p_1$ về gần 1; ghép đồng thời $r$ rồi ít nhất một $b$ là đúng cách phân dải của Mục 2 với một họ bất kỳ thay cho MinHash. Tương tự Thuật toán 06.6, khác ở chỗ khóa dải lấy từ $r$ hàm rút từ họ và bước xác minh dùng $d\le d_1$.
- **Mã giả (bước 6; Thuật toán 06.23 mới, ≈ 12 dòng):** `TẠO-ỨNG-VIÊN-THEO-HỌ(x_1..x_C, 𝓗, b, r, d, d_1)`: với $j=1..b$, $i=1..r$: $f_{j,i}\leftarrow$ `RÚT-HÀM(𝓗)` (độc lập); với mỗi $j$: `LẬP-THÙNG` với khóa `KHÓA-HỌ(x_c, j)` $=(j,f_{j,1}(x_c),\dots,f_{j,r}(x_c))$; `PHÁT-CẶP`; rồi `XÁC-MINH` với điều kiện $d(x_c,x_{c'})\le d_1$. Hai hàm con mới, ba hàm con dùng lại của Thuật toán 06.6. Nhãn **[rút hàm] [lập khóa] [chèn thùng] [phát cặp] [khử lặp] [xác minh]**. Thứ tự ngược (ít nhất một rồi đồng thời) không cài được bằng thùng vì quan hệ "trùng ở ít nhất một hàm" không bắc cầu (review-log cũ "OR như equality"); cài bằng giao các tập ứng viên (dùng ở Tình huống 06.2): một câu sau mã giả.
- **Chạy tay (ngay sau mã giả; Ví dụ 06.13 mới = Ví dụ 06.12 cũ, MMDS Ví dụ 3.19–3.20, tr.106–108, thêm phần quyết định):** mười sáu hàm chia bốn nhóm bốn hàm.
  - Quyết định trên hai cặp (ma trận trùng $4\times4$, hàng là nhóm): cặp A có nhóm 1 trùng cả bốn, nhóm 2 không trùng hàm nào → ghép đồng thời 4 rồi ít nhất một 4 **nhận**, ghép ít nhất một 4 rồi đồng thời 4 **loại**; cặp B mỗi nhóm trùng đúng hai hàm → thứ nhất **loại**, thứ hai **nhận** [tính lại ✓].
  - Xác suất (bảng một hàng mỗi bước): $p=0{,}8$: $p^4=0{,}4096$; $1-(1-0{,}4096)^4=0{,}8785$; ngược thứ tự: $1-0{,}2^4=0{,}9984$; $0{,}9984^4=0{,}9936$. $p=0{,}4$: $0{,}0256$; $0{,}0985$; $0{,}8704$; $0{,}5740$ [tính lại ✓; khớp Hình 3.11, 3.12]. Họ MinHash $(0{,}2;0{,}6;0{,}8;0{,}4)$ thành $(0{,}2;0{,}6;0{,}8785;0{,}0985)$ hoặc $(0{,}2;0{,}6;0{,}9936;0{,}5740)$.
- **Cài đặt (bước 7):** `rut_ham`, `khoa_ho`, `tao_ung_vien_theo_ho` (dùng lại `lap_thung`, `phat_cap`, `xac_minh`), `ghep_dong_thoi`, `ghep_it_nhat_mot` (≈ 25 dòng, gập); deck: điểm cần chú ý (mỗi dải một bộ $r$ hàm riêng; rút hàm một lần, dùng chung cho mọi điểm; hàm của họ là đối tượng có tham số, ví dụ hoán vị hay pháp tuyến).
- **Đánh giá (bước 8):**
  - **Mệnh đề 06.24 mới (Bộ tham số sau phép ghép; = Mệnh đề 06.26 cũ):** đồng thời $r$: $(d_1,d_2,p_1^r,p_2^r)$; ít nhất một $b$: $(d_1,d_2,1-(1-p_1)^b,1-(1-p_2)^b)$. Chứng minh: độc lập cho tích; hai ánh xạ tăng nên cận đi qua (review-log cũ: "gọi cận gần/xa sau ghép, dùng tính đơn điệu"). Nhãn **Ghép đồng thời.** **Ghép ít nhất một.**
  - **Nhận xét 06.25 mới (Phân dải là trường hợp riêng, chi phí, ghép tầng; = Nhận xét 06.27 cũ, thêm):** Thuật toán 06.6 là Thuật toán 06.23 với họ MinHash, và Định lý 06.8 là Mệnh đề 06.24 với $p=s$. Chi phí: $rb$ lần tính hàm cho mỗi điểm, cộng $O(Q+K\,T_d)$ như Mệnh đề 06.10. Ghép tầng (MMDS Ví dụ 3.21, tr.108): áp Ví dụ 06.13 hai lần, 256 hàm, $(0{,}2;0{,}8;0{,}8;0{,}2)$ thành $(0{,}2;0{,}8;0{,}9991285;4{,}1\cdot10^{-7})$ [tính lại ✓: $4{,}09\cdot10^{-7}$; sách in $0{,}0000004$].
  - **Nhận xét 06.26 mới (Trong thực hành; Mục 4):** Spark chỉ có ghép ít nhất một (`numHashTables`), chưa có ghép đồng thời, nên không hạ được $p_2$ bằng $r$ (U1); tài liệu Spark định nghĩa họ $(r_1,r_2,p_1,p_2)$-nhạy cảm (cùng khái niệm, khác chữ). Thay đoạn in đậm cũ của Mục 3.7.
  - **Giới hạn có số mở mạch 5:** Ví dụ 06.2: hai véc-tơ có tập chỉ số khác 0 cùng là $\{1,2,3,4\}$, Jaccard $1$, $d_J=0$, trong khi góc $38{,}05^\circ$ và Euclid $6$ [tính lại ✓]: họ MinHash không phân biệt được.

### 3.4 Cải tiến bài toán 2: họ cho khoảng cách Hamming, góc và Euclid (vòng rút gọn, mạch 5, Mục 5)

Mỗi họ: ví dụ dẫn → định nghĩa → kết quả (bộ tham số, chứng minh) → thuật toán hoặc cách dùng với Thuật toán 06.23 → chi phí → giới hạn mở họ sau.

- **5.1 Họ chọn tọa độ (Hamming).** **Nguồn:** MMDS §3.7.1, tr.109. Ví dụ 06.14 (= Ví dụ 06.13 cũ): $10101$, $11110$ trùng ở vị trí 1, 3: xác suất trùng $2/5$ khi chọn vị trí đều [tính lại ✓]. Định nghĩa 06.27 (= 06.28 cũ): $f_i(x)=x_i$, $i$ đều trên $\{1..D\}$. Mệnh đề 06.28 (= 06.29 cũ): $\Pr=1-d_H/D$, họ $(d_1,d_2,1-d_1/D,1-d_2/D)$-nhạy cảm; chứng minh đếm vị trí. Chi phí $O(1)$ mỗi hàm. Giới hạn (MMDS tr.109): chỉ $D$ hàm khác nhau; các lần rút độc lập phải có hoàn lại (review-log cũ "B 3.7.1"); chỉ cho véc-tơ bit. Bỏ Nhận xét 06.30 cũ (một câu).
- **5.2 Họ siêu phẳng ngẫu nhiên và chữ ký dấu (góc).** **Nguồn:** MMDS §3.7.2–3.7.3, tr.109–111 (Hình 3.13, Ví dụ 3.22); CS246b tr.48–49 cho hình. Hình H8 (mặt phẳng chứa $x$, $y$; vết của siêu phẳng tách và không tách).
  - Định nghĩa 06.29 (= 06.31 cũ): $h_v(x)=+1$ nếu $v\cdot x\ge0$, $-1$ nếu ngược lại (quy ước dấu của 0 cố định, review-log cũ); $v$ theo phân phối đẳng hướng (ví dụ các tọa độ chuẩn độc lập).
  - Định lý 06.30 (= 06.32 cũ): $\Pr[h_v(x)=h_v(y)]=1-\theta/\pi$; họ $(d_1,d_2,1-d_1/\pi,1-d_2/\pi)$-nhạy cảm với $0\le d_1<d_2\le\pi$. Chứng minh giữ (chiếu $v$ về mặt phẳng của $x$, $y$; hướng chiếu đều; đếm góc). Nhãn **Chiếu về mặt phẳng.** **Hướng đều.** **Đếm góc.** Ý tưởng chứng minh có trang riêng trên deck.
  - Thuật toán 06.31 (= 06.33 cũ; ≈ 8 dòng): `CHỮ-KÝ-DẤU(x, v_1..v_m)` trả $(h_{v_1}(x),\dots,h_{v_m}(x))$; `ƯỚC-LƯỢNG-GÓC(σ_x, σ_y)` trả $\pi\cdot(\text{số vị trí khác})/m$. Nhãn **[tích vô hướng] [lấy dấu] [đếm vị trí khác]**.
  - **Chạy tay (Ví dụ 06.15 mới = Ví dụ 06.14 và 06.15 cũ gộp; MMDS Ví dụ 3.22, tr.111; ví dụ của mạch 5 theo NT23):** $v_1=(+1,-1,+1,+1)$, $v_2=(-1,+1,-1,+1)$, $v_3=(+1,+1,-1,-1)$. $v_1\cdot x=3-4+5+6=10$; $v_2\cdot x=2$; $v_3\cdot x=-4$: $\sigma_x=(+,+,-)$. $v_1\cdot y=4-3+2+1=4$; $v_2\cdot y=-2$; $v_3\cdot y=4$: $\sigma_y=(+,-,+)$. Khác 2 trên 3 vị trí: $\widehat\theta=2\pi/3=120^\circ$; góc thật $\arccos(40/\sqrt{2580})\approx38{,}05^\circ$ [tính lại ✓]. Diễn giải: ba bit cho ước lượng thô; độ lệch có hệ thống của pháp tuyến $\pm1$ để Tình huống 06.3.
  - Chi phí: $m$ hàm, mỗi hàm $D$ phép nhân; chữ ký $m$ bit; pháp tuyến $\pm1$ chỉ cần cộng trừ.
  - Giới hạn mở 5.3: $x$ và $2x$ góc 0 nhưng Euclid $\sqrt{86}\approx9{,}27$ [tính lại ✓].
- **5.3 Họ chiếu có dịch (Euclid).** **Nguồn:** MMDS §3.7.4, tr.111–113 (Hình 3.14); Datar, Immorlica, Indyk, Mirrokni (2004), SoCG, §3.2 cho phép dịch đều (review-log cũ, P37); CS246b tr.57–58.
  - Ví dụ 06.16 (= Ví dụ 06.16 cũ; dữ kiện MMDS Bài 3.7.5, tr.114, chỉ trục 1, $a=1$, theo quyết định cũ "không giải sẵn toàn bộ bài trước recitation"): $p_1=(1,2,3)$, $p_2=(0,2,4)$, $p_3=(4,3,2)$; thùng trên trục 1: $1$, $0$, $4$ [tính lại ✓]: $p_1$, $p_2$ cách nhau $\sqrt2$ nhưng khác thùng vì biên cố định nằm giữa → cần dịch ngẫu nhiên.
  - Định nghĩa 06.32 (= 06.34 cũ): $u$ đều trên đường tròn đơn vị, $\delta\sim U[0,a)$ độc lập, $h(x)=\lfloor(u\cdot x+\delta)/a\rfloor$. Hình H10.
  - Bổ đề 06.33 (= 06.35 cũ): với $u$ cố định, $\ell=\lvert u\cdot(x-y)\rvert$: $\Pr_\delta[h(x)=h(y)]=\max(0,1-\ell/a)$.
  - Định lý 06.34 (= 06.36 cũ): trong $\mathbb R^2$, họ là $(a/2,2a,1/2,1/3)$-nhạy cảm. Chứng minh giữ (gần: $\ell\le d\le a/2$; xa: cần $\lvert\cos\varphi\rvert<a/d\le1/2$, xác suất $1/3$; cận xa đúng với mọi $\delta$). Nhãn **Cặp gần.** **Cặp xa.** Phạm vi: $D=2$ (GC21, viết dạng điều kiện dương).
  - Mệnh đề 06.35 (Chi phí tính chữ ký của ba họ; = Mệnh đề 06.38 cũ, rút gọn): chọn tọa độ $O(1)$, siêu phẳng và chiếu $O(D)$ mỗi hàm; $C$ điểm, $m$ hàm: $O(CmD)$; lưu $mD$ số tham số.
  - Nhận xét 06.36 (Trong thực hành; Mục 5; gộp Nhận xét 06.37 cũ và đoạn in đậm): Spark `BucketedRandomProjectionLSH` dùng $\lfloor x\cdot v/r\rfloor$ không dịch (U2); FAISS `IndexLSH` mã bit so bằng Hamming, dùng phép quay thay chiếu ngẫu nhiên (U2); trục cố định (MMDS Bài 3.7.5) không có bảo đảm của Định lý 06.34.

### 3.5 Kết quả phụ (đọc thêm, GC-DSFA-15; vùng gập, không mục tiêu)

- Định nghĩa 06.37 (Khoảng cách chỉnh sửa chỉ chèn và xóa; dãy con chung dài nhất; = Định nghĩa 06.18 cũ), Mệnh đề 06.38 ($d=\lvert x\rvert+\lvert y\rvert-2L$; = Mệnh đề 06.19 cũ, chứng minh giữ), Ví dụ 06.17 (= Ví dụ 06.9 cũ, MMDS Ví dụ 3.15–3.16, tr.100): `abcde` → `acfdeg`: $d=3$, dãy con chung `acde`, $5+6-2\cdot4=3$ [tính lại ✓]. Lý do chuyển: MMDS không cho họ nhạy cảm cho độ đo này; chỉ Tình huống 06.1 (điểm phạt theo khoảng cách chỉnh sửa) và Bài tập MMDS 3.5.7 dùng tới.
- Nhận xét 06.39 (Họ chiếu trong nhiều chiều; MMDS §3.7.5, tr.113): với mọi $d_1<d_2$ và mọi số chiều, xác suất chung thùng giảm theo khoảng cách nên tồn tại họ $(d_1,d_2,p_1,p_2)$-nhạy cảm với $p_1>p_2$, không có hằng số tường minh; câu "d1 < 4d2" của sách không chép (review-log cũ "B 3.7.5"). Dẫn Datar và cộng sự (2004) ở tài liệu tham khảo, không trình bày phân phối ổn định.

## 4. Bố cục ghi chú và ánh xạ sang mạch trang chiếu

### 4.1 Đề mục `##`/`###` (GC-DSFA-2, GC-DSFA-16; ≤ 4 `###` mỗi `##`)

| Đề mục | Nội dung (bước NT-DSFA-14) | `note-topic-id` | Mạch |
|---|---|---|---|
| `#` Bài 06 — Tìm cặp tương đồng bằng băm nhạy cảm cục bộ; đoạn dẫn | câu hỏi trung tâm, năm đối tượng (mục 1), dòng liên kết deck và `exercises.md` | — | 1 |
| `## Mục tiêu học tập` | bảng M1–M6 (mục 6.1) | — | 1 |
| `## Kiến thức tiên quyết` | bảng tiên quyết (mục 6.2), kết bằng "**Câu hỏi ôn nhanh.**" | — | 1 |
| `## Bảng ký hiệu` | ≤ 14 dòng (mục 6.3) | — | 1 |
| `## 1. Hai bài toán tìm cặp gần` | đoạn mở dẫn Ví dụ 05.2 [B05 mới], hình H1 | lec-06-topic-01 | 1 |
| `### 1.1 Cặp có Jaccard cao trên chữ ký` | Định nghĩa 06.1, Ví dụ 06.1, ứng dụng U1 (bước 1–3) | | 1 |
| `### 1.2 Cặp gần theo một độ đo khoảng cách` | Định nghĩa 06.2, 06.3, Ví dụ 06.2, ứng dụng U2 (bước 1–3); câu hỏi tự kiểm tra Mục 1 | lec-06-topic-02 | 1 |
| `## 2. Tìm cặp có Jaccard cao: phân dải chữ ký` | | lec-06-topic-03 | 2 |
| `### 2.1 Trùng cả một dải` | Mệnh đề 06.4 (bước 4), Ví dụ 06.3 (năm cột), Định nghĩa 06.5 | | 2 |
| `### 2.2 Thuật toán phân dải và xác minh` | ý tưởng, Thuật toán 06.6, Ví dụ 06.4 (chạy tay), khối `python fold` (bước 5–7) | lec-06-topic-04 | 2 |
| `### 2.3 Tính đúng và xác suất thành ứng viên` | Mệnh đề 06.7, Định lý 06.8, Hệ quả 06.9, Ví dụ 06.5 (bước 8) | lec-06-topic-05 | 2 |
| `### 2.4 Chi phí` | Mệnh đề 06.10, Ví dụ 06.6, Nhận xét 06.11 (Trong thực hành); Bài tập 06.1, 06.2; câu hỏi tự kiểm tra Mục 2 | lec-06-topic-06 | 2 |
| `## 3. Chọn số dải và số hàng theo ngưỡng` | | lec-06-topic-07 | 3 |
| `### 3.1 Đường xác suất và ngưỡng một nửa` | Ví dụ 06.7, Mệnh đề 06.12 | | 3 |
| `### 3.2 Thuật toán chọn số dải` | Thuật toán 06.13, Ví dụ 06.8, khối `python fold` | lec-06-topic-08 | 3 |
| `### 3.3 Số ứng viên kỳ vọng` | Mệnh đề 06.14, Ví dụ 06.9, Nhận xét 06.15 (Trong thực hành); Bài tập 06.3, 06.4; câu hỏi tự kiểm tra Mục 3 | lec-06-topic-09 | 3 |
| `## 4. Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép` | | lec-06-topic-10 | 4 |
| `### 4.1 Bốn độ đo khoảng cách` | Định nghĩa 06.16, Ví dụ 06.10, Mệnh đề 06.17, Định nghĩa 06.18, Ví dụ 06.11, Định nghĩa 06.19 (bước 4) | | 4 |
| `### 4.2 Họ nhạy cảm` | Định nghĩa 06.20, Hệ quả 06.21, một câu về họ MinHash với ngưỡng $0{,}3$/$0{,}6$ sau Hệ quả 06.21 (bước 4) | lec-06-topic-11 | 4 |
| `### 4.3 Ghép đồng thời rồi ghép ít nhất một` | Định nghĩa 06.22, ý tưởng, Thuật toán 06.23, Ví dụ 06.12 (chạy tay TẠO-ỨNG-VIÊN-THEO-HỌ: bốn véc-tơ bit $10101$, $11110$, $10100$, $00101$, $d_1=1$, $b=r=2$, tọa độ rút $(1,3)$, $(2,5)$; $Q=K=4$, $\widehat R=\{(1,3),(1,4)\}$), **Tính đúng.** và chứng minh, Ví dụ 06.13, ba khối `python fold` (bước 5–8) | lec-06-topic-12 | 4 |
| `### 4.4 Bộ tham số sau phép ghép` | Mệnh đề 06.24, Nhận xét 06.25, Nhận xét 06.26 (Trong thực hành); Bài tập 06.5, 06.6; câu hỏi tự kiểm tra Mục 4 (bước 8) | lec-06-topic-13 | 4 |
| `## 5. Họ hàm băm cho khoảng cách Hamming, góc và Euclid` | | lec-06-topic-14 | 5 |
| `### 5.1 Họ chọn tọa độ` | Ví dụ 06.14, Định nghĩa 06.27, Mệnh đề 06.28 | | 5 |
| `### 5.2 Siêu phẳng ngẫu nhiên và chữ ký dấu` | Định nghĩa 06.29, Định lý 06.30, Thuật toán 06.31, Ví dụ 06.15, khối `python fold` | lec-06-topic-15 | 5 |
| `### 5.3 Chiếu có dịch ngẫu nhiên` | Ví dụ 06.16, Định nghĩa 06.32, Bổ đề 06.33, Định lý 06.34, Mệnh đề 06.35, Nhận xét 06.36 (Trong thực hành); Bài tập 06.7–06.10; câu hỏi tự kiểm tra Mục 5 | lec-06-topic-16 | 5 |
| `<!-- note-collapsed -->` `## Đọc thêm: khoảng cách chỉnh sửa và họ chiếu nhiều chiều` | Định nghĩa 06.37, Mệnh đề 06.38, Ví dụ 06.17, Nhận xét 06.39 | lec-06-topic-17 | — |
| `## Tình huống áp dụng và ứng dụng` | Tình huống 06.1, 06.2, 06.3 (mục 9.1) | lec-06-topic-18 | 6 |
| `## Tóm tắt chương` | 6–8 gạch đầu dòng có công thức và số hiệu, "**Câu hỏi ôn cuối chương.**" (GC-DSFA-14) | lec-06-topic-19 | 6 |
| `## Bài tập củng cố` | một dòng trỏ `exercises.md` | — | R |
| `## Tài liệu tham khảo` | MMDS Chương 3 (ghi công `http://www.mmds.org`), SL-MMDS, CS246a, CS246b, Datar và cộng sự 2004, Lee và cộng sự 2022, tài liệu datasketch, Spark MLlib (URL, truy cập 2026-12-23), Blum–Hopcroft–Kannan 2020 §2.5, dòng gói mã; bỏ FAISS và CLRS §2.1 (thân bài không dẫn) | — | 6 |

`note-topic-id` đánh lại 01–19 (bản cũ 01–19 với nghĩa khác; không trang nào ngoài Bài 06 dẫn id này — người soạn `grep` lại trước khi đổi). Mục 1 không có bài tập cuối mục (mục giới thiệu hai bài toán); câu hỏi tự kiểm tra Mục 1 có một bài tính (Bài tập 06.1 cũ câu (b): $C=10^5$ cho $4\,999\,950\,000$ cặp, khoảng $5\,000$ giây [tính lại ✓]). Bỏ "Ứng dụng trong các bài sau" (điều hướng, GC-DSFA-16). Câu nối "truy vấn băm bằng cùng các hàm" mà Bài 07 dẫn nay nằm ở Tình huống 06.2 (truy vấn vân tay một–nhiều, MMDS §3.8.5), mục 7.3.

### 4.2 Đánh số kết quả dự kiến (GC19: một bộ đếm chung cho định nghĩa, mệnh đề, bổ đề, định lý, hệ quả, thuật toán, nhận xét; bộ đếm riêng cho Ví dụ, Bài tập, Tình huống)

- Mục 1: Định nghĩa 06.1 (bài toán 1, bộ tạo ứng viên), 06.2 (độ đo khoảng cách), 06.3 (bài toán 2); Ví dụ 06.1, 06.2.
- Mục 2: Mệnh đề 06.4 (trùng cả một dải), Định nghĩa 06.5 (dải, khóa dải, $\mathcal C$), Thuật toán 06.6 (`PHÂN-DẢI-VÀ-XÁC-MINH`), Mệnh đề 06.7 (tính đúng), Định lý 06.8 ($P_{b,r}$), Hệ quả 06.9 (bỏ sót), Mệnh đề 06.10 (chi phí), Nhận xét 06.11 (Trong thực hành); Ví dụ 06.3–06.6; Bài tập 06.1, 06.2.
- Mục 3: Mệnh đề 06.12 (tăng, $s_{1/2}$, xấp xỉ), Thuật toán 06.13 (`CHỌN-SỐ-DẢI`), Mệnh đề 06.14 ($\mathbb E[K]$, $\mathbb E[Q]$), Nhận xét 06.15 (Trong thực hành); Ví dụ 06.7–06.9; Bài tập 06.3, 06.4.
- Mục 4: Định nghĩa 06.16 ($L_q$), Mệnh đề 06.17 (Jaccard là độ đo), Định nghĩa 06.18 (góc), 06.19 (Hamming), 06.20 (họ nhạy cảm), Hệ quả 06.21 (họ MinHash), Định nghĩa 06.22 (hai phép ghép), Thuật toán 06.23 (`TẠO-ỨNG-VIÊN-THEO-HỌ`), Mệnh đề 06.24, Nhận xét 06.25, 06.26 (Trong thực hành); Ví dụ 06.10–06.13; Bài tập 06.5, 06.6.
- Mục 5: Định nghĩa 06.27 (chọn tọa độ), Mệnh đề 06.28, Định nghĩa 06.29 (hàm dấu), Định lý 06.30 ($1-\theta/\pi$), Thuật toán 06.31 (`CHỮ-KÝ-DẤU`, `ƯỚC-LƯỢNG-GÓC`), Định nghĩa 06.32 (chiếu có dịch), Bổ đề 06.33, Định lý 06.34, Mệnh đề 06.35 (chi phí ba họ), Nhận xét 06.36 (Trong thực hành); Ví dụ 06.14–06.16; Bài tập 06.7–06.10.
- Đọc thêm: Định nghĩa 06.37, Mệnh đề 06.38, Nhận xét 06.39; Ví dụ 06.17.
- Tình huống 06.1–06.3 (bộ đếm riêng, GC-DSFA-11). `exercises.md`: Bài tập 06.11–06.31 (mục 11.2).
- Người soạn có thể đổi số nếu giữ đúng bộ đếm, rồi cập nhật bảng 7.3 (số cũ → mới cho Bài 07–09).

### 4.3 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch", NT-DSFA-16 a–d)

Mạch 1 giới thiệu hai bài toán (bước 1–3, khung NT11); mỗi bài toán một mạch "bài toán + thuật toán chính" và một mạch cải tiến; mạch cuối "Tổng kết"; recitation sau Tổng kết. Sáu mạch (NT-DSFA-16 d: ≤ 8; `CLAUDE.md` 5–7). Số trang dự kiến; storyboard chốt.

| Mạch | Tiêu đề mạch (danh từ, khác trang nội dung đầu) | Mục ghi chú | Nội dung chính (bước) | "Câu hỏi:" NT33 (đáp trên mặt trang) | Hình (mục 13) | Trang | Phút |
|---|---|---|---|---|---|---|---|
| 1 | (không trang tiêu đề mạch) | mở đầu, 1.1–1.2 | bìa, tiên quyết và quy ước, mục tiêu, nội dung, vấn đề trung tâm; kho một triệu tài liệu (Ví dụ 05.2) và hình H1; bài toán 1 trên bốn tập đặc trưng ($t=1/2$, một cặp trong sáu); ứng dụng U1; bài toán 2 trên hai véc-tơ bốn chiều (góc $38{,}05^\circ$, Euclid 6); ứng dụng U2 | trắc nghiệm: chữ ký 250 thành phần giải quyết điều gì cho kho một triệu tài liệu (bộ nhớ; số cặp; cả hai; không điều nào)? Đáp: bộ nhớ | H1 | 9 | 13 |
| 2 | Tìm cặp có Jaccard cao: phân dải chữ ký | 2 | trùng cả một dải ($0{,}32768$ so với $0{,}00243$); năm cột của Hình 3.7; dải, khóa dải; mã giả; chạy tay bốn tập $b=2$, $r=2$ (fragment); điểm cần chú ý khi cài đặt; tính đúng (bất biến); $P_{b,r}$ (ý tưởng chứng minh, trang riêng); $s=0{,}8$, $(20,5)$; chi phí $Q$, $K$; giới hạn ($t=0{,}8$ với $(20,5)$) | kết quả cụ thể: số cặp ứng viên của bốn tập với $b=2$, $r=2$ (1) và với $b=4$, $r=1$ (4) | H2, H3, H4 | 15 | 26 |
| 3 | Chọn số dải và số hàng | 3 | hai đường S cùng $n=100$; $s_{1/2}$ và xấp xỉ; mã giả `CHỌN-SỐ-DẢI`; chạy tay $n=12$, $t=0{,}5$ (fragment); $\mathbb E[K]$, $\mathbb E[Q]$; kho một triệu: $\le10^8$ ứng viên giả, $\approx100$ s; lọc theo $\widehat s$ và cái giá; giới hạn mở mạch 4 | trắc nghiệm: với $n=12$, $t=0{,}5$, tiêu chí $s_{1/2}$ chọn $(4,3)$, xấp xỉ $(1/b)^{1/r}$ chọn cấu hình nào ($(12,1)$; $(6,2)$; $(4,3)$; $(3,4)$)? Đáp: $(6,2)$ | H5 | 10 | 16 |
| 4 | Tìm cặp gần theo khoảng cách: họ nhạy cảm và phép ghép | 4 | bốn độ đo (một bảng); họ nhạy cảm, họ MinHash; hai phép ghép; mã giả `TẠO-ỨNG-VIÊN-THEO-HỌ`; chạy tay 16 hàm (fragment); Mệnh đề bộ tham số sau ghép (nhãn số hạng NT31); phân dải là trường hợp riêng; ghép tầng; giới hạn mở mạch 5 | trắc nghiệm: ghép đồng thời 4 rồi ít nhất một 4 biến $(p_1,p_2)=(0{,}8;0{,}4)$ thành (cả hai tăng; cả hai giảm; $p_1$ tăng, $p_2$ giảm; $p_1$ giảm, $p_2$ tăng)? Đáp: $0{,}8785$ và $0{,}0985$ | H6, H7 | 13 | 22 |
| 5 | Họ hàm băm cho Hamming, góc và Euclid | 5 | họ chọn tọa độ ($2/5$); siêu phẳng ngẫu nhiên, Định lý $1-\theta/\pi$ (ý tưởng chứng minh, trang riêng); mã giả chữ ký dấu; chạy tay ba pháp tuyến (fragment); chiếu có dịch: ba điểm khác thùng, bổ đề, định lý hai chiều; chi phí ba họ | kết quả cụ thể: góc ước lượng từ chữ ký $(+,+,-)$, $(+,-,+)$ ($120^\circ$) so với góc thật ($38{,}05^\circ$) | H8, H9, H10 | 15 | 26 |
| 6 | Tổng kết | tóm tắt, tình huống | bảng kết quả (`Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`); bảng thuật toán (`Thuật toán | Đầu vào | Bảo đảm | Chi phí`); vấn đề trung tâm (trả lời có điều kiện, nhắc kho một triệu: $\le10^8$ ứng viên giả dưới giả thiết $s\le0{,}1$); một trang tình huống (vân tay: $0{,}0634$ và $0{,}0150$ so với $0{,}0040$ và $0{,}0297$); câu hỏi tự kiểm tra (fragment); tài liệu tham khảo; một dòng nối Bài 07 theo `source.md` | — | H11 | 6 | 9 |
| R | Bài tập (recitation) | `exercises.md` | MMDS 3.4.1–3.4.2, 3.6.1, 3.7.2, 3.7.5(a–c), 3.8.2 (mục 11.4) | — | — | 13 | 60 |

Tổng 68 trang giảng (trần 72) + 13 trang recitation (trần 14). Phút: 13 + 26 + 16 + 22 + 26 + 9 = 112 (còn 8 phút dự phòng). Mỗi mạch nội dung có ít nhất một hình (NT29) và đúng một ví dụ tính được từng bước (NT23): mạch 2 chạy tay bốn tập đặc trưng; mạch 3 bảng $n=12$; mạch 4 mười sáu hàm; mạch 5 chữ ký dấu ba pháp tuyến. Các ví dụ khác chỉ một dòng kết quả (năm cột, $s=0{,}8$, $(2,7)$–$(6,4)$, $60^\circ$, $2/5$, ba điểm trên trục 1). Nếu storyboard vượt 72: chuyển ghép tầng 256 hàm và Ví dụ 06.9 (kỳ vọng trên bốn tập) sang ghi chú diễn giả trước khi cắt nội dung khác. Fragment chỉ ở chạy tay (mạch 2–5), mạch mở đầu và Tổng kết (NT-DSFA-16 c). Mạch 4 dài về định nghĩa: bốn độ đo gom vào một bảng `Độ đo | Công thức | Ví dụ | Miền` (một trang, trần 60 của trang so sánh), không bốn trang.

## 5. Bảng thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10; tiếng Anh trong ngoặc ở lần đầu)

Thống nhất với ghi chú Bài 01 (dương giả, âm giả, cặp ứng viên, xác minh), dàn ý Bài 05 mới (MinHash, chữ ký, ma trận chữ ký, shingle) và ghi chú Bài 07 hiện có (họ nhạy cảm, ghép đồng thời, ghép ít nhất một); `grep` 2026-12-23.

| Tiếng Việt | Tiếng Anh | Giữ tiếng Anh? | Ghi chú |
|---|---|---|---|
| băm nhạy cảm cục bộ | locality-sensitive hashing (LSH) | giữ chữ viết tắt "LSH" | viết tắt chuẩn (VP-DSFA-10); Bài 01 viết "băm nhạy cảm theo tính cục bộ" (Q1) |
| cặp ứng viên; bộ tạo ứng viên | candidate pair; candidate generator | không | Bài 01 |
| ứng viên giả (dương giả); cặp bỏ sót (âm giả) | false positive; false negative | không | Bài 01 (đoạn sau Ví dụ 01.9) |
| xác minh | verification | không | Mệnh đề 01.16 |
| phân dải | banding | không | |
| dải; số dải $b$; số hàng mỗi dải $r$ | band; bands; rows per band | không | |
| bộ (của cột trong một dải) | (sub)vector, tuple | không | MMDS "vector of $r$ integers" |
| khóa dải | band key | không | thuật ngữ học phần |
| thùng; bảng băm | bucket; hash table | không | Định nghĩa 01.8 |
| đường xác suất (đường S) | S-curve | không | review-log cũ: "đường xác suất", "đường S" chỉ để gọi dáng |
| ngưỡng một nửa $s_{1/2}$ | threshold (at which probability is 1/2) | không | tách khỏi ngưỡng $t$ của bài toán |
| độ đo khoảng cách | distance measure (metric) | không | |
| chuẩn $L_q$; khoảng cách Euclid | $L_q$-norm; Euclidean distance | "Euclid", "$L_q$" là tên riêng, ký hiệu | |
| khoảng cách Jaccard | Jaccard distance | "Jaccard" tên riêng | |
| khoảng cách góc; độ tương đồng cosin | cosine distance; cosine similarity | không | MMDS gọi góc là "cosine distance": ghi chú dùng "khoảng cách góc" |
| khoảng cách Hamming | Hamming distance | "Hamming" tên riêng | |
| khoảng cách chỉnh sửa; dãy con chung dài nhất | edit distance; longest common subsequence | không | đọc thêm |
| họ $(d_1,d_2,p_1,p_2)$-nhạy cảm | $(d_1,d_2,p_1,p_2)$-sensitive family | không | Bài 07 dùng cùng tên |
| phép ghép đồng thời; phép ghép ít nhất một | AND-construction; OR-construction | không; "AND", "OR" chỉ trong ngoặc ở lần đầu | Bài 07: "ghép đồng thời", "ghép ít nhất một" |
| khuếch đại (họ) | amplification | không | |
| ghép tầng | cascading constructions | không | |
| họ chọn tọa độ | bit-sampling family | không | thuật ngữ học phần |
| siêu phẳng ngẫu nhiên; pháp tuyến | random hyperplane; normal vector | không | |
| hàm dấu; chữ ký dấu | sign function; sketch | không | không dùng "sketch" trong thân bài (Bài 09 dùng "Sketch" và "phác thảo" cho cấu trúc khác) |
| đẳng hướng | isotropic | không | |
| họ chiếu có dịch | random projection with random shift | không | |
| độ dài thùng $a$ | bucket width | không | |
| đối sánh hồ sơ (đối sánh thực thể) | entity resolution | không | |
| điểm đặc trưng vân tay | minutia (minutiae) | không | Tình huống 06.2 |
| từ dừng | stop word | không | chỉ ở U1, dẫn Bài 05 |

Không dùng: "đáp án", "vector" ngoài ngoặc lần đầu (VP-DSFA-3), "bucket"/"band" trong chữ thường, "phân bố" (VP-DSFA-8), "AND-construction" trong tiêu đề.

## 6. Mục tiêu, tiên quyết, ký hiệu

### 6.1 Mục tiêu (động từ + đối tượng, ≤ 12 âm tiết, NT34; mỗi mục tiêu một trang chiếu và một bài tập, mục 11.3)

| # | Mục tiêu | Âm tiết | Mục | Mạch |
|---|---|---|---|---|
| M1 | Lập vết phân dải chữ ký và xác minh ứng viên | 11 | 2 | 2 |
| M2 | Tính xác suất, số ứng viên và chi phí | 9 | 2, 3 | 2, 3 |
| M3 | Chọn số dải và số hàng theo ngưỡng | 8 | 3 | 3 |
| M4 | Tính bộ tham số của họ sau phép ghép | 9 | 4 | 4 |
| M5 | Chứng minh xác suất cùng dấu theo góc giữa hai véc-tơ | 12 | 5 | 5 |
| M6 | Chọn họ băm theo độ đo của dữ liệu | 9 | 5 | 5 |

Bản cũ có sáu mục tiêu dài 30–45 từ (MT1–MT6); bản mới sáu mục tiêu ngắn theo NT34, đúng nguyên văn ghi chú v2 (M2 gộp "xác suất thành ứng viên" và "chi phí, số ứng viên kỳ vọng" của dàn ý trước; M5 có câu hỏi tự kiểm tra Mục 5 về bước đếm góc của Định lý 06.30). Mục tiêu "giải thích ứng dụng §3.8" cũ bỏ (không mục riêng; tình huống phủ M4, M6).

### 6.2 Tiên quyết (có số hiệu; [B05 mới] = theo dàn ý Bài 05; [B02 mới] = theo dàn ý Bài 02)

| Kiến thức | Số hiệu | Dùng ở |
|---|---|---|
| Độ tương đồng Jaccard; bài toán cặp gần trùng | Định nghĩa 01.9, 01.10 | Mục 1, 2 |
| Xác minh ứng viên; ứng viên giả, cặp bỏ sót | Mệnh đề 01.16; đoạn sau Ví dụ 01.9 | Mục 1, 2.3 |
| Hàm băm, thùng, chỉ mục băm | Định nghĩa 01.8; Ví dụ 01.5 | Mục 2 |
| Mô hình chi phí; đếm giao bằng thủ tục trộn | Định nghĩa 01.13; Bổ đề 01.14 | Mục 2.4 |
| Bất biến vòng lặp | chứng minh Bổ đề 01.14 | Mục 2.3 |
| MinHash; chữ ký, ma trận chữ ký, $\widehat s$ | Định nghĩa 05.12, 05.13 [B05 mới] | Mục 1–3 |
| Xác suất trùng MinHash bằng Jaccard | Định lý 05.16 [B05 mới] | Mục 2.1, 4.2 |
| Chữ ký bốn tập đặc trưng; kho một triệu tài liệu | Ví dụ 05.14, Ví dụ 05.2 [B05 mới]; Bài tập 05.13 [B05 mới] (hai hàng thêm) | Mục 1, 2 |
| Chi phí tính chữ ký bằng quét hàng | Mệnh đề 05.26 [B05 mới] | Mục 2.4 (một câu) |
| Biến cố độc lập, biến cố bù, tuyến tính kỳ vọng; bất đẳng thức Jensen | học phần Xác suất thống kê | Mục 2.3, 3.3; Tình huống 06.2 |
| Tích vô hướng, chuẩn, góc giữa hai véc-tơ, hình chiếu | học phần Đại số tuyến tính | Mục 4.1, 5.2–5.3 |
| Map, Reduce, một công việc MapReduce | Định nghĩa 02.8, 02.9; Thuật toán 02.11 [B02 mới] | chỉ `exercises.md` (MMDS 3.4.4) |

Phần tiên quyết phát biểu lại mỗi kết quả trong một câu (bản cũ 451 từ; mục tiêu ≈ 420) và kết bằng "**Câu hỏi ôn nhanh.**" (hai câu: $\Pr[h(S_1)=h(S_4)]$ cho bốn tập đặc trưng là $2/3$; chuẩn Euclid của $(3,4)$ là $5$ và tích vô hướng của $(1,2)$, $(3,-1)$ là $1$ [tính lại ✓]), lời giải gập.

### 6.3 Bảng ký hiệu (GC7; ≤ 14 dòng; rút từ 934 từ còn ≈ 380)

| Ký hiệu | Ý nghĩa |
|---|---|
| $C$; $c$, $c'$ | số tập hoặc số điểm; chỉ số cột |
| $S_c$; $s$, $s_{cc'}$; $\widehat s$ | tập thứ $c$; Jaccard của cặp; tỷ lệ hàng chữ ký trùng |
| $\mathrm{SIG}$; $n$ | ma trận chữ ký; số hàng |
| $b$; $r$; $j$ | số dải; số hàng mỗi dải; chỉ số dải |
| $z_{j,c}$; $(j,z_{j,c})$ | bộ của cột $c$ ở dải $j$; khóa dải |
| $t$; $R_t$ | ngưỡng Jaccard; tập cặp đạt ngưỡng |
| $\mathcal C$; $\widehat R$ | tập ứng viên; tập kết quả sau xác minh |
| $Q$; $K$; $T$ | số lượt phát cặp; số ứng viên phân biệt; chi phí một lần xác minh |
| $P_{b,r}(s)$; $s_{1/2}$ | xác suất thành ứng viên; ngưỡng một nửa |
| $d$; $d_1<d_2$; $p_1$, $p_2$ | độ đo khoảng cách; hai ngưỡng; hai cận xác suất |
| $\mathcal H$; $h$, $f$ | họ hàm băm; một hàm của họ |
| $D$; $\theta$; $v$ | số chiều; góc (radian); pháp tuyến |
| $a$; $u$; $\delta$; $\ell$ | độ dài thùng; hướng; độ dịch; khoảng cách hai hình chiếu |
| $m$ | số hàm của chữ ký dấu |

Quy ước giữ: chỉ số cột và dải đếm từ 1; hàng chữ ký đánh số như Bài 05; góc đo bằng radian, độ chỉ để đọc ($38{,}05^\circ$); $\operatorname{sign}(0)=+1$. Bỏ các dòng chỉ dùng một lần (giới thiệu tại chỗ) và đoạn so ký hiệu với MMDS (giữ một câu: MMDS viết khoảng cách Hamming là $h(x,y)$ và độ dài thùng $a$; ở đây $d_H$ vì $h$ là hàm băm).

## 7. Đối chiếu cũ → mới và ngân sách độ dài

### 7.1 Ngân sách theo mục (`wc -w`, không kể khối mã; GC30, NT-DSFA-16 b)

| Phần | Cũ (`wc -w` theo mục) | Mới (trần mềm) | Cắt chính |
|---|---:|---:|---|
| Đoạn dẫn, dòng liên kết | ≈ 170 | 150 | bỏ câu liệt kê ứng dụng |
| Mục tiêu học tập | 194 | 120 | NT34 |
| Kiến thức tiên quyết, câu hỏi ôn nhanh | 451 | 420 | phát biểu một câu mỗi kết quả |
| Bảng ký hiệu | 934 | 380 | ≤ 14 dòng, bỏ đoạn so MMDS |
| Mục 1 | 1 344 | 1 350 | thêm bài toán 2 và hai bảng ứng dụng; bỏ Bài tập 06.1 thành câu hỏi tự kiểm tra |
| Mục 2 (cũ 2.1–2.3 và nửa đầu 2.5) | ≈ 5 200 | 3 000 | ba phản ví dụ của Mệnh đề 06.5 cũ và năm phản ví dụ của Định lý 06.7 cũ còn hai câu hỏi tự kiểm tra (GC28); ba đoạn "Trong thực hành" thành một khối |
| Mục 3 (cũ 2.4 và nửa sau 2.5) | ≈ 1 760 | 2 000 | thêm `CHỌN-SỐ-DẢI` và chạy tay; Nhận xét 06.10 cũ rút |
| Mục 4 (cũ 3.1–3.3, 3.5–3.7) | ≈ 3 820 | 2 850 | bốn độ đo một bảng ở deck, ghi chú giữ định nghĩa; Nhận xét 06.17, 06.21, 06.24 cũ thành câu |
| Mục 5 (cũ 4.1–4.4) | 5 238 | 2 950 | gộp Ví dụ 06.14–06.15 cũ; Mệnh đề 06.38 cũ rút; Nhận xét 06.30, 06.37 cũ gộp |
| Đọc thêm (cũ 3.4 và một phần 4.3) | ≈ 510 | 650 | |
| Mục 5 cũ (ứng dụng 5.1–5.3) | 2 778 | 0 | 5.1, 5.2 vào Tình huống 06.1, 06.2; 5.3 bỏ |
| Tình huống | 2 005 | 1 100 | bốn còn ba, mỗi tình huống ≤ 4 nhãn (GC-DSFA-12) |
| Tóm tắt, câu hỏi ôn cuối chương | 963 | 550 | GC-DSFA-14 |
| Bài tập củng cố, tài liệu tham khảo | 419 | 330 | |
| **Tổng phần chữ** | **25 967** | **≈ 15 850** | nhắm ≤ 16 000 (trần 20 000) |
| Khối mã (`python fold`, tính riêng) | 0 | ≈ 190 dòng | Mục 2.2 `phan_dai_va_xac_minh` và bốn hàm con (≈ 45); 3.2 (≈ 20); 4.3 (≈ 35); 5.1–5.3 (≈ 60); kiểm số (≈ 30) |

`note_checks.py` sau mỗi mục; nếu vượt 16 000, cắt theo thứ tự: Ví dụ 06.9 (giữ số trong câu), ghép tầng 256 hàm, phản ví dụ $q=1/2$, phần Jensen của Tình huống 06.2 (giữ một câu kết luận chiều lệch); không cắt chứng minh, ví dụ chạy tay hay kết quả gắn mục tiêu.

### 7.2 Đối chiếu khối cũ → mới (giữ số mới | rút gọn | đọc thêm | bỏ, kèm lý do an toàn)

| Khối cũ | Đích | Lý do |
|---|---|---|
| Ví dụ 06.1 (kho một triệu) | rút: câu mở Mục 1 dẫn Ví dụ 05.2 [B05 mới]; số dùng lại ở Mục 3.3 và Tổng kết | Bài 05 mới đã có ví dụ này (giao việc: không lặp chữ ký) |
| Định nghĩa 06.1 | giữ, Định nghĩa 06.1 | bài toán 1 |
| Nhận xét 06.2 ($s$ khác $\widehat s$) | rút thành một câu ở Ví dụ 06.1 | số giữ ($1$ so với $2/3$) |
| hình `quy-trinh-cap.svg`; Bài tập 06.1 | hình H1 (sửa nhãn, thêm nhánh bài toán 2); bài tập thành câu hỏi tự kiểm tra Mục 1 | Mục 1 không bài tập cuối mục |
| Ví dụ 06.2 (năm cột) | giữ, Ví dụ 06.3 | dẫn ý tưởng |
| Định nghĩa 06.3 | giữ, Định nghĩa 06.5 | |
| Ví dụ 06.3 (hai hàng, $b=2$, $r=1$) | thay bằng Ví dụ 06.4 (bốn hàng, $b=2$, $r=2$); dữ kiện cũ vào Bài tập 06.1 dạng $b=4$, $r=1$ | chạy tay cũ không thấy được "đồng thời trong dải" ($r=1$) |
| Thuật toán 06.4 | giữ, Thuật toán 06.6 (thêm hàm con có tên) | GC29 |
| Mệnh đề 06.5 và chứng minh | giữ, Mệnh đề 06.7; nhãn "Bước k" → **Khởi tạo. Duy trì. Kết thúc.** | Bài 08 dẫn |
| ba phản ví dụ sau Mệnh đề 06.5 | hai vào câu hỏi tự kiểm tra Mục 2, một (tập rỗng) vào giả thiết | GC28 |
| Nhận xét 06.6 (lọc theo $\widehat s$) | gộp vào Nhận xét 06.15 | |
| Ví dụ 06.4 ($s=0{,}8$) | giữ, Ví dụ 06.5 | |
| Định lý 06.7 và chứng minh | giữ, Định lý 06.8; phần "một dải" tách thành Mệnh đề 06.4 | Bài 08, 09 dẫn |
| năm phản ví dụ sau Định lý 06.7 | một (hàm cố định không cho xác suất) vào câu hỏi tự kiểm tra; bốn bỏ | trùng giả thiết đã nêu |
| Hệ quả 06.8 | giữ, Hệ quả 06.9 | Bài 09 dẫn |
| "Trong thực hành" của 2.2, 2.3, 2.4, 2.5 (bốn đoạn in đậm) | gộp vào Nhận xét 06.11 (Mục 2) và 06.15 (Mục 3) | GC-DSFA-13 |
| Ví dụ 06.5 (hai cấu hình) | giữ, Ví dụ 06.7 (thêm cột $s=0{,}5$) | |
| hình `xac-suat-phan-dai.svg` | H5 (sửa dấu thập phân thành dấu phẩy; ngoại lệ cũ bỏ) | VP-DSFA-4 |
| Mệnh đề 06.9 | giữ, Mệnh đề 06.12 (thêm tính tăng, so sánh với xấp xỉ) | |
| Nhận xét 06.10 | rút: quy tắc chọn thành Thuật toán 06.13; ba đại lượng ngưỡng thành một câu | |
| Bài tập 06.2 | đổi dữ kiện, Bài tập 06.1 | dùng chữ ký bốn hàng |
| Bài tập 06.3 | (b) thành Bài tập 06.2 với $P_{2,2}$, $P_{4,1}$; (a) thành Bài tập 06.3; (c) vào câu hỏi tự kiểm tra | |
| Ví dụ 06.6 (đếm 8, 4, 3) | giữ số mới, Ví dụ 06.6 (8, 1, 1) | |
| Mệnh đề 06.11, Nhận xét 06.12 | gộp, Mệnh đề 06.10 | |
| Mệnh đề 06.13 | giữ, Mệnh đề 06.14 | |
| đoạn chặn $N+10^8$ | giữ trong Mục 3.3 | quyết định A3 cũ |
| Bài tập 06.4 ($Q=4$, $K=3$) | gộp vào Bài tập 06.1 ($Q=8$, $K=4$) | |
| Ví dụ 06.7 ($L_q$), hình `chuan-vector.svg` | giữ, Ví dụ 06.10; hình chỉ ở ghi chú nếu còn chỗ, deck dùng bảng | |
| Định nghĩa 06.14 | tách: tiên đề → Định nghĩa 06.2 (Mục 1.2); $L_q$ → Định nghĩa 06.16 | Bài 07 dẫn (bảng 7.3) |
| Mệnh đề 06.15 | giữ, Mệnh đề 06.17 | |
| Ví dụ 06.8, Định nghĩa 06.16, Nhận xét 06.17 | Ví dụ 06.11, Định nghĩa 06.18 (nhận xét gộp) | |
| Ví dụ 06.9, Định nghĩa 06.18, Mệnh đề 06.19 | đọc thêm: Ví dụ 06.17, Định nghĩa 06.37, Mệnh đề 06.38 | không gắn mục tiêu; chứng minh giữ |
| Ví dụ 06.10, Định nghĩa 06.20, Nhận xét 06.21; Bài tập 06.5 | Định nghĩa 06.19 (ví dụ trong khối); Bài tập 06.5 bỏ câu (c) (chỉnh sửa) | |
| Định nghĩa 06.22, hình `mien-gan-xa.svg` | giữ, Định nghĩa 06.20, H6 (sửa nhãn nhỏ; ngoại lệ cũ bỏ) | Bài 07 dẫn |
| Hệ quả 06.23, Ví dụ 06.11, Nhận xét 06.24; Bài tập 06.6 | Hệ quả 06.21, Ví dụ 06.12, nhận xét thành câu; Bài tập 06.6 gộp với Bài tập 06.7 cũ | |
| Định nghĩa 06.25 | giữ, Định nghĩa 06.22 | |
| Mệnh đề 06.26 | giữ, Mệnh đề 06.24 | Bài 07 dẫn |
| Ví dụ 06.12, hình `ghep-and-or.svg` | giữ, Ví dụ 06.13 (thêm phần quyết định), H7 | |
| Nhận xét 06.27 | giữ, Nhận xét 06.25 (thêm chi phí, ghép tầng) | Bài 07 dẫn |
| "Trong thực hành" 3.7; Bài tập 06.7 | Nhận xét 06.26; Bài tập 06.6 | |
| Ví dụ 06.13, Định nghĩa 06.28, Mệnh đề 06.29, Nhận xét 06.30; Bài tập 06.8 | Ví dụ 06.14, Định nghĩa 06.27, Mệnh đề 06.28, nhận xét thành câu; Bài tập 06.7 | |
| Ví dụ 06.14, 06.15, hình `phap-tuyen-dau.svg` | gộp, Ví dụ 06.15 (chạy tay); H9 | NT23 |
| Định nghĩa 06.31, Định lý 06.32, hình `goc-tach-sieu-phang.svg` | Định nghĩa 06.29, Định lý 06.30, H8 | chứng minh giữ |
| Thuật toán 06.33; hai "Trong thực hành"; Bài tập 06.9 | Thuật toán 06.31; Nhận xét 06.36; Bài tập 06.8 | |
| Ví dụ 06.16, Định nghĩa 06.34, Bổ đề 06.35, Định lý 06.36, hình `chia-khoang-dich.svg`, `hinh-chieu-euclid.svg` | Ví dụ 06.16, Định nghĩa 06.32, Bổ đề 06.33, Định lý 06.34, H10 (gộp hai hình hoặc giữ cả hai, storyboard chọn) | Bài 07 dẫn Định lý 06.36 |
| Nhận xét 06.37 | phần trục cố định, Spark → Nhận xét 06.36; phần nhiều chiều → đọc thêm Nhận xét 06.39 | |
| Bài tập 06.10 | giữ, Bài tập 06.9 | |
| Mệnh đề 06.38, "Trong thực hành" 4.4, Bài tập 06.11 | Mệnh đề 06.35 rút; Bài tập 06.10 | |
| Đề mục 5.1: Định nghĩa 06.39, Nhận xét 06.40, Ví dụ 06.17, hình `khoa-thuc-the.svg`, Bài tập 06.12 | vào Tình huống 06.1 (hàm khóa là văn xuôi trong khối, không khối định nghĩa); hình dùng trong ghi chú; Bài tập 06.12 bỏ (MMDS 3.8.1 trong `exercises.md` phủ) | |
| Đề mục 5.2: Định nghĩa 06.41, Mệnh đề 06.42, Ví dụ 06.18, hình `phep-thu-van-tay.svg`, Bài tập 06.13 | vào Tình huống 06.2 (giữ $q_F$, $q_T$ và các số); hình giữ; Bài tập 06.13 bỏ (MMDS 3.8.2, 3.8.5 phủ) | Bài 08 dẫn Tình huống 06.2 |
| Đề mục 5.3: Định nghĩa 06.43, Ví dụ 06.19, Bài tập 06.14 | bỏ; một dòng ở U1 dẫn Định nghĩa 05.33 [B05 mới] | trùng vùng đọc thêm của Bài 05 |
| Tình huống 06.1 | giữ, Tình huống 06.1 (rút về 4 nhãn) | |
| Tình huống 06.2 | giữ, Tình huống 06.2 (rút; giữ kết luận Jensen) | Bài 08 dẫn |
| Tình huống 06.3 (bản tin) | bỏ | thuộc §3.8.6, cùng lý do Mục 5.3 cũ |
| Tình huống 06.4 (pháp tuyến $\pm1$) | giữ, Tình huống 06.3 (giả thiết bị vi phạm thật) | GC-DSFA-12 |
| "Ứng dụng trong các bài sau" | bỏ | điều hướng (GC-DSFA-16) |
| Tóm tắt chương (có "Giả thiết hay bị bỏ quên") | viết lại theo GC-DSFA-14 | |
| Tham khảo: Blum, Hopcroft, Kannan 2018 §2.5; CLRS §2.1 | bỏ nếu thân bài không dẫn | GC25 |

Không có chứng minh nào bị bỏ (chứng minh khoảng cách chỉnh sửa chuyển đọc thêm, còn nguyên). Mọi ví dụ mẫu của MMDS (3.10–3.24 trừ 3.24) còn trong thân bài, đọc thêm hoặc tình huống.

### 7.3 Kết quả Bài 06 mà các bài khác dẫn (`grep` 2026-12-23) và số mới

| Nội dung | Cũ | Mới | Nơi dẫn (tệp:dòng) |
|---|---|---|---|
| độ đo khoảng cách (tiên đề); chuẩn $L_q$ | Định nghĩa 06.14 | Định nghĩa 06.2 (tiên đề), Định nghĩa 06.16 ($L_q$) | `materials/lec-07/lecture-note.md`:26, 1232, 1800; `planning/lec-07/outline.md`:270; deck 07 dòng 17 |
| họ $(d_1,d_2,p_1,p_2)$-nhạy cảm | Định nghĩa 06.22 | Định nghĩa 06.20 | lec-07 note:27 |
| bộ tham số sau phép ghép | Mệnh đề 06.26 | Mệnh đề 06.24 | lec-07 note:27, 85, 296, 1615, 1800; deck 07 dòng 17 |
| phân dải là ghép đồng thời rồi ít nhất một | Nhận xét 06.27 | Nhận xét 06.25 | lec-07 note:27, 1800 |
| họ chiếu có dịch $(a/2,2a,1/2,1/3)$, $D=2$ | Định lý 06.36 | Định lý 06.34 | lec-07 note:27, 85, 363, 1800 |
| "truy vấn được băm bằng cùng các hàm, chỉ véc-tơ cùng thùng được đo" (từ mục "Ứng dụng trong các bài sau" cũ, bị bỏ) | đoạn không số | Tình huống 06.2 (truy vấn vân tay một–nhiều, MMDS §3.8.5) | lec-07 note:27 |
| tính đúng của phân dải (bất biến) | Mệnh đề 06.5 | Mệnh đề 06.7 | `materials/lec-08/lecture-note.md`:39, 1522 |
| xác suất thành ứng viên $1-(1-s^r)^b$ | Định lý 06.7 | Định lý 06.8 | lec-08 note:22, 458, 1134, 1522; `materials/lec-09/lecture-note.md`:31, 1393, 2294; deck 09 dòng 143 |
| xác suất bỏ sót $(1-s^r)^b$ | Hệ quả 06.8 | Hệ quả 06.9 | lec-09 note:31 |
| Jensen cho chiều lệch của xác suất bỏ sót | Tình huống 06.2 | Tình huống 06.2 (giữ số và đoạn Jensen) | lec-08 note:32, 1522 |

Bài 08 dòng 22 kể lại chứng minh Định lý 06.7 "theo bốn bước"; chứng minh mới có ba nhãn nội dung (một dải, mọi dải, biến cố bù) vì bước "không trùng một dải" gộp vào "mọi dải": khi dựng lại Bài 08, sửa câu đó. Không sửa Bài 07–09 trong đợt Bài 06 (Q4).

## 8. Nguồn theo mục và lỗi nguồn

### 8.1 Nguồn theo mục (MMDS: trang in; đã đối chiếu với `pdftotext` của tệp PDF)

| Mục ghi chú | MMDS | Trang chiếu tham khảo | Nguồn khác |
|---|---|---|---|
| 1.1 | §3.4 tr.91–92 (Ví dụ 3.10); §3.4.1 tr.92 (ứng viên giả, cặp bỏ sót) | SL-MMDS tr.14–15, 24; CS246b tr.3 | datasketch; Spark; Lee và cộng sự 2022 |
| 1.2 | §3.5.1 tr.97 (tiên đề); §3.6 tr.103 (ba điều kiện của họ); Ví dụ 3.22 tr.111 (hai véc-tơ) | CS246b tr.17 | Spark BRP; MMDS §3.8.1–3.8.2 tr.115–116 |
| 2.1–2.2 | §3.4.1 tr.92–93 (Ví dụ 3.11, Hình 3.7; "separate bucket array for each band"; "identical" giả định không va chạm) | SL-MMDS tr.43–47; CS246b tr.8; CS246a tr.39–40 | CLRS 4e Chương 2 (bất biến) cho cách trình bày; không chép |
| 2.3 | §3.4.2 tr.93–95 (bốn bước, Ví dụ 3.12) | SL-MMDS tr.48–50, 54; CS246b tr.11 | — |
| 2.4 | §3.4.3 tr.95–96 (bảy bước) | — | học phần dựng (mô hình $Q$, $K$; review-log cũ N04) |
| 3.1 | §3.4.2 tr.94 (Hình 3.8, xấp xỉ, $b=16$, $r=4$), Hình 3.9 tr.95 | SL-MMDS tr.55–57; CS246b tr.12–13; CS246a tr.48–49 | — |
| 3.2 | §3.4.3 bước 4 tr.95 | CS246b tr.33–34 (diện tích dương giả, âm giả) | — (tiêu chí diện tích của datasketch bỏ khỏi ghi chú v2) |
| 3.3 | §3.4.3 tr.95 (bước 6–7) | — | học phần dựng ($\mathbb E[K]$, $\mathbb E[Q]$; đoạn chặn A3); NearDup §4.2, Phụ lục A |
| 4.1 | §3.5.1–3.5.4, §3.5.6 tr.97–101 (Ví dụ 3.13, 3.14, 3.17) | CS246b tr.17, 45 | — |
| 4.2 | §3.6.1–3.6.2 tr.104–105 (Hình 3.10, Ví dụ 3.18) | CS246b tr.18–22 | — |
| 4.3–4.4 | §3.6.3 tr.105–108 (Ví dụ 3.19–3.21, Hình 3.11–3.12) | CS246b tr.25–31, 35–37 | Spark (chỉ OR) |
| 5.1 | §3.7.1 tr.109 | — (CS246b không có họ Hamming) | — |
| 5.2 | §3.7.2–3.7.3 tr.109–111 (Hình 3.13, Ví dụ 3.22) | CS246b tr.45–51 | — |
| 5.3 | §3.7.4 tr.111–113 (Hình 3.14); Bài 3.7.5 tr.114 (dữ kiện ba điểm) | CS246b tr.53–58 | Datar và cộng sự 2004 §3.2; Spark BRP |
| Đọc thêm | §3.5.5 tr.99–100 (Ví dụ 3.15–3.16); §3.7.5 tr.113 | — | Datar và cộng sự 2004 |
| Tình huống | §3.8.1–3.8.3 tr.114–117; §3.8.4–3.8.5 tr.117–120 (Ví dụ 3.23); §3.7.3 tr.111 (Ví dụ 3.22) | — | — |
| (ngoài phạm vi) | §3.9 tr.122–130 (lọc theo độ dài, chỉ mục tiền tố, dùng vị trí): không đưa vào ghi chú, kể cả đọc thêm; Bài 06 dạy LSH, còn §3.9 là cách tạo ứng viên chính xác không băm cho độ tương đồng rất cao (quyết định gộp v1, mục 8, điều phối viên 2026-12-23) | — | — |

Số trang SL-MMDS và CS246b là **trang PDF** (đã đối chiếu bằng `pdftotext` 2026-12-23; số in ở góc trang CS246b lớn hơn 1–3, ví dụ PDF 55 in số 58); CS246a giữ số của dàn ý cũ (chưa đối chiếu lại). Dàn ý cũ ghi CS246b theo cặp "PDF/in" (19/20, 25/27, 48/49, 57/58).

### 8.2 Lỗi và điểm lệch của nguồn (đã tính lại; ghi `review-log.md` khi soạn; trong thân bài chỉ phát biểu đúng, không đính chính, theo quyết định cũ của review-log)

- **(a) MMDS tr.94:** "regardless of the chosen constants b and r, this function has the form of an S-curve": với $r=1$ đường lõm, với $b=1$ đường lồi; chỉ có dạng S khi $b,r\ge2$ (review-log cũ). Ghi chú gọi "đường xác suất", dùng "đường S" khi $b,r\ge2$.
- **(b) MMDS tr.94–95:** "the threshold … An approximation to the threshold is $(1/b)^{1/r}$": xấp xỉ luôn lớn hơn $s_{1/2}$ (Mệnh đề 06.12); $(20,5)$: $0{,}5493$ so với $0{,}5087$ [tính lại ✓]. Không phải lỗi, nhưng Ví dụ 06.8 cho thấy hai tiêu chí có thể chọn khác cấu hình.
- **(c) Lee và cộng sự 2022 §4.2, Phụ lục A:** viết $1-(1-s^{b})^{r}$ với $b=20$, $r=450$, tức vai trò của $b$ và $r$ ngược MMDS. Đọc nhầm thành $b=20$ dải, $r=450$ hàng cho $P(0{,}8)=1-(1-0{,}8^{450})^{20}\approx4{,}9\cdot10^{-43}$ thay vì $0{,}9946$ [tính lại ✓]. Dùng làm nhầm lẫn có nguồn (mục 9.2).
- **(d) MMDS tr.120:** "$(0.063)^2=0.00397$" làm tròn từ $0{,}063$; từ tham số chưa làm tròn: $0{,}0634366^2=0{,}004024207$ [tính lại ✓]. Ghi chú dùng số chưa làm tròn (review-log cũ).
- **(e) MMDS tr.112–113:** họ Euclid không có phép dịch; với biên cố định, một cặp gần có thể luôn nằm hai phía một biên (Ví dụ 06.16); cận gần $\ge1/2$ cần dịch đều (Datar và cộng sự 2004 §3.2; review-log cũ). Cận xa $\le1/3$ đúng với mọi $\delta$.
- **(f) MMDS tr.113:** "we appear to need the stronger condition d1 < 4d2": điều kiện đúng là $d_2\ge4d_1$; không chép (review-log cũ).
- **(g) MMDS tr.104:** "for every f in F: if d(x,y) ≤ d1 then the probability that f(x) = f(y) is at least p1": xác suất lấy theo $f$ rút từ họ, cặp cố định (review-log cũ).
- **(h) MMDS tr.98:** chuẩn $L_r$ "for any constant r": chỉ là độ đo khi $r\ge1$ (review-log cũ; phản ví dụ $q=1/2$).
- **(i) MMDS tr.111:** pháp tuyến $\pm1$ "sufficiently random": chính Ví dụ 3.22 cho $45^\circ$ so với $38{,}05^\circ$ khi dùng đủ 16 véc-tơ; ghi chú nêu giả thiết đẳng hướng bị vi phạm (Tình huống 06.3).
- **(j) SL-MMDS tr.50** ghi "0.3%" cho $s=0{,}3$ (review-log cũ "M 50"); không chép.
- **(k) MMDS tr.95** "roughly one in 3000": $1/0{,}000356058\approx2\,808$ [tính lại ✓]; ghi chú viết "khoảng một trong $2\,800$".

## 9. Tình huống và nhầm lẫn

### 9.1 Tình huống áp dụng (GC-DSFA-12: ≥ 2, ≤ 4 nhãn mỗi tình huống, có bước chi phí; một tình huống có giả thiết bị vi phạm thật)

Nhãn chung cho cả ba: **Bài toán và dữ liệu.** **Mô hình và giả thiết.** **Chi phí.** **Kết luận.** (bốn nhãn; bản cũ tám nhãn).

- **Tình huống 06.1 (Đối sánh hồ sơ khách hàng của hai công ty; giả thiết bị vi phạm thật; MMDS §3.8.2–3.8.3, tr.115–117):** mỗi công ty khoảng $10^6$ hồ sơ, $10^{12}$ cặp; ba hàm khóa (trùng tên, trùng địa chỉ, trùng số điện thoại) là ghép ít nhất một ba "dải" $r=1$, cài bằng sắp xếp ba lần; cặp cùng thùng được chấm điểm tối đa 300 (100 mỗi trường, trừ theo khoảng cách chỉnh sửa, đọc thêm). Giả thiết vi phạm: ba hàm cố định, không rút ngẫu nhiên từ một họ, nên Định lý 06.8 và Mệnh đề 06.24 không áp được: không có xác suất bỏ sót, và cặp cùng người không trùng hoàn toàn trường nào không bao giờ được chấm (MMDS tr.116). Kiểm bằng trường ngày: độ trễ tối đa 90 ngày, cặp ngẫu nhiên trung bình 45 ngày, cặp 300 điểm trung bình 10 ngày; tỷ lệ cặp đúng trong nhóm điểm có độ trễ trung bình $\bar\tau$ là $f=(45-\bar\tau)/35$ (suy từ $\bar\tau=10f+45(1-f)$) [tính lại ✓]; kết quả của sách: điểm từ 185 trở lên có $\bar\tau$ rất gần 10, điểm 115 có $\bar\tau$ rõ ràng nhỏ hơn 45. Chi phí: ba lượt sắp $O(N\log N)$ cộng số cặp chung khóa (Mệnh đề 06.10, phụ thuộc cỡ nhóm chung khóa, ví dụ một địa chỉ chung của nhiều hồ sơ), không phải $10^{12}$.
- **Tình huống 06.2 (Truy vấn vân tay một–nhiều; MMDS §3.8.4–3.8.5, tr.117–120, Ví dụ 3.23):** vân tay là tập ô lưới có điểm đặc trưng; xác suất một ô có điểm đặc trưng $0{,}2$; cùng ngón thì ô tương ứng có với xác suất $0{,}8$; hàm ba ô (định nghĩa trong văn xuôi của khối). $q_F=0{,}2^6=0{,}000064$; $q_T=0{,}008\cdot0{,}512=0{,}004096$ [tính lại ✓]. Truy vấn: tính các thùng chứa vân tay truy vấn (băm bằng cùng các hàm), so với mọi vân tay trong các thùng đó. OR 1024: dương giả $1-(1-q_F)^{1024}\approx0{,}0634$, bỏ sót $(1-q_T)^{1024}\approx0{,}0150$; AND hai nhóm OR 1024 (hợp từng nhóm, giao hai hợp — cài ghép ít nhất một rồi đồng thời bằng giao tập, Mục 4.3): $\approx0{,}004024$ và $\approx0{,}0297$ [tính lại ✓]. Chi phí: số vân tay phải so giảm từ $\approx6{,}3\%$ xuống $\approx0{,}4\%$ của kho (khoảng $15{,}8$ lần) [tính lại ✓], bỏ sót tăng khoảng gấp đôi. Kết luận giữ câu Jensen ngắn: với OR 1024, $(1-q_T)^{1024}$ là cận dưới của xác suất bỏ sót thật khi xác suất va chạm thay đổi theo cặp (hàm $\xi\mapsto(1-\xi)^{1024}$ lồi); với AND hai nhóm không suy được chiều lệch (Bài 08 dẫn).
- **Tình huống 06.3 (Ước lượng góc bằng pháp tuyến có tọa độ $\pm1$; giả thiết bị vi phạm thật; MMDS §3.7.3 và Ví dụ 3.22, tr.111):** dùng $\pm1$ để tích vô hướng chỉ cần cộng trừ ($D-1$ phép thay vì $D$ phép nhân). Giả thiết đẳng hướng của Định lý 06.30 bị vi phạm: 16 véc-tơ $\pm1$ chỉ có 16 hướng. Với đủ 16 pháp tuyến ($\operatorname{sign}(0)=+1$; hai pháp tuyến cho tích với $x$ bằng 0), có 4 pháp tuyến khác dấu, ước lượng $45^\circ$; góc thật $38{,}05^\circ$ [tính lại ✓]. Hai nguồn sai: ít bit (ba bit cho $120^\circ$, Ví dụ 06.15) và phân phối không đẳng hướng (lệch không mất khi dùng hết 16 pháp tuyến). Kết luận chỉ cho một cặp, không cho cận chung.

Tình huống bản tin cũ (06.3) bỏ (mục 7.2). Mỗi tình huống ≤ 350 từ.

### 9.2 Nhầm lẫn có nguồn (GC11; mỗi nhầm lẫn một phản ví dụ số; đặt cạnh khối liên quan, không thành mục riêng)

| Nhầm lẫn | Nguồn | Phản ví dụ |
|---|---|---|
| đọc $b$, $r$ của một hệ thống khác theo nghĩa của MMDS | Lee và cộng sự 2022 (§4.2: $b=20$ là số giá trị mỗi nhóm) so với MMDS §3.4.1 | $P(0{,}8)\approx4{,}9\cdot10^{-43}$ thay vì $0{,}9946$ (8.2 c); đặt ở Nhận xét 06.15 |
| coi $(1/b)^{1/r}$ là ngưỡng một nửa đúng | MMDS tr.94 gọi là "approximation"; datasketch duyệt mọi $(b,r)$ để đặt vùng chuyển tiếp | $n=12$, $t=0{,}5$: hai tiêu chí chọn $(4,3)$ và $(6,2)$ (Ví dụ 06.8) |
| lọc theo $\widehat s$ trước khi xác minh không làm mất cặp | MMDS tr.95 ("this approach can produce false negatives") | bốn tập đặc trưng, hai hàng đầu: $\widehat s(S_1,S_3)=1/2$ dù $s=1/4$, và ngược lại một cặp $s\ge t$ có thể có $\widehat s<t$ (câu hỏi tự kiểm tra Mục 3) [tính lại ✓: hai hàng $(1,3,0,1)$, $(0,2,0,0)$: cột 1 và 3 trùng ở hàng 2] |
| pháp tuyến $\pm1$ cho cùng bảo đảm như pháp tuyến ngẫu nhiên | MMDS tr.111 ("sufficiently random") và Ví dụ 3.22 của chính sách | $45^\circ$ so với $38{,}05^\circ$ (Tình huống 06.3) |

Nhầm lẫn "ghép ít nhất một là quan hệ tương đương, cài bằng thùng" (review-log cũ, không có nguồn ngoài) không đưa vào thân bài như nhầm lẫn (GC11); thành một câu phát biểu đúng sau Thuật toán 06.23 và câu hỏi tự kiểm tra Mục 4.

## 10. Gói mã `materials/lec-06/code/` (NT-DSFA-14 bước 7, NT-DSFA-16 e)

**Quyết định: viết mới** (Bài 06 chưa có gói). Khuôn: gói Bài 05 mới (`BoDem`, `check_practice.py`, `practice-README.md`): docstring tiếng Việt, "Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn" (`random`, `math`, `fractions`, `itertools`), dấu chấm thập phân trong đầu ra chương trình (ngoại lệ VP-DSFA-4), hạt giống ngẫu nhiên cố định; `Fraction` để kiểm số tay. Gói tự chạy được (không nhập gói Bài 05; hàm MinHash cần thiết chép gọn vào `du_lieu.py`).

| Tệp | Hàm (trùng tên hàm con trong mã giả) | Bộ đếm | Dùng ở |
|---|---|---|---|
| `phan_dai.py` | `khoa_dai(SIG, j, c, r)`, `lap_thung(SIG, j, r)`, `phat_cap(thung, ung_vien)`, `xac_minh(ung_vien, tap, t)`, `phan_dai_va_xac_minh(SIG, tap, b, r, t)`, `jaccard(S, T)` | lớp `BoDem`: số lần chèn, $Q$, $K$, số phép Jaccard; kiểm $8$, $1$, $1$ ($b=2$, $r=2$) và $16$, $8$, $4$ ($b=4$, $r=1$) | Mục 2 |
| `chon_tham_so.py` | `duong_xac_suat(s, b, r)`, `nguong_mot_nua(b, r)`, `chon_so_dai(n, t)`, `ky_vong_K_Q(cac_s, b, r)` | — | Mục 3 |
| `ho_nhay_cam.py` | `rut_ham(ho, rng)`, `khoa_ho(x, cac_ham, j)`, `tao_ung_vien_theo_ho(diem, ho, b, r, d, d1)` (dùng lại `lap_thung`, `phat_cap`), `ghep_dong_thoi(trung)`, `ghep_it_nhat_mot(trung)`, `xac_suat_sau_ghep(p, r, b)`; ba họ: `ho_chon_toa_do(D)`, `ham_dau(v)`, `ho_chieu_co_dich(a)` | `BoDem`: số lần tính hàm ($rb$ mỗi điểm) | Mục 4, 5 |
| `chu_ky_dau.py` | `chu_ky_dau(x, cac_v)`, `uoc_luong_goc(sx, sy)`, `goc_that(x, y)` | số phép nhân, số phép cộng trừ (pháp tuyến $\pm1$) | Mục 5.2, Tình huống 06.3 |
| `mo_phong.py` | `uoc_luong_P(s, b, r, so_lan)` (hoán vị ngẫu nhiên trên vũ trụ nhỏ), `uoc_luong_cung_dau(x, y, so_lan)` (pháp tuyến chuẩn) | — | so tần suất với $P_{b,r}(s)$ và $1-\theta/\pi$; không in kết luận "khớp", chỉ in hai số |
| `du_lieu.py` | `bon_tap_dac_trung()`, `chu_ky_bon_hang()`, `nam_cot_hinh_3_7()`, `hai_vec_to()`, `ba_diem_bai_3_7_5()` | — | mọi tệp |
| `check_practice.py` | kiểm mọi con số của ghi chú | — | — |
| `practice-README.md` | môi trường, bản đồ tệp, bảng "thủ tục trong mã giả ↔ hàm", lệnh chạy, kết quả mong đợi | — | — |

`check_practice.py` kiểm (tất cả đã tính lại ✓ trong scratchpad): Jaccard sáu cặp bốn tập; bốn hàng chữ ký; vết $b=2$, $r=2$ và $b=4$, $r=1$ (thùng, $Q$, $K$, $\widehat R$); năm cột Hình 3.7; $0{,}32768$, $0{,}00243$; $P_{20,5}$ và $P_{10,10}$ tại $0{,}1..0{,}9$; $s_{1/2}$ và xấp xỉ cho $(20,5)$, $(10,10)$, $(16,4)$; bảng $n=12$; $\mathbb E[K]$, $\mathbb E[Q]$ phân số; $1{,}9998\cdot10^{-4}$ và $\approx10^8$; NearDup $0{,}9946$, $0{,}7234$, $4{,}9\cdot10^{-43}$; $L_1,L_2,L_\infty$; $60^\circ$; $d_H=3$; bảng AND–OR 16 hàm và ghép tầng; hai ma trận trùng A, B; $2/5$; chữ ký dấu và $120^\circ$, $38{,}05^\circ$, 16 pháp tuyến $45^\circ$; ba điểm trục 1; vân tay; lời giải 11.1 và 11.2.

Khối mã trong ghi chú (gập, mỗi khối ≤ 30 dòng, chép nguyên văn từ tệp, bản rút không bộ đếm): Mục 2.2 `lap_thung`, `phat_cap`, `xac_minh`, `phan_dai_va_xac_minh`; Mục 3.2 `nguong_mot_nua`, `chon_so_dai`; Mục 4.3 `tao_ung_vien_theo_ho`, `ghep_dong_thoi`, `ghep_it_nhat_mot`; Mục 5.2 `chu_ky_dau`, `uoc_luong_goc`; Mục 5.3 `ho_chieu_co_dich`.

## 11. Bài tập (BT-DSFA-1–11; `exercises.md` chỉ bài MMDS §3.4.4, §3.5.7, §3.6.4, §3.7.6, §3.8.7; không lời giải chính thức, người soạn tự viết và vai rà toán kiểm)

### 11.1 Bài tập cuối mục trong ghi chú (học phần dựng, giữ từ bản cũ đã duyệt 2026-11, đổi dữ kiện khi ví dụ đổi; mỗi mục `##` 2–5 một hoặc hai bài)

| Số mới | Cũ | Mục | Nội dung | Lời giải ngắn để kiểm | Mục tiêu |
|---|---|---|---|---|---|
| 06.1 | 06.2, 06.4 | 2 | chữ ký bốn hàng, $b=4$, $r=1$: các thùng, $Q$, $K$, $\widehat R$; vì sao thay $Q$ bằng $K$ trong chi phí phát cặp là sai | thùng: dải 1 $\{1,4\}$; dải 2 $\{1,3,4\}$; dải 3 $\{1,3,4\}$; dải 4 $\{2,4\}$; $Q=1+3+3+1=8$; $K=4$; $\widehat R=\{(1,4)\}$ với $t=1/2$ [tính lại ✓] | M1, M2 |
| 06.2 | 06.3 (b) | 2 | $P_{2,2}$, $P_{4,1}$ tại $s=1/4$, $2/3$ | $31/256$, $56/81$; $175/256$, $80/81$ [tính lại ✓] | M2 |
| 06.3 | 06.3 (a) | 3 | chọn $(20,5)$ hay $(10,10)$ khi ưu tiên tránh bỏ sót ở $0{,}8$ hay tránh ứng viên ở $0{,}3$ | bỏ sót $0{,}000356$ so với $0{,}321140$; ứng viên $0{,}047494$ so với $0{,}000059$ [tính lại ✓] | M3 |
| 06.4 | mới (học phần dựng, dữ kiện Mục 3.3) | 3 | kho một triệu tài liệu với $(10,10)$ dưới cùng giả thiết $s\le0{,}1$ ngoài $N$ cặp gần: số ứng viên giả kỳ vọng và xác suất bỏ sót tại $0{,}8$ | $P_{10,10}(0{,}1)\approx1{,}0\cdot10^{-9}$, $\approx500$ ứng viên giả; bỏ sót $0{,}3211$ [tính lại ✓] | M2 |
| 06.5 | 06.5 (a, b, d) | 4 | cosin và góc của $(1,2,-1)$, $(2,1,1)$; Hamming so với vị trí; góc $(1,1,0)$, $(1,0,0)$ | $1/2$ và $60^\circ$; $45^\circ$ [tính lại ✓] | M6 |
| 06.6 | 06.6, 06.7 | 4 | bảo đảm của họ $(0{,}3;0{,}6;0{,}7;0{,}4)$ tại $0{,}2$, $0{,}5$, $0{,}8$; ghép đồng thời 2 rồi ít nhất một 2 | $\ge0{,}7$; không cận; $\le0{,}4$; $(0{,}3;0{,}6;0{,}7399;0{,}2944)$ [tính lại ✓] | M4 |
| 06.7 | 06.8 | 5 | $11001$, $10011$, họ chọn tọa độ, ghép đồng thời 2 | $3/5$, $9/25$ [tính lại ✓] | M4, M6 |
| 06.8 | 06.9 | 5 | $(1,0)$, $(-1,1)$: xác suất cùng dấu, điều kiện dùng công thức | $\theta=3\pi/4$, $1/4$ [tính lại ✓] | M5 |
| 06.9 | 06.10 | 5 | họ chiếu có dịch $a=2$: $\ell=0{,}5$; $0<\ell<a$; cặp cách $5$ | $0{,}75$; không chắc chung thùng; $\le1/3$ vì $5\ge2a$ (nhãn "Bước 2" trong lời giải cũ đổi thành "phần cặp xa của chứng minh Định lý 06.34") [tính lại ✓] | M6 |
| 06.10 | 06.11 | 5 | $10^6$ véc-tơ, $D=1000$, $m=200$ hàm siêu phẳng: phép nhân, số lưu pháp tuyến, bit chữ ký | $2\cdot10^{11}$; $2\cdot10^5$; $2\cdot10^8$ bit [tính lại ✓] | M2, M6 |

Bài tập cũ 06.1 thành câu hỏi tự kiểm tra Mục 1; 06.12–06.14 cũ bỏ (mục 7.2). Mục 1 không bài tập cuối mục.

### 11.2 `exercises.md` (đánh số tiếp từ 06.11; khuôn Bài 10: Mức nhận biết, Mức tính toán hoặc chứng minh, Mức vận dụng, Thực hành; BT-DSFA-4, BT-DSFA-5)

| Số mới | Cũ | Mức | Bài MMDS (mục, trang in, đã kiểm trong PDF) | Mục, mục tiêu | Lời giải để kiểm |
|---|---|---|---|---|---|
| 06.11 | 06.16 | nhận biết | 3.5.2, §3.5.7, tr.102 | 4.1; M6 | $L_1=10$, $L_2=\sqrt{34}\approx5{,}831$ [tính lại ✓] |
| 06.12 | 06.15 | nhận biết | 3.5.4, tr.102 | 4.1; M4 | $2/5$; $1$ [tính lại ✓] |
| 06.13 | 06.17 | nhận biết | 3.5.5, tr.102 | 4.1; M5 | $-1/2$ ($120^\circ$); $1$ ($0^\circ$); $-13/41$ ($\approx108{,}49^\circ$); $1/2$ ($60^\circ$) [tính lại ✓] |
| 06.14 | mới | nhận biết | 3.5.10, tr.103 | 4.1, 5.1; M6 | $4,3,3,3,5,2$ theo thứ tự sáu cặp [tính lại ✓] |
| 06.15 | 06.20 | tính toán | 3.4.1, §3.4.4, tr.96 | 2.3; M2 | **(trên lớp)**; ví dụ $(r,b)=(3,10)$: $0{,}0100;\ 0{,}0772;\ 0{,}2394;\ 0{,}4839;\ 0{,}7369;\ 0{,}9123;\ 0{,}9850;\ 0{,}9992;\ 1{,}0000$ [tính lại ✓] |
| 06.16 | 06.21 | tính toán | 3.4.2 (!), tr.96 | 3.1; M3 | **(trên lớp)**; $s_{1/2}$ so với $(1/b)^{1/r}$: $0{,}4061/0{,}4642$; $0{,}5694/0{,}6070$; $0{,}4244/0{,}4573$ [tính lại ✓] |
| 06.17 | 06.22 | tính toán | 3.6.1, §3.6.4, tr.108 | 4.4; M4 | **(trên lớp)**; bốn công thức, ví dụ (a) $1-(1-p^2)^3$, (b) $(1-(1-p)^3)^2$ |
| 06.18 | 06.23 | tính toán | 3.7.1, §3.7.6, tr.113 | 5.1; M6 | vị trí trùng: $\{3,4\},\{1,3,5\},\{1,5,6\},\{2,3,6\},\{2\},\{1,2,4,5\}$ [tính lại ✓] |
| 06.19 | 06.24 | tính toán | 3.7.2, tr.113–114 | 5.2; M5 | **(trên lớp)**; chữ ký $(+,+,+,+)$, $(-,+,-,+)$, $(+,-,+,-)$; ước lượng $90^\circ,90^\circ,180^\circ$; thật $74{,}97^\circ,105{,}03^\circ,180^\circ$ [tính lại ✓] |
| 06.20 | 06.25 | tính toán | 3.7.5 (a–c), tr.114 | 5.3; M6 | **(trên lớp)**; $a=1$: trục 1 $(1,0,4)$, trục 2 $(2,2,3)$, trục 3 $(3,4,2)$, ứng viên $\{(1,2)\}$; $a=2$: $(0,0,2)$, $(1,1,1)$, $(1,2,1)$, ứng viên cả ba cặp [tính lại ✓] |
| 06.21 | 06.19 | chứng minh | 3.5.1 (!), tr.101–102 | 1.2, 4.1; M6 | max: không; $\lvert x-y\rvert$: có; tổng: không |
| 06.22 | mới | chứng minh | 3.5.6 (!), tr.102 | 4.1, 5.2; M5 | tích vô hướng của hai véc-tơ 0/1 không âm nên góc $\le90^\circ$ (véc-tơ khác 0) |
| 06.23 | 06.18 | tính toán | 3.5.7, tr.102 | đọc thêm; không mục tiêu | đánh dấu "đọc thêm" trong tiêu đề; dãy con chung $4,5,3$, khoảng cách $4,5,6$ [tính lại ✓] |
| 06.24 | mới | vận dụng | 3.4.4 (!), tr.96 | 2.2; M1 | MapReduce: Map phát $((j,z_{j,c}),c)$, Reduce phát cặp của một thùng; công việc hai: gom theo cột $i$ các $j>i$; dòng "**Nhắc lại:**" dẫn Định nghĩa 02.8, 02.9, 02.10 (không dẫn Thuật toán 02.11) [B02 mới] |
| 06.25 | 06.29 | vận dụng | 3.7.3, tr.114 | 5.2; M5 | 16 pháp tuyến: $67{,}5^\circ$, $112{,}5^\circ$, $157{,}5^\circ$ so với $74{,}97^\circ$, $105{,}03^\circ$, $180^\circ$ ($\operatorname{sign}(0)=+1$; 4, 4, 2 pháp tuyến cho tích bằng 0) [tính lại ✓] |
| 06.26 | 06.26 | vận dụng | 3.7.5 (d) (!), tr.114 | 5.3; M6 | theo lời giải cũ đã rà |
| 06.27 | 06.27 | vận dụng | 3.8.1, §3.8.7, tr.121 | Tình huống 06.1; không gán mục tiêu (hàng "Tình huống áp dụng") | $\mathbb E\lvert\Delta\rvert=3{,}3$; $f=(3{,}3-2)/(3{,}3-0{,}1)=13/32$ [tính lại ✓] |
| 06.28 | 06.28 | vận dụng | 3.8.2, tr.121 | Tình huống 06.2; M4 | **(trên lớp)**; OR 2048: dương giả $0{,}1228$, bỏ sót $0{,}000224$; AND hai nhóm: $0{,}004024$, $0{,}02968$ [tính lại ✓] |
| 06.29 | 06.30 | vận dụng | 3.8.5 (!), tr.122 | Tình huống 06.2; M4 | $n=1030$, tổng $\approx0{,}07838$ [tính lại ✓] |
| 06.30 | mới | Thực hành | 3.4.1–3.4.2, tr.96, chạy bằng `duong_xac_suat`, `nguong_mot_nua`, `chon_so_dai` | 3; M2, M3 | so với lời giải tay 06.15–06.16 |
| 06.31 | mới | Thực hành | 3.7.3, tr.114, chạy bằng `chu_ky_dau`, `uoc_luong_goc` | 5.2; M5 | so với 06.25; đổi quy ước $\operatorname{sign}(0)$ và đếm lại |

Không dùng: 3.4.3 (!) (cần xấp xỉ của MMDS §1.3.5, ngoài học phần); 3.5.3 (!!); 3.5.8–3.5.9 (!) (phép thay và đổi chỗ, ngoài đọc thêm); 3.6.2 (điểm bất động: thân bài không định nghĩa); 3.6.3 (!), 3.6.4 (!!) (độ dốc cực đại, ngoài mục tiêu); 3.7.4 (!, !!); 3.8.3 (cùng dạng 3.8.2 và 3.8.5); 3.8.4 (cùng số liệu Tình huống 06.2). Bài trộn (BT9): 06.24 dùng lại Bài 02; câu hỏi ôn cuối chương nối Ví dụ 05.2 với Mục 3.3.

### 11.3 Mục tiêu → bài tập (BT-DSFA-7; chép đúng bảng "Mục tiêu và bài tập" của `exercises.md`)

| Mục tiêu học tập của ghi chú | Bài tập trong ghi chú | Bài tập trong `exercises.md` |
|---|---|---|
| M1. Lập vết phân dải chữ ký và xác minh ứng viên (Mục 2) | 06.1 | 06.24 |
| M2. Tính xác suất, số ứng viên và chi phí (Mục 2, 3) | 06.1, 06.2, 06.4, 06.10 | 06.15, 06.30 |
| M3. Chọn số dải và số hàng theo ngưỡng (Mục 3) | 06.3 | 06.16, 06.30 |
| M4. Tính bộ tham số của họ sau phép ghép (Mục 4) | 06.6, 06.7 | 06.12, 06.17, 06.28, 06.29 |
| M5. Chứng minh xác suất cùng dấu theo góc giữa hai véc-tơ (Mục 5) | 06.8 | 06.13, 06.19, 06.22, 06.25, 06.31 (bài tính theo Định lý 06.30; MMDS không có bài chứng minh định lý, phần chứng minh dựa vào chứng minh trong ghi chú và câu hỏi tự kiểm tra Mục 5, BT9) |
| M6. Chọn họ băm theo độ đo của dữ liệu (Mục 5) | 06.5, 06.7, 06.9, 06.10 | 06.11, 06.14, 06.18, 06.20, 06.21, 06.26 |
| Tình huống áp dụng: đối sánh hồ sơ (Tình huống 06.1) | — | 06.27 |
| Đọc thêm: khoảng cách chỉnh sửa | — | 06.23 |

Gán theo nội dung bài, không theo mục (báo cáo bài tập 2026-12-23): 06.11, 06.21 sang M6 (nhận ra và tính độ đo trước khi chọn họ); 06.13, 06.22 sang M5; 06.25 chỉ M5; 06.27 không gán mục tiêu.

### 11.4 Recitation (13 trang, BT-DSFA-11; bài lấy từ `exercises.md`)

Trang tiêu đề; MMDS 3.4.1–3.4.2 = Bài tập 06.15–06.16 (đề; bảng ba cấu hình; ngưỡng một nửa so với xấp xỉ: 3 trang); MMDS 3.6.1 = Bài tập 06.17 (đề; bốn công thức và giá trị tại $p=0{,}8$, $0{,}4$: 2 trang); MMDS 3.7.2 = Bài tập 06.19 (đề; tích vô hướng và chữ ký; góc ước lượng so với thật: 3 trang); MMDS 3.7.5 (a–c) = Bài tập 06.20 (đề; bảng thùng hai giá trị $a$: 2 trang); MMDS 3.8.2 = Bài tập 06.28 (đề và bảng hai cách ghép: 1 trang); trang "Bài tập về nhà" (bảng `Mục | Bài tập`, sáu bài trên lớp ghi "(trên lớp)"). $1+3+2+3+2+1+1=13$. So với bản cũ (3.4.1, 3.4.2, 3.6.1, 3.7.1, 3.7.2, 3.7.5 a–c, 3.8.2): bỏ 3.7.1 (Bài tập 06.18, để tự học) để giữ trần 14. Danh sách bài trên lớp khớp đoạn mở `exercises.md`: 06.15, 06.16, 06.17, 06.19, 06.20, 06.28.

## 12. Câu hỏi mở cho điều phối viên (mỗi câu có phương án đề xuất)

- **Q1. Thuật ngữ "băm nhạy cảm cục bộ" hay "băm nhạy cảm theo tính cục bộ".** Ghi chú Bài 01 và ghi chú Bài 06 cũ viết "theo tính cục bộ"; `index.html` (thẻ Bài 6), dàn ý Bài 07 và giao việc viết "cục bộ". Đề xuất: "băm nhạy cảm cục bộ (locality-sensitive hashing, LSH)" trong Bài 06 và các bài dựng lại sau; Bài 01 giữ tới đợt sửa có nhật ký; ghi một dòng vào `NGUYEN-TAC-HOC-PHAN.md` (phiên điều phối). Phương án khác: giữ "theo tính cục bộ" cho thống nhất với Bài 01, đổi tên thẻ trên `index.html`.
- **Q2. Hai hay ba bài toán.** Đề xuất: hai (mục 0); ba ứng dụng §3.8 thành bảng ứng dụng và tình huống. Phương án khác: bài toán 3 "đối sánh khi hàm băm cố định" (đối sánh hồ sơ, vân tay) với cặp mạch thứ ba: vượt trần 72 trang và lặp Thuật toán 06.23.
- **Q3. Chữ ký bốn hàng lộ lời giải Bài tập 05.13 [B05 mới] (MMDS 3.3.2).** Đề xuất: dùng (Bài 05 đứng trước; chạy tay $r=2$ cho thấy cả ghép đồng thời trong dải lẫn ghép ít nhất một giữa các dải). Phương án khác: giữ hai hàng của Ví dụ 05.14 với $b=2$, $r=1$ như bản cũ, chấp nhận chạy tay không có "trùng cả dải".
- **Q4. Số hiệu đổi làm hỏng dẫn chiếu ở Bài 07, 08, 09** (mục 7.3). Đề xuất: không sửa trong đợt Bài 06; Bài 07–09 dùng bảng 7.3 khi được dựng lại theo NT-DSFA-16 (cùng đợt, sau Bài 06), kể cả câu "Theo Bài 06, … truy vấn" của Bài 07 (trỏ Tình huống 06.2) và câu "bốn bước" của Bài 08. Phương án khác: giữ số cũ cho các kết quả bị dẫn — trái GC19.
- **Q5. Bỏ bản tin gần trùng (§3.8.6) khỏi thân bài.** Đề xuất: bỏ (shingle theo từ dừng đã ở đọc thêm Bài 05; con số $0{,}75$, $0{,}25$ của sách là giả định, không đo); giữ một dòng ở U1. Phương án khác: giữ làm tình huống thứ tư (≈ 300 từ, vẫn dưới 16 000 nếu cắt ghép tầng).
- **Q6. Khoảng cách chỉnh sửa vào đọc thêm.** Đề xuất: đọc thêm (MMDS không có họ nhạy cảm cho nó; không mục tiêu nào cần). Phương án khác: thân Mục 4.1 (+≈ 350 từ, một hàng trong bảng bốn độ đo của deck thành năm).
- **Q7. Thêm mã giả `CHỌN-SỐ-DẢI`** (sách chỉ mô tả bằng lời ở §3.4.3 bước 4). Đề xuất: thêm, vì cải tiến cần một thao tác chạy tay được (Ví dụ 06.8) và tiêu chí đối chiếu được với datasketch, CS246b tr.33–34. Phương án khác: chỉ Mệnh đề 06.12 và một bảng, không mã giả (mạch 3 còn ≈ 8 trang).
- **Q8. Bài tập cuối mục 06.4 mới do học phần dựng** (MMDS không có bài kỳ vọng số ứng viên). Đề xuất: giữ (như dàn ý Bài 05 có bài học phần dựng, BT-DSFA-1 chỉ ràng buộc `exercises.md`). Phương án khác: chuyển thành câu hỏi tự kiểm tra Mục 3.
- **Q9. Nguồn ngoài giáo trình** (datasketch, Spark MLlib, FAISS, Lee và cộng sự 2022) chỉ ở đoạn ứng dụng và ba khối "Trong thực hành". Đề xuất: giữ, không số liệu hiệu năng; tài liệu tham khảo ghi URL và ngày truy cập 2026-12-23.

## 13. Hình SVG (NT29, NT30; nhãn ≤ 5 âm tiết, đo phông thật — bài học Bài 13)

Bộ sinh hình có sẵn: `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-06/generate_svg.py` (sửa nhãn và số tại đó, không sửa tay SVG); hình có sẵn trong `2627-1/img/lec-06/` dùng lại khi đúng số mới, thuật ngữ mới và dấu phẩy thập phân (hai ngoại lệ cũ `xac-suat-phan-dai.svg` dấu chấm, `mien-gan-xa.svg` nhãn nhỏ: sửa, không giữ ngoại lệ).

| # | Hình | Dùng ở | Có sẵn |
|---|---|---|---|
| H1 | cấu trúc chương: chữ ký hoặc dữ liệu với độ đo → bộ tạo ứng viên → xác minh → kết quả; hai nhánh bài toán | 1; mạch 1 | `quy-trinh-cap.svg` (sửa) |
| H2 | năm cột, dải ba hàng, cột 2 và 4 chung thùng (Hình 3.7) | 2.1; mạch 2 | `phan-dai-chu-ky.svg` |
| H3 | hai bảng băm của chạy tay $b=2$, $r=2$ trên bốn tập đặc trưng; thùng $\{1,4\}$ tô đậm | 2.2; mạch 2 | mới |
| H4 | một dải $s^r$ → không dải nào $(1-s^r)^b$ → biến cố bù (ý tưởng chứng minh) | 2.3; mạch 2 | mới |
| H5 | hai đường xác suất $(20,5)$, $(10,10)$, đánh dấu $s_{1/2}$ và $t$ | 3.1; mạch 3 | `xac-suat-phan-dai.svg` (sửa dấu phẩy) |
| H6 | miền gần, miền giữa, miền xa của họ nhạy cảm (Hình 3.10) | 4.2; mạch 4 | `mien-gan-xa.svg` (sửa nhãn) |
| H7 | hai đường sau ghép 16 hàm (Hình 3.11, 3.12) và đường chéo $p$ | 4.3; mạch 4 | `ghep-and-or.svg` |
| H8 | mặt phẳng chứa $x$, $y$; vết siêu phẳng tách và không tách (Hình 3.13) | 5.2; mạch 5 | `goc-tach-sieu-phang.svg` |
| H9 | bảng dấu ba pháp tuyến cho $x$, $y$ | 5.2; mạch 5 | `phap-tuyen-dau.svg` (kiểm khớp Ví dụ 06.15) |
| H10 | đường thẳng chia thùng độ dài $a$, dịch $\delta$; hai điểm và hình chiếu (Hình 3.14) | 5.3; mạch 5 | `chia-khoang-dich.svg`, `hinh-chieu-euclid.svg` (storyboard chọn một hoặc hai) |
| H11 | phép thử vân tay: ba ô, hai cấu trúc OR và AND | Tình huống 06.2; Tổng kết | `phep-thu-van-tay.svg` |
| — | ba trường khóa của hồ sơ | Tình huống 06.1 (chỉ ghi chú) | `khoa-thuc-the.svg` |
| — | chuẩn $L_1$, $L_2$, $L_\infty$ trên $(2,7)$, $(6,4)$ | 4.1 (chỉ ghi chú nếu còn ngân sách) | `chuan-vector.svg` |
| — | ba họ theo độ đo | mạch 5 trang tiêu đề hoặc bỏ | `ho-bam-theo-do-do.svg` (người soạn kiểm nội dung) |

Hình mới H3, H4 thêm vào `generate_svg.py`. Mỗi mạch nội dung có ít nhất một hình (NT29).

## 14. Rủi ro

| # | Rủi ro | Cách xử lý |
|---|---|---|
| R1 | deck vượt 72 (mạch 2 và 5 dài) | storyboard đếm trước; cắt theo thứ tự ở mục 4.3 |
| R2 | ghi chú vượt 16 000 từ | ngân sách 7.1; `note_checks.py` sau mỗi mục; thứ tự cắt ở 7.1; không cắt chứng minh |
| R3 | số Bài 05 đổi khi ghi chú Bài 05 mới được duyệt | dấu [B05 mới]; `grep` trước khi nộp; đối chiếu bảng 7.3 của dàn ý Bài 05 |
| R4 | bài sau dẫn số cũ của Bài 06 | bảng 7.3; Q4 |
| R5 | lấn sang Bài 07 (truy vấn hàng xóm gần, HNSW, PQ, `approxNearestNeighbors`) | Bài 06 chỉ bài toán cặp; truy vấn chỉ ở Tình huống 06.2 theo MMDS §3.8.5; không nhắc HNSW, PQ |
| R6 | viết "nhanh hơn $k$ lần" không có cận | chỉ nêu số đếm được ($Q$, $K$, số phép Jaccard; $10^8$ so với $5\cdot10^{11}$ dưới giả thiết ghi rõ); bài học Bài 12–13 |
| R7 | chép câu sai hay làm tròn của MMDS | 8.2 a–k; thân bài chỉ phát biểu đúng |
| R8 | nhầm vai $b$, $r$ khi dẫn NearDup | 8.2 c; Nhận xét 06.15 viết theo ký hiệu ghi chú, nêu rõ bài báo đổi vai |
| R9 | lộ lời giải bài tập sách trong thân bài (3.7.5 đủ ba trục, 3.7.2, 3.8.2) | Ví dụ 06.16 chỉ trục 1, $a=1$; Ví dụ 06.15 dùng véc-tơ của Ví dụ 3.22, không của Bài 3.7.2; Tình huống 06.2 chỉ OR 1024 và AND hai nhóm |
| R10 | nhãn "Bước k" lọt vào chứng minh hay lời giải (bản cũ có ở Mệnh đề 06.5, Định lý 06.7, 06.32, 06.36, Bài tập 06.10) | đổi thành nhãn nội dung; `grep -n 'Bước [0-9]'` trước khi nộp |
| R11 | nhãn hình tràn ở 390 px; dấu chấm thập phân trong SVG cũ | đo phông thật khi sinh hình; sửa trong `generate_svg.py` |
| R12 | phiên khác đang sửa Bài 02–05, 12, 13 | không chạm tệp của chúng, `lecture-course.css`, `index.html`, `NGUYEN-TAC-*.md` (Q1 đề xuất cho điều phối viên) |
| R13 | câu điều hướng sang Bài 07 | GC-DSFA-16: ví dụ và tình huống dừng ở con số; chỉ trang Tổng kết của deck có một dòng nối Bài 07 theo `source.md` |
| R14 | lời giải sách tự viết sai (MMDS không có lời giải chính thức) | mọi số ở 11.1–11.2 đã tính lại; vai rà toán kiểm bằng `check_practice.py` |
