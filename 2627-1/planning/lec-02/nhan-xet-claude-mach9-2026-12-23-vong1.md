# Nhận xét của Claude CLI (thay Codex): mạch 9 "Bài tập trên lớp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 14 trang (lec02-s09-00, lec02-s09-01, lec02-s09-02, lec02-s09-03, lec02-s09-04, lec02-s09-05, lec02-s09-06, lec02-s09-07, lec02-s09-08, lec02-s09-09, lec02-s09-10, lec02-s09-11, lec02-s09-12, lec02-s09-13).
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 5,5; Trực quan hóa 3,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 9) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/9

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
Tôi đã đọc xong 14 ảnh trang, `mach.md` và `cac-mach-khac.md`; dưới đây là báo cáo.

# Báo cáo rà soát mạch 9: Bài tập trên lớp (lec02-s09-00 … lec02-s09-13)

## Tổng quan

Mạch 9 gồm 4 bài tập trên 14 trang:
- **02.6**, số lớn nhất: s09-01 đến 03.
- **02.7**, loại bản trùng: s09-04 đến 07.
- **02.8**, reducer phủ nhiều ô nhất: s09-08, 09.
- **02.9**, giá trị phân biệt: s09-10 đến 13.

Lời giải đúng về ý chính. Hầu hết bài có một dòng "Kiểm tra" bằng số, và có nối với định lý Combine ở s03-04. Tuy vậy, mạch có năm điểm yếu chính:
- Toàn bộ 14 trang chỉ có chữ và công thức: không hình, không lượt bấm, chỉ có một bảng (s09-12).
- Các thiết kế viết thành câu văn ("Map phát …, Combine, Reduce phát …"), không có mã giả có tên hàm như ở mạch 2–7.
- Thứ tự bài không khớp với trang mở đầu.
- Có 3 chỗ sai hoặc không nhất quán về nội dung: H = m ở s09-03, D = 0 với tệp rỗng ở s09-12, φ đồng nhất ở s09-07.
- Mạch không có câu hỏi dẫn đường. Sinh viên không thấy 4 bài nối với nhau thế nào.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt trang của mạch 9 và những gì các mạch trước đã dạy.)*

### 1. Ý đồ của phần này

"Phần này cho em luyện thiết kế thuật toán MapReduce (Map, Combine, Reduce) cho ba phép thống kê: số lớn nhất, loại bản trùng, đếm giá trị phân biệt. Với mỗi phép, em phải chứng minh đúng, có và không có Combine, rồi đếm số cặp H gửi đi. Cuối cùng em chứng minh một bất đẳng thức về số ô một reducer phủ được, dùng trong cận dưới ở mạch 7."

Những chỗ không rút ra được từ trang chiếu:
- **Sợi chỉ chung của 4 bài** (lec02-s09-00). Theo em đoán, đó là câu hỏi "khi nào Combine dùng được, khi nào phải đổi trạng thái hoặc thêm một công việc". Trang mở đầu chỉ liệt kê tên bài, không nói đi từ đâu tới đâu.
- **Lý do bài 02.8 (lec02-s09-08) đứng chen giữa 02.7 và 02.9.** Trang mở đầu ghi "ba thống kê … rồi chứng minh bổ đề của cận dưới", nhưng dòng từ khóa lại xếp "reducer phủ ô" ở cuối. Thứ tự trình chiếu thì khác cả hai.

### 2. Từng phương pháp

**a) Số lớn nhất (s09-02, s09-03)**
- *Ý tưởng:* cho mọi số chung một khóa κ₀, reducer duy nhất lấy max.
- *Từng bước:*
  - Map gắn mỗi số với khóa chung.
  - Combine ở mỗi tác vụ chỉ gửi số lớn nhất của phần mình.
  - Reducer nhận các số đó và chọn số lớn nhất.
