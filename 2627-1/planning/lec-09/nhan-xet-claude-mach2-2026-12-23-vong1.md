# Nhận xét của Claude CLI (thay Codex): mạch 2 "Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 13 trang (lec09-s02-00, lec09-s02-01, lec09-s02-02, lec09-s02-03, lec09-s02-04, lec09-s02-05, lec09-s02-06, lec09-s02-07, lec09-s02-08, lec09-s02-09, lec09-s02-10, lec09-s02-11, lec09-s02-12).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm phần tử phân biệt: thuật toán Flajolet–Martin" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/2

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec09-s02-00, lec09-s02-01, lec09-s02-02, lec09-s02-03, lec09-s02-04, lec09-s02-05, lec09-s02-06, lec09-s02-07, lec09-s02-08, lec09-s02-09, lec09-s02-10, lec09-s02-11, lec09-s02-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 2, "Đếm phần tử phân biệt: thuật toán Flajolet–Martin" (lec09-s02-00 → lec09-s02-12)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 13 trang. Với kiến thức nền, sinh viên chỉ dùng những gì mạch 1 đã dạy.)*

### 1. Ý đồ của phần này

Cần đếm số phần tử khác nhau d trên một dòng dữ liệu mà không lưu toàn bộ. Nếu muốn thuật toán tất định luôn đúng thì có lúc phải giữ ít nhất |U| bit (lec09-s02-01, s02-02). Muốn tốn ít bộ nhớ hơn thì phải chấp nhận sai và dùng băm ngẫu nhiên. Flajolet–Martin chỉ giữ một số R, chiếm 7 bit. R là số bit 0 cuối dài nhất trong các giá trị băm, và thuật toán trả 2^R. Kết quả lệch quá λ lần với xác suất bị chặn. Phần này đi từ cận dưới, qua ý tưởng "đuôi dài thì hiếm", bổ đề kỳ vọng, mã giả, chạy tay, cài đặt, bất biến, định lý hai phía và chứng minh, tới ví dụ d = 1 000 và bài tập.

Những chỗ không rút ra được từ trang chiếu:
- **d là gì** và sai được đo thế nào: lec09-s02-01 dùng d mà không nhắc định nghĩa. Sinh viên phải nhớ từ mạch 1 rằng d = F₀, với dòng mười lăm phần tử thì d = 4. Cách đo sai "lệch λ lần" chỉ xuất hiện ở lec09-s02-09, trong khi đặc tả ở mạch 1 chỉ nói "sai quá mức cho trước".
- **|U| bit lớn cỡ nào**: không trang nào nối với con số IPv4 2³² bit = 512 MiB của mạch 1.
- **Vì sao phải dùng cả ngẫu nhiên** (lec09-s02-01): mệnh đề chỉ loại trường hợp "tất định và đúng tuyệt đối", nên câu "phải cho phép sai, băm ngẫu nhiên" là kết luận chưa được giải thích.

### 2. Từng phương pháp hoặc thuật toán

**a) Lập luận chuồng bồ câu (cận dưới, lec09-s02-02)**
- *Ý tưởng:* có nhiều tập con hơn số trạng thái, nên hai tập khác nhau phải chung một trạng thái.
- *Từng bước:* nếu bộ nhớ dưới |U| bit thì có ít hơn 2^|U| trạng thái, mà có tới 2^|U| tập con. Vậy có hai tập S ≠ S′ đưa thuật toán về cùng trạng thái. Nếu hai tập khác cỡ thì thuật toán đã sai ngay, vì cùng trạng thái chỉ trả được một đáp số. Nếu cùng cỡ thì đọc thêm một phần tử a có trong S nhưng không có trong S′: đáp số đúng của S giữ nguyên (2), của S′ tăng thêm 1 (3), nhưng thuật toán vẫn trả một số, nên sai ở một trong hai.
- *Vì sao giải được vấn đề:* nó cho thấy đếm đúng là quá đắt, nên cần một cách khác.
- Kể lại được đầy đủ nhờ hình.

