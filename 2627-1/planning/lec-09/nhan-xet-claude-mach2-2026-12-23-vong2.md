# Nhận xét của Claude CLI (thay Codex): mạch 2 "Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 13 trang (lec09-s02-00, lec09-s02-01, lec09-s02-02, lec09-s02-03, lec09-s02-04, lec09-s02-05, lec09-s02-06, lec09-s02-07, lec09-s02-08, lec09-s02-09, lec09-s02-10, lec09-s02-11, lec09-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm phần tử phân biệt: thuật toán Flajolet–Martin" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sau chỉnh sửa: Mạch 2, "Đếm phần tử phân biệt: thuật toán Flajolet–Martin" (lec09-s02-00 → lec09-s02-12)

## Kể lại như sinh viên

*(Chỉ dựa vào 13 ảnh trang và chữ trên trang. Kiến thức nền chỉ lấy từ những gì mạch 1 đã dạy: F₀ = d, dòng mười lăm phần tử, đặc tả "lệch quá λ lần" ở s01-08, cận hợp và tính độc lập ở s01-02.)*

### 1. Ý đồ của phần này

Ta muốn đếm số phần tử khác nhau d = F₀ trên một dòng dữ liệu. Thuật toán tất định luôn trả đúng thì có lúc phải giữ ít nhất |U| bit, với IPv4 là 2³² bit (lec09-s02-01, s02-02). Muốn nhớ ít hơn thì phải chấp nhận sai và dùng băm ngẫu nhiên. Flajolet–Martin chỉ giữ một số R, tức đuôi bit 0 dài nhất của các giá trị băm, chiếm 7 bit, và trả 2^R. Với xác suất có cận, 2^R không lệch quá λ lần so với d. Phần này đi từ cận dưới, qua ý tưởng "đuôi dài thì hiếm", bổ đề kỳ vọng, mã giả, chạy tay, cài đặt, bất biến, định lý hai phía và chứng minh, rồi tới ví dụ d = 1 000 và bài tập.

Không rút ra được từ trang chiếu:
- **Sai được đo bằng gì** (lec09-s02-01): trang chỉ ghi "chấp nhận sai". Thước đo "lệch λ lần" tới lec09-s02-09 mới xuất hiện. Sinh viên phải tự nhớ s01-08.
- **Vì sao cần cả sai lẫn ngẫu nhiên** (lec09-s02-01): mệnh đề chỉ loại trường hợp "tất định và luôn đúng". Câu "chấp nhận sai, dùng băm ngẫu nhiên" là một lựa chọn của mạch, không phải hệ quả của mệnh đề. Trang nên nói rõ đó là lựa chọn.

### 2. Từng phương pháp hoặc thuật toán

**a) Lập luận chuồng bồ câu (lec09-s02-02)**
- *Ý tưởng:* có nhiều tập con hơn số trạng thái, nên hai tập khác nhau phải đưa thuật toán về cùng một trạng thái.
- *Từng bước:* dưới |U| bit thì có ít hơn 2^|U| trạng thái, mà có tới 2^|U| tập con. Vậy có S ≠ S′ cho cùng trạng thái σ. Nếu hai tập khác cỡ thì cùng trạng thái cho cùng đáp số, nên có một tập bị trả sai. Nếu cùng cỡ thì đọc thêm một phần tử a có trong S mà không có trong S′: đáp số đúng của hai dòng là 2 và 3, nhưng thuật toán chỉ trả một số.
- *Vì sao giải được vấn đề:* nó cho thấy đếm đúng quá đắt, nên phải đổi đặc tả.
- Kể lại được. Có một chỗ phải tự suy: hình chỉ ghi "đúng: 2" và "đúng: 3" mà không ghi dòng nào ứng với số nào. Sinh viên phải tự tính S ∪ {a} = {a, b} và S′ ∪ {a} = {a, b, c}.

