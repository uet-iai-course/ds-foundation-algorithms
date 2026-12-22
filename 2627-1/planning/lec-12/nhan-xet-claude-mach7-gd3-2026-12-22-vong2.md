# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 7 "Bài tập trên lớp" (lec12-s07)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–6 và chỉ đọc 14 ảnh trang của mạch 7.)*

### 1. Ý đồ của phần này

Phần này cho em chạy tay ba cấu trúc đã học trên dữ liệu nhỏ: chèn vào B+-Tree, chèn vào bảng băm mở rộng, và phép VÀ trên bitmap theo khoảng. Mỗi bài kết thúc bằng một con số để kiểm một tính chất. Bài cuối giải lại bài toán "ít nhất k trong q từ khóa" bằng heap. Theo s07-09, lý do là cách trộn lần lượt so một định danh tới q − 1 lần, khoảng 16,5T phép so khi q = 32. Phần này đi từ cây, qua băm, tới bitmap, rồi tới thuật toán mới, và trang cuối gom thành bảng "bất biến được kiểm".

Bản này khá hơn bản trước vì s07-00 đã nói mục đích "kiểm bất biến" và "thay trộn lần lượt bằng heap". Vẫn **không rút ra được từ trang chiếu (lec12-s07-00)** vì sao cần kiểm các bất biến này, tức là mỗi bài nối với vấn đề trung tâm của bài (400 khối, 100 truy vấn mỗi giây, mục tiêu 10 ms) thế nào. Trang cũng không nói heap thắng bao nhiêu.

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (s07-01 → s07-03)**
- *Ý tưởng:* chèn vào lá. Lá thừa thì tách đôi và chép khóa đầu lá mới lên cha. Cha thừa con trỏ thì tách và chuyển khóa giữa lên trên. Gốc tách thì cây cao thêm một mức.
- *Từng bước:* tìm lá rồi đặt khóa vào. Lá có 4 khóa thì chia thành hai lá 2 | 2, và khóa đầu lá mới (5, 11, 19, 29) được chép lên cha nhưng vẫn ở lá. Khi chèn 31, gốc tạm có 5 con trỏ. Em giữ P₁, P₂, P₃; khóa K₃ = 19 rời nút và đi lên; P₄, P₅ sang nút mới. Gốc vừa tách nên em tạo gốc mới 19, chiều cao tăng từ 2 lên 3. Chèn 10 làm tách lá [5, 7, 9, 10] và chép 9 lên cha; cha có 4 con nên dừng.
- *Vì sao đúng:* chiều cao chỉ tăng ở gốc, nên mọi lá luôn cùng mức.
- *Khác trước:* vẫn là thuật toán của mạch 2, chỉ chạy trên số.
- *Chỗ em chưa kể được:*
  - Quy tắc lá tạm 4 khóa chia **2 | 2** (lá cũ giữ ⌈n/2⌉ khóa) vẫn **không rút ra được từ trang chiếu (s07-01)**. Dòng "Nhắc lại" chỉ nói lá tách thì chép khóa nào lên cha. Em đoán số khóa mỗi bên từ ví dụ ở s07-02.
  - Ở s07-02b, "5 = 2hᵢ + 1, hᵢ = 2" đứng ngay dưới "hᵢ = 2 → 3". **Không rút ra được từ trang chiếu (s07-02b)** hᵢ ở đây là chiều cao trước hay sau khi chèn. Trang cũng không chỉ trên hình năm nút nào được ghi.

**b) Băm mở rộng (s07-04 → s07-05b)**
- *Ý tưởng:* chọn thùng theo g bit đầu của h(x). Thùng đầy thì chia theo thêm một bit. Nếu chỉ một mục trỏ tới thùng đó thì phải nhân đôi bảng trước.
- *Từng bước:* đổi h(x) ra 3 bit. Gặp thùng đầy, em kiểm luật dừng trước. Nếu gⱼ = g thì số mục trỏ tới thùng là 2⁰ = 1: em nhân đôi bảng rồi tách thùng. Nếu gⱼ < g, như khi chèn 29 (g_B = 1 < 3), em tách thùng ngay. Khi đó B có 4 mục trỏ tới, sau tách còn 2. Cuối cùng em cộng số mục của từng thùng: 2 + 1 + 1 + 2 + 2 = 8 = 2³.
- *Vì sao đúng:* mỗi lần chỉ chia một thùng, không băm lại cả tệp.
- *Chỗ em chưa kể được:* **không rút ra được từ trang chiếu (s07-05)** cách ba lần tách đầu diễn ra:
  - Bit nào quyết định khóa ở lại hay sang thùng mới.
  - Vì sao khi chèn 17 cả 2, 3, 11 đều sang C còn A rỗng rồi nhận 17.
  - Bảng địa chỉ trông thế nào khi g = 1 và g = 2.

  Trang chỉ có một bảng chữ dài, mỗi dòng một trạng thái.
