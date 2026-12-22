# Nhận xét của Claude CLI (thay Codex): mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 11 trang (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-22-vong4.md`.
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
Đã đọc 11 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

# Nhận xét bản sửa: Mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (Bài 13)

**Kết luận chính:** trong 8 nhóm đề xuất của lần trước, chỉ có một lỗi chữ được sửa. Ở lec13-s01-11, "ORDER   BY" nay là "ORDER BY", cả trên ảnh lẫn trong `mach.md`. Lần trước tôi nghĩ ảnh có thể chụp từ bản dựng cũ. Lần này bản dựng rõ ràng đã được cập nhật, nên những đề xuất còn lại thật sự chưa được áp dụng.

Mặt trang gần như không đổi, nên điểm giữ nguyên như lần trước. Bốn chỗ sinh viên "không rút ra được từ trang chiếu" vẫn còn. Lần đọc này tôi thấy thêm một chỗ mâu thuẫn ở lec13-s01-10 (mục 3 bên dưới).

- **Số trang:** mạch 1 đến mạch 6 có 11 + 13 + 11 + 12 + 18 + 7 = 72 trang, đúng trần NT-DSFA-15.
- **`fragment`:** `mach.md` không có dấu ⟨bấm⟩ nào, nên đúng quy tắc.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc chữ, hình trên 11 trang.*

### 1. Ý đồ của phần này

Hai bảng nằm trên đĩa: sinh viên 100 khối, đăng ký học 400 khối. Bộ nhớ chỉ có 3 khối. Cần sắp một bảng hoặc ghép hai bảng theo ID. Chi phí là số lần truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms, nên mỗi lần nhảy đầu đọc đắt bằng 40 lần truyền (s02, s05).

Mạch đi như sau:
1. Phát biểu bài toán sắp (s06).
2. Thử cách ngây thơ là sắp qua chỉ mục: 41 000 ms, chậm 932 lần so với một lần quét 44 ms (s07, s08).
3. Phát biểu bài toán ghép (s09).
4. Thử cách ngây thơ là vòng lặp lồng: 141 640 đến 220 410 ms (s10).
5. Kết bằng ứng dụng và câu "đọc khối liền nhau, ít lần" (s11).

Phụ đề s01 ("đọc mỗi khối vài lần") đối lập với nhãn "mỗi khối: 25 lần" ở s08. Tôi nắm được sợi chỉ này.

Chưa rút ra được:
- **Vì sao câu hỏi nêu "hay 25 khối" khi cả mạch chỉ dùng M = 3: không rút ra được từ trang chiếu (lec13-s01-05).**
- Vì sao hệ thống thật cần sắp và ghép (ORDER BY, kết nối) thì tới trang cuối (s11) tôi mới biết, sau khi đã học xong cả hai cách làm.

### 2. Các phương pháp xuất hiện

**(a) Bài toán sắp xếp ngoài (lec13-s01-06)**
- Đọc được đầu vào, đầu ra và khóa ("A: chữ, rồi số").
- Khung "bộ nhớ: M = 3" bao 3 trong 12 ô. Nhờ vậy tôi tự thấy chỗ khó: a14 nằm cuối đĩa mà phải đứng đầu kết quả.
- Nhãn "chuyển thẳng, không ghi đĩa" cho biết lần ghi kết quả cuối không bị tính.

**(b) Sắp qua B+-Tree không phân cụm (lec13-s01-07, lec13-s01-08)**
- *Ý tưởng:* lá của cây đã xếp theo ID, nên đi lá từ trái sang phải là ra thứ tự đã sắp.
- *Các bước:* lần lượt với từng con trỏ ở lá: định vị tới khối mà con trỏ chỉ vào, đọc khối đó, lấy bản ghi ra.
- *Vì sao đúng:* thứ tự lá chính là thứ tự ID.
- *Vì sao đắt:* các khối đích nằm rải rác, mỗi con trỏ tốn một lần định vị. Nhãn "mỗi khối: 25 lần" cho tôi 400 · 25 = 10 000.
- **Vì sao lần ghé thứ hai vào ô "2, 6" phải đọc lại khối: không rút ra được từ trang chiếu (lec13-s01-07, lec13-s01-08).**
  - s02 nói "khối ở bộ đệm không tốn I/O".
  - Hình s07 ghi "lá: ở bộ đệm".
  - Cả hai trang không nhắc M = 3.
  - Tôi dễ đi tới kết luận ngược lại: khối đã đọc thì nằm trong bộ đệm, nên lần sau miễn phí.