**b) Flajolet–Martin (s02-03 → s02-06)**
- *Ý tưởng:* băm mỗi phần tử thành chuỗi bit, nhớ đuôi bit 0 dài nhất R, rồi đoán số phần tử khác nhau là 2^R.
- *Từng bước:* hàm băm h được rút ngẫu nhiên trước khi dòng bắt đầu. Lúc đầu R = −1. Mỗi phần tử đến thì được băm, đếm số bit 0 ở cuối bằng cách quét từ phải, rồi giữ số lớn hơn giữa R cũ và số vừa đếm. Khi có truy vấn, thuật toán trả 0 nếu chưa gặp gì, ngược lại trả 2^R.
- *Vì sao giải được vấn đề:*
  1. Phần tử lặp cho cùng chuỗi băm và cùng đuôi, nên không làm R tăng. Ghi chú "lặp lại: cùng ρ" ở s02-03 nay đã nói điều này ngay ở trang ý tưởng. Đây là một cải thiện.
  2. Đòi đuôi dài thêm một bậc thì số phần tử đạt được giảm một nửa. Bậc cao nhất còn phần tử nằm quanh log₂ d (s02-04, dòng "Trực quan", và hàng R = 2 được tô ở cột ℓ = 2).
- *Khác đếm đúng ở đâu:* thuật toán không nhớ phần tử nào đã gặp, chỉ giữ một con số.
- Không rút ra được từ trang chiếu:
  - **Vì sao đuôi ≥ ℓ có xác suất 2^{−ℓ}** (lec09-s02-04). Tử số 2^{L−ℓ} không có chú thích, và tiêu đề s02-03 ("cần cỡ 2^ℓ phần tử khác nhau") đứng trước lý do mà không có hình nào minh họa. Sinh viên chép được công thức nhưng không kể lại được trực giác "mỗi bit như tung đồng xu".
  - **u₁, …, u_d là gì** (lec09-s02-04). Trang không nói đó là d phần tử *khác nhau*, phân biệt với vị trí x_i ở s02-03. Đây lại chính là chỗ giải thích vì sao bổ đề nói về d mà không nói về độ dài dòng.
  - **L là gì khi gặp lần đầu** (lec09-s02-04). L xuất hiện trong "{0,1}^L" và 2^{L−ℓ}/2^L, nhưng tới s02-05 mới có h: U → {0,1}^L. Ở s02-03, sinh viên chỉ đếm được 5 ô.
  - **h ngẫu nhiên hay tất định.** S02-05 ghi "rút ngẫu nhiên trước", s02-12 ghi "h tất định", s02-07 ghi "hạt giống cố định" mà hạt giống chưa được định nghĩa. Sinh viên phải tự ghép thành "rút ngẫu nhiên một lần, rồi giữ cố định".
  - **Hàng 6–15 của bảng chạy tay** (lec09-s02-06). Hàng này ghi "lặp, cũ, ≤ 2", nhưng mạch 2 không có trang nào hiện dòng mười lăm phần tử. Muốn kiểm tra, sinh viên phải nhớ s01-06.

**c) ĐỘ-DÀI-ĐUÔI (thuật toán phụ, lec09-s02-05)**
- Nay kể lại được trọn vẹn: bắt đầu từ 0, nhìn bit cuối, gặp 0 thì tăng và nhìn bit kế bên trái, gặp 1 hoặc hết chuỗi thì dừng. Vòng lặp này khớp với chi phí "tốt nhất 1 bit, xấu nhất L bit" ở s02-07.

**d) Gộp hai dòng bằng max (lec09-s02-08)**
- Kể lại được: dữ liệu của hai máy hoặc hai ngày, băm cùng h, thì lấy max(R′, R″), vì max trên hợp bằng max của hai max. Cụm "hai máy, hai ngày" nay đã nói gộp để làm gì.

