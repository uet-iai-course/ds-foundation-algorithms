# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 7 trang (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 5,5; Mạch dẫn dắt 6,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: Mạch 6 "Tổng kết" (Bài 13, lec13-s06-00 → lec13-s06-06)

## Kể lại như sinh viên

*Tôi đóng vai sinh viên vừa học xong mạch 1–5. Tôi chỉ đọc 7 ảnh trang và chữ trên đó.*

### 1. Ý đồ của phần này

Phần này dạy tôi chọn cách sắp một bảng và cách ghép hai bảng. Căn cứ để chọn là kích thước bảng, bộ nhớ, chỉ mục và điều kiện θ (lec13-s06-00). Phần đi theo thứ tự sau:
- hai bảng gom công thức (lec13-s06-01, lec13-s06-02);
- biểu đồ trả lời câu hỏi mở đầu bằng ms trên bảng mẫu (lec13-s06-03);
- bảng "Chọn khi" cho bốn thuật toán kết nối (lec13-s06-04);
- ba câu tự kiểm tra.

Ba chỗ tôi vẫn chưa kể lại được:

- **Khi nào "ℓ ≫ 3" thì băm thắng.** Bản này đổi "ℓ lớn" thành "ℓ ≫ 3". Đặt nhãn "quét s: 26 lần" cạnh "3 lần · lô 15" thì tôi hiểu được: theo khối đọc lại s ℓ lần, còn băm đi qua mỗi khối 3 lần. Nhưng ở ô M = 25, ℓ = 5 > 3 mà theo khối vẫn nhanh gấp 4 lần (250 so với 1 015,6). Phải lớn hơn 3 bao nhiêu mới là "≫"? Lô (b_b) có ảnh hưởng không? **Không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-03, lec13-s06-04).**
- **Đổi ra ms.** Dòng đầu lec13-s06-03 ghi "40 100 truyền, 200 định vị" và "6 500, 6 000" (không đơn vị). Biểu đồ thì ghi 4 810 và 24 650. Trang không ghi t_T = 0,1 ms, cũng không có phép tính nối hai cặp số này. Tôi phải nhớ lại từ lec13-s01-02. **Không rút ra được từ trang chiếu (lec13-s06-03).**
- **Quy tắc chọn cách sắp.** Biểu đồ cho thấy "lô 5, M = 25" nhanh nhất. Nhưng chọn b_b thế nào, và khi nào dùng chọn thay thế, thì **không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-01).**

### 2. Từng phương pháp

| Phương pháp | Kể được từ trang | Không rút ra được từ trang chiếu |
|---|---|---|
| **Quy tắc chọn kết nối** (bài toán của mạch) | Bốn điều kiện. Theo khối giờ ghi "hay … hay băm phải đệ quy (bảng mẫu, M = 3)", khớp với ô M = 3 có nhãn "đệ quy: M < 11". Ngưỡng của chỉ mục là n_r ≤ 1 hoặc ≤ 3. | Hỏi theo thứ tự nào. "≫" là bao nhiêu. Vì sao n_r ≤ 1 và ≤ 3 (thiếu vế so sánh "một lần quét s: 44 ms") (lec13-s06-04). |
| Sắp xếp–trộn | **Mới:** "p = 8" đặt cạnh "mỗi khối 17 lần". Tôi kiểm được 17 = 2·8 + 1, rồi 3 = 2·1 + 1. | Ý tưởng "tạo đoạn M khối, trộn M − 1 đường" (lec13-s06-01). |
| Khối đệm | "lô 5: p = 2, mỗi khối 5 lần, nhưng 1 288 < 1 848 ms": phần xanh (định vị) ngắn lại. | Vì sao p tăng lên 2. Dòng khối đệm ở lec13-s06-01 không nói p tính theo K = ⌊M/b_b⌋ − 1. Thế p theo công thức dòng trên thì ra p = 1, sai. |
| Chọn thay thế | Đoạn dài ít nhất M khối, trung bình 2M. | Khi nào nên dùng, và bớt được gì (lec13-s06-01). |
| Vòng lặp lồng | Mỗi bản ghi của r quét hết s. | Không có chỗ hổng. |
| Theo khối | ℓ đi kèm "quét s: ℓ lần". Thắng khi băm phải đệ quy. | Vì sao trừ 2 (lec13-s06-02). |
| Dùng chỉ mục | Cần chỉ mục trả lời được θ. Chọn khi n_r rất nhỏ. | c_s là gì. Không có cột chỉ mục trên biểu đồ (lec13-s06-02, lec13-s06-03). |
| Trộn | So bằng, đã sắp, G_s vừa bộ nhớ. | G_s. Không có cột trộn (lec13-s06-02, lec13-s06-03). |
| Băm, băm lai | "3 lần"; đệ quy khi M < 11. | Ba lần là đọc, ghi, đọc lại. Vì sao lô 15 giúp băm thắng. Băm lai giữ r_0, s_0 thế nào (lec13-s06-02). |
| Hai đẳng thức phân rã | Đẳng thức thứ nhất đúng với mọi θ; đẳng thức thứ hai cần so bằng. | Mỗi đẳng thức là nền của thuật toán nào, và quyết định nhánh nào trong quy tắc (lec13-s06-01). |

