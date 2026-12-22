# Nhận xét của Claude CLI (thay Codex): mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 11 trang (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: Mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (Bài 13)

Tôi đã đọc 11 ảnh trong `trang/`, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

**Kết luận chính:** tôi không thấy đề xuất nào của lần trước được thực hiện trên mặt trang. Mọi chỗ lần trước ghi "Chưa" vẫn còn nguyên, kể cả vài lỗi chữ nhỏ:

- lec13-s01-02: vẫn chưa định nghĩa f_r và M.
- lec13-s01-05: vẫn là "bộ nhớ M = 3 hay 25 khối".
- lec13-s01-07: vẫn ghi "lá: ở bộ đệm" và không có M = 3.
- lec13-s01-08: vẫn là "Lời giải: 10 000: mỗi con trỏ một lần định vị." và "Trực quan. Khối liền: một lần định vị."; nhãn "truyền 1 000" vẫn thiếu đơn vị.
- lec13-s01-09: vẫn ghi "xét 35 cặp", chưa nối với bảng sinh viên và bảng đăng ký học.
- lec13-s01-10: vẫn là "Giả thiết: xấu nhất, M = 3" kèm dòng "tốt nhất: s vừa bộ nhớ".
- lec13-s01-11: vẫn có "ORDER   BY" thừa khoảng trắng, và vẫn đứng cuối mạch.

Có hai khả năng: ảnh được chụp trước khi sửa, hoặc phần sửa chưa được đưa vào bản dựng. Nên kiểm lại bản dựng trước khi sửa tiếp. Vì mặt trang không đổi, điểm cũng giữ như lần trước.

- **Số trang:** mạch 1 đến mạch 6 có 11 + 13 + 11 + 12 + 18 + 7 = 72 trang, đúng trần NT-DSFA-15.
- **`fragment`:** `mach.md` không có dấu ⟨bấm⟩ nào, nên đúng quy tắc.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc chữ và hình trên 11 trang.*

### 1. Ý đồ của phần này

Hai bảng nằm trên đĩa: sinh viên 100 khối, đăng ký học 400 khối. Bộ nhớ nhỏ hơn hẳn, chỉ 3 khối. Cần sắp một bảng hoặc ghép hai bảng theo ID. Chi phí tính bằng số lần truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms, nên mỗi lần nhảy đầu đọc đắt bằng 40 lần truyền.

Mạch đi như sau:
1. Phát biểu bài toán sắp (s06) và bài toán ghép (s09).
2. Đo hai cách ngây thơ. Sắp qua chỉ mục tốn 41 000 ms, gấp 932 lần một lần quét 44 ms. Vòng lặp lồng tốn 141 640 đến 220 410 ms.
3. Kết bằng ứng dụng và câu "đọc khối liền nhau, ít lần".

Phụ đề s01, "đọc mỗi khối vài lần", nối với nhãn "mỗi khối: 25 lần" ở s08. Đây là sợi chỉ tốt, tôi nắm được.

**Hai chỗ chưa ổn:**
- **Vai trò của "hay 25 khối": không rút ra được từ trang chiếu (lec13-s01-05).** Cả mạch chỉ dùng M = 3.
- Lý do thực tế cần sắp hay ghép (ORDER BY, mọi phép kết nối) chỉ hiện ở trang cuối (lec13-s01-11), sau khi đã học xong cả hai cách làm.

### 2. Các phương pháp xuất hiện

**(a) Bài toán sắp xếp ngoài (lec13-s01-06)**
- Đọc được đầu vào, đầu ra và khóa ("A: chữ, rồi số").
- Khung "bộ nhớ: M = 3" bao 3 trên 12 ô, nên tôi tự thấy chỗ khó: a14 nằm cuối đĩa mà phải đứng đầu kết quả.
- "chuyển thẳng, không ghi đĩa" cho biết kết quả cuối không bị tính lần ghi.

**(b) Sắp qua B+-Tree không phân cụm (lec13-s01-07, lec13-s01-08)**
- *Ý tưởng:* lá đã xếp theo ID, nên đi lá từ trái sang phải là ra thứ tự đã sắp.
- *Các bước:* lần lượt theo từng con trỏ ở lá: định vị tới khối mà con trỏ chỉ vào, đọc khối, lấy bản ghi ra.
- *Vì sao đúng:* thứ tự lá là thứ tự ID.
- *Vì sao đắt:* các khối đích nằm rải rác nên mỗi con trỏ tốn một lần định vị. Ô "2, 6" cho thấy một khối bị ghé hai lần. Nhãn "mỗi khối: 25 lần" cho biết 400 · 25 = 10 000.
- **Vì sao lần ghé thứ hai phải đọc lại khối: không rút ra được từ trang chiếu (lec13-s01-07, lec13-s01-08).** s02 nói "khối ở bộ đệm không tốn I/O", hình lại ghi "lá: ở bộ đệm", còn M = 3 không có trên hai trang này.
- *Khác "quét, chưa sắp" ở đâu:* quét đọc mỗi khối một lần với một lần định vị. Nhưng **lý do 44 ms là "mốc dưới" (cách sắp nào cũng phải đọc mỗi khối ít nhất một lần): không rút ra được từ trang chiếu (lec13-s01-08)**. Tôi phải tự suy ra.

