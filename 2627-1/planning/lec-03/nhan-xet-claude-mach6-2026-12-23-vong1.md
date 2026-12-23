# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `9ecd293` cộng thay đổi chưa commit; 8 trang (lec03-s06-00, lec03-s06-01, lec03-s06-02, lec03-s06-03, lec03-s06-04, lec03-s06-05, lec03-s06-06, lec03-s06-07).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 6,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/6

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
# Mạch 6 "Tổng kết" (lec03-s06-00 … lec03-s06-07): góp ý trình bày

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 8 trang của mạch 6. Sinh viên đã học mạch 1–5, nhưng chỗ nào trang chiếu của mạch này không tự kể lại được thì ghi rõ.)*

### 1. Ý đồ của phần này

Bài trả lời hai câu hỏi: chỉ dựa vào liên kết thì chấm điểm một tỷ trang thế nào, và tính các điểm đó thế nào khi một máy không chứa nổi đồ thị (lec03-s06-03). Câu trả lời gói trong một câu ở lec03-s06-00. Điểm PageRank là véc-tơ duy nhất mà một vòng chia điểm có bước dịch chuyển giữ nguyên. Lặp khoảng 118 vòng thì tới gần nó. Mỗi vòng tính bằng cách chia theo hàng khối. Phần này đi qua hai bảng ôn kết quả (s06-01, s06-02), rồi hình ba ô trả lời câu hỏi trung tâm (s06-03), một bài tập về byte (s06-04, s06-05), câu hỏi tự kiểm tra (s06-06) và tài liệu (s06-07).

Từ trang chiếu, tôi kể lại được ý đồ. Có ba chỗ hổng:
- Con số "118 vòng" ở lec03-s06-00 trông như lúc nào cũng phải chạy đúng 118 vòng. Trang không nói đây là *cận trên* ứng với β = 0,85 và sai số 10⁻⁸. Mức 10⁻⁸ ở lec03-s06-03 cũng không được gọi là ε (sai số mong muốn): **không rút ra được từ trang chiếu (lec03-s06-00, lec03-s06-03)**.
- Ô thứ ba của lec03-s06-03 có nhan đề "tính: hàng khối". Nhưng hình chỉ so bộ nhớ, mà về bộ nhớ thì k² khối và hàng khối như nhau. Vì sao chọn *hàng khối* chứ không phải k² khối: **không rút ra được từ trang chiếu (lec03-s06-03)**.
- Vì sao một trang có điểm cao (A được 9/28) thì hình có, nhưng câu "duy nhất" dựa vào đâu thì không có.

### 2. Từng phương pháp

