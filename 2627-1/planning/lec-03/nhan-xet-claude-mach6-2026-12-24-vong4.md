# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 8 trang (lec03-s06-00, lec03-s06-01, lec03-s06-02, lec03-s06-03, lec03-s06-04, lec03-s06-05, lec03-s06-06, lec03-s06-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec03-s06-00, lec03-s06-01, lec03-s06-02, lec03-s06-03, lec03-s06-04, lec03-s06-05, lec03-s06-06, lec03-s06-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 6 "Tổng kết" (lec03-s06-00 … lec03-s06-07), bản sau chỉnh sửa

## Kể lại như sinh viên

*Mục này chỉ dựa vào ảnh và chữ trên 8 trang của mạch 6. Tôi giả định sinh viên đã học mạch 1–5. Chỗ nào chính các trang này không đủ để kể lại, tôi ghi rõ.*

### 1. Ý đồ của phần này

Bài có hai câu hỏi, nêu ở lec03-s06-01:
- Chỉ dựa vào liên kết thì chấm điểm một tỷ trang thế nào?
- Tính các điểm đó thế nào khi một máy không giữ nổi đồ thị?

Hình ba ô ở cùng trang trả lời luôn:
- Có bước dịch chuyển thì điểm là duy nhất. Ví dụ bốn trang cho (27, 19, 19, 19)/84.
- Muốn sai số dưới 10⁻⁸ thì cần 118 vòng; nếu dừng theo τ thì chậm nhất 129 vòng.
- Mỗi vòng tính theo hàng khối với k = 5. Mỗi tác vụ cần 3,3·10⁹ byte, dưới B_max. Lượng byte vào Reduce (H) là 1,2·10¹⁰, bằng 1/5 so với cách k² khối. Nhân với 118 vòng thì được 1,4·10¹².

Sau đó phần này ôn lại qua các bảng: kết quả toán (s06-02), lưới thuật toán × ba đồ thị hỏng (s06-03), ba cách tính một vòng (s06-04), tính đúng và chi phí (s06-05). Cuối cùng là câu hỏi tự kiểm tra (s06-06) và tài liệu, bài tập (s06-07).