**b) Flajolet–Martin**
- *Ý tưởng:* băm mỗi phần tử thành chuỗi bit, nhớ đuôi bit 0 dài nhất R, rồi đoán số phần tử khác nhau là 2^R.
- *Từng bước:* lúc đầu R = −1. Mỗi khi có phần tử đến, thuật toán băm nó, đếm số bit 0 ở cuối chuỗi băm, và giữ lại số lớn hơn giữa R cũ với số vừa đếm. Khi được hỏi, nó trả 0 nếu chưa gặp gì, ngược lại trả 2^R.
- *Vì sao giải được vấn đề:*
  1. Phần tử lặp lại cho cùng chuỗi băm và cùng đuôi, nên không làm R tăng. Sinh viên chỉ biết điều này sau khi chạy tay (lời giải ở lec09-s02-06) và ở lec09-s02-08, s02-12. **Trang ý tưởng lec09-s02-03 không nói điều này**, mà đây lại là lý do thuật toán đếm phần tử *phân biệt* chứ không đếm độ dài dòng.
  2. Mỗi khi đòi đuôi dài thêm một bậc thì số phần tử đạt được giảm còn một nửa, và bậc cao nhất còn phần tử nằm quanh log₂ d (lec09-s02-04).
- *Khác cách trước ở đâu:* đếm đúng phải nhớ phần tử nào đã gặp. FM quên hết danh tính và chỉ giữ một con số (lec09-s02-05).
- Những chỗ không rút ra được từ trang chiếu:
  - **Ngẫu nhiên nằm ở đâu.** Mã giả ghi "h chọn trước" (lec09-s02-05). Sinh viên không thấy h được rút ngẫu nhiên, nên không rõ xác suất trong định lý lấy theo cái gì (lec09-s02-09). Phải tự ghép từ câu "hạt giống cố định" ở lec09-s02-07.
  - **L là gì khi gặp lần đầu.** Ở lec09-s02-04, L xuất hiện trong 2^{L−ℓ}/2^L nhưng tới lec09-s02-05 mới có h: U → {0,1}^L. Trang lec09-s02-03 chỉ ghi "5 bit".
  - **h^{(1)} là gì.** Lec09-s02-03 không nói đó là hàm băm thứ nhất, giá trị cho sẵn, chạy trên dòng mười lăm phần tử. Dòng mười lăm phần tử cũng không có trên trang.

**c) ĐỘ-DÀI-ĐUÔI (thuật toán phụ)**
- Sinh viên kể được nó *trả gì*: số bit 0 cuối, hoặc L nếu chuỗi toàn 0.
- *Cách đếm* thì không rút ra được từ lec09-s02-05: thân hàm chỉ nhắc lại định nghĩa. Trang lec09-s02-07 lại tính chi phí "tốt nhất 1 bit, xấu nhất L bit", tức là ngầm có một vòng quét từ phải mà mã giả không hiện ra.

**d) Gộp hai dòng bằng max (lec09-s02-08)**
- Kể lại được: R của dòng hợp là max của hai R, vì max của hợp bằng max của các max.
- *Gộp để làm gì* (đếm trên nhiều máy, gộp theo ngày như PFMERGE ở mạch 1) thì không rút ra được từ trang chiếu.

