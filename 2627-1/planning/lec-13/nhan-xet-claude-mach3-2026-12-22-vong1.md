# Nhận xét của Claude CLI (thay Codex): mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 10 trang (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Khối đệm cho mỗi đoạn và chọn thay thế" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/3

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 3: Khối đệm cho mỗi đoạn và chọn thay thế (lec13-s03-00 → lec13-s03-09)

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ trên 10 trang, cộng với những gì mạch 1–2 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 2, sắp bảng đăng ký học với M = 25 mất 1 848 ms, trong đó 1 728 ms là thời gian định vị. Vậy thứ cần giảm là số lần định vị, không phải số lần truyền. Phần này đưa ra hai cải tiến cho sắp xếp–trộn ngoài bộ nhớ. Cải tiến thứ nhất là đọc theo lô b_b khối liền nhau để mỗi lô chỉ tốn một lần định vị. Đổi lại, số đường trộn K giảm nên có thể phải thêm lượt. Cải tiến thứ hai là chọn thay thế: tạo ra đoạn dài hơn, nên có ít đoạn hơn và số lượt cũng có thể giảm. Phần đi từ "định vị chiếm gần hết thời gian" (s03-01), qua bài toán chọn b_b (s03-03, s03-04), sang chọn thay thế: mã giả, chạy tay, tính đúng, rồi đến kết quả "đoạn dài trung bình 2M" (s03-05 → s03-09).

### 2. Các thuật toán

**a) Trộn nhiều đường theo lô (s03-01, s03-02)**
- *Ý tưởng:* mỗi lần định vị thì đọc luôn b_b khối liền nhau của một đoạn, thay vì chỉ đọc 1 khối.
- *Từng bước:* chia bộ nhớ thành các lô b_b khối. Một lô dành cho đầu ra, các lô còn lại mỗi lô gắn với một đoạn. Lúc đầu nạp lô đầu tiên của mỗi đoạn. Sau đó lặp lại: lấy bản ghi nhỏ nhất ra lô đầu ra, lô đầu ra đầy thì ghi một lần. Khi lô của một đoạn đã dùng hết mà đoạn đó vẫn còn khối thì định vị một lần và đọc tiếp b_b khối.
- *Vì sao giải được vấn đề:* mỗi lượt chỉ có b_r/b_b lô thay cho b_r khối. Với b_b = 5 thì từ 400 xuống 80 lần định vị mỗi lượt.
- *Khác trước ở đâu:* mạch 2 dùng một khối đệm cho mỗi đoạn. Ở đây mỗi đoạn có b_b khối, nên số đường giảm từ 24 xuống 4.
- **Phần trộn trong mã giả ở s03-02 bị thay bằng "…"**, sinh viên phải tự ghép với s02-06. Mã giả đầy đủ (lấy đỉnh heap, đẩy bản ghi kế vào heap) **không rút ra được từ trang chiếu (lec13-s03-02)**. Trang cũng không có ví dụ chạy tay nào cho thấy lô được nạp lúc nào.

**b) Chọn b_b (s03-03, s03-04)**
- Tăng b_b thì mỗi lượt ít lần định vị hơn, nhưng K giảm. Khi K nhỏ hơn D thì phải thêm lượt, mà mỗi lượt thêm lại tốn lần định vị. Biểu đồ cho thấy b_b = 2 chậm hơn b_b = 1 và b_b = 5 là tốt nhất.
- Vì sao b_b = 5 thắng (đó là b_b lớn nhất mà vẫn chỉ cần 2 lượt): **không rút ra được từ trang chiếu (lec13-s03-04)**. Quy tắc này chỉ xuất hiện ở s06-04.
- Ba con số 2 768, 1 600, 1 832, 2 008 có ghi "(đếm)". Tính theo công thức ở s03-02 thì b_b = 2 cho 2 728 ms chứ không phải 2 768 ms. Ý nghĩa của chữ "đếm" và lý do hai cách cho kết quả khác nhau **không rút ra được từ trang chiếu (lec13-s03-04)**.

