# Nhận xét của Codex: mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 12 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach7-2026-12-20.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa – Mạch 7: Bài tập trên lớp

*Bài 12 – Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ*

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em được thực hành bốn bài để hiểu cách chỉ mục tổ chức dữ liệu và giúp tìm đúng kết quả truy vấn. Hai bài đầu cho em xây dựng hai cấu trúc chỉ mục khác nhau trên cùng mười khóa, hai bài sau cho em tìm những bản ghi hoặc tài liệu thỏa mãn các điều kiện cho trước.

Vì sao bốn bài này được đặt cùng nhau, chúng giúp tiết kiệm việc đọc dữ liệu ngoài bộ nhớ như thế nào và khi nào nên chọn từng phương pháp — **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 2. Các phương pháp và cách chúng hoạt động

#### 2.1. Dựng B+-Tree bậc 4

`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`

**Ý tưởng.** Em giữ các khóa theo thứ tự trong những lá có sức chứa giới hạn, dùng các mốc ở tầng trên để tìm đến đúng lá.

**Em chạy tay như sau.**

1. Em bắt đầu với cây rỗng, lần lượt đưa 2, 3 và 5 vào một lá.
2. Khi thêm 7, lá không còn đủ chỗ. Em chia thành hai lá chứa 2, 3 và 5, 7. Em lấy 5 làm mốc phân chia ở gốc.
3. Khi chèn 17 rồi 23, em tiếp tục tách lá và đưa các mốc 11, 19 lên cha.
4. Khi chèn 31, em tách lá cuối thành hai lá chứa 19, 23 và 29, 31. Em chép 29 lên cha.
5. Bây giờ gốc có năm con, nhiều hơn mức cho phép. Em chia thành nhóm ba con bên trái và hai con bên phải, chuyển 19 lên làm gốc mới.
6. Em chèn 9 vào lá đang chứa 5, 7. Lá vẫn còn đủ chỗ.
7. Khi thêm 10, lá này phải tách thành hai lá chứa 5, 7 và 9, 10. Cha nhận thêm mốc 9.
8. Cuối cùng, em đi sang trái ở gốc 19, rồi chọn nhánh từ 5 đến trước 9 để chèn 8.

**Vì sao làm như vậy tìm được đúng khóa?** Các mốc chia khóa thành từng khoảng. Mỗi lần nhìn vào mốc, em biết cần tiếp tục tìm ở nhánh nào. Khi một nút quá đầy, việc tách giúp các nút mới đáp ứng giới hạn sức chứa.

Đây là phương pháp đầu tiên trong mạch nên em chưa có phương pháp trước để so sánh.

**Điều em chưa tự giải thích được.**

- Em thấy hình ghi “chép 29” và “chuyển 19”, nhưng quy tắc tổng quát để chọn khóa nào cần chép, khóa nào cần chuyển — **không rút ra được từ trang chiếu** (`lec12-s07-02`).
- Vì sao khi có năm con lại chia ba con bên trái và hai con bên phải, cách chia này có bắt buộc hay không — **không rút ra được từ trang chiếu** (`lec12-s07-01`, `lec12-s07-02`).
- Việc tổ chức cây nhiều tầng giúp giảm số lần đọc dữ liệu ngoài bộ nhớ ra sao — **không rút ra được từ trang chiếu** (`lec12-s07-01`–`lec12-s07-03`).

#### 2.2. Băm mở rộng

`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Em biến khóa thành một dãy bit, dùng phần đầu của dãy bit để tìm thùng chứa khóa và chia thùng khi cần thêm chỗ.

**Em chạy tay như sau.**

1. Em chia mỗi khóa cho tám, lấy phần dư rồi viết thành ba bit.
2. Ban đầu mọi khóa vào chung một thùng. Đến khi thêm 7, em chia các khóa thành hai nhóm theo bit đầu tiên.
3. Khi thêm 17, em phải dùng thêm một bit để chia thùng A. Khi thêm 19, em tiếp tục dùng thêm một bit để chia thùng C.
4. Lúc này bảng tra có tám mục. Một số mục cùng dẫn đến một thùng.
5. Em chèn 23 vào B. Đến khi thêm 29, B đã đầy nhưng có bốn mục cùng dẫn đến nó.
6. Em chia bốn mục đó thành hai nhóm. Những mục bắt đầu bằng `10` dẫn đến B chứa 5, 29. Những mục bắt đầu bằng `11` dẫn đến thùng mới E chứa 7, 23.
7. Em thêm 31 vào E. Nếu đã dùng hết ba bit mà vẫn cần chèn vào một thùng đầy thì đề bài yêu cầu nối thêm thùng tràn.

**Vì sao làm như vậy tìm được đúng khóa?** Những khóa có cùng phần đầu của mã băm được đưa đến cùng thùng. Khi chia thùng, em dùng thêm một bit để phân biệt hai nhóm mới. Lần sau em tính lại mã băm của khóa là có thể tìm đến nhóm cần xét.

**Khác bài trước thế nào?** Cây dùng thứ tự lớn bé của khóa. Băm dùng các bit của mã băm. Chẳng hạn, 3, 11, 19 cách nhau khá xa về giá trị nhưng cùng nằm trong thùng D.

**Điều em chưa tự giải thích được.**

- Ý nghĩa chính xác của hai loại độ sâu ngay khi bắt đầu làm bài — **không rút ra được từ trang chiếu** (`lec12-s07-04`). Em phải xem lời giải sau đó để suy đoán.
- Vì sao ba lần tách đầu cần tăng độ sâu chung, còn lần chèn 29 lại không cần — **không rút ra được từ trang chiếu** (`lec12-s07-05`, `lec12-s07-05b`) ở mức quy tắc tổng quát có thể tự áp dụng cho dữ liệu mới.
- Hình dạng cụ thể của cấu trúc sau khi nối thùng tràn — **không rút ra được từ trang chiếu** (`lec12-s07-04`, `lec12-s07-05b`).

#### 2.3. Bitmap Index theo khoảng lương

`lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em đánh dấu những bản ghi thuộc từng khoảng lương bằng các hàng bit, rồi kết hợp những hàng này để lọc ra các ứng viên thỏa truy vấn.

**Em chạy tay như sau.**

