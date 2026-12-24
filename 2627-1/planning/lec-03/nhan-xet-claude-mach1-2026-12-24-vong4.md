# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank: mô hình và tính toán", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 13 trang (lec03-s01-01, lec03-s01-02, lec03-s01-03, lec03-s01-04, lec03-s01-05, lec03-s01-06, lec03-s01-07, lec03-s01-08, lec03-s01-09, lec03-s01-10, lec03-s01-11, lec03-s01-12, lec03-s01-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản chỉnh sửa lần 4: Mạch 1 "PageRank: mô hình và tính toán", Bài 03 (lec03-s01-01 → lec03-s01-13)

**Tóm tắt.** Lần này sửa đúng hai trang mà lần trước xếp ưu tiên cao nhất:

- **lec03-s01-10:** đã ghi số cho cụm trang giả ($10^{-3}$ ở vòng 1, 0 ở vòng 2) và đã chú giải hệ phương trình ("ẩn ở hai vế", "loại $r=0$ và bội").
- **lec03-s01-13:** đã có lý do cho bài toán 2 ("cạnh đọc dần; $r$ cũ để tra, $r$ mới để cộng"), đã có ứng dụng (Spark GraphX) và đã đặt hai tỷ lệ ô khác 0 cạnh nhau.
- **lec03-s01-08, lec03-s01-09:** các lỗi dàn trang đã hết.

Còn bốn việc chính:

1. Hình ở s01-10 vẫn là một lớp, nên 5/16 hiện ra trước khi sinh viên tính.
2. s01-10 vẫn chưa có câu dẫn sang mạch 2–3.
3. Con số "50 vòng" ở s01-13 lệch với "118 vòng" ở mạch 3 và mạch 6.
4. Mạch vẫn chưa có bài tập cuối mạch.

Có thêm một điểm mới phát hiện về số liệu: s01-12 và s01-13 chỉ nói *hai* véc-tơ ($16n$) vượt $B_{\max}$. Thật ra *một* véc-tơ ($8n=8\cdot10^9$) đã vượt, và mạch 4 dựa đúng vào điều này (s04-02, s04-10).

---

## Kể lại như sinh viên

*Chỉ dựa vào chữ và ảnh trên 13 trang, cùng những gì đã học ở Bài 02 (Thuật toán 02.27).*

### 1. Ý đồ của phần này

Web có $10^9$ trang và khoảng $10^{10}$ liên kết. Phần này hỏi hai câu: máy tìm kiếm xếp các trang chứa từ truy vấn theo liên kết thế nào, và tính điểm thế nào khi một máy không giữ nổi đồ thị và véc-tơ điểm (s01-05).

Phần này đi qua các bước sau:
- Chọn liên kết vào thay cho chữ trong trang (s01-06).
- Đếm liên kết vào thì hỏng, nên mỗi liên kết phải mang "điểm nguồn chia cho bậc ra nguồn" (s01-07 → s01-09).
- Chia một vòng thì điểm còn đổi, nên ta đòi bộ điểm mà điểm đem chia bằng điểm nhận được (s01-10).
- Bộ điểm này là một tín hiệu của máy tìm kiếm (s01-11).
- Bài toán 2 là tính một vòng trên đồ thị một tỷ trang. Cạnh thì đọc dần được, nhưng hai véc-tơ vẫn vượt $B_{\max}$ (s01-12, s01-13).

Chỗ còn hổng:
- **Vì sao cần xếp hạng** (một truy vấn khớp hàng triệu trang, người dùng chỉ đọc vài kết quả đầu): không rút ra được từ trang chiếu (lec03-s01-05). Sinh viên chỉ đoán được khi tới đường ống ở s01-11.
- **Vì sao bài toán 2 chỉ hỏi "một vòng":** nay ghép được. s01-10 cho biết một vòng chưa đủ, s01-12 nói "mọi vòng như nhau", s01-13 nói "web cỡ 50 vòng". Tuy vậy, sinh viên phải tự nối ba trang này với nhau.

### 2. Các phương pháp xuất hiện

**(a) Chấm theo chữ trong trang (bị loại, s01-06)**
- Ý tưởng: xem trang tự viết gì về mình.
- Vì sao loại: thẻ ghi "chủ trang tự viết", nên sinh viên đoán được là chủ trang tự khen được. Gần như rút ra được.

