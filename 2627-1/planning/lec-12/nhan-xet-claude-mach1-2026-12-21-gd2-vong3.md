# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `471f385`; 6 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-21-gd2-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 6 trang của phần này, đúng thứ tự trình chiếu (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Bài 12, mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ"

*Tôi đọc 6 ảnh trong `trang/` và dùng `mach.md` để đọc đúng công thức. Nhận xét lần trước lấy từ `nhan-xet-truoc.md`. Vai trò của mạch trong cả bài lấy từ `cac-mach-khac.md`.*

*So với bản lần trước, chỉ trang `lec12-s01-04b` thay đổi, và chỉ ở ba nhãn trên biểu đồ:*
- *"quét" thành "quét: xấu nhất";*
- *thêm "mức trên: bộ đệm" cạnh thanh 2 khối rời;*
- *thêm "một khoảng mã" cạnh thanh 60 khối liền.*

*Năm trang còn lại giữ nguyên. Vẫn chưa trang nào có lượt bấm.*

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bảng `takes` có 10 000 bản ghi, nằm trong 400 khối liền nhau trên đĩa. Hệ thống phải trả lời 100 truy vấn nối tiếp mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính, nên mỗi truy vấn chỉ có 10 ms. Quét hết bảng mất 44 ms mỗi lượt, tức 4 400 ms cho 100 lượt, vượt xa một giây. Vì thế cần biết trước phải đọc khối nào.

Phần này đi theo thứ tự: ngân sách 10 ms → quét không kịp → 10 ms chỉ đủ cho tối đa 2 khối rời hoặc 60 khối liền → câu hỏi "cấu trúc nào chỉ ra các khối đó?" (`lec12-s01-04b`, `lec12-s01-05`).

*Ý 1 kể lại được trọn vẹn từ mặt trang.*

### 1.2. Các phương pháp và thuật toán

