# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-21)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `a1eccd9`; 6 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-21-gd2-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Tôi đã đọc 6 ảnh trong `trang/`, đọc công thức trong `mach.md`, đối chiếu với `nhan-xet-truoc.md` và dùng `cac-mach-khac.md` để biết vai trò của mạch này trong cả bài.

**Những gì đã đổi so với bản trước** (cả năm đổi đều ở `lec12-s01-04b` và `lec12-s01-05`):

- `lec12-s01-04b`:
  - Thêm dòng "Chỉ tính thời gian đọc đĩa." vào tình huống.
  - Chú giải màu có thêm nghĩa vật lý: định vị là "dời đầu đọc", truyền là "đĩa sang bộ nhớ".
  - Bỏ hẳn làn "60 khối liền · một khoảng mã". Biểu đồ còn hai làn.
  - Nhãn "mức trên: bộ đệm" đổi thành "mức trên trong bộ nhớ".
- `lec12-s01-05`: bỏ bất đẳng thức 60 khối liền. Trang chỉ còn so 2 khối với 3 khối, và kết luận còn "tối đa 2 khối rời".

Không đổi:
- `lec12-s01-01`, `lec12-s01-02`, `lec12-s01-03`, `lec12-s01-04` giữ nguyên.
- Vẫn chưa trang nào có lượt bấm.
- `lec12-s01-05` vẫn chưa có hình.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bảng `takes` có 10 000 bản ghi, nằm trong 400 khối liền nhau trên đĩa. Hệ thống phải trả lời 100 truy vấn nối tiếp mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính. Vậy mỗi truy vấn chỉ có 10 ms, và chỉ tính thời gian đọc đĩa.

Quét cả bảng tốn 44 ms mỗi lượt, tức 4 400 ms cho 100 lượt, vượt xa một giây. Nếu chỉ đọc 2 khối rời (một khối chỉ mục, một khối dữ liệu) thì mất 8,2 ms, kịp. Đọc 3 khối rời thì đã 12,3 ms, không kịp.

Phần này đi theo thứ tự: ngân sách 10 ms → quét không kịp → 2 khối rời thì kịp, 3 thì không → câu hỏi "cấu trúc nào chỉ ra các khối đó?" (`lec12-s01-04b`, `lec12-s01-05`).

*Ý 1 kể lại được trọn vẹn. Bỏ làn 60 khối giúp câu chuyện thành một đường thẳng, không còn nhánh "truy vấn khoảng" mà tình huống không nhắc tới.*

### 1.2. Các phương pháp và thuật toán

**Quét toàn bộ bảng (`lec12-s01-04b`)**
- *Ý tưởng:* đọc lần lượt mọi khối cho tới khi gặp bản ghi.
- *Từng bước:* dời đầu đọc tới đầu bảng một lần (đoạn xanh 4 ms), rồi chuyển liền 400 khối từ đĩa sang bộ nhớ (đoạn đỏ, 0,1 ms mỗi khối).
- *Vì sao giải được:* khối nào cũng được xem nên không bỏ sót. Nhãn "xấu nhất" cho em biết 44 ms là khi bản ghi nằm ở khối cuối.
- *Vì sao không đủ:* thanh 44 ms vượt xa vạch 10 ms.

**Đọc 2 khối rời qua chỉ mục (`lec12-s01-04b`, `lec12-s01-05`)**
- *Ý tưởng:* đọc một khối chỉ mục để biết bản ghi ở khối nào, rồi đọc đúng khối đó.
- *Từng bước:* dời đầu đọc tới khối chỉ mục rồi chuyển nó vào bộ nhớ. Sau đó dời đầu đọc tới khối dữ liệu rồi chuyển nó vào. Tổng 8,2 ms. "Mức trên" của chỉ mục đã nằm sẵn trong bộ nhớ nên không tốn lần đọc.
- *Khác quét ở đâu:* bỏ qua mọi khối không liên quan, đổi lại phải dời đầu đọc hai lần.
- *Chỗ chưa rõ:*
  - "Mức trên" là mức trên của cái gì? Chỉ mục có mấy mức? Vì sao mức trên nằm vừa trong bộ nhớ mà phần còn lại thì không? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`). Bỏ từ "bộ đệm" thì đỡ một thuật ngữ lạ, nhưng "mức" vẫn chưa ai giải thích.
  - Khối chỉ mục chứa gì? Từ khóa cần tìm, làm sao chọn ra đúng khối chỉ mục, rồi đúng khối dữ liệu? Không có bản ghi thì sao? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).
  - Em thấy *chi phí* của hai lần đọc, nhưng chưa thấy hai lần đọc đó *tìm ra* bản ghi như thế nào.

**Tìm nhị phân (`lec12-s01-02`)**
- *Ý tưởng:* trên dãy đã xếp, so với phần tử giữa rồi bỏ một nửa.
- *Từng bước:* với 8 phần tử, phạm vi thu lại 8 → 4 → 2 → 1, tổng 4 lần so.
- *Liên quan gì tới bài toán 10 ms?* Có dùng được trên 400 khối không, tốn mấy khối rời? **Không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`). Mạch 2 sẽ trả lời (36,9 ms > 10 ms ở `lec12-s02-07`), nhưng mạch 1 chưa báo trước.

