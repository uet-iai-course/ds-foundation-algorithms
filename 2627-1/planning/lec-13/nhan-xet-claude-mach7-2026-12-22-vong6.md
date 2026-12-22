# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 14 trang (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec13-s07-00, lec13-s07-01, lec13-s07-02, lec13-s07-03, lec13-s07-04, lec13-s07-05, lec13-s07-06, lec13-s07-07, lec13-s07-08, lec13-s07-09, lec13-s07-10, lec13-s07-11, lec13-s07-12, lec13-s07-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 7 "Bài tập trên lớp" (lec13-s07-00 … lec13-s07-13), bản sau chỉnh sửa

Tôi đã đọc lần lượt 14 ảnh trong `trang/`, đọc công thức chính xác trong `mach.md`, và đối chiếu với `cac-mach-khac.md` để biết sinh viên đã học những gì. Tôi tính lại mọi con số trên trang. Tất cả đều đúng:
- 53 010 s, 6 510 s và 8,1 lần;
- 500,04 s, 506,04 s và 1,2 %;
- 201 800 và 201 500;
- 14 500 và 10 054;
- bảng ba miền ở s07-11;
- sáu dòng M = 3…8 ở s07-12;
- bốn dòng M = 30 ở s07-13.

**So với bản được nhận xét lần trước, có hai chỗ thay đổi nhìn thấy được:**
1. **lec13-s07-03:** nhãn (2) đổi từ "mỗi lô: 2p − 1 lần" thành "mỗi lô: 2(p − 1) đọc ghi, +1 lượt cuối".
2. **lec13-s07-13:** câu kết có thêm phạm vi: "Trên đĩa từ, đếm lần truyền chọn sai khi M ≤ 201."

Mười hai trang còn lại giống bản trước. Ba việc nặng nhất của nhận xét trước chưa được làm: phân hoạch đệ quy, quy tắc hòa vốn và câu (a) theo M.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Phần này đem các công thức chi phí đã học (sắp xếp–trộn, lô b_b, theo khối, trộn, băm) áp vào số liệu cỡ thật để xem một điều: đếm số lần truyền khối có đủ để chọn phương án không, hay phải tính cả định vị. Mạch có hai bài:
- **Sắp 40 GB.** Trên đĩa từ, lô 100 nhanh gấp 8,1 lần. Trên flash thì lô 1 lại nhanh hơn một chút.
- **So ba cách kết nối r₁ ⋈ r₂ theo M.** Theo số lần truyền, băm ít hơn khi M ≤ 201. Theo thời gian, theo khối nhanh hơn ở mọi M. Câu cuối chốt lại: trên đĩa từ, đếm lần truyền chọn sai khi M ≤ 201.

Câu chốt cuối nay đã rõ phạm vi. Tuy vậy, ba điều vẫn **không rút ra được từ trang chiếu**:
- **lec13-s07-00:** câu hỏi trung tâm. Trang chỉ có dòng từ khóa "lần truyền hay thời gian", không có câu hỏi nào để sinh viên đặt mình vào.
- **lec13-s07-00 và lec13-s07-13:** vì sao bài sắp đi trước bài kết nối, và chúng nối nhau thế nào. Lời hứa "flash: định vị rẻ" chỉ được trả lời cho bài sắp, còn bài kết nối thì không.
- **lec13-s07-05 và lec13-s07-12:** đĩa từ lúc thì "định vị đắt gấp 50" (bài 13.7), lúc thì gấp 40 (câu d). Không trang nào ghi số 40.

### 2. Từng phương pháp

**(A) Sắp xếp–trộn, b_b = 1, đĩa từ (lec13-s07-02)**
- *Ý tưởng:* bộ nhớ 10⁴ khối đủ trộn cả 1 000 đoạn trong một lượt.
- *Các bước:*
  - đổi dung lượng ra số khối, đổi tốc độ ra thời gian truyền một khối;
  - tạo đoạn: đọc, sắp, ghi; mỗi đoạn hai lần định vị;
  - lượt cuối: chỉ đọc, các đoạn đọc xen kẽ nên mỗi khối một lần định vị;
  - nhân số lần truyền với 0,1 ms, số lần định vị với 5 ms.
