# Nhận xét của Claude CLI (thay Codex): mạch 3 "Ghép các véc-tơ chủ đề tính trước", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `216ee54` cộng thay đổi chưa commit; 9 trang (lec04-s03-00, lec04-s03-01, lec04-s03-02, lec04-s03-03, lec04-s03-04, lec04-s03-05, lec04-s03-06, lec04-s03-07, lec04-s03-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Ghép các véc-tơ chủ đề tính trước" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sửa: Mạch 3, «Ghép các véc-tơ chủ đề tính trước» (lec04-s03-00 → lec04-s03-08)

**Kết luận chính:** tôi đối chiếu 9 ảnh trang và `mach.md` với những chỗ mà `nhan-xet-truoc.md` trích hoặc mô tả. Tôi không thấy đề xuất nào được thực hiện: mọi câu chữ, số liệu và hình mà lần trước nêu đều còn y nguyên. Tôi không có ảnh của bản cũ, nên nếu có sửa ở chỗ lần trước không nhắc tới thì tôi không phát hiện được. Nếu tác giả đã sửa mà ảnh và `mach.md` không đổi, cần kiểm lại bước xuất hoặc chụp trang trước khi xét tiếp. Bảng trạng thái nằm ở mục 2, sau phần Kể lại.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào ảnh, chữ trên 9 trang, và những gì đã học ở mạch 1–2.)*

### 1.1. Ý đồ

Mạch 1–2 cho thấy hai cách phục vụ sở thích riêng đều không chạy được. Lưu sẵn véc-tơ cho từng người tốn 8·10¹⁸ byte; tính lúc người dùng hỏi tốn 1,3·10¹² phép toán cho mỗi truy vấn (lec04-s03-01). Phần này tính trước một véc-tơ PageRank cho mỗi chủ đề lớn (k = 16), rồi trả lời truy vấn bằng tổng có trọng số của các véc-tơ đó. Mạch đi theo thứ tự: chứng minh cách ghép cho đúng PageRank khi cùng β (s03-02), phản ví dụ khi bù nút cụt theo v (s03-03/04), thuật toán (s03-05), ví dụ (s03-06), chi phí 31 000 phép toán mỗi truy vấn (s03-07), bài tập (s03-08).

- Không rút ra được từ trang chiếu (lec04-s03-01): trọng số w được tính từ «trang vừa xem» như thế nào, và w có phải là một phân phối không.
- Không rút ra được từ trang chiếu (lec04-s03-01): «chủ đề» (thể thao, động vật) ứng với tập trang S_q của mạch 2 ra sao. Điều này chỉ hiện ở hình của s03-05 («v[q] đều trên S_q»). Trang cũng không nói vì sao chọn 16 chủ đề.

### 1.2. Phương pháp và thuật toán

**(a) Ghép véc-tơ chủ đề, TRẢ-LỜI-TRUY-VẤN (s03-05)**
- *Ý tưởng:* chạy PageRank theo chủ đề trước một lần cho mỗi chủ đề. Khi có truy vấn, trộn các kết quả theo tỷ lệ sở thích.
- *Từng bước:*
  - Tính trước: với mỗi chủ đề, chạy PageRank theo chủ đề của mạch 2, nhảy đều về các trang của chủ đề. Mọi lần chạy dùng cùng β và bù nút cụt chia đều. Cất k véc-tơ vào kho.
  - Khi hỏi: lấy trọng số từ các trang người dùng vừa xem, lấy các trang ứng viên chứa từ truy vấn. Điểm của mỗi ứng viên là tổng các điểm chủ đề của trang đó, mỗi điểm nhân với trọng số của chủ đề. Xếp ứng viên theo điểm giảm dần.
- *Vì sao giải được vấn đề:* theo mệnh đề ở s03-02, tổng có trọng số đúng bằng PageRank của phân phối nhảy trộn, nên kết quả là chính xác, không phải xấp xỉ. Lúc hỏi không phải lặp, chỉ cần c(2k−1) phép toán.
- *Khác mạch 2:* không lặp lúc hỏi, chỉ lưu k véc-tơ thay cho một véc-tơ mỗi người. Đổi lại, chỉ phục vụ được những v trộn từ k chủ đề (s03-07).
- Không rút ra được từ trang chiếu (lec04-s03-02): *vì sao* trộn hai nhóm người lướt lại cho đúng kết quả của một người lướt có v trộn. Hình chỉ vẽ hai nhóm (chấm đặc, chấm rỗng), không vẽ vế trái. Không chỗ nào nói mỗi chấm là một người lướt, cũng không nói vì sao mỗi nhóm giữ đúng tỷ lệ ½.

