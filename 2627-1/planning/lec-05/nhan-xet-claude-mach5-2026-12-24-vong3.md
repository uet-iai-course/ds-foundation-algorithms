# Nhận xét của Claude CLI (thay Codex): mạch 5 "Hàm băm thay hoán vị và chia nhóm hàng", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 16 trang (lec05-s05-00, lec05-s05-01, lec05-s05-02, lec05-s05-03, lec05-s05-04, lec05-s05-05, lec05-s05-06, lec05-s05-07, lec05-s05-08, lec05-s05-09, lec05-s05-10, lec05-s05-11, lec05-s05-12, lec05-s05-13, lec05-s05-14, lec05-s05-15).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Hàm băm thay hoán vị và chia nhóm hàng" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 16 trang của phần này, đúng thứ tự trình chiếu (lec05-s05-00, lec05-s05-01, lec05-s05-02, lec05-s05-03, lec05-s05-04, lec05-s05-05, lec05-s05-06, lec05-s05-07, lec05-s05-08, lec05-s05-09, lec05-s05-10, lec05-s05-11, lec05-s05-12, lec05-s05-13, lec05-s05-14, lec05-s05-15), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa lần này của mạch 5 "Hàm băm thay hoán vị và chia nhóm hàng" (lec05-s05-00 … lec05-s05-15)

Tôi đã đọc lần lượt 16 ảnh trong `trang/` và đối chiếu với `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`. Mọi số trên trang tôi đều tính lại tay và đều đúng:
- π₁, π₂ do f₁, f₂ cảm sinh (s05-01).
- Bảng quét ở s05-05: 18 phép so, 12 lần đổi.
- Tỷ lệ 13/20 ở s05-08: đếm theo α = 1…4 được 3 + 2 + 4 + 4.
- Chữ ký (∞, 0), (2, 0), (2, 5) và các ước lượng 1/2, 0, 1/2 ở s05-11.
- Hai cột "trung bình đều" và "trọng số uᵢ" ở s05-12.
- Số liệu kho ở s05-14.
- Bài tập s05-15: f₃ cho 2, 1, 0, 4, 3; 9 phép so, 5 lần đổi; MinHash a, c, b, c.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Mạch 4 tính chữ ký bằng n hoán vị lưu sẵn, mà một hoán vị đã chiếm 1,7·10¹⁰ byte. Mạch này thay mỗi hoán vị bằng một hàm băm hàng fᵢ(r) = (αᵢr + βᵢ) mod R, chỉ cần lưu hai số. Nhờ đó chữ ký tính được bằng một lượt quét theo hàng, mỗi ô giữ giá trị nhỏ hơn (TÍNH-CHỮ-KÝ). Sau đó mạch giảm tiếp từ n phép băm mỗi hàng xuống còn một bằng cách chia hàng thành n nhóm. Chia theo mã hàng thì ước lượng có thể lệch; chia theo giá trị băm thì không chệch.

- Đường đi "hoán vị → hàm băm → chia nhóm theo mã → chia theo giá trị": **rút ra được** từ s05-01, s05-09, s05-12, s05-13.
- Vì sao phải bỏ hoán vị: nay **rút ra được một nửa**. Ô "hoán vị: 1,7·10¹⁰ byte" ở s05-01 cho thấy vấn đề bộ nhớ.
  - **Không rút ra được từ trang chiếu (lec05-s05-01):** vấn đề thứ hai, CHỮ-KÝ-HOÁN-VỊ phải đọc theo π chứ không đọc theo hàng đã lưu, nên không làm được trong một lượt. Trang cũng không nối với điều kiện "một lượt; nhớ O(nC)" của Bài toán 2 (s01-09). Chữ "một lượt: không/có" chỉ xuất hiện ở s05-14.

### 2. Các phương pháp

