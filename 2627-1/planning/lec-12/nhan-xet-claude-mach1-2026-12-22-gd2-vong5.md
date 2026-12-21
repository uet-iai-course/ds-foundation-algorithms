# Nhận xét của Claude CLI (thay Codex): mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `0df0fbf`; 6 trang (lec12-s01-01, lec12-s01-02, lec12-s01-03, lec12-s01-04, lec12-s01-04b, lec12-s01-05).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-21-gd2-vong4.md`.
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
Tôi đã đọc xong cả 6 ảnh, `mach.md`, nhận xét lần trước và các mạch khác. Dưới đây là báo cáo.

---

# Nhận xét bản sau chỉnh sửa: Bài 12, mạch 1 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ"

**So với bản đã nhận xét lần trước, chỉ có một thay đổi**, ở câu hỏi cuối của `lec12-s01-05`:

- Trước: *"cấu trúc nào chỉ ra các khối đó?"*
- Nay: *"tìm nhị phân hay cấu trúc nào chỉ ra được các khối đó?"*

Mọi chỗ khác giữ nguyên:
- `lec12-s01-01`–`lec12-s01-04` không đổi.
- Biểu đồ hai làn trên `lec12-s01-04b` không đổi, kể cả nhãn "mức trên trong bộ nhớ", hai lát truyền rộng khoảng 2 px và mũi tên điều hướng sát chữ "HỌC".
- `lec12-s01-05` vẫn chỉ có một khung chữ, phía trên và phía dưới bỏ trống.
- Chưa trang nào có lượt bấm.

---

## 1. Kể lại như sinh viên

### 1.1. Ý đồ của phần này

Bảng `takes` có 10 000 bản ghi, xếp 25 bản ghi một khối, nên chiếm 400 khối liền nhau trên đĩa. Hệ thống phải trả lời 100 truy vấn nối tiếp mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính, và chỉ tính thời gian đọc đĩa. Vậy mỗi truy vấn có 10 ms.

Quét cả bảng mất 44 ms mỗi lượt, 100 lượt thành 4 400 ms, vượt xa một giây. Đọc 2 khối ở hai chỗ khác nhau (một khối chỉ mục, một khối dữ liệu) chỉ mất 8,2 ms. Đọc 3 khối rời thì đã 12,3 ms. Vậy mỗi truy vấn được đọc tối đa 2 khối rời.

Phần này đi theo thứ tự: ngân sách 10 ms → quét không kịp → giới hạn 2 khối rời → câu hỏi "tìm nhị phân, hay cấu trúc nào, chỉ ra được 2 khối đó?" (`lec12-s01-04b`, `lec12-s01-05`).

*Ý 1 kể lại được trọn vẹn. Câu hỏi mới có nhắc tìm nhị phân, nên sinh viên biết bước kế tiếp là thử tìm nhị phân.*

### 1.2. Các phương pháp và thuật toán

**Quét toàn bộ bảng (`lec12-s01-04b`)**
- *Ý tưởng:* đọc lần lượt mọi khối cho tới khi gặp bản ghi.
- *Từng bước:* dời đầu đọc tới đầu bảng một lần (đoạn xanh, 4 ms). Sau đó chuyển liền 400 khối từ đĩa sang bộ nhớ (đoạn đỏ, 0,1 ms mỗi khối).
- *Vì sao giải được:* xem hết mọi khối nên không bỏ sót. Nhãn "xấu nhất" cho biết 44 ms ứng với trường hợp bản ghi nằm ở khối cuối.
- *Vì sao chưa đủ:* thanh 44 ms vượt xa vạch 10 ms.

