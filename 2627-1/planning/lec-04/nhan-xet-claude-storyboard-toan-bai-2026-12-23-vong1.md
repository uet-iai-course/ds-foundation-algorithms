# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 04, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard Bài 04: phần chung và mạch truyện cả bài

**Tóm tắt.** Khung bài chắc. Có ba bài toán, ba thuật toán chính và hai cải tiến, xếp đúng thứ tự của ghi chú. Câu hỏi trung tâm được trả lời ở `s07-03`. Mỗi mạch có một ví dụ xuyên suốt, và mỗi công thức có một dòng thế số lấy từ ví dụ đó. Chỗ yếu nằm ở phía sinh viên:

- **Các trang chạy tay không có hình đồ thị.** Sinh viên phải nhớ đồ thị bốn trang từ `s01-07` và đồ thị bảy trang từ `s01-09`, cách 10–25 trang.
- **Hai ý đồ then chốt không có trên mặt trang.** Thứ nhất là thế kẹt "lưu sẵn thì quá nhiều byte, tính theo truy vấn thì quá chậm", lý do sinh ra mạch 3. Thứ hai là ý "chia cho PageRank để khử khoảng cách tới T", lý do sinh ra mạch 5.
- **Bước đánh giá thiếu bộ nhớ và thiếu các trường hợp tốt nhất, xấu nhất, trung bình** ở mạch 2 và mạch 4.

---

## 1. Kể lại như sinh viên (chỉ dựa vào "Mặt trang" và hình dự kiến)

### 1.1 Ý đồ của phần này

PageRank của Bài 03 cho mỗi trang một điểm chung. Điểm đó không đáp ứng ba nhu cầu:
- xếp theo sở thích của người dùng (ví dụ "jaguar"), vì lưu sẵn cho mỗi người thì tốn $8\cdot10^{18}$ byte;
- chống cụm trang dựng ra để đẩy điểm: Y gấp 3 lần A chỉ nhờ một bình luận;
- tách trang danh mục khỏi trang nội dung.

Bài đi từ PageRank của Bài 03, qua ba cách đổi phép lặp (đổi nơi dịch chuyển, đổi tập dịch chuyển thành tập tin cậy, tách thành hai điểm), tới bảng chọn phương pháp theo đầu ra cần có (`s07-03`, `s07-04`).

Chỗ thiếu:
- **Vì sao một điểm PageRank không tách được hai vai trò:** không rút ra được từ trang chiếu (`s01-10`). Câu "PageRank gộp hai vai trò này vào một số" của ghi chú §1.3 không có trên mặt trang.
- **Đầu vào của bài toán liên kết rác (tập nhỏ $T$ do người kiểm xác nhận) và giới hạn "người kiểm chỉ xem được ít trang":** không rút ra được từ trang chiếu (`s01-08`). $T$ chỉ xuất hiện ở `s04-05`, nên TrustRank trông như tự lấy $T$ từ đâu ra.
- **Bản đồ "ba bài toán × thuật toán chính × cải tiến, TrustRank dùng lại PageRank theo chủ đề":** không rút ra được từ trang chiếu (`s01-04` chỉ là danh sách tám dòng).

### 1.2 Từng phương pháp

**PageRank theo chủ đề (mạch 2)**
- **Ý tưởng:** giữ phép lặp của PageRank, nhưng bước dịch chuyển chỉ đưa người lướt về các trang của $S$.
- **Từng bước:** bắt đầu với điểm dồn hết vào $S$. Mỗi vòng, mỗi trang chia điểm cho các trang nó trỏ tới, giữ lại phần $\beta$. Phần $1-\beta$ được trả về các trang của $S$. Đo xem điểm đổi bao nhiêu; dừng khi thay đổi đủ nhỏ.
- **Vì sao giải được:** B, D được nâng, C bị hạ (`s01-07`).
- **Khác PageRank cũ:** chỉ khác dòng dịch chuyển và điểm khởi tạo (`s02-04`).
- Chỗ thiếu:
  - Dòng "chia điểm: $z_{\mathrm A}=\tfrac12\cdot\tfrac12+0$; các $z_i$ khác cũng bằng $\tfrac14$" không kiểm được nếu không có đồ thị: không rút ra được từ trang chiếu (`s02-06`). Ở `s02-01`, các hệ số $\tfrac13$, $\tfrac12$ trong dòng thế số hàng B cũng cần đồ thị.
  - Mạch 2 có giải được vấn đề $8\cdot10^{18}$ byte không? Không rút ra được từ trang chiếu. `s02-10` cho $1{,}3\cdot10^{12}$ phép toán mỗi truy vấn nhưng không có câu kết luận "quá chậm khi người dùng đang chờ".