| Phương pháp | Ý tưởng một câu | Chạy thế nào, kể bằng lời | Vì sao giải được, khác cách trước ở đâu | Chỗ không kể lại được |
|---|---|---|---|---|
| Phép lặp lũy thừa (s06-01) | Lặp lại vòng chia điểm: mỗi trang chia điểm của mình cho các trang nó trỏ tới. | Mỗi trang lấy điểm chia cho số liên kết ra rồi cộng phần đó vào trang đích. Lặp như vậy. | Đây là cách gốc. Nó hỏng theo ba kiểu: rò (nút cụt), hút (bẫy), dao động (chu kỳ). | Điểm khởi đầu (chia đều 1/n), quy tắc dừng Δ ≤ τ và ý nghĩa của K: **không rút ra được từ trang chiếu (lec03-s06-01)**. Hai chữ "rò" và "hút" mới xuất hiện ở đây; mạch 2 chỉ nói "mất phần ở C" và "C gần 1". |
| Bù nút cụt (s06-01) | Phần điểm đọng ở nút cụt được chia đều cho mọi trang. | "chia đều δ" | Hết rò: tổng luôn bằng 1. Bẫy và chu kỳ vẫn hỏng. | δ là gì (tổng điểm đang nằm ở các nút cụt): **không rút ra được từ trang chiếu (lec03-s06-01)**. |
| PageRank (s06-01, s06-03) | Với xác suất 1−β, người lướt nhảy tới một trang bất kỳ. | Mỗi trang giữ phần β của điểm theo liên kết. Phần 1−β gom lại rồi chia đều. | Có đúng một điểm cố định, sai số giảm theo 2βᵗ. Bẫy vẫn giữ 64% điểm. | Vì sao "duy nhất" và vì sao sai số mỗi vòng nhân thêm β (F co với hệ số β): **không rút ra được từ trang chiếu (lec03-s06-01)**. Hình ở s06-03 chỉ vẽ mũi tên "1−β: nhảy" từ D, nên dễ hiểu nhầm là chỉ D nhảy. "64%" của cái gì (điểm của C trong bẫy C, 95/148) cũng không rõ. |
| Một vòng MapReduce (s06-02) | Mỗi tác vụ giữ cả véc-tơ r. | Trang chỉ ghi ba điều kiện: "cặp khởi tạo; δ tính trước; bậc toàn cục". Không có bước Map phát cặp, Combine cộng, Reduce tính βz + c. | Đúng, nhưng 16n + B_buf vượt B_max. | Các bước chạy và vì sao bộ nhớ là 16n (r cộng mảng tổng): **không rút ra được từ trang chiếu (lec03-s06-02)**. |
| k² khối (s06-02, s06-05) | Chia nguồn và đích thành k đoạn; mỗi tác vụ giữ một khối và một đoạn r. | Lưới ở s06-05 cho thấy cách gom bản ghi: các chấm cùng cột trong một khối được bo chung một viền. | Bộ nhớ chia cho k. | Vì sao H nằm giữa 12n và 12kn (tổng của một trang bị tách ra ở k tác vụ, nên tới k cặp mỗi trang): **không rút ra được từ trang chiếu (lec03-s06-02)**. Ở s06-05, các cặp (i, 0) ở khối chéo có nhãn nhưng không được vẽ. |
| Hàng khối (s06-02, s06-03) | Một tác vụ cộng xong cả một hàng khối. | "cộng xong một hàng"; hình s06-03 tô đậm một hàng của lưới 5×5. | Mỗi trang chỉ gửi một cặp, nên H = 12n. Đổi lại chỉ có k tác vụ. | Cơ chế giữ z_a rồi thay lần lượt từng r_b (nên "đọc r k lần"): **không rút ra được từ trang chiếu (lec03-s06-02)**. |

### 3. Công thức chính

- **Σᵢ(M₀r)ᵢ = Σⱼrⱼ** (s06-01): tổng điểm sau một vòng bằng tổng trước đó, với điều kiện mọi trang có liên kết ra. Kể lại được. Chỉ có nhãn "bất biến" dễ lẫn với bất biến vòng lặp của MỘT-VÒNG ở lec03-s02-08.
- **F(r) = βM̄r + (1−β)u** (s06-01): phần β đi theo liên kết, phần 1−β chia đều. Trang không định nghĩa M̄ (M₀ đã bù cột cụt) và u (véc-tơ đều): **không rút ra được từ trang chiếu (lec03-s06-01)**.
- **Sai số ≤ 2βᵗ** (s06-01, s06-03): số 2 kể lại được nhờ nhãn "≤ 2: xa nhất" ở s06-03. Hệ số βᵗ đến từ đâu thì không có.
- **‖rᵗ⁺¹ − r*‖₁ ≤ β/(1−β)·Δₜ** và **τ ≤ (1−β)ε/β** (s06-01): Δₜ là đại lượng đo được, nó chặn sai số mà ta không biết. Vì sao hệ số là β/(1−β) (tổng β + β² + …) và ε là gì: **không rút ra được từ trang chiếu (lec03-s06-01)**.
- **F(r)ᵢ = β·zᵢ + c, c = ((1−β) + βδ)/n** (s06-02): zᵢ là phần trang i nhận theo liên kết. c là phần chung mọi trang cùng nhận, gồm phần dịch chuyển và phần bù nút cụt. Kể lại được, trừ δ chưa định nghĩa.
- **16n + B_buf, 16n/k + B_buf, H ≤ 12(n+m), 12n ≤ H ≤ 12kn** (s06-02): số 16 = 8 byte × (r và mảng tổng), số 12 = byte của một cặp, B_buf = đệm. **Không rút ra được từ trang chiếu (lec03-s06-02)**.
- **S_blocks = 8R + 4m; I = S_blocks + 32k; H ≤ 12·min(4k, 12)** (s06-04): 8 byte cho mỗi bản ghi (mã nguồn và bậc), 4 byte cho mỗi đích. Trang không cho thấy 32k = 8kn và 12·min(4k, 12) = 12·min(kn, n+m): **không rút ra được từ trang chiếu (lec03-s06-04)**.
- **"k ≥ 4,1 nên 5"** (s06-03): con số đến từ 16n/k + B_buf ≤ B_max, nhưng bất đẳng thức này không có trên trang: **không rút ra được từ trang chiếu (lec03-s06-03)**.

