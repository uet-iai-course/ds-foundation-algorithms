# Bài 08: Dòng dữ liệu: mô hình, lấy mẫu và lọc — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 08 (bản cũ còn trong git). Ghi chú cũ `materials/lec-08/lecture-note.md` (26 476 từ phần chữ, 124 từ mã; đếm bằng `chk-dem.py`) và `exercises.md` cũ là nguồn nội dung được giữ có chọn lọc theo §7; trang chiếu cũ không dùng làm nguồn.
>
> Căn cứ: `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-6–16 với "Bố cục mạch" của NT-DSFA-14, VP-DSFA-1–10), `NGUYEN-TAC-GHI-CHU.md` GC1–GC30, `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25, `NGUYEN-TAC-BAI-TAP.md`, `AGENTS.md` mục "Tham số trang chiếu của học phần"; `sources/source.md` (hàng Bài 8; "Bài 8 → Bài 12: Bloom Filter đã dạy ở Bài 8, không dạy lại"; Bài 9 = MMDS §4.4–4.7); `sources/reference-slides/README.md` hàng 8; khuôn `planning/lec-13/outline.md`; phản hồi tác giả còn hiệu lực trong `planning/lec-08/review-log.md` (mỗi mạch mở bằng trang bài toán có hình; nêu động lực và khó khăn chính; nói rõ "giữ" và "bỏ" nghĩa là gì; mạch lấy mẫu theo khóa cần giải thích kỹ; bài tập tự dựng thay bằng BHK §6.6, quyết định 2026-11-11) và `danh-gia-giang-day.md` (bài toán thật → lời giải đơn giản nhưng không hợp → ý tưởng → chứng minh → chi phí → ứng dụng).
>
> Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3, Chương 4 (`sources/textbooks/mmds/ch4-mining-data-streams.pdf`, trang in 131–162; đã trích bằng `pdftotext`, số trang dưới đây đối chiếu trong tệp). **BHK** = Blum, Hopcroft, Kannan, *Foundations of Data Science* (`sources/textbooks/foundations-of-data-science-blum-hopcroft-kannan.pdf`; §6.1 tr. 181, §6.6 Exercises tr. 204). **S1, S2** = slide MMDS `ch04-streams1.pdf`, `ch04-streams2.pdf`; **CS246-16** = `stanford-cs246/16-streams.pdf` (2026); **CS246-17** = `stanford-cs246-2017/streams-2.pdf`. "tr. X" là trang in của sách hoặc số trang PDF của slide.
>
> Quy ước: mọi con số ví dụ có dấu **[tính lại ✓]** đã được tính lại bằng `/tmp/claude-1000/s/763206321260/scratchpad/lec08/chk-so.py` (Python, phân số chính xác hoặc liệt kê hết kết cục khi có thể). "Bước k" là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → giả mã → cài đặt → đánh giá → cải tiến → bài tập); không bao giờ xuất hiện trong chữ sinh viên đọc (GC-DSFA-16).
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1 + I.2, NT-DSFA-16).

## 0. Tóm tắt quyết định

| Hạng mục | Quyết định | Lý do |
|---|---|---|
| Số bài toán | **Hai**: (B1) lấy mẫu dòng để trả lời câu hỏi theo một đơn vị thống kê (người dùng); (B2) lọc thành viên theo một tập lớn hơn bộ nhớ | Đúng hai bài toán Bài 01 Mục 2.2 đã đặt (Ví dụ 01.4 và bài toán lọc thư); phương án ba bài toán (tách "mẫu cỡ cố định") làm mỗi bài toán chỉ có cải tiến mỏng; mẫu cỡ cố định là giới hạn của thuật toán chính B1 nên đặt làm cải tiến |
| Thuật toán chính B1 | **LẤY-MẪU-THEO-KHÓA** (Thuật toán 08.9): giữ bộ khi $h(\kappa)<a$ | Trả lời đúng thống kê trên từng khóa được giữ (Mệnh đề 08.10), một phép băm mỗi bộ, không cần bảng nhãn, nhất quán giữa các máy; lời giải đơn giản không hợp (lấy mẫu từng bộ) chỉ là bước "ví dụ/tính chất" |
| Chuỗi cải tiến B1 | (G1) Hệ quả 08.12: cỡ mẫu kỳ vọng $ar/b$ tăng tuyến tính theo $r$ → **ngưỡng giảm dần** (Thuật toán 08.13) giữ mẫu dưới ngân sách $G$. (G2) Ngưỡng giảm dần vẫn chọn theo khóa: một khóa có hơn $G$ bộ không bao giờ ở lại, các bộ có xác suất có mặt khác nhau, cỡ mẫu dao động dưới $G$ (Ví dụ 08.8: với $G=3$, sau năm bộ mẫu chỉ còn ba bộ của An [tính lại ✓]) → **lấy mẫu hồ chứa** (Thuật toán 08.16) đổi đơn vị sang vị trí: đúng $s$ phần tử, mỗi phần tử có mặt với xác suất $s/r$. (G3) Hồ chứa làm vỡ các bộ của một khóa (Bài tập 08.4: 10 bộ của An, hồ 100 ô trên 1 000 bộ, không bộ nào ở lại với xác suất $\approx0{,}347$ [tính lại ✓]) → khi câu hỏi theo khóa, quay về mẫu theo khóa: bảng chọn trong Tổng kết | Mỗi bước có một giới hạn đánh số mở bước sau (NT-DSFA-14 bước 9) |
| Thuật toán chính B2 | **Bộ lọc Bloom**: XÂY-BLOOM (Thuật toán 08.23) + KIỂM-TRA-BLOOM (Thuật toán 08.24) | Không âm giả (Định lý 08.25), $n$ bit cho $m$ khóa; bước "lời giải đơn giản" là mảng bit một hàm băm ($k=1$, dương giả $0{,}1175$ trên 8 bit mỗi khóa [tính lại ✓]) |
| Chuỗi cải tiến B2 | (G4) Một hàm băm cho dương giả $0{,}1175$; thêm hàm băm giảm dương giả tới khi mật độ bit 1 quá cao (Ví dụ 08.15, CS246-16 tr. 32) → **số hàm băm tối ưu** $k^*=(n/m)\ln 2$ (Định lý 08.28) và **CHỌN-K** nguyên (Hệ quả 08.29). (G5) Đặt $\beta=n/m$ theo $k^*$ vẫn để ngỏ câu hỏi ngược: cần bao nhiêu bit mỗi khóa cho một tỷ lệ dương giả mục tiêu $p_0$ → **ĐỊNH-CỠ-BLOOM** (Mệnh đề 08.31, Thuật toán 08.32). (G6) Bộ lọc không gỡ được khóa (Tình huống 08.3, giả thiết bị vi phạm) — ngoài phạm vi, chỉ nêu giới hạn | Cassandra và RocksDB cấu hình bộ lọc bằng tỷ lệ dương giả hoặc số bit mỗi khóa (§2.2), nên định cỡ là bước thực hành thật |
| Thuật toán phụ trợ | Thuật toán 08.2 GIÁ-TRỊ-LỚN-NHẤT (khuôn KHỞI-TẠO/CẬP-NHẬT/TRẢ-LỜI của mọi thuật toán dòng); LẤY-MẪU-TỪNG-BỘ (lời giải đơn giản của B1, chỉ trong mã và Mệnh đề 08.6); bộ lọc chia mảng (MMDS Ex 4.3.2) chỉ ở `exercises.md` | Phụ trợ có vòng rút gọn |
| Ví dụ xuyên suốt | Giữ của ghi chú cũ (VP-DSFA-6): dòng cảm biến 8 số $1,5,2,7,4,0,3,5$ (Mục 1); năm bộ An, Bình, An, An, Chi với mã băm $0,7,0,0,4$ (Mục 2–3); dòng mười phần tử $a,x,c,y,z,k,c,d,e,g$ với $s=2$ (Mục 3, MMDS S1 tr. 18); mảng 11 bit với $S=\{25,159,585\}$ (Mục 4, CS246-17 tr. 5–8); danh sách $10^9$ địa chỉ, $8\cdot10^9$ bit (Mục 4–5, MMDS §4.3.1) | Tất cả tính tay được; con số lớn chỉ dùng ở tình huống |
| Độ dài dự kiến | **≈ 15 700 từ** phần chữ (mã gập tính riêng ≈ 230 dòng); từ 26 476 cắt ≈ 41% (§7.1) | GC30, GC-DSFA-6, NT-DSFA-16 |
| Trang chiếu dự kiến | **70 trang giảng + 12 trang recitation** (≤ 72 + 14) trong 6 mạch (§4) | NT-DSFA-16 |
| Số hiệu | **Giữ nguyên** số hiệu `08.1`–`08.3`, `08.6`, `08.8`–`08.30` của khối có tên với cùng nội dung; `08.4`, `08.5` (hai nhận xét cũ của Mục 1) thành hai định nghĩa bài toán; `08.7` giữ số, nội dung mới; `08.31` (nhận xét cũ) thành Mệnh đề định cỡ, thêm `08.32` (ĐỊNH-CỠ-BLOOM), `08.33` (Trong thực hành); Ví dụ đánh lại; "Mục 1.4" cũ (số bit bộ đếm) thành **Mục 1.3**; bảng §7.3 | Bài 09–13 trích 08.1, 08.3, 08.10, 08.16, 08.17, 08.22, 08.25, 08.26, 08.29; giữ số giảm việc dò chéo |

## 1. Tên bài, câu hỏi trung tâm, đối tượng của đoạn mở

### 1.1 Tên bài (VP-DSFA-10)

- Ghi chú: `# Bài 08 — Dòng dữ liệu: mô hình, lấy mẫu và lọc`. Trang chiếu giữ tên tệp `lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` (NT-DSFA-16 g).
- Tên riêng giữ: **Bloom** (tên người, Burton H. Bloom; "bộ lọc Bloom", không "Bloom filter" trong tiêu đề), lý do ở §5.
- Tên mục và tên mạch dùng tiếng Việt trước: "bộ lọc Bloom", "lấy mẫu hồ chứa" (reservoir sampling), "lấy mẫu theo khóa".

### 1.2 Câu hỏi trung tâm (VP25: chỉ dùng từ sinh viên đã có sau Bài 01; một ý; `no-ai-slop` Edit khi vào ghi chú)

> Khi mỗi bản ghi chỉ được đọc một lần, cần giữ lại trạng thái nào để trả lời hai yêu cầu này? (sau câu nêu hai yêu cầu: đo tỷ lệ lặp, lọc thư theo $10^9$ địa chỉ với 1 GB)

(Biên tập v1, 2026-12-23: rút còn một ý theo quyết định 13.)

Luận đề trang bìa (NT11, ≤ 22 âm tiết, đếm 17): "Chọn đúng đơn vị lấy mẫu và chấp nhận sai một phía để dòng vừa bộ nhớ." Các từ "đơn vị lấy mẫu", "sai một phía" đã có ở Bài 01 (Ví dụ 01.4 và bảng nhóm bài Mục 4.1: "đơn vị mẫu, trạng thái, sai số một phía").

### 1.3 Đối tượng của đoạn mở (GC-DSFA-2: ba đến năm đối tượng chính)

1. thuật toán dòng một lượt: trạng thái, phép cập nhật, phép trả lời, chi phí theo phần tử;
2. mẫu theo khóa với ngưỡng băm $h(\kappa)<a$;
3. ngưỡng giảm dần dưới ngân sách $G$ và hồ chứa $s$ ô;
4. bộ lọc Bloom: mảng $n$ bit, $k$ hàm băm, dương giả nhưng không âm giả;
5. số hàm băm tối ưu và số bit mỗi khóa cho một tỷ lệ dương giả mục tiêu.

## 2. Hai bài toán (bước 1–4)

### 2.1 Bài toán B1: lấy mẫu dòng theo đơn vị thống kê (Định nghĩa 08.4, Mục 1.4)