**Ghép véc-tơ chủ đề tính trước (mạch 3)**
- **Ý tưởng:** tính sẵn một véc-tơ cho mỗi chủ đề; khi có truy vấn thì cộng các véc-tơ đó theo trọng số.
- **Từng bước:** pha tính trước chạy PageRank theo chủ đề cho từng chủ đề. Khi có truy vấn, mỗi trang ứng viên lấy tổng có trọng số các điểm của nó, rồi xếp giảm dần.
- **Vì sao đúng:** điểm theo chủ đề tuyến tính theo phân phối dịch chuyển (`s03-02`).
- **Khác mạch 2:** không lặp khi có truy vấn.
- Chỗ thiếu:
  - Động cơ trên mặt trang (`s03-01`) chỉ là bộ nhớ. Liên kết 2 → 3 ở bảng mạch nói về thời gian. Thế kẹt giữa hai giới hạn không rút ra được từ trang chiếu (`s03-01`, `s02-10`).
  - Số $\tfrac{12}{35}$ ở `s03-02` chưa được giới thiệu: nó là $R[1]_{\mathrm A}$, chỉ xuất hiện ở `s03-06`. Không rút ra được từ trang chiếu (`s03-02`).
  - Ở `s03-03`, "biến thể C cụt" là đồ thị nào, vì sao $\beta$ đổi thành $\tfrac12$, "A có $\tfrac35$ theo $v_{\mathrm A}$" nghĩa là gì: không rút ra được từ trang chiếu. Vì sao phải quan tâm cách bù nút cụt theo $v$ cũng không có. Nhận xét 04.11 của ghi chú nêu lý do: NetworkX mặc định bù nút cụt theo `personalization`.

**TrustRank (mạch 4)**
- **Ý tưởng:** PageRank theo chủ đề với tập chủ đề là các trang người kiểm đã xác nhận tốt.
- **Từng bước:** lập phân phối đều trên $T$, rồi gọi lại thuật toán của mạch 2.
- **Vì sao giải được:** trang không tới được từ $T$ có điểm 0 (`s04-04`). Cụm chỉ nhận tin cậy qua liên kết bình luận, và TrustRank của trang đích không tăng theo $m$ (`s04-09`).
- **Khác mạch 2:** chỉ khác $v$.
- Chỗ thiếu:
  - "Y có điểm từ vòng 2, P₁ từ vòng 3" là hình ảnh tin cậy lan theo từng vòng. Bảng `s04-07` không có đồ thị nên không rút ra được từ trang chiếu.
  - Ở `s04-05`, việc của sinh viên là "chỉ trên hình đường D → C → Y", nhưng hình `tap-tin-cay.svg` là sơ đồ chung, không có đồ thị bảy trang. Không rút ra được từ trang chiếu.
  - Để thấy vì sao PageRank thua mà TrustRank thắng, phải so số hạng $\tfrac{\beta}{1+\beta}\tfrac mn$ ở `s04-03` với công thức ở `s04-09`, cách nhau sáu trang. Không trang nào đặt hai công thức cạnh nhau.

**Khối lượng rác (mạch 5)**
- **Ý tưởng:** so TrustRank với PageRank của chính trang.
- **Từng bước:** chạy PageRank, chạy TrustRank, rồi lấy 1 trừ tỷ số của hai điểm.
- **Khác mạch 4:** ngưỡng $s>0$ bắt đúng cụm, còn ngưỡng TrustRank bắt nhầm A, C (`s05-04`).
- Chỗ thiếu:
  - **Vì sao chia cho PageRank lại sửa được lỗi bắt nhầm:** không rút ra được từ trang chiếu (`s05-01`, `s05-04`). Ý "trang xa $T$ có TrustRank thấp nhưng PageRank cũng thấp; chia cho PageRank khử yếu tố khoảng cách" chỉ có ở ghi chú §5.
  - **Vì sao $s$ âm:** không rút ra được từ trang chiếu (`s05-03`). Chú giải "(1) phần điểm trang nhận nhờ tin cậy" còn gây hiểu sai, vì tỷ số của A bằng $\tfrac75>1$.