**c) Chọn thay thế (s03-05 → s03-09)**
- *Ý tưởng (em tự rút ra sau khi đọc ví dụ):* bản ghi mới đọc vào mà không nhỏ hơn bản ghi vừa xuất thì vẫn nối được vào đoạn đang ghi. Nhờ vậy đoạn dài hơn số bản ghi mà bộ nhớ giữ được. Trang không nêu câu ý tưởng này **trước** mã giả (s03-05). Câu duy nhất có ở đó ("heap giữ m = M·f_r bản ghi") chỉ là định nghĩa.
- *Từng bước:* đổ m bản ghi đầu vào heap H, còn kho để dành E thì rỗng. Mỗi bước, lấy bản ghi nhỏ nhất trong H ghi vào cuối đoạn, rồi đọc một bản ghi mới. Bản ghi mới lớn hơn hoặc bằng bản ghi vừa xuất thì cho vào H, nhỏ hơn thì cho vào E. Khi H rỗng mà E còn bản ghi thì đóng đoạn, đổ E thành H mới và mở đoạn mới.
- *Ví dụ (s03-06, s03-07):* 12 bản ghi, m = 3, cho ra 3 đoạn dài 6, 4, 2. TẠO-ĐOẠN cho 4 đoạn dài 3. Dải "m = 3 chỗ" giúp thấy H co lại khi E lớn lên. Tuy vậy, với K = 2 thì số lượt vẫn là 2.
- *Vì sao đúng (s03-08):* đoạn luôn đã sắp vì chỉ nhận bản ghi lớn hơn hoặc bằng bản ghi vừa xuất. Phần "đoạn không cuối có ít nhất m bản ghi" chỉ được ghi gọn "mở với |H| = m; |H| + |E| = m". Lập luận "mỗi lần xuất thêm nhiều nhất một bản ghi vào E, nên cần ít nhất m lần xuất thì H mới rỗng" **không rút ra được từ trang chiếu (lec13-s03-08)**.
- *Vì sao trung bình 2M (s03-09):* hình xe ủi tuyết có vòng tròn, nêm tuyết và hình chữ nhật "mỗi vòng: 2m". Các câu hỏi vòng tròn biểu diễn gì, tuyết là gì, xe là gì, vì sao lớp tuyết thành hình tam giác và vì sao mỗi vòng xe ủi được gấp đôi lượng tuyết đang nằm **không rút ra được từ trang chiếu (lec13-s03-09)**.
- *Khác TẠO-ĐOẠN ở đâu:* TẠO-ĐOẠN đọc đầy bộ nhớ, sắp rồi ghi. Chọn thay thế vừa xuất vừa đọc nối tiếp. Trường hợp xấu nhất (đầu vào sắp ngược) cho đoạn dài đúng m, tức là không hơn TẠO-ĐOẠN. Điều này **không rút ra được từ trang chiếu**: s03-08 chỉ nêu trường hợp tốt nhất (c).

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| K = ⌊M/b_b⌋ − 1 (s03-01) | Bộ nhớ chứa được ⌊M/b_b⌋ lô. Bớt một lô cho đầu ra, phần còn lại là số đoạn trộn cùng lúc. Hình hai dải ô 24 → 4 minh họa rất rõ. | Đủ |
| S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p − 1) (s03-02) | (1) là số lần định vị khi tạo đoạn: mỗi đoạn M khối đọc 1 lần, ghi 1 lần. (2) là số lô mỗi lượt. | Thừa số **(2p − 1)** không có nhãn. "Lô được đọc và ghi ở p − 1 lượt, lượt cuối chỉ đọc" phải nhớ lại từ s02-10: **không rút ra được từ trang chiếu (lec13-s03-02)** |
| 2 000·0,1 + 272·4 = 1 288 ms (s03-02) | Thời gian truyền cộng thời gian định vị. | Số 2 000 = b_r(2p + 1) = 400·5 không xuất hiện trên trang: **không rút ra được từ trang chiếu (lec13-s03-02)** |
| p = ⌈log_K D⌉, nhãn (1) lô, (2) chọn thay thế (s03-05) | Số lần chia D cho K cho tới khi còn 1 đoạn. Lô tác động vào K, chọn thay thế tác động vào D. | Nhãn không cho biết chiều tác động: lô **làm giảm** K nên p tăng, chọn thay thế **làm giảm** D nên p giảm |
| m = M·f_r (s03-05) | Số bản ghi heap giữ được khi dùng toàn bộ M khối. | Không nói khối vào và khối ra nằm ở đâu (xem mục C) |
| O(n_r log m) (s03-07) | Mỗi bản ghi qua heap một lần, mỗi lần tốn log m phép so. | Đủ |
| Đoạn trung bình 2M; 67 đoạn, 7 lượt; 6 000 thay cho 6 800 (s03-09) | 400/6 ≈ 67 đoạn, ⌈log₂67⌉ = 7 lượt, 400·15 = 6 000 lần truyền. | Nguồn gốc của 2M **không rút ra được từ trang chiếu (lec13-s03-09)**. Thời gian (ms) và số lần định vị cũng không có |