**(b) Biến thể «bù nút cụt theo v» (s03-03, s03-04)**
- *Ý tưởng:* điểm kẹt ở nút cụt được rải về các trang chủ đề theo v, thay vì rải đều cho n trang.
- *Vì sao làm ghép sai:* trang nói «Phần bù tùy nơi kẹt, nên bước "M̄ chung" hỏng».
- Không rút ra được từ trang chiếu (lec04-s03-03): «bù theo v» là gì. Công thức βδ(r)/n → βδ(r)vᵢ chỉ xuất hiện ở trang lời giải, nên đứng ở trang câu hỏi sinh viên không có căn cứ để chọn (a), (b) hay (c). Trang cũng không nói vì sao cần quan tâm tới biến thể này, và vì sao đổi sang β = ½ và bỏ cạnh C → A.
- Không rút ra được từ trang chiếu (lec04-s03-04): vì sao kết quả trực tiếp *lớn hơn* trung bình. Hình chỉ có khung {C} và khung trộn, thiếu khung {A}. Câu «Phần bù tùy nơi kẹt» không cho biết phần chênh +0,083 từ đâu ra.

### 1.3. Công thức chính

| Công thức (trang) | Kể lại bằng lời | Thiếu gì |
|---|---|---|
| r*_{Σw_q v_q} = Σ w_q r*_{v_q} (s03-02) | Chạy một lần với nơi nhảy đã trộn cho cùng kết quả với chạy riêng từng chủ đề rồi cộng theo w. | Trang không nói w ≥ 0, Σw = 1 dùng ở bước nào. Thực ra chúng làm v thành phân phối, để F_v có điểm cố định duy nhất (định lý s02-08). |
| (3) «M̄ chung» (s03-02) | Phần đi theo liên kết giống nhau ở mọi chủ đề. | **Không rút ra được từ trang chiếu (lec04-s03-02).** M̄ chưa từng được định nghĩa: mạch 1–2 viết F_v ba số hạng. Sinh viên không biết M̄ đã gồm phần bù chia đều, tức là giả thiết «bù chia đều» nằm ẩn trong ký hiệu này. |
| F_v(Σw r*) = Σw(βM̄r* + (1−β)v_q) = Σw r* (s03-02) | Cho tổng đi một bước: phần liên kết tách theo từng véc-tơ, phần nhảy tách theo w. Mỗi ngoặc đúng bằng một bước của chủ đề q, nên tổng không đổi. | Câu «Vế phải là điểm cố định **duy nhất** của F_v» nói sai ý. Đúng ra: vế phải là *một* điểm cố định, mà F_v chỉ có *một*, nên hai vế bằng nhau. |
| Thanh «A: 3/10 = ½·12/35 R[1] + ½·9/35 R[2]» (s03-02) | Điểm của A là nửa điểm khi nhảy về C cộng nửa điểm khi nhảy về B, D. | **Không rút ra được từ trang chiếu (lec04-s03-02):** 12/35 và R[1], R[2] chưa xuất hiện (tới s03-05/06 mới có); β không ghi. |
| βδ(r)/n → βδ(r)vᵢ (s03-04) | Khối điểm kẹt ở nút cụt chuyển từ rải đều sang rải theo v. | Rõ, nhưng xuất hiện muộn một trang. |
| 5/9, 1/9, 3/5, 0, 18/47 (s03-03/04) | Điểm của A trong từng lần chạy. | Không kiểm được. Không có một hệ thức nào trên trang giải thích được 18/47. |
| gᵢ = Σ w_q R[q][i] (s03-05/06) | Điểm ghép là tổng có trọng số của các điểm chủ đề. | Đủ. |
| Hàng A của r = F_v(r) (s03-06) | B có hai liên kết ra nên gửi nửa điểm cho A, C gửi toàn bộ, A ngoài v nên không nhận phần nhảy. Kết quả 3/10 khớp. | Đủ. Đây là chỗ nối ví dụ với toán tốt nhất của mạch. |
| kK(5n+ℓ), 8kn, c(2k−1) = ck + c(k−1), O(c log c) (s03-07) | k chủ đề nhân K vòng nhân chi phí một vòng; k véc-tơ 8 byte mỗi số; k phép nhân và k−1 phép cộng cho mỗi ứng viên; sắp xếp. | Đủ. |