### 3. Từng công thức chính

- **p = ⌈log_{M−1}(b_r/M)⌉** (lec13-s06-01): trang không gọi tên b_r/M là "số đoạn đầu", cũng không gọi M − 1 là "số đường trộn". **Không rút ra được.**
- **b_r(2p+1)**: **kể được** "mỗi khối đi qua 2p + 1 lần", nhờ p = 8, 1, 2 đặt cạnh 17, 3, 5 ở lec13-s06-03. Đây là liên kết ví dụ–toán đầu tiên của mạch đi trọn một vòng.
- **2⌈b_r/M⌉ + b_r(2p−1)** và bản có lô: không biết số hạng nào là tạo đoạn (khối liền), số hạng nào là các lượt trộn (xen kẽ). **Không rút ra được (lec13-s06-01).**
- **⌈b_r/(M−2)⌉ b_s + b_r; 2ℓ**: kể được "ℓ lần quét s, cộng một lần đọc r". Ý "−2 là một khối đệm của s và một khối ra" **không rút ra được (lec13-s06-02).**
- **b_r(t_T+t_S) + n_r c_s (ms)**: c_s chưa định nghĩa trên trang, và cột này đang ghi đơn vị "truyền". **Không rút ra được (lec13-s06-02).**
- **≤ 3(b_r+b_s) + 4n_h; ≤ 2(⌈b_r/b_b⌉+⌈b_s/b_b⌉) + 4n_h**: số 3 khớp nhãn "3 lần". Số hạng định vị chia cho b_b chính là lý do lô 15 thắng, nhưng trang không chỉ ra điều đó. n_h, r_0, s_0 **không rút ra được (lec13-s06-02).**
- **M ≳ √(b_s b_b)** và **"M < 11"**: muốn nối hai số này thì phải biết b_s = 100 (bảng sinh viên), mà trang không ghi. **Không rút ra được (lec13-s06-03, lec13-s06-04).**
- **ℓ ≫ 3**: kể được ý so "số lần quét s" với "3 lần đọc mỗi khối". Hằng số ẩn trong "≫" **không rút ra được** (xem mục đề xuất 1).

