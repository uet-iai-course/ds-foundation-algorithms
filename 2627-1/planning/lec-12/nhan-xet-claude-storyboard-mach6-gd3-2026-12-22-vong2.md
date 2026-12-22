# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Rà storyboard mạch 6 "Tổng kết", Bài 12, bản sửa v2 (`lec12-s06-00` … `s06-06`)

## Kể lại như sinh viên

*Tôi là sinh viên học phần lần đầu. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của bảy trang.*

### 1. Ý đồ của phần này

Phần này tổng kết cả bài và nói thẳng rằng trên bảng đăng ký học 400 khối, chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn (`s06-00`). `s06-01` hỏi lại "cấu trúc nào đạt 10 ms mỗi truy vấn?". Trang trả lời bằng năm thanh thời gian của 100 truy vấn điểm và ba kết luận: truy vấn điểm dùng B+-Tree có bộ đệm, nhiều điều kiện dùng TRỘN, còn khi khớp hơn 6 bản ghi thì quét. Sau đó bảng `s06-02` xếp mỗi loại truy vấn với cấu trúc, chi phí và giả thiết của nó. Mạch kết bằng bài 12.8, năm câu tự kiểm tra, bài về nhà và tài liệu.

So với bản trước, tôi kể được nhiều hơn: giờ đã thấy câu hỏi và ba câu trả lời cho cả hai bài toán. Vẫn còn ba chỗ hở:
- Câu "Nhắc lại" hỏi về "10 ms mỗi truy vấn", tức chỉ bài toán 1. Thanh trên hình lại tính cho 100 truy vấn, và tôi phải tự đổi 10 ms thành 1 000 ms. Câu hỏi của bài toán 2 là gì thì tôi không biết. **Không rút ra được từ trang chiếu (`s06-01`).**
- Hình không có vạch một giây. Vì vậy tôi không thấy ngay thanh nào "đạt", mà trên hình có tới hai thanh dưới 1 000 ms (820 và 410). **Không rút ra được (`s06-01`).**
- Kết luận "TRỘN hai danh sách, 8,2 ms" không ghi đo trên bảng nào. Nó đứng cạnh các thanh của `takes`, nên tôi hiểu là trên `takes`. **Không rút ra được (`s06-01`).**

### 2. Từng phương pháp, kể lại từ trang

| Phương pháp | Điều tôi kể được | Điều tôi không kể được |
|---|---|---|
| Quét | 4 400 ms cho 100 truy vấn, tức 44 ms một truy vấn. Thắng khi khớp hơn 6 bản ghi. | Cặp "khối · định vị" dưới thanh quét ghi **"1 · 1"**, giống hệt thanh băm (410 ms). Tôi không hiểu vì sao đọc 1 khối lại tốn gấp 10 lần băm. Đúng ra phải là "400 · 1". **Sai số liệu, `s06-01`.** |
| Tìm nhị phân | 9 khối, 9 lần định vị, 3 690 ms. Tôi thấy được rằng đọc 9 khối rời gần đắt bằng đọc 400 khối liền nhau, *nếu* thanh quét ghi đúng. | Dưới thanh này không có giả thiết nào (cần tệp xếp theo khóa). **Không rút ra được (`s06-01`).** |
| B+-Tree, truy vấn điểm | 5 khối, 5 lần định vị, 2 050 ms, "bộ đệm rỗng". Khi "ba mức đệm" thì còn 2 khối, 820 ms. Tôi suy ra được rằng ba mức trên không phải đọc đĩa. | — |
| Băm | 1 khối, 410 ms, "băm đều". Bảng ghi thêm "trong bộ nhớ". | Băm nhanh nhất nhưng kết luận lại chọn B+-Tree. Trang không nói băm không trả lời được truy vấn khoảng. Ô "trong bộ nhớ" nằm chung ô với "băm đều", nên tôi không biết giả thiết đó thuộc về B+-Tree hay băm. **Không rút ra được (`s06-01`, `s06-02`).** |
| Chỉ mục không phân cụm khi nhiều bản ghi khớp | Ô phải cho thấy một đường tăng theo $m$ cắt vạch 44 ms giữa $m=6$ và $m=7$. Khi $m=2\,000$ thì tốn ≥ 8 646,9 ms. | Vì sao đường lại tăng: mỗi bản ghi khớp tốn một lần định vị riêng. Dòng kết luận "khớp $m>6$: quét" bỏ mất điều kiện "không phân cụm", nên tôi tưởng mọi chỉ mục đều thua khi $m>6$. **Không rút ra được (`s06-01`).** |
| B+-Tree, truy vấn khoảng | Có một công thức chi phí. Giả thiết là "phân cụm, hay $m$ nhỏ"; trên `takes`, $m\le6$. | Ý tưởng "xuống lá đầu, đi ngang các lá" không có. **Không rút ra được (`s06-02`).** |
| TRỘN | Dùng cho nhiều điều kiện. Tối đa $\lvert L_1\rvert+\lvert L_2\rvert$ phép so, cần danh sách xếp theo định danh. Trên `takes` là 10 000. | 10 000 là phép so, khối hay ms? Nó hơn hay kém quét 44 ms? Ý "hai con trỏ cùng tiến" cũng không có. **Không rút ra được (`s06-02`).** |
| Bitmap | Hàng "ít giá trị", $\lceil n_r/w\rceil$, trên `takes` là 313. | $w$ là gì, 313 đo cái gì. Tôi cũng không biết bitmap là cách khác để trả lời bài toán 2 (nhiều điều kiện), vì cột "Truy vấn" chỉ ghi "ít giá trị". **Không rút ra được (`s06-02`).** |
| Chỉ mục đảo | Dùng cho từ khóa: $q$ lần tra, cộng $q\,t_S+\sum_ib_i\,t_T$. | $q$ và $b_i$ không được nhắc lại. **Không rút ra được (`s06-02`).** |

