# Nhận xét của Claude CLI (thay Codex): mạch 2 "Đếm từ bằng MapReduce", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 12 trang (lec02-s02-00, lec02-s02-01, lec02-s02-02, lec02-s02-03, lec02-s02-04, lec02-s02-05, lec02-s02-06, lec02-s02-07, lec02-s02-08, lec02-s02-09, lec02-s02-10, lec02-s02-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong3.md`.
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
# Nhận xét bản sau chỉnh sửa (vòng 4): Mạch 2 "Đếm từ bằng MapReduce" (lec02-s02-00 … lec02-s02-11)

## Kết luận nhanh

Tôi đã đọc 12 ảnh theo thứ tự, đối chiếu với `mach.md`, với nhận xét lần trước và với các mạch khác (mạch 1, mạch 3, s08-03, s08-06). Không có bản cũ để so trực tiếp, nên phần "đã sửa / chưa sửa" dưới đây dựa trên mô tả mặt trang trong nhận xét trước.

**Thay đổi thấy được: hai chỗ, đều là câu chữ.**
- s02-09 thêm dòng "Mô hình: $P$ máy, mỗi phép cộng $\tau$, bỏ qua truyền". Dòng này lấp đúng hai lỗ mà mục Kể lại vòng trước đã ghi: $P$ chưa được định nghĩa, và không biết mô hình có tính thời gian truyền hay không. Sửa tốt.
- s02-10 bỏ nhãn "xấu nhất" trong câu lệch tải. Câu không còn bị đọc sai thành "xấu nhất chính là không cộng tại máy". Nhưng cả mạch giờ **không còn chữ "tốt nhất" hay "xấu nhất" nào**, nên yêu cầu "tốt nhất, xấu nhất, trung bình" của NT-DSFA-14 bị hụt hơn vòng trước.

**Phần còn lại giữ nguyên như vòng trước:**
- Bổ đề vẫn không có chứng minh (s02-01).
- Vẫn dùng κ₂, κ₃ (s02-02).
- Chữ "vị trí" vẫn mang hai nghĩa (s02-03).
- Trang cài đặt vẫn chỉ có ba dòng (s02-06).
- Bảng tính đúng vẫn không nêu một bất biến chung (s02-07).
- Chưa có bộ nhớ, chưa có trường hợp tốt nhất (s02-08).
- Đánh giá và cải tiến vẫn trộn trên s02-09 và s02-10.
- Bài tập vẫn lộ lời giải ngay và chưa có mã bài tập (s02-11).

Đọc kỹ lần này, tôi còn thấy thêm vài chỗ mới:
- Mũi tên ở s02-02 xuất phát từ ô (κ₂, 1) và (κ₃, 1), nên hình nói ngược với chữ.
- s02-06 ghi "Hadoop sắp theo khóa", trong khi s02-04 ghi "thứ tự tùy ý".
- s08-03 tổng kết một bất biến của đếm từ mà mạch 2 chưa từng phát biểu.
- Khối trung bình ở s02-01 lộ sẵn đáp án câu hỏi ở s03-06.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt 12 trang, cùng những gì mạch 1 đã dạy: $c(w)=\sum_i c_i(w)$; $d_1$ = "mèo chó mèo", $d_2$ = "chó chim"; $C=I+H$; "hàm băm: cùng khóa, cùng thùng"; "đọc thêm bản sao: đếm trùng".)*

### 1. Ý đồ của phần này

Mạch 1 cho thấy hai lần "chó" nằm ở hai máy, nên không máy nào tự tính được $c(\text{chó})=2$. Phần này chỉ cách MapReduce tính mọi $c(w)$ trong ba bước:
- Map phát cặp (từ, 1) mỗi lần gặp một từ.
- Hệ thống dùng hàm $h$ gom các cặp cùng từ về một tác vụ Reduce.
- Reduce cộng các số 1 đó; cộng theo thứ tự nào cũng đúng.

Phần này đi theo thứ tự sau:
1. tính chất "gộp theo thứ tự bất kỳ" (s02-01);
2. mô hình ba pha (s02-02);
3. mã giả và chạy tay (s02-03 … s02-05);
4. cài đặt (s02-06);
5. tính đúng (s02-07);
6. chi phí truyền thông $C=10$ (s02-08);
7. thời gian pha, mức tăng tốc, "cộng tại máy" và lệch tải (s02-09, s02-10);
8. bài tập (s02-11).

