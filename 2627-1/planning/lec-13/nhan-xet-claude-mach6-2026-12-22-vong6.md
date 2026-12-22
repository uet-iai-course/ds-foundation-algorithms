# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 7 trang (lec13-s06-00, lec13-s06-01, lec13-s06-02, lec13-s06-03, lec13-s06-04, lec13-s06-05, lec13-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-vong5.md`.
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

**Tóm tắt.** Bản này gần như giữ nguyên bản trước. Chữ và công thức trên lec13-s06-00, -01, -02, -04, -05 và -06 vẫn đúng như nhận xét trước mô tả. Thay đổi duy nhất thấy được nằm trên biểu đồ lec13-s06-03: hai cột băm đã có lại dấu "≤" (≤ 1 015,6 và ≤ 42 082). Bốn đề xuất lớn của lần trước đều chưa làm: listing chọn thuật toán, ngưỡng theo khối–băm, thẻ thuật toán, sửa chỗ của bài 13.6. Vì vậy mục Kể lại dưới đây vẫn hổng ở cùng những chỗ cũ.

Tôi không có bản trang của vòng trước, nên chỉ so được với mô tả trong `nhan-xet-truoc.md`.

---

## Kể lại như sinh viên

*Tôi đã học xong mạch 1–5. Tôi chỉ đọc 7 ảnh trang và chữ trên đó.*

### 1. Ý đồ của phần này

Bài đặt ra câu hỏi: với bộ nhớ 3 hay 25 khối, sắp một bảng và ghép hai bảng tốn bao nhiêu. Mạch này trả lời câu hỏi đó và dạy tôi **chọn** cách sắp, cách ghép theo kích thước, bộ nhớ, chỉ mục và điều kiện θ (lec13-s06-00). Phải chọn kỹ vì chênh lệch rất lớn. Cùng phép sắp, chậm nhất 41 000 ms, nhanh nhất 1 288 ms. Cùng phép ghép ở M = 3, theo khối tốn 4 810 ms, băm tốn 24 650 ms (lec13-s06-03).

Mạch đi theo thứ tự: hai bảng gom công thức (lec13-s06-01, -02) → biểu đồ đổi chi phí ra ms (lec13-s06-03) → bảng "Chọn khi" (lec13-s06-04) → ba câu tự kiểm tra (lec13-s06-05).

Ba chỗ tôi chưa kể lại được:

- **Hỏi theo thứ tự nào.** Giả sử hai bảng đã sắp, có chỉ mục và ℓ nhỏ. Bảng "Chọn khi" khớp ba dòng cùng lúc mà không nói dòng nào thắng. **Không rút ra được từ trang chiếu (lec13-s06-04).**
- **Ranh giới giữa "ℓ nhỏ" và "ℓ ≫ 3, b_b lớn".** Ô M = 25 có ℓ = 5 > 3, vậy mà theo khối vẫn thắng. Trang không cho ngưỡng để tôi tự xếp một trường hợp mới. **Không rút ra được từ trang chiếu (lec13-s06-00, lec13-s06-04).**
- **Chọn cách sắp.** lec13-s06-00 hứa "chọn thuật toán sắp xếp". Biểu đồ cho thấy lô 5 thắng lô 1 dù p tăng từ 1 lên 2, nhưng không trang nào nêu quy tắc chọn b_b, hay khi nào dùng chọn thay thế. **Không rút ra được từ trang chiếu (lec13-s06-00, -01, -03).**

### 2. Từng phương pháp

