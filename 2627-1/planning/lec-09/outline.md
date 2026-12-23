# Bài 09: Dòng dữ liệu: đếm, mômen và cửa sổ — dàn ý dựng lại (2026-12-23)

> Tệp planning, không công khai. Thay toàn bộ dàn ý cũ của Bài 09 (7 mạch, 111 trang; bản cũ còn trong git). Ghi chú cũ `materials/lec-09/lecture-note.md` (28 729 từ phần chữ) là nguồn để rút gọn: giữ ví dụ, chứng minh và kết quả gắn mục tiêu, bỏ hoặc chuyển phần còn lại theo §7.
>
> Căn cứ: yêu cầu của người dùng 2026-12-23 ("làm lại lần lượt Bài 02 → 10 … không hỏi lại tác giả"); `NGUYEN-TAC-HOC-PHAN.md` (GC-DSFA-1–16, BT-DSFA-1–11, NT-DSFA-14 kèm "Bố cục mạch", NT-DSFA-15, NT-DSFA-16, VP-DSFA-1–10); `NGUYEN-TAC-GHI-CHU.md` GC1–GC30; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; `NGUYEN-TAC-BAI-TAP.md`; `sources/source.md` (Bài 9 = MMDS §4.4–4.7 và UMass Count-Min; Buổi 2 và Buổi 6–7 của đề cương); dàn ý mẫu `planning/lec-13/outline.md`; dàn ý đã duyệt của Bài 08 `planning/lec-08/outline.md` (số hiệu 08.1–08.3, 08.6, 08.8–08.30 giữ nghĩa cũ; "Bài 08, Mục 1.4" cũ thành **Mục 1.3**; trích dẫn ghi "(theo dàn ý Bài 08)").
>
> Người lập: tác tử lập kế hoạch (giai đoạn I.1–I.2). Viết tắt nguồn: **MMDS** = Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3, Chương 4 (`sources/reference-slides/mmds/ch4-mining-data-streams.pdf`); "tr. X" là trang in. **S1**, **S2** = Stanford CS246 (2017) *Mining Data Streams* phần 1, 2 (`stanford-cs246-2017/streams-1.pdf`, `streams-2.pdf`), số trang chiếu. **UM8**, **UM10** = UMass CS514, bài 8 (median trick, HyperLogLog) và bài 10 (Count-Min), số trang chiếu (`umass-cs514/lecture8-hyperloglog.pdf`, `lecture10-count-min.pdf`). **BHK** = Blum, Hopcroft, Kannan, *Foundations of Data Science*. Mọi con số trong tệp đã tính lại bằng `scratchpad/lec09/chk-so.py` (đánh dấu [tính lại ✓]); tác tử soạn và vai rà toán vẫn phải tự tính lại.
>
> "Bước k" là vị trí k trong trình tự NT-DSFA-14 (bài toán → ví dụ → ứng dụng → tính chất → ý tưởng → giả mã → cài đặt → đánh giá → cải tiến → bài tập); không xuất hiện trong chữ sinh viên đọc (GC-DSFA-16). "Gk" là giới hạn đánh số mở bước cải tiến kế tiếp.

## 0. Tóm tắt quyết định

- **Hai bài toán** (NT-DSFA-16(d): tối đa hai bài toán, mỗi bài toán một thuật toán chính).
  - **B1. Đếm trên toàn dòng**: ước lượng các đại lượng của bảng tần suất $(f_u)_{u\in\mathcal U}$ sau $r$ phần tử: số phần tử phân biệt $F_0$, mômen bậc hai $F_2$, tần suất $f_u$ của một phần tử được hỏi. Cả ba là hàm của cùng bảng tần suất; lời giải chính xác cần giữ cả bảng.
  - **B2. Đếm trong cửa sổ trượt**: số bit 1 trong $k\le N$ vị trí cuối của một dòng bit (dòng bit "phần tử $x_i$ có phải là $u$ không").
- **Thuật toán chính.**
  - B1: **Flajolet–Martin** (FM), vòng đầy đủ ở mạch 2. Lý do: MMDS §4.4.2 (tr. 143) đặt FM làm lời giải trục của bài toán đếm phân biệt; có tính chất bài toán chứng minh được (đếm chính xác cần $|\mathcal U|$ bit), bất biến đơn giản ($R$ = đuôi dài nhất), định lý xác suất hai phía có chứng minh đầy đủ, phép hợp bằng $\max$; Redis, BigQuery, Spark dùng biến thể HyperLogLog của cùng ý tưởng (§2.1). Đề cương Buổi 6 đặt FM, AMS, DGIM cùng buổi.
  - B2: **DGIM**, vòng đầy đủ ở mạch 4. Lý do: là thuật toán duy nhất của MMDS §4.6 cho bài toán; có cận dưới $N$ bit cho lời giải chính xác (MMDS §4.6.1, tr. 151), bất biến sáu quy tắc, cận sai số 50%, chi phí khấu hao; đề cương Buổi 6 có hoạt động "cài đặt DGIM".
- **Chuỗi cải tiến** (bước 9, vòng ngắn: ý tưởng, giả mã, chạy tay, kết quả, chi phí; mỗi bước mở bằng một giới hạn đánh số của bước trước):
  - B1 (mạch 3): **G1** một hàm băm cho ước lượng là lũy thừa của 2 và dao động mạnh (ba hàm băm khác trên dòng mười lăm phần tử cho 2, 8, 16 khi $d=4$; với $d=1\,000$, $\lambda=4$ cận chỉ bảo đảm $\ge0{,}615$, chính xác $0{,}763$ [tính lại ✓]) → **gộp nhiều hàm băm: trung bình trong nhóm rồi trung vị** (MMDS §4.4.3 tr. 144; UM8 tr. 3–5). **G2** $F_0$ không thấy mức lặp: hai dòng cùng $r=100$, $d=11$ có $F_2=910$ và $8\,110$ [tính lại ✓] → **biến AMS** cho $F_2$ (MMDS §4.5.2–4.5.5). **G3** $F_2$ cho biết dòng lệch nhưng không chỉ ra phần tử nào lặp nhiều → **phác thảo Count-Min** cho $f_u$ (UM10 tr. 8–19).
  - B2 (mạch 5): **G4** mỗi phần tử một DGIM: $10^6$ URL × 266 byte = 266 MB [tính lại ✓], và MMDS §4.7.1 (tr. 157–158): "might work for movies … but it would fail … too many Amazon products and too many tweeters" → **cửa sổ suy giảm mũ và phần tử phổ biến** (MMDS §4.7.2–4.7.3, tr. 158–160).
  - Giới hạn ngoài phạm vi, chỉ nêu ở Đọc thêm: giảm sai số DGIM bằng $\omega-1$ hoặc $\omega$ thùng mỗi cỡ (MMDS §4.6.6) và tổng số nguyên (MMDS §4.6.7); HyperLogLog (chỉ ở bảng ứng dụng, UM8 không cho cơ chế chuẩn, `sources/source.md`).
- **Vai của AMS và Count-Min.** Hai thuật toán này giải các câu hỏi khác của cùng B1 nên là thuật toán **phụ trợ có vòng rút gọn** trong mạch cải tiến (NT-DSFA-16(d)); chúng giữ đủ giả mã, chạy tay, định lý chính có chứng minh (Định lý 09.20 không chệch; Định lý 09.29 bảo đảm Count-Min, Bài 10 trích).
- **Thuật toán phụ trợ khác**: AMS trên dòng chưa biết độ dài (hồ chứa vị trí, dùng Thuật toán 08.16) rút còn một khối giả mã, một vết, một mệnh đề; Hệ quả mômen bậc $p$ còn một khối và một dòng số.
- **Ví dụ xuyên suốt** (VP-DSFA-6, gọi bằng tên đối tượng, giữ từ ghi chú cũ):
  - "dòng mười lăm phần tử" $\mathrm{a,b,c,b,d,a,c,d,a,b,d,c,a,a,b}$: $f=(5,4,3,3)$, $F_0=4$, $F_1=15$, $F_2=59$, $F_3=243$; $\mathrm a$ xuất hiện 3 lần trong 8 vị trí cuối [tính lại ✓]. Dùng cho FM (sáu hàm băm), gộp, AMS, Count-Min $2\times3$, cửa sổ suy giảm $c=1/2$, và dòng bit của $\mathrm a$ ở Mục 1.
  - "cửa sổ của MMDS Hình 4.2": dòng bit `1011011000101110110010110` với sáu thùng (MMDS tr. 152) cho DGIM.
  - "hai dòng một trăm phần tử" ($F_0=11$; $F_2=910$ và $8\,110$) cho G2; "hai phim" (A bán đều 10 tuần, B chỉ tuần cuối; $c=0{,}1$: $6{,}51$ so với $2$ [tính lại ✓]; S1 tr. 28 và MMDS tr. 157–158) cho G4.
- **Độ dài dự kiến**: khoảng 15 500 từ phần chữ (`wc -w`, không tính khối mã; nhắm 12 000–16 000, trần 20 000), giảm từ 28 729 (§7.2). Khối mã khoảng 220 dòng, tính riêng.
- **Trang chiếu**: 70 trang giảng (trần 72) + 13 trang recitation (trần 14); 6 mạch (§4.2).
- **Đánh số**: đánh lại từ đầu theo thứ tự mới; bảng cũ → mới ở §7.3 cho hai chỗ ngoài Bài 09 trích số (Bài 01 dòng 1261: Bổ đề 09.32; Bài 10 dòng 28, 79, 2107: Định lý 09.37). Không bài nào trong Bài 11–13 trích số hiệu Bài 09.

## 1. Tên bài, câu hỏi trung tâm, đối tượng

### 1.1 Tên bài và câu hỏi trung tâm (dòng đi vào ghi chú; `no-ai-slop` Edit)

- Tiêu đề cấp một: `# Bài 09 — Dòng dữ liệu: đếm, mômen và cửa sổ` (giữ tên trong `sources/source.md`, `NGUYEN-TAC-HOC-PHAN.md` mục 0 và tên tệp deck `lecture-09-dong-du-lieu-dem-momen-va-cua-so.html`; toàn tiếng Việt, VP-DSFA-10).
- Câu hỏi trung tâm (một câu, một ý; chỉ dùng từ sinh viên có trước bài, VP25):

  > Chỉ đọc mỗi phần tử một lần và giữ vài trăm byte, ta đếm gần đúng được số giá trị khác nhau và số lần xuất hiện gần đây với sai số bao nhiêu?

  Tránh "phác thảo", "mômen", "cửa sổ" (thuật ngữ mới của bài). Số liệu (IPv4 $2^{32}$ bit = 512 MiB; cửa sổ $10^9$ bit = 125 MB [tính lại ✓]) vào đoạn mở Mục 1, không vào câu hỏi.
- Đối tượng của đoạn dẫn (GC16; bằng lời, không ký hiệu, không số hiệu):
  - đếm số phần tử khác nhau bằng độ dài đuôi dài nhất của giá trị băm (Flajolet–Martin), và gộp nhiều hàm băm để giảm sai số;
  - đo mức lặp lại của dòng bằng biến ngẫu nhiên đếm từ một vị trí chọn ngẫu nhiên (AMS);
  - ước lượng số lần xuất hiện của từng phần tử bằng bảng đếm nhiều hàng và phép lấy cực tiểu (Count-Min);
  - đếm bit 1 trong một cửa sổ gần đây bằng các thùng có cỡ lũy thừa của 2 (DGIM), và thay cửa sổ cứng bằng trọng số giảm theo tuổi.

### 1.2 Thuật toán chính, cải tiến và giới hạn nối các bước

| Bài toán | Thuật toán | Vai | Giới hạn mở bước sau |
|---|---|---|---|
| B1 | **FM** (Thuật toán 09.9) | chính | G1: một hàm băm, ước lượng lũy thừa của 2, dao động (Ví dụ 09.7; Định lý 09.11 với $\lambda=4$ chỉ cho $\ge0{,}615$) |
| B1 | **GỘP-ƯỚC-LƯỢNG** (Thuật toán 09.15) | cải tiến | G2: $F_0$ không phân biệt hai dòng cùng $d$ khác mức lặp (Ví dụ 09.2) |
| B1 | **AMS** (Thuật toán 09.19; hồ chứa vị trí 09.22) | phụ trợ, vòng rút gọn | G3: $F_2$ không chỉ ra phần tử nặng |
| B1 | **Count-Min** (Thuật toán 09.26) | phụ trợ, vòng rút gọn | ngoài phạm vi: phần tử nặng trong cửa sổ (Đọc thêm, một câu) |
| B2 | **DGIM** (Thuật toán 09.33) | chính | G4: một DGIM cho mỗi phần tử quá tốn khi có $10^6$ phần tử; cửa sổ cứng (MMDS tr. 157–158) |
| B2 | **PHẦN-TỬ-PHỔ-BIẾN** trên cửa sổ suy giảm (Thuật toán 09.41) | cải tiến | ngoài phạm vi: giảm sai số DGIM, tổng số nguyên (Đọc thêm) |