**e) Chứng minh ngưỡng hai phía (lec09-s02-10)**
- *Ý tưởng:* ước lượng cao quá chỉ cần **một** đuôi dài, nên cộng xác suất và được cận 1/λ. Ước lượng thấp quá cần **mọi** đuôi đều ngắn, nên nhân xác suất và được cận giảm theo hàm mũ.
- Kể lại được, kể cả bước 2^{ℓ₂−1} ≤ d/λ ⇒ 2^{ℓ₂} ≤ 2d/λ mới thêm vào.
- Còn thiếu: trang không có con số nào của d = 1 000, nên sinh viên không thấy ℓ₁ = 12 và ℓ₂ = 8 ứng với cột nào của biểu đồ ở trang sau.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| R = maxᵢ ρ(h(xᵢ)), ước lượng 2^R (s02-03) | ρ đếm số bit 0 ở cuối chuỗi băm. R là ρ lớn nhất trên cả dòng. 2^R là số phần tử khác nhau đoán được | Có |
| Pr[ρ(h(u)) ≥ ℓ] = 2^{L−ℓ}/2^L = 2^{−ℓ} (s02-04) | Mẫu là mọi chuỗi L bit. Tử là các chuỗi có ℓ bit cuối bằng 0. Tỉ số là xác suất một phần tử có đuôi dài | **Một phần.** Tử số không có chú thích, L chưa được định nghĩa (lec09-s02-04) |
| E[#{i: ρ ≥ ℓ}] = d · 2^{−ℓ} (s02-04) | (1) số phần tử nhân (2) xác suất đuôi dài, ra số phần tử có đuôi dài trung bình. Bảng d = 4 cho 4, 2, 1, 0,5, và tầng có kỳ vọng 1 trùng R = 2 | Có. Nhưng "d phần tử" là d phần tử *khác nhau* thì trang không nói |
| ⌈log₂(L+2)⌉ bit (s02-07) | R nhận L + 2 giá trị, từ −1 đến L | Có |
| R = max_{u∈𝒮_r} ρ(h(u)), 𝒮₄ = {a, b, c} (s02-08) | R chỉ phụ thuộc *tập* phần tử đã gặp. Ở r = 4, b lặp nên 𝒮₄ có 3 phần tử | Có. Hệ quả "nên 2^R chỉ phụ thuộc tập phần tử phân biệt" (bước kết thúc) không được ghi |
| Pr[R < ℓ] = (1 − 2^{−ℓ})^d (s02-09) | (1) xác suất một phần tử có đuôi ngắn hơn ℓ; (2) d phần tử độc lập nên mũ d. Ví dụ d = 1 000 cho 0,020 | Có. Riêng số 250 là d/λ thì trang không ghi |
| (a) ≤ 1/λ, (b) ≤ e^{−λ/2}, (c) ≥ 1 − 1/λ − e^{−λ/2} (s02-09) | Xác suất 2^R cao gấp λ lần, thấp đi λ lần, hoặc nằm giữa | Có |
| d·2^{−ℓ₁} ≤ 1/λ; (1 − 2^{−ℓ₂})^d ≤ e^{−λ/2} (s02-10) | Như mục e) | Có. Thiếu số liệu đối chiếu |
| Pr[R = ℓ] = Pr[R < ℓ+1] − Pr[R < ℓ] (s02-11) | Mỗi cột là xác suất R đúng bằng ℓ | **Một phần.** Trục ngang ghi 2^R (256, 512, …) chứ không ghi ℓ, nên sinh viên phải tự đổi "cột 512 ↔ ℓ = 9". Trang cũng không có cột nào được tính mẫu |

### Những chỗ cần sửa trước hết