Ý đồ giờ kể lại được gần đủ. Nhãn "× 5" đã đổi thành "mỗi tác vụ", vạch 23 đã bỏ khỏi trục. Còn bốn chỗ hổng:
- **Bốn vạch tím nét đứt** ra từ A, B, C, D vẫn không dẫn tới đâu. Nhãn "1 − β: tới trang đều" đứng riêng ở góc dưới. Ở lec03-s03-01, nét đứt đi ra ngoài nghĩa là "điểm mất". Sinh viên không biết phần 1 − β đi đâu và quay về trang nào: **không rút ra được từ trang chiếu (lec03-s06-01)**.
- **Số "bốn trang: 23"** với β = 0,85 chưa xuất hiện ở mạch nào trước. Mạch 3 chỉ có số 21, ứng với β = 4/5 (lec03-s03-12). Muốn biết vì sao là 23, sinh viên phải tự làm lại phép tính của s03-12 với β = 0,85: **không rút ra được từ trang chiếu (lec03-s06-01)**.
- **Số 3,3·10⁹ và k ≥ 4,1** cần B_buf = 10⁸, nhưng s06-01 không ghi giá trị này. Giá trị chỉ xuất hiện ở câu 3 của s06-06, tức sau hình.
- **Hai nhóm thanh trong ô "tính" dùng hai thang khác nhau** mà không ghi chú. Thanh 1,6·10¹⁰ (bộ nhớ MapReduce) dài bằng thanh 6·10¹⁰ (H của k² khối). Thanh 3,3·10⁹ dài bằng thanh 1,2·10¹⁰. Nhìn vào, sinh viên dễ tưởng "bộ nhớ mỗi tác vụ bằng H của hàng khối".

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Chạy thế nào (bằng lời) | Vì sao giải được, khác cách trước ở đâu | Chỗ không kể lại được |
|---|---|---|---|---|
| Phép lặp lũy thừa (s06-03, s06-05) | Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới, rồi lặp lại. | Mỗi vòng có ba việc: đặt mảng mới về 0, cộng phần nguồn gửi theo từng cạnh, đo Δ. Dừng khi Δ ≤ τ hoặc khi hết K vòng. Ba việc này đọc được từ dòng chú "2n + m" ở s06-03. | Đây là cách gốc. Lưới ở s06-03 cho thấy nó hỏng trên cả ba đồ thị: tổng điểm về 0, C hút hết điểm, điểm dao động. | Kể lại được. Các ô ✗ chưa có số minh họa (ví dụ "tổng 3/4 sau 1 vòng"). |
| Bù nút cụt (s06-02, s06-03) | Điểm đang nằm ở nút cụt được chia đều cho mọi trang. | Mỗi vòng thêm hai việc: tính δ, rồi cộng δ/n vào mọi trang. Đọc được từ "M̄: cột cụt thay bằng u" và "4n + m thêm δ và phần chung". | Hết rò điểm: C cụt hội tụ về (3, 4, 4, 4)/15. Bẫy và đường vẫn hỏng. | Kể lại được. "δ: điểm ở nút cụt" nên ghi rõ là *tổng* điểm. |
| PageRank (s06-01 → s06-03) | Mỗi trang giữ phần β của điểm nhận theo liên kết; phần 1 − β được chia đều cho mọi trang. | Mỗi vòng: tính δ, cộng theo cạnh được zᵢ, tính phần chung c, rồi đặt điểm mới bằng β·zᵢ + c. | F co với hệ số β nên có đúng một điểm cố định và sai số giảm theo cấp số nhân. Cả ba ô của lưới đều ✓. Ô bẫy C nay ghi "C: 95/148 ≈ 64%", đã rõ. | Vạch dịch chuyển trên hình không có đích (đã nêu ở mục 1). |
| Một vòng MapReduce (s06-02, s06-04, s06-05) | Mỗi cạnh phát một cặp (đích, phần điểm); cộng theo khóa rồi tính β·z + c. | Mỗi trang phát thêm cặp (i, 0). Mỗi tác vụ giữ cả r. Tổng theo khóa i bằng (M₀r)ᵢ. | Kết quả đúng là F(r), nhưng bộ nhớ 16n + B_buf vượt B_max. | Ai gộp (Combine chỉ cộng) và ai tính β·z + c (Reduce) thì mạch này không nói: **không rút ra được từ trang chiếu (lec03-s06-02, lec03-s06-04)**. |
| k² khối (s06-01, s06-04) | Chia trang thành k đoạn; mỗi tác vụ giữ một khối M_ab và một đoạn r_b. | Lưới 5×5 tô một ô, tức một tác vụ; tổng cộng 25 tác vụ. | Bộ nhớ chia cho k nên dưới B_max. Đổi lại, H có thể tới 6·10¹⁰. | Nay đã có "M_ab: cạnh V_b → V_a" và hai vế của min, nên kể lại được. Còn "kn: mỗi trang tới k khối" đọc thành "trang đi tới k khối". Ý đúng là "khóa i nhận cặp từ tối đa k khối cùng hàng". |
| Hàng khối (s06-01, s06-04, s06-05) | Một tác vụ cộng xong cả một hàng khối, nên mỗi trang chỉ gửi một cặp. | Tác vụ đọc lần lượt M_a1 … M_ak, mỗi lần thay một r_b. Hết hàng thì zᵢ đã đủ phần từ mọi nguồn (bất biến ở s06-05). | H = 12n, ghi rõ "mỗi trang một cặp". Nhờ định nghĩa M_ab, sinh viên suy ra được: một hàng của lưới là mọi khối có cùng đích V_a. | Việc tính β·z + c ngay trong Map, Reduce chỉ ghép, thì không có trên trang. Đổi lại phải chấp nhận "chỉ k tác vụ"; ý này đã bị bỏ khỏi s06-04 và chỉ còn "5 tác vụ" ở s06-01. |

### 3. Công thức chính

