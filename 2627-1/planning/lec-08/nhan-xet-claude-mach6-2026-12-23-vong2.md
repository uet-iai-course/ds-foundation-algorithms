# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 7 trang (lec08-s06-00, lec08-s06-01, lec08-s06-02, lec08-s06-03, lec08-s06-04, lec08-s06-05, lec08-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 5,5; Liên kết ví dụ–toán 6,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec08-s06-00, lec08-s06-01, lec08-s06-02, lec08-s06-03, lec08-s06-04, lec08-s06-05, lec08-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc xong 7 ảnh trang, `mach.md`, `cac-mach-khac.md` và nhận xét lần trước, rồi đối chiếu các con số. Báo cáo dưới đây.

# Nhận xét bản sửa: Mạch 6 "Tổng kết" (lec08-s06-00 … lec08-s06-06)

**Thay đổi cấu trúc so với lần trước.** Mạch vẫn có 7 trang, nhưng thứ tự đã đổi:
- s06-02: bảng cũ được thay bằng một chuỗi bốn ô có mũi tên.
- s06-04: trang mới "Tính đúng và chi phí".
- s06-05: trang áp dụng cũ, nay đổi tên thành "Câu hỏi tự kiểm tra".
- Trang tự kiểm tra cũ (ba câu Bloom / hồ chứa / GIÁ-TRỊ-LỚN-NHẤT) đã bị bỏ.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên đã học mạch 1–5, giờ chỉ đọc 7 trang này.*

### 1. Ý đồ của phần này

Bài có ba câu hỏi trên dòng dữ liệu chỉ đọc được một lần: tỷ lệ lặp (một câu hỏi về khóa), trung vị độ dài (một câu hỏi về bộ) và lọc thư (một câu hỏi thành viên). Dữ liệu lớn hơn bộ nhớ nhiều lần, nên phải chọn giữ gì: trọn khóa, từng bộ, hay chỉ bit. Mỗi cách giữ đổi một bảo đảm (✓) lấy một giá (✗) (s06-00, s06-01). Phần này đi qua bốn bước: vấn đề trung tâm (s06-01), chuỗi lấy mẫu và lý do (s06-02), Bloom (s06-03), bất biến và chi phí (s06-04), rồi kết thúc bằng câu hỏi tự kiểm tra (s06-05).

- **Kể lại được:** vấn đề, ba cách giữ, và cặp ✓/✗ của từng cách. Đây là tiến bộ rõ so với bản trước.
- **Không rút ra được từ trang chiếu (lec08-s06-01):**
  - 3·10⁹ bộ là trong bao lâu.
  - 10⁶ thư lạ đến từ đâu, trong khoảng thời gian nào.
  - Vì sao ra con số 21 600. Phải biết 10⁶ × p(6) ≈ 10⁶ × 0,0216, mà cả p(6) lẫn β = 8 đều không có trên trang.
  - Cột "từng bộ" chỉ có r và s bằng chữ, không có cỡ nào để so.

### 2. Từng phương pháp

**Lấy mẫu từng bộ** (s06-02, ô 1)
- *Ý tưởng:* mỗi bộ đến thì tung đồng xu, giữ với xác suất η.
- *Vì sao sai:* "vì: tách cặp". Tôi nhớ lại được hình cây ở s02-01.
- **Không rút ra được (lec08-s06-02):** "An: 1/29" thấp hơn bao nhiêu so với giá trị thật. Bản trước còn ghi "thay 1/2", bản này đã bỏ. η = 1/10 cũng không có trên trang.

**THEO-KHÓA**
- *Ý tưởng:* quyết định theo khóa, không theo bộ.
- *Từng bước:* băm khóa; nếu giá trị băm nhỏ hơn a thì giữ.
- *Vì sao trọn khóa:* "cùng khóa, cùng h", cộng với ngoặc "h cố định, đều". Kể lại được.
- *Khác cách trước:* mũi tên đi vào ô này, và chú thích nói mũi tên là "cách sửa ✗ của ô trước". Tôi tự suy ra được rằng quyết định theo khóa sửa được chuyện tách cặp.
- *Giới hạn:* cỡ mẫu tăng theo r. Đọc được.

