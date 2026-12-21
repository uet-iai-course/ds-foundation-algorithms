# Nhận xét của Claude CLI (thay Codex): mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 11 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach5-2026-12-21-gd2-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bitmap Index và chỉ mục đảo" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 5 "Bitmap Index và chỉ mục đảo" (lec12-s05-00 → lec12-s05-10)

Tôi đã đọc 11 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Tôi không truy cập trang web, nên mọi nhận xét dựa trên ảnh chụp. Khi nói một trang "đã đổi" hay "giữ nguyên", tôi so với mô tả bản trước trong `nhan-xet-truoc.md`.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Khi câu hỏi có nhiều điều kiện (khoa nào, lương bao nhiêu) hoặc nhiều từ khóa, em muốn biết bản ghi nào khớp mà không phải đọc cả bảng. Cách làm là kết hợp các điều kiện ngay trên chỉ mục. Sau đó mới quyết định đọc khối nào, hoặc không đọc gì nếu chỉ cần đếm. Phần này bắt đầu từ bitmap trên bảng giảng viên 12 bản ghi, gồm AND, OR, NOT và chi phí tính theo từ máy. Tiếp theo là điều kiện dung lượng để chuyển sang danh sách định danh, tức chỉ mục đảo trên ba tài liệu, cùng phép giao hai danh sách bằng hai con trỏ. Phần kết thúc ở truy vấn "ít nhất k trong q từ khóa", giải bằng cách trộn lần lượt vào danh sách đếm.

Chỗ em chưa nắm được ý đồ:
- Trang mở đầu hứa "rồi chỉ đọc khối chứa kết quả". Nhưng chính lời giải (b) lại kết luận đọc khối 2 và 4 *chậm hơn* quét cả 4 khối (8,2 ms > 4,4 ms). Vậy khi nào chỉ đọc khối chứa kết quả mới có lợi? **Không rút ra được từ trang chiếu** (lec12-s05-00, lec12-s05-03).
- Từ lec12-s05-05, em hiểu rằng khi ít bản ghi khớp thì danh sách định danh gọn hơn bitmap. Nhưng vì sao từ khóa trong tài liệu lại đúng là trường hợp ấy (rất nhiều từ, mỗi từ chỉ có trong ít tài liệu) thì **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06).

### 1.2. Các phương pháp và thuật toán

**A. Lập bitmap (lec12-s05-01)**
- *Ý tưởng:* Mỗi giá trị của một thuộc tính có một hàng bit. Bit thứ j cho biết bản ghi j có mang giá trị đó hay không.
- *Các bước:* Đánh số bản ghi từ 1 đến 12. Chọn một giá trị, ví dụ Finance. Ghi 1 vào cột của bản ghi còn tồn tại và thuộc Finance (cột 2 và 9), ghi 0 vào các cột còn lại. Làm tương tự cho mọi giá trị.
- *Vì sao giải được vấn đề:* Kiểm điều kiện trở thành đọc bit, và các hàng cùng thứ tự cột nên ghép được với nhau.
- *Khác cách trước:* Băm theo khoa ở mạch 4 dẫn tới một thùng chứa bản ghi của một khoa. Bitmap chỉ đánh dấu vị trí nên ghép được nhiều điều kiện.
- *Chỗ thiếu:* Em chưa thấy lương của bản ghi nào cả. Hàng "lương = 80 000 (9, 12)" và hàng "lương từ 80 000 (lập sẵn)" em chỉ có thể tin là đúng. Cách các bit được tạo ra từ bản ghi thật **không rút ra được từ trang chiếu** (lec12-s05-01, lec12-s05-02).

**B. AND, OR và quyết định đọc khối (lec12-s05-01 → lec12-s05-03)**
- *Ý tưởng:* Ghép các bit cùng cột.
- *Các bước:*
  - Finance AND lương 80 000: chỉ cột 9 có cả hai bit bằng 1, ứng với Singh.
  - (a) Comp. Sci. OR Physics: giữ cột có ít nhất một bit 1, được 5 bản ghi (cột Σ).
  - (b) Lấy (a) AND hàng lương từ 80 000: còn cột 4, 6 và 11, tức 3 bản ghi.
  - Nếu chỉ cần đếm thì đếm bit, không đọc bảng. Nếu cần tên thì hàng "khối" cho thấy 4 và 6 nằm ở khối 2, còn 11 ở khối 4. Đọc rời hai khối tốn 8,2 ms, chậm hơn quét 4 khối liền (4,4 ms).