- **Σᵢ(M₀r)ᵢ = Σⱼrⱼ** (s06-02): tổng điểm giữ nguyên khi mọi trang có liên kết ra, vì mỗi cột có tổng 1. Kể lại được.
- **F(r) = βM̄r + (1−β)u** (s06-02): phần β đi theo liên kết (đã bù nút cụt), phần 1 − β chia đều cho mọi trang. Kể lại được.
- **‖rᵗ − r\*‖₁ ≤ 2βᵗ** (s06-01, s06-02, s06-05): số 2 là khoảng cách xa nhất lúc xuất phát ("≤ 2: xa nhất"); mỗi vòng khoảng cách co lại β lần. Kể lại được.
- **‖r^{t+1} − r\*‖₁ ≤ β/(1−β)·Δₜ** và **τ ≤ (1−β)ε/β** (s06-02): dùng Δₜ, đại lượng đo được, để chặn sai số mà ta không biết. Đặt vế phải ≤ ε thì ra τ. Kể lại được.
- **F(r)ᵢ = βzᵢ + c, c = ((1−β)+βδ)/n** (s06-02): zᵢ là phần trang i nhận theo liên kết. c là phần chung mọi trang cùng nhận, gồm phần dịch chuyển và phần bù nút cụt. Kể lại được.
- **2n + m, 4n + m** (s06-03): có dòng chú cho từng số hạng. Kể lại được.
- **16n/k + B_buf ≤ B_max ⇒ k ≥ 4,1** (s06-01, s06-04):
  - Số 16n giờ không được giải nghĩa ở đâu trong mạch. Nhận xét trước ghi rằng chú "16n: r và mảng tổng" nằm ở s06-04, nhưng bản hiện tại không có dòng này.
  - Cột "Một tác vụ giữ" của dòng MapReduce ghi "cả r", gợi ý chỉ 8n.
  - B_buf = 10⁸ không có ở s06-01.
  - Kết luận: **không rút ra được từ trang chiếu (lec03-s06-01, lec03-s06-04)** vì sao 16n và vì sao ra số 4,1. Sinh viên phải nhớ lại lec03-s05-05.
- **H = 12q, q ≤ min(kn, n+m)** (s06-04): nay kể lại được phần lớn. 12 là số byte một cặp, q là số khóa phân biệt. Còn hai chỗ lệch: "n + m: mỗi cạnh một cặp" quên n cặp khởi tạo (i, 0), và chữ "tới k khối" gây hiểu nhầm.
- **Δ₀ ≤ 2β, mỗi vòng nhân β ⇒ ≤ 129 vòng** (s06-05): nay đã có chuỗi lý do, và τ ≈ 1,76·10⁻⁹ được thế số. Lệch một vòng (vì sao 128 thành 129) không được nói, nhưng ở mức tổng kết thì chấp nhận được.
- **1,2·10¹⁰ × 118 = 1,4·10¹²** (s06-01): kể lại được.