- *Vì sao giải được:* 9 999 đường ≥ 1 000 đoạn, nên chỉ cần một lượt.
- Kể lại được. Ý "mỗi khối một lần định vị" phải nhớ từ s02-10. "K = 9 999" phải tự biết K = M − 1.

**(B) Lô b_b = 100 (lec13-s07-03)**
- *Ý tưởng:* mỗi lần định vị đọc cả 100 khối liền nhau. Đổi lại chỉ còn 99 đường trộn, nên phải thêm một lượt.
- *Các bước:* tạo đoạn như cũ. Lượt giữa đọc và ghi từng lô: 2 lần định vị mỗi lô. Lượt cuối đọc từng lô: 1 lần. Hình thanh cho thấy bớt 48 500 s định vị, thêm 2 000 s truyền.
- *Khác (A):* đổi bớt số đường trộn lấy ít lần định vị hơn.
- **Đã kể lại được** vì sao mỗi lô bị định vị 3 lần, nhờ nhãn mới "2(p − 1) đọc ghi, +1 lượt cuối".
- Còn **không rút ra được từ trang chiếu lec13-s07-03:**
  - lượt giữa biến 1 000 đoạn thành bao nhiêu đoạn (11);
  - số lô ⌈b_r/b_b⌉ = 10⁵ là bao nhiêu;
  - trang không nói đây là cải tiến của (A).

**(C) Flash (lec13-s07-05)**
- *Ý tưởng:* trên flash, định vị chỉ đắt gấp 2 lần truyền. Thêm một lượt để bớt định vị không còn lợi: tốn thêm 200 s mà chỉ bớt được 194 s.
- Kể lại được. Nhưng **không rút ra được từ trang chiếu lec13-s07-05** vì sao tỉ số 2 vừa đủ để lô thua. Trang không có mốc hòa vốn: lô bỏ ra 2,06 lần truyền để bớt một lần định vị, nhỉnh hơn 2.

**(D) Kết nối theo khối, r₁ hay r₂ ngoài (lec13-s07-07)**
- *Ý tưởng:* nạp M − 2 khối của quan hệ ngoài thành một nhóm; mỗi nhóm quét trọn quan hệ trong một lần.
- *Ví dụ M = 8:* r₁ có 134 nhóm; nhóm cuối chỉ 2 khối mà vẫn quét trọn r₂. Vì vậy r₂ ngoài ít hơn 300 lần truyền. Hai cách có phần chính bằng nhau, cỡ 1 200 000/(M − 2).
- **Không rút ra được từ trang chiếu lec13-s07-07:**
  - "Hệ quả 13.23" nằm ở đâu: s04-10 chỉ ghi "Hệ quả.", không có số;
  - "không tốn hơn" nói về truyền, định vị hay cả hai;
  - điều kiện "M − 2 chia hết 800" chỉ là điều kiện đủ. M = 8 nằm ngoài điều kiện; M = 30 cũng nằm ngoài mà r₁ vẫn ít truyền hơn (s07-13);
  - vì sao câu (d) ở s07-10 chọn r₁ ngoài, khi s07-07 vừa kết luận r₂ ít hơn. Hai cột định vị 268 và 500 đã có số nhưng không được dùng.

**(E) Kết nối trộn, chưa sắp (lec13-s07-08)**
- *Ý tưởng:* sắp ngoài hai quan hệ theo C, ghi ra đĩa, rồi đi song song một lượt.
- *Khác (D):* không phải quét lại quan hệ trong, nhưng phải trả chi phí sắp.
- Kể lại được, nhờ dòng "Sắp bỏ lần ghi cuối; trộn đọc lại r₁, r₂ đã ghi".

