# Nhận xét của Claude CLI (thay Codex): storyboard mạch 4 "— Lọc thành viên: bộ lọc Bloom", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach4-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Tôi đã đọc xong `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và §1.4, §4 của `ghi-chu.md`. Báo cáo ở dưới, không ghi tệp nào. Trong báo cáo, `s04-xx` là viết tắt của `lec08-s04-xx`.

# Rà soát lần 3: storyboard mạch 4, Lọc thành viên: bộ lọc Bloom (Bài 08)

---

## Kể lại như sinh viên

*(Phần này chỉ dựa vào mục "Mặt trang", mục "Hình" của từng trang và bảng hình §5.)*

### 1. Ý đồ của mạch

"Danh sách cho phép $S$ có $10^9$ địa chỉ, còn bộ lọc chỉ có $8\cdot10^9$ bit, tức 8 bit cho mỗi địa chỉ (lead `s04-00`, công thức `s04-01`). Đếm số tập và số trạng thái cho thấy với chừng ấy bit, bộ lọc nào cũng sai với một danh sách nào đó. Vì vậy phải chọn phía được sai: loại nhầm thì mất thư, còn cho qua nhầm thì đĩa sửa lại được (H10). Mạch dựng bộ lọc Bloom, chạy tay trên mảng 11 bit, chứng minh bộ lọc không bao giờ loại nhầm, rồi kẹp xác suất cho qua nhầm giữa hai cận rất sát nhau."

Em kể lại được ý đồ. Còn ba chỗ vướng:
- **Lead `s04-00` vẫn nêu kết luận trước câu hỏi.** Câu "bit 0 chứng minh vắng mặt, nên chỉ cho qua nhầm, không loại nhầm" xuất hiện khi em chưa biết có mảng bit. Câu hỏi "phải sai ở phía nào" của `s04-01` vì thế đã bị trả lời trước.
- **Vì sao phải làm cho dương giả ít đi.** Mỗi lần cho qua nhầm tốn một lần tra đĩa, và tra đĩa chậm. Trong mạch 4 chỉ có nhãn "đĩa sửa sai" (H10) và ô "tra đĩa" (`s04-02`), không chữ nào nói tra đĩa đắt. Như vậy, việc ba trang `s04-09`–`s04-11` tính $p_{FP}$ để làm gì thì **không rút ra được từ trang chiếu** (`s04-00`, `s04-01`). Em chỉ đoán được nếu nhớ mạch 1.
- $N=2^{160}$ là số địa chỉ có thể có, nhưng trên `s04-01` không có nhãn. Em phải nhớ "địa chỉ 160 bit" ở mạch 1. Đây là chỗ nhỏ.

### 2. Từng phương pháp

**a) Lập luận đếm (`s04-01`).** Kể lại được trọn vẹn.
- *Ý tưởng:* số tập $S$ có thể có, nhãn (1), lớn hơn số trạng thái $n$ bit, nhãn (2).
- *Từng bước:* hai tập khác nhau cho cùng một trạng thái. Một địa chỉ thuộc tập này mà không thuộc tập kia nhận cùng một câu trả lời ở cả hai trường hợp, nên câu trả lời sai với một trong hai tập.
- Hai nhãn (1), (2) và các giá trị $m$, $n$ nay đã có, nên lần này em không phải đoán.

**b) Chọn phía sai và gọi tên lỗi (`s04-01`, `s04-02`).** Kể lại được.
- Cột "Sửa được?" giúp em thấy ngay vì sao âm giả bị cấm.
- Việc của sinh viên (159 bị loại, 118 được cho qua) làm được ngay tại trang.
- Còn một chỗ: vì sao "dương" là "cho qua". Trang không nói, em phải học thuộc.

**c) Bộ lọc một hàm băm (`s04-03`, dòng $k=1$).** Kể lại được: mỗi khóa bật một bit, có tối đa $1/8$ số bit là 1, nên khóa lạ lọt với xác suất không quá $1/8$. Giả thiết vị trí của khóa lạ rơi đều chỉ được ngầm hiểu.

