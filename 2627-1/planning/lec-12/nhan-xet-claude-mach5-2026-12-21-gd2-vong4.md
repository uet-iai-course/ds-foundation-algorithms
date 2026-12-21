# Nhận xét của Claude CLI (thay Codex): mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 11 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-21-gd2-vong3.md`.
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
# Nhận xét bản sau chỉnh sửa: mạch 5 "Bitmap Index và chỉ mục đảo" (lec12-s05-00 → lec12-s05-10)

Tôi đã đọc 11 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Tôi không truy cập trang web. Khi nói "đã đổi" hay "giữ nguyên", tôi so với những gì bản nhận xét trước mô tả.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Có những câu hỏi gồm nhiều điều kiện trên các thuộc tính ít giá trị, như khoa hay mức lương. Cũng có những câu hỏi gồm nhiều từ khóa. Với chúng, em muốn biết những bản ghi nào khớp *trước khi* đọc bảng. Nếu chỉ cần đếm thì không phải đọc khối dữ liệu nào. Nếu cần lấy bản ghi thì chỉ đọc các khối chứa kết quả, miễn là số khối ấy đủ ít: với `takes`, đọc rời tối đa 10 khối vẫn nhanh hơn quét 400 khối.

Phần này đi theo thứ tự sau:
- Bitmap trên bảng giảng viên 12 bản ghi, với các phép AND, OR, NOT và bitmap tồn tại E.
- Chi phí tính theo từ máy, và điều kiện 64m < n_r để danh sách định danh gọn hơn bitmap.
- Chỉ mục đảo cho từ khóa hiếm, giao hai danh sách bằng hai con trỏ, và chi phí I/O của phép giao.
- Truy vấn "ít nhất k trong q từ khóa", giải bằng cách trộn lần lượt vào danh sách đếm. Cách này tốn tới T(q+1)/2 lần so vì phải so lại danh sách đếm ở mỗi lượt.

Chỗ em chưa nắm được ý đồ:
- **Vì sao từ khóa thường "hiếm"**, tức mỗi từ chỉ có trong rất ít tài liệu so với n_r, thì **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06). Tiêu đề lec12-s05-06 có chữ "hiếm" nhưng không nói vì sao. Ngay dưới dòng 64|L(x)| < n_r, ví dụ L(data) = [1, 2] với n_r = 3 lại cho 128 > 3. Điều kiện vừa viết ra bị chính ví dụ bên dưới vi phạm.
- **Cận T(q+1)/2 là nhiều hay ít, so với cái gì, và có cách nào tốt hơn** thì **không rút ra được từ trang chiếu** (lec12-s05-10). Câu kết luận nay đã nói nguyên nhân ("so lại danh sách đếm mỗi lượt"), nhưng chưa có mốc để so.

### 1.2. Các phương pháp và thuật toán

**A. Lập bitmap (lec12-s05-01, lec12-s05-02)**
- *Ý tưởng:* Mỗi giá trị của một thuộc tính có một hàng bit. Bit thứ j cho biết bản ghi j còn tồn tại và mang giá trị đó hay không.
- *Các bước:*
  1. Đánh số bản ghi từ 1 đến 12.
  2. Ghi 1 vào cột của những bản ghi có giá trị đó: Finance ở cột 2 và 9.
  3. Với "lương từ 80 000", em dò hàng "Lương (nghìn)" ở lec12-s05-02. Các giá trị 90, 95, 87, 80, 92, 80 nằm ở cột 2, 4, 6, 9, 11, 12, khớp với hàng bit.
- *Vì sao giải được vấn đề:* Kiểm một điều kiện trở thành đọc một bit. Mọi hàng dùng chung thứ tự cột nên ghép được với nhau.
- *Khác cách trước:* Băm (mạch 4) dẫn tới một thùng chứa bản ghi. Bitmap chỉ đánh dấu vị trí, nên kết hợp được nhiều điều kiện trước khi đọc bảng.
- *Lấn cấn:* Ở lec12-s05-01, hàng "lương = 80 000 (9, 12)" xuất hiện trước khi em thấy lương thật, nên phải tin trước rồi một trang sau mới kiểm được.

