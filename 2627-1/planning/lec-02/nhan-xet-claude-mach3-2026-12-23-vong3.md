# Nhận xét của Claude CLI (thay Codex): mạch 3 "Hàm Combine và trạng thái gộp", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 10 trang (lec02-s03-00, lec02-s03-01, lec02-s03-02, lec02-s03-03, lec02-s03-04, lec02-s03-05, lec02-s03-06, lec02-s03-07, lec02-s03-08, lec02-s03-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Hàm Combine và trạng thái gộp" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec02-s03-00, lec02-s03-01, lec02-s03-02, lec02-s03-03, lec02-s03-04, lec02-s03-05, lec02-s03-06, lec02-s03-07, lec02-s03-08, lec02-s03-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: Mạch 3 "Hàm Combine và trạng thái gộp" (lec02-s03-00 → lec02-s03-09)

Báo cáo dựa trên 10 ảnh trang, `mach.md`, `cac-mach-khac.md` và `nhan-xet-truoc.md`.

---

## Kể lại như sinh viên

*Mục này chỉ dựa vào ảnh và chữ trên 10 trang, cùng những gì đã học ở mạch 1–2.*

### 1. Ý đồ của phần này

Ở mạch 2, Map gửi một cặp (từ, 1) qua mạng mỗi lần gặp một từ. Vì vậy $H$ bằng tổng số từ: "mèo chó mèo | chó chim" cho 5 cặp. Phần này chèn hàm Combine ngay sau Map để cộng trước các cặp cùng khóa trong từng tác vụ. Ở ví dụ, số cặp còn 4 và đầu ra không đổi. Trang chứng minh việc gộp trước vẫn đúng khi phép gộp có tính kết hợp và giao hoán, rồi chỉ ra $H$ nằm giữa hai cận. Nửa sau áp ý này vào bài trung bình. Gửi trung bình cục bộ thì sai: 6 chứ không phải 5. Cách sửa là mỗi tác vụ gửi cặp (tổng, số phần tử) và Reduce mới chia.

Không rút ra được từ trang chiếu:
- **"Lượt tràn ra đĩa" là gì, và vì sao nó làm Combine chạy 0 lần hoặc nhiều lần** (lec02-s03-01, lec02-s03-02). Chưa trang nào nói tác vụ Map có bộ đệm. Sinh viên chép lại được câu "0, 1 hay nhiều lần" nhưng không hình dung được nó xảy ra thế nào.
- **Combine giúp gì cho thời gian pha và lệch tải** (lec02-s03-05). Mạch 2 vừa dạy hai khái niệm này ở lec02-s02-09 và lec02-s02-10, nhưng mạch 3 chỉ đo $H$.

### 2. Các phương pháp và thuật toán

**(a) Combine cho đếm từ: CHẠY-MAP-CÓ-COMBINE (lec02-s03-01 → s03-03)**
- **Ý tưởng:** trong mỗi tác vụ Map, cộng sẵn các cặp cùng từ rồi mới gửi.
- **Từng bước:**
  1. Chạy Map như cũ.
  2. Trong tác vụ đó, gom giá trị theo từng khóa.
  3. Với mỗi khóa, gọi COMBINE. Ở đếm từ, COMBINE chính là REDUCE-CỘNG.
  4. Trả dãy cặp đã gộp.
  5. Phân phối, nhóm và Reduce chạy như mạch 2. Reducer của mèo nhận [2] thay cho [1, 1]. Reducer của chó vẫn nhận [1, 1], vì chó có ở hai tác vụ.
- **Vì sao giải được vấn đề:** số cặp qua mạng giảm (5 còn 4), tổng không đổi.
- **Khác mạch 2 ở đâu:** gửi một cặp cho mỗi cặp (từ, tác vụ), thay vì một cặp cho mỗi lần từ xuất hiện.
- **Không rút ra được từ trang chiếu:**
  - Câu dẫn của lec02-s03-01 nói "(mèo, 1) hai lần", còn hình vẽ (the, 1) và (a, 1). Sinh viên không biết hình minh họa câu nào. Mèo chỉ xuất hiện từ lec02-s03-03.
  - Hàm nào gọi CHẠY-MAP-CÓ-COMBINE (lec02-s03-02). Trang chỉ có chú thích "thay CHẠY-MAP ở bước chạy Map". Bốn tiêu đề cột ở lec02-s03-03 (CHẠY-MAP, COMBINE, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE) giúp sinh viên tạm ghép được thứ tự.

**(b) Tính đúng bằng bất biến (lec02-s03-04)**
- **Ý tưởng:** với mỗi khóa, phép ⊕ trên mọi giá trị đang chờ gửi không đổi khi Combine chạy.
- **Từng bước:**
  - Lúc đầu, các giá trị chờ gửi chính là những gì Map phát.
  - Mỗi lần Combine thay một nhóm bằng tổng của nhóm, Bổ đề giữ tổng chung không đổi.
  - Reduce nhận phần còn lại và phát φ của tổng.
  - Ví dụ: mèo [1, 1] → [2] → 2. Chó [1], [1] không gộp được nhưng vẫn ra 2. Đếm từ có ⊕ là +, φ giữ nguyên.
- Phần này nay kể lại được gần đủ. **Không rút ra được từ trang chiếu:**
  - Bước chốt "$\phi(\bigoplus L'_\kappa)=\phi(\bigoplus L_\kappa)$, tức đúng như khi không có Combine". Cột Kết thúc dừng ở $\phi(\bigoplus L'_\kappa)$, sinh viên phải tự ghép với dòng bất biến.
  - Gọi 0 lần hay nhiều lần ứng với gì trong cột Duy trì: 0 bước hay nhiều bước.
  - Combine chỉ gộp nhóm trong cùng một tác vụ. Trang này không nói lại điều đó. Thêm nữa, chữ $G$ trùng với $G_z$ ở lec02-s02-03, là nhóm của tác vụ Reduce.

**(c) Combine phát trung bình cục bộ, cách sai (lec02-s03-06, s03-07)**
- **Ý tưởng:** mỗi tác vụ lấy trung bình phần của mình, Reduce lấy trung bình các trung bình.
- **Từng bước:** [2, 4] cho 3, [9] cho 9, rồi (3 + 9)/2 = 6 ≠ 5.
- **Vì sao sai:** trang chỉ có nhãn "chia quá sớm, mất số lượng".
- **Không rút ra được từ trang chiếu:**
  - Cơ chế trọng số: 3 thay cho *hai* số, 9 thay cho *một* số, nên phép đúng là (2·3 + 1·9)/3 = 5 (lec02-s03-07).
  - Thẻ (6, 2) rộng hơn thẻ (9, 1) để mã hóa c, nhưng không có chú thích nào nói vậy.
  - Nhánh trái của hình thực chất là "dùng REDUCE-TRUNG-BÌNH làm Combine", nhưng trang không gọi tên như vậy.
  - Câu hỏi ở lec02-s03-06 là phép tính đã có sẵn ở lec02-s02-01 (tb(tb(2, 4), 9) = 6, đáp án nhiễu 4,25 cũng lấy từ đó). Sinh viên trả lời bằng trí nhớ, không suy luận. Câu hỏi cũng không dẫn tới ý "Reduce cần biết số lượng".

**(d) Trạng thái tổng–số lượng (lec02-s03-07 → s03-09)**
- **Ý tưởng:** gửi (tổng, số phần tử) thay cho trung bình, chỉ chia ở cuối.
- **Từng bước:**
  - Map biến mỗi số a thành (a, 1), tất cả dưới khóa chung $\kappa_0$.
  - Combine cộng riêng phần tổng và riêng phần số lượng: (6, 2) và (9, 1), chưa chia.
  - Reduce cộng tiếp thành (15, 3) rồi chia: 5.
- **Vì sao đúng:** ⊕ cộng từng thành phần nên có tính kết hợp và giao hoán, đủ giả thiết của lec02-s03-04. lec02-s03-09 thử chia [2] | [4, 9] và thử bỏ Combine, đều vẫn ra (15, 3).
- **Khác (c) ở đâu:** giữ lại c và dời phép chia về cuối.
- Vì sao Map phát (a, 1) chứ không phát a: kể lại được nhờ chú thích "Combine có thể không chạy" ở lec02-s03-08.
- **Không rút ra được đầy đủ:** vì sao ở bài này Combine khác Reduce, trong khi đếm từ dùng luôn REDUCE-CỘNG làm Combine. Quy tắc "Combine phát ⊕G, Reduce phát φ(⊕L)" nằm ở lec02-s03-04. Mã giả lec02-s03-08 cho thấy hai hàm chỉ khác nhau ở phép chia. Nhưng không có câu nào nối hai điều đó thành "Reduce làm Combine được khi φ giữ nguyên".

### 3. Các công thức chính

- **lec02-s03-04**
  - Kể lại được: ⊕ gộp hai giá trị, có tính kết hợp và giao hoán (đếm từ là +); $\bigoplus L$ gộp cả danh sách; φ là bước cuối của Reduce (đếm từ giữ nguyên); $G$ là nhóm bị Combine thay bằng $\bigoplus G$; $L'_\kappa$ là các giá trị đang chờ gửi. Đẳng thức $\bigoplus L'_\kappa=\bigoplus L_\kappa$ nghĩa là gộp bớt không làm đổi tổng.
  - Còn thiếu bước chốt (xem 2(b)).
- **lec02-s03-05:** $\sum_p|\mathcal K(Z_p)|\le H\le|Z|$
  - (1) là số khóa khác nhau ở tác vụ p. Mỗi tác vụ gửi ít nhất một cặp cho mỗi khóa nó có, vì "Combine không gộp qua hai tác vụ". Cộng qua m tác vụ được cận dưới.
  - (2) là số cặp Map phát. Đây là cận trên, vì Combine phát một cặp cho một nhóm, không thêm cặp.
  - Hai số 4 và 5 khớp với lec02-s03-03. Tốt nhất là m (mỗi tác vụ một khóa), xấu nhất là $|Z|$ (không khóa nào lặp trong một tác vụ). Kể lại được.
  - **Không rút ra được:** $H$ rơi vào đâu khi Combine chạy nhiều lần. Dòng "tác vụ 1 bỏ Combine" thực ra là trường hợp "gọi 0 lần", nhưng trang không ghi như vậy.
- **lec02-s03-06:** $\mu=(2+4+9)/3$; "không Combine $H=n$, Combine $\le m$" nghĩa là mỗi số một cặp, mỗi tác vụ một cặp. Kể lại được.
- **lec02-s03-07:** $(s,c)\oplus(s',c')$ cộng riêng tổng và riêng số lượng; $\phi=s/c$ chia ở cuối; $(3+9)/2=6\ne5$ là phản ví dụ. Kể lại được. Còn thiếu lý giải vì sao ra 6 (trọng số).
- **lec02-s03-08**
  - "Combine ở mọi tác vụ: $H\le m$", "$n-1$ phép ⊕: $|X_p|-1$ ở tác vụ p, còn lại ở Reduce", "mỗi trạng thái hai số": kể lại được.
  - Tự đếm với 2, 4, 9: tác vụ 1 có 1 phép, tác vụ 2 có 0 phép, Reduce có 1 phép, tổng 2 = n − 1. Nhưng lec02-s03-09 không ghi các số này để sinh viên đối chiếu.
  - Lỗi nhỏ: tác vụ rỗng cho $|X_p|-1=-1$.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Đã làm (trang) | Mức | Còn thiếu |
|---|---|---|---|
| Đ-A. Nối dây Combine một cách duy nhất | s03-02 có thêm "Đầu ra: $Z'_p$" và dòng Đầu vào "COMBINE là REDUCE-CỘNG". s03-08 xóa "dãy rỗng", thêm "Combine ở mọi tác vụ" | Một phần (~40%) | Chưa có hàm gọi CÔNG-VIỆC-CÓ-COMBINE. Dòng 2–3 và dòng 4 vẫn là hai vòng tách nhau. s03-08 vẫn gọi CÔNG-VIỆC-MAPREDUCE kèm chú thích. Chưa đổi $G$ |
| Đ-B. Bất biến kể được trọn vẹn | Giả thiết ghi "⊕ là +, φ giữ nguyên". Bỏ chữ "sau Combine". Cột Duy trì "Bổ đề: tổng giữ". Cột Kết thúc "nhận $L'_\kappa$: $\phi(\bigoplus L'_\kappa)$" | Phần lớn (~65%), làm tốt nhất trong vòng này | Chưa có "$=\phi(\bigoplus L_\kappa)$, như không Combine". Chưa ghi ⊕ vào từng ô. Chưa hiện dần. Chưa ghi "ở mọi tác vụ Map". Chưa nói 0 lần / nhiều lần |
| Đ-C. Gộp s03-06 vào s03-07, đổi câu hỏi | s03-06 thêm động cơ "Không Combine: $H=n$; Combine: $\le m$ cặp" | Ít (~15%) | Chưa gộp trang. Câu hỏi cũ. Dấu "." lạc dòng vẫn còn dưới $\phi(6,2)=3$. Độ rộng thẻ chưa có chú thích. Chưa có trọng số. s03-07 vẫn hiện toàn bộ ngay |
| Đ-D. Neo ý tưởng, khớp ví dụ | Tiêu đề phụ s03-00 nay có "trạng thái tổng–số lượng", báo trước nửa sau | Ít (~20%) | s03-01 vẫn lệch mèo/the. Chưa có dòng Bổ đề ở s03-01. Tiêu đề phụ mới mất câu "kết hợp, giao hoán" từng được khen; chấp nhận được vì khớp kiểu từ khóa của các mạch khác |
| Đ-E. Đánh giá đủ ba mặt | Không. Riêng s03-08 có "mỗi trạng thái chỉ hai số" (bộ nhớ của bài trung bình) | Chưa làm (với Combine) | s03-05 giữ nguyên: không có thời gian, bộ nhớ, ca trung bình, hình trục số $H$. Vẫn ghi "tác vụ 1 bỏ Combine" |
| Đ-F. Bài tập cuối mạch | Không | Chưa làm | Mạch vẫn kết thúc bằng ví dụ chạy tay |
| Đ-G. Chạy tay làm lộ bất biến và chi phí | Cách chia $n-1$ phép ⊕ giữa Map và Reduce đã lên s03-08 | Ít (~20%) | s03-03 vẫn có mũi tên cắt chéo, chưa có $C$: 10 → 9. s03-09 chưa có cột bất biến (15, 3), chưa có $H$: 3 → 2 |
| Đ-H. Lưu ý cài đặt | s03-02: "Hadoop có thể không gọi, hoặc gọi ở mỗi lượt tràn ra đĩa" | Một phần (~40%) | Chưa gắn nhãn "Lưu ý cài đặt". Chưa nêu hệ quả "đầu ra Combine phải cùng dạng với đầu ra Map" (s03-08 chỉ ngầm có). Chưa giải thích "tràn ra đĩa". Chưa nhắc Spark `reduceByKey` |

**Tổng quát:**
- 6 trên 8 đề xuất đã được động tới (Đ-A, B, C, D, G, H), nhưng chưa đề xuất nào làm trọn. Hai đề xuất (Đ-E, Đ-F) chưa làm.
- Các sửa đổi một dòng chữ đều làm tốt: Đầu ra ở s03-02; ⊕, φ của đếm từ và Bổ đề ở s03-04; động cơ $H$ ở s03-06; cách chia phép ⊕ ở s03-08.
- Mọi sửa đổi cần vẽ lại hoặc thêm lượt bấm đều chưa làm: hình trục số $H$, hình trọng số, hiện dần ở s03-04, s03-05, s03-07, cột bất biến ở s03-09, trang bài tập.

---

## Nhận xét theo trang

| Trang | Điểm tốt | Vấn đề còn lại |
|---|---|---|
| lec02-s03-00 | Tiêu đề phụ báo trước cả hai nửa | — |
| lec02-s03-01 | Dải năm ô, Combine "chèn sau Map", nhãn "6 cặp còn 2", "từ phổ biến" | Câu dẫn (mèo) lệch với hình (the/a). Từ tiếng Anh lạc giữa bài dùng mèo/chó. Chưa nêu lý do được phép gộp (Bổ đề) |
| lec02-s03-02 | Có Đầu vào, Đầu ra. Chú thích "chỉ các cặp của tác vụ p". Câu về Hadoop | Thiếu hàm gọi. Hai vòng tách nhau. "Tràn ra đĩa" chưa được giải thích. Lưu ý cài đặt chưa đủ hệ quả |
| lec02-s03-03 | Bốn lớp hiện dần. Nhãn dòng mã giả. "4 cặp gửi" màu xanh lam của $H$ | Hai mũi tên cắt chéo (chó từ tác vụ 1, chim từ tác vụ 2). Chưa đối chiếu "mạch 2: mèo [1, 1]". Chưa có $C$ |
| lec02-s03-04 | Giả thiết đủ cho đếm từ. Ba cột có tên Bổ đề. Hai dòng số | Thiếu bước chốt ở cột Kết thúc. Không hiện dần. $G$ trùng $G_z$. "Hoán vị của $L_\kappa$" hơi khó hiểu vì $L'_\kappa$ nằm rải ở nhiều tác vụ |
| lec02-s03-05 | Hai cận rõ, có giả thiết "phát một cặp". Câu "không gộp qua hai tác vụ" hay | Chỉ đo $H$. Thiếu thời gian, bộ nhớ, ca trung bình. Không có trường hợp "nhiều lần". Không hiện dần |
| lec02-s03-06 | Bài toán có Đầu vào, Đầu ra. Động cơ $H$ đã lên trang | Câu hỏi lặp phép tính ở lec02-s02-01. Trang thưa, nên gộp |
| lec02-s03-07 | Hình hai nhánh "chia sớm / gửi trạng thái" mạnh nhất mạch | Mọi thứ hiện cùng lúc. Độ rộng thẻ không có chú thích. Dấu "." lạc dòng. Thiếu trọng số. Chưa gọi tên nhánh trái |
| lec02-s03-08 | Chú thích "Combine có thể không chạy". "Combine ở mọi tác vụ". Cách chia phép ⊕ | Lời gọi công việc không có tham số Combine. $|X_p|-1$ âm khi tác vụ rỗng |
| lec02-s03-09 | Hiện từng dòng. Thử cách chia khác, thử bỏ Combine. Quy về giả thiết | Không thấy bất biến (15, 3) chạy qua các dòng. Không có $H$. Không đếm phép ⊕ để đối chiếu s03-08 |

---

## Kiểm trình tự NT-DSFA-14

**Cách xếp loại:**
- Combine là **cải tiến** của đếm từ (mạch 2), đi vòng rút gọn: ý tưởng (s03-01), mã giả (s03-02), ví dụ (s03-03), độ phức tạp (s03-05).
- Phần chứng minh (s03-04) là hợp lý, vì mục tiêu học tập thứ hai ở lec02-s01-03 là "chứng minh tính đúng của hàm Combine".
- Trung bình là **thuật toán phụ**, đi vòng rút gọn: bài toán (s03-06), ý tưởng (s03-07), mã giả và độ phức tạp (s03-08), thêm ví dụ chạy tay (s03-09).
- Mạch không nêu lại ứng dụng, đúng quy tắc.

**Các chỗ lệch:**
1. **Tính chất đến sau ý tưởng, mã giả và ví dụ.** Lý do được gộp trước là Bổ đề lec02-s02-01, nhưng s03-01 không nhắc. Bổ đề chỉ xuất hiện ở s03-04, sau cả ví dụ chạy tay.
2. **Mã giả chưa có hàm gọi** (s03-02, s03-08).
   - s03-02 chỉ có chú thích "thay CHẠY-MAP".
   - s03-08 cắm Combine bằng chú thích, giống lec02-s04-03.
   - lec02-s05-02 lại gọi thẳng CHẠY-MAP-CÓ-COMBINE. Trong bài có hai cách cắm Combine khác nhau.
3. **Phần cài đặt chỉ có một câu, và đứng trước ví dụ** (câu Hadoop ở s03-02). Theo trình tự, cài đặt đi sau ví dụ và trước đánh giá. Câu đó cũng thiếu hệ quả cho người viết hàm: đầu ra Combine phải cùng dạng với đầu ra Map, và Combine không được giả định mình chạy đúng một lần.
4. **Đánh giá Combine thiếu thời gian, bộ nhớ và ca trung bình** (s03-05).
   - Vòng rút gọn vẫn đòi độ phức tạp.
   - Mạch 2 vừa dạy thời gian pha và lệch tải (lec02-s02-09, s02-10) mà mạch 3 không dùng lại.
   - Combine chính là lời giải cho lệch tải: reducer của từ phổ biến nhất nhận ≤ m giá trị thay cho $c(w^\ast)$.
5. **Câu hỏi của thuật toán phụ không dẫn tới ý tưởng** (s03-06). Câu hỏi kiểm lại một phép tính đã có ở lec02-s02-01, không đặt ra câu "thiếu thông tin gì".
6. **Không có bài tập cuối mạch.** Mạch 2, 4, 6, 7 đều có. Bài tập 02.6, 02.7, 02.9 ở mạch 9 thuộc mục 3 nhưng không thay được bài tập cuối mạch.
7. **Hiện dần chưa đều.** s03-04, s03-05, s03-07 hiện toàn bộ ngay. Riêng s03-07 gánh cùng lúc lời giải, phản ví dụ, ý tưởng và công thức.
8. Dòng độ phức tạp nằm giữa mã giả (s03-08) và ví dụ (s03-09). Với vòng rút gọn (ý tưởng, mã giả, độ phức tạp), thứ tự này **chấp nhận được**, không tính là lệch.

---

## Đề xuất (ưu tiên giảm dần)

**Ngân sách trang.**
- Phần giảng hiện có 11 + 12 + **10** + 8 + 5 + 7 + 11 + 8 = **72 trang**, đúng trần NT-DSFA-16.
- Chỉ đề xuất **một trang mới** là bài tập (Đ5). Trang đó được bù bằng cách **gộp lec02-s03-06 vào lec02-s03-07** (Đ1). Mạch giữ nguyên 10 trang.
- Mọi đề xuất còn lại là sửa trong trang.

### Đ1. Gộp lec02-s03-06 vào lec02-s03-07; câu hỏi dẫn tới trạng thái; hình có trọng số

Sửa ba chỗ "không rút ra được" của (c) và (d). Tiêu đề: "Trung bình: Combine nên phát gì?"
- **Lượt 0:**
  - Bài toán: n ≥ 1 số, chung khóa $\kappa_0$; [2, 4] | [9], μ = 5.
  - Động cơ: "Không Combine: $H=n=3$; muốn mỗi tác vụ gửi một cặp, $H\le m=2$."
  - Câu hỏi mới: "Tác vụ 1 gửi 3, tác vụ 2 gửi 9. Reduce cần biết thêm gì để ra 5? (A) không cần gì (B) mỗi số đại diện cho mấy phần tử (C) số lớn nhất mỗi tác vụ."
- **Bấm 1:** nhánh trái của hình, nhãn mới "dùng REDUCE-TRUNG-BÌNH làm Combine: chia quá sớm". (3 + 9)/2 = 6 ≠ 5. Dòng nhỏ: "tb không kết hợp (lec02-s02-01)".
- **Bấm 2:** "Lời giải: (B)".
  - Dưới thẻ 3 ghi "thay 2 số", dưới thẻ 9 ghi "thay 1 số".
  - Phép cân: (2·3 + 1·9)/3 = 5.
  - Bỏ cách mã hóa bằng độ rộng thẻ. Thay bằng chấm tròn dưới thẻ: (6, 2) có hai chấm, (9, 1) có một chấm. Chú thích "số chấm = c".
- **Bấm 3:** nhánh phải (6, 2), (9, 1) → (15, 3) → 5, cùng công thức ⊕ và φ ở cột phải.
- **Bấm 4:** "Combine phát ⊕, chưa chia; Reduce phát φ(⊕L). Reduce làm Combine được khi φ giữ nguyên, như đếm từ; ở đây φ chia nên không được."
- Xóa dấu "." lạc dòng. Chuyển dòng "(2, 1) ⊕ (4, 1) = (6, 2)" vào trong hình để giải phóng cột phải.

### Đ2. Làm khớp và neo lec02-s03-01

- Đổi hình sang từ tiếng Việt, khớp câu dẫn: một tác vụ phát theo thứ tự (và, 1), (và, 1), (là, 1), (và, 1), (và, 1), (là, 1), rồi Combine ra (và, 4), (là, 2), "6 cặp còn 2".
- Câu dẫn: "Văn bản thật lặp từ phổ biến: tác vụ gửi (và, 1) bốn lần."
- Thêm một dòng dưới định nghĩa: "Được phép nhờ Bổ đề (lec02-s02-01): ⊕ kết hợp, giao hoán, gộp theo nhóm nào tổng cũng như nhau." Dòng này sửa lệch trình tự số 1.

### Đ3. Hoàn tất bất biến (lec02-s03-04)

- Cột Kết thúc: "nhận $L'_\kappa$: $\phi(\bigoplus L'_\kappa)=\phi(\bigoplus L_\kappa)$ = kết quả khi không Combine."
- Cột Duy trì: "Combine thay nhóm M **cùng tác vụ** bằng ⊕M; Bổ đề: ⊕ không đổi. Gọi 0 lần hay nhiều lần chỉ đổi số bước."
- Đổi "nhóm G" thành "nhóm M" cho khớp $M_\kappa$ ở s03-02 và tránh trùng $G_z$.
- Ghi ⊕ vào từng ô để bất biến hiện ra thành số: mèo "[1, 1] (⊕ = 2)" → "[2] (⊕ = 2)" → 2.
- Hiện dần ba cột qua ba lượt bấm.
- Khởi tạo: thay "hoán vị của $L_\kappa$" bằng "chưa gộp: đúng các giá trị của $L_\kappa$, rải ở các tác vụ".

### Đ4. Đánh giá đủ ba mặt và giải thích "0, 1, nhiều lần" (lec02-s03-05)

- **Thay dòng "tác vụ 1 bỏ Combine" bằng hình trục số $H$** cho tác vụ 6 cặp của Đ2:
  - Vạch 2 = $|\mathcal K|$, nhãn "Combine một lần trên cả tác vụ".
  - Vạch 4, nhãn "bộ đệm 3 cặp, tràn hai lần: (và, 2), (là, 1) | (và, 2), (là, 1)".
  - Vạch 6 = $|Z|$, nhãn "Combine 0 lần".
  - Chú thích: "bộ đệm Map đầy thì ghi ra đĩa (tràn); Combine chạy trên từng lượt tràn".
  - Hình này trả lời cùng lúc câu hỏi "tràn ra đĩa là gì" và câu hỏi "$H$ rơi vào đâu giữa hai cận".
- Giữ hàng ví dụ $d_1$, $d_2$ dưới dạng một dòng: "4 (Combine đủ), 5 (tác vụ 1 Combine 0 lần)". Hai đầu trục số mang nhãn tốt nhất ($m$) và xấu nhất ($|Z|$).
- Thêm ba dòng, hiện theo lượt bấm:
  - **Thời gian:** "Map làm thêm $|Z_p|-|\mathcal K(Z_p)|$ phép cộng, song song trên m máy. Reducer của từ nhiều nhất nhận ≤ m giá trị thay cho $c(w^\ast)$, Reduce ≤ $(m-1)\tau$: hết lệch tải ở lec02-s02-10."
  - **Bộ nhớ:** "mỗi tác vụ giữ một tổng tạm cho mỗi khóa trong bộ đệm."
  - **Trung bình:** "văn bản thật lặp từ phổ biến nên $H$ gần cận dưới (6 → 2 ở trang 1)."

### Đ5. Trang mới lec02-s03-10: Bài tập cuối mạch (dùng trang Đ1 giải phóng)

- **Câu hỏi:** "Điểm trung bình theo lớp. Map nhận (lớp, điểm). Tác vụ 1: (A, 8), (B, 6), (A, 6); tác vụ 2: (A, 7), (B, 9). Nêu Map, Combine, Reduce; chạy tay; tính $H$ khi không có và khi có Combine."
- **Lời giải, hiện dần:**
  - Map phát (lớp, (điểm, 1)).
  - Combine: tác vụ 1 ra (A, (14, 2)), (B, (6, 1)); tác vụ 2 ra (A, (7, 1)), (B, (9, 1)).
  - Reduce: A (21, 3) → 7; B (15, 2) → 7,5.
  - $H$: 5 → 4, bằng cận dưới $\sum_p|\mathcal K(Z_p)|=2+2$.
- **Vì sao bài này:** nó ghép cả hai nửa của mạch, khóa theo nhóm (nửa đếm từ) và trạng thái gộp (nửa trung bình), và dùng lại cận ở s03-05.
- Dòng cuối dẫn sang Bài tập 02.6 (số lớn nhất, lec02-s09-01) và phương sai (lec02-s08-05).

### Đ6. Nối dây Combine và lưu ý cài đặt (lec02-s03-02, lec02-s03-08)

- **s03-02:**
  - Thêm hàm gọi: "CÔNG-VIỆC-CÓ-COMBINE(X, MAP, COMBINE, REDUCE, m, r, h): như CÔNG-VIỆC-MAPREDUCE (lec02-s02-03), dòng 3 gọi CHẠY-MAP-CÓ-COMBINE".
  - Gộp thành một vòng: "2 $Z'_p$ ← dãy rỗng; 3 với mỗi khóa κ của $Z_p$: 4 $M_\kappa$ ← giá trị của κ trong $Z_p$; 5 nối COMBINE(κ, $M_\kappa$) vào $Z'_p$; 6 trả $Z'_p$".
  - Gộp hai câu cuối thành: "**Lưu ý cài đặt:** Hadoop gọi Combine trên mỗi lượt tràn bộ đệm (nhiều lần) hoặc bỏ qua (0 lần), nên đầu ra Combine phải cùng dạng với đầu ra Map; Spark `reduceByKey` tự gộp phía Map."
- **s03-08:**
  - Lời gọi thành "CÔNG-VIỆC-CÓ-COMBINE(X, MAP-TRẠNG-THÁI, COMBINE-TRẠNG-THÁI, REDUCE-TRUNG-BÌNH, m, r, h)".
  - Sửa "$|X_p|-1$ ở mỗi tác vụ khác rỗng".

### Đ7. Chạy tay làm lộ chi phí và bất biến (lec02-s03-03, lec02-s03-09)

- **s03-03:**
  - Các mũi tên tới tác vụ Reduce 0 vẽ nét liền, tới tác vụ Reduce 1 vẽ nét đứt, để hai đường cắt nhau vẫn đọc được. Không dùng xanh lam, vì màu đó dành cho $H$.
  - Ghi mờ "mạch 2: mèo [1, 1]" cạnh ô "mèo: [2]".
  - Ở bấm 4, thêm "$C=I+H$: 10 → 9 (lec02-s02-08)".
- **s03-09:**
  - Thêm cột "⊕ mọi giá trị chờ gửi", ghi (15, 3) ở mọi dòng từ sau Map. Đây là bất biến của s03-04 hiện ra bằng số.
  - Thêm cột "phép ⊕": 0, 0, 1, 0, 1, tổng 2 = n − 1, khớp s03-08.
  - Dòng Reduce ghi "$H$ = 2 (không Combine: 3)". Ở bấm 7 thêm "$H$ = 2".

---

## Chấm điểm

**Phần đã tiến bộ:**
- s03-04 nay kể lại được gần trọn vẹn.
- Động cơ của bài trung bình đã lên s03-06.
- Cách chia phép ⊕ và điều kiện "Combine ở mọi tác vụ" đã rõ ở s03-08.

**Vì sao ba tiêu chí có điều kiện vẫn dưới 9:**
- Mục Kể lại vẫn còn chỗ "không rút ra được từ trang chiếu" ở lec02-s03-01 (lệch ví dụ, "tràn ra đĩa"), lec02-s03-04 (bước chốt), lec02-s03-05 (nhiều lần, thời gian) và lec02-s03-07 (trọng số, Combine ≠ Reduce).
- Ý 3 chưa đủ ở lec02-s03-05 và lec02-s03-07.

**Các tiêu chí còn lại:** trực quan hóa không đổi, vì không có hình mới và ba trang vẫn hiện toàn bộ ngay. Mạch vẫn thiếu bài tập cuối mạch và đánh giá ba mặt.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,0 |
