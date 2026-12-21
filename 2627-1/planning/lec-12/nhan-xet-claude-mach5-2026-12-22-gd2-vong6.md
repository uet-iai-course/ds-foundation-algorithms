# Nhận xét của Claude CLI (thay Codex): mạch 5 "Bitmap Index và chỉ mục đảo", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fe77637`; 11 trang (lec12-s05-00, lec12-s05-01, lec12-s05-02, lec12-s05-03, lec12-s05-04, lec12-s05-05, lec12-s05-06, lec12-s05-07, lec12-s05-08, lec12-s05-09, lec12-s05-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-22-gd2-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc lần lượt 11 ảnh trong `trang/`, cùng `mach.md`, `nhan-xet-truoc.md` và các đoạn liên quan trong `cac-mach-khac.md` (mạch 1 về t_S, t_T; mạch 6 về bảng tổng kết; mạch 7 về Bài tập 12.15 giải bằng đống). Khi nói "đã đổi" hay "giữ nguyên", tôi so với những gì bản nhận xét trước mô tả.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Có hai loại truy vấn: truy vấn nhiều điều kiện trên thuộc tính ít giá trị (khoa, mức lương), và truy vấn nhiều từ khóa trên kho tài liệu. Phần này muốn biết những bản ghi nào khớp **trước khi đọc bảng**. Nếu chỉ cần đếm thì không phải đọc khối nào. Nếu cần lấy bản ghi thì chỉ đọc các khối chứa kết quả, với điều kiện số khối đó ít: ở bảng `takes`, đọc rời tối đa 10 khối vẫn nhanh hơn quét 400 khối.

Phần này đi theo thứ tự sau:
1. Bitmap với AND, OR, NOT (NOT cần bitmap tồn tại E).
2. Chi phí tính theo từ máy, và ngưỡng 64m < n_r để danh sách định danh gọn hơn bitmap.
3. Chỉ mục đảo và phép giao hai danh sách bằng hai con trỏ.
4. "Ít nhất k trong q từ", giải bằng cách trộn lần lượt vào danh sách đếm. Khi các danh sách dài bằng nhau, cách này tốn tới (q+1)T/2 lần so.

Chỗ em chưa nắm được ý đồ:
- **Vì sao gặp từ khóa thì chuyển sang danh sách đảo thay vì dùng bitmap:** em chỉ nối được một nửa. Ở lec12-s05-05, chữ "(tài liệu)" và hai dòng m = 10 (640 < 10 000), m = 1 000 (64 000 > 10 000) cho em biết: khớp ít thì danh sách gọn hơn. Nhưng không trang nào nói rằng **mỗi từ khóa chỉ có trong ít tài liệu**. Ý này **không rút ra được từ trang chiếu** (lec12-s05-05 → lec12-s05-06).
- **(q+1)T/2 lần so có cách nào tốt hơn không, và bài đi tiếp đâu:** **không rút ra được từ trang chiếu** (lec12-s05-10). Kết luận mới ("mỗi định danh cỡ (q+1)/2 lần") gợi cho em rằng lý tưởng là mỗi định danh một lần, nhưng trang không nói ra.

### 1.2. Các phương pháp và thuật toán

**A. Bitmap (lec12-s05-01, lec12-s05-02)**
- *Ý tưởng:* Mỗi giá trị của thuộc tính có một hàng bit, mỗi cột ứng với một bản ghi. Bit bằng 1 khi bản ghi còn tồn tại và mang giá trị đó.
- *Các bước:*
  1. Đánh số bản ghi 1…12.
  2. Finance ghi 1 ở cột 2 và 9.
  3. "Lương từ 80 000" thì dò hàng "Lương (nghìn)": được cột 2, 4, 6, 9, 11, 12.
