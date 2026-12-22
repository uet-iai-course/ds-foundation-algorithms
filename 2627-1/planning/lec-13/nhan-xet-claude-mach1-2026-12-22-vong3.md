# Nhận xét của Claude CLI (thay Codex): mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 11 trang (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-22-vong2.md`.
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

- **Số trang:** mạch 1 đến mạch 6 có 11 + 13 + 11 + 12 + 18 + 7 = 72 trang, đúng trần NT-DSFA-15. Mọi trang đề xuất thêm dưới đây đều đi kèm một trang được gộp.
- **`fragment`:** `mach.md` không có dấu ⟨bấm⟩ nào, tức mạch không dùng `fragment`. Mạch cũng không có ví dụ chạy tay sau listing, nên điều này đúng quy tắc.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc chữ và hình trên 11 trang.*

### 1. Ý đồ của phần này

- **Vấn đề:** bảng sinh viên có 100 khối, bảng đăng ký học có 400 khối, còn bộ nhớ chỉ có 3 khối. Phải sắp một bảng, hoặc ghép hai bảng theo ID. Chi phí tính bằng số lần truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms. Một lần định vị đắt bằng 40 lần truyền.
- **Mạch đi từ đâu tới đâu:** mạch phát biểu hai bài toán rồi đo hai cách làm ngây thơ.
  - Sắp qua chỉ mục tốn 41 000 ms. Mỗi khối bị đọc 25 lần, chậm 932 lần so với một lần quét 44 ms ("mốc dưới").
  - Vòng lặp lồng tốn 141 640 đến 220 410 ms.
  - Mạch kết bằng ứng dụng và câu "đọc khối liền nhau, ít lần".
- **Hai chỗ chưa ổn:**
  - Trang hỏi "M = 3 hay 25 khối" nhưng cả mạch chỉ dùng M = 3. **Vai trò của 25 khối: không rút ra được từ trang chiếu (lec13-s01-05).**
  - Lý do thực tế phải sắp hay ghép (ORDER BY, mọi phép kết nối) chỉ xuất hiện ở trang cuối (lec13-s01-11), sau khi đã học xong thuật toán. Kể lại được, nhưng biết quá muộn.

### 2. Các phương pháp xuất hiện

**(a) Bài toán sắp xếp ngoài (lec13-s01-06)**
- Đọc được đầu vào, đầu ra và khóa ("A: chữ, rồi số").
- Khung "bộ nhớ: M = 3" bao 3 trong 12 ô, nên tôi tự thấy chỗ khó: a14 nằm cuối đĩa nhưng phải đứng đầu kết quả.
- "Chuyển thẳng, không ghi đĩa" cho biết kết quả cuối không bị ghi xuống.

**(b) Sắp qua B+-Tree không phân cụm (lec13-s01-07, lec13-s01-08)**
- *Ý tưởng:* các lá đã xếp theo ID, nên đi lá từ trái sang phải là ra thứ tự đã sắp.
- *Các bước:* với từng con trỏ theo thứ tự lá, định vị tới khối mà con trỏ chỉ vào, đọc khối đó rồi xuất bản ghi.
- *Vì sao đúng:* thứ tự lá là thứ tự ID.
- *Vì sao đắt:* trên hình, các khối đích nằm rải rác, nên mỗi con trỏ tốn một lần định vị. Ô "2, 6" viền đậm cho thấy cùng một khối được ghé hai lần, và nhãn mới "mỗi khối: 25 lần" ở s08 cho biết mỗi khối bị ghé 25 lần, tức 400 · 25 = 10 000. Đến đây tôi đã tính lại được con số 10 000 lần truyền.
- *Chỗ chưa kể được:* tôi không biết **vì sao lần ghé thứ hai phải đọc lại khối**. lec13-s01-02 vừa dạy "khối ở bộ đệm không tốn I/O", hình lại ghi "lá: ở bộ đệm", còn M = 3 không xuất hiện trên s07 và s08. **Lý do khối 2, 6 phải đọc lại lần nữa: không rút ra được từ trang chiếu (lec13-s01-07, lec13-s01-08).**
- *So với "quét, chưa sắp":* nhãn "mốc dưới" và "chậm 932 lần" cho thấy quét là mức sàn. Nhưng lý do nó là sàn (cách sắp nào cũng phải đọc mỗi khối ít nhất 1 lần) thì tôi phải tự suy ra.

