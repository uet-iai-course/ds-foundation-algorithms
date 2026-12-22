# Nhận xét của Claude CLI (thay Codex): mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `7f41a9d` cộng thay đổi chưa commit; 11 trang (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Khối đệm cho mỗi đoạn và chọn thay thế" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa, mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế" (lec13-s03-00 → lec13-s03-10)

**Tóm tắt:** vòng này làm tốt các sửa nhỏ: s03-03 đã đủ công thức và dòng kiểm, s03-05 đã sắp lại theo thứ tự bài toán → ý tưởng. Ba đề xuất ưu tiên cao của lần trước thì vẫn chưa làm:
- số lần định vị và số ms của chọn thay thế,
- trường hợp xấu nhất và dòng |H| + |E| = m ở s03-08,
- lý do "dọn 2m" ở xe ủi tuyết.

Số 2 768 ms ở s03-04 vẫn chưa giải thích được từ trang.

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ của 11 trang, cộng với những gì mạch 1–2 đã dạy.*

### 1. Ý đồ của phần này

Mạch 2 cho biết sắp bảng đăng ký học mất 1 848 ms khi M = 25 và 25 752 ms khi M = 3. Phần lớn thời gian đó là định vị. Mạch 3 đưa ra hai cải tiến:
- **Lô:** mỗi đoạn được cấp b_b khối liền nhau, nên một lần định vị đọc hay ghi được b_b khối. Đổi lại, số đường K giảm nên có thể thêm lượt trộn. Vì vậy phải chọn b_b.
- **Chọn thay thế:** tạo đoạn dài hơn bộ nhớ, nên số đoạn D giảm và có thể bớt lượt.

Mạch đi theo thứ tự: ý tưởng lô (s03-01) → mã giả (s03-02) → câu hỏi và lời giải chọn b_b (s03-03, s03-04) → bài toán, ý tưởng và mã giả chọn thay thế (s03-05) → chạy tay (s03-06, s03-07) → tính đúng (s03-08) → đoạn trung bình 2M (s03-09) → bài tập (s03-10).

Tôi kể lại được ý đồ này. Còn hai chỗ hụt:
- *Vì sao định vị là vấn đề:* mạch 3 không có con số nào, kiểu "định vị chiếm 1 728 trong 1 848 ms". Tôi phải nhớ lại s02-11. Đây là chỗ hụt nhẹ (lec13-s03-00).
- *Hai cải tiến có dùng chung được không:* chọn thay thế xuất một bản ghi, đọc một bản ghi, xen kẽ. Nó có làm mất cái lợi định vị mà nửa đầu vừa giành được không? Nó có nhanh hơn TẠO-ĐOẠN tính bằng ms không? Hai câu này **không rút ra được từ trang chiếu (lec13-s03-07, lec13-s03-09)**.

### 2. Các phương pháp

**a) Trộn nhiều đường theo lô (s03-01, s03-02)**
- *Ý tưởng:* mỗi lần định vị đọc hay ghi luôn b_b khối liền nhau của một đoạn.
- *Từng bước:* tôi kể lại được trọn vẹn.
  - Bộ nhớ chia thành ⌊M/b_b⌋ lô: một lô ra, còn lại mỗi lô gắn với một đoạn.
  - ĐỌC-LÔ nạp lô đầu của mỗi đoạn, rồi vun heap từ bản ghi đầu của mỗi đoạn.
  - Lặp lại: lấy bản ghi nhỏ nhất bỏ vào lô ra. Lô ra đủ b_b khối thì ghi liền.
  - Lô của Lᵢ hết mà Lᵢ còn khối thì gọi lại ĐỌC-LÔ. Lᵢ còn bản ghi thì đẩy bản ghi kế vào heap.
  - Dòng chú thích mới "Chữ đậm: khác trộn nhiều đường từng khối" cho tôi biết đúng những dòng nào đã đổi. Lần trước tôi chỉ đoán được.
- *Vì sao giải được vấn đề:* hình s03-01 cho thấy số lô mỗi lượt giảm từ 400 xuống 80.
- *Khác mạch 2:* mỗi đoạn có b_b khối thay vì 1, nên K giảm từ 24 xuống 4. Dòng p = ⌈log₄16⌉ = 2 nay cho thấy ngay vì sao p tăng lên 2.

