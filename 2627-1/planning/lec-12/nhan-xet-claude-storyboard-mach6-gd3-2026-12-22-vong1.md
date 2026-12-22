# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `008bc55` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 7,0; Trực quan hóa 6,0; Liên kết ví dụ–toán 5,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Rà storyboard mạch 6 "Tổng kết", Bài 12 (`lec12-s06-00` … `s06-06`)

## Kể lại như sinh viên

*Tôi là sinh viên học phần lần đầu. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của bảy trang.*

### 1. Ý đồ của phần này

Phần này tổng kết cả bài. Trên bảng đăng ký học 400 khối, chỉ mục chỉ nhanh hơn quét khi giả thiết của nó đúng với truy vấn (`s06-00`). Lý do cần giải quyết: giờ cao điểm có 100 truy vấn điểm mỗi giây. Quét cả bảng hay B+-Tree không có bộ đệm đều vượt 1 000 ms. B+-Tree vừa trong một giây khi bộ đệm giữ ba mức trên (`s06-01`). Sau đó có một bảng nói mỗi loại truy vấn dùng thủ tục nào, tốn bao nhiêu và cần giả thiết gì (`s06-02`). Mạch kết bằng bài tập 12.8, câu hỏi tự kiểm tra và bài về nhà.

Những chỗ tôi không kể lại được:
- Câu hỏi trung tâm ("cấu trúc nào chỉ ra các khối cần đọc") không có trên mặt trang. Nó chỉ nằm ở dòng "Mạch / bước" của `s06-01`, nên tôi không biết trang này đang trả lời câu nào. **Không rút ra được từ trang chiếu (`s06-01`).**
- Bài 12 có hai bài toán. `s06-01` chỉ trả lời bài toán 1 (tìm theo khóa). Bài toán 2 (chọn bản ghi theo nhiều điều kiện) không có câu trả lời bằng số, chỉ có ba hàng trong bảng. **Không rút ra được từ trang chiếu (`s06-01`).**

### 2. Từng phương pháp, kể lại từ trang

| Phương pháp | Điều tôi kể được | Điều tôi không kể được |
|---|---|---|
| Quét | Đọc cả bảng: 4 400 ms cho 100 truy vấn, tức 44 ms một truy vấn. Thắng khi khớp phần lớn bảng. | Thanh quét không ghi "400 khối, 1 định vị". Vì vậy tôi không hiểu vì sao đọc 400 khối lại chỉ chậm hơn tìm nhị phân (9 khối) một chút. Tôi cũng không biết vì sao quét thắng khi có 2 000 bản ghi khớp, cũng như mốc mà từ đó quét thắng. **Không rút ra được (`s06-01`).** |
| Tìm nhị phân | Một thanh 3 690 ms, nhãn 9 khối. Câu 1 của `s06-04` hỏi lại con số này. | Nó cần tệp xếp theo khóa, và mỗi khối tốn một lần định vị. Cả hai ý đều không có trên trang. **Không rút ra được (`s06-01`).** |
| B+-Tree, truy vấn điểm | Đọc $h_i+1$ khối, mỗi mức một khối cộng khối bản ghi. Trên `takes` là 5 khối và 2 050 ms. Khi ba mức trên nằm trong bộ đệm, còn 2 khối và 820 ms. | Trang không ghi $h_i=4$, nên tôi không hiểu vì sao "ba mức trên" thì còn đúng 2 khối. **Không rút ra được (`s06-01`).** |
| B+-Tree, truy vấn khoảng (TÌM-KHOẢNG) | Cần phân cụm, hoặc $m$ nhỏ. | Không có ý tưởng "xuống lá đầu rồi đi ngang các lá". "$m$ nhỏ" là bao nhiêu cũng không có. **Không rút ra được (`s06-02`).** |
| CHÈN; CHÈN-MỞ-RỘNG | Ghi tối đa $2h_i+1$ nút. | Không biết vì sao là $2h_i+1$. Ô "$2^{g-g_j}$ mục mỗi thùng" là một bất biến chứ không phải chi phí, và $g$, $g_j$ chưa được nhắc lại. **Không rút ra được (`s06-02`).** |
| Băm | $1+c$ khối, cần băm đều. Thanh 410 ms là nhanh nhất. | $c$ không được định nghĩa. Thanh băm nhanh gấp đôi mà kết luận lại chọn B+-Tree. Không trang nào nói băm không trả lời truy vấn khoảng hay cần chỉ mục nằm trong bộ nhớ. **Không rút ra được (`s06-01`, `s06-02`).** |
| TRỘN | Tối đa $\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh, cần danh sách tăng nghiêm ngặt. Câu 4 của `s06-04` gợi lại việc trộn. | Thiếu câu "mỗi lần so, ít nhất một con trỏ tiến". Không biết nó tốn bao nhiêu ms so với quét (VD 12.20: 8,2 ms so với 44 ms). **Không rút ra được (`s06-02`).** |
| VÀ, HOẶC, KHÔNG trên bitmap | $\lceil n_r/w\rceil$ phép toán, dùng khi thuộc tính ít giá trị. | $E$ và $w$ không được nhắc lại. Bitmap khác TRỘN ở chỗ thay danh sách bằng hàng bit; ý này không có. **Không rút ra được (`s06-02`).** |
| Chỉ mục đảo, TRỘN | Dùng cho truy vấn từ khóa. | Chưa định nghĩa $T$, $q$. Cận $T(q+1)/2-T/q$ thuộc TRỘN-LẦN-LƯỢT, không phải TRỘN. **Không rút ra được (`s06-02`).** |

