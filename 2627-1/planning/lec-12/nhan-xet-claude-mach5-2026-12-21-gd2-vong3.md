# Nhận xét của Claude CLI (thay Codex): mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 11 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-21-gd2-vong2.md`.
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

Tôi đã đọc 11 ảnh trang trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Tôi không truy cập trang web. Khi nói một trang "đã đổi" hay "giữ nguyên", tôi so với những gì bản nhận xét trước mô tả.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Có những câu hỏi gồm nhiều điều kiện trên các thuộc tính ít giá trị (khoa, mức lương), hoặc gồm nhiều từ khóa. Với những câu hỏi đó, em muốn biết bản ghi nào khớp trước khi đọc bảng. Nếu chỉ cần đếm thì không phải đọc khối nào. Nếu cần lấy bản ghi thì chỉ đọc các khối chứa kết quả, và chỉ khi số khối đó đủ ít: với `takes`, tối đa 10 khối đọc rời thì vẫn nhanh hơn quét 400 khối.

Phần này đi theo thứ tự sau:
- Bitmap trên bảng giảng viên 12 bản ghi: các phép AND, OR, NOT kèm bitmap tồn tại, và chi phí tính theo từ máy.
- Điều kiện dung lượng 64m < n_r, dẫn sang chỉ mục đảo trên ba tài liệu.
- Phép giao hai danh sách bằng hai con trỏ và chi phí I/O của phép này.
- Cuối cùng là truy vấn "ít nhất k trong q từ khóa", giải bằng cách trộn lần lượt vào danh sách đếm.

Chỗ em chưa nắm được ý đồ:
- Câu hỏi "vì sao với từ khóa thì nên chuyển từ bitmap sang danh sách" (mỗi từ chỉ có trong rất ít tài liệu, nên m rất nhỏ so với n_r) **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06). Ví dụ ba tài liệu còn đi ngược điều kiện vừa học. L(data) có m = 2, mà 64 · 2 = 128 > 3 = n_r, nên ở ví dụ này bitmap lại gọn hơn.
- Mạch kết thúc bằng cận T(q+1)/2. Cận ấy tốt hay xấu, và có cách nào làm tốt hơn, đều **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.2. Các phương pháp và thuật toán

**A. Lập bitmap (lec12-s05-01, lec12-s05-02)**
- *Ý tưởng:* Mỗi giá trị của một thuộc tính có một hàng bit. Bit thứ j cho biết bản ghi j có còn tồn tại và có mang giá trị đó hay không.
- *Các bước:*
  - Đánh số bản ghi từ 1 đến 12.
  - Với giá trị Finance, ghi 1 ở cột 2 và 9, các cột còn lại ghi 0.
  - Với "lương từ 80 000", em dò hàng Lương (nghìn) mới thêm vào: 90, 95, 87, 80, 92, 80 nằm ở các cột 2, 4, 6, 9, 11, 12. Kết quả khớp đúng với hàng bit.
- *Vì sao giải được vấn đề:* Kiểm một điều kiện trở thành đọc một bit. Các hàng dùng chung thứ tự cột nên ghép được với nhau.
- *Khác cách trước:* Băm ở mạch 4 đưa em tới một thùng chứa bản ghi của một khoa. Bitmap chỉ đánh dấu vị trí, nên ghép được nhiều điều kiện cùng lúc.
- *Chỗ còn lấn cấn:*
  - Ở lec12-s05-01, hàng "lương = 80 000 (9, 12)" xuất hiện trước khi em thấy lương thật, nên em phải tin một trang rồi mới kiểm được.
  - Tên "Singh" cho bản ghi 9 chỉ là một nhãn. Trong cả bài chưa có chỗ nào cho em ghép tên với số thứ tự bản ghi.

**B. AND, OR và quyết định đọc khối (lec12-s05-01 → lec12-s05-03)**
- *Các bước:*
  - Finance AND lương = 80 000: chỉ cột 9 có cả hai bit bằng 1.
  - (a) Comp. Sci. OR Physics: giữ những cột có ít nhất một bit 1, được 5 bản ghi.
  - (b) Lấy (a) AND "lương từ 80 000": còn cột 4, 6 và 11, tức 3 bản ghi.
  - Nếu chỉ cần đếm thì không đọc bảng. Nếu cần lấy bản ghi thì hàng "khối" cho thấy cột 4 và 6 nằm ở khối 2, còn cột 11 nằm ở khối 4. Đọc rời 2 khối tốn 8,2 ms, chậm hơn quét liền 4 khối (4,4 ms).
  - Với `takes`, đọc rời 10 khối tốn 41 ms, vẫn nhanh hơn quét (44 ms). Đọc rời 11 khối tốn 45,1 ms thì thua.