- *Vì sao giải được vấn đề:* Bảng chưa cần đọc mà đã biết số lượng và vị trí bản ghi khớp.
- *Chỗ dễ hiểu nhầm:* Comp. Sci. và Physics không có cột chung, và Σ = 5 = 3 + 2. Vì vậy em dễ nghĩ OR là cộng hai hàng. Trang không có cột nào mà cả hai bit đều bằng 1.

**C. NOT với bitmap tồn tại E (lec12-s05-04)**
- *Ý tưởng:* Đảo hàng bit, rồi AND với E để loại những vị trí không còn bản ghi.
- *Các bước:* Xóa bản ghi 4, nên E[4] = 0. Đảo hàng Comp. Sci. được 9 bit 1, trong đó có cột 4 đã bị xóa. AND với E còn 8 bit 1.
- *Vì sao giải được vấn đề:* Chỉ đảo bit thì đếm thừa vị trí rỗng. Nhìn dọc cột 4 là thấy ngay.
- *Khác AND và OR:* Phép NOT cần thêm thông tin về những vị trí hợp lệ.
- *Chỗ chưa rõ:* Câu hỏi (c) không được phát biểu thành lời. Em tự suy ra rằng (c) hỏi những người không thuộc Comp. Sci. trong số bản ghi còn tồn tại.

**D. Thực hiện theo từ máy (lec12-s05-04, lec12-s05-05)**
- *Ý tưởng:* Một phép AND hoặc OR trên một từ w bit xử lý w vị trí cùng lúc.
- *Các bước:* Cắt bitmap thành các từ 32 bit. Làm AND hoặc OR trên từng cặp từ. Với NOT, mỗi từ cần hai phép: bù, rồi AND với từ tương ứng của E.
- *Khác cách trước:* Trước đây em xét từng cột. Giờ một phép xử lý cả từ.
- *Chỗ thiếu:* Em thấy E = 1110 1111 1111 rồi 20 số 0 và đoán đó là phần đệm. Nhưng sau khi bù, 20 bit đệm này biến thành 1, và chính phép AND với E xóa chúng đi. Điều này **không rút ra được từ trang chiếu** (lec12-s05-05), vì bảng ở lec12-s05-04 chỉ có 12 cột.

**E. Chỉ mục đảo (lec12-s05-05, lec12-s05-06)**
- *Ý tưởng:* Với mỗi từ, chỉ lưu số hiệu các tài liệu chứa từ đó, xếp tăng dần.
- *Các bước:* Với `data`, dò bảng tài liệu và thấy tài liệu 1 và 2, nên L(data) = [1, 2]. Làm tương tự cho `clean` và `base`.
- *Vì sao giải được vấn đề:* Theo lec12-s05-05, khi 64m < n_r thì danh sách gọn hơn bitmap.
- *Khác bitmap:* Bitmap B_data = 1|1|0 ghi cả ba vị trí, còn danh sách [1, 2] chỉ ghi vị trí khớp. Cùng thông tin, chỉ khác cách ghi.

**F. Giao hai danh sách bằng hai con trỏ (lec12-s05-07)**
- *Ý tưởng:* Hai danh sách đều tăng, nên chỉ cần đi tới, không bao giờ lùi.
- *Các bước:* So 1 với 1: bằng nhau, xuất 1, tiến cả hai con trỏ. So 2 với 3: 2 nhỏ hơn, tiến i. Ở đây bỏ 2 là an toàn vì "bên kia đã tới 3". Danh sách L(data) hết thì dừng. Kết quả là [1], sau 2 lần so.
- *Kiểm chứng:* 110 AND 101 = 100 cho cùng kết quả.
- *Chỗ chưa trọn:* Quy tắc dừng chỉ xuất hiện ở khung 3, không có trong danh sách quy tắc. Ví dụ cũng chưa có lần nào chỉ tiến j, dù em suy được theo đối xứng.

**G. Ít nhất k trong q từ khóa (lec12-s05-09)**
- *Ý tưởng:* Đếm xem mỗi tài liệu nằm trong bao nhiêu danh sách, rồi so với ngưỡng k.
- *Ví dụ:* Ba danh sách nằm ngay trên trang. Mỗi tài liệu có đúng 2 từ. Với k = 2 được {1, 2, 3}, với k = 3 được tập rỗng. k = q là AND, k = 1 là OR.
- *Chỗ chưa trọn:* Mọi tài liệu có cùng số đếm, nên em không thấy ngưỡng loại một tài liệu mà OR vẫn giữ.

