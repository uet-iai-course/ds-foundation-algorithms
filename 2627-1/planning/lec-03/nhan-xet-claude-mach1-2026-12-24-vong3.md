# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank: mô hình và tính toán", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `378d244`; 13 trang (lec03-s01-01, lec03-s01-02, lec03-s01-03, lec03-s01-04, lec03-s01-05, lec03-s01-06, lec03-s01-07, lec03-s01-08, lec03-s01-09, lec03-s01-10, lec03-s01-11, lec03-s01-12, lec03-s01-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "PageRank: mô hình và tính toán" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec03-s01-01, lec03-s01-02, lec03-s01-03, lec03-s01-04, lec03-s01-05, lec03-s01-06, lec03-s01-07, lec03-s01-08, lec03-s01-09, lec03-s01-10, lec03-s01-11, lec03-s01-12, lec03-s01-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa lần 3: Mạch 1 "PageRank: mô hình và tính toán", Bài 03 (lec03-s01-01 → lec03-s01-13)

**Tóm tắt.** Lần sửa này nhỏ. Bốn chỗ đã sửa và sửa tốt:
- lỗi đề bài ở lec03-s01-08;
- trần $B_{\max}$ đã có số ở s01-12 và s01-13;
- ô ma trận ở s01-13 đã ghi giá trị;
- nhãn trên thang byte ở s01-13 không còn bị đường đứt cắt.

Các chỗ hổng lớn ở lec03-s01-10 vẫn còn nguyên: vì sao một vòng chưa đủ, X được bao nhiêu điểm, vai trò của $\sum r_i=1$, và câu dẫn sang mạch 2. Bài toán 2 vẫn thiếu ứng dụng. Mạch vẫn chưa có bài tập cuối mạch.

---

## Kể lại như sinh viên

*Chỉ dựa vào chữ và ảnh trên 13 trang, cùng những gì đã học ở các bài trước (Thuật toán 02.27).*

### 1. Ý đồ của phần này

Web có $10^9$ trang và khoảng $10^{10}$ liên kết. Phần này hỏi hai câu: chấm điểm mỗi trang chỉ từ liên kết thế nào, và tính các điểm đó thế nào khi một máy không giữ nổi đồ thị và các véc-tơ điểm (s01-05). Phần này đi qua các bước sau:
- Chọn liên kết vào thay cho chữ trong trang (s01-06).
- Đếm liên kết vào thì hỏng ở hai chỗ, nên mỗi liên kết phải mang điểm nguồn chia cho bậc ra của nguồn (s01-07 → s01-09).
- Một vòng chia điểm chưa đủ, nên ta đòi điểm đem chia bằng điểm nhận được (s01-10).
- Bộ điểm này là một tín hiệu của máy tìm kiếm (s01-11).
- Bài toán thứ hai là tính một vòng trên đồ thị một tỷ trang bằng MapReduce. Ma trận đặc quá lớn nên chỉ lưu cạnh, nhưng hai véc-tơ vẫn vượt $B_{\max}=4\cdot10^9$ (s01-12, s01-13).

Chỗ còn hổng:
- **Vì sao cần xếp hạng?** Không rút ra được từ trang chiếu (lec03-s01-05). Lý do chỉ hiện ra ở đường ống truy vấn của s01-11.
- **Vì sao bài toán 2 chỉ hỏi "một vòng"?** Chỉ rút ra được một phần (lec03-s01-12, lec03-s01-13). Sinh viên phải tự ghép "mỗi vòng một công việc MapReduce" (s01-12) với "thực tế cỡ 50 vòng" (s01-13).

### 2. Các phương pháp xuất hiện

**(a) Chấm theo chữ trong trang (bị loại, s01-06)**
- Ý tưởng: xem trang tự viết gì về mình.
- Vì sao loại: thẻ ghi "chủ trang tự viết", nên sinh viên đoán được rằng chủ trang có thể tự khen. Gần như rút ra được.