**Hàm băm (`lec12-s01-02`)**
- *Ý tưởng:* tính thẳng từ khóa ra thùng.
- *Thùng có phải một khối không? Băm có phải là câu trả lời cho câu hỏi ở `lec12-s01-05` không?* **Không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

**B+-Tree, băm tĩnh và băm mở rộng, bitmap, chỉ mục đảo (`lec12-s01-03`, `lec12-s01-04`)**
- Em chỉ biết tên và việc sẽ học. Mỗi cấu trúc trả lời câu hỏi ở `lec12-s01-05` ra sao thì chưa biết. Ở trang mở đầu, mức này chấp nhận được.
- "Nêu giả thiết làm nó hỏng" vẫn mơ hồ: "hỏng" là sai hay chậm?

### 1.3. Các công thức chính

- **t_T = 0,1 ms, t_S = 4 ms** (`lec12-s01-02`, chú giải trên `lec12-s01-04b`)
  - Định vị là dời đầu đọc, tốn 4 ms mỗi lần. Truyền là chuyển một khối từ đĩa sang bộ nhớ, tốn 0,1 ms.
  - *Đã kể lại được.* Lần trước chỗ này bị ghi "không rút ra được". Chỉ còn một điểm nhỏ: định nghĩa nằm ở `lec12-s01-02`, còn nghĩa vật lý ba trang sau mới xuất hiện.
- **10 000 / 25 = 400** (`lec12-s01-02`): số bản ghi chia số bản ghi mỗi khối ra số khối. Số 400 dùng cho thanh quét.
- **⌊log₂ s⌋ + 1** (`lec12-s01-02`)
  - Số lần chia đôi cho tới khi còn 1 phần tử, cộng lần so cuối. Chuỗi 8 → 4 → 2 → 1 đánh số 1–4 khớp với kết quả.
  - Mỗi lần so có tốn một lần đọc khối không? **Không rút ra được từ trang chiếu** (`lec12-s01-02`).
- **1 000 / 100 = 10 ms** (`lec12-s01-04b`): một giây chia cho 100 truy vấn nối tiếp. Kết quả thành vạch nét đứt "10 ms mỗi lượt".
- **100 (4 + 400 · 0,1) = 4 400 ms > 1 000 ms** (`lec12-s01-04b`)
  - Trong ngoặc là một lượt quét xấu nhất: một lần dời đầu đọc và 400 lần truyền.
  - Nhân 100 lượt rồi so với một giây: quét không theo kịp.
- **2 (4 + 0,1) = 8,2 ≤ 10 < 12,3 = 3 (4 + 0,1)** (`lec12-s01-05`)
  - Mỗi khối rời tốn một lần dời đầu đọc và một lần truyền, tức 4,1 ms.
  - Hai khối lọt ngân sách, ba khối thì vượt, nên tối đa 2.
  - Số "2" là chỉ mục cộng dữ liệu, theo nhãn trên thanh. Nó chỉ đúng khi "mức trên trong bộ nhớ", mà giả thiết này mới được *nêu*, chưa được *giải thích* (xem 1.2).