---

## Đối chiếu với trình tự NT-DSFA-14

Theo cách đọc của tôi, cả mạch là phần **cải tiến** của sắp xếp–trộn ngoài bộ nhớ (thuật toán chính của mạch 2). Mỗi cải tiến phải đi lại vòng từ ý tưởng. Chọn thay thế có mã giả, ví dụ chạy tay và bất biến riêng, nên được coi là thuật toán đi đủ vòng. Trộn theo lô là sửa đổi của TRỘN-NHIỀU-ĐƯỜNG, nhưng vì là nội dung trọng tâm của mục tiêu "chọn số khối đệm" nên cũng cần đủ vòng.

| Bước | Trộn theo lô | Chọn thay thế |
|---|---|---|
| Bài toán | Ngầm định ở s03-01 (định vị 1 728/1 848). Thiếu câu nêu bài toán: "giảm số lần định vị mà không tăng số lượt" | Không có câu nêu bài toán "giảm D". Chỉ có dòng "TẠO-ĐOẠN, M = 3: 134 đoạn, 8 lượt" kẹp ở s03-05 |
| Ví dụ | s03-01 (hình 25 khối) ✓ | Thiếu ví dụ mở đầu *trước* mã giả |
| Ứng dụng thực tế | **Thiếu** | **Thiếu** |
| Tính chất (có chứng minh) | **Thiếu** tính chất đánh đổi: "định vị mỗi lượt tỉ lệ 1/b_b, nhưng K giảm nên p có thể tăng" | **Thiếu** tính chất then chốt: "đoạn đang ghi nhận được bản ghi y khi và chỉ khi y lớn hơn hoặc bằng bản ghi cuối" |
| Ý tưởng | s03-01 ✓ | **Thiếu**. Mã giả đến trước ý tưởng (s03-05) |
| Mã giả đầy đủ, hàm con có tên | ĐỌC-LÔ có tên ✓. Phần thân bị "…" và "như cũ" che mất (s03-02) ✗ | Đầy đủ ✓. Nhưng CHỌN-THAY-THẾ không "trả L" như TẠO-ĐOẠN nên khó gọi thay vào chỗ của TẠO-ĐOẠN |
| Chạy tay ngay sau mã giả, hiện dần | **Thiếu**. s03-03/04 là ví dụ *tính chi phí*, không phải vết chạy | s03-06, s03-07 ✓, hiện dần 6 lượt bấm ✓ |
| Cài đặt (điểm cần lưu ý) | **Thiếu**: lô cuối ngắn khi đoạn không chia hết cho b_b (đây chính là lý do của "đếm"), lô đầu ra | **Thiếu**: chỗ cho khối vào/ra, gộp E vào cùng mảng heap, khóa trùng |
| Đánh giá: bất biến | **Thiếu**. Không nói bất biến của s02-09 vẫn giữ nguyên | s03-08 ✓, nhưng không theo khung khởi tạo/duy trì/kết thúc như s02-09 |
| Đánh giá: thời gian, bộ nhớ | Có công thức S ở s03-02, nhưng **đặt trước** ví dụ. Không có công thức truyền | s03-07 (O(n_r log m)) và s03-09. Không có số lần định vị, không có ms |
| Tốt nhất / xấu nhất / trung bình | Không nói | Tốt nhất (c) ✓, trung bình (s03-09) ✓, **xấu nhất thiếu** |
| Cải tiến | Kết hợp lô với chọn thay thế chỉ có một công thức p ở s03-05 | — |
| Bài tập cuối mạch | **Thiếu**. Bài 13.6 bị dời sang s06-04 | **Thiếu** |