**(a) Hàm băm hàng cảm sinh hoán vị (s05-01, s05-02)**
- *Ý tưởng:* xếp các hàng theo fᵢ tăng dần thì được một thứ tự. Hàng có fᵢ nhỏ nhất trong cột chính là MinHash theo thứ tự đó.
- *Từng bước:* tính fᵢ cho mọi hàng, xếp tăng dần, rồi trong mỗi cột lấy hàng có giá trị nhỏ nhất. Ô SIG ghi giá trị fᵢ của hàng đó, không ghi tên hàng.
- *Vì sao giải được vấn đề:* f₁, f₂ cho đúng π₁, π₂ của mạch 4 nên ra cùng MinHash. Mỗi hàm chỉ lưu α, β, chọn ngẫu nhiên (nay đã ghi trên trang).
- *Khác trước ở đâu:* thứ tự được tính ra khi cần chứ không lưu thành dãy R số.
- **Không rút ra được từ trang chiếu:**
  - (lec05-s05-01) Công thức cụ thể của f₁ và f₂. Bảng chỉ có cột giá trị 1, 2, 3, 4, 0 và 1, 4, 2, 0, 3. Không có "(r + 1) mod 5" hay "(3r + 1) mod 5", nên sinh viên không biết α, β là bao nhiêu và không tự kiểm được bảng. Chỗ trống này ảnh hưởng tới s05-15, nơi bài tập cho f₃ = (4r + 2) mod 5 và ngầm coi người học đã thấy mẫu.
  - (lec05-s05-08, lec05-s05-14) Có dùng được họ affine hay không. s05-08 nói họ này chỉ cho 20 trong 120 hoán vị và "không đều". s05-14 lại ghi TÍNH-CHỮ-KÝ "không chệch khi fᵢ cảm sinh hoán vị đều". Sinh viên sẽ kết luận cách đang học không bao giờ thỏa điều kiện của chính nó. Không trang nào nói đây là giả thiết lý tưởng, còn họ affine chỉ là xấp xỉ.

**(b) TÍNH-CHỮ-KÝ (s05-03 … s05-07)**
- *Ý tưởng:* min không phụ thuộc thứ tự đọc. Vì vậy chỉ cần đọc mỗi hàng một lần và giữ số nhỏ hơn ở các cột chứa hàng đó.
- *Từng bước:*
  - Đặt mọi ô bằng vô cực.
  - Đọc một hàng, băm n lần được vectơ v.
  - Với mỗi cột chứa hàng và mỗi tọa độ: nếu giá trị mới nhỏ hơn thì ghi đè (CẬP-NHẬT-HÀNG).
  - Đọc hết thì trả ma trận.
- *Vì sao đúng:* sau mỗi hàng, ô bằng min trên các hàng đã đọc (bất biến ở s05-06). Đọc hết thì đúng định nghĩa ở s05-02.
- *Khác CHỮ-KÝ-HOÁN-VỊ:* chạy một lượt theo thứ tự lưu và không lưu hoán vị.
- Kể lại được đầy đủ. Chú thích "Khung: so và đổi; gạch dưới: so, giữ" nay đã có ở s05-05.
- Hai chỗ còn vướng:
  - (lec05-s05-03 và lec05-s05-05) Cùng một ý được vẽ bằng hai ký hiệu khác nhau: s05-03 dùng ô tô vàng "giảm" và viền đứt "so, giữ", s05-05 dùng khung và gạch dưới.
  - (lec05-s05-07) **Không rút ra được từ trang chiếu:** chi phí có thay đổi theo đầu vào không (tốt nhất, xấu nhất), và ví dụ năm hàng tốn bao nhiêu phép.

**(c) TÍNH-CHỮ-KÝ-THEO-NHÓM, chia theo mã hàng (s05-09 … s05-12)**
- *Ý tưởng:* chỉ dùng một hàm băm và chia hàng thành n nhóm liền nhau. Tọa độ i là MinHash của phần tập nằm trong nhóm i.
- *Từng bước:*
  - Đặt mọi ô bằng vô cực.
  - Đọc một hàng: tìm nhóm theo mã hàng, băm một lần, cập nhật đúng một tọa độ ở các cột chứa hàng.
  - Khi ước lượng: bỏ các tọa độ mà cả hai tập đều trống, rồi đếm số tọa độ trùng trên số tọa độ còn lại.
