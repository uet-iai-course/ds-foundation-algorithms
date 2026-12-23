# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chọn số hàm băm và cỡ mảng bit", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d3e7583` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà soát lần hai: storyboard mạch 5, "Chọn số hàm băm và cỡ mảng bit" (Bài 08)

Bản này sửa đúng những chỗ quan trọng nhất của lần trước:
- `s05-01` có dòng thay số.
- `s05-02` có giá trị $0{,}02142$.
- `s05-03` có chuỗi đẳng thức đầy đủ, H16 nối được với $k$.
- `s05-04` có chuỗi suy ra $\beta^*$.
- `s05-05` có chi phí.
- `s05-06` có thứ tự fragment đúng NT33.
- `s05-07` sửa câu "Bảo đảm".

Còn bốn chỗ hổng khiến sinh viên chưa tự kể lại được:
- vì sao CHỌN-K chỉ so hai số kề;
- vì sao phải *kiểm lại* (lý do này chưa đứng trước listing);
- $p_0$ có nghĩa gì với bộ lọc thư, và kết cục 1,25 GB;
- bất biến của vòng tăng $\beta$.

Nhãn bước NT-DSFA-14 vẫn chưa sửa.

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" của `s05-00` đến `s05-08` và hai hình H15, H16.

### 1.1. Ý đồ của mạch

Ở mạch trước, bộ lọc thư có 8 bit cho mỗi địa chỉ. Một hàm băm cho dương giả khoảng 12%. Mạch này hỏi hai điều:
- dùng bao nhiêu hàm băm thì dương giả nhỏ nhất (`s05-01` đến `s05-03`; câu trả lời là lúc nửa mảng là bit 1);
- nếu đặt trước một mức dương giả thì cần bao nhiêu bit cho mỗi khóa (`s05-04`).

Hai câu trả lời được gói thành thủ tục định cỡ, chạy tay cho hai mức 1% và 2,15%, chứng minh đúng, rồi luyện khi danh sách tăng gấp đôi (`s05-05` đến `s05-08`).

Chỗ chưa kể được:
- **Câu hỏi thứ hai chỉ đoán được qua lead của `s05-00`** ("tỷ lệ mục tiêu quyết định số bit mỗi khóa"). `s05-01` chỉ nêu câu hỏi chọn $k$. Bài toán ngược không được phát biểu thành bài toán ở đâu cả: `s05-04` vào thẳng Mệnh đề.
- **$p_0$ là gì, và vì sao phải đạt nó:** không rút ra được từ trang chiếu (`s05-04`). Không câu nào nối $p_0$ với "tỷ lệ thư lạ đi tới bước tra đĩa" của mạch 4. $p_0$ cũng không được mở bằng "Đặt", trong khi $\beta$ ở `s05-01` thì có.
- **Kết cục cho bộ lọc thư:** không rút ra được từ trang chiếu (`s05-06`). Ô *kiểm lại* ghi "$n=10^{10}$" nhưng không ghi đơn vị bit, không ghi 1,25 GB. Sinh viên không thấy được điều đáng nhớ nhất: mức 1% cần nhiều hơn 1 GB của mạch 4.

### 1.2. Từng phương pháp

**(a) Số hàm băm tối ưu theo $k$ thực (Định lý 08.28; `s05-01`–`s05-03`)**
- *Ý tưởng một câu:* chọn $k$ để đúng nửa mảng là bit 1.
- *Bằng lời:* mỗi hàm băm thêm một bit mà khóa lạ phải gặp bit 1, nên khó lọt hơn. Nhưng lúc xây, mỗi hàm băm cũng đặt thêm bit 1, nên mảng đầy hơn. Trên H15, $p$ giảm tới khoảng 5,5 rồi tăng, và đường mật độ bit 1 chạm 1/2 đúng tại đó. Tại điểm này mỗi bit thử lọt với xác suất 1/2, nên $p=(1/2)^{k^*}$. Ghép chú giải (1) "mật độ bit 1" với dòng Trực quan thì kể lại được.
- *Vì sao đúng (`s05-03`):* đổi sang $\theta$, là tỷ lệ bit 0 (nhãn trục H16). Hàm $g$ không đổi khi đổi vai bit 0 và bit 1, và tăng ở nửa trái (thấy trên hình). Vậy đỉnh nằm ở $\theta=1/2$, tức $k^*=\beta\ln2$. Kể lại được.
- *Chỗ hổng:* dấu bằng thứ hai của chuỗi $\ln p=k\ln(1-\theta)=-\beta\ln\theta\cdot\ln(1-\theta)$ cần $k=-\beta\ln\theta$, nhưng điều này không có trên trang. Không rút ra được từ trang chiếu (`s05-03`).
- *Khác cách trước:* mạch 4 cho sẵn $k$; ở đây $k$ được chọn theo $\beta$.

