# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Đếm từ bằng MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `d7c7cd0` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Đếm từ bằng MapReduce", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét lần 3: storyboard mạch 2 "Đếm từ bằng MapReduce" (`lec02-s02-00` … `lec02-s02-11`)

Báo cáo ghi trang bằng mã ngắn `s02-kk`, tức `lec02-s02-kk`.

**Tóm tắt.** Bản sửa đã làm gần hết 5 nhóm ưu tiên của lần trước, và phần lớn làm tốt:
- Mâu thuẫn "Map không cộng" ở `s02-04` với "pha Map ra 3, 7, 14" ở `s02-09` đã có nhãn và hàng bảng để gỡ.
- Bổ đề đã được dùng lại ở `s02-04` và `s02-07`.
- Chú giải "$-1$" của $T_P$ đã có. Hình `s02-09` cho đọc được $T_1$ và $T_3$.
- $L_\kappa$ đã có nhãn trong hình.

Thuật toán chính giờ kể lại được trọn vẹn. Còn bốn chỗ hỏng. Hai chỗ đầu mới sinh ra trong lần sửa này:
1. **Câu Bổ đề ở `s02-01` mâu thuẫn với phản ví dụ ngay dưới nó.** Câu chỉ còn giả thiết "mỗi số góp một lần" mà không nhắc (1), (2). Phép trung bình $\mathrm{tb}$ cũng cho mỗi số góp một lần, nhưng hai cách gộp ra hai kết quả khác nhau.
2. **$w^\ast$ ở `s02-10` mất lời giải thích.** Bản trước có "từ nhiều nhất". Bản này bỏ cụm đó.
3. **"$5-3$" ở `s02-08` không rõ số 3 lấy từ đâu.** "Combine" ở `s02-11` được dùng trước khi được định nghĩa.
4. **Đánh giá thời gian `s02-09`–`s02-10` vẫn xoay quanh mô hình Map cộng trước.** Thuật toán chính chỉ có một hàng bảng. Mâu thuẫn được vá bằng nhãn, chưa được gỡ ở cách dựng trang.

---

## 1. Kể lại như sinh viên

*Tôi là sinh viên lần đầu học phần này. Tôi chỉ đọc mục "Mặt trang" của 12 trang và phần hình dự kiến (cả bảng kế hoạch hình ở mục 5 của storyboard chung).*

### 1.1 Ý đồ của mạch

Không máy nào tự có số đếm 2 của "chó", vì mỗi máy chỉ thấy văn bản của mình. Mỗi từ là một tổng riêng, nên phải gom các số hạng của từ đó về một chỗ rồi cộng (`s02-00`).

Mạch đi theo thứ tự sau:
- tính chất cho phép gộp theo thứ tự và cách nhóm bất kỳ (`s02-01`);
- ý tưởng ba pha Map, nhóm theo khóa, Reduce với hàm phân phối $h$ (`s02-02`);
- mã giả (`s02-03`, `s02-04`) và chạy tay trên hai văn bản (`s02-05`);
- cài đặt (`s02-06`);
- đánh giá: đúng không (`s02-07`), tốn bao nhiêu mạng (`s02-08`), nhanh bao nhiêu và khi nào chậm (`s02-09`, `s02-10`);
- một bài tập (`s02-11`).

Lý do không gom cả kho về một máy chỉ có ở mạch 1. Chấp nhận được, vì bước 1–3 thuộc mạch 1. Vai trò của Bổ đề giờ đã rút ra được: Reduce cộng $L_w$ theo thứ tự bất kỳ "nhờ Bổ đề" (`s02-04`, hàng 4 của `s02-07`).

### 1.2 Các phương pháp và thuật toán

**(a) Gộp tổng bộ phận, Bổ đề (`s02-01`)**
- *Ý tưởng:* với phép gộp kết hợp (1) và giao hoán (2), có thể chia số cho nhiều máy, mỗi máy gộp phần của mình, rồi gộp các kết quả theo thứ tự nào cũng được.
- *Theo hình:*
  - ba máy giữ (2, 1), (4, 3), (9, 5) và ra 3, 7, 14; hai thứ tự gộp đều ra 24;
  - dải dưới: đổi chỗ 3, 7 thành 7, 3 không đổi kết quả; $(3+7)+14$ bằng $3+(7+14)$;
  - nếu một số có bản sao thì tổng thành 26, nên mỗi số chỉ được góp một lần.