| Phương pháp | Kể được từ trang | Không rút ra được từ trang chiếu |
|---|---|---|
| **Quy tắc chọn kết nối** (bài toán của mạch) | Bốn hàng "Đòi hỏi / Chọn khi". Chỉ mục thắng khi tổng thời gian tra không quá một lần quét s (44 ms). Băm cần so bằng, một lượt, không lệch. Băm phải đệ quy thì chọn theo khối. | Thứ tự hỏi. Ngưỡng của ℓ và của b_b. Vì sao "≫ 3": số 3 lấy từ đâu, và vì sao ℓ = 5 vẫn chưa đủ (lec13-s06-04). "ngoài vài bản ghi" ở lec13-s06-00 dễ đọc thành "ngoài ra" thay vì "quan hệ ngoài". |
| Sắp xếp–trộn | p = 8 đi cùng "mỗi khối 17 lần", p = 1 cùng "3 lần", nên tôi kiểm được 2p + 1. | Ý tưởng "tạo đoạn M khối rồi trộn M − 1 đường". Trang không gọi tên b_r/M là số đoạn, M − 1 là số đường (lec13-s06-01). |
| Khối đệm | Lô 5 làm p tăng lên 2 nhưng vẫn nhanh hơn (1 288 so với 1 848 ms), vì phần định vị màu xanh ngắn lại. | Vì sao p tăng. Dòng "khối đệm" không nói p tính theo log cơ số K. Nếu thế vào công thức p của dòng trên thì ra p = 1, không phải 2 (lec13-s06-01). |
| Chọn thay thế | Đoạn dài ít nhất M khối, trung bình 2M. | Nó bớt được gì (một lượt ở M = 3, theo lec13-s03-09) và khi nào nên dùng. Biểu đồ không có thanh nào cho nó (lec13-s06-01, -03). |
| Vòng lặp lồng | Mỗi bản ghi của r quét cả s. | Không hổng. |
| Theo khối | Mỗi nhóm khối của r quét s một lần, ℓ đi cùng "quét s: ℓ lần". | Vì sao trừ 2 trong M − 2 (lec13-s06-02). |
| Dùng chỉ mục | Cần chỉ mục trả lời được θ, và n_r c_s ≤ 44 ms. | c_s là gì, tính ra sao. Câu 3 lec13-s06-05 cần c_s = (h_i+2)(t_S+t_T), công thức này chỉ có ở lec13-s05-04 (lec13-s06-02, -04). |
| Trộn | Cần so bằng và hai bảng đã sắp. | G_s là gì (lec13-s06-02, -04). |
| Băm, băm lai | "3 lần" là đọc, ghi, đọc lại. Đệ quy khi M < 11. Ở M = 25, cột băm gần như toàn màu xanh (định vị), nên tôi đoán được băm thua vì định vị. | n_h, r₀, s₀. Vì sao ngưỡng là 11: cần b_s = 100 là bảng dựng, trang không ghi. Vì sao lô 15 cứu được băm ở ô gấp 100 (lec13-s06-02, -03). |
| Hai đẳng thức phân rã | Đẳng thức theo nhóm khối đúng với mọi θ. Đẳng thức theo phân hoạch băm cần so bằng và cùng h. | Mỗi đẳng thức là nền của nhánh nào trong quy tắc chọn (lec13-s06-01). |

### 3. Từng công thức chính

- **40 100·0,1 + 200·4 = 4 810 ms** (lec13-s06-03): **kể được.** Số lần truyền nhân 0,1 ms, cộng số lần định vị nhân 4 ms. Hai hằng không được gọi tên t_T, t_S tại dòng này. Nhãn "t_S = 40 t_T" lạc xuống dưới tên ô M = 3.
- **6 500·0,1 + 6 000·4 = 24 650 ms**: kể được phép tính. Không kể được vì sao có 6 000 lần định vị (đệ quy 6 lượt trên 500 khối).
- **p = ⌈log_{M−1}(b_r/M)⌉** (lec13-s06-01): **không rút ra được.** Không có tên "số đoạn", "số đường trộn".
- **b_r(2p+1)**: kể được nhờ cặp p = 8 ↔ 17 lần.
- **2⌈b_r/M⌉ + b_r(2p−1)** và bản có lô: **không rút ra được** số hạng nào là tạo đoạn, số hạng nào là các lượt trộn (lec13-s06-01).
- **⌈b_r/(M−2)⌉ b_s + b_r; 2ℓ**: kể được "ℓ lần quét s cộng một lần đọc r". Con số "−2" **không rút ra được** (lec13-s06-02).
- **b_r(t_T+t_S) + n_r c_s (ms)**: kể được "đọc r, rồi tra n_r lần". c_s **không rút ra được**. Dòng này đo bằng ms, các dòng khác đếm số lần (lec13-s06-02).
- **≤ 3(b_r+b_s) + 4n_h; ≤ 2(⌈b_r/b_b⌉+⌈b_s/b_b⌉) + 4n_h**: số 3 khớp nhãn "3 lần". Số hạng định vị chia cho b_b chính là lý do của "b_b lớn", nhưng trang không nối hai chỗ này. **Không rút ra được** (lec13-s06-02, -04).
- **M ≳ √(b_s b_b)** và nhãn "M < 11": **không rút ra được**, vì thiếu b_s = 100 (bảng dựng) và b_b = 1.
- **n_r c_s ≤ một lần quét s**: kể được ý "tra từng bản ghi rẻ hơn quét một lần". Trang không nói vế phải là **một** lần quét vì r vừa bộ nhớ (ℓ = 1).
- **"băm nhanh 2,5 lần"**: kể được (105 208 / 42 082 ≈ 2,5).