### 3. Từng công thức, kể lại từ trang

| Công thức | Kể lại được | Không kể lại được |
|---|---|---|
| $(4+m)\cdot4{,}1$ (`s06-01`, ô phải) | Chi phí tăng theo $m$. Khi vượt 44 thì quét rẻ hơn. | 4 là gì ($h_i$ nút chỉ mục), $m$ đo gì (bản ghi khớp, mỗi bản ghi một lần đọc rời), 4,1 là gì ($t_S+t_T$). **Không rút ra được (`s06-01`).** |
| 44 ms; ≥ 8 646,9 ms | 44 là một lần quét. | 44 = 1 định vị + 400 lần truyền. Vì sao là 8 646,9: 109 nút cộng 2 000 lần định vị, nhân 4,1. **Không rút ra được (`s06-01`).** |
| $h_i+1$; $1+c$ kỳ vọng | Mỗi mức một khối, cộng khối bản ghi. "1" là thùng chính. | $c$ là gì. **Không rút ra được (`s06-02`).** |
| $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | — | Ba số hạng đo gì. **Không rút ra được (`s06-02`).** |
| $\le\lvert L_1\rvert+\lvert L_2\rvert$ | Tổng độ dài hai danh sách là cận. | Vì sao mỗi phép so làm tiến ít nhất một con trỏ. **Không rút ra được (`s06-02`).** |
| $\lceil n_r/w\rceil$ | Số bản ghi chia cho một số nào đó. | $w$ là gì. **Không rút ra được (`s06-02`).** |
| $q\,t_S+\sum_ib_i\,t_T$ | Định vị và truyền, nếu tôi còn nhớ $t_S$, $t_T$. | Vì sao mỗi danh sách chỉ một lần định vị. **Không rút ra được (`s06-02`).** |
| $t_S+b_r\,t_T$ | Một lần định vị cộng $b_r$ lần truyền. | Phép thay số $4+400\cdot0{,}1=44$. **Không rút ra được (`s06-02`).** |
| $2h_i+1$ (`s06-03`) | Số nút tối đa phải ghi khi chèn. | Bằng bao nhiêu trên `takes` (9). |

**Hệ quả.** Ý 1 kể lại được phần lớn. Ý 2 tốt hơn bản trước ở nhóm truy vấn điểm, vì có cặp khối · định vị và giả thiết dưới thanh. Ý 3 vẫn hở ở mọi công thức của bảng và ở chính công thức của ô phải. Vì vậy "Ý đồ", "Hiểu trực quan" và "Liên kết ví dụ–toán" đều chưa đạt 9.