**(F) Kết nối băm, r₁ dựng (lec13-s07-09)**
- *Ý tưởng:* mỗi phân hoạch của r₁ phải vừa bộ nhớ, cộng một khối vào. Hình 28/29 ô cho thấy M = 28 thiếu chỗ, M = 29 vừa.
- Với M ≤ 28, tôi **chỉ dựng lại được bằng cách so với s05-14**. Ở đó, M = 3 cho 2·500·6 + 500, nên ở đây 2·2 300·q + 2 300. Trang s07-09 không dẫn về s05-14.
- **Không rút ra được từ trang chiếu lec13-s07-09:**
  - phân hoạch đệ quy làm gì qua từng tầng;
  - vì sao q = ⌈log_{M−1}(800/M)⌉;
  - vì sao hàng M ≥ 29 có số hạng 4⌈800/M⌉ mà hàng M ≤ 28 thì không;
  - hai hàng thực ra là một công thức, vì q = 1 ⇔ M ≥ 29.
- *Hình:* hai ô tràn ở hàng M = 28 cùng màu đỏ, nhưng một ô là "ra", một ô là "vào". Nhãn "ra 29" lại nằm gọn trong khung 28 ô, dễ đọc thành "29 ô ra vừa khung".

**(G) So theo số lần truyền (lec13-s07-11)**
- *Ý tưởng:* chia M thành ba miền; trên mỗi miền so chặn dưới của bên này với chặn trên của bên kia.
- Kể lại được. Riêng "≤ 43 700 (q ≤ 9)" phải tự suy ra rằng số này tính ở M = 3 và bỏ khối lẻ.

**(H) So theo thời gian (lec13-s07-12)**
- *Ý tưởng:* băm có ít nhất 4 600 lần định vị, nên tốn ít nhất 19 090 ms ở mọi M. Theo khối, từ M ≥ 9 chỉ còn tối đa 18 250 ms. Với M ≤ 8 thì so từng dòng.
- Kể lại được. Công thức của cột "Băm (ms)" (18 860q + 230) không có trên trang.

**(I) Kiểm tra M = 30 (lec13-s07-13)**
- Theo số lần truyền: băm ít nhất. Theo thời gian: theo khối nhanh nhất. Câu kết nay có phạm vi M ≤ 201.
- **Không rút ra được từ trang chiếu lec13-s07-13:**
  - câu "chọn sai khi M ≤ 201" dựa vào s07-11 và s07-12, nhưng trang lại có tựa "kiểm tra với M = 30";
  - "chọn sai" là chọn gì thay cho gì: chọn băm, trong khi theo khối nhanh hơn;
  - trên flash thì sao.

### 3. Các công thức chính

