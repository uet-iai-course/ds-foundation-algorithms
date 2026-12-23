# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `48632b9` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 02, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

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
# Báo cáo rà storyboard Bài 02 (bản sau chỉnh sửa vòng 1): Mô hình tính toán MapReduce

Mã trang viết gọn: `s02-05` là `lec02-s02-05`. Mục "Kể lại như sinh viên" chỉ dựa trên mục "Mặt trang" và hình dự kiến trong `storyboard-cac-mach.md`. Ghi chú bài giảng chỉ dùng để đối chiếu khi chấm. Bản nhận xét trước được viết trên bản storyboard cũ, nên một số mã trang đã dịch (ví dụ chạy tay đếm từ trước là `s02-06`, nay là `s02-05`). Mình đối chiếu theo nội dung, không theo mã.

## 0. Tóm tắt

- **Bản sửa đã làm phần lớn đề xuất trước, và làm tốt.** Trong 12 chỗ "không rút ra được" (K1–K12), 8 chỗ đã sửa xong, 4 chỗ mới sửa một phần. Mười ba chỗ lệch trình tự (T1–T13): 8 sửa xong, 3 sửa một phần, 1 bị bác bỏ, 1 chưa làm (mạch 3 thiếu bài tập cuối mạch). Ba thay đổi có tác dụng lớn nhất:
  - `s03-01` thêm vế "được gọi 0, 1 hay nhiều lần";
  - mạch 6 xếp lại theo thứ tự ý tưởng → mã giả → chạy tay → tính đúng → chi phí;
  - đồ thị $H$ theo $q$ ở `s07-09` trả lời câu hỏi của mạch 7 bằng hình.
- **Còn 11 chỗ sinh viên chưa tự kể lại được** (mục 1.4). Bốn chỗ trong đó là mâu thuẫn mới hoặc mâu thuẫn còn sót giữa hai trang:
  1. `s02-04` ghi "Map không cộng trước; mọi phép cộng ở Reduce". Nhưng mô hình thời gian ở `s02-09` và `s02-10` lại cho pha Map cộng $n/P$ số.
  2. `s03-01` ghi Combine "được gọi 0, 1 hay nhiều lần". Nhưng dòng dưới listing `s03-02` ghi "đúng một lần gọi COMBINE".
  3. Luận điểm `s01-01` và hộp câu hỏi `s01-05` vẫn nói "qua mạng", trong khi `s01-07` tính cả phần đọc đĩa của chính máy vào $I$ mà không nói vì sao.
  4. Ở `s02-01`, hai số 6 và 4,25 không có dãy 2, 4, 9 đi kèm, nên sinh viên không biết chúng từ đâu ra.
- **Còn thiếu trực giác cho phần khó nhất của bài:** vì sao khối vuông cho $H$ giảm theo $\sqrt q$ (`s07-08`). Mình đề xuất một hình ảnh thống nhất cho cả ba thuật toán nhân hai ma trận: $H=2N^3$ chia cho số phép nhân mà mỗi giá trị nhận được tham gia (mục 5.2). Đề xuất này chỉ thay chữ trên trang có sẵn.
- **Ngân sách trang:** mọi đề xuất sửa trên trang có sẵn. Tổng vẫn là 72 trang giảng.

---

## 1. Kể lại như sinh viên

### 1.1 Ý đồ của phần này

Đọc kho web 400 TB trên một máy mất 132 ngày, trên 1 000 máy còn 3,2 giờ (`s01-05`). Vì thế dữ liệu nằm rải trên nhiều máy, mỗi khối có ba bản sao (`s01-06`). Cả ba bài toán của bài đều có đầu ra là một tổng, và số hạng của tổng nằm ở nhiều máy: số lần một từ xuất hiện, một thành phần $y_i$ của $Av$, một ô của $AB$ (`s01-08`…`s01-11`). Không máy nào tự biết "chó" có số đếm 2, nên phải chuyển dữ liệu để gom số hạng lại. Câu hỏi của bài là tính đúng các tổng đó mà chuyển ít nhất, đo bằng $C=I+H$ (`s01-07`).

Bài đi theo thứ tự:
1. khung MapReduce trên bài đếm từ;
2. Combine để gộp sớm, và trạng thái gộp cho trung bình;
3. nhân ma trận–véc-tơ theo hàng, rồi theo dải khi $v$ không vừa bộ nhớ;
4. nhân hai ma trận bằng một công việc, nhóm hàng–cột, cận dưới cho mọi thuật toán một công việc, rồi hai công việc với khối vuông vượt được cận đó;
5. bảng tổng kết.

> **Không rút ra được từ trang chiếu (`s01-01`, `s01-05`, `s01-07`):** luận điểm nói "chuyển … qua mạng", còn `s01-07` nói "đọc đĩa của chính máy cũng tính vào $I$". Mặt trang không có lý do: khối vẫn phải chuyển từ đĩa vào bộ nhớ (lời giải câu tự kiểm tra 1 của ghi chú §1). Sinh viên sẽ thấy hai câu này mâu thuẫn nhau.

### 1.2 Từng phương pháp, thuật toán

**(a) Công việc MapReduce cho đếm từ (CÔNG-VIỆC-MAPREDUCE, MAP-ĐẾM-TỪ, REDUCE-CỘNG), mạch 2.**
- *Ý tưởng:* mỗi lần một từ xuất hiện, phát một cặp (từ, 1); hệ thống đưa mọi cặp cùng từ về một chỗ, ở đó cộng lại.
- *Các bước:* chia đầu vào thành $m$ phần; mỗi tác vụ Map phát (mèo,1), (chó,1)…; hàm phân phối $h$ gửi mỗi cặp tới tác vụ Reduce $h(\text{từ})$, nơi các giá trị cùng khóa được xếp thành một danh sách; mỗi khóa được gọi REDUCE một lần để cộng danh sách đó. Hình xếp lớp `s02-05` đi đủ bốn bước trên hai văn bản: 5 cặp, ba lần gọi REDUCE.
- *Vì sao đúng:* mỗi vị trí thuộc đúng một phần; $h$ là hàm nên mỗi khóa về một tác vụ; mỗi khóa nằm ở một nhóm nên được gọi đúng một lần (bảng `s02-07`).
- *Khác trước ở đâu:* dải "một máy: tách từ, sắp xếp, đếm" trong hình `s02-02` là mốc so sánh. MapReduce làm ba bước đó trên nhiều máy.
- **Kể lại được.**

