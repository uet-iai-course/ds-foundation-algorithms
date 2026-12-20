# Nhận xét của Codex: storyboard mạch 7 "— Bài tập trên lớp", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `40efb49` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo góp ý storyboard Bài 12 — Mạch 7. Bài tập trên lớp

## 1. Kể lại như sinh viên

*Phần này chỉ sử dụng nội dung “Mặt trang” và mô tả các hình dự kiến. Em chưa sử dụng lời giải trong ghi chú bài giảng hay phần giải thích dành cho giảng viên.*

### 1.1. Ý đồ của phần này

Em được thực hành bốn cách tổ chức và tìm kiếm dữ liệu. Hai bài đầu cho cùng mười khóa để em dựng cây và bảng băm, hai bài sau yêu cầu tìm những bản ghi hoặc tài liệu thỏa điều kiện.

Vì sao cần bốn cách này, chúng giúp giảm công việc tìm kiếm như thế nào và khi nào nên dùng từng cách thì **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 1.2. Các phương pháp và thuật toán

#### Bài 1. Chèn vào B+-Tree — `lec12-s07-01` đến `lec12-s07-03`

**Ý tưởng.** Em giữ các khóa theo thứ tự trong các lá, khi một lá quá đầy thì chia thành hai lá và đưa một khóa lên cha để phân biệt chúng.

**Em chạy thuật toán như sau.**

1. Chèn lần lượt các khóa vào cây rỗng.
2. Khi chèn 7, em chia thành hai lá `[2, 3]` và `[5, 7]`, tạo gốc chứa 5.
3. Khi chèn 17 và 23, em tiếp tục chia lá, đưa 11 và 19 lên cha.
4. Khi chèn 31, em chia lá lần nữa. Gốc có năm con nên cũng phải tách, 19 trở thành gốc mới.
5. Chèn 9 vào lá chứa 5 và 7 thì vẫn còn chỗ.
6. Chèn 10 khiến lá này tách đôi, cha nhận thêm 9.
7. Chèn 8 vào lá chứa 5 và 7 thì không phải tách nữa.

**Vì sao cách này có tác dụng?** Nhìn cây cuối, em thấy các khóa vẫn được sắp thứ tự. Các khóa ở cha có vẻ giúp em biết nên đi về nhóm khóa nào.

Tuy nhiên, những điều sau **không rút ra được từ trang chiếu** (`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`).

- Vì sao được phép có bốn con trỏ nhưng lá có bốn khóa lại phải tách?
- Khi khóa bằng một mốc ở cha, em đi sang trái hay sang phải?
- Vì sao khi tách lá, khóa 9 vẫn nằm ở lá, còn khi tách gốc, khóa 19 lại biến mất khỏi mức nút trong cũ?
- Vì sao chọn 19 để đưa lên gốc mới, thay vì 11?

Đây là phương pháp đầu tiên nên em chưa có phương pháp trước để so sánh.

#### Bài 2. Băm mở rộng — `lec12-s07-04`, `lec12-s07-05`

**Ý tưởng.** Em biến mỗi khóa thành một mã nhị phân ngắn rồi dùng mã đó để phân các khóa vào những thùng có sức chứa giới hạn.

**Em chạy được đến mức sau.**

1. Chia từng khóa cho tám, lấy số dư rồi viết thành ba chữ số nhị phân.
2. Chèn lần lượt các khóa, mỗi thùng chứa tối đa ba bản ghi.
3. Khi chèn 7, em thấy xuất hiện hai thùng A và B.
4. Khi chèn 17 rồi 19, em thấy xuất hiện thêm C rồi D, độ sâu của bảng tăng dần.
5. Khi chèn 29, thùng B được tách thành B và E nhưng độ sâu của bảng giữ nguyên.
6. Cuối cùng, em đặt 31 vào E.

**Khác B+-Tree ở đâu?** Cây giữ thứ tự các khóa, còn bảng băm có thể đặt những khóa cách xa nhau như 3, 11 và 19 vào cùng một thùng.

**Vì sao cách này tìm được đúng thùng?** Em có thể đoán các khóa có một phần mã giống nhau được xếp chung. Nhưng cách đọc mã để chọn thùng, cách xác định những mục cùng trỏ tới một thùng và điều kiện nhân đôi bảng thì **không rút ra được từ trang chiếu** (`lec12-s07-04`, `lec12-s07-05`).

Em đọc được kết quả từng lần tách, nhưng chưa đủ thông tin để tự làm lại nếu đổi dãy khóa.

#### Bài 3. Bitmap Index theo khoảng lương — `lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em dùng một hàng dấu cho mỗi khoảng lương, mỗi vị trí cho biết bản ghi tương ứng có thuộc khoảng đó hay không.

