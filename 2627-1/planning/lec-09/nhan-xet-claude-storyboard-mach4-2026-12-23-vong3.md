# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `a46d209` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Rà soát lần 3: storyboard mạch 4 "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM" (Bài 09)

Trong báo cáo, mã trang viết gọn: `s04-xx` là `lec09-s04-xx`. Tôi đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` (§0–§5) và ghi chú §1.3, §4, "Đọc thêm".

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên học phần này lần đầu và chỉ đọc mục "Mặt trang" cùng phần mô tả hình của 13 trang.*

### 1. Ý đồ của phần này

Phần này đếm số bit 1 trong $k$ vị trí cuối của một dòng bit. `s04-01` cho thấy một thuật toán tất định giữ ít hơn $N$ bit sẽ trả sai trên một dòng nào đó, nên muốn nhớ ít hơn thì phải chấp nhận sai số. DGIM giữ "vài chục thùng thay cho cả cửa sổ" và sai không quá một nửa đáp số (`s04-00`). Mạch đi theo thứ tự: chứng minh không đếm đúng gọn được, nhóm bit 1 thành thùng, sáu quy tắc, mã giả, chạy tay cập nhật và truy vấn, cài đặt, tính đúng, chi phí, cận sai số, bài tập.

- **Không rút ra được từ trang chiếu (`s04-00`, `s04-01`, `s04-09`):** "$N$ bit" lớn cỡ nào, và vì sao đáng bận tâm. Con số $N=10^9$ chỉ có ở tiêu đề một cột bảng của `s04-09`, còn 125 MB không có trên trang nào của mạch. Đến `s04-09` sinh viên có "2 130 bit" nhưng không có gì để so. Chỗ này giữ nguyên từ vòng 2.
- **Không rút ra được từ trang chiếu (`s04-01`):** $N$ là gì. Dòng "Nhắc lại" chỉ nhắc $y_k$, và vẫn viết "bit 1 trong…" (thiếu chữ "số").

### 2. Từng phương pháp

**(a) Lập luận "nhiều cửa sổ hơn trạng thái" (`s04-01`, H11)**
- *Ý tưởng:* có $2^N$ cửa sổ nhưng ít hơn $2^N$ trạng thái, nên có hai cửa sổ khác nhau chung một trạng thái.
- *Các bước:* tôi tự đếm bit 1 (đúng việc trang giao, vì hình đã bỏ nhãn đếm). `1001` và `0101` đều có 2 bit 1 và chung σ. Thêm một bit 0, chỗ khác nhau ở $\nu=3$ bị đẩy ra mép trái. Hai cửa sổ thành `0010` (1 bit 1) và `1010` (2 bit 1). Nhờ tự đếm, tôi thấy vì sao phải đẩy: lúc đầu hai đáp số bằng nhau.
- *Vì sao giải được vấn đề:* lập luận cho biết phải chấp nhận sai, và mở đường cho DGIM.
- **Hiểu sai mới (`s04-01`, H11):** hộp "vẫn chung σ", đọc từng chữ, nghĩa là trạng thái không đổi, vẫn là σ. Thực ra hai dòng cùng chuyển sang **một trạng thái mới**, vì phép cập nhật chỉ phụ thuộc trạng thái và bit mới. Sinh viên có thể kết luận nhầm rằng thuật toán bỏ qua bit 0. Cụm "vẫn chung σ" do nhận xét lần trước đề xuất; nay thấy nên đổi.
- **Không rút ra được từ trang chiếu (`s04-01`):** câu kết "thuật toán trả cùng một số, nên một bên sai". Dòng khẳng định dừng ở "đáp số lệch 1".

**(b) Nhóm bit 1 thành thùng (`s04-02`, `s04-03`, H12)**
- *Ý tưởng:* gom các bit 1 thành các nhóm liên tiếp. Mỗi nhóm chỉ nhớ (cỡ, mốc phải), và nhóm càng cũ càng lớn.
- *Các bước:* cỡ là số bit 1, không phải số ô. Khung (2, r−4) phủ 4 ô nhưng chỉ có 2 bit 1, và trang nay nói đúng ý này. Đi về quá khứ, cỡ là 1, 1, 2, 4, 4, 8. Nhờ nhãn "+6 bit 1", tôi đếm được khung cỡ 8. Truy vấn cắt ngang tối đa một thùng. Sáu quy tắc giữ cho biểu diễn hợp lệ.
- **Không rút ra được từ trang chiếu (`s04-02`):** vì sao cách nhóm này *giải được vấn đề*. Có hai lý do:
  - Cỡ gấp đôi dần nên chỉ có khoảng $\log_2N$ cỡ, tức ít thùng.
  - Chỉ thùng bị cắt phải đoán; các thùng mới hơn được cộng đủ.

  Trang ý tưởng chỉ nói cách làm. Lý do thứ hai mãi đến `s04-10` mới có.
- **Không rút ra được từ trang chiếu (`s04-03`):**
  - Mỗi quy tắc dùng để làm gì.
  - Điều kiện "mốc phải nằm trong cửa sổ" của Định nghĩa 09.30 không có trên trang. Vì vậy *xóa thùng hết hạn* ở listing không gắn với quy tắc nào.
- *Khác lời giải trước:* đếm đúng giữ từng bit của "cả cửa sổ" (lead `s04-00`), còn DGIM giữ các cặp số.

**(c) CẬP-NHẬT-DGIM (`s04-04`, `s04-05`, H13)**
- *Ý tưởng:* như cộng 1 vào số nhị phân: một cỡ có ba thùng thì "nhớ" lên cỡ gấp đôi.
- *Các bước:*
  1. Tăng $r$.
  2. Nếu thùng cũ nhất có mốc đã rời cửa sổ thì xóa nó.
  3. Nếu bit là 1 thì thêm thùng (1, r).
  4. Trong khi một cỡ có ba thùng, thay hai thùng cũ nhất *trong ba* bằng một thùng cỡ gấp đôi, rồi lên cỡ kế tiếp. Dòng "trong ba" nay đã có.

  Trên hình: thêm (1, r+1), có ba thùng cỡ 1, gộp hai thùng cũ nhất thành (2, r−1), còn hai thùng cỡ 2 thì dừng.
- **Không rút ra được từ trang chiếu:**
  - `s04-05`: vì sao gộp hai thùng *cũ nhất*. Lời giải chỉ nêu kết luận "phá quy tắc 6". Trang không cho thấy (2, r+1) sẽ mới hơn (1, r−2).
  - `s04-05`: phép "nhớ nhị phân" có câu ở `s04-04` nhưng không có hình ảnh. Không chỗ nào hiện số thùng mỗi cỡ 1, 2, 1, 2 → 1, 2, 1, **3** → 1, 2, **2**, 1.
  - `s04-04`, `s04-05`, `s04-07`, `s04-12`: *xóa thùng hết hạn* trông ra sao và xảy ra khi nào. Trong cả mạch, bước này chưa lần nào xóa thật.
- **Chỗ hình gây rối (`s04-05`, H13):** fragment chỉ thêm, không ẩn (§2 storyboard chung). Khi hiện hết, chip lớp 1 (1, r−2), (1, r−1) vẫn nằm cạnh chip lớp 2 (2, r−1). Hình cuối trộn trạng thái trước và sau. Cả hình chồng khi đó có khoảng 6 số cỡ, 7 chip và 4 nhãn bước.

**(d) TRUY-VẤN-DGIM (`s04-06`, H14)**
- *Ý tưởng:* cộng đủ các thùng mới hơn thùng biên, cộng một nửa thùng biên.
- *Các bước:* thùng biên là thùng cũ nhất có mốc ≥ r−9, ở đây là (4, r−8). $T=2+1+1=4$, nên ước lượng là $4+2=6$. Thuật toán chỉ biết mốc phải của thùng biên, các ô bên trong là "không biết". Đáp số thật là 5, đoán thừa 1. Phần "vì sao phải đoán" nay kể được.
- **Không rút ra được từ trang chiếu (`s04-06`):** vì sao đoán *một nửa*. Thùng biên còn từ 1 tới 4 bit 1 trong đoạn hỏi; đoán 2 thì lệch không quá 2 ở cả hai phía. Ý này chỉ ló ra ở `s04-10` ("thừa nhất khi π = 1, thiếu nhất khi π = 2^μ"), ba trang sau.
- **Chỗ mơ hồ (`s04-06`):** việc "chỉ thùng biên trước khi bấm" cần lớp 0 có sáu khung và cỡ của chúng. Đặc tả lớp 0 chỉ ghi "dải bit, vạch k = 10", và cũng không nói chip (4, r−8) ở lớp nào. Nếu chip ở lớp 0 thì lộ đáp án.

**(e) Tính đúng (`s04-08`)**
- *Kể lại được:* bất biến "cỡ dưới $2^\chi$ có một hay hai thùng, cỡ $2^\chi$ có một tới ba"; khởi tạo sau *thêm thùng*; mỗi lượt gộp làm cỡ $2^\chi$ còn một thùng và cỡ $2^{\chi+1}$ thêm một; dừng khi cỡ $2^\chi$ còn tối đa hai.
- **Không rút ra được từ trang chiếu (`s04-08`):**
  - Vì sao cỡ $2^{\chi+1}$ sau khi thêm một vẫn không quá ba. Thiếu vế "cỡ lớn hơn chưa đổi", tức trước đó cỡ này có một hay hai thùng.
  - Vì sao *xóa thùng hết hạn* không phá quy tắc 4. Định lý nói "sau CẬP-NHẬT-DGIM", nhưng trang chỉ chứng minh vòng gộp.
  - Sáu quy tắc là bất biến qua các bit, còn $\mathcal I_\chi$ là bất biến của vòng gộp. Phân biệt này chỉ có ở "Mục đích".

**(f) Chi phí (`s04-09`)**: trang không đổi so với vòng 2.
- *Kể lại được:* 60 thùng, 35 bit mỗi thùng, 2 130 bit tính cả $r\bmod N$; bit 0 tốn $O(1)$; gộp xấu nhất 30 lượt, khấu hao 1 lượt.
- **Không rút ra được từ trang chiếu (`s04-09`):**
  - Vì sao chỉ có $\lfloor\log_2N\rfloor+1$ cỡ.
  - 2 130 bit nhỏ hơn 125 MB bao nhiêu lần.
  - Hàng "bit 0" là trường hợp tốt nhất (trang không gọi tên).
  - Khấu hao khác trung bình ở đâu.

**(g) Cận sai số (`s04-10`, `s04-11`, H15)**
- *Kể lại được đầy đủ:* phía mới hơn thùng biên có đủ mọi cỡ nhỏ hơn, nên chứa ít nhất $2^\mu-1$ bit 1. Thùng biên góp ít nhất 1 bit 1, nên đáp số ≥ $2^\mu$. Phần đoán lệch không quá $2^{\mu-1}$, tức không quá một nửa đáp số. Ví dụ $k=10$: sai 1.
- *Khác Flajolet–Martin:* trang nay ghi "Tất định; mọi dòng", nên sinh viên phân biệt được với bảo đảm xác suất của mạch 2.
- **Không rút ra được từ trang chiếu (`s04-10`, `s04-11`):** muốn sai ít hơn 50% thì làm gì. Không trang nào nhắc cải tiến.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| "$2^N$ cửa sổ", "$<2^N$ trạng thái" (`s04-01`) | Số cửa sổ có thể gặp nhiều hơn số trạng thái, nên có hai cửa sổ chung một trạng thái. | Đủ. Hộp "vẫn chung σ" làm sai nghĩa bước sau. |
| $\widehat y_k=T+\lvert b^*\rvert/2$ (`s04-06`) | (1) cộng đủ cỡ các thùng mới hơn thùng biên. (2) Thùng biên chỉ biết mốc phải, nên tính một nửa. | Lý do của "một nửa". **Không rút ra được từ trang chiếu (`s04-06`).** |
| $\tfrac12y_k\le\widehat y_k\le\tfrac32y_k$ (`s04-10`) | Với mọi dòng và mọi $k\le N$, ước lượng lệch không quá một nửa đáp số thật. | Đủ. |
| $y_k=T+\pi$, $\widehat y_k=T+2^{\mu-1}$ (`s04-11`) | Đáp số thật gồm phần cộng đủ và π bit 1 của thùng biên còn trong đoạn hỏi. Ước lượng thay π bằng nửa cỡ thùng biên. | Đủ. |
| $T\ge2^\mu-1$, $\pi\ge1$, $\lvert\widehat y_k-y_k\rvert\le2^{\mu-1}\le\tfrac12y_k$ (`s04-11`) | Quy tắc 4 và 6: phía mới hơn có đủ các cỡ $1,\ldots,2^{\mu-1}$. Quy tắc 1: mốc phải là bit 1. Sai không vượt nửa thùng biên, và nửa thùng biên không vượt nửa đáp số. | Đủ. |
| $2(\lfloor\log_2N\rfloor+1)$ thùng (`s04-09`) | Mỗi cỡ tối đa hai thùng, nhân với số cỡ. | Vì sao cỡ lớn nhất ≤ $N$. **Không rút ra được từ trang chiếu (`s04-09`).** |
| $\lceil\log_2N\rceil+\lceil\log_2(\lfloor\log_2N\rfloor+1)\rceil$ (`s04-09`) | Số bit cho mốc lưu theo modulo $N$, cộng số bit cho số mũ của cỡ. | Đủ. |
| $60\cdot35+30=2\,130$ (`s04-09`) | Bộ nhớ các thùng cộng bộ nhớ của $r\bmod N$. | Thiếu phép so với 125 MB. |
| Bất biến $\mathcal I_\chi$ (`s04-08`) | Các cỡ đã xét đều ổn; cỡ đang xét được phép tạm có ba thùng. | Thiếu "cỡ lớn hơn chưa đổi". **Không rút ra được từ trang chiếu (`s04-08`).** |

**Chỗ cần sửa trước hết:**
1. Hai lý do "ít thùng, chỉ đoán một thùng" ở trang ý tưởng (`s04-02`).
2. Hộp "vẫn chung σ" và câu kết "một bên sai" (`s04-01`).
3. Con số để so: 125 MB và $N=10^9$ (`s04-00` hoặc `s04-01`, và `s04-09`).
4. Lý do "một nửa" (`s04-06`).
5. Lý do cỡ lớn nhất ≤ $N$ (`s04-09`).
6. Vế "cỡ lớn hơn chưa đổi" và bước xóa (`s04-08`).
7. Phép nhớ nhị phân thành thứ nhìn được, và sửa lỗi chồng chip của H13 (`s04-05`).

---

## Đề xuất lần trước đã thực hiện ra sao

| Đề xuất vòng 2 | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| "Cỡ là số bit 1, không phải số ô" | `s04-02` | **đã làm tốt** | "cỡ đếm bit 1, không đếm ô" lên mặt trang. Việc của sinh viên đổi thành "khung (2, r−4) phủ mấy ô, có mấy bit 1?", đánh đúng chỗ hay hiểu sai. |
| Hai lý do "ít thùng, sai ít" | `s04-02` | **chưa** | Không ghi lý do. Đây là chỗ hổng lớn nhất của bước ý tưởng. |
| Bỏ "6 cặp thay 25 bit"; nhãn "+6 bit 1"; bỏ nhãn "r" | `s04-02`, H12 | **đã làm tốt** | |
| Tiêu đề tiếng Việt; định nghĩa "biểu diễn DGIM"; $\lvert b\rvert$ | `s04-03` | **đã làm**, còn lỗi nhỏ | Thiếu điều kiện "mốc phải trong cửa sổ". Ngoặc lồng hai lần: "thùng (cỡ, mốc) $(\lvert b\rvert,\tau)$". |
| Dòng nối sang gộp | `s04-03` | chưa | Dòng đầu `s04-04` đã làm thay phần lớn; chấp nhận được. |
| "trong ba" ở dòng gộp | `s04-04` | **đã làm tốt** | Còn "mốc của thùng mới hơn" (nên ghi "mới hơn trong hai", vì trong ba thùng có hai thùng mới hơn thùng cũ nhất). |
| Bảng số thùng mỗi cỡ theo lượt | `s04-05` | **chưa** | Không ghi lý do. |
| Câu hỏi nêu hai lựa chọn | `s04-05` | **đã làm** | |
| Lời giải có cặp cụ thể (1, r−2) cũ hơn (2, r+1) | `s04-05` | chưa | |
| Chuyển ô mới và "thêm thùng" sang lớp 1 | H13 | **đã làm** | Lỗi chồng chip cũ và mới vẫn còn (xem trên). |
| H14 bốn lớp, "không biết", rồi bit thật | `s04-06` | **đã làm tốt** | Sinh viên thấy được khoảng cách giữa cái thuật toán biết và cái thật xảy ra. |
| Gộp dòng "Thật" vào "Trực quan." | `s04-06` | **đã làm** | §4 storyboard chung vẫn ghi "Trực quan. Chỉ thùng biên bị đoán.", nên hai tệp vẫn lệch nhau. |
| Chỉ giữ chip (4, r−8) | H14 | đã làm | Chưa nói chip ở lớp nào, và lớp 0 có khung không. |
| Gộp điểm cài đặt 3, 4 | `s04-07` | **đã làm** | |
| Ví dụ thùng hết hạn trên dòng bit của $\mathrm a$ | `s04-07` | không làm, có lý do | Lý do (giữ trung vị phần giảng 30) hợp lệ. Nhưng *xóa thùng hết hạn* vẫn chưa chạy thật lần nào. Có cách ít chữ hơn ở dưới. |
| Bất biến đủ vế; duy trì; kết thúc; xóa | `s04-08` | **một phần** | "Duy trì" đã nêu bước chuyển. Thiếu "cỡ lớn hơn chưa đổi", thiếu bước xóa, thiếu "kết thúc cho quy tắc 4". Hàng Định lý 09.32 ở §4 chung hứa "xóa, thêm, …" nhưng mặt trang không có xóa. |
| Lý do số cỡ; so 125 MB; "tốt nhất"; khấu hao khác trung bình | `s04-09` | **chưa, cả bốn** | Trang giữ nguyên, không ghi lý do. |
| Đổi thứ tự khâu đánh giá | `s04-08`…`s04-11` | chưa | Không ghi lý do. Nếu giữ thứ tự hiện tại thì phải thêm lý do cận số thùng ngay ở `s04-09`. |
| Dòng cầu sang cải tiến | `s04-11` | chưa | Không ghi lý do. |
| "Tất định" ở định lý | `s04-10` | **đã làm** | |
| Thay "hậu tố" ở §4 chung | chung §4 | chưa | Hàng `s04-11` vẫn ghi "phần của $b^*$ trong hậu tố". |
| Bảng số thùng cho bài tập | `s04-12` | chưa | Phụ thuộc đề xuất của `s04-05`. |

**Tóm lại:** vòng này sửa tốt các chỗ *hình và chữ dễ hiểu sai*: cỡ là số bit 1, "trong ba", H14 "không biết", H11 bỏ nhãn lộ đáp số, tiêu đề tiếng Việt, "tất định". Các đề xuất về *lý do* thì gần như chưa đụng tới: vì sao ít thùng, vì sao một nửa, vì sao cỡ ≤ N, so với 125 MB. Đó vẫn là những chỗ sinh viên kẹt khi kể lại. Ba nhóm đề xuất (`s04-05` bảng nhớ, `s04-09`, thứ tự và cải tiến) bị bỏ qua mà không có dòng nào ở "Quyết định".

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-11`…`s01-13`) | đúng; ứng dụng chỉ nêu một lần ở mạch 1 | Mạch 4 không nhắc $N$ và cái giá 125 MB. Đây không phải nhắc lại ứng dụng mà là động cơ của mạch; bảng mạch ghi nó là "đầu vào" nhưng không trang nào chở. |
| Tính chất, có chứng minh | `s04-01` | có, hình chở chứng minh | Nhãn "vẫn chung σ" sai nghĩa; thiếu câu kết. |
| Ý tưởng | `s04-02`, dòng đầu `s04-04` | đúng chỗ | Mới có "làm gì", chưa có "vì sao đạt mục tiêu". |
| Định nghĩa (chen giữa ý tưởng và mã giả) | `s04-03` | hợp lý | Thiếu "mốc phải trong cửa sổ". |
| Mã giả đủ bước, hàm con có tên, có gọi | `s04-04` | đạt | Việc "chỉ dòng làm vòng gộp dừng" chưa có đáp án dự kiến. Hai dòng đều có thể là đáp án: "thay hai thùng…" (bớt một thùng mỗi lượt) và "χ ← χ+1". |
| Chạy tay ngay sau, hiện dần | `s04-05`, `s04-06` | đạt | *Xóa thùng hết hạn* không lần nào chạy thật. H13 hiện dần nhưng không ẩn được chip cũ. |
| Cài đặt, không mã | `s04-07` | đạt | |
| Đánh giá: bất biến và cách giữ | `s04-08` | gần đạt | Thiếu một vế bất biến và bước xóa. |
| Đánh giá: thời gian, bộ nhớ | `s04-09` | đạt về số | Thiếu lý do của cận số thùng; số đứng trước lập luận nó cần (lập luận ở `s04-11`). |
| Đánh giá: tốt nhất, xấu nhất, trung bình | `s04-09`, `s04-10` | gần đạt | Tốt nhất (bit 0) có trên bảng nhưng không gọi tên. Trung bình không có, và khấu hao chưa tách khỏi trung bình. Sai số có đủ hai phía xấu nhất. |
| Cải tiến, đi lại từ ý tưởng | không có | **lệch** | Bước 9 bị bỏ ("Bước 4–8 và 10"). Mạch 5 đổi mô hình cửa sổ, không đi lại từ ý tưởng DGIM. Cải tiến trực tiếp ($\omega$ thùng mỗi cỡ, Nhận xét 09.41) không được nhắc ở đâu, và lý do bỏ chưa ghi ở mục 12 chung. |
| Bài tập cuối mạch | `s04-12` | đạt | Đề trên mặt trang thiếu "không thùng nào hết hạn"; ghi chú có câu này. |

