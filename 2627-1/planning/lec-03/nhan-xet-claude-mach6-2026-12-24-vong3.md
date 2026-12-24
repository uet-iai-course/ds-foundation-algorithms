# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad`; 8 trang (lec03-s06-00, lec03-s06-01, lec03-s06-02, lec03-s06-03, lec03-s06-04, lec03-s06-05, lec03-s06-06, lec03-s06-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét mạch 6 "Tổng kết" (lec03-s06-00 … lec03-s06-07), bản sau chỉnh sửa lần này

## Kể lại như sinh viên

*Mục này chỉ dựa vào ảnh và chữ trên 8 trang của mạch 6. Tôi giả định sinh viên đã học mạch 1–5, nhưng chỗ nào chính trang của mạch này không cho đủ để kể lại thì tôi ghi rõ.*

### 1. Ý đồ của phần này

Bài có hai câu hỏi, nêu ở lec03-s06-01. Thứ nhất, chỉ dựa vào liên kết thì chấm điểm một tỷ trang thế nào. Thứ hai, tính các điểm đó thế nào khi một máy không chứa nổi đồ thị. Hình ở cùng trang trả lời luôn bằng ba ý:
- Điểm PageRank là duy nhất khi có dịch chuyển.
- Muốn sai số dưới 10⁻⁸ thì cần 118 vòng.
- Mỗi vòng tính theo hàng khối với k = 5: mỗi tác vụ cần 3,3·10⁹ byte, dưới B_max, và lượng byte gửi vào Reduce (H) chỉ bằng 1/5 so với cách k² khối.

Sau đó phần này đi qua các bảng: kết quả toán (s06-02), các thuật toán chấm điểm trên ba đồ thị hỏng (s06-03), ba cách tính một vòng (s06-04), tính đúng và chi phí (s06-05), rồi câu hỏi tự kiểm tra và tài liệu.

