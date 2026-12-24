# Nhận xét của Claude CLI (thay Codex): mạch 3 "Ghép các véc-tơ chủ đề tính trước", Bài 04 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` tại `d2561ad`; 9 trang (lec04-s03-00, lec04-s03-01, lec04-s03-02, lec04-s03-03, lec04-s03-04, lec04-s03-05, lec04-s03-06, lec04-s03-07, lec04-s03-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Kết luận chính.** Vòng này có sửa thật, nhưng ít. Các thay đổi nằm ở bốn trang:

- lec04-s03-02: thanh A ghi nguồn theo S; câu kết bỏ cách viết sai nghĩa; hình có thêm nhãn «chung liên kết, bù đều».
- lec04-s03-03: hai công thức bù nút cụt nằm ngay trên trang câu hỏi; có câu «Bỏ C → A: C cụt».
- lec04-s03-04: câu giải thích mới «điểm kẹt ở C chia theo v mới, nửa sang A», cùng kết luận «cùng β, bù nút cụt chia đều».
- lec04-s03-05: đầu vào có thêm «w ≥ 0, Σw = 1».

Hai chỗ hổng cốt lõi vẫn còn:
- **Vì sao ghép đúng** (lec04-s03-02): ký hiệu M̄ chưa được định nghĩa, và mệnh đề không ghi giả thiết «bù chia đều».
- **Vì sao biến thể cho kết quả lớn hơn** (lec04-s03-04): câu giải thích mới chỉ kể phần làm A tăng mà bỏ qua phần làm A giảm, nên chưa suy ra được chiều. Mục 4.2 đề xuất một cách sửa: kiểm một hàng A, theo đúng mẫu «Hàng A của r = F_v(r)» đã dùng ở lec04-s03-06. Cách này giữ nguyên số trang.

Các trang lec04-s03-01, s03-06, s03-07, s03-08 không đổi so với những gì lần trước mô tả.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa vào ảnh, chữ trên 9 trang, và những gì đã học ở mạch 1–2.)*

### 1.1. Ý đồ

Mạch 1–2 cho thấy hai cách phục vụ sở thích riêng đều không làm được. Lưu một véc-tơ cho mỗi người tốn 8·10¹⁸ byte. Tính khi người dùng hỏi tốn 1,3·10¹² phép toán cho mỗi truy vấn (lec04-s03-01). Phần này đi cách thứ ba:
- tính trước một véc-tơ PageRank cho mỗi chủ đề (k = 16);
- khi có truy vấn, cộng các véc-tơ đó theo trọng số w.

Thứ tự trình bày như sau. Đầu tiên chứng minh cách cộng này cho đúng PageRank của «nơi nhảy trộn» (lec04-s03-02). Tiếp theo là một phản ví dụ khi bù nút cụt theo v (lec04-s03-03/04). Sau đó là thuật toán (lec04-s03-05), ví dụ (lec04-s03-06), chi phí 31 000 phép toán cho mỗi truy vấn (lec04-s03-07), và cuối cùng là bài tập (lec04-s03-08).

- **Không rút ra được từ trang chiếu (lec04-s03-01):** trọng số w lấy «từ trang vừa xem» theo cách nào, và w có phải là một phân phối không. Điều kiện w ≥ 0, Σw = 1 phải tới lec04-s03-02 mới xuất hiện.
- **Không rút ra được từ trang chiếu (lec04-s03-01):** «chủ đề» (thể thao, động vật) ứng với tập S của mạch 2 như thế nào. Phải tới hình ở lec04-s03-05 («v[q] đều trên S_q») và bảng ở lec04-s03-06 (S₁ = {C}) mới đoán ra được.

### 1.2. Phương pháp và thuật toán

