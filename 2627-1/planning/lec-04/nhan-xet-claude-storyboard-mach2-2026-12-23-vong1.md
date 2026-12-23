# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 5,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Xếp hạng theo chủ đề: PageRank theo chủ đề", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard Mạch 2: Xếp hạng theo chủ đề, PageRank theo chủ đề (`lec04-s02-00` … `s02-11`)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc mục "Mặt trang" và hình dự kiến của 12 trang mạch 2.*

### 1. Ý đồ của phần này

Phần này tính một điểm xếp hạng nghiêng về một tập chủ đề $S$. Cách làm là lặp như PageRank, chỉ đổi nơi người lướt dịch chuyển tới (`s02-00`). Phần đi từ định nghĩa $F_v$ và $r^*_v$, qua tính chất "giữ phân phối", ý tưởng so với Thuật toán 03.12, mã giả, chạy tay trên đồ thị bốn trang, cài đặt, tính đúng, hội tụ, chi phí, rồi kết bằng một bài tập.

Vì sao cần giải bài toán này: **không rút ra được từ trang chiếu** (`s02-00`, `s02-01`). Không trang nào của mạch 2 nói ai cần điểm nghiêng về $S$. Không trang nào nói PageRank chung xếp A đầu và B = C = D, hay vì sao không lưu sẵn một véc-tơ cho mỗi người dùng. Đến `s02-06`, tôi gặp $S=\{\mathrm B,\mathrm D\}$ mà không biết vì sao chọn B, D. Tôi cũng không có gì để so mà thấy kết quả "nghiêng" hơn trước.

### 2. Thuật toán PAGERANK-THEO-CHỦ-ĐỀ (cùng hàm con MỘT-VÒNG-THEO-CHỦ-ĐỀ)

- **Ý tưởng trong một câu.** Lặp phép tính một vòng của PageRank, nhưng phần dịch chuyển chỉ đổ vào các trang của $S$ thay vì chia đều cho mọi trang (`s02-04`).
- **Kể từng bước.**
  - Bắt đầu với điểm bằng chính $v$.
  - Mỗi vòng, cộng điểm đang nằm ở các nút cụt.
  - Cho mỗi trang chia điểm của nó cho các trang nó trỏ tới, được $z$.
  - Lấy phần điểm của nút cụt chia đều cho mọi trang.
  - Điểm mới của trang $i$ là $\beta z_i$, cộng phần bù, cộng $(1-\beta)v_i$.
  - Đo xem điểm đổi bao nhiêu so với vòng trước. Nếu đổi ít hơn $\tau$ thì dừng, không thì lặp tiếp, nhiều nhất $K$ vòng (`s02-05`).
  - Ba hàm con TỔNG-NÚT-CỤT, MỘT-VÒNG, ĐỘ-THAY-ĐỔI làm gì thì **không rút ra được từ trang chiếu** (`s02-05`). Trang chỉ ghi "như Thuật toán 03.12". Tôi phải tự đoán ĐỘ-THAY-ĐỔI là tổng trị tuyệt đối các hiệu, bằng cách tính ngược từ $\Delta_0=4/5$ ở `s02-06`.
- **Vì sao nó giải được vấn đề.** Từ hình hai nhánh (`s02-04`), tôi thấy nhánh $1-\beta$ luôn rơi vào $S$, nên trang của $S$ được cộng thêm mỗi vòng. Hai ý sau thì **không rút ra được từ trang chiếu**:
  - Trang mà $S$ trỏ tới cũng được nâng, nên A có 0,257 dù không thuộc $S$ (`s02-04`, `s02-06`).
  - Kết quả cuối khác PageRank chung ở đâu: bảng `s02-06` dừng ở $r^3$ và không có hàng giới hạn hay hàng PageRank chung để so (`s02-06`).
- **Vì sao kết quả là $r^*_v$ và dừng được.**
  - Bất biến "mỗi $r^t$ là phân phối, $r^{t+1}=F_v(r^t)$" kể lại được (`s02-08`).
  - Vì sao một vòng tính đúng $F_v$: trang chỉ ghi "theo Định nghĩa 04.1". Việc ghép $\beta z_i$, $e$, $(1-\beta)v_i$ với các số hạng (1), (2), (3) **không có trên trang** (`s02-08`).
  - Vì sao dãy co: tôi đọc được "$(1-\beta)v$ triệt tiêu", nhưng không kể được tại sao triệt tiêu thì khoảng cách co lại $\beta$ lần (`s02-09`).
