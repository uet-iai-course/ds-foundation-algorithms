# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fe77637`; 6 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-22-gd2-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Những gì đã đổi so với bản nhận xét lần trước** (so ảnh và `mach.md` với `nhan-xet-truoc.md`):

- **`lec12-s01-05`:** thêm dòng công thức thứ hai: (⌊log₂ 400⌋ + 1)(4 + 0,1) ≤? 10. Câu hỏi cuối giữ nguyên.
- **`lec12-s01-04b`, biểu đồ hai làn:**
  - Nửa trước của thanh 8,2 ms có ngoặc ghi "chỉ mục", nửa sau có ngoặc ghi "dữ liệu". Mỗi nửa thanh ghi "4 + 0,1".
  - Dưới tên làn có thêm "1 định vị" (làn quét) và "2 định vị" (làn 2 khối rời).
- **Không đổi:** `lec12-s01-01`, `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04`. Vẫn chưa có lượt bấm nào. `lec12-s01-05` vẫn chưa có hình, phía trên và phía dưới khung vẫn trống.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bảng `takes` có 10 000 bản ghi, 25 bản ghi một khối, nên nằm trên 400 khối liền nhau. Hệ thống phải trả lời 100 truy vấn nối tiếp mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính. Vậy mỗi truy vấn chỉ có 10 ms thời gian đọc đĩa. Quét cả bảng mất 44 ms nên không kịp. Mỗi khối nằm riêng một chỗ tốn 4,1 ms, nên mỗi truy vấn đọc được tối đa 2 khối rời.

Phần này đi theo thứ tự: ngân sách 10 ms → quét thua → giới hạn 2 khối rời → thử tìm nhị phân (≤? 10) → hỏi cấu trúc nào chỉ ra được 2 khối đó.

*Kể lại trọn vẹn được. So với lần trước, thêm được bước "thử tìm nhị phân".*

### 1.2. Các phương pháp và thuật toán

**Quét toàn bộ (`lec12-s01-04b`)**
- *Ý tưởng:* đọc lần lượt mọi khối.
- *Từng bước:* dời đầu đọc tới đầu bảng một lần (đoạn xanh, ghi "1 định vị"), rồi chuyển liền 400 khối sang bộ nhớ (đoạn đỏ, "400 khối").
- *Vì sao giải được:* không bỏ sót bản ghi nào. Nhãn "xấu nhất" ứng với bản ghi nằm ở khối cuối.
- *Vì sao chưa đủ:* thanh 44 ms vượt xa vạch 10 ms.