**(b) Đếm liên kết vào (s01-07)**
- Ý tưởng: càng nhiều trang trỏ tới thì càng quan trọng.
- Cách làm: đếm mũi tên vào mỗi trang rồi xếp theo số đó.
- Khác (a): liên kết do trang khác đặt.
- Hỏng ở hai chỗ, đều rút ra được:
  - Bốn trang đều có 2 liên kết vào nên đồng hạng, dù B "chia đôi" còn C "dồn hết" cho A.
  - $10^6$ trang giả trỏ vào X thì X đứng đầu.

**(c) Một vòng chia điểm (s01-08 → s01-09)**
- Ý tưởng: mỗi trang chia đều điểm mình đang có cho các trang nó trỏ tới; điểm mới của một trang là tổng các phần nó nhận.
- Cách làm:
  1. Mỗi trang lấy điểm hiện có chia cho số liên kết ra.
  2. Gửi một phần theo mỗi liên kết.
  3. Tại mỗi trang đích, cộng các phần nhận được.
- Ví dụ: xuất phát mỗi trang ¼. Sau một vòng, A được 3/8 và đứng hạng 1; B, C, D mỗi trang 5/24. Tổng vẫn 1.
- Câu đề ở s01-08 nay đã rõ: "Mỗi trang có điểm ¼, chia đều…". Đáp án (A) là duy nhất.
- Khác (b): phiếu có trọng số. Nhãn "gấp đôi" trên cạnh C→A cho thấy phiếu của C nặng gấp đôi phiếu của B.
- Giải được lỗi "chia đôi = dồn hết": rút ra được từ s01-09 (nhãn "hạng 1", "đồng hạng", "gấp đôi").
- Giải được lỗi trang giả: chỉ rút ra được một nửa.
  - s01-10 nói "trang giả: điểm 0 sau vòng 1, không gửi gì cho X".
  - **Điểm của X sau vòng 1 thì không rút ra được từ trang chiếu (lec03-s01-10).** Thực ra sau vòng 1, X nhận $10^6\cdot10^{-9}=10^{-3}$, gấp $10^6$ lần điểm trung bình, nên vẫn đứng đầu. Không trang nào cho thấy rằng *một* vòng chưa chống được thao túng.

**(d) Bộ điểm tự nhất quán (s01-10)**
- Ý tưởng: điểm đem chia phải bằng chính điểm nhận được.
- Cách thấy: vòng 2 được vẽ đủ số trên từng cạnh (1/8, 5/48, 5/24, 5/48). A đi 3/8 → 5/16, còn B, C, D đi 5/24 → 11/48. Sinh viên tự kiểm được từng số.
- Khác (c): (c) chia một bộ điểm giả định; (d) đòi bộ điểm chia ra và bộ điểm nhận về trùng nhau.
- **Vì sao "còn đổi" buộc phải đòi điểm tự nhất quán: chỉ rút ra được một phần (lec03-s01-10).** Trang không nói ý then chốt: điểm ¼ ban đầu chỉ là giả định, nên kết quả một vòng phụ thuộc giả định đó. Bộ điểm "đúng" phải là bộ thôi đổi khi chia thêm một vòng.
- **Có bộ điểm như vậy không, có một hay nhiều, tìm thế nào: không rút ra được từ trang chiếu (lec03-s01-10).** Không có câu dẫn sang mạch 2.

**(e) Tính một vòng trên đồ thị lớn (s01-12, s01-13)**
- Mạch này mới có bài toán, chưa có phương pháp.
- Rút ra được:
  - $B_{\max}=4\cdot10^9$ byte.
  - Hai véc-tơ chiếm $16n=1{,}6\cdot10^{10}$ byte, nên vượt $B_{\max}$.
  - Ma trận đặc chiếm $8\cdot10^{18}$ byte.
  - Ô khác 0 của ma trận bốn trang mang $1/d_j$ của cột nguồn; "8/16 ô" khác 0.
  - "Một vòng là nhân ma trận này với $r$".