- **Đầu vào.** Dòng bộ $x_1,x_2,\ldots$; mỗi bộ có một **khóa** $\kappa(x_r)$ là đơn vị của câu hỏi (người dùng trong bộ (người dùng, truy vấn, thời điểm)); tỷ lệ mẫu $a/b$ hoặc ngân sách $G$ bộ.
- **Đầu ra.** Sau mỗi $r$, một tập con $W_r$ của $r$ bộ đầu sao cho: (i) **trọn khóa**: với mỗi khóa, hoặc mọi bộ của khóa đã đến nằm trong $W_r$, hoặc không bộ nào; (ii) mỗi khóa được giữ với cùng xác suất $a/b$, không phụ thuộc nội dung các bộ của nó.
- **Giới hạn.** Một lượt; bộ nhớ ngoài mẫu là $O(1)$ từ máy (không bảng theo khóa); thời gian $O(1)$ phép băm mỗi bộ.
- **"Giữ" và "bỏ"** (phản hồi tác giả): giữ = ghi bộ vào kho mẫu trên đĩa/bộ nhớ để truy vấn sau; bỏ = không ghi, bộ không bao giờ đọc lại được.
- **Ví dụ số (Ví dụ 08.3, giữ từ ghi chú cũ).** Ba bộ truy vấn của An: "đồ thị" hai lần và "đệ quy" một lần ($\mu_1=\mu_2=1$; đáp đúng $1/2$). Lấy mẫu từng bộ với $\eta=1/10$: cả hai bản "đồ thị" ở lại với xác suất $1/100$, đúng một bản $18/100$, không bản nào $81/100$ [tính lại ✓]; với điều kiện "đồ thị" xuất hiện trong mẫu, nó xuất hiện hai lần với xác suất $1/19$ [tính lại ✓]. Đầu ra đúng của B1 với $a/b=1/10$: hoặc cả ba bộ của An, hoặc không bộ nào.
- **Tính chất của bài toán** (đặt đầu Mục 2, có chứng minh):
  - (T1) Mệnh đề 08.6 (giữ số hiệu, tổng quát hóa Ví dụ 01.4 theo $\eta$): lấy mẫu từng bộ với xác suất $\eta<1$ cho tỷ số số đếm kỳ vọng $\eta\mu_2/(\mu_1+(2-\eta)\mu_2)$, khác $\mu_2/(\mu_1+\mu_2)$ khi $\mu_2>0$; $\eta=1/10$, $\mu_1=\mu_2=10$ cho $1/29$ [tính lại ✓]; $\eta=1$ cho $1/2$ [tính lại ✓]. Chứng minh: kỳ vọng hai số đếm theo biến chỉ báo.
  - (T2) Nhận xét 08.7 (giữ số hiệu, nội dung mới): nếu mẫu trọn khóa thì mọi thống kê chỉ phụ thuộc các bộ của một khóa (tỷ lệ lặp, số truy vấn) tính trên mẫu bằng đúng giá trị thật của khóa đó; một tiêu chí giữ/bỏ chỉ phụ thuộc khóa thì mẫu trọn khóa. Chứng minh hai dòng trong nhận xét.
- **Ứng dụng thực** (§2.4, U1–U3).

### 2.2 Bài toán B2: lọc thành viên (Định nghĩa 08.5, Mục 1.4)

- **Đầu vào.** Tập khóa $S$ gồm $m$ khóa, biết trước dòng; dòng truy vấn $y_1,y_2,\ldots$.
- **Đầu ra.** Với mỗi $y$: "cho qua" hoặc "loại"; mọi $y\in S$ phải được cho qua; số $y\notin S$ được cho qua càng ít càng tốt (gọi là **dương giả**).
- **Giới hạn.** Bộ nhớ $n$ bit với $n$ nhỏ hơn số bit để lưu $S$; một lượt trên dòng truy vấn; $O(k)$ phép băm mỗi truy vấn; đọc đĩa chỉ để xác minh khóa được cho qua.
- **Ví dụ số (Ví dụ 08.4).** $10^9$ địa chỉ, mỗi địa chỉ ≥ 20 byte: danh sách ≥ $2\cdot10^{10}$ byte = 20 GB; bộ nhớ 1 GB = $8\cdot10^9$ bit (MMDS §4.3.1 tr. 139–140; Bài 01 Mục 2.2). Bản nhỏ tính tay: $S=\{25,159,585\}$, dòng truy vấn $118, 29, 159$; đầu ra đúng: loại, loại, cho qua.
- **Tính chất của bài toán** (đặt đầu Mục 4):
  - (T3) với $n$ nhỏ hơn số bit cần để phân biệt mọi tập $S$, không cấu trúc nào trả lời đúng mọi truy vấn: một lập luận đếm ngắn (số tập $m$ phần tử khác nhau lớn hơn $2^n$ nên hai tập khác nhau cho cùng mảng bit, và một khóa thuộc tập này mà không thuộc tập kia nhận cùng câu trả lời) — chứng minh 4 dòng; dùng để giải thích vì sao phải chấp nhận sai.
  - (T4) chọn hướng sai: âm giả cho thư hợp lệ vào thư rác không sửa được, dương giả sửa được bằng một lần tra đĩa (Nhận xét ngắn trong văn bản, không khối riêng).
- **Ứng dụng thực** (§2.4, U6–U9).

### 2.3 Thuật toán chính, cải tiến và giới hạn nối các bước

| Bài toán | Thuật toán | Vai | Giới hạn đánh số (mở bước sau) |
|---|---|---|---|
| B1 | LẤY-MẪU-TỪNG-BỘ (trong mã, Mệnh đề 08.6) | lời giải đơn giản, không hợp | L0: làm vỡ khóa, tỷ lệ lặp $1/29$ thay vì $1/2$ |
| B1 | bảng nhãn theo khóa (Ví dụ 08.5) | bước ý tưởng | L0': nhớ quyết định của mỗi khóa tốn $10^8\cdot16=1{,}6\cdot10^9$ byte [tính lại ✓] |
| B1 | **LẤY-MẪU-THEO-KHÓA** (08.9) | chính | L1: cỡ mẫu kỳ vọng $ar/b$ tăng theo $r$ (Hệ quả 08.12; Ví dụ 08.7: 200 200 bộ [tính lại ✓]) |
| B1 | LẤY-MẪU-NGƯỠNG-GIẢM (08.13) | cải tiến 1 | L2: đơn vị vẫn là khóa; khóa lớn chiếm ngân sách, khóa có hơn $G$ bộ không ở lại; không có mẫu đều $s$ phần tử |
| B1 | **HỒ-CHỨA** (08.16) | cải tiến 2 | L3: mẫu đều theo vị trí làm vỡ khóa (Bài tập 08.4) |
| B2 | ĐẶT-BIT một hàm băm ($k=1$) | lời giải đơn giản | L4: dương giả $1-e^{-1/8}\approx0{,}1175$ [tính lại ✓] |
| B2 | **XÂY-BLOOM + KIỂM-TRA-BLOOM** (08.23, 08.24) | chính | L5: dương giả phụ thuộc $k$; $k$ quá lớn làm mảng đầy bit 1 ($p(10)\approx0{,}0342$ > $p(6)\approx0{,}0216$ ở 8 bit mỗi khóa [tính lại ✓]) |
| B2 | CHỌN-K (Định lý 08.28, Hệ quả 08.29) | cải tiến 1 | L6: cho $\beta$ thì chọn $k$, nhưng thực hành cho $p_0$ và hỏi $\beta$ |
| B2 | **ĐỊNH-CỠ-BLOOM** (Mệnh đề 08.31, Thuật toán 08.32) | cải tiến 2 | L7: không gỡ khóa được (Tình huống 08.3); ngoài phạm vi |

### 2.4 Ứng dụng thực (bước 3; nguồn kiểm được, đã mở ngày 2026-12-23; mô tả đúng như tài liệu, không con số hiệu năng)

(Biên tập v1 lượt 2, 2026-12-23: ghi chú chỉ giữ một ứng dụng mỗi bài toán, U3 OpenTelemetry cho lấy mẫu và Cassandra/RocksDB cho lọc; Dropwizard nêu ở câu ánh xạ Thuật toán 08.16; U1, U4 và PostgreSQL `bloom` không còn trong ghi chú.)

| Mã | Hệ thống | Vai của thuật toán | Nguồn |
|---|---|---|---|
| U1 | ClickHouse, mệnh đề `SAMPLE` | Lấy mẫu theo khóa lấy mẫu khai báo khi tạo bảng; tài liệu: "Data sampling is a deterministic mechanism", "Sampling works consistently for different tables", và "a sample of user IDs takes rows with the same subset of all the possible user IDs from different tables" — đúng tính nhất quán của Mệnh đề 08.10(a) | https://clickhouse.com/docs/en/sql-reference/statements/select/sample |
| U2 | OpenTelemetry, bộ lấy mẫu `TraceIdRatioBased` | Quyết định giữ một vết (trace) bằng "a deterministic hash of the `TraceId`", nên mọi span con của cùng vết nhận cùng quyết định: khóa là mã vết. Tài liệu đánh dấu bộ lấy mẫu này là cũ, khuyên dùng `ProbabilitySampler`; ghi chú nói đúng trạng thái đó | https://opentelemetry.io/docs/specs/otel/trace/sdk/ (mục "TraceIdRatioBased") |
| U3 | Máy tìm kiếm (giáo trình) | Bộ (người dùng, truy vấn, thời điểm), giữ $1/10$ người dùng bằng băm | MMDS §4.2.1–4.2.2 tr. 136–137; S1 tr. 13–16 |
| U4 | PostgreSQL, lệnh `ANALYZE` | Hàm `acquire_sample_rows`: giai đoạn một chọn tối đa `targrows` khối ngẫu nhiên, giai đoạn hai "uses the Vitter algorithm to create a random sample of targrows rows"; `sampling.c` ghi rõ "Algorithm Z" của Vitter (biến thể hồ chứa bỏ qua nhiều phần tử một lần; chỉ nêu tên, không trình bày) | https://raw.githubusercontent.com/postgres/postgres/master/src/backend/commands/analyze.c (chú thích trên `acquire_sample_rows`); https://doxygen.postgresql.org/sampling_8c_source.html |
| U5 | Dropwizard Metrics, `UniformReservoir` | Histogram giữ một hồ chứa theo "Vitter's Algorithm R" để phân vị đúng cho toàn bộ đời histogram | https://metrics.dropwizard.io/4.2.0/manual/core.html (mục "Uniform Reservoirs") |
| U6 | Apache Cassandra | Một bộ lọc Bloom cho mỗi SSTable "to avoid checking every SSTable data file for the partition being requested"; tham số `bloom_filter_fp_chance` đặt theo bảng, mặc định 0,01 (0,1 với LeveledCompactionStrategy); đổi tham số chỉ có hiệu lực khi SSTable được ghi lại (compaction, `nodetool upgradesstables -a`) — nối với định cỡ (Mục 5) | https://cassandra.apache.org/doc/latest/cassandra/managing/operating/bloom_filters.html |
| U7 | RocksDB | Mỗi tệp SST có một bộ lọc Bloom "used to determine if the file may contain the key"; khóa chắc chắn không có khi một lần dò trả 0; số bit mỗi khóa cấu hình được, tài liệu nêu "9.9 bits per key (1% false positive rate)" cho cài đặt của RocksDB | https://github.com/facebook/rocksdb/wiki/RocksDB-Bloom-Filter |
| U8 | PostgreSQL, phần mở rộng `bloom` (Phụ lục F.6) | Chỉ mục mà mỗi mục là một chữ ký bit; chữ ký "is prone to reporting false positives", nên "index search results must always be rechecked using the actual attribute values from the heap entry"; tham số `length` (mặc định 80 bit) và `col1`… (mặc định 2 bit mỗi cột) | https://www.postgresql.org/docs/current/bloom.html |
| U9 | Lọc thư (giáo trình) | Danh sách $10^9$ địa chỉ cho phép, 1 GB bộ nhớ | MMDS §4.3.1 tr. 139–140; CS246-16 tr. 22–23 |

Không dùng (chưa kiểm được trong phiên này): HBase (trang sách tham khảo bị cắt khi tải), Chrome Safe Browsing (không có tài liệu chính thức hiện hành), Bigtable (bài báo, cần đọc PDF; có thể thêm ở bước viết nếu người viết mở được trang và trích đúng).

## 3. Thuật toán (bước 5–8; GC-DSFA-9, GC29: tên thủ tục viết hoa có gạch nối, trùng tên hàm Python)

### 3.0 Khuôn chung của thuật toán dòng (phụ trợ, vòng rút gọn)

- **Thuật toán 08.2 GIÁ-TRỊ-LỚN-NHẤT** (giữ số hiệu): ba thủ tục KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI là khuôn của Định nghĩa 08.1; mọi thuật toán sau viết theo khuôn này. Chạy tay: Ví dụ 08.2, dòng $1,5,2,7,4,0,3,5$: $M=1,5,5,7,7,7,7,7$; $T=1,6,8,15,19,19,22,27$; trung bình $27/8=3{,}375$ [tính lại ✓]. Bất biến: sau $r$ phần tử $M=\max(x_1..x_r)$ (Mệnh đề 01.12). Chi phí: 1 từ máy, 1 phép so sánh mỗi phần tử.

### 3.1 LẤY-MẪU-THEO-KHÓA (Thuật toán 08.9; chính B1, vòng đầy đủ)