---

## Đối chiếu với nhận xét trước

| Đề xuất của lần trước | Đã làm? | Mức độ |
|---|---|---|
| `s06-00`: từ khóa "loại truy vấn · giả thiết · quét 44 ms" | Có | Tốt. |
| `s06-01`: nhắc lại câu hỏi trung tâm | Có một phần | Có dòng "Nhắc lại", nhưng câu hỏi bị thu hẹp thành "10 ms mỗi truy vấn", chỉ hợp bài toán 1. Câu hỏi trung tâm ở storyboard chung là "cấu trúc nào chỉ ra các khối cần đọc". |
| `s06-01`: trả lời cả hai bài toán | Có | Có ba ý kết luận, nhưng ý bài toán 2 lấy số 8,2 ms của VD 12.20. Số này đo trên **bảng giảng viên**, nơi quét chỉ tốn 4,4 ms, chứ không phải trên `takes`. Đặt cạnh thanh 44 ms thì sinh viên hiểu sai. |
| `s06-01`: bỏ khối `aligned` ba dòng | Có | Tốt. |
| `s06-01`: vạch 1 000 ms "1 giây", thanh đạt viền đậm | **Không** | Hình không có vạch, nên việc "nói giả thiết của thanh vừa một giây" không làm được bằng mắt. |
| `s06-01`: cặp "khối · định vị" dưới thanh | Có | **Thanh quét ghi sai thành "1 · 1"**, phải là "400 · 1". Đây đúng là con số mang bài học "định vị đắt", và nếu sai thì hai thanh "1 · 1" (4 400 và 410 ms) mâu thuẫn nhau. |
| `s06-01`: giả thiết dưới từng thanh | Có một phần | Chỉ ba giả thiết cho năm thanh. Quét và tìm nhị phân không có. Băm thiếu "chỉ điểm" hay "trong bộ nhớ", tức đúng lý do nó không được chọn. |
| `s06-01`: ô phải chi phí theo $m$, mốc $m=6$, mũi tên $m=2\,000$ | Có | Tốt, giữ đúng số "≥ 8 646,9" của ghi chú. Còn thiếu chú giải thành phần của $(4+m)\cdot4{,}1$ và chú thích "109 nút + 2 000 định vị". |
| `s06-01`: Giới hạn ứng dụng (PostgreSQL quét theo bitmap khối; bảng chỉ 1,6 MB) | Không | Chỉ ghi nguồn §15.3.2 ở `s06-06`. |
| `s06-02`: bốn ô lệch ghi chú (băm, bitmap, từ khóa, quét) | Có | Tốt. Hàng từ khóa và hàng quét đã theo đúng bảng §6. |
| `s06-02`: dòng "Ký hiệu:" | **Không** | Vẫn có $c$, $w$, $q$, $b_i$, $m$, $n$ mà không nhắc lại. |
| `s06-02`: cụm nhớ ý tưởng mỗi cấu trúc | Không | Mạch này được miễn "Hiểu trực quan", nhưng thiếu cụm này thì sinh viên không nối được công thức với cách chạy. |
| `s06-02`: cột số trên `takes` | Có | Cột trộn bốn đơn vị không ghi tên: khối (5; 1), ngưỡng ($m\le6$), phép so (10 000), phép AND (313), ms (44). |
| `s06-02`: nhãn xấu nhất / kỳ vọng | Có một phần | Tiêu đề cột ghi "≤: xấu nhất", nhưng hàng khoảng (là cận trên) không có "≤". |
| `s06-02`: đặt truy vấn cho trước trên mặt trang | **Không** | "Việc của sinh viên" trỏ tới "ba truy vấn ở `s06-04`", nhưng `s06-04` không có ba truy vấn (a), (b), (c) của §6. Chỉ câu 4 là phần tính số của (b). Tham chiếu này sai. |
| `s06-02`: cây chọn cấu trúc | Bác (điều phối 2026-12-22) | Chấp nhận quyết định. Đề xuất bên dưới vẫn giữ bảng. |
| `s06-03`: dòng nhắc lại $2h_i+1$ | Có | Tốt. Có thể thêm số trên `takes`. |
| `s06-04`: câu cho mục tiêu 5 và mục tiêu 3 | Mục tiêu 3 có. **Mục tiêu 5 chưa** | Câu 4 cho sẵn "B+-Tree phân cụm, $h_i=4$, $n=20$" rồi hỏi số nút. Đó là câu tính chi phí (mục tiêu 2), không phải câu *chọn* cấu trúc và nêu giả thiết hỏng. Câu 1 vẫn trùng nhãn "9 · 9" trên hình `s06-01`. |

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có khái niệm mới, nên các bước 5–7 và 9 (ý tưởng, mã giả và chạy tay, cài đặt, cải tiến) không áp dụng. Các bước còn lại xét theo chức năng tổng kết.