**(c) Bài toán kết nối (lec13-s01-09)**
- Đọc được: xét 35 cặp, 5 cặp khớp; "a3 · aA = a3A" là bản ghi ghép; f7, q6, cL không ghép được với ai.
- Trang không nói hình nhỏ này đứng thay cho sinh viên ⋈ đăng ký học. Tôi phải tự đoán.

**(d) Vòng lặp lồng (lec13-s01-10)**
- *Ý tưởng:* mỗi bản ghi của r quét toàn bộ s (lấy từ tiêu đề).
- *Các bước:* mã giả giờ đã ghi thao tác I/O nên tôi kể lại được:
  1. Định vị tới khối kế tiếp của r và đọc nó lên. Đây là (4) và (2).
  2. Với từng bản ghi trong khối đó: định vị về đầu s, đọc từng khối của s. Đây là (3) và (1).
  3. Gặp cặp thỏa θ thì đưa vào khối ra.
- *Vì sao đúng:* chú thích "mỗi cặp xét một lần" nói đủ ý.
- *Khác (b) ở đâu:* s được đọc liền, nên mỗi lần quét chỉ tốn 1 lần định vị. Nhưng s phải quét n_r lần. Cả hai cách đều thua vì **đọc lại**: (b) đọc lại do rải rác, (d) đọc lại do quét lặp. Tôi tự nối được điều này nhờ câu kết luận ở s11, trang không nói ra.
- *Dòng "tốt nhất: s vừa bộ nhớ" (500 · 2 · 58):* tôi đoán được 500 = 400 + 100, mỗi bảng đọc một lần. Nhưng ngay trên trang ghi "Giả thiết: xấu nhất, M = 3", và trang không cho biết cần bao nhiêu khối, cũng không cho biết s là bảng nào. **Điều kiện bộ nhớ của dòng tốt nhất: không rút ra được từ trang chiếu (lec13-s01-10).**
- *Vì sao đăng ký học (bảng lớn hơn) làm ngoài lại rẻ hơn:* tôi tự so được 10 000 · 100 < 5 000 · 400. Trang không nói.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| b·t_T + S·t_S; t_S = 40 t_T (s02, s08) | Số khối truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms. Định vị đắt bằng 40 lần truyền. Màu nâu đỏ là truyền, màu xanh là định vị, khớp với hai thanh ở s08. | Đủ. |
| b_r = ⌈n_r/f_r⌉ (s02) | Số khối bằng số bản ghi chia số bản ghi mỗi khối, làm tròn lên. | Tại s02, f_r chưa được định nghĩa. Ba trang sau, tiêu đề cột "Mỗi khối (f_r)" ở s05 mới cho biết. |
| 10 000·0,1 + 10 000·4 = 41 000; 400·0,1 + 1·4 = 44 (s08) | Qua chỉ mục: mỗi bản ghi tốn 1 lần truyền và 1 lần định vị, mỗi khối 25 lần. Quét: đọc 400 khối liền nhau với 1 lần định vị. | Đã tính lại được 10 000 = 400 · 25. **Lý do khối phải đọc lại: không rút ra được từ trang chiếu (s07, s08).** Nhãn "truyền 1 000" trên thanh dễ đọc thành 1 000 lần truyền, mâu thuẫn với 10 000. Không có dạng tổng quát n_r(t_T + t_S). |
| r ⋈_θ s (s09) | Xét mọi cặp, giữ cặp thỏa θ và nối thành một bản ghi. | Đủ. |
| Truyền n_r b_s + b_r; định vị n_r + b_r (s10) | (1) mỗi bản ghi ngoài quét trọn s; (2) đọc r một lần; (3) mỗi lần quét s tốn 1 lần định vị; (4) mỗi khối r tốn 1 lần định vị để quay về r. Bốn nhãn này khớp đúng với các dòng mã giả. | Công thức không được thử trên dữ liệu nhỏ ở s09. Dòng "tốt nhất" không có công thức (b_r + b_s; 2) và không có điều kiện. |

