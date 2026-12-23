# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chia dải khi véc-tơ không vừa bộ nhớ", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chia dải khi véc-tơ không vừa bộ nhớ", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong mạch 5 trong `storyboard-mach.md`, phần chung và §4–§5 của ghi chú, và kiểm lại các con số của ví dụ 4×4. Báo cáo đầy đủ ở dưới.

---

# Rà soát storyboard Mạch 5 — Chia dải khi véc-tơ không vừa bộ nhớ (Bài 02)

## A. Kể lại như sinh viên

*(Chỉ dựa vào "Mặt trang" và hình dự kiến của `s05-00` … `s05-04`.)*

### 1. Ý đồ của mạch

Ở nhân theo hàng, mỗi tác vụ Map phải giữ cả véc-tơ $v$ trong bộ nhớ. Khi $v$ chiếm 8 TB mà máy chỉ có 64 GB thì cách đó không chạy được. Mạch này cắt các cột của $A$ thành $\beta$ dải dọc và cắt $v$ thành $\beta$ đoạn tương ứng, để mỗi tác vụ chỉ cần giữ một đoạn. Mạch đi theo thứ tự: giới hạn bộ nhớ, ý tưởng chia dải, mã giả, chạy tay trên ma trận 4×4 với hai dải, rồi chi phí khi đổi $\beta$.

Những chỗ trang chiếu chưa cho đủ để kể lại:
- **Vì sao $v$ chiếm 8 TB:** không rút ra được từ trang chiếu (`s05-01`). Trang không ghi $N=10^{12}$ và cũng không ghi mỗi thành phần chiếm 8 byte.
- **Vì sao tác vụ của dải $\delta$ chỉ cần $v^{(\delta)}$:** không rút ra được từ trang chiếu (`s05-01`). Trang chỉ khẳng định điều này. Lý do là bản ghi ở cột $j$ chỉ nhân với $v_j$, nhưng câu đó không có trên trang. Lãng phí của mạch 4 cũng không được chỉ ra: tác vụ của $A_{11}$ đọc $v_3$ và $v_4$ mà không dùng.
- **Con số 125:** sinh viên phải tự nhẩm 8 TB/64 GB. Trang không có phép tính này.

### 2. Thuật toán NHÂN-THEO-DẢI (kèm CHIA-DẢI)

- **Ý tưởng trong một câu:** chia cột của $A$ thành dải và chia $v$ thành đoạn cùng chỗ cắt, để mỗi tác vụ Map chỉ đọc đoạn $v$ của dải mình.
- **Kể từng bước:**
  1. Xếp mỗi bản ghi vào dải ứng với cột của nó. Theo hình, cột 1–2 thuộc dải 1 và cột 3–4 thuộc dải 2. Đồng thời cắt $v$ thành các đoạn tương ứng.
  2. Chia mỗi dải thành $m_\delta$ phần.
  3. Mỗi phần chạy Map có Combine, nhưng chỉ đọc đoạn $v$ của dải mình.
  4. Phân phối, nhóm và chạy Reduce như nhân theo hàng, rồi điền hàng vắng.
- **Vì sao giải được vấn đề:** mỗi tác vụ chỉ giữ $N/\beta$ thành phần. Khi $\beta\ge125$ thì đoạn đó vừa 64 GB.
- **Khác nhân theo hàng ở đâu:** chỉ khác ở chỗ đọc đoạn $v$ thay cho cả $v$. Tuy vậy, trang không nói rõ rằng khóa, hàm Map và hàm Reduce giữ nguyên.

Những chỗ trang chiếu chưa cho đủ để kể lại:
- **Map phát ra những cặp nào trong ví dụ, Reduce cộng gì, kết quả $y$ bằng bao nhiêu:** không rút ra được từ trang chiếu (`s05-03`). Phần chạy tay dừng ở dòng "mỗi tác vụ: 4 bản ghi, 2 thành phần $v$". Không có cặp nào, không có $L_i$, không có $y=(9,8,9,11)$.
- **Vì sao kết quả vẫn đúng:** không rút ra được từ trang chiếu (`s05-02`, `s05-03`). Ý cần có là: hàng $i$ nhận tổng bộ phận từ cả hai dải, rồi Reduce cộng lại. Mạch không có dòng tính đúng nào.
- **Ký hiệu $\{A_{11},A_{21}\}$ ở `s05-03`:** có thể đọc thành "một phần gồm hai khối" chứ không phải "dải 1 gồm hai phần là $A_{11}$ và $A_{21}$". Ma trận $A$ (các số) cũng không có trên trang chạy tay.

