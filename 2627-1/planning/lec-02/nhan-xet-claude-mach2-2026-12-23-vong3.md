# Nhận xét của Claude CLI (thay Codex): mạch 2 "Đếm từ bằng MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 12 trang (lec02-s02-00, lec02-s02-01, lec02-s02-02, lec02-s02-03, lec02-s02-04, lec02-s02-05, lec02-s02-06, lec02-s02-07, lec02-s02-08, lec02-s02-09, lec02-s02-10, lec02-s02-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm từ bằng MapReduce" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec02-s02-00, lec02-s02-01, lec02-s02-02, lec02-s02-03, lec02-s02-04, lec02-s02-05, lec02-s02-06, lec02-s02-07, lec02-s02-08, lec02-s02-09, lec02-s02-10, lec02-s02-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa (vòng 3): Mạch 2 "Đếm từ bằng MapReduce" (lec02-s02-00 … lec02-s02-11)

## Kết luận nhanh

Tôi đã đọc 12 ảnh theo thứ tự, đối chiếu với `mach.md`, với nhận xét lần trước và với các mạch khác. Lần này mặt trang **có thay đổi thật**, khác vòng trước.

**Đã sửa:**
- chú thích rào chắn giữa hai pha và chú thích "thứ tự đến tùy ý" trong mã giả;
- "mỗi vị trí một cặp" và "mỗi từ có mặt" ở trang tính đúng;
- công thức tổng quát $\sum_w(c(w)-1)=\sum_i\ell_i-|\mathcal W|$;
- trung bình đúng bằng 5;
- $n=16$ trên tiêu đề, kèm cận $\ge(2\sqrt n-2)\tau$;
- nhãn "xấu nhất" cho lệch tải;
- dấu chấm rơi dòng;
- thuật ngữ thống nhất: "chưa cộng / không cộng tại máy / cộng tại máy" thay cho "Combine".

Nhờ vậy sinh viên đã **kể lại trọn được thuật toán chính** chỉ từ mặt trang.

**Chưa sửa:**
- Bổ đề vẫn không có chứng minh (s02-01).
- κ₂, κ₃ vẫn còn (s02-02).
- Trang cài đặt (s02-06) vẫn chỉ ba dòng.
- Chưa có một bất biến chung (s02-07).
- Đánh giá và cải tiến vẫn trộn trên s02-09 và s02-10.
- Bài tập vẫn lộ lời giải và chưa có mã bài tập (s02-11).
- Chưa có bộ nhớ, chưa có trường hợp tốt nhất.

Tóm lại, những sửa đổi đã làm đều làm tốt và gọn, nhưng hầu hết là sửa câu chữ. Các thay đổi về cấu trúc thì chưa đụng tới.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt 12 trang, cùng những gì mạch 1 đã dạy: $c(w)=\sum_i c_i(w)$; ví dụ $d_1$ = "mèo chó mèo", $d_2$ = "chó chim"; $C=I+H$; "hàm băm: cùng khóa, cùng thùng"; "đọc thêm bản sao: đếm trùng".)*

### 1. Ý đồ của phần này

Ở mạch 1, hai lần "chó" nằm ở hai máy nên không máy nào tự tính được $c(\text{chó})=2$. Phần này chỉ cách MapReduce tính mọi $c(w)$:
- Map phát một cặp (từ, 1) cho mỗi lần gặp từ.
- Hệ thống dùng hàm $h$ gom các cặp cùng từ về một chỗ.
- Reduce cộng các số 1 đó.

Thứ tự trình bày như sau:
1. vì sao cộng theo thứ tự nào cũng đúng (s02-01);
2. mô hình (s02-02);
3. mã giả và chạy tay (s02-03 … s02-05);
4. cài đặt (s02-06);
5. tính đúng (s02-07);
6. chi phí truyền thông $C=10$ (s02-08);
7. thời gian từng pha và mức tăng tốc, cách "cộng tại máy" rút ngắn thời gian, và lệch tải (s02-09, s02-10);
8. bài tập (s02-11).