**HITS (mạch 6)**
- **Ý tưởng:** mỗi trang có hai điểm định nghĩa lẫn nhau; lặp hai lượt cộng xen kẽ và chia cho phần tử lớn nhất.
- **Từng bước:** mọi trang bắt đầu với điểm trung tâm 1. Lượt uy tín: mỗi trang cộng điểm trung tâm của các trang trỏ tới nó. Lượt trung tâm: mỗi trang cộng điểm uy tín của các trang nó trỏ tới. Sau mỗi lượt chia cho số lớn nhất; dừng khi thay đổi nhỏ.
- **Vì sao chia:** không chia thì điểm tăng 6, 29, 139 (`s06-01`).
- **Khác PageRank:** chuyển nguyên điểm thay vì chia theo bậc ra, có hai véc-tơ, chuẩn hóa theo giá trị lớn nhất (`s06-03`).
- Chỗ thiếu:
  - `s06-05` và `s06-06` không có đồ thị năm trang (hình cuối cùng ở `s01-11`). Dòng "B nhận từ A, D" cần hình.
  - Vì sao giới hạn là véc-tơ riêng của $LL^{\mathsf T}$: không rút ra được từ trang chiếu (`s06-08`, `s06-09`). Câu "HITS là phép lặp lũy thừa trên $LL^{\mathsf T}$, giống Thuật toán 03.6" không có trên mặt trang.

### 1.3 Công thức chính

| Công thức (trang) | Kể lại được | Chỗ thiếu |
|---|---|---|
| $F_v$ (`s02-01`) | (1) điểm đi theo liên kết; (2) điểm của nút cụt chia đều; (3) phần dịch chuyển chỉ về $S$. Kết quả là điểm vòng sau. | Hệ số $\tfrac13$, $\tfrac12$ trong dòng thế số cần đồ thị: không rút ra được từ trang chiếu (`s02-01`). |
| Cận sai số $\tfrac{\beta}{1-\beta}\Delta_t$ (`s02-09`) | (1) bằng 4; (2) đo được sau mỗi vòng. Nhân hai số ra cận của sai số thật. | Vì sao hệ số là $\beta/(1-\beta)$: dòng "Trực quan. $(1-\beta)v$ triệt tiêu" không nối được với cận. Cận $0{,}64$ so với sai số thật $0{,}046$ thì dùng làm gì, và quan hệ với cận $2\beta^t$ ra 86 vòng ở `s02-10` ra sao: không rút ra được từ trang chiếu. |
| Tính tuyến tính (`s03-02`) | Vế trái là điểm theo chủ đề của truy vấn, vế phải là tổng có trọng số các véc-tơ tính trước. | $\tfrac{12}{35}$ không rõ nguồn (đã nêu ở 1.2). |
| $y$ có hệ số khuếch đại (`s04-02`, `s04-03`) | (1) đóng góp từ ngoài được nhân lên vì điểm đi vòng đích → hỗ trợ → đích giữ lại $\beta^2$; (2) phần dịch chuyển của $m$ trang hỗ trợ dồn về đích; (3) phần dịch chuyển vào chính trang đích. | Đọc $1/(1-\beta^2)$ thành $x+\beta^2x+\beta^4x+\dots$ (mỗi vòng quay lại một phần $\beta^2$) cần một hình; hiện chỉ có một câu ở `s04-02`. |
| $y_\rho$ (`s04-09`) | Chỉ còn phần tin cậy từ ngoài, vẫn được khuếch đại; không có $m$. | Không thấy được số hạng nào đã mất so với $y$ nếu không lật lại `s04-03`. |
| $s_i=1-\rho_i/r^*_i$ (`s05-01`) | (1) là tỷ số tin cậy trên PageRank; $s$ gần 1 thì nghi rác. | Ý nghĩa của tỷ số lớn hơn 1, $s$ âm và lý do chia: không rút ra được từ trang chiếu (`s05-01`). |
| $a=N(L^{\mathsf T}h)$, $h=N(La)$ (`s06-02`) | (1) cộng điểm trung tâm của các trang trỏ tới; (2) cộng điểm uy tín của các trang được trỏ tới; $N$ chia cho số lớn nhất. | Đủ. |
| Chi phí $5n+\ell$, $K(9n+2\ell)+2n$, $8n+2\ell$ | Cộng từ bảng bước × số lần. | Đủ. |

---

## 2. Mạch truyện cả bài

### 2.1 Thứ tự các mạch