- *Một chỗ dễ vấp:* ở s07-05b, E = [7, 23, 31] đầy và cả ba khóa cùng băm thành 111. Em tự hỏi: chèn thêm một khóa băm thành 111 thì sao? Trang không đặt câu hỏi này, dù đây chính là trường hợp luật dừng mà câu (b) ở s07-05 nói "không chạy".

**c) Bitmap theo khoảng (s07-06, s07-07)**
- *Ý tưởng:* 11 mức lương gộp thành 4 khoảng, mỗi khoảng một hàng bit. Em lấy VÀ với bitmap Finance rồi đọc bản ghi để kiểm lại.
- *Từng bước:* đặt bit 1 vào hàng khoảng chứa lương của từng bản ghi. "Từ 80" nằm trọn trong S4, nên em lấy S4 VÀ Finance và được {2, 9}. Sau đó em kiểm lương thật của hai bản ghi này.
- *Chỗ em chưa kể được:*
  - **Không rút ra được từ trang chiếu (s07-07)** một trường hợp bị loại khi kiểm lương. Bản ghi 7 và 10 có lương dưới 80 nhưng không thuộc Finance, nên phép VÀ đã bỏ chúng trước khi kiểm. Vì vậy em không thấy tận mắt vì sao bước kiểm là bắt buộc.
  - Kết luận "quét 4 khối rẻ hơn" làm em hỏi: vậy bitmap dùng để làm gì? Trang không nói tình hình trên `takes` 400 khối.

**d) K-TRONG-Q bằng min-heap (s07-08 → s07-09b), thuật toán mới**
- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách, nên đỉnh heap luôn là định danh nhỏ nhất chưa xử lý.
- *Từng bước:*
  1. Đưa phần tử đầu của mỗi danh sách vào heap, kèm tên danh sách.
  2. Đọc định danh u ở đỉnh và đặt đếm = 0.
  3. Lấy ra liên tiếp mọi phần tử mang định danh u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp lại cho tới khi heap rỗng.
- *Khác trước:* TRỘN-LẦN-LƯỢT so lại một định danh ở mỗi lần trộn, tới q − 1 lần. Ở đây mỗi phần tử qua heap đúng một lần.
- *Chỗ em chưa kể được:*
  - **Không rút ra được từ trang chiếu (s07-09b)** lập luận vì sao "u ra liền nhau" và vì sao đếm bằng số danh sách chứa u. Trang chỉ nêu bất biến. Câu "Danh sách tăng nghiêm ngặt: các bản sao của u ra liền nhau" ở s07-09 lại gán sai nguyên nhân. Các bản sao ra liền nhau là nhờ đỉnh nhỏ nhất và danh sách đã xếp. Tính *nghiêm ngặt* chỉ bảo đảm mỗi danh sách góp u nhiều nhất một lần, nên đếm không bị thừa.
  - **Không rút ra được từ trang chiếu (s07-09b)** heap nhanh hơn bao nhiêu khi q = 32. Trang chỉ ghi "TRỘN-LẦN-LƯỢT: theo q · heap: theo log".
  - Ví dụ chạy tay không có định danh nào bị loại (cả ba có đếm = 2 ≥ k). Vì vậy dòng "nếu đếm ≥ k" chưa bao giờ sai trên trang.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁,P₂,P₃ \| P₄,P₅; K_t = K₃ = 19 (s07-02b) | Nút tạm có 5 con trỏ. Nút cũ giữ 3 con trỏ đầu, khóa thứ 3 (19) rời nút và lên cha. | Đã có nhãn K₁…K₄ dưới các khóa, nhưng chữ nhỏ. Công thức hiện ở lượt bấm 3, cùng TẠO-GỐC-MỚI, tức là sau bước mà nó giải thích. |
