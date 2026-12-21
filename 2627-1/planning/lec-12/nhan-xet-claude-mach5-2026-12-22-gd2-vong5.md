# Nhận xét của Claude CLI (thay Codex): mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `0df0fbf`; 11 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-21-gd2-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sau chỉnh sửa: mạch 5 "Bitmap Index và chỉ mục đảo" (lec12-s05-00 → lec12-s05-10)

Tôi đã đọc 11 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Khi nói "đã đổi" hay "giữ nguyên", tôi so với những gì bản nhận xét trước mô tả.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Có những truy vấn gồm nhiều điều kiện trên thuộc tính ít giá trị (khoa, mức lương), và những truy vấn gồm nhiều từ khóa. Phần này muốn biết bản ghi nào khớp **trước khi đọc bảng**. Nếu chỉ cần đếm thì không phải đọc khối nào. Nếu cần lấy bản ghi thì chỉ đọc các khối chứa kết quả, khi số khối ấy đủ ít: với `takes`, đọc rời tối đa 10 khối vẫn nhanh hơn quét 400 khối.

Phần này đi theo thứ tự:
1. Bitmap và các phép AND, OR, NOT (cần bitmap tồn tại E) trên bảng giảng viên 12 bản ghi.
2. Chi phí tính theo từ máy, và điều kiện 64m < n_r để danh sách định danh gọn hơn bitmap.
3. Chỉ mục đảo, giao hai danh sách bằng hai con trỏ, chi phí I/O của phép giao.
4. Truy vấn "ít nhất k trong q từ khóa", giải bằng cách trộn lần lượt vào danh sách đếm. Cách này tốn tới T(q+1)/2 lần so.

Chỗ em chưa nắm được ý đồ:
- **Vì sao chuyển từ bitmap sang chỉ mục đảo khi gặp từ khóa:** **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06). Cột phải của lec12-s05-05 kết thúc bằng "64m < n_r thì danh sách gọn hơn". Sang lec12-s05-06 thì bài đổi hẳn sang "tài liệu" và "từ" mà không có câu nào nói rằng mỗi từ khóa thường chỉ nằm trong ít tài liệu, tức m nhỏ. Bản trước có chữ "hiếm" ở tiêu đề và dòng 64|L(x)| < n_r. Bản này bỏ cả hai, nên hết mâu thuẫn với ví dụ n_r = 3, nhưng cũng mất luôn cầu nối.
- **T(q+1)/2 là nhiều hay ít, so với gì, và có cách nào tốt hơn:** **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.2. Các phương pháp và thuật toán

**A. Bitmap (lec12-s05-01, lec12-s05-02)**
- *Ý tưởng:* Mỗi giá trị của thuộc tính có một hàng bit. Bit j bằng 1 khi bản ghi j còn tồn tại và mang giá trị đó.
- *Các bước:* Đánh số bản ghi 1…12. Ghi 1 vào cột của các bản ghi có giá trị đó, ví dụ Finance ở cột 2 và 9. Với "lương từ 80 000", em dò hàng "Lương (nghìn)" ở lec12-s05-02: cột 2, 4, 6, 9, 11, 12.
- *Vì sao giải được vấn đề:* Kiểm một điều kiện thành đọc một bit. Mọi hàng dùng chung thứ tự cột nên ghép được với nhau.
- *Khác cách trước:* Băm và B+-Tree (mạch 3–4) dẫn tới chỗ chứa bản ghi theo **một** khóa. Bitmap đánh dấu vị trí nên kết hợp được nhiều điều kiện trước khi đọc bảng.

**B. AND, OR và quyết định đọc khối (lec12-s05-01 → lec12-s05-03)**
- *Các bước:*
  1. Finance AND lương = 80 000: chỉ cột 9 có cả hai bit 1 (Singh).
  2. (a) Comp. Sci. OR Physics: 5 bản ghi.
  3. (b) (a) AND "lương từ 80 000": còn cột 4, 6, 11, tức 3 bản ghi.
  4. Muốn đếm thì đếm bit. Muốn lấy tên thì hàng "khối" cho thấy phải đọc khối 2 và 4: 2 lần đọc rời tốn 8,2 ms, chậm hơn quét 4 khối (4,4 ms).
  5. Với `takes`: tối đa 10 khối rời (41 ms) thì nhanh hơn quét (44 ms), 11 khối (45,1 ms) thì chậm hơn.