- **Ý tưởng.** Quyết định giữ/bỏ phải là hàm của khóa (Nhận xét 08.7). Bảng nhãn theo khóa làm được nhưng tốn bộ nhớ (Ví dụ 08.5). Thay bảng bằng một hàm băm: cùng khóa luôn cùng số thùng (Định nghĩa 01.8), nên "giữ khi $h(\kappa)<a$" là một bảng nhãn không cần lưu. Tương tự hàm phân phối của MapReduce (Định nghĩa 02.10: cùng khóa tới cùng tác vụ Reduce), nhưng khác ở chỗ chỉ một phần các thùng được giữ.
- **Thủ tục.** TRÍCH-KHÓA$(x)$ → $\kappa$; SO-NGƯỠNG$(\kappa,h,a)$ → đúng khi $h(\kappa)<a$; LẤY-MẪU-THEO-KHÓA$(x_1..;h,a)$: với mỗi bộ, nếu SO-NGƯỠNG(TRÍCH-KHÓA$(x_r)$) thì ghi $x_r$ vào $W$.
- **Họ hàm băm tính tay** (giữ từ ghi chú cũ, đổi "ngăn" thành "thùng"): mã tên An 7, Bình 4, Chi 1; $h_\omega(\text{tên})=(\text{mã}+\omega)\bmod 10$, $\omega$ rút đều trong $\{0..9\}$ một lần trước dòng. Với $\omega=3$: An 0, Bình 7, Chi 4 [tính lại ✓]; với $a=3$, An được giữ đúng khi $\omega\in\{3,4,5\}$, xác suất $3/10$ [tính lại ✓].
- **Chạy tay ngay sau giả mã (Ví dụ 08.6).** Năm bộ An, Bình, An, An, Chi, $\omega=3$: $a=1$ giữ khóa {An}, 3 bộ; $a=5$ giữ {An, Chi}, 4 bộ; $a=8$ giữ {An, Bình, Chi}, 5 bộ [tính lại ✓]. Bảng vết một hàng mỗi bộ: TRÍCH-KHÓA, $h$, SO-NGƯỠNG, $W$.
- **Bất biến.** Sau $r$ bộ, $W_r=\{x_i: i\le r,\ h(\kappa(x_i))<a\}$ (quy nạp trên $r$, Mệnh đề 01.12).
- **Kết quả.** Mệnh đề 08.10 (giữ số hiệu): (a) trọn khóa với mọi hàm băm tất định — chứng minh đầy đủ; (b) nếu $h(\kappa)$ phân phối đều trên $\{0..b-1\}$ với mỗi khóa cố định thì mỗi khóa được giữ với xác suất $a/b$ — chứng minh đầy đủ (với họ $h_\omega$: phép dịch $\omega$ là song ánh trên $\{0..9\}$). Hệ quả 08.12: cỡ mẫu kỳ vọng $ar/b$ (tuyến tính của kỳ vọng). Phản ví dụ giả thiết: hàm băm hằng (mọi khóa cùng giữ hoặc cùng bỏ) — giữ một phản ví dụ, bỏ hai phản ví dụ còn lại.
- **Trường hợp biên.** $a=0$ (mẫu rỗng), $a=b$ (giữ hết); ngưỡng "$\le$" thay "$<$" cho tỷ lệ $(a+1)/b$ (Bài tập 08.3: $21\%$ thay $20\%$ [tính lại ✓]).
- **Chi phí.** Mỗi bộ: 1 phép băm, 1 phép so sánh, ≤ 1 phép ghi; bộ nhớ ngoài mẫu: tham số của hàm băm ($O(1)$ từ máy); kỳ vọng cỡ mẫu $ar/b$ (trung bình theo hàm băm); trường hợp xấu nhất cỡ mẫu $r$ (mọi khóa rơi vào thùng giữ). Không có khái niệm khấu hao.
- **Ví dụ 08.7 (khóa nhiều bộ).** Một khóa có $10^6$ bộ và 1 000 khóa mỗi khóa 1 bộ, tỷ lệ $1/5$: kỳ vọng $200\,200$ bộ [tính lại ✓], nhưng cỡ thực tế là $\ge10^6$ hoặc $\le1\,000$ tùy khóa lớn: kỳ vọng không nói cỡ thật (không trình bày cận trên như giá trị thật).

### 3.2 LẤY-MẪU-NGƯỠNG-GIẢM (Thuật toán 08.13; cải tiến 1 của B1, vòng rút gọn)

- **Giới hạn mở (L1).** Hệ quả 08.12: cỡ mẫu tăng theo $r$; MMDS §4.2.4 tr. 138 ("the sample will grow as more of the stream enters the system").
- **Ý tưởng.** Ngân sách $G$ bộ; ngưỡng $\tau$ hạ dần; khi $|W|>G$, bỏ mọi bộ có mã băm lớn nhất trong mẫu và đặt $\tau$ bằng mã đó trừ 1 (MMDS §4.2.4: hạ ngưỡng có thể nhiều hơn 1 một lần; dùng chỉ mục theo mã băm).
- **Thủ tục.** SO-NGƯỠNG (dùng lại, với "$\le\tau$"), HẠ-NGƯỠNG$(W,\tau)$, LẤY-MẪU-NGƯỠNG-GIẢM$(x;h,G)$.
- **Chạy tay (Ví dụ 08.8).** Năm bộ, mã băm An 0, Bình 7, Chi 4, $\tau_0=9$, $G=3$: sau bộ 3 mẫu {An, Bình, An}, $\tau=9$; bộ 4 làm $|W|=4$, HẠ-NGƯỠNG bỏ Bình, $\tau=6$; bộ 5 (Chi, mã 4) làm $|W|=4$, bỏ Chi, $\tau=3$; cuối cùng {An, An, An}, $\tau=3$ [tính lại ✓].
- **Bất biến (Mệnh đề 08.14, giữ số hiệu).** Sau mỗi bước: $W=\{x_i:i\le r,\ h(\kappa(x_i))\le\tau\}$ và $|W|\le G$; hệ quả: mẫu trọn khóa. Chứng minh quy nạp (khởi tạo, duy trì qua chèn và qua HẠ-NGƯỠNG, kết thúc).
- **Trường hợp biên.** Một khóa có hơn $G$ bộ: ngay khi vượt, mọi bộ của nó bị bỏ và không trở lại ($\tau$ chỉ giảm); mẫu có thể rỗng.
- **Chi phí.** Với chỉ mục có thứ tự theo mã băm: chèn $O(\log G)$; HẠ-NGƯỠNG $O(\log G)$ cộng số bộ bị bỏ (khấu hao: mỗi bộ bị bỏ tối đa một lần, nên tổng phép bỏ ≤ $r$); bộ nhớ $G$ bộ.
- **Tình huống 08.1** dùng thuật toán này (§9).

### 3.3 HỒ-CHỨA (Thuật toán 08.16; cải tiến 2 của B1, vòng gần đầy đủ vì có định lý chính)

- **Giới hạn mở (L2).** Câu hỏi đổi: cần một mẫu đều đúng $s$ phần tử (ví dụ: ước lượng trung vị, chuẩn bị Bài 09); tỷ lệ cố định không giữ được cỡ $s$: Ví dụ 08.9, $s=2$, $\eta=2/5$: $\Pr[N>2]=0{,}31744$ khi $r=5$ và $0{,}580096$ khi $r=7$; kiểm $0{,}3456+0{,}33696+0{,}31744=1$ [tính lại ✓] (MMDS S1 tr. 18 dùng đúng dòng $a,x,c,y,z,k,c,d,e,g$).
- **Ý tưởng.** Phần tử thứ $r$ phải có mặt với xác suất $s/r$; nếu được nhận thì thay một ô đều ngẫu nhiên (MMDS S1 tr. 19; MMDS §4.5.5 dùng hồ chứa trong AMS — chỉ nhắc).
- **Thủ tục.** NẠP-HỒ (ghi $s$ phần tử đầu), RÚT-VỊ-TRÍ$(r)$ → $j$ đều trên $\{1..r\}$, HỒ-CHỨA$(x;s)$: với $r>s$, nếu $j\le s$ thì ô $j\leftarrow x_r$.
- **Chạy tay (Ví dụ 08.10).** $s=2$, dòng $a,x,c,y,z$, $j_3=2$, $j_4=4$, $j_5=1$: $[a,x]\to[a,c]\to[a,c]\to[z,c]$ [tính lại ✓].
- **Kết quả.**
  - Định lý 08.17 (giữ số hiệu): sau $r\ge s$ phần tử, mỗi phần tử có mặt với xác suất $s/r$; chứng minh quy nạp (bất biến xác suất). Kiểm bằng liệt kê $3\cdot4\cdot5=60$ kết cục, $r=5$: mỗi phần tử $2/5$ [tính lại ✓]. Phản ví dụ: rút $j$ phụ thuộc lần trước cho $1/6$ thay vì $1/2$ [tính lại ✓].
  - Mệnh đề 08.18 (giữ số hiệu): mọi tập con cỡ $s$ đồng khả năng $1/\binom{r}{s}$; kiểm $r=4$, $s=2$: 12 kết cục, mỗi cặp 2 lần [tính lại ✓]. Chứng minh quy nạp, rút gọn còn khoảng 120 từ.
  - Mệnh đề 08.19 (giữ số hiệu): kỳ vọng số lần ghi $s+\sum_{i=s+1}^{r}s/i$, nằm giữa $s(1+\ln\frac{r+1}{s+1})$ và $s(1+\ln\frac rs)$. Ví dụ 08.11: $s=100$, $r=10^6$: kỳ vọng $\approx920{,}5$ lần thay, $\approx1\,020{,}5$ lần ghi; hai cận $1\,020{,}0$ và $1\,021{,}0$ [tính lại ✓].
- **Trường hợp biên.** $r\le s$: hồ chứa giữ hết; $s=1$: một phần tử đều (BHK Ex 6.1 câu 1).
- **Chi phí.** Mỗi phần tử: 1 số ngẫu nhiên, ≤ 1 phép ghi; bộ nhớ $s$ phần tử + 1 bộ đếm $r$; kỳ vọng số ghi như trên; trường hợp xấu nhất $r$ phép ghi.
- **Nhận xét 08.20** (biên tập v1: "Hồ chứa không trọn khóa", năm bộ với $s=2$ không bao giờ đủ ba bộ của An) và **Nhận xét 08.21** (Trong thực hành: bộ sinh giả ngẫu nhiên có hạt giống; một hồ chứa mỗi khóa, MMDS tr.150, mất tính trọn khóa với khóa có hơn $s$ bộ). Phép mod $2^{64}$ và thuật toán Z bỏ (GC-DSFA-13).

### 3.4 XÂY-BLOOM và KIỂM-TRA-BLOOM (Thuật toán 08.23, 08.24; chính B2, vòng đầy đủ)

- **Lời giải đơn giản trước (L4).** Một mảng $n$ bit và một hàm băm: đặt $B[h(v)]=1$ cho mọi $v\in S$; cho qua $y$ khi $B[h(y)]=1$ (CS246-16 tr. 24–25). Không âm giả, nhưng với $n/m=8$ có $\approx11{,}75\%$ truy vấn ngoài $S$ được cho qua (Ví dụ 08.15).
- **Ý tưởng.** Dùng $k$ hàm băm: một khóa ngoài $S$ chỉ lọt khi cả $k$ bit của nó đều là 1. Tương tự bảng băm (Định nghĩa 01.8) nhưng khác ở chỗ thùng chỉ là một bit, không lưu khóa, nên không so được khóa và chấp nhận dương giả.
- **Thủ tục.** BĂM-K$(v)$ → $(h_1(v),\ldots,h_k(v))$; ĐẶT-BIT; XÂY-BLOOM$(S;n,k)$; ĐỌC-BIT; KIỂM-TRA-BLOOM$(y)$ trả "loại" ngay khi gặp bit 0.
- **Chạy tay ngay sau giả mã (Ví dụ 08.12, 08.13; CS246-17 tr. 5–8).** $n=11$, $h_1$ lấy các bit vị trí lẻ (đếm từ phải) của biểu diễn nhị phân rồi lấy mod 11, $h_2$ các bit vị trí chẵn. $25=11001_2$: $(5,2)$; $159=10011111_2$: $(7,0)$ (bit chẵn cho 11, mod 11 = 0); $585=1001001001_2$: $(9,7)$ (bit 7 đã là 1). Mảng (vị trí 0 bên trái): `00100100000` → `10100101000` → `10100101010` [tính lại ✓]. Truy vấn $118=1110110_2$: $(3,5)$, bit 3 là 0 → loại (đúng); $29=11101_2$: $(7,2)$, cả hai bit là 1 → cho qua dù $29\notin S$ (dương giả); $159$: cho qua (đúng) [tính lại ✓]. Đối chiếu đầu ra đúng của Ví dụ 08.4: sai đúng một truy vấn, và là dương giả.
- **Tính chất bài toán** đặt đầu Mục 4: (T3), (T4) ở §2.2.
- **Kết quả.**
  - Định nghĩa 08.22 (giữ số hiệu): bộ lọc Bloom, dương giả, âm giả.
  - Định lý 08.25 (giữ số hiệu): không âm giả dưới bốn giả thiết (không bit nào bị xóa; truy vấn dùng đúng mảng và các hàm băm đã xây; hàm băm tất định; mọi phép đặt bit xong trước truy vấn). Chứng minh đầy đủ (bất biến: bit đã đặt không đổi). Giữ **một** phản ví dụ (xóa bit) làm Bài tập 08.6; ba phản ví dụ còn lại thành một câu mỗi giả thiết.
  - Bổ đề 08.26 (giữ số hiệu): mật độ bit 1 kỳ vọng $q=1-(1-1/n)^{km}$ (mô hình phi tiêu, MMDS §4.3.3 tr. 140). Ví dụ 08.14: 8 bia, 4 phi tiêu: bia cho trước không trúng với xác suất $(7/8)^4=2401/4096\approx0{,}5862$ [tính lại ✓].
  - Mệnh đề 08.27 (giữ số hiệu): $p_{FP}=\mathbb E[(X/n)^k]\ \ge\ q^k\ \ge\ p(k):=(1-e^{-km/n})^k$; chứng minh: điều kiện theo mảng đã xây, $k$ hàm băm của truy vấn độc lập nên xác suất là tích (cùng lập luận tích như Định lý 06.8), rồi Jensen cho hàm lồi $t\mapsto t^k$, rồi $1-x\le e^{-x}$. **Ý nghĩa cho cả bài:** công thức $p(k)$ của MMDS là **cận dưới** của xác suất dương giả thật, không phải giá trị thật; khoảng cách nhỏ khi $n$ lớn.
  - Ví dụ 08.15 (MMDS Example 4.3–4.4 tr. 141): $n/m=8$, $k=1$: $1-e^{-1/8}\approx0{,}1175$; $k=2$: $(1-e^{-1/4})^2\approx0{,}0489$ [tính lại ✓] — **MMDS in $0{,}0493$**, ghi lệch vào `review-log.md`; CS246-16 tr. 32 in đúng $0{,}0489$.
  - Ví dụ 08.16 (giữ, rút gọn từ Ví dụ 08.15 cũ): mảng 11 bit, $k=2$, $m=3$: $q\approx0{,}4355$; $p_{FP}=\mathbb E[(X/11)^2]\approx0{,}1951$ (liệt kê $11^6$ kết cục) $\ge q^2\approx0{,}1897\ \ge\ p(2)\approx0{,}1768$ [tính lại ✓]; với mảng cố định của Ví dụ 08.12 (5 bit 1): $(5/11)^2\approx0{,}2066$ [tính lại ✓]. Minh họa thứ tự của Mệnh đề 08.27 bằng số.