- *Vì sao đúng:* reducer nhận đủ mọi số, và max không phụ thuộc thứ tự. Max kết hợp và giao hoán nên Combine không làm đổi kết quả.
- *Khác phương pháp trước:* em hiểu là khác "trung bình" ở mạch 3 vì max không cần trạng thái (s, c). Nhưng ý này **không rút ra được từ trang chiếu (lec02-s09-02)**. Trang không nhắc trung bình, dù ví dụ [2,4] | [9] ở s09-03 chính là ví dụ của s03-06.
- *Tệp rỗng:* trang ghi "báo không có giá trị lớn nhất". Ai báo, và báo ở bước nào? **Không rút ra được từ trang chiếu (lec02-s09-03)**, vì Reduce không được gọi.

**b) Loại bản trùng (s09-04 đến s09-07)**
- *Ý tưởng:* lấy chính bộ η làm khóa, nên các bản trùng dồn về một reducer, và reducer chỉ phát một bản.
- *Từng bước:*
  - Map phát (η, {η}).
  - Combine ở mỗi tác vụ gộp các bản cùng khóa thành một.
  - Reducer nhận vài bản {η} từ các tác vụ và phát một bản.
- *Vì sao Combine được:* phép hợp ∪ kết hợp và giao hoán (s09-05).
- *Chỗ không rút ra được:*
  - **lec02-s09-07:** đề cho Map phát (η, η), nhưng lời giải đổi thành (η, {η}) mà không nói vì sao được đổi.
  - **lec02-s09-07:** φ là hàm đồng nhất nên đầu ra là {4}, không phải bộ 4 như đề yêu cầu.
  - **lec02-s09-04 đến 06:** trong một khóa mọi giá trị đều là η, vậy cần Δ của cả dãy và phép hợp để làm gì?
  - **lec02-s09-06:** "Bổ đề 02.7" là bổ đề nào? Các trang trước chỉ có "Bổ đề." không đánh số (s02-01). Hai nhãn "(a)", "(b)" của bổ đề lại trùng với câu (a), (b) của bài tập.

**c) Reducer phủ nhiều ô nhất (s09-08, s09-09)**
- *Ý tưởng:* cùng một tổng số hàng cộng số cột, tích lớn nhất khi hai số bằng nhau.
- *Từng bước:*
  - Reducer có ngân sách q giá trị. Mỗi hàng trọn của A và mỗi cột trọn của B tốn N giá trị.
  - Vì vậy tổng số hàng cộng số cột không vượt q/N.
  - Với tổng cố định, số ô s·t lớn nhất khi chia đều. Ví dụ tổng 20: chia 10 và 10 được 100 ô, chia 5 và 15 chỉ được 75.
- *Vì sao cần:* để dùng cho cận dưới ρ ≥ 2N²/q. Ý này **không rút ra được từ trang chiếu (lec02-s09-08)**: trang không nhắc s07-04 và không nói kết quả dùng vào đâu.

**d) Giá trị phân biệt (s09-10 đến s09-13)**
- *Câu (a):* giống loại bản trùng, lấy giá trị làm khóa.
- *Câu (b):* chạy hai công việc. Công việc 1 loại trùng. Công việc 2 đổi mỗi giá trị còn lại thành số 1 với khóa chung, rồi cộng (REDUCE-CỘNG).
- *Vì sao không cộng số phân biệt của từng phần:* hai phần có thể chung giá trị. Ví dụ 2 + 1 = 3 ≠ 2 (s09-13).
- *Chỗ không rút ra được:*
  - **lec02-s09-12:** vì sao không làm một công việc với trạng thái là tập, Combine dùng ∪ (đã học ở 02.7)?
  - **lec02-s09-12:** "Tệp rỗng: D = 0" sinh ra từ đâu, khi công việc 2 không gọi Reduce lần nào?
  - **lec02-s09-12:** "số phần khác rỗng" là phần của công việc nào?
  - **lec02-s09-10:** "kèm số cặp đầu ra" nghĩa là gì?

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| (κ₀, max L) (s09-02) | Mọi số chung một khóa; reducer giữ số lớn nhất của danh sách. | Đủ. |
| H = n, H = m (s09-03) | Không Combine thì mỗi số là một cặp qua mạng. Có Combine thì mỗi phần một cặp. | Phần rỗng thì sao? Kết quả mâu thuẫn với "số phần khác rỗng" ở s09-12. |
| Δ(η₁…η_λ) = ⊕({η₁},…,{η_λ}) (s09-04) | Tập bộ khác nhau của một dãy là hợp các tập một phần tử. | **Không rút ra được (lec02-s09-04):** **u**·**u**′ là gì (nối hai dãy?); vì sao cần 𝓕 "khác rỗng". |
| Chuỗi ⟺ kết hợp (s09-05) | Thuộc hợp nghĩa là thuộc tập này "hoặc" tập kia; phép "hoặc" đổi nhóm được. | Đủ, nhưng dài so với nội dung. |
| Quy nạp ⊕ (s09-06) | Hợp λ−1 tập đầu rồi hợp thêm tập cuối. | Đủ. |
| st = (ν² − (s−t)²)/4 (s09-09) | Số ô bằng một phần tư bình phương tổng, trừ đi phần phạt do lệch giữa s và t. | ν trông giống véc-tơ v của mạch 4–5. |
| \|T∪T′\| < \|T\|+\|T′\| (s09-13) | Hai phần chung giá trị thì cộng số đếm bị tính trùng. | **Không rút ra được (lec02-s09-13):** T, T′ là tập giá trị phân biệt của từng phần. Trang không nói, ký hiệu được mượn từ s09-05. |
| Bảng H (s09-12) | Công việc 1 gửi tối đa n cặp; công việc 2 gửi D cặp, hoặc ít hơn nếu có Combine. | Thiếu cận dưới D ≤ H. Chưa nối với công thức Σₚ\|𝒦(Zₚ)\| của s03-05. |

