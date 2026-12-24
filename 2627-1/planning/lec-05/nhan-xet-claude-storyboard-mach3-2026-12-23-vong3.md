# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle", Bài 05: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét storyboard mạch 3, Bài 05: "Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle" (vòng 3, sau chỉnh sửa)

*Trong báo cáo, `s03-xx` viết tắt cho `lec05-s03-xx`. Mã trang theo bản hiện tại: s03-02 là trang chọn $k$, s03-03 là trang ý tưởng gộp, s03-04 là listing, s03-05 là chạy tay, s03-06 là trang cài đặt.*

## Kể lại như sinh viên

*Chỉ dùng mục "Mặt trang" và các hình dự kiến H6, H24, H7, H8, H27, H25.*

### 1. Ý đồ của phần này

Tập shingle của mạch trước có hai nhược điểm.
- Hai bản cùng nội dung, chỉ khác chỗ xuống dòng, mà Jaccard chỉ còn $1/3$, vì dấu cách và ký tự xuống dòng bị coi như mọi ký tự khác.
- Tập 9-shingle của một bài báo nặng $49\,992\times9=449\,928$ byte, gấp chín tài liệu (s03-01, H6).

Mạch đưa ra ba quyết định trước khi cắt cửa sổ: gộp khoảng trắng, chọn $k$ đủ lớn để tài liệu lạ không chung nhiều shingle, và băm mỗi shingle thành mã 4 byte bằng một hàm chung cho cả kho. Ghép ba quyết định được TẠO-TẬP-MÃ; chạy tay thì hai bản cho cùng tập mã, Jaccard bằng 1. Sau đó mạch xét cái giá của việc băm. Trùng mã có thể làm sai Jaccard, nhưng với hai bài báo, số cặp trùng kỳ vọng chỉ khoảng $1{,}16$. Tập còn $199\,968$ byte, nhưng so hai tập vẫn tới $10^5$ phép so, và cả kho là $5\cdot10^{16}$: đó là việc của mạch sau.

Chỗ hụt:
- "Khoảng một lần trùng" thì Jaccard đổi bao nhiêu, tức băm có an toàn không: **không rút ra được từ trang chiếu (s03-08)**. Bản trước có dòng "$1/u\approx10^{-5}$", bản này đã bỏ.
- Vì sao phải băm 9-shingle thành 4 byte thay vì dùng luôn 4-shingle, vốn cũng 4 byte: **không rút ra được từ trang chiếu (s03-02, s03-03)**. Dòng "cùng 4 byte như 4-shingle" của bản trước đã bị bỏ, nhưng không được chuyển vào H24 như đề xuất.

### 2. Từng phương pháp

**a) Chuẩn hóa khoảng trắng (CHUẨN-HÓA-KHOẢNG-TRẮNG)**
- *Ý tưởng:* đưa mọi cách ngắt dòng về một dạng trước khi cắt cửa sổ.
- *Từng bước:* đọc chuỗi từ trái sang phải; gặp một dãy ký tự trắng liền nhau thì thay cả dãy bằng một dấu cách; trả chuỗi mới.
- *Vì sao giải được:* `ab␣␣↵ab` thành `ab␣ab`, trùng bản kia (H8 lớp 1).
- *Khác cách trước:* TẠO-TẬP-SHINGLE cắt cửa sổ trên chuỗi gốc.
- *Vì sao phải chuẩn hóa trước khi cắt:* **bây giờ kể được** nhờ H27: cắt trước thì `␣␣` thành `␣`, một chuỗi chỉ một ký tự.
- *Chỗ hụt:* nhãn "giữ" dưới ký tự trắng đầu tiên (H8 lớp 1) dễ làm sinh viên hiểu là ký tự trắng đầu được giữ nguyên. Nếu dãy bắt đầu bằng `↵` thì sao? Theo listing thì cả dãy thành `␣`, nhưng hình lại nói "giữ". Quy tắc tổng quát **không rút ra được từ hình (s03-05)**. Ví dụ chỉ đúng vì ký tự đầu tình cờ là `␣`.
- *Chỗ hụt:* H27 không ghi tập kết quả của hàng "cắt rồi chuẩn hóa", nên sinh viên thấy có một chuỗi lạ nhưng không thấy Jaccard hỏng ra sao.