**H. Trộn lần lượt vào danh sách đếm (lec12-s05-10)**
- *Ý tưởng:* Giữ một danh sách các cặp "định danh : số đếm", rồi trộn từng danh sách mới vào theo ba quy tắc ở góc phải trên: bằng thì cộng 1; chỉ ở cũ thì giữ; chỉ ở mới thì đặt bằng 1.
- *Các bước (giờ em tự dựng lại được):*
  1. Sau `data`: 1:1, 2:1.
  2. Thêm `clean` [1, 3]:
     - So 1 với 1: bằng, được 1:2.
     - So 2 với 3: 2 chỉ ở cũ, giữ 2:1.
     - Danh sách đếm cũ hết: 3 chỉ ở mới, chép thành 3:1, không cần so.
     - Tổng 2 lần so.
  3. Thêm `base` [2, 3]:
     - So 1 với 2: giữ 1:2.
     - So 2 với 2: được 2:2.
     - So 3 với 3: được 3:2.
     - Tổng 3 lần so.
  4. Với k = 2, xuất 1, 2, 3.
- *Vì sao giải được vấn đề:* Số đếm cuối cùng chính là c(u) ở trang trước.
- *Khác phép giao:* Tài liệu 2 chỉ khớp một từ sau lượt `clean` nhưng vẫn được giữ, và lượt `base` nâng nó lên 2. Phép giao thì sẽ bỏ nó. Em tự thấy điều này qua ô 2:1 → 2:2, nhưng trang không nói thành lời.
- *Chỗ thiếu:*
  - Ví dụ không có trường hợp định danh mới *nhỏ hơn* định danh cũ đang xét. Quy tắc "chỉ ở mới: 1" cũng không nói ô mới đặt ở đâu. Em đoán là theo thứ tự tăng.
  - Các cặp số được so em phải tự dựng lại, vì hình chỉ cho kết quả sau mỗi lượt.
  - Vì sao trộn *lần lượt* mà không trộn cả q danh sách một lúc, và cận T(q+1)/2 ở kết luận là tốt hay xấu, đều **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.3. Các công thức chính

1. **B_a[j] = 1 khi bản ghi j tồn tại và có A = a (lec12-s05-01).**
   - A là thuộc tính (khoa), a là giá trị (Finance), j là số thứ tự bản ghi.
   - B_Finance[9] = 1 và B_80 000[9] = 1 cùng chỉ vào Singh.
   - Chỗ thiếu: n_r là "số bản ghi đánh số". Sau khi xóa bản ghi 4, lec12-s05-05 vẫn dùng n_r = 12 dù chỉ còn 11 bản ghi. n_r là số vị trí hay số bản ghi hiện có? **Không rút ra được từ trang chiếu** (lec12-s05-04, lec12-s05-05). Ở mạch 1, n_r là số bản ghi.

2. **2(4 + 0,1) = 8,2 ms > 4,4 ms = 4 + 4 · 0,1 (lec12-s05-03).**
   - Vế trái: hai khối rời, mỗi khối một lần định vị (xanh, 4 ms) và một lần truyền (cam, 0,1 ms).
   - Vế phải: một lần định vị và truyền 4 khối liền.
   - Màu và đơn giá đúng với mạch 2, nên em đọc được ngay.
   - Chỗ chưa nói: chi phí đọc chính các bitmap chưa được tính vào.

3. **⌈n_r/w⌉ và 2⌈n_r/w⌉ (lec12-s05-05).**
   - Số từ máy cần xử lý, làm tròn lên vì từ cuối chưa đầy (10 000 = 312 · 32 + 16, nên cần 313 từ).
   - NOT tốn hai phép mỗi từ (bù, rồi AND với E), nên được 626.

4. **64m < n_r (lec12-s05-05).**
   - 64m là số bit của danh sách m định danh, n_r là số bit của bitmap.
   - 156 định danh còn gọn hơn bitmap, 157 thì không.

5. **110 AND 101 = 100, [1, 2] ∩ [1, 3] = [1] (lec12-s05-07).** Hai cách biểu diễn cho cùng một kết quả.

6. **Số lần so ≤ |L₁| + |L₂| (lec12-s05-08).**
   - Vế trái là số lần so, vế phải là tổng độ dài hai danh sách. Ví dụ: 2 ≤ 2 + 2.
   - Lý do (mỗi lần so, ít nhất một con trỏ tiến một ô và không lùi) **không rút ra được từ trang chiếu** (lec12-s05-08). Em chỉ đoán được khi lật lại hình ở lec12-s05-07.
   - Câu bất biến "số đã qua nhỏ hơn hai số đang chỉ" mất nghĩa khi một danh sách đã hết.