---

## Đối chiếu trình tự của tác giả (NT-DSFA-14)

Mạch 9 là mạch bài tập. Trình tự áp dụng là: mỗi bài thiết kế đi vòng rút gọn (ý tưởng → mã giả → chạy tay → đánh giá), và bài chứng minh đi theo dạng tính chất có chứng minh.

| # | Yêu cầu trình tự | Thực tế | Trang |
|---|---|---|---|
| 1 | **Mã giả đầy đủ, hàm con có tên, gọi lại** | Không có mã giả nào. Thiết kế chỉ viết một câu: "Map phát …; Combine, Reduce phát …". Không có hàm bao gọi CÔNG-VIỆC-MAPREDUCE như s03-08 hay s04-03. Hai công việc của 02.9(b) không viết theo mẫu NHÂN-MA-TRẬN-HAI-CÔNG-VIỆC (s07-06). Chỉ có REDUCE-CỘNG được gọi tên. | s09-02, 07, 11, 12 |
| 2 | **Chạy tay ngay sau mã giả, hiện dần theo lượt bấm** | Không có lượt bấm nào trong cả mạch. Phần "Kiểm tra" chỉ là một dòng và đặt sau phần chứng minh hoặc chi phí, không phải ngay sau thiết kế. Ở s09-02, lời giải (a) và (b) hiện cùng lúc, nên lớp không kịp tự làm (b). | s09-02, 03, 07, 13 |
| 3 | **Ý tưởng trước mã giả** | Không bài nào có câu ý tưởng. Với 02.9(b), "cách sai" (đây chính là lý do cần hai công việc) lại nằm **sau** lời giải và bảng chi phí. | s09-12 → s09-13 |
| 4 | **Đánh giá: bất biến và cách giữ** | Không nêu bất biến. Mạch 3 đã có bảng Khởi tạo/Duy trì/Kết thúc với W_κ (s03-04), nhưng mạch 9 không dùng lại. | s09-02, 07, 11 |
| 5 | **Đánh giá: thời gian, bộ nhớ, tốt nhất/xấu nhất/trung bình** | Chỉ đếm H. Thiếu bốn ý: (i) không Combine thì một reducer nhận n giá trị, tức lệch tải đã học ở s02-10; (ii) thời gian pha của max giống hệt công thức T_P của phép cộng; (iii) 02.9(a) có Combine thì H tốt nhất bằng D, xấu nhất bằng n; (iv) bộ nhớ reducer của công việc 2. | s09-03, 11, 12 |
| 6 | **Cải tiến đi vòng rút gọn** | 02.9(b) thực chất là một cải tiến so với cách sai, và còn một phương án khác là một công việc với trạng thái tập. Mạch không trình bày theo vòng ý tưởng → mã giả → độ phức tạp. | s09-12, 13 |
| 7 | **Bài toán → ví dụ trước lời giải** | Câu hỏi không kèm dữ liệu mẫu. Dữ liệu chỉ xuất hiện ở dòng "Kiểm tra" cuối lời giải. | s09-01, 04, 10 |
| 8 | **Ứng dụng nêu một lần ở mạch 1** | Mạch 9 không thêm ứng dụng. Điều này **đúng quy tắc**, không cần sửa. | — |
| 9 | **Thứ tự bài khớp trang mở đầu** | Trang mở đầu ghi "ba thống kê … rồi bổ đề cận dưới", dòng từ khóa cũng xếp "reducer phủ ô" cuối. Nhưng 02.8 lại chen giữa 02.7 và 02.9, cắt đôi chuỗi bài thống kê. Riêng 02.9(a) dùng lại trực tiếp 02.7. | s09-00, 08 |
| 10 | **Tính chất có chứng minh** (02.8) | Có chứng minh, nhưng thiếu một dòng nối về nơi dùng kết quả (s07-04) và thiếu kết luận số: H ≥ 2·10⁸. | s09-08, 09 |

