# Nhận xét của Claude CLI (thay Codex): mạch 9 "Bài tập trên lớp", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 14 trang (lec02-s09-00, lec02-s09-01, lec02-s09-02, lec02-s09-03, lec02-s09-04, lec02-s09-05, lec02-s09-06, lec02-s09-07, lec02-s09-08, lec02-s09-09, lec02-s09-10, lec02-s09-11, lec02-s09-12, lec02-s09-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach9-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản chỉnh sửa lần 4, mạch 9 "Bài tập trên lớp" (lec02-s09-00 … lec02-s09-13)

Tôi đã đọc 14 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và các phần liên quan trong `cac-mach-khac.md` (s02-03, s02-04, s02-10, s03-01 → s03-09, s06-05, s07-04, s07-06, s07-10, s08-03).

## Tóm tắt

**Lần này sửa nhiều và đúng chỗ.** Phần lớn lỗi "sửa trước" của lần trước đã được xử lý:

- **Có mã giả hàm bao:** SỐ-LỚN-NHẤT (s09-02), LOẠI-TRÙNG (s09-07), ĐẾM-PHÂN-BIỆT (s09-11). Mỗi khối có tên hàm con, gọi lại CÔNG-VIỆC-MAPREDUCE, và hình chạy tay đặt ngay sau mã giả.
- **Tệp rỗng có dòng mã riêng:** SỐ-LỚN-NHẤT dòng 2, ĐẾM-PHÂN-BIỆT dòng 3. Bảng s09-03 dẫn đúng "dòng 2". Cụm "chương trình chính" không còn xuất hiện.
- **Mũi tên Combine ở s09-02 đã đúng:** hai thẻ (κ₀,2) và (κ₀,4) cùng hội tụ vào ô (κ₀,4) đậm.
- **Lưới s09-12 đã đúng:** A vẽ thành lưới 6 × 6 với hai hàng trọn, có nhãn N = 6, dòng "nhận 6·(2+3) = 30".
- **Biểu đồ s09-13 có chú thích đủ:** vạch nét đứt "q²/(4N²) = 100", ngoặc "(s−t)²/4 = 25" ở cột s = 5, nhãn 75.
- **Đề 02.7 (s09-04) có ví dụ (2,4,2) | (4).**
- **Bảng s09-11:** thêm cột "đầu ra" (D; 1), ghi rõ "số phần khác rỗng **của Y₁**", và hình nay đứng trước bảng.
- **s09-10 thêm một câu trả lời** cho câu hỏi "vì sao không gộp tập": "một reducer giữ cả D giá trị".

**Vẫn chưa làm:**

- Câu dẫn đường ở s09-00.
- Bước ý tưởng *trước* mã giả của 02.6.
- Thân các hàm con (MAP-KHÓA-CHUNG, REDUCE-LỚN-NHẤT, MAP-BỘ-LÀM-KHÓA, MAP-ĐẾM-MỘT).
- H "có Combine" vẫn ghi như số đúng, chưa ghi là khoảng.
- Ví dụ 02.9 vẫn là [2,4] | [2].
- Chưa có bất biến, thời gian, tốt nhất và xấu nhất.
- Ký hiệu ν.
- Lớp Combine trong hình và mã giả của công việc 2.

**Có một lỗi mới, do bản sửa trước gây ra.** Lần trước thêm chữ "tức (η, η)" ở s09-07. Từ đó ba trang dùng ba cách viết khác nhau cho cùng một cặp:

| Trang | Cách viết |
|---|---|
| đề s09-04 | Map phát (η, η) |
| lời giải và hình s09-07 | (η, {η}) |
| chú thích mã giả s09-07 | REDUCE-LOẠI-TRÙNG làm Combine phát (η, η) |
| s09-09 và s09-11 | (2,2), (4,4) |

Sinh viên không biết Combine thật sự phát gì (xem lỗi 1).

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt trang mạch 9 và những gì mạch 1–8 đã dạy.)*

### 1. Ý đồ của phần này

