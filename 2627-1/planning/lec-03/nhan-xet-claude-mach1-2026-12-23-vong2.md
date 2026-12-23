# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank: mô hình và tính toán", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d3e7583` cộng thay đổi chưa commit; 13 trang (lec03-s01-01, lec03-s01-02, lec03-s01-03, lec03-s01-04, lec03-s01-05, lec03-s01-06, lec03-s01-07, lec03-s01-08, lec03-s01-09, lec03-s01-10, lec03-s01-11, lec03-s01-12, lec03-s01-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản chỉnh sửa: Mạch 1 “PageRank: mô hình và tính toán”, Bài 03 (lec03-s01-01 → lec03-s01-13)

## Kể lại như sinh viên

*Chỉ dựa vào chữ và ảnh trên 13 trang, cùng những gì đã học ở Bài 02.*

### 1. Ý đồ của phần này

Web có 10⁹ trang và khoảng 10¹⁰ liên kết. Phần này hỏi hai câu: chấm điểm mỗi trang chỉ từ liên kết thế nào, và tính các điểm đó thế nào khi một máy không chứa nổi đồ thị và các véc-tơ điểm (lec03-s01-05). Phần này đi qua các bước sau:
- Chọn liên kết vào thay cho chữ trong trang (s01-06).
- Đếm liên kết vào thì hỏng ở hai chỗ, nên mỗi liên kết phải mang “điểm nguồn chia bậc ra nguồn” (s01-07 → s01-09).
- Một vòng chia điểm chưa đủ vì điểm còn đổi, nên ta cần bộ điểm mà điểm đem chia bằng điểm nhận được (s01-10).
- Bộ điểm này là một tín hiệu của máy tìm kiếm (s01-11).
- Bài toán thứ hai: tính một vòng bằng một công việc MapReduce. Ma trận đặc quá lớn, nên chỉ lưu cạnh, nhưng hai véc-tơ điểm vẫn vượt B_max (s01-12, s01-13).

Chỗ còn hổng:
- **Vì sao cần xếp hạng?** Không rút ra được từ trang chiếu (lec03-s01-05). Lý do chỉ hiện ra muộn, ở đường ống truy vấn của s01-11.
- **Vì sao bài toán 2 là “một vòng”?** Chỉ rút ra được một phần (lec03-s01-12, s01-13). Phải ghép “mỗi vòng một công việc MapReduce” với “thực tế cỡ 50 vòng” ở hai trang khác nhau mới đoán được.

### 2. Các phương pháp xuất hiện

**(a) Chấm theo chữ trong trang (bị loại, s01-06)**
- Ý tưởng: xem trang tự viết gì về mình.
- Vì sao loại: thẻ ghi “chủ trang tự viết”, nên đoán được rằng chủ trang có thể tự khen. Ý “nhồi từ khóa” không có trên trang. Gần như rút ra được.

**(b) Đếm liên kết vào (s01-07)**
- Ý tưởng: càng nhiều trang trỏ tới thì càng quan trọng.
- Cách làm: đếm số mũi tên vào mỗi trang rồi xếp theo số đó.
- Khác (a): liên kết do người khác đặt.
- Hỏng ở hai chỗ:
  - Bốn trang đều có 2 liên kết vào nên đồng hạng, dù B “chia đôi” còn C “dồn hết” cho A.
  - 10⁶ trang giả trỏ vào X thì X đứng đầu.

**(c) Một vòng chia điểm (s01-08 → s01-09)**
- Ý tưởng: mỗi trang chia đều điểm mình đang có cho các trang nó trỏ tới; điểm mới của một trang là tổng các phần nó nhận.
- Cách làm:
  1. Mỗi trang lấy điểm hiện có chia cho số liên kết ra.
  2. Gửi một phần theo mỗi liên kết.
  3. Tại mỗi trang đích, cộng các phần nhận được.
