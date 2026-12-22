# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `5d4c169` cộng thay đổi chưa commit; 11 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/1

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-06, lec12-s01-07, lec12-s01-08, lec12-s01-04b, lec12-s01-09, lec12-s01-10, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc hết 11 ảnh, `mach.md` và `cac-mach-khac.md`. Dưới đây là báo cáo.

# Nhận xét mạch 1: Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ (phần Mở đầu)

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu nằm trên đĩa và được đọc theo từng khối. Mỗi lần nhảy tới một chỗ mới trên đĩa tốn 4 ms, mỗi khối đọc được tốn thêm 0,1 ms. Hệ đăng ký môn học phải trả lời 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms. Đọc cả bảng `takes` mất 44 ms, tìm nhị phân mất 36,9 ms, cả hai đều quá chậm. Vì vậy cần một cấu trúc (chỉ mục) chỉ ra phải đọc khối nào. Phần này đi qua các bước: quy ước chi phí → bài toán 1 (tìm theo khóa hoặc khoảng) và công thức thời gian → ví dụ nhỏ 4 khối, trong đó quét lại thắng → tình huống 400 khối với mốc 10 ms → bài toán 2 (nhiều điều kiện) → bảng ứng dụng → câu hỏi trung tâm "dùng cấu trúc nào cho từng loại truy vấn".

### 2. Từng phương pháp

**Quét tuyến tính**
- Ý tưởng: nhảy tới khối đầu một lần rồi đọc liền mọi khối.
- Từng bước: định vị khối 1, đọc lần lượt khối 1, 2, 3, 4 cho tới khi thấy mã cần tìm.
- Vì sao giải được: chỉ tốn một lần định vị, mà định vị là phần đắt.
- Khác phương pháp khác: không cần tệp được xếp.
- Chỗ thiếu: trang không nói quét dừng ngay khi thấy khóa chính, và cũng không nói con số 44 ms là trường hợp xấu nhất. Không rút ra được từ trang chiếu (lec12-s01-04b, lec12-s01-06).

**Tìm nhị phân trên khối**
- Ý tưởng: đọc khối giữa, bỏ nửa không chứa khóa.
- Từng bước: đọc khối 2, rồi khối 3, rồi khối 4. Phải đọc và so xong một khối mới biết khối tiếp theo nằm đâu, nên lần đọc nào cũng phải định vị lại.
- Vì sao giải được: số khối phải đọc giảm theo log.
- Khác quét: đọc ít khối hơn nhưng nhiều lần định vị hơn.
- Chỗ thiếu: làm sao so một khóa với cả một khối (so với khóa nhỏ nhất và lớn nhất của khối), và vì sao bắt đầu ở khối 2 (giữa = ⌊(1+4)/2⌋). Không rút ra được từ trang chiếu (lec12-s01-07). Trang tiên quyết chỉ nói "so giữa, bỏ nửa" cho *phần tử*, không nói cho *khối*.

**B+-Tree (đệm rỗng và đệm 3 mức)**
- Từ trang tôi chỉ đọc được: đi qua "gốc, mức 2, mức 3, lá, bản ghi", tức 5 lần đọc rời. Khi 3 mức trên nằm sẵn trong bộ nhớ thì chỉ còn 2 lần đọc.
- B+-Tree là gì, vì sao có đúng 4 mức trên 400 khối, vì sao 3 mức trên vừa bộ đệm: không rút ra được từ trang chiếu (lec12-s01-04b).
- Khác tìm nhị phân ở đâu: chỉ thấy số lần đọc ít hơn (5 so với 9), không biết vì sao.

**Giao tập định danh (bài toán 2)**
- Ý tưởng: mỗi điều kiện cho một tập số thứ tự bản ghi. Giao các tập này trước, rồi chỉ đọc khối chứa phần giao.
- Từng bước: Finance cho {2, 9}, lương 80 000 cho {9, 12}, phần giao là {9}, nên chỉ đọc khối 3. Nếu dùng riêng Finance rồi lọc thì phải đọc khối 1 và khối 3.
- Chỗ thiếu: mỗi chỉ mục trả tập định danh bằng cách nào, và tính giao bằng cách nào (tốn bao nhiêu phép so): không rút ra được từ trang chiếu (lec12-s01-09). "Lương 80 000" là "bằng" hay "từ" cũng không rõ trên trang. Trang chỉ ra "khối 1, 3" so với "khối 3" nhưng không đổi ra mili giây.

