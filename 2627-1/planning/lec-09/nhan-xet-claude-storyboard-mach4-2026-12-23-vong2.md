# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát lần 2: storyboard mạch 4 "Đếm bit 1 trong cửa sổ trượt: thuật toán DGIM" (Bài 09)

Mã trang viết gọn: `s04-xx` là `lec09-s04-xx`.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên học phần này lần đầu và chỉ đọc mục "Mặt trang" cùng phần mô tả hình của 13 trang.*

### 1. Ý đồ của phần này

Phần này đếm số bit 1 trong $k$ vị trí cuối của một dòng bit. `s04-01` cho thấy một thuật toán tất định giữ ít hơn $N$ bit sẽ trả sai trên một dòng nào đó, nên muốn nhớ ít hơn $N$ bit thì phải chấp nhận sai. DGIM thay cả cửa sổ bằng vài chục thùng và sai không quá một nửa đáp số (`s04-00`). Mạch đi theo thứ tự: không thể đếm đúng gọn, nhóm bit 1 thành thùng, sáu quy tắc, mã giả, chạy tay cập nhật và truy vấn, cài đặt, tính đúng, chi phí, cận sai số, bài tập.

- **Không rút ra được từ trang chiếu (`s04-01`, `s04-09`):** bài này cần giải vì sao, tính bằng con số. Trong cả mạch không trang nào nhắc "cửa sổ $10^9$ bit tốn 125 MB mỗi URL", dù bảng mạch ghi đây là đầu vào của mạch 4. Đến `s04-09`, sinh viên có "2 130 bit" mà không có gì để so.
- **Không rút ra được từ trang chiếu (`s04-01`):** $N$ là gì. Dòng "Nhắc lại" mới nhắc $y_k$, chưa nhắc $N$.

### 2. Từng phương pháp

**(a) Lập luận "nhiều cửa sổ hơn số trạng thái" (`s04-01`, H11)**
- *Ý tưởng:* số cửa sổ có thể gặp nhiều hơn số trạng thái, nên có hai cửa sổ khác nhau chung một trạng thái.
- *Các bước:* `1001` và `0101` chung trạng thái σ và cùng có 2 bit 1. Thêm một bit 0, chỗ khác nhau bị đẩy ra mép trái, hai cửa sổ thành `0010` (1 bit 1) và `1010` (2 bit 1).
- *Vì sao giải được vấn đề:* lập luận này cho biết phải chấp nhận sai, và mở đường cho DGIM.
- **Không rút ra được từ trang chiếu (`s04-01`):**
  - Vì sao sau khi thêm bit hai dòng vẫn chung trạng thái. Dòng khẳng định "Chung σ; thêm bit 0…" còn dễ làm sinh viên hiểu là trạng thái vẫn đúng là σ.
  - Câu kết "trả cùng một số, nên một bên sai". Sinh viên phải tự suy ra.

**(b) Nhóm bit 1 thành thùng (`s04-02`, `s04-03`, H12)**
- *Ý tưởng:* gom các bit 1 thành từng thùng liên tiếp. Mỗi thùng chỉ nhớ cỡ và mốc phải, và thùng càng cũ càng lớn.
- *Các bước:* đi từ mới về cũ, cỡ thùng là 1, 1, 2, 4, 4, 8. Mỗi thùng có một chip cặp, ví dụ "(4, r−8)". Truy vấn cắt ngang tối đa một thùng. Sáu quy tắc giữ cho biểu diễn hợp lệ.
- **Không rút ra được từ trang chiếu (`s04-02`, `s04-03`):**
  - **"Cỡ" là số bit 1, không phải số ô.** Không trang nào nói ý này. Khung (2, r−4) phủ bốn ô `1001`, nên sinh viên có thể hiểu cỡ là số ô.
  - **Vì sao cách nhóm này vừa ít thùng vừa sai ít.** Cỡ gấp đôi dần nên chỉ có khoảng $\log_2N$ cỡ. Thùng bị cắt có các thùng mới hơn đủ mọi cỡ nhỏ hơn, cộng lại gần bằng nó. Cả hai lý do không có trên trang ý tưởng.
  - Khung cỡ 8 chỉ có 2 bit 1 trên hình. Dấu "…" không cho biết còn 6 bit 1 ở bên trái, nên "Việc của sinh viên" (đếm bit 1 từng khung) vẫn vấp ở khung này.
  - "Biểu diễn DGIM" là gì. Cụm này chỉ có ở tiêu đề `s04-03`, thân trang không định nghĩa.
  - Mỗi quy tắc dùng vào việc gì.