**Cần sửa trước hết:**
1. s06-01: vẽ đích "chọn đều" cho vạch dịch chuyển; ghi B_buf = 10⁸; tách hoặc ghi rõ hai thang; bỏ số 23 hoặc chỉ ra nguồn của nó.
2. s06-04: ghi lại nghĩa 16n ("r và mảng tổng"); sửa "n + m" và "tới k khối".
3. s06-02 hoặc s06-04: một dòng nói "Combine chỉ cộng; β·z + c ở Reduce (hàng khối: cuối Map)".

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| s06-01: bỏ hoặc giải nghĩa vạch 23 | **Đã làm** | Trục t chỉ còn 0 và 118. Chữ "bốn trang: 23 (β = 4/5: 21)" vẫn nằm trong ô, và số 23 chưa được dạy ở mạch nào trước. |
| s06-01: đổi "3,3·10⁹ × 5" | **Đã làm, tốt** | Nay ghi "3,3·10⁹ mỗi tác vụ", hết bị đọc nhầm. |
| s06-01: chia lượt bấm 0–4 | **Chưa làm** | `mach.md` vẫn không có ⟨bấm⟩ ở s06-01. Ba ô hiện cùng lúc với hai câu hỏi. |
| s06-01: đích "chọn đều" cho vạch dịch chuyển | **Chưa làm** | Vẫn là bốn vạch tím cụt. |
| s06-01: dòng "27 + 3·19 = 84" | **Chưa làm** | |
| s06-01: chấm rỗng ở t = 129 trên trục | **Chưa làm** | 129 vẫn chỉ là chữ. |
| s06-01: sửa dàn trang (số mũ bị viền cắt, "max" rơi dòng, "k ≥ 4,1" lẻ loi, hai thang) | **Chưa làm** | Số mũ 10 của 1,6·10¹⁰ và của 6·10¹⁰ vẫn đè lên viền đứt. "B_max" vẫn có "max" thụt xuống. "k ≥ 4,1" vẫn đứng riêng ở mép phải, không có "⇒ k = 5" đi cùng. Hai thang không có chú thích. |
| s06-02: δ là "tổng điểm ở nút cụt"; ô Giả thiết và Vì sao của dòng 4; dòng số liệu bốn trang | **Chưa làm** | Bảng giữ nguyên. |
| s06-03: ghi rõ 64% | **Đã làm** | "C: 95/148 ≈ 64%". |
| s06-03: mũi tên phép sửa giữa các hàng, lượt bấm theo hàng, số cho ô ✗, hình nhỏ đồ thị hỏng | **Chưa làm** | Khoảng 30% cuối trang vẫn trống. |
| s06-04: định nghĩa V_a, M_ab | **Đã làm** | Có "M_ab: cạnh V_b → V_a" ở dòng Mô hình. Chữ "đoạn" cho V_a chưa có, nhưng mạch 5 đã dạy nên chấp nhận được. |
| s06-04: giải thích hai vế của q ≤ min(kn, n+m) | **Làm phần lớn** | "kn: mỗi trang tới k khối; n + m: mỗi cạnh một cặp". Lời diễn đạt của kn gây hiểu nhầm; n + m thiếu cặp khởi tạo. |
| s06-04: câu "mỗi trang một cặp" cho hàng khối | **Đã làm, tốt** | Ô H ghi "12n: mỗi trang một cặp", đồng thời bỏ được chỗ gộp "chỉ k tác vụ" vào ô H. |
| s06-04: cột I, cột "Số tác vụ", cột "Sửa gì so với dòng trên"; sửa Kết luận | **Chưa làm** | Kết luận vẫn nhắc I mà bảng không có cột I. Kết luận vẫn không nói lý do chọn hàng khối. Thông tin "chỉ k tác vụ" (cái giá phải trả) nay biến mất khỏi bảng. |
| s06-04: giữ chú 16n | **Thụt lùi** | Không còn thấy dòng chú này trên trang hiện tại. |
| s06-05: giải thích 129 | **Đã làm** | "Δ₀ ≤ 2β, mỗi vòng nhân β, nên dừng không quá vòng 129", có thế số τ. |
| s06-05: sửa chỗ gán bất biến, ô "chạy cố định 118", trộn đơn vị, thêm cột Điển hình, "cách giữ", dòng k² khối, ngắt dòng | **Chưa làm** | Mọi lỗi cũ còn nguyên (xem nhận xét từng trang). |
| s06-06: câu hỏi không chép được đáp án; một dòng tính cho mỗi đáp án; câu về H | **Chưa làm** | |
| s06-07: giãn khoảng trên dòng "Bài 04" | **Chưa làm** | Dòng vẫn sát chân trang. |

**Tóm lại:** vòng này xử lý đúng ba nhóm mà nhận xét trước xếp ưu tiên cao về *nội dung*:
- vạch 23 và nhãn "× 5" ở s06-01;
- M_ab, q và "mỗi trang một cặp" ở s06-04;
- lý do của số 129 ở s06-05.

Nhờ vậy, phần lớn chỗ "không rút ra được từ trang chiếu" của lần trước đã hết. Các đề xuất về *trực quan* thì gần như chưa làm: lượt bấm, đích của vạch dịch chuyển, dàn trang ô "tính", mũi tên cải tiến. Khung đánh giá ở s06-05 cũng chưa sửa. Ngoài ra có một chỗ thụt lùi nhỏ: dòng chú 16n không còn.

---

## Nhận xét từng trang (bản hiện tại)

**lec03-s06-00.** Ổn.

