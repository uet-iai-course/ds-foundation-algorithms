# Nhận xét của Claude CLI (thay Codex): mạch 8 "Bài tập trên lớp", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec04-s08-00, lec04-s08-01, lec04-s08-02, lec04-s08-03, lec04-s08-04, lec04-s08-05, lec04-s08-06, lec04-s08-07, lec04-s08-08, lec04-s08-09, lec04-s08-10, lec04-s08-11).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 8) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/8

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s08-00, lec04-s08-01, lec04-s08-02, lec04-s08-03, lec04-s08-04, lec04-s08-05, lec04-s08-06, lec04-s08-07, lec04-s08-08, lec04-s08-09, lec04-s08-10, lec04-s08-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s08-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 8 «Bài tập trên lớp» (lec04-s08-00 … lec04-s08-11)

## Kể lại như sinh viên

*(Tôi là sinh viên lần đầu học phần này, đã học mạch 1–7 và chỉ đọc mặt trang.)*

### 1. Ý đồ của phần này

Phần này gồm bốn bài tập. Ba bài đầu đổi cách các trang hỗ trợ trong cụm thao túng trỏ ra ngoài: chỉ trỏ tới chính nó, trỏ tới chính nó và về trang đích, không có liên kết ra. Với mỗi cách, em xem hệ số của x (điểm từ ngoài vào trang đích) còn bao nhiêu so với 1/(1−β²) của dạng đơn giản ở mạch 4. Bài cuối chạy HITS trên một chuỗi có khuyên ở trang 1 để xem HITS dồn điểm về đâu. Phần này đi từ cụm thao túng (mạch 4) sang HITS (mạch 6) và kết thúc bằng hai bảng so sánh (lec04-s08-08, lec04-s08-11).

*Vì sao* cần biết các biến thể của cụm (ai được lợi khi biết điều này: người dựng cụm hay người phòng thủ) thì **không rút ra được từ trang chiếu (lec04-s08-00)**. Câu trả lời gọn cho câu hỏi đầu mạch «cách trỏ ra đổi hệ số khuếch đại ra sao» cũng **không có trên trang nào**. Em chỉ tự suy ra được từ bảng ở lec04-s08-08.

### 2. Từng phương pháp

Phần này không có thuật toán mới. Cách làm chung là viết phương trình điểm cố định cho trang đích y và cho một trang hỗ trợ đại diện p (các trang hỗ trợ có điểm bằng nhau), rồi giải hệ hai ẩn.

**Bài 04.6, chỉ khuyên (lec04-s08-01, -02)**
- *Ý tưởng:* trang hỗ trợ giữ hết điểm của mình, không trả gì về đích.
- *Các bước:* trang đích chỉ nhận x từ ngoài và phần dịch chuyển b. Mỗi trang hỗ trợ nhận một phần m của điểm trang đích, nhận lại điểm của chính nó qua khuyên, cộng thêm b. Giải ra thì điểm trang đích bằng đúng x + b.
- *Vì sao giải được câu hỏi:* không có đường quay về nên không có vòng khuếch đại, hệ số bằng 1.
- *Khác dạng đơn giản:* mất cạnh từ trang hỗ trợ về đích (hình có mũi tên gạch chéo).
- **Không rút ra được từ trang chiếu (lec04-s08-02):** điểm «biến đi đâu». Thực ra điểm dồn cả vào trang hỗ trợ (p chia cho 1−β), nhưng trang không nói ra điều đó.

**Bài 04.7, khuyên và về đích (lec04-s08-03 … -05)**
- *Ý tưởng:* mỗi trang hỗ trợ trả một nửa về đích, giữ một nửa qua khuyên.
- *Các bước:* viết hai phương trình, rút phần «các trang hỗ trợ trả về đích» theo y từ phương trình đầu, thế vào phương trình sau rồi đưa về ba số hạng như dạng đơn giản.
- *Kết quả:* hệ số của x là 2,69, nằm giữa 1 và 3,60.
- **Không rút ra được từ trang chiếu (lec04-s08-04):** vì sao trả về một nửa lại cho đúng 2,69. Trang chỉ có phép biến đổi đại số, không có lời giải thích «mỗi vòng y lấy lại bao nhiêu». Em cũng không đọc được nghĩa của β²/(2−β) trong bước trung gian.