Nhìn chung, mỗi hàng của bảng cho tôi tên, chi phí và giả thiết. Bảng không cho một câu "cách nó đọc" để tôi nhớ lại ý tưởng, cũng không cho thấy hàng này hơn hàng kia ở đâu.

### 3. Từng công thức, kể lại từ trang

| Công thức | Kể lại được | Không kể lại được |
|---|---|---|
| $100\cdot44$, $100\cdot20{,}5$, $100\cdot8{,}2$ (`s06-01`) | Số truy vấn nhân thời gian một truy vấn, rồi so với 1 000 ms. | Ba dòng không có nhãn. Tôi phải dò thanh trên hình mới biết dòng nào là quét, dòng nào là B+-Tree. Tôi cũng không biết mỗi số bằng số khối nhân 4,1 ms (một định vị cộng một lần truyền). **Không rút ra được (`s06-01`).** |
| 8 646,9 ms (`s06-01`) | — | Trang không có 109 nút, 2 000 lần định vị, 4,1 ms. **Không rút ra được (`s06-01`).** |
| $h_i+1$; $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ | Mỗi mức một khối, cộng khối bản ghi. | Không biết vì sao cơ số là $\lceil n/2\rceil$. **Không rút ra được (`s06-02`).** |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | — | Không biết ba số hạng đo gì. **Không rút ra được (`s06-02`).** |
| $2h_i+1$; $2^{g-g_j}$ | — | **Không rút ra được (`s06-02`).** |
| $1+c$ | "1" là thùng chính. | $c$. **Không rút ra được (`s06-02`).** |
| $\lvert L_1\rvert+\lvert L_2\rvert$; $\lceil n_r/w\rceil$ | Tổng độ dài; số bản ghi chia cho số bit một từ, nếu tôi còn nhớ ký hiệu. | Vì sao lại là cận. **Không rút ra được (`s06-02`).** |
| $T(q+1)/2-T/q$ | — | **Không rút ra được (`s06-02`).** |
| $t_S+b_r\,t_T$ | Một lần định vị cộng $b_r$ lần truyền. | Phép thay số $4+400\cdot0{,}1=44$ không có trên trang. |

