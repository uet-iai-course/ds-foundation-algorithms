# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 05 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-05/storyboard.md` tại `38d9d3b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 05, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard Bài 05 sau chỉnh sửa vòng 2: mạch truyện, trình tự NT-DSFA-14, cách trình bày

Mã trang viết gọn, ví dụ `s05-13` là `lec05-s05-13`. Nhận xét lần trước dùng mã cũ. Báo cáo này dùng mã mới (mục 20 của storyboard): `s05-09` cũ (gcd) nay là `s05-08`; `s05-11`, `s05-12`, `s05-13` cũ nay là `s05-10`, `s05-11`, `s05-12`; `s03-03` cũ (chọn k) nay là `s03-02`. Mục "Kể lại như sinh viên" chỉ dùng trường "Mặt trang" và mô tả hình trong `storyboard-cac-mach.md`. Ghi chú bài giảng chỉ dùng ở các phần sau, để đối chiếu.

---

## Kể lại như sinh viên

### 1. Ý đồ của bài

Kho có một triệu tài liệu, mỗi tài liệu 50 000 ký tự, và em cần biết cặp nào gần trùng. Nếu biến mỗi tài liệu thành tập rồi so mọi cặp, sẽ có 5·10¹¹ cặp, mỗi cặp tới 10⁵ phép so, tổng tới 5·10¹⁶ phép so, tức khoảng 579 ngày với 1 ns mỗi phép so (H1, `s01-05`). Vì vậy bài làm hai việc: chọn một tập để Jaccard lớn khi hai tài liệu chung nhiều đoạn và nhỏ khi chung ít (bài toán 1), rồi thay tập bằng một dãy n số mà tỷ lệ tọa độ trùng có kỳ vọng bằng Jaccard (bài toán 2).

Bài đi theo chuỗi: chuỗi ký tự, rồi tập shingle, rồi tập mã 4 byte đã chuẩn hóa, rồi chữ ký theo hoán vị, rồi chữ ký trong một lượt quét hàng, rồi chữ ký một hàm băm chia nhóm. Bài dừng ở chỗ so một cặp chỉ còn 256 phép so, nhưng so mọi cặp chữ ký vẫn mất 1,48 ngày, nên Bài 06 chỉ so cặp ứng viên (H17, `s06-01`). Phần này em kể lại được đầy đủ.

### 2. Từng thuật toán

**TẠO-TẬP-SHINGLE (mạch 2)**
- *Ý tưởng:* trượt một cửa sổ k ký tự dọc tài liệu và giữ mỗi đoạn đúng một lần trong bảng băm.
- *Các bước:* tạo bảng băm rỗng; với mỗi vị trí j, cắt đoạn k ký tự; nếu đoạn chưa có thì chèn; hết vòng thì trả tập. Trên `abcdabd`, sáu lượt cho năm shingle, vì lượt j = 4 gặp lại `ab` (H5, mỗi lượt một hàng bậc thang).
- *Vì sao giải được:* đổi ký tự ở vị trí p chỉ chạm các cửa sổ bắt đầu từ p − k + 1 tới p, nhiều nhất k cửa sổ (H4). Vì vậy giao mất nhiều nhất k phần tử, hợp thêm nhiều nhất k phần tử (H23), và Jaccard còn ít nhất (|A| − k)/(|A| + k), tức 0,9996 với bài báo (`s02-03`).
- *Khác cách trước:* tập ký tự cho `ab`, `ba` Jaccard bằng 1; cả chuỗi về 0 khi đổi một ký tự (H3, `s01-07`).

**CHUẨN-HÓA-KHOẢNG-TRẮNG, TẠO-TẬP-MÃ (mạch 3)**
- *Ý tưởng:* gộp mỗi dãy ký tự trắng thành một dấu cách trước khi cắt, rồi thay mỗi shingle bằng mã 4 byte của một hàm g dùng chung cho cả kho.
- *Các bước:* chuẩn hóa; trượt cửa sổ; băm cửa sổ; chèn mã nếu chưa có. `ab␣␣↵ab` thành `ab␣ab`, cho {1, 6, 8}, đúng bằng tập của bản kia; chưa chuẩn hóa thì Jaccard chỉ 1/3 (H6, H8 với lưới 4 × 4 "16 mã khác nhau").
- *Vì sao giải được:* ngắt dòng không còn sinh shingle riêng. Bộ nhớ còn 199 968 byte thay 449 928. Mã đơn ánh giữ giao và hợp (H25), còn mã ngẫu nhiên trung bình chỉ trùng khoảng một lần (`s03-08`). Cắt rồi mới chuẩn hóa thì sinh cửa sổ `␣` chỉ một ký tự (H27).
- *Chọn k (H24):* với 20 ký tự thường gặp, 20⁴ chỉ gấp 3,2 số shingle của bài báo, còn 20⁵ gấp 1 600 số shingle của thư, nên thư dùng k = 5. Vượt 2³² thì phải băm và có thể trùng.
- *Chỗ dễ nhầm:* với bài báo, 20⁵ đã gấp khoảng 64 lần số shingle, vậy vì sao chọn 9 chứ không 5 hay 6? Hình chỉ ghi "k = 9: bài báo", không nói đây là quy ước thực hành (`s03-02`).