- **Chỗ gây hiểu sai (`s04-02`):** "6 cặp thay 25 bit". Sáu cặp số, mỗi số tới 25, tốn nhiều bit hơn 25 bit. Ở cỡ ví dụ này không có tiết kiệm nào; tiết kiệm chỉ xuất hiện khi $N$ lớn.
- *Khác lời giải trước:* lời giải chính xác giữ từng bit, DGIM giữ các cặp số.

**(c) CẬP-NHẬT-DGIM (`s04-04`, `s04-05`, H13)**
- *Ý tưởng:* như cộng 1 vào số nhị phân, khi một cỡ có ba thùng thì nhớ lên cỡ gấp đôi. Câu này nay có trên mặt trang.
- *Các bước:* tăng $r$. Nếu thùng cũ nhất có mốc đã rời cửa sổ thì xóa nó. Nếu bit là 1 thì thêm thùng (1, r), rồi gộp lần lượt từ cỡ 1 lên. Trên hình: thêm (1, r+1), có ba thùng cỡ 1, gộp hai thùng cũ nhất thành (2, r−1), còn hai thùng cỡ 2 thì dừng. Chip cặp cho thấy thuật toán chỉ đổi vài cặp số.
- *Vì sao giải được vấn đề:* sau mỗi bit, sáu quy tắc vẫn đúng (`s04-08`).
- **Không rút ra được từ trang chiếu:**
  - `s04-04`: dòng "thay hai thùng cũ nhất" không nói "trong ba thùng cỡ $2^\chi$". Đọc đúng từng chữ, sinh viên có thể gộp hai thùng cũ nhất của cả danh sách (cỡ 8 và 4).
  - `s04-05`: "gộp hai mới nhất phá quy tắc 6" mới nêu kết luận. Trang không cho thấy (2, r+1) sẽ mới hơn (1, r−2), tức cỡ giảm khi đi về quá khứ.
  - Bước *xóa thùng hết hạn* trông ra sao. Cả mạch không lần nào xóa thật (`s04-05` ghi "không có", `s04-12` ghi "cửa sổ đủ dài").

**(d) TRUY-VẤN-DGIM (`s04-06`, H14)**
- *Ý tưởng:* cộng đủ các thùng nằm trọn trong đoạn hỏi, cộng một nửa thùng biên.
- *Các bước:* thùng biên là thùng cũ nhất có mốc ≥ r−9, ở đây là (4, r−8). $T=2+1+1=4$, nên đáp số ước lượng là $4+2=6$. Đáp số thật là 5: thùng biên chỉ còn 1 bit 1 trong đoạn hỏi, đoán 2, thừa 1.
- *Vì sao giải được vấn đề:* chỉ thùng biên bị đoán. Phần kể này nay làm được đủ.
- **Không rút ra được từ trang chiếu (`s04-06`):** vì sao phải đoán, và vì sao đoán một nửa. Thuật toán chỉ biết mốc phải của thùng biên, không biết các bit 1 của nó nằm ở đâu. Hình hiện "ngoài" như một sự thật đã biết, không cho thấy phần thuật toán không nhìn thấy.

**(e) Tính đúng (`s04-08`)**
- *Kể lại được:* bất biến "cỡ dưới $2^\chi$ có một hay hai thùng, cỡ $2^\chi$ có một tới ba"; khởi tạo sau *thêm thùng*; mỗi lượt gộp hai thùng cũ nhất; dừng khi cỡ $2^\chi$ còn tối đa hai.
- **Không rút ra được từ trang chiếu (`s04-08`):**
  - Vì sao sau một lượt gộp thì bất biến đúng ở $\chi+1$: cỡ $2^\chi$ còn một thùng, cỡ $2^{\chi+1}$ thêm một thùng, nên có thể thành ba.
  - Vế "các cỡ lớn hơn chưa đổi".
  - Bước xóa thùng hết hạn không phá quy tắc 4, vì thùng bị xóa là thùng lớn nhất.

