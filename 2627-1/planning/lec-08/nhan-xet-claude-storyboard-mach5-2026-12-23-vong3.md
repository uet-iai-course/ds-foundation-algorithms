# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chọn số hàm băm và cỡ mảng bit", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chọn số hàm băm và cỡ mảng bit", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét vòng 3: storyboard mạch 5 "Chọn số hàm băm và cỡ mảng bit" (Bài 08)

## Tóm tắt

Bản này đã sửa gần hết bốn chỗ hổng lớn mà lần trước nêu:
- Ở `s05-02`, dòng Hệ quả 08.29 đã lên mặt trang.
- Ở `s05-05`, lý do của bước *kiểm lại* đã đứng trước listing.
- Ở `s05-04` và `s05-06`, $p_0$ đã có nghĩa và kết cục 1,25 GB đã hiện trên trang.
- Ở `s05-07`, bất biến đã được phát biểu.

Nhãn bước NT-DSFA-14 cũng đã sửa. Mạch còn giữ đúng 9 trang.

Những gì còn phải sửa thì nhỏ hơn, nhưng vẫn làm sinh viên vấp:
1. **Chú giải (2) của `s05-04` đặt sai chỗ.** Nhãn "bit mỗi bit thử" gắn vào $\ln2$. Thật ra $\ln2$ là số bit thử trên một bit mỗi khóa; "bit mỗi bit thử" là $1/\ln2\approx1{,}44$. Dòng thay số lại dùng $1{,}4427$, nên số và nhãn không khớp nhau.
2. **Một hồi quy ở `s05-02`.** Khi bỏ $p(k^*)=2^{-k^*}$ khỏi dòng Định lý, dạng tổng quát của nó biến mất khỏi mặt trang. Thế mà `s05-04` lại mở bằng chính $2^{-k^*}\le p_0$.
3. **Bài toán ngược vẫn chưa được phát biểu thành bài toán.** Trên trang không có câu "cho $p_0$, tìm $\beta$ nhỏ nhất". $p_0$ được định nghĩa là "tỷ lệ thư lạ tới đĩa", tức là tỷ lệ thật, chứ không phải mức cho phép.
4. **Bước 3 của `s05-07` mất lý do.** Câu "bị bác thì không $k$ nguyên nào đạt" đúng vì CHỌN-K trả $k$ tốt nhất. Ý này đã chuyển sang ghi chú diễn giả, nên trên trang không còn.

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" của `s05-00` đến `s05-08` và hai hình H15, H16 (đặc tả ở mục 5 của `storyboard-chung.md`).

### 1.1. Ý đồ của mạch

Bộ lọc thư ở mạch trước có 8 bit cho mỗi địa chỉ. Với một hàm băm, dương giả khoảng 12%. Mạch này hỏi hai điều:
- dùng bao nhiêu hàm băm thì dương giả nhỏ nhất (`s05-01` đến `s05-03`); câu trả lời là chọn sao cho nửa mảng là bit 1;
- nếu muốn dương giả không quá một mức cho trước thì cần bao nhiêu bit cho mỗi khóa (`s05-04`).

Hai câu trả lời được gói thành thủ tục định cỡ. Thủ tục được chạy tay với hai mức 1% và 2,15%: mức 1% cần 1,25 GB, nhiều hơn 1 GB của mạch 4. Sau đó là chứng minh thủ tục trả số bit nhỏ nhất, rồi bài luyện khi danh sách tăng gấp đôi.

Những chỗ còn thiếu:
- **Câu hỏi thứ hai chỉ đoán được** qua lead của `s05-00`, từ khóa "bài toán ngược" và tiêu đề `s05-04`. Vì sao phải tìm $\beta$ *nhỏ nhất* (vì bộ nhớ là cái giá phải trả): không rút ra được từ trang chiếu (`s05-04`).
- **$p_0$ là mức cho phép:** không rút ra được từ trang chiếu (`s05-04`). Dòng "$p_0$: tỷ lệ thư lạ tới đĩa" đọc như tỷ lệ đo được, không như mục tiêu. Chữ "mục tiêu" chỉ có ở tiêu đề.

### 1.2. Từng phương pháp

**(a) Số hàm băm tối ưu với $k$ thực (Định lý 08.28; `s05-01` đến `s05-03`)**
- *Ý tưởng một câu:* chọn $k$ để đúng nửa mảng là bit 1.
- *Bằng lời:* thêm một hàm băm thì khóa lạ phải gặp thêm một bit thử bằng 1, nên khó lọt hơn. Nhưng lúc xây, mỗi hàm băm cũng đặt thêm bit 1, nên mảng đầy hơn. Trên H15, dải trên cho thấy $p$ giảm tới khoảng 5,5 rồi tăng; dải dưới cho thấy mật độ bit 1 chạm 1/2 đúng ở vạch đó. Tại đó mỗi bit thử lọt với xác suất 1/2, nên $p=(1/2)^{5{,}545}\approx0{,}02142$.
- *Vì sao đúng (`s05-03`):* đổi sang $\theta$, tỷ lệ bit 0 (trục H16), và dùng $k=-\beta\ln\theta$ ghi trên dấu bằng. Hàm $g$ lớn thì $p$ nhỏ. $g$ không đổi khi đổi vai bit 0 và bit 1, và tăng ở nửa trái (thấy trên hình), nên đỉnh nằm ở $\theta=1/2$, tức $k^*=\beta\ln2$. Ba chấm trên H16 mang cả $k$ lẫn $p$, nên thấy ngay đỉnh của $g$ là đáy của H15. **Kể lại được.**
- *Chỗ hổng nhỏ:* dạng tổng quát $p(k^*)=(1/2)^{k^*}$ chỉ còn ở một số cụ thể $(1/2)^{5{,}545}$. Sinh viên phải tự khái quát trước khi sang `s05-04`. Lý do $g$ tăng ở nửa trái: không rút ra được từ trang chiếu (`s05-03`), nhưng chấp nhận được ở trang ý tưởng chứng minh.
- *Khác cách trước:* mạch 4 cho sẵn $k$; ở đây $k$ được chọn theo $\beta$.

**(b) CHỌN-K (`s05-02`, `s05-05`)**
- *Ý tưởng một câu:* $k$ phải nguyên, nên lấy số nào tốt hơn trong hai số nguyên kề $k^*$.
- *Bằng lời:* nhân $\beta$ với ln 2. Nếu kết quả nhỏ hơn 1 thì dùng một hàm băm. Nếu không, tính dương giả ở số nguyên ngay dưới và ngay trên, rồi lấy số cho dương giả nhỏ hơn. Với $\beta=8$: so 5 và 6, được 6.
- *Vì sao hai số kề là đủ:* đã có dòng Hệ quả ngay dưới câu "giảm tới $k^*$ rồi tăng", nên sinh viên chăm chú sẽ nối được. Nhưng trang không có chữ nối ("vì vậy"), và trên H15 hai chấm $k=5$, $k=6$ cao bằng nhau (chênh $0{,}0001$ trên thang 0–0,12). Vì thế nhãn "k = 6" là điều hình *nói* chứ hình không *cho thấy*. Lý do của nhánh $k^*<1$: không rút ra được từ trang chiếu (`s05-05`).
- *Chi phí:* $O(1)$, đọc được ở `s05-05`.

**(c) ĐỊNH-CỠ-BLOOM (`s05-04` đến `s05-07`)**
- *Ý tưởng một câu:* lấy số bit tối thiểu tính cho $k$ thực, làm tròn lên, kiểm lại với $k$ nguyên; chưa đạt thì thêm một bit mỗi khóa.
- *Bằng lời:* đọc được từ listing `s05-05` và bảng `s05-06`.
- *Vì sao phải kiểm lại:* dòng đầu `s05-05` nói "$\beta^*$ chỉ đủ khi $k$ thực". Chuỗi $0{,}02142<0{,}0215<0{,}021577$ ở `s05-06` cho thấy khe hở do làm tròn $k$. **Kể lại được.**
- *Vì sao kết quả nhỏ nhất (`s05-07`):* bất biến "mọi số nguyên nhỏ hơn $\beta$ đều không đạt", đúng lúc đầu, giữ được khi tăng. Hình dạng lập luận đã rõ. Còn thiếu hai mắt xích:
  - vì sao một lần *kiểm lại* thất bại đủ để kết luận "không $k$ nguyên nào đạt" (vì CHỌN-K trả $k$ tốt nhất): không rút ra được từ trang chiếu (`s05-07`);
  - câu kết "lúc dừng, $\beta$ đạt và mọi số nhỏ hơn không đạt, nên nhỏ nhất": sinh viên phải tự ghép.
- *Dừng:* cận $2^{-\lfloor\beta\ln2\rfloor}$ về 0 nên vòng lặp dừng. Lý do của cận nằm ở ghi chú diễn giả; chấp nhận được.
- *Chi phí:* mỗi vòng $O(1)$, bộ nhớ $O(1)$, số vòng có công thức. Ví dụ cho thấy 1 vòng và 2 vòng. Số vòng xấu nhất: không rút ra được từ trang chiếu (`s05-05`).
- *Bảo đảm cho $p_{FP}$ thật:* sinh viên tự so được $0{,}008229$ với $0{,}01$, nhưng trang không kết luận "mục tiêu đạt cho xác suất thật".
- *Khác CHỌN-K:* CHỌN-K giữ $\beta$ cố định; ĐỊNH-CỠ-BLOOM đổi $\beta$ và gọi CHỌN-K ở mỗi vòng. **Kể lại được.**

### 1.3. Từng công thức chính

| Công thức (trang) | Kể lại được từ mặt trang | Chỗ không rút ra được |
|---|---|---|
| $p(k)=(1-e^{-k/\beta})^k$ (`s05-01`, `s05-02`) | $\beta$ là số bit mỗi khóa. (1) là mật độ bit 1, tức xác suất một bit thử bằng 1. (2) là số bit thử. Lấy (1) mũ (2) được xác suất khóa lạ gặp toàn bit 1. Thuật ngữ "bit thử" giờ thống nhất ở `s05-01`, `s05-02`, `s05-04` và H15. | Đủ. |
| $k^*=\beta\ln2$ (`s05-02`, `s05-03`) | Mật độ bằng 1/2 khi $e^{-k/\beta}=1/2$, tức $k=\beta\ln2$. | Đủ, nhưng phải ghép từ hai trang. |
| $p(k^*)=2^{-k^*}$ (`s05-02`) | Có $(1/2)^{5{,}545}$ cùng "nửa mảng là bit 1". | **Dạng tổng quát không còn trên trang** (`s05-02`), trong khi `s05-04` dùng nó. |
| $\ln p=-\beta\,g(\theta)$ (`s05-03`) | $\theta$ là tỷ lệ bit 0; nhờ $k=-\beta\ln\theta$ trên dấu bằng, $g$ lớn thì $p$ nhỏ. | Đủ. |
| $\beta^*=\log_2(1/p_0)/\ln2$ (`s05-04`) | (1) là số bit thử cần có, mỗi bit lọt 1/2: kể được. Chuỗi suy từ $2^{-k^*}\le p_0$ có trên trang. | **(2) không khớp:** nhãn "bit mỗi bit thử" gắn vào $\ln2\approx0{,}69$, còn dòng thay số nhân với $1{,}4427=1/\ln2$. Sinh viên không biết số nào là (2) (`s05-04`). Câu "thêm 4,8 bit" chỉ suy được nếu thấy $6{,}644=2\cdot3{,}32$ rồi nhân với $1{,}44$. |
| $\beta-\lceil\beta^*\rceil+1$ vòng (`s05-05`) | Đếm số giá trị $\beta$ được thử. | $\beta$ là giá trị trả về hay giá trị đang thử: chưa rõ. |
| $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$ (`s05-07`) | Vế phải về 0, nên vòng lặp dừng. | Lý do của cận: để ở ghi chú diễn giả, chấp nhận được. |
| Chuỗi $0{,}02142<0{,}0215<0{,}021577<0{,}021679$ (`s05-06`) | Đáy với $k$ thực nằm dưới $p_0$, còn hai giá trị $k$ nguyên nằm trên, nên $\beta=8$ bị bác. | Đủ. Đây là chỗ tốt nhất của bản này. |

**Năm chỗ cần sửa trước hết:**
1. Chú giải (2) và dạng công thức $\beta^*$ (`s05-04`).
2. Đưa $p(k^*)=(1/2)^{k^*}$ trở lại `s05-02`.
3. Phát biểu bài toán ngược; $p_0$ là mức cho phép (`s05-04`).
4. Lý do "CHỌN-K trả $k$ tốt nhất" ở bước 3 của `s05-07`.
5. Chữ nối "vì vậy" ở dòng Hệ quả `s05-02`, cùng một ô phóng to quanh $k=5,6$ trên H15.

---

## 2. Đối chiếu với nhận xét lần trước

| # | Đề xuất lần trước | Trang | Tình trạng | Đánh giá |
|---|---|---|---|---|
| 1 | Hai câu hỏi ở lead hay từ khóa | `s05-00` | Một phần | Có từ khóa "bài toán ngược" (phương án dự phòng). Lead vẫn là khẳng định, báo trước đáp án. |
| 2 | Thống nhất thuật ngữ "bit thử" | `s05-01`, `s05-02`, `s05-04`, H15 | Đã làm | Tốt. |
| 3 | Vẽ lại H15 thành hai dải | `s05-01` | Đã làm (mục 5) | Đúng ý. Trường "Hình" của trang vẫn chỉ ghi "vòng 1", chưa khớp mục 5. Hai chấm 5 và 6 vẫn không phân biệt được (mục 5 bên dưới). |
| 4 | Tách hai dòng thay số $k$ thực / $k$ nguyên | `s05-02` | Đã làm | Tốt. |
| 5 | Dòng Hệ quả 08.29 | `s05-02` | Đã làm phần lớn | Có dòng, nhưng thiếu "Vì vậy". Đây là phần mang lý do. |
| 6 | Bỏ $p(k^*)=2^{-k^*}$ khỏi dòng Định lý | `s05-02` | Đã làm, **sinh hồi quy** | Dòng hiển thị chỉ có số cụ thể; dạng tổng quát mất. Lỗi này một phần do đề xuất lần trước. |
| 7 | Chú giải (2) "số bit thử" | `s05-02` | Đã làm | Tốt. |
| 8 | $k=-\beta\ln\theta$ trên dấu bằng | `s05-03` | Đã làm | Tốt. |
| 9 | Sửa "1–4" thành "1–3" | `s05-03` | Một phần | Mặt trang đã sửa. Quyết định vẫn ghi "bốn bước đánh số". |
| 10 | H16: ba chấm mang $k$ và $p$; khớp mục 5 | `s05-03` | Đã làm | Tốt. Đủ 7 nhãn; đã kiểm số $g$ và $e^{-8g}$. |
| 11 | "Đặt $p_0$: tỷ lệ thư lạ tới đĩa" | `s05-04` | Một phần | Có nghĩa, nhưng thiếu "Đặt" (NT9) và thiếu ý "cho phép". |
| 12 | Chú giải (2) mang nghĩa "mỗi hàm băm 1,44 bit" | `s05-04` | **Làm sai chỗ** | "bit mỗi bit thử" đúng nghĩa với $1/\ln2$, nhưng lại gắn vào $\ln2$. |
| 13 | Dòng thay số theo dạng (1)·(2) | `s05-04` | Đã làm | Tốt, nhưng công thức vẫn ở dạng chia, nên không đặt được số cạnh nhãn. |
| 14 | Câu "4,8 bit" tự suy được | `s05-04` | Một phần | Cần thêm $3{,}32\cdot1{,}44$. |
| 15 | Lý do của *kiểm lại* trước listing | `s05-05` | Đã làm | Tốt. |
| 16 | Đầu ra có chữ "đạt" | `s05-05` | Đã làm | |
| 17 | Chi phí: bộ nhớ; bỏ trỏ tới ví dụ; $\beta$ là giá trị trả về | `s05-05` | Phần lớn | Thiếu "$\beta$ trả về". |
| 18 | Xấu nhất 3 vòng, hoặc ghi "để vòng sau" | `s05-05` | Chưa làm | Quyết định không ghi lý do. |
| 19 | Tiêu đề "bộ lọc thư cho hai tỷ lệ mục tiêu" | `s05-06` | Đã làm | |
| 20 | Ô *kiểm lại*: "bit", "1,25 GB" | `s05-06` | Đã làm | |
| 21 | Ô *chọn k* có $p(5)>p(6)$; nhãn hàng vòng 2 | `s05-06` | Đã làm | |
| 22 | Lời giải dạng chuỗi bất đẳng thức, thay H22 | `s05-06` | Đã làm | Tốt nhất vòng này. Bỏ được cả chữ "đạt" dễ hiểu nhầm. |
| 23 | Việc nối với dòng $k$ nguyên của `s05-02` | `s05-06` | Đã làm | |
| 24 | Bất biến, lúc đầu, khi tăng, dừng | `s05-07` | Đã làm | Đúng hình dạng. Bước 3 mất lý do khi bỏ "(Hệ quả 08.29)". |
| 25 | Lưu ý có "$<0{,}01$" | `s05-07` | Chưa làm | |
| 26 | `s05-08` giữ nguyên | `s05-08` | Đã giữ | |
| 27 | Mở rộng Việc của `s05-04` thành chạy đủ thuật toán ($\beta=15$, $k=10$) | `s05-04` | Chưa làm | ĐỊNH-CỠ-BLOOM vẫn không có bài luyện trọn. |
| 28 | Sửa nhãn bước NT-DSFA-14 | mọi trang | Đã làm | Còn lệch nhẹ giữa `s05-02` và `s05-03` (mục 3). |

**Tổng:** 17 đề xuất đã làm (có 2 đề xuất làm phần lớn), 6 làm một phần, 1 làm sai chỗ, 4 chưa làm. Ba chỗ "vì sao" lớn của lần trước (CHỌN-K, kiểm lại, bất biến) đều đã lên trang. Phần còn lại phần lớn sửa bằng công thức hiển thị hay tiêu đề, không tốn số đếm.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 5 là cải tiến, nên đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Mạch có thêm trang chứng minh và trang tính đúng vì Định lý 08.28 và Thuật toán 08.32 là kết quả chính (NT6); điều này hợp lệ.

| Bước | Trang | Tình trạng |
|---|---|---|
| 1. Bài toán | `s05-00`, `s05-01` | **Lệch một phần.** Dạng "chọn $k$" có trên trang. Dạng "cho $p_0$, tìm $\beta$ nhỏ nhất" (ghi chú, đoạn mở §5) chưa được phát biểu ở trang nào. |
| 2. Ví dụ | `s05-01` ($\beta=8$) | Đạt. |
| 3. Ứng dụng | mạch 1 (`s01-15`) | Đạt. Không lặp Cassandra; "thư lạ tới đĩa" là ví dụ, không phải ứng dụng. |
| 4. Tính chất có chứng minh | `s05-02`, `s05-03`, `s05-04` | Đạt nội dung. **Nhãn lệch nhẹ:** `s05-02` ghi "4–5" vì dòng Hệ quả được coi là ý tưởng CHỌN-K, trong khi chứng minh (bước 4) nằm ở `s05-03` sau đó. Đề xuất ghi `s05-02` là "bước 4 (Định lý 08.28; Hệ quả 08.29, tính chất của $k$ nguyên)". Khi đó trình tự là 1–2 → 4 → 4 → 4–5 → 6 → ▶ → 8 → 10, tăng đều. |
| 5. Ý tưởng | `s05-02` (CHỌN-K), dòng đầu `s05-05` (ĐỊNH-CỠ) | Đạt. CHỌN-K còn thiếu chữ nối lý do. |
| 6. Mã giả | `s05-05` | Đạt: hai thủ tục có tên, ĐỊNH-CỠ-BLOOM gọi CHỌN-K, nhãn ▷ trùng tên fragment. |
| ▶ Chạy tay ngay sau mã giả | `s05-06` | Đạt: hiện dần theo hàng, "Lời giải:" là fragment cuối. Chưa ghi ô nào được tô ở mỗi lượt (quy ước mục 2). |
| 7. Cài đặt | ghi chú diễn giả | Đạt theo vòng rút gọn, không mã trên trang. |
| 8. Đánh giá | `s05-05`, `s05-07` | **Lệch một phần.** Đã có bất biến, thời gian và bộ nhớ. Thiếu tốt nhất và xấu nhất. Ví dụ ngầm cho tốt nhất là 1 vòng. Xấu nhất 3 vòng suy được từ mục "Dừng" của ghi chú: $\beta\ge\beta^*+1/\ln2$ là đủ, nên $\beta\le\lceil\beta^*\rceil+2$. Nhưng ghi chú chưa viết hệ quả này (P1). Dòng chi phí đứng trước chạy tay; chấp nhận được với vòng rút gọn. |
| 9. Cải tiến | `s05-04` | Đạt về ý: định cỡ là bước tiếp theo của chọn $k$. |
| 10. Bài tập | `s05-08` | Đạt vị trí. Chỉ luyện CHỌN-K; ĐỊNH-CỠ-BLOOM chưa có bài luyện trọn. |

---

## 4. Góp ý theo trang

Không thêm, không bỏ trang. Phần giảng giữ 72/72. Số đếm dưới đây là ước lượng theo mục 2 của `storyboard-chung.md`; phải đo lại bằng `deck_lint.py`.

### `s05-00`: lead thành hai câu hỏi (không tính số đếm)
- Đề xuất lead: "Mấy hàm băm cho dương giả nhỏ nhất, và mấy bit mỗi khóa đủ cho một mức dương giả cho phép?"
- Lead hiện tại trả lời trước cả hai câu hỏi, nên sinh viên không thấy mạch đi tìm gì. Nếu quy ước buộc lead là câu khẳng định, dùng tiêu đề `s05-04` để đặt câu hỏi thứ hai (xem dưới).

### `s05-01`: giữ nguyên mặt trang
- Đồng bộ trường "Hình" với mục 5 (hai dải, vòng 2).
- Thêm ô phóng to cho H15 (mục 5 bên dưới).

### `s05-02`: đưa dạng tổng quát trở lại, nối lý do của Hệ quả
- Dòng thay số $k$ thực thành (không tính số đếm):
  $p(\tC{k^*})=(1/2)^{\tC{k^*}};\quad \beta=8:\ \tC{k^*}=8\ln2\approx5{,}545,\ p(\tC{k^*})\approx0{,}02142$
- Dòng Hệ quả: "**Hệ quả 08.29.** Vì vậy chỉ so hai số nguyên kề $k^*$: $k=6$." Số đếm 12 lên 13, trang 40/40.
- Lợi ích:
  - "Vì vậy" nối thẳng với "giảm tới $k^*$ rồi tăng" ở dòng Định lý;
  - `s05-04` có chỗ dựa cho $2^{-k^*}\le p_0$.

### `s05-03`: sửa Quyết định
- "bốn bước đánh số" thành "ba bước; dòng trở lại $k$ ở công thức hiển thị".

### `s05-04`: phát biểu bài toán ngược, sửa chú giải (2)
- **Tiêu đề** (không tính): "Bài toán ngược: số bit mỗi khóa nhỏ nhất cho tỷ lệ mục tiêu" (14 âm tiết).
- **Dòng đầu:** "**Mệnh đề 08.31.** Đặt $p_0$: mức thư lạ cho qua tối đa. Có $k$ thực, $p(k)\le p_0$ $\iff$ $\beta\ge\beta^*$:"
  - Có "Đặt" (NT9), có nghĩa "mức cho phép".
  - "Cho qua" là từ của mạch 4 (H10).
  - Khoảng 18, thêm 2.
- **Công thức ở dạng tích**, để số hạng (2) chính là $1/\ln2$:
  $\beta^*=\underbrace{\log_2(1/p_0)}_{(1)}\cdot\underbrace{\tfrac{1}{\ln2}}_{(2)}=\dfrac{\ln(1/p_0)}{(\ln2)^2}$
  - Chú giải giữ nguyên chữ "(1) số bit thử, mỗi bit lọt $1/2$ · (2) bit mỗi bit thử". Giờ nhãn đã đúng với số hạng.
- **Dòng thay số** đặt số dưới đúng ngoặc: $p_0=0{,}01:\ \underbrace{6{,}644}_{(1)}\cdot\underbrace{1{,}4427}_{(2)}\approx9{,}585$
- **Trực quan:** "**Trực quan.** Chia $p_0$ cho 10: thêm $3{,}32\cdot1{,}44\approx4{,}8$ bit."
  - Câu này giờ tự suy được: $\log_210\approx3{,}32$ bit thử, mỗi bit thử 1,44 bit.
  - Bỏ "mỗi khóa" để bớt 2.
  - Số 3,32 cần ghi vào mục 9 (tính lại).
- Ước lượng: 40 + 2 − 2 = khoảng 40/40.
- **Việc của sinh viên:** đổi thành chạy đủ ĐỊNH-CỠ-BLOOM cho $p_0=0{,}001$ (Câu hỏi tự kiểm tra 2: $\beta^*\approx14{,}38$, $\beta=15$, $k=10$, $p\approx0{,}000744$, đạt ở vòng đầu). Đây là bài luyện trọn thuật toán và ví dụ cho trường hợp tốt nhất (1 vòng). Việc này nằm ngoài mặt trang, không tốn số đếm.

### `s05-05`: rõ số vòng, ghi lý do còn để lại
- Chi phí: "$\beta_{\text{trả}}-\lceil\beta^*\rceil+1$ vòng" (cùng một KaTeX, số đếm không đổi).
- Quyết định: ghi "xấu nhất 3 vòng: để vòng sau, cần thêm vào mục 'Dừng' của ghi chú ($\beta\ge\beta^*+1/\ln2$ đủ)". Khi ghi chú đã có, thay dòng Chi phí bằng "…; 1 tới 3 vòng".

### `s05-06`: ghi phần được tô; nối với 1 GB
- Ghi rõ phần tô của từng lượt, theo quy ước mục 2:
  - lượt 3: ô *kiểm lại* cột 0,0215 viền đậm, kèm chữ ">";
  - lượt 4: hàng vòng 2 nền nhạt.
- Ô *kiểm lại* cột 0,01: "…, 1,25 GB thay 1 GB, $k=7$". Thêm 2 (trong ô chỉ tính từ có chữ cái), trang 40/40. Câu này cho thấy mục tiêu 1% buộc phải nới bộ nhớ của mạch 4.

### `s05-07`: nêu lý do ở bước 3, đặt kết luận vào tiêu đề
- Tiêu đề: "Tính đúng: ĐỊNH-CỠ-BLOOM trả số bit nhỏ nhất". Tiêu đề không tính số đếm và vẫn khớp tiền tố "Tính đúng:" để hưởng trần 50. Đây chính là câu kết của lập luận bất biến.
- Mặt trang:
  1. "*Bất biến:* mọi số nguyên dưới $\beta$ đều không đạt." (bớt 1)
  2. "*Lúc đầu:* $\beta<\beta^*$ thì không $k$ thực nào đạt." (giữ nguyên)
  3. "*Khi tăng:* bác $\beta$ với $k$ tốt nhất, nên không $k$ nguyên nào đạt." (thêm 3)
  4. "*Điều kiện dừng:* với $\beta\ge2$, $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$, về 0." (giữ nguyên)
- "**Lưu ý:** $p(k)$ là cận dưới; cận trên: $p_{FP}\le0{,}008229<0{,}01$." (bớt 2)
- Ước lượng: 50 − 1 + 3 − 2 = 50/50.

### `s05-08`: giữ nguyên
- Trang đã 39/40. Câu nối sang mạch 6 ("chọn lại $k$ chỉ hạ từ 0,22 xuống 0,15; phải xây mảng lớn hơn") nên đặt ở ghi chú diễn giả và `s06-00`.

---

## 5. Hình đề xuất

**H15, thêm ô phóng to quanh $k^*$ (`s05-01`, `fpr-curve-slide.svg`)**
- Hai dải giữ như mục 5.
- Góc phải dải trên thêm một ô phóng to:
  - trục dọc 0,0213–0,0218, số nhỏ dưới vạch chia;
  - ba chấm: đáy $k$ thực $0{,}02142$ trên vạch $k^*$; chấm $k=5$ ở $0{,}021679$; chấm $k=6$ ở $0{,}021577$;
  - vạch ngang mảnh tại đáy.
- Một nhãn "hai số kề k*" (5 âm tiết). Tổng 7 nhãn.
- Lợi ích:
  - sinh viên *thấy* 6 thấp hơn 5, và cả hai đều cao hơn đáy (cái giá của làm tròn $k$, khoảng $0{,}0002$, Ví dụ 08.17);
  - hình báo trước chuỗi bất đẳng thức của `s05-06`;
  - dòng Hệ quả của `s05-02` có hình để dựa vào.
- Mọi số đã có trong ghi chú.

**H22 mới, tùy chọn: đọc ngược đồ thị (`s05-04`, `p-nho-nhat-theo-beta-slide.svg`)**
- Trục ngang "β: bit mỗi khóa", từ 4 tới 16. Trục dọc thang log, nhãn "p nhỏ nhất".
- Đường thẳng $e^{-\beta(\ln2)^2}$ (thẳng trên thang log), nhãn "k thực".
- Chấm $\beta=8$: "0,0214".
- Vạch ngang nét đứt "p₀ = 0,01" cắt đường tại $\beta^*\approx9{,}59$. Từ giao điểm, mũi tên xuống trục, rồi mũi tên ngắn sang vạch "β = 10" (làm tròn lên).
- Ngoặc giữa hai mức $0{,}01$ và $0{,}001$ (ứng với $\beta^*$ 9,59 và 14,38), nhãn "+4,8 bit".
- 6 nhãn. Màu `term-c` cho $\beta^*$.
- **Ý nghĩa:** bài toán ngược trở thành "đọc đồ thị theo chiều ngược lại", đi từ trục dọc sang trục ngang. Câu Trực quan thành khẳng định của hình.
- **Cái giá:** trang chuyển sang trần 30, phải cắt khoảng 10 chữ:
  - dòng đầu chỉ còn "**Mệnh đề 08.31.** Có $k$ thực, $p(k)\le p_0$ $\iff$ $\beta\ge\beta^*$:" (9);
  - chú giải còn "(1) số bit thử cần · (2) bit mỗi bit thử" (10);
  - Trực quan (9);
  - nghĩa "mức cho phép" chuyển vào nhãn "p₀ = 0,01" và tiêu đề.
- Các số 0,0214, 9,585, 14,38 có ở ghi chú; giá trị của đường tại $\beta=4$ và $16$ phải ghi vào mục 9.
- Chỉ nên làm nếu muốn đẩy điểm Trực quan hóa. Các sửa đổi bằng chữ ở mục 4 đã đủ để kể lại được.

**Không thêm hình ở `s05-06`.** Chuỗi bất đẳng thức đủ vai "trục số" và giữ trang ở trần 40.

---

## 6. Ngân sách trang

- Không thêm, không bỏ trang. Mạch 5 giữ 9 trang, phần giảng giữ 72/72.
- Hình: giữ 2 (H15 thêm ô phóng to, H16). Lên 3 nếu nhận H22 tùy chọn; số trang không đổi.

| Trang | Thêm | Bù bằng |
|---|---|---|
| `s05-02` | "Vì vậy", dạng tổng quát $p(k^*)$ | công thức hiển thị (không tính); trang 40/40 |
| `s05-04` | "Đặt $p_0$: mức … tối đa" | bỏ "mỗi khóa" ở dòng Trực quan; tiêu đề mang bài toán ngược |
| `s05-06` | "thay 1 GB" | 38 lên 40 |
| `s05-07` | lý do "với $k$ tốt nhất" | "dưới" thay "nhỏ hơn"; gộp "$<0{,}01$"; câu kết vào tiêu đề |

- Phải đo lại `s05-02`, `s05-04`, `s05-06` (đều sát 40) và `s05-07` (sát 50).

---

## 7. Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu":
- bài toán ngược và nghĩa "mức cho phép" của $p_0$ (`s05-04`);
- dạng tổng quát $2^{-k^*}$ (`s05-02`);
- lý do ở bước 3 của `s05-07`;
- số vòng xấu nhất (`s05-05`).

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được từ 9. Ý 3 còn hổng ở chú giải (2) của $\beta^*$, nên "Liên kết ví dụ–toán" cũng chưa được từ 9. So với lần trước, mọi tiêu chí đều tăng. Tăng rõ nhất là ba chỗ "vì sao" và chuỗi khe hở ở `s05-06`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