**b) Chọn b_b (s03-03, s03-04)**
- Tôi kể lại được phần lập luận:
  - b_b = 2 cho K = 11 < 16, nên thêm một lượt và chậm hơn.
  - Trong nhóm p = 2, b_b càng lớn càng ít định vị: 2 768 → 1 984 → 1 600 → 1 288.
  - b_b = 5 là giá trị lớn nhất còn K = 4 (4² = 16 ≥ D), nên nhanh nhất.
- Dòng kiểm mới ở s03-03 (S = 32 + 400·1 = 432; T = 1 200·0,1 + 432·4 = 1 848 ms) cho tôi kiểm công thức với số đã biết ở s02-11. Tốt.
- Con số **2 768 ms** thì không khớp:
  - Dùng chính công thức S vừa học ở s03-03, tôi tính được 32 + 200·3 = 632 lần định vị, tức 2 728 ms.
  - Trang ghi "2 768 (số đếm)", chú giải ghi "đếm: lô cuối ngắn".
  - Tôi đoán được đoạn dài 25 khối, b_b = 2 không chia hết 25, nên trái giả thiết ở s03-02. Nhưng lô nào ngắn, thêm mấy lần định vị, vì sao b_b = 5 không cần "số đếm": cả ba điều **không rút ra được từ trang chiếu (lec13-s03-04)**.

**c) Chọn thay thế (s03-05 → s03-07)**
- *Bài toán:* TẠO-ĐOẠN với M = 3 cho 134 đoạn, 8 lượt. Nay dòng này đứng đầu, trước ý tưởng. Đúng thứ tự.
- *Ý tưởng:* bản ghi đọc vào không nhỏ hơn bản ghi vừa xuất thì nối được vào đoạn hiện tại.
  - Câu ý tưởng vẫn thiếu vế "nhỏ hơn thì để dành cho đoạn sau". Tôi phải đọc mã giả mới thấy.
- *Từng bước:*
  - Đổ m bản ghi đầu vào heap H; kho để dành E rỗng.
  - Mỗi bước: xuất bản ghi nhỏ nhất của H vào cuối đoạn, rồi đọc bản ghi y. y không nhỏ hơn bản ghi vừa xuất thì vào H, nhỏ hơn thì vào E.
  - H rỗng mà E còn: đóng đoạn, lấy E làm H mới, mở đoạn mới.
  - Hai trang chạy tay theo dõi được từng hàng. Dải "m = 3 chỗ" cho thấy H co lại thì E lớn lên. Vạch mảnh giữa hàng 6/7 và 10/11 trùng với lúc "H ← E". Ô viền đứt "hết đầu vào" rất rõ.
  - Hàng 0 có H = {a19, d31, g24}, nhưng dải đầu vào bắt đầu từ c33. Tôi phải nhớ đầu vào g24, a19, d31… ở s01-06. Hụt nhẹ.
  - Trang ghi "m = 3" mà không nhắc f_r = 1. Hụt nhẹ (lec13-s03-06).
- *Vì sao giải được vấn đề:* ra 3 đoạn dài 6, 4, 2, so với 4 đoạn dài 3 của TẠO-ĐOẠN. Với K = 2 thì số lượt không đổi; trang nói thẳng điều này. Tốt.
- *Khác TẠO-ĐOẠN:* TẠO-ĐOẠN đọc M khối, sắp, rồi ghi liền. Chọn thay thế đọc và ghi xen kẽ từng bản ghi.
  - Theo mô hình s02-10, mỗi khối đọc hay ghi xen kẽ tốn một lần định vị. Trang chỉ ghi "Đọc, ghi mỗi khối một lần".
  - Vì vậy tôi không biết chọn thay thế lợi hay hại về thời gian: **không rút ra được từ trang chiếu (lec13-s03-07)**.

