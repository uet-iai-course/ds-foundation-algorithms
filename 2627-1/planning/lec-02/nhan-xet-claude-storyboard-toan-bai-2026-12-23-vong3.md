# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `d7c7cd0` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 9,0; Hiểu trực quan thuật toán 9,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 9,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Rà storyboard Bài 02 (bản sau chỉnh sửa vòng 2): Mô hình tính toán MapReduce

Mã trang viết gọn: `s02-05` là `lec02-s02-05`. Mục "Kể lại như sinh viên" chỉ dựa vào trường "Mặt trang" và hình dự kiến trong `storyboard-cac-mach.md`. Ghi chú bài giảng chỉ dùng để đối chiếu khi chấm. Mình đã tính lại mọi số chạy tay và mọi số trong bảng của mạch 4–8 (ma trận $4\times4$, ba lưới, bảng dải, $N=4$, $N=12$, đồ thị $q$), và không thấy số nào sai.

## 0. Tóm tắt

- **Bản sửa đã làm gần hết các đề xuất của vòng trước, và làm tốt.**
  - 11 chỗ "không rút ra được" (G1–G11): 8 chỗ xong hẳn, 3 chỗ xong phần lớn (G3, G6, G9).
  - 14 chỗ lệch trình tự (L1–L14): 10 chỗ xong. L7 và L8 đã ghi thành ngoại lệ. L3 và L10 xong một phần. L11 bị bác.
  - Những thay đổi có tác dụng lớn nhất:
    - dải chứng minh trên hình `s02-01`;
    - hàng "Map không cộng" ở `s02-10`;
    - dòng dưới listing `s03-02` gỡ mâu thuẫn "0, 1 hay nhiều lần";
    - cầu nối $\sum_\omega q_\omega=2N^2\rho$ ở `s07-04`;
    - dãy "mỗi giá trị gửi đi dùng cho $u$ phép nhân" ở `s06-05`, `s07-03`, `s07-08`.
- **Mục Kể lại như sinh viên nay làm được đủ chỉ từ mặt trang và hình.** Không còn chỗ nào chặn hẳn việc kể lại. Còn năm chỗ mơ hồ hoặc nối lỏng (mục 1.4). Chỗ đáng sửa nhất là **lỗi mới ở `s02-01`**: câu Bổ đề bỏ mất giả thiết "$\oplus$ kết hợp, giao hoán", nên phản ví dụ trung bình ngay dưới nó trông như bác bỏ chính Bổ đề.
- **Tệp chung `storyboard-chung.md` chưa đồng bộ với các mạch:**
  - bảng mạch ghi sai câu hỏi của mạch 5 và mạch 8;
  - liên kết 5 → 6 còn giữ lỗi nội dung "cả một hàng ô", dù lỗi này đã sửa trên mặt trang `s06-00`;
  - bốn hàng của mục 4.2 ghi chữ cũ.
- **Ngân sách trang:** mọi đề xuất sửa trên trang có sẵn, đa số bằng nhãn hình (nhãn hình không tính vào số đếm). Tổng vẫn 72 trang.

---

## 1. Kể lại như sinh viên

### 1.1 Ý đồ của phần này

Kho web 400 TB đọc trên một máy mất 132 ngày, trên 1 000 máy còn 3,2 giờ (`s01-05`). Vì thế dữ liệu nằm rải trên nhiều máy, mỗi khối có ba bản sao (`s01-06`). Cả ba bài toán của bài (đếm từ, $y=Av$, $AB$) có đầu ra là những tổng mà số hạng nằm ở nhiều máy. Không máy nào tự biết "chó" có số đếm 2 (`s01-08`…`s01-11`). Phải chuyển dữ liệu để gom số hạng về một chỗ, và câu hỏi là làm sao tính đúng mà chuyển ít nhất, đo bằng $C=I+H$ (`s01-07`).

Bài đi theo thứ tự:
1. khung MapReduce trên bài đếm từ;
2. Combine để gộp sớm, và trạng thái gộp cho trung bình;
3. nhân ma trận–véc-tơ theo hàng, rồi theo dải khi $v$ không vừa bộ nhớ;
4. nhân hai ma trận bằng một công việc, nhóm hàng–cột, cận dưới của mọi thuật toán một công việc, rồi khối vuông hai công việc vượt được cận đó;
5. tổng kết, trả lời câu hỏi "khóa nào gom đủ mỗi tổng, gửi ít nhất bao nhiêu" (`s08-03`).