**Em chạy thuật toán như sau.**

1. Đánh số mười hai giảng viên theo thứ tự đã cho.
2. Với mỗi khoảng lương, em đánh 1 ở những vị trí thuộc khoảng và 0 ở các vị trí còn lại.
3. Em lập thêm một hàng đánh dấu những người thuộc khoa Finance.
4. Em giữ những vị trí được đánh dấu ở cả hàng Finance và hàng lương từ 70 nghìn trở lên.
5. Em đọc lại lương thật của hai người còn lại vì đề yêu cầu từ 80 nghìn trở lên.
6. Wu nhận 90 nghìn, Singh nhận 80 nghìn, nên cả hai đều đạt.

**Vì sao cách này có tác dụng?** Người có lương từ 80 nghìn chắc chắn thuộc nhóm từ 70 nghìn trở lên. Em có thể loại những người ngoài nhóm đó trước, sau đó kiểm tra chính xác những người còn lại.

**Khác bảng băm ở đâu?** Bảng băm giúp em chọn nơi tìm một khóa. Bitmap giúp em kết hợp nhiều điều kiện bằng cách đối chiếu những vị trí tương ứng.

Đây là bài em có thể tự kể lại đầy đủ nhất. Điều còn khó nhìn là chính xác bit nào ứng với mức lương nào khi phải tự đếm trên chuỗi mười hai chữ số.

#### Bài 4. Tìm tài liệu chứa ít nhất k trong q từ khóa — `lec12-s07-08`, `lec12-s07-09`

**Ý tưởng.** Em trộn các danh sách tài liệu theo từng từ khóa, đếm xem mỗi mã tài liệu xuất hiện trong bao nhiêu danh sách.

**Em hiểu cách chạy như sau.**

1. Lấy phần tử đầu của từng danh sách và đưa vào đống.
2. Xem mã tài liệu ở đỉnh đống.
3. Lấy ra những phần tử có cùng mã đó và đếm chúng.
4. Đưa phần tử kế tiếp vào đống.
5. Nếu số đếm đạt ngưỡng yêu cầu, em xuất mã tài liệu đó.
6. Lặp lại với mã tài liệu tiếp theo.

Trong hình, em thấy tài liệu 1 xuất hiện ở cả `data` và `clean`. Lấy hai số 1 ra thì đếm được hai, nên xuất tài liệu 1.

**Khác Bitmap Index ở đâu?** Bài trước xét những vị trí cùng được đánh dấu ở hai hàng. Bài này đếm số danh sách chứa một mã và có thể chấp nhận tài liệu chỉ khớp một phần các từ khóa.