- *Vì sao rẻ hơn:* dòng đầu s05-09 nói rõ băm mỗi hàng n lần thì tới 2⁴⁰ phép băm. Theo nhóm, mỗi hàng chỉ băm một lần.
- *Vì sao lệch:* s05-12 cho thấy kỳ vọng là trung bình đều của Jaccard từng nhóm, còn Jaccard thật là trung bình có trọng số uᵢ. Nay dòng "uᵢ·SIM(S⁽ⁱ⁾, T⁽ⁱ⁾) = |S⁽ⁱ⁾ ∩ T⁽ⁱ⁾|: cộng lại được giao" giải thích được vì sao trung bình có trọng số chính là Jaccard. **Đã rút ra được.**
- **Không rút ra được từ trang chiếu:**
  - (lec05-s05-10) Vì sao phải bỏ tọa độ vô cực. ƯỚC-LƯỢNG-BỎ-VÔ-CỰC vẫn đứng trước vấn đề nó sửa; lý do (cặp S₁, S₄ = {7}) chỉ có ở lượt bấm cuối của s05-11.
  - (lec05-s05-11 → s05-12) ŝ(S₁, S₂) ra 1/2, đúng bằng SIM, rồi sang trang sau kỳ vọng lại là 1/3. Chữ "với f này" là gợi ý duy nhất. Không có dòng nào nói ŝ(S₁, S₂) chỉ nhận 0 hoặc 1/2 (vì tọa độ 1 luôn khác: ∞ so với một số hữu hạn) và trung bình ra 1/3.
  - (lec05-s05-09) "Ba tập mới" vẫn mang tên S₁, S₂, S₃, trùng tên với bốn tập đặc trưng. Sinh viên dễ lẫn S₁ = {a, d} với S₁ = {4, 5, 6}.

**(d) Chia nhóm theo giá trị băm (s05-13)**
- *Ý tưởng:* nhóm là một khoảng giá trị của f chứ không phải một khoảng mã hàng.
- *Từng bước:* giống (c), chỉ đổi dòng chọn nhóm thành ⌊f(r)/m⌋ + 1. Trong mỗi khoảng, chấm có giá trị nhỏ nhất là phiếu.
- *Vì sao không chệch:* f ngẫu nhiên nên các phần tử của hợp rơi vào những giá trị ngẫu nhiên. Mỗi phiếu là một lần bốc đều từ hợp, nên là hàng X với xác suất 2/4. Trang nay ghi rõ "phiếu là X: 2/4" tách khỏi "lần này: 2/2", nên hai nửa hình đã cùng kiểu đại lượng (xác suất). **Rút ra được.**
- *Khác (c):* không còn nhóm nhỏ nào nhận sẵn một phiếu bị lệch, như "nhóm 1 chỉ có Y".
- **Không rút ra được từ trang chiếu (lec05-s05-13):**
  - Vì sao "đổi f" thì phiếu được bốc đều. Hình chỉ có một f; không có lần đổi chỗ nào để thấy được tính đối xứng, như hình đổi chỗ a với c ở s04-09.
  - Vì sao các tọa độ phụ thuộc nhau. Thiếu ý "mỗi phần tử rơi vào đúng một nhóm; số nhóm không rỗng đổi theo f".
  - Giả thiết "f đều trong mọi song ánh" mâu thuẫn với s05-08 mà không có lời giải thích.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| fᵢ(r) = (αᵢr + βᵢ) mod R (s05-01) | αᵢ nhân, βᵢ dịch, mod R gói về 0…R−1; xếp tăng dần ra một thứ tự; α, β ngẫu nhiên | Được dạng tổng quát. **Không rút ra được α, β của f₁, f₂ (lec05-s05-01)** |