7. **≤ 2t_S + (b₁ + b₂)t_T (lec12-s05-08).**
   - (1) là hai lần định vị, mỗi danh sách một lần. (2) là thời gian truyền b₁ + b₂ khối. Với b₁ = b₂ = 1 được 8,2 ms.
   - Khi danh sách dài, phép trộn đọc xen kẽ giữa hai danh sách. Vì sao vẫn chỉ cần hai lần định vị thì **không rút ra được từ trang chiếu** (lec12-s05-08).

8. **c(u) = |{i : u ∈ L(x_i)}| ≥ k (lec12-s05-09).**
   - Tập trong ngoặc là những từ khóa có chứa tài liệu u. Dấu |·| đếm số phần tử của tập đó.
   - So c(u) với k để giữ hoặc loại tài liệu.

9. **T, c_i(u), c_q(u) = c(u) (lec12-s05-10).**
   - T là tổng độ dài các danh sách, ở đây 2 + 2 + 2 = 6.
   - c_i(u) là số danh sách trong i danh sách đầu có chứa u.
   - Em *đoán* rằng ô u ở hàng thứ i (sau data, thêm clean, thêm base) ghi đúng c_i(u). Nhưng hình không gắn nhãn c₁, c₂, c₃, và trang không phát biểu đó là bất biến.

10. **Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q ≤ T(q+1)/2 (lec12-s05-10).**
    - Em ghép được số hạng iT/q với hình:
      - Lượt 2: 2 · 6/3 = 4 = 2 + 2 (danh sách đếm 2 ô cộng danh sách mới 2 phần tử).
      - Lượt 3: 3 · 6/3 = 6 = 4 + 2. Số 4 ứng với ô nét đứt "tối đa 4 ô".
    - Như vậy iT/q = (i − 1) · T/q (danh sách đếm tối đa) + T/q (danh sách mới). Tuy nhiên:
      - Giả thiết "mỗi danh sách có T/q phần tử" chỉ xuất hiện ở dòng Kết luận, *sau* công thức.
      - Bước (T/q)(2 + … + q) và ý nghĩa của số hạng "− T/q" (lượt 1 chỉ khởi tạo, không so) **không rút ra được từ trang chiếu**.
      - Dòng "5 ≤ 10 ≤ 12" không có nhãn. Em tự gán: 5 là số lần so thực tế, 10 là tổng cận từng lượt, 12 là cận gọn.
      - Kết luận cho em biết điều gì về nhược điểm của cách trộn lần lượt thì **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.4. Tóm tắt những chỗ chưa kể lại được

| Trang | Chỗ không rút ra được từ trang chiếu |
|---|---|
| lec12-s05-00, lec12-s05-03 | Khi nào "chỉ đọc khối chứa kết quả" thắng quét (ví dụ hiện tại thì thua) |
| lec12-s05-01, lec12-s05-02 | Bit được tạo ra từ bản ghi nào, lương bao nhiêu; hàng "lập sẵn" lấy từ đâu |
| lec12-s05-04, lec12-s05-05 | n_r là số vị trí hay số bản ghi; vai trò của 20 bit 0 trong E |
| lec12-s05-05 → lec12-s05-06 | Vì sao từ khóa là trường hợp "ít bản ghi khớp" nên dùng danh sách |
| lec12-s05-08 | Vì sao số lần so ≤ \|L₁\| + \|L₂\|; điều kiện để chỉ cần 2 lần định vị |
| lec12-s05-10 | Bất biến của danh sách đếm; giả thiết cùng độ dài đặt sau công thức; nghĩa của − T/q và của 12; kết luận là ưu hay nhược điểm |

So với vòng trước, danh sách này ngắn hơn rõ rệt ở lec12-s05-10. Định nghĩa T, các số 2, 3, 4, 6 và lý do của cận 6 nay đã đọc được trên trang.

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

### 2.1. Nhận định chung

Lần sửa này tập trung vào lec12-s05-10 và ba chỗ sửa nhỏ (lec12-s05-03, lec12-s05-06, lec12-s05-09). Các chỗ đã sửa đều sửa đúng và gọn. Hai thay đổi giá trị nhất:
- **Ô nét đứt "tối đa 4 ô" cùng nhãn "đếm cũ hết"** ở lec12-s05-10 trả lời đúng hai thắc mắc lớn nhất của sinh viên ở vòng trước.
- **Phép so 8,2 ms > 4,4 ms** ở lec12-s05-03 nối mạch 5 với bài học cốt lõi của mạch 2.

