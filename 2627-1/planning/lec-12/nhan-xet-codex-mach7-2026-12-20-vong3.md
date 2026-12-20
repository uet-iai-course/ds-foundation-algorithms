# Nhận xét của Codex: mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `16fcc8b`; 12 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach7-2026-12-20-vong2.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét sau chỉnh sửa – Mạch 7 «Bài tập trên lớp»

*Bài 12 – Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ*

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em được thực hành bốn bài để kiểm tra xem mình có hiểu cách tổ chức chỉ mục và tìm đúng kết quả truy vấn hay không. Hai bài đầu dùng cùng mười khóa để xây dựng hai cấu trúc chỉ mục khác nhau, hai bài sau dùng chỉ mục để tìm những bản ghi hoặc tài liệu thỏa mãn điều kiện cho trước.

Vì sao cần học bốn cách này cùng nhau, mỗi cách giúp tránh đọc những dữ liệu nào và khi nào nên chọn cách nào — **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 2. Các phương pháp và cách chúng hoạt động

#### 2.1. Dựng B+-Tree bậc 4

`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`

**Ý tưởng.** Em lưu các khóa theo thứ tự trong những lá có sức chứa giới hạn và dùng các mốc phân cách ở tầng trên để tìm đến đúng lá.

**Em chạy tay như sau.**

1. Em bắt đầu với cây rỗng, đưa lần lượt 2, 3, 5 vào một lá.
2. Khi thêm 7, lá vượt sức chứa. Em chia thành hai lá chứa 2, 3 và 5, 7. Em chép 5 lên làm mốc ở gốc.
3. Khi thêm 17 rồi 23, em tiếp tục tách lá và chép các khóa 11 rồi 19 lên cha.
4. Khi thêm 31, lá cuối tách thành hai lá chứa 19, 23 và 29, 31. Em chép 29 lên cha.
5. Gốc bây giờ có năm con, vượt giới hạn bốn con. Em chia thành nhóm ba con bên trái và hai con bên phải. Em chuyển 19 lên làm gốc mới.
6. Em chèn tiếp 9 vào lá chứa 5, 7. Lá vẫn đủ chỗ.
7. Khi thêm 10, lá này phải tách thành hai lá chứa 5, 7 và 9, 10. Cha nhận thêm mốc 9.
8. Cuối cùng, em đi sang trái ở gốc 19, rồi chọn nhánh từ 5 đến trước 9 để chèn 8.

**Vì sao cách này đúng?** Các mốc phân cách chia khóa thành từng khoảng. Sau khi tách, những khóa thuộc cùng khoảng vẫn được tìm thấy bằng cách đi theo các mốc tương ứng. Các nút mới cũng không còn vượt sức chứa.

Đây là phương pháp đầu tiên nên em chưa có phương pháp trước để so sánh.

**Điều em chưa tự giải thích được.**

- Trước khi xem lời giải, em phải chia một nút trong có năm con như thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-01`).
- Vì sao quy ước của bài chọn ba con trái, hai con phải thay vì ngược lại và cách chọn khóa giữa khi có hai khóa ở giữa — **không rút ra được từ trang chiếu** (`lec12-s07-02`) một cách đầy đủ. Em làm theo được hình và công thức.
- Vì sao phải chép khóa khi tách lá nhưng phải chuyển khóa khi tách nút trong — **không rút ra được từ trang chiếu** (`lec12-s07-02`) ở mức giải thích nguyên nhân. Em đã đọc được quy tắc thực hiện.

#### 2.2. Băm mở rộng

`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Em biến mỗi khóa thành một dãy bit, dùng phần đầu của dãy bit để chọn thùng và chia thùng khi cần thêm chỗ.

**Em chạy tay như sau.**

1. Em chia từng khóa cho tám, lấy phần dư rồi viết thành ba bit.
2. Ban đầu mọi khóa vào chung một thùng. Khi thêm 7, em chia thành hai thùng theo bit đầu tiên.
3. Em thêm 11 vào A. Khi thêm 17, A đã đầy nên em dùng thêm một bit để chia A thành A và C.
4. Khi thêm 19, C cũng đầy. Em tiếp tục dùng thêm một bit để chia C thành C và D.
5. Bảng tra lúc này có tám mục. Một số mục cùng dẫn đến một thùng.
6. Em thêm 23 vào B. Đến khi thêm 29, B đã đầy nhưng đang có bốn mục cùng dẫn đến nó. Em chia bốn mục thành hai nhóm mà không cần mở rộng bảng tra.
7. Hai mục bắt đầu bằng `10` dẫn tới B chứa 5, 29. Hai mục bắt đầu bằng `11` dẫn tới E chứa 7, 23.
8. Em thêm 31 vào E. Nếu thùng đầy mà đã dùng hết ba bit thì đề bài yêu cầu nối thùng tràn.

**Vì sao cách này đúng?** Các khóa được phân vào thùng theo phần đầu của mã băm. Khi tách, em dùng thêm một bit để phân biệt hai nhóm. Muốn tìm lại một khóa, em tính lại mã băm và đi theo mục bảng tra tương ứng.

**Khác bài trước thế nào?** Cây phân chia theo thứ tự lớn bé của khóa. Băm phân chia theo mã băm. Chẳng hạn, các khóa 3, 11, 19 có giá trị khác nhau nhưng đều nằm trong D.

**Điều em chưa tự giải thích được.**

- Hai loại độ sâu có ý nghĩa gì ngay khi bắt đầu làm bài — **không rút ra được từ trang chiếu** (`lec12-s07-04`). Em phải đọc các hình ở cuối lời giải để suy ra.
- Vì sao khi hai độ sâu bằng nhau thì bảng tra phải đọc thêm một bit — **không rút ra được từ trang chiếu** (`lec12-s07-05`) một cách trực tiếp. Em biết áp dụng công thức nhưng chưa nhìn thấy nguyên nhân.
- Cấu trúc cụ thể sau khi nối thùng tràn — **không rút ra được từ trang chiếu** (`lec12-s07-04`, `lec12-s07-05b`).

#### 2.3. Bitmap Index theo khoảng lương

`lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em dùng từng hàng bit để đánh dấu những bản ghi thỏa một điều kiện, kết hợp các hàng để tìm ứng viên rồi kiểm tra điều kiện còn thiếu.

**Em chạy tay như sau.**

1. Em đánh số 12 bản ghi và xác định từng người thuộc khoảng lương nào.
2. Với mỗi người, em ghi một ở hàng khoảng lương tương ứng và ghi không ở ba hàng còn lại.
3. Em lập hàng Finance, đánh dấu bản ghi 2 và 9.
4. Em giữ những cột được đánh dấu đồng thời ở hàng Finance và hàng lương từ 70 nghìn trở lên.
5. Em thu được hai ứng viên là bản ghi 2 và 9.
6. Em đọc lương thực tế của hai người, lần lượt là 90 nghìn và 80 nghìn. Cả hai đều đạt yêu cầu.

**Vì sao cách này đúng?** Những người có lương từ 80 nghìn đều thuộc nhóm từ 70 nghìn trở lên nên bước lọc không bỏ sót người cần tìm. Tuy nhiên, nhóm này còn chứa những người chưa đạt 80 nghìn nên em phải kiểm tra lương thực tế.

**Khác bài trước thế nào?** Băm giúp em tìm thùng chứa một khóa. Bitmap giúp em kết hợp nhiều điều kiện trên cùng một tập bản ghi.

**Điều em chưa quan sát được.** Trong ví dụ này, cả hai ứng viên đều đạt yêu cầu. Một trường hợp thực tế mà phép AND giữ lại nhưng bước kiểm tra lương loại bỏ — **không rút ra được từ trang chiếu** (`lec12-s07-07`) với tập Finance đã cho.

#### 2.4. Tìm tài liệu chứa ít nhất k trong q từ khóa

`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Em trộn các danh sách mã tài liệu đã sắp tăng, gom những mã giống nhau và đếm số danh sách chứa mỗi mã.