| SIG(i,c) = min{fᵢ(r) : M(r,c) = 1}, min∅ = +∞ (s05-02) | (1) giá trị băm của hàng, (2) chỉ xét hàng của cột c; cột rỗng ghi vô cực | Được |
| gcd(αᵢ, R) = 1 ⇔ song ánh (s05-02 phát biểu, s05-08 chứng minh) | Chiều thuận: R chia hết r − r′ mà \|r − r′\| < R nên r = r′. Chiều nghịch: d > 1 thì hàng R/d trùng giá trị với hàng 0 | Được; bước chứng minh đã bổ sung. **Không rút ra được α nào hợp lệ khi R = 2³² (lec05-s05-08)** |
| 13/20 ≠ 2/3 (s05-08) | Tỷ lệ hàm affine mod 5 làm S₁, S₄ trùng, so với Jaccard | **Không rút ra được từ trang chiếu (lec05-s05-08):** 20 hàm nào, 13 đếm ra sao |
| Bất biến trên P (s05-06) | P là các hàng đã đọc; ô luôn là min trên phần đã đọc | Được |
| Bảng chi phí, bộ nhớ nC + n (s05-07) | Khởi tạo nC ô; R′ hàng, mỗi hàng n phép băm; L ô 1, mỗi ô n phép so | Được; tổng nC + nR′ + nL chỉ có ở s05-14 |
| 2⁴⁰ phép băm (s05-09) | n·R = 2⁸·2³² | Được |
| m = R/n; i = ⌊r/m⌋ + 1 (s05-09, s05-10) | Cỡ nhóm; nhóm của hàng | Được |
| \|{i ∈ J : aᵢ = bᵢ}\| / \|J\| (s05-10) | J: các tọa độ có ít nhất một tập không rỗng | Được công thức; lý do chỉ có ở s05-11 |
| Pr[SIG(i,c) = SIG(i,c′)] = SIM(S⁽ⁱ⁾, T⁽ⁱ⁾) (s05-12) | Xác suất trùng ở nhóm i bằng Jaccard của hai phần tập trong nhóm | Được |
| E[ŝ] = (1/\|J\|) Σ SIM(S⁽ⁱ⁾, T⁽ⁱ⁾) (s05-12) | Mỗi nhóm một phiếu ngang giá | Được |
| SIM = Σ (uᵢ/Σⱼuⱼ)·SIM(S⁽ⁱ⁾, T⁽ⁱ⁾) (s05-12) | Tử số cộng lại được giao (dòng uᵢ·SIM = \|∩\|), mẫu số là tổng các hợp nhóm, tức hợp | **Nay được.** Chỉ thiếu chữ "Σuⱼ = \|S ∪ T\|" |
| E[ŝ] = s khi chia theo giá trị (s05-13) | Mỗi phiếu là hàng X với xác suất x/(x+y) | Được kết luận; lý do "bốc đều" chưa có hình |
| Cột kho ở s05-14 | Thay n = 256, R = 2³² | Được một phần. **Không rút ra được L ≈ 5·10¹⁰ (lec05-s05-14)**; dòng hoán vị ghi byte, hai dòng kia ghi phép tính |
| "5 trong 9 phép so đổi giá trị" (s05-15) | 9 = số ô 1, 5 = số lần ghi đè | Được, nhưng s05-05 chưa có dòng mẫu đếm "so / đổi" |