Ý đồ giờ kể lại được gần đủ. Hai số 118 và 129 đã được nối với nhau: s06-01 ghi "theo τ: ≤ 129", s06-05 giải thích "dừng chậm nhất ở vòng 129". Số 23 đã có chú "(β = 4/5: 21)". Còn ba chỗ hổng:
- Trục t ở ô "số vòng" có vạch **23**, nhưng không đường nào cắt ε tại đó. Đường duy nhất trên hình là cận 2·0,85ᵗ, cắt ε ở 118. Sinh viên không biết vạch 23 đánh dấu cái gì: **không rút ra được từ trang chiếu (lec03-s06-01)**.
- Bốn vạch tím nét đứt ra từ bốn trang không dẫn tới đâu. Ở lec03-s03-01, kiểu nét này nghĩa là "điểm rò ra ngoài". Ở đây nó lại mang nghĩa "dịch chuyển tới trang chọn đều", nhưng trang không vẽ đích: **không rút ra được từ trang chiếu (lec03-s06-01)**.
- Nhãn "3,3·10⁹ × 5" đọc được thành "bộ nhớ là 3,3·10⁹ nhân 5", tức 1,65·10¹⁰, vượt B_max. Sinh viên có thể kết luận ngược với ý của hình (lec03-s06-01).

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Chạy thế nào, kể bằng lời | Vì sao giải được, khác cách trước ở đâu | Chỗ không kể lại được |
|---|---|---|---|---|
| Phép lặp lũy thừa (s06-03, s06-05) | Mỗi trang chia đều điểm của mình cho các trang nó trỏ tới, rồi lặp lại. | Mỗi vòng có ba việc, đọc được từ dòng chú ở s06-03: đặt mảng mới về 0; với mỗi cạnh, cộng phần nguồn gửi vào đích (zᵢ ở s06-02, "÷3" cạnh A ở s06-01); đo độ thay đổi Δ. Dừng khi Δ ≤ τ hoặc hết K vòng. Xuất phát từ u, suy ra được từ ô "M₀u = u: 1 vòng". | Đây là cách gốc. Lưới ở s06-03 cho thấy nó hỏng trên cả ba đồ thị: C cụt thì tổng điểm về 0, bẫy C thì C hút hết điểm, đồ thị đường thì điểm dao động. | Kể lại được. Chỉ thiếu con số minh họa cho các ô ✗ ("tổng → 0": còn bao nhiêu sau mấy vòng). |
| Bù nút cụt (s06-02, s06-03) | Điểm đang nằm ở nút cụt được chia đều cho mọi trang. | Mỗi vòng cộng thêm hai việc: tính δ (điểm ở nút cụt) và chia δ đều cho mọi trang. Dòng "M̄: M₀ có cột cụt thay bằng u" và "4n + m thêm δ và phần chung" cho thấy điều này. | Tổng điểm không còn rò: C cụt hội tụ về (3, 4, 4, 4)/15. Bẫy và đường vẫn hỏng. | Kể lại được. Lần trước thiếu δ, nay đã có. |
| PageRank (s06-01 → s06-03) | Mỗi trang giữ phần β của điểm nhận theo liên kết, phần 1 − β được chia đều cho mọi trang. | Mỗi vòng: tính δ, cộng theo cạnh được zᵢ, tính phần chung c, rồi đặt điểm mới = β·zᵢ + c. Dừng theo Δ ≤ τ. | F co với hệ số β nên có đúng một điểm cố định, và sai số giảm ít nhất β lần mỗi vòng. Cả ba ô đều ✓. | "C giữ 64%" không nói 64% là của cái gì; phải tự hiểu là phần của tổng điểm, tức 95/148. Vạch dịch chuyển trên hình không có đích (đã nêu ở mục 1). |
| Một vòng MapReduce (s06-02, s06-04, s06-05) | Mỗi cạnh phát một cặp (đích, phần điểm); cộng theo khóa rồi hoàn tất β·z + c. | Mỗi trang phát thêm một cặp (i, 0). Mỗi tác vụ giữ cả r. Tổng theo khóa i bằng (M₀r)ᵢ. | Kết quả đúng là F(r), nhưng bộ nhớ 16n + B_buf vượt B_max. | Ai cộng (Combine) và ai tính β·z + c (Reduce) thì mạch này không nói: **không rút ra được từ trang chiếu (lec03-s06-02, lec03-s06-04)**. |
| k² khối (s06-01, s06-04) | Chia trang thành k đoạn; mỗi tác vụ giữ một khối và một đoạn r. | Lưới 5×5 tô một ô, tức một tác vụ, tổng cộng 25 tác vụ. Mỗi tác vụ giữ M_ab và r_b. | Bộ nhớ chia cho k nên 3,3·10⁹ < B_max. Đổi lại, H có thể lên tới 6·10¹⁰. | M_ab và V_a không được định nghĩa. Hàng của lưới là đích hay nguồn thì hình không ghi. Vì sao q ≤ kn cũng không có. **Không rút ra được từ trang chiếu (lec03-s06-01, lec03-s06-04)**. |
| Hàng khối (s06-01, s06-04, s06-05) | Một tác vụ cộng xong cả một hàng khối. | Tác vụ đọc lần lượt M_a1 … M_ak, mỗi lần thay r_b. Bất biến: "zᵢ đủ phần từ V₁ ∪ ⋯ ∪ V_b". | H = 12n, chỉ bằng 1/5 so với k² khối (thanh xanh ở s06-01). Đổi lại chỉ có k tác vụ. | Câu then chốt "hết hàng thì zᵢ đã đủ, Map tự hoàn tất, mỗi trang chỉ một cặp" không có trên trang, nên không giải thích được vì sao H = 12n: **không rút ra được từ trang chiếu (lec03-s06-04)**. |

### 3. Công thức chính