| hᵢ = 2 → 3 (s07-02b) | Cây thêm một mức, và chỉ thêm ở gốc. | Đủ. |
| 5 = 2hᵢ + 1, hᵢ = 2 (s07-02b) | Số nút phải ghi: mỗi mức 2 nút, cộng gốc mới. | Không rõ hᵢ là chiều cao trước hay sau. Hình không đánh dấu 5 nút được ghi. |
| h(x) = x mod 8, viết 3 bit (s07-04, s07-05) | Phần dư khi chia 8, viết thành 3 bit; bit đầu dùng để tra bảng. | Đủ. |
| gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1 (s07-05) | Thùng đầy chỉ có 1 mục trỏ tới, nên không chia được mục mà phải nhân đôi bảng. | Trang thiếu nửa câu "1 mục, nên nhân đôi trước"; em phải nhớ lại s03-05. |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | Trước khi tách, 4 mục trỏ tới B; sau khi tách, B giữ 2 mục và E nhận 2 mục. | Đủ. |
| 2_A + 1_C + 1_D + 2_B + 2_E = 8 = 2³ (s07-05b) | Cộng số mục của từng thùng được đúng số mục của bảng, tức bất biến (I2). | Đủ; đã có tên thùng dưới mỗi số hạng. |
| 2(4 + 0,1) = 8,2 > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời so với một lần định vị cộng bốn lần truyền liền. | Đủ. Số "4" chỉ số khối đã đổi sang màu trung tính, tách khỏi 4 ms định vị. |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09) | Số phép so của TRỘN-LẦN-LƯỢT khi mỗi danh sách dài T/q. | Đã có giả thiết T/q. Từng số hạng đo gì (tổng độ dài D qua các lần trộn) vẫn **không rút ra được từ trang chiếu (s07-09)**; em phải nhớ lại s05-06. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) Dựng heap từ q phần tử đầu; (2) T lần lấy đỉnh, mỗi lần cỡ log kích thước heap. | Trang không nói vì sao log(q+1) chứ không phải log q, cả ở s07-08. Nhãn (2) không nhắc T − q lần ĐẨY-VÀO, dù hình có ghi "3 ĐẨY-VÀO". |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Nêu mục đích của mạch | s07-00 | Làm một phần | Đã có câu "kiểm bất biến…; bài cuối thay trộn lần lượt bằng heap". Chưa có con số (16,5T → ?), chưa có hình bốn ô, chưa nối với vấn đề trung tâm. Bitmap được gọi là có "bất biến", nhưng tính chất kiểm ở đây (S4 chứa trọn "từ 80") thật ra là tính chất bao hàm. |
| Nhắc lại quy tắc tách lá; diễn đạt lại "3 \| 2 con trỏ" | s07-01 | Làm một nửa | Phần tách nút trong đã rõ ("nút tạm 5 con trỏ, giữ t = 3, chuyển K₃"). Quy tắc lá 2 \| 2 vẫn thiếu. |
| Bảng đủ 10 lần chèn; hình "sau 23" | s07-02 | Chưa làm | Bảng vẫn 4 dòng. Hình thứ ba vẫn là "sau 29", trong khi câu (a) hỏi cây sau mỗi lần tách. Nhãn "chép" trên 19 ở cây "sau 29" là việc của lần chèn 23. |
| Ghi K₁…K₄; thêm dòng chi phí 2hᵢ + 1 | s07-02b | Đã làm, cần chỉnh | Nhãn K có nhưng nhỏ và chen giữa các vạch. Vạch đứt "t = 3" cắt ngang ô 19, nên nhìn như 19 bị chia đôi. Dòng chi phí mơ hồ về hᵢ. |
| Câu hỏi dự đoán "Chèn 10: cây cao thêm không?" | s07-03 | Chưa làm | — |
| Luật dừng ghi rõ "= 3 (thay 32)" | s07-04 | Làm một phần | Đã có "(gⱼ = 3)". Chưa nói 3 thay cho 32, chưa nêu vế "mọi bản ghi cùng giá trị băm" (vế này có ở s07-05). |
| Sửa câu luật dừng sai với dữ liệu | s07-05 | **Đã làm tốt** | "Không thùng đầy nào có mọi giá trị băm trùng nhau" giờ đúng. Thêm 2⁰ = 1 và cột "Thùng đầy, gⱼ = g" giúp thấy ngay vì sao cả ba lần đều nhân đôi. |
| Hình ba bảng địa chỉ thu nhỏ, tô bit, nhãn "tách lệch" | s07-05 | **Chưa làm** | Đây là đề xuất ưu tiên số một của lần trước và vẫn là lỗ hổng lớn nhất ở phần băm. |
| Tách khung trước/sau, bỏ đường cắt nhau | s07-05b | Làm một phần | Đã có khung "trước tách" xám và khung "sau tách". Đường từ 100, 101 vẫn tỏa tới cả B cũ lẫn B mới, đường từ 110, 111 vẫn cắt qua ô B cũ, nên hình vẫn rối. |
| Tên thùng dưới tổng; tách câu (c) khỏi kiểm (I2) | s07-05b | **Đã làm tốt** | Ngoặc A, C, D, B, E đọc được ngay. Câu (c) và "Kiểm (I2)" đã thành hai dòng, nhưng (c) chưa có lý do ("vì luật dừng chưa chạy"). |
| Dòng chi phí "3 lần nhân đôi, 4 lần tách" | s07-05b | Chưa làm | — |
| Quy tắc "ứng viên ⊇ đáp án"; phản ví dụ; câu hỏi ranh giới 80 | s07-06/07 | Chưa làm | Câu "S4 gồm cả 70–79, nên kiểm lương" vẫn là lý do riêng cho ví dụ này, chưa thành quy tắc chung. |
| Nối với quy mô `takes` | s07-07 | Chưa làm | — |
| Đổi màu số khối "4" | s07-07 | Đã làm | — |
| Đầu vào/Đầu ra; ứng dụng máy tìm kiếm | s07-08 | Chưa làm | — |
| Giả thiết T/q dưới 16,5T | s07-09 | Đã làm | Có "(mỗi danh sách T/q)" và "so một định danh ở tới q − 1 lần trộn". |
| Ý tưởng hai câu; hình đặt cạnh nhau TRỘN-LẦN-LƯỢT và heap | s07-09 | Làm rất ít | Chỉ thêm câu "Danh sách tăng nghiêm ngặt: các bản sao của u ra liền nhau", và câu này gán sai nguyên nhân (xem mục Kể lại). |
| Lập luận ba dòng cho bất biến | s07-09b | **Chưa làm** | Câu hỏi (a) ở s07-08 đòi "giải thích vì sao đúng" nhưng lời giải không giải thích. |
| Số liệu so sánh khi q = 32, q = 1000 | s07-09b | **Chưa làm** | — |
| Bộ nhớ, cài đặt, nhãn ĐẨY-VÀO | s07-09b | Chưa làm | — |
| Không ngắt dòng "2 + … = 8" | s07-10 | Đã làm | — |
| Cột chi phí/bài học; câu tự kiểm | s07-10 | Chưa làm | — |