**NGƯỠNG-GIẢM**
- *Từng bước:* giữ nếu giá trị băm không vượt τ; nếu mẫu vượt G thì "bỏ trọn c".
- **Không rút ra được (lec08-s06-02):** c là gì. Trang không ghi "c là giá trị băm lớn nhất", và không ghi "τ ← c − 1".
- *Vì sao trọn khóa:* "vì: bỏ theo h". Kể lại được.
- **Không rút ra được (lec08-s06-02):** vì sao "khóa lớn dễ bỏ". Dòng "vì" của ô này giải thích dấu ✓, không giải thích dấu ✗. Ở ô 1 thì "vì" lại giải thích dấu ✗. Hai ô dùng dòng "vì" cho hai việc khác nhau.
- **Không rút ra được (lec08-s06-04):** vì sao chi phí là "O(log G) khấu hao". Trang thiếu giả thiết "chỉ mục có thứ tự".

**HỒ-CHỨA**
- *Từng bước:* rút j đều; nếu j ≤ s thì thay W[j].
- **Không rút ra được (lec08-s06-02):** rút j trong khoảng nào (1…r), và s bộ đầu được nạp thẳng vào hồ.
- *Vì sao mỗi bộ có mặt với xác suất s/r:* trang ghi "ô bị thay 1/(r+1)". Đó chỉ là một thừa số. Bước nối s/r · (1 − 1/(r+1)) = s/(r+1) **không rút ra được (lec08-s06-02)**.
- *Khác các ô trước:* vạch đứt ghi "câu hỏi theo bộ". Đọc được.
- **Không rút ra được (lec08-s06-02):** hồ chứa là bản "kho cố định" của lấy mẫu từng bộ, đúng như ngưỡng giảm là bản kho cố định của lấy mẫu theo khóa. Chuỗi thẳng hàng che mất quan hệ này.

**XÂY-BLOOM / KIỂM-TRA-BLOOM** (s06-03)
- *Ý tưởng:* bật k bit; khi kiểm tra, gặp một bit 0 thì loại.
- *Không âm giả:* "bit bật còn nguyên", với giả thiết không xóa bit. Kể lại được.
- *Vì sao có dương giả* (các bit 1 do khóa khác bật): chỉ suy được một phần.
- *Chỗ rối:* dòng "p(k) ≤ p_FP" nằm trong cột **Bảo đảm**. Sinh viên dễ đọc thành "dương giả không quá p(k)", trong khi đây là cận dưới. Lỗi này đã được nêu ở lần trước và vẫn còn.

**CHỌN-K**
- *Từng bước:* so hai số nguyên kề k*; nếu k* < 1 thì chọn 1.
- *Vì sao đủ:* p giảm rồi tăng. Kể lại được.
- *Vì sao p giảm rồi tăng:* chỉ đoán được từ hai chú thích (1) và (2). Câu "thêm bit thử thì p giảm, mảng đầy hơn thì p tăng" không có trên trang.

**ĐỊNH-CỠ-BLOOM**
- *Từng bước:* tăng β từ ⌈β*⌉. Kể lại được.
- *Vì sao β tìm được là nhỏ nhất:* "số dưới β trượt" (s06-04). Đọc được.

### 3. Từng công thức chính

**p(k) = (1 − e^{−k/β})^k** (s06-03)
- (1) là mật độ bit 1, (2) là số bit thử. Lũy thừa nghĩa là cả k bit thử đều trúng bit 1. Kể lại được.
- Vì sao mật độ có dạng 1 − e^{−k/β}, và β = n/m là gì: **không rút ra được (lec08-s06-03)**. Trên trang chỉ có chữ "phi tiêu".