- *Vì sao giải được vấn đề:* Trước khi động tới bảng, em đã biết có bao nhiêu bản ghi khớp và chúng nằm ở khối nào, nên chọn được giữa đọc rời và quét.
- *Chỗ em phải tự suy:*
  - Trang không ghi ngưỡng thành lời. Em tự đọc ra rằng "ít khối" của `takes` nghĩa là tối đa 10 khối.
  - Với bảng giảng viên, em tự tính được rằng đọc rời 1 khối (4,1 ms) vẫn thắng quét (4,4 ms). Trang không nói điều này.
- *Chỗ dễ hiểu nhầm:* Σ = 5 = 3 + 2, nên em dễ tưởng OR là cộng hai hàng. Hai giá trị của cùng một thuộc tính (khoa) thì không bao giờ trùng cột, và trang chưa có phép OR nào giữa hai thuộc tính khác nhau.

**C. NOT với bitmap tồn tại E (lec12-s05-04)**
- *Ý tưởng:* Đảo hàng bit, rồi AND với E để bỏ những vị trí không còn bản ghi.
- *Các bước:* Xóa bản ghi 4, nên E[4] = 0. Đảo hàng Comp. Sci. được 9 bit 1, trong đó có cột 4 dù bản ghi 4 đã bị xóa. AND với E còn 8 bit 1. Cột 4 được tô làm nổi chỗ sai.
- *Khác AND và OR:* Định nghĩa ở lec12-s05-01 có chữ "tồn tại", nên mọi B_a đã có bit 0 ở bản ghi bị xóa. AND và OR của những số 0 vẫn ra 0. Chỉ phép đảo biến 0 thành 1, vì thế chỉ NOT cần E. Em tự nối được ý này, nhưng trang không nói ra.
- *Chỗ chưa rõ:*
  - Câu (c) không được phát biểu thành lời.
  - Xóa bản ghi 4 thì có phải sửa cả B_Physics[4] không? Trang chưa nói.

**D. Thực hiện theo từ máy (lec12-s05-04, lec12-s05-05)**
- *Ý tưởng:* Một phép trên một từ w bit xử lý cùng lúc w vị trí.
- *Các bước:* Cắt bitmap thành các từ 32 bit. AND hoặc OR từng cặp từ, mỗi cặp một phép. NOT cần hai phép cho mỗi từ: bù, rồi AND với từ tương ứng của E.
- *Chỗ mới:* Dòng "bù của 0⋯0, AND 0⋯0, bằng 0⋯0" đặt dưới E. Em đoán: 20 bit đệm cuối từ bị bù thành 1, rồi 20 số 0 của E xóa chúng đi. Nhưng dòng này không có nhãn "đệm" và không cho biết dãy 0⋯0 được bù là của hàng nào. Nghĩa trọn vẹn của dòng này **không rút ra được từ trang chiếu** (lec12-s05-05). Bảng ở lec12-s05-04 chỉ có 12 cột, không có ô đệm nào.

**E. Danh sách định danh hay bitmap (lec12-s05-05, cột phải)**
- *Ý tưởng:* Khi chưa nén và có m bản ghi khớp, danh sách gồm m định danh 64 bit gọn hơn bitmap n_r bit khi 64m < n_r.
- *Ví dụ:* Với n_r = 10 000, danh sách gọn hơn khi m không quá 156. m = 10 thì gọn hơn, m = 1 000 thì không.
- *Chỗ thiếu:* Trường hợp nào thực tế có m nhỏ như vậy thì **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06).

**F. Chỉ mục đảo (lec12-s05-06)**
- *Ý tưởng:* Với mỗi từ, lưu danh sách tăng dần số hiệu các tài liệu chứa từ đó.
- *Các bước:* Dò cột "Từ", thấy "data" (đóng khung) ở tài liệu 1 và 2, nên L(data) = [1, 2]. Làm tương tự cho clean và base.
- *Khác bitmap:* B_data = 1|1|0 ghi cả ba vị trí, còn [1, 2] chỉ ghi những vị trí khớp.
- *Chỗ thiếu:* Chữ "đảo" nghĩa là gì (bảng gốc đi từ tài liệu sang từ, chỉ mục đi từ từ sang tài liệu) thì trang không giải thích. Ba ô của B_data cũng chưa đánh số 1, 2, 3.