**e) Chứng minh ngưỡng hai phía (lec09-s02-10)**
- *Ý tưởng:* ước lượng cao quá chỉ cần **một** phần tử có đuôi dài, nên cộng xác suất và được cận yếu 1/λ. Ước lượng thấp quá cần **mọi** phần tử đều có đuôi ngắn, nên nhân xác suất và được cận giảm theo hàm mũ.
- Kể lại được nhờ dòng "Trực quan".
- *Vì sao 2^{ℓ₂} ≤ 2d/λ* thì không rút ra được: trang thiếu bước ℓ₂ − 1 ≤ log₂(d/λ).

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| R = maxᵢ ρ(h(xᵢ)), ước lượng 2^R (s02-03) | ρ đếm số bit 0 cuối của chuỗi băm. R là giá trị lớn nhất của ρ trên cả dòng. 2^R là số phần tử khác nhau đoán được | Có |
| Pr[ρ(h(u)) ≥ ℓ] = 2^{L−ℓ}/2^L = 2^{−ℓ} (s02-04) | Mẫu là số chuỗi L bit. Tử là số chuỗi có ℓ bit cuối bằng 0. Tỉ số là xác suất có đuôi dài | **Một phần.** Trên trang không có chú thích nào cho tử 2^{L−ℓ} ("L−ℓ bit đầu tự do"), và L chưa được định nghĩa (lec09-s02-04) |
| E[#{i: ρ ≥ ℓ}] = d · 2^{−ℓ} (s02-04) | (1) số phần tử nhân (2) xác suất mỗi phần tử có đuôi dài, cho ra số phần tử có đuôi dài trung bình. Bảng d = 4 cho 4, 2, 1, 0,5 | Có. Nhưng trang không phân biệt hàng "đuôi ≥ ℓ" (một lần chạy với h^{(1)}) với hàng "kỳ vọng" (theo h ngẫu nhiên) |
| ⌈log₂(L+2)⌉ bit (s02-07) | R nhận L + 2 giá trị từ −1 đến L | Có |
| R = max_{u∈𝒮_r} ρ(h(u)) (s02-08) | R chỉ phụ thuộc *tập* phần tử đã gặp | Có. Nhưng trang không ghi hệ quả "nên lặp không ảnh hưởng" |
| Pr[R < ℓ] = (1 − 2^{−ℓ})^d (s02-09) | (1) xác suất một phần tử có đuôi ngắn, (2) cả d phần tử đều ngắn và độc lập nên lũy thừa d. R < ℓ nghĩa là mọi đuôi đều ngắn | Có |
| (a) ≤ 1/λ, (b) ≤ e^{−λ/2}, (c) ≥ 1 − 1/λ − e^{−λ/2} (s02-09) | Xác suất 2^R cao gấp λ lần, thấp đi λ lần, hoặc nằm giữa | Có. Lý do hai phía bất đối xứng chỉ có ở trang sau (s02-10) |
| d·2^{−ℓ₁} ≤ 1/λ và (1 − 2^{−ℓ₂})^d ≤ e^{−λ/2} (s02-10) | Như mục e) ở trên | **Một phần.** Bước 2^{ℓ₂} ≤ 2d/λ không có lời giải thích. Trang cũng không có số liệu của d = 1 000 để đối chiếu |
| Các cột của biểu đồ (s02-11) | Xác suất 2^R bằng từng lũy thừa của 2 | **Không rút ra được từ lec09-s02-11.** Trang không ghi cột được tính thế nào, ví dụ Pr[R < ℓ+1] − Pr[R < ℓ] |

**Những chỗ cần sửa trước hết:**
1. Trang ý tưởng (s02-03) thiếu lý do "lặp thì không đổi R".
2. Không thấy ngẫu nhiên vào từ đâu (s02-05, s02-09).
3. L chưa định nghĩa ở s02-04.
4. Thân ĐỘ-DÀI-ĐUÔI không có bước (s02-05).
5. Không nối được biểu đồ với công thức (s02-11).
6. Bài toán và thước đo sai không được nhắc lại (s02-01).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang hiện tại | Nhận xét |
|---|---|---|
| Bài toán | không có (dựa vào mạch 1, s01-08) | Chấp nhận được vì đặc tả chung ở mạch 1, nhưng thiếu một dòng nhắc lại cho F₀ và thước đo "λ lần" |
| Ví dụ | không có (dựa vào s01-06: d = 4) | Như trên |
| Ứng dụng | mạch 1, s01-10 | **Đúng quy tắc**: mạch 2 không nhắc lại |
| Tính chất bài toán và chứng minh | s02-01, s02-02 | Đúng vị trí. Nội dung ít mà trải trên hai trang |
| Ý tưởng | s02-03, s02-04 | Đúng vị trí, nhưng thiếu ý "lặp thì cùng băm". Câu "2x mod 32" (s02-03) đứng trước giả thiết băm lý tưởng mà nó minh họa (s02-04) |
| Mã giả có hàm con được đặt tên | s02-05 | Có hàm con và có gọi lại. Thân ĐỘ-DÀI-ĐUÔI không có bước. Thiếu bước rút h |
| Chạy tay ngay sau mã giả, hiện dần | s02-06 | Tốt, có 10 lượt bấm |
| Cài đặt (điểm cần lưu ý) | s02-07 | Trộn cài đặt với chi phí |
| Đánh giá: bất biến | s02-08 | Có khởi tạo và duy trì, **thiếu bước kết thúc** |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s02-07 (đứng **trước** bất biến) | **Lệch thứ tự.** Thiếu trường hợp trung bình và chi phí phép băm |
| Đánh giá: chất lượng ước lượng | s02-09, s02-10, s02-11 | Đủ. Ví dụ số đứng sau chứng minh, và số 0,020 lặp lại ở hai trang |
| Cải tiến | **không có trong mạch 2** (gộp ước lượng nằm ở s03-01 → s03-05) | **Lệch thứ tự**: bài tập cuối mạch đứng trước cải tiến, và không có câu dẫn sang |
| Bài tập cuối mạch | s02-12 | Có, nhưng lời giải hiện cùng lúc với câu hỏi. Câu hỏi trùng ý với lời giải ở s02-06 |