**MINHASH, CHỮ-KÝ-HOÁN-VỊ, ƯỚC-LƯỢNG-JACCARD (mạch 4)**
- *Ý tưởng:* xếp mọi phần tử theo một thứ tự ngẫu nhiên, mỗi tập ghi phần tử của nó đứng đầu; làm n lần rồi lấy tỷ lệ lần trùng.
- *Các bước:* MINHASH đi dọc hoán vị, gặp phần tử đầu tiên thuộc tập thì trả, không gặp thì trả +∞. CHỮ-KÝ-HOÁN-VỊ gọi MINHASH cho mọi tập và mọi hoán vị. ƯỚC-LƯỢNG-JACCARD đếm tọa độ trùng rồi chia cho n.
- *Vì sao giải được:* hàng Z không ảnh hưởng (H10, H11). Hai tập trùng khi phần tử đứng đầu hợp thuộc giao. Với S₁, S₄: a hoặc d đứng đầu thì trùng, c đứng đầu thì khác, nên tỷ lệ là 80/120 = 2/3 (H12). Gấp bốn n thì sai số giảm một nửa (`s04-11`).
- *Khác cách trước:* so n số thay vì 10⁵ phần tử. Cái giá là mỗi hoán vị của 2³² mã tốn 1,7·10¹⁰ byte và phải đọc dữ liệu lệch thứ tự lưu (`s04-12`).

**CẬP-NHẬT-HÀNG, TÍNH-CHỮ-KÝ (mạch 5, cải tiến 1)**
- *Ý tưởng:* thay hoán vị bằng hàm băm song ánh, đọc mỗi hàng một lần và giữ ở mỗi ô giá trị băm nhỏ nhất.
- *Các bước:* đặt mọi ô bằng +∞; với mỗi hàng đọc được, tính v gồm n giá trị băm; với mỗi cột có ô 1 ở hàng đó và mỗi tọa độ, nếu vᵢ nhỏ hơn thì thay; trả SIG. Bảng lưới `s05-05` cho thấy ô nào giảm (in đậm, đóng khung), ô nào được so mà giữ (gạch dưới).
- *Vì sao giải được:* sắp hàng theo f₁ tăng dần cho đúng π₁ (H13). Min không phụ thuộc thứ tự đọc (`s05-03`, `s05-06`). Khởi tạo 0 thì mọi ŝ = 1 (`s05-04`). Hàm affine là song ánh khi gcd(α, R) = 1, còn nếu không thì hai hàng chung giá trị làm ô SIG trùng dù MinHash khác (`s05-08`).
- *Chỗ hổng:* "20 hàm mod 5: S₁, S₄ trùng 13/20 ≠ 2/3". Cả 20 hàm đều là song ánh, vậy vì sao vẫn lệch? Trang không nói 20 hàm chỉ cho 20 trong 120 hoán vị, nên không đều: **không rút ra được từ trang chiếu (`s05-08`)**.

**TÍNH-CHỮ-KÝ-THEO-NHÓM, ƯỚC-LƯỢNG-BỎ-VÔ-CỰC (mạch 5, cải tiến 2)**
- *Ý tưởng:* một hàm băm, n nhóm hàng; tọa độ i là MinHash của phần tập trong nhóm i (H16, "MinHash nhỏ").
- *Các bước:* đặt +∞; với mỗi hàng, chọn nhóm, băm một lần, cập nhật một ô cho mỗi cột có ô 1. Khi ước lượng, bỏ tọa độ mà cả hai bên đều ∞. Với S₄ = {7}, đếm ∞ cho 1/2, bỏ ∞ cho 0 = SIM (`s05-11`).
- *Vì sao rẻ hơn:* mỗi ô 1 cập nhật một tọa độ thay vì n (`s05-14`).
- *Vì sao chia theo mã hàng thì chệch (`s05-12`):* nhóm nhỏ vẫn được một phiếu, nên trung bình đều 1/3 khác SIM 1/2. Phần này em kể được.