**Hệ quả:** ý 1 kể lại được một phần. Ý 2 và ý 3 phần lớn không kể lại được. Theo quy tắc chấm, "Ý đồ", "Hiểu trực quan" và "Liên kết ví dụ–toán" đều dưới 9.

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có khái niệm mới (dòng 3 của storyboard), nên các bước 5–7 và 9 (ý tưởng mới, mã giả, cài đặt, cải tiến) không áp dụng. Tôi xét các bước còn lại theo chức năng tổng kết.

| Bước | Mạch 6 làm gì | Lệch |
|---|---|---|
| 1. Bài toán | `s06-01` mở bằng "100 truy vấn điểm … 1 000 ms" | **Lệch.** Câu hỏi trung tâm của `s01-05` không được nhắc lại trên mặt trang. Bài toán 2 vắng hẳn, nên câu trả lời của mạch chỉ phủ một nửa câu hỏi. |
| 2. Ví dụ | Tình huống 12.1 và 12.2 trên `takes` | Đủ. Riêng ví dụ cho bài toán 2 (VD 12.20, 8,2 ms) không lên trang. |
| 3. Ứng dụng thực tế | Hệ đăng ký môn học | **Lệch.** Ghi chú có hai chi tiết ứng dụng thật mà storyboard bỏ. (a) PostgreSQL quét theo bitmap khối, vì vậy vẫn thua quét: Tình huống 12.2, mục "Giới hạn". (b) Cả bảng chỉ 1,6 MB, nên khi bộ đệm giữ được cả bảng thì không truy vấn nào đọc đĩa: Tình huống 12.1, mục "Giới hạn". Cả hai đều là câu trả lời có điều kiện, đúng tinh thần NT15. |
| 4. Tính chất, có chứng minh | Cột "Giả thiết không được bỏ" | **Lệch.** Mốc "$m$ nhỏ" tức $m\le6$ có chứng minh một dòng ở ghi chú: $(4+m)\cdot4{,}1\le44$, Nhận xét 12.21. Mốc này không lên trang, kể cả ở hàng QUÉT, nơi cột giả thiết để "—". Con số 8 646,9 ms xuất hiện mà không có phép tính. |
| 8. Đánh giá | Cột "Bảo đảm, chi phí" | **Lệch.** Cột trộn ba loại cận mà không ghi rõ: kỳ vọng ($1+c$ của băm), xấu nhất ($h_i+1$, $\lvert L_1\rvert+\lvert L_2\rvert$) và một bất biến ($2^{g-g_j}$). Theo NT-DSFA-14, mỗi chi phí phải nói nó là xấu nhất, trung bình hay kỳ vọng. Hàng "từ khóa" lấy cận so sánh của TRỘN-LẦN-LƯỢT thay cho chi phí I/O mà ghi chú ghi ($q$ lần tra từ điển, cộng $q\,t_S+\sum_ib_i\,t_T$). |
| 10. Bài tập cuối mạch | `s06-03` (12.8), đặt trước tự kiểm tra, bài về nhà và tài liệu | Chấp nhận được vì khung NT15 buộc ba trang kia đứng sau. Có hai chỗ yếu. Đề 12.8 không trỏ tới hàng "chèn" của bảng, nên sinh viên không biết bắt đầu từ đâu. `s06-04` không có câu nào cho mục tiêu 5 (chọn cấu trúc) và mục tiêu 3 (băm), dù ghi chú §6 có sẵn câu hỏi (a), (b), (c) kèm lời giải cho đúng mục tiêu 5. |
| Bố cục mạch | NT15 đủ bảy trang | Storyboard bỏ hình `structure-choice-slide.svg` với lý do bảng mang cùng nội dung. Ghi chú §6 lại có hình `structure-costs.svg`, cây chọn cấu trúc. Bảng chữ và công thức không thay được hình rẽ nhánh khi sinh viên cần *chọn*. |

---

## Vấn đề và đề xuất theo trang