**Em chạy tay như sau.**

1. Em lấy mã đầu của mỗi danh sách đưa vào đống nhỏ nhất, đồng thời ghi nhớ mã đó đến từ danh sách nào.
2. Em nhìn mã nhỏ nhất đang có trong đống và bắt đầu đếm từ không.
3. Em lấy một phần tử mang mã đó ra, tăng số đếm rồi đưa phần tử kế tiếp của chính danh sách vừa lấy vào đống nếu còn.
4. Em tiếp tục đến khi mã nhỏ nhất thay đổi hoặc đống rỗng.
5. Nếu số đếm đạt ngưỡng yêu cầu, em xuất mã tài liệu vừa xét một lần.
6. Em lặp lại cho đến khi đống rỗng.

Trong ví dụ cụ thể:

- Đầu tiên, em lấy mã 1 của `data`, đưa mã 2 của `data` vào. Mã nhỏ nhất vẫn là 1.
- Em lấy tiếp mã 1 của `clean`, đưa mã 3 của `clean` vào. Em đã gặp mã 1 hai lần nên xuất tài liệu 1.
- Lượt tiếp theo, mã 2 xuất hiện trong `data` và `base`. Em xuất 2, bổ sung mã 3 của `base`. Danh sách `data` đã hết.
- Lượt cuối, mã 3 xuất hiện trong `clean` và `base`. Em xuất 3. Đống rỗng.

**Vì sao cách này đúng?** Các danh sách tăng nghiêm ngặt nên một danh sách chỉ đóng góp một lần cho mỗi mã. Khi đang xét mã nhỏ nhất, những danh sách còn chứa mã đó phải có nó ở đầu phần chưa xử lý. Lấy hết các đầu trùng nhau sẽ đếm đúng số danh sách chứa mã đang xét.

**Khác bài trước thế nào?** Bài bitmap yêu cầu đồng thời thỏa hai điều kiện. Bài này cho phép tài liệu chỉ cần thỏa một số trong nhiều điều kiện. Em phải đếm xem mỗi tài liệu chứa bao nhiêu từ khóa.

**Điều em chưa tự giải thích được.**

- Từ yêu cầu tìm tài liệu, làm sao nghĩ ra việc cần dùng đống nhỏ nhất — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09`).
- Một tài liệu được lấy ra nhưng bị loại do không đủ từ khóa sẽ xuất hiện thế nào trong ví dụ — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Cả ba tài liệu đều đạt ngưỡng.
- Nếu một danh sách ban đầu rỗng thì khởi tạo đống và đếm số lần đẩy như thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-09`, `lec12-s07-09b`).

### 3. Em hiểu các công thức trên trang như thế nào?

#### 3.1. B+-Tree

`lec12-s07-01`–`lec12-s07-03`

- **\(n=4\).** Đây là giới hạn số con trỏ của một nút theo đề bài. Khi gốc tạm có năm con, em biết phải tách. Lá có giới hạn riêng là ba khóa.
- **\(P_1,\ldots,P_5\).** Đây là năm con trỏ của gốc tạm. Hình cho em biết ba con trỏ đầu thuộc nhóm trái, hai con trỏ cuối thuộc nhóm phải.
- **\(t=\lceil(n+1)/2\rceil=\lceil5/2\rceil=3\).** Em cộng thêm một vào sức chứa tối đa vì nút vừa tràn, chia đôi rồi làm tròn lên. Đối chiếu với hình, em hiểu kết quả ba là số con được giữ ở nhóm trái. Hai con còn lại thuộc nhóm phải. Khóa 19 nằm tại ranh giới hai nhóm nên được chuyển lên.
- **\(8<9\), \([5,9)\), \([9,11)\).** Khoảng thứ nhất nhận khóa từ 5 đến trước 9. Khoảng thứ hai nhận khóa từ 9 đến trước 11. Em dùng kết quả so sánh để đưa 8 vào nhánh thứ nhất.

Đại lượng \(t\) có được định nghĩa chính thức là số con bên trái hay vị trí khóa cần chuyển, và đây có phải quy ước duy nhất hay không — **không rút ra được từ trang chiếu** (`lec12-s07-02`). Em suy ra cách dùng từ ví dụ.

#### 3.2. Băm mở rộng

`lec12-s07-04`–`lec12-s07-05b`

- **\(h(x)=x\bmod8\).** \(x\) là khóa. Em lấy phần dư khi chia cho tám, viết thành ba bit rồi dùng các bit đầu để tra thùng.
- **\(g=0\).** Ban đầu em chưa dùng bit nào để phân biệt các thùng.
- **\(g_j\).** Từ các nhóm bit được khoanh trên hình, em hiểu đây là số bit đầu được cố định để xác định thùng \(j\).
- **\(g_j=g\Rightarrow g\leftarrow g+1\).** Khi cần tách một thùng đã dùng đủ số bit mà bảng tra đang đọc, em cho bảng tra đọc thêm một bit. Trong bảng, độ sâu chung lần lượt tăng từ không lên một, hai rồi ba.
- **\(g_A=g=0,\ g_A=g=1,\ g_C=g=2\).** Đây là trạng thái trước ba lần tách khi chèn 7, 17, 19. Em dùng chúng để kiểm tra điều kiện tăng độ sâu chung.
- **\(g_B=1<g=3\).** Bảng tra đọc ba bit, trong khi B mới được xác định bởi một bit. Em có thể chia các mục đang trỏ đến B mà không tăng độ sâu chung.
- **\(2^{g-g_B}=2^{3-1}=4\).** Em lấy số bit bảng tra sử dụng trừ số bit đã cố định cho B. Còn hai bit tự do, tạo thành bốn cách điền, tương ứng bốn mục bảng tra.
- **\(2^{3-2}=2\).** Sau khi tách, mỗi thùng cố định hai bit, còn một bit tự do nên nhận hai mục.
- **\(2+1+1+2+2=8=2^3\).** Em cộng số mục trỏ đến A, C, D, B, E. Tổng bằng tám, đúng số tổ hợp của ba bit. Em dùng phép cộng để kiểm tra việc phân bổ các mục.
- **\(g_j=3\).** Thùng đã sử dụng hết ba bit của mã băm. Nếu cần chèn thêm vào thùng đầy, đề yêu cầu nối thùng tràn.

Khi cả độ sâu chung và độ sâu của thùng đều bằng ba, công thức tăng độ sâu trên trang lời giải có còn được áp dụng hay không — **không rút ra được từ trang chiếu** (`lec12-s07-05`) nếu chỉ đọc riêng công thức đó. Em phải quay lại quy ước ở `lec12-s07-04`.