**Kết luận mục Kể lại.** Phần "vì sao phải chọn" kể được nhờ biểu đồ đổi ra ms. Phần "chọn thế nào" chưa kể được, vì ba lý do: không có thứ tự hỏi, không có ngưỡng theo khối–băm, không có quy tắc chọn cách sắp.

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất lần trước | Hiện trạng | Đánh giá |
|---|---|---|
| 1. Hệ quả ngưỡng ℓ\* có chứng minh một dòng (lec13-s06-01) | Không có | **Chưa làm.** Đây vẫn là chỗ hổng lớn nhất về nội dung. |
| 2. Listing CHỌN-KẾT-NỐI thay bảng "Chọn khi"; đổi chỗ lec13-s06-03 và -04 | lec13-s06-04 vẫn là bảng; biểu đồ vẫn đứng trước | **Chưa làm.** Vẫn là chỗ lệch trình tự lớn nhất. |
| 3. Biểu đồ thành ví dụ chạy tay; tiêu đề, đơn vị, nhãn | **Đã thêm "≤"** cho hai cột băm. Tiêu đề, trục không có "ms", nhãn t_S lạc chỗ, nhãn lặp, viền che phần định vị, thang riêng: không đổi. | **Làm một phần rất nhỏ.** Dấu ≤ đúng với lec13-s05-14 và lec13-s05-17. |
| 4. Thẻ thuật toán: cột "Ý tưởng" thay "Bảo đảm"; định nghĩa G_s, c_s, n_h, r₀, s₀; ghi chú vai r, s | lec13-s06-02 không đổi | **Chưa làm.** |
| 5a. lec13-s06-00 khớp listing | Không đổi | **Chưa làm.** |
| 5b. lec13-s06-05: câu 2 thêm vế so bằng | Không đổi | **Chưa làm.** Câu 1 đã ghi b_r = 400, đủ dữ liệu. |
| 5c. lec13-s06-06: chỗ của bài 13.6 | Vẫn "13.6–13.15 trong tệp bài tập", trong khi lec13-s03-10 có tiêu đề "Bài tập 13.3 và 13.6" | **Chưa sửa.** |
| Luật chung: không `fragment`, ứng dụng chỉ ở mạch 1, 7 trang | Không có lượt bấm, không có trang ứng dụng, vẫn 7 trang | **Đúng luật.** |

---

## Đối chiếu trình tự NT-DSFA-14

Bài toán riêng của mạch là **chọn thuật toán**, nên thuật toán chính là quy trình chọn. Các thuật toán sắp và kết nối đã học là thuật toán phụ, chỉ cần vòng rút gọn: ý tưởng, mã giả (nhắc tên), độ phức tạp.