### `lec12-s06-00` — Trang tiêu đề
- Dòng dẫn tốt: nói đúng ý đồ "chỉ mục thắng khi giả thiết đúng".
- **Đề xuất nhỏ:** đổi từ khóa thành "loại truy vấn · giả thiết · quét 44 ms". Mốc 44 ms là thước đo mà mọi trang sau so với, còn "100 truy vấn mỗi giây" chỉ dùng ở `s06-01`.

### `lec12-s06-01` — Vấn đề trung tâm (ưu tiên sửa số 1)

**Vấn đề từ góc nhìn sinh viên:**
1. Ba dòng $100\cdot44$, $100\cdot20{,}5$, $100\cdot8{,}2$ không có nhãn, và lặp lại đúng ba trong năm thanh của hình. Chúng tốn chữ mà không thêm thông tin.
2. Hình không có vạch 1 000 ms. Việc của sinh viên là "nói giả thiết của thanh vừa một giây", nhưng mắt không thấy thanh nào "vừa". Thực ra có hai thanh vừa (820 và 410), nên câu hỏi cũng mơ hồ.
3. Thanh băm (410 ms) nhanh nhất mà kết luận lại chọn B+-Tree, và trang không giải thích. Sinh viên sẽ hỏi ngay câu này.
4. Thanh quét thiếu nhãn "400 khối · 1 định vị". Đây đúng là bài học "định vị đắt" của mạch 1–2: 400 khối liền nhau chỉ tốn 44 ms, còn 9 khối rời đã 36,9 ms.
5. Câu "2 000 bản ghi … 8 646,9 ms" là một kịch bản mới gắn vào "Kết luận:", không có phép tính, không có mốc chuyển.
6. Bài toán 2 không được trả lời.

**Đề xuất mặt trang** (khoảng 28 từ; số nằm trong hình):
- "**Nhắc lại:** cấu trúc nào chỉ đọc vài khối trong 400 khối của `takes`?"
- "**Kết luận:**
  - truy vấn điểm, 100 mỗi giây: B+-Tree đạt khi bộ đệm giữ ba mức trên;
  - nhiều điều kiện: TRỘN hai danh sách 8,2 ms, quét 44 ms;
  - chỉ mục không phân cụm thua quét khi $m>6$."
- Bỏ khối `aligned` ba dòng.

**Đề xuất hình `throughput-bars-slide.svg` (sửa) thành hai ô:**
- **Ô trái, "100 truy vấn điểm":** năm thanh ngang, trục 0–4 500 ms, vạch đứng nét đứt ở 1 000 ms, nhãn "1 giây".
  - Mỗi thanh ghi tên, số ms và cặp "khối · định vị": quét 4 400 (400 · 1); tìm nhị phân 3 690 (9 · 9); B+-Tree 2 050 (5 · 5); B+-Tree, đệm 820 (2 · 2); băm 410 (1 · 1).
  - Dưới tên mỗi thanh có một giả thiết ngắn (≤ 5 âm tiết): "tệp xếp", "nút là khối", "đệm ba mức", "băm đều, chỉ điểm".
  - Thanh nằm trái vạch có viền đậm và chữ "đạt", không dùng màu làm tín hiệu duy nhất.
  - Nên ghi ở ghi chú diễn giả rằng 410 suy ra từ 1 khối × 4,1 ms; ghi chú bài giảng không ghi thẳng con số này.
- **Ô phải, "Khi nhiều bản ghi khớp":** đồ thị chi phí theo $m$ (0–10).
  - Một đường thẳng tăng "chỉ mục không phân cụm $(4+m)\cdot4{,}1$" và một đường ngang "quét 44".
  - Đánh dấu hai điểm: $m=6$ ở 41 ms và $m=7$ ở 45,1 ms. Nhãn "mốc $m=6$" tại chỗ hai đường cắt nhau.
  - Mũi tên ra khỏi khung: "$m=2\,000$: ≥ 8 647 ms", chú thích nhỏ "109 nút + 2 000 định vị".
  - Nguồn: Nhận xét 12.21 và Tình huống 12.2.

Với hình này, sinh viên tự kể lại được hai điều. Chỉ mục thắng vì đọc ít định vị. Chỉ mục thua khi mỗi bản ghi khớp tốn một định vị riêng, và đường chi phí cắt đường quét ở $m=6$.

**Nếu cần thêm chỗ:** tách ô phải thành trang `s06-01b` "Khi chỉ mục thua quét". Storyboard chung (mục 0.2) đã tính trước khả năng phần giảng lên 65 trang, và việc này cần hỏi tác giả.

### `lec12-s06-02` — Bảng tổng kết (ưu tiên sửa số 2)

**Sai lệch so với ghi chú §6:**
- **Hàng "điểm":** thiếu giả thiết "chỉ mục băm trong bộ nhớ hoặc hệ hỗ trợ băm trên đĩa". Đây chính là lý do thanh 410 ms không được chọn.
- **Hàng "ít giá trị":** cột giả thiết thiếu "ít giá trị khác nhau". Đây là giả thiết làm bitmap hỏng (Nhận xét 12.37). Cụm "KHÔNG cần $E$" là bước của thuật toán chứ không phải giả thiết.
- **Hàng "từ khóa":** tên thủ tục nên là TRỘN-LẦN-LƯỢT. Chi phí nên theo ghi chú: $q$ lần tra, cộng $q\,t_S+\sum_ib_i\,t_T$. Cũng có thể giữ cận so sánh nhưng phải ghi đúng thủ tục và ghi "xấu nhất".
- **Hàng "khớp phần lớn":** giả thiết đang là "—". Nên ghi "$m$ lớn ($m>6$ trên `takes`)". Nếu để trống, hàng duy nhất không có điều kiện lại là hàng mà `s06-01` vừa chứng minh là có điều kiện.
- **Hàng "chèn":** thay "$2^{g-g_j}$ mục mỗi thùng" (bất biến) bằng chi phí của MĐ 12.30: "mỗi lần tách băm lại ≤ $f_r$ bản ghi".
- **Tên cột:** đổi "Thuật toán" thành "Cấu trúc, thủ tục". Mục tiêu 5 yêu cầu chọn cấu trúc, mà cột hiện trộn tên cấu trúc (B+-Tree) với tên thủ tục (TÌM-KHOẢNG).

**Để sinh viên kể lại được** (sửa các chỗ "không rút ra được" ở ý 2 và ý 3):
- Thêm một dòng "**Ký hiệu:** $h_i$ chiều cao; $c$ số thùng tràn; $m$ số bản ghi khớp; $w$ bit mỗi từ; $E$ bitmap tồn tại; $T$ tổng độ dài danh sách."
- Mỗi ô cột "Cấu trúc, thủ tục" thêm một cụm nhớ ý tưởng (≤ 6 từ), lấy từ các dòng "Trực quan." đã duyệt ở bảng công thức trung tâm:
  - B+-Tree: "mỗi mức một khối";
  - TÌM-KHOẢNG: "xuống lá đầu, đi ngang";
  - băm: "tính thẳng ra thùng";
  - TRỘN: "hai con trỏ cùng tiến";
  - bitmap: "AND $w$ bit một lần";
  - quét: "đọc liền, một định vị".
- Thêm cột "Trên `takes`" chỉ chứa số. Theo NT17, số trong ô không tính vào số từ. Giá trị: 20,5 / 8,2 ms; 5 nút + $t_S+2t_T$ cho 8 bản ghi; TRỘN 8,2 ms; 313 phép AND; quét 44 ms. Mỗi công thức khi đó có một số cụ thể đứng cạnh, và đó là liên kết ví dụ–toán.
- Ghi "xấu nhất" hay "kỳ vọng" ở từng chi phí: $1+c$ là kỳ vọng, các ô còn lại là xấu nhất. Quét không có "tốt nhất" khác.
- **Việc của sinh viên:** đặt ngay trên mặt trang ba truy vấn cho trước của ghi chú §6: (a) theo khóa chính; (b) mọi bản ghi của một sinh viên; (c) `semester` và `grade`. Hiện "chọn hàng cho một truy vấn cho trước" mà không có truy vấn nào.