- **Σᵢ(M₀r)ᵢ = Σⱼrⱼ** (s06-02): tổng điểm sau một vòng giữ nguyên khi mọi trang có liên kết ra, vì mỗi cột của M₀ có tổng 1. Kể lại được.
- **F(r) = βM̄r + (1−β)u** (s06-02): phần β đi theo liên kết (đã bù nút cụt), phần 1−β chia đều cho mọi trang. Kể lại được.
- **‖rᵗ − r\*‖₁ ≤ 2βᵗ** (s06-01, s06-02, s06-05): số 2 là khoảng cách xa nhất lúc xuất phát (nhãn "≤ 2: xa nhất"), mỗi vòng khoảng cách co lại β lần. Kể lại được.
- **‖r^{t+1} − r\*‖₁ ≤ β/(1−β)·Δₜ** và **τ ≤ (1−β)ε/β** (s06-02): Δₜ đo được nên dùng nó để chặn sai số mà ta không biết; đặt vế phải ≤ ε thì ra τ. Giờ đã kể lại được vì Δₜ có định nghĩa.
- **F(r)ᵢ = βzᵢ + c, c = ((1−β) + βδ)/n** (s06-02): zᵢ là phần trang i nhận theo liên kết. c là phần chung mọi trang cùng nhận, gồm điểm dịch chuyển và phần bù từ nút cụt. Kể lại được.
- **2n + m, 4n + m** (s06-03): từng số hạng đếm việc gì thì đã có dòng chú. Kể lại được.
- **16n/k + B_buf ≤ B_max ⇒ k ≥ 4,1** (s06-01): chú "16n: r và mảng tổng" ở s06-04 giải thích được số 16n. Kể lại được, nhưng sinh viên phải ghép từ hai trang.
- **H = 12q, q ≤ min(kn, n+m)** (s06-04): 12 là số byte một cặp, q là số khóa phân biệt. Hai vế trong min thì **không rút ra được từ trang chiếu (lec03-s06-04)**: kn là mỗi trang nhận tối đa k cặp, n + m là mỗi cạnh một cặp cộng mỗi trang một cặp khởi tạo.
- **Δₜ ≤ 2β^{t+1} ⇒ ≤ 129 vòng** (s06-05): số 2β^{t+1} lấy từ đâu thì mạch 3 chưa từng nêu. Cần thêm Δ₀ ≤ 2β, rồi mỗi vòng nhân thêm β; τ cũng chưa được thế số. **Không rút ra được từ trang chiếu (lec03-s06-05)**.
- **× 118 vòng: 1,4·10¹²** (s06-01): 1,2·10¹⁰ × 118. Kể lại được.

**Cần sửa trước hết:**
1. s06-01: giải nghĩa hoặc bỏ vạch 23; vẽ đích "chọn đều" cho các vạch dịch chuyển; sửa nhãn "× 5".
2. s06-04: định nghĩa V_a, M_ab; giải thích hai vế của q ≤ min(kn, n+m); thêm câu "mỗi trang một cặp" cho hàng khối.
3. s06-05: giải thích Δₜ ≤ 2β^{t+1} (Δ₀ ≤ 2β, mỗi vòng ×β) và thế số τ.

---

## Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| s06-01: chia lượt bấm 0–4 | **Chưa làm** | `mach.md` vẫn không có ⟨bấm⟩ nào ở s06-01. Ba ô hiện cùng lúc. |
| s06-01: đích "chọn đều" cho vạch dịch chuyển | **Chưa làm** | Vẫn là bốn vạch tím cụt. |
| s06-01: dòng "r = F(r): 27 + 3·19 = 84" | **Chưa làm** | |
| s06-01: ghi β cho số 23 | **Làm một phần** | Đã thêm "(β = 4/5: 21)", nên không còn mâu thuẫn với lec03-s03-12. Số 23 ứng với β = 0,85 thì chỉ suy ra được từ nhãn "β = 0,85" ở góc hình. Vạch 23 trên trục vẫn không có đường nào đi qua. |
| s06-01: thêm dòng về 129 dưới số 118 | **Đã làm** | Có "theo τ: ≤ 129" trong ô. Số 129 chưa được đánh dấu trên trục. |
| s06-01: tách hai nhóm thanh, ghi "thang khác nhau"; đặt "k ≥ 4,1 ⇒ k = 5" ngay sau bất đẳng thức; sửa số mũ bị cắt và chỉ số "max" rơi dòng | **Chưa làm** | Mọi lỗi dàn trang đã nêu vẫn còn: số mũ 10 của 1,6·10¹⁰ bị viền đứt cắt; số mũ của 6·10¹⁰ đè lên viền; "max" rơi xuống dòng dưới và chạm "16n/k"; "k ≥ 4,1" vẫn đứng lẻ ở mép phải. |
| s06-01: chú thích 16n | **Đã làm, ở trang khác** | Chú nằm ở s06-04 ("16n: r và mảng tổng"). Như vậy chấp nhận được. |
| s06-02: thêm δ, Δₜ vào dòng Ký hiệu | **Đã làm, tốt** | Nên ghi "tổng điểm ở nút cụt" thay cho "điểm ở nút cụt". |
| s06-02: cột ví dụ bốn trang | **Chưa làm** | Bảng vẫn chỉ có ký hiệu. |
| s06-02: dòng 4 ghi "mỗi cạnh j → i một cặp; Combine chỉ cộng"; dòng 1 chú M̄ và F giữ tổng 1 | **Chưa làm** | Cột Giả thiết vẫn ghi "δ", mà δ không phải giả thiết. |
| s06-03: lưới tình trạng 3×3 (thuật toán × đồ thị hỏng) | **Đã làm, tốt** | Đây là thay đổi đáng giá nhất của vòng này. Bỏ cột "Đầu vào", có ✓/✗ kèm số cho mọi ô ✓, có dòng phân rã 2n + m và 4n + m. Còn thiếu ba thứ: mũi tên ghi phép sửa giữa các hàng, lượt bấm theo hàng, và giải nghĩa 64%. |
| s06-04: bỏ "Đầu vào", thêm cột "Một tác vụ giữ"; tách Bộ nhớ và H | **Đã làm, tốt** | Hai lỗi ngắt dòng đã hết. |
| s06-04: định nghĩa q, V_a, M_ab | **Làm một phần** | Mới có q. |
| s06-04: thêm cột I, cột ví dụ, chuỗi mũi tên cải tiến | **Chưa làm** | Kết luận vẫn nhắc I nhưng bảng không có cột I. |
| s06-05: cột "Điển hình", "cách giữ" bất biến, dòng k² khối | **Chưa làm** | |
| s06-05: giải thích 129 | **Làm một phần** | Có câu "Δₜ không quá 2β^{t+1}", nhưng không nói vì sao. |
| s06-05: sửa chỗ gán bất biến r′ᵢ cho LẶP-LŨY-THỪA; sửa chỗ trộn đơn vị | **Chưa làm** | |
| s06-06: câu 2 ghi rõ "cận 2βᵗ" | **Đã làm** | |
| s06-06: thêm một dòng tính cho mỗi đáp án; thêm câu về H | **Chưa làm** | |
| s06-07: giãn khoảng trống trên dòng "Bài 04" | **Chưa làm** | Dòng này vẫn sát chân trang. |

**Tóm lại:** tôi tách đề xuất lần trước thành khoảng 20 mục. Khoảng 7 mục đã làm hoặc làm được phần lớn; s06-03 và s06-04 là hai chỗ làm tốt. Trang hình duy nhất là **s06-01 gần như chưa được chạm tới**, và đây là chỗ mang nhiều điểm trực quan nhất. s06-05 cũng chỉ được thêm một dòng.

---

## Nhận xét từng trang (bản hiện tại)

**lec03-s06-00.** Ổn. Có thể giữ nguyên.

