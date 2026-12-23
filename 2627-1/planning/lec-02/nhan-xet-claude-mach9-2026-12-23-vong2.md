# Nhận xét của Claude CLI (thay Codex): mạch 9 "Bài tập trên lớp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 14 trang (lec02-s09-00, lec02-s09-01, lec02-s09-02, lec02-s09-03, lec02-s09-04, lec02-s09-05, lec02-s09-06, lec02-s09-07, lec02-s09-08, lec02-s09-09, lec02-s09-10, lec02-s09-11, lec02-s09-12, lec02-s09-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach9-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 9) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/9

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec02-s09-00, lec02-s09-01, lec02-s09-02, lec02-s09-03, lec02-s09-04, lec02-s09-05, lec02-s09-06, lec02-s09-07, lec02-s09-08, lec02-s09-09, lec02-s09-10, lec02-s09-11, lec02-s09-12, lec02-s09-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s09-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 9 "Bài tập trên lớp" (lec02-s09-00 … lec02-s09-13)

Tôi đã đọc 14 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`.

## Tóm tắt

So với lần trước, bản này tiến bộ rõ ở bốn điểm:
- **Thứ tự bài đã sửa** thành max → loại trùng → giá trị phân biệt → reducer phủ ô.
- **Có tám hình.** Ba hình chạy tay (s09-02, s09-07, s09-11) hiện theo ba lớp.
- **Ba chỗ sai nội dung đã được xử lý:** H = m, "Bổ đề 02.7", và T, T′ chưa định nghĩa.
- **"Cách sai" của 02.9(b) đã chuyển lên thành trang ý tưởng.**

Còn ba nhóm điểm yếu:
1. **Vẫn chưa có mã giả đầy đủ.** Tên hàm chỉ nằm trong một câu văn. Các hàm bao (gọi CÔNG-VIỆC-MAPREDUCE, xử lý tệp rỗng) không có, dù s09-03 và s09-11 đều nhắc tới chúng ("báo không có", "chương trình chính trả D = 0").
2. **Phần đánh giá còn mỏng.** Không có bất biến, thời gian hay lệch tải. Chưa nối với công thức Σₚ|𝒦(Zₚ)| ở s03-05.
3. **Bài học chính chưa nói ra.** Bài học là: phép nào thỏa giả thiết Combine, phép nào không, và khi không thì sửa thế nào. Mạch không so 02.6 với trung bình ở s03-07, dù dùng đúng dữ liệu [2,4] | [9]. Mạch cũng không giải thích vì sao 02.9(b) cần hai công việc mà không dùng một công việc với trạng thái là tập.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt trang mạch 9 và những gì mạch 1–8 đã dạy.)*

### 1. Ý đồ của phần này

"Phần này cho em ba phép thống kê: số lớn nhất, loại bản trùng, đếm giá trị phân biệt. Với mỗi phép, em thiết kế Map, Combine, Reduce và kiểm xem phép gộp có kết hợp, giao hoán không, tức là có đủ giả thiết của Combine ở mạch 3 không. Em cũng đếm số cặp H gửi đi. Max và phép hợp ∪ đủ giả thiết. Đếm phân biệt thì cộng số đếm của từng phần bị sai, nên phải loại trùng trước rồi đếm bằng một công việc thứ hai. Bài cuối chứng minh một reducer ngân sách q phủ được nhiều nhất q²/(4N²) ô, là bước đầu của cận dưới ρ ≥ 2N²/q."

Những chỗ không rút ra được:
- **Vì sao "thử giả thiết" lại quan trọng.** Trang không so với ví dụ phản chứng em đã gặp, là trung bình cục bộ cho 6 ≠ 5 (s03-07), dù 02.6 dùng đúng dữ liệu [2,4] | [9]. Phần này **không rút ra được từ trang chiếu (lec02-s09-00, lec02-s09-01)**.
- **Cận dưới đi tiếp thế nào sau bài 02.8.** Trang chỉ ghi "bước đầu". Trang không nói kết quả này được dùng ra sao, cũng không nói bước cuối chính là Bài tập 02.5 em đã làm ở s07-10. Phần này **không rút ra được từ trang chiếu (lec02-s09-12, lec02-s09-13)**.

### 2. Từng phương pháp

**a) Số lớn nhất (s09-01 → s09-03)**
- *Ý tưởng:* mọi số dùng chung khóa κ₀. Một reducer lấy max. Combine cũng lấy max nên chỉ còn một số mỗi tác vụ.
- *Từng bước* (hình s09-02):
  - Tác vụ 1 giữ [2,4] và phát hai cặp khóa κ₀. Tác vụ 2 giữ [9] và phát một cặp.
  - Combine ở tác vụ 1 chỉ giữ số 4, nên 3 cặp còn 2.
  - Hai cặp đi qua mạng về một reducer. Reducer nhận [4, 9] và phát 9.
- *Vì sao đúng:* max không phụ thuộc thứ tự, và max kết hợp, giao hoán (bảng s09-03).
- *Khác phương pháp trước:* em đoán là khác trung bình, vì max cục bộ gộp tiếp được còn trung bình cục bộ thì không. Ý này **không rút ra được từ trang chiếu (lec02-s09-02)**.
- *Tệp rỗng:* trang ghi "Reduce không chạy, báo không có". Ai báo, ở bước nào? **Không rút ra được từ trang chiếu (lec02-s09-03)**, vì không có hàm bao.
- *Hình s09-02:* mũi tên Combine đi từ thẻ (κ₀, 2) sang thẻ (κ₀, 4), còn thẻ (κ₀, 4) của Map không có mũi tên ra. Thoạt nhìn em tưởng "2 biến thành 4".

**b) Loại bản trùng (s09-04 → s09-07)**
- *Ý tưởng:* lấy chính bộ làm khóa. Các bản trùng dồn về cùng một reducer, và reducer chỉ phát một bản.
- *Từng bước* (hình s09-07):
  - Tác vụ 1 giữ (2,4,2) và phát ba cặp (2,{2}), (4,{4}), (2,{2}). Tác vụ 2 phát (4,{4}).
  - Combine chập hai bản 2 thành một, nên 4 cặp còn 3.
  - Khóa 2 nhận [{2}] và ra 2. Khóa 4 nhận [{4},{4}] từ hai tác vụ và ra 4.
- *Vì sao đúng:*
  - Hợp ∪ kết hợp, giao hoán (s09-05).
  - Loại trùng từng đoạn rồi hợp lại cho cùng kết quả với loại trùng cả dãy (hình s09-06: {2,4} ∪ {4} = {2,4}).
- *Khác max:* khóa là chính giá trị, nên có nhiều reducer, mỗi reducer một giá trị.
- *Chỗ không rút ra được:*
  - **lec02-s09-04:** "𝓕: tập hữu hạn khác rỗng". Em đọc thành "𝓕 là một tập", trong khi thực ra 𝓕 là họ các tập. Vì sao cần "khác rỗng" thì trang không nói.
  - **lec02-s09-06 ↔ lec02-s09-07:** hình s09-06 loại trùng cả dãy (2,4,2) gồm nhiều khóa. Ở s09-07, mỗi reducer chỉ thấy một khóa. "Loại từng đoạn" ứng với Combine ở từng tác vụ hay với gì khác? Trang không nói.
  - **lec02-s09-07:** chữ ghi Reduce phát (η, ⊕L), tức (η, {η}), nhưng ô đầu ra trong hình ghi 2 và 4. Em phải tự nhớ câu "(η, η), tức (η, {η})" ở s09-04.

**c) Tập giá trị phân biệt, câu (a) (s09-09)**
- *Ý tưởng:* giống 02.7, mỗi giá trị là một khóa.
- *Chạy tay:* bảng tĩnh cho khóa 2 (từ hai tác vụ) và khóa 4. Với ví dụ [2,4] | [2], Combine không bớt được cặp nào (H = n = 3). **Không rút ra được từ trang chiếu (lec02-s09-09)** Combine có tác dụng gì ở bài này.

**d) Số giá trị phân biệt, câu (b) (s09-10, s09-11)**
- *Ý tưởng:* cộng số đếm của từng phần thì sai vì giá trị chung giữa hai phần bị đếm hai lần (hình Venn: 2 + 1 = 3, trong khi đúng là 2). Vì vậy công việc 1 loại trùng trước, công việc 2 đổi mỗi giá trị thành (κ₀, 1) rồi cộng.
- *Từng bước* (hình s09-11): (2,2), (4,4) → (κ₀,1), (κ₀,1) → κ₀: [1,1] → (κ₀, 2).
- *Vì sao đúng:* sau công việc 1, mỗi giá trị còn đúng một cặp, nên tổng các số 1 bằng D.
- *Khác các bài trước:* có hai công việc nối nhau, giống nhân hai ma trận ở s07-06.
- *Chỗ không rút ra được:*
  - **lec02-s09-10:** vì sao không làm một công việc với trạng thái là tập, rồi Combine bằng ∪ như em vừa chứng minh ở 02.7?
  - **lec02-s09-11:** "chương trình chính" là gì, nằm ở đâu? Trang không có mã giả của nó.
  - **lec02-s09-11:** "số phần khác rỗng" ở dòng việc 2 là phần nào: phần của đầu vào hay của Y₁?
  - **lec02-s09-08 ↔ lec02-s09-11:** đề hỏi "số cặp đầu ra mỗi công việc", nhưng lời giải lại đưa bảng H, tức số cặp gửi.

**e) Reducer phủ nhiều ô nhất (s09-12, s09-13)**
- *Ý tưởng:* với cùng một ngân sách s + t, tích st lớn nhất khi chia đều.
- *Từng bước:*
  - Mỗi hàng trọn của A hay cột trọn của B tốn N giá trị, nên s + t ≤ q/N.
  - Hình lưới cho thấy 2 hàng và 3 cột phủ 6 ô.
  - Biểu đồ cột với s + t = 20: đỉnh 100 ở s = 10, chỉ còn 75 ở s = 5.
- *Vì sao cần:* là "bước đầu của cận dưới". Cận dưới dùng kết quả này thế nào thì **không rút ra được từ trang chiếu (lec02-s09-13)**.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| (κ₀, max L) (s09-02) | Mọi số chung một khóa. Reducer phát số lớn nhất trong danh sách nhận được. | Đủ. |
| Bảng H: n = 3; số phần khác rỗng: 2; 0 cặp (s09-03) | Không Combine thì mỗi số là một cặp qua mạng. Combine thì mỗi phần khác rỗng gửi một cặp. | Trang không nói Combine có thể không chạy (s03-01). Khi đó H nằm giữa 2 và n. Trang cũng không nối với Σₚ\|𝒦(Zₚ)\| ở s03-05. |
| Δ(η₁…η_λ) = ⊕({η₁},…,{η_λ}); Δ(**u**·**u**′) = Δ(**u**) ∪ Δ(**u**′) (s09-04, s09-06) | Tập các bộ khác nhau của một dãy là hợp các tập một phần tử. Loại trùng từng đoạn rồi hợp lại thì bằng loại trùng cả dãy. | Đủ, nhờ hình s09-06. Chỉ thiếu câu nối "từng đoạn = từng tác vụ". |
| Chuỗi ⟺ (s09-05) | Thuộc hợp nghĩa là thuộc tập này "hoặc" tập kia, mà phép "hoặc" đổi nhóm được. | Đủ. Hình ba vòng tròn tô cùng một màu không thêm thông tin. |
| Quy nạp ⊕ (s09-06) | Hợp λ − 1 tập đầu rồi thêm tập cuối. | Đủ. |
| D ≤ H ≤ n: 2 ≤ 3 ≤ 3 (s09-09) | D là số giá trị khác nhau, H là số cặp gửi, n là số số đầu vào. | Vì sao D ≤ H (mỗi giá trị phải có ít nhất một cặp) thì trang không nói. Khi nào H đạt mỗi cận thì **không rút ra được (lec02-s09-09)**. Ví dụ chỉ cho thấy dấu bằng ở cận trên. |
| \|T ∪ T′\| < \|T\| + \|T′\| (s09-10) | T, T′ là tập giá trị của phần 1, phần 2 (nhãn trên hình). Có giá trị chung thì cộng số đếm bị thừa. | Đủ. |
| Bảng H hai công việc (s09-11) | Công việc 1 gửi tối đa n cặp. Công việc 2 gửi D cặp. | Ô "≤ n" thiếu cận dưới. Ô "số phần khác rỗng" không rõ là phần của công việc nào. |
| st = (ν² − (s−t)²)/4 (s09-13) | Số ô bằng một phần tư bình phương tổng, trừ đi phần phạt do s và t lệch nhau. | Hình không chỉ ra phần phạt: 75 = 100 − 25 (ở s = 5, (s−t)²/4 = 25). Em phải tự tính. Ký hiệu ν dễ đọc nhầm thành v. |
| st ≤ q²/(4N²); s + t ≤ 20 (s09-13) | Mỗi reducer phủ nhiều nhất 100 ô khi N = 1000, q = 2·10⁴. | Cột 100 không được ghi là "= q²/(4N²)". Bước đi tiếp tới ρ ≥ 2N²/q **không rút ra được (lec02-s09-13)**. |

---

## Các đề xuất lần trước: đã làm gì, tốt đến đâu

| # | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Thêm hình, chạy tay hiện dần | **Đã làm tốt** | Có 8 hình. Ba hình chạy tay có ba lớp và cùng một khung bốn cột (phần → Map → Combine → Reduce), có nhãn "3 còn 2 cặp", "4 còn 3 cặp". Riêng s09-09 vẫn là bảng tĩnh. Mũi tên Combine ở s09-02 không nhất quán với s09-07 (xem lỗi 3). |
| 2 | Mã giả có tên hàm, có hàm bao | **Mới làm một phần** | Đã có tên hàm (MAP-KHÓA-CHUNG, REDUCE-LỚN-NHẤT, MAP-BỘ-LÀM-KHÓA, REDUCE-LOẠI-TRÙNG, MAP-ĐẾM-MỘT) trong câu văn và ở đầu cột hình. Chưa có khối mã giả, chưa có hàm bao SỐ-LỚN-NHẤT hay ĐẾM-PHÂN-BIỆT. |
| 3 | Sắp lại thứ tự bài | **Đã làm** | Trang mở đầu, dòng từ khóa và thứ tự trình chiếu nay khớp nhau. |
| 4 | Sửa "H = m" (s09-03) | **Đã làm, còn thiếu một ý** | Đã sửa thành "số phần khác rỗng: 2". Chưa nói đây là cận dưới, chỉ đạt khi Combine chạy ở mọi tác vụ. |
| 5 | Sửa "tệp rỗng: D = 0" (s09-11) | **Mới làm một phần** | Đã thêm "chương trình chính trả D = 0", nhưng trang không có chương trình chính. s09-03 cũng ghi "báo không có" mà không nói ai báo. |
| 6 | φ đồng nhất; Map tự đổi (η, η) thành (η, {η}) | **Mới làm một phần** | s09-04 đã thêm "tức (η, {η})". Chữ ở s09-07 vẫn ghi Reduce phát (η, ⊕L), trong khi hình ghi đầu ra 2, 4. |
| 7 | "Bổ đề 02.7" (s09-06) | **Đã làm tốt** | Nay ghi "Câu (a) và bổ đề gộp tùy thứ tự". |
| 8 | T, T′ chưa định nghĩa (02.9b) | **Đã làm** | Nhãn "phần 1: [2, 4]", "phần 2: [2]" trên hình Venn đã đủ. |
| 9 | Đổi ví dụ 02.9 thành [2,4,2] \| [4] | **Chưa làm** | Với [2,4] \| [2], Combine ở câu (a) không có tác dụng. |
| 10 | Đổi ký hiệu ν | **Chưa làm** | |
| 11 | Viết rõ đề "(b) … số cặp đầu ra" | **Mới làm một phần** | Đã viết lại, nhưng đề hỏi "số cặp đầu ra" mà lời giải trả H. |
| 12 | Câu dẫn đường ở trang mở đầu | **Mới làm một phần** | Câu mới "Ba thống kê thử giả thiết của Combine" đã đúng tinh thần. Nhưng đây là câu khẳng định chứ không phải câu hỏi, và không có hình đối chiếu. |
| 13 | Dữ liệu mẫu ngay trong câu hỏi | **Mới làm một phần** | Đã thêm cho 02.6 và 02.9. 02.7 (s09-04) vẫn chưa có. |
| 14 | Đưa "cách sai" lên làm trang ý tưởng | **Đã làm tốt** | s09-10 đặt đúng chỗ, hình Venn rõ. |
| 15 | Bảng bất biến kiểu s03-04 | **Chưa làm** | |
| 16 | Thời gian pha, lệch tải | **Chưa làm** | |
| 17 | Phương án một công việc với trạng thái là tập | **Chưa làm** | Đây là chỗ mấu chốt của ý đồ "thử giả thiết". |
| 18 | 02.8: vai trò, hình lưới, biểu đồ cột | **Phần lớn đã làm** | Đã có dòng vai trò, lưới 6 × 6 và biểu đồ cột. Còn thiếu dòng kết luận số H ≥ 2·10⁸ và phần nối với s07-04, s07-10. |
| 19 | Gộp s09-05 với s09-06 | **Chưa làm** | Vẫn 14 trang. Tác giả giữ hai trang và thêm hình cho mỗi trang. |
| 20 | Nối D ≤ H với Σₚ\|𝒦(Zₚ)\| (s03-05), nêu tốt nhất và xấu nhất | **Mới làm một phần** | Đã có "D ≤ H ≤ n" kèm số liệu, nhưng chưa có Σₚ\|𝒦(Zₚ)\|, chưa nêu tốt nhất và xấu nhất. |
| 21 | Đối chiếu max với trung bình (cùng dữ liệu) | **Chưa làm** | |

---

## Đối chiếu trình tự của tác giả (NT-DSFA-14)

Mạch 9 là mạch bài tập. Vì vậy mỗi bài thiết kế nên đi vòng rút gọn: **bài toán + ví dụ → ý tưởng → mã giả → chạy tay → đánh giá**. Bài 02.8 đi theo dạng "tính chất có chứng minh". Không cần thêm ứng dụng, vì ứng dụng đã nêu một lần ở mạch 1 (s01-11). Mạch 9 không thêm ứng dụng nào, như vậy là đúng quy tắc.

| # | Chỗ lệch | Trang |
|---|---|---|
| 1 | **Thiếu bước ý tưởng ở 02.6 và 02.9(a).** Lời giải nhảy thẳng vào tên hàm. Câu ý tưởng (ví dụ "max cục bộ gộp tiếp được, khác trung bình cục bộ") không xuất hiện. | s09-02, s09-09 |
| 2 | **Mã giả chưa đủ bước.** Chỉ có một câu nêu tên hàm. Không có hàm bao gọi CÔNG-VIỆC-MAPREDUCE như s03-08 hay s04-03. Không có hàm bao hai công việc theo mẫu s07-06. Thân REDUCE-LỚN-NHẤT và REDUCE-LOẠI-TRÙNG không viết ra. | s09-02, s09-07, s09-10 |
| 3 | **02.9(b) đặt đánh giá trước chạy tay.** Trên s09-11, dòng tệp rỗng và bảng H đứng trên hình chạy tay. Mã giả của (b) chỉ là nửa câu cuối của trang ý tưởng s09-10. | s09-10, s09-11 |
| 4 | **02.9(a) chạy tay bằng bảng tĩnh.** Không có lớp hiện dần. Hình s09-07 dùng được nguyên vẹn lại không được dùng. | s09-09 |
| 5 | **Đánh giá thiếu bất biến.** Mạch không nêu bất biến của mạch 3 ("⊕ các giá trị chờ gửi của mỗi khóa không đổi", s03-04, s08-03) cho bài nào. | s09-03, s09-07, s09-11 |
| 6 | **Đánh giá thiếu thời gian, bộ nhớ, tốt nhất và xấu nhất.** Thiếu ba ý: (i) 02.6 không Combine thì một reducer phải so n − 1 lần, tức lệch tải đã học ở s02-10; (ii) 02.9(a) có H tốt nhất bằng D, xấu nhất bằng n; (iii) công việc 2 chỉ có một reducer. | s09-03, s09-09, s09-11 |
| 7 | **Thiếu phương án thay thế (cải tiến) theo vòng rút gọn** cho 02.9(b). Phương án đó là một công việc với trạng thái là tập: Map phát (κ₀, {a}), Combine bằng ∪, Reduce đếm. Phương án này cho thấy vì sao hai công việc là lựa chọn hợp lý: tập có thể lớn tới D phần tử, vượt kích thước reducer. | s09-10 |
| 8 | **02.7 chưa có ví dụ ở trang bài toán.** Dữ liệu (2,4,2) \| (4) xuất hiện lần đầu ở s09-06. | s09-04 |
| 9 | **02.7 đi đúng trình tự tính chất → thiết kế.** Tính chất (a), (b) có chứng minh, rồi mới tới thiết kế và chạy tay (c). Chỉ thiếu bước đánh giá, nhưng đề không hỏi nên chấp nhận được. | s09-04 → s09-07 |
| 10 | **02.8 đứng sau Bài tập 02.5 (s07-10) nhưng lại là "bước đầu".** Sinh viên làm bước cuối trước, bước đầu sau, mà trang không nối hai bước. | s09-12, s09-13 |

---

## Lỗi và chỗ không nhất quán còn lại (sửa trước)

1. **lec02-s09-03 và lec02-s09-11: tệp rỗng.** Cả hai trang đều nhắc một bước bao ngoài ("báo không có", "chương trình chính trả D = 0") nhưng bước này không có trên trang chiếu nào. Cách sửa là thêm hàm bao vào mã giả (xem đề xuất).
2. **lec02-s09-03, dòng "có Combine: số phần khác rỗng: 2".** Combine được gọi 0, 1 hay nhiều lần (s03-01), nên H chỉ ≥ 2. Nên ghi: "từ Σₚ|𝒦(Zₚ)| = số phần khác rỗng = 2 (Combine chạy ở mọi tác vụ) tới n = 3". Ô "≤ n" ở s09-11 cũng nên sửa tương tự.
3. **lec02-s09-02: hình Combine.** Mũi tên đi từ thẻ (κ₀, 2) sang thẻ (κ₀, 4) đậm, còn thẻ (κ₀, 4) của Map không có mũi tên ra. Cần cho hai mũi tên cùng hội tụ vào thẻ (κ₀, 4) đậm, giống cách vẽ ở s09-07.
4. **lec02-s09-07: Reduce phát (η, ⊕L) = (η, {η}), nhưng ô đầu ra trong hình ghi 2, 4.** Cần nói rõ η và {η} được xem là một ("phần tử duy nhất của ⊕L"). Đó chính là bước φ ở s03-04. Cũng nên thêm điểm cài đặt: "Combine phải phát cùng kiểu với Map, nên Map phát {η}".
5. **lec02-s09-04: "𝓕: tập hữu hạn khác rỗng".** Nên sửa thành "𝓕: họ các tập hữu hạn khác rỗng gồm các bộ; khác rỗng vì danh sách L của Reduce khác rỗng (s02-04)".
6. **lec02-s09-08 ↔ lec02-s09-11.** Đề hỏi "số cặp đầu ra mỗi công việc" nhưng lời giải đưa H. Cách sửa: đề hỏi H, hoặc thêm dòng "đầu ra: việc 1 phát D cặp, việc 2 phát 1 cặp (0 cặp khi n = 0)".
7. **lec02-s09-11, "số phần khác rỗng".** Cần ghi "của Y₁, ≤ min(m, D)".
8. **lec02-s09-13: ký hiệu ν** dễ đọc nhầm thành v (véc-tơ ở mạch 4–5). Nên đổi thành σ hoặc viết thẳng s + t.

---

## Đề xuất trình bày (theo trang)

### lec02-s09-00: trang mở đầu
- Đổi câu khẳng định thành câu hỏi dẫn đường: **"Phép gộp nào cho Combine dùng được ngay; phép nào phải đổi khóa hay thêm một công việc?"**
- Dòng từ khóa ghi kèm câu trả lời ngắn: "số lớn nhất: gộp ngay · loại bản trùng: khóa là giá trị · giá trị phân biệt: hai công việc · reducer phủ ô: bước đầu cận dưới".

### Bài 02.6: số lớn nhất (s09-01 → s09-03)

**s09-01:** thêm câu hỏi trắc nghiệm theo kiểu s03-06, hiện ở lượt bấm 1:
- *"Cùng dữ liệu [2,4] | [9] như trung bình ở s03-06. Mỗi tác vụ gửi max cục bộ, Reduce lấy max: ra? (A) 9 (B) 4 (C) 6,5."*
- Đáp án (A) ở s09-02, kèm một dòng: *"Trung bình cục bộ 3, 9 → 6 ≠ 5; max cục bộ 4, 9 → 9: max không cần trạng thái thêm."*

Câu hỏi này giúp sinh viên tự nói ra ý đồ "thử giả thiết".

**s09-02:** thay câu "Lời giải" bằng một dải mã giả ba ô nhỏ, đặt trên hình. Đưa tiêu đề lên cao để có chỗ, hình thu còn khoảng 70% chiều cao.
- `SỐ-LỚN-NHẤT(X, m, r, h)`
  1. Y ← CÔNG-VIỆC-MAPREDUCE(X, MAP-KHÓA-CHUNG, REDUCE-LỚN-NHẤT, m, r, h) ▷ COMBINE là REDUCE-LỚN-NHẤT
  2. nếu Y rỗng: trả "không có" ▷ tệp rỗng
  3. trả giá trị của cặp duy nhất trong Y ▷ bỏ khóa
- `MAP-KHÓA-CHUNG(i, aᵢ)`: 1. phát (κ₀, aᵢ)
- `REDUCE-LỚN-NHẤT(κ₀, L)` ▷ L khác rỗng
  1. lớn ← phần tử đầu
  2. với mỗi x còn lại: lớn ← max(lớn, x)
  3. phát (κ₀, lớn)

Hình giữ ba lớp như hiện tại, sửa mũi tên Combine như lỗi 3. Lớp 3 có thể thêm một nhánh mờ phía dưới: "nếu là trung bình: (κ₀, 3), (κ₀, 9) → 6 ≠ 5", tô xám, nhãn "sai: chia quá sớm (s03-07)".

**s09-03:** trang còn nửa trống. Thêm hai dòng vào bảng và sửa cột H:
- Dòng **bất biến**, theo mẫu s03-04: "max các giá trị chờ gửi của κ₀ luôn bằng max cả tệp: [2,4], [9] → [4], [9] → 9".
- Cột H, dòng có Combine: "Σₚ|𝒦(Zₚ)| = số phần khác rỗng = 2 (mỗi phần một khóa), tới n nếu Combine không chạy". Cách ghi này nối thẳng với hàng "tốt nhất: m" ở s03-05.
- Dòng **thời gian**: "không Combine: một reducer so n − 1 lần, lệch tải (s02-10); có Combine: (n/m − 1) + (m − 1) lần so, như phép cộng".
- Dòng tệp rỗng: "Y rỗng → dòng 2 của SỐ-LỚN-NHẤT".

### Bài 02.7: loại bản trùng (s09-04 → s09-07, từ 4 trang còn 3)

**s09-04:**
- Sửa định nghĩa 𝓕 như lỗi 5.
- Thêm "ví dụ (2,4,2) | (4)" ngay trong câu hỏi.

**Gộp s09-05 và s09-06 thành một trang**, bớt được một trang:
- **Bên trái:**
  - (a) thu gọn còn một dòng: "x ∈ T ∪ T′ ⟺ x ∈ T ∨ x ∈ T′; ∨ kết hợp, giao hoán nên ∪ cũng vậy".
  - (b) quy nạp giữ nguyên hai dòng.
  - Giữ câu "Câu (a) và bổ đề gộp tùy thứ tự …".
- **Bên phải:** giữ hình s09-06, vì hình này có số cụ thể. Đổi hai nhãn:
  - "loại từng đoạn" → "**loại ở từng tác vụ (Combine), rồi hợp (Reduce)**";
  - "loại cả dãy" → "**không Combine: Reduce nhận cả dãy**".

  Thêm chú thích nhỏ: "nhìn mọi khóa cùng lúc; mỗi reducer chỉ thấy một khóa (trang sau)".
- **Bỏ hình ba vòng tròn.** Ba vòng tô cùng một màu, vùng hợp hiển nhiên như nhau, nên hình không thêm thông tin so với dòng logic.

**s09-07:**
- Thay câu lời giải bằng mã giả ngắn:
  - `LOẠI-TRÙNG`: gọi CÔNG-VIỆC-MAPREDUCE(X, MAP-BỘ-LÀM-KHÓA, REDUCE-LOẠI-TRÙNG, m, r, h) ▷ COMBINE là REDUCE-LOẠI-TRÙNG
  - `MAP-BỘ-LÀM-KHÓA(i, η)`: 1. phát (η, {η}) ▷ Combine phải phát cùng kiểu với Map
  - `REDUCE-LOẠI-TRÙNG(η, L)`: 1. T ← ⊕L ▷ = {η} theo (b) 2. phát (η, T) ▷ {η} viết gọn là η
- Trong hình, ô đầu ra ghi "{2}, tức 2" và "{4}, tức 4".
- Thêm nhãn dưới cột Reduce: "D = 2 khóa: 2 lần gọi".

### Bài 02.9: giá trị phân biệt (s09-08 → s09-11, từ 4 trang lên 5, nhờ trang bớt được ở 02.7)

**s09-08:**
- Đổi ví dụ thành **[2,4,2] | [4]**, cùng dữ liệu với 02.7, có n = 4, D = 2. Ví dụ này cho thấy được cả hai hiện tượng:
  - Combine có tác dụng: 4 cặp còn 3.
  - Có giá trị chung giữa hai phần: số 4, nên 2 + 1 = 3 ≠ 2.
- Sửa câu (b) như lỗi 6.

**s09-09, câu (a):**
- Bỏ bảng tĩnh. Thay bằng: "(a) là 02.7 với bộ là số nguyên: cùng mã giả, cùng hình chạy tay s09-07". Có thể chèn lại hình s09-07 thu nhỏ.
- Phần trống dùng cho một **hình trục số** cùng kiểu với s04-06 (tốt nhất / ví dụ / xấu nhất):
  - trục từ 0 tới 4;
  - chấm D = 2, nhãn "tốt nhất: mỗi giá trị chỉ ở một phần";
  - chấm H = 3, nhãn "ví dụ, Combine đủ: Σₚ|𝒦(Zₚ)| = 2 + 1";
  - chấm n = 4, nhãn "không Combine, hay xấu nhất: không phần nào có số lặp".

  Dòng công thức sửa thành **D ≤ Σₚ|𝒦(Zₚ)| ≤ H ≤ n: 2 ≤ 3 ≤ 3 ≤ 4**. Khi đó sinh viên thấy được cả ba mức khác nhau, và thấy chỗ nối với s03-05.

**s09-10, ý tưởng (b):**
- Mở trang bằng câu hỏi trắc nghiệm, đáp án hiện ở lượt bấm 1: *"Mỗi phần gửi số giá trị phân biệt của mình, Reduce cộng: ra? (A) 2 (B) 3 (C) 4"*. Đáp án là (B).
- Hình Venn theo dữ liệu mới:
  - vòng trái T = {2, 4}, nhãn "phần 1: [2,4,2]";
  - vòng phải T′ = {4}, nhãn "phần 2: [4]";
  - số 4 nằm ở phần giao, nhãn "4 đếm hai lần".
- Lượt bấm 2, ba dòng ý tưởng:
  1. "Số đếm gộp không được, giống trung bình (s03-07): đếm sớm làm mất thông tin *giá trị nào*."
  2. "Trạng thái gộp được là tập T (∪ kết hợp, giao hoán: 02.7). Một công việc: Map (κ₀, {a}), Combine ∪, Reduce đếm |⊕L|. Nhưng mỗi tập tới D số, nên reducer nhận tới Σₚ|Tₚ| số, có thể vượt q (s06-05)."
  3. "Vì vậy biến giá trị thành khóa để tải chia cho nhiều reducer: việc 1 loại trùng (câu a), việc 2 đếm."

  Dòng 2 vừa là phương án thay thế đi vòng rút gọn (ý tưởng, cách làm, chi phí), vừa trả lời câu hỏi "vì sao hai công việc".

**Trang mới (lấy từ chỗ gộp s09-05 và s09-06): mã giả câu (b)**
- `ĐẾM-PHÂN-BIỆT(X, m, r, h)`
  1. Y₁ ← CÔNG-VIỆC-MAPREDUCE(X, MAP-BỘ-LÀM-KHÓA, REDUCE-LOẠI-TRÙNG, m, r, h) ▷ việc 1 = câu (a)
  2. Y₂ ← CÔNG-VIỆC-MAPREDUCE(Y₁, MAP-ĐẾM-MỘT, REDUCE-CỘNG, m, r, h) ▷ COMBINE là REDUCE-CỘNG
  3. nếu Y₂ rỗng: trả 0 ▷ tệp rỗng: Reduce không được gọi
  4. trả giá trị của cặp duy nhất trong Y₂
- `MAP-ĐẾM-MỘT(a, a)`: 1. phát (κ₀, 1)
- Bất biến, một dòng: "sau việc 1, mỗi giá trị đúng một cặp, nên tổng các số 1 bằng D".

**s09-11, chạy tay rồi đánh giá:**
- Đưa hình lên đầu trang, giữ ba lớp.
- Bảng H và dòng tệp rỗng hiện ở lượt bấm thứ 4. Sửa bảng như sau:

| H | không Combine | có Combine |
|---|---|---|
| việc 1 | n | Σₚ\|𝒦(Zₚ)\|, từ D tới n |
| việc 2 | D | số phần khác rỗng của Y₁, ≤ min(m, D) |

- Thêm cột "đầu ra": việc 1 phát D cặp; việc 2 phát 1 cặp, hoặc 0 cặp khi n = 0.
- Dòng tệp rỗng sửa thành "dòng 3 của ĐẾM-PHÂN-BIỆT trả 0".

### Bài 02.8: reducer phủ nhiều ô nhất (s09-12, s09-13)

**s09-12:**
- Câu hỏi ghi "s hàng **trọn** của A, t cột **trọn** của B", đúng như s07-04.
- Nhãn hình đổi thành "N = 6: nhận 6·(2 + 3) = 30 giá trị ≤ q".
- Câu vai trò viết thêm: "Bước cuối đã làm ở Bài tập 02.5 (s07-10); bài này lấp bước đầu."

**s09-13:**
- Đổi ν thành σ, hoặc viết thẳng s + t.
- Trên biểu đồ cột, kẻ một vạch ngang nét đứt ở mức 100, nhãn "σ²/4 = q²/(4N²) = 100". Ở cột s = 5, thêm ngoặc dọc từ đỉnh cột 75 lên vạch, nhãn "phạt (s − t)²/4 = (5 − 15)²/4 = 25". Như vậy mỗi thành phần của công thức có một chỗ trên hình.
- Thêm dòng kết: *"N² = 10⁶ ô, mỗi reducer ≤ 100 ô: cần ≥ 10⁴ reducer; nếu mọi reducer nhận đủ q = 2·10⁴ thì H ≥ 2·10⁸, đúng cận ở s07-04."*

---

## Ngân sách trang (NT-DSFA-16)

- **Hiện trạng:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đúng bằng trần. Mạch 9 có 14 trang và nằm sau "Tài liệu tham khảo" (s08-07). Tôi tiếp tục coi mạch 9 là phần bài tập ngoài trần, như lần trước.
- **Các đề xuất trên không làm mạch 9 thêm trang nào:**
  - **Gộp** s09-05 và s09-06: −1 trang.
  - **Thêm** trang mã giả 02.9(b) ngay sau s09-10: +1 trang.
  - Mọi thay đổi khác (mã giả 02.6, bất biến, trục số, câu hỏi trắc nghiệm, chú thích biểu đồ) đặt vào trang sẵn có. Các trang này còn chỗ trống: s09-03 và s09-09 trống khoảng một nửa, s09-01 và s09-08 trống phần dưới.
- **Kết quả:** mạch 9 giữ 14 trang. Nếu tác giả tính mạch 9 vào phần giảng thì bài đang vượt trần 14 trang. Khi đó cần chuyển cả mạch 9 sang phụ lục, chứ cách gộp trong mạch không đủ để về trần.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,0 |
