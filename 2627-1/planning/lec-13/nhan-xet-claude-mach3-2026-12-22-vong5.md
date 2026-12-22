# Nhận xét của Claude CLI (thay Codex): mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 11 trang (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sau chỉnh sửa: mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế" (lec13-s03-00 → lec13-s03-10)

**Tóm tắt:** Vòng này có hai sửa, cả hai đi đúng hướng nhưng mới làm một phần:
- lec13-s03-08: hàng (b) đã có thêm "|H| + |E| = m ⇒ |H| = m khi mở", nên lập luận "đoạn không cuối có ≥ m bản ghi" nay đọc được trọn vẹn.
- lec13-s03-09: hình chữ nhật nay ghi "tuyết rơi một vòng", nên dễ hiểu hơn vì sao "mỗi vòng dọn 2m".

Ba chỗ hụt lớn nhất vẫn còn nguyên:
1. Chọn thay thế chưa được tính bằng số lần định vị và ms. Vì vậy sinh viên không biết nó nhanh hơn hay chậm hơn TẠO-ĐOẠN.
2. Chưa có trường hợp xấu nhất.
3. Chưa giải thích được số 2 768 "(số đếm)".

Vòng này tôi còn thấy thêm hai lỗi hình nhỏ:
- Mũi tên "để dành" ở lec13-s03-06 và lec13-s03-07 chỉ vào cột H.
- Nhãn "lớn nhất" ở lec13-s03-04 nằm trên cột *thấp nhất*.

---

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ của 11 trang, cộng với những gì mạch 1–2 đã dạy: mô hình T = 0,1b + 4S, bảng s02-10, bảng s02-11, dãy 12 bản ghi ở s01-06.*

### 1. Ý đồ của phần này

Ở mạch 2, sắp bảng đăng ký học mất 1 848 ms khi M = 25 và 25 752 ms khi M = 3, và gần hết thời gian là định vị. Mạch 3 đưa ra hai cải tiến, mỗi cải tiến tác động vào một đại lượng trong p = ⌈log_K D⌉:
- **Lô b_b khối liền nhau:** một lần định vị đọc được b_b khối, nên số lần định vị giảm. Đổi lại, số đường K giảm nên có thể thêm lượt, và phải chọn b_b cho khéo.
- **Chọn thay thế:** tạo đoạn dài hơn bộ nhớ, nên số đoạn D giảm.

Mạch đi theo thứ tự: ý tưởng lô → mã giả → chọn b_b bằng biểu đồ → mã giả chọn thay thế → chạy tay → tính đúng → trung bình 2M → bài tập.

Hai chỗ hụt:
- *Vì sao định vị là vấn đề:* trang không có con số nào, tôi phải nhớ lại s02-11. Hụt nhẹ (lec13-s03-00).
- *Chọn thay thế có nhanh hơn tính bằng ms không, và có dùng chung được với lô không:* **không rút ra được từ trang chiếu (lec13-s03-07, lec13-s03-09)**. Trang chỉ so số lần truyền (6 000 với 6 800), trong khi cả mạch lấy định vị làm thước đo.

### 2. Các phương pháp

**a) Trộn nhiều đường theo lô (s03-01, s03-02)**
- *Ý tưởng:* mỗi lần định vị đọc hoặc ghi trọn b_b khối liền nhau của một đoạn.
- *Từng bước* (kể lại được):
  - Bộ nhớ chia thành ⌊M/b_b⌋ lô: một lô ra, còn lại mỗi lô gắn với một đoạn.
  - Nạp lô đầu của mọi đoạn rồi vun heap.
  - Lặp lại: lấy bản ghi nhỏ nhất bỏ vào lô ra. Lô ra đủ b_b khối thì ghi liền. Lô của Lᵢ cạn thì gọi lại ĐỌC-LÔ.
  - Chú thích "Chữ đậm: khác trộn nhiều đường từng khối" chỉ đúng những dòng đã đổi.