"Phần này có bốn bài tập. Ba bài đầu là thống kê trên tệp số: số lớn nhất, loại bản trùng, đếm số giá trị khác nhau. Với mỗi bài, em viết hàm bao gọi CÔNG-VIỆC-MAPREDUCE, chạy tay, chứng minh đúng và đếm số cặp H. Dòng cuối s09-02 (max gộp được, trung bình thì không) và dòng '∪ kết hợp, giao hoán … làm Combine được' ở s09-07 cho em đoán ý chung: kiểm xem phép gộp có thỏa giả thiết của Combine ở s03-04 không. Nếu không thỏa (đếm phân biệt), phải đổi khóa hoặc thêm một công việc. Bài cuối chứng minh mỗi reducer phủ nhiều nhất q²/(4N²) ô, là bước đầu của cận ρ ≥ 2N²/q."

- **Câu hỏi chung của cả mạch:** em phải tự ghép từ s09-02 và s09-07. Trang mở đầu chỉ liệt kê bốn chủ đề, nên phần này **không rút ra được từ trang chiếu (lec02-s09-00)**.

### 2. Từng phương pháp

**a) SỐ-LỚN-NHẤT (s09-01 → s09-03)**

- *Ý tưởng:* mọi số dùng chung khóa κ₀. Reduce lấy max. Chính hàm Reduce làm Combine, nên mỗi tác vụ chỉ gửi max của mình.
- *Từng bước* (mã giả và hình s09-02):
  - Tác vụ 1 phát (κ₀,2), (κ₀,4). Tác vụ 2 phát (κ₀,9).
  - Combine ở tác vụ 1 gộp hai thẻ thành (κ₀,4), nên 3 cặp còn 2.
  - Reducer nhận [4, 9] và ra 9.
  - Hàm bao: nếu Y rỗng thì báo "không có". Nếu không, bỏ khóa và trả 9.
- *Vì sao đúng* (s09-03): max không đổi khi hoán vị. Max kết hợp, giao hoán, nên gộp trước vẫn đúng.
- *Khác trung bình (s03-07):* max cục bộ 4, 9 cho 9, đúng. Trung bình cục bộ 3, 9 cho 6, sai. Vì sao max không cần thêm "số lượng" như cặp (s, c) thì em tự suy ra, trang không nói.
- *Chỗ vướng:*
  - Thân REDUCE-LỚN-NHẤT chỉ có trong câu "phát (κ₀, max L)". Em hiểu được, nhưng không thấy L khác rỗng nằm ở đâu.
  - Bảng s09-03 ghi "có Combine: số phần khác rỗng: 2", như một con số chắc chắn. Nhưng s03-01 dạy rằng Combine có thể không được gọi. Vậy H là 2 hay có thể là 3? **Không rút ra được từ trang chiếu (lec02-s09-03).**

**b) LOẠI-TRÙNG (s09-04 → s09-07)**

- *Ý tưởng:* lấy chính bộ làm khóa. Các bản trùng về cùng một reducer, và reducer chỉ phát một bản.
- *Từng bước* (hình s09-07):
  - Tác vụ 1 phát (2,{2}), (4,{4}), (2,{2}). Tác vụ 2 phát (4,{4}).
  - Combine chập hai bản 2, nên 4 cặp còn 3.
  - Khóa 2: [{2}] ra 2. Khóa 4: [{4},{4}] từ hai tác vụ, ra 4.
- *Vì sao đúng:*
  - ∪ kết hợp, giao hoán (s09-05).
  - Loại ở từng tác vụ rồi hợp lại cũng bằng loại trùng cả dãy (hình s09-06).
  - Mọi L của khóa η có ⊕L = {η}.