- **Khác Thuật toán 03.12 ở đâu.** Kể lại được từ bảng `s02-04`: khởi tạo $v$ thay cho $u$; phần dịch chuyển riêng từng trang thay cho chia đều; phần bù nút cụt giữ nguyên. Việc "chỉ hai dòng của MỘT-VÒNG-DỊCH-CHUYỂN phải sửa" thì **không làm được**, vì listing cũ không có trên trang (`s02-04`). Vì sao mỗi vòng tốn $5n+\ell$ thay cho $4n+\ell$ cũng **không rút ra được từ trang chiếu** (`s02-10`).

### 3. Các công thức chính

- **$F_v(r)_i$ (`s02-01`).**
  - (1) $\beta\sum_{j\to i}r_j/d_j$: phần trang $i$ nhận theo liên kết. Mỗi trang trỏ tới $i$ chia đều điểm của mình, nhân với xác suất đi theo liên kết $\beta$. Nghĩa của $d_j$ (số liên kết ra) **không có trên trang** (`s02-01`).
  - (2) $\beta\delta(r)/n$: phần bù nút cụt. Nghĩa của $\delta(r)$ **không có trên trang** (`s02-01`). Trong suốt mạch 2, số hạng này luôn bằng 0.
  - (3) $(1-\beta)v_i$: phần dịch chuyển. Nhãn ghi "dịch chuyển về $S$", nhưng $v$ liên hệ với $S$ thế nào ($v_i=1/|S|$ khi $i\in S$, bằng 0 khi không) **không rút ra được từ trang chiếu** (`s02-01`). Tôi chỉ đoán được ở `s02-06`.
  - **Dòng thế số hàng B.** Tôi không biết vì sao có $\tfrac13$, $\tfrac12$: trang không có đồ thị, không nói A có ba liên kết ra và D có hai. Tôi cũng không biết $9/35$, $59/210$ từ đâu ra: vector $r^*_v$ đầy đủ không có ở trang nào của mạch 2. Cả hai **không rút ra được từ trang chiếu** (`s02-01`).
- **Tổng của $F_v(r)$ (`s02-03`).** Tôi kể được: phần đi theo liên kết giữ nguyên tổng của $r$, phần dịch chuyển cộng $(1-\beta)$ lần tổng của $v$. Ký hiệu $\bar M$ chưa từng có trên trang. Việc "$\bar Mr$ chính là (1) cộng (2) chia cho $\beta$" **không rút ra được từ trang chiếu** (`s02-03`). Tính chất này dùng để làm gì trong thuật toán (khởi tạo bằng một phân phối) chỉ nằm ở ghi chú diễn giả (`s02-03`).
- **Cận sai số $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ (`s02-09`).**
  - (2) $\Delta_t$ đo được sau mỗi vòng.
  - (1) chỉ được ghi "bằng 4". Vai trò của nó (độ thay đổi cuối nhân lên thành cận sai số) **không có trên trang**.
  - Sai số thật $8/175$ không tự kiểm được, vì thiếu $r^*_{v,\mathrm C}$ (`s02-09`).
  - Số 2 trong $2\beta^t$ (khoảng cách lớn nhất giữa hai phân phối) **không rút ra được từ trang chiếu** (`s02-09`).
- **Chi phí (`s02-10`).** Cộng bảng ra $5n+\ell$ được. Còn $K_\varepsilon=\lceil\ln(2/\varepsilon)/\ln(1/\beta)\rceil$ đến từ đâu (giải $2\beta^t\le\varepsilon$ của trang trước) thì **không rút ra được từ trang chiếu** (`s02-10`).