**Băm, bitmap, chỉ mục đảo, "trộn con trỏ"**
- Chỉ xuất hiện như tên trong bảng ứng dụng. Ý tưởng và cách chạy: không rút ra được từ trang chiếu (lec12-s01-10).

### 3. Từng công thức chính

**n_r / f_r = b_r** (lec12-s01-02): số bản ghi chia cho số bản ghi mỗi khối ra số khối của bảng. Với `takes`: 10 000 / 25 = 400 khối. Kể lại được. Riêng "takes" là bảng gì thì phải đợi tới lec12-s01-04b mới biết.

**⌊log₂ s⌋ + 1** (lec12-s01-02): số lần so tối đa khi mỗi lần bỏ một nửa. Dãy 8 → 4 → 2 → 1 cho 4 lần. Kể lại được.

**b·t_T + S·t_S** (lec12-s01-06): thời gian đọc gồm hai phần, và hai màu giúp tách bạch.
- Phần cam là b khối nhân 0,1 ms. Đây là thời gian truyền, tỉ lệ với lượng dữ liệu.
- Phần xanh là S lần định vị nhân 4 ms. Đây là thời gian nhảy đầu đọc, tỉ lệ với số lần đọc rời.
- Kể lại được. Nhưng trường hợp thứ ba (b = 10, S = 10 → 41 ms) ứng với cách đọc nào trong thực tế thì không rút ra được từ trang chiếu (lec12-s01-06). Trang cũng không có hình cho "khối liền" và "khối rời".

**0,4 + 4 = 4,4 < 12,3 = 0,3 + 12** (lec12-s01-08): quét có 4 khối truyền và 1 lần định vị, tìm nhị phân có 3 khối truyền và 3 lần định vị. Kể lại được nhờ hai thanh thời gian.

**1 000 / 100 = 10 ms** (lec12-s01-04b): ngân sách thời gian cho một truy vấn. Kể lại được.

**k·(0,1 + 4) với k = 9, 5, 2** (lec12-s01-04b): k lần đọc rời, mỗi lần 4,1 ms.
- Số 9 đến từ ⌊log₂ 400⌋ + 1. Phép tính này không có trên trang, sinh viên phải tự nối với lec12-s01-02.
- Số 5 và số 2: không rút ra được từ trang chiếu (lec12-s01-04b).

**{2, 9} ∩ {9, 12} = {9}** (lec12-s01-09): phần giao là bản ghi thỏa cả hai điều kiện. Kể lại được. "Mô hình: khối đọc, phép so" thì không có công thức đi kèm: không rút ra được chi phí từ trang chiếu (lec12-s01-09).

### Tóm tắt chỗ cần sửa trước

1. lec12-s01-04b: các số 9, 5, 2 và B+-Tree xuất hiện mà chưa có lời giải thích.
2. lec12-s01-09: không có công thức chi phí. Chưa biết giao tập bằng cách nào. Không có bảng dữ liệu để kiểm {2, 9}, {9, 12}.
3. lec12-s01-07: không thấy vì sao tìm nhị phân đi khối 2 → 3 → 4.
4. lec12-s01-06: trường hợp S = 10 không gắn với cách đọc cụ thể nào, và không có hình.
5. lec12-s01-10: phần lớn thuật ngữ chưa được dạy.

---

## Nhận xét và đề xuất theo trang

### lec12-s01-01 (trang tiêu đề)
- Câu dẫn "Chỉ mục cho biết cần đọc khối nào… khỏi đọc cả bảng" ngắn và đúng ý. Nên thêm con số làm "móc câu": *"Quét `takes` mất 44 ms; hệ cần ≤ 10 ms."* Như vậy ngay trang đầu sinh viên đã thấy khoảng cách cần lấp.

### lec12-s01-02 (Tiên quyết và quy ước)
- Dòng "Hàm băm" không được dùng trong mạch này. Trong toàn bài, nó chỉ cần ở mạch 3. Nên chuyển đi, hoặc ghi rõ "(dùng ở mạch 3)".
- `takes` xuất hiện mà không nói đó là bảng gì. Nên thêm một dòng: "takes(ID, course_id, …, grade): bảng đăng ký học của sinh viên".
- Nên thêm một dòng nối hai đơn giá: **t_S = 40·t_T** ("một lần định vị bằng 40 khối truyền"). Đây là lý do cốt lõi của cả mạch. Hiện nó chỉ xuất hiện ở mạch 2 (lec12-s02-01).
- Màu cam cho t_T và xanh cho t_S được giữ nhất quán trong cả mạch. Đây là điểm tốt, nên giữ nguyên.

