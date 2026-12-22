# Nhận xét của Claude CLI (thay Codex): mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 11 trang (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-22-vong5.md`.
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

Tôi đã đọc 11 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

**Kết luận chính.** Lần này mặt trang có đổi, nhưng chỉ ở hai trang:

- **lec13-s01-08:** lời giải nay nêu cả hai số đếm: "10 000 lần truyền, 10 000 lần định vị".
- **lec13-s01-10:**
  - Dòng tốt nhất thêm chữ "đọc liền".
  - Dưới bảng thêm dòng so sánh "n_r b_s: 5 000·400 > 10 000·100".
  - Chú thích mã giả rút còn "θ tùy ý: xét mỗi cặp một lần". Nhận xét trước trích chữ cũ là "xét mọi cặp, mỗi cặp một lần".

Cả ba sửa đổi ở s10 đều đúng hướng nhưng mới làm một nửa. Dòng tốt nhất còn sinh ra mâu thuẫn mới với "Giả thiết: M = 3" ở đầu chính trang này. Các đề xuất về s02, s05, s07, s09, s11, trang bài tập và vị trí trang ứng dụng chưa được làm.

Hai quy định hình thức đều đạt:
- **Số trang:** mạch 1 đến mạch 6 có 11 + 13 + 11 + 12 + 18 + 7 = 72 trang, đúng trần NT-DSFA-15.
- **`fragment`:** `mach.md` không có dấu ⟨bấm⟩ nào, nên đúng quy tắc.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc chữ, hình trên 11 trang.*

### 1. Ý đồ của phần này

Có hai bảng trên đĩa: sinh viên 100 khối, đăng ký học 400 khối. Bộ nhớ chỉ giữ được vài khối. Tôi cần sắp một bảng, hoặc ghép hai bảng theo ID. Thời gian tính bằng số lần truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms, nên một lần nhảy đầu đọc đắt bằng 40 lần truyền (s02, s05).

Mạch đi như sau:
1. Phát biểu bài toán sắp (s06).
2. Thử sắp qua chỉ mục: mất 41 000 ms, chậm 932 lần so với một lần quét 44 ms (s07, s08).
3. Phát biểu bài toán ghép (s09).
4. Thử vòng lặp lồng: mất 141 640 đến 220 410 ms (s10).
5. Kết bằng ứng dụng và câu "đọc khối liền nhau, ít lần" (s11).

Sợi chỉ của mạch là đối lập giữa "đọc mỗi khối vài lần" (s01) và "mỗi khối: 25 lần" (s08). Tôi nắm được sợi chỉ này.

Chưa rút ra được:
- **Câu hỏi nêu "M = 3 hay 25 khối", nhưng cả mạch chỉ dùng M = 3. Con số 25 để làm gì: không rút ra được từ trang chiếu (lec13-s01-05).**
- Vì sao hệ thống thật cần sắp và ghép, tôi chỉ biết ở trang cuối (s11), sau khi đã học xong cả hai cách làm.

### 2. Các phương pháp xuất hiện

**(a) Bài toán sắp xếp ngoài (lec13-s01-06)**
- Tôi đọc được đầu vào, đầu ra và khóa ("A: chữ, rồi số").
- Khung "bộ nhớ: M = 3" bao 3 trong 12 ô. Nhờ vậy tôi tự thấy chỗ khó: a14 nằm cuối đĩa nhưng phải đứng đầu kết quả.
- Nhãn "chuyển thẳng, không ghi đĩa" cho biết lần ghi kết quả cuối cùng không bị tính.