**(b) Đếm liên kết vào (s01-07)**
- Ý tưởng: càng nhiều trang trỏ tới thì càng quan trọng.
- Cách làm: đếm mũi tên vào mỗi trang rồi xếp theo số đó.
- Khác (a): liên kết do trang khác đặt.
- Hỏng ở hai chỗ, đều rút ra được:
  - Bốn trang cùng có 2 liên kết vào nên đồng hạng, dù B "chia đôi" còn C "dồn hết" cho A.
  - $10^6$ trang giả trỏ tới X thì X đứng đầu.
- Kết luận "liên kết mang điểm nguồn chia cho bậc ra nguồn" sửa cả hai lỗi:
  - "chia cho bậc ra" sửa lỗi thứ nhất;
  - "điểm nguồn" sửa lỗi trang giả.
- Sinh viên phải tự ghép lỗi nào được sửa bằng vế nào. Chỉ rút ra được một phần (lec03-s01-07).

**(c) Một vòng chia điểm (s01-08 → s01-09)**
- Ý tưởng: mỗi trang chia đều điểm đang có cho các đích của nó; điểm mới của một trang là tổng các phần nó nhận.
- Cách làm, kể bằng lời:
  1. Mỗi trang lấy điểm hiện có chia cho số liên kết ra.
  2. Gửi một phần theo mỗi liên kết.
  3. Tại mỗi đích, cộng các phần nhận được.
- Ví dụ: xuất phát mỗi trang ¼. Sau một vòng, A được 3/8 và đứng hạng 1; B, C, D mỗi trang 5/24, đồng hạng. Tổng vẫn 1.
- Khác (b): phiếu có trọng số. Nhãn "gấp đôi" ở cạnh C→A cho thấy phiếu của C nặng gấp đôi phiếu của B.
- Sửa được lỗi "chia đôi = dồn hết": rút ra được từ các nhãn "hạng 1", "đồng hạng", "gấp đôi" ở s01-09.

**(d) Bộ điểm tự nhất quán (s01-10)**
- Ý tưởng: bộ điểm đem chia phải trùng bộ điểm nhận về.
- Cách thấy: vòng 2 có đủ số trên từng cạnh. A đi 3/8 → 5/16 ("còn đổi"), còn B, C, D đi 5/24 → 11/48. Sinh viên tự kiểm được từng số.
- **Trang giả, nay rút ra được phần lớn.** Vòng 1 cụm giả gửi X $10^{-3}$, vòng 2 gửi 0. Còn hai chỗ phải tự suy:
  - $10^{-9}$ là điểm xuất phát $1/n$ của mỗi trang giả. Trang không nói, sinh viên phải nhớ $n=10^9$ ở s01-05.
  - $10^{-3}$ lớn gấp $10^6$ lần điểm trung bình, nên sau *một* vòng X vẫn đứng đầu. Ý "một vòng chưa chặn được thao túng" chỉ rút ra được một phần (lec03-s01-10).
- **Vì sao điểm "còn đổi" buộc ta đòi bộ điểm tự nhất quán:** chỉ rút ra được một phần (lec03-s01-10). Trang có "còn đổi" và "Kết luận: điểm đem chia bằng điểm nhận", nhưng thiếu mắt xích giữa hai câu: điểm ¼ ban đầu chỉ là giả định, nên kết quả một vòng phụ thuộc giả định đó; bộ điểm "đúng" là bộ thôi đổi.
- **Bộ điểm như vậy có tồn tại không, có một hay nhiều, tìm thế nào:** không rút ra được từ trang chiếu (lec03-s01-10). Không có câu dẫn sang mạch 2–3.
- **Câu "0 ở vòng 2" chỉ đúng khi chưa có dịch chuyển.** Không rút ra được từ trang chiếu (lec03-s01-10). Mạch 3 (s03-06) nói mỗi trang nhận ít nhất $(1-\beta)/n$, nên sinh viên sẽ gặp mâu thuẫn ở đó.

**(e) Tính một vòng trên đồ thị lớn (s01-12, s01-13)**
- Mạch này mới có bài toán, chưa có phương pháp. Điều này đúng theo trình tự.
- Rút ra được:
  - Cạnh được đọc dần.
  - $r$ cũ dùng để tra, $r$ mới dùng để cộng, nên phải giữ cả hai và vượt $B_{\max}$.
  - Ma trận đặc chiếm $8\cdot10^{18}$ byte; hai véc-tơ chiếm $1{,}6\cdot10^{10}$ byte; $B_{\max}=4\cdot10^9$ byte.
  - Ô khác 0 chiếm 8/16 ở đồ thị bốn trang, còn ở một tỷ trang chỉ $10^{-8}$.
  - Ứng dụng: Spark GraphX lặp PageRank trên cụm máy.