---

## Lỗi và chỗ không nhất quán (sửa trước)

1. **lec02-s09-03, "có Combine … H = m":** chỉ đúng khi mọi phần đều khác rỗng và Combine chạy đúng một lần.
   - CHIA-ĐẦU-VÀO cho phép phần rỗng (s02-03). Combine có thể được gọi 0, 1 hay nhiều lần (s03-01).
   - Nên ghi: "H = số phần khác rỗng ≤ min(m, n) nếu Combine chạy ở mọi tác vụ; trong mọi trường hợp, số phần khác rỗng ≤ H ≤ n".
   - Cách ghi hiện tại mâu thuẫn với chính s09-12 ("số phần khác rỗng").
2. **lec02-s09-12, "Tệp rỗng: D = 0":** khi tệp rỗng, công việc 1 ra rỗng, Map của công việc 2 không phát gì, Reduce không được gọi, đầu ra rỗng.
   - D = 0 chỉ có được nhờ một bước bao ngoài, tương tự "điền hàng vắng" ở s04-03.
   - Cách giải thích này ngược với s09-03, nơi tệp rỗng thì "Reduce không được gọi".
   - Ô "Đầu ra 1" trong bảng cũng sai khi n = 0.
3. **lec02-s09-07, "φ đồng nhất":** Reduce phát (η, {η}) và kiểm tra cho ra {4}, trong khi đề cần bộ η.
   - Cần φ({η}) = η, tức "lấy phần tử duy nhất".
   - Map bị đổi từ (η, η) sang (η, {η}) mà không có câu giải thích kiểu "xem giá trị η như tập {η}".
   - Ngay sau đó s09-11 lại dùng (aᵢ, aᵢ) và nói "Combine là loại bản trùng của 02.7". Sinh viên sẽ không biết bản nào đúng.
4. **lec02-s09-06, "Bổ đề 02.7 áp dụng: (a) cho …; (b) cho …":**
   - Trên trang chiếu không có "Bổ đề 02.7"; s02-01 chỉ ghi "Bổ đề." và s03-04 không đánh số.
   - Nhãn (a), (b) của bổ đề trùng với câu (a), (b) của bài tập.
   - Đề xuất: "Theo câu (a) và định lý Combine (s03-04): …".
