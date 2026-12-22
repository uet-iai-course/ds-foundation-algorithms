# Nhận xét của Claude CLI (thay Codex): mạch 4 "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 7 trang (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach4-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-02, lec12-s04-03, lec12-s04-04, lec12-s04-05, lec12-s04-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 4: "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" (lec12-s04-00 … lec12-s04-06)

## Kể lại như sinh viên

*Tôi đã học mạch 1–3 và chỉ đọc chữ và hình trên 7 trang này.*

### 1. Ý đồ của phần này

Ở mạch 1 (s01-09) tôi đã gặp bài toán 2: truy vấn có nhiều điều kiện, mỗi điều kiện có một chỉ mục và trả về một tập định danh. Mạch này cho thấy nên giao các tập định danh trước rồi mới đọc bản ghi. Làm vậy chỉ phải đọc khối của phần giao (khối 4), thay vì khối của mọi bản ghi thỏa một điều kiện (khối 1, 3, 4). Muốn giao nhanh thì xếp hai danh sách tăng dần rồi trộn bằng hai con trỏ. Mạch đi theo thứ tự: tính chất (s04-01), thuật toán TRỘN (s04-02), chạy tay (s04-03), cài đặt (s04-04), tính đúng và chi phí (s04-05), bài tập (s04-06).

Những chỗ tôi không kể lại được:
- **Đầu vào và đầu ra của bài toán: không rút ra được từ trang chiếu (lec12-s04-00).** Phụ đề vẫn gộp bài toán với cách giải ("xếp tăng rồi trộn"), nên tôi phải lật lại s01-09.
- **Giao trước rẻ hơn lọc sau bao nhiêu mili giây, và có phải lúc nào cũng rẻ hơn không: không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-05).** Trang chỉ đếm khối bản ghi (1, 3, 4 so với 4). Công thức thời gian duy nhất ở s04-05 lại chỉ tính chi phí đọc danh sách.
- **Vì sao trang tính chất có năm dòng, và mỗi dòng dẫn tới quyết định gì: không rút ra được từ trang chiếu (lec12-s04-01).**

### 2. Các phương pháp và thuật toán

**(a) Lọc sau** (chỉ có tên, ở s04-01 và s04-03)
- Ý tưởng tôi đoán được: tra chỉ mục của một điều kiện, đọc từng bản ghi tìm được, rồi kiểm điều kiện kia trong bộ nhớ.
- Các bước, dùng chỉ mục nào, tốn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-03).** Ở s04-03 tôi tự đối chiếu "lọc sau: khối 1, 3, 4" với nhãn khối dưới 1, 7, 11 và đoán rằng lọc sau dùng chỉ mục Comp. Sci.

**(b) Giao trước, tức quy trình đầy đủ của bài toán 2**
- Ý tưởng, theo phụ đề s04-00: lấy tập định danh của từng điều kiện, xếp tăng, trộn, rồi chỉ đọc khối của phần giao.
- Các bước "tra chỉ mục → xếp → TRỘN → đọc khối" chỉ có trong một câu phụ đề, không có mã giả. Bước xếp ([2, 11, 4] → [2, 4, 11]) xuất hiện ở s04-01 nhưng không có trong thuật toán nào. Cách đọc khối của phần giao và chi phí của bước đó: **không rút ra được từ trang chiếu (lec12-s04-02).**

**(c) TRỘN(L₁, L₂, ⊙)** (s04-02, s04-03)
- Ý tưởng: hai danh sách đều tăng, nên so hai phần tử đang đứng đầu. Số nhỏ hơn chắc chắn không có ở danh sách kia. Xuất hay không tùy phép toán, rồi tiến con trỏ của số đó.
- Các bước, kể bằng lời:
  1. Đặt một con trỏ ở đầu mỗi danh sách.
  2. Khi cả hai danh sách còn phần tử, so hai phần tử đang trỏ:
     - bằng nhau: phần tử có ở cả hai; giao và hợp xuất, hiệu không xuất; tiến cả hai con trỏ;
     - bên L₁ nhỏ hơn: phần tử chỉ có ở L₁; hợp và hiệu xuất; tiến con trỏ L₁;
     - bên L₂ nhỏ hơn: phần tử chỉ có ở L₂; chỉ hợp xuất; tiến con trỏ L₂.
  3. Khi một danh sách hết, xuất phần còn lại của L₁ nếu phép toán là hợp hoặc hiệu, và phần còn lại của L₂ nếu là hợp.