**Bài 04.8, không liên kết ra (lec04-s08-06 … -08)**
- *Ý tưởng:* trang hỗ trợ là nút cụt, điểm của chúng được chia đều cho cả n trang, nên đích chỉ nhận lại 1/n phần.
- *Các bước:* tổng nút cụt δ = mp. Mỗi trang, kể cả đích và các trang hỗ trợ, nhận βmp/n. Khử p, chứng minh mẫu số dương, chặn hệ số rồi cho n → ∞.
- *Vì sao:* với Web lớn, phần quay về gần 0 nên y ≈ x.
- **Không rút ra được từ trang chiếu (lec04-s08-07):** số hạng βmp/n trong phương trình của p. Hình chỉ vẽ mũi tên từ ô «n trang» về trang đích, không có mũi tên quay lại các trang hỗ trợ. Ô «n trang» lại vẽ tách khỏi cụm, như thể y và p không thuộc n trang.
- **Không rút ra được từ trang chiếu (lec04-s08-08):** bước nào dùng m ≤ n−1 để có cận 1 + β²/((1−β)(n+β)).

**Bài 04.9, HITS trên chuỗi có khuyên (lec04-s08-09 … -11)**
- *Ý tưởng:* trang 1 có 2 đích, mọi trang khác có tối đa 1 đích và không hai trang nào chung đích. Vì vậy LL^T là ma trận chéo và lặp lũy thừa nhân điểm trung tâm của trang 1 lên gấp đôi mỗi vòng.
- *Các bước:* LL^T = diag(2, 1, …, 1, 0). Điểm trung tâm sau t vòng tỉ lệ với (2^t, 1, …, 1, 0). Chia cho số lớn nhất thì các trang giữa còn 2^−t. Điểm uy tín của trang 1 và trang 2 bằng 1, các trang sau còn 2^−(t−1). Giới hạn dồn hết về trang 1 (trung tâm) và hai đích của nó (uy tín).
- *Khác ví dụ năm trang ở mạch 6:* có công thức đóng theo t, nên thấy rõ tốc độ 2^−t = (λ₂/λ₁)^t.
- **Không rút ra được từ trang chiếu (lec04-s08-10):** cách tính a^t. Trang ghi thẳng kết quả, không nói «trang 1 nhận từ chính nó, trang j nhận h của trang j−1».
- «Bổ đề 04.27», «Định lý 04.28» **không tìm thấy trên mặt trang mạch 6**. Ở lec04-s06-08 nó tên là «Bất biến», ở lec04-s06-09 là «Định lý» không đánh số.
- Bài học chung (HITS dồn hết về đâu, vì sao trang có liên kết vẫn về 0) chỉ có ở mức «trang giữa dương ở mọi vòng, về 0 ở giới hạn» (lec04-s08-11). Em không kể lại được *quy luật* nào áp dụng cho đồ thị khác.

### 3. Từng công thức chính