---

## Vấn đề và đề xuất theo trang

Không đề xuất nào thêm trang. Mạch giữ 13 trang, phần giảng giữ 72/72. Số đếm dưới đây là ước lượng của tôi, cần đo lại bằng `deck_lint.py`.

### Ưu tiên 1: để sinh viên kể lại được ý đồ và ý tưởng

**`s04-02`: nói vì sao (hiện khoảng 29/30)**
- Giữ dòng 1.
- Thay dòng 2 bằng: "Cỡ gấp đôi: chỉ khoảng $\log_2N$ cỡ; truy vấn chỉ đoán thùng bị cắt." (khoảng 13 token, tương đương dòng cũ).
- Dãy "1, 1, 2, 4, 4, 8" đã đọc được trên hàng chip của H12, nên bỏ khỏi chữ không mất gì.
- Sửa §5 chung, cột khẳng định của H12, cho khớp. Đừng dùng "tăng dần": dãy có hai số bằng nhau, nên phải nói "không giảm".

**`s04-01`: sửa nhãn sai nghĩa, thêm câu kết (hiện khoảng 30/30)**
- H11: đổi "vẫn chung σ" thành "chung σ′" (hộp thứ hai là trạng thái mới, chung cho cả hai dòng).
- H11: thêm nhãn "cùng đáp số" (3 âm tiết) ở mũi tên ra từ hộp σ′. Hình còn 7 nhãn và chở luôn câu kết "trả cùng một số".
- Dòng khẳng định: "Chung trạng thái, đáp số thật lệch 1: một bên sai." Mũi tên "thêm bit 0" đã có trên hình nên bỏ khỏi chữ.
- "Nhắc lại": "$y_k$: **số** bit 1 trong $k$ vị trí cuối." Thêm 1 token, bù bằng cụm "thêm bit 0" vừa bỏ.