**Chia nhóm theo giá trị băm (`s05-13`, cải tiến của cải tiến 2)**
- *Ý tưởng:* đổi đúng một dòng *chọn nhóm* thành ⌊f(r)/m⌋ + 1; chi phí không đổi, kỳ vọng bằng s, nhưng không có cận 1/(2√n).
- *Chỗ hổng:* trang nói "mỗi nhóm không rỗng chứa một phần ngẫu nhiên của hợp", và dải dưới của H26 chỉ vẽ bốn phần tử "rơi ngẫu nhiên" vào hai hộp trống. Một phần ngẫu nhiên vẫn có Jaccard riêng, và nhóm vẫn có thể lệch cỡ, chẳng hạn một nhóm chỉ nhận phần tử Y. Vậy vì sao mỗi tọa độ trùng với xác suất đúng bằng s? Lý do là *phần tử có giá trị nhỏ nhất* của mỗi khoảng bốc đều từ cả hợp, nhưng trang và hình không nhắc tới phần tử nhỏ nhất: **không rút ra được từ trang chiếu (`s05-13`)**.
- *Chọn cách cho kho:* nay em kể được từ `s05-13` và `s05-14`. Chia theo giá trị rẻ nhất và không chệch nhưng không có cận sai số; TÍNH-CHỮ-KÝ có cận 1/32. Còn dễ nhầm ở `s06-01`: dòng "n = 256: độ lệch chuẩn ≤ 1/32" không nói cận này thuộc cách nào.

**MAP, REDUCE (recitation)**

Mỗi Map chạy TÍNH-CHỮ-KÝ trên khối hàng của mình và phát các ô hữu hạn với khóa (i, c). Reduce lấy min theo khóa, vì min của các min trên các khối rời bằng min trên hợp (`s07-10` … `s07-12`, H22). Phần này kể lại được đầy đủ.

### 3. Công thức chính

| Công thức (trang) | Kể lại bằng lời | Đủ chưa |
|---|---|---|
| w = max(0, ℓ − k + 1), S_k(D) (`s02-01`) | số vị trí bắt đầu cửa sổ; tập mọi đoạn k ký tự; k = 1 là tập ký tự, k = ℓ là cả chuỗi | đủ |
| SIM ≥ (\|A\| − k)/(\|A\| + k) (`s02-03`, `s02-04`) | tử: giao mất nhiều nhất k; mẫu: hợp thêm nhiều nhất k; bảng k = 1, 2, 3 | đủ, có H23 |
| 20ᵏ so với số shingle (`s03-02`) | số chuỗi có thể phải lớn hơn nhiều số shingle của một tài liệu | đủ; "nhiều" là bao nhiêu thì dễ nhầm |
| E[N] ≤ C(u, 2)·1/B (`s03-08`) | số cặp shingle trong hợp nhân xác suất mỗi cặp trùng mã | đủ |
| SIM = x/(x + y) (`s04-02`) | hàng cả hai có, chia cho hàng ít nhất một có; hàng Z bỏ | đủ, có H10 |
| h_π, σ, ŝ (`s04-04`) | phần tử có hạng nhỏ nhất; n hoán vị; tỷ lệ tọa độ trùng | đủ |
| Pr[h_π(S) = h_π(T)] = SIM (`s04-09`, `s04-10`) | phần tử đứng đầu hợp rơi vào giao; đổi chỗ cho mỗi phần tử xác suất như nhau | đủ, có H12 |
| E ŝ = s, Var = s(1 − s)/n ≤ 1/(4n) (`s04-11`) | một tọa độ có phương sai lớn nhất 1/4; chia cho số hoán vị độc lập | đủ |
| SIG(i, c) = min{fᵢ(r) : M(r, c) = 1} (`s05-02`) | giá trị băm nhỏ nhất trên các hàng của cột; ô là fᵢ của MinHash | đủ |
| (αr + β) mod R song ánh ⇔ gcd = 1 (`s05-08`) | hai bước và phản ví dụ α = 2, R = 4 | đủ; **13/20 ≠ 2/3 không rút ra được** |
| nC + nR′ + nL; nC + R′ + L (`s05-07`, `s05-14`) | khởi tạo; băm mỗi hàng n lần hay 1 lần; so mỗi ô 1 n lần hay 1 lần; bộ nhớ nC + n | đủ |
| Pr[SIG(i, c) = SIG(i, c′)] = SIM(S⁽ⁱ⁾, T⁽ⁱ⁾) (`s05-12`) | Jaccard trong từng nhóm; trung bình đều khác trung bình theo cỡ hợp | đủ |
| E[ŝ] = s khi chia theo ⌊f(r)/m⌋ (`s05-13`) | — | **bước "mỗi tọa độ trùng với xác suất s" không rút ra được** |
| min_j SIG_j(i, c) = SIG(i, c) (`s07-12`) | min của các min trên khối rời | đủ |

**Kết luận phần kể lại.** Ba chỗ hổng thật của vòng trước nay còn một chỗ, và chỗ đó đã nhỏ lại: `s05-13` đã có phép sửa và kết luận, chỉ thiếu cơ chế. Thêm một chỗ hổng nhỏ trước đây chưa nêu là `s05-08` (13/20). Còn ba chỗ dễ nhầm: `s03-02` (vì sao k = 9), `s06-01` (cận 1/32 của cách nào), `s05-05` (chữ ký cuối không đứng thành một hàng số; xem đề xuất 4).