- *Khác max:* khóa là chính giá trị, nên có nhiều reducer, mỗi giá trị một reducer.
- *Chỗ vướng:*
  - Đề ghi Map phát (η, η), lời giải lại phát (η, {η}). Vì sao phải đổi thì **không rút ra được từ trang chiếu (lec02-s09-04, lec02-s09-07)**.
  - Mã giả nói REDUCE-LOẠI-TRÙNG làm Combine và "phát (η, η)". Nhưng hình cho Combine phát (2,{2}), và Reduce nhận [{4},{4}]. Vậy Combine phát cặp nào? **Không rút ra được từ trang chiếu (lec02-s09-07).**
  - Hình s09-06 áp Δ lên cả dãy nhiều khóa, còn mỗi reducer ở s09-07 chỉ thấy một khóa. Hai cách nhìn này nối nhau thế nào thì trang không nói.

**c) Tập giá trị phân biệt, câu (a) (s09-09)**

- *Ý tưởng:* chính là LOẠI-TRÙNG, với bộ là số nguyên. Bảng tĩnh cho thấy khóa 2 có (2,2) ở cả hai tác vụ, khóa 4 có (4,4).
- *Chỗ vướng:*
  - Ví dụ [2,4] | [2] không có số lặp trong một phần, nên Combine không bớt được cặp nào: 2 ≤ 3 ≤ 3. Em không thấy Combine có tác dụng gì ở bài này. **Không rút ra được từ trang chiếu (lec02-s09-09).**
  - H trong "D ≤ H ≤ n" là H có hay không có Combine? Trang không ghi.

**d) ĐẾM-PHÂN-BIỆT, câu (b) (s09-10, s09-11)**

- *Ý tưởng:* cộng số phân biệt của từng phần thì sai, vì số 2 ở phần giao bị đếm hai lần (Venn: 2 + 1 = 3, đúng ra là 2). Vì vậy việc 1 loại trùng, việc 2 đổi mỗi giá trị thành (κ₀,1) rồi cộng.
- *Từng bước* (hình s09-11): (2,2), (4,4) → (κ₀,1), (κ₀,1) → κ₀: [1,1] → (κ₀,2). Tệp rỗng thì trả 0.
- *Vì sao đúng:* sau việc 1, mỗi giá trị còn đúng một cặp. Trang không ghi câu này; em tự suy ra.
- *Khác các bài trước:* hai công việc nối nhau, như s07-06.
- *Chỗ vướng:*
  - **lec02-s09-10:** trang có câu "gộp tập cũng đúng, nhưng một reducer giữ cả D giá trị". Nhưng ở cách hai công việc, việc 2 cũng dồn về một reducer κ₀. Vậy hai cách khác nhau ở đâu (reducer nhận D tập con, so với nhận vài số đã cộng)? **Không rút ra được từ trang chiếu.**
  - **lec02-s09-11:** bảng có cột "H, có Combine" cho việc 2. Nhưng mã giả dòng 2 không khai Combine, và hình không có lớp Combine. Em không biết Combine của việc 2 là hàm nào, và "số phần khác rỗng của Y₁" trông ra sao.

**e) Reducer phủ nhiều ô nhất (s09-12, s09-13)**

- *Ý tưởng:* cùng ngân sách s + t, tích st lớn nhất khi chia đều.
- *Từng bước:*
  - Lưới N = 6: 2 hàng trọn và 3 cột trọn phủ 6 ô, reducer nhận 30 giá trị.
  - Với s + t = 20, cột s = 10 đạt 100. Cột s = 5 chỉ đạt 75, thiếu đúng khoản 25.
- *Chỗ vướng:*
  - Vì sao s + t = 20 (tức q/N = 2·10⁴/1000) thì em phải tự tính.
  - Từ "mỗi reducer ≤ 100 ô" tới "ρ ≥ 100", phải cộng qua mọi reducer để phủ N² = 10⁶ ô. Bước này **không rút ra được từ trang chiếu (lec02-s09-13)**; em phải lật lại s07-04 và s07-10.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| (κ₀, max L) (s09-02) | Mọi số chung một khóa. Reducer phát số lớn nhất của danh sách. | Đủ. |