**(b) CHỌN-K (`s05-02`, `s05-05`)**
- *Ý tưởng một câu:* $k$ phải nguyên, nên lấy số nào tốt hơn trong hai số nguyên kề $k^*$.
- *Bằng lời (từ listing):* nhân $\beta$ với ln 2. Nếu kết quả nhỏ hơn 1 thì dùng một hàm băm. Nếu không, so dương giả ở số nguyên ngay dưới và ngay trên rồi lấy số cho dương giả nhỏ hơn.
- *Vì sao hai số kề là đủ:* **không rút ra được từ trang chiếu** (`s05-02`, `s05-05`). `s05-02` có $p(5)$, $p(6)$ nhưng không có câu "$p$ giảm rồi tăng, nên các số xa hơn còn tệ hơn", cũng không kết luận "chọn 6". Lý do của nhánh $k^*<1$ cũng không có.
- *Chi phí:* $O(1)$, đọc được từ dòng Chi phí của `s05-05`.

**(c) ĐỊNH-CỠ-BLOOM (`s05-04`–`s05-07`)**
- *Ý tưởng một câu:* lấy số bit tối thiểu tính cho $k$ thực, làm tròn lên, kiểm lại với $k$ nguyên, chưa đạt thì thêm một bit mỗi khóa.
- *Bằng lời:* đọc được từ listing `s05-05` và bảng `s05-06`.
- *Vì sao phải kiểm lại:* dòng đầu `s05-05` chỉ nói *làm gì*. Lý do chỉ xuất hiện **sau** ví dụ, ở dòng Lời giải của `s05-06`: với $k$ thực được $0{,}02142$, với $k=6$ chỉ được $0{,}021577$. Trước listing thì **không rút ra được từ trang chiếu** (`s05-05`). Vì thế "Việc của sinh viên" của `s05-05` ("chỉ vì sao cần vòng lặp") chưa làm được tại trang đó.
- *Vì sao kết quả nhỏ nhất:* hai mục 1 và 2 của `s05-07` có đủ ý. Nhưng sinh viên phải tự ghép thành lập luận "bắt đầu từ chỗ chắc chắn chưa đủ, thử tăng dần, số đạt đầu tiên là số nhỏ nhất". Câu bất biến không có (`s05-07`).
- *Dừng:* mục 3 của `s05-07` nêu cận nhưng không nêu lý do. Ở trang tính đúng thì chấp nhận được.
- *Chi phí:* mỗi vòng $O(1)$, số vòng đọc được. Bộ nhớ và số vòng xấu nhất: không rút ra được từ trang chiếu (`s05-05`).
- *Bảo đảm cho $p_{FP}$ thật:* dòng "Lưu ý" của `s05-07` đủ cho đại ý, nhưng chưa viết vế "$<0{,}01$".
- *Khác CHỌN-K:* CHỌN-K giữ $\beta$ cố định; ĐỊNH-CỠ-BLOOM đổi $\beta$ và gọi CHỌN-K ở mỗi vòng. Kể lại được.

### 1.3. Từng công thức chính