**Kết luận mục Kể lại.** Bản này đã vá được mâu thuẫn "ℓ = 100 nhỏ, ℓ = 26 lớn", nhờ thêm nhánh "băm phải đệ quy" và nhãn "M < 11". Chuỗi p → 2p + 1 → "mỗi khối 17 lần" đã liền. Nhưng quy tắc mới "ℓ ≫ 3" chỉ đếm lần truyền, mà chính bài giảng kết luận rằng đếm lần truyền thì chọn sai (xem phần dưới). Ý tưởng và cách chạy của quy trình chọn vẫn chưa có trên trang.

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|
| 1. Đặt ngưỡng ℓ\* kèm một dòng chứng minh; sửa "Đòi hỏi" của băm; thêm vế so sánh cho n_r; sửa lec13-s06-00 | lec13-s06-00 và lec13-s06-04 đổi "ℓ lớn" thành **"ℓ ≫ 3"**. Ô theo khối ở lec13-s06-04 đổi dấu chấm phẩy thành **"hay"**, thêm "hay băm phải đệ quy (bảng mẫu, M = 3)". "Đòi hỏi M ≳ √(b_s b_b)" giữ nguyên. Không có vế 44 ms. | **Một phần, có lỗi mới.** Lỗi "dấu chấm phẩy nghĩa là và" đã hết, và mâu thuẫn ở ô M = 3 đã được giải. Nhưng "ℓ ≫ 3" thiếu số hạng định vị 80/b_b. Với lô 1 thì quy tắc này sai, xem đề xuất 1. |
| 2. Đổi lec13-s06-04 thành listing, đặt biểu đồ ngay sau làm ví dụ chạy tay | Không làm. Biểu đồ vẫn đứng trước bảng điều kiện. | **Chưa làm.** Vẫn là chỗ lệch trình tự lớn nhất. |
| Biểu đồ lec13-s06-03: p, kích thước "gấp 100", phép đổi ra ms, tiêu đề, bỏ nhãn trùng | **Đã thêm** p = 8, 1, 2; "10 000 · 40 000 khối"; "ℓ = 26 ≫ 3"; "đệ quy: M < 11". **Chưa thêm** phép đổi ra ms; "6 500, 6 000" vẫn không đơn vị; tiêu đề vẫn hỏi "bao nhiêu lần đọc ghi"; "quét s: ℓ lần" vẫn lặp ℓ; nhãn "mỗi khối 13 lần" vẫn khác kiểu với "3 lần · lô 5". | **Khá tốt.** Nhãn p là phần làm tốt nhất của vòng này. |
| 3. Biến hai bảng thành thẻ: cột định vị, ý tưởng một câu, định nghĩa tại chỗ | lec13-s06-01 và lec13-s06-02 không đổi. | **Chưa làm.** Cột "Bảo đảm" vẫn ghi "đúng" năm lần. G_s, c_s, n_h, r_0, s_0 vẫn chưa định nghĩa. |
| 4. Đáp án để ở ghi chú; sửa chỗ của bài 13.6 | lec13-s06-05 không có lượt bấm (đúng luật). lec13-s06-06 vẫn ghi "13.6–13.15 trong tệp bài tập", trong khi lec13-s03-10 có nhãn "Bài tập 13.3 và 13.6". | **Chưa sửa** chỗ của 13.6. |
| Luật chung: không `fragment`, không ứng dụng, 7 trang | Mạch không có lượt bấm, không có trang ứng dụng, vẫn 7 trang. | **Đúng luật.** |

---

## Đối chiếu trình tự NT-DSFA-14

Bài toán riêng của mạch là **chọn thuật toán**. Thuật toán chính là quy trình chọn. Các thuật toán sắp và kết nối chỉ được nhắc lại ở dạng rút gọn.

| Bước | Hiện trạng | Chỗ lệch |
|---|---|---|
| Bài toán | lec13-s06-00 (phụ đề) | Trang bìa nêu luôn đáp án (quy tắc) trước khi có dữ liệu. Câu hỏi mở đầu ở lec13-s01-05 chỉ được nhắc lại ở tiêu đề lec13-s06-03. |
| Ví dụ | lec13-s06-03 | Ví dụ đứng **sau** hai bảng công thức và **trước** quy tắc. Nó đóng vai lời giải nhưng không chạy theo quy trình nào. |
| Ứng dụng | Không có | Đúng luật (đã nêu ở lec13-s01-11). |
| Tính chất (có chứng minh) | Hai đẳng thức phân rã ở lec13-s06-01 | Đây là lý do của nhánh "θ có phải so bằng", nhưng lại nằm lẫn với chi phí sắp. **Thiếu tính chất then chốt** (ngưỡng giữa theo khối và băm) và một dòng chứng minh. |
| Ý tưởng | Không có | Thiếu câu "đổi mọi chi phí ra cùng một đơn vị, rồi so". |
| Mã giả và chạy tay ngay sau | lec13-s06-04 là bảng, không phải quy trình. Biểu đồ đứng trước bảng. | **Lệch lớn nhất.** Không có thứ tự các câu hỏi. Không có quy tắc chọn cách sắp. |
| Cài đặt | Không có | Thiếu một dòng: n_r chỉ là ước lượng; khóa lệch thì băm tràn rồi đệ quy; quan hệ nhỏ làm quan hệ ngoài hoặc quan hệ dựng. |
| Đánh giá | Chi phí ở lec13-s06-02 | Thiếu cột định vị, trong khi định vị quyết định thắng thua. Quy trình bỏ qua những số hạng nào cũng không được nói. |
| Cải tiến | Các dòng lec13-s06-01 và lec13-s06-02 xếp theo thứ tự cải tiến | Không nói mỗi bước bớt được gì so với bước trước. |
| Bài tập | lec13-s06-05 | **Tốt.** Ba câu kiểm ba nhánh, và đều làm được chỉ với trang của mạch: câu 1 cho p = 2; câu 2 cho ℓ = 100, 101 000 lần truyền; câu 3 cho 3 × 24,6 > 44 nên chọn quét. |