**(a) Ghép véc-tơ chủ đề, TRẢ-LỜI-TRUY-VẤN (lec04-s03-05)**
- *Ý tưởng:* chạy PageRank theo chủ đề trước, một lần cho mỗi chủ đề. Khi có truy vấn thì trộn các kết quả theo tỷ lệ sở thích.
- *Từng bước:*
  - Tính trước: với mỗi chủ đề, đặt nơi nhảy đều trên các trang của chủ đề, rồi chạy PageRank theo chủ đề của mạch 2. Mọi lần chạy dùng cùng β và bù đều. Cất k véc-tơ vào kho R.
  - Khi hỏi: lấy trọng số từ các trang người dùng vừa xem, và lấy các trang ứng viên chứa từ truy vấn. Với mỗi ứng viên, lấy k điểm chủ đề của nó, nhân mỗi điểm với trọng số của chủ đề rồi cộng lại. Xếp ứng viên theo tổng này, giảm dần.
- *Vì sao giải được vấn đề:* theo mệnh đề ở lec04-s03-02, tổng có trọng số đúng bằng PageRank khi nơi nhảy là hỗn hợp các chủ đề. Kết quả vì vậy chính xác, không phải xấp xỉ. Lúc hỏi không phải lặp: chỉ tốn c(2k − 1) phép toán.
- *Khác mạch 2:* không lặp khi hỏi, và chỉ lưu k véc-tơ thay vì một véc-tơ cho mỗi người. Đổi lại, chỉ phục vụ được những v trộn từ k chủ đề (lec04-s03-07).
- *Rút ra được một phần (lec04-s03-02):* hình cho thấy hai nhóm người lướt đi chung các liên kết, mỗi nhóm chiếm ½, và «chỉ khác nơi nhảy». **Không rút ra được từ trang chiếu (lec04-s03-02):**
  - vì sao mỗi nhóm *giữ mãi* đúng tỷ lệ ½;
  - vì sao hai nhóm chạy riêng lại cho cùng kết quả với một đám người lướt chung có v trộn (vế trái không được vẽ).

**(b) Biến thể «bù nút cụt theo v» (lec04-s03-03, lec04-s03-04)**
- *Ý tưởng:* điểm kẹt ở nút cụt được rải về theo v (về các trang chủ đề), không rải đều cho n trang. Lần này rút ra được ngay trên trang câu hỏi nhờ nhãn hai hàng của bảng: «chia đều: βδ(r)/n» và «theo v: βδ(r)vᵢ».
- *Vì sao làm ghép sai:* «Trộn: điểm kẹt ở C chia theo v mới». Khi tính riêng, người kẹt quay về chủ đề của mình. Khi trộn, người kẹt bốc nơi nhảy theo v chung, nên hai nhóm lẫn vào nhau. Ý này kể lại được từ hai khung hình.
- **Không rút ra được từ trang chiếu (lec04-s03-04):** vì sao kết quả trực tiếp *lớn hơn* trung bình. Câu «nửa sang A, nên A hơn 3/10» chỉ kể phần lợi: nhóm {C} trước đây bị nhốt ở C, nay được thả một nửa sang A. Câu này bỏ qua phần thiệt: khi tính riêng {A}, điểm kẹt ở C về A *trọn vẹn*, còn khi trộn chỉ còn một nửa. Hình không có khung {A}. Bản thân trung bình cũng là «nửa» (½ của «trọn» cộng ½ của «không»). Nên chỉ dựa vào chữ «nửa sang A» thì sinh viên không chọn được giữa (a), (b) và (c).
- **Không rút ra được từ trang chiếu (lec04-s03-03):** vì sao phải quan tâm tới biến thể này, tức là nó có xảy ra trong thư viện thật không. Trang cũng không nói vì sao đổi sang β = ½.