**Đọc 2 khối rời: một khối chỉ mục, một khối dữ liệu (`lec12-s01-04b`)**
- *Ý tưởng:* đọc một khối chỉ mục để biết bản ghi nằm ở khối dữ liệu nào, rồi đọc đúng khối đó.
- *Từng bước:* nhờ ngoặc mới, em đọc được: khối chỉ mục tốn một lần dời đầu đọc cộng một lần truyền (4 + 0,1), khối dữ liệu cũng vậy, tổng 8,2 ms, dưới vạch 10 ms.
- *Khác quét ở đâu:* bỏ qua 398 khối không liên quan, đổi lại phải dời đầu đọc 2 lần thay vì 1.
- *Chỗ chưa kể lại được:*
  - Khối chỉ mục chứa gì? Có khóa trong tay, làm sao biết đọc khối chỉ mục nào và từ đó ra khối dữ liệu nào? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).
  - "Mức trên trong bộ nhớ": mức trên của cái gì, có mấy mức, vì sao giữ được trong bộ nhớ? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`).
  - Em thấy *giá* của 2 lần đọc nhưng chưa thấy 2 lần đọc đó *tìm ra* bản ghi như thế nào.

**Tìm nhị phân (`lec12-s01-02`, `lec12-s01-05`)**
- *Ý tưởng:* trên dãy đã xếp, so với phần tử giữa rồi bỏ một nửa.
- *Từng bước:* với 8 phần tử, phạm vi thu lại 8 → 4 → 2 → 1, tức 4 lần so.
- *Áp vào bài toán (mới):* dòng thứ hai ở `lec12-s01-05` lấy công thức số lần so với s = 400 rồi nhân với (4 + 0,1). Em tự suy ra hai điều:
  - Tìm nhị phân chạy trên 400 khối.
  - Mỗi lần so tốn một khối rời.

  Em tính: 2⁸ = 256 ≤ 400 < 512, nên ⌊log₂ 400⌋ + 1 = 9 và 9 · 4,1 = 36,9 > 10. Vậy tìm nhị phân không đạt. **Lần trước chỗ này không rút ra được, nay rút ra được.**
- *Còn thiếu:* vì sao mỗi lần so phải dời đầu đọc lại, chứ không đọc liền như khi quét? **Không rút ra được từ trang chiếu** (`lec12-s01-05`). Mạch 2 có giải thích ở `lec12-s02-05`, nên ở trang mở đầu thiếu chỗ này cũng chấp nhận được.
- *Khác quét:* đọc ít khối hơn (9 so với 400), nhưng mỗi khối tốn một lần dời đầu đọc.

**Hàm băm (`lec12-s01-02`)**
- *Ý tưởng:* tính thẳng từ khóa ra thùng.
- Thùng có phải là một khối không? Băm có phải là "cấu trúc nào" trong câu hỏi không? **Không rút ra được từ trang chiếu** (`lec12-s01-02`).

**B+-Tree, băm, bitmap, chỉ mục đảo (`lec12-s01-03`, `lec12-s01-04`)**
- Em mới biết tên, chấp nhận được ở trang mở đầu.
- "Nêu giả thiết làm nó hỏng" vẫn mơ hồ: "hỏng" là cho kết quả sai hay chỉ chậm?

### 1.3. Các công thức chính

- **t_T = 0,1 ms, t_S = 4 ms** (`lec12-s01-02`)
  - Truyền là chuyển một khối từ đĩa sang bộ nhớ. Định vị là dời đầu đọc.
  - Nghĩa này chỉ có ở chú giải của `lec12-s01-04b`. Tại chỗ định nghĩa (`lec12-s01-02`) không ghi nghĩa.
- **10 000 / 25 = 400** (`lec12-s01-02`): số bản ghi chia số bản ghi mỗi khối ra số khối.
- **⌊log₂ s⌋ + 1** (`lec12-s01-02`): số lần chia đôi cho tới khi còn 1 phần tử, cộng lần so cuối. Chuỗi 8 → 4 → 2 → 1 đánh số 1–4 khớp với kết quả.
- **1 000 / 100 = 10 ms** (`lec12-s01-04b`): một giây chia cho 100 truy vấn nối tiếp. Kết quả là vạch nét đứt "10 ms mỗi lượt".
- **100 (4 + 400 · 0,1) = 4 400 > 1 000** (`lec12-s01-04b`): trong ngoặc là một lượt quét, gồm một lần định vị (xanh) và 400 lần truyền (đỏ). Nhân 100 lượt rồi so với một giây.
- **2 (4 + 0,1) = 8,2 ≤ 10 < 12,3 = 3 (4 + 0,1)** (`lec12-s01-05`): mỗi khối rời tốn 4,1 ms. Hai khối lọt ngân sách, ba khối vượt, nên tối đa là 2. Hai khối đó là "chỉ mục" và "dữ liệu", theo ngoặc trên thanh.
- **(⌊log₂ 400⌋ + 1)(4 + 0,1) ≤? 10** (`lec12-s01-05`): nhân tử đầu là số khối tìm nhị phân phải đọc trên 400 khối, nhân tử sau là giá một khối rời.
  - Kể lại được, nhưng phải tự ghép với `lec12-s01-02`. Trên trang không có nhãn nào nói "400 ở đây là số khối".
  - Kết quả 9 và 36,9 ms không ghi ra. Nếu đây là câu đố để lớp tự tính thì chấp nhận được.

**Thắc mắc lớn nhất sau 6 trang (vẫn như lần trước):** chỉ mục trông như thế nào, và vì sao đọc một khối chỉ mục là biết bản ghi ở khối dữ liệu nào?

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 3.2: câu hỏi dự đoán "tìm nhị phân trên 400 khối, mỗi lần so một khối rời: cần mấy khối?" (`lec12-s01-05`) | **Làm phần lớn, tốt** | Thay hai dòng chữ bằng một dòng công thức "≤?", gọn hơn. Sinh viên tự tính được 9 > 2. Còn ba chỗ yếu, xem 3.2. |
| 3.1: hình tra chỉ mục ở `lec12-s01-05` (ưu tiên cao nhất) | **Chưa làm** | Trang vẫn chỉ có một khung chữ, phía trên và phía dưới trống khoảng 45% chiều cao. |
| 3.3: lượt bấm cho `lec12-s01-04b` | **Chưa làm** | Ba dòng công thức, chú giải và hai thanh vẫn hiện cùng lúc. |
| 4: ngoặc "khối chỉ mục: 4 + 0,1", "khối dữ liệu: 4 + 0,1" trên thanh 8,2 ms | **Đã làm** | Chữ "chỉ mục", "dữ liệu" nay nằm trên ngoặc, không còn đè lên đoạn xanh, nên sinh viên không đọc nhầm "định vị = chỉ mục" nữa. Còn một điểm nhỏ, xem mục 4. |
| 4: số lần định vị, truyền dưới tên làn | **Làm một phần** | Có "1 định vị", "2 định vị". Số lần truyền thì bù bằng chữ "400 khối" trên thanh và tên làn "2 khối rời", nên đủ dùng. Nhãn "2 định vị" nằm ngang trục hoành nên dễ đọc nhầm là nhãn trục. |
| 3.3: làn "3 khối rời 12,3 ms" | **Chưa làm** | Bất đẳng thức hai phía ở `lec12-s01-05` vẫn chưa có hình tương ứng. |
| 4: "so khóa trong bộ nhớ: 0 ms" | **Chưa làm** | |
| 4: lề tiêu đề `lec12-s01-04b` | **Chưa làm** | Mũi tên lên vẫn sát chữ "HỌC". |
| 4: nghĩa vật lý ở `lec12-s01-02`, "thùng ≈ một khối" | **Chưa làm** | |
| 4: câu động cơ ở `lec12-s01-01`, sửa "làm nó hỏng" ở `lec12-s01-03` | **Chưa làm** | |

**Tóm lại:**
- Vòng này sửa đúng hai chỗ rẻ mà hiệu quả. Dòng "≤?" lấp được lỗ "không rút ra được" về tìm nhị phân. Ngoặc trên thanh 8,2 ms bỏ được chỗ dễ hiểu nhầm.
- Lỗ hổng lớn nhất vẫn còn nguyên: sinh viên chưa thấy chỉ mục *chạy*, và chưa hiểu "mức trên trong bộ nhớ".
- Vẫn chưa có lượt bấm.

---

## 3. Cần sửa trước hết

### 3.1. Lấp lỗ "chỉ mục chạy thế nào" (`lec12-s01-04b`, `lec12-s01-05`) *(ưu tiên cao nhất)*

Biểu đồ đã ghi "chỉ mục", "dữ liệu", "mức trên trong bộ nhớ", tức là ngầm giả định sinh viên biết chỉ mục nhiều mức. Thực tế mạch 3 (`lec12-s03-01`) mới dạy. Có hai cách, chọn một:

**Cách A: hình tối thiểu "Hai lần đọc tìm ra bản ghi"**, đặt trong phần trống dưới khung của `lec12-s01-05`. Dùng cùng màu với biểu đồ `lec12-s01-04b`, gồm ba hàng từ trên xuống:

1. **Khung nét đứt "bộ nhớ".** Một khối nhỏ gồm 4 ô mốc, là khóa đầu của 4 khối chỉ mục C1–C4. Ghi "mức trên: đọc sẵn, 0 ms".
2. **Hàng "đĩa: chỉ mục", 4 khối C1–C4.** Ghi "400 mục (mỗi khối dữ liệu một mục), 100 mục một khối → 4 khối". Khối C3 tô đậm.
3. **Hàng "đĩa: dữ liệu", 400 khối vẽ thu thành một dải.** Một khối tô đậm, ghi "khối 237" (số minh họa).

Hai mũi tên đánh số nối các hàng:
- **① tới C3**, nhãn "4 + 0,1". Cạnh C3 ghi "mốc lớn nhất không vượt khóa → khối 237".
- **② tới khối 237**, nhãn "4 + 0,1".

Hai nhãn ① và ② trùng chữ với hai ngoặc "chỉ mục", "dữ liệu" trên thanh 8,2 ms, để sinh viên ghép được đường đi với thanh thời gian. Quy tắc "mốc lớn nhất không vượt" là quy tắc `lec12-s03-01` sẽ dùng lại.

**Cách B (nếu muốn để dành cơ chế cho mạch 3):**
- Đổi nhãn "mức trên trong bộ nhớ" thành "giả sử: đọc 1 khối chỉ mục là biết khối dữ liệu".
- Ở câu hỏi cuối của `lec12-s01-05` ghi rõ "(mạch 3, 4 trả lời)".

Cách này không giải thích cơ chế, nhưng nói thẳng đây là giả thiết để dành lại, nên sinh viên không bị treo ở chữ "mức trên".

### 3.2. Hoàn thiện dòng "≤?" trên `lec12-s01-05` *(sửa nhanh, ưu tiên cao)*

- **Đổi thứ tự.** Hiện câu kết luận "tối đa 2 khối rời" nằm *sau* dòng tìm nhị phân, dù nó là kết luận của dòng 1. Nên sắp lại:
  1. Dòng 1 (8,2 ≤ 10 < 12,3).
  2. Câu "Mỗi truy vấn không quá 10 ms là đủ: tối đa 2 khối rời."
  3. Dòng "≤?".
  4. Câu hỏi.
- **Gắn nhãn cho hai nhân tử**, theo kiểu ngoặc dưới đã dùng ở `lec12-s01-02`:
  - Dưới ⌊log₂ 400⌋ + 1 ghi "khối đọc khi tìm nhị phân trên 400 khối".
  - Dưới (4 + 0,1) ghi "mỗi khối một lần định vị".

  Như vậy sinh viên không phải tự đoán rằng s = 400 là số khối.
- **Viết lại câu hỏi thành hai bước.** Hiện câu đọc như phép chọn một trong hai:

  > **Câu hỏi:** tìm nhị phân có đạt ≤ 10 ms không? Nếu không, cấu trúc nào chỉ thẳng tới khối chứa bản ghi?

- **Lượt bấm:** dòng "≤?" hiện trước, câu hỏi hiện sau. Nếu muốn, lượt thứ ba hiện đáp số "9 · 4,1 = 36,9 > 10", hoặc để dành cho `lec12-s02-06`.

### 3.3. Lượt bấm cho `lec12-s01-04b` *(ưu tiên cao)*

Giữ đề xuất cũ, 4 lượt:
1. Tình huống, dòng 1 000/100 = 10 ms, vạch nét đứt.
2. Chú giải, thanh quét, dòng 4 400 > 1 000.
3. Câu gợi: *"Trong 10 ms, đọc được mấy khối nếu mỗi khối ở một chỗ?"*
4. Thanh 2 khối rời, dòng 8,2 ms. Nếu thêm làn nhạt "3 khối rời 12,3 ms" vượt vạch, thì dòng 1 ở `lec12-s01-05` có hình tương ứng.

Có thể thêm làn thứ tư, nét đứt: "tìm nhị phân: ? khối". Làn này nối thẳng sang dòng "≤?" ở `lec12-s01-05`.

---

## 4. Cải thiện trực quan khác

- **`lec12-s01-04b`, thanh 8,2 ms:**
  - Chữ trắng "4 + 0,1" nằm trọn trong đoạn xanh, nên "0,1" trông như thuộc phần định vị. Nên để "4" trong đoạn xanh và đặt "0,1" thành nhãn nhỏ màu đỏ gạch ngay trên lát truyền mảnh, hoặc nới lát truyền rộng hơn.
  - Nhãn "2 định vị" nằm ngang trục hoành. Nên gộp vào tên làn thành "2 khối rời · 2 định vị", hoặc nâng lên sát thanh. Làm tương tự cho "quét: xấu nhất · 1 định vị".
- **`lec12-s01-04b`, giả thiết:** thêm "so khóa trong bộ nhớ coi như 0 ms". Cách A ở 3.1 cần câu này.
- **`lec12-s01-04b`, tiêu đề:** chừa lề trên, hoặc rút tiêu đề thành "Tình huống: đăng ký môn học", để mũi tên điều hướng không sát chữ "HỌC".
- **`lec12-s01-02`:**
  - Ghi nghĩa ngay chỗ định nghĩa: "truyền t_T: một khối đĩa sang bộ nhớ; định vị t_S: dời đầu đọc".
  - Thêm "thùng ≈ một khối" cạnh hàm băm, để băm có mặt trong câu hỏi "cấu trúc nào".
- **`lec12-s01-01`:** thêm câu động cơ, ví dụ *"10 000 bản ghi, 100 lượt tìm mỗi giây: đọc cả bảng có kịp không?"*
- **`lec12-s01-03`:** đổi "nêu giả thiết làm nó hỏng" thành "nêu giả thiết mà khi bị vi phạm thì kết quả sai hoặc chậm", cho khớp cột "Giả thiết không được bỏ" ở `lec12-s06-01`.

---

## 5. Thứ tự ưu tiên

1. **`lec12-s01-05`:** đổi thứ tự dòng, thêm nhãn cho hai nhân tử, viết câu hỏi hai bước (3.2). Đây là việc nhanh nhất.
2. **`lec12-s01-05` hoặc `lec12-s01-04b`:** hình tra chỉ mục (3.1, cách A), hoặc ít nhất đổi nhãn "mức trên" theo cách B.
3. **`lec12-s01-04b`:** lượt bấm, tách "0,1" ra khỏi đoạn xanh, dời nhãn "2 định vị", lề tiêu đề.
4. **`lec12-s01-01`–`lec12-s01-03`:** các sửa chữ nhỏ.

---

## 6. Chấm điểm

- **Ý đồ của mạch (8,5):** ý 1 kể lại trọn vẹn, và nay có thêm bước "thử tìm nhị phân". Ở ý 2, cơ chế chỉ mục và chữ "mức trên trong bộ nhớ" vẫn "không rút ra được từ trang chiếu", nên chưa đủ điều kiện từ 9.
- **Hiểu trực quan thuật toán (7,5):** chi phí tìm nhị phân nay suy ra được. Nhưng chưa có lần tra cứu nào chạy trên trang: sinh viên thấy giá của 2 lần đọc mà không thấy cách 2 lần đọc tìm ra bản ghi.
- **Mạch dẫn dắt (9,0):** dòng "≤?" biến câu hỏi thành phép thử rồi loại, nên nối gọn sang mạch 2. Còn trừ ở chỗ chưa có lượt bấm và câu kết luận "2 khối rời" đặt lệch chỗ.
- **Trực quan hóa (8,5):** ngoặc "chỉ mục", "dữ liệu" và nhãn số lần định vị làm thanh 8,2 ms dễ đọc hơn. `lec12-s01-05` vẫn trống, chưa có hình chỉ mục, và lát truyền vẫn khó thấy.
- **Liên kết ví dụ–toán (9,0):** mọi công thức bám số liệu `takes` và thanh tương ứng. Dòng mới kể lại được từng nhân tử, dù phải tự ghép s = 400 với `lec12-s01-02`.
- **Cân bằng trực giác–chứng minh (8,5):** bất đẳng thức hai phía cho thấy gọn vì sao tối đa là 2 khối. Dòng "≤?" thêm một phép kiểm định lượng. Phần trực giác về cơ chế chỉ mục vẫn mỏng.
- **Từ lý thuyết đến thuật toán (7,5):** mục tiêu thiết kế (2 khối rời) nay được dùng để loại một ứng viên cụ thể là tìm nhị phân. Nhưng chưa có bước nào cho thấy một cấu trúc đạt được mục tiêu đó.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 9,0 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