1. Trực giác "đuôi ℓ có xác suất 2^{−ℓ}" chưa có trên mặt trang: tử 2^{L−ℓ} không chú thích, không có hình đồng xu (s02-03, s02-04).
2. u₁, …, u_d phải là d phần tử khác nhau, và L phải được định nghĩa trước khi dùng (s02-04).
3. Dòng mười lăm phần tử không có trên trang nào của mạch 2, nên hàng 6–15 của bảng chạy tay không kiểm tra được (s02-06).
4. h "rút ngẫu nhiên" và "tất định" cần được nối bằng một câu "rút một lần, giữ cố định (hạt giống)" (s02-05, s02-07, s02-12).
5. Trục biểu đồ chưa nối với ℓ, ℓ₁, ℓ₂ của định lý và chứng minh (s02-10, s02-11).

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|---|
| s02-01 | Nhắc lại d = F₀ | **Đã làm** | Mệnh đề ghi "d = F₀". Chưa có ví dụ d = 4 của dòng mười lăm phần tử |
| s02-01 | Nối với IPv4 2³² bit | **Đã làm** | Thiếu "512 MiB", con số làm sinh viên thấy được độ lớn |
| s02-01 | Nêu thước đo "lệch λ lần" | Chưa | Vẫn chỉ ghi "chấp nhận sai" |
| s02-01 + s02-02 | Gộp thành một trang (−1) | Chưa | S02-01 vẫn chỉ có hai dòng trên một trang trống. Đây là trang lãng phí nhất của mạch |
| s02-03 | Ghi rõ h^{(1)} là gì | **Một phần** | Có nhãn "h^{(1)}: hàm băm 1", nhưng chưa nói giá trị cho sẵn và L = 5 |
| s02-03 | Đưa lý do "lặp không đổi R" lên trang ý tưởng | **Một phần** | Có ghi chú xám "lặp lại: cùng ρ", nhưng nhỏ, không có hình nên dễ bị bỏ qua |
| s02-03 | Hình dòng mười lăm ô → bốn chuỗi băm; ô trực quan "tung đồng xu" | Chưa | Đây là đề xuất quan trọng nhất của lần trước về trực quan |
| s02-03 → s02-04 | Chuyển câu "2x mod 32" sang cạnh giả thiết băm lý tưởng | Chưa | Phản ví dụ vẫn đứng trước giả thiết mà nó minh họa |
| s02-04 | Chú thích tử 2^{L−ℓ}; u phân biệt; L | Chưa | |
| s02-04 | Hình tầng; tách "một lần chạy" với "kỳ vọng"; cột d = 1 000 | **Một phần** | Tác giả giữ bảng, tô cột ℓ = 2 và thêm hàng R = 2. Cách này nối tốt "kỳ vọng ≈ 1 ↔ R", rẻ mà hiệu quả. Hai nguồn số liệu vẫn chưa được gọi tên rõ |
| s02-05 | Đầu vào: h rút ngẫu nhiên | **Đã làm** | Thiếu "rồi giữ cố định" |
| s02-05 | Viết ĐỘ-DÀI-ĐUÔI thành vòng lặp | **Đã làm tốt** | Có chú thích "quét từ phải", điều kiện ℓ < L chặn chuỗi 0^L, khớp chi phí ở s02-07 |
| s02-06 | Chú thích ô viền "R tăng"; liệt kê hàng 6–15 | Chưa | |
| s02-07 | Tách cài đặt với chi phí; thêm lệnh đếm bit 0 cuối, lưu hạt giống | Chưa | Tiêu đề đổi thành "Cài đặt và chi phí", tức là hợp thức hóa việc trộn chứ chưa sửa |
| s02-08 | Bước kết thúc; hình bậc thang; câu cuối cụ thể | Chưa | Riêng câu gộp nay có "hai máy, hai ngày", đã nói vai trò |
| s02-09 | Đưa bảng cận và đúng lên; nhãn (2) dễ đọc | **Một phần / đã làm** | Nhãn (2) đặt lên trên, đọc được. Bảng cận và đúng được đặt ở s02-11 thay vì s02-09, chấp nhận được |
| s02-10 | Bước 2^{ℓ₂} ≤ 2d/λ | **Đã làm** | |
| s02-10 | Cột số cho d = 1 000 | Chưa | |
| s02-11 | Công thức cột | **Đã làm** | Dạng tổng quát. Chưa có cột nào tính mẫu, trục chưa ghi ℓ |
| s02-11 | Đưa biểu đồ lên trước định lý | Không làm | Tác giả giữ nó làm ví dụ kiểm chứng sau chứng minh. Cách này chấp nhận được nếu nối được ℓ₁, ℓ₂ (xem dưới) |
| s02-12 | Ẩn lời giải; đổi câu hỏi; cầu nối sang mạch 3 | Chưa | Trong `mach.md` trang này không có ⟨bấm⟩ nào |
| Cấu trúc | Chi phí sau bất biến, bù trang bằng gộp s02-01/02 | Chưa | |