- *Vì sao giải được vấn đề:* Mọi hàng chung thứ tự cột, nên ghép điều kiện chỉ là ghép bit theo cột, chưa phải động tới bảng.
- *Khác cách trước:* Băm và B+-Tree (mạch 3–4) đi tới bản ghi theo một khóa. Bitmap đánh dấu vị trí, nên kết hợp được nhiều điều kiện.

**B. AND, OR và quyết định đọc khối (lec12-s05-01 → lec12-s05-03)**
- *Các bước:*
  1. Finance AND lương = 80 000: chỉ cột 9 khớp (Singh).
  2. (a) Comp. Sci. OR Physics được 5 bản ghi.
  3. (b) = (a) AND lương: còn cột 4, 6, 11, tức 3 bản ghi.
  4. Đếm thì không đọc bảng. Lấy tên thì hàng "khối" cho biết phải đọc khối 2 và 4: hai lần đọc rời mất 8,2 ms, chậm hơn quét 4 khối (4,4 ms).
  5. Ở `takes`, đọc rời 10 khối (41 ms) thắng quét (44 ms), còn 11 khối (45,1 ms) thì thua.
- *Vì sao giải được vấn đề:* Biết trước số kết quả và các khối chứa chúng, nên chọn được giữa đọc rời và quét.
- *Chỗ phải tự suy:*
  - Dòng 8,2 > 4,4 không có nhãn "giảng viên", trong khi dòng dưới có nhãn `takes`.
  - Trang không nói chi phí đọc chính các bitmap chưa được tính.
  - Trường hợp kết quả gói trong 1 khối (4,1 < 4,4) em phải tự tính.

**C. NOT với bitmap tồn tại E (lec12-s05-04)**
- *Ý tưởng:* Đảo bit rồi AND với E, để bỏ các vị trí không còn bản ghi.
- *Các bước:*
  1. Xóa bản ghi 4 thì E[4] = 0, còn n_r vẫn là 12.
  2. Bù hàng Comp. Sci. được 9 bit 1, trong đó có cột 4 "đã xóa".
  3. AND với E, còn 8.
- *Khác AND, OR:* Bit 0 của bản ghi đã xóa giữ nguyên qua AND và OR, chỉ phép bù biến nó thành 1. Ý này em tự nối từ chữ "tồn tại" ở lec12-s05-01, trang không nói.
- *Chưa rõ:* (c) không có câu hỏi thành lời. Số 8 = 12 − 3 − 1 không được chỉ ra.

**D. Thực hiện theo từ máy (lec12-s05-05)**
- *Ý tưởng:* Một phép trên từ w bit xử lý cùng lúc w vị trí.
- *Các bước:*
  1. 12 bit nằm gọn trong một từ 32 bit. 20 bit đệm là 0 trong E, nên phần bù của chúng bị AND đưa về 0.
  2. AND/OR tốn 1 phép mỗi từ, NOT tốn 2 phép mỗi từ.
  3. 10 000 bản ghi cần 313 từ, nên NOT tốn 626 phép.
- Em **kể lại được** trọn phần này.

**E. Danh sách định danh hay bitmap (lec12-s05-05, cột phải)**
- *Ý tưởng:* m định danh 64 bit gọn hơn bitmap n_r bit khi 64m < n_r. Với n_r = 10 000, ngưỡng là m ≤ 156.
- *Hai phía của ngưỡng:* m = 10 thì danh sách gọn hơn, m = 1 000 thì bitmap gọn hơn. Chữ "chưa nén" đã bỏ nên không còn khái niệm treo.
- *Chỗ thiếu:* Trường hợp nào có m nhỏ, xem 1.1.

**F. Chỉ mục đảo (lec12-s05-06)**
- *Ý tưởng:* Với mỗi từ, lưu danh sách tăng dần các tài liệu chứa từ đó.
- *Các bước:* "data" được đóng khung ở tài liệu 1 và 2, nên L(data) = [1, 2]. B_data = 1|1|0 đặt ngay dưới cho thấy danh sách chỉ ghi vị trí các bit 1.
- *Chỗ thiếu:*
  - Chữ "đảo" nghĩa là gì: bảng gốc đi từ tài liệu sang từ, chỉ mục đi ngược lại. Trang không nói.
  - Vì sao không dùng bitmap: **không rút ra được từ trang chiếu** (lec12-s05-06). Ở ví dụ 3 tài liệu, bitmap 3 bit còn gọn hơn danh sách 2 × 64 bit.

