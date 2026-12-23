# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Tổng kết", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,0; Trực quan hóa 4,5; Liên kết ví dụ–toán 5,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Tổng kết", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát storyboard mạch 7 "Tổng kết" (Bài 04)

Mạch 7 có đủ các thành phần NT15 yêu cầu. Bảng giả thiết làm tốt việc nhắc giả thiết nào không được bỏ. Có bốn vấn đề chính:

- **Đáp án hiện trước câu hỏi.** `s07-03` đã ghi sẵn đáp án của bài tập `s07-04`. Hai trong ba câu tự kiểm tra ở `s07-05` cũng tra được ngay trên các trang trước.
- **Không có hình nào** trong cả mạch.
- **Đơn vị chi phí lẫn lộn.** Có ô tính mỗi vòng, có ô tính cả lần chạy, có ô tính mỗi truy vấn.
- **Thiếu lời giải thích.** Mặt trang chỉ có ký hiệu, nên sinh viên không tự kể lại được ý tưởng của từng phương pháp.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `s07-00` đến `s07-06`; mạch 7 không có hình.)*

### 1.1 Ý đồ của phần này

Phần này dạy chọn phương pháp xếp hạng theo loại kết quả cần có, và nhớ giả thiết nào không được bỏ (`s07-00`). Có ba loại kết quả: điểm theo chủ đề, danh sách trang nghi rác, và hai điểm cho mỗi trang (`s07-03`). Phần này đi từ bảng kết quả, sang bảng thuật toán, rồi tới bài chọn phương pháp.

- **Vì sao cần giải quyết, tức một điểm PageRank chung thiếu ở đâu:** không rút ra được từ trang chiếu (`s07-03`). Trang ghi "trả lời câu hỏi trung tâm" nhưng không ghi lại câu hỏi đó. Dòng "Y của mạch 1: PageRank 0,310, TrustRank 0,146, s = 0,53" không nói Y là trang gì, cũng không nói ba con số này cho thấy điều gì.

### 1.2 Từng phương pháp

| Phương pháp | Ý tưởng (một câu) | Các bước bằng lời | Vì sao giải được | Khác phương pháp trước |
|---|---|---|---|---|
| PageRank theo chủ đề | không rút ra được từ trang chiếu (`s07-01`, `s07-02`). Chỉ biết đầu vào có thêm $v$ là "phân phối"; không có chữ "dịch chuyển về tập chủ đề" | không rút ra được (`s07-02`) | không rút ra được | không rút ra được. Không trang nào so với PageRank chung |
| Ghép véc-tơ tính trước (TRẢ-LỜI-TRUY-VẤN) | tính sẵn một véc-tơ cho mỗi chủ đề rồi cộng theo trọng số. Rút ra được một phần từ công thức ở `s07-01` và cụm "ghép 16 véc-tơ tính trước" ở `s07-03` | nhân trọng số, cộng lại cho mỗi trang ứng viên, rồi sắp xếp. Chỉ đoán được nếu đọc ra $c(2k-1)+O(c\log c)$, vì $c$, $k$ không được giải thích (`s07-02`) | điểm của sở thích trộn bằng trộn các điểm (`s07-01`). Rút ra được | đỡ tốn bộ nhớ: $1{,}28\cdot10^{11}$ byte thay vì $8\cdot10^{18}$ (`s07-03`). Không thấy so sánh với chi phí tính lại cho mỗi truy vấn |
| TrustRank | không rút ra được từ trang chiếu (`s07-01`, `s07-02`). $T$ không được gọi là "tập tin cậy"; không nói TrustRank là PageRank theo chủ đề với $T$ thay cho $S$ | không rút ra được | "$y_\rho$ không tăng theo $m$" (`s07-02`). Không rút ra được $m$, $y_\rho$ là gì, nên cũng không hiểu vì sao điều này chống được rác | không rút ra được |
| Khối lượng rác | so TrustRank với PageRank của chính trang. Rút ra được một phần từ $s_i=1-\rho_i/r^*_i$, nếu sinh viên tự đoán $\rho$ là TrustRank và $r^*$ là PageRank | không rút ra được (`s07-02`). Không nói hàm này gọi PageRank, rồi TrustRank, rồi so sánh | không rút ra được. Không trang nào cho thấy ngưỡng TrustRank bắt nhầm A, C còn $s$ thì tách đúng | không rút ra được |
| HITS | "hai điểm mỗi trang" (`s07-03`), $h$ là điểm trung tâm (`s07-04`) | không rút ra được (`s07-01`, `s07-02`). Không có câu "$a$ cộng $h$ của các trang trỏ tới, $h$ cộng $a$ của các trang được trỏ tới" | không rút ra được | không rút ra được. Không nói HITS không có cận sai số như PageRank |