**Cần sửa trước hết:** s06-01 và s06-02 nêu kết quả mà không có lý do một dòng, và dùng ký hiệu chưa định nghĩa (M̄, u, δ, ε, B_buf). Ô "tính" của s06-03 không cho thấy hàng khối hơn k² khối ở chỗ nào.

---

## Nhận xét từng trang

**lec03-s06-00 (tiêu đề).** Câu tóm tắt gọn và đúng ý bài. Chữ "118 vòng" nên đổi thành "không quá 118 vòng (β = 0,85, ε = 10⁻⁸)". Lý do: mạch 3 cho thấy ví dụ bốn trang dừng theo Δ ở vòng 21, trong khi cận là 86.

**lec03-s06-01 (bảng tổng kết 1).**
- Cột "Bảo đảm" của dòng *phép lặp lũy thừa* ghi ba kiểu *hỏng* (rò, hút, dao động), không phải điều được bảo đảm. Dòng *bù nút cụt* trộn cả hai ("tổng 1; bẫy, chu kỳ hỏng"). Nên tách thành hai cột: "Bảo đảm" và "Còn hỏng".
- Dòng "PageRank: sai số ≤ 2βᵗ" lại ghép với công thức F, trong khi lý do của sai số là tính co ‖F(x) − F(y)‖₁ ≤ β‖x − y‖₁. Sinh viên không thấy hai cột nối với nhau.
- Ở dòng "dừng theo τ", cột "Giả thiết" ghi một *lựa chọn* τ ≤ (1−β)ε/β. Điều thực sự được bảo đảm (‖r − r*‖₁ ≤ ε) không được viết ra.
- Dòng "bất biến: tổng 1" đặt giả thiết "mọi dⱼ > 0" nhưng không nói M̄ và F giữ tổng 1 mà không cần giả thiết này. Đó lại chính là lý do có phép bù.
- Cùng một mạch mà dùng hai từ: "nhảy" (s06-01, s06-03) và "dịch chuyển" (s06-06, cả mạch 3). Nên thống nhất là "dịch chuyển".
- Cột "Chi phí" không ghi đơn vị. Cần ghi "phép toán/vòng" để không lẫn với tổng chi phí. Bộ nhớ 16n byte (lec03-s03-07) vắng mặt.
- "bẫy C giữ 64%" cần ghi rõ: "C còn 95/148 ≈ 64% (không dịch chuyển: → 1)".