**lec03-s06-01.** Trang mang nhiều giá trị trực quan nhất của mạch nhưng vẫn là trang yếu nhất.
- *Không có lượt bấm.* Câu hỏi và cả ba câu trả lời hiện cùng lúc, nên sinh viên không có lúc nào để tự nhớ lại câu trả lời.
- *Ô "chấm":*
  - vạch tím không có đích;
  - nhãn "1 − β: tới trang đều" nằm cách xa các vạch;
  - không có dòng kiểm tổng 84/84.
- *Ô "số vòng":*
  - Hình chỉ có một điểm (118), nhưng chữ có thêm ba số (129, 23, 21).
  - Số 23 là kiến thức mới xuất hiện trong phần tổng kết, sinh viên không kiểm được. Số 21 thì đã dạy (s03-12).
  - Đường thẳng kéo quá vạch ε tới tận trục t, trong khi trục dọc là thang log. Vẽ như vậy gợi ý sai số "về 0" tại t ≈ 135.
- *Ô "tính":*
  - Hai nhóm thanh dùng hai thang khác nhau mà không ghi chú.
  - Số mũ bị viền đứt cắt ở 1,6·10¹⁰ và 6·10¹⁰.
  - Nhãn B_max đặt dưới thanh, không gắn vào vạch đứt dọc.
  - Thiếu B_buf = 10⁸.
  - "k ≥ 4,1" tách khỏi bất đẳng thức và không có "⇒ k = 5".

**lec03-s06-02.**
- Bảng gọn, ký hiệu đủ.
- Ô Giả thiết của dòng 4 ghi "δ". δ là một đại lượng phải tính trước Map, không phải giả thiết.
- Ô "Vì sao" ghi "mỗi cạnh một cặp", thiếu điều kiện "Combine chỉ cộng".
- Bảng toàn ký hiệu, không có số bốn trang nào để neo vào.

**lec03-s06-03.**
- Lưới tốt: đọc ngang thấy mỗi thuật toán hỏng ở đâu, đọc dọc thấy mỗi đồ thị được cứu ở bước nào.
- Thiếu nhãn phép sửa giữa các hàng ("+ δ/n", "× β, + (1−β)/n").
- Thiếu lượt bấm theo hàng.
- Các ô ✗ không có số.
- Phần trống cuối trang có thể dùng cho ba hình nhỏ đồ thị hỏng.

**lec03-s06-04.**
- Bảng sạch hơn, ký hiệu đủ hơn.
- Dòng MapReduce ghi "Một tác vụ giữ: cả r", trong khi bộ nhớ 16n + B_buf là r cộng mảng tổng. Nên ghi "cả r và mảng tổng".
- Kết luận nói về đánh đổi theo k, không nói lý do bước từ k² khối sang hàng khối, mà đây mới là bước cải tiến chính của mạch 5.
- Thiếu cột I và cột số tác vụ.

**lec03-s06-05.** Gần như giữ nguyên, chỉ thêm dòng giải thích 129.
- *Gán bất biến sai chỗ:* "r′ᵢ: tổng trên cạnh đã xét" là bất biến của MỘT-VÒNG (lec03-s02-08), không phải của LẶP-LŨY-THỪA.
- *Ô xấu nhất của PAGERANK* ghi "chạy cố định 118". Đó là một chế độ chạy, không phải trường hợp xấu nhất.
- *Dòng hàng khối trộn đơn vị:* cột Tốt nhất ghi byte (H = 12n), cột Xấu nhất ghi thời gian Map. H của hàng khối luôn bằng 12n.
- *Thiếu:*
  - trường hợp trung bình hoặc điển hình, dù mạch 2 đã có ("bốn trang: 9 vòng", lec03-s02-09);
  - cách giữ bất biến;
  - dòng k² khối;
  - dòng bù nút cụt.
- *Ngắt dòng xấu:* "1 / vòng", "≤ / 129", "∪ / V_b", "HÀNG- / KHỐI".
- *Tên không thống nhất:* trang này dùng tên hàm in hoa (MỘT-VÒNG-THEO-HÀNG-KHỐI), còn s06-03 và s06-04 dùng tên thường ("hàng khối").

