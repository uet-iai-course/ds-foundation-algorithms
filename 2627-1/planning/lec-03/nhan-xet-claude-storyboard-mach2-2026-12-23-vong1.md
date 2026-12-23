# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `a5b51ce` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Xếp hạng trang: phép lặp lũy thừa", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Mạch 2: "Xếp hạng trang: phép lặp lũy thừa" (Bài 03)

## Kể lại như sinh viên

Phần này chỉ dùng mục "Mặt trang" và mô tả hình dự kiến. Ghi chú diễn giả và ghi chú bài giảng không được dùng.

### 1. Ý đồ của phần

Mạch này tìm một bộ điểm cho các trang sao cho làm thêm một vòng chia điểm thì điểm không đổi nữa. Cách làm là bắt đầu từ điểm đều, rồi chia điểm hết vòng này sang vòng khác cho tới khi điểm thôi đổi (`s02-00`, `s02-04`). Mạch đi theo thứ tự: viết một vòng chia điểm thành phép nhân với ma trận liên kết, lặp phép nhân đó, chạy tay trên bốn trang, chứng minh thuật toán đúng và đếm chi phí. Cuối mạch là ba đồ thị làm phép lặp hỏng.

Hai chỗ trên mặt trang chưa đủ để kể lại ý đồ:

- **Vì sao một vòng chưa đủ.** Mạch 1 đã cho thấy điểm còn đổi: một vòng cho A điểm $3/8$, vòng thứ hai cho $5/16$. Chuyện này không được nhắc trên trang nào của mạch 2. Từ `s02-00` đến `s02-04`, câu "phải lặp vì điểm còn đổi" không rút ra được từ trang chiếu.
- **Câu hỏi của mạch không xuất hiện trên trang nào.** Câu hỏi đó là "lặp vòng chia điểm có cho một phân phối không đổi không?" (ghi ở `storyboard-chung.md`). Sinh viên chỉ thấy câu hỏi phụ về tổng điểm ở `s02-10`. Vì vậy "phần này trả lời câu hỏi gì" không rút ra được từ trang chiếu (`s02-00`, `s02-04`).

### 2. Phương pháp và thuật toán

**(a) Giải hệ bằng khử Gauss.** Phương pháp này chỉ được nhắc để so sánh, ở `s02-04`.

- **Ý tưởng:** giải trực tiếp hệ "điểm bằng điểm sau một vòng".
- **Vì sao bị loại:** với một tỷ trang thì cần cỡ $10^{27}$ phép toán.
- **Không rút ra được từ trang chiếu (`s02-04`):**
  - $10^{27}$ đến từ đâu, tức là $n^3$ với $n=10^9$;
  - một vòng lặp tốn bao nhiêu để đặt cạnh $10^{27}$. Con số $1{,}2\cdot10^{10}$ phép toán một vòng mãi đến `s02-09` mới có, lúc đó không còn đặt cạnh $10^{27}$ nữa.

**(b) Phép lặp lũy thừa: LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI** (`s02-04` đến `s02-06`)

- **Ý tưởng trong một câu:** chia điểm hết vòng này đến vòng khác, bắt đầu từ điểm đều, và dừng khi tổng các thay đổi đủ nhỏ.
- **Kể bằng lời từng bước** (kể được từ listing `s02-05`):
  1. Cho mọi trang cùng điểm $1/n$.
  2. Mỗi vòng, MỘT-VÒNG mở một bảng điểm mới toàn số 0. Với mỗi trang có liên kết ra, nó chia điểm cũ của trang đều cho các trang đích và cộng phần đó vào bảng mới.
  3. ĐỘ-THAY-ĐỔI cộng các chênh lệch (lấy giá trị tuyệt đối) giữa bảng cũ và bảng mới.
  4. Thay bảng cũ bằng bảng mới. Nếu thay đổi không quá ngưỡng thì trả về kết quả và số vòng đã chạy.
  5. Nếu chạy hết $K$ vòng mà chưa dừng thì vẫn trả về kết quả.