**Tóm lại:** các sửa đổi tập trung vào độ chính xác của toán và mã giả, và làm tốt: vòng ĐỘ-DÀI-ĐUÔI, bước ℓ₂, công thức cột, nhãn (2), d = F₀. Các đề xuất về **trực quan** (hình ở s02-03 và s02-04, hình bậc thang ở s02-08), về **thứ tự** (chi phí, bất biến) và về **bài tập** hầu như chưa được làm. Vì vậy điểm trực quan và dẫn dắt chỉ nhích nhẹ.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang hiện tại | Nhận xét |
|---|---|---|
| Bài toán | s02-01 (chỉ "d = F₀") | Đặc tả đầy đủ ở s01-08 nên chấp nhận được, nhưng thiếu thước đo λ |
| Ví dụ | không có | Dòng mười lăm phần tử không xuất hiện ở mạch 2, trong khi s02-06 cần nó |
| Ứng dụng | mạch 1 (s01-10) | **Đúng quy tắc.** Câu gộp "hai máy, hai ngày" ở s02-08 chỉ là tính chất, không nhắc lại ứng dụng |
| Tính chất bài toán và chứng minh | s02-01, s02-02 | Đúng vị trí. Hình chưa hiện dần, s02-01 gần như trống |
| Ý tưởng | s02-03, s02-04 | Đúng vị trí. Câu "2x mod 32" đứng trước giả thiết; thiếu hình trực giác |
| Mã giả có hàm con được đặt tên | s02-05 | **Đạt** |
| Chạy tay ngay sau mã giả, hiện dần | s02-06 | Đạt, có 10 lượt bấm. Riêng hàng r = 4 (bấm 7) đã lộ R = 2 trước lời giải (bấm 8) |
| Cài đặt | s02-07 | Trộn với chi phí |
| Đánh giá: bất biến | s02-08 | Có khởi tạo và duy trì, **thiếu kết thúc** |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s02-07, **trước** bất biến | **Lệch thứ tự.** Thiếu trường hợp trung bình, chi phí mỗi phần tử (một phép băm) và bộ nhớ cho hạt giống |
| Đánh giá: chất lượng ước lượng | s02-09 → s02-11 | Đủ. Chứng minh chưa nối số với biểu đồ |
| Cải tiến | mạch 3 (s03-01 → s03-05) | **Lệch thứ tự**: bài tập đóng mạch trước khi có cải tiến |
| Bài tập cuối mạch | s02-12 | Lời giải không ẩn. Câu hỏi là lần thứ năm nhắc ý "lặp không đổi R" (s02-03, s02-06, s02-08, s02-12 và câu cuối s02-08 theo chiều ngược) |
| Hiện dần | chỉ s02-06 | Hình ở s02-02, s02-03 và biểu đồ ở s02-11 hiện cùng lúc |

### Các chỗ lệch trình tự còn lại

1. **lec09-s02-01:** không nhắc thước đo sai, không nhắc dòng ví dụ. Bản thân trang gần như trống.
2. **lec09-s02-03:** phản ví dụ "2x mod 32" đứng trước giả thiết băm lý tưởng (s02-04).
3. **lec09-s02-06:** câu hỏi bị trả lời bởi chính bảng trước khi có lượt bấm lời giải.
4. **lec09-s02-07 đứng trước s02-08:** chi phí đứng trước bất biến, và cài đặt trộn với chi phí.
5. **lec09-s02-08:** bất biến thiếu bước kết thúc.
6. **Cải tiến nằm ngoài mạch:** s02-12 đóng mạch, và câu "Năm hàm băm khác cho 4, 2, 8, 16, 4" không nói nó dẫn tới đâu.
7. **lec09-s02-12:** lời giải hiện cùng lúc với câu hỏi.

---

## Nhận xét và đề xuất theo trang

**lec09-s02-00.** Ổn.

**lec09-s02-01 và s02-02: gộp thành một trang "Đếm chính xác cần |U| bit" (−1 trang).**
- Dòng **Nhắc lại**: "d = F₀ = số phần tử khác nhau; dòng mười lăm phần tử: d = 4. IPv4: |U| = 2³², đếm đúng 512 MiB (s01-05)."
- Mệnh đề giữ nguyên, đặt ngay dưới.
- Hình hiện dần ba lượt:
  1. Hai hộp S = {a, b} và S′ = {b, c} cùng đổ vào σ.
  2. Mũi tên "đọc thêm a".
  3. Hai hộp kết quả ghi rõ "S ∪ {a} = {a, b}: đúng 2" và "S′ ∪ {a} = {a, b, c}: đúng 3", rồi dấu ✗ ở một trong hai nhánh.
- Câu kết: "Mạch này chọn: chấp nhận lệch quá λ lần với xác suất nhỏ, và rút hàm băm ngẫu nhiên."