**`s04-00` và `s04-09`: đưa con số để so vào mạch**
- Lead của `s04-00` (không tính số đếm): "Đếm đúng cần 125 MB; vài chục thùng đủ, sai không quá nửa." Cần đo lại trần 16 âm tiết. Nếu vượt, giữ lead cũ và đặt "đếm đúng: 125 MB" ở ô bộ nhớ của `s04-09`.
- `s04-09`, ô $N=10^9$ của hàng bộ nhớ: "2 130 bit ≈ 266 byte; đếm đúng 125 MB". Phép tính: $10^9/2\,130\approx4{,}7\cdot10^5$ lần, khớp nhãn "≈ 469 nghìn lần" của H18 ở `s06-01`.

**`s04-06`: lý do "một nửa"**
- H14 lớp 1: thêm nhãn "1 tới 4 bit" (4 âm tiết) cạnh nhãn "không biết", trên phần thùng biên nằm trong đoạn hỏi. Hình còn 6 nhãn. Sinh viên thấy: thuật toán biết thùng biên còn từ 1 tới 4 bit 1 trong đoạn, nên đoán 2 thì lệch không quá 2 ở cả hai phía.
- Ghi rõ trong đặc tả:
  - lớp 0 có sáu khung cùng số cỡ, nhưng chưa có chip;
  - chip (4, r−8) hiện ở lớp 1.

  Như vậy sinh viên làm được việc "chỉ thùng biên trước khi bấm" mà không bị lộ đáp án.