| Bảng H: n = 3; 2; 0 cặp (s09-03) | Không Combine thì mỗi số một cặp. Có Combine thì mỗi phần khác rỗng gửi một cặp. Tệp rỗng thì không gửi gì. | Ô "2" thực ra là cận dưới, H nằm trong [2, 3]. Trang chưa nối với Σₚ\|𝒦(Zₚ)\| ≤ H ≤ \|Z\| ở s03-05. |
| Δ(η₁…η_λ) = ⊕({η₁},…,{η_λ}); Δ(**u**·**u**′) = Δ(**u**) ∪ Δ(**u**′) (s09-04, s09-06) | Tập các bộ khác nhau của một dãy là hợp các tập một phần tử. Loại ở từng tác vụ rồi hợp lại bằng loại cả dãy. | Đủ, nhờ hình có số. |
| Chuỗi ⟺ (s09-05) | Thuộc hợp nghĩa là thuộc tập này "hoặc" tập kia, và phép "hoặc" đổi nhóm được. | Đủ. Hình ba vòng tô cùng màu không thêm thông tin. |
| ⊕L = {η} (s09-07) | Mọi giá trị của khóa η là {η}, hợp lại vẫn là {η}. | Mâu thuẫn với "tức (η, η)" (lỗi 1). |
| D ≤ H ≤ n: 2 ≤ 3 ≤ 3 (s09-09) | D: số giá trị khác nhau. H: số cặp gửi. n: số số đầu vào. | Vì sao D ≤ H thì không nói. Ví dụ nằm đúng ở cận trên, và không rõ H có Combine hay không. **Không rút ra được (lec02-s09-09).** |
| \|T ∪ T′\| < \|T\| + \|T′\| (s09-10) | Hai phần có chung giá trị thì cộng số đếm bị thừa. | Đủ. |
| Bảng H hai công việc (s09-11) | Việc 1 gửi tối đa n cặp và ra D cặp. Việc 2 gửi D cặp (không Combine) và ra 1 cặp. | Cột "có Combine" của việc 2 không có hàm và không có hình. Ô "≤ n" thiếu cận dưới. |
| N(s+t) ≤ q (s09-12) | Reducer nhận s hàng và t cột, mỗi hàng hay cột có N số, tổng không quá q. | Đủ: lưới cho 6·(2+3) = 30. |
| st = (ν² − (s−t)²)/4; st ≤ q²/(4N²) (s09-13) | Số ô bằng một phần tư bình phương tổng, trừ khoản phạt khi s và t lệch nhau. Tổng bị chặn bởi q/N. | Biểu đồ nay chỉ rõ 100 − 25 = 75, đủ. ν vẫn dễ đọc nhầm thành v. Bước tới ρ ≥ 100 **không rút ra được (lec02-s09-13)**. |

---

## Các đề xuất lần trước: đã làm gì, tốt đến đâu

