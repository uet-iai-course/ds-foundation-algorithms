# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Hàm Combine và trạng thái gộp", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Hàm Combine và trạng thái gộp", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 3 "Hàm Combine và trạng thái gộp" (bản sửa vòng 2, `lec02-s03-00` … `s03-09`)

Mã trang bên dưới viết gọn là `s03-xx`. Tôi ước lượng số đếm bằng tay theo quy ước mục 2 của `storyboard-chung.md` và chưa chạy `chk-sb-dem.py`, nên mọi con số cần đo lại.

---

## 1. Kể lại như sinh viên

*Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến.*

### 1.1 Ý đồ của mạch

Ở mạch trước, đếm từ gửi một cặp (từ, 1) cho mỗi lần một từ xuất hiện, nên tác vụ Map 1 gửi (mèo, 1) hai lần. Mạch này chèn hàm Combine ngay sau Map. Combine gộp các cặp cùng khóa trong một tác vụ trước khi gửi, nên hai văn bản chỉ gửi 4 cặp thay cho 5 mà đầu ra vẫn như cũ, dù hệ thống gọi Combine bao nhiêu lần. Nửa sau cho thấy không phải bài toán nào cũng gộp trước tùy tiện được: nếu mỗi tác vụ gửi trung bình cục bộ thì Reduce ra 6 thay cho 5. Cách sửa là gửi cặp (tổng, số lượng) và chỉ chia ở cuối.

Tôi kể được ý đồ, nhưng còn hai chỗ vướng:
- **Lead `s03-00` "trung bình theo khóa cũng là tổng theo khóa":** tôi không hiểu câu này. Trung bình đâu phải tổng? Và bài toán ở `s03-06` chỉ có một khóa, không phải "theo khóa". Ý định của câu (trung bình là biến thể của đếm từ) không rút ra được từ trang chiếu (`s03-00`).
- **"Trạng thái gộp" nói chung là gì** (tên mạch, keys của `s03-00`): không rút ra được từ trang chiếu (`s03-07`). Mặt trang chỉ có một trường hợp riêng: "Trạng thái gộp $(s,c)$: tổng, số phần tử."

### 1.2 Các phương pháp, thuật toán

**(a) Hàm Combine, thủ tục CHẠY-MAP-CÓ-COMBINE (`s03-01` … `s03-05`)**
- *Ý tưởng:* gộp các cặp cùng khóa ngay trong tác vụ Map, trước khi gửi.
- *Từng bước:*
  - chạy Map như cũ;
  - với mỗi khóa, gom các giá trị của khóa đó, chỉ trong tác vụ này;
  - gọi COMBINE trên từng nhóm;
  - nối các cặp COMBINE phát ra rồi gửi đi. Thủ tục này thay CHẠY-MAP ở bước chạy Map.

  Trên hai văn bản: tác vụ 1 gộp hai (mèo, 1) thành (mèo, 2), tác vụ 2 không gộp được gì, hai (chó, 1) từ hai tác vụ vẫn gặp nhau ở Reduce, và 5 cặp còn 4.
- *Vì sao giải được:* số cặp gửi đi giảm, còn phép tính dời về tác vụ Map. Bảng `s03-05` cho thấy cái giá: bớt được bao nhiêu cặp thì Map làm thêm bấy nhiêu phép cộng (tốt nhất bớt $\lvert Z\rvert-m$ cặp, xấu nhất không bớt được cặp nào).
- *Vì sao kết quả không đổi (`s03-04`):* mọi giá trị của một khóa đang chờ gửi, trên mọi tác vụ, gộp lại luôn bằng gộp danh sách gốc. Hàng mèo và hàng chó của bảng cho tôi thấy điều đó trên số. Còn ba chỗ hổng:
  - **$\phi$ trong "Reduce phát $\phi(\bigoplus L)$" là gì:** không rút ra được từ trang chiếu (`s03-04`). Phải đợi tới $\phi(s,c)=s/c$ ở `s03-07`. Trên `s03-04` không còn chữ nào giải thích $\phi$, dù Quyết định vòng 1 ghi đã định nghĩa $\phi$.
  - **$L_\kappa$ là gì:** không rút ra được từ trang chiếu (`s03-04`). Ký hiệu này có từ mạch 2 và không được nhắc lại nghĩa (NT9). Thêm nữa, chữ $L$ ở giả thiết 1 (cả danh sách Reduce nhận) và ở giả thiết 2 ("thay *một phần* $L$ bằng $\bigoplus L$") mang hai nghĩa khác nhau.
  - **Vì sao gộp một nhóm thì "tổng không đổi"** (ô Duy trì): tôi kiểm được trên số ($1+1=2$) nhưng lý do chung thì không rút ra được từ trang chiếu (`s03-04`). Tính chất "gộp theo nhóm nào cũng ra cùng kết quả" của mạch 2 không được nhắc ở trang nào trong mạch 3, kể cả `s03-01`, nơi nó là lý do *được phép* gộp trước.
- *Khác cách trước:* có thêm một bước giữa Map và gửi, và bước này chỉ thấy cặp của tác vụ mình. Dải năm ô `s03-01` và nhãn «từ hai tác vụ» `s03-03` cho thấy rõ điều này. Một chỗ gây nhầm: nhãn «5 cặp còn 4» nằm ở lớp «REDUCE» (`s03-03`), nên tôi dễ tưởng chính Reduce làm giảm số cặp, trong khi số cặp đã giảm lúc gửi đi.

**(b) Combine gửi trung bình cục bộ, cách sai (`s03-06`, `s03-07`)**
- *Ý tưởng:* mỗi tác vụ gửi trung bình các số nó giữ, rồi Reduce lấy trung bình các giá trị nhận được.
- *Từng bước:* tác vụ 1 gửi 3, tác vụ 2 gửi 9, Reduce ra $(3+9)/2=6$, nhưng đáp số đúng là 5. Hình cho thấy thẻ 3 hẹp như một số đơn lẻ: «mất số lượng».
- **Cách này vi phạm giả thiết nào của `s03-04`:** chỉ kể được một phần. Câu Trực quan ở `s03-07` nói phép $\oplus$ mới "kết hợp, giao hoán: Combine dùng được", nên tôi suy ngược ra rằng lấy trung bình thì không kết hợp. Dòng $\phi(6,2)=3$ cũng gợi ý rằng 3 là kết quả của việc chia quá sớm, nhưng trang không nói thẳng. Câu "trung bình của các trung bình không kết hợp / chia quá sớm": không rút ra được từ trang chiếu (`s03-07`).

**(c) Trạng thái tổng–số lượng: MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH (`s03-07` … `s03-09`)**
- *Ý tưởng:* gửi cặp (tổng, số lượng) thay cho trung bình, và chỉ chia ở Reduce.
- *Từng bước:*
  - Map biến mỗi số thành (số đó, 1);
  - Combine cộng tổng với tổng, số lượng với số lượng, ra (6, 2) và (9, 1);
  - Reduce cộng tiếp được (15, 3) rồi chia, ra 5.

  Nếu chia khác, $[2]\,|\,[4,9]$, vẫn ra (15, 3).
- *Vì sao đúng:* phép gộp cộng từng thành phần nên kết hợp, giao hoán. Do đó thỏa giả thiết của Combine, và mọi cách chia, mọi cách gọi đều cho 5 (`s03-07`, fragment 8 `s03-09`). Tôi kể được.
- *Vì sao Map phải phát $(a_i,1)$ chứ không phát $a_i$:* chú thích ▷ ở `s03-08` nói "Combine có thể không chạy: Reduce nhận thẳng $(a_i,1)$". Tôi kể được.
- **Khóa $\kappa_0$ từ đâu ra:** chỉ kể được một phần. `s03-06` xếp $\kappa_0$ vào Đầu vào, còn `s03-08` cho Map tự phát $\kappa_0$ với đầu vào là các cặp $(i,a_i)$. Ý "mọi số dùng chung một khóa, nên bài này cùng dạng với đếm từ" không có trên mặt trang (`s03-06`).
- *Khác cách (b):* giá trị gửi đi là một cặp hai số, phép chia dời về cuối, và hình vẽ thẻ rộng theo $c$ cho thấy (6, 2) "nặng" gấp đôi (9, 1).

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được |
|---|---|---|
| Reduce phát $\phi(\bigoplus L)$ (`s03-04`) | $\bigoplus L$: gộp cả danh sách. | **$\phi$ làm gì:** không rút ra được từ trang chiếu (`s03-04`). |
| $\bigoplus W_\kappa=\bigoplus L_\kappa$ (`s03-04`) | $W_\kappa$: giá trị của $\kappa$ đang chờ gửi ở mọi tác vụ. Hàng mèo $[1,1]\to[2]\to2$, hàng chó $[1],[1]\to2$. | **$L_\kappa$ là danh sách Reduce nhận khi không có Combine:** không rút ra được (`s03-04`). Lý do ô Duy trì cũng không có. Ô Kết thúc chỉ ghi "Reduce nhận $W_\kappa$", không ghi "phát như cũ". |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s03-05`) | (1) số khóa ở tác vụ $p$, (2) số cặp Map phát. Bảng có nhãn: Combine đủ thì 4, bỏ ở tác vụ 1 thì 5, tốt nhất $m$, xấu nhất $\lvert Z\rvert$, kèm cột phép cộng thêm. | Vì sao 4 là cận dưới, tức $4=2+2$, phải tự đếm. Đây là chỗ nhỏ. |
| $\frac{3+9}{2}=6\ne5$ (`s03-07`) | Đủ. | — |
| $(s,c)\oplus(s',c')=(s+s',c+c')$, $\phi(s,c)=s/c$ (`s03-07`) | Đủ: $s$ cộng dồn tổng, $c$ cộng dồn số phần tử, $\phi$ chia một lần ở cuối. | — |
| $(2,1)\oplus(4,1)=(6,2)$, $\phi(6,2)=3$ (`s03-07`) | Phép tính. | Ý nghĩa "3 chính là $\phi$ áp quá sớm" không được nói ra. |
| $H=n$; $H\le m$; $n-1$ phép $\oplus$, một phép chia (`s03-08`) | Đủ. | Bộ nhớ: trạng thái luôn chỉ có hai số. Trang không nói. |

### 1.4 Tóm lại

So với vòng trước, sinh viên đã kể được phần lớn *cách chạy* và *vì sao đúng* ở lượt (b). Mâu thuẫn "một lần / nhiều lần" đã được gỡ, $W_\kappa$ đã "ở mọi tác vụ", lý do Map phát $(a_i,1)$ đã có. Còn bốn chỗ chặn việc tự kể lại:
1. $\phi$ và $L_\kappa$ trên `s03-04`;
2. lý do bước Duy trì, tức tính chất gộp theo nhóm bất kỳ (`s03-04`);
3. khái niệm chung "trạng thái gộp" và ý "chia quá sớm" (`s03-07`);
4. lead `s03-00` khó hiểu.

---

## 2. Đề xuất lần trước: đã làm gì, tốt đến đâu

| # | Đề xuất (trang) | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | Lead không lộ đáp án (`s03-00`) | **Làm khác, chưa tốt** | Đã bỏ vế "trung bình cục bộ thì sai". Vế thay vào, "trung bình theo khóa cũng là tổng theo khóa", có ba vấn đề: sai về nghĩa (trung bình không phải tổng), sai bối cảnh (bài toán có một khóa chung), và lộ trước ý tưởng `s03-07`. |
| 2 | Dòng mở "tác vụ Map 1" (`s03-01`) | **Làm** | Nhưng bảng mạch (cột Đầu vào mạch 3) và mục "Liên kết 2 → 3" ở `storyboard-chung.md` vẫn ghi "máy 1". Cần soát cả `s02-08`. |
| 3 | Mô tả hình đủ thành phần (`s03-01`) | **Làm tốt** | Bốn (the, 1), hai (a, 1), «6 cặp còn 2», dải năm ô. Sinh viên tự đếm được. |
| 4 | Gỡ mâu thuẫn "0, 1, nhiều lần" / "một lần" (`s03-02`) | **Làm tốt** | Còn lệch chữ: `s03-01` viết "0, 1 hay nhiều lần", `s03-02` viết "0 hay nhiều lần". |
| 5 | Chạy tay lần theo dòng listing; tùy chọn hình xếp lớp (`s03-03`) | **Làm, chọn phương án hình** | Bốn lớp có tên thủ tục và dòng listing, mặt trang gọn (≈ 16). Còn ba điểm: (i) bước gom theo khóa, dòng 3 (mèo: [1, 1]; chó: [1]), chưa hiện trên hình; (ii) «5 cặp còn 4» đặt ở lớp REDUCE thay vì lúc gửi; (iii) lớp 3, 4 ghi «phân phối», «REDUCE» chứ không theo tên thủ tục (PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE). |
| 6 | $W_\kappa$ "ở mọi tác vụ", hàng chó (`s03-04`) | **Làm tốt** | Hàng chó gỡ được nhầm lẫn giữa một tác vụ và mọi tác vụ. |
| 7 | "Một phần $L$", gọi tùy ý (`s03-04`) | **Làm một phần** | Chữ $L$ vẫn mang hai nghĩa ở hai dòng giả thiết. |
| 8 | $\phi$ "bước cuối"; nhắc nghĩa $L_\kappa$; ô Duy trì "gộp một phần: tổng không đổi"; ô Kết thúc "phát $\phi(\bigoplus L_\kappa)$" (`s03-04`) | **Phần lớn chưa làm** | Để bù chữ, "($\phi$ đồng nhất ở đếm từ)" bị bỏ, và $\phi$ không còn được giải thích trên trang. Quyết định vòng 1 vẫn ghi "định nghĩa $\phi$", không khớp mặt trang. Ô Duy trì rút còn "tổng không đổi", mất lý do. Ô Kết thúc vẫn "Reduce nhận $W_\kappa$". |
| 9 | Bảng bốn hàng có nhãn trường hợp, cột phép cộng thêm (`s03-05`) | **Làm tốt** | Bước "thời gian" đã lên mặt trang. Sinh viên thấy được đánh đổi. |
| 10 | Câu hỏi nói Reduce lấy trung bình (`s03-06`) | **Làm** | |
| 11 | Đổi (C) 4,25 thành (C) 4 (`s03-06`) | **Không làm, có lý do** | Lý do "nhớ nhầm phản ví dụ của `s02-01`" chỉ đứng được nếu `s02-01` thật sự có phép tính 4,25 trên dãy 2, 4, 9. Xem mục 4. |
| 12 | Dòng thay số cục bộ $\phi(6,2)=3$; câu Trực quan nối giả thiết; hình thẻ rộng theo $c$ (`s03-07`) | **Làm tốt** | |
| 13 | Khái niệm chung "trạng thái gộp" (`s03-07`) | **Chưa làm** | |
| 14 | Lý do Map phát $(a_i,1)$; trường hợp biên (`s03-08`) | **Làm tốt** | Hai chú thích ▷ nằm trong `pre` nên không tốn số đếm. Cách xử lý khéo. |
| 15 | Tên thủ tục, "nhận 2 cặp", fragment câu hỏi, câu nối Hệ quả 02.25 (`s03-09`) | **Làm tốt** | Fragment 6–7 dạng hỏi rồi đáp biến chạy tay thành một bài kiểm nhỏ. |
| 16 | Bài tập cuối mạch | **Giữ ngoại lệ** | Vẫn lệch bước 10, xem mục 3. |

Kết luận: 13/16 mục đã làm, ít nhất một phần, và thay đổi đáng giá nhất là hình xếp lớp `s03-03`. Phần còn lại dồn vào `s03-04`: khi bù chữ để thêm hàng chó, trang đã mất $\phi$ và lý do của bước Duy trì.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Lượt (a): Combine | Lượt (b): trạng thái tổng–số lượng | Lệch |
|---|---|---|---|
| Bài toán, ví dụ | kế thừa đếm từ, hai văn bản | `s03-06`: Đầu vào, Đầu ra, $[2,4]\,\vert\,[9]$ | Đúng. `s03-06` chưa nói mọi số chung một khóa. |
| Ứng dụng | ở mạch 1 | trung bình không thuộc ba bài toán | Đúng quy tắc "một lần ở mạch 1". |
| Giới hạn mở vòng | dòng mở `s03-01` | câu hỏi `s03-06` | Đúng. Lead `s03-00` lộ trước ý tưởng lượt (b). |
| Tính chất làm nền | gộp theo nhóm bất kỳ cho cùng kết quả (Bổ đề 02.7(c)): **không có trên mặt trang** | trung bình không kết hợp: chỉ thấy qua số $6\ne5$ | **Lệch nhẹ ở (a), còn từ vòng trước.** Ý tưởng `s03-01` và bước Duy trì `s03-04` dùng tính chất này mà không nêu ra. |
| Ý tưởng | `s03-01` | `s03-07` | Hình `s03-07` vẫn đưa trọn (15, 3) rồi 5, tức kết quả chạy tay đã hiện trước mã giả. Dòng chữ đã sửa thành phép gộp cục bộ. **Lệch nhẹ, chấp nhận được**, vì `s03-09` vẫn thêm nội dung mới: tên thủ tục, cách chia khác, $H=2$. |
| Mã giả, hàm con có tên, gọi lại | `s03-02`: gọi CHẠY-MAP, chú thích "thay CHẠY-MAP" | `s03-08`: gọi CÔNG-VIỆC-MAPREDUCE, ▷ có Combine | Đúng. |
| Chạy tay ngay sau, hiện dần | `s03-03`: hình xếp bốn lớp | `s03-09`: tám fragment | Đúng thứ tự. Ở `s03-03`, lớp 3, 4 chưa gọi theo tên thủ tục và chưa hiện bước gom theo khóa (dòng 3). |
| Cài đặt | ghi chú diễn giả `s03-05`; "0, 1 hay nhiều lần" trên mặt trang `s03-01`, `s03-02` | ghi chú diễn giả `s03-08`; "Combine có thể không chạy" trong listing | Vòng rút gọn không bắt buộc bước này. Đúng. |
| Đánh giá: tính đúng | `s03-04` | fragment 8 `s03-09` | (a) thiếu $\phi$, $L_\kappa$ và lý do Duy trì. (b) đã có câu nối. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | `s03-05`: $H$, phép cộng thêm, tốt nhất, xấu nhất | `s03-08`: $H$, số phép $\oplus$ | Bộ nhớ chưa nói ở cả hai lượt. Ở (b) đây là điểm mạnh dễ nêu: trạng thái luôn hai số. Chi phí (b) nằm trên trang listing, trước chạy tay: lệch thứ tự nhẹ, chấp nhận được với vòng rút gọn. |
| Bài tập cuối mạch | — | — | **Lệch bước 10**, đã ghi ngoại lệ (recitation 02.6, 02.7). Fragment 6–7 `s03-09` bù một phần. |

---

## 4. Góp ý theo trang (còn cần sửa)

### `s03-00`: lead
Thay vế thứ hai bằng một câu hỏi, khoảng 24 âm tiết:
"Combine gộp trước ở tác vụ Map: 4 cặp thay 5. Trung bình cộng, một khóa chung, gộp trước được không?"

Câu này giữ số kế thừa (NT12) và giữ ý "trung bình cùng dạng đếm từ" (một khóa chung) mà quyết định #19 muốn. Nó không khẳng định điều sai và không lộ ý tưởng tổng–số lượng.

### `s03-01`: (tùy chọn) cho hình khớp dòng mở
Dòng mở nói về mèo, còn hình lại dùng một văn bản tiếng Anh ("the", "a"), nên sinh viên phải chuyển ngữ cảnh ngay trên cùng một trang. Có thể vẽ hình bằng tác vụ 1 của ví dụ xuyên suốt: (mèo, 1), (chó, 1), (mèo, 1) qua Combine thành (mèo, 2), (chó, 1), nhãn «3 cặp còn 2».

Phương án này không làm lộ phần đáng giá của `s03-03`: chó đi từ hai tác vụ, và $H$ của cả công việc. Đổi lại, «6 cặp còn 2» cho thấy mức giảm ấn tượng hơn. Tác giả cân nhắc. Nếu giữ "the", thêm một dòng ghi chú diễn giả giải thích vì sao đổi ví dụ.

### `s03-02`: hai chỉnh nhỏ (≈ 24 lên ≈ 27/40)
- "**Đầu vào:** thêm COMBINE; với đếm từ, COMBINE là REDUCE-CỘNG." Bản hiện tại "đếm từ dùng REDUCE-CỘNG" có thể đọc thành "Reduce là REDUCE-CỘNG", điều sinh viên đã biết.
- Dòng dưới listing: "…hệ thống thật gọi 0, 1 hay nhiều lần." để trùng chữ với định nghĩa `s03-01`.

### `s03-03`: hình theo đúng dòng listing
- **Lớp 2 «COMBINE» («dòng 2–4»):** trong tác vụ 1, giữa ba thẻ Map và hai thẻ gửi, vẽ hai ô nhỏ «mèo: [1, 1]» và «chó: [1]» (danh sách $M_\kappa$ của dòng 3). Trong tác vụ 2 vẽ «chó: [1]», «chim: [1]» kèm nhãn «không gộp». Khi đó chạy tay đi qua đủ ba dòng mã giả.
- **Lớp 3:** đổi tên thành «PHÂN-PHỐI-VÀ-NHÓM» (4 âm tiết) và đặt bộ đếm «4 cặp gửi» ở đây, vì $H$ đo lúc gửi.
- **Lớp 4:** đổi tên thành «CHẠY-REDUCE» và đổi nhãn thành «đầu ra như cũ». Dòng $H$ trên mặt trang giữ nguyên.
- **Mặt trang:** "**Ví dụ.** hai văn bản, $m=2$, $r=2$; COMBINE là REDUCE-CỘNG." (≈ 16 lên ≈ 20/30).

### `s03-04`: trả lại $\phi$ và lý do Duy trì (ưu tiên cao nhất, giữ ≤ 50)

| Dòng | Hiện tại | Đề xuất | Δ (ước) |
|---|---|---|---|
| Giả thiết 1 | "$\oplus$ kết hợp, giao hoán; Reduce phát $\phi(\bigoplus L)$." | "$\oplus$ kết hợp, giao hoán; Reduce phát $\phi(\bigoplus L)$, $\phi$: bước cuối." | +3 |
| Giả thiết 2 | "Combine thay *một phần* $L$ bằng $\bigoplus L$, gọi tùy ý." | "Mỗi lần gọi, Combine thay nhóm $G$ chờ gửi bằng $\bigoplus G$; gọi tùy ý." | +2 |
| Bất biến | "…, khác rỗng, $\bigoplus W_\kappa=\bigoplus L_\kappa$." | Bỏ "khác rỗng" (chuyển xuống ghi chú diễn giả). | −2 |
| Ô Khởi tạo, hàng chung | "$W_\kappa$: Map vừa phát" | "Map vừa phát: $L_\kappa$" (vừa nhắc nghĩa $L_\kappa$, NT9) | 0 |
| Ô Duy trì, hàng chung | "tổng không đổi" | "gộp nhóm nào: tổng giữ" | +2 |
| Ô Kết thúc, hàng chung | "Reduce nhận $W_\kappa$" | "phát $\phi(\bigoplus L_\kappa)$" | −1 |
| Trực quan (nếu thiếu chỗ) | — | Bỏ "gọi tùy ý" ở giả thiết 2, vì `s03-01` và `s03-02` đã nói. | −3 |

Tổng ước +1 đến +4. Nếu đo vượt 50, bỏ "gọi tùy ý" như dòng cuối của bảng. Đổi $L$ thành $G$ ở giả thiết 2 gỡ được nghĩa kép của $L$. Ô "gộp nhóm nào: tổng giữ" đưa tính chất của mạch 2 vào đúng chỗ nó được dùng, và sửa luôn chỗ lệch "tính chất làm nền" ở mục 3. Không bỏ hàng chó.

Sửa thêm dòng Quyết định vòng 1 của `s03-04` để khớp mặt trang sau sửa.

### `s03-05`: hai chỉnh rẻ (≈ 35 lên ≈ 38/40)
- `.formula-legend`: "(1) số khóa khác nhau ở tác vụ $p$; (2) cặp Map phát".
- Ô $H$ hàng "Combine đủ": "$2+2=4$". Ô chỉ tính từ có chữ cái nên không tốn số đếm. Sinh viên thấy ngay rằng cận dưới đạt được, và chó bị đếm hai lần.
- Tùy chọn, nếu muốn câu Trực quan nói về đánh đổi thời gian: "**Trực quan.** Mỗi cặp bớt gửi đổi lấy một phép cộng ở Map." Khi đó chuyển "không gộp qua hai tác vụ" vào nhãn (1) của legend.

### `s03-06`: khóa chung và phương án nhiễu
- "**Đầu vào:** $n\ge1$ số, chung khóa $\kappa_0$." (+1, lên 40/40). Câu này cho biết vì sao bài cùng dạng đếm từ, và vì sao sau này $H\le m$.
- Phương án (C): soát lại `s02-01`. Nếu trang đó thật sự tính trung bình lồng trên 2, 4, 9 ra 4,25 thì giữ, và nhắc trong ghi chú diễn giả. Nếu không, đổi thành (C) 4 $=(3+9)/3$, hiểu nhầm "chia cho $n$". Phương án này dẫn thẳng tới ý "phải mang số lượng theo" ở `s03-07`.

### `s03-07`: khái niệm chung và ý "chia quá sớm"
- Dòng chú giải: "Trạng thái gộp: gộp tiếp được; $(s,c)$: tổng, số phần tử." (+3).
- Câu Trực quan bỏ chữ "nên": "**Trực quan.** $\oplus$ cộng từng thành phần: kết hợp, giao hoán, Combine dùng được." (−1). Tổng ước 30/30.
- Hình `trang-thai-slide.svg`, thêm ba nhãn (không tính số đếm):
  - nhánh sai: dưới thẻ 3, nhãn «chia quá sớm» cạnh «mất số lượng»;
  - nhánh đúng: trên thẻ (6, 2), nhãn «gộp tiếp được»;
  - nhánh đúng: trước số 5, nhãn «chia ở cuối».

  Ba nhãn này nối dòng $\phi(6,2)=3$ với nhánh sai: cách sai gửi $\phi$, cách đúng gửi trạng thái.

### `s03-08`: khóa chung và bộ nhớ
- Chú thích dòng 1 của MAP-TRẠNG-THÁI: "▷ mọi số chung khóa κ₀; trạng thái của một số" (nằm trong `pre`, không tốn số đếm).
- Dòng chi phí, thêm (≈ 20 lên ≈ 30/40): "Mỗi trạng thái chỉ hai số, dù gộp bao nhiêu phần tử." Đây là bước bộ nhớ còn thiếu, và cũng là lý do thực tế khiến trạng thái gộp rẻ.

### `s03-09`: thêm trường hợp "không gọi" (≈ 30 lên ≈ 38/40)
- Fragment 7: "$(2,1)$, $(13,2)$; vẫn $(15,3)$. Bỏ Combine: ba cặp, vẫn $(15,3)$." Fragment này kiểm trên số trường hợp "0 lần gọi", đúng trường hợp mà chú thích ▷ ở `s03-08` nhắc tới.
- Fragment 8: "…mọi cách chia, mọi cách gọi cho $\mu=5$." (+2). Viết thế để "gọi" không lơ lửng.

### `storyboard-chung.md`: đồng bộ với bản sửa
- Bảng mạch (Đầu vào mạch 3) và "Liên kết 2 → 3": "máy 1" đổi thành "tác vụ Map 1".
- Mục 4.1: số dòng `s03-02` (7, trong khi trang ghi 8 dòng) và `s03-08` (6/6, trong khi trang ghi 8/7).
- Mục 4.2: dòng thay số của `s03-07` nay là $(2,1)\oplus(4,1)=(6,2)$, $\phi(6,2)=3$; chú giải cần khớp câu trên mặt trang.
- Mục 3: "$\phi$ dùng lần đầu ở `s03-04`" chỉ đúng khi `s03-04` có lại "$\phi$: bước cuối".

---

## 5. Cân đối trang (trần 72, NT-DSFA-16)

Mọi đề xuất ở mục 4 nằm trong trang sẵn có. Nhãn hình mới không tính vào số đếm, và không cần thêm tệp SVG. Mạch 3 giữ 10 trang, phần giảng giữ 72. Không đề xuất trang bài tập riêng, vì gộp `s03-08` với `s03-09` hay `s03-02` với `s03-03` đều vượt trần 40. Fragment 6–7 `s03-09` (thêm "bỏ Combine") và hai bài recitation 02.6, 02.7 nêu tên trong ghi chú diễn giả bù cho bước 10.

---

## 6. Thứ tự ưu tiên

1. `s03-04`: "$\phi$: bước cuối"; $G$ thay $L$ ở giả thiết 2; Khởi tạo "Map vừa phát: $L_\kappa$"; Duy trì "gộp nhóm nào: tổng giữ"; Kết thúc "phát $\phi(\bigoplus L_\kappa)$". Sửa dòng Quyết định cho khớp.
2. `s03-00`: lead dạng câu hỏi, bỏ câu "trung bình … cũng là tổng".
3. `s03-07`: khái niệm chung "trạng thái gộp", nhãn «chia quá sớm», «gộp tiếp được».
4. `s03-03`: lớp 2 hiện $M_\kappa$; «4 cặp gửi» ở lớp 3; tên thủ tục ở lớp 3, 4.
5. `s03-06`, `s03-08`: "chung khóa $\kappa_0$"; dòng bộ nhớ; soát phương án (C).
6. `s03-09`: fragment "bỏ Combine"; `s03-05`: "$2+2=4$", legend "số khóa khác nhau".
7. `s03-02`, `s03-01`, `storyboard-chung.md`: đồng bộ chữ và số liệu.

---

## 7. Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9, vì mục Kể lại còn những chỗ "không rút ra được": $\phi$ và $L_\kappa$ ở `s03-04`, lý do bước Duy trì, khái niệm chung "trạng thái gộp", lead `s03-00`. "Liên kết ví dụ–toán" chưa đạt 9 vì ý 3 chưa đủ ở $\phi(\bigoplus L)$ và ở bất biến. Mạch tăng điểm rõ nhất ở trực quan hóa (hình xếp lớp `s03-03`, thẻ rộng theo $c$ ở `s03-07`) và ở đánh giá (bảng trường hợp có cột phép cộng `s03-05`).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