**Chỗ cần sửa trước hết:**
- s05-01: thêm công thức f₁, f₂ và lý do "đọc theo π".
- s05-08: 13/20, giả thiết lý tưởng, α lẻ.
- s05-10 và s05-11: vấn đề phải đứng trước cách sửa.
- s05-11 và s05-12: nói rõ 1/2 chỉ là một lần chạy.
- s05-13: cho thấy "đổi f thì bốc đều" bằng hình.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| s05-01: dải "Vấn đề" (1,7·10¹⁰ byte; 4,4·10¹² với n = 256; đọc nhảy theo π) | **Một phần** | Có ô "hoán vị: 1,7·10¹⁰ byte". Chưa có 4,4·10¹², chưa có "đọc theo π, không một lượt", chưa nối s01-09 |
| s05-01: "α, β chọn ngẫu nhiên" | **Đã làm, tốt** | Ô "fᵢ: α, β ngẫu nhiên" |
| s05-01: nhãn f₁: α = 1, β = 1; f₂: α = 3, β = 1 | Chưa làm | Đây là chỗ hở quan trọng nhất của trang (xem 2a) |
| s05-01: dải f₂ tự điền theo lượt bấm | **Một phần** | Dải đã điền d, a, c, e, b nhưng hiện cùng lúc với dòng "π₂ đã dùng"; trang không có lượt bấm |
| Dòng "song ánh khi gcd(α, R) = 1" | **Đã làm** | Đặt ở s05-02, kèm hệ quả "ô trùng đúng khi MinHash trùng". Tốt |
| s05-03: hai lượt bấm (băm, rồi cập nhật) | Chưa làm | |
| s05-04: viết lại câu lưu ý khởi tạo 0 | **Một phần** | "mọi ô giữ 0, ŝ = 1" rõ hơn trước, nhưng thiếu "thay vì +∞", "vì fᵢ ≥ 0", "với mọi cặp" |
| s05-05: chú thích khung và gạch dưới | **Đã làm, tốt** | Chưa thống nhất ký hiệu với s05-03 |
| s05-05: cột "so / đổi" | Chưa làm | Câu hỏi ở s05-15 vẫn chưa có mẫu |
| Gộp s05-06 với s05-07; cột chạy tay; tốt nhất, xấu nhất, trung bình | Chưa làm | Vẫn lệch NT-DSFA-14 |
| Trang "Cài đặt" | Chưa làm | Vẫn lệch NT-DSFA-14 |
| s05-08: chuyển lên sau s05-02 | Chưa làm | |
| s05-08: bổ sung bước chứng minh | **Đã làm, tốt** | "R chia hết r − r′; \|r − r′\| < R nên r = r′" |
| s05-08: hình va chạm; giải thích 13/20; "α lẻ" | Chưa làm | |
| s05-09: câu dẫn "phiếu các nhóm có ngang giá?"; đổi tên ba tập | Chưa làm | |
| s05-10: hàm con CẬP-NHẬT-NHÓM; chuyển ƯỚC-LƯỢNG-BỎ-VÔ-CỰC | Chưa làm | |
| s05-11: bảng quét từng hàng; dòng tổng; câu nối sang s05-12 | Chưa làm | Có thêm "với f này", là một gợi ý nhẹ |
| s05-12: đổi tên trang | Chưa làm | Vẫn là "Tính đúng" cho một trang chứng tỏ thuật toán lệch |
| s05-12: định nghĩa u; dòng uᵢ·SIM = giao | **Đã làm, tốt** | Mẫu số viết thành Σⱼuⱼ, có dòng "cộng lại được giao" |
| s05-12: hình thanh rộng uᵢ, cao SIMᵢ | Chưa làm | |
| s05-13: hai nửa hình cùng là xác suất | **Đã làm, tốt** | "phiếu là X: 2/4" và "lần này: 2/2" tách bạch |
| s05-13: lần bốc thứ hai với f khác; giả thiết lý tưởng; lý do mất cận | Chưa làm | |
| s05-14: tách cột byte và phép tính; ghi L; tách dòng; cột cận sai số | Chưa làm | |
| s05-15: ẩn lời giải chờ bấm | **Đã làm, tốt** | Bảy lượt, hiện từng hàng |
| s05-15: khung cho lần đổi; ý (b) | Chưa làm | |

**Tóm lại:** khoảng 9 trong 26 đề xuất được làm, trong đó 3 đề xuất chỉ làm một phần. Các sửa đã làm đều đúng chỗ và làm tốt, nổi bật là s05-12 (u và lý do có trọng số), s05-13 (2/4) và s05-15 (ẩn lời giải). Mọi thay đổi về cấu trúc vẫn chưa làm:
- trang Cài đặt;
- chuyển s05-08;
- dòng tốt nhất, xấu nhất, trung bình;
- hàm con và thứ tự "vấn đề trước, cách sửa sau" ở s05-10, s05-11;
- tên trang s05-12.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước chuẩn | Trang hiện tại | Lệch |
|---|---|---|
| Bài toán (vì sao cần cách mới) | Một ô "1,7·10¹⁰ byte" ở s05-01 | **Lệch một phần:** thiếu "đọc theo π, không một lượt" và chưa nối s01-09 |
| Ví dụ | s05-01 dùng lại bốn tập của mạch 4 | Đúng, nhưng thiếu công thức f₁, f₂ |
| Ứng dụng | Đã nêu ở s01-11, không lặp | Đúng quy tắc |
| Tính chất (có chứng minh) | Phát biểu ở s05-02; chứng minh ở **s05-08, sau chi phí** | **Lệch:** chứng minh chen giữa thuật toán chính và cải tiến |
| Ý tưởng | s05-03 | Đúng; chưa có lượt bấm |
| Mã giả có hàm con, có gọi lại | s05-04, CẬP-NHẬT-HÀNG | Đúng |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-05, 8 lượt | Đúng; thiếu dòng đếm so/đổi |
| Cài đặt | **Không có trang** | **Lệch** (mạch 2, 3, 4 đều có: s02-07, s03-06, s04-08) |
| Đánh giá: bất biến | s05-06 | Đúng |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s05-07 | **Lệch:** không có tốt nhất, xấu nhất, trung bình; không có cột chạy tay (s04-12 có) |
| Cải tiến 1 (theo nhóm), vòng rút gọn | Ý tưởng s05-09; mã giả s05-10; ví dụ s05-11; tính chất s05-12; độ phức tạp chỉ ở s05-14 | **Lệch:** thân vòng lặp không tách hàm con; ƯỚC-LƯỢNG-BỎ-VÔ-CỰC đứng trước vấn đề; ví dụ đi theo nhóm, không theo vòng lặp mã giả; s05-10 thiếu dòng "Đầu vào"; tên trang s05-12 sai nội dung |
| Cải tiến 2 (theo giá trị), vòng rút gọn | Ý tưởng và dòng thay thế ở s05-13; độ phức tạp ở s05-14 | Đủ. Lưu ý: dòng thay thế dùng f(r) trước khi mã giả tính v, nên cần ghi "tính v trước, i ← ⌊v/m⌋ + 1" |
| Hiện dần theo lượt bấm | s05-05, s05-11, s05-15 | s05-01, s05-03, s05-13 vẫn hiện một lần |
| Bài tập cuối mạch | s05-15, lời giải đã ẩn | Đúng |
| Không có đoạn mã trên trang | Chỉ có mã giả | Đúng |