- *Vì sao giải được vấn đề:* Trước khi động tới bảng, em đã biết số kết quả và khối nào chứa chúng, nên chọn được giữa đọc rời và quét.
- *Chỗ phải tự suy:*
  - Dòng 8,2 > 4,4 không có nhãn "giảng viên", trong khi dòng dưới có nhãn `takes`.
  - Nếu kết quả gói trong 1 khối thì đọc rời (4,1 ms) thắng quét (4,4 ms). Em tự tính, trang không nói.
  - Σ = 5 = 3 + 2 dễ khiến em tưởng OR là cộng hai hàng.

**C. NOT với bitmap tồn tại E (lec12-s05-04)**
- *Ý tưởng:* Đảo bit rồi AND với E để bỏ các vị trí không còn bản ghi.
- *Các bước:* Xóa bản ghi 4 thì E[4] = 0, còn n_r vẫn là 12 vị trí (dòng mới, rõ). Bù hàng Comp. Sci. được 9 bit 1, trong đó có cột 4 "đã xóa" (cột được tô). AND với E còn 8.
- *Khác AND, OR:* Theo định nghĩa "tồn tại" ở lec12-s05-01, các B_a đã có bit 0 ở bản ghi bị xóa. AND và OR giữ nguyên số 0 đó, chỉ phép bù biến nó thành 1. Em tự nối được ý này, trang không nói.
- *Chưa rõ:*
  - (c) không có câu hỏi thành lời.
  - Số 8 kiểm được bằng 12 − 3 (Comp. Sci.) − 1 (đã xóa), nhưng trang không chỉ ra.

**D. Thực hiện theo từ máy (lec12-s05-04, lec12-s05-05)**
- *Ý tưởng:* Một phép trên từ w bit xử lý cùng lúc w vị trí.
- *Các bước:* 12 bit nằm gọn trong 1 từ 32 bit, 20 bit sau là 0 trong E. Với j > 12, bit bù bằng 1 nhưng E[j] = 0 nên kết quả là 0. AND/OR tốn 1 phép mỗi từ, NOT tốn 2 phép mỗi từ. Với 10 000 bản ghi cần 313 từ, NOT tốn 626 phép.
- Bản này em **kể lại được**: dòng "j > 12: B̄[j] ∧ E[j] = 1 ∧ 0 = 0" cùng ngoặc "20" thay cho dòng ký hiệu khó hiểu của bản trước.

**E. Danh sách định danh hay bitmap (lec12-s05-05, cột phải)**
- *Ý tưởng:* Khi chưa nén, m định danh 64 bit gọn hơn bitmap n_r bit nếu 64m < n_r. Với n_r = 10 000, ngưỡng là m ≤ 156.
- *Chỗ thiếu:*
  - "Chưa nén" là gì, nén thì sao: trang không nói.
  - Trường hợp nào có m nhỏ như thế: **không rút ra được từ trang chiếu** (lec12-s05-05).

**F. Chỉ mục đảo (lec12-s05-06)**
- *Ý tưởng:* Với mỗi từ, lưu danh sách tăng dần các tài liệu chứa từ đó.
- *Các bước:* Chữ "data" được đóng khung ở tài liệu 1 và 2, nên L(data) = [1, 2]. B_data = 1|1|0 đặt ngay dưới để so: danh sách chỉ ghi vị trí của các bit 1.
- *Chỗ thiếu:*
  - Chữ "đảo" nghĩa là gì: bảng gốc đi từ tài liệu sang từ, chỉ mục đi ngược lại. Trang không nói.
  - Vì sao không dùng luôn bitmap: **không rút ra được từ trang chiếu** (lec12-s05-06), vì với 3 tài liệu thì bitmap 3 bit còn gọn hơn danh sách.

