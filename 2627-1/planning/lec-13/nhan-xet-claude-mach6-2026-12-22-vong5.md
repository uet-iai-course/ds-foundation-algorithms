# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 7 trang (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 5,5; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Phần này dạy tôi chọn cách sắp một bảng và cách ghép hai bảng. Căn cứ để chọn là kích thước bảng, bộ nhớ, chỉ mục và điều kiện θ (lec13-s06-00). Lý do phải chọn kỹ đã hiện rõ trên lec13-s06-03: cùng một phép sắp, chậm nhất tốn 41 000 ms, nhanh nhất 1 288 ms. Cùng một phép ghép ở M = 3, một cách tốn 4 810 ms, cách kia 24 650 ms.

Phần này đi theo thứ tự:
- hai bảng gom công thức (lec13-s06-01, lec13-s06-02);
- biểu đồ trả lời câu hỏi mở đầu bằng ms (lec13-s06-03);
- bảng "Chọn khi" (lec13-s06-04);
- ba câu tự kiểm tra (lec13-s06-05).

Ba chỗ tôi vẫn chưa kể lại được:

- **Ranh giới giữa "ℓ nhỏ" và "ℓ ≫ 3, b_b lớn".** Ô M = 25 có ℓ = 5, lô 5, và theo khối thắng. Vậy 5 là "nhỏ", và lô 5 không đủ "lớn"? Ô gấp 100 có ℓ = 26, lô 15, và băm thắng. Trang không cho con số nào để tôi tự xếp một ô mới vào một trong hai phía. **Không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-04).**
- **Hỏi theo thứ tự nào.** Nếu hai bảng đã sắp mà ℓ cũng nhỏ thì chọn trộn hay theo khối? Bảng "Chọn khi" không có thứ tự. **Không rút ra được từ trang chiếu (lec13-s06-04).**
- **Chọn cách sắp.** lec13-s06-00 hứa "chọn thuật toán sắp xếp", nhưng không trang nào nói chọn b_b ra sao, hay khi nào dùng chọn thay thế. **Không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-01).**

### 2. Từng phương pháp

| Phương pháp | Kể được từ trang | Không rút ra được từ trang chiếu |
|---|---|---|
| **Quy tắc chọn kết nối** (bài toán của mạch) | Bốn hàng điều kiện. **Mới:** chỉ mục thắng khi tổng thời gian tra không quá một lần quét s (44 ms). Băm cần "một lượt", "không lệch", "b_b lớn". | Thứ tự các câu hỏi. Ngưỡng của ℓ và của b_b. Vì sao vế so sánh của chỉ mục là đúng **một** lần quét s (vì khi r chỉ vài bản ghi, theo khối quét s đúng một lần) (lec13-s06-04). |
| Sắp xếp–trộn | p = 8 đặt cạnh "mỗi khối 17 lần", p = 1 cạnh "3 lần". Tôi kiểm được 2p + 1. | Ý tưởng "tạo đoạn M khối, trộn M − 1 đường" (lec13-s06-01). |
| Khối đệm | Lô 5: p tăng lên 2, mỗi khối đi 5 lần, nhưng vẫn nhanh hơn (1 288 so với 1 848 ms) vì phần xanh (định vị) ngắn lại. | Vì sao p tăng: dòng khối đệm không nói p tính bằng K thay cho M − 1. Thế vào công thức dòng trên thì ra p = 1 (lec13-s06-01). |
| Chọn thay thế | Đoạn dài ít nhất M khối, trung bình 2M. | Nó làm gì, bớt được gì, khi nào dùng. Biểu đồ không có thanh nào cho nó (lec13-s06-01, lec13-s06-03). |
| Vòng lặp lồng | Mỗi bản ghi của r quét hết s. | Không có chỗ hổng. |
| Theo khối | ℓ đi kèm "quét s: ℓ lần". Thắng khi băm phải đệ quy. | Vì sao trừ 2 (lec13-s06-02). |
| Dùng chỉ mục | Cần chỉ mục trả lời được θ. Thắng khi n_r c_s ≤ 44 ms. | c_s là gì, bằng bao nhiêu. Vì thế câu 3 của lec13-s06-05 không làm được nếu không nhớ 24,6 ms (lec13-s06-02). |
| Trộn | So bằng, đã sắp, G_s vừa bộ nhớ. | G_s là gì (lec13-s06-02, lec13-s06-04). |
| Băm, băm lai | "3 lần" là đọc, ghi, đọc lại. Đệ quy khi M < 11. | Vì sao lô 15 cứu được băm. Vì sao ngưỡng là 11 (cần b_s = 100, không có trên trang). n_h, r₀, s₀ (lec13-s06-02, lec13-s06-03). |
| Hai đẳng thức phân rã | Đẳng thức thứ nhất đúng với mọi θ; đẳng thức thứ hai cần so bằng. | Mỗi đẳng thức là nền của nhánh nào trong quy tắc chọn (lec13-s06-01). |

