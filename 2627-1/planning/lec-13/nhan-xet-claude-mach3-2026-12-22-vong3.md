# Nhận xét của Claude CLI (thay Codex): mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `6c19c1e`; 11 trang (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

## Kể lại như sinh viên

*Chỉ dựa trên ảnh và chữ của 11 trang, cộng với những gì mạch 1–2 đã dạy.*

### 1. Ý đồ của phần này

Ở mạch 2, sắp bảng đăng ký học (400 khối) mất 1 848 ms khi M = 25 và 25 752 ms khi M = 3. Mạch 3 đưa ra hai cải tiến cho sắp xếp–trộn ngoài bộ nhớ:
- **Lô:** mỗi đoạn được cấp một lô b_b khối liền nhau, nên một lần định vị đọc hoặc ghi được b_b khối. Đổi lại, số đường K giảm nên có thể phải thêm lượt trộn. Vì vậy phải chọn b_b.
- **Chọn thay thế:** tạo đoạn dài hơn bộ nhớ (trung bình 2M khối), nên số đoạn D giảm và có thể bớt lượt.

Trình tự của mạch: ý tưởng lô (s03-01) → mã giả (s03-02) → câu hỏi và lời giải chọn b_b (s03-03, s03-04) → mã giả chọn thay thế (s03-05) → chạy tay (s03-06, s03-07) → tính đúng (s03-08) → trung bình 2M (s03-09) → bài tập (s03-10).

Tôi kể lại được ý đồ này. Còn hai chỗ hụt:
- *Vì sao cần bớt định vị:* s03-00 viết "bớt lần định vị", nhưng không trang nào của mạch 3 cho biết định vị chiếm bao nhiêu thời gian (1 728 trong 1 848 ms). Tôi phải nhớ lại s02-11. Hụt nhẹ.
- *Hai cải tiến có hợp nhau không:* chọn thay thế đọc và ghi xen kẽ từng bản ghi. Như vậy nó có làm mất cái lợi về định vị mà nửa đầu vừa giành được không? Điều này **không rút ra được từ trang chiếu (lec13-s03-07, lec13-s03-09)**.

### 2. Các phương pháp

**a) Trộn nhiều đường theo lô (s03-01, s03-02)**
- *Ý tưởng:* mỗi lần định vị thì đọc (hay ghi) luôn b_b khối liền nhau của một đoạn.
- *Từng bước:* lần này tôi kể lại được trọn vẹn từ mã giả, không còn "…".
  - Bộ nhớ chia thành ⌊M/b_b⌋ lô: một lô ra, còn lại mỗi lô gắn với một đoạn.
  - ĐỌC-LÔ nạp lô đầu của mỗi đoạn. Heap giữ bản ghi đầu của mỗi đoạn.
  - Lặp lại: lấy bản ghi nhỏ nhất bỏ vào lô ra. Lô ra đủ b_b khối thì ghi liền một lần.
  - Lô của Lᵢ dùng hết mà Lᵢ còn khối thì gọi lại ĐỌC-LÔ. Lᵢ còn bản ghi thì đẩy bản ghi kế vào heap.
  - Những dòng in đậm là những dòng khác s02-06. Điều này tôi chỉ *đoán* ra, vì trang không có chú thích cho chữ đậm.
- *Vì sao giải được:* số lô mỗi lượt giảm từ 400 xuống 80 (hình s03-01).
- *Khác mạch 2:* mạch 2 cấp một khối cho mỗi đoạn. Ở đây mỗi đoạn có b_b khối, nên K giảm từ 24 xuống 4 và p tăng từ 1 lên 2.

**b) Chọn b_b (s03-03, s03-04)**
- Tôi kể lại được:
  - b_b = 2 cho K = 11 < 16, nên thêm một lượt và chậm hơn b_b = 1.
  - Trong cùng một nhóm p, b_b càng lớn càng nhanh. b_b = 5 là giá trị lớn nhất còn giữ được p = 2, nên nhanh nhất.
  - Cột b_b = 3 mới thêm làm quy luật này hiện rõ: 2 768 → 1 984 → 1 600 → 1 288.