- **Vì sao 44 ms là "mốc dưới" (cách sắp nào cũng phải đọc mỗi khối ít nhất một lần): không rút ra được từ trang chiếu (lec13-s01-08).**

**(c) Bài toán kết nối (lec13-s01-09)**
- Đọc được: xét 35 cặp, có 5 cặp khớp. "a3 · aA = a3A" là bản ghi ghép. f7, q6, cL không ghép với ai.
- **Vì sao hình 7 × 5 thay cho sinh viên ⋈ đăng ký học, và vì sao có 35 cặp: không rút ra được từ trang chiếu (lec13-s01-09).** Tôi phải tự nhân 7 · 5.

**(d) Vòng lặp lồng (lec13-s01-10)**
- *Ý tưởng (lấy từ tiêu đề):* mỗi bản ghi của r quét toàn bộ s.
- *Các bước:*
  1. Định vị tới khối kế tiếp của r và đọc lên, ứng với (4) và (2).
  2. Với từng bản ghi trong khối đó: quay về đầu s, rồi đọc lần lượt từng khối của s, ứng với (3) và (1).
  3. Cặp nào thỏa θ thì thêm vào khối ra.
- *Vì sao đúng:* "θ tùy ý: xét mọi cặp, mỗi cặp một lần".
- *Khác (b) ở đâu:* s được đọc liền, nên mỗi lần quét chỉ tốn một lần định vị. Đổi lại, s bị quét lại n_r lần.
- **Dòng "tốt nhất: s vừa bộ nhớ" đứng ngay dưới "Giả thiết: xấu nhất, M = 3". Cần bao nhiêu khối bộ nhớ, và s là bảng nào: không rút ra được từ trang chiếu (lec13-s01-10).**
- **Vì sao bảng lớn hơn (đăng ký học) làm ngoài lại rẻ hơn: không rút ra được từ trang chiếu (lec13-s01-10).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| b·t_T + S·t_S; t_S = 40 t_T (s02, s08) | Số khối truyền nhân 0,1 ms cộng số lần nhảy đầu đọc nhân 4 ms. Màu nâu đỏ là truyền, màu xanh là định vị, khớp với hai thanh ở s08. | Đủ. |
| b_r = ⌈n_r/f_r⌉ (s02) | Số khối bằng số bản ghi chia số bản ghi mỗi khối, làm tròn lên. | s02 chưa định nghĩa f_r; phải đợi tiêu đề cột ở s05. M chưa được định nghĩa ở đâu. |
| 10 000(t_S + t_T) = 41 000; 400·0,1 + 1·4 = 44 (s08) | Mỗi bản ghi tốn một lần định vị và một lần truyền. Quét thì đọc 400 khối liền nhau, chỉ một lần định vị. | **Lý do phải đọc lại: không rút ra được (s07, s08).** Nhãn "truyền 1 000" thiếu đơn vị, dễ đọc thành 1 000 lần truyền, mâu thuẫn với 10 000. Chưa có dạng tổng quát n_r(t_S + t_T), dạng mà s02-02 và s05-04 sẽ dùng. |
| r ⋈_θ s (s09) | Xét mọi cặp, giữ cặp thỏa θ, nối hai bản ghi thành một. | Đủ. |
| Truyền n_r b_s + b_r; định vị n_r + b_r (s10) | Các nhãn (1)–(4) gắn đúng với từng dòng mã giả. Ba số trong bảng tôi kiểm lại được. | **Mới: số "2" lần định vị ở dòng tốt nhất mâu thuẫn với nhãn (4).** Theo mã giả, mỗi khối của r tốn một lần định vị, tức b_r = 100 hoặc 400 lần. Số 2 chỉ đúng khi s đã nằm sẵn trong bộ nhớ và r được đọc liền một mạch, nhưng trang không nói điều đó. **Không rút ra được (lec13-s01-10).** Dòng này cũng không có công thức (b_r + b_s; 2). |

**Tóm lại:** bốn chỗ "không rút ra được" của lần trước vẫn còn: đọc lại (s07, s08), điều kiện của dòng tốt nhất (s10), vai trò của 25 khối (s05), và mối nối giữa hình s09 với bài toán mẫu. Thêm một chỗ mới: số 2 lần định vị ở dòng tốt nhất (s10).

---

## Đề xuất lần trước: đã làm gì