Ngược lại, các ưu tiên về trực quan hóa từ máy (lec12-s05-05), chứng minh từ chuyển động con trỏ (lec12-s05-08) và bản ghi nguồn của bitmap (lec12-s05-01) gần như giữ nguyên.

### 2.2. Đối chiếu từng đề xuất

| Đề xuất lần trước | Trang | Mức thực hiện | Nhận xét |
|---|---|---|---|
| 3.2 Thay nhãn "data hết" bằng "danh sách đếm cũ đã hết" | s05-10 | **Đã làm** | Nhãn mới là "đếm cũ hết". Quy tắc này nay dùng lại được ở lượt sau. |
| 3.3 Phát biểu đủ quy tắc trộn | s05-10 | **Một phần, khá** | Khung ba quy tắc "bằng: cộng 1 / chỉ ở cũ: giữ / chỉ ở mới: 1" gọn và dễ nhớ. Còn thiếu: phát biểu theo con trỏ như lec12-s05-07, trường hợp định danh mới nhỏ hơn định danh cũ, và chép phần còn lại khi danh sách *mới* hết trước. |
| 3.4 Bất biến của danh sách đếm | s05-10 | **Một phần** | Đã định nghĩa c_i(u) và c_q(u) = c(u), đúng hướng. Chưa có câu nối "ô u ở hàng i ghi c_i(u)" và hình không gắn nhãn c₁, c₂, c₃. |
| 3.7 Ô thứ tư nét đứt "tối đa 4 ô" | s05-10 | **Đã làm tốt** | Giải thích đúng vì sao cận lượt 3 là 6 chứ không phải 5. |
| 3.6 Phân biệt 5, 10, 12 | s05-10 | **Một phần** | Hình đã ghi "2 lần so ≤ 4 = 2 + 2" và "3 lần so ≤ 6 = 4 + 2", dòng "2 + 3 = 5 ≤ 4 + 6 = 10 ≤ 12" khớp số. Chưa có nhãn "thực tế / cận từng lượt / cận gọn". |
| 3.8 Định nghĩa T, dựng iT/q | s05-10 | **Một phần** | T đã được định nghĩa. Giả thiết cùng độ dài vẫn nằm sau công thức. Chưa tách (i − 1)T/q + T/q, chưa có bước (T/q)(2 + … + q). |
| 3.9 Kết luận bằng nhược điểm, câu hỏi nối sang 12.15 | s05-10 | **Chưa làm** | Kết luận chỉ nêu lại cận. |
| 3.1 Vì sao quy tắc bỏ số nhỏ của phép giao không dùng được | s05-10 | **Chưa làm thành lời** | Tài liệu 2 ở trạng thái 2:1 → 2:2 có trên hình, nhưng không ai chỉ ra. |
| 3.5 Ví dụ ba ngưỡng cho ba kết quả khác nhau | s05-09 | Chưa làm | — |
| 4.6 Đặt ba danh sách cạnh công thức c(u) | s05-09 | **Đã làm** | Chưa đóng khung tài liệu 2, chưa ghi điều kiện 1 ≤ k ≤ q. |
| 4.7 Phân biệt ô vừa cập nhật với ô giữ nguyên | s05-10 | Chưa làm | Hàng cuối vẫn tô ba ô như nhau. Ô 1:2 được giữ nguyên trông giống hệt hai ô vừa tăng. |
| 3.11 Biến ba bit thành quyết định đọc khối, so với quét | s05-03 | **Đã làm phần cốt lõi** | Có phép so 8,2 > 4,4, màu nhất quán với mạch 2. Chưa có hình bốn khối, chưa ghi rằng chi phí đọc bitmap chưa tính. Câu này còn tạo ra mâu thuẫn mới với lec12-s05-00 (xem 3.2 dưới đây). |
| 4.4 Ba ô bằng nhau cho B_data | s05-06 | **Đã làm** | Chưa đánh số 1, 2, 3 trên đầu ô, chưa giải thích chữ "đảo". |
| 3.10 Mở đầu bằng câu hỏi trên bốn khối | s05-00 | Chưa làm | — |
| 3.12, 3.13 Chuyển [4, 6, 11] sang danh sách, giải lại bằng hai con trỏ | s05-06, s05-07 | Chưa làm | — |
| 3.14–3.17 Hình từ máy, thanh dung lượng, phân biệt bit / khối / từ | s05-01, s05-05 | Chưa làm | — |
| 3.18–3.20 Bất biến và cận từ hình con trỏ, giả thiết I/O | s05-08 | Chưa làm | Trang giữ nguyên. |
| 4.1 Bản ghi nguồn của bitmap | s05-01 | Chưa làm | — |
| 4.2 Phát biểu ba truy vấn, OR có cột trùng, nguồn của hàng "lập sẵn" | s05-02 | Chưa làm | — |
| 4.3 Định nghĩa đủ E, tách N với n_r | s05-04 | Chưa làm | — |
| 4.5 Đưa quy tắc dừng lên danh sách quy tắc | s05-07 | Chưa làm | — |