**Vì sao cách này đếm đúng?** Những điểm sau **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09`).

- Vì sao phải lấy mã nhỏ nhất trước?
- Khi lấy ra hai phần tử, phải bổ sung phần tử từ những danh sách nào?
- Vì sao có thể chắc chắn rằng không còn một số 1 nào chưa được đếm?
- Nếu một danh sách có hai số 1 thì có được tính thành hai từ khóa không?
- Khi một danh sách hết phần tử, thuật toán tiếp tục hay dừng?

Em hiểu mục đích của phép đếm, nhưng chưa thể tự giải thích vì sao thuật toán luôn cho kết quả đúng như đề bài yêu cầu.

### 1.3. Các công thức và ký hiệu chính

#### B+-Tree — `lec12-s07-01`, `lec12-s07-02`

- **\(n=4\)** là số con trỏ tối đa của một nút. Khi gốc có năm con, em biết phải tách gốc.
- Quan hệ giữa số con trỏ và số khóa tối đa ở lá **không rút ra được từ trang chiếu** (`lec12-s07-01`). Em chỉ suy đoán giới hạn ba khóa từ các lần tách trong lời giải.

#### Băm mở rộng — `lec12-s07-04`, `lec12-s07-05`

- **\(h(x)=x\bmod 8\)** lấy số dư khi chia khóa cho tám. Kết quả nằm từ 0 đến 7, có thể viết bằng ba bit. Chẳng hạn, 11 chia tám dư ba, nên mã là `011`.
- **\(g=0\)** là giá trị ban đầu của một đại lượng tăng dần trong quá trình chèn.
- **\(g_j=3\)** liên quan đến điều kiện dừng của từng thùng.

Chính xác \(g\) và \(g_j\) đo bao nhiêu bit, lấy những bit nào và dùng kết quả để quyết định thao tác gì thì **không rút ra được từ trang chiếu** (`lec12-s07-04`, `lec12-s07-05`).

#### Bitmap Index — `lec12-s07-06`, `lec12-s07-07`

- **S1–S4** chia tiền lương thành bốn khoảng. Mỗi bản ghi được đánh dấu ở đúng một khoảng.
- **Finance AND S4** giữ một vị trí nếu cả hai hàng đều có bit 1 tại vị trí đó.
- Kết quả `010000001000` chỉ ra hai bản ghi cần kiểm tra là 2 và 9. Em đối chiếu lại lương thật với ngưỡng 80 nghìn để trả lời truy vấn.

Em hiểu được cả ý nghĩa lẫn cách sử dụng kết quả của phép toán này.

#### Trộn danh sách đảo — `lec12-s07-08`, `lec12-s07-09`

- **\(L(x_i)\)** là danh sách tài liệu ứng với từ khóa thứ \(i\).
- **\(q\)** là số từ khóa được hỏi. **\(k\)** là số từ tối thiểu một tài liệu phải chứa.
- **\(T=\sum_i |L(x_i)|\)** cộng số phần tử của tất cả danh sách. Một tài liệu có thể được tính nhiều lần nếu xuất hiện trong nhiều danh sách.
- **\(\text{đếm}\ge k\)** nghĩa là chỉ xuất tài liệu khi số lần đếm đạt ngưỡng.
- **\(O(q)\)** là chi phí tạo đống ban đầu từ các phần tử đầu.
- **\(O(\log q)\)** là chi phí một lần lấy ra hoặc chèn vào đống có quy mô \(q\).
- **\(O(q+T\log q)\)** gồm công khởi tạo và công xử lý các phần tử trong các danh sách.

Em có thể ghép các thành phần của công thức chi phí theo lời nhắc ở đề. Nhưng vì sao tổng cộng chỉ cần xử lý từng phần tử một lượt và vì sao đống không lớn hơn số danh sách thì **không rút ra được từ trang chiếu** (`lec12-s07-09`).

---

## 2. Nhận xét tổng thể sau khi đối chiếu với tài liệu nguồn

Mạch này có nền tảng tốt. Bốn bài tập đi từ thao tác trên cấu trúc đã học đến tự xây dựng một thuật toán mới. Việc dùng lại cùng mười khóa cho B+-Tree và băm mở rộng đặc biệt có giá trị sư phạm.

**Điểm yếu lớn nhất là sinh viên thường nhìn thấy trạng thái sau khi thuật toán chạy nhưng chưa nhìn thấy quyết định tạo ra trạng thái đó.**

Qua đối chiếu với `storyboard-chung.md` và `ghi-chu.md`, có ba khoảng trống cần ưu tiên.

1. **`lec12-s07-04`, `lec12-s07-05` — Lời giải băm chưa đáp ứng đủ đề bài.** Đề yêu cầu tính mã băm và ghi các mục của bảng địa chỉ sau mỗi lần tách. Trang lời giải hiện chưa thể hiện hai phần này.
2. **`lec12-s07-08`, `lec12-s07-09` — Thuật toán mới thiếu phần giải thích tính đúng.** Theo storyboard chung, thuật toán này được dành riêng cho sinh viên tự dựng ở phần bài tập. Vì vậy trang lời giải là nơi đầu tiên sinh viên được nhìn thấy thuật toán hoàn chỉnh.
3. **`lec12-s07-01`, `lec12-s07-02` — Chưa nhìn thấy quá trình tách lan lên cha.** Đây là bước khó nhất của bài cây, nhưng lại được nén vào một ô của bảng.

Tôi đã tính lại các mã băm, trạng thái thùng, các hàng bitmap và đối chiếu hai cây kết quả với quy tắc trong ghi chú. **Các kết quả số đang trình bày đều đúng.** Vấn đề chính nằm ở thông tin trung gian và cách biểu diễn.

## 3. Góp ý cụ thể từng trang

### 3.1. `lec12-s07-00` — Cho sinh viên một câu hỏi xuyên suốt

**Vấn đề**

Dòng dẫn hiện tại liệt kê bốn việc phải làm. Sinh viên biết lịch hoạt động nhưng chưa thấy lý do bốn bài được đặt cạnh nhau.

Trong bảng mạch của storyboard chung, mạch 7 cũng đang để trống câu hỏi của mạch. Đây là cơ hội nối phần thực hành với câu hỏi trung tâm của Bài 12 về việc giảm số khối phải đọc.

**Đề xuất thay dòng dẫn**

> Khi thêm dữ liệu, chỉ mục thay đổi thế nào? Khi tìm kiếm, nó giúp ta bỏ qua những dữ liệu nào?

**Hình đề xuất**

Chia mặt trang thành hai nhóm nằm cạnh nhau.

- **Khi chèn dữ liệu:** một lá cây đang đầy và một thùng đang đầy. Bên dưới ghi “Cùng mười khóa”.
- **Khi tìm dữ liệu:** mười hai ô bitmap có hai ô được khoanh, bên cạnh là ba danh sách tài liệu có các mã trùng nhau.

Dùng hai câu hỏi ngắn dưới hai nhóm hình.

- “Phải tách ở đâu?”
- “Còn phải kiểm tra gì?”

Cách mở đầu này giúp sinh viên hình dung được cả điểm bắt đầu lẫn đích đến của buổi thực hành.

### 3.2. `lec12-s07-01` — Làm rõ sức chứa trước khi yêu cầu dựng cây

**Vấn đề**

Câu “mỗi nút tối đa bốn con trỏ” đúng theo định nghĩa, nhưng chưa đủ để sinh viên lần đầu tự quyết định thời điểm tách lá.

Một nhầm lẫn rất tự nhiên là cho phép lá chứa bốn khóa rồi mới tách khi chèn khóa thứ năm. Sai lầm này làm sai toàn bộ bài.

**Đề xuất**

Thay câu giới thiệu bằng hai dòng ngắn.

> B+-Tree bậc 4. Nút trong có tối đa 4 con.
> Lá chứa tối đa 3 khóa và một con trỏ sang lá kế.

**Hình đề xuất**

Vẽ một lá mẫu gồm ba ô khóa `[2 | 3 | 5]` và một ô riêng có mũi tên nối sang lá tiếp theo. Đặt khóa 7 ở phía trên với dấu hỏi tại vị trí định chèn.

Sinh viên cần nhìn thấy nguyên nhân lá đầy trước khi tự thực hiện phép tách. Hình này vẫn để sinh viên tự tìm cách chia lá và chọn khóa đưa lên.

### 3.3. `lec12-s07-02` — Biến lần chèn 31 thành trọng tâm trực quan

**Vấn đề**

Bảng hiện nay ghi các lá vừa tách và khóa lên cha. Đề bài lại yêu cầu ghi cây sau mỗi lần tách nút. Sinh viên có thể chép đúng bốn dòng của bảng mà vẫn chưa biết dựng các nút cha trung gian.

Lần chèn 31 đặc biệt quan trọng vì nó chứa hai thao tác tách liên tiếp.

**Đề xuất hình 1 — Vết thay đổi của gốc**

Giữ bảng ngắn, thêm trạng thái của gốc sau mỗi lần chèn gây tách.

- Chèn 7, gốc `[5]`, hai con.
- Chèn 17, gốc `[5 | 11]`, ba con.
- Chèn 23, gốc `[5 | 11 | 19]`, bốn con.
- Chèn 31, gốc tạm `[5 | 11 | 19 | 29]`, năm con.

Ở dòng cuối, khoanh số năm và đặt bên cạnh nhãn “Vượt 4 con”.

**Đề xuất hình 2 — Hai lần tách khi chèn 31**

Dùng ba khung tĩnh đặt cùng một hàng.

1. **Lá đầy.** Lá `[19, 23, 29]` nhận thêm 31.
2. **Tách lá.** Hai lá mới là `[19, 23]` và `[29, 31]`. Vẽ đường nét đứt từ 29 ở lá phải lên vị trí mới của nó trong cha. Ghi “Chép 29”.
3. **Tách gốc.** Gốc mới `[19]`, hai nút trong `[5 | 11]` và `[29]`. Vẽ đường liền đưa 19 từ nút trong cũ lên gốc mới. Ghi “Chuyển 19”.

Giữ hình cây hoàn chỉnh đã dự kiến làm trạng thái cuối.

**Điều sinh viên cần tự nói được sau khi xem hình**

> Tách lá thì chép mốc nhỏ nhất của lá phải lên cha. Tách nút trong thì chuyển mốc phân chia hai nhóm con lên trên.

Đây là sự phân biệt quan trọng nhất của Thuật toán 12.20 trong ghi chú.

### 3.4. `lec12-s07-03` — Cho thấy vì sao 8 và 9 đi về hai phía khác nhau

**Điểm tốt**

Hình dự kiến đã tô khóa 9 ở cha và lá `[9, 10]`. Đây là lựa chọn đúng vì giúp sinh viên nhận ra thao tác chép khóa lên cha.

**Vấn đề**

Hình cuối chưa thể hiện rõ khóa 8 được định tuyến như thế nào sau khi xuất hiện mốc 9.

**Đề xuất hình**

Giữ toàn bộ cây cuối nhưng làm nổi bật phần cây con bên trái của gốc. Dưới nút `[5 | 9 | 11]`, ghi khoảng giá trị trên từng nhánh bằng nhãn ngắn.

- Nhỏ hơn 5.
- Từ 5 đến dưới 9.
- Từ 9 đến dưới 11.
- Từ 11 đến dưới 19.

Vẽ đường tìm khóa 8 từ gốc đến lá `[5, 7, 8]`. Kẻ một vạch phân cách rõ giữa lá này và `[9, 10]`.

Có thể thay dòng kể kết quả câu (d) bằng lời giải thích ngắn hơn và có giá trị khái quát hơn.

> 8 nhỏ hơn mốc 9 nên vào lá `[5, 7]`.

Nhờ đó sinh viên được thực hành cả phép tìm đường đi trong cây khi thực hiện phép chèn.

### 3.5. `lec12-s07-04` — Làm rõ cách đọc mã băm

**Vấn đề**

Đây là trang đề dễ khiến sinh viên mắc lỗi quy ước nhất.

Việc lấy số dư khi chia tám thường gợi sinh viên nghĩ đến ba bit cuối của khóa. Sau khi đã có chuỗi ba bit, thuật toán trong bài lại dùng các bit **từ trái sang phải** để chọn mục của bảng địa chỉ.

Nếu không nói rõ, sinh viên có thể thực hiện một quy ước khác và thu được cả bảng băm khác.

**Đề xuất thay phần quy ước**

> Đọc mã băm từ trái sang phải. Bảng dùng \(g\) bit đầu, thùng \(j\) dùng chung \(g_j\) bit đầu.

Quy ước giới hạn ba bit cần nói rõ hành động khi hết khả năng phân biệt.

> Hết bit để tách thì dùng thùng tràn.

Theo Thuật toán 12.28, cũng cần xét trường hợp toàn bộ mã băm trong thùng và mã mới trùng nhau khi thùng đầy.

**Hình đề xuất**

Dùng riêng khóa 11 làm mẫu đọc mã.

- Khóa `11`.
- Số dư `3`.
- Mã băm gồm ba ô `0 | 1 | 1`.
- Ngoặc dưới ô đầu ghi “1 bit”.
- Ngoặc dưới hai ô đầu ghi “2 bit”.
- Ngoặc dưới cả ba ô ghi “3 bit”.

Hình này cho sinh viên thấy cùng một mã có thể được dùng ở nhiều độ sâu mà vẫn để họ tự tính các khóa còn lại.

### 3.6. `lec12-s07-05` — Ưu tiên vẽ bảng địa chỉ và lần tách không nhân đôi

**Đây là trang cần sửa nhiều nhất trong mạch.**

Bảng hiện tại cho biết bên trong các thùng có gì. Thành phần đặc trưng của băm mở rộng là bảng địa chỉ có nhiều mục cùng trỏ đến một thùng lại chưa xuất hiện.

#### Bổ sung kết quả câu (a)

Đặt một dải hai hàng thẳng cột trên đầu trang, dùng phông chữ đơn cách.

```text
Khóa    2    3    5    7   11   17   19   23   29   31
Mã     010  011  101  111  011  001  011  111  101  111
```

Dải này giúp sinh viên tự kiểm tra toàn bộ các lần phân thùng.

#### Bổ sung kết quả câu (b)

Có thể biểu diễn gọn các mục của bảng qua bốn trạng thái. Ký hiệu `*` đại diện cho một bit tùy ý.

- Sau 7, \(g=1\). Mục `0` trỏ A, mục `1` trỏ B.
- Sau 17, \(g=2\). Mục `00` trỏ A, `01` trỏ C, `1*` trỏ B.
- Sau 19, \(g=3\). Các mục `00*` trỏ A, `010` trỏ C, `011` trỏ D, `1**` trỏ B.
- Sau 29, \(g=3\). Các mục `00*` trỏ A, `010` trỏ C, `011` trỏ D, `10*` trỏ B, `11*` trỏ E.

#### Hình trọng tâm — Điều gì xảy ra khi chèn 29?

Vẽ hai sơ đồ trước và sau cạnh nhau, giữ nguyên tám dòng địa chỉ.

**Khung trước khi chèn 29**

- Bốn mục `100`, `101`, `110`, `111` cùng trỏ tới B.
- B chứa `[5, 7, 23]`, độ sâu cục bộ bằng 1.
- Khóa mới 29 mang mã `101`.
- Khoanh bit thứ hai của các mã liên quan.

**Khung sau khi chèn 29**

- `100`, `101` trỏ tới B chứa `[5, 29]`.
- `110`, `111` trỏ tới E chứa `[7, 23]`.
- B và E đều có độ sâu cục bộ bằng 2.
- Bảng vẫn có tám mục.

Dòng kết luận đặt ngay dưới hình.

> B đã có bốn mục cùng trỏ tới. Chỉ cần chia chúng thành hai nhóm.

Đây là cách trực quan để sinh viên hiểu vì sao có lần tách thùng mà bảng địa chỉ không cần nhân đôi.

#### Liên kết với công thức đã học

Đưa lại công thức đếm số mục cùng trỏ tới một thùng từ `lec12-s04-04`, với màu của \(g\) và \(g_j\) nhất quán theo storyboard chung.

\[
\text{Số mục cùng trỏ tới thùng }j=2^{g-g_j}
\]

Ngay bên dưới hình, đặt hai phép tính.

\[
\text{Trước khi tách B:}\quad 2^{3-1}=4
\]

\[
\text{Sau khi tách:}\quad 2^{3-2}=2
\]

Bốn đường nối trước và hai đường nối sau chính là ý nghĩa của hai kết quả toán học.

#### Trạng thái cuối cần nhìn được

- A chứa `[17]`, độ sâu 2.
- C chứa `[2]`, độ sâu 3.
- D chứa `[3, 11, 19]`, độ sâu 3.
- B chứa `[5, 29]`, độ sâu 2.
- E chứa `[7, 23, 31]`, độ sâu 2.

Một cách tự kiểm tra hữu ích là đếm tổng số mục trỏ tới năm thùng. Tổng phải bằng tám.

### 3.7. `lec12-s07-06` — Căn thẳng dữ kiện với vị trí bản ghi

**Vấn đề**

Sinh viên phải đếm thủ công trong dãy lương để tìm bản ghi thứ 7, thứ 9 hoặc thứ 12. Dữ kiện cũng chuyển qua lại giữa đơn vị nghìn và đơn vị đầy đủ.

Cả hai việc đều làm tăng khả năng sai mà không giúp sinh viên hiểu bitmap sâu hơn.

**Đề xuất**

Dùng một bảng số hai hàng, cố định đơn vị nghìn cho toàn bài.

```text
Bản ghi   1   2   3   4   5   6   7   8   9  10  11  12
Lương    65  90  40  95  60  87  75  62  80  72  92  80
```

Biểu diễn bốn khoảng bằng một trục số có các mốc 50, 60 và 70. Đặt thêm vạch đứt tại 80, nằm bên trong S4.

Gắn một dấu hỏi ngay tại vạch 80.

> S4 có đủ để trả lời chính xác truy vấn không?

Hình này chuẩn bị cho bước kiểm tra lại bản ghi ở trang sau mà chưa tiết lộ kết quả truy vấn.

### 3.8. `lec12-s07-07` — Cho sinh viên nhìn thấy phép AND và giới hạn của nó

**Điểm tốt**

Trang đã phân biệt việc lấy ứng viên bằng bitmap với việc kiểm tra lương thật. Đây là một trong những ý thực tế nhất của cả mạch.

**Vấn đề**

Sáu chuỗi bit liền nhau khó đối chiếu. Ngoài ra, cả hai ứng viên đều đạt điều kiện cuối nên sinh viên có thể cho rằng bước đọc lại lương chỉ mang tính thủ tục.

**Đề xuất hình**

Giữ nguyên bảng bitmap nhưng tách mỗi bit thành một ô, căn thẳng với số bản ghi và mức lương.

```text
Bản ghi       1  2  3  4  5  6  7  8  9 10 11 12
Lương        65 90 40 95 60 87 75 62 80 72 92 80
S1            0  0  1  0  0  0  0  0  0  0  0  0
S2            0  0  0  0  0  0  0  0  0  0  0  0
S3            1  0  0  0  1  0  0  1  0  0  0  0
S4            0  1  0  1  0  1  1  0  1  1  1  1
Finance       0  1  0  0  0  0  0  0  1  0  0  0
AND           0  1  0  0  0  0  0  0  1  0  0  0
```

- Kẻ viền dọc xuyên suốt hai cột 2 và 9.
- Dùng viền nét đứt tại cột 7 và 10, tương ứng lương 75 và 72. Cả hai có bit S4 bằng 1 dù lương dưới 80.
- Ghi rõ hai kết quả dưới bảng bằng số bản ghi, tên và lương.

**Câu hỏi kiểm tra trực giác**

> Nếu ngưỡng lương tăng lên 85 nghìn, hàng AND có thay đổi không?

Vẫn với dữ liệu hiện có, hai ứng viên giữ nguyên nhưng chỉ Wu đạt điều kiện cuối. Sinh viên sẽ thấy ngay tác dụng của bước kiểm tra lại, không cần thêm một bộ dữ liệu mới.

### 3.9. `lec12-s07-08` — Cho một đầu vào cụ thể để sinh viên tự dựng thuật toán

**Vấn đề**

Ba bài trước đều có dữ liệu cụ thể ngay trên đề. Bài cuối đột ngột chuyển sang các ký hiệu tổng quát, trong khi đây lại là bài đòi hỏi sinh viên tự nghĩ ra thuật toán.

Lời nhắc về chi phí của đống giúp lựa chọn cấu trúc dữ liệu, nhưng chưa giúp sinh viên hình dung đống cần giữ những gì.

**Đề xuất**

Đưa dữ liệu của Ví dụ 12.24 trong ghi chú lên trang đề.

```text
data      [1, 2]
clean     [1, 3]
base      [2, 3]