**B. AND, OR và quyết định đọc khối (lec12-s05-01 → lec12-s05-03)**
- *Các bước:*
  1. Finance AND lương = 80 000: chỉ cột 9 có cả hai bit bằng 1 (Singh).
  2. (a) Comp. Sci. OR Physics: giữ cột có ít nhất một bit 1, được 5 bản ghi.
  3. (b) (a) AND "lương từ 80 000": còn cột 4, 6, 11, tức 3 bản ghi.
  4. Muốn đếm thì đếm bit, không đọc bảng.
  5. Muốn lấy bản ghi thì hàng "khối" cho thấy cột 4, 6 nằm ở khối 2, cột 11 ở khối 4. Đọc rời 2 khối tốn 8,2 ms, chậm hơn quét 4 khối (4,4 ms).
  6. Với `takes`, câu "tối đa 10 khối rời thì nhanh hơn quét" nay đã viết thành lời: 41 < 44 < 45,1.
- *Vì sao giải được vấn đề:* Trước khi động tới bảng, em đã biết có bao nhiêu bản ghi khớp và chúng nằm ở khối nào, nên chọn được giữa đọc rời và quét.
- *Chỗ phải tự suy:*
  - Dòng 8,2 > 4,4 không có nhãn "bảng giảng viên", trong khi dòng ngay dưới có nhãn `takes`.
  - Với bảng 4 khối, nếu kết quả gói trong 1 khối thì đọc rời (4,1 ms) vẫn thắng quét (4,4 ms). Em tự tính ra, trang không nói.
  - Σ = 5 = 3 + 2 dễ khiến em tưởng OR là cộng hai hàng.

**C. NOT với bitmap tồn tại E (lec12-s05-04)**
- *Ý tưởng:* Đảo hàng bit, rồi AND với E để bỏ những vị trí không còn bản ghi.
- *Các bước:*
  1. Xóa bản ghi 4, nên E[4] = 0.
  2. Đảo hàng Comp. Sci. được 9 bit 1, trong đó có cột 4 của bản ghi đã xóa (cột được tô, ghi "đã xóa").
  3. AND với E còn 8 bit 1.
- *Khác AND, OR:* Theo định nghĩa ở lec12-s05-01 ("tồn tại"), mọi B_a đã có bit 0 ở bản ghi bị xóa. AND và OR giữ nguyên các số 0 ấy, chỉ phép đảo biến 0 thành 1. Em tự nối được ý này, trang không nói ra.
- *Chưa rõ:* Câu (c) không được phát biểu thành lời, nên em chỉ đọc được "(c) không Comp. Sci." ở nhãn hàng.

**D. Thực hiện theo từ máy (lec12-s05-04, lec12-s05-05)**
- *Ý tưởng:* Một phép trên một từ w bit xử lý cùng lúc w vị trí.
- *Các bước:* Cắt bitmap thành các từ 32 bit. AND/OR mỗi cặp từ tốn 1 phép. NOT tốn 2 phép mỗi từ: bù, rồi AND với từ tương ứng của E.
- *Chỗ chưa hiểu:* Dòng "B̄ ∧ E: bù(0⋯0) ∧ 0⋯0 = 0⋯0" có lẽ nói về 20 bit đệm cuối từ: bù thành 1 rồi bị 20 số 0 của E xóa. Nhưng trang không ghi chữ "đệm" và không cho biết 0⋯0 nào thuộc hàng nào. Nghĩa trọn vẹn **không rút ra được từ trang chiếu** (lec12-s05-05).

**E. Danh sách định danh hay bitmap (lec12-s05-05, cột phải)**
- *Ý tưởng:* Khi chưa nén và có m bản ghi khớp, m định danh 64 bit gọn hơn bitmap n_r bit nếu 64m < n_r.
- *Ví dụ:* Với n_r = 10 000, danh sách gọn hơn khi m ≤ 156. m = 10 thì gọn hơn, m = 1 000 thì không.
- *Chỗ thiếu:* Trường hợp thực tế nào có m nhỏ như vậy thì **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06).