#### 3.3. Bitmap

`lec12-s07-06`, `lec12-s07-07`

- **S1–S4.** Bốn hàng biểu diễn bốn khoảng lương, có các mốc 50, 60 và 70 nghìn. Lương đúng 60 nghìn thuộc S3, lương đúng 70 nghìn thuộc S4.
- **Finance AND S4.** Em xét từng cột và ghi một khi cả hai hàng đều có giá trị một. Kết quả cho biết những người thuộc Finance và có lương từ 70 nghìn.
- **Ngưỡng 80 nghìn.** Em kiểm tra lương thực tế của các ứng viên. Người có lương đúng 80 nghìn vẫn được chọn.

Các phép toán của bài này có thể giải thích đầy đủ từ mặt trang.

#### 3.4. Danh sách đảo và đống nhỏ nhất

`lec12-s07-08`–`lec12-s07-09b`

- **\(L(x_i)\).** Danh sách mã tài liệu chứa từ khóa thứ \(i\). Các mã tăng nghiêm ngặt nên không lặp trong cùng một danh sách.
- **\(T=\sum_i|L(x_i)|\).** Em đếm số phần tử của từng danh sách rồi cộng lại. Ba danh sách có tổng cộng sáu phần tử, mặc dù chỉ có ba mã tài liệu khác nhau.
- **\(q=3,\ k=2,\ T=6\).** Có ba từ khóa, mỗi tài liệu cần chứa ít nhất hai từ khóa, tổng cộng có sáu phần tử đầu vào.
- **\(1\leq k\leq q\).** Ngưỡng yêu cầu có thể từ một từ khóa đến toàn bộ số từ khóa.
- **Đếm \(\geq k\).** Em so số danh sách chứa mã đang xét với ngưỡng để quyết định xuất tài liệu.
- **\(O(\log q)\).** Chi phí của một lần lấy hoặc chèn vào đống có \(q\) phần tử.
- **\(O(q)\).** Chi phí tạo đống ban đầu từ các đầu danh sách.
- **\(6+3=T+(T-q)\).** Em hiểu sáu là số lần lấy ra. Ba là số lần đẩy thêm sau khi đã đưa ba phần tử đầu vào đống lúc khởi tạo. Em dùng phép tính này để đếm tổng số thao tác lấy và đẩy.
- **\(O(q)+O(T\log q)\).** Em cộng chi phí khởi tạo với chi phí xử lý các phần tử. Vì mỗi danh sách chỉ cần một đại diện, kích thước đống không vượt quá số danh sách.