**Kết luận của vai sinh viên.** Tôi theo được khung lớn và cách vòng lặp chạy. Tôi không kể trọn được vì sao cần thuật toán, $v$ nối với $S$ ra sao, các con số của ví dụ từ đâu ra, và vì sao nó co. Phần lớn chỗ hụt nằm ở `s02-01` (thiếu đồ thị, thiếu $v_S$, thiếu $r^*_v$) và `s02-06` (thiếu đồ thị, thiếu hàng giới hạn).

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét | Lệch trình tự? |
|---|---|---|---|
| 1. Bài toán | mạch 1 (`s01-06`); định nghĩa $r^*_v$ ở `s02-01` | Đầu ra của bài toán ($r^*_v$) là phần của bài toán, nhưng được xếp ở mạch 2 với nhãn "bước 4". | **Có.** Định nghĩa dời từ bước 1 sang bước 4. Mạch 2 cũng không nhắc lại bài toán (đầu vào, đầu ra, đáp số cần đạt) như đoạn mở §2 của ghi chú. |
| 2. Ví dụ | mạch 1 (`s01-07`) | Ví dụ B, D không được nhắc lại khi mạch 2 dùng nó. | Không lệch, nhưng thiếu dây nối. |
| 3. Ứng dụng | `s01-12` | Nêu một lần ở mạch 1, mạch 2 không lặp lại. | Không lệch. |
| 4. Tính chất | `s02-02`, `s02-03` | Có Mệnh đề 04.3 và chứng minh. Tính chất "$r^*_v$ tồn tại và duy nhất", điều kiện để định nghĩa ở `s02-01` có nghĩa, lại nằm ở `s02-09`. | **Có.** Tồn tại và duy nhất là tính chất của bài toán nhưng đặt ở bước 8; `s02-01` gọi "*điểm* cố định" trước khi biết nó duy nhất. |
| 5. Ý tưởng | `s02-04` | Dòng "Trực quan. Chỉ số hạng (3) khác $F$" ở `s02-01` đã nói trước ý tưởng. Hình hai nhánh (mô hình người lướt) giải thích định nghĩa nhưng đặt ở bước 5. | **Lệch nhẹ.** Mô hình đáng lẽ đi cùng định nghĩa; trang ý tưởng chỉ nên so với Bài 03. |
| 6. Mã giả và chạy tay | `s02-05`, `s02-06` | Hàm con có tên và được gọi lại, nhãn bước đủ. Chạy tay đứng ngay sau listing. Hai lệch: (a) ô $\Delta_t$ ở hàng $t$ hiện **trước** vòng tính ra nó; ví dụ $\Delta_0=4/5$ hiện ngay ở fragment *khởi tạo*. (b) Không có hình hiện dần, chỉ có hàng bảng. | **Có** ((a) sai thứ tự bước; (b) thiếu hình). |
| 7. Cài đặt | `s02-07` | Không có mã, đúng quy tắc. Thiếu điểm "không ghi đè $r$ trong một vòng" mà phần duy trì ở `s02-08` dùng tới. | Không lệch thứ tự. |
| 8. Đánh giá | `s02-08`, `s02-09`, `s02-10` | Bất biến và cách giữ: có. Thời gian: có. **Bộ nhớ: thiếu** (Mệnh đề 04.7(a): $16n$ byte cộng $v$). **Tốt nhất, xấu nhất, trung bình: thiếu**, dù ghi chú có số liệu thực (20, 21, 22, 23 vòng tùy $S$). | **Có** (thiếu hai mục bắt buộc). |
| 9. Cải tiến | mạch 3 | Hợp lệ vì cải tiến là mạch riêng. Câu nối "1,3·10¹² phép toán **cho mỗi truy vấn, khi người dùng đang chờ**" có ở bảng mạch nhưng không có trên `s02-10`. | Không lệch; thiếu cầu nối trên trang. |
| 10. Bài tập | `s02-11` | Đúng chỗ. Thuật ngữ mới "tập dịch chuyển (teleport set)" xuất hiện lần đầu trong đề bài tập. | Lệch nhẹ về thuật ngữ. |

Thuật toán chính đi đủ vòng, không có thuật toán phụ trong mạch, đúng yêu cầu.

---

## Góp ý theo trang (thứ tự ưu tiên)

### Ưu tiên 1: các chỗ làm hỏng phần kể lại