**F. Chỉ mục đảo (lec12-s05-06)**
- *Ý tưởng:* Với mỗi từ, lưu danh sách tăng dần các tài liệu chứa từ đó.
- *Các bước:* Dò cột "Từ". Chữ "data" được đóng khung ở tài liệu 1 và 2, nên L(data) = [1, 2]. Làm tương tự cho clean và base.
- *Khác bitmap:* B_data = 1|1|0 ghi cả 3 vị trí, còn [1, 2] chỉ ghi những vị trí khớp.
- *Chỗ thiếu:*
  - Chữ "đảo" nghĩa là gì thì trang không nói. Bảng gốc đi từ tài liệu sang từ, chỉ mục đi ngược lại.
  - Ví dụ vi phạm điều kiện 64|L(x)| < n_r đặt ngay trên nó (xem 1.1).

**G. Giao hai danh sách bằng hai con trỏ (lec12-s05-07, lec12-s05-08)**
- *Ý tưởng:* Hai danh sách đều tăng, nên con trỏ chỉ đi tới, không lùi.
- *Các bước:*
  1. So 1 với 1: bằng nhau, xuất 1, tiến cả hai con trỏ.
  2. So 2 với 3: 2 nhỏ hơn, tiến i. Bỏ 2 là an toàn vì "bên kia đã tới 3".
  3. L(data) hết thì dừng.
  4. Kết quả [1] sau 2 lần so. Kiểm lại bằng bitmap: 110 AND 101 = 100.
- *Vì sao nhanh:* Mỗi lần so, ít nhất một con trỏ tiến, nên số lần so không vượt quá |L₁| + |L₂|.
- *Chỗ chưa trọn:*
  - Quy tắc dừng chỉ xuất hiện ở khung 3, không có trong danh sách quy tắc.
  - Bất biến "số đã qua nhỏ hơn hai số đang chỉ" không còn nghĩa ở khung 3, khi i đã ra ngoài danh sách.
  - Trang không nói vì sao bất biến này kéo theo kết quả đúng.

**H. Ít nhất k trong q từ khóa (lec12-s05-09)**
- *Ý tưởng:* Đếm xem u nằm trong bao nhiêu danh sách, gọi là c(u), và giữ u khi c(u) ≥ k. Với k = q đó là AND, với k = 1 đó là OR.
- *Ví dụ:* Hai ô "2" đóng khung cho c(2) = 2. Cả ba tài liệu có c = 2. Với k = 2 được {1, 2, 3}, với k = 3 được ∅.
- *Chưa trọn:* Mọi tài liệu cùng số đếm, nên em chưa thấy trường hợp nào ngưỡng k loại một tài liệu mà OR vẫn giữ.

**I. Trộn lần lượt vào danh sách đếm (lec12-s05-10)**
- *Ý tưởng:* Giữ danh sách cặp "định danh : số đếm", xếp tăng. Trộn từng danh sách mới vào theo ba quy tắc: bằng thì cộng 1; chỉ có ở cũ thì giữ; chỉ có ở mới thì ghi 1.
- *Các bước (em dựng lại được):*
  1. c₁, sau data: 1:1, 2:1.
  2. c₂, thêm clean [1, 3]:
     - 1 = 1 cho 1:2.
     - 2 < 3, nên 2 chỉ có ở cũ: giữ 2:1, vì "chưa đủ k".
     - Đếm cũ hết thì chép 3:1.
     - Tổng 2 lần so ≤ 4 (đếm 2 + mới 2). Ô nét đứt "tối đa 4 ô" là cỡ lớn nhất của danh sách đếm.
  3. c₃, thêm base [2, 3]:
     - 1:2 giữ nguyên, nhưng vẫn bị so (viền cam, "so lại mỗi lượt").
     - 2:2 và 3:2 in đậm vì vừa tăng.
     - Tổng 3 lần so ≤ 6.
  4. Với k = 2, xuất 1, 2, 3.