Vì sao luôn có đúng \(T-q\) lần đẩy bổ sung khi có danh sách rỗng, và chi phí được hiểu thế nào khi chỉ có một danh sách — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09b`).

---

## II. Đánh giá bản sau chỉnh sửa so với nhận xét lần trước

**Bản này có tiến bộ thực chất.** Ba thay đổi có giá trị nhất nằm ở `lec12-s07-02`, `lec12-s07-05` và `lec12-s07-09b`. Sinh viên có thêm căn cứ để tính toán, theo dõi thuật toán và giải thích lời giải.

Tuy nhiên, những thay đổi tập trung nhiều vào bổ sung công thức và chi tiết lời giải. Phần dẫn dắt để sinh viên tự phát hiện thao tác cần làm vẫn còn yếu.

Tôi đã kiểm tra lại các lần tách cây, phân thùng, các hàng bitmap và số thao tác trên đống. Kết quả chạy tay của cả bốn ví dụ đều đúng với dữ liệu đề bài. Có hai công thức cần bổ sung điều kiện áp dụng để tránh khái quát sai.

### 1. Những đề xuất đã được thực hiện

#### `lec12-s07-02` — Bổ sung quy tắc tách và công thức chia con

**Mức độ thực hiện: khá tốt.**

So với mô tả trong nhận xét trước, bản hiện tại đã có thêm hai thành phần quan trọng:

- Câu nhắc lại về việc chép khóa đầu lá mới và chuyển khóa giữa của nút trong.
- Công thức tính \(t\) với phép thay số cụ thể cho trường hợp năm con.

Hình chèn 31 vốn đã là điểm mạnh ở bản trước. Công thức mới giúp sinh viên nối được con số ba trong phép tính với ba con trỏ bên trái hình.

Đây là cải thiện rõ ràng đối với khả năng tự làm lại bài.

Phần còn thiếu là định nghĩa \(t\) ngay cạnh công thức, lý do hai thao tác chép và chuyển khác nhau, cùng minh họa lần tràn lá đầu tiên.

#### `lec12-s07-05` — Bổ sung điều kiện tăng độ sâu chung

**Mức độ thực hiện: khá.**

Bản hiện tại có công thức

\[
g_j=g\Rightarrow g\leftarrow g+1
\]

và cột “Trước tách” ghi rõ trạng thái của từng thùng.

Đây là một cải tiến hữu ích. Trước đây, sinh viên chủ yếu nhìn thấy kết quả độ sâu tăng lần lượt. Bây giờ, các em có thể kiểm tra điều kiện dẫn đến từng lần tăng.

Việc dùng màu khác nhau cho \(g_j\) và \(g\) trong công thức cũng giúp phân biệt hai đại lượng.

Tuy nhiên, điều kiện chưa bao quát giới hạn ba bit. Hơn nữa, trang vẫn thiếu hình cho thấy tại sao một mục bảng tra hiện có không đủ để phân biệt hai thùng mới.

#### `lec12-s07-09b` — Minh họa chi tiết lượt đầu của đống

**Mức độ thực hiện: tốt, là thay đổi đáng giá nhất của lần sửa này.**

Bản hiện tại đã thể hiện được:

- Đống sau khi khởi tạo.
- Lần lấy `(1, d)` và đưa `(2, d)` vào.
- Trạng thái vẫn còn `(1, c)` ở đỉnh.
- Lần lấy `(1, c)` và đưa `(3, c)` vào.
- Kết quả đếm hai và xuất tài liệu 1.
- Hai lượt còn lại cùng số lần đẩy tương ứng.

Nhờ đó, sinh viên có thể kể lại diễn biến bên trong một lượt. Đây chính là một khoảng trống lớn được nêu trong nhận xét trước.

Điểm hạn chế là ví dụ mới được đặt vào trang vốn đã chứa bất biến và công thức độ phức tạp. Các ô và chú thích vì thế khá nhỏ, trong khi `lec12-s07-09` vẫn còn nhiều khoảng trắng.

#### `lec12-s07-09b` — Liên hệ số thao tác cụ thể với độ phức tạp

**Mức độ thực hiện: khá tốt.**

Phép tính mới

\[
6+3=T+(T-q)
\]

giúp nối sáu phần tử đầu vào với số thao tác trên đống. Đây là bước tiến so với việc chuyển trực tiếp từ hình chạy tay sang ký hiệu độ phức tạp.

Dù vậy, sinh viên vẫn phải tự đoán số sáu biểu diễn số lần lấy và số ba biểu diễn số lần đẩy bổ sung. Phép tính cũng đang ngầm giả sử cả \(q\) danh sách đều không rỗng.

### 2. Những điểm tốt được duy trì từ bản trước

Các thành phần dưới đây vẫn có giá trị, nhưng đã được ghi nhận trong `nhan-xet-truoc.md`, nên không nên tính toàn bộ thành cải tiến mới của vòng này.

- **`lec12-s07-02`** — Hình gốc tạm có năm con, chia ba trái hai phải, phân biệt chép 29 và chuyển 19.
- **`lec12-s07-03`** — Đường tìm 8 cùng hai khoảng kề khóa phân cách 9.
- **`lec12-s07-05b`** — Hình trước và sau khi chèn 29, số bit tự do và số mục cùng trỏ đến một thùng.
- **`lec12-s07-07`** — Bảng bitmap căn thẳng cột, đường kẻ ngang dễ đọc, có hàng lương để đối chiếu.
- **`lec12-s07-09b`** — Việc đặt bất biến, ví dụ và chi phí trên cùng một trang.

Trong số này, `lec12-s07-05b` vẫn là trang liên kết hình vẽ với phép tính hiệu quả nhất.

### 3. Những đề xuất chưa được thực hiện đầy đủ

- **`lec12-s07-00`** — Chưa có hai câu hỏi xuyên suốt, hình phân nhóm bốn bài và nhiệm vụ chung cho sinh viên.
- **`lec12-s07-01`** — Chưa có cây mẫu hoặc quy ước tách ngay trên trang đề bài.
- **`lec12-s07-02`** — Chưa minh họa riêng lần chèn 7 làm tràn lá. Bảng chưa thể hiện đầy đủ cây sau từng lần tách.
- **`lec12-s07-03`** — Chưa có ba trạng thái liên tiếp khi chèn 9, 10, 8.
- **`lec12-s07-04`** — Chưa có hình định nghĩa độ sâu chung và độ sâu cục bộ.
- **`lec12-s07-05`** — Chưa minh họa đầy đủ một lần nhân đôi bảng tra.
- **`lec12-s07-05b`** — Chưa tổng kết ba trường hợp xử lý thùng đầy, chưa có ví dụ nối thùng tràn. Hai thời điểm chèn 29 và 31 vẫn nằm chung một hình.
- **`lec12-s07-06`** — Chưa có trục lương thể hiện phần chênh lệch giữa 70 và 80.
- **`lec12-s07-07`** — Chưa có biến thể giúp quan sát ứng viên bị loại.
- **`lec12-s07-08`** — Chưa dẫn dắt từ nhu cầu tìm mã đầu nhỏ nhất đến việc sử dụng đống.
- **`lec12-s07-09`** — Chưa tận dụng khoảng trắng để minh họa thuật toán. Phần minh họa đã được bổ sung ở trang sau.
- **`lec12-s07-09b`** — Chưa xử lý trường hợp một danh sách, danh sách rỗng và trường hợp tài liệu không đạt ngưỡng.
- **`lec12-s07-00`–`lec12-s07-09b`** — Chưa thấy các câu chuyển bài và trang tổng kết được đề xuất.

### 4. Nhận định chung dưới góc nhìn sinh viên

Ở bản trước, sinh viên dễ gặp khó khăn ngay cả khi kể lại một số thao tác trong lời giải. Bản hiện tại đã cải thiện đáng kể điều đó, nhất là ở bài dùng đống.

Khoảng cách còn lại có thể nhận thấy qua bốn câu hỏi:

- `lec12-s07-02` — Nếu thay đổi bậc của cây, em có tự chọn được khóa cần chuyển lên không?
- `lec12-s07-05` — Nếu một thùng khác đầy, em có tự quyết định được cần nhân đôi bảng tra hay không?
- `lec12-s07-07` — Em có chỉ ra được một bản ghi mà bỏ bước kiểm tra lương sẽ trả về sai không?
- `lec12-s07-08` — Nếu chưa được nhắc đến đống, em có tự nhận ra nhu cầu duy trì mã nhỏ nhất không?

**Bản hiện tại giúp sinh viên theo dõi lời giải tốt hơn, nhưng chưa tạo đủ cơ hội để sinh viên tự đưa ra quyết định trước khi thấy đáp án.**

---

## III. Những điểm cần sửa trước hết về nội dung và tính chính xác

### 1. `lec12-s07-05` — Bổ sung điều kiện cho công thức tăng độ sâu

Công thức hiện tại dễ khiến sinh viên hiểu rằng cứ hai độ sâu bằng nhau thì tăng độ sâu chung.

Với quy ước mã băm chỉ có ba bit ở `lec12-s07-04`, cần viết đầy đủ hơn.

Khi cần chèn vào một thùng đã đầy:

- Nếu \(g_j<g\), tách thùng và phân lại các mục bảng tra hiện có.
- Nếu \(g_j=g<3\), nhân đôi bảng tra rồi tách thùng.
- Nếu \(g_j=3\), nối thùng tràn theo quy ước của bài.

Công thức nổi bật ở `lec12-s07-05` nên sửa thành

\[
\boxed{g_j=g<3\quad\Rightarrow\quad g\leftarrow g+1}
\]

Ngay dưới đó, thêm một câu:

> Thùng đã dùng hết các bit mà bảng tra đang đọc, nên muốn phân biệt hai thùng mới, bảng tra phải đọc thêm một bit.

Điều này vừa sửa điều kiện áp dụng, vừa giải thích nguyên nhân của phép tính.

### 2. `lec12-s07-09b` — Làm rõ số lần đẩy và trường hợp danh sách rỗng

Phép tính \(T-q\) đúng cho ví dụ hiện tại vì cả ba danh sách đều có phần tử.

Trong bài toán tổng quát, nếu một từ khóa không xuất hiện trong tài liệu nào thì danh sách tương ứng rỗng. Khi đó, không có phần tử đầu để đưa vào đống lúc khởi tạo.

Nên sửa câu đầu ở `lec12-s07-09` thành:

> Với mỗi danh sách không rỗng, đưa một cặp gồm mã đầu và tên danh sách vào đống nhỏ nhất.

Ở `lec12-s07-09b`, gọi \(r\) là số danh sách không rỗng. Khi đó:

\[
\underbrace{T}_{\text{số lần lấy}}
+
\underbrace{(T-r)}_{\text{số lần đẩy sau khởi tạo}}.
\]

Trong ví dụ, \(r=q=3\), nên vẫn có sáu lần lấy và ba lần đẩy.

Nếu muốn giữ bài trình bày đơn giản, có thể chỉ cần ghi rõ giả thiết tất cả danh sách đều không rỗng trước công thức hiện tại.

### 3. `lec12-s07-08`, `lec12-s07-09b` — Bao quát trường hợp chỉ có một danh sách

Đề cho phép \(1\leq k\leq q\), bao gồm trường hợp \(q=1\).

Khi đó, \(\log 1=0\), trong khi thuật toán vẫn phải duyệt các phần tử của danh sách.

Có thể viết công thức tổng quát:

\[
\boxed{O\bigl(q+T\log(q+1)\bigr)}
\]

Hoặc giữ công thức hiện tại và ghi rõ áp dụng khi \(q\geq2\). Với một danh sách, thời gian là \(O(1+T)\).

Tôi nghiêng về cách thứ hai nếu sinh viên đang học cách suy ra độ phức tạp từ các thao tác trên đống, vì nó giữ được công thức quen thuộc và giải thích được trường hợp biên.

### 4. `lec12-s07-02` — Định nghĩa rõ \(t\) và khóa phân cách

Cụm “chuyển khóa giữa” vẫn có thể gây bối rối khi nút tạm chứa bốn khóa 5, 11, 19, 29. Hai khóa 11 và 19 đều có thể được sinh viên coi là khóa giữa.

Nên viết:

> Theo quy ước của bài, nhóm trái nhận \(t\) con. Chuyển khóa phân cách giữa con thứ \(t\) và con thứ \(t+1\) lên cha.

Sau đó mới hiện:

\[
t=\left\lceil\frac{n+1}{2}\right\rceil
=\left\lceil\frac52\right\rceil=3.
\]

Trên hình, nối trực tiếp số 3 với ngoặc chứa \(P_1,P_2,P_3\). Đặt vạch phân cách giữa \(P_3\) và \(P_4\), ghi “khóa phân cách 19”.

Sinh viên sẽ hiểu phép tính đang quyết định điều gì và vì sao chọn 19.

---

## IV. Đề xuất cải thiện trực quan theo từng cụm trang

### 1. `lec12-s07-00` — Cho sinh viên thấy hai vấn đề chung

Trang mở đầu đã có mục tiêu tổng quát, nhưng danh sách “dựng B+-Tree · tách thùng · bitmap theo khoảng · ít nhất k trong q” vẫn giống mục lục.

Nên dùng khoảng trắng để đặt hai nhóm hình cạnh nhau.

**Nhóm bên trái — Khi dữ liệu tăng, chỉ mục thay đổi thế nào?**

- Hình một lá `[2, 3, 5]` nhận thêm 7 rồi tách thành hai lá.
- Hình một thùng `[2, 3, 5]` nhận thêm 7 rồi chia theo bit đầu.
- Chú thích “Cùng mười khóa, hai cách tổ chức”.

**Nhóm bên phải — Khi truy vấn có nhiều điều kiện, làm sao tìm đúng kết quả?**

- Hai hàng bit có hai cột cùng được đánh dấu.
- Ba danh sách mã tài liệu với mã 1 xuất hiện ở hai hàng.
- Chú thích “Lọc ứng viên và đếm điều kiện thỏa”.

Dòng cuối có thể thay bằng một nhiệm vụ xuyên suốt:

> Sau mỗi bài, hãy chỉ ra dữ liệu nào ta có thể bỏ qua và thông tin nào vẫn phải kiểm tra để trả lời đúng.

Câu hỏi này gắn bốn bài tập với chủ đề tìm kiếm trên dữ liệu ngoài bộ nhớ.

### 2. B+-Tree — Cho thấy trạng thái trước khi tách

#### `lec12-s07-01` — Đặt cây mẫu cạnh đề bài

Nửa phải trang hiện còn trống nhiều. Có thể đặt một cây hai tầng nhỏ:

- Gốc chứa mốc 5.
- Lá trái `[2, 3, □]`.
- Lá phải `[5, 7, □]`.
- Nhánh trái ghi “nhỏ hơn 5”.
- Nhánh phải ghi “từ 5 trở lên”.

Dưới hình ghi ba quy ước ngắn:

1. Nút trong có tối đa bốn con và ba khóa phân cách.
2. Lá có bốn khóa thì chia đều, chép khóa nhỏ nhất của lá phải lên cha.
3. Nút trong có năm con thì chia ba trái, hai phải theo quy ước của bài.

Có thể để hình xuất hiện sau khi sinh viên đã thử chèn bốn khóa đầu tiên nhằm giữ tính chất bài tập.

#### `lec12-s07-02` — Tách hai tình huống quan trọng thành hai hình lớn

Trang hiện có bảng, câu nhắc lại, công thức và sơ đồ cây. Việc bổ sung công thức làm phần toán rõ hơn, đồng thời khiến hình cây ở phía dưới càng nhỏ so với lượng thông tin cần đọc.

Nên tổ chức thành hai trạng thái trình chiếu hoặc hai trang riêng.

**Trạng thái thứ nhất — Chèn 7 làm tràn lá**

Vẽ bốn bước liên tiếp:

1. Lá `[2, 3, 5]`, khóa 7 đang chờ chèn.
2. Lá tạm `[2, 3, 5, 7]`, ô thứ tư viền cam, ghi “4 khóa, tối đa 3”.
3. Hai lá `[2, 3]` và `[5, 7]`.
4. Mũi tên nét đứt từ số 5 ở lá phải lên gốc `[5]`.

Chú thích:

> Khóa 5 vẫn nằm ở lá. Cha giữ một bản sao để chỉ nơi bắt đầu nhánh phải.

**Trạng thái thứ hai — Chèn 31 làm tràn cả cha**

Giữ sơ đồ hiện có, bổ sung phần xuất phát và phóng lớn:

1. Lá cuối `[19, 23, 29]` nhận 31.
2. Lá tách thành `[19, 23]` và `[29, 31]`.
3. Chép 29 lên cha, tạo nút tạm `[5 | 11 | 19 | 29]`.
4. Đếm năm con trỏ và tính số con bên trái.
5. Khoanh ba con trái, hai con phải.
6. Chuyển 19 lên gốc mới.

Đặt cạnh hai mũi tên một câu giúp phân biệt bản chất thao tác:

> 29 còn ở lá vì đó là khóa dữ liệu. Mốc 19 rời nút trong cũ để phân cách hai nhánh của gốc mới. Khóa dữ liệu 19 vẫn nằm ở lá.

Bảng hiện tại nên giữ làm phần tổng hợp sau khi đã quan sát hai tình huống.

Ngoài ra, `lec12-s07-01` yêu cầu ghi cây sau mỗi lần tách nút. Bảng ở `lec12-s07-02` mới ghi các lá vừa tách và gốc sau khi chèn. Có thể bổ sung một dải hình cây thu nhỏ sau các lần chèn 7, 17, 23 để lời giải đáp ứng đầy đủ đề bài.

#### `lec12-s07-03` — Phóng lớn nhánh thay đổi

Đường tìm 8 hiện có là một chi tiết tốt. Tuy nhiên, bức hình cuối yêu cầu sinh viên tự hình dung ngược lại hai bước trước.

Nên cho nhánh trái thay đổi theo ba lượt:

- **Chèn 9.** `[5, 7, □]` thành `[5, 7, 9]`.
- **Chèn 10.** `[5, 7, 9, 10]` tách thành `[5, 7]` và `[9, 10]`. Mốc 9 xuất hiện ở cha.
- **Chèn 8.** Tô khoảng \([5,9)\), cho 8 đi xuống rồi hiện `[5, 7, 8]`.

Làm nhạt phần cây không thay đổi để người học tập trung vào nhánh đang xét.

Câu kiểm tra cuối trang:

> Nếu tìm khóa 9, em đi cùng nhánh với 8 hay với 10?

Câu hỏi này kiểm tra trực tiếp việc sinh viên hiểu dấu bằng tại khóa phân cách.

### 3. Băm mở rộng — Giải thích vì sao phải nhân đôi bảng tra

Đây vẫn là cụm cần ưu tiên cải thiện nhiều nhất. Công thức mới ở `lec12-s07-05` giúp sinh viên thực hiện phép tính, nhưng hai đại lượng quyết định phép tính xuất hiện quá sớm so với phần giải thích trực quan.

#### `lec12-s07-04` — Cho sinh viên nhìn thấy hai loại độ sâu

Đặt một hình mẫu gồm bốn mục bảng tra `00`, `01`, `10`, `11`.

- `00`, `01` cùng trỏ đến A.
- `10`, `11` cùng trỏ đến B.
- Khoanh cả hai bit ở cột mục bảng tra, ghi “Bảng tra đọc 2 bit, \(g=2\)”.
- Tô bit `1` chung của hai mục cuối, ghi “Thùng B được xác định bởi 1 bit, \(g_B=1\)”.

Đặt hai định nghĩa ngay cạnh hình:

> \(g\) là số bit đầu dùng để tra bảng.
> \(g_j\) là số bit đầu dùng để xác định thùng \(j\).

Thêm một phép tính mẫu:

\[
19\bmod8=3=(011)_2.
\]

Lần lượt khoanh `0`, `01`, `011` để sinh viên thấy cùng một mã băm được sử dụng ra sao khi độ sâu chung tăng.

#### `lec12-s07-05` — Minh họa một lần nhân đôi thật đầy đủ

Bảng tổng hợp hiện tại đã chính xác và có thêm cột “Trước tách”. Tuy nhiên, một dòng như `A (00) [17] 2` vẫn yêu cầu sinh viên đồng thời giải mã tên thùng, địa chỉ, khóa và độ sâu.

Nên chọn lần chèn 17 để minh họa đầy đủ trước khi hiện bảng tổng hợp.

**Khung trái — Trước khi chèn 17**

- Mục `0` trỏ đến A `[2, 3, 11]`.
- Mục `1` trỏ đến B `[5, 7, □]`.
- Khóa 17 mang mã `001` đang đi vào A.
- Tô viền A và ghi “Đầy”.

Đặt câu hỏi cho sinh viên dự đoán:

> A chỉ có một mục bảng tra trỏ tới. Nếu chia A thành hai thùng, em lấy đâu ra hai địa chỉ để phân biệt chúng?

**Khung giữa — Nhân đôi bảng tra**

Vẽ `0` tách thành `00`, `01` và `1` tách thành `10`, `11`. Trong thời điểm này, cho hai mục đầu cùng trỏ A và hai mục cuối cùng trỏ B.

Đây là trạng thái trung gian rất đáng bổ sung vì nó phân biệt hai thao tác nhân đôi bảng tra và tách thùng.

**Khung phải — Phân phối lại khóa**

- `00` trỏ đến A `[17]`.
- `01` trỏ đến C `[2, 3, 11]`.
- `10`, `11` cùng trỏ đến B `[5, 7]`.

Tô bit thứ hai của các mã `001`, `010`, `011`, `011`.

Chú thích:

> Bảng tra đọc thêm một bit để phân biệt A và C. B vẫn giữ nguyên nội dung dù số mục trỏ đến B đã tăng.

Sau đó mới hiện công thức tăng độ sâu và giao lần chèn 19 cho sinh viên tự dự đoán.

#### `lec12-s07-05b` — Đặt hai quyết định đối lập cạnh nhau

Nên đổi tiêu đề trang thành:

> Vì sao chèn 19 phải nhân đôi bảng tra, còn chèn 29 thì không?

Dùng hai hình có cùng cách bố trí.

**Trước chèn 19**

C chỉ có mục `01` trỏ đến. Muốn chia C, cần tạo hai địa chỉ `010` và `011`.

**Trước chèn 29**

B đã có bốn mục `100`, `101`, `110`, `111`. Chỉ cần phân lại các mục này thành hai nhóm.

Có thể đặt trực tiếp trên hình:

\[
\underbrace{1**}_{4\text{ mục}}
\quad\longrightarrow\quad
\underbrace{10*}_{2\text{ mục vào B}}
\quad
\underbrace{11*}_{2\text{ mục vào E}}.
\]

Ghi rõ dấu `*` là bit có thể nhận 0 hoặc 1.

Sau khi sinh viên nhìn thấy bốn mục chia thành hai nhóm, mới hiện công thức:

\[
\boxed{\text{Số mục trỏ đến thùng }j=2^{g-g_j}}
\]

Việc đặt tên đại lượng ở vế trái giúp sinh viên biết số bốn và số hai đang đếm mục bảng tra, tránh nhầm với số bản ghi trong thùng.

**Tách thời điểm chèn 31.** Hình hiện tại mang nhãn “sau 29” nhưng đã có số 31 trong ô nét đứt. Dù có chú thích “chèn tiếp 31”, sinh viên vẫn phải phân biệt hai thời điểm trên cùng hình nhỏ. Nên để ô đó trống cho đến lượt hiện thao tác chèn 31.

**Thêm bài kiểm tra ngắn về thùng tràn.**

Sau cấu trúc cuối, yêu cầu chèn thêm 27.

- Mã băm của 27 là `011`.
- D đã chứa `[3, 11, 19]`.
- D đã dùng đủ ba bit.
- Vẽ thêm một thùng chứa 27 nối với D bằng mũi tên.

Chỉ cần một khóa bổ sung là sinh viên đã quan sát được cả ba trường hợp xử lý thùng đầy.

### 4. Bitmap — Làm cho hai bước lọc thực sự có tác dụng trong ví dụ

Đây là cụm gần như chưa thay đổi so với mô tả ở nhận xét trước. Nội dung đúng, dễ đọc, nhưng ví dụ chưa khai thác hết giá trị sư phạm của việc lọc ứng viên.

#### `lec12-s07-06` — Đưa ngưỡng 70 và 80 lên cùng một trục

Nên thêm trục lương nằm ngang, đơn vị nghìn.

- Đánh dấu 50, 60, 70, 80.
- Chia thành bốn vùng S1–S4.
- Vẽ đường đứng tại 80, ghi “Ngưỡng truy vấn”.
- Tô cam vùng từ 70 đến dưới 80, ghi “Thuộc S4 nhưng chưa đủ”.
- Đặt 72 và 75 trong vùng cam.
- Đặt 80 và 90 trong vùng đạt yêu cầu.

Đặt câu hỏi trước khi hiện lời giải:

> Chỉ biết một người thuộc S4, em đã chắc chắn người đó có lương từ 80 nghìn chưa?

Hình này giúp sinh viên tự phát hiện lý do phải kiểm tra dữ liệu gốc.

#### `lec12-s07-07` — Thêm một biến thể có ứng viên bị loại

**Đây là thay đổi ít tốn công nhất nhưng có thể cải thiện đáng kể khả năng hiểu bài.**

Trong ví dụ hiện tại, ba tập sau đều chứa đúng bản ghi 2 và 9:

- Người thuộc Finance.
- Người thuộc Finance và S4.
- Người thuộc Finance có lương từ 80 nghìn.

Vì vậy, sinh viên có thể bỏ qua cả hai bước lọc mà vẫn tình cờ trả lời đúng.

Nên giữ nguyên đề bài và lời giải gốc, sau đó thêm một biến thể nhỏ với Finance gồm các bản ghi 2, 5, 9, 10.

Lương tương ứng là 90, 60, 80, 72 nghìn.

Hình đề xuất gồm ba hàng tập hợp nối tiếp nhau:

\[
\underbrace{\{2,5,9,10\}}_{\text{Finance}}
\xrightarrow{\text{AND S4}}
\underbrace{\{2,9,10\}}_{\text{Ứng viên}}
\xrightarrow{\text{Kiểm tra lương}}
\underbrace{\{2,9\}}_{\text{Kết quả}}.
\]

Trên bảng bitmap hiện có, chỉ cần tô nổi bật bốn cột liên quan:

- Bản ghi 5 bị gạch ở bước AND vì lương 60 nghìn.
- Bản ghi 10 vượt qua bước AND nhưng bị gạch khi đọc lương vì chỉ có 72 nghìn.
- Bản ghi 2 và 9 được giữ lại đến cuối.
- Riêng bản ghi 9 được khoanh để nhấn mạnh lương đúng 80 nghìn vẫn đạt yêu cầu.

Kết thúc bằng câu:

> Bitmap giúp thu hẹp tập bản ghi cần đọc. Lương thực tế quyết định ứng viên nào đạt ngưỡng truy vấn.

Lúc này sinh viên có thể giải thích cả tính đúng lẫn ích lợi của từng bước.

### 5. Danh sách đảo — Dẫn từ nhu cầu đến thuật toán và chứng minh

Đây là cụm tiến bộ nhiều nhất ở bản hiện tại. Lần chỉnh sửa tiếp theo nên tập trung vào phân bố thông tin giữa ba trang.

#### `lec12-s07-08` — Cho sinh viên phát hiện thao tác cần tối ưu

Hiện tại, trang đề bài đưa ra ba danh sách dưới dạng công thức rồi nhắc ngay chi phí của đống. Sinh viên có thể đoán được công cụ cần dùng trước khi hiểu nhu cầu sử dụng nó.

Nên biểu diễn ba danh sách bằng những ô riêng:

- `data` → `[1] [2]`
- `clean` → `[1] [3]`
- `base` → `[2] [3]`

Đặt mũi tên vào ba ô đầu, tương ứng 1, 1, 2.

Đưa ra ba câu hỏi theo thứ tự:

1. Mã nhỏ nhất đang nhìn thấy là gì?
2. Có bao nhiêu danh sách bắt đầu bằng mã ấy?
3. Nếu có hàng nghìn danh sách, sau mỗi lần một đầu danh sách thay đổi, làm sao tìm nhanh mã nhỏ nhất tiếp theo?

Sau đó mới giới thiệu đống nhỏ nhất:

> Ta cần giữ một phần tử đầu của mỗi danh sách còn dữ liệu và luôn tìm nhanh được phần tử nhỏ nhất trong số đó.

Đặt ba chú thích cạnh hình:

- \(q=3\) vì có ba hàng.
- \(k=2\) vì cần ít nhất hai hàng cùng chứa một mã.
- \(T=6\) vì có tổng cộng sáu ô.

Như vậy, sinh viên có thể chỉ trực tiếp vào hình để giải thích từng đại lượng.

#### `lec12-s07-09` — Chuyển phần minh họa lượt đầu sang trang thuật toán

Đây là trang còn nhiều diện tích trống nhất của cụm. Trong khi đó, `lec12-s07-09b` đang phải chứa cùng lúc thuật toán chạy tay, bất biến và chi phí.

Nên chuyển phần minh họa lượt 1 vừa được bổ sung từ `lec12-s07-09b` sang bên phải `lec12-s07-09` và phóng lớn.

Nửa trái giữ thuật toán, nửa phải hiện lần lượt:

**Khởi tạo**

Đống chứa `(1, data)`, `(1, clean)`, `(2, base)`. Bộ đếm bằng 0.

**Lấy lần thứ nhất**

- Lấy `(1, data)`.
- Bộ đếm thành 1.
- Đưa `(2, data)` vào.
- Mã nhỏ nhất vẫn là 1.

**Lấy lần thứ hai**

- Lấy `(1, clean)`.
- Bộ đếm thành 2.
- Đưa `(3, clean)` vào.
- Mã nhỏ nhất tiếp theo là 2.

**Kết thúc lượt**

Đã hết mã 1 ở đỉnh. Bộ đếm đạt ngưỡng nên xuất tài liệu 1.

Điểm cần cải thiện thêm so với hình mới hiện tại là cho bộ đếm thay đổi rõ ràng từ **0 → 1 → 2**. Đây là biến quyết định đầu ra của thuật toán.

Các ô biểu diễn đống nên có chú thích “các phần tử hiện có trong đống, ô đầu là đỉnh”, tránh khiến sinh viên hiểu rằng toàn bộ đống luôn được sắp tăng.

#### `lec12-s07-09b` — Dành không gian cho tính đúng và chi phí

Sau khi chuyển ví dụ chi tiết sang trang trước, trang này có thể trình bày hai nội dung theo thứ tự rõ ràng hơn.

**Phần thứ nhất — Vì sao đã đếm đủ?**

Vẽ lại ba danh sách sau lượt xử lý mã 1. Làm mờ hai ô đã lấy.

- `data` đang ở 2.
- `clean` đang ở 3.
- `base` đang ở 2.

Đặt câu hỏi:

> Danh sách `clean` đang bắt đầu bằng 3 có thể còn mã 2 ở phía sau không?

Từ đây dẫn đến lập luận:

1. Mỗi danh sách tăng nghiêm ngặt nên một mã chỉ có thể xuất hiện một lần trong mỗi danh sách.
2. Danh sách có đầu lớn hơn mã đang xét không thể còn mã ấy ở phía sau.
3. Vì vậy, lấy hết những đầu bằng mã đang xét sẽ đếm đúng số danh sách chứa mã đó.

Nên sửa phát biểu bất biến hiện tại thành:

> Đống giữ phần tử đầu chưa xử lý của mỗi danh sách còn phần tử. Ở đầu mỗi lượt, mã nhỏ nhất \(u\) phải nằm ở đầu mọi danh sách còn chứa \(u\).

Hai cụm “ở đầu mỗi lượt” và “còn chứa” làm cho phát biểu chính xác hơn khi một danh sách đã được xử lý một phần.

**Phần thứ hai — Chi phí đến từ đâu?**

Giữ bảng chạy tay ba lượt ở dạng thu gọn và ghi trực tiếp:

- Lượt 1 lấy hai, đẩy hai.
- Lượt 2 lấy hai, đẩy một.
- Lượt 3 lấy hai, không đẩy.

Sau đó hiện:

\[
\underbrace{2+2+2}_{6\text{ lần lấy}}
\qquad
\underbrace{2+1+0}_{3\text{ lần đẩy bổ sung}}.
\]

Tiếp theo mới tổng quát hóa:

- Mỗi danh sách có tối đa một đại diện trong đống, nên đống có tối đa \(q\) phần tử.
- Mỗi phần tử đầu vào được lấy ra đúng một lần, tổng cộng \(T\) lần.
- Số lần đẩy bổ sung không vượt quá \(T\).
- Mỗi lần lấy hoặc đẩy có chi phí \(O(\log q)\) khi \(q\geq2\).

\[
\underbrace{O(q)}_{\text{Khởi tạo}}
+
\underbrace{O(T\log q)}_{\text{Xử lý các phần tử}}.
\]

Có thể bổ sung bộ nhớ phụ \(O(q)\), tương ứng với số đại diện phải lưu trong đống.

**Bài kiểm tra cuối trang.** Thêm mã tài liệu 4 vào cuối danh sách `base`, giữ nguyên ngưỡng hai từ khóa. Sinh viên cần giải thích vì sao mã 4 được lấy ra nhưng không được xuất.

Đây là trường hợp còn thiếu để người học hiểu đầy đủ vai trò của phép kiểm tra ngưỡng.

---

## V. Cải thiện mạch dẫn dắt giữa bốn bài

### 1. Thêm ba câu chuyển bài

Bốn bài hiện vẫn tương đối độc lập. Có thể kết nối chúng bằng những câu hỏi ngắn dựa trên chính dữ liệu đã cho.

**`lec12-s07-03` → `lec12-s07-04` — Từ cây sang băm**

> Với cùng mười khóa, nếu muốn tìm riêng khóa 19, ta có thể tính trực tiếp địa chỉ thùng chứa nó bằng cách nào?

Khóa 19 đặc biệt phù hợp vì vừa xuất hiện ở gốc cây, vừa có mã băm trùng với 3 và 11.

**`lec12-s07-05b` → `lec12-s07-06` — Từ băm sang bitmap**

> Nếu cần tìm cả một nhóm người thỏa nhiều điều kiện, ta có thể biểu diễn các tập bản ghi thế nào để kết hợp chúng nhanh?

**`lec12-s07-07` → `lec12-s07-08` — Từ bitmap sang danh sách đảo**

> Nếu có nhiều điều kiện và mỗi tài liệu chỉ cần thỏa một số trong đó, làm sao đếm số điều kiện mà từng tài liệu thỏa mãn?

Ba câu hỏi tạo ra một tiến trình có thể kể lại được, từ tìm vị trí chứa khóa đến lọc tập bản ghi rồi đếm số điều kiện thỏa mãn.

### 2. Thống nhất cách tổ chức mỗi bài chạy tay

Áp dụng cho `lec12-s07-01`–`lec12-s07-09b`.

Nên để sinh viên nhận ra năm bước trong mỗi bài:

1. **Dự đoán** quyết định tiếp theo.
2. **Quan sát** trạng thái trước thao tác.
3. **Thực hiện** và làm nổi bật phần thay đổi.
4. **Giải thích** quy tắc hoặc bất biến bảo đảm tính đúng.
5. **Kiểm tra** bằng một thay đổi nhỏ của dữ liệu.

Bốn câu hỏi dừng lớp nên ưu tiên là:

- `lec12-s07-02` — Vì sao 29 được chép còn 19 được chuyển?
- `lec12-s07-05b` — Vì sao lần này tách thùng mà không cần nhân đôi bảng tra?
- `lec12-s07-07` — Bản ghi nào có thể vượt qua phép AND mà vẫn không đạt yêu cầu?
- `lec12-s07-09b` — Làm sao biết đã đếm hết số danh sách chứa mã đang xét?

### 3. Thêm trang tổng kết sau `lec12-s07-09b`

**Mã đề xuất `lec12-s07-10` — Bốn cách thu hẹp phạm vi tìm kiếm**

Vẽ bốn hình nhỏ trên cùng một trang:

- **B+-Tree** — Một đường đi từ gốc đến lá chứa 8. Chú thích “Dùng mốc phân cách để bỏ qua các nhánh khác”.
- **Băm mở rộng** — Mã `011` dẫn đến D chứa 3, 11, 19. Chú thích “Dùng tiền tố mã băm để chọn thùng, sau đó kiểm tra khóa”.
- **Bitmap** — Bốn ứng viên thu hẹp còn ba rồi hai. Chú thích “Kết hợp điều kiện và kiểm tra giá trị thực”.
- **Danh sách đảo** — Ba đầu danh sách 1, 1, 2. Chú thích “Gom mã trùng để đếm số từ khóa thỏa mãn”.

Câu kết:

> Trong mỗi bài, ta đã tránh phải đọc những dữ liệu nào? Những dữ liệu nào vẫn bắt buộc phải kiểm tra?

Ở bài cuối, cần nhấn mạnh rằng thuật toán vẫn duyệt toàn bộ các phần tử của những danh sách được chọn. Lợi ích là có thể trả lời truy vấn từ chỉ mục mà không phải đọc nội dung của mọi tài liệu trong kho.

Đây cũng là cách kết nối trở lại chủ đề dữ liệu ngoài bộ nhớ của toàn bài giảng.

---

## VI. Thứ tự ưu tiên chỉnh sửa

Nếu chỉ có thời gian cho một vòng biên tập nữa, tôi đề xuất thứ tự sau.

1. **`lec12-s07-05`, `lec12-s07-09b` — Sửa điều kiện áp dụng của công thức.** Bổ sung giới hạn ba bit, trường hợp danh sách rỗng và trường hợp chỉ có một danh sách.
2. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b` — Minh họa hai loại độ sâu và nguyên nhân nhân đôi bảng tra.** Đây là khoảng trống lớn nhất trong khả năng sinh viên tự quyết định bước tiếp theo.
3. **`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b` — Phân bố lại nội dung vừa bổ sung.** Dẫn dắt nhu cầu dùng đống, chuyển lượt chạy chi tiết sang trang thuật toán và dành trang cuối cho chứng minh cùng chi phí.
4. **`lec12-s07-06`, `lec12-s07-07` — Thêm biến thể bitmap có bản ghi bị loại.** Thay đổi nhỏ, hiệu quả trực quan cao.
5. **`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03` — Làm rõ quy ước chia con và phóng lớn trạng thái trung gian.** Giữ công thức mới, gắn trực tiếp nó với vị trí cần tách.
6. **`lec12-s07-00` và sau `lec12-s07-09b` — Hoàn thiện câu hỏi xuyên suốt, chuyển bài và tổng kết.**