Các chỗ lệch thứ tự cụ thể:
- **lec13-s03-02:** công thức chi phí S nằm cùng trang với mã giả, trước mọi ví dụ. Theo trình tự, phải là mã giả → chạy tay → cài đặt → chi phí.
- **lec13-s03-03/04:** đây là ví dụ *áp dụng công thức* (đánh giá), đặt ở chỗ dành cho ví dụ chạy tay.
- **lec13-s03-05:** mã giả đến trước ý tưởng. Công thức p (thuộc phần đánh giá) và câu định nghĩa nằm bên phải mã giả.
- **lec13-s03-07:** chi phí (đọc ghi mỗi khối một lần, O(n_r log m)) đứng trước tính đúng ở s03-08. Theo NT, bất biến đi trước thời gian.
- Không có trang ứng dụng, trang cài đặt hay trang bài tập nào trong mạch.

---

## Vấn đề và đề xuất theo trang

### lec13-s03-00 (trang mở mạch)
- Từ khóa "xe ủi tuyết" là một hình ảnh ẩn dụ mà sinh viên chưa có gì để hình dung. Nên thêm một câu hỏi dẫn: *"M = 25 thì 94% thời gian là định vị. Bớt định vị bằng cách nào, và phải trả giá gì?"*

### lec13-s03-01 (ý tưởng lô): tốt, cần thêm bài toán và tính chất
- Hình hai dải 25 ô rất rõ. Nên giữ nguyên.
- Đề xuất **hiện dần 3 lượt bấm**:
  1. Dải b_b = 1, nhãn "400 lô/lượt".
  2. Dải b_b = 5, nhãn "80 lô/lượt".
  3. Một **cán cân** ngay dưới hai dải. Đĩa trái ghi "định vị mỗi lượt: 400 → 80 (÷5)". Đĩa phải ghi "số đường: 24 → 4, số lượt p: 1 → 2". Chú thích: "lô to bớt định vị mỗi lượt, nhưng có thể thêm lượt".
- Nên thêm dòng **Tính chất**: "Một lượt: 2⌈b_r/b_b⌉ lần định vị, giảm theo b_b. Số lượt p = ⌈log_K D⌉, tăng khi K = ⌊M/b_b⌋ − 1 giảm." Đây là tính chất sinh viên cần để tự trả lời câu hỏi ở s03-03.