| # (lần trước) | Đề xuất | Trạng thái | Nhận xét |
|---|---|---|---|
| Lỗi 1 | Mũi tên Combine s09-02 | **Đã làm, tốt** | Hai thẻ hội tụ đúng, cùng cách vẽ với s09-07. |
| 2 | Mã giả có tên hàm và hàm bao | **Đã làm phần chính** | Có ba hàm bao, chạy tay đặt ngay sau. Còn thiếu thân MAP-KHÓA-CHUNG, REDUCE-LỚN-NHẤT, MAP-BỘ-LÀM-KHÓA, MAP-ĐẾM-MỘT (chỉ có trong câu văn hoặc trong hình). ĐẾM-PHÂN-BIỆT dòng 2 thiếu "▷ có Combine: REDUCE-CỘNG". |
| Lỗi 2, #5 | Tệp rỗng, "chương trình chính" | **Đã làm, tốt** | SỐ-LỚN-NHẤT dòng 2 và ĐẾM-PHÂN-BIỆT dòng 3. s09-03 dẫn đúng số dòng. |
| Lỗi 6 | Lưới s09-12 | **Đã làm, tốt** | Hàng trọn, N = 6, 30 giá trị. Còn thiếu "≤ q", và đề vẫn ghi "hàng đủ" chứ chưa ghi "hàng trọn" như s07-04. |
| 18 (phần hình) | Chú thích biểu đồ s09-13 | **Đã làm, tốt** | Vạch 100 và ngoặc 25 đúng số. |
| 18 (phần kết) | Dòng nối từ 100 ô tới ρ ≥ 100 | Chưa làm | Thiếu bước cộng qua các reducer. |
| Lỗi 4, #11 | Đề hỏi "số cặp đầu ra" nhưng lời giải đưa H | **Đã làm** | Cột "đầu ra" D; 1. Nên ghi thêm "0 khi n = 0". |
| Lỗi 5 | "số phần khác rỗng" ở s09-11 | **Đã làm một phần** | Đã ghi "của Y₁". Chưa có "≤ min(m, D)", chưa có hình. |
| Lệch #3 | Đánh giá đứng trước chạy tay ở s09-11 | **Đã làm** | Hình đứng trước, bảng hiện ở lượt bấm 3. |
| 13, lệch #8 | Ví dụ ngay trong đề 02.7 | **Đã làm** | |
| 17 | Phương án một công việc với trạng thái là tập | **Đã làm một phần** | Có một câu, nhưng chưa so được với hai công việc (xem đề xuất s09-10). |
| 21 | Đối chiếu max với trung bình | Giữ như lần trước | Vẫn là dòng kết luận ở lượt bấm 3, chưa phải ý tưởng đặt trước. |
| Lỗi 3 | H có Combine chỉ là cận dưới | Chưa làm | s09-03 và s09-11. |
| 12, Lỗi 8 | Câu dẫn đường ở s09-00 | Chưa làm | |
| 9 | Ví dụ 02.9 thành [2,4,2] \| [4] | Chưa làm | |
| 10, Lỗi 7 | ν | Chưa làm | |
| Lỗi 5 (cũ) | 𝓕 "khác rỗng vì L khác rỗng" | Chưa làm | |
| 15, 16, 20 | Bất biến, thời gian, tốt nhất và xấu nhất | Chưa làm | Nửa dưới s09-03 vẫn trống. |
| 19 | Gộp s09-05 với s09-06; ghi "nhìn mọi khóa cùng lúc" | Chưa làm | Không bắt buộc về ngân sách (xem cuối). |
| Lệch #5 | Điểm cài đặt (kiểu của Combine, Hadoop có thể không gọi Combine) | Chưa làm | Đây chính là gốc của lỗi mới ở s09-07. |

---

## Đối chiếu trình tự của tác giả (NT-DSFA-14)

Mạch 9 là mạch bài tập. Mỗi bài thiết kế nên đi vòng rút gọn: **bài toán + ví dụ → ý tưởng → mã giả + chạy tay → đánh giá**. Mạch không nêu lại ứng dụng, đúng quy tắc "ứng dụng nêu một lần ở mạch 1" (s01-11).

| # | Chỗ lệch | Trang |
|---|---|---|
| 1 | **02.6: không có bước ý tưởng trước mã giả.** Đối chiếu max với trung bình đứng sau hình chạy tay, nên chỉ đóng vai kết luận. | s09-01, s09-02 |
| 2 | **Mã giả chưa đủ bước:** thân các hàm con chưa viết thành khối có tên. ĐẾM-PHÂN-BIỆT chưa khai Combine của việc 2. | s09-02, s09-07, s09-11 |
| 3 | **02.9(a): chạy tay bằng bảng tĩnh,** không hiện dần theo lượt bấm, và ví dụ không cho thấy Combine có tác dụng. | s09-09 |
| 4 | **Thiếu bước cài đặt.** Combine phải phát cùng kiểu với Map, Hadoop có thể không gọi Combine (s03-02), khóa κ₀ dồn mọi cặp về một tác vụ Reduce. Thiếu điểm thứ nhất trực tiếp gây ra lỗi 1. | s09-04, s09-07 |
| 5 | **Đánh giá thiếu bất biến** (mẫu s03-04, s08-03), **thiếu thời gian và bộ nhớ** (s02-10, s03-08), **thiếu tốt nhất và xấu nhất** (s03-05, s08-03). | s09-03, s09-07, s09-09, s09-11 |
| 6 | **Phương án thay thế của 02.9(b)** mới có một câu, chưa có chi phí để so sánh. | s09-10 |
| 7 | **02.8 chưa khép vòng:** thiếu dòng nối với s07-04 và s07-10. | s09-13 |