**Tổng kết phần kể lại:** giống lần trước. Sinh viên kể được *cái gì* và *bao nhiêu*, nhưng không kể được *vì sao ghép đúng* (s03-02) và *vì sao biến thể sai theo chiều lớn hơn* (s03-03/04). Đây đúng là hai ý cốt lõi của mạch.

---

## 2. Đề xuất lần trước: trạng thái

| # | Đề xuất (nhan-xet-truoc.md) | Trang | Trạng thái | Bằng chứng trên bản hiện tại |
|---|---|---|---|---|
| 1 | Người dùng cụ thể và dải w 16 ô, ghi «w ≥ 0, tổng 1» | s03-01 | Chưa làm | Vẫn chỉ có «trọng số w / từ trang vừa xem» |
| 2 | Lý do chọn 16; đặt tiêu đề trang thành câu hỏi | s03-01 | Chưa làm | Tiêu đề vẫn là «Tính trước một véc-tơ cho mỗi chủ đề» |
| 3 | Tách s03-02 thành trang trực giác và trang chứng minh | s03-02 | Chưa làm | Vẫn một trang |
| 4 | Hình «một người, v trộn» đặt cạnh «hai nhóm»; chú thích «mỗi chấm là một người lướt» | s03-02 | Chưa làm | Hình chỉ có hai nhóm |
| 5 | Bỏ R[1], R[2] khỏi thanh A, ghi nguồn 12/35 và 9/35, ghi β | s03-02 | Chưa làm | Vẫn «½·12/35 R[1]», không có β |
| 6 | Phát biểu đủ ba giả thiết; định nghĩa M̄; sửa câu «duy nhất» | s03-02 | Chưa làm | Vẫn «(3) M̄ chung», «Vế phải là điểm cố định duy nhất» |
| 7 | Gộp s03-03 và s03-04 thành một trang có lượt bấm | s03-03/04 | Chưa làm | Vẫn hai trang |
| 8 | Định nghĩa «bù theo v» ngay trên trang câu hỏi; lý do thực tế (NetworkX); «β = ½ cho số gọn» | s03-03 | Chưa làm | Trang câu hỏi chỉ có bảng |
| 9 | Đổi tiêu đề cột {A}, {C}; thêm khung {A}; thay câu «Phần bù tùy nơi kẹt» | s03-03/04 | Chưa làm | Vẫn như cũ |
| 10 | Đặt tên hàm TÍNH-TRƯỚC-CHỦ-ĐỀ; ghi đủ đầu vào; đổi tên tập ứng viên thành 𝒞 | s03-05 | Chưa làm | Vòng «với q = 1, …, k» vẫn không có tên; «C» vẫn vừa là tập vừa là trang |
| 11 | Hình cột chồng; nguồn R[1]; dòng kiểm Σg = 1 và 12 phép toán | s03-06 | Chưa làm | Chỉ có bảng và hàng kiểm A |
| 12 | Lượt bấm biến «?» thành 31 000; tốt nhất/xấu nhất của bước tính trước; hình đoạn thẳng cho giới hạn | s03-07 | Chưa làm | Không có lượt bấm; giới hạn chỉ là một dòng chữ |
| 13 | Không cho sẵn r*_{A} (đáp án Bài tập 04.1); câu (b) với S = {A, B, D} | s03-08 | Chưa làm | Trang vẫn cho r*_{A} = (3/7, 4/21, 4/21, 4/21) |