**Tóm lại:** các sửa nhỏ, cục bộ (câu chữ, nhãn, màu) đã được làm đúng và tốt. Ba sửa lớn chưa làm:
1. Hình băm mở rộng từng bước ở s07-05.
2. Lập luận tính đúng của K-TRONG-Q ở s07-09b.
3. Con số so sánh heap với TRỘN-LẦN-LƯỢT ở s07-09b.

Đây cũng là những chỗ mục Kể lại vẫn vấp.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 luyện thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên khuôn "đề → chạy tay → kiểm bằng số" là hợp lý. K-TRONG-Q là thuật toán mới, nên ít nhất phải đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Nó cũng là bước "cải tiến" của TRỘN-LẦN-LƯỢT ở mạch 5. Đề bài 12.15 còn đòi giải thích vì sao đúng.

| Bước | K-TRONG-Q (s07-08 → 09b) | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 | s07-01, 04, 06 | s07-08 thiếu Đầu vào/Đầu ra, trong khi s05-05 đã có khuôn này. |
| Ví dụ | data/clean/base, nối với mạch 5 | dữ liệu nhỏ | Ví dụ heap không có định danh bị loại. Ví dụ bitmap không có ứng viên bị loại khi kiểm. |
| Ứng dụng thực tế | **Thiếu** | **Thiếu** | Không nhắc máy tìm kiếm ("2 trong 3 từ khóa", s01-10), không nhắc `takes`. |
| Tính chất của bài toán | Một câu ở s07-09, gán sai nguyên nhân | — | Thiếu hai tính chất: (i) khi đỉnh là u, mọi danh sách chứa u đang có u ở đầu; (ii) tính nghiêm ngặt làm mỗi danh sách góp u một lần. Chưa có chứng minh. |
| Ý tưởng | "trộn q danh sách một lượt bằng heap" | — | Câu này không nói heap chứa gì, và không có hình trực quan. |
| Mã giả có hàm con | Có VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | Dòng "Nhắc lại" có tên hàm | Chú thích "▷ lấy ra" đặt ở dòng chỉ *xem* đỉnh (`u ← định danh ở đỉnh H`). |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 5 lượt bấm, tốt | s07-02b, 03, 05b có hình hiện dần | s07-05 chỉ có bảng chữ. Ở s07-02b, công thức t hiện sau bước nó giải thích. |
| Cài đặt | **Thiếu** | — | Thiếu: cặp (định danh, ℓ), phá hòa khi trùng định danh, đọc danh sách theo khối. |
| Đánh giá: bất biến và cách giữ | Chỉ *nêu* bất biến | Có số kiểm | Thiếu ba bước khởi tạo, giữ, kết thúc nhóm. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | Có O(·); thiếu số, bộ nhớ, tốt/xấu nhất | 12.9 và 12.13 có chi phí; 12.11 không | Không có số so với 16,5T. |
| Cải tiến | **Thiếu** | — | Ví dụ: k = q thì giao có nhảy cóc; q nhỏ thì hai cách xấp xỉ nhau. |
| Bài tập cuối mạch | s07-10 là bảng tổng kết | | Thiếu câu tự kiểm. |

