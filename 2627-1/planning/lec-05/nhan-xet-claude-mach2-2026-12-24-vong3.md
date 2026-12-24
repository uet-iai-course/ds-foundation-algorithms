# Nhận xét của Claude CLI (thay Codex): mạch 2 "Biểu diễn bằng tập: thuật toán tạo tập shingle", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 11 trang (lec05-s02-00, lec05-s02-01, lec05-s02-02, lec05-s02-03, lec05-s02-04, lec05-s02-05, lec05-s02-06, lec05-s02-07, lec05-s02-08, lec05-s02-09, lec05-s02-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Biểu diễn bằng tập: thuật toán tạo tập shingle" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec05-s02-00, lec05-s02-01, lec05-s02-02, lec05-s02-03, lec05-s02-04, lec05-s02-05, lec05-s02-06, lec05-s02-07, lec05-s02-08, lec05-s02-09, lec05-s02-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: mạch 2 "Biểu diễn bằng tập: thuật toán tạo tập shingle" (lec05-s02-00 … lec05-s02-10)

## Tóm tắt

Lần chỉnh này sửa rất ít. So với văn bản được trích trong `nhan-xet-truoc.md`, tôi chỉ thấy bốn chỗ đổi, chỗ nào cũng chỉ thêm vài chữ:

- lec05-s02-04: bước 1 có thêm vế "Cửa sổ không chứa p giữ nguyên". Đây là lý do của bất đẳng thức |A∖A′| ≤ k mà lần trước còn thiếu.
- lec05-s02-05: câu ý tưởng nay là "…bảng băm báo q đã có; danh sách phải so tới w chuỗi".
- lec05-s02-09: trường hợp xấu nhất có thêm "so mọi chuỗi".
- lec05-s02-09: bộ nhớ có thêm "(≈ 9ℓ)".

Chưa đề xuất nào có hình mới, lượt bấm mới hay trang mới. Vì vậy sinh viên vẫn vấp ở những chỗ cũ:

1. Chữ "danh sách" xuất hiện ở bốn trang với hai nghĩa: danh sách có tra và danh sách nối vào cuối. Chưa trang nào vẽ hay chạy phương án này.
2. Lời giải bài tập ở lec05-s02-10 hiện cùng lúc với câu hỏi.
3. Ba trang tính chất (lec05-s02-02 → s02-04) không có lượt bấm nào.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt trang mạch 2 và những gì đã học ở mạch 1.)*

### 1. Ý đồ của phần này

Mạch 1 đã đặt Bài toán 1: biến một tài liệu thành một tập, sao cho hai bản gần trùng có Jaccard lớn còn hai bản khác hẳn có Jaccard nhỏ. Ở lec05-s01-07, cách (C) "đoạn hai ký tự" đạt được cả hai chiều trên cặp abcdabd/abcxabd.

Mạch này đi theo ba bước:
- Tổng quát cách (C) thành tập k-shingle.
- Chứng minh rằng sửa một ký tự thì Jaccard không thấp hơn (|A|−k)/(|A|+k). Với tài liệu 50 000 ký tự, cận này xấp xỉ 0,9996.
- Đưa ra thuật toán trượt cửa sổ một lượt, dùng bảng băm để bỏ trùng; chứng minh thuật toán đúng bằng bất biến; đếm chi phí: thời gian tỉ lệ với wk, bộ nhớ khoảng 9 lần tài liệu.

Chỗ chưa kể lại được:
- Mệnh đề ở lec05-s02-03 có nhiệm vụ bảo đảm chiều (1) của Bài toán 1. Điều này **không rút ra được từ trang chiếu (lec05-s02-00, lec05-s02-03)**. Trang tiêu đề chỉ liệt kê từ khóa.
- "Bộ nhớ ≈ 9ℓ" là một giới hạn cần sửa ở mạch sau. Điều này **không rút ra được từ trang chiếu (lec05-s02-09)**: trang ghi con số nhưng không nói nó là vấn đề.
- Vì sao cần một thuật toán riêng, không lập thẳng theo định nghĩa, và cách ngây thơ chậm đến đâu trên kho 10⁶ tài liệu: **không rút ra được từ trang chiếu (lec05-s02-05)**.

### 2. Các phương pháp và thuật toán