- Ví dụ: xuất phát mỗi trang ¼. Sau một vòng, A được 3/8 và đứng hạng 1; B, C, D mỗi trang 5/24. Tổng vẫn bằng 1.
- Khác (b): phiếu có trọng số. Phiếu của C “gấp đôi” phiếu của B.
- Giải được lỗi “chia đôi = dồn hết”: rút ra được từ s01-09 (nhãn “gấp đôi”, “hạng 1”, “đồng hạng”).
- Giải được lỗi trang giả: chỉ rút ra được một nửa. Dòng chữ ở s01-10 nói “trang giả: điểm 0 sau vòng 1, không gửi gì cho X”. **Điểm của X sau vòng 1 thì không rút ra được từ trang chiếu (lec03-s01-07, s01-10).** Thực ra sau vòng 1, X vẫn đứng đầu áp đảo, vì nhận 10⁶·10⁻⁹ = 10⁻³. Không hình nào cho thấy điều này, nên sinh viên không thấy rằng *chỉ một vòng* thì chưa chống được thao túng.

**(d) Bộ điểm tự nhất quán (s01-10)**
- Ý tưởng: điểm đem chia phải bằng chính điểm nhận được.
- Cách thấy: vòng 2 được vẽ đủ.
  - Các cạnh mang 1/8, 5/48, 5/24, 5/48.
  - A đi 3/8 → 5/16, còn B, C, D đi 5/24 → 11/48. Như vậy điểm vẫn đổi.
- Khác (c): (c) dùng điểm ban đầu tùy chọn, còn (d) đòi điểm dùng để chia và điểm nhận được trùng nhau.
- **Vì sao “còn đổi” buộc phải đòi điểm tự nhất quán: chỉ rút ra được một phần (lec03-s01-10).** Trang không nói ý then chốt: điểm ¼ ban đầu chỉ là một giả định, nên kết quả một vòng phụ thuộc vào giả định đó.
- **Có tồn tại bộ điểm như vậy không, có duy nhất không, tìm thế nào: không rút ra được từ trang chiếu (lec03-s01-10).** Không có câu dẫn sang mạch 2.

**(e) Tính một vòng trên cụm (s01-12, s01-13)**
- Ở mạch này mới có bài toán, chưa có phương pháp: mỗi vòng một công việc MapReduce, đếm byte I và H, mỗi tác vụ giữ không quá B_max byte.
- Đọc được:
  - “Một vòng là nhân ma trận này với r”.
  - Ma trận có tỷ lệ ô khác 0 là 10⁻⁸, nên chỉ lưu cạnh.
  - Hai véc-tơ r cũ và r mới chiếm 16n byte, vượt B_max.
- **Ô tô đen của ma trận mang số nào (để thấy “nhân ma trận” chính là s01-09): không rút ra được từ trang chiếu (lec03-s01-13).**
- **B_max bằng bao nhiêu: không rút ra được từ trang chiếu (lec03-s01-13).** Vạch chỉ ghi “giả sử”.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| ‖x‖₁ = Σᵢ\|xᵢ\| “(độ lệch)” (s01-02) | Cộng trị tuyệt đối mọi thành phần. | Lệch giữa cái gì với cái gì, và dùng để làm gì: **không rút ra được từ trang chiếu (lec03-s01-02)**. Mạch 1 không dùng. |
| zᵢ = Σ_{j→i} r_j / d_j (s01-09) | (1) r_j là điểm hiện có của nguồn j. (2) d_j là số liên kết ra của j. Thương của hai số là phần mỗi liên kết mang đi. Cộng trên mọi j trỏ tới i được điểm mới của i. | Gần đủ. Nghĩa “j→i” đọc được qua ví dụ z_A với hai ngoặc B, C. “zᵢ = điểm mới” chỉ có ở nhãn nhỏ trong hình, chú giải công thức không có. |
| rᵢ = Σ_{j→i} r_j/d_j ∀i (s01-10) | Mỗi trang phải có đúng điểm bằng tổng phần nó nhận, cùng lúc cho mọi trang. | Ý “r là ẩn ở cả hai vế, đây là hệ n phương trình chứ không phải công thức tính” không được nói. Sinh viên dễ đọc nhầm thành công thức z của s01-09. |
| Σᵢ rᵢ = 1 (s01-10) | Tổng điểm bằng 1. | Vì sao phải ghi thêm điều này: **không rút ra được từ trang chiếu (lec03-s01-10)**. Không có điều kiện này thì r = 0 và mọi bội của một nghiệm đều thỏa. s01-09 lại nói “tổng vẫn 1” như một điều tự nhiên, nên sinh viên tưởng điều kiện này thừa. |
| B_max < 16n (s01-12) | Mỗi tác vụ có trần bộ nhớ B_max, nhỏ hơn 16n byte của r cũ và r mới. | 16 = 2 × 8 byte chỉ ghép được khi đọc thêm “8 byte mỗi số” ở s01-13. Cách viết gộp “giữ không quá B_max < 16n” dễ đọc nhầm. |
| m/n² = 10⁻⁸; 8·10¹⁸ (s01-13) | Tỷ lệ ô khác 0; cỡ ma trận đặc. | Phép tính 10¹⁰/10¹⁸ và 8n² không ghi, nhưng tự suy được từ s01-05. |