**b) Chọn độ dài $k$**
- *Ý tưởng:* chọn $k$ sao cho số chuỗi $k$ ký tự thường gặp lớn hơn nhiều số shingle của một tài liệu.
- *Vì sao giải được:* $20^4$ chỉ gấp 3,2 số shingle của bài báo, nên một bài báo chứa một phần lớn mọi chuỗi 4 ký tự, và hai bài lạ nhau vẫn chung nhiều. Ví dụ `ab`, `ba` với $k=1$ (Jaccard 1) gọi lại mạch 1. **Kể được.** Một cơ số 20, chấm "thư", ngoặc "gấp 1 600" đều đã có.
- *Chỗ hụt:*
  - Hai chấm dưới trục đo cái gì? H24 không có nhãn "số shingle" cho hàng chấm. Nhãn trục "20 ký tự thường gặp" lại thuộc về hàng vạch, không phải trục.
  - Chấm "bài báo: $49\,992$" là số 9-shingle, nhưng hình đem so với $20^4$ (chuỗi 4 ký tự). Sinh viên tinh ý sẽ hỏi sao lấy số của $k=9$ để so với $k=4$.

**c) Băm thành mã 4 byte ($g$)**
- *Ý tưởng:* thay mỗi shingle bằng một số trong $\{0,\ldots,B-1\}$, $B=2^{32}$, dùng một hàm chung cho cả kho.
- *Vì sao giải được:* mỗi mã 4 byte thay 9 byte ("9 byte thành 4", H7). Hàm chung cho cùng shingle cùng mã ở mọi tài liệu (s03-03), và cố định qua mọi lần chạy (s03-06). Vùng "băm có thể trùng" bên phải $2^{32}$ (H24) báo trước cái giá. **Kể được.**
- *Khác cách trước:* trước đây phần tử là chuỗi $k$ byte (hàng xám "mạch 2" trên H7).
- *Chỗ hụt:* lý do không dùng 4-shingle (xem mục 1).

**d) TẠO-TẬP-MÃ**
- *Ý tưởng:* như TẠO-TẬP-SHINGLE, thêm chuẩn hóa ở đầu và băm trước khi chèn.
- *Từng bước:* chuẩn hóa, đo độ dài, tạo tập rỗng. Với mỗi vị trí: cắt cửa sổ, tính mã, nếu mã chưa có thì chèn. Cuối cùng trả tập. Vòng lặp không chạy lần nào khi chuỗi ngắn hơn $k$.
- *Chạy tay:* lưới $4\times4$ cho mã 1, 6, 8, rồi 1 "đã có"; tập $\{1,6,8\}$, như bản kia, nên Jaccard 1. Ba ô xám 10, 11, 12 cho sinh viên tự kiểm $\{1,6,10,11,12\}$ và $1/3$. **Kể được đầy đủ.**
- *Chỗ hụt nhỏ:* $\mathrm{idx}$ không được định nghĩa trên trang. Sinh viên phải đoán từ thứ tự hàng của lưới và từ nhãn "$4\cdot2+0=8$" rằng `␣` có chỉ số 2.

**e) Mệnh đề (a): mã đơn ánh giữ Jaccard**
- Ví dụ $1/3$ thành $1/2$ với nhãn "hợp mất một", cột đối chứng "giữ nguyên", và câu "giao, hợp giữ số phần tử": **kể được đầy đủ**.
- Thiếu một nhịp nối: "16 mã khác nhau" của lưới ở s03-05 chính là đơn ánh. Sinh viên không được nhắc rằng chạy tay đã là một trường hợp của (a).

**f) Mệnh đề (b): số cặp trùng kỳ vọng**
- Kể được: số cặp nhân xác suất một cặp trùng; $B=2^{32}$ đã định nghĩa ở s03-03; thay số được $1{,}16$.
- Giả thiết "$g$ chọn ngẫu nhiên" không có trên trang, trong khi s03-06 vừa nói $g$ cố định như CRC32. Xác suất trong (b) lấy theo cái gì: **không rút ra được từ trang chiếu (s03-06, s03-08)**.
- "Tổng chỉ báo trùng của từng cặp" dùng một thuật ngữ mà sinh viên có thể chưa gặp. Vì sao kỳ vọng của tổng bằng tổng các xác suất: **chỉ kể được một nửa (s03-08)**.
- Hệ quả lên Jaccard: **không rút ra được (s03-08)**.