---

## Vấn đề và đề xuất theo trang

### Cần sửa trước hết

**lec12-s07-09b: tính đúng và con số**

1. Thay câu bất biến bằng lập luận ba dòng, hiện ở lượt bấm 5:
   - *Khởi tạo:* heap có phần tử đầu của mỗi danh sách.
   - *Giữ:* lấy (u, ℓ) thì đẩy phần tử kế của L[ℓ]. Vì L[ℓ] tăng nghiêm ngặt, phần tử này lớn hơn u, nên không nhập vào nhóm u.
   - *Kết thúc nhóm:* mọi định danh nhỏ hơn u đã được lấy hết. Vì vậy mỗi danh sách chứa u đang có u ở đầu, tức là u đang nằm trong heap. Khi đỉnh lớn hơn u, đếm đúng bằng số danh sách chứa u.
2. **Hình đề xuất** chèn vào ô "danh sách" của hình hiện có: một vạch dọc màu cam cắt qua ba hàng data/clean/base, gọi là "biên". Bên trái biên là các ô đã gạch, các ô ngay phải biên là nội dung heap. Ở mỗi lượt bấm, biên dịch sang phải một nhóm. Nhãn: "mọi ô < u đã ở bên trái biên, nên mọi bản sao của u đứng ngay tại biên". Sinh viên sẽ *thấy* vì sao các bản sao ra liền nhau.
3. Thay "TRỘN-LẦN-LƯỢT: theo q · heap: theo log" bằng dòng số có ghi giả thiết. Giả thiết: mỗi lần lấy đỉnh đi xuống ⌊log₂ q⌋ mức, mỗi mức ≤ 2 phép so.

   | q | TRỘN-LẦN-LƯỢT | Heap |
   |---|---|---|
   | 32 | ≈ 16,5T | ≲ 10T |
   | 1000 | ≈ 500T | ≲ 20T |

   Kèm một câu: "q nhỏ thì hai cách xấp xỉ nhau; heap thắng rõ khi q lớn". Câu này trung thực hơn là chỉ ghi "theo log".
4. Nhãn (2) ghi đủ: "T lần LẤY-ĐỈNH, T − q lần ĐẨY-VÀO". Thêm dòng bộ nhớ: "heap ≤ q phần tử; TRỘN-LẦN-LƯỢT giữ D tới T phần tử".
5. Thêm một dòng cho trường hợp bị loại: "k = 3: mọi đếm = 2 < 3, không xuất gì". Nếu muốn trực quan hơn, thêm L(index) = [4]: nhóm 4 có đếm 1, ô "xuất" ghi "loại".