**G. Giao hai danh sách bằng hai con trỏ (lec12-s05-07, lec12-s05-08)**
- *Ý tưởng:* Hai danh sách đều tăng, nên hai con trỏ chỉ đi tới.
- *Các bước:*
  1. So 1 với 1: bằng nhau, xuất 1, tiến cả hai.
  2. So 2 với 3: 2 nhỏ hơn, tiến i. Bỏ 2 là an toàn vì "bên kia đã tới 3".
  3. Một bên hết thì dừng.
  4. Kết quả [1] sau 2 lần so, khớp với 110 AND 101 = 100.
- *Vì sao đúng:* Theo bất biến, mọi số đã qua nhỏ hơn hai số đang chỉ. Dòng "u = L₁[i] < L₂[j]: u ∉ L₂" cho lý do bỏ u.
- *Vì sao nhanh:* Mỗi lần so có ít nhất một con trỏ tiến, nên số lần so ≤ |L₁| + |L₂|.
- *Chưa trọn:*
  - Quy tắc dừng chỉ có ở khung 3, không có trong danh sách quy tắc.
  - Bất biến chưa nói gì về lúc một danh sách đã hết.
  - Lec12-s05-08 vẫn chỉ có công thức, không có hình.

**H. Ít nhất k trong q từ (lec12-s05-09)**
- *Ý tưởng:* c(u) là số danh sách chứa u. Giữ u khi c(u) ≥ k. k = q là AND, k = 1 là OR.
- *Ví dụ:* Cả ba tài liệu có c = 2. Với k = 2 được {1, 2, 3}, với k = 3 được ∅.
- *Chưa trọn:* Không có tài liệu nào bị ngưỡng k loại mà OR vẫn giữ, nên ví dụ chưa cho thấy k khác OR ở đâu.

**I. Trộn lần lượt vào danh sách đếm (lec12-s05-10)**
- *Ý tưởng:* Giữ danh sách "định danh : số đếm" xếp tăng. Trộn từng danh sách mới vào theo ba quy tắc: bằng thì cộng 1, chỉ ở cũ thì giữ, chỉ ở mới thì chèn với số đếm 1.
- *Các bước (em dựng lại được trọn):*
  1. c₁: 1:1, 2:1.
  2. Thêm clean [1, 3]:
     - 1:2.
     - 2:1 vẫn giữ, vì chưa đủ k nhưng danh sách sau còn có thể nâng.
     - Đếm cũ hết thì chép 3:1 (ô nét đứt, nền trắng).
     - Tổng 2 lần so ≤ 4.
  3. Thêm base [2, 3]: 1:2 lại bị so (viền đỏ, "so lại mỗi lượt"); 2:2 và 3:2 tăng. Tổng 3 lần so ≤ 6.
  4. Với k = 2, các ô xám là các ô được xuất: 1, 2, 3.
- *Khác phép giao:* Số chưa đủ k vẫn giữ lại chứ không bỏ.
- *Vì sao tốn:* Ô vào sớm bị so lại ở mọi lượt.
- *Chỗ thiếu:*
  - Khung quy tắc có chữ "xếp tăng", nên em suy được rằng ô mới chèn đúng thứ tự. Nhưng ví dụ không có lần nào định danh mới nhỏ hơn định danh cũ, nên em chưa thấy thao tác này chạy.
  - "đếm 4" ở lượt c₃ là cận 4 ô (ô nét đứt "tối đa 4 ô"), không phải 3 ô thực có. Em phải tự ghép hai chỗ này.
  - Có cách nào tránh so lại không: xem 1.1.