**d) Bộ lọc Bloom với $k$ hàm băm (`s04-03`, H20).**
- *Ý tưởng:* mỗi khóa bật $k$ bit. Khóa hỏi chỉ cần gặp một bit 0 là chắc chắn vắng mặt. Khóa lạ chỉ lọt khi cả $k$ bit của nó đều là 1, và trên H20 các bit 1 đó do nhiều khóa khác nhau bật.
- "$k$ bit nào?": định nghĩa chỉ ghi "mỗi khóa đặt $k$ bit", không nói các bit do $k$ hàm băm chọn. Đến listing `s04-04` em mới thấy $h_1..h_k$. Đây là chỗ nhỏ.
- *Khác $k=1$:* câu hỏi treo được trả lời ở `s04-11` bằng hai con số: 0,1175 ở $k=1$, 0,0489 ở $k=2$. Em nói được "$k=2$ tốt hơn". Nhưng em không nói được "tốt hơn **dù mảng đầy hơn**", vì trang không cho mật độ bit 1 ở hai trường hợp. Sự giằng co giữa hai yếu tố, vốn là cầu sang mạch 5, **không rút ra được từ trang chiếu** (`s04-11`).

**e) XÂY-BLOOM và KIỂM-TRA-BLOOM (`s04-04`).** Kể lại được trọn vẹn.
- *Xây:* xóa mảng về 0; với mỗi khóa, băm ra $k$ vị trí và đặt từng vị trí thành 1.
- *Kiểm tra:* lấy lần lượt từng vị trí; gặp bit 0 thì trả "loại" ngay và không băm tiếp; không gặp bit 0 nào thì "cho qua".
- Dòng "Bất biến:" nay có trên mặt trang.

**f) Chạy tay xây (`s04-05`).**
- Em tách được chữ số lẻ, chẵn và tự tính được $18 \bmod 11 = 7$ từ nhãn "585 = 1001001001₂". Câu "bit 7 dùng chung" có trên mặt trang.
- Vấn đề nằm ở đặc tả, không nằm ở trang: mục Hình của trang và H11 ở §5 vẫn là hai bản khác nhau (xem mục Lỗi nhất quán).

**g) Chạy tay kiểm tra (`s04-06`).** Kể lại được.
- 118 dừng ở bit 3 và bị loại. 29 được cho qua nhưng không thuộc $S$, nên là dương giả. Bit 7 của 29 do 159 và 585 đặt, bit 2 do 25 đặt.
- Chỗ chưa ổn: dòng "Lời giải:" hiện trước lượt của 159. Em chưa kịp thấy 159 cũng "cho qua" theo đúng cách đó (đọc hai bit đều là 1) mà lại thuộc $S$.

**h) Tính đúng (`s04-08`).** Kể lại được: lúc xây, mọi bit của $y$ đã được đặt; lúc kiểm tra, bất biến giữ các bit đó là 1 và thuật toán đọc đúng các vị trí đó.

**i) Mô hình phi tiêu (`s04-09`).** Kể lại được. H13 có $X=5$, gần kỳ vọng 4,79.

**j) Ba mức của xác suất dương giả (`s04-10`, `s04-11`).**
- *Mức (3):* kể lại được. Đó là xác suất lọt $(X/11)^2$ của từng mảng, lấy trung bình có trọng số theo các chấm.
- *Mức (2):* chú giải ghi "theo $q$". Em không nói được $q^k$ đo cái gì: nó là xác suất lọt trên một mảng "trung bình", có đúng mật độ $q$. **Không rút ra được từ trang chiếu** (`s04-10`).
- *Vì sao (2) ≤ (3):* em thấy mọi chấm nằm trên tiếp tuyến. Nhưng mắt xích "trung bình của các điểm nằm trên tiếp tuyến đúng bằng $q^2$, vì tiếp tuyến là đường thẳng" không có trên trang. Em không nối được "nằm trên tiếp tuyến" với "trung bình lớn hơn $q^2$": **không rút ra được từ trang chiếu** (`s04-10`).
- Tiêu đề và hình còn kể hai trực giác khác nhau:
  - tiêu đề nói "mảng nhiều bit 1 kéo dương giả lên";
  - hình lại cho thấy các mảng ít bit 1 ($X=3, 4$) cũng nằm trên tiếp tuyến.
  - Tính theo hình, phần chênh 0,0054 có khoảng 0,0030 đến từ $X\le4$ và chỉ khoảng 0,0024 đến từ $X\ge5$. Em sẽ không biết nên tin câu nào.
- *Mức (1) "dạng mũ":* so với công thức $q$ ở `s04-09`, em thấy $(1-1/n)^{km}$ được thay bằng $e^{-km/n}$. Lý do (1) nhỏ hơn (2) có ở bước 3 của `s04-11`. Kể lại được.

**k) Chi phí (`s04-07`).**
- Tốt nhất (loại ở lượt 1) và xấu nhất (cho qua, $k$ phép đọc) em suy ra được từ bảng, dù bảng không gọi tên hai trường hợp này.
- Trường hợp trung bình: **không rút ra được từ trang chiếu** (`s04-07`).

**l) Bài tập (`s04-12`).** Kể lại được (a), (b). Câu (c) chỉ ghi "không xóa bit". Em không biết vì sao xóa bit của 159 lại làm hỏng 585 (bit 7 dùng chung), trừ khi tự nhớ lại H11.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| $\binom Nm\ge(N/m)^m\approx2^{1{,}3\cdot10^{11}}>2^n$ (`s04-01`) | (1) là số cách chọn danh sách $m=10^9$ địa chỉ; (2) là số trạng thái $8\cdot10^9$ bit; (1) lớn hơn (2) nên phải có câu trả lời sai | $N$ chưa có nhãn "số địa chỉ" |
| Bảng chi phí (`s04-07`) | Xây: $n$ phép ghi để xóa mảng, cộng $k$ phép băm và $k$ phép ghi cho mỗi khóa. Kiểm tra: dừng ở lượt $i$ tốn $i$ phép; cho qua tốn $k$ phép | Không có trường hợp trung bình; hai hàng chưa gọi tên tốt nhất, xấu nhất |
| $\Pr[B[c]=0]=(1-1/n)^{km}$, $q$, $\mathbb E[X]=nq$ (`s04-09`) | (1) là xác suất một phi tiêu tránh bit $c$; (2) là số phi tiêu, các phi tiêu độc lập nên nhân lại; $q$ là phần bù; $11q\approx4{,}79$ so được với $X=5$ trên H13 | Đủ |
| $p(k)\le q^k\le p_{FP}$ (`s04-10`) | (3) là trung bình của $(X/11)^2$ theo mọi mảng; kiểm lại được từ bốn chấm, ra khoảng 0,195; (1) là bản thay $e^{-km/n}$ | (2) "theo $q$" không nói được nó đo gì; cầu nối từ tiếp tuyến tới trung bình |
| $0{,}048929\le p_{FP}\le0{,}048941$ (`s04-11`) | Cận dưới là $p(2)$; cận trên cộng thêm $k/(2\sqrt n)$ do $X$ ít lệch khỏi $nq$; hai cận cách nhau khoảng $1{,}1\cdot10^{-5}$ nên $p(k)$ đủ để định cỡ | Không thấy mật độ bit 1 tăng từ $k=1$ lên $k=2$ |

**Kết luận phần kể lại.** Tiến bộ rõ so với lần 2: sáu trong bảy chỗ "không rút ra được" của lần trước đã được gỡ. Còn năm chỗ cần sửa trước hết:
1. $q^k$ đo gì (`s04-10`).
2. Vì sao "nằm trên tiếp tuyến" kéo theo "trung bình lớn hơn $q^2$" (`s04-10`).
3. Trường hợp trung bình của phép kiểm tra (`s04-07`).
4. Vì sao cần ít dương giả, tức chuyện tra đĩa (`s04-00`).
5. $k=2$ tốt hơn **dù** mảng đầy hơn (`s04-11`).

---

## Đối chiếu với nhận xét lần trước

| # | Đề xuất lần 2 | Trang | Trạng thái | Nhận xét |
|---|---|---|---|---|
| 1 | Lead nhắc lại bài toán, bỏ "bit 0 là bằng chứng vắng mặt" | `s04-00` | **Một phần** | Đã nhắc lại "lọc thư, 8 bit". Câu kết luận vẫn còn, lại thêm "không loại nhầm", nên lộ cả đáp án của `s04-01` |
| 2 | $m$, $n$ và nhãn (1), (2) vào công thức hiển thị | `s04-01` | Đã làm, tốt | Số đúng: $m(160-\log_2m)\approx1{,}30\cdot10^{11}$ |
| 3 | Rút câu "hai tập chung một trạng thái" | `s04-01` | Đã làm | |
| 4 | Khẳng định của H10 ở §5 trùng mặt trang | `s04-01` | Đã làm | |
| 5 | Mục "Mạch / bước" sửa thành bước 4 | `s04-02` | Đã làm | |
| 6 | Cột "Sửa được?" | `s04-02` | Đã làm, tốt | |
| 7 | Việc của sinh viên làm được tại trang | `s04-02` | Đã làm | |
| 8 | Xóa câu "Quyết định" cũ | `s04-03`, `s04-12` | Đã làm | |
| 9 | Câu hỏi treo "$k=2$ hay $k=1$" | `s04-03` | Đã làm | Lời giải ở `s04-11` đã có số. Phần so với Bài 01 bị bỏ, đúng phương án "bỏ hẳn" |
| 10 | `BĂM-K` "trả lần lượt" | `s04-04` | Đã làm | |
| 11 | Dòng "Bất biến:" | `s04-04` | Đã làm | Chưa nói cách giữ bất biến (xem đề xuất) |
| 12 | Chép H11 của §5 vào mục Hình của trang | `s04-05` | **Chưa làm** | Mục trang vẫn là bản cũ: nhãn "25 = 11001₂: (5, 2)", không có dải cách băm, không có "18 → 7", vẫn giữ nhãn "BĂM-K, ĐẶT-BIT" |
| 13 | Nguồn gốc hai bit của 29 lên mặt trang | `s04-06` | Đã làm, tốt | Lời giải và nhãn "bit 7: 159, 585", "bit 2: 25" |
| 14 | Sửa câu hỏi của mạch | `s04-06` | Đã làm | Câu hỏi mới rõ là một câu hỏi kép |
| 15 | Hàng "đúng: loại · loại · cho qua" ở lớp 0 | `s04-06` | Đã làm | Làm khung cuối vượt 7 nhãn (xem Lỗi nhất quán, mục 3) |
| 16 | Lưu ý mới, tách hàng kiểm tra | `s04-07` | **Một phần** | Hai việc này đã làm. Chưa gọi tên tốt nhất, xấu nhất; chưa có trường hợp trung bình; mục Mục đích vẫn hứa "hai điểm cài đặt" mà mặt trang chỉ có một |
| 17 | Bước 2 nối với bất biến | `s04-08` | Đã làm | |
| 18 | H14 có tiếp tuyến, ô phóng to; dòng trực quan mới | `s04-10` | Đã làm, **chưa đủ** | Thiếu mắt xích từ tiếp tuyến tới trung bình. Tiêu đề kể một trực giác khác (bất đối xứng). Khung hình vượt 7 nhãn |
| 19 | Định nghĩa $p(k)$ vào công thức hiển thị, nhãn (1) "dạng mũ" | `s04-10` | Đã làm | Nhãn (2) "theo $q$" vẫn mơ hồ |
| 20 | Sửa "Quyết định", "Số đếm" của `s04-10` | `s04-10` | Đã làm | Còn đoạn "(Bản cổng: bỏ hình H14 …" mở ngoặc mà không đóng, dễ đọc thành quyết định hiện hành |
| 21 | Hai dòng $k=1$, $k=2$; làm tròn cận trên lên 0,048941; viết rõ "$(X/n)^k$ lồi theo $X$" | `s04-11` | Đã làm, tốt | |
| 22 | Câu (c) nêu lý do (bit 7 dùng chung) | `s04-12` | **Chưa làm** | Mục "Quyết định" ghi "vòng 2: câu (c) nêu vì sao 585 hỏng", nhưng mặt trang vẫn chỉ là "(c) không xóa bit." Hai chỗ mâu thuẫn |

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-13`–`s01-15`) | **Đạt.** Ứng dụng chỉ nêu ở mạch 1; H10 không nêu tên hệ thống nào. Lead `s04-00` có nhắc lại bài toán nhưng lộ kết luận (lệch nhỏ) |
| 4. Tính chất, có chứng minh | `s04-01`, `s04-02` | **Đạt.** Chứng minh đếm đủ bước, có chọn phía sai và gọi tên hai loại lỗi |
| 5. Ý tưởng | `s04-03` | **Đạt.** Đi từ một hàm băm lên $k$ hàm băm, có câu hỏi treo |
| 6. Mã giả và chạy tay ngay sau | `s04-04`–`s04-06` | **Đạt.** Hàm con có tên và được gọi lại; hai trang chạy tay hiện dần theo lượt bấm. **Lệch:** ở `s04-06`, "Lời giải:" là fragment 3, chưa phải fragment cuối như quy ước §2 ("dòng Lời giải: là fragment cuối", NT33) |
| 7. Cài đặt | `s04-07` | Không có đoạn mã (đạt). Chỉ một điểm lưu ý, trong khi mục đích của trang hứa hai |
| 8. Đánh giá | `s04-04` (bất biến), `s04-07`–`s04-11` | **Lệch 1:** thiếu trường hợp trung bình; hai hàng của bảng chưa gọi tên tốt nhất, xấu nhất. **Lệch 2 (chấp nhận được):** chi phí đứng trước tính đúng vì `s04-07` gộp cài đặt với chi phí. Bất biến đã nêu ở `s04-04` nên không cần đổi chỗ, vì đổi chỗ sẽ đẩy tính đúng lên trước cài đặt |
| 9. Cải tiến | mạch 5 | Vòng rút gọn ở mạch 5. Hai dòng $k=1$, $k=2$ của `s04-11` làm cầu nối. Nên thêm mật độ bit 1 để cầu nối chở được sự giằng co |
| 10. Bài tập cuối mạch | `s04-12` | **Đạt.** |

---

## Lỗi nhất quán (sửa ngay, không tốn chữ)

1. **`s04-12`:** "Quyết định" nói câu (c) đã nêu lý do, nhưng mặt trang chưa có.
2. **`s04-05`:** mục Hình của trang khác H11 ở §5. Người dựng deck đọc mục trang, nên cần thống nhất (đề xuất ở dưới).
3. **Số nhãn ở khung cuối của các chồng lớp.** Fragment chỉ thêm, nên khung cuối chứa mọi nhãn của mọi lớp, và cả ba hình đều vượt mức ≤ 7 phần tử có nhãn mỗi khung (§5):
   - **H11:** khoảng 10–11 nhãn: "ban đầu", dải "25", "lẻ", "chẵn", "11 → 0", ba nhãn khóa, "18 → 7", "đã là 1", có thể cả "BĂM-K, ĐẶT-BIT";
   - **H12:** khoảng 10 nhãn: "đúng: …", "118: (3, 5)", "bit 3 = 0", "loại", "29: (7, 2)", "bit 7: 159, 585", "bit 2: 25", "cho qua", "159: (7, 0)", "cho qua";
   - **H14:** 8–10 nhãn: hai nhãn trục, "tiếp tuyến", "q²" và "p_FP" (lặp lại trong ô phóng to), "cỡ chấm: Pr[X]", "mảng ví dụ: 0,207", "phóng to".
4. **`s04-06`:** muốn "Lời giải:" là fragment cuối thì phải đổi thứ tự fragment, rồi sửa bảng mạch thành "fragment 4 của `s04-06`".
5. **`s04-10`:** xóa đoạn "(Bản cổng: … (NT32)." đang mở ngoặc.
6. **§5, câu cuối:** liệt kê "mạch 4 năm" hình, nhưng danh sách 21 trang có sáu trang của mạch 4 (`s04-01`, `-03`, `-05`, `-06`, `-09`, `-10`). Các số theo mạch hiện cộng lại thành 20, không phải 21.

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

Số token là ước lượng. Cần đo lại bằng `deck_lint.py`.

### `s04-10`: cho sinh viên nói được Jensen bằng lời (sửa trước hết)
- **Chú giải:** "(1) dạng mũ · (2) mảng trung bình · (3) trung bình các mảng". Mỗi nhãn ≤ 6 âm tiết. Bất đẳng thức đọc thành một câu: "lọt trên mảng trung bình ≤ trung bình mức lọt của các mảng". Đó chính là nội dung của Jensen.
- **Tiêu đề** (không tính số đếm), chọn một trực giác và bỏ trực giác "mảng nhiều bit 1 kéo lên", vì hình không ủng hộ nó: "Lọt trên mảng trung bình chỉ là cận dưới: $q^k\le p_{FP}$".
- **H14:**
  - dưới mỗi chấm đặc, vẽ một chấm rỗng cùng cỡ nằm trên tiếp tuyến, nối bằng đoạn đứng đã có. Độ dài các đoạn là 0,0265; 0,0052; 0,0004; 0,0121. Các chấm rỗng có trung bình đúng tại $(4{,}79;\ q^2)$, là điểm tiếp xúc;
  - giữ ≤ 7 nhãn: "X: số bit 1", "lọt: (X/11)²", "tiếp tuyến", "cỡ chấm: Pr[X]", "mảng ví dụ: 0,207", "q² ≈ 0,190", "p_FP ≈ 0,195";
  - chỉ ghi hai nhãn cuối trong ô phóng to; bỏ nhãn "phóng to", vì khung ô phóng to tự nói lên điều đó.
- **Dòng trực quan:** "**Trực quan.** Chấm rỗng trung bình đúng $q^2$; chấm đặc cao hơn." Dòng này có khoảng 10 token, nhiều hơn dòng cũ khoảng 4.
- **Bù token:**
  - chuyển nhãn "Mệnh đề 08.27." xuống ghi chú diễn giả, như tiền lệ của Bổ đề 08.26 ở `s04-09`;
  - rút Giả thiết thành "phi tiêu; $y$ băm đều, độc lập".
  - Ước khoảng 30/30.
- **Việc của sinh viên:** "Chấm nào cách chấm rỗng xa nhất? Chấm nào góp nhiều nhất vào phần chênh 0,005?" Đáp án: $X=3$ cách xa nhất (0,0265); $X=6$ góp nhiều nhất ($0{,}19\cdot0{,}0121\approx0{,}0023$). Câu hỏi này luyện đọc trọng số.

### `s04-00`: đặt bài toán, không đặt đáp án
- **Lead** (24 âm tiết): "Quay lại lọc thư: 8 bit cho mỗi địa chỉ. Loại nhầm thì mất thư; cho qua nhầm thì tốn một lần tra đĩa."
  - Câu này nêu hai cái giá mà `s04-01` cần, và cho biết vì sao `s04-09`–`s04-11` phải tính $p_{FP}$.
  - Ý "bit 0 chứng minh vắng mặt" đã nằm trên H20.
- **Keys:** thay "không âm giả" bằng "không loại nhầm", vì thuật ngữ "âm giả" đến `s04-02` mới được định nghĩa.

### `s04-07`: đủ ba trường hợp, và mục đích khớp mặt trang
- Hàng "cho qua" ghi "cho qua (xấu nhất)" (+2 token).
- **Thêm hàng trung bình** bằng số của ví dụ: "mảng 11 bit, khóa lạ, trung bình | 16/11 ≈ 1,45 | 1,45" (+6 token, ô số không tính).
  - Lượt 1 luôn đọc. Lượt 2 chỉ xảy ra khi bit đầu là 1, với xác suất $5/11$.
  - Tổng quát: $\sum_{i<k}(X/n)^i$. Ở ví dụ lọc thư với $k=2$, con số này khoảng 1,22.
- **Cần bổ sung vào ghi chú trước (P1):** thêm dòng trên vào phần chi phí của Thuật toán 08.24. Khi ghi chú chưa có, để ý này ở ghi chú diễn giả.
- **Mục đích:** sửa "nêu hai điểm cài đặt" thành "một điểm cài đặt". Muốn giữ hai điểm thì thêm "**Lưu ý:** thứ tự thêm khóa không đổi mảng." (ghi chú §4.2, cuối mục), nhưng sẽ vượt 40 nếu đã thêm hàng trung bình. Nên ưu tiên hàng trung bình.
- Tổng khoảng 38/40.

### `s04-06`: thứ tự fragment và số nhãn
- **Thứ tự fragment:**
  - lượt 1: 118;
  - lượt 2: 29;
  - lượt 3: 159;
  - lượt 4: "Lời giải:".
  Khi lời giải hiện ra, sinh viên đã thấy 29 và 159 cùng đọc hai bit 1, cùng "cho qua", và chỉ đĩa mới phân biệt được hai khóa. Cập nhật bảng mạch.
- **Rút H12 về ≤ 7 nhãn:**
  - bỏ "bit 3 = 0": ô nét đứt mang số 0 đã đủ nói;
  - bỏ hàng "đúng: …" ở lớp 0, thay bằng dấu ✓/✗ ngay sau mỗi kết quả: "loại ✓", "cho qua ✗", "cho qua ✓". Dấu ✗ đứng cạnh nhãn "bit 7: 159, 585".
- **Lời giải** (nit, cùng độ dài): "hai bit do hai khóa khác nhau của $S$ đặt". Chữ "khác" đứng một mình dễ bị đọc thành "khác 29".

### `s04-05`: thống nhất đặc tả, giảm nhãn hình
- **Chuyển phép băm sang bảng số** của Ví dụ 08.12, thay cho các nhãn trên hình:
  - bảng `v | nhị phân | lẻ | chẵn | (h₁, h₂)`;
  - các hàng: 25 | 11001 | 101 | 10 | (5, 2); 159 | 10011111 | 0111 | 1011 | (7, 11 mod 11 = 0); 585 | 1001001001 | 01001 | 10010 | (9, 18 mod 11 = 7);
  - mỗi hàng là `tr.fragment`, cùng chỉ số với lớp hình tương ứng.
  - Ô số không tính token, chỉ đầu bảng tính khoảng 3. Bù bằng cách rút dòng 1 thành "$h_1$, $h_2$: chữ số nhị phân lẻ, chẵn; lấy dư cho 11."
- **H11** chỉ còn: hàng chỉ số, các lớp mảng, kiểu gạch theo khóa với chú thích 25/159/585, và nhãn "đã là 1". Tổng ≤ 6 nhãn. Phép lấy dư sinh ra bit trùng (18 mod 11 = 7) nằm ngay trong ô bảng.
- **Việc của sinh viên:** "tính $(h_1,h_2)$ của 159 trước lượt 2". Hàng 25 làm mẫu, rồi sinh viên tự làm một hàng.
- Chép đặc tả mới vào cả mục Hình của trang lẫn §5.

### `s04-11`: cho thấy sự giằng co (không tốn chữ)
- Đưa mật độ vào hai công thức hiển thị:
  - $k=1:\ q\approx0{,}1175,\ \ 0{,}117503\le p_{FP}\le0{,}117509$;
  - $k=2:\ q\approx0{,}2212,\ \ 0{,}048929\le p_{FP}\le0{,}048941$.
  Hai số này lấy từ Ví dụ 08.15. Mảng đầy gần gấp đôi mà dương giả giảm hơn một nửa: đó là câu trả lời đủ cho câu hỏi treo và là cầu nối sang H15 của mạch 5.
- Nit: viết "($k=2$) cách nhau $k/(2\sqrt n)\approx1{,}1\cdot10^{-5}$", vì con số này chỉ đúng cho dòng $k=2$.

### `s04-12`
- Lời giải câu (c): "giả thiết (1): bit 7 cũng do 585 đặt."
- Rút đề "(c) Vi phạm giả thiết nào?" thành "(c) Giả thiết nào?". Tổng khoảng 40/40.

### `s04-02`
- Đầu cột: "trả loại (âm)", "trả cho qua (dương)" (+2 token, khoảng 26). Sinh viên khỏi phải học thuộc vì sao "dương" là "cho qua". Ý này có ở ghi chú §4.2.

### `s04-03`
- Định nghĩa: "mỗi khóa $v$ của $S$ đặt $k$ bit $h_1(v),\dots,h_k(v)$" (+2 token, khoảng 30/30). Câu này nối với "nhiều hàm băm" ở `s04-00` và với đầu vào của listing.

### `s04-04`
- "**Bất biến:** bit chỉ đổi từ 0 sang 1: ĐẶT-BIT chỉ ghi 1, KIỂM-TRA chỉ đọc." (khoảng 30/40). Câu này nêu cả cách giữ bất biến, đúng yêu cầu của bước 8.

### `s04-01`
- Công thức hiển thị (không tính số đếm) ghi $N=2^{160}$ kèm chữ "địa chỉ" bằng `\text{}`.

---

## Ngân sách trang (NT-DSFA-16)

- Không thêm, không bỏ trang. Mạch 4 giữ 13 trang, phần giảng giữ 72.
- Mọi phần thêm đều nằm trong tiêu đề, công thức hiển thị, ô bảng chỉ có số hoặc hình, hoặc được bù tại chỗ:
  - `s04-10`: chuyển nhãn Mệnh đề, rút Giả thiết;
  - `s04-05`: rút dòng 1;
  - `s04-12`: rút đề câu (c).
- Số trang có hình của mạch vẫn là 6; cần sửa câu tổng kết ở §5 cho khớp.

---

## Chấm điểm

Phần Kể lại như sinh viên còn năm chỗ "không rút ra được" (`s04-10` hai chỗ, `s04-07`, `s04-00`, `s04-11`), và ý 3 chưa đủ ở `s04-10`. Vì vậy ba tiêu chí có điều kiện đều dưới 9. Các tiêu chí khác tăng nhờ phần thuật toán và chạy tay đã gần hoàn chỉnh, nhưng còn bị kéo xuống bởi số nhãn quá mức trên ba chồng lớp và bởi phần đánh giá thiếu trường hợp trung bình.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,0 |