**β\* = log₂(1/p₀)/ln 2** (s06-03)
- Chú thích (3) ghi "k* khi p = p₀". Để hiểu được, sinh viên cần hai mắt xích:
  - p(k*) = (1/2)^{k*}, tức tại k* nửa mảng là bit 1;
  - k* = β ln 2, nên β = k*/ln 2.
- Bản trước có dòng "k* = β ln 2: (1) = 1/2"; **bản này đã bỏ**. Vì vậy cả (3) lẫn "/ln 2" đều **không rút ra được (lec08-s06-03)**. Ở s06-05, con số "k* ≈ 4,85" cũng không tính lại được từ mặt trang của mạch.

**ar/b, ≤ r, ≤ G+1, s(1 + ln(r/s)), km, i, k** (s06-04)
- Đọc được nghĩa: kỳ vọng hay chặn trên, xây hay hỏi.
- Vì sao số lần ghi là s(1 + ln(r/s)) (bộ thứ i được ghi với xác suất s/i): không có. Ở trang tổng kết thì chấp nhận được.

**Các số ở s06-05**
- β* ≈ 6,24 → β = 7; p(4) ≈ 0,0359; p(5) ≈ 0,0347. Tôi đã kiểm lại: đều đúng.
- "Cận trên ≈ 0,0356" cũng đúng (0,03466 + 5/(2√(7·10⁶)) ≈ 0,0356). Nhưng công thức cận trên không có ở bất kỳ trang nào của mạch: **không rút ra được (lec08-s06-05)**.
- "Mệnh đề 08.14" chưa từng hiện trên trang chiếu nào. Mặt trang s03-05 không ghi số này, mà con số lại trùng với "Bài tập 08.14" (chia mảng bit) ở mạch 7: **không tra được từ trang chiếu (lec08-s06-05)**.

