# Nhận xét của Claude CLI (thay Codex): mạch 1 "PageRank theo chủ đề, liên kết rác và HITS", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad` cộng thay đổi chưa commit; 12 trang (lec04-s01-01, lec04-s01-02, lec04-s01-03, lec04-s01-04, lec04-s01-05, lec04-s01-06, lec04-s01-07, lec04-s01-08, lec04-s01-09, lec04-s01-10, lec04-s01-11, lec04-s01-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "PageRank theo chủ đề, liên kết rác và HITS" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec04-s01-01, lec04-s01-02, lec04-s01-03, lec04-s01-04, lec04-s01-05, lec04-s01-06, lec04-s01-07, lec04-s01-08, lec04-s01-09, lec04-s01-10, lec04-s01-11, lec04-s01-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec04-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 1 «PageRank theo chủ đề, liên kết rác và HITS» (lec04-s01-01 … lec04-s01-12)

Mình đã đọc 12 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`.

**Tóm tắt.** Vòng này sửa ba chỗ, cả ba đúng hướng:
- **lec04-s01-09** có thêm nhãn ½ trên Y→P. Số 31/203 giờ tự kiểm được.
- **lec04-s01-11** có khóa đọc cho hai ô góc và câu «= số cạnh vào».
- **lec04-s01-08** đổi đầu ra thành «trang nghi xếp đầu».

Ba ưu tiên đầu của lần trước vẫn chưa làm:
- đầu ra hai điểm so với một điểm (lec04-s01-11);
- vì sao cần hai điểm (lec04-s01-10);
- vai trò thuật toán trong bảng ứng dụng (lec04-s01-12).

---

## Kể lại như sinh viên

*Chỉ dựa vào ảnh và chữ trên trang, cộng với những gì Bài 03 đã dạy.*

### 1. Ý đồ của phần này

Bài 03 cho mỗi trang một điểm PageRank. Công thức có ba phần, và phần «dịch chuyển đều» được tô cam, ghi «sẽ đổi» (lec04-s01-02). Phần này hỏi: ngoài điểm chung đó, liên kết còn cho những điểm xếp hạng nào (lec04-s01-05). Có ba bài toán:
- đưa trang của một chủ đề lên trước;
- không để cụm trang tự dựng thổi điểm;
- cho mỗi trang hai điểm, trung tâm và uy tín.

Mỗi bài toán có một trang bài toán và một ví dụ, rồi cả ba gom vào bảng ứng dụng (lec04-s01-12). Trang bìa và bản đồ (lec04-s01-01, lec04-s01-04) nói sẵn cách giải: hai bài đầu «đổi nơi dịch chuyển», bài thứ ba «tách hai vai trò».

Vì sao cần giải từng bài:
- **Bài 1:** kể lại được nhờ ví dụ «jaguar» (lec04-s01-06) và B, D vượt C (lec04-s01-07).
- **Bài 2:** kể lại được: Y gấp 3 lần A chỉ nhờ một bình luận (lec04-s01-09).
- **Bài 3:** một điểm PageRank hỏng ở đâu: **không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.

### 2. Các phương pháp xuất hiện

**PageRank theo chủ đề (lec04-s01-05 ô 1, lec04-s01-07)**
- *Ý tưởng:* khi nhảy, người lướt chỉ nhảy về các trang của S.
- *Từng bước:* người lướt vẫn đi theo liên kết như cũ. Phần «nhảy 1 − β» giờ chỉ chia cho B, D, mỗi trang +1/10. A, C chỉ còn nhận điểm qua liên kết.
- *Vì sao giải được:* B, D là trang về xe, và lên 0,281, vượt cả A (0,257) lẫn C (0,181).
- *Khác PageRank chung:* chỉ đổi số hạng (3). Trước đây mỗi trang nhận 1/20; sinh viên phải tự tính từ lec04-s01-02, vì không hình nào đặt 1/20 cạnh 1/10.
- *Chỗ vấp mới thấy:* đầu ra ở lec04-s01-06 ghi «điểm cao cho S **và trang S trỏ tới**».
  - Ở lec04-s01-07, cả A (B trỏ tới) lẫn C (D trỏ tới) đều là «trang S trỏ tới», nhưng A còn 0,257, C tụt xuống 0,181.
  - Nhãn «B trỏ tới A» không giải thích được vì sao C tụt mà A thì không. Lý do thật là C dồn toàn bộ điểm sang A.
  - **Không rút ra được từ trang chiếu (lec04-s01-07).**

**Ghép véc-tơ:** chỉ có tên (lec04-s01-03, lec04-s01-04), cộng động cơ «không lưu nổi» (lec04-s01-06). Với mạch 1 như vậy là đủ.

**Cụm thao túng (lec04-s01-08, lec04-s01-09).** Đây là hiện tượng, chưa phải thuật toán.
- *Ý tưởng:* kẻ gian dựng trang đích Y và m trang hỗ trợ P. Họ chỉ cần một bình luận trên trang «tác động được» để điểm chảy vào.
- *Từng bước:*
  - C gửi ½ điểm của mình qua bình luận.
  - Y chia ½ cho mỗi P. **Nhãn ½ trên Y→P mới có ở bản này.**
  - Mỗi P trả «toàn bộ» về Y.
  - Cụm hứng thêm 3/35 điểm dịch chuyển.
- *Kể lại được:* điểm đi vòng Y → P → Y nên dồn ở Y.

**TrustRank và khối lượng rác (lec04-s01-08)**
- Có đầu vào «tập nhỏ T trang tốt đã kiểm» và ràng buộc «Người kiểm xem ít trang; cụm lớn tùy ý».
- Đầu ra «trang nghi xếp đầu» nay đọc được: kết quả là một danh sách, trang nghi đứng đầu.
- «Nhảy về T» đoán được nhờ mũi tên «dùng lại» trên bản đồ (lec04-s01-04). Với mạch 1 như vậy là đủ.
- Hai chỗ còn vướng:
  - «điểm cụm không nâng được» vẫn đọc thành «điểm *của* cụm thì không nâng được»;
  - hình vẽ cả ba trang của vùng «phần lớn Web» đều viền đôi, nên sinh viên hiểu cả Web là T, trái với chữ «tập nhỏ».

**HITS (lec04-s01-10, lec04-s01-11)**
- *Ý tưởng:* trung tâm tốt trỏ tới uy tín tốt, và ngược lại. Kể lại được.
- *Từng bước (vòng 1):* kể lại được.
  - Mọi trung tâm bằng 1.
  - Uy tín của một trang là tổng trung tâm trỏ vào nó. Khóa đọc mới ghi rõ «= số cạnh vào».
  - Trung tâm của một trang là tổng uy tín các trang nó trỏ tới.
- *Các chỗ còn vướng:*
  - Nhãn «2» trên ba cạnh ra của A có màu vàng (màu uy tín), nên đoán được 2 + 2 + 2 = 6. Nhưng ô góc trái của A, theo khóa đọc là «trung tâm», vẫn ghi **1** trong khi bảng ghi **6**. Hai chỗ mâu thuẫn ngay trên một trang.
  - Hình khoanh D là «uy tín nhất». Ở lec04-s06-06 và giá trị giới hạn a\* (lec04-s06-02), chỉ B, C uy tín nhất; D chỉ đạt 0,791.
- *Đầu ra cuối, lặp tới khi nào, chuẩn hóa ra sao:* **không rút ra được từ trang chiếu (lec04-s01-11)**.
- *Vì sao hai điểm tốt hơn một điểm:* **không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.
- *Khác PageRank (cộng nguyên điểm, không chia bậc ra, không nhảy):* **không rút ra được từ trang chiếu (lec04-s01-11)**.
- *Nối với hình danh mục:* A ≈ danh mục, B, C, D ≈ học phần. **Không rút ra được từ trang chiếu (lec04-s01-10, lec04-s01-11)**.

### 3. Các công thức chính

- **F(r)ᵢ (lec04-s01-02).** Kể lại được đủ:
  - (1): mỗi trang trỏ tới i chia đều phần β điểm của mình cho dⱼ cạnh ra;
  - (2): điểm kẹt ở nút cụt, nhân β, rải đều cho n trang;
  - (3): phần nhảy 1 − β rải đều cho n trang, và đây là phần sẽ đổi.
- **10⁹ · 8n = 8 · 10¹⁸ byte (lec04-s01-06).** Mỗi người một véc-tơ dài n, mỗi véc-tơ 8 GB, nhân 10⁹ người, ra «không lưu nổi». Kể lại được.
- **+1/10 (lec04-s01-07).** Bằng (1 − β)/|S| = 1/5 · 1/2. Kể lại được nếu nhớ β = 4/5, dù công thức không ghi trên trang.
- **r\*_Y (lec04-s01-09).** Kể lại được đủ từng thành phần:
  - 4/5 là β;
  - ½ r\*_C ứng với nhãn ½ trên cạnh bình luận;
  - r\*_P₁ + r\*_P₂ ứng với hai nhãn «toàn bộ»;
  - 1/5 · 1/7 ứng với mũi tên chấm, ngoặc ghi (1 − β)/n;
  - 31/203 nay tự kiểm được: 4/5 · ½ · 9/29 + 1/35.

  Còn một hẫng nhỏ: công thức ba số hạng ở lec04-s01-02 mất số hạng (2) mà trang không nói vì sao. Lý do là đồ thị bảy trang không có nút cụt, nên số hạng (2) bằng 0. Sinh viên suy được, nhưng phải tự suy.
- **Quy tắc trong bảng lec04-s01-11.** Kể lại được, trừ chỗ mâu thuẫn ô A ghi 1 mà bảng ghi 6.

**Tóm lại:**
- Ý 1 vẫn thiếu «vì sao cần hai điểm».
- Ý 2 thiếu đầu ra và điểm khác của HITS. Có thêm một vấp ở lec04-s01-07 (đầu ra «trang S trỏ tới» không khớp ví dụ).
- Ý 3 gần đủ. Còn hai hẫng nhỏ: số hạng (2) ở lec04-s01-09, ô A ở lec04-s01-11.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Ưu tiên 1: thêm hàng h\*, a\*, PageRank chung (đầu ra hai điểm so với một điểm) | lec04-s01-11 | **Chưa** (lần thứ ba) | Vẫn là chỗ hổng lớn nhất của mạch. |
| Khóa đọc nhãn «2»; ô A ghi 6; bỏ vòng vàng đôi | lec04-s01-11 | **Một phần** | Đã thêm «góc trái: trung tâm / góc phải: uy tín = số cạnh vào», «trung tâm nhất», «vòng đậm: uy tín nhất»; nhãn «2» đọc được nhờ màu. Nhưng ô A vẫn ghi 1 (bảng ghi 6). Vòng đậm vẫn quanh cả D, lệch lec04-s06-06. |
| Câu «một điểm hỏng ở đâu»; A ≈ danh mục | lec04-s01-10 | Chưa | Nửa trái vẫn trống dưới «Đầu ra». |
| Ba chuỗi xử lý; sửa dòng Google; câu hỏi cuối mạch | lec04-s01-12 | Chưa | Bảng giữ nguyên. |
| Nhãn ½ trên Y→P | lec04-s01-09 | **Đã làm, tốt** | Hai nhãn ½ cùng kiểu với ½ trên C→Y. Đóng được mục «nguồn của 31/203». |
| Gộp bảy nhãn 1/35; bố cục A, B, C, D như lec04-s01-07; tiêu đề chạm mũi tên điều hướng; kiểm lộ đáp án | lec04-s01-09 | Chưa | Ảnh vẫn cho thấy mũi tên điều hướng đè lên chữ «C» ở cuối tiêu đề. |
| «Danh sách để rà soát» | lec04-s01-08 | **Một phần** | «Trang nghi xếp đầu» rõ hơn «thứ tự rà soát». |
| Câu vấn đề trước đầu vào; «điểm *mà* cụm»; T nhỏ; đồng bộ y, p với Y, P | lec04-s01-08 | Chưa | Đã có dòng ràng buộc «Người kiểm xem ít trang; cụm lớn tùy ý», nhận xét trước không nhắc, có thể mới thêm. Đây là ràng buộc tốt, nhưng chưa phải câu nêu mối đe dọa. |
| Nhãn +1/20; tô đậm B→A; hiện dần ba lượt | lec04-s01-07 | Chưa | — |
| Hình «jaguar»; đầu vào «đồ thị + S»; «mỗi người (mỗi truy vấn)» | lec04-s01-06 | Chưa | — |
| Ô 2 vẽ P₁, P₂; ô 3 dùng đồ thị năm trang | lec04-s01-05 | Chưa | — |
| Ngoặc cho nhãn «đổi nơi dịch chuyển» | lec04-s01-04 | Chưa | Lỗi nhỏ. |

**Nhận định chung:** các sửa vòng này đều làm ở cấp nhãn trên hình. Chúng đóng được một mục «không rút ra được» (31/203) và giảm một nửa mục thứ hai (nhãn «2»). Phần «vì sao» và «đầu ra» của bài toán HITS vẫn chưa động tới, nên điểm Ý đồ và Từ lý thuyết đến thuật toán không đổi.

---

## Kiểm trình tự (NT-DSFA-14)

Ở mạch 1, trình tự chỉ gồm *bài toán → ví dụ → ứng dụng* cho ba bài toán. Ý tưởng, mã giả, đánh giá và các bước sau nằm ở mạch 2–6. Ứng dụng nêu đúng một lần cho mỗi bài toán (lec04-s01-12), các mạch khác không lặp lại. Các chỗ lệch:

| Trang | Chỗ lệch | Đề xuất |
|---|---|---|
| lec04-s01-06 | Phép nhân chi phí là động cơ của cải tiến (mạch 3, lặp lại ở lec04-s03-01). Nó chiếm nửa trang bài toán, trong khi ví dụ «jaguar» chỉ có một dòng chữ. | Giữ một dòng kết luận. Ví dụ «jaguar» chuyển thành nhãn trên đồ thị lec04-s01-07 (xem góp ý). |
| lec04-s01-06 → lec04-s01-07 | Đầu ra của bài toán («và trang S trỏ tới») không khớp ví dụ ngay sau: C được D trỏ tới mà vẫn tụt. | Sửa câu đầu ra, hoặc sửa nhãn trên ví dụ. |
| lec04-s01-08 | Bài toán mở đầu bằng đầu vào của lời giải (T) trước khi nêu mối đe dọa. Đầu vào thiếu đồ thị. | Dòng đầu nêu vấn đề, sau đó đầu vào «đồ thị + T». |
| lec04-s01-10 | Trang bài toán không nêu vì sao một điểm không đủ. | Thêm một câu, xem góp ý. |
| lec04-s01-11 | «Ví dụ của bài toán» lại là chạy tay vòng 1 của thuật toán. Nó đứng trước ý tưởng (lec04-s06-01/02) và mã giả (lec04-s06-04), và trùng số liệu với lec04-s06-05. Theo trình tự, chạy tay phải đứng ngay sau mã giả. Ví dụ của bài toán phải cho thấy **đầu ra**. | Thêm hàng đầu ra (h\*, a\*, PageRank chung). |
| lec04-s01-12 | Ứng dụng gom ở cuối thay vì đứng sau từng ví dụ. Với ba bài toán trong một mạch, cách này chấp nhận được. Lệch thật nằm ở nội dung: trang không nêu vai trò của thuật toán trong hệ thống. | Thêm cột «thuật toán làm gì». |
| Cuối mạch | Không có bài tập hay câu hỏi cuối mạch. Các mạch 2–6 đều có. | Đặt một câu hỏi lên lec04-s01-12, không thêm trang. |

---

## Góp ý từng trang (những gì còn cần sửa)

### lec04-s01-11 (ưu tiên 1)

Tác giả đã ba lần giữ bảng vòng 1 và vòng này đầu tư thêm khóa đọc cho hình. Vì vậy mình đề xuất **giữ bảng, thêm ba hàng hiện dần** sau ⟨bấm 3⟩:

| Hàng | A | B | C | D | E |
|---|---|---|---|---|---|
| ⟨bấm 4⟩ lặp tới ổn định, chia cho số lớn nhất: trung tâm h\* | 1 | 0,358 | 0 | 0,717 | 0 |
| ⟨bấm 5⟩ uy tín a\* | 0,209 | 1 | 1 | 0,791 | 0 |
| ⟨bấm 6⟩ PageRank chung, β = 4/5 (một điểm) | 0,159 | 0,201 | 0,201 | 0,201 | 0,239 |

- h\* và a\* lấy đúng từ lec04-s06-02.
- PageRank chung mình đã giải lại hệ: A = 75/473, B = C = D = 95/473, E = 113/473 (E cụt, bù chia đều).
- Hiện cùng ⟨bấm 6⟩ một câu: «Một điểm: E (trang cụt, chỉ C trỏ tới) đứng đầu, danh mục A đứng cuối. Hai điểm: A trung tâm nhất; B, C uy tín nhất.» Chỉ câu này đã trả lời cả «vì sao cần hai điểm» lẫn «đầu ra là gì».
- Cột «Cách tính» có thể rút gọn để ba hàng mới vừa chỗ trống dưới bảng.

Sửa thêm trên hình:
- Ô trung tâm của A ghi «1 → 6», hoặc thêm dòng nhỏ dưới A «2 + 2 + 2 = 6». Chỗ mâu thuẫn 1/6 sẽ hết.
- Bỏ vòng đậm quanh D, hoặc đổi chú thích thành «uy tín nhất *sau vòng 1*». Nếu không, trang này lệch với lec04-s06-06 (chỉ B, C) và với a\*_D = 0,791.
- Thêm vào khóa đọc: «nhãn trên cạnh: uy tín của trang đích».

### lec04-s01-10

- Dưới «Đầu ra», thêm câu: «Một điểm PageRank lẫn hai vai trò: danh mục ít được trỏ tới nên điểm thấp, dù dẫn đúng chỗ.»
- Dưới hình, thêm: «ví dụ sau: A ≈ danh mục; B, C, D ≈ học phần».
- Nửa trái còn trống, đủ chỗ cho hai dòng này.

### lec04-s01-12

Thêm cột «thuật toán làm gì» và sửa đầu vào cho đúng:
1. **Pixie:** đi ngẫu nhiên, quay về các ghim của truy vấn (= nhảy về S) → ghim được ghé nhiều nhất thành gợi ý.
2. **Google:** liên kết trong bình luận mang nhãn ugc → cạnh đó không truyền điểm (cắt cạnh C→Y của lec04-s01-09). Ghi rõ «cắt cạnh, chưa phải TrustRank».
3. **Twitter WTF:**
   - PageRank nhảy về chính người dùng cho ra «vòng tin cậy» (bài toán 1);
   - đồ thị hai phía, vòng tin cậy làm trung tâm, người họ theo dõi làm uy tín (bài toán 3);
   - uy tín cao thành gợi ý theo dõi.

   Hiện «vòng tin cậy» bị ghi như đầu vào, trong khi nó là kết quả của bước thứ nhất.

Câu hỏi cuối mạch, đặt ngay trên trang, đáp án hiện theo lượt bấm:
- Hỏi: «Ở lec04-s01-09, nếu C→Y mang nhãn ugc, Y còn đứng trên A không?»
- Đáp: **còn**. Y = 13/63 ≈ 0,206, còn A = 9/49 ≈ 0,184. Cụm vẫn hứng điểm dịch chuyển và giữ nó trong vòng Y → P → Y (mình đã giải lại).
- Kết luận: cắt cạnh chưa đủ, phải đổi nơi dịch chuyển. Câu này nối thẳng sang lec04-s04-03.

### lec04-s01-09

- Gộp bảy nhãn «1/35» thành một khóa đọc: «mũi tên chấm: (1 − β)/n = 1/35 mỗi trang». Chỉ giữ mũi tên vào Y và nhãn «cụm hứng 3/35». Hình sẽ bớt rối đáng kể.
- Trong công thức, thêm «+ 0 (không nút cụt)» ở vị trí số hạng (2), để khớp ba số hạng của lec04-s01-02.
- Ghi dưới tiêu đề «đồ thị bốn trang + một bình luận». Nếu được, đặt A, B, C, D theo bố cục của lec04-s01-07 để sinh viên nhận ra đồ thị cũ.
- Thêm nhãn nhỏ «trang tốt cao nhất» cạnh A. Câu «gấp 3 lần A» khi đó có ý nghĩa: A là mốc so sánh.
- Hạ hình xuống, hoặc thu chiều cao hình, để tiêu đề không bị mũi tên điều hướng đè.
- Kiểm việc lộ đáp án: các ô 0,310 / 0,153 / 0,103 phải ẩn trước ⟨bấm 1⟩. Ảnh trạng thái cuối không cho kiểm điều này.

### lec04-s01-07

- Đổi nhãn «B trỏ tới A» thành «A: nhận ½ của B và **toàn bộ** của C». Dưới C ghi «ngoài S: mất phần nhảy».
- Ở lec04-s01-06, sửa đầu ra thành «trang của S lên trước; trang ngoài S chỉ còn điểm qua liên kết». Hai trang sẽ khớp nhau.
- Dưới nhóm cột «PageRank chung», thêm «nhảy đều: mỗi trang +1/20», đối diện «+1/10» trên đồ thị.
- Câu «cần B, D vượt C» nên là «cần B, D lên đầu». Kết quả B, D vượt cả A.
- Hiện dần ba lượt: ⟨bấm 1⟩ cột chung, ⟨bấm 2⟩ mũi tên nhảy về S, ⟨bấm 3⟩ cột theo chủ đề.

### lec04-s01-06

- Không cần hình mới. Nối «jaguar» với ví dụ bằng hai nhãn trên đồ thị lec04-s01-07: B, D gắn biểu tượng «xe jaguar», A, C gắn «con báo jaguar». Ví dụ sẽ nối đúng câu hỏi, không tốn chỗ.
- Đầu vào ghi «đồ thị liên kết + tập S».
- Câu cuối ghi «mỗi người (mỗi truy vấn) một S», để khớp với câu đầu nói S theo truy vấn.

### lec04-s01-08

- Dòng đầu: «Một bình luận và vài trang tự dựng đủ đẩy trang đích lên đầu PageRank.»
- Đầu vào: «đồ thị + tập nhỏ T trang đã kiểm».
- Đầu ra: «điểm *mà* cụm không nâng được; trang nghi xếp đầu».
- Vùng «không tác động»: vẽ năm, sáu vòng đơn và chỉ hai vòng đôi (T), để thấy T là tập *nhỏ* trong phần lớn Web.
- Đổi tên nút y, p thành Y, P. Ở lec04-s04-01, y, p viết thường là *điểm* của trang, còn tên trang là Y, P₁, P₂.

### lec04-s01-05, lec04-s01-04 (sửa nhỏ)

- **lec04-s01-05:** ô 2 vẽ P₁, P₂; ô 3 dùng đồ thị năm trang (C→E, E viền nét đứt), để khớp hai ví dụ sau.
- **lec04-s01-04:** thêm ngoặc dưới cột 1 và cột 2 cho nhãn «đổi nơi dịch chuyển».

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng đang đúng bằng trần: 12 + 11 + 9 + 12 + 8 + 12 + 8 = 72 trang (mạch 1–7). Mọi đề xuất trên đều sửa trong trang, không thêm trang nào:
- ba hàng HITS thêm vào bảng có sẵn ở lec04-s01-11;
- câu hỏi cuối mạch đặt trên lec04-s01-12;
- «jaguar» thành nhãn trên đồ thị lec04-s01-07.

## Thứ tự ưu tiên sửa

1. **lec04-s01-11 và lec04-s01-10:** ba hàng đầu ra cùng một câu so sánh; sửa ô A (1 → 6) và vòng đậm quanh D; một câu «vì sao» ở lec04-s01-10.
2. **lec04-s01-12:** cột «thuật toán làm gì», sửa dòng Google và WTF, câu hỏi ugc cuối mạch.
3. **lec04-s01-07 và lec04-s01-06:** sửa câu đầu ra và nhãn «B trỏ tới A», thêm +1/20, nhãn «jaguar».
4. **lec04-s01-09:** gộp các nhãn 1/35, thêm «+ 0 (không nút cụt)», tiêu đề bị đè, kiểm lộ đáp án.
5. **lec04-s01-08:** câu vấn đề, sửa «điểm *mà*», cho thấy T nhỏ, đổi tên Y, P.
6. Sửa nhỏ ở lec04-s01-05 và lec04-s01-04.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