- **Vì sao cạnh thì đọc dần được còn $r$ phải nằm trong bộ nhớ:** chỉ rút ra được một phần (lec03-s01-13). Hai chữ "tra" và "cộng" chưa nói lên ý then chốt: chỗ cần tra và chỗ cần cộng nhảy tới trang bất kỳ, tùy nguồn và đích của cạnh đang đọc. Cạnh thì đọc đúng một lượt theo thứ tự.
- **Có một chỗ dễ hiểu sai:** trang nói "giữ cả hai, vượt". Sinh viên dễ nghĩ chỉ cần bỏ bớt một véc-tơ là vừa. Thật ra một véc-tơ $8n=8\cdot10^9$ đã vượt. Điều này không rút ra được từ trang chiếu (lec03-s01-13), mà mạch 4 lại dựa vào nó (s04-10: "mảng tổng $8n>B_{\max}$").

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| $\lVert x\rVert_1=\sum_i\lvert x_i\rvert$ "(đo thay đổi)" (s01-02) | Cộng trị tuyệt đối mọi thành phần, dùng để đo thay đổi. | Thay đổi giữa cái gì với cái gì, dùng vào việc gì: không rút ra được từ trang chiếu (lec03-s01-02). Mạch 1 không dùng công thức này. |
| $z_i=\sum_{j\to i}r_j/d_j$ (s01-09) | (1) $r_j$: điểm hiện có của nguồn $j$. (2) $d_j$: số liên kết ra của $j$. Thương của hai số là phần một liên kết mang đi. Cộng trên mọi $j$ trỏ tới $i$ thì được điểm mới của $i$. | Gần đủ. "$z_i$ = điểm mới" chỉ có ở nhãn nhỏ trong hình. |
| $10^6\cdot10^{-9}=10^{-3}$ (s01-10) | Số trang giả nhân với điểm mỗi trang giả gửi đi. | $10^{-9}=1/n$ là điểm xuất phát, và mỗi trang giả chỉ trỏ tới X ($d_j=1$, nên không chia): phải tự ghép với hình s01-07 và với s01-05. Ý nghĩa của $10^{-3}$ (gấp $10^6$ lần trung bình, X vẫn đứng đầu): không rút ra được từ trang chiếu (lec03-s01-10). |
| $r_i=\sum_{j\to i}r_j/d_j\ \forall i$ (s01-10) | Mỗi trang có đúng bằng tổng phần nó nhận, cùng lúc cho mọi trang. Chú giải "(1) ẩn ở hai vế" cho biết $r$ là ẩn, không phải số đã biết. | Nay rút ra được phần lớn. Còn thiếu "$n$ phương trình, $n$ ẩn". Sinh viên chưa phân biệt được công thức này là hệ cần giải, còn công thức $z$ là phép tính. |
| $\sum_ir_i=1$ (s01-10) | Tổng điểm bằng 1. Chú giải "(2) loại $r=0$ và bội". | Nay rút ra được phần lớn. Chữ "bội" còn cụt: bội của cái gì? Nên ghi "các bội $c\,r$ của một nghiệm". |
| $B_{\max}=4\cdot10^9$; "dưới $16n$" (s01-12, s01-13) | Mỗi tác vụ giữ tối đa 4 tỷ byte, ít hơn chỗ cần cho hai véc-tơ. | $16=2\times8$ ghép được nhờ dòng "8 byte mỗi số" ở s01-13. Một véc-tơ đã vượt: không rút ra được (xem 2e). |
| tỷ lệ $10^{-8}$; $8\cdot10^{18}$ (s01-13) | Tỷ lệ ô khác 0; cỡ ma trận đặc. | Tự tính được từ s01-05 ($10^{10}/10^{18}$; $8n^2$), nhưng trang không ghi phép tính. |

**Những chỗ cần sửa trước hết:**
1. **s01-10:**
   - lớp hình hiện trước khi tính;
   - mắt xích "giả định ¼ → kết quả còn phụ thuộc → cần bộ điểm thôi đổi";
   - ý nghĩa của $10^{-3}$;
   - câu dẫn sang mạch 2–3;
   - giới hạn "chưa có dịch chuyển".