**Tóm lại.** So với lần trước, phần kể lại *cái gì* và *vì sao trọn khóa / vì sao lệch* đã tốt hơn nhiều. Còn bốn chỗ hỏng:
1. Vì sao khóa nhiều bộ dễ bị bỏ.
2. Chuỗi suy ra s/r.
3. β* và k* (mất dòng k* = β ln 2).
4. Nguồn của 21 600 và của cận trên.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| s06-01: ba cột, mỗi cột ✓ và ✗, ✗ đỏ ở cả ba cột | **Đã làm, tốt** | Ba cột đối xứng, câu chốt "một bảo đảm, một giá" rõ. |
| s06-01: thanh theo tỷ lệ, nhãn "÷30", "÷20" | **Làm một phần** | Vẫn là ô dọc nhỏ như cục pin. Mắt không đọc ra tỷ lệ, không có nhãn tỷ số, cột "từng bộ" không có số. |
| s06-01: "mỗi tháng", nguồn của 10⁶ và 21 600 | **Chưa làm** | Vẫn là số không nguồn. |
| s06-02: cột "vì sao" | **Đã làm, khá** | Mỗi ô có dòng "vì". Nhưng dòng này khi thì giải thích ✗ (ô 1), khi thì giải thích ✓ (ô 2–4); dấu ✗ của ngưỡng giảm không có lý do. |
| s06-02: mũi tên có nhãn "vấn đề → cách sửa" | **Làm một phần** | Có mũi tên và chú giải chung, nhưng mũi tên không có nhãn và không hiện theo lượt bấm. |
| s06-02: hình nhớ thu nhỏ | **Chưa làm** | Không nhắc lại hình nào đã dạy. |
| s06-02: giả thiết của ngưỡng giảm | **Làm một phần** | Ngoặc "h cố định, đều" phủ hai ô (tốt). Thiếu "chỉ mục có thứ tự". |
| Đổi c_max thành c; "j ≤ s thay W[j]" | **Đã làm** | Nhưng giờ c không được định nghĩa trên trang, và thiếu "j trong 1…r". |
| Tách cỡ mẫu / thời gian; "khấu hao"; "xấu nhất r" | **Đã làm, tốt** (trang mới s06-04) | Có thêm cột bất biến, đúng một chỗ lệch NT-DSFA-14 đã nêu. |
| s06-03: tách giả thiết "phi tiêu" khỏi tính đúng | **Đã làm** | Dòng riêng "p(k) ≤ p_FP / phi tiêu". |
| s06-03: bỏ "p(k) ≤ p_FP" khỏi cột Bảo đảm, ghi cận kẹp | **Chưa làm** | Lỗi gây hiểu nhầm vẫn còn. |
| s06-03: ĐỊNH-CỠ "trượt thì β + 1" | **Đã làm** | "tăng β từ ⌈β*⌉". Thiếu "kiểm cả cận trên". |
| s06-03: chú thích thành phần của β* | **Làm một phần, kèm mất mát** | Có (3) "k* khi p = p₀", nhưng "/ln 2" không có chú thích, và dòng "k* = β ln 2: (1) = 1/2" bị xóa. Đây là bước lùi. |
| s06-03: hình chữ U của p(k) | **Chưa làm** | |
| s06-04 (cũ): cây quyết định | **Chưa làm** | |
| s06-04 (cũ): cột "vì sao không" | **Làm một phần** | Dòng 1 có "hồ chứa tách bộ"; dòng 2 không có. |
| s06-04 (cũ): bước kiểm cận trên | **Đã làm** | Có "cận trên ≈ 0,0356", nhưng không có công thức. |
| s06-05 (cũ): tự kiểm tra có lời giải, câu về HẠ-NGƯỠNG | **Đổi hướng** | Trang bị bỏ; trang áp dụng được đổi tên thành tự kiểm tra (có lượt bấm). Không còn câu "vì sao" nào: câu về Bloom "cho qua ≠ thuộc S" và câu HẠ-NGƯỠNG đều mất. |
| "Khuôn ba thủ tục" ở s06-00 | **Đã làm (cách 2)** | Đã bỏ khỏi từ khóa. Từ khóa mới khớp đúng bốn trang. |

---

## Nhận xét theo trang