### lec13-s03-02 (mã giả): bỏ "…", tách phần chi phí ra trang riêng
- Viết **đầy đủ** TRỘN-NHIỀU-ĐƯỜNG-THEO-LÔ, tô màu các dòng khác với s02-06:
  ```
  TRỘN-NHIỀU-ĐƯỜNG-THEO-LÔ(L₁, …, L_q; b_b)
    với i ← 1..q: ĐỌC-LÔ(Lᵢ)              ▷ nạp lô đầu
    H ← VUN-HEAP(bản ghi đầu của mỗi Lᵢ)
    trong khi H khác rỗng:
      (t, i) ← LẤY-ĐỈNH(H)
      thêm t vào lô ra; lô ra đầy (b_b khối): ghi liền một lần
      nếu lô của Lᵢ hết và Lᵢ còn khối: ĐỌC-LÔ(Lᵢ)   ▷ nạp lô kế
      nếu Lᵢ còn bản ghi: ĐẨY-VÀO(H, bản ghi kế của Lᵢ)
    ghi lô ra cuối nếu còn bản ghi
  ```
- Sửa chú thích "nạp khối đầu" và "nạp khối kế tiếp" thành "nạp **lô** đầu" và "nạp **lô** kế tiếp". Chữ "khối" ở đây mâu thuẫn với chính tên ĐỌC-LÔ.
- Chuyển công thức S và phép tính 1 288 ms sang một trang **"Chi phí: trộn theo lô"** đặt *sau* ví dụ chạy tay. Trên trang đó, gắn nhãn đủ ba phần: (1) tạo đoạn, (2) số lô mỗi lượt, (3) **2p − 1 = đọc và ghi ở p − 1 lượt, lượt cuối chỉ đọc**. Viết thêm dòng truyền b_r(2p + 1) = 400·5 = 2 000 để sinh viên biết số 2 000 đến từ đâu.

### Trang mới sau lec13-s03-02: ví dụ chạy tay trộn theo lô (đang thiếu)
- **Dữ liệu:** dùng lại 12 bản ghi quen thuộc, mỗi khối một bản ghi, **M = 6, b_b = 2**, nên K = ⌊6/2⌋ − 1 = 2. TẠO-ĐOẠN cho 2 đoạn 6 khối: L₁ = [a19, b14, c33, d31, e16, g24] và L₂ = [a14, d7, d21, m3, p2, r16].
- **Hình:**
  - Hàng trên: hai đoạn trên đĩa, mỗi đoạn chia thành 3 lô 2 ô.
  - Giữa: bộ nhớ 6 ô gồm lô L₁, lô L₂ và lô ra.
  - Dưới: dãy đã xuất và **bộ đếm định vị**.
- **Lượt bấm:**
  1. Nạp {a19, b14} và {a14, d7}. Đếm 2.
  2. Xuất a14, a19, b14. Lô L₁ hết, nạp {c33, d31}. Đếm 3.
  3. Xuất c33, d7. Lô L₂ hết, nạp {d21, m3}. Đếm 4.
  4. Xuất d21, d31. Nạp {e16, g24}. Đếm 5.
  5. Xuất e16, g24, m3. Nạp {p2, r16}. Đếm 6.
  6. Xuất p2, r16.
- **Kết luận trên trang:** "Lượt trộn: 6 lần định vị, b_b = 1 cần 12. Đầu ra trùng với s02-05." Ví dụ nối thẳng về mạch 2 và cho thấy tận mắt rằng mỗi lô chỉ tốn một lần định vị.