### 1.3. Các công thức chính

1. **B_a[j] = 1 ⇔ bản ghi j tồn tại và A = a (lec12-s05-01).**
   - j là số thứ tự bản ghi, A là thuộc tính, a là giá trị.
   - B_Finance[9] = B_80 000[9] = 1 cùng chỉ Singh.
2. **2(4 + 0,1) = 8,2 > 4,4 = 4 + 4·0,1; 10(4 + 0,1) = 41 < 44; 11(4 + 0,1) = 45,1 > 44 (lec12-s05-03).**
   - Xanh là thời gian định vị, cam là thời gian truyền một khối (mạch 1).
   - k(4 + 0,1) là đọc rời k khối, 4 + b·0,1 là quét liền b khối.
   - Dòng 1 đọc được nhờ câu "Diễn giải" ngay trên. Dòng 3 thiếu nhãn "11 khối" nhưng suy được.
3. **⌈n_r/w⌉, 2⌈n_r/w⌉ (lec12-s05-05).**
   - Đây là số từ máy, làm tròn lên vì từ cuối chưa đầy: 10 000 = 312·32 + 16 nên cần 313 từ.
   - NOT tốn 2 phép mỗi từ, ra 626.
4. **E = 1110 1111 1111 0⋯0; j > 12: B̄[j] ∧ E[j] = 1 ∧ 0 = 0 (lec12-s05-05).** Các bit đệm bị phép bù biến thành 1, rồi AND với E đưa về 0.
5. **64m < n_r (lec12-s05-05).**
   - Vế trái là số bit của danh sách, vế phải là số bit của bitmap.
   - Ngưỡng 156 kiểm bằng 9 984 < 10 000 < 10 048.
   - Hai dòng m = 10 và m = 1 000 cho thấy hai phía của ngưỡng.
6. **110 AND 101 = 100 ↔ [1, 2] ∩ [1, 3] = [1] (lec12-s05-07).** Cùng một kết quả, viết theo hai cách biểu diễn.
7. **≤ |L₁| + |L₂|; 2 ≤ 2 + 2; u = L₁[i] < L₂[j] ⇒ u ∉ L₂ (lec12-s05-08).** Hai dòng đầu là cận số lần so, dòng ba là lý do được bỏ u.
8. **≤ 2t_S + (b₁ + b₂)t_T (lec12-s05-08).**
   - (1) là mỗi danh sách đọc trọn, tốn 1 lần định vị.
   - (2) là truyền b₁ + b₂ khối.
   - Với b₁ = b₂ = 1 được 8,2 ms.
9. **c(u) = |{i : u ∈ L(x_i)}| ≥ k (lec12-s05-09).** Đếm số danh sách chứa u, rồi so với ngưỡng k.
10. **c_i(u), c_q(u) = c(u) (lec12-s05-10).** Số đếm sau i lượt, khớp với nhãn c₁, c₂, c₃ của hình.
11. **|L(x_i)| = T/q: Σ_{i=2}^{q} iT/q = T(q+1)/2 − T/q ≤ (q+1)T/2 (lec12-s05-10).**
    - Hình giúp em hiểu từng số hạng iT/q: lượt i so tối đa "đếm (i−1)T/q + mới T/q". Nhãn "đếm 2 + mới 2" và "đếm 4 + mới 2" chính là 4 và 6.
    - Dòng số "2 + 3 = 5 ≤ 4 + 6 = 10 ≤ 12" ghép được với hình: 2 và 3 là "2 lần so", "3 lần so"; 4 và 6 là hai cận "≤ 4", "≤ 6".
    - Tổng bắt đầu từ i = 2 vì hàng c₁ không có lần so nào. Trang không ghi, nhưng hình cho thấy.
    - Kết luận nay ghi đúng phạm vi "danh sách dài bằng nhau". Lỗi mở rộng phạm vi ở vòng trước đã hết.