**G. Giao hai danh sách bằng hai con trỏ (lec12-s05-07, lec12-s05-08)**
- *Ý tưởng:* Hai danh sách đều tăng, nên con trỏ chỉ đi tới.
- *Các bước:*
  1. So 1 với 1: bằng nhau, xuất 1, tiến cả hai con trỏ.
  2. So 2 với 3: 2 nhỏ hơn nên tiến i. Bỏ 2 là an toàn vì "bên kia đã tới 3".
  3. Một bên hết thì dừng.
  4. Kết quả [1] sau 2 lần so, khớp với 110 AND 101 = 100.
- *Vì sao đúng (mới):* Dòng "u = L₁[i] < L₂[j]: u ∉ L₂" cùng bất biến cho em lý do bỏ u. Mọi số đã qua của L₂ đều nhỏ hơn u, còn L₂[j] và các số sau lớn hơn u.
- *Vì sao nhanh:* Mỗi lần so có ít nhất một con trỏ tiến, nên số lần so ≤ |L₁| + |L₂|.
- *Chỗ chưa trọn:*
  - Quy tắc dừng chỉ có ở khung 3, không có trong danh sách quy tắc.
  - Bất biến nói về "hai số đang chỉ", nên không còn nghĩa khi một danh sách đã hết.
  - Lec12-s05-08 vẫn chỉ có công thức, không có hình.

**H. Ít nhất k trong q từ khóa (lec12-s05-09)**
- *Ý tưởng:* c(u) là số danh sách chứa u. Giữ u khi c(u) ≥ k. Với k = q là AND, với k = 1 là OR.
- *Ví dụ:* Cả ba tài liệu có c = 2. Với k = 2 được {1, 2, 3}, với k = 3 được ∅.
- *Chưa trọn:* Mọi tài liệu cùng số đếm, nên k = 1 và k = 2 cho cùng kết quả. Em chưa thấy trường hợp nào ngưỡng k loại một tài liệu mà OR vẫn giữ.

**I. Trộn lần lượt vào danh sách đếm (lec12-s05-10)**
- *Ý tưởng:* Giữ danh sách "định danh : số đếm" xếp tăng, và trộn từng danh sách mới vào theo ba quy tắc: bằng thì cộng 1, chỉ ở cũ thì giữ, chỉ ở mới thì ghi 1.
- *Các bước (em dựng lại được):*
  1. c₁: 1:1, 2:1.
  2. Thêm clean [1, 3]: 1:2. Giữ 2:1 ("chưa đủ k: giữ"). Đếm cũ hết thì chép 3:1. Tổng 2 lần so ≤ 4.
  3. Thêm base [2, 3]: 1:2 vẫn bị so (viền cam, "so lại mỗi lượt"), 2:2 và 3:2 tăng. Tổng 3 lần so ≤ 6.
  4. Với k = 2, xuất 1, 2, 3.
- *Khác phép giao:* Số chưa đủ k vẫn được giữ, vì danh sách sau còn có thể nâng số đếm.
- *Vì sao tốn:* Ô vào sớm (số 1) bị so lại ở mọi lượt. Hình cho thấy rõ điều này.
- *Chỗ thiếu:*
  - Nếu định danh mới **nhỏ hơn** định danh cũ đang xét thì ô mới đặt ở đâu: **không rút ra được từ trang chiếu** (lec12-s05-10).
  - Nền xám nghĩa là gì: **không rút ra được từ trang chiếu** (lec12-s05-10). Nền xám có ở 3:1 hàng c₂ (số đếm mới 1, chưa đạt k) và ở cả ba ô hàng c₃. Vậy nó không phải "đạt k", cũng không phải "vừa thay đổi", vì 1:2 ở c₃ không đổi mà vẫn xám.
  - T(q+1)/2 so với mốc T, và lối đi tiếp sang Bài tập 12.15: **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.3. Các công thức chính