| Công thức (trang) | Mỗi thành phần đo gì, làm gì | Rút ra từ trang? |
|---|---|---|
| b_r, M, D, t_T, t_S (s07-02) | đổi ra số khối, số đoạn, thời gian cho mỗi khối | Có |
| b = 2b_r + b_r; S = 2D + b_r (s07-02) | (1) tạo đoạn: đọc, ghi; mỗi đoạn 2 lần định vị · (2) lượt cuối: mỗi khối 1 lần | Có, nhờ nhớ s02-10 |
| T = b·0,1 + S·5 (s07-02) | lần truyền × t_T + lần định vị × t_S, có tô màu | Có |
| K = ⌊10⁴/100⌋ − 1; p = 2 vì 1 000 ≤ 99² (s07-03) | số đường khi nạp theo lô; hai lượt đủ cho 99² đoạn | Có |
| S = 2D + ⌈b_r/b_b⌉(2p − 1) (s07-03) | số lô × (2 lần định vị mỗi lượt giữa + 1 ở lượt cuối) | **Có (mới).** Riêng số lô 10⁵ phải tự tính |
| t_S/t_T = 2, so với 50 (s07-05) | định vị đắt gấp mấy lần truyền | Có, nhưng thiếu mốc để biết 2 là "nhỏ" |
| ℓ = ⌈b/(M − 2)⌉; 1 500ℓ₁ + 800; 2ℓ₁ (s07-07) | số nhóm; mỗi nhóm quét trọn r₂, cộng một lần đọc r₁; mỗi nhóm 2 lần định vị | Có |
| ≈ 1 200 000/(M − 2) (s07-07) | phần chính bằng nhau | Có |
| Hệ quả 13.23 (s07-07) | điều kiện đủ để r₁ ngoài không thua | **Một phần (lec13-s07-07):** không tra được số hiệu, không rõ đại lượng so sánh, không rõ chiều của điều kiện |
| p₁, p₂; bảng 5 phần (s07-08) | số lượt sắp; sắp, ghi lại, trộn | Có |
| n_h = ⌈800/M⌉; n_h + 1 ≤ M (s07-09) | số phân hoạch; n_h khối ra + 1 khối vào phải vừa bộ nhớ | Có, nhờ hình |
| q; 4 600q + 2 300; 4 600q (s07-09) | số tầng chia; mỗi tầng đọc, ghi 2 300 khối; tầng cuối đọc lại | **Chỉ dựng được nhờ so với s05-14, trang không dẫn (lec13-s07-09)** |
| 158ℓ₁ + 80; ≥ 19 090 (s07-12) | thời gian theo khối; mức sàn của băm | Có |
| cột Băm (ms) (s07-12) | 0,1(4 600q + 2 300) + 4·4 600q | **Không có trên trang (lec13-s07-12)** |
| T_h ≥ 19 090 > 4 662 (s07-13) | chặn dưới của băm vẫn lớn hơn theo khối | Có. Dòng này cần về logic, vì chặn trên ≤ 19 532,8 một mình không chứng minh được băm chậm hơn |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trang | Trạng thái |
|---|---|---|
| Ưu tiên 1: phân hoạch đệ quy đi vòng rút gọn, gộp s07-10 vào s07-06 | s07-09, s07-10 | **Chưa làm** (vòng thứ năm) |
| Ưu tiên 2: quy tắc hòa vốn Δb/ΔS < t_S/t_T, cột flash, thước tỉ lệ | s07-05, s07-13 | **Chưa làm** |
| Ưu tiên 2: câu kết có phạm vi | s07-13 | **Làm một phần:** có "khi M ≤ 201", thiếu vế flash và thiếu "chọn gì thay cho gì" |
| Ưu tiên 3: câu (a) theo M; Hệ quả (s04-10); vì sao (d) chọn r₁ | s07-07 | **Chưa làm** |
| Ưu tiên 4: câu hỏi trung tâm, dòng nhắc, câu dự đoán, dòng "Trực quan." | s07-00, 01, 04, các trang lời giải | **Chưa làm** |
| Ưu tiên 5: nhãn (2) "mỗi lô 3 lần" ở s07-03 | s07-03 | **Làm một phần:** "2(p − 1) đọc ghi, +1 lượt cuối" |
| Ưu tiên 5, phần còn lại ở s07-03: dải lượt "1 000 → 11 → ra", màu cho T, thứ tự nhãn trong hình | s07-03 | **Chưa làm** |
| Ưu tiên 5: ví dụ xuyên suốt M = 30; tô ô "vào" khác màu; nhãn trục s07-11; công thức cột băm ở s07-12 | s07-06, 09, 11, 12 | **Chưa làm** |

**Chỗ sửa ở lec13-s07-03 làm tốt.** Nhãn mới tách 2p − 1 thành phần lượt giữa và phần lượt cuối, đúng như cách s02-10 tách chi phí theo lượt. Nhờ đó sinh viên tự kể được vì sao mỗi lô bị định vị 3 lần. Ba chỗ còn thiếu:
- nhãn vẫn dùng ký hiệu, không cho số cụ thể;
- không nói lượt giữa làm gì với 1 000 đoạn;
- trong hình, nhãn "truyền 5 000 s" vẫn đứng trước "định vị 1 510 s", ngược thứ tự hai phần trên thanh.

Nên sửa nhãn thành "(2) 10⁵ lô × 3: lượt giữa đọc và ghi, lượt cuối đọc". Đó là một dòng, không tốn chỗ.