**G. Giao hai danh sách bằng hai con trỏ (lec12-s05-07, lec12-s05-08)**
- *Ý tưởng:* Hai danh sách đều tăng, nên hai con trỏ chỉ đi tới, không bao giờ lùi.
- *Các bước:*
  1. So 1 với 1: bằng nhau, xuất 1, tiến cả hai con trỏ.
  2. So 2 với 3: 2 nhỏ hơn, tiến i. Bỏ số 2 là an toàn vì danh sách kia đã tới 3.
  3. L(data) hết thì dừng.
  - Kết quả [1], sau 2 lần so. Kiểm lại bằng bitmap: 110 AND 101 = 100.
- *Vì sao nhanh:* Mỗi lần so, ít nhất một con trỏ tiến một ô. Có tất cả |L₁| + |L₂| ô, nên số lần so không vượt quá tổng đó.
- *Khác bitmap:* Phép AND trên bitmap tốn phép theo số vị trí n_r. Phép giao tốn lần so theo độ dài danh sách. Trang không đặt hai cách này cạnh nhau.
- *Chỗ chưa trọn:*
  - Quy tắc dừng không có trong danh sách quy tắc, chỉ xuất hiện ở khung 3.
  - Ví dụ không có lần nào chỉ tiến j.

**H. Ít nhất k trong q từ khóa (lec12-s05-09)**
- *Ý tưởng:* Đếm xem tài liệu u nằm trong bao nhiêu danh sách, gọi số đó là c(u), rồi giữ u khi c(u) ≥ k.
- *Ví dụ:* Hai ô số 2 đóng khung cho thấy tài liệu 2 có trong L(data) và L(base), nên c(2) = 2. Cả ba tài liệu đều có c = 2. Với k = 2 được {1, 2, 3}. Với k = 3 (tức AND) được tập rỗng.
- *Chỗ chưa trọn:* Mọi tài liệu có cùng số đếm, nên k = 1 và k = 2 cho cùng kết quả. Em chưa thấy trường hợp ngưỡng k loại một tài liệu mà phép OR vẫn giữ.

**I. Trộn lần lượt vào danh sách đếm (lec12-s05-10)**
- *Ý tưởng:* Giữ một danh sách các cặp "định danh : số đếm", tăng theo định danh. Trộn từng danh sách mới vào theo ba quy tắc: bằng thì cộng 1, chỉ có ở danh sách cũ thì giữ, chỉ có ở danh sách mới thì ghi 1.
- *Các bước (em tự dựng lại được trọn vẹn):*
  1. Hàng c₁, sau data: 1:1, 2:1.
  2. Hàng c₂, thêm clean [1, 3]:
     - 1 bằng 1, được 1:2.
     - 2 nhỏ hơn 3, nên 2 chỉ có ở danh sách cũ: giữ 2:1. Nhãn "chưa đủ k: giữ" cho em biết vì sao không bỏ như phép giao.
     - Danh sách đếm cũ đã hết, chép 3:1.
     - Tổng 2 lần so, không quá 4 (đếm 2 + mới 2).
  3. Hàng c₃, thêm base [2, 3]: 1:2 giữ nguyên, 2:2 và 3:2 (in đậm vì vừa tăng). Tổng 3 lần so, không quá 6 (đếm 4 + mới 2, trong đó số 4 ứng với ô nét đứt "tối đa 4 ô").
  4. Với k = 2, xuất 1, 2, 3.
- *Vì sao đúng:* Nhãn c₁, c₂, c₃ bên trái cùng định nghĩa c_i(u) cho em thấy hàng thứ i ghi đúng c_i(u), và hàng cuối chính là c(u).
- *Khác phép giao:* Phép giao bỏ ngay số chưa khớp. Ở đây tài liệu 2 đang thiếu vẫn được giữ, vì còn những danh sách sau có thể nâng số đếm của nó.
- *Chỗ thiếu:*
  - Khi định danh mới *nhỏ hơn* định danh cũ đang xét thì ô mới đặt ở đâu? **Không rút ra được từ trang chiếu** (lec12-s05-10). Ví dụ không có trường hợp này.
  - Vì sao trộn *lần lượt* mà không xét cả q danh sách cùng lúc, và cận T(q+1)/2 là ưu điểm hay nhược điểm, **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.3. Các công thức chính

1. **B_a[j] = 1 khi và chỉ khi bản ghi j tồn tại và có A = a (lec12-s05-01).**
   - A là thuộc tính, a là giá trị, j là số thứ tự bản ghi.
   - B_Finance[9] = 1 và B_80 000[9] = 1 cùng chỉ vào Singh.