| Trang | Điểm được | Vấn đề |
|---|---|---|
| lec08-s06-00 | Câu dẫn gom cả bài. Từ khóa khớp đúng thứ tự các trang. | Không có. |
| lec08-s06-01 | Ba cột đối xứng, ✓/✗ rõ, câu chốt tốt. | (a) Ô "mẫu/hồ/mảng" là ô dọc nhỏ, không đọc ra 1/30 hay 1/20; cột giữa không có số. (b) "3·10⁹ bộ" thiếu "mỗi tháng"; "mẫu ≤ 10⁸" không gọi tên G, trong khi s06-05 dùng G. (c) 10⁶ và 21 600 không nguồn. (d) Không có lượt bấm, nên ba cột hiện cùng lúc. |
| lec08-s06-02 | Chuỗi ô có mũi tên là cách kể "cải tiến" đúng tinh thần. Mỗi ô có ✓/✗/vì. Hàng giả thiết dưới chân rất tốt. | (a) Dòng "vì" không nhất quán (giải thích ✗ ở ô 1, ✓ ở ô 2–4), nên ✗ "khóa lớn dễ bỏ" không có lý do. (b) Mất "thay 1/2" sau 1/29. (c) "bỏ trọn c": c chưa định nghĩa; thiếu τ ← c − 1. (d) "rút j đều" thiếu khoảng; "1/(r+1)" lệch chỉ số với "rút j" ở bước r. (e) Mũi tên không có nhãn cách sửa và không có lượt bấm. (f) Bố cục thẳng hàng giấu mất tính đối xứng 2×2 (đơn vị × loại kho). (g) Nửa dưới trang còn trống. |
| lec08-s06-03 | Có cột "Vì sao" và "Giả thiết"; phi tiêu đã tách khỏi tính đúng; (3) gắn β* với k*. | (a) "p(k) ≤ p_FP" vẫn nằm trong cột Bảo đảm. (b) Mất "k* = β ln 2, nửa mảng là 1", nên (3) và "/ln 2" hết đọc được. (c) β = n/m chưa định nghĩa. (d) Giả thiết thiếu "cùng hàm, cùng mảng" (Định lý 08.25). (e) Ô "phi tiêu" phủ ba dòng nhưng nhìn không ra là ô gộp. (f) Không có hình. |
| lec08-s06-04 | Trang mới bù đúng tầng "đánh giá": bất biến, thời gian, bộ nhớ, có kỳ vọng và xấu nhất, có khấu hao. | (a) Có bất biến nhưng thiếu "cách giữ". (b) Ô bất biến của NGƯỠNG-GIẢM có "bỏ trọn c" (một bước của thuật toán, không phải bất biến) và thiếu \|W\| ≤ G. (c) ĐỊNH-CỠ thiếu "≤ 3 vòng" (s05-07). (d) Thiếu "chỉ mục có thứ tự". (e) Một phần ba trang trống, trang chỉ có chữ, không nối với ví dụ chạy tay nào. |
| lec08-s06-05 | Ba yêu cầu buộc sinh viên đi từ câu hỏi đến khóa, thuật toán và tham số. Lời giải hiện theo lượt bấm, số đều đúng, có bước kiểm cận trên. | (a) Dòng 1 chọn ngưỡng giảm nhưng không cảnh báo độ lệch: truy vấn có nhiều người dễ bị bỏ (s03-07), nên "số người mỗi truy vấn" bị ước lượng thấp. Bản trước còn có ý này. (b) Dòng 2 không nói vì sao không dùng ngưỡng giảm hay theo khóa. (c) "Mệnh đề 08.14" không có trên trang nào và trùng số với Bài tập 08.14. (d) Thiếu công thức k* = β ln 2 và công thức cận trên. (e) Không còn câu hỏi "vì sao" nào. |
| lec08-s06-06 | Đủ thông tin. Ứng dụng chỉ xuất hiện dưới dạng tài liệu, không bị nhắc lại. | Không có. |

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 6 là mạch tổng kết, không giới thiệu thuật toán mới, nên không phải đi lại đủ vòng. Nhưng nó nên phản chiếu đủ các tầng của vòng. Thứ tự hiện nay hợp lý: bài toán (s06-01) → ý tưởng, bảo đảm, vì sao (s06-02, s06-03) → đánh giá (s06-04) → bài tập (s06-05).

Các chỗ còn lệch:

1. **Đánh giá thiếu "cách giữ bất biến"** (lec08-s06-04). Trang chỉ nêu bất biến. Ví dụ phần cách giữ còn thiếu:
   - NGƯỠNG-GIẢM: "(c, τ] trống nên τ ← c − 1 vẫn đúng";
   - BLOOM: "ĐẶT-BIT chỉ ghi 1, KIỂM-TRA chỉ đọc";
   - ĐỊNH-CỠ: "k tốt nhất trượt thì mọi k trượt".
2. **Tốt nhất / xấu nhất / trung bình chưa gọi tên** (lec08-s06-04):
   - Bloom có "loại ở lượt i" (tốt nhất là 1) và "cho qua: k" (xấu nhất), nhưng không gọi tên hai trường hợp.
   - NGƯỠNG-GIẢM: thiếu "một lần hạ ngưỡng có thể bỏ nhiều bộ; khấu hao O(log G)".
   - ĐỊNH-CỠ: thiếu số vòng.