---

## Đề xuất theo trang (việc còn lại, theo thứ tự ưu tiên)

**lec05-s05-01: thêm công thức và lý do "một lượt", không thêm trang.**
- Dưới tiêu đề cột bảng, ghi f₁(r) = (r + 1) mod 5 và f₂(r) = (3r + 1) mod 5 (α = 1, β = 1 và α = 3, β = 1).
- Ô trái đổi thành: "hoán vị: 2³² × 4 byte = 1,7·10¹⁰ byte; đọc theo π, không theo hàng". Vẽ năm ô a…e xếp theo thứ tự lưu, mũi tên cong nhảy theo e → a → b → c → d.
- Ô phải: "fᵢ: α, β ngẫu nhiên; đọc theo hàng đã lưu: một lượt (Bài toán 2, s01-09)".
- Cho dải "sắp theo f₂" hiện ở lượt bấm 1 và dòng "π₂ đã dùng" ở lượt 2.

**Gộp lec05-s05-08 vào lec05-s05-02 (bớt một trang). Cả hai trang đều thưa; nhờ vậy tính chất đứng trước ý tưởng.**
- Nửa trên s05-02 giữ định nghĩa SIG. Bỏ dòng "Trực quan. Ô là fᵢ của MinHash" vì trùng với câu cuối s05-01.
- Nửa dưới: "Mệnh đề: song ánh ⇔ gcd(α, R) = 1" kèm hai dòng chứng minh hiện có, cộng một hình hai dải tám ô (R = 8):
  - (2r + 1) mod 8 cho 1, 3, 5, 7, 1, 3, 5, 7. Mũi tên chỉ hàng 0 và hàng 4 cùng rơi vào 1, chú thích "gcd = 2: f(4) = f(0); ô trùng dù MinHash khác".
  - (3r + 1) mod 8 cho 1, 4, 7, 2, 5, 0, 3, 6. Chú thích "gcd = 1: song ánh; dùng lại ở s05-09".
  - Không dùng mod 6, để khỏi lộ Bài tập 05.14 (s07-05).
- Thêm một dòng "R = 2³²: α lẻ".
- Thay câu 13/20 bằng: "α ∈ {1…4}, β ∈ {0…4}: 20 hàm, chỉ 20 trong 120 hoán vị; S₁, S₄ trùng ở 13 hàm (3 + 2 + 4 + 4 theo α), 13/20 ≠ 2/3. **Giả thiết 'hoán vị đều' là lý tưởng; họ affine chỉ xấp xỉ.**" Câu này làm nền cho giả thiết ở s05-13 và cột "Không chệch khi" ở s05-14.