Thứ tự 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 nhóm theo bài toán, khớp ghi chú và bảng mạch. Nên giữ. Riêng liên kết **3 → 4** ghi ở `storyboard-chung.md` §1 là sai bản chất: TrustRank gọi lại PAGERANK-THEO-CHỦ-ĐỀ của **mạch 2**, không dùng gì của mạch 3. Mạch 3 là một nhánh rẽ. Nên:
- sửa dòng liên kết thành "2 → 4 (qua mạch 3)";
- thêm câu nối trên `s04-00` hoặc `s04-05`: "TrustRank là PageRank theo chủ đề của mạch 2 với $S=T$". Listing `s04-06` đã thể hiện điều này nhưng chỉ bằng mã giả.

### 2.2 Câu hỏi trung tâm (`s01-05`)

`s01-05` là một câu dài 37 từ, gộp ba câu hỏi con. Sinh viên khó tách ra. Đề xuất viết thành hộp ba dòng, mỗi dòng ứng một mạch và một con số đã có:
1. "theo chủ đề: điểm riêng cho người dùng mà không lưu $8\cdot10^{18}$ byte?"
2. "chống rác: điểm mà cụm thao túng không nâng được?"
3. "hai vai trò: hai điểm cho mỗi trang?"

Thêm một dòng chung "trên $n=10^9$ trang, $\ell=10^{10}$ liên kết". Tổng vẫn ≤ 40 từ. Câu trả lời ở `s07-03` khớp ba dòng này, và dòng kết "Y: 0,310; 0,146; $s=0{,}53$" khép lại ví dụ mạch 1. Đây là điểm mạnh, nên giữ.

### 2.3 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi hiện tại | Nhận xét | Đề xuất |
|---|---|---|---|
| 1 | `s01-09`: trang nào đứng đầu? | Tốt: đoán trước rồi mới tính, nhắm đúng hiểu nhầm. | Giữ. |
| 2 | `s02-02`: tổng của $F_v(r)$ khi $v$ **không** là phân phối | Lệch trọng tâm: hỏi về một trường hợp ngoài định nghĩa, không liên quan việc tính điểm theo chủ đề. | Thay bằng câu trên trang ▶ `s02-06`: "Sau vòng 1 từ $r^0=v$, A (không thuộc $S$) có điểm 0 không?" Lời giải ở fragment: $\tfrac15$, vì B trỏ tới A. Hiểu nhầm nhắm tới là "trang ngoài $S$ có điểm 0". Câu này chuẩn bị cho mạch 4, nơi A, C nhận tin cậy. |
| 3 | `s03-03`: ghép có đúng khi bù nút cụt theo $v$? | Đồ thị mới, $\beta$ mới, không hình; tốn hai trang. | Đưa phản ví dụ thành một dòng "Giả thiết:" (xem 4.1). Câu hỏi mạch chuyển sang ▶ `s03-06`: "Trang đứng đầu khi ghép có phải là trang đứng đầu của $R[1]$ hay $R[2]$?" Lời giải: A, dù A chỉ đứng thứ hai ở cả hai. |
| 4 | `s04-09`: $y_\rho$ khi $m$ tăng 1000 lần | Tốt nhất bài: đúng ý then chốt. | Đặt công thức $y$ của PageRank cạnh $y_\rho$ trên cùng trang (xem 4.3). |
| 5 | `s05-03` ▶: ngưỡng $s>0$ bắt trang nào | Tốt. | Giữ. |
| 6 | `s06-05` ▶: điểm trung tâm của E | Đáp án đã lộ ở `s01-11` (E được 0) nên câu hỏi gần như hiển nhiên. | Hỏi về C: "C có liên kết ra; điểm trung tâm của C về đâu?" Đáp án: $\tfrac16\to\tfrac1{29}\to0$, vì C chỉ trỏ tới E, mà E có điểm uy tín thấp. Hiểu nhầm nhắm tới là "có liên kết ra là có điểm trung tâm dương". Câu này cho thấy hai điểm củng cố lẫn nhau. Số đã có ở `s06-06` và `s06-09`. |

Về đầu ra: bảng mạch ghi đầu ra bằng số, rõ. Nhưng đầu ra của mạch 2 không được đánh giá trên mặt trang. `s02-10` dừng ở $1{,}3\cdot10^{12}$ phép toán mà không có câu kết luận, nên mạch 3 thiếu lý do mở đầu.

### 2.4 Liên kết giữa các mạch: những chỗ chỉ có ở storyboard, chưa có trên mặt trang