**lec03-s06-06.**
- Câu 1 hỏi lại đúng ô "C → 1" ở s06-03; câu 3 hỏi lại đúng "k ≥ 4,1, k = 5" ở s06-01. Sinh viên chép được đáp án từ chính mạch này.
- Đáp án chỉ có một con số, không kèm dòng tính.
- Không có câu nào về H, trong khi H là chủ đề của cả mạch 5.

**lec03-s06-07.** Ổn. Dòng "Bài 04" vẫn sát dòng chân trang. Các công cụ (NetworkX, Neo4j, GraphX) chỉ xuất hiện trong danh mục tài liệu, không nêu lại ứng dụng, nên đúng quy định ứng dụng chỉ ở mạch 1.

---

## Đối chiếu trình tự (NT-DSFA-14)

Mạch tổng kết không giới thiệu thuật toán mới, nên tôi đối chiếu vai trò ôn lại của từng trang với khung.

**Khớp:**
- bài toán và ví dụ (s06-01) → tính chất có lý do (s06-02) → các thuật toán và cải tiến (s06-03, s06-04) → đánh giá (s06-05) → bài tập (s06-06, s06-07);
- không nêu lại ứng dụng;
- không có đoạn mã trên trang.

**Lệch:**
1. **Hình và số liệu không hiện dần theo lượt bấm** (s06-01, s06-03; cả mạch chỉ s06-06 có lượt bấm).
2. **Bước "cải tiến" không tường minh.** Chuỗi lặp → bù → dịch chuyển (s06-03) và MapReduce → k² khối → hàng khối (s06-04) chỉ hiện ra qua thứ tự các hàng. Không chỗ nào ghi "bước sau sửa lỗi gì của bước trước". Kết luận ở s06-04 bỏ qua bước hàng khối.
3. **Thiếu bước "cài đặt".** Không trang nào nhắc lại các lưu ý đã dạy:
   - hai mảng r, r′ (lec03-s02-07);
   - Combine chỉ cộng, β·z + c chỉ ở Reduce;
   - bậc toàn cục;
   - giữ bản ghi nút cụt (lec03-s04-07).

   Chỉ có mảnh "cặp (i, 0), bậc toàn cục" lẫn trong cột Giả thiết ở s06-02.
4. **Đánh giá chưa đủ** (s06-05): thiếu cách giữ bất biến, thiếu trường hợp trung bình, thiếu dòng k² khối và bù nút cụt, gán bất biến sai chỗ, trộn đơn vị.
5. **Chi phí rải ra ba trang:** phép toán ở s06-03, bộ nhớ và H ở s06-04, số vòng ở s06-05. Riêng I thì chỉ có trong một câu kết luận.
6. **Tên thuật toán không thống nhất** giữa s06-03, s06-04 (tên thường) và s06-05 (tên hàm in hoa).

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng gồm: mạch 1 có 13 trang, mạch 2 có 13, mạch 3 có 14, mạch 4 có 12, mạch 5 có 12, mạch 6 có 8. **Tổng 72 trang, đúng trần.** Mọi đề xuất dưới đây giữ nguyên 8 trang: chỉ sửa trong trang, thêm lượt bấm, và dùng chỗ trống sẵn có ở s06-03 (khoảng 30%), s06-04 (khoảng 20%) và s06-06 (khoảng 25%).

---

## Đề xuất cụ thể (theo thứ tự ưu tiên)

**1. lec03-s06-01: chia lượt bấm và sửa hình (không thêm trang).**
- *Lượt bấm:*
  - lượt 0: hai câu hỏi;
  - lượt 1: ô "chấm";
  - lượt 2: ô "số vòng";
  - lượt 3: lưới và nhóm thanh bộ nhớ;
  - lượt 4: nhóm thanh H và dòng "× 118 vòng".

  Như vậy sinh viên có một nhịp để tự trả lời trước khi thấy đáp án.
- *Ô "chấm":*
  - Dưới đồ thị đặt một ô bo tròn màu tím, ghi "chọn đều". Bốn vạch tím đứt đổ vào ô này, kèm nhãn "1 − β = 1/5".
  - Từ ô vẽ bốn mũi tên tím mảnh quay về A, B, C, D, nhãn "+1/20 mỗi trang". Mũi tên quay về sẽ phân biệt cách vẽ này với "điểm rò ra ngoài" ở lec03-s03-01.
  - Dưới các cột ghi "27 + 3·19 = 84 ✓".
