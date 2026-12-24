# Nhận xét của Claude CLI (thay Codex): mạch 4 "Ước lượng Jaccard: chữ ký MinHash", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 14 trang (lec05-s04-00, lec05-s04-01, lec05-s04-02, lec05-s04-03, lec05-s04-04, lec05-s04-05, lec05-s04-06, lec05-s04-07, lec05-s04-08, lec05-s04-09, lec05-s04-10, lec05-s04-11, lec05-s04-12, lec05-s04-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Ước lượng Jaccard: chữ ký MinHash" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec05-s04-00, lec05-s04-01, lec05-s04-02, lec05-s04-03, lec05-s04-04, lec05-s04-05, lec05-s04-06, lec05-s04-07, lec05-s04-08, lec05-s04-09, lec05-s04-10, lec05-s04-11, lec05-s04-12, lec05-s04-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 4 "Ước lượng Jaccard: chữ ký MinHash" (vòng 3)

Tôi đã đọc 14 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`, rồi tính lại mọi con số trên trang. Không có số nào sai. Các số đã kiểm gồm:
- chữ ký ở s04-06 và 15 phép kiểm tra (3 + 7 + 2 + 3);
- ŝ và SIM của bốn cặp ở s04-07;
- các độ lệch chuẩn 0,33, 0,27, 0,029, 1/32 và 0,47 ở s04-11;
- nC = 8, nRC = 40, nR + nC = 10 + 8 và 1,7·10¹⁰ byte = 2³² × 4 ở s04-12;
- lời giải bài tập 05.3 ở s04-13.

**Tóm tắt.** So với vòng trước, bản này chỉ đổi hai chỗ: dòng bài toán 2 ở s04-01 (có thêm nhãn R = 5, U: a … e) và tiêu đề cột ở s04-08. Mọi đề xuất về cấu trúc và lượt bấm vẫn chưa làm. Đó lại chính là những chỗ khiến sinh viên chưa tự kể lại được.

---

## Kể lại như sinh viên

*(Tôi chỉ dựa vào ảnh và chữ trên lec05-s04-00 … s04-13, cộng với những gì đã học ở mạch 1–3.)*

### 1. Ý đồ của phần này

Mỗi tài liệu đã thành một tập mã. Xếp các tập cạnh nhau thì được ma trận 0/1: hàng là phần tử, cột là tập, dữ liệu lưu theo hàng. Bài toán 2 yêu cầu đọc các hàng (r, K(r)) một lượt và thu mỗi cột về n số (s04-01).

Phần này đi theo trình tự:
- Jaccard bằng tỷ lệ hàng X trong hợp (s04-02).
- Ý tưởng: lấy phần tử đứng đầu theo một thứ tự ngẫu nhiên (s04-03), rồi định nghĩa MinHash và chữ ký (s04-04).
- Mã giả, chạy tay, cài đặt (s04-05 … s04-08).
- Định lý xác suất trùng bằng Jaccard (s04-09, s04-10), sai số theo n (s04-11).
- Chi phí (s04-12), bài tập (s04-13).

Những chỗ tôi chưa kể lại được:
- **Vì sao phải thu cột về n số (so nhanh hơn bao nhiêu, kho lớn cỡ nào): không rút ra được từ trang chiếu (lec05-s04-01).** Theo nhận xét trước, bản cũ có vế "so cặp: n phép thay 10⁵". Bản này đã bỏ vế đó, nên đây là bước lùi. Khung "kho: 2³² hàng" cũng không ghi rằng hàng là mã shingle và cột là tài liệu.
- **Thuật toán của mạch này có giải xong bài toán 2 không: chỉ rút ra được một phần (lec05-s04-01, lec05-s04-12).** Tôi tự đặt cạnh nhau hai câu "đọc hàng một lượt" (s04-01) và "đọc theo π, không theo hàng" (s04-12), rồi đoán rằng thuật toán chưa đạt. Trang không nói thẳng điều này và không nói phần nào sẽ sửa. Vế "nhớ O(nC)" của mô hình cũng không có.

### 2. Các phương pháp

**MINHASH (một hoán vị)**
- *Ý tưởng:* xếp mọi phần tử theo một thứ tự ngẫu nhiên; mỗi tập ghi lại phần tử của nó đứng đầu.
- *Cách chạy:* đi từ đầu dãy, hỏi từng phần tử "có thuộc tập không". Gặp phần tử đầu tiên thuộc tập thì trả phần tử đó. Đi hết dãy mà không gặp thì tập rỗng, trả vô cực.
- *Vì sao giải được:*
  - Hàng Z nằm ngoài hợp nên bị bỏ qua.
  - Phần tử đứng đầu hợp là hàng X thì hai tập ghi cùng một phần tử; là hàng Y thì ghi khác nhau (s04-03).
  - Mỗi phần tử của hợp có cơ hội đứng đầu như nhau, nên xác suất trùng bằng tỷ lệ X (s04-09).
- *Khác cách trước:* thủ tục trộn ở s01-02 so toàn bộ hai tập; ở đây mỗi tập chỉ còn một đại diện.
- **Vì sao mọi phần tử của hợp đứng đầu như nhau: chỉ rút ra được một phần (lec05-s04-09, lec05-s04-10).** Hình có mũi tên "đổi chỗ a, c" và ba nhánh 40 hoán vị. Nhưng trang không nói đổi chỗ là phép ghép một-một giữa hai nhánh, không nói vì sao mỗi nhánh có 40 = 120/3 hoán vị, và không cho một hoán vị cụ thể trước và sau khi đổi. Bước 3 ở s04-10 ("đổi chỗ: … cộng trên giao") chỉ lặp lại kết luận.

**CHỮ-KÝ-HOÁN-VỊ**
- *Ý tưởng:* lặp MINHASH với n hoán vị dùng chung cho mọi tập.
- *Cách chạy:* với mỗi tập và mỗi hoán vị, gọi MINHASH rồi ghi kết quả vào một ô của bảng n × C. Chạy tay ở s04-06: π₁ cho a, c, e, a; π₂ cho d, c, d, d; tổng 15 phép kiểm tra. Nền vàng cho thấy mỗi lời gọi quét tới đâu; S₂ chỉ có một phần tử nên quét dài nhất.
- *Khác MINHASH:* một hoán vị chỉ cho biết trùng hay khác; n hoán vị cho một tỷ lệ (s04-04).
- **Khi nào rơi vào trường hợp tốt nhất nC, và trung bình tốn bao nhiêu: không rút ra được từ trang chiếu (lec05-s04-12).** Vì vậy nhãn "tập nhỏ: quét dài" ở s04-06 chưa thành quy luật.
- **Vì sao "đọc theo π" là vấn đề: chỉ rút ra được một phần (lec05-s04-05, lec05-s04-12).** Mã giả không cho thấy mỗi lời gọi cần cả cột S_c để trả lời "u ∈ S".

**ƯỚC-LƯỢNG-JACCARD**
- *Cách chạy:* đặt hai chữ ký cạnh nhau, đếm số vị trí trùng, rồi chia cho n.
- *Vì sao đúng:* mỗi vị trí trùng với xác suất bằng Jaccard. Lấy trung bình n vị trí độc lập thì kết quả dao động quanh Jaccard. Gấp bốn n thì sai số giảm một nửa (s04-11).
- *Chạy tay:* với n = 2, ŝ chỉ nhận 0, 1/2, 1, nên cặp S₁, S₄ ra 1 thay vì 2/3 (s04-07).
- **"(a, b), (b, a) cho ŝ = 0" là kết quả đúng hay lỗi cần tránh: không rút ra được từ trang chiếu (lec05-s04-08).**
- **Chi phí so một cặp: không có trên trang (lec05-s04-12).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Đủ trên trang? |
|---|---|---|
| M(r,c) = 1 khi r ∈ S_c; K(r) (s04-01) | Ô bằng 1 khi phần tử r thuộc tập c. K(r) là danh sách các tập chứa r. R là số hàng, U là tập phần tử. | Đủ. Nhãn R, U mới thêm giúp đọc "\|U\| = R" ở s04-05. |
| SIM = x/(x+y) (s04-02) | x đếm hàng X, nơi cả hai cột bằng 1 (giao). y đếm hàng Y, nơi đúng một cột bằng 1. x + y là cỡ hợp; Z bị bỏ. | Đủ; màu cam và xanh khớp với nhãn X, Y trên hình. |
| h_π(S) = argmin rank, h(∅) = +∞ (s04-04) | rank là vị trí trong dãy π; argmin chọn phần tử của S đứng trước nhất. | Đủ. Hơi lạ khi h trả về một phần tử, còn tập rỗng lại nhận "số" +∞. |
| σ(S), ŝ = (1/n)Σ1[⋯] (s04-04) | σ là dãy n phần tử đứng đầu. Chỉ báo bằng 1 khi tọa độ i trùng. Tổng đếm số tọa độ trùng, chia n ra tỷ lệ. | Đủ. |
| Pr[h_π(S) = h_π(T)] = SIM (s04-09) | Khi π đều và hợp khác rỗng, khả năng hai MinHash trùng bằng Jaccard; ví dụ 80/120 = 2/3. | **Một phần.** Kết luận thì đủ; bước "đổi chỗ, các nhánh bằng nhau" chưa đủ (s04-09, s04-10). |
| E = s; Var = s(1−s)/n ≤ 1/(4n); độ lệch chuẩn ≤ 1/(2√n) (s04-11) | s(1−s) là độ dao động của một tọa độ, lớn nhất 1/4. Chia n vì các hoán vị độc lập. Lấy căn thì ra độ lệch chuẩn; đồ thị có các điểm 0,33, 0,27, 0,029. | **Một phần.** Trang không có câu "ŝ là trung bình của n chỉ báo độc lập, nên phương sai chia n"; nhãn "(2) hoán vị độc lập" chưa giải thích phép chia. Trang cũng không chỉ cách chọn n từ sai số mong muốn, dù s06-06 sẽ hỏi đúng câu này. |
| nC, nRC, nR + nC (s04-12) | Số phép kiểm tra khi lập chữ ký; bộ nhớ cho n hoán vị cộng bảng chữ ký. | **Một phần.** Chỉ cột xấu nhất có điều kiện; cột tốt nhất không có, trung bình vắng hẳn; hai số hạng của nR + nC không được gọi tên. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Đã làm? | Mức độ |
|---|---|---|---|
| Ghi lên khung kho "hàng = mã shingle, cột = tài liệu" | s04-01 | Không | Khung vẫn chỉ ghi "2³² hàng". |
| Mở rộng dòng bài toán 2 thành mô hình "đầu vào theo hàng, một lượt, nhớ O(nC)" | s04-01 | Một phần | Đã có "đọc hàng (r, K(r)) một lượt", gắn với mũi tên "lưu theo hàng": tốt. Thiếu "nhớ O(nC)". **Bước lùi:** vế "so cặp: n phép thay 10⁵" bị bỏ, nên sinh viên mất lý do cần chữ ký. |
| Đổi "n số" thành "n phần tử (mã)" | s04-01 | Không | Chữ ký ở s04-06 là chữ cái, trong khi s04-01 hứa "số". |
| *(tự thêm)* nhãn R = 5 hàng, U: a … e | s04-01 | Có | Tốt; s04-05 dùng được ngay. |
| Hình ý tưởng hiện theo lượt bấm; bỏ khung phải | s04-03 | Không | Hình vẫn tĩnh; khung "S₁, S₄ cùng a" vẫn lặp hàng nhãn bên dưới. |
| Chuyển bất biến sang phần đánh giá; ghi chú "+∞: S rỗng" | s04-05 | Không | — |
| Không lộ đáp án; thêm cột ŝ − SIM; trỏ tới điểm "chạy tay" ở s04-11 | s04-07 | Không | Ngay lượt bấm 1, khung đậm "cả hai, 1" đã lộ đáp án (C). |
| Đổi tiêu đề cột thành "Cách làm" | s04-08 | Có | Đạt. |
| Viết lại dòng "đếm trùng" và dòng "tập rỗng" | s04-08 | Không | Vẫn không rõ 0 là đúng hay sai; dòng tập rỗng vẫn không nói SIM không xác định. |
| Gộp s04-09 với s04-10, hình hiện theo lượt bấm | s04-09, s04-10 | Không | Vẫn hai trang; s04-10 chỉ có chữ, trống hơn nửa trang. |
| Câu "tung đồng xu" và cách chọn n | s04-11 | Không | Dòng trái "s = 2/3, n = 256: 0,029" vẫn lặp nhãn trên đồ thị. |
| Đổi s04-12 thành trang đánh giá đầy đủ | s04-12 | Không | Giữ nguyên bản trước; trống gần nửa trang. |
| Nêu rõ cặp ở câu 2; lời giải hiện theo lượt bấm; thay số ở câu 3 | s04-13 | Một phần nhỏ | Câu 3 có ghi công thức "Var = s(1−s)/n" nhưng chưa thay s = 1/4, n = 3. Hai ý còn lại chưa làm. |

**Tổng kết:** khoảng 2,5 trên 13 ý. Vòng này hầu như chỉ sửa chữ ở s04-01 và s04-08, và còn có một bước lùi ở s04-01. Cả bốn chỗ "không rút ra được" mà vòng trước đã chỉ vẫn còn nguyên: s04-09/10, s04-12, s04-08, s04-11.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ | s04-01 (nhắc s01-09) | Có ma trận ví dụ. **Lệch:** dòng bài toán 2 thiếu lý do (chi phí so cặp) và vế bộ nhớ của mô hình. |
| Ứng dụng | s01-08, s01-11 | Đúng quy tắc: chỉ nêu một lần ở mạch 1; mạch 4 không lặp. |
| Tính chất của bài toán | s04-02 | Đúng chỗ, có trực giác. |
| Ý tưởng | s04-03 | Đúng chỗ. **Lệch:** hình không hiện dần theo lượt bấm. |
| Định nghĩa | s04-04 | Chấp nhận được (nằm giữa ý tưởng và mã giả). |
| Mã giả | s04-05 | Hàm con có tên MINHASH và được gọi lại: đạt. **Lệch:** bất biến nằm ở trang mã giả thay vì phần đánh giá. |
| Chạy tay ngay sau mã giả | s04-06, s04-07 | s04-06 tốt, hiện dần qua 5 lượt bấm. **Lệch:** s04-07 lộ lời giải ở lượt 1. |
| Cài đặt | s04-08 | Đúng chỗ, không có đoạn mã. Hai dòng còn mơ hồ. |
| Đánh giá: tính đúng | s04-09, s04-10 | Đặt định lý ở đây hợp lý với thuật toán ngẫu nhiên. **Lệch:** hình tĩnh; s04-10 chỉ có chữ và lặp ý; bất biến của MINHASH không có ở phần đánh giá. |
| Đánh giá: sai số | s04-11 | Tốt về hình. Thiếu lý do của phép chia n và cách chọn n. |
| Đánh giá: thời gian, bộ nhớ | s04-12 | **Lệch:** thiếu cột trung bình; thiếu điều kiện của trường hợp tốt nhất; thiếu chi phí một lời gọi MINHASH; thiếu dòng độ phức tạp của ƯỚC-LƯỢNG-JACCARD (thuật toán phụ, vòng rút gọn bắt buộc). |
| Cải tiến | mạch 5 | Để ở mạch riêng là chấp nhận được. **Lệch nhẹ:** mạch 4 không chốt giới hạn của mình để dẫn sang mạch 5, chỉ có một câu ngầm ở s04-12. |
| Bài tập cuối mạch | s04-13 | Đáp số đúng. **Lệch:** lời giải hiện cùng lúc với câu hỏi; câu 2 không nói phải tính những cặp nào. |

---

## Vấn đề và đề xuất theo trang

Thứ tự ưu tiên, xếp theo các chỗ "không rút ra được": **s04-09/10 → s04-12 → s04-01 → s04-07 → s04-08 → s04-11**, rồi đến s04-03, s04-05, s04-13.

### lec05-s04-09 + lec05-s04-10: gộp thành "Định lý và ý tưởng chứng minh" (−1 trang)

Giữ phát biểu định lý và các chú thích (1), (2). Hình hiện theo lượt bấm và dùng **một hoán vị cụ thể**, để sinh viên thấy phép đổi chỗ thay vì chỉ đọc về nó:
- **Bấm 1:** hộp "hợp {a, c, d}". b và e màu xám, kèm chú thích "ngoài hợp: không đổi phần tử đầu hợp".
- **Bấm 2:** dải π = (b, a, e, d, c). Phần tử đầu hợp là a (cam, X). S₁ nhận a, S₄ nhận a: **trùng**.
- **Bấm 3:** đổi chỗ a ↔ c, được π' = (b, c, e, d, a). Phần tử đầu hợp là c (xanh, Y). S₁ nhận d, S₄ nhận c: **khác**. Vị trí của b, e, d không đổi.
- **Bấm 4:** ba nhánh như hình hiện tại, mũi tên hai chiều a ↔ c, kèm chú thích: "đổi chỗ ghép mỗi hoán vị a đứng đầu với đúng một hoán vị c đứng đầu; đổi lần nữa thì về chỗ cũ (song ánh). Hai nhánh bằng nhau; tương tự d ↔ c, nên mỗi nhánh 120/3 = 40." Dùng đúng chữ "song ánh" như bài tập s07-04 để hai chỗ thống nhất.
- **Bấm 5:** "trùng = 2 nhánh X = 80/120 = 2/3 = x/(x+y). Tổng quát: x + y nhánh bằng nhau, x nhánh trùng."

Chân trang: "Cần π đều: π = (a, …, e) cố định thì S₁, S₃ luôn khác. Cần hợp khác rỗng." Bỏ vế "hai tập rỗng trùng" vì s04-08 đã nói. Trang s04-10 bị bỏ.

### lec05-s04-12: đổi thành "Đánh giá: CHỮ-KÝ-HOÁN-VỊ" (không thêm trang; dùng nửa trang đang trống)

**Dòng tính đúng**, chuyển từ s04-05 sang và viết ba vế theo đúng khuôn s05-06 để hai mạch đối xứng:
- Khởi tạo: chưa duyệt phần tử nào.
- Duy trì: chỉ đi tiếp khi π[j] ∉ S.
- Kết thúc: trả π[j], phần tử đầu của S; đi hết dãy thì S = ∅, trả +∞.

**Bảng chi phí, mỗi ô ghi kèm điều kiện:**

| Việc | Tốt nhất | Trung bình (π đều) | Chạy tay | Xấu nhất |
|---|---|---|---|---|
| một lời gọi MINHASH(S, π) | 1, khi π[1] ∈ S | (R+1)/(\|S\|+1) | S₂, π₁: 4 (trung bình 3) | R, khi S rỗng hoặc phần tử duy nhất đứng cuối |
| lập chữ ký | nC = 8 | 2·(2 + 3 + 1,5 + 1,5) = 16 | 15 | nRC = 40 |
| ƯỚC-LƯỢNG-JACCARD, một cặp | n | n | 2 | n |
| bộ nhớ: n hoán vị + chữ ký | nR + nC | nR + nC | 10 + 8 | nR + nC |

Thêm một câu cho cột trung bình: "|S| phần tử chia dãy π thành |S| + 1 đoạn dài như nhau theo kỳ vọng, nên tập nhỏ thì quét dài." Câu này biến nhãn ở s04-06 thành quy luật.

**Số liệu của kho**, viết thành hai dòng:
- R = 2³², |S| ≤ 49 992: mỗi lời gọi trung bình ≈ 8,6·10⁴ phép kiểm tra. Với n = 256 và C = 10⁶, tổng ≈ 2,2·10¹³.
- Một hoán vị = 2³² mã × 4 byte = 1,7·10¹⁰ byte; 256 hoán vị = 4,4·10¹² byte, khớp với bảng s05-14.

**Câu kết in đậm:** "MINHASH hỏi 'u ∈ S_c?' theo thứ tự π, nên cần cả cột S_c. Điều này trái với 'đọc hàng (r, K(r)) một lượt, nhớ O(nC)' ở s04-01. Mạch 5 thay hoán vị bằng hàm băm và quét theo hàng."

### lec05-s04-01: khôi phục lý do và hoàn thiện mô hình (không thêm trang)
- Đổi dòng dưới hình thành: "Bài toán 2 (s01-09): đọc hàng (r, K(r)) một lượt, nhớ O(nC); mỗi cột thành n mã; so một cặp: n phép thay vì tới 10⁵." Như vậy lấy lại được vế "vì sao" và có chỗ để s04-12 quay về.
- Ghi lên khung kho: "hàng = mã shingle (B = 2³², mạch 3) · cột = tài liệu (C = 10⁶) · mỗi cột ≤ 49 992 ô 1".

### lec05-s04-07: không lộ đáp án (không thêm trang)
- Lượt bấm 1–3 hiện các dòng S₁,S₃; S₃,S₄; S₂,S₄. Sinh viên thấy ŝ lệch SIM theo cả hai chiều (+1/4, +3/10, −1/3) trước khi trả lời.
- Lượt 4 hiện dòng S₁,S₄ với ô ŝ để "?". Lượt 5 điền 1, đóng khung đậm, cùng lời giải.
- Lời giải thêm một vế: "độ lệch chuẩn ở n = 2 là 0,33: điểm 'chạy tay' ở s04-11".

### lec05-s04-08: sửa hai dòng (không thêm trang)
- Đếm trùng: "σ(S) = (a, b), σ(T) = (b, a): so cùng tọa độ i cho ŝ = 0 (đúng); so như hai tập cho 1 (**sai**)".
- Tập rỗng: "+∞ = +∞ nên ŝ = 1, **dù SIM không xác định**; xử lý ở mạch 6 (BỎ-VÔ-CỰC)".

### lec05-s04-11: thay dòng lặp bằng hai câu giải thích (không thêm trang)

Thay dòng "s = 2/3, n = 256: 0,029", vốn lặp nhãn đồ thị, bằng:
- "ŝ là trung bình của n chỉ báo độc lập (s04-04); mỗi chỉ báo có phương sai s(1−s) (s01-02); lấy trung bình n chỉ báo độc lập thì phương sai chia n."
- "Chọn n: muốn độ lệch chuẩn ≤ ε thì lấy n ≥ 1/(4ε²). ε = 1/32 cho n = 256; ε = 0,01 cho n = 2 500." Câu sau chuẩn bị cho câu hỏi ở s06-06.

Giữ nguyên đồ thị: nó nối được chạy tay, bài tập và kho trên cùng một đường.

### lec05-s04-03: hình ý tưởng hiện dần (không thêm trang)
- Bấm 1: dải hạng 1–5 với b, e, a, d, c.
- Bấm 2: bốn dải chấm S₁ … S₄, ghi "mỗi dải là một cột của s04-01, hàng đã xếp lại theo thứ tự".
- Bấm 3: khoanh chấm đầu mỗi dải; cột phải hiện a, c, b, a.
- Bấm 4: hàng nhãn Z Z X X Y của cặp S₁, S₄; b, e mờ đi; a sáng lên với nhãn "đầu hợp là X: trùng".
- Bấm 5: cặp S₃, S₄, nhãn Y ở b: "đầu hợp là Y: khác".

Bỏ khung phải "S₁, S₄ cùng a", vì lượt bấm 4 đã nói điều đó.

### lec05-s04-05: mã giả (không thêm trang)
Sau khi chuyển bất biến sang s04-12, dùng chỗ trống cho hai chú thích ▷:
- cạnh `trả +∞`: "S rỗng";
- cạnh `nếu u ∈ S`: "cần cả cột S_c".

Chú thích thứ hai chuẩn bị cho câu kết ở s04-12.

### lec05-s04-13: bài tập (không thêm trang)
- Câu 2 nêu rõ: "ŝ của S₁S₄, S₂S₄, S₁S₃ với n = 3".
- Lời giải hiện dần: câu 1 ở lượt bấm 1, ba dòng bảng ở lượt 2–4, câu 3 ở lượt 5.
- Câu 3 thay số: "Var = (1/4 · 3/4)/3 = 1/16, độ lệch chuẩn 1/4; nhỏ hơn 0,27 của S₁, S₄ ở s04-11 vì s(1−s) nhỏ hơn."

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng gồm mạch 1–6: 11 + 11 + 11 + 14 + 16 + 9 = **72 trang, đúng trần**.
- Gộp **s04-09 + s04-10**: **−1 trang** (bỏ s04-10).
- Mọi đề xuất khác nằm trên trang có sẵn: s04-01, 03, 05, 07, 08, 11, 12, 13. Phần thêm ở s04-12 dùng nửa trang đang trống; phần thêm ở s04-05 dùng chỗ bất biến để lại.
- Không thêm trang nào. Mạch 4 còn 13 trang; cả phần giảng còn **71/72**.

---

## Chấm điểm

Mục Kể lại vẫn hở ở bốn chỗ, giống vòng trước:
- vì sao cần chữ ký và phần này dẫn tới đâu (s04-01, s04-12);
- phép đổi chỗ trong chứng minh (s04-09, s04-10);
- phép chia n và cách chọn n (s04-11);
- trường hợp tốt nhất và trung bình của chi phí (s04-12).

Vì vậy ba tiêu chí có điều kiện vẫn dưới 9. Phần được (s04-01 nêu "đọc hàng một lượt", nhãn R và U) bù vừa đủ phần mất (bỏ "n phép thay 10⁵"), nên điểm giữ nguyên như vòng trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