**(a) Tập k-shingle (lec05-s02-01, lec05-s02-02)**
- *Ý tưởng một câu:* lấy mọi đoạn k ký tự liền nhau, gom thành tập, bỏ thứ tự và bỏ số lần lặp.
- *Từng bước:* đặt khung rộng k ở đầu chuỗi, ghi đoạn trong khung, dịch khung sang phải một ô, lặp tới khi mép phải khung chạm ký tự cuối, rồi gom các đoạn lại và bỏ trùng.
- *Vì sao giải được vấn đề:* sửa một ký tự chỉ làm hỏng những khung đè lên nó, nên phần lớn các đoạn vẫn chung.
- *Khác cách trước:* k = 1 là cách (A), k = ℓ là cách (B), còn k ở giữa là cách (C) tổng quát.
- *Chỗ thiếu (vẫn như lần trước):*
  - Trang không gọi w là "số cửa sổ".
  - Vì sao dùng "≤ w" mà không phải "= w" chỉ đoán được qua dòng abab, mà dòng này không có hình.
  - Câu "k = 1: mọi văn bản gần giống" **không rút ra được từ trang chiếu (lec05-s02-01)**. Phải lật lại lec05-s01-07 mới thấy ab và ba có Jaccard 1.

**(b) Cận Jaccard sau một lần thay (lec05-s02-02 → lec05-s02-04)**
- *Ý tưởng một câu:* ký tự bị đổi chỉ nằm trong tối đa k khung, nên giao mất tối đa k phần tử và hợp thêm tối đa k phần tử.
- *Từng bước:*
  1. Ở lec05-s02-02, các khung đè lên ô p = 3 đều bị đổi: với k = 2 là cd và da, với k = 3 là bcd, cda và dab. Số khung bị đổi không quá k.
  2. Ở lec05-s02-04, khung không chứa p giữ nguyên chuỗi, nên chuỗi chỉ có ở A phải sinh ra từ khung chứa p. Vì vậy có không quá k chuỗi như thế, và với A′ cũng vậy. **Nhờ vế mới thêm, bước này giờ kể lại được**, dù sinh viên vẫn phải tự nối "giữ nguyên → vẫn thuộc A′".
  3. Giao ≥ |A| − k và hợp ≤ |A| + k, chia hai số cho nhau. Hình Venn (cd, da | ab, bc, bd | cx, xa) cho 3/7.
  4. Bảng ở lec05-s02-03 kiểm chứng: với k = 2, 3, SIM đúng bằng cận; với k = 1, SIM lớn hơn cận.
- *Chỗ thiếu:*
  - Vì sao ở k = 1 SIM lớn hơn cận: dòng "d còn ở vị trí 6" bắt sinh viên tự suy ra quy tắc "một chuỗi chỉ mất khi mọi lần nó xuất hiện đều bị đổi" (lec05-s02-03).
  - Câu "Gần hai đầu chuỗi, ít hơn k" không có ví dụ (lec05-s02-02).
  - |A| = 49 992 ngầm coi mọi cửa sổ đều khác nhau. Còn k = 9 lấy từ đâu thì **không rút ra được từ trang chiếu (lec05-s02-03)**.
  - **Bẫy mới phát hiện:** cột "Cận" của bảng giảm dần khi k tăng (3/5 → 3/7 → 1/4). Sinh viên chỉ đọc trang sẽ kết luận "k = 1 là tốt nhất", trái với lec05-s01-07. Trang không có câu nào chặn kết luận này.

**(c) TẠO-TẬP-SHINGLE (lec05-s02-05 → lec05-s02-09)**
- *Ý tưởng một câu:* trượt khung một lượt; với mỗi đoạn, hỏi bảng băm "đã có chưa", chưa có thì chèn.
- *Từng bước* (lec05-s02-06 kể rất rõ): bảng bắt đầu rỗng; các lượt j = 0 … 3 chèn ab, bc, cd, da; ở j = 4, ab đã có từ j = 0 nên bỏ qua; j = 5 chèn bd. Kết quả là 5 phần tử, trong khi nối vào cuối sẽ cho 6.
- *Vì sao đúng:* trước lượt j, S chứa đúng các đoạn của cửa sổ i < j, mỗi đoạn một bản (lec05-s02-08).
- *Vì sao nhanh:* mỗi lượt tốn O(k) kỳ vọng, nên tổng là Θ(1+wk).
- *Chỗ thiếu:*
  - Vì sao tra và chèn tốn O(k) chứ không phải O(1) (phải băm k ký tự, rồi so k ký tự): **không rút ra được từ trang chiếu (lec05-s02-05)**.
  - O(w²k): rút ra được **một phần** nhờ chữ "so mọi chuỗi" mới thêm. Nhưng "một thùng" là gì, vì sao mọi chuỗi lại dồn vào một thùng, và vì sao ra w × w × k thì trang không nói (lec05-s02-09).