## 2. Hai bài toán: đặc tả, ví dụ, ứng dụng, tính chất (bước 1–4)

### 2.1 Đặc tả và ví dụ (Mục 1 của ghi chú)

**B1. Đếm trên toàn dòng (Định nghĩa 09.2).**
- Đầu vào: dòng $x_1,\ldots,x_r$ trên tập vũ trụ $\mathcal U$, đọc một lượt (Định nghĩa 08.1); một truy vấn đến sau phần tử thứ $r$ bất kỳ.
- Đầu ra: ước lượng của $F_0=d$, của $F_2$, hoặc của $f_u$ cho $u$ được hỏi; kèm bảo đảm dạng "sai không quá hệ số/lượng $\ldots$ với xác suất ít nhất $1-\delta$".
- Giới hạn tài nguyên: bộ nhớ đo bằng bit hoặc từ máy (Định nghĩa 08.3; Bài 08, Mục 1.3, theo dàn ý Bài 08), nhỏ hơn nhiều so với $d$ và $|\mathcal U|$; thời gian mỗi phần tử $O(1)$ phép băm hoặc $O(t)$ với $t$ hàng.
- Ví dụ (bước 2): Ví dụ 09.1 (dòng mười lăm phần tử: $F_0=4$, $F_2=59$, $f_{\mathrm a}=5$) và Ví dụ 09.2 (hai dòng một trăm phần tử: $F_2$ trong khoảng 57–147 khi $r=15$, $d=4$ [tính lại ✓]; $910$ và $8\,110$ khi $r=100$, $d=11$ [tính lại ✓]). Lời giải chính xác: bảng băm $d$ khóa, hoặc véc-tơ bit $|\mathcal U|$ bit cho $F_0$ (IPv4: $2^{32}$ bit = 512 MiB [tính lại ✓]) — Nhận xét 09.3.
- Ứng dụng (bước 3): U1–U4 (§2.2).

**B2. Đếm trong cửa sổ trượt (Định nghĩa 09.4).**
- Đầu vào: dòng bit $x_1,\ldots,x_r\in\{0,1\}$; độ dài cửa sổ $N$ cố định trước; truy vấn $k\le N$.
- Đầu ra: ước lượng $\widehat y_k$ của số bit 1 trong $x_{r-k+1},\ldots,x_r$, sai số tương đối chặn trước.
- Giới hạn: bộ nhớ nhỏ hơn nhiều so với $N$ bit (MMDS §4.6.1 tr. 151; S1 tr. 13: $N=10^9$).
- Ví dụ (bước 2): dòng bit của $\mathrm a$ trên dòng mười lăm phần tử, `100001001000110`, 3 bit 1 trong 8 vị trí cuối [tính lại ✓]; $N=10^9$ cần 125 MB mỗi dòng bit nếu giữ nguyên cửa sổ [tính lại ✓].
- Ứng dụng (bước 3): U5–U7 (§2.2).


### 2.2 Ứng dụng thực (bước 3; tài liệu chính thức đã mở bằng WebFetch 2026-12-23; chỉ tả đúng điều tài liệu nói, không dẫn số hiệu năng)

| Mã | Hệ thống | Vai trò của thuật toán (đúng lời tài liệu) | Nguồn |
|---|---|---|---|
| U1 | Redis, kiểu HyperLogLog (`PFADD`, `PFCOUNT`, `PFMERGE`) | "a probabilistic data structure that estimates the cardinality of a set"; `PFMERGE` gộp nhiều HLL, kết quả xấp xỉ số phần tử khác nhau của hợp; ca dùng: "number of unique visitors to a web page", "unique queries performed by users in a search form every day", một HLL cho mỗi trang mỗi kỳ. Khớp B1 ($F_0$) và phép hợp bằng $\max$ (Mệnh đề 09.10). Không dẫn "12 KB", "0.81%" (số hiệu năng). | https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/ |
| U2 | Google BigQuery, hàm `HLL_COUNT.*` và `APPROX_COUNT_DISTINCT` | "The HyperLogLog++ algorithm (HLL++) estimates cardinality from sketches"; phác thảo gộp được bằng `HLL_COUNT.MERGE` / `MERGE_PARTIAL`; `APPROX_COUNT_DISTINCT` là hàm xấp xỉ không giữ phác thảo. | https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/hll_functions |
| U3 | Apache Spark SQL, `approx_count_distinct` | "Returns the estimated cardinality by HyperLogLog++. `relativeSD` defines the maximum relative standard deviation allowed." — tham số sai số chọn trước, như $q$ của Hệ quả 09.17. | https://spark.apache.org/docs/latest/api/sql/agg-functions/ |
| U4 | Redis, kiểu Count-min sketch (`CMS.INITBYPROB`, `CMS.INCRBY`, `CMS.QUERY`, `CMS.MERGE`) | "estimate the frequency of events/elements in a stream of data"; "over-counting some events due to collisions" (sai một phía, Bổ đề 09.27); tham số `error` quyết định độ rộng, `probability` quyết định số hàm băm (Định lý 09.29); kết quả dưới ngưỡng `error * total_count` nên bỏ qua; ca dùng: doanh số theo sản phẩm, một phác thảo mỗi ngày. | https://redis.io/docs/latest/develop/data-types/probabilistic/count-min-sketch/ |
| U5 | MMDS §4.4.1 (tr. 142): đếm người dùng khác nhau mỗi tháng của một trang web; Yahoo đếm người xem mỗi trang | Bối cảnh của B1 khi có nhiều dòng cùng lúc; nguồn giáo trình, không phải tài liệu hệ thống | MMDS tr. 142 |
| U6 | Apache Flink, cửa sổ trượt (sliding windows) | Lời giải chính xác của B2: "Flink creates one copy of each element per window to which it belongs … sliding windows create several of each element … a sliding window of size 1 day and slide 1 second might not be a good idea." Dùng làm bằng chứng chi phí của cách giữ nguyên cửa sổ (tính chất T4), không phải ứng dụng của DGIM. | https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/operators/windows/ (mục "Useful state size considerations") |
| U7 | Linux kernel, tải trung bình (`kernel/sched/loadavg.c`) | Chú thích nguồn: "The global load average is an exponentially decaying average of nr_running + nr_uninterruptible", cập nhật `a1 = a0 * e + a * (1 - e)`. Đây là trung bình suy giảm mũ (trọng số nhân thêm $c$ so với $D_r$ của Định nghĩa 09.39); dùng ở Mục 5, nêu rõ khác biệt hệ số. | https://github.com/torvalds/linux/blob/master/kernel/sched/loadavg.c |
| U8 | MMDS §4.7.1 (tr. 157–158): phim bán chạy "hiện nay", sản phẩm Amazon, người dùng Twitter | Bối cảnh của G4 và cửa sổ suy giảm; nguồn giáo trình | MMDS tr. 157–158 |

DGIM không có hệ thống công bố tài liệu dùng nó trực tiếp; ứng dụng của DGIM lấy từ giáo trình (S1 tr. 13: đếm lượt truy cập URL trong $N=10^9$ lượt gần nhất; MMDS §4.6, tr. 151). Ghi rõ trong ghi chú là ví dụ của giáo trình, không gán cho hệ thống thật (VP6). Không dùng câu "Count-min sketch is a probabilistic data structure used for cardinality estimation" của trang Spark (sai: Count-Min ước lượng tần suất) — rủi ro R6.

### 2.3 Tính chất của bài toán (bước 4; đặt đầu mục thuật toán chính, có chứng minh)

| Mã | Tính chất | Đặt ở | Chứng minh |
|---|---|---|---|
| T1 | **Mệnh đề 09.5**: mọi thuật toán dòng tất định trả lời đúng $F_0$ sau mọi tiền tố phải dùng ít nhất $|\mathcal U|$ bit ở trường hợp xấu nhất. | đầu Mục 2 | Đầy đủ (lập luận đếm, nâng từ Nhận xét 09.4 cũ; BHK §6.2.1 tr. 183): sau tiền tố có tập phần tử $S\subseteq\mathcal U$, hai tập $S\ne S'$ phải cho hai trạng thái khác nhau, vì với $u\in S\setminus S'$ thêm $u$ vào dòng làm $F_0$ không đổi ở $S$ nhưng tăng 1 ở $S'$; có $2^{|\mathcal U|}$ tập nên cần $|\mathcal U|$ bit. Ví dụ: IPv4 $2^{32}$ bit = 512 MiB [tính lại ✓]. |
| T2 | **Bổ đề 09.8**: dưới mô hình băm lý tưởng (Định nghĩa 09.7), $\Pr[\rho(h(u))\ge\ell]=2^{-\ell}$. | Mục 2, trước ý tưởng | Đầy đủ: $\ell$ bit cuối bằng 0, mỗi bit đều và độc lập. Kiểm liệt kê $L=6$: $\mathbb E[2^{\rho}]=4=L/2+1$ [tính lại ✓] (dùng lại ở Mệnh đề 09.14(a)). |
| T3 | **Mệnh đề 09.31**: mọi biểu diễn cho đúng số bit 1 trong cửa sổ $N$ cần ít nhất $N$ bit (kể cả khi chỉ hỏi $k=N$). | đầu Mục 4 | Đầy đủ (MMDS §4.6.1 tr. 151): hai cửa sổ khác nhau cùng biểu diễn; khác nhau lần đầu ở vị trí $k$ từ phải; Ví dụ 09.14: $w=1001$, $x=0101$, $k=3$ (MMDS Example 4.10). |
| T4 | Một biểu diễn DGIM cho mỗi phần tử: bộ nhớ tỷ lệ với số phần tử khác nhau (G4). | đầu Mục 5 | Phép đếm: $10^6$ URL × 2 130 bit ≈ 266 byte → 266 MB [tính lại ✓]. |

## 3. Thuật toán (bước 5–8 cho thuật toán chính; vòng rút gọn cho cải tiến và phụ trợ)

Mọi giả mã viết theo khuôn KHỞI-TẠO / CẬP-NHẬT / TRẢ-LỜI của Thuật toán 08.2 (theo dàn ý Bài 08). Tên hàm con viết hoa có gạch nối, dùng chung với tên hàm Python (`do_dai_duoi` ↔ ĐỘ-DÀI-ĐUÔI) và với nhãn bước trong bảng vết và chứng minh (GC29).

### 3.1 FM — chính, B1 (Mục 2; MMDS §4.4.2 tr. 143; S2 tr. 26–30)