| Trang | Đề xuất lần trước | Trạng thái |
|---|---|---|
| s02 | Định nghĩa f_r, M | Chưa |
| s05 | Nói rõ vai trò của 25 khối | Chưa |
| s07 | Ghi "M = 3"; đổi nhãn "lá: ở bộ đệm"; hỏi cả số lần truyền; chú thích "giữa 2 và 6: đọc 3, 4, 5 → bị đẩy ra" | Chưa |
| s08 | Lời giải có cả truyền lẫn định vị, dạng n_r(t_S + t_T); "truyền 1 000 ms"; "mốc dưới: mỗi khối 1 lần"; bỏ chú thích (1)(2) lặp lại s02 | Chưa |
| s09 | Nối với sinh viên ⋈ đăng ký học; ghi "7 × 5 = 35" | Chưa |
| s10 | Điều kiện của dòng tốt nhất; "không phụ thuộc dữ liệu"; cột "Ngoài (r)" | Chưa (chú thích "θ tùy ý: xét mọi cặp, mỗi cặp một lần" đã có từ trước) |
| s11 | Sửa "ORDER   BY" | **Đã làm, tốt** |
| s11 | Tách ứng dụng theo bài toán, đặt ngay sau bài toán; thay dòng "bộ thực thi truy vấn" | Chưa |
| — | Trang bài tập cuối mạch, bù bằng gộp s03 với s04 | Chưa |

Các điểm mạnh lần trước ghi nhận vẫn còn: ô "2, 6" ở s07; nhãn "mỗi khối: 25 lần" và "chậm 932 lần" ở s08; "xét 35 cặp · 5 cặp khớp" ở s09; mã giả có I/O gắn nhãn (1)–(4) ở s10. Tôi kiểm lại các số 41 000, 44, 932 (41 000/44 ≈ 931,8), 2 000 100, 5 100, 220 410, 1 000 400, 10 400, 141 640, 500, 58: tất cả đều đúng.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu của cả hai bài toán. Sắp qua chỉ mục (s07, s08) đóng vai *ví dụ / cách ngây thơ*. Vòng lặp lồng (s10) là *thuật toán phụ* làm mốc, chỉ cần vòng rút gọn (ý tưởng, mã giả, độ phức tạp).

| Bước | Sắp xếp ngoài | Kết nối |
|---|---|---|
| Bài toán | s06 ✓ | s09 ✓ |
| Ví dụ | s06, s07–s08 ✓; thiếu lý do đọc lại | hình s09 ✓; chưa nối với bảng mẫu |
| Ứng dụng thực tế | **lệch: s11, cuối mạch** | **lệch: s11, sau thuật toán s10** |
| Tính chất | mạch 2 (lec13-s02-02) ✓ | lec13-s04-01, **sau** s10; s10 chỉ mang một nửa tính chất trong chú thích mã giả |
| Thuật toán phụ, vòng rút gọn | — | s10: ý tưởng (chỉ ở tiêu đề), mã giả ✓, độ phức tạp ✓; lẫn tốt nhất với xấu nhất; số định vị ở dòng tốt nhất không khớp công thức |
| Bài tập cuối mạch | **thiếu** | **thiếu** |

**Các chỗ lệch:**

1. **lec13-s01-11 (ứng dụng đặt sai chỗ):**
   - Mỗi bài toán có ứng dụng đúng một lần, nhưng cả hai bị gộp vào một trang ở cuối mạch.
   - Ứng dụng của sắp ngoài phải đứng ngay sau s08. Ứng dụng của kết nối phải đứng ngay sau s09, trước s10.
   - Dòng "bộ thực thi truy vấn" không gọi tên hệ thống thật nào.
2. **lec13-s01-10 (thuật toán phụ đứng trước tính chất):** tính chất "θ tùy ý thì phải xét mọi cặp" đã nằm trong chú thích mã giả. Như vậy là chấp nhận được; chỉ nên thêm chữ "phải".
3. **lec13-s01-10 (đánh giá):**
   - Dòng "tốt nhất" không có điều kiện.
   - Số 2 lần định vị không khớp với nhãn (4) của chính trang này.
   - Không nói gì về trường hợp trung bình.
   - lec13-s04-08 có dòng "tốt nhất" **cùng bộ số 500 · 2 · 58** nhưng điều kiện là quan hệ **ngoài** vừa bộ nhớ (b_r ≤ M − 2). Ở s10 thì quan hệ **trong** vừa bộ nhớ. Nếu s10 không ghi điều kiện, sinh viên sẽ lẫn hai dòng này.
4. **lec13-s01-08 (độ phức tạp):** sắp qua chỉ mục chưa có dạng tổng quát n_r(t_S + t_T).
5. **Ý tưởng của vòng lặp lồng chỉ nằm ở tiêu đề (lec13-s01-10).** Chấp nhận được cho vòng rút gọn, vì tiêu đề đã là một câu ý tưởng.
6. **Bài tập cuối mạch:** chưa có. Mạch 2 đến mạch 5 đều có trang bài tập. Trong các Bài tập 13.1–13.5, chỉ 13.1 chưa xuất hiện trên trang nào.