---

## Đối chiếu với nhận xét lần trước

| # | Đề xuất trước (mã mới) | Trạng thái | Đánh giá |
|---|---|---|---|
| 1 | trang "chia theo giá trị băm" (`s05-13`), sửa chọn nhóm | **làm phần lớn** | Có trang riêng với H26, mặt trang nêu đúng dòng thay *chọn nhóm*, "chi phí không đổi", "cận 1/(2√n) không áp dụng". Mâu thuẫn listing với bảng so sánh đã hết: mạch nay kể "chệch, rồi sửa". Nửa dưới H26 không vẽ phần tử nhỏ nhất của mỗi khoảng, nên vẫn chưa kể được vì sao hết chệch (đề xuất 1) |
| 2 | sai số của bản theo nhóm | **làm, chỗ khác** | Dòng "Cận 1/(2√n) của mạch 4 không áp dụng" ở `s05-13`. `s06-03` chưa sửa với lý do chạm trần, nhưng có cách đổi chữ cùng độ dài (đề xuất 7) |
| 3 | `s01-06` định nghĩa k | **làm đủ** | "phần tử dài ≤ k" |
| 4 | H24 một cơ số, thêm điểm thư | **làm đủ, tốt** | Một cơ số 20, chấm thư 2 000, "gấp 1 600", vùng "băm có thể trùng", và trang đứng trước ý tưởng |
| 5 | `s05-05` ghi SIG theo cột | **làm đủ, tốt hơn đề xuất** | Bảng lưới hai tầng, in đậm và gạch dưới, hàng "chữ ký mạch 4". Còn thiếu hàng số *trả chữ ký* (đề xuất 4) |
| 6 | `s05-15` đổi sang Bài tập 05.6 | **chưa làm** (chờ tác giả) | Bài tập cuối mạch 5 vẫn luyện cải tiến 1 |
| 7 | bỏ trang cài đặt mạch 5; dời trang gcd | **làm nửa đầu** | Trang cài đặt đã gộp vào `s05-04`. Trang gcd vẫn đứng sau chi phí (`s05-08`) |
| 8 | mã giả đủ bước CHUẨN-HÓA, ƯỚC-LƯỢNG-JACCARD | **chưa làm** | Lý do "phải sửa ghi chú trước" hợp lệ, nhưng mục 13 (Đề xuất sửa ghi chú) vẫn chưa ghi đề xuất này, nên tác giả không nhận được yêu cầu |
| 9 | bất biến MINHASH nói cách giữ; bộ nhớ ở chi phí | **làm một phần** | `s05-07` có "bộ nhớ nC + n", "mọi thứ tự". `s04-05` chưa nói cách giữ; `s04-12` vẫn thiếu bộ nhớ nC |
| 10 | trang "Chọn n theo sai số" | **chưa làm** | Lý do P1 không nhất quán: H24 cũng dùng 20⁵, 20⁹ do storyboard tự tính lại (mục 9) |
| 11 | H19 nhãn "giá trị băm"; MOSS "băm đoạn" | **H19 không nhất quán, MOSS chưa làm** | Mục 5 ghi H19 có "giá trị băm", nhưng mô tả hình `s01-10` không có nhãn này. MOSS: lý do "vượt trần" không đúng nếu thay chữ cùng độ dài |

**Chỗ không nhất quán lần trước nêu:** đã sửa cả năm (mục 12.2, 4.2, 11, bảng mạch, mục 0.3).

**Ngân sách:** vẫn 72. Mạch 3 gộp hai trang ý tưởng (−1) rồi thêm trang cài đặt `s03-06` (+1). Mạch 5 gộp trang cài đặt (−1) rồi thêm `s05-13` (+1). Cách đổi này hợp lý cho mạch 5. Ở mạch 3, nó đi ngược quy tắc vòng rút gọn của cải tiến (xem T3).

---

## Mạch truyện cả bài

### Thứ tự các mạch

Thứ tự theo đối tượng (chuỗi → tập → tập mã → chữ ký → quét một lượt → một hàm băm) đúng và nay trơn hơn. Mạch 3 đã đặt tính chất (chọn k) trước ý tưởng. Mạch 5 nay kể đủ một vòng "cải tiến → chạy → thấy chệch → sửa một dòng → so sánh". Đó là đúng tinh thần "cải tiến lặp lại từ ý tưởng" của NT-DSFA-14. Còn hai điểm:

1. **Mạch 5 vẫn đóng bằng bài tập của cải tiến 1** (`s05-15`, Bài tập 05.5), ngay sau ba trang về chia nhóm, tọa độ rỗng và chia theo giá trị. Bài tập 05.6 của ghi chú luyện đúng hai ý mới này.
2. **Mạch 5 dồn ba trang sát trần liền nhau**: `s05-12` (49/50), `s05-13` (29/30), `s05-14` (58/60). Đây là đoạn khó nhất của bài, nhưng không còn chỗ để thêm một chữ. Nếu sửa `s05-13` theo đề xuất 1, cần bớt chữ ở chính trang đó.

### Câu hỏi và đầu ra của từng mạch

- Câu hỏi các mạch 1–4 đúng mục đích. Câu hỏi mạch 5 (`s05-05`, hàng d) vẫn chỉ kiểm cách chạy, chấp nhận được vì nhầm lẫn "khởi tạo 0" đã có trên `s05-04`.
- Đầu ra mạch 5 trong bảng mạch nay khớp mặt trang: chia theo mã hàng thì chệch, chia theo giá trị băm thì không (`s05-12`, `s05-13`).
- Mọi đầu ra khác của bảng mạch đều có trên mặt trang.

### Liên kết giữa các mạch

| Liên kết | Trên mặt trang | Ghi chú |
|---|---|---|
| 1 → 2 | `s01-07` (3/7), lead `s02-00` | — |
| 2 → 3 | `s02-09`, `s03-01` ("gấp chín tài liệu") | — |
| 3 → 4 | `s03-09` ("vẫn tới 10⁵ phép so"), lead `s04-00` | — |
| 4 → 5 | `s04-12`, lead `s05-00` (1,7·10¹⁰ byte) | — |
| 5 → 6 | `s05-14`, H17 | `s06-01` chưa gắn cận 1/32 với cách tính (đề xuất 8) |
| 6 → Bài 06 | H17 "Bài 06: cặp ứng viên", `s06-08` | — |
| mạch 1 ↔ mạch 5 | H19 "cho sẵn (mạch 5)" | Bảng `s05-05` chưa có hàng số cuối để sinh viên thấy đúng ba chữ ký (1, 0), (3, 2), (0, 0) của H19 |

**Ứng dụng** nêu đúng một lần cho mỗi bài toán ở mạch 1 (`s01-08`, `s01-11`). "CRC32" ở `s03-06` là điểm cài đặt, không phải ứng dụng. Đạt.

---

## Kiểm trình tự NT-DSFA-14

| # | Mạch / thuật toán | Bước | Trang | Chỗ lệch |
|---|---|---|---|---|
| T1 | mạch 1 | 1–3 | `s01-06` … `s01-11` | Đúng thứ tự cho cả hai bài toán. Ô "Vai trò" của MOSS ở `s01-08` vẫn ghi mục đích ("tìm đạo văn"), chưa ghi khâu thuật toán đảm nhận |
| T2 | TẠO-TẬP-SHINGLE (chính) | 4–10 | `s02-01` … `s02-10` | Đủ vòng, đúng thứ tự. Ý tưởng chỉ là một câu trên trang listing `s02-05`; chấp nhận được |
| T3 | TẠO-TẬP-MÃ (cải tiến) | 5–8 | `s03-01` … `s03-10` | (a) Thứ tự nay đúng (tính chất `s03-02` trước ý tưởng `s03-03`). (b) **Vòng không rút gọn và dài thêm**: vòng 2 thêm trang cài đặt riêng `s03-06`, trái quy tắc cải tiến chỉ đi ý tưởng, mã giả, độ phức tạp. Hai nội dung của trang đã có nơi khác: g cố định ở `s03-03`, thứ tự chuẩn hóa ở dòng đầu listing `s03-04` và lớp 1 của H8. (c) Mã giả CHUẨN-HÓA-KHOẢNG-TRẮNG vẫn viết bằng lời |
| T4 | CHỮ-KÝ-HOÁN-VỊ (chính) | 6 | `s04-05` | ƯỚC-LƯỢNG-JACCARD là "đếm các i có …", không có vòng lặp |
| T5 | CHỮ-KÝ-HOÁN-VỊ | 8 (bất biến) | `s04-05` | Bất biến ở trang listing, trước chạy tay, không ở bước đánh giá; chưa nói được giữ thế nào |
| T6 | CHỮ-KÝ-HOÁN-VỊ | 8 (chi phí) | `s04-12` | Có tốt nhất, xấu nhất. Thiếu bộ nhớ nC của ma trận chữ ký |
| T7 | TÍNH-CHỮ-KÝ (cải tiến 1) | 4 → 5 | `s05-01`, `s05-02`, `s05-08` | Song ánh là tính chất mà `s05-01`, `s05-02` đã dùng, nhưng điều kiện gcd đến sau chi phí. Storyboard còn ghi `s05-08` là "bước 9 (cải tiến)", trong khi đây là tính chất (bước 4). Thứ tự ý tưởng `s05-01` → tính chất `s05-02` → ý tưởng `s05-03` cũng xen kẽ |
| T8 | TÍNH-CHỮ-KÝ | vòng | `s05-01` … `s05-08` | Cải tiến đi gần đủ vòng (ý tưởng, listing, chạy tay, tính đúng, chi phí). Mục 0.3 nêu lý do: Bài 06, 08–12 dùng tính đúng của nó. Chấp nhận như quyết định có lý do, nhưng đây là lệch so với vòng rút gọn |
| T9 | TÍNH-CHỮ-KÝ-THEO-NHÓM (cải tiến 2) | 6, 8, 9 | `s05-09` … `s05-14` | Vòng rút gọn có thêm chạy tay và tính đúng, hợp lý vì chỗ chệch chỉ thấy được qua chạy tay. Bản chia theo giá trị (`s05-13`) đi đúng vòng rút gọn: ý tưởng, dòng mã giả đổi, chi phí "không đổi". Storyboard ghi `s05-13` là "bước 10", nhưng bước 10 là bài tập; đây là bước 9 |
| T10 | mạch 5 | 10 | `s05-15` | Bài tập cuối mạch không luyện cải tiến 2 |
| T11 | mạch 6, recitation | — | — | Đúng. H18 cho thấy mỗi cải tiến sửa một giới hạn có số |