### Các chỗ lệch trình tự

1. **Không nhắc lại bài toán và ví dụ ở đầu mạch.** Lec09-s02-01 vào thẳng mệnh đề với d chưa được định nghĩa lại.
2. **Lec09-s02-03: câu "2x mod 32" nằm ở trang ý tưởng.** Nó là phản ví dụ cho giả thiết băm lý tưởng, mà giả thiết này mãi tới s02-04 mới nêu.
3. **Lec09-s02-05: mã giả chưa đủ bước.** ĐỘ-DÀI-ĐUÔI chỉ diễn đạt lại định nghĩa. Bước rút h ngẫu nhiên không có.
4. **Lec09-s02-07 tính chi phí trước bất biến (s02-08).** Thứ tự đúng là bất biến, rồi thời gian và bộ nhớ. Ngoài ra thiếu trường hợp trung bình: dưới mô hình băm lý tưởng, số bit phải xét kỳ vọng dưới 2.
5. **Bất biến ở lec09-s02-08 thiếu bước kết thúc**, tức hệ quả "R chỉ phụ thuộc tập phần tử phân biệt". Câu về phép gộp lại là một điểm cài đặt hoặc vai trò, nằm trên trang tính đúng.
6. **Không có cải tiến trong mạch.** Bài tập s02-12 đóng mạch trước khi cải tiến (trung vị của trung bình nhóm, mạch 3) xuất hiện. Câu "Năm hàm băm khác cho 4, 2, 8, 16, 4" là cầu nối ngầm, nhưng trang không nói nó để làm gì.
7. **Lec09-s02-12: lời giải không ẩn sau lượt bấm**, nên sinh viên không có thời gian tự nghĩ.

---

## Nhận xét và đề xuất theo trang

**lec09-s02-00.** Ổn. Câu dẫn "7 bit, đúng bậc độ lớn" hứa đúng những gì mạch sẽ chứng minh.

**lec09-s02-01 và s02-02 (gộp thành một trang).** Trang s02-01 chỉ có hai dòng, phần lớn mặt trang để trống. Đề xuất gộp vào s02-02 thành một trang "Đếm chính xác cần |U| bit" gồm:
- Dòng **Nhắc lại** (chỉ trỏ về mạch 1, không nêu lại ứng dụng): "d = F₀ = số phần tử khác nhau; dòng mười lăm phần tử: d = 4. IPv4: |U| = 2³² bit = 512 MiB (mạch 1)."
- Mệnh đề và hình S = {a, b}, S′ = {b, c} giữ nguyên.
- Câu kết sửa thành: "Muốn ít bộ nhớ hơn: chấp nhận sai **λ lần** với xác suất nhỏ, và chọn hàm băm ngẫu nhiên." Như vậy thước đo sai được nêu ngay từ đầu.

**lec09-s02-03 (trang ý tưởng, cần làm lại).** Đề xuất một hình hiện dần qua 4 lượt bấm:
1. Dòng mười lăm ô a b c b d a c d a b d c a a b, như ở s01-06.
2. Từ mỗi ô có một mũi tên xuống chuỗi băm của phần tử đó. Năm mũi tên của a cùng đổ vào **một** hộp "a ↦ 10110", tương tự với b, c, d. Chú thích: "15 vị trí, chỉ 4 chuỗi băm: lặp không tạo chuỗi mới."
3. Tô đuôi bit 0 của từng chuỗi (giữ cách tô hiện nay): ρ = 1, 0, 2, 0.
4. "R = 2, 2^R = 4 = d thật."

Bên phải hình đặt ô **Trực quan**: "Mỗi bit cuối như tung đồng xu. Đuôi ≥ ℓ nghĩa là ℓ lần ra 0 liên tiếp, xác suất 1/2^ℓ, nên phải có cỡ 2^ℓ phần tử *khác nhau* mới thấy được đuôi ℓ."