5. **lec02-s09-13:** T, T′ không được định nghĩa trên trang. Ví dụ [2,4] | [2] khác ví dụ của 02.7 (s09-06 dùng (2,4,2) | (4)). Hơn nữa, [2,4] | [2] là trường hợp xấu nhất của Combine: không phần nào có giá trị lặp, nên H = n = 3 và Combine không bớt được cặp nào. Sinh viên không thấy tác dụng của Combine.
6. **lec02-s09-09:** ký hiệu ν dễ đọc nhầm thành véc-tơ v của mạch 4–5. Bài này dùng q, còn s07-04 dùng q_ω.
7. **lec02-s09-02:** chữ "max không theo thứ tự" nên sửa thành "max không phụ thuộc thứ tự". Trên cùng một trang có cả L và L_κ₀.
8. **lec02-s09-10:** ý "(b) Trả D, kèm số cặp đầu ra" mơ hồ. Nên viết "(b) Trả D; nêu số cặp mỗi công việc phát ra".
9. **lec02-s09-00:** "ba thống kê theo khóa" chưa chuẩn, vì max và đếm phân biệt dùng một khóa chung κ₀, không theo khóa.
10. *(Ghi chú ngoài phạm vi chấm)* Bảng s08-06 xếp 02.9 vào mục 7. Thực ra 02.9 là bài về Combine và trạng thái gộp, tức mục 3.

---

## Đề xuất trình bày (theo trang)

### Khung chung của mạch (lec02-s09-00)
- Sửa thứ tự thành: **số lớn nhất → loại bản trùng → giá trị phân biệt → reducer phủ ô**. Dòng từ khóa cũng theo thứ tự này.
- Thay câu mở đầu bằng câu hỏi dẫn đường: *"Phép gộp nào cho Combine dùng được ngay, phép nào phải đổi trạng thái hay thêm một công việc?"*
- Thêm một hình nhỏ ba cột, mỗi cột có một nhãn:
  - **max:** "gộp ngay";
  - **trung bình** (nhắc s03-07): "cần (s, c)";
  - **đếm phân biệt:** "cần tập, hoặc hai công việc".

  Mỗi cột vẽ hai thẻ tác vụ [2,4] | [9], hoặc [2,4,2] | [4] cho cột phân biệt, kèm mũi tên về reducer.

### Bài 02.6: số lớn nhất (s09-01 → s09-03, giữ 3 trang)

**s09-01:** thêm dữ liệu mẫu ngay trong câu hỏi: "ví dụ m = 2, phần [2,4] và [9]".

**s09-02:** thay câu văn bằng **ý tưởng một câu, mã giả có tên hàm, chạy tay hiện dần**.

- Mã giả, viết theo đúng kiểu REDUCE-CỘNG ở s02-04:
  - `SỐ-LỚN-NHẤT(X, m, r, h)`:
    1. Y ← CÔNG-VIỆC-MAPREDUCE(X, MAP-KHÓA-CHUNG, REDUCE-LỚN-NHẤT, m, r, h) ▷ có Combine: COMBINE là REDUCE-LỚN-NHẤT
    2. nếu Y rỗng: trả "không có" ▷ tệp rỗng
    3. trả giá trị của cặp duy nhất trong Y
  - `MAP-KHÓA-CHUNG(i, aᵢ)`: phát (κ₀, aᵢ).
  - `REDUCE-LỚN-NHẤT(κ₀, L)` ▷ L khác rỗng: lớn ← phần tử đầu; với mỗi x còn lại: lớn ← max(lớn, x); phát (κ₀, lớn).
- Hình chạy tay, 3 lượt bấm:
  - *Lượt 1:* hai hộp tác vụ [2,4] và [9], Map phát ba thẻ (κ₀, 2), (κ₀, 4), (κ₀, 9).
  - *Lượt 2:* Combine chập hai thẻ của tác vụ 1 thành (κ₀, 4), viền đậm. Ghi nhãn "3 cặp còn 2".
  - *Lượt 3:* Reducer nhận [4, 9] và phát 9. Bên cạnh, vẽ mờ nhánh trung bình lấy từ s03-07: "trung bình cục bộ 3, 9 → 6 ≠ 5". Ghi nhãn "max(max(2,4), 9) = max(2,4,9): không cần trạng thái thêm".

**s09-03:** gộp phần tính đúng (b) với chi phí (c).
- Tính đúng: bảng bất biến 3 cột giống s03-04 (Khởi tạo / Duy trì / Kết thúc).
  - Dòng số: W = [2,4], [9] → [4], [9] → 9.
  - Lý do: max kết hợp, giao hoán, φ đồng nhất.