**Chỗ sửa ở lec13-s07-13 đúng về nội dung**, nhưng đặt chỗ chưa khéo:
1. Câu này tổng kết s07-11 và s07-12, nhưng lại nằm trên trang kiểm tra M = 30. Sinh viên đọc tựa đề sẽ tưởng kết luận rút ra từ bảng M = 30.
2. "Chọn sai" chưa nói chọn gì. Nên viết: "đếm lần truyền chọn băm, nhưng theo khối nhanh hơn".
3. Lời hứa "flash" của s07-00 vẫn chưa được trả lời cho bài kết nối. Ở M = 30 trên flash, băm nhanh nhất: khoảng 164 ms, so với 444 ms của theo khối.

---

## Đối chiếu trình tự NT-DSFA-14 / NT-DSFA-15

Mạch 7 là khâu "bài tập cuối" của cả bài. Với mỗi bài tập, tôi áp trình tự rút gọn: đề → tính chất, mô hình dùng → ý tưởng → các bước → đánh giá. Thuật toán phụ phải đi vòng rút gọn.

1. **Bước "bài toán" thiếu câu hỏi trung tâm (lec13-s07-00).** Trang chỉ có dòng từ khóa. Câu trả lời đến ở dòng cuối s07-13, nhưng câu hỏi thì chưa bao giờ được đặt ra.
2. **Bước "tính chất, mô hình" chưa nhắc lại:**
   - s07-02 và s07-03 dùng K, p, b, S của s02-10 và s03-03;
   - s07-09 dùng n_h của s05-13 và công thức đệ quy của s05-14;
   - s07-07 dẫn "Hệ quả 13.23", một số hiệu không có trên mặt trang s04-10.

   Nhãn mới ở s07-03 bù được một phần cho chỗ này.
3. **Không trang lời giải nào có dòng "Trực quan."**, trong khi các mạch trước đều có (s02-10, s04-08, s05-13). s07-03 thực chất là bước cải tiến của s07-02, nhưng trang không nói vậy.
4. **Thuật toán phụ chưa đi vòng rút gọn (lec13-s07-09).** Phân hoạch đệ quy cho hàng 4 600q + 2 300, hàng được dùng thẳng ở s07-11 và s07-12. Cả ý tưởng, mã giả có lời gọi lại và độ phức tạp đều vắng. Đây là chỗ lệch nặng nhất, qua năm vòng chưa sửa. (Chỗ đúng nhất cho vòng rút gọn này là cạnh s05-14 ở mạch 5. Nếu giữ trong mạch 7 thì làm như ưu tiên 1 bên dưới.)
5. **Ví dụ đổi liên tục trong bài 13.9.** Câu (a) dùng M = 8, (b) dùng M = 30, (c) dùng 28/29 và 10, (d) dùng 3…8, rồi trang cuối quay lại M = 30. Kết luận "r₂ ít hơn" ở (a) bị đảo ngầm ở (d) và s07-13.
6. **Đánh giá còn hở ở ba chỗ:**
   - câu (a) mới có điều kiện đủ (s07-07);
   - hàng M ≥ 29 tính khối lẻ, hàng M ≤ 28 bỏ, mà trang không ghi (s07-09, s07-11);
   - s07-05 thiếu mốc hòa vốn.

   Chỗ thứ tư của vòng trước, câu kết thiếu phạm vi M ở s07-13, đã sửa.
7. **Đề tách trang không đều (lec13-s07-10).** Đề câu (d) chiếm trọn một trang gần trống, trong khi phần giảng đang đúng trần 72 trang.
8. **Những điểm đúng quy định:**
   - không nhắc lại ứng dụng (đã có ở s01-11);
   - không có `fragment`, vì `mach.md` không có ⟨bấm⟩ nào và mạch không có listing;
   - không có bước cải tiến riêng, chấp nhận được với mạch bài tập.

---

## Vấn đề và đề xuất theo trang (theo thứ tự ưu tiên)