**Quét toàn bộ bảng (`lec12-s01-04b`)**
- *Ý tưởng:* đọc lần lượt mọi khối cho tới khi gặp bản ghi.
- *Từng bước:* định vị tới đầu bảng một lần (đoạn xanh), rồi truyền liền 400 khối (đoạn đỏ gạch).
- *Vì sao giải được:* khối nào cũng được xem, nên không bỏ sót.
- *Vì sao chưa đủ:* thanh 44 ms vượt xa vạch 10 ms.
- *Tiến bộ:* nhãn "quét: xấu nhất" trả lời được thắc mắc lần trước ("tìm theo khóa chính thì dừng sớm được mà?"). Giờ em hiểu 44 ms là trường hợp bản ghi nằm ở khối cuối hoặc không có.
- *Chỗ còn thiếu:* trung bình thì bao nhiêu, và trung bình có lọt dưới 10 ms không? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`). Thiếu này nhỏ, vì 24 ms vẫn > 10 ms.

**Đọc 2 khối rời: "chỉ mục" rồi "dữ liệu" (`lec12-s01-04b`, `lec12-s01-05`)**
- *Ý tưởng:* đọc một khối chỉ mục để biết bản ghi nằm ở khối nào, rồi đọc đúng khối đó.
- *Từng bước:* định vị và truyền khối chỉ mục, rồi định vị và truyền khối dữ liệu. Tổng 8,2 ms, dưới vạch 10 ms.
- *Khác quét ở đâu:* bỏ qua mọi khối không chứa bản ghi, đổi lại phải định vị hai lần.
- *Chỗ chưa rõ:*
  - Nhãn mới "mức trên: bộ đệm": em không biết "mức trên" là mức trên của cái gì. Trang chưa hề nói chỉ mục có nhiều mức. "Bộ đệm" cũng chưa được định nghĩa ở đâu. Em chỉ đoán lờ mờ rằng có một phần chỉ mục nằm sẵn trong bộ nhớ nên không tính vào thời gian. **Không rút ra được từ trang chiếu** (`lec12-s01-04b`).
  - Khối chỉ mục chứa gì? Từ khóa cần tìm, làm sao chọn ra số khối dữ liệu? Không có bản ghi thì sao? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).
  - Em thấy chi phí của hai lần đọc nhưng chưa thấy cách hai lần đọc đó *tìm ra* bản ghi.

**Đọc 60 khối liền (`lec12-s01-04b`, `lec12-s01-05`)**
- *Ý tưởng:* định vị một lần rồi truyền liền 60 khối, vừa chạm 10 ms.
- *Khác 2 khối rời:* đọc nhiều khối gấp 30 lần mà chỉ mất thêm 1,8 ms, vì chỉ định vị một lần.
- *Nhãn mới "một khoảng mã":* em hiểu là 60 khối này chứa một dải mã liên tiếp. Nhưng tình huống chỉ nói "mỗi truy vấn tìm **một** bản ghi theo khóa chính". Vậy ai cần đọc cả một khoảng mã? Đây là loại truy vấn khác, hay là cách tìm một bản ghi bằng cách đọc cả đoạn chứa nó? Làm sao biết đoạn nào mà không tốn thêm lần đọc? 60 khối ứng với bao nhiêu bản ghi? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).

**Tìm nhị phân (`lec12-s01-02`)**
- *Ý tưởng:* trên dãy đã xếp, so với phần tử giữa rồi bỏ một nửa.
- *Từng bước:* với 8 phần tử, phạm vi thu lại 8 → 4 → 2 → 1, mỗi mức một lần so, tổng 4 lần.
- *Chỗ chưa rõ:*
  - So với giá trị cụ thể nào? **Không rút ra được từ trang chiếu**. Với một mục ôn tiên quyết thì chấp nhận được.
  - Nó liên quan gì tới bài toán 10 ms? Nó không xuất hiện trên biểu đồ cũng như ở trang vấn đề. **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).

**Hàm băm (`lec12-s01-02`)**
- *Ý tưởng:* tính thẳng từ khóa ra thùng.
- *Chỗ chưa rõ:* thùng có phải một khối không? Băm có thể là câu trả lời cho "cấu trúc nào chỉ ra khối" không? **Không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

**B+-Tree, băm tĩnh và mở rộng, bitmap, chỉ mục đảo (`lec12-s01-03`, `lec12-s01-04`)**
- Em chỉ biết tên các cấu trúc và việc sẽ làm với chúng.
- Mỗi cấu trúc trả lời câu hỏi ở `lec12-s01-05` ra sao: **không rút ra được từ trang chiếu**.
- Cụm "nêu giả thiết làm nó hỏng" vẫn mơ hồ: "hỏng" là sai hay chậm?

### 1.3. Các công thức chính

- **t_T = 0,1 ms, t_S = 4 ms** (`lec12-s01-02`, chú giải màu trên `lec12-s01-04b`):
  - Định vị (xanh) tốn 4 ms mỗi lần, truyền (đỏ gạch) tốn 0,1 ms mỗi khối.
  - Cộng hai thứ lại ra thời gian đọc.
  - Định vị và truyền là thao tác vật lý gì, dữ liệu đi từ đĩa vào đâu: **không rút ra được từ trang chiếu** (`lec12-s01-02`).
- **n_r / f_r = b_r, tức 10 000 / 25 = 400** (`lec12-s01-02`): số bản ghi chia số bản ghi mỗi khối ra số khối. Số 400 được dùng cho thanh quét.
- **⌊log₂ s⌋ + 1** (`lec12-s01-02`):
  - Số lần chia đôi cho tới khi còn 1 phần tử, cộng lần so cuối.
  - Chuỗi 8 → 4 → 2 → 1 đánh số 1–4 khớp với kết quả.
  - Một lần so tốn một lần đọc khối hay không: **không rút ra được từ trang chiếu**.
- **1 000 / 100 = 10 ms** (`lec12-s01-04b`): một giây chia cho 100 truy vấn nối tiếp. Kết quả trở thành vạch nét đứt "10 ms mỗi lượt".
- **100 (4 + 400 · 0,1) = 4 400 ms > 1 000 ms** (`lec12-s01-04b`):
  - Trong ngoặc là một lượt quét xấu nhất: một lần định vị và 400 lần truyền.
  - Nhân 100 lượt rồi so với một giây. Kết luận: quét không theo kịp.
- **2 (4 + 0,1) = 8,2 ≤ 10 < 12,3 = 3 (4 + 0,1)** (`lec12-s01-05`): mỗi khối rời tốn 4,1 ms. Hai khối lọt ngân sách, ba khối thì vượt, nên tối đa là 2.
- **4 + 60 · 0,1 = 10 ≤ 10 < 10,1 = 4 + 61 · 0,1** (`lec12-s01-05`): định vị một lần, phần còn lại của ngân sách dành cho truyền. 60 khối chạm đúng 10 ms, 61 khối thì vượt.
- **Giả thiết ngầm:**
  - Chỉ tính thời gian đọc đĩa, bỏ qua tính toán trong RAM: **không rút ra được từ trang chiếu** (`lec12-s01-04b`).
  - "Mức trên: bộ đệm" là một giả thiết, nhưng là giả thiết về thứ chưa được giới thiệu (xem 1.2).

**Thắc mắc lớn nhất sau 6 trang:** biểu đồ đã ghi "chỉ mục → dữ liệu" và "mức trên: bộ đệm". Vậy chỉ mục trông thế nào, phần nào nằm trong bộ nhớ, để chỉ một lần đọc đĩa là biết khối dữ liệu?

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 3.1 (ưu tiên cao nhất): hình chạy một lần tra chỉ mục trên `lec12-s01-05`, sửa câu hỏi cuối | **Chưa làm** | `lec12-s01-05` giống hệt bản trước. Khoảng trống phía trên và dưới khung vẫn bỏ không. Câu hỏi "cấu trúc nào chỉ ra các khối đó?" vẫn không khớp với nhãn "chỉ mục" đã có trên thanh. |
| 3.2: cho 60 khối liền một ý nghĩa thuật toán | **Làm một phần, theo hướng khác** | Nhãn "một khoảng mã" chọn nghĩa *truy vấn khoảng*. Hướng này hợp với bài hơn đề xuất 7 đoạn lần trước, vì khớp với `lec12-s03-08` (tìm khoảng) và nhánh "Khoảng: cần phân cụm" ở `lec12-s06-03`. Nhưng tình huống chỉ có truy vấn điểm, nên nhãn này tạo thêm mâu thuẫn. Hai chữ cũng chưa đủ để sinh viên kể lại cách dùng. |
| 3.3: giả thiết "xấu nhất", "chỉ tính I/O", "chỉ mục chưa có trong RAM" | **Một phần** | "Xấu nhất" đã thêm và khớp với "Mô hình: trường hợp xấu nhất" ở `lec12-s02-06`. "Chỉ tính I/O" chưa có. Thay cho "chỉ mục chưa có trong RAM", trang ghi "mức trên: bộ đệm". Về nội dung, đây là giả thiết *đúng*: nó khớp với "B+-Tree, đệm: ba mức trên trong bộ nhớ, đọc lá và khối bản ghi" ở `lec12-s06-03b`, nơi đúng 2 khối cho 820 ms. Nhưng "mức" và "bộ đệm" chưa được định nghĩa ở mạch này: chỉ mục nhiều mức chỉ xuất hiện ở `lec12-s03-01`. |
| 3.4: lượt bấm cho `lec12-s01-04b` và `lec12-s01-05` | **Chưa làm** | Ba dòng công thức và ba thanh vẫn hiện cùng lúc. |
| 4: hình khối → RAM trên `lec12-s01-02` | **Chưa làm** | |
| 4: tìm nhị phân trên 8 giá trị cụ thể | **Chưa làm** | Vẫn là 8 → 4 → 2 → 1. |
| 4: ghi số lần định vị/truyền cạnh tên thanh; thêm "4,1" trên mỗi nửa thanh 8,2 ms | **Chưa làm** | Hai lát truyền 0,1 ms trên thanh 8,2 ms vẫn chỉ rộng khoảng 2 px. |
| 4: mũi tên điều hướng đè tiêu đề | **Chưa làm** | Mũi tên lên vẫn chạm chữ "HỌC" trên `lec12-s01-04b`. |
| 4: câu động cơ trên `lec12-s01-01`; sửa "làm nó hỏng" trên `lec12-s01-03` | **Chưa làm** | |

**Tóm lại:** vòng này chỉ thêm ba nhãn trên biểu đồ.
- "Xấu nhất" là sửa trọn vẹn và đúng chỗ.
- Hai nhãn còn lại *chỉ đúng hướng*: chúng báo trước hai ý then chốt của cả bài, là "giữ mức trên trong bộ đệm" (`lec12-s06-03b`) và "đọc liền một khoảng" (`lec12-s03-08`). Nhưng ở dạng hai, ba chữ không giải thích, chúng thành chỗ khó hiểu mới cho sinh viên.
- Đề xuất ưu tiên cao nhất (cho thấy một lần tra chỉ mục chạy ra sao) và lượt bấm vẫn chưa làm.

---

## 3. Cần sửa trước hết

### 3.1. Trên `lec12-s01-05`, chạy một lần tra chỉ mục hai mức, giải thích luôn "mức trên: bộ đệm" *(ưu tiên cao nhất)*

Nhãn "mức trên: bộ đệm" cho phép thay đề xuất lần trước bằng một hình *khớp với chính biểu đồ* và khớp với `lec12-s03-01`. Trang đó đã dùng "100 mục mỗi khối" và quy tắc "mốc lớn nhất không vượt".

**Hình "Tìm mã 61 437 trong `takes`"**, đặt dưới khung bất đẳng thức, nơi trang đang trống. Mã đăng ký không liên tiếp, nên không tính thẳng được số khối.

- **Hộp "bộ nhớ (bộ đệm)", viền nét đứt.**
  - Chứa mức trên: 4 mốc `10 004 → C1 · 33 120 → C2 · 56 892 → C3 · 79 305 → C4`.
  - Ghi chú: "đọc sẵn từ trước, 0 ms".
- **Tầng giữa, trên đĩa: 4 khối chỉ mục C1–C4.**
  - Mỗi khối 100 mục (mã đầu khối, số khối), vì 400 khối dữ liệu chia 100 mục mỗi khối thì được 4 khối.
  - Khối C3 vẽ mở rộng với vài ô: `… (61 210, B272) (61 498, B273) …`.
- **Tầng dưới: dãy 400 khối dữ liệu.** B272 tô đậm, các khối khác làm mờ.
- **Lượt bấm 1:** trong bộ nhớ, so `56 892 ≤ 61 437 < 79 305` thì chọn C3. Bộ đếm: "0 khối · 0 ms".
- **Lượt bấm 2:** mũi tên xanh "định vị" tới C3, rồi lát đỏ "truyền". Trong C3, so `61 210 ≤ 61 437 < 61 498` thì chọn B272. Bộ đếm: "1 khối · 4,1 ms". Lát này tô cùng màu với đoạn "chỉ mục" trên thanh 8,2 ms ở `lec12-s01-04b`.
- **Lượt bấm 3:** đọc B272, phóng to thành 25 ô mã, tô nổi 61 437. Bộ đếm: "2 khối · 8,2 ms ≤ 10". Lát này tô cùng màu với đoạn "dữ liệu".
- **Lượt bấm 4:** đổi khóa thành 61 440, không có trong bảng. Đường đi y hệt, đọc xong B272 kết luận "không có". Cùng chi phí 8,2 ms.

Sửa câu hỏi cuối thành câu nối sang các mạch sau:

> *"Chỉ mục này cố định. Khi chèn bản ghi mới, hay khi bộ đệm trống, còn giữ được 2 khối không?"*

Câu này dẫn thẳng tới khối tràn ở `lec12-s03-01b`, tới con số 20,5 ms khi "bộ đệm rỗng" ở `lec12-s03-07`, và tới 820 ms ở `lec12-s06-03b`.

### 3.2. Giải nghĩa "một khoảng mã" và đưa truy vấn khoảng vào tình huống *(ưu tiên cao)*

Hiện tình huống chỉ có truy vấn điểm, nên thanh "60 khối liền · một khoảng mã" không có ai dùng (`lec12-s01-04b`). Đề xuất hai sửa nhỏ:

- **Thêm một dòng vào tình huống** trên `lec12-s01-04b`: *"Thỉnh thoảng có truy vấn khoảng, ví dụ mọi đăng ký có mã từ 61 210 tới 75 000."*
- **Đổi nhãn bên phải thanh** thành *"một khoảng mã: 60 × 25 = 1 500 bản ghi liền nhau"*.

Trên `lec12-s01-05`, tách câu kết luận thành hai mục tiêu thiết kế:

> - Tra **một mã**: tối đa 2 khối rời (chỉ mục rồi dữ liệu).
> - Tra **một khoảng**: các bản ghi khớp phải nằm **liền nhau**, tối đa 60 khối (1 500 bản ghi), sau một lần tìm khối đầu.

Nếu làm hình ở mục 3.1, thêm **lượt bấm 5**: từ B272, một mũi tên đỏ chạy liền sang phải hết 60 khối, ghi "4 + 60 · 0,1 = 10 ms". Sinh viên khi đó thấy 60 khối liền là *bước tiếp theo* của cùng một lần tra cứu.

Lưu ý thêm: với một lần tìm khối đầu, tổng thực tế sẽ là 4,1 + 4 + 60 · 0,1 > 10 ms, hoặc phải đọc ít hơn 60 khối. Nên ghi rõ 60 là *trần cho phần đọc liền* để sinh viên khỏi cộng nhầm.

### 3.3. Thêm lượt bấm cho `lec12-s01-04b` và `lec12-s01-05` *(ưu tiên cao)*

Trên `lec12-s01-04b`, đề xuất 5 lượt bấm:
1. Tình huống, `1 000/100 = 10 ms` và vạch nét đứt.
2. Thanh "quét: xấu nhất" và dòng `100(…) = 4 400 > 1 000`.
3. Câu hỏi: *"Trong 10 ms, đọc được mấy khối, nếu mỗi khối ở một chỗ? Nếu các khối nằm liền nhau?"* Cho sinh viên đoán.
4. Thanh 2 khối rời và dòng 8,2 ms.
5. Thanh 60 khối liền.

Hai nhãn "mức trên: bộ đệm" và "một khoảng mã" nên hiện cùng lượt với thanh tương ứng.

Trên `lec12-s01-05`, cho hai dòng bất đẳng thức hiện trước, câu kết luận hiện sau, rồi tới hình ở mục 3.1.

### 3.4. Bổ sung giả thiết "chỉ tính I/O" *(sửa nhanh)*

Thêm một dòng nhỏ dưới tình huống trên `lec12-s01-04b`: *"Chỉ tính thời gian đọc đĩa. So khóa trong bộ nhớ coi như 0 ms."* Giả thiết này là điều kiện để bước "chọn C3 trong bộ nhớ: 0 ms" ở mục 3.1 hợp lệ.

---

## 4. Cải thiện trực quan khác

- **`lec12-s01-04b`, biểu đồ:**
  - Ghi số lần định vị và truyền dưới tên mỗi thanh: "1 định vị · 400 truyền", "2 định vị · 2 truyền", "1 định vị · 60 truyền".
  - Trên mỗi nửa thanh 8,2 ms, thêm ngoặc nhỏ ghi "4,1" để hai lát truyền rộng khoảng 2 px không bị bỏ sót.
  - Hạ tiêu đề xuống, hoặc chừa lề trên, để mũi tên điều hướng không đè chữ "HỌC".
- **`lec12-s01-02`, khối và bộ nhớ:** vẽ dãy ô B1…B400 dán nhãn "đĩa". Mũi tên xanh "định vị 4 ms" chỉ tới B272, mũi tên đỏ "truyền 0,1 ms" đưa B272 vào hộp "bộ nhớ", phóng thành 25 ô bản ghi. Hình này cho t_S, t_T và f_r một nghĩa vật lý, và định nghĩa luôn "bộ nhớ (bộ đệm)" mà `lec12-s01-04b` đang dùng.
- **`lec12-s01-02`, tìm nhị phân:** giữ ví dụ trừu tượng cũng được, vì `lec12-s02-05b` sẽ dạy kỹ. Chỉ nên thêm một dòng nối: *"Trên đĩa, mỗi lần so là một lần đọc khối rời 4,1 ms. Đủ nhanh không? → mạch 2."* Dòng này cho tìm nhị phân một chỗ trong bài toán 10 ms.
- **`lec12-s01-02`, hàm băm:** thêm nửa dòng *"thùng ≈ một khối: nếu đúng, chỉ cần 1 khối rời"*. Câu này báo trước thanh "băm, không tràn 410 ms" ở `lec12-s06-03b`.
- **`lec12-s01-01`:** thêm câu động cơ *"10 000 bản ghi, 100 lượt tìm mỗi giây: đọc cả bảng có kịp không?"*
- **`lec12-s01-03`:** sửa "nêu giả thiết làm nó hỏng" thành "nêu giả thiết mà khi vi phạm thì sai hoặc chậm". Cách nói này khớp với cột "Giả thiết không được bỏ" ở `lec12-s06-01`.

---

## 5. Thứ tự ưu tiên

1. **`lec12-s01-05`:** hình tra mã 61 437 qua chỉ mục hai mức, có mức trên trong bộ nhớ, kèm trường hợp không có. Sửa câu hỏi cuối.
2. **`lec12-s01-04b` và `lec12-s01-05`:** thêm truy vấn khoảng vào tình huống, giải nghĩa "một khoảng mã" (60 × 25 = 1 500 bản ghi), tách hai mục tiêu thiết kế.
3. **`lec12-s01-04b` và `lec12-s01-05`:** lượt bấm, giả thiết "chỉ tính I/O".
4. **`lec12-s01-02`:** hình đĩa → bộ nhớ, dòng nối tìm nhị phân và hàm băm sang bài toán 10 ms.
5. **`lec12-s01-01`, `lec12-s01-03`, biểu đồ:** câu động cơ, sửa "làm nó hỏng", ghi số lần, ngoặc 4,1, lề tiêu đề.

---

## 6. Chấm điểm

- **Ý đồ của mạch (8,5):** ý 1 kể lại trọn vẹn. Nhưng ý 2 vẫn còn nhiều chỗ "không rút ra được": chỉ mục chứa gì, "mức trên" là gì, 60 khối dùng vào việc gì. Vì vậy chưa đủ điều kiện từ 9.
- **Hiểu trực quan thuật toán (7,0):** "xấu nhất" làm rõ phép quét. Hai nhãn mới gợi ý cơ chế nhưng chưa cho thấy thuật toán chạy. Sinh viên vẫn chưa tự thực hiện được một lần tra cứu.
- **Mạch dẫn dắt (8,0):** thứ tự ngân sách → quét → cực đại → câu hỏi vẫn chặt. Chưa có lượt bấm. Nhãn "một khoảng mã" lệch khỏi tình huống chỉ có truy vấn điểm.
- **Trực quan hóa (8,0):** biểu đồ vẫn là điểm mạnh và có thêm nhãn. Chưa có hình khối, bộ nhớ hay chỉ mục.
- **Liên kết ví dụ–toán (8,5):** mọi phép tính bám số liệu `takes` và bám vào thanh tương ứng. Ý 3 còn thiếu nghĩa vật lý của t_S, t_T và giả thiết "chỉ tính I/O", nên chưa đủ điều kiện từ 9.
- **Cân bằng trực giác–chứng minh (8,5):** bất đẳng thức hai phía chứng minh gọn tính cực đại. Phần trực giác về cơ chế vẫn mỏng hơn phần chứng minh.
- **Từ lý thuyết đến thuật toán (7,0):** đã có mục tiêu thiết kế rõ, và hai nhãn mới cho thấy hướng (đệm, đọc liền). Nhưng chưa có một lần tra cứu nào chạy trên trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,0 |