- Ở s04-03 tôi theo được từng bước nhờ tam giác i, j, năm vòng tròn đánh số và các ô chuyển xám. Câu hỏi trắc nghiệm có các phương án nhiễu tốt. Giờ tôi cũng biết ∖ ứng với truy vấn "Comp. Sci. và không lương từ 90 000".
- Vì sao "số nhỏ hơn không có ở danh sách kia": tôi hiểu được nửa lý do (phần phía trước của danh sách kia toàn số lớn hơn). Nửa còn lại, tức các số *đã bị vượt qua* của danh sách kia đều nhỏ hơn số này: **không rút ra được từ trang chiếu (lec12-s04-02, lec12-s04-05).**
- Khác lọc sau ở đâu: TRỘN chỉ làm việc trên định danh, chưa đọc bản ghi nào.
- Dải "∪: cả ba vùng" (s04-03) chỉ có hai dải được vẽ, nên tôi không biết "ba vùng" là gì. Kết quả cụ thể của phép hợp: **không rút ra được từ trang chiếu (lec12-s04-03).**

**(d) Hàng bit và phủ định** (s04-01)
- Tôi đoán 010000001000 là tập {2, 9} viết thành bit. Tôi cũng đoán "phủ định: mọi định danh còn tồn tại" nghĩa là lấy tất cả định danh trừ đi tập thỏa điều kiện.
- Hai dòng này dùng để làm gì trong mạch, và liên hệ thế nào với bài 12.16 ở s04-06: **không rút ra được từ trang chiếu (lec12-s04-01, lec12-s04-06).**

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| [2, 11, 4]: 90 000 < 92 000 < 95 000 → [2, 4, 11] (s04-01) | Chỉ mục lương trả định danh theo thứ tự lương nên phải xếp lại theo định danh. | Ai có lương bao nhiêu không có trên trang nào của mạch 4, nên tôi không kiểm được. Chi phí của bước xếp: **không rút ra được (lec12-s04-01).** |
| Bảng ✓ (s04-02) | Mỗi kiểu so sánh (=, <, >) quyết định xuất hay không cho từng phép toán. | Đủ. |
| 5 = 3 + 3 − 1 (s04-03) | Năm phép so bằng tổng độ dài trừ một. | Đây là trường hợp nhiều nhất, vì sao trừ 1: **không rút ra được (lec12-s04-03).** |
| Bất biến: đã xét < min(L₁[i], L₂[j]), xuất đúng; khởi tạo i = j = 1 (s04-05) | Mọi số nhỏ hơn số bé nhất đang trỏ đã được xử lý và xuất đúng. | Vì sao bất biến đúng khi i = j = 1, lý do của dòng "nhỏ hơn: không ở bên kia", và bất biến cho gì khi vòng lặp kết thúc: **không rút ra được (lec12-s04-05).** |
| min(\|L₁\|, \|L₂\|) tới \|L₁\| + \|L₂\| − 1 (s04-05) | Mỗi lần so tiến ít nhất một con trỏ, nên số lần so không vượt tổng độ dài. | Vì sao trừ 1, vì sao ít nhất là min, mỗi biên xảy ra với dữ liệu nào: **không rút ra được (lec12-s04-05).** |
| 2t_S + (b₁ + b₂)t_T = 8,2 ms (s04-05) | (1) hai lần định vị, (2) truyền b₁ + b₂ khối. | "b_k: khối L_k" đọc được thành *các khối bản ghi của L_k*, vì trang ngay trước ghi "khối 1, 3, 4" dưới L₁, tức b₁ = 3. Vì sao định vị đúng hai lần, chi phí đọc khối 4 của phần giao, và so với lọc sau ra sao: **không rút ra được (lec12-s04-05).** |

---

## Đề xuất nào đã thực hiện, thực hiện tốt đến đâu