- *Vì sao đúng:* Nhãn c₁, c₂, c₃ cùng định nghĩa c_i(u) cho thấy hàng thứ i ghi đúng số danh sách (trong i danh sách đầu) chứa u. Hàng cuối là c(u).
- *Khác phép giao:* Phép giao bỏ ngay số chưa khớp. Ở đây số "chưa đủ k" vẫn được giữ vì các danh sách sau còn có thể nâng số đếm.
- *Vì sao tốn:* Mỗi lượt đi lại cả danh sách đếm, nên phần tử vào sớm (như 1) bị so ở mọi lượt. Ý này nay **đã thấy được** nhờ viền cam và nhãn "so lại mỗi lượt".
- *Chỗ thiếu:*
  - Nếu định danh mới *nhỏ hơn* định danh cũ đang xét thì ô mới đặt ở đâu? **Không rút ra được từ trang chiếu** (lec12-s05-10). Ví dụ không có trường hợp này.
  - Cận T(q+1)/2 tệ đến đâu so với mức "mỗi phần tử xét một lần" (T), và có lối đi nào khác, đều **không rút ra được từ trang chiếu** (lec12-s05-10).
  - Nền xám của ba ô hàng c₃ nghĩa là gì ("đạt k"? "đã xuất"?) thì trang không chú thích.

### 1.3. Các công thức chính

1. **B_a[j] = 1 ⇔ bản ghi j tồn tại và có A = a (lec12-s05-01).** A là thuộc tính, a là giá trị, j là số thứ tự bản ghi. B_Finance[9] = B_80 000[9] = 1 cùng chỉ vào Singh.
2. **2(4 + 0,1) = 8,2 > 4,4 = 4 + 4·0,1; 10(4 + 0,1) = 41 < 44; 11(4 + 0,1) = 45,1 > 44 (lec12-s05-03).**
   - Số xanh là thời gian định vị, số cam là thời gian truyền một khối, như ở mạch 1–2.
   - Vế "k(4 + 0,1)" là đọc rời k khối. Vế "4 + b·0,1" là quét liền b khối.
   - Ngưỡng 10 khối của `takes` nay có câu chữ đi kèm. Dòng đầu thiếu nhãn "bảng giảng viên, 2 khối". Trang chưa nói rằng chi phí đọc chính các bitmap chưa được tính.
3. **⌈n_r/w⌉ và 2⌈n_r/w⌉ (lec12-s05-05).** Đây là số từ máy cần xử lý, làm tròn lên vì từ cuối chưa đầy: 10 000 = 312·32 + 16 nên cần 313 từ. NOT tốn 2 phép mỗi từ, tổng 626.
   - Sau khi xóa bản ghi 4, trang vẫn dùng n_r = 12. Vậy n_r là số *vị trí* hay số bản ghi còn tồn tại? **Không rút ra được từ trang chiếu** (lec12-s05-04, lec12-s05-05). Ở mạch 1, n_r là "số bản ghi".
4. **E = 1110 1111 1111 0⋯0 (20 số 0) và bù(0⋯0) ∧ 0⋯0 = 0⋯0 (lec12-s05-05).** 12 bit dữ liệu cộng 20 bit đệm thành một từ. Dòng thứ hai chỉ đọc được nếu đoán ra phần đệm (mục D).
5. **64m < n_r (lec12-s05-05); 64|L(x)| < n_r (lec12-s05-06).** 64m là số bit của danh sách, n_r là số bit của bitmap. Với n_r = 10 000, ngưỡng là m = 156 (9 984 < 10 000 < 10 048). Ở lec12-s05-06, ví dụ n_r = 3 không thỏa điều kiện này.
6. **110 AND 101 = 100 ↔ [1, 2] ∩ [1, 3] = [1] (lec12-s05-07).** Cùng một kết quả, viết theo hai cách biểu diễn.
7. **Số lần so ≤ |L₁| + |L₂|; 2 ≤ 2 + 2 (lec12-s05-08).** Mỗi lần so có ít nhất một con trỏ tiến một ô, mà chỉ có |L₁| + |L₂| ô.
8. **≤ 2t_S + (b₁ + b₂)t_T (lec12-s05-08).** (1) mỗi danh sách nằm liền nên tốn 1 lần định vị. (2) truyền b₁ + b₂ khối. Với b₁ = b₂ = 1 được 8,2 ms.
   - Khi danh sách dài nhiều khối, phép trộn đọc xen kẽ hai vùng đĩa. Vì sao vẫn chỉ 2 lần định vị (phải đọc trọn mỗi danh sách vào bộ nhớ) thì **không rút ra được từ trang chiếu** (lec12-s05-08).