| Công thức (trang) | Kể lại được từ mặt trang | Chỗ không rút ra được |
|---|---|---|
| $p(k)=(1-e^{-k/\beta})^k$ (`s05-01`, `s05-02`) | $\beta$ là số bit mỗi khóa. (1) là mật độ bit 1, tức xác suất một bit thử bằng 1. (2) là số bit thử. Lấy (1) mũ (2) được xác suất khóa lạ gặp toàn bit 1, tức là lọt. | Cùng một thứ có ba tên: "bit phải là 1" (`s05-01`), "số bit phải bằng 1" (`s05-02`), "bit thử" (H15, `s05-04`). Sinh viên dễ tưởng đó là ba khái niệm. |
| $k^*=\beta\ln2$, $p(k^*)=2^{-k^*}$ (`s05-02`) | Tại $k^*$ mật độ bằng 1/2, mũ $k^*$ lần được $(1/2)^{k^*}$. $\beta\ln2$ suy ra từ $\theta=1/2$ ở `s05-03`. | Đủ, nhưng phải ghép từ hai trang. |
| $\ln p=-\beta\,g(\theta)$ (`s05-03`) | $\theta$ là tỷ lệ bit 0 (H16); $g$ lớn thì $p$ nhỏ. | Thiếu $k=-\beta\ln\theta$ (`s05-03`). |
| $\beta^*=\log_2(1/p_0)/\ln2$ (`s05-04`) | (1) là số bit thử cần có, mỗi bit lọt 1/2: kể được. (2) suy được bằng đại số từ $k^*=\beta\ln2$. | Chú giải (2) "từ $k^*=\beta\ln2$" chỉ nói lấy từ đâu, không nói nghĩa: mỗi hàm băm cần $1/\ln2\approx1{,}44$ bit mỗi khóa. Dòng thay số viết $\ln100/0{,}4805$, không theo dạng (1)/(2), nên không đặt số cạnh chú giải được. Câu "thêm khoảng 4,8 bit" không rút ra được (`s05-04`). |
| $\beta-\lceil\beta^*\rceil+1$ vòng (`s05-05`) | Đếm số giá trị $\beta$ được thử. | $\beta$ ở đây là $\beta$ trả về hay $\beta$ đang thử: chưa rõ. "1 và 2 ở ví dụ" trỏ tới ví dụ chưa xem. |
| $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$ (`s05-07`) | Vế phải về 0, nên vòng lặp dừng. | Lý do của cận: chấp nhận để ở ghi chú diễn giả. |
| Cận dưới và cận trên (`s05-07`) | *Kiểm lại* dùng cận dưới, nên tự nó chưa bảo đảm gì; cận trên $0{,}008229$ mới bảo đảm cho mức 1%. | Thiếu "$<0{,}01$". |

**So với lần trước,** sinh viên đã kể được bốn điều: vì sao nửa mảng bit 1 cho $(1/2)^{k^*}$; $(\ln2)^2$ từ đâu ra; vì sao $\beta=8$ bị bác (sau ví dụ); chi phí mỗi vòng.

**Bốn chỗ cần sửa trước hết:**
1. Lý do CHỌN-K chỉ so hai số kề (`s05-02`, `s05-05`).
2. Lý do của bước *kiểm lại* phải đứng trước listing, và khe hở giữa $k$ thực và $k$ nguyên phải nhìn thấy được (`s05-05`, `s05-06`).
3. Nghĩa của $p_0$ và kết cục 1,25 GB (`s05-04`, `s05-06`).
4. Bất biến của vòng tăng $\beta$ (`s05-07`).

---

## 2. Đối chiếu với nhận xét lần trước