2. **2(4 + 0,1) = 8,2 > 4,4 = 4 + 4 · 0,1; 10(4 + 0,1) = 41 < 44; 11(4 + 0,1) = 45,1 > 44 (lec12-s05-03).**
   - Số xanh là thời gian định vị, số cam là thời gian truyền một khối, đúng màu và đơn giá của mạch 1 và mạch 2.
   - Vế trái là đọc rời k khối, mỗi khối một lần định vị và một lần truyền. Vế phải là quét liền cả bảng.
   - Ngưỡng của `takes` là 10 khối. Em tự rút ra, trang không ghi thành lời. Trang cũng không nói rằng chi phí đọc chính các bitmap chưa được tính.

3. **⌈n_r/w⌉ và 2⌈n_r/w⌉ (lec12-s05-05).**
   - Đây là số từ máy cần xử lý, làm tròn lên vì từ cuối chưa đầy: 10 000 = 312 · 32 + 16, nên cần 313 từ.
   - NOT tốn hai phép cho mỗi từ, nên tổng là 626.
   - Chỗ thiếu: sau khi xóa bản ghi 4, trang vẫn dùng n_r = 12. Vậy n_r là số vị trí trong bitmap hay số bản ghi còn tồn tại? **Không rút ra được từ trang chiếu** (lec12-s05-04, lec12-s05-05). Ở mạch 1, n_r được định nghĩa là "số bản ghi".

4. **E = 1110 1111 1111 0⋯0 (20 số 0), và bù(0⋯0) ∧ 0⋯0 = 0⋯0 (lec12-s05-05).** 12 bit dữ liệu cộng 20 bit đệm là đủ một từ 32 bit. Dòng thứ hai chỉ đọc được nếu đoán ra phần nào là bit đệm (xem mục D).

5. **64m < n_r (lec12-s05-05).**
   - 64m là số bit của danh sách m định danh, n_r là số bit của bitmap.
   - Với n_r = 10 000: m = 156 cho 9 984 bit, còn gọn hơn; m = 157 cho 10 048 bit thì không.

6. **110 AND 101 = 100 và [1, 2] ∩ [1, 3] = [1] (lec12-s05-07).** Cùng một kết quả, viết theo hai cách biểu diễn.

7. **Số lần so ≤ |L₁| + |L₂|, ví dụ 2 ≤ 2 + 2 (lec12-s05-08).**
   - Mỗi lần so, ít nhất một con trỏ tiến một ô. Em ghép lý do này với hình ở lec12-s05-07 được.
   - Câu bất biến "số đã qua nhỏ hơn hai số đang chỉ" mất nghĩa ở khung 3, khi con trỏ i đã ra ngoài danh sách.

8. **≤ 2t_S + (b₁ + b₂)t_T (lec12-s05-08).**
   - (1) là hai lần định vị, mỗi danh sách một lần.
   - (2) là thời gian truyền b₁ + b₂ khối.
   - Với b₁ = b₂ = 1 được 8,2 ms.
   - Khi danh sách dài nhiều khối, phép trộn xen kẽ giữa hai danh sách. Vì sao vẫn chỉ cần hai lần định vị thì **không rút ra được từ trang chiếu** (lec12-s05-08). Trang thiếu giả thiết "mỗi danh sách nằm liền và được đọc trọn vào bộ nhớ".

9. **c(u) = |{i : u ∈ L(x_i)}| ≥ k, với 1 ≤ k ≤ q (lec12-s05-09).**
   - Tập trong ngoặc là chỉ số các danh sách chứa u. Dấu |·| đếm số phần tử của tập.
   - So kết quả với ngưỡng k để giữ hoặc bỏ u.

10. **T, c_i(u), c_q(u) = c(u) (lec12-s05-10).** T là tổng độ dài các danh sách. c_i(u) là số danh sách, trong i danh sách đầu, có chứa u. Nhãn c₁, c₂, c₃ gắn c_i(u) với từng hàng của hình.

11. **|L(x_i)| = T/q: Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q ≤ T(q+1)/2 (lec12-s05-10).**
    - Giả thiết "các danh sách cùng dài" nay đứng trước tổng.
    - Em ghép được iT/q với hình: lượt i so nhiều nhất bằng số ô của danh sách đếm, tối đa (i − 1)T/q, cộng độ dài danh sách mới, T/q. Kiểm lại: lượt 2 là 2 + 2 = 4, lượt 3 là 4 + 2 = 6. Tuy vậy, phép tách này em phải tự làm.
    - Tổng bắt đầu từ i = 2 vì hàng c₁ không ghi lần so nào. Từ đó em tự suy ra số hạng "− T/q".
    - Dòng 5 ≤ 10 ≤ 12: 5 = 2 + 3 là số lần so thực tế, 10 = 4 + 6 là tổng các cận từng lượt, 12 = 6 · 4 / 2 là cận gọn. Em gán được nghĩa nhờ hai nhãn "≤ 4" và "≤ 6" trên hình, nhưng bản thân dòng này không có nhãn.
    - Cận này nói lên điều gì về cách trộn lần lượt thì **không rút ra được từ trang chiếu** (lec12-s05-10).