---

## Vấn đề còn lại theo trang

**lec13-s06-00**
- "ℓ ≫ 3" là quy tắc đếm lần truyền, nên sai khi lô nhỏ (đề xuất 1).
- "ngoài vài bản ghi: chỉ mục" thiếu điều kiện "có chỉ mục trả lời θ".
- Phụ đề hứa quy tắc chọn cách sắp nhưng không trang nào có.

**lec13-s06-01**
- Hai dòng phân rã là tính chất của kết nối, không phải kết quả về sắp.
- Dòng khối đệm không nói p tính theo K.
- "Bỏ lần ghi cuối" là quy ước đếm, không phải "giả thiết không được bỏ".
- Thiếu cột "Chọn khi".

**lec13-s06-02**
- Cột "Bảo đảm" không mang thông tin.
- Dòng chỉ mục tính bằng ms, các dòng khác đếm lần.
- G_s, c_s, n_h, r_0, s_0 chưa định nghĩa trên trang.
- Vai r và s đảo nhau: ở theo khối, s là bảng lớn (đăng ký học); ở băm, s là quan hệ dựng (bảng nhỏ). Trang không nói điều này.

**lec13-s06-03**
- Dòng 1 thiếu đơn vị và thiếu phép đổi ra ms. Nhãn "t_S = 40 t_T" quá nhỏ.
- Ba ô dùng ba thang riêng, nên chiều cao cột không so được giữa các ô: cột 105 208 trông gần bằng cột 24 650.
- Trục ba ô dưới không ghi "ms".
- Nhãn lặp: "ℓ = 100" và "quét s: 100 lần".
- Nhãn băm không đồng nhất: "mỗi khối 13 lần" so với "3 lần · lô 5".

**lec13-s06-04**
- Băm: "Đòi hỏi M ≳ √(b_s b_b)", nhưng cùng trang lại nói băm chạy được ở M = 3 bằng đệ quy. Đây là điều kiện "một lượt", không phải đòi hỏi.
- Chỉ mục: thiếu vế so sánh (một lần quét s: 44 ms).
- Theo khối: "ℓ nhỏ" chưa có ngưỡng.

**lec13-s06-06**
- Chỗ của bài 13.6 vẫn lệch với lec13-s03-10.

---

## Đề xuất (theo thứ tự ưu tiên, giữ đúng 7 trang)

### 1. Sửa "ℓ ≫ 3" thành một ngưỡng có lô, đo bằng "lần quét s" (sửa trước tiên)

**Vì sao phải sửa.** "ℓ ≫ 3" so số lần truyền: theo khối đọc s ℓ lần, băm đọc mỗi khối 3 lần. Nhưng chính bài giảng kết luận ở lec13-s07-13: *"Trên đĩa từ, đếm lần truyền chọn sai."* Có ba chỗ cho thấy quy tắc này sai:

- **Bài 13.9(d), lec13-s07-12.** Ở M = 29, ta có ℓ₁ = 30 ≫ 3, băm chạy một lượt, đủ bộ nhớ. Theo quy tắc ở lec13-s06-00 thì phải chọn băm. Thực tế theo khối tốn 158·30 + 80 = 4 820 ms, còn băm tốn ít nhất 19 090 ms, chậm gần 4 lần.
- **Ô "gấp 100" trên chính biểu đồ.** Giữ nguyên ℓ = 26 nhưng đổi lô 15 thành lô 1. Định vị của băm khi đó là khoảng 2·50 000·4 = 400 000 ms, nên theo khối (105 208 ms) thắng. Tức là cùng một ℓ, chỉ đổi b_b mà người thắng đổi chiều. Vậy b_b phải có mặt trong quy tắc.
- **Ô M = 25.** ℓ = 5 > 3, nhưng theo khối vẫn nhanh gấp 4 lần.

**Cách sửa trực quan: đo mọi chi phí bằng "số lần quét s".** Sinh viên đã có sẵn đơn vị này: một lần quét đăng ký học tốn 44 ms (lec13-s01-08). Theo khối tốn khoảng ℓ lần quét. Băm tốn bao nhiêu lần quét thì đó chính là ngưỡng:

> **Hệ quả (băm một lượt).** Theo khối thắng khi ℓ ≤ ℓ\*, với
> ℓ\* = thời gian băm / thời gian một lần quét s ≈ (1 + b_r/b_s)·(3 + 2·(t_S/t_T)/b_b) = (1 + b_r/b_s)·(3 + 80/b_b).
>
> *Chứng minh một dòng.* Băm tốn ≈ (b_r+b_s)·(3t_T + 2t_S/b_b). Một lần quét s tốn ≈ b_s·t_T. Chia hai vế cho nhau.
>
> *Bằng lời:*
> - 3 là đọc, ghi, đọc lại;
> - 2/b_b là hai lần định vị cho mỗi lô;
> - 40 là số lần truyền bằng một lần định vị;
> - (1 + b_r/b_s) là vì băm đi qua cả r lẫn s, còn đơn vị chỉ tính s.
>
> Bỏ phần định vị (lô rất lớn) và coi r rất nhỏ so với s thì ℓ\* còn 3. Đó chính là "ℓ ≫ 3" hiện tại, đúng trong giới hạn này.

Kiểm trên ba ô của biểu đồ, với r là sinh viên và s là đăng ký học, nên 1 + b_r/b_s = 1,25:

| Ô | ℓ | ℓ\* | Chọn |
|---|---|---|---|
| M = 3, lô 1 | 100 | băm phải đệ quy (M < 11): 24 650/44 ≈ 560 | theo khối |
| M = 25, lô 5 | 5 | 1,25·(3 + 16) ≈ 24 | theo khối |
| Gấp 100, M = 400, lô 15 | 26 | 1,25·(3 + 5,3) ≈ 10 | băm, nhanh 2,5 lần |

Sửa theo đó:
- **lec13-s06-00:** "θ khác so bằng, hay băm phải đệ quy, hay ℓ ≤ ℓ\*: theo khối · có chỉ mục trả lời θ, n_r·c_s < một lần quét s: chỉ mục · đã sắp: trộn · còn lại: băm".
- **lec13-s06-04:** đổi "Đòi hỏi" của băm thành "so bằng; không tràn", và chuyển "M ≳ √(b_s b_b)" thành chú thích "một lượt". Thêm vế so sánh cho ô chỉ mục: "24,6 ms mỗi lần tra (đệm rỗng), 12,3 ms (nút trong), so với quét s 44 ms".

### 2. Đổi chỗ lec13-s06-03 và lec13-s06-04: listing trước, biểu đồ làm ví dụ chạy tay

**Cân trang:** chỉ đổi chỗ hai trang. Bảng "Chọn khi" ở lec13-s06-04 được gộp vào listing, nên không thêm hay bỏ trang nào.

**Trang 4 mới (quy trình).** Gồm:
- một dòng ý tưởng: "Đổi mọi chi phí ra số lần quét s; một lần định vị bằng 40 lần truyền";
- listing sau:

```
CHỌN-KẾT-NỐI(r, s, θ, M, b_b)        ▷ r: quan hệ nhỏ
  nếu có chỉ mục trên s trả lời θ và n_r·c_s < b_s·t_T + t_S:
    trả DÙNG-CHỈ-MỤC                 ▷ bảng mẫu: n_r ≤ 1 / ≤ 3
  nếu θ không là so bằng: trả THEO-KHỐI ▷ phân rã theo nhóm khối: mọi θ
  nếu r, s đã sắp theo A: trả TRỘN
  nếu (⌈b_s/M⌉+1)·b_b > M: trả THEO-KHỐI ▷ băm phải đệ quy
  ℓ ← ⌈b_r/(M−2)⌉; ℓ* ← (1 + b_r/b_s)(3 + 2(t_S/t_T)/b_b)
  nếu ℓ ≤ ℓ*: trả THEO-KHỐI
  trả BĂM (BĂM-LAI nếu còn chỗ giữ s₀)  ▷ phân hoạch băm: cần so bằng
```

Dưới listing, thêm hai dòng:
- Cài đặt: "n_r là ước lượng; khóa lệch thì băm tràn, phải đệ quy, ℓ\* thực tăng".
- Đánh giá: "bỏ qua 2ℓ định vị của theo khối và 4n_h của băm".

Nhánh đệ quy được đơn giản hóa (chọn ngay theo khối). Có thể ghi điều này trong ghi chú.