| Công thức | Kể lại từ mặt trang | Chỗ thiếu |
|---|---|---|
| p = βy/m + βp + b; y = x + b (lec04-s08-02) | Nhãn cạnh trên hình khớp từng số hạng: βy/m là phần đích gửi sang, βp là phần khuyên giữ lại, b là dịch chuyển. Đích chỉ có x và b. | Mẫu 1−β trong nghiệm của p (điểm bị giữ, cộng dồn mãi) **không rút ra được (lec04-s08-02)**. |
| Dạng đơn giản có ba số hạng (1) (2) (3) (lec04-s08-03) | Có chú thích (1) từ ngoài, (2) vào hỗ trợ, (3) vào đích. | Không có. |
| p = βy/m + βp/2 + b; y = x + βmp/2 + b (lec04-s08-04) | Nhãn βp/2 trên khuyên và trên cạnh về đích khớp phương trình. | Không có. |
| βmp/2 = β²/(2−β)·y + … (lec04-s08-04) | Đọc được là phép thế. | Nghĩa của β²/(2−β) («phần điểm của y quay về y») **không rút ra được (lec04-s08-04)**. |
| y theo ba số hạng (1)(2)(3) (lec04-s08-04) | Có ngoặc (1)(2)(3). | Chú thích chữ cho ngoặc nằm ở trang trước, trang này không có. |
| Phương trình nút cụt với βmp/n (lec04-s08-07) | Phần của y khớp hình («chỉ phần 1/n»). | Phần của p **không có trên hình (lec04-s08-07)**. |
| (n−βm)/(n−βm−β²) và cận (lec04-s08-08) | Đọc được «1 + phần nhỏ, tiến về 1». | Bước dùng m ≤ n−1 không chỉ ra. |
| LL^T = diag(2, 1, …, 1, 0) (lec04-s08-10) | Phần tử (i,k) đếm đích chung. Nhãn «2 đích, 1 đích, 0 đích» dưới hình lec04-s08-09 chính là đường chéo. | Hai trang không nói ra mối nối này. |
| h^t, a^t (lec04-s08-10) | h^t đọc được từ (LL^T)^t·1 rồi chia max. | a^t **không rút ra được (lec04-s08-10)**. |
| λ₁, λ₂, (λ₂/λ₁)^t (lec04-s08-11) | Ma trận chéo nên trị riêng là phần tử chéo; tốc độ 2^−t. | «Trị riêng = phần tử chéo» chỉ ngầm hiểu. |

---

## Những chỗ cần sửa trước hết (từ mục Kể lại)

1. **Thiếu một trực giác chung cho ba cụm** (lec04-s08-02, -04, -07, -08). Có thể nói cả ba bằng một đại lượng: *hệ số = 1/(1−q)*, với *q = phần điểm y gửi đi rồi quay về y*. Ở mạch 4 (lec04-s04-02) sinh viên đã thấy x + β²x + β⁴x + …, tức q = β². Bảng q:

   | Cụm | q | Hệ số = 1/(1−q) |
   |---|---|---|
   | Dạng đơn giản | β² | 1/(1−β²) |
   | Khuyên và về đích | β·(β/2)/(1−β/2) = β²/(2−β) | (2−β)/((1−β)(2+β)) |
   | Không liên kết ra | β²/(n−βm) | (n−βm)/(n−βm−β²) |
   | Chỉ khuyên | 0 | 1 |

   Tôi đã kiểm cả bốn hệ số; chúng khớp đúng công thức trên trang.
2. **Không trang nào trả lời câu hỏi của lec04-s08-00** cho phần cụm thao túng.
3. **Điểm không mất mà dồn sang trang hỗ trợ** (lec04-s08-02). Trang không nói ra, nên sinh viên dễ nghĩ «chỉ khuyên» là vô hại.
4. **Hình nút cụt thiếu mũi tên quay về các trang hỗ trợ**, và ô «n trang» đặt sai chỗ (lec04-s08-07).
5. **Không có bước tính a^t, không có chạy tay HITS bằng số** (lec04-s08-10).
6. **Viện dẫn «Bổ đề 04.27», «Định lý 04.28» không tìm được trên trang mạch 6** (lec04-s08-10, -11).

## Kiểm tra số liệu

Tôi đã tính lại mọi phương trình và số trên 12 trang; tất cả đều đúng:
- 400/111 ≈ 3,60 và 460/171 ≈ 2,69.
- 17/37 ≈ 0,46 và 17/57 ≈ 0,30.
- Đẳng thức 2−β−β² = (1−β)(2+β).
- Bất đẳng thức mẫu số dương và cận ở lec04-s08-08 (dùng đúng m ≤ n−1).
- 7,2·10⁻¹⁰.
- LL^T, h^t, a^t (công thức a^t đúng với mọi t ≥ 1, kể cả t = 1 vì h⁰ = **1**).
- Bảng n = 1, 2, ≥3 ở lec04-s08-11.