- Đưa "thật 5" vào dòng thay số hiển thị (không tính số đếm): $T=2+1+1=4,\ \widehat y_{10}=6,\ y_{10}=5$. Dòng "Trực quan." rút còn "Chỉ biết mốc phải của $b^*$: đoán nửa, thừa 1."

**`s04-09`: lý do cận và gọi tên trường hợp**
- Hàng "số thùng": thêm "(quy tắc 4, 6: cỡ lớn nhất ≤ $N$)".
- "bit 0" đổi thành "bit 0 (tốt nhất)".
- Dòng khấu hao: thêm "cận cho mọi dòng, không phải trung bình".
- Nếu vượt trần 40, bỏ cụm "(mốc, mũ của cỡ)" ở hàng 2; ý này đã có ở `s04-07`.

**`s04-08`: đủ vế bất biến và bước xóa (trần 50)**
- "**Định lý.** Sau CẬP-NHẬT-DGIM, sáu quy tắc vẫn đúng; *xóa* bỏ thùng lớn nhất nên giữ quy tắc 4."
- "**Bất biến** $\mathcal I_\chi$ (vòng gộp): cỡ dưới $2^\chi$: 1–2 thùng; cỡ $2^\chi$: 1–3; cỡ lớn hơn chưa đổi."
- "**Duy trì:** gộp hai cũ nhất: cỡ $2^\chi$ còn một; cỡ $2^{\chi+1}$ thêm một, tối đa ba."
- "**Kết thúc:** cỡ $2^\chi$ còn 1–2: đủ quy tắc 4."
- Nếu vượt 50, giữ "cỡ lớn hơn chưa đổi", vì "tối đa ba" dựa vào nó. Lý do của bước xóa chuyển xuống ghi chú diễn giả.