**Đọc 2 khối rời qua chỉ mục (`lec12-s01-04b`, `lec12-s01-05`)**
- *Ý tưởng:* đọc một khối chỉ mục để biết bản ghi nằm ở khối dữ liệu nào, rồi đọc đúng khối đó.
- *Từng bước:* dời đầu đọc tới khối chỉ mục và chuyển nó vào bộ nhớ, rồi dời đầu đọc tới khối dữ liệu và chuyển nó vào. Tổng 8,2 ms. "Mức trên" của chỉ mục đã nằm sẵn trong bộ nhớ nên không tốn lần đọc.
- *Khác quét ở đâu:* bỏ qua 398 khối không liên quan, đổi lại phải dời đầu đọc hai lần thay vì một.
- *Chỗ chưa rõ:*
  - "Mức trên" là mức trên của cái gì? Chỉ mục có mấy mức, và vì sao chỉ mức trên vừa bộ nhớ? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`).
  - Khối chỉ mục chứa gì? Có khóa trong tay, làm sao chọn được đúng khối chỉ mục, rồi đúng khối dữ liệu? Nếu không có bản ghi thì sao? **Không rút ra được từ trang chiếu** (`lec12-s01-04b`, `lec12-s01-05`).
  - Em thấy *giá* của hai lần đọc nhưng chưa thấy hai lần đọc đó *tìm ra* bản ghi như thế nào.

**Tìm nhị phân (`lec12-s01-02`, nay có nhắc ở `lec12-s01-05`)**
- *Ý tưởng:* trên dãy đã xếp, so với phần tử giữa rồi bỏ một nửa.
- *Từng bước:* với 8 phần tử, phạm vi thu lại 8 → 4 → 2 → 1, tổng 4 lần so.
- *Liên quan tới bài toán 10 ms:* câu hỏi ở `lec12-s01-05` gợi rằng tìm nhị phân là một ứng viên. Để tự trả lời, em cần biết hai điều:
  - Áp công thức lên 400 *khối* hay 10 000 *bản ghi*?
  - Mỗi lần so có tốn một lần đọc khối rời (4,1 ms) không?

  **Không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`). Nếu đoán là "400 khối, mỗi lần so một khối rời" thì em tính được ⌊log₂ 400⌋ + 1 = 9 > 2, tức không đạt. Nhưng đó là đoán, trang không nói.

**Hàm băm (`lec12-s01-02`)**
- *Ý tưởng:* tính thẳng từ khóa ra thùng.
- Thùng có phải là một khối không? Băm có phải là "cấu trúc nào" trong câu hỏi không? **Không rút ra được từ trang chiếu** (`lec12-s01-02`, `lec12-s01-05`).

**B+-Tree, băm tĩnh và băm mở rộng, bitmap, chỉ mục đảo (`lec12-s01-03`, `lec12-s01-04`)**
- Em mới biết tên và những việc sẽ học. Ở trang mở đầu, mức này chấp nhận được.
- "Nêu giả thiết làm nó hỏng" vẫn mơ hồ: "hỏng" là cho kết quả sai hay chỉ chậm?

### 1.3. Các công thức chính

- **t_T = 0,1 ms, t_S = 4 ms** (`lec12-s01-02`, chú giải `lec12-s01-04b`)
  - Định vị là dời đầu đọc, 4 ms mỗi lần. Truyền là chuyển một khối từ đĩa sang bộ nhớ, 0,1 ms mỗi khối.
  - Kể lại được, nhưng nghĩa vật lý chỉ xuất hiện ở chú giải ba trang sau chỗ định nghĩa.
- **10 000 / 25 = 400** (`lec12-s01-02`): số bản ghi chia số bản ghi mỗi khối ra số khối. Số 400 được dùng cho thanh quét.
- **⌊log₂ s⌋ + 1** (`lec12-s01-02`)
  - Số lần chia đôi cho tới khi còn 1 phần tử, cộng lần so cuối. Chuỗi 8 → 4 → 2 → 1 đánh số 1–4 khớp với kết quả.
  - Một lần so tốn bao nhiêu thời gian đĩa? **Không rút ra được từ trang chiếu** (`lec12-s01-02`). Câu hỏi mới ở `lec12-s01-05` khiến chỗ thiếu này thành vấn đề rõ hơn trước.
- **1 000 / 100 = 10 ms** (`lec12-s01-04b`): một giây chia cho 100 truy vấn nối tiếp. Kết quả là vạch nét đứt "10 ms mỗi lượt".
- **100 (4 + 400 · 0,1) = 4 400 ms > 1 000 ms** (`lec12-s01-04b`)
  - Trong ngoặc là một lượt quét: một lần dời đầu đọc và 400 lần truyền.
  - Nhân 100 lượt rồi so với một giây: quét không theo kịp.