**g) Chi phí**
- Kể được: cộng bảng ra $O(\ell+w^*k)$; bộ nhớ $199\,968$ thay $449\,928$; cầu nối $10^5$ và $5\cdot10^{16}$.
- Bất biến của vòng lặp và trường hợp xấu nhất: **không có trên trang (s03-09)**.

### 3. Từng công thức chính

| Công thức (trang) | Kể được | Thiếu |
|---|---|---|
| Jaccard $2/6=1/3$ (s03-01) | Giao `ab`, `b␣`. Ba shingle "do ngắt dòng". `␣a` "bản kia: `↵a`". Hợp sáu phần tử. | — |
| $449\,928=49\,992\times9$ byte (s03-01) | Nhãn H6 cho phép nhân; hai thanh cùng tỷ lệ. | — |
| $20^k\gg$ số shingle (s03-02) | $20^4$ "quá sát", $20^5$, $20^9$ đủ xa; $2^{32}$ là số mã. | Nhãn "số shingle" cho hàng chấm; chấm bài báo là số của $k=9$. |
| $g(q)\in\{0,\ldots,B-1\}$, $B=2^{32}$ (s03-03) | Mỗi mã 4 byte, chung cả kho. | — |
| $w^*=\max(0,\ell^*-k+1)$ (s03-04) | Số cửa sổ sau chuẩn hóa; 0 khi $\ell^*<k$. | $w^*\le w$, cần cho "$\le4w$" ở s03-09. |
| $g(xy)=4\,\mathrm{idx}(x)+\mathrm{idx}(y)$ (s03-05) | Lưới 16 ô cho thấy hàm đơn ánh; ba nhãn thay số. | Chỉ số $\mathrm{idx}$ không ghi ở đầu hàng, đầu cột. |
| $\mathrm{SIM}(g(S),g(T))=\mathrm{SIM}(S,T)$ (s03-07) | Có cả phản ví dụ, đối chứng và câu lý giải. | — |
| $\mathbb E[N]\le\binom u2\cdot\frac1B$ (s03-08) | (1) số cặp, (2) xác suất; $u\le2\cdot49\,992$; $1{,}16$. | Giả thiết $g$ ngẫu nhiên; vì sao cộng theo cặp; Jaccard đổi cỡ $10^{-5}$ so với $1/6$. |
| $O(\ell+w^*k)$; $\le4w$ byte (s03-09) | Cộng bảng; $199\,968=4\cdot49\,992$. | Bất biến; xấu nhất. |

**Kết luận.** Bản này sửa được bốn chỗ hụt lớn của vòng trước:
- thứ tự trang;
- $B$ và gốc của $449\,928$;
- lưới đơn ánh;
- chuẩn hóa phải đi trước bước cắt.

Còn ba chỗ sinh viên chưa tự kể được:
1. Trùng mã đổi Jaccard bao nhiêu ở quy mô thật (s03-08). Đây là kết luận của nửa sau mạch, và là chỗ bị **lùi so với bản trước**.
2. $g$ cố định (s03-06) nhưng Mệnh đề (b) cần $g$ ngẫu nhiên, mà vế này lại không có trên s03-08.
3. Vì sao băm 9-shingle tốt hơn lưu thẳng 4-shingle (s03-02). Đây là **một ý bị mất** khi chuyển dòng "cùng 4 byte".

---

## Đề xuất lần trước: đã thực hiện đến đâu