1. **B_a[j] = 1 ⇔ bản ghi j tồn tại và A = a (lec12-s05-01).** j là số thứ tự bản ghi, A là thuộc tính, a là giá trị. B_Finance[9] = B_80 000[9] = 1 cùng chỉ vào Singh.
2. **2(4 + 0,1) = 8,2 > 4,4; 10(4 + 0,1) = 41 < 44; 11(4 + 0,1) = 45,1 > 44 (lec12-s05-03).**
   - Số xanh là thời gian định vị, số cam là thời gian truyền, như ở mạch 1–2.
   - "k(4 + 0,1)" là đọc rời k khối, "4 + b·0,1" là quét liền b khối.
   - Hai dòng 1 và 3 thiếu nhãn bảng và số khối. Trang không nói rằng chi phí đọc các bitmap chưa được tính.
3. **⌈n_r/w⌉, 2⌈n_r/w⌉ (lec12-s05-05).** Đây là số từ máy, làm tròn lên vì từ cuối chưa đầy: 10 000 = 312·32 + 16 nên cần 313 từ. NOT tốn 2 phép mỗi từ. Nay n_r rõ nghĩa là "số vị trí, giữ nguyên khi xóa" (lec12-s05-04).
4. **E = 1110 1111 1111 0⋯0 (20 số 0); j > 12: B̄[j] ∧ E[j] = 1 ∧ 0 = 0 (lec12-s05-05).** 20 vị trí cuối từ không ứng với bản ghi nào. Phép bù biến chúng thành 1, và AND với E đưa chúng về 0. Em kể lại được.
5. **64m < n_r (lec12-s05-05).** Vế trái là số bit của danh sách m định danh, vế phải là số bit của bitmap. Ngưỡng 156 có số kiểm 9 984 < 10 000 < 10 048.
6. **110 AND 101 = 100 ↔ [1, 2] ∩ [1, 3] = [1] (lec12-s05-07).** Cùng một kết quả, viết theo hai cách biểu diễn.
7. **≤ |L₁| + |L₂|; 2 ≤ 2 + 2; u = L₁[i] < L₂[j] ⇒ u ∉ L₂ (lec12-s05-08).** Dòng 1–2 là số lần so: mỗi lần so có một con trỏ qua một ô. Dòng 3 là lý do được phép bỏ u.
8. **≤ 2t_S + (b₁ + b₂)t_T (lec12-s05-08).** (1) mỗi danh sách đọc trọn một lượt, tốn 1 lần định vị. (2) truyền b₁ + b₂ khối. Với b₁ = b₂ = 1 được 8,2 ms. Nay giả thiết "đọc trọn" đã được ghi ra.
9. **c(u) = |{i : u ∈ L(x_i)}| ≥ k (lec12-s05-09).** Tập trong ngoặc gồm chỉ số các danh sách chứa u, |·| đếm số phần tử, rồi so với ngưỡng k.
10. **c_i(u), c_q(u) = c(u) (lec12-s05-10).** c_i(u) là số đếm sau i lượt, khớp nhãn c₁, c₂, c₃ của hình.
11. **|L(x_i)| = T/q: Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q ≤ T(q+1)/2 (lec12-s05-10).**
    - Em tách được iT/q = (i−1)T/q (đếm) + T/q (mới) nhờ nhãn "đếm 2 + mới 2", "đếm 4 + mới 2". Trên công thức không có phép tách này.
    - Tổng bắt đầu từ i = 2 vì lượt 1 không so. Trang không ghi.
    - Dòng "5 ≤ 10 ≤ 12" em ghép được với hình: số lần so thực tế, tổng cận từng lượt, cận gọn. Dòng số không có nhãn.
    - **Vấn đề:** cận này chỉ đúng khi các danh sách dài bằng nhau (giả thiết |L(x_i)| = T/q ở đầu dòng). Câu kết luận lại nói chung "tốn tới T(q+1)/2 phép so". Nếu danh sách đầu dài gần T và các danh sách sau mỗi cái 1 phần tử, mỗi lượt vẫn so gần T, tổng xấp xỉ (q−1)T. Khi đó số lần so vượt T(q+1)/2 với mọi q ≥ 4: chẳng hạn q = 4, T = 1 000 cho 2 994 > 2 500. Sinh viên đọc kết luận sẽ hiểu sai đây là cận trên tổng quát.

### 1.4. Tóm tắt chỗ chưa kể lại được