### 3. Các công thức chính

- **$\lceil j\beta/N\rceil=\delta$ (`s05-01`, `s05-02`):** chỉ đoán được nghĩa "cột $j$ thuộc dải số mấy" nhờ hình hai dải. Trang không thay số, ví dụ $N=4$, $\beta=2$, $j=3$ cho $\lceil 1{,}5\rceil=2$.
- **$I=n+mN/\beta$ (`s05-04`):**
  - Phần (1) có chú giải "mỗi tác vụ đọc đoạn $N/\beta$". Sinh viên kể được: mỗi tác vụ đọc thêm một đoạn $v$, nên $m$ tác vụ đọc $m$ đoạn.
  - $n$ không có chú giải trên trang. Sinh viên phải nhớ "bản ghi của $A$" từ mạch 4.
  - Trang không đặt công thức cạnh $I=n+mN$ của mạch 4, nên ý "chỉ $N$ đổi thành $N/\beta$" không hiện ra.
- **Cột "$H$ có Combine" = 8, 8, 16 (`s05-04`):** không rút ra được từ trang chiếu. Ba điều còn thiếu:
  - trang không nhắc cách đếm $H$ khi có Combine (mỗi phần gửi một cặp cho mỗi hàng nó chạm);
  - trang không nói với $\beta=1$ và $\beta=4$ các phần được chia ra sao (bốn khối 2×2 hay bốn cột);
  - vì vậy câu "Combine gộp ít hơn" không giải thích được, trong khi từ $\beta=1$ sang $\beta=2$ thì $H$ không đổi.
- **$\beta\ge125$:** trang có kết luận nhưng không có phép tính $8N/\beta$ byte ≤ 64 GB.

**Tóm lại:** sinh viên kể được khung ý tưởng và các bước của mã giả. Họ chưa kể được nguyên nhân của lãng phí, đầu ra của ví dụ, lý do kết quả vẫn đúng, và lý do $H$ có các giá trị 8, 8, 16. Những chỗ này cần sửa trước.

---

## B. Kiểm trình tự NT-DSFA-14 (vòng rút gọn của cải tiến)

| Bước theo NT-DSFA-14 | Trong mạch 5 | Lệch |
|---|---|---|
| Lặp lại từ ý tưởng, mở bằng giới hạn có số | `s05-01`: 8 TB và 64 GB | Có giới hạn. Thiếu nguồn gốc 8 TB và thiếu quan sát dẫn tới ý tưởng (tác vụ đọc phần $v$ không dùng). |
| Ý tưởng | `s05-01` | Đạt về vị trí. Hình đã vẽ sẵn ví dụ hai dải, trong khi mạch 2 tránh lộ ví dụ trước trang chạy tay. Ở đây chấp nhận được vì ma trận 4×4 đã chạy ở mạch 4, nhưng hình nên nhấn vào lãng phí (xem C). |
| Mã giả đủ bước, hàm con có tên, gọi lại | `s05-02` | **Lệch.** Bước 2 viết "chia mỗi $X^{(\delta)}$ thành $m_\delta$ phần" thay vì gọi CHIA-ĐẦU-VÀO, dù ghi chú (TT 02.31) gọi đúng tên này. Bước 4 viết "phân phối và nhóm, chạy Reduce" thay vì gọi PHÂN-PHỐI-VÀ-NHÓM và CHẠY-REDUCE. Thủ tục không có dòng trả $y$. Phần "Đầu vào" thiếu $\sum_\delta m_\delta=m$, trong khi `s05-04` dùng $m$. |
| Chạy tay ngay sau mã giả, số liệu và hình hiện dần | `s05-03` | **Lệch hai chỗ.** (1) Chỉ chạy ba trên bốn bước của listing: không có *phân phối và nhóm*, *chạy Reduce*, *điền hàng vắng*, và không có đầu ra $y$. (2) Trang không có hình, nên không có hình hiện dần. |
| Cài đặt (với cải tiến: không bắt buộc) | không có | Chấp nhận được. Điểm cài đặt của ghi chú (tính chỉ số dải bằng `(j·β+N−1)//N`) nên vào ghi chú diễn giả `s05-02`. |
| Đánh giá: độ phức tạp | `s05-04` | Đạt về vị trí. Cột $H$ chưa có cơ sở trên mặt trang. Trang không có quy tắc chọn $\beta$, trong khi đó là mục tiêu ở lead `s05-00`. |
| Tính đúng (khuyến nghị dù là vòng rút gọn) | không có | Lý do của ghi chú ("chỉ bước chạy Map đổi; $v_j$ nằm trong đoạn của dải chứa nó") có thể viết thành một dòng. |
| Bài tập cuối mạch | bỏ, chuyển Bài tập 02.3 sang `s08-06` | **Lệch, và lý do chưa đứng vững.** Storyboard nói `s05-04` "đã chứa phép tính" của 02.3. Thực ra 02.3 hỏi $C$ khi **không** Combine ($H=n$, $C=2n+mN/\beta$, kiểm tra lại cho 40), mà `s05-04` không có cả $H$ không Combine lẫn $C$. |
| Ứng dụng chỉ nêu ở mạch 1 | không nhắc lại | Đạt. |