### Ưu tiên 2: thuật toán chạy trực quan hơn

**`s04-05`: phép nhớ nhị phân thành bảng; sửa H13**
- Bỏ chip khỏi H13. H13 giữ dải bit, các khung có số cỡ và bốn nhãn bước.
- Thay chip bằng một bảng dưới hình, mỗi hàng là một fragment, đi cùng lượt của hình:

  | lượt | cỡ 8 | 4 | 2 | 1 | thùng đổi |
  |---|---|---|---|---|---|
  | trước | 1 | 2 | 1 | 2 | — |
  | *thêm thùng* | 1 | 2 | 1 | **3** | $(1,r+1)$ |
  | *gộp*, $\chi=0$ | 1 | 2 | **2** | 1 | $(2,r-1)$ |
  | $\chi=1$: dừng | 1 | 2 | 2 | 1 | — |

  Bảng sửa được lỗi chồng chip cũ và mới. Nó cũng biến câu "như cộng 1 vào số nhị phân" thành thứ nhìn thấy được: chữ số chạm 3 thì nhớ sang cột bên trái. Chữ có chữ cái trong ô chỉ khoảng 6 token.
- Rút câu hỏi: "**Câu hỏi:** ba thùng cỡ 1: gộp hai cũ nhất hay hai mới nhất?"
- Lời giải (khi còn chỗ): "…; gộp hai mới nhất thì $(1,r-2)$ cũ hơn $(2,r+1)$: phá quy tắc 6."