**lec09-s02-03: làm lại hình trong cùng trang, hiện dần bốn lượt.**
1. Hàng trên là dòng mười lăm ô a b c b d a c d a b d c a a b, đánh số 1–15, thu nhỏ như ở s01-06.
2. Mũi tên từ mỗi ô đổ xuống lưới bit hiện có. Năm mũi tên của a cùng vào hàng "10110", tương tự với b, c, d. Chú thích thay cho ghi chú xám: "15 vị trí → 4 chuỗi băm: lặp không tạo chuỗi mới".
3. Tô đuôi bit 0 của từng chuỗi (giữ cách tô hiện nay): ρ = 1, 0, 2, 0; R = 2.
4. Ô **Trực quan** bên phải: "Băm lý tưởng: mỗi bit như tung đồng xu. Đuôi ≥ ℓ là ℓ lần ra 0 liên tiếp, xác suất 1/2^ℓ, nên cần cỡ 2^ℓ chuỗi *khác nhau* mới thấy được đuôi ℓ."

Ngoài ra:
- Nhãn trên lưới đổi thành "h^{(1)}: U → {0,1}^5, giá trị cho sẵn (L = 5)".
- Chuyển câu "2x mod 32" sang s02-04.

**lec09-s02-04.**
- Ngoặc dưới 2^{L−ℓ}: "ℓ bit cuối là 0, L − ℓ bit đầu tự do". Ngoặc dưới 2^L: "mọi chuỗi".
- Thêm vào dòng giả thiết: "u₁, …, u_d: **d phần tử khác nhau** (không phải d vị trí)".
- Ngay dưới giả thiết: "Không lý tưởng: 2x mod 32 luôn chẵn ⇒ mọi đuôi ≥ 1 ⇒ 2^R ≥ 2 dù d = 1".
- Đổi nhãn hai hàng của bảng thành "một lần chạy h^{(1)}: đuôi ≥ ℓ" và "trung bình theo h ngẫu nhiên: 4·2^{−ℓ}". Giữ cách tô cột ℓ = 2 và hàng R = 2 vì nó tốt.

**lec09-s02-05.** Đầu vào: "h rút ngẫu nhiên **một lần**, rồi giữ cố định suốt dòng". Câu này giải luôn mâu thuẫn bề ngoài với chữ "tất định" ở s02-12.

**lec09-s02-06.**
- Hàng r = 4: hiện x_r, băm, đuôi ở bấm 7; hiện R, ƯỚC-LƯỢNG-FM, d thật ở bấm 8 cùng lời giải. Như vậy câu hỏi mới có lúc để sinh viên tự nghĩ.
- Chú thích "ô viền: R tăng".
- Hàng 6–15: cột x_r ghi "a c d a b d c a a b", cột đuôi ghi "1 2 0 1 0 0 2 1 1 0", để sinh viên tự kiểm tra được.

**lec09-s02-07 (chỉ giữ cài đặt):**
- Rút h một lần, lưu hạt giống (seed) cùng R, không băm lại.
- Đo đuôi bằng lệnh đếm bit 0 cuối (trailing zeros) của bộ xử lý: một lệnh, thay cho vòng quét.
- L = 64 đủ cho mọi d ≤ 2^64; R cần 7 bit.
- Gộp máy hoặc ngày: max(R′, R″), **bắt buộc cùng hạt giống** (chuyển từ s02-08 sang).

Phần chi phí chuyển sang trang mới sau bất biến (xem cấu trúc lại).

**lec09-s02-08.**
- Thêm **Kết thúc**: "Khi truy vấn, R là max trên tập phần tử phân biệt, nên 2^R chỉ phụ thuộc d phần tử khác nhau. Đây chính là đại lượng bổ đề s02-04 phân tích."
- Hình **bậc thang**, thay cho dòng 𝒮₄ nếu thiếu chỗ:
  - Trục ngang r = 1…15. Mỗi vị trí một chấm ở độ cao ρ: 1, 0, 2, 0, 0, 1, 2, 0, 1, 0, 0, 2, 1, 1, 0.
  - Chấm của phần tử đã gặp tô xám.
  - Đường R bậc thang: −1 → 1 (r = 1) → 2 (r = 3), sau đó nằm ngang.
- Câu cuối viết cụ thể: "Nếu băm lại mỗi lần gọi, 15 vị trí cho 15 chuỗi mới, nên 2^R ước lượng r = 15, không phải d = 4."

**lec09-s02-09.** Ở ví dụ bên phải, ghi "d/λ = 250" trước "2^R ≤ 250". Phần còn lại ổn.

**lec09-s02-10.** Thêm số cho d = 1 000, λ = 4 vào khoảng trống dưới (a) và (b):
- (a): ℓ₁ = 12, d·2^{−12} ≈ 0,244 ≤ 0,25.
- (b): ℓ₂ = 8, d·2^{−8} ≈ 3,9 ≥ 2, nên e^{−3,9} ≈ 0,020 ≤ e^{−2} ≈ 0,135.