| Bước | Mạch 6 làm gì | Lệch |
|---|---|---|
| 1. Bài toán | Dòng "Nhắc lại" của `s06-01` | **Lệch.** Câu hỏi được viết lại theo mục tiêu 10 ms, chỉ phủ bài toán 1. Kết luận lại trả lời cả bài toán 2, nên câu hỏi và câu trả lời không cùng phạm vi. |
| 2. Ví dụ | `takes`, Tình huống 12.1 và 12.2 | **Lệch nhỏ.** Ý bài toán 2 dùng số của bảng giảng viên (VD 12.20) mà không ghi rõ. Ghi chú §6, lời giải (c), có sẵn một ví dụ trên `takes`: bitmap trên `semester` và `grade`, 2 khối bitmap, 313 phép AND. |
| 3. Ứng dụng thực tế | Hệ đăng ký môn học | **Lệch.** Vai trò trong hệ thật của Tình huống 12.2, mục "Giới hạn" (PostgreSQL đánh dấu khối trên bitmap rồi đọc theo thứ tự, nhưng vẫn thua quét) không lên trang. Tình huống 12.1 có giới hạn "1,6 MB, bộ đệm giữ cả bảng" cũng không lên trang. |
| 4. Tính chất, có chứng minh | Ô phải `s06-01` là bản hình của $(4+m)\cdot4{,}1\le44$ | Đã khá hơn nhiều. Còn lệch ở chỗ các thành phần của bất đẳng thức không có nhãn, và câu kết luận bỏ điều kiện "không phân cụm". |
| 8. Đánh giá | Cột chi phí, nhãn xấu nhất / kỳ vọng | **Lệch.** Hàng khoảng thiếu "≤". Cột `takes` không có đơn vị. Bảng không có cột bộ nhớ hay chi phí cập nhật, trong khi bài 12.8 ngay sau đó hỏi đúng về hai chi phí này. |
| 10. Bài tập cuối mạch | `s06-03` (12.8) | Đạt. Riêng `s06-04` không có câu nào kiểm mục tiêu 5, tức mục tiêu của chính mạch này. |
| Thứ tự trang | `s06-02` trỏ tới `s06-04` | **Lệch nhỏ.** "Việc của sinh viên" ở `s06-02` dựa vào câu hỏi hai trang sau, và các câu đó cũng không tồn tại. |

---

## Vấn đề và đề xuất theo trang

### `lec12-s06-00` — Trang tiêu đề
Đạt. Không cần sửa.

### `lec12-s06-01` — Vấn đề trung tâm (ưu tiên 1)

**Lỗi phải sửa ngay:** cặp khối · định vị của thanh quét phải là **"400 · 1"**, không phải "1 · 1".

**Đề xuất chính: đưa hai ô về cùng một đơn vị "ms mỗi truy vấn".** Hiện ô trái tính cho 100 truy vấn (4 400, 820, …), ô phải tính cho một truy vấn (44, 41, 45,1). Câu "Nhắc lại" lại nói 10 ms. Sinh viên thấy ba thang cho cùng một con số 44. Nếu đổi ô trái sang thang một truy vấn thì có ba cái lợi. Thứ nhất, nó khớp hình ba làn của `s01-04b` (có vạch "10 ms mỗi lượt"), nên mạch 6 khép đúng câu hỏi mạch 1 đã mở. Thứ hai, hai ô dùng chung trục dọc. Thứ ba, vạch 10 ms và vạch 44 ms nằm trên cùng thang.