### 1.4. Tóm tắt những chỗ chưa kể lại được

| Trang | Chỗ không rút ra được từ trang chiếu |
|---|---|
| lec12-s05-05 → lec12-s05-06 | Vì sao từ khóa là trường hợp m nhỏ nên dùng danh sách; ví dụ ba tài liệu lại có 64m > n_r |
| lec12-s05-04, lec12-s05-05 | n_r là số vị trí hay số bản ghi còn tồn tại; nghĩa của dòng bù(0⋯0) ∧ 0⋯0 (chỉ đoán được) |
| lec12-s05-08 | Giả thiết I/O để chỉ cần 2 lần định vị khi danh sách dài |
| lec12-s05-10 | Vị trí chèn ô "chỉ ở mới" khi định danh mới nhỏ hơn; ý nghĩa của cận T(q+1)/2 (ưu hay nhược điểm), lối đi tiếp |

So với vòng trước, danh sách này ngắn đi rõ rệt:
- Mâu thuẫn giữa lec12-s05-00 và lec12-s05-03 đã được gỡ.
- Nguồn của hàng "lương từ 80 000" nay kiểm được trên trang.
- Bất biến c_i ở lec12-s05-10 nay đã thấy được trên hình.
- Lý do của cận |L₁| + |L₂| nằm ngay trên lec12-s05-08 ("mỗi lần so, ít nhất một con trỏ tiến"). Vòng trước đánh giá chỗ này là "không rút ra được", tôi thấy đánh giá đó hơi khắt khe.

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

### 2.1. Nhận định chung

Vòng này sửa đúng những chỗ đau nhất về logic:
- Câu mở đầu ở lec12-s05-00 nay có điều kiện ("kết quả ít khối thì chỉ đọc các khối đó"). Lec12-s05-03 có thêm phép tính ngưỡng trên `takes`, nên mâu thuẫn được gỡ bằng số liệu của chính bài.
- Hàng "Lương (nghìn)" ở lec12-s05-02 thay hẳn chữ "lập sẵn", nên sinh viên tự dò được hàng bit.
- Lec12-s05-10 có thêm nhãn c₁, c₂, c₃, chú thích "chưa đủ k: giữ", chữ in đậm cho số đếm vừa tăng, và giả thiết cùng độ dài đặt trước tổng.

Ngược lại, có ba chỗ gần như giữ nguyên: lec12-s05-08 (không đổi), phần hình từ máy ở lec12-s05-05 (chỉ thêm một dòng ký hiệu), và cầu nối bitmap → chỉ mục đảo (lec12-s05-05 → lec12-s05-06). Kết luận của lec12-s05-10 cũng chưa đổi.

### 2.2. Đối chiếu từng đề xuất