1. Em đánh số 12 bản ghi và xem từng người thuộc khoảng lương nào.
2. Trong cột của mỗi người, em ghi một ở hàng khoảng lương tương ứng và ghi không ở ba hàng còn lại.
3. Em lập thêm hàng Finance, đánh dấu bản ghi 2 và 9.
4. Em giữ những cột được đánh dấu đồng thời ở hàng Finance và hàng lương từ 70 nghìn trở lên.
5. Em thu được bản ghi 2 và 9.
6. Em đọc lại lương thực tế của hai người, lần lượt là 90 nghìn và 80 nghìn. Cả hai đều đạt yêu cầu.

**Vì sao cách này đúng?** Tất cả những người có lương từ 80 nghìn đều nằm trong nhóm từ 70 nghìn trở lên. Việc lọc theo nhóm này sẽ giữ được người cần tìm. Tuy nhiên, nhóm đó còn chứa những người chưa đạt 80 nghìn nên em phải kiểm tra lương thực tế.

**Khác bài trước thế nào?** Băm giúp em tìm thùng chứa một khóa. Bitmap giúp em xét nhiều bản ghi cùng lúc bằng cách kết hợp các điều kiện tại những vị trí tương ứng.

**Điều em chưa tự giải thích được.**

Trong chính truy vấn đã cho, bỏ bước kiểm tra lương thực tế sẽ khiến bản ghi nào bị trả về sai — **không rút ra được từ trang chiếu** (`lec12-s07-07`). Em hiểu lý do phải kiểm tra về mặt nguyên tắc, nhưng cả hai ứng viên trong ví dụ đều được giữ lại.

#### 2.4. Tìm tài liệu chứa ít nhất k trong q từ khóa

`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Em trộn các danh sách mã tài liệu đã sắp tăng, gom những mã giống nhau và đếm số danh sách đóng góp vào mỗi mã.

**Em chạy tay như sau.**

1. Em lấy mã đầu tiên của từng danh sách, đưa vào đống nhỏ nhất và ghi nhớ mã đó đến từ danh sách nào.
2. Em nhìn mã nhỏ nhất trong đống và bắt đầu đếm từ không.
3. Mỗi lần lấy một phần tử mang mã đang xét, em tăng số đếm và đưa phần tử kế tiếp của chính danh sách vừa lấy vào đống nếu còn.
4. Khi mã nhỏ nhất đã thay đổi hoặc đống rỗng, em kiểm tra số đếm. Nếu đủ số từ khóa yêu cầu, em xuất mã vừa xét một lần.
5. Em tiếp tục cho đến khi đống rỗng.

Trong ví dụ:

- Lượt đầu, tài liệu 1 xuất hiện trong `data` và `clean`. Em xuất 1, bổ sung hai mã tiếp theo là 2 và 3.
- Lượt thứ hai, tài liệu 2 xuất hiện trong `data` và `base`. Em xuất 2, bổ sung một mã 3. Danh sách `data` đã hết.
- Lượt cuối, tài liệu 3 xuất hiện trong `clean` và `base`. Em xuất 3. Đống rỗng.

**Vì sao cách này đúng?** Các danh sách đều tăng nghiêm ngặt. Mỗi danh sách chỉ đóng góp một lần cho một mã tài liệu. Khi xét mã nhỏ nhất, các danh sách còn chứa mã đó phải đang đặt nó ở đầu phần chưa xử lý. Vì vậy, lấy hết các đầu trùng nhau sẽ cho biết tài liệu xuất hiện trong bao nhiêu danh sách.

**Khác bài trước thế nào?** Bitmap vừa rồi yêu cầu đồng thời thỏa hai điều kiện. Bài này cho phép tài liệu chỉ cần thỏa một số trong nhiều điều kiện, nên em phải đếm số từ khóa mà từng tài liệu chứa.

**Điều em chưa tự giải thích được.**

- Từ yêu cầu tìm tài liệu, làm thế nào nghĩ ra việc cần dùng đống nhỏ nhất — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09`).
- Đống thay đổi cụ thể sau từng lần lấy và đẩy bên trong một lượt — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Hình hiện tại tổng hợp theo lượt.
- Một tài liệu được lấy khỏi đống nhưng bị loại vì thiếu từ khóa sẽ được xử lý như thế nào trong ví dụ — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Cả ba tài liệu đều đạt ngưỡng.

### 3. Em hiểu các công thức trên trang như thế nào?

#### 3.1. B+-Tree

`lec12-s07-01`–`lec12-s07-03`

- **\(n=4\).** Đây là giới hạn số con trỏ của một nút theo đề bài. Khi gốc tạm có năm con, em biết nó đã vượt sức chứa. Lá có giới hạn riêng là ba khóa.
- **\(P_1,\ldots,P_5\).** Đây là năm con trỏ của gốc tạm. Hình gom ba con trỏ đầu thành một nhóm và hai con trỏ cuối thành một nhóm để tạo hai nút sau khi tách.
- **\(8<9\), \([5,9)\), \([9,11)\).** Nhánh thứ nhất nhận khóa từ 5 đến trước 9. Nhánh thứ hai nhận khóa từ 9 đến trước 11. Vì vậy, 8 đi vào nhánh thứ nhất, còn 9 thuộc nhánh thứ hai.

Quy tắc tổng quát liên hệ số con, số khóa phân cách và vị trí khóa được chuyển lên khi tách — **không rút ra được từ trang chiếu** (`lec12-s07-01`, `lec12-s07-02`).

#### 3.2. Băm mở rộng

`lec12-s07-04`–`lec12-s07-05b`

- **\(h(x)=x\bmod 8\).** \(x\) là khóa. Em lấy phần dư khi chia cho tám, viết kết quả bằng ba bit rồi dùng các bit đầu để tra thùng.
- **\(g=0\).** Ban đầu em chưa cần dùng bit nào để phân biệt các thùng. Qua các lần tách, số bit dùng để tra bảng tăng dần lên ba.
- **\(g_j\).** Qua hình ở trang `lec12-s07-05b`, em hiểu đây là số bit đầu được dùng để xác định thùng \(j\).
- **\(g_A=g=0,\ g_A=g=1,\ g_C=g=2\).** Ở ba lần tách trong bảng, số bit xác định thùng đang xét bằng số bit bảng tra sử dụng. Sau mỗi lần tách, bảng tra đọc thêm một bit.
- **\(g_B=1<g=3\).** Bảng tra đọc ba bit nhưng B mới cần một bit đầu để xác định. Em có thể chia các mục đang trỏ đến B mà giữ nguyên bảng tra.
- **\(2^{g-g_B}=2^{3-1}=4\).** Em lấy số bit bảng tra sử dụng trừ số bit đã cố định cho B. Còn hai bit tự do, tạo được bốn cách điền, ứng với bốn mục trỏ đến B.
- **\(2^{3-2}=2\).** Sau khi tách, mỗi thùng mới cố định hai bit, còn một bit tự do nên nhận hai mục.
- **\(2+1+1+2+2=8=2^3\).** Em cộng số mục trỏ đến A, C, D, B và E. Tổng bằng tám, đúng bằng số tổ hợp của ba bit. Em dùng kết quả để kiểm tra số lượng mục đã được phân bổ.
- **\(g_j=3\).** Thùng đã sử dụng hết ba bit của mã băm. Đề bài quy định nối thùng tràn nếu cần chèn thêm vào thùng đầy.