- **Trường hợp biên.** $S=\emptyset$ (mọi truy vấn bị loại); hai hàm băm trùng vị trí cho một khóa (ít bit 1 hơn, vẫn đúng); mảng toàn bit 1 (mọi truy vấn lọt).
- **Chi phí.** Xây: $km$ phép băm và ghi bit; kiểm: tối đa $k$ phép băm và đọc bit (ít hơn khi gặp 0 sớm; truy vấn thuộc $S$ luôn tốn đủ $k$); bộ nhớ $n$ bit; tra đĩa xác minh chỉ cho truy vấn được cho qua: kỳ vọng $(\text{số truy vấn ngoài } S)\cdot p_{FP}$ + số truy vấn trong $S$.
- **Nhầm lẫn "cho qua nghĩa là thuộc $S$"** (nguồn U6, U8): một đoạn văn ngay sau Định lý 08.25, không khối riêng. Nhận xét 08.30 và 08.31 phải đứng sau Hệ quả 08.29 (số hiệu tăng theo thứ tự văn bản), nên cả hai ở Mục 5 (§3.5).

### 3.5 CHỌN-K và ĐỊNH-CỠ-BLOOM (Định lý 08.28, Hệ quả 08.29, Mệnh đề 08.31, Thuật toán 08.32; cải tiến B2, vòng rút gọn)

- **Giới hạn mở (L5).** Ở 8 bit mỗi khóa: $p(1)\approx0{,}1175$, $p(2)\approx0{,}0489$, $p(3)\approx0{,}0306$, $p(4)\approx0{,}0240$, $p(5)\approx0{,}0217$, $p(6)\approx0{,}0216$, $p(7)\approx0{,}0229$, $p(10)\approx0{,}0342$ [tính lại ✓]: giảm rồi tăng (CS246-16 tr. 32, đồ thị theo số hàm băm).
- **Định lý 08.28 (giữ số hiệu).** Với $\beta=n/m$ cố định, $p(k)$ trên $k>0$ thực đạt nhỏ nhất tại $k^*=\beta\ln2$, giá trị $2^{-k^*}$. Chứng minh: đặt $\theta=e^{-k/\beta}$, $\ln p=\beta\cdot(-\ln\theta)\ln(1-\theta)$ đối xứng giữa $\theta$ và $1-\theta$, cực tiểu tại $\theta=1/2$ — giữ, rút còn ≈ 150 từ (bỏ phần đạo hàm bậc hai dài, thay bằng tính đơn điệu của $u\mapsto\ln u\ln(1-u)$ trên hai nửa khoảng).
- **Hệ quả 08.29 (giữ số hiệu) = thủ tục CHỌN-K$(\beta)$.** $k$ nguyên tốt nhất là $\lfloor k^*\rfloor$ hoặc $\lceil k^*\rceil$ (so hai giá trị). Ví dụ 08.17: $\beta=8$: $k^*\approx5{,}545$, $p(5)\approx0{,}021679$, $p(6)\approx0{,}021577$ → $k=6$; $2^{-5{,}545}\approx0{,}02142$ [tính lại ✓].
- **Nhận xét 08.30 (nhầm lẫn, giữ số hiệu, viết lại):** "thêm hàm băm luôn giảm dương giả" (CS246-16 tr. 32 vẽ đường cong tăng lại) và "$p(k)$ là xác suất dương giả thật" (MMDS §4.3.3 tr. 140 dùng xấp xỉ $(1-\epsilon)^{1/\epsilon}\approx1/e$; Mệnh đề 08.27 cho thấy $p(k)$ là cận dưới).
- **Giới hạn mở (L6).** Thực hành cho trước $p_0$ (Cassandra `bloom_filter_fp_chance`, U6) và hỏi số bit.
- **Mệnh đề 08.31 (mới).** Với $k=k^*$, $p(k^*)=e^{-\beta(\ln2)^2}\le p_0$ khi và chỉ khi $\beta\ge\beta^*:=\ln(1/p_0)/(\ln2)^2$. Chứng minh 3 dòng từ Định lý 08.28. Kết quả về $k$ thực; với $k$ nguyên phải kiểm lại.
- **Thuật toán 08.32 ĐỊNH-CỠ-BLOOM$(m,p_0)$ (mới).** $\beta\leftarrow\lceil\beta^*\rceil$; lặp: $k\leftarrow$ CHỌN-K$(\beta)$; nếu $p(k)\le p_0$ trả $(n=\beta m,\ k)$, nếu không $\beta\leftarrow\beta+1$. Dừng (chứng minh trong ghi chú, 3 dòng): với $k_0=\lfloor\beta\ln2\rfloor\ge1$ thì $k_0/\beta\le\ln2$, nên $1-e^{-k_0/\beta}\le1/2$ và $p(\text{CHỌN-K}(\beta))\le p(k_0)\le2^{-k_0}$; vế phải về 0 khi $\beta$ tăng, nên vòng lặp dừng chậm nhất khi $\lfloor\beta\ln2\rfloor\ge\log_2(1/p_0)$.
- **Chạy tay (Ví dụ 08.18).** $p_0=0{,}01$: $\beta^*\approx9{,}585$ → $\beta=10$, $k^*\approx6{,}93$, $p(6)\approx0{,}008436$, $p(7)\approx0{,}008194$ → $k=7$, đạt; $m=10^9$ cho $n=10^{10}$ bit $=1{,}25$ GB [tính lại ✓]. **Trường hợp biên:** $p_0=0{,}0215$: $\beta^*\approx7{,}99$ → $\beta=8$, $k=6$, $p(6)\approx0{,}021577>0{,}0215$ → $\beta=9$, $k=6$, $p\approx0{,}013272$ [tính lại ✓]. Nếu giữ $\beta$ thực $=\beta^*\approx9{,}585$ với $p_0=0{,}01$ thì $p(6)\approx0{,}010143$, $p(7)\approx0{,}010039$, cả hai vượt $p_0$ [tính lại ✓] — lý do phải làm tròn lên và kiểm lại. Đối chiếu cấu hình Cassandra: $p_0=0{,}1$ cho $\beta=5$, $k=3$, $p\approx0{,}0918$ [tính lại ✓].
- **Chi phí.** CHỌN-K: 2 lần tính $p$; ĐỊNH-CỠ: số vòng lặp ≤ 2 trên mọi $p_0=i/10\,000$, $i=1..1\,999$ (kiểm số học, 21 giá trị cần 2 vòng) [tính lại ✓] — ghi như con số đo trên lưới, không như định lý.
- **Nhận xét 08.33 (Trong thực hành; nội dung viết lại của Nhận xét 08.31 cũ, đặt sau định cỡ):** RocksDB nêu 9,9 bit mỗi khóa cho 1% với cài đặt của nó (U7), lớn hơn $\beta^*\approx9{,}59$ vì cài đặt khác giả thiết hàm băm độc lập đều — chỉ nói điều nguồn nói; Cassandra đổi $p_0$ chỉ có hiệu lực khi SSTable ghi lại (U6) vì mảng bit không đổi cỡ tại chỗ.
- **L7 (ngoài phạm vi).** Gỡ khóa: Tình huống 08.3.

## 4. Bố cục ghi chú và mạch trang chiếu (GC-DSFA-2, GC-DSFA-16, NT-DSFA-14 "Bố cục mạch", GC-DSFA-15)

### 4.1 Mục `##` của ghi chú

| `note-topic-id` | Mục | Bước NT-DSFA-14 | Mạch | Từ dự kiến |
|---|---|---|---|---|
| — | Đoạn mở (câu hỏi trung tâm, năm đối tượng), Mục tiêu học tập, Kiến thức tiên quyết (kết thúc bằng "**Câu hỏi ôn nhanh.**"), Bảng ký hiệu | — | 1 (trang bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) | 1 300 |
| `lec-08-topic-1` | ## 1. Dòng dữ liệu một lượt và hai bài toán — 1.1 Trạng thái theo câu hỏi; 1.2 Thuật toán dòng một lượt; 1.3 Chi phí theo từng phần tử; 1.4 Hai bài toán: lấy mẫu theo người dùng và lọc thư | bước 1–3 của B1, B2 | 1 | 2 500 |
| `lec-08-topic-2` | ## 2. Lấy mẫu theo khóa — 2.1 Tính chất: lấy mẫu từng bộ làm lệch, mẫu trọn khóa giữ đúng; 2.2 Ý tưởng: từ bảng nhãn tới hàm băm; 2.3 Thuật toán và vết chạy; 2.4 Tính đúng và chi phí | bước 4–8 của B1 | 2 | 2 900 |
| `lec-08-topic-3` | ## 3. Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa — 3.1 Ngưỡng giảm dần dưới ngân sách; 3.2 Mẫu đều cỡ $s$ và ý tưởng hồ chứa; 3.3 Thuật toán và vết chạy; 3.4 Xác suất $s/r$ và mọi tập con đồng khả năng; 3.5 Chi phí, so sánh với mẫu theo khóa | bước 9 của B1 | 3 | 3 000 |
| `lec-08-topic-4` | ## 4. Lọc thành viên bằng bộ lọc Bloom — 4.1 Tính chất: không tránh được sai, chọn sai một phía; 4.2 Từ một hàm băm tới $k$ hàm băm; 4.3 Thuật toán và mảng 11 bit; 4.4 Không âm giả; 4.5 Mật độ bit 1 và xác suất dương giả | bước 4–8 của B2 | 4 | 2 500 |
| `lec-08-topic-5` | ## 5. Chọn số hàm băm và cỡ mảng bit — 5.1 Số hàm băm tối ưu; 5.2 Số hàm băm nguyên; 5.3 Định cỡ theo tỷ lệ dương giả mục tiêu | bước 9 của B2 | 5 | 1 500 |
| (bỏ ở biên tập v1) | ~~## Đọc thêm~~ (Welford cắt; tương quan âm vào chứng minh Mệnh đề 08.27(c)) | — | không | 450 |
| — | ## Tình huống áp dụng và ứng dụng (Tình huống 08.1–08.3, GC-DSFA-12) | — | 6 (một trang nhắc số) | 1 000 |
| — | ## Tóm tắt chương (6 gạch đầu dòng + bảng chọn cấu trúc + "Câu hỏi ôn cuối chương", GC-DSFA-14) | — | 6 | 450 |
| — | ## Bài tập củng cố (một câu + liên kết `exercises.md`) | — | recitation | 25 |
| — | ## Hướng dẫn đọc thêm và tài liệu tham khảo (ghi công http://www.mmds.org) | — | 6 | 300 |
| | **Tổng** | | | **≈ 15 700** |