**(f) Chi phí (`s04-09`)**
- *Kể lại được:* 60 thùng; mỗi thùng 30 bit cho mốc và 5 bit cho số mũ của cỡ; $60\cdot35+30=2\,130$ bit, trong đó 30 bit cho $r\bmod N$; bit 0 tốn $O(1)$; gộp xấu nhất 30 lượt; khấu hao 1 lượt, vì mỗi bit 1 thêm một thùng và mỗi lượt gộp bớt một thùng. Phần này tốt hơn hẳn bản trước.
- **Không rút ra được từ trang chiếu (`s04-09`):**
  - Vì sao cỡ lớn nhất không vượt $N$, nên chỉ có $\lfloor\log_2N\rfloor+1$ cỡ.
  - 2 130 bit nhỏ hơn 125 MB bao nhiêu lần.
  - Khấu hao khác trung bình ở đâu.

*Khác Flajolet–Martin:* `s04-10` ghi "mọi dòng", nên sinh viên đoán được bảo đảm này không phụ thuộc xác suất. Chữ "tất định" không có trên trang.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| "$2^N$ cửa sổ, $<2^N$ trạng thái" (`s04-01`) | Đếm số cửa sổ và số trạng thái. Trạng thái ít hơn, nên có hai cửa sổ chung một trạng thái. | Đủ. |
| $\widehat y_k=T+\lvert b^*\rvert/2$ (`s04-06`) | (1) $T$: cộng đủ cỡ các thùng mới hơn thùng biên. (2) Thùng biên chỉ được tính một nửa. | Lý do của "một nửa" và của việc phải đoán. Không rút ra được từ trang chiếu (`s04-06`). |
| $\tfrac12y_k\le\widehat y_k\le\tfrac32y_k$ (`s04-10`) | Với mọi dòng, ước lượng không lệch quá một nửa đáp số thật. | Đủ. |
| $y_k=T+\pi$, $\widehat y_k=T+2^{\mu-1}$ (`s04-11`) | Đáp số thật gồm phần cộng đủ và $\pi$ bit 1 của thùng biên còn trong đoạn hỏi. Ước lượng thay $\pi$ bằng nửa cỡ thùng biên. | Đủ (có H15). |
| $T\ge2^\mu-1$, $\pi\ge1$, $\lvert\widehat y_k-y_k\rvert\le2^{\mu-1}\le\tfrac12y_k$ (`s04-11`) | Quy tắc 4 (đủ mọi cỡ) và quy tắc 6 (cỡ nhỏ hơn thì mới hơn) cho thấy phía mới hơn có ít nhất $1+2+\dots+2^{\mu-1}$ bit 1. Quy tắc 1 cho mốc phải là bit 1, nên $\pi\ge1$. Sai số không vượt nửa thùng biên. | Đủ. Lỗi của bản trước đã sửa. |
| $2(\lfloor\log_2N\rfloor+1)$ thùng (`s04-09`) | Mỗi cỡ tối đa hai thùng (quy tắc 4), nhân với số cỡ. | Vì sao số cỡ là $\lfloor\log_2N\rfloor+1$, tức vì sao cỡ lớn nhất $\le N$. Không rút ra được từ trang chiếu (`s04-09`). |
| $\lceil\log_2N\rceil+\lceil\log_2(\lfloor\log_2N\rfloor+1)\rceil$ bit (`s04-09`) | Số hạng đầu là bit cho mốc lưu theo modulo $N$. Số hạng sau là bit cho số mũ của cỡ. | Đủ. |
| $60\cdot35+30=2\,130$ (`s04-09`) | Bộ nhớ của các thùng cộng với bộ nhớ của $r\bmod N$. | Đủ. Thiếu phép so với 125 MB. |
| Bất biến $\mathcal I_\chi$ (`s04-08`) | Sau mỗi lượt gộp, các cỡ nhỏ đã ổn. | Thiếu "cỡ lớn hơn chưa đổi" và bước chuyển sang $\chi+1$. Không rút ra được từ trang chiếu (`s04-08`). |

**Chỗ cần sửa trước hết:**
1. Câu "cỡ là số bit 1" (`s04-02`, `s04-03`).
2. Hai lý do "ít thùng, sai ít" ngay ở trang ý tưởng (`s04-02`).
3. Lý do phải đoán nửa thùng biên (`s04-06`).
4. Lý do cỡ lớn nhất $\le N$ và phép so với 125 MB (`s04-09`).
5. Bước chuyển của bất biến (`s04-08`).
6. "Trong ba" ở dòng gộp của listing (`s04-04`).

---

## Đề xuất của lần trước đã được thực hiện ra sao

| Đề xuất lần trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| "Nhắc lại" $y_k$, thêm 125 MB | `s04-01` | một phần | Đã có $y_k$, nhưng viết "bit 1 trong…" thiếu chữ "số". Chưa có $N$, chưa có 125 MB. |
| Câu kết "nên sai một bên" | `s04-01` | chưa | Dòng khẳng định dừng ở "đáp số lệch 1". |
| H11: "khác ở ν = 3" và mũi tên | `s04-01` | **đã làm tốt** | |
| Tiêu đề dạng câu cho trang ý tưởng; chuyển định nghĩa sang `s04-03` | `s04-02` | **đã làm tốt** | Ý tưởng nay đứng trước định nghĩa. |
| Danh sách cặp được lưu | `s04-02` | **đã làm, tốt hơn đề xuất** | Chip cặp đặt dưới chấm mốc phải, nối hình với cách viết (cỡ, mốc). |
| "Các thùng mới hơn được cộng đủ" | `s04-02` | chưa | Trang chỉ có nửa ý "cắt tối đa một thùng". |
| Nhãn "8, 6 ngoài hình" | H12 | một phần | Có "…" nhưng không có số 6. |
| "Cỡ là số bit 1, không phải số ô" | `s04-02` | **chưa, và mất thông tin** | Nhãn "4 ô, 2 bit 1" đã bỏ nhưng câu thay thế chưa được thêm. Giờ không trang nào nói ý này. |
| Quy tắc 4 viết đủ "từ 1 tới lớn nhất" | `s04-03` | **đã làm tốt** | `s04-11` nay suy được. |
| Đổi tiêu đề `s04-03`, thêm dòng nối sang gộp | `s04-03` | chưa | Tiêu đề còn tiếng Anh, trái quy tắc "tiêu đề trang không mang tiếng Anh" ở §3 storyboard chung. |
| Dòng phép nhớ nhị phân, khởi tạo | `s04-04` | **đã làm tốt** | Khởi tạo đặt trong `<pre>`. |
| Lý do gộp hai thùng cũ nhất | `s04-05` | một phần | Có "phá quy tắc 6" nhưng chưa có cặp cụ thể (2, r+1) mới hơn (1, r−2). |
| H13 giữ dải bit và chip | `s04-05` | **đã làm tốt** | |
| H14 dựng từ H12, chồng lớp, định nghĩa $b^*$, dòng "Thật" | `s04-06` | **đã làm tốt** | Sửa đúng lỗi lệch trạng thái của bản trước. Sinh viên làm được việc "chỉ thùng biên trước khi bấm". |
| Bỏ "Trực quan." nếu thiếu chỗ | `s04-06` | đã làm, nhưng gây lệch | Bảng công thức trung tâm ở §4 storyboard chung vẫn ghi "Trực quan. Chỉ thùng biên bị đoán.", và NT31 cần dòng này. Hai tệp mâu thuẫn nhau. |
| Đủ bốn điểm cài đặt | `s04-07` | **đã làm tốt** | |
| Ví dụ thùng hết hạn trên dòng bit của $\mathrm a$ | `s04-07` | chưa | *Xóa thùng hết hạn* vẫn chưa chạy thật lần nào. |
| Nhãn khởi tạo, duy trì, kết thúc | `s04-08` | **đã làm** | |
| Bất biến đủ ba vế, lý do "liền nhau" | `s04-08` | một phần | Thiếu "cỡ lớn hơn chưa đổi", thiếu lý do, thiếu bước chuyển sang $\chi+1$. |
| Phân biệt hai bất biến | `s04-08` | chỉ ở "Mục đích" | Không có trên mặt trang. |
| Hàng bit "mốc, mũ của cỡ"; "+30" cho $r\bmod N$; lý do khấu hao; hàng bit 0 | `s04-09` | **đã làm tốt** | |
| So với 125 MB; khấu hao khác trung bình; ghi "tốt nhất" | `s04-09` | chưa | |
| Ký hiệu $\mu$ đặt trước; thừa nhất, thiếu nhất | `s04-10` | **đã làm tốt** | |
| $\pi\ge1$; thay "hậu tố" bằng "$k$ vị trí cuối" | `s04-11` | **đã làm tốt** | §4 storyboard chung vẫn ghi "hậu tố". |
| Trang cải tiến, hoặc một dòng dự phòng | — | chưa, cả hai | Xem phần trình tự dưới đây. |
| H15 thêm tầng $k=10$ | H15 | chưa | Ý thay số đã nằm ở dòng chữ của `s04-11`, chấp nhận được. |
| Dòng kiểm tra của bài tập | `s04-12` | **đã làm** | |
| Mâu thuẫn "Nhắc lại" giữa hai tệp | chung §3 | **đã giải quyết** | |

Tóm lại, các đề xuất về cấu trúc đều đã thực hiện tốt: ý tưởng trước định nghĩa, quy tắc 4, H14 chồng lớp, $\pi\ge1$, bảng chi phí. Các đề xuất về lý do mới làm một nửa: cỡ là gì, vì sao ít thùng, vì sao gộp thùng cũ nhất, vì sao cỡ lớn nhất $\le N$. Đây đúng là những chỗ sinh viên còn kẹt khi kể lại.

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 | đúng, ứng dụng nêu một lần | Mạch 4 nhắc lại $y_k$ nhưng không nhắc $N$ và cái giá 125 MB. |
| Tính chất có chứng minh | `s04-01` | có | Thiếu câu kết. Thiếu bước "cập nhật chỉ phụ thuộc trạng thái và bit mới". |
| Ý tưởng | `s04-02`, dòng đầu `s04-04` | **đã đúng chỗ** | Trang ý tưởng nói cách làm nhưng chưa nói vì sao cách làm đạt mục tiêu. |
| Định nghĩa (chen giữa ý tưởng và mã giả) | `s04-03` | hợp lý | Thân trang không định nghĩa "biểu diễn DGIM"; thiếu dòng nối sang gộp. |
| Mã giả đủ bước, hàm con có tên | `s04-04` | đạt | Dòng gộp mơ hồ ("hai thùng cũ nhất" mà không có "trong ba"). |
| Chạy tay ngay sau, hiện dần | `s04-05`, `s04-06` | đạt | Có một lệch nhỏ: lớp 0 của H13 đã có nhãn "thêm thùng" trước lượt 1. *Xóa thùng hết hạn* không lần nào chạy thật. |
| Cài đặt, không mã | `s04-07` | đạt | |
| Đánh giá: bất biến và cách giữ | `s04-08` | gần đạt | Bước chuyển của bất biến chưa đủ. |
| Đánh giá: thời gian, bộ nhớ | `s04-09` | đạt | Thiếu lý do của cận số thùng. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | `s04-09`, `s04-10` | gần đạt | Tốt nhất (bit 0) có trên bảng nhưng không gọi tên. Trung bình không có, và khấu hao chưa được tách khỏi trung bình. Sai số có đủ hai phía xấu nhất. |
| Thứ tự trong khâu đánh giá | `s04-08` … `s04-11` | **nên đổi** | Chi phí (`s04-09`) cần đúng lập luận của cận sai số ("đủ mọi cỡ nhỏ hơn") để chứng minh cỡ lớn nhất $\le N$, nhưng lập luận đó chỉ xuất hiện ở `s04-11`. Xem đề xuất. |
| Cải tiến, đi lại từ ý tưởng | không có | **lệch, có chủ đích** | Phần đầu storyboard mạch ghi "Bước 4–8 và 10". Cải tiến của bài toán 2 được giao cho mạch 5 (cửa sổ suy giảm mũ), nhưng mạch 5 đổi mô hình cửa sổ chứ không đi lại từ ý tưởng DGIM. Biến thể $\omega$ thùng mỗi cỡ (Nhận xét 09.41, mục "Đọc thêm") không được nhắc ở đâu. Hệ quả: bài tập `s04-12` đứng ngay sau đánh giá. |
| Bài tập cuối mạch | `s04-12` | đạt | |

---

## Vấn đề và đề xuất theo trang

Không đề xuất nào thêm trang. Mạch giữ 13 trang, phần giảng giữ 72/72. Một đề xuất đổi thứ tự trang.

### Ưu tiên 1: để sinh viên kể lại được ý tưởng

**`s04-02`: nói vì sao, bỏ câu gây hiểu sai**
- Thay hai dòng hiện có bằng:
  - "Thùng (bucket) lưu (cỡ, mốc phải (right end)); cỡ là số bit 1, không phải số ô."
  - "Cỡ gấp đôi dần: cửa sổ $N$ bit chỉ có khoảng $\log_2N$ cỡ."
  - "Truy vấn cắt tối đa một thùng; các thùng mới hơn đủ mọi cỡ nhỏ hơn, được cộng đủ." (dòng khẳng định của hình)
- Bỏ "6 cặp thay 25 bit". Hàng chip đã cho thấy cái được giữ; con số tiết kiệm đặt ở `s04-09`.
- **H12:** gắn số cho dấu "…" bằng nhãn "+6 bit 1" (3 âm tiết). Để giữ 7 nhãn, bỏ nhãn "r" ở ô phải cùng, vì chip (1, r−1) đã cho sinh viên suy ra vị trí $r$.
- Đổi "Việc của sinh viên" thành: "Khung (2, r−4) phủ mấy ô, có mấy bit 1?" Câu hỏi này đánh thẳng vào chỗ dễ hiểu nhầm cỡ là số ô.
- Ước lượng khoảng 32 token. Nếu vượt trần 30, rút dòng giữa thành "Cỡ gấp đôi: chỉ khoảng $\log_2N$ cỡ."

**`s04-03`: tiêu đề và định nghĩa trong thân trang**
- Đổi tiêu đề thành "Thùng và sáu quy tắc". Tiêu đề trang không mang tiếng Anh (§3 storyboard chung), và tên này trùng §4.2 của ghi chú.
- Thêm "Biểu diễn DGIM (DGIM representation): dãy thùng thỏa:" ngay trên bảng.
- Rút dòng định nghĩa thành "Thùng: đoạn kết ở bit 1; lưu (cỡ $\lvert b\rvert$, mốc $\tau$)". Ký hiệu $\lvert b\rvert$ cần có ở đây vì listing dùng $\lvert b^*\rvert$.
- Nếu còn chỗ trong trần 40, thêm dòng nối: "Bit 1 mới có thể tạo ba thùng cỡ 1, phá quy tắc 4: phải gộp." Nếu không còn chỗ, đưa câu này xuống dòng đầu của `s04-04`.

**`s04-06`: cho thấy vì sao phải đoán**
- **H14 thêm lớp 3** (`-run-0..3`). Ở lớp 1, các ô bên trong thùng biên tô xám, nhãn "không biết", chỉ chấm mốc phải $r-8$ hiện rõ. Đó là phần thuật toán nhìn thấy. Lượt 3 (*kiểm tra*) mới hiện lớp 3: bốn bit thật của thùng, ba bit ngoài đoạn hỏi nét đứt nhãn "ngoài". Sinh viên thấy được khoảng cách giữa cái thuật toán biết và cái thật sự xảy ra.
- Gộp dòng "Thật" với dòng trực quan để khớp NT31 và §4 storyboard chung: "**Trực quan.** Chỉ biết mốc phải của $b^*$: thật 5, đoán thừa 1."
- Đặc tả chưa nói H14 giữ hay bỏ 7 chip của H12. Nếu giữ cả 7 chip cộng 5 nhãn mới thì vượt giới hạn 7 phần tử có nhãn. Đề xuất chỉ giữ chip (4, r−8) và bỏ nhãn "trước bit mới", đưa ý đó vào `alt` và ghi chú diễn giả.

**`s04-09`: lý do của cận và con số để so**
- Hàng "số thùng": thêm vào ô cận cụm "(quy tắc 4; cỡ $2^J$ cần $\ge2^J$ bit 1)".
- Ô $N=10^9$ của hàng bộ nhớ: "2 130 bit ≈ 266 byte; đếm đúng 125 MB". Phép tính: $125\cdot10^6/266\approx4{,}7\cdot10^5$ lần.
- Hàng "bit 0" đổi thành "bit 0 (tốt nhất)". Dòng khấu hao thêm "cận xấu nhất chia đều, không phải trung bình".

**`s04-08`: bước chuyển của bất biến**
- "**Bất biến** $\mathcal I_\chi$ (vòng gộp): cỡ dưới $2^\chi$: một, hai thùng; cỡ $2^\chi$: một tới ba; cỡ lớn hơn chưa đổi."
- "**Duy trì:** gộp hai thùng cũ nhất cỡ $2^\chi$: cỡ này còn một, cỡ $2^{\chi+1}$ thêm một."
- "**Kết thúc:** cỡ $2^\chi$ còn một hay hai: đủ quy tắc 4."
- Nếu vượt trần 50, đưa lý do "liền nhau" xuống ghi chú diễn giả, nhưng giữ một cụm cho bước xóa ở dòng định lý: "xóa bỏ thùng lớn nhất (quy tắc 6)".

### Ưu tiên 2: thuật toán chạy trực quan hơn

**`s04-04`:** sửa dòng gộp thành "thay hai thùng cũ nhất trong ba" (khoảng 35 ký tự, vẫn trong 40 ký tự mỗi cột).

**`s04-05`: cho thấy phép nhớ nhị phân**
- Thêm một bảng nhỏ, hàng hiện theo lượt (`<tr class="fragment">`). Cột là các cỡ 8, 4, 2, 1; hàng là số thùng mỗi cỡ:
  - "trước": 1, 2, 1, 2;
  - "thêm thùng": 1, 2, 1, **3**;
  - "gộp": 1, 2, **2**, 1.
- Bảng chỉ thêm khoảng 4 token chữ. Câu "như cộng 1 vào số nhị phân" thành thứ sinh viên nhìn thấy: chữ số chạm 3 thì nhớ sang cột bên trái.
- Câu hỏi nên nêu hai lựa chọn: "Gộp hai thùng cũ nhất hay hai thùng mới nhất?"
- Lời giải: "…; gộp hai mới nhất thì $(1,r-2)$ cũ hơn $(2,r+1)$: cỡ giảm về quá khứ, phá quy tắc 6."
- Chuyển ô mới "1" và nhãn "thêm thùng" từ lớp 0 sang lớp 1 của H13, để lượt 1 không lộ trước.

**`s04-12`:** dòng kiểm tra dùng cùng bảng chữ số với `s04-05`. Số thùng mỗi cỡ 4, 2, 1 đi từ (1, 2, 1) qua (1, 2, 2), (1, 2, 3), (1, 3, 1) tới (2, 1, 1). Hai lượt nhớ chính là hai lượt gộp mà bài tập hỏi.

**`s04-07`: lần đầu cho thấy một thùng hết hạn.** Ghép điểm 3 và 4 thành "Xếp cũ trước: hết hạn chỉ xét đầu, tối đa một thùng mỗi bước." rồi thêm:
- "Dòng bit của $\mathrm a$, $N=8$: ở $r=17$, thùng $(2,9)$ hết hạn đúng lúc bit 9 rời."

Tôi đã tự tính và cần ghi vào mục 9. Dòng `100001001000110`: thùng (1, 1) hết hạn ở $r=9$; ở $r=13$ gộp (1, 6) với (1, 9) thành (2, 9). Tại $r=15$ trạng thái là (2, 9), (1, 13), (1, 14), cho $\widehat y_8=3$, đúng bằng $y_8$. Tại $r=17$, (2, 9) bị xóa, trạng thái còn (1, 13), (1, 14), và $\widehat y_8=1+0{,}5=1{,}5$ so với $y_8=2$, sai 25%. Ví dụ này nối thẳng với câu hỏi "bit 9 rời" của `s01-12`. Nó cũng làm cụ thể việc của sinh viên về modulo: lưu $13\bmod8=5$ và $r\bmod8=1$, khôi phục $17-((1-5)\bmod8)=13$. Cần đo lại trần 40.

**`s04-01`:**
- Dòng khẳng định: "Chung $\sigma$ thì trả cùng số; thêm bit 0, đáp số lệch 1: một bên sai."
- Dòng nhắc lại: "$y_k$: **số** bit 1 trong $k$ vị trí cuối, $k\le N$."
- **H11:** đếm theo đặc tả có 9 phần tử mang nhãn ("2 bit 1" ba lần, "1 bit 1" một lần, cùng năm nhãn khác), vượt giới hạn 7. Ba nhãn "2 bit 1" và nhãn "1 bit 1" lại trả lời trước việc của sinh viên (đếm bit 1 bốn cửa sổ). Đề xuất bỏ bốn nhãn đếm này và thêm hộp trạng thái thứ hai dưới hai cửa sổ mới, nhãn "vẫn chung σ". Hình còn 7 nhãn và chở được bước "cập nhật chỉ phụ thuộc trạng thái và bit mới".

### Ưu tiên 3: thứ tự trang và cầu nối

- **Đổi thứ tự khâu đánh giá thành `s04-08` → `s04-10` → `s04-11` → `s04-09`** (đổi lại mã trang), số trang không đổi.
  - Tính đúng và cận sai số đứng liền nhau.
  - Trang chi phí dùng lại ngay lập luận "đủ mọi cỡ nhỏ hơn" của `s04-11` cho cận cỡ lớn nhất $\le N$.
  - Mạch khép lại bằng con số 266 byte, đúng chỗ mạch 5 mở ra với 26,6 GB cho $10^8$ sản phẩm.
- **Cải tiến:** nếu tác giả giữ quyết định giao cải tiến cho mạch 5, thêm một dòng ở `s04-11` (trần 50, hiện khoảng 38): "Muốn sai ít hơn: giữ nhiều thùng hơn mỗi cỡ (đọc thêm)." Đồng thời ghi lý do bỏ bước 9 vào mục 12 của storyboard chung.
- **`s04-10`:** thêm chữ "tất định" vào dòng định lý, để sinh viên phân biệt rõ với Flajolet–Martin.
- **Storyboard chung §4:** sửa hàng DGIM của bảng công thức trung tâm: dòng "Trực quan." của `s04-06` theo đề xuất trên, và "hậu tố" thành "$k$ vị trí cuối" ở `s04-11`.

---

## Kế hoạch trang sau sửa (13 trang, phần giảng 72/72)

| Mã mới | Nội dung | Thay đổi |
|---|---|---|
| `s04-00` | tiêu đề mạch | giữ |
| `s04-01` | tính chất | câu kết; H11 còn 7 nhãn, thêm "vẫn chung σ" |
| `s04-02` | ý tưởng | "cỡ là số bit 1"; hai lý do; bỏ "6 cặp thay 25 bit"; nhãn "+6 bit 1" |
| `s04-03` | thùng và sáu quy tắc | tiêu đề tiếng Việt; định nghĩa biểu diễn DGIM; $\lvert b\rvert$ |
| `s04-04` | listing | "trong ba" |
| `s04-05` ▶ | chạy tay cập nhật | bảng chữ số theo lượt; câu hỏi hai lựa chọn; lý do có cặp cụ thể |
| `s04-06` ▶ | chạy tay truy vấn | H14 bốn lớp ("không biết", rồi kiểm tra); dòng trực quan |
| `s04-07` | cài đặt | thùng hết hạn trên dòng bit của $\mathrm a$ |
| `s04-08` | tính đúng | bất biến đủ ba vế, bước chuyển |
| `s04-09` | cận sai số (cũ `s04-10`) | "tất định" |
| `s04-10` | ý tưởng chứng minh (cũ `s04-11`) | dòng cầu sang cải tiến |
| `s04-11` | chi phí (cũ `s04-09`) | lý do cỡ $\le N$; so với 125 MB; "tốt nhất" |
| `s04-12` | bài tập | dòng kiểm tra bằng chữ số |

---

## Kiểm số liệu

Tôi tính lại mọi số trên mặt trang và tất cả đều khớp ghi chú:
- mười bit cuối `0110010110` có 5 bit 1; $T=4$, $\widehat y_{10}=6$, $\pi=1$;
- chip của H13: $(2,r-4)$, $(2,r-1)$, $(1,r+1)$;
- $\lfloor\log_2 10^9\rfloor=29$; 60 thùng; $30+5=35$ bit mỗi thùng; $2\,130$ bit; 30 lượt gộp xấu nhất;
- lời giải Bài tập 09.5, với tổng cỡ từ 9 lên 11.

Số mới ở đề xuất `s04-07` (dòng bit của $\mathrm a$, $N=8$) và bảng chữ số của `s04-05` và `s04-12` do tôi tự tính, cần đưa vào mục 9 và kiểm bằng `dgim.py`.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