### lec13-s03-03 / lec13-s03-04 (chọn b_b): giải thích chữ "đếm" và nêu quy tắc chọn
- Câu hỏi ở s03-03 rất tốt, nên giữ. Bổ sung gợi ý: "So K với D = 16".
- Ở s03-04, thêm một hàng lời giải: "b_b = 1: 400 lô × 1 = 400; b_b = 2: 200 lô × **3** = 600 lần định vị cho các lượt trộn. Mỗi lượt giảm nửa, nhưng số lần đọc ghi tăng từ 1 lên 3."
- **Giải thích chữ "đếm":** đoạn dài 25 khối không chia hết cho 2, nên mỗi đoạn cần 13 lô (lô cuối chỉ có 1 khối) chứ không phải 12,5. Đếm thật ra 642 lần định vị, công thức cho 632. Cách trình bày đề xuất: trên mỗi cột "đếm", vẽ thêm một **vạch rỗng** ở giá trị công thức (2 728; 1 528; 1 748; 1 888 ms), chú thích "vạch: công thức (giả thiết chia hết); cột: đếm thật".
- **Quy tắc chọn:** "Với mỗi p, chọn b_b lớn nhất sao cho K^p ≥ D. p = 2 cần K ≥ 4, tức ⌊25/b_b⌋ ≥ 5, nên b_b ≤ 5." Hiện quy tắc này chỉ có ở s06-04. Trong biểu đồ có thể tô nền theo nhóm p (p = 1, p = 2, p ≥ 3) để thấy b_b = 5 là cột phải nhất của nhóm p = 2.
- Có thể cho các cột hiện dần (1 → 2 → 4, 5 → 6, 8) để lời giải đi cùng nhịp với câu hỏi.

### Trang mới trước lec13-s03-05: bài toán, tính chất và ý tưởng của chọn thay thế (đang thiếu)
- **Bài toán:** "Số lượt phụ thuộc vào D. TẠO-ĐOẠN cho đoạn đúng M khối. Có cách nào cho đoạn dài hơn bộ nhớ không?"
- **Ví dụ mở đầu:** dùng chính s01-06 với M = 3. Ngay khi xuất a19, chỗ trống được lấp bằng c33. Vì c33 ≥ a19, c33 vẫn nối được vào đoạn đang ghi.
- **Tính chất (chứng minh một dòng):** đoạn đang ghi vẫn sắp được sau khi thêm y khi và chỉ khi y lớn hơn hoặc bằng bản ghi cuối của đoạn.
- **Ý tưởng:** "Xuất bản ghi nhỏ nhất ngay, đọc bản ghi mới vào chỗ trống. Bản ghi mới không nhỏ hơn bản ghi vừa xuất thì vào đoạn này, nhỏ hơn thì để dành cho đoạn sau."
- **Hình:** băng đầu ra đang ghi "… a19 |", phía trên có hai bản ghi mới. Mũi tên liền từ c33 kèm nhãn "≥ a19 → vào đoạn này". Mũi tên đứt từ b14 kèm nhãn "< → để dành E". Giữ đúng nét liền/đứt như ở s03-06 để hai hình khớp nhau.

### lec13-s03-05 (mã giả chọn thay thế)
- Chuyển công thức p = ⌈log_K D⌉ sang trang tổng kết cuối mạch. Ghi rõ chiều: "(1) lô: K giảm ⇒ p có thể tăng; (2) chọn thay thế: D giảm ⇒ p có thể giảm".
- Thêm "thêm đoạn vào L; trả L" để CHỌN-THAY-THẾ có cùng giao diện với TẠO-ĐOẠN. Dòng "SẮP-XẾP-NGOÀI: CHỌN-THAY-THẾ thay TẠO-ĐOẠN" khi đó mới gọi lại được đúng nghĩa.
- "ghi x vào cuối đoạn" cần nói rõ là ghi qua khối ra (hoặc lô ra). Chi tiết này liên quan tới số lần định vị (xem mục C).

### lec13-s03-06 / lec13-s03-07 (chạy tay): tốt, cần vài sửa nhỏ
- Điểm mạnh: hiện dần từng hàng. Dải "m = 3 chỗ" H/E là cách trực quan rất hay cho bất biến |H| + |E| = m.
- **Thêm cột "cuối đoạn"** ghi bản ghi x vừa xuất. Mỗi lần "nhận" hay "để dành", sinh viên so y với x ngay trên cùng hàng, và cột này cũng chính là đại lượng trong bất biến ở s03-08.
- **Thêm hàng chuyển đoạn tường minh** "6′ mở đoạn 2: H ← E = {b14, d21, m3}" và "10′ mở đoạn 3: H ← {a14, d7}". Hiện tại hàng ⑦ đã là H = {d21, m3, p2}, nên bước đổ E thành H bị khuất.
- Ở s03-07, nhãn "mở đoạn mới" bị lặp ở cả hàng ⑥ và ⑦. Hàng ⑩ ghi "hết đầu vào" nhưng việc mở đoạn mới thực ra xảy ra ngay sau hàng ⑩, còn nhãn lại đặt ở hàng ⑪. Nên mỗi lần mở đoạn chỉ gắn nhãn một lần, đúng tại hàng 6′ và 10′.
- Câu "Đọc, ghi mỗi khối một lần" nên chuyển xuống trang chi phí, sau trang tính đúng.