Ý 3 nay em kể lại được trọn vẹn. Không còn công thức nào phải ghi "không rút ra được".

### 1.4. Tóm tắt chỗ chưa kể lại được

| Trang | Không rút ra được từ trang chiếu |
|---|---|
| lec12-s05-05 → lec12-s05-06 | Từ khóa thường hiếm (m ≪ n_r) nên chuyển sang danh sách; nghĩa của chữ "đảo"; ví dụ 3 tài liệu khiến bitmap trông còn gọn hơn |
| lec12-s05-10 | (q+1)T/2 có cách nào tốt hơn, và bài đi tiếp đâu (mạch 7, Bài tập 12.15) |

So với vòng trước, ba mục đã ra khỏi bảng, đều ở lec12-s05-10:
- Nghĩa của nền xám.
- Kết luận bỏ mất giả thiết dài bằng nhau.
- Chỗ chèn ô mới, nay suy được từ chữ "xếp tăng".

---

## 2. Các đề xuất lần trước đã được thực hiện đến đâu

### 2.1. Nhận định chung

Vòng này tập trung vào **lec12-s05-10** và sửa đúng hai chỗ nặng nhất:
- **Kết luận** nay ghi đúng phạm vi "danh sách dài bằng nhau". Thêm vế "mỗi định danh cỡ (q+1)/2 lần", giúp người đọc cảm được con số.
- **Mã màu** đã nhất quán:
  - Nền xám chỉ có ở hàng cuối, có nhãn "xám: xuất 1, 2, 3" và "k = 2".
  - Ô 3:1 ở c₂ nay nét đứt, nền trắng.
  - Viền đỏ gắn với nhãn "so lại mỗi lượt".

Ở lec12-s05-05, chữ "chưa nén" đã bỏ, và cột phải có thêm chữ "(tài liệu)". Đây là bước đầu của cầu nối. Hai dòng m = 10 / m = 1 000 hiện có trên trang, nhưng bản nhận xét trước không nhắc tới nên tôi không chắc chúng mới thêm.

Cầu nối thật sự ở lec12-s05-06, lec12-s05-08, lec12-s05-03 và các sửa nhỏ vẫn chưa làm.

### 2.2. Đối chiếu từng đề xuất

| Đề xuất lần trước | Trang | Mức thực hiện | Nhận xét |
|---|---|---|---|
| 3.1 Câu mở đầu "từ khóa hiếm", thanh dung lượng, nhãn "kho thu nhỏ", giải thích "đảo" | s05-06 | **Chưa làm** (chỉ thêm chữ "(tài liệu)" ở s05-05) | Cầu nối vẫn thiếu. Đây vẫn là lỗ hổng ý đồ lớn nhất. |
| 3.2 Sửa kết luận cho đúng phạm vi | s05-10 | **Đã làm, tốt** | "danh sách dài bằng nhau", kèm "mỗi định danh cỡ (q+1)/2 lần". |
| 3.2 Mốc T và câu dẫn sang 12.15 | s05-10 | **Một phần** | "(q+1)/2 lần mỗi định danh" ngầm cho mốc 1 lần, nhưng không nói ra. Không có câu dẫn sang mạch 7. |
| 3.2 Ví dụ số q = 10 | s05-10 | Chưa làm | — |
| 3.2 Thống nhất màu (xám = xuất) | s05-10 | **Đã làm, tốt** | Đúng như đề xuất: xám chỉ ở hàng cuối, có nhãn. |
| 3.2 Ngoặc tách (i−1)T/q + T/q, "lượt 1 chỉ chép", nhãn cho 5 ≤ 10 ≤ 12 | s05-10 | Chưa làm trên công thức | Hình đã gánh phần lớn ý ("đếm … + mới …"), nên tác hại nhỏ hơn trước. |
| 3.2 Câu hỏi thứ tự chèn | s05-10 | Chưa làm | "xếp tăng" giúp suy quy tắc, nhưng không có lượt nào chạy nó. |
| 3.3 Hình con trỏ thu nhỏ | s05-08 | Chưa làm | — |
| 3.3 Bất biến khi một danh sách hết | s05-08 | Chưa làm | — |
| 3.3 So sánh bitmap với danh sách (313 phép so với ≤ 40 lần so) | s05-08 | Chưa làm | — |
| 3.4 Nhãn "giảng viên, 2 khối", dòng 1 khối, "chưa tính đọc bitmap" | s05-03 | Chưa làm | — |
| 3.5 Chú thích hoặc bỏ chữ "chưa nén" | s05-05 | **Đã làm** | Bỏ hẳn. Gọn. |
| 3.5 Câu chặn "OR là cộng" | s05-02 | Chưa làm | — |
| 3.5 Phát biểu (c), số kiểm 8 = 12 − 3 − 1, Đầu vào/Đầu ra | s05-04 | Chưa làm | — |
| 3.5 Quy tắc 3 "một bên hết: dừng" | s05-07 | Chưa làm | Đã có trong khung 3 của hình, chưa có trong danh sách quy tắc. |
| 3.5 Câu hỏi tài liệu 4 | s05-09 | Chưa làm | — |