- Chi phí: bảng H gồm ba dòng:
  - không Combine: n (= 3);
  - có Combine: số phần khác rỗng (= 2), tối đa min(m, n);
  - tệp rỗng: Y rỗng, xử lý ở dòng 2 của SỐ-LỚN-NHẤT.
- Thêm một dòng thời gian: "T_P giống phép cộng (s02-10): (n/P − 1) + (P − 1) phép so sánh. Không Combine thì một reducer so n − 1 lần (lệch tải)."

### Bài 02.7: loại bản trùng (s09-04 → s09-07, từ 4 trang còn 3)

**s09-04:** giảm ký hiệu.
- Bỏ 𝓕 và λ.
- Định nghĩa bằng lời: "**u**·**u**′: nối hai dãy; Δ(**u**): tập các bộ khác nhau trong **u**".
- Thêm dữ liệu mẫu ngay trong câu hỏi: hai tác vụ **u** = (2,4,2), **u**′ = (4).

**Gộp s09-05 và s09-06 thành một trang:**
- (a) thu gọn còn một dòng: "x ∈ T∪T′ ⟺ x∈T ∨ x∈T′; phép ∨ kết hợp, giao hoán nên ∪ cũng vậy". Kèm hình Venn ba tập T, T′, T″ có vùng hợp tô màu, chú thích "đổi nhóm (T∪T′)∪T″ hay T∪(T′∪T″): cùng vùng".
- (b) quy nạp giữ hai dòng như hiện tại.
- Giữ dòng kiểm tra {2,4} ∪ {4} = {2,4}.
- Sửa câu "Bổ đề 02.7" như mục lỗi 4.
- Trang này được bớt ra.

**s09-07, câu (c):**
- Thêm câu nối: "trong một khóa mọi giá trị bằng η; xem η như tập {η}, φ lấy phần tử duy nhất".
- Mã giả `REDUCE-LOẠI-TRÙNG(η, L)`: phát (η, η). Gọi `MAP-BỘ-LÀM-KHÓA(i, η)`: phát (η, η).
- Hình chạy tay hiện dần:
  - *Lượt 1:* tác vụ 1 phát (2,2), (4,4), (2,2); tác vụ 2 phát (4,4).
  - *Lượt 2:* Combine chập hai thẻ (2,2) thành một, viền đậm. Ghi nhãn "H: 4 còn 3".
  - *Lượt 3:* khóa 2 nhận [2] và phát 2; khóa 4 nhận [4, 4] từ hai tác vụ và phát 4.

### Bài 02.9: giá trị phân biệt (s09-10 → s09-13, giữ 4 trang, đổi thứ tự)

**s09-10:** sửa (b) như mục lỗi 8. Thêm dữ liệu mẫu **[2,4,2] | [4]**, cùng dữ liệu với 02.7 để sinh viên dùng lại hình.

**s09-11, câu (a):**
- Ghi "(a) là 02.7 với bộ là số nguyên: gọi CÔNG-VIỆC-MAPREDUCE(X, MAP-BỘ-LÀM-KHÓA, REDUCE-LOẠI-TRÙNG, …)".
- Thay "H ≤ n" bằng **D ≤ H = Σₚ\|𝒦(Zₚ)\| ≤ n**, nối với s03-05. Ghi rõ:
  - tốt nhất H = D: mỗi giá trị chỉ ở một phần;
  - xấu nhất H = n: không phần nào có giá trị lặp.
- Số liệu ví dụ: H = 3, D = 2.

**Chuyển s09-13 ("cách sai") lên trước (b) và đổi thành trang ý tưởng:**
- Nêu cách sai: "Combine đếm phân biệt cục bộ, Reduce cộng: 2 + 1 = 3 ≠ 2".
- Hình hai thẻ tập T = {2,4}, T′ = {4} chồng nhau ở số 4 (Venn), nhãn "4 bị đếm hai lần".
- Câu kết: "số đếm không gộp tiếp được, như trung bình ở s03-07. Trạng thái đúng là tập T, nhưng tập có thể tới D phần tử, vượt kích thước reducer q. Vì vậy biến tập thành khóa: công việc 1 loại trùng, công việc 2 đếm."