---

## Góp ý theo trang

Hai lần liên tiếp các đề xuất chưa được áp dụng. Vì vậy lần này tôi ghi **chính xác chuỗi thay thế** để dán thẳng vào trang. Mọi sửa đổi ở gói A chỉ là sửa chữ hoặc nhãn trên hình có sẵn: không vẽ lại hình, không thêm trang, không thêm `fragment`.

### Gói A, ưu tiên 1: mắt xích "đọc lại" (lec13-s01-07, lec13-s01-08)

Hình s07 đã có sẵn lời giải. Giữa con trỏ 2 và con trỏ 6, thuật toán đọc đúng 3 khối khác (của con trỏ 3, 4, 5), bằng M = 3. Chỉ cần ghi M lên trang là sinh viên tự thấy khối "2, 6" đã bị đẩy ra trước khi được dùng lại.

| Trang | Hiện tại | Thay bằng |
|---|---|---|
| s07, dòng 2 | "400 khối theo thứ tự chèn." | "400 khối theo thứ tự chèn; 25 bản ghi mỗi khối; bộ nhớ M = 3 khối." |
| s07, câu hỏi | "mấy lần định vị, 4, 400 hay 10 000?" | "mấy lần truyền, mấy lần định vị: 4, 400 hay 10 000?" |
| s07, nhãn lá | "lá: ở bộ đệm" | "chỉ mục: không tính I/O" |
| s07, dưới "2, 6" | — | Thêm một dòng chữ nhỏ: "giữa 2 và 6: đọc khối của 3, 4, 5 → M = 3 đầy, khối bị đẩy ra" |
| s08, lời giải | "10 000: mỗi con trỏ một lần định vị." | "10 000 lần truyền và 10 000 lần định vị: khối cần tiếp gần như luôn đã rời bộ nhớ 3 khối. Tổng quát: n_r(t_S + t_T)." |
| s08, trực quan | "Khối liền: một lần định vị." (lặp lại s06) | "Mốc dưới: mỗi khối đọc ít nhất một lần, 44 ms." |
| s08, góc phải trên | chú thích "(1) truyền · (2) định vị" | Bỏ (đã có ở s02, và màu trên trang đã mang sẵn ý này); đặt "n_r(t_S + t_T)" vào chỗ trống |
| s08, nhãn thanh | "truyền 1 000"; "mốc dưới" | "truyền 1 000 ms"; "mốc dưới: mỗi khối 1 lần" (song song với "mỗi khối: 25 lần") |

*Nếu muốn trực quan hơn:* thêm một dải 3 ô tĩnh dưới hình s07, nhãn "bộ nhớ sau con trỏ 5". Ba ô ghi khối của 3, 4, 5; một ô viền đứt màu xám bên ngoài ghi "khối 2, 6: đã bị đẩy ra". Dải này là hình tĩnh, không dùng `fragment`.

### Gói A, ưu tiên 2: lec13-s01-10

| Chỗ | Thay bằng |
|---|---|
| Dòng giả thiết | "Giả thiết: M = 3 (xấu nhất). Với cùng M, chi phí chỉ phụ thuộc kích thước, không phụ thuộc dữ liệu (tốt nhất = trung bình = xấu nhất)." |
| Dòng tốt nhất | "tốt nhất: s vừa bộ nhớ (M ≥ b_s + 2), đọc s một lần, r đọc liền \| b_r + b_s = 500 \| 2 \| 58" |
| Tiêu đề cột | "Ngoài (r)" |
| Chú thích mã giả | "▷ θ tùy ý: **phải** xét mọi cặp, mỗi cặp một lần" |
| Dòng mới dưới bảng | "n_r·b_s: 5 000·400 = 2 000 000 > 10 000·100 = 1 000 000. Rẻ hơn khi bảng có f lớn hơn (sinh viên, 50) làm trong." |

Hai chữ "r đọc liền" giải thích số 2 mà không phải sửa công thức. Dòng mới dưới bảng gỡ chỗ "bảng lớn hơn làm ngoài lại rẻ hơn" và chuẩn bị cho lec13-s04-10.

### Gói A, ưu tiên 3: sửa chữ (lec13-s01-02, lec13-s01-05, lec13-s01-09)