Vì chưa có gì được thực hiện, dưới đây tôi không nhắc lại nguyên danh sách cũ. Tôi xếp lại theo ưu tiên, rút gọn những đề xuất tốn trang, và thêm một cách giải thích mới cho chỗ hổng lớn nhất (mục 4.2). Ngân sách trang tôi đếm lại thì đã chạm trần, xem mục 5.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 3 là **cải tiến** của PageRank theo chủ đề (bản đồ s07-01 đặt «Ghép véc-tơ» ở hàng cải tiến), nên chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.

| Bước | Trang | Đúng hay lệch |
|---|---|---|
| Ý tưởng | s03-01 | Có. Đóng vai bài toán và ý tưởng cùng lúc; hai dấu «?» là móc câu hỏi tốt. |
| Tính chất và chứng minh | s03-02 | Có, đứng trước mã giả. Phần này vượt vòng rút gọn nhưng cần thiết, vì nó là căn cứ để cách ghép đúng. **Lệch:** giả thiết «bù chia đều» không có trong phát biểu, nên phản ví dụ ở s03-03 trở thành phá một giả thiết chưa từng được nêu. |
| Phản ví dụ | s03-03, s03-04 | Thêm 2 trang ngoài vòng rút gọn. Về bản chất đây là một **chú ý cài đặt** (thư viện thật bù theo v) nhưng lại được trình bày như tính chất. Ví dụ không liên tục: β đổi sang ½ và cạnh C → A bị bỏ mà không nói lý do. |
| Mã giả | s03-05 | **Lệch quy tắc «hàm con có tên, gọi lại»:** khối tính trước là vòng lặp trôi nổi, không có tên, không có đầu vào (G, β, S[1..k], τ, K), không lập v[q]. TRUSTRANK ở s04-05 lại làm đúng mẫu này. |
| Ví dụ chạy tay ngay sau mã giả | s03-06 | Đúng vị trí; ba hàng g hiện theo lượt bấm. **Lệch:** không có hình nào hiện dần, và bước tính trước không xuất hiện trong ví dụ (R[1], R[2] cho sẵn). |
| Cài đặt | — | Không bắt buộc ở vòng rút gọn, nhưng nên dùng s03-03/04 làm điểm cài đặt (xem 4.2). |
| Độ phức tạp | s03-07 | Có thời gian và bộ nhớ; đóng được dấu «?» của s03-01. **Lệch:** thiếu trường hợp tốt nhất/xấu nhất cho bước tính trước (mạch 2 có sẵn: 1 vòng và 86 vòng); không có lượt bấm. |
| Bài tập | s03-08 | Có. **Lộ đáp án Bài tập 04.1.** |
| Ứng dụng | — | Đúng: không nhắc lại (Pinterest Pixie đã có ở s01-12). |

---

## 4. Góp ý theo trang, xếp theo ưu tiên

### 4.1. Ưu tiên 1: lec04-s03-02, cho sinh viên kể được «vì sao ghép đúng» (giữ một trang)

Nếu không muốn tách trang, chỉ cần sửa tại chỗ ba điểm sau:

1. **Một câu trực giác dưới hình, làm cầu nối hai nhóm với một người lướt.** Câu này giải thích luôn cả hai giả thiết:
   > «Mỗi chấm là một người lướt. Mỗi lần nhảy (xác suất 1 − β), người đó bốc lại nhóm theo w. Cùng β, bù chia đều: chuyến đi giữa hai lần nhảy của nhóm nào cũng dài trung bình 1/(1 − β) bước, nên mỗi nhóm chiếm đúng phần w_q.»

   Sinh viên thấy ngay hai điều. Nếu β khác nhau giữa các chủ đề, chuyến đi dài khác nhau, nên tỷ lệ nhóm lệch khỏi w. Nếu nút cụt làm người lướt «nhảy sớm», chuyến của nhóm hay kẹt sẽ ngắn hơn (mục 4.2).
2. **Thay chú thích (3) «M̄ chung»** bằng «(3) theo liên kết + bù chia đều: như nhau ở mọi chủ đề, không chứa v». Bỏ hẳn ký hiệu M̄ nếu được, vì mạch 1–2 chưa dùng nó.
3. **Sửa câu kết** thành: «Vế phải là *một* điểm cố định của F_v. Vì w ≥ 0, Σw = 1 nên v là phân phối, F_v chỉ có *một* điểm cố định (s02-08). Vậy hai vế bằng nhau.»
4. **Thanh A:** đổi nhãn «R[1]» thành «S = {C}: 12/35», «R[2]» thành «S = {B, D}: 9/35 (s02-01)», và ghi β = 4/5. Chỉ ra 12/35 sẽ được kiểm ở s03-06.
5. **Lượt bấm:** mệnh đề → hình và câu trực giác → dòng chứng minh. Hiện giờ cả trang hiện một lần.