**s09-12, câu (b):** mã giả và bảng chi phí.
- `ĐẾM-PHÂN-BIỆT(X, m, r, h)`:
  1. Y₁ ← CÔNG-VIỆC-MAPREDUCE(X, MAP-BỘ-LÀM-KHÓA, REDUCE-LOẠI-TRÙNG, …) ▷ Combine: REDUCE-LOẠI-TRÙNG
  2. Y₂ ← CÔNG-VIỆC-MAPREDUCE(Y₁, MAP-ĐẾM-MỘT, REDUCE-CỘNG, …) ▷ Combine: REDUCE-CỘNG
  3. nếu Y₂ rỗng: trả 0 ▷ tệp rỗng
  4. trả giá trị trong Y₂
- `MAP-ĐẾM-MỘT(a, a)`: phát (κ₀, 1).
- Chạy tay một dòng, hiện theo lượt bấm: Y₁ = (2, 2), (4, 4) → Y₂ = (κ₀, 1 + 1) = (κ₀, 2).
- Sửa bảng:
  - công việc 2, cột có Combine: ghi "số phần khác rỗng của Y₁ (≤ min(m, D))";
  - cột Đầu ra: ghi "1 (0 cặp nếu n = 0)".
- Cải tiến, vòng rút gọn trong một dòng: "Một công việc, trạng thái tập: Map phát (κ₀, {a}), Combine ∪, Reduce \|∪L\|. H ≤ m nhưng reducer giữ D giá trị. Đổi H lấy kích thước reducer q, như mạch 6–7."

### Bài 02.8: reducer phủ nhiều ô nhất (chuyển xuống cuối mạch, giữ 2 trang)

**s09-08:**
- Thêm một dòng vai trò: "bước đầu của cận dưới ở s07-04: mỗi reducer phủ ≤ q²/(4N²) ô, nên cần ≥ 4N⁴/q² reducer".
- Thống nhất ký hiệu q_ω, hoặc ghi rõ "q: số giá trị reducer này nhận".
- Thêm hình hai hình chữ nhật trên lưới ô của AB, cùng s + t = 20:
  - 10 × 10, tô đậm, nhãn "100 ô";
  - 5 × 15, tô nhạt, nhãn "75 ô".

  Chú thích: "cùng chi phí N(s + t) = 2·10⁴".

**s09-09:**
- Đổi ν thành σ, hoặc viết thẳng s + t.
- Thêm biểu đồ cột nhỏ của st theo s, với s + t = 20: 19, 36, 51, 64, 75, 84, 91, 96, 99, **100**, 99, …, 19. Đỉnh ở s = 10, đánh dấu thêm cột 75 ở s = 5. Hình này cho thấy phần phạt (s − t)²/4.
- Thêm dòng kết: "N² = 10⁶ ô cần ≥ 10⁴ reducer, mỗi reducer nhận 2·10⁴ giá trị, nên H ≥ 2·10⁸: đúng cận ở s07-04".

---

## Ngân sách trang (NT-DSFA-16)

- **Hiện trạng:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang**, đúng bằng trần. Mạch 9 (14 trang) nằm sau "Tài liệu tham khảo", nên tôi coi là phần bài tập ngoài trần. Nếu tác giả tính mạch 9 vào phần giảng thì bài đang vượt trần 14 trang, và cần quyết định tách mạch 9 ra phụ lục.
- **Các đề xuất trên không thêm trang nào.** Mọi hình đặt vào trang sẵn có. Thay đổi về số trang:
  - **Gộp** s09-05 và s09-06 thành một trang: −1.
  - s09-13 **chuyển chỗ**, đặt trước s09-12, và đổi vai thành trang ý tưởng: không đổi số trang.
  - s09-08 và s09-09 **chuyển chỗ** xuống cuối mạch: không đổi số trang.
- **Kết quả:** mạch 9 còn 13 trang, dư 1 trang. Có thể dùng trang này cho câu hỏi dẫn đường, hoặc bỏ để tiết kiệm.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,0 |
| Hiểu trực quan thuật toán | 6,0 |
| Mạch dẫn dắt | 5,5 |
| Trực quan hóa | 3,0 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 6,0 |
| Từ lý thuyết đến thuật toán | 6,5 |