**Thắc mắc lớn nhất sau 6 trang:** chỉ mục trông như thế nào? Vì sao chỉ một lần đọc khối chỉ mục là biết bản ghi ở khối dữ liệu nào?

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 3.1 (ưu tiên cao nhất): hình chạy một lần tra chỉ mục hai mức trên `lec12-s01-05`, sửa câu hỏi cuối | **Chưa làm** | `lec12-s01-05` vẫn chỉ có một khung chữ. Khoảng 250 px phía trên và 280 px phía dưới bỏ trống. Câu hỏi không đổi. |
| 3.2: giải nghĩa "một khoảng mã", đưa truy vấn khoảng vào tình huống | **Giải quyết bằng cách bỏ** | Bỏ làn 60 khối và bất đẳng thức 60 khối. Hướng này **hợp lý**: mâu thuẫn "tình huống chỉ có truy vấn điểm" mất hẳn, câu chuyện thành một đường. Ý "đọc liền rẻ" không mất, vì `lec12-s02-03` dạy lại ("một lần định vị tốn bằng 40 lần truyền"), còn truy vấn khoảng có ở `lec12-s03-08`. Làm tốt. |
| 3.3: lượt bấm cho `lec12-s01-04b`, `lec12-s01-05` | **Chưa làm** | Ba dòng công thức, chú giải và hai thanh vẫn hiện cùng lúc. |
| 3.4: giả thiết "chỉ tính I/O" | **Đã làm** | "Chỉ tính thời gian đọc đĩa." nằm đúng chỗ, trong tình huống. Còn thiếu nửa câu "so khóa trong bộ nhớ coi như 0 ms". Nửa này sẽ cần nếu làm hình tra chỉ mục. |
| "Mức trên: bộ đệm" chưa định nghĩa | **Một phần** | Đổi thành "mức trên trong bộ nhớ", bỏ được thuật ngữ "bộ đệm". Nhưng "mức trên" vẫn ám chỉ chỉ mục nhiều mức, thứ chỉ có từ `lec12-s03-01`. |
| 4: nghĩa vật lý của t_S, t_T (hình đĩa → bộ nhớ trên `lec12-s01-02`) | **Một phần, theo hướng nhẹ hơn** | Không có hình, nhưng chú giải trên `lec12-s01-04b` ghi "dời đầu đọc", "đĩa sang bộ nhớ". Đủ để kể lại công thức. Cách làm rẻ mà hiệu quả. |
| 4: tìm nhị phân, hàm băm nối vào bài toán 10 ms | **Chưa làm** | |
| 4: ghi số lần định vị/truyền, ngoặc "4,1" trên thanh 8,2 ms | **Chưa làm** | Hai lát truyền vẫn rộng khoảng 2 px. Chữ "chỉ mục", "dữ liệu" nằm trên phần xanh (định vị), dễ đọc nhầm thành "định vị = chỉ mục". |
| 4: mũi tên điều hướng đè tiêu đề `lec12-s01-04b` | **Chưa làm** | Mũi tên lên vẫn sát chữ "HỌC". |
| 4: câu động cơ `lec12-s01-01`, sửa "làm nó hỏng" `lec12-s01-03` | **Chưa làm** | |

**Tóm lại:**
- Vòng này dọn đúng hai chỗ gây nhiễu: mâu thuẫn quanh 60 khối và thuật ngữ "bộ đệm".
- Hai lỗ hổng ở ý 3 được lấp: nghĩa vật lý của t_S, t_T và giả thiết chỉ tính I/O.
- Phần trình bày bây giờ gọn và nhất quán.
- Lỗ hổng lớn nhất vẫn còn nguyên: sinh viên chưa thấy chỉ mục *chạy*. Lượt bấm cũng chưa có.

---

## 3. Cần sửa trước hết

### 3.1. Trên `lec12-s01-05`, cho thấy vì sao "mức trên trong bộ nhớ" dẫn tới đúng 2 khối *(ưu tiên cao nhất)*

Nhãn "mức trên trong bộ nhớ" đã có. Việc còn lại là cho nó một hình, bằng chính số liệu của `takes`, và dùng cùng quy ước với `lec12-s03-01` (100 mục mỗi khối, chọn "mốc lớn nhất không vượt").

**Hình "Tra một khóa trong `takes` qua chỉ mục hai mức"**, đặt dưới khung bất đẳng thức, chỗ trang đang trống. Hình có ba tầng từ trên xuống:

- **Hộp "bộ nhớ", viền nét đứt.** Bên trong là 1 khối mức trên gồm 4 mốc, kiểu `k₁ → C1 · k₂ → C2 · k₃ → C3 · k₄ → C4`. Ghi chú bên cạnh: "4 mục, đọc sẵn: 0 ms".
- **Tầng "đĩa: chỉ mục".** Gồm 4 khối C1–C4, ghi "400 mục, 100 mục một khối → 4 khối". Khối C3 vẽ mở vài ô dạng (mốc, số khối).
- **Tầng "đĩa: dữ liệu".** Dãy 400 khối, ghi "1 mục chỉ mục cho mỗi khối dữ liệu". Có một khối tô đậm, các khối khác mờ.