- **Vì sao cạnh thì "đọc dần" được còn hai véc-tơ phải nằm trong bộ nhớ: không rút ra được từ trang chiếu (lec03-s01-13).** Đây là lý do khiến bài toán 2 khó; nếu thiếu nó, câu "hai véc-tơ vẫn vượt" chỉ là một phép so sánh số.
- **Hệ thống thật nào làm việc này: không rút ra được từ trang chiếu (lec03-s01-13).** Tiêu đề trang có chữ "ứng dụng", nhưng trang không nêu hệ thống nào.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| $\lVert x\rVert_1=\sum_i\lvert x_i\rvert$ "(độ lệch)" (s01-02) | Cộng trị tuyệt đối mọi thành phần. | Lệch giữa cái gì với cái gì, và dùng để làm gì: **không rút ra được từ trang chiếu (lec03-s01-02)**. Mạch 1 không dùng công thức này. |
| $z_i=\sum_{j\to i}r_j/d_j$ (s01-09) | (1) $r_j$: điểm hiện có của nguồn $j$. (2) $d_j$: số liên kết ra của $j$. Thương của hai số là phần một liên kết mang đi. Cộng trên mọi $j$ trỏ tới $i$ được điểm mới của $i$. | Gần đủ. "$z_i$ = điểm mới" chỉ có ở nhãn nhỏ "điểm mới" trong hình. Nghĩa "$j\to i$" đọc được nhờ ngoặc B, C dưới $z_{\mathrm A}$. |
| $r_i=\sum_{j\to i}r_j/d_j\ \forall i$ (s01-10) | Mỗi trang có đúng bằng tổng phần nó nhận, cùng lúc cho mọi trang. | Chỉ rút ra được một phần (lec03-s01-10). Trang không nói rằng $r$ là ẩn ở cả hai vế, nên đây là hệ $n$ phương trình chứ không phải công thức tính. Công thức chỉ khác công thức $z$ ở s01-09 một chữ cái, nên sinh viên dễ đọc nhầm thành "tính lại $z$". |
| $\sum_i r_i=1$ (s01-10) | Tổng điểm bằng 1. | Vì sao phải ghi thêm điều này: **không rút ra được từ trang chiếu (lec03-s01-10)**. Không có nó thì $r=0$ và mọi bội của một nghiệm đều thỏa. s01-09 lại nói "tổng vẫn 1" như điều tự nhiên. |
| $B_{\max}=4\cdot10^9$, "dưới $16n$ của $r$ cũ và mới" (s01-12) | Mỗi tác vụ giữ tối đa 4 tỷ byte, ít hơn chỗ cần cho hai véc-tơ. | Nay đủ số. Phép tách $16=2\times8$ chỉ ghép được khi đọc thêm "8 byte mỗi số" ở góc dưới s01-13. |
| $m/n^2=10^{-8}$; $8\cdot10^{18}$ (s01-13) | Tỷ lệ ô khác 0; cỡ ma trận đặc. | Tự suy được từ s01-05. Phép tính $10^{10}/10^{18}$ và $8n^2$ không ghi ra. "8/16 ô" của bốn trang (tỷ lệ ½) chưa được đặt cạnh $10^{-8}$ để so. |

**Những chỗ cần sửa trước hết:**
1. **s01-10:** vì sao một vòng chưa đủ (giả định ban đầu, số liệu của X); vai trò của $\sum r_i=1$; câu dẫn sang mạch 2.
2. **s01-13:** vì sao hai véc-tơ phải nằm trong bộ nhớ; ứng dụng của bài toán 2.
3. **s01-05:** vì sao cần xếp hạng.

---

## Đề xuất lần trước: đã làm đến đâu