Ngoài ra, định nghĩa ngay trên trang này "h: U → {0,1}^L, ở đây L = 5, h^{(1)} là hàm thứ nhất trong ví dụ". Chuyển câu "2x mod 32" sang s02-04.

**lec09-s02-04.**
- Chú thích tử số: "2^{L−ℓ}: ℓ bit cuối cố định là 0, L − ℓ bit đầu tự do."
- Định nghĩa u₁, …, u_d là d phần tử khác nhau.
- Thay bảng bằng **hình tầng**, cùng số liệu. Tầng 0 có bốn chấm a b c d, tầng 1 có a c, tầng 2 có c, tầng 3 trống. Cạnh mỗi tầng ghi "kỳ vọng 4, 2, 1, 0,5", và tầng cao nhất còn chấm được đánh dấu R = 2. Ghi rõ hai nguồn: số chấm là kết quả **một lần chạy với h^{(1)}**, số ghi cạnh tầng là **kỳ vọng theo h ngẫu nhiên**.
- Thêm một cột tầng thu nhỏ cho d = 1 000: 1 000, 500, 250, …, khoảng 1 ở ℓ = 10, nên 2^R ≈ 1 024. Hình này nối thẳng sang biểu đồ ở s02-11.
- Đặt câu "Băm 2x mod 32 luôn chẵn: mọi chấm đều lên tầng 1, nên 2^R ≥ 2 dù d = 1" ngay dưới dòng giả thiết, làm lý do cho giả thiết đó.

**lec09-s02-05.**
- Sửa Đầu vào: "h rút ngẫu nhiên một lần **trước khi dòng bắt đầu**, rồi giữ cố định."
- Viết ĐỘ-DÀI-ĐUÔI thành các bước:
  `ℓ ← 0; trong khi ℓ < L và bit thứ ℓ của s (đếm từ phải, từ 0) bằng 0: ℓ ← ℓ + 1; trả ℓ`.
  Cách viết này bỏ được nhánh riêng cho 0^L và khớp với chi phí "tốt nhất 1, xấu nhất L" ở trang cài đặt.

**lec09-s02-06.** Tốt: câu hỏi có ba đáp án nhiễu, cột "d thật" để so, số liệu hiện dần. Chỉ cần chú thích các ô R có viền là "R tăng". Ở hàng 6–15 có thể ghi "lặp: a, c, d, a, b, d, c, a, a, b".

**lec09-s02-07 (chỉ giữ điểm cài đặt).** Gồm:
- hạt giống cố định;
- đo đuôi bằng lệnh đếm bit 0 cuối của bộ xử lý, nên O(1);
- phải lưu thêm mô tả h (hạt giống), điều mà s06-01 có nhắc ("chưa kể phần mô tả hàm băm");
- gộp hai máy bằng max(R′, R″), kèm chú thích "(PFMERGE, mạch 1)". Đây chỉ là trỏ về, không nêu lại ứng dụng.

Chuyển phần chi phí sang trang mới đặt sau bất biến (xem phần cấu trúc lại).

**lec09-s02-08.**
- Thêm bước **Kết thúc**: "R chỉ phụ thuộc tập 𝒮_r, nên 2^R là hàm của tập phần tử phân biệt; lặp lại không có tác dụng."
- Thêm hình **bậc thang**. Trục ngang là r = 0, …, 15; mỗi vị trí có một chấm ρ, chấm của phần tử lặp tô xám. Đường R đi −1 → 1 (r = 1) → 2 (r = 3) rồi nằm ngang.
- Viết lại câu cuối: "Nếu h rút lại mỗi lần gọi thì 15 vị trí cho 15 chuỗi mới: 2^R ước lượng r = 15, không phải d = 4."

**lec09-s02-09 (đặt sau biểu đồ, xem dưới).**
- Thay cột ví dụ bên phải (trùng với s02-11) bằng bảng nhỏ "cận và đúng, d = 1 000, λ = 4": cao ≤ 0,25 / đúng 0,217; thấp ≤ 0,135 / đúng 0,020; giữa ≥ 0,615 / đúng 0,763.
- Đưa dòng trực quan về hai phía bất đối xứng ("một đuôi dài: cộng; mọi đuôi ngắn: nhân") lên trang này.
- Nhãn (2) dưới chữ mũ d đang quá chật, khó đọc; nên tách ra.