Chỉ có một điểm lệch quy ước: cả bài dùng **β = 4/5** (lec04-s01-02; mạch 4 có hệ số 25/9 và Y = 0,310), còn mạch 8 đổi sang **β = 0,85** mà không nói vì sao. Sinh viên vì thế không đặt được 3,60 cạnh 25/9 ≈ 2,78 đã học.

## Đối chiếu trình tự NT-DSFA-14

| Chỗ lệch | Trang | Ghi chú |
|---|---|---|
| Bài tập tách khỏi mạch nội dung | toàn mạch | Quy tắc là «bài tập cuối mạch». Bài 04.6–04.8 thuộc nội dung mạch 4 (cụm thao túng), bài 04.9 thuộc mạch 6 (HITS), nhưng cả bốn đặt sau Tổng kết (mạch 7), cách nội dung 2–4 mạch. Nếu giữ mạch riêng thì mỗi bài phải *nhắc lại* đủ. lec04-s08-03 và lec04-s08-10 có nhắc, nhưng **lec04-s08-01, bài đầu tiên so với 1/(1−β²), lại không nhắc dạng đơn giản**. |
| Số liệu và hình không hiện dần theo lượt bấm | toàn mạch | Cả 12 trang không có ⟨bấm⟩ nào. Lời giải (a)(b)(c) và các bảng hiện cùng một lúc, nên trang lời giải lộ đáp án trước khi sinh viên làm. |
| Thiếu bước «kết» của phần cụm thao túng | lec04-s08-08 | Phần HITS có «Kết luận» (lec04-s08-11), phần cụm thao túng thì không. |
| Thiếu ví dụ chạy tay bằng số | lec04-s08-10 | Bài 04.9 hỏi «tính h^t, a^t theo t». Trang chỉ cho công thức đóng, không có bảng vài vòng như lec04-s06-05/-06 đã làm. |
| Ứng dụng | — | **Đúng quy tắc**: không nêu lại ứng dụng (đã nêu ở lec04-s01-12). |
| Cài đặt không có mã | — | Đúng quy tắc. |
| Thuật toán chính và phụ | — | Không áp dụng (mạch bài tập, không có thuật toán mới). |

## Góp ý theo trang

**lec04-s08-00**
- Giữ câu hỏi. Thay dòng từ khóa bằng 4 hình nhỏ cùng cỡ (sơ đồ y với 2 trang p) cho bốn cụm. Dưới mỗi hình ghi một chữ: «trả hết», «trả nửa», «rải đều», «giữ lại». Hình thứ tư là chuỗi 1→2→3 có khuyên.
- Thêm một dòng «vì sao»: *Kẻ dựng cụm chọn cách nối; muốn biết cách nối nào thổi điểm mạnh nhất, và TrustRank có chặn được không.*

**lec04-s08-01 và -02 (gộp thành một trang có lượt bấm)**
- Trang câu hỏi: thêm khung «Nhắc lại» gồm hình thu nhỏ cụm đơn giản của lec04-s04-01 và dòng y = x/(1−β²) + … Hiện khung này chỉ có ở lec04-s08-03.
- Sau khi gộp, các lượt bấm là:
  1. Nhãn βy/m, βp, b hiện trên cạnh; mũi tên về đích gạch chéo.
  2. Phương trình (a).
  3. Nghiệm (b), tô màu mẫu 1−β, chú thích «p giữ lại và cộng dồn: trang hỗ trợ thành bẫy».
  4. (c) cùng dòng «q = 0: không phần nào quay về y».
- Thêm một dòng số trên đồ thị bảy trang (β = 4/5): **Y = 0,066, mỗi P = 0,275**. Phần lớn điểm của cụm nằm ở trang hỗ trợ, cao hơn cả A (0,103).

**lec04-s08-03**
- Hình: các cung y→p và p→y gần như chồng lên nhau, khó thấy chiều. Nên vẽ y→p thẳng màu xanh đậm; p→y cong ra phía dưới, màu xanh lục, chỉ ghi nhãn ở một cặp.