**d) Tính đúng (s03-08)**
- (a) Đoạn đã sắp: kể lại được.
- (b) Đoạn không cuối có ít nhất m bản ghi: kể lại được nửa đầu (bản ghi chỉ rời H khi được xuất).
  - Còn thiếu lý do mọi đoạn đều *mở* với |H| = m: khi còn đầu vào thì |H| + |E| = m.
  - Tôi chỉ suy được điều này từ dải "E E E" ở hàng 6 trang s03-06. Trang s03-08 không nhắc tới.
- (c) Đầu vào đã sắp: tốt nhất, kể lại được.
- Trường hợp xấu nhất (đầu vào sắp ngược thì mọi đoạn dài đúng m, như TẠO-ĐOẠN): **không rút ra được từ trang chiếu (lec13-s03-08)**.

**e) Xe ủi tuyết (s03-09)**
- Nay tôi kể được:
  - Vòng tròn là trục khóa, xe là bản ghi vừa xuất, một vòng là một đoạn.
  - Tuyết là m bản ghi. Ngay sau xe dày 0, ngay trước xe dày nhất, nên lớp tuyết là một nêm.
  - Nêm bằng nửa hình chữ nhật, nên "mỗi vòng dọn 2m".
- Nhãn sai "tuyết: bản ghi ở H" đã được sửa thành "tuyết: m bản ghi".
- Vẫn **không rút ra được từ trang chiếu (lec13-s03-09)**:
  1. *Ranh giới giữa "trước xe" và "sau xe" trên một vòng tròn:* đi đủ một vòng thì điểm nào cũng vừa ở trước xe vừa ở sau xe. Hình không có mốc "khóa nhỏ nhất, chỗ đoạn bắt đầu". Vì vậy tôi không biết phần tuyết nào là H, phần nào là E.
  2. *Vì sao trong một vòng xe dọn được cả hình chữ nhật, tức gấp đôi lượng tuyết đang có:* nhãn "dọn trọn một vòng" quá cô đọng. Mắt xích còn thiếu: cứ xuất một bản ghi thì đọc vào một bản ghi, nên trong lúc xe chạy một vòng, tuyết rơi thêm đúng m nữa.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| K = ⌊M/b_b⌋ − 1 (s03-01) | Số lô bộ nhớ chứa được, trừ một lô ra, là số đoạn trộn cùng lúc | Đủ |