| Đề xuất (trang) | Đã làm? | Đánh giá |
|---|---|---|
| s01-08: sửa câu "chia đều ¼" | **Có** | Tốt. "Mỗi trang có điểm ¼, chia đều cho các trang nó trỏ tới" chỉ còn một cách hiểu. Lỗi nhỏ: chữ "tới." rơi xuống dòng riêng; nên nới cột chữ. |
| s01-12: ghi số $B_{\max}$ | **Có, một phần** | Đã có $4\cdot10^9$. Phần "$16n$ = 2 véc-tơ × 8 byte × $10^9$" chưa có, và câu "tác vụ giữ… dưới $16n$…" đọc còn vấp. |
| s01-13: ghi số trên vạch $B_{\max}$ | **Có** | Nhãn "$B_{\max}=4\cdot10^9$" rõ. |
| s01-13: dời nhãn khỏi đường đứt | **Có** | Nhãn "ma trận đặc", "hai véc-tơ" nay nằm bên phải đường đứt. |
| s01-13: giá trị $1/d_j$ trong ô đen, chú thích cột | **Có, phần lớn** | Ô ghi 1/3, 1/2, 1; chú thích "cột j: 1/d_j"; thêm "8/16 ô" là điểm tốt. Số hiện ngay, không theo lượt bấm. Chưa có câu nối "đúng số trên cạnh ở s01-09". |
| s01-13: ghi phép tính $8n^2$, $10^{10}/10^{18}$ | Không | |
| s01-13: khôi phục ứng dụng (Spark GraphX, Pregel) | **Không** | Hồi quy của lần trước vẫn còn; tiêu đề vẫn hứa "ứng dụng". |
| s01-13: "50 vòng" kèm ghi chú cận bảo đảm ở mạch 3 | Không | |
| s01-12: thêm hình vào nửa trang trống | Không | Nửa trên trang vẫn trống. |
| s01-11: ngoại tuyến, tra bảng, ví dụ cụ thể thay "NetworkX, Neo4j" | Không | |
| s01-10: hình hiện dần, dải hình cụm giả, chú giải hệ phương trình, câu hỏi để ngỏ, chú thích về dịch chuyển | **Không** | Trang giữ nguyên. Theo `mach.md`, hình vẫn chỉ một lớp, nên 5/16 lộ ra trước khi tính. |
| s01-09: sửa bố cục tràn, lời giải "¼ : 3", chú giải $z_i$, dòng đối chiếu với s01-07 | **Không** | Tiêu đề vẫn bị đẩy sát mép trên. Chữ "1." của câu trực quan vẫn rơi xuống dòng riêng, sát mũi tên dưới. |
| s01-07: nhãn ½ phiếu / cả phiếu, hai dòng "lỗi → sửa" | Không | |
| s01-06: lý do trên hai thẻ, chỉ dẫn tới s01-10 | Không | |
| s01-05: câu "vì sao cần thứ tự" | Không | |
| s01-02: chuyển hoặc giải thích $\lVert x\rVert_1$ | Không | |
| Gộp s01-03 với s01-04 | Không | Tổng vẫn 72 trang, đúng bằng trần. |
| Trang bài tập cuối mạch | Không | |

Khoảng 5 trên 25 đề xuất đã làm, đều ở s01-08, s01-12 và s01-13, đều là sửa số liệu và nhãn, và làm tốt. Các đề xuất về *lý do* (s01-05, s01-10, s01-13) và về hình hiện dần (s01-10, s01-12) chưa làm. Đây lại là những chỗ quyết định sinh viên có kể lại được ý đồ hay không.

---

## Kiểm trình tự (NT-DSFA-14)

Mạch 1 là mạch mở đầu. Mỗi bài toán ở đây đi bài toán → ví dụ → ứng dụng. Tính chất, ý tưởng, mã giả, cài đặt và đánh giá thuộc mạch 2–5: mạch 2 có LẶP-LŨY-THỪA, mạch 4 có MỘT-VÒNG-MAPREDUCE. Mạch 1 không có mã giả và không có đoạn mã là đúng quy tắc.