| Trang | Không rút ra được từ trang chiếu |
|---|---|
| lec12-s05-05 → lec12-s05-06 | Vì sao từ khóa dẫn tới danh sách (m ≪ n_r); "đảo" nghĩa là gì; ví dụ 3 tài liệu cho thấy bitmap còn gọn hơn |
| lec12-s05-10 | Ô "chỉ ở mới" chèn vào đâu khi định danh nhỏ hơn; nền xám nghĩa là gì; T(q+1)/2 so với mốc T và lối đi tiếp |
| lec12-s05-10 | Kết luận bỏ mất giả thiết các danh sách dài bằng nhau |

So với vòng trước, hai mục đã ra khỏi bảng: nghĩa của n_r và dòng bit đệm (lec12-s05-04/05), giả thiết I/O (lec12-s05-08).

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

### 2.1. Nhận định chung

Vòng này sửa đúng những chỗ mà chỉ cần **một dòng chữ** là đủ, và sửa tốt:
- Nghĩa của n_r (lec12-s05-04).
- Các bit đệm (lec12-s05-05).
- Giả thiết "đọc trọn" và lý do bỏ u (lec12-s05-08).

Ở cầu nối lec12-s05-05 → lec12-s05-06, cách sửa là **xóa** dòng gây mâu thuẫn chứ không **thêm** lời giải thích. Mâu thuẫn biến mất nhưng động cơ cũng biến mất theo. Lec12-s05-10, lec12-s05-03 và các sửa nhỏ gần như giữ nguyên.

### 2.2. Đối chiếu từng đề xuất

| Đề xuất lần trước | Trang | Mức thực hiện | Nhận xét |
|---|---|---|---|
| 3.1 Thanh dung lượng; ghi chú "ví dụ chạy tay" dưới n_r = 3; giải thích chữ "đảo" | s05-05/06 | **Một phần, theo hướng khác** | Bỏ chữ "hiếm" và dòng 64\|L(x)\| < n_r, nên hết mâu thuẫn. Không có câu nối, không có thanh dung lượng, không giải thích "đảo". Sinh viên mất lý do chuyển sang danh sách. |
| 3.2 Mốc T và câu dẫn sang 12.15 | s05-10 | Chưa làm | Kết luận giữ nguyên, nay còn thấy thêm là nó bỏ mất giả thiết dài bằng nhau. |
| 3.2 Ngoặc tách (i−1)T/q + T/q, "lượt 1 không so" | s05-10 | Chưa làm | — |
| 3.2 Nhãn cho 5 ≤ 10 ≤ 12 | s05-10 | Chưa làm | — |
| 3.2 Tách mã màu | s05-10 | Chưa làm | Nền xám vẫn không có chú thích và dùng không nhất quán (3:1 ở c₂). |
| 3.2 Câu hỏi về thứ tự chèn | s05-10 | Chưa làm | — |
| 3.3 Hình con trỏ thu nhỏ | s05-08 | Chưa làm | — |
| 3.3 Viết lại bất biến, nói vì sao cho kết quả đúng | s05-08 | **Một phần, tốt** | Thêm "u = L₁[i] < L₂[j]: u ∉ L₂", đúng mắt xích còn thiếu. Bất biến vẫn chưa bao trường hợp một danh sách hết. |
| 3.3 Giả thiết I/O đầy đủ | s05-08 | **Đã làm** | "(1) đọc trọn mỗi danh sách: 1 định vị". |
| 3.3 So sánh thời gian bitmap với danh sách | s05-08 | Chưa làm | — |
| 3.4 Hình một từ 32 ô | s05-05 | **Thay bằng chữ, đạt ý** | "j > 12: B̄[j] ∧ E[j] = 1 ∧ 0 = 0" cùng ngoặc "20" đủ để kể lại. Hình vẫn sẽ trực quan hơn. |
| 3.4 Ghi chú n_r là số vị trí | s04/05 | **Đã làm** | "E: n_r vị trí; xóa bản ghi 4 thì E[4] = 0, n_r giữ nguyên." Gọn, đúng chỗ. |
| 3.5 Nhãn "giảng viên, 2 khối", dòng 1 khối, "chưa tính đọc bitmap" | s05-03 | Chưa làm | — |
| 3.6 Câu chặn "OR là cộng" | s05-02 | Chưa làm | — |
| 3.6 Phát biểu (c) thành lời | s05-04 | Chưa làm | — |
| 3.6 Quy tắc 3 "một bên hết: dừng" | s05-07 | Chưa làm | — |
| 3.6 Câu hỏi tài liệu 4 | s05-09 | Chưa làm | — |