### 3. Từng công thức chính

- **40 100·0,1 + 200·4 = 4 810 ms** (lec13-s06-03, mới): **kể được**. Số lần truyền nhân 0,1 ms, cộng số lần định vị nhân 4 ms, rồi so hai tổng. Hai hằng 0,1 và 4 không được gọi tên t_T, t_S tại chỗ. Nhãn "t_S = 40 t_T" nằm lạc ở ô dưới, nhưng vẫn khớp được (4 = 40·0,1).
- **6 500·0,1 + 6 000·4 = 24 650**: kể được. Ghép với "mỗi khối 13 lần" thì suy ra 500 khối, nhưng trang không ghi 500 = 100 + 400.
- **p = ⌈log_{M−1}(b_r/M)⌉** (lec13-s06-01): trang không gọi tên b_r/M là "số đoạn đầu", cũng không gọi M − 1 là "số đường trộn". **Không rút ra được.**
- **b_r(2p+1)**: kể được, nhờ p = 8, 1, 2 đặt cạnh 17, 3, 5.
- **2⌈b_r/M⌉ + b_r(2p−1)** và bản có lô: không biết số hạng nào là tạo đoạn (khối liền), số hạng nào là các lượt trộn (xen kẽ). **Không rút ra được (lec13-s06-01).**
- **⌈b_r/(M−2)⌉ b_s + b_r; 2ℓ**: kể được "ℓ lần quét s, cộng một lần đọc r". Con số "−2" **không rút ra được (lec13-s06-02).**
- **n_r c_s ≤ một lần quét s**: kể được ý "tra từng bản ghi rẻ hơn quét một lần". Không tính được ngưỡng n_r vì thiếu c_s (lec13-s06-02, lec13-s06-04).
- **≤ 3(b_r+b_s) + 4n_h; ≤ 2(⌈b_r/b_b⌉+⌈b_s/b_b⌉) + 4n_h**: số 3 khớp nhãn "3 lần". Số hạng định vị chia cho b_b chính là lý do của điều kiện "b_b lớn", nhưng trang không nối hai chỗ này. **Không rút ra được (lec13-s06-02, lec13-s06-04).**
- **M ≳ √(b_s b_b)** và nhãn "M < 11": **không rút ra được** vì thiếu b_s = 100 và b_b = 1.
- **"ℓ ≫ 3, b_b lớn"**: kể được hướng (ℓ càng lớn và lô càng lớn thì băm càng có lợi), không kể được ngưỡng.