| Đề xuất lần trước | Trang | Mức thực hiện | Nhận xét |
|---|---|---|---|
| 3.1(a) Bảng số lần so theo từng lượt | s05-10 | **Một phần, tốt** | "2 lần so ≤ 4 / đếm 2 + mới 2" và "3 lần so ≤ 6 / đếm 4 + mới 2" nay thẳng hàng với các hàng c₂, c₃ và có nhãn đọc được. Chưa có hàng tổng 5 / 10, chưa có mũi tên từ số 4 tới ô "tối đa 4 ô". |
| 3.1(b) Giả thiết trước công thức, tách (i − 1)T/q + T/q | s05-10 | **Một phần** | Giả thiết "\|L(x_i)\| = T/q:" đã đứng trước tổng. Chưa có ngoặc dưới tách hai phần, chưa có dòng trung gian (T/q)(2 + … + q). |
| 3.1(c) Nhãn cho 5 ≤ 10 ≤ 12 | s05-10 | Chưa làm | Đọc được nhờ hình, nhưng dòng số vẫn không có nhãn. |
| 3.1(d) Kết luận nêu nhược điểm, câu hỏi nối sang 12.15 | s05-10 | **Chưa làm** | Câu kết luận giữ nguyên. |
| 3.1(e) Chú thích "chưa đủ k: giữ", nhãn c₁–c₃, câu bất biến | s05-10 | **Phần lớn đã làm** | Đã có nhãn và chú thích. Câu bất biến chưa viết thành lời, nhưng nhãn cùng định nghĩa c_i(u) đã gần đủ. |
| 3.1(f) Phân biệt ô theo hành động | s05-10 | **Một phần** | 2:2 và 3:2 in đậm, 1:2 chữ thường. Cả ba ô vẫn cùng nền và cùng viền đậm, nên khác biệt khó thấy trên màn chiếu. Nền "đạt ngưỡng" chưa tách sang một lượt bấm riêng. |
| 3.1(g) Câu hỏi về vị trí chèn ô mới | s05-10 | Chưa làm | — |
| 3.2 Sửa câu mở đầu | s05-00 | **Đã làm** | Câu "kết quả ít khối thì chỉ đọc các khối đó" đúng ý. |
| 3.2 Dòng ngưỡng trên `takes` | s05-03 | **Đã làm phần cốt lõi** | Ba dòng 8,2 > 4,4; 41 < 44; 45,1 > 44 đúng và nhất quán về màu. Còn thiếu câu kết luận bằng lời ("đọc rời tối đa 10 khối thì thắng quét"), thiếu ghi chú "chưa tính đọc bitmap", và không có phương án đọc liền khối 2–4. |
| 3.3 Hình con trỏ, bất biến, giả thiết I/O | s05-08 | **Chưa làm** | Trang giữ nguyên. |
| 3.4 Hình một từ máy, ghi chú về n_r | s05-05 | **Rất ít** | Chỉ thêm dòng ký hiệu bù(0⋯0) ∧ 0⋯0 = 0⋯0, không nhãn và không hình. n_r chưa được làm rõ. |
| 3.5 Hàng Lương (nghìn) | s05-02 | **Đã làm tốt** | Số liệu khớp với lec12-s07-06. |
| 3.5 Câu hỏi chặn "OR là cộng", nêu đủ ba câu hỏi | s05-02 | Chưa làm | Tiêu đề vẫn ghi "ba truy vấn", nhưng trang chỉ có (a) và (b). |
| 3.5 Phát biểu (c) thành lời | s05-04 | Chưa làm | — |
| 3.5 Đánh số ô B_data, giải thích chữ "đảo", nối (b) với [4, 6, 11] | s05-06 | Chưa làm | — |
| 3.5 Thêm quy tắc "một bên hết: dừng" | s05-07 | Chưa làm | — |
| 3.5 Đóng khung số 2, ghi 1 ≤ k ≤ q | s05-09 | **Đã làm** | Chưa có ví dụ trong đó ngưỡng k thật sự loại một tài liệu. |
| 3.5 Câu so sánh thời gian bitmap với danh sách | s05-08/10 | Chưa làm | — |

**Một điều chỉnh cho nhận xét trước:** đề xuất 3.2 vòng trước viết "Bảng giảng viên, b_r = 4: không k nào thỏa, quét luôn thắng". Câu này sai. Với k = 1, đọc rời tốn 4 + 0,1 = 4,1 ms, ít hơn 4,4 ms của quét. May là trang hiện tại không đưa câu sai đó vào. Đề xuất ở mục 3.3 dưới đây dùng đúng con số này.

---

## 3. Những gì còn cần sửa, theo thứ tự ưu tiên

### 3.1. Lec12-s05-10: khép mạch bằng ý nghĩa của cận

Thuật toán nay đã chạy tay được. Điều còn thiếu là câu trả lời cho câu hỏi "vậy thì sao?".

- **Kết luận nêu nhược điểm.** Tô một màu (ví dụ viền cam) cho ô của tài liệu 1 ở cả hàng c₂ và hàng c₃. Ghi chú: "1 bị so lại ở mỗi lượt". Thay câu kết luận bằng:
  > Mỗi lượt duyệt lại cả danh sách đếm, nên phần tử vào sớm bị so tới q − 1 lần. Có T phần tử mà tốn cỡ Tq/2 lần so.
  >
  > **Câu hỏi:** nếu nhìn đầu cả q danh sách cùng lúc, mỗi phần tử có thể chỉ bị lấy ra một lần không? (→ Bài tập 12.15)

  Câu hỏi này dẫn thẳng sang lec12-s07-08 mà không lộ lời giải dùng đống.