| Đề xuất trong `nhan-xet-truoc.md` | Trạng thái | Đánh giá |
|---|---|---|
| s04-03: nói rõ nghĩa của ∖ | **Đã làm** | Tốt. Dòng "∖: Comp. Sci. và không lương từ 90 000" gỡ được mâu thuẫn giữa chữ "và" trên tiêu đề với câu hỏi về ∖. Còn có thể ghi thêm "tức lương dưới 90 000: Srinivasan, Katz" để đáp án {1, 7} có nghĩa. |
| s04-03: vẽ con trỏ i, j; ô đã vượt qua chuyển xám | **Đã làm** | Tốt. Tam giác i, j, nhãn "đã vượt qua" có đường nối vào ô 1, cột phải ghi "i tiến / j tiến". Dòng "cả hai hết; phần còn lại: rỗng" khớp với hai dòng cuối mã giả. |
| s04-03: nối với số phép so | **Làm một phần** | Có "5 = 3 + 3 − 1" nhưng chưa nói đây là trường hợp *nhiều nhất*. Chưa có lượt bấm cho trường hợp ít nhất. |
| s04-03: bảng trạng thái, dải ∪ có nội dung cụ thể | **Chưa làm** | Dòng "∪: cả ba vùng" vẫn khó hiểu, vì hình chỉ vẽ hai dải. |
| s04-05: khởi tạo bất biến | **Làm một phần** | Mới có dòng "i = j = 1". Chưa nói vì sao bất biến đúng ở lúc đó ("chưa có số nào nhỏ hơn min bị bỏ sót, chưa xuất gì"). |
| s04-05: bất biến nêu "xuất đúng" | **Đã làm** | Đạt. |
| s04-05: định nghĩa b₁, b₂ | **Làm một phần, chưa tốt** | "b_k: khối L_k" quá ngắn và dễ đọc nhầm thành khối bản ghi (xem bảng công thức ở trên). |
| s04-05: ghi rõ "min" là min của gì | **Đã làm** | min(\|L₁\|, \|L₂\|) đã rõ, nhưng chưa có ví dụ cho từng biên. |
| s04-05: bước kết thúc; lý do "nhỏ hơn"; tốt nhất/xấu nhất; trung bình; bộ nhớ; chi phí đầy đủ so với lọc sau | **Chưa làm** | Đây là nhóm quan trọng nhất của nhận xét trước, và vẫn còn nguyên. |
| s04-06: đổi tiêu đề | **Đã làm** | Đạt. |
| s04-06: gợi ý chạy tay; nối phủ định với E ∖ L(φ) | **Chưa làm** | |
| s04-00: phụ đề nêu bài toán, có câu hỏi dẫn | **Chưa làm** | |
| Trang mới "ví dụ và vai trò" (lưới 12 ô, hai thanh thời gian, ứng dụng) | **Chưa làm** | |
| s04-01: cột "hệ quả, dùng ở"; lập luận "giao ⊆ L₁" | **Chưa làm** | |
| Trang ý tưởng (trục định danh, vạch quét) | **Chưa làm** | |
| s04-02: CHỌN-HỘI gọi TRA-CHỈ-MỤC, XẾP, TRỘN; LỌC-SAU theo vòng rút gọn | **Chưa làm** | |
| s04-04: đoạn mã kèm lưu ý | **Chưa làm** | "tron từ 0" và "DemSoSanh" vẫn chưa giải thích được điều gì. |
| Trang cải tiến; trỏ sang mạch 5 | **Chưa làm** | |

**Tóm lại:** các sửa nhỏ, cục bộ (s04-03, vài dòng của s04-05, tiêu đề s04-06) đã làm và làm khá tốt. s04-03 giờ là trang mạnh nhất của mạch. Mọi đề xuất về cấu trúc thì chưa làm: phát biểu bài toán, trang ví dụ và vai trò, tính chất có hệ quả, ý tưởng, hàm chính, thuật toán phụ, cải tiến. Vì vậy trình tự NT-DSFA-14 vẫn lệch gần như ở cùng những chỗ như lần trước.

---

## Những chỗ cần sửa trước hết

1. **Chi phí không khớp nhau và không có phép so sánh (s04-05, liên quan s01-09).**
   - s01-09 chỉ tính khối bản ghi ("giao trước: 4,1 ms"). s04-05 chỉ tính danh sách ("8,2 ms"). Sinh viên dễ kết luận giao trước tốn 8,2 ms, bằng đúng con số "riêng Finance: 8,2 ms" ở s01-09, tức là không lợi gì.
   - Cần một công thức tổng và hai con số đặt cạnh nhau, theo quy ước đọc rời của s01-09 và s02-17, mỗi danh sách một khối liền:
     - Lọc sau (theo Comp. Sci.): đọc L₁ 4,1 + khối 1, 3, 4 là 3 · 4,1 = **16,4 ms**.
     - Giao trước: đọc L₁, L₂ 2 · 4 + 2 · 0,1 = 8,2, cộng khối 4 là 4,1 = **12,3 ms**.
   - Từ đó rút ra một tính chất kèm lời chứng minh. Giao trước trả thêm một lần đọc danh sách (t_S + b₂t_T) nhưng bớt được các khối không thuộc phần giao. Vì phần giao nằm trong L₁, số khối bớt được không âm. Giao trước thắng khi (số khối bớt được) · (t_S + t_T) > t_S + b₂t_T. Ở ví dụ: 2 · 4,1 = 8,2 > 4,1.
   - Lưu ý: nếu cho phép đọc liền khối 3–4 thì lọc sau còn 12,4 ms, gần hòa. Nên ghi rõ quy ước, hoặc thêm một dòng ở quy mô lớn để thấy giao trước thắng rõ.