Ý nghĩa của các phép lũy thừa có thể suy ra khá tốt từ hình. Lý do phải nhân đôi bảng tra khi hai độ sâu bằng nhau và vẫn còn bit để sử dụng — **không rút ra được từ trang chiếu** (`lec12-s07-05`).

#### 3.3. Bitmap

`lec12-s07-06`, `lec12-s07-07`

- **S1–S4.** Bốn hàng biểu diễn bốn khoảng lương liên tiếp, với các mốc phân chia là 50, 60 và 70 nghìn. Lương đúng 60 nghìn thuộc S3, lương đúng 70 nghìn thuộc S4.
- **Finance AND S4.** Em xét từng cột và ghi một khi cả hai hàng đều có giá trị một. Em dùng kết quả để xác định những người thuộc Finance có lương từ 70 nghìn.
- **Ngưỡng 80 nghìn.** Em dùng ngưỡng này để kiểm tra lương thực tế của những ứng viên vừa tìm được. Người có lương đúng 80 nghìn vẫn được chọn.

Các phép toán trong bài này có thể giải thích đầy đủ từ mặt trang.

#### 3.4. Danh sách đảo và đống nhỏ nhất

`lec12-s07-08`–`lec12-s07-09b`

- **\(L(x_i)\).** Danh sách mã tài liệu chứa từ khóa thứ \(i\). Các mã tăng dần và không lặp trong cùng một danh sách.
- **\(T=\sum_i|L(x_i)|\).** Em đếm số phần tử của từng danh sách rồi cộng lại. Ba danh sách, mỗi danh sách có hai phần tử, tạo thành sáu phần tử cần xử lý, mặc dù chỉ có ba mã tài liệu khác nhau.
- **\(q=3,\ k=2,\ T=6\).** Em có ba từ khóa, yêu cầu mỗi tài liệu chứa ít nhất hai từ khóa và có tổng cộng sáu phần tử đầu vào.
- **\(1\leq k\leq q\).** Ngưỡng yêu cầu có thể từ một từ khóa cho đến toàn bộ số từ khóa.
- **Đếm \(\geq k\).** Em so số danh sách chứa mã đang xét với ngưỡng để quyết định xuất tài liệu.
- **\(O(\log q)\).** Đây là chi phí của một lần lấy hoặc chèn phần tử vào đống có \(q\) phần tử.
- **\(O(q)\).** Đây là chi phí tạo đống ban đầu từ các đầu danh sách.
- **\(O(q)+O(T\log q)\).** Em cộng chi phí khởi tạo với chi phí xử lý các phần tử đầu vào bằng những thao tác lấy và đẩy.

Từ hình, em có thể cộng được sáu lần lấy và ba lần đẩy sau khởi tạo. Tuy nhiên, lập luận tổng quát nối số thao tác này với kích thước đống và trường hợp chỉ có một danh sách — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09b`) một cách đầy đủ.

---

## II. Đánh giá bản sau chỉnh sửa so với nhận xét lần trước

**Kết luận chính: bản hiện tại có các lời giải đúng và một số hình minh họa hữu ích, nhưng phần lớn đề xuất quan trọng của lần nhận xét trước vẫn chưa được thể hiện trên mặt trang.**

Điểm cần phân biệt khi đánh giá lần này là nhiều hình tốt trong bản hiện tại đã được mô tả và đánh giá tích cực ngay trong `nhan-xet-truoc.md`. Vì vậy, chưa đủ căn cứ coi những hình đó là cải tiến mới.

Tôi đã đối chiếu các đề xuất cũ với 12 ảnh hiện tại và kiểm tra lại kết quả chèn khóa, phân thùng, bitmap và các lượt xử lý danh sách đảo. Các kết quả chạy tay đều phù hợp với dữ liệu đề bài.

### 1. Những đề xuất đã được thực hiện hoặc có dấu hiệu được thực hiện

#### `lec12-s07-07` — Đơn giản hóa đường kẻ trong bảng bitmap

**Mức độ: tốt.**

Nhận xét trước đề cập đến các đường kẻ dọc nét liền và nét đứt khiến sinh viên phải đoán ý nghĩa. Trong ảnh hiện tại, bảng chủ yếu được phân cách bằng đường ngang, các cột bit thẳng hàng và dễ đọc.

Đây là thay đổi tích cực có thể nhận thấy qua đối chiếu. Sinh viên có thể tập trung vào quan hệ giữa các hàng bit.

Tuy nhiên, vấn đề quan trọng hơn của ví dụ bitmap vẫn còn nguyên. Phép AND và bước kiểm tra lương đều chưa loại một bản ghi Finance nào.

#### `lec12-s07-02` — Phân biệt chép khóa với chuyển khóa

**Mức độ đáp ứng: khá, chủ yếu là duy trì điểm mạnh đã có.**

Hình hiện tại thể hiện được:

- Gốc tạm có năm con, vượt giới hạn bốn con.
- Hai nhóm ba con và hai con.
- Khóa 19 được chuyển lên gốc mới.
- Khóa 29 vẫn còn trong lá sau khi được chép lên.

Đây là hình có giá trị sư phạm. Tuy nhiên, chính hình này đã được ghi nhận trong báo cáo trước. Đề xuất minh họa riêng lần tràn lá đầu tiên và phóng lớn quá trình tách cha vẫn chưa được thể hiện đầy đủ.

#### `lec12-s07-05b` — Gắn số bit tự do với số mục bảng tra

**Mức độ đáp ứng: khá tốt, tiếp tục là điểm mạnh của bản cũ.**

Hình trước và sau khi chèn 29 cho phép sinh viên đối chiếu bốn mục với hai nhóm, mỗi nhóm hai mục. Các nhãn “2 bit tự do”, “1 bit tự do” và phép cộng số mục theo từng thùng liên kết được cấu trúc dữ liệu với phép tính.

Đây vẫn là **hình liên kết ví dụ và công thức tốt nhất của mạch**.

Nhưng các đề xuất về phóng lớn nhóm mục thay đổi, tách riêng thời điểm chèn 31 và tổng kết ba trường hợp xử lý thùng đầy chưa được thể hiện rõ.

#### `lec12-s07-09b` — Đặt bất biến, ví dụ chạy và chi phí cạnh nhau

**Mức độ đáp ứng: khá, duy trì cách trình bày đã có.**

Sinh viên nhìn thấy ba lượt, số lần đếm, số lần đẩy và tài liệu được xuất. Công thức cũng có ngoặc chú thích phân biệt khởi tạo với lấy, đẩy.

Điểm còn thiếu là quá trình biến đổi bên trong một lượt và phép cộng số thao tác cụ thể để dẫn đến độ phức tạp tổng quát.

### 2. Những đề xuất quan trọng chưa được thực hiện đầy đủ

- **`lec12-s07-00`** — Chưa có hai câu hỏi xuyên suốt, hình phân nhóm bốn bài hay nhiệm vụ chung cho sinh viên.
- **`lec12-s07-01`** — Chưa có cây mẫu, quy tắc chọn khóa phân cách, quy ước tách lá và nút trong.
- **`lec12-s07-02`** — Chưa có minh họa riêng quá trình chèn 7 làm tràn lá. Hình chèn 31 vẫn nằm dưới bảng và khá nhỏ.
- **`lec12-s07-03`** — Chưa có ba trạng thái liên tiếp khi chèn 9, 10, 8. Sinh viên vẫn chủ yếu quan sát cây cuối.
- **`lec12-s07-04`** — Chưa có hình giải thích trực tiếp độ sâu chung và độ sâu cục bộ.
- **`lec12-s07-05`** — Chưa có một lần nhân đôi bảng tra được diễn giải đầy đủ. Bảng tổng hợp trạng thái vẫn là nội dung chính.
- **`lec12-s07-05b`** — Chưa tổng kết đầy đủ ba trường hợp khi thùng đầy, chưa có ví dụ nối thùng tràn.
- **`lec12-s07-06`** — Chưa có trục lương làm nổi bật phần chênh lệch giữa mốc 70 và ngưỡng 80.
- **`lec12-s07-07`** — Chưa có biến thể giúp quan sát ứng viên bị loại ở từng bước.
- **`lec12-s07-08`** — Chưa dẫn dắt từ việc tìm mã đầu nhỏ nhất đến nhu cầu dùng đống.
- **`lec12-s07-09`** — Chưa minh họa chi tiết một lượt lấy, đẩy và cập nhật bộ đếm.
- **`lec12-s07-09b`** — Chưa tách rõ lập luận tính đúng với lập luận chi phí, chưa xử lý trường hợp \(q=1\).
- **Toàn mạch `lec12-s07-00`–`lec12-s07-09b`** — Chưa thấy các câu chuyển bài và trang tổng kết được đề xuất lần trước.

### 3. Nhận xét tổng thể dưới góc nhìn sinh viên

Có một cách kiểm tra khá đơn giản đối với chất lượng của phần bài tập này. Sau khi đọc lời giải, sinh viên có thể tự làm lại bài với dữ liệu hơi khác hay không?

Hiện tại:

- Với cây, sinh viên có thể mô phỏng lại đúng dãy khóa đã cho nhưng dễ lúng túng khi phải tự chọn khóa phân cách.
- Với băm, sinh viên có thể đọc bảng kết quả nhưng chưa chắc tự quyết định được lúc nào cần nhân đôi bảng tra.
- Với bitmap, sinh viên hiểu thao tác AND nhưng chưa trực tiếp chứng kiến hậu quả của việc bỏ bước kiểm tra lương.
- Với danh sách đảo, sinh viên có thể học thuộc vòng lặp nhưng chưa chắc tự nghĩ ra thuật toán hoặc giải thích được chi phí.

**Khoảng cách lớn nhất còn lại nằm giữa việc hiểu một lời giải đã hoàn thành và việc tự đưa ra quyết định ở bước tiếp theo.**

---

## III. Đề xuất chỉnh sửa theo từng cụm trang

### 1. `lec12-s07-00` — Cho sinh viên biết mình cần học được điều gì

Trang mở đầu hiện tại có câu mục tiêu và danh sách bốn bài. Tuy nhiên, cụm “ít nhất k trong q” vẫn khá trừu tượng đối với người chưa biết mình sắp đếm đối tượng nào.

Nên tận dụng diện tích trống để chia thành hai nhóm câu hỏi.

**Nhóm thứ nhất — Khi dữ liệu tăng lên, chỉ mục thay đổi thế nào?**

- Một lá đầy tách thành hai lá.
- Một thùng đầy tách thành hai thùng.
- Chú thích “Cùng mười khóa, hai cách tổ chức”.

**Nhóm thứ hai — Khi truy vấn có nhiều điều kiện, làm sao tìm đúng kết quả?**

- Hai hàng bit được kết hợp, giữ lại một số vị trí.
- Ba danh sách tài liệu, trong đó hai danh sách cùng chứa mã 1.
- Chú thích “Lọc ứng viên và đếm điều kiện thỏa”.

Dòng cuối trang nên đưa ra nhiệm vụ chung:

> Sau mỗi bài, hãy giải thích vì sao cách làm vừa rồi vẫn tìm đúng dữ liệu và giúp tránh xét những dữ liệu nào.

Câu này sẽ gắn phần bài tập với chủ đề dữ liệu ngoài bộ nhớ của toàn bài giảng.

### 2. B+-Tree — Làm rõ thời điểm và quy tắc tách

#### `lec12-s07-01` — Bổ sung hình mẫu ngay trên trang đề bài

Trang hiện còn khoảng trống lớn bên phải. Có thể đặt một cây hai tầng gồm:

- Gốc chứa mốc 5.
- Lá trái `[2, 3, □]`.
- Lá phải `[5, 7, □]`.
- Nhánh trái ghi “nhỏ hơn 5”.
- Nhánh phải ghi “từ 5 trở lên”.

Ô trống nên có viền nét đứt để sinh viên nhìn thấy ngay sức chứa còn lại.

Bên dưới hình đặt ba quy ước ngắn:

1. Nút trong có tối đa bốn con và ba khóa phân cách.
2. Lá có bốn khóa thì chia đều, **chép khóa nhỏ nhất của lá phải lên cha**.
3. Nút trong có năm con thì theo quy ước của bài, chia ba con trái, hai con phải và **chuyển khóa phân cách lên cha**.

Điểm thứ ba đặc biệt cần thiết vì sinh viên có thể chọn cách chia hai con trái, ba con phải mà vẫn tạo được một cây hợp lệ theo quy ước khác.

#### `lec12-s07-02` — Dạy hai lần tách bằng hai hình lớn

Trang hiện tại có bảng tốt để tra cứu sau khi giải xong. Trong lúc học thuật toán, sinh viên cần thấy trạng thái ngay trước khi nút tràn.

**Hình thứ nhất — Chèn 7 làm tràn lá**

Nên thể hiện lần lượt:

- Lá `[2, 3, 5]`, khóa 7 đang chờ chèn.
- Lá tạm `[2, 3, 5, 7]`, ô thứ tư viền cam, ghi “4 khóa, tối đa 3”.
- Hai lá `[2, 3]` và `[5, 7]`.
- Mũi tên nét đứt đi từ 5 trong lá phải lên gốc `[5]`.

Chú thích đặt ngay cạnh mũi tên:

> Khóa 5 vẫn được lưu ở lá. Cha giữ một bản sao để chỉ nơi bắt đầu nhánh phải.

**Hình thứ hai — Chèn 31 làm tràn cả cha**

Giữ sơ đồ hiện có nhưng bổ sung trạng thái xuất phát:

1. Lá cuối đang chứa `[19, 23, 29]`.
2. Thêm 31, tách thành `[19, 23]` và `[29, 31]`.
3. Chép 29 lên cha, tạo nút tạm `[5 | 11 | 19 | 29]`.
4. Đếm năm mũi tên con.
5. Khoanh ba con trái và hai con phải.
6. Chuyển khóa phân cách 19 lên gốc mới.

Cần làm nổi bật một chi tiết dễ gây nhầm:

> Sau khi chuyển 19, khóa 19 biến mất khỏi nút trong cũ nhưng vẫn tồn tại trong lá dữ liệu.

Nên dùng màu nhất quán cho khóa vừa chèn, khóa được chép và khóa được chuyển, đồng thời giữ các kiểu mũi tên khác nhau để dễ phân biệt.

**Một điểm cần sửa thêm:** đề bài `lec12-s07-01` yêu cầu ghi cây sau mỗi lần tách. Bảng ở `lec12-s07-02` hiện chỉ ghi các lá vừa tách và gốc sau khi chèn. Có thể thêm một dải hình cây thu nhỏ sau các lần chèn 7, 17, 23 để lời giải đáp ứng sát yêu cầu hơn.

#### `lec12-s07-03` — Cho sinh viên quan sát nhánh thay đổi

Đường tìm 8 và hai khoảng kề mốc 9 hiện được thể hiện đúng. Khó khăn là hình nhỏ và chỉ thể hiện cây lúc đã chèn xong.

Nên phóng lớn nhánh trái thành ba trạng thái liên tiếp:

- **Chèn 9:** `[5, 7, □]` thành `[5, 7, 9]`.
- **Chèn 10:** `[5, 7, 9, 10]` tách thành `[5, 7]` và `[9, 10]`, đồng thời mốc 9 xuất hiện ở cha.
- **Chèn 8:** tô khoảng `[5,9)`, cho 8 đi xuống rồi hiện `[5, 7, 8]`.

Phần cây không thay đổi có thể làm nhạt hoặc thu nhỏ.

Câu kiểm tra cuối trang:

> Nếu tìm khóa 9, ta đi cùng nhánh với 8 hay với 10?

Một câu hỏi ngắn như vậy sẽ kiểm tra trực tiếp việc sinh viên có hiểu dấu bằng tại khóa phân cách hay không.

### 3. Băm mở rộng — Giải thích nguyên nhân phải nhân đôi bảng tra

Đây là cụm cần ưu tiên chỉnh sửa nhất.

#### `lec12-s07-04` — Đặt ý nghĩa của \(g\) và \(g_j\) trước yêu cầu tính toán

Hai đại lượng này chi phối toàn bộ bài, nhưng đề hiện tại mới nói “tra \(g\) bit đầu” và sử dụng \(g_j\) trong điều kiện nối thùng tràn.

**Hình đề xuất:** bảng tra bốn mục `00`, `01`, `10`, `11`.

- `00`, `01` cùng trỏ đến A.
- `10`, `11` cùng trỏ đến B.
- Khoanh cả hai bit của mỗi mục và ghi “Bảng tra đọc 2 bit, \(g=2\)”.
- Tô bit `1` chung của hai mục cuối và ghi “Thùng B được xác định bởi 1 bit, \(g_B=1\)”.

Đặt dưới hình hai định nghĩa:

> \(g\) là số bit đầu dùng để tra bảng.
> \(g_j\) là số bit đầu dùng để xác định thùng \(j\).

Bổ sung phép tính mẫu cho một khóa sẽ xuất hiện trong lời giải:

\[
19\bmod 8=3=(011)_2.
\]

Lần lượt tô `0`, `01`, `011` để cho thấy cùng một mã băm được sử dụng thế nào khi độ sâu chung tăng.

#### `lec12-s07-05` — Minh họa một lần nhân đôi bảng tra thật đầy đủ

Dòng trạng thái như `A (00) [17] 2` bắt sinh viên đồng thời giải mã tên thùng, mục bảng tra, nội dung và độ sâu cục bộ. Đây là cách ghi gọn để tổng kết, nhưng khá nặng đối với người đang học thao tác lần đầu.

Nên giữ bảng mã băm và dành phần chính cho lần chèn 17.

**Trước khi chèn 17**

- Mục `0` trỏ đến A `[2, 3, 11]`.
- Mục `1` trỏ đến B `[5, 7, □]`.
- Khóa 17 mang mã `001` đang đi đến A.
- A được đánh dấu đầy.

Đặt câu hỏi:

> A chỉ có một mục bảng tra trỏ đến nó. Nếu chia A thành hai thùng, làm sao phân biệt hai thùng mới?

**Sau khi nhân đôi**

- `00` trỏ đến A `[17]`.
- `01` trỏ đến C `[2, 3, 11]`.
- `10`, `11` cùng trỏ đến B `[5, 7]`.

Tô bit thứ hai của các mã `001`, `010`, `011`, `011` để người học tự thấy cách phân phối lại.

Chú thích quan trọng:

> Bảng tra cần đọc thêm một bit để có hai địa chỉ khác nhau cho hai thùng mới. Các thùng không bị tách vẫn giữ nguyên nội dung.

Sau ví dụ này, giao lần chèn 19 cho sinh viên dự đoán rồi mới hiện bảng tổng hợp.

#### `lec12-s07-05b` — Đặt lần chèn 19 và 29 cạnh nhau

Hình hiện tại đã đủ dữ liệu để giải thích một quy tắc rất quan trọng. Chỉ cần thay đổi thứ tự nhấn mạnh.

Nên đổi tiêu đề thành:

> Vì sao chèn 19 phải nhân đôi bảng tra, còn chèn 29 thì không?

Phóng lớn hai trường hợp:

- **Trước chèn 19:** C chỉ có mục `01` trỏ đến nó. Muốn chia C cần tạo `010` và `011`, do đó bảng tra phải đọc thêm một bit.
- **Trước chèn 29:** B đã có bốn mục `100`, `101`, `110`, `111`. Chỉ cần phân lại hai mục đầu cho B và hai mục sau cho E.

Có thể viết trực tiếp trên hình:

\[
\underbrace{1**}_{4\text{ mục}}
\quad\longrightarrow\quad
\underbrace{10*}_{2\text{ mục vào B}}
\quad
\underbrace{11*}_{2\text{ mục vào E}}.
\]

Chú thích dấu `*` là bit có thể nhận 0 hoặc 1.

Sau khi sinh viên nhìn thấy bốn mục được chia thành hai nhóm, mới hiện phép tính tổng quát:

\[
\text{Số mục trỏ đến thùng }j=2^{g-g_j}.
\]

Công thức này nên có tên đại lượng ở vế trái để sinh viên biết kết quả cần dùng vào việc gì.

**Tách riêng thời điểm chèn 31.** Hình hiện tại mang nhãn “sau 29” nhưng đã có 31 trong ô nét đứt. Dù có chú thích, sinh viên vẫn phải phân biệt hai thời điểm trên cùng một hình nhỏ.

**Chốt thuật toán bằng ba trường hợp khi cần chèn vào thùng đầy:**

- \(g_j<g\) — Tách thùng và phân lại các mục đã có.
- \(g_j=g<3\) — Nhân đôi bảng tra rồi tách thùng.
- \(g_j=3\) — Nối thùng tràn theo quy ước của bài.

**Bài kiểm tra bổ sung:** chèn thêm 27.

Mã băm của 27 là `011`. Thùng D đã chứa `[3, 11, 19]` và đã dùng đủ ba bit. Vẽ thêm một thùng tràn chứa 27 nối với D.

Đây là ví dụ ngắn giúp sinh viên được thực hành đầy đủ cả ba trường hợp.

### 4. Bitmap — Cho sinh viên thấy hai bước lọc có tác dụng khác nhau

#### `lec12-s07-06` — Đưa mốc 70 và 80 lên cùng một hình

Hiện tại, sinh viên phải tự đối chiếu mốc 70 trong bảng phân khoảng với ngưỡng 80 trong câu hỏi bên phải.

Nên thêm một trục lương nằm ngang, đơn vị nghìn:

- Đánh dấu 50, 60, 70, 80.
- Chia trục thành bốn vùng S1–S4.
- Vẽ đường thẳng đứng tại 80, ghi “Ngưỡng truy vấn”.
- Tô cam phần từ 70 đến dưới 80, ghi “Thuộc S4 nhưng chưa đạt yêu cầu”.
- Đặt các giá trị 72, 75 trong vùng cam và 80, 90 trong vùng đạt yêu cầu.

Câu hỏi trước khi hiện lời giải:

> Chỉ biết một người thuộc S4, em đã chắc chắn người đó có lương từ 80 nghìn trở lên chưa?

Hình này giúp sinh viên tự phát hiện nhu cầu kiểm tra lại dữ liệu gốc.

#### `lec12-s07-07` — Bổ sung biến thể có ứng viên bị loại

Đây là thay đổi nhỏ nhưng có hiệu quả sư phạm rất lớn.

Trong bài hiện tại, cả ba tập đều gồm bản ghi 2 và 9:

- Tập bản ghi thuộc Finance.
- Tập bản ghi thuộc Finance và S4.
- Tập bản ghi thuộc Finance có lương từ 80 nghìn.

Sinh viên có thể làm đúng các phép toán mà vẫn chưa cảm nhận được tác dụng của chúng.

**Giữ nguyên đề bài và lời giải gốc.** Sau đó thêm một biến thể ngắn, giả sử Finance gồm các bản ghi 2, 5, 9, 10.

Bốn bản ghi có lương tương ứng là 90, 60, 80, 72 nghìn.

Hình đề xuất gồm ba hàng tập hợp:

\[
\underbrace{\{2,5,9,10\}}_{\text{Finance}}
\xrightarrow{\text{AND S4}}
\underbrace{\{2,9,10\}}_{\text{Ứng viên}}
\xrightarrow{\text{Kiểm tra lương}}
\underbrace{\{2,9\}}_{\text{Kết quả}}.
\]

Trên bảng bitmap, chỉ cần tô nổi bật bốn cột liên quan:

- Bản ghi 5 bị gạch ở bước AND vì lương 60 nghìn.
- Bản ghi 10 đi qua bước AND nhưng bị gạch ở bước đọc lương vì chỉ có 72 nghìn.
- Bản ghi 2 và 9 được giữ đến cuối.

Chốt lại bằng câu:

> Bitmap thu hẹp số bản ghi cần đọc. Lương thực tế quyết định ứng viên nào thực sự đạt ngưỡng.

Ở biến thể này, sinh viên còn thấy được rằng chỉ cần kiểm tra ba giá trị lương sau khi lọc, qua đó liên hệ trực tiếp với động cơ sử dụng chỉ mục.

### 5. Danh sách đảo — Dẫn sinh viên từ nhu cầu đến thuật toán dùng đống

#### `lec12-s07-08` — Cho sinh viên phát hiện thao tác cần tối ưu

Hiện tại trang đề bài đưa ra ba danh sách rồi nhắc chi phí của đống. Sinh viên có thể đoán rằng lời giải phải dùng đống nhưng chưa hiểu vì sao.

Nên biểu diễn các danh sách thành những ô riêng:

- `data` → `[1] [2]`
- `clean` → `[1] [3]`
- `base` → `[2] [3]`

Đặt mũi tên vào ba ô đầu, lần lượt là 1, 1, 2.

Đưa ra ba câu hỏi theo thứ tự:

1. Mã tài liệu nhỏ nhất đang nhìn thấy là gì?
2. Có bao nhiêu danh sách đang bắt đầu bằng mã ấy?
3. Nếu có hàng nghìn danh sách, sau mỗi lần thay đổi một đầu danh sách, làm sao tìm nhanh mã nhỏ nhất tiếp theo?

Lúc đó giới thiệu đống nhỏ nhất:

> Ta cần duy trì một phần tử đầu của mỗi danh sách và luôn tìm nhanh được phần tử nhỏ nhất trong số đó.

Nên đặt ba chú thích ngay cạnh hình:

- \(q=3\) vì có ba hàng.
- \(k=2\) vì cần ít nhất hai hàng cùng chứa một mã.
- \(T=6\) vì có tổng cộng sáu ô.

Như vậy, sinh viên có thể chỉ tay vào hình để giải thích từng đại lượng.

#### `lec12-s07-09` — Dùng khoảng trắng để minh họa một lượt hoàn chỉnh

Đây là trang có dư địa cải thiện trực quan lớn nhất. Hiện tại phần chữ chỉ chiếm một phần diện tích trang.

Giữ thuật toán ở nửa trái và minh họa lượt xử lý mã 1 ở nửa phải.

**Trạng thái ban đầu**

Đống chứa `(1, data)`, `(1, clean)`, `(2, base)`. Bộ đếm bằng 0.

**Sau lần lấy thứ nhất**

- Lấy `(1, data)`.
- Bộ đếm thành 1.
- Đưa `(2, data)` vào.
- Mã nhỏ nhất vẫn là 1.

**Sau lần lấy thứ hai**

- Lấy `(1, clean)`.
- Bộ đếm thành 2.
- Đưa `(3, clean)` vào.
- Mã nhỏ nhất tiếp theo là 2.

**Kết thúc lượt**

Đã hết mã 1 ở đỉnh, bộ đếm đạt ngưỡng nên xuất tài liệu 1.

Nên nối từng phần tử vừa lấy với phần tử kế tiếp của cùng danh sách bằng một mũi tên. Làm nhạt danh sách `base` trong lượt này để cho thấy nó chưa thay đổi.

Nếu dùng các ô nằm ngang, cần ghi rõ đó là các phần tử hiện có trong đống. Điều này tránh tạo ấn tượng rằng toàn bộ đống luôn được sắp tăng.

Ngoài ra, nên sửa câu “Vun đống nhỏ nhất gồm (mã đầu, danh sách)” thành:

> Đưa vào đống một cặp gồm mã đầu và tên danh sách cho mỗi danh sách không rỗng.

Cách viết này bao quát được trường hợp một từ khóa không xuất hiện trong tài liệu nào.

#### `lec12-s07-09b` — Làm rõ tính đúng trước khi tính chi phí

Trang này hiện trình bày đồng thời bất biến, ba lượt chạy và độ phức tạp. Mỗi nội dung đều cần sinh viên tập trung quan sát.

Nên chia thành hai trạng thái trình chiếu.

**Trạng thái thứ nhất — Vì sao đếm đủ?**

Sau lượt xử lý mã 1, làm mờ hai ô đã lấy. Ba đầu danh sách còn lại là:

- `data` đang ở 2.
- `clean` đang ở 3.
- `base` đang ở 2.

Đặt câu hỏi:

> Danh sách `clean` đang bắt đầu bằng 3 có thể còn mã 2 ở phía sau không?

Từ đây dẫn đến ba bước lập luận:

1. Mỗi danh sách tăng nghiêm ngặt nên một mã chỉ xuất hiện nhiều nhất một lần trong mỗi danh sách.
2. Khi mã nhỏ nhất đang xét là \(u\), những danh sách có đầu lớn hơn \(u\) không thể còn \(u\) ở phía sau.
3. Lấy hết các đầu bằng \(u\) sẽ đếm đúng số danh sách chứa \(u\).

Nên điều chỉnh câu bất biến hiện tại thành:

> Đống giữ phần tử đầu chưa xử lý của mỗi danh sách còn phần tử. Ở đầu mỗi lượt, mã nhỏ nhất \(u\) phải nằm ở đầu mọi danh sách còn chứa \(u\).

Việc thêm “ở đầu mỗi lượt” và “còn chứa” giúp phát biểu chính xác cả khi một số danh sách đã được xử lý một phần.

**Trạng thái thứ hai — Chi phí đến từ đâu?**

Tận dụng chính số liệu trong hình:

- Khởi tạo từ ba đầu danh sách.
- Lượt 1 lấy hai, đẩy hai.
- Lượt 2 lấy hai, đẩy một.
- Lượt 3 lấy hai, không đẩy.

Hiện phép cộng ngay dưới hình:

\[
\underbrace{2+2+2}_{6\text{ lần lấy}}
\qquad
\underbrace{2+1+0}_{3\text{ lần đẩy sau khởi tạo}}.
\]

Sau đó tổng quát hóa:

- Có tối đa \(q\) phần tử trong đống vì mỗi danh sách chỉ có một đại diện.
- Mỗi phần tử đầu vào được lấy ra đúng một lần, tổng cộng \(T\) lần.
- Tổng số lần đẩy bổ sung không vượt quá \(T\).
- Mỗi thao tác trên đống có chi phí \(O(\log q)\) khi \(q\geq2\).

\[
\underbrace{O(q)}_{\text{Khởi tạo}}
+
\underbrace{O(T\log q)}_{\text{Xử lý các phần tử}}.
\]

Có thể bổ sung bộ nhớ phụ \(O(q)\).

**Một điểm toán học cần sửa:** đề bài `lec12-s07-08` cho phép \(q=1\). Khi đó \(\log 1=0\), trong khi vẫn phải duyệt danh sách. Để bao quát toàn bộ miền đầu vào, có thể viết:

\[
O\bigl(q+T\log(q+1)\bigr).
\]

Hoặc giữ công thức hiện tại, ghi rõ áp dụng khi \(q\geq2\) và xử lý riêng trường hợp một danh sách bằng thời gian tuyến tính.

**Bài kiểm tra cuối trang:** thêm tài liệu 4 vào cuối danh sách `base`, giữ nguyên ngưỡng hai từ khóa. Sinh viên cần giải thích vì sao mã 4 được lấy ra nhưng không được xuất.

---

## IV. Cải thiện mạch dẫn dắt giữa bốn bài

### 1. Thêm câu chuyển bài có nội dung thuật toán

Hiện tại, bốn cụm bài tập vẫn khá độc lập. Có thể kết nối chúng bằng ba câu hỏi ngắn.

**`lec12-s07-03` → `lec12-s07-04` — Từ cây sang băm**

> Với cùng mười khóa, nếu chỉ cần tìm một khóa cụ thể, ta có thể tính trực tiếp địa chỉ thùng chứa nó bằng cách nào?

**`lec12-s07-05b` → `lec12-s07-06` — Từ băm sang bitmap**

> Nếu cần tìm cả một nhóm người thỏa nhiều điều kiện, ta có thể biểu diễn các tập bản ghi thế nào để kết hợp chúng nhanh?

**`lec12-s07-07` → `lec12-s07-08` — Từ bitmap sang danh sách đảo**

> Nếu có nhiều điều kiện và mỗi tài liệu chỉ cần thỏa một số trong đó, ta sẽ đếm số điều kiện được thỏa như thế nào?

Ba câu hỏi tạo nên một quá trình chuyển tiếp có ý nghĩa, từ tìm nơi chứa khóa đến lọc tập bản ghi rồi đếm mức độ thỏa mãn của từng tài liệu.

### 2. Thống nhất cách tổ chức mỗi bài chạy tay

Áp dụng cho `lec12-s07-01`–`lec12-s07-09b`.

Mỗi bài nên có năm bước có thể nhận biết trên trang:

1. **Dự đoán** — Đặt sinh viên trước một quyết định cụ thể.
2. **Quan sát** — Cho thấy trạng thái ngay trước thao tác.
3. **Thực hiện** — Làm nổi bật phần thay đổi.
4. **Giải thích** — Nêu quy tắc hoặc bất biến bảo đảm tính đúng.
5. **Kiểm tra** — Thay đổi một dữ kiện nhỏ để sinh viên tự áp dụng.

Bốn câu hỏi dừng lớp đáng ưu tiên nhất là:

- `lec12-s07-02` — Vì sao 29 được chép còn 19 được chuyển?
- `lec12-s07-05b` — Vì sao lần này tách thùng mà không cần nhân đôi bảng tra?
- `lec12-s07-07` — Bản ghi nào có thể vượt qua phép AND mà vẫn không đạt yêu cầu?
- `lec12-s07-09b` — Làm sao biết đã đếm hết số danh sách chứa mã đang xét?

### 3. Thêm trang tổng kết sau `lec12-s07-09b`

**Mã đề xuất `lec12-s07-10` — Bốn cách thu hẹp phạm vi tìm kiếm**

Vẽ bốn hình nhỏ, mỗi hình kèm một câu mà sinh viên có thể tự kể lại:

- **B+-Tree:** Dùng mốc phân cách để đi đến nhánh chứa khóa.
- **Băm mở rộng:** Dùng tiền tố mã băm để chọn thùng.
- **Bitmap:** Kết hợp các tập ứng viên rồi kiểm tra những điều kiện còn thiếu.
- **Danh sách đảo:** Gom các mã giống nhau để đếm số từ khóa thỏa mãn.

Câu kết:

> Trong mỗi bài, ta đã tránh phải đọc hoặc xét những dữ liệu nào? Những dữ liệu nào vẫn bắt buộc phải kiểm tra?

Câu thứ hai cũng giúp sinh viên nhận ra giới hạn của từng phương pháp. Chẳng hạn, thuật toán trộn danh sách trên `lec12-s07-09` vẫn duyệt toàn bộ các phần tử của những danh sách được chọn, nhưng có thể tránh việc đọc và kiểm tra nội dung của mọi tài liệu trong kho.

---

## V. Thứ tự ưu tiên chỉnh sửa

Nếu thời gian biên tập có hạn, tôi đề xuất thực hiện theo thứ tự sau.

1. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b` — Giải thích hai độ sâu và quyết định nhân đôi bảng tra.** Đây là chỗ sinh viên khó tự suy ra thuật toán nhất.
2. **`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b` — Minh họa một lượt đống và đếm thao tác.** Việc này giải quyết đồng thời khoảng trống về trực giác, tính đúng và độ phức tạp.
3. **`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03` — Bổ sung quy tắc tách và phóng lớn các trạng thái trung gian.** Đặc biệt cần phân biệt rõ việc chép khóa từ lá với chuyển khóa từ nút trong.
4. **`lec12-s07-06`, `lec12-s07-07` — Bổ sung biến thể có bản ghi bị loại.** Đây là thay đổi ít tốn công nhất trong các đề xuất quan trọng và có thể thực hiện ngay.
5. **`lec12-s07-00` và sau `lec12-s07-09b` — Hoàn thiện câu hỏi xuyên suốt, câu chuyển bài và trang kết thúc.**

**Điều đáng giữ nhất của mạch là bộ dữ liệu nhỏ, phù hợp với việc chạy tay.** Chưa cần thay toàn bộ ví dụ hay bổ sung nhiều lý thuyết. Phần lớn cải thiện có thể đạt được bằng cách cho sinh viên nhìn thấy thêm trạng thái trước thao tác, dự đoán kết quả và tự giải thích quyết định vừa đưa ra.

---

## VI. Chấm điểm

So với lần nhận xét trước, tôi giữ nguyên điểm tổng thể của từng tiêu chí. Bảng bitmap có dấu hiệu được làm sạch về hình thức, nhưng các khoảng trống quan trọng trong khả năng tự kể lại thuật toán vẫn còn. Những hình minh họa tốt nhất hiện tại cũng đã được tính vào điểm của lần đánh giá trước.

*Phạm vi đánh giá: báo cáo dựa trên 12 ảnh chụp hiện tại, `mach.md` và `nhan-xet-truoc.md`. Tôi không truy cập được đường dẫn trực tuyến qua công cụ duyệt web. Tệp `mach.md` được cung cấp không có dấu `⟨bấm k⟩`, nên không thể xác nhận những thay đổi chỉ xuất hiện ở các lượt bấm trung gian. Các nhận xét về mức độ thực hiện dựa trên nội dung quan sát được ở trạng thái cuối.*

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