- *Vì sao đúng:* hai ô «đổi chỗ kề» và «đổi nhóm» là hai bước chứng minh.
  - **Vì sao một lần đổi chỗ kề dẫn tới "mọi thứ tự": chỉ rút ra được một nửa (`s02-01`).** Hình cho một lần đổi chỗ, không cho thấy mọi thứ tự là một chuỗi các lần đổi chỗ kề.
- **Câu Bổ đề, đọc đúng như chữ, sai (`s02-01`).** Câu ghi "Mỗi số góp một lần thì mọi cách gộp cùng kết quả". Ngay dưới đó, $\mathrm{tb}(\mathrm{tb}(2,4),9)=6\ne4{,}25$: mỗi số vẫn góp một lần mà hai cách gộp ra hai số khác nhau. Tôi phải tự đoán rằng câu Bổ đề ngầm giả thiết (1), (2) ở dòng trên.
- **Vì sao cần giao hoán: không rút ra được từ trang chiếu (`s02-01`).** Phản ví dụ chỉ cho thấy thiếu tính kết hợp thì hỏng.

**(b) CÔNG-VIỆC-MAPREDUCE với MAP-ĐẾM-TỪ, REDUCE-CỘNG (`s02-02` … `s02-05`)**
- *Ý tưởng:* Map biến mỗi lần xuất hiện của một từ thành cặp (từ, 1). Hệ thống dùng $h$ gửi mọi cặp cùng từ về một tác vụ. Ở đó, mỗi từ có một danh sách $L_\kappa$, và Reduce cộng danh sách ấy.
- *Các bước, theo lần chạy tay `s02-05`:*
  1. *Chia đầu vào:* "mèo chó mèo" ở máy 1, "chó chim" ở máy 2.
  2. *Chạy Map:* phát 5 cặp.
  3. *Phân phối và nhóm:* $h$ gửi mèo, chim tới tác vụ 0, chó tới tác vụ 1. Hai cặp chó từ hai máy gặp nhau thành [1, 1].
  4. *Chạy Reduce:* ra mèo 2, chim 1, chó 2.

  REDUCE chạy 3 lần, mỗi khóa một lần. Không phải 2 lần (số tác vụ), cũng không phải 5 lần (số cặp).
- *Vì sao giải được vấn đề:* "cùng khóa, cùng đích", nên có một chỗ thấy đủ các số hạng của "chó". Thứ tự các số 1 trong $L_w$ không quan trọng, nhờ Bổ đề.
- *Khác (a) ở đâu:* "Map không cộng trước" (`s02-04`). Mọi phép cộng dồn về Reduce.
- *Phần người viết và phần hệ thống:* rút ra được từ hình `s02-02` và dòng dưới listing `s02-03`. Lời gọi cụ thể cho đếm từ có ở dòng "Diễn giải" của `s02-04`.
- **Còn vướng:**
  - "máy 1" ở `s02-05` và "tác vụ Map 1" ở `s02-08` có phải một thứ không? Trang không nói, mà `s02-09`–`s02-10` lại đếm theo máy $P$.
  - Nhãn «khớp bài toán 1» ở lớp 4: "bài toán 1" là gì? Tôi phải lật lại mạch 1 mới hiểu.

**(c) Hàm phân phối $h$ (`s02-02`, `s02-06`)**
- $h$ là một hàm, nên cùng khóa luôn về cùng tác vụ. Mặc định $h$ băm khóa bằng CRC-32 rồi lấy dư $r$, nên chạy lại cho cùng kết quả. Một tác vụ có thể chạy nhiều reducer: hình có hai hộp ở tác vụ 0.
- **Vì sao $h$ phải là tham số: không rút ra được từ trang chiếu (`s02-06`).** Cụm "chạy lại cùng kết quả" giải thích CRC-32, không giải thích vì sao $h$ là tham số. Thiếu nhỏ.

**(d) Tính đúng (`s02-07`)**
- Kể lại được cả bốn hàng:
  1. mỗi phần tử của đầu vào nằm ở một đoạn, nên mỗi vị trí cho một cặp;
  2. $h$ là hàm, nên $L_w$ có đủ $c(w)$ số 1;
  3. mỗi khóa nằm ở một nhóm, nên REDUCE được gọi một lần cho mỗi khóa;
  4. cộng theo thứ tự nào cũng ra $c(w)$, nhờ Bổ đề.

  Kết luận: mỗi từ có đúng một cặp $(w,c(w))$.