**(b) Sắp qua B+-Tree không phân cụm (lec13-s01-07, lec13-s01-08)**
- *Ý tưởng:* lá đã xếp theo ID, nên đi lá từ trái sang phải là ra thứ tự đã sắp.
- *Các bước:* với từng con trỏ ở lá, định vị tới khối nó chỉ, đọc khối đó, lấy bản ghi ra.
- *Vì sao đúng:* thứ tự lá chính là thứ tự ID.
- *Vì sao đắt:* khối đích nằm rải rác. Lời giải s08 nay ghi rõ 10 000 lần truyền và 10 000 lần định vị, khớp với nhãn "mỗi khối: 25 lần" (400 · 25 = 10 000). Phần này đã tốt hơn lần trước.
- **Vì sao lần ghé thứ hai vào ô "2, 6" phải đọc lại khối: không rút ra được từ trang chiếu (lec13-s01-07, lec13-s01-08).**
  - s02 nói "khối ở bộ đệm không tốn I/O".
  - s07 ghi "lá: ở bộ đệm".
  - Cả s07 và s08 không nhắc M = 3.
  - Vì vậy tôi dễ kết luận ngược: khối 2, 6 đã đọc thì nằm trong bộ đệm, lần sau miễn phí, tức chỉ cần 400 lần truyền.
- **Vì sao 44 ms là "mốc dưới": không rút ra được từ trang chiếu (lec13-s01-08).** Ý cần có là: cách sắp nào cũng phải đọc mỗi khối ít nhất một lần.

**(c) Bài toán kết nối (lec13-s01-09)**
- Tôi đọc được 5 cặp khớp. "a3 · aA = a3A" là bản ghi ghép. f7, q6 và cL không ghép với ai.
- **Vì sao hình là hai bảng 7 và 5 bản ghi chứ không phải sinh viên ⋈ đăng ký học, và 35 cặp từ đâu ra: không rút ra được từ trang chiếu (lec13-s01-09).** Tôi phải tự nhân 7 · 5.

**(d) Vòng lặp lồng (lec13-s01-10)**
- *Ý tưởng (từ tiêu đề):* mỗi bản ghi của r quét toàn bộ s.
- *Các bước:*
  1. Định vị tới khối kế tiếp của r và đọc lên.
  2. Với từng bản ghi trong khối đó: quay về đầu s, đọc lần lượt từng khối của s.
  3. Cặp nào thỏa θ thì thêm vào khối ra.
- *Vì sao đúng:* "θ tùy ý: xét mỗi cặp một lần".
- *Khác (b) ở đâu:* s được đọc liền, nên mỗi lần quét chỉ tốn một lần định vị. Đổi lại, s bị quét n_r lần.
- **Vì sao M = 3 là "xấu nhất", và 3 khối dùng cho việc gì: không rút ra được từ trang chiếu (lec13-s01-10).** Đáp án là 1 khối r, 1 khối s, 1 khối ra, nhưng phải đến lec13-s04-03 mới có.
- **Dòng mới "tốt nhất: s vừa M, đọc liền" mâu thuẫn với "Giả thiết: xấu nhất, M = 3" ở cùng trang: không rút ra được từ trang chiếu (lec13-s01-10).**
  - Với M = 3 thì s (100 hoặc 400 khối) không thể vừa bộ nhớ.
  - Trang không nói cần bao nhiêu khối.
  - Trang không nói "đọc liền" là đọc liền bảng nào.
  - Trang không nói vì sao lúc đó n_r lần định vị (3) biến mất.