---

## 3. Những gì còn cần sửa, theo thứ tự ưu tiên

### 3.1. Hoàn thiện lec12-s05-10 để công thức chi phí mọc ra từ hình

Đây vẫn là trang nặng nhất của mạch. Hình đã có đủ nguyên liệu, nên chỉ cần thêm nhãn và sắp lại thứ tự, không phải vẽ lại.

**(a) Đổi cột ghi số lần so bên phải thành một bảng nhỏ ba cột, thẳng hàng với từng hàng của hình.** Hiện "= 2 + 2" bị rớt xuống dòng riêng, trông như tách khỏi "2 lần so ≤ 4".

| Lượt | So thực tế | Cận = ô đếm tối đa + danh sách mới |
|---|---|---|
| thêm clean | 2 | 2 + 2 = 4 |
| thêm base | 3 | 4 + 2 = 6 |
| cộng | **5** | **10** |

Nối số 4 ở hàng "thêm base" về ô nét đứt "tối đa 4 ô" bằng một mũi tên mảnh. Sau bảng mới cho hiện công thức tổng quát.

**(b) Đưa giả thiết lên trước công thức và tách số hạng.** Viết: "Giả sử mỗi danh sách có T/q phần tử. Trước lượt i, danh sách đếm có tối đa (i − 1)T/q ô." Sau đó đặt ngoặc dưới:

(i − 1)T/q + T/q = iT/q, với phần đầu là "danh sách đếm tối đa" và phần sau là "danh sách mới".

Khi đó hai số 4 và 6 trong bảng là đúng trường hợp i = 2 và i = 3. Thêm một dòng trung gian (T/q)(2 + 3 + … + q) để sinh viên tự thấy vì sao có "− T/q": tổng bắt đầu từ 2 vì lượt 1 chỉ khởi tạo, không so.

**(c) Gắn nhãn cho dòng số.** Viết thành 5 (thực tế) ≤ 10 (cộng cận từng lượt) ≤ 12 (cận gọn T(q+1)/2).

**(d) Biến kết luận thành nhược điểm và câu hỏi mở.** Tô một màu cho ô của tài liệu 1 ở cả hai lượt trộn: nó bị so ở lượt `clean` *và* lại bị so ở lượt `base`. Câu kết đề xuất:

> Mỗi lượt duyệt lại cả danh sách đếm cũ, nên phần tử của danh sách đầu bị so tới q − 1 lần. Cận khoảng Tq/2 tăng theo q, trong khi chỉ có T phần tử.
>
> **Câu hỏi:** có thể nhìn đầu cả q danh sách cùng lúc để mỗi phần tử chỉ được lấy ra một lần không?

Câu hỏi này dẫn thẳng sang bài 12.15 (lec12-s07-08) mà không lộ lời giải dùng đống.

**(e) Nói thành lời vì sao không được bỏ như phép giao.** Thêm một chú thích cạnh ô 2:1 ở hàng "thêm clean": "chưa đủ k, nhưng còn base, nên giữ lại". Ô 2:2 ở hàng cuối nối ngược về ô này. Đồng thời gắn nhãn c₁, c₂, c₃ bên trái ba hàng và phát biểu bất biến một dòng:

> Sau lượt i, mỗi tài liệu đã gặp có đúng một ô, ghi c_i(u).

Ba quy tắc trong khung chính là ba trường hợp giữ bất biến này.

**(f) Phân biệt ô theo hành động.** Ở mỗi hàng, tô màu cam cho *chữ số đếm* vừa tăng, viền nét đứt cho ô mới (đã có), và để màu trung tính cho ô được giữ nguyên (1:2 ở hàng cuối). Việc tô nền ba ô đạt ngưỡng để sang một lượt bấm riêng, đi kèm dòng "k = 2: xuất 1, 2, 3".