### 1.3. Công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| r*_{Σw_q v_q} = Σ w_q r*_{v_q} (lec04-s03-02) | Chạy một lần với nơi nhảy đã trộn cho cùng kết quả với chạy riêng từng chủ đề rồi cộng theo w. | Giả thiết «bù chia đều» không có trong phát biểu, chỉ có ở nhãn hình và ở kết luận của lec04-s03-04. |
| (3) «M̄ chung» (lec04-s03-02) | Đoán từ nhãn hình: phần đi theo liên kết cộng phần bù đều, giống nhau ở mọi chủ đề. | **Không rút ra được từ trang chiếu (lec04-s03-02):** mạch 1–2 chưa từng dùng ký hiệu M̄. Sinh viên không biết hai số hạng (1) và (2) của F_v ở s02-01 đã gộp vào đâu, cũng không biết phần này tuyến tính theo r. |
| F_v(Σw r*) = Σw(βM̄r* + (1−β)v_q) = Σw r* (lec04-s03-02) | Cho tổng đi một bước: phần liên kết tách theo từng véc-tơ, phần nhảy tách theo w. Mỗi ngoặc là đúng một bước của chủ đề q, nên tổng không đổi. | Câu «Điểm cố định duy nhất, nên hai vế bằng nhau» đã bỏ được cách viết sai lần trước. Nhưng câu này vẫn không nói w ≥ 0, Σw = 1 dùng ở đâu: chúng làm cho Σw r* là một phân phối, để áp được định lý duy nhất ở s02-08. |
| Thanh A: ½·12/35 (S = {C}) + ½·9/35 (S = {B, D}) = 3/10 (lec04-s03-02) | Điểm của A là nửa điểm khi nhảy về C cộng nửa điểm khi nhảy về B, D. Mã màu khớp: đoạn đậm ứng với nhóm chấm đặc. | Đủ để kể. 9/35 đã gặp ở s02-01; 12/35 là số mới, chưa có nguồn, tới lec04-s03-06 mới thấy lại. |
| βδ(r)/n → βδ(r)vᵢ (lec04-s03-03/04) | Khối điểm kẹt ở nút cụt chuyển từ rải đều (u) sang rải theo v. | Đủ. |
| 5/9, 1/9, 3/5, 0, 18/47 (lec04-s03-03/04) | Điểm của A trong từng lần chạy. Hàng «chia đều» cho trung bình bằng trực tiếp (1/3), hàng «theo v» thì không. | **Không rút ra được từ trang chiếu (lec04-s03-04):** không có hệ thức nào để kiểm 18/47 (hay 3/5). Chỉ số 0 ở khung {C} là đọc được từ hình. |
| gᵢ = Σ w_q R[q][i] (lec04-s03-05/06) | Điểm ghép là tổng có trọng số của các điểm chủ đề. | Đủ. |
| Hàng A của r = F_v(r) (lec04-s03-06) | B có hai liên kết ra nên gửi nửa điểm cho A; C gửi toàn bộ; A nằm ngoài v nên không nhận phần nhảy. Kết quả 3/10 khớp. | Đủ. Đây là chỗ nối ví dụ với toán tốt nhất của mạch. |
| kK(5n+ℓ), 8kn, c(2k−1) = ck + c(k−1), O(c log c) (lec04-s03-07) | k chủ đề nhân K vòng nhân chi phí một vòng; k véc-tơ, 8 byte mỗi số; mỗi ứng viên k phép nhân và k − 1 phép cộng; cuối cùng là sắp xếp. | Đủ. Chỉ thiếu số vòng tốt nhất và xấu nhất của bước tính trước. |

**Tổng kết phần kể lại:** sinh viên đã kể được *cơ chế* làm biến thể sai: người kẹt bốc nơi nhảy theo v chung. Lần trước chưa kể được ý này. Nhưng vẫn chưa kể được *vì sao ghép đúng* ở mức trực giác (vai trò của M̄ và vì sao mỗi nhóm giữ ½), và chưa suy ra được *chiều* sai lệch (vì sao lớn hơn).

---

## 2. Đề xuất lần trước: trạng thái

Đối chiếu với các mục 4.1–4.4 của `nhan-xet-truoc.md`. Số # trong ngoặc là số thứ tự trong bảng 13 mục của tệp đó.