- Vì sao 5 là ngưỡng (cần K ≥ 4 vì 4² = 16): tôi tự suy ra được từ nền chia nhóm theo p.
- Con số **2 768 ms**:
  - Dùng công thức S ở s03-03, tôi tính được 632 lần định vị, tức 2 728 ms.
  - Chú giải chỉ ghi "đếm: lô cuối ngắn", không nói lô nào ngắn, ngắn bao nhiêu, cũng không nói vì sao b_b = 5 thì không cần "số đếm".
  - Vì vậy cách ra 2 768 **không rút ra được từ trang chiếu (lec13-s03-04)**.

**c) Chọn thay thế (s03-05 → s03-07)**
- *Ý tưởng:* bản ghi đọc vào mà không nhỏ hơn bản ghi vừa xuất thì vẫn nối được vào đoạn hiện tại.
  - Câu này nay đứng đầu cột phải, trước công thức p. Tốt hơn bản trước.
  - Câu ý tưởng vẫn thiếu nửa sau: "nhỏ hơn thì để dành cho đoạn sau". Tôi phải đọc trong mã giả mới thấy.
- *Từng bước:*
  - Đổ m bản ghi đầu vào heap H; kho để dành E rỗng.
  - Mỗi bước: xuất bản ghi nhỏ nhất của H vào đoạn, rồi đọc một bản ghi y. y không nhỏ hơn bản ghi vừa xuất thì vào H, nhỏ hơn thì vào E.
  - H rỗng: đóng đoạn, đổ E làm H mới, mở đoạn mới.
  - Hai trang chạy tay theo dõi được từng hàng. Dải "m = 3 chỗ" cho thấy H co lại thì E lớn lên. Vạch mảnh giữa hàng 6–7 và 10–11 cho thấy ranh giới đoạn trùng với lúc "H ← E".
- *Vì sao giải được:* ví dụ cho 3 đoạn dài 6, 4, 2, trong khi TẠO-ĐOẠN cho 4 đoạn dài 3. Với K = 2 thì số lượt không đổi; trang nói rõ điều này.
- *Khác TẠO-ĐOẠN:* TẠO-ĐOẠN đọc M khối, sắp, rồi ghi liền một mạch. Chọn thay thế xuất một bản ghi, đọc một bản ghi, xen kẽ liên tục.
  - Vì đọc ghi xen kẽ, theo mô hình ở s02-10 mỗi khối tốn một lần định vị, mà định vị chính là thước đo của mạch. Tôi không biết như vậy là lợi hay hại về thời gian: **không rút ra được từ trang chiếu (lec13-s03-07, lec13-s03-09)**. Trang chỉ ghi "đọc, ghi mỗi khối một lần".

**d) Tính đúng (s03-08)**
- (a) đoạn đã sắp: kể lại được.
- (b) đoạn không cuối có ít nhất m bản ghi: nay kể lại được gần trọn, vì bản ghi chỉ rời H khi được xuất vào đoạn, và đoạn mở với m bản ghi trong H.
  - Còn hở một mắt xích: vì sao đoạn thứ hai trở đi cũng mở với |H| = m. Lý do là khi còn đầu vào thì |H| + |E| = m. Tôi chỉ đoán được từ dải "E E E" ở hàng 6. Dòng "|H| + |E| = m" của bản trước đã bị bỏ.
- (c) tốt nhất: kể lại được.
- Trường hợp xấu nhất (đầu vào sắp ngược thì mọi đoạn dài đúng m) **không rút ra được từ trang chiếu (lec13-s03-08)**.

**e) Xe ủi tuyết (s03-09)**
- Nay tôi kể được:
  - Vòng tròn là trục khóa, xe là khóa vừa xuất, một vòng là một đoạn.
  - Lượng tuyết là m và tạo thành một nêm bằng nửa hình chữ nhật, nên mỗi vòng dọn 2m.