- *Ô "số vòng":*
  - Thêm chấm rỗng ở t = 129 trên đường nằm ngang ε, nhãn "dừng theo τ: chậm nhất 129". Chấm đặc ở 118 giữ nhãn "cận chạm ε".
  - Thay "bốn trang: 23 (β = 4/5: 21)" bằng "bốn trang, β = 4/5: 21 (s03-12)", tức giữ số đã dạy. Nếu muốn giữ 23 thì chuyển sang cột Điển hình ở s06-05, kèm "Δ nhân 0,425 mỗi vòng".
  - Cắt đường thẳng ngay sau vạch ε.
- *Ô "tính":*
  - Đặt tiêu đề riêng cho hai nhóm thanh: "Bộ nhớ một tác vụ (byte)" và "H một vòng (byte)". Hoặc vẽ cả hai nhóm trên một thang chung.
  - Gắn nhãn "B_max = 4·10⁹" lên đầu vạch đứt dọc.
  - Viết liền một dòng: "16n/k + 10⁸ ≤ 4·10⁹ ⇒ k ≥ 4,1 ⇒ k = 5".
  - Nới khung viền đứt để số mũ không bị cắt.
  - Trên lưới thêm mũi tên nhỏ "nguồn →" ở cạnh trên và "đích ↓" ở cạnh trái.

**2. lec03-s06-04: làm rõ cải tiến và trả lại 16n (không thêm trang, dùng 20% trống).**
- Cột "Một tác vụ giữ":
  - MapReduce: "cả r, cả mảng tổng (16n)";
  - k² khối: "M_ab, r_b, tổng z_a";
  - hàng khối: "M_a1…M_ak, lần lượt r_b, tổng z_a".
- Thêm cột **"Sửa gì so với dòng trên"**:
  - MapReduce: "—";
  - k² khối: "chia cả r lẫn tổng thành k đoạn";
  - hàng khối: "một tác vụ cộng xong cả hàng".
- Thêm cột **"Tác vụ"** (P_Map / k² / k) và cột **"I"** (S_adj + 8nP_Map / S_blocks + 8kn / S_blocks + 8kn). Khi đó câu Kết luận về I có chỗ dựa.
- Sửa dòng ký hiệu: "kn: khóa i nhận cặp từ ≤ k khối cùng hàng; n + m: mỗi cạnh một cặp và mỗi trang một cặp (i, 0)".
- Kết luận: "chia k đoạn để vừa B_max; gom cả hàng khối để H = 12n, đổi lại chỉ k tác vụ; tăng k thì I tăng vì đọc r k lần."
- Dòng lưu ý cài đặt: "Lưu ý: bậc toàn đồ thị; Combine chỉ cộng; β·z + c ở Reduce (hàng khối: cuối Map); giữ bản ghi nút cụt cho δ."

**3. lec03-s06-05: sửa khung đánh giá (giữ một trang).**
- Bỏ gạch đầu dòng "2β¹¹⁸ ≤ ε", vì s06-01 và s06-02 đã có. Giữ dòng giải thích 129.
- Viết lại bảng, đơn vị ghi ngay trong ô. Cỡ chữ cột Thuật toán nhỏ lại để hết ngắt dòng.

  | Thuật toán | Bất biến · cách giữ | Tốt nhất | Xấu nhất | Điển hình |
  |---|---|---|---|---|
  | MỘT-VÒNG (trong LẶP-LŨY-THỪA) | r′ᵢ = tổng trên cạnh đã xét · chỉ ghi r′ | 1 vòng (M₀u = u) | K vòng (đường ba trang) | bốn trang: 9 vòng |
  | PAGERANK | sai số ≤ 2βᵗ · mỗi vòng nhân ≤ β | 1 vòng (mọi trang cụt) | ≤ 129 vòng (theo τ) | bốn trang, β = 4/5: 21; web cỡ 50 |
  | MỘT-VÒNG-MAPREDUCE | tổng khóa i = (M₀r)ᵢ · Combine chỉ cộng | H = 12n | H = 12(n + m) | bốn trang: 96 B |
  | MỘT-VÒNG-THEO-KHỐI | mỗi cạnh ở đúng một khối · bậc toàn cục | H = 12n | H = 12·min(kn, n + m) | bốn trang: 96 B |
  | MỘT-VÒNG-THEO-HÀNG-KHỐI | zᵢ đủ phần từ V₁…V_b · đọc M_ab thêm đúng phần từ V_b | H = 12n; Map: các hàng đều cạnh | H = 12n; Map: hàng khối nặng nhất | bốn trang: 48 B |