| Đề xuất | Trang | Mức thực hiện | Đánh giá |
|---|---|---|---|
| 1. Đổi thứ tự, gộp hai trang ý tưởng, H7 dùng số thật, định nghĩa $B$ | s03-02, s03-03 | **Đã thực hiện.** | Tốt: cả ba giới hạn đã được thấy trước trang "ba quyết định"; H7 có số bài báo và hàng xám mạch 2; $B$ có mặt. Còn sót: H7 ghi "$49\,992$ cửa sổ", đúng ra phải là "$\le49\,992$", vì $\ell^*\le\ell$. "Việc của sinh viên" nói ghép *ô viền đậm* với giới hạn, nhưng chỉ hai ô viền đậm cho ba quyết định. Thuật ngữ tiếng Anh ở lần đầu (VP-DSFA-10) chưa có trên mặt trang s03-03. |
| 2. H24 một cơ số, chấm thư, "băm có thể trùng", neo mạch 1 | s03-02 | **Phần lớn.** | Tốt. Còn thiếu ngoặc "4-shingle: $3{,}7\cdot10^{-5}$ số mã", trong khi dòng "cùng 4 byte như 4-shingle" đã bỏ khỏi trang cũ, nên ý này mất hẳn. Chưa có nhãn "số shingle" cho hàng chấm. |
| 3. Lưới $4\times4$, giữ/bỏ, ô xám, lời giải trả lời thẳng, sửa bảng mạch | s03-05 | **Đã thực hiện.** | Tốt; bảng mạch đã khớp (câu hỏi Jaccard, "Lời giải:" sau năm lớp). Nhãn "giữ" ở ký tự trắng đầu cần sửa (đề xuất 3 dưới). |
| 4. s03-08: chú giải trong công thức, $B$, ý chứng minh, "Trực quan" có $10^{-5}$ | s03-08 | **Một phần, có chỗ lùi.** | Có $B$, có `\underbrace`, có "khoảng một lần trùng". Vế "$g$ ngẫu nhiên" không có, dù mục 4.3 của `storyboard-chung.md` ghi là có (cổng N4). "Cộng theo từng cặp" thành "tổng chỉ báo", khó với sinh viên. Dòng $1/u\approx10^{-5}$ bị chuyển xuống ghi chú diễn giả, trái quy ước "ý cần cho câu hỏi của mạch nằm trên mặt trang" (mục 2). |
| 5. Trang cài đặt, H27 | s03-06 | **Đã thực hiện.** | Đúng chỗ trong trình tự, hình đúng số liệu của câu tự kiểm tra 2. Hai chỗ sót: mất vế "không chọn ngẫu nhiên"; hàng "cắt rồi chuẩn hóa" không có hộp kết quả. |
| 6. H6 mang giới hạn bộ nhớ, đánh dấu `␣a` | s03-01 | **Đã thực hiện đủ.** | — |
| 7. H25 cột đối chứng, nhãn "đổi $1/6$" | s03-07 | **Đã thực hiện đủ.** | Mốc $1/6$ có rồi, nhưng s03-08 không dùng tới nó. |
| 8. Listing: sửa "Việc", vế $\max$, tô dòng mới | s03-04 | **Phần lớn.** | Việc và vế $\max$ đã sửa. Thiếu "$\le w$". Tô nền dòng mới chưa nhắc tới. |
| 9. s03-09: bất biến, bỏ "Mô hình", cầu nối đủ | s03-09 | **Một phần.** | Cầu nối $5\cdot10^{16}$ và dòng bộ nhớ đã có. "Mô hình: như TẠO-TẬP-SHINGLE." vẫn giữ. Bất biến chưa có; ghi chú §3.3 cũng chưa có câu tương ứng (P1). |
| 10. Câu (c) thay câu (b) | s03-10 | **Đã thực hiện.** | Lời giải (c) quá gọn (thiếu "trước băm: 0" và phép đếm hợp ba phần tử). Nhãn câu nhảy từ (a) sang (c). "Mục đích" và "Việc của sinh viên" vẫn là của câu (b) cũ. |

---

## Kiểm trình tự NT-DSFA-14 (bản hiện tại)

Mạch 3 là cải tiến, đi vòng gần đầy đủ (`storyboard-chung.md` mục 0.3). Lựa chọn này hợp lý vì có chạy tay và hai mệnh đề.

