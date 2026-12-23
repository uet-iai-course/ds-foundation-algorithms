# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank: mô hình và tính toán", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `168253a` cộng thay đổi chưa commit; 12 trang (lec03-s01-01, lec03-s01-02, lec03-s01-03, lec03-s01-04, lec03-s01-05, lec03-s01-06, lec03-s01-07, lec03-s01-08, lec03-s01-09, lec03-s01-10, lec03-s01-11, lec03-s01-12).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "PageRank: mô hình và tính toán" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/1

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec03-s01-01, lec03-s01-02, lec03-s01-03, lec03-s01-04, lec03-s01-05, lec03-s01-06, lec03-s01-07, lec03-s01-08, lec03-s01-09, lec03-s01-10, lec03-s01-11, lec03-s01-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 1 “Mở đầu” của Bài 03 (lec03-s01-01 → lec03-s01-12)

## Kể lại như sinh viên

*Phần này chỉ dựa vào chữ và ảnh trên 12 trang chiếu, cùng những gì đã học ở Bài 02.*

### 1. Ý đồ của phần này

Web có khoảng một tỷ trang và mười tỷ liên kết. Khi tìm kiếm cần xếp các trang theo thứ tự. Phần này hỏi hai câu: làm sao chấm điểm mỗi trang chỉ từ liên kết, và làm sao tính được điểm đó khi một máy không chứa nổi đồ thị và các véc-tơ điểm (lec03-s01-05). Phần này đi theo thứ tự sau:
- Bỏ chữ trong trang, dùng liên kết vào (s01-06).
- Đếm liên kết vào chưa đủ, nên mỗi liên kết phải mang “điểm nguồn chia cho bậc ra” (s01-07 → s01-09).
- Một vòng chia điểm làm điểm thay đổi, nên cần một bộ điểm mà một vòng giữ nguyên (s01-10).
- Bài toán thứ hai là tính một vòng trên cụm máy. Ở quy mô một tỷ trang, ngay cả hai véc-tơ điểm cũng vượt bộ nhớ một tác vụ (s01-11, s01-12).

Chỗ hổng về ý đồ:
- **Vì sao phải xếp hạng?** Mãi đến s01-10 (đường ống truy vấn) mới thấy. Trang vấn đề trung tâm s01-05 không nói lý do.
- **Đầu ra cần thỏa điều gì?** Không rút ra được từ trang chiếu (s01-06). Ở đó đầu ra chỉ là “một phân phối”, nên phân phối nào cũng thỏa. Tiêu chí thật chỉ hiện ra ở s01-10 (“điểm mà một vòng giữ nguyên”).
- **Vì sao bài toán 2 chỉ là “một vòng”?** Không rút ra được từ trang chiếu (s01-11).

### 2. Các phương pháp xuất hiện

**(a) Chấm theo chữ trong trang (bị gạch bỏ, s01-06)**
- Ý tưởng: xét nội dung của trang.
- Thấy trên trang: thẻ xám có dấu ✗ và dòng “chủ trang tự viết”.
- Vì sao bỏ: chỉ đoán được rằng chủ trang tự khen mình được. Lý do “nhồi từ khóa, tự khai” không viết ra. Gần như rút ra được.

**(b) Đếm liên kết vào (s01-07)**
- Ý tưởng: trang càng nhiều người trỏ tới thì càng quan trọng.
- Cách làm: đếm số mũi tên đi vào mỗi trang rồi xếp theo số đó.
- Khác (a): liên kết do trang khác đặt.
- Hỏng ở đâu:
  - Trong đồ thị bốn trang, trang nào cũng có 2 liên kết vào nên đồng hạng. Nhưng B “chia đôi” còn C “dồn hết” cho A, đếm không phân biệt được hai kiểu này.
  - Một triệu trang giả trỏ vào X thì X đứng đầu.

**(c) Một vòng chia điểm (s01-08, s01-09)**
- Ý tưởng: mỗi trang chia đều điểm đang có cho các trang nó trỏ tới. Điểm mới của mỗi trang là tổng các phần nó nhận được.
- Cách làm:
  1. Mỗi trang lấy điểm hiện có chia cho số liên kết ra.
  2. Gửi một phần theo mỗi liên kết.
  3. Tại mỗi trang đích, cộng các phần nhận được.