**lec03-s06-02 (bảng tổng kết 2).**
- Cột "Bảo đảm" lặp lại "n cặp (i, F(r)ᵢ)" ở cả ba dòng nên không phân biệt được gì. Nên thay bằng các cột "tác vụ Map" và "I".
- Dòng kết quả thiếu điều kiện "Combine chỉ cộng, βz + c chỉ ở Reduce" và "giữ bản ghi nút cụt (j, 0, [ ])". Đây là hai lỗi cài đặt ở lec03-s04-07 và nằm trong mệnh đề tính đúng lec03-s04-08.
- Cận trên của H cho k² khối ghi "≤ 12kn". Nhưng lec03-s06-05 kết luận "tăng tới 12(n+m)", tức hai trang trong cùng mạch không khớp nhau. Nên ghi đúng "H = 12q, q ≤ min(kn, n+m)".
- Lỗi dàn trang: "H ≤ 12(n + / m)" bị ngắt dòng giữa biểu thức.
- B_buf chưa định nghĩa trên trang. Nên thêm "(đệm, 10⁸)" vào dòng "Mô hình".

**lec03-s06-03 (vấn đề trung tâm).** Đây là trang tốt nhất của mạch. Ba ô nối đúng hai câu hỏi với ba câu trả lời. Còn các lỗi sau:
- *Thứ tự:* trang này nêu câu hỏi nhưng đứng *sau* hai bảng trả lời. Xem phần trình tự bên dưới.
- *Ô "chấm":* nhãn "÷ 3" chỉ đặt trên cạnh A→B. Mũi tên "1 − β: nhảy" chỉ đi ra từ D. Cột 9/28 và 19/84 khác mẫu số nên khó so và khó kiểm tổng; ghi 27/84 và 19/84 thì thấy ngay 27 + 3·19 = 84. Trang dùng β = 4/5 nhưng ô bên cạnh dùng β = 0,85 mà không giải thích; cần một nhãn nhỏ "ví dụ: 4/5; web: 0,85".
- *Ô "số vòng":* trục dọc không có tên đại lượng; nên ghi "cận sai số ‖rᵗ − r*‖₁". Vạch 10⁻⁸ không mang nhãn ε. Chấm rỗng "Δ ≤ τ: dừng" lại nằm *trên đường cận*, ở chỗ cận còn khoảng 5·10⁻². Sinh viên sẽ hiểu là dừng khi sai số còn 0,05. Thực ra dừng sớm vì sai số *thực* nhỏ hơn cận nhiều.
- *Ô "tính":* nhãn "B_max: giả sử" đè lên chú thích "cả ma trận". Đường đứt B_max cắt ngang chữ "MapReduce". Lưới 5×5 không ghi k = 5. Hai lưới "cả ma trận" và "một hàng" không cho thấy k² khối khác hàng khối ở đâu. Không có thanh H để so k² khối (≤ 6·10¹⁰) với hàng khối (1,2·10¹⁰), trong khi đây mới là lý do chọn hàng khối. n = 10⁹ và m ≈ 10¹⁰ cũng không có trên trang.

**lec03-s06-04 / lec03-s06-05 (bài tập 03.12(b)).**
- Lời giải đúng; tôi đã kiểm lại cả bảng. R = 4, 7, 8; S = 64, 88, 96; I = 96, 152, 224; bộ nhớ = 64, 32, 16; H = 48, 96, 144 cho k² khối và 48 cho hàng khối. Ba lưới có viền bo bản ghi là cách nối số liệu với hình rất tốt.
- Đề không nói cách chia đoạn cho k = 2 và k = 4 (V₁ = {A, B} …). "So với các mệnh đề về hai cách" không chỉ rõ mệnh đề nào (lec03-s05-05, lec03-s05-09).
- Trong hình, lưới không ghi nhãn hàng/cột (đích/nguồn, A–D). Đường biên khối trông như đường lưới ô thường. Với k = 4, bốn cặp (i, 0) ở khối chéo chỉ có chữ, không có ký hiệu trên ô chéo, nên khó thấy q = 8 + 4 = 12.
- Kết luận nói "cùng … I" nhưng bỏ mất bài học chính về đánh đổi: tăng k thì bộ nhớ giảm, còn **I tăng** (96 → 224) vì r được đọc k lần.
- Bài tập này thuộc mục 5. Chính bảng ở lec03-s06-07 ghi "5 | 03.3, 03.12(b)". Xem phần trình tự.