---

## 3. Những gì còn cần sửa, theo thứ tự ưu tiên

### 3.1. Lec12-s05-06: dựng cầu nối (ưu tiên cao nhất)

Đây là chỗ duy nhất còn làm hỏng ý 1 của mục Kể lại. Đề xuất vòng trước vẫn đúng, tôi gói lại thành một khối:

- **Một câu trên định nghĩa:** "Kho n_r = 10 000 tài liệu; mỗi từ chỉ có trong vài chục tài liệu, nên m ≪ 156 (lec12-s05-05): lưu danh sách định danh thay cho bitmap."
- **Hình thanh dung lượng**, hai thanh ngang cùng tỉ lệ đặt ngay dưới câu:
  - Thanh xám dài 10 000 đơn vị, nhãn "B_data: 10 000 bit, dù data chỉ có ở 20 tài liệu".
  - Thanh xanh dài 1 280 đơn vị, nhãn "L(data): 20 × 64 = 1 280 bit".
  - Vạch đứt ở 9 984, nhãn "m = 156: hòa".
- **Nhãn nhỏ cạnh bảng 3 tài liệu:** "kho thu nhỏ để chạy tay". Nhãn này chặn cách đọc "bitmap 3 bit gọn hơn".
- **Chữ "đảo":**
  - Mũi tên "tài liệu → từ" trên đầu bảng, mũi tên ngược "từ → tài liệu" trên cột L(·).
  - Đánh số 1, 2, 3 trên ba ô B_data, và nối hai ô "1" sang [1, 2] bằng hai mũi tên mảnh.

### 3.2. Lec12-s05-10: thêm lối đi tiếp và một con số lớn

- **Nói rõ mốc** ngay sau kết luận: "Lý tưởng: mỗi phần tử chỉ lấy ra một lần, tức khoảng T. Trộn lần lượt gấp (q+1)/2 lần mốc đó."
- **Đổi chữ "định danh" thành "phần tử danh sách"** trong kết luận, vì T đếm cả các lần lặp. Ví dụ có T = 6 phần tử nhưng chỉ 3 định danh khác nhau, sinh viên kiểm số sẽ bị lệch.
- **Câu dẫn:** "Nhìn đầu cả q danh sách cùng lúc thì có lấy mỗi phần tử đúng một lần được không? → Bài tập 12.15, giải bằng đống ở mạch 7." Mạch 7 (lec12-s07-09b) đã viết sẵn "(q+1)/2·T → O(T log(q+1))", nên câu này khép vòng.
- **Ví dụ số một dòng:** "q = 10, mỗi danh sách 1 000 phần tử: T = 10 000, trộn lần lượt tới 55 000 lần so."
- **Trên công thức:** đặt ngoặc dưới iT/q, ghi "đếm (i−1)T/q + mới T/q", để khớp đúng chữ trên hình. Dưới "4 + 6" ghi "cận lượt 2, cận lượt 3", dưới "5" ghi "thực tế". Nối ô nét đứt "tối đa 4 ô" với nhãn "đếm 4" bằng một mũi tên mảnh.
- **Một câu hỏi chạy quy tắc chèn:** "Trộn base [2, 3] trước, rồi thêm data [1, 2]: ô 1:1 đặt ở đâu?"