Ý đồ chung kể lại được. Còn một vướng: hình đầu tiên của mạch (s02-01) vẽ ba máy **cộng trước** phần của mình (3, 7, 14). Đó là cải tiến ở cuối mạch, nên sinh viên dễ tưởng thuật toán chính cộng tại máy. Phải đến s02-04 ("Map … chưa cộng") mới gỡ được. Mạch cũng không có câu nào nhắc lại bài toán ($c(w)=\sum_i c_i(w)$, chó ở hai máy), nên sinh viên phải tự nhớ s01-08.

### 2. Các phương pháp và thuật toán

**a) Gộp theo thứ tự bất kỳ (Bổ đề, s02-01)**
- *Ý tưởng:* nếu phép gộp vừa kết hợp vừa giao hoán và mỗi số chỉ góp một lần, thì gộp theo thứ tự nào, đặt ngoặc kiểu nào cũng ra cùng kết quả.
- *Từng bước theo hình:*
  - Ba máy giữ (2, 1), (4, 3), (9, 5) và cộng ra 3, 7, 14.
  - Ô "đổi chỗ kề" đổi chỗ từng cặp kề nhau: 3, 7, 14 = 7, 3, 14 = 7, 14, 3.
  - Ô "đổi nhóm" đổi cách đặt ngoặc, vẫn ra 24.
  - Ô "bản sao" cho thấy số 2 bị đếm hai lần thì ra 26, sai.
  - Phép trung bình không kết hợp: hai cách gộp ra 6 và 4,25, trong khi trung bình đúng là 5.
- *Vì sao cần:* s02-04 nói Reduce cộng $L_w$ theo thứ tự đến, "nhờ Bổ đề".
- **Không rút ra được từ trang chiếu (s02-01):**
  - Vì sao chỉ hai tính chất (1), (2) đã đủ cho *mọi* thứ tự. Hình đã có chuỗi đổi chỗ kề, tức là gần đủ chứng minh, nhưng trang không nói "mọi hoán vị là một chuỗi đổi chỗ kề".
  - Sáu số 2, 1, 4, 3, 9, 5 là gì trong bài đếm từ, nơi mọi giá trị đều là 1.
  - Nhãn nhỏ "Reduce dùng" nhắc tới Reduce khi Reduce chưa được giới thiệu.
  - Khối trung bình nói lên điều gì cho thuật toán ("Reduce không được gộp trung bình từng phần"): trang không nói.

**b) Map, nhóm theo khóa, Reduce (s02-02)**
- *Ý tưởng:* tách cách đếm trên một máy (tách từ → sắp xếp → đếm) thành ba pha Map → nhóm theo khóa → Reduce. Người viết Map và Reduce, hệ thống lo phần nhóm.
- *Từng bước:* hai tác vụ Map mỗi bên phát một (chó, 1). Hàm $h$ đưa cùng khóa tới cùng đích, nên tác vụ Reduce 1 nhận chó: [1, 1].
- *Khác cách một máy:* bước "sắp xếp" được thay bằng gửi theo $h$, và các máy chạy song song.
- **Không rút ra được từ trang chiếu (s02-02)** **[mới]:**
  - Hai mũi tên tới $h$ đều xuất phát từ mép phải ô **(κ₂, 1)** và **(κ₃, 1)**, chứ không từ ô (chó, 1). Đọc theo hình, sinh viên hiểu κ₂, κ₃ được gửi tới tác vụ Reduce 1. Điều đó mâu thuẫn với việc κ₂, κ₃ nằm ở tác vụ Reduce 0, và tác vụ Reduce 0 không có mũi tên nào đi vào.
  - κ₂, κ₃ là gì so với mèo, chim của ví dụ: trang không nói.
  - Chỉ số dưới của "$L_\kappa$" bị viền hộp cắt.

**c) CÔNG-VIỆC-MAPREDUCE với MAP-ĐẾM-TỪ và REDUCE-CỘNG (s02-03, s02-04; chạy tay ở s02-05)**
- *Từng bước:*
  1. Chia các văn bản thành $m$ đoạn liền nhau.
  2. Các tác vụ Map chạy song song. Mỗi tác vụ duyệt từng vị trí trong văn bản và phát (từ, 1), chưa cộng gì.
  3. Sau khi mọi Map xong, hệ thống gửi mỗi cặp tới tác vụ Reduce $h(\text{từ})$ và xếp các số 1 cùng từ vào $L_w$, theo thứ tự đến tùy ý.
  4. Mỗi tác vụ Reduce gọi REDUCE-CỘNG một lần cho mỗi từ: lấy phần tử đầu rồi cộng dần phần còn lại.
  5. Nối các kết quả lại.