- Vẫn **không rút ra được từ trang chiếu (lec13-s03-09)**:
  - Vì sao lớp tuyết có hình nêm. Lý do: khóa ngẫu nhiên nên bản ghi rơi đều, và tuyết dày theo thời gian kể từ lúc xe đi qua.
  - Vì sao trong một vòng xe dọn được cả hình chữ nhật. Lý do: xe dọn cả tuyết có sẵn lẫn tuyết rơi trước mặt nó trong vòng đó.
- **Nhãn mâu thuẫn:** "tuyết: bản ghi ở H", nhưng "sau xe: để dành" là E. Tuyết sau xe vì thế không thể ở H. Theo dải "m chỗ" ở s03-06, tuyết phải là H và E cộng lại, tổng m.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| K = ⌊M/b_b⌋ − 1 (s03-01) | Số lô bộ nhớ chứa được, bớt một lô ra, là số đoạn trộn cùng lúc | Đủ |
| b_b = 5: K = 4 < 16, p = 2 (s03-01) | K nhỏ hơn D thì cần thêm lượt | p = ⌈log_K D⌉ chỉ xuất hiện ở s03-05. Ở s03-01 tôi phải tự thay M − 1 bằng K |
| S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p − 1) (s03-03) | (1) mỗi đoạn đầu đọc, ghi một lần, khối liền; (2) số lô mỗi lượt | **Nhãn 2p − 1 đã mất khi dời công thức** từ s03-02 sang. Tôi phải nhớ bảng s02-10 |
| Thời gian (ms) cho câu hỏi (s03-03) | Câu hỏi hỏi thời gian | Trang không có công thức số lần truyền b = b_r(2p + 1) |
| b = 400·5 = 2 000 (s03-04) | Tổng số lần truyền | Số 5 = 2p + 1 phải đối chiếu mẫu "12·5 = 60" ở s02-10 |
| S = 32 + 80·3 = 272; 1 288 ms (s03-04) | 32 lần định vị khi tạo đoạn, 80 lô mỗi lượt, 3 lượt tính lô | Đủ, với t_T, t_S lấy từ s01-02 |
| 2 768 (đếm) (s03-04) | Thời gian khi đếm từng lô | **Không rút ra được (lec13-s03-04)** |
| p = ⌈log_K D⌉, (1) lô, (2) chọn thay thế (s03-05) | Lô tác động vào K, chọn thay thế tác động vào D | Không ghi chiều tác động. Suy được nhờ s03-01 và s03-00 |
| m = M·f_r (s03-05) | Heap dùng trọn M khối | Không nói khối vào và khối ra nằm ở đâu |
| O(n_r log m) (s03-07) | Mỗi bản ghi vào và ra heap một lần | Thiếu số lần định vị |
| 2M; 67 đoạn, 7 lượt; 6 000 thay cho 6 800 (s03-09) | 400/6 ≈ 67; ⌈log₂67⌉ = 7; 400·15 so với 400·17 | Thiếu lý do của 2M (xem trên). Thiếu định vị và ms, nên không biết có nhanh hơn không |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 1. s03-02 viết đủ mã giả, bỏ "…" | **Đã làm, tốt** | Đủ các bước, có "nạp lô đầu", "nạp lô kế", in đậm dòng thay đổi. Thiếu chú thích cho chữ đậm. SẮP-XẾP-NGOÀI vẫn ghi "như cũ", chấp nhận được với vòng rút gọn |
| 1. Dời công thức S sang s03-03 | **Đã làm, nhưng mất nhãn 2p − 1** | Nhãn này lần trước đã được khen, nay bị rơi |
| 1. Dòng kiểm b_b = 1 (S = 432, 1 848 ms) | Chưa làm | s03-03 có 1 848 ms nhưng không có S = 432 |
| 1. Gợi ý "so K với D" | Làm ngầm | "D = 16" đứng cạnh "K = 24". Đủ |
| 1. b = b_r(2p + 1) | **Chưa làm** | |
| 1. Sửa khung mã bị cắt, ký hiệu L[q] | **Chưa làm** | s03-02: chữ "Lᵢ" cuối dòng "định vị tới khối kế tiếp của Lᵢ" bị cắt nửa. Các dòng không thụt lề dính sát mép trái khung (s03-02, s03-05). "▷ xuất" ở s03-05 chạm mép phải |
| 2. s03-04 cho số cụ thể của "đếm" | **Chưa làm** | Vẫn là "đếm: lô cuối ngắn". Chữ vẫn chưa thống nhất: "(đếm)" trong lời giải, "số đếm" dưới cột |
| 2. Thêm cột b_b = 3 | **Đã làm, rất tốt** | 1 984 ms, đúng số. Nhóm p = 2 nay giảm đều |
| 3. s03-05 câu ý tưởng lên trước | **Đã làm** | Đứng đầu cột phải. Thiếu vế "để dành" |
| 3. Ghi chiều tác động cho nhãn p | Chưa làm | Nhẹ, vì suy được |
| 3. m = M·f_r "(chưa kể khối vào, ra)" | Chưa làm | |
| 4. Số lần định vị của chọn thay thế (s03-07, s03-09) | **Chưa làm** | Chỗ yếu nhất còn lại (xem đề xuất 1) |
| 5. s03-08 khung lập luận, (b), xấu nhất | **Làm một phần** | (b) có lập luận "chỉ rời H khi xuất", tốt. Mất dòng \|H\| + \|E\| = m. Chưa có xấu nhất. Trang vẫn trống quá nửa |
| 6. s03-09 chú thích xe ủi tuyết | **Làm một phần, khá** | Thêm "tuyết: bản ghi ở H", "một vòng: một đoạn", "mỗi vòng dọn 2m", "nêm = nửa chữ nhật", "tuyết: m". Nhãn "tuyết: bản ghi ở H" sai (phải là H và E). Còn thiếu hai lý do: vì sao có hình nêm, vì sao dọn cả hình chữ nhật |
| 7. s03-10 bỏ lời giải, thêm bài cho chọn thay thế | **Đã làm, tốt** | Bài tập 13.3 chạy chọn thay thế trên dữ liệu Bài tập 13.2 |
| Sửa nhỏ s03-01 "chia cho b_b" | **Đã làm** | |
| Sửa nhỏ s03-02 "(không chia hết: lô cuối ngắn)" | Chưa làm | |
| Sửa nhỏ s03-07 vạch mảnh 6/7, 10/11 | **Đã làm** | Thêm cả ô viền đứt "hết đầu vào" trên dải m chỗ. Rất trực quan |

