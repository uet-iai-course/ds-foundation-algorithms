# Nhận xét của Claude CLI (thay Codex): mạch 3 "Ghép các véc-tơ chủ đề tính trước", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 9 trang (lec04-s03-00, lec04-s03-01, lec04-s03-02, lec04-s03-03, lec04-s03-04, lec04-s03-05, lec04-s03-06, lec04-s03-07, lec04-s03-08).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Ghép các véc-tơ chủ đề tính trước" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/3

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 9 trang của phần này, đúng thứ tự trình chiếu (lec04-s03-00, lec04-s03-01, lec04-s03-02, lec04-s03-03, lec04-s03-04, lec04-s03-05, lec04-s03-06, lec04-s03-07, lec04-s03-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 3, «Ghép các véc-tơ chủ đề tính trước» (lec04-s03-00 → lec04-s03-08)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 9 trang, cộng những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Ở mạch 2, mỗi người dùng cần một PageRank theo chủ đề riêng. Lưu sẵn cho mọi người thì tốn 8·10¹⁸ byte. Tính lúc người dùng hỏi thì mỗi truy vấn tốn 1,3·10¹² phép toán. Cả hai đều không làm được (lec04-s03-01). Phần này đề xuất cách khác: tính trước một véc-tơ cho mỗi chủ đề lớn (k = 16 chủ đề), rồi trả lời truy vấn có sở thích trộn bằng tổng có trọng số của các véc-tơ đó. Mạch đi theo thứ tự: hỏi «ghép như vậy có đúng PageRank không, tốn bao nhiêu phép toán», chứng minh là đúng khi cùng β và bù nút cụt chia đều, dùng phản ví dụ cho thấy sai khi bù theo v, rồi đến thuật toán, ví dụ, chi phí (31 000 phép toán) và bài tập.

**Chưa rút ra được từ trang chiếu:**
- **lec04-s03-01:** trọng số w được tính thế nào từ «trang vừa xem». Trên trang có w ≥ 0 và tổng bằng 1 hay không: trang chiếu không cho biết.
- **lec04-s03-01:** vì sao lấy đúng 16 chủ đề.

### 2. Các phương pháp và thuật toán

**(a) Ghép véc-tơ chủ đề, TRẢ-LỜI-TRUY-VẤN (lec04-s03-05)**
- *Ý tưởng:* tính trước PageRank cho từng chủ đề. Khi có truy vấn, trộn các véc-tơ đó theo tỷ lệ sở thích của người dùng.
- *Từng bước:*
  - Tính trước, một lần: với mỗi chủ đề, chạy PageRank theo chủ đề của mạch 2. Mọi lần chạy dùng cùng β, bù nút cụt chia đều, và nhảy đều về các trang của chủ đề đó. Cất k véc-tơ vào kho.
  - Mỗi truy vấn: lấy trọng số w từ các trang người dùng vừa xem, lấy các trang ứng viên có chứa từ truy vấn. Điểm của mỗi ứng viên bằng tổng các điểm chủ đề của trang đó, mỗi điểm nhân với trọng số của chủ đề. Xếp ứng viên theo điểm giảm dần.
- *Vì sao giải được vấn đề:* theo mệnh đề ở lec04-s03-02, tổng có trọng số đúng bằng PageRank với phân phối dịch chuyển trộn. Vì vậy kết quả là chính xác, không phải xấp xỉ, và mỗi truy vấn chỉ tốn c(2k−1) phép toán.
- *Khác mạch 2:* lúc hỏi không phải lặp nữa. Chỉ lưu k véc-tơ thay vì một véc-tơ cho mỗi người. Đổi lại, chỉ phục vụ được những v là hỗn hợp của k chủ đề (lec04-s03-07).

**(b) Biến thể «bù nút cụt theo v» (phản ví dụ, lec04-s03-03/04)**
- *Ý tưởng:* phần điểm bị kẹt ở nút cụt không chia đều cho n trang mà chia theo v.
- *Vì sao làm ghép sai:* nơi nhận phần bù thay đổi theo v. Khi đó «phần theo liên kết» không còn giống nhau giữa các chủ đề, nên trung bình (3/10) khác kết quả tính trực tiếp (18/47).

**Chưa rút ra được từ trang chiếu:**
- **lec04-s03-03:** «bù nút cụt theo v» nghĩa là gì. Trang câu hỏi không định nghĩa; công thức βδ(r)/n → βδ(r)vᵢ chỉ xuất hiện ở trang lời giải lec04-s03-04. Vì vậy sinh viên đứng ở lec04-s03-03 không có căn cứ để trả lời.
- **lec04-s03-03:** vì sao lại quan tâm tới biến thể này, tức là ai cài đặt theo cách đó trong thực tế.
- **lec04-s03-04:** vì sao trực tiếp *lớn hơn* trung bình. Hình chỉ vẽ lần chạy riêng {C} (A được 0) và lần chạy trộn («½ sang A»). Hình thiếu lần chạy riêng {A}, nơi người kẹt ở C về hết A. Thấy cả hai cạnh nhau, sinh viên dễ nghĩ «trung bình cũng là ½ về A» mà không hiểu chênh lệch từ đâu ra. Cụm «Phần bù tùy nơi kẹt» cũng tối nghĩa.
- **lec04-s03-02:** vì sao «hai nhóm người lướt» (hình chấm đặc, chấm rỗng) lại cho cùng kết quả với một người lướt có v trộn. Hình chỉ vẽ vế phải. Chú thích cũng không nói mỗi chấm là một người lướt.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Thiếu |
|---|---|---|
| r*_{Σw_q v_q} = Σ w_q r*_{v_q} (s03-02) | Vế trái: chạy PageRank một lần với nơi nhảy đã trộn. Vế phải: chạy riêng từng chủ đề rồi cộng theo tỷ lệ w. Hai cách cho cùng một kết quả. | Trang không nói w ≥ 0 và Σw = 1 được dùng ở bước nào. Thực ra đó là để v là phân phối, nhờ vậy F_v có điểm cố định duy nhất (định lý mạch 2). **Chưa rút ra được (s03-02).** |
| (3) «M̄ chung» (s03-02) | Phần đi theo liên kết giống nhau ở mọi chủ đề. | Trang không nói M̄ gồm (1) theo liên kết và (2) bù nút cụt chia đều của F_v ở mạch 2, tức là không chứa v. Mạch 2 viết F_v ba số hạng, không có M̄. **Chưa rút ra được (s03-02).** |
| F_v(Σw r*) = Σ w(βM̄r* + (1−β)v_q) = Σ w r* (s03-02) | Cho vế phải đi một bước theo luật trộn. Phần liên kết tác động lên từng véc-tơ riêng. Phần nhảy tách theo w. Mỗi ngoặc đúng bằng một bước của chủ đề q, mà véc-tơ chủ đề q không đổi sau một bước, nên tổng cũng không đổi. | Câu «Vế phải là điểm cố định **duy nhất**» đặt sai chỗ chữ «duy nhất». Đúng ra: vế phải *là một* điểm cố định, F_v *chỉ có một*, nên hai vế bằng nhau. |
| Thanh «A: 3/10 = ½·12/35 R[1] + ½·9/35 R[2]» (s03-02) | Điểm của A là nửa điểm khi nhảy về C cộng nửa điểm khi nhảy về B, D. | Số 12/35 (chủ đề {C}) và ký hiệu R[1], R[2] chưa xuất hiện; chúng chỉ có ở s03-05/06. β không ghi. **Chưa rút ra được (s03-02).** |
| βδ(r)/n → βδ(r)vᵢ (s03-04) | Khối điểm kẹt ở nút cụt: hoặc rải đều n trang, hoặc rải về các trang chủ đề theo v. | Rõ, nhưng xuất hiện muộn một trang. |
| Các số 5/9, 1/9, 3/5, 18/47 (s03-03/04) | Là điểm của A trong từng lần chạy. | Sinh viên không tự kiểm được; trang không cho bước nào. Chấp nhận được, nhưng nên thêm một chi tiết kiểm được (xem đề xuất). |
| gᵢ = Σ w_q R[q][i] (s03-05/06) | Điểm ghép = tổng có trọng số của các điểm chủ đề. | Đủ. |
| Hàng A của r = F_v(r) (s03-06) | B có hai liên kết ra nên gửi nửa điểm cho A. C gửi toàn bộ điểm cho A. A không thuộc v nên không nhận phần nhảy. Kết quả 3/10 khớp. | Đủ. Đây là chỗ nối ví dụ với toán tốt nhất của mạch. |
| kK(5n+ℓ), 8kn, c(2k−1) = ck + c(k−1), O(c log c) (s03-07) | k chủ đề nhân K vòng nhân chi phí một vòng (mạch 2). k véc-tơ, mỗi số 8 byte. Mỗi ứng viên k phép nhân và k−1 phép cộng. Sắp xếp c ứng viên. | Đủ. |

**Kết luận phần kể lại:** sinh viên kể được ý đồ, thuật toán và hầu hết các công thức. Các chỗ hổng nằm ở đúng phần quan trọng nhất: *vì sao* ghép đúng (s03-02) và *vì sao* phản ví dụ sai theo chiều «lớn hơn» (s03-03/04). Thêm vào đó, lec04-s03-02 tham chiếu trước tới R[1] và 12/35.

---

## Kiểm trình tự NT-DSFA-14

Mạch 3 là một **cải tiến** của PageRank theo chủ đề (mạch 7 xếp «Ghép véc-tơ» ở hàng cải tiến), nên chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán / ý tưởng | s03-01 | Có. Ba phương án và hai dấu «?» gợi câu hỏi tốt. |
| Tính chất (mệnh đề, chứng minh) | s03-02 | Có, nhưng đứng **sau** ý tưởng. Đây là tính chất của bài toán (r*_v tuyến tính theo v), nên theo vòng đủ phải đứng trước ý tưởng. Lệch nhẹ và chấp nhận được nếu s03-01 được đặt tên là «câu hỏi» thay vì «giải pháp». |
| Phản ví dụ về điều kiện | s03-03, s03-04 | Thêm ngoài vòng rút gọn, và hợp lý. Nhưng điều kiện «bù chia đều» **không có trong phát biểu mệnh đề** (bị giấu trong «M̄ chung»), nên phản ví dụ thành ra vi phạm một giả thiết chưa từng được nêu. |
| Mã giả | s03-05 | **Lệch quy tắc «hàm con có tên, gọi lại»:** khối tính trước là vòng lặp trôi nổi, không có tên hàm và không có đầu vào riêng (G, β, S[1..k], τ, K). Khối đó cũng không lập v[q] từ S_q, trong khi TRUSTRANK ở mạch 4 lại lập v_T. Đầu vào của mã giả thiếu điều kiện w ≥ 0, Σw = 1. |
| Ví dụ chạy tay ngay sau mã giả | s03-06 | Đúng vị trí, g hiện theo lượt bấm. Thiếu hình. Chưa có bước «tính trước» R[1] (R[1] được cho sẵn). |
| Cài đặt | — | Vòng rút gọn không bắt buộc. Tuy vậy phản ví dụ chính là một lỗi cài đặt có thật (xem đề xuất cho s03-03). |
| Độ phức tạp | s03-07 | Có đủ thời gian và bộ nhớ, đóng được dấu «?» của s03-01. Thiếu tốt nhất/xấu nhất cho bước tính trước (mỗi chủ đề từ 1 tới 86 vòng). Không có lượt bấm. |
| Bài tập cuối mạch | s03-08 | Có. **Lộ đáp án Bài tập 04.1** (mạch 2, S = {A}): trang cho sẵn r*_{A} = (3/7, 4/21, 4/21, 4/21). |
| Ứng dụng | — | Đúng quy định: không nhắc lại (đã có Pinterest Pixie ở s01-12). |

Một lệch nữa về **tính liên tục của ví dụ**: s03-02 và s03-06 dùng β = 4/5 trên đồ thị bốn trang, còn s03-03/04 đổi sang β = ½ và bỏ cạnh C → A mà không nêu lý do. Sinh viên không dùng lại được số đã có.

---

## Góp ý theo trang

### lec04-s03-01: Ba phương án
- Điểm mạnh: hình ba cột so sánh tốt; hai dấu «?» được trả lời ở s03-02 và s03-07.
- Sửa:
  1. Thêm một người dùng cụ thể dưới khung «trọng số w»: *«vừa xem 2 trang thể thao, 2 trang động vật → w = (½, ½, 0, …, 0)»*. Vẽ w thành một dải 16 ô, hai ô tô đậm, ghi «w ≥ 0, tổng 1». Như vậy sinh viên biết w là một phân phối ngay từ đầu.
  2. Thêm một dòng nhỏ giải thích vì sao 16: «16 nhóm lớn của một danh mục web».
  3. Đổi tên trang thành câu hỏi: «Lưu gì để trả lời truy vấn trộn chủ đề?». Khi đó s03-02 mới là chỗ ý tưởng được biện minh, khớp trình tự.

### lec04-s03-02: Mệnh đề và chứng minh (quá dày; tách thành hai trang)
**s03-02a, «Hai nhóm người lướt, chung liên kết» (trực giác):**
- Hình hai khung cùng đồ thị bốn trang.
  - *Khung trái, «một người, v trộn»:* mỗi lần nhảy tung đồng xu, ½ về C, ¼ về B, ¼ về D. Ghi v = (0, ¼, ½, ¼).
  - *Khung phải, «hai nhóm, mỗi nhóm một nửa»:* ● nhóm C luôn nhảy về C; ○ nhóm BD nhảy đều về B, D. Chú thích: «mỗi chấm là một người lướt».
- Dòng giữa hai khung, hiện theo lượt bấm:
  1. «Đi theo liên kết: hai nhóm đi như nhau, không ai đổi nhóm».
  2. «Nhảy: cộng hai nhóm lại, ½ về C, ¼ về B, ¼ về D, đúng bằng v».
  3. «Nên tỷ lệ người ở A: ½·(A khi S = {C}) + ½·(A khi S = {B, D})».
- Thanh A giữ nguyên, nhưng ghi rõ nguồn: «S = {C}: 12/35 (chạy PAGERANK-THEO-CHỦ-ĐỀ như mạch 2)», «S = {B, D}: 9/35 (mạch 2)», «v trộn: 3/10 (kiểm ở ví dụ s03-06)». Bỏ ký hiệu R[1], R[2] ở đây, vì chúng chưa được định nghĩa. Ghi β = 4/5.

**s03-02b, Mệnh đề (chứng minh, hiện theo lượt bấm):**
- Phát biểu đủ ba giả thiết, mỗi giả thiết một màu:
  - (i) cùng β;
  - (ii) bù nút cụt chia đều;
  - (iii) w ≥ 0, Σw = 1.
- Bấm 1: «βM̄r := (1) theo liên kết + (2) bù nút cụt chia đều của F_v, **không chứa v**». Tô màu (ii) vào chỗ này.
- Bấm 2: dòng F_v(Σw r*) = … như hiện tại. Tô màu (i) ở thừa số β chung.
- Bấm 3: «Vế phải là **một** điểm cố định của F_v. (iii) cho v là phân phối, nên F_v chỉ có **một** điểm cố định (định lý mạch 2). Vậy hai vế bằng nhau.» Tô màu (iii).
- Lợi ích: sinh viên thấy mỗi giả thiết được dùng ở đâu, và phản ví dụ s03-03 trở thành «phá giả thiết (ii)».

### lec04-s03-03 + lec04-s03-04: Phản ví dụ (gộp thành một trang có lượt bấm)
Ở mạch 1 (s01-09) và mạch 2 (s02-05) đã có cách để câu hỏi và lời giải trên cùng một trang. Gộp hai trang này giải phóng được một trang cho s03-02b.
- **Hiện ngay từ đầu:**
  - Đồ thị bốn trang, cạnh C → A xám, gạch chéo, C viền nét đứt và ghi «nút cụt».
  - Ghi «β = ½ cho số gọn».
  - Định nghĩa hai cách bù đặt cạnh nhau: «chia đều: βδ(r)/n cho mỗi trang» và «theo v: βδ(r)vᵢ, về tập chủ đề».
  - Một dòng nói vì sao cần quan tâm: *«NetworkX mặc định (dangling = None) bù nút cụt theo personalization, tức là theo v»*. Đây là chú ý cài đặt, không phải nhắc lại ứng dụng.
  - Bảng như hiện tại, đổi tiêu đề cột thành «A khi S = {A}», «A khi S = {C}». Ghi chú hàng 1: «có nút cụt nhưng bù đều: vẫn ghép đúng».
- **Bấm 1:** lời giải (b), 18/47 ≈ 0,383.
- **Bấm 2:** ba khung nhỏ thay cho hai khung hiện tại.
  - *Riêng {A}:* C giữ 2/15 điểm; người kẹt ở C về hết A.
  - *Riêng {C}:* C giữ toàn bộ điểm (1); người kẹt ở C quay về C; A được 0.
  - *Trộn:* người kẹt ở C không còn «nhớ nhóm», ½ sang A, ½ về C.
  - Chú thích dùng lại hình hai nhóm của s03-02a: «nhóm C gần như kẹt hết ở C, nay rò một nửa sang A; nhóm A mất ít vì C chỉ giữ 2/15 của nhóm này; nên A tăng».
  - Thanh so sánh 3/10 với 18/47, chênh +0,083 (giữ nguyên).
- **Bấm 3:** «Nơi nhận phần bù đổi theo v, nên mỗi chủ đề có một M̄ riêng; giả thiết (ii) hỏng». Câu này thay cho «Phần bù tùy nơi kẹt». Thêm khung «Điều kiện ghép: cùng β, bù nút cụt chia đều».

### lec04-s03-05: Mã giả
- Đặt tên khối tính trước và cho nó gọi lại hàm của mạch 2, giống cấu trúc TRUSTRANK:
  ```
  TÍNH-TRƯỚC-CHỦ-ĐỀ(G, β, S[1..k], τ, K)
    với q = 1, …, k:
      v[q] ← đều trên S[q]                     ▷ như TRUSTRANK
      R[q] ← PAGERANK-THEO-CHỦ-ĐỀ(G, β, v[q], τ, K)
    trả R
  ```
  (Đây là mã giả, không phải mã cài đặt, nên phù hợp quy tắc.)
- Ghi đủ đầu vào cho hai hàm. Thêm vào đầu vào của TRẢ-LỜI-TRUY-VẤN: «w ≥ 0, Σw = 1; R tính cùng β, bù đều».
- **Ký hiệu trùng:** «C» vừa là tập ứng viên, vừa là trang C. Trên s03-06 cả hai cùng xuất hiện («S₁ = {C}» và «mọi trang là ứng viên C»). Đổi tập ứng viên thành $\mathcal C$, và c = |$\mathcal C$|.

### lec04-s03-06: Ví dụ
- Thêm hình bên phải bảng: bốn cột chồng (A, B, C, D), mỗi cột gồm đoạn đậm ½·R[1] và đoạn nhạt ½·R[2]. Mỗi cột hiện cùng lượt bấm với hàng g tương ứng. Thứ hạng ghi trên đỉnh cột. Khi đó câu «A không đứng đầu ở chủ đề nào, nhưng đứng đầu khi trộn» nhìn là thấy.
- Ghi nguồn R[1]: «chạy PAGERANK-THEO-CHỦ-ĐỀ với S = {C}», để bước tính trước của mã giả có mặt trong ví dụ.
- Thêm một dòng kiểm tổng và nối sang trang chi phí: «Σg = 3/10 + 2·13/60 + 4/15 = 1; ghép tốn c(2k−1) = 4·3 = 12 phép toán».
- Giữ nguyên phần kiểm hàng A; đây là chỗ tốt nhất của mạch.

### lec04-s03-07: Chi phí
- Bấm 1 làm «?» của s03-01 biến thành «31 000», để vòng câu hỏi khép lại có chủ đích.
- Thêm vào bảng: «tính trước: tốt nhất k vòng, xấu nhất 86k vòng; ghép: c(2k−1) trong mọi trường hợp; làm lại khi đồ thị đổi (ngoại tuyến)».
- Minh họa câu «Chỉ ghép được v trộn từ k chủ đề» bằng chính đồ thị bốn trang: với hai chủ đề {C} và {B, D}, chỉ phục vụ được các v dạng (0, (1−w)/2, w, (1−w)/2). Người «chỉ quan tâm A» thì không ghép được. Vẽ một đoạn thẳng nối v_{C} với v_{B,D}, điểm v_{A} nằm ngoài đoạn và có dấu ✗.

### lec04-s03-08: Bài tập
- Không cho sẵn r*_{A}. Thay bằng «dùng kết quả Bài tập 04.1». Để hiện như bây giờ thì lộ đáp án của bài tập mạch 2.
- Thêm yêu cầu «bằng ghép, rồi kiểm một hàng bằng r = F_v(r)», để sinh viên không giải lại bằng phép lặp.
- Thêm câu (b) để kiểm ý quan trọng chưa nói ra: *«S = {A, B, D}: chọn w từ {A} và {B, D}. Vì sao không phải (½, ½)?»* Đáp án là w = (⅓, ⅔), tỷ lệ theo |S_q|.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng gồm mạch 1–7 (không tính mạch 8, «Bài tập trên lớp»): 12 + 11 + 9 + 12 + 8 + 12 + 7 = **71/72 trang**.

| Thay đổi | Số trang |
|---|---|
| Gộp lec04-s03-03 và lec04-s03-04 thành một trang có lượt bấm | −1 |
| Tách lec04-s03-02 thành s03-02a (trực giác) và s03-02b (chứng minh) | +1 |
| **Tổng** | **0, giữ 71/72** |

Các đề xuất còn lại (hình ở s03-06, đoạn thẳng ở s03-07, ký hiệu, mã giả) đều nằm trên trang sẵn có.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