**Điều đáng giữ nhất của bản này là bộ dữ liệu nhỏ và những ví dụ đủ đơn giản để chạy tay.** Lần chỉnh sửa tiếp theo nên ưu tiên cho sinh viên nhìn thấy trạng thái ngay trước một quyết định, tự dự đoán rồi mới đối chiếu với quy tắc và công thức. Phần lớn nội dung cần thiết đã có sẵn để thực hiện việc đó.

---

## VII. Chấm điểm

So với lần trước, tôi tăng điểm ở năm tiêu chí nhờ việc bổ sung quy tắc tách cây, điều kiện tăng độ sâu, diễn biến lượt đầu của đống và phép đếm thao tác cụ thể. Hai tiêu chí về ý đồ và mạch dẫn dắt giữ nguyên vì phần mở đầu, chuyển bài và kết thúc chưa có thay đổi đáng kể.

Chưa có tiêu chí nào đạt 9. Đặc biệt, khả năng tự kể lại ý đồ, tự phát hiện thuật toán và giải thích đầy đủ điều kiện áp dụng của các công thức vẫn còn những khoảng trống đã nêu ở mục I.

*Phạm vi đánh giá: báo cáo dựa trên 12 ảnh hiện tại, `mach.md` và `nhan-xet-truoc.md`. Tôi không truy cập được đường dẫn bài giảng trực tuyến qua công cụ duyệt web. Tệp `mach.md` hiện không có dấu `⟨bấm k⟩`, nên tôi không thể xác nhận những cải tiến chỉ xuất hiện ở các lượt bấm trung gian. Việc đối chiếu các thay đổi dựa trên nội dung quan sát được ở trạng thái cuối và mô tả trong nhận xét trước.*

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