**Hình `throughput-bars-slide.svg` đề xuất:**
- **Ô trái, "Một khóa, 100 lượt mỗi giây":**
  - năm thanh ngang, trục 0–45 ms: quét 44 (400 · 1), tìm nhị phân 36,9 (9 · 9), B+-Tree 20,5 (5 · 5), B+-Tree đệm 8,2 (2 · 2), băm 4,1 (1 · 1);
  - vạch đứng nét đứt ở 10 ms, nhãn "10 ms: 100 lượt/giây";
  - hai thanh trái vạch có viền đậm và chữ "đạt";
  - giả thiết dưới mỗi thanh (≤ 5 âm tiết): "đọc liền", "tệp xếp", "đệm rỗng", "đệm ba mức", "chỉ điểm, băm đều".
  - Nhãn "chỉ điểm" cạnh thanh băm trả lời luôn câu "vì sao không chọn băm".
- **Ô phải, "Nhiều bản ghi khớp, không phân cụm":** giữ như bản v2, thêm ba thứ:
  - chú giải ba phần của đường chi phí bằng ngoặc dưới nhãn: "4 nút" · "$m$ lần đọc rời" · "4,1 ms mỗi lần";
  - vạch 44 ghi "quét: 1 định vị + 400 khối";
  - vùng trái điểm $m=6$ (41 ms) tô nhạt, nhãn "chỉ mục rẻ hơn"; vùng phải điểm $m=7$ (45,1 ms) tô nhạt, nhãn "quét rẻ hơn". Nhãn chữ đi kèm tô màu, không dùng màu làm tín hiệu duy nhất.
  - Thay cụm "giao tại $m=6$ và $m=7$" bằng hai điểm nằm hai bên vạch. Đường chỉ cắt vạch ở giữa hai điểm đó.
  - Mũi tên ra khỏi khung giữ "$m$ = 2 000: ≥ 8 646,9 ms" và thêm chú thích nhỏ "109 nút + 2 000 lần đọc rời".

**Mặt trang đề xuất** (khoảng 30 từ):
- "**Nhắc lại:** cấu trúc nào chỉ ra các khối cần đọc?" (đúng câu hỏi trung tâm, phủ cả hai bài toán)
- "**Kết luận:**"
  - "một khóa: B+-Tree, 8,2 ms khi đệm ba mức trên;"
  - "nhiều điều kiện, ít giá trị: bitmap, 2 khối, 313 phép AND;" (số trên `takes`, từ §6 lời giải (c)). Nếu giữ TRỘN thì ghi "TRỘN danh sách định danh, chỉ đọc khối của phần giao", và không đặt số 8,2 ms của bảng giảng viên cạnh thanh `takes`.
  - "chỉ mục không phân cụm, $m>6$: quét rẻ hơn."
- Nếu còn chỗ dưới trần 30, thêm một dòng ứng dụng thật lấy từ Tình huống 12.2: "PostgreSQL gom khối cần đọc, vẫn đọc gần đủ 400 khối". Nếu không còn chỗ, đưa dòng này xuống ghi chú diễn giả.

Với hình này, sinh viên tự kể được hai điều. Chỉ mục thắng vì nó đọc ít lần đọc rời. Chỉ mục thua khi mỗi bản ghi khớp lại tốn một lần đọc rời, và điều đó xảy ra ở $m=7$.

### `lec12-s06-02` — Bảng tổng kết (ưu tiên 2)

1. **Gắn bảng vào hai bài toán.** Ô đầu của cột "Truy vấn" ghi nhóm:
   - "điểm", "khoảng" thuộc **bài toán 1**;
   - "nhiều điều kiện", "nhiều điều kiện, ít giá trị", "từ khóa" thuộc **bài toán 2**;
   - "khớp phần lớn" dùng cho cả hai.
   - Có thể dùng một đường kẻ ngang đậm giữa hai nhóm. Hàng "ít giá trị" nên ghi đủ "nhiều điều kiện, ít giá trị" như ghi chú §6.