- **Vì sao giải được vấn đề.** Trang chỉ nêu đúng một lý do: khử Gauss quá đắt. Còn câu "nếu điểm thôi đổi thì đó chính là điểm cố định" thì phải đến `s02-08` mới có, ở dạng mệnh đề, sau listing và chạy tay. Ở bước ý tưởng (`s02-04`), lý do lặp thì tới được điểm cần tìm không rút ra được từ trang chiếu.
- **Người lướt ngẫu nhiên.** `s02-04` giao việc "giải thích vì sao $r^t$ là phân phối vị trí người lướt sau $t$ bước". Nhưng mặt trang chỉ có câu "chọn đều một liên kết ra" và một công thức. Bước lập luận "xác suất đứng ở $j$ nhân $1/d_j$ bằng xác suất đi qua cạnh $j\to i$" không rút ra được từ trang chiếu (`s02-04`). Hình người lướt cũng không ghi số trên cạnh.
- **Tên "lũy thừa".** Vì sao gọi là lũy thừa thì không rút ra được từ trang chiếu (`s02-04`). Dạng $r=M_0^su$ chỉ xuất hiện ở `s02-08`.
- **Chạy tay (`s02-06`).**
  - Sinh viên theo được ba vòng đầu.
  - Có ba chỗ không rút ra được từ trang chiếu:
    - vì sao B, C, D luôn bằng nhau, nên bảng được phép gộp ba cột thành một (lý do nằm ở bài tập `s02-12`, sáu trang sau);
    - từ vòng 3 nhảy tới "dừng sau 9 vòng, $r^9_{\mathrm A}=683/2048$" (sinh viên đoán được $\Delta$ giảm một nửa mỗi vòng, nhưng không tính ra được $683/2048$);
    - dãy tiến tới $(1/3,2/9,2/9,2/9)$ có thật là điểm cố định không (trang không kiểm).
  - Ngoài ra, chạy tay dùng công thức theo **hàng** ($r'_{\mathrm A}=\tfrac12r_{\mathrm B}+r_{\mathrm C}$). MỘT-VÒNG thì duyệt theo **nguồn**: mỗi trang gửi phần của nó đi. Sinh viên không thấy dòng 3 của MỘT-VÒNG chạy thế nào.
- **Khác phương pháp trước.** So với mạch 1, ở đây lặp lại nhiều vòng và có điều kiện dừng. So với khử Gauss, ở đây không giải hệ mà chỉ nhân lặp. Ý này kể được, nhưng thiếu con số chi phí đặt cạnh nhau như đã nói ở (a).

### 3. Các công thức chính

| Công thức | Kể lại từ mặt trang và hình | Chỗ hổng |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (`s02-01`) | Cột $j$ là cách trang $j$ chia điểm. Mỗi ô khác 0 trong cột là phần đi qua một cạnh. Hình cột A ghi "1/3" ở ba ô. | Đủ. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (`s02-02`) | Điểm mới của $i$ là tổng các phần nhận từ các nguồn trỏ tới $i$. Có số kiểm: hàng A cho $3/8$. | Đủ. |
| (c) "$M_0r$ là phân phối khi mọi $d_j>0$" (`s02-02`) | Đọc được phát biểu. | Vì sao một cột toàn 0 làm mất điểm thì không rút ra được từ trang chiếu (`s02-02`), vì trang không có chứng minh. Đây lại đúng là kiến thức cần để trả lời câu hỏi ở `s02-10`. |
| $r^{t+1}=M_0r^t$, $r^0=u$ (`s02-04`) | Mỗi vòng nhân thêm một lần với $M_0$, xuất phát từ điểm đều. | Ý nghĩa xác suất: xem mục 2(b). |
| $r^*=M_0r^*$ (`s02-04`) | Đó là bộ điểm mà một vòng giữ nguyên. | Không có ví dụ số cho $r^*$ trên bốn trang ở `s02-04`, nên sinh viên chưa biết đích cần tới trước khi chạy. |
| $\Delta_t=\lVert r^{t+1}-r^t\rVert_1$ (`s02-04`) | Sau listing thì đọc được: tổng các chênh lệch tuyệt đối. | Ở `s02-04`, ký hiệu $\lVert\cdot\rVert_1$ chưa được đọc thành lời. Ngưỡng $\tau$ để làm gì thì có nói. Còn $K$ để làm gì (chặn khi không hội tụ) thì không rút ra được từ trang chiếu (`s02-04`, `s02-05`). |
| Bất biến $r'_i=\sum_{(j\to i)\in E'}r_j/d_j$ (`s02-08`) | Sau mỗi cạnh đã xét, điểm mới của $i$ bằng tổng các phần đã nhận qua những cạnh đó. Bảng khởi tạo, duy trì, kết thúc đọc được. | Đủ. |
| $2n+m$ phép toán, $16n$ byte (`s02-09`) | Mỗi trang tốn hai phép (đặt 0 và đo thay đổi), mỗi cạnh tốn một phép. Bộ nhớ là hai véc-tơ. | Số $m=10^{10}$ không có trên `s02-09`, nên $1{,}2\cdot10^{10}$ không tự kiểm được. Tổng chi phí bằng chi phí một vòng nhân với số vòng, và số vòng là bao nhiêu thì không rút ra được từ trang chiếu (`s02-09`). |
| $\Delta_t=2^{-(t+2)}$ (`s02-06`) | Đoán được từ $1/4, 1/8, 1/16$. | Cột tiêu đề ghi $\Delta_{t-1}$, còn dòng cuối dùng $\Delta_t$ với "lần đầu ở $t=8$, trả sau 9 vòng". Hai cách đánh chỉ số làm sinh viên dễ lệch một vòng. |