- **Tách số hạng bằng ngoặc dưới:** "(i − 1)T/q (ô đếm tối đa) + T/q (danh sách mới) = iT/q". Sau đó thêm dòng "(T/q)(2 + 3 + … + q)" và ghi chú "lượt 1 chỉ khởi tạo, không so". Hai số 4 và 6 trên hình lúc đó là đúng trường hợp i = 3 và i = 2.
- **Gắn nhãn dưới dòng số:** viết "5 (thực tế) ≤ 10 (cộng cận từng lượt) ≤ 12 (cận gọn)".
- **Lượt bấm:** để cả ba ô hàng c₃ ở nền trắng, chỉ in đậm và tô cam chữ số đếm vừa tăng. Tô nền ba ô đạt ngưỡng ở một lượt bấm sau, cùng lúc với dòng "k = 2: xuất 1, 2, 3".
- **Câu hỏi nhỏ về thứ tự** (không cần hình): "Nếu trộn base trước, danh sách đếm là 2:1, 3:1. Thêm data [1, 2] thì ô 1:1 đặt ở đâu?" Câu hỏi này buộc sinh viên phát biểu đủ quy tắc "chỉ ở mới: chèn theo thứ tự tăng".

### 3.2. Cầu nối lec12-s05-05 → lec12-s05-06: vì sao lại là chỉ mục đảo

Đây là chỗ hổng lớn nhất còn lại trong phần ý đồ.

- **Ở cuối lec12-s05-05 (hoặc đầu lec12-s05-06), thêm một thanh so sánh dung lượng** dùng lại n_r = 10 000:
  - Một thanh dài 10 000 bit, ghi "bitmap của một từ".
  - Một thanh ngắn 20 · 64 = 1 280 bit, ghi "từ hiếm, có trong 20 tài liệu".
  - Một thanh 64 000 bit vượt mép, ghi "từ phổ biến, 1 000 tài liệu".
  - Chú thích: "Tập văn bản có hàng nghìn từ, phần lớn là từ hiếm, nên phần lớn bitmap gần như toàn số 0."
- **Ghi chú cho ví dụ đồ chơi ở lec12-s05-06:** "Ba tài liệu chỉ để chạy tay. Ở đây 64 · 2 > 3, nên bitmap còn gọn hơn. Chỉ mục đảo có lợi khi n_r lớn và m nhỏ." Không có câu này, sinh viên chăm chỉ sẽ phát hiện ví dụ đi ngược điều kiện vừa học.
- **Giải thích chữ "đảo":** thêm một mũi tên trên bảng, từ "Tài liệu → Từ" thành "Từ → Tài liệu". Đánh số 1, 2, 3 trên đầu ba ô B_data.
- **Một dòng nối với phần bitmap:** "(b) = 000101000010 ↔ [4, 6, 11]". Cùng thông tin, chỉ khác cách ghi.

### 3.3. Lec12-s05-03: nói ngưỡng thành lời

Ba dòng tính đã đúng. Chỉ cần thêm chữ để sinh viên không phải tự suy:

- Thêm một dòng cho bảng giảng viên: "1 khối: 4,1 < 4,4 < 8,2 = 2 khối". Như vậy, với bảng 4 khối, chỉ khi kết quả nằm trong đúng 1 khối thì đọc theo bitmap mới thắng.
- Ghi bên phải hai dòng `takes`: "đọc rời ≤ 10 khối thì thắng quét 400 khối". Câu này cùng dạng với ngưỡng m ≤ 6 mà sinh viên sẽ gặp lại ở lec12-s06-03.
- Thêm một dòng nhỏ: "chưa tính thời gian đọc bitmap".
- (Tùy chọn) Câu hỏi: "Đọc liền khối 2–4 thì sao?" Đáp số 4 + 3 · 0,1 = 4,3 < 4,4: bitmap cho biết cần đọc những khối nào nên có thể chọn cách đọc, không chỉ chọn giữa "đọc rời" và "quét".

### 3.4. Lec12-s05-08: dựng cận từ hình con trỏ và nêu giả thiết I/O

Trang này giữ nguyên qua hai vòng.

- Đặt bên trái một bản thu nhỏ khung 2 của lec12-s05-07. Hai số 1 tô xám, ghi "đã qua". Hai con trỏ đặt ở số 2 và số 3. Ghi cạnh hình: "4 ô; mỗi lần so, ít nhất một con trỏ qua một ô, nên tối đa 4 lần so". Lúc đó công thức chỉ là ghi lại điều vừa thấy.
- Viết lại bất biến để còn đúng khi một danh sách đã hết: "Mọi số chung trong phần đã qua đều đã được xuất; mọi số bị bỏ không có trong phần còn lại của danh sách kia."
- Thay "(1) định vị, đọc liền" bằng giả thiết đầy đủ: "Mỗi danh sách nằm liền trên đĩa và được đọc trọn vào bộ nhớ trước khi trộn." Nếu không, công thức 2t_S bị hiểu là vẫn đúng khi đọc xen kẽ hai vùng đĩa.
- Thêm một câu so sánh nối hai nửa mạch: "AND bitmap tốn ⌈n_r/w⌉ phép, dù khớp ít hay nhiều; giao danh sách tốn ≤ |L₁| + |L₂| lần so, chỉ theo độ dài danh sách." Đây là lý do về *thời gian* để chọn chỉ mục đảo, bổ sung cho lý do về dung lượng.