**Trang mới "Cài đặt: điểm cần lưu ý" đặt sau s05-05 (dùng chỗ trống vừa có).** Bảng "Bước | Cần lưu ý", theo mẫu s02-07 và s04-08:
- khởi tạo: +∞ (math.inf, hoặc một số lớn hơn R − 1), không dùng 0. Chuyển câu lưu ý từ s05-04 sang đây và viết đủ: "khởi tạo 0: fᵢ ≥ 0 nên mọi ô giữ 0, mọi cặp ŝ = 1".
- chọn fᵢ: αᵢ, βᵢ ngẫu nhiên, độc lập cho từng i, dùng chung cả kho; α lẻ khi R = 2³².
- băm hàng: αr + β có thể vượt 32 bit, tính bằng số nguyên 64 bit rồi mới lấy mod.
- đầu vào: dạng danh sách K(r); nếu là ma trận đầy đủ thì thêm RC phép đọc (chuyển dòng này từ s05-07).

**lec05-s05-03 và lec05-s05-05: thống nhất ký hiệu, thêm dòng đếm.**
- s05-03 dùng khung đậm cho "so và đổi" và gạch dưới cho "so, giữ", như s05-05. Thêm hai lượt bấm: (1) hiện v = (3, 2); (2) hiện lưới "sau c".
- s05-05 thêm cột hẹp "so/đổi": 4/4, 2/2, 4/2, 6/3, 2/1, tổng 18/12. Số 18 = nL nối sang s05-07; số lần đổi là mẫu cho câu hỏi ở s05-15.

**lec05-s05-07 (không gộp, trang còn chỗ).**
- Thêm cột "Chạy tay (n = 2, C = 4, R′ = 5, L = 9)" với các giá trị 8, 10, 18, tổng 36.
- Thêm dòng: "Số phép so luôn là nL, với mọi thứ tự đọc. Số phép gán từ n × (số cột không rỗng) (tốt nhất: 8) tới nL (xấu nhất: 18); ví dụ: 12."
- Một câu đặt kỳ vọng: "36 > 15 phép kiểm tra ở s04-12; lợi thế chỉ hiện ở cỡ kho: một lượt, không lưu 4,4·10¹² byte."

**lec05-s05-09:**
- Đổi "ba tập mới" thành A = {4, 5, 6}, B = {3, 4, 5}, C = {2, 3, 4}, D = {7}. Sửa theo ở s05-11 … s05-13, s06-02 và s06-05.
- Đổi nhãn "MinHash nhỏ" thành "MinHash của phần tập trong nhóm".
- Câu dẫn cuối trang: "Mỗi nhóm cho một phiếu: các phiếu có ngang giá không?"

**lec05-s05-10:**
- Thêm dòng "Đầu vào" như ở s05-04.
- Tách thân vòng lặp thành hàm con CẬP-NHẬT-NHÓM(SIG, i, v, K) cho cùng dạng với CẬP-NHẬT-HÀNG.
- Ghi một dòng chi phí: "nC + R′ + L; bộ nhớ nC". Như vậy cải tiến có đủ ý tưởng, mã giả và độ phức tạp ngay trong vòng của nó.
- Chuyển ƯỚC-LƯỢNG-BỎ-VÔ-CỰC sang s05-11.

**lec05-s05-11:**
- Đổi bảng sang dạng quét từng hàng, giống s05-05 (r, i, v, K(r), cập nhật):
  - hàng 2, nhóm 1, v = 7: ô của C ← 7;
  - hàng 3, nhóm 1, v = 2: ô của B ← 2; ô của C 7 → 2;
  - hàng 4, nhóm 2, v = 5: A, B, C ← 5;
  - hàng 5, nhóm 2, v = 0: A, B ← 0;
  - hàng 6, nhóm 2, v = 3: A giữ 0.
- Dòng tổng: 5 phép băm, 9 phép so, 8 lần đổi; tổng nC + R′ + L = 20, so với 34 nếu dùng TÍNH-CHỮ-KÝ với n = 2.
- Đảo hai lượt bấm cuối: lượt 4 là cặp A, D: "đếm ∞ = ∞ cho 1/2, mà SIM = 0". Lượt 5 hiện ƯỚC-LƯỢNG-BỎ-VÔ-CỰC (chuyển từ s05-10), rồi ba ước lượng 1/2, 0, 1/2.
- Câu nối: "ŝ(A, B) = 1/2 chỉ là một lần; tọa độ 1 luôn khác (∞ so với 2), nên ŝ chỉ là 0 hoặc 1/2. Trung bình theo f là bao nhiêu?"