**lec03-s06-06 (tự kiểm tra).**
- Cả ba câu không có đáp án trên trang, nên sinh viên tự học không kiểm được. Đáp án: (1) 4/5 = β·3/4 + (1−β); (2) C → gần 1; (3) t ≥ ln(2·10⁶)/ln(10/9) ≈ 137,7, tức 138 vòng.
- Cả ba câu thuộc mạch 2–3. Không câu nào hỏi về nửa "tính" (mạch 4–5), dù tiêu đề mạch nhấn mạnh "hàng khối, byte vào Reduce".

**lec03-s06-07 (tài liệu).** Ổn. Nhắc tên NetworkX, Neo4j, Spark GraphX, Google Search Central ở đây chỉ là trích nguồn, không phải nêu lại ứng dụng. Như vậy đúng quy tắc ứng dụng chỉ nêu ở mạch 1. Một lưu ý về cấu trúc cả bài: trang "Bài 04 …" khép bài lại, nhưng sau nó vẫn còn mạch 7 "Bài tập trên lớp".

---

## Đối chiếu trình tự (NT-DSFA-14)

Mạch tổng kết không giới thiệu thuật toán mới, nên không phải đi đủ vòng. Tôi đối chiếu vai trò ôn lại của nó với khung bài toán → … → đánh giá → cải tiến → bài tập:

1. **Câu trả lời đứng trước câu hỏi.** Hai bảng (s06-01, s06-02) đứng trước "Vấn đề trung tâm" (s06-03). Đúng khung thì phải nhắc lại bài toán trước, rồi mới tới kết quả.
2. **Bài tập đặt sai mạch.** 03.12(b) (s06-04, s06-05) là bài của mục 5 theo chính bảng ở s06-07. Mạch 5 đã kết thúc bằng 03.3, còn các bài trên lớp khác (03.6–03.9) nằm ở mạch 7.
3. **Phần đánh giá chưa được tổng kết đủ.** Các bảng không có:
   - bất biến vòng lặp và cách giữ (lec03-s02-08, lec03-s04-08, lec03-s05-09);
   - tốt nhất, xấu nhất, trung bình (lec03-s02-09; "tốt nhất 1 vòng khi mọi trang cụt" ở lec03-s03-10);
   - bộ nhớ của nửa "chấm điểm".

   Chữ "bất biến" ở s06-01 lại chỉ tính chất giữ tổng, không phải bất biến vòng lặp.
4. **Tính chất được nêu mà không có lý do.** Mạch tổng kết không cần chứng minh lại, nhưng mỗi kết quả nên kèm lý do một dòng: co hệ số β → duy nhất và 2βᵗ; tổng cấp số nhân → β/(1−β).
5. **Chuỗi cải tiến chỉ ngầm hiện ra.** Chuỗi lặp → bù → dịch chuyển, rồi MapReduce → k² khối → hàng khối, chỉ thấy qua thứ tự các dòng trong bảng. Không trang nào cho thấy "bước sau sửa lỗi gì của bước trước".
6. **Câu hỏi tự kiểm tra không có đáp án** và chỉ phủ nửa đầu bài.
7. **Các điểm đúng quy tắc:** không có đoạn mã trên trang; ứng dụng không nêu lại.

---

## Ngân sách trang (NT-DSFA-16)

Tôi coi phần giảng là mạch 1–6 (mạch 7 là bài tập trên lớp): 12 + 13 + 14 + 12 + 12 + 8 = **71 trang**, còn dư 1 trang so với trần 72. Nếu mạch 7 cũng tính vào phần giảng thì cả bài là 82 trang, đã vượt trần; cần tác giả xác nhận cách đếm.