**(d) "Danh sách", phương án đối chứng (lec05-s02-05, s02-06, s02-07, s02-08)**
- lec05-s02-05: "danh sách phải so tới w chuỗi". Ở đây là **danh sách có tra**.
- lec05-s02-06: "danh sách nối vào cuối có mấy phần tử?", đáp án 6. Ở đây là **danh sách không tra**.
- lec05-s02-07: "danh sách: tra O(w)". Lại là danh sách có tra.
- lec05-s02-08: "Danh sách hỏng ở duy trì: ab hai lần". Lại là danh sách không tra. Câu này mâu thuẫn với lec05-s02-05, vì danh sách có so trước khi nối thì không thể có ab hai lần.

Sinh viên vẫn không biết danh sách "sai" hay "chậm", và chậm đến mức nào. Phương án này chưa được vẽ hay chạy trên trang nào, nên ý "khác phương pháp trước ở đâu" của TẠO-TẬP-SHINGLE **chỉ rút ra được một phần (lec05-s02-05 … s02-08)**.

### 3. Các công thức chính

| Công thức | Kể bằng lời | Rút được từ trang? |
|---|---|---|
| S_k(D) = {D[j:j+k] : 0 ≤ j ≤ ℓ−k} (lec05-s02-01) | Duyệt mọi vị trí bắt đầu để khung nằm trọn trong chuỗi, lấy k ký tự từ j tới j+k−1, rồi gom thành tập. | Được. |
| \|S_k(D)\| ≤ w = max(0, ℓ−k+1) (lec05-s02-01) | Số phần tử không vượt số cửa sổ. Dấu ≤ vì các cửa sổ có thể trùng nhau. max(0,·) xử lý trường hợp ℓ < k. | Phần lớn. Thiếu chữ "w: số cửa sổ" và hình abab. |
| Khung chứa p bắt đầu từ p−k+1 tới p (lec05-s02-02) | Khung chứa ô p bắt đầu không quá k−1 ô bên trái p, nên có tối đa k khung như vậy. | Được, nhờ hình. Phần "gần hai đầu" thì chưa có ví dụ. |
| SIM ≥ (\|A\|−k)/(\|A\|+k) (lec05-s02-03) | Tử (1): giao mất không quá k phần tử. Mẫu (2): hợp thêm không quá k phần tử. \|A\| càng lớn thì tỉ số càng gần 1. | Được. Thiếu "nếu mọi cửa sổ khác nhau" và nguồn của k = 9. Thiếu câu chặn kết luận "k nhỏ thì tốt". |
| \|A∩A′\| = \|A\| − \|A∖A′\|; \|A∪A′\| = \|A\| + \|A′∖A\| (lec05-s02-04) | Giao là A bỏ đi phần chỉ có ở A. Hợp là A cộng thêm phần chỉ có ở A′. Venn: 3 phần tử chung, hợp 7, Jaccard 3/7. | Được. Bước 1 nay đã có lý do. |
| S = {D[i:i+k] : i < j} (lec05-s02-08) | Trước lượt j, S đúng bằng tập các đoạn của những cửa sổ đã đi qua, mỗi đoạn một bản. | Được. Chưa nối với lượt j = 4 ở lec05-s02-06. |
| Θ(1+wk) (lec05-s02-09) | w lượt, mỗi lượt cắt k ký tự và tra/chèn O(k). Số 1 là phần khởi tạo khi w = 0. | Được, nhưng gốc của O(k) thì không. |
| O(w²k) (lec05-s02-09) | Mọi chuỗi rơi vào một thùng: mỗi lần tra phải so với tới w chuỗi, mỗi lần so k ký tự. | **Một phần**: "một thùng" và phép nhân w × w × k không có trên trang. |
| wk = 449 928 byte ≈ 9ℓ (lec05-s02-09) | Tới w chuỗi, mỗi chuỗi k byte, tức khoảng 9 lần tài liệu. | Được nếu nhớ w = 49 992 và k = 9 ở lec05-s02-03. Trang không thế số. |