---

## C. Đề xuất theo trang (giữ 5 trang, không thêm trang)

### `lec02-s05-00` — trang tiêu đề
Giữ nguyên. Lead "chọn được số dải" là đúng hướng, nhưng hiện chưa trang nào cho quy tắc chọn. Quy tắc đó được bổ sung ở `s05-04` bên dưới.

### `lec02-s05-01` — Chia $A$ và $v$ thành dải

**Vấn đề:**
- Thiếu nguồn gốc 8 TB và phép tính 125.
- Thiếu quan sát gốc của ý tưởng.
- Dòng $\lceil j\beta/N\rceil=\delta$ trùng với listing `s05-02` và chiếm chỗ của một trang đang ở sát trần 30.

**Mặt trang đề xuất (ước ≈ 30, vẫn trong trần):**
- "Nhân theo hàng: mỗi tác vụ Map giữ cả $v$; $N=10^{12}$, 8 byte mỗi thành phần: 8 TB, bộ nhớ 64 GB."
- "Bản ghi ở cột $j$ chỉ nhân với $v_j$: tác vụ của $A_{11}$ chỉ dùng $v_1, v_2$."
- "Tác vụ của dải $\delta$ chỉ đọc đoạn $v^{(\delta)}$ gồm $N/\beta$ thành phần; 8 TB$/\beta\le$ 64 GB khi $\beta\ge125$."
- Bỏ dòng $\lceil j\beta/N\rceil$, vì listing `s05-02` đã có.

**Hình `chia-dai-slide.svg` vẽ lại thành hai nửa "trước / sau":**
- **Nửa trái "nhân theo hàng":** khối $A_{11}$ với các số $\begin{bmatrix}1&2\\0&1\end{bmatrix}$ nối với cả $v=(1,2,3,4)$. Ô $v_3$, $v_4$ tô xám, gạch chéo, nhãn "không dùng". Nhãn trên khối: "đọc cả $v$".
- **Nửa phải "chia dải":** $A$ 4×4 có đường cắt dọc đậm giữa cột 2 và 3, nhãn "dải 1", "dải 2". $v$ cắt thành $(1,2)\,|\,(3,4)$, nhãn "đoạn $v^{(1)}$", "đoạn $v^{(2)}$". Mỗi dải nối với đúng đoạn của nó.
- Tất cả nhãn ≤ 5 âm tiết, nên không cộng vào số đếm.

Sau sửa, sinh viên tự trả lời được "vì sao chỉ cần đoạn của dải mình".

### `lec02-s05-02` — listing

1. **Gọi đủ hàm con có tên, trả $y$, đánh dấu chỗ khác nhân theo hàng.** Phác thảo cột phải (≤ 14 dòng):
   ```
   NHÂN-THEO-DẢI(X, v, β, m₁,…,m_β, r, h)
   1  các (X⁽ᵟ⁾, v⁽ᵟ⁾) ← CHIA-DẢI(X, v, β)          ▷ chia dải
   2  với δ = 1,…,β:
   3     X₁,…,X_{m_δ} ← CHIA-ĐẦU-VÀO(X⁽ᵟ⁾, m_δ)     ▷ chia đầu vào
   4     mỗi phần Xₚ: Zₚ ← CHẠY-MAP-CÓ-COMBINE(Xₚ,
   5          MAP-TÍCH đọc v⁽ᵟ⁾, REDUCE-CỘNG)        ▷ chạy Map
   6  G ← PHÂN-PHỐI-VÀ-NHÓM(các Zₚ, h, r)           ▷ phân phối và nhóm
   7  Y ← CHẠY-REDUCE(G, REDUCE-CỘNG)               ▷ chạy Reduce
   8  điền hàng vắng như NHÂN-MA-TRẬN-VÉC-TƠ; trả y  ▷ điền hàng vắng
   ```
   Viết như vậy khớp với cách gọi trong TT 02.11 và TT 02.31.