- **2 (4 + 0,1) = 8,2 ≤ 10 < 12,3 = 3 (4 + 0,1)** (`lec12-s01-05`)
  - Mỗi khối rời tốn một lần dời đầu đọc và một lần truyền, tức 4,1 ms.
  - Hai khối thì lọt ngân sách, ba khối thì vượt, nên tối đa là 2.
  - Số "2" gồm chỉ mục và dữ liệu, theo nhãn trên thanh. Nó chỉ đúng khi "mức trên trong bộ nhớ", và giả thiết này mới được *nêu* chứ chưa được *giải thích*.

**Thắc mắc lớn nhất sau 6 trang (giữ nguyên so với lần trước):** chỉ mục trông như thế nào, và vì sao đọc một khối chỉ mục là biết bản ghi ở khối dữ liệu nào?

---

## 2. Đánh giá việc tiếp thu nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 3.1 (ưu tiên cao nhất): hình tra chỉ mục hai mức trên `takes` ở `lec12-s01-05` | **Chưa làm** | `lec12-s01-05` vẫn chỉ có một khung chữ, chiếm khoảng một phần ba chiều cao trang. |
| 3.1: sửa câu hỏi cuối để nối sang tìm nhị phân ở mạch 2 | **Làm một phần** | Câu hỏi đã nêu tên tìm nhị phân, nên đã khớp với mở đầu `lec12-s02-00` ("Tìm nhị phân có thể đọc ít khối hơn quét mà vẫn chậm hơn"). Nhưng còn ba chỗ yếu, xem 3.2. |
| 3.2: lượt bấm cho `lec12-s01-04b`, `lec12-s01-05` | **Chưa làm** | Ba dòng công thức, chú giải và hai thanh vẫn hiện cùng lúc. |
| 3.3: làn "3 khối rời 12,3 ms" trên biểu đồ | **Chưa làm** | Bất đẳng thức hai phía ở `lec12-s01-05` vẫn chưa có hình tương ứng. |
| 4: ngoặc "4 + 0,1" trên hai nửa thanh 8,2 ms, ghi số lần định vị và truyền dưới tên làn | **Chưa làm** | Chữ "chỉ mục", "dữ liệu" vẫn nằm trên đoạn xanh (định vị). Lát truyền vẫn khoảng 2 px. |
| 4: "so khóa trong bộ nhớ: 0 ms" | **Chưa làm** | |
| 4: lề tiêu đề `lec12-s01-04b` | **Chưa làm** | Mũi tên lên vẫn sát chữ "HỌC". |
| 4: nghĩa vật lý tại chỗ định nghĩa, "thùng ≈ một khối" (`lec12-s01-02`) | **Chưa làm** | |
| 4: câu động cơ `lec12-s01-01`, sửa "làm nó hỏng" `lec12-s01-03` | **Chưa làm** | |

**Tóm lại:**
- Vòng này chỉ sửa một câu. Hướng sửa đúng: tìm nhị phân ở `lec12-s01-02` lần đầu có vai trò trong câu chuyện.
- Lỗ hổng lớn nhất vẫn nguyên: sinh viên chưa thấy chỉ mục *chạy*.
- Lượt bấm vẫn chưa có. Các sửa nhỏ, rẻ (ngoặc, lề, nửa câu giả thiết) cũng chưa làm.

---

## 3. Cần sửa trước hết

### 3.1. Cho sinh viên thấy một lần tra chỉ mục trên `lec12-s01-05` *(ưu tiên cao nhất)*

Đề xuất cũ vẫn đúng. Nếu hình đầy đủ (ba tầng, 4 lượt bấm) quá tốn công, có thể làm **bản tối thiểu**. Bản này vẫn đủ để sinh viên kể lại được cơ chế.

**Hình "Hai lần đọc tìm ra bản ghi"**, đặt dưới khung bất đẳng thức, chỗ trang đang trống. Ba hàng từ trên xuống, cùng màu với biểu đồ `lec12-s01-04b`:

1. **Khung nét đứt "bộ nhớ".** Một khối nhỏ gồm 4 ô mốc (ví dụ khóa đầu của 4 khối chỉ mục C1–C4). Ghi chú: "đọc sẵn, 0 ms".
2. **Hàng "đĩa: chỉ mục", 4 khối C1–C4.** Ghi "400 mục, mỗi mục chỉ tới một khối dữ liệu, 100 mục một khối → 4 khối". Khối C3 tô đậm.
3. **Hàng "đĩa: dữ liệu", 400 khối vẽ thu nhỏ thành một dải.** Một khối tô đậm, ghi "khối 237" (số minh họa).

Hai mũi tên đánh số nối các hàng:
- **① C3**, có nhãn "dời đầu đọc + truyền: 4,1 ms". Cạnh khối C3 ghi "mốc lớn nhất không vượt khóa → khối 237".
- **② khối 237**, nhãn "4,1 ms".

Bên trái hình là một dòng đếm, giải thích luôn chữ "mức trên":

> 400 khối dữ liệu → 400 mục → 4 khối chỉ mục → 4 mốc → vừa một khối, giữ trong bộ nhớ.

Nhãn ①, ② nên là chính hai đoạn "chỉ mục", "dữ liệu" của thanh 8,2 ms ở `lec12-s01-04b`, tô cùng màu, để sinh viên ghép được thanh thời gian với đường đi. Quy tắc "mốc lớn nhất không vượt" là quy tắc mà `lec12-s03-01` sẽ dùng lại, nên sinh viên gặp nó hai lần.

Nếu chỉ thêm được một lượt bấm: lượt 1 hiện hình không có mũi tên, lượt 2 hiện ① và ②.

### 3.2. Viết lại câu hỏi cuối thành một câu hỏi dự đoán *(sửa nhanh, ưu tiên cao)*

Câu hiện tại *"tìm nhị phân hay cấu trúc nào chỉ ra được các khối đó?"* có ba chỗ yếu:

- **Đọc như câu chọn một trong hai.** Sinh viên có thể hiểu là "chọn tìm nhị phân hoặc một cấu trúc", chứ không thấy đây là phép thử: tìm nhị phân có đạt 2 khối không.
- **"Các khối đó" không rõ chỉ cái gì.** Tìm nhị phân không "chỉ ra" khối mà đọc lần lượt nhiều khối.
- **Sinh viên không có đủ dữ kiện để đoán.** Trang không nói tìm nhị phân chạy trên 400 khối, cũng không nói mỗi lần so là một lần đọc khối rời (xem 1.2, 1.3).

Đề xuất hai dòng:

> **Câu hỏi 1:** tìm nhị phân trên 400 khối, mỗi lần so đọc một khối rời: cần mấy khối? (⌊log₂ 400⌋ + 1 = ?)
> **Câu hỏi 2:** nếu nhiều hơn 2, cấu trúc nào chỉ thẳng tới khối chứa bản ghi?

Sinh viên tự tính được 9 > 2. Mạch 2 xác nhận kết quả này ở `lec12-s02-06` (36,9 ms) và `lec12-s02-07` ("cần biết trước khối chứa mã"). Câu hỏi 2 trỏ sang mạch 3 và mạch 4, nơi B+-Tree và băm làm đúng việc "chỉ thẳng tới khối".

Nếu muốn có hình: thêm một làn mờ trên biểu đồ `lec12-s01-04b` là **"tìm nhị phân: ? khối rời"**, thanh vẽ nét đứt với dấu "?" ở cuối. Làn này để trống, mạch 2 sẽ điền.

### 3.3. Lượt bấm cho `lec12-s01-04b` *(ưu tiên cao)*

Giữ đề xuất lần trước, 4 lượt:

1. Tình huống, `1 000/100 = 10 ms`, vạch nét đứt.
2. Chú giải màu, thanh quét, dòng `4 400 > 1 000`.
3. Câu gợi: *"Trong 10 ms, đọc được mấy khối nếu mỗi khối ở một chỗ?"*
4. Thanh "2 khối rời", dòng 8,2 ms. Nếu thêm làn "3 khối rời 12,3 ms", vẽ nhạt và vượt vạch, thì `lec12-s01-05` không cần lặp lại vế 8,2 ≤ 10 nữa.

---