q = 3       k = 2       T = 6
```

Ghi rõ mỗi danh sách tăng nghiêm ngặt, mỗi mã tài liệu chỉ xuất hiện một lần trong một danh sách.

Đặt câu hỏi dẫn dắt trước yêu cầu tổng quát.

> Muốn xét tài liệu nhỏ nhất còn lại, cần nhìn bao nhiêu phần tử của mỗi danh sách?

Câu hỏi này gợi sinh viên khai thác tính có thứ tự, vẫn giữ được mục tiêu tự xây dựng thuật toán của bài tập 12.15.

Có thể nhắc lại sự liên hệ với `lec12-s05-07` bằng một câu ngắn.

> Trước đây ta trộn hai danh sách. Lần này có ba danh sách và chỉ cần khớp hai.

### 3.10. `lec12-s07-09` — Phải nhìn thấy ít nhất một lần cập nhật đống

**Đây là trang quan trọng nhất về mặt học thuật của mạch.**

Hình dự kiến chỉ chở dòng đầu của vết chạy. Một sinh viên có thể hiểu vì sao xuất tài liệu 1 mà vẫn chưa biết làm thế nào để xét tiếp tài liệu 2.

#### Sửa lời giải thuật toán

Gợi ý diễn đạt nội dung cốt lõi trên mặt trang.

1. Đống nhỏ nhất giữ một đầu của mỗi danh sách còn phần tử.
2. Lấy hết các đầu có cùng mã nhỏ nhất.
3. Mỗi lần lấy, bổ sung phần tử kế của chính danh sách đó nếu còn.
4. Đủ số từ thì xuất mã. Lặp đến khi đống rỗng.

Đặc biệt cần có cụm **“chính danh sách đó”**. Cụm này giải thích vì sao phần tử trong đống phải lưu cả mã tài liệu và danh sách nguồn.

#### Hình đề xuất — Ba lượt trộn

Giữ ba danh sách ở các vị trí cố định. Khoanh phần tử đầu chưa xử lý, gạch mờ phần tử đã lấy, đặt đống ở bên phải.

**Khung 1 — Xét tài liệu 1**

- Đống chứa `(1, data)`, `(1, clean)`, `(2, base)`.
- Khoanh hai số 1.
- Đếm được hai và xuất 1.
- Đánh dấu hai phần tử sắp được bổ sung là 2 của `data` và 3 của `clean`.

**Khung 2 — Xét tài liệu 2**

- Đống chứa `(2, data)`, `(2, base)`, `(3, clean)`.
- Khoanh hai số 2.
- Đếm được hai và xuất 2.
- `data` đã hết. Chỉ `base` còn phần tử 3 để bổ sung.

**Khung 3 — Xét tài liệu 3**

- Đống chứa `(3, clean)`, `(3, base)`.
- Đếm được hai và xuất 3.
- Đống rỗng, thuật toán kết thúc.

Hàng kết quả phía dưới hiện lần lượt `[1]`, `[1, 2]`, `[1, 2, 3]`.

Ba khung cần đặt cạnh nhau hoặc trên các trang tĩnh kế tiếp để phù hợp với quy ước không dùng fragment của storyboard chung.

#### Bổ sung trực giác chứng minh

Đề bài yêu cầu giải thích vì sao đúng. Trang lời giải hiện chưa đáp ứng phần này.

Chỉ cần làm nổi bật một bất biến của thuật toán.

> Đống luôn giữ mã nhỏ nhất chưa xét của từng danh sách còn phần tử.

Sau đó dùng ngay khung đầu để giải thích.

- Nếu một danh sách còn chứa 1, số 1 phải đang đứng đầu vì danh sách đã tăng dần.
- Mỗi danh sách chỉ chứa một số 1.
- Khi lấy hết các số 1 ở đỉnh đống, ta đã đếm đúng số từ khóa xuất hiện trong tài liệu 1.

Đây là phiên bản trực quan của Mệnh đề 12.40, vừa đủ để sinh viên tự phát triển thành lập luận tổng quát.

#### Bổ sung liên kết với công thức chi phí

\[
O\left(\underbrace{q}_{\text{vun đống}}
+\underbrace{T}_{\text{số phần tử}}
\underbrace{\log q}_{\text{thao tác trên đống}}\right)
\]

Trong ví dụ, đặt ba con số ngay dưới các thành phần tương ứng.

- Ba danh sách, nên đống có nhiều nhất ba phần tử.
- Sáu phần tử được lấy ra trong toàn bộ quá trình.
- Sau khi khởi tạo, có ba lần bổ sung phần tử mới.

Như vậy, sinh viên nhìn thấy công thức được tạo nên từ những thao tác chính mình vừa thực hiện. Cũng cần ghi rõ đây là chi phí phép toán, tránh nhầm với chi phí đọc khối của các mạch trước.

## 4. Điều chỉnh mạch dẫn dắt và dung lượng trang

### 4.1. Tận dụng cùng mười khóa để so sánh hai cấu trúc

**`lec12-s07-03`, `lec12-s07-04`, `lec12-s07-05`**

Hiện hai bài sử dụng cùng một dãy khóa nhưng chưa khai thác sự trùng hợp này để giúp sinh viên so sánh.

Có thể kết thúc bài băm bằng một câu hỏi ngắn.

> Muốn tìm tất cả khóa từ 5 đến 11, em sẽ đi theo các lá của cây hay mở những thùng nào?

Trên cây sau câu (a), các khóa 5, 7 và 11 nằm ở những lá liên tiếp. Trong bảng băm cuối, chúng nằm ở ba thùng khác nhau là B, E và D.

Chỉ một ví dụ như vậy đã giúp sinh viên tự nhận ra lợi thế của thứ tự khóa đối với truy vấn khoảng, đồng thời nối hai bài tập với mục tiêu chọn cấu trúc của Bài 12.

### 4.2. Nối hai bài truy vấn bằng ý tưởng đếm điều kiện

**`lec12-s07-07`, `lec12-s07-08`**

Có thể chuyển bài bằng câu hỏi sau.

> Nếu có ba điều kiện và chỉ cần thỏa hai, ta còn dùng một phép AND cho cả ba được không?

Sinh viên vừa thực hiện truy vấn bắt buộc thỏa cả hai điều kiện. Bài tiếp theo cho phép chỉ thỏa một số điều kiện. Đây là bước chuyển tự nhiên để giải thích sự xuất hiện của bộ đếm.

### 4.3. Nên dành thêm hai trang lời giải

Theo storyboard chung, phần bài tập có 10 trang trong 60 phút, mỗi bài được phép có một hoặc hai trang lời giải. Hai bài cần thêm không gian nhất hiện chỉ có một trang lời giải.

Tôi đề xuất tăng lên **12 trang**, giữ nguyên bốn bài và thời lượng dự kiến.

- **Tách `lec12-s07-05` thành hai trang.** Trang đầu thể hiện mã băm và vết tách. Trang sau tập trung vào lần chèn 29, sơ đồ bảng địa chỉ và trạng thái cuối.
- **Tách `lec12-s07-09` thành hai trang.** Trang đầu thể hiện thuật toán cùng ba lượt chạy. Trang sau giải thích tính đúng và chi phí từ chính vết chạy đó.

Đề xuất này tránh phải nhồi thêm chữ vào những trang đã sát trần 30 hoặc 40 từ. Các mã trang hiện tại có thể giữ làm mã tham chiếu cho đến khi chốt lại danh sách trang.

Nếu bắt buộc giữ đúng 10 trang, ưu tiên thay bảng thùng ở `lec12-s07-05` bằng sơ đồ địa chỉ có nội dung thùng và thay hình đống một trạng thái ở `lec12-s07-09` bằng vết chạy ba trạng thái.

## 5. Thứ tự ưu tiên chỉnh sửa

1. **`lec12-s07-04`, `lec12-s07-05`** — Bổ sung quy tắc đọc bit, mã băm, ánh xạ địa chỉ và giải thích lần tách 29.
2. **`lec12-s07-08`, `lec12-s07-09`** — Bổ sung dữ liệu mẫu, đống nhỏ nhất, bước cập nhật, bất biến và cách suy ra chi phí.
3. **`lec12-s07-01`, `lec12-s07-02`** — Làm rõ sức chứa của lá và phân biệt chép khóa với chuyển khóa khi tách.
4. **`lec12-s07-00`, `lec12-s07-03`, `lec12-s07-07`** — Tạo câu hỏi xuyên suốt và các điểm chuyển giữa bốn bài.
5. **`lec12-s07-06`, `lec12-s07-07`** — Căn thẳng các cột bitmap và thêm câu hỏi thay đổi ngưỡng lương.

## 6. Chấm điểm storyboard hiện tại

Điểm dưới đây đánh giá phiên bản trước khi chỉnh sửa, dựa trên khả năng sinh viên tự kể lại từ mặt trang và hình dự kiến. Vì trang chiếu chưa được dựng, tiêu chí trực quan hóa được đánh giá theo mô tả hình và bố cục trong storyboard.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6 |
| Từ lý thuyết đến thuật toán | 7 |