---

## Lỗi cần sửa trước

1. **lec02-s09-04 ↔ lec02-s09-07 ↔ lec02-s09-09 ↔ lec02-s09-11: cặp được viết theo ba cách.**

   Hiện có ba cách viết:
   - đề s09-04 ghi Map phát (η, η);
   - lời giải và hình s09-07 ghi (η, {η});
   - chú thích mã giả s09-07 ghi Combine phát (η, η), trong khi hình cho Combine phát (2,{2});
   - s09-09 và s09-11 lại dùng (2,2), (4,4).

   Cách sửa gọn nhất là giữ đúng đề:
   - Map phát (η, η). Thêm một dòng: "giá trị η đọc là tập {η}; ⊕ = ∪; φ lấy phần tử duy nhất".
   - Như vậy REDUCE-LOẠI-TRÙNG phát (η, φ(⊕L)) = (η, η), cùng kiểu với Map, nên làm Combine được.
   - Hình s09-07 đổi thẻ thành (2,2), (4,4), (2,2) | (4,4). Reduce nhận "khóa 4: [4, 4]".
   - Sau sửa, ba trang s09-07, s09-09, s09-11 khớp nhau. Câu cài đặt "Combine phải phát cùng kiểu với Map" cũng có chỗ để minh họa.
2. **lec02-s09-03: ô "có Combine: số phần khác rỗng: 2".** Sửa thành "từ 2 (Combine chạy ở mọi tác vụ) tới 3 (không chạy); tổng quát ≤ m". Ghi đúng như s03-08: "Combine ở mọi tác vụ: H ≤ m".
3. **lec02-s09-11: việc 2 có cột "có Combine" nhưng không có Combine.** Mã giả dòng 2 thêm "▷ có Combine: REDUCE-CỘNG". Ô việc 2 sửa thành "từ số phần khác rỗng của Y₁ (≤ min(m, D)) tới D". Ô việc 1 sửa thành "từ Σₚ|𝒦(Zₚ)| tới n".
4. **lec02-s09-00: đưa lại câu dẫn đường** (xem đề xuất).
5. **lec02-s09-13: ν.** Đổi thành σ, hoặc viết thẳng s + t.

---

## Đề xuất trình bày (theo trang)

### lec02-s09-00
- Thêm câu hỏi dẫn đường: **"Phép gộp nào cho Combine dùng được ngay; khi nào phải đổi khóa hay thêm một công việc?"**
- Dòng từ khóa ghi kèm câu trả lời ngắn: "số lớn nhất: gộp ngay · loại bản trùng: khóa là giá trị · số giá trị phân biệt: hai công việc · cận dưới: bước đầu".

### lec02-s09-01: dùng nửa dưới đang trống cho bước ý tưởng
- **Lượt bấm 1:** câu hỏi theo mẫu s03-06: *"Cùng [2,4] | [9]: mỗi tác vụ gửi max cục bộ, Reduce lấy max: ra? (A) 9 (B) 4 (C) 6,5"*.
- **Lượt bấm 2:** đáp án (A) và ý tưởng một dòng: *"Max của một phần đủ để gộp tiếp, nên không cần (s, c) như trung bình (s03-07)."*
- Chuyển dòng cuối của s09-02 lên đây. Hiện dòng đó đang sát chân trang, chuyển đi cũng giải phóng chỗ ở s09-02.

### lec02-s09-02
- Thay câu "Lời giải: (a) …" bằng cột thứ hai ngay trong khối mã giả. Chiều cao trang giữ nguyên:
  - `MAP-KHÓA-CHUNG(i, aᵢ)`: 1. phát (κ₀, aᵢ)
  - `REDUCE-LỚN-NHẤT(κ₀, L)` ▷ L khác rỗng (s02-04): 1. phát (κ₀, max L) ▷ cũng là COMBINE