**`s04-07`: cho thấy một lần hết hạn bằng một dòng ngắn**
- Thay ví dụ dài của vòng 2 bằng: "Dòng bit của $\mathrm a$, $N=8$: ở $r=17$, thùng $(2,9)$ hết hạn." (khoảng 11 token).
- Số đã kiểm (mục cuối). Ví dụ nối với câu "bit 9 rời" của `s01-12`.
- Phần modulo đặt ở ghi chú diễn giả, làm đáp án cho việc của sinh viên: tại $r=15$, lưu mốc $1,5,6$ và $r\bmod8=7$, khôi phục được $9,13,14$.

**`s04-03`**
- Dòng định nghĩa: "**Định nghĩa.** Biểu diễn DGIM (DGIM representation): dãy thùng $(\lvert b\rvert,\tau)$, mốc trong cửa sổ, thỏa:". Bỏ ngoặc "(cỡ, mốc)" lồng.
- Nếu còn chỗ trong trần 40, thêm cột "dùng ở" cho bảng, mỗi ô một cụm:
  - quy tắc 1: "π ≥ 1";
  - quy tắc 4: "ít thùng, T đủ lớn";
  - quy tắc 6: "gộp hai cũ nhất".

  Sinh viên sẽ biết mỗi quy tắc để làm gì.