**Kết luận mục Kể lại.** Bản này đã nối được phép đổi ra ms và đã có vế 44 ms cho chỉ mục. Hai chỗ này làm phần "vì sao" của mạch rõ hơn. Nhưng quy trình chọn vẫn chưa kể lại được: không có thứ tự các câu hỏi, không có ngưỡng giữa theo khối và băm, không có quy tắc chọn cách sắp.

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|
| 1. Ngưỡng ℓ\* có lô; sửa "Đòi hỏi" của băm; vế so sánh cho chỉ mục; sửa lec13-s06-00 | lec13-s06-00 thêm "lô lớn, một lượt". lec13-s06-04 thêm "b_b lớn", "một lượt: M ≳ √(b_s b_b)", "không lệch", và "(bảng mẫu: 44 ms)". | **Làm một nửa.** Vế 44 ms là phần tốt nhất của vòng này: câu 3 ở lec13-s06-05 giờ có tiêu chí để so. Ghi "một lượt:" trước √ đã gỡ được mâu thuẫn "đòi hỏi nhưng vẫn chạy được ở M = 3". "b_b lớn" chỉ là định tính: vẫn không quyết được ô M = 25 (lô 5, ℓ = 5). Thêm một chỗ căng chưa được giải thích: b_b càng lớn thì điều kiện một lượt M ≳ √(b_s b_b) càng khó đạt. |
| 2. Đổi lec13-s06-04 thành listing, biểu đồ đặt ngay sau làm ví dụ chạy tay | Không làm. | **Chưa làm.** Vẫn là chỗ lệch trình tự lớn nhất. |
| Biểu đồ lec13-s06-03: phép đổi ra ms, tiêu đề, đơn vị, nhãn | **Đã thêm** dòng đổi ra ms đầy đủ đơn vị và nhãn "thang riêng" ở mỗi ô. **Chưa đổi** tiêu đề, trục không ghi "ms", "ℓ = 100" vẫn lặp với "quét s: 100 lần", "mỗi khối 13 lần" vẫn khác kiểu với "3 lần · lô 5". | **Khá.** Dòng đổi ra ms làm đúng ý đề xuất. Nhãn "thang riêng" chỉ là lời cảnh báo: mắt vẫn so chiều cao cột 105 208 với cột 24 650. |
| 3. Hai bảng thành thẻ: ý tưởng một câu, định nghĩa ký hiệu tại chỗ | lec13-s06-01 và lec13-s06-02 không đổi. | **Chưa làm.** Cột "Bảo đảm" vẫn ghi "đúng" năm lần. G_s, c_s, n_h, r₀, s₀ vẫn chưa định nghĩa. |
| 4. Chỗ của bài 13.6 | lec13-s06-06 vẫn ghi "13.6–13.15 trong tệp bài tập", trong khi lec13-s03-10 có nhãn "Bài tập 13.3 và 13.6". | **Chưa sửa.** |
| Luật chung: không `fragment`, ứng dụng chỉ ở mạch 1, 7 trang | Không có lượt bấm, không có trang ứng dụng, vẫn 7 trang. | **Đúng luật.** |

---

## Đối chiếu trình tự NT-DSFA-14

Bài toán riêng của mạch là **chọn thuật toán**. Thuật toán chính là quy trình chọn. Các thuật toán sắp và kết nối đã học là thuật toán phụ, nên chỉ cần vòng rút gọn: ý tưởng, mã giả (nhắc tên), độ phức tạp.