**lec09-s02-11.**
- Dưới mỗi nhãn 2^R thêm một hàng nhỏ "R = ≤7, 8, 9, 10, 11, 12, 13, ≥14".
- Vùng thấp ghi "R < ℓ₂ = 8", vùng cao ghi "R ≥ ℓ₁ = 12". Hai nhãn này nối thẳng chứng minh với hình.
- Tính mẫu một cột: "cột 512 (R = 9): (1 − 2^{−10})^{1 000} − (1 − 2^{−9})^{1 000} ≈ 0,376 − 0,142 = 0,235".
- Hiện dần ba lượt: các cột; hai vạch d/4, 4d và tổng ba vùng; hai dòng "Cận" và "Đúng".
- Đặt "Cột:" cùng dòng với công thức để công thức không sát chân trang.

**lec09-s02-12.**
- Ẩn lời giải sau một lượt bấm.
- Đổi câu hỏi, vì ý "lặp không đổi R" đã có bốn lần trước đó, và bài chạy tay với hàm băm mới đã có ở s07-06. Đề xuất: "Hai máy cùng hạt giống: R′ = 7, R″ = 9. Ước lượng số khách phân biệt cả ngày? Có phải 2⁷ + 2⁹?" Lời giải: max = 9, ước lượng 512. Không cộng vì khách trùng giữa hai máy, và max tự loại phần trùng.
- Câu cuối thành cầu nối: "Trên dòng d = 4: h^{(1)} cho 4; năm hàm khác cho 4, 2, 8, 16, 4. Một hàm có thể lệch 4 lần → mạch 3 gộp nhiều hàm." Câu này khớp với s03-00 và s03-03.

**Cải tiến.** Đúng NT-DSFA-14 thì s03-01 → s03-05 phải đứng trước bài tập này. Chuyển chúng sang mạch 2 không đổi tổng số trang (mạch 2 thêm 5, mạch 3 bớt 5) nhưng là quyết định cấu trúc của cả bài. Tối thiểu, cầu nối ở s02-12 phải nói rõ "cải tiến ở mạch 3".

---

## Cấu trúc lại và ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang**, đã chạm trần. Mọi trang thêm phải được bù.

| Mới | Nội dung | Nguồn |
|---|---|---|
| 00 | Tiêu đề | s02-00 |
| 01 | Nhắc lại, mệnh đề, hình chuồng bồ câu hiện dần | **gộp s02-01 và s02-02 (−1)** |
| 02 | Ý tưởng: dòng → băm hội tụ → đuôi → R, ô đồng xu (4 lượt) | s02-03, làm lại tại chỗ |
| 03 | Bổ đề có chú thích tử số, u phân biệt, câu 2x mod 32 | s02-04 |
| 04 | Mã giả | s02-05 |
| 05 | Chạy tay (tách lượt hàng r = 4) | s02-06 |
| 06 | Cài đặt: hạt giống, đếm bit 0 cuối, L = 64, gộp max | s02-07, bỏ phần chi phí |
| 07 | Tính đúng: khởi tạo, duy trì, kết thúc; hình bậc thang | s02-08 |
| 08 | **Chi phí** (xem bảng dưới) | **trang mới (+1), bù bằng dòng 01** |
| 09 | Định lý hai phía | s02-09 |
| 10 | Ý tưởng chứng minh, có số liệu | s02-10 |
| 11 | Biểu đồ có R, ℓ₁, ℓ₂, hiện dần | s02-11 |
| 12 | Bài tập gộp hai máy, cầu nối sang mạch 3 | s02-12 |

Trang 08, Chi phí, gồm:

| Đại lượng | Tốt nhất | Trung bình (băm lý tưởng) | Xấu nhất |
|---|---|---|---|
| Đo đuôi | 1 bit | 1 + ½ + ¼ + … = 2 − 2^{1−L} < 2 bit | L bit (0^L) |
| Mỗi phần tử | 1 phép băm + đo đuôi | | |
| Truy vấn, gộp | O(1) | | |
| Bộ nhớ | 7 bit + hạt giống, so với 2³² bit | | |

Mạch vẫn 13 trang, phần giảng giữ 72 trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
