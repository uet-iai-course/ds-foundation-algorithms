# Nhận xét của Codex: storyboard mạch 7 "— Bài tập trên lớp", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-storyboard-mach7-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 9,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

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
# Nhận xét storyboard sau chỉnh sửa — Bài 12, mạch 7. Bài tập trên lớp

## 1. Kể lại như sinh viên

*Phần này chỉ sử dụng nội dung “Mặt trang” và mô tả hình dự kiến trong `storyboard-mach.md`.*

### 1.1. Ý đồ của phần này

Em sẽ chạy tay bốn bài tập để hiểu cách chỉ mục thay đổi khi chèn dữ liệu và cách sử dụng chỉ mục để tìm những bản ghi thỏa điều kiện. Hai bài đầu dùng cùng mười khóa để dựng cây và bảng băm. Hai bài sau chuyển sang lọc bản ghi theo nhiều điều kiện và tìm tài liệu chứa đủ số từ khóa.

Vì sao cần đặt hai cách tổ chức cùng mười khóa cạnh nhau, mỗi cách giúp bỏ qua công việc tìm kiếm nào và bốn bài cùng kiểm chứng điều gì thì **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 1.2. Các phương pháp và thuật toán

#### Bài 1. Chèn vào B+-Tree — `lec12-s07-01` đến `lec12-s07-03`

**Ý tưởng.** Giữ các khóa theo thứ tự trong các lá, dùng những mốc ở tầng trên để tìm đúng lá và chia nút khi nó quá đầy.

Em thực hiện như sau.

1. Chèn 2, 3, 5 vào lá đầu tiên. Lá đã đủ ba khóa.
2. Khi chèn 7, chia thành hai lá `[2, 3]` và `[5, 7]`, đưa mốc 5 lên gốc.
3. Tiếp tục chèn theo thứ tự. Khi chèn 17 và 23, lá bên phải lại tách, lần lượt đưa thêm 11 và 19 lên gốc.
4. Khi chèn 31, chia lá cuối thành `[19, 23]` và `[29, 31]`, chép 29 lên cha.
5. Gốc lúc này có năm con, vượt giới hạn bốn. Chia nó thành hai nút, chuyển 19 lên làm gốc mới.
6. Chèn 9 vào lá `[5, 7]`. Chèn tiếp 10 khiến lá này tách và cha nhận mốc 9.
7. Khi chèn 8, em đi về phía nhỏ hơn 9, gặp lá `[5, 7]` và đặt 8 vào đó.

Em hiểu việc chia nút tạo thêm chỗ chứa, còn các mốc giúp tìm đúng nhánh. Đây là phương pháp đầu tiên của buổi bài tập.

Em vẫn chưa giải thích chắc chắn được hai điều.

- Vì sao bốn con trỏ chỉ cho phép lá chứa ba khóa, ngoài việc đề bài quy ước như vậy? **Không rút ra được từ trang chiếu** (`lec12-s07-01`).
- Em nhìn thấy thao tác chép 29 và chuyển 19, nhưng quy tắc tổng quát quyết định mốc nào được chép, mốc nào được chuyển, vì sao chia năm con thành ba và hai thì **không rút ra được từ trang chiếu** (`lec12-s07-02`).

#### Bài 2. Băm mở rộng — `lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Biến mỗi khóa thành một mã gồm ba bit, dùng một phần mã để tìm thùng chứa và tăng khả năng phân biệt khi thùng đầy.

Em thực hiện như sau.

1. Chia từng khóa cho 8, lấy số dư và viết bằng ba bit.
2. Ban đầu các khóa cùng vào một thùng.
3. Khi chèn 7, thùng đầy nên chia thành hai thùng. Các khóa có mã bắt đầu bằng 0 và 1 đi về hai phía.
4. Khi chèn 17 rồi 19, bảng địa chỉ tiếp tục tăng. Em thấy số bit dùng để tra bảng tăng lần lượt lên hai rồi ba.
5. Chèn 23 vào B. Đến 29, B đầy nhưng đã có bốn địa chỉ cùng trỏ tới nó. Em chia bốn địa chỉ thành hai nhóm, mỗi nhóm trỏ tới một thùng.
6. B giữ 5 và 29, E nhận 7 và 23. Chèn tiếp 31 vào E.

Em hiểu rằng nhiều địa chỉ có thể cùng dẫn tới một thùng, nên đôi khi chỉ cần chia thùng mà vẫn giữ nguyên bảng.

Khác với cây, em tìm thùng bằng mã băm. Những khóa gần nhau về giá trị có thể nằm ở các thùng khác nhau.

Những điểm em còn phải đoán gồm:

- Trước khi xem lời giải, phải đọc mã từ phía nào, mỗi độ sâu cho biết chính xác điều gì? **Không rút ra được từ trang chiếu** (`lec12-s07-04`).
- Ba lần đầu đều tăng độ sâu bảng. Em nhận ra quy luật từ các con số, nhưng vì sao khi hai độ sâu bằng nhau lại phải nhân đôi bảng thì **không rút ra được từ trang chiếu** (`lec12-s07-05`).
- Nếu thùng đã có độ sâu ba nhưng vẫn còn chỗ, em có phải nối thùng tràn ngay không? **Không rút ra được từ trang chiếu** (`lec12-s07-04`).

#### Bài 3. Bitmap Index theo khoảng lương — `lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Dùng một hàng bit cho mỗi điều kiện, mỗi vị trí ứng với một bản ghi, rồi kết hợp các hàng để tìm ứng viên.

Em thực hiện như sau.

1. Xếp mười hai mức lương vào bốn khoảng.
2. Với mỗi khoảng, đánh dấu 1 tại những bản ghi thuộc khoảng đó, các bản ghi còn lại nhận 0.
3. Lập hàng Finance, chỉ đánh dấu bản ghi 2 và 9.
4. Vì cần lương từ 80 nghìn, em lấy hàng S4, tức các mức lương từ 70 nghìn.
5. Giữ những cột cùng có giá trị 1 ở Finance và S4.
6. Đọc lại lương của hai bản ghi còn lại. Bản ghi 2 có lương 90 nghìn, bản ghi 9 có lương 80 nghìn. Cả hai đều đạt yêu cầu.

Cách này giúp em thu hẹp số bản ghi cần kiểm tra bằng cách kết hợp các hàng bit. Khác với hai bài trước, em xử lý đồng thời nhiều vị trí bản ghi.

Em hiểu vì sao phải kiểm tra lại lương, nhưng chưa nhìn thấy một bản ghi nào vượt qua phép AND rồi bị loại ở bước kiểm tra cuối (`lec12-s07-07`).

#### Bài 4. Tài liệu chứa ít nhất k trong q từ khóa — `lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Giữ những mã tài liệu đang đứng đầu các danh sách, gom các mã giống nhau và đếm xem mỗi mã xuất hiện trong bao nhiêu danh sách.

Từ ba khung hình, em hiểu cách chạy như sau.

1. Lấy mã đầu của mỗi danh sách, giữ kèm tên danh sách nguồn.
2. Lượt đầu có hai mã 1, từ `data` và `clean`. Em lấy cả hai, đếm được hai nên xuất 1. Bổ sung mã 2 từ `data` và mã 3 từ `clean`.
3. Lượt tiếp có hai mã 2, từ `data` và `base`. Em xuất 2. Danh sách `data` đã hết, còn `base` đưa thêm mã 3 vào.
4. Lượt cuối có hai mã 3. Em xuất 3 rồi kết thúc vì đống rỗng.

Do mỗi danh sách tăng nghiêm ngặt, một mã không lặp lại trong cùng danh sách. Em có thể suy ra rằng đếm các lần xuất hiện của mã đó cũng là đếm số danh sách chứa nó.

Khác với bài bitmap, tài liệu chỉ cần thỏa một số điều kiện trong tổng số điều kiện đã cho.

Tuy nhiên, em chưa tự tin viết thuật toán cho dữ liệu khác.

- Đống phải ưu tiên mã nhỏ nhất hay lớn nhất? Cụm “bằng đỉnh” yêu cầu bằng cả cặp hay chỉ bằng mã? **Không rút ra được từ trang chiếu** (`lec12-s07-09`) một cách tường minh, dù có thể suy đoán từ hình sau.
- Khi danh sách ban đầu rỗng hoặc vừa lấy phần tử cuối, phải xử lý ra sao? Hình cho thấy `d hết`, nhưng quy tắc tổng quát **không rút ra được từ trang chiếu** (`lec12-s07-09`).
- Vì sao chắc chắn không còn một bản sao của mã đang đếm nằm sâu hơn trong danh sách khác? Câu kết luận đã nêu kết quả, nhưng mắt xích lập luận này **không rút ra được từ trang chiếu** (`lec12-s07-09b`) một cách đầy đủ.

### 1.3. Các công thức và ký hiệu chính

#### B+-Tree — `lec12-s07-01` đến `lec12-s07-03`

- \(n=4\) cho biết số con trỏ tối đa của một nút. Lá chứa tối đa ba khóa. Em dùng hai giới hạn này để quyết định khi nào phải tách.
- \(P_1,\ldots,P_5\) là năm con trỏ của gốc tạm. Đếm được năm nghĩa là nút này đã vượt sức chứa.
- \([5,9)\) gồm các khóa từ 5 đến dưới 9. \([9,11)\) gồm các khóa từ 9 đến dưới 11. Vì \(8<9\), em chọn nhánh thứ nhất trong hai nhánh này. Khóa bằng 9 thuộc nhánh thứ hai.

#### Băm mở rộng — `lec12-s07-04` đến `lec12-s07-05b`

- \(h(x)=x\bmod8\) biến khóa \(x\) thành số dư khi chia cho 8. Em viết số dư bằng ba bit để dùng làm mã tra cứu. Chẳng hạn 11 cho số dư 3, viết thành `011`.
- Từ bảng, em suy ra \(g\) là độ dài địa chỉ dùng để tra bảng, còn \(g_j\) liên quan đến số bit đầu chung của các địa chỉ trỏ tới thùng \(j\).
- \(g_B=1<g=3\) cho biết B đang được nhiều địa chỉ cùng sử dụng. Khi B đầy, em có thể chia nhóm địa chỉ hiện có.
- \(2^{3-1}=4\) cho biết trước khi tách có bốn mục trỏ tới B. \(2^{3-2}=2\) cho biết sau khi tách mỗi thùng nhận hai mục.
- \(2+1+1+2+2=8=2^3\) cộng số mục trỏ tới A, C, D, B, E để kiểm tra đã phân bố đủ tám địa chỉ.

Vì sao hiệu hai độ sâu chính là số bit còn tự do và tại sao phải lấy 2 lũy thừa số bit đó thì **không rút ra được từ trang chiếu** (`lec12-s07-05b`) một cách trực tiếp.

#### Bitmap Index — `lec12-s07-06`, `lec12-s07-07`

Mỗi bit đo việc một bản ghi có thỏa điều kiện của hàng hay không. Phép `Finance AND S4` giữ giá trị 1 ở những vị trí mà cả hai hàng đều bằng 1.

Kết quả `010000001000` cho em biết cần kiểm tra bản ghi 2 và 9. Hai mức lương thực tế quyết định kết quả cuối cùng.

#### Trộn danh sách đảo — `lec12-s07-08` đến `lec12-s07-09b`

- \(L(x_i)\) là danh sách mã tài liệu chứa từ khóa thứ \(i\).
- \(q\) là số từ khóa, \(k\) là số từ khóa tối thiểu một tài liệu phải chứa.
- \(T=\sum_i|L(x_i)|\) cộng độ dài các danh sách. Ví dụ có ba danh sách, mỗi danh sách hai phần tử nên tổng là sáu. Sáu là số lần xuất hiện cần xử lý, dù chỉ có ba tài liệu khác nhau.
- \(u\) là mã tài liệu đang được đếm. Khi số lần xuất hiện đạt ít nhất \(k\), em xuất mã đó.
- \(O(q)\) là chi phí vun đống ban đầu. Lấy hoặc chèn một phần tử tốn \(O(\log q)\) khi đống chứa tối đa \(q\) phần tử.
- Trong \(O(q)+O(T\log q)\), em hiểu số hạng đầu dành cho khởi tạo, số hạng sau dành cho việc xử lý toàn bộ các danh sách.

Từ hình, em đếm được sáu lần lấy và ba lần bổ sung. Tuy nhiên, ý nghĩa chính xác của nhãn `(1)`, `(2)` và cách từ số lần lấy, bổ sung suy ra số hạng thứ hai **không rút ra được từ trang chiếu** (`lec12-s07-09b`) một cách rõ ràng.

---

## 2. Đánh giá tổng thể sau chỉnh sửa

**Bản này tiến bộ rõ rệt so với lần nhận xét trước.** Phần lớn những trạng thái trung gian khó hình dung đã được bổ sung. Sinh viên có thể tự chạy lại cả bốn ví dụ với ít suy đoán hơn.

Tôi đã kiểm tra lại các lần tách cây, mười mã băm, nội dung các thùng, sáu hàng bitmap và ba lượt trộn danh sách. Các kết quả số đều đúng theo dữ kiện đã cho.

Điểm còn thiếu chủ yếu nằm ở khả năng chuyển từ **xem một ví dụ đã giải** sang **tự quyết định bước tiếp theo khi gặp dữ liệu mới**.

### 2.1. Những đề xuất đã được thực hiện tốt

- **`lec12-s07-01`** — Đã ghi rõ lá tối đa ba khóa. Đây là sửa đổi nhỏ nhưng ngăn được một lỗi có thể làm sai toàn bộ bài cây.
- **`lec12-s07-02`** — Đã bổ sung gốc tạm với năm con trỏ. Khoảnh khắc khiến chiều cao cây tăng nay đã có hình minh họa.
- **`lec12-s07-03`** — Đã bổ sung phép so sánh \(8<9\), đường tìm và hai khoảng kề mốc 9. Sinh viên có thể giải thích được quyết định chọn nhánh.
- **`lec12-s07-05`** — Đã thay ký hiệu dấu sao bằng các địa chỉ cụ thể và thêm cột “Trước tách”. Cả hai thay đổi đều giúp đọc bảng dễ hơn.
- **`lec12-s07-05b`** — Đã tách chính xác trạng thái sau 29 khỏi lần chèn 31 bằng ô nét đứt. Các số hạng trong phép kiểm tra tổng đã có tên thùng.
- **`lec12-s07-08`** — Đã đưa ba danh sách mẫu, giả thiết tăng nghiêm ngặt và các giá trị \(q,k,T\) lên đề bài. Đây là một trong những cải tiến quan trọng nhất.
- **`lec12-s07-09b`** — Đã bổ sung dấu lấy ra, đẩy vào, số đếm từng lượt, trạng thái hết danh sách và điều kiện “còn phần tử” trong bất biến.

### 2.2. Những đề xuất mới được thực hiện một phần

- **`lec12-s07-00`** — Đã có dòng dẫn chung. Tuy nhiên, mục tiêu “thấy chỉ mục đổi thế nào khi dữ liệu tăng” chỉ bao quát tốt hai bài đầu.
- **`lec12-s07-02`** — Đã có hình trước và sau khi tách gốc, nhưng quy tắc chọn 19 và sự khác nhau giữa chép với chuyển vẫn chủ yếu nằm trong ví dụ cụ thể.
- **`lec12-s07-04`, `lec12-s07-05`** — Đã nêu hành động nối thùng tràn và điều kiện độ sâu trước khi tách. Còn thiếu quy ước đọc bit và lý do nhân đôi.
- **`lec12-s07-06`** — Hai bảng đã thống nhất đơn vị nghìn. Câu truy vấn vẫn viết 80 000, chưa có biểu diễn trực quan vị trí ngưỡng.
- **`lec12-s07-09`** — Đã bổ sung khởi tạo, cấu tạo cặp và điều kiện kết thúc. Còn thiếu loại đống, cách so sánh, xử lý danh sách rỗng và phạm vi của vòng đếm.
- **`lec12-s07-09b`** — Đã có kết luận về các bản sao của \(u\), nhưng chưa giải thích đủ vì sao kết luận đúng. Việc thay chú thích chi phí bằng `(1)`, `(2)` loại bỏ cách diễn đạt dễ gây hiểu sai trước đây, đồng thời làm mất thông tin giúp tự đọc công thức.

### 2.3. Những đề xuất vẫn chưa được thực hiện

- `lec12-s07-05b` — Giải thích số bit tự do và công thức đếm số mục cùng trỏ tới một thùng.
- `lec12-s07-07` — Minh họa trường hợp ứng viên vượt qua phép AND nhưng bị loại khi kiểm tra lại lương.
- `lec12-s07-08` — Câu hỏi gợi mở để sinh viên tự phát hiện ý tưởng chỉ cần nhìn đầu danh sách.
- `lec12-s07-09b` — Số thao tác thực tế gắn với công thức chi phí và một trường hợp không đủ ngưỡng.
- `lec12-s07-02`, `lec12-s07-05b`, `lec12-s07-07`, `lec12-s07-08` — Hai điểm chuyển giúp so sánh các phương pháp liên tiếp.

Storyboard chung đã bổ sung câu hỏi riêng cho mạch 7 và làm rõ liên kết từ mạch 6 sang mạch 7. Đây là tiến bộ về thiết kế tổng thể. Cần đưa tinh thần đó lên phần sinh viên thực sự nhìn thấy.

---

## 3. Góp ý cụ thể từng trang

### 3.1. `lec12-s07-00` — Để dòng dẫn bao quát đúng bốn bài

Dòng dẫn hiện tại khiến em chờ đợi cả bốn bài đều minh họa chỉ mục thay đổi khi dữ liệu tăng. Trong thực tế, hai bài cuối xử lý truy vấn trên dữ liệu đã cho.

Câu hỏi của mạch trong `storyboard-chung.md` đã phù hợp hơn với nội dung thực hành.

**Đề xuất thay dòng dẫn bằng câu trần thuật dưới 25 từ.**

> Bốn bài chạy tay giúp kiểm tra cách chỉ mục tổ chức dữ liệu và tìm đúng kết quả truy vấn.

Giữ bốn từ khóa, chia thành hai nhóm bằng khoảng cách hoặc xuống dòng.

- **Khi chèn** — Dựng B+-Tree · Tách thùng.
- **Khi tìm** — Bitmap theo khoảng · Ít nhất k trong q.

Sinh viên sẽ thấy trước cấu trúc hai nửa của buổi học mà trang tiêu đề vẫn nhẹ.

### 3.2. `lec12-s07-01`, `lec12-s07-02` — Từ sức chứa đến quy tắc tách

Việc ghi rõ sức chứa lá ở `lec12-s07-01` đã giải quyết vấn đề quan trọng nhất của đề bài. Tôi đồng ý giữ trang đề không có hình theo quyết định đã ghi trong storyboard chung.

Có thể thay hai câu mở đầu bằng cách diễn đạt ngắn hơn.

> B+-Tree rỗng, bậc 4. Nút trong tối đa 4 con. Lá chứa tối đa 3 khóa, nối sang lá kế.

Ở `lec12-s07-02`, hình gốc tạm là cải tiến rất tốt. Cần tận dụng chính hình này để giải thích **vì sao chọn 19**.

**Hình đề xuất**

Trong khung gốc tạm, đặt năm con trỏ theo thứ tự và chia bằng hai ngoặc.

- Ngoặc trái gom \(P_1,P_2,P_3\), phía dưới là `[2, 3]`, `[5, 7]`, `[11, 17]`.
- Ngoặc phải gom \(P_4,P_5\), phía dưới là `[19, 23]`, `[29, 31]`.
- Vẽ đường phân chia ngay giữa \(P_3\) và \(P_4\), đi qua mốc 19.
- Ghi nhãn ngắn “5 con, tối đa 4” và “3 trái, 2 phải”.

Ở khung sau, dùng hai kiểu đường dẫn khác nhau.

- Đường nét đứt từ 29 ở lá tới 29 ở nút trong. Giữ cả hai số.
- Đường liền từ 19 ở gốc cũ tới gốc mới. Mốc 19 rời tầng nút trong cũ, khóa dữ liệu 19 vẫn ở lá.

Thêm hai nhãn quy tắc ngắn.

> Tách lá — Chép đầu lá phải.
> Tách nút trong — Chuyển mốc phân cách.

Điểm cần học từ Thuật toán 12.20 là mốc ở nút trong phân chia hai nhóm con, còn khóa ở lá vẫn phải được giữ để tìm bản ghi.

### 3.3. `lec12-s07-03` — Hoàn thiện ý nghĩa của mốc 9

Trang này đã đạt mục tiêu trực quan khá tốt.

Có một điểm nhỏ trong mô tả hình. Storyboard nói ghi khoảng dưới từng con trỏ của nút `[5 | 9 | 11]`, nhưng chỉ liệt kê hai khoảng. Nút này có bốn con.

Khi dựng, nên thể hiện đủ bốn khoảng trong phạm vi nhánh trái của gốc 19.

- Nhỏ hơn 5.
- Từ 5 đến dưới 9.
- Từ 9 đến dưới 11.
- Từ 11 đến dưới 19.

Giữ đường tìm 8 hiện tại. Đặt thêm dấu nhỏ tại đầu khoảng chứa 9 để sinh viên thấy ngay trường hợp bằng mốc đi về bên phải.

Nếu hình quá chật, ưu tiên hai khoảng kề mốc 9 như phương án hiện tại và sửa mô tả thành “hai nhánh kề mốc 9”.

### 3.4. `lec12-s07-04` — Sửa quy tắc thùng tràn và cách đọc địa chỉ

**Đây là chỗ cần chỉnh về độ chính xác thuật toán.**

Cụm hiện tại:

> \(g_j=3\): nối thùng tràn.

có thể khiến sinh viên hiểu rằng cứ đạt độ sâu ba thì phải nối thùng tràn.

Ngay trong lời giải `lec12-s07-05`, sau lần chèn 19, thùng C có độ sâu ba nhưng chỉ chứa `[2]`. Nó vẫn còn hai chỗ.

Theo Thuật toán 12.28, phải xét thùng còn chỗ trước. Khi thùng đầy, nếu đã dùng hết các bit hoặc tất cả mã của thùng và mã mới trùng hoàn toàn thì dùng thùng tràn.

**Đề xuất rút gọn phần quy ước.**

> Mã băm viết 3 bit. Tra \(g\) bit đầu, thùng \(j\) chung \(g_j\) bit đầu. Thùng đầy, hết khả năng phân biệt thì nối thùng tràn.

Giữ công thức băm, sức chứa và trạng thái ban đầu. Rút gọn các yêu cầu (a)–(c) để dành chỗ cho quy ước này.

Có thể minh họa bằng một hàng số ngay trong bảng lời giải `lec12-s07-05`, tránh thêm hình vào trang đề.

> Khóa 11 có mã `011`. Các địa chỉ lần lượt là `0`, `01`, `011`.

Đây là ví dụ rất ngắn nhưng giúp sinh viên hiểu bảng đang phát triển về phía nào.

### 3.5. `lec12-s07-05` — Giải thích vì sao phải nhân đôi

Cột “Trước tách” đã thực hiện đúng đề xuất trước. Ba phép so sánh bằng nhau tạo thành một mẫu dễ nhận thấy.

Cần thêm một câu kết luận để sinh viên biết cách áp dụng mẫu đó.

> Khi còn tách được, độ sâu thùng bằng độ sâu bảng thì nhân đôi bảng.

Có thể rút gọn tiêu đề bảng để giữ giới hạn số từ.

**Chi tiết trực quan nên bổ sung trong dòng chèn 19**

Trước khi tách, thùng C tương ứng với địa chỉ `01` và chứa `[2, 3, 11]`. Khóa 19 cũng cần vào C.

Đặt hai dòng địa chỉ ngay cạnh nhau.

- `010` ứng với `[2]`.
- `011` ứng với `[3, 11, 19]`.

Gạch chân bit cuối vừa được sử dụng để phân biệt.

Sinh viên sẽ nhìn thấy địa chỉ `01` ban đầu chỉ có một mục. Muốn hai nhóm bản ghi có hai nơi để tra, cần tạo thêm một bit địa chỉ.

Đó là lý do của phép nhân đôi. Phần giải thích này chuẩn bị trực tiếp cho trường hợp B đã có bốn mục ở trang sau.

### 3.6. `lec12-s07-05b` — Làm cho phép tính số mục có thể đọc bằng mắt

**Đây là trang được chỉnh sửa tốt nhất của bài băm.** Hai khung trước và sau 29 cùng ô nét đứt cho 31 đã tách bạch ba trạng thái cần quan sát.

Phần còn thiếu nằm ở biểu thức:

\[
2^{3-1}=4 \quad\longrightarrow\quad 2^{3-2}=2.
\]

Sinh viên thấy kết quả đúng nhưng chưa chắc tự giải thích được phép trừ trong số mũ.

**Hình đề xuất**

Giữ nguyên các địa chỉ số đã được chọn, không cần đưa ký hiệu dấu sao trở lại.

- Trước khi tách, liệt kê `100`, `101`, `110`, `111`. Khoanh chung bit đầu 1. Hai bit còn lại có thể thay đổi.
- Sau khi tách, gom `100`, `101` thành nhóm B, khoanh hai bit đầu `10`.
- Gom `110`, `111` thành nhóm E, khoanh hai bit đầu `11`.
- Ghi “2 bit tự do” ở khung trước và “1 bit tự do” ở mỗi nhóm sau.

Đặt công thức tổng quát cạnh hình.

\[
\underbrace{2^{g-g_j}}_{\text{số mục trỏ tới thùng }j}
\]

Mỗi bit chưa cố định có hai lựa chọn. Hai bit tự do tạo bốn địa chỉ, một bit tự do tạo hai địa chỉ.

Nên đặt số 4 ngay cạnh bốn đường nối vào B và hai số 2 cạnh hai nhóm đường nối sau tách. Như vậy sinh viên tránh hiểu nhầm rằng tổng số mục của bảng giảm từ bốn xuống hai.

Phép kiểm tra tổng tám mục hiện tại nên giữ nguyên.

### 3.7. `lec12-s07-06`, `lec12-s07-07` — Cho thấy vì sao phải kiểm tra lại ứng viên

Hai bảng trên `lec12-s07-06` đã thống nhất đơn vị. Nên viết luôn ngưỡng truy vấn là **80 nghìn** để sinh viên so sánh trực tiếp với các số trong bảng.

Ở `lec12-s07-07`, sáu hàng bitmap đều chính xác. Cách căn cột lương với từng bit rất phù hợp.

Điểm cần sửa từ vòng trước vẫn còn nguyên. Bản ghi 7 và 10 có lương dưới 80 nghìn nhưng thuộc S4. Cả hai đều không thuộc Finance, nên đã bị loại trong phép AND.

Chúng minh họa được S4 rộng hơn điều kiện truy vấn, nhưng chưa minh họa được việc loại một ứng viên sau khi đọc lương.

**Đề xuất thêm một phép thử ngay trên dữ liệu hiện có.**

> Nếu tăng ngưỡng lên 85 nghìn, hàng AND có đổi không?

Trong bảng, kẻ viền đậm xuyên suốt cột 2 và 9. Dưới bảng đặt hai dòng kết quả ngắn.

- Ngưỡng 80 nghìn — Giữ bản ghi 2 và 9.
- Ngưỡng 85 nghìn — Giữ bản ghi 2, loại bản ghi 9.

Có thể thay câu lời giải hiện tại bằng hai dòng này cùng nhãn “AND cho ứng viên”.

Đây là một phép thử rất hiệu quả vì hàng AND hoàn toàn giống nhau, nhưng kết quả cuối thay đổi. Sinh viên tự quan sát được giá trị của bước kiểm tra lại.

Nếu còn diện tích ở `lec12-s07-06`, biểu diễn riêng S4 bằng một đoạn bắt đầu tại 70, có vạch đứt ở 80 và phần từ 70 đến dưới 80 được đánh dấu. Không cần thêm một trục số lớn cho cả bốn khoảng.

### 3.8. `lec12-s07-08` — Tạo bước khám phá trước khi giới thiệu đống

Việc bổ sung ba danh sách mẫu đã giải quyết một hạn chế lớn của bản trước. Sinh viên nay có đủ đầu vào để thử giải bài bằng tay.

Theo storyboard chung, Thuật toán 12.39 được dành cho sinh viên tự xây dựng trong buổi bài tập. Vì vậy, trang đề cần tạo cơ hội để họ phát hiện ra nguyên lý của thuật toán.

**Đề xuất trình bày ba danh sách thành ba hàng căn cột.**

```text
data     [1] [2]
clean    [1] [3]
base     [2] [3]
```

Khoanh nhẹ phần tử đầu của mỗi hàng. Không vẽ đống hoặc đánh dấu sẵn kết quả.

Đặt câu hỏi gợi mở:

> Muốn tìm mã nhỏ nhất còn lại, cần nhìn đâu?

Sinh viên sẽ nhận ra chỉ cần nhìn ba đầu danh sách. Khi số danh sách lớn, nhu cầu duy trì phần tử nhỏ nhất dẫn tự nhiên tới đống.

Trang hiện có 59 từ theo số đếm dự kiến. Có thể rút phần nhắc lại về chi phí thành một dòng công thức hiển thị để dành chỗ cho câu hỏi.

Ngoài ra, nên ghi đầy đủ \(1\le k\le q\) như giả thiết của Thuật toán 12.39.

### 3.9. `lec12-s07-09` — Làm cho thuật toán có thể tự chạy trên dữ liệu mới

**Đây vẫn là trang cần sửa trước nhất.**

Bốn bước hiện tại đã tiến bộ so với bản trước. Tuy nhiên, có ba điểm dễ dẫn tới cài đặt sai.

**Thứ nhất, chưa xác định loại đống.**

Đống phải là đống nhỏ nhất theo mã tài liệu. Tên danh sách nguồn dùng để biết nơi lấy phần tử tiếp theo.

**Thứ hai, cụm “mọi phần tử bằng đỉnh” dễ gây hiểu sai.**

Hai phần tử `(1, data)` và `(1, clean)` khác nhau nếu so sánh cả cặp. Chúng phải được gom chung vì có cùng mã tài liệu.

**Thứ ba, chưa thể hiện rõ hai vòng lặp.**

Sinh viên cần giữ cố định mã đang xét, đặt lại bộ đếm cho mỗi mã mới và bổ sung ngay sau từng lần lấy nếu danh sách còn phần tử.

**Đề xuất thay nội dung thuật toán bằng hai bước chính.**

1. Vun đống nhỏ nhất theo mã, mỗi danh sách khác rỗng góp (mã đầu, nguồn).
2. Lặp khi còn đỉnh.

   \[
   u\gets\text{mã đỉnh},\qquad \text{đếm}\gets0
   \]

   - Còn đỉnh mang \(u\) thì lấy, tăng đếm, thêm mã kế cùng nguồn nếu còn.
   - \(\text{đếm}\ge k\) thì xuất \(u\).

Cách tổ chức này giữ được nội dung gần giới hạn 40 từ nhờ đưa phép khởi tạo vào công thức hiển thị.

Quan trọng hơn, phần thụt dòng cho thấy việc xuất chỉ diễn ra sau khi đã lấy hết các phần tử cùng mã.

### 3.10. `lec12-s07-09b` — Nối hình chạy với chứng minh và chi phí

Trang đã có đủ ba lượt chạy. Dấu lấy ra, bổ sung và trạng thái `d hết` là những chi tiết có giá trị. Cần hoàn thiện ba điểm sau.

#### A. Chứng minh tại sao đếm đúng

Câu hiện tại:

> Mọi bản sao \(u\) ở đầu danh sách.

còn thiếu thời điểm và lý do.

Mệnh đề này đúng khi \(u\) là mã nhỏ nhất còn lại, ở đầu lượt xét mã đó.

Đề xuất thay phần chữ bằng hai câu ngắn.

> **Bất biến:** Đống giữ đầu chưa xét của mỗi danh sách còn phần tử.
> **Đếm đúng:** Mã nhỏ nhất chỉ ở đầu, mỗi danh sách góp tối đa một lần.

Minh họa ngay ở lượt đầu bằng việc giữ ba hàng danh sách mẫu cạnh nhau hoặc lồng chúng vào khung đầu.

- `data` và `clean` đều bắt đầu bằng 1.
- `base` đã bắt đầu bằng 2.
- Vì `base` tăng nghiêm ngặt, không còn số 1 nào nằm phía sau 2.

Sinh viên sẽ hiểu tại sao sau khi lấy hai số 1 có thể kết thúc lượt đếm này.

#### B. Cho thấy một trường hợp không được xuất

Cả ba lượt hiện tại đều đếm được hai và đều xuất. Sinh viên có thể chạy đúng ví dụ mà chưa hiểu tác dụng của phép kiểm tra ngưỡng.

Chỉ cần thêm một câu hỏi phụ.

> Nếu \(k=3\), xuất mã nào?

Đáp án là không có mã nào. Giữ nguyên toàn bộ hình, chỉ thay ngưỡng.

Nên đặt ký hiệu đống rỗng ở cuối khung thứ ba để khép kín quá trình.

#### C. Gắn số thao tác thật với công thức

Nhãn `(1)`, `(2)` hiện không đủ thông tin. Đặc biệt, `lec12-s07-09` đang có bốn bước, nên sinh viên có thể hiểu rằng số hạng thứ hai chỉ tính bước lấy phần tử.

Nếu sửa trang trước thành hai bước chính như đề xuất, hai nhãn này sẽ tương ứng chính xác với hai phần của thuật toán.

Tuy vậy, chú thích có ý nghĩa trực tiếp vẫn dễ đọc hơn.

\[
\underbrace{O(q)}_{\text{vun đống}}
+
\underbrace{O(T\log q)}_{\text{lấy và bổ sung}}
\]

Gắn các số sau vào ba khung hình.

- Lượt 1 — Lấy 2, thêm 2.
- Lượt 2 — Lấy 2, thêm 1.
- Lượt 3 — Lấy 2, thêm 0.

Dưới công thức ghi ngắn:

\[
q=3,\qquad T=6,\qquad
\text{lấy}=6,\qquad \text{thêm}=3.
\]

Mỗi phần tử được lấy đúng một lần. Sau khởi tạo, mỗi lần lấy tạo nhiều nhất một lần bổ sung. Đống luôn có nhiều nhất \(q\) phần tử. Ba nhận xét này giải thích được số hạng \(O(T\log q)\).

Không cần bổ sung công thức thời gian đọc đĩa vì đề bài chỉ yêu cầu chi phí theo \(q,T\).

---

## 4. Cải thiện mạch dẫn dắt giữa bốn bài

### 4.1. `lec12-s07-02`, `lec12-s07-05b` — Khai thác việc dùng cùng mười khóa

Đây vẫn là cơ hội tốt nhất để liên kết hai bài đầu với câu hỏi trung tâm của Bài 12 về lựa chọn chỉ mục.

Sau khi dựng xong bảng băm, đặt câu hỏi:

> Các khóa từ 5 đến 11 nằm ở đâu trong hai cấu trúc vừa dựng?

Sử dụng đúng cây sau câu (a) ở `lec12-s07-02`, trước khi chèn thêm 9, 10, 8.

- Trên cây, ba khóa 5, 7, 11 nằm trong hai lá liên tiếp `[5, 7]` và `[11, 17]`.
- Trên bảng băm cuối, chúng nằm ở ba thùng B, E và D.

Có thể chỉ cần khoanh ba khóa này trên hai hình hiện có, dùng cùng một kiểu viền.

Qua đó, sinh viên nhận ra thứ tự khóa được duy trì trong cây và bị phân tán sau phép băm. Không nên suy trực tiếp số lần đọc đĩa từ số lá hoặc số thùng chứa kết quả, vì còn phải xét đường tìm và cách xác định những thùng cần tra.

### 4.2. `lec12-s07-07`, `lec12-s07-08` — Từ phép AND đến đếm điều kiện

Kết thúc bài bitmap bằng một câu hỏi chuyển tiếp ngắn.

> Có ba điều kiện, chỉ cần thỏa hai. AND cả ba có được không?

Sang `lec12-s07-08`, cho sinh viên nhìn ba danh sách vừa được bổ sung.

Nếu lấy giao cả ba danh sách, không có tài liệu nào. Nếu đếm số danh sách chứa từng mã, cả ba tài liệu đều đạt ngưỡng hai.

Sự khác biệt này giải thích ngay vì sao bài cuối cần bộ đếm và vì sao phép giao thông thường chưa giải quyết được bài toán.

### 4.3. Giữ nguyên 12 trang và 60 phút

Hai trang lời giải bổ sung `lec12-s07-05b` và `lec12-s07-09b` đang được sử dụng đúng mục đích. Tôi đề nghị tiếp tục giữ ngoại lệ số trang đã được duyệt.

Có thể cải thiện bằng cách thay chữ, bố trí lại nhãn và tận dụng dữ liệu hiện có, không cần thêm trang.

Khi dựng ở kích thước 1280 × 720, cần kiểm tra đặc biệt ba trang.

- `lec12-s07-02` — Bảng bốn lần tách và hai trạng thái gốc phải đủ lớn để phân biệt vị trí 19, 29 và năm con trỏ.
- `lec12-s07-05b` — Giữ cố định tám địa chỉ, làm nổi bật các đường nối thay đổi. Tránh vẽ lại toàn bộ phần không đổi ở cả hai khung.
- `lec12-s07-09b` — Dùng ba khung đồng dạng, đặt nhãn số thao tác ngay dưới từng khung, tránh để công thức và chứng minh tranh diện tích với hình.

Hiện mới có mô tả storyboard, nên chưa thể xác nhận độ đọc được của chữ, khoảng cách giữa các đường nối và khả năng quan sát từ cuối lớp.

---

## 5. Thứ tự ưu tiên chỉnh sửa

1. **`lec12-s07-09`, `lec12-s07-09b`** — Xác định đống nhỏ nhất theo mã, thể hiện hai vòng lặp, xử lý danh sách hết, hoàn thiện lý do đếm đúng và liên kết chi phí với số thao tác. Đây là thuật toán sinh viên phải tự xây dựng lần đầu.
2. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`** — Sửa điều kiện nối thùng tràn, nhắc quy ước tiền tố, giải thích nguyên nhân nhân đôi và số bit tự do.
3. **`lec12-s07-00`, `lec12-s07-05b`, `lec12-s07-07`, `lec12-s07-08`** — Làm rõ mục tiêu của hai nửa buổi thực hành và bổ sung hai điểm chuyển giữa các phương pháp.
4. **`lec12-s07-02`** — Làm rõ quy tắc chia năm con và lý do chọn 19 làm mốc phân cách.
5. **`lec12-s07-06`, `lec12-s07-07`** — Thống nhất cách viết đơn vị, thêm phép thử ngưỡng 85 nghìn để minh họa bước kiểm tra lại.

## 6. Chấm điểm bản sau chỉnh sửa

So với vòng trước, tiến bộ rõ nhất nằm ở khả năng theo dõi trạng thái trung gian và chạy lại ví dụ. Ba tiêu chí Ý đồ của mạch, Hiểu trực quan thuật toán và Liên kết ví dụ–toán vẫn chưa đạt mức 9 vì những khoảng trống đã chỉ ra trong phần Kể lại như sinh viên.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 9,0 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,5 |