| Bước | Hiện trạng | Chỗ lệch |
|---|---|---|
| Bài toán | lec13-s06-00 | Trang bìa nêu đáp án (quy tắc) trước khi nêu câu hỏi. Câu hỏi mở đầu (lec13-s01-05) chỉ được nhắc ở tiêu đề lec13-s06-03. |
| Ví dụ | lec13-s06-03 | Đứng **trước** quy tắc. Nó đóng vai lời giải nhưng không "chạy" theo quy trình nào. |
| Ứng dụng | Không có | Đúng luật (đã nêu ở lec13-s01-11). |
| Tính chất, có chứng minh | Hai đẳng thức phân rã ở lec13-s06-01 | Nằm lẫn với kết quả về sắp. **Thiếu tính chất then chốt** (ngưỡng giữa theo khối và băm) cùng một dòng chứng minh. |
| Ý tưởng | Ngầm ở dòng đổi ra ms (lec13-s06-03) | Chưa thành câu: "đổi mọi chi phí ra ms, hay ra số lần quét bảng lớn, rồi so". |
| Mã giả và ví dụ chạy tay ngay sau | lec13-s06-04 là bảng, không phải quy trình | **Lệch lớn nhất.** Không có thứ tự câu hỏi, không có hàm con chọn cách sắp, biểu đồ đứng trước thay vì sau. |
| Cài đặt | "không lệch" (lec13-s06-04) | Mới có một ý. Thiếu: n_r chỉ là ước lượng; vai trò bảng nhỏ (ngoài của theo khối, dựng của băm). |
| Đánh giá | Chi phí ở lec13-s06-02 | Có cả lần truyền lẫn lần định vị, nhưng gộp trong một ô, ngăn bằng dấu ";". Chưa nói quy tắc bỏ qua những số hạng nào (2ℓ, 4n_h). |
| Cải tiến | Thứ tự dòng ở lec13-s06-01 và lec13-s06-02 | Chỉ băm lai ghi "bớt 2(b_{r₀}+b_{s₀})". Khối đệm và chọn thay thế không nói bớt được gì. |
| Vòng rút gọn của thuật toán phụ | Hai bảng có độ phức tạp | **Thiếu "ý tưởng một câu"** cho mỗi thuật toán: cột "Bảo đảm" chiếm chỗ đó mà không mang thông tin. |
| Bài tập | lec13-s06-05 | **Tốt.** Ba câu kiểm ba nhánh. Câu 1 cần b_r = 400 mà trang không ghi. Câu 3 cần c_s = 24,6 ms mà trang không ghi. |

---

## Vấn đề còn lại theo trang

**lec13-s06-00**
- "ℓ nhỏ" và "ℓ ≫ 3, lô lớn" để hở một khoảng giữa hai bên, không có ngưỡng.
- "ngoài vài bản ghi: chỉ mục" thiếu điều kiện "có chỉ mục trả lời θ".
- Hứa "chọn thuật toán sắp xếp" nhưng không trang nào thực hiện.

**lec13-s06-01**
- Dòng khối đệm không nói p tính theo K.
- "Bỏ lần ghi cuối" là quy ước đếm, không phải giả thiết.
- Hai dòng phân rã là tính chất của kết nối, đứng chung bảng với kết quả về sắp.

**lec13-s06-02**
- Cột "Bảo đảm" không mang thông tin.
- Dòng chỉ mục tính bằng ms, các dòng khác đếm lần.
- G_s, c_s, n_h, r₀, s₀ chưa định nghĩa.
- Vai r, s đảo nhau mà không ghi chú. Ở theo khối, s là bảng lớn (đăng ký học, 400 khối). Ở băm, s là quan hệ dựng, tức bảng nhỏ (100 khối). Vì vậy "M ≳ √(b_s b_b)" và "M < 11" chỉ khớp nhau khi người đọc biết s ở đây là sinh viên.

**lec13-s06-03**
- Tiêu đề vẫn hỏi "bao nhiêu lần đọc ghi", trong khi trang trả lời bằng ms.
- Nhãn "t_S = 40 t_T" nằm lạc dưới tên ô M = 3; nó là tham số chung, nên đặt ở dòng đổi ra ms.
- Ba trục không ghi đơn vị "ms". "Thang riêng" khiến cột của ba ô không so được với nhau.
- Hai cột "theo khối" thắng (4 810 và 250 ms) trông như toàn phần truyền. Phần định vị (800/4 810 ≈ 17%, 40/250 = 16%) không thấy, có lẽ bị viền đậm che.
- Giá trị băm là cận trên (≤ 1 015,6 và ≤ 42 082 ở lec13-s05-14, lec13-s05-17), nhưng trên biểu đồ mất dấu "≤".
- Nhãn lặp nhau ("ℓ = 100" và "quét s: 100 lần"); nhãn băm không cùng kiểu.