**Tóm lại:** so với lần trước, giờ tôi kể lại được cách vòng lặp lồng chạy theo từng lần I/O, và tính lại được 10 000 lần truyền. Ba chỗ vẫn không kể được:
1. Vì sao khối đã ghé phải **đọc lại** (s07, s08).
2. Điều kiện của dòng "tốt nhất" (s10).
3. Vai trò của 25 khối (s05).

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s02 | Định nghĩa f_r, M | **Chưa** | |
| s05 | Tách câu hỏi, nói rõ vai trò của 25 | **Chưa** | Vẫn đọc như câu hỏi chọn một trong hai. |
| s07 | Cho một khối bị nhiều con trỏ ghé | **Đã làm, tốt** | Ô "2, 6" viền đậm, hai con trỏ không kề nhau. Đúng ý, rất trực quan. |
| s07 | Hộp "bộ nhớ: 3 khối", "đã bị đẩy ra"; câu hỏi gồm cả lần truyền | **Chưa** | Thiếu đúng mắt xích giải thích vì sao ghé lại thì phải đọc lại. |
| s08 | "Mỗi khối đọc 25 lần" | **Đã làm** | Nhãn "mỗi khối: 25 lần" dưới thanh, khớp phụ đề s01 ("đọc mỗi khối vài lần") và cách đo ở lec13-s06-03. |
| s08 | Lời giải có lý do, có n_r(t_S + t_T) | **Chưa** | Lời giải vẫn chỉ nói về định vị. Câu "Trực quan. Khối liền: một lần định vị." vẫn chỉ giải thích dòng quét, và lặp lại s06. |
| s08 | "Chậm gấp 932 lần"; nói ý nghĩa của mốc dưới | **Một phần** | "chậm 932 lần" đã rõ. Lý do 44 ms là mốc dưới thì vẫn thiếu. |
| s09 | "5 cặp khớp"; 7 × 5 | **Đã làm phần chính** | Có "xét 35 cặp · 5 cặp khớp". Chưa ghi 7 × 5. |
| s09 | Nối với sinh viên ⋈ đăng ký học; ứng dụng của kết nối | **Chưa** | |
| s10 | Mã giả có I/O, nhãn (1) đến (4) gắn với từng dòng | **Đã làm, tốt** | "định vị, đọc ▷ (4), (2)" và "định vị về đầu s; đọc từng khối ▷ (3), (1)". Gọn, nối thẳng được với công thức. Đây là cải thiện lớn nhất của lần sửa này. |
| s10 | Ý đồ và tính đúng: "mỗi cặp xét một lần" | **Đã làm** (dạng chú thích trong mã giả) | Còn thiếu vế "θ tùy ý nên phải xét mọi cặp". |
| s10 | Điều kiện của dòng tốt nhất; "không phụ thuộc dữ liệu" | **Chưa** | Mâu thuẫn với "Giả thiết: xấu nhất, M = 3" vẫn còn. |
| s10 | Dòng kiểm số trên dữ liệu nhỏ; câu hỏi chọn quan hệ ngoài | **Chưa** | |
| s11 | Bỏ "băm", "kết nối bằng" | **Đã làm** | Thêm dòng Hadoop là hợp lý. |
| s11 | Tách ứng dụng theo bài toán, đặt ngay sau bài toán | **Chưa** | Lệch trình tự vẫn còn nguyên. |
| — | Bài tập cuối mạch (bù trang bằng gộp s03 với s04) | **Chưa** | |

**Đánh giá chung:**
- Lần này tác giả đã làm được hai việc nặng nhất trong ba việc nặng nhất lần trước, một việc trọn và một việc gần trọn:
  - mã giả có I/O ở s10;
  - phần "đọc lại" ở s07 và s08 đã có trên hình (ô 2, 6) và trên số (25 lần), chỉ còn thiếu mắt xích "bộ nhớ 3 khối nên khối đã ra phải đọc lại".