**lec04-s08-04**
- Thêm chú thích chữ cho ngoặc (1)(2)(3), như lec04-s08-03.
- Thay việc chỉ ghi «Trực quan» bằng lời giải thích q, đặt ngay dưới phương trình βmp/2 = …:
  > Từ y, β phần sang các p. Ở mỗi p, mỗi vòng β/2 về y, β/2 quay lại p rồi chia tiếp, nên tổng phần về y là (β/2)(1 + β/2 + (β/2)² + …) = β/(2−β). Vậy **q = β·β/(2−β)** (≈ 0,53 với β = 4/5; dạng đơn giản là β² = 0,64).
- Thêm hình phụ: một «vòng» y → p → y, trên đó ghi «đi β», «về β/2, ở lại β/2 rồi lặp», cạnh đó là chuỗi các khúc giảm dần (cùng kiểu thanh khúc của lec04-s04-02).
- Cho bước thế hiện dần: (a), rồi bước trung gian, rồi y.

**lec04-s08-05 (bỏ, gộp vào lec04-s08-08)**
- Bảng này là tập con của bảng ở lec04-s08-08 và để trống hai phần ba trang. Chuyển cột «hệ số của m/n» sang bảng ở lec04-s08-08.

**lec04-s08-07**
- Vẽ lại hình nút cụt:
  - Một vùng lớn nền nhạt ghi «cả Web: n trang» bao cả y, các p và một ô «n−m−1 trang khác».
  - Từ *mỗi* p (cả ba, không chỉ một) có nhiều mũi tên chấm ngắn tỏa đều.
  - Ba nhãn phần nhận về: «y nhận 1/n», «các p nhận lại m/n», «phần còn lại ra ngoài cụm».
  - Đặt nhãn «βmp/n mỗi trang» trên đường tỏa chung, không đặt trên một cạnh.
- Thêm bước trung gian giống lec04-s08-04: βmp/n = β²/(n−βm)·y + …, kèm dòng **q = β²/(n−βm)**.
- Viết rõ «Khử p» trong hai dòng thay vì gom vào câu «vế phải có …».

**lec04-s08-08**
- Ở chỗ chặn, gắn ngoặc «m ≤ n−1 ⇒ n−βm ≥ (1−β)n + β» để thấy điều kiện được dùng ở đâu.
- Thêm một dòng cho Web nhỏ: n = 7, m = 2, β = 4/5 cho hệ số ≈ 1,13. Nút cụt chỉ hết khuếch đại vì n rất lớn.
- Bảng chung có 4 hàng và các cột: q · hệ số của x · hệ số của m/n. Các hàng hiện dần theo lượt bấm, theo thứ tự q giảm.
- Dòng **kết** (trả lời lec04-s08-00):
  > Hệ số = 1/(1−q). Trang hỗ trợ giữ lại (khuyên) hay rải ra (nút cụt) đều làm q nhỏ đi; cụm thổi điểm mạnh nhất khi trang hỗ trợ chỉ trỏ về đích. TrustRank bỏ (2), (3) nhưng vẫn nhân x_ρ với 1/(1−q).

**lec04-s08-09**
- Hình tốt. Thêm chú thích nhỏ «số đích = phần tử chéo của LL^T» để nối sang lec04-s08-10.

**lec04-s08-10**
- Thêm dòng tính a^t bằng lời: «lượt uy tín: trang 1 nhận h₁ qua khuyên, trang 2 nhận h₁, trang j nhận h_{j−1}».
- Sửa viện dẫn thành «Bất biến của HITS (lec04-s06-08)». Hoặc giữ «Bổ đề 04.27», «Định lý 04.28» nhưng phải thêm số này lên lec04-s06-08 và lec04-s06-09.

**lec04-s08-11**
- Thêm câu kết có quy luật dùng được cho đồ thị khác:
  > HITS nhân mỗi trang theo trị riêng của nó: trang 1 có 2 đích nên mỗi vòng ×2, các trang giữa ×1; sau khi chia cho số lớn nhất, chênh lệch thành 2^−t → 0. Giống h_C = 1/6, 1/29, 1/139 ở lec04-s06-06.