| # | Đề xuất lần trước | Trang | Tình trạng | Đánh giá |
|---|---|---|---|---|
| 1 | Dòng "Hai câu hỏi" | `s05-01` | Chưa làm | Lead `s05-00` gợi một nửa. Bài toán ngược vẫn không được phát biểu. |
| 2 | Nói rõ chiều của từng hiệu ứng | `s05-01` | Đã làm | Tốt: "$p$ giảm … $p$ tăng". Thuật ngữ còn lệch với H15 ("bit thử"). |
| 3 | Dòng số thành công thức hiển thị | `s05-01` | Đã làm | Số đếm 23/30, có chỗ trống. |
| 4 | H15 thêm đường mật độ bit 1 | `s05-01` | Đã làm (đặc tả) | Đúng ý. Hai trục tung chung một khung dễ đọc nhầm (mục 5). |
| 5 | Thêm $p(k^*)\approx0{,}02142$ | `s05-02` | Đã làm | Tốt. Số này giờ được `s05-06` dùng lại. |
| 6 | Trực quan nối "nửa mảng 1" với $2^{-k^*}$ | `s05-02` | Chưa làm | Chú giải (1) bù được phần lớn; sinh viên vẫn phải tự ghép. |
| 7 | Dòng ý tưởng CHỌN-K (Hệ quả 08.29) | `s05-02` | **Chưa làm** | Chỗ hổng lớn nhất còn lại. Quyết định không ghi lý do bác. |
| 8 | Tiêu đề dạng khẳng định | `s05-02` | Chưa làm | Tùy chọn. |
| 9 | $\theta$ là tỷ lệ bit 0, $k=-\beta\ln\theta$ | `s05-03` | Một phần | "Tỷ lệ bit 0" nằm ở trục H16 (tốt). Thiếu $k=-\beta\ln\theta$. Chuỗi đẳng thức đã đủ. |
| 10 | Bước 2 "đổi vai bit 0 và bit 1" | `s05-03` | Đã làm | Tốt. |
| 11 | Bước "trở lại $k$" vào công thức hiển thị | `s05-03` | Đã làm | Mặt trang vẫn ghi "danh sách đánh số 1–4", Quyết định ghi "bốn bước", nhưng chỉ có ba mục. |
| 12 | Sửa "Việc của sinh viên" | `s05-03` | Đã làm | Đúng như đề xuất. |
| 13 | H16: trục tỷ lệ bit 0, trục phụ $k$, ba điểm | `s05-03` | Một phần | Có trục và ba điểm. Chưa nối ba điểm với $p$ (thiếu ý "$g$ cao thì $p$ thấp"). Số nhãn vượt 7. Dòng H16 ở mục 5 của `storyboard-chung.md` không có "ba điểm", hai nơi chưa khớp. |
| 14 | Dòng phát biểu bài toán ngược | `s05-04` | Chưa làm | Trang mở bằng Mệnh đề. $p_0$ chưa có "Đặt" (NT9). |
| 15 | Chuỗi suy từ $p(k^*)=2^{-k^*}$ | `s05-04` | Đã làm | Tốt nhất trong các sửa đổi: $\beta^*$ giờ có nguồn gốc. |
| 16 | Chú giải mới (1), (2) | `s05-04` | Một phần | (1) tốt. (2) "từ $k^*=\beta\ln2$" chỉ nói nguồn, chưa nói nghĩa. |
| 17 | Thay số theo dạng $6{,}64\times1{,}44$ | `s05-04` | Chưa làm | Dòng thay số và chú giải không khớp dạng nhau. |
| 18 | Câu "4,8 bit" tự suy được | `s05-04` | Chưa làm | Phụ thuộc mục 17. |
| 19 | Câu ý tưởng trước listing | `s05-05` | Một phần | Có các bước, thiếu lý do ("$\beta^*$ chỉ đủ cho $k$ thực"). |
| 20 | Chi phí dưới listing | `s05-05` | Đã làm | Thiếu bộ nhớ. "1 và 2 ở ví dụ" trỏ tới trang sau. $\beta$ mơ hồ. |
| 21 | Xấu nhất 3 vòng (cần bổ sung ghi chú trước) | `s05-05` | Chưa làm | Hợp lý khi ghi chú chưa có. Nên ghi lý do vào Quyết định. |
| 22 | Đầu ra khớp giá trị trả | `s05-05` | Một phần | Vẫn ghi "$\beta$ nguyên nhỏ nhất" trong khi listing trả $(n,k)$; thiếu chữ "đạt". |
| 23 | "Lời giải:" là fragment cuối | `s05-06` | Đã làm | Bảng mạch đã sửa theo ("fragment 5"). |
| 24 | Câu Lời giải nêu khe hở $k$ thực / $k$ nguyên | `s05-06` | Đã làm | Chữ "đạt" trong "$k$ thực đạt $0{,}02142$" trùng nghĩa với "đạt mục tiêu", dễ đọc nhầm. |
| 25 | Ô kiểm lại ghi $n=10^{10}$ bit (1,25 GB) và $m=10^9$ | `s05-06` | Một phần | Chỉ có $n=10^{10}$, thiếu đơn vị và GB. |
| 26 | Hình H22 (khe $k$ nguyên) | `s05-06` | **Chưa làm** | Không ghi lý do. Mục 4 dưới đây đề xuất cách thay rẻ hơn. |
| 27 | Phát biểu bất biến | `s05-07` | **Chưa làm** | Mục 1 vẫn mang nhãn "Nhỏ nhất" dù thực chất là "lúc đầu". |
| 28 | Sửa câu "Bảo đảm" | `s05-07` | Đã làm phần lớn | Thiếu "$<0{,}01$". |
| 29 | (a) "gấp khoảng 10 lần" | `s05-08` | Đã làm | |
| 30 | (b) nối sang mạch 6 | `s05-08` | Chưa làm | Trang đã 39/40. Mức ưu tiên thấp (mục 4). |
| 31 | Giữ "Việc" $p_0=0{,}001$ ở `s05-04` | `s05-04` | Đã giữ | |
| 32 | Ghi lại nhãn bước NT-DSFA-14 | mọi trang | **Chưa làm** | Thứ tự nhãn vẫn là 5 → 8 → 9 → 6 → ▶ → 8 → 10. |

**Tổng:** 13 đề xuất đã làm (kể cả mục 31 được giữ nguyên), 7 làm một phần, 12 chưa làm. Phần đã làm làm tốt, nhất là `s05-04` và `s05-06`. Phần chưa làm lại rơi đúng vào ba chỗ "vì sao" (mục 7, 26, 27). Các trường "Quyết định" không ghi lý do bác những đề xuất này. Nên ghi, để vòng sau không phải nêu lại.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 5 là cải tiến, nên đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Mạch có thêm chứng minh và tính đúng vì Định lý 08.28 và Thuật toán 08.32 là kết quả chính; điều này hợp lệ.