Mỗi `##` từ 1 đến 5 kết thúc bằng một khối "**Câu hỏi tự kiểm tra.**" (2–3 câu, lời giải gập; GC27) và một bài tập cuối mục (§11.1). Mỗi `##` có tối đa một `::: remark Nhận xét 08.k (Trong thực hành)` (GC-DSFA-13): Mục 2 → Nhận xét 08.11, Mục 3 → 08.21, Mục 5 → 08.33; Mục 1, 4 không có. Không có mục "Chọn cấu trúc theo câu hỏi" riêng (Mục 5 cũ): bảng chọn vào Tóm tắt chương và mạch Tổng kết.

**Đọc thêm (gập).** (a) Cập nhật phương sai kiểu Welford (Welford 1962): ví dụ float64 dịch $10^9$ cho $0{,}0$ với công thức hai tổng, Welford cho $\approx4{,}7343749866$ so với giá trị đúng $303/64=4{,}734375$ [tính lại ✓]; (b) các bit của bộ lọc Bloom tương quan âm: $1-2/n<(1-1/n)^2$ ($0{,}8182<0{,}8264$ với $n=11$ [tính lại ✓]), lý do Mệnh đề 08.27 dùng kỳ vọng thay vì tích. Không thêm số hiệu khối trong phần đọc thêm (chỉ văn bản và công thức), để số hiệu chính không đổi.

### 4.2 Mạch trang chiếu (NT-DSFA-14 "Bố cục mạch"; NT-DSFA-16: ≤ 72 + 14; thời gian chỉ ghi ở đây)

| Mạch | Tên (tiếng Việt trước) | Kiểu | Nội dung | Trang | Phút |
|---|---|---|---|---|---|
| 1 | Dòng dữ liệu và hai bài toán | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; hình cấu trúc chương; mô hình một lượt (Định nghĩa 08.1, Thuật toán 08.2 dạng hình trạng thái), chi phí (Định nghĩa 08.3); B1 (hình bài toán tỷ lệ lặp, Ví dụ 08.3, ứng dụng U1–U3); B2 (hình lọc thư, Ví dụ 08.4, ứng dụng U6–U9); fragment cho phép (NT-DSFA-16) | 12 | 20 |
| 2 | Lấy mẫu theo khóa | thuật toán | trang tiêu đề; tính chất T1–T2 (Mệnh đề 08.6 với cây hai bộ); bảng nhãn → hàm băm (hình thùng và ngưỡng); giả mã; chạy tay ba ngưỡng (Ví dụ 08.6); tính đúng (Mệnh đề 08.10); chi phí, Hệ quả 08.12, Ví dụ 08.7; câu hỏi | 15 | 26 |
| 3 | Ngưỡng giảm dần và lấy mẫu hồ chứa | thuật toán (cải tiến) | trang tiêu đề; L1 → ngưỡng giảm dần (giả mã, vết Ví dụ 08.8, bất biến 08.14); L2 → Ví dụ 08.9; hồ chứa (giả mã, vết Ví dụ 08.10, Định lý 08.17 ý tưởng chứng minh, Mệnh đề 08.18 một trang, chi phí 08.19 và Ví dụ 08.11); so sánh hai cách lấy mẫu; câu hỏi | 15 | 26 |
| 4 | Bộ lọc Bloom | thuật toán | trang tiêu đề; tính chất T3–T4; một hàm băm → $k$ hàm băm; giả mã xây và kiểm; chạy tay 11 bit (hai trang); Định lý 08.25; phi tiêu (Ví dụ 08.14), Bổ đề 08.26, Mệnh đề 08.27 với Ví dụ 08.16; câu hỏi | 14 | 24 |
| 5 | Số hàm băm và cỡ mảng bit | thuật toán (cải tiến) | trang tiêu đề; đường cong $p(k)$ ở 8 bit mỗi khóa; Định lý 08.28 (ý tưởng chứng minh); CHỌN-K và Ví dụ 08.17; ĐỊNH-CỠ-BLOOM, Ví dụ 08.18 với trường hợp biên; Cassandra/RocksDB; câu hỏi | 9 | 16 |
| 6 | Tổng kết | tổng kết | trang tiêu đề; bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`; bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`; vấn đề trung tâm; câu hỏi tự kiểm tra; tài liệu tham khảo; fragment cho phép | 5 | 8 |
| | **Giảng** | | | **70** | **120** |
| R | Recitation | thực hành | trang tiêu đề + 5 bài (§11.3), mỗi bài đề + lời giải | 12 | 60 |

Trang tính đúng ≤ 50 (NT-DSFA-16): dự kiến 8 (08.10, 08.14, 08.17, 08.18, 08.25, 08.27, 08.28, 08.31). Mỗi mạch nội dung có ít nhất một hình (NT29) và một "Câu hỏi:" (NT33).

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10, VP2; khớp Bài 01, 06, 09, 12)

| Tiếng Việt | English | Giữ tiếng Anh? | Ghi chú |
|---|---|---|---|
| dòng dữ liệu; phần tử của dòng; bộ | data stream; stream element; tuple | không | "bộ" theo Bài 02 |
| thuật toán dòng một lượt | one-pass streaming algorithm | không | Định nghĩa 08.1 |
| trạng thái; phép cập nhật; phép trả lời | state; update; query/answer | không | |
| truy vấn thường trực | standing query | không | MMDS §4.1.2 tr. 133; chỉ nêu một lần ở Mục 1.1 ("truy vấn tức thời" bỏ ở biên tập v1) |
| kho lưu trữ; bộ nhớ làm việc | archival store; working store | không | MMDS §4.1.1 tr. 132 |
| từ máy | machine word | không | Định nghĩa 08.3; Bài 12 trích |
| khóa; khóa lấy mẫu | key; sampling key | không | |
| lấy mẫu từng bộ | per-tuple sampling | không | |
| mẫu hồ chứa cỡ $s$ | reservoir sample of size $s$ | không | tên duy nhất cho mẫu đúng $s$ bộ, mỗi bộ có mặt với xác suất $s/r$ (Định nghĩa 08.15); không là trường hợp riêng của Định nghĩa 08.4; "mẫu đều theo bộ", "mẫu đều cỡ $s$" bỏ ở biên tập v1 lượt 3 |
| bài toán lấy mẫu theo đơn vị thống kê; bài toán lọc thành viên | — | không | tên duy nhất của hai bài toán, dùng trong tiêu đề Mục 1.4, 2, 4 và hình cấu trúc chương (quyết định 10) |
| chi phí khấu hao | amortized cost | không | định nghĩa ở lần dùng đầu, Mục 3.1 |
| lấy mẫu theo khóa; mẫu trọn khóa | key-based sampling; key-consistent sample | không | |
| hàm băm; thùng; số thùng | hash function; bucket; bucket number | không | **thùng** theo Định nghĩa 01.8, Bài 06, 09, 12; bỏ "ngăn" của ghi chú cũ |
| ngưỡng; ngưỡng giảm dần; ngân sách | threshold; decreasing threshold; budget | không | MMDS §4.2.4 |
| lấy mẫu hồ chứa; hồ chứa; ô | reservoir sampling; reservoir; slot | không | "hồ chứa" đã dùng ở Bài 09 |
| bộ lọc Bloom | Bloom filter | giữ **Bloom** (tên người) | VP-DSFA-10: tiếng Việt trước, tên riêng giữ; "Bloom filter" chỉ trong ngoặc ở lần đầu |
| thành viên; lọc thành viên | membership; membership filtering | không | |
| dương giả; âm giả | false positive; false negative | không | khớp bảng của Bài 12–13 |
| xác suất dương giả; tỷ lệ dương giả mục tiêu | false positive probability/rate; target rate | không | |
| xấp xỉ chuẩn $p(k)$ | standard approximation | không | cận dưới của $p_{FP}$, dùng để định cỡ; cận trên ở Mệnh đề 08.27(c) |
| mật độ bit 1 | fraction of 1 bits | không | |
| mô hình phi tiêu | darts model ("throwing darts at targets") | không | MMDS §4.3.3 tr. 140 |
| số bit mỗi khóa | bits per key | không | RocksDB `bits_per_key` chỉ trong bảng ứng dụng |
| bộ lọc chia mảng | partitioned Bloom filter | không | chỉ ở `exercises.md` (MMDS Ex 4.3.2) |
| SSTable; tệp SST; span; vết | SSTable; SST file; span; trace | giữ tên kỹ thuật của hệ thống | chỉ trong bảng ứng dụng, ngoặc giải thích lần đầu |

## 6. Mục tiêu, khái niệm trọng tâm, kiến thức tiên quyết, ký hiệu

### 6.1 Mục tiêu học tập (≤ 6, GC16; mỗi dòng động từ + đối tượng; dạng ngắn ≤ 12 âm tiết cho trang chiếu, NT34)

| # | Mục tiêu (ghi chú) | Dạng ngắn (trang chiếu) | Mục | Bài tập |
|---|---|---|---|---|
| M1 | Đặc tả một thuật toán dòng một lượt bằng trạng thái, phép cập nhật và chi phí theo phần tử (Mục 1) | Đặc tả thuật toán dòng một lượt | 1 | 08.1, 08.10, 08.11 |
| M2 | Chứng minh lấy mẫu từng bộ làm lệch tỷ lệ lặp, còn mẫu theo khóa giữ trọn mỗi khóa với cùng một xác suất (Mục 2) | Chứng minh tính đúng của mẫu theo khóa | 2 | 08.2, 08.3, 08.15 |
| M3 | Duy trì mẫu theo khóa dưới ngân sách cố định bằng ngưỡng giảm dần (Mục 3) | Giữ mẫu theo khóa dưới ngân sách | 3 | 08.5 |
| M4 | Chứng minh lấy mẫu hồ chứa giữ mỗi phần tử với cùng một xác suất (Mục 3) | Chứng minh xác suất $s/r$ của hồ chứa | 3 | 08.4, 08.8, 08.9, 08.10, 08.11, 08.16 |
| M5 | Xây, kiểm tra bộ lọc Bloom và chứng minh nó không có âm giả (Mục 4) | Xây bộ lọc Bloom không âm giả | 4 | 08.6 (chỉ bài của ghi chú) |
| M6 | Tính xác suất dương giả, chọn số hàm băm và định cỡ mảng bit (Mục 4, 5) | Chọn số hàm băm và số bit | 5 | 08.7, 08.12, 08.13, 08.14, 08.17, 08.18 |

(Số bài tập theo §11; 08.1–08.7 cuối mục trong ghi chú, 08.8–08.18 ở `exercises.md`; cập nhật 2026-12-23 theo tệp bài tập mới. M3 không có bài giáo trình (MMDS §4.2.5 chỉ có bài 4.2.1, BHK §6.6 không có bài lấy mẫu theo khóa), dựa vào Bài tập 08.5 của ghi chú. M5 (xây, kiểm tra bộ lọc, không âm giả) cũng không có bài giáo trình (MMDS §4.3.4 chỉ có ba bài về xác suất dương giả và số hàm băm), dựa vào Bài tập 08.6 của ghi chú (gỡ 159 làm 585 bị loại); BT-DSFA-1 chỉ cho bài giáo trình trong `exercises.md`.)

### 6.2 Khái niệm trọng tâm (GC18; ví dụ và phản ví dụ đặt cạnh, GC9–GC10)

| | Khái niệm | Ví dụ | Phản ví dụ |
|---|---|---|---|
| K1 | Thuật toán dòng một lượt (Định nghĩa 08.1) | GIÁ-TRỊ-LỚN-NHẤT: 1 từ máy | Thuật toán đọc lại kho lưu trữ để trả lời trung bình (vi phạm "mỗi phần tử đọc đúng một lần") |
| K2 | Mẫu trọn khóa (Định nghĩa 08.8 + Nhận xét 08.7) | $h(\kappa)<a$: cả ba bộ của An cùng ở lại hoặc cùng bị bỏ | lấy mẫu từng bộ: giữ một trong hai bản "đồ thị" |
| K3 | Sai một phía của bộ lọc Bloom (Định nghĩa 08.22, Định lý 08.25) | $29\notin S$ được cho qua (dương giả) | xóa bit của 159 làm 585 bị loại (âm giả, giả thiết bị vi phạm) [tính lại ✓] |

### 6.3 Kiến thức tiên quyết (GC16, GC-DSFA-5; câu quy ước: "Số hiệu `01.k` chỉ ghi chú Bài 01; tương tự `02.k`, `06.k`"; mỗi kết quả phát biểu lại một câu)