| Bước | Hiện trạng | Chỗ lệch |
|---|---|---|
| Bài toán | lec13-s06-00 | Nêu quy tắc (đáp án) trước câu hỏi. Câu hỏi của lec13-s01-05 chỉ xuất hiện ở tiêu đề lec13-s06-03. |
| Ví dụ | lec13-s06-03 | Đứng trước quy tắc. Nó là kết quả, không phải một lần chạy theo quy trình nào. |
| Ứng dụng | Không có | Đúng luật (đã nêu ở lec13-s01-11). |
| Tính chất, có chứng minh | Hai đẳng thức phân rã ở lec13-s06-01 | Nằm lẫn với kết quả về sắp. Thiếu tính chất then chốt là ngưỡng theo khối–băm. |
| Ý tưởng | Ngầm trong dòng đổi ra ms (lec13-s06-03) | Chưa thành câu. |
| Mã giả + chạy tay ngay sau | lec13-s06-04 là bảng không thứ tự | **Lệch lớn nhất.** Không có thứ tự hỏi, không có hàm con. Biểu đồ đứng trước thay vì sau. |
| Cài đặt | Chỉ có "không lệch" (lec13-s06-04) | Thiếu: n_r chỉ là ước lượng; vai bảng nhỏ (ngoài của theo khối, dựng của băm). |
| Đánh giá | Chi phí ở lec13-s06-02 | Truyền và định vị dồn chung một ô, ngăn bằng ";". Đơn vị lẫn lộn (dòng chỉ mục tính ms). |
| Cải tiến | Thứ tự dòng ở lec13-s06-01, -02 | Chỉ băm lai nói bớt được gì. Khối đệm và chọn thay thế không nói. |
| Vòng rút gọn của thuật toán phụ | Có độ phức tạp | Thiếu ý tưởng một câu. Cột "Bảo đảm" ghi "đúng" năm lần, chiếm chỗ mà không mang thông tin. |
| Bài tập | lec13-s06-05 | Tốt: ba câu kiểm ba nhánh. Chưa câu nào kiểm nhánh "so bằng nhưng băm phải đệ quy". |

---

## Vấn đề còn lại theo trang

**lec13-s06-00**
- "ℓ nhỏ" và "ℓ ≫ 3, lô lớn" để hở một khoảng giữa, không có ngưỡng.
- "ngoài vài bản ghi: chỉ mục" mơ hồ ("ngoài" là quan hệ ngoài) và thiếu điều kiện "có chỉ mục trả lời θ".
- Hứa "chọn thuật toán sắp xếp" nhưng không trang nào thực hiện.

**lec13-s06-01**
- Dòng khối đệm không nói p tính với cơ số K. Biểu đồ dùng p = 2 cho lô 5; thế vào công thức dòng trên thì ra p = 1. Sinh viên sẽ thấy hai trang mâu thuẫn.
- "Bỏ lần ghi cuối" là quy ước đếm, không phải giả thiết.
- Hai dòng phân rã là tính chất của kết nối, đứng chung bảng với kết quả về sắp.

**lec13-s06-02**
- Cột "Bảo đảm" không mang thông tin.
- Dòng chỉ mục tính bằng ms, các dòng khác đếm lần.
- G_s, c_s, n_h, r₀, s₀ chưa định nghĩa.
- Vai r, s đảo mà không ghi chú. Ở theo khối, s là bảng lớn (400 khối). Ở băm, s là bảng dựng (100 khối). Ngoài ra trang ghi "M cỡ √(b_s b_b)", còn lec13-s06-04 ghi "M ≳ √(b_s b_b)": hai cách viết lệch nhau.

**lec13-s06-03**
- Tiêu đề hỏi "bao nhiêu lần đọc ghi", trong khi trang trả lời bằng ms.
- "t_S = 40 t_T" nằm dưới tên ô M = 3, nhưng nó là tham số chung.
- Trục không ghi "ms". Ba "thang riêng" làm mắt so sai chiều cao giữa các ô, ví dụ cột 105 208 trông ngang cột 24 650.
- Cột theo khối thắng (4 810 và 250 ms) trông như toàn phần truyền. Phần định vị (800/4 810 ≈ 17 %, 40/250 = 16 %) bị viền đậm che mất.
- Nhãn lặp: "ℓ = 100" và "quét s: 100 lần". Nhãn băm không cùng kiểu: "mỗi khối 13 lần" so với "3 lần · lô 5".
- Không có thanh cho chọn thay thế.