| Bước | Trang | Tình trạng |
|---|---|---|
| 1. Bài toán | `s05-00`, `s05-01` | **Lệch một phần.** Chỉ có dạng "chọn $k$". Dạng "cho $p_0$, tìm $\beta$" (ghi chú mở §5 nêu cả hai dạng) không được phát biểu trên trang nào. |
| 2. Ví dụ | `s05-01` ($\beta=8$) | Đạt cho dạng 1. Dạng 2 không có ví dụ mở; chấp nhận được với vòng rút gọn. |
| 3. Ứng dụng | mạch 1 | Đạt: không lặp Cassandra. Nghĩa của $p_0$ trong ví dụ lọc thư không phải là ứng dụng, nên được phép nêu (mục 4, `s05-04`). |
| 4. Tính chất có chứng minh | `s05-02`, `s05-03`, `s05-04` | Đạt nội dung. **Nhãn lệch:** `s05-02` ghi "bước 5", `s05-03` ghi "bước 8", `s05-04` ghi "bước 9". Đề xuất ghi `s05-01` bước 1–2, `s05-02` bước 4, `s05-03` bước 4 (chứng minh), `s05-04` bước 4 và 5 (tính chất của bài toán ngược, ý tưởng định cỡ). Khi đó thứ tự là 1–2 → 4 → 4 → 4/5 → 6 → ▶ → 8 → 10, tăng đều. |
| 5. Ý tưởng | CHỌN-K: không có. ĐỊNH-CỠ: dòng đầu `s05-05` | **Lệch** (CHỌN-K: Hệ quả 08.29 chỉ ở ghi chú diễn giả). **Một phần** (ĐỊNH-CỠ: có các bước, thiếu lý do). |
| 6. Mã giả | `s05-05` | Đạt: hai thủ tục có tên, ĐỊNH-CỠ-BLOOM gọi CHỌN-K, nhãn ▷ trùng tên fragment. Đầu ra lệch nhẹ. |
| ▶ Chạy tay ngay sau mã giả | `s05-06` | Đạt: bảng hiện dần theo hàng, "Lời giải:" là fragment cuối. Khe hở $k$ thực / $k$ nguyên chưa được trình bày bằng hình (mục 4). |
| 7. Cài đặt | ghi chú diễn giả | Đạt theo vòng rút gọn, không mã trên trang. |
| 8. Đánh giá | `s05-05`, `s05-07` | **Lệch một phần.** Có chi phí mỗi vòng và số vòng. Thiếu bộ nhớ. Thiếu tốt nhất (1 vòng) và xấu nhất. Bất biến không phát biểu. Dòng chi phí đặt trước chạy tay lại trỏ tới "ví dụ". |
| 9. Cải tiến | `s05-04` | Đạt về ý: định cỡ là bước tiếp của chọn $k$. Nhãn "bước 9" đặt trước listing "bước 6" làm thứ tự rối. |
| 10. Bài tập | `s05-08` | Đạt vị trí. Chỉ luyện CHỌN-K; ĐỊNH-CỠ-BLOOM chỉ có "Việc" $p_0=0{,}001$ ở `s05-04` (chỉ tính $\beta^*$). |

---

## 4. Góp ý theo trang

Không thêm trang. Mạch 5 giữ 9 trang, phần giảng giữ 72/72. Mỗi chữ thêm đều kèm chỗ cắt. Số đếm ước lượng theo quy ước mục 2 của `storyboard-chung.md`; phải đo lại bằng `deck_lint.py`.

### `s05-00` — đặt hai câu hỏi ở trang tiêu đề (không tính số đếm)
- Đổi lead thành hai câu hỏi (20 âm tiết): "Mấy hàm băm cho dương giả nhỏ nhất, và mấy bit mỗi khóa đủ cho một tỷ lệ mục tiêu?"
- Đây là cách rẻ nhất để lấp hổng "hai câu hỏi", vì `s05-01` (trần 30) không còn đủ chỗ cho một dòng riêng. Nếu quy ước lead buộc phải là câu khẳng định, giữ lead cũ và thêm từ khóa "bài toán ngược" vào dòng keys.