2. **Định nghĩa b_k rõ ràng (s04-05):** "b_k: số khối chứa *chính danh sách định danh* L_k (không phải khối bản ghi); mỗi danh sách nằm liền nên định vị một lần."
3. **Lý do của "số nhỏ hơn không có ở bên kia" (s04-02 hoặc s04-05),** nói đủ hai phía: phần phía trước của danh sách kia lớn hơn vì danh sách tăng; phần đã bị vượt qua nhỏ hơn vì nó bị vượt qua chính vì nhỏ hơn.
4. **Hàm chính có tên (s04-02):** CHỌN-HỘI gọi TRA-CHỈ-MỤC, XẾP (chỉ khi chỉ mục trả theo giá trị), TRỘN rồi ĐỌC-KHỐI. Kèm LỌC-SAU theo vòng rút gọn để có đối chứng.
5. **Phát biểu bài toán (s04-00):** nhắc lại Đầu vào/Đầu ra của s01-09 và tách lời giải ra khỏi phụ đề.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| Bài toán | s04-00 | Phụ đề không đổi: "…xếp tăng rồi trộn, chỉ đọc khối của phần giao". | **Lệch:** lời giải nêu ngay trong phát biểu; không có Đầu vào/Đầu ra. |
| Ví dụ | s04-01 (dòng đầu bảng) | Comp. Sci. [1, 7, 11], lương [2, 11, 4]; không có hình, không có tên, không có lương. | **Lệch:** không có trang ví dụ. Hình nối định danh với khối chỉ xuất hiện ở s04-03, sau mã giả. |
| Ứng dụng thực tế | s04-00 (từ khóa) | "hệ CSDL, máy tìm kiếm". | **Lệch:** không có câu nào nói phép trộn đóng vai trò gì trong hệ thật. |
| Tính chất (có chứng minh) | s04-01 | 5 dòng cụm từ, hiện một lần. | **Lệch:** không có hệ quả, không có lập luận. Dòng "hội khớp ít" thiếu chứng minh (giao ⊆ L₁) và thiếu điều kiện thắng ở mục 1 phía trên. Ba dòng cuối thuộc mạch 5 nhưng không ghi như vậy. |
| Ý tưởng | s04-02 (phụ đề) | Một câu. | **Lệch:** không có hình ý tưởng; lý do của khẳng định "số nhỏ hơn" chỉ có một nửa (mục 3 phía trên). |
| Mã giả đủ bước, hàm con có tên, gọi lại | s04-02 | TRỘN đầy đủ, có bảng ✓. | **Lệch:** không có hàm chính; XẾP và ĐỌC-KHỐI không có trong mã giả nào. |
| Chạy tay ngay sau mã giả, hiện dần | s04-03 | Có con trỏ, 5 phép so đánh số, ô chuyển xám, câu hỏi, lời giải ở lượt bấm 6. | **Đạt**, phần lớn. Còn thiếu dải ∪ cụ thể và nhãn "nhiều nhất" cho 5 = 3 + 3 − 1. |
| Cài đặt | s04-04 | Bảng từ khóa, không đổi so với lần trước. | **Lệch nhẹ:** không có mã, không nêu rủi ro cụ thể. |
| Đánh giá | s04-05 | Khởi tạo, bất biến, duy trì, phép so, thời gian đọc danh sách. | **Lệch:** thiếu kết thúc; thiếu dữ liệu cho tốt nhất/xấu nhất; thiếu trung bình, bộ nhớ, chi phí xếp, chi phí đọc khối kết quả, so sánh với lọc sau. Trang không hiện dần. |
| Cải tiến | — | Không có. | **Lệch:** không bàn danh sách lệch kích thước hay nhiều danh sách. Không có cầu nối sang mạch 5, trong khi s05-00 mở đầu bằng "TRỘN tốn tới 10 000 phép so". |
| Bài tập cuối mạch | s04-06 | Tiêu đề đã khớp nội dung. | Lệch nhẹ: không có gợi ý; phủ định ở 12.16 không nối với dòng "phủ định" của s04-01. |
| Thuật toán phụ (vòng rút gọn) | — | Lọc sau chỉ có tên. | **Lệch:** thiếu ý tưởng, mã giả và chi phí của lọc sau. |