### 3.5. Lec12-s05-05: cho thấy một từ máy

- Đặt phía trên khối công thức bên trái một hình gồm hai hàng 32 ô. Ở mỗi hàng, 12 ô đầu chứa bit của Comp. Sci. và của E, 20 ô sau tô xám, ghi "đệm".
- Hàng thứ ba là "bù Comp. Sci.": 20 ô đệm thành 1, đánh dấu ✗, kèm chú thích "AND với E xóa cả bit 4 (đã xóa) lẫn 20 bit đệm". Một ngoặc bao cả 32 ô, ghi "1 từ = 1 phép".
- Hình này thay được dòng ký hiệu bù(0⋯0) ∧ 0⋯0 = 0⋯0, hoặc ít nhất gắn nhãn cho dòng đó.
- Ghi rõ: "n_r = 12 là số vị trí trong bitmap, kể cả vị trí đã xóa." Có thể dùng một ký hiệu riêng cho số vị trí.

### 3.6. Các sửa nhỏ còn lại

- **Lec12-s05-02:**
  - Ghi đủ ba câu hỏi (a), (b), (c), vì tiêu đề hứa "ba truy vấn".
  - Thêm một câu chặn hiểu nhầm "OR là cộng": "Finance OR lương = 80 000 có mấy bản ghi?" Đáp số là 3, không phải 2 + 2 = 4, vì cột 9 trùng. Câu này dùng đúng hai hàng của lec12-s05-01.
- **Lec12-s05-04:**
  - Phát biểu (c) thành lời: "Sau khi xóa bản ghi 4, có bao nhiêu người không thuộc Comp. Sci.?"
  - Thêm một câu: "Theo định nghĩa, B_Physics[4] cũng về 0; AND và OR giữ số 0 đó, chỉ phép bù làm nó thành 1."
- **Lec12-s05-07:** thêm quy tắc thứ ba, "Một bên hết: dừng". Đổi câu dẫn thành câu hỏi "Tài liệu nào chứa cả data và clean?".
- **Lec12-s05-09:** thêm một câu hỏi tự kiểm tra: "Nếu có thêm tài liệu 4 chỉ chứa data thì c(4) = ? Với k = 1 và k = 2, kết quả khác nhau thế nào?" Câu hỏi này không cần sửa ba danh sách đang dùng chung với lec12-s07-08.

---

## 4. Kết luận

Bản này sửa đúng những chỗ sai lệch về logic:
- Mâu thuẫn giữa lec12-s05-00 và lec12-s05-03 đã được gỡ bằng phép tính ngưỡng trên `takes`.
- Hàng lương ở lec12-s05-02 cho sinh viên tự kiểm bitmap.
- Lec12-s05-10 nay có nhãn c₁–c₃ và chú thích "chưa đủ k: giữ", nên thuật toán trộn được chạy tay trọn vẹn và hiểu được vì sao không bỏ như phép giao.

Phần còn thiếu nằm ở ba chỗ:
1. Cầu nối từ bitmap sang chỉ mục đảo (lec12-s05-05 → lec12-s05-06) chưa nói vì sao từ khóa là trường hợp m nhỏ, và ví dụ ba tài liệu còn ngược với điều kiện vừa học.
2. Lec12-s05-08 chưa đổi: không có hình con trỏ, thiếu giả thiết I/O.
3. Lec12-s05-10 dừng ở một cận mà không nói cận ấy có nghĩa gì, nên mạch không dẫn được sang lời giải bằng đống ở bài tập 12.15.

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu" ở ý 1 (lec12-s05-05 → lec12-s05-06), ý 2 (lec12-s05-10) và ý 3 (n_r, giả thiết I/O). Vì vậy ba tiêu chí có điều kiện chưa thể đạt 9. Tiến bộ vòng này có thật, nhưng chủ yếu là gỡ lỗi chứ chưa thêm hình mới, nên tôi giữ nguyên điểm các tiêu chí.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