- *Vì sao giải được vấn đề:* hình s03-01 cho thấy mỗi lượt cần 400 lô với b_b = 1 nhưng chỉ 80 lô với b_b = 5.
- *Khác mạch 2:* K giảm từ 24 xuống 4, và p = ⌈log₄16⌉ = 2 tăng lên.

**b) Chọn b_b (s03-03, s03-04)**
- Phần lập luận kể lại được:
  - b_b = 2 cho K = 11 < 16, nên thêm một lượt và chậm hơn.
  - Trong nhóm p = 2, b_b càng lớn càng ít định vị.
  - b_b = 5 là giá trị lớn nhất còn p = 2. Điều này suy được từ cột b_b = 6, nơi p = 3.
- Con số **2 768 ms** thì không khớp:
  - Dùng chính công thức S ở s03-03, tôi tính được 32 + 200·3 = 632 lần định vị, tức 2 728 ms.
  - Trang chỉ ghi "(số đếm)" và chú giải "đếm: lô cuối ngắn". Lô nào ngắn, thêm bao nhiêu lần định vị, vì sao b_b = 5 không cần "số đếm": **không rút ra được từ trang chiếu (lec13-s03-04)**.
- Nhãn "lớn nhất" đặt trên cột thấp nhất. Lần đầu nhìn, tôi tưởng cột b_b = 5 có thời gian lớn nhất.

**c) Chọn thay thế (s03-05 → s03-07)**
- *Bài toán:* TẠO-ĐOẠN với M = 3 cho 134 đoạn, 8 lượt.
- *Ý tưởng:* bản ghi đọc vào không nhỏ hơn bản ghi vừa xuất thì nối được vào đoạn hiện tại. Câu này thiếu vế "nhỏ hơn thì để dành cho đoạn sau"; tôi phải đọc mã giả mới thấy.
- *Từng bước:*
  - Đổ m bản ghi đầu vào heap H; kho để dành E rỗng.
  - Mỗi bước: xuất bản ghi nhỏ nhất của H, đọc bản ghi y. y không nhỏ hơn bản ghi vừa xuất thì vào H, nhỏ hơn thì vào E.
  - H rỗng thì đóng đoạn, lấy E làm H mới, mở đoạn mới.
  - Hai trang chạy tay theo dõi được từng hàng. Dải "m = 3 chỗ" cho thấy H co lại thì E lớn lên. Vạch ngăn trùng với lúc "mở đoạn mới, H ← E".
  - Chỗ vấp 1: mũi tên đứt "để dành ‑‑→" dừng ở mép cột **H**, giống hệt mũi tên "nhận". Tôi phải nhìn sang cột E mới biết b14 đi đâu.
  - Chỗ vấp 2: dải đầu vào bắt đầu từ c33. Tôi phải nhớ g24, a19, d31 ở s01-06 mới biết H ban đầu lấy từ đâu.
- *Vì sao giải được vấn đề:* đoạn không dừng khi bộ nhớ đầy, vì bản ghi mới vẫn nối tiếp được. Kết quả là 3 đoạn dài 6, 4, 2, so với 4 đoạn dài 3 của TẠO-ĐOẠN. Với K = 2 thì vẫn 2 lượt; trang nói thẳng điều này. Tốt.
- *Khác TẠO-ĐOẠN:* đọc và ghi xen kẽ từng bản ghi, thay vì đọc M khối, sắp, rồi ghi liền.
  - Theo s02-07 ("đọc, ghi xen kẽ: … định vị") thì mỗi khối tốn một lần định vị. Trang chỉ ghi "Đọc, ghi mỗi khối một lần".
  - Vì vậy tốn bao nhiêu định vị: **không rút ra được từ trang chiếu (lec13-s03-07)**.
  - Heap dùng trọn M khối, vậy khối vào và khối ra nằm ở đâu: **không rút ra được từ trang chiếu (lec13-s03-05)**.

**d) Tính đúng (s03-08)**
- (a) Đoạn đã sắp: kể lại được.
- (b) Đoạn không cuối có ≥ m bản ghi: **nay kể lại được trọn vẹn**. Khi mở đoạn thì |H| = m, và bản ghi chỉ rời H bằng cách được xuất vào đoạn. Lập luận còn thiếu điều kiện "khi còn đầu vào": đoạn 3 ở s03-07 mở với |H| = 2.
- (c) Đầu vào đã sắp: tốt nhất, kể lại được.
- Trường hợp xấu nhất: **không rút ra được từ trang chiếu (lec13-s03-08)**.

**e) Xe ủi tuyết (s03-09)**
- Kể lại được:
  - Vòng tròn là trục khóa, xe là bản ghi vừa xuất, một vòng là một đoạn.
  - Tuyết đang có là m bản ghi, lớp tuyết hình nêm.
  - Hình chữ nhật là tuyết rơi trong một vòng, nêm bằng nửa hình chữ nhật, nên một vòng dọn 2m.
- Còn **không rút ra được (lec13-s03-09)**:
  1. *"Tuyết rơi" là gì, và vì sao lượng tuyết luôn là m:* mắt xích "mỗi lần xuất một bản ghi thì đọc vào một bản ghi" không có trên trang.
  2. *Ranh giới giữa "trước xe: đoạn này" và "sau xe: để dành":* trên một vòng tròn thì điểm nào cũng vừa ở trước xe vừa ở sau xe. Thiếu mốc "khóa nhỏ nhất", tức chỗ đoạn bắt đầu.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| K = ⌊M/b_b⌋ − 1 (s03-01) | Số lô bộ nhớ chứa được, trừ một lô ra, là số đoạn trộn cùng lúc | Đủ |
| b_b = 5: K = 4 < 16, p = ⌈log₄16⌉ = 2 (s03-01) | Ít đường hơn số đoạn thì phải thêm lượt | Đủ |
| S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p − 1) (s03-03) | (1) mỗi đoạn đầu đọc một lần, ghi một lần, mỗi lần một định vị; (2) mỗi lô định vị 2p − 1 lần | Vì sao 2p − 1 phải nhớ s02-10. Chấp nhận được |
| b = b_r(2p + 1); S = 432; T = 1 848 (s03-03) | Kiểm công thức với b_b = 1, khớp s02-11 | Đủ |
| b = 2 000; S = 32 + 80·3 = 272; 1 288 ms (s03-04) | b_b = 5: 80 lô mỗi lượt, mỗi lô 3 lần | Đủ (200 + 272·4 phải tự cộng) |
| 2 768 (số đếm) (s03-04) | Thời gian khi đếm từng lô | **Không rút ra được (lec13-s03-04)**: công thức cho 2 728 |
| p = ⌈log_K D⌉, (1) lô, (2) chọn thay thế (s03-05) | Lô tác động vào K, chọn thay thế tác động vào D | Không ghi chiều: K giảm (xấu), D giảm (tốt) |
| m = M·f_r (s03-05) | Heap chứa M khối bản ghi | Khối vào, khối ra ở đâu? s03-06 không nhắc f_r = 1 |
| \|H\| + \|E\| = m ⇒ \|H\| = m khi mở (s03-08) | Mỗi bước bớt 1 ở H, thêm 1 vào H hoặc E | Đủ (mới). Thiếu "khi còn đầu vào" |
| D ≤ ⌈n_r/m⌉ (s03-08) | Mọi đoạn trừ đoạn cuối có ≥ m bản ghi | Đủ |
| O(n_r log m) (s03-07) | Mỗi bản ghi vào heap và ra heap một lần | **Thiếu định vị (lec13-s03-07)** |
| 2M; nêm = nửa chữ nhật (s03-09) | Tuyết m là nửa lượng xe dọn trong một vòng | **Thiếu "xuất một, đọc một" và mốc H/E (lec13-s03-09)** |
| 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền (s03-09) | ⌈400/6⌉ = 67; ⌈log₂67⌉ = 7 | **Thiếu định vị và ms (lec13-s03-09)** |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 1. s03-08 thành "Tính đúng và chi phí": \|H\| + \|E\| = m, xấu nhất, dời dòng chi phí | **Làm một phần** | Có \|H\| + \|E\| = m ⇒ \|H\| = m khi mở. Làm tốt: hàng (b) nay là một chứng minh trọn. Chưa có hàng xấu nhất. Dòng chi phí vẫn là fragment ở cuối s03-07. Trang vẫn trống khoảng 40% |
| 2. s03-09 so bằng ms (M = 3 và M = 25) | **Chưa làm** | Vẫn chỉ so lần truyền |
| 3. s03-09 mốc H/E và hai câu lý do | **Làm một phần** | Có nhãn "tuyết rơi một vòng" trong hình chữ nhật, giải được nửa câu hỏi "vì sao 2m". Chưa có "xuất một, đọc một", chưa có mốc khóa nhỏ nhất |
| 4. s03-03 rút dòng b_b = 1 | Chưa làm | Dòng "b_b = 1: K = 24, p = 1, 1 848 ms" vẫn lặp với dòng T |
| 5. s03-04 giải thích "số đếm", thống nhất chữ | **Chưa làm** | Vẫn ba cách viết: "(số đếm)", "đếm: lô cuối ngắn", "số đếm" |
| 6. s03-05 vế "để dành", chiều của nhãn p, khối vào và ra | Chưa làm | |
| 7. s03-02 lề khung mã, L[q], giả thiết "lô cuối ngắn" | Chưa làm | Vẫn L[q]. Tên hàm vẫn sát mép trái khung (s03-02, s03-05); "▷ mở đoạn mới" chạm mép phải (s03-05) |
| Sửa nhỏ s03-00 (nêu vấn đề bằng số) và s03-06 (dải đầu vào đủ 12 ô, f_r = 1) | Chưa làm | |