> **Không rút ra được (`s02-01`):**
> - Dòng "Trung bình không kết hợp: 6 hay 4,25, đúng 5" không có dãy số đi kèm. Hình lại vẽ sáu số 2, 4, 9, 1, 3, 5, có trung bình là 4 chứ không phải 5.
> - Ô «bản sao: 26» không có câu nào giải thích. Đây là giả thiết thứ ba của Bổ đề: mỗi số được gộp đúng một lần.
> - Sinh viên không biết Bổ đề này được dùng ở trang nào của mạch 2: bảng tính đúng `s02-07` không nhắc tới nó.

**(b) Mô hình thời gian pha (cộng $n$ số trên $P$ máy), `s02-09` và `s02-10`.** Một pha xong khi máy chậm nhất xong. Pha Map: mỗi máy cộng phần của mình. Pha Reduce: một máy cộng các tổng bộ phận. Thêm máy thì pha Map ngắn đi, pha Reduce dài ra, và $T_P$ nhỏ nhất ở $P=\sqrt n$.

> **Không rút ra được (`s02-04` so với `s02-09`, `s02-10`):** `s02-04` vừa dạy "Map không cộng trước; mọi phép cộng ở Reduce", hai trang sau pha Map lại cộng. Mặt trang không nói mô hình này là một khóa có gộp trước tại máy, tức Combine của mạch 3. Dòng lệch tải ở `s02-10` cũng không nói hệ quả: pha Reduce mất ít nhất $(c(w^\ast)-1)\tau$, thêm máy không làm nó ngắn lại.

**(c) Combine (CHẠY-MAP-CÓ-COMBINE), mạch 3.**
- *Ý tưởng:* gộp các cặp cùng khóa ngay tại tác vụ Map trước khi gửi.
- *Các bước:* chạy Map như cũ; trong tác vụ, gom giá trị theo khóa; gọi COMBINE; chỉ gửi kết quả. Tác vụ 1 gửi (mèo,2) thay cho hai cặp (mèo,1), nên $H$ từ 5 còn 4. Cặp "chó" vẫn đến từ hai tác vụ (`s03-03`).
- *Vì sao đúng:* phép gộp kết hợp, giao hoán. Thay một nhóm giá trị bằng tổng của nhóm, dù làm 0, 1 hay nhiều lần, thì tổng gửi tới Reduce không đổi (`s03-04`, có hàng mèo $[1,1]\to[2]$).
- *Khác (a) ở đâu:* thêm bước gộp cục bộ ở phía Map. Lượng gửi đi trở thành một khoảng, từ $m$ tới $\lvert Z\rvert$ (`s03-05`).
- **Kể lại được phần lớn.**

> **Không rút ra được (`s03-01` so với `s03-02`):** định nghĩa nói Combine được gọi "0, 1 hay nhiều lần", dòng dưới listing lại nói "đúng một lần gọi COMBINE". Sinh viên không biết câu nào đúng. Ngoài ra, ô "Khởi tạo: hoán vị $L_\kappa$" ở `s03-04` khó hiểu nếu không có lời giảng.

**(d) Trung bình bằng trạng thái tổng–số lượng, mạch 3.**
- *Ý tưởng:* gửi cặp (tổng, số lượng) thay cho trung bình cục bộ.
- *Các bước:* Map phát $(a_i,1)$; Combine cộng từng thành phần; Reduce cộng rồi chia. Dãy $[2,4]$, $[9]$ cho $(6,2)\oplus(9,1)=(15,3)$, ra 5; chia cách khác vẫn ra $(15,3)$ (`s03-09`).
- *Vì sao giải được:* trạng thái mang theo số lượng, nên phép gộp kết hợp, giao hoán. Gửi trung bình cục bộ thì ra 6 (`s03-07`).
- *Khác (c) ở đâu:* giá trị trung gian không còn là đầu ra, nên cần bước $\phi$ ở cuối.
- **Kể lại được.**

> **Không rút ra được (`s03-06`):** đây là bài toán thứ tư, nhưng không có ở mạch 1 (`s01-11`) và không có câu nào nối nó với đếm từ. Sinh viên không biết vì sao bài toán này xuất hiện.

**(e) Nhân ma trận–véc-tơ theo hàng (NHÂN-MA-TRẬN-VÉC-TƠ, MAP-TÍCH), mạch 4.**
- *Ý tưởng:* $y_i$ là một tổng theo khóa, giống $c(w)$ (bảng `s04-01`), nên khóa là hàng $i$ và giá trị là $a_{ij}v_j$.
- *Các bước:* mỗi tác vụ Map đọc cả $v$ một lần, phát $(i,a_{ij}v_j)$; Combine và Reduce cộng theo hàng; hàng vắng điền 0. `s04-04` chạy bốn khối, 16 cặp còn 8, ra $y=(9,8,9,11)$.
- *Vì sao đúng:* có bất biến "tổng giá trị khóa $i$ luôn bằng $y_i$" (`s04-05`). Khóa cột cho 16, không phải 11 (`s04-02`).
- *Khác (a) ở đâu:* khóa phải tự chọn, Map cần thêm $v$, và $H$ phụ thuộc cách chia đầu vào (hình ba lưới `s04-06`).
- **Kể lại được trọn vẹn.**

**(f) Chia dải (CHIA-DẢI, NHÂN-THEO-DẢI), mạch 5.**
- *Ý tưởng:* $v$ cần 8 TB, vượt 64 GB, nên cắt $A$ và $v$ thành $\beta\ge125$ dải; tác vụ của dải $\delta$ chỉ đọc đoạn $v^{(\delta)}$ (`s05-01`).
- *Các bước:* chia dải; chia mỗi dải thành phần; chạy Map có Combine với đoạn $v$ của dải (dòng duy nhất khác so với (e)); các bước còn lại như (e). Với $\beta=2$, $I=24$ (`s05-03`).
- *Vì sao giải được:* bộ nhớ mỗi tác vụ chỉ còn $N/\beta$. Ở $\beta=4$, mỗi tác vụ chỉ có một cột nên Combine không gộp được gì (`s05-04`).
- **Kể lại được trọn vẹn.**

**(g) Nhân hai ma trận bằng một công việc (MAP-NHÂN-BẢN, REDUCE-TÍCH-VÔ-HƯỚNG), mạch 6.**
- *Ý tưởng:* khóa là ô $(i,k)$; $a_{ij}$ được gửi tới $N$ ô của hàng $i$, $b_{jk}$ tới $N$ ô của cột $k$.
- *Các bước:* hình bốn reducer `s06-03`: 16 cặp, danh sách đến không theo thứ tự, ghép theo $j$ ra 19, 22, 43, 50.
- *Vì sao đúng:* mỗi ô nhận đủ hàng $i$ và cột $k$; ghép theo $j$ nên thứ tự đến không quan trọng (`s06-04`).
- *Khác (e) ở đâu:* một bản ghi sinh $N$ cặp, không dùng được Combine, và $H$ gấp $N$ lần $I$.
- **Kể lại được.** Riêng ý nhân bản chỉ có hình từ `s06-03`, còn `s06-01` toàn chữ.

**(h) Nhóm hàng–nhóm cột (MAP-THEO-NHÓM, REDUCE-KHỐI), mạch 7.**
- *Ý tưởng:* mỗi reducer tính cả một khối của $AB$, nên mỗi phần tử chỉ cần $g$ bản sao thay cho $N$ (hình `s07-01`: «8 + 8 = 16» so với «4 ô riêng: 32»).
- *Các bước:* $a_{ij}$ tới $g$ reducer của nhóm hàng $\gamma(i)$; REDUCE-KHỐI gọi lại REDUCE-TÍCH-VÔ-HƯỚNG cho từng ô.
- *Khác (g) ở đâu:* cho reducer nhận nhiều hơn ($q$ lớn hơn) thì cần ít bản sao hơn.

> **Không rút ra được (`s07-03`):**
> - Hàng REDUCE-KHỐI $(1,2)$ có cột "Ra" ghi "16 giá trị", nhưng đó là đầu vào của reducer. Không có chỗ nào cho thấy reducer phát ra bốn ô.
> - "Gấp đôi $q$ thì $H$ giảm một nửa" chỉ đọc lại công thức, không nói lý do.

**(i) Cận dưới cho một công việc (`s07-04`).** Reducer chỉ tính được ô $(i,k)$ khi có đủ hàng $i$ và cột $k$. Với $q_\omega$ giá trị, $s$ hàng và $t$ cột, reducer phủ nhiều nhất $q_\omega^2/(4N^2)$ ô, đạt khi $s=t$. Muốn phủ đủ $N^2$ ô thì $\sum q_\omega^2\ge4N^4$.

> **Không rút ra được (`s07-04`):** bước nhảy từ $\sum q_\omega^2$ sang $\rho$ cần đẳng thức $\sum_\omega q_\omega=2N^2\rho$, tức tổng giá trị nhận bằng số đầu vào nhân tỷ lệ nhân bản. Đẳng thức này chỉ có trong lời giải `s07-10`, sáu trang sau. Lý do $s=t$ cho nhiều ô nhất cũng không có chỗ trỏ tới Bài tập 02.8.

**(j) Hai công việc với khối vuông (MAP-KHỐI-VUÔNG, REDUCE-TỔNG-BỘ-PHẬN, MAP-ĐỒNG-NHẤT), mạch 7.**
- *Ý tưởng:* nhóm thêm chỉ số $j$. Reducer nhận một khối vuông của $A$ và một khối vuông của $B$ rồi tính tổng bộ phận; công việc 2 cộng các tổng bộ phận theo ô.
- *Vì sao vượt cận dưới:* "Bỏ bước 1 của cận dưới" (`s07-05`), nghĩa là reducer không còn phải tính trọn một ô. Sinh viên phải tự lật lại `s07-04` mới hiểu.
- *Các bước:* `s07-07` chạy đủ ba hàm, và fragment 4 nhắc "khác $q$".

> **Không rút ra được (`s07-05`, `s07-07`, `s07-08`):**
> - Vì sao $H$ giảm theo $\sqrt q$ chứ không theo $q$: dòng Trực quan chỉ đọc lại công thức.
> - Với $N=g=2$, mỗi tổng bộ phận chỉ có một số hạng, và $H_1=16$ bằng đúng $H$ của một công việc. Ví dụ chính vì thế không cho thấy khối vuông có lợi ở đâu.

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $C=I+H$ (`s01-07`) | $I$: tổng lượng các tác vụ Map đọc, kể cả từ đĩa của chính máy; $H$: tổng lượng các tác vụ Reduce nhận; đầu ra không tính. | Vì sao phần đọc tại chỗ vẫn tính (G1). |
| $I=H=\sum_i\ell_i$ (`s02-08`) | Mỗi từ được đọc một lần và sinh một cặp gửi đi; hai văn bản cho 5 + 5. | Đủ. |
| $T_P=(n/P-1+P-1)\tau$ (`s02-10`) | (1) mỗi máy cộng $n/P$ số của mình; (2) một máy cộng $P$ tổng bộ phận (hình `s02-09`: 10 rồi 24); hai phần bằng nhau ở $P=\sqrt n$. | Mâu thuẫn với "Map không cộng trước" (G3). |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s03-05`) | Vế trái: mỗi tác vụ gửi ít nhất một cặp cho mỗi khóa nó có. Vế phải: không gộp gì thì gửi mọi cặp. Hệ thống có thể bỏ Combine nên $H$ là một khoảng. | Đủ, trừ mâu thuẫn ở `s03-02` (G5). |
| $(s,c)\oplus(s',c')$, $\phi=s/c$ (`s03-07`) | Cộng tổng với tổng, số lượng với số lượng; chia một lần ở cuối. | Đủ. |
| $I=n+mN$ (`s04-06`) | $n$ bản ghi của $A$ cộng $m$ bản sao của $v$, mỗi tác vụ đọc một bản. | Đủ. Thiếu "$n$ phép nhân" ở phần đánh giá (mục 4). |
| $I=n+m\cdot N/\beta$ (`s05-04`) | Mỗi tác vụ chỉ đọc đoạn $v$ dài $N/\beta$. | Đủ. |
| $H=\rho\lvert\mathcal I\rvert$ (`s06-05`) | Mỗi bản ghi sinh $\rho$ cặp; $q$ là số giá trị một reducer nhận nhiều nhất; ở cấp 2: 2·8 = 16. | Đủ. |
| $\rho=g$, $q=\frac NgN+\frac NgN$, $H=4N^4/q$ (`s07-03`) | $g$ bản sao; reducer nhận $N/g$ hàng $A$ và $N/g$ cột $B$, mỗi hàng, cột dài $N$. | Lý do $H$ tỷ lệ nghịch với $q$ (G9). |
| $\rho\ge2N^2/q$ (`s07-04`) | Kể được bước 1–2. | Bước 3 thiếu cầu nối $\sum q_\omega=2N^2\rho$ (G8). |
| $H_1+H_2=2gN^2+gN^2=3\sqrt2N^3/\sqrt q$ (`s07-08`) | (1) mỗi phần tử $g$ bản sao; (2) mỗi ô có $g$ tổng bộ phận; thế $g=N\sqrt{2/q}$. | Lý do có $\sqrt q$ (G9). |
| Tỷ số $\frac{2\sqrt2}{3}\cdot\frac N{\sqrt q}$ (`s07-09`) | Lớn hơn 1 khi $q<8N^2/9$, tức bên trái giao điểm hai đường trên đồ thị. | Đủ. Hình tốt. |

### 1.4 Danh sách chỗ không rút ra được (cần sửa trước)

| # | Trang | Chỗ thiếu |
|---|---|---|
| G1 | `s01-01`, `s01-05`, `s01-07` | "Qua mạng" lệch với $I$; thiếu lý do: khối vẫn chuyển từ đĩa vào bộ nhớ. |
| G2 | `s02-01` | Hai số 6 và 4,25 không có dãy 2, 4, 9; «bản sao: 26» không được giải thích; không rõ Bổ đề được dùng ở đâu trong mạch 2. |
| G3 | `s02-04` so với `s02-09`, `s02-10` | "Map không cộng trước" mâu thuẫn với pha Map cộng $n/P$ số. |
| G4 | `s02-10` | Dòng lệch tải không nêu hệ quả lên $T_P$. |
| G5 | `s03-01` so với `s03-02` | "0, 1 hay nhiều lần" mâu thuẫn với "đúng một lần". |
| G6 | `s03-06` | Trung bình là bài toán mới, không có ở mạch 1, không nối với đếm từ. |
| G7 | `s07-03` | REDUCE-KHỐI không có đầu ra; cột "Ra" ghi đầu vào. |
| G8 | `s07-04` | Thiếu $\sum_\omega q_\omega=2N^2\rho$; thiếu chỗ trỏ tới Bài tập 02.8 cho ý $s=t$. |
| G9 | `s07-03`, `s07-08` | Không có trực giác cho "$H\propto1/q$" và "$H\propto1/\sqrt q$". |
| G10 | `s07-05`, `s07-07` | Không có tổng bộ phận nào gồm nhiều số hạng; với $N=g$ khối vuông không có lợi, mà mặt trang không nói ra. |
| G11 | `s01-11` | Vai trò của thuật toán trong hệ thống quá mỏng; ô PageRank hỏng công thức (mục 3). |

---

## 2. Đề xuất nào đã được thực hiện, thực hiện tốt đến đâu

### 2.1 Mười hai chỗ "không rút ra được" (K1–K12)

| Mục cũ | Trạng thái | Nhận xét |
|---|---|---|
| K1 "qua mạng" và $I$ | Một phần | Hình `chi-phi-i-h` và dòng Trực quan ở `s01-07` tốt; `s08-03` đã tách hai cột $I$, $H$. Nhưng `s01-01` và `s01-05` vẫn nói "qua mạng", và `s01-07` chưa nói vì sao (G1). |
| K2 tính chất ở `s02-01` | Một phần | Hình `s02-02` tô đường của "chó" và dòng "Map không cộng trước" ở `s02-04` rất tốt. Câu nối "gửi số đếm cục bộ là việc của Combine" chưa có, và chính dòng "Map không cộng trước" sinh ra mâu thuẫn G3. |
| K3 $T_P$ | Một phần | Đã có "$P=4$, tức $\sqrt n$" và dòng lệch tải. Chú giải (2) vẫn chỉ là "pha Reduce". |
| K4 tiền đề của Combine | Tốt | "0, 1 hay nhiều lần", $\phi$ định nghĩa tại chỗ, $W_\kappa$, bảng `s03-05` có tình huống cụ thể. Còn sót mâu thuẫn ở `s03-02` (G5). |
| K5 lời gọi khung ở `s03-08` | Tốt | Có dòng gọi CÔNG-VIỆC-MAPREDUCE như ghi chú. |
| K6 8 TB, $\beta\ge125$ | Tốt | Công thức hiển thị ở `s05-01`. |
| K7 $\beta=4$ cho $H=16$ | Tốt | Dòng Trực quan "phần một cột không gộp"; câu Trực quan sai trước đó đã được sửa. |
| K8 dòng số sai bài toán ở `s06-02` | Tốt | Đã bỏ dòng số; "Lưu ý" nay là điểm cài đặt thật. |
| K9 dòng $\rho q=2N^2$ | Tốt | Thay bằng "$H$ gấp $N$ lần $I$". |
| K10 vượt cận dưới, $\sqrt q$, $H_2$ | Một phần | Dòng mở `s07-05`, chú giải "(2) $g$ tổng bộ phận", ô "dưới cận một công việc" ở `s08-02`, dòng kết luận ở `s08-04`: tốt. Trực giác $\sqrt q$ và ví dụ có tổng bộ phận nhiều số hạng chưa có (G9, G10). |
| K11 24 so với 16 cặp | Tốt | Fragment 4 ở `s07-07` ghi "khác $q$". |
| K12 giả định $q=2\cdot10^4$ | Tốt | Dòng mở `s07-01` ngắn, đủ ý. |

### 2.2 Mười ba chỗ lệch trình tự (T1–T13)

| Mục cũ | Trạng thái | Nhận xét |
|---|---|---|
| T1 vai trò ở `s01-11` | Một phần | Có cột "Dùng làm gì", nhưng "chỉ mục đảo" không cho thấy đếm từ đóng vai gì trong hệ thống; ô PageRank hỏng công thức (mục 3). |
| T2 tính chất, ý chứng minh ở `s02-01` | Một phần | Ý "mỗi từ một tổng riêng" đã lên dòng dẫn `s02-00`. Ý chứng minh vẫn chỉ ở ghi chú diễn giả. |
| T3 bộ nhớ, xấu nhất của mạch 2 | Phần lớn | Đã có lệch tải. Bộ nhớ chỉ ở ghi chú diễn giả. Hai hàng pha thay biểu đồ cột chồng: chấp nhận được. |
| T4 lời gọi khung `s03-08` | Tốt | |
| T5 tham số COMBINE | Bác bỏ | Điều phối viên đã quyết, mình không bàn lại. |
| T6 tính đúng của trạng thái | Một phần, đạt | Fragment 6–7 ở `s03-09` chứng tỏ bằng số; lý do ở ghi chú diễn giả. Chấp nhận với vòng rút gọn. |
| T7 bài tập cuối mạch 3 | Chưa làm | Mục 12.7 giao cho recitation, nhưng bảng ngoại lệ (mục 11) và mục 0.10 không ghi mạch 3. |
| T8 bộ nhớ, tốt/xấu nhất ở mạch 4 | Tốt | Hình ba lưới với $H$ = 4, 8, 16 là hình tốt nhất của mạch. Còn thiếu "$n$ phép nhân" (Mệnh đề 02.30(c)). |
| T9 gọi hàm con ở `s05-02` | Phần lớn | Đã gọi CHIA-ĐẦU-VÀO, CHẠY-MAP-CÓ-COMBINE. Dòng 4 vẫn liệt kê tên chứ chưa thành lời gọi. |
| T10 ngoại lệ mạch 5 | Tốt | |
| T11 cài đặt mạch 6 | Tốt | |
| T12 thời gian, ma trận thưa ở mạch 6 | Tốt | |
| T13 vị trí cận dưới | Tốt | Bước 3 rút gọn, có câu "nhóm hàng–cột đạt cận". Đề xuất đổi tiêu đề bị bác bỏ. |

### 2.3 Các đề xuất khác

| Đề xuất cũ | Trạng thái |
|---|---|
| Trung bình phát biểu như bài toán | Tốt (`s03-06` có "Đầu vào:", "Đầu ra:"), nhưng vẫn chưa là "bài toán của mạch 1" (G6). |
| Đóng vòng ví dụ kho web | Chưa làm; đưa vào ghi chú diễn giả vì lý do mật độ. Đề xuất cách khác ở mục 5.3. |
| H1 hình $I$, $H$; H3 đồ thị $H$ theo $q$; H4 tô ô của $b_{21}$; H5 gọi lại $b_{21}$ ở mạch 6 | Đã làm, tốt. |
| H2 biểu đồ cột chồng | Thay bằng hai hàng pha trong bảng; chấp nhận được. |
| Câu hỏi mạch 5 chỉ kiểm phép thế số | Chưa đổi (mục 3.2). |
| N1 bài tập phương sai cho mạch 3 | Không làm; phương sai thành câu tự kiểm tra 2 ở `s08-05`. |

---

## 3. Mạch truyện của cả bài

### 3.1 Thứ tự các mạch

Thứ tự 1 → (2, 3) → (4, 5) → (6, 7) → 8 đúng: khóa có sẵn (từ), rồi khóa phải chọn (hàng), rồi một đầu vào góp vào nhiều đầu ra (ô). Combine đứng trước mạch 4 vì thuật toán chính của mạch 4 dùng Combine. Bảng `s04-01` đặt $c(w)$ cạnh $y_i$ là cầu nối tốt nhất bài.

Ba điểm cần chỉnh:

1. **Trung bình là bài toán thứ tư nhưng không được giới thiệu ở mạch 1 (G6).** Quy tắc yêu cầu ứng dụng của mỗi bài toán nêu một lần ở mạch 1. Cách rẻ nhất là coi trung bình là **biến thể của đếm từ**: vẫn là thống kê theo khóa, chỉ đổi phép gộp. Nói điều này ở dòng dẫn `s03-00` (dòng dẫn không tính số đếm), ví dụ: "Trung bình theo khóa là đếm từ với phép gộp khác; Combine gửi trung bình cục bộ thì sai." Ghi lựa chọn này vào storyboard chung, mục 0.3.
2. **Bài tập 02.5 (`s07-10`) cách trang của nó (`s07-04`) sáu trang.** Vị trí cuối mạch là đúng, nhưng tiêu đề hoặc câu hỏi cần nhắc lại: "bước cuối của cận dưới".
3. **Ví dụ trung tâm "kho web" mở ở `s01-05`, `s01-07` rồi không quay lại trên mặt trang.** Đề xuất ở mục 5.3.

### 3.2 Câu hỏi và đầu ra của từng mạch

| Mạch | Câu hỏi | Nhận xét |
|---|---|---|
| 1 | $b_{21}$ góp vào ô nào | Tốt, được gọi lại ở lớp 1 của `s06-03`. Nhưng câu hỏi này chuẩn bị cho mạch 6, còn hiểu nhầm nặng nhất của mạch 1 là G1. Nếu muốn, có thể giao G1 cho câu tự kiểm tra ở ghi chú diễn giả `s01-07`. |
| 2 | REDUCE được gọi mấy lần | Tốt: nhắm đúng chỗ dễ lẫn giữa reducer và tác vụ Reduce. |
| 3 | Gửi trung bình cục bộ thì Reduce trả gì | Tốt. Phương án (C) 4,25 dựa vào `s02-01`, nên G2 phải được sửa thì phương án này mới có nghĩa. |
| 4 | Khóa nào gom đủ $y_4$ | Tốt nhất bài. |
| 5 | $\beta=2$: $I$ bằng bao nhiêu | Vẫn chỉ kiểm phép thế số. Đổi sang "$\beta=2$: mỗi tác vụ giữ mấy thành phần của $v$? (A) 4 (B) 2 (C) 1" thì kiểm đúng ý bộ nhớ của mạch. Dòng lời giải giữ $I=24$. |
| 6 | Map phát mấy cặp | Tốt. |
| 7 | Cùng $q$, hai công việc hơn khi nào | Tốt; đồ thị `s07-09` trả lời bằng hình. |
| 8 | Ba câu tự kiểm tra | Tốt. |

**Đầu ra trong bảng mạch (`storyboard-chung.md` mục 1) khớp mặt trang.** Có hai chỗ lệch nhỏ trong tệp chung:
- mục 3 (thuật ngữ) ghi $\phi$ xuất hiện lần đầu ở `s03-07`, nhưng `s03-04` đã dùng;
- mục 0.10 và bảng ngoại lệ mục 11 không ghi mạch 3 thiếu bài tập cuối mạch, dù mục 12.7 có giải thích.

### 3.3 Liên kết giữa các mạch

Mọi liên kết đã có số trên mặt trang:
- 1 → 2: "số đếm 2 của chó";
- 2 → 3: "4 cặp thay 5", dòng mở `s03-01`;
- 4 → 5: 8 TB;
- 5 → 6: "mỗi bản ghi một lần" so với "cả một hàng ô";
- 6 → 7: "2 tỷ cặp".

Đây là tiến bộ rõ nhất so với bản trước. Còn hai chỗ yếu:
- Liên kết 2 → 3 có một "liên kết ngầm" chưa nói ra: mô hình thời gian ở `s02-09` đã dùng gộp trước tại máy, tức Combine (G3). Nói ra thì G3 hết mâu thuẫn và mạch 3 có thêm một lý do để học.
- Cận dưới → khối vuông: câu "Bỏ bước 1 của cận dưới" (`s07-05`) đúng nhưng cụt (mục 5.1).

---

## 4. Kiểm trình tự NT-DSFA-14 (bản hiện tại)

**Phần đạt:**
- Ba bài toán có bài toán và ví dụ ở mạch 1.
- Ứng dụng nêu một lần ở `s01-11`.
- Mọi listing có chạy tay ngay sau, số và hình hiện dần (tám trang ▶).
- Hàm con có tên và được gọi lại: CÔNG-VIỆC-MAPREDUCE ở `s03-08`, `s04-03`, `s06-02`, `s07-02`, `s07-06`; REDUCE-TÍCH-VÔ-HƯỚNG ở REDUCE-KHỐI.
- Không có đoạn mã trên trang chiếu.
- Thuật toán chính đi đủ vòng (mạch 2, 4, 6); cải tiến đi vòng rút gọn (mạch 3, 5, 7).

**Các chỗ còn lệch:**

| # | Mạch, bước | Trang | Lệch | Đề xuất (không thêm trang) |
|---|---|---|---|---|
| L1 | 1, bước 3 | `s01-11` | Cột "Dùng làm gì" chưa nêu vai trò. Cột "Hệ thống" trộn công ty (Google), thuật toán (PageRank) và thư viện (Spark MLlib). Ô "góp $N$ ô" ở cột "Giới hạn" là tính chất, không phải giới hạn tài nguyên (ghi chú: bộ nhớ mỗi tác vụ). Ô PageRank có công thức hỏng: `$Npprox10^{12}$` (dòng 139 của `storyboard-cac-mach.md`, mất `\a` của `\approx`). | Sửa thành `$N\approx10^{12}$`. Đổi ô: "chỉ mục đảo: khóa từ, giá trị văn bản"; "mỗi vòng lặp một $y=Av$"; "BlockMatrix: chia chỉ số $j$" (nối thẳng tới khối vuông mạch 7). Giới hạn hai ma trận: "bộ nhớ mỗi tác vụ". Mỗi ô vẫn ≤ 6 chữ; đo lại vì trang đang 58/60. |
| L2 | 2, bước 4 | `s02-01` | Bổ đề có chứng minh trong ghi chú, mặt trang không có ý chứng minh. Giả thiết "mỗi số đúng một lần" chỉ có ở nhãn hình. Phản ví dụ thiếu dữ kiện (G2). | Mục 5.1, sửa G2. Ý chứng minh vẫn để ở ghi chú diễn giả, chấp nhận được với trần 30. |
| L3 | 2, bước 8 | `s02-08`…`s02-10` | Bộ nhớ (reducer của $w$ giữ $c(w)$ giá trị) chỉ ở ghi chú diễn giả. Trường hợp trung bình (giao khóa ngẫu nhiên, Nhận xét 02.18) không có. Dòng lệch tải không nối với $T_P$ (G4). | Đổi dòng Nhận xét thành: "**Lệch tải** (skew): reducer của $w^\ast$ giữ $c(w^\ast)$ giá trị; pha Reduce $\ge(c(w^\ast)-1)\tau$." Câu này gộp được cả bộ nhớ lẫn trường hợp xấu nhất. Ý giao ngẫu nhiên để ở ghi chú diễn giả. |
| L4 | 2, bước 8 | `s02-09`, `s02-10` | Mô hình thời gian dùng gộp tại máy, trái với thuật toán vừa dạy (G3). | Mục 5.1. |
| L5 | 3, bước 6 | `s03-02` | Dòng dưới listing mâu thuẫn với định nghĩa (G5). | Mục 5.1. |
| L6 | 3, bước 1–3 | `s03-06` | Bài toán mới không có ứng dụng, ví dụ ở mạch 1 (G6). | Coi là biến thể của bài toán 1 (mục 3.1). |
| L7 | 3, bước 10 | — | Không có bài tập cuối mạch; không ghi ngoại lệ. | Ghi ngoại lệ vào mục 11 như mạch 5, kèm lý do của mục 12.7. |
| L8 | 4, 6, bước 7 | `s04-03`, `s06-02` | Dòng "Lưu ý" (cài đặt) đứng trên trang listing, trước chạy tay. Trình tự đúng là mã giả → chạy tay → cài đặt. | Chấp nhận: gộp để giữ trần 72, và "Lưu ý" ngắn. Ghi rõ ngoại lệ thứ tự trong mục 11 cho nhất quán. |
| L9 | 4, bước 8 | `s04-06` | Thiếu thời gian: $n$ phép nhân ở Map (Mệnh đề 02.30(c)). | Đổi "Bộ nhớ: $N$ mỗi tác vụ." thành "Bộ nhớ $N$ mỗi tác vụ; tổng $n$ phép nhân." Bỏ dòng "Có Combine, $H$ đổi theo cách chia" vì ba lưới trong hình đã nói ý này. |
| L10 | 5, bước 6 | `s05-02` | Dòng 4 liệt kê tên thủ tục chứ không gọi; "MAP-TÍCH đọc $v^{(\delta)}$" là tham số ngầm. | Dòng 4: `G ← PHÂN-PHỐI-VÀ-NHÓM(Z₁,…,Zₘ, h, r); Y_z ← CHẠY-REDUCE(G_z, REDUCE-CỘNG)` cộng dòng nối "điền hàng vắng". Cột phải vẫn ≤ 14 dòng. Nhỏ, có thể bỏ qua. |
| L11 | 6, bước 4–5 | `s06-01` | Tính chất và ý tưởng gộp vào một trang chữ; hình nhân bản đầu tiên chỉ có ở chạy tay. | Mục 5.2, hình H-A. |
| L12 | 7, bước 4 trong mạch cải tiến | `s07-04` | Cận dưới là tính chất của bài toán nhưng đứng giữa mạch cải tiến (đã chấp nhận ở vòng 1). Bước 3 thiếu cầu nối (G8). | Bước 3: "Phủ đủ $N^2$ ô; tổng giá trị nhận $\sum_\omega q_\omega=2N^2\tC\rho$:" rồi công thức; bước 2 thêm "($s=t$: Bài tập 02.8)". Trang đang 43/50, đủ chỗ. |
| L13 | 7, chạy tay | `s07-03` | Chạy tay không cho thấy đầu ra của REDUCE-KHỐI (G7). | Hàng REDUCE-KHỐI: "Vào" = "8 + 8 = 16 giá trị"; "Ra" = "4 ô: (1,3), (1,4), (2,3), (2,4)". |
| L14 | 7, đánh giá cải tiến | `s07-03`, `s07-08` | Độ phức tạp có công thức nhưng không có trực giác (G9). | Mục 5.2. |

---

## 5. Đề xuất trình bày trực quan hơn

### 5.1 Ưu tiên 1: sửa các mâu thuẫn để sinh viên tự kể lại được

1. **G1 (`s01-01`, `s01-05`, `s01-07`).**
   - Luận điểm `s01-01`: "Tính tổng theo khóa trên nhiều máy, chuyển càng ít dữ liệu càng tốt." (bỏ "qua mạng").
   - Hộp `s01-05`: "…ít dữ liệu phải chuyển nhất…".
   - Hình `chi-phi-i-h-slide.svg`: thêm nhãn «đĩa → bộ nhớ» (4 âm tiết, không tính số đếm) trên mũi tên (1), ngay chỗ đĩa của chính máy. Như vậy lý do nằm trên hình mà trang vẫn 30/30.
   - `s08-00` giữ "một lượng gửi qua mạng", vì ở đó nói về $H$.
2. **G2 (`s02-01`).**
   - Thay dòng "Trung bình không kết hợp: 6 hay 4,25, đúng 5." bằng "Trung bình hai số: giao hoán, không kết hợp."
   - Trong hình `cong-sau-so-slide.svg`, thêm một ô nhỏ ở góc dưới: dãy «2, 4, 9» với hai cây gộp, nhánh trái «(2,4) trước: 6», nhánh phải «(4,9) trước: 4,25», chân ô «đúng: 5». Nhãn dài hơn 5 âm tiết sẽ bị tính, nên dùng số và mũi tên là chính.
   - Bổ đề viết lại: "**Bổ đề.** Mỗi số gộp đúng một lần; mọi cách chia, mọi thứ tự: cùng kết quả." Nhãn «bản sao: 26» lúc đó có câu đối ứng và nối được với "ba bản sao" ở `s01-06`.
   - Bảng tính đúng `s02-07`, hàng *chạy Reduce*: đổi cột "Dùng" thành "khóa ở một nhóm; Bổ đề" để sinh viên thấy Bổ đề được dùng ở đâu.
3. **G3 (`s02-09`, `s02-10`).**
   - `s02-09` đổi dòng "Mô hình:" thành: "**Mô hình:** $n$ số của một khóa; pha Map cộng trước tại máy (Combine, mạch 3); mỗi phép cộng $\tau$; pha xong khi máy chậm nhất xong."
   - Để giữ trần 30, chuyển "Sáu số: $T_1=5\tau$, $T_3=3\tau$" vào hình thành hai nhãn «$T_1=5\tau$», «$T_3=3\tau$».
   - Chú giải `s02-10`: "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng bộ phận."
   - Mâu thuẫn biến thành liên kết 2 → 3: đếm từ không gộp tại máy, nhưng muốn nhanh và gửi ít thì nên gộp.
4. **G5 (`s03-02`).** Dòng dưới listing: "Listing gọi COMBINE một lần mỗi khóa; hệ thống thật có thể gọi 0 hay nhiều lần." Câu này nối thẳng sang giả thiết thứ hai của `s03-04`. Ô "Khởi tạo" ở `s03-04` đổi thành "$W_\kappa$: Map vừa phát".
5. **G10 và cầu nối cận dưới (`s07-05`).**
   - Dòng mở: "Cận dưới cần reducer tính trọn ô; ở đây reducer chỉ tính tổng bộ phận."
   - Hình `khoi-vuong-slide.svg` vẽ $N=4$, $g=2$ (không phải $N=2$):
     - $A$ bên trái, $B$ phía trên, lưới $AB$ $4\times4$ ở giữa;
     - tô khối $A_{\hat1\hat1}$ (hàng 1–2, cột 1–2) và khối $B_{\hat1\hat1}$;
     - một ô $(1,1)$ có hai mũi tên tới, nhãn «$x_{1\hat11}$: $j=1,2$» và «$x_{1\hat21}$: $j=3,4$».

     Sinh viên thấy được một tổng bộ phận gồm hai số hạng.
   - `s07-07` (fragment 4) thêm vế: "$N=g$: mỗi khối một phần tử, $H_1$ bằng một công việc." Nhờ vậy, việc ví dụ nhỏ không có lợi được nói ra chứ không để sinh viên tự phát hiện.

### 5.2 Ưu tiên 2: trực giác cho ba thuật toán nhân hai ma trận

**Ý chung (G9):** mỗi phép nhân $a_{ij}b_{jk}$ cần hai giá trị gặp nhau ở cùng một reducer. Tổng cộng có $N^3$ phép nhân, tức $2N^3$ lượt dùng giá trị. Gọi $u$ là số phép nhân mà mỗi giá trị nhận được tham gia. Khi đó $H_1=2N^3/u$, với $H_1$ là lượng gửi của công việc chứa phép nhân. Cả ba thuật toán chỉ khác nhau ở $u$:

| Thuật toán | Reducer nhận | $u$ | $H_1=2N^3/u$ |
|---|---|---|---|
| một công việc | 1 hàng + 1 cột | $1$ | $2N^3$ |
| nhóm hàng–cột | $N/g$ hàng + $N/g$ cột, dài $N$ | $N/g=q/(2N)$ | $4N^4/q$ |
| khối vuông | hai khối vuông cạnh $N/g$ | $N/g=\sqrt{q/2}$ | $2\sqrt2N^3/\sqrt q$ |

(Kiểm: với nhóm hàng–cột, $q=2N^2/g$; với khối vuông, $q=2N^2/g^2$. Cả hai khớp các mệnh đề 02.38 và 02.41.)

Ý này giải thích cùng lúc ba điều:
- vì sao nhóm hàng–cột giảm theo $q$: $u$ tăng tuyến tính theo $q$, vì một chiều của khối luôn dài $N$;
- vì sao khối vuông giảm theo $\sqrt q$: khối vuông có diện tích (giá trị nhận) tăng theo cạnh bình phương, thể tích (phép nhân) theo cạnh lập phương;
- vì sao ví dụ $N=g=2$ không có lợi: $u=1$.

Cách đưa lên mặt trang, không thêm trang:
- `s06-05`, dòng Trực quan: "Mỗi giá trị gửi đi dùng cho đúng 1 phép nhân." (thay "$H$ gấp $N$ lần $I$"; ý này đã có trong bảng).
- `s07-03`, fragment 4: "**Trực quan.** Mỗi giá trị gửi đi dùng cho $N/g=q/(2N)$ phép nhân; gấp đôi $q$, gửi một nửa."
- `s07-08`, dòng Trực quan: "**Trực quan.** Khối vuông: mỗi giá trị dùng cho $N/g=\sqrt{q/2}$ phép nhân; $q$ gấp 4, gửi một nửa."
- Tùy chọn, **hình H-B** thay hình phẳng của `s07-05`, hoặc đặt ở `s07-09` nếu đồ thị được đổi sang phương án lùi:
  - khối lập phương $N\times N\times N$ biểu diễn các phép nhân, ba trục $i$, $j$, $k$;
  - mặt $(i,j)$ ghi «$A$», mặt $(j,k)$ ghi «$B$»;
  - hai vật thể tô: một thanh $\frac Ng\times N\times\frac Ng$ nhãn «nhóm hàng–cột», một khối nhỏ $\frac Ng\times\frac Ng\times\frac Ng$ nhãn «khối vuông»;
  - chú thích: «thể tích: phép nhân», «hình chiếu: giá trị nhận».

  Nếu sợ hình 3D khó đọc ở 390 px, giữ hình phẳng của 5.1.5.

**Hình H-A cho `s06-01` (L11):**
- lưới $N\times N$ của $AB$, tô cả hàng $i$ nhãn «$a_{ij}$: $N$ ô», tô cả cột $k$ nhãn «$b_{jk}$: $N$ ô»;
- ô giao nhau viền đậm, nhãn «khóa $(i,k)$»;
- dùng ký hiệu chứ không dùng số $2\times2$, để không lộ đáp án câu hỏi của mạch.

Hình thay hai dòng chữ "$a_{ij}$ có ở $N$ ô hàng $i$; $b_{jk}$ ở $N$ ô cột $k$." và "Khóa là ô $(i,k)$." Trang ước còn khoảng 24, dưới trần 30.

### 5.3 Ưu tiên 3: chỉnh nhỏ

- **`s08-03`:** đổi cột "Điều kiện" thành "Khóa": từ $w$; hàng $i$; nhóm $(\hat\imath,\hat k)$; $(\hat\imath,\hat\jmath,\hat k)$ rồi $(i,k)$. Điều kiện $q<8N^2/9$ chuyển vào nhãn hàng. Bảng lúc đó trả lời đủ cả "bằng cách nào" của câu hỏi trung tâm, khớp với dòng dẫn `s08-00` ("một khóa…, một lượng gửi…").
  - Hàng đếm từ, ô $H$: ghi "$\le\sum_i\ell_i$" và nói rõ là có Combine, cho nhất quán với hàng ma trận–véc-tơ.
  - Thêm fragment 5 (trang đang 28/40): "Kho web: không Combine, $H$ bằng số từ của 400 TB." Dòng này đóng vòng ví dụ trung tâm.
- **`s03-00`:** dòng dẫn coi trung bình là biến thể của đếm từ (mục 3.1).
- **`s07-10`:** câu hỏi mở bằng "Bước cuối của cận dưới:".
- **`s05-03`:** đổi câu hỏi của mạch theo mục 3.2.
- **`s03-01`:** lý do giữ "the" trong hình ("để không lộ chạy tay `s03-03`") không còn đứng được, vì dòng mở cùng trang đã nói "Máy 1 gửi (mèo, 1) hai lần". Nên đổi hình sang "mèo" cho khớp ví dụ xuyên suốt, hoặc ghi nguồn DG04 dưới hình.
- **`storyboard-chung.md`:** sửa mục 3 ($\phi$ xuất hiện lần đầu ở `s03-04`); thêm mạch 3 vào mục 0.10 và bảng ngoại lệ mục 11; ghi ngoại lệ "cài đặt trước chạy tay" của `s04-03`, `s06-02`.

---

## 6. Ngân sách trang (trần 72, NT-DSFA-16)

Mọi đề xuất ở mục 4 và 5 sửa trên trang có sẵn, không thêm, không bỏ trang. Tổng vẫn là 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72**.

Các trang cần đo lại bằng bộ đếm của cổng sau khi sửa vì đang sát trần:
- `s01-11` (58/60);
- `s02-01` (30/30): thêm vế Bổ đề, bớt dòng trung bình;
- `s02-09` (22/30): thêm mô hình, bớt dòng sáu số;
- `s02-10` (36/40);
- `s04-06` (29/30);
- `s06-01`: thêm hình, bớt hai dòng chữ.

---

## 7. Chấm điểm

Bản sửa tiến bộ rõ: mạch 4, 5, 6 kể lại được trọn vẹn chỉ từ mặt trang. Nhưng mục Kể lại như sinh viên vẫn còn 11 chỗ không rút ra được (G1–G11). Trong đó có bốn mâu thuẫn giữa hai trang (G1, G3, G5, và G2 về dữ kiện), và ý 3 chưa đủ ở $T_P$, $H=4N^4/q$, $3\sqrt2N^3/\sqrt q$, $\rho\ge2N^2/q$. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