- **1 → 2:** câu "lưu một véc-tơ cho mỗi người dùng tốn $8\cdot10^{18}$ byte, nên cần tính $r^*_v$ theo yêu cầu" không có trên trang nào.
- **2 → 3:** thế kẹt "lưu sẵn cho mỗi người: $8\cdot10^{18}$ byte; tính khi có truy vấn: $1{,}3\cdot10^{12}$ phép toán" phải nằm trên `s03-01`. Hiện trang này chỉ nêu bộ nhớ. Hình `luu-vector-theo-chu-de.svg` nên có ba phương án: lưu mỗi người dùng, tính mỗi truy vấn, tính trước mỗi chủ đề.
- **4 → 5:** `s04-10` viết "Ngưỡng 0,16 bắt Y cùng hai trang tốt A, C". Câu này không nói chiều của ngưỡng (bắt trang có $\rho$ **dưới** ngưỡng), bỏ sót P₁, P₂, và bỏ lỡ điểm mấu chốt: $\rho_{\mathrm Y}=0{,}146>\rho_{\mathrm A}=0{,}145$, nên **không ngưỡng nào trên $\rho$ bắt được Y mà tha A**. Viết đúng câu này thì mạch 5 có lý do mở đầu sắc.
- **5 → 6:** không có câu nối trên mặt trang. Đề xuất: `s06-01` mở bằng "Tiếp ví dụ ở `s01-11`: lặp thêm, điểm trung tâm của A lên 6, 29, 139", để nối với lượt đếm sinh viên đã làm ở mạch 1.

---

## 3. Kiểm trình tự NT-DSFA-14