| Nhóm | Số hiệu | Phát biểu lại | Dùng ở |
|---|---|---|---|
| Dòng dữ liệu | Ví dụ 01.4 (Bài 01, Mục 2.2) | Giữ mỗi bản ghi với xác suất $1/10$ cho tỷ số $\mu_2/(10\mu_1+19\mu_2)$ thay vì $\mu_2/(\mu_1+\mu_2)$; Bài 01 Mục 2.2 đặt cả bài toán lọc thư | Mục 1.4, 2.1 (câu mở Mục 1) |
| Hàm băm | Định nghĩa 01.8 | Hàm băm cho cùng số thùng trên cùng khóa; $B$ thùng | Mục 2, 4 |
| ~~Phân phối theo khóa~~ | ~~Định nghĩa 02.10~~ | bỏ ở biên tập v1 lượt 2 (câu so sánh MapReduce đã cắt) |
| Mô hình chi phí | Định nghĩa 01.13 | Đếm phép toán cơ bản và bộ nhớ theo từ máy | Mục 1.3 |
| Bất biến vòng lặp | Mệnh đề 01.12 (cách chứng minh) | Khởi tạo, duy trì, kết thúc | Mục 1.2, 3 |
| Tích xác suất qua phép thử độc lập | Định lý 06.8 (cách lập luận) | Biến cố trên các phần độc lập có xác suất bằng tích | Mục 4.5 |
| Kỳ vọng | Mệnh đề 01.20 (tuyến tính của kỳ vọng, đọc thêm Bài 01) | Kỳ vọng của tổng bằng tổng kỳ vọng, không cần độc lập | Mục 2.4, 3.5, 4.5 |
| Xác suất thống kê | học phần Xác suất thống kê | biến chỉ báo; xác suất có điều kiện; nhị thức; bất đẳng thức Jensen cho hàm lồi | Mục 2.1, 3, 4.5 |
| Giải tích | — | $1-x\le e^{-x}$; $\ln$; so sánh tổng điều hòa với tích phân; khảo sát hàm một biến | Mục 3.5, 4.5, 5 |

**Câu hỏi ôn nhanh** (2 câu, lời giải gập): (1) với $\mu_1=\mu_2=10$, Ví dụ 01.4 cho tỷ số nào? ($1/29$); (2) hàm băm ở Định nghĩa 01.8 cho gì trên hai lần gọi cùng khóa? (cùng số thùng).

Bỏ khỏi tiên quyết cũ (số hiệu Bài 05/06 cũ đã lỗi thời: Định nghĩa 05.17, Nhận xét 05.23, Định lý 06.7, Mệnh đề 05.19, 06.5); Chebyshev (bỏ phần độ tập trung của cỡ mẫu); bổ đề giải tích dài.

### 6.4 Bảng ký hiệu (GC7: mỗi ký hiệu một nghĩa trong cả chương)

| Ký hiệu | Nghĩa | Mục |
|---|---|---|
| $x_r$; $r$ | phần tử thứ $r$ của dòng; số phần tử đã đọc | 1–3 |
| $M$, $T$ | trạng thái giá trị lớn nhất, tổng | 1 |
| $\kappa(x)$; $\kappa$ | khóa của bộ $x$; một khóa | 2–3 |
| $\mu_1,\mu_2$ | số truy vấn xuất hiện một lần, hai lần của một người dùng (như Bài 01) | 1–2 |
| $\eta$ | xác suất giữ của lấy mẫu từng bộ | 2–3 |
| $h$; $b$; $a$ | hàm băm khóa; số thùng; số thùng được giữ (tỷ lệ $a/b$) | 2–3 |
| $W$, $W_r$ | mẫu (hồ chứa) sau $r$ phần tử | 2–3 |
| $G$; $\tau$ | ngân sách (số bộ); ngưỡng hiện tại | 3 |
| $s$; $j$ | số ô của hồ chứa; vị trí rút đều | 3 |
| $S$; $m$ | tập khóa của bộ lọc; $m=|S|$ | 1, 4–5 |
| $B$; $n$ | mảng bit; số bit (**không** dùng $B$ cho số thùng trong chương này: số thùng là $b$) | 4–5 |
| $k$; $h_1..h_k$ | số hàm băm của bộ lọc; các hàm băm | 4–5 |
| $y$ | khóa truy vấn | 4–5 |
| $X$; $q$ | số bit 1 sau khi xây; $\mathbb E[X]/n$ | 4 |
| $p_{FP}$; $p(k)$ | xác suất dương giả thật; $(1-e^{-km/n})^k$ | 4–5 |
| $\beta=n/m$; $k^*$; $\beta^*$; $p_0$ | số bit mỗi khóa; $\beta\ln2$; $\ln(1/p_0)/(\ln2)^2$; tỷ lệ dương giả mục tiêu | 5 |

Xung đột đã xử lý: Định nghĩa 01.8 dùng $B$ cho số thùng; chương này dùng $b$ (như MMDS §4.2.3) và $B$ cho mảng bit (như CS246-16) — câu nhắc ở tiên quyết. Ghi chú cũ dùng $u,d$ cho số truy vấn một lần/hai lần; đổi sang $\mu_1,\mu_2$ để khớp Ví dụ 01.4.

## 7. Ánh xạ cũ → mới (GC30, GC-DSFA-6; đếm `chk-dem.py`, phần chữ, không tính mã)

### 7.1 Ngân sách độ dài

| Phần ghi chú cũ | Từ cũ | Phần mới | Từ mới | Cắt chính |
|---|---|---|---|---|
| Đầu, mục tiêu, tiên quyết, ký hiệu | 1 944 | Đầu chương | 1 300 | tiên quyết 801 → 350 (bỏ bổ đề giải tích, số hiệu cũ lỗi thời); ký hiệu 901 → 450 |
| §1 Mô hình dòng một lượt | 4 167 | Mục 1 (thêm Mục 1.4 hai bài toán ≈ 800, nhận Ví dụ 08.3 và phần bài toán của §4.1 cũ) | 2 500 | Nhận xét 08.4, 08.5 cũ (259); Welford → đọc thêm; vết bộ đệm vòng còn một dòng; mục 1.2 hình còn chú thích |
| §2.1–2.4 Lấy mẫu theo khóa | 4 867 | Mục 2 | 2 900 | Ví dụ 08.3 sang Mục 1; Chebyshev; hai trong ba phản ví dụ; thủ tục ba bước chọn khóa (giữ bảng ba hàng) |
| §2.5 + §3 Ngưỡng và hồ chứa | 5 283 | Mục 3 | 3 000 | công thức tỷ lệ lặp trên hồ chứa ở Nhận xét 08.20; một phản ví dụ; chứng minh 08.18 rút; đoạn "Trong thực hành" của §2.5 vào dòng chi phí |
| §4.1–4.5 Bloom | 3 552 | Mục 4 | 2 500 | §4.1 cũ: bài toán sang Mục 1.4, ba cách trực tiếp còn bảng ba hàng; ba phản ví dụ của 08.25 thành một câu mỗi giả thiết; tương quan bit → đọc thêm; Ví dụ 08.16 rút |
| §4.6–4.7 Số hàm băm | 1 513 | Mục 5 (thêm định cỡ ≈ 450) | 1 500 | chứng minh 08.28 rút 210 → 150 |
| §5 Chọn cấu trúc | 1 489 | Tóm tắt (bảng) | — | Ví dụ 08.17 cũ, thủ tục chọn ba bước |
| — | — | Đọc thêm (gập) | 450 | — |
| Tình huống và ứng dụng | 1 331 | Tình huống 08.1–08.3 | 1 000 | danh sách "Ứng dụng" (thay bằng bảng U1–U9 có nguồn ở Mục 1.4) |
| Tóm tắt | 741 | Tóm tắt | 450 | danh sách cũ |
| Bài tập củng cố, tham khảo | 508 | như cũ | 325 | |
| **Tổng** | **26 476** | | **≈ 15 700** (trần 16 000) | |

### 7.2 Khối cũ → mới (không bỏ chứng minh, ví dụ mẫu hay kết quả gắn mục tiêu)

| Khối cũ | Quyết định | Vị trí mới | Lý do bỏ/rút an toàn |
|---|---|---|---|
| Ví dụ 08.1 ba truy vấn cảm biến | giữ, rút | Mục 1.1, Ví dụ 08.1 | |
| Định nghĩa 08.1 | giữ | Mục 1.2 | |
| Ví dụ 08.2 vết $M,T$ | giữ | Mục 1.2, Ví dụ 08.2 | |
| Thuật toán 08.2 | giữ, viết theo KHỞI-TẠO/CẬP-NHẬT/TRẢ-LỜI | Mục 1.2 | |
| Định nghĩa 08.3, bảng chi phí ba truy vấn, số bit bộ đếm 29 [tính lại ✓] | giữ | Mục 1.3 | Bài 10–12 trích |
| Vết bộ đệm vòng cửa sổ 4 ($15\to18$, $9/2$ [tính lại ✓]) | rút còn một dòng | Mục 1.3 | cửa sổ thuộc Bài 09 |
| Nhận xét 08.4 (nhầm lẫn), 08.5 (thực hành) | bỏ khối; một ý thành phản ví dụ K1 | Mục 1.1–1.2 | không nhầm lẫn nào có nguồn (GC11); số hiệu dùng lại cho Định nghĩa 08.4, 08.5 |
| Bài tập 08.1 phương sai ($303/64=4{,}734375$ [tính lại ✓]) | giữ | cuối Mục 1 | gắn M1 |
| Đoạn "Trong thực hành" Welford | chuyển | Đọc thêm (a) | không gắn mục tiêu |
| Ví dụ 08.3 ba bộ của An | giữ số | Mục 1.4 | |
| Mệnh đề 08.6 + chứng minh | giữ, tổng quát theo $\eta$ (gộp Nhận xét 08.7 cũ) | Mục 2.1 | |
| Bảng 100 người như An ($1, 18, 10\to1/29$ [tính lại ✓]) | giữ một dòng | Mục 2.1 | |
| Nhận xét 08.7 (η tổng quát) | gộp vào 08.6; số 08.7 cho tính chất trọn khóa | Mục 2.1 | |
| Ví dụ 08.4 bảng nhãn | giữ | Mục 2.2, Ví dụ 08.5 | |
| Họ $h_\omega$, bảng 10 hàm | giữ, bảng rút còn 3 cột ($\omega=0,3,9$) | Mục 2.2 | |
| Định nghĩa 08.8, Thuật toán 08.9, Mệnh đề 08.10 + chứng minh, phản ví dụ hàm băm hằng | giữ | Mục 2.3–2.4 | |
| Ví dụ 08.5 ba ngưỡng | giữ | Mục 2.3, Ví dụ 08.6 (chạy tay) | |
| Độ tập trung bằng Chebyshev; hai phản ví dụ khác | bỏ | — | không mục tiêu nào hỏi độ tập trung; Ví dụ 08.7 đã cho thấy kỳ vọng không phải cỡ thật |
| Nhận xét 08.11 | giữ | Mục 2.4 | |
| §2.3 chọn khóa | rút còn bảng 3 hàng | Mục 2.1 | |
| Bài tập 08.2, 08.3; Hệ quả 08.12; Ví dụ 08.6 khóa nhiều bộ | giữ | Mục 2.4; Ví dụ 08.7 | |
| Ví dụ 08.7 hạ ngưỡng; Thuật toán 08.13; Mệnh đề 08.14 | giữ | Mục 3.1; Ví dụ 08.8 | |
| Ví dụ 08.8 tỷ lệ cố định; 08.9 vết hồ chứa | giữ | Mục 3.2–3.3; Ví dụ 08.9, 08.10 | |
| Định nghĩa 08.15, Thuật toán 08.16, Định lý 08.17 + chứng minh | giữ | Mục 3.3–3.4 | Bài 09 trích |
| Hai phản ví dụ của 08.17 | giữ một ($1/6$) | Mục 3.4 | |
| Mệnh đề 08.18 | giữ, chứng minh rút | Mục 3.4 | |
| Mệnh đề 08.19, Ví dụ 08.10 | giữ | Mục 3.5; Ví dụ 08.11 | |
| Nhận xét 08.20 | rút (bỏ công thức tỷ lệ lặp trên hồ chứa) | Mục 3.5 | giới hạn L3 đã có Bài tập 08.4 |
| Nhận xét 08.21; bảng so sánh hai cách lấy mẫu; Bài tập 08.4 | giữ | Mục 3.5 | Bài 09 trích 08.21 |
| §4.1 lọc theo danh sách cho phép | tách: bài toán → Mục 1.4; ba cách trực tiếp → bảng Mục 4.1 | | |
| Ví dụ 08.11, 08.12 (11 bit) | giữ | Mục 4.3; Ví dụ 08.12, 08.13 | |
| Định nghĩa 08.22, Thuật toán 08.23, 08.24, Định lý 08.25 + chứng minh | giữ | Mục 4.3–4.4 | Bài 09, 13 trích |
| Bốn phản ví dụ của 08.25 | một thành Bài tập 08.6, ba thành một câu mỗi giả thiết | Mục 4.4 | |
| Ví dụ 08.13 phi tiêu; Bổ đề 08.26; Mệnh đề 08.27 + chứng minh; Ví dụ 08.14 | giữ | Mục 4.5; Ví dụ 08.14, 08.15 | |
| Đoạn tương quan âm giữa các bit | chuyển | Đọc thêm (b) | không gắn mục tiêu |
| Ví dụ 08.15 ba mức xấp xỉ | giữ, rút | Mục 4.5, Ví dụ 08.16 | minh họa "cận dưới không phải giá trị thật" |
| Định lý 08.28 + chứng minh; Hệ quả 08.29 + chứng minh; Ví dụ 08.16 | giữ (chứng minh 08.28 rút) | Mục 5.1–5.2; Ví dụ 08.17 | Bài 12 trích 08.29 |
| Nhận xét 08.30 | viết lại theo hai nhầm lẫn có nguồn | Mục 5.2 | |
| Nhận xét 08.31 (định cỡ $9{,}59$ bit, $p(7)\approx0{,}01004$ [tính lại ✓]) | tách: kết quả → Mệnh đề 08.31, thủ tục → Thuật toán 08.32, thực hành → Nhận xét 08.33 | Mục 5.3 | |
| Bài tập 08.5 (gấp đôi danh sách: $p(6)\approx0{,}2198$; $k^*\approx2{,}77$; $p(2)\approx0{,}1548$, $p(3)\approx0{,}1469$ [tính lại ✓]) | giữ, đổi số | Mục 5, Bài tập 08.7 | |
| §5 chọn cấu trúc: hai bảng | chuyển | Tóm tắt chương, mạch Tổng kết | |
| §5 thủ tục ba bước, Ví dụ 08.17 | bỏ | — | không mục tiêu; bảng giữ đủ thông tin; Bài 09 sửa trích dẫn (§7.3) |
| Tình huống 08.1–08.3 | giữ, rút | Tình huống | GC-DSFA-12 |
| Danh sách "Ứng dụng" | thay | bảng U1–U9 Mục 1.4 | thiếu nguồn kiểm được |