9. **c(u) = |{i : u ∈ L(x_i)}| ≥ k, 1 ≤ k ≤ q (lec12-s05-09).** Tập trong ngoặc là chỉ số các danh sách chứa u, |·| đếm số phần tử. So với ngưỡng k để giữ hay bỏ u.
10. **T, c_i(u), c_q(u) = c(u) (lec12-s05-10).** T là tổng độ dài các danh sách. c_i(u) là số đếm của u sau i lượt, ứng với hàng c_i của hình.
11. **|L(x_i)| = T/q: Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q ≤ T(q+1)/2 (lec12-s05-10).**
    - Em tự tách được iT/q = (i − 1)T/q (danh sách đếm tối đa) + T/q (danh sách mới), nhờ hai nhãn "đếm 2 + mới 2" và "đếm 4 + mới 2". Trên công thức không có phép tách này.
    - Tổng bắt đầu từ i = 2 vì lượt 1 không so. Trang không ghi điều này.
    - Dòng "2 + 3 = 5 ≤ 4 + 6 = 10 ≤ 12" lần lượt là số lần so thực tế, tổng các cận từng lượt, và cận gọn. Em gán được nghĩa nhờ hình, nhưng dòng số không có nhãn.

### 1.4. Tóm tắt chỗ chưa kể lại được

| Trang | Không rút ra được từ trang chiếu |
|---|---|
| lec12-s05-05 → lec12-s05-06 | Vì sao từ khóa thường hiếm (m ≪ n_r); ví dụ ba tài liệu vi phạm 64\|L(x)\| < n_r đặt ngay trên nó |
| lec12-s05-04, lec12-s05-05 | n_r là số vị trí hay số bản ghi còn tồn tại; nghĩa của dòng bù(0⋯0) ∧ 0⋯0 |
| lec12-s05-08 | Giả thiết "đọc trọn mỗi danh sách" để chỉ cần 2 lần định vị; bất biến → kết quả đúng |
| lec12-s05-10 | Vị trí của ô "chỉ ở mới" khi định danh mới nhỏ hơn; T(q+1)/2 tệ đến đâu so với T, và lối đi tiếp |

Danh sách này gần như giống vòng trước. Chỉ có ý "vì sao trộn lần lượt tốn" ở lec12-s05-10 đã chuyển từ "không rút ra được" sang "rút ra được".

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

### 2.1. Nhận định chung

Vòng này sửa ít và chọn đúng chỗ:
- Lec12-s05-03 nay nói ngưỡng `takes` thành lời.
- Lec12-s05-10 có viền cam và nhãn "so lại mỗi lượt", câu kết luận nêu được nguyên nhân của chi phí.
- Nhãn (1) ở lec12-s05-08 đổi thành "mỗi danh sách liền: 1 định vị".

Ba chỗ hổng lớn vẫn còn nguyên: cầu nối bitmap → chỉ mục đảo, hình con trỏ ở lec12-s05-08, và hình một từ máy ở lec12-s05-05.

### 2.2. Đối chiếu từng đề xuất