**Tóm lại:** vòng này đã gỡ được nút lớn nhất của nửa đầu, là mã giả có "…". Biểu đồ s03-04, trang bài tập và nhãn xe ủi tuyết cũng tốt lên rõ. Còn ba việc nặng:
1. Chi phí định vị của chọn thay thế (chưa đụng tới).
2. Trường hợp xấu nhất (chưa có).
3. Lập luận 2M (mới xong một nửa, lại thêm một nhãn sai).

Ngoài ra có một bước lùi nhỏ: nhãn 2p − 1 bị mất.

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính (sắp xếp–trộn) đã đi đủ vòng ở mạch 2. Cả hai nội dung của mạch 3 là **cải tiến**, nên mỗi cái chỉ đi vòng rút gọn: ý tưởng → mã giả → độ phức tạp. Ví dụ, tính đúng và trung bình là phần thêm, phù hợp mục tiêu "chọn số khối đệm, giải thích chọn thay thế" ở s01-03.

| Bước | Trộn theo lô | Chọn thay thế |
|---|---|---|
| Vấn đề, động cơ | s03-00 "bớt lần định vị", không có số (lệch nhẹ) | s03-05 "134 đoạn, 8 lượt" ✓, nhưng đứng *sau* câu ý tưởng |
| Ý tưởng | s03-01 ✓, kèm tính chất đánh đổi K và p ✓ | s03-05 ✓. Khung mã ở cột trái nên mắt vẫn đọc mã trước |
| Mã giả, hàm con có tên, gọi lại | s03-02 ✓ (ĐỌC-LÔ, gọi lại trong TRỘN-NHIỀU-ĐƯỜNG; SẮP-XẾP-NGOÀI "như cũ") | s03-05 ✓ ("CHỌN-THAY-THẾ thay TẠO-ĐOẠN") |
| Chạy tay ngay sau mã giả, hiện dần | Không có, chấp nhận được với vòng rút gọn | s03-06, s03-07 ✓, 6 + 6 lượt bấm |
| Độ phức tạp | S ở s03-03 ✓ (thiếu b), ví dụ s03-04 ✓ | s03-07: truyền, so sánh ✓. **Thiếu định vị** ✗ |
| Đánh giá thêm | — | Bất biến s03-08 đứng **sau** độ phức tạp ở s03-07 (lệch thứ tự). Có tốt nhất (c) và trung bình (s03-09), **thiếu xấu nhất** |
| Bài tập cuối mạch | s03-10 ✓ (13.6) | s03-10 ✓ (13.3) |