| Bài toán | Bước | Trang | Nhận xét |
|---|---|---|---|
| 1. Xếp hạng theo liên kết | Bài toán | s01-06 | Có; đầu ra có hướng nhưng chưa chính xác. |
| | Ví dụ | s01-07 → s01-10 | Tốt: phản ví dụ, câu hỏi, lời giải, vòng 2. |
| | Ứng dụng | s01-11 | Có, nêu đúng một lần. |
| 2. Một vòng trên đồ thị lớn | Bài toán | s01-12 | Có, toàn chữ. |
| | Ví dụ | s01-13 | Có, nay có số trong ô ma trận. |
| | Ứng dụng | — | **Thiếu.** |
| (cả mạch) | Bài tập cuối mạch | — | **Thiếu.** Mạch 2–5 đều có trang bài tập (s02-12, s03-13, s04-11, s05-11). |

Các chỗ lệch trình tự:
1. **Bài toán 1 được phát biểu chính xác trong một trang "Ví dụ" (s01-10).** Đi từ ví dụ tới mô hình thì chấp nhận được. Nhưng tiêu đề "Ví dụ: một vòng chưa đủ" che mất việc trang này chốt bài toán, và s01-06 không chỉ tới đó.
2. **Bài toán 2 thiếu ứng dụng thực tế.** Tiêu đề s01-13 vẫn ghi "Ví dụ và ứng dụng".
3. **Một tính chất được khẳng định trước phần tính chất, không có điều kiện (s01-10).** Câu "trang giả… không gửi gì cho X" là một tính chất chống thao túng. Nó chỉ đúng với mô hình chưa có dịch chuyển, và chỉ từ vòng 2 trở đi. Mạch 3 (s03-06) nói "mỗi trang nhận ≥ (1−β)/n", nên trang giả vẫn gửi cho X.
4. **"Ma trận" được dùng trước khi định nghĩa.** s01-13 vẽ đủ $M_0$, kể cả giá trị $1/d_j$, trong khi định nghĩa ở s02-01 với cùng số liệu. Cần một chỉ dẫn "(ma trận liên kết: mạch 2)" để s02-01 không thành lặp lại.
5. **Không có bài tập cuối mạch.**
6. **Không có móc sang phần tính chất (mạch 2–3).** s01-10 dừng ở hệ phương trình, không nêu câu hỏi tồn tại, duy nhất, cách tính.
7. **Hình chưa hiện dần theo lượt bấm** ở s01-10 (một lớp hình, lộ kết quả 5/16) và s01-13 (hình tĩnh).

---

## Góp ý theo trang

**lec03-s01-02.** Bỏ $\lVert x\rVert_1$ khỏi trang này; định nghĩa ngay tại s02-05 (ĐỘ-THAY-ĐỔI). Nếu giữ lại, viết: "$\lVert r'-r\rVert_1$: tổng lệch giữa hai véc-tơ điểm, dùng để dừng (mạch 2)".

**lec03-s01-03 + lec03-s01-04: gộp thành "Mục tiêu và nội dung".**
- Dùng bảng hai cột: mục nội dung ↔ mục tiêu.
- Thêm một mục tiêu của chính mạch 1, vì hiện không mục tiêu nào ứng với nó: "Giải thích vì sao điểm một trang lấy từ điểm trang trỏ tới, chia bậc ra".
- Trang được giải phóng dùng cho bài tập cuối mạch.

**lec03-s01-05.** Thêm một dòng dưới khung: "Một truy vấn khớp hàng triệu trang; người dùng chỉ đọc khoảng mười kết quả đầu, nên cần thứ tự." Sau đó s01-11 chỉ cần nhắc lại.

**lec03-s01-06.**
- Thẻ ✗: "chủ trang tự viết: tự khen, nhồi từ khóa được". Thẻ ✓: "trang khác đặt: khó tự tạo".
- Cuối dòng đầu ra, thêm "(phát biểu chính xác: s01-10)".

**lec03-s01-07.**
- Bấm 1: thêm nhãn số trên hai cạnh vào A: "B trỏ 2 trang → ½ phiếu", "C trỏ 1 trang → cả phiếu".
- Bấm 3: thay câu kết luận gộp bằng hai dòng ghép lỗi với cách sửa:
  - "chia đôi = dồn hết → chia cho bậc ra nguồn";
  - "phiếu giả = phiếu thật → nhân với điểm nguồn".