- **Dòng mới "n_r b_s: 5 000·400 > 10 000·100": tôi tính được 2 000 000 > 1 000 000, nhưng trang không nói kết luận.** Trang thiếu chữ "nên đăng ký học làm ngoài rẻ hơn", và thiếu lý do: bảng có nhiều bản ghi mỗi khối hơn thì nên làm trong. **Không rút ra được từ trang chiếu (lec13-s01-10).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| b·t_T + S·t_S; t_S = 40 t_T (s02, s08) | Số khối truyền nhân 0,1 ms cộng số lần nhảy đầu đọc nhân 4 ms. Màu nâu đỏ là truyền, màu xanh là định vị, khớp với hai thanh ở s08. | Đủ. |
| b_r = ⌈n_r/f_r⌉ (s02) | Số khối bằng số bản ghi chia số bản ghi mỗi khối, làm tròn lên. | s02 chưa định nghĩa f_r; phải đợi tiêu đề cột ở s05. M chỉ xuất hiện ở s06. |
| 10 000(t_S + t_T) = 41 000; 400·0,1 + 1·4 = 44 (s08) | Mỗi bản ghi tốn một lần định vị và một lần truyền. Quét thì đọc 400 khối liền nhau, chỉ một lần định vị. | **Lý do phải đọc lại: không rút ra được (s07, s08).** Nhãn "truyền 1 000" vẫn thiếu "ms". Chưa có dạng tổng quát n_r(t_S + t_T) và b_r t_T + t_S. Con số 41 000 được tính hai lần trên cùng trang. |
| r ⋈_θ s (s09) | Xét mọi cặp, giữ cặp thỏa θ, nối hai bản ghi thành một. | Đủ. |
| Truyền n_r b_s + b_r; định vị n_r + b_r (s10) | Mỗi nhãn (1)–(4) gắn với đúng một dòng mã giả. Tôi kiểm lại được hai hàng số. | **Dòng tốt nhất (500 · 2 · 58) không suy được từ công thức và mâu thuẫn với M = 3 (s10).** Không có công thức b_r + b_s; 2. Không có điều kiện M ≥ b_s + 2. |
| n_r b_s: 5 000·400 > 10 000·100 (s10) | Phần truyền do quét s khi sinh viên làm ngoài gấp đôi khi đăng ký học làm ngoài. | Thiếu kết quả hai tích, thiếu kết luận, thiếu lý do (n_r b_s ≈ n_r n_s / f_s). |

**Tóm lại**, còn năm chỗ "không rút ra được":
1. Đọc lại khối "2, 6" (s07, s08).
2. Vai trò của 25 khối (s05).
3. Mối nối giữa hình s09 và bảng mẫu.
4. Dòng tốt nhất ở s10: thiếu điều kiện, và nay mâu thuẫn trực tiếp với M = 3.
5. Kết luận của dòng so sánh mới ở s10.

---

## Đề xuất lần trước: đã làm gì

| Trang | Đề xuất lần trước | Trạng thái |
|---|---|---|
| s02 | Định nghĩa f_r, M | Chưa |
| s05 | Nói rõ vai trò của 25 khối | Chưa |
| s07 | "M = 3"; đổi nhãn "lá: ở bộ đệm"; hỏi cả số lần truyền; chú thích "giữa 2 và 6 … bị đẩy ra" | Chưa |
| s08 | Lời giải nêu cả truyền lẫn định vị | **Đã làm, tốt**: "10 000 lần truyền, 10 000 lần định vị" |
| s08 | Lý do đọc lại; dạng n_r(t_S + t_T); "truyền 1 000 ms"; "mốc dưới: mỗi khối 1 lần"; bỏ chú thích (1)(2) lặp lại s02 | Chưa |
| s09 | Nối hình với sinh viên ⋈ đăng ký học; "7 × 5 = 35" | Chưa |
| s10 | Điều kiện của dòng tốt nhất | **Một phần**: thêm "đọc liền", nhưng chưa có "M ≥ b_s + 2" và chưa nói bảng nào đọc liền. Sửa đổi lại tạo mâu thuẫn với "Giả thiết: M = 3". |
| s10 | Giải thích vì sao đăng ký học làm ngoài rẻ hơn | **Một phần**: có bất đẳng thức, chưa có kết luận và lý do. |
| s10 | "không phụ thuộc dữ liệu"; cột "Ngoài (r)"; chữ "phải" trong chú thích | Chưa. Chú thích còn bị rút ngắn: mất cụm "xét mọi cặp". |
| s11 | Tách ứng dụng theo bài toán; thay dòng "bộ thực thi truy vấn" | Chưa |
| — | Trang bài tập cuối mạch, có trang bù | Chưa |

Các điểm mạnh vẫn còn:
- Ô "2, 6" ở s07.
- Thanh ngang cùng trục ở s08, với nhãn "mỗi khối: 25 lần" và "chậm 932 lần".
- Câu "xét 35 cặp · 5 cặp khớp" ở s09.
- Mã giả ở s10 có I/O gắn nhãn (1)–(4).