**lec13-s06-04**
- Bảng không có thứ tự hỏi.
- "b_b lớn" mâu thuẫn ngầm với điều kiện một lượt: lô càng lớn thì càng cần M lớn.
- c_s chưa có giá trị.

**lec13-s06-05**
- Câu 1 thiếu "(400 khối)".
- Không câu nào kiểm nhánh "so bằng nhưng băm phải đệ quy".

**lec13-s06-06**
- Chỗ của bài 13.6 lệch với lec13-s03-10.

---

## Đề xuất (theo thứ tự ưu tiên, giữ đúng 7 trang)

**Cân trang:** đổi chỗ lec13-s06-03 với lec13-s06-04, và gộp bảng "Chọn khi" vào listing. Không thêm, không bỏ trang nào.

| Vị trí | Nội dung mới |
|---|---|
| lec13-s06-00 | Bài toán + một dòng quy tắc khớp listing |
| lec13-s06-01 | Tính chất và kết quả, thêm hệ quả ngưỡng |
| lec13-s06-02 | Thẻ thuật toán kết nối (ý tưởng · chi phí) |
| lec13-s06-03 | Ý tưởng + listing CHỌN-KẾT-NỐI (nội dung cũ của lec13-s06-04) |
| lec13-s06-04 | Biểu đồ làm ví dụ chạy tay, hiện dần (nội dung cũ của lec13-s06-03) |
| lec13-s06-05, lec13-s06-06 | Giữ, sửa nhỏ |

### 1. Thêm hệ quả "ngưỡng theo khối–băm" có chứng minh một dòng (lec13-s06-01)

Thêm một dòng vào bảng: **"ngưỡng theo khối / băm | băm một lượt, không lệch | ℓ\* = (1 + b_N/b_L)·(3 + 80/b_b)"**. Trong đó N là bảng nhỏ, L là bảng lớn. Dưới bảng ghi chứng minh, chữ nhỏ:

> Băm ≈ (b_N + b_L)(3t_T + 2t_S/b_b). Một lần quét L ≈ b_L·t_T. Theo khối ≈ ℓ lần quét L. Chia hai vế: theo khối thắng khi ℓ ≤ ℓ\*.
> Bằng lời: 3 là đọc, ghi, đọc lại; 2/b_b là hai lần định vị mỗi lô; 80 = 2·t_S/t_T.

Thử trên đúng ba ô của biểu đồ:

| Ô | b_b | ℓ | ℓ\* | Chọn |
|---|---|---|---|---|
| M = 3 | băm phải đệ quy | 100 | 24 650/44 ≈ 560 | theo khối |
| M = 25 | 5 | 5 | 1,25·(3 + 16) ≈ 24 | theo khối |
| gấp 100, M = 400 | 15 | 26 | 1,25·(3 + 5,3) ≈ 10 | băm, nhanh 2,5 lần |

Cùng ô gấp 100 mà đổi sang lô 1 thì ℓ\* ≈ 104 > 26, và theo khối thắng. Dòng này cho thấy vì sao b_b phải có mặt trong quy tắc.

Để giữ chỗ, dời chú thích "bỏ lần ghi cuối" vào cột công thức thành "(không ghi lượt cuối)". Thêm "p tính với K" vào dòng khối đệm.

### 2. Listing CHỌN-KẾT-NỐI (lec13-s06-03 mới, thay bảng "Chọn khi")

Dòng ý tưởng: **"Đổi mọi chi phí ra số lần quét bảng lớn L; hỏi lần lượt từ điều kiện cứng tới điều kiện chi phí."**