**`s02-01`: nối định nghĩa với $S$, với đồ thị và với đáp số.**
1. Thêm dòng $v_S$: "Với tập chủ đề $S$: $v_i=1/|S|$ nếu $i\in S$, bằng 0 nếu không; $S=\{\mathrm B,\mathrm D\}$ cho $v=(0,\tfrac12,0,\tfrac12)$."
2. Ghi đủ đáp số: "$r^*_v=(\tfrac9{35},\tfrac{59}{210},\tfrac{19}{105},\tfrac{59}{210})\approx(0{,}257;0{,}281;0{,}181;0{,}281)$; kiểm hàng B:" rồi mới đến dòng thế số. Sinh viên khi đó hiểu đây là phép **kiểm** một điểm cố định đã cho, không phải phép tính vòng tròn.
3. Chuyển hình lên trang này (xem hình H1 bên dưới). Tô (1) bằng `\tB` và (3) bằng `\tA` cho khớp hai loại mũi tên của hình; quy tắc NT32 cho phép tô vì trang có biểu diễn thứ hai của cùng đại lượng. Như vậy ba thừa số $\tfrac13$, $\tfrac12$, $\tfrac1{10}$ của dòng thế số đọc thẳng được trên mũi tên.
4. Đổi dòng "Trực quan." thành câu về mô hình người lướt: "Người lướt đi theo liên kết với xác suất $\beta$, nhảy về một trang của $S$ với xác suất $1-\beta$."
5. Thêm một dòng hẹn: "$r^*_v$ tồn tại và duy nhất: định lý ở `s02-09`." Dòng này sửa lệch ở bước 4.

*Mật độ:* trang có hình nên trần là 30. Muốn giữ dưới trần, bỏ cụm "với $v$ là một phân phối dịch chuyển" (dòng $v_S$ thay thế) và rút legend còn "(1) theo liên kết · (2) bù nút cụt · (3) về $S$". Cần đo lại sau khi dựng.

**`s02-06`: chạy tay đọc được mà không phải lật lại mạch 1.**
1. Đặt bản nhỏ của hình H1 bên trái bảng. Nhờ trọng số trên cạnh, sinh viên tự tính $z_{\mathrm A}=\tfrac12\cdot r_{\mathrm B}+1\cdot r_{\mathrm C}$.
2. **Sửa cột $\Delta$**: đổi tiêu đề thành "thay đổi so với hàng trên". Các hàng ghi: $t=0$ "—"; $t=1$ "4/5"; $t=2$ "4/25"; $t=3$ "8/125 ≤ τ". Mỗi $\Delta$ khi đó hiện cùng fragment với vòng tính ra nó, đúng thứ tự *một vòng*, *đo thay đổi*, *dừng* của listing. Lợi thêm cho `s02-09`: cận sai số của $r^2$ dùng $\Delta$ nằm ngay trên hàng $r^2$.
3. Fragment 2 ghi thêm "*đo thay đổi:* $\Delta_0=4/5>\tau$, chạy tiếp" để đủ bốn nhãn bước.
4. Thêm fragment 5 (chỉ thêm, không ẩn):
   - hàng "giới hạn $r^*_v$ | 9/35 | 59/210 | 19/105 | —";
   - dòng "B − C = 1/10 ở mọi hàng: B, C nhận cùng phần theo liên kết; B hơn đúng phần dịch chuyển $\tfrac15\cdot\tfrac12$."

   Tôi đã kiểm cả năm hàng: $3/10-1/5=41/150-13/75=71/250-23/125=59/210-19/105=1/10$. Dòng này là câu trả lời trực quan nhất cho "vì sao điểm nghiêng về $S$".

*Mật độ:* hiện 32, nên khi thêm hình phải về 30. Có thể bỏ câu "các $z_i$ khác cũng bằng $\tfrac14$" (hình đã cho đủ dữ liệu) và rút dòng dữ kiện còn "$v$, $\beta=\tfrac45$, $\tau=0{,}1$; không nút cụt: $e=0$".

**`s02-00` (hoặc dòng đầu của `s02-01`): đặt lại ý đồ.** Thêm một câu: "Người dùng quan tâm B, D: PageRank chung xếp A đầu, B = C = D; cần B, D lên trước C mà không lưu một véc-tơ cho mỗi người." Thay cho câu này, có thể bỏ một khóa trong `p.strand-keys` để giữ độ dài.

### Ưu tiên 2: dây nối giữa ý tưởng, toán và thuật toán