**Tóm lại, những chỗ cần sửa trước:**

- `s02-04`: lý do phải lặp; vì sao lặp tới được điểm cố định; ví dụ $r^*$; cơ sở của người lướt; tên "lũy thừa".
- `s02-02`: chứng minh (c).
- `s02-06`: chạy tay chưa đi theo MỘT-VÒNG; vì sao B = C = D; $683/2048$.
- `s02-09`: số vòng.
- `s02-00`, `s02-04`: câu hỏi của mạch.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-12`) | Đúng quy định: ứng dụng chỉ nêu ở mạch 1. Có một chỗ **lệch** ở `s02-07`: hàng "NetworkX báo lỗi sau `max_iter`" nhắc lại một hệ thống đã có trong bảng ứng dụng, và nói về hệ thống đó chứ không phải về cài đặt thuật toán của bài. |
| Tính chất, có chứng minh nếu có | `s02-01` … `s02-03` | **Lệch 1:** Mệnh đề 03.4 có chứng minh ngắn trong ghi chú (đổi thứ tự hai tổng), nhưng `s02-02` chỉ nêu phát biểu. **Lệch 2:** sự tồn tại của điểm cố định trên bốn trang, $r^*=(1/3,2/9,2/9,2/9)$, ghi chú có kiểm, nhưng không trang nào kiểm. Ở `s02-06` nó chỉ hiện ra như "dãy tiến tới". **Chưa liền mạch:** `s02-03` định nghĩa nút cụt và bẫy, nhưng hệ quả đến `s02-10` mới có, cách bảy trang. Chỗ đặt vẫn đúng bước, nên giữ chỗ và thêm một dòng nối (xem góp ý). |
| Ý tưởng | `s02-04` | Đúng chỗ. Thiếu câu nối "điểm thôi đổi nghĩa là đã tới điểm cố định". Thiếu con số chi phí một vòng để so với Gauss. |
| Mã giả đủ bước, hàm con có tên | `s02-05` | Đạt: ba thủ tục có tên, được gọi lại, có nhãn bước. Một điểm nhỏ: $n$ dùng ở dòng 1 nhưng không có trong đầu vào; nên ghi "$n$ = số trang của $G$". |
| Chạy tay ngay sau mã giả, hiện dần | `s02-06` | Đúng chỗ và có fragment. **Lệch:** chạy tay không lần theo mã giả. MỘT-VÒNG duyệt theo nguồn, chạy tay lại dùng công thức theo hàng. Thiếu bước *dừng* ở từng vòng (so $\Delta$ với $\tau$). Từ vòng 3 nhảy tới vòng 9 mà không có cầu nối. |
| Cài đặt (lưu ý, không mã) | `s02-07` | Đạt quy tắc không đặt mã. Hàng NetworkX nên thay (xem trên). |
| Đánh giá: bất biến | `s02-08` | Đạt. |
| Đánh giá: thời gian, bộ nhớ | `s02-09` | Chỉ có chi phí một vòng. **Lệch:** thiếu tổng thời gian (bằng chi phí một vòng nhân số vòng). |
| Đánh giá: tốt nhất, xấu nhất, trung bình | không có | **Lệch:** không trang nào nêu. Tốt nhất là 1 vòng, khi $M_0u=u$. Xấu nhất là $K$ vòng mà không dừng (đồ thị đường ba trang). Trường hợp trung bình: số vòng phụ thuộc đồ thị, và cận cho số vòng để sang mạch 3. |
| Giới hạn, dẫn sang cải tiến | `s02-10`, `s02-11` | Đúng chỗ. Thiếu nối về đầu ra của thuật toán: trên mỗi đồ thị, LẶP-LŨY-THỪA trả về gì. |
| Cải tiến | mạch 3 | Đúng chỗ. Mạch 2 không có thuật toán phụ. |
| Bài tập cuối mạch | `s02-12` | Đạt. Nên được báo trước từ `s02-06`. |

---

## Góp ý theo trang

Xếp theo mức ưu tiên: những chỗ giúp sinh viên tự kể lại được thuật toán đứng trước.

### `lec03-s02-04`: đặt đích trước khi lặp
Trang đang ở trần 30.

- **Hình `nguoi-luot-slide.svg`**, thêm ba thứ:
  - một nhóm cột thứ ba "vòng 2", với cột A cao $5/16$ và nhãn "còn đổi". Như vậy lý do phải lặp được nói bằng hình, không tốn chữ;
  - trên ba cạnh ra của A, nhãn "1/12" (bằng 1/4 × 1/3), để thấy xác suất người lướt đi qua cạnh chính là phần điểm của mạch 1;
  - một đường đứt ở các mức $1/3$ và $2/9$, nhãn "r*".
- **Mặt trang viết lại** (xấp xỉ 30 từ):
  - "Người lướt ngẫu nhiên (random surfer) chọn đều một liên kết ra: $r^{t+1}=M_0r^t$, nên $r^t=M_0^tu$ (lũy thừa của $M_0$)."
  - "Cần điểm cố định (fixed point): phân phối $r^*=M_0r^*$. Bốn trang: $r^*=(\tfrac13,\tfrac29,\tfrac29,\tfrac29)$; hàng A: $\tfrac12\cdot\tfrac29+\tfrac29=\tfrac13$."
  - "Khử Gauss, $n=10^9$: cỡ $n^3=10^{27}$ phép toán; một vòng chỉ cỡ $10^{10}$."
  - "Lặp tới khi $\Delta_t\le\tau$; $\Delta_t=0$ thì $r^t$ đã là $r^*$."
- **Câu hỏi của mạch.** Đặt câu "Lặp có tới một phân phối không đổi không?" vào `p.strand-lead` của `s02-00`. Lead hiện có 21 âm tiết; nếu câu hỏi làm vượt trần 25 thì đặt nó thành câu đầu của ghi chú diễn giả `s02-04`, và để hình "còn đổi" nói thay trên mặt trang.

### `lec03-s02-06`: chạy tay theo đúng MỘT-VÒNG
Trang ▶.

- **Đổi dòng dữ kiện thành phần gửi đi.** Thay dòng "Từ hàng của $M_0$…" (bốn công thức, khá nặng chữ) bằng một cột "phần gửi $r_j/d_j$ (A, B, C, D)" ứng với dòng 3 của MỘT-VÒNG:
  - vòng $t=0\to1$: $1/12$, $1/8$, $1/4$, $1/8$;
  - vòng $1\to2$: $1/8$, $5/48$, $5/24$, $5/48$;
  - vòng $2\to3$: $5/48$, $11/96$, $11/48$, $11/96$.

  Các ô điểm giữ nguyên, vì chúng vốn là tổng của đúng các phần gửi này. Chẳng hạn ở vòng đầu, A nhận $1/8$ từ B và $1/4$ từ C, được $3/8$. Fragment của mỗi vòng hiện cột phần gửi trước, rồi đến ô điểm. Như vậy trên mỗi hàng nhãn *chia điểm* ứng với dòng 2–3 của MỘT-VÒNG.
- **Thêm cột "dừng?"** với "$1/4>\tau$: tiếp", "$1/8>\tau$: tiếp", "$1/16>\tau$: tiếp", ứng với dòng 6 của LẶP-LŨY-THỪA.
- **Thống nhất cách đánh chỉ số.**
  - Tiêu đề cột: "$\Delta$ của vòng vừa chạy".
  - Dòng cuối: "vòng thứ 9: $\Delta=2^{-10}=1/1024\le10^{-3}$, trả $(r^9,9)$, $r^9_{\mathrm A}=683/2048$".
- **Cầu nối cho $683/2048$**, đặt ở lớp 3 của hình: độ lệch của A so với $1/3$ là $-1/12$, rồi $+1/24$, $-1/48$, $+1/96$, tức mỗi vòng nhân với $-\tfrac12$. Vẽ thành mũi tên lên xuống quanh đường đứt $1/3$, nhãn "lệch × (−1/2)". Sinh viên tự suy ra $a_9=\tfrac13+\tfrac1{12\cdot512}=683/2048$. Nhãn này cũng được dùng lại ở `s02-11`.
- **Báo trước bài tập.** Thêm một dòng nhỏ: "B, C, D bằng nhau mọi vòng: Bài tập 03.1". Nếu vượt trần 30, bỏ "(*khởi tạo*)" và rút gọn dòng cuối. Bảng điểm giữ nguyên.

### `lec03-s02-02`: thêm chứng minh của (c)
Trang đang ở trần 40.

- **Thêm một công thức hiển thị** (công thức hiển thị không tính vào số đếm): $\sum_i(M_0r)_i=\sum_j r_j\cdot(\text{tổng cột }j)=\sum_j r_j=1$, kèm nhãn "(dùng b)".
- **Bù số đếm:** rút gọn (b) thành "$M_0\ge0$; tổng cột $j$: 1 nếu $d_j>0$, 0 nếu $d_j=0$".
- **Lợi ích:** đến `s02-10`, sinh viên dùng đúng đẳng thức này cho cột C, tổng bằng 0, và ra $3/4$. Câu hỏi của mạch trở thành bài áp dụng một tính chất đã chứng minh, không còn là đoán.

### `lec03-s02-03`: nối định nghĩa với listing
Đổi việc của sinh viên thành câu hỏi: "Dòng 2 của MỘT-VÒNG sẽ bỏ qua trang nào của biến thể C cụt? Tổng ở `s02-02` mất số hạng nào?" Không thêm chữ lên mặt trang. Hình `nut-cut-bay-slide.svg` đã có "cột 0".

### `lec03-s02-09`: thêm số vòng và các trường hợp
- **Bỏ dòng "Bốn trang: $2\cdot4+8=16$".** Đó là đáp án của chính việc giao cho sinh viên.
- **Thêm hai hàng cho bảng:**
  - "Cả thuật toán | số vòng | $(2n+m)\cdot$ số vòng; bốn trang: $9\cdot16=144$";
  - "Số vòng | tốt nhất 1 ($M_0u=u$); xấu nhất $K$, không dừng (`s02-11`); chưa có cận chung (mạch 3)".
- **Ghi rõ $m=10^{10}$** trong dòng một tỷ trang.

### `lec03-s02-11`: nối giới hạn về đầu ra của thuật toán
- **Thêm cột "LẶP-LŨY-THỪA trả"** cho ba đồ thị:
  - C cụt: "dừng, $r$ gần 0";
  - bẫy C: "dừng, $r\approx(0,0,1,0)$";
  - đường ba trang: "không dừng, trả $(r,K)$".
- **Thông điệp cần rút ra:** điều kiện $\Delta\le\tau$ vẫn được thỏa ở hai trên ba đồ thị, nhưng kết quả trả về vô nghĩa. Ngắt quãng tốt nhất trước mạch 3 là đây.
- **Ở hình kết quả,** ghi "lệch × (−1)" cho đồ thị đường ba trang, đặt cạnh "lệch × (−1/2)" của bốn trang (`s02-06`). Độ lệch $(1/12,-1/6,1/12)$ đổi dấu mỗi vòng mà không nhỏ đi.
- **Giữ số đếm:** bỏ chữ "Hiện tượng" và đưa ý của cột đó vào tiêu đề từng hàng.

### `lec03-s02-07`: thay hàng NetworkX
Thay bằng hàng: "$\tau$, $K$ | thuật toán để ngỏ cách chọn; với `Fraction`, $\tau=1/1000$, $K=100$: A bằng $683/2048$ sau 9 vòng". Hàng này lấy từ ghi chú §2.3 và nối thẳng về con số của `s02-06`.

Ở hàng `r_moi`, ghi các số trung gian: "D $5/24$; C, B $3/16$; A $9/32$; tổng $83/96$". Có các số này, sinh viên tự kiểm được thay vì phải tin con số $83/96$.

### `lec03-s02-01`: một chi tiết hình
Dưới ma trận, thêm hàng "tổng cột: 1 1 1 1". Trong `cot-a-slide.svg`, tô nét đứt hàng A với nhãn "nguồn: B, C". Hình khi đó minh họa cả hai câu "cột là cách chia" và "hàng là các nguồn", đồng thời chuẩn bị cho số kiểm hàng A ở `s02-02`.

### `lec03-s02-05`, `lec03-s02-08`
- `s02-05`: thêm "$n$ = số trang" vào dòng Đầu vào, và ghi "($K$: chặn khi không dừng)".
- `s02-08`: giữ nguyên.

---

## Ngân sách trang

Báo cáo **không đề xuất thêm trang**. Mọi thay đổi nằm trong 13 trang hiện có: thay chữ, thêm công thức hiển thị (không tính vào số đếm), thêm nhãn hình. Mạch giữ 13 trang, phần giảng giữ 70 trên trần 72.

Riêng `s02-04` và `s02-06`, người dựng deck phải đo lại bằng `deck_lint.py`:

- `s02-04` có hướng lùi: chuyển câu so sánh chi phí với Gauss sang `s02-09`, nơi đã có bảng chi phí. Câu này được ưu tiên giữ.
- `s02-06` có hướng lùi: bỏ hình nhỏ, như storyboard đã dự liệu. Khi đó nhãn "lệch × (−1/2)" chuyển thành một dòng chữ.

---

## Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" dưới 9 vì mục Kể lại có nhiều chỗ không rút ra được từ trang chiếu (`s02-00`, `s02-04`, `s02-06`). "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa làm được đầy đủ (`s02-02`, `s02-04`, `s02-09`).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