- *Vì sao đúng:* thứ tự đến không quan trọng nhờ Bổ đề. Từ không xuất hiện thì không có nhóm, nên không có cặp đầu ra.
- *Khác mạch 1:* mạch 1 chỉ nói các số hạng phải qua mạng; ở đây có cơ chế cụ thể là khóa và $h$.
- *Chạy tay (s02-05):* 5 cặp; mèo, chim về Reduce 0, chó về Reduce 1; 3 lần gọi REDUCE ra (mèo, 2), (chim, 1), (chó, 2).
- **Kể lại đầy đủ được.** Vướng nhỏ:
  - "vị trí" mang hai nghĩa: ở CHIA-ĐẦU-VÀO là cặp/văn bản, ở MAP-ĐẾM-TỪ là lần xuất hiện của từ.
  - $h$(mèo), $h$(chim), $h$(chó) chỉ đọc được qua các mũi tên chéo nhau.
  - Dòng 7 (nối $Y_0$, $Y_1$) không hiện trên hình chạy tay.

**d) Thời gian pha của thuật toán chính (s02-09)**
- *Ý tưởng:* mỗi phép cộng tốn $\tau$, bỏ qua thời gian truyền; một pha xong khi máy chậm nhất xong; $T_P$ là tổng thời gian các pha. **Đã kể lại được, nhờ dòng "Mô hình" mới.**
- *Từng bước:*
  - Một máy cộng 6 số mất $5\tau$.
  - Không cộng tại máy thì một reducer vẫn phải cộng cả 6 số, nên "vẫn $5\tau$": thêm máy không giúp gì cho một khóa.
- **Không rút ra được từ trang chiếu (s02-09):**
  - Bốn thanh 1, 1, 1, 5 **giây** ("bốn máy") là máy nào trong bài đếm từ. Đơn vị cũng khác với trục $\tau$ ngay bên dưới.
  - "Một khóa, 6 số" là 6 số nào. Hình chỉ ghi 2+1, 4+3, 9+5, trong khi giá trị trong đếm từ toàn là 1.

**e) Cải tiến "cộng tại máy" (s02-09 dưới, s02-10)**
- *Ý tưởng:* mỗi máy cộng trước phần của mình, rồi một máy chỉ cộng $P$ tổng.
- *Từng bước:*
  - Ba máy song song tính 2+1, 4+3, 9+5, mất $1\tau$.
  - Một máy cộng 3, 7, 14 thành 10 rồi 24, mất $2\tau$.
  - Tổng $T_3=3\tau$, nên $S_3=5/3$.
- *Vì sao đúng:* nhãn "đúng nhờ đổi nhóm" nối về s02-01.
- *Khác thuật toán chính:* reducer nhận $P$ tổng thay vì mọi giá trị.
- **Không rút ra được từ trang chiếu (s02-09, s02-10):**
  - Ai làm phép cộng tại máy, và MAP-ĐẾM-TỪ hay CHẠY-MAP đổi thế nào: không có mã giả, cũng không chỉ tới mạch 3 (hàm Combine, s03-02).
  - Trên $d_1$, cải tiến này nghĩa là gì ("mèo: 1 + 1 = 2 ngay tại máy 1"): trang không nói.

**f) Lệch tải (s02-10)**
- *Kể lại được:* không cộng tại máy thì reducer của từ $w^\ast$ xuất hiện nhiều nhất phải tự cộng $c(w^\ast)-1$ lần, nên thêm máy không làm pha Reduce ngắn đi.
- **Không rút ra được từ trang chiếu (s02-10):**
  - Có cộng tại máy thì lệch tải còn hay không.
  - Không có ví dụ số.
  - Đây là trường hợp gì trong đánh giá: nhãn "xấu nhất" đã bị bỏ, và không có tốt nhất, trung bình.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| (1) kết hợp, (2) giao hoán (s02-01) | (1): gộp cặp đầu trước hay cặp sau trước đều như nhau. (2): đổi chỗ hai số không đổi kết quả. | **Vì sao (1) + (2) cho ra mọi thứ tự: không rút ra được từ trang chiếu (s02-01).** |
| Bổ đề, "mỗi số góp một lần" (s02-01) | Giả thiết này loại trường hợp đọc bản sao hai lần, ứng với ô "bản sao: 26". | Không còn. |
| tb: 6; 4,25; đúng 5 (s02-01) | Gộp trung bình theo hai cách cho hai kết quả khác nhau, và cả hai đều khác giá trị đúng. | Hệ quả cho Reduce không được nói. Khối này lộ đáp án câu hỏi ở s03-06. |
| $h(\kappa)$, $L_\kappa$ (s02-02) | $h$ nhận khóa, trả số hiệu tác vụ Reduce. $L_\kappa$ là danh sách giá trị của khóa. | Giá trị của $h$ trong ví dụ chỉ đọc được qua mũi tên (s02-05). Hình s02-02 vẽ mũi tên sai ô. |
| $I=\sum_i\ell_i$, $H=\sum_i\ell_i$, $C=10$ (s02-08) | $I$: mỗi từ được đọc một lần. $H$: mỗi lần xuất hiện gửi một cặp. $C=5+5$. | Không còn. Nên dẫn chiếu dòng 1–2 của MAP-ĐẾM-TỪ. |
| $\sum_w(c(w)-1)=\sum_i\ell_i-\lvert\mathcal W\rvert=2$ (s02-08) | Danh sách $c(w)$ số cần $c(w)-1$ phép cộng. Cộng qua mọi từ: 5 lần xuất hiện trừ 3 từ khác nhau. | Không còn. Có thể ghi thêm "mèo 1, chó 1, chim 0". |
| $S_P=T_1/T_P$; $T_1=5\tau$, $T_3=3\tau$ (s02-09) | Nhanh gấp mấy lần một máy. $P$ là số máy, bỏ qua truyền. | **Đã đủ** (vòng trước còn thiếu). |
| $T_P=(n/P-1+P-1)\tau\ge(2\sqrt n-2)\tau$ (s02-10) | (1): mỗi máy cộng $n/P$ số của mình. (2): một máy cộng $P$ tổng. Bảng cho cực tiểu 6 ở $P=4$. | **Vì sao có dấu $\ge$: không rút ra được từ trang chiếu (s02-10).** $n$ ở đây là 16 số của một khóa, nhưng ở s02-04 $n$ là số văn bản, còn ở s01-09 "$n=16$" là số bản ghi ma trận. Công thức không được kiểm lại trên 6 số của s02-09 ($n=6$, $P=3$ cho $3\tau$). |
| Reduce $\ge(c(w^\ast)-1)\tau$ (s02-10) | Reducer của từ nhiều nhất tự cộng hết. | Không có ví dụ số; không nói có cộng tại máy thì bằng bao nhiêu (s02-10). |
| $I=n$, $H=n$, $C=2n$ (s02-11) | Mỗi bản ghi được đọc một lần và gửi một cặp. | θ là phép gì; vì sao $C$ không phụ thuộc θ; đầu ra của ví dụ (s02-11). |

**Tóm lại, các chỗ không rút ra được, xếp theo mức cần sửa:**
1. Chứng minh Bổ đề (s02-01).
2. Mũi tên s02-02 xuất phát từ κ₂, κ₃.
3. Lý do của dấu $\ge$; $n$ mang hai nghĩa (s02-10).
4. Cộng tại máy chạy ở đâu, bằng mã giả nào (s02-09, s02-10).
5. Bốn thanh "giây" và 6 số không neo vào đếm từ (s02-09).

---

## Đề xuất lần trước: đã làm đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Ghi chú |
|---|---|---|---|
| Chứng minh Bổ đề ba dòng, lấy chỗ từ khối trung bình | s02-01 | Chưa làm | — |
| Đổi nhãn ô "đổi chỗ kề" và "đổi nhóm" theo vai trò; tiêu đề "Phép cộng gộp…" | s02-01 | Chưa làm | — |
| Chuyển "= 24" khỏi vòng tròn 14; hiện dần ba lượt | s02-01 | Chưa làm | Không có lượt bấm nào. |
| κ₂, κ₃ → mèo, chim; nhãn giá trị $h$; sửa $L_\kappa$ bị cắt | s02-02 | Chưa làm | — |
| Đổi "vị trí" thành "cặp" ở CHIA-ĐẦU-VÀO; "Đầu vào" thêm MAP, REDUCE | s02-03 | Chưa làm | — |
| "▷ dòng 2–3 chạy \|L\| − 1 lần" | s02-04 | Chưa làm | — |
| Tên hàm trên cột, $h$ trên mũi tên, "5 cặp = $H$", nâng dòng lời giải | s02-05 | Chưa làm | Lời giải vẫn sát chân trang. |
| Viết lại ba ý cài đặt, thêm hình dòng đã sắp | s02-06 | Chưa làm | Vẫn ba dòng, hai phần ba trang trống. |
| Dòng "Bất biến" chung, cột "Ví dụ chó" | s02-07 | Chưa làm | — |
| Gộp công thức; tốt nhất = xấu nhất; bộ nhớ | s02-08 | Chưa làm | — |
| Ghi "$P$: số máy"; "mô hình bỏ qua truyền" | s02-09 | **Đã làm** | Tốt: một dòng "Mô hình" gọn, lấp đúng hai lỗ ở mục Kể lại. |
| Tách đánh giá (s02-09) và cải tiến (s02-10); chuyển lệch tải sang s02-09 với tốt nhất, xấu nhất, trung bình | s02-09, s02-10 | Chưa làm, **lùi một bước** | Nhãn "xấu nhất" bị bỏ thay vì được làm rõ. Mạch không còn chữ "tốt nhất/xấu nhất" nào. |
| Đổi $n$ → $\nu$; dòng kiểm tra $\nu=6$, $P=3$; lý do của $\ge$; đồ thị chữ U | s02-10 | Chưa làm | — |
| Mã "Bài tập 02.1", giấu lời giải, làm rõ θ, câu (b) thời gian | s02-11 | Chưa làm | — |
| Thống nhất thuật ngữ "cộng tại máy" | s02-00, s02-01, s02-11 | Chưa làm | Vẫn còn "tổng bộ phận" và "gộp tại máy". |
| Thêm từ khóa "tính đúng", "chi phí truyền thông" | s02-00 | Chưa làm | — |

**Tỷ lệ thực hiện:** 1 trong khoảng 16 mục làm trọn, 1 mục đổi theo hướng ngược đề xuất. Chỗ đã sửa làm tốt nhưng rất ít. Không có thay đổi nào về cấu trúc hay hình.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-08, s01-11) | Đúng: không nhắc lại ứng dụng. Nhưng thiếu một dòng nhắc bài toán ở đầu mạch ($c(w)=\sum_i c_i(w)$, chó ở hai máy). |
| Tính chất của bài toán, có chứng minh | s02-01 | **Lệch:** Bổ đề không có chứng minh. Hình minh họa tổng bộ phận, tức là cải tiến, chứ không minh họa điều Reduce dùng. "Reduce dùng" đứng trước khi Reduce được giới thiệu. Khối trung bình là nội dung của mạch 3 và lộ đáp án s03-06. |
| Ý tưởng | s02-02 | Đạt về bố cục. **Lệch về hình:** mũi tên xuất phát từ κ₂, κ₃; κ₂, κ₃ không nối với ví dụ. |
| Mã giả đủ hàm con, có tên, gọi lại | s02-03, s02-04 | Đạt. "Đầu vào" thiếu MAP, REDUCE; "vị trí" mang hai nghĩa. |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | Đạt: 5 lượt bấm, có câu hỏi, có cột "dòng 1 / 2–3 / 4 / 5–6". |
| Cài đặt, không có mã | s02-06 | Đạt về hình thức. Nội dung quá mỏng, và mâu thuẫn bề ngoài với "thứ tự tùy ý" (xem dưới). |
| Bất biến và cách giữ | s02-07 | **Lệch:** không có một mệnh đề được giữ suốt quá trình. Cột "Bất biến" chỉ ghi điều đạt được sau từng bước. s03-04 (Khởi tạo / Duy trì / Kết thúc) và s04-05 dùng khuôn chuẩn. **[mới]** Tổng kết s08-03 phát biểu "đếm từ: mỗi khóa, ⊕ giá trị trên mọi máy luôn bằng tổng cần tính", tức là tóm tắt một bất biến mà mạch 2 chưa nêu. |
| Thời gian, bộ nhớ | s02-08, s02-09 | **Lệch:** có số phép cộng và thời gian pha, **không có bộ nhớ**. |
| Tốt nhất, xấu nhất, trung bình | — | **Lệch nặng hơn vòng trước:** không còn trường hợp nào được gọi tên. Lệch tải (chính là xấu nhất) nằm trên trang cải tiến. |
| Cải tiến, vòng rút gọn (ý tưởng, mã giả, độ phức tạp) | s02-09 dưới, s02-10 | **Lệch:** ý tưởng nằm lẫn trong trang đánh giá; không có mã giả; không chỉ tới mạch 3, nơi cải tiến này có tên (Combine) và mã giả (s03-02). |
| Bài tập cuối mạch | s02-11 | Có, nhưng lời giải hiện ngay. Thiếu mã 02.1, dù s08-06 ghi mục 2 là 02.1. Chỉ luyện $C$, không luyện thời gian pha. |

---

## Vấn đề và đề xuất theo trang

Xếp theo ưu tiên. Mục có dấu **[mới]** là điều các vòng trước chưa nêu.

### Ưu tiên 1: những chỗ sinh viên chưa tự kể lại được

**lec02-s02-01: chứng minh Bổ đề, tận dụng hình có sẵn**
- Hình đã có gần đủ chứng minh. Chỉ cần ghi lý do trên dấu "=":
  - Trong ô "đổi chỗ kề", trên mỗi dấu "=" của chuỗi 3, 7, 14 = 7, 3, 14 = 7, 14, 3 ghi "(1)(2)".
  - Trong ô "đổi nhóm", ghi "(1)" giữa hai dòng.
- Thêm dưới Bổ đề hai dòng chứng minh:
  - "(1): bỏ được ngoặc. (1), (2): $a\oplus x\oplus y\oplus b=a\oplus(y\oplus x)\oplus b$, tức đổi chỗ được hai số kề."
  - "Mọi thứ tự đạt được bằng các lần đổi chỗ kề, như sắp xếp nổi bọt; vậy mọi cách gộp như nhau."
- **[mới] Lấy chỗ** bằng cách bỏ khối trung bình (ba dòng công thức lớn, lại lộ đáp án (B) = 6 của s03-06). Thay bằng một phản ví dụ ngắn không đụng tới mạch 3: "Phép trừ không kết hợp: $(9-4)-2=3\ne 9-(4-2)=7$." Trung bình để mạch 3 dạy.
- Đổi nhãn hai ô cho thấy hai nơi dùng Bổ đề:
  - ô "đổi chỗ kề": "Reduce nhận theo thứ tự đến (s02-04)";
  - ô "đổi nhóm": "cộng tại máy (s02-10)".
- Nhãn trên ba máy: "6 giá trị của một khóa". Tiêu đề đổi thành "Phép gộp theo thứ tự bất kỳ".
- Hiện dần ba lượt bấm: ba máy → ba tổng và = 24 → ba ô tính chất.
- **[mới]** Sửa dàn chữ: dấu "·" đang treo cuối dòng "(1) kết hợp (associative) ·". Nên đặt hai nhãn trên hai dòng, mỗi nhãn một dòng, không dùng dấu "·".

**lec02-s02-02: mũi tên và tên khóa [mới]**
- Cho hai mũi tên đậm **xuất phát từ ô (chó, 1)**: ra từ cạnh dưới hoặc cạnh trên ô viền đậm, tới $h$, rồi tới Reduce 1.
- Thêm hai mũi tên mảnh màu xám từ (mèo, 1) và (chim, 1) qua $h$ tới tác vụ Reduce 0, để sinh viên thấy mọi cặp đều đi qua $h$.
- Thay κ₂, κ₃ bằng mèo, chim, khớp với s02-05. Dưới vòng tròn $h$ ghi: "$h$(mèo) = $h$(chim) = 0, $h$(chó) = 1".
- Viết "$L_{\text{chó}}$ = [1, 1]" và nới hộp để chỉ số không bị cắt.

**lec02-s02-09 và lec02-s02-10: tách đánh giá khỏi cải tiến (vẫn 2 trang)**
- **s02-09, "Thời gian pha và lệch tải"** (đánh giá thuật toán chính):
  - Đổi bốn thanh trên cùng thành "bốn tác vụ Reduce" và dùng đơn vị $\tau$ thay cho giây. Ba thanh $1\tau$; thanh $5\tau$ ghi "giữ từ $w^\ast$, $c(w^\ast)=6$". Vạch "pha xong" giữ nguyên. Hình này trở thành hình của lệch tải.
  - Giữ dải "một máy" và dải "không cộng tại máy". Thêm nhãn "6 giá trị: 2, 1, 4, 3, 9, 5 như s02-01; đếm từ: sáu số 1, cùng thời gian".
  - Thêm ba dòng trường hợp, dùng chỗ của dải "cộng tại máy" được chuyển đi:
    - **Tốt nhất:** mọi từ khác nhau, Reduce không cộng lần nào.
    - **Xấu nhất:** một từ chiếm gần hết văn bản, pha Reduce $\ge(c(w^\ast)-1)\tau$ dù có bao nhiêu máy. Ví dụ: $10^6$ lần xuất hiện với 1 000 máy (s01-05).
    - **Thực tế:** phân bố từ lệch, vài từ rất phổ biến.
- **s02-10, "Cải tiến: cộng tại máy"** (vòng rút gọn):
  1. *Ý tưởng:* dải ba thanh 2+1, 4+3, 9+5 → 10, 24, chuyển từ s02-09 sang, giữ nhãn "đúng nhờ đổi nhóm".
  2. *Mã giả hai dòng:* "Mỗi tác vụ Map: CHẠY-MAP, rồi REDUCE-CỘNG từng khóa trong $Z_p$ trước khi gửi. Mạch 3 gọi đây là hàm Combine (CHẠY-MAP-CÓ-COMBINE)." Thêm ví dụ "trên $d_1$: mèo [1, 1] → (mèo, 2) ngay tại máy 1".
  3. *Độ phức tạp:* công thức $T_P$, đổi $n$ thành $\nu$ ("$\nu$ giá trị của một khóa"). Thêm dòng kiểm tra "$\nu=6$, $P=3$: $(1+2)\tau=3\tau=T_3$ của s02-09".
  4. *Lý do của dấu $\ge$*, thay cho dòng "Trực quan": $\nu/P+P-2\sqrt\nu=(\sqrt{\nu/P}-\sqrt P)^2\ge0$, dấu bằng khi $P=\sqrt\nu=4$.
  5. *Lệch tải sau cải tiến:* reducer của $w^\ast$ chỉ nhận $\le P$ tổng.
  6. Lấy chỗ bằng cách bỏ hàng $S_P$ của bảng (tính được từ $15/T_P$), hoặc thay bảng bằng đồ thị chữ U cùng diện tích:
     - trục hoành $P$ = 1, 2, 4, 8, 16;
     - đường Map đi xuống 15 → 0, đường Reduce đi lên 0 → 15;
     - đường tổng 15, 8, 6, 8, 15, đáy khoanh ở $P=4$;
     - mỗi đường hiện ở một lượt bấm.

### Ưu tiên 2: tính đúng, chi phí, cài đặt

**lec02-s02-07: bất biến theo khuôn của s03-04**
- Thêm dòng trên bảng: "**Bất biến:** từ sau Map, với mỗi từ $w$, số giá trị 1 mang khóa $w$ trên mọi máy (trong các $Z_p$, rồi trong $L_w$) luôn bằng $c(w)$." Câu này khớp từng chữ với s08-03.
- Đổi cột "Bất biến" thành "Vì sao giữ". Thêm cột "Ví dụ mèo": 2 cặp → $L$ = [1, 1] → 1 lần gọi → 2.
- Trang còn trống một phần ba phía trên, đủ chỗ.

**lec02-s02-08: trường hợp và bộ nhớ**
- Gộp hai công thức thành "$I=H=\sum_i\ell_i$" và gộp ba dòng số thành "$I=3+2=5$, $H=5$, $C=10$". Được hai dòng trống.
- Dùng hai dòng đó cho:
  - "$I$, $H$ như nhau với mọi đầu vào cùng $\sum\ell_i$ (MAP-ĐẾM-TỪ dòng 2: một cặp mỗi vị trí). Số phép cộng ở Reduce: tốt nhất 0 (mọi từ khác nhau), xấu nhất $\sum\ell_i-1$ (một từ)."
  - "**Bộ nhớ:** reducer giữ $L_w$ cần $c(w)$ số; trên dòng đã sắp (s02-06) chỉ cần một biến tổng."
- Ghi "mèo 1, chó 1, chim 0" cạnh "= 2".

**lec02-s02-06: viết lại ba ý và thêm hình vào nửa trang trống**
- Ý 1: "$Z_p$ phải là dãy: nếu là tập, hai (mèo, 1) của $d_1$ chập làm một, ra $c$(mèo) = 1, sai."
- Ý 2: "$h$ phải là cùng một hàm tất định ở mọi máy (CRC-32 lấy dư $r$). Tác vụ chạy lại sau khi máy hỏng (s01-06) vẫn gửi về đúng chỗ cũ."
- **[mới] Ý 3:** "Hadoop sắp các cặp theo khóa trước Reduce, nên các dòng cùng từ đứng liền nhau. Thứ tự các giá trị trong một khóa vẫn tùy ý." Vế sau gỡ mâu thuẫn bề ngoài với chú thích "cặp đến theo thứ tự tùy ý" ở s02-04.
- Hình (mô tả bằng lời):
  - một cột dòng đã sắp "chim 1 | chó 1 | chó 1 | mèo 1 | mèo 1";
  - vạch đậm ở hai chỗ khóa đổi;
  - một ô "tổng" chạy dọc theo cột, giá trị 1 → 1, 2 → 1, 2;
  - đầu ra (chim, 1), (chó, 2), (mèo, 2);
  - nhãn "một biến tổng, phát khi khóa đổi".

  Hình này cũng cung cấp luôn mục bộ nhớ cho s02-08.

### Ưu tiên 3: liên kết mã giả, chạy tay, bài tập

**lec02-s02-03, lec02-s02-04**
- CHIA-ĐẦU-VÀO: "chia các cặp của X thành m đoạn …, mỗi cặp đúng một đoạn". Giữ chữ "vị trí" cho lần xuất hiện của từ.
- "Đầu vào" thêm "MAP, REDUCE".
- REDUCE-CỘNG: thêm "▷ dòng 2–3 chạy |L| − 1 lần", nối thẳng sang $c(w)-1$ ở s02-08.

**lec02-s02-05**
- Ghi "MAP-ĐẾM-TỪ" trên cột chạy Map và "REDUCE-CỘNG: 1 + 1 = 2" trên cột chạy Reduce.
- Tô mũi tên theo đích (đích 0 một màu, đích 1 một màu) hoặc ghi "$h$ = 0", "$h$ = 1" ở đầu mũi tên.
- Thêm "= $H$" cạnh nhãn "5 cặp".
- Thêm "dòng 7: $Y$ = (mèo, 2), (chim, 1), (chó, 2)".
- Nâng dòng lời giải lên khỏi chân trang.

**lec02-s02-11**
- Tiêu đề "Bài tập 02.1"; giấu lời giải sau một lượt bấm.
- Làm rõ θ: "θ = + (tổng $b$ theo từng $a$), không cộng tại máy". Thêm câu "$C$ không phụ thuộc θ: không gộp tại máy thì mỗi bản ghi một cặp". Đổi "gộp tại máy" thành "cộng tại máy".
- Ví dụ (1, 5), (1, 7), (2, 4): ghi thêm đầu ra (1, 12), (2, 4) và "Reduce cộng 3 − 2 = 1 lần".
- Câu (b), luyện phần thời gian: "100 bản ghi cùng $a$ = 1, 4 máy chia đều: $T_4$ khi không và khi có cộng tại máy?" Đáp số $99\tau$ và $(24+3)\tau=27\tau$.

**lec02-s02-00**
- Đổi từ khóa thành "thứ tự gộp · nhóm theo khóa · tính đúng · chi phí truyền thông · thời gian pha".
- Thêm ngay dưới tiêu đề (hoặc đầu s02-01) một dòng nhắc bài toán: "$c(w)=\sum_i c_i(w)$; chó ở hai máy (s01-08)".

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng bằng trần**. Mọi đề xuất trên đều sửa tại chỗ, **không thêm trang**:
- s02-01: chứng minh lấy chỗ từ khối trung bình (ba dòng lớn thành một dòng phép trừ);
- s02-02, s02-03, s02-04, s02-05: sửa nhãn, mũi tên, chú thích;
- s02-06, s02-07: dùng phần trang đang trống;
- s02-08: gộp công thức và dòng số, được hai dòng;
- s02-09 và s02-10: đổi vai đánh giá ↔ cải tiến; dải "cộng tại máy" chuyển sang s02-10, bù bằng bỏ hàng $S_P$ hoặc thay bảng bằng đồ thị;
- s02-11: lời giải sau lượt bấm, câu (b) trên cùng trang.

Mạch 2 giữ 12 trang.

---

## Chấm điểm

So với vòng trước, mục Kể lại có thêm một chỗ được lấp: mô hình thời gian ở s02-09. Nhưng tôi cũng phát hiện thêm một chỗ hình nói ngược chữ (mũi tên s02-02), và việc bỏ nhãn "xấu nhất" làm phần đánh giá hụt hơn. Nhìn chung các điểm giữ nguyên.

Các giới hạn:
- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9, vì mục Kể lại còn chỗ không rút ra được ở s02-01 (chứng minh), s02-02 (mũi tên), s02-09 và s02-10 (cộng tại máy chạy ở đâu, 6 số là gì).
- "Liên kết ví dụ–toán" chưa đạt 9, vì ý 3 còn thiếu ở s02-10: lý do của dấu $\ge$, $n$ mang hai nghĩa, công thức chưa được kiểm lại trên ví dụ của s02-09.
- "Cân bằng trực giác–chứng minh" vẫn thấp: Bổ đề và cực tiểu tại $\sqrt n$ đều không có lý do trên trang.
- "Mạch dẫn dắt" vẫn thấp: đánh giá trộn với cải tiến, và không còn trường hợp nào được gọi tên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8,5 |