**`s02-03`: đưa hệ quả cho thuật toán lên mặt trang.**
- Thêm: "Hệ quả: khởi tạo $r^0=v$ thì mọi vòng là phân phối." Câu này hiện chỉ có trong ghi chú diễn giả.
- Thay ký hiệu $\bar M r$ bằng lời: "(1) cộng (2) chỉ chuyển điểm giữa các trang, không sinh ra hay làm mất điểm."
- Nối câu hỏi với thực tế: "$v=(0,1,0,1)$ là lỗi quên chia cho $|S|$." Nhắc lỗi này ở `s02-07`.

**`s02-04`: thêm nửa còn thiếu của ý tưởng.** Khi hình đã chuyển lên `s02-01`:
- Đặt hai dòng listing cạnh nhau: "Bài 03: $r'_i\leftarrow\beta z_i+((1-\beta)+\beta\delta)/n$" và "Theo chủ đề: $r'_i\leftarrow\beta z_i+\beta\delta/n+(1-\beta)v_i$". Nhờ vậy sinh viên làm được việc "chỉ dòng phải sửa".
- Thêm câu: "Trang của $S$ nhận phần dịch chuyển; trang $S$ trỏ tới nhận phần đi theo liên kết từ $S$."

Trang không còn hình nên trần là 40; hiện 26, đủ chỗ.

**`s02-05`: mở rộng dòng "Nhắc lại".** Ghi rõ mỗi hàm con trả gì: "TỔNG-NÚT-CỤT: tổng $r$ trên nút cụt; MỘT-VÒNG: $z_i=\sum_{j\to i}r_j/d_j$; ĐỘ-THAY-ĐỔI: $\sum_i|r'_i-r_i|$." Thêm khoảng 15 từ, từ 22 lên khoảng 37, vẫn dưới 40. Đóng khung dòng *dịch chuyển* bằng viền kèm nhãn chữ "khác Bài 03", không dùng màu.

**`s02-08`: ghép chứng minh với listing.** Viết lại ý duy trì: "$\beta z_i$, $e$, $(1-\beta)v_i$ đúng là (1), (2), (3) của $F_v$; $F_v$ giữ phân phối (`s02-03`)." Độ dài tương đương câu cũ, giữ dưới trần 50. Sửa cách viết "$\Delta\le\tau>0$" thành "$\Delta\le\tau$ với $\tau>0$".

**`s02-09`: nói vai trò của từng thành phần, không chỉ giá trị.**
- Legend: "(1) hệ số phóng đại: sai số có thể gấp 4 lần bước cuối · (2) đo được, không cần biết $r^*_v$".
- Dòng "Trực quan.": "Hai điểm khởi đầu nhận cùng phần dịch chuyển; chỉ phần $\beta$ đi theo liên kết mang khác biệt, nên khác biệt co còn $\beta$ lần mỗi vòng, với mọi $v$."
- Thêm "(khoảng cách giữa hai phân phối ≤ 2)" ngay sau $2\beta^t$.

### Ưu tiên 3: đánh giá cho đủ

**`s02-10`: bổ sung các mục bắt buộc của bước 8 và cầu nối sang mạch 3.**
- Một dòng so sánh: "Hơn $4n+\ell$ của Bài 03 đúng $n$ phép: phần dịch chuyển riêng từng trang."
- Bộ nhớ: "$16n$ byte cho $r$, $r'$, cộng $v$; Web: $1{,}6\cdot10^{10}$ byte."
- Ba trường hợp: "tốt nhất 1 vòng ($\Delta_0\le\tau$); xấu nhất $K$ vòng; đủ chính xác sau $K_\varepsilon=86$ vòng với mọi $v$, vì $2\beta^t\le\varepsilon$; thực tế bốn trang, $\tau=10^{-8}$: 20–23 vòng tùy $S$."
- Kết luận nối sang mạch 3: "1,3·10¹² phép toán cho **mỗi** $v$ mới, khi người dùng đang chờ."

*Mật độ:* hiện 36, thêm các ý trên sẽ vượt 40. Chuyển cặp số "8 vòng, 21 vòng" từ `s02-07` sang đây (nó thuộc phần đánh giá) và rút dòng "Mô hình" còn "đếm phép toán số thực mỗi vòng". Nếu vẫn vượt, gộp hai hàng *phần bù* và *đo thay đổi* của bảng.