- Việc thứ ba, vị trí của ứng dụng và bài tập (s11), chưa được động tới.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu của cả hai bài toán. Trong mạch này, sắp qua chỉ mục (s07, s08) đóng vai **ví dụ / cách ngây thơ** của bài toán sắp. Vòng lặp lồng (s10) là **thuật toán phụ** làm mốc, chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Thuật toán chính nằm ở mạch 2 đến mạch 5.

| Bước | Sắp xếp ngoài | Kết nối |
|---|---|---|
| Bài toán | s06 ✓ | s09 ✓ |
| Ví dụ | hình 12 bản ghi ở s06; s07–s08 ✓ (thiếu lý do đọc lại) | hình ở s09 ✓ |
| Ứng dụng thực tế | **lệch: ở s11, sau mọi thứ** | **lệch: ở s11, sau thuật toán s10** |
| Tính chất | mạch 2 (lec13-s02-02) ✓ | mạch 4 (lec13-s04-01), **sau** thuật toán phụ s10 |
| Thuật toán phụ, vòng rút gọn | — | s10: ý tưởng ✓ (tiêu đề), mã giả ✓ (đã có I/O), độ phức tạp ✓ nhưng lẫn tốt nhất với xấu nhất, thiếu điều kiện |
| Bài tập cuối mạch | **thiếu** | **thiếu** |

Các chỗ lệch:

1. **Ứng dụng dồn về cuối và gộp hai bài toán (lec13-s01-11).** Ứng dụng của sắp ngoài phải đứng ngay sau s08. Ứng dụng của kết nối phải đứng ngay sau s09, trước s10. Mỗi bài toán hiện được nêu ứng dụng đúng một lần, nên phần "một lần" đã đạt; chỉ vị trí là sai.
2. **Thuật toán phụ (s10) đứng trước tính chất của bài toán kết nối (lec13-s04-01).** Tính chất "θ tùy ý: xét mọi cặp" chính là ý tưởng của s10. Cách sửa rẻ nhất: thêm vế "θ tùy ý →" vào chú thích "mỗi cặp xét một lần". Như vậy s10 tự mang tính chất nó cần mà không phải đảo trang.
3. **Đánh giá ở s10 lẫn trường hợp.** "Giả thiết: xấu nhất, M = 3" đứng trên dòng "tốt nhất: s vừa bộ nhớ". Trang không nói trường hợp trung bình. Ở đây chỉ cần một câu: chi phí không phụ thuộc dữ liệu, chỉ phụ thuộc M và việc chọn quan hệ ngoài.
4. **Sắp qua chỉ mục thiếu độ phức tạp dạng tổng quát** (n_r(t_S + t_T)), nếu coi nó là cách làm cần đánh giá. Nếu coi nó thuần là ví dụ thì chấp nhận được, nhưng một dòng công thức tổng quát sẽ giúp sinh viên so với lec13-s02-02 ("rải rác: 400·4,1").
5. **Không có bài tập cuối mạch.** Mạch 2 đến mạch 4 đều kết bằng bài tập. Bài tập 13.1 của ghi chú là số duy nhất trong 13.1–13.5 chưa xuất hiện trên trang nào, rất có thể thuộc mục của mạch 1.
6. `fragment`: không có, đúng quy tắc.

---

## Góp ý theo trang (mọi thay đổi nằm trong trần 72 trang)

### lec13-s01-07 và lec13-s01-08: mắt xích "đọc lại" (ưu tiên 1, không thêm trang)

Hình hiện đã có ô "2, 6". Chỉ còn thiếu bộ nhớ.

- **s07, chữ:** thêm "Bộ nhớ M = 3 khối; mỗi khối 25 bản ghi." Đổi câu hỏi thành "mấy lần **truyền**, mấy lần định vị: 4, 400 hay 10 000?". Như vậy sinh viên phải nghĩ tới chuyện đọc lại, chứ không chỉ chuyện rải rác.
- **s07, nhãn lá:** đổi "lá: ở bộ đệm" thành "lá: không tính I/O". Nhãn cũ va với M = 3 và với quy tắc "khối ở bộ đệm không tốn I/O" ở s02.
- **s08, hình nhỏ mới:** đặt vào góc phải trên, thay khối công thức có ngoặc (1) truyền, (2) định vị. Khối đó lặp lại s02, và màu trên thanh đã mã hóa sẵn ý này.
  - Thành phần: hộp "bộ nhớ: 3 khối" gồm ba ô ghi khối của con trỏ 3, 4, 5. Bên ngoài hộp, ô "2, 6" tô xám, nhãn "đã bị đẩy ra". Mũi tên từ con trỏ 6 đâm vào ô xám, nhãn "đọc lại".
  - Chú thích dưới hình: "Lúc cần con trỏ 6, khối của 2 đã ra khỏi bộ nhớ."