**lec12-s07-05: hình bảng địa chỉ cho g = 1, 2, 3**

Giữ bảng chữ, nhưng mỗi lượt bấm thêm một bảng địa chỉ thu nhỏ cùng phong cách s07-05b:
1. *Chèn 7, g = 0 → 1:* mục 0 → A [2, 3], mục 1 → B [5, 7]. Bit 1 của 0̲10, 0̲11, 1̲01, 1̲11 viền đậm.
2. *Chèn 17, g = 1 → 2:* mục 00 → A, mục 01 → C, mục 10 và 11 cùng trỏ B. Tô bit 2 của 0**1**0, 0**1**1, 0**1**1, cả ba bằng 1. Nhãn "tách lệch: cả ba sang C, A rỗng". Sau đó 17 (0**0**1) vào A.
3. *Chèn 19, g = 2 → 3:* C tách theo bit 3; 2 (01**0**) ở lại C, còn 3, 11 (01**1**) sang D cùng 19.

Thêm một câu: "nếu khóa mới cũng rơi vào 01, vòng *lặp* của CHÈN-MỞ-RỘNG tách thêm lần nữa".

### Các trang khác

**lec12-s07-00**
- Thêm một dòng mục đích: "Mỗi bài kiểm một tính chất đã chứng minh ở mạch 2, 3, 5 bằng một con số. Bài cuối đưa TRỘN-LẦN-LƯỢT (≈16,5T khi q = 32) về cỡ T log q".
- Hình bốn ô ngang (B+-Tree, Băm mở rộng, Bitmap, Heap). Dưới mỗi ô ghi mạch gốc và tính chất sẽ kiểm. Ô Heap viền đậm, nhãn "mới".

**lec12-s07-01**
- Bổ sung vào "Nhắc lại": "lá tạm 4 khóa [a b c d] → [a b] | [c d], c chép lên (lá cũ giữ ⌈4/2⌉ = 2)".

**lec12-s07-02**
- Thêm một cây "sau 23" (gốc 5 | 11 | 19, lá 19, 23). Có thể giữ "sau 29" như cây thứ tư, nhãn "không tách, lá đầy 3: sắp tách".
- Bảng thêm các dòng chèn không tách (2, 3, 5, 11, 19) bằng chữ xám, để thấy đủ 10 lần chèn.

**lec12-s07-02b**
- Đưa khối công thức t = ⌈5/2⌉ = 3, P₁P₂P₃ | P₄P₅, K₃ = 19 lên **lượt bấm 2**, cùng TÁCH-NÚT-TRONG.
- Thay vạch đứt cắt qua 19 bằng hai vạch đứt hai bên ô 19, kèm mũi tên cong từ 19 lên gốc mới. Phóng to nhãn K₁…K₄ và đặt thẳng dưới từng khóa.
- Sửa dòng chi phí thành "hᵢ = 2 (trước khi chèn): 2 nút mỗi mức × 2 mức + gốc mới = 5 = 2hᵢ + 1, đúng cận xấu nhất". Gắn huy hiệu nhỏ "ghi" lên đúng 5 nút: [19, 23], [29, 31], [5 | 11], [29], [19].

**lec12-s07-03**
- Lá tạm [5, 7, 9, 10] đang nằm tách xa bên phải, dễ đọc thành lá thứ năm. Nên đặt nó ngay trên cặp lá [5, 7] và [9, 10], nối bằng mũi tên "TÁCH-LÁ".
- Thêm câu dự đoán trước lượt bấm 2: "Chèn 10: cây có cao thêm không?"

**lec12-s07-04**
- Ghi "luật dừng: gⱼ = 3 (ở mạch 3 là 32), hoặc mọi bản ghi trong thùng cùng 3 bit".