**lec03-s06-01.** Nội dung đủ, nhưng hình vẫn quá tải và còn bốn lỗi đọc:
- *Ô "số vòng" có bốn con số* (118, 129, 23, 21) trong một hình nhỏ. Chỉ 118 có đường cắt minh họa. Số 129 chỉ là chữ, còn vạch 23 trên trục là một vạch không có nghĩa trực quan.
- *Ô "chấm":* vạch dịch chuyển không có đích (đã nêu ở trên).
- *Ô "tính":*
  - Ngoài các lỗi dàn trang ở bảng trên, "× 5" bị hiểu nhầm (mục 1).
  - Hai nhóm thanh dùng hai thang khác nhau. Thanh bộ nhớ 3,3·10⁹ và thanh H 1,2·10¹⁰ dài gần bằng nhau, dù số sau gấp 3,6 lần số trước.
  - Lưới 5×5 không ghi đâu là nguồn, đâu là đích, nên "một hàng = các khối có cùng đích" không thấy được.
- *Không có lượt bấm.*

**lec03-s06-02.**
- Đã đủ ký hiệu.
- Ô Giả thiết của dòng 4 ghi "δ". Nên ghi "δ tính trước Map".
- Ô "Vì sao" của dòng 4 ("mỗi cạnh một cặp") nói thiếu điều kiện Combine chỉ cộng.
- Không có số liệu bốn trang nào.

**lec03-s06-03.**
- Bảng tốt. Nay sinh viên đọc ngang được (mỗi thuật toán hỏng ở đâu) và đọc dọc được (mỗi đồ thị được cứu ở bước nào).
- "C giữ 64%" nên đổi thành "C = 95/148 ≈ 64%".
- Ô "tổng → 0" có thể kèm "3/4 sau 1 vòng".
- Khoảng 35% cuối trang còn trống. Có thể dùng chỗ này cho hình nhỏ ba đồ thị hỏng và mũi tên ghi phép sửa (đề xuất 3).

**lec03-s06-04.**
- Bảng đã sạch.
- Kết luận đang nói về đánh đổi theo k, không nói lý do chọn hàng khối thay cho k² khối, mà đó mới là bước cải tiến chính.
- Ô H của hàng khối ghi "12n, chỉ k tác vụ": gộp hai đại lượng khác nhau vào một ô.
- Còn thiếu cột I, định nghĩa M_ab và V_a, và ví dụ bốn trang hoặc tỷ trang.

**lec03-s06-05.** Gần như giữ nguyên bản cũ, nên các lỗi cũ vẫn còn:
- *Gán bất biến sai chỗ:* "r′ᵢ: tổng trên cạnh đã xét" là bất biến của MỘT-VÒNG (lec03-s02-08), không phải của LẶP-LŨY-THỪA.
- *Ô xấu nhất của PAGERANK trộn hai thứ:* "chạy cố định 118" là một cách chạy, không phải trường hợp xấu nhất.
- *Ô của hàng khối trộn đơn vị:* cột Tốt nhất ghi byte H, cột Xấu nhất ghi thời gian Map. Thực ra H của hàng khối luôn bằng 12n.
- *Ngắt dòng:* "≤ / 129", "1 / vòng", "∪ / V_b".
- *Thiếu:* cột trung bình hoặc điển hình, "cách giữ" bất biến, định nghĩa V_b.
- *Tên không thống nhất:* trang này dùng tên hàm in hoa, còn s06-03 và s06-04 dùng tên thường.

**lec03-s06-06.**
- Câu 1 hỏi lại đúng ô "C → 1" ở s06-03. Câu 3 hỏi lại đúng nhãn "k ≥ 4,1" ở s06-01. Sinh viên chép được đáp án từ chính mạch này, nên chưa thật sự tự kiểm tra.
- Đáp án vẫn chỉ có một con số, không kèm một dòng tính.

**lec03-s06-07.** Ổn. Dòng "Bài 04" sát chân trang.

---

## Đối chiếu trình tự (NT-DSFA-14)

