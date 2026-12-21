# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `96006cd`; 6 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach1-2026-12-21-gd2-vong1.md`.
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
Mình đã đọc xong 6 ảnh, `mach.md`, nhận xét lần trước và các mạch sau. Dưới đây là báo cáo đầy đủ.

---

# Nhận xét sau chỉnh sửa: Bài 12, mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ"

*Báo cáo dựa trên 6 ảnh trong `trang/`, đối chiếu công thức với `mach.md`. Nhận xét lần trước lấy từ `nhan-xet-truoc.md`. Vai trò của mạch trong bài lấy từ `cac-mach-khac.md`. Theo `mach.md`, cả 6 trang vẫn chưa có lượt bấm (không có dấu ⟨bấm k⟩).*

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bảng đăng ký môn học `takes` có 10 000 bản ghi nằm trong 400 khối liền nhau. Hệ thống phải trả lời 100 truy vấn nối tiếp mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính. Nếu lần nào cũng quét cả bảng thì mỗi lượt mất 44 ms, 100 lượt mất 4 400 ms, vượt xa 1 giây. Vì vậy cần một cách biết trước phải đọc khối nào. Phần này đi từ ngân sách 10 ms cho mỗi truy vấn, qua việc đếm xem 10 ms đủ đọc bao nhiêu khối (2 khối rời hoặc 60 khối liền), đến câu hỏi: cấu trúc nào chỉ ra được các khối đó?

*(Ý 1 giờ kể lại được trọn vẹn từ `lec12-s01-04b` và `lec12-s01-05`. Lần trước, sinh viên chỉ thấy vạch 10 ms trước khi biết nó từ đâu ra.)*

### 1.2. Các phương pháp và thuật toán