**lec13-s06-04**
- Bảng không có thứ tự hỏi.
- "b_b lớn" căng với điều kiện một lượt: lô càng lớn thì càng cần M lớn.
- c_s chưa có công thức.
- Vế "một lần quét s" chỉ đúng khi r vừa bộ nhớ (ℓ = 1), nhưng trang không ghi điều kiện này.

**lec13-s06-05**
- Chưa câu nào kiểm nhánh "so bằng nhưng băm phải đệ quy".
- Câu 3 cần c_s, mà mạch này không có.

**lec13-s06-06**
- Chỗ của bài 13.6 lệch với lec13-s03-10.

---

## Đề xuất (giữ đúng 7 trang)

Đề xuất lớn đã hai vòng chưa được làm, nên tôi chia thành hai phương án. Phương án A chỉ sửa trong trang và đủ để lấp ba chỗ "không rút ra được". Phương án B làm đủ trình tự NT-DSFA-14.

### Phương án A (tối thiểu, không đổi thứ tự trang)

**A1. lec13-s06-04: biến bảng thành danh sách hỏi lần lượt, có ngưỡng và cột bảng mẫu.** Giữ tiêu đề, thay bảng bằng năm câu hỏi đánh số, dừng ở câu đầu tiên trả lời "có":

1. Có chỉ mục trên bảng lớn trả lời θ, r vừa bộ nhớ, và n_r·c_s ≤ một lần quét (bảng mẫu 44 ms)? → **dùng chỉ mục**.
2. θ không là so bằng? → **theo khối**. Chỉ đẳng thức phân rã theo nhóm khối đúng với mọi θ.
3. Hai bảng đã sắp theo A? → **trộn**.
4. Lô một lượt b_b = ⌊M / (⌈b_N/M⌉ + 1)⌋ bằng 0? → **theo khối** (băm phải đệ quy).
5. ℓ = ⌈b_N/(M−2)⌉ ≤ ℓ\* = (1 + b_N/b_L)(3 + 80/b_b)? → **theo khối**; ngược lại → **băm** (băm lai nếu còn chỗ giữ s₀).

Ở đây N là bảng nhỏ, L là bảng lớn, và 80 = 2·t_S/t_T.

Thêm một bảng nhỏ "bảng mẫu" (3 ô × 4 cột b_b, ℓ, ℓ\*, chọn). Các số tôi đã kiểm lại:

| Ô | b_b | ℓ | ℓ\* | Chọn |
|---|---|---|---|---|
| M = 3 | ⌊3/35⌋ = 0 | 100 | — | theo khối (băm đệ quy) |
| M = 25 | ⌊25/5⌋ = 5 | 5 | 1,25·19 ≈ 24 | theo khối |
| gấp 100, M = 400 | ⌊400/26⌋ = 15 | 26 | 1,25·8,3 ≈ 10 | băm |

Kiểm lại ℓ\* bằng số trên biểu đồ: 1 015,6/44 ≈ 23 và 42 082/4 000 ≈ 10,5. Hai số khớp.

Dòng b_b **tự sinh ra lô 5 và lô 15** của biểu đồ. Nhờ vậy "b_b lớn" thôi là lời khuyên, và chỗ căng giữa "lô lớn" với "một lượt" được gỡ: lô lớn nhất bị M chặn trên.

**A2. lec13-s06-01: thêm hai dòng.**
- Ngay dưới bảng, chứng minh một dòng, chữ nhỏ: "Băm ≈ (b_N + b_L)(3t_T + 2t_S/b_b); theo khối ≈ ℓ lần quét L, mỗi lần b_L·t_T; chia hai vế được ℓ\*." Bằng lời: 3 là đọc, ghi, đọc lại; 2/b_b là hai lần định vị cho mỗi lô.
- Dòng khối đệm đổi công thức p thành "p = ⌈log_K(b_r/M)⌉". Dời "bỏ lần ghi cuối" sang cột công thức.
- Thêm "chọn thay thế: số đoạn giảm nửa, có lợi khi bớt được một lượt (M = 3: p 8 → 7)". Số liệu lấy từ lec13-s03-09.