### lec12-s01-03, lec12-s01-04 (Mục tiêu, Nội dung)
- Ổn. Có một chỗ lệch tên: mục "Mở đầu" ở đây, nhưng trong bảng bài tập về nhà (lec12-s06-05) mạch này lại tên "Hai bài toán tra cứu trên đĩa". Nên thống nhất. Tên "Hai bài toán tra cứu trên đĩa" nói được nhiều hơn.

### lec12-s01-06 (Bài toán: tìm bản ghi theo khóa trên đĩa)
- Công thức đứng trơ trọi, không có nhãn. Nên viết thành **"Thời gian đọc = b·t_T + S·t_S"**.
- "Nhận thêm bản ghi" có ở đầu vào nhưng không phản ánh vào yêu cầu. Nên ghi rõ: "cấu trúc phải vẫn đúng khi bảng được chèn thêm". Đây chính là lý do tệp xếp hỏng ở lec12-s02-05.
- Ba dòng số chưa gắn với tình huống nào. Nên đặt nhãn: "quét cả bảng" (400, 1); "đọc 10 khối liền" (10, 1); "đọc 10 khối rải rác, ví dụ theo chỉ mục không phân cụm" (10, 10).
- **Hình đề xuất** (thay cho câu "Trực quan" chỉ có chữ):
  - Hai hàng, mỗi hàng 10 ô khối.
  - Hàng trên: 10 ô liền nhau, một mũi tên xanh "định vị" chỉ vào ô đầu, rồi một mũi tên cam dài "truyền 10 khối".
  - Hàng dưới: 10 ô rải rác trên một dải dài, mỗi ô có mũi tên xanh riêng.
  - Bên phải mỗi hàng là một thanh thời gian cùng tỉ lệ: 5 ms và 41 ms.
  - Hiện dần theo lượt bấm: hàng trên, rồi hàng dưới.

### lec12-s01-07 (Ví dụ: câu hỏi)
- Câu hỏi trắc nghiệm có ba phương án là cách làm tốt.
- Hình không ghi tên bảng. Trên ảnh chỉ có "4 khối · 12 bản ghi", không có chữ "giảng viên". Nên ghi "bảng instructor, xếp theo ID".
- Các mũi tên ①②③ chưa giải thích vì sao đi khối 2 → 3 → 4. Đề xuất ghi chú nhỏ cạnh mỗi mũi tên:
  - ① "giữa = ⌊(1+4)/2⌋ = 2; 76766 > 33456 → bỏ khối 1–2"
  - ② "76766 > 76543 → bỏ khối 3"
  - ③ "thấy"

  Nếu muốn dành chi tiết cho mạch 2 (lec12-s02-03) thì ít nhất ghi "so với khóa lớn nhất của khối".
- Nên ghi nhãn trên đường quét: "1 lần định vị, đọc liền 4 khối".

### lec12-s01-08 (Ví dụ: lời giải)
- Hai thanh thời gian cùng tỉ lệ rất tốt: nhìn là thấy ngay "định vị chiếm gần hết".
- **Lỗi trực quan:** thanh tìm nhị phân vẽ ba đoạn định vị liền nhau rồi mới tới một đoạn truyền 0,3 ms. Cách vẽ này ngược với chính câu trên trang, "phải so xong mới biết khối kế". Nên vẽ xen kẽ: định vị | truyền | định vị | truyền | định vị | truyền. Như vậy cũng khớp với lec12-s01-04b, nơi mỗi ô là 4,1 ms.
- Nên thêm một dòng tổng quát: "khi b_r nhỏ, quét thắng; khi b_r lớn, nhị phân thắng". Đây là cầu nối sang lec12-s01-04b.

### lec12-s01-04b (Tình huống: hệ đăng ký môn học)
Đây là trang mang ý đồ chính của mạch nhưng cũng có nhiều lỗ hổng nhất.