### 7.3 Số hiệu mà bài khác trích (cho lượt dò chéo Bài 09–13)

| Cũ | Mới | Nơi trích (grep 2026-12-23) |
|---|---|---|
| Định nghĩa 08.1, Thuật toán 08.2, Định nghĩa 08.3 | không đổi | Bài 09, 10, 11, 12 (ghi chú dòng 32, 1494) |
| "Bài 08, Mục 1.4" (số bit bộ đếm) | **"Bài 08, Mục 1.3"** | Bài 09 ghi chú dòng 26; Bài 10 ghi chú dòng 27, 103 và trang chiếu dòng 23; Bài 11 ghi chú dòng 31, 430, 690 và trang chiếu dòng 39 |
| Nhận xét 08.4, 08.5 | bỏ (số dùng cho Định nghĩa 08.4, 08.5) | không nơi nào trích |
| Mệnh đề 08.6; Nhận xét 08.7 | 08.6 không đổi số (tổng quát hơn); 08.7 nội dung mới | không nơi nào trích |
| Định nghĩa 08.8 – Nhận xét 08.30 | không đổi | Bài 09: 08.10(a)(b), 08.16, 08.17, 08.21, 08.22, 08.25, 08.26; Bài 13 ghi chú dòng 1607: 08.22; Bài 12 dàn ý: 08.29 |
| Nhận xét 08.31 | → Nhận xét 08.33 (thực hành); 08.31 thành Mệnh đề định cỡ | không nơi nào trích |
| Ví dụ 08.4–08.16 | +1 (08.4 → 08.5, …, 08.16 → 08.17) | không nơi nào trích |
| Ví dụ 08.17 (chọn cấu trúc) | bỏ → "bảng chọn cấu trúc trong Tóm tắt chương Bài 08" | Bài 09 ghi chú dòng 81, trang chiếu dòng 41 |
| Bài tập 08.5 | → Bài tập 08.7; 08.5 mới là ngưỡng giảm dần với $G=2$, 08.6 mới là gỡ khóa | không nơi nào trích |
| Bài tập 08.6–08.13 (`exercises.md`) | → 08.8–08.15, xếp lại theo thứ tự mục (§11.2) | không nơi nào trích |
| Tình huống 08.1–08.3 | không đổi | — |
| Ví dụ 08.3 (bản v1: bảng biến cố, $1/19$) | giữ số, nội dung mới: đầu ra đúng trên năm bộ (biên tập v1, quyết định 10) | không nơi nào trích |
| Nhận xét 08.20 (bản v1: nhầm lẫn "tỷ lệ cố định") | giữ số, nội dung mới: "Hồ chứa không trọn khóa" (biên tập v1, quyết định 6, 8) | không nơi nào trích |
| Mệnh đề 08.27 | giữ số; thêm phần (c), cận trên $p_{FP}\le(1-e^{-km/(n-1)})^k+k/(2\sqrt n)$ (quyết định 1) | Bài 09 không trích 08.27 |
| Bài tập 08.3 | giữ số; bỏ câu (b) | không nơi nào trích |
| Đọc thêm (Welford, tương quan âm) | bỏ; tương quan âm vào chứng minh 08.27(c) | không nơi nào trích |
| Mục 2.5 (ngưỡng); Mục 3; Mục 4.6–4.7; Mục 5 cũ | Mục 3.1; Mục 3.2–3.5; Mục 5; Tóm tắt | kiểm lại khi dò chéo |

## 8. Nguồn theo mục (trang in, đã đối chiếu trong PDF)

| Mục | Nguồn |
|---|---|
| 1 | MMDS §4.1.1 tr. 132 (mô hình, kho lưu trữ), §4.1.2 tr. 133 (cảm biến: 4 byte, 10 lần/giây, "3.5 megabytes per day", $10^6$ cảm biến "3.5 terabytes" mỗi ngày; tính lại $3\,456\,000$ byte và $3{,}456\cdot10^{12}$ byte [tính lại ✓]), §4.1.3 tr. 134 (truy vấn thường trực, tức thời, Example 4.1), §4.1.4 tr. 135; BHK §6.1 tr. 181 (mô hình dòng, bộ nhớ); Bài 01 Mục 2.2 |
| 2 | MMDS §4.2.1 tr. 136–137, §4.2.2 tr. 137, §4.2.3 tr. 137–138; S1 tr. 12–16 (S1 tr. 14 dùng $x$ cho số truy vấn một lần, ghi chú dùng $\mu_1$ như Bài 01) |
| 3 | MMDS §4.2.4 tr. 138 (ngưỡng giảm, hạ ngưỡng nhiều hơn 1, chỉ mục theo mã băm); S1 tr. 17–21 (mẫu cỡ cố định, hồ chứa, chứng minh quy nạp); MMDS §4.5.5 tr. 148–149 (hồ chứa trong AMS, chỉ nhắc) |
| 4 | MMDS §4.3.1 tr. 139–140, §4.3.2 tr. 140, §4.3.3 tr. 140–141 (Example 4.3, 4.4); CS246-16 tr. 22–25 (một hàm băm), tr. 31–32; CS246-17 tr. 4–8 (mảng 11 bit) |
| 5 | MMDS §4.3.3 tr. 141, Ex 4.3.3 tr. 142; CS246-16 tr. 32 (đường cong theo số hàm băm); định cỡ: hệ quả trực tiếp của Định lý 08.28, không cần nguồn ngoài |
| Đọc thêm | Welford, B. P. (1962), "Note on a method for calculating corrected sums of squares and products", *Technometrics* 4(3), 419–420 |
| Ứng dụng | U1–U9 (§2.4), đã mở 2026-12-23 |

**Lệch in của sách (ghi vào `review-log.md`):** MMDS Example 4.4 tr. 141 in $(1-e^{-1/4})^2=0{,}0493$; đúng là $0{,}0489$ [tính lại ✓] (CS246-16 tr. 32 in đúng $0{,}0489$). Không tìm thấy lệch số khác ở §4.1–4.3.

## 9. Tình huống áp dụng (GC-DSFA-11, GC-DSFA-12) và nhầm lẫn có nguồn (GC11)

### 9.1 Tình huống

| Số | Tình huống | Giả thiết | Con số |
|---|---|---|---|
| 08.1 | Nghiên cứu truy vấn lặp với ngân sách cố định (ngưỡng giảm dần, Mục 3.1) | đúng | $10^8$ người dùng × 30 truy vấn mỗi tháng: $r=3\cdot10^9$ bộ; ngân sách $G=10^8$ bộ; tỷ lệ $1/10$ cho kỳ vọng $3\cdot10^8>G$; tỷ lệ cần $1/30$; với $b=2^{32}$ thùng, ngưỡng dừng quanh $\tau+1\approx2^{32}/30\approx1{,}43\cdot10^8$; giữ $\approx3{,}3\cdot10^6$ người [tính lại ✓]. Câu "quanh" là kỳ vọng, không phải giá trị chắc chắn |
| 08.2 | Lọc $10^9$ địa chỉ trong 1 GB (bộ lọc Bloom, Mục 4–5) | đúng | $\beta=8$, CHỌN-K cho $k=6$; $p(6)\approx0{,}0216$ là **cận dưới** của $p_{FP}$ (Mệnh đề 08.27): trên $10^6$ thư từ địa chỉ ngoài danh sách, kỳ vọng số lần tra đĩa xác minh từ khoảng $21\,577$ trở lên, thay vì $10^6$ [tính lại ✓] |
| 08.3 | Gỡ địa chỉ bằng cách xóa bit | **vi phạm** giả thiết "không bit nào bị xóa" của Định lý 08.25 | $\beta=8$, $k=6$: mỗi bit của địa chỉ bị gỡ còn được các địa chỉ khác đặt với kỳ vọng $(m-1)k/n\approx0{,}75$ lần; sáu bit → kỳ vọng $\approx4{,}5$ lần đặt của các địa chỉ hợp lệ bị xóa [tính lại ✓], nên mỗi lần gỡ làm tối đa khoảng 4,5 địa chỉ hợp lệ bị loại (âm giả); 1 000 lần gỡ: tới khoảng 4 500. Ví dụ tính tay: Bài tập 08.6 trên mảng 11 bit (gỡ 159 làm 585 bị loại [tính lại ✓]). Kết luận: cấu trúc này không hỗ trợ gỡ; ghi chú không trình bày biến thể đếm (ngoài nguồn) |

### 9.2 Nhầm lẫn có nguồn (đặt cạnh khối liên quan, không thành mục riêng)

| Nhầm lẫn | Nguồn nêu | Chỗ sửa trong ghi chú |
|---|---|---|
| Giữ $1/10$ số bộ thì tỷ lệ lặp trên mẫu bằng tỷ lệ thật | MMDS §4.2.1 tr. 136–137; S1 tr. 14 | Mệnh đề 08.6 |
| Mẫu theo khóa có cỡ cố định | MMDS §4.2.4 tr. 138 ("the sample will grow") | Hệ quả 08.12, Ví dụ 08.7 |
| Muốn mẫu cỡ $s$ thì giữ mỗi phần tử với một tỷ lệ cố định | S1 tr. 18 (yêu cầu xác suất $s/n$ ở mọi thời điểm) | Ví dụ 08.9, Nhận xét 08.20 |
| Bộ lọc trả "cho qua" nghĩa là khóa có trong tập | PostgreSQL F.6 ("must always be rechecked"); Cassandra ("can not guarantee that the data exists") | đoạn sau Định lý 08.25 |
| Thêm hàm băm luôn giảm dương giả | CS246-16 tr. 32 (đường cong theo số hàm băm) | Nhận xét 08.30 |
| $p(k)=(1-e^{-km/n})^k$ là xác suất dương giả chính xác | MMDS §4.3.3 tr. 140 dùng xấp xỉ $(1-\epsilon)^{1/\epsilon}\approx1/e$ | Mệnh đề 08.27, Ví dụ 08.16, Nhận xét 08.30 |

## 10. Gói mã `materials/lec-08/code/` (NT-DSFA-14 bước 7, NT-DSFA-16 e; viết mới, Bài 08 chưa có gói)

Khuôn: gói Bài 06/07 (`BoDem`, `check_practice.py`, `practice-README.md`): docstring tiếng Việt, "Mã do học phần viết; Python >= 3.10, chỉ thư viện chuẩn" (`random`, `math`, `fractions`, `itertools`, `heapq`), tên biến ASCII, dấu chấm thập phân trong đầu ra (ngoại lệ VP-DSFA-4), hạt giống cố định.

| Tệp | Hàm (trùng tên thủ tục) | Bộ đếm | Dùng ở |
|---|---|---|---|
| `bo_dem.py` | lớp `BoDem`: `phep_bam`, `phep_ghi`, `phep_doc_bit`, `so_ngau_nhien` | — | mọi tệp |
| `du_lieu.py` | `dong_cam_bien()`, `nam_bo()`, `ma_ten()`, `dong_muoi_phan_tu()`, `tap_11_bit()`, `truy_van_11_bit()` | — | mọi tệp |
| `mo_hinh_dong.py` | `khoi_tao`, `cap_nhat`, `tra_loi` (GIÁ-TRỊ-LỚN-NHẤT), `so_bit_bo_dem(r)` | phép so sánh | Mục 1; kiểm $M$, $T$, $27/8$, 29 bit |
| `lay_mau_theo_khoa.py` | `trich_khoa`, `so_nguong`, `lay_mau_theo_khoa`, `lay_mau_tung_bo`, `h_omega`, `ty_le_lap` | phép băm, phép ghi | Mục 2; kiểm ba ngưỡng 3/4/5 bộ, $\omega\in\{3,4,5\}$, $1/29$ (liệt kê kỳ vọng bằng `Fraction`) |
| `nguong_giam_dan.py` | `ha_nguong`, `lay_mau_nguong_giam` | phép băm, phép ghi, phép bỏ | Mục 3.1; kiểm vết $G=3$ ($\tau=9,6,3$) và $G=2$ (mẫu rỗng, $\tau=-1$) |
| `ho_chua.py` | `nap_ho`, `rut_vi_tri`, `ho_chua`, `liet_ke_co_mat(s, r)`, `so_lan_ghi_ky_vong(s, r)` | số ngẫu nhiên, phép ghi | Mục 3.2–3.5; kiểm $[z,c]$, $2/5$ trên 60 kết cục, 12 kết cục $r=4$, $1\,020{,}53$ |
| `bloom.py` | `bam_k` (gồm `h1_le`, `h2_chan` của mảng 11 bit), `dat_bit`, `xay_bloom`, `doc_bit`, `kiem_tra_bloom`, `go_bit` (chỉ cho Bài tập 08.6) | phép băm, phép đọc bit | Mục 4; kiểm `10100101010`, 118 loại, 29 lọt, gỡ 159 làm 585 bị loại |
| `chon_k.py` | `mat_do_q`, `p_xap_xi`, `p_fp_chinh_xac` (quy hoạch động trên số bit 1), `chon_k`, `dinh_co_bloom` | — | Mục 4.5, 5; kiểm $0{,}1951$, $0{,}1897$, $0{,}1768$; $k=6$ ở $\beta=8$; $(10,7)$ với $p_0=0{,}01$; $(9,6)$ với $p_0=0{,}0215$ |
| `check_practice.py` | kiểm mọi con số đánh dấu [tính lại ✓] trong ghi chú (danh sách = `chk-so.py`) | — | — |
| `practice-README.md` | môi trường, bảng "Thủ tục | Hàm | Tệp", lệnh chạy `python check_practice.py` trong thư mục `code/`, kết quả mong đợi | — | — |

Khối mã trong ghi chú (```` ```python fold ````, mỗi khối 10–30 dòng, chép nguyên văn từ tệp, bản rút không bộ đếm; tổng ≈ 120 dòng): Mục 1 `khoi_tao`/`cap_nhat`/`tra_loi`; Mục 2 `trich_khoa`, `so_nguong`, `lay_mau_theo_khoa`; Mục 3 `ha_nguong`, `lay_mau_nguong_giam`, `ho_chua`; Mục 4 `xay_bloom`, `kiem_tra_bloom`; Mục 5 `chon_k`, `dinh_co_bloom`.

Bảng thủ tục ↔ hàm: KHỞI-TẠO/CẬP-NHẬT/TRẢ-LỜI ↔ `khoi_tao`/`cap_nhat`/`tra_loi`; TRÍCH-KHÓA ↔ `trich_khoa`; SO-NGƯỠNG ↔ `so_nguong`; LẤY-MẪU-THEO-KHÓA ↔ `lay_mau_theo_khoa`; LẤY-MẪU-TỪNG-BỘ ↔ `lay_mau_tung_bo`; HẠ-NGƯỠNG ↔ `ha_nguong`; LẤY-MẪU-NGƯỠNG-GIẢM ↔ `lay_mau_nguong_giam`; NẠP-HỒ ↔ `nap_ho`; RÚT-VỊ-TRÍ ↔ `rut_vi_tri`; HỒ-CHỨA ↔ `ho_chua`; BĂM-K ↔ `bam_k`; ĐẶT-BIT ↔ `dat_bit`; XÂY-BLOOM ↔ `xay_bloom`; ĐỌC-BIT ↔ `doc_bit`; KIỂM-TRA-BLOOM ↔ `kiem_tra_bloom`; CHỌN-K ↔ `chon_k`; ĐỊNH-CỠ-BLOOM ↔ `dinh_co_bloom`.

Cách kiểm: `cd 2627-1/materials/lec-08/code && ../../../../../.venv/bin/python check_practice.py` in "Tất cả kiểm tra đạt" và thoát mã 0; mỗi `assert` so số với dung sai $10^{-4}$ (số thực) hoặc bằng nhau tuyệt đối (`Fraction`, vết).

## 11. Bài tập (BT-DSFA-1–11)

### 11.1 Bài tập cuối mục trong ghi chú (có gợi ý và lời giải gập, "**Câu (a).**", "**Kiểm tra lại.**", BT-DSFA-4/5)

| Số | Mục | Nội dung | Kiểm |
|---|---|---|---|
| 08.1 | 1 | Trạng thái $(r,\sum x,\sum x^2)$ cho phương sai; dòng cảm biến | $\sigma^2=129/8-(27/8)^2=303/64=4{,}734375$ [tính lại ✓] |
| 08.2 | 2 | Khóa (người dùng, thời điểm) thay vì người dùng | tỷ lệ lại về $1/29$ với $\mu_1=\mu_2=10$ (mỗi bộ thành một khóa riêng) [tính lại ✓] |
| 08.3 | 2 | Ngưỡng "$\le20$" thay "$<20$" trên $b=100$ | $21\%$ thay $20\%$ [tính lại ✓] |
| 08.4 | 3 | 10 bộ của An trong 1 000 bộ, hồ chứa $s=100$ | kỳ vọng 1; $\Pr[\text{không bộ nào}]\approx0{,}347$; $\Pr[\text{đủ 10}]\approx6{,}6\cdot10^{-11}$ [tính lại ✓] |
| 08.5 (mới) | 3 | Ngưỡng giảm dần với $G=2$ trên năm bộ An, Bình, An, An, Chi (mã 0, 7, 0, 0, 4): (a) vết; (b) chứng minh khóa có hơn $G$ bộ không bao giờ ở lại | (a) $\tau=9,9,6,-1,-1$; mẫu cuối rỗng [tính lại ✓] |
| 08.6 (mới) | 4 | Mảng 11 bit của Ví dụ 08.12: gỡ 159 bằng cách xóa bit 7 và 0; truy vấn 585 và 29 | mảng `00100100010`; 585 bị loại (âm giả); 29 bị loại [tính lại ✓]; nêu giả thiết của Định lý 08.25 bị vi phạm |
| 08.7 | 5 | Danh sách tăng gấp đôi, giữ $n$ ($\beta=4$) | $p(6)\approx0{,}2198$; $k^*\approx2{,}77$; $p(2)\approx0{,}1548$, $p(3)\approx0{,}1469$ → $k=3$ [tính lại ✓] |

### 11.2 `exercises.md` (chỉ bài giáo trình; BT-DSFA-1; số hiệu tăng theo mức như mẫu Bài 13; cập nhật 2026-12-23 theo tệp bài tập mới)

| Mới | Số ở dàn ý trước | Cũ (`exercises.md` 2026-11) | Mức | Nguồn (MMDS chỉ số bài và §; BHK trang in 204) | Mục, mục tiêu |
|---|---|---|---|---|---|
| 08.8 | 08.11 | 08.6 | nhận biết | BHK §6.6, bài 6.3, tr. 204 (chọn hàng qua phần tử) | 3, M4 |
| 08.9 | 08.10 | 08.7 | nhận biết | BHK §6.6, bài 6.2, tr. 204 (dùng 08.8) | 3, M4 |
| 08.10 | 08.9 | 08.8 | tính toán, chứng minh | BHK §6.6, bài 6.1 câu 2, tr. 204 (câu 1 bỏ: trùng trường hợp $s=1$ của Thuật toán 08.16 và lời giải 08.9) | 1, 3, M1, M4 |
| 08.11 | 08.12 | 08.9 | tính toán, chứng minh | BHK §6.6, bài 6.4, tr. 204 (dùng 08.10(b)) | 1, 3, M1, M4 |
| 08.12 | 08.13 | 08.10 | tính toán | MMDS §4.3.4, bài 4.3.1 ($k=3,4$; hai cận của Mệnh đề 08.27) | 4–5, M6 |
| 08.13 | 08.15 | 08.12 | tính toán, chứng minh | MMDS §4.3.4, bài 4.3.3 (số hàm băm tối ưu; kiểm lại dùng 08.12) | 5, M6 |
| 08.14 | 08.14 | 08.11 | vận dụng | MMDS §4.3.4, bài 4.3.2 (bộ lọc chia mảng; dữ kiện $n=8$, $m=2$, $k=2$ của Ví dụ 08.14) | 4, M6 |
| 08.15 | 08.8 | 08.13 | vận dụng | MMDS §4.2.5, bài 4.2.1 (lược đồ Grades, chọn khóa) | 2, M2 |
| 08.16 | — | — | thực hành | BHK bài 6.2 trên dòng bảy phần tử của Ví dụ 08.9 (`ho_chua`) | 3, M4 |
| 08.17 | — | — | thực hành | MMDS bài 4.3.1 và 4.3.3 trên ví dụ lọc thư (`chon_k`) | 5, M6 |
| 08.18 | — | — | thực hành | MMDS bài 4.3.2 với $n=8$ và $n=16$, $m=2$, $k=2$ | 4, M6 |

Số kiểm lại và chỗ chỉnh bài sách (BT-DSFA-6): xem báo cáo người viết bài tập, ghi vào `review-log.md`. Phủ (BT-DSFA-7): mỗi mục 1–5 và mỗi mục tiêu M1–M6 có ít nhất một bài tính hoặc chứng minh (bảng §6.1); M3 và M5 chỉ có bài trong ghi chú (08.5, 08.6), vì giáo trình không có bài tương ứng.

### 11.3 Recitation (60 phút, 11 trang: trang tiêu đề + 5 bài)

08.15 (MMDS bài 4.2.1, §4.2.5; 2 trang), 08.10 (BHK bài 6.1 câu 2, §6.6, tr. 204; 2 trang, câu 1 đã bỏ), 08.9 (BHK bài 6.2, §6.6, tr. 204; 2 trang), 08.12 (MMDS bài 4.3.1, §4.3.4; 2 trang), 08.14 (MMDS bài 4.3.2, §4.3.4; 2 trang). Cùng năm bài như bản trước, chỉ đổi số. Số bài, mục, trang ghi trong storyboard và ghi chú người nói.

## 12. Câu hỏi mở cho điều phối viên (không gửi tác giả)

| # | Câu hỏi | Đề xuất |
|---|---|---|
| Q1 | Giữ số hiệu `08.1`–`08.30` (đổi nội dung của 08.4, 08.5, 08.7, 08.31) hay đánh lại từ đầu theo thứ tự mới? | **Giữ** như §7.3: chỉ phải sửa "Mục 1.4" → "Mục 1.3" và "Ví dụ 08.17" ở Bài 09–11; số đổi nội dung không được bài nào trích |
| Q2 | Thêm Mệnh đề 08.31 + Thuật toán 08.32 (định cỡ theo $p_0$) — nội dung mới không có trong MMDS §4.3 | **Thêm**: hệ quả trực tiếp của Định lý 08.28, là giới hạn L6 thật của Cassandra/RocksDB; ≈ 450 từ, nằm trong ngân sách |
| Q3 | Tính chất T3 (không cấu trúc $n$ bit nào trả lời đúng mọi truy vấn) là lập luận đếm do học phần viết, không có trong nguồn | **Giữ** dạng 4 dòng trong Mục 4.1 (lý do phải chấp nhận sai); nếu điều phối viên muốn chỉ dùng nội dung có nguồn, hạ thành một câu không chứng minh |
| Q4 | Bài tập 08.15 (MMDS Ex 4.3.3) trùng Định lý 08.28 của ghi chú | **Giữ** với số liệu $\beta=10$, lời giải áp dụng định lý; phương án khác: bỏ khỏi `exercises.md` và để 7 bài |
| Q5 | Ứng dụng OpenTelemetry `TraceIdRatioBased` đã bị tài liệu đánh dấu cũ | **Giữ** kèm một câu nêu trạng thái; nếu muốn chỉ hệ thống hiện hành, thay bằng ClickHouse làm ví dụ duy nhất của mạch 2 |
| Q6 | HBase, Bigtable, Chrome Safe Browsing chưa kiểm được nguồn | **Không dùng** trừ khi người viết mở được trang chính thức và trích đúng; ba ứng dụng Bloom (Cassandra, RocksDB, PostgreSQL) đã đủ |
| Q7 | Recitation 12 trang với 5 bài | **Giữ** 12; nếu thời gian chạy thử vượt 60 phút, bỏ 08.10 (BHK 6.2 gần trùng 08.9 câu 1) |