- Vướng nhỏ ở hàng 1. Cột "Dùng" ghi "mỗi vị trí một đoạn", tức vị trí trong $X$, là một văn bản. Cột "Bất biến" ghi "mỗi vị trí một cặp", tức vị trí của một từ trong văn bản. Cùng chữ "vị trí", hai nghĩa khác nhau. Tôi đọc lẫn ở lần đầu.

**(e) Chi phí truyền thông (`s02-08`)**
- $I$ là số từ đọc vào, $H$ là số cặp gửi đi. Cả hai bằng tổng số từ, vì mỗi từ một cặp qua mạng. Ví dụ: $5+5=10$.
- **"Reduce cộng $5-3=2$ lần": số 3 là gì, không rút ra được từ trang chiếu (`s02-08`).**
- **Bộ nhớ của thuật toán: không có trên trang nào.**

**(f) Thời gian pha, cộng $n$ số trên $P$ máy, lệch tải (`s02-09`, `s02-10`)**
- *Ý tưởng:* một pha xong khi máy chậm nhất xong. Thêm máy thì pha Map ngắn lại, pha Reduce dài ra, và hai pha bằng nhau tại $P=\sqrt n$.
- *Từ hình:*
  - ba máy cộng trước, mất $1\tau$; một máy cộng ba tổng, mất $2\tau$; vậy $T_3=3\tau$;
  - một máy cộng 6 số cần 5 phép, $T_1=5\tau$;
  - "cộng $k$ số cần $k-1$ phép" suy được từ nhãn «6 số, 5 lần cộng».
- *Liên hệ với đếm từ:* nhãn «Map cộng tại máy» báo đây là mô hình khác. Hàng "Map không cộng" (15 ở mọi $P$) cho thấy không cộng trước thì không nhanh lên được.
  - **Hàng này giả thiết cả 16 số thuộc một khóa: chỉ suy được gián tiếp từ tên trang (`s02-10`).**
- **$w^\ast$ trong "pha Reduce không dưới $(c(w^\ast)-1)\tau$": không rút ra được từ trang chiếu (`s02-10`).** Ký hiệu chưa xuất hiện ở đâu trước đó.

**(g) Bài tập gộp nhóm (`s02-11`)**
- Mỗi bản ghi được đọc một lần và phát một cặp, nên $C=2n$.
- **"không Combine": Combine là gì, không rút ra được từ trang chiếu (`s02-11`).** Thuật ngữ này xuất hiện lần đầu ở `s03-01`.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| (1) $(x\oplus y)\oplus z=x\oplus(y\oplus z)$; (2) $x\oplus y=y\oplus x$ (`s02-01`) | (1): đổi cách nhóm không đổi kết quả. (2): đổi chỗ hai phần tử không đổi kết quả. | Câu Bổ đề không nhắc (1), (2). Vai trò của (2) không có phản ví dụ. |
| $\mathrm{tb}(\mathrm{tb}(2,4),9)=6\ne4{,}25$ (`s02-01`) | Trung bình hai số: nhóm khác nhau cho kết quả khác nhau, nên không kết hợp. | Không thiếu. |
| $\tA I=\tB H=\sum_i\ell_i$; $C=\tA I+\tB H=10$ (`s02-08`) | $\ell_i$: số từ của văn bản $i$. $I$: từ đọc vào. $H$: cặp gửi đi, mỗi từ một cặp. $C$: tổng hai đại lượng. | Không thiếu. |
| $5-3=2$ (`s02-08`) | Số phép cộng ở Reduce. | **Số 3 (số từ khác nhau) và lý do trừ: không rút ra được (`s02-08`).** |
| $S_P=T_1/T_P$ (`s02-09`) | Số lần nhanh hơn một máy: $5/3$ với sáu số. | Không thiếu. |
| $T_P=(n/P-1+P-1)\tau$ (`s02-10`) | (1) mỗi máy cộng $n/P$ số mất $n/P-1$ phép; (2) một máy cộng $P$ tổng mất $P-1$ phép. Bảng $n=16$: hai pha đổi chỗ cho nhau, $T_P$ nhỏ nhất ở $P=4$. | Đủ. |
| $(c(w^\ast)-1)\tau$ (`s02-10`) | Cận dưới của pha Reduce, dù thêm máy. | **$w^\ast$ là gì: không rút ra được (`s02-10`).** |
| $I=n$, $H=n$, $C=2n$ (`s02-11`) | Mỗi bản ghi được đọc một lần và phát một cặp. | Không thiếu. |