---

## Đề xuất lần trước: đã làm đến đâu

| Trang | Đề xuất lần trước | Tình trạng | Nhận xét |
|---|---|---|---|
| lec05-s02-00 | Một dòng nối với Bài toán 1 | Chưa | |
| lec05-s02-01 | Hình abab; "w: số cửa sổ"; viết lại dòng k = 1 | Chưa | Nửa dưới trang vẫn trống. |
| lec05-s02-02 | Dải dọc qua cột p; hiện dần k = 2 rồi k = 3 | Chưa | |
| lec05-s02-03 | Hiện từng hàng; quy tắc k = 1; "≤" và nguồn k = 9; cụm nối chiều (1) và mạch 3 | Chưa | |
| lec05-s02-04 | Bước 1 hai vế | **Một phần, tốt** | Đã có "Cửa sổ không chứa p giữ nguyên". Chỉ còn thiếu "nên chuỗi ở đó vẫn thuộc A′". |
| lec05-s02-04 | Hiện dần ba lượt; nhãn chỉ vào cả vùng | Chưa | "giao: bỏ phần này" vẫn chỉ vào một ô da; "hợp: thêm phần này" vẫn chỉ vào một ô xa. |
| lec05-s02-05 | Bảng ba phương án, hoặc trang Ý tưởng kèm gộp s02-08/09 | **Một phần, rất ít** | Chỉ thêm vế "danh sách phải so tới w chuỗi". Hai nghĩa của "danh sách" vẫn còn, và nghĩa mới lại mâu thuẫn với lec05-s02-08. |
| lec05-s02-06 | Thanh "đã quét"; đổi nhãn "khởi tạo rỗng"; giấu "đã có: bỏ qua" và "danh sách: 6" tới lượt Lời giải | Chưa | Ở trạng thái cuối, S có 5 phần tử mà vẫn ghi "khởi tạo rỗng". |
| lec05-s02-07 | "(Python)" sau set/add | Chưa | |
| lec05-s02-08 | Hình bất biến; "danh sách không tra" | Chưa | |
| lec05-s02-09 | Lý do cho trường hợp xấu nhất | **Một phần** | Có thêm "so mọi chuỗi", chưa có "cùng mã băm" và phép nhân w × w × k. |
| lec05-s02-09 | Tách "tốt nhất = kỳ vọng" | Chưa | |
| lec05-s02-09 | Bộ nhớ: công thức trước, số sau | **Một phần** | Thêm "≈ 9ℓ", chưa thế 49 992 × 9. |
| lec05-s02-09 | Câu chuyển sang mạch 3 | Chưa | |
| lec05-s02-10 | Lời giải sau lượt bấm; ý (c) chạy thuật toán; dải hình vị trí 6 | Chưa | `mach.md` không có ⟨bấm⟩ nào trên trang này. |