---

## Góp ý theo trang (chỉ phần còn lại hoặc mới phát hiện)

### lec12-s04-00
- Phụ đề đề xuất: "Bài toán 2 (s01-09): mỗi điều kiện cho một tập định danh; tìm các định danh thỏa *mọi* điều kiện mà đọc ít khối nhất."
- Câu hỏi dẫn: "Comp. Sci. có 3 người, lương ≥ 90 000 có 3 người. Đọc bản ghi rồi lọc, hay giao định danh trước?"

### Trang mới sau s04-00: "Ví dụ: lọc sau hay giao trước"
Hình đề xuất:
- Lưới 12 ô của s01-09, có tên giảng viên và vạch chia khối 1–4.
- Hai hàng tô màu:
  - Comp. Sci.: ô 1 Srinivasan, 7 Katz, 11 Brandt;
  - lương ≥ 90 000: ô 2 Wu 90, 4 Einstein 95, 11 Brandt 92, kèm mũi tên nhỏ "chỉ mục trả 2 → 11 → 4" để chuẩn bị cho bước xếp.
- Ô 11 viền đậm.
- Bên phải, hai thanh thời gian cùng tỉ lệ, định vị màu lam và truyền màu cam như s01-08:
  - lọc sau: 1 danh sách + khối 1, 3, 4, tổng 16,4 ms;
  - giao trước: 2 danh sách + khối 4, tổng 12,3 ms.
- Dòng ứng dụng: "bộ tối ưu truy vấn chọn giữa hai cách này; máy tìm kiếm tính `a AND b` bằng giao hai danh sách đảo (mạch 5)".

### lec12-s04-01
- Thêm cột "Hệ quả, dùng ở" và hiện dần từng dòng (bảng hệ quả cụ thể xem nhận xét trước).
- Dòng "hội khớp ít" nên ghi kèm lập luận một dòng: "mỗi định danh của phần giao thuộc L₁, nên khối của phần giao ⊆ khối của L₁; giao trước thắng khi số khối bớt được · 4,1 > t_S + b₂t_T".
- Dòng "xếp theo định danh": thêm tên người cạnh từng mức lương (Wu, Brandt, Einstein) để sinh viên kiểm được.

### Trang mới trước s04-02: "Ý tưởng: vạch quét trên trục định danh"
- Hình: trục 1..12; chấm của L₁ vẽ phía trên trục, chấm của L₂ phía dưới.
- Vạch đứt đặt tại min của hai số đang trỏ và trượt dần sang phải; mọi chấm bên trái vạch đã xử lý.
- Khung lập luận ở bước đầu: "2, 4, 11 đều > 1 (L₂ tăng); bên trái vạch không còn chấm L₂ nào chưa xét ⇒ 1 không có trong L₂".
- Hình này cũng chính là lưới bit của mạch 5.

### lec12-s04-02
- Thêm khung CHỌN-HỘI và LỌC-SAU, mỗi hàm 4–5 dòng (mã giả đề xuất xem nhận xét trước).
- Bố cục: chú thích "▷ chỉ ở L₁" và "▷ phần còn lại" chạm mép khung mã, chữ L₁ bị cắt. Nên thu cỡ chữ hoặc nới khung.

### lec12-s04-03 (đã tốt hơn nhiều, còn lại ba việc)
1. Thêm dải thứ ba "chỉ ở L₂: 2, 4" ngay dưới dải ∖, để nhãn "chỉ ở L₂" đang treo dưới ô 4 có chỗ về. Sửa "∪: cả ba vùng" thành "∪ = ba dải gộp lại: {1, 2, 4, 7, 11}".
2. Đổi "5 = 3 + 3 − 1" thành "5 = 3 + 3 − 1: nhiều nhất, vì hai danh sách xen kẽ tới phần tử cuối". Thêm một lượt bấm phụ: TRỘN([1, 7, 11], [1, 7, 11], ∩) chỉ cần 3 phép so, đúng bằng min.
3. Dòng xám "lọc sau: khối 1, 3, 4" nên ghi kèm thời gian (16,4 ms so với 12,3 ms), hoặc trỏ sang trang ví dụ mới.