### `s05-01` — thống nhất thuật ngữ "bit thử"
- Dòng hai hiệu ứng: "Thêm hàm băm: thêm một bit thử phải là 1, $p$ giảm; mảng đầy hơn, $p$ tăng." Số đếm 23 lên 24.
- Dùng đúng chữ "bit thử" ở chú giải (2) của `s05-02`, chú giải (1) của `s05-04` và nhãn H15.
- Vẽ lại H15 (mục 5).

### `s05-02` — đưa ý tưởng CHỌN-K lên mặt trang
- Tách dòng thay số thành hai dòng hiển thị (không tính số đếm):
  - $k$ thực: $\tC{k^*}=8\ln2\approx5{,}545$, $p(\tC{k^*})=(1/2)^{5{,}545}\approx0{,}02142$
  - $k$ nguyên: $p(5)\approx0{,}021679>p(6)\approx0{,}021577$
- Thêm một dòng: "**Hệ quả 08.29.** Vì vậy $k$ nguyên chỉ cần so hai số kề $k^*$: ở đây $6$." Thêm khoảng 13.
- Bù chữ:
  - bỏ "$p(k^*)=2^{-k^*}$" khỏi dòng Định lý, vì dòng hiển thị đã có;
  - chú giải (2) "số bit phải bằng 1" thành "số bit thử".
- Ước lượng sau khi sửa khoảng 40/40.
- Đây là sửa đổi quan trọng nhất của vòng này. Sinh viên sẽ biết CHỌN-K đến từ đâu trước khi gặp listing, và "Việc" ở `s05-08` (áp CHỌN-K) có chỗ dựa.

### `s05-03` — một chú thích trên dấu bằng, gọn nhãn H16
- Viết $k=-\beta\ln\theta$ ngay trên dấu bằng thứ hai của công thức hiển thị: $\ln p=k\ln(1-\theta)\overset{k=-\beta\ln\theta}{=}-\beta\ln\theta\cdot\ln(1-\theta)=-\beta\,g(\theta)$. Không tính số đếm, trang giữ 29/30.
- Sửa "danh sách đánh số 1–4" thành "1–3". Sửa Quyết định "bốn bước đánh số" thành "ba bước, dòng trở lại $k$ ở công thức hiển thị".
- H16: xem mục 5. Sửa luôn dòng H16 ở mục 5 của `storyboard-chung.md` cho khớp.

### `s05-04` — phát biểu bài toán ngược, cho $p_0$ một nghĩa
- Dòng đầu: "**Mệnh đề 08.31.** Đặt $p_0$: tỷ lệ thư lạ được đi tới đĩa. Có $k$ thực với $p(k)\le p_0$ $\iff$ $\beta\ge\beta^*$:"
  - Dùng "$\iff$" trong KaTeX thay "khi và chỉ khi" để bù chữ.
  - "Đặt" thỏa NT9.
  - "Thư lạ đi tới đĩa" nối với H10 của mạch 4 (đó là ví dụ, không phải ứng dụng).
- Chú giải (2): "mỗi hàm băm 1,44 bit" (6 âm tiết, đúng NT31), thay "từ $k^*=\beta\ln2$".
- Dòng thay số theo đúng dạng (1)/(2): $p_0=0{,}01:\ \log_2100\approx6{,}64$ bit thử, $\beta^*\approx6{,}64\cdot1{,}44\approx9{,}585$.
- Dòng Trực quan giữ nguyên. Giờ nó tự suy được: $\log_210\approx3{,}32$ và $3{,}32\cdot1{,}44\approx4{,}8$.
- Ghi chú không có các số 6,64, 1,44, 3,32. Chúng là phép biến đổi đại số của Mệnh đề 08.31 và cần ghi vào mục 9 (tính lại) theo P1.
- Ước lượng: 36 + khoảng 6 − khoảng 3 = khoảng 39/40.

### `s05-05` — nêu lý do của *kiểm lại*, chi phí đủ và không trỏ tới trước
- Dòng đầu thay bằng: "$\beta^*$ chỉ đủ khi $k$ thực; với $k$ nguyên phải kiểm lại, thiếu thì tăng $\beta$." Thêm khoảng 4.
- Đầu ra: "**Đầu ra:** $n=\beta m$ với $\beta$ nguyên nhỏ nhất đạt, và $k$."
- Chi phí: "**Chi phí:** mỗi vòng $O(1)$, bộ nhớ $O(1)$; $\beta-\lceil\beta^*\rceil+1$ vòng, $\beta$ là giá trị trả về."
  - Bỏ "1 và 2 ở ví dụ" (bớt khoảng 5); số vòng sẽ hiện ở nhãn hàng của `s05-06`.