**Nguồn gốc các số đọc chưa có.** Bốn phương trình bên trái không có nhãn, sinh viên phải dò theo giá trị để biết phương trình nào ứng với làn nào. Đề xuất viết:
- quét: 400·0,1 + 4 = 44
- nhị phân: (⌊log₂ 400⌋ + 1)·4,1 = 9·4,1 = 36,9
- B+-Tree: (4 mức + 1 bản ghi)·4,1 = 20,5 (ghi chú "4 mức: chứng minh ở mạch 2")
- 3 mức trên trong đệm: 2·4,1 = 8,2

**Chưa nói rõ đây là trường hợp xấu nhất.** Với khóa chính, quét dừng khi thấy bản ghi, nên trung bình chỉ đọc khoảng 200 khối: 4 + 20 = 24 ms, *nhanh hơn* nhị phân 36,9 ms. Sinh viên tinh ý sẽ hỏi đúng câu này. Nên ghi "(xấu nhất)" cạnh 44 và 36,9.

**Nên nêu một hệ quả trực tiếp:** 10 ms / 4,1 ms ≈ 2,4, nên **mỗi truy vấn chỉ được tối đa 2 lần đọc rời**. Câu này biến mốc 10 ms thành một yêu cầu thiết kế rõ ràng. Nó giải thích vì sao phải đưa 3 mức trên vào bộ đệm, và vì sao mạch 3 tìm cách đọc đúng 1 khối.

**Đề xuất trình bày lại làn B+-Tree.** Hiện B+-Tree đến quá sớm, khi chưa ai biết nó là gì. Có hai cách:
- (a) Thay hai làn B+-Tree bằng một làn đích "?" có độ dài ≤ 2 ô 4,1 ms, nằm trái vạch 10 ms, ghi "cần cấu trúc chỉ đọc ≤ 2 khối rời". Làn B+-Tree đầy đủ để dành cho lec12-s02-16 hoặc lec12-s06-01.
- (b) Nếu giữ hai làn B+-Tree, thêm một hình nhỏ ở góc: cây 4 mức, mỗi nút một khối, ~20 nhánh mỗi nút, ghi "chi tiết ở mạch 2".

**Sửa hình:**
- Ba ô "0 ms" nét đứt đang nằm *bên trái* gốc trục 0, tức ở vùng thời gian âm. Nên đặt chúng chồng tại mốc 0 với độ rộng 0, hoặc đưa thành chú thích bên dưới làn.
- Vạch 10 ms cắt ngang chữ "tìm nhị phân", "B+-Tree, đệm rỗng", "mức 3", "bản ghi". Nên dời nhãn sang trái hoặc làm vạch mờ đi khi đi qua chữ.
- Nhãn "gốc, mức 2, mức 3, lá, bản ghi" so le hai dòng nên khó gắn với từng ô. Nên ghi số 1–5 ngay trong ô và đặt chú giải bên dưới.

**Hiện dần theo lượt bấm:** vạch 10 ms trước → làn quét → làn nhị phân → làn đích (hoặc B+-Tree). Mỗi lượt bấm hiện kèm phương trình tương ứng bên trái.

### lec12-s01-09 (Bài toán: chọn bản ghi theo nhiều điều kiện)
- **Không có bảng dữ liệu** nên sinh viên không kiểm được Finance = {2, 9} và lương = {9, 12}. Đề xuất bảng instructor 12 dòng với các cột #, ID, name, dept_name, salary, chia 4 khối, tô hai cột dept_name và salary. Cột ID cũng nối với lec12-s01-07: bản ghi 12 là 98345, khối 4.
- Ghi rõ "lương **=** 80 000". Mạch 5 dùng "= 80 000", còn "≥ 90 000" là một điều kiện khác ở mạch 4.
- Tên giảng viên viết so le hai dòng dưới các ô nên khó biết tên nào ứng với ô nào (ví dụ "Srinivasan" nằm lệch giữa ô 1 và ô 2). Nên đặt tên ngay dưới từng ô, xoay chữ nghiêng nếu cần.
- **"Mô hình: khối đọc, phép so" thiếu công thức.** Nên đổi hai cụm "riêng Finance: khối 1, 3" và "giao trước: khối 3" ra mili giây bằng chính công thức của bài toán 1: 2·4,1 = 8,2 ms so với 1·4,1 = 4,1 ms. Khi đó bài toán 2 được nối với bài toán 1, và sinh viên thấy ngay giao trước có lợi.
- Đầu vào nhắc tới "và, hoặc, không" nhưng ví dụ chỉ có "và". Nên thêm hai dòng nhỏ: {2, 9} ∪ {9, 12} = {2, 9, 12}; {2, 9} ∖ {9, 12} = {2}.
- Trang chưa có câu hỏi kiểu bấm-trả-lời như lec12-s01-07 cho bài toán 1. Gợi ý câu hỏi: "Dùng một chỉ mục rồi lọc, hay giao trước: đọc mấy khối?"