- **s08, lời giải:** viết lại thành "Lời giải: 10 000 lần định vị **và** 10 000 lần truyền: khối kế tiếp gần như luôn khác và đã rời bộ nhớ, nên mỗi con trỏ tốn n_r(t_S + t_T)." Bỏ câu "Trực quan. Khối liền: một lần định vị." vì đã có ở s06, nhờ vậy dòng mới không làm chật trang.
- **s08, thanh:**
  - Đổi nhãn "truyền 1 000" thành "truyền 1 000 ms", đồng dạng với "= 40 000 ms" của phần định vị.
  - Đổi "mốc dưới" thành "mốc dưới: mỗi khối 1 lần", đặt song song với "mỗi khối: 25 lần". Hai thanh khi đó nói cùng một đơn vị, đúng với phụ đề s01 và với lec13-s06-03.

### lec13-s01-10: Vòng lặp lồng (ưu tiên 2, không thêm trang)

- **Dòng "tốt nhất":** sửa thành "tốt nhất: M ≥ b_s + 2 (s = sinh viên, M ≥ 102) | 500 = b_r + b_s | 2 | 58". Khi sinh viên làm ngoài, s là đăng ký học, cần M ≥ 402. Vì vậy phải ghi rõ s là bảng nào. Con số 102 khớp với "(M ≥ 102)" ở lec13-s04-08.
- **Dòng giả thiết:** đổi "Giả thiết: xấu nhất, M = 3" thành "Chi phí chỉ phụ thuộc kích thước và M, không phụ thuộc dữ liệu. Hai dòng đầu: M = 3 (xấu nhất)."
- **Thêm một dòng vào bảng: "ví dụ trang trước, 2 bản ghi/khối | 25 | 11 | —"**, với n_r = 7, b_r = 4, b_s = 3: 7·3 + 4 = 25 lần truyền, 7 + 4 = 11 lần định vị.
  - Đây là cách gọn nhất để nối công thức với ví dụ s09 mà không thêm trang, không `fragment`.
  - lec13-s04-05 ra 10 · 4 trên cùng dữ liệu, nên sinh viên sẽ có sẵn điểm so sánh khi tới mạch 4.
- **Chú thích dòng cuối mã giả:** viết thành "▷ θ tùy ý: xét mọi cặp, mỗi cặp một lần", để vòng rút gọn đủ cả ý tưởng lẫn tính đúng.
- **Tiêu đề cột:** đổi "Ngoài" thành "Ngoài (r)", để sinh viên biết thay n_r, b_s bằng bảng nào.

### Ứng dụng: tách lec13-s01-11 theo bài toán (ưu tiên 3, không thêm trang)

- **Chuyển s11 lên ngay sau s08**, đổi tiêu đề thành "Ứng dụng của sắp xếp ngoài". Bảng giữ ba cột:
  - PostgreSQL: ORDER BY, CREATE INDEX vượt `work_mem`; `EXPLAIN ANALYZE` in "Sort Method: external merge". Nên thêm ảnh chụp đúng dòng này, đó là hình "hệ thống thật" sinh viên tự kiểm được.
  - Hadoop: sắp trước Reduce.
  - Kết nối trộn cần hai đầu vào đã sắp (móc sang mạch 5).
  - Ngoài ra: sửa khoảng trắng thừa trong "ORDER   BY".