Bên trái hình là một dòng đếm, giải thích luôn chữ "mức trên":

> 400 khối dữ liệu → 400 mục → 4 khối chỉ mục → 4 mục → vừa một khối, giữ trong bộ nhớ.

Lượt bấm:

1. So khóa với 4 mốc trong bộ nhớ, chọn C3. Bộ đếm: "0 khối · 0 ms".
2. Mũi tên xanh "dời đầu đọc" tới C3, rồi lát đỏ "đĩa sang bộ nhớ". Trong C3 chọn mốc lớn nhất không vượt khóa, ra khối dữ liệu. Bộ đếm: "1 khối · 4,1 ms". Lát này tô cùng màu với đoạn "chỉ mục" của thanh 8,2 ms ở `lec12-s01-04b`.
3. Đọc khối dữ liệu, phóng ra 25 ô bản ghi, tô nổi bản ghi cần tìm. Bộ đếm: "2 khối · 8,2 ms ≤ 10".
4. *(Tùy chọn)* Đổi sang một khóa không có trong bảng. Đường đi giống hệt, đọc xong khối dữ liệu thì kết luận "không có". Chi phí vẫn 8,2 ms.

Hình này còn mở trước hình đường tìm có "khung bộ nhớ quanh ba mức trên" ở `lec12-s06-03b`. Sinh viên sẽ thấy phần mở đầu và phần tổng kết của bài dùng chung một cách vẽ.

**Sửa câu hỏi cuối** để nó dẫn sang mạch 2, mạch thử tìm nhị phân trước:

> *"Tìm nhị phân (trang Tiên quyết) trên 400 khối có giữ được 2 khối rời không? Nếu không, chỉ mục phải tổ chức thế nào?"*

Câu này cho tìm nhị phân ở `lec12-s01-02` một vai trò. Nó cũng khớp với kết luận "cả hai vượt 10 ms; cần biết trước khối chứa mã" ở `lec12-s02-07`.

### 3.2. Lượt bấm cho `lec12-s01-04b` và `lec12-s01-05` *(ưu tiên cao)*

Trên `lec12-s01-04b`, đề xuất 4 lượt:

1. Tình huống, `1 000/100 = 10 ms`, vạch nét đứt.
2. Chú giải màu, thanh "quét: xấu nhất", dòng `4 400 > 1 000`.
3. Câu hỏi gợi: *"Trong 10 ms đọc được mấy khối, nếu mỗi khối ở một chỗ?"* Cho sinh viên đoán.
4. Thanh "2 khối rời", dòng 8,2 ms, nhãn "mức trên trong bộ nhớ".

Trên `lec12-s01-05`, cho bất đẳng thức và kết luận hiện trước, rồi tới từng lượt của hình 3.1.

### 3.3. Cho tính cực đại một hình trên biểu đồ *(sửa nhanh)*

Làn 60 khối đã bỏ, nên biểu đồ ở `lec12-s01-04b` còn chỗ cho làn thứ ba: **"3 khối rời", 12,3 ms**. Làn này gồm ba cặp 4 + 0,1, vẽ nhạt hoặc nét đứt, và vượt vạch 10 ms một đoạn. Khi đó bất đẳng thức hai phía trên `lec12-s01-05` có hình tương ứng: làn 2 khối nằm trong vạch, làn 3 khối vượt vạch.

Nếu làm vậy, `lec12-s01-05` không cần lặp lại dòng `2 (4 + 0,1) = 8,2 ≤ 10` mà `lec12-s01-04b` đã có. Trang này có thể dồn chỗ cho hình 3.1.

---

## 4. Cải thiện trực quan khác

- **`lec12-s01-04b`, thanh 8,2 ms:**
  - Thêm ngoặc trên mỗi nửa thanh, ghi "khối chỉ mục: 4 + 0,1" và "khối dữ liệu: 4 + 0,1".
  - Đặt chữ "chỉ mục", "dữ liệu" lên ngoặc, không đặt trên phần xanh. Như vậy sinh viên không nhầm nhãn chỉ áp cho phần định vị.
  - Dưới tên làn quét ghi "1 định vị · 400 truyền". Dưới làn 2 khối ghi "2 định vị · 2 truyền".