Mâu thuẫn "qua mạng" so với $I$ của vòng trước (G1) nay đã tự giải được nhờ hình `s01-07`. Nhãn «đĩa vào bộ nhớ» cho biết vì sao phần đọc tại chỗ vẫn tính vào $I$. Hai nhãn «mọi cách: 400 TB» (cho $I$) và «tùy thiết kế» (cho $H$) cho biết vì sao thiết kế chủ yếu nhắm vào phần gửi qua mạng. **Kể lại được.**

### 1.2 Từng thuật toán

**(a) Công việc MapReduce cho đếm từ (mạch 2).**
- *Ý tưởng:* mỗi lần một từ xuất hiện, phát (từ, 1); hệ thống đưa mọi cặp cùng từ về một reducer, ở đó cộng lại.
- *Các bước:*
  1. chia đầu vào thành $m$ đoạn, mỗi vị trí thuộc đúng một đoạn;
  2. mỗi tác vụ Map phát cặp;
  3. hàm $h$ gửi cặp khóa $\kappa$ tới tác vụ Reduce $h(\kappa)$, ở đó các giá trị xếp thành $L_\kappa$;
  4. mỗi khóa được gọi REDUCE một lần.

  Bốn lớp hình ở `s02-05` chạy đủ bốn bước trên hai văn bản: 5 cặp, ba lần gọi REDUCE.
- *Vì sao đúng:* bảng bốn hàng ở `s02-07`, có hàng "cộng $L_w$ nhờ Bổ đề".
- *Khác cách làm trên một máy ở đâu:* dải «một máy: tách từ, sắp xếp, đếm» trên hình `s02-02`.
- **Kể lại được.**

**(b) Thời gian pha khi cộng $n$ số trên $P$ máy (`s02-09`, `s02-10`).** Một pha xong khi máy chậm nhất xong. Hình có nhãn «Map cộng tại máy»: thêm máy thì pha Map ngắn đi, pha Reduce dài ra, và $T_P$ nhỏ nhất ở $P=\sqrt n$. Hàng "Map không cộng" ghi 15 ở mọi $P$, nên sinh viên thấy ngay: không gộp tại máy thì thêm máy cũng vô ích. **Kể lại được.** Còn hai chỗ nối lỏng (M2 ở mục 1.4): mặt trang không nói thuật toán nào làm việc "cộng tại máy", và câu lệch tải không nói nó áp dụng cho trường hợp nào.

**(c) Combine (mạch 3).**
- *Ý tưởng:* gộp các cặp cùng khóa ngay ở tác vụ Map.
- *Các bước:* lớp «COMBINE» của `s03-03` chập (mèo, 1)×2 thành (mèo, 2), nên $H$ từ 5 còn 4; chó vẫn đến từ hai tác vụ.
- *Vì sao đúng:* có bất biến $W_\kappa$; Combine thay *một phần* $L$ bằng tổng của nó, và "gọi tùy ý" (`s03-04`). Dòng dưới listing `s03-02` nói rõ mã giả gọi một lần, còn hệ thống thật có thể gọi 0 hay nhiều lần.
- *Khác (a) ở đâu:* lượng gửi đi thành một khoảng, từ $m$ tới $\lvert Z\rvert$ (`s03-05`).
- **Kể lại được.**

**(d) Trung bình bằng trạng thái tổng–số lượng.**
- *Ý tưởng:* gửi (tổng, số lượng) thay cho trung bình cục bộ.
- *Vì sao giải được:* nếu gửi trung bình cục bộ thì Reduce ra 6 chứ không ra 5 (`s03-07`). Trạng thái $(s,c)$ cộng từng thành phần nên kết hợp, giao hoán, và Combine dùng được. Chia theo cách khác vẫn ra $(15,3)$ (`s03-09`).
- **Kể lại được.** Câu dẫn `s03-00` gọi trung bình là "tổng theo khóa". Câu này chưa chính xác (M3).

**(e) Nhân ma trận–véc-tơ theo hàng.** Bảng `s04-01` đặt $c(w)$ cạnh $y_i$ và để trống ô khóa. Hình `s04-02` cho thấy khóa cột ra 16, không phải 11. Mỗi tác vụ đọc cả $v$, vì một phần có thể chứa mọi cột. Chạy tay `s04-04` ra 16 cặp, còn 8 cặp sau Combine. Có bất biến ở `s04-05`, ba lưới $H$ = 4, 8, 16 ở `s04-06`. **Kể lại trọn vẹn.**

**(f) Chia dải.** Mặt trang đi theo thứ tự: quan sát ($A_{11}$ chỉ dùng $v_1, v_2$), lý do, cách chia, rồi phép tính $\beta\ge125$ (`s05-01`). Câu hỏi của mạch nay kiểm đúng ý bộ nhớ ("giữ mấy số của $v$"). **Kể lại trọn vẹn.**

**(g) Một công việc, khóa là ô.** Công thức `aligned` có ô tô ở `s06-01` cho thấy $a_{12}$ nằm ở ô 19 và 22, $b_{21}$ ở ô 19 và 43. Bốn reducer ở `s06-03` nhận danh sách xáo trộn rồi ghép theo $j$. Câu "Mỗi giá trị gửi đi dùng cho 1 phép nhân" ở `s06-05` mở đầu dãy trực giác cho cả ba thuật toán nhân hai ma trận. **Kể lại được.**

**(h) Nhóm hàng–cột.** Một reducer tính cả một khối, nên mỗi phần tử chỉ cần $g$ bản sao (`s07-01`). Hàng REDUCE-KHỐI ở `s07-03` nay có đầu ra là 4 ô. "Mỗi giá trị dùng cho $N/g=q/(2N)$ phép nhân; $q$ gấp đôi, $H$ còn nửa." **Kể lại được.**

**(i) Cận dưới.** Lập luận có ba bước, có cầu nối $\sum_\omega q_\omega=2N^2\rho$, và trỏ tới Bài tập 02.8 cho ý $s=t$ (`s07-04`). **Kể lại được.**

**(j) Khối vuông, hai công việc.**
- *Vì sao vượt được cận dưới:* dòng mở `s07-05`: "Cận dưới cần reducer tính trọn ô; ở đây reducer chỉ tính tổng bộ phận."
- *Ví dụ tổng bộ phận có hai số hạng:* $x_{1\hat21}=a_{13}b_{31}+a_{14}b_{41}$.
- *Ví dụ nhỏ không có lợi:* fragment 4 của `s07-07` nói ra điều này.
- *Vì sao giảm theo $\sqrt q$:* từ $q=(N/g)^2+(N/g)^2$ suy ra $N/g=\sqrt{q/2}$.
- **Kể lại được.** Vế "$q$ gấp 4, gửi một nửa" và đẳng thức nối ba thuật toán (nhóm hàng–cột, khối vuông, một công việc) phải tự suy (M4).

### 1.3 Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Trạng thái |
|---|---|---|
| $C=I+H$ (`s01-07`) | $I$: các tác vụ Map đọc vào, kể cả từ đĩa của chính máy; kho web mọi cách đều 400 TB. $H$: lượng gửi tới Reduce, tùy thiết kế. Đầu ra không tính, vì nó được đếm ở tác vụ sau. | Đủ |
| $I=H=\sum_i\ell_i$ (`s02-08`) | Mỗi từ đọc một lần, sinh một cặp: 5 + 5 = 10. Reduce cộng $5-3$ lần. | Đủ (số 3 là số khóa, phải tự suy) |
| $T_P$ (`s02-10`) | (1) mỗi máy cộng $n/P$ số của nó; (2) một máy cộng $P$ tổng. Hai phần bằng nhau ở $P=\sqrt n$. | Đủ |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s03-05`) | Vế trái: mỗi tác vụ gửi ít nhất một cặp cho mỗi khóa nó có. Vế phải: bỏ Combine thì gửi mọi cặp. Có bốn tình huống có số. | Đủ |
| $(s,c)\oplus(s',c')$, $\phi$ (`s03-07`) | Cộng tổng với tổng, số lượng với số lượng; chia một lần ở cuối. | Đủ |
| $I=n+mN$ (`s04-06`) | Bản ghi cộng $m$ bản sao $v$. $H$ có Combine bằng tổng số hàng mỗi phần chạm tới. | Đủ |
| $I=n+m\cdot N/\beta$ (`s05-04`) | Mỗi tác vụ đọc đoạn $v$ dài $N/\beta$. Mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp. | Đủ |
| $H=\rho\lvert\mathcal I\rvert$, $q$ (`s06-05`) | $\rho$ là số cặp mỗi bản ghi, $q$ là số giá trị nhiều nhất một reducer nhận. Cấp 2: 2·8 = 16. | Đủ |
| $\rho=g$, $q$, $H=4N^4/q$ (`s07-03`) | Reducer nhận $N/g$ hàng $A$ và $N/g$ cột $B$, mỗi hàng, mỗi cột dài $N$, nên $g=2N^2/q$ và $H=\rho\cdot2N^2$. | Đủ |
| $\rho\ge2N^2/q$ (`s07-04`) | Mỗi reducer phủ tối đa $q_\omega^2/(4N^2)$ ô; phủ đủ $N^2$ ô; tổng giá trị nhận bằng $2N^2\rho$. | Đủ |
| $H_1+H_2$ (`s07-08`) | (1) mỗi phần tử có $g$ bản sao; (2) mỗi ô có $g$ tổng bộ phận; thế $g=N\sqrt{2/q}$. | Đủ (vế "$q$ gấp 4" phải tự suy) |
| Tỷ số (`s07-09`) | Lớn hơn 1 khi $q<8N^2/9$, tức bên trái giao điểm hai đường. | Đủ |

### 1.4 Chỗ còn mơ hồ hoặc nối lỏng (không chặn việc kể lại, nhưng nên sửa)

| # | Trang | Vấn đề |
|---|---|---|
| M1 | `s02-01` | **Lỗi lập luận trên mặt trang.** Bổ đề viết: "Mỗi số góp một lần thì mọi cách gộp cùng kết quả." Câu này không có giả thiết "$\oplus$ có (1), (2)". Dòng ngay dưới, trung bình gộp mỗi số đúng một lần mà vẫn cho $6\ne4{,}25$. Sinh viên đọc câu theo nghĩa đen sẽ thấy Bổ đề bị bác. |
| M2 | `s02-09`, `s02-10`, `s03-01` | Không trang nào nói "cộng tại máy" là việc của Combine. Câu lệch tải "pha Reduce không dưới $(c(w^\ast)-1)\tau$" đứng ngay sau một mô hình có cộng tại máy. Trong mô hình đó, reducer của $w^\ast$ chỉ nhận $P$ tổng, nên câu này chỉ đúng khi Map không cộng, mà mặt trang không nói ra. |
| M3 | `s03-00` | Câu dẫn "trung bình theo khóa cũng là tổng theo khóa" sai về nghĩa: trung bình là $\phi$ của một tổng cặp. Câu này còn dễ đẩy sinh viên chọn (A) ở câu hỏi `s03-06` theo kiểu "tổng thì Combine được". |
| M4 | `s07-08`, `s07-09` | Có $u$ (số phép nhân mỗi giá trị gửi đi được dùng cho) nhưng thiếu cầu nối "$N^3$ phép nhân × 2 giá trị, nên $H_1=2N^3/u$". Vế "$q$ gấp 4, gửi một nửa" đã xuống ghi chú diễn giả. Sinh viên thấy hai độ dốc −1 và −1/2 trên đồ thị nhưng không có nhãn nối độ dốc với $u$. |
| M5 | `s07-07` | Fragment 4 viết "$N=g$: $H_1$ bằng một công việc, ở $q=4$". Không rõ "$q=4$" là của thuật toán nào. |

---

## 2. Đề xuất vòng trước đã thực hiện đến đâu

### 2.1 Mười một chỗ "không rút ra được" (G1–G11)

| Mục | Trạng thái | Nhận xét |
|---|---|---|
| G1 "qua mạng" và $I$ | Tốt | Điều phối viên giữ "qua mạng" ở `s01-01`, `s01-05` theo câu trung tâm của ghi chú. Ba nhãn hình ở `s01-07` gỡ được mâu thuẫn mà không tốn chữ. Còn một chỗ nhỏ: «mọi cách: 400 TB» có thể làm sinh viên nghĩ $I$ không bao giờ đổi theo thiết kế, nhưng `s04-06` và `s05-04` sẽ chỉnh lại ý này. |
| G2 dữ kiện `s02-01` | Tốt, nhưng sinh lỗi mới M1 | Dãy 2, 4, 9 nằm trong công thức hiển thị; «bản sao: 26» đi kèm «mỗi số một lần»; `s02-04` và `s02-07` dùng Bổ đề. Trong lúc viết gọn Bổ đề để bù chữ, giả thiết về $\oplus$ bị rơi mất. |
| G3 Map cộng trước | Phần lớn | Hàng "Map không cộng: 15" và nhãn «Map cộng tại máy» biến mâu thuẫn thành phép so sánh. Còn thiếu chỗ nối sang Combine (M2). |
| G4 lệch tải | Tốt về nội dung | Đã nêu hậu quả lên pha Reduce. Thiếu điều kiện "Map không cộng" (M2). |
| G5 "0, 1 hay nhiều lần" | Tốt | `s03-02` và ô "Khởi tạo" ở `s03-04` đều đã sửa. |
| G6 trung bình là bài toán mới | Phần lớn | Đã coi trung bình là biến thể (câu dẫn `s03-00`), nhưng câu dẫn viết chưa chính xác (M3). |
| G7 đầu ra REDUCE-KHỐI | Tốt | Đã sửa luôn $b_{21}\to b_{23}$. |
| G8 cầu nối cận dưới | Tốt | Có $\sum_\omega q_\omega=2N^2\rho$ và trỏ tới 02.8; trang đo 47/50. |
| G9 trực giác $1/q$, $1/\sqrt q$ | Phần lớn | Dãy $u$ = 1, $q/(2N)$, $\sqrt{q/2}$ có trên ba trang. Thiếu $H_1=2N^3/u$ và vế "$q$ gấp 4" (M4). |
| G10 tổng bộ phận nhiều số hạng | Tốt | Hình `s07-05` vẽ $N=4$; fragment 4 của `s07-07` nói ra rằng ví dụ nhỏ không có lợi. Câu chữ còn cần sửa (M5). |
| G11 vai trò ở `s01-11` | Tốt | Zeitgeist, PageRank ($N\approx10^{12}$, nối thẳng sang 8 TB ở `s05-00`), MLlib; cột "Góp vào" tách tính chất khỏi giới hạn. Ô MLlib chưa nhắc việc chia chỉ số $j$, tức chỗ nối sang khối vuông (mục 5). |

### 2.2 Mười bốn chỗ lệch trình tự (L1–L14)

| Mục | Trạng thái |
|---|---|
| L1 `s01-11` | Tốt (xem G11). |
| L2 ý chứng minh Bổ đề | Tốt: dải «đổi chỗ kề», «đổi nhóm», «bản sao: 26» trên hình. |
| L3 bộ nhớ, trường hợp trung bình ở mạch 2 | Một phần: lệch tải đã nêu hậu quả; bộ nhớ reducer và trường hợp giao khóa ngẫu nhiên vẫn chỉ ở ghi chú diễn giả. |
| L4 | Phần lớn (xem G3). |
| L5 | Tốt. |
| L6 | Phần lớn (xem G6). |
| L7 mạch 3 không có bài tập cuối mạch | Đã ghi ngoại lệ ở mục 0.10, 11 và 12.7. Chấp nhận. |
| L8 cài đặt đứng trước chạy tay | Đã ghi ngoại lệ ở mục 11. Chấp nhận. |
| L9 $n$ phép nhân | Tốt. |
| L10 lời gọi ở `s05-02` | Phần lớn: dòng 4–6 đã thành lời gọi thật; "MAP-TÍCH đọc $v^{(\delta)}$" ở dòng 3 vẫn là tham số ngầm. |
| L11 hình nhân bản `s06-01` | Bị bác. Công thức `aligned` có ô tô thay được phần lớn ý của hình. Chấp nhận. |
| L12, L13 | Tốt. |
| L14 | Phần lớn (xem G9). |

### 2.3 Các đề xuất khác

| Đề xuất cũ | Trạng thái |
|---|---|
| Câu hỏi mạch 5 kiểm ý bộ nhớ | Tốt. |
| `s07-10` mở bằng "bước cuối của cận dưới" | Tốt. |
| Đóng vòng ví dụ kho web ở `s08-03` | Yếu: nhãn «kho web: 400 TB» chỉ lặp lại một con số, không trả lời "gửi bao nhiêu". |
| Cột "Khóa" ở `s08-03` | Bị bác, nhưng khóa đã lên hình ba ô («khóa: từ», «khóa: hàng», «khóa: nhóm ô»). Đạt ý. |
| Đổi "the" ở `s03-01` | Chưa làm; nguồn DG04 chỉ ở ghi chú diễn giả (mục 5). |
| Sửa tệp chung (ký hiệu $\phi$, ngoại lệ mạch 3, ngoại lệ cài đặt) | Tốt. Nhưng có chỗ cũ khác chưa đồng bộ (mục 3.4). |

---

## 3. Mạch truyện của cả bài

### 3.1 Thứ tự các mạch

Thứ tự 1 → (2, 3) → (4, 5) → (6, 7) → 8 hợp lý:
- **mức độ khó của khóa tăng dần:** khóa có sẵn (từ), rồi khóa phải chọn (hàng), rồi một đầu vào góp vào nhiều đầu ra (ô);
- **Combine đứng trước mạch 4,** vì thuật toán chính của mạch 4 dùng Combine;
- **hai bảng cầu nối:** `s04-01` đặt $c(w)$ cạnh $y_i$; `s01-11` báo trước $N\approx10^{12}$ cho mạch 5.

Không cần đổi thứ tự.

Một điểm về thời lượng: mạch 8 có 8 trang trong 8 phút, gồm cả bài tập cấp 12 năm fragment (`s08-04`) và hai bảng 60 chữ. Như vậy là chật. Có thể lấy 2 phút từ mạch 3 (10 trang, 20 phút) mà không đổi trang nào.

### 3.2 Câu hỏi và đầu ra của từng mạch

Bảy câu hỏi trên mặt trang đều tốt:
- câu mạch 2 nhắm đúng chỗ dễ lẫn giữa reducer và tác vụ Reduce;
- câu mạch 4 là câu tốt nhất bài;
- câu mạch 5 nay kiểm đúng ý bộ nhớ;
- câu mạch 7 được trả lời bằng đồ thị.

Câu mạch 3 có phương án (C) 4,25 dựa vào `s02-01`. Phương án này chỉ có nghĩa khi sửa M1, vì nếu không, sinh viên nhớ một "Bổ đề" sai.

### 3.3 Liên kết giữa các mạch

Trên mặt trang, mọi liên kết đều có số kế thừa: "số đếm 2", "4 cặp thay 5", "8 TB", "góp vào $N$ ô", "2 tỷ cặp". Hình ba ô ở `s08-03` gom lại số của ba mạch. Còn hai liên kết ngầm chưa nói ra:
- **2 → 3:** thời gian pha đã dùng phép cộng tại máy, tức Combine (M2). Nói ra thì mạch 3 có thêm lý do thứ hai để học (thời gian, không chỉ $H$).
- **6 → 7 → 8:** trực giác $u$ nằm rải ở ba trang và chưa được gom vào một hình (M4). `s07-09` là chỗ tự nhiên để gom.

### 3.4 Tệp chung chưa đồng bộ với các mạch (cần sửa, không tốn trang)

| Chỗ trong `storyboard-chung.md` | Đang ghi | Mặt trang hiện tại |
|---|---|---|
| Mục 1, bảng mạch, mạch 5 | "$\beta=2$: $I$" | "mỗi tác vụ giữ mấy số của $v$?" (`s05-03`, mục 8 đã sửa) |
| Mục 1, bảng mạch, mạch 8 | "ba câu tự kiểm tra (`s08-05`) / ghi chú diễn giả" | câu hỏi của mạch là bài tập cấp 12 (`s08-04`), theo mục 8 và vòng 2 #64 |
| Liên kết 5 → 6 | "mỗi phần tử góp vào cả một hàng ô" | **lỗi nội dung đã sửa trên `s06-00`** (vòng 2 #42); tệp chung vẫn giữ câu sai |
| Liên kết 7 → 8 | "$2\cdot10^8$ và $3\cdot10^7$ ở $q=2\cdot10^4$" | mạch 8 không dùng hai số này; `s08-03` dùng «cùng $q$ = 8: 128, 96» của bảng `s07-09` |
| Liên kết 2 → 3; mạch 3 cột "Đầu vào" | "máy 1 gửi (mèo, 1)" | "Tác vụ Map 1" (vòng 2 #20) |
| Mục 4.2, hàng $T_P$ | chú giải "(1) pha Map; (2) pha Reduce" | "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng" |
| Mục 4.2, hàng $(s,c)$ | thay số $(6,2)\oplus(9,1)$ | `s03-07` thay số $(2,1)\oplus(4,1)=(6,2)$ |
| Mục 4.2, hàng $I=n+mN/\beta$ | Trực quan "dải hẹp đọc ít $v$; phần một cột không gộp" | "Mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp" |
| Mục 4.2, hàng $H=\rho\lvert\mathcal I\rvert$ | Trực quan "$H$ gấp $N$ lần $I$" | "Mỗi giá trị gửi đi dùng cho 1 phép nhân" |
| Mục 5, hình `y-tuong-mapreduce` | có ba cột Map, nhóm theo khóa, Reduce, «người viết», «hệ thống» | `storyboard-cac-mach.md` (`s02-02`) không mô tả ba cột này; cần đồng bộ để người vẽ đặt bốn nhãn của dải «một máy» thẳng trên ba cột |

---

## 4. Kiểm trình tự NT-DSFA-14 (bản hiện tại)

**Phần đạt:**
- **Mạch 1 và ứng dụng:** bài toán, ví dụ và ứng dụng của ba bài toán có ở mạch 1. Ứng dụng chỉ nêu một lần (`s01-11`); không trang nào khác nêu lại ứng dụng.
- **Tính chất có chứng minh:** Bổ đề ở `s02-01` có dải chứng minh trên hình; cận dưới ở `s07-04` có ý chứng minh ba bước.
- **Chạy tay:** mọi listing có chạy tay ngay sau, tám trang ▶. Số và hình hiện theo lượt bấm, bốn trong số đó dùng hình xếp lớp.
- **Hàm con có tên và được gọi lại:** CÔNG-VIỆC-MAPREDUCE (năm lần), CHẠY-MAP-CÓ-COMBINE, REDUCE-TÍCH-VÔ-HƯỚNG, REDUCE-CỘNG.
- **Cài đặt:** không có đoạn mã trên trang chiếu (`s02-06` nêu hậu quả, không nêu mã).
- **Đánh giá của thuật toán chính:**
  - mạch 4 đủ bất biến, $I$, $H$ tốt nhất và xấu nhất, bộ nhớ, số phép nhân;
  - mạch 6 đủ bất biến, thời gian và $q$.
- **Vòng đầy đủ và vòng rút gọn:** thuật toán chính đi đủ vòng (mạch 2, 4, 6); cải tiến đi vòng rút gọn (mạch 3, 5, 7).

**Các chỗ còn lệch:**

| # | Mạch, bước | Trang | Lệch | Đề xuất (không thêm trang) |
|---|---|---|---|---|
| T1 | 2, bước 8 (bộ nhớ) | `s02-08`…`s02-10` | Bộ nhớ của reducer ($c(w)$ giá trị) chỉ ở ghi chú diễn giả. | Thêm nhãn hình «giữ $c(w)$ số» cạnh «chó: [1, 1]» ở lớp 3 của `s02-05`. Không tốn chữ. |
| T2 | 2, bước 8 (trung bình) | `s02-10` | Trường hợp trung bình (giao khóa ngẫu nhiên, Nhận xét 02.18) chỉ ở ghi chú diễn giả. | Chấp nhận; ghi vào mục 11 như một ngoại lệ có lý do (trang 40/40). |
| T3 | 2, bước 8 | `s02-10` | Trường hợp xấu nhất (lệch tải) thiếu điều kiện "Map không cộng" (M2). | Mục 5, đề xuất 2. |
| T4 | 3, thứ tự trong vòng trung bình | `s03-08` | Chi phí ($H=n$, $H\le m$, $n-1$ phép $\oplus$) đứng trên listing, trước chạy tay `s03-09`. | Chấp nhận (`s03-09` đã 30/40, chuyển xuống sẽ vượt 40); ghi vào mục 11. |
| T5 | 5, bước 6 | `s05-02` | "MAP-TÍCH đọc $v^{(\delta)}$" là tham số ngầm trong lời gọi. | Dòng 3: `Zₚ ← CHẠY-MAP-CÓ-COMBINE(Xₚ, MAP-TÍCH, REDUCE-CỘNG)`, thêm chú thích `▷ MAP-TÍCH đọc v⁽ᵟ⁾ thay v`. Chữ trong `pre` không tính. |
| T6 | 7, bước 6 (gọi lại hàm con) | `s07-06` | REDUCE-TỔNG-BỘ-PHẬN viết "như REDUCE-KHỐI(…)", tức là mô tả chứ chưa gọi. | `1 REDUCE-KHỐI((î, k̂), L)` cộng chú thích `▷ L chỉ có j với γ(j) = ĵ: mỗi ô phát x_iĵk`. Cột phải vẫn ≤ 14 dòng. |
| T7 | 7, đánh giá cải tiến 2 | `s07-08`, `s07-09` | Độ phức tạp đã có trực giác $u$, nhưng chưa nối $u$ với $H$ (M4). | Mục 5, đề xuất 4. |
| T8 | 6, bước 4–5 | `s06-01` | Tính chất và ý tưởng gộp chung một trang chữ. | Chấp nhận (quyết định của điều phối viên; công thức có ô tô đủ ý). |

---

## 5. Đề xuất trình bày (theo thứ tự ưu tiên)

1. **Sửa câu Bổ đề ở `s02-01` (M1, phải sửa).**
   - Câu mới: "**Bổ đề.** $\oplus$ có (1), (2), mỗi số góp một lần: mọi cách gộp cùng kết quả."
   - Câu mới dài hơn khoảng 3 chữ. Phần bù: chuyển định nghĩa $\mathrm{tb}(x,x')=(x+x')/2$ vào công thức hiển thị của phản ví dụ, và rút dòng dẫn còn "Trung bình không kết hợp:" (bớt khoảng 4 chữ). Trang về khoảng 29/30.
   - Sau khi sửa, phản ví dụ trở thành bằng chứng cho giả thiết (1), không còn trông như bác bỏ Bổ đề.

2. **Nối thời gian pha với Combine (M2).**
   - Hình `thoi-gian-pha` (`s02-09`): thêm nhãn «Combine làm việc này» (5 âm tiết) dưới «Map cộng tại máy». Không tốn chữ. Từ "Combine" sẽ được định nghĩa ở trang `s03-01`, nên nhãn này là lời báo trước.
   - `s02-10`: đổi câu lệch tải thành "**Nhận xét.** Lệch tải (skew): Map không cộng thì pha Reduce $\ge(c(w^\ast)-1)\tau$." Câu mới ít hơn câu cũ một chữ. Vế "dù thêm máy" do hàng "Map không cộng: 15 mọi $P$" ngay trên nói thay.

3. **Câu dẫn `s03-00` (M3).** Viết lại: "Combine gộp trước ở tác vụ Map: 4 cặp thay 5; trung bình theo khóa cũng gom theo khóa như đếm từ." Câu này giữ được ý "biến thể của đếm từ" (G6), không sai nghĩa, không lộ đáp án `s03-06`. Câu dẫn không tính vào số đếm.

4. **Gom trực giác $u$ vào đồ thị `s07-09` (M4).** Chỉ thêm nhãn SVG, không tốn chữ:
   - nhãn trục tung «$H_1=2N^3/u$»;
   - cạnh đường «một công việc»: «$u=q/2N$» và «$q$ ×2: $H$ ÷2»;
   - cạnh đường «hai công việc»: «$u=\sqrt{q/2}$» và «$q$ ×4: $H$ ÷2»;
   - cạnh chấm «$g=N$»: «$u=1$».

   Sinh viên đọc được độ dốc −1 và −1/2 thành câu chữ. Một hình giải thích được cả ba thuật toán, kể cả vế "$q$ gấp 4" đã phải xuống ghi chú diễn giả ở `s07-08`.

5. **Câu chữ fragment 4 của `s07-07` (M5).** Viết lại: "$H_1=16$ như một công việc, nhưng $q=2$ thay $4$; $H_2=8$." Số chữ gần như không đổi (27/40).

6. **Đóng vòng ví dụ kho web ở `s08-03`.** Trên hình ba ô, ô 1: đổi «kho web: 400 TB» thành «kho web: $H\le$ số từ». Nhãn mới trả lời được câu "gửi bao nhiêu" cho ví dụ mở bài. Không tốn chữ.

7. **Ô MLlib ở `s01-11`.** Đổi "MLlib: khối tới ô cần" thành "MLlib: khối, chia cả $j$". Ô vẫn ≤ 6 chữ và số đếm không tăng. Ô mới báo trước khối vuông ở mạch 7, đúng như ghi chú mô tả `numMidDimSplits`.

8. **Hình `combine-y-tuong` ở `s03-01`.** Thêm nhãn «từ phổ biến» cạnh bốn thẻ (the, 1). Sinh viên sẽ hiểu vì sao hình dùng chữ tiếng Anh và vì sao một khóa có nhiều cặp (ý Zipf của ghi chú §2.4).

9. **Tùy chọn, `s02-08`.** Muốn số 3 trong "$5-3$" có nghĩa thì đổi thành "Reduce cộng $5-3=2$ lần: trừ một mỗi khóa." Câu dài thêm 4 chữ. Phần bù: bỏ dòng "Tác vụ Map 1 gửi (mèo, 1) hai lần.", vì dòng mở `s03-01` đã mang đúng câu này làm số kế thừa (NT13).

10. **Đồng bộ tệp chung** theo bảng ở mục 3.4, rồi ghi T2 và T4 vào mục 11.

---

## 6. Ngân sách trang (trần 72, NT-DSFA-16)

Không thêm, không bỏ trang nào. Tổng vẫn là 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72**. Phần lớn đề xuất là nhãn hình (không tính số đếm), chữ trong `pre`, câu dẫn, hoặc sửa tệp chung. Các trang có đổi chữ cần đo lại bằng `chk-sb-dem.py`:

| Trang | Thay đổi | Ước số đếm |
|---|---|---|
| `s02-01` | đề xuất 1 | 30 → khoảng 29/30 |
| `s02-10` | đề xuất 2 | 40 → 39/40 |
| `s07-07` | đề xuất 5 | ≈ 27/40 |
| `s02-08` | đề xuất 9, nếu làm | ≈ 37/40 sau phần bù |

---

## 7. Chấm điểm

- **Ý đồ và Hiểu trực quan thuật toán:** mục Kể lại như sinh viên làm được đủ, chỉ từ mặt trang và hình. Năm chỗ ở mục 1.4 là chỗ mơ hồ hay nối lỏng, không chặn việc kể lại. Hai tiêu chí này đạt 9.
- **Liên kết ví dụ–toán:** ý 3 làm đủ; mọi công thức có thành phần được gọi tên và có dòng thay số.
- **Mạch dẫn dắt:** còn 8,5, vì tệp chung lệch với mặt trang ở câu hỏi của mạch 5 và mạch 8, và ở liên kết 5 → 6 (còn giữ lỗi nội dung), và vì liên kết thời gian → Combine chưa nói ra.
- **Trực quan hóa:** còn 8,5, vì đồ thị `s07-09` chưa mang trực giác $u$, và vì nhãn kho web ở `s08-03` không trả lời câu hỏi nào.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 9 |
| Hiểu trực quan thuật toán | 9 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 9 |