| Đề xuất lần trước | Trang | Mức thực hiện | Nhận xét |
|---|---|---|---|
| 3.1 Kết luận nêu nhược điểm, tô ô của tài liệu 1 qua các lượt, câu hỏi dẫn sang 12.15 | s05-10 | **Một phần, tốt** | Viền cam ở 1:2 hàng c₂, c₃ và nhãn "so lại mỗi lượt" đúng ý, dễ thấy. Kết luận nêu cơ chế nhưng không có mốc so sánh (T phần tử) và không có câu hỏi dẫn sang 12.15. |
| 3.1 Ngoặc dưới tách (i − 1)T/q + T/q, ghi "lượt 1 không so" | s05-10 | Chưa làm | Sinh viên vẫn phải tự tách. |
| 3.1 Nhãn cho 5 ≤ 10 ≤ 12 | s05-10 | Chưa làm | — |
| 3.1 Tách nền "đạt ngưỡng" sang lượt bấm riêng | s05-10 | Chưa làm | Nền xám ba ô hàng c₃ vẫn không có chú thích. Ô 1:2 nay vừa nền xám vừa viền cam, nên hai mã màu chồng lên nhau. |
| 3.1 Câu hỏi về thứ tự chèn ô mới | s05-10 | Chưa làm | — |
| 3.2 Thanh so sánh dung lượng, ghi chú ví dụ đồ chơi, giải thích chữ "đảo", nối (b) ↔ [4, 6, 11] | s05-05/06 | **Chưa làm** | Trang có tiêu đề "từ khóa hiếm" và dòng 64\|L(x)\| < n_r. Đúng hướng, nhưng điều kiện đặt sát ví dụ n_r = 3 làm chỗ vi phạm lộ rõ hơn. |
| 3.3 Ngưỡng `takes` thành lời | s05-03 | **Đã làm** | "takes: tối đa 10 khối rời thì nhanh hơn quét." |
| 3.3 Dòng "1 khối: 4,1 < 4,4", "chưa tính đọc bitmap", đọc liền khối 2–4 | s05-03 | Chưa làm | Dòng 8,2 > 4,4 vẫn không có nhãn "giảng viên". |
| 3.4 Hình con trỏ thu nhỏ, viết lại bất biến, giả thiết I/O đầy đủ, so sánh thời gian bitmap với danh sách | s05-08 | **Rất ít** | Chỉ sửa nhãn (1). Bất biến, hình và câu so sánh không đổi. |
| 3.5 Hình một từ máy 32 ô, ghi chú n_r | s05-05 | Chưa làm | — |
| 3.6 Ghi đủ ba câu hỏi, câu chặn hiểu nhầm "OR là cộng" | s05-02 | Chưa làm | — |
| 3.6 Phát biểu (c), câu về B_Physics[4] | s05-04 | Chưa làm | — |
| 3.6 Thêm quy tắc "một bên hết: dừng", đổi câu dẫn thành câu hỏi | s05-07 | Chưa làm | Khung 3 có chữ "một bên hết: dừng", nhưng danh sách quy tắc vẫn chỉ có 2 dòng. |
| 3.6 Câu hỏi tài liệu 4 chỉ chứa data | s05-09 | Chưa làm | — |

---

## 3. Những gì còn cần sửa, theo thứ tự ưu tiên

### 3.1. Lec12-s05-05 → lec12-s05-06: cầu nối và ví dụ tự mâu thuẫn (ưu tiên cao nhất)

Đây là chỗ hổng của ý đồ. Sau khi dòng 64|L(x)| < n_r được đặt lên lec12-s05-06, chỗ này còn dễ bị sinh viên bắt lỗi hơn trước.

- **Hình thanh dung lượng** đặt ở cuối lec12-s05-05 hoặc đầu lec12-s05-06, cùng tỉ lệ, n_r = 10 000:
  - Thanh xám dài 10 000 bit, nhãn "bitmap của một từ, bất kể từ ấy có trong bao nhiêu tài liệu".
  - Thanh xanh 20·64 = 1 280 bit, nhãn "từ hiếm: 20 tài liệu".
  - Thanh cam 64 000 bit, vượt mép, nhãn "từ phổ biến: 1 000 tài liệu".
  - Vạch đứng tại 156·64 = 9 984, nhãn "m = 156".
  - Chú thích: "Một kho văn bản có hàng chục nghìn từ; mỗi tài liệu chỉ chứa vài trăm từ, nên phần lớn các từ hiếm và bitmap của chúng gần như toàn số 0."