**(c) Bài toán kết nối (lec13-s01-09)**
- Đọc được: xét 35 cặp, 5 cặp khớp. "a3 · aA = a3A" là bản ghi ghép. f7, q6, cL không ghép với ai.
- **Hình 7 × 5 này đứng thay cho sinh viên ⋈ đăng ký học: không rút ra được từ trang chiếu (lec13-s01-09).**

**(d) Vòng lặp lồng (lec13-s01-10)**
- *Ý tưởng:* mỗi bản ghi của r quét toàn bộ s (lấy từ tiêu đề).
- *Các bước:*
  1. Định vị tới khối kế tiếp của r và đọc lên, ứng với (4) và (2).
  2. Với từng bản ghi trong khối: quay về đầu s rồi đọc từng khối của s, ứng với (3) và (1).
  3. Cặp nào thỏa θ thì đưa vào khối ra.
- *Vì sao đúng:* "mỗi cặp xét một lần".
- *Khác (b) ở đâu:* s được đọc liền, nên mỗi lần quét chỉ tốn một lần định vị, nhưng s bị quét n_r lần. Cả hai cách thua vì **đọc lại**: (b) đọc lại do rải rác, (d) đọc lại do quét lặp. Tôi nối được ý này nhờ câu kết luận ở s11; trang s10 không nói.
- **Điều kiện của dòng "tốt nhất: s vừa bộ nhớ" (bao nhiêu khối, s là bảng nào): không rút ra được từ trang chiếu (lec13-s01-10).** Dòng này còn đứng ngay dưới "Giả thiết: xấu nhất, M = 3".
- **Vì sao bảng đăng ký học, bảng lớn hơn, làm ngoài lại rẻ hơn: không rút ra được từ trang chiếu (lec13-s01-10).** Tôi phải tự so 10 000 · 100 với 5 000 · 400.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| b·t_T + S·t_S; t_S = 40 t_T (s02, s08) | Số khối truyền nhân 0,1 ms cộng số lần nhảy đầu đọc nhân 4 ms. Màu nâu đỏ là truyền, màu xanh là định vị, khớp với hai thanh ở s08. | Đủ. |
| b_r = ⌈n_r/f_r⌉ (s02) | Số khối bằng số bản ghi chia số bản ghi mỗi khối, làm tròn lên. | f_r chưa được định nghĩa tại s02; phải đợi tiêu đề cột ở s05. M cũng chưa được định nghĩa. |
| 10 000(t_S + t_T) = 41 000; 400·0,1 + 1·4 = 44 (s08) | Mỗi bản ghi tốn một lần định vị và một lần truyền. Quét thì đọc 400 khối liền nhau, chỉ một lần định vị. | **Lý do đọc lại: không rút ra được từ trang chiếu (s07, s08).** Nhãn "truyền 1 000" không ghi đơn vị, dễ đọc thành 1 000 lần truyền, mâu thuẫn với 10 000. Chưa có dạng tổng quát n_r(t_S + t_T). |
| r ⋈_θ s (s09) | Xét mọi cặp, giữ cặp thỏa θ, nối hai bản ghi thành một. | Đủ. |
| Truyền n_r b_s + b_r; định vị n_r + b_r (s10) | Các nhãn (1)–(4) gắn đúng với dòng mã giả. | Dòng "tốt nhất" không có công thức (b_r + b_s; 2) và không có điều kiện. Công thức không được thử trên dữ liệu nhỏ ở s09. |

**Tóm lại:** bốn chỗ "không rút ra được" của lần trước vẫn còn: đọc lại (s07, s08), điều kiện tốt nhất (s10), vai trò của 25 khối (s05), và mối nối hình s09 với bài toán mẫu.

---

## Đề xuất lần trước: đã làm gì