2. **Tách giả thiết theo cấu trúc** ở hàng điểm: "B+-Tree: —; băm: băm đều, trong bộ nhớ". Cách khác là tách thành hai hàng. Đây là lý do thanh băm không được chọn ở `s06-01`.
3. **Đơn vị trong cột `takes`:** "5 khối; 1 khối", "5 nút (8 bản ghi)" thay cho "$m\le6$" (số của §6 lời giải (b)); "10 000 phép so"; "313 phép AND"; "44 ms". Ngưỡng $m\le6$ chuyển sang cột giả thiết: "phân cụm, hay $m\le6$".
4. **Dòng "Ký hiệu:"** dưới bảng: "$c$ thùng tràn; $m$ bản ghi khớp; $w$ bit mỗi từ; $q$ số từ khóa; $b_i$ khối danh sách $i$".
5. **Thêm "≤"** cho chi phí hàng khoảng.
6. **Giữ trần 60 từ.** Ba việc trên thêm khoảng 15 từ. Để bù:
   - đưa "kỳ vọng" xuống ghi chú diễn giả, như storyboard đã dự phòng;
   - rút "liền nhau, xếp" thành "xếp";
   - bỏ cụm nhớ ý tưởng nếu vẫn vượt trần, vì mạch được miễn "Hiểu trực quan".
7. **Sửa "Việc của sinh viên":** bỏ tham chiếu tới `s06-04`. Đặt ngay dưới bảng câu "**Câu hỏi:** mọi bản ghi của một sinh viên: hàng nào, hỏng khi nào?". Đây là câu (b) của §6, nối thẳng với hàng khoảng và mốc $m\le6$.

### `lec12-s06-03` — Bài tập 12.8
Đạt. Có thể thêm số vào dòng nhắc lại: "trên `takes` ($h_i=4$): tới 9 nút mỗi chỉ mục". Sinh viên khi đó tự nhân với số chỉ mục, và thấy chi phí chèn tăng theo số tổ hợp thuộc tính.

### `lec12-s06-04` — Câu hỏi tự kiểm tra
- **Câu 1** trùng nhãn "9 · 9" trên hình `s06-01`. Đề xuất thay bằng §6(c): "`semester` và `grade`, vài giá trị: cấu trúc nào, hỏng khi?". Câu này kiểm mục tiêu 5.
- **Câu 4** viết lại để hỏi *chọn*, không cho sẵn cấu trúc: "8 bản ghi của một sinh viên: cấu trúc nào, mấy nút, hỏng khi?". Như vậy là đủ câu (b) của §6.
- **Giữ trần 40:** rút câu 2 thành "KHÔNG: vì sao cần $E$?".

### `lec12-s06-05` — Bài tập về nhà
Đủ 12.1–12.18. Nhỏ: 12.8 được làm trên lớp ở `s06-03` nhưng không ghi "(trên lớp)" như 12.9, 12.11, 12.13 và 12.15.

### `lec12-s06-06` — Tài liệu tham khảo
- Quyết định ghi "§15.3.2 ghi riêng", nhưng mặt trang vẫn viết gộp "§15.3.2–15.3.3".
- Ghi chú còn trỏ tới §14.6.1 và Note 15.1 (trộn danh sách, nguồn của mạch 4). Nên thêm hai mục này.

---

## Tóm tắt ưu tiên

1. **`s06-01`:**
   - sửa cặp "400 · 1" của thanh quét;
   - đưa ô trái về thang ms mỗi truy vấn, có vạch 10 ms;
   - dùng giả thiết "chỉ điểm" để giải thích vì sao không chọn băm;
   - chú giải ba thành phần của $(4+m)\cdot4{,}1$;
   - "Nhắc lại" đúng câu hỏi trung tâm;
   - ý bài toán 2 dùng số trên `takes` (bitmap: 2 khối, 313 AND);
   - kết luận thứ ba ghi "không phân cụm".
2. **`s06-02`:**
   - nhóm hàng theo hai bài toán;
   - tách giả thiết của băm khỏi B+-Tree;
   - ghi đơn vị trong cột `takes`;
   - thêm dòng ký hiệu và "≤" cho hàng khoảng;
   - đặt câu hỏi (b) trên mặt trang, bỏ tham chiếu sai tới `s06-04`.
3. **`s06-04`:** hai câu chọn cấu trúc (§6 (b), (c)) cho mục tiêu 5; bỏ câu 1 trùng hình.
4. **Nhỏ:** số 9 nút ở `s06-03`; "(trên lớp)" cho 12.8 ở `s06-05`; §15.3.2, §14.6.1, Note 15.1 ở `s06-06`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7 |