---

## 3. Những gì còn cần sửa, theo thứ tự ưu tiên

### 3.1. Lec12-s05-06: dựng lại cầu nối, lần này không mâu thuẫn (ưu tiên cao nhất)

Mâu thuẫn cũ đến từ chỗ đặt điều kiện 64|L(x)| < n_r sát ví dụ n_r = 3, chứ không phải từ bản thân điều kiện. Vì vậy cách sửa là đặt lại cầu nối, kèm một kho tài liệu có cỡ thật:

- **Câu mở đầu ở lec12-s05-06**, trước định nghĩa: "Truy vấn từ khóa: kho n_r = 10 000 tài liệu, mỗi từ chỉ có trong vài chục tài liệu, nên m ≪ 156 → lưu danh sách định danh thay cho bitmap (lec12-s05-05)."
- **Hình thanh dung lượng** ngay dưới câu đó, cùng tỉ lệ:
  - Thanh xám 10 000 bit, nhãn "B_data: 10 000 bit, dù data chỉ có ở 20 tài liệu".
  - Thanh xanh 20·64 = 1 280 bit, nhãn "L(data): 20 định danh".
  - Vạch đứt ở 9 984, nhãn "m = 156: hòa".
- **Nhãn nhỏ cạnh bảng 3 tài liệu:** "kho thu nhỏ để chạy tay". Như vậy không ai đọc ví dụ này như một so sánh dung lượng.
- **Chữ "đảo":** đặt một mũi tên "tài liệu → từ" trên đầu bảng, một mũi tên "từ → tài liệu" trên cột L(·). Đánh số 1, 2, 3 trên ba ô B_data, và nối hai ô 1 sang [1, 2] bằng hai mũi tên mảnh.

### 3.2. Lec12-s05-10: sửa kết luận, cho mốc so sánh, thống nhất màu

- **Sửa kết luận cho đúng phạm vi:**
  > "Danh sách dài bằng nhau: trộn lần lượt tốn tới T(q+1)/2 lần so, gấp khoảng (q+1)/2 lần mức T (mỗi phần tử xét một lần). Danh sách dài vào trước còn tệ hơn: mỗi lượt so lại gần T."
- **Câu dẫn:** "Nhìn đầu cả q danh sách cùng lúc thì có lấy mỗi mã ra đúng một lần được không? → Bài tập 12.15 (đống, mạch 7)". Câu này nối thẳng sang lec12-s07-09b, nơi O(Tq) → O(T log(q+1)) đã được viết sẵn.
- **Ví dụ số một dòng:** q = 10, mỗi danh sách 1 000 mã → T = 10 000, trộn lần lượt tới 55 000 lần so.
- **Màu:**
  - Bỏ nền xám ở 3:1 hàng c₂, giữ nét đứt với nghĩa "chép từ danh sách mới".
  - Nền xám ở c₃ chỉ hiện ở lượt bấm cuối, cùng dòng "k = 2: xuất 1, 2, 3".
  - Thêm vào khung quy tắc góc phải: "nền xám: c(u) ≥ k, xuất".
- **Công thức:** đặt ngoặc dưới iT/q, chia thành "(i−1)T/q đếm" và "T/q mới". Ghi "lượt 1 chỉ chép" dưới chân Σ. Nhãn dòng số: "5 thực tế ≤ 10 cộng cận từng lượt ≤ 12 cận gọn".
- **Câu hỏi về chèn:** "Trộn base trước (2:1, 3:1), rồi thêm data [1, 2]: ô 1:1 đặt ở đâu?" Câu này buộc sinh viên phát biểu đủ quy tắc "chỉ ở mới: chèn đúng thứ tự tăng".