| # | Bước | Trang | Tình trạng |
|---|---|---|---|
| T1 | 1–2: giới hạn của thuật toán chính, ví dụ | s03-01 | **Đạt.** Hai giới hạn có hình và số. Giới hạn thứ ba ($k$ nhỏ) chỉ xuất hiện ở s03-02, nhưng vẫn đứng trước trang ý tưởng. Chấp nhận được, vì s03-02 là trang tính chất phát hiện ra giới hạn đó. |
| T2 | 3: ứng dụng | — | **Đạt.** Không nhắc lại; MOSS, winnowing không lên mặt trang; CRC32 ở s03-06 là chi tiết cài đặt, không phải ứng dụng. |
| T3 | 4: tính chất trước ý tưởng | s03-02 trước s03-03 | **Đạt** (đã sửa lỗi kẹp ở vòng trước). Còn lệch nhỏ: ghi chú đặt Nhận xét 05.7 trong §3.1 "Ý tưởng", storyboard gọi là "tính chất". Không phải lỗi, vì phép đếm $20^k$ so với số shingle và $2^{32}$ đúng là tính chất biện minh cho hai quyết định. |
| T4 | 5: ý tưởng | s03-03 | **Đạt.** |
| T5 | 6: mã giả có hàm con tên riêng, được gọi lại; chạy tay ngay sau; hình hiện dần | s03-04, s03-05 | **Đạt.** CHUẨN-HÓA-KHOẢNG-TRẮNG vẫn chỉ là một câu mô tả, theo đúng ghi chú (P1). Vì vậy lớp 1 của H8 gánh phần "từng bước", và nhãn "giữ" phải đúng với listing (đề xuất 3). |
| T6 | 7: cài đặt, không mã | s03-06 | **Đạt** (mới thêm). |
| T7 | 8: bất biến và cách giữ | s03-09 | **Thiếu.** Ghi chú §3.3 cần thêm câu trước (P1). |
| T8 | 8: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s03-04, s03-09 | Kỳ vọng và bộ nhớ có. Trường hợp $\ell^*<k$ ở s03-04 là trường hợp tốt nhất nhưng không được gọi tên. **Xấu nhất thiếu**: Mệnh đề 05.6(c) có cho mạch 2, §3.3 chưa có cho TẠO-TẬP-MÃ. |
| T9 | Chứng minh của tính chất | s03-07, s03-08 | (a) đạt. (b) thiếu vế giả thiết "$g$ ngẫu nhiên"; ý cộng theo cặp chỉ ở dạng "tổng chỉ báo". |
| T10 | Giới hạn mở mạch sau | s03-09 | **Đạt** ($10^5$, $5\cdot10^{16}$). |
| T11 | 10: bài tập cuối mạch | s03-10 | **Đạt về vị trí.** Đã luyện trùng mã. |

---

## Góp ý theo trang, xếp theo ưu tiên

### Ưu tiên 1: những chỗ sinh viên chưa kể lại được

**1. s03-08: đưa giả thiết, ý chứng minh và hệ quả lên mặt trang, vẫn dưới trần 40.** Ý chứng minh đưa vào `\underbrace` của công thức hiển thị (không tính số đếm); bỏ dòng `.formula-legend`.
- "**Mệnh đề.** Nếu $g$ chọn ngẫu nhiên, mỗi cặp shingle khác nhau trùng mã với xác suất $\le1/B$, thì" (khoảng 19)
- Công thức hiển thị:
  $\mathbb E[\underbrace{N}_{\text{số cặp trùng}}]=\underbrace{\textstyle\sum_{\text{cặp }q\ne q'}\Pr[g(q)=g(q')]}_{\text{cộng từng cặp}}\le\underbrace{\binom u2}_{\text{số cặp}}\cdot\underbrace{\tfrac1B}_{\text{mỗi cặp}},\quad u=\lvert S\cup T\rvert$
  Dấu "$=$" giữa là tuyến tính của kỳ vọng, đúng chứng minh ở ghi chú; sinh viên *thấy* phép cộng thay cho thuật ngữ "chỉ báo".
- "Hai bài báo: $u\le2\cdot49\,992$, $B=2^{32}$: $\mathbb E[N]\le1{,}16$." (khoảng 6)
- "**Trực quan.** Một lần trùng đổi Jaccard cỡ $1/u\approx10^{-5}$; ba phần tử: $1/6$." (khoảng 13). Câu này lấy từ đoạn sau chứng minh ở ghi chú, nối lại nhãn "đổi $1/6$" của H25.
- *Số đếm ước lượng:* khoảng 38. Cần đo lại bằng `deck_lint.py`.
- Sửa thêm mục 4.2 của `storyboard-chung.md` (bỏ "ở ghi chú diễn giả") và bảng "Câu hỏi trọng tâm": mạch 3 trả lời ở s03-07 (đơn ánh) và s03-08 (trùng mã), không phải s03-08 cho cả hai.