Tóm lại: không đề xuất nào được làm trọn, 4 đề xuất làm một phần, khoảng 20 đề xuất chưa làm. Bốn chỗ đã sửa đều đúng hướng và gọn, nhưng chưa chạm tới gốc của vấn đề: mạch thiếu một bước Ý tưởng có hình.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Tình trạng |
|---|---|---|
| Bài toán | lec05-s01-06 | Đạt ở mạch 1. Mạch 2 không nhắc lại, kể cả trên trang tiêu đề lec05-s02-00. |
| Ví dụ | lec05-s01-07 | Đạt. Cặp abcdabd/abcxabd được dùng xuyên suốt mạch, rất tốt. |
| Ứng dụng | lec05-s01-08 | Đạt. Nêu một lần, mạch 2 không lặp lại. |
| Tính chất, có chứng minh | lec05-s02-02 → s02-04 | Đạt về thứ tự: quan sát → mệnh đề → ý tưởng chứng minh. Chứng minh nay đủ lý do. **Lệch nhẹ:** cả ba trang không có lượt bấm nào; bảng và hình Venn hiện cùng lúc. |
| **Ý tưởng** | một dòng đầu lec05-s02-05 | **Lệch, như lần trước.** Không có bước Ý tưởng riêng. Phương án đối chứng được nhắc ở bốn trang mà chưa trang nào trình bày. |
| Mã giả | lec05-s02-05 | Đạt. Một hàm, các bước có tên (khởi tạo, cắt cửa sổ, tra và chèn, trả tập) và được dùng lại ở lec05-s02-07 và s02-09. |
| Ví dụ chạy tay ngay sau, hiện dần | lec05-s02-06 | Đạt: 6 lớp hình, Lời giải ở lượt bấm 7. **Lệch nhỏ:** nhãn "đã có: bỏ qua" và "danh sách: 6 / tập: 5" thuộc lớp hình, nên đáp án lộ trước lượt Lời giải. |
| Cài đặt, không có mã | lec05-s02-07 | Đạt. |
| Đánh giá: bất biến | lec05-s02-08 | Đạt. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec05-s02-09 | **Lệch:** không gọi tên trường hợp tốt nhất; lý do của trường hợp xấu nhất mới có nửa; bộ nhớ chỉ có một con số. |
| Cải tiến | mạch 3 (TẠO-TẬP-MÃ) | Chấp nhận được. Thiếu một câu chuyển ở cuối lec05-s02-09. |
| Bài tập cuối mạch | lec05-s02-10 | **Lệch:** lời giải không hiện dần; bài chỉ luyện cận, không luyện thuật toán. |

---

## Vấn đề và đề xuất theo trang

Thứ tự ưu tiên:
1. Bước Ý tưởng và "danh sách".
2. Bài tập lec05-s02-10.
3. Bẫy "k nhỏ thì tốt" ở lec05-s02-03.
4. Hiện dần ở các trang tính chất.
5. Các chỗ nhỏ.

### 1. Thêm trang Ý tưởng, gộp lec05-s02-08 và lec05-s02-09 (khuyên dùng lần này)

Lần trước tôi khuyên sửa tại chỗ trên lec05-s02-05. Tác giả đã sửa theo hướng đó, nhưng chỉ thêm một vế câu, và kết quả cho thấy trang mã giả không đủ chỗ cho phương án đối chứng. Lần này tôi khuyên làm hẳn một trang.

**Trang mới "Ý tưởng: trượt cửa sổ, hỏi 'đã có chưa?'"**, đặt giữa lec05-s02-04 và lec05-s02-05.

*Đầu trang:* dải abcdabd với k = 2, khung j = 4 (ab) tô vàng. Chú thích: "Lượt j = 4: đã gặp ab, bc, cd, da. Giữ thế nào để biết ab đã có?"

*Ba hàng, mỗi hàng hiện ở một lượt bấm:*
1. **Danh sách nối vào cuối:** các hộp ab, bc, cd, da, rồi thêm một hộp ab tô đỏ. Nhãn: "không hỏi: ab hai lần, sai (6 phần tử, tập 5)".
2. **Danh sách có tra:** ab với bốn mũi tên tới bốn hộp. Nhãn: "đúng, nhưng lượt j so tới j chuỗi × k ký tự; cả tài liệu tới k·w(w−1)/2".
3. **Bảng băm:** ab → mã băm → một thùng chỉ chứa ab; các thùng khác chứa bc, cd, da. Nhãn: "băm k ký tự, chỉ so trong một thùng: O(k) kỳ vọng". Ghi chú nhỏ: "mọi chuỗi rơi vào một thùng thì quay về hàng 2: trường hợp xấu nhất".

*Lượt bấm thứ 4:* hai thanh cùng tỷ lệ cho tài liệu 50 000 ký tự, k = 9, 1 ns mỗi phép (mô hình "ký tự: một phép", như lec05-s02-09):
- Danh sách có tra: tới 9 × 49 992 × 49 991 / 2 ≈ 1,1·10¹⁰ phép, tức khoảng 11 giây mỗi tài liệu và khoảng 130 ngày cho kho 10⁶ tài liệu.
- Bảng băm: cắt, băm, so khoảng 3wk ≈ 1,35·10⁶ phép, tức khoảng 1,4 ms mỗi tài liệu và khoảng 23 phút cho cả kho.