Ý đồ chung kể lại được. Chỗ còn vướng: hình đầu tiên của mạch (s02-01) vẽ "mỗi máy cộng trước phần của mình" (3, 7, 14). Đó là cải tiến ở cuối mạch, không phải thuật toán chính, nên lúc đầu sinh viên dễ tưởng thuật toán chính cộng tại máy. Phải đến s02-04 ("Map … chưa cộng") mới gỡ được.

### 2. Các phương pháp và thuật toán

**a) Gộp theo thứ tự bất kỳ (Bổ đề, s02-01)**
- *Ý tưởng:* nếu phép gộp vừa kết hợp vừa giao hoán và mỗi số chỉ góp một lần, thì gộp theo thứ tự nào, đặt ngoặc kiểu nào cũng ra cùng kết quả.
- *Từng bước theo hình:*
  - Ba máy giữ (2, 1), (4, 3), (9, 5) và cộng ra 3, 7, 14.
  - Đổi chỗ ba tổng này hay đổi cách đặt ngoặc đều ra 24.
  - Nếu số 2 bị đếm hai lần (do đọc bản sao) thì ra 26, sai.
  - Phép trung bình không kết hợp: hai cách gộp ra 6 và 4,25, trong khi trung bình đúng là 5.
- *Vì sao cần:* s02-04 nói Reduce cộng các số theo thứ tự chúng đến, "nhờ Bổ đề".
- **Không rút ra được từ trang chiếu (s02-01):**
  - Vì sao chỉ hai tính chất (1), (2) đã đủ cho *mọi* thứ tự: trang không có chứng minh.
  - Sáu số 2, 1, 4, 3, 9, 5 là gì trong bài đếm từ, nơi mọi giá trị đều là 1. Đến s02-09 mới có nhãn "một khóa".
  - "= 24" đặt sát vòng tròn 14 nên đọc thành "14 = 24".

**b) Map, nhóm theo khóa, Reduce (s02-02)**
- *Ý tưởng:* tách cách đếm trên một máy (tách từ, sắp xếp, đếm) thành ba pha. Người viết Map và Reduce, hệ thống lo phần nhóm.
- *Từng bước:* hai tác vụ Map mỗi bên phát một (chó, 1). Hàm $h$ đưa cùng khóa tới cùng đích, nên tác vụ Reduce 1 nhận chó: [1, 1].
- *Khác cách một máy:* bước "sắp xếp" được thay bằng gửi theo $h$, và các máy chạy song song.
- κ₂, κ₃ đoán được là "khóa khác", nhưng sinh viên không nối được chúng với mèo, chim ở s02-05.

**c) CÔNG-VIỆC-MAPREDUCE với MAP-ĐẾM-TỪ và REDUCE-CỘNG (s02-03, s02-04, chạy tay ở s02-05)**
- *Từng bước:*
  1. Chia các văn bản thành $m$ đoạn liền nhau, mỗi văn bản thuộc đúng một đoạn.
  2. Các tác vụ Map chạy song song. Mỗi tác vụ duyệt từng vị trí trong văn bản và phát (từ, 1), chưa cộng gì.
  3. **Chờ mọi Map xong**, hệ thống gửi mỗi cặp tới tác vụ Reduce $h(\text{từ})$. Ở đó các số 1 cùng từ được xếp vào một danh sách, **theo thứ tự đến tùy ý**.
  4. Mỗi tác vụ Reduce gọi REDUCE-CỘNG một lần cho mỗi từ nó giữ: lấy phần tử đầu rồi cộng dần các phần tử còn lại.
  5. Nối các kết quả lại.
- *Vì sao đúng:* thứ tự đến không quan trọng nhờ Bổ đề. Từ không xuất hiện thì không có nhóm, nên không có cặp đầu ra.
- *Chạy tay (s02-05):* 5 cặp; mèo và chim về Reduce 0, chó về Reduce 1; 3 lần gọi ra (mèo, 2), (chim, 1), (chó, 2).
- **Kể lại đầy đủ được.** Vòng trước còn hai câu hỏi ("có chờ mọi Map xong không?", "thứ tự bất kỳ nằm ở đâu?"). Lần này cả hai đã có câu trả lời trên trang.
- Vướng nhỏ: chữ "vị trí" mang hai nghĩa. Ở CHIA-ĐẦU-VÀO (s02-03), "vị trí của X" là văn bản. Ở MAP-ĐẾM-TỪ (s02-04) và s02-07, "vị trí" là lần xuất hiện của từ.