### 3.3. Lec12-s05-08: thêm hình, hoàn thiện bất biến

- **Hình bên trái:** thu nhỏ khung 2 của lec12-s05-07. Hai ô "1" tô xám, nhãn "đã qua". i ở ô 2, j ở ô 3. Mũi tên từ ô 2 sang dòng "u = 2 < 3: 2 ∉ L(clean)". Ghi chú: "4 ô, mỗi lần so có ≥ 1 con trỏ qua một ô → ≤ 4 lần so". Ba dòng công thức bên phải lúc đó chỉ ghi lại điều đã thấy.
- **Bất biến:** viết thêm vế "khi một danh sách hết, mọi số còn lại của danh sách kia lớn hơn mọi số đã qua, nên không còn số chung".
- **Câu so sánh nối hai nửa mạch:** "AND hai bitmap 10 000 bit: 313 phép, dù khớp ít hay nhiều. Giao hai danh sách 20 mã: ≤ 40 lần so."

### 3.4. Lec12-s05-03: hoàn tất nhãn

- Dòng 1: "giảng viên, 2 khối: 8,2 > 4,4". Thêm "1 khối: 4,1 < 4,4" để thấy đọc theo bitmap chỉ thắng khi kết quả nằm gọn trong 1 khối.
- Dòng 3: thêm nhãn "11 khối".
- Một dòng nhỏ: "chưa tính thời gian đọc các bitmap".

### 3.5. Các sửa nhỏ

- **Lec12-s05-02:** "Finance OR lương = 80 000 có mấy bản ghi?" Đáp số là 3, không phải 2 + 2 = 4, vì cột 9 trùng. Câu này chặn hiểu nhầm "OR là cộng".
- **Lec12-s05-04:**
  - Phát biểu (c): "Sau khi xóa bản ghi 4, mấy người không thuộc Comp. Sci.?"
  - Ghi số kiểm 8 = 12 − 3 − 1.
  - Thêm câu "B_Physics[4] cũng về 0; AND, OR giữ số 0 đó, chỉ phép bù làm nó thành 1."
  - Trang tên "Thuật toán" nhưng thiếu Đầu vào/Đầu ra như các trang thuật toán khác.
- **Lec12-s05-05:** chú thích một dòng cho chữ "chưa nén", hoặc bỏ chữ này.
- **Lec12-s05-07:** thêm "3. Một bên hết: dừng" vào danh sách quy tắc.
- **Lec12-s05-09:** thêm câu tự kiểm tra: "Thêm tài liệu 4 chỉ chứa data: c(4) = ? Với k = 1 và k = 2, kết quả khác nhau thế nào?" Câu này không đụng tới ba danh sách dùng lại ở lec12-s07-08.

---

## 4. Kết luận

Vòng này giải quyết gọn ba chỗ "không rút ra được" ở nửa bitmap và phép giao:
- n_r là số vị trí (lec12-s05-04).
- Bit đệm cuối từ (lec12-s05-05).
- Giả thiết "đọc trọn" và lý do bỏ u (lec12-s05-08).

Nhờ đó công thức chi phí của bitmap và của phép giao nay kể lại được trọn vẹn.

Còn hai chỗ hổng chính:
1. **Cầu nối sang chỉ mục đảo** (lec12-s05-06) vẫn thiếu, nay vì đã bị xóa chứ không còn vì mâu thuẫn.
2. **Lec12-s05-10** chưa đổi. Kết luận còn phát biểu cận T(q+1)/2 rộng hơn giả thiết dài bằng nhau, chưa có mốc so sánh, mã màu nền xám không nhất quán.

Ý 1 và ý 2 của mục Kể lại còn chỗ "không rút ra được từ trang chiếu", nên hai tiêu chí đầu chưa thể đạt 9. Ý 3 tốt lên rõ nhưng còn lệch ở công thức cuối, nên "Liên kết ví dụ–toán" cũng chưa đạt 9. "Cân bằng trực giác–chứng minh" tăng nhờ mắt xích u ∉ L₂ và giả thiết I/O đã ghi ra.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