2. **Tô viền đậm dòng 4–5**, kèm nhãn chữ "chỉ dòng này khác `s04-03`". Đây là cách trực quan nhất để thấy cải tiến nhỏ đến đâu.
3. **Thêm "$\sum_\delta m_\delta=m$, $m_\delta\ge1$" vào phần Đầu vào.** Số đếm tăng khoảng +3, vẫn dưới 40.

### `lec02-s05-03` — Ví dụ hai dải, chạy tay ▶ (sửa trước tiên)

**Vấn đề:** chạy tay không đủ bước, không có đầu ra, không có hình, và ký hiệu các phần dễ đọc nhầm.

**Đề xuất:** thay bảng bằng hình xếp lớp `figure.handrun-stack`, mẫu của `s02-06`. Thêm hình làm trần của trang thành 30. Mặt trang chỉ còn hộp câu hỏi và lời giải (≈ 20), nên vẫn vừa trần.

**`chia-dai-run-1…4-slide.svg`, bốn lớp cùng khung, mỗi lớp là một fragment:**

| Lớp | Bước (nhãn) | Thành phần trên hình |
|---|---|---|
| 1 | *chia dải* | Ma trận $A=\begin{bmatrix}1&2&0&1\\0&1&2&0\\2&0&1&1\\1&1&0&2\end{bmatrix}$ có đường cắt dọc đậm giữa cột 2 và 3. $v=(1,2\,|\,3,4)$. Nhãn "dải 1", "dải 2". |
| 2 | *chia đầu vào* | Mỗi dải cắt ngang giữa hàng 2 và 3, thành bốn khung tác vụ: dải 1 gồm $A_{11}$, $A_{21}$; dải 2 gồm $A_{12}$, $A_{22}$. Nhãn "$m_\delta=2$". |
| 3 | *chạy Map* | Cạnh mỗi khung: ô "đọc $v$: (1,2)" hoặc "(3,4)". Dưới mỗi khung là các cặp sau Combine: $A_{11}$: (1,5), (2,2); $A_{21}$: (3,2), (4,3); $A_{12}$: (1,4), (2,6); $A_{22}$: (3,7), (4,8). |
| 4 | *phân phối, Reduce* | Bốn danh sách $L_1=[5,4]$, $L_2=[2,6]$, $L_3=[2,7]$, $L_4=[3,8]$. Mũi tên từ hai dải cùng về $L_1$, tô viền. Kết quả $y=(9,8,9,11)$, nhãn "8 cặp, như `s04-04`". |

**Fragment 5, lời giải:** "(B): 16 bản ghi + 4 tác vụ × 2 thành phần $v$ = 24; nhân theo hàng đọc 32." Lời giải viết thành phép đếm, vì công thức $I=n+mN/\beta$ đến trang sau mới xuất hiện. Viết theo kiểu này cũng tránh dùng trước công thức.

**Phương án dự phòng nếu không vẽ thêm hình:** giữ bảng, thêm hai hàng "*phân phối và nhóm*: $L_1=[5,4]$, …" và "*chạy Reduce*: $y=(9,8,9,11)$". Đổi hàng 2 thành "dải 1: $A_{11}$ | $A_{21}$; dải 2: $A_{12}$ | $A_{22}$". Các ô bảng có ký hiệu toán gần như không cộng số đếm, nên ước vẫn ≤ 40.

Câu hỏi của mạch giữ nguyên, các phương án sai vẫn có giá trị chẩn đoán.

### `lec02-s05-04` — Chi phí

1. **Chú giải đủ thành phần của công thức** và đặt cạnh công thức của mạch 4:
   - $\tA I=\underbrace{n}_{(1)}+\underbrace{m}_{(2)}\cdot\underbrace{N/\beta}_{(3)}$;
   - chú giải: (1) bản ghi của $A$, (2) số tác vụ Map, (3) đoạn $v$ mỗi tác vụ;
   - dòng nhỏ "nhân theo hàng: $n+mN$".