Hai thanh này nối thẳng với các số đo của kho ở lec05-s01-05.

Trang này giải quyết cùng lúc bốn chỗ "không rút ra được":
- nghĩa của "danh sách";
- vì sao tra tốn O(k);
- O(w²k) từ đâu ra: xấu nhất chính là hàng 2;
- vì sao cần một thuật toán riêng.

Từ đây dùng thống nhất hai tên: "danh sách nối vào cuối" và "danh sách có tra".

**Trang gộp "Đánh giá: TẠO-TẬP-SHINGLE"**, thay cho lec05-s02-08 và lec05-s02-09. Hai trang này hiện mỗi trang chỉ dùng khoảng nửa diện tích, phần trên để trống vì nội dung được căn giữa theo chiều dọc. Mạch 3 (lec05-s03-09) cũng đã gộp bất biến với chi phí trên một trang.

- *Cột trái (lượt 1):* bất biến S = {D[i:i+k] : i < j}; ba dòng Khởi tạo, Duy trì, Kết thúc rút gọn; dòng "Danh sách nối vào cuối hỏng ở Duy trì: lượt j = 4, ab hai lần (lec05-s02-06)".
- *Cột phải (lượt 2):* bảng ba bước như hiện nay, rồi ba dòng:
  - "Tốt nhất = kỳ vọng: Θ(1+wk), vì lượt nào cũng cắt và băm đủ k ký tự."
  - "Xấu nhất: mọi chuỗi một thùng, thành danh sách có tra: w lượt × tới w chuỗi × k = O(w²k)."
  - "Bộ nhớ: tới w chuỗi × k byte = 49 992 × 9 = 449 928 byte ≈ 9ℓ; ít nhất k byte (D = aaa…a)."
- *Câu cuối (lượt 3):* "Gấp chín tài liệu, và ngắt dòng làm đổi tập → mạch 3."

Sửa đi kèm:
- **lec05-s02-05:** thay câu ý tưởng bằng "Ý tưởng (trang trước): bảng băm trả lời 'đã có chưa?'". Viết Giả thiết thành "tra và chèn O(k) kỳ vọng: băm k ký tự, so k ký tự trong một thùng".
- **lec05-s02-07:** đổi "danh sách: tra O(w)" thành "danh sách có tra: O(wk) mỗi lượt", cho khớp mô hình đếm theo ký tự ở lec05-s02-09. Thêm "(Python)" sau set/add.

### 2. lec05-s02-10 (bài tập)
- Đặt "Lời giải" sau một lượt bấm, mỗi hàng bảng hiện ở một lượt riêng.
- Thêm câu 3: "Chạy TẠO-TẬP-SHINGLE trên abcdabc, k = 2: lượt nào không chèn?" Đáp án: j = 4 (ab, có từ j = 0) và j = 5 (bc, có từ j = 1); |S| = 4.
- Viết dòng cuối thành hai lý do: "Vị trí 6 ở cuối chuỗi: chỉ 1 cửa sổ bị đổi, ít hơn k (lec05-s02-02); chuỗi mới đã có trong D nên hợp không thêm. Hai lý do làm SIM 4/5 lớn hơn cận 3/7 và 1/4." Bài tập này khi đó cũng là ví dụ cho câu "gần hai đầu chuỗi".

### 3. lec05-s02-03 (mệnh đề)
- **Chặn bẫy "k nhỏ thì tốt":** thêm dòng "Cận cao nhất ở k = 1, nhưng k = 1 hỏng chiều (2) (lec05-s01-07). Cận lo chiều (1); chọn k ở mạch 3."
- Viết liền mệnh đề "… thì SIM(A, A′) ≥ …". Chuyển dòng "Bảng: D = abcdabd, D′ = abcxabd, p = 3" thành tiêu đề của bảng bên phải. Hiện nay dòng này chen giữa giả thiết và kết luận, khiến sinh viên dễ tưởng cận chỉ áp dụng cho bảng. Chuyển đi cũng lấy được chỗ cho dòng trên.
- Hiện từng hàng bảng theo lượt bấm. Sau hàng k = 2 và 3, hiện "SIM = cận: cận chặt".
- Viết ghi chú k = 1 thành: "SIM 4/5 > 3/5 vì d còn ở vị trí 6: một chuỗi chỉ mất khi mọi lần xuất hiện đều bị đổi."
- Viết dòng Trực quan thành: "k = 9 (chọn ở mạch 3): |A| ≤ 50 000 − 9 + 1 = 49 992; nếu mọi cửa sổ khác nhau thì cận = 49 983/50 001 ≈ 0,9996."