**Quét toàn bộ bảng (`lec12-s01-04b`)**
- *Ý tưởng:* đọc lần lượt mọi khối cho tới khi gặp bản ghi.
- *Từng bước:* định vị tới đầu bảng một lần (đoạn xanh), rồi truyền liền 400 khối (đoạn đỏ gạch dài).
- *Vì sao giải được:* khối nào cũng được xem, nên chắc chắn tìm thấy nếu bản ghi tồn tại.
- *Hạn chế:* trên biểu đồ, thanh 44 ms vượt xa vạch 10 ms.
- *Chỗ chưa rõ:* tìm theo khóa chính thì có thể dừng sớm, vậy vì sao vẫn tính đủ 400 khối? 44 ms là xấu nhất hay trung bình? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`).

**Đọc 2 khối rời: một khối chỉ mục, một khối dữ liệu (`lec12-s01-04b`, `lec12-s01-05`)**
- *Ý tưởng:* lần đọc đầu lấy chỉ mục để biết bản ghi nằm ở khối nào, lần đọc sau lấy đúng khối đó.
- *Từng bước:* định vị tới chỉ mục và truyền một khối, rồi định vị tới khối dữ liệu và truyền một khối. Hai nhãn "chỉ mục" và "dữ liệu" trên thanh 8,2 ms cho em biết thứ tự này.
- *Vì sao giải được:* chỉ hai lần định vị, 8,2 ms, nằm dưới vạch 10 ms.
- *Khác quét ở đâu:* không đọc các khối không chứa bản ghi. Đổi lại, phải định vị hai lần.
- *Chỗ chưa rõ:*
  - Khối chỉ mục chứa gì. Từ khóa cần tìm, làm sao chọn ra địa chỉ khối. Vì sao chỉ mục của 400 khối nằm vừa trong *một* khối. Làm sao biết bản ghi không tồn tại. **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).
  - Trang chiếu chỉ cho thấy chi phí của hai lần đọc, chưa cho thấy thuật toán chạy ra sao.

**Đọc 60 khối liền (`lec12-s01-04b`, `lec12-s01-05`)**
- *Ý tưởng:* định vị một lần rồi truyền liên tiếp 60 khối, vừa chạm 10 ms.
- *Khác 2 khối rời:* đọc được nhiều khối gấp 30 lần mà chỉ mất thêm 1,8 ms, vì chỉ định vị một lần.
- *Chỗ chưa rõ:* phương án này dùng vào việc tìm kiếm thế nào. Làm sao biết bản ghi nằm trong *đoạn* 60 khối nào, và ai cho biết điều đó mà không tốn thêm lần đọc. **Không rút ra được từ trang chiếu** (`lec12-s01-05`). Em chỉ hiểu đây là một "ngân sách", chưa hình dung được cấu trúc nào dùng nó.

**Tìm nhị phân (`lec12-s01-02`)**
- *Ý tưởng:* trên dãy đã xếp, so với phần tử giữa rồi bỏ một nửa.
- *Từng bước:* với 8 phần tử, phạm vi còn 8, 4, 2, 1. Mỗi mức là một lần so, tổng cộng 4 lần.
- *Chỗ chưa rõ:*
  - So với giá trị cụ thể nào, nửa nào bị bỏ. **Không rút ra được từ trang chiếu** (`lec12-s01-02`).
  - Tìm nhị phân liên quan gì tới bài toán 10 ms: nó không xuất hiện trên biểu đồ hay ở trang vấn đề trung tâm. **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).

**Hàm băm (`lec12-s01-02`)**
- *Ý tưởng:* tính thẳng từ khóa ra thùng.
- *Chỗ chưa rõ:* thùng là một khối hay nhiều khối. Vì sao băm có thể là câu trả lời cho "cấu trúc nào chỉ ra khối". **Không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

**B+-Tree, băm tĩnh và băm mở rộng, bitmap, chỉ mục đảo (`lec12-s01-03`, `lec12-s01-04`)**
- Em chỉ biết tên và việc sẽ làm (tra cứu, chèn, chứng minh, trộn).
- Mỗi cấu trúc trông thế nào và trả lời câu hỏi ở `lec12-s01-05` ra sao. **Không rút ra được từ trang chiếu** (`lec12-s01-03`, `lec12-s01-04`).
- Cụm "nêu giả thiết làm nó hỏng" trong mục tiêu 5: em không rõ "hỏng" là trả lời sai hay chạy chậm.

### 1.3. Các công thức chính

- **t_T = 0,1 ms, t_S = 4 ms** (`lec12-s01-02`, chú giải màu trên `lec12-s01-04b`):
  - t_T là thời gian truyền một khối (màu đỏ gạch), t_S là thời gian định vị (màu xanh).
  - Em cộng chúng lại để ra thời gian một lần đọc.
  - Định vị và truyền là thao tác vật lý gì, dữ liệu đi từ đâu tới đâu. **Không rút ra được từ trang chiếu** (`lec12-s01-02`).

- **n_r / f_r = b_r, tức 10 000 / 25 = 400** (`lec12-s01-02`):
  - Số bản ghi chia cho số bản ghi trong một khối ra số khối.
  - Số 400 dùng cho thanh "quét".
  - Phép chia không hết thì làm tròn ra sao: không có trên trang, nhưng ví dụ này chia hết nên không cản trở.

- **⌊log₂ s⌋ + 1** (`lec12-s01-02`):
  - log₂ s đếm số lần chia đôi, ⌊·⌋ lấy phần nguyên, +1 là lần so với phần tử cuối cùng.
  - Ví dụ 8 → 4 → 2 → 1 có đánh số 1–4 khớp với kết quả 4.
  - Với s không phải lũy thừa của 2 thì sao, và một lần so có tốn một lần đọc khối không. **Không rút ra được từ trang chiếu** (`lec12-s01-02`).

- **1 000 / 100 = 10 ms** (`lec12-s01-04b`): một giây có 1 000 ms, chia đều cho 100 truy vấn nối tiếp. Kết quả là vạch nét đứt "10 ms mỗi lượt".

- **100 (4 + 400 · 0,1) = 4 400 ms > 1 000 ms** (`lec12-s01-04b`):
  - Trong ngoặc là một lượt quét: một lần định vị, rồi 400 lần truyền mỗi lần 0,1 ms.
  - Nhân 100 lượt, rồi so với 1 giây. Kết luận: quét không theo kịp.

- **2 (4 + 0,1) = 8,2 ≤ 10 < 12,3 = 3 (4 + 0,1)** (`lec12-s01-04b`, `lec12-s01-05`):
  - Mỗi khối rời tốn một lần định vị cộng một lần truyền, tức 4,1 ms.
  - Hai khối vừa đủ, khối thứ ba đã vượt 10 ms, nên 2 là số lớn nhất.

- **4 + 60 · 0,1 = 10 ≤ 10 < 10,1 = 4 + 61 · 0,1** (`lec12-s01-05`):
  - Một lần định vị, phần còn lại của ngân sách dành cho truyền.
  - 60 khối chạm đúng 10 ms, khối thứ 61 vượt, nên 60 là số lớn nhất.

- **Câu "Mỗi truy vấn không quá 10 ms là đủ"** (`lec12-s01-05`): em hiểu nếu từng lượt không quá 10 ms thì trung bình cũng không quá 10 ms. Đây là điều kiện đủ, không phải điều kiện bắt buộc.

- **Còn thiếu:**
  - Các con số chỉ tính thời gian I/O và bỏ qua tính toán trong RAM. Giả thiết này **không rút ra được từ trang chiếu** (`lec12-s01-04b`).
  - Khối chỉ mục tốn đúng 4,1 ms với giả thiết chỉ mục chưa có trong RAM. Giả thiết này cũng **không rút ra được từ trang chiếu** (`lec12-s01-04b`).

**Thắc mắc lớn nhất của em sau 6 trang:** biểu đồ đã ghi "chỉ mục → dữ liệu". Vậy chỉ mục trông thế nào để một lần đọc là đủ biết khối dữ liệu?

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 2.1 / 3.3: phân biệt trung bình với giới hạn từng lượt | **Đã làm tốt** | `lec12-s01-05` ghi "Mỗi truy vấn không quá 10 ms là đủ". Chữ "đủ" đặt đúng chiều suy luận. |
| 3.3: cho thấy vì sao dừng ở 2 và 60 | **Đã làm rất tốt** | Hai chuỗi bất đẳng thức `… ≤ 10 < 12,3 = 3(4+0,1)` và `… ≤ 10 < 10,1 = 4+61·0,1` chứng minh 2 và 60 là *lớn nhất*. Cách này gọn hơn phép tính ngược đã đề xuất. |
| 3.2: đặt ngân sách trước khi so sánh, khôi phục 4 400 ms | **Đã làm** | Trên `lec12-s01-04b`, thứ tự dòng đã là ngân sách → quét × 100 → 2 khối rời → biểu đồ. Cụm "nối tiếp" thêm giả thiết một thiết bị phục vụ lần lượt. Tuy vậy, chưa có lượt bấm nên mọi thứ hiện cùng lúc. |
| 2.3: phép tính 8,2 ms trình bày hai lần | **Còn nguyên** | 8,2 xuất hiện ở cả `lec12-s01-04b` và `lec12-s01-05`. Nay hai lần có vai trò khác nhau (kiểm tra, rồi chứng minh cực đại), nên chấp nhận được. |
| 3.1: minh họa một lần tra chỉ mục hoàn chỉnh | **Làm một phần nhỏ** | Thanh "2 khối rời" giờ ghi "chỉ mục" và "dữ liệu". Đây là bước đúng hướng: hai lần đọc đã có mục đích. Nhưng vẫn chưa có hình khối chỉ mục, mốc khóa, mũi tên tới khối dữ liệu hay trường hợp không tìm thấy. Nhãn này còn vô tình trả lời trước câu hỏi "cấu trúc nào?" mà không giải thích gì. |
| 4.3: tinh chỉnh biểu đồ | **Một phần** | Chú giải đã ghi đơn giá ("định vị 4 ms", "truyền 0,1 ms một khối"), vạch ghi "10 ms mỗi lượt". Chưa ghi số lần định vị / truyền cạnh tên thanh. Hai lát truyền 0,1 ms trên thanh 8,2 ms vẫn chỉ rộng chừng 2 px. |
| 2.5: giả thiết mô hình | **Một phần** | Đã có: "nối tiếp", "400 khối liền nhau", "theo khóa chính". Chưa có: "chỉ tính I/O", "quét hết = xấu nhất", "chỉ mục chưa có trong RAM". |
| 4.1, 4.2: hình khối và RAM; 3 khối liền so với 3 khối rời | **Chưa làm** | `lec12-s01-02` vẫn chỉ ghi tên t_T, t_S. |
| 5.1: tìm nhị phân trên 8 giá trị cụ thể | **Chưa làm** | Vẫn là 8 → 4 → 2 → 1. |
| 2.8: đưa tình huống lên đầu, gộp hai danh sách, sửa "làm nó hỏng" | **Chưa làm** | `lec12-s01-01`, `lec12-s01-03` và `lec12-s01-04` không đổi. |
| 2.9: lượt bấm | **Chưa làm** | Không trang nào có ⟨bấm k⟩. |
| 5.2: mỗi cấu trúc gắn với một thao tác | **Chưa làm** | |

**Tóm lại:** vòng này sửa rất tốt phần *lập luận số*. Ngân sách đứng trước, 4 400 ms được khôi phục, 2 và 60 được chứng minh là cực đại, "đủ" đặt đúng chỗ. Phần *trực giác thuật toán* thì gần như chỉ tiến thêm hai nhãn chữ trên một thanh. Khoảng trống chính vẫn như lần trước: sinh viên biết hai lần đọc tốn 8,2 ms nhưng chưa thấy hai lần đọc đó tìm ra bản ghi như thế nào.

---

## 3. Cần sửa trước hết

### 3.1. Dùng khoảng trống của `lec12-s01-05` để chạy một lần tra chỉ mục *(ưu tiên cao nhất)*

`lec12-s01-05` hiện chỉ dùng khoảng 40% chiều cao trang, phía trên và dưới khung còn trống nhiều. Đề xuất thêm hình **"Tìm mã 6 789 trong `takes`"** đặt dưới khung (giả định mỗi đăng ký có một mã duy nhất, tệp xếp theo mã):

- **Tầng trên: một khối chỉ mục**, vẽ thành dải ô ngang, mỗi ô là cặp (mã đầu khối, số khối). Chỉ vẽ vài ô tiêu biểu: `… (6 702, B271) (6 776, B272) (6 850, B273) …`. Nhãn bên cạnh: "400 mục, vừa một khối". Dưới góc ghi nhỏ: "400 mục × 8 B = 3 200 B < 4 KB".
- **Tầng dưới: dãy 400 khối dữ liệu**, B272 tô đậm, các khối khác mờ.
- **Lượt bấm 1:** khối chỉ mục được tô viền xanh, có mũi tên "định vị + truyền: 4,1 ms". Câu hỏi: "6 789 nằm ở khối nào?"
- **Lượt bấm 2:** tô sáng hai mốc 6 776 và 6 850, kèm dòng `6 776 ≤ 6 789 < 6 850 ⇒ B272`.
- **Lượt bấm 3:** mũi tên từ ô (6 776, B272) xuống khối B272. Phóng to khối này thành dãy `6 776 … 6 789 … 6 800`, tô nổi 6 789. Bộ đếm "2 khối · 8,2 ms".
- **Lượt bấm 4:** đổi khóa thành 6 790, giả định khóa này không có trong khối. Vẫn chọn B272, đọc xong kết luận "không có". Bước này phân biệt "khối *có thể* chứa" với "bản ghi *có* tồn tại".

Đặt câu hỏi cuối thành câu mở: *"Nếu chỉ mục lớn hơn một khối, hoặc bảng liên tục được chèn thêm, chỉ mục còn tìm được trong 2 lần đọc không?"* Câu này dẫn thẳng tới chỉ mục nhiều mức ở `lec12-s03-01` và tới khối tràn ở `lec12-s03-01b`, vốn dùng đúng mô hình (mốc, khối).

Đồng thời, sửa câu hỏi hiện tại "cấu trúc nào chỉ ra các khối đó?" (`lec12-s01-05`). Thanh 8,2 ms đã ghi "chỉ mục", nên câu hỏi nên chuyển thành *"Chỉ mục phải chứa gì để một lần đọc đủ chỉ ra khối dữ liệu?"*

### 3.2. Cho phương án 60 khối liền một ý nghĩa thuật toán *(ưu tiên cao)*

Hiện 60 khối liền chỉ là một con số trong ngân sách. Sinh viên không biết dùng nó làm gì (`lec12-s01-05`). Đề xuất thêm một dòng hoặc hình nhỏ cạnh thanh "60 khối liền" trên `lec12-s01-04b`:

> Chia 400 khối thành 7 đoạn ≤ 60 khối. Giữ 7 mốc khóa trong RAM, chọn đoạn, định vị một lần, đọc liền cả đoạn: ≤ 10 ms.

Hình mô tả: dải 400 khối chia 7 đoạn bằng vạch đứng, phía trên là hộp nhỏ "RAM: 7 mốc". Mũi tên chỉ vào đoạn thứ 5 và tô sáng đoạn đó.

Ý này giúp sinh viên thấy hai cách tiêu ngân sách: đọc chỉ mục từ đĩa (2 khối rời), hoặc giữ một chỉ mục rất nhỏ trong RAM rồi quét một đoạn (60 khối liền). Nó cũng chuẩn bị sẵn ý "giữ mức trên trong bộ nhớ" ở `lec12-s06-03b`.

### 3.3. Bổ sung ba giả thiết còn thiếu trên `lec12-s01-04b` *(ưu tiên cao, sửa nhanh)*

Thêm một dòng nhỏ dưới câu tình huống: *"Chỉ tính thời gian đọc đĩa; chỉ mục và dữ liệu đều chưa có trong RAM."*

Đổi nhãn thanh "quét" thành **"quét hết (xấu nhất)"**. Có thể thêm chú thích nhỏ: *"dừng giữa chừng trung bình 4 + 200 · 0,1 = 24 ms, vẫn > 10"*. Chú thích này chặn trước câu hỏi "tìm theo khóa chính thì dừng sớm được mà?", đồng thời khớp với quy ước "trường hợp xấu nhất" ở `lec12-s02-06`.

### 3.4. Tổ chức lượt bấm cho `lec12-s01-04b` và `lec12-s01-05` *(ưu tiên cao)*

Hiện sinh viên thấy cùng lúc 3 dòng công thức và 3 thanh, không có lúc nào để đoán trước. Đề xuất 5 lượt bấm cho `lec12-s01-04b`:

1. Tình huống, rồi `1 000/100 = 10 ms`, kèm vạch đứt.
2. Thanh "quét hết", rồi dòng `100(…) = 4 400 > 1 000`.
3. Câu hỏi: *"10 ms đọc được mấy khối nếu mỗi khối ở một chỗ khác nhau?"*
4. Thanh 2 khối rời và dòng 8,2 ms.
5. Thanh 60 khối liền.

Ở `lec12-s01-05`, cho hai dòng bất đẳng thức hiện trước, câu kết luận "tối đa 2 khối rời hay 60 khối liền" hiện sau. Hiện kết luận đứng *trước* phép tính.

---

## 4. Cải thiện trực quan khác

- **`lec12-s01-02`: hình khối và RAM** (vẫn chưa làm). Bên trái vẽ dãy ô B1…B400 dán nhãn "đĩa". Mũi tên xanh "định vị 4 ms" chỉ tới B17. Mũi tên đỏ gạch "truyền 0,1 ms" đưa B17 sang hộp "RAM", phóng to thành 25 ô bản ghi. Hình này cho t_S, t_T và f_r = 25 một nghĩa vật lý, và là nơi duy nhất trong mạch nói "khối" là gì.
- **`lec12-s01-02`: tìm nhị phân trên giá trị cụ thể.** Dùng 8 khóa, ví dụ `5 36 70 102 140 172 208 250`, tìm 250. Mỗi bước tô phần tử giữa và làm mờ nửa bị bỏ, đánh số 1–4 như hiện tại. Thêm một dòng nối sang bài toán: *"Trên 400 khối, mỗi lần so là một lần đọc khối rời 4,1 ms. Bao nhiêu lần? → mạch 2."*
- **`lec12-s01-04b`: một thanh nhị phân dạng câu hỏi.** Tùy chọn: thêm thanh mờ nét đứt "tìm nhị phân: ? ms (mạch 2)". Tìm nhị phân trong phần tiên quyết khi đó có chỗ trên biểu đồ, mà đáp số 36,9 ms vẫn để dành cho `lec12-s02-06`.
- **`lec12-s01-04b`: biểu đồ.**
  - Ghi số lần cạnh tên thanh: "quét hết · 1 định vị, 400 truyền", "2 khối rời · 2 định vị, 2 truyền", "60 khối liền · 1 định vị, 60 truyền". Sinh viên khi đó tự đếm được thay vì chỉ đọc độ dài.
  - Thêm ngoặc nhỏ "4,1" trên mỗi nửa thanh 8,2 ms để không bỏ sót hai lát truyền.
  - Mũi tên điều hướng ở mép trên đang đè gần chữ "MÔN HỌC" của tiêu đề. Nên lùi tiêu đề sang trái hoặc xuống thấp hơn.
- **`lec12-s01-01`.** Thêm một dòng tạo động cơ dưới câu giới thiệu: *"10 000 bản ghi, 100 lượt tìm mỗi giây: đọc cả bảng có kịp không?"* Như vậy sinh viên mang câu hỏi theo qua hai trang danh sách.
- **`lec12-s01-03` và `lec12-s01-04`.**
  - Sửa "nêu giả thiết làm nó hỏng" thành "nêu giả thiết mà khi vi phạm thì sai hoặc chậm", cho khớp với cột "Giả thiết không được bỏ" ở `lec12-s06-01`.
  - Nếu cần chỗ cho hình ở 3.1, có thể gộp hai trang thành sơ đồ bốn nhánh theo loại truy vấn (một khóa / khoảng / nhiều điều kiện / từ khóa), báo trước cây chọn cấu trúc ở `lec12-s06-03`.

---

## 5. Thứ tự ưu tiên

1. **`lec12-s01-05`:** hình tra chỉ mục mã 6 789 (hai lần đọc có mục đích, có trường hợp không tìm thấy). Sửa câu hỏi cuối.
2. **`lec12-s01-04b`:** thêm giả thiết "chỉ tính I/O, chưa có trong RAM", đổi nhãn "quét hết (xấu nhất)", tổ chức lượt bấm.
3. **`lec12-s01-04b` hoặc `lec12-s01-05`:** cho 60 khối liền một cách dùng (7 đoạn, mốc trong RAM).
4. **`lec12-s01-02`:** hình đĩa → RAM cho một khối. Tìm nhị phân trên 8 giá trị cụ thể, nối sang "mỗi lần so là một lần đọc".
5. **`lec12-s01-01`, `lec12-s01-03`, `lec12-s01-04`:** câu hỏi động cơ ở trang đầu, sửa "làm nó hỏng", gộp danh sách nếu cần chỗ.

---

## 6. Chấm điểm

- **Ý đồ của mạch (8,5):** ý 1 của phần kể lại đã trọn vẹn. Vấn đề, lý do và hướng đi đều đọc được từ mặt trang. Nhưng ý 2 còn nhiều chỗ "không rút ra được": chỉ mục chứa gì, 60 khối dùng thế nào. Vì vậy chưa đủ điều kiện từ 9 trở lên.
- **Hiểu trực quan thuật toán (6,5 → 7,0):** nhãn "chỉ mục | dữ liệu" đã cho hai lần đọc một vai trò. Vẫn chưa thấy thuật toán chạy.
- **Mạch dẫn dắt (7,5 → 8,0):** đi theo thứ tự ngân sách → quét × 100 → điều kiện đủ → cực đại → câu hỏi, khá chặt. Hai trang danh sách vẫn chen giữa, và chưa có lượt bấm.
- **Trực quan hóa (8,0):** biểu đồ vẫn là điểm mạnh, có thêm nhãn và đơn giá. Chưa có hình khối, RAM hay chỉ mục.
- **Liên kết ví dụ–toán (8,5 → 8,5):** mọi phép tính bám vào số liệu `takes` và vào thanh tương ứng. Ý 3 còn thiếu nghĩa vật lý của t_S, t_T và giả thiết "chưa có trong RAM", nên chưa đủ điều kiện từ 9.
- **Cân bằng trực giác–chứng minh (8,0 → 8,5):** các bất đẳng thức hai phía chứng minh gọn tính cực đại. Phần trực giác về cơ chế còn mỏng hơn phần chứng minh.
- **Từ lý thuyết đến thuật toán (6,5 → 7,0):** đã có mục tiêu thiết kế rõ (≤ 2 khối rời hoặc ≤ 60 khối liền). Sinh viên chưa thực hiện được một lần tra cứu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,0 |