**Các trang cần sửa trước:**
- `s02-01`: câu Bổ đề phải mang giả thiết (1), (2);
- `s02-10`: định nghĩa $w^\ast$; ghi rõ hàng "Map không cộng" là một khóa;
- `s02-08`: giải thích "$5-3$"; thêm bộ nhớ;
- `s02-11`: bỏ "Combine";
- `s02-05`, `s02-08`: dùng thống nhất "tác vụ Map" thay cho "máy".

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất lần trước | Trang | Đã làm? | Mức độ |
|---|---|---|---|
| Gỡ mâu thuẫn "Map không cộng" với "pha Map ra 3, 7, 14" | `s02-04`, `s02-09`, `s02-10` | Có: nhãn «Map cộng tại máy», hàng "Map không cộng"; bỏ "(mạch 3 sẽ cộng)" vì VP8 | Khá. Sinh viên được báo rằng hai trang dùng hai mô hình khác nhau. Nhưng thời gian của thuật toán chính vẫn chỉ là một hàng phụ (mục 4, `s02-09`). |
| Nối Bổ đề vào REDUCE-CỘNG | `s02-04` | Có ("nhờ Bổ đề") | Tốt. |
| Trường hợp biên "$L$ khác rỗng", "từ vắng không có nhóm" | `s02-04` | Có, dưới dạng chú thích ▷ trong listing | Tốt hơn đề xuất: chú thích nằm cạnh đúng thủ tục nó nói tới và không tốn số đếm. |
| Hàng 4 *cộng $L_w$* dùng Bổ đề; hàng 2 "$L_w$ đủ $c(w)$ số 1" | `s02-07` | Có, đúng nguyên văn | Tốt. Chuỗi lập luận đã khép. Hàng 1 dùng "mỗi vị trí một cặp", không dùng "mỗi từ đúng một cặp" như đề xuất, nên chữ "vị trí" mang hai nghĩa. |
| Dải chứng minh trong hình; nhãn «mỗi số một lần» | `s02-01` | Có | Khá. Dải cho thấy từng tính chất, chưa cho thấy chuỗi "nhiều lần đổi chỗ kề ra mọi thứ tự". |
| Phản ví dụ ghi dãy 2, 4, 9; bỏ "đúng 5" | `s02-01` | Có, đưa vào công thức hiển thị | Tốt hơn đề xuất. |
| Câu Bổ đề có "Khi đó" để nối với hai đẳng thức | `s02-01` | **Không.** Thay bằng "Mỗi số góp một lần thì…" | **Thụt lùi:** câu mất giả thiết (1), (2), nên mâu thuẫn với phản ví dụ $\mathrm{tb}$ ngay dưới. |
| Nhãn «$L_\kappa$: [1, 1]»; bốn nhãn rời; hai hộp reducer ở tác vụ 0 | `s02-02` | Có cả ba | Tốt. Mục "Mặt trang" của `s02-02` chỉ tả phần thay đổi. Các nhãn «người viết», «hệ thống», «cùng khóa, cùng đích» và ba cột chỉ còn ở bảng hình của phần chung (ghi chú về cách viết storyboard). |
| Nhắc nghĩa $m$, $r$ ở dòng Đầu vào | `s02-03` | Có | Khá. Dòng ghi "cặp $X$" thay cho "dãy cặp $X$", và "Đầu ra: $Y$" không nói $Y$ là gì. |
| Nhãn «khớp mạch 1» ở lớp 4 | `s02-05` | Có, đổi thành «khớp bài toán 1» | Nửa vời. "Bài toán 1" không phải tên nào sinh viên đã gặp trên mặt trang. |
| Cài đặt: "mèo đếm 1"; CRC-32 là băm lấy dư $r$ | `s02-06` | Có. Vế "để chạy lại vết của ví dụ" chuyển xuống ghi chú diễn giả | Khá. Còn thiếu lý do $h$ là tham số, nhưng thiếu nhỏ. |
| Dòng `aligned` có $C=I+H$; "Reduce cộng $5-3=2$ lần" | `s02-08` | Có | Khá. Số 3 không được giải thích. |
| Hình `s02-09` có $T_1$, $T_3$, thanh một máy; định nghĩa $S_P$ ở đây; sửa bảng thuật ngữ | `s02-09`, phần chung mục 3 | Có cả ba | Tốt. Nhãn «6 số, 5 lần cộng» còn giải thích luôn chữ "$-1$" của `s02-10`. |
| Chú giải "(1) mỗi máy cộng $n/P$ số; (2) một máy cộng $P$ tổng" | `s02-10` | Có | Tốt. Đây là lỗ hổng chính của lần trước, nay đã kín. |
| Hàng "Map không cộng"; câu lệch tải nêu hậu quả lên pha Reduce | `s02-10` | Có | Khá. **Câu mới bỏ cụm "từ nhiều nhất", nên $w^\ast$ không còn được định nghĩa.** |
| Tô viền cột $P=4$ kèm nhãn | `s02-10` | Không thấy | Thiếu nhỏ. |
| Bộ nhớ, trường hợp trung bình ở ghi chú diễn giả | `s02-10` | Có (mục Quyết định) | Đã làm, nhưng mặt trang vẫn không có bộ nhớ (mục 3). |
| `s02-11` giữ nguyên | `s02-11` | Có | Còn lỗi "Combine" chưa định nghĩa, lần trước bỏ sót. |
| Không thêm, bớt trang | cả mạch | Có, 12 trang | Đúng trần 72. |

Hai chỗ phần chung chưa cập nhật theo bản này:
- Bảng 4.2 vẫn ghi chú giải $T_P$ là "(1) pha Map; (2) pha Reduce".
- Bảng 4.1 ghi `s02-04` có 7 / 8 dòng, trong khi trang ghi 7 / 10.

---

## 3. Đối chiếu với trình tự NT-DSFA-14

| Bước | Trang | Hiện trạng | Lệch |
|---|---|---|---|
| 1–3. Bài toán, ví dụ, ứng dụng | mạch 1 | Dòng dẫn `s02-00` mang số kế thừa. Ứng dụng không lặp lại. | Không lệch. |
| 4. Tính chất, có chứng minh | `s02-01` | Có công thức (1), (2), Bổ đề, phản ví dụ, dải chứng minh trong hình. | **Lệch nhẹ.** (i) Câu Bổ đề thiếu giả thiết (1), (2). (ii) Dải chứng minh thiếu khâu "mọi hoán vị là chuỗi các lần đổi chỗ kề". (iii) Không có phản ví dụ cho tính giao hoán, trong khi Reduce dùng chính tính chất "thứ tự tùy ý". |
| 5. Ý tưởng | `s02-02` | Hình luồng, $L_\kappa$, $h$, nhiều reducer trong một tác vụ. | Không lệch. |
| 6. Mã giả, hàm con có tên, gọi lại | `s02-03`, `s02-04` | Đủ sáu thủ tục; dòng "Diễn giải" chứa lời gọi; trường hợp biên là chú thích ▷. | Không lệch. |
| 6. Chạy tay ngay sau mã giả, hiện theo lượt bấm | `s02-05` | Bốn lớp, mỗi lớp kèm dòng listing; lời giải ở fragment 5. | Không lệch. Thời điểm hỏi nên sớm hơn (mục 4). |
| 7. Cài đặt, không mã | `s02-06` | Ba điểm, mỗi điểm nêu hậu quả. | Không lệch. |
| 8. Bất biến và cách giữ | `s02-07` | Bảng bốn hàng, có Bổ đề. | Không lệch. Tên cột "Bất biến" thật ra là "điều đúng sau bước"; chấp nhận được. |
| 8. Thời gian, bộ nhớ | `s02-08` … `s02-10` | Có chi phí truyền thông, số phép cộng ở Reduce, thời gian pha. | **Lệch.** (i) Bộ nhớ không có trên mặt trang nào. (ii) Thời gian pha được dựng cho mô hình Map cộng trước, tức ý của cải tiến ở mạch 3; thuật toán chính chỉ có một hàng ở `s02-10`. Cải tiến bị đánh giá trước khi được giới thiệu. |
| 8. Tốt nhất, xấu nhất, trung bình | `s02-10` | Xấu nhất: lệch tải. Trung bình: ghi chú diễn giả. | **Lệch nhẹ.** Không trang nào gọi tên "tốt nhất" hay "xấu nhất". Hàng "Map không cộng" chính là trường hợp xấu nhất (một khóa) nhưng không được gọi như vậy. |
| 9. Cải tiến | mạch 3 | Móc nối "Tác vụ Map 1 gửi (mèo, 1) hai lần" ở `s02-08`. | Không lệch. |
| 10. Bài tập cuối mạch | `s02-11` | Bài tập 02.1, có lời giải. | **Lệch nhỏ:** đề bài dùng "Combine", thuật ngữ của bước cải tiến (mạch 3). |

---

## 4. Góp ý theo trang

### `s02-01`: cho câu Bổ đề đủ giả thiết, cho dải chứng minh thành một chuỗi
- **Câu Bổ đề:** "**Bổ đề.** Với (1), (2), mỗi số một lần: mọi cách gộp cùng kết quả." Câu này thêm "Với (1), (2)" và rút "góp" để khớp nhãn hình «mỗi số một lần». Tăng khoảng 1 âm tiết.
- **Phản ví dụ:** đưa định nghĩa $\mathrm{tb}(x,x')=(x+x')/2$ vào công thức hiển thị (`aligned`, dòng 1), dòng 2 giữ nguyên phép so sánh. Chữ còn lại: "Phép trung bình không kết hợp:". Giảm khoảng 3. **Số đếm ≈ 28**, dưới trần 30.
- **Hình `cong-sau-so-slide.svg`, dải dưới:**
  - ô «đổi chỗ kề» thành một chuỗi ba bước $3,7,14 = 7,3,14 = 7,14,3$, mỗi dấu "=" là một lần đổi chỗ kề, nhãn cuối «mọi thứ tự»;
  - ô «đổi nhóm» giữ nguyên;
  - thêm nhãn nhỏ «Reduce dùng» dưới chuỗi đổi chỗ, để sinh viên thấy trước chỗ Bổ đề được dùng ở `s02-04` và `s02-07`;
  - tùy chọn: ô thứ tư «lấy số đầu: 2 hay 4», cho thấy thiếu giao hoán cũng hỏng (phản ví dụ của ghi chú §2.1). Nếu hình quá chật, để ý này ở ghi chú diễn giả.

  Nhãn ≤ 5 âm tiết, không tính số đếm.

### `s02-02`: tả đủ hình trong mục "Mặt trang"
- Mục "Mặt trang" nên tả cả hình, không chỉ phần thay đổi:
  - ba cột Map, nhóm theo khóa, Reduce;
  - «người viết» trên hai cột Map, Reduce; «hệ thống» trên cột giữa;
  - «cùng khóa, cùng đích» cạnh $h$.
- Bốn nhãn rời của dải trên phải **đứng thẳng trên cột tương ứng**, nối bằng nét đứt: «tách từ» trên Map, «sắp xếp» trên nhóm theo khóa, «đếm» trên Reduce. Nhờ vậy sinh viên tự đọc được phép ánh xạ từ một máy sang nhiều máy.

### `s02-03`: hai chữ còn thiếu
- "**Đầu vào:** dãy cặp $X$; $m$ tác vụ Map, $r$ tác vụ Reduce; $h$." và "**Đầu ra:** dãy cặp $Y$." Tăng khoảng 3, **≈ 33**, dưới trần 40.

### `s02-04`: nối ký hiệu $L_\kappa$ với $L_w$
- "Map không cộng trước; khóa là từ $w$, Reduce cộng $L_w$ theo thứ tự bất kỳ, nhờ Bổ đề." Tăng khoảng 4, **≈ 29**. Câu này cho sinh viên biết vì sao từ $\kappa$ chuyển sang $w$; `s02-07` và `s02-08` dùng $w$.

### `s02-05`: thống nhất "tác vụ", đóng vòng với dòng dẫn, hỏi sớm hơn
- **Lớp 1:** «tác vụ Map 1», «tác vụ Map 2» thay cho "máy 1", "máy 2", khớp $p=1,\ldots,m$ trong listing và "Tác vụ Map 1" ở `s02-08`. Tách "tác vụ" khỏi "máy" là cần, vì `s02-09`–`s02-10` đếm theo máy $P$.
- **Lớp 4:** thay «khớp bài toán 1» bằng «chó đủ 2», tô viền đậm cạnh (chó, 2). Nhãn này trả lời đúng câu của dòng dẫn `s02-00` ("không máy nào tự có số đếm 2 của chó"), nên mạch khép vòng ngay trên trang chạy tay. Muốn giữ ý kiểm cả ba từ thì dùng «khớp đếm tay».
- **Thời điểm hỏi:** ghi vào mục "Việc của sinh viên" rằng người giảng dừng **sau lớp 2** để hỏi. Lúc đó nhãn «5 cặp» vừa hiện, phương án (C) hấp dẫn nhất. Sau lớp 3 ba nhóm đã lộ, sau lớp 4 ba cặp đầu ra đã lộ, nên câu hỏi không còn thử được gì.

### `s02-06`: giữ nguyên
- Lý do "$h$ là tham số" nằm ở ghi chú diễn giả. Chấp nhận được, vì trang đã ở trần 40 và mọi cách viết thêm đều phải bỏ chữ "băm" hay "mèo đếm 1".

### `s02-07`: gỡ chữ "vị trí" hai nghĩa
- **Hàng 1:** *chạy Map* | "mỗi văn bản một đoạn" | "mỗi từ một cặp". Cụm "mỗi từ một cặp" trùng câu Trực quan ở `s02-08`. Ô bảng giảm 1, **≈ 49**, dưới trần 50.
- **Ghi chú diễn giả:** ánh mỗi hàng với một lớp của `s02-05`, tức hàng $k$ ứng lớp $k+1$, và với ba phản ví dụ đã có.

### `s02-08`: giải thích "$-1$" ở Reduce, thêm bộ nhớ, thêm hình
Trang hiện chỉ có chữ, trong khi ý "mỗi từ một cặp qua mạng" vẽ được rất rõ. Đề xuất thêm hình mới `chi-phi-dem-tu-slide.svg`, dùng lại bố cục lớp 3 của `s02-05`:
- **Hình:**
  - trái: hai tác vụ Map với văn bản của chúng, ngoặc dưới «$I$ = 5 từ»;
  - giữa: một đường nét đứt dọc, nhãn «qua mạng»; năm mũi tên cặp cắt qua đường đó, ngoặc trên «$H$ = 5 cặp»;
  - hai mũi tên (mèo, 1) từ tác vụ Map 1 tô viền đậm, nhãn «gửi hai lần»; đây là móc nối NT13 sang mạch 3, chuyển từ chữ vào hình;
  - phải: hai tác vụ Reduce; reducer mèo ghi «1 phép cộng», reducer chó «1 phép cộng», reducer chim «0 phép cộng»; một nhãn chung «bộ nhớ: một tổng».
- **Mặt trang (chữ):**
  - "**Mệnh đề.** Với $\ell_i$ số từ của $d_i$:" cùng công thức hiển thị như cũ;
  - "$\tA I$: từ đọc vào; $\tB H$: cặp gửi đi.";
  - dòng `aligned` như cũ;
  - "Reduce cộng $c(w)-1$ lần mỗi từ: $5-3=2$." Câu này cho biết số 3 là ba từ, mỗi từ bớt một phép cộng;
  - "**Trực quan.** Mỗi từ một cặp qua mạng."

  Câu "Tác vụ Map 1 gửi (mèo, 1) hai lần" chuyển vào nhãn hình. **Số đếm ≈ 30**, đúng trần trang có hình. Nếu cổng đo vượt, bỏ "Với".
- Bộ nhớ lên mặt trang qua nhãn hình, không tốn số đếm. Khoảng trống của bước 8 vì vậy được lấp.
- Không có hình thì phương án tối thiểu là chỉ đổi dòng "Reduce cộng…" như trên: **≈ 39**, dưới trần 40, nhưng bộ nhớ vẫn thiếu.

### `s02-09`: đặt thuật toán chính vào hình
Nhãn «Map cộng tại máy» báo được mô hình khác, nhưng sinh viên vẫn phải tự hỏi thuật toán vừa học thì mất bao lâu. Đề xuất cho nửa dưới hình `thoi-gian-pha-slide.svg` **ba dải** trên cùng trục $\tau$, cùng sáu số coi là giá trị của **một khóa** (nhãn «một khóa»):
1. «một máy»: thanh $5\tau$, nhãn «$T_1=5\tau$» (đã có);
2. «Map không cộng»: pha Map không có phép cộng; một reducer nhận 6 giá trị, thanh $5\tau$; nhãn «vẫn $5\tau$». Dải này là thuật toán chính;
3. «Map cộng tại máy»: $1\tau+2\tau$, nhãn «$T_3=3\tau$» (đã có).

Mặt trang giữ nguyên ba dòng, **số đếm ≈ 28**. Nhãn mới nằm trong hình. Thứ tự dải 2 rồi dải 3 làm hai việc: thời gian của thuật toán chính đi trước, và Map cộng trước hiện ra như một "nếu…" dẫn sang mạch 3, không còn là mô hình chính của trang. Hàng "Map không cộng" ở `s02-10` sau đó là dải 2 tổng quát hóa cho $n=16$.

### `s02-10`: định nghĩa $w^\ast$, gọi tên trường hợp xấu nhất
- **Câu lệch tải:** "**Nhận xét.** Lệch tải (skew): từ nhiều nhất $w^\ast$ giữ pha Reduce không dưới $(c(w^\ast)-1)\tau$." Bỏ "dù thêm máy", vì hàng 15, 15, 15, 15, 15 đã cho thấy điều đó. Tăng khoảng 2.
- **Bảng:** đầu hàng "pha Map", "pha Reduce" rút thành "Map", "Reduce" (giảm 2). Đầu hàng cuối giữ "$T_P/\tau$, Map không cộng". Tô viền hàng cuối kèm nhãn ô "xấu nhất" (ô chữ cộng 2) nếu số đếm còn chỗ. Nếu không, ghi "xấu nhất: một khóa" ở ghi chú diễn giả.
- **Số đếm:** 40 + 2 − 2 ≈ 40.
- Tùy chọn, nếu còn chỗ: tô viền cột $P=4$ như đề xuất lần trước. Phần chữ đã có ở dòng Trực quan.
- **Ghi chú diễn giả:** nêu rằng hàng cuối là một từ xuất hiện 16 lần, $c(w^\ast)=16$, và tốt nhất là tải chia đều giữa các tác vụ.

### `s02-11`: bỏ thuật ngữ chưa học
- "**Câu hỏi:** $n$ bản ghi; Map phát $(a,b)$, Reduce gộp theo khóa $a$. Tính $C$ khi Map không gộp trước." Cụm "không gộp trước" khớp "không cộng trước" ở `s02-04`. **≈ 32**, dưới trần 40.

---

## 5. Cân đối số trang (trần 72, NT-DSFA-16)

Mọi đề xuất đều sửa tại chỗ: **không thêm, không bỏ trang**. Mạch 2 giữ 12 trang, phần giảng giữ 72 trang, thời lượng 25 phút không đổi.

Đề xuất hình ở `s02-08` thêm một tệp SVG mà không thêm trang: 21 thành 22 hình, 33 thành 34 tệp. Cần cập nhật mục 0.12 và mục 5 của phần chung. Nếu không muốn thêm hình, dùng phương án chữ tối thiểu ở `s02-08`.

| Trang | Thêm | Bù bằng | Số đếm sau sửa |
|---|---|---|---|
| `s02-01` | "Với (1), (2)" | định nghĩa $\mathrm{tb}$ vào công thức hiển thị | ≈ 28 / 30 |
| `s02-03` | "dãy cặp" hai lần | — | ≈ 33 / 40 |
| `s02-04` | "khóa là từ $w$" | — | ≈ 29 / 40 |
| `s02-07` | — | "mỗi từ một cặp" ngắn hơn | ≈ 49 / 50 |
| `s02-08` | hình; "$c(w)-1$ lần mỗi từ" | câu móc nối và bộ nhớ vào nhãn hình | ≈ 30 / 30 |
| `s02-10` | "từ nhiều nhất $w^\ast$" | bỏ "dù thêm máy"; rút đầu hàng | ≈ 40 / 40 |
| `s02-11` | "Map không gộp trước" | — | ≈ 32 / 40 |

---

## 6. Thứ tự ưu tiên sửa

1. `s02-01`: câu Bổ đề có "Với (1), (2)"; dải chứng minh thành chuỗi «mọi thứ tự», nhãn «Reduce dùng».
2. `s02-10`: định nghĩa $w^\ast$ trên mặt trang; gọi hàng "Map không cộng" là trường hợp xấu nhất.
3. `s02-09`: thêm dải «Map không cộng: vẫn $5\tau$» để thuật toán chính có mặt trong đánh giá thời gian.
4. `s02-08`: "$c(w)-1$ lần mỗi từ: $5-3=2$"; hình mới có «bộ nhớ: một tổng».
5. `s02-11`: bỏ "Combine". `s02-05`: «tác vụ Map 1/2», «chó đủ 2», hỏi sau lớp 2.
6. `s02-07` hàng 1; `s02-03`, `s02-04` các chữ nhỏ; `s02-02` tả đủ hình; cập nhật bảng 4.1, 4.2 của phần chung.

---

## 7. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9: phần kể lại còn bốn chỗ "không rút ra được".
- Câu Bổ đề, đọc đúng như chữ, sai (`s02-01`).
- $w^\ast$ (`s02-10`).
- Số 3 trong "$5-3$" (`s02-08`).
- "Combine" (`s02-11`).

Riêng thuật toán chính (`s02-02`–`s02-05`) đã kể lại trọn vẹn được. "Liên kết ví dụ–toán" chưa được 9 vì ý 3 còn hở ở $5-3$ và $c(w^\ast)-1$. So với lần trước, "Mạch dẫn dắt" và "Từ lý thuyết đến thuật toán" tăng rõ nhất, vì Bổ đề nay đi được hết từ `s02-01` qua `s02-04` tới `s02-07`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