Mạch tổng kết không giới thiệu thuật toán mới, nên tôi đối chiếu vai trò ôn lại của từng trang với khung:

1. **Khớp:**
   - bài toán và ví dụ (s06-01) → tính chất (s06-02) → thuật toán và cải tiến (s06-03, s06-04) → đánh giá (s06-05) → bài tập (s06-06, s06-07);
   - ứng dụng không nêu lại;
   - không có đoạn mã trên trang.
2. **Lệch: hình không hiện dần theo lượt bấm** (s06-01). Cả ba ô "câu trả lời" hiện ngay dưới câu hỏi.
3. **Lệch: thiếu bước "ý tưởng / cải tiến" tường minh.** Chuỗi lặp → bù → dịch chuyển (s06-03) và MapReduce → k² khối → hàng khối (s06-04) chỉ hiện ra qua thứ tự các hàng. Không trang nào ghi "bước sau sửa lỗi gì của bước trước". Kết luận ở s06-04 lại bỏ qua bước cải tiến chính.
4. **Lệch: thiếu bước "cài đặt".** Các điểm cần lưu ý chưa được nhắc lại ở đâu:
   - bậc toàn cục;
   - Combine chỉ cộng, β·z + c chỉ tính ở Reduce;
   - giữ bản ghi của nút cụt;
   - mảng r′ riêng cho mỗi vòng.

   Chỉ có mảnh "bậc toàn cục, cặp (i, 0)" nằm trong cột Giả thiết ở s06-02.
5. **Lệch: phần đánh giá chưa đủ** (s06-05): thiếu cách giữ bất biến, thiếu trường hợp trung bình hoặc điển hình, thiếu dòng k² khối, và hai cột trộn đơn vị.
6. **Lệch nhẹ: chi phí bị rải ra ba trang.** Số phép toán ở s06-03, bộ nhớ và H ở s06-04, số vòng ở s06-05.
7. **Lệch nhẹ: tên thuật toán không thống nhất** giữa các trang (thường và in hoa). Sinh viên không nối được dòng "hàng khối" với MỘT-VÒNG-THEO-HÀNG-KHỐI.

---

## Ngân sách trang (NT-DSFA-16)

Theo `cac-mach-khac.md`, phần giảng có: mạch 1 có 13 trang, mạch 2 có 13, mạch 3 có 14, mạch 4 có 12, mạch 5 có 12, mạch 6 có 8. **Tổng 72 trang, đúng trần.** Vì vậy mọi đề xuất dưới đây giữ nguyên 8 trang của mạch 6: chỉ sửa trong trang và tận dụng chỗ trống ở s06-03 và s06-04.

---

## Đề xuất cụ thể (theo thứ tự ưu tiên)

**1. lec03-s06-01: sửa hình và chia lượt bấm (không thêm trang).**
- *Lượt bấm:*
  - Lượt 0: hai câu hỏi.
  - Lượt 1: ô "chấm".
  - Lượt 2: ô "số vòng".
  - Lượt 3: lưới và thanh bộ nhớ.
  - Lượt 4: thanh H và dòng "× 118 vòng".
- *Ô "chấm":*
  - Dưới đồ thị đặt một ô bo tròn màu tím, ghi "chọn đều". Mỗi trang có một vạch tím nét đứt đổ vào ô này, nhãn chung "1 − β = 1/5".
  - Từ ô có bốn mũi tên tím mảnh quay lại A, B, C, D, nhãn "+1/20 mỗi trang".
  - Dưới các cột ghi "r = F(r): 27 + 3·19 = 84".
- *Ô "số vòng":*
  - Bỏ vạch 23 khỏi trục.
  - Thêm chấm rỗng ở t = 129, nhãn "phép thử τ: chậm nhất 129"; chấm đặc ở 118 ghi "cận chạm ε".
  - Chuyển "bốn trang: 23 (β = 4/5: 21)" sang cột Điển hình ở s06-05.

  Như vậy hình chỉ còn hai số, cả hai đều có điểm trên trục.