3. **Tính chất đặt sai cột** (lec08-s06-03): "p(k) ≤ p_FP" là tính chất của một xấp xỉ, không phải bảo đảm. Lỗi đã nêu từ lần trước.
4. **Mất một mắt xích của tầng "tính chất"** (lec08-s06-03): k* = β ln 2 (Định lý 08.28) bị bỏ, trong khi s06-05 dùng nó.
5. **Ví dụ chạy tay không được nối lại** (s06-02, s06-03, s06-04). Chỉ còn "An: 1/29". Các ví dụ ω = 3, G = 3 (τ: 9 → 6 → 3), hồ hai ô với j = 2, 4, 1, và mảng 11 bit (29 là dương giả) đều vắng.
6. **Chuỗi cải tiến chưa hiện dần** (lec08-s06-02): không có lượt bấm, mũi tên không nhãn.
7. **Bài tập cuối mạch chỉ kiểm "chọn và tính"** (lec08-s06-05), không kiểm "vì sao". Câu về HẠ-NGƯỠNG đề xuất lần trước chưa được đưa vào.
8. **Những chỗ tuân thủ:** ứng dụng không bị nhắc lại; không có mã nguồn trên trang chiếu; thuật toán phụ và cải tiến chỉ chiếm một ô hoặc một dòng, hợp với vòng rút gọn; tầng đánh giá nay đã có trang riêng.

---

## Trần 72 trang (NT-DSFA-16)

Đếm phần giảng: 15 + 13 + 15 + 13 + 9 + 7 = **72 trang, đúng bằng trần**. Mọi đề xuất dưới đây **không thêm trang**. Tất cả đều làm lại trong trang cũ, dùng phần trống đang có (nửa dưới s06-01, s06-02, s06-04, s06-05).

---

## Đề xuất

### Ưu tiên 1: lec08-s06-02 thành lưới 2×2, mỗi ô có hai lý do

**Lưới.**
- Hai hàng theo đơn vị của câu hỏi:
  - hàng trên: "câu hỏi theo khóa, tỷ lệ lặp";
  - hàng dưới: "câu hỏi theo bộ, trung vị".
- Hai cột theo loại kho: "tỷ lệ cố định" và "kho cố định".
- Bốn ô:

| | Tỷ lệ cố định | Kho cố định |
|---|---|---|
| **Khóa** | THEO-KHÓA | NGƯỠNG-GIẢM |
| **Bộ** | từng bộ | HỒ-CHỨA |

Lưới này cho sinh viên thấy điều mà chuỗi thẳng hàng che mất: hai ô bên trái cùng mang ✗ "cỡ tăng theo r", và hai ô bên phải sửa đúng dấu ✗ đó. Ngưỡng giảm làm việc này cho khóa, hồ chứa làm cho bộ.

**Mỗi ô có ba dòng cố định:** "việc", "✓ vì …", "✗ vì …". Ví dụ:
- *từng bộ:* "giữ mỗi bộ với η = 1/10"; ✗ (với tỷ lệ lặp) "An 1/29 thay 1/2, vì cặp 'đồ thị' bị tách 18/100, lấn cặp giữ đủ 1/100"; ✗ "cỡ ηr tăng theo r".
- *THEO-KHÓA:* "giữ khi h(κ) < a"; ✓ "trọn khóa vì h cố định (ω = 3: An đủ 3 bộ hoặc vắng)"; ✗ "cỡ ar/b tăng theo r: 3·10⁸ > G = 10⁸ sau một tháng".
- *NGƯỠNG-GIẢM:* "vượt G: bỏ mọi bộ có c = giá trị băm lớn nhất, τ ← c − 1"; ✓ "trọn khóa, ≤ G vì bỏ theo giá trị băm"; ✗ "khóa nhiều bộ dễ bị bỏ, vì chính nó đẩy mẫu vượt G (G = 3: An còn 2/6, Bình 3/6)".
- *HỒ-CHỨA:* "s bộ đầu nạp hồ; bộ thứ r rút j đều trong 1…r, j ≤ s thì thay W[j]"; ✓ "s/r: bộ đang ở hồ chỉ bị thay khi j trúng ô của nó; s/r · r/(r+1) = s/(r+1)"; ✗ "không trọn khóa: An 10 bộ, Pr[đủ 10] ≈ 6,6·10⁻¹¹".