**d) Thời gian pha của thuật toán chính (s02-09)**
- *Ý tưởng:* mỗi phép cộng tốn τ; một pha xong khi máy chậm nhất xong; thời gian $T_P$ là tổng thời gian các pha.
- *Từng bước:*
  - Một máy cộng 6 số mất 5τ.
  - Không cộng tại máy thì một reducer vẫn phải cộng 6 số, "vẫn 5τ". Thêm máy không giúp gì cho một khóa.
- **Không rút ra được từ trang chiếu (s02-09):**
  - Bốn thanh 1, 1, 1, 5 s có nhãn "bốn máy", nhưng không rõ là máy làm gì trong bài đếm từ.
  - Mô hình có bỏ qua thời gian truyền qua mạng không: trang không nói.
  - $P$ là số máy (đoán được từ $S_3$), nhưng trang không định nghĩa, trong khi mạch đang dùng $m$, $r$.

**e) Cải tiến "cộng tại máy" (s02-09 dưới, s02-10)**
- *Ý tưởng:* mỗi máy cộng trước phần của mình, rồi một máy chỉ cộng $P$ tổng.
- *Từng bước:*
  - Ba máy song song tính 2+1, 4+3, 9+5, mất 1τ.
  - Một máy cộng 3, 7, 14 thành 10 rồi 24, mất 2τ.
  - Tổng $T_3=3\tau$, mức tăng tốc $S_3=5/3$.
- *Vì sao đúng:* nhãn "đúng nhờ đổi nhóm" nối về s02-01.
- *Khác thuật toán chính:* reducer nhận $P$ tổng thay vì mọi số 1.
- **Không rút ra được từ trang chiếu (s02-09, s02-10):**
  - Ai làm phép cộng tại máy: MAP-ĐẾM-TỪ được sửa thế nào? Không có mã giả, cũng không chỉ tới mạch 3.
  - Trên ví dụ $d_1$, cách này nghĩa là gì (mèo: 1 + 1 = 2 ngay tại máy 1)?

**f) Lệch tải (s02-10)**
- *Kể lại được:* reducer của từ xuất hiện nhiều nhất phải tự cộng $c(w^\ast)-1$ lần, nên thêm máy không làm pha Reduce ngắn đi.
- **Không rút ra được từ trang chiếu (s02-10):**
  - "Xấu nhất" so với trường hợp nào: không có trường hợp tốt nhất.
  - Không có số liệu ví dụ.
  - Câu "xấu nhất: không cộng tại máy" có thể đọc là "trường hợp xấu nhất chính là không cộng tại máy".

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| (1) kết hợp, (2) giao hoán (s02-01) | (1): gộp cặp đầu trước hay cặp sau trước đều như nhau. (2): đổi chỗ hai số không đổi kết quả. | Vì sao (1) và (2) cho ra *mọi* thứ tự (s02-01). |
| Bổ đề, "mỗi số góp một lần" (s02-01) | Điều kiện này loại trường hợp đọc bản sao hai lần, ứng với ô "bản sao: 26". | Không còn. |
| tb: 6; 4,25; đúng 5 (s02-01) | Lấy trung bình hai lần thì kết quả phụ thuộc cách gộp và khác giá trị đúng. | Hệ quả không được nói ("nên Reduce không được gộp trung bình từng phần"), nhưng đoán được. |
| $h(\kappa)$ (s02-02) | Nhận khóa, trả số hiệu tác vụ Reduce. | Giá trị của $h$ trong ví dụ chỉ đọc được qua mũi tên chéo ở s02-05. |
| $I=\sum_i\ell_i$, $H=\sum_i\ell_i$, $C=10$ (s02-08) | $I$: mỗi từ được đọc một lần. $H$: mỗi lần xuất hiện gửi một cặp, vì Map phát một cặp mỗi lần gặp $w$ (s02-04). | Không còn. Đơn vị "từ" đã ghi. |
| $\sum_w(c(w)-1)=\sum_i\ell_i-\lvert\mathcal W\rvert=2$ (s02-08) | Danh sách $c(w)$ số cần $c(w)-1$ phép cộng; cộng qua mọi từ: 5 lần xuất hiện trừ 3 từ khác nhau. | Không còn. Có thể ghi thêm mèo 1, chó 1, chim 0. |
| $S_P=T_1/T_P$; $T_1=5\tau$, $T_3=3\tau$ (s02-09) | Nhanh gấp mấy lần một máy. | Định nghĩa $P$; mô hình có bỏ qua mạng không (s02-09). |
| $T_P=(n/P-1+P-1)\tau\ge(2\sqrt n-2)\tau$ (s02-10) | (1): mỗi máy cộng $n/P$ số của mình. (2): một máy cộng $P$ tổng. Ô 6 ở $P=4$ được đóng khung. | **Vì sao có dấu $\ge$ và vì sao cực tiểu khi hai pha bằng nhau: không rút ra được từ trang chiếu (s02-10).** Ở đây $n$ là 16 số của một khóa, nhưng ở s02-04 $n$ là số văn bản. Không nối được với ví dụ 6 số của s02-09 (lẽ ra kiểm được: $n=6$, $P=3$ cho $(1+2)\tau=3\tau$). |
| Reduce $\ge(c(w^\ast)-1)\tau$ (s02-10) | Reducer của từ nhiều nhất tự cộng hết. | Không có số liệu ví dụ, không có trường hợp tốt nhất (s02-10). |
| $C=2n$ (s02-11) | Mỗi bản ghi được đọc một lần và gửi một cặp. | θ là phép gì; đầu ra của ví dụ là gì (s02-11). |

**Tóm lại, các chỗ không rút ra được, xếp theo mức cần sửa:**
1. Chứng minh Bổ đề (s02-01).
2. Vì sao $T_P$ nhỏ nhất ở $P=\sqrt n$, và $n$ mang hai nghĩa (s02-10).
3. Cộng tại máy chạy ở đâu và bằng mã giả nào (s02-09, s02-10).
4. Sáu số của s02-01 là gì trong bài đếm từ; bốn thanh 1, 1, 1, 5 s (s02-09).

---

## Đề xuất lần trước: đã làm đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Chất lượng |
|---|---|---|---|
| Chứng minh Bổ đề hai dòng | s02-01 | Chưa làm | Bổ đề có thêm giả thiết "mỗi số góp một lần", nối tốt với ô bản sao, nhưng vẫn không có chứng minh. |
| Ghi (1)/(2) trên các dấu "=", hình hiện dần ba lượt | s02-01 | Chưa làm | Không có lượt bấm nào. |
| Nhãn "sáu số hạng của một khóa"; tách "Reduce dùng" | s02-01 | Một phần | Nhãn "một khóa, 6 số" xuất hiện ở s02-09, nhưng s02-01 chưa có. |
| Ghi giá trị đúng 5 | s02-01 | **Đã làm** | Tốt: dòng $\tfrac{2+4+9}{3}=5$ ngay dưới 6 và 4,25. |
| κ₂, κ₃ → mèo, chim; nhãn giá trị $h$ | s02-02 | Chưa làm | — |
| Chú thích "chờ mọi Map xong", "thứ tự đến tùy ý" | s02-03, s02-04 | **Đã làm** | Tốt: đặt đúng dòng; thêm câu "Reduce cộng $L_w$ theo thứ tự đến, nhờ Bổ đề". |
| "▷ dòng 2–3 chạy \|L\| − 1 lần" | s02-04 | Chưa làm | — |
| Tên hàm trên các cột, $h$ trên mũi tên, "5 cặp = $H$" | s02-05 | Chưa làm | Mũi tên chéo vẫn khó theo dõi. |
| Viết lại ba ý cài đặt, hình Hadoop Streaming, bộ nhớ | s02-06 | Chưa làm | Vẫn ba dòng và hai phần ba trang trống. |
| Sửa "mỗi từ một cặp"; kết luận "mỗi từ có mặt" | s02-07 | **Đã làm** | Tốt: hai nghĩa của "từ" đã tách. |
| Một bất biến chung; cột ví dụ chó | s02-07 | Chưa làm | Cột "Bất biến" vẫn ghi điều đạt được sau từng bước. |
| Công thức $\sum_w(c(w)-1)$; đơn vị của $I$; "lần xuất hiện" | s02-08 | **Đã làm** | Tốt, đầy đủ. |
| Nối Mệnh đề với mã giả; tốt nhất = xấu nhất; bộ nhớ | s02-08 | Chưa làm | — |
| Tách đánh giá (s02-09) và cải tiến (s02-10) | s02-09, s02-10 | Chưa làm | Có thêm nhãn "bốn máy", "một khóa", "đúng nhờ đổi nhóm". |
| Sửa dấu "." rơi dòng | s02-09 | **Đã làm** | — |
| Thống nhất thuật ngữ cộng tại máy | s02-04, s02-09, s02-10 | **Phần lớn** | Tốt. Còn "tổng bộ phận" (s02-00, s02-01) và "gộp tại máy" (s02-11). |
| Ghi $n=16$, đổi ký hiệu $n$, chứng minh cực tiểu, đồ thị | s02-10 | Một phần | Có $n=16$, có cận $\ge(2\sqrt n-2)\tau$, ô 6 đóng khung, nhãn "xấu nhất". Chưa đổi ký hiệu, chưa có lý do cho cận, chưa có đồ thị. |
| Chuyển "= 24" khỏi chỗ sát vòng tròn 14 | s02-01 | Chưa làm | — |
| Mã "Bài tập 02.1", giấu lời giải, câu (b), làm rõ θ | s02-11 | Chưa làm | — |
| Thêm từ khóa "tính đúng", "chi phí truyền thông" | s02-00 | Chưa làm | — |

**Tỷ lệ thực hiện:** khoảng 6 mục làm trọn và 4 mục làm một phần, trên 20 mục. Những mục đã làm đều đúng chỗ và đủ để lấp các lỗ hổng khi kể lại thuật toán chính. Các mục cấu trúc thì còn nguyên: chứng minh, bất biến, tách đánh giá khỏi cải tiến, trang cài đặt, bài tập.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-08, s01-11) | Đúng: mạch 2 không nhắc lại ứng dụng. |
| Tính chất của bài toán, có chứng minh | s02-01 | **Lệch:** Bổ đề không có chứng minh, dù chứng minh ngắn. Hình minh họa tổng bộ phận (cải tiến) chứ không minh họa điều Reduce cần. "Reduce dùng" nhắc tới Reduce trước khi Reduce được giới thiệu. |
| Ý tưởng | s02-02 | Đạt. κ₂, κ₃ làm mất liên kết với ví dụ. |
| Mã giả đủ hàm con, có tên, gọi lại | s02-03, s02-04 | Đạt, và tốt hơn vòng trước: có rào chắn giữa hai pha, có thứ tự đến tùy ý. Còn "vị trí" hai nghĩa. Mục "Đầu vào" không liệt kê MAP, REDUCE. |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | Đạt: 5 lượt bấm, có câu hỏi, có cột "dòng 1 / 2–3 / 4 / 5–6". Dòng lời giải sát chân trang. |
| Cài đặt, không có mã | s02-06 | Đạt về hình thức; nội dung quá mỏng. |
| Bất biến và cách giữ | s02-07 | **Lệch:** không có một mệnh đề được giữ suốt quá trình. Các mạch sau (s04-05, s08-03) lại dùng dạng "Bất biến: …" chuẩn; mạch 2 là chỗ đầu tiên nên đặt khuôn mẫu này. |
| Thời gian, bộ nhớ | s02-08, s02-09 | **Lệch:** có số phép cộng và thời gian pha; **không có bộ nhớ**. |
| Tốt nhất, xấu nhất, trung bình | s02-10 | **Lệch:** chỉ có xấu nhất (lệch tải), lại đặt trên trang cải tiến. Không có tốt nhất, không có trung bình. Không nói $I$, $H$ như nhau với mọi đầu vào. |
| Cải tiến, vòng rút gọn (ý tưởng, mã giả, độ phức tạp) | s02-09 dưới, s02-10 | **Lệch:** ý tưởng (dải "cộng tại máy") nằm lẫn trong trang đánh giá; **không có mã giả**, cũng không chỉ tới CHẠY-MAP-CÓ-COMBINE ở s03-02; độ phức tạp ở s02-10 bị trộn với lệch tải. |
| Bài tập cuối mạch | s02-11 | Có, nhưng lời giải hiện ngay, không có mã 02.1 (s08-06 ghi mục 2 là 02.1), chỉ luyện lại $C$ của s02-08, không luyện phần thời gian. |

---

## Vấn đề và đề xuất theo trang

Xếp theo ưu tiên. Mục có dấu **[mới]** là điều các lần trước chưa nêu.

### Ưu tiên 1: những chỗ sinh viên chưa tự kể lại được

**lec02-s02-01: chứng minh Bổ đề và vai trò của hình**
- **Thêm chứng minh ba dòng ngay dưới Bổ đề:**
  - "(1) cho phép bỏ ngoặc."
  - "(1), (2), (1) đổi chỗ hai số kề: $x\oplus y\oplus z = x\oplus z\oplus y$."
  - "Mọi thứ tự đạt được bằng các lần đổi chỗ kề (như sắp xếp nổi bọt), nên mọi cách gộp như nhau."
- **Lấy chỗ cho chứng minh** bằng cách thu khối trung bình (ba dòng công thức lớn) về một dòng: "tb không kết hợp: 6 ≠ 4,25; đúng là 5 (mạch 3 sửa bằng (tổng, số lượng))".
  - **[mới]** s03-06 hỏi đúng ba giá trị 5 / 6 / 4,25 trên cùng bộ số. s02-01 hiện đã lộ cả ba. Nếu giữ thì nên ghi rõ đây là chỗ gieo trước cho mạch 3; nếu không, dòng rút gọn trên là đủ.
- **Đổi nhãn hai ô để thấy hai vai trò:**
  - ô "đổi chỗ kề": "Reduce nhận [1, 1] theo thứ tự đến (s02-04)";
  - ô "đổi nhóm": "cộng tại máy (s02-10)".
- **Đổi tiêu đề và nhãn số:** tiêu đề thành "Phép cộng gộp theo thứ tự bất kỳ"; nhãn trên ba máy: "sáu giá trị cùng một khóa".
- **Dàn trang:** bỏ "= 24" khỏi chỗ sát vòng tròn 14; đặt một ngoặc nhọn dưới ba vòng tròn, ghi "3 + 7 + 14 = 24".
- **Hiện dần ba lượt:** ba máy → ba tổng → ba ô tính chất.

**lec02-s02-09 và lec02-s02-10: tách đánh giá khỏi cải tiến (vẫn 2 trang)**
- **s02-09, "Thời gian pha: đếm từ"** (đánh giá thuật toán chính):
  - Giữ dải "một máy" và dải "không cộng tại máy".
  - Đổi nhãn bốn thanh thành "bốn tác vụ Reduce"; thanh 5 s ghi "giữ từ phổ biến". Bốn thanh khi đó trở thành hình của lệch tải.
  - Chuyển *Nhận xét lệch tải* từ s02-10 sang đây, ghi rõ ba trường hợp:
    - **Xấu nhất:** một từ chiếm phần lớn văn bản. **[mới]** Ví dụ số, nối với "1 000 máy" ở s01-05: "10⁶ lần xuất hiện một từ: pha Reduce ≥ (10⁶ − 1)τ dù có 1 000 máy."
    - **Tốt nhất:** mọi từ khác nhau, reducer không cộng lần nào.
    - **Trung bình:** một câu "phân bố từ thực tế lệch: vài từ rất phổ biến".
  - Ghi "mô hình chỉ đếm phép cộng; truyền qua mạng đã tính trong $C$ (s02-08)" và "$P$: số máy".
- **s02-10, "Cải tiến: cộng tại máy"** (vòng rút gọn):
  1. *Ý tưởng:* dải ba thanh 2+1, 4+3, 9+5 → 10, 24, chuyển từ s02-09 sang, giữ nhãn "đúng nhờ đổi nhóm".
  2. *Mã giả một dòng:* "CHẠY-MAP rồi REDUCE-CỘNG từng khóa trong $Z_p$; đầy đủ: CHẠY-MAP-CÓ-COMBINE (s03-02)". **[mới]** Ghi thêm "trên $d_1$: mèo [1, 1] → (mèo, 2) ngay tại máy 1" để nối với ví dụ.
  3. *Độ phức tạp:* công thức $T_P$. Đổi $n$ thành $\nu$ ("$\nu$ giá trị của một khóa"), vì $n$ đã là số văn bản (s02-04). **[mới]** Thêm một dòng kiểm tra: "$\nu=6$, $P=3$: $(1+2)\tau=3\tau=T_3$ của s02-09", để công thức nối với hình trước.
  4. *Lý do của dấu ≥:* $\nu/P+P-2\sqrt\nu=\big(\sqrt{\nu/P}-\sqrt P\big)^2\ge0$, bằng khi $P=\sqrt\nu=4$. Thay câu "Trực quan" hiện tại bằng dòng này.
  5. *Tùy chọn:* thay bảng bằng đồ thị chữ U, cùng diện tích:
     - trục hoành $P$ = 1, 2, 4, 8, 16;
     - đường Map đi xuống 15 → 0, đường Reduce đi lên 0 → 15;
     - đường tổng 15, 8, 6, 8, 15, đáy khoanh ở $P=4$;
     - đường ngang 15 cho "không cộng tại máy" (mọi giá trị của khóa về một reducer);
     - mỗi đường hiện ở một lượt bấm.

**lec02-s02-02: κ₂, κ₃ → mèo, chim**
- Sửa ba chỗ chữ. Thêm nhãn dưới vòng tròn $h$: "$h$(mèo) = $h$(chim) = 0, $h$(chó) = 1".
- **[mới]** Chữ "chó $L_\kappa$" bị viền hộp cắt mất chỉ số dưới. Đổi thành "$L_{\text{chó}}$ = [1, 1]" và nới hộp.

### Ưu tiên 2: tính đúng, chi phí, cài đặt

**lec02-s02-07**
- Thêm dòng **Bất biến** trên bảng: "Từ sau chạy Map, số giá trị 1 mang khóa $w$ (trong các $Z_p$, rồi trong $L_w$) luôn bằng $c(w)$." Câu này chính là khuôn mẫu mà s04-05 và s08-03 sẽ dùng lại.
- Đổi cột "Bất biến" thành "Vì sao giữ" và thêm cột "Ví dụ chó": 2 cặp → $L$ = [1, 1] → 1 lần gọi → 2. Trang còn trống một phần ba phía trên, đủ chỗ.

**lec02-s02-08**
- Gộp hai công thức thành "$I=H=\sum_i\ell_i$" và gộp ba dòng số thành "$I=3+2=5$, $H=5$, $C=10$". Như vậy được hai dòng trống.
- Dùng hai dòng đó cho:
  - "**Tốt nhất = xấu nhất:** $I$, $H$ chỉ phụ thuộc $\sum\ell_i$; MAP-ĐẾM-TỪ dòng 2 phát đúng một cặp mỗi vị trí."
  - "**Bộ nhớ:** reducer cộng dần trên dòng đã sắp giữ một biến tổng (s02-06); giữ cả $L_w$ thì cần $c(w)$ số."
- Ghi "mèo 1, chó 1, chim 0" cạnh "= 2".

**lec02-s02-06**
- Viết lại ý đầu: "$Z_p$ phải là dãy: nếu là tập, hai (mèo, 1) của $d_1$ chập làm một, ra $c$(mèo) = 1, sai."
- Ý thứ hai: "mọi máy dùng cùng một $h$".
- Thêm hình vào nửa trang trống:
  - cột dòng đã sắp "chim 1 | chó 1 | chó 1 | mèo 1 | mèo 1";
  - vạch đậm ở chỗ khóa đổi;
  - nhãn "một biến tổng, phát khi khóa đổi".
- Hình này cũng cung cấp luôn mục bộ nhớ cho phần đánh giá.

### Ưu tiên 3: liên kết mã giả, chạy tay, bài tập

**lec02-s02-03, lec02-s02-04**
- **[mới]** Gỡ hai nghĩa của "vị trí": ở CHIA-ĐẦU-VÀO viết "chia các cặp của X thành m đoạn …, mỗi cặp đúng một đoạn". Giữ "vị trí" cho lần xuất hiện của từ (s02-04, s02-07).
- Ở REDUCE-CỘNG thêm "▷ dòng 2–3 chạy |L| − 1 lần", nối thẳng sang "$c(w)-1$" ở s02-08.
- Mục "Đầu vào" thêm "MAP, REDUCE".

**lec02-s02-05**
- Ghi "MAP-ĐẾM-TỪ" trên cột chạy Map và "REDUCE-CỘNG: 1 + 1 = 2" trên cột chạy Reduce.
- Ghi "$h$ = 0" / "$h$ = 1" ở đầu mũi tên, hoặc tô mũi tên theo đích.
- Thêm "= $H$" cạnh nhãn "5 cặp".
- Nâng dòng lời giải lên khỏi chân trang.

**lec02-s02-11**
- Đặt mã "Bài tập 02.1"; giấu lời giải sau một lượt bấm.
- Làm rõ đề: "θ = +: tổng $b$ theo từng $a$; không cộng tại máy". Thay "gộp tại máy" bằng "cộng tại máy" cho thống nhất.
- Ví dụ (1, 5), (1, 7), (2, 4): ghi thêm đầu ra (1, 12), (2, 4) và "Reduce cộng 3 − 2 = 1 lần" để luyện lại s02-08.
- Thêm câu (b) cho phần thời gian, trên cùng trang: "100 bản ghi cùng $a$ = 1, 4 máy chia đều: $T_4$ khi không và khi có cộng tại máy?" Đáp số: 99τ và $(25-1)+(4-1)=27\tau$.

**lec02-s02-00**
- Đổi từ khóa thành "thứ tự gộp · nhóm theo khóa · tính đúng · chi phí truyền thông · thời gian pha".

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng bằng trần**. Mọi đề xuất trên đều sửa tại chỗ, **không thêm trang**:
- s02-01: chứng minh lấy chỗ từ khối trung bình được rút còn một dòng;
- s02-06, s02-07: dùng phần trang đang trống;
- s02-08: gộp công thức và các dòng số để có hai dòng trống;
- s02-09 và s02-10: đổi vai đánh giá ↔ cải tiến, vẫn 2 trang;
- s02-11: lời giải giấu sau lượt bấm, câu (b) đặt trên cùng trang.

Mạch 2 giữ 12 trang.

---

## Chấm điểm

So với vòng trước, điểm tăng ở các tiêu chí liên quan đến chuỗi Bổ đề → mã giả → tính đúng → cộng tại máy, vì chuỗi này nay đã được nói rõ trên trang. Điểm "Liên kết ví dụ–toán" tăng nhờ s02-08 đã nối trọn với ví dụ.

Các giới hạn:
- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9, vì mục Kể lại còn chỗ không rút ra được ở s02-01 (chứng minh) và s02-09, s02-10 (cải tiến chạy ở đâu, $P$, $n$).
- "Liên kết ví dụ–toán" chưa đạt 9, vì ý 3 còn thiếu ở s02-10 (lý do của dấu ≥, $n$ hai nghĩa, chưa nối với 6 số của s02-09).
- "Cân bằng trực giác–chứng minh" còn thấp vì Bổ đề và cực tiểu tại $\sqrt n$ đều không có lý do trên trang.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8,5 |