**lec03-s01-08.** Nới cột chữ hoặc thu cỡ để câu đề không còn chữ "tới." rơi xuống dòng riêng.

**lec03-s01-09.**
- Sửa tràn trang: rút câu trực quan thành "Trực quan. Mỗi trang chia hết điểm cũ: tổng vẫn 1." hoặc đặt $z_{\mathrm B}$ cạnh $z_{\mathrm A}$ trên cùng một dòng.
- Bấm 1: "(A): ¼ : 3 = 1/12, vì A trỏ 3 trang".
- Thêm chú giải dưới công thức: "$z_i$: điểm mới của $i$".
- Bấm 5: thêm dòng đối chiếu "Đếm liên kết vào: đồng hạng → chia điểm: A hạng 1 vì C dồn hết cho A." Dòng này khép lại lỗi thứ nhất nêu ở s01-07.

**lec03-s01-10 (ưu tiên cao nhất).** Thứ tự bấm đề xuất, không thêm trang:
- **Bấm 1.** Hình chỉ hiện $r^1$ ở mỗi nút (3/8; 5/24); dòng "A qua hai vòng: ¼ → 3/8 → ?".
- **Bấm 2.** Hiện số trên cạnh (chia tại nguồn); hiện công thức $z_{\mathrm A}$.
- **Bấm 3.** Hiện điểm mới (3/8 → 5/16, 5/24 → 11/48) và chữ "còn đổi".
- **Bấm 4.** Thay dòng chữ về trang giả bằng một bảng nhỏ hai cột, $n=10^9$, xuất phát đều:

  | | vòng 1 | vòng 2 |
  |---|---|---|
  | mỗi trang giả | $10^{-9}$ (giả định) | 0 (không ai trỏ) |
  | X nhận từ cụm | $10^6\cdot10^{-9}=10^{-3}$: vẫn đứng đầu | 0 |

  Chú thích dưới bảng: "kết quả một vòng phụ thuộc điểm giả định ban đầu".
- **Bấm 5.** Viết lại kết luận để nối thẳng với "còn đổi": "Kết luận: cần bộ điểm *không đổi* sau một vòng: điểm đem chia = điểm nhận được." Giữ hệ phương trình. Tô $r_i$ vế trái và $r_j$ vế phải cùng một màu. Thêm hai chú giải ngắn:
  - (1) "ẩn ở cả hai vế: $n$ phương trình, không phải công thức tính";
  - (2) "$\sum r_i=1$: loại $r=0$ và các bội".
- **Bấm 6.** "Còn ngỏ: có $r$ như vậy không? một hay nhiều? tính thế nào? → mạch 2, 3."
- **Chú thích nhỏ cuối trang:** "Chưa có dịch chuyển. Mạch 3: mỗi trang nhận ≥ (1−β)/n, nên cụm giả vẫn đẩy X lên; PageRank làm thao túng tốn hơn chứ không chặn hẳn."
- Lỗi vẽ nhỏ: nhãn "5/24" trên cạnh C→A đang đè lên nét cạnh.

**lec03-s01-11.**
- Ghi trên mũi tên PageRank: "tính trước, ngoại tuyến, cập nhật định kỳ". Ghi trên ô xếp hạng: "lúc truy vấn: tra $r$, trộn với độ khớp từ".
- Thay hộp "NetworkX, Neo4j: xếp hạng nút" bằng một trường hợp cụ thể, ví dụ "mạng trích dẫn: bài báo được bài báo quan trọng trích".