- **Ý tưởng.** Băm mỗi phần tử thành $L$ bit; một phần tử có đuôi dài $\ell$ (ít nhất $\ell$ số 0 cuối) với xác suất $2^{-\ell}$ (Bổ đề 09.8); thấy đuôi dài $R$ gợi ý đã có khoảng $2^R$ phần tử khác nhau. Phần tử lặp lại cho cùng giá trị băm nên không làm tăng $R$ — điểm khác với đếm số lần.
- **Giả mã (Thuật toán 09.9).** KHỞI-TẠO-FM: $R\gets0$ (quy ước $R=0$ trước phần tử đầu; nêu trường hợp biên dòng rỗng: trả 0). CẬP-NHẬT-FM$(x)$: $R\gets\max(R,\ $ĐỘ-DÀI-ĐUÔI$(h(x)))$. ƯỚC-LƯỢNG-FM: trả $2^R$. ĐỘ-DÀI-ĐUÔI$(\mathbf s)$: đếm bit 0 từ phải, trả $L$ nếu $\mathbf s=0^L$. Khoảng 8 dòng.
- **Chạy tay (Ví dụ 09.5, ngay sau giả mã).** Hàm $h_1$: $\mathrm a\mapsto10110$, $\mathrm b\mapsto01011$, $\mathrm c\mapsto11100$, $\mathrm d\mapsto00111$; đuôi 1, 0, 2, 0; vết $R$ theo dòng mười lăm phần tử: $1,1,2,2,\ldots,2$; ước lượng $2^2=4=d$ [tính lại ✓]. Bảng một hàng mỗi phần tử mới (bốn hàng đầu, rồi một dòng "các phần tử sau đều lặp lại, $R$ giữ nguyên"). Nhãn bước: "băm", "đo đuôi", "cập nhật $R$".
- **Bất biến (Mệnh đề 09.10).** Sau $r$ phần tử, $R_r=\max_{u\in S_r}\rho(h(u))$ với $S_r$ là tập phần tử đã thấy; hệ quả: $R$ của hai dòng gộp bằng $\max$ của hai $R$ (cơ sở của `PFMERGE`, U1). Chứng minh quy nạp, đầy đủ.
- **Kết quả.** Định nghĩa 09.6 (độ dài đuôi $\rho$, $R$, ước lượng $2^R$); Định nghĩa 09.7 (mô hình băm lý tưởng); **Định lý 09.11** (ngưỡng hai phía, giữ từ 09.10 cũ): (a) $\Pr[2^R\ge\lambda d]\le1/\lambda$; (b) $\Pr[2^R\le d/\lambda]\le e^{-\lambda/2}$; (c) xác suất nằm giữa $\ge1-1/\lambda-e^{-\lambda/2}$. Chứng minh đầy đủ, rút từ sáu bước còn bốn (cận hợp cho (a); độc lập và $1-z\le e^{-z}$ cho (b)); bỏ hai phản ví dụ dài, giữ một câu "nếu băm không đều thì (a) sai". **Ví dụ 09.6** ($d=1\,000$, $\lambda=4$): cận $0{,}25$; $e^{-2}\approx0{,}135$; giữa $\ge0{,}615$; chính xác với $\ell_1=12$, $\ell_2=8$: $0{,}217$; $0{,}020$; $0{,}763$ [tính lại ✓]; hình `fm-nguong-hai-phia.svg` (giữ). Ghi chú phải nói rõ $0{,}615$ là cận dưới, $0{,}763$ là giá trị thật, không so hai cận như giá trị.
- **Chi phí (Mệnh đề 09.12).** Một hàm băm: $R\in\{0,\ldots,L\}$ cần $\lceil\log_2(L+1)\rceil$ bit; $L=64$ → 7 bit [tính lại ✓]; mỗi phần tử một phép băm và $O(L)$ phép bit (hoặc một lệnh đếm bit 0 cuối). Tốt nhất = xấu nhất = trung bình (không phụ thuộc dữ liệu). Không có khấu hao.
- **Trường hợp biên.** Giá trị băm $0^L$: $\rho=L$ (thật, có trong giả mã). Không thêm trường hợp biên khác.

### 3.2 GỘP-ƯỚC-LƯỢNG — cải tiến G1, B1 (Mục 3.1; MMDS §4.4.3 tr. 144; UM8 tr. 3–5; S2 tr. 30)

- **Giới hạn mở (G1).** Ví dụ 09.7 (ba hàm băm khác trên cùng dòng: $h_3$ cho 2, $h_4$ cho 8, $h_5$ cho 16 khi $d=4$ [tính lại ✓]); Mệnh đề 09.14 (kỳ vọng $2^R$ quá lớn): (a) $d=1$: $\mathbb E[2^R]=L/2+1$, $L=64$ → 33 [tính lại ✓], chứng minh đầy đủ; (b) $\mathbb E[2^R]\ge1+\frac d4(L-\ell_0+1)$ với $\ell_0=\lceil\log_2d\rceil$; $d=10^6$: cận $\approx11{,}25\,d$, giá trị đúng $\approx22{,}6\,d$ [tính lại ✓] — chứng minh (b) chuyển vào Đọc thêm. Một câu: trung vị của các lũy thừa của 2 cũng là lũy thừa của 2, $d=400$ sai ít nhất 28% [tính lại ✓] (Nhận xét 09.12 cũ thành một đoạn, không khối).
- **Ý tưởng.** Trung bình trong nhóm làm mịn (bỏ ràng buộc lũy thừa của 2); trung vị giữa các nhóm chặn ảnh hưởng của nhóm có giá trị lớn bất thường.
- **Giả mã (Thuật toán 09.15).** GỘP-ƯỚC-LƯỢNG$(Y_1..Y_q,g)$ → TRUNG-BÌNH-NHÓM, TRUNG-VỊ; 6 dòng. Chạy tay **Ví dụ 09.8**: sáu hàm băm cho $4,4,2,8,16,4$; nhóm $(4,4),(2,8),(16,4)$; trung bình $4,5,10$; trung vị $5$; trung bình thường $38/6\approx6{,}33$ [tính lại ✓].
- **Kết quả.** **Bổ đề 09.16** (mẹo trung vị): nếu mỗi ước lượng độc lập sai với xác suất $\le\eta<1/4$ thì trung vị của $q$ ước lượng sai với xác suất $\le(4\eta)^{q/2}$; chứng minh đầy đủ (đếm tập con, $\binom{q}{\ge q/2}\le2^q$). **Hệ quả 09.17**: với $\lambda=8$, $\eta=1/8+e^{-4}\approx0{,}1433$; $q=21$ → $\le0{,}0029$; $q=11$ → $\approx0{,}047$ [tính lại ✓]. Áp dụng Bổ đề 09.16 cho trung vị của các ước lượng FM đơn (nhóm cỡ 1); phần trung bình trong nhóm chỉ có lý do trực quan (MMDS không chứng minh) — ghi rõ phạm vi (R3).
- **Chi phí.** $q$ hàm băm: $q\lceil\log_2(L+1)\rceil$ bit, $q$ phép băm mỗi phần tử; $q=420$, $L=64$: $2\,940$ bit cho các $R_j$ (cũ ghi $2\,941$ gồm 1 bit cờ; quyết định: bỏ bit cờ, ghi $420\cdot7=2\,940$ bit ≈ 368 byte [tính lại ✓]).

### 3.3 AMS — phụ trợ, vòng rút gọn, mở bằng G2 (Mục 3.2; MMDS §4.5.2–4.5.5 tr. 146–149)

- **Giới hạn mở (G2).** Nhắc Ví dụ 09.2: cùng $r=100$, $d=11$, $F_2=910$ và $8\,110$; FM trả cùng một ước lượng cho hai dòng.
- **Ý tưởng.** Chọn một vị trí ngẫu nhiên $I$, đếm số lần $v_I$ phần tử $x_I$ xuất hiện từ $I$ tới cuối; $X=r(2v_I-1)$ có kỳ vọng $F_2$, vì các số $2v-1$ trên các vị trí của một phần tử $u$ là các số lẻ $1,3,\ldots,2f_u-1$, tổng $f_u^2$.
- **Giả mã (Thuật toán 09.19, biết trước $r$).** KHỞI-TẠO-AMS (chọn $s$ vị trí đều), CẬP-NHẬT-AMS (mở biến tại vị trí đã chọn; tăng $v$ khi phần tử trùng), ƯỚC-LƯỢNG-AMS (trung bình $r(2v_j-1)$); 9 dòng.
- **Chạy tay (Ví dụ 09.9, ngay sau giả mã).** Vị trí 3, 8, 13 → $x_3=\mathrm c$, $x_8=\mathrm d$, $x_{13}=\mathrm a$; $v=3,2,2$; $X=75,45,45$; trung bình $55$ so với $F_2=59$ [tính lại ✓]; hình `ams-ba-bien.svg` (giữ). Nhãn bước: "mở biến", "đếm trùng", "ước lượng".
- **Kết quả.** Định nghĩa 09.18 ($v_i$, biến AMS); **Định lý 09.20** (không chệch): chứng minh đầy đủ ba bước (nhóm vị trí theo phần tử; $v_{i_\nu}=f_u-\nu+1$; tổng số lẻ bằng $f_u^2$, chứng minh quy nạp một dòng — Bổ đề 09.21 cũ gộp vào, MMDS Ex 4.5.5). Phản ví dụ giả thiết giữ ở Tình huống 09.3 (vị trí chỉ chọn trong 5 phần tử đầu: kỳ vọng $93$ [tính lại ✓]); bỏ phản ví dụ "dùng tần suất thay $v$" ($103$) khỏi thân, giữ làm một câu hỏi tự kiểm tra. **Ví dụ 09.10** (kiểm trên mọi vị trí): $v_1..v_{15}=5,4,3,3,3,4,2,2,3,2,1,1,2,1,1$; $\sum(2v_i-1)=59$; $\mathbb E[X^2]=4\,785$; $\operatorname{Var}X=1\,304$; độ lệch chuẩn $\approx36{,}1$ [tính lại ✓] — lý do phải lấy trung bình nhiều biến và gộp như Mục 3.1. **Hệ quả 09.21** ($F_p$): $X=r\,(v^p-(v-1)^p)$; một dòng số: $F_3=243$, ba biến cho $285,105,105$, trung bình $165$ [tính lại ✓].
- **Dòng chưa biết độ dài (Thuật toán 09.22, vòng ngắn).** Giữ $s$ vị trí bằng hồ chứa (Thuật toán 08.16, Định lý 08.17, theo dàn ý Bài 08), hàm con HỒ-CHỨA-VỊ-TRÍ; chạy tay **Ví dụ 09.11**: $s=2$, tiền tố $\mathrm{a,b,c,b,d}$, rút $\xi_3=3$, $\xi_4=1$, $\xi_5=4$ → hai biến $(4,\mathrm b,1)$, $(2,\mathrm b,2)$; ước lượng $5$ và $15$, trung bình $10$, so với $F_2=7$ của tiền tố [tính lại ✓]. **Mệnh đề 09.23** (gộp 09.25 và 09.26 cũ): mỗi biến có vị trí đều trên $\{1..r\}$ và giá trị $v$ đúng, nên trung bình không chệch; chứng minh đầy đủ ngắn (dùng Định lý 08.17 và Định lý 09.20). Các biến không độc lập: một câu trong chứng minh (Nhận xét 09.27 cũ).
- **Chi phí.** $s$ biến × (vị trí, phần tử, bộ đếm): $O(s\log r)$ bit; mỗi phần tử $O(s)$ phép so sánh (hoặc $O(1)$ kỳ vọng với bảng băm theo phần tử); S2 tr. 49 dùng khoảng 100 biến (chỉ dẫn, không phải bảo đảm).

### 3.4 Count-Min — phụ trợ, vòng rút gọn, mở bằng G3 (Mục 3.3; UM10 tr. 8–19)

- **Giới hạn mở (G3).** $F_2=59$ của dòng mười lăm phần tử cho biết dòng lệch, không cho biết $\mathrm a$ chiếm 5/15. Câu hỏi đổi: ước lượng $f_u$ cho $u$ bất kỳ được hỏi.
- **Ý tưởng.** Một hàng $m$ ô: mỗi phần tử cộng 1 vào ô $h(x)$; ô của $u$ chứa $f_u$ cộng nhiễu va chạm, không bao giờ nhỏ hơn $f_u$; nhiều hàng với hàm băm độc lập, lấy cực tiểu. **Ví dụ 09.12** (ba ô của một phần tử: $104,78,90\to78$; UM10 tr. 16) đặt trước định nghĩa.
- **Giả mã (Thuật toán 09.26).** KHỞI-TẠO-CM$(t,m)$, CẬP-NHẬT-CM$(x)$ (cộng 1 vào $A_j[h_j(x)]$ mọi $j$), TRUY-VẤN-CM$(u)$ ($\min_jA_j[h_j(u)]$); 7 dòng.
- **Chạy tay (Ví dụ 09.13).** Bảng $2\times3$; $h_1$: $\mathrm a\mapsto0,\mathrm b\mapsto1,\mathrm c\mapsto2,\mathrm d\mapsto0$; $h_2$: $\mathrm a\mapsto1,\mathrm b\mapsto2,\mathrm c\mapsto1,\mathrm d\mapsto0$; sau năm phần tử $A_1=[2,2,1]$, $A_2=[1,2,2]$; cuối dòng $A_1=[8,4,3]$, $A_2=[3,8,4]$; ước lượng $8,4,3,3$ so với $5,4,3,3$ [tính lại ✓]; hình `cm-bang-2x3.svg` (giữ). Nhãn bước: "băm theo hàng", "cộng ô", "lấy cực tiểu".
- **Kết quả.** Định nghĩa 09.24 (họ băm phổ dụng: $\Pr[h(u)=h(v)]\le1/m$ với $u\ne v$; bỏ định nghĩa độc lập từng cặp và cách dựng của BHK); Định nghĩa 09.25 (phác thảo Count-Min); **Bổ đề 09.27** (ô không nhỏ hơn tần suất; đầy đủ); **Bổ đề 09.28** (nhiễu một hàng: $\mathbb E[Z_j]\le(r-f_u)/m$; với $\mathrm a$ ở Ví dụ 09.13 nếu hàm băm lấy từ họ phổ dụng: $\le10/3$ [tính lại ✓]; đầy đủ); **Định lý 09.29** (bảo đảm Count-Min; phát biểu đúng như Bài 10 dòng 28 đang nhắc lại: $m=\lceil2\kappa/\varepsilon\rceil$, $\widehat f_u\ge f_u$ và $\widehat f_u<f_u+\varepsilon r/\kappa$ với xác suất $\ge1-2^{-t}$); chứng minh đầy đủ bằng Markov (Bổ đề 01.21, nhắc ở tiên quyết) và độc lập giữa các hàng. Bỏ Định nghĩa 09.30 $(\varepsilon,\kappa)$-phần tử nặng khỏi thân: $\kappa$ được giới thiệu tại chỗ là "ngưỡng $r/\kappa$"; bài toán phần tử nặng và Hệ quả 09.38 (mọi phần tử cùng lúc, $t=\lceil\log_2(r_{\max}/\delta)\rceil$) chuyển Đọc thêm.
- **Chi phí.** $tm$ bộ đếm × $\lceil\log_2(r+1)\rceil$ bit; cập nhật và truy vấn $t$ phép băm; định cỡ: $\kappa=100$, $\varepsilon=0{,}1$, $\delta=0{,}01$ → $m=2\,000$, $t=7$, $14\,000$ bộ đếm [tính lại ✓] (Bài tập 09.5). Tốt nhất = xấu nhất.
- **Trong thực hành (Nhận xét 09.30).** Redis CMS (U4): tham số `error`/`probability` ↔ $\varepsilon/\kappa$ và $\delta$; nhắc kết quả dưới ngưỡng nên bỏ qua (đúng với vế phải của Định lý 09.29).