**2. s03-06: giữ vế "không chọn ngẫu nhiên" và cho hàng dưới của H27 một kết quả.**
- Dòng 2: "$g$ cố định cho cả kho, như CRC32: cùng chuỗi, cùng mã ở mọi lần chạy; không chọn ngẫu nhiên." (+3, khoảng 28 ≤ 30). Câu cuối có nguyên văn trong ghi chú §3.2. Nó làm vế "Nếu $g$ chọn ngẫu nhiên" ở s03-08 có nghĩa: mệnh đề là mô hình, CRC32 không thỏa đúng giả thiết.
- Ghi chú chưa có câu nào nói CRC32 "gần" thỏa giả thiết (b). Nếu tác giả muốn nói điều đó trên trang, phải thêm câu vào §3.3 trước (P1). Nếu không, chỉ để ghi chú diễn giả nói "(b) là mô hình".
- H27, hàng "cắt rồi chuẩn hóa": thêm hộp kết quả "$\{$`ab`, `b␣`, `␣`, `␣a`$\}$", nhãn "thừa `␣`". Nếu muốn có số, thêm nhãn "Jaccard $3/4$, không phải 1": so với $\{$`ab`, `b␣`, `␣a`$\}$ của `ab␣ab`, giao 3, hợp 4. Đây là phép tính lại, cần ghi vào mục 9. Hàng trên giữ $\{1,6,8\}$, hoặc đổi thành tập chuỗi cho cùng đơn vị với hàng dưới. Sinh viên sẽ thấy đảo thứ tự không chỉ sinh chuỗi lạ mà còn làm hai bản lại khác nhau.

**3. s03-05: nhãn lớp 1 của H8 đúng với listing; ghi $\mathrm{idx}$ trên lưới.**
- Lớp 1: thay "giữ" ở ký tự trắng đầu bằng một ngoặc nằm trên cả dãy `␣␣↵`, nhãn "cả dãy: một `␣`". Bỏ "bỏ" ở hai ký tự sau, hoặc giữ nhưng gạch cả ba ký tự và vẽ một `␣` mới bên dưới. Listing nói "thay mỗi dãy … bằng một dấu cách", nên hình phải là *thay cả dãy*, không phải *giữ cái đầu*.
- Lớp 0: đầu hàng và đầu cột của lưới ghi "a 0", "b 1", "`␣` 2", "`↵` 3". Như vậy $\mathrm{idx}$ được định nghĩa ngay trên hình, sinh viên tự tính được mọi ô.
- Lớp 1 thêm hộp $S$ rỗng, nhãn "*khởi tạo*", để đủ năm nhãn bước của listing.
- Số đếm không đổi (nhãn hình).

**4. s03-02: nhãn hàng của H24 và lý do không dùng 4-shingle.**
- Nhãn trục: "số chuỗi (thang log)".
- Hai nhãn hàng: "số shingle" cho hàng chấm, "số chuỗi $20^k$" cho hàng vạch. Chuyển "20 ký tự thường gặp" xuống làm chú thích của hàng vạch.
- Chấm bài báo: "bài báo: $\approx50\,000$", vì so với $20^4$ thì cần số cửa sổ 4 ký tự, không phải số 9-shingle $49\,992$.
- Thêm ngoặc từ vạch $20^4$ tới vạch $2^{32}$, nhãn "4-shingle: $3{,}7\cdot10^{-5}$". Thêm nhãn ở vùng phải $2^{32}$, cạnh $20^9$: "mã 9-shingle phủ kín". Cả hai số và ý đều có trong Nhận xét 05.7. Sinh viên sẽ thấy cùng 4 byte, 4-shingle chỉ dùng một góc nhỏ của không gian mã, còn 9-shingle băm ra trải hết.
- Mặt trang không đổi (23).

### Ưu tiên 2: dòng nối và thống nhất ký hiệu

**5. s03-09: bất biến và trường hợp xấu nhất** (sau khi thêm vào ghi chú §3.3).
- Câu cần thêm vào ghi chú: bất biến như chứng minh Mệnh đề 05.6, với $S=\{g(D^*[i:i+k]):i<j\}$; xấu nhất khi mọi mã cùng thùng, $O(\ell+w^*k+w^{*2})$.
- Trên trang:
  - thay "**Mô hình:** như TẠO-TẬP-SHINGLE." bằng "**Bất biến:** như TẠO-TẬP-SHINGLE, trên mã.";
  - rút dòng bộ nhớ thành "Kỳ vọng $O(\ell+w^*k)$; $\le4w$ byte: $199\,968$ thay $449\,928$." (bỏ "bộ nhớ", vì phép nhân đã có ở H6 và H7).
- *Số đếm ước lượng:* khoảng 40, cần đo lại. Nếu vượt, đưa "Bất biến" vào ghi chú diễn giả và chỉ để trường hợp xấu nhất trên trang.