**Mũi tên có nhãn, hiện theo lượt bấm:**
1. Lượt 1: chỉ hiện ô "từng bộ".
2. Lượt 2: mũi tên dọc lên THEO-KHÓA, nhãn "tách cặp → quyết định theo khóa".
3. Lượt 3: mũi tên ngang sang NGƯỠNG-GIẢM, nhãn "cỡ tăng → hạ ngưỡng".
4. Lượt 4: mũi tên ngang từ "từng bộ" sang HỒ-CHỨA, nhãn "cỡ tăng → rút j".

**Giả thiết:** giữ hàng giả thiết dưới chân như hiện nay, thêm "chỉ mục có thứ tự" dưới NGƯỠNG-GIẢM.

**Chỗ đặt:** nửa dưới đang trống của trang đủ chỗ cho hàng thứ hai của lưới.

### Ưu tiên 2: lec08-s06-03, trả lại mắt xích k* và sửa cột Bảo đảm

- **Đổi dòng "p(k) ≤ p_FP"** thành:

  | Thủ tục | Bảo đảm | Vì sao | Giả thiết |
  |---|---|---|---|
  | Tỷ lệ dương giả | p(k) ≤ p_FP ≤ p(k) + k/(2√n): hai cận gần như bằng nhau | Jensen; 1 − x ≤ e^{−x}; X ít lệch | phi tiêu |

  Như vậy sinh viên đọc được rằng p(k) là cận dưới, và s06-05 có nguồn cho con số 0,0356.
- **Thêm một dòng giữa hai công thức:** "k* = β ln 2: tại k*, (1) = 1/2, nên p(k*) = 2^{−k*}".
- **Thêm chú thích (4)** dưới "/ln 2": "β = k*/ln 2, tức số bit mảng cho mỗi bit thử".
- **Định nghĩa β** ở đầu trang: "β = n/m, số bit mỗi khóa".
- **Hình nhỏ ở góc phải**, khoảng 25% bề ngang, đặt cạnh hàng công thức. Có thể thu gọn ô thủ tục XÂY/KIỂM-TRA còn một dòng để lấy chỗ.
  - Đường chữ U của p(k) với β = 8 (lấy từ s05-01), chấm tô tại k = 6 (0,0216), vạch đứng k* ≈ 5,5.
  - Vùng trái ghi "thêm bit thử", vùng phải ghi "mảng đầy hơn".
  - Dưới trục là một dải 16 ô với 8 ô tô màu, nhãn "nửa mảng là 1".

  Hình này cũng cho thấy chấm k = 6 là nguồn của 21 600 ở s06-01.
- **Thêm "cùng hàm, cùng mảng"** vào ô giả thiết của dòng không âm giả.

### Ưu tiên 3: lec08-s06-04, thêm "cách giữ" và cột "ví dụ đã chạy"

- **Thêm cách giữ vào ô bất biến**, mỗi ô một mệnh đề:
  - THEO-KHÓA: "chỉ thêm khi so đúng";
  - NGƯỠNG-GIẢM: "W = {h ≤ τ}, |W| ≤ G; (c, τ] trống nên τ ← c − 1 vẫn đúng";
  - HỒ-CHỨA: "mỗi ô bị thay 1/(r+1)";
  - BLOOM: "ĐẶT-BIT chỉ ghi 1, KIỂM-TRA chỉ đọc";
  - ĐỊNH-CỠ: "k tốt nhất trượt thì mọi k trượt".