- Dòng 3 của hàm bao ghi "cặp **duy nhất** của Y".

### lec02-s09-03
Thêm hai dòng vào bảng (nửa dưới trang đang trống), và sửa cột H như lỗi 2:

| | Vì sao đúng | H |
|---|---|---|
| bất biến | max các giá trị chờ gửi của κ₀ luôn bằng max cả tệp: [2,4], [9] → [4], [9] → 9 | |
| thời gian, bộ nhớ | không Combine: một reducer so n − 1 = 2 lần, lệch tải như s02-10; có Combine: tác vụ 1 so 1 lần, reducer so 1 lần; reducer giữ một số | tốt nhất m, xấu nhất n |

### lec02-s09-04
- Sửa như lỗi 1, thêm một dòng: "Combine phải phát cùng kiểu với Map: η đọc là {η}".
- Ghi vế "khác rỗng vì L khác rỗng" cạnh định nghĩa 𝓕.

### lec02-s09-05
- Thay hình ba vòng tròn tô cùng màu bằng hai dòng tính trên dữ liệu ví dụ. Hình có số thì nối được chứng minh với ví dụ:
  - Dòng trên: ({2} ∪ {4}) ∪ {2} = {2,4} ∪ {2} = {2,4}, khung nét đứt quanh hai tập đầu.
  - Dòng dưới: {2} ∪ ({4} ∪ {2}) = {2} ∪ {2,4} = {2,4}, khung nét đứt quanh hai tập sau.
  - Hai kết quả viền đậm, giữa là dấu bằng.

### lec02-s09-06
- Dưới hình thêm một dòng: "hình nhìn mọi khóa cùng lúc; mỗi reducer chỉ thấy một khóa (trang sau)".

### lec02-s09-07
- Sửa thẻ theo lỗi 1. Khối mã giả thêm cột phải:
  - `MAP-BỘ-LÀM-KHÓA(i, η)`: 1. phát (η, η)
  - `REDUCE-LOẠI-TRÙNG(η, L)`: 1. phát (η, η) ▷ φ(⊕L), cũng là COMBINE
- Dưới nhãn "4 còn 3 cặp" thêm "Σₚ|𝒦(Zₚ)| = 2 + 1 = 3 ≤ H ≤ 4" để nối với s03-05.

### lec02-s09-08
- Đổi ví dụ thành **[2,4,2] | [4]**, cùng dữ liệu với 02.7. Ví dụ này cho thấy cả hai hiện tượng:
  - Combine có tác dụng: 4 cặp còn 3, tức D = 2 < H = 3 < n = 4.
  - Có giá trị chung giữa hai phần: số 4.
- Hình Venn ở s09-10 chỉ cần đổi nhãn: phần 1 [2,4,2] có T = {2,4}, phần 2 [4] có T′ = {4}. Số "4 đếm hai lần", 2 + 1 = 3 ≠ 2 giữ nguyên.

### lec02-s09-09
- Bỏ bảng tĩnh. Ghi: "(a) là LOẠI-TRÙNG với bộ là số nguyên; chạy tay đúng như s09-07".
- Chỗ trống dùng cho **hình trục số** từ 0 tới 4, theo kiểu s04-06 (tốt nhất / ví dụ / xấu nhất), mỗi chấm một lượt bấm:

  | Chấm | Giá trị | Nhãn |
  |---|---|---|
  | D | 2 | tốt nhất: mỗi giá trị chỉ ở một phần, như [2,2,2] \| [4] |
  | Σₚ\|𝒦(Zₚ)\| | 3 | ví dụ, Combine chạy ở mọi tác vụ |
  | n | 4 | không Combine, hoặc không phần nào có số lặp |

- Dòng công thức sửa thành **D ≤ Σₚ|𝒦(Zₚ)| ≤ H ≤ n**, kèm lý do cho D ≤ H: "mỗi giá trị cần ít nhất một cặp".