**Trang 5 mới (biểu đồ chạy tay).** Biểu đồ đứng ngay sau listing, nên được phép hiện dần:
- **Bấm 1, ô M = 3:** "(100/3 → cần M ≥ 11) đệ quy → theo khối; 40 100·0,1 + 200·4 = 4 810 ms; 6 500·0,1 + 6 000·4 = 24 650 ms". Dòng này thay cho dòng chữ đầu trang hiện tại.
- **Bấm 2, ô M = 25:** "ℓ = 5 ≤ ℓ\* ≈ 24 → theo khối".
- **Bấm 3, ô gấp 100:** "ℓ = 26 > ℓ\* ≈ 10 → băm, nhanh 2,5 lần".
- **Bấm 4 (tùy chọn):** một dòng chữ: "cùng ô, lô 1: ℓ\* ≈ 104 > 26 → theo khối". Dòng này cho thấy vì sao lô có mặt trong ngưỡng.

**Hình đề xuất.** Đổi trục ba ô dưới sang **một trục chung "số lần quét s tương đương"**, thay cho ba thang riêng:
- Cột theo khối cao đúng ℓ: 100, 5, 26.
- Cột băm cao ℓ\*: khoảng 560 (cắt ngọn, ghi "đệ quy, ngoài thang"), 24, 10.
- Mỗi ô có một vạch đứt nằm ngang ở mức ℓ\*, nhãn "ngưỡng".

Khi đó câu hỏi "cột nào thấp hơn" chính là câu hỏi "ℓ có vượt ℓ\* không", và nhãn "quét s: ℓ lần" thôi lặp vô ích. Phần sắp phía trên giữ tĩnh.

Đổi tiêu đề thành **"Trả lời vấn đề trung tâm: đếm lần, đổi ra ms, rồi chọn"**.

### 3. Làm hai bảng thành thẻ ngắn (không thêm trang)

**lec13-s06-01 (sắp).** Chuyển hai dòng phân rã thành chú thích ▷ trong listing. Ba dòng còn lại thêm cột **"Chọn khi"**:
- sắp xếp–trộn: "b_r/M: số đoạn đầu · M − 1: số đường; không sắp qua chỉ mục không phân cụm (41 000 ms)";
- khối đệm: "p tính với K = ⌊M/b_b⌋ − 1; chọn b_b lớn nhất mà p chưa tăng thêm (M = 25: b_b = 5, 1 288 ms)";
- chọn thay thế: "khi số đoạn giảm một nửa bớt được một lượt (M = 3: 8 → 7 lượt)".

Như vậy lời hứa "chọn thuật toán sắp xếp" ở lec13-s06-00 được thực hiện.

**lec13-s06-02 (kết nối).** Thay cột "Bảo đảm" bằng cột **Định vị**:
- vòng lặp lồng: n_r + b_r;
- theo khối: 2ℓ;
- trộn: ⌈b_r/b_b⌉ + ⌈b_s/b_b⌉;
- băm: 2(⌈b_r/b_b⌉ + ⌈b_s/b_b⌉) + 4n_h.

Đồng thời:
- Đặt dòng chỉ mục cùng đơn vị với các dòng khác: "truyền = định vị = b_r + n_r(h_i + 2)".
- Định nghĩa ký hiệu tại chỗ, chữ nhỏ: "G_s: bản ghi của s cùng A · n_h: số phân hoạch · r₀, s₀: phân hoạch giữ trong bộ nhớ".
- Thêm một dòng chú thích: "theo khối: r ngoài · băm: s dựng (bảng nhỏ)".

### 4. Bài tập và tài liệu

- **lec13-s06-05:** giữ nguyên, không thêm lượt bấm. Đáp án để ở ghi chú.
- **lec13-s06-06:** sửa thành "13.1–13.6 ở cuối các mục; 13.7–13.15 trong tệp bài tập", hoặc bỏ nhãn 13.6 khỏi lec13-s03-10.

---

## Chấm điểm

Vòng này tiến bộ thật nhưng không nhiều:
- **Đã làm tốt:** nhãn p = 8, 1, 2 nối được công thức 2p + 1 với biểu đồ; nhánh "băm phải đệ quy" và nhãn "M < 11" giải được mâu thuẫn ở ô M = 3; dấu chấm phẩy đã đổi thành "hay"; "gấp 100" đã có kích thước.
- **Còn thiếu hoặc mới sai:** "ℓ ≫ 3" là quy tắc đếm lần truyền, trái với kết luận của chính bài giảng và với kết quả 13.9(d); quy trình chọn vẫn chưa có dạng listing; hai bảng thẻ chưa đổi.

Mục Kể lại vẫn hổng ở ngưỡng chọn, phép đổi ra ms và quy tắc chọn cách sắp. Vì vậy ba tiêu chí có điều kiện chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 5,5 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,0 |