- Ví dụ: xuất phát mỗi trang ¼. Sau một vòng, A được 3/8 và hạng 1; B, C, D mỗi trang 5/24. Tổng vẫn bằng 1.
- Khác (b): mỗi phiếu có trọng số. Phiếu của C nặng gấp đôi phiếu của B vì C chỉ trỏ tới một trang.
- Vì sao giải được vấn đề “chia đôi / dồn hết”: rút ra được từ hình s01-09 (nhãn “gấp đôi”).
- **Vì sao giải được vấn đề cụm trang giả: không rút ra được từ trang chiếu (s01-07, s01-09).** Xuất phát đều thì mỗi trang giả cũng có điểm như mọi trang. Sau một vòng, X nhận khoảng 10⁶/n, vẫn đứng đầu. Trang chiếu không cho thấy điểm của trang giả sẽ tụt về 0 ở các vòng sau.

**(d) Tiêu chí “điểm mà một vòng giữ nguyên” (s01-10)**
- Ý tưởng: điểm dùng để chia phải trùng với điểm nhận được.
- Thấy trên trang: A đi ¼ → 3/8 → 5/16, vẫn còn đổi.
- **Số 5/16 ra từ đâu: không rút ra được từ trang chiếu (s01-10).** Vòng 2 không được vẽ hay tính.
- **Vì sao “còn đổi” dẫn tới “cần điểm giữ nguyên”, và làm sao tìm được điểm đó: không rút ra được từ trang chiếu (s01-10).** Trang chỉ có một câu kết luận, không có lời dẫn sang mạch 2.

**(e) Tính một vòng trên cụm MapReduce (s01-11, s01-12)**
- Ở đây mới chỉ có bài toán: đầu vào, đầu ra, giới hạn mỗi tác vụ ≤ B_max.
- **Vì sao bộ nhớ là “hai véc-tơ”: không rút ra được từ trang chiếu (s01-11).** Sinh viên phải tự đoán đó là véc-tơ cũ và véc-tơ mới.
- **Một vòng chia điểm liên quan gì tới “ma trận” trên s01-12: không rút ra được từ trang chiếu (s01-12).** Trang không nói một vòng chia điểm chính là nhân ma trận với véc-tơ (Thuật toán 02.27), dù s01-02 có nhắc tới thuật toán này.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| rᵢ ≥ 0, Σᵢ rᵢ = 1 (s01-06) | Điểm không âm, cả web có tổng điểm bằng 1, như một quỹ điểm cố định. | Vì sao tổng phải bằng 1 (để điểm so được giữa các vòng, và một vòng không làm mất hay sinh thêm điểm): không có ở s01-06. Đến s01-09 mới có “tổng vẫn 1”. |
| zᵢ = Σ_{j→i} r_j / d_j (s01-09) | r_j là điểm hiện có của trang nguồn j. Chia cho d_j (số liên kết ra của j) được phần mỗi liên kết mang đi. Cộng các phần trên mọi trang j trỏ tới i được điểm mới của i. | Tên “zᵢ = điểm mới” chỉ có ở nhãn nhỏ trong hình. Cách đọc “j→i” (cộng trên các trang trỏ tới i) không viết bằng lời, phải đoán từ z_A. |
| ‖x‖₁ = Σᵢ \|xᵢ\| (s01-02) | Tổng trị tuyệt đối các thành phần. | Đo cái gì và dùng làm gì: không rút ra được từ trang chiếu (s01-02). Mạch 1 không dùng nó. |
| 16n (s01-11) | Kích thước của hai véc-tơ điểm. | Hệ số 16 = 2 véc-tơ × 8 byte: không rút ra được tại s01-11. Dòng “8 byte mỗi số” chỉ có ở hình s01-12. |
| 8·10¹⁸ và tỷ lệ 10⁻⁸ (s01-12) | Ma trận đặc n×n và tỷ lệ ô khác 0. | Phép tính 8n² và m/n² = 10¹⁰/10¹⁸ không ghi. Sinh viên tự suy được nếu nhớ n và m ở s01-05. |
| B_max (s01-11, s01-12) | Trần bộ nhớ một tác vụ. | Giá trị 4·10⁹ không hiện trên ảnh s01-12; vạch chỉ ghi “B_max: giả sử”. Sinh viên không đọc được vạch cách thanh “hai véc-tơ” bao xa. |

