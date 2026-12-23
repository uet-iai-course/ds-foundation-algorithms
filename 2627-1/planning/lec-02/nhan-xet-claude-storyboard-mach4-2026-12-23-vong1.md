# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Nhân ma trận–véc-tơ theo hàng", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8bf00e8` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Nhân ma trận–véc-tơ theo hàng", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong `storyboard-mach.md`, phần chung của storyboard và §1.3, §4 của ghi chú, đồng thời tự tính lại mọi số của Ví dụ 02.11. Báo cáo đầy đủ ở dưới.

# Rà soát storyboard mạch 4: Nhân ma trận–véc-tơ theo hàng

Số liệu trên mặt trang đều đúng: bảng chạy tay của `s04-04`, $L_1,\dots,L_4$, $y=(9,8,9,11)$, nhóm $[4,0,4,8]$ của cột 4 có tổng 16, $I=32$, $H$ 16 còn 8, và lời giải $y=(6,15)$ của bài tập. Các vấn đề nằm ở chỗ khác. Sinh viên không thấy vì sao bài toán khó khi dữ liệu nằm rải ở nhiều máy. Trang chạy tay không có ma trận. Phần đánh giá thiếu bất biến, thiếu trường hợp tốt nhất và xấu nhất, và chứng minh tính đúng chỉ có một dòng.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của mạch

Mạch này tính tích $y=Av$ bằng một công việc MapReduce. Nó đi từ nhận xét "$y_i$ cũng là một tổng, giống số đếm $c(w)$" (`s04-01`), qua việc chọn khóa là hàng (`s04-02`) và mã giả (`s04-03`), tới chạy tay trên ma trận $4\times4$ (`s04-04`), rồi tính lượng đọc $I=n+mN$ (`s04-06`).

Có hai câu tôi không kể được:

- **Vì sao phải giải bài toán này bằng MapReduce:** *không rút ra được từ trang chiếu* (`s04-00`, `s04-01`). Không trang nào nói rằng các bản ghi $(i,j,a_{ij})$ của **một hàng** nằm rải ở nhiều máy, giống các lần xuất hiện của một từ. Ghi chú nói điều này ở dòng mở §4, nhưng mặt trang thì không. Đọc slide, tôi chỉ hiểu là "đổi bài toán sang dạng đếm từ", không hiểu vì sao một máy không tự tính được $y_4$.
- **Dạng dữ liệu đầu vào (bản ghi $(i,j,a_{ij})$, $n$ là số bản ghi):** chỉ có ở mạch 1 (`s01-09`), cách hơn 30 trang. Trong mạch 4 không có dòng "Nhắc lại:" nào.

### 1.2 Thuật toán NHÂN-MA-TRẬN-VÉC-TƠ (MAP-TÍCH, Combine và Reduce là REDUCE-CỘNG)

- **Ý tưởng trong một câu:** mỗi phần tử $a_{ij}$ được nhân với $v_j$ rồi gửi về "hộp" của hàng $i$, và mỗi hộp cộng các số nó nhận được thành $y_i$. Tôi kể được câu này từ `s04-02` và hình `khoa-hang-slide.svg`.
- **Thuật toán chạy thế nào, kể bằng lời:**
  1. Mỗi tác vụ Map đọc cả véc-tơ $v$ một lần. Kể được từ `s04-02` và `s04-03`. **Vì sao phải đọc cả $v$** thì *không rút ra được từ trang chiếu* (`s04-02`): không trang nào nói rằng một phần đầu vào có thể chứa bản ghi ở mọi cột, nên tác vụ nào cũng có thể cần mọi $v_j$. Mà đây chính là gốc của số hạng $mN$ và của mạch 5.
  2. Với mỗi bản ghi, Map phát cặp (hàng, tích). Kể được.
  3. Combine cộng các tích cùng hàng ngay trong tác vụ. Kể được từ cột "Sau Combine" ở `s04-04`.
  4. Các cặp được nhóm theo hàng rồi Reduce cộng lại. Kể được.
  5. Bước "điền hàng vắng" đặt $y_i=0$ cho hàng không có cặp nào. **Vì sao có hàng vắng** thì *không rút ra được từ trang chiếu* (`s04-03`): dòng "hàng toàn 0: $y_i=0$" khiến tôi thắc mắc vì sao tổng của các số 0 lại không tự ra 0. Trang không nói rằng ma trận thưa không lưu số 0, nên hàng toàn 0 không có bản ghi, không có khóa và không có cặp nào trong $Y$. Ví dụ chạy tay lưu đủ 16 bản ghi, kể cả số 0, nên bước này không bao giờ thật sự chạy.