---

## Đề xuất trình bày

### Ưu tiên 1: những chỗ sinh viên chưa kể lại được

**1. `s05-13`: vẽ phần tử nhỏ nhất của mỗi khoảng (không thêm trang).**
- *Nửa dưới H26, "theo giá trị",* dùng đúng hàm f(r) = (3r + 1) mod 8 của Ví dụ 05.17:
  - một trục giá trị 0..7, cắt ở 4 thành hai khoảng nhãn "nhóm 1: 0–3", "nhóm 2: 4–7";
  - bốn chấm cho bốn phần tử của hợp đặt tại giá trị băm: hàng 5 ở 0 (X), hàng 3 ở 2 (Y), hàng 6 ở 3 (Y), hàng 4 ở 5 (X);
  - chấm nhỏ nhất của mỗi khoảng (hàng 5, hàng 4) khoanh đậm, nhãn "nhỏ nhất: phiếu";
  - bên phải ba nhãn: "đổi f: chấm đổi chỗ", "mỗi phần tử như nhau", "phiếu X: 2/4";
  - dòng nhỏ "lần này: 2/2" cạnh "trung bình: 1/2". Dòng này nối với ý "chỉ kỳ vọng bằng SIM" của `s01-10`.
- *Nửa trên* giữ nguyên ("phiếu: 0", "phiếu: 2/3", "trung bình 1/3"). Thêm một nhãn "nhóm 1 chỉ có Y" để sinh viên thấy chỗ cố định mà chia theo giá trị phá đi.
- *Mặt trang:* thay dòng thứ hai bằng "Phần tử nhỏ nhất mỗi khoảng bốc đều từ cả hợp: tọa độ trùng với xác suất $s$, nên $\mathbb E[\widehat s]=s$." Bỏ "chi phí không đổi" vì hàng TÍNH-CHỮ-KÝ-THEO-NHÓM của `s05-14` đã cho chi phí. Câu mới rút từ bước *một nhóm* trong chứng minh Mệnh đề 05.31. Đo lại; dự kiến khoảng 29/30.
- Lý do của storyboard ("một hàm cố định cho một kết quả cố định") chỉ đúng với *kết quả*. Hình vẽ một lần bốc để cho thấy *cơ chế*, còn nhãn "đổi f: chấm đổi chỗ" nói phần ngẫu nhiên.

**2. `s05-08`: nói vì sao 13/20 ≠ 2/3.**
- Đổi dòng Lưu ý thành "**Lưu ý:** 20 hàm mod 5 chỉ cho 20 trong 120 hoán vị: $S_1,S_4$ trùng $13/20\ne2/3$." (khoảng +6 từ).
- Để giữ trần 50: viết bước 2 thành "$d=\gcd(\alpha,R)$, $d>1$: …" thay "lớn hơn 1" (−2 từ), và chuyển "$\alpha=2$, $R=4$: $f(2)=f(0)$" sang ghi chú diễn giả (H21 của recitation đã vẽ phản ví dụ gộp hàng).
- Câu này cũng giải thích ô "f_i cảm sinh hoán vị đều" của `s05-14` và `s06-03`: song ánh là chưa đủ.

### Ưu tiên 2: trình tự và liên kết