Tôi kiểm lại toàn bộ số liệu: 41 000; 44; 932 (41 000/44 ≈ 931,8); 2 000 100 · 5 100 · 220 410; 1 000 400 · 10 400 · 141 640; 500 · 2 · 58 (500·0,1 + 2·4 = 58). Tất cả đều đúng.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 mở đầu cho cả hai bài toán, nên vai của từng phần như sau:
- Sắp qua chỉ mục (s07, s08) là *ví dụ, cách ngây thơ*.
- Vòng lặp lồng (s10) là *thuật toán phụ* làm mốc so sánh, chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Bước | Sắp xếp ngoài | Kết nối |
|---|---|---|
| Bài toán | s06 ✓ | s09 ✓ |
| Ví dụ | s06, s07–s08 ✓; thiếu lý do đọc lại | hình s09 ✓; chưa nối với bảng mẫu |
| Ứng dụng thực tế | **lệch: s11, cuối mạch** | **lệch: s11, sau thuật toán s10** |
| Tính chất | lec13-s02-02 ✓ | lec13-s04-01, **sau** s10 |
| Thuật toán phụ, vòng rút gọn | — | s10: ý tưởng ở tiêu đề ✓, mã giả ✓, độ phức tạp ✓; dòng tốt nhất thiếu điều kiện và trái giả thiết; không nói trường hợp trung bình |
| Bài tập cuối mạch | **thiếu** | **thiếu** |

**Các chỗ lệch:**

1. **lec13-s01-11, ứng dụng đặt sai chỗ.**
   - Ứng dụng của cả hai bài toán bị dồn vào trang cuối mạch.
   - Ứng dụng của sắp ngoài phải đứng ngay sau s08. Ứng dụng của kết nối phải đứng ngay sau s09, trước s10.
   - Dòng "bộ thực thi truy vấn" không gọi tên hệ thống thật nào.
2. **lec13-s01-10, thuật toán đứng trước tính chất của bài toán kết nối.**
   - Tính chất "θ tùy ý thì phải xét mọi cặp" chỉ nằm trong chú thích mã giả, mà chú thích nay còn yếu đi ("xét mỗi cặp một lần").
   - Coi vòng lặp lồng là cách ngây thơ làm mốc thì chấp nhận được, nếu chú thích nói rõ "phải xét mọi cặp".
3. **lec13-s01-10, phần đánh giá.**
   - Dòng tốt nhất trái với giả thiết M = 3 và không có công thức.
   - Không nói chi phí có phụ thuộc dữ liệu hay không, tức là không có trường hợp trung bình.
   - lec13-s04-08 có dòng tốt nhất **cùng bộ số 500 · 2 · 58** nhưng với điều kiện ngược lại: quan hệ **ngoài** vừa bộ nhớ (M ≥ 102). Ở s10 thì quan hệ **trong** vừa bộ nhớ. Nếu không ghi điều kiện, sinh viên sẽ lẫn hai dòng này.
4. **lec13-s01-08, độ phức tạp của cách ngây thơ.** Chưa có dạng tổng quát n_r(t_S + t_T), dạng mà lec13-s02-02 và lec13-s05-04 dùng lại.
5. **Bài tập cuối mạch: chưa có.** Mạch 2 đến mạch 5 đều có trang bài tập.

---

## Góp ý theo trang

Mọi sửa đổi ở gói A chỉ là sửa chữ hoặc nhãn trên hình có sẵn. Không thêm trang, không thêm `fragment`.

### Gói A, ưu tiên 1: gỡ mâu thuẫn ở lec13-s01-10

Sửa đổi vòng này đi đúng hướng, chỉ cần thêm vài chữ cho trọn:

| Chỗ | Hiện tại | Thay bằng |
|---|---|---|
| Dòng giả thiết | "Giả thiết: xấu nhất, M = 3." | "Giả thiết: M = 3 (xấu nhất): 1 khối r, 1 khối s, 1 khối ra. Chi phí chỉ phụ thuộc kích thước, không phụ thuộc dữ liệu." |
| Dòng tốt nhất | "tốt nhất: s vừa M, đọc liền \| 500 \| 2 \| 58" | "tốt nhất, M ≥ b_s + 2: s ở bộ đệm sau lần quét đầu, r đọc liền \| b_r + b_s = 500 \| 2 \| 58" |
| Tiêu đề cột | "Ngoài" | "Ngoài (r)" |
| Chú thích mã giả | "θ tùy ý: xét mỗi cặp một lần" | "θ tùy ý: **phải** xét mọi cặp, mỗi cặp một lần" |
| Dòng dưới bảng | "n_r b_s: 5 000·400 > 10 000·100" | "n_r b_s: 5 000·400 = 2 000 000 > 10 000·100 = 1 000 000. n_r b_s ≈ n_r n_s / f_s, nên bảng có f lớn hơn (sinh viên, 50) làm trong thì rẻ hơn." |

Chữ "s ở bộ đệm sau lần quét đầu" vừa giải thích vì sao n_r lần định vị (3) biến mất, vừa nhắc lại quy ước "khối ở bộ đệm không tốn I/O" ở s02. Đây chính là quy ước cần đem đối chiếu với s07 ở gói ưu tiên 2.

### Gói A, ưu tiên 2: mắt xích "đọc lại" (lec13-s01-07, lec13-s01-08)

Hình s07 đã chứa sẵn lời giải. Giữa con trỏ 2 và con trỏ 6, thuật toán đọc đúng 3 khối khác (của con trỏ 3, 4, 5), bằng M = 3. Chỉ cần ghi M lên trang là sinh viên tự thấy khối "2, 6" đã bị đẩy ra trước khi được dùng lại.

| Trang | Hiện tại | Thay bằng |
|---|---|---|
| s07, dòng 2 | "400 khối theo thứ tự chèn." | "400 khối theo thứ tự chèn, 25 bản ghi mỗi khối; bộ nhớ M = 3 khối." |
| s07, câu hỏi | "mấy lần định vị, 4, 400 hay 10 000?" | "mấy lần truyền, mấy lần định vị: 4, 400 hay 10 000?" (để khớp với lời giải mới ở s08) |
| s07, nhãn lá | "lá: ở bộ đệm" | "chỉ mục: không tính I/O" |
| s07, dưới "2, 6" | — | "giữa 2 và 6: đọc khối 3, 4, 5 → M = 3 đầy, khối 2, 6 bị đẩy ra" |
| s08, trực quan | "Khối liền: một lần định vị." (lặp lại s06) | "Khối cần tiếp gần như luôn đã rời bộ nhớ 3 khối: mỗi bản ghi một lần định vị, một lần truyền." |
| s08, góc phải trên | "(1) truyền · (2) định vị" và "10 000 (t_S + t_T) = 41 000 ms" | Hai dạng tổng quát: "qua chỉ mục: n_r(t_S + t_T)" và "quét: b_r t_T + t_S". Con số 41 000 đã có ở dòng bên trái. |
| s08, nhãn thanh | "truyền 1 000"; "mốc dưới" | "truyền 1 000 ms"; "mốc dưới: mỗi khối 1 lần" (song song với "mỗi khối: 25 lần") |

*Hình đề xuất cho s07 (tĩnh, không `fragment`):* dưới dải 400 khối, vẽ một dải 3 ô có khung nét đứt, nhãn "bộ nhớ khi tới con trỏ 6". Ba ô ghi "khối 3", "khối 4", "khối 5". Bên cạnh có một ô viền đứt màu xám ghi "khối 2, 6: đã bị đẩy ra → đọc lại".

### Gói A, ưu tiên 3: sửa chữ ở lec13-s01-02, lec13-s01-05, lec13-s01-09