> Đề xuất phân hoạch đệ quy đã qua năm vòng chưa làm. Vì vậy, dưới đây tôi đưa thêm một **đường tối thiểu**: sửa ngay trong trang, không đụng ngân sách trang. Nếu vòng này chỉ làm được ba việc, nên làm 1a, 2 và 3a.

### Ưu tiên 1: phân hoạch đệ quy kể lại được (lec13-s07-09)

**1a. Đường tối thiểu, 0 trang.** Thay khối ba dòng ký hiệu ở chân lec13-s07-09 (dòng q, dòng "M ≤ 28", dòng "M ≥ 29") bằng ba thứ:
- **Một dòng nhắc lại:** "M ≤ 28: phân hoạch đệ quy (s05-14). Mỗi tầng chia mỗi phần của r₁ cho M − 1 và đọc, ghi cả 2 300 khối; lặp q tầng tới khi mỗi phần ≤ M; cuối cùng dựng, dò đọc lại 2 300."
- **Một dải tầng nhỏ** (hình tĩnh, không `fragment`), cho M = 10:
  - các ô "800 →÷9→ 88,9 →÷9→ 9,9 ≤ 10";
  - ngoặc dưới ghi "q = 2 tầng";
  - nhãn "2 × 4 600 + 2 300 = 11 500 lần truyền".
- **Một dòng nối hai hàng của bảng:** "q = 1 ⇔ 800 ≤ M(M − 1) ⇔ M ≥ 29; khi đó 4 600 + 2 300 = 6 900, đúng hàng trên bỏ 4n_h khối lẻ."

Cùng lúc chỉnh hình 28/29:
- hàng M = 28 vẽ 29 ô "ra" vượt khung 1 ô, ô "vào" tô màu khác;
- nhãn tràn ghi "ra thừa 1 + vào 1 = thiếu 2".

**1b. Đường đầy đủ, 0 trang ròng.** Đường này đúng vòng rút gọn của NT-DSFA-14.
- Đưa đề câu (d) lên lec13-s07-06 thành gạch thứ tư: "(d) so (a) r₁ ngoài với (c): theo số lần truyền, M = 3…799; theo thời gian, t_S = 4 ms, t_T = 0,1 ms". Trang này còn khoảng 150 px trống. Như vậy bỏ được lec13-s07-10.
- Trang được giải phóng đặt ngay sau s07-09, tựa "Khi M ≤ 28: phân hoạch đệ quy", gồm:
  - *Ý tưởng, một dòng:* phân hoạch còn lớn hơn M thì chia tiếp bằng hàm băm mới.
  - *Mã giả,* dùng lại tên hàm của s05-11:
    ```
    KẾT-NỐI-BĂM-ĐỆ-QUY(r, s, j)              ▷ s dựng; tầng j dùng h_j
      nếu b_s ≤ M: W ← DỰNG(s); DÒ(r, W); trả
      s₁..s_{M−1} ← PHÂN-HOẠCH(s; h_j)
      r₁..r_{M−1} ← PHÂN-HOẠCH(r; h_j)
      với i ← 1..M−1: KẾT-NỐI-BĂM-ĐỆ-QUY(rᵢ, sᵢ, j+1)   ▷ gọi lại
    ```
  - *Ví dụ ngay dưới mã giả:* dải tầng của 1a, thêm M = 28 (800 → 29,6 > 28 → 1,1: q = 2) và M = 29 (800 → 28,6 ≤ 29: q = 1).
  - *Độ phức tạp:* mỗi tầng 4 600 lần truyền và 4 600 lần định vị; q = ⌈log_{M−1}(800/M)⌉; tầng cuối thêm 2 300 lần truyền. Mô hình như s05-14: bỏ khối lẻ, bỏ định vị của dựng và dò.

### Ưu tiên 2: khép mạch bằng một quy tắc hòa vốn (lec13-s07-05, lec13-s07-13)