**3. `s05-15`: đổi sang Bài tập 05.6 (không đổi số trang).**
- Mặt trang (khoảng 40/40):
  - "**Câu hỏi (Bài tập 05.6):** ba tập mới và f của tám hàng; (a) chia hàng chẵn/lẻ: kỳ vọng của $S_1,S_3$; (b) $m=2$: chữ ký $S_2$, $S_3$, ước lượng bỏ $\infty$ và đếm $\infty$."
  - "**Lời giải:** (a) chẵn $1/3$, lẻ $0$: trung bình $1/6\ne1/5$."
  - "(b) $(\infty,2,0,\infty)$, $(\infty,2,5,\infty)$; bỏ $\infty$: $1/2=\mathrm{SIM}$; đếm $\infty$: $3/4$."
- Câu (a) cho thấy độ chệch đổi theo cách chia cố định, nối thẳng với `s05-12`. Câu (b) luyện ƯỚC-LƯỢNG-BỎ-VÔ-CỰC.
- Chuyển 05.5 về nhà. Sửa dòng "Đã chữa:" của `s06-07` thành "05.1, 05.2, 05.3, 05.6, 05.16".

**4. `s05-05`: thêm hàng *trả chữ ký*.**
- Hàng cuối bảng lưới ghi (1, 0), (3, 2), (0, 0), (1, 0), đặt trước hàng "chữ ký mạch 4".
- Ba cột đầu đúng là ba chữ ký "cho sẵn (mạch 5)" của H19, nên vòng nối mạch 1 với mạch 5 khép trên mặt trang. Ghi chú diễn giả nêu chỗ nối. Thêm khoảng 2 từ, 31/40.

**5. Dời `s05-08` lên ngay sau `s05-02` (không đổi số trang).**
- Thứ tự mới: `s05-01` ý tưởng, `s05-02` định nghĩa SIG, trang gcd, rồi `s05-03` quét hàng.
- Điều kiện song ánh đứng trước ý tưởng quét hàng và listing, đúng bước 4 trước bước 5–6. Sửa nhãn bước của trang từ "bước 9 (cải tiến)" thành "bước 4 (tính chất)".

**6. Mã giả đủ bước (T3, T4): ghi vào mục 13 trước.**
- Thêm hai hàng vào bảng "Đề xuất sửa ghi chú" (mục 13): Thuật toán 05.8 và 05.14 viết thủ tục con bằng lời. Nếu không ghi ở đây, lý do "chờ tác giả" ở mục 19 không dẫn tới việc gì.
- Bản đề xuất:
  - CHUẨN-HÓA-KHOẢNG-TRẮNG: "D* ← chuỗi rỗng; với mỗi ký tự x của D: nếu x trắng, nối `␣` khi D* chưa kết thúc bằng `␣`; ngược lại nối x; trả D*" (khoảng 7 dòng, cột trái của `s03-04` vẫn ≤ 14 dòng).
  - ƯỚC-LƯỢNG-JACCARD: "t ← 0; với i = 1..n: nếu σ(S)ᵢ = σ(T)ᵢ thì t ← t + 1 ▷ đếm trùng; trả t/n" (cột trái `s04-05` lên 11 dòng).

**7. Đổi chữ cùng độ dài ở hai trang chạm trần.**
- `s01-08`: ô "Vai trò" của MOSS "tìm đạo văn" thành "đạo văn: băm đoạn" (+1 từ, 40/40). Ô nay nói được khâu thuật toán, đúng §1.1 ("băm mọi chuỗi con k ký tự sau một lượt chuẩn hóa").
- `s06-03`: ô Bảo đảm "theo mã: có thể lệch; theo ⌊f(r)/m⌋: không chệch" thành "theo mã: lệch; theo ⌊f(r)/m⌋: không chệch, không cận". Bớt "có thể" và thêm "không cận" nên số đếm giữ 58/60.

**8. `s06-01`: gắn cận 1/32 với cách tính.** Thêm nhãn H17 cạnh thanh chữ ký "n hàm băm: ≤ 1/32" (≤ 5 âm tiết; nhãn hình không vào số đếm). Mặt trang giữ nguyên.

**9. Bất biến và bộ nhớ của CHỮ-KÝ-HOÁN-VỊ.**
- `s04-05`: "**Bất biến:** phần tử đã duyệt không thuộc $S$, vì gặp $u\in S$ là trả ngay; nên …". Nếu vượt 40, chuyển dòng "Đầu vào" phần "$n$ hoán vị lưu tường minh" sang ghi chú diễn giả, vì `s04-12` đã nói chuyện này.
- `s04-12`: đổi nhãn hàng "lưu hoán vị" thành "bộ nhớ" (−1 từ), ô thành $nR+nC$.

### Ưu tiên 3: tùy chọn, trong trần 72