**Những chỗ cần sửa trước hết:**
- s01-10: vì sao một vòng chưa đủ (giả định ban đầu, số liệu của X); vai trò của Σrᵢ = 1; câu dẫn sang mạch 2.
- s01-13: B_max chưa có số; ô ma trận chưa có giá trị.
- s01-05: chưa nói vì sao cần xếp hạng.

---

## Đề xuất lần trước: đã làm đến đâu

| Đề xuất (trang cũ → mới) | Đã làm? | Đánh giá |
|---|---|---|
| Tách s01-10 thành “một vòng chưa đủ” và “ứng dụng” | **Có** (s01-10, s01-11) | Tốt nhất trong lần sửa này. Hình vòng 2 có đủ số trên từng cạnh, “3/8 → 5/16”, “5/24 → 11/48” và dòng “5/48 + 10/48 = 15/48”. Sinh viên tự kiểm được từng số. |
| s01-10a: dải hình cụm giả qua hai vòng | Một phần | Chỉ có một dòng chữ (bấm 3), không có hình, không có số của X sau vòng 1. |
| s01-10a: phát biểu bài toán đầy đủ | **Có** | Hệ rᵢ = Σ r_j/d_j, Σrᵢ = 1 nằm ngay dưới kết luận. Chưa có chú giải vai trò từng phần. |
| s01-10a: ba câu hỏi để ngỏ (tồn tại, duy nhất, tính thế nào) | Không | Mạch kết thúc bài toán 1 mà không có móc sang mạch 2. |
| s01-10b: “tính trước cho cả web, lúc truy vấn chỉ tra bảng” | Một phần | Có “một véc-tơ r cho cả web, dùng cho mọi truy vấn” và nhãn “không theo truy vấn”. Chưa có ý ngoại tuyến hay cập nhật định kỳ, chưa có bảng tra bốn trang, NetworkX/Neo4j vẫn chung chung. |
| s01-06: đầu ra có hướng | **Có** | “Trang được trang điểm cao trỏ tới có điểm cao.” Chưa có chỉ dẫn “tiêu chí chính xác ở s01-10”. |
| s01-06: ghi lý do trên hai thẻ | Không | |
| s01-07: nhãn ½ phiếu / cả phiếu, bảng lỗi–sửa, lưu ý không hứa quá | Không | Kết luận vẫn là một câu gộp hai cách sửa. Câu mới ở s01-10 (“không gửi gì cho X”) còn hứa mạnh hơn (xem góp ý s01-10). |
| s01-08: sửa câu “chia đều ¼” | **Không** | Câu vẫn đọc được thành “gửi ¼ cho mỗi trang”, tức là đáp án (D). Đây là lỗi nội dung, sửa chỉ tốn một dòng. |
| s01-09: chú giải zᵢ, “¼ : 3 = 1/12”, câu đối chiếu với s01-07 | Không | Lời giải vẫn là “(A): bậc ra của A là 3”. |
| s01-11 → s01-12: thêm hình | Không | Trang vẫn toàn chữ, nửa trên trống. |
| s01-12: lý do “hai véc-tơ” | **Có** | “r cũ và r mới”. |
| s01-12: lý do bài toán là “một vòng” | Một phần | “Mỗi vòng một công việc MapReduce” có, nhưng chưa nói vì sao chỉ cần giải một vòng. |
| s01-12 → s01-13: ghi số trên vạch B_max | Không | Vạch vẫn chỉ ghi “giả sử”, dù mô tả hình ghi 4·10⁹. |
| s01-13: “một vòng = nhân ma trận này với r” | **Có** | Câu đã có. Ô ma trận vẫn chưa có giá trị 1/d_j. |
| s01-13: 50 vòng và 118 vòng | Một phần | Câu “thực tế cỡ 50 vòng” không còn mâu thuẫn với s03-12, nhưng không giải thích vì sao nêu số này ở đây. |
| s01-13: câu tự kiểm / bài tập cuối mạch | Không | |
| s01-02: chuyển ‖x‖₁ | Không | Chỉ thêm chữ “(độ lệch)”. |
| s01-05: thêm câu “vì sao cần thứ tự” | Không | |
| Gộp s01-03 với s01-04 | **Không** | Vì thêm một trang mà không gộp, tổng nay là 72, đúng bằng trần (xem phần ngân sách). |