- *Ô "tính":*
  - Mỗi nhóm thanh có tiêu đề riêng: "Bộ nhớ một tác vụ (byte)" và "H một vòng (byte)", kèm chú nhỏ "hai thang khác nhau".
  - Đổi "3,3·10⁹ × 5" thành "3,3·10⁹ mỗi tác vụ".
  - Viết liền một dòng "16n/k + B_buf ≤ B_max ⇒ k ≥ 4,1 ⇒ k = 5".
  - Dời nhãn "B_max = 4·10⁹" lên đầu vạch đứt.
  - Nới khung viền đứt để số mũ không bị cắt.
  - Trên lưới thêm mũi tên nhỏ "nguồn →" ở cạnh trên và "đích ↓" ở cạnh trái, để thấy "một hàng = mọi khối cùng đích".

**2. lec03-s06-04: làm rõ bước cải tiến (không thêm trang, dùng 20% trống cuối trang).**
- Thêm cột đầu tiên **"Sửa gì so với dòng trên"**:
  - MapReduce: "—";
  - k² khối: "chia r và mảng tổng thành k đoạn";
  - hàng khối: "một tác vụ cộng xong cả hàng: mỗi trang một cặp".
- Tách "chỉ k tác vụ" ra cột **"Số tác vụ"**: P_Map / k² / k.
- Thêm cột **"I"**: S_adj + 8n·P_Map / S_blocks + 8kn / S_blocks + 8kn. Khi đó Kết luận về I có chỗ dựa.
- Ký hiệu chân trang: "V_a: đoạn a; M_ab: cạnh từ V_b tới V_a; q: số cặp sau Combine, cộng mọi tác vụ (mỗi trang ≤ k cặp, mỗi cạnh ≤ 1 cặp)".
- Kết luận sửa thành: "chia k đoạn để vừa B_max; gom cả hàng khối để H = 12n; tăng k thì I tăng vì đọc r k lần".
- Thêm một dòng lưu ý cài đặt: "bậc toàn cục; Combine chỉ cộng, β·z + c chỉ ở Reduce (hàng khối: cuối Map); giữ bản ghi nút cụt cho δ".

**3. lec03-s06-03: nối các hàng bằng phép sửa (không thêm trang, dùng 35% trống).**
- Ở lề trái, giữa các hàng, đặt mũi tên dọc kèm nhãn: "+ δ/n mỗi trang" (từ lặp sang bù), rồi "× β, + (1−β)/n" (từ bù sang PageRank).
- Mỗi tiêu đề cột kèm hình thu nhỏ của đồ thị hỏng tương ứng, dùng lại hình ở lec03-s02-10: C cụt, bẫy C có khuyên, đường ba trang.
- Bổ sung số cho các ô ✗ và ô 64%: "tổng 3/4 sau 1 vòng", "C: 205/288 sau 3 vòng", "B: 1/3 ↔ 2/3", "C = 95/148 ≈ 64%".
- Mỗi lượt bấm hiện một hàng.
- Thêm tên hàm cho từng thuật toán: "bù nút cụt (MỘT-VÒNG-BÙ)", "PageRank (MỘT-VÒNG-DỊCH-CHUYỂN)".