- Ước lượng: 38 + 4 + 3 − 5 = khoảng 40/40.
- Xấu nhất 3 vòng: chỉ đưa lên trang khi ghi chú đã viết hệ quả này (P1). Nếu chưa, ghi ở Quyết định là "để vòng sau".

### `s05-06` — thấy khe hở, thấy kết cục 1,25 GB
- Tiêu đề (không tính): "Ví dụ: định cỡ bộ lọc thư cho hai tỷ lệ mục tiêu". Chữ "bộ lọc thư" ngầm báo $m=10^9$.
- Các ô của bảng (trong ô chỉ tính từ có chữ cái, nên số liệu gần như không tốn chữ):
  - ô *kiểm lại*, cột 0,01: "$0{,}008194\le0{,}01$: trả $n=10^{10}$ bit = 1,25 GB, $k=7$". Thêm 2: "bit", "GB".
  - ô *chọn k*, cột 0,0215: "$k^*\approx5{,}545$; $p(5)>p(6)$: $k=6$, $p(6)\approx0{,}021577$". Cho thấy CHỌN-K thực sự chạy.
  - hàng vòng hai: đổi nhãn thành "*chọn k*, *kiểm lại* (vòng 2, $\beta=9$)". Ô: "$k^*\approx6{,}24$; $p(6)\approx0{,}013272<p(7)\approx0{,}013489$: đạt".
- Lời giải (fragment 5) thay bằng: "**Lời giải:** tăng lên $\beta=9$; $p_0$ nằm giữa đáy của $k$ thực và $p(6)$:" kèm công thức hiển thị
  $$\underbrace{0{,}02142}_{k^*}<\underbrace{0{,}0215}_{p_0}<\underbrace{0{,}021577}_{k=6}<\underbrace{0{,}021679}_{k=5}$$
  - Chuỗi bất đẳng thức này là "trục số" của khe hở, đặt ngay trên mặt trang. Nó không tính số đếm và giữ trang ở trần 40 (không có hình).
  - Chuỗi này thay cho H22. Nếu vẫn muốn H22 (mục 5), trang chuyển sang trần 30 và phải cắt khoảng 10 chữ. Không nên.
- "Việc của sinh viên": thêm "dùng dòng thay số $k$ nguyên của `s05-02`". Câu hỏi trả lời được ngay từ hai số $p(6)$ và $p_0$.

### `s05-07` — phát biểu bất biến
Tiêu đề giữ dạng "Tính đúng: …" để hưởng trần 50. Mặt trang đề xuất:
1. "*Bất biến:* mọi $\beta$ nguyên nhỏ hơn $\beta$ đang thử đều không đạt."
2. "*Lúc đầu:* $\beta<\beta^*$ thì không $k$ thực nào đạt."
3. "*Khi tăng:* bị bác chỉ khi không $k$ nguyên nào đạt."
4. "*Điều kiện dừng:* với $\beta\ge2$, $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$, về 0."
- "**Lưu ý:** $p(k)$ là cận dưới; cận trên: $p_{FP}\le0{,}008229<0{,}01$."

Chuyển "(Mệnh đề 08.31)" và "(Hệ quả 08.29)" sang ghi chú diễn giả. Ước lượng khoảng 50/50. Ba mục 1–3 cho sinh viên đúng hình dạng "bất biến, đúng lúc đầu, giữ được khi tăng". Từ đó tự suy ra $\beta$ trả về là nhỏ nhất.

### `s05-08` — giữ nguyên, ưu tiên thấp
- Trang đã 39/40. Câu nối sang mạch 6 ("chọn lại $k$ không đủ, phải xây mảng lớn hơn") nên đặt ở ghi chú diễn giả và ở `s06-00`, không chen vào trang này.
- Để có một bài luyện trọn ĐỊNH-CỠ-BLOOM: mở rộng "Việc" của `s05-04` thành chạy đủ thuật toán (Câu hỏi tự kiểm tra 2 của ghi chú: $\beta=15$, $k=10$, đạt ngay vòng đầu). Đây là ví dụ cho trường hợp tốt nhất, 1 vòng.

### Nhãn bước (mọi trang)
Sửa trường "Mạch / bước" theo mục 3. Ghi vào Quyết định lý do bác các đề xuất chưa làm (H22, bất biến, Hệ quả 08.29), nếu vẫn bác.

---

## 5. Hình đề xuất