Trình tự chuẩn: bài toán → ví dụ → ứng dụng → tính chất (có chứng minh nếu có) → ý tưởng → mã giả và chạy tay (số liệu và hình hiện dần) → cài đặt → đánh giá (bất biến; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến → bài tập.

| Mạch | Đúng | Lệch |
|---|---|---|
| 1 | Bài toán → ví dụ → ứng dụng cho cả ba bài toán; ứng dụng nêu một lần, ở `s01-12`. | (a) `s01-08` thiếu đầu vào $T$ và giới hạn tài nguyên; `s01-10` thiếu đầu vào (đồ thị con theo truy vấn), giới hạn, và lý do PageRank không làm được. `s01-06` chỉ có giới hạn qua phép nhân. (b) `s01-12` liệt kê hệ thống nhưng **không nói vai trò của thuật toán trong hệ thống**; cột "Điểm dùng" chỉ lặp tên điểm. NetworkX là thư viện, không phải hệ thống thật. (c) `s05-05` nhắc chính sách `ugc` của Google, một ứng dụng nêu ngoài mạch 1, trong khi `s01-12` không có dòng Google. |
| 2 (chính, vòng đầy đủ) | Tính chất có chứng minh (`s02-02`, `s02-03`) → ý tưởng (`s02-04`) → mã giả (`s02-05`) → chạy tay ngay sau (`s02-06`) → cài đặt (`s02-07`) → bất biến (`s02-08`) → hội tụ (`s02-09`) → thời gian (`s02-10`) → bài tập (`s02-11`). | (a) **Bộ nhớ** không có trên mặt trang. (b) **Tốt nhất, xấu nhất, trung bình** không được nêu. Có đủ số liệu: xấu nhất 86 vòng theo cận $2\beta^t$; thực tế 8 vòng ($\tau=10^{-3}$) và 21 vòng ($\tau=10^{-8}$) ở `s02-07`. Nên gom vào `s02-10`. (c) Chạy tay chỉ có số, **không có hình**. (d) Hình hai nhánh, biểu diễn trực quan của ý tưởng, đứng sau công thức (`s02-04` sau `s02-01`); `s02-01` và `s02-04` lặp ý "chỉ khác số hạng (3)". |
| 3 (cải tiến, vòng rút gọn) | Ý tưởng → mã giả → chạy tay → chi phí → bài tập. | (a) Vòng rút gọn nhưng dài 9 trang, gần bằng vòng đầy đủ. Phản ví dụ chiếm hai trang (`s03-03`, `s03-04`). (b) Ý tưởng (`s03-01`) không nêu giới hạn về thời gian của mạch 2. (c) Listing `s03-05` để pha tính trước ở một dòng chữ ngoài `<pre>`; mã giả chưa đủ bước. Nên thêm thủ tục có tên TÍNH-TRƯỚC (2–3 dòng, gọi PAGERANK-THEO-CHỦ-ĐỀ). Chữ trong `<pre>` không tính vào số đếm. |
| 4 (chính, vòng đầy đủ) | Tính chất có chứng minh dạng phương trình (`s04-01`–`s04-04`) → ý tưởng (`s04-05`) → mã giả (`s04-06`) → chạy tay (`s04-07`) → cài đặt (`s04-08`) → đánh giá chất lượng (`s04-09`, `s04-10`) → bài tập. | (a) **Bất biến và tính đúng** không có dù một dòng trên mặt trang; câu "kế thừa Thuật toán 04.4" chỉ nằm trong storyboard. (b) **Bộ nhớ** và **tốt nhất, xấu nhất** không có. (c) Mệnh đề 04.14 (`s04-04`) không có lý do một dòng, kể cả ở dạng "Trực quan.". (d) Chạy tay không có hình, dù "lan từng vòng" là ý trực quan nhất của mạch. (e) Định nghĩa cụm (`s04-01`) không có hình. |
| 5 (cải tiến, vòng rút gọn) | Mã giả kèm chi phí và bộ nhớ (`s05-02`) → chạy tay (`s05-03`) → đánh giá → bài tập. | **Bước ý tưởng không có.** `s05-01` là định nghĩa cộng câu "Trực quan." mô tả kết quả ($s$ gần 1 thì…), không nêu lý do chia cho PageRank. |
| 6 (chính, vòng đầy đủ) | Tính chất (`s06-01`) → định nghĩa (`s06-02`) → ý tưởng (`s06-03`) → mã giả với bốn hàm con có tên (`s06-04`) → chạy tay hai trang → cài đặt → bất biến → giới hạn → thời gian và bộ nhớ (`s06-10`) → bài tập. | (a) **Tốt nhất, xấu nhất** thiếu. Có sẵn số: 7 vòng trên đồ thị năm trang với tỷ số $\lambda_2/\lambda_1\approx0{,}42$; khi $\lambda_1=\lambda_2$ thì giới hạn phụ thuộc $h^0$ (`s06-09`). Nên thêm một dòng ở `s06-10`. (b) Chạy tay không có hình. (c) Không nêu "đây là phép lặp lũy thừa" ở bất biến, nên đoạn từ lý thuyết sang thuật toán bị gãy. |
| 7, 8 | Đúng khung NT15 và NT-DSFA-10. | — |

---

## 4. Đề xuất cụ thể (ưu tiên theo mức giúp sinh viên tự kể lại)

### 4.1 Ưu tiên 1: những chỗ "không rút ra được"

1. **Hình đồ thị thu nhỏ trên mọi trang ▶ và trang có dòng thế số** (`s02-01`, `s02-06`, `s03-06`, `s04-07`, `s05-03`, `s06-05`, `s06-06`). Không thêm trang.
   - **`s02-06`:** đồ thị bốn trang, B, D viền đôi ("tập S"). Mỗi cạnh ghi phần chia ($\tfrac13$ trên ba cạnh ra của A, $\tfrac12$ trên hai cạnh ra của B và D, 1 trên C → A). Mỗi đỉnh có ô số; fragment chỉ thêm ô số của vòng mới, bảng giữ nguyên.
   - **`s04-07`:** đồ thị bảy trang, $T=\{\mathrm B,\mathrm D\}$ viền đôi. Vòng 1: A, C tô nhạt, nhãn "vòng 1". Vòng 2: Y tô, cạnh C → Y đậm, nhãn "vòng 2". Vòng 3: P₁, P₂ tô, nhãn "vòng 3". Hình này trả lời việc của sinh viên ghi ở trang.
   - **`s06-05`, `s06-06`:** đồ thị năm trang. Lượt uy tín vẽ mũi tên xuôi chiều cạnh, nhãn "cộng $h$"; lượt trung tâm vẽ mũi tên ngược, nhãn "cộng $a$". Ô bên dưới mỗi đỉnh ghi $a$ và $h$.
   - **Ràng buộc mật độ:** trang có hình có trần 30 từ. Cần cắt chữ ở `s02-06` (32: bỏ dòng "$r^1_{\mathrm A}=\tfrac45\cdot\tfrac14$", vì đã trùng bảng và trở thành lời giải của câu hỏi mới), `s05-03` (36: đưa dòng mẫu hàng A về ghi chú diễn giả, giữ hàng Y) và `s06-05` (36: rút câu hỏi còn một dòng, bỏ dòng *khởi tạo* vì đã trùng hàng đầu bảng).

2. **`s03-01`: nêu thế kẹt hai giới hạn.** Hình mới thay `luu-vector-theo-chu-de.svg`: ba cột ngang hàng.
   - "Lưu mỗi người": $8\cdot10^{18}$ byte, truy vấn tức thì.
   - "Tính mỗi truy vấn": $8\cdot10^9$ byte, $1{,}3\cdot10^{12}$ phép toán.
   - "Tính trước mỗi chủ đề": $1{,}28\cdot10^{11}$ byte, $31\,000$ phép toán.

   Tô cột thứ ba; ô quá giới hạn có viền đỏ kèm nhãn "quá lớn" hoặc "quá chậm". Chữ trên trang khoảng 25 từ.

3. **Mạch 5: thêm trang ý tưởng có hình** "Chia cho PageRank để khử khoảng cách tới T", đặt trước `s05-01`. Là biểu đồ phân tán:
   - Trục hoành là PageRank $r^*$, trục tung là TrustRank $\rho$, bảy điểm: A (0,103; 0,145), B = D (0,094; 0,231), C (0,094; 0,131), Y (0,310; 0,146), P₁ = P₂ (0,153; 0,058).
   - Đường ngang nét đứt $\rho=0{,}16$, nhãn "ngưỡng TrustRank": dưới đường có A, C, Y, P.
   - Đường chéo $\rho=r^*$, nhãn "$s=0$": dưới đường chỉ có Y, P₁, P₂.
   - Câu khẳng định: "A, C xa T nên ít tin cậy, nhưng PageRank cũng nhỏ; chỉ cụm có PageRank vượt tin cậy."

   Đây là hình duy nhất cho thấy vì sao cải tiến tốt hơn. Trang này cần có (xem 4.4).

4. **`s05-01`:** sửa chú giải (1) thành "tỷ số tin cậy trên PageRank: lớn hơn 1 khi trang được tin cậy hơn mức PageRank, khi đó $s<0$".

5. **`s04-10`:** thay câu ngưỡng bằng "Y có $\rho=0{,}146$, cao hơn A $0{,}145$: ngưỡng nào bắt được Y cũng bắt A." Trục số đã có sẵn.

6. **Mạch 1:**
   - `s01-08` thêm "**Đầu vào:** đồ thị; tập nhỏ $T$ trang người kiểm đã xác nhận tốt". Bỏ nhãn 6 âm tiết "đóng góp từ ngoài vào đích" khỏi hình để giữ ≤ 30.
   - `s01-10` thêm "PageRank gộp hai vai trò thành một số", rút câu đầu ra còn "Đầu ra: hai điểm mỗi trang", vì định nghĩa trung tâm và uy tín đã nằm trên nhãn hình.
   - `s01-04` dùng sơ đồ cấu trúc chương: ba cột bài toán → thuật toán chính → cải tiến, mũi tên "dùng lại" từ mạch 2 sang mạch 4, mỗi ô là liên kết `#/k`. Dùng `note-cau-truc-chuong-04.svg` vẽ lại bản `-slide`, bỏ "Mục k".

### 4.2 Ưu tiên 2: trình tự NT-DSFA-14

7. **`s01-12`: đổi cột "Điểm dùng" thành "Vai trò trong hệ thống"** và bỏ hai dòng NetworkX (thư viện, đã có ở cài đặt `s06-07`).
   - Twitter WTF: "bước 1 lấy vòng tin cậy của người dùng (PageRank cá nhân hóa); bước 2 xếp tài khoản gợi ý (SALSA, họ HITS)".
   - Pinterest Pixie: "đi bộ có khởi động lại từ ghim của truy vấn".
   - AltaVista: "xếp 31 triệu site theo TrustRank".
   - Yahoo!: "xếp 73,3 triệu máy chủ theo khối lượng rác".
   - Google: "nhãn `ugc` đánh dấu trang tác động được".

   Khi đó `s05-05` chỉ còn nhắc lại ứng dụng đã nêu. Số đếm giữ ≤ 40 nhờ bỏ NetworkX.
8. **`s02-10`:** thêm "Bộ nhớ: $r$, $r'$, $v$: $24n$ byte" và "Xấu nhất 86 vòng (cận $2\beta^t$); thực tế dừng sau 8 vòng ($\tau=10^{-3}$) hoặc 21 vòng ($\tau=10^{-8}$)". Chuyển dòng số vòng ở `s02-07` sang đây. Dòng "Trực quan." của `s02-09` thay bằng "Hai cận: $2\beta^t$ biết trước khi chạy; $\tfrac{\beta}{1-\beta}\Delta_t$ đo trong lúc chạy."
9. **`s04-06`:** thêm một dòng "**Bất biến:** như PAGERANK-THEO-CHỦ-ĐỀ với $v=v_T$; bộ nhớ $24n$ byte." Số đếm từ 32 lên khoảng 38.
10. **`s06-08`:** câu "Trực quan." viết "HITS là phép lặp lũy thừa trên $LL^{\mathsf T}$, có chuẩn hóa". **`s06-10`:** thêm "7 vòng trên đồ thị năm trang; không hội tụ về một giới hạn duy nhất khi $\lambda_1=\lambda_2$".
11. **`s03-05`:** thêm thủ tục TÍNH-TRƯỚC vào `<pre>`.
12. **`s02-01`:** đặt hình hai nhánh vào đây và tô (3) bằng `\tA`, nhánh $\beta$ bằng `\tB`. Trang khi đó có biểu diễn thứ hai, đúng NT32. `s02-04` giữ bảng so với Thuật toán 03.12; bỏ câu "Đi theo liên kết với xác suất $\beta$ như cũ" để tránh lặp.

### 4.3 Ưu tiên 3: tăng trực quan cho mạch 4

13. **`s04-01`:** thêm hình `cum-thao-tung-slide.svg` (28 từ, trần 30). Sinh viên kiểm ba điều kiện trên hình, đúng việc ghi ở trang.
14. **`s04-05`:** thay `tap-tin-cay.svg` bằng đồ thị bảy trang, B, D viền đôi ("tập T"), hai đường D → C → Y và B → A → C → Y tô đậm, cạnh C → Y nhãn "bình luận".
15. **`s04-09`:** đặt hai công thức chồng nhau. Dòng PageRank: $y=\tfrac{x}{1-\beta^2}+\tfrac{\beta}{1+\beta}\tfrac mn+\tfrac1{n(1+\beta)}$. Dòng TrustRank: $y_\rho=\tfrac{x_\rho}{1-\beta^2}$, với số hạng có $m$ gạch chéo và nhãn "$v_T=0$ trên cụm". Công thức hiển thị không tính vào số đếm.
16. **`s04-02`:** trên hình luồng điểm, vẽ thêm vòng đích → hỗ trợ → đích nhãn "giữ $\beta^2$", và một dải cột giảm dần $x,\ \beta^2x,\ \beta^4x,\dots$ nhãn "tổng $=x/(1-\beta^2)$". Kiểm số đếm: hiện 24, trần 30.

### 4.4 Cân đối trang (trần 72)

| Thay đổi | Trang |
|---|---|
| Gộp `s02-02` và `s02-03` thành một trang "Mệnh đề và chứng minh" (khoảng 30 từ); câu hỏi mạch 2 chuyển sang ▶ `s02-06` | −1 |
| Gộp `s03-03` và `s03-04` thành một trang "Giả thiết không được bỏ", không câu hỏi, có kết luận "cùng $\beta$, bù theo $u$; NetworkX mặc định bù theo `personalization`". Câu hỏi mạch 3 chuyển sang ▶ `s03-06` | −1 |
| Thêm trang ý tưởng mạch 5 (biểu đồ phân tán, mục 4.1 ý 3) | +1 |
| Mọi đề xuất khác: sửa hoặc thêm vào trang sẵn có | 0 |
| **Tổng** | **71 → 70** (trần 72) |

Mạch 3 còn 8 trang, mạch 5 còn 8 trang.

---

## 5. Lỗi nhỏ

- `s02-02`: câu hỏi cho $v$ không là phân phối, mâu thuẫn với định nghĩa vừa nêu ở `s02-01`. Nếu giữ câu hỏi, cần ghi rõ "bỏ giả thiết".
- `s03-03`: $\beta=\tfrac12$ là lần duy nhất trong bài lệch $\beta=\tfrac45$ mà mặt trang không nêu lý do.
- `s07-03`: cột "Chi phí trên Web" trộn đơn vị: tổng phép toán ($2{,}50\cdot10^{12}$) với chi phí mỗi vòng ($8n+2\ell$). Nên quy hết về tổng với $K=86$ (HITS: $2{,}41\cdot10^{12}$, số đã có ở §9 của storyboard).
- `s04-10`, `s05-03`: phương án (c) "Y, P₁, P₂, A, C" khớp trục số, nhưng câu ở `s04-10` chỉ nêu "Y cùng A, C". Cần thống nhất.
- `storyboard-chung.md` §1, dòng liên kết 3 → 4: sửa như mục 2.1.

---

## 6. Chấm điểm

Mục Kể lại có chín chỗ "không rút ra được từ trang chiếu", trong đó có ý đồ của mạch 3 và mạch 5. Vì vậy hai tiêu chí đầu chưa đạt 9. Ý 3 (công thức) chưa đầy đủ ở $F_v$, cận sai số và $s_i$, nên "Liên kết ví dụ–toán" cũng dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,0 |