### lec12-s01-10 (Ứng dụng)
- Phần lớn các ô dùng thuật ngữ chưa dạy: "trộn con trỏ", "giữ khi chèn", "ít dùng vì khoảng", "đủ vài từ khóa". Sinh viên đọc lần đầu sẽ không hiểu.
- Đề xuất đổi cột "Vai trò" thành **truy vấn mẫu bằng lời** và thêm cột **"mạch"**:
  - "tìm sinh viên 76766" → B+-Tree / băm → mạch 2, 3
  - "tên từ El Said tới Kim" → B+-Tree → mạch 2
  - "Finance *và* lương 80 000" → trộn → mạch 4
  - "đếm sinh viên điểm A học kỳ 1" → bitmap → mạch 5
  - "trang có ≥ 2 trong 3 từ khóa" → chỉ mục đảo → mạch 5
- Có thể nêu một hai hệ thật làm ví dụ (hệ quản trị CSDL quan hệ, máy tìm kiếm toàn văn) để làm rõ "vai trò trong hệ thống thật".

### lec12-s01-05 (Vấn đề trung tâm)
- **Lẫn hai bảng.** "Bảng 400 khối" là `takes`, nhưng ID = 76766 và name ∈ [El Said, Kim] lấy từ bảng giảng viên 12 bản ghi. `takes` không có cột name. Sinh viên sẽ không biết câu hỏi đang nói về bảng nào. Đề xuất: nói rõ từ đầu rằng có **hai bảng dùng suốt bài**: instructor 12 bản ghi / 4 khối để chạy tay, `takes` 10 000 bản ghi / 400 khối để đo thời gian. Nên tách thành một trang riêng ngay sau lec12-s01-02.
- "Nhiều điều kiện" nên cụ thể hóa bằng ví dụ đã có: "Finance và lương 80 000".
- Lỗi dàn trang: dấu "(" bị đẩy về cuối dòng 1, tách khỏi "ID = 76766".
- Trang chỉ có một khung chữ. Đề xuất biến nó thành **bản đồ lộ trình**: ba hàng (một khóa / khoảng / nhiều điều kiện), mỗi hàng có ba cột:
  - cách hiện có và thời gian: quét 44 ms, nhị phân 36,9 ms, đọc rồi lọc
  - đích: ≤ 10 ms, tức ≤ 2 lần đọc rời
  - mạch giải quyết: 2–3, 2, 4–5

  Hiện dần từng hàng. Trang này sẽ trở thành đích đến mà mạch 6 (lec12-s06-01) quay lại đối chiếu.

---

## Đối chiếu trình tự NT-DSFA-14

Mạch này là mạch mở đầu, không có thuật toán chính. Vì vậy cần áp trình tự ở mức **bài toán → ví dụ → ứng dụng**, và kiểm xem các thuật toán phụ (quét, tìm nhị phân) có đi vòng rút gọn không. Các chỗ lệch:

1. **Vấn đề trung tâm (lec12-s01-05) đặt ở cuối.** Mã trang cho thấy nó vốn đứng thứ 5. Trình tự hiện tại: tiên quyết → mục tiêu → nội dung → bài toán. Sinh viên gặp công thức và quy ước trước khi biết mình đang giải quyết vấn đề gì. Nên đưa một câu hỏi móc ngắn lên đầu (sau lec12-s01-04), và giữ cuối mạch một trang lộ trình như đề xuất ở trên.
2. **Bài toán 1:** bài toán (lec12-s01-06) → ví dụ (lec12-s01-07/08) → ứng dụng (lec12-s01-04b) đúng thứ tự. Nhưng ứng dụng lại dùng B+-Tree, chưa được định nghĩa: tham chiếu tới trước, lệch nguyên tắc "đi vòng".
3. **Bài toán 2 (lec12-s01-09):** bài toán và ví dụ dồn chung một trang. Không có bước ví dụ dạng câu hỏi rồi lời giải. Không có mô hình chi phí ra số như bài toán 1. Ứng dụng của nó bị trộn vào bảng chung lec12-s01-10, đặt sau cả hai bài toán. Kết quả là hai bài toán không đi cùng một khuôn.
4. **Ứng dụng (lec12-s01-10)** nêu vai trò của các cấu trúc chưa học (băm, bitmap, chỉ mục đảo, trộn), không gắn với truy vấn cụ thể. Nó lệch yêu cầu "vai trò của thuật toán trong hệ thống thật" theo cách sinh viên kể lại được.
5. **Thuật toán phụ (quét, tìm nhị phân) chưa đủ vòng rút gọn trong mạch này:**
   - Ý tưởng: có (lec12-s01-02 "so giữa, bỏ nửa").
   - Độ phức tạp: có (lec12-s01-06/08).
   - Mã giả: không có. Mã giả nằm ở lec12-s02-02.
   - Hai thuật toán này còn được dùng làm mốc so sánh mà không nêu trường hợp tốt nhất/xấu nhất/trung bình. Hệ quả: kết luận "nhị phân 36,9 < quét 44" chỉ đúng với trường hợp xấu nhất.
   - Có thể chấp nhận nếu coi chúng là kiến thức đã học. Khi đó lec12-s01-02 nên ghi rõ "mã giả: lec12-s02-02".