| Trang | Đề xuất lần trước | Trạng thái |
|---|---|---|
| s02 | Định nghĩa f_r, M | Chưa |
| s05 | Nói rõ vai trò của 25 khối | Chưa |
| s07 | Ghi "Bộ nhớ M = 3"; đổi nhãn "lá: ở bộ đệm"; hỏi cả số lần truyền | Chưa |
| s08 | Hình nhỏ "khối 2, 6 đã bị đẩy ra"; lời giải n_r(t_S + t_T); "truyền 1 000 ms"; "mốc dưới: mỗi khối 1 lần" | Chưa |
| s09 | Nối với sinh viên ⋈ đăng ký học; ghi 7 × 5; một dòng ứng dụng | Chưa |
| s10 | Điều kiện của dòng tốt nhất; "không phụ thuộc dữ liệu"; dòng kiểm số; "θ tùy ý"; cột "Ngoài (r)" | Chưa |
| s11 | Tách ứng dụng theo bài toán, đặt ngay sau bài toán; sửa "ORDER   BY" | Chưa |
| — | Trang bài tập cuối mạch, bù bằng gộp s03 với s04 | Chưa |

Những gì lần trước ghi nhận là đã làm tốt vẫn còn: ô "2, 6" ở s07, nhãn "mỗi khối: 25 lần" và "chậm 932 lần" ở s08, "xét 35 cặp · 5 cặp khớp" ở s09, mã giả có I/O gắn nhãn (1)–(4) ở s10.

**Sửa một lỗi trong nhận xét trước.** Câu bài tập (c) lần trước đề xuất, "Vì sao quan hệ ngoài có ít bản ghi thì rẻ hơn?", **sai với chính bảng s10**: đăng ký học có 10 000 bản ghi, làm ngoài vẫn rẻ hơn (1 000 400 so với 2 000 100 lần truyền). Lý do: n_r·b_s ≈ n_r·n_s/f_s. Tích n_r·n_s như nhau dù chọn bảng nào làm ngoài, nên cách rẻ hơn là cách đặt bảng có f lớn hơn làm quan hệ trong. Câu đúng có ở mục bài tập bên dưới.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu của cả hai bài toán. Sắp qua chỉ mục (s07, s08) đóng vai *ví dụ / cách ngây thơ*. Vòng lặp lồng (s10) là *thuật toán phụ* làm mốc, chỉ cần vòng rút gọn.

| Bước | Sắp xếp ngoài | Kết nối |
|---|---|---|
| Bài toán | s06 ✓ | s09 ✓ |
| Ví dụ | s06 (12 bản ghi), s07–s08 ✓; thiếu lý do đọc lại | hình s09 ✓; chưa nối với bảng mẫu |
| Ứng dụng thực tế | **lệch: s11, cuối mạch** | **lệch: s11, sau thuật toán s10** |
| Tính chất | mạch 2 (lec13-s02-02) ✓ | mạch 4 (lec13-s04-01), **sau** s10 |
| Thuật toán phụ, vòng rút gọn | — | s10: ý tưởng ✓, mã giả ✓, độ phức tạp ✓ nhưng lẫn tốt nhất với xấu nhất, thiếu điều kiện, thiếu trường hợp trung bình |
| Bài tập cuối mạch | **thiếu** | **thiếu** |

**Các chỗ lệch:**

1. **lec13-s01-11 (ứng dụng):** mỗi bài toán được nêu ứng dụng đúng một lần, nhưng gộp cả hai vào một trang đặt ở cuối. Ứng dụng sắp ngoài phải đứng ngay sau s08. Ứng dụng kết nối phải đứng ngay sau s09, trước s10. Dòng "bộ thực thi truy vấn" lại không gọi tên hệ thống thật nào.
2. **lec13-s01-10 (thuật toán phụ trước tính chất):** s10 dùng ngầm tính chất "θ tùy ý thì phải xét mọi cặp", mà tính chất này đến lec13-s04-01 mới nêu. Sửa rẻ nhất: viết tính chất ngay vào chú thích mã giả.
3. **lec13-s01-10 (đánh giá):** dòng "tốt nhất" đứng dưới chữ "xấu nhất" mà không có điều kiện. Trang không nói gì về trường hợp trung bình; chỉ cần ghi "không phụ thuộc dữ liệu".
   - Ngoài ra, lec13-s04-08 có dòng "tốt nhất" **cùng số 500 · 2 · 58** nhưng điều kiện khác (b_r ≤ M − 2, tức quan hệ **ngoài** vừa bộ nhớ). Ở s10, quan hệ vừa bộ nhớ là quan hệ **trong**.
   - Nếu s10 không ghi điều kiện, tới mạch 4 sinh viên sẽ lẫn hai dòng này.