Ba phép so của mạch cùng một dạng: phương án ít định vị tốn thêm Δb lần truyền nhưng bớt ΔS lần định vị. Từ T = b·t_T + S·t_S suy ra ngay: **phương án ít định vị nhanh hơn ⇔ Δb/ΔS < t_S/t_T.** Đây là tính chất có chứng minh một dòng mà mạch đang thiếu. Nó cũng trả lời ngay "vì sao 2 là nhỏ".

| Phép so | Δb | ΔS | Δb/ΔS | Đĩa từ (40–50) | Flash (2) |
|---|---|---|---|---|---|
| M = 8: r₁ ngoài so với r₂ ngoài | 300 | 232 | 1,29 | r₁ thắng | r₁ thắng |
| 13.7: b_b = 100 so với b_b = 1 | 2·10⁷ | 9,7·10⁶ | 2,06 | lô thắng | lô thua sát nút |
| M = 30: theo khối so với băm | 37 292 | 4 650 | 8,02 | theo khối thắng | băm thắng |

- **lec13-s07-05:** thay dòng "Lời giải" bằng: "Lô 100 trả 2·10⁷ lần truyền để bớt 9,7·10⁶ lần định vị: Δb/ΔS ≈ 2,06. Lô chỉ thắng khi Δb/ΔS < t_S/t_T: đĩa từ 50, thắng 8,1 lần; flash 2, thua 1,2 %."
- **lec13-s07-13:**
  - *Gộp hai chặn vào bảng:* ghi hàng băm thành khoảng "6 900–7 008 · 4 600–4 708 · 19 090–19 532,8". Chặn dưới vẫn có mặt, đủ để kết luận theo khối nhanh hơn, nên bỏ được dòng T_h và nhãn T_h.
  - *Cột mới:* đổi "ms" thành "đĩa từ (ms)", thêm cột "flash (ms)": 444,16 · 449,16 · 346,08 · ≤ 164,24.
  - *Hình "thước tỉ lệ"* đặt vào chỗ dòng T_h:
    - trục ngang log từ 1 tới 100, nhãn "Δb/ΔS: số lần truyền trả thêm cho mỗi lần định vị bớt được";
    - vạch "flash: 2", dải nhạt "đĩa từ: 40–50";
    - ba chấm 1,29 · 2,06 · 8,02, mỗi chấm có nhãn;
    - chú thích "chấm nằm trái vạch: phương án ít định vị thắng trên thiết bị đó".
  - *Câu kết:* "Đĩa từ (t_S/t_T = 40): đếm lần truyền chọn băm khi M ≤ 201, nhưng theo khối nhanh hơn ở mọi M, nên chọn sai trên 3…201. Flash (= 2): ở M = 30 băm nhanh nhất, nên đếm lần truyền chọn đúng."

### Ưu tiên 3: câu (a) và lựa chọn ở (d) (lec13-s07-07)

- **3a.** Thay dòng "Lời giải" bằng hai dòng có thời gian:
  - "M = 8: r₁ 201 800 truyền, 268 định vị, 21 252 ms; r₂ 201 500, 500, 22 150 ms."
  - "r₁ thua 300 lần truyền nhưng bớt 232 lần định vị (Δb/ΔS = 1,29), nên nhanh hơn; vì vậy (d) dùng r₁ ngoài."

  Thông điệp của cả mạch nhờ đó xuất hiện ngay từ câu (a).
- **3b.** Sửa dòng hệ quả: "Hệ quả (s04-10): M − 2 chia hết 800 thì r₁ ngoài không tốn hơn, cả truyền lẫn định vị. M = 8: 6 không chia hết 800, hệ quả không áp dụng."
- **3c.** Nhãn khung phóng to: "4 khối trống × quét r₂: ≈ 1 000 lần truyền thừa". Hình và con số chênh 300 = 1 000 − 700 nối thẳng vào nhau.
- **Bố cục:** trang đang chật, tựa đề sát mũi tên điều hướng. Rút dòng b₁, b₂ thành dòng nhỏ dưới tựa đề để lấy chỗ.

### Ưu tiên 4: câu hỏi trung tâm, mô hình, ý tưởng (chỉ sửa chữ)