6. **Tính chất của bài toán:** tính chất then chốt t_S = 40·t_T (định vị đắt) có thể đọc ra từ số liệu nhưng không được phát biểu trong mạch, phải đợi tới lec12-s02-01. Vì mạch 2 mở đầu bằng các tính chất nên đây không hẳn là lệch. Tuy vậy một dòng nhắc ở lec12-s01-02 hoặc lec12-s01-08 sẽ giúp nối mạch.
7. **Không có bài tập cuối mạch.** Bảng bài tập về nhà (lec12-s06-05) có gán 12.1 cho "Hai bài toán tra cứu trên đĩa", nhưng mạch không có trang bài tập. Đề xuất một bài tập ngắn, ra số:
   - "Với thời gian định vị 4 ms và truyền 0,1 ms, tìm số khối b_r nhỏ nhất để tìm nhị phân (xấu nhất) nhanh hơn quét (xấu nhất)."
   - Đáp án: với 256 ≤ b_r < 512, nhị phân luôn tốn 9·4,1 = 36,9 ms, còn quét tốn 4 + 0,1·b_r. Hai bên hòa ở b_r = 329; nhị phân thắng từ b_r = 330.
   - Câu (b): "So với quét trung bình (dừng giữa bảng), `takes` 400 khối thì cách nào nhanh hơn?" Đáp án: quét, 24 ms so với ≈ 36,9 ms.
8. **Lặp nội dung với mạch 2:** ví dụ 76766 trên 4 khối (12,3 so với 4,4) xuất hiện lại gần nguyên vẹn ở lec12-s02-03. Nên phân vai: mạch 1 chỉ dùng ví dụ này để minh họa chi phí, mạch 2 mới chạy tay thuật toán và trỏ ngược "đã thấy ở lec12-s01-08".

---

## Đề xuất trình tự mới (tóm tắt)

1. lec12-s01-01: tiêu đề, kèm câu móc "44 ms so với 10 ms".
2. lec12-s01-02: tiên quyết, bỏ dòng băm, thêm t_S = 40·t_T.
3. **Trang mới "Hai bảng dùng suốt bài"**: instructor 12 dòng / 4 khối (đủ cột ID, name, dept, salary); `takes` 10 000 / 25 / 400.
4. lec12-s01-03, lec12-s01-04: mục tiêu, nội dung.
5. lec12-s01-05 rút gọn: câu hỏi trung tâm ba loại truy vấn.
6. lec12-s01-06: bài toán 1, có nhãn công thức và hình khối liền/khối rời.
7. lec12-s01-07 → lec12-s01-08: ví dụ 76766, ghi chú các bước nhị phân, thanh xen kẽ định vị/truyền.
8. lec12-s01-04b: tình huống 400 khối, nhãn "xấu nhất", "≤ 2 lần đọc rời", làn đích thay cho B+-Tree.
9. lec12-s01-09 tách đôi: (a) bài toán 2 và bảng dữ liệu; (b) ví dụ câu hỏi và lời giải, ra mili giây 8,2 so với 4,1.
10. lec12-s01-10: ứng dụng theo truy vấn mẫu và mạch giải quyết.
11. Trang lộ trình (lec12-s01-05 mở rộng) và bài tập cuối mạch.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |
