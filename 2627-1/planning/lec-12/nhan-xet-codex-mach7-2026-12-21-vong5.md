# Nhận xét của Codex: mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `682edbc` cộng thay đổi chưa commit; 12 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach7-2026-12-21-vong4.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

Báo cáo dựa trên 12 ảnh được cung cấp, đối chiếu công thức với `mach.md` và các đề xuất với `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên tôi chỉ đánh giá những gì quan sát được trên mặt trang và không kết luận về các hiệu ứng trình chiếu trung gian.

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em thực hành bốn cách tổ chức và sử dụng chỉ mục để tìm dữ liệu. Hai bài đầu dùng cùng mười khóa để xây dựng cây và bảng băm, sau đó hai bài tiếp theo tìm những bản ghi hoặc tài liệu thỏa mãn nhiều điều kiện.

Vì sao cần các cách tổ chức này khi dữ liệu nằm ngoài bộ nhớ, mỗi cách giúp tránh đọc những dữ liệu nào và khi nào nên chọn cách nào — **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 2. Các phương pháp và thuật toán

#### 2.1. Dựng B+-Tree bậc 4

`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`

**Ý tưởng.** Em giữ các khóa theo thứ tự trong những lá có sức chứa giới hạn, dùng các mốc phân cách ở tầng trên để dẫn đường đến đúng lá.

**Em chạy thuật toán như sau.**

1. Em đưa 2, 3, 5 vào một lá của cây ban đầu.
2. Khi thêm 7, lá không còn đủ chỗ. Em chia thành hai lá `[2, 3]` và `[5, 7]`, chép 5 lên làm gốc.
3. Em thêm 11 rồi 17. Lá bên phải tách thành `[5, 7]` và `[11, 17]`. Cha nhận thêm mốc 11.
4. Em thêm 19 rồi 23. Lá cuối tách tiếp, cha nhận thêm mốc 19.
5. Em thêm 29 rồi 31. Lá cuối tách thành `[19, 23]` và `[29, 31]`. Em chép 29 lên cha.
6. Gốc lúc này có năm con, nhiều hơn số con cho phép. Em chia thành ba con bên trái, hai con bên phải, chuyển mốc 19 lên làm gốc mới.
7. Khi thêm 9, em đưa nó vào lá `[5, 7]`. Lá vẫn đủ chỗ.
8. Khi thêm 10, em tách lá vừa đầy thành `[5, 7]` và `[9, 10]`, chép 9 lên cha.
9. Cuối cùng, em đi sang trái ở gốc 19, chọn nhánh từ 5 đến trước 9 và đưa 8 vào lá `[5, 7]`.

**Vì sao làm như vậy tìm được khóa?** Các mốc phân chia khóa thành những khoảng liên tiếp. Khi biết khóa thuộc khoảng nào, em có thể chọn đúng nhánh và bỏ qua các nhánh còn lại. Việc tách giúp các nút trở lại giới hạn sức chứa.

Đây là phương pháp đầu tiên của phần bài tập.

**Những điều em chưa tự giải thích được**

- Khi nhận đề bài, em phải chia một nút trong có năm con theo quy ước nào — **không rút ra được từ trang chiếu** (`lec12-s07-01`).
- Vì sao khi tách lá phải chép khóa, còn khi tách nút trong phải chuyển khóa, mặc dù trên hình cả 19 và 29 đều còn ở lá — **không rút ra được từ trang chiếu** (`lec12-s07-02`) ở mức giải thích nguyên nhân.
- Việc chọn ba con trái và hai con phải có phải là quy ước riêng của bài hay là lựa chọn bắt buộc trong mọi B+-Tree — **không rút ra được từ trang chiếu** (`lec12-s07-02`).

#### 2.2. Băm mở rộng

`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Em biến mỗi khóa thành một dãy bit, dùng phần đầu của dãy bit để chọn thùng và chia thùng khi cần thêm chỗ.

**Em chạy thuật toán như sau.**

1. Em chia từng khóa cho tám, lấy phần dư rồi viết thành ba bit.
2. Ban đầu mọi khóa vào chung một thùng. Khi thêm 7, em chia theo bit đầu tiên, được A chứa 2, 3 và B chứa 5, 7.
3. Em thêm 11 vào A. Khi thêm 17, A đã đầy. Em dùng thêm một bit để chia A thành A và C.
4. Khi thêm 19, C cũng đầy. Em dùng thêm một bit nữa để chia C thành C và D.
5. Bảng tra lúc này có tám mục. Một số mục cùng dẫn tới một thùng.
6. Em đưa 23 vào B. Khi thêm 29, B đã đầy nhưng có sẵn bốn mục cùng trỏ tới nó. Em chia bốn mục thành hai nhóm, giữ nguyên kích thước bảng tra.
7. Hai mục bắt đầu bằng `10` dẫn tới B chứa 5, 29. Hai mục bắt đầu bằng `11` dẫn tới E chứa 7, 23.
8. Em thêm 31 vào E. Nếu phải thêm khóa vào một thùng đã đầy và đã dùng hết ba bit thì em nối thùng tràn theo quy ước đề bài.

**Vì sao làm như vậy tìm được khóa?** Các khóa được phân nhóm theo phần đầu mã băm. Khi tìm lại một khóa, em tính mã băm và đi theo mục bảng tra tương ứng để đến thùng có thể chứa khóa ấy.

**Khác bài trước ở đâu?** Cây phân chia theo thứ tự lớn bé của khóa. Băm phân chia theo các bit của mã băm. Chẳng hạn, 3, 11 và 19 nằm chung trong D mặc dù chúng có giá trị khá xa nhau.

**Những điều em chưa tự giải thích được**

- Hai loại độ sâu có ý nghĩa gì ngay khi nhận đề — **không rút ra được từ trang chiếu** (`lec12-s07-04`). Em phải xem hình cuối lời giải để suy ra.
- Em biết khi hai độ sâu bằng nhau thì chỉ có một mục trỏ đến thùng. Bảng tra biến đổi cụ thể thế nào để tạo thêm địa chỉ và tại sao phải nhân đôi cả bảng — **không rút ra được từ trang chiếu** (`lec12-s07-05`) một cách trực quan.
- Khi nối thùng tràn, bảng tra, thùng cũ và thùng mới nối với nhau thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-04`, `lec12-s07-05b`).

#### 2.3. Bitmap Index theo khoảng lương

`lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em dùng từng hàng bit để đánh dấu những bản ghi thỏa một điều kiện, kết hợp các hàng để tìm ứng viên rồi kiểm tra điều kiện còn thiếu.

**Em chạy thuật toán như sau.**

1. Em đánh số 12 bản ghi và xác định mỗi người thuộc khoảng lương nào.
2. Với mỗi bản ghi, em đánh dấu một ở hàng khoảng lương tương ứng và đánh dấu không ở ba hàng còn lại.
3. Em thấy không có người nào nhận lương từ 50 đến dưới 60 nghìn nên hàng S2 toàn số không.
4. Em lập hàng Finance, đánh dấu bản ghi 2 và 9.
5. Em giữ những cột được đánh dấu đồng thời ở hàng Finance và hàng S4.
6. Em thu được hai ứng viên là bản ghi 2 và 9.
7. Em đọc lương thực tế của hai người, lần lượt là 90 nghìn và 80 nghìn. Cả hai đều đạt yêu cầu.

**Vì sao cách này đúng?** Mọi người có lương từ 80 nghìn đều thuộc khoảng từ 70 nghìn trở lên. Vì vậy, bước lọc không bỏ sót người cần tìm. Trong khoảng này vẫn có người chưa đạt 80 nghìn nên em cần kiểm tra lương thực tế.

**Khác bài trước ở đâu?** Băm giúp em tìm thùng có thể chứa một khóa. Bitmap giúp em kết hợp nhiều điều kiện trên cùng một tập bản ghi.

**Điều em chưa quan sát được.** Với dữ liệu Finance của đề bài, cả hai ứng viên đều được giữ đến cuối. Một trường hợp vượt qua phép AND nhưng bị loại sau khi kiểm tra lương — **không rút ra được từ trang chiếu** (`lec12-s07-07`) trong chính truy vấn đã cho.

Em nhận ra bản ghi 7 và 10 có lương thuộc S4 nhưng dưới 80 nghìn. Tuy nhiên, cả hai đều không thuộc Finance.

#### 2.4. Tìm tài liệu chứa ít nhất k trong q từ khóa

`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Em trộn các danh sách mã tài liệu đã sắp tăng, gom những mã giống nhau rồi đếm số danh sách chứa mỗi mã.

**Em chạy thuật toán như sau.**

1. Em lấy mã đầu mỗi danh sách đưa vào đống nhỏ nhất, đồng thời ghi nhớ mã đó đến từ danh sách nào.
2. Em xem mã nhỏ nhất trong đống và bắt đầu đếm từ không.
3. Em lấy một phần tử mang mã đó ra, tăng số đếm và đưa phần tử tiếp theo của chính danh sách vừa lấy vào đống nếu còn.
4. Em tiếp tục cho đến khi mã nhỏ nhất thay đổi hoặc đống rỗng.
5. Nếu số đếm đạt ngưỡng yêu cầu, em xuất mã tài liệu đang xét một lần.
6. Em lặp lại cho đến khi đống rỗng.

Trong ví dụ trên trang, em thực hiện được ba lượt.

- **Lượt 1.** Em lấy mã 1 của `data`, đưa mã 2 của `data` vào. Mã nhỏ nhất vẫn là 1. Em lấy tiếp mã 1 của `clean`, đưa mã 3 của `clean` vào. Đã gặp mã 1 hai lần nên em xuất 1.
- **Lượt 2.** Mã 2 xuất hiện trong `data` và `base`. Em lấy cả hai, bổ sung mã 3 của `base` và xuất 2. Danh sách `data` đã hết.
- **Lượt 3.** Mã 3 xuất hiện trong `clean` và `base`. Em lấy cả hai và xuất 3. Đống rỗng.

**Vì sao cách này đúng?** Các danh sách tăng nghiêm ngặt nên mỗi danh sách chỉ đóng góp một lần cho mỗi mã. Khi đang xét mã nhỏ nhất, mọi danh sách còn chứa mã ấy đều phải có nó ở đầu phần chưa xử lý. Lấy hết các đầu giống nhau sẽ đếm đúng số từ khóa mà tài liệu chứa.

**Khác bài trước ở đâu?** Bài bitmap đòi hỏi đồng thời thỏa hai điều kiện. Bài này cho phép tài liệu chỉ cần thỏa một số trong nhiều điều kiện, nên em phải đếm số từ khóa xuất hiện trong từng tài liệu.

**Những điều em chưa tự giải thích được**

- Từ yêu cầu tìm tài liệu, làm sao nghĩ ra việc cần duy trì mã đầu nhỏ nhất và lựa chọn đống — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09`).
- Một tài liệu được lấy ra nhưng bị loại vì không đủ từ khóa sẽ xuất hiện như thế nào trong ví dụ — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Cả ba tài liệu đều đạt ngưỡng.
- Nếu một danh sách ban đầu rỗng thì khởi tạo đống và đếm số lần đẩy như thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-09`, `lec12-s07-09b`).

### 3. Em hiểu các công thức trên trang như thế nào?

#### 3.1. B+-Tree

`lec12-s07-01`–`lec12-s07-03`

- **\(n=4\).** Đây là số con trỏ tối đa của một nút theo đề bài. Khi nút trong có năm con, em biết nó đã tràn. Lá có giới hạn riêng là ba khóa.
- **\(P_1,\ldots,P_5\).** Đây là năm con trỏ của gốc tạm. Ba con trỏ đầu thuộc nhóm trái, hai con trỏ cuối thuộc nhóm phải.
- **\(t=\lceil(n+1)/2\rceil=3\).** Em cộng một vào sức chứa tối đa vì vừa có thêm một con, chia đôi rồi làm tròn lên. Đối chiếu với hình, em hiểu ba là số con được giữ ở nhóm trái.
- **\(K_t=K_3=19\).** Em đếm các khóa phân cách từ trái sang phải. Khóa thứ ba là 19, nằm giữa hai nhóm con vừa chia. Em chuyển khóa đó lên gốc mới.
- **\(8<9\), \([5,9)\), \([9,11)\).** Khoảng thứ nhất nhận khóa từ 5 đến trước 9. Khoảng thứ hai nhận khóa từ 9 đến trước 11. Em dùng kết quả so sánh để đưa 8 vào nhánh thứ nhất.

Em suy ra được ý nghĩa của \(t\) và \(K_t\) trong ví dụ nhờ hình. Lý do quy ước làm tròn lên khi số con lẻ — **không rút ra được từ trang chiếu** (`lec12-s07-02`).

#### 3.2. Băm mở rộng

`lec12-s07-04`–`lec12-s07-05b`

- **\(h(x)=x\bmod8\).** \(x\) là khóa. Em lấy phần dư khi chia khóa cho tám, viết thành ba bit rồi dùng các bit đầu để tra thùng.
- **\(g=0\).** Ban đầu em chưa dùng bit nào để phân biệt các thùng.
- **\(g\).** Số bit đầu mà bảng tra sử dụng để chọn một mục.
- **\(g_j\).** Từ các nhóm bit được khoanh trên hình, em hiểu đây là số bit đầu đã cố định để xác định thùng \(j\).
- **\(g-g_j\).** Số bit còn tự do trong những mục bảng tra cùng dẫn đến thùng \(j\).
- **\(2^{g-g_j}\).** Mỗi bit tự do có hai cách điền. Em dùng kết quả để biết có bao nhiêu mục bảng tra cùng trỏ đến thùng đó.
- **\(g_j=g<3\Rightarrow 2^{g-g_j}=1\Rightarrow g\leftarrow g+1\).** Khi cần tách một thùng đã dùng hết số bit mà bảng tra đang đọc, chỉ có một mục trỏ đến thùng ấy. Nếu mã băm vẫn còn bit để dùng thì em tăng số bit tra bảng thêm một.
- **\(g_A=g=0,\ g_A=g=1,\ g_C=g=2\).** Đây là trạng thái trước ba lần tách khi chèn 7, 17, 19. Em dùng chúng để kiểm tra điều kiện tăng độ sâu chung.
- **\(g_B=1<g=3\).** Bảng tra đọc ba bit, trong khi B mới được xác định bởi một bit. Em có thể chia các mục đang trỏ tới B mà giữ nguyên độ sâu chung.
- **\(2^{3-1}=4\rightarrow 2^{3-2}=2\).** Trước khi tách B, hai bit tự do tạo thành bốn mục. Sau khi tách, mỗi thùng cố định hai bit, còn một bit tự do nên nhận hai mục.
- **\(2+1+1+2+2=8=2^3\).** Em cộng số mục trỏ đến A, C, D, B, E. Tổng bằng tám, đúng số tổ hợp ba bit. Em dùng phép cộng để kiểm tra tổng số mục đã phân bổ.
- **\(g_j=3\).** Thùng đã sử dụng hết ba bit của mã băm. Nếu cần chèn thêm vào thùng đầy, em nối thùng tràn theo quy ước.

Em đã hiểu được con số một ở giữa công thức tăng độ sâu. Tuy nhiên, quá trình biến một mục thành hai địa chỉ có thể phân biệt hai thùng — **không rút ra được từ trang chiếu** (`lec12-s07-05`) bằng hình ảnh tại chính bước ấy.

#### 3.3. Bitmap

`lec12-s07-06`, `lec12-s07-07`

- **S1–S4.** Bốn hàng biểu diễn bốn khoảng lương với các mốc 50, 60 và 70 nghìn. Lương đúng 60 nghìn thuộc S3, lương đúng 70 nghìn thuộc S4.
- **Finance AND S4.** Em xét từng cột và ghi một khi cả hai hàng đều có giá trị một. Kết quả cho biết những người thuộc Finance và có lương từ 70 nghìn.
- **Ngưỡng 80 nghìn.** Em kiểm tra lương thực tế của các ứng viên. Người có lương đúng 80 nghìn vẫn được chọn.

Em giải thích được đầy đủ các phép toán trong bài này từ mặt trang.

#### 3.4. Danh sách đảo và đống nhỏ nhất

`lec12-s07-08`–`lec12-s07-09b`

- **\(L(x_i)\).** Danh sách mã tài liệu chứa từ khóa thứ \(i\). Các mã tăng nghiêm ngặt nên không lặp trong cùng một danh sách.
- **\(T=\sum_i|L(x_i)|\).** Em đếm số phần tử của từng danh sách rồi cộng lại. Ba danh sách có tổng cộng sáu phần tử, mặc dù chỉ có ba mã tài liệu khác nhau.
- **\(q=3,\ k=2,\ T=6\).** Có ba từ khóa, mỗi tài liệu cần chứa ít nhất hai từ khóa, tổng cộng có sáu phần tử đầu vào.
- **\(1\leq k\leq q\).** Ngưỡng yêu cầu có thể từ một từ khóa đến toàn bộ số từ khóa.
- **Đếm \(\geq k\).** Em so số danh sách chứa mã đang xét với ngưỡng để quyết định xuất tài liệu.
- **\(O(\log q)\).** Chi phí của một lần lấy hoặc chèn vào đống có \(q\) phần tử.
- **\(O(q)\).** Chi phí vun đống ban đầu từ các đầu danh sách.
- **\(|L(x_i)|\geq1\).** Mỗi danh sách có ít nhất một phần tử. Nhờ vậy, lúc khởi tạo đã có đúng một phần tử của mỗi danh sách trong đống.
- **\(6+3=T+(T-q)\).** Sáu là số lần lấy ra. Ba là số lần đẩy bổ sung sau khi đã đưa ba phần tử đầu vào đống lúc khởi tạo. Em đối chiếu được với hai lần đẩy ở lượt đầu, một lần ở lượt hai và không lần nào ở lượt ba.
- **\(O(q)+O(T\log q),\ q\geq2\).** Em cộng chi phí khởi tạo với chi phí xử lý các phần tử. Mỗi danh sách có tối đa một đại diện nên kích thước đống không vượt quá số danh sách.

Cách tính chi phí khi chỉ có một danh sách hoặc số lần đẩy chính xác khi có danh sách rỗng — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09b`).

---

## II. Đối chiếu với nhận xét lần trước

### 1. Nhận định chung

**Bản hiện tại có hai cải thiện đáng ghi nhận trong phần lập luận. Phần lớn đề xuất về hình minh họa, ví dụ và cách dẫn dắt vẫn chưa được thực hiện trên mặt trang.**

Hai thay đổi xác định được từ việc đối chiếu với nội dung mà `nhan-xet-truoc.md` mô tả là bước trung gian trong công thức băm và cách giải thích bất biến của đống.

Tôi đã chạy lại việc chèn khóa vào B+-Tree, phân thùng, dựng bitmap và trộn các danh sách đảo. Kết quả của cả bốn ví dụ đều khớp với dữ liệu và quy ước trong lời giải.

Vấn đề chính của mạch hiện nay là sinh viên có thể **đọc và kiểm tra đáp án** khá tốt, nhưng vẫn gặp khó khăn khi phải tự tìm ra thao tác tiếp theo nếu che phần đáp án đi.

### 2. Những đề xuất đã được tiếp thu trong vòng này

#### `lec12-s07-05` — Bổ sung bước đếm số mục bảng tra

**Mức độ thực hiện — Khá tốt về toán, một phần về trực quan.**

Ở lần nhận xét trước, công thức được ghi nhận là

\[
g_j=g<3\Rightarrow g\leftarrow g+1.
\]

Bản hiện tại đã bổ sung bước trung gian

\[
g_j=g<3
\Rightarrow
\boxed{2^{g-g_j}=1}
\Rightarrow
g\leftarrow g+1.
\]

Đây là một cải thiện có ý nghĩa. Sinh viên có thêm một đại lượng cụ thể để giải thích quyết định của thuật toán. Khi hai độ sâu bằng nhau, chỉ có một mục bảng tra trỏ đến thùng đang xét.

Công thức cũng kết nối tốt hơn với `lec12-s07-05b`, nơi sinh viên nhìn thấy bốn mục trỏ đến B và hai mục trỏ đến mỗi thùng sau khi tách.

Tuy nhiên, còn thiếu ba chi tiết trong đề xuất trước.

- Chưa ghi tên đại lượng \(2^{g-g_j}\) ngay cạnh công thức.
- Chưa minh họa trạng thái trung gian khi bảng tra được nhân đôi nhưng các thùng chưa tách.
- Chưa nêu rõ điều kiện đang cần chèn vào một thùng đầy.

Vì vậy, sinh viên đã có thêm một bước để **tính**, nhưng vẫn phải tự hình dung bước để **thay đổi cấu trúc**.

#### `lec12-s07-09b` — Bổ sung tính tăng của danh sách vào lập luận bất biến

**Mức độ thực hiện — Một phần, cần chỉnh lại phát biểu.**

Nhận xét trước ghi nhận cách giải thích cũ là đống giữ đầu chưa lấy của mỗi danh sách, từ đó suy ra mã nhỏ nhất ở đầu mọi danh sách chứa mã ấy.

Bản hiện tại viết:

> Bất biến: đống giữ đầu mỗi danh sách; danh sách tăng, nên đỉnh \(u\) ở đầu mọi danh sách chứa \(u\).

Việc nhắc đến tính tăng ngay trong lập luận là hợp lý. Sinh viên có thêm căn cứ để hiểu vì sao chỉ cần nhìn các đầu danh sách.

Tuy nhiên, cụm “đầu chưa lấy” đã được rút thành “đầu”. Điều này làm mất một phần ý nghĩa quan trọng khi thuật toán đã chạy qua một số lượt.

Ngoài ra, lập luận vẫn thiếu hai ý.

1. Danh sách có đầu lớn hơn mã đang xét không thể chứa mã ấy ở phía sau.
2. Tính **tăng nghiêm ngặt** bảo đảm mỗi danh sách chỉ đóng góp một lần vào bộ đếm.

Nên viết lại bất biến và giải thích ngắn ngay bên cạnh hình chạy tay, như đề xuất ở mục IV.

### 3. Những điểm tốt được duy trì từ vòng trước

Các chi tiết sau đã được ghi nhận trong `nhan-xet-truoc.md`. Tôi đánh giá đây là những ưu điểm được duy trì, không tính thành cải tiến mới của vòng này.

- **`lec12-s07-00`** — Phân nhóm bốn bài thành tìm một khóa và kết hợp điều kiện.
- **`lec12-s07-02`** — Phân biệt chép và chuyển khóa, hình gốc tạm năm con, phép chia ba trái hai phải và công thức chọn mốc 19.
- **`lec12-s07-03`** — Đường tìm 8 cùng hai khoảng kề mốc 9.
- **`lec12-s07-05`** — Cột “Trước tách” và giới hạn ba bit trong công thức tăng độ sâu.
- **`lec12-s07-05b`** — Hình trước và sau khi chèn 29, các tiền tố được khoanh, số bit tự do và số mục bảng tra.
- **`lec12-s07-07`** — Bảng bitmap căn thẳng cột với hàng lương thực tế.
- **`lec12-s07-09b`** — Hình chạy tay ba lượt, phép đếm số lần lấy và đẩy, điều kiện danh sách không rỗng và giới hạn \(q\geq2\) của công thức chi phí.

Trong số này, `lec12-s07-05b` vẫn là trang kết nối hình vẽ với công thức tốt nhất.

### 4. Những đề xuất chưa được thực hiện đầy đủ

- **`lec12-s07-00`** — Chưa có hai câu hỏi xuyên suốt, hình phân nhóm bốn bài và nhiệm vụ chung cho sinh viên.
- **`lec12-s07-01`** — Chưa có cây mẫu và quy ước chia nút trong ngay trên trang đề.
- **`lec12-s07-02`** — Chưa định nghĩa trực tiếp \(t\), chưa minh họa riêng lần tràn lá đầu tiên, chưa thể hiện đầy đủ cây sau từng lần tách.
- **`lec12-s07-03`** — Chưa có ba trạng thái liên tiếp khi chèn 9, 10, 8.
- **`lec12-s07-04`** — Chưa có hình định nghĩa độ sâu chung và độ sâu cục bộ.
- **`lec12-s07-05`** — Đã bổ sung bước tính số mục, chưa minh họa quá trình nhân đôi bảng tra.
- **`lec12-s07-05b`** — Chưa tổng kết ba trường hợp xử lý thùng đầy, chưa có ví dụ nối thùng tràn. Hai thời điểm chèn 29 và 31 vẫn xuất hiện trong cùng một hình.
- **`lec12-s07-06`** — Chưa có trục lương giúp phân biệt ngưỡng 70 và 80.
- **`lec12-s07-07`** — Chưa có biến thể thể hiện ứng viên bị loại.
- **`lec12-s07-08`** — Chưa dẫn dắt từ nhu cầu tìm mã nhỏ nhất đến lựa chọn dùng đống.
- **`lec12-s07-09`** — Chưa chuyển phần minh họa lượt đầu sang trang thuật toán.
- **`lec12-s07-09b`** — Chưa hoàn thiện bất biến, trường hợp một danh sách, danh sách rỗng và ví dụ tài liệu không đạt ngưỡng.
- **`lec12-s07-00`–`lec12-s07-09b`** — Chưa thấy các câu chuyển bài và phần tổng kết chung được đề xuất.

---

## III. Những điểm cần sửa trước hết

### 1. `lec12-s07-04`–`lec12-s07-05b` — Hoàn thiện quyết định khi nào nhân đôi bảng tra

Đây vẫn là khoảng trống lớn nhất về khả năng tự chạy thuật toán.

Công thức mới giúp sinh viên hiểu thêm rằng hai độ sâu bằng nhau tương ứng với một mục bảng tra. Tuy nhiên, phép suy luận từ một mục sang nhân đôi bảng tra cần đặt trong đúng điều kiện.

**Một phản ví dụ có ngay trong dữ liệu đề bài.**

Trước khi chèn 5, thùng A chứa `[2, 3]`. Khi đó

\[
g_A=g=0<3,\qquad 2^{g-g_A}=1.
\]

Nếu áp dụng riêng công thức trên `lec12-s07-05`, sinh viên có thể kết luận cần tăng độ sâu chung. Thực tế A vẫn còn một ô trống, nên chỉ cần chèn 5.

Đề mục “Sau mỗi lần tách” cung cấp một phần ngữ cảnh, nhưng công thức vẫn chưa đủ để sử dụng độc lập như một quy tắc quyết định.

Nên đặt bốn trường hợp theo đúng trình tự xử lý.

1. **Thùng còn chỗ.** Chèn trực tiếp.
2. **Thùng đầy và \(g_j<g\).** Tách thùng, phân lại các mục hiện có.
3. **Thùng đầy và \(g_j=g<3\).** Nhân đôi bảng tra rồi tách thùng.
4. **Thùng đầy và \(g_j=3\).** Nối thùng tràn theo quy ước của bài.

Nếu sau một lần tách, thùng đích vẫn chưa đủ chỗ, tiếp tục xét lại thùng đích.

Câu hỏi nên đặt trước công thức là:

> Khi chia một thùng thành hai, bảng tra hiện có đã đủ địa chỉ để phân biệt hai thùng mới chưa?

Câu hỏi này giải thích được cả trường hợp chèn 19 lẫn trường hợp chèn 29.

### 2. `lec12-s07-02` — Giải thích vì sao 19 được chuyển mà vẫn còn ở lá

Đây là chỗ sinh viên dễ thuộc quy tắc nhưng hiểu sai đối tượng của thao tác.

Trên hình hiện tại, 19 vừa xuất hiện ở gốc mới vừa nằm ở lá. Trong khi đó, 29 cũng vừa xuất hiện ở nút trong vừa nằm ở lá.

Nếu chỉ nhìn cây kết quả, sinh viên khó hiểu tại sao hai thao tác lại mang tên khác nhau.

Cần phân biệt ba đối tượng.

- **29 ở lá** là khóa dữ liệu. Khi tách lá, khóa này được giữ lại và một bản sao được đưa lên làm mốc.
- **19 ở nút trong cũ** là mốc phân cách. Khi chia nhóm con, mốc này rời nút trong cũ để phân cách hai nhánh ở gốc mới.
- **19 ở lá** vẫn tồn tại vì đây là khóa dữ liệu.

Nên bổ sung một câu ngay dưới hình.

> Chép hoặc chuyển là thao tác đối với khóa của nút đang tách. Các khóa dữ liệu luôn được giữ ở tầng lá.

Sau đó định nghĩa trực tiếp hai ký hiệu.

> \(t\) là số con được chia về bên trái. \(K_t\) là khóa phân cách giữa con thứ \(t\) và con thứ \(t+1\).

Việc chọn ba con trái và hai con phải cần được giới thiệu là quy ước chia lẻ của bài.

### 3. `lec12-s07-08`–`lec12-s07-09b` — Hoàn thiện lập luận tại sao chỉ cần nhìn đầu danh sách

Bản hiện tại đã bổ sung tính tăng của danh sách. Bước tiếp theo nên là cho sinh viên nhìn thấy chính điều tính tăng bảo đảm.

Xét trạng thái sau khi xử lý xong mã 1.

- `data` đang ở mã 2.
- `clean` đang ở mã 3.
- `base` đang ở mã 2.

Đặt câu hỏi:

> Danh sách `clean` đã đến mã 3. Liệu còn có mã 2 ở phía sau không?

Sinh viên có thể trả lời ngay từ hình và từ đó suy ra lập luận đúng đắn.

1. Mọi danh sách còn dữ liệu đều có một đại diện trong đống.
2. Danh sách có đầu lớn hơn mã nhỏ nhất không thể chứa mã ấy ở phía sau.
3. Danh sách tăng nghiêm ngặt nên mỗi danh sách chỉ đóng góp một lần cho mã đang xét.
4. Lấy hết những đầu bằng mã nhỏ nhất sẽ đếm đúng số từ khóa mà tài liệu chứa.

Nên sửa phát biểu bất biến trên `lec12-s07-09b` thành:

> Đống giữ đúng một phần tử đầu chưa xử lý của mỗi danh sách còn dữ liệu. Ở đầu mỗi lượt, mã nhỏ nhất \(u\) nằm ở đầu mọi danh sách còn chứa \(u\).

Cách viết này xác định rõ thời điểm bất biến được sử dụng và phạm vi các danh sách đang xét.

---

## IV. Đề xuất cải thiện trực quan theo từng cụm trang

### 1. `lec12-s07-00` — Cho sinh viên biết mình phải học được điều gì sau bốn bài

Trang mở đầu đã giúp sinh viên biết nội dung sắp học. Tuy nhiên, hai dòng ở giữa và cuối trang chủ yếu cùng làm nhiệm vụ liệt kê.

Nên tận dụng diện tích này để đặt hai câu hỏi lớn.

**Nhóm bên trái — Khi dữ liệu tăng, chỉ mục thay đổi thế nào?**

- Vẽ một lá `[2, 3, 5]` nhận thêm 7 rồi tách thành hai lá.
- Vẽ một thùng `[2, 3, 5]` nhận thêm 7 rồi chia theo bit đầu.
- Ghi chú “Cùng mười khóa, hai cách tổ chức”.

**Nhóm bên phải — Khi truy vấn có nhiều điều kiện, làm sao tìm đúng kết quả?**

- Vẽ hai hàng bitmap có một số cột cùng được đánh dấu.
- Vẽ ba danh sách với mã 1 xuất hiện ở hai hàng.
- Ghi chú “Lọc ứng viên và đếm điều kiện thỏa”.

Dòng cuối giao nhiệm vụ chung cho cả bốn bài.

> Sau mỗi bài, hãy chỉ ra dữ liệu nào ta có thể bỏ qua và dữ liệu nào vẫn cần kiểm tra để trả lời đúng.

Đây cũng là cách đưa chủ đề dữ liệu ngoài bộ nhớ trở lại phần bài tập.

### 2. B+-Tree — Cho thấy trạng thái ngay trước mỗi lần tách

#### `lec12-s07-01` — Bổ sung quy ước và một cây mẫu

Nửa phải của trang hiện có nhiều khoảng trắng. Có thể đặt một cây hai tầng nhỏ.

- Gốc chứa mốc 5.
- Lá trái `[2, 3, □]`.
- Lá phải `[5, 7, □]`.
- Nhánh trái ghi “nhỏ hơn 5”.
- Nhánh phải ghi “từ 5 trở lên”.

Đặt cạnh hình ba quy ước.

1. Nút trong tối đa bốn con và ba khóa phân cách.
2. Lá có bốn khóa thì chia đều, chép khóa nhỏ nhất của lá phải lên cha.
3. Nút trong có năm con thì chia ba trái, hai phải theo quy ước của bài.

Có thể để hình mẫu xuất hiện sau khi sinh viên đã thử chèn bốn khóa đầu tiên.

Sinh viên khi đó có đủ thông tin để tự giải, đặc biệt khi đến lần chèn 31.

#### `lec12-s07-02` — Tách phần giải thích chính thành hai trạng thái lớn

Trang này hiện chứa đồng thời bảng bốn dòng, câu nhắc quy tắc, công thức và sơ đồ cây.

Trong ảnh 1600 × 900, sơ đồ quan trọng nhất nằm sát cuối trang, số trong các ô lá và chú thích khá nhỏ. Công thức chiếm diện tích nổi bật hơn chính đối tượng mà nó giải thích.

Nên chia nội dung thành hai trạng thái trình chiếu lớn hoặc hai trang nếu cần giữ hình tĩnh.

**Trạng thái thứ nhất — Chèn 7 làm tràn lá**

Vẽ lần lượt:

1. Lá `[2, 3, 5]` và khóa 7 đang chờ.
2. Lá tạm `[2, 3, 5, 7]`, tô nổi ô thứ tư, ghi “4 khóa, tối đa 3”.
3. Hai lá `[2, 3]` và `[5, 7]`.
4. Mũi tên nét đứt từ số 5 ở lá phải lên gốc `[5]`.

Chú thích:

> Khóa 5 còn ở lá. Cha giữ một bản sao để chỉ nơi bắt đầu nhánh phải.

**Trạng thái thứ hai — Chèn 31 làm tràn cả cha**

Giữ hình hiện tại và bổ sung phần xuất phát.

1. Lá cuối `[19, 23, 29]` nhận 31.
2. Lá tách thành `[19, 23]` và `[29, 31]`.
3. Chép 29 lên cha, tạo nút tạm `[5 | 11 | 19 | 29]`.
4. Đếm năm con trỏ.
5. Khoanh ba con trái và hai con phải.
6. Chuyển mốc 19 lên gốc mới.

Nối trực tiếp kết quả \(t=3\) với ngoặc chứa \(P_1,P_2,P_3\). Đặt nhãn \(K_3=19\) ở ranh giới giữa \(P_3\) và \(P_4\).

**Cần khớp lời giải với yêu cầu của đề bài.**

`lec12-s07-01` yêu cầu ghi cây sau mỗi lần tách nút. Bảng trên `lec12-s07-02` chỉ ghi các lá vừa tách và gốc sau khi chèn.

Sinh viên có thể tái dựng các trạng thái còn lại, nhưng chưa có hình để đối chiếu toàn bộ bài làm của mình.

Nên bổ sung ba cây thu nhỏ hoặc ba dãy lá đầy đủ dưới gốc tương ứng.

- Sau 7 — Gốc `[5]`, hai lá `[2, 3]`, `[5, 7]`.
- Sau 17 — Gốc `[5 | 11]`, ba lá `[2, 3]`, `[5, 7]`, `[11, 17]`.
- Sau 23 — Gốc `[5 | 11 | 19]`, bốn lá `[2, 3]`, `[5, 7]`, `[11, 17]`, `[19, 23]`.

#### `lec12-s07-03` — Phóng lớn nhánh thay đổi

Đường tìm 8 và hai khoảng kề mốc 9 là chi tiết tốt, cần giữ lại.

Tuy nhiên, hình hiện tại chỉ thể hiện cây cuối cùng. Đặc biệt, câu “10: lá [5, 7, 9] tách” khiến sinh viên phải tự bổ sung trạng thái lá có bốn khóa.

Nên cho nhánh trái thay đổi qua ba bước.

- **Chèn 9.** `[5, 7, □]` thành `[5, 7, 9]`.
- **Chèn 10.** `[5, 7, 9, 10]` tách thành `[5, 7]` và `[9, 10]`. Mốc 9 xuất hiện ở cha.
- **Chèn 8.** Tô khoảng \([5,9)\), cho 8 đi xuống rồi hiện `[5, 7, 8]`.

Làm nhạt phần cây không thay đổi để sinh viên tập trung vào nhánh đang xét.

Kết thúc bằng câu kiểm tra dấu bằng tại mốc phân cách.

> Nếu tìm khóa 9, em đi cùng nhánh với 8 hay với 10?

Câu hỏi này kiểm tra trực tiếp việc sinh viên đã hiểu quy tắc chọn nhánh hay chưa.

### 3. Băm mở rộng — Minh họa bằng số địa chỉ trước khi dùng công thức

#### `lec12-s07-04` — Định nghĩa hai độ sâu bằng hình

Đây là trang nên bổ sung hình đầu tiên trong cụm bài băm.

Có thể vẽ đúng trạng thái sau khi chèn 17, gồm bốn mục bảng tra.

- `00` trỏ đến A `[17]`.
- `01` trỏ đến C `[2, 3, 11]`.
- `10`, `11` cùng trỏ đến B `[5, 7]`.

Khoanh cả hai bit của mỗi mục bảng tra, ghi “Bảng tra đọc 2 bit, \(g=2\)”.

Tô bit `1` chung của hai mục cuối, ghi “Thùng B được xác định bởi 1 bit, \(g_B=1\)”.

Đặt hai định nghĩa ngay cạnh hình.

- \(g\) là số bit đầu dùng để tra bảng.
- \(g_j\) là số bit đầu đã cố định để xác định thùng \(j\).

Bổ sung một phép tính mẫu.

\[
19\bmod8=3=(011)_2.
\]

Lần lượt khoanh `0`, `01`, `011` để sinh viên thấy cùng một mã băm được sử dụng thế nào khi độ sâu chung tăng.

#### `lec12-s07-05` — Minh họa trọn vẹn lần chèn 17

**Đây là hình nên ưu tiên bổ sung nhất trong toàn mạch.**

Công thức mới đã cung cấp số mục bảng tra. Cần cho sinh viên nhìn thấy số mục ấy thay đổi trong quá trình nhân đôi.

Bảng hiện tại có dữ liệu đúng, nhưng một dòng như `A (00) [17] 2` yêu cầu người đọc đồng thời giải mã tên thùng, địa chỉ, nội dung và độ sâu.

Nên cho xem ba khung trước khi hiện bảng tổng hợp.

**Khung trái — Trước khi chèn 17**

- Mục `0` trỏ đến A `[2, 3, 11]`.
- Mục `1` trỏ đến B `[5, 7, □]`.
- Khóa 17 mang mã `001` đang đi vào A.
- Tô viền A và ghi “Đầy”.

Đặt câu hỏi dự đoán:

> A chỉ có một mục bảng tra trỏ tới. Nếu chia A thành hai thùng, em lấy đâu ra hai địa chỉ để phân biệt chúng?

**Khung giữa — Nhân đôi bảng tra**

Vẽ `0` tách thành `00`, `01` và `1` tách thành `10`, `11`.

Trong thời điểm này, cho hai mục đầu cùng trỏ A và hai mục cuối cùng trỏ B.

Ghi rõ phía trên hình:

> 4 mục bảng tra, vẫn chỉ có 2 thùng dữ liệu.

Đây là trạng thái trung gian quan trọng nhất. Sinh viên sẽ nhận ra sự khác nhau giữa tăng số mục bảng tra và tăng số thùng.

**Khung phải — Tách A và phân phối lại khóa**

- `00` trỏ đến A `[17]`.
- `01` trỏ đến C `[2, 3, 11]`.
- `10`, `11` cùng trỏ đến B `[5, 7]`.

Tô bit thứ hai của các mã `001`, `010`, `011`, `011`.

Ghi chú:

> Bảng tra đọc thêm một bit để phân biệt A và C. B giữ nguyên dữ liệu dù số mục trỏ đến B đã tăng.

Sau ba khung, mới tổng quát hóa bằng công thức.

\[
\boxed{\text{Số mục trỏ đến thùng }j=2^{g-g_j}}
\]

Ngay sau đó, yêu cầu sinh viên tự dự đoán điều gì xảy ra khi chèn 19.

#### `lec12-s07-05b` — Đặt hai quyết định cạnh nhau

Hình hiện tại đã thể hiện tốt số bit tự do, tiền tố chung và số đường nối đến mỗi thùng. Có thể tận dụng hình để trả lời một câu hỏi có giá trị hơn việc chỉ gọi đây là “Lời giải (2)”.

> Vì sao chèn 19 phải nhân đôi bảng tra, còn chèn 29 thì không?

Đặt cạnh nhau hai hình nhỏ có cùng cách bố trí.

- Trước chèn 19, C chỉ có mục `01` trỏ đến. Muốn chia C, cần tạo ra hai địa chỉ `010` và `011`.
- Trước chèn 29, B đã có bốn mục `100`, `101`, `110`, `111`. Chỉ cần phân lại bốn mục này thành hai nhóm.

Ghi trực tiếp bên cạnh từng nhóm:

\[
\underbrace{\mathtt{1**}}_{4\text{ mục}}
\longrightarrow
\underbrace{\mathtt{10*}}_{2\text{ mục vào B}}
\quad
\underbrace{\mathtt{11*}}_{2\text{ mục vào E}}.
\]

Chú thích dấu `*` là bit có thể nhận 0 hoặc 1.

Khi đó, hai phép tính trở thành lời giải thích cho hai quyết định cụ thể.

\[
\begin{aligned}
\text{Trước chèn 19:}\quad&2^{2-2}=1,\\
\text{Trước chèn 29:}\quad&2^{3-1}=4.
\end{aligned}
\]

**Phân biệt rõ hai thời điểm chèn 29 và 31.**

Khung bên phải hiện mang nhãn “sau 29” nhưng đã chứa số 31 trong ô nét đứt. Chú thích “chèn tiếp 31” giúp người đọc phân biệt, song vẫn dễ gây nhầm khi chiếu từ xa.

Nên để ô thứ ba của E trống cho đến bước chèn 31. Sau đó đổi nhãn hình thành “Cấu trúc cuối sau 31”.

**Bổ sung tình huống nối thùng tràn.**

Sau khi dựng xong cấu trúc cuối, yêu cầu chèn thêm 27.

- Mã băm của 27 là `011`.
- D đã chứa `[3, 11, 19]`.
- D đã sử dụng đủ ba bit.
- Vẽ thêm một thùng chứa 27 nối với D bằng mũi tên.
- Giữ nguyên tám mục của bảng tra.

Chỉ cần một khóa bổ sung là sinh viên được quan sát đủ ba trường hợp xử lý thùng đầy.

### 4. Bitmap — Làm cho cả hai bước lọc đều có tác dụng trong ví dụ

#### `lec12-s07-06` — Đặt hai ngưỡng 70 và 80 trên cùng một trục

Bài này có một ý quan trọng về sự khác biệt giữa điều kiện mà chỉ mục biểu diễn được và điều kiện truy vấn thực sự yêu cầu.

Nên bổ sung một trục lương nằm ngang, đơn vị nghìn.

- Đánh dấu 50, 60, 70, 80.
- Chia trục thành bốn vùng S1–S4.
- Vẽ đường đứng tại 80, ghi “Ngưỡng truy vấn”.
- Tô cam vùng từ 70 đến dưới 80, ghi “Thuộc S4 nhưng chưa đủ”.
- Đặt 72 và 75 trong vùng cam.
- Đặt 80 và 90 trong vùng đạt yêu cầu.

Câu hỏi trước khi xem lời giải:

> Chỉ biết một người thuộc S4, em đã chắc chắn người đó có lương từ 80 nghìn chưa?

Sinh viên có thể tự phát hiện lý do phải kiểm tra dữ liệu gốc ngay từ trang đề bài.

#### `lec12-s07-07` — Thêm biến thể phân biệt ứng viên với kết quả

**Đây là thay đổi ít tốn công nhất và có hiệu quả sư phạm rất cao.**

Trong ví dụ hiện tại, ba tập sau đều chứa đúng bản ghi 2 và 9.

- Người thuộc Finance.
- Người thuộc Finance và S4.
- Người thuộc Finance có lương từ 80 nghìn.

Sinh viên có thể bỏ qua cả phép AND lẫn bước kiểm tra lương mà vẫn tình cờ trả lời đúng. Vì vậy, ví dụ hiện tại chưa kiểm tra được mức độ hiểu thuật toán.

Nên giữ nguyên lời giải gốc rồi thêm biến thể đã đề xuất ở lần trước, với Finance gồm các bản ghi 2, 5, 9, 10.

Lương tương ứng là 90, 60, 80, 72 nghìn.

Hình đề xuất gồm ba hàng tập hợp nối tiếp nhau.

\[
\underbrace{\{2,5,9,10\}}_{\text{Finance}}
\xrightarrow{\text{AND S4}}
\underbrace{\{2,9,10\}}_{\text{Ứng viên}}
\xrightarrow{\text{Kiểm tra lương}}
\underbrace{\{2,9\}}_{\text{Kết quả}}.
\]

Trên bảng bitmap hiện có, chỉ cần tô nổi bật bốn cột liên quan.

- **Bản ghi 5** bị gạch ở bước AND vì lương 60 nghìn.
- **Bản ghi 10** vượt qua bước AND nhưng bị gạch khi đọc lương vì chỉ có 72 nghìn.
- **Bản ghi 2** được giữ vì lương 90 nghìn.
- **Bản ghi 9** được khoanh riêng để nhấn mạnh lương đúng 80 nghìn vẫn đạt yêu cầu.

Kết thúc bằng câu:

> Bitmap giúp thu hẹp tập bản ghi cần đọc. Lương thực tế quyết định ứng viên nào đạt ngưỡng truy vấn.

Lúc này sinh viên nhìn thấy cả lợi ích lẫn giới hạn của từng bước.

### 5. Danh sách đảo — Dẫn từ nhu cầu đến thuật toán rồi mới phân tích chi phí

#### `lec12-s07-08` — Cho sinh viên tự phát hiện thao tác cần tối ưu

Hiện tại, trang đề bài đưa ra ba danh sách dưới dạng công thức rồi nhắc ngay chi phí của đống. Sinh viên có thể đoán được công cụ cần sử dụng trước khi hiểu nhu cầu sử dụng nó.

Nên biểu diễn ba danh sách bằng các ô riêng.

- `data` → `[1] [2]`
- `clean` → `[1] [3]`
- `base` → `[2] [3]`

Đặt mũi tên vào ba ô đầu, tương ứng 1, 1, 2.

Đưa ra ba câu hỏi theo thứ tự.

1. Mã nhỏ nhất đang nhìn thấy là gì?
2. Có bao nhiêu danh sách bắt đầu bằng mã ấy?
3. Nếu có hàng nghìn danh sách, sau mỗi lần một đầu danh sách thay đổi, làm sao tìm nhanh mã nhỏ nhất tiếp theo?

Sau đó mới giới thiệu đống nhỏ nhất.

> Ta cần giữ một phần tử đầu của mỗi danh sách còn dữ liệu và luôn tìm nhanh được phần tử nhỏ nhất trong số đó.

Đặt ba chú thích cạnh hình.

- \(q=3\) vì có ba hàng.
- \(k=2\) vì cần ít nhất hai hàng cùng chứa một mã.
- \(T=6\) vì có tổng cộng sáu ô.

Mỗi đại lượng trong công thức lúc này đều có một đối tượng cụ thể trên hình để sinh viên chỉ vào.

#### `lec12-s07-09` — Chuyển phần minh họa lượt đầu sang trang thuật toán

Đây vẫn là đề xuất quan trọng chưa được thực hiện.

Trang `lec12-s07-09` có nhiều khoảng trắng, trong khi `lec12-s07-09b` phải chứa đồng thời bất biến, hình chạy tay và ba nhóm công thức.

Nên chuyển lượt đầu từ trang sau sang nửa phải của `lec12-s07-09` và phóng lớn.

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

Cần làm nổi bật sự thay đổi của bộ đếm

\[
\boxed{0\longrightarrow1\longrightarrow2}
\]

ngay cạnh các thao tác. Đây là biến quyết định đầu ra của thuật toán, trong khi hình hiện tại chủ yếu làm nổi bật các phần tử lấy ra và đẩy vào.

Một điểm cần chỉnh trên hình hiện tại của `lec12-s07-09b` là cách ghi `d = data`, `c = clean`, `b = base` phía trên ba cột. Vì cặp trong từng cột thay đổi qua các lượt, cách đặt này có thể khiến sinh viên hiểu nhầm mỗi cột luôn thuộc một danh sách cố định.

Nên chuyển phần giải nghĩa `d`, `c`, `b` thành chú giải riêng và ghi “Ô đầu là đỉnh đống”. Điều này cũng tránh tạo ấn tượng rằng toàn bộ các phần tử trong đống luôn được sắp tăng.

#### `lec12-s07-09b` — Dành không gian cho tính đúng và chi phí

Sau khi chuyển lượt chạy chi tiết sang trang trước, trang này có thể tập trung vào hai câu hỏi.

**Vì sao đã đếm đủ?**

Vẽ lại ba danh sách sau lượt xử lý mã 1, làm mờ hai ô đã lấy. Dùng trạng thái các đầu danh sách 2, 3, 2 để dẫn đến lập luận về tính tăng nghiêm ngặt ở mục III.

**Chi phí đến từ đâu?**

Giữ phần tổng hợp ba lượt và ghi trực tiếp số thao tác.

- Lượt 1 lấy hai, đẩy hai.
- Lượt 2 lấy hai, đẩy một.
- Lượt 3 lấy hai, không đẩy.

Sau đó hiện:

\[
\underbrace{2+2+2}_{6\text{ lần lấy}}
\qquad
\underbrace{2+1+0}_{3\text{ lần đẩy bổ sung}}.
\]

Tiếp theo mới tổng quát hóa.

- Mỗi danh sách có tối đa một đại diện trong đống, nên đống có tối đa \(q\) phần tử.
- Mỗi phần tử đầu vào được lấy ra đúng một lần, tổng cộng \(T\) lần.
- Nếu mọi danh sách đều không rỗng, có \(T-q\) lần đẩy bổ sung.
- Mỗi lần lấy hoặc đẩy mất \(O(\log q)\) thời gian khi \(q\geq2\).

\[
\underbrace{O(q)}_{\text{Khởi tạo}}
+
\underbrace{O(T\log q)}_{\text{Xử lý các phần tử}}.
\]

Nên ghi thêm bộ nhớ phụ \(O(q)\), tương ứng với số đại diện tối đa cần giữ trong đống.

#### `lec12-s07-08`–`lec12-s07-09b` — Hoàn thiện trường hợp biên

Đề bài hiện cho phép một từ khóa, trong khi công thức chi phí giới hạn ở \(q\geq2\).

Chỉ cần bổ sung một dòng.

> Nếu chỉ có một danh sách, duyệt và xuất các mã của danh sách đó, mất \(O(1+T)\) thời gian.

Với danh sách rỗng, nên sửa bước khởi tạo trên `lec12-s07-09` thành:

> Với mỗi danh sách không rỗng, lấy một cặp gồm mã đầu và tên danh sách. Vun các cặp này thành đống nhỏ nhất.

Nếu gọi \(r\) là số danh sách không rỗng, số thao tác chính xác là

\[
\underbrace{T}_{\text{Số lần lấy}}
+
\underbrace{(T-r)}_{\text{Số lần đẩy sau khởi tạo}}.
\]

Trong ví dụ hiện tại, \(r=q=3\), nên phép tính sáu lần lấy và ba lần đẩy vẫn được giữ nguyên.

**Một biến thể có thể kiểm tra đồng thời hai điểm còn thiếu.**

Giữ nguyên hai danh sách đầu, cho danh sách `base` rỗng.

\[
L(\mathrm{data})=[1,2],\qquad
L(\mathrm{clean})=[1,3],\qquad
L(\mathrm{base})=[].
\]

Vẫn yêu cầu tài liệu chứa ít nhất hai trong ba từ khóa.

- Tài liệu 1 xuất hiện hai lần, được xuất.
- Tài liệu 2 xuất hiện một lần, bị loại.
- Tài liệu 3 xuất hiện một lần, bị loại.

Khi đó \(T=4,\ q=3,\ r=2\). Thuật toán thực hiện bốn lần lấy và hai lần đẩy bổ sung.

Ví dụ này vừa làm rõ cách khởi tạo khi có danh sách rỗng, vừa cho sinh viên quan sát tác dụng thực sự của ngưỡng \(k\).

---

## V. Cải thiện mạch dẫn dắt giữa bốn bài

### 1. `lec12-s07-03` → `lec12-s07-04` — Khai thác việc hai bài dùng cùng mười khóa

Hai bài đầu có một lợi thế sư phạm rất tốt là sử dụng chính xác cùng dãy khóa. Hiện tại lợi thế này chưa được khai thác đầy đủ.

Có thể đặt một câu hỏi ngay khi chuyển bài.

> Sau bốn khóa đầu, cả cây và băm đều chia thành hai nhóm `[2, 3]` và `[5, 7]`. Khi chèn thêm 11, hai cách có còn đưa 11 vào cùng một nhóm không?

Đây là thời điểm đặc biệt phù hợp để sinh viên phát hiện sự khác nhau.

- Trong B+-Tree, 11 đi về phía chứa 5 và 7 vì lớn hơn mốc 5.
- Trong bảng băm, 11 có mã `011`, đi về phía chứa 2 và 3 vì bit đầu là 0.

Một hình gồm hai khung đặt cạnh nhau, cùng xuất phát từ `[2, 3]` và `[5, 7]`, rồi cho khóa 11 đi theo hai hướng khác nhau, sẽ giải thích rất nhanh bản chất của hai cách phân chia.

Sau khi hoàn thành bài băm ở `lec12-s07-05b`, dùng khóa 19 để so sánh thao tác tìm kiếm.

- Trên cây sau mười khóa, đi từ gốc 19 sang phải, qua nút 29 rồi tới lá `[19, 23]`.
- Trên bảng băm, tính mã `011`, đi đến D chứa `[3, 11, 19]`.

Khoanh số 19 trong cả hai hình.

Sinh viên cần thấy rằng gặp 19 ở gốc cây vẫn phải đi xuống lá để tìm dữ liệu. Tương tự, tìm được thùng D vẫn phải kiểm tra khóa cụ thể trong thùng.

### 2. `lec12-s07-05b` → `lec12-s07-06` — Chuyển từ tìm một khóa sang tìm một tập bản ghi

Có thể sử dụng câu hỏi:

> Nếu cần tìm cả một nhóm người thỏa nhiều điều kiện, ta có thể biểu diễn các tập bản ghi như thế nào để kết hợp chúng nhanh?

Vẽ hai hàng bit ngắn, tô những cột cùng có giá trị một, sau đó mới đưa ra bảng 12 bản ghi.

Sinh viên sẽ hiểu vì sao phương pháp biểu diễn dữ liệu thay đổi khi dạng truy vấn thay đổi.

### 3. `lec12-s07-07` → `lec12-s07-08` — Chuyển từ giao điều kiện sang đếm điều kiện

Đây là liên kết tự nhiên nhất giữa hai bài cuối nhưng hiện chưa được khai thác.

Có thể đặt câu hỏi:

> Nếu có ba điều kiện và mỗi tài liệu chỉ cần thỏa hai trong số đó, ta còn có thể lấy giao của cả ba tập hay không?

Với chính ví dụ `data`, `clean`, `base`, sinh viên có thể kiểm tra ngay.

\[
\{1,2\}\cap\{1,3\}\cap\{2,3\}=\varnothing.
\]

Trong khi đó, cả ba tài liệu đều chứa đúng hai từ khóa.

\[
\text{Kết quả cần tìm}=\{1,2,3\}.
\]

Như vậy, lấy giao cả ba danh sách sẽ bỏ sót toàn bộ kết quả cần tìm.

Chỉ cần đặt hai kết quả này cạnh nhau, sinh viên có động cơ rõ ràng để chuyển từ phép giao sang thuật toán gom mã và đếm số lần xuất hiện.

### 4. Sau `lec12-s07-09b` — Bổ sung phần tổng kết chung

**Mã trang đề xuất `lec12-s07-10` — Bốn cách thu hẹp phạm vi tìm kiếm**

Nên vẽ bốn hình nhỏ theo bố cục hai hàng, hai cột.

- **B+-Tree.** Một đường đi từ gốc đến lá chứa 19. Chú thích “Dùng mốc phân cách để bỏ qua các nhánh khác”.
- **Băm mở rộng.** Mã `011` dẫn đến D chứa 3, 11, 19. Chú thích “Dùng tiền tố mã băm để chọn thùng, sau đó kiểm tra khóa”.
- **Bitmap.** Bốn bản ghi Finance thu hẹp còn ba ứng viên rồi hai kết quả. Chú thích “Kết hợp điều kiện và kiểm tra giá trị thực”.
- **Danh sách đảo.** Ba đầu danh sách 1, 1, 2. Chú thích “Gom mã trùng để đếm số từ khóa thỏa mãn”.

Kết thúc bằng câu hỏi đã giao ở `lec12-s07-00`.

> Trong mỗi bài, ta đã tránh phải đọc những dữ liệu nào? Những dữ liệu nào vẫn cần kiểm tra?

Riêng bài cuối cần nhấn mạnh rằng thuật toán đã trình bày vẫn duyệt toàn bộ phần tử của các danh sách được chọn. Lợi ích là có thể xử lý truy vấn từ chỉ mục mà không cần đọc nội dung của mọi tài liệu trong kho.

---

## VI. Thứ tự ưu tiên cho vòng chỉnh sửa tiếp theo

Nếu thời gian biên tập có hạn, tôi đề xuất thực hiện theo thứ tự sau.

1. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b` — Hoàn thiện bài băm.** Ghi đủ điều kiện thùng đầy, minh họa ba trạng thái khi chèn 17, đối chiếu chèn 19 với chèn 29 và thêm trường hợp chèn 27.
2. **`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b` — Phân bố lại bài dùng đống.** Chuyển lượt đầu sang trang thuật toán, làm nổi bật bộ đếm, hoàn thiện bất biến và bổ sung trường hợp biên.
3. **`lec12-s07-06`, `lec12-s07-07` — Thêm biến thể bitmap có bản ghi bị loại.** Đây là thay đổi nhỏ có thể làm rõ ngay giá trị của cả hai bước lọc.
4. **`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03` — Làm rõ chép và chuyển khóa.** Bổ sung trạng thái trước khi tách, định nghĩa vị trí khóa phân cách và phóng lớn nhánh thay đổi.
5. **`lec12-s07-00` và các điểm chuyển bài — Hoàn thiện mục tiêu chung.** Dùng khóa 11 để so sánh cách phân chia của cây và băm, dùng phép giao ba tập để dẫn đến bài đếm từ khóa, bổ sung trang tổng kết.

**Nhận định cuối cùng.** Bản hiện tại có thể dùng tốt để sinh viên đối chiếu đáp án sau khi đã học lý thuyết. Hai bổ sung trong vòng này giúp lập luận dễ theo dõi hơn, đặc biệt là công thức đếm số mục bảng tra. Bước cải thiện quan trọng tiếp theo là tạo ra những thời điểm sinh viên nhìn thấy trạng thái hiện tại, tự dự đoán thao tác tiếp theo và giải thích quyết định trước khi xem kết quả.

## VII. Chấm điểm

Tôi giữ nguyên điểm so với lần nhận xét trước. Hai cải thiện trong phần lập luận chưa đủ lớn để thay đổi mức đánh giá tổng thể. Riêng bài băm đã tiến gần hơn đến mức 9 về liên kết ví dụ–toán, nhưng vẫn thiếu hình giải thích quá trình nhân đôi bảng tra và điều kiện kích hoạt đầy đủ.

Ba tiêu chí có điều kiện đạt từ 9 điểm đều chưa đạt ngưỡng. Phần kể lại vẫn thiếu động cơ chung gắn với dữ liệu ngoài bộ nhớ, nguyên nhân của một số quyết định thuật toán và cách áp dụng công thức trong các trường hợp biên.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