**6. s03-04: "$w^*\le w$".** Sửa dòng vòng lặp thành "Vòng lặp chạy $w^*=\max(0,\ell^*-k+1)\le w$ lần; 0 lần khi $\ell^*<k$." Dòng này nối với "$\le4w$" ở s03-09, và gọi tên được trường hợp tốt nhất. Nếu khung cho phép, tô nền nhạt bốn dòng $D^*$, $\ell^*$, $v\leftarrow g(q)$, "chèn $v$" cho khớp hai ô "mới" của H7.

**7. s03-03: thuật ngữ, nhãn H7, "Việc của sinh viên".**
- VP-DSFA-10: bảng thuật ngữ ghi s03-03 là trang đầu của "chuẩn hóa khoảng trắng (whitespace normalization)" và "hàm băm (hash function)", nhưng mặt trang không có hai cụm này. Gợi ý dòng 1: "Chuẩn hóa khoảng trắng (whitespace normalization), $k$ đủ lớn, hàm băm (hash function): sửa ngắt dòng, tài liệu lạ Jaccard cao, bộ nhớ." Cần đo lại; trần 30.
- H7: "$\le49\,992$ cửa sổ".
- Hàng xám "mạch 2": ô dưới "chuẩn hóa" ghi "không có", để bốn nhãn thẳng hàng với năm ô.
- "Việc của sinh viên": hoặc viền mảnh ô "cửa sổ" kèm nhãn "chọn $k$", hoặc sửa thành "ghép mỗi nhãn quyết định với giới hạn".
- s03-07: tương tự, "trùng mã (collision)" chưa có trên mặt trang; có thể đặt vào tiêu đề "Trùng mã (collision) đổi Jaccard".

**8. s03-07: nối với chạy tay.** Thêm vào cột đối chứng của H25 nhãn "như lưới 16 mã". Không tính số đếm; sinh viên thấy s03-05 là một trường hợp của Mệnh đề (a).

### Ưu tiên 3: bài tập và trang tiêu đề

**9. s03-10.**
- Đánh lại nhãn câu thành (a), (b), nguồn ghi "Bài tập 05.2(a), (c)".
- Câu hỏi (b): "… chọn $g$ trùng mã **đúng một cặp** sao cho Jaccard thành $1/3$." Câu này đúng đề của ghi chú.
- Lời giải (b): "trước băm: $0$; `ab`, `cd` cùng mã 0: $\{0,1\}$, $\{0,2\}$, hợp 3, Jaccard $1/3$."
- Sửa "Mục đích" và "Việc của sinh viên" (hiện vẫn là "đếm byte", "đếm cửa sổ" của câu cũ).
- *Số đếm ước lượng:* khoảng 34 ≤ 40.

**10. s03-00.** Lead chưa nhắc $k$, trong khi keys có "độ dài $k$". Gợi ý: "Gộp khoảng trắng, chọn $k$ đủ lớn, băm 4 byte: tập nhỏ hơn, không phụ thuộc ngắt dòng."

---

## Cân đối số trang (NT-DSFA-16, trần 72)

| Thay đổi | Trang | Mạch 3 |
|---|---|---|
| Đề xuất 1–10 chỉ sửa trong trang có sẵn (chữ, nhãn hình, công thức hiển thị) | 0 | 11 |
| **Phần giảng** | | **72, không đổi** |

Không đề xuất thêm trang. Các trang gần trần cần đo lại sau khi sửa: s03-08 (khoảng 38/40), s03-09 (khoảng 40/40), s03-03 (thêm thuật ngữ, trần 30), s03-06 (khoảng 28/30).

---

## Chấm điểm

Bản này đã sửa được lỗi thứ tự, đưa $B$ và gốc của $449\,928$ lên trang, cho sinh viên *thấy* đơn ánh, và thêm trang cài đặt. Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ, ở ba chỗ:
- hệ quả của trùng mã lên Jaccard (s03-08, lùi so với bản trước);
- giả thiết "$g$ ngẫu nhiên" đặt cạnh "$g$ cố định" (s03-06, s03-08);
- lý do không dùng 4-shingle (s03-02).

Ý 3 còn hụt ở s03-08. Vì vậy ba tiêu chí có điều kiện vẫn dưới 9, dù đều tăng so với vòng trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