**(g) Trường hợp còn thiếu.** Thêm một câu hỏi nhỏ, không cần hình: "Nếu trộn `base` trước, danh sách đếm là 2:1, 3:1. Khi thêm `data` = [1, 2], số 1 đặt ở đâu?" Sinh viên sẽ phát hiện quy tắc "chỉ ở mới" phải chèn theo thứ tự tăng.

Nếu trang quá chật, tách thành hai lượt bấm: lượt 1 gồm hình và quy tắc, lượt 2 gồm bảng số lần so, công thức và kết luận.

### 3.2. Gỡ mâu thuẫn giữa lec12-s05-00 và lec12-s05-03

Chỗ này mới phát sinh ở bản này và cần sửa ngay. Trang mở đầu bán ý "chỉ đọc khối chứa kết quả", nhưng lời giải (b) cho thấy làm vậy *chậm hơn*. Sinh viên sẽ hỏi: vậy bitmap có lợi ở đâu?

- **Sửa câu mở đầu (lec12-s05-00):** "Kết hợp điều kiện trên bit trước khi đọc bảng: đếm thì không đọc khối nào; lấy bản ghi thì đọc khối chứa kết quả, *nếu số khối đó đủ ít*."
- **Thêm dưới phép so ở lec12-s05-03 một dòng dùng lại số liệu mạch 1 (bảng `takes`, 400 khối):**
  - Đọc rời k khối thắng quét khi 4,1k < 4 + 0,1 · b_r.
  - Bảng giảng viên, b_r = 4: không k nào thỏa, quét luôn thắng.
  - Bảng `takes`, b_r = 400: k ≤ 10 (10 · 4,1 = 41 < 44; 11 · 4,1 = 45,1 > 44).

  Dòng này cùng dạng với phép tính m ≤ 6 mà sinh viên sẽ gặp lại ở lec12-s06-03, nên tạo được một sợi chỉ xuyên bài.
- **Một câu hỏi mở tùy chọn:** "Đọc liền khối 2–4 thì sao?" Đáp án: 4 + 3 · 0,1 = 4,3 ms < 4,4 ms. Bitmap cho biết khối nào cần đọc theo đúng thứ tự, nên có thể chọn cách đọc thay vì chỉ so "đọc rời" với "quét".
- **Ghi rõ** rằng con số trên chưa tính chi phí đọc chính các bitmap.

### 3.3. lec12-s05-08: dựng cận và bất biến từ hình con trỏ

Trang này giữ nguyên từ vòng trước, và đây là chỗ khiến tiêu chí cân bằng trực giác–chứng minh chưa lên được.

- **Đặt lại thu nhỏ khung 2 của lec12-s05-07** bên trái: bốn ô của hai danh sách, hai số 1 tô xám (đã qua), con trỏ ở 2 và 3, kết quả [1].
- **Ghi cạnh hình:** "Mỗi lần so, ít nhất một con trỏ tiến một ô và không lùi; có 4 ô nên tối đa 4 lần so." Lúc đó công thức "≤ |L₁| + |L₂|" chỉ còn là việc ghi lại điều vừa thấy.
- **Viết lại bất biến** để còn đúng cả khi một danh sách đã hết: "Mọi số chung trong phần đã qua đều đã xuất; mọi số bị bỏ không thể có trong phần còn lại của danh sách kia."
- **Thay câu "Mỗi danh sách đọc liền: một lần định vị"** bằng giả thiết đầy đủ: "Mỗi danh sách nằm liền và được đọc trọn vào bộ nhớ trong một lượt." Như vậy công thức 2t_S + (b₁ + b₂)t_T không bị hiểu là áp dụng cả khi đọc xen kẽ hai vùng đĩa.

Cách lập luận này sẽ được dùng lại nguyên vẹn cho cận mỗi lượt trộn ở lec12-s05-10.

### 3.4. lec12-s05-05: cho thấy một từ máy (giữ đề xuất cũ, rút gọn)

Một hình nhỏ đặt trên phần công thức bên trái:
- Hai hàng 32 ô: 12 ô đầu là bit của (a) và hàng "lương từ 80 000", 20 ô sau tô xám, ghi "đệm".
- Một ngoặc bao cả 32 ô, ghi "1 từ máy, 1 phép AND". Hàng kết quả làm nổi bit 4, 6, 11.
- Thêm một hàng "bù Comp. Sci.": 20 ô đệm thành 1, có dấu ✗, kèm ghi chú "AND với E xóa cả vị trí đã xóa lẫn bit đệm".

Hình này giải thích luôn vì sao E có 20 số 0. Với 10 000 vị trí, chỉ cần vẽ dãy từ 1, từ 2, …, từ 313, trong đó từ 313 có 16 ô dữ liệu và 16 ô đệm.