2. **s01-13:** một véc-tơ đã vượt $B_{\max}$; tra và cộng ở vị trí bất kỳ; con số "50 vòng".
3. **s01-05:** vì sao cần xếp hạng.

---

## Đề xuất lần trước: đã làm đến đâu

| Đề xuất (trang) | Đã làm? | Đánh giá |
|---|---|---|
| s01-08: nới cột chữ để "tới." không rơi xuống dòng riêng | **Có** | Tốt. Câu đề nay nằm trên một dòng: "chia đều cho các đích của nó". |
| s01-09: sửa tràn trang, rút câu trực quan | **Có** | Tốt. "Trực quan. Chia hết điểm cũ: tổng vẫn 1." nằm trên một dòng, không còn sát mũi tên dưới. |
| s01-09: lời giải "¼ : 3", chú giải $z_i$, dòng đối chiếu với s01-07 | Không | |
| s01-10: số liệu cụm giả | **Có, một phần** | Có $10^6\cdot10^{-9}=10^{-3}$ và "0 ở vòng 2". Chưa có diễn giải ("X vẫn đứng đầu sau một vòng"), chưa nói $10^{-9}=1/n$, chưa có bảng hai vòng. |
| s01-10: chú giải hệ phương trình | **Có** | "(1) ẩn ở hai vế · (2) loại $r=0$ và bội". Gọn và đúng chỗ. Hai ngoặc (1) ở $r_i$ và $r_j$ cho thấy cùng một ẩn: tốt. |
| s01-10: hình hiện dần, 5/16 không lộ trước | **Không** | Theo `mach.md`, hình vẫn một lớp, nên "3/8 → 5/16" và "còn đổi" hiện ngay khi vào trang, trước bấm 1. |
| s01-10: kết luận nối với "còn đổi", câu hỏi để ngỏ, chú thích về dịch chuyển | Không | |
| s01-10: nhãn 5/24 đè nét cạnh C→A | Không | Vẫn đè lên nét đậm. |
| s01-13: dòng lý do "vì sao hai véc-tơ phải nằm trong bộ nhớ" | **Có, phần lớn** | "Cạnh đọc dần; $r$ cũ để tra, $r$ mới để cộng: giữ cả hai, vượt $B_{\max}$." Đã có ý tương phản giữa cạnh và véc-tơ. Thiếu "ở vị trí bất kỳ". |
| s01-13: khôi phục ứng dụng (Spark GraphX, Pregel) | **Có** | "Ứng dụng: Spark GraphX lặp PageRank trên cụm máy". Tiêu đề "Ví dụ và ứng dụng" nay đã đúng với nội dung. Chưa nói vai trò của một vòng trong hệ thống ("mỗi vòng một bước đồng bộ"). |
| s01-13: đặt 8/16 cạnh $10^{-8}$ | **Có** | "8/16 ô   tỷ trang: $10^{-8}$". Đúng ý, nhưng nhãn còn rời: không thấy chữ "ô khác 0". |
| s01-13: ghi $8n^2$; "(ma trận liên kết: mạch 2)"; số trong ô hiện theo lượt bấm | Không | |
| s01-12: chuyển "50 vòng" sang, thêm hình vào nửa trang trống, viết lại dòng $B_{\max}$ | Không | Nửa trên trang vẫn trống. Câu "Tác vụ giữ $B_{\max}$…, dưới $16n$ của $r$ cũ, mới" đọc vẫn vấp. |
| s01-02: chuyển hoặc giải thích $\lVert x\rVert_1$ | **Có, một phần** | "(độ lệch)" đổi thành "(đo thay đổi)". Đã có công dụng, nhưng chưa có đối tượng (giữa hai vòng). Mạch 1 vẫn không dùng. |
| s01-05: câu "vì sao cần thứ tự" | Không | |
| s01-06: lý do trên hai thẻ, chỉ dẫn tới s01-10 | Không | |
| s01-07: nhãn ½ phiếu / cả phiếu, kết luận hai dòng "lỗi → sửa" | Không | |
| s01-11: "tính trước, ngoại tuyến", ví dụ cụ thể thay "NetworkX, Neo4j" | Không | |
| Gộp s01-03 với s01-04; trang bài tập cuối mạch | Không | |