**Hồi quy:** dòng ứng dụng của bài toán 2 (Spark GraphX), có ở bản trước, đã biến mất. Tiêu đề s01-13 vẫn là “Ví dụ và ứng dụng”, nhưng trang không còn hệ thống thật nào.

Tóm lại, khoảng 6 trên 20 đề xuất đã làm trọn, 5 làm một phần. Thay đổi lớn nhất (tách s01-10) làm tốt. Các sửa nhỏ, mỗi chỗ chỉ một dòng (s01-08, s01-09, s01-13), phần lớn chưa làm.

---

## Kiểm trình tự (NT-DSFA-14)

Mạch 1 là mạch mở đầu. Mỗi bài toán ở đây chỉ cần đi bài toán → ví dụ → ứng dụng. Phần tính chất, ý tưởng, mã giả và đánh giá thuộc các mạch 2–5. Mạch 1 không có mã giả, đúng quy tắc.

| Bài toán | Bước | Trang | Nhận xét |
|---|---|---|---|
| 1. Xếp hạng | Bài toán | s01-06 | Có; đầu ra có hướng nhưng chưa xác định. |
| | Ví dụ | s01-07 → s01-10 | Tốt: phản ví dụ, câu hỏi, lời giải, vòng 2. |
| | Ứng dụng | s01-11 | Có, nêu một lần. |
| 2. Một vòng trên đồ thị lớn | Bài toán | s01-12 | Có, toàn chữ. |
| | Ví dụ | s01-13 | Có. |
| | Ứng dụng | s01-13 | **Thiếu** (hồi quy). |
| (cả mạch) | Bài tập cuối mạch | — | **Thiếu.** |

Các chỗ lệch trình tự:
1. **Bài toán 1 chỉ xác định đầy đủ trong một trang “Ví dụ” (s01-10).** Đi theo hướng ví dụ dẫn tới mô hình thì chấp nhận được, nhưng s01-06 cần một chỉ dẫn tới chỗ phát biểu chính xác. Tiêu đề s01-10 cũng nên cho thấy trang này chốt bài toán.
2. **Bài toán 2 thiếu ứng dụng thực tế.** Tiêu đề s01-13 hứa “ứng dụng” nhưng nội dung chỉ có ví dụ.
3. **“Ma trận” được dùng trước khi định nghĩa (s01-13, định nghĩa ở s02-01).** Câu “một vòng là nhân ma trận này với r” đã đỡ một phần. Ô đen vẫn không mang số, nên phép nhân chưa nối với các số trên cạnh ở s01-09.
4. **Không có bài tập cuối mạch.** Các mạch 2–5 đều kết thúc bằng một trang bài tập, riêng mạch 1 không có.
5. **Không có móc sang phần tính chất.** s01-10 dừng ở phương trình, không nêu câu hỏi tồn tại / duy nhất / cách tính. Mạch 2 (s02-00) phải tự mở lại vấn đề.

---

## Góp ý theo trang

**lec03-s01-02.** Chuyển ‖x‖₁ về s02-05, chỗ định nghĩa ĐỘ-THAY-ĐỔI. Nếu giữ lại thì viết rõ: “‖r′ − r‖₁: tổng lệch giữa hai véc-tơ điểm, dùng để dừng (mạch 2)”.