| b_b = 5: K = 4 < 16, p = ⌈log₄16⌉ = 2 (s03-01) | K nhỏ hơn D thì phải thêm lượt; số lượt là logarit cơ số K của D | Đủ (đã sửa) |
| S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p − 1) (s03-03) | (1) mỗi đoạn đầu đọc một lần, ghi một lần, khối liền; (2) mỗi lô định vị 2p − 1 lần | Vì sao là 2p − 1 phải nhớ s02-10 (p − 1 lượt đọc và ghi, lượt cuối chỉ đọc). Chấp nhận được |
| b = b_r(2p + 1); S = 432; T = 1 848 ms (s03-03) | Tổng lần truyền; kiểm công thức với b_b = 1 | Đủ (mới) |
| b = 400(2·2 + 1) = 2 000; S = 32 + 80·3 = 272; 1 288 ms (s03-04) | b_b = 5: 80 lô mỗi lượt, 3 lần mỗi lô | Đủ. Phép 200 + 272·4 phải tự tính |
| 2 768 (số đếm) (s03-04) | Thời gian khi đếm từng lô | **Không rút ra được (lec13-s03-04)**: công thức cho 2 728 |
| p = ⌈log_K D⌉, (1) lô, (2) chọn thay thế (s03-05) | Lô tác động vào K, chọn thay thế tác động vào D | Không ghi chiều tác động (K giảm, D giảm). Suy được nhờ s03-01 |
| m = M·f_r (s03-05) | Heap dùng hết M khối | Không nói khối vào, khối ra nằm ở đâu. s03-06 không nhắc f_r = 1 |
| O(n_r log m) (s03-07) | Mỗi bản ghi vào heap và ra heap một lần | **Thiếu số lần định vị (lec13-s03-07)** |
| 2M khối, tức 2m bản ghi (s03-09) | Tuyết m bằng nêm, nêm bằng nửa chữ nhật, xe dọn cả chữ nhật | **Thiếu lý do xe dọn cả chữ nhật và ranh giới H/E (lec13-s03-09)** |
| 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền (s03-09) | ⌈400/6⌉ = 67; ⌈log₂67⌉ = 7; 400·15 so với 400·17 | **Thiếu định vị và ms (lec13-s03-09)**, nên không biết có nhanh hơn không |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 1. s03-08 thành "Tính đúng và chi phí": thêm xấu nhất, \|H\| + \|E\| = m, dời dòng chi phí từ s03-07 sang | **Chưa làm** | s03-08 giữ nguyên ba hàng và vẫn trống quá nửa trang. Dòng chi phí vẫn ở cuối s03-07 |
| 2. s03-09 so bằng ms (M = 3 và M = 25) | **Chưa làm** | Vẫn chỉ đếm lần truyền. Cái bẫy mà s07-13 cảnh báo vẫn còn ngay trong mạch này |
| 3. s03-09 sửa nhãn tuyết, thêm hai câu lý do | **Làm một phần** | Nhãn sai đã thành "tuyết: m bản ghi", hết mâu thuẫn. Có "dày 0", "dày nhất", "dày theo thời gian" nên thấy được hình nêm. Chưa có câu "tuyết rơi bằng tốc độ dọn" và chưa có ranh giới H/E |
| 4. s03-03 khôi phục nhãn 2p − 1, thêm b, thêm dòng kiểm | **Đã làm, tốt** | Đủ cả ba. Dòng "b_b = 1: K = 24, p = 1, 1 848 ms" nay lặp với dòng T; có thể rút thành "b_b = 1: K = 24 ≥ D, p = 1" |
| 5. s03-04 giải thích "số đếm" bằng số, thống nhất chữ | **Làm một phần** | Có b = 400(2·2 + 1). Chưa giải thích "số đếm". Chữ vẫn chưa thống nhất: "(số đếm)", "đếm: lô cuối ngắn", "số đếm" |
| 6. s03-05 sắp lại theo bài toán → ý tưởng, đổi cột | **Đã làm, tốt** | Chữ bên trái, mã bên phải; "134 đoạn, 8 lượt" đứng đầu. Còn thiếu vế "để dành", chiều tác động của nhãn p, ghi chú khối vào/ra |
| 7. s03-02 chú thích chữ đậm, sửa khung mã | **Làm một phần** | Có chú thích, có in đậm "thêm t vào lô ra". Chưa sửa lề: tên hàm sát mép trái ở s03-02 và s03-05, "Lᵢ" chạm mép phải ở s03-02, "▷ xuất" chạm mép phải ở s03-05. Còn L[q]. Còn thiếu vế "không chia hết: lô cuối ngắn" |
| Sửa nhỏ s03-00: nêu vấn đề bằng số | Chưa làm | |
| Sửa nhỏ s03-01: p = ⌈log₄16⌉ | **Đã làm** | |
| Sửa nhỏ: "đoạn 1 dài 2m" | **Đã làm** (ở s03-06) | "Đoạn 1 dài 6 bản ghi, gấp đôi m = 3". s03-09 chưa trỏ ngược lại dòng này |

**Tóm lại:** các sửa nhỏ, rẻ đã được làm và làm tốt. Ba đề xuất ưu tiên cao (1, 2, 3) gần như chưa được đụng tới. Đó cũng là ba chỗ sinh viên vẫn không kể lại được: chọn thay thế tốn bao nhiêu định vị, trường hợp xấu nhất, và vì sao trung bình là 2M.

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính (sắp xếp–trộn) đã đi đủ vòng ở mạch 2. Cả hai nội dung của mạch 3 là **cải tiến**, nên chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.
- Chạy tay, tính đúng và trung bình của chọn thay thế là phần vượt vòng rút gọn.
- Phần vượt này có lý do: mục tiêu "giải thích chọn thay thế" ở s01-03, và dòng "đoạn trừ đoạn cuối ≥ M khối; trung bình 2M" ở bảng tổng kết s06-01.
- Nên giữ, nhưng đã có trang tính đúng thì phải đủ: bất biến → chi phí → tốt nhất, xấu nhất, trung bình.

| Bước | Trộn theo lô | Chọn thay thế |
|---|---|---|
| Bài toán, động cơ | s03-00 chỉ ghi "bớt lần định vị", không có số (lệch nhẹ) | s03-05 "134 đoạn, 8 lượt", nay đứng trước ý tưởng ✓ |
| Ý tưởng | s03-01 ✓, kèm tính chất đánh đổi K và p ✓ | s03-05 ✓, thiếu vế "để dành" |
| Mã giả, hàm con có tên, gọi lại | s03-02 ✓: ĐỌC-LÔ được gọi lại; chú thích chữ đậm | s03-05 ✓: VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO; "CHỌN-THAY-THẾ thay TẠO-ĐOẠN" |
| Chạy tay ngay sau mã giả, hiện dần | Không có, chấp nhận được với vòng rút gọn | s03-06, s03-07 ✓, mỗi trang 6 lượt bấm |
| Độ phức tạp | s03-03 ✓ (S, b, dòng kiểm), s03-04 ✓ (chưa giải thích "số đếm") | s03-07: truyền và phép so ✓; **thiếu định vị** ✗ |
| Đánh giá thêm | — | Bất biến s03-08 đứng **sau** độ phức tạp s03-07 (lệch thứ tự). Có tốt nhất (c), trung bình (s03-09); **thiếu xấu nhất** ✗ |
| Bài tập cuối mạch | s03-10 ✓ (13.6) | s03-10 ✓ (13.3) |

Các chỗ lệch cụ thể:
- **lec13-s03-00 / lec13-s03-01:** thiếu bước bài toán nói bằng số cho lô (định vị chiếm 1 728 trong 1 848 ms).
- **lec13-s03-07 → lec13-s03-08:** chi phí đứng trước bất biến.
- **lec13-s03-07, lec13-s03-09:** chi phí chọn thay thế không tính định vị, trong khi định vị là thước đo chính của mạch. Đây là chỗ lệch nặng nhất về nội dung.
- **lec13-s03-08:** thiếu trường hợp xấu nhất.
- **lec13-s03-04:** "lô cuối ngắn" là một điểm cài đặt nhưng không được nêu ra. Nó làm số trên hình lệch khỏi công thức.
- **Fragment:** chỉ có ở s03-06, s03-07, ngay sau listing s03-05 ✓. **Ứng dụng:** không lặp lại ✓.

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây **không thêm trang**: mạch vẫn 11 trang, cả bài vẫn 72. Không thêm fragment nào ngoài s03-06, s03-07.

### Đề xuất 1 (ưu tiên cao, nhắc lại): lec13-s03-08 thành "Tính đúng và chi phí: chọn thay thế"

Trang này đang trống quá nửa. Dời dòng "Đọc, ghi mỗi khối một lần; heap O(n_r log m)" từ s03-07 sang đây. Việc này sửa luôn chỗ lệch thứ tự bất biến → chi phí. Trang tĩnh, không fragment:

- **Bất biến:** mọi bản ghi trong H không nhỏ hơn bản ghi cuối của đoạn đang ghi. Khi còn đầu vào thì |H| + |E| = m (dải "m = 3 chỗ" ở s03-06).

| | Khẳng định | Vì sao |
|---|---|---|
| (a) | đoạn đã sắp | xuất nhỏ nhất của H; chỉ nhận y khi y.A ≥ x.A |
| (b) | đoạn không cuối có ≥ m bản ghi | \|H\| + \|E\| = m, nên đoạn mở với \|H\| = m; bản ghi chỉ rời H khi được xuất vào đoạn |
| (c) tốt nhất | đầu vào đã sắp | E luôn rỗng: một đoạn, không cần trộn |
| (d) xấu nhất | đầu vào sắp ngược | mọi y đều vào E: mọi đoạn dài đúng m. Ví dụ r16, p2, m3, g24, e16, d31, d21, d7, c33, b14, a19, a14 cho 4 đoạn dài 3, như TẠO-ĐOẠN |

- **Chi phí, một dòng:** "Truyền 2b_r như TẠO-ĐOẠN. Định vị 2b_r vì đọc và ghi xen kẽ từng khối (TẠO-ĐOẠN: 2⌈b_r/M⌉). Heap: O(n_r log m) phép so."
- **Hình nhỏ tùy chọn** dưới hàng (d): dải 12 ô đầu vào sắp ngược, bên dưới là bốn đoạn viền đậm dài 3. Cạnh đó là dải "m = 3 chỗ" chuyển ngay H H H → H H E → H E E → E E E. Chú thích: "mọi bản ghi đọc vào đều để dành".

Sinh viên khi đó thấy đủ tốt nhất (c), xấu nhất (d), trung bình (s03-09). Họ cũng thấy cái giá của chọn thay thế ngay cạnh cái lợi.

### Đề xuất 2 (ưu tiên cao, nhắc lại): lec13-s03-09 so bằng ms, nối hai nửa mạch

Thay dòng "M = 3, đoạn 2M: 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền" bằng hai dòng:
- "M = 3: 67 đoạn, 7 lượt; 6 000 truyền, 800 + 400·13 = 6 000 định vị: **24 600 ms** (TẠO-ĐOẠN: 25 752 ms)."
- "M = 25: 8 đoạn, vẫn 1 lượt; định vị 432 → 1 200: **4 920 so với 1 848 ms**. Đoạn dài chỉ lợi khi bớt được lượt."

Có thể thêm một vế nối với nửa đầu: "dùng lô vào, lô ra b_b khối thì heap còn M − 2b_b khối". Câu này trả lời câu hỏi "hai cải tiến có dùng chung được không" mà tiêu đề mạch gợi ra.

### Đề xuất 3 (ưu tiên cao): lec13-s03-09 vẽ ranh giới H/E và nói lý do "dọn 2m"

- **Hình tròn:**
  - Thêm một vạch bán kính đậm, cố định trên vòng, nhãn "khóa nhỏ nhất: đầu mỗi đoạn". Xe qua vạch này là mở đoạn mới.
  - Tô lại lớp tuyết theo màu của dải "m chỗ" ở s03-06:
    - Đoạn tuyết từ xe chạy *tới* vạch (phía trước xe) tô **trắng viền đậm, nhãn "H: đoạn này"**.
    - Đoạn tuyết từ vạch chạy *tới* xe (phía sau xe) tô **xám, nhãn "E: để dành"**.
  - Nhãn tổng: "tuyết = H + E = m bản ghi".
  - Ranh giới H/E khi đó nằm ngay trên hình, và trùng màu với ví dụ chạy tay.
- **Dưới hình duỗi thẳng thêm hai dòng:**
  1. "Mỗi lần xuất một bản ghi thì đọc vào một bản ghi: tuyết rơi bằng tốc độ dọn. Khóa ngẫu nhiên thì tuyết rơi đều, nên lớp tuyết là một nêm."
  2. "Khi xe tới, mỗi điểm đã tích tuyết rơi trong trọn một vòng, tức chiều cao chữ nhật. Xe dọn cả chữ nhật = 2 × nêm = 2m bản ghi = 2M khối."
- **Cạnh tiêu đề:** "như đoạn 1 ở s03-06: 6 = 2m".

### Đề xuất 4: lec13-s03-04 làm cho 2 768 tính lại được

- Viết lời giải thành hai vế:
  - "công thức: 32 + 200·3 = 632 định vị → 2 728 ms;
  - đếm đúng (đoạn 25 khối = 13 lô, lô cuối 1 khối; lượt 1 ra đoạn 275 và 125 khối = 138 + 63 lô): 32 + 208 + 201 + 201 = 642 → **2 768 ms**".
- Đổi chú giải "đếm: lô cuối ngắn" thành "số đếm: b_b không chia hết độ dài đoạn thì lô cuối ngắn hơn; lệch công thức ≤ 7%, thứ tự các cột không đổi". Dùng thống nhất chữ "số đếm" ở lời giải, chú giải và dưới cột.
- Tùy chọn: trên mỗi cột "số đếm", vẽ một vạch ngắn rỗng ở giá trị theo công thức: 2 728, 1 936, 1 528, 1 748, 1 888 ms. Chú thích: "vạch: công thức s03-03".
- Dòng b_b = 5 thêm "(K = 4: 4² = 16 ≥ D)" để ngưỡng 5 hiện trên trang.