| Đề xuất | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Câu trực giác dưới hình: «mỗi chấm là một người lướt…, mỗi nhóm chiếm đúng w_q» (#4) | lec04-s03-02 | Một phần | Hình có «chung liên kết, bù đều», «chỉ khác nơi nhảy», «nhóm C · ½». Chưa có câu nói vì sao tỷ lệ ½ được giữ, chưa vẽ vế trái. |
| Thay chú thích «(3) M̄ chung» bằng lời (#6) | lec04-s03-02 | Chưa làm | Nhãn hình «chung liên kết, bù đều» bù lại được một phần, nhưng M̄ vẫn là ký hiệu lạ. |
| Sửa câu kết «vế phải là *một* điểm cố định…» (#6) | lec04-s03-02 | Một phần, làm tốt | Đã bỏ câu sai nghĩa «Vế phải là điểm cố định duy nhất». Câu mới đúng nhưng quá gọn: chưa nối với w ≥ 0, Σw = 1 và s02-08. |
| Thanh A: bỏ R[1], R[2], ghi nguồn, ghi β (#5) | lec04-s03-02 | Phần lớn đã làm | Nhãn S = {C}, S = {B, D} rõ, mã màu khớp với hai nhóm chấm. Chưa ghi β = 4/5, chưa nói 12/35 sẽ được kiểm ở lec04-s03-06. |
| Lượt bấm mệnh đề → hình → chứng minh | lec04-s03-02 | Chưa làm | Cả trang vẫn hiện một lần. |
| Gộp lec04-s03-03 và lec04-s03-04 (#7) | lec04-s03-03/04 | Chưa làm | Vòng này tôi rút lại đề xuất gộp (xem mục 5): bộ trang đã dùng cặp câu hỏi/lời giải ở s04-09/10. |
| Lý do bỏ C → A; β = ½ cho số gọn (#8) | lec04-s03-03 | Một phần | Có «Bỏ C → A: C cụt». Chưa nói vì sao chọn β = ½. |
| Đặt hai cách bù cạnh nhau ngay trên trang câu hỏi (#8) | lec04-s03-03 | **Đã làm, tốt** | Nhãn hàng «chia đều: βδ(r)/n», «theo v: βδ(r)vᵢ». Sinh viên có đủ định nghĩa trước khi trả lời. |
| Ghi chú cài đặt: thư viện thật bù theo v (#8) | lec04-s03-03 | Chưa làm | |
| Đổi tiêu đề cột (#9) | lec04-s03-03 | Đã làm (cách khác) | Ô đầu bảng «Bù nút cụt (điểm A)» nói rõ các ô là điểm của A. |
| Thay câu «Phần bù tùy nơi kẹt, nên M̄ chung hỏng» (#9) | lec04-s03-04 | Đã làm, chưa đủ | Câu mới nêu đúng cơ chế, nhưng lập luận về chiều chỉ kể một phía (mục 1.2b). «Kết luận: cùng β, bù nút cụt chia đều» chưa thành câu trọn ý. |
| Thêm khung {A} hoặc hình hai nhóm 30/17 bước (#9) | lec04-s03-04 | Chưa làm | Mục 4.2 đề xuất một cách gọn hơn. |
| Đặt tên hàm TÍNH-TRƯỚC-CHỦ-ĐỀ (#10) | lec04-s03-05 | Chưa làm | |
| Thêm w ≥ 0, Σw = 1 vào đầu vào (#10) | lec04-s03-05 | **Đã làm** | |
| Đổi tên tập ứng viên C (#10) | lec04-s03-05/06/07 | Chưa làm | «C» vẫn vừa là trang vừa là tập ứng viên; lec04-s03-06 có cả «S₁ = {C}» lẫn «mọi trang là ứng viên». |
| Người dùng mẫu, dải 16 ô; chủ đề ↔ S_q (#1, #2) | lec04-s03-01 | Chưa làm | |
| Cột chồng, Σg = 1, 12 phép toán (#11) | lec04-s03-06 | Chưa làm | |
| Lượt bấm cho 31 000; tốt nhất/xấu nhất của bước tính trước; minh họa giới hạn (#12) | lec04-s03-07 | Chưa làm | |
| Bỏ r*_{A} cho sẵn; thêm câu (b) S = {A, B, D} (#13) | lec04-s03-08 | Chưa làm | Trang vẫn lộ đáp án Bài tập 04.1 vừa giao ở s02-10. |

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 3 là **cải tiến** của PageRank theo chủ đề (s01-04 và s07-01 đặt «Ghép véc-tơ» dưới «PageRank theo chủ đề»). Vì vậy chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp. Ứng dụng không phải nêu lại, vì Pinterest Pixie đã có ở s01-12, và mạch này đúng là không nhắc lại.

| Bước | Trang | Đúng hay lệch |
|---|---|---|
| Ý tưởng (kèm bài toán) | lec04-s03-01 | Có, với ba cột so sánh và hai dấu «?» làm móc câu hỏi. **Lệch nhẹ:** chưa có ví dụ cụ thể của bài toán (một người dùng, một w), nên bước «bài toán → ví dụ» bị bỏ qua. |
| Tính chất và chứng minh | lec04-s03-02 | Vượt vòng rút gọn nhưng cần thiết, vì nó là căn cứ để ghép cho kết quả đúng. **Lệch:** phát biểu thiếu giả thiết «bù chia đều», nên phản ví dụ ở trang sau phá một giả thiết mà mệnh đề chưa nêu. Trang không có lượt bấm. |
| Phản ví dụ, giả thiết nào cần | lec04-s03-03, s03-04 | Thêm hai trang ngoài vòng rút gọn. Chấp nhận được vì nó hoàn tất phần tính chất (s07-02 cũng xếp nó vào cột «Bỏ giả thiết thì»). **Lệch:** đây thực chất cũng là một *lưu ý cài đặt* (thư viện bù theo v), nhưng trang không nói ra. Ví dụ không liên tục: β đổi sang ½ mà không giải thích. |
| Mã giả | lec04-s03-05 | **Lệch quy tắc «hàm con có tên, gọi lại»:** khối tính trước là một vòng lặp không tên, không khai báo đầu vào (G, β, S[1..k], τ, K). TRUSTRANK ở s04-05 làm đúng mẫu này. |
| Ví dụ chạy tay ngay sau mã giả | lec04-s03-06 | Đúng vị trí. Ba hàng g, câu kết luận và dòng kiểm hiện theo năm lượt bấm. **Lệch:** không có hình hiện dần, và bước tính trước không được chạy (R[1] cho sẵn). |
| Cài đặt | — | Không bắt buộc ở vòng rút gọn. Lưu ý thật duy nhất (thư viện bù theo v) nên ghi một dòng ở lec04-s03-03. |
| Độ phức tạp | lec04-s03-07 | Có thời gian, bộ nhớ, xấu nhất của bước xếp hạng; khép được dấu «?» của lec04-s03-01. **Lệch:** thiếu tốt nhất/xấu nhất cho bước tính trước, dù s02-09 có sẵn (1 vòng và 86 vòng). Không có lượt bấm. |
| Bài tập cuối mạch | lec04-s03-08 | Có. **Lộ đáp án Bài tập 04.1**, và bài thu về một phép cộng hai véc-tơ cho sẵn. |

---

## 4. Góp ý theo trang, xếp theo ưu tiên

### 4.1. Ưu tiên 1: lec04-s03-02, cho sinh viên kể được «vì sao ghép đúng» (giữ một trang)

1. **Đưa giả thiết vào mệnh đề:** «Cùng β, bù nút cụt chia đều, w_q ≥ 0, Σ_q w_q = 1:». Khi đó lec04-s03-03/04 trở thành «bỏ một giả thiết đã nêu», và «Kết luận» ở lec04-s03-04 khớp với phát biểu.
2. **Thay M̄ bằng điều sinh viên đã biết.** Đổi chú thích (3) thành «(3) số hạng (1) + (2) của F_v (s02-01): theo liên kết và bù chia đều. Không chứa v, tuyến tính theo r.» Bổ ngữ «không chứa v» chính là lý do bù theo v làm hỏng phép ghép, nên trang sau sẽ dựa được vào câu này.
3. **Câu trực giác dưới hình**, một dòng: «Theo liên kết và bù chia đều, người lướt không cần biết mình thuộc nhóm nào. Chỉ lúc nhảy mới khác, và nhóm q nhảy về S_q. Mỗi nhóm giữ nguyên tổng ½ vì F_v giữ phân phối (s02-02).» Câu này trả lời đúng hai chỗ «không rút ra được».
4. **Câu kết:** «Σ_q w_q r*_{v_q} là phân phối (vì w ≥ 0, Σw = 1) và là một điểm cố định của F_v. F_v chỉ có một điểm cố định (s02-08), nên hai vế bằng nhau.»
5. **Thanh A:** ghi β = 4/5 cạnh «A: 3/10». Thêm chú thích nhỏ: «9/35: s02-01; 12/35: kiểm ở s03-06».
6. **Lượt bấm:**
   - bấm 0: mệnh đề;
   - bấm 1: hình hai nhóm, câu trực giác, thanh A;
   - bấm 2: dòng chứng minh;
   - bấm 3: câu kết.

### 4.2. Ưu tiên 1: lec04-s03-03 và s03-04, cho sinh viên suy ra được chiều «lớn hơn» (giữ hai trang)

Chỗ hổng là lập luận chỉ kể phần A được, không kể phần A mất. Cách sửa gọn nhất là kiểm hàng A, theo đúng mẫu «Hàng A của r = F_v(r)» sinh viên vừa thấy ở s01-09, s02-01 và lec04-s03-06. Tôi đã giải lại hệ trên đồ thị bỏ C → A, β = ½:

- Tính riêng {A}, bù theo v: r = (3/5, 2/15, 2/15, 2/15).
- Tính riêng {C}: r = (0, 0, 1, 0). Mọi điểm bị nhốt ở C.
- Trộn, v = (½, 0, ½, 0): r = (**18/47**, 4/47, **21/47**, 4/47), tổng 47/47.

Hàng A tách thành ba số hạng: B → A, bù từ C, nhảy.

| | B → A: β·r_B/2 | bù từ C: β·r_C·v_A | nhảy: (1−β)·v_A | Tổng |
|---|---|---|---|---|
| ½ · (tính riêng {A}) | ½ · 1/30 = 1/60 | ½ · (½·2/15·1) = **1/30 ≈ 0,033** | ½ · ½ = 1/4 | 3/10 |
| trộn | ½·4/47·½ = 1/47 | ½·21/47·½ = **21/188 ≈ 0,112** | ½ · ½ = 1/4 | 18/47 |

(Nhóm {C} góp 0 vào cột trung bình.)

Phần chênh +0,083 gần như nằm hết ở cột «bù từ C» (+0,078). Lời giải thích sinh viên tự kiểm được: **khi trộn, khối kẹt ở C rất lớn (21/47 ≈ 0,45, vì nhóm {C} bị nhốt ở đó), và mỗi bước một nửa của nó sang A. Khi tính riêng, chỉ có khối nhỏ 2/15 của nhóm {A} gửi sang A.** Lợi lớn hơn thiệt, nên A lớn hơn 3/10.

Bố cục đề xuất:

- **lec04-s03-03 (trang câu hỏi):**
  - Thêm hình đồ thị bốn trang, cạnh C → A mờ và gạch, C viền nét đứt «cụt». Trang hiện còn nhiều chỗ trống.
  - Thêm một dòng: «β = ½ cho số gọn».
  - Thêm một dòng lưu ý cài đặt: «NetworkX `pagerank` mặc định bù nút cụt theo `personalization`, tức theo v». Dòng này trả lời câu «vì sao phải quan tâm».
  - Có thể thêm câu dưới bảng: «Hàng chia đều: trung bình = trực tiếp, dù có nút cụt.» Sinh viên sẽ thấy nút cụt tự nó không làm hỏng phép ghép, chỉ cách bù mới làm hỏng.
- **lec04-s03-04 (trang lời giải):**
  - Đổi hai khung hình thành **ba** khung nhỏ.
    - {A}: mũi tên bù từ C về A, nhãn «trọn sang A», C ghi 2/15.
    - {C}: vòng bù ở C, nhãn «quay về C», C ghi 1, A ghi 0.
    - Trộn: nhãn «½ sang A», C ghi 21/47.
  - Dời nhãn «về C» và «½ về C» ra sát vòng bù ở C. Hiện chúng nằm cạnh cạnh D → C nên dễ đọc nhầm thành «D về C».
  - Thay thanh đơn bằng **hai thanh chồng ba đoạn**: nhảy 1/4, bù từ C, B → A. Hàng trung bình: 1/4 | 1/30 | 1/60. Hàng trực tiếp: 1/4 | 21/188 | 1/47. Đoạn «bù từ C» tô đậm, ngoặc +0,078. Nhìn vào là thấy phần chênh nằm ở đâu.
  - Thay câu «nửa sang A, nên A hơn 3/10» bằng: «Tính riêng, người kẹt quay về chủ đề của mình. Trộn, họ nhảy theo v chung, nên khối lớn bị nhốt ở C được thả một nửa sang A.»
  - Thay «Kết luận» bằng: «Ghép đúng cần: cùng β và bù nút cụt chia đều (phần bù không chứa v).»
  - Lượt bấm:
    - bấm 1: lời giải (b) và 18/47;
    - bấm 2: ba khung;
    - bấm 3: hai thanh chồng và câu kết luận.

### 4.3. Ưu tiên 2: lec04-s03-05, mã giả

- Đặt tên cho khối tính trước và cho nó gọi lại hàm của mạch 2, theo mẫu TRUSTRANK ở s04-05:
  `TÍNH-TRƯỚC-CHỦ-ĐỀ(G, β, S[1..k], τ, K)`: với q = 1..k: `v[q] ← đều trên S[q]`; `(R[q], ·) ← PAGERANK-THEO-CHỦ-ĐỀ(G, β, v[q], τ, K)` ▷ *cùng β, bù chia đều (s02-04)*; trả R.
  Lời chú thích nối thẳng giả thiết của mệnh đề với dòng mã, vì PAGERANK-THEO-CHỦ-ĐỀ ở s02-04 dùng e ← βδ/n.
- Đầu vào của TRẢ-LỜI-TRUY-VẤN: «R ← TÍNH-TRƯỚC-CHỦ-ĐỀ(…), một lần».
- Đổi tên tập ứng viên thành 𝒰 (ứng viên) và đặt c = |𝒰|, sửa đồng bộ ở lec04-s03-06/07.

### 4.4. Ưu tiên 3: các trang còn lại (đều giữ nguyên số trang)

- **lec04-s03-01:**
  - Dưới khung «trọng số w», thêm một người dùng mẫu: «vừa xem 3 trang thể thao, 1 trang động vật → w = (¾, ¼, 0, …, 0)». Vẽ thành dải 16 ô, ghi «w ≥ 0, tổng 1».
  - Thêm ghi chú «chủ đề q ↔ tập trang S_q, như S = {B, D} ở mạch 2».
- **lec04-s03-06:**
  - Thêm hình bốn cột chồng A, B, C, D, mỗi cột gồm đoạn đậm ½·R[1] và đoạn nhạt ½·R[2]. Mỗi cột hiện cùng lượt bấm với hàng g của nó, thứ hạng ghi trên đỉnh cột. Câu «A không đứng đầu ở chủ đề nào, nhưng đứng đầu khi trộn» sẽ nhìn là thấy.
  - Thêm dòng «Σg = 3/10 + 2·13/60 + 4/15 = 1; ghép tốn c(2k − 1) = 4·3 = 12 phép toán» để nối sang lec04-s03-07. Tôi đã kiểm: mọi phân số trên trang này, kể cả R[1], đều đúng.
- **lec04-s03-07:**
  - Thêm lượt bấm hiện 31 000, khép dấu «?» của lec04-s03-01.
  - Thêm dòng «tính trước: tốt nhất k vòng, xấu nhất 86k vòng; ≈ 2·10⁴ s ở 10⁹ phép/giây, ngoại tuyến, làm lại khi G đổi. Ghép: 31 µs.» Dòng này lấy đúng thang đo của s02-09.
  - Minh họa câu «Chỉ ghép được v trộn từ k chủ đề»: với {C} và {B, D} chỉ đạt được các v dạng (0, (1−w)/2, w, (1−w)/2); v_{A} nằm ngoài, đánh dấu ✗.
- **lec04-s03-08:**
  - Bỏ r*_{A} cho sẵn, thay bằng «dùng kết quả Bài tập 04.1».
  - Yêu cầu «tính bằng ghép, rồi kiểm một hàng bằng r = F_v(r)». Đáp án (27/70, 6/35, 19/70, 6/35).
  - Thêm câu (b): «S = {A, B, D} ghép từ {A} và {B, D}: w = ?». Đáp án (⅓, ⅔). Câu này kiểm đúng ý w tỷ lệ với |S_q|, không phải lúc nào cũng ½–½.

---

## 5. Ngân sách trang (NT-DSFA-16)

Phần giảng (mạch 1–7) hiện có 12 + 11 + 9 + 12 + 8 + 12 + 8 = **72/72** trang.

| Thay đổi | Số trang |
|---|---|
| lec04-s03-02: sửa tại chỗ, thêm lượt bấm (4.1) | 0 |
| lec04-s03-03/04: giữ cặp câu hỏi/lời giải, thay nội dung hình và câu (4.2) | 0 |
| lec04-s03-05, s03-06, s03-07, s03-08, s03-01: sửa tại chỗ | 0 |
| **Tổng** | **0, giữ 72/72** |

Lần trước tôi đề xuất gộp lec04-s03-03 và s03-04 để giải phóng một trang. Vòng này tôi không đề xuất gộp nữa. Bảng hàng A ở 4.2 cần chỗ, và bộ trang đã dùng cặp câu hỏi/lời giải tách trang ở s04-09/10. Nếu sau khi sửa lec04-s03-02 quá dày, cách tiết kiệm là gộp hai trang này thành một trang có ba lượt bấm (−1), rồi dùng trang dư để tách lec04-s03-02 (+1). Tổng vẫn là 72.

---

## 6. Chấm điểm

Các thay đổi đi đúng hướng. Thanh A ở lec04-s03-02 đã đọc được, câu kết hết sai nghĩa, công thức hai cách bù đã lên trang câu hỏi, và cơ chế làm biến thể sai đã kể lại được.

Mục Kể lại vẫn còn những chỗ «không rút ra được từ trang chiếu»:
- M̄, và lý do mỗi nhóm giữ ½ (lec04-s03-02);
- chiều lớn hơn ở lec04-s03-04, cùng các số 3/5 và 18/47 chưa kiểm được.

Vì vậy «Ý đồ của mạch» và «Hiểu trực quan thuật toán» chưa thể từ 9 trở lên. Ý 3 cũng chưa làm được đầy đủ, nên «Liên kết ví dụ–toán» chưa thể từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