2. **Bảng thêm cột "cách chia" và cột "$H$ không Combine":**

   | $\beta$ | cách chia | $\tA I$ | $\tB H$ có Combine | $\tB H$ không Combine | Bộ nhớ (thành phần $v$) |
   |---|---|---|---|---|---|
   | 1 | 4 khối 2×2 | 32 | 8 | 16 | 4 |
   | 2 | 4 khối 2×2 | 24 | 8 | 16 | 2 |
   | 4 | 4 cột | 20 | 16 | 16 | 1 |

   Các ô số không cộng số đếm. Cột "$H$ không Combine" cùng một dòng $C=I+H$ (ví dụ $\beta=2$: $C=40$) phủ phần tính của Bài tập 02.3. Khi đó lý do bỏ trang bài tập mới thật sự đứng vững.
3. **Một dòng "Nhắc lại:"** về cách đếm $H$ có Combine: "mỗi phần gửi một cặp cho mỗi hàng nó chạm". Từ đó sinh viên tự ra 8 (mỗi khối chạm 2 hàng) và 16 (mỗi cột chạm 4 hàng).
4. **Sửa dòng "Trực quan." cho khớp số liệu:** "$\beta$ lớn: đọc và giữ ít $v$ hơn, $H$ không giảm; mỗi phần một cột thì Combine không gộp được gì." Câu hiện tại "Combine gộp ít hơn" không đúng ở bước từ $\beta=1$ sang $\beta=2$.
5. **Quy tắc chọn $\beta$**, phục vụ lead của mạch: "Chọn $\beta$ nhỏ nhất để $8N/\beta$ byte vừa bộ nhớ: 64 GB cho 125, 32 GB cho 250." Con số 250 là câu tự kiểm tra 1 của ghi chú.
6. **Một dòng "Tính đúng.":** "khóa, Map, Reduce giữ nguyên; $v_j$ nằm trong đoạn của dải chứa cột $j$, nên mỗi bản ghi phát đúng cặp như nhân theo hàng."
7. **Giữ trong trần 40:** mục 3, 5, 6 cộng thêm khoảng 25 từ. Để bù, chuyển dòng "Tính đúng." sang dưới listing `s05-02` (≈ 26 + 3 + 12, sát trần, cần đo). Ở `s05-04`, rút "Trực quan." xuống còn khoảng 15 từ. Người viết deck đo lại bằng `deck_lint.py --counts`.

---

## D. Ngân sách trang (NT-DSFA-16)

- **Không đề xuất thêm trang.** Mạch 5 giữ 5 trang, tổng phần giảng vẫn 72.
- Mọi bổ sung được đặt vào các trang hiện có, nhờ ba cách:
  - bỏ dòng $\lceil j\beta/N\rceil$ trùng ở `s05-01`;
  - thay bảng bằng hình xếp lớp ở `s05-03`;
  - đưa số vào ô bảng ở `s05-04`, vì ô số không cộng số đếm.
- Nếu tác giả vẫn muốn một trang riêng cho Bài tập 02.3, phải bỏ hoặc gộp một trang ở mạch khác. Tôi không khuyến nghị việc này: sau sửa, `s05-04` đã phủ phép tính của 02.3.
- Hình mới `chia-dai-run-1…4` làm số hình từ 14 lên 15 và số tệp từ 17 lên 21. Cần cập nhật mục 5 và mục 0.12 của phần chung.

---

## E. Ưu tiên sửa

1. `s05-03`: chạy đủ bốn bước, có $y=(9,8,9,11)$, có hình hiện dần.
2. `s05-01`: thêm quan sát "$A_{11}$ chỉ dùng $v_1,v_2$", nguồn gốc 8 TB và phép tính 125.
3. `s05-04`: nhắc cách đếm $H$, thêm cột cách chia, thêm quy tắc chọn $\beta$, sửa dòng "Trực quan.".
4. `s05-02`: gọi CHIA-ĐẦU-VÀO, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE; thêm $\sum m_\delta=m$; tô viền dòng khác mạch 4.
5. Sửa lý do bỏ trang bài tập ở mục 12 của phần chung, hoặc thêm cột "$H$ không Combine" như ở C.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