```
CHỌN-KẾT-NỐI(N, L, θ, M)      ▷ N: bảng nhỏ (ngoài của theo khối, dựng của băm)
  nếu có chỉ mục trên L trả lời θ và n_N·c_s ≤ b_L·t_T + t_S:
    trả DÙNG-CHỈ-MỤC           ▷ rẻ hơn một lần quét L; c_s = (h_i+2)(t_S+t_T)
  nếu θ không là so bằng: trả THEO-KHỐI     ▷ chỉ phân rã nhóm khối đúng mọi θ
  nếu N, L đã sắp theo A: trả TRỘN
  b_b ← ⌊M / (⌈b_N/M⌉ + 1)⌋    ▷ lô lớn nhất còn một lượt phân hoạch
  nếu b_b = 0: trả THEO-KHỐI    ▷ băm phải đệ quy
  ℓ ← ⌈b_N/(M − 2)⌉
  nếu ℓ ≤ NGƯỠNG(b_N, b_L, b_b): trả THEO-KHỐI
  trả BĂM (BĂM-LAI nếu còn chỗ giữ phân hoạch 0)
NGƯỠNG(b_N, b_L, b_b)
  trả (1 + b_N/b_L)·(3 + 2(t_S/t_T)/b_b)    ▷ thời gian băm / một lần quét L
CHỌN-CÁCH-SẮP(r, M)
  không đọc theo chỉ mục không phân cụm      ▷ mỗi bản ghi một lần định vị
  với mỗi p: b_b lớn nhất còn p lượt; giữ b_b cho ms nhỏ nhất
  chọn thay thế nếu số đoạn giảm một nửa bớt được một lượt
```

Dòng gán b_b có ích nhất cho sinh viên: nó **tự sinh ra lô 5 và lô 15** trên biểu đồ.
- M = 3: ⌊3/35⌋ = 0, nên băm phải đệ quy.
- M = 25: ⌊25/5⌋ = 5.
- M = 400: ⌊400/26⌋ = 15.

Nhờ vậy "b_b lớn" thôi là lời khuyên, và chỗ căng giữa "b_b lớn" với "một lượt" được giải: lô lớn nhất bị M chặn trên.

Dưới listing, hai dòng chữ nhỏ:
- Cài đặt: "n_N là ước lượng; khóa lệch thì băm tràn, phải đệ quy, ℓ\* thực tăng."
- Đánh giá: "bỏ qua 2ℓ định vị của theo khối và 4n_h của băm."

### 3. Biểu đồ thành ví dụ chạy tay, hiện dần theo lượt bấm (lec13-s06-04 mới)

Biểu đồ đứng ngay sau listing, nên được phép dùng `fragment`.

- **Tiêu đề:** "Chạy CHỌN-KẾT-NỐI trên bảng mẫu: trả lời vấn đề trung tâm".
- **Dòng đầu, tĩnh:** "t_T = 0,1 ms, t_S = 4 ms = 40 t_T; sinh viên 100 khối (N), đăng ký học 400 khối (L)". Bỏ nhãn "t_S = 40 t_T" đang lạc ở ô dưới.
- **Bấm 1, các thanh sắp:** chạy CHỌN-CÁCH-SẮP. Qua chỉ mục bị loại (41 000 ms). M = 25: lô 1 cho p = 1, 1 848 ms; lô 5 cho p = 2, 1 288 ms; chọn lô 5.
- **Bấm 2, ô M = 3:** "b_b = ⌊3/35⌋ = 0: băm phải đệ quy → THEO-KHỐI. 40 100·0,1 + 200·4 = 4 810 ms so với 6 500·0,1 + 6 000·4 = 24 650 ms." Dòng này thay cho dòng đổi ra ms ở đầu trang hiện tại.
- **Bấm 3, ô M = 25:** "b_b = 5; ℓ = 5 ≤ NGƯỠNG ≈ 24 → THEO-KHỐI (250 so với ≤ 1 015,6 ms)."
- **Bấm 4, ô gấp 100:** "b_b = 15; ℓ = 26 > NGƯỠNG ≈ 10 → BĂM (≤ 42 082 so với 105 208 ms)." Có thể thêm một dòng: "lô 1: NGƯỠNG ≈ 104 → theo khối".