Khoảng 8 trên 25 đề xuất đã làm, tập trung đúng vào hai trang ưu tiên (s01-10, s01-13) và làm tốt. Các phần chưa làm ở s01-10 lại là những phần quyết định trải nghiệm trên lớp:
- hình hiện dần;
- câu nối "còn đổi → cần bộ điểm thôi đổi";
- câu hỏi để ngỏ.

---

## Kiểm trình tự (NT-DSFA-14)

Mạch 1 là mạch mở đầu. Mỗi bài toán ở đây đi bài toán → ví dụ → ứng dụng. Tính chất, ý tưởng, mã giả, cài đặt và đánh giá thuộc các mạch sau:
- mạch 2 có LẶP-LŨY-THỪA, kèm cài đặt, tính đúng và chi phí;
- mạch 3 có PAGERANK và định lý co;
- mạch 4 có MỘT-VÒNG-MAPREDUCE;
- mạch 5 có chia khối và gộp theo hàng khối.

Mạch 1 không có mã giả và không có đoạn mã. Điều này đúng quy tắc.

| Bài toán | Bước | Trang | Nhận xét |
|---|---|---|---|
| 1. Xếp hạng theo liên kết | Bài toán | s01-06 | Có; đầu ra mới có hướng, chưa chính xác. |
| | Ví dụ | s01-07 → s01-10 | Tốt: phản ví dụ → câu hỏi → lời giải → vòng 2. |
| | Ứng dụng | s01-11 | Có, nêu một lần. |
| 2. Một vòng trên đồ thị lớn | Bài toán | s01-12 | Có, toàn chữ. |
| | Ví dụ | s01-13 | Có. |
| | Ứng dụng | s01-13 | **Nay đã có** (Spark GraphX), nêu một lần. |
| (cả mạch) | Bài tập cuối mạch | — | **Thiếu.** Mạch 2–5 đều có trang bài tập (s02-12, s03-13, s04-11, s05-11). |

Các chỗ lệch trình tự còn lại:

1. **Bài toán 1 được phát biểu chính xác trong một trang ví dụ (s01-10).** Hệ $r_i=\sum r_j/d_j$, $\sum r_i=1$ mới là đầu ra thật của bài toán, nhưng s01-06 không chỉ tới đó. Đi từ ví dụ tới mô hình thì chấp nhận được, miễn s01-06 ghi "(phát biểu chính xác: s01-10)".
2. **Một tính chất được khẳng định trước phần tính chất và không kèm điều kiện (s01-10).** Câu "0 ở vòng 2" chỉ đúng với mô hình chưa có dịch chuyển. Ở mạch 3 (s03-06), câu này không còn đúng.
3. **"Ma trận" được dùng trước khi định nghĩa (s01-13 so với s02-01).** Lưới ở s01-13 chính là $M_0$ với đủ giá trị, nên s02-01 thành lặp lại. Cần một chỉ dẫn.
4. **Thiếu móc sang phần tính chất.** s01-10 dừng ở hệ phương trình, không nêu câu hỏi tồn tại, duy nhất, cách tính. Mạch 2 lại mở đầu ngay bằng định nghĩa (s02-01), nên sinh viên không thấy vì sao mạch 2 cần thiết.
5. **Số liệu mạch 1 lệch với phần đánh giá ở mạch 3 và mạch 6.** s01-13 ghi "web cỡ 50 vòng", trong khi s03-12 và s06-05 ghi 118 vòng (chạy cố định) và tối đa 129 vòng (theo $\tau$). Khi gặp số 118, sinh viên sẽ hỏi con số nào đúng.
6. **Hình chưa hiện dần theo lượt bấm** ở s01-10 (lộ 5/16 trước khi tính) và s01-13 (hình tĩnh).
7. **Không có bài tập cuối mạch.**

---

## Góp ý theo trang

**lec03-s01-02.** Viết "$\lVert r'-r\rVert_1$: tổng thay đổi giữa hai vòng, dùng để dừng (mạch 2)". Cách khác: bỏ hẳn khỏi trang này, vì s02-05 đã định nghĩa ĐỘ-THAY-ĐỔI.

**lec03-s01-03 + lec03-s01-04: gộp thành "Mục tiêu và nội dung".** Dùng bảng hai cột: mục nội dung ↔ mục tiêu. Thêm một mục tiêu của chính mạch 1 (hiện chưa có): "Giải thích vì sao điểm một trang lấy từ điểm trang trỏ tới, chia bậc ra". Trang được giải phóng dùng cho bài tập.