**10. Rút gọn mạch 3 và dùng trang trống cho đồ thị sai số.**
- *Gộp `s03-06` vào `s03-04`* (−1 trang mạch 3):
  - dòng "**Lưu ý:** chuẩn hóa trước khi cắt: cắt trước để lại cửa sổ `␣`." (khoảng 12 từ);
  - chuyển dòng "Vòng lặp chạy $w^*$ … lần; 0 lần khi $\ell^*<k$" sang ghi chú diễn giả, vì `s02-07` đã nêu trường hợp $\ell<k$;
  - "g cố định như CRC32" đã có ở `s03-03`.
  - Mạch 3 còn 10 trang, gần vòng rút gọn hơn.
- *Thêm "Chọn n theo sai số" sau `s04-11`* (+1 trang mạch 4):
  - đồ thị trục n = 4, 16, 64, 256 (lũy thừa của 4), trục dọc độ lệch chuẩn 0..0,25;
  - đường liền cho s = 2/3 qua 0,236; 0,118; 0,059; 0,029; đường đứt cho cận 1/(2√n) qua 0,25; 0,125; 0,0625; 0,031;
  - nhãn "gấp 4 n", "nửa sai số", chấm "n = 256: 0,029", chấm "datasketch: 128";
  - chuyển dòng thay số và "**Trực quan.**" của `s04-11` sang trang này.
  - Mọi số thay thẳng vào Hệ quả 05.19 trên mặt trang `s04-11`. Đây cùng loại phép tính lại như 20⁵, 20⁹ của H24, nên lý do P1 không áp dụng.

### Ngân sách trang (trần 72)

| Thay đổi | Mạch | Chênh |
|---|---|---|
| đề xuất 1–9 (sửa trong trang, đổi bài, dời trang) | 1, 3, 4, 5, 6 | 0 |
| gộp `s03-06` vào `s03-04` (đề xuất 10) | 3 | −1 |
| thêm "Chọn n theo sai số" sau `s04-11` (đề xuất 10) | 4 | +1 |
| **Tổng** | | **72** (mạch 3: 10; mạch 4: 15) |

Nếu không làm đề xuất 10, phần giảng giữ 72 như hiện nay.

---

## Chỗ không nhất quán trong `storyboard-chung.md` và `storyboard-cac-mach.md`

- Mục 2, gạch "Fragment ngoài trang ▶", chỉ liệt kê `s01-05`, `s01-07` rồi ghi "Không trang nào khác dùng fragment". Thế nhưng `s01-10` (H19) nay là hình chồng lớp; mục 0.5 và mục 11 (`STRUCT`) đều đã tính trang này.
- Mục 5, hàng H19, ghi vòng 2 có nhãn "giá trị băm" trên ô chữ ký, nhưng mô tả hình `s01-10` không có nhãn này.
- Mục 11, dòng `CELL6`, còn dẫn ô "Jaccard cao, tài liệu lạ" của `s03-03` (trang nay không còn bảng) và ô "nhóm theo f(r), không theo r" của `s05-14` (ô nay ghi "chệch theo r; không chệch theo f(r)").
- `s05-13` ghi "bước 10 (cải tiến của cải tiến 2)", `s05-08` ghi "bước 9 (cải tiến: điều kiện …)". Hai nhãn bước này sai so với NT-DSFA-14 (T7, T9).
- Mục 19 bác đề xuất MOSS và `s06-03` vì "thêm từ vượt trần", trong khi đổi chữ cùng độ dài vẫn được (đề xuất 7).
- Mục 19 bác mã giả vòng lặp vì "cần tác giả sửa ghi chú trước", nhưng mục 13 không đề xuất sửa ghi chú này.
- Mục 17 còn dòng "gộp `s03-02` với `s03-04` … chưa làm" theo mã vòng 1, nay đã làm ở vòng 2. Mục 18 có nói, nhưng mục 17 nên ghi chú "đã làm ở vòng 2".

---

## Chấm điểm

Vòng này sửa đúng chỗ nặng nhất của lần trước: mạch 5 nay kể được "chia theo mã thì chệch, đổi một dòng thì hết chệch, đổi lại mất cận sai số". Bảng lưới `s05-05`, H24 một cơ số, k định nghĩa ở `s01-06` và thứ tự mạch 3 đều đã ổn.

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" vẫn dưới 9, vì phần kể lại còn hai chỗ "không rút ra được": cơ chế hết chệch ở `s05-13` và lý do 13/20 ở `s05-08`. "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa kể được bước "mỗi tọa độ trùng với xác suất s" của Mệnh đề 05.31. "Mạch dẫn dắt" và "Trực quan hóa" tăng lên 9 nhờ mạch 5 có vòng cải tiến rõ, cùng H24, H26, H27 và các lớp H19. "Từ lý thuyết đến thuật toán" giữ 8,5, vì hai thủ tục con vẫn viết bằng lời, trang gcd đứng sau chi phí và bài tập cuối mạch 5 lệch cải tiến 2.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |
