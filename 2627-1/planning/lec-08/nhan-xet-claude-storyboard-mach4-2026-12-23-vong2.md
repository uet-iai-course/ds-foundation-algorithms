# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Lọc thành viên: bộ lọc Bloom", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d3e7583` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 4 "— Lọc thành viên: bộ lọc Bloom", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát lần 2: storyboard mạch 4 — Lọc thành viên: bộ lọc Bloom (Bài 08)

Tôi đã đọc các tệp `storyboard-mach.md`, `storyboard-chung.md` (bảng mạch, §3, §4, §5), `nhan-xet-truoc.md`, cùng §1.4 và §4 của `ghi-chu.md`. Tôi không ghi tệp nào. Trong báo cáo, `s04-xx` là viết tắt của `lec08-s04-xx`. Số trang đã đổi so với lần trước: trang dương giả/âm giả nay là `s04-02`, trang định nghĩa Bloom nay là `s04-03`.

---

## Kể lại như sinh viên

*(Tôi chỉ dựa vào mục "Mặt trang" và hình dự kiến, gồm mục Hình của từng trang và bảng hình §5.)*

### 1. Ý đồ của mạch

"Mỗi thư đến mang một địa chỉ gửi, và bộ lọc phải quyết định cho qua hay loại. Bộ lọc chỉ có 1 GB, tức 8 bit cho mỗi địa chỉ dài 160 bit (H10, tiêu đề và công thức `s04-01`). 8 bit thì không thể lúc nào cũng đúng. Vì thế mạch chọn chỉ cho phép sai ở phía 'cho qua': thư được cho qua còn được đĩa kiểm lại, còn thư bị loại thì mất hẳn. Sau đó mạch dựng bộ lọc Bloom, chạy tay trên mảng 11 bit, chứng minh bộ lọc không bao giờ loại nhầm, rồi tính xem nó cho qua nhầm bao nhiêu."

- Số địa chỉ của $S$ ($m=10^9$) không có trên trang nào của mạch 4. Em chỉ suy ngược được từ "1 GB" và "8 bit mỗi địa chỉ". Vì vậy $m$ trong $\binom Nm$ chưa được định nghĩa: **không rút ra được từ trang chiếu** (`s04-00`, `s04-01`).
- Lead của `s04-00` vẫn nêu kết luận ("Bit 0 là bằng chứng vắng mặt") trước khi em biết bài toán và biết có mảng bit.

### 2. Từng phương pháp

**a) Lập luận đếm (`s04-01`)**
- *Ý tưởng:* số danh sách $S$ có thể có lớn hơn số trạng thái $n$ bit, nên phải có câu trả lời sai.
- *Từng bước:* đếm số danh sách, đếm số trạng thái, thấy số danh sách lớn hơn. Vậy có hai danh sách chung một trạng thái. Một địa chỉ thuộc danh sách này mà không thuộc danh sách kia nhận cùng một câu trả lời ở cả hai, nên sai ở một trong hai.
- Lần này em kể lại được trọn. Chỉ có một chỗ: em phải tự biết $\binom Nm$ là số danh sách và $2^n$ là số trạng thái, vì hai vế không có nhãn.

**b) Chọn phía sai và gọi tên lỗi (`s04-01`, `s04-02`)**
- Em rút ra được từ H10 (nhánh "loại" có nhãn "mất thư", nhánh "cho qua" có nhãn "đĩa sửa sai") và từ bảng 2×2.
- Việc "đặt khóa 29 và 118 vào ô" thì không làm được: em biết hai khóa này không thuộc $S$ (hàng của bảng), nhưng chưa biết bộ lọc trả gì (cột), vì đến `s04-06` mới có.

**c) Bộ lọc một hàm băm (`s04-03`)**
- "Mỗi khóa bật một bit. Có $10^9$ khóa trên $8\cdot10^9$ bit, nên tối đa $1/8$ số bit là 1, và khóa lạ lọt với xác suất không quá $1/8$." Em kể lại được.

**d) Bộ lọc Bloom với $k$ hàm băm (`s04-03`, H20)**
- *Ý tưởng:* mỗi khóa bật $k$ bit. Khóa hỏi gặp một bit 0 thì chắc chắn vắng mặt. Khóa lạ chỉ lọt khi cả $k$ bit của nó đều là 1, và trên H20 các bit 1 đó do nhiều khóa khác nhau bật.
- *Khác bộ lọc một hàm băm:* phải trúng cả $k$ bit. Nhưng mảng cũng đầy hơn, vậy rốt cuộc $k$ bit có tốt hơn 1 bit không? Mạch 4 không có con số nào so $k=1$ với $k=2$: **không rút ra được từ trang chiếu** (`s04-03`, `s04-11`).
- *Khác chỉ mục băm của Bài 01:* **không rút ra được từ trang chiếu** (`s04-03`); ý này chỉ nằm ở mục "Việc của sinh viên".

**e) XÂY-BLOOM và KIỂM-TRA-BLOOM (`s04-04`)**
- *Xây:* xóa mảng về 0. Với mỗi khóa, băm ra $k$ vị trí và đặt từng vị trí thành 1.
- *Kiểm tra:* đọc lần lượt các vị trí, gặp bit 0 thì trả "loại" ngay; đọc hết mà không gặp bit 0 thì "cho qua".
- Dòng `BĂM-K(v): trả h₁(v), …, hₖ(v)` đọc như trả cả $k$ vị trí một lúc. Vì vậy chỗ "$\le k$ phép băm" (`s04-07`), tức việc dừng sớm tiết kiệm cả phép băm chứ không chỉ phép đọc: **không rút ra được từ trang chiếu** (`s04-04`).

**f) Chạy tay xây (`s04-05`)**
- Nhờ dải "cách băm" của 25 (chữ số, số vị trí 5 4 3 2 1, nền lẻ/chẵn), em tự tính được $(5,2)$. Lớp 2 cho em thấy $1011_2=11\to0$.
- 585 trúng bit 7 vì $h_2(585)=10010_2=18$, lấy dư cho 11 được 7. Phép lấy dư thứ hai này tạo ra chỗ trùng bit, nhưng không có trên hình: **không rút ra được từ trang chiếu** (`s04-05`, lớp 3).

**g) Chạy tay kiểm tra (`s04-06`)**
- 118 dừng ở bit 3 và bị loại; 29 được cho qua; 29 không thuộc $S$ nên là dương giả. Em kể lại được.
- *Vì sao 29 lọt:* bảng §5 có nhãn "bit 7: 159", "bit 2: 25", nhưng mục Hình của trang `s04-06` không liệt kê hai nhãn này, và mặt trang không có câu "hai bit do hai khóa khác đặt". Nếu người dựng làm theo mục trang thì **không rút ra được** (`s04-06`). Nhãn "bit 7: 159" còn sót 585.
- Câu hỏi "loại, đúng hay dương giả?" làm em không biết đây là chọn một trong ba hay trả lời hai câu.

**h) Tính đúng (`s04-08`)**
- Lúc xây, mọi bit của $y$ đã được đặt. Lúc kiểm tra, không bit nào trở về 0 và thuật toán đọc đúng các vị trí đó. Em kể lại được.
- Bất biến "bit chỉ đổi từ 0 sang 1" không được gọi tên trên mặt trang nào (`s04-04` chỉ ghi ở mục đích).

**i) Mô hình phi tiêu (`s04-09`)**
- Tiêu đề cho em lý do cần mật độ bit 1. H13 vẽ đúng sáu phi tiêu của ví dụ, ra $X=5$, gần kỳ vọng 4,79. Em kể lại được.

**j) Ba mức của xác suất dương giả (`s04-10`, `s04-11`)**
- Mức (3): trục dọc H14 ghi "lọt: (X/11)²", cùng các chấm có trọng số, nên em hiểu đây là trung bình theo mọi mảng có thể.
- *Vì sao (3) lớn hơn (2):* $q^2\approx0{,}190$ và $p_{FP}\approx0{,}195$ chỉ cách nhau 0,005 trên trục từ 0 đến 0,32, khoảng 1,7% chiều cao hình, nên trên hình hai vạch gần như trùng nhau. Dòng "Trực quan. $z^k$ lồi." dùng $z$ chưa được định nghĩa ở `s04-10`. Vì vậy: **không rút ra được trực quan từ trang chiếu** (`s04-10`).
- Mức (1) "xấp xỉ" là xấp xỉ của cái gì: đến `s04-11` bước 3 mới có.
- Cận trên, và lý do $p(k)$ đủ để định cỡ: em kể lại được ở `s04-11`.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Thiếu gì |
|---|---|---|
| $\binom Nm\ge(N/m)^m\approx2^{1{,}3\cdot10^{11}}>2^n$ (`s04-01`) | Vế trái là số danh sách $m$ địa chỉ trong $N=2^{160}$ địa chỉ có thể; vế phải là số trạng thái $n$ bit; vế trái lớn hơn nên phải có câu trả lời sai | Hai vế không có nhãn; $m$ không cho |
| Bảng chi phí (`s04-07`) | Khởi tạo ghi $n$ bit; mỗi khóa băm $k$ lần và đặt $k$ bit; kiểm tra tối đa $k$ lần | Không có trường hợp tốt nhất và trung bình |
| $\Pr[B[c]=0]=(1-1/n)^{km}$, $q$, $\mathbb E[X]=nq$ (`s04-09`) | (1) là xác suất một phi tiêu tránh bit $c$; (2) là số phi tiêu; các phi tiêu độc lập nên nhân lại; $q$ là phần bù, tức mật độ bit 1 kỳ vọng; $11q\approx4{,}79$ so được với $X=5$ trên H13 | Đủ |
| $p(k)\le q^k\le p_{FP}=\mathbb E[(X/n)^k]$ (`s04-10`) | (2) coi $k$ bit độc lập, mỗi bit là 1 với xác suất $q$; (3) là xác suất lọt $(X/11)^2$ của từng mảng, lấy trung bình; con số 0,1951 kiểm lại được từ bốn chấm của H14 ($0{,}05\cdot0{,}074+0{,}29\cdot0{,}132+0{,}47\cdot0{,}207+0{,}19\cdot0{,}298\approx0{,}195$) | (1): $e^{-km/n}$ từ đâu ra; vì sao (2) ≤ (3) không thấy trên hình |
| $0{,}048929\le p_{FP}\le0{,}048940$ (`s04-11`) | Cận dưới là $p(2)$ với $km/n=1/4$; cận trên là $q^2+k/(2\sqrt n)$ theo bước 4 | Trang không nói "khoảng $10^{-5}$" chính là $k/(2\sqrt n)$; con số cận trên lệch ghi chú (xem mục lỗi bên dưới) |

**Kết luận của phần kể lại.** So với lần trước, phần kể lại tiến rõ. Em kể lại được lập luận đếm, cơ chế xây và kiểm tra, cách băm trong ví dụ, mô hình phi tiêu, và ý nghĩa mức (3). Còn bảy chỗ em chưa kể lại được, cần sửa trước hết:
1. Vì sao $k$ bit tốt hơn 1 bit.
2. Bloom khác chỉ mục băm của Bài 01 ở đâu.
3. Vì sao dừng sớm bớt được cả phép băm.
4. Vì sao 585 trúng bit 7.
5. Vì sao 29 lọt, đúng như trên mặt trang.
6. Trực quan vì sao $q^k\le p_{FP}$.
7. Bài toán ($m$) được nhắc lại ở đầu mạch.

---

## Đối chiếu với nhận xét lần trước

| # | Đề xuất lần trước | Trang (mã mới) | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Lead nhắc lại bài toán, dời "Bit 0 là bằng chứng vắng mặt" | `s04-00` | **Chưa làm** | Lead vẫn nêu kết luận trước câu hỏi |
| 2 | Công thức đếm hiển thị | `s04-01` | Đã làm, tốt | Số đúng: $m(160-\log_2m)\approx1{,}30\cdot10^{11}$. Còn thiếu nhãn hai vế và $m$ |
| 3 | Câu "hai tập chung một trạng thái" | `s04-01` | Đã làm, tốt | Lập luận đã đủ bước |
| 4 | Vẽ lại H10 cho khỏi lộ cơ chế | `s04-01` | Đã làm, tốt | Bảy nhãn, không còn "k bit". Nhưng §5 ghi khẳng định của H10 là "Chỉ thư được cho qua mới tốn một lần tra đĩa.", câu này không có trên mặt trang (24 token) |
| 5 | Đưa dương giả/âm giả lên ngay sau tính chất | `s04-02` | Đã làm, tốt | Bảng thuật ngữ §3 đã cập nhật. Mục "Mạch / bước" vẫn ghi "bước 5", trong khi dòng đầu mạch xếp trang này vào bước 4 |
| 6 | Cột "ai sửa" trong bảng 2×2 | `s04-02` | **Chưa làm** | |
| 7 | Việc của sinh viên làm được tại chỗ | `s04-02` | Một phần | Đã thêm câu về H10, nhưng vẫn giữ việc "đặt 29, 118 vào ô", chưa làm được ở trang này |
| 8 | Ý $k=1$ trở lại mặt trang | `s04-03` | Đã làm | Mục "Quyết định" vẫn ghi ý này "chuyển xuống ghi chú diễn giả" (câu cũ, mâu thuẫn) |
| 9 | Tiêu đề là khẳng định | `s04-03` | Đã làm | Dùng phương án hợp NT16 |
| 10 | H20 hai khóa, có dương giả | `s04-03` | Đã làm, tốt | Hình quan trọng nhất của mạch nay đã chở được nguồn gốc của dương giả |
| 11 | `BĂM-K` "trả lần lượt" | `s04-04` | **Chưa làm** | |
| 12 | H11: dải cách băm, kiểu gạch theo khóa | `s04-05` | Đã làm ở §5 | Mục Hình của trang chưa theo §5 (nhãn "25 = 11001₂: (5, 2)" so với "25: (5, 2)"; không nhắc dải cách băm). Lớp 3 thiếu $18\to7$ |
| 13 | Đưa nguồn gốc hai bit của 29 lên mặt trang | `s04-06` | Một phần | Chỉ là nhãn H12 ở §5, không ở mục trang hay mặt trang; nhãn sót 585 |
| 14 | Sửa câu hỏi của mạch | `s04-06` | **Chưa làm** | |
| 15 | Hàng "đầu ra đúng" ở lớp 0 của H12 | `s04-06` | **Chưa làm** | |
| 16 | Lưu ý thứ hai; tách tốt nhất/xấu nhất; đổi sang $k=2$ | `s04-07` | Một phần | Chỉ đổi $k=2$. Mục đích vẫn hứa "hai điểm cài đặt" mà mặt trang chỉ có một |
| 17 | Đánh số đủ bốn giả thiết | `s04-08` | Đã làm, tốt | Không gắn "theo (k)" vào bước chứng minh, chấp nhận được vì đó là việc của sinh viên. Dòng "Bất biến:" **chưa làm** |
| 18 | Tiêu đề nêu động cơ; $\mathbb E[X]$ | `s04-09` | Đã làm, tốt | Tiêu đề dạng khẳng định tốt hơn dạng câu hỏi đã đề xuất |
| 19 | Hình mới H14′ | `s04-10` | Đã làm, số đúng | Tôi kiểm lại phân bố của $X$: $\Pr[X=3..6]=0{,}0503;\ 0{,}2906;\ 0{,}4694;\ 0{,}1878$, và $\mathbb E[X^2]=41\,817\,391/1\,771\,561$. Nhưng mục "Quyết định" và "Số đếm (trần 40, không hình)" vẫn ghi đã bỏ hình. Dòng trực quan còn yếu |
| 20 | Đổi $k=6$ thành $k=2$ | `s04-11` | Đã làm | Cận trên làm tròn xuống (xem mục lỗi) |
| 21 | Lời giải đủ ba câu | `s04-12` | Đã làm | Câu (c) chưa nêu lý do (bit 7 dùng chung). "Quyết định" vẫn ghi lời giải của 29 ở ghi chú diễn giả |

Phần làm tốt nhất là mạch lý luận: `s04-01` nay có đủ chứng minh, H20 cho thấy dương giả sinh ra từ đâu, và H14 nối mức (3) với mảng 11 bit. Những chỗ "chưa làm" dồn ở phần thuật toán và đánh giá (`s04-04`, `s04-07`) và ở câu hỏi của mạch (`s04-06`).

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-13`–`s01-15`) | **Đúng quy tắc**: ứng dụng chỉ nêu ở mạch 1, H10 không nêu tên hệ thống. Mạch 4 vẫn không nhắc lại bài toán dù cách mạch 1 khoảng 40 trang (`s04-00`) |
| 4. Tính chất, có chứng minh | `s04-01`, `s04-02` | **Đạt.** Chứng minh đủ bước, có chọn phía sai và gọi tên lỗi. Lệch nhỏ: `s04-02` ghi "bước 5" |
| 5. Ý tưởng | `s04-03` | **Đạt một phần.** Có bước tiến hóa từ một hàm băm lên $k$ hàm băm, nhưng thiếu câu trả lời cho câu hỏi "vì sao $k$ bit tốt hơn" trong mạch 4 |
| 6. Mã giả, chạy tay | `s04-04`–`s04-06` | **Đạt**: hàm con có tên, được gọi lại; chạy tay ngay sau mã giả; hiện dần theo lượt bấm. Lệch: `BĂM-K` không nói "lần lượt", nên dừng sớm không thấy được trong mã giả |
| 7. Cài đặt | `s04-07` | Không có đoạn mã (đạt). Chỉ một điểm lưu ý, và điểm này trùng giả thiết (2) của `s04-08`. Thiếu điểm riêng của cài đặt: băm lười, nén bit |
| 8. Đánh giá | `s04-07`–`s04-11` | **Lệch 1:** không có dòng "Bất biến:" và cách giữ. **Lệch 2:** chi phí đứng trước bất biến và tính đúng. **Lệch 3:** thiếu tốt nhất / xấu nhất / trung bình của phép kiểm tra (ghi chú có "khóa bị loại ở lượt $i$ tốn $i$ phép băm" và trường hợp biên, nhưng chưa dùng) |
| 9. Cải tiến | mạch 5 | Vòng rút gọn ở mạch 5, chấp nhận được. Lệch: mạch 4 không có câu chuyển tiếp trên mặt trang ($k=1$: 0,1175 so với $k=2$: 0,0489, theo liên kết 4 → 5 của bảng mạch) |
| 10. Bài tập cuối mạch | `s04-12` | **Đạt.** |

---

## Lỗi nhất quán và số liệu (sửa ngay, không tốn chữ)

1. **`s04-11`, cận trên làm tròn xuống.** $p(2)+k/(2\sqrt n)=0{,}0489291+1{,}118\cdot10^{-5}=0{,}0489403$. Ghi "$\le0{,}048940$" là nhỏ hơn cận thật, nên khẳng định trên trang sai. Ghi chú (Ví dụ 08.15) ghi $0{,}048941$. Sửa thành $0{,}048941$ để đúng nguồn (P1) và đúng quy tắc làm tròn cận trên lên.
2. **`s04-10`:** mục "Quyết định" ("bỏ hình H14 …, trang thành trần 40; bỏ màu") và "Số đếm: 29 (trần 40, không hình)" mâu thuẫn với mục Hình, với §5 và với `\tB q` trên mặt trang. Cần ghi trần 30, có hình, giữ màu.
3. **§5, cột "Khẳng định trên mặt trang"** của H10 và H12 ghi những câu không có trên mặt trang `s04-01`, `s04-06`, trái với điểm 12 của §0 ("Khẳng định của mọi hình đã nằm trên mặt trang"). Hướng sửa ở mục đề xuất bên dưới.
4. **`s04-05`, `s04-06`:** mục Hình của trang khác §5 (nhãn của H11, nhãn "bit 7/bit 2" của H12). Người dựng deck sẽ đọc mục trang, nên cần chép §5 vào.
5. **Câu "Quyết định" cũ** ở `s04-03` (ý $k=1$ "chuyển xuống ghi chú") và `s04-12` ("lời giải khóa 29 ở ghi chú diễn giả"): cần xóa.
6. **`s04-02`:** sửa "bước 5" thành "bước 4 (tính chất: tên hai loại lỗi)". Mặt trang dẫn "Định nghĩa 08.22 (đoạn cuối)" trước khi `s04-03` nêu số hiệu này; nên bỏ số hiệu trên `s04-02`, hoặc ghi "(Định nghĩa 08.22, phần sau)".

---

## Đề xuất theo trang

Thứ tự ưu tiên theo những chỗ "không rút ra được" ở trên. Số token là ước lượng; cần đo lại bằng `deck_lint.py`.

### `s04-10` (sửa trước hết: trực quan của Jensen)
Đề xuất: vẽ lại H14 cho thấy vì sao trung bình vượt $q^2$, không chỉ cho biết hai con số.
- **Tiếp tuyến** nét chấm của đường $(X/11)^2$ tại $X=\mathbb E[X]\approx4{,}79$, độ dốc khoảng 0,079.
- Từ tiếp tuyến lên mỗi chấm, vẽ một **đoạn đứng ngắn**. Đoạn nào cũng hướng lên: chấm ở hai phía của $\mathbb E[X]$ đều nằm trên tiếp tuyến. Độ dài các đoạn là $(X-4{,}79)^2/121$: 0,0265 ($X=3$), 0,0052 ($X=4$), 0,0004 ($X=5$), 0,0121 ($X=6$).
- **Ô phóng to** quanh $X\approx4{,}79$, trục dọc từ 0,185 đến 0,200: hai vạch "q² ≈ 0,190" (trên đường cong) và "p_FP ≈ 0,195" (trung bình có trọng số), đoạn giữa hai vạch ghi "chênh 0,005".
- **Nhãn (6):** "cỡ chấm: Pr[X]" (thay bốn nhãn %; các số % ghi nhỏ dưới vạch chia trục ngang), "tiếp tuyến", "q² ≈ 0,190", "p_FP ≈ 0,195", "mảng ví dụ: 0,207" (chấm $X=5$, nối với khóa 29 của `s04-06`), "phóng to".
- Với $k=2$, khoảng chênh đúng bằng $\operatorname{Var}X/121\approx0{,}653/121\approx0{,}0054$. Đây là cầu nối sang bước 4 của `s04-11` ("$X$ ít lệch khỏi $nq$"). Cần ghi phép tính này vào mục 9 (P1); có thể để ở ghi chú diễn giả.
- **Mặt trang:**
  - thay "Trực quan. $z^k$ lồi." bằng "**Trực quan.** Mọi chấm nằm trên tiếp tuyến.";
  - chuyển "Đặt $p(k)=\dots$" vào công thức hiển thị, dưới dạng $\underbrace{(1-e^{-km/n})^k}_{(1)}\le\dots$ (không tính số đếm);
  - chú giải (1) đổi thành "dạng mũ". Sinh viên biết ngay (1) là xấp xỉ của gì;
  - số đếm vẫn khoảng 30.

### `s04-11` (trả lời "vì sao $k$ bit", không tốn chữ)
- Thay dòng thay số bằng hai dòng hiển thị (lấy từ Ví dụ 08.15): $k=1:\ 0{,}117503\le p_{FP}\le0{,}117509$; $k=2:\ 0{,}048929\le p_{FP}\le0{,}048941$.
- Hai dòng này trả lời câu hỏi treo từ `s04-03` (thêm hàm băm thì mảng đầy hơn mà vẫn lọt ít hơn), đồng thời là câu chuyển sang mạch 5.
- Bước 2: "$(X/n)^k$ lồi theo $X$" thay cho "$z^k$ lồi".
- Câu kết: "khoảng $10^{-5}$" nên viết "$k/(2\sqrt n)\approx1{,}1\cdot10^{-5}$", nếu còn chỗ trong trần 50.

### `s04-06` (câu hỏi của mạch)
- **Bỏ dòng** "*đọc bit* dừng ở bit 0 đầu tiên.": dòng này đã có trong listing và trên nhãn "bit 3 = 0" của hình.
- **Câu hỏi:** "29 đọc bit 7, 2: bộ lọc trả gì, có sai không?"
- **Lời giải:** "29 cho qua, $29\notin S$: dương giả; hai bit do hai khóa khác đặt." Đây là khẳng định của H12, nay đã nằm trên mặt trang.
- **H12:**
  - nhãn "bit 7: 159, 585", "bit 2: 25", với kiểu gạch theo khóa của H11 (bit 7 chia đôi);
  - lớp 0 thêm hàng "đúng: loại · loại · cho qua" (Ví dụ 08.4), để sinh viên đối chiếu từng hàng.
- Số đếm khoảng 30.

### `s04-05`
- **Lớp 3** thêm "10010₂ = 18 → 7" cạnh nhãn của 585, để thấy chỗ trùng bit sinh ra từ phép lấy dư.
- Đặt dải cách băm vào một khung riêng có nhãn "25", để sinh viên không tưởng đó là chữ số của 159 hay 585 ở các lớp sau.
- **Đếm lại nhãn** ở khung cuối. Nếu vượt 7, bỏ nhãn "BĂM-K, ĐẶT-BIT" trên lớp (tên bước đã có trong lời fragment), và dùng nền lẻ/chẵn thay cho hai chữ "lẻ", "chẵn".
- Chép mô tả §5 vào mục Hình của trang.

### `s04-04` (bất biến, dừng sớm)
- Sửa thành `BĂM-K(v): trả lần lượt h₁(v), …, hₖ(v)`, đúng như ghi chú.
- Thêm "**Bất biến:** bit chỉ đổi từ 0 sang 1." Câu này đứng ngay trước hai thuật toán ở §4.3 của ghi chú. Mục đích của trang đã hứa ý này, và bước 8 cần nó trước phần chi phí. Số đếm từ 15 lên khoảng 24 (trần 40).

### `s04-07` (cài đặt, tốt nhất/xấu nhất)
- **Thay dòng Lưu ý** "cùng $h_1..h_k$ khi xây và kiểm tra": dòng này trùng giả thiết (2) của `s04-08`. Dòng mới: "**Lưu ý:** băm lần lượt; gặp bit 0 thì không băm tiếp."
- **Tách hàng "kiểm tra"** thành hai hàng:
  - "loại ở lượt $i$ | $i$ phép băm, $i$ phép đọc";
  - "cho qua | $k$ phép băm, $k$ phép đọc".

  Cả hai lấy từ ghi chú. Tốt nhất là $i=1$; xấu nhất là $y\in S$ hoặc dương giả. Số đếm khoảng 36 (trần 40).
- **Cần bổ sung vào ghi chú trước (P1):**
  - trường hợp trung bình của $y\notin S$: khoảng $1+q+\dots+q^{k-1}$ phép đọc, tức khoảng 1,44 với mảng 11 bit;
  - điểm "nén 8 bit một byte": mã của ghi chú dùng `[0]*n`, chưa đạt "bộ nhớ $n$ bit".

  Khi ghi chú chưa có, để hai ý này ở ghi chú diễn giả.

### `s04-08`
- Bước 2 thay "không bit nào về 0" bằng "bất biến giữ chúng là 1". Cùng độ dài, vẫn 50/50, và nối được với dòng "Bất biến:" của `s04-04`.

### `s04-03`
- "Việc của sinh viên" đổi thành câu hỏi treo: "Ở ví dụ lọc thư, $k=2$ tốt hơn hay kém hơn $k=1$?". Đáp án ở `s04-11`.
- Nếu giữ việc so với Bài 01, thêm nhãn "thùng: 1 bit" vào H20, thay nhãn "loại" (ý loại đã nằm trong "y₁: có bit 0"). Nếu không, bỏ hẳn việc này.

### `s04-01`
- Đưa $m=10^9$, $n=8\cdot10^9$ vào công thức hiển thị (không tính số đếm), rồi gắn nhãn $\underbrace{\binom Nm}_{(1)}$, $\underbrace{2^n}_{(2)}$ với chú giải "(1) số tập · (2) số trạng thái".
- Rút câu thứ hai thành "Hai tập chung một trạng thái: với $y\in S\setminus S'$, một câu trả lời sai." để giữ trần 30.
- §5: đổi khẳng định của H10 thành câu đã có trên mặt trang: "Loại phải luôn đúng; cho qua được sai."

### `s04-02`
- Thêm cột "sửa được?": âm giả là "không: mất thư"; dương giả là "tra đĩa". Số đếm khoảng 33 (trần 40).
- Việc của sinh viên đổi thành: "159 bị loại thì rơi vào ô nào? 118 được cho qua thì rơi vào ô nào?"

### `s04-00`
- Lead (trang không tính số đếm): "Thư đến: địa chỉ có trong $S$ gồm $10^9$ địa chỉ không, khi bộ nhớ chỉ có 1 GB?"
- Bỏ câu "Bit 0 là bằng chứng vắng mặt"; ý này đã nằm trên H20 ("y₁: có bit 0").

### `s04-12`
- Câu (c) viết "(1): bit 7 cũng của 585" thay cho "không xóa bit". Nếu vượt trần 40, rút phần đề "(c) Vi phạm giả thiết nào?" thành "(c) Giả thiết nào?".

---

## Ngân sách trang (NT-DSFA-16)

- Không đề xuất thêm hay bỏ trang. Mạch 4 giữ 13 trang, phần giảng giữ 72.
- Mọi thêm bớt ở trên đều nằm trong công thức hiển thị (không tính số đếm), trong hình, hoặc bù bằng cách bỏ dòng trùng:
  - `s04-06` bỏ dòng "dừng ở bit 0";
  - `s04-07` bỏ dòng Lưu ý trùng giả thiết (2);
  - `s04-10` chuyển định nghĩa $p(k)$ vào công thức hiển thị.
- Số trang có hình của mạch vẫn là 5 (`s04-01`, `s04-03`, `s04-05`, `s04-06`, `s04-09`), cộng `s04-10`, tức 6, như §5 đã ghi.

---

## Chấm điểm

Phần Kể lại như sinh viên chưa làm được đầy đủ (bảy chỗ nêu ở kết luận phần kể lại), và ý 3 còn thiếu ở `s04-01` và `s04-10`. Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,0 |