| Thay đổi | Số trang |
|---|---|
| Chuyển s06-04 và s06-05 (03.12(b)) sang mạch 7, cạnh 03.6–03.9 | −2 |
| Thêm trang "Tính đúng và chi phí" (bất biến; tốt nhất/xấu nhất) | +1 |
| **Mạch 6 còn 7 trang; phần giảng còn 70/72** | **−1** |

Nếu tác giả muốn giữ 03.12(b) trong mạch 6, thì gộp s06-04 và s06-05 thành một trang: đề hiện trước, lời giải hiện theo lượt bấm (−1). Khi đó trang "Tính đúng và chi phí" vẫn thêm được, và phần giảng ở lại 71/72.

---

## Đề xuất cụ thể (thứ tự mới)

**1. lec03-s06-00 (giữ, sửa câu):** "PageRank là véc-tơ điểm duy nhất mà một vòng có dịch chuyển giữ nguyên; với β = 0,85 không quá 118 vòng; mỗi vòng trên một tỷ trang tính bằng 5 tác vụ hàng khối."

**2. lec03-s06-03 chuyển lên ngay sau tiêu đề, đổi tên "Vấn đề trung tâm và câu trả lời".**
- Lượt 1: hai câu hỏi kèm "n = 10⁹, m ≈ 10¹⁰".
- Lượt 2, ô "chấm":
  - ghi "chia 3" cạnh nút A, không đặt trên một cạnh;
  - vẽ mũi tên "1−β: dịch chuyển" nét đứt từ *cả bốn* trang tới một ô "chọn đều";
  - cột ghi 27/84, 19/84, 19/84, 19/84, kèm chú "nghiệm của r = F(r), tổng 84/84".
- Lượt 3, ô "số vòng":
  - trục dọc ghi "cận sai số ‖rᵗ − r*‖₁ (log)", vạch ghi "ε = 10⁻⁸";
  - bỏ chấm rỗng trên đường cận, thay bằng thẻ "Δ ≤ τ thường dừng sớm hơn: bốn trang (β = 4/5) dừng ở vòng 21, cận cho 86";
  - thêm nhãn "web: β = 0,85".
- Lượt 4, ô "tính":
  - thay hai lưới bằng hai lưới 5×5 có nhãn "k = 5". Lưới trái tô một ô và ghi "k² khối: 25 tác vụ, mỗi trang tới 5 cặp". Lưới phải tô một hàng và ghi "hàng khối: 5 tác vụ, mỗi trang 1 cặp";
  - giữ thanh bộ nhớ: MapReduce 1,6·10¹⁰ vượt B_max; mỗi tác vụ 3,3·10⁹, có công thức "16n/k + B_buf ≤ B_max ⇒ k ≥ 4,1";
  - thêm hai thanh H: k² khối ≤ 6·10¹⁰, hàng khối 1,2·10¹⁰;
  - dời nhãn B_max để không đè chữ.

**3. lec03-s06-01 thiết kế lại thành "Chấm điểm: ba lần sửa".**
- *Hình chính:* lưới tình trạng 3×3. Hàng là ba thuật toán (lặp lũy thừa, bù nút cụt, PageRank β = 4/5), cột là ba đồ thị hỏng (C cụt, bẫy C, đường), mỗi ô ghi ✓/✗ kèm một số đã có ở mạch 2–3:
  - lặp lũy thừa: C cụt có tổng 19/48 sau 3 vòng ✗; bẫy C có C → 1 ✗; đường có B dao động 1/3 ↔ 2/3 ✗;
  - bù nút cụt: C cụt ✓ (1/5, 4/15, 4/15, 4/15); hai cột còn lại ✗;
  - PageRank: C cụt ✓ (15, 19, 19, 19)/72; bẫy C ✓ với C = 95/148 ≈ 64%; đường ✓ (7, 13, 7)/27.

  Bên trái mỗi hàng là mũi tên ghi phép sửa: "+δ/n cho mọi trang", rồi "×β, +(1−β)/n".