**Tóm lại:** vòng này nhắm đúng hai đề xuất ưu tiên cao (1 và 3) và mỗi đề xuất được làm khoảng một nửa. Đề xuất 2 là chỗ nối hai nửa mạch và là chỗ "đếm truyền hay đếm thời gian" mà mạch 7 nhấn mạnh, nhưng vẫn chưa được làm.

---

## Đối chiếu trình tự NT-DSFA-14

Cả hai nội dung của mạch là **cải tiến** của sắp xếp–trộn, thuật toán đã đi đủ vòng ở mạch 2. Vì vậy chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.

Chọn thay thế đi quá vòng rút gọn: có chạy tay, tính đúng, trung bình. Phần vượt này có lý do, vì mục tiêu s01-03 ghi "giải thích chọn thay thế" và bảng s06-01 dùng "≥ M khối; trung bình 2M". Nhưng đã đi quá thì phải đủ: bất biến → chi phí → tốt nhất, xấu nhất, trung bình.

| Bước | Trộn theo lô | Chọn thay thế |
|---|---|---|
| Bài toán, động cơ | s03-00 không có số (lệch nhẹ) | s03-05 "134 đoạn, 8 lượt" ✓ |
| Ý tưởng, tính chất | s03-01 ✓ (đánh đổi K và p) | s03-05 ✓, thiếu vế "để dành" |
| Mã giả, hàm con có tên, gọi lại | s03-02 ✓ (ĐỌC-LÔ gọi lại) | s03-05 ✓ |
| Chạy tay, hiện dần | Không có, chấp nhận được | s03-06, s03-07 ✓ |
| Cài đặt | "lô cuối ngắn" chỉ hiện dưới dạng "số đếm" ✗ | Khối vào/ra không nêu ✗ |
| Độ phức tạp | s03-03 (công thức S nằm trên trang tên "Ví dụ") | s03-07: truyền và phép so; **thiếu định vị** ✗ |
| Đánh giá | — | Bất biến s03-08 đứng **sau** chi phí s03-07 ✗. Tốt nhất (c) ✓, trung bình s03-09 ✓, **xấu nhất** ✗ |
| Bài tập | 13.6 ✓ | 13.3 ✓ |

Các chỗ lệch cụ thể:
- **lec13-s03-00:** thiếu bước "bài toán bằng số" cho lô.
- **lec13-s03-07 → lec13-s03-08:** chi phí đứng trước bất biến.
- **lec13-s03-07:** dòng chi phí (thuộc phần đánh giá) hiện bằng fragment trên trang chạy tay. Nên đưa ra khỏi fragment.
- **lec13-s03-07, lec13-s03-09:** chọn thay thế không được đánh giá bằng định vị. Đây là chỗ lệch nặng nhất.
- **lec13-s03-08:** thiếu trường hợp xấu nhất.
- **lec13-s03-04:** điểm cài đặt "lô cuối ngắn" bị ẩn.
- Ứng dụng không lặp lại ✓. Fragment chỉ có ở s03-06 và s03-07 ✓ (trừ dòng chi phí nói trên).

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây **không thêm trang**: mạch vẫn 11 trang, cả bài vẫn 72 trang. Không thêm fragment nào.

### Đề xuất 1 (ưu tiên cao): lec13-s03-08 thành "Tính đúng và chi phí: chọn thay thế"

Trang đang trống khoảng 40%, đủ chỗ cho bốn bổ sung sau:
- **Bất biến:** viết thêm "(khi còn đầu vào)" sau |H| + |E| = m.
- **Hàng (d) xấu nhất:**

  | Khẳng định | Vì sao |
  |---|---|
  | đầu vào sắp ngược: mọi đoạn dài đúng m | mọi y nhỏ hơn bản ghi vừa xuất nên vào E |

  Ví dụ trên chính 12 bản ghi, đảo ngược: r16, p2, m3, g24, e16, d31, d21, d7, c33, b14, a19, a14. Kết quả là [m3, p2, r16], [d31, e16, g24], [c33, d7, d21], [a14, a19, b14]: bốn đoạn dài 3, như TẠO-ĐOẠN.
- **Dòng chi phí** chuyển từ s03-07 sang: "Truyền 2b_r như TẠO-ĐOẠN. Định vị 2b_r, vì đọc và ghi xen kẽ (TẠO-ĐOẠN: 2⌈b_r/M⌉). Heap: O(n_r log m) phép so."
- **Hình nhỏ tùy chọn** cạnh hàng (d): dải "m = 3 chỗ" chuyển H H H → H H E → H E E → E E E, chú thích "mọi bản ghi đọc vào đều để dành".

Với sửa này, s03-07 bớt được một fragment, thứ tự thành bất biến → chi phí, và đủ ba trường hợp: tốt nhất, xấu nhất, trung bình (s03-09).

### Đề xuất 2 (ưu tiên cao): lec13-s03-09 so bằng ms

Thay dòng "67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền" bằng hai dòng:
- "M = 3: 67 đoạn, 7 lượt; truyền 6 000, định vị 800 + 400·13 = 6 000 → **24 600 ms** (TẠO-ĐOẠN: 25 752 ms)."
- "M = 25: 8 đoạn, vẫn 1 lượt; định vị 432 → 1 200 → **4 920 ms** (TẠO-ĐOẠN: 1 848 ms). Đoạn dài chỉ có lợi khi bớt được lượt."

Hai dòng này trả lời câu hỏi mà tiêu đề mạch gợi ra: dùng chung hai cải tiến thì sao. Chúng cũng khớp với thanh "lô 5, M = 25: 1 288 ms" ở s06-03. Để có chỗ, thu hình tròn lại khoảng 15%.

### Đề xuất 3: lec13-s03-09 nối mắt xích còn thiếu của xe ủi tuyết

- **Hình tròn:** thêm một vạch bán kính đậm, cố định, nhãn "khóa nhỏ nhất: đầu đoạn".
  - Phần tuyết từ xe chạy *tới* vạch: tô trắng viền đậm, nhãn "H: đoạn này".
  - Phần tuyết từ vạch chạy *tới* xe: tô xám, nhãn "E: để dành".
  - Hai màu này trùng với dải "m chỗ" ở s03-06.
- **Nhãn "tuyết rơi một vòng":** đổi thành "tuyết rơi một vòng: xuất một, đọc một". Đây là câu giải thích vì sao lớp tuyết luôn là m và vì sao phần tuyết rơi thêm bằng phần xe dọn.

### Đề xuất 4: lec13-s03-04 làm cho 2 768 tính lại được, sửa nhãn "lớn nhất"

- **Lời giải:** viết "theo công thức 2 728; đếm đúng 2 768 ms, vì đoạn 25 khối = 12 lô đủ + 1 lô 1 khối, và lượt 1 ra hai đoạn 275 và 125 khối (138 + 63 lô)".
- **Chú giải:** thống nhất một chữ "số đếm: b_b không chia hết độ dài đoạn ⇒ lô cuối ngắn".
- **Nhãn trên cột b_b = 5:** đổi "lớn nhất" thành "nhanh nhất: b_b lớn nhất còn p = 2 (4² ≥ 16)".
- **Tùy chọn:** trên mỗi cột "số đếm", thêm một vạch rỗng ở giá trị theo công thức: 2 728, 1 936, 1 528, 1 748, 1 888 ms.

### Đề xuất 5: lec13-s03-06 và lec13-s03-07, mũi tên và dải đầu vào

- **Mũi tên "để dành":** kéo dài mũi tên đứt sang cột E, hoặc vẽ cong xuống ô E mới. Hiện mũi tên dừng ở mép cột H, giống hệt mũi tên "nhận".
- **Dải đầu vào (s03-06):** thêm ba ô gạch g24, a19, d31 trước c33, nhãn "vun heap". Dải khi đó đủ 12 ô như s01-06.
- **Câu dẫn (s03-06):** viết "m = M·f_r = 3·1 = 3".

### Đề xuất 6: lec13-s03-05 hoàn thiện cột chữ

- **Câu ý tưởng:** thêm vế "nhỏ hơn thì để dành (E) cho đoạn sau".
- **Nhãn p:** "(1) lô: K giảm ⇒ p có thể tăng · (2) chọn thay thế: D giảm ⇒ p có thể giảm".
- **Ghi chú bộ nhớ:** "bỏ qua khối vào, khối ra".

### Sửa nhỏ

- **lec13-s03-00:** câu dẫn thêm số, ví dụ "M = 25: định vị chiếm 1 728 trong 1 848 ms; M = 3: 134 đoạn, 8 lượt".
- **lec13-s03-02:**
  - Đổi L[q] thành L_q.
  - Giả thiết thêm vế "(không chia hết: lô cuối ngắn, xem s03-04)".
  - Thêm lề trong cho cả hai khung mã.
- **lec13-s03-03:** rút dòng thành "b_b = 1: K = 24 ≥ D, p = 1".

---

## Số liệu đã kiểm

- **s03-01:** K = 24 và 4; 400 và 80 lô mỗi lượt; ⌈log₄16⌉ = 2 ✓.
- **s03-03:** S = 32 + 400 = 432; T = 120 + 1 728 = 1 848 ✓.
- **s03-04:**
  - b_b = 5: 200 + 272·4 = 1 288 ✓.
  - b_b = 2: theo công thức 632 lần định vị (2 728 ms); đếm từng lô 32 + 208 + 201 + 201 = 642, tức 2 768 ms ✓ với hình.
  - Các cột khác theo công thức: 1 936 (b_b = 3), 1 528 (b_b = 4), 1 748 (b_b = 6), 1 888 (b_b = 8). Thứ tự các cột không đổi.
- **s03-06, s03-07:** chạy lại CHỌN-THAY-THẾ, ra đúng [a19 … r16], [b14, d21, m3, p2], [a14, d7] và đúng H, E ở từng hàng ✓.
- **s03-09:** ⌈400/6⌉ = 67; ⌈log₂67⌉ = 7; 400·15 = 6 000; 400·17 = 6 800 ✓.
- **Số trong đề xuất:**
  - M = 3: S = 800 + 5 200 = 6 000; T = 600 + 24 000 = 24 600 ms.
  - M = 25: D = 8, p = 1, S = 1 200, T = 120 + 4 800 = 4 920 ms.
  - Đầu vào sắp ngược cho bốn đoạn dài 3 như nêu ở Đề xuất 1 ✓.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