**lec03-s01-03 + lec03-s01-04: gộp thành “Mục tiêu và nội dung”.**
- Dùng bảng hai cột: mục nội dung ↔ mục tiêu (mục 2 ↔ 1, 2, 3; mục 3 ↔ 4, 5; mục 4 ↔ 6; mục 5 ↔ 7).
- Trang được giải phóng dùng cho bài tập cuối mạch (xem dưới).

**lec03-s01-05.** Thêm một dòng dưới khung: “Một truy vấn khớp hàng triệu trang; người dùng chỉ đọc mười kết quả đầu, nên cần thứ tự.” Sau đó s01-11 chỉ cần nhắc lại.

**lec03-s01-06.**
- Trên thẻ ✗ ghi “chủ trang tự viết: nhồi từ khóa được”; trên thẻ ✓ ghi “trang khác đặt: khó tự tạo”.
- Thêm vào cuối dòng đầu ra: “(lập chính xác ở s01-10)”.

**lec03-s01-07.**
- Bấm 1: thêm nhãn trên hai cạnh vào A. Cạnh B→A ghi “B trỏ 2 trang → ½ phiếu”, cạnh C→A ghi “C trỏ 1 trang → cả phiếu”.
- Bấm 2: dưới cụm giả ghi “mỗi trang giả = 1 phiếu, ngang trang thật”.
- Bấm 3: thay câu kết luận bằng hai dòng ghép lỗi với cách sửa:
  - “chia đôi = dồn hết → chia cho bậc ra nguồn”;
  - “phiếu giả = phiếu thật → nhân với điểm nguồn”.

**lec03-s01-08 (cần sửa ngay).** Sửa câu thành: “Mỗi trang **có điểm ¼** và chia đều điểm đó cho các trang nó trỏ tới.” Câu hiện tại làm (D) cũng là một đáp án hợp lệ.

**lec03-s01-09.**
- Bố cục đang tràn: tiêu đề chạm mũi tên điều hướng phía trên, và chữ “1.” rơi xuống dòng sát mũi tên phía dưới. Rút câu trực quan thành “Trực quan. Mỗi trang chia hết điểm cũ: tổng vẫn 1.”, hoặc thu nhỏ công thức z_B.
- Viết lời giải bấm 1 thành “(A): ¼ : 3 = 1/12, vì A trỏ 3 trang”.
- Thêm chú giải: “zᵢ: điểm mới của i; cộng trên các j trỏ tới i”.
- Thêm một dòng đối chiếu ở bấm 5: “Đếm liên kết vào: đồng hạng → chia điểm: A hạng 1 vì C dồn hết cho A.” Câu này khép lại lỗi đầu tiên nêu ở s01-07.

**lec03-s01-10: lấp bước nhảy sang điểm tự nhất quán.** Thứ tự bấm đề xuất:
- Bấm 1–2 (giữ). Cho hình hiện dần theo bấm: trước là điểm cũ ở mỗi nút, sau là số trên cạnh, cuối là điểm mới. Theo `mach.md`, hình hiện đang tĩnh nên lộ 5/16 trước khi tính.
- Bấm 3: thay dòng chữ về trang giả bằng một dải hình nhỏ dưới đồ thị, chỉ hai cột, n = 10⁹:
  - Cột vòng 1: “mỗi trang giả 10⁻⁹ (giả định đều) → X nhận 10⁶ · 10⁻⁹ = 10⁻³, gấp 10⁶ lần trung bình: X vẫn đứng đầu”.
  - Cột vòng 2: “trang giả nhận 0 → X nhận 0 từ cụm”.
  - Chú thích: “kết quả một vòng phụ thuộc điểm giả định ban đầu”.
- Bấm 4: kết luận và hệ phương trình (giữ). Tô rᵢ vế trái cùng màu với r_j vế phải và chú giải hai ý:
  - (1) “ẩn ở cả hai vế: n phương trình”;
  - (2) “loại r = 0 và các bội”.
- Bấm 5: thêm dòng “Còn ngỏ: có r như vậy không? một hay nhiều? tính thế nào? → mạch 2, 3”.
- Chú thích nhỏ cuối trang: “Mạch 3: dịch chuyển cho mỗi trang ≥ (1−β)/n, nên cụm giả vẫn đẩy X lên. PageRank làm thao túng tốn hơn chứ không chặn hẳn.”
  - Lý do: nếu không có chú thích này, s03-06 (“mỗi trang nhận ≥ (1−β)/n”) sẽ mâu thuẫn với câu “không gửi gì cho X”.