### lec12-s04-04
Dùng đoạn mã Python khoảng 15 dòng, mỗi lưu ý chỉ vào dòng mã tương ứng:
- `i < len(L1)` thay cho `≤`, vì chỉ số bắt đầu từ 0;
- một vòng lặp có hai phép so (`==` rồi `<`) nhưng chỉ đếm **một** phép so ba ngả, để khớp với số 5;
- ∖ không đối xứng nên thứ tự đối số quan trọng;
- kiểm đầu vào tăng nghiêm ngặt, nối với bài tập phần tử trùng ở s04-06.

### lec12-s04-05
- **Khởi tạo:** "i = j = 1: chưa xét số nào, chưa xuất gì, nên bất biến đúng hiển nhiên."
- **Duy trì, trường hợp "nhỏ hơn":** "L₂[j..] > L₁[i] vì L₂ tăng; L₂[..j−1] < L₁[i] vì đã bị vượt qua."
- **Thêm dòng kết thúc:** "một danh sách hết; phần còn lại của danh sách kia không có ở bên đã hết, nên xuất theo bảng ✓."
- **Hình lưới đường đi:**
  - Trục ngang là L₁, trục dọc là L₂. Mỗi phép so là một bước: sang phải, lên trên, hoặc chéo khi bằng nhau.
  - Đường của ví dụ: phải, lên, lên, phải, chéo, tổng 5 bước.
  - Đường xấu nhất là bậc thang dài \|L₁\| + \|L₂\| − 1. Trừ 1 vì phép so cuối cùng làm một danh sách hết.
  - Đường tốt nhất có min(\|L₁\|, \|L₂\|) bước: toàn chéo, hoặc danh sách ngắn nằm trọn bên trái danh sách dài.
  - Hình này cũng trả lời câu hỏi tự kiểm tra ở s06-04.
- **Thời gian đầy đủ:** 2t_S + (b₁ + b₂)t_T + (số khối của phần giao)(t_S + t_T), cộng chi phí XẾP nếu có. Ví dụ: 8,2 + 4,1 = 12,3 ms < 16,4 ms.
- **Bộ nhớ:** mỗi danh sách chỉ cần một khối đệm, nên trộn được cả danh sách lớn hơn bộ nhớ. Đây đúng là chủ đề "ngoài bộ nhớ" của bài.
- **Hiện dần:** bất biến → lưới đường đi → thời gian.

### Trang mới: cải tiến (vòng rút gọn)
- **Danh sách lệch kích thước:** tìm nhị phân từng phần tử của danh sách ngắn trong danh sách dài.
- **Nhiều điều kiện:** giao bắt đầu từ danh sách ngắn nhất.
- **Câu chuyển mạch:** "5 000 + 5 000 định danh: tới 10 000 phép so. Nhanh hơn được không? → mạch 5." Câu này nối thẳng vào phụ đề của s05-00.

### lec12-s04-06
- Gợi ý cho câu phần tử trùng: "chạy tay; đếm số lần 2 xuất hiện trong kết quả; bất biến ở s04-05 hỏng ở bước nào?"
- Cho 12.16: thêm dòng nhắc "¬φ = (mọi định danh còn tồn tại) ∖ L(φ), xem s04-01; ¬(A < v) ⇔ A ≥ v, dùng TÌM-KHOẢNG của mạch 2".
- Lỗi chữ: dấu nháy mở của "Brooklyn" đang hiện thành ” ở cả hai đầu. Nên viết `"Brooklyn"` trong `\texttt` hoặc dùng “Brooklyn”.

---

## Đề xuất thứ tự trang

1. s04-00: phát biểu bài toán, có câu hỏi dẫn.
2. **Mới:** ví dụ và vai trò (lưới 12 ô, 16,4 ms so với 12,3 ms, ứng dụng).
3. s04-01: tính chất có hệ quả và lập luận "giao ⊆ L₁".
4. **Mới:** ý tưởng (vạch quét).
5. s04-02: TRỘN, cộng CHỌN-HỘI và LỌC-SAU.
6. s04-03: chạy tay, thêm dải ∪ và nhãn xấu nhất/tốt nhất.
7. s04-04: cài đặt có đoạn mã.
8. s04-05: bất biến đủ ba bước, lưới đường đi, thời gian đầy đủ, bộ nhớ.
9. **Mới:** cải tiến và câu chuyển sang mạch 5.
10. s04-06: bài tập có gợi ý.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