**lec09-s02-10.**
- Thêm cột số cho d = 1 000, λ = 4: ℓ₁ = 12, d·2^{−12} ≈ 0,244 ≤ 0,25; ℓ₂ = 8, d·2^{−8} ≈ 3,9 ≥ 2, e^{−3,9} ≈ 0,020 ≤ e^{−2} ≈ 0,135.
- Thêm một dòng "ℓ₂ − 1 ≤ log₂(d/λ) ⇒ 2^{ℓ₂} ≤ 2d/λ".

**lec09-s02-11 (đưa lên trước s02-09).** Đây là hình mạnh nhất của mạch, nên dùng làm câu mở cho phần đánh giá: "Một lần chạy với d = 1 000 cho 2^R phân bố thế nào?"
- Thêm công thức cột: "cột 2^ℓ: (1 − 2^{−ℓ−1})^d − (1 − 2^{−ℓ})^d", ví dụ cột 512: 0,376 − 0,142 = 0,235.
- Khi định lý đứng sau, nó đọc thành "chặn hai đuôi của hình vừa thấy".

**lec09-s02-12.**
- Ẩn lời giải sau lượt bấm.
- Đổi câu hỏi để có giá trị luyện tập. Đề xuất: "Hai máy cùng h: R′ = 7, R″ = 9. Ước lượng số khách phân biệt cả ngày? Có bằng 2⁷ + 2⁹ không?" Lời giải: max = 9, cho 512. Không cộng vì khách trùng giữa hai máy, và phép max tự xử lý phần trùng đó.
- Câu cuối thành cầu nối cải tiến: "Sáu hàm băm (kể cả h^{(1)}) cho 4, 4, 2, 8, 16, 4 khi d = 4: một hàm có thể lệch 4 lần. Mạch 3 gộp nhiều hàm."
- Nếu tác giả muốn cải tiến nằm trong mạch đúng như NT-DSFA-14, có thể chuyển phần gộp ước lượng (s03-01 → s03-05) lên trước bài tập này. Thay đổi đó vượt khỏi phạm vi mạch đang chấm.

---

## Đề xuất cấu trúc lại và ngân sách trang (NT-DSFA-16)

Phần giảng hiện có đúng **72 trang** (mạch 1–6: 13 + 13 + 18 + 13 + 8 + 7), tức là đã chạm trần. Vì vậy mọi trang thêm phải được bù.

| Mới | Nội dung | Nguồn |
|---|---|---|
| 00 | Tiêu đề | s02-00 |
| 01 | Nhắc lại bài toán, mệnh đề, hình chuồng bồ câu | **gộp s02-01 và s02-02 (−1 trang)** |
| 02 | Ý tưởng: dòng → băm hội tụ → đuôi → R (4 lượt bấm) | s02-03, làm lại |
| 03 | Bổ đề và hình tầng, câu 2x mod 32 | s02-04 |
| 04 | Mã giả (rút h; vòng ĐỘ-DÀI-ĐUÔI) | s02-05 |
| 05 | Chạy tay | s02-06 |
| 06 | Cài đặt: hạt giống, đếm bit 0 cuối, lưu h, gộp | s02-07 (bỏ phần chi phí) |
| 07 | Tính đúng: bất biến (khởi tạo, duy trì, kết thúc) và hình bậc thang | s02-08 |
| 08 | **Chi phí** (bảng: bộ nhớ R 7 bit cộng hạt giống; đo đuôi tốt nhất 1, trung bình < 2, xấu nhất L bit; mỗi phần tử một phép băm; truy vấn và gộp O(1); so với 2³² bit) | **trang mới (+1), bù bằng trang gộp ở dòng 01** |
| 09 | Biểu đồ d = 1 000 (ví dụ mở đầu phần đánh giá) | s02-11, đưa lên |
| 10 | Định lý hai phía, bảng cận và đúng | s02-09 |
| 11 | Ý tưởng chứng minh, kèm cột số | s02-10 |
| 12 | Bài tập gộp hai máy và cầu nối sang mạch 3 | s02-12 |

Tổng vẫn là 13 trang. Phần giảng của cả bài giữ ở 72 trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