**Những chỗ cần sửa trước hết:**
- s01-06: đầu ra chưa có tiêu chí.
- s01-07, s01-09: chưa cho thấy chia điểm chống được trang giả.
- s01-10: thiếu vòng 2 và bước nhảy sang “điểm giữ nguyên”.
- s01-11: thiếu lý do “hai véc-tơ” và lý do bài toán là “một vòng”.
- s01-12: vạch B_max không có số; không nói vì sao có ma trận.

---

## Kiểm trình tự (NT-DSFA-14)

Mạch 1 là mạch mở đầu. Với mỗi bài toán, nó chỉ cần đi đủ ba bước bài toán → ví dụ → ứng dụng. Ý tưởng, mã giả và đánh giá thuộc các mạch 2–5. Mạch 1 không có mã giả, đúng quy tắc.

| Bài toán | Bước | Trang | Nhận xét |
|---|---|---|---|
| 1. Xếp hạng | Bài toán | s01-06 | Có đầu vào, đầu ra, mô hình. **Đầu ra thiếu tiêu chí.** |
| | Ví dụ | s01-07, s01-08, s01-09 | Tốt: phản ví dụ, câu hỏi trắc nghiệm, lời giải. |
| | Ứng dụng | s01-10 | Có, nêu một lần. **Nằm chung trang với “một vòng chưa đủ”.** |
| 2. Một vòng trên đồ thị lớn | Bài toán | s01-11 | Có. Trang toàn chữ. |
| | Ví dụ + ứng dụng | s01-12 | Có, ứng dụng nêu một lần (Spark GraphX). |
| (cả mạch) | Bài tập cuối mạch | — | **Không có.** |

Các chỗ lệch trình tự:

1. **Một phần định nghĩa bài toán nằm sau ứng dụng (s01-06 → s01-10).** Tiêu chí “r giữ nguyên qua một vòng” làm cho bài toán 1 trở nên xác định, nhưng nó chỉ xuất hiện ở kết luận s01-10, chung trang với ứng dụng. s01-06 hiện để ngỏ đầu ra, nên mọi phân phối đều là đáp án.
2. **Quy tắc chia điểm (s01-07, s01-09) là mô hình của bài toán nhưng được trình bày như kết luận của ví dụ.** Đi theo hướng này thì chấp nhận được (ví dụ dẫn tới mô hình). Tuy vậy cần một chỗ phát biểu lại bài toán đầy đủ ngay sau ví dụ, trước ứng dụng.
3. **s01-10 gộp hai việc khác bản chất.** Chữ là phần tiếp của ví dụ (vòng 2, điểm cố định), còn hình là ứng dụng. Tiêu đề có dấu “;” nối hai ý. Sinh viên nhìn hình đường ống mà không thấy liên quan gì đến dòng ¼ → 3/8 → 5/16.
4. **Dùng khái niệm trước khi định nghĩa (s01-12).** Tiêu đề và hình nói “ma trận”, nhưng ma trận liên kết đến s02-01 mới được định nghĩa. Mạch 1 cũng không nói một vòng chia điểm là nhân ma trận với véc-tơ.
5. **Không có bài tập cuối mạch.** Câu hỏi s01-08 nằm giữa mạch và chỉ kiểm một phép chia.
6. **Số liệu không khớp giữa các mạch.** s01-12 ghi “web cần cỡ 50 vòng”, còn s03-12, s04-00, s06-00 ghi 118 vòng. Sinh viên sẽ hỏi số nào đúng. Cần ghi rõ: thực tế cỡ 50 vòng; cận bảo đảm cho mọi đồ thị là 118 vòng (mạch 3).

---

## Góp ý theo trang

**lec03-s01-02.** Bỏ ‖x‖₁ khỏi trang này, chuyển về s02-04 hoặc s02-05 (chỗ định nghĩa Δ = ĐỘ-THAY-ĐỔI). Mạch 1 không dùng ký hiệu này, đặt ở đây chỉ thêm gánh nhớ. Không đổi số trang.