### 3.3. Lec12-s05-08: thêm hình, hoàn thiện bất biến, nối hai nửa mạch

- **Hình bên trái:** thu nhỏ khung ② của lec12-s05-07.
  - Hai ô "1" tô xám, nhãn "đã qua". i ở ô 2, j ở ô 3.
  - Mũi tên từ ô 2 sang dòng "u = 2 < 3: 2 ∉ L(clean)".
  - Chú thích: "4 ô; mỗi lần so có ít nhất 1 con trỏ qua 1 ô → ≤ 4 lần so".
- **Bất biến:** thêm vế "một danh sách hết: mọi số còn lại của danh sách kia lớn hơn mọi số đã qua, nên không còn số chung".
- **Câu so sánh:** "n_r = 10 000: AND hai bitmap tốn 313 phép, dù khớp ít hay nhiều; giao hai danh sách 20 mã tốn ≤ 40 lần so." Câu này cho thấy vì sao chỉ mục đảo đáng dùng, theo cả dung lượng lẫn thời gian.

### 3.4. Lec12-s05-03: hoàn tất nhãn

- Đầu dòng 1 ghi "giảng viên, 2 khối:". Thêm dòng "1 khối: 4,1 < 4,4" để thấy đọc theo bitmap chỉ thắng khi kết quả nằm gọn trong 1 khối.
- Đầu dòng 3 ghi "11 khối:".
- Thêm một dòng nhỏ: "chưa tính thời gian đọc các bitmap".

### 3.5. Các sửa nhỏ

- **lec12-s05-02:** thêm câu "Finance OR lương = 80 000 có mấy bản ghi?". Đáp số là 3 chứ không phải 4, vì cột 9 trùng. Câu này chặn cách hiểu OR là cộng.
- **lec12-s05-04:**
  - Phát biểu (c): "Sau khi xóa bản ghi 4, mấy người không thuộc Comp. Sci.?"
  - Ghi số kiểm 8 = 12 − 3 − 1.
  - Thêm câu "AND, OR giữ bit 0 của bản ghi đã xóa; chỉ phép bù biến nó thành 1".
  - Thêm Đầu vào/Đầu ra như các trang "Thuật toán" khác.
- **lec12-s05-07:** thêm "3. Một bên hết: dừng" vào danh sách quy tắc.
- **lec12-s05-09:** thêm câu tự kiểm tra: "Thêm tài liệu 4 chỉ chứa data: c(4) = ? So kết quả với k = 1 và k = 2." Câu này không đổi ba danh sách mà mạch 7 dùng lại.

---

## 4. Kết luận

Vòng này làm sạch lec12-s05-10:
- Kết luận đúng phạm vi.
- Mã màu nhất quán, có chú thích.
- Mỗi số trong công thức cận đều tìm thấy trên hình.

Nhờ vậy, ý 3 của mục Kể lại nay làm được trọn vẹn, và "Liên kết ví dụ–toán" đủ điều kiện lên 9.

Hai chỗ "không rút ra được" còn lại đều là **cầu nối ý đồ**:
- Vào chỉ mục đảo (lec12-s05-06).
- Ra khỏi phép trộn lần lượt, sang lời giải bằng đống (lec12-s05-10).

Vì hai chỗ này, "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể đạt 9. Lec12-s05-08 vẫn là trang toàn công thức, nên "Trực quan hóa" và "Cân bằng trực giác–chứng minh" giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