### lec13-s03-08 (tính đúng): khung lập luận và trường hợp xấu nhất
- Viết lại theo khung **khởi tạo / duy trì / kết thúc** như s02-09:
  - *Khởi tạo:* đoạn rỗng.
  - *Duy trì:* chỉ xuất phần tử nhỏ nhất của H, và chỉ nhận y lớn hơn hoặc bằng x, nên mọi phần tử của H vẫn lớn hơn hoặc bằng bản ghi cuối.
  - *Kết thúc:* H rỗng thì đóng đoạn. Đoạn đã sắp.
- Viết đủ lập luận cho (b): "Mỗi lần xuất thêm nhiều nhất 1 bản ghi vào E. Đoạn chỉ đóng khi |E| = m, nên cần ít nhất m lần xuất."
- **Thêm trường hợp xấu nhất:** đầu vào sắp ngược (r16, p2, m3, g24, …, a14). Mọi bản ghi mới đều phải để dành, nên các đoạn dài đúng m = 3, tức 4 đoạn, không hơn TẠO-ĐOẠN. Nên vẽ một dải nhỏ cho thấy toàn mũi tên "để dành". Như vậy trang có đủ tốt nhất (1 đoạn), xấu nhất (đoạn dài m) và trung bình (2m, ở trang sau).

### lec13-s03-09 (xe ủi tuyết): hình chưa tự kể được, cần hiện dần
Hình hiện là một hình tĩnh, sinh viên không đọc ra được lập luận. Đề xuất 4 lượt bấm trên cùng hình:
1. **Vòng tròn là trục khóa** (từ a tới z rồi quay lại). Mỗi bông tuyết là một bản ghi đang ở trong bộ nhớ. Tổng lượng tuyết trên vòng luôn bằng m.
2. **Xe là khóa vừa xuất.** Tuyết rơi trước xe sẽ bị ủi trong vòng này, tức "nhận". Tuyết rơi sau xe phải đợi vòng sau, tức "để dành". Vì khóa ngẫu nhiên nên tuyết rơi đều khắp vòng.
3. **Trạng thái ổn định:** ngay sau xe tuyết vừa bị ủi nên dày 0. Ngay trước xe tuyết đã tích suốt một vòng nên dày nhất. Do đó lớp tuyết là một hình nêm tam giác có diện tích m.
4. **Duỗi thẳng một vòng:** trong một vòng, xe ủi hết tuyết rơi suốt vòng ấy ở mọi điểm, tức cả hình chữ nhật. Diện tích hình chữ nhật gấp đôi tam giác, nên một đoạn có 2m bản ghi.

Bổ sung một bảng so sánh với M = 3, theo cùng mô hình chi phí như s02-11:

| | D | p | Truyền | Định vị | ms |
|---|---|---|---|---|---|
| TẠO-ĐOẠN | 134 | 8 | 6 800 | 6 268 | 25 752 |
| Chọn thay thế (đoạn 2M) | 67 | 7 | 6 000 | 2·67 + 400·13 = 5 334 | 21 936 |

Sinh viên khi đó thấy lợi ích đo bằng thời gian, không chỉ bằng số lần truyền. Nên kèm một dòng giả thiết (xem mục C).