- **Ghi chú ngay dưới ví dụ ở lec12-s05-06:** "n_r = 3 chỉ để chạy tay: ở đây 64·2 > 3, bitmap còn gọn hơn. Với n_r = 10 000 và 'data' có trong 20 tài liệu: 1 280 < 10 000." Không có câu này thì điều kiện và ví dụ đứng cạnh nhau mà trái nhau.
- **Chữ "đảo":** vẽ hai mũi tên trên bảng, "Tài liệu → Từ" (bảng gốc) và "Từ → Tài liệu" (chỉ mục). Đánh số 1, 2, 3 trên ba ô B_data để thấy hai ô 1 chính là [1, 2].

### 3.2. Lec12-s05-10: cho cận một mốc so sánh và một lối đi tiếp

Thuật toán đã chạy tay được, và nguyên nhân của chi phí đã hiện trên hình. Còn thiếu câu trả lời cho câu hỏi "vậy thì tệ đến đâu?".

- **Thay câu kết luận** bằng hai câu và một ví dụ số:
  > Mỗi phần tử chỉ cần xét một lần là T lần, nhưng trộn lần lượt tốn tới T(q+1)/2, tức gấp khoảng (q+1)/2 lần. Với q = 10 danh sách mỗi danh sách 1 000 mã: T = 10 000, trộn lần lượt tốn tới 55 000 lần so.
  >
  > **Câu hỏi:** nếu nhìn đầu cả q danh sách cùng lúc, có thể lấy mỗi mã ra đúng một lần không? (→ Bài tập 12.15)
- **Đếm số lần so của ô 1 ngay trên hình:** cạnh viền cam ghi "1 bị so ở lượt 2 và lượt 3: q − 1 = 2 lần". Câu này nối viền cam với hệ số (q+1)/2.
- **Ngoặc dưới cho số hạng tổng:** viết iT/q = (i − 1)T/q + T/q, ghi "(đếm tối đa)" và "(mới)" dưới hai phần. Hai số 4 và 6 trên hình lúc đó là đúng i = 2 và i = 3. Ghi dưới chân Σ: "lượt 1 chỉ chép, không so".
- **Nhãn cho dòng số:** "5 (thực tế) ≤ 10 (cộng các cận từng lượt) ≤ 12 (cận gọn)".
- **Tách mã màu:** cam là "bị so lại", in đậm là "vừa tăng". Nền xám "đạt k" chỉ hiện ở lượt bấm cuối, cùng lúc với dòng "k = 2: xuất 1, 2, 3", và có chú thích trong khung quy tắc góc phải.
- **Câu hỏi về thứ tự:** "Nếu trộn base trước, danh sách đếm là 2:1, 3:1. Thêm data [1, 2] thì 1:1 đặt ở đâu?" Câu hỏi này buộc sinh viên phát biểu đủ quy tắc "chỉ ở mới: chèn theo thứ tự tăng".

### 3.3. Lec12-s05-08: dựng cận từ hình và nêu đủ giả thiết I/O

Trang này gần như không đổi qua ba vòng.

- **Hình bên trái:** bản thu nhỏ khung 2 của lec12-s05-07, gồm hai hàng ô. Hai ô "1" tô xám, nhãn "đã qua". Con trỏ i ở ô 2, j ở ô 3. Ghi chú: "4 ô; mỗi lần so, ít nhất một con trỏ qua một ô, nên tối đa 4 lần so". Công thức ≤ |L₁| + |L₂| lúc đó chỉ là ghi lại điều vừa thấy.
- **Viết lại bất biến** để còn đúng khi một danh sách đã hết, và nói vì sao nó cho kết quả đúng: "Mọi số chung trong phần đã qua đều đã được xuất; số nào bị bỏ thì nhỏ hơn mọi số còn lại của danh sách kia, nên không thể là số chung."
- **Giả thiết đầy đủ cho (1):** "mỗi danh sách nằm liền và được đọc trọn vào bộ nhớ trước khi trộn". Nếu không, phép trộn đọc xen kẽ hai vùng đĩa và phải định vị lại.
- **Câu so sánh nối hai nửa mạch:** "AND bitmap: ⌈n_r/w⌉ = 313 phép với n_r = 10 000, dù khớp ít hay nhiều. Giao hai danh sách 20 mã: ≤ 40 lần so." Đây là lý do về thời gian, bổ sung cho lý do về dung lượng ở 3.1.