4. **lec13-s01-08 (độ phức tạp):** sắp qua chỉ mục chưa có dạng tổng quát n_r(t_S + t_T). Các mạch sau đều dùng dạng có biến: "400·(t_S + t_T)" ở lec13-s02-02, "b_r(t_S + t_T)" ở lec13-s05-04.
5. **Bài tập cuối mạch:** chưa có. Mạch 2 đến mạch 5 đều có trang bài tập. Bài tập 13.1 là số duy nhất trong 13.1–13.5 chưa có trên trang nào.

---

## Góp ý theo trang

Lần sửa trước có vẻ chưa được áp dụng. Vì vậy tôi chia đề xuất thành **gói A**: chỉ sửa chữ và nhãn, không vẽ lại hình, không đổi số trang. Gói A đã đủ để gỡ cả bốn chỗ "không rút ra được". **Gói B** là phần sắp lại trình tự.

### Gói A, ưu tiên 1: lec13-s01-07 và lec13-s01-08, mắt xích "đọc lại"

Hình s07 thật ra đã có sẵn lời giải. Giữa con trỏ 2 và con trỏ 6, thuật toán đọc đúng 3 khối khác (của con trỏ 3, 4, 5), bằng M. Chỉ cần ghi M = 3 lên hình là sinh viên tự thấy khối "2, 6" đã bị đẩy ra.

- **s07, chữ:** thêm dòng "Bộ nhớ M = 3 khối; 25 bản ghi mỗi khối." Đổi câu hỏi thành "mấy lần **truyền**, mấy lần định vị: 4, 400 hay 10 000?".
- **s07, nhãn lá:** đổi "lá: ở bộ đệm" thành "chỉ mục: không tính I/O". Nhãn cũ va với M = 3.
- **s07, hình:** dưới ô "2, 6", cạnh nhãn hiện có, thêm một dòng chữ nhỏ: "giữa 2 và 6: đọc khối của 3, 4, 5 → bộ nhớ đầy, khối 2, 6 bị đẩy ra". Không cần vẽ thêm gì.
- **s08, lời giải:** viết lại thành:
  - "Lời giải: 10 000 lần định vị **và** 10 000 lần truyền: khối cần tiếp theo gần như luôn đã rời bộ nhớ 3 khối, nên phải đọc lại."
  - "Tổng quát: n_r(t_S + t_T), n_r = 10 000."
  - Thay câu "Trực quan. Khối liền: một lần định vị." (lặp lại s06) bằng "Trực quan. Mốc dưới: mỗi khối đọc ít nhất một lần."
- **s08, góc phải trên:** bỏ khối ngoặc "(1) truyền · (2) định vị". Nó lặp lại s02, và màu trên hai dòng số cùng hai thanh đã mang sẵn ý này. Đặt dòng n_r(t_S + t_T) vào chỗ trống đó.
- **s08, thanh:** đổi "truyền 1 000" thành "truyền 1 000 ms". Đổi "mốc dưới" thành "mốc dưới: mỗi khối 1 lần", cho song song với "mỗi khối: 25 lần" (cùng đơn vị với lec13-s06-03).

### Gói A, ưu tiên 2: lec13-s01-10

- **Dòng giả thiết:** đổi thành "Giả thiết: M = 3 (xấu nhất). Chi phí chỉ phụ thuộc kích thước và M, không phụ thuộc dữ liệu."
- **Dòng tốt nhất:** đổi thành "tốt nhất: s vừa bộ nhớ, M ≥ b_s + 2 (s = sinh viên: M ≥ 102) | 500 = b_r + b_s | 2 | 58". Ngưỡng 102 trùng với lec13-s04-08, nhưng ghi rõ rằng ở đây bảng vừa bộ nhớ là **quan hệ trong**.
- **Tiêu đề cột:** đổi "Ngoài" thành "Ngoài (r)".
- **Chú thích dòng cuối mã giả:** viết thành "▷ θ tùy ý: phải xét mọi cặp, mỗi cặp một lần". Chú thích này mang luôn tính chất của bài toán, nên không cần đảo trang.
- **Tùy chọn (tăng Liên kết ví dụ–toán):** thêm một dòng bảng "dữ liệu s09, 2 bản ghi/khối | 7·3 + 4 = 25 | 7 + 4 = 11 | —". Đây là điểm so sánh sẵn cho lec13-s04-05 (10 · 4 trên cùng dữ liệu).

### Gói A, ưu tiên 3: lec13-s01-09, lec13-s01-05, lec13-s01-02 (sửa chữ)