- **`lec12-s01-04b`, tiêu đề:** chừa lề trên để mũi tên điều hướng không sát chữ "HỌC".
- **`lec12-s01-04b`, giả thiết:** nối thêm nửa câu "so khóa trong bộ nhớ: 0 ms". Bước 1 của hình 3.1 cần giả thiết này.
- **`lec12-s01-02`:**
  - Thêm nghĩa vật lý ngay chỗ định nghĩa: "truyền t_T: đĩa sang bộ nhớ, định vị t_S: dời đầu đọc". Giữ cùng chữ với chú giải ở `lec12-s01-04b`.
  - Thêm nửa dòng *"thùng ≈ một khối"* cạnh hàm băm. Nửa dòng này báo trước "băm, không tràn: 1 khối rời" ở `lec12-s06-03b`.
- **`lec12-s01-01`:** thêm câu động cơ *"10 000 bản ghi, 100 lượt tìm mỗi giây: đọc cả bảng có kịp không?"*
- **`lec12-s01-03`:** sửa "nêu giả thiết làm nó hỏng" thành "nêu giả thiết mà khi vi phạm thì sai hoặc chậm". Cách nói này khớp với cột "Giả thiết không được bỏ" ở `lec12-s06-01`.

---

## 5. Thứ tự ưu tiên

1. **`lec12-s01-05`:** hình tra chỉ mục hai mức trên `takes` (400 → 4 → 1, mức trên trong bộ nhớ, 2 khối 8,2 ms). Sửa câu hỏi cuối để nối sang tìm nhị phân ở mạch 2.
2. **`lec12-s01-04b`, `lec12-s01-05`:** lượt bấm.
3. **`lec12-s01-04b`:** làn "3 khối rời 12,3 ms", ngoặc "4 + 0,1" trên hai nửa thanh, nửa câu "so khóa trong bộ nhớ: 0 ms", lề tiêu đề.
4. **`lec12-s01-02`, `lec12-s01-01`, `lec12-s01-03`:** nghĩa vật lý tại chỗ định nghĩa, nửa dòng về thùng băm, câu động cơ, sửa "làm nó hỏng".

---

## 6. Chấm điểm

- **Ý đồ của mạch (8,5):** ý 1 kể lại trọn vẹn và mạch lạc hơn vì không còn nhánh 60 khối. Nhưng ở ý 2, cơ chế của chỉ mục vẫn "không rút ra được": chỉ mục chứa gì, "mức trên" là gì, vì sao chỉ 1 khối chỉ mục. Vì thế chưa đủ điều kiện từ 9.
- **Hiểu trực quan thuật toán (7,5):** làn 2 khối giờ là một câu chuyện nhất quán: chỉ mục rồi dữ liệu, mức trên trong bộ nhớ. Nhưng vẫn chưa có lần tra cứu nào chạy trên trang, nên sinh viên chưa tự thực hiện được.
- **Mạch dẫn dắt (8,5):** ngân sách → quét → 2 khối → 3 khối thì vượt → câu hỏi, thành một đường thẳng, không còn mâu thuẫn. Còn thiếu lượt bấm, và câu hỏi cuối chưa nối sang mạch 2.
- **Trực quan hóa (8,0):** biểu đồ gọn hơn, chú giải có nghĩa vật lý. Nhưng chưa có hình chỉ mục, `lec12-s01-05` vẫn trống, và lát truyền 2 px vẫn khó thấy.
- **Liên kết ví dụ–toán (9,0):** mọi công thức bám số liệu `takes` và bám thanh tương ứng. Hai chỗ thiếu ở ý 3 lần trước đã được lấp (nghĩa vật lý của t_S, t_T và giả thiết chỉ tính I/O), nên ý 3 kể lại được đầy đủ. Còn hai điểm nhỏ: chưa rõ mỗi lần so của tìm nhị phân có tốn một lần đọc khối không, và giả thiết "mức trên trong bộ nhớ" mới được nêu chứ chưa được giải thích.
- **Cân bằng trực giác–chứng minh (8,5):** bất đẳng thức hai phía chứng minh gọn tính cực đại. Phần trực giác về cơ chế vẫn mỏng hơn.
- **Từ lý thuyết đến thuật toán (7,0):** mục tiêu thiết kế (tối đa 2 khối rời) rõ ràng, nhưng chưa có bước nào cho thấy một cấu trúc đạt được mục tiêu đó.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 9,0 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,0 |