Các chỗ lệch cụ thể:
- **lec13-s03-01:** thiếu nhắc lại vấn đề bằng số (định vị chiếm 1 728 trong 1 848 ms).
- **lec13-s03-05:** cột phải đi theo thứ tự ý tưởng → bài toán (134 đoạn) → công thức p. Đúng ra phải là bài toán → ý tưởng.
- **lec13-s03-07 → lec13-s03-08:** độ phức tạp đứng trước bất biến.
- **lec13-s03-07, lec13-s03-09:** độ phức tạp của chọn thay thế không tính số lần định vị, tức thước đo chính của mạch. Đây là chỗ lệch nặng nhất về nội dung.
- **Fragment:** chỉ có ở s03-06, s03-07, ngay sau listing s03-05 ✓. **Ứng dụng:** không lặp lại ✓.

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây **không thêm trang**: mạch vẫn 11 trang, cả bài vẫn 72. Không thêm fragment nào ngoài s03-06, s03-07.

### Đề xuất 1 (ưu tiên cao): lec13-s03-08 thành "Tính đúng và chi phí: chọn thay thế"; thêm xấu nhất và định vị

s03-08 đang trống quá nửa trang. Chuyển dòng "Đọc, ghi mỗi khối một lần; heap O(n_r log m)" từ s03-07 sang đây. Việc này sửa luôn chỗ lệch thứ tự bất biến → chi phí. Trang mới, tĩnh, không fragment:

- **Bất biến:** mọi bản ghi trong H không nhỏ hơn bản ghi cuối của đoạn đang ghi.

| | Khẳng định | Vì sao |
|---|---|---|
| (a) | đoạn đã sắp | xuất nhỏ nhất của H; chỉ nhận y khi y.A ≥ x.A |
| (b) | đoạn không cuối: ≥ m bản ghi | còn đầu vào thì \|H\| + \|E\| = m (dải m chỗ ở s03-06), nên đoạn mở với \|H\| = m; bản ghi chỉ rời H khi xuất vào đoạn |
| (c) tốt nhất | đầu vào đã sắp | E luôn rỗng: một đoạn, không cần trộn |
| (d) xấu nhất | đầu vào sắp ngược | mọi y đều để dành: mọi đoạn dài đúng m. Ví dụ: 12 bản ghi xếp ngược r16, p2, m3, g24, e16, d31, d21, d7, c33, b14, a19, a14 cho 4 đoạn dài 3, như TẠO-ĐOẠN |

- Một dòng chi phí: "Truyền: 2b_r khi tạo đoạn, như TẠO-ĐOẠN. Định vị: 2b_r nếu đọc, ghi từng khối xen kẽ (TẠO-ĐOẠN: 2⌈b_r/M⌉). Heap: O(n_r log m) phép so."