**lec03-s01-12: dùng nửa trên đang trống để trả lời "vì sao một vòng".**
- **Hình 1, chuỗi vòng.** $r^0$ → [vòng] → $r^1$ → [vòng] → $r^2$ → … → $r^{50}$. Khối thứ hai viền đậm, nhãn "các vòng giống nhau: giải một vòng là đủ; thực tế cỡ 50 vòng". Chuyển câu "Thực tế cỡ 50 vòng" từ s01-13 sang đây.
- **Hình 2, khối viền đậm phóng to.** "đọc cạnh lần lượt" → "tra $r$ cũ theo nguồn" → "cộng vào $r$ mới theo đích". Bên cạnh là một hộp "tác vụ" chứa hai thanh "$r$ cũ $8n$" và "$r$ mới $8n$", với vạch đứt $B_{\max}$ cắt ngang.
- Viết lại dòng cuối: "Mỗi tác vụ giữ tối đa $B_{\max}=4\cdot10^9$ byte, ít hơn $16n=2\times8\times10^9$ byte của $r$ cũ và $r$ mới."

**lec03-s01-13.**
- Thêm một dòng lý do, thay chỗ dòng "Thực tế cỡ 50 vòng" đã chuyển sang s01-12: "Cạnh đọc tuần tự một lượt nên không cần giữ; $r$ cũ bị tra theo nguồn bất kỳ, $r$ mới bị cộng vào đích bất kỳ, nên cả hai phải nằm trong bộ nhớ."
- Khôi phục ứng dụng của bài toán 2, một dòng: "Hệ thống thật: Pregel, Spark GraphX chạy PageRank trên cụm; mỗi vòng là một bước đồng bộ, đồ thị chia cho nhiều máy."
- Dưới lưới, đặt hai tỷ lệ cạnh nhau: "bốn trang: 8/16 = ½ · một tỷ trang: $10^{-8}$". Cạnh thanh ma trận đặc, ghi "$8n^2$".
- Thêm "(ma trận liên kết: định nghĩa ở mạch 2)" cạnh tiêu đề lưới.
- Cho số trong ô đen hiện ở một lượt bấm. Kèm nhãn: "cột A: A chia 1/3, đúng số trên cạnh A ở s01-09".

**Trang mới lec03-s01-14 "Bài tập: một vòng và bộ nhớ"** (dùng trang được giải phóng nhờ gộp s01-03 với s01-04). Đáp án hiện theo lượt bấm.
1. Đồ thị bốn trang bỏ cạnh A→D. Từ ¼ mỗi trang, tính một vòng và xếp hạng.
   - Đáp án: A 3/8; B 1/4; C 1/4; D 1/8; tổng 1.
2. Với $B_{\max}=4\cdot10^9$ và 8 byte mỗi số, hai véc-tơ vừa một tác vụ khi $n$ tối đa bằng bao nhiêu?
   - Đáp án: $2{,}5\cdot10^8$, nhỏ hơn $10^9$ bốn lần. Câu này dẫn sang mạch 5.

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng hiện có 13 + 13 + 14 + 12 + 12 + 8 = **72 trang, đúng bằng trần**.

| Thay đổi | Số trang |
|---|---|
| Gộp lec03-s01-03 với lec03-s01-04 | −1 |
| Thêm lec03-s01-14 "Bài tập" | +1 |
| **Tổng** | **0, vẫn 72** |

Mọi đề xuất khác sửa trên trang có sẵn. s01-12 đang trống nửa trên nên có chỗ cho hai hình; câu "50 vòng" chuyển từ s01-13 sang s01-12 để nhường chỗ cho dòng lý do và dòng ứng dụng. Nếu không muốn thêm trang, đặt hai câu bài tập ở lượt bấm cuối của s01-13. Khi đó không cần gộp s01-03 với s01-04.

---

## Chấm điểm

Lần sửa này làm đúng và gọn các chỗ số liệu: lỗi đề ở s01-08, số $B_{\max}$, giá trị ô ma trận. Vì vậy "Liên kết ví dụ–toán" và "Từ lý thuyết đến thuật toán" nhích lên chút ít. Mục Kể lại vẫn còn nhiều chỗ "không rút ra được": s01-05, s01-10, s01-13. Ý 3 cũng chưa đủ: chưa nói vai trò của $\sum r_i=1$ và vì sao hệ phương trình có ẩn ở cả hai vế. Vì vậy ba tiêu chí có điều kiện chưa thể đạt 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