**`s04-04`**
- "mốc của thùng mới hơn" sửa thành "mốc của thùng mới hơn trong hai".
- Ghi đáp án dự kiến cho việc của sinh viên: dòng "thay hai thùng…", vì mỗi lượt bớt một thùng.

**`s04-12`**
- Thêm vào câu hỏi: "không thùng nào hết hạn".
- Dòng kiểm tra dùng cùng kiểu bảng của `s04-05`: số thùng cỡ 4, 2, 1 đi từ (1, 2, 1) qua (1, 2, 2) tới (2, 1, 1), qua hai lượt nhớ.

### Ưu tiên 3: trình tự và nhất quán

- **Khâu đánh giá:** có hai cách, nên ghi quyết định vào "Quyết định" của trang.
  - Đổi thứ tự thành `s04-08` → `s04-10` → `s04-11` → `s04-09`.
  - Giữ thứ tự nhưng thêm lý do "quy tắc 4, 6: cỡ lớn nhất ≤ N" vào `s04-09` (đề xuất ở trên).

  Tôi chọn cách thứ hai, vì ít đổi mã trang mà vẫn đủ lý do.
- **Cải tiến (bước 9):** thêm một dòng ở `s04-11` (trần 50, hiện khoảng 38): "Muốn sai ≤ $1/(\omega-1)$: giữ $\omega-1$ tới $\omega$ thùng mỗi cỡ, bộ nhớ gấp $\omega$ (đọc thêm)." Ghi lý do bỏ bước 9 vào mục 12 của storyboard chung.
- **Storyboard chung, cần đồng bộ:**
  - §4, công thức trung tâm: dòng "Trực quan." của `s04-06` đổi theo mặt trang; "hậu tố" đổi thành "$k$ vị trí cuối" ở `s04-11`.
  - §4, kết quả chính: hàng Định lý 09.32 khớp với mặt trang mới của `s04-08`. Hàng Mệnh đề 09.29 ghi "một dòng trên mặt trang", nhưng storyboard mạch nói bước chuồng bồ câu nằm ở hai nhãn hình.
  - §5: H11 đổi "vẫn chung σ" thành "chung σ′" và thêm "cùng đáp số"; H12 bỏ "tăng dần"; H13 bỏ chip; H14 ghi lớp của chip và thêm nhãn "1 tới 4 bit".