**lec12-s07-05b**
- Trong khung "sau tách", chỉ vẽ mũi tên liền 100, 101 → B và 110, 111 → E. Ở khung "trước tách", bỏ hẳn mũi tên và thay bằng nhãn "100–111 trỏ B cũ (4 mục)". Hết đường cắt nhau.
- Câu (c) thêm lý do: "không nối tràn vì luật dừng chưa lần nào chạy".
- Thêm dòng chi phí, nối về s03-10: "3 lần NHÂN-ĐÔI-BẢNG, 4 lần TÁCH-THÙNG; mỗi lần tách 1 đọc + 2 ghi".
- Thêm câu tự kiểm: "E = [7, 23, 31] đầy, cả ba là 111. Chèn 39 (h = 111): tách theo bit 3 được gì? Luật dừng có chạy không?" Câu này biến điều dễ gây thắc mắc thành bài học về luật dừng.

**lec12-s07-07**
- Nêu quy tắc chung: "khoảng chứa trọn điều kiện thì bitmap cho **tập ứng viên ⊇ đáp án**; phải đọc bản ghi để lọc".
- Thêm phản ví dụ trên lưới: một ô giả định "nếu bản ghi 7 (75) thuộc Finance: VÀ cho {2, 7, 9}, kiểm lương loại 7", vẽ chữ xám, viền đứt.
- Thêm một dòng quy mô: "trên `takes` 400 khối: đọc rời 2 khối 8,2 ms ≪ quét 44 ms". Như vậy kết luận "quét rẻ hơn" chỉ đúng với bảng 4 khối.

**lec12-s07-08**
- Thêm "Đầu vào: q danh sách đảo **tăng nghiêm ngặt**, tổng dài T; k. Đầu ra: định danh nằm trong ≥ k danh sách, tăng dần."
- Thêm một dòng ứng dụng: máy tìm kiếm trả trang chứa ít nhất 2 trong 3 từ của truy vấn.
- Giải thích log(q+1) bằng nửa câu (ví dụ "để q = 1 không cho log 1 = 0"), hoặc đổi về O(log q) cho thống nhất.

**lec12-s07-09**
- Sửa câu tính chất thành hai ý: "đỉnh nhỏ nhất và danh sách đã xếp, nên các bản sao của u ra liền nhau; tăng nghiêm ngặt, nên mỗi danh sách góp u nhiều nhất một lần".
- Chuyển "▷ lấy ra" xuống dòng LẤY-ĐỈNH, và thêm "▷ xem đỉnh" ở dòng đọc u.
- Nếu còn chỗ, thêm hình nhỏ: dải D phình dần qua q − 1 lần trộn, các ô của L(x₁) tô đậm ở mọi lần, đặt cạnh dải "mỗi ô qua heap 1 lần".

**lec12-s07-10**
- Thêm cột "Bài học / chi phí": 5 nút ghi khi tạo gốc; mỗi lần tách thùng 1 đọc + 2 ghi; bitmap theo khoảng cần kiểm lại; heap ≲ 2T log₂ q so với ≈ qT/2.
- Kết bằng một câu tự kiểm, ví dụ "k = 3 trên ví dụ: heap xuất gì, sau bao nhiêu lần LẤY-ĐỈNH?" hoặc câu về khóa 39 ở s07-05b.

---

## Điểm mạnh nên giữ

- s07-02b đánh số bước ①–⑥ trùng tên hàm. Cặp nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút" phân biệt rõ hai kiểu tách. Nhãn K₁…K₄ mới thêm nối được hình với công thức.
- s07-03 làm mờ nhánh phải với nhãn "không đổi"; nhãn "8 < 9" và "4 con: dừng" giải thích từng quyết định.
- s07-05 nay đúng với dữ liệu. Cột "Thùng đầy, gⱼ = g" cùng 2⁰ = 1 cho thấy vì sao ba lần đầu đều nhân đôi.
- s07-05b có ngoặc tên thùng dưới tổng, nên bất biến (I2) kiểm được ngay trên trang.
- Hình heap ở s07-09b đánh số nhóm trên ô đã gạch, khớp với cột "xuất", kèm "6 LẤY-ĐỈNH, 3 ĐẨY-VÀO".

---

## Chấm điểm

Mục Kể lại vẫn có chỗ "không rút ra được từ trang chiếu": ý đồ ở s07-00, quy tắc tách lá ở s07-01, các lần tách ở s07-05, tính đúng và mức thắng của heap ở s07-09b. Vì vậy hai tiêu chí đầu chưa được 9. Ý 3 cũng chưa đầy đủ ở các công thức 16,5T, 2hᵢ + 1 và log(q+1), nên "Liên kết ví dụ–toán" chưa được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7 |