- Có thể thêm nửa dòng so với PageRank: PageRank có dịch chuyển nên mọi trang ≥ (1−β)/n; HITS thì không có sàn đó.

## Hình đề xuất mới

**H1: «Cùng lượng điểm vào cụm, Y giữ được bao nhiêu» (trang mới, xem ngân sách bên dưới)**
- Ba thanh dọc cùng chiều cao, dùng đồ thị bảy trang, β = 4/5, m = 2, x = 38/1015.
- Chiều cao mỗi thanh là tổng điểm của cụm, **(x + 3b)/(1−β) = 125/203 ≈ 0,616, bằng nhau ở cả ba cách nối** vì cụm không có lối ra.
- Mỗi thanh chia hai đoạn:

  | Cụm | Đoạn y (đậm) | Đoạn 2p (nhạt) |
  |---|---|---|
  | Dạng đơn giản | 0,310 | 0,306 |
  | Khuyên và về đích | 0,223 | 0,393 |
  | Chỉ khuyên | 0,066 | 0,550 |

- Vạch ngang nét đứt «A = 0,103: trang tốt cao nhất».
- Dưới mỗi thanh ghi q: 0,64 · 0,53 · 0.
- Chú thích: «Cách nối không đổi tổng của cụm, chỉ đổi phần dồn về Y.» Ghi chú cột thứ tư (nút cụt): cụm rò điểm ra cả Web nên tổng không còn giữ.
- Các thanh hiện dần theo lượt bấm.

**H2: Chạy tay HITS, n = 4 (trang mới)**
- Chuỗi 1(khuyên)→2→3→4. Mỗi nút tô đậm theo h; mỗi lượt bấm là một hàng bảng:

  | Bước | Trang 1 | 2 | 3 | 4 |
  |---|---|---|---|---|
  | h⁰ | 1 | 1 | 1 | 1 |
  | a¹ (trang 1 nhận từ chính nó, trang j từ j−1) | 1 | 1 | 1 | 1 |
  | La¹ | 2 | 1 | 1 | 0 |
  | ÷2, h¹ | 1 | 1/2 | 1/2 | 0 |
  | a² | 1 | 1 | 1/2 | 1/2 |
  | La², ÷2, h² | 1 | 1/4 | 1/4 | 0 |
  | h³ | 1 | 1/8 | 1/8 | 0 |

- Nhãn trên khuyên: «+a₁ +a₂ = 2: gấp đôi mỗi vòng».
- Sau đó lec04-s08-10 chỉ cần khái quát công thức này lên n bất kỳ.

## Ngân sách trang (NT-DSFA-16)

Số trang hiện tại theo `cac-mach-khac.md` và mạch này:
- Mạch 1 đến mạch 7 có 12 + 11 + 9 + 12 + 8 + 12 + 7 = **71 trang**.
- Tính cả mạch 8 thì là **83 trang**.

Dù trần 72 trang tính hay không tính mạch bài tập, mọi đề xuất ở đây đều phải **không tăng số trang**:

| Thao tác | Trang | Thay đổi |
|---|---|---|
| Gộp lec04-s08-02 vào lec04-s08-01 (lượt bấm) | bỏ lec04-s08-02 | −1 |
| Gộp lec04-s08-05 vào bảng ở lec04-s08-08 | bỏ lec04-s08-05 | −1 |
| Thêm H1 «Cùng lượng điểm vào cụm» (sau lec04-s08-08) | mới | +1 |
| Thêm H2 «Chạy tay HITS, n = 4» (trước lec04-s08-10) | mới | +1 |
| **Tổng** | | **0 (vẫn 12 trang)** |

Nếu trần tính cả mạch 8 (83 > 72), cần bỏ thêm: bỏ H1 và đưa ba thanh ở dạng thu nhỏ vào lec04-s08-08, được −1. Phần còn lại phải cắt ở các mạch khác, nằm ngoài phạm vi chấm của báo cáo này.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