**Hình đề xuất cho ba ô dưới.** Thay ba thang riêng bằng **một trục log chung "số lần quét bảng lớn"**, vạch chia 1, 10, 100, 1 000.
- Cột theo khối cao ℓ: 100, 5, 26.
- Cột băm cao ℓ\*: ≈ 560, ≈ 24, ≈ 10.
- Mỗi ô có một vạch đứt ngang ở mức NGƯỠNG, nhãn "ngưỡng".
- Số ms ghi trên đầu cột. Giá trị băm giữ dấu "≤".
- Bỏ nhãn "quét s: ℓ lần" vì chiều cao cột đã là ℓ.
- Nhãn băm cùng một kiểu: "13 lần · đệ quy", "3 lần · lô 5", "3 lần · lô 15".
- Viền cột thắng vẽ ra ngoài cột, để phần định vị màu xanh lam không bị che.

Khi đó câu hỏi "cột nào thấp hơn" chính là câu hỏi "ℓ có vượt ngưỡng không".

### 4. Thẻ thuật toán kết nối: đủ vòng rút gọn (lec13-s06-02)

Thay cột "Bảo đảm" bằng cột **"Ý tưởng"**, mỗi ô một câu:
- vòng lặp lồng: "mỗi t_r quét cả s";
- theo khối: "mỗi nhóm M − 2 khối quét s một lần (1 khối đệm s, 1 khối ra)";
- dùng chỉ mục: "mỗi t_r một lần tra";
- trộn: "một lượt như TRỘN, ghép từng nhóm G_s";
- băm: "chia cùng h, ghép từng cặp r_i, s_i".

Cột chi phí tách thành hai cột "Truyền" và "Định vị". Dòng chỉ mục đổi về cùng đơn vị: "b_r + n_r(h_i+2)" cho cả truyền lẫn định vị.

Thêm một dòng chữ nhỏ dưới bảng:
- "c_s = (h_i+2)(t_S+t_T) · G_s: các bản ghi của s cùng A · n_h: số phân hoạch · r₀, s₀: phân hoạch giữ trong bộ nhớ";
- "theo khối: s là bảng lớn · băm: s là bảng dựng (nhỏ)".

### 5. Sửa nhỏ

- **lec13-s06-00:** thay dòng quy tắc bằng câu hỏi và quy tắc khớp listing: "có chỉ mục trả lời θ, ngoài vài bản ghi: chỉ mục · θ khác so bằng, hay băm phải đệ quy, hay ℓ ≤ ngưỡng: theo khối · đã sắp: trộn · còn lại: băm".
- **lec13-s06-05:**
  - Câu 1 thêm "(400 khối)".
  - Câu 2 thêm vế (b): "nếu θ là r.A = s.B?" Đáp án để ở ghi chú: ⌈1 000/12⌉ + 1 = 85 > 12, băm phải đệ quy, vẫn chọn theo khối. Vế này kiểm nhánh chưa câu nào kiểm.
  - Không thêm lượt bấm.
- **lec13-s06-06:** sửa thành "13.1–13.6 ở cuối các mục; 13.7–13.15 trong tệp bài tập", hoặc bỏ nhãn 13.6 khỏi lec13-s03-10.

---

## Chấm điểm

Vòng này tiến một bước nhỏ nhưng đúng hướng:
- **Đã làm tốt:** dòng đổi ra ms có đơn vị (lec13-s06-03); vế "một lần quét s: 44 ms" cho chỉ mục; "một lượt:" trước điều kiện √; "không lệch"; b_b đã có mặt trong quy tắc.
- **Còn thiếu:** quy tắc chọn vẫn là bảng không thứ tự và không có ngưỡng; biểu đồ vẫn đứng trước quy tắc; hai bảng thẻ chưa đổi; ký hiệu chưa định nghĩa; chưa có quy tắc chọn cách sắp.

Mục Kể lại vẫn hổng ở ranh giới theo khối–băm, ở thứ tự hỏi và ở cách chọn cách sắp. Vì vậy ba tiêu chí có điều kiện chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,0 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,0 |