- **s02, dòng Ký hiệu:** thêm "; f_r: bản ghi mỗi khối; M: số khối bộ nhớ."
- **s05, dưới khung:** thêm "Mạch này: hai cách ngây thơ, M = 3. Mạch 2–5: cách tốt, so M = 3 với M = 25."
- **s09:**
  - Thêm "Bài toán mẫu: sinh viên ⋈ đăng ký học, A = ID. Hình: bản thu nhỏ." vào khoảng trống bên trái hình.
  - Đổi "xét 35 cặp" thành "xét 7 × 5 = 35 cặp".

### Gói B, ưu tiên 4: đặt ứng dụng đúng chỗ (0 trang)

- **Chuyển s11 lên ngay sau s08**, đổi tiêu đề thành "Ứng dụng của sắp xếp ngoài". Ba dòng:
  - PostgreSQL: ORDER BY hoặc CREATE INDEX vượt `work_mem`; `EXPLAIN ANALYZE` in "Sort Method: external merge".
  - Hadoop: sắp trước Reduce.
  - Kết nối trộn cần hai đầu vào đã sắp (mạch 5).
- **Ứng dụng của kết nối: một dòng trên s09**, đặt dưới dòng bài toán mẫu: "Ứng dụng: mọi truy vấn ghép bảng. Bộ tối ưu của PostgreSQL, MySQL ước lượng b·t_T + S·t_S cho từng thuật toán kết nối rồi chọn cách rẻ nhất (mạch 4–6)." Dòng này thay dòng "bộ thực thi truy vấn" vốn mơ hồ.
- Câu "Kết luận: đọc khối liền nhau, ít lần." chuyển xuống trang bài tập.

### Gói B, ưu tiên 5: trang bài tập cuối mạch (+1 trang, bù bằng gộp lec13-s01-03 với lec13-s01-04)

- **Bù trang:** gộp s03 và s04 thành một trang hai cột: 5 mục tiêu bên trái, 7 mục nội dung bên phải. Cả hai trang hiện đều trống quá nửa.
- **Nội dung:** dùng Bài tập 13.1 của ghi chú nếu hợp với mạch này. Nếu không, dùng ba câu có đáp số:
  - **(a)** Sắp bảng sinh viên qua chỉ mục không phân cụm, M = 3: bao nhiêu lần truyền, lần định vị, bao nhiêu ms? *Đáp số:* 5 000 và 5 000; 20 500 ms, so với mốc dưới 100 · 0,1 + 4 = 14 ms.
  - **(b)** Dữ liệu s09, 2 bản ghi mỗi khối, s làm ngoài: bao nhiêu lần truyền, lần định vị? *Đáp số:* 5 · 4 + 3 = 23 lần truyền và 5 + 3 = 8 lần định vị; r làm ngoài thì 7 · 3 + 4 = 25 lần truyền và 7 + 4 = 11 lần định vị.
  - **(c)** Ở (b), quan hệ ngoài ít bản ghi hơn thì rẻ hơn. Ở bảng s10, đăng ký học (nhiều bản ghi hơn) làm ngoài lại rẻ hơn. Vì sao? *Gợi ý:* n_r·b_s ≈ n_r·n_s/f_s. Tích n_r·n_s không đổi khi đổi vai, nên đặt bảng có f lớn hơn làm quan hệ trong.
  - Dòng cuối trang: "Kết luận: đọc khối liền nhau, ít lần."

### Ngân sách trang

| Thay đổi | Trang |
|---|---|
| Gói A: sửa trong s02, s05, s07, s08, s09, s10 | 0 |
| s11 chuyển lên sau s08; ứng dụng kết nối thành một dòng trên s09 | 0 |
| Thêm trang bài tập cuối mạch | +1 |
| Gộp s03 với s04 | −1 |
| **Tổng mạch 1–6** | **72** |

## Thứ tự ưu tiên sửa

1. **s07, s08:** ghi "M = 3" và "giữa 2 và 6: … bị đẩy ra"; lời giải có cả truyền lẫn định vị và dạng n_r(t_S + t_T); thêm "ms" và "mỗi khối 1 lần" vào nhãn thanh. Đây là gỡ chỗ "không rút ra được" quan trọng nhất.
2. **s10:** điều kiện "M ≥ b_s + 2, r đọc liền" cho dòng tốt nhất; "không phụ thuộc dữ liệu"; dòng giải thích vì sao đăng ký học làm ngoài rẻ hơn.
3. **s09, s05, s02:** nối hình với bảng mẫu; nói vai trò của 25 khối; định nghĩa f_r và M.
4. **s11 và trang bài tập:** đặt mỗi ứng dụng ngay sau bài toán của nó; thêm bài tập, bù bằng gộp s03 với s04.

Riêng gói A đã đủ gỡ cả năm chỗ "không rút ra được" mà không cần vẽ lại hình nào.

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