Có hàng (d), sinh viên thấy đủ ba trường hợp: tốt nhất (c), xấu nhất (d), trung bình (s03-09).

### Đề xuất 2 (ưu tiên cao): lec13-s03-09 so sánh bằng ms, không chỉ bằng số lần truyền

Thay dòng "M = 3, đoạn 2M: 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền" bằng hai dòng:
- "M = 3: 67 đoạn, 7 lượt: 6 000 truyền, 800 + 400·13 = 6 000 định vị, **24 600 ms** (TẠO-ĐOẠN: 6 800, 6 268, 25 752 ms)."
- "M = 25: 8 đoạn nhưng vẫn 1 lượt; định vị 432 → 1 200: **4 920 so với 1 848 ms**. Đoạn dài chỉ lợi khi bớt được lượt; đọc, ghi theo lô để giữ lợi thế định vị."

Hai dòng này nối hai nửa của mạch với nhau. Chúng cũng tránh đúng cái bẫy mà s07-13 cảnh báo: chỉ đếm lần truyền thì chọn sai trên đĩa từ.

### Đề xuất 3 (ưu tiên cao): lec13-s03-09 sửa nhãn tuyết và thêm hai chú thích tĩnh

- Đổi "tuyết: bản ghi ở H" thành **"tuyết: bản ghi trong bộ nhớ, H và E; luôn m"**. Nhãn mới khớp với "sau xe: để dành" và với dải "m = 3 chỗ" ở s03-06.
- Dưới hình duỗi thẳng thêm hai dòng ngắn:
  1. "Khóa ngẫu nhiên: mỗi bản ghi đọc vào rơi vào một điểm ngẫu nhiên trên vòng. Tuyết dày theo thời gian kể từ lúc xe qua, nên lớp tuyết là một nêm."
  2. "Trong một vòng, xe dọn mọi tuyết rơi trong vòng đó, tức cả hình chữ nhật = 2 × nêm = 2m bản ghi = 2M khối (m = M·f_r)."
- Có thể thêm cạnh tiêu đề "như đoạn 1 ở s03-06: 6 = 2m". Ví dụ chạy tay khi đó gắn được với kết quả trung bình.

### Đề xuất 4: lec13-s03-03 khôi phục nhãn 2p − 1, thêm công thức truyền và dòng kiểm

Trang này đang trống gần một nửa.
- Viết lại công thức với ba nhãn: (1) tạo đoạn · (2) lô mỗi lượt · **(3) 2p − 1: p − 1 lượt đọc và ghi, lượt cuối chỉ đọc**.
- Thêm dòng truyền: "b = b_r(2p + 1)".
- Thay dòng "b_b = 1: K = 24, p = 1, 1 848 ms" bằng dòng kiểm: "b_b = 1: S = 32 + 400·1 = 432, b = 1 200: 120 + 1 728 = 1 848 ms". Số này khớp s02-11, nên sinh viên tự kiểm được công thức trước khi trả lời câu hỏi.

### Đề xuất 5: lec13-s03-04 giải thích "đếm" bằng số

- Viết "b = 400·(2·2 + 1) = 2 000" để thấy số 5 từ đâu ra.
- Thay chú giải "đếm: lô cuối ngắn" bằng: "số đếm: đoạn 25 khối; b_b không chia hết 25 thì lô cuối mỗi đoạn ngắn hơn. b_b = 2: 13 lô mỗi đoạn (công thức 12,5); đếm 642, công thức 632 lần định vị."
- Dùng thống nhất chữ "số đếm" ở cả lời giải và chú giải.
- Tùy chọn: trên mỗi cột "số đếm", vẽ một vạch ngắn rỗng ở giá trị theo công thức: 2 728, 1 936, 1 528, 1 748, 1 888 ms. Chú thích: "vạch: công thức (giả thiết chia hết)". Sinh viên sẽ thấy sai số nhỏ, không đổi kết luận.

### Đề xuất 6: lec13-s03-05 sắp lại cột phải theo bài toán → ý tưởng

- Thứ tự từ trên xuống:
  1. "TẠO-ĐOẠN, M = 3: 134 đoạn, 8 lượt" cùng công thức p, nhãn "(1) lô: K giảm ⇒ p có thể tăng · (2) chọn thay thế: D giảm ⇒ p có thể giảm".
  2. Câu ý tưởng đủ hai vế: "… không nhỏ hơn bản ghi vừa xuất thì nối vào đoạn hiện tại; **nhỏ hơn thì để dành (E) cho đoạn sau**".
  3. "heap giữ m = M·f_r bản ghi (bỏ qua khối vào, ra)".
- Nên đổi chỗ hai cột (chữ bên trái, mã bên phải) để mắt đọc ý tưởng trước mã giả, giống thứ tự ở s03-01 → s03-02.

### Đề xuất 7: lec13-s03-02 chú thích chữ đậm, sửa khung mã

- Thay dòng "Trực quan. Mỗi lô một lần định vị" (lặp tiêu đề s03-01) bằng "**Đậm:** khác TRỘN-NHIỀU-ĐƯỜNG ở s02-06". Bôi đậm thêm dòng "thêm t vào lô ra" cho nhất quán.
- Giả thiết thêm vế: "(không chia hết: lô cuối ngắn hơn, xem s03-04)". Vế này nối với chữ "tối đa" trong ĐỌC-LÔ.
- Thêm lề trong cho khung mã: dòng bị cắt "…của Lᵢ" (s03-02), các tên hàm dính mép trái (s03-02, s03-05), "▷ xuất" chạm mép phải (s03-05).
- Ký hiệu: L[q] đổi thành L_q.

### Sửa nhỏ
- **lec13-s03-00:** thêm vấn đề bằng số vào câu dẫn: "M = 25: định vị chiếm 1 728 trong 1 848 ms. Bớt lần định vị bằng lô…". Đặt ở đây thì không làm chật s03-01.
- **lec13-s03-01:** dòng b_b = 5 viết "p = ⌈log₄16⌉ = 2" để công thức p theo K xuất hiện từ trang đầu.
- **lec13-s03-07:** sau khi dời dòng độ phức tạp sang s03-08, dòng kết có thể thêm "đoạn 1 dài 2m" để gợi s03-09.

---

## Số liệu đã kiểm

- **s03-04, đếm từng lô:**

  | b_b | K | p | Định vị | Thời gian |
  |---|---|---|---|---|
  | 2 | 11 | 2 | 642 | 2 768 ms |
  | 3 | 7 | 2 | 446 | 1 984 ms |
  | 4 | 5 | 2 | 350 | 1 600 ms |
  | 5 | 4 | 2 | 272 | 1 288 ms |
  | 6 | 3 | 3 | 388 | 1 832 ms |
  | 8 | 2 | 4 | 412 | 2 008 ms |

  Tất cả khớp hình. Giá trị theo công thức: 2 728, 1 936, 1 528, (1 288), 1 748, 1 888 ms.
- **s03-06, s03-07:** chạy lại CHỌN-THAY-THẾ trên 12 bản ghi, ra đúng ba đoạn [a19, c33, d31, e16, g24, r16], [b14, d21, m3, p2], [a14, d7], và đúng trạng thái H, E ở từng hàng.
- **s03-09:** ⌈400/6⌉ = 67, ⌈log₂67⌉ = 7, 400·15 = 6 000, 400·17 = 6 800 ✓.
- **Số đề xuất:**
  - Chọn thay thế, M = 3: 800 + 5 200 = 6 000 định vị, 600 + 24 000 = 24 600 ms.
  - Chọn thay thế, M = 25: D = 8, p = 1, 1 200 định vị, 120 + 4 800 = 4 920 ms.
  - Đầu vào sắp ngược cho 4 đoạn [m3, p2, r16], [d31, e16, g24], [c33, d7, d21], [a14, a19, b14].

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