### 3.4. Lec12-s05-05: cho thấy một từ máy

- Phía trên khối công thức bên trái, vẽ ba hàng 32 ô:
  - Hàng 1, Comp. Sci.: 12 ô đầu là bit dữ liệu, 20 ô sau tô xám, nhãn "đệm".
  - Hàng 2, bù: 20 ô đệm thành 1, đánh ✗.
  - Hàng 3, E: ô 4 bằng 0, 20 ô đệm bằng 0.
  - Ngoặc bao 32 ô, ghi "1 từ = 1 phép". Chú thích: "AND với E xóa cả bit 4 (đã xóa) lẫn 20 bit đệm."
- Hình này thay cho dòng ký hiệu bù(0⋯0) ∧ 0⋯0, hoặc ít nhất gắn nhãn "20 bit đệm" vào dòng đó.
- Ghi rõ: "n_r = 12 là số vị trí trong bitmap, kể cả vị trí đã xóa."

### 3.5. Lec12-s05-03: hoàn tất phần chữ

- Gắn nhãn cho dòng đầu: "giảng viên, 2 khối: 8,2 > 4,4". Thêm "1 khối: 4,1 < 4,4" để thấy với bảng nhỏ, đọc theo bitmap chỉ thắng khi kết quả nằm trong đúng 1 khối.
- Gắn nhãn "takes, 11 khối" cho dòng thứ ba.
- Thêm một dòng nhỏ: "chưa tính thời gian đọc các bitmap".

### 3.6. Các sửa nhỏ

- **Lec12-s05-02:** thêm câu chặn hiểu nhầm "OR là cộng": "Finance OR lương = 80 000 có mấy bản ghi?" Đáp số là 3, không phải 4, vì cột 9 trùng.
- **Lec12-s05-04:** phát biểu (c) thành lời: "Sau khi xóa bản ghi 4, có bao nhiêu người không thuộc Comp. Sci.?" Thêm câu: "B_Physics[4] cũng về 0; AND và OR giữ số 0 đó, chỉ phép bù làm nó thành 1."
- **Lec12-s05-07:** thêm quy tắc "3. Một bên hết: dừng" vào danh sách. Đổi câu dẫn thành câu hỏi: "Tài liệu nào chứa cả data và clean?".
- **Lec12-s05-09:** thêm câu tự kiểm tra: "Thêm tài liệu 4 chỉ chứa data: c(4) = ? Với k = 1 và k = 2, kết quả khác nhau thế nào?" Câu này không đụng tới ba danh sách dùng chung với lec12-s07-08.

---

## 4. Kết luận

Vòng này có hai cải tiến thật:
- Ngưỡng 10 khối của `takes` được nói thành lời (lec12-s05-03).
- Lec12-s05-10 cho thấy trực tiếp nguồn gốc của chi phí: viền cam ở ô 1 và nhãn "so lại mỗi lượt". Nhờ đó sinh viên hiểu vì sao trộn lần lượt tốn, không chỉ biết là nó tốn.

Ba chỗ hổng chính vẫn còn:
1. Cầu nối bitmap → chỉ mục đảo (lec12-s05-05 → lec12-s05-06) chưa nói vì sao từ khóa hiếm. Ví dụ ba tài liệu nay vi phạm điều kiện đặt ngay trên nó.
2. Lec12-s05-08 vẫn chỉ có công thức, không có hình con trỏ, giả thiết I/O chưa đủ.
3. Cận T(q+1)/2 ở lec12-s05-10 chưa có mốc so sánh và chưa dẫn sang Bài tập 12.15.

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu" ở ý 1 (lec12-s05-05 → lec12-s05-06), ý 2 (lec12-s05-10) và ý 3 (n_r; giả thiết I/O ở lec12-s05-08). Vì vậy ba tiêu chí có điều kiện chưa thể đạt 9. Các sửa của vòng này là đúng nhưng nhỏ, nên tôi giữ nguyên điểm.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