- **s02, dòng Ký hiệu:** thêm "; f_r: bản ghi mỗi khối; M: số khối bộ nhớ".
- **s05, dưới khung:** thêm "Mạch này: hai cách ngây thơ, M = 3. Mạch 2–5: cách tốt, so M = 3 với M = 25."
- **s09:**
  - Ở khoảng trống bên trái hình, thêm: "Bài toán mẫu: sinh viên ⋈ đăng ký học, A = ID; hình: bản thu nhỏ."
  - Đổi "xét 35 cặp" thành "xét 7 × 5 = 35 cặp".

### Gói B, ưu tiên 4: đặt ứng dụng đúng chỗ (0 trang)

- **Chuyển s11 lên ngay sau s08**, đổi tiêu đề thành "Ứng dụng của sắp xếp ngoài". Trang có ba dòng:
  - PostgreSQL: ORDER BY hoặc CREATE INDEX vượt `work_mem`.
  - Hadoop: sắp trước Reduce.
  - Kết nối trộn cần hai đầu vào đã sắp (mạch 5).
- **Ứng dụng của kết nối: một dòng trên s09**, đặt dưới dòng bài toán mẫu: "Ứng dụng: mọi truy vấn ghép bảng; bộ tối ưu (PostgreSQL, MySQL) ước lượng b t_T + S t_S cho từng thuật toán kết nối rồi chọn cách rẻ nhất (mạch 4–6)." Dòng này thay cho dòng "bộ thực thi truy vấn".
- Câu "Kết luận: đọc khối liền nhau, ít lần." chuyển xuống trang bài tập.

### Gói B, ưu tiên 5: trang bài tập cuối mạch (+1 trang, bù bằng gộp lec13-s01-03 với lec13-s01-04)

- **Bù trang:** gộp s03 và s04 thành một trang hai cột: 5 mục tiêu bên trái, 7 mục nội dung bên phải. Cả hai trang hiện đều trống quá nửa.
- **Nội dung:** dùng Bài tập 13.1 của ghi chú nếu hợp với mạch này. Nếu không, dùng ba câu có đáp số:
  - **(a)** Sắp bảng sinh viên qua chỉ mục không phân cụm, M = 3: bao nhiêu lần truyền, lần định vị, bao nhiêu ms? *Đáp số:* 5 000 lần truyền và 5 000 lần định vị, 20 500 ms; mốc dưới là 100·0,1 + 4 = 14 ms.
  - **(b)** Dữ liệu s09, 2 bản ghi mỗi khối: vòng lặp lồng tốn bao nhiêu lần truyền, lần định vị? *Đáp số:* r làm ngoài: 7·3 + 4 = 25 lần truyền, 7 + 4 = 11 lần định vị. s làm ngoài: 5·4 + 3 = 23 lần truyền, 5 + 3 = 8 lần định vị.
  - **(c)** Ở (b), quan hệ ngoài ít bản ghi hơn thì rẻ hơn. Ở s10, đăng ký học (nhiều bản ghi hơn) làm ngoài lại rẻ hơn. Vì sao? *Gợi ý:* n_r b_s ≈ n_r n_s / f_s; tích n_r n_s không đổi khi đổi vai.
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

1. **s10:** thêm "M ≥ b_s + 2" và "s ở bộ đệm sau lần quét đầu" vào dòng tốt nhất; thêm kết luận cho dòng n_r b_s; ghi "1 khối r, 1 khối s, 1 khối ra" và "không phụ thuộc dữ liệu". Sửa đổi vòng này đã mở ra mâu thuẫn, nên cần sửa trước.
2. **s07, s08:** ghi "M = 3" và "giữa 2 và 6 … bị đẩy ra"; đưa dạng tổng quát n_r(t_S + t_T) lên trang; thêm "ms" và "mỗi khối 1 lần" vào nhãn thanh.
3. **s09, s05, s02:** nối hình với bảng mẫu; nói vai trò của 25 khối; định nghĩa f_r và M.
4. **s11 và trang bài tập:** đặt mỗi ứng dụng ngay sau bài toán của nó; thêm trang bài tập, bù bằng gộp s03 với s04.

Riêng gói A, toàn sửa chữ, đã gỡ được cả năm chỗ "không rút ra được".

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