**lec05-s05-12:**
- Đổi tên thành "Tính chất: chia theo mã hàng có thể lệch".
- Thêm "Σⱼuⱼ = |S ∪ T|" vào dòng định nghĩa uᵢ.
- Nếu còn chỗ, thay bảng ba dòng bằng hình thanh cho cặp A, B, giữ một dòng bảng làm số liệu:
  - nhóm 1: thanh rộng 1, cao 0; nhóm 2: thanh rộng 3, cao 2/3;
  - SIM là diện tích chia tổng bề rộng: 2/4;
  - E[ŝ] là trung bình chiều cao, không tính bề rộng: 1/3;
  - chú thích: "nhóm nhỏ được một phiếu ngang nhóm lớn".

**lec05-s05-13:**
- Thêm một lượt bấm "đổi f": đổi giá trị của hàng 5 (X) với hàng 3 (Y), tức hàng 3 ở 0 và hàng 5 ở 2. Phiếu nhóm 1 thành Y, ŝ = 1/2. Chú thích "đổi chỗ X ↔ Y: mỗi phần tử hợp đứng đầu khoảng như nhau", cùng lối lập luận với s04-09.
- Sửa dòng giả thiết thành: "Giả thiết lý tưởng: f đều trên mọi song ánh (họ affine chỉ xấp xỉ, s05-02)".
- Bổ sung lý do mất cận: "mỗi phần tử rơi vào đúng một nhóm nên các phiếu ràng buộc nhau; số nhóm không rỗng đổi theo f".

**lec05-s05-14:**
- Tách cột "Kho" thành "Bộ nhớ" và "Phép tính".
  - Hoán vị: 4,4·10¹² byte; tới nRC ≈ 1,1·10¹⁸ phép kiểm tra. Đây là con số so sánh còn thiếu.
  - Hai cách theo hàm băm: bộ nhớ khoảng nC số.
- Ghi dưới bảng: "L ≤ 10⁶ × 49 992 ≈ 5·10¹⁰".
- Tách dòng theo nhóm thành hai dòng: theo mã hàng và theo giá trị.
- Thêm cột "cận sai số 1/(2√n)": có, có, không áp dụng.

**lec05-s05-15:**
- Đóng khung ô đổi giá trị như ở s05-05, để thấy được "5 trong 9".
- Thêm ý (b): ŝ(S₁, S₄) với n = 3. Chữ ký là (1, 0, 2) và (1, 0, 0), cho ŝ = 2/3 = SIM. Kết quả trùng với Bài tập 05.3 (π₃ ở s04-13). Không cần thêm trang.

### Ngân sách trang (NT-DSFA-16)

- **Gộp** s05-08 vào s05-02: bớt 1 trang.
- **Thêm** trang "Cài đặt" sau s05-05: thêm 1 trang.
- Mọi việc khác đều sửa tại chỗ hoặc chuyển chỗ trong cùng mạch: chuyển ƯỚC-LƯỢNG-BỎ-VÔ-CỰC sang s05-11, thêm cột và dòng ở s05-05, s05-07, s05-14, thêm lượt bấm ở s05-01, s05-03, s05-13.
- Mạch 5 vẫn 16 trang; phần giảng vẫn 72 trang, đúng trần.

---

## Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** vẫn dưới 9, vì mục Kể lại còn chỗ hở:
  - s05-01: thiếu công thức f₁, f₂ và lý do "một lượt";
  - s05-10: lý do bỏ vô cực đứng sau cách sửa;
  - s05-13: chưa có hình "đổi f";
  - s05-08 với s05-14: giả thiết "đều" mâu thuẫn mà không có lời giải thích.
- **Liên kết ví dụ–toán** dưới 9 vì ý 3 còn hở ở s05-08 (13/20) và s05-14 (L).

So với lần trước:
- Ý đồ tăng nhờ ô 1,7·10¹⁰ byte ở s05-01.
- Hiểu trực quan, Liên kết ví dụ–toán, Cân bằng trực giác–chứng minh tăng nhờ s05-12 (u và lý do có trọng số), s05-13 (2/4) và bước chứng minh ở s05-08.
- Mạch dẫn dắt tăng nhẹ nhờ điều kiện song ánh được phát biểu sớm ở s05-02 và lời giải s05-15 đã ẩn.
- Trực quan hóa và Từ lý thuyết đến thuật toán giữ nguyên, vì chưa có hình mới và chưa có trang Cài đặt.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