### 3.5 DGIM — chính, B2 (Mục 4; MMDS §4.6.1–4.6.5 tr. 151–155; S1 tr. 13–25)

- **Tính chất trước (T3).** Ví dụ 09.14 và Mệnh đề 09.31 (§2.3).
- **Ý tưởng.** Chia các bit 1 trong cửa sổ thành các thùng có cỡ lũy thừa của 2, mỗi cỡ một hoặc hai thùng; chỉ giữ cỡ và mốc phải của mỗi thùng. Truy vấn đếm đủ các thùng nằm trọn trong $k$ vị trí cuối và nửa thùng cũ nhất chạm vào; chỉ thùng cũ nhất có thể sai. So với bộ đếm của Bài 08: bộ đếm không biết bit nào rời cửa sổ.
- **Ví dụ trạng thái (Ví dụ 09.15).** MMDS Hình 4.2: bit 1 ở $r-24,r-22,\ldots$; sáu thùng (cỡ, mốc) từ cũ sang mới $(8,r-22)$, $(4,r-14)$, $(4,r-8)$, $(2,r-4)$, $(1,r-2)$, $(1,r-1)$ [tính lại ✓]; hình `dgim-trang-thai.svg` (giữ). **Định nghĩa 09.32** (thùng và sáu quy tắc, MMDS tr. 152); Nhận xét 09.43 cũ thành một câu.
- **Giả mã (Thuật toán 09.33).** CẬP-NHẬT-DGIM$(x_r)$ → XÓA-THÙNG-HẾT-HẠN, THÊM-THÙNG, GỘP-DÂY-CHUYỀN (khi có ba thùng cùng cỡ, gộp hai thùng cũ nhất, mốc là mốc của thùng mới hơn; lặp lên cỡ kế tiếp); TRUY-VẤN-DGIM$(k)$. Gộp Thuật toán 09.45 và 09.47 cũ vào một khối, hai listing trên deck (≤ 14 dòng mỗi listing).
- **Chạy tay (ngay sau giả mã).** **Ví dụ 09.16** (cập nhật, MMDS Hình 4.3): bit 1 mới ở $r+1$; hai thùng cỡ 1 cũ gộp thành $(2,r-1)$; hai thùng cỡ 2 thì dừng; theo $r'=r+1$: $(8,r'-23),(4,r'-15),(4,r'-9),(2,r'-5),(2,r'-2),(1,r')$ [tính lại ✓]; hình `dgim-cap-nhat.svg` (giữ). **Ví dụ 09.17** (truy vấn $k=10$ trên Hình 4.2): bốn thùng có mốc trong 10 vị trí cuối, $1+1+2+4/2=6$, thật $5$ [tính lại ✓]; hình `dgim-truy-van-10.svg` (giữ). Nhãn bước: "xóa thùng hết hạn", "thêm thùng", "gộp dây chuyền", "cộng các thùng", "nửa thùng cũ nhất".
- **Bất biến và tính đúng.** **Định lý 09.34** (cập nhật giữ sáu quy tắc; giữ chứng minh của 09.48 cũ, rút gọn còn ba bước: thêm thùng giữ quy tắc 1–3, 5–6; dây chuyền khôi phục quy tắc 4 từng cỡ; dừng sau ≤ $\log_2N+1$ mức).
- **Đánh giá.** **Mệnh đề 09.35** (số thùng $\le2(\lfloor\log_2N\rfloor+1)$, bộ nhớ $O(\log^2N)$ bit; $N=10^9$: $60$ thùng × $35$ bit + $30$ bit = $2\,130$ bit ≈ $266$ byte [tính lại ✓]). **Định lý 09.36** (cận sai số 50%; chứng minh năm bước giữ, gồm "+1" của S1 tr. 23; trường hợp $y_k=0$ cho $\widehat y_k=0$). Kiểm bằng mô phỏng ngẫu nhiên ở `chk-so.py`: sai số tương đối lớn nhất đúng $0{,}5$, không vượt [tính lại ✓]. **Mệnh đề 09.37** (chi phí cập nhật: xấu nhất $O(\log N)$ lượt gộp; khấu hao $\le1$ lượt gộp mỗi bit 1, phương pháp thế năng = số thùng; truy vấn $O(\log N)$; giữ chứng minh). Tốt nhất: bit 0 chỉ xóa thùng hết hạn, $O(1)$.
- **Trường hợp biên.** Mốc lưu theo mod $N$ (thật, có trong giả mã); cửa sổ chưa đầy ($r<N$) không cần xử lý riêng.
- **Trong thực hành (Nhận xét 09.38).** Gộp 09.51 cũ: lưu mốc mod $N$ (MMDS tr. 153); chi phí cửa sổ chính xác trong Flink (U6), đối chiếu với $2\,130$ bit của Mệnh đề 09.35.

### 3.6 Cửa sổ suy giảm mũ và PHẦN-TỬ-PHỔ-BIẾN — cải tiến G4, B2 (Mục 5; MMDS §4.7 tr. 157–160; S1 tr. 26–30)

- **Giới hạn mở (G4).** T4 (§2.3) và đoạn MMDS tr. 157–158; Ví dụ 09.18 (hai phim, $c=0{,}1$): phim A bán 1 vé mỗi tuần trong 10 tuần, vết $D$: $1$; $1{,}9$; $2{,}71$; …; $6{,}51$; phim B bán 2 vé tuần cuối: $2$ [tính lại ✓] (gộp Ví dụ 09.17 cũ và dòng mưa S1 tr. 28, cùng dãy số).
- **Ý tưởng.** Thay cửa sổ cứng bằng trọng số $(1-c)^{\text{tuổi}}$: cập nhật chỉ cần nhân và cộng, không phải biết phần tử nào rời cửa sổ (MMDS §4.7.2); với nhiều phần tử, chỉ giữ điểm của phần tử có điểm $\ge\theta$.
- **Kết quả.** **Định nghĩa 09.39**; **Mệnh đề 09.40** (truy hồi $D_r=(1-c)D_{r-1}+x_r$; tổng trọng số $<1/c$; đầy đủ). **Ví dụ 09.19** (điểm bốn phần tử, $c=1/2$): $D(\mathrm a)=12\,577/16\,384\approx0{,}768$; $D(\mathrm b)=8\,453/8\,192\approx1{,}032$; $D(\mathrm c)\approx0{,}129$; $D(\mathrm d)\approx0{,}071$ [tính lại ✓]. Nhận xét 09.54 cũ (so với cửa sổ trượt cùng tổng trọng số) thành một câu.
- **Giả mã (Thuật toán 09.41).** CẬP-NHẬT-PB$(x)$ → NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG; TRẢ-LỜI-PB; 8 dòng.
- **Chạy tay (Ví dụ 09.20).** $c=\theta=1/2$ trên dòng mười lăm phần tử: sau bước 3 $\{\mathrm b:1/2,\mathrm c:1\}$, sau bước 4 $\{\mathrm b:5/4,\mathrm c:1/2\}$; luôn ≤ 2 điểm; cuối dòng $\widehat D(\mathrm a)=3/4$, $\widehat D(\mathrm b)=1$ so với $0{,}768$ và $1{,}032$ [tính lại ✓]. Bảng vết: chỉ các bước có xóa hoặc tạo điểm (≤ 8 hàng).
- **Kết quả chính.** **Định lý 09.42**: số điểm được giữ $<1/(c\theta)$; chứng minh đầy đủ (tổng các điểm ≤ tổng trọng số $<1/c$, mỗi điểm giữ $\ge\theta$). Với $c=\theta=1/2$: cận $<4$, quan sát tối đa 2 — ghi đúng là cận trên, không phải giá trị.
- **Chi phí.** Mỗi phần tử $O(1/(c\theta))$ phép nhân nếu nhân trực tiếp; bộ nhớ $O(1/(c\theta))$ điểm; $c=10^{-6}$, $\theta=1/4$ → $<4\cdot10^6$ điểm [tính lại ✓] (Bài tập 09.7(a)).
- **Trong thực hành (Nhận xét 09.43).** Tải trung bình Linux (U7): cùng phép cập nhật nhân rồi cộng, khác hệ số $(1-e)$ ở số hạng mới (trung bình thay cho tổng).

## 4. Cấu trúc chương, mạch và `note-topic-id` (GC-DSFA-2, GC-DSFA-16, NT-DSFA-14 "Bố cục mạch")

### 4.1 Mục của ghi chú

Tiêu đề `##` theo quy tắc: mạch 2/4 "tên bài toán + thuật toán chính", mạch 3/5 "tên các cải tiến". Mỗi `##` từ 1 đến 5 kết thúc bằng một khối "**Câu hỏi tự kiểm tra.**" (2–3 câu, lời giải gập; GC27) và bài tập cuối mục (§11.1). Tối đa một `::: remark Nhận xét 09.k (Trong thực hành)` mỗi `##` (GC-DSFA-13): Mục 2 → 09.13, Mục 3 → 09.30, Mục 4 → 09.38, Mục 5 → 09.43; Mục 1 không có. Mục 1 mở bằng kết quả của bài trước (Định lý 08.25 của Bài 08: bộ lọc Bloom trả lời "đã thấy chưa", không trả lời "bao nhiêu") và hình cấu trúc chương `cau-truc-chuong-09.svg` (vẽ lại theo hai bài toán).

| `note-topic-id` | Tiêu đề trong ghi chú | Mạch deck | Nội dung |
|---|---|---|---|
| lec-09-topic-01 | ## Kiến thức tiên quyết (kết bằng "**Câu hỏi ôn nhanh.**") | 1 | §6.2 |
| lec-09-topic-02 | ## 1. Đếm trên dòng dữ liệu với bộ nhớ nhỏ | 1 | 1.1 Tần suất và mômen (VD 09.1, ĐN 09.1, VD 09.2); 1.2 Bài toán đếm trên toàn dòng (ĐN 09.2, NX 09.3, bảng U1–U5); 1.3 Bài toán đếm trong cửa sổ trượt (ĐN 09.4, VD 09.3, U6, ứng dụng giáo trình); Bài tập 09.1 |
| lec-09-topic-03 | ## 2. Đếm phần tử phân biệt: thuật toán Flajolet–Martin | 2 | 2.1 Tính chất của bài toán (MĐ 09.5, ĐN 09.6, ĐN 09.7, BĐ 09.8); 2.2 Ý tưởng, giả mã và chạy tay (VD 09.4, TT 09.9, VD 09.5, mã); 2.3 Đánh giá (MĐ 09.10, ĐL 09.11, VD 09.6, MĐ 09.12, NX 09.13); Bài tập 09.2 |
| lec-09-topic-04 | ## 3. Gộp ước lượng, biến AMS và phác thảo Count-Min | 3 | 3.1 Gộp nhiều hàm băm (VD 09.7, MĐ 09.14, VD 09.8, TT 09.15, BĐ 09.16, HQ 09.17); 3.2 Mômen bậc hai: biến AMS (VD 09.9, ĐN 09.18, TT 09.19, ĐL 09.20, VD 09.10, HQ 09.21, TT 09.22, VD 09.11, MĐ 09.23); 3.3 Tần suất từng phần tử: phác thảo Count-Min (VD 09.12, ĐN 09.24, ĐN 09.25, TT 09.26, VD 09.13, BĐ 09.27, BĐ 09.28, ĐL 09.29, NX 09.30); Bài tập 09.3–09.5 |
| lec-09-topic-05 | ## 4. Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM | 4 | 4.1 Tính chất của bài toán (VD 09.14, MĐ 09.31); 4.2 Thùng và sáu quy tắc (VD 09.15, ĐN 09.32); 4.3 Giả mã và chạy tay (TT 09.33, VD 09.16, VD 09.17, mã); 4.4 Đánh giá (ĐL 09.34, MĐ 09.35, ĐL 09.36, MĐ 09.37, NX 09.38); Bài tập 09.6 |
| lec-09-topic-06 | ## 5. Cửa sổ suy giảm mũ và phần tử phổ biến | 5 | VD 09.18, ĐN 09.39, MĐ 09.40, VD 09.19, TT 09.41, VD 09.20, ĐL 09.42, NX 09.43, mã; Bài tập 09.7 |
| lec-09-topic-07 | ## Đọc thêm: kỳ vọng của $2^R$, phần tử nặng và các mở rộng của DGIM (`<!-- note-collapsed -->`, GC-DSFA-15) | — | chứng minh MĐ 09.14(b); NX 09.44 (bài toán phần tử nặng, HQ mọi phần tử cùng lúc: $r_{\max}=10^9$ → $t=37$, $74\,000$ bộ đếm [tính lại ✓]); NX 09.45 (giảm sai số DGIM và tổng số nguyên, phát biểu đã sửa, R4) |
| lec-09-topic-08 | ## Tình huống áp dụng và ứng dụng | 6 (một trang) | Tình huống 09.1–09.3 (§9.1) |
| lec-09-topic-09 | ## Tóm tắt chương (bảng chọn cấu trúc + "Câu hỏi ôn cuối chương", GC-DSFA-14) | 6 | thay Mục 7 cũ |
| — | ## Bài tập củng cố; ## Tài liệu tham khảo | — | liên kết `exercises.md`; MMDS (ghi công mmds.org), UMass, Stanford, BHK |

### 4.2 Mạch trang chiếu (≤ 72 + 14; thời gian chỉ ghi ở đây)

| Mạch | Tên mạch (= `##`) | Kiểu | Nội dung chính | Trang | Phút |
|---|---|---|---|---|---|
| 1 | Đếm trên dòng dữ liệu với bộ nhớ nhỏ | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; hình cấu trúc chương; dòng mười lăm phần tử (năm con số); B1 + Ví dụ 09.2 + U1–U4; B2 + dòng bit của $\mathrm a$ + U6; fragment cho phép | 11 | 18 |
| 2 | Đếm phần tử phân biệt: thuật toán Flajolet–Martin | thuật toán | trang tiêu đề; T1 (hình đếm tập con); đuôi băm và Bổ đề 09.8; ý tưởng; giả mã; chạy tay $h_1$ (fragment); bất biến và phép hợp; Định lý 09.11 (ý tưởng chứng minh) + hình hai phía; chi phí; câu hỏi | 13 | 22 |
| 3 | Gộp ước lượng, biến AMS và phác thảo Count-Min | thuật toán (cải tiến + phụ trợ) | trang tiêu đề; G1 (ba hàm băm, kỳ vọng quá lớn) → gộp (giả mã, VD 09.8, mẹo trung vị); G2 → AMS (giả mã, ba biến, Định lý 09.20 ý tưởng, phương sai, hồ chứa vị trí một trang); G3 → Count-Min (ba ô, giả mã, bảng $2\times3$ hai trang, ý tưởng chứng minh Định lý 09.29, định cỡ); câu hỏi | 20 | 35 |
| 4 | Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM | thuật toán | trang tiêu đề; T3; trạng thái Hình 4.2; sáu quy tắc (hình); hai listing; chạy tay cập nhật và truy vấn (fragment); Định lý 09.34; bộ nhớ; cận 50% (ý tưởng chứng minh); chi phí khấu hao; câu hỏi | 15 | 26 |
| 5 | Cửa sổ suy giảm mũ và phần tử phổ biến | thuật toán (cải tiến) | trang tiêu đề; G4 (266 MB, hai phim); định nghĩa và truy hồi; điểm bốn phần tử; giả mã; vết $c=\theta=1/2$; Định lý 09.42; câu hỏi | 7 | 12 |
| 6 | Tổng kết | tổng kết | trang tiêu đề; bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`; Vấn đề trung tâm (trả lời có điều kiện); một trang tình huống; câu hỏi tự kiểm tra; tài liệu tham khảo; fragment cho phép | 4 | 7 |
| R | Recitation | thực hành | §11.3 | 13 | 60 |

Tổng 70 trang giảng, 120 phút. Trang tính đúng ≤ 50 (NT-DSFA-16(c)): dự kiến 9 (09.5, 09.10, 09.11, 09.16, 09.20, 09.29, 09.34, 09.36, 09.42). Mỗi mạch nội dung có ít nhất một hình (NT29) và một "Câu hỏi:" (NT33). Bìa (NT11, ≤ 22 âm tiết, đề xuất): "Vài trăm byte đủ để đếm gần đúng một dòng dữ liệu rất dài." (16 âm tiết).

## 5. Thuật ngữ Việt–Anh (VP-DSFA-5, VP-DSFA-10, VP2, VP4; khớp Bài 08)

| Tiếng Việt | Tên tiếng Anh | Giữ tiếng Anh? | Ghi chú |
|---|---|---|---|
| dòng dữ liệu; thuật toán dòng một lượt | data stream; one-pass streaming algorithm | không | Định nghĩa 08.1 |
| tập vũ trụ | universal set | không | |
| tần suất; mômen bậc $p$; số bất ngờ | frequency; $p$-th moment; surprise number | không | "số bất ngờ" chỉ nhắc một lần là tên MMDS của $F_2$ |
| số phần tử phân biệt | number of distinct elements, count-distinct | không | |
| phác thảo | sketch | không | |
| độ dài đuôi | tail length | không | |
| mô hình băm lý tưởng | ideal hash model | không | |
| thuật toán Flajolet–Martin | Flajolet–Martin algorithm | tên riêng | tên tác giả, giữ nguyên (như "bộ lọc Bloom") |
| HyperLogLog | HyperLogLog | tên riêng | chỉ ở bảng ứng dụng và Nhận xét 09.12 |
| mẹo trung vị; trung bình trong nhóm | median trick; mean of groups | không | |
| biến AMS (Alon–Matias–Szegedy) | AMS variable | tên riêng | viết đủ ba tên ở lần đầu |
| phác thảo Count-Min | Count-Min Sketch | tên riêng | tên do tác giả đặt, như "bộ lọc Bloom"; không dịch |
| họ băm phổ dụng | universal hash family | không | |
| cửa sổ trượt | sliding window | không | |
| thuật toán DGIM | Datar–Gionis–Indyk–Motwani algorithm | tên riêng | viết tắt tên bốn tác giả |
| thùng; mốc thời gian; mốc phải | bucket; timestamp; right end | không | |
| gộp dây chuyền | cascading merge | không | |
| cửa sổ suy giảm mũ; hằng số suy giảm | exponentially decaying window; decay constant | không | tên của cửa sổ, không phải của tổng (bản biên tập v1) |
| phần tử phổ biến | popular elements | không | bài toán đặc tả trước Thuật toán 09.38 |
| chi phí khấu hao | amortized cost | không | Bài 05 |
| cận hợp; biến chỉ báo | union bound; indicator variable | không | tiên quyết (bản biên tập v1) |
| nguyên lý chuồng bồ câu | pigeonhole principle | không | tiên quyết; Mệnh đề 09.5, 09.29 |
| bộ đệm vòng | circular buffer | không | Mục 1.3 |
| lấy mẫu hồ chứa | reservoir sampling | không | Bài 08 |

## 6. Mục tiêu, kiến thức tiên quyết, ký hiệu

### 6.1 Mục tiêu học tập (≤ 6; dạng ngắn ≤ 12 âm tiết cho deck, NT34)

| Mã | Mục tiêu (ghi chú, bản biên tập v1) | Dạng ngắn (deck) | Mục | Bài tập |
|---|---|---|---|---|
| M1 | Đặc tả hai bài toán đếm trên dòng và chọn thuật toán theo đại lượng cần đếm | Chọn thuật toán theo đại lượng cần đếm | 1, Tóm tắt | 09.1; 09.8, 09.15 |
| M2 | Chạy thuật toán Flajolet–Martin và chứng minh cận sai số của nó, kể cả khi gộp nhiều hàm băm | Chạy và chứng minh Flajolet–Martin | 2, 3.1 | 09.2, 09.3; 09.9, 09.10, 09.11 |
| M3 | Chạy biến AMS và chứng minh nó ước lượng không chệch mômen bậc hai | Chứng minh AMS không chệch | 3.2 | câu tự kiểm tra 2 của Mục 3; 09.8, 09.12, 09.13, 09.14, 09.16 (bài hồ chứa vị trí cũ đã bỏ) |
| M4 | Chọn tham số của phác thảo Count-Min và chứng minh bảo đảm sai số của nó | Chọn tham số và chứng minh Count-Min | 3.3 | 09.4; 09.17 |
| M5 | Duy trì biểu diễn DGIM và chứng minh bộ nhớ $O(\log^2N)$ bit, sai số tương đối 50% | Duy trì DGIM, chặn sai số | 4 | 09.5; 09.18, 09.19, 09.20 |
| M6 | Cập nhật cửa sổ suy giảm mũ và chặn số điểm của thuật toán phần tử phổ biến | Chặn số điểm suy giảm mũ | 5 | 09.6 (không có bài giáo trình, MMDS §4.7 không có bài tập) |

Cột "Bài tập": số trước dấu chấm phẩy là bài trong ghi chú; số sau là số cũ của `exercises.md` (09.8–09.20). Tệp mới đánh từ 09.7; cập nhật cột này khi điều phối viên báo số cuối. Hình cập nhật DGIM của ghi chú là `note-dgim-cap-nhat.svg` (dùng "cỡ", "mốc phải"); `dgim-cap-nhat.svg` giữ cho deck cũ.

Khái niệm trọng tâm (GC18, có ví dụ và phản ví dụ cạnh phát biểu): K1 độ dài đuôi và $2^R$ (ví dụ $h_1$; phản ví dụ: hàm băm $4x \bmod 32$ của MMDS Ex 4.4.1(c) chỉ cho đuôi ≥ 2 [tính lại ✓]); K2 biến AMS (ví dụ: ba biến cho $75,45,45$; phản ví dụ: vị trí chỉ chọn trong 5 phần tử đầu → kỳ vọng $93
e59$ [tính lại ✓]); K3 thùng DGIM (ví dụ Hình 4.2; phản ví dụ: ba thùng cỡ 1 vi phạm quy tắc 4).

### 6.2 Kiến thức tiên quyết (câu quy ước: "Số hiệu `08.k` chỉ ghi chú Bài 08; tương tự `01.k`, `05.k`")

| Kết quả | Số hiệu | Dùng ở |
|---|---|---|
| Thuật toán dòng một lượt; khuôn KHỞI-TẠO/CẬP-NHẬT/TRẢ-LỜI | Định nghĩa 08.1, Thuật toán 08.2 (theo dàn ý Bài 08) | mọi giả mã |
| Chi phí thuật toán dòng; số bit của bộ đếm $\lceil\log_2(r+1)\rceil$ | Định nghĩa 08.3; Bài 08, Mục 1.3 (theo dàn ý Bài 08) | chi phí mọi mục |
| Hàm băm tất định | Định nghĩa 05.17; Mệnh đề 08.10(a) | Mệnh đề 09.10 |
| Bộ lọc Bloom không âm giả | Định lý 08.25 | chỉ một câu mở Mục 1 (bản biên tập v1 bỏ gạch tiên quyết và câu so sánh Count-Min) |
| Lấy mẫu hồ chứa | Thuật toán 08.16, Định lý 08.17 | Nhận xét 09.21 (bản biên tập v1) |
| Bất đẳng thức Markov | Bổ đề 01.21 (Bài 01, phần đọc thêm); học phần Xác suất | Bổ đề 09.26 (bản biên tập v1; ngưỡng viết $\alpha$) |
| Tuyến tính kỳ vọng, cận hợp, độc lập; $1-z\le e^{-z}$; tổng cấp số nhân | học phần Xác suất; phần tiên quyết Bài 08 (BHK §12.5.3 tr. 422, §12.3 tr. 408) | Định lý 09.11, 09.20, 09.42 |
| Phương sai của trung bình $n$ biến độc lập | Mệnh đề 05.14 | Mục 3.1–3.2 |
| Chi phí khấu hao, phương pháp thế năng | Bài 05 (số hiệu tác tử soạn tra lại trong ghi chú Bài 05) | Mệnh đề 09.37 |

Bỏ khỏi tiên quyết cũ: Định lý 06.7/Hệ quả 06.8 (không còn dùng sau khi bỏ phần độc lập từng cặp), Bổ đề 08.26 (không dùng). "**Câu hỏi ôn nhanh.**" 3 câu: (1) bộ đếm cho $r\le10^9$ cần bao nhiêu bit (30); (2) hồ chứa $s=2$ sau 5 phần tử giữ mỗi phần tử với xác suất nào ($2/5$); (3) Markov cho $\Pr[Z\ge2\,\mathbb E Z]$ (≤ 1/2).

### 6.3 Bảng ký hiệu (GC7; một nghĩa mỗi ký hiệu)

Giữ bảng cũ, sửa ba chỗ trùng nghĩa: (1) $h_j$ cũ có hai nghĩa (FM ở Mục 2, hàng Count-Min ở Mục 4) → FM dùng $h$ và $h^{(j)}$, Count-Min dùng $h_j$; (2) $s$ cũ vừa là số biến AMS vừa là sức chứa hồ chứa — giữ, vì đúng là cùng một số (ghi trong bảng); (3) $k$ chỉ là độ dài hậu tố truy vấn DGIM; bậc mômen là $p$; tham số phần tử nặng là $\kappa$. Bỏ khỏi bảng các ký hiệu chỉ dùng trong một mục ($\ell_0$, $Z_j$, $\omega$, $\tau_b$ giới thiệu tại chỗ). Ước 22 hàng. Quy ước đọc (dấu phẩy thập phân, chữ đứng cho tên phần tử, bit cao bên trái) giữ; câu đối chiếu ký hiệu với MMDS/UMass rút còn một câu cho mỗi nguồn.

## 7. Bản đồ cũ → mới, ngân sách độ dài, đánh số

### 7.1 Từng khối cũ

Ký hiệu: **giữ** (nội dung, có thể sửa câu), **rút** (giữ ý và số, bớt chữ), **ĐT** (chuyển vùng Đọc thêm), **bỏ** (lý do ở cột cuối). Không bỏ chứng minh nào gắn mục tiêu; mọi ví dụ mẫu giữ.

| Khối cũ | Quyết định | Vị trí mới | Ghi chú |
|---|---|---|---|
| Đoạn mở, liên kết deck/bài tập | rút | Đoạn dẫn | câu hỏi trung tâm mới (§1.1); "năm phác thảo" → hai bài toán |
| Mục tiêu 1–6 | rút | §6.1 M1–M6 | |
| Tiên quyết (11 gạch) | rút | §6.2 (9 hàng) | bỏ 06.7/06.8, 08.26; Markov chuyển từ Bổ đề 09.32 sang nhắc Bổ đề 01.21 |
| Bảng ký hiệu 29 hàng + quy ước | rút | §6.3 (~22 hàng) | |
| Ví dụ 09.1 (năm câu hỏi) | giữ, rút | Mục 1.1, Ví dụ 09.1 | ba câu hỏi theo hai bài toán |
| Định nghĩa 09.1 | giữ | Định nghĩa 09.1 | |
| Ví dụ 09.2 | giữ | Ví dụ 09.2 | mở G2 |
| Định nghĩa 09.2 (cửa sổ trượt) | giữ | Định nghĩa 09.4 (bài toán B2) | |
| Nhận xét 09.3 (chi phí chính xác) | rút | Nhận xét 09.3 | bảng ba hàng |
| Bài tập 09.1 | giữ | Bài tập 09.1 | |
| Nhận xét 09.4 (đếm chính xác cần nhiều bộ nhớ) | nâng | Mệnh đề 09.5 có chứng minh | tính chất T1 |
| Ví dụ 09.3 (đuôi $h_1$) | giữ | Ví dụ 09.4 (ý tưởng) + Ví dụ 09.5 (chạy tay) | |
| Định nghĩa 09.5 | giữ | Định nghĩa 09.6 | |
| Ví dụ 09.4 (2, 8, 16) | giữ | Ví dụ 09.7 (G1, Mục 3.1) | |
| Thuật toán 09.6 | viết lại theo hàm con | Thuật toán 09.9 | |
| Mệnh đề 09.7 | giữ | Mệnh đề 09.10 | |
| Định nghĩa 09.8, Bổ đề 09.9 | giữ | Định nghĩa 09.7, Bổ đề 09.8 | lên trước ý tưởng (tính chất) |
| Định lý 09.10 + 2 phản ví dụ | giữ, rút chứng minh 6 → 4 bước | Định lý 09.11 | phản ví dụ thành một câu |
| Ví dụ 09.5 | giữ | Ví dụ 09.6 | |
| Mệnh đề 09.11 | giữ (a) có chứng minh; (b) phát biểu | Mệnh đề 09.14 | chứng minh (b) → ĐT |
| Nhận xét 09.12 | rút thành một đoạn | Mục 3.1 | |
| Ví dụ 09.6, Thuật toán 09.13 | giữ | Ví dụ 09.8, Thuật toán 09.15 | |
| Bổ đề 09.14, Hệ quả 09.15 | giữ | Bổ đề 09.16, Hệ quả 09.17 | |
| Mệnh đề 09.16 (chi phí) | tách | Mệnh đề 09.12 (một hàm băm) + chi phí trong Hệ quả 09.17 | $2\,940$ bit (bỏ bit cờ, R5) |
| Nhận xét 09.17 (Trong thực hành) | viết lại theo U1–U3 | Nhận xét 09.13 | |
| Nhận xét 09.18 (nhầm lẫn) | rút | đoạn sau Định lý 09.11 | §9.2 |
| Bài tập 09.2, 09.3 | giữ | Bài tập 09.2, 09.3 | |
| Ví dụ 09.7, Định nghĩa 09.19, Thuật toán 09.20 | giữ | Ví dụ 09.9, Định nghĩa 09.18, Thuật toán 09.19 | |
| Bổ đề 09.21 (tổng số lẻ) | gộp vào chứng minh | trong Định lý 09.20 | còn đúng một dòng quy nạp |
| Định lý 09.22 + phản ví dụ 93, 103 | giữ; 93 → Tình huống 09.3; 103 → câu hỏi tự kiểm tra | Định lý 09.20 | |
| Ví dụ 09.8 | rút | Ví dụ 09.10 | |
| Hệ quả 09.23, Ví dụ 09.9 | giữ; ví dụ thành một dòng | Hệ quả 09.21 | |
| Ví dụ 09.10, Thuật toán 09.24 | giữ | Ví dụ 09.11, Thuật toán 09.22 | |
| Mệnh đề 09.25, Hệ quả 09.26 | gộp | Mệnh đề 09.23 | |
| Nhận xét 09.27 (không độc lập) | một câu | trong Mệnh đề 09.23 | |
| Nhận xét 09.28 (thực hành AMS), 09.29 (nhầm lẫn) | rút thành hai câu ở chi phí | Mục 3.2 | Mục 3 chỉ một "Trong thực hành" (09.30) |
| Bài tập 09.4 (tiền tố) | bỏ | — | phát biểu lại một biến thể của Định lý 09.20; thay bằng câu hỏi tự kiểm tra ngắn; không gắn mục tiêu riêng |
| Bài tập 09.5 | giữ | Bài tập 09.4 | |
| Định nghĩa 09.30 (phần tử nặng) | ĐT | Nhận xét 09.44 | $\kappa$ giới thiệu tại chỗ |
| Định nghĩa 09.31 (phổ dụng, độc lập từng cặp) | rút còn phổ dụng | Định nghĩa 09.24 | cách dựng BHK bỏ (an toàn: Định lý 09.29 chỉ cần tính phổ dụng và độc lập giữa hàng) |
| Bổ đề 09.32 (Markov) | bỏ khối, nhắc ở tiên quyết | Bổ đề 01.21 | Bài 01 dòng 1261 phải sửa (§7.3) |
| Ví dụ 09.11, Định nghĩa 09.33, Ví dụ 09.12, Thuật toán 09.34 | giữ | Ví dụ 09.12, Định nghĩa 09.25, Ví dụ 09.13, Thuật toán 09.26 | |
| Bổ đề 09.35, 09.36, Định lý 09.37 | giữ | Bổ đề 09.27, 09.28, Định lý 09.29 | Bài 10 trích |
| Hệ quả 09.38 | ĐT | Nhận xét 09.44 | |
| Nhận xét 09.39 (vì sao cực tiểu; so với Bloom) | một câu sau giả mã | Mục 3.3 | |
| Nhận xét 09.40 | viết lại theo U4 | Nhận xét 09.30 | |
| Bài tập 09.6 | giữ (a); (b) → ĐT | Bài tập 09.5 | |
| Ví dụ 09.13, Mệnh đề 09.41 | giữ | Ví dụ 09.14, Mệnh đề 09.31 | |
| Ví dụ 09.14, Định nghĩa 09.42 | giữ | Ví dụ 09.15, Định nghĩa 09.32 | |
| Nhận xét 09.43 | một câu | Mục 4.2 | |
| Mệnh đề 09.44 | giữ | Mệnh đề 09.35 | sau giả mã (đánh giá) |
| Ví dụ 09.15, 09.16 | giữ, đổi thứ tự (cập nhật trước, truy vấn sau theo giả mã) | Ví dụ 09.17, 09.16 | |
| Thuật toán 09.45, 09.47 | gộp | Thuật toán 09.33 | |
| Định lý 09.46, 09.48 | giữ; 09.48 rút | Định lý 09.36, 09.34 | |
| Mệnh đề 09.49 | giữ | Mệnh đề 09.37 | |
| Nhận xét 09.50 | ĐT, sửa phát biểu (R4) | Nhận xét 09.45 | |
| Nhận xét 09.51 | rút | Nhận xét 09.38 | |
| Bài tập 09.7 | giữ | Bài tập 09.6 | |
| Ví dụ 09.17 + dòng mưa | gộp | Ví dụ 09.18 | |
| Định nghĩa 09.52, Mệnh đề 09.53, Ví dụ 09.18 | giữ | Định nghĩa 09.39, Mệnh đề 09.40, Ví dụ 09.19 | |
| Nhận xét 09.54 | một câu | Mục 5 | |
| Ví dụ 09.19, Thuật toán 09.55, Định lý 09.56 | giữ | Ví dụ 09.20, Thuật toán 09.41, Định lý 09.42 | |
| Nhận xét 09.57 | viết lại theo U7 | Nhận xét 09.43 | |
| Bài tập 09.8 | giữ | Bài tập 09.7 | |
| Mục 7 cũ (bảng kết quả, Ví dụ 09.20, Bài tập 09.9) | rút thành bảng chọn trong Tóm tắt; bỏ Ví dụ 09.20 và Bài tập 09.9 | Tóm tắt chương | Bài tập 09.9 thành 2 câu hỏi ôn cuối chương; an toàn vì M1 vẫn có 09.1, 09.8, 09.15 |
| Tình huống 09.1 (cỡ lân cận, S2 tr. 32–38) | rút | Tình huống 09.1 | |
| Tình huống 09.2 (URL, DGIM và suy giảm) | rút; số 266 MB chuyển lên G4 | Tình huống 09.2 | |
| Tình huống 09.3 (vị trí AMS chọn sớm) | giữ (giả thiết bị vi phạm) | Tình huống 09.3 | |
| Tóm tắt cũ | rút | Tóm tắt chương | |
| Tài liệu tham khảo | rút | giữ ghi công mmds.org | |

### 7.2 Ngân sách độ dài (`wc -w`, phần chữ, không tính khối mã; đếm cũ bằng `scratchpad/lec09/chk-dem.py`)

| Phần | Cũ | Mới | Phần bớt chính |
|---|---:|---:|---|
| Đoạn mở, mục tiêu | 372 | 350 | |
| Tiên quyết (+ câu hỏi ôn nhanh) | 635 | 600 | ba mục không dùng |
| Bảng ký hiệu, quy ước | 885 | 650 | ký hiệu cục bộ; đối chiếu nguồn |
| Mục 1 | 1 702 | 1 500 | năm câu hỏi → hai bài toán; bảng ứng dụng thêm |
| Mục 2 | 5 767 | 2 500 | Mệnh đề 09.11 và gộp sang Mục 3; chứng minh 09.10 rút; phản ví dụ |
| Mục 3 (gộp 1 000 + AMS 1 300 + Count-Min 1 400) | 4 217 (AMS) + 3 253 (CM) | 3 700 | Bổ đề số lẻ, phần tiền tố, độc lập từng cặp, Markov, phần tử nặng, nhận xét |
| Mục 4 | 5 527 | 2 600 | gộp hai thuật toán; chứng minh cập nhật rút; giảm sai số → ĐT |
| Mục 5 | 2 463 | 1 300 | ví dụ gộp; nhận xét |
| Mục 7 cũ | 1 222 | — | vào Tóm tắt |
| Đọc thêm | — | 700 | |
| Tình huống | 1 075 | 600 | |
| Tóm tắt + câu hỏi ôn cuối chương | 773 | 600 | |
| Bài tập củng cố, tài liệu tham khảo | 524 | 400 | |
| **Tổng** | **28 415** | **15 500** | |

(Đếm cũ 28 415 theo `chk-dem.py`; `wc_text.py` cho 28 729 vì tính cả dòng tiêu đề và chú thích HTML.) Khối mã: khoảng 220 dòng (§10), không tính.

### 7.3 Đánh số cũ → mới (cho bước dò chéo; Bài 09 đánh lại toàn bộ)

Cập nhật sau bản biên tập v1 (2026-12-23). Số hiệu được trích ngoài Bài 09 và phải sửa sau khi ghi chú mới được duyệt (điều phối viên giao, không phải tác tử soạn Bài 09):

| Nơi trích | Số cũ | Số mới | Sửa |
|---|---|---|---|
| `materials/lec-01/lecture-note.md` dòng 1261 | Bổ đề 09.32 (Markov, bản trước dựng lại) | Bổ đề 09.26 | chỗ Bài 09 dùng Markov là Bổ đề 09.26 (nhiễu của một hàng Count-Min) |
| `materials/lec-10/lecture-note.md` dòng 28, 79, 2107 | Định lý 09.37 (bản trước dựng lại) | **Định lý 09.27** (bảo đảm của Count-Min) | thay số; phát biểu ở dòng 28 giữ nguyên (khớp) |
| `planning/lec-10/outline.md`, `planning/lec-12/outline.md` dòng 156 | "Bài 09" chung | — | không đổi |
| Bài 11–13 | không trích số hiệu Bài 09 | — | — |

Bộ đếm chung 09.1–09.41; Ví dụ 09.1–09.15; Bài tập 09.1–09.6 trong ghi chú; `exercises.md` mới đánh tiếp từ 09.7, không bỏ trống số (điều phối viên, 2026-12-23); ghi chú để dải "09.7–…" và mục tài liệu tham khảo không ghi số bài tập của `exercises.md` cho tới khi điều phối viên báo số cuối; Tình huống 09.1–09.2. Cột "Vị trí mới" của §7.1 là kế hoạch trước v1; bảng dưới là v1 → bản biên tập.

| Số v1 | Số mới | Ghi chú |
|---|---|---|
| Định nghĩa 09.1 | Định nghĩa 09.1 |  |
| Định nghĩa 09.2 | Định nghĩa 09.2 |  |
| Nhận xét 09.3 | Nhận xét 09.3 |  |
| Định nghĩa 09.4 | Định nghĩa 09.4 |  |
| Mệnh đề 09.5 | Mệnh đề 09.5 |  |
| Định nghĩa 09.6 | Định nghĩa 09.6 |  |
| Định nghĩa 09.7 | Định nghĩa 09.7 |  |
| Bổ đề 09.8 | Bổ đề 09.8 |  |
| Thuật toán 09.9 | Thuật toán 09.9 |  |
| Mệnh đề 09.10 | Mệnh đề 09.10 |  |
| Định lý 09.11 | Định lý 09.11 |  |
| Mệnh đề 09.12 | — | gộp vào một câu trong khối Thuật toán 09.9 (dòng Bộ nhớ) |
| Nhận xét 09.13 | Nhận xét 09.12 |  |
| Mệnh đề 09.14 | Mệnh đề 09.13 |  |
| Thuật toán 09.15 | Thuật toán 09.14 |  |
| Bổ đề 09.16 | Bổ đề 09.15 |  |
| Hệ quả 09.17 | Hệ quả 09.16 |  |
| Định nghĩa 09.18 | Định nghĩa 09.17 |  |
| Thuật toán 09.19 | Thuật toán 09.18 |  |
| Định lý 09.20 | Định lý 09.19 |  |
| Hệ quả 09.21 | Hệ quả 09.20 |  |
| Thuật toán 09.22 | Nhận xét 09.21 | đổi loại: Thuật toán → Nhận xét |
| Mệnh đề 09.23 | — | bỏ (ý chính trong Nhận xét 09.21) |
| Định nghĩa 09.24 | Định nghĩa 09.22 |  |
| Định nghĩa 09.25 | Định nghĩa 09.23 |  |
| Thuật toán 09.26 | Thuật toán 09.24 |  |
| Bổ đề 09.27 | Bổ đề 09.25 |  |
| Bổ đề 09.28 | Bổ đề 09.26 |  |
| Định lý 09.29 | Định lý 09.27 |  |
| Nhận xét 09.30 | Nhận xét 09.28 |  |
| Mệnh đề 09.31 | Mệnh đề 09.29 |  |
| Định nghĩa 09.32 | Định nghĩa 09.30 |  |
| Thuật toán 09.33 | Thuật toán 09.31 |  |
| Định lý 09.34 | Định lý 09.32 |  |
| Mệnh đề 09.35 | Mệnh đề 09.33 |  |
| Định lý 09.36 | Định lý 09.34 |  |
| Mệnh đề 09.37 | Mệnh đề 09.35 |  |
| Nhận xét 09.38 | — | bỏ; câu Flink chuyển lên Mục 1.3 |
| Định nghĩa 09.39 | Định nghĩa 09.36 |  |
| Mệnh đề 09.40 | Mệnh đề 09.37 |  |
| Thuật toán 09.41 | Thuật toán 09.38 |  |
| Định lý 09.42 | Định lý 09.39 |  |
| Nhận xét 09.43 | Nhận xét 09.40 |  |
| Nhận xét 09.44 | — | bỏ |
| Nhận xét 09.45 | Nhận xét 09.41 |  |
| Ví dụ 09.1 | Ví dụ 09.1 | |
| Ví dụ 09.2 | Ví dụ 09.2 | |
| Ví dụ 09.3 | Ví dụ 09.3 | |
| Ví dụ 09.4 | Ví dụ 09.4 | |
| Ví dụ 09.5 | Ví dụ 09.5 | |
| Ví dụ 09.6 | Ví dụ 09.6 | |
| Ví dụ 09.7 | — | gộp vào Ví dụ 09.7 (bảng sáu hàm) |
| Ví dụ 09.8 | Ví dụ 09.7 | |
| Ví dụ 09.9 | Ví dụ 09.8 | |
| Ví dụ 09.10 | — | thành một đoạn sau chứng minh Định lý 09.19 |
| Ví dụ 09.11 | — | bỏ (theo Thuật toán 09.22 cũ) |
| Ví dụ 09.12 | — | thành một câu ở đầu Mục 3.3 |
| Ví dụ 09.13 | Ví dụ 09.9 | |
| Ví dụ 09.14 | — | đưa vào chứng minh Mệnh đề 09.29 |
| Ví dụ 09.15 | Ví dụ 09.10 | |
| Ví dụ 09.16 | Ví dụ 09.11 | |
| Ví dụ 09.17 | Ví dụ 09.12 | |
| Ví dụ 09.18 | Ví dụ 09.13 | |
| Ví dụ 09.19 | Ví dụ 09.14 | |
| Ví dụ 09.20 | Ví dụ 09.15 | |
| Bài tập 09.1 | Bài tập 09.1 |  |
| Bài tập 09.2 | Bài tập 09.2 | chỉ giữ câu (a) |
| Bài tập 09.3 | Bài tập 09.3 |  |
| Bài tập 09.4 | — | bỏ (hồ chứa vị trí) |
| Bài tập 09.5 | Bài tập 09.4 |  |
| Bài tập 09.6 | Bài tập 09.5 |  |
| Bài tập 09.7 | Bài tập 09.6 | bỏ câu (a) |
| Tình huống 09.1 | Tình huống 09.1 | |
| Tình huống 09.2 | — | bỏ |
| Tình huống 09.3 | Tình huống 09.2 | |

## 8. Nguồn theo mục và chỗ sách lệch số

| Mục mới | Nguồn chính (trang in) | Nguồn phụ |
|---|---|---|
| Mục 1 | MMDS §4.4.1 tr. 142; §4.5.1 tr. 145–146 (Example 4.6: số bất ngờ, 11 phần tử, $910$ và $8\,110$); §4.6 tr. 151 | S1 tr. 13 ($N=10^9$); tài liệu U1–U6 |
| Mục 2 | MMDS §4.4.2 tr. 143–144 | BHK §6.2.1 tr. 183 (T1); S2 tr. 26–30 |
| Mục 3.1 | MMDS §4.4.3 tr. 144; §4.4.4 tr. 144 | UM8 tr. 3–5 (mẹo trung vị); S2 tr. 30 |
| Mục 3.2 | MMDS §4.5.2–4.5.5 tr. 146–149 | S2 tr. 40–49 |
| Mục 3.3 | UM10 tr. 8–19 (ví dụ ba ô tr. 16; định lý tr. 18) | BHK §6.2.3 (họ băm, tr. 184) |
| Mục 4 | MMDS §4.6.1–4.6.5 tr. 151–155 (Hình 4.2 tr. 152, Hình 4.3 tr. 155) | S1 tr. 13–25 ("+1" ở tr. 23) |
| Mục 5 | MMDS §4.7 tr. 157–160 | S1 tr. 26–30 (dòng mưa tr. 28) |
| Đọc thêm | MMDS §4.6.6–4.6.7 tr. 155–157; UM10 tr. 19 | |
| Tình huống | S2 tr. 32–38 (cỡ lân cận); S1 tr. 13 (URL) | |

**Chỗ nguồn lệch khi tính lại** (ghi `review-log.md`, không vào ghi chú, VP18):
- MMDS §4.6.6 (tr. 155–156): cận "$1/(r-1)$" khi mỗi cỡ có $r-1$ hoặc $r$ thùng không đúng nếu thùng $b^*$ cỡ 1 vẫn tính một nửa: mô phỏng với $\omega=3,4,5,6$ cho sai số lớn nhất $0{,}5$; khi thùng cỡ 1 được đếm đủ, sai số lớn nhất $0{,}25$; $0{,}2$; $0{,}167$; $0{,}143$, đều $\le1/(\omega-1)$ [tính lại ✓]. Nhận xét 09.45 phát biểu bản đã sửa (đếm đủ $b^*$ khi cỡ 1), R4.
- Trang Spark SQL (U3) gọi `count_min_sketch` là "used for cardinality estimation": sai, không trích (R6).
- Ghi chú cũ Mệnh đề 09.16: $2\,941$ bit (gồm 1 bit cờ không có trong giả mã); bản mới $2\,940$ bit (R5).
- Không phát hiện lệch số trong MMDS Example 4.6, Hình 4.2/4.3, Ex 4.4.1, 4.5.1, 4.5.3, 4.6.1, 4.6.3 [tính lại ✓].

## 9. Tình huống áp dụng và nhầm lẫn có nguồn

### 9.1 Tình huống (GC-DSFA-12)

| Số | Tình huống | Thuật toán | Giả thiết | Số liệu |
|---|---|---|---|---|
| 09.1 | Cỡ lân cận trong mạng xã hội: mỗi đỉnh giữ $R$ của tập đỉnh trong bán kính $t$; bán kính $t+1$ lấy $\max$ trên các đỉnh kề (S2 tr. 32–38) | FM, Mệnh đề 09.10 | thỏa | không thêm số mới |
| 09.2 | Lượt truy cập URL gần đây: một DGIM mỗi URL hay điểm suy giảm (S1 tr. 13; MMDS §4.7.1) | DGIM, Thuật toán 09.41 | thỏa | $10^6$ URL × 266 byte = 266 MB; $c=10^{-6}$, $\theta=1/4$: $<4\cdot10^6$ điểm [tính lại ✓] |
| 09.3 | Biến AMS chỉ mở trong 5 phần tử đầu (dòng đến theo lô, vị trí chọn khi khởi động) | AMS | **vi phạm** "vị trí đều trên $\{1..r\}$" | kỳ vọng $93$ so với $F_2=59$ [tính lại ✓] |

### 9.2 Nhầm lẫn có nguồn (GC11; đặt cạnh khối liên quan, không thành mục riêng)

| Nhầm lẫn | Nguồn | Đặt ở |
|---|---|---|
| Lấy trung bình các $2^{R_j}$ cho ước lượng tốt | MMDS §4.4.3 tr. 144 ("a significant probability that … a value of $R$ that is too large … would make the average too large") | Mục 3.1, sau Mệnh đề 09.14 |
| Lấy trung vị các $2^{R_j}$ là đủ | MMDS §4.4.3 tr. 144 (trung vị luôn là lũy thừa của 2) | Mục 3.1, đoạn thay Nhận xét 09.12 |
| Count-Min tin được cho tần suất nhỏ | Redis CMS (U4): "Very low counts should be ignored as noise" | Nhận xét 09.30 |
| Cửa sổ trượt chính xác rẻ khi bước trượt nhỏ | Flink (U6): "a sliding window of size 1 day and slide 1 second might not be a good idea" | Nhận xét 09.38 |

## 10. Gói mã `materials/lec-09/code/`, khối mã trong ghi chú, hình

### 10.1 Khối mã trong ghi chú (```` ```python fold ````; 10–30 dòng mỗi khối; khoảng 220 dòng, tính riêng)

`do_dai_duoi`, lớp `FlajoletMartin` (`khoi_tao`, `cap_nhat`, `uoc_luong`) (Mục 2); `gop_uoc_luong` (`trung_binh_nhom`, `trung_vi`), `ams_biet_do_dai`, `ams_ho_chua_vi_tri`, lớp `CountMin` (`cap_nhat`, `truy_van`) (Mục 3); lớp `DGIM` (`xoa_thung_het_han`, `them_thung`, `gop_day_chuyen`, `truy_van`) (Mục 4); `phan_tu_pho_bien` (`nhan_suy_giam`, `cong_diem`, `xoa_duoi_nguong`) (Mục 5). Tên hàm khớp tên hàm con giả mã (GC29).

### 10.2 Gói thực hành (mới; Bài 09 cũ không có gói mã)

| Tệp | Nội dung | Bộ đếm chi phí |
|---|---|---|
| `bam.py` | hàm băm cho ví dụ bằng bảng tra ($h_1..h_6$, hai hàm Count-Min), hàm băm thật `hashlib.blake2b` có hạt giống | số phép băm |
| `flajolet_martin.py` | FM, gộp ước lượng | số phép băm; số bit trạng thái |
| `ams.py` | AMS biết độ dài; AMS với hồ chứa vị trí | số biến mở |
| `count_min.py` | Count-Min, `dinh_co(kappa, eps, delta)` | số ô được cộng |
| `dgim.py` | DGIM; mô phỏng sai số | số lượt gộp (kiểm khấu hao ≤ số bit 1); số thùng tối đa |
| `suy_giam.py` | cửa sổ suy giảm, phần tử phổ biến | số điểm tối đa |
| `check_practice.py` | `assert` mọi con số của ghi chú (chuyển từ `scratchpad/lec09/chk-so.py`) | |
| `practice-README.md` | cách chạy: `python check_practice.py` (Python ≥ 3.10, chỉ thư viện chuẩn) | |

Quy ước như gói Bài 13: chú thích và chuỗi in ra tiếng Việt có dấu; tên biến theo ký hiệu, không dấu; dấu chấm thập phân trong kết quả in.

### 10.3 Hình SVG (`2627-1/img/lec-09/`; bộ sinh ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-09/generate_svg.py`, `generate_deck_svg.py`)

Giữ: `fm-nguong-hai-phia.svg`, `ams-ba-bien.svg`, `cm-bang-2x3.svg`, `cm-ba-o.svg`, `dgim-trang-thai.svg`, `dgim-cap-nhat.svg`, `dgim-truy-van-10.svg`, `suy-giam-hai-phim.svg`, `cua-so-suy-giam.svg` và bản trang chiếu tương ứng. Vẽ lại: `cau-truc-chuong-09.svg` (hai bài toán, sáu mạch). Mới: `fm-dem-tap-con.svg` (T1: hai tập khác nhau phải cho hai trạng thái), `gop-nhom-trung-vi.svg` (Ví dụ 09.8). Bỏ khỏi ghi chú: `nam-yeu-cau.svg`, `decision-map.svg` (Mục 7 cũ; bảng chọn thay thế), `cau-truc-bai-09.svg` (trùng). Không xóa tệp cũ khi chưa dò chéo deck cũ.

## 11. Bài tập

### 11.1 Bài tập cuối mục trong ghi chú (đánh lại)

| Mới | Cũ | Nội dung | Mục tiêu | Số liệu |
|---|---|---|---|---|
| 09.1 | 09.1 | $F_0,F_1,F_3$ dòng mười lăm phần tử | M1 | $4,15,243$ [tính lại ✓] |
| 09.2 | 09.2 | $d=2\,000$, $\lambda=8$: cận và giá trị đúng | M2 | cận $0{,}125$ / $0{,}018$; đúng $0{,}115$ / $0{,}0004$ [tính lại ✓] |
| 09.3 | 09.3 | gộp chín ước lượng $2,4,4,8,4,64,4,2,8$ | M2 | $g=1$: $11{,}1$; $g=3$: $14/3$; $g=9$: $4$; $q=25$ cho $\delta=10^{-3}$ [tính lại ✓] |
| 09.4 | 09.5 | hồ chứa vị trí, hai biến AMS | M3 | hai biến $(3,\mathrm c,1)$, $(5,\mathrm d,1)$ trên tiền tố 6; $F_2=10$ [tính lại ✓] |
| 09.5 | 09.6(a) | định cỡ Count-Min | M4 | $m=2\,000$, $t=7$, $14\,000$ [tính lại ✓] |
| 09.6 | 09.7 | hai bit 1 liên tiếp trên DGIM | M5 | trạng thái cuối $(4,r-9),(4,r-3),(2,r+1),(1,r+2)$ [tính lại ✓] |
| 09.7 | 09.8 | ngưỡng $\theta=1/4$ | M6 | (a) $<4\cdot10^6$; (b) cuối bước 5: $\mathrm b:5/8$, $\mathrm c:1/4$, $\mathrm d:1$ [tính lại ✓] |

### 11.2 `exercises.md` (chỉ bài giáo trình; trang đã kiểm trong văn bản trích MMDS; BHK theo `exercises.md` cũ)

| Mới | Cũ | Nguồn | Mục tiêu | Lời giải kiểm |
|---|---|---|---|---|
| 09.8 | 09.10 | MMDS Ex 4.5.1, §4.5.6, tr. 149 | M1, M3 | $F_2=21$, $F_3=51$ [tính lại ✓] |
| 09.9 | 09.11 | MMDS Ex 4.4.1, §4.4.5, tr. 145 | M2 | (a) mọi đuôi 0 → 1; (b) 16; (c) 16 [tính lại ✓] |
| 09.10 | 09.17 | MMDS Ex 4.4.2, tr. 145 | M2 | chọn $\alpha$ lẻ |
| 09.11 | 09.21 | BHK Ex 6.6, §6.6, tr. 204 | M2 | $q=17$ (nhị thức chính xác, $0{,}8011$; $q=15$: $0{,}787$) [tính lại ✓]; mẹo trung vị của Bổ đề 09.16 không dùng được vì $\eta=0{,}4>1/4$ — lời giải tính đuôi nhị thức trực tiếp |
| 09.12 | 09.12 | MMDS Ex 4.5.3, tr. 150 | M3 | $X.value=2,3,2,2,1,1,2,1,1$; trung bình ước lượng $21=F_2$ [tính lại ✓] |
| 09.13 | 09.13 | MMDS Ex 4.5.4, tr. 150 | M3 | trung bình ước lượng $=F_3=51$ |
| 09.14 | 09.14 | MMDS Ex 4.5.6, tr. 150 | M3 | $r(v^4-(v-1)^4)$ |
| 09.15 | 09.18 | MMDS Ex 4.5.2, tr. 150 | M1 | min/max theo $m$, $n$ |
| 09.16 | 09.22 | BHK Ex 6.1(1), tr. 204 | M3 | hồ chứa $s=1$ |
| 09.17 | 09.20 | BHK Ex 6.7, tr. 204 | M4 | phát biểu lại theo Định nghĩa 09.24 (đều từng giá trị nhưng không phổ dụng, ví dụ họ hàm hằng); nhiệm vụ toán không đổi |
| 09.18 | 09.15 | MMDS Ex 4.6.1, §4.6.8, tr. 157 | M5 | $k=5$: ước 3, thật 3; $k=15$: ước 10, thật 9 [tính lại ✓] |
| 09.19 | 09.16 | MMDS Ex 4.6.3, tr. 157 | M5 | theo $r''=r+4$: $(8,r''-26),(8,r''-12),(4,r''-5),(2,r''-2),(1,r''-1),(1,r'')$ [tính lại ✓] |
| 09.20 | 09.19 | MMDS Ex 4.6.2, tr. 157 | M5 | liệt kê các cách chia `1001011011101` |

Phủ mục tiêu (BT-DSFA-7): mọi mục tiêu có bài trong ghi chú; M1–M5 có bài giáo trình; M6 không có (MMDS §4.7 không có bài tập, BHK không có), chỉ Bài tập 09.7 — giữ như ghi chú cũ, ghi rõ trong bảng mục tiêu của `exercises.md`.

### 11.3 Recitation (60 phút, 13 trang: trang tiêu đề + 6 bài × 2 trang đề/lời giải)

09.8 (MMDS 4.5.1), 09.9 (MMDS 4.4.1), 09.12 (MMDS 4.5.3), 09.17 (BHK 6.7), 09.18 (MMDS 4.6.1), 09.19 (MMDS 4.6.3). Giống danh sách cũ trừ BHK 6.7 giữ, không thêm bài ngoài sách.

## 12. Câu hỏi mở cho điều phối viên (mỗi câu một phương án đề xuất)

1. **Vai của AMS và Count-Min.** NT-DSFA-14 coi mạch 3 là "cải tiến" của FM; AMS và Count-Min trả lời câu hỏi khác của cùng B1. Đề xuất: giữ như §0 (phụ trợ, vòng rút gọn, mở bằng G2, G3). Phương án khác: Count-Min làm thuật toán chính của B1 (đề cương Buổi 2 dành riêng cho Count-Min; Bài 10 trích Định lý 09.29), FM và AMS thành phụ trợ — không đề xuất vì FM có tính chất bài toán T1 và chuỗi G1 tự nhiên hơn.
2. **Mạch 3 nặng (20 trang, 3 700 từ).** Đề xuất: giữ; nếu soạn vượt, chuyển hồ chứa vị trí (Thuật toán 09.22, Mệnh đề 09.23) vào Đọc thêm (tiết kiệm khoảng 350 từ, 1 trang), vì M3 vẫn đủ với Định lý 09.20.
3. **Đánh lại số hiệu.** Đề xuất: đánh lại toàn bộ (§7.3); sửa Bài 01 dòng 1261 và Bài 10 dòng 28, 79, 2107 trong lượt dò chéo sau khi ghi chú mới được duyệt. Phương án giữ số cũ không khả thi vì thứ tự khối đổi.
4. **Giảm sai số DGIM (R4).** Đề xuất: Đọc thêm phát biểu bản đã sửa (đếm đủ thùng $b^*$ cỡ 1) kèm câu "MMDS §4.6.6 không nêu điều kiện này" ghi ở `review-log.md`, không ở ghi chú; phương án khác: bỏ hẳn phần này.
5. **Bài BHK 6.6 (09.11) cần đuôi nhị thức**, công cụ ngoài Bổ đề 09.16. Đề xuất: giữ, lời giải tính trực tiếp tổng nhị thức (học phần Xác suất); khái niệm "phân phối nhị thức" thêm một dòng ở tiên quyết.
6. **Markov.** Bổ đề 01.21 nằm trong phần đọc thêm của Bài 01. Đề xuất: phát biểu lại đầy đủ ở tiên quyết Bài 09 (một dòng, có chứng minh một dòng trong ngoặc), không tạo khối riêng.

### Rủi ro

- R1: vượt 16 000 từ ở Mục 3 → câu hỏi mở 2.
- R2: so cận trên như giá trị (Ví dụ 09.6, Định lý 09.42) → ghi rõ "cận"/"giá trị đúng" từng chỗ.
- R3: Hệ quả 09.17 chỉ chứng minh cho trung vị của ước lượng đơn; phần trung bình trong nhóm không có định lý → nói rõ phạm vi, không khẳng định quá.
- R4: MMDS §4.6.6 (§8).
- R5: $2\,940$ thay $2\,941$ bit.
- R6: câu sai trên trang Spark (§8).
- R7: chân trang deck và tên tệp giữ (NT-DSFA-16(g)); `data-slide-id` không cần giữ.