### lec02-s09-10
- Mở trang bằng câu hỏi: *"Mỗi phần gửi số giá trị phân biệt của mình, Reduce cộng: ra? (A) 2 (B) 3 (C) 4"*. Đáp án (B) hiện cùng hình Venn.
- Thay câu "Gộp tập cũng đúng…" bằng bảng hai dòng, hiện ở lượt bấm cuối. Bảng vừa là phương án thay thế đi vòng rút gọn, vừa trả lời câu hỏi "vì sao hai công việc":

  | Phương án | Reducer κ₀ nhận | Reducer κ₀ giữ |
  |---|---|---|
  | một việc: Map phát (κ₀, {a}), Combine ∪, Reduce đếm \|⊕L\| | các tập con, tổng ≥ D số | D số, có thể vượt q (s06-05) |
  | hai việc: việc 1 chia D giá trị cho r reducer theo khóa; việc 2 Combine cộng | ≤ min(m, D) số | một số |

### lec02-s09-11
- Khối mã giả:
  - Dòng 2 thêm "▷ có Combine: REDUCE-CỘNG (s02-04)".
  - Dòng 3 tách thành "3 nếu Y₂ rỗng thì trả 0 ▷ tệp rỗng" và "4 trả x, với (κ₀, x) là cặp duy nhất của Y₂".
  - Cột phải: `MAP-ĐẾM-MỘT(a, a)`: 1. phát (κ₀, 1).
- Hình:
  - Chia "đầu ra việc 1" thành hai phần, (2,2) | (4,4), theo đúng nghĩa CHIA-ĐẦU-VÀO.
  - Thêm cột COMBINE giữa MAP-ĐẾM-MỘT và REDUCE-CỘNG. Phương án hai phần thì không gộp, nhãn "2 phần khác rỗng: 2 cặp".
  - Có thể thêm một lượt bấm với cả hai cặp trong một phần: (κ₀,1), (κ₀,1) gộp thành (κ₀,2), nhãn "2 còn 1".
- Dưới hình thêm bất biến một dòng: "sau việc 1, mỗi giá trị đúng một cặp, nên tổng các số 1 bằng D".
- Bảng H sửa như lỗi 3. Cột đầu ra việc 2 ghi "1 (0 khi n = 0)".

### lec02-s09-12
- Đề đổi "hàng đủ, cột đủ" thành "hàng **trọn**, cột **trọn**" cho khớp s07-04.
- Nhãn dưới hình ghi "nhận 6·(2 + 3) = 30 ≤ q".

### lec02-s09-13
- Đổi ν thành σ.
- Nhãn "s + t = 20" sửa thành "s + t = q/N = 20".
- Thêm dòng kết, hiện ở lượt bấm cuối: *"N² = 10⁶ ô, mỗi reducer ≤ 100 ô ⇒ Σ q_ω² ≥ 4N⁴ (s07-04) ⇒ Bài tập 02.5: ρ ≥ 100, H ≥ 2N²ρ = 2·10⁸."*

---

## Ngân sách trang (NT-DSFA-16)

- **Hiện trạng:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đúng bằng trần. Mạch 9 (14 trang) nằm sau "Tài liệu tham khảo", nên tôi coi mạch 9 là phần bài tập ngoài trần.
- **Mọi đề xuất trên giữ nguyên 14 trang.** Mỗi thay đổi đặt vào chỗ trống có sẵn:
  - câu hỏi và ý tưởng: nửa dưới s09-01;
  - bất biến và thời gian: nửa dưới s09-03;
  - trục số: chỗ bảng tĩnh cũ ở s09-09;
  - bảng phương án: thay câu văn ở s09-10;
  - hàm con: cột phải của các khối mã giả hiện có.
- Không cần gộp s09-05 với s09-06. Nếu tác giả muốn mạch gọn hơn thì gộp hai trang đó (−1 trang), vì hình s09-05 thay bằng hai dòng số sẽ chiếm ít chỗ.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,0 |