**H15 vẽ lại (`s05-01`, `fpr-curve-slide.svg`): hai dải chung trục $k$, thay hai trục tung**
- Dải trên: đường $p(k)$ với $\beta=8$, $k=1..10$; chấm tại các $k$ nguyên. Chấm $k=6$ nhãn "k = 6".
- Dải dưới (thấp, khoảng 1/3 chiều cao): đường mật độ $1-e^{-k/8}$, nét chấm `term-b`, từ 0,12 qua 0,5 tới 0,71. Có vạch ngang nét mảnh tại 1/2.
- Vạch đứng nét đứt `term-c` "k* ≈ 5,545" xuyên cả hai dải. Chấm giao với đường mật độ nhãn "nửa mảng 1".
- Hai nhãn vùng ở dải trên: "thêm bit thử" (trái), "mảng đầy hơn" (phải). Nhãn trục dải dưới: "mật độ bit 1".
- Tổng 6 nhãn. Hai dải tách riêng tránh để sinh viên so độ cao của hai đường khác thang đo.

**H16 gọn lại (`s05-03`, `g-doi-xung-slide.svg`): ba điểm mang giá trị $p$, đúng 7 nhãn**
- Đường $g(\theta)$ trên $(0,1)$. Trục ngang "θ: tỷ lệ bit 0". Trục đối xứng nét đứt "θ = 1/2". Hai mũi tên đối xứng "g(θ) = g(1 − θ)".
- Bỏ trục phụ phía trên. Thay bằng ba chấm trên đường $g$, mỗi chấm một nhãn mang cả $k$ và $p$ (số của H15):
  - $\theta\approx0{,}88$: "k = 1: p ≈ 0,12"
  - $\theta=0{,}5$: "k* ≈ 5,5: p ≈ 0,021"
  - $\theta\approx0{,}29$: "k = 10: p ≈ 0,034"
- Mũi tên "k tăng" chỉ sang trái.
- Bỏ nhãn "p nhỏ nhất", vì chấm giữa đã nói điều đó.
- Kiểm số: $g\approx0{,}268$; $0{,}480$; $0{,}422$, và $e^{-8g}$ cho $0{,}1175$; $0{,}0214$; $0{,}0342$. Sinh viên thấy điểm cao nhất của $g$ chính là đáy của H15, và $k=10$ đứng cao hơn $k=1$ vì $p(10)<p(1)$.

**Thay H22 bằng chuỗi bất đẳng thức hiển thị ở `s05-06` (mục 4)**
- Bốn số xếp trên một hàng, nhãn dưới ngoặc: $k^*$, $p_0$, $k=6$, $k=5$. Hiện cùng fragment "Lời giải".
- Nếu sau này chuyển sang hình: một trục số ngang từ 0,0213 tới 0,0218, bốn vạch với bốn nhãn trên. Đoạn giữa $0{,}02142$ và $0{,}0215$ tô nền nhạt, nhãn "chỉ k thực". Năm nhãn. Cái giá là trần 30 (đã nói ở mục 4).

---

## 6. Ngân sách trang

- Không thêm, không bỏ trang. Mạch 5 giữ 9 trang, phần giảng giữ 72/72.
- Số hình giữ 2 (vẽ lại H15, H16). Không thêm H22.
- Chỗ bù chữ:

| Trang | Chữ thêm | Bù bằng |
|---|---|---|
| `s05-02` | dòng Hệ quả 08.29 | bỏ $p(k^*)=2^{-k^*}$ trùng lặp; rút gọn chú giải (2) |
| `s05-04` | "Đặt $p_0$…" | "$\iff$" thay "khi và chỉ khi" |
| `s05-05` | lý do của *kiểm lại*, bộ nhớ | bỏ "1 và 2 ở ví dụ" |
| `s05-06` | "bit", "GB" trong ô; Lời giải | chuỗi khe hở dạng công thức hiển thị |
| `s05-07` | bất biến | chuyển hai tham chiếu kết quả sang ghi chú diễn giả |

- Lead mới của `s05-00` không tính số đếm.
- Phải đo lại `s05-02`, `s05-04`, `s05-05` (đều sát 40) và `s05-07` (sát 50).

---

## 7. Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu" (CHỌN-K ở `s05-02` và `s05-05`; lý do *kiểm lại* ở `s05-05`; $p_0$ ở `s05-04`; kết cục ở `s05-06`; bất biến ở `s05-07`). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được từ 9. Ý 3 còn hổng ở $k=-\beta\ln\theta$, ở chú giải (2) và dòng thay số của $\beta^*$, nên "Liên kết ví dụ–toán" cũng chưa được từ 9. So với lần trước, mọi tiêu chí đều tăng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