### 4.2. Ưu tiên 1: lec04-s03-03 và s03-04, cho sinh viên kể được «vì sao lớn hơn» (đề xuất mới)

Lần trước đề xuất thêm khung {A} và một câu định tính. Có một cách mạnh hơn: dùng đúng hình hai nhóm của s03-02 để giải thích số 18/47, với số liệu sinh viên tự kiểm được. Tôi đã tính lại: với bù theo v, hệ thức này đúng trên mọi đồ thị.

- Khi bù theo v, người kẹt ở nút cụt cũng «nhảy», tức là cũng bốc lại nhóm theo w. Vì vậy chuyến của nhóm hay kẹt bị cắt ngắn.
- Nhóm {C} nhảy về C, mà C cụt, nên chuyến chỉ dài **1 bước**. Nhóm {A} chỉ để 2/15 điểm ở C, nên chuyến dài trung bình 1/(½ + ½·2/15) = **30/17 bước**. Nếu bù chia đều, cả hai nhóm đều dài 1/(1 − β) = 2 bước.
- Tỷ lệ nhóm bằng ½·30/17 : ½·1 = **30/47 : 17/47**, không còn ½ : ½.
- Điểm của A bằng 30/47 · 3/5 + 17/47 · 0 = **18/47**. Sinh viên nhân tay một dòng là thấy khớp với bảng.

Bố cục đề xuất, gộp hai trang thành một (giải phóng 1 trang, xem mục 5):

- **Hiện ngay từ đầu:**
  - Dòng «Đồ thị bốn trang không có nút cụt, nên ghép luôn đúng. Bỏ C → A để tạo nút cụt; β = ½ cho số gọn.»
  - Hai cách bù đặt cạnh nhau: «chia đều: βδ(r)/n» và «theo v: βδ(r)vᵢ». Dời công thức này từ s03-04 lên đây.
  - Một dòng chú ý cài đặt: «NetworkX `pagerank` mặc định bù nút cụt theo `personalization`, tức là theo v.»
  - Bảng như hiện tại, tiêu đề cột đổi thành «A khi S = {A}», «A khi S = {C}».
  - Câu hỏi (a)/(b)/(c).
- **Bấm 1:** lời giải (b), 18/47 ≈ 0,383, kèm thanh so sánh 3/10 với 18/47, chênh +0,083 (giữ nguyên).
- **Bấm 2:** hình hai nhóm lấy lại từ s03-02.
  - Nhóm {A}: mũi tên chuyến dài, nhãn «30/17 bước».
  - Nhóm {C}: chuyến một bước, C → nhảy, nhãn «1 bước, kẹt ngay».
  - Bên dưới là hai thanh tỷ lệ nhóm: «bù đều: ½ | ½», «bù theo v: 30/47 | 17/47».
- **Bấm 3:** «A = 30/47 · 3/5 + 17/47 · 0 = 18/47. Kết luận: điều kiện ghép là cùng β và bù chia đều.» Câu này thay cho «Phần bù tùy nơi kẹt, nên bước "M̄ chung" hỏng».
- *(Tùy chọn, một dòng chú ý cài đặt):* «Nếu buộc phải bù theo v, vẫn ghép được: lưu thêm δ_q cho mỗi chủ đề, rồi đổi trọng số w_q thành w_q/(1 − β + βδ_q) và chuẩn hóa lại.»

### 4.3. Ưu tiên 2: lec04-s03-05, mã giả

- Đặt tên cho khối tính trước và cho nó gọi lại hàm của mạch 2, theo đúng mẫu TRUSTRANK:
  `TÍNH-TRƯỚC-CHỦ-ĐỀ(G, β, S[1..k], τ, K)`: với mỗi q, `v[q] ← đều trên S[q]`, `(R[q], ·) ← PAGERANK-THEO-CHỦ-ĐỀ(G, β, v[q], τ, K)`; trả R.