**`s02-07`: hai điểm cần lưu ý có hậu quả cụ thể.** Bỏ ý về số vòng (đã chuyển sang `s02-10`) và thêm:
- "Một vòng ghi vào $r'$, không ghi đè $r$." Phần duy trì ở `s02-08` dựa vào điều này.
- "$v$ phải có tổng 1: quên chia cho $|S|$ làm tổng điểm thành 2 (`s02-02`)."
- Viết rõ hậu quả của ý đang có: "$v$ thiếu một trang thì vòng lặp dừng giữa chừng vì lỗi khóa."
- Thêm phép tự kiểm: "kiểm tổng $r=1$ sau mỗi vòng."

**`s02-11`.** Thay "tập dịch chuyển (teleport set)" bằng "tập chủ đề $S=\{\mathrm A\}$" để không ra mắt thuật ngữ mới trong đề bài. Nếu cần giữ thuật ngữ thì đưa nó lên `s02-01` cạnh $v_S$. Có thể thêm một câu dự đoán: "A tăng hay giảm so với $9/28$ của PageRank chung?"

---

## Hình đề xuất

**H1: "Đồ thị bốn trang có mũi tên dịch chuyển" (`do-thi-bon-trang-dich-chuyen-slide.svg`).** Hình mới thay chỗ `hai-nhanh-di-chuyen-slide.svg`. Dùng ở `s02-01` (cỡ lớn) và `s02-06` (cỡ nhỏ).
- Bốn đỉnh A, B, C, D theo bố cục của `hinh-5-15-slide.svg`. B, D viền đôi, nhãn "tập S".
- Cạnh nét liền (`term-b` trên `s02-01`, chỉ đen trên `s02-06`), mỗi cạnh ghi phần chia: A→B, C, D "1/3"; B→A, D "1/2"; C→A "1"; D→B, C "1/2". Chú thích chung: "nhánh β: theo liên kết".
- Một ô nét đứt nhãn "nhảy: 1 − β = 1/5" với hai mũi tên nét đứt (`term-a` trên `s02-01`) tới B và D, mỗi mũi tên ghi "1/10". Không có mũi tên tới A, C. Chú thích: "nhánh 1 − β: về S".
- Câu khẳng định trên mặt trang: "A, C chỉ nhận theo liên kết; B, D nhận thêm 1/10 mỗi vòng."

Hai loại mũi tên phân biệt bằng nét, không chỉ bằng màu. Hình này thay hình hai nhánh trừu tượng bằng chính đồ thị của ví dụ, nên dòng thế số ở `s02-01` và phép chia điểm ở `s02-06` đọc thẳng được từ mũi tên.

**H2 (tùy chọn, `s02-09`): dùng lại `note-pr-chu-de-cac-vong.svg` từ ghi chú §2.2.** Ba đường điểm A, B = D, C qua vòng 0–4, tiến về ba đường giới hạn nét đứt 0,257, 0,281, 0,181. Thêm một nhãn ở vòng 2: "sai số 0,046, cận 0,64". Hình cho thấy "co dần về một điểm" mà định lý phát biểu. Nếu dùng, trang thành trang có hình, trần 30: đổi dòng "Định lý" thành một câu ngắn ("Với mọi $v$: $r^*_v$ duy nhất, sai số ≤ $2\beta^t$") và giữ legend như góp ý ở trên. Nếu không giữ được trần 30 thì bỏ H2. H1 là bắt buộc.

---

## Ngân sách trang

Không đề xuất thêm trang. Mạch 2 giữ 12 trang và toàn bài giữ 71/72. Mọi góp ý là sửa trong trang. Phần chữ thêm vào được bù bằng các phần cắt đã nêu từng chỗ:
- chuyển hình hai nhánh từ `s02-04` sang `s02-01` (dưới dạng H1);
- chuyển "8 vòng, 21 vòng" từ `s02-07` sang `s02-10`;
- bỏ câu "các $z_i$ khác cũng bằng $\tfrac14$" ở `s02-06`;
- rút legend ở `s02-01` và dòng "Mô hình" ở `s02-10`.

Sau khi dựng, cần đo lại số đếm của `s02-01`, `s02-06`, `s02-10`, vì ba trang này sát trần.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