**4. lec03-s06-03: nối các hàng bằng phép sửa (dùng 30% trống).**
- Lề trái, giữa các hàng, đặt mũi tên dọc kèm nhãn: "+ δ/n mỗi trang" (từ lặp sang bù), rồi "× β, + (1−β)/n" (từ bù sang PageRank).
- Mỗi tiêu đề cột kèm hình thu nhỏ đồ thị hỏng, lấy từ lec03-s02-10.
- Ô ✗ kèm số:
  - "tổng 3/4 sau 1 vòng";
  - "C: 205/288 sau 3 vòng";
  - "B: 1/3 ↔ 2/3".
- Mỗi lượt bấm hiện một hàng.
- Ghi tên hàm cạnh tên thường: "bù nút cụt (MỘT-VÒNG-BÙ)", "PageRank (MỘT-VÒNG-DỊCH-CHUYỂN)".

**5. lec03-s06-02: neo bằng ví dụ.**
- Dưới mỗi công thức thêm một dòng chữ xám nhỏ, lấy số bốn trang với β = 4/5:
  - "3/8 + 3·5/24 = 1";
  - "r\* = (27, 19, 19, 19)/84";
  - "ε = 10⁻⁸: τ = 2,5·10⁻⁹, dừng vòng 21";
  - "F(u)_A = 4/5·3/8 + 1/20 = 7/20".
- Dòng 4:
  - Giả thiết: "δ tính trước Map; cặp (i, 0); bậc toàn cục; Combine chỉ cộng";
  - Vì sao: "mỗi cạnh j → i đúng một cặp rⱼ/dⱼ".
- Ký hiệu: "δ: tổng điểm ở nút cụt".

**6. lec03-s06-06: câu hỏi phải bắt sinh viên dùng lại kết quả.**
- Câu 1: "Bẫy C: chỉ bù nút cụt có cứu được không? Vì sao?"
  - Đáp án: "Không: C không cụt nên δ = 0; cần dịch chuyển."
- Câu 3 đổi số thành B_max = 2·10⁹.
  - Đáp án: "16·10⁹/k + 10⁸ ≤ 2·10⁹ ⇒ k ≥ 8,4 ⇒ k = 9".
- Thêm câu 4: "Với k = 9, H của k² khối và của hàng khối?"
  - Đáp án: "≤ 12·min(9·10⁹, 1,1·10¹⁰) ≈ 1,1·10¹¹ và 1,2·10¹⁰."
- Mỗi đáp án hiện kèm một dòng tính. Ví dụ câu 2: "2·0,9ᵗ ≤ 10⁻⁶ ⇒ t ≥ 137,7 ⇒ 138."

**7. lec03-s06-07.** Giãn khoảng phía trên dòng "Bài 04", hoặc thu nhỏ bảng bài tập một bậc chữ.

---

## Chấm điểm

Mục Kể lại như sinh viên đã đầy đủ hơn lần trước rõ rệt. M_ab, hai vế của min, "mỗi trang một cặp" và lý do của 129 đều đã đọc được từ trang. Nhưng vẫn còn những chỗ không rút ra được từ trang chiếu:
- đích của vạch dịch chuyển, nguồn gốc số 23, B_buf và hai thang (s06-01);
- nghĩa của 16n và vai trò Combine/Reduce (s06-02, s06-04).

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được từ 9. Ý 3 còn công thức 16n/k + B_buf chưa kể lại được, nên "Liên kết ví dụ–toán" cũng dưới 9. "Trực quan hóa" vẫn bị kéo xuống vì s06-01 không có lượt bấm và còn lỗi dàn trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
