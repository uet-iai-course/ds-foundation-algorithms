# Nhận xét của Claude CLI (thay Codex): mạch 9 "Bài tập trên lớp", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 14 trang (lec02-s09-00, lec02-s09-01, lec02-s09-02, lec02-s09-03, lec02-s09-04, lec02-s09-05, lec02-s09-06, lec02-s09-07, lec02-s09-08, lec02-s09-09, lec02-s09-10, lec02-s09-11, lec02-s09-12, lec02-s09-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach9-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản chỉnh sửa lần 3, mạch 9 "Bài tập trên lớp" (lec02-s09-00 … lec02-s09-13)

Tôi đã đọc cả 14 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`.

## Tóm tắt

**Lần sửa này chỉ thay đổi ít.** Có năm chỗ sửa đúng hướng:

- **s09-02, lượt bấm 3:** thêm dòng "Max cục bộ 4, 9 cho 9, đúng; trung bình cục bộ 3, 9 cho 6, sai". Đây là lần đầu mạch tự nói ra ý đồ: phép nào Combine được, phép nào không.
- **s09-07:** thêm "tức (η, η)". Chữ và ô đầu ra 2, 4 trong hình nay khớp nhau.
- **s09-06:** đổi nhãn hình thành "loại ở từng tác vụ" và "không Combine".
- **s09-04:** 𝓕 nay ghi là "tập các tập hữu hạn khác rỗng", không còn dễ đọc thành một tập.
- **s09-12:** thêm "bước cuối là Bài tập 02.5".

**Nhiều chỗ quan trọng vẫn như cũ:**

- Chưa có khối mã giả nào. Chưa có hàm bao lo tệp rỗng và bỏ khóa đầu ra.
- Mũi tên Combine ở s09-02 vẫn sai.
- Ví dụ của 02.9 vẫn là [2,4] | [2], nên Combine ở câu (a) không bớt được cặp nào.
- Phần đánh giá vẫn chưa có bất biến, thời gian, tốt nhất và xấu nhất.
- Chưa giải thích vì sao 02.9(b) cần hai công việc.
- Ký hiệu ν vẫn còn.
- **Có một bước lùi:** câu dẫn đường "Ba thống kê thử giả thiết của Combine" từng có ở trang mở đầu (theo nhận xét trước), nay không còn trên s09-00. Trang chỉ còn dòng từ khóa.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt trang mạch 9 và những gì mạch 1–8 đã dạy.)*

### 1. Ý đồ của phần này

"Phần này là bốn bài tập. Ba bài đầu là thống kê trên tệp số: số lớn nhất, loại bản trùng, đếm giá trị phân biệt. Với mỗi bài em thiết kế Map, Combine, Reduce, chứng minh đúng và đếm số cặp H gửi qua mạng. Dòng cuối s09-02 cho em thấy max gộp cục bộ được, còn trung bình thì không (như s03-07), nên em đoán ý chung là: kiểm xem phép gộp có đủ giả thiết của Combine không. Bài cuối chứng minh một reducer phủ được nhiều nhất q²/(4N²) ô. Đó là bước đầu của cận dưới ρ ≥ 2N²/q, còn bước cuối em đã làm ở Bài tập 02.5."

Những chỗ không rút ra được:

- **Câu hỏi chung của cả mạch.** Trang mở đầu chỉ liệt kê bốn chủ đề. Ý "thử giả thiết của Combine" em chỉ đoán ra được khi tới lượt bấm 3 của trang thứ ba. Phần này **không rút ra được từ trang chiếu (lec02-s09-00, lec02-s09-01)**.
- **Vì sao bài đếm phân biệt phải dùng hai công việc.** Em đã thấy cộng số đếm của từng phần là sai. Nhưng em không biết vì sao không dùng một công việc với trạng thái là tập, Combine bằng ∪ như vừa chứng minh ở 02.7. Phần này **không rút ra được từ trang chiếu (lec02-s09-10)**.
- **Bài 02.8 nối với 02.5 ra sao.** Từ "st ≤ q²/(4N²) cho mỗi reducer", em không biết đi tới "Σ q_ω² ≥ 4N⁴" bằng cách nào (phải cộng qua mọi reducer để phủ đủ N² ô). Em phải tự lật lại s07-04. Phần này **không rút ra được từ trang chiếu (lec02-s09-12, lec02-s09-13)**.

### 2. Từng phương pháp

**a) Số lớn nhất (s09-01 → s09-03)**

- *Ý tưởng:* mọi số dùng chung khóa κ₀ để về một reducer. Reducer lấy max. Combine cũng lấy max, nên mỗi tác vụ chỉ gửi một số.
- *Từng bước* (hình s09-02):
  - Tác vụ 1 giữ [2,4] và phát (κ₀,2), (κ₀,4). Tác vụ 2 phát (κ₀,9).
  - Combine ở tác vụ 1 giữ lại 4, nên 3 cặp còn 2.
  - Reducer nhận [4, 9] và ra 9.
- *Vì sao đúng:* max không đổi khi đổi thứ tự. Max kết hợp và giao hoán, nên gộp trước ở từng tác vụ vẫn đúng (bảng s09-03).
- *Khác trung bình:* max cục bộ gộp tiếp được (4, 9 → 9). Trung bình cục bộ thì sai (3, 9 → 6). Vì sao max không cần thêm "số lượng" như cặp (s, c) ở s03-07 thì trang không nói; em tự suy ra.
- *Tệp rỗng:* "Reduce không chạy, báo không có". Ai báo, ở dòng nào? **Không rút ra được từ trang chiếu (lec02-s09-03)**, vì không có hàm bao.
- *Hình:* mũi tên Combine đi từ (κ₀,2) sang ô (κ₀,4) đậm, còn thẻ (κ₀,4) của Map không có mũi tên ra. Em tưởng "2 biến thành 4", rồi thẻ 4 của Map biến mất.

**b) Loại bản trùng (s09-04 → s09-07)**

- *Ý tưởng:* lấy chính bộ làm khóa. Các bản trùng dồn về cùng một reducer, và reducer chỉ phát một bản.
- *Từng bước* (hình s09-07):
  - Tác vụ 1 giữ (2,4,2) và phát (2,{2}), (4,{4}), (2,{2}). Tác vụ 2 phát (4,{4}).
  - Combine chập hai bản 2 thành một, nên 4 cặp còn 3.
  - Khóa 2 nhận [{2}] và ra 2. Khóa 4 nhận [{4},{4}] từ hai tác vụ và ra 4.
- *Vì sao đúng:*
  - ∪ kết hợp, giao hoán (s09-05).
  - Loại trùng ở từng tác vụ rồi hợp lại cho cùng kết quả với loại trùng cả dãy (hình s09-06).
  - Mọi giá trị của khóa η đều là {η}, nên ⊕L = {η} (s09-07).
- *Khác max:* khóa là chính giá trị, nên có nhiều reducer, mỗi giá trị một reducer.
- *Chỗ còn vướng:*
  - **lec02-s09-04:** bài toán chưa có ví dụ số. Em gặp (2,4,2) | (4) lần đầu ở s09-06.
  - **lec02-s09-04:** vì sao Map phải phát {η} chứ không phát η? Trang không nói (lý do: Combine phải phát cùng kiểu với Map).
  - **lec02-s09-06 ↔ lec02-s09-07:** hình s09-06 áp Δ lên cả dãy gồm nhiều khóa. Ở s09-07, mỗi reducer chỉ thấy một khóa. Hình s09-06 là "nhìn mọi khóa cùng lúc", nhưng trang không nói vậy.

**c) Tập giá trị phân biệt, câu (a) (s09-09)**

- *Ý tưởng:* như 02.7, bộ là số nguyên.
- *Chạy tay:* bảng tĩnh. Khóa 2 có (2,2) ở cả hai tác vụ, khóa 4 có (4,4).
- *Chỗ không rút ra được:* với [2,4] | [2], Combine không bớt được cặp nào. Combine có tác dụng gì ở bài này, và H nằm ở đâu giữa D và n, thì **không rút ra được từ trang chiếu (lec02-s09-09)**.

**d) Số giá trị phân biệt, câu (b) (s09-10, s09-11)**

- *Ý tưởng:* cộng số phân biệt của từng phần thì sai, vì số 2 ở phần giao bị đếm hai lần (hình Venn: 2 + 1 = 3, đúng ra là 2). Vì vậy việc 1 loại trùng, việc 2 đổi mỗi giá trị thành (κ₀,1) rồi cộng.
- *Từng bước* (hình s09-11): (2,2), (4,4) → (κ₀,1), (κ₀,1) → κ₀: [1,1] → (κ₀,2).
- *Vì sao đúng:* sau việc 1, mỗi giá trị còn đúng một cặp. Trang không ghi câu này; em tự suy ra.
- *Khác các bài trước:* có hai công việc nối nhau, như nhân ma trận ở s07-06.
- *Chỗ không rút ra được:*
  - **lec02-s09-10:** vì sao không làm một công việc với trạng thái là tập, hay để chương trình chính đếm số cặp của Y₁?
  - **lec02-s09-11:** "chương trình chính" nằm ở đâu?
  - **lec02-s09-11:** "số phần khác rỗng" là phần của đầu vào hay của Y₁? Hình chạy tay không có lớp Combine, nên em không thấy được ô này.
  - **lec02-s09-08 ↔ lec02-s09-11:** đề hỏi "số cặp đầu ra mỗi công việc", nhưng lời giải đưa bảng H (số cặp gửi).

**e) Reducer phủ nhiều ô nhất (s09-12, s09-13)**

- *Ý tưởng:* với cùng ngân sách s + t, tích st lớn nhất khi chia đều.
- *Từng bước:*
  - Lưới cho thấy 2 hàng và 3 cột phủ 6 ô.
  - Với s + t = 20, biểu đồ cột có đỉnh 100 ở s = 10, chỉ còn 75 ở s = 5.
- *Chỗ vướng:* ở lưới s09-12, dải hàng A chỉ có một cột ô, nên em đọc thành "reducer nhận 2 giá trị của A". Nhãn lại ghi "N(s + t)", và trang không cho biết N bằng bao nhiêu.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| (κ₀, max L) (s09-02) | Mọi số chung một khóa. Reducer phát số lớn nhất của danh sách nhận được. | Đủ. |
| Bảng H: n = 3; số phần khác rỗng: 2; 0 cặp (s09-03) | Không Combine thì mỗi số một cặp. Có Combine thì mỗi phần khác rỗng gửi một cặp. | Combine có thể không chạy (s03-01), nên 2 chỉ là cận dưới. Trang chưa nối với Σₚ\|𝒦(Zₚ)\| ở s03-05. |
| Δ(η₁…η_λ) = ⊕({η₁},…,{η_λ}); Δ(**u**·**u**′) = Δ(**u**) ∪ Δ(**u**′) (s09-04, s09-06) | Tập các bộ khác nhau của một dãy là hợp các tập một phần tử. Loại trùng ở từng tác vụ rồi hợp lại thì bằng loại trùng cả dãy. | Đủ, nhờ hình và nhãn mới. |
| Chuỗi ⟺ (s09-05) | Thuộc hợp nghĩa là thuộc tập này "hoặc" tập kia, mà phép "hoặc" đổi nhóm được. | Đủ. Hình ba vòng tròn tô cùng màu không thêm thông tin. |
| ⊕L = {η} (s09-07) | Mọi giá trị khóa η là {η}, hợp lại vẫn là {η}. | Đủ. |
| D ≤ H ≤ n: 2 ≤ 3 ≤ 3 (s09-09) | D là số giá trị khác nhau, H là số cặp gửi, n là số số đầu vào. | Vì sao D ≤ H thì trang không nói. Ví dụ chỉ cho thấy dấu bằng ở cận trên. Khi nào H đạt mỗi cận thì **không rút ra được (lec02-s09-09)**. |
| \|T ∪ T′\| < \|T\| + \|T′\| (s09-10) | Hai phần có giá trị chung thì cộng số đếm bị thừa. | Đủ. |
| Bảng H hai công việc (s09-11) | Việc 1 gửi tối đa n cặp. Việc 2 gửi D cặp. | Ô "≤ n" thiếu cận dưới. Ô "số phần khác rỗng" không rõ là phần nào. |
| st = (ν² − (s−t)²)/4 (s09-13) | Số ô bằng một phần tư bình phương tổng, trừ một khoản phạt khi s và t lệch nhau. | Biểu đồ không chỉ ra khoản phạt (75 = 100 − 25). ν dễ đọc nhầm thành v. |
| st ≤ q²/(4N²); s + t ≤ 20 (s09-13) | Với N = 1000, q = 2·10⁴, mỗi reducer phủ nhiều nhất 100 ô. | Cột 100 không ghi "= q²/(4N²)". Bước tiếp tới ρ ≥ 100, H ≥ 2·10⁸ **không rút ra được (lec02-s09-13)**. |

---

## Các đề xuất lần trước: đã làm gì, tốt đến đâu

| # | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| 21 | Đối chiếu max với trung bình | **Đã làm một phần, tốt** | Dòng ở lượt bấm 3 (s09-02) đúng ý và cùng dữ liệu. Còn thiếu ba điều: câu hỏi trước để sinh viên tự đoán, lý do (max cục bộ đủ để gộp tiếp; trung bình cục bộ mất số lượng), và dẫn chiếu s03-07. |
| Lỗi 4 | s09-07: Reduce phát (η, {η}) nhưng hình ghi 2, 4 | **Đã làm** | "tức (η, η)" khớp với ô đầu ra. |
| Lỗi 5 | Định nghĩa 𝓕 (s09-04) | **Phần lớn đã làm** | Nay ghi "tập các tập". Vẫn chưa nói vì sao cần "khác rỗng" (vì danh sách L của Reduce khác rỗng). |
| 19 (một phần) | Nhãn hình s09-06 | **Đã làm** | "loại ở từng tác vụ" và "không Combine" đúng tinh thần. Còn thiếu chữ "rồi hợp (Reduce)" và câu "nhìn mọi khóa cùng lúc". |
| 18 | 02.8: vai trò, nối với 02.5 | **Đã làm một phần** | Đã có "bước cuối là Bài tập 02.5". Chưa có dòng kết H ≥ 2·10⁸, chưa có "hàng trọn", chưa ghi giá trị N ở lưới. |
| 12 | Câu dẫn đường ở trang mở đầu | **Lùi** | Câu "Ba thống kê thử giả thiết của Combine" không còn trên s09-00. |
| 2 | Mã giả có tên hàm và hàm bao | Chưa làm | Tên hàm vẫn chỉ nằm trong câu văn. |
| Lỗi 1, #5 | Tệp rỗng: "báo không có", "chương trình chính" | Chưa làm | Hai trang nhắc một bước không có trên trang chiếu nào. |
| Lỗi 2, #4 | H có Combine chỉ là cận dưới | Chưa làm | |
| Lỗi 3 | Mũi tên Combine s09-02 | Chưa làm | Ở s09-07, hai mũi tên đã hội tụ đúng. s09-02 vẫn chưa sửa. |
| 9 | Ví dụ 02.9 thành [2,4,2] \| [4] | Chưa làm | |
| 10 | Ký hiệu ν | Chưa làm | |
| 11, Lỗi 6 | Đề "(b) … số cặp đầu ra" lệch với lời giải | Chưa làm | |
| Lỗi 7 | "số phần khác rỗng" ở s09-11 | Chưa làm | |
| 13 | Ví dụ ngay trong đề 02.7 | Chưa làm | |
| 15, 16, 20 | Bất biến, thời gian, tốt nhất và xấu nhất, nối Σₚ\|𝒦(Zₚ)\| | Chưa làm | |
| 17 | Phương án một công việc với trạng thái là tập | Chưa làm | Vẫn là lỗ hổng lớn nhất về ý đồ. |
| 19 | Gộp s09-05 với s09-06 | Chưa làm | Vẫn 14 trang. |
| 1, 3, 7, 8, 14 | Hình chạy tay, thứ tự bài, Bổ đề, T và T′, trang ý tưởng 02.9(b) | Giữ nguyên, tốt | |

---

## Đối chiếu trình tự của tác giả (NT-DSFA-14)

Mạch 9 là mạch bài tập. Mỗi bài thiết kế nên đi vòng rút gọn: **bài toán + ví dụ → ý tưởng → mã giả → chạy tay → đánh giá**, kèm cải tiến nếu có. Bài 02.7(a, b) và 02.8 thuộc dạng "tính chất có chứng minh". Mạch không thêm ứng dụng nào, đúng quy tắc "ứng dụng nêu một lần ở mạch 1" (s01-11).

| # | Chỗ lệch | Trang |
|---|---|---|
| 1 | **02.6 không có bước ý tưởng trước mã giả.** Dòng max và trung bình nằm *sau* hình chạy tay, nên chỉ đóng vai kết luận. Nên đưa ý này lên trước, dưới dạng câu hỏi. | s09-01, s09-02 |
| 2 | **Không có mã giả đủ bước** ở 02.6, 02.7(c), 02.9(b). Chưa có hàm bao gọi CÔNG-VIỆC-MAPREDUCE như s03-08 và s04-03. Chưa có hàm bao hai công việc như s07-06. Thân REDUCE-LỚN-NHẤT chưa viết ra. | s09-02, s09-07, s09-10 |
| 3 | **02.9(b) đặt đánh giá trước chạy tay.** Dòng tệp rỗng và bảng H đứng trên hình chạy tay. | s09-11 |
| 4 | **02.9(a) chạy tay bằng bảng tĩnh,** không hiện dần theo lượt bấm. | s09-09 |
| 5 | **Thiếu bước cài đặt.** Chưa nêu các điểm như: Combine phải phát cùng kiểu với Map (lý do Map phát {η}); Hadoop có thể không gọi Combine (s03-02); khóa κ₀ dồn mọi thứ về một tác vụ Reduce. | s09-02, s09-07, s09-11 |
| 6 | **Đánh giá thiếu bất biến** (mẫu s03-04, s08-03), **thiếu thời gian** (s02-10), **thiếu tốt nhất và xấu nhất** (s03-05). | s09-03, s09-09, s09-11 |
| 7 | **Thiếu phương án thay thế** cho 02.9(b), đi vòng rút gọn (ý tưởng, cách làm, chi phí). Có hai phương án: một công việc với trạng thái là tập, và để chương trình chính đếm \|Y₁\|. | s09-10 |
| 8 | **02.7 thiếu ví dụ ở trang bài toán.** | s09-04 |
| 9 | **02.8 chưa đi hết vòng:** có tính chất và chứng minh, nhưng chưa có dòng kết nối với cận ở s07-04. | s09-13 |

---

## Lỗi còn lại (sửa trước)

1. **lec02-s09-02: mũi tên Combine.** Cho cả hai thẻ (κ₀,2) và (κ₀,4) của Map cùng có mũi tên hội tụ vào ô (κ₀,4) đậm, giống cách vẽ hai bản 2 ở s09-07.
2. **lec02-s09-03 và lec02-s09-11: tệp rỗng.** Hai trang nhắc một bước bao ngoài nhưng không trang nào có bước đó. Sửa bằng hàm bao (xem đề xuất).
3. **lec02-s09-03, ô "số phần khác rỗng: 2".** Sửa thành "từ 2 (Combine chạy ở mọi tác vụ) tới n = 3". Ở s09-11, ô "≤ n" sửa thành "từ Σₚ|𝒦(Zₚ)| tới n".
4. **lec02-s09-08 ↔ lec02-s09-11.** Đề hỏi số cặp đầu ra, lời giải đưa H. Cách sửa: thêm dòng "đầu ra: việc 1 phát D cặp, việc 2 phát 1 cặp (0 khi n = 0)", hoặc sửa đề thành "số cặp gửi".
5. **lec02-s09-11, "số phần khác rỗng".** Ghi rõ "phần của Y₁, ≤ min(m, D)".
6. **lec02-s09-12, hình lưới.** Dải A chỉ có một cột ô, trái với nhãn "nhận N(s + t) giá trị". Có hai cách sửa:
   - vẽ A thành lưới 6 × 6 và tô *trọn* hai hàng, như kiểu vẽ phẳng ở s07-04;
   - hoặc ghi cạnh mỗi ô của dải "= 6 số". Đổi nhãn trên thành "N = 6: nhận 6·(2+3) = 30 giá trị ≤ q".
7. **lec02-s09-13: ν** dễ đọc nhầm thành v. Đổi thành σ, hoặc viết thẳng s + t.
8. **lec02-s09-00:** đưa lại câu dẫn đường (xem đề xuất).

---

## Đề xuất trình bày (theo trang)

### lec02-s09-00
- Thêm câu hỏi dẫn đường: **"Phép gộp nào cho Combine dùng được ngay; phép nào phải đổi khóa hay thêm một công việc?"**
- Dòng từ khóa ghi kèm câu trả lời ngắn: "số lớn nhất: gộp ngay · loại bản trùng: khóa là giá trị · số giá trị phân biệt: hai công việc · cận dưới: bước đầu".

### Bài 02.6 (s09-01 → s09-03): đưa ý tưởng và mã giả lên trước hình

**s09-01:** nửa dưới trang đang trống.
- **Lượt bấm 0:** câu hỏi trắc nghiệm kiểu s03-06: *"Cùng [2,4] | [9]: mỗi tác vụ gửi max cục bộ, Reduce lấy max: ra? (A) 9 (B) 4 (C) 6,5"*.
- **Lượt bấm 1:** đáp án (A) và ý tưởng một dòng: *"max của phần đủ để gộp tiếp; trung bình của phần thì không, phải gửi (s, c) (s03-07)"*.
- **Lượt bấm 2:** khối mã giả gọn, hai cột:
  - `SỐ-LỚN-NHẤT(X, m, r, h)`
    1. Y ← CÔNG-VIỆC-MAPREDUCE(X, MAP-KHÓA-CHUNG, REDUCE-LỚN-NHẤT, m, r, h) ▷ có Combine: COMBINE là REDUCE-LỚN-NHẤT
    2. nếu Y rỗng: trả "không có" ▷ n = 0: Reduce không chạy
    3. trả x, với (κ₀, x) là cặp duy nhất của Y ▷ bỏ khóa
  - `MAP-KHÓA-CHUNG(i, aᵢ)`: 1. phát (κ₀, aᵢ)
  - `REDUCE-LỚN-NHẤT(κ₀, L)` ▷ L khác rỗng
    1. lớn ← phần tử đầu của L
    2. với mỗi x còn lại của L: nếu x > lớn thì lớn ← x
    3. phát (κ₀, lớn)

**s09-02:**
- Câu "Lời giải" thay bằng "Chạy tay SỐ-LỚN-NHẤT".
- Sửa mũi tên như lỗi 1.
- Dòng ở lượt bấm 3 thêm một nhánh mờ dưới cột Reduce: "nếu Combine phát trung bình: (κ₀,3), (κ₀,9) → 6 ≠ 5". Tô xám, nhãn "chia quá sớm (s03-07)". Sinh viên khi đó *nhìn thấy* hai nhánh cạnh nhau, giống hình s03-07.

**s09-03:** trang trống nửa dưới. Thêm ba dòng vào bảng:
- **Bất biến:** "max các giá trị chờ gửi của κ₀ luôn bằng max cả tệp: [2,4], [9] → [4], [9] → 9".
- **Thời gian:**
  - không Combine: một reducer so n − 1 lần, tức lệch tải (s02-10);
  - có Combine: (n/m − 1) + (m − 1) lần so, như phép cộng;
  - bộ nhớ reducer: một số.
- **Tệp rỗng:** "dòng 2 của SỐ-LỚN-NHẤT".

Cột H sửa như lỗi 3. Ghi thêm "tốt nhất m, xấu nhất n" để nối với s03-05.

### Bài 02.7 (s09-04 → s09-07)
- **s09-04:**
  - Thêm "ví dụ (2,4,2) | (4)" vào đề.
  - Viết lý do Map phát {η}: "Combine phát tập, nên Map cũng phát tập".
  - Thêm vế "khác rỗng vì L khác rỗng (s02-04)".
- **Gộp s09-05 và s09-06 thành một trang** (−1 trang):
  - (a) thu còn một dòng: "x ∈ T ∪ T′ ⟺ x ∈ T ∨ x ∈ T′; ∨ kết hợp, giao hoán nên ∪ cũng vậy". Bỏ hình ba vòng tròn, vì ba vòng tô cùng màu nên hình không thêm thông tin.
  - (b) giữ hai dòng quy nạp và hình s09-06 có số cụ thể.
  - Nhãn trên hình thêm "rồi hợp (Reduce)". Dưới hình ghi: "hình nhìn mọi khóa cùng lúc; mỗi reducer chỉ thấy một khóa (trang sau)".
- **s09-07:** câu lời giải thay bằng mã giả ngắn:
  - `LOẠI-TRÙNG(X, m, r, h)`: 1. trả CÔNG-VIỆC-MAPREDUCE(X, MAP-BỘ-LÀM-KHÓA, REDUCE-LOẠI-TRÙNG, m, r, h) ▷ COMBINE là REDUCE-LOẠI-TRÙNG
  - `MAP-BỘ-LÀM-KHÓA(i, η)`: 1. phát (η, {η})
  - `REDUCE-LOẠI-TRÙNG(η, L)`: 1. phát (η, ⊕L) ▷ ⊕L = {η}, viết gọn η

  Dưới cột Reduce thêm nhãn "D = 2 khóa: 2 lần gọi".

### Bài 02.9 (s09-08 → s09-11)

**s09-08:**
- Đổi ví dụ thành **[2,4,2] | [4]**, cùng dữ liệu với 02.7. Ví dụ này cho thấy cả hai hiện tượng:
  - Combine có tác dụng: 4 cặp còn 3.
  - Có giá trị chung giữa hai phần: số 4.
- Hình Venn ở s09-10 giữ nguyên số liệu: T = {2,4}, T′ = {4}, 2 + 1 = 3 ≠ 2. Chỉ cần đổi nhãn.
- Sửa câu (b) như lỗi 4.

**s09-09:**
- Bỏ bảng tĩnh. Thay bằng: "(a) là LOẠI-TRÙNG với bộ là số nguyên; chạy tay như s09-07".
- Phần trống dùng cho **hình trục số** từ 0 tới 4, kiểu s04-06 (tốt nhất / ví dụ / xấu nhất):

  | Chấm | Giá trị | Nhãn |
  |---|---|---|
  | D | 2 | tốt nhất: mỗi giá trị chỉ ở một phần, như [2,2,2] \| [4] |
  | Σₚ\|𝒦(Zₚ)\| | 2 + 1 = 3 | ví dụ, Combine đủ |
  | n | 4 | không Combine, hoặc không phần nào có số lặp |

- Dòng công thức sửa thành **D ≤ Σₚ|𝒦(Zₚ)| ≤ H ≤ n**. Thêm một dòng lý do cho D ≤ H: "mỗi giá trị cần ít nhất một cặp".

**s09-10:**
- Mở trang bằng câu hỏi *"Mỗi phần gửi số phân biệt của mình, Reduce cộng: ra? (A) 2 (B) 3 (C) 4"*. Đáp án (B) hiện cùng hình Venn.
- **Lượt bấm 2:** ba dòng ý tưởng. Đây vừa là phương án thay thế đi vòng rút gọn, vừa trả lời câu hỏi "vì sao hai công việc":
  1. "Số đếm không gộp được, giống trung bình: đếm sớm làm mất thông tin *giá trị nào*."
  2. "Gộp được nếu trạng thái là tập: Map phát (κ₀, {a}), Combine ∪, Reduce đếm |⊕L|. Nhưng một reducer nhận tới Σₚ|Tₚ| ≥ D số, có thể vượt q (s06-05). Để chương trình chính đếm |Y₁| thì một máy đọc D cặp."
  3. "Vì vậy biến giá trị thành khóa để chia tải: việc 1 loại trùng, việc 2 đếm có Combine, nên chỉ gửi ≤ min(m, D) số."

**Trang mã giả 02.9(b)** (lấy từ trang dôi ra khi gộp s09-05 với s09-06):
- `ĐẾM-PHÂN-BIỆT(X, m, r, h)`
  1. Y₁ ← LOẠI-TRÙNG(X, m, r, h) ▷ việc 1 = câu (a), D cặp
  2. Y₂ ← CÔNG-VIỆC-MAPREDUCE(Y₁, MAP-ĐẾM-MỘT, REDUCE-CỘNG, m, r, h) ▷ COMBINE là REDUCE-CỘNG
  3. nếu Y₂ rỗng: trả 0 ▷ tệp rỗng
  4. trả x, với (κ₀, x) là cặp duy nhất của Y₂
- `MAP-ĐẾM-MỘT(a, a)`: 1. phát (κ₀, 1)
- Bất biến, một dòng: "sau việc 1, mỗi giá trị đúng một cặp, nên tổng các số 1 bằng D".

**s09-11:**
- Hình lên đầu trang. Chia "đầu ra việc 1" thành hai phần, ví dụ (2,2) | (4,4) hoặc cả hai trong một phần.
- Thêm lớp COMBINE giữa MAP-ĐẾM-MỘT và REDUCE-CỘNG. Nhãn: "2 còn 1 nếu cùng phần", để ô "số phần khác rỗng" có hình minh họa.
- Bảng H (sửa như lỗi 3, 5) và dòng tệp rỗng ("dòng 3 trả 0") hiện ở lượt bấm cuối.
- Thêm cột "đầu ra": việc 1 phát D cặp; việc 2 phát 1 cặp.

### Bài 02.8 (s09-12, s09-13)
- **s09-12:**
  - Sửa hình như lỗi 6.
  - Đề ghi "s hàng **trọn** của A, t cột **trọn** của B".
- **s09-13:**
  - Đổi ν thành σ.
  - Kẻ vạch ngang nét đứt ở mức 100, nhãn "σ²/4 = q²/(4N²) = 100".
  - Ở cột s = 5, thêm ngoặc dọc từ đỉnh 75 lên vạch, nhãn "phạt (s − t)²/4 = (5 − 15)²/4 = 25". Mỗi thành phần của công thức khi đó có một chỗ trên hình.
  - Thêm dòng kết: *"N² = 10⁶ ô, mỗi reducer ≤ 100 ô: cộng qua mọi reducer cho Σ q_ω² ≥ 4N⁴ (s07-04); Bài tập 02.5 cho ρ ≥ 100, H ≥ 2·10⁸."*

---

## Ngân sách trang (NT-DSFA-16)

- **Hiện trạng:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đúng bằng trần. Mạch 9 (14 trang) nằm sau "Tài liệu tham khảo". Tôi tiếp tục coi mạch 9 là phần bài tập ngoài trần.
- **Các đề xuất trên không làm mạch 9 thêm trang nào:**
  - Gộp s09-05 với s09-06: −1 trang.
  - Trang mã giả 02.9(b): +1 trang.
  - Mọi thay đổi khác (câu hỏi, mã giả 02.6 và 02.7, bất biến, trục số, chú thích biểu đồ) đặt vào phần trống sẵn có: nửa dưới s09-01, s09-03, s09-08, s09-09.
- **Nếu tác giả vẫn giữ s09-05 và s09-06 riêng:** đặt mã giả 02.9(b) ở cột trái s09-10, lượt bấm 3. Ba dòng ý tưởng thu thành hai dòng dưới hình Venn. Mạch vẫn giữ 14 trang.
- **Nếu tính mạch 9 vào phần giảng:** bài vượt trần 14 trang. Khi đó cần chuyển cả mạch sang phụ lục; gộp trong mạch không đủ để về trần.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,0 |