### 4. lec05-s02-04 (ý tưởng chứng minh)
- Viết trọn bước 1: "Cửa sổ không chứa p giữ nguyên, nên chuỗi của nó vẫn thuộc A′. Vậy chuỗi chỉ có ở A nằm trong ≤ k cửa sổ chứa p."
- Hiện dần ba lượt: (1) vùng "chỉ ở A" cùng bước 1; (2) vùng "chỉ ở A′"; (3) hai đẳng thức và 3/7.
- Cho nhãn "giao: bỏ phần này" và "hợp: thêm phần này" chỉ vào cả vùng trăng khuyết, không chỉ vào ô da hay xa. Ghi rõ "Jaccard = 3/7" thay cho con số 3/7 đứng một mình.

### 5. lec05-s02-06 (chạy tay)
- Ở trạng thái cuối, đổi nhãn "khởi tạo rỗng" dưới hộp S thành "S sau lượt j = 5".
- Kéo thanh "đã quét" tới ô 6, hoặc đổi nhãn thành "vị trí bắt đầu đã xét".
- Ở lớp j = 4, chỉ hiện "ab ∈ S ?". Để nhãn "đã có: bỏ qua" và dòng "danh sách: 6 / tập: 5" sang lượt Lời giải.
- Thêm một chú thích nhỏ ở lớp j = 4: "trước lượt 4: S = cửa sổ 0…3". Trang Đánh giá sẽ nhắc lại đúng ảnh chụp này cho bất biến.

### 6. Các trang còn lại (nhỏ)
- **lec05-s02-02:** kẻ một dải dọc tô màu qua cột p = 3 ở cả hai hình. Cửa sổ nào cắt dải là cửa sổ bị đổi. Hiện k = 2 ở lượt 1, k = 3 ở lượt 2. Đổi tiêu đề thành "…chỉ chạm *tối đa* k cửa sổ". Viết câu cuối thành "Gần hai đầu chuỗi, ít hơn k: p = 6 chỉ chạm j = 5 (k = 2), gặp lại ở Bài tập 05.1."
- **lec05-s02-01:** dùng nửa dưới trang đang trống cho hình abab, k = 2: ba khung ab, ba, ab gom về {ab, ba}, chú thích "w = 3 cửa sổ, |S| = 2: cửa sổ trùng nên ≤"; thêm hàng baba → {ba, ab}. Ghi "w: số cửa sổ". Sửa dòng k = 1 thành "k = 1 là cách (A): ab, ba có Jaccard 1".
- **lec05-s02-00:** thêm dòng "Bài toán 1: tập nào cho bản gần trùng Jaccard lớn? → tập k-shingle, lập trong một lượt."

---

## Ngân sách trang (NT-DSFA-16)

- Thêm 1 trang: "Ý tưởng: trượt cửa sổ, hỏi 'đã có chưa?'", đặt giữa lec05-s02-04 và lec05-s02-05.
- Gộp 2 trang thành 1: lec05-s02-08 (Tính đúng) và lec05-s02-09 (Chi phí) thành "Đánh giá: TẠO-TẬP-SHINGLE".
- Mạch 2 vẫn 11 trang, tổng phần giảng vẫn 72. Mọi đề xuất khác đều sửa trên trang có sẵn.

---

## Chấm điểm

Điểm giữ nguyên so với lần trước. Bốn chỗ sửa đều đúng hướng, nhất là lý do ở bước 1 của lec05-s02-04. Nhưng mục Kể lại vẫn còn chỗ "không rút ra được":
- "danh sách" mang hai nghĩa ở lec05-s02-05 … s02-08;
- gốc của O(k), và một phần của O(w²k), ở lec05-s02-05 và s02-09;
- nguồn của k = 9 và giả thiết "mọi cửa sổ khác nhau" ở lec05-s02-03;
- vai trò của mệnh đề với chiều (1) ở lec05-s02-00 và s02-03.

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" vẫn dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