---

## Kế hoạch trang sau sửa (13 trang, phần giảng 72/72)

| Mã | Nội dung | Thay đổi |
|---|---|---|
| `s04-00` | tiêu đề mạch | lead có 125 MB (nếu đủ trần âm tiết) |
| `s04-01` | tính chất | "chung σ′", nhãn "cùng đáp số"; câu kết; "số bit 1" |
| `s04-02` | ý tưởng | dòng "khoảng $\log_2N$ cỡ; chỉ đoán thùng bị cắt" |
| `s04-03` | thùng và sáu quy tắc | "mốc trong cửa sổ"; bỏ ngoặc lồng; cột "dùng ở" (nếu đủ chỗ) |
| `s04-04` | listing | "mới hơn trong hai"; đáp án của việc sinh viên |
| `s04-05` ▶ | chạy tay cập nhật | bảng số thùng mỗi cỡ theo lượt; H13 bỏ chip |
| `s04-06` ▶ | chạy tay truy vấn | nhãn "1 tới 4 bit"; lớp 0 có khung, chip ở lớp 1; "thật 5" vào dòng hiển thị |
| `s04-07` | cài đặt | dòng hết hạn $(2,9)$ ở $r=17$ |
| `s04-08` | tính đúng | "cỡ lớn hơn chưa đổi", "tối đa ba", bước xóa |
| `s04-09` | chi phí | lý do cỡ ≤ $N$; 266 byte so với 125 MB; "tốt nhất"; khấu hao |
| `s04-10` | cận sai số | giữ |
| `s04-11` | ý tưởng chứng minh | dòng cải tiến $\omega$ thùng |
| `s04-12` | bài tập | "không thùng nào hết hạn"; dòng kiểm tra bằng số thùng mỗi cỡ |

---

## Kiểm số liệu

Mọi số trên mặt trang đều khớp ghi chú:
- mười bit cuối `0110010110` có 5 bit 1; $T=4$, $\widehat y_{10}=6$, $\pi=1$, $\mu=2$, sai $\lvert2-1\rvert=1$;
- H11: `1001`, `0101` khác nhau đầu tiên ở $\nu=3$ (tính từ phải); thêm một bit 0 ($N-\nu=1$) được `0010` (1 bit 1) và `1010` (2 bit 1);
- H13: $(2,r-4)$, $(2,r-1)$, $(1,r+1)$; số thùng mỗi cỡ 8, 4, 2, 1 đi từ (1, 2, 1, 2) qua (1, 2, 1, 3) tới (1, 2, 2, 1);
- `s04-09`: $\lfloor\log_210^9\rfloor=29$; 60 thùng; $30+5=35$ bit; $2\,130$ bit ≈ 266 byte; 30 lượt gộp xấu nhất;
- Bài tập 09.5: $(4,r-9),(4,r-3),(2,r+1),(1,r+2)$; tổng cỡ 9 lên 11; số thùng cỡ 4, 2, 1 đi từ (1, 2, 1) qua (1, 2, 2) tới (2, 1, 1).

Số mới trong đề xuất `s04-07` tôi tự tính tay (bit 1 ở các vị trí 1, 6, 9, 13, 14; $N=8$):
- $r=9$: $(1,1)$ hết hạn;
- $r=13$: gộp $(1,6),(1,9)$ thành $(2,9)$;
- $r=15$: trạng thái $(2,9),(1,13),(1,14)$, $\widehat y_8=3=y_8$; mốc lưu theo modulo là $1,5,6$, $r\bmod8=7$;
- $r=17$: $(2,9)$ hết hạn, còn $(1,13),(1,14)$.

Cần đưa các số này vào mục 9 và chạy lại bằng `dgim.py`.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