**lec03-s01-03 + lec03-s01-04: gộp thành một trang “Mục tiêu và nội dung”.** Bảng hai cột:
- Cột trái: 7 mục nội dung.
- Cột phải: mục tiêu học tập tương ứng (mục 2 ↔ mục tiêu 1, 2, 3; mục 3 ↔ 3, 4, 5; mục 4 ↔ 6; mục 5 ↔ 7).

Sinh viên thấy luôn mỗi mục giải quyết mục tiêu nào. Trang được giải phóng dùng cho đề xuất ở s01-10.

**lec03-s01-05.** Thêm một dòng dưới khung câu hỏi: “Một truy vấn khớp hàng triệu trang; người đọc chỉ xem vài kết quả đầu, nên cần thứ tự.” Dòng này trả lời câu “vì sao” ngay từ đầu.

**lec03-s01-06.**
- Sửa dòng đầu ra thành: “véc-tơ điểm r, một phân phối, **sao cho trang được các trang điểm cao trỏ tới thì điểm cao**. Tiêu chí chính xác lập ở s01-10.” Bài toán có hướng ngay mà không lộ trước công thức.
- Trên hai thẻ, ghi lý do thành chữ: “chữ: chủ trang nhồi từ khóa được” và “liên kết: phải do người khác đặt, khó giả hơn”.

**lec03-s01-07: nối mỗi lỗi với cách sửa, và đừng hứa quá.**
- Bấm 1: viền đậm B→A (nhãn “B trỏ 2 trang → ½ phiếu”) và C→A (nhãn “C trỏ 1 trang → cả phiếu”). Thêm dòng chữ: “Phiếu của C đáng gấp đôi phiếu của B, nên chia cho bậc ra nguồn.”
- Bấm 2: dưới cụm giả ghi “mỗi trang giả = 1 phiếu, ngang trang thật”. Thêm dòng: “Phiếu nên nặng theo điểm nguồn; trang giả không ai trỏ thì điểm thấp.”
- Bấm 3: thay câu kết luận bằng bảng hai dòng:

  | Lỗi | Sửa |
  |---|---|
  | chia đôi = dồn hết | chia cho bậc ra nguồn |
  | phiếu giả = phiếu thật | nhân với điểm nguồn |

- Lưu ý nội dung: với bước dịch chuyển ở mạch 3, mỗi trang giả vẫn có tối thiểu (1−β)/n. Vì vậy cụm 10⁶ trang giả vẫn đẩy X lên cao (MMDS 5.4 gọi là spam farm). Nên nói “PageRank làm thao túng tốn hơn, không chặn hẳn” thay vì ngầm hứa rằng chia điểm giải quyết xong thao túng.

**lec03-s01-08.** Câu “Mỗi trang chia đều ¼ cho các trang nó trỏ tới” đọc được thành “gửi ¼ cho mỗi trang”, và như vậy đáp án là (D). Sửa thành: “Mỗi trang **có điểm ¼**, chia đều cho các trang nó trỏ tới; điểm mới của một trang = tổng phần nó nhận.”

**lec03-s01-09.**
- Ghi ngay dưới công thức: “zᵢ: điểm mới của i; cộng trên các trang j trỏ tới i.”
- Ở lời giải bấm 1, viết luôn “¼ : 3 = 1/12”.
- Thêm một dòng đối chiếu ở bấm 5: “Đếm liên kết vào: đồng hạng → chia điểm: A vượt lên vì C dồn hết cho A.” Câu này khép lại vấn đề nêu ở s01-07.
- Hình đã tốt: chia tại nguồn, cộng tại đích, nhãn “gấp đôi”. Nên đồng bộ thứ tự hiện:
  - Bấm 2: hiện nhãn trên các cạnh.
  - Bấm 3–4: hiện các ô điểm tại đích.

**lec03-s01-10: tách làm hai trang** (lấy chỗ từ trang gộp s01-03 + s01-04).