- **Gọi tên trường hợp trong cột thời gian:**
  - BLOOM: "tốt nhất 1 (loại ở bit đầu), xấu nhất k (cho qua)";
  - NGƯỠNG-GIẢM: "một bước có thể bỏ nhiều bộ; khấu hao O(log G), cần chỉ mục có thứ tự";
  - ĐỊNH-CỠ: "≤ 3 vòng".
- **Thêm cột cuối "Ví dụ đã chạy"**, dùng một phần ba trang đang trống. Cột này nối bảng với các ví dụ chạy tay:

  | Thuật toán | Ví dụ đã chạy |
  |---|---|
  | THEO-KHÓA | ω = 3, a = 5: W = {1, 3, 4, 5} |
  | NGƯỠNG-GIẢM | G = 3: τ 9 → 6 → 3, còn 3 bộ An |
  | HỒ-CHỨA | s = 2, j = 2, 4, 1: [z, c], 4 lần ghi (kỳ vọng ≈ 3,57) |
  | BLOOM | 11 bit 10100101010; 29 là dương giả |
  | ĐỊNH-CỠ | p₀ = 0,0215: β 8 → 9 |

### Ưu tiên 4: lec08-s06-01, hình theo tỷ lệ, có nguồn số liệu

- **Thay ô dọc nhỏ bằng hai thanh ngang chung mép trái.** Thanh "dòng" dài hết cột; thanh "giữ" dài đúng tỷ lệ:
  - trọn khóa: "3·10⁹ bộ mỗi tháng" và "G = 10⁸", nhãn "÷30";
  - từng bộ: lấy ví dụ của s03-13, "r = 10⁶ bộ" và "s = 100 ô", nhãn "÷10⁴". Thanh này quá ngắn để vẽ thẳng, nên vẽ ký hiệu ngắt trục;
  - chỉ bit: "20 GB" và "1 GB", nhãn "÷20 = 8 bit mỗi địa chỉ".
- **Ghi rõ nguồn của ✗ ở cột chỉ bit:** "giả sử 10⁶ thư lạ mỗi ngày; β = 8, k = 6: p ≈ 0,0216, nên ≈ 21 600 lần tra đĩa". Thêm một ô 1 000 chấm, tô 22 chấm.
- **Cho ba cột hiện theo ba lượt bấm.**

### Ưu tiên 5: lec08-s06-05, câu hỏi có cả "vì sao"

- **Dòng 1:** thêm "lệch: truy vấn có nhiều người dễ bị bỏ (như An ở s03-07), nên số người mỗi truy vấn bị ước lượng thấp". Thay "Mệnh đề 08.14" bằng tên đã hiện trên trang ("tính đúng ngưỡng giảm, s03-05"), hoặc ghi số mệnh đề lên chính s03-05.
- **Dòng 2:** thêm "không dùng ngưỡng giảm: nghiêng về khóa ít bộ, làm lệch trung vị; câu hỏi tính trên bộ, không cần trọn khóa".
- **Dòng 3:** ghi phép tính thay cho kết quả trần: "k* = 7 ln 2 ≈ 4,85" và "cận trên 0,0347 + 5/(2√(7·10⁶)) ≈ 0,0356".
- **Thêm câu 4 vào phần trang còn trống** (lượt bấm 6): "Vì sao HẠ-NGƯỠNG bỏ mọi bộ có giá trị băm c, chứ không bỏ một bộ?" Lời giải: "bỏ một bộ thì cắt khóa; bất biến W = {h ≤ τ} cần (c, τ] trống (s03-05)". Đây là câu duy nhất kiểm đúng chỗ yếu nhất của phần kể lại.

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang (s06-01, s06-02, s06-03, s06-05), và ý 3 hỏng ở β*, k* và cận trên. Vì vậy ba tiêu chí có điều kiện (Ý đồ của mạch, Hiểu trực quan thuật toán, Liên kết ví dụ–toán) đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 5,5 |
| Liên kết ví dụ–toán | 6 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