- *Bảng gọn bên dưới,* bốn cột: "Kết quả | Giả thiết | Vì sao (một dòng) | Chi phí (phép toán/vòng; byte)". Cột "Vì sao" ghi: cột M̄ có tổng 1; F co với hệ số β, khoảng cách ban đầu ≤ 2; quãng còn lại ≤ β + β² + … lần Δₜ. Định nghĩa M̄, u, δ, ε ở chân trang.
- Lượt bấm hiện từng hàng của lưới.

**4. lec03-s06-02 thiết kế lại thành "Tính một vòng: ba cách".**
- Chuỗi mũi tên: "MapReduce (giữ cả r)" → *chia r và các tổng thành k đoạn* → "k² khối" → *một tác vụ cộng xong cả hàng* → "hàng khối".
- Bảng cột: "Cách | tác vụ Map | bộ nhớ một tác vụ | I | H | bốn trang (I; H) | tỷ trang, k = 5". Các ô H ghi:
  - MapReduce: 12q ≤ 12(n+m);
  - k² khối: 12q với q ≤ min(kn, n+m);
  - hàng khối: 12n.

  Cột "bốn trang" ghi 112; 96 / 152; 96 / 152; 48.
- Một dòng điều kiện đúng chung cho cả ba cách: cặp khởi tạo, δ tính trước từ các bản ghi bậc 0, bậc toàn cục, Combine chỉ cộng.
- Câu đánh đổi đặt cuối: "tăng k: bộ nhớ ÷ k, I tăng (đọc r k lần); hàng khối giữ H = 12n nhưng chỉ còn k tác vụ."

**5. Trang mới "Tính đúng và chi phí"** (bù bằng việc chuyển s06-04 và s06-05 đi). Bảng "Thuật toán | Bất biến và cách giữ | Tốt nhất | Xấu nhất | Điển hình":

| Thuật toán | Bất biến và cách giữ | Tốt nhất | Xấu nhất | Điển hình |
|---|---|---|---|---|
| MỘT-VÒNG | r′ᵢ = tổng các cạnh đã xét; chỉ ghi vào r′, không ghi vào r | 1 vòng khi M₀u = u | K(2n+m), khi dao động | — |
| PageRank | ‖rᵗ − r*‖₁ ≤ 2βᵗ, nhờ F co | 1 vòng khi mọi trang cụt | ⌈log(2/ε)/log(1/β)⌉ = 118 vòng | bốn trang: 21 vòng |
| MapReduce | tổng giá trị theo khóa i = (M₀r)ᵢ; Combine chỉ cộng | H = 12n khi q = n | H = 12(n+m) | — |
| Hàng khối | sau r₁…r_b, zᵢ = phần điểm từ V₁ ∪ … ∪ V_b; mỗi cạnh nằm trong đúng một khối | — | thời gian Map = hàng khối nặng nhất | — |

**6. lec03-s06-06 (giữ, sửa):**
- Mỗi câu thêm một lượt bấm hiện đáp án và kết quả đã dùng: (1) 4/5, dùng mệnh đề tổng của F; (2) gần 1, theo lec03-s03-04; (3) 138 vòng, theo cận 2βᵗ.
- Thêm câu 4 về nửa "tính": "n = 10⁹, B_buf = 10⁸, B_max = 4·10⁹: k nhỏ nhất? H của k² khối và của hàng khối?" Đáp án: k = 5; H ≤ 6·10¹⁰ và H = 1,2·10¹⁰.

**7. lec03-s06-07 (giữ).** Nếu 03.12(b) chuyển sang mạch 7 thì cập nhật bảng bài tập cho khớp.

**8. Bài 03.12(b), khi chuyển sang mạch 7:**
- Ghi rõ cách chia: k = 2 là {A, B}, {C, D}; k = 4 là mỗi trang một đoạn.
- Lưới có nhãn nguồn/đích và đường biên khối đậm; ô chéo của k = 4 có ký hiệu "(i, 0)".
- Kết luận thêm vế "I tăng theo k".

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 6 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