- **Ứng dụng của kết nối thành một dòng trên s09**, đặt ở khoảng trống bên trái hình: "Ứng dụng: mọi truy vấn ghép nhiều bảng. Bộ tối ưu của PostgreSQL và MySQL ước lượng b·t_T + S·t_S cho từng thuật toán kết nối rồi chọn cách rẻ nhất (mạch 4–6)." Dòng này thay dòng "bộ thực thi truy vấn" vốn mơ hồ, không gọi tên hệ thống.
- **Cũng trên s09:** thêm "Bài toán mẫu: sinh viên ⋈ đăng ký học, A = ID", và đổi "xét 35 cặp" thành "xét 7 × 5 = 35 cặp".
- **Câu "Kết luận: đọc khối liền nhau, ít lần."** chuyển xuống trang bài tập cuối mạch.

### Trang mới cuối mạch: Bài tập (ưu tiên 4; +1 trang, bù bằng gộp s03 và s04)

- **Bù trang:** gộp lec13-s01-03 "Mục tiêu học tập" và lec13-s01-04 "Nội dung" thành một trang hai cột, 5 mục tiêu bên trái, 7 mục bên phải. Ảnh cho thấy cả hai trang đều trống quá nửa.
- **Nếu khuôn bài giảng buộc giữ riêng hai trang:** đưa ứng dụng sắp ngoài thành một dòng dưới hình s06, rồi dùng chỗ của s11 cho bài tập. Cái giá là lệch nhẹ: ứng dụng đứng trước ví dụ s07–s08.
- **Nội dung đề xuất:**
  - Bài tập 13.1 của ghi chú, nếu nội dung hợp với mạch này.
  - Hoặc ba câu, có đáp số để tự kiểm:
    - (a) Sắp bảng sinh viên qua chỉ mục không phân cụm, M = 3: bao nhiêu lần truyền, định vị, bao nhiêu ms? Đáp số: 5 000 · 4,1 = 20 500 ms, so với mốc 14 ms.
    - (b) Dữ liệu s09, mỗi khối 2 bản ghi, s làm ngoài: bao nhiêu lần truyền, định vị? Đáp số: 5·4 + 3 = 23 lần truyền, 5 + 3 = 8 lần định vị, so với 25 · 11 khi r ngoài.
    - (c) Vì sao quan hệ ngoài có **ít bản ghi** thì rẻ hơn?
  - Dòng cuối trang: "Kết luận: đọc khối liền nhau, ít lần."

### lec13-s01-05 và lec13-s01-02 (ưu tiên 5, sửa chữ)

- **s05:** thêm dưới khung một dòng: "Mạch này: cách ngây thơ, M = 3. Mạch 2–5: cách tốt, so M = 3 với M = 25." Như vậy 25 khối có lý do xuất hiện ngay từ đầu.
  - Hình gợi ý, nếu muốn: ba dải ô cùng tỉ lệ (400 ô đăng ký học, 100 ô sinh viên, 3 ô bộ nhớ tô đậm, vạch đứt ở ô thứ 25), nhãn "bộ nhớ = 0,75% bảng đăng ký học".
- **s02:** thêm vào dòng Ký hiệu: "f_r: bản ghi mỗi khối; M: số khối bộ nhớ."

### Tóm tắt ngân sách trang

| Thay đổi | Trang |
|---|---|
| s07, s08, s10, s09, s05, s02: sửa trong trang | 0 |
| s11 chuyển lên sau s08, chỉ còn ứng dụng sắp ngoài | 0 |
| Ứng dụng kết nối thành một dòng trên s09 | 0 |
| Thêm trang bài tập cuối mạch | +1 |
| Gộp s03 với s04 | −1 |
| **Tổng mạch 1–6** | **72** |

## Thứ tự ưu tiên sửa

1. **s07, s08:** thêm hộp "bộ nhớ 3 khối, khối 2, 6 đã bị đẩy ra"; lời giải n_r(t_S + t_T); nhãn "truyền 1 000 ms" và "mốc dưới: mỗi khối 1 lần".
2. **s10:** dòng tốt nhất kèm điều kiện M ≥ b_s + 2; thêm dòng kiểm số 25 · 11 trên dữ liệu s09; viết "θ tùy ý: xét mọi cặp".
3. **s11, s09:** đặt mỗi ứng dụng ngay sau bài toán của nó.
4. **Trang bài tập cuối mạch**, bù bằng gộp s03 với s04.
5. **s05, s02:** nói vai trò của 25 khối; định nghĩa f_r và M.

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