### 1.3 Các công thức chính

- $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s07-01`): hiểu đây là sai số sau vòng $t$, bị chặn bởi một hệ số nhân với $\Delta_t$. Không rút ra được $\Delta_t$ đo gì, tức độ thay đổi giữa hai vòng. Cũng không có số ví dụ như "$\beta=4/5$ cho hệ số 4".
- $r^*_{\sum_q w_q v_q}=\sum_q w_q r^*_{v_q}$ (`s07-01`): kể lại được là "trộn sở thích thì trộn điểm". Không rút ra được $w$ lấy từ đâu (trọng số chủ đề của truy vấn).
- $y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\frac mn+\frac1{n(1+\beta)}$ (`s07-01`): không rút ra được từ trang chiếu. $y$, $x$, $m$ không được định nghĩa. Từ tên hàng, sinh viên chỉ đoán được $1/(1-\beta^2)$ là "hệ số khuếch đại", nhưng không biết nó nhân với cái gì và lớn cỡ nào (3,6 khi $\beta=0{,}85$).
- $y_\rho=x_\rho/(1-\beta^2)$ (`s07-01`): thấy công thức không chứa $m$, khớp với "không tăng theo $m$". Ý "thêm trang hỗ trợ không giúp được trang đích" không rút ra được, vì $m$ không được định nghĩa.
- $s_i=1-\rho_i/r^*_i$ (`s07-01`) và $\sum_i r^*_i s_i=0$, $s_i\le1$ (`s07-02`): kể lại được $s$ là phần PageRank không đến từ tin cậy. Không rút ra được hệ quả "luôn có trang với $s\le0$", tức ngưỡng $s>0$ không bao giờ đánh dấu tất cả các trang.
- $h^*=N(\psi_1)$, $a^*=N(L^{\mathsf T}\psi_1)$ (`s07-01`): không rút ra được từ trang chiếu. $N$, $\psi_1$, $L$ đều không được giải thích.
- Các chi phí $5n+\ell$, $K(9n+2\ell)+2n$, $8n+2\ell$ (`s07-02`): không rút ra được $K$ là số vòng. Không so được các hàng với nhau, vì hàng thì tính mỗi vòng, hàng thì tính cả lần chạy.

**Kết luận:** Ý đồ kể lại được một nửa. Ý tưởng và các bước của bốn trên năm phương pháp không rút ra được từ mạch 7. Là mạch tổng kết thì không cần dạy lại, nhưng mỗi phương pháp cần một câu ý tưởng và một con số trên ví dụ chung để sinh viên tự kể lại được. Đề xuất ở mục 4 nhắm vào đúng chỗ này mà không thêm trang.

---

## 2. Trình tự trình bày (NT15, NT-DSFA-14, NT-DSFA-16)

Mạch 7 không có thuật toán mới, nên không phải đi đủ mười bước của NT-DSFA-14. Phần đối chiếu dưới đây theo khung NT15 và các phần NT-DSFA-14 còn áp dụng được.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | **Đáp án có trước câu hỏi.** Bảng "Vấn đề trung tâm" ghi sẵn "điểm theo chủ đề → ghép 16 véc-tơ", "trang nghi rác → khối lượng rác", "hai điểm → HITS". Trang ngay sau hỏi đúng ba câu đó và giấu đáp án bằng fragment. Vì vậy fragment ở `s07-04` không còn tác dụng | `s07-03`, `s07-04` | nặng |
| 2 | **Câu tự kiểm tra tra được ngay trên trang trước.** Câu 2 (hai $\beta$ khác nhau): cột giả thiết "cùng $\beta$" có ở `s07-01` và `s07-03`. Câu 3: con số $2{,}50\cdot10^{12}$ có ở `s07-03`, còn $9n+2\ell$ so với $8n+2\ell$ suy được từ `s07-02`. Câu 1: số $0{,}146$ có ở `s07-03` | `s07-05` | vừa |
| 3 | **Bước "đánh giá" thiếu bộ nhớ và trường hợp tốt nhất/xấu nhất.** Bảng thuật toán chỉ có thời gian, dù ghi chú có đủ: $16n$ byte cho PageRank theo chủ đề và TrustRank, $8kn$ cho pha tính trước, $24n$ cho khối lượng rác và HITS. Bảng cũng không nói "tối đa $K$ vòng, dừng sớm khi $\Delta\le\tau$". Bảng bỏ mất điểm khác biệt quan trọng nhất về đánh giá: HITS không có hệ số co, nên $\Delta$ nhỏ không cho cận sai số (ghi chú §6.4) | `s07-02` | vừa |
| 4 | **Đơn vị cột "Chi phí" không đồng nhất.** Hàng 1 và 5 tính mỗi vòng, hàng 2 tính mỗi truy vấn, hàng 3 và 4 tính cả lần chạy (có $K$). Trong khi đó bảng của ghi chú để cả cột "mỗi vòng" | `s07-02` | vừa |
| 5 | **HITS bị tính "chi phí trên Web".** Cột "Chi phí trên Web" ghi HITS $8n+2\ell$ mỗi vòng. Nhưng `s07-04` và ghi chú (§6.3, Kleinberg) nói HITS chạy trên đồ thị con của truy vấn, khoảng 1000–5000 trang | `s07-03` | vừa |
| 6 | **Bảng kết quả bỏ mất Mệnh đề 04.14** (trang không tới được từ $T$ có điểm 0). Đây là trực giác cốt lõi của TrustRank, đã có hình riêng ở `s04-04`. Hàng "khối lượng rác" lại ghi *định nghĩa* $s_i$ chứ không ghi một *kết quả* | `s07-01` | nhẹ |
| 7 | **Câu hỏi trung tâm không được ghi lại** trên trang "Vấn đề trung tâm" | `s07-03` | nhẹ |
| 8 | **Một giả thiết, hai cách nói:** "cách ly gần đúng" ở `s07-01`, "$T$ không trỏ vào cụm" ở `s07-03` | `s07-01`, `s07-03` | nhẹ |
| 9 | **Danh mục ở trang tiêu đề lệch nội dung mạch.** `p.strand-keys` thiếu "bài tập tổng hợp", trong khi `s07-04` là ví dụ của mạch | `s07-00` | nhẹ |
| 10 | **Ứng dụng.** Mạch 7 không nêu lại ứng dụng thực tế (NetworkX, WTF, Pixie, AltaVista, Yahoo!), đúng quy định. Khi sửa `s07-03` cũng không được thêm tên hệ thống, chỉ dùng số của Tình huống 04.1 | — | đạt |

---

## 3. Góp ý từng trang

### `lec04-s07-00`
- Sửa `p.strand-keys` thành: "bản đồ chương · bảng kết quả · bảng thuật toán · chọn phương pháp · tự kiểm tra · tài liệu". Danh mục này khớp với phương án trang ở mục 4.

### `lec04-s07-01` — Bảng tổng kết
- **Thêm một cột "Trên ví dụ"**, mỗi ô chỉ một biểu thức KaTeX, nên mỗi ô chỉ tính 1 vào số đếm. Như vậy mỗi công thức có một con số để sinh viên bám vào:
  - hội tụ: $\beta=4/5$: hệ số $4$;
  - ghép: $g_{\mathrm A}=\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10}$;
  - khuếch đại: $\beta=0{,}85$: $x$ nhân $3{,}6$;
  - TrustRank trang đích: Y $0{,}310\to0{,}146$;
  - khối lượng rác: Y $0{,}53$, A $-0{,}40$;
  - HITS: $h^*\approx(1;0{,}358;0;0{,}717;0)$.
- Thay hàng "khối lượng rác" bằng một kết quả: "$\sum_i r^*_is_i=0$: luôn có trang $s\le0$". Ghép Mệnh đề 04.14 vào hàng TrustRank: "ngoài tầm $T$: điểm 0; $y_\rho=x_\rho/(1-\beta^2)$, không có $m$".
- Thống nhất tên giả thiết: "$T$ cách ly (không trỏ vào cụm)".
- **Mật độ:** 52 cộng 6 là khoảng 58, vẫn dưới trần 60. Muốn còn chỗ thì rút chữ ở cột giả thiết, ví dụ bỏ "dạng đơn giản". Cần đo lại bằng `deck_lint.py`.

### `lec04-s07-02` — Thuật toán, đầu vào, bảo đảm, chi phí
- **Cột "Chi phí" tính thống nhất "mỗi vòng":**
  - PAGERANK-THEO-CHỦ-ĐỀ $5n+\ell$, TRUSTRANK $5n+\ell$, KHỐI-LƯỢNG-RÁC $9n+2\ell$, HITS $8n+2\ell$;
  - riêng TRẢ-LỜI-TRUY-VẤN ghi "mỗi truy vấn $c(2k-1)$";
  - chú thích dưới bảng: "tối đa $K$ vòng; dừng sớm khi $\Delta\le\tau$".
- **Thêm bộ nhớ vào cùng ô:** $16n$; $8kn$ (tính trước); $16n$; $24n$; $24n$. Trang mới đếm 30 trên trần 60, nên còn chỗ.
- **Ô "Bảo đảm" của HITS:** "hội tụ khi $\lambda_1$ đơn; **không** có cận sai số từ $\Delta$". Đặt cạnh hàng PageRank theo chủ đề ("sai số $\le2\beta^t$") để sinh viên thấy hai cách đánh giá khác nhau.
- Ô "Bảo đảm" của TRẢ-LỜI-TRUY-VẤN ghi $r^*_{\sum_q w_qv_q}$ thay cho $r^*_v$, vì $v$ ở hàng trên mang nghĩa khác. Đầu vào ghi "$k$ véc-tơ tính trước, $w$, $C$" thay cho $R[q]$, để khớp `s07-01`.

### `lec04-s07-03` và `lec04-s07-04` — gộp thành một trang (xem mục 4)

### `lec04-s07-05` — Câu hỏi tự kiểm tra
- **Câu 1:** giữ, nhưng đổi thành "… và vì sao nó trùng một số đã có?". Trọng tâm khi đó là nhận ra PageRank theo chủ đề với $S=\{\mathrm B,\mathrm D\}$ chính là TrustRank với $T=\{\mathrm B,\mathrm D\}$, không phải tra số. Nếu làm theo mục 4, số $0{,}146$ chỉ còn trên hình bản đồ, bên cột TrustRank.
- **Câu 2:** thay bằng câu của Tình huống 04.2: "Người kiểm chỉ xác nhận được B. Ngưỡng $s>0$ còn bắt đúng cụm không? Ngưỡng TrustRank thì sao?"
  - Đáp án trong ghi chú diễn giả: Y $0{,}59$ và P₁, P₂ $0{,}67$ đều dương, các trang khác âm. TrustRank của Y là $0{,}127$, vẫn trên C ($0{,}114$).
  - Câu này buộc vận dụng, không chép được từ bảng. Ý "ghép phải cùng $\beta$" đã có ở `s03-03` và `s07-01`.
- **Câu 3:** thêm "trên cả Web" để không mâu thuẫn với "HITS trên đồ thị con".
- **Mật độ:** giữ ≤ 40. Câu 2 mới dài tương đương câu cũ.

### `lec04-s07-06`
- Đạt. Có thể thêm Blum–Hopcroft–Kannan (nguồn của Định lý 04.28), nhưng trang đã 58/60, nên để danh mục đầy đủ ở liên kết "Ghi chú bài giảng" là đủ. Không cần sửa.

---

## 4. Phương án trang: vẫn 7 trang, mỗi trang mới có trang gộp bù lại

| Vị trí mới | Nội dung | Thay đổi | Bù ngân sách |
|---|---|---|---|
| `s07-00` | trang tiêu đề | sửa danh mục | — |
| **`s07-01` (mới)** | **Bản đồ chương: ba bài toán, năm phương pháp** (hình) | thêm | bù bằng việc gộp `s07-03` với `s07-04` |
| `s07-02` | Bảng tổng kết (`s07-01` cũ) | thêm cột "Trên ví dụ" | — |
| `s07-03` | Thuật toán, đầu vào, bảo đảm, chi phí (`s07-02` cũ) | thống nhất đơn vị, thêm bộ nhớ | — |
| **`s07-04` (gộp)** | **Vấn đề trung tâm: chọn phương pháp cho ba danh sách** | gộp `s07-03` và `s07-04` cũ: câu hỏi trước, đáp án hiện bằng fragment | trang duy nhất của mạch có fragment, đúng NT-DSFA-16(c) |
| `s07-05` | Câu hỏi tự kiểm tra | sửa câu 1, 2, 3 | — |
| `s07-06` | Bài tập về nhà và tài liệu | — | — |

Tổng phần giảng vẫn là 71 trang, dưới trần 72.

### 4.1 Trang gộp `s07-04` — "Vấn đề trung tâm: chọn phương pháp cho ba danh sách"
- **Dòng đầu (luôn hiện):** "**Câu hỏi:** ngoài một điểm PageRank chung, liên kết còn cho những điểm nào? Một cổng thông tin cần ba danh sách; chọn phương pháp, đầu ra và giả thiết cho mỗi danh sách."
- **Bảng** `Danh sách | Phương pháp, đầu ra | Tính trước · mỗi truy vấn | Nếu`. Cột trái luôn hiện. Ba cột phải hiện theo hàng, mỗi hàng một fragment `<tr class="fragment">`, chỉ thêm, không ẩn:
  1. **"thể thao":**
     - phương pháp: ghép véc-tơ, $w$ dồn vào "thể thao" nên $g$ = véc-tơ thể thao;
     - chi phí: $2{,}06\cdot10^{13}$ phép toán và $1{,}28\cdot10^{11}$ byte tính trước · $31\,000$ mỗi truy vấn, thay cho $1{,}3\cdot10^{12}$ nếu tính lại;
     - nếu: cùng $\beta$, bù theo $u$.
  2. **nghi rác, cho người kiểm:**
     - phương pháp: khối lượng rác, $s$ lớn trước;
     - chi phí: $2{,}50\cdot10^{12}$ tính trước · tra bảng;
     - nếu: $T$ cách ly.
  3. **tổng hợp liên kết tốt:**
     - phương pháp: HITS trên đồ thị con, xếp theo $h$;
     - chi phí: — · $8n+2\ell$ mỗi vòng, $n\approx1000$–$5000$;
     - nếu: $\lambda_1$ đơn.
- **Bỏ** dòng "Y của mạch 1", chuyển lên hình bản đồ.
- **Mật độ:** khoảng 55–60 với trần 60 của "bảng tổng kết". Nếu vượt, bỏ vế "thay cho $1{,}3\cdot10^{12}$" và đưa vào ghi chú diễn giả.
- Cột "Tính trước · mỗi truy vấn" cho sinh viên thấy *khi nào* mỗi thuật toán chạy trong hệ thống: ngoại tuyến hay lúc người dùng đang chờ. Đây là vai trò của thuật toán trong hệ thống, không phải nêu lại ứng dụng.

### 4.2 Trang mới `s07-01` — "Bản đồ chương" (hình `ban-do-chuong-slide.svg`)

Hình mới, lấy từ `note-cau-truc-chuong-04.svg` của ghi chú và bỏ số mục.

- **Đỉnh hình:** một ô "PageRank chung (Bài 03)", từ đó ba mũi tên xuống ba cột.
- **Ba cột**, mỗi cột đọc từ trên xuống: ô bài toán, ô thuật toán chính, rồi ô cải tiến (nếu có). Mỗi ô có tên và một nhãn ý tưởng ≤ 5 âm tiết:
  - **Cột trái "theo chủ đề":** "PageRank theo chủ đề: *dịch chuyển về S*" ↓ "Ghép véc-tơ: *cộng k véc-tơ*".
  - **Cột giữa "chống rác":** "TrustRank: *dịch chuyển về T*" ↓ "Khối lượng rác: *so ρ với r\**". Một mũi tên ngang nét đứt nhãn "dùng lại" đi từ ô PageRank theo chủ đề sang ô TrustRank.
  - **Cột phải "hai vai trò":** "HITS: *h, a tính lẫn nhau*".
- **Dải số dưới cột giữa:** ba cột nhỏ cho trang Y, mỗi cột có cột xám nhạt so sánh với A:
  - PageRank: Y $0{,}310$, A $0{,}103$;
  - TrustRank: Y $0{,}146$, A $0{,}145$;
  - $s$: Y $0{,}53$, A $-0{,}40$.
  - Nhãn dưới dải: "Y: bị đẩy lên · ngang A · tách theo dấu". Đọc từ trái sang phải, sinh viên thấy vì sao cần cải tiến. Số lấy từ Ví dụ 04.2, 04.10, 04.12.
- **Đáy mỗi cột:** một ô viền đậm ghi giả thiết không được bỏ: "cùng $\beta$" · "$T$ cách ly" · "$\lambda_1$ đơn". Ô viền thêm nhãn chữ, không dùng bốn màu `term-*`.
- **Câu khẳng định trên mặt trang:** "Mỗi đầu ra một phương pháp; mỗi cải tiến dùng lại thuật toán chính." Đếm khoảng 15, dưới trần 30 của trang có hình.

Trang này lấp đúng các chỗ "không rút ra được" ở mục 1. Sau trang này, sinh viên nói được ý tưởng một câu của cả năm phương pháp, quan hệ "TrustRank là PageRank theo chủ đề", và vì sao khối lượng rác cần thiết.

---

## 5. Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6 |
| Trực quan hóa | 4,5 |
| Liên kết ví dụ–toán | 5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