- **s09:** thêm "Bài toán mẫu: sinh viên ⋈ đăng ký học, A = ID; hình: bản thu nhỏ." Đổi "xét 35 cặp" thành "xét 7 × 5 = 35 cặp".
- **s05:** thêm dưới khung: "Mạch này: hai cách ngây thơ, M = 3. Mạch 2–5: cách tốt, so M = 3 với M = 25."
- **s02:** thêm vào dòng Ký hiệu: "f_r: bản ghi mỗi khối; M: số khối bộ nhớ."
- **s11:** sửa "ORDER   BY" thành "ORDER BY".

### Gói B, ưu tiên 4: ứng dụng đặt đúng chỗ (0 trang)

- **Chuyển s11 lên ngay sau s08**, đổi tiêu đề thành "Ứng dụng của sắp xếp ngoài". Ba dòng:
  - PostgreSQL: ORDER BY hoặc CREATE INDEX vượt `work_mem`; `EXPLAIN ANALYZE` in "Sort Method: external merge". Nếu được, thêm ảnh chụp đúng dòng này.
  - Hadoop: sắp trước Reduce.
  - Kết nối trộn cần hai đầu vào đã sắp (mạch 5).
- **Ứng dụng của kết nối thành một dòng trên s09**, đặt ở khoảng trống bên trái hình: "Ứng dụng: mọi truy vấn ghép nhiều bảng. Bộ tối ưu của PostgreSQL, MySQL ước lượng b·t_T + S·t_S cho từng thuật toán kết nối rồi chọn cách rẻ nhất (mạch 4–6)." Dòng này thay dòng "bộ thực thi truy vấn" vốn mơ hồ.
- Câu "Kết luận: đọc khối liền nhau, ít lần." chuyển xuống trang bài tập.

### Gói B, ưu tiên 5: trang bài tập cuối mạch (+1 trang, bù bằng gộp lec13-s01-03 với lec13-s01-04)

- **Bù trang:** gộp "Mục tiêu học tập" (s03) và "Nội dung" (s04) thành một trang hai cột: 5 mục tiêu bên trái, 7 mục nội dung bên phải. Cả hai trang hiện trống quá nửa.
- **Nội dung:** Bài tập 13.1 của ghi chú nếu hợp với mạch này. Nếu không, dùng ba câu có đáp số:
  - **(a)** Sắp bảng sinh viên qua chỉ mục không phân cụm, M = 3: bao nhiêu lần truyền, lần định vị, bao nhiêu ms? *Đáp số:* 5 000 và 5 000; 5 000 · 4,1 = 20 500 ms, so với mốc dưới 100 · 0,1 + 4 = 14 ms.
  - **(b)** Dữ liệu s09, 2 bản ghi mỗi khối, s làm ngoài: bao nhiêu lần truyền, lần định vị? *Đáp số:* 5 · 4 + 3 = 23 lần truyền, 5 + 3 = 8 lần định vị, so với 25 · 11 khi r làm ngoài.
  - **(c)** Ở (b), quan hệ ngoài ít bản ghi hơn thì rẻ hơn. Ở bảng s10, đăng ký học (nhiều bản ghi hơn) làm ngoài lại rẻ hơn. Vì sao? *Gợi ý:* n_r·b_s ≈ n_r·n_s/f_s; tích n_r·n_s không đổi khi đổi vai, nên nên đặt bảng có f lớn hơn làm quan hệ trong.
  - Dòng cuối trang: "Kết luận: đọc khối liền nhau, ít lần."

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Gói A: sửa trong s02, s05, s07, s08, s09, s10, s11 | 0 |
| s11 chuyển lên sau s08; ứng dụng kết nối thành một dòng trên s09 | 0 |
| Thêm trang bài tập cuối mạch | +1 |
| Gộp s03 với s04 | −1 |
| **Tổng mạch 1–6** | **72** |

## Thứ tự ưu tiên sửa

1. **Kiểm bản dựng:** ảnh hiện tại không phản ánh lần sửa nào.
2. **s07, s08:** ghi "M = 3" và "giữa 2 và 6: đọc 3, 4, 5 → bị đẩy ra"; lời giải có cả truyền lẫn định vị và dạng n_r(t_S + t_T); thêm "ms" và "mỗi khối 1 lần" vào nhãn thanh.
3. **s10:** điều kiện M ≥ b_s + 2 (s = sinh viên); "không phụ thuộc dữ liệu"; "θ tùy ý: xét mọi cặp".
4. **s09, s05, s02:** nối hình với bảng mẫu; nói vai trò của 25 khối; định nghĩa f_r và M.
5. **s11 và trang bài tập:** đặt mỗi ứng dụng ngay sau bài toán của nó; thêm bài tập, bù bằng gộp s03 với s04.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