**lec03-s01-05.** Thêm một dòng dưới khung: "Một truy vấn khớp hàng triệu trang; người dùng đọc khoảng mười kết quả đầu, nên cần thứ tự."

**lec03-s01-06.**
- Thẻ ✗: thêm "tự khen, nhồi từ khóa được". Thẻ ✓: thêm "khó tự tạo".
- Cuối dòng "Đầu ra", thêm "(phát biểu chính xác: s01-10)".

**lec03-s01-07.**
- Bấm 1: ghi số trên hai cạnh vào A: "B → A: ½ điểm B", "C → A: cả điểm C".
- Bấm 3: thay kết luận gộp bằng hai dòng, mỗi dòng ghép một lỗi với cách sửa của nó:
  - "chia đôi = dồn hết → **chia cho bậc ra** nguồn";
  - "trang giả = trang thật → **nhân điểm nguồn**".

**lec03-s01-09.**
- Bấm 1: "(A): ¼ : 3 = 1/12, vì A trỏ 3 trang".
- Dưới chú giải (1), (2), thêm "$z_i$: điểm mới của $i$".
- Thêm một dòng ở bấm 5: "Đếm liên kết vào: đồng hạng → chia điểm: A hạng 1, vì C dồn hết cho A." Dòng này khép lại lỗi thứ nhất của s01-07.

**lec03-s01-10 (ưu tiên cao nhất).** Không thêm trang, chỉ xếp lại lượt bấm và tách hình thành lớp:

- **Vào trang.** Hình chỉ hiện điểm $r^1$ trong khung ở mỗi nút (A 3/8; B, C, D 5/24) và nhãn "vòng 2: chia $r^1$". Chưa hiện số trên cạnh, chưa hiện "→ 5/16".
- **Bấm 1.** Hiện số trên cạnh (1/8, 5/48, 5/24, 5/48) và công thức $z_{\mathrm A}$.
- **Bấm 2.** Hiện "3/8 → 5/16", "5/24 → 11/48", nhãn "còn đổi" và dòng kiểm 15/48. Thêm dòng chữ: "Một vòng: kết quả còn phụ thuộc điểm ¼ ta giả định."
- **Bấm 3.** Thay dòng cụm giả bằng một bảng nhỏ ($n=10^9$, xuất phát $1/n$):

  | | vòng 1 | vòng 2 |
  |---|---|---|
  | mỗi trang giả | $10^{-9}$ (giả định) | 0 (không ai trỏ) |
  | X nhận từ cụm | $10^{-3}$, gấp $10^6$ lần trung bình: vẫn đứng đầu | 0 |

- **Bấm 4.** "Kết luận: cần bộ điểm **không đổi** sau một vòng: điểm đem chia = điểm nhận." Giữ hệ phương trình và hai chú giải, sửa thành:
  - (1) "ẩn ở hai vế: $n$ phương trình, $n$ ẩn";
  - (2) "loại $r=0$ và các bội $c\,r$".
- **Bấm 5.** "Còn ngỏ: có $r$ như vậy không? một hay nhiều? tính thế nào? → mạch 2, 3."
- **Chú thích nhỏ cuối trang:** "Chưa có dịch chuyển; ở mạch 3 mỗi trang nhận ≥ $(1-\beta)/n$: thao túng tốn hơn chứ không hết."
- Dời nhãn 5/24 trên cạnh C→A sang phải, để không đè nét đậm.

**lec03-s01-11.**
- Ghi trên mũi tên từ ô PageRank: "tính trước, ngoại tuyến". Ghi dưới ô xếp hạng: "lúc truy vấn: tra $r$, trộn với độ khớp từ".
- Thay hộp "NetworkX, Neo4j: xếp hạng nút" bằng một trường hợp cụ thể, ví dụ "mạng trích dẫn: bài được bài quan trọng trích".

**lec03-s01-12: dùng nửa trên đang trống.**
- **Hình chuỗi vòng.** $r^0$ → [vòng] → $r^1$ → [vòng] → $r^2$ → … Khối "vòng" thứ hai viền đậm, nhãn "các vòng giống nhau: giải một vòng là đủ". Hình này trả lời câu "vì sao chỉ một vòng" ngay trên trang bài toán.
- Viết lại dòng cuối: "Mỗi tác vụ giữ tối đa $B_{\max}=4\cdot10^9$ byte; **một** véc-tơ $r$ đã cần $8n=8\cdot10^9$."