- **s01-10a “Một vòng chưa đủ: phát biểu đầy đủ bài toán”.**
  - Hình 1: hai bản đồ thị bốn trang đặt cạnh nhau.
    - Trái, vòng 1 (giữ như s01-09, làm mờ).
    - Phải, vòng 2: cạnh B→A ghi (5/24)/2 = 5/48, cạnh C→A ghi 5/24 = 10/48, ô A ghi 15/48 = 5/16. Ô B ghi 1/8 + 5/48 = 11/48.
  - Hình 2: bên dưới, một dải nhỏ cho cụm giả.
    - Vòng 1: mỗi trang giả nhận 0 (không ai trỏ); X nhận 10⁶/n.
    - Vòng 2: trang giả còn 0 để chia, X không nhận gì từ chúng.
    - Chú thích: “dùng điểm cũ thì phiếu giả còn nặng; phải dùng điểm đã nhất quán.”
  - Kết luận, hiện dần:
    1. “Điểm đem chia phải bằng điểm nhận được.”
    2. **Bài toán đầy đủ:** tìm phân phối r với rᵢ = Σ_{j→i} r_j/d_j cho mọi i.
    3. Ba câu hỏi để ngỏ: có tồn tại không, có duy nhất không, tính thế nào. Ghi dẫn “→ mạch 2, 3”.

  Trang này lấp đúng ba chỗ “không rút ra được” ở s01-06, s01-09 và s01-10, đồng thời đưa phần định nghĩa bài toán về trước ứng dụng.

- **s01-10b “Ứng dụng: PageRank trong hệ thống thật”.** Giữ hình đường ống, thêm chú thích để thấy vai trò của thuật toán:
  - Trên mũi tên PageRank: “tính trước cho cả web, ngoại tuyến, cập nhật định kỳ (mạch 4–5)”.
  - Trên ô xếp hạng: “lúc truy vấn chỉ tra bảng r, rồi trộn với độ khớp từ”.
  - Hộp NetworkX, Neo4j: thêm một ví dụ cụ thể, như “bài báo ảnh hưởng trong mạng trích dẫn”.
  - Có thể đặt bảng r của bốn trang làm “bảng tra” nhỏ cạnh ô xếp hạng để nối với ví dụ.

**lec03-s01-11: thêm hình, trang hiện toàn chữ.**
- Hình trái: một hộp “tác vụ” có vạch B_max. Bên trong là hai thanh r cũ (8n) và r mới (8n), chú thích “đọc điểm cũ để chia, ghi điểm mới để cộng (như s01-09); 2 × 8 byte × n = 16n”.
- Hình phải: cụm máy với Map → Reduce, mũi tên ghi I và H.
- Thêm một dòng: “PageRank lặp nhiều vòng, mỗi vòng là một công việc MapReduce, nên bài toán con là một vòng.”

**lec03-s01-12.**
- Ghi số trên vạch: “B_max = 4·10⁹ (giả sử)”.
- Ghi phép tính cạnh các con số: 8n² = 8·10¹⁸; m/n² = 10¹⁰/10¹⁸ = 10⁻⁸; lưới bốn trang là 8/16.
- Thêm một dòng nối: “Cột j: trang j chia 1/d_j. Một vòng chia điểm = nhân ma trận này với r, như Thuật toán 02.27 (định nghĩa ở s02-01).” Có thể hiện giá trị 1/3 ở cột A theo lượt bấm để gắn với s01-09.
- Sửa “web cần cỡ 50 vòng” thành “thực tế cỡ 50 vòng; cận bảo đảm cho mọi đồ thị: 118 (mạch 3)”.
- Thêm một câu tự kiểm làm bài tập cuối mạch, không tốn trang: “Với B_max = 4·10⁹, hai véc-tơ vừa một tác vụ khi n tối đa bao nhiêu?” (đáp án 2,5·10⁸).

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, các mạch 1–6 có 12 + 13 + 14 + 12 + 12 + 8 = 71 trang, dưới trần 72. Đề xuất trên giữ nguyên tổng:

| Thay đổi | Số trang |
|---|---|
| Tách s01-10 thành s01-10a và s01-10b | +1 |
| Gộp s01-03 với s01-04 | −1 |
| **Tổng** | **0, vẫn 71** |

Các đề xuất còn lại đều sửa trên trang có sẵn.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7 |