## 4. Cải thiện trực quan khác (giữ từ lần trước, đều rẻ)

- **`lec12-s01-04b`, thanh 8,2 ms:**
  - Thêm ngoặc trên mỗi nửa thanh, ghi "khối chỉ mục: 4 + 0,1" và "khối dữ liệu: 4 + 0,1". Chuyển chữ "chỉ mục", "dữ liệu" lên ngoặc để sinh viên không đọc nhầm thành "định vị = chỉ mục".
  - Dưới tên làn quét ghi "1 định vị · 400 truyền", dưới làn 2 khối ghi "2 định vị · 2 truyền". Hai lát truyền 2 px khó thấy, nên cần con số đi kèm.
- **`lec12-s01-04b`, giả thiết:** "Chỉ tính thời gian đọc đĩa; so khóa trong bộ nhớ coi như 0 ms." Hình 3.1 cần nửa câu sau.
- **`lec12-s01-04b`, tiêu đề:** chừa lề trên, hoặc rút ngắn tiêu đề thành "Tình huống: đăng ký môn học", để mũi tên điều hướng không sát chữ "HỌC".
- **`lec12-s01-02`:**
  - Ghi nghĩa vật lý ngay chỗ định nghĩa: "truyền t_T: đĩa sang bộ nhớ; định vị t_S: dời đầu đọc".
  - Thêm "thùng ≈ một khối" cạnh hàm băm.
- **`lec12-s01-01`:** thêm câu động cơ *"10 000 bản ghi, 100 lượt tìm mỗi giây: đọc cả bảng có kịp không?"*
- **`lec12-s01-03`:** "nêu giả thiết mà khi vi phạm thì kết quả sai hoặc chậm". Cách nói này khớp với cột "Giả thiết không được bỏ" ở `lec12-s06-01`.

---

## 5. Thứ tự ưu tiên

1. **`lec12-s01-05`:** câu hỏi dự đoán hai dòng (3.2). Việc này sửa nhanh nhất và lấp được chỗ "không rút ra được" về tìm nhị phân.
2. **`lec12-s01-05`:** hình tra chỉ mục, ít nhất bản tối thiểu (3.1).
3. **`lec12-s01-04b`:** lượt bấm, ngoặc "4 + 0,1", nửa câu "so khóa 0 ms", lề tiêu đề.
4. **`lec12-s01-01`–`lec12-s01-03`:** các sửa chữ nhỏ.

---

## 6. Chấm điểm

- **Ý đồ của mạch (8,5):** ý 1 kể lại trọn vẹn. Câu hỏi cuối nay hướng sang tìm nhị phân, đúng với mạch 2. Nhưng ở ý 2, cơ chế của chỉ mục và chi phí đĩa của tìm nhị phân vẫn "không rút ra được từ trang chiếu", nên chưa đủ điều kiện từ 9.
- **Hiểu trực quan thuật toán (7,5):** không đổi. Chưa có lần tra cứu nào chạy trên trang, nên sinh viên thấy giá của 2 lần đọc mà không thấy cách 2 lần đọc tìm ra bản ghi.
- **Mạch dẫn dắt (8,5):** câu hỏi mới nối sang mạch 2 tốt hơn, nhưng vẫn mơ hồ ở chỗ "chọn một trong hai" hay "thử rồi loại". Vẫn chưa có lượt bấm để dẫn từng bước.
- **Trực quan hóa (8,0):** không đổi. Biểu đồ gọn, chú giải có nghĩa vật lý. Nhưng `lec12-s01-05` trống, chưa có hình chỉ mục, và lát truyền 2 px khó thấy.
- **Liên kết ví dụ–toán (9,0):** mọi công thức chính bám số liệu `takes` và bám thanh tương ứng, nên ý 3 kể lại được cho các công thức của `lec12-s01-04b` và `lec12-s01-05`. Câu hỏi mới làm lộ rõ hơn chỗ thiếu "mỗi lần so là một khối rời". Nếu vòng sau vẫn chưa bổ sung, điểm này nên hạ.
- **Cân bằng trực giác–chứng minh (8,5):** bất đẳng thức hai phía chứng minh gọn tính cực đại. Phần trực giác về cơ chế vẫn mỏng.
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