**lec03-s01-13.**
- **Thang byte:** thêm thanh "một véc-tơ $8n=8\cdot10^9$" giữa "hai véc-tơ" và vạch $B_{\max}$. Thanh này đã vượt vạch, khớp với s04-02 và s04-10. Cạnh thanh ma trận đặc, ghi "$8n^2$".
- **Dòng lý do:** "Cạnh đọc một lượt theo thứ tự; $r$ cũ tra theo nguồn bất kỳ, $r$ mới cộng vào đích bất kỳ: phải nằm trong bộ nhớ, mà một véc-tơ đã vượt $B_{\max}$."
- **Dòng ứng dụng:**
  - Thêm vai trò của một vòng: "Spark GraphX, Pregel: mỗi vòng là một bước đồng bộ trên cụm."
  - Sửa "web cỡ 50 vòng" thành "thực tế vài chục vòng; cận bảo đảm sai số $10^{-8}$: 118 vòng (mạch 3)". Như vậy hết lệch với s03-12 và s06-05.
- **Lưới:**
  - Sửa nhãn thành "ô khác 0: 8/16 (bốn trang) · $10^{-8}$ (một tỷ trang)".
  - Thêm "(ma trận liên kết $M_0$: mạch 2)" cạnh "cột: nguồn".
  - Cho số trong ô hiện ở bấm 1, kèm nhãn "cột A: A chia 1/3, như s01-09"; thang byte hiện ở bấm 2.

**Trang mới lec03-s01-14 "Bài tập: một vòng và bộ nhớ"** (dùng trang được giải phóng nhờ gộp s01-03 với s01-04). Đáp án hiện theo lượt bấm.
1. Đồ thị bốn trang bỏ cạnh A→D. Từ ¼ mỗi trang, tính một vòng và xếp hạng.
   - Đáp án: A 3/8; B 1/4; C 1/4; D 1/8; tổng 1.
2. Với $B_{\max}=4\cdot10^9$ và 8 byte mỗi số, một véc-tơ vừa một tác vụ khi $n$ tối đa bằng bao nhiêu? Hai véc-tơ thì sao?
   - Đáp án: $5\cdot10^8$ và $2{,}5\cdot10^8$. Câu này dẫn sang mạch 5 (chia $k$ đoạn).

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng hiện có 13 + 13 + 14 + 12 + 12 + 8 = **72 trang, đúng bằng trần**.

| Thay đổi | Số trang |
|---|---|
| Gộp lec03-s01-03 với lec03-s01-04 | −1 |
| Thêm lec03-s01-14 "Bài tập" | +1 |
| **Tổng** | **0, vẫn 72** |

Mọi đề xuất khác sửa trên trang có sẵn. s01-12 đang trống nửa trên nên có chỗ cho hình chuỗi vòng. Ở s01-10, bảng cụm giả thay cho dòng chữ hiện có, nên không tốn thêm chỗ. Nếu không muốn thêm trang, đặt hai câu bài tập ở lượt bấm cuối của s01-13; khi đó không cần gộp s01-03 với s01-04.

---

## Chấm điểm

Lần sửa này đi đúng hướng:
- s01-10 nay có số cho cụm giả và có chú giải hệ phương trình, nên ý 3 của mục Kể lại gần đủ.
- s01-13 nay có lý do và ứng dụng, nên bài toán 2 đã có động cơ.

Vì vậy "Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" tăng nửa điểm. Mục Kể lại vẫn còn chỗ "không rút ra được" hoặc "chỉ rút ra được một phần":
- s01-05: vì sao cần xếp hạng;
- s01-10: mắt xích từ "còn đổi" tới "cần bộ điểm thôi đổi", ý nghĩa của $10^{-3}$, câu dẫn sang mạch 2–3;
- s01-13: một véc-tơ đã vượt $B_{\max}$.

Ý 3 cũng chưa đủ (thiếu "$10^{-9}=1/n$" và ý nghĩa của $10^{-3}$). Vì vậy ba tiêu chí có điều kiện chưa thể đạt 9. "Trực quan hóa" giữ nguyên, vì hình s01-10 vẫn lộ kết quả trước khi tính và s01-12 vẫn trống nửa trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