- **Các tích ở bảng `s04-04` lấy từ đâu:** *không rút ra được từ trang chiếu* (`s04-04`). Trang có $v$ nhưng không có ma trận $A$, và cũng không vẽ "bốn khối $2\times2$". Tôi thấy $(2,0\cdot1)$ mà không biết đó là $a_{21}=0$. Ma trận chỉ có trong hình của `s04-02`, cách hai trang và không kẻ ranh giới khối.
- **Vì sao thuật toán đúng:** kể được ở mức "mọi số hạng của $y_i$ cùng mang khóa $i$ nên về chung một danh sách" (`s04-02`, `s04-06`). Vì sao Combine không làm sai tổng, và vì sao cộng theo thứ tự nào cũng đúng, thì *không rút ra được từ trang chiếu* (`s04-06`): trang không nhắc tới kết quả kế thừa từ mạch 2 và mạch 3.
- **Khác đếm từ ở đâu:**
  - Kể được hai điểm: khóa phải tự chọn chứ không có sẵn, và giá trị là một tích chứ không phải số 1 (`s04-01`, `s04-02`).
  - Điểm khác thứ ba, Map cần thêm dữ liệu phụ $v$, chỉ suy ra được một nửa (xem bước 1).
  - Khác biệt quan trọng cho mạch 6, "mỗi bản ghi góp vào **đúng một** $y_i$", *không rút ra được từ trang chiếu* (`s04-01`). Vậy mà phần chung lại dựa vào câu này ở liên kết 5 → 6.
- **Vì sao chọn (B) chứ không chọn (C):** *không rút ra được từ trang chiếu* (`s04-02`). Mặt trang chỉ bác bỏ (A) bằng số $16\ne11$, còn khóa $(i,j)$ thì không được nhắc.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $c(w)=\sum_i c_i(w)$ và $y_i=\sum_j a_{ij}v_j$ (`s04-01`) | Số đếm của một từ là tổng các số đếm bộ phận. $y_i$ là tổng các tích của hàng $i$. | $c_i(w)$ là gì thì **không rút ra được từ trang chiếu** (`s04-01`). Phần chung ghi rằng ký hiệu này xuất hiện lần đầu chính ở `s04-01`, nhưng mặt trang không định nghĩa. Ngoài ra chỉ số $i$ mang hai nghĩa: trong $c_i(w)$, $i$ là văn bản, tức chỉ số chạy trong tổng; trong $y_i$, $i$ là hàng, tức khóa. Sinh viên dễ ghép $i$ với $i$ rồi suy luận sai. |
| $I=n+mN$ (`s04-06`) | (1) mỗi bản ghi của $A$ được đọc một lần; (2) mỗi tác vụ Map đọc thêm một bản sao $v$ dài $N$. Ví dụ: $16+4\cdot4=32$. | Kể được. Riêng "$N$ là độ dài $v$" phải tự suy ra. |
| $H=16$, có Combine thì 8 (`s04-06`) | Số cặp gửi đi giảm một nửa nhờ Combine. | $H$ đo gì thì **không rút ra được từ trang chiếu** (`s04-06`): chỉ $I$ được nhắc lại nghĩa. Vì sao ra 8, và $H$ phụ thuộc vào gì khi đổi cách chia, cũng **không rút ra được** (`s04-06`). Công thức của MĐ 02.30(b) ("tổng qua các phần của số hàng phân biệt") không có trên mặt trang. |
| $I=n+mN_2$ (`s04-07`) | Véc-tơ $v$ giờ dài $N_2$ nên mỗi bản sao tốn $N_2$. | Kể được. |

### 1.4 Danh sách cần sửa trước

1. `s04-00`/`s04-01`: thiếu lý do "bản ghi của một hàng nằm rải ở nhiều máy" và dạng bản ghi.
2. `s04-01`: $c_i(w)$ chưa được định nghĩa, chỉ số $i$ bị dùng hai nghĩa, và thiếu tính chất "mỗi bản ghi góp vào đúng một $y_i$, số hạng cần $v_j$".
3. `s04-02`: thiếu lý do mỗi Map phải đọc cả $v$, thiếu lời bác bỏ phương án (C).
4. `s04-04`: không có ma trận $A$ và không thấy ranh giới khối.
5. `s04-03`/`s04-04`: không giải thích hàng vắng.
6. `s04-06`: $H$ không được nhắc nghĩa và không có công thức tổng quát, tính đúng không có bất biến.

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Tình trạng |
|---|---|---|
| 1 Bài toán, 2 Ví dụ, 3 Ứng dụng | mạch 1 (`s01-09`, `s01-11`) | **Đúng quy tắc.** Ứng dụng chỉ nêu một lần ở mạch 1; mạch 4 không lặp lại PageRank. `CoordinateMatrix` ở `s04-05` là điểm cài đặt, không phải ứng dụng, nên không vi phạm. **Lệch nhẹ:** thiếu dòng "Nhắc lại:" bài toán, gồm dạng bản ghi và bản ghi của một hàng nằm rải ở nhiều máy. NT9 yêu cầu nhắc lại sau năm trang nội dung, mà ở đây đã cách hơn 30 trang. |
| 4 Tính chất (có chứng minh nếu có) | `s04-01` | **Lệch.** Trang chỉ đặt hai tổng cạnh nhau, còn tính chất thật thì vắng: mỗi bản ghi góp vào đúng một $y_i$, và số hạng chỉ cần $a_{ij}$ và $v_j$. Câu sau cũng vắng: một phần có thể chứa mọi cột, nên mọi tác vụ có thể cần mọi $v_j$. Các tính chất này hiển nhiên nên không cần chứng minh, nhưng phải được phát biểu. |
| 5 Ý tưởng | `s04-02` | Đúng vị trí. Thiếu lời bác bỏ (C) và lý do đọc cả $v$. |
| 6 Mã giả, hàm con có tên, gọi lại | `s04-03` | Đạt phần chính: gọi lại CÔNG-VIỆC-MAPREDUCE và REDUCE-CỘNG, đặt tên MAP-TÍCH. **Lệch nhỏ:** dòng 1–3 viết "có Combine, COMBINE là REDUCE-CỘNG" bằng lời xen vào lời gọi. Theo phần chung, ở mạch 3–5 thủ tục CHẠY-MAP-CÓ-COMBINE thay CHẠY-MAP, nhưng lời gọi không cho thấy thủ tục nào chạy. Nên truyền COMBINE như một tham số đúng chữ ký của mạch 3, hoặc thêm chú thích `▷ chạy công việc (CHẠY-MAP-CÓ-COMBINE, mạch 3)`. |
| 6' Chạy tay ngay sau mã giả, số liệu và hình hiện dần | `s04-04` | Đúng vị trí, có fragment. **Lệch:** (a) không có hình hay ma trận, chỉ số liệu hiện dần; (b) bước *điền hàng vắng* của listing không có fragment; (c) lệnh "đọc $v$" (MAP-TÍCH dòng 1–2) không hiện trong vết chạy, nên $I$ không được thấy hình thành ngay trong ví dụ. |
| 7 Cài đặt, không có mã | `s04-05` | Đúng vị trí. Nội dung mỏng: ba mục không nói **hệ quả**. Ví dụ, thứ tự liệt kê bản ghi quyết định $H$ sau Combine; còn giữ $v$ dạng từ điển $j\mapsto v_j$ thì giữ được cả một đoạn $v$, mở đường cho mạch 5. |
| 8 Đánh giá: bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | `s04-06` | **Lệch nhiều.** Không có bất biến. Bộ nhớ $N$ mỗi tác vụ chỉ nằm trong "Giả thiết" ở `s04-03`. Thời gian ($n$ phép nhân, $n-\lvert Y\rvert$ phép cộng) không có. Tốt nhất và xấu nhất của $H$ (từ số hàng có bản ghi tới $n$) không có. Trường hợp trung bình cũng không được nhắc; nên ghi rõ "$I$ không phụ thuộc cách chia" để sinh viên biết vì sao không có trung bình cho $I$. |
| 9 Cải tiến | mạch 5 (chia dải) | Đúng: tách thành mạch vòng ngắn. |
| 10 Bài tập cuối mạch | `s04-07` | Đúng vị trí. Nhưng "Lời giải:" hiện cùng lúc với câu hỏi (fragment chỉ được dùng ở trang ▶). |

---

## 3. Góp ý theo trang

### `lec02-s04-00`: trang tiêu đề

Lead hiện tại chỉ nêu mục tiêu. Phần chung (mục 1, NT13) cho phép đặt giới hạn hay liên kết trên lead. Đề xuất thay lead bằng câu nối 3 → 4 có lý do phân tán:

> "Bản ghi $(i,j,a_{ij})$ của một hàng nằm rải ở nhiều máy, như các lần xuất hiện của một từ: chọn khóa nào để gom $y_i$?"

Câu này giải luôn chỗ thiếu 1 và đặt sẵn câu hỏi của mạch. Trang tiêu đề không tính vào số đếm.

### `lec02-s04-01`: tính chất

- **Đổi bảng** để sửa cả $c_i(w)$ chưa định nghĩa lẫn chỉ số $i$ hai nghĩa. Bảng mới thêm một hàng "chạy trong tổng":

  | | Đếm từ | Nhân ma trận–véc-tơ |
  |---|---|---|
  | tổng | $c(w)=\sum_i c_i(w)$ | $y_i=\sum_j a_{ij}v_j$ |
  | chạy trong tổng | văn bản $i$ | cột $j$ |
  | số hạng | $c_i(w)$: số lần $w$ ở văn bản $i$ | $a_{ij}v_j$ |

  Khi đó sinh viên tự thấy: thứ **đứng ngoài** dấu tổng ($w$, hay $i$) mới là khóa. Câu hỏi vẫn còn giá trị vì nó nhắm vào hai hiểu nhầm (A) và (C).
- **Thêm dòng tính chất** (bước 4): "Mỗi bản ghi góp vào đúng một $y_i$; số hạng cần $v_j$, mà phần đầu vào có thể chứa mọi cột." Trang đang ≈ 35/40, nên phải bớt chữ: rút câu hỏi thành "Khóa nào gom đủ số hạng của $y_4$?", vì "Map phát (khóa, $a_{ij}v_j$)" có thể chuyển sang hàng "số hạng" của bảng. Người viết deck đo lại bằng `deck_lint.py --counts`.

### `lec02-s04-02`: ý tưởng

- **Hình `khoa-hang-slide.svg`:** kẻ thêm ranh giới bốn khối $2\times2$ (nét mảnh, nhãn "$A_{21}$", "$A_{22}$" ở hai khối dưới). Bốn tích 1, 2, 0, 8 của hàng 4 khi đó tách thành hai cụm: "1, 2" từ khối $A_{21}$ và "0, 8" từ khối $A_{22}$. Hai mũi tên từ hai khối cùng đổ vào hộp "khóa 4: 11". Hình này cho thấy ngay rằng hàng 4 bị cắt qua hai tác vụ, giống "chó" nằm ở hai máy, và nó cũng là hình nền cho bảng chạy tay. Giữ nhánh nét đứt của cột 4 (tổng 16).
- **Cột phải,** viết lại ba dòng, bớt chữ trùng với listing để giữ trần 30:
  - "Khóa cột 4: $[4,0,4,8]$, tổng $16\ne y_4=11$."
  - "Khóa $(i,j)$: mỗi nhóm một số hạng, Reduce không cộng gì."
  - "Khóa hàng $i$, giá trị $a_{ij}v_j$; phần đầu vào chứa mọi cột nên mỗi tác vụ Map đọc cả $v$."

  Câu "Combine và Reduce là REDUCE-CỘNG" đã có ở listing nên có thể bỏ.

### `lec02-s04-03`: mã giả

- Đổi dòng 1–3 thành một lời gọi thật, ví dụ `Y ← CÔNG-VIỆC-MAPREDUCE(X, MAP-TÍCH, REDUCE-CỘNG, m, r, h)` kèm chú thích `▷ chạy công việc; CHẠY-MAP-CÓ-COMBINE, COMBINE = REDUCE-CỘNG`. Chữ ký phải khớp với cách mạch 3 truyền COMBINE.
- Dòng 4: viết `y ← (0,…,0) ∈ ℝᴺ`. Như vậy Bài tập 02.2 ở `s04-07` chỉ thẳng được vào **dòng cần đổi** ($N$ thành $N_1$), nối listing với bài tập.
- MAP-TÍCH dòng 2: thêm chú thích `▷ m tác vụ: m bản sao v` để dòng mã này nối thẳng với số hạng $mN$ ở `s04-06`.
- Dòng "Trường hợp biên" sửa thành: "hàng không có bản ghi (ma trận thưa bỏ số 0) không có cặp trong $Y$; *điền hàng vắng* cho $y_i=0$."
- Mục "Đầu vào" thêm "$X$: mỗi bản ghi thành cặp $((i,j),\text{bản ghi})$" để sinh viên hiểu vì sao MAP-TÍCH nhận khóa $(i,j)$ mà không dùng tới.

### `lec02-s04-04`: chạy tay ▶

- **Đặt ma trận lên trang,** ở dạng KaTeX `array` có vạch chia khối: $\left[\begin{array}{cc|cc}1&2&0&1\\0&1&2&0\\\hline2&0&1&1\\1&1&0&2\end{array}\right]$. Phía trên các cột ghi $v_j$ = 1, 2, 3, 4, và đặt nhãn $A_{11},\dots,A_{22}$ cạnh khối. Công thức hiển thị không tính vào số đếm, nên trang vẫn theo trần 40 và không thành "trang có hình". Bố cục gợi ý: ma trận ở cột trái, hẹp khoảng 30% bề ngang; bảng ở cột phải.
- **Gom cột "Tích phát ra" theo hàng,** ví dụ ô của $A_{11}$ viết "hàng 1: $1\cdot1,\ 2\cdot2$ · hàng 2: $0\cdot1,\ 1\cdot2$". Sinh viên nhìn thấy ngay Combine cộng những gì.
- **Fragment 1:** thêm một vế ngắn ở dòng "Ví dụ": "mỗi tác vụ đọc 4 bản ghi và cả $v$". Câu này làm $I=32$ ở `s04-06` thành kết quả nhìn thấy được.
- **Fragment 6:** thêm vế "*Điền hàng vắng:* đủ bốn khóa, không hàng nào vắng", để mọi bước của listing đều có mặt trong vết chạy.
- **Tô liền mạch cho $y_4$:** fragment 3–4 tô $(4,3)$ và $(4,8)$, fragment 5 tô $L_4=[3,8]$, fragment 6 tô $y_4=11$. Cách này khép lại câu hỏi của mạch, và cho thấy trực quan bất biến "tổng theo khóa 4 luôn bằng 11": $1+2+0+8 = 3+8 = 11$.

### `lec02-s04-05`: cài đặt

Ba mục hiện tại chỉ nêu sự kiện, không nêu hệ quả. Mục có giá trị nhất là "bản ghi liệt kê theo khối". Đây đúng là một quyết định cài đặt làm thay đổi $H$: cùng $m=4$, liệt kê theo hàng thì $H=4$, theo khối thì $H=8$, theo cột thì $H=16$ (câu tự kiểm tra 2 của ghi chú). Xem phương án trang ở mục 4.

### `lec02-s04-06`: tính đúng và chi phí

- **Tính đúng có bất biến** (bước 8), ba ý:
  1. MAP-TÍCH phát cho mỗi bản ghi đúng một cặp mang khóa hàng của nó.
  2. **Bất biến:** tổng các giá trị mang khóa $i$ trên mọi máy luôn bằng $y_i$. Map tạo ra bất biến này, Combine giữ nó (thay một nhóm số bằng tổng của nhóm, MĐ 02.21), phân phối giữ nó (chỉ chuyển chỗ), và Reduce gom tổng về một số.
  3. Ô không có bản ghi bằng 0, hàng vắng được điền 0.

  Dẫn chứng bằng $y_4$: $1+2+0+8 = 3+8 = 11$.
- **Chi phí:** giữ $\tA I=n+mN$ cùng chú giải. Thêm dòng nhắc nghĩa "$\tB H$: số cặp gửi tới Reduce" và dòng "$\tB H$ có Combine $=\sum_p$ số hàng có bản ghi ở phần $p$". Thêm dòng tốt nhất và xấu nhất: "phần trọn hàng: $H=4$; theo khối: 8; theo cột: $16=n$". Thêm dòng "Bộ nhớ: $N$ mỗi tác vụ Map; thời gian: $n$ phép nhân". Thêm dòng "$I$ không phụ thuộc cách chia, chỉ phụ thuộc $m$: $m=8$ cho $I=48$".
- **Hình** (đề xuất mới): một thanh ngang chia hai đoạn, "16 bản ghi" (màu `\tA` nhạt) và bốn ô "$v$" mỗi ô 4. Nhãn: "một nửa $I$ là bản sao $v$". Hình này biến dòng "Trực quan." thành thứ nhìn thấy được, đồng thời mở thẳng sang mạch 5 (cắt bớt các ô $v$).
- Chừng ấy nội dung không vừa trần 40 trên một trang, nên phải chia hai trang. Xem mục 4.

### `lec02-s04-07`: bài tập

- Câu hỏi và lời giải hiện cùng lúc. Có thể đảo thứ tự: đặt ví dụ cụ thể lên làm câu hỏi ("$A$ cỡ $2\times3$, $v=(1,1,1)$: $v$ dài bao nhiêu, $y$ dài bao nhiêu, dòng nào của listing đổi?"), để lời giải tổng quát xuống dưới. Ghi chú diễn giả dặn giảng viên dừng lại trước dòng "Lời giải".
- Sau khi `s04-03` dòng 4 ghi rõ $\in\mathbb R^N$, lời giải chỉ cần nói: "dòng 4 tạo $N_1$ số 0, không phải $N_2$". Đó chính là lỗi dễ mắc khi lấy độ dài $y$ theo $v$.

---

## 4. Phương án trang (trần 72, mạch 4 giữ 8 trang)

**Đề xuất chính (giữ nguyên 8 trang):** chia `s04-06` thành hai trang và gộp `s04-05` vào hai trang khác.

| Trang mới | Nội dung | Lấy từ đâu |
|---|---|---|
| `s04-05` "Tính đúng: nhân theo hàng" (trần 50) | ba ý tính đúng ở mục 3, gồm bất biến "tổng theo khóa $i$ không đổi" và dòng kiểm tra $y_4$ | `s04-06` cũ, phần tính đúng |
| `s04-06` "Chi phí: nhân theo hàng" (trang có hình, trần 30) | $I=n+mN$ và dòng thay số; thanh $I$ hai đoạn; một hình nhỏ ba lưới $4\times4$ tô màu theo phần (theo hàng, theo khối, theo cột) ghi $H=4, 8, 16$; bộ nhớ $N$, $n$ phép nhân | `s04-06` cũ, phần chi phí; mục "liệt kê theo khối" của `s04-05` cũ |

Ba mục của `s04-05` cũ đi như sau:

- "Bản ghi liệt kê theo khối" vào dòng "Ví dụ" của `s04-04` (vì sao bốn phần là bốn khối) và vào hình ba lưới của trang chi phí (hệ quả lên $H$).
- "Giữ $v$ trong từ điển" thành dòng "**Lưu ý:**" dưới listing `s04-03`, giống `s06-03`: "$v$ giữ dạng $j\mapsto v_j$; giữ được một đoạn $v$." Trang này đang ≈ 26/40 nên còn chỗ.
- `CoordinateMatrix` chuyển sang ghi chú diễn giả `s04-03`.

**Cái giá của phương án:** bước 7 không còn trang riêng và nằm trước chạy tay. Đây là một lệch trình tự mới, giống tiền lệ ở mạch 6. Tôi chọn đánh đổi này vì bước 8 hiện lệch nặng hơn nhiều (thiếu bất biến, thiếu tốt nhất và xấu nhất), mà bước 8 lại quan trọng với sinh viên hơn ba mục cài đặt ngắn.

**Phương án dự phòng (giữ `s04-05` là trang cài đặt riêng):** đổi `s04-05` thành "Cài đặt: giữ $v$ và thứ tự bản ghi". Trang này mang hình ba lưới, nhưng chỉ tô phần, không ghi $H$, để không chạy trước bước 8. `s04-06` khi đó chỉ thêm bất biến (một dòng) và một dòng $H$ tốt nhất và xấu nhất có dẫn về hình trang trước. Phải rút chữ mạnh để giữ trần 40; người viết đo lại bằng `deck_lint.py --counts`.

Cả hai phương án đều không thêm trang và không đổi tổng 72.

---

## 5. Chấm điểm

Ba điểm đầu dưới 9 vì mục Kể lại như sinh viên còn bảy chỗ "không rút ra được từ trang chiếu" (`s04-01` hai chỗ, `s04-02` hai chỗ, `s04-03`, `s04-04`, `s04-06`). "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa làm đủ được: $c_i(w)$ không có định nghĩa, $H$ không được nhắc nghĩa.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7,5 |