### Đề xuất 5: lec13-s03-05 hoàn thiện cột chữ

- Câu ý tưởng đủ hai vế: "… không nhỏ hơn bản ghi vừa xuất thì nối vào đoạn hiện tại; **nhỏ hơn thì để dành (E) cho đoạn sau**."
- Nhãn p: "(1) lô: K giảm ⇒ p có thể tăng · (2) chọn thay thế: D giảm ⇒ p có thể giảm".
- "heap giữ m = M·f_r bản ghi (bỏ qua khối vào, ra)".

### Đề xuất 6: lec13-s03-02 và lec13-s03-05 sửa khung mã

- Thêm lề trong cho khung mã:
  - "ĐỌC-LÔ", "SẮP-XẾP-NGOÀI", "TRỘN-NHIỀU-ĐƯỜNG", "CHỌN-THAY-THẾ", "SẮP-XẾP-NGOÀI:" đang sát mép trái.
  - "Lᵢ" (s03-02) và "▷ xuất" (s03-05) đang chạm mép phải.
- Đổi L[q] thành L_q.
- Giả thiết s03-02 thêm vế: "(không chia hết: lô cuối ngắn hơn, xem s03-04)". Vế này nối với chữ "tối đa" trong ĐỌC-LÔ.

### Sửa nhỏ
- **lec13-s03-00:** thêm vấn đề bằng số vào câu dẫn: "M = 25: định vị chiếm 1 728 trong 1 848 ms; M = 3: 134 đoạn, 8 lượt."
- **lec13-s03-03:** rút dòng "b_b = 1: K = 24, p = 1, 1 848 ms" thành "b_b = 1: K = 24 ≥ D, p = 1", vì 1 848 đã có ở dòng T.
- **lec13-s03-06:**
  - Dải đầu vào bắt đầu bằng ba ô gạch chéo g24, a19, d31, nhãn "vun heap", rồi mới đến c33. Dải khi đó đủ 12 ô như s01-06.
  - Câu dẫn viết "m = M·f_r = 3·1 = 3".

---

## Số liệu đã kiểm

- **s03-03:** S = 2·16 + 400·1 = 432; T = 120 + 1 728 = 1 848 ms ✓.
- **s03-04, đếm từng lô:** khớp hình.

  | b_b | K | p | Định vị | Thời gian |
  |---|---|---|---|---|
  | 2 | 11 | 2 | 642 | 2 768 ms |
  | 3 | 7 | 2 | 446 | 1 984 ms |
  | 4 | 5 | 2 | 350 | 1 600 ms |
  | 5 | 4 | 2 | 272 | 1 288 ms |
  | 6 | 3 | 3 | 388 | 1 832 ms |
  | 8 | 2 | 4 | 412 | 2 008 ms |

  - Giá trị theo công thức: 2 728, 1 936, 1 528, 1 288, 1 748, 1 888 ms. Thứ tự các cột không đổi.
  - Chi tiết b_b = 2: 32 + 16·13 + (138 + 63) + (138 + 63) = 642.
- **s03-06, s03-07:** chạy lại CHỌN-THAY-THẾ trên 12 bản ghi, ra đúng [a19, c33, d31, e16, g24, r16], [b14, d21, m3, p2], [a14, d7], và đúng H, E ở từng hàng.
- **s03-09:** ⌈400/6⌉ = 67; ⌈log₂67⌉ = 7; 400·15 = 6 000; 400·17 = 6 800 ✓.
- **Số trong đề xuất:**
  - Chọn thay thế, M = 3: 800 + 5 200 = 6 000 định vị; 600 + 24 000 = 24 600 ms.
  - Chọn thay thế, M = 25: D = 8, p = 1; 1 200 định vị; 120 + 4 800 = 4 920 ms.
  - Đầu vào sắp ngược cho [m3, p2, r16], [d31, e16, g24], [c33, d7, d21], [a14, a19, b14].

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