- **lec13-s07-00:** thay dòng từ khóa bằng: "Chọn b_b, chọn cách kết nối: đếm số lần truyền có đủ không? Đĩa từ: định vị đắt gấp 40–50 lần truyền · flash: chỉ gấp 2."
- **lec13-s07-01** (trang còn gần nửa trống):
  - dòng nhắc: "Nhắc lại (s02-10, s03-03): T = b·t_T + S·t_S; K = ⌊M/b_b⌋ − 1; p = ⌈log_K D⌉; b = b_r(2p + 1); S = 2D + ⌈b_r/b_b⌉(2p − 1)";
  - câu dự đoán: "b_b = 100 tốn nhiều lần truyền hơn; có chậm hơn không?"
- **lec13-s07-04:** thêm câu dự đoán "Trên flash, b_b = 100 còn thắng không?"
- **Dòng "Trực quan." trên các trang lời giải:**
  - s07-03: "Lô 100: mỗi lần định vị đọc 100 khối, nhưng chỉ còn 99 đường nên thêm một lượt";
  - s07-08: "Sắp hai quan hệ, ghi lại, rồi trộn một lượt";
  - s07-09: "Mỗi phân hoạch của r₁ phải vừa M khối, cộng một khối vào".
- **lec13-s07-06:** thêm dòng "Ví dụ xuyên suốt: M = 30 (đối chiếu ở trang cuối)".

### Ưu tiên 5: chỉnh nhỏ

- **lec13-s07-03:**
  - thêm dải lượt mảnh trên hình: "1 000 đoạn →(99 đường)→ 11 đoạn →(lượt cuối)→ ra";
  - tô màu 0,1 và 5 trong dòng T như ở s07-02;
  - đặt nhãn "định vị 1 510 s" trước "truyền 5 000 s".
- **lec13-s07-11:**
  - ghi "≤ 43 700 (M = 3, q = 9, bỏ khối lẻ)";
  - đặt nhãn hai đoạn đầu của trục là "băm đệ quy" và "băm một lượt".
- **lec13-s07-12:**
  - đầu cột ghi "Băm (ms) = 18 860q + 230";
  - dòng kết ghi "M ≥ 9: ℓ₁ ≤ 115, ≤ 18 250 ms";
  - ghi rõ "đĩa từ, t_S/t_T = 40".

---

## Ngân sách trang

| Thay đổi | Số trang |
|---|---|
| Đường tối thiểu 1a, ưu tiên 2 (s07-05, s07-13: thay dòng T_h bằng khoảng trong bảng và thước tỉ lệ), ưu tiên 3, 4, 5 | 0, làm trong trang hiện có |
| Nếu chọn đường đầy đủ 1b: gộp đề (d) vào s07-06, bỏ lec13-s07-10 | −1 |
| Nếu chọn 1b: trang "Khi M ≤ 28: phân hoạch đệ quy" sau s07-09 | +1 |
| **Tổng** | **0: mạch giữ 14 trang, bài giữ đúng 72 trang** |

---

## Chấm điểm

Hai chỗ sửa đều đúng hướng và mỗi chỗ gỡ được một mục "không rút ra được": mỗi lô bị định vị 3 lần ở s07-03, và phạm vi của câu kết ở s07-13. Nhưng mục Kể lại vẫn còn những chỗ hổng ở:
- s07-00: câu hỏi trung tâm, lời hứa flash;
- s07-07: hệ quả, lựa chọn r₁;
- s07-09: phân hoạch đệ quy;
- s07-12: công thức cột băm.

Vì vậy "Ý đồ" và "Hiểu trực quan" chưa thể từ 9 trở lên, và "Liên kết ví dụ–toán" cũng chưa. Ý đồ nhích nửa điểm vì thông điệp cuối mạch nay đã có phạm vi. Các tiêu chí khác giữ nguyên, vì các chỗ lệch trình tự nặng (thuật toán phụ, mô hình, ý tưởng, ví dụ xuyên suốt) chưa đổi.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