- Thêm vào đầu vào của TRẢ-LỜI-TRUY-VẤN: «w ≥ 0, Σw = 1; R tính bằng TÍNH-TRƯỚC-CHỦ-ĐỀ».
- Đổi tập ứng viên thành 𝒞 và c = |𝒞|, vì s03-06 có cả «S₁ = {C}» lẫn «mọi trang là ứng viên», và s03-07 viết c = |C|.

### 4.4. Ưu tiên 3: các trang còn lại (đều giữ nguyên số trang)

- **lec04-s03-01:**
  - Dưới khung «trọng số w», thêm một người dùng mẫu: «vừa xem 2 trang thể thao, 2 trang động vật → w = (½, ½, 0, …, 0)», vẽ thành dải 16 ô. Như vậy sinh viên biết w là phân phối ngay từ đầu.
  - Ghi chú nhỏ: «chủ đề q ↔ tập trang S_q (mạch 2)».
- **lec04-s03-06:** thêm hình bốn cột chồng A, B, C, D, mỗi cột gồm đoạn đậm ½·R[1] và đoạn nhạt ½·R[2]. Mỗi cột hiện cùng lượt bấm với hàng g của nó, thứ hạng ghi trên đỉnh cột. Khi đó câu «A không đứng đầu ở chủ đề nào, nhưng đứng đầu khi trộn» nhìn là thấy. Thêm dòng «Σg = 3/10 + 2·13/60 + 4/15 = 1; ghép tốn c(2k − 1) = 4·3 = 12 phép toán», để nối sang trang chi phí. (Tôi đã kiểm: mọi phân số trên trang này đều đúng.)
- **lec04-s03-07:**
  - Thêm lượt bấm cho ô 31 000.
  - Ghi «tính trước: tốt nhất k vòng, xấu nhất 86k vòng; ngoại tuyến, làm lại khi đồ thị đổi».
  - Minh họa câu «Chỉ ghép được v trộn từ k chủ đề» ngay trên ví dụ: với {C} và {B, D} chỉ đạt được các v dạng (0, (1−w)/2, w, (1−w)/2); v_{A} nằm ngoài đoạn thẳng, đánh dấu ✗.
- **lec04-s03-08:**
  - Bỏ r*_{A} cho sẵn, thay bằng «dùng kết quả Bài tập 04.1».
  - Yêu cầu «tính bằng ghép, rồi kiểm một hàng bằng r = F_v(r)».
  - Thêm câu (b): «S = {A, B, D} ghép từ {A} và {B, D}: w = ?». Đáp án (⅓, ⅔), tỷ lệ theo |S_q|. Câu này kiểm đúng ý w là tỷ lệ số trang, không phải ½–½.

---

## 5. Ngân sách trang (NT-DSFA-16)

Lần trước đếm mạch 7 là 7 trang, nhưng `cac-mach-khac.md` có 8 trang (s07-00 đến s07-07, kể cả «Tài liệu tham khảo»). Phần giảng (mạch 1–7) vì vậy là 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72/72**, không còn chỗ trống.

| Thay đổi | Số trang |
|---|---|
| Gộp lec04-s03-03 và lec04-s03-04 thành một trang có ba lượt bấm (4.2) | −1 |
| Sửa lec04-s03-02 tại chỗ, không tách (4.1) | 0 |
| **Tổng** | **−1, còn 71/72** |

Trang dư ra có thể dùng để tách lec04-s03-02 thành trang trực giác và trang chứng minh nếu sau khi sửa thấy quá dày. Tổng khi đó về lại 72/72. Mọi đề xuất khác nằm trên trang sẵn có.

---

## 6. Chấm điểm

Nội dung không đổi so với lần trước nên điểm giữ nguyên. Hai ý cốt lõi («vì sao ghép đúng», «vì sao biến thể cho kết quả lớn hơn») vẫn không rút ra được từ trang chiếu, nên «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa thể từ 9 trở lên. Ý 3 của phần kể lại còn hổng ở M̄, ở thanh A và ở các số 5/9…18/47, nên «Liên kết ví dụ–toán» cũng chưa thể từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