Thêm một dòng nhỏ về ký hiệu: "n_r ở đây là số vị trí bitmap (12), kể cả vị trí đã xóa." Hoặc dùng một ký hiệu riêng cho số vị trí bitmap.

### 3.5. Các sửa nhỏ còn lại

- **lec12-s05-01, lec12-s05-02:** Thêm một hàng "Lương (nghìn)": 65, 90, 40, 95, 60, 87, 75, 62, 80, 72, 92, 80. Đây là số liệu đã dùng ở lec12-s07-06, nên nhất quán với bài tập. Đặt hàng này trên hàng "lương từ 80 000". Khi đó chữ "lập sẵn" không còn là điều phải tin: sinh viên tự dò được cột 2, 4, 6, 9, 11, 12. Ở lec12-s05-01 có thể làm nổi riêng cột 9: Singh, Finance, 80.
- **lec12-s05-02:** Thêm một câu hỏi chặn hiểu nhầm "OR là cộng": "Finance OR lương = 80 000 ở cột 9 bằng mấy?" (vẫn là 1, nên Σ = 3 chứ không phải 4). Ghi đủ ba câu hỏi (a), (b), (c) ngay trên trang này.
- **lec12-s05-04:** Phát biểu (c) thành lời: "Sau khi xóa bản ghi 4, bao nhiêu người không thuộc Comp. Sci.?"
- **lec12-s05-06:** Đánh số 1, 2, 3 trên ba ô của B_data. Thêm một mũi tên đổi chiều "tài liệu → từ" thành "từ → tài liệu" để giải thích chữ "đảo". Có thể thêm một dòng nối với phần bitmap: (b) = 000101000010 tương ứng với [4, 6, 11].
- **lec12-s05-07:** Thêm quy tắc "3. Một bên hết: dừng" vào danh sách quy tắc. Đổi dòng dẫn thành câu hỏi "Tài liệu nào chứa cả data và clean?".
- **lec12-s05-09:** Đóng khung số 2 ở L(data) và L(base), nối tới c(2) = 2. Thêm điều kiện 1 ≤ k ≤ q. Ví dụ biến thể với ba ngưỡng cho ba kết quả khác nhau có thể để làm câu hỏi tự kiểm tra, không bắt buộc.
- **Một câu so sánh nối hai nửa mạch** (đặt ở lec12-s05-08 hoặc lec12-s05-10): "AND bitmap tốn ⌈n_r/w⌉ phép dù khớp ít hay nhiều; giao danh sách tốn ≤ |L₁| + |L₂| lần so, tỉ lệ với số định danh khớp." Câu này cho sinh viên một lý do về *thời gian* để chọn chỉ mục đảo, bổ sung cho lý do về dung lượng 64m < n_r.

---

## 4. Kết luận

Bản này sửa đúng chỗ đau nhất của vòng trước. lec12-s05-10 nay có quy tắc trộn rõ, nhãn "đếm cũ hết", ô nét đứt "tối đa 4 ô", số lần so từng lượt và định nghĩa T. Nhờ vậy sinh viên tự chạy tay được thuật toán và khớp được hai số 4, 6 với công thức. lec12-s05-03 thêm một phép so I/O có giá trị sư phạm cao. Hai thay đổi nhỏ ở lec12-s05-06 và lec12-s05-09 đều hữu ích.

Phần còn thiếu nằm ở ba chỗ:
1. **lec12-s05-10:** chưa nói thành lời bất biến, giả thiết cùng độ dài, ý nghĩa của 12 và "− T/q", và kết luận chưa nêu nhược điểm.
2. **lec12-s05-00 và lec12-s05-03:** mâu thuẫn mới giữa lời hứa ở trang mở đầu và kết quả trên trang lời giải.
3. **lec12-s05-05, lec12-s05-08, lec12-s05-01:** gần như chưa đổi, vẫn thiếu hình từ máy, chứng minh cận từ con trỏ và bản ghi nguồn.

Mục Kể lại như sinh viên vẫn còn những chỗ "không rút ra được từ trang chiếu" ở ý 1, ý 2 và ý 3, nên ba tiêu chí có điều kiện chưa thể đạt 9. Tôi tăng điểm Cân bằng trực giác–chứng minh từ 7,5 lên 8,0, vì cận ở lec12-s05-10 nay đã có chỗ bám vào hình. Các tiêu chí khác giữ 8,5: có tiến bộ, nhưng chưa đủ để vượt ngưỡng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