**lec03-s01-11.**
- Ghi trên mũi tên PageRank: “tính trước, ngoại tuyến, cập nhật định kỳ (mạch 4–5)”.
- Ghi trên ô xếp hạng: “lúc truy vấn: tra bảng r, trộn với độ khớp từ”.
- Đặt cạnh đó một bảng tra nhỏ A, B, C, D với các ô “?” và nhãn “mạch 2 điền”. Bảng này nối ứng dụng với ví dụ bốn trang.
- Đổi hộp “NetworkX, Neo4j: xếp hạng nút” thành một trường hợp cụ thể, ví dụ “mạng trích dẫn: bài báo được bài báo quan trọng trích”.

**lec03-s01-12: thêm hình vào nửa trên đang trống.**
- Hàng trên là chuỗi vòng: r⁰ → [một vòng] → r¹ → [một vòng] → r² → … → r⁵⁰, khối thứ hai viền đậm, nhãn “mỗi vòng giống nhau: giải một vòng là đủ”.
- Bên trong khối viền đậm:
  - Map: “đọc cạnh + r cũ”, mũi tên ghi I.
  - Reduce: “cộng tại đích”, mũi tên ghi H.
  - Ra: r mới.
  - Một hộp “tác vụ” chứa hai thanh r cũ (8n) và r mới (8n), có vạch đứt B_max.
- Viết lại dòng cuối thành: “Mỗi tác vụ giữ tối đa B_max byte; giả sử B_max = 4·10⁹ < 16n = 2 véc-tơ × 8 byte × 10⁹.”

**lec03-s01-13.**
- Vạch B_max: ghi “B_max = 4·10⁹ (giả sử)”. Dời các nhãn “ma trận đặc” và “hai véc-tơ” khỏi đường đứt, vì hiện đường đứt cắt ngang chữ.
- Lưới: sau một lượt bấm, ghi giá trị vào ô đen bằng chữ trắng (cột A 1/3, cột B 1/2, cột C 1, cột D 1/2). Chú thích: “cột j: trang j chia 1/d_j, đúng số trên cạnh ở s01-09”.
- Ghi phép tính cạnh các số: 8n² = 8·10¹⁸ và 10¹⁰/10¹⁸ = 10⁻⁸.
- Khôi phục một dòng ứng dụng: “Hệ thống thật: Spark GraphX, Pregel chạy mỗi vòng PageRank là một bước trên cụm; đồ thị chia cho nhiều máy.”
- Sửa “Thực tế cỡ 50 vòng” thành “Thực tế cỡ 50 vòng, mỗi vòng một công việc (cận bảo đảm: mạch 3)”.

**Trang mới lec03-s01-14 “Bài tập: một vòng và bộ nhớ”** (dùng trang được giải phóng). Đáp án hiện theo lượt bấm.
1. Đồ thị bốn trang bỏ cạnh A→D. Từ ¼ mỗi trang, tính một vòng và xếp hạng.
   - Đáp án: A 3/8; B 1/4; C 1/4; D 1/8; tổng 1.
2. Với B_max = 4·10⁹ và 8 byte mỗi số, hai véc-tơ vừa một tác vụ khi n tối đa bằng bao nhiêu?
   - Đáp án: 2,5·10⁸, nhỏ hơn 10⁹ bốn lần, dẫn sang mạch 5.

Nếu không muốn thêm trang, đặt hai câu này ở lượt bấm cuối của s01-13.

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, hiện có 13 + 13 + 14 + 12 + 12 + 8 = **72 trang, đúng bằng trần**. Nguyên nhân là lần sửa trước tách s01-10 (+1) nhưng không gộp s01-03 với s01-04.

| Thay đổi | Số trang |
|---|---|
| Gộp s01-03 với s01-04 | −1 |
| Thêm s01-14 “Bài tập” | +1 |
| **Tổng** | **0, vẫn 72** |

Các đề xuất còn lại đều sửa trên trang có sẵn.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