**Hình (khôi phục, theo `structure-costs.svg` của ghi chú):** một cây chọn cấu trúc nhỏ, đặt cạnh bảng hoặc thay bảng nếu tác giả đồng ý giữ bảng ở ghi chú.
- **Gốc:** "Điều kiện gì?"
- **Bốn nhánh:**
  - "một giá trị" rẽ thành B+-Tree / băm, với nhánh hỏi "cần khoảng?";
  - "khoảng" dẫn tới B+-Tree;
  - "nhiều điều kiện" rẽ theo "ít giá trị?" thành bitmap hoặc TRỘN;
  - "từ khóa" dẫn tới chỉ mục đảo.
- **Ở mỗi lá:** chi phí trên `takes`, cùng một ô viền nét đứt "hỏng khi …" (băm lệch; không phân cụm và $m>6$; nhiều giá trị). Mọi ô "hỏng khi" có mũi tên chung về ô "quét 44 ms".
- **Nhãn:** ≤ 5 âm tiết.

Hình này cho thấy điều cốt lõi của mạch: giả thiết hỏng thì quay về quét.

### `lec12-s06-03` — Bài tập 12.8
- Đề đúng là bài tổng hợp cho mục tiêu 5. Sinh viên lần đầu học dễ chỉ trả lời "tốn chỗ".
- **Đề xuất:** thêm một dòng "**Nhắc lại:** mỗi chỉ mục B+-Tree ghi tối đa $2h_i+1$ nút cho một phép chèn." Dòng này nối đề với hàng "chèn" của bảng và gợi ý tính tổng khi có $k$ chỉ mục. Vẫn dưới trần 60.

### `lec12-s06-04` — Câu hỏi tự kiểm tra
- Bốn câu kiểm mục tiêu 1, 2, 4, nhưng không kiểm mục tiêu 3 (băm) và mục tiêu 5 (mục tiêu của chính mạch này).
- **Đề xuất:**
  - thay câu 1 (trùng với `s06-01` khi hình đã ghi "9 · 9") bằng câu chọn cấu trúc (b) của ghi chú §6: "Mọi bản ghi của một sinh viên có 8 bản ghi: cấu trúc nào, đọc tối đa mấy nút, hỏng khi nào?";
  - thêm một câu băm mở rộng ngắn: "$g=3$, $g_j=1$: mấy mục trỏ tới thùng $j$?" (dữ liệu [Mozart] đã dùng ở `s03-09`).

### `lec12-s06-05`, `lec12-s06-06`
- Không có vấn đề về trình bày.
- `s06-06` có thể ghi kèm "§15.3.2 (PostgreSQL quét theo bitmap)" nếu đưa ý ứng dụng này lên `s06-01`.

---

## Tóm tắt ưu tiên

1. **`s06-01`:**
   - nhắc lại câu hỏi trung tâm;
   - trả lời cả hai bài toán;
   - thêm vạch 1 giây, nhãn "khối · định vị" và giả thiết cho từng thanh;
   - thêm đồ thị chi phí theo $m$ với mốc $m=6$;
   - bỏ ba dòng công thức không nhãn.
2. **`s06-02`:**
   - sửa bốn ô lệch ghi chú (giả thiết băm, giả thiết bitmap, hàng từ khóa, hàng quét);
   - thêm dòng ký hiệu, cụm nhớ ý tưởng, cột số trên `takes` và nhãn xấu nhất / kỳ vọng;
   - khôi phục cây chọn cấu trúc;
   - đặt truy vấn cho trước trên mặt trang.
3. **`s06-04`:** thêm câu cho mục tiêu 5 và mục tiêu 3.
4. **`s06-03`:** thêm dòng nhắc lại chi phí chèn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6 |
| Liên kết ví dụ–toán | 5,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6,5 |