**4. lec03-s06-05: sửa khung đánh giá (giữ một trang).**
- Bỏ gạch đầu dòng "2β^118 ≤ ε" vì đã có ở s06-01 và s06-02, để lấy chỗ.
- Đổi tiêu đề cột thành "Bất biến · cách giữ | Tốt nhất | Xấu nhất | Điển hình". Ghi đơn vị ngay trong ô.

  | Thuật toán | Bất biến · cách giữ | Tốt nhất | Xấu nhất | Điển hình |
  |---|---|---|---|---|
  | MỘT-VÒNG (trong LẶP-LŨY-THỪA) | r′ᵢ = tổng cạnh đã xét · chỉ ghi r′ | 1 vòng (M₀u = u) | K vòng | bốn trang: 9 vòng |
  | PAGERANK | sai số ≤ 2βᵗ · mỗi vòng nhân ≤ β | 1 vòng (mọi trang cụt) | ≤ 129 vòng (theo τ) | bốn trang: 23 (β = 4/5: 21); web cỡ 50 |
  | MỘT-VÒNG-MAPREDUCE | tổng khóa i = (M₀r)ᵢ · Combine chỉ cộng | H = 12n | H = 12(n + m) | bốn trang, 2 tác vụ: 96 B |
  | MỘT-VÒNG-THEO-KHỐI | mỗi cạnh ở đúng một khối | H = 12n | H = 12·min(kn, n + m) | bốn trang: 96 B |
  | MỘT-VÒNG-THEO-HÀNG-KHỐI | zᵢ đủ phần từ V₁…V_b · đọc M_ab thêm đúng phần từ V_b | H luôn 12n; Map: các hàng đều cạnh | Map: hàng khối nặng nhất | bốn trang: 48 B |

- Thêm một dòng giải thích 129: "Δ₀ ≤ 2β, mỗi vòng nhân thêm ≤ β, nên Δₜ ≤ 2β^{t+1}. Cần Δₜ ≤ τ = 0,15·10⁻⁸/0,85 ⇒ chậm nhất 129 vòng."
- Thu nhỏ cỡ chữ cột Thuật toán để hết ngắt dòng.

**5. lec03-s06-02: nối với ví dụ.**
- Thêm dòng chữ xám nhỏ dưới mỗi công thức, ghi số liệu bốn trang với β = 4/5:
  - dòng 1: "3/8 + 3·5/24 = 1";
  - dòng 2: "r\* = (27, 19, 19, 19)/84";
  - dòng 3: "ε = 10⁻⁸: dừng vòng 21";
  - dòng 4: "F(u)_A = 4/5·3/8 + 1/20 = 7/20".
- Dòng 4 sửa hai ô:
  - Giả thiết: "δ tính trước Map, cặp (i, 0), bậc toàn cục, Combine chỉ cộng";
  - Vì sao: "mỗi cạnh j → i đúng một cặp rⱼ/dⱼ".
- Ký hiệu: "δ: tổng điểm ở nút cụt".

**6. lec03-s06-06: câu hỏi phải bắt sinh viên dùng lại kiến thức, không chỉ chép đáp án từ trang trước.**
- Câu 1 đổi thành: "Bẫy C: chỉ bù nút cụt có cứu được không? Vì sao?" Đáp án: "Không. C không cụt nên δ = 0; cần dịch chuyển."
- Câu 3 đổi số: B_max = 2·10⁹. Đáp án: "16·10⁹/k + 10⁸ ≤ 2·10⁹ ⇒ k ≥ 8,4 ⇒ k = 9".
- Thêm câu 4: "Với k = 9: H của k² khối và của hàng khối?" Đáp án: "≤ 12·min(9·10⁹, 1,1·10¹⁰) ≈ 1,1·10¹¹ và 1,2·10¹⁰".
- Mỗi đáp án hiện kèm một dòng tính. Ví dụ câu 2: "2·0,9ᵗ ≤ 10⁻⁶ ⇒ t ≥ 137,7".

**7. lec03-s06-07.** Giãn khoảng cách phía trên dòng "Bài 04".

---

## Chấm điểm

Mục Kể lại như sinh viên đã đầy đủ hơn lần trước: đã có δ, Δₜ, phép toán từng vòng và lưới tình trạng. Nhưng vẫn còn những chỗ không rút ra được từ trang: vạch 23 và đích của vạch dịch chuyển (s06-01); M_ab, V_a, q ≤ min(kn, n+m) và "mỗi trang một cặp" (s06-04); Δₜ ≤ 2β^{t+1} (s06-05). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được từ 9. Ý 3 còn hai công thức không kể lại được, nên "Liên kết ví dụ–toán" cũng dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