### Trang mới: cài đặt (đang thiếu)
- **Lô:** lô cuối của đoạn có thể ngắn hơn b_b (giải thích "đếm"). Lô ra ghi liền một lần định vị. Chuyển từ lượt này sang lượt sau thì đoạn mới dài K·(độ dài cũ).
- **Chọn thay thế:**
  - Heap không thể chiếm trọn M khối vì cần ít nhất 1 khối vào và 1 khối ra, nên thực tế m ≈ (M − 2)·f_r.
  - Đọc vào và ghi ra xen kẽ nhau. Nếu chỉ dùng khối đơn thì mỗi khối tốn một lần định vị, nên phải đọc và ghi theo lô.
  - Không cần mảng E riêng: giữ E ngay trong mảng heap với khóa (số đoạn, A).
  - Khóa trùng xử lý như s02-08.

### Trang mới: ứng dụng thực tế (đang thiếu)
- **Đọc nhiều khối một lần:** cơ chế đọc trước (read-ahead/prefetch) của hệ điều hành và của hệ quản trị CSDL. Kích thước lô chính là tham số "đọc nhiều khối" của bộ thực thi.
- **Chọn thay thế:** kinh điển với băng từ (Knuth §5.4.1). PostgreSQL từng dùng chọn thay thế để tạo đoạn đầu, sau đó thay bằng sắp nhanh trong bộ nhớ vì sắp nhanh tận dụng bộ đệm CPU tốt hơn. Đây là một ví dụ đáng giá về chuyện "ít lần I/O hơn chưa chắc nhanh hơn", nối thẳng với s07-05 (flash).

### Trang mới: bài tập cuối mạch (đang thiếu)
- **(a)** Chạy chọn thay thế với m = 3 trên 12 bản ghi động vật của Bài tập 13.2 (s02-12). Đáp án: 3 đoạn dài 7, 3, 2: [emu … zebra], [hyena, lion, meerkat], [baboon, hornbill]. So với TẠO-ĐOẠN là 4 đoạn.
- **(b)** Bảng đăng ký học, M = 10: chọn b_b. Bài này nối với câu tự kiểm tra ở s06-05.
- Đưa Bài 13.6 về đây thay cho vị trí hiện tại ở s06-04.

---

## Ghi chú: giả thiết và số liệu cần kiểm lại

- **A. Văn bản mô tả hình không khớp với ảnh (lec13-s03-04):** mô tả hình trong `mach.md` ghi p = 3 cho b_b = 8 và có "vạch đứt ngang ở 1 848 ms". Ảnh ghi p = 4, và kết quả này đúng: K = ⌊25/8⌋ − 1 = 2, ⌈log₂16⌉ = 4. Ảnh cũng không có vạch đứt. Nên sửa phần mô tả hình (dùng cho trợ năng) cho khớp với ảnh.
- **B. Giả thiết "độ dài đoạn chia hết cho b_b" (lec13-s03-02):** giả thiết này mâu thuẫn ngay với ví dụ b_b = 2, 4, 6, 8 ở s03-04 mà không có lời giải thích nào. Xem đề xuất ở s03-04.
- **C. m = M·f_r với M = 3 (lec13-s03-05, s03-09):** khi chọn thay thế vừa đọc vừa ghi, cần ít nhất một khối vào và một khối ra. Với M = 3 thì heap chỉ còn khoảng 1 khối (25 bản ghi), nên đoạn trung bình khoảng 2 khối và D ≈ 200, *nhiều hơn* 134 của TẠO-ĐOẠN. Con số "67 đoạn, 7 lượt" vì thế chỉ đúng nếu bỏ qua khối vào/ra. Nên ghi rõ giả thiết, hoặc minh họa với M lớn hơn (ví dụ M = 25: heap 23 khối, đoạn khoảng 46 khối, D = 9).
- **D. Ký hiệu (lec13-s03-02):** viết lẫn L₁ và L[q]. Nên thống nhất là L_q.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 6 |