**A3. lec13-s06-02: định nghĩa tại chỗ.** Đổi cột "Bảo đảm" thành "Ý tưởng", mỗi ô một câu:
- vòng lặp lồng: "mỗi t_r quét cả s";
- theo khối: "mỗi nhóm M − 2 khối của r quét s một lần (1 khối đọc s, 1 khối ra)";
- dùng chỉ mục: "mỗi t_r một lần tra";
- trộn: "một lượt như TRỘN, ghép từng nhóm G_s";
- băm: "chia cùng h, ghép từng cặp r_i, s_i".

Dưới bảng thêm một dòng chữ nhỏ: "c_s = (h_i+2)(t_S+t_T) · G_s: các bản ghi của s cùng giá trị A · n_h: số phân hoạch · r₀, s₀: phân hoạch giữ trong bộ nhớ · theo khối: s là bảng lớn; băm: s là bảng dựng (nhỏ)".

**A4. Sửa nhỏ**
- lec13-s06-00: thay dòng quy tắc bằng bản rút gọn của A1: "chỉ mục trả lời θ, r vài bản ghi: chỉ mục · θ khác so bằng, hay băm đệ quy, hay ℓ ≤ ℓ\*: theo khối · đã sắp: trộn · còn lại: băm".
- lec13-s06-03:
  - Đổi tiêu đề thành "Vấn đề trung tâm: sắp, ghép tốn bao nhiêu ms".
  - Dời "t_S = 40 t_T" lên dòng đổi ra ms: "t_T = 0,1 ms, t_S = 4 ms".
  - Ghi "ms" trên ba trục.
  - Vẽ viền cột thắng ra ngoài cột, để thấy phần định vị màu xanh.
  - Bỏ "ℓ = 100" vì đã có "quét s: 100 lần".
  - Nhãn băm cùng một kiểu: "13 lần · đệ quy", "3 lần · lô 5", "3 lần · lô 15".
- lec13-s06-05: thêm câu 2(b) "nếu θ là r.A = s.B?". Đáp án: b_b = ⌊12/85⌋ = 0, băm phải đệ quy, vẫn theo khối. Câu này kiểm nhánh 4.
- lec13-s06-06: sửa thành "13.1–13.6 ở cuối các mục; 13.7–13.15 trong tệp bài tập", hoặc bỏ nhãn 13.6 khỏi lec13-s03-10.

### Phương án B (đủ trình tự NT-DSFA-14, vẫn 7 trang)

**Cân trang:** đổi chỗ lec13-s06-03 với lec13-s06-04. Không thêm, không bỏ trang nào.

| Vị trí | Nội dung |
|---|---|
| lec13-s06-00 | Câu hỏi của lec13-s01-05 và quy tắc rút gọn (A4) |
| lec13-s06-01 | Tính chất và kết quả, có ngưỡng ℓ\* và chứng minh một dòng (A2) |
| lec13-s06-02 | Thẻ thuật toán: ý tưởng · truyền · định vị (A3), tách thành hai cột |
| lec13-s06-03 mới | Dòng ý tưởng "đổi mọi chi phí ra số lần quét bảng lớn; hỏi từ điều kiện cứng tới điều kiện chi phí" và listing bên dưới |
| lec13-s06-04 mới | Biểu đồ hiện tại làm ví dụ chạy tay, hiện dần theo lượt bấm |
| lec13-s06-05, -06 | Như A4 |

Listing cho lec13-s06-03 mới:

```
CHỌN-KẾT-NỐI(N, L, θ, M)            ▷ N: bảng nhỏ · L: bảng lớn
  nếu có chỉ mục trên L trả lời θ, ℓ = 1 và n_N·c_s ≤ QUÉT(L):
      trả DÙNG-CHỈ-MỤC               ▷ bảng mẫu: QUÉT = 44 ms
  nếu θ không là so bằng: trả THEO-KHỐI
  nếu N, L đã sắp theo A: trả TRỘN
  b_b ← LÔ-MỘT-LƯỢT(b_N, M)
  nếu b_b = 0: trả THEO-KHỐI         ▷ băm phải đệ quy
  nếu ⌈b_N/(M−2)⌉ ≤ NGƯỠNG(b_N, b_L, b_b): trả THEO-KHỐI
  trả BĂM (BĂM-LAI nếu M ≫ √(b_N·b_b))
LÔ-MỘT-LƯỢT(b_N, M): trả ⌊M / (⌈b_N/M⌉ + 1)⌋
NGƯỠNG(b_N, b_L, b_b): trả (1 + b_N/b_L)(3 + 2(t_S/t_T)/b_b)
CHỌN-CÁCH-SẮP(r, M)
  không đọc qua chỉ mục không phân cụm       ▷ 41 000 ms
  với mỗi b_b: K ← ⌊M/b_b⌋ − 1; p ← ⌈log_K(số đoạn)⌉; giữ b_b cho ms nhỏ nhất
  chọn thay thế nếu số đoạn giảm nửa bớt được một lượt
```

Dưới listing, hai dòng chữ nhỏ:
- Cài đặt: "n_N là ước lượng; khóa lệch thì băm tràn, phải đệ quy, ℓ\* thực tăng".
- Đánh giá: "bỏ qua 2ℓ của theo khối và 4n_h của băm".

**Chạy tay trên lec13-s06-04 mới.** Đây là nơi duy nhất được dùng `fragment`.
- **Dòng tĩnh:** "t_T = 0,1 ms, t_S = 4 ms; sinh viên 100 khối (N), đăng ký học 400 khối (L)".
- **⟨bấm 1⟩ Bốn thanh sắp**, theo CHỌN-CÁCH-SẮP: chỉ mục bị loại; lô 1 cho p = 1, 1 848 ms; lô 5 cho p = 2, 1 288 ms; chọn lô 5. Có thể thêm thanh thứ năm "M = 3, chọn thay thế: p = 7, mỗi khối 15 lần (6 000 thay 6 800 lần truyền)", với số ms tính theo cùng quy ước.
- **⟨bấm 2⟩ Ô M = 3:** "b_b = ⌊3/35⌋ = 0 → THEO-KHỐI". Hai phép tính 4 810 và 24 650 ms của dòng đầu trang hiện tại dời xuống đây.
- **⟨bấm 3⟩ Ô M = 25:** "b_b = 5; ℓ = 5 ≤ 24 → THEO-KHỐI (250 so với ≤ 1 015,6 ms)".
- **⟨bấm 4⟩ Ô gấp 100:** "b_b = 15; ℓ = 26 > 10 → BĂM (≤ 42 082 so với 105 208 ms)". Thêm một dòng: "lô 1 thì ℓ\* ≈ 104 > 26: theo khối". Dòng này cho thấy vì sao b_b phải có trong quy tắc.

**Hình đề xuất cho ba ô dưới.** Thay ba thang riêng bằng **một trục log chung "số lần quét bảng lớn"**, vạch 1, 10, 100, 1 000.
- Cột theo khối cao ℓ: 100, 5, 26.
- Cột băm cao ms băm chia cho ms một lần quét L: ≈ 560, ≈ 23, ≈ 10,5.
- Mỗi ô có một vạch đứt ngang ở mức ℓ\*, nhãn "ngưỡng".
- Số ms ghi trên đầu cột; giá trị băm giữ dấu "≤".

Khi đó câu hỏi "cột nào thấp hơn" chính là câu hỏi "ℓ có vượt ngưỡng không". Mắt sinh viên đọc ra quy tắc mà không cần so ba thang khác nhau.

**Khuyến nghị:** làm A ngay vì ít công. Riêng việc đổi chỗ hai trang của B gần như không tốn gì mà sửa được chỗ lệch trình tự lớn nhất, nên làm luôn.

---

## Chấm điểm

Vòng này chỉ sửa một chi tiết trên biểu đồ (dấu ≤), nên tôi giữ nguyên điểm vòng trước. Mục Kể lại vẫn hổng ở ba chỗ: thứ tự hỏi, ngưỡng theo khối–băm, quy tắc chọn cách sắp. Vì vậy ba tiêu chí có điều kiện chưa thể lên 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,0 |
| Mạch dẫn dắt | 6,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 5,5 |
| Từ lý thuyết đến thuật toán | 6,0 |
