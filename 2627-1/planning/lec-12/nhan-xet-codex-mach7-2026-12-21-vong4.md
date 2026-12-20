# Nhận xét của Codex: mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `fc891df`; 12 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach7-2026-12-20-vong3.md`.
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

Báo cáo dựa trên 12 ảnh hiện tại, đối chiếu công thức với `mach.md` và đối chiếu các đề xuất với `nhan-xet-truoc.md`. Tôi không truy cập được bản trực tuyến qua công cụ duyệt web. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên những thay đổi chỉ xuất hiện trong các lượt trình chiếu trung gian chưa thể được xác nhận.

## I. Kể lại như sinh viên

### 1. Ý đồ của phần này

Em được thực hành bốn cách tổ chức và sử dụng chỉ mục để tìm dữ liệu. Hai bài đầu dùng cùng mười khóa để xây dựng cây và bảng băm, hai bài sau tìm các bản ghi hoặc tài liệu thỏa mãn nhiều điều kiện.

Vì sao bốn bài này được học cùng nhau, mỗi phương pháp giúp tiết kiệm việc đọc dữ liệu ngoài bộ nhớ như thế nào và khi nào nên chọn phương pháp nào — **không rút ra được từ trang chiếu** (`lec12-s07-00`).

### 2. Các phương pháp và thuật toán

#### 2.1. Dựng B+-Tree bậc 4

`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03`

**Ý tưởng.** Em giữ các khóa theo thứ tự trong những lá có sức chứa giới hạn, dùng các mốc phân cách ở tầng trên để tìm đến đúng lá.

**Em thực hiện từng bước như sau.**

1. Em bắt đầu với cây rỗng, đưa 2, 3, 5 vào một lá.
2. Khi chèn 7, lá không còn đủ chỗ. Em chia thành hai lá `[2, 3]` và `[5, 7]`, chép 5 lên làm gốc.
3. Em chèn 11 rồi 17. Lá bên phải lại phải tách, cha nhận thêm mốc 11.
4. Em tiếp tục chèn 19, 23. Lần này cha nhận thêm mốc 19.
5. Sau khi chèn 29 rồi 31, em tách lá cuối thành `[19, 23]` và `[29, 31]`, chép 29 lên cha.
6. Gốc bây giờ có năm con, vượt giới hạn. Em chia thành ba con bên trái, hai con bên phải và chuyển mốc 19 lên làm gốc mới.
7. Em chèn tiếp 9 vào lá `[5, 7]`. Lá vẫn đủ chỗ.
8. Khi thêm 10, em tách lá thành `[5, 7]` và `[9, 10]`. Cha nhận thêm mốc 9.
9. Cuối cùng, em đi sang trái ở gốc 19, chọn khoảng từ 5 đến trước 9 và đưa 8 vào lá `[5, 7]`.

**Vì sao cách này giải được bài toán?** Các mốc chia khóa thành những khoảng liên tiếp. Khi tìm một khóa, em có thể lần lượt chọn nhánh chứa khoảng tương ứng. Việc tách giúp các nút trở lại giới hạn sức chứa.

Đây là phương pháp đầu tiên của phần bài tập.

**Những điều em chưa tự giải thích được**

- Trước khi xem lời giải, em phải chia năm con của nút trong theo quy ước nào — **không rút ra được từ trang chiếu** (`lec12-s07-01`).
- Vì sao khi tách lá phải chép một khóa, còn khi tách nút trong phải chuyển một khóa — **không rút ra được từ trang chiếu** (`lec12-s07-02`) ở mức giải thích nguyên nhân. Em đọc được quy tắc và làm theo hình.
- Khi có bốn khóa phân cách, vì sao quy ước chọn khóa giữa bên phải thay vì khóa giữa bên trái — **không rút ra được từ trang chiếu** (`lec12-s07-02`). Em tính được kết quả theo công thức đã cho.

#### 2.2. Băm mở rộng

`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b`

**Ý tưởng.** Em biến khóa thành một dãy bit, dùng phần đầu của dãy bit để chọn thùng và chia thùng khi cần thêm chỗ.

**Em thực hiện từng bước như sau.**

1. Em chia mỗi khóa cho tám, lấy phần dư rồi viết thành ba bit.
2. Ban đầu mọi khóa vào chung một thùng. Khi chèn 7, em chia theo bit đầu tiên, được A chứa 2, 3 và B chứa 5, 7.
3. Em thêm 11 vào A. Đến khi chèn 17, A đã đầy nên em dùng thêm một bit để chia A thành A và C.
4. Khi thêm 19, C cũng đầy. Em dùng tiếp một bit để chia C thành C và D.
5. Bảng tra lúc này có tám mục. Một số mục cùng dẫn đến một thùng.
6. Em đưa 23 vào B. Khi thêm 29, B đã đầy nhưng có sẵn bốn mục cùng trỏ tới nó. Em chia bốn mục thành hai nhóm và giữ nguyên kích thước bảng tra.
7. Hai mục bắt đầu bằng `10` dẫn tới B chứa 5, 29. Hai mục bắt đầu bằng `11` dẫn tới E chứa 7, 23.
8. Em đưa 31 vào E. Nếu cần chèn vào một thùng đã đầy và đã sử dụng hết ba bit thì đề bài yêu cầu nối thùng tràn.

**Vì sao cách này giải được bài toán?** Các khóa được phân nhóm theo phần đầu mã băm. Khi tìm lại một khóa, em tính mã băm của nó rồi đi theo mục bảng tra tương ứng.

**Khác bài trước thế nào?** Cây phân chia theo thứ tự lớn bé của khóa. Băm phân chia theo các bit của mã băm. Chẳng hạn, 3, 11 và 19 đều có thể nằm chung trong D.

**Những điều em chưa tự giải thích được**

- Hai loại độ sâu có ý nghĩa gì ngay khi nhận đề bài — **không rút ra được từ trang chiếu** (`lec12-s07-04`). Em phải xem hình ở cuối lời giải để suy ra.
- Vì sao khi thùng đầy và hai độ sâu bằng nhau thì phải nhân đôi bảng tra — **không rút ra được từ trang chiếu** (`lec12-s07-05`) một cách trực tiếp. Em biết kiểm tra điều kiện và áp dụng công thức.
- Bảng tra và các thùng thay đổi cụ thể ra sao khi phải nối thùng tràn — **không rút ra được từ trang chiếu** (`lec12-s07-04`, `lec12-s07-05b`).

#### 2.3. Bitmap Index theo khoảng lương

`lec12-s07-06`, `lec12-s07-07`

**Ý tưởng.** Em dùng từng hàng bit để đánh dấu những bản ghi thỏa một điều kiện, kết hợp các hàng để tìm ứng viên rồi kiểm tra điều kiện còn thiếu.

**Em thực hiện từng bước như sau.**

1. Em đánh số 12 bản ghi và xác định từng người thuộc khoảng lương nào.
2. Với mỗi bản ghi, em đánh dấu một ở hàng khoảng lương tương ứng, đánh dấu không ở ba hàng còn lại.
3. Em thấy không có ai thuộc khoảng lương từ 50 đến dưới 60 nghìn nên hàng S2 toàn số không.
4. Em lập hàng Finance, đánh dấu bản ghi 2 và 9.
5. Em giữ những cột được đánh dấu đồng thời ở hàng Finance và hàng S4.
6. Em thu được hai ứng viên là bản ghi 2 và 9.
7. Em đọc lương thực tế của hai người, lần lượt là 90 nghìn và 80 nghìn. Cả hai đều đạt yêu cầu.

**Vì sao cách này giải được bài toán?** Mọi người có lương từ 80 nghìn đều thuộc khoảng từ 70 nghìn trở lên, nên bước lọc không bỏ sót người cần tìm. Trong khoảng này vẫn có người chưa đạt 80 nghìn, vì vậy em phải kiểm tra lương thực tế.

**Khác bài trước thế nào?** Băm giúp em tìm thùng chứa một khóa. Bitmap cho phép em kết hợp các điều kiện trên cùng một tập bản ghi.

**Điều em chưa quan sát được.** Với tập Finance của đề bài, cả hai ứng viên đều được giữ đến cuối. Một trường hợp phép AND giữ lại nhưng bước kiểm tra lương phải loại bỏ — **không rút ra được từ trang chiếu** (`lec12-s07-07`) trong chính truy vấn đã cho.

Em có thể nhận ra bản ghi 7 và 10 có lương thuộc S4 nhưng dưới 80 nghìn. Tuy nhiên, hai người này đều không thuộc Finance.

#### 2.4. Tìm tài liệu chứa ít nhất k trong q từ khóa

`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b`

**Ý tưởng.** Em trộn các danh sách mã tài liệu đã sắp tăng, gom những mã giống nhau và đếm số danh sách chứa mỗi mã.

**Em thực hiện từng bước như sau.**

1. Em lấy mã đầu mỗi danh sách đưa vào đống nhỏ nhất, đồng thời ghi nhớ mã đó đến từ danh sách nào.
2. Em nhìn mã nhỏ nhất trong đống và bắt đầu đếm từ không.
3. Em lấy một phần tử mang mã đó ra, tăng số đếm và đưa phần tử tiếp theo của chính danh sách vừa lấy vào đống nếu còn.
4. Em tiếp tục cho đến khi mã nhỏ nhất thay đổi hoặc đống rỗng.
5. Nếu số đếm đạt ngưỡng yêu cầu, em xuất mã tài liệu vừa xét một lần.
6. Em lặp lại cho đến khi đống rỗng.

Trong ví dụ trên trang, em chạy được ba lượt.

- **Lượt 1.** Em lấy mã 1 của `data`, đưa mã 2 của `data` vào. Mã nhỏ nhất vẫn là 1. Em lấy tiếp mã 1 của `clean`, đưa mã 3 của `clean` vào. Em đã gặp mã 1 hai lần nên xuất tài liệu 1.
- **Lượt 2.** Mã 2 xuất hiện trong `data` và `base`. Em xuất 2, bổ sung mã 3 của `base`. Danh sách `data` đã hết.
- **Lượt 3.** Mã 3 xuất hiện trong `clean` và `base`. Em xuất 3. Đống rỗng.

**Vì sao cách này giải được bài toán?** Các danh sách tăng nghiêm ngặt nên một danh sách chỉ đóng góp một lần cho mỗi mã. Khi đang xét mã nhỏ nhất, những danh sách còn chứa mã ấy phải có nó ở đầu phần chưa xử lý. Lấy hết các đầu giống nhau sẽ đếm đúng số từ khóa mà tài liệu chứa.

**Khác bài trước thế nào?** Bài bitmap yêu cầu đồng thời thỏa hai điều kiện. Bài này cho phép tài liệu chỉ cần thỏa một số trong nhiều điều kiện. Em phải đếm số từ khóa xuất hiện trong từng tài liệu.

**Những điều em chưa tự giải thích được**

- Từ yêu cầu tìm tài liệu, làm sao nghĩ ra việc cần duy trì mã đầu nhỏ nhất và sử dụng đống — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09`).
- Một tài liệu được lấy ra nhưng bị loại vì không đủ từ khóa sẽ xuất hiện như thế nào trong ví dụ — **không rút ra được từ trang chiếu** (`lec12-s07-09b`). Cả ba tài liệu đều đạt ngưỡng.
- Nếu một danh sách ban đầu rỗng thì khởi tạo đống và đếm số lần đẩy như thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-09`, `lec12-s07-09b`).

### 3. Em hiểu các công thức trên trang như thế nào?

#### 3.1. B+-Tree

`lec12-s07-01`–`lec12-s07-03`

- **\(n=4\).** Đây là giới hạn số con trỏ của một nút theo đề bài. Khi nút trong có năm con, em biết nó đã tràn. Lá có giới hạn riêng là ba khóa.
- **\(P_1,\ldots,P_5\).** Đây là năm con trỏ của gốc tạm. Hình cho em biết ba con trỏ đầu thuộc nhóm trái, hai con trỏ cuối thuộc nhóm phải.
- **\(t=\lceil(n+1)/2\rceil=\lceil5/2\rceil=3\).** Em cộng một vào sức chứa tối đa vì vừa có thêm một con, chia đôi rồi làm tròn lên. Đối chiếu với hình, em hiểu ba là số con được giữ ở nhóm trái.
- **\(K_t=K_3=19\).** Em đếm các khóa phân cách từ trái sang phải. Khóa thứ ba là 19, nằm giữa hai nhóm con vừa chia. Em chuyển khóa đó lên gốc mới.
- **\(8<9\), \([5,9)\), \([9,11)\).** Khoảng thứ nhất nhận khóa từ 5 đến trước 9. Khoảng thứ hai nhận khóa từ 9 đến trước 11. Em dùng kết quả so sánh để đưa 8 vào nhánh thứ nhất.

Việc \(t\) vừa biểu thị số con bên trái vừa xác định vị trí khóa phân cách được suy ra từ hình. Định nghĩa trực tiếp của hai ký hiệu \(t\) và \(K_t\) — **không rút ra được từ trang chiếu** (`lec12-s07-02`) nếu chỉ đọc phần chữ và công thức.

#### 3.2. Băm mở rộng

`lec12-s07-04`–`lec12-s07-05b`

- **\(h(x)=x\bmod8\).** \(x\) là khóa. Em lấy phần dư khi chia cho tám, viết thành ba bit rồi dùng các bit đầu để tra thùng.
- **\(g=0\).** Ban đầu em chưa dùng bit nào để phân biệt các thùng.
- **\(g_j\).** Từ các nhóm bit được khoanh trên hình, em hiểu đây là số bit đầu đã cố định để xác định thùng \(j\).
- **\(g_j=g<3\Rightarrow g\leftarrow g+1\).** Khi cần tách một thùng đã dùng đủ số bit mà bảng tra đang đọc và vẫn còn bit để sử dụng, em tăng số bit dùng tra bảng thêm một.
- **\(g_A=g=0,\ g_A=g=1,\ g_C=g=2\).** Đây là trạng thái trước ba lần tách khi chèn 7, 17, 19. Em dùng chúng để kiểm tra điều kiện tăng độ sâu chung.
- **\(g_B=1<g=3\).** Bảng tra đọc ba bit, trong khi B mới được xác định bởi một bit. Em có thể chia các mục đang trỏ đến B mà giữ nguyên độ sâu chung.
- **\(2^{g-g_B}=2^{3-1}=4\).** Em lấy số bit bảng tra sử dụng trừ số bit đã cố định cho B. Còn hai bit tự do, tạo thành bốn cách điền, tương ứng với bốn mục bảng tra.
- **\(2^{3-2}=2\).** Sau khi tách, mỗi thùng cố định hai bit, còn một bit tự do nên nhận hai mục.
- **\(2+1+1+2+2=8=2^3\).** Em cộng số mục trỏ đến A, C, D, B, E. Tổng bằng tám, đúng số tổ hợp ba bit. Em dùng phép cộng để kiểm tra việc phân bổ các mục.
- **\(g_j=3\).** Thùng đã sử dụng hết ba bit của mã băm. Nếu cần chèn thêm vào thùng đầy, em nối thùng tràn theo quy ước.

Ở lần sửa này, em đã xác định được khi nào công thức tăng độ sâu không còn áp dụng. Tuy nhiên, vì sao hai độ sâu bằng nhau lại đồng nghĩa với việc chỉ có một mục bảng tra trỏ tới thùng, và điều đó buộc phải nhân đôi bảng tra như thế nào — **không rút ra được từ trang chiếu** (`lec12-s07-05`) một cách trực quan ngay tại bước quyết định.

#### 3.3. Bitmap

`lec12-s07-06`, `lec12-s07-07`

- **S1–S4.** Bốn hàng biểu diễn bốn khoảng lương, có các mốc 50, 60 và 70 nghìn. Lương đúng 60 nghìn thuộc S3, lương đúng 70 nghìn thuộc S4.
- **Finance AND S4.** Em xét từng cột và ghi một khi cả hai hàng đều có giá trị một. Kết quả cho biết những người thuộc Finance và có lương từ 70 nghìn.
- **Ngưỡng 80 nghìn.** Em kiểm tra lương thực tế của các ứng viên. Người có lương đúng 80 nghìn vẫn được chọn.

Các phép toán trong bài này có thể giải thích đầy đủ từ mặt trang.

#### 3.4. Danh sách đảo và đống nhỏ nhất

`lec12-s07-08`–`lec12-s07-09b`

- **\(L(x_i)\).** Danh sách mã tài liệu chứa từ khóa thứ \(i\). Các mã tăng nghiêm ngặt nên không lặp trong cùng một danh sách.
- **\(T=\sum_i|L(x_i)|\).** Em đếm số phần tử của từng danh sách rồi cộng lại. Ba danh sách có tổng cộng sáu phần tử, mặc dù chỉ có ba mã tài liệu khác nhau.
- **\(q=3,\ k=2,\ T=6\).** Có ba từ khóa, mỗi tài liệu cần chứa ít nhất hai từ khóa, tổng cộng có sáu phần tử đầu vào.
- **\(1\leq k\leq q\).** Ngưỡng yêu cầu có thể từ một từ khóa đến toàn bộ số từ khóa.
- **Đếm \(\geq k\).** Em so số danh sách chứa mã đang xét với ngưỡng để quyết định xuất tài liệu.
- **\(O(\log q)\).** Chi phí của một lần lấy hoặc chèn vào đống có \(q\) phần tử.
- **\(O(q)\).** Chi phí vun đống ban đầu từ các đầu danh sách.
- **\(|L(x_i)|\geq1\).** Mỗi danh sách có ít nhất một phần tử. Em dùng điều kiện này để biết lúc khởi tạo đã đưa vào đống đúng một phần tử của mỗi danh sách.
- **\(6+3=T+(T-q)\).** Sáu là số lần lấy ra. Ba là số lần đẩy bổ sung sau khi đã đưa ba phần tử đầu vào đống lúc khởi tạo. Em đối chiếu được với hai lần đẩy ở lượt đầu, một lần ở lượt hai và không lần nào ở lượt ba.
- **\(O(q)+O(T\log q),\ q\geq2\).** Em cộng chi phí khởi tạo với chi phí xử lý các phần tử. Vì mỗi danh sách có tối đa một đại diện, kích thước đống không vượt quá số danh sách.

Điều kiện áp dụng của hai công thức cuối đã rõ hơn. Cách tính chi phí trong trường hợp chỉ có một danh sách hoặc cách đếm chính xác số lần đẩy khi có danh sách rỗng — **không rút ra được từ trang chiếu** (`lec12-s07-08`, `lec12-s07-09b`).

---

## II. Đối chiếu với nhận xét lần trước

### 1. Nhận định chung

**Vòng chỉnh sửa này cải thiện tính chính xác của công thức nhiều hơn khả năng hiểu trực quan thuật toán.**

Tôi xác nhận được ba thay đổi cụ thể so với nội dung mô tả trong `nhan-xet-truoc.md`. Cả ba đều liên quan đến điều kiện áp dụng của công thức.

Tôi cũng đã chạy lại các ví dụ về tách lá, phân thùng, dựng bitmap và trộn danh sách. Kết quả của cả bốn bài đều khớp với dữ liệu đề bài và quy ước thể hiện trong lời giải.

Khoảng trống lớn nhất còn lại nằm ở thời điểm sinh viên phải tự quyết định bước tiếp theo. Các trang thường cho biết kết quả sau thao tác khá rõ, trong khi trạng thái ngay trước thao tác và lý do lựa chọn thao tác vẫn còn ít được minh họa.

### 2. Những đề xuất đã được thực hiện

#### `lec12-s07-05` — Bổ sung giới hạn ba bit cho công thức tăng độ sâu

**Mức độ thực hiện — Tốt.**

Nhận xét trước đề nghị thay công thức tăng độ sâu bằng

\[
g_j=g<3\Rightarrow g\leftarrow g+1.
\]

Trang hiện tại đã thực hiện đúng đề xuất này.

Đây là một sửa đổi quan trọng. Sinh viên đọc công thức bây giờ có thể nhận ra rằng khi cả hai độ sâu đều bằng ba, không thể tiếp tục tăng độ sâu chung theo cách vừa học.

Công thức cũng nhất quán hơn với quy ước nối thùng tràn ở `lec12-s07-04`.

Phần còn thiếu là diễn đạt rõ điều kiện **đang cần chèn vào một thùng đầy** và giải thích tại sao phải tăng độ sâu. Hai độ sâu bằng nhau tự nó chưa đủ để kích hoạt việc nhân đôi bảng tra.

#### `lec12-s07-09b` — Ghi rõ giả thiết các danh sách không rỗng

**Mức độ thực hiện — Tốt đối với phép đếm trong ví dụ, một phần đối với bài toán tổng quát.**

Trang hiện tại đã bổ sung

\[
|L(x_i)|\geq1.
\]

Đây chính là một trong hai phương án được đề xuất ở lần nhận xét trước. Với giả thiết này, phép đếm \(T-q\) lần đẩy bổ sung là chính xác.

Tuy nhiên, giả thiết xuất hiện ở cuối trang lời giải, sau khi thuật toán đã được trình bày ở `lec12-s07-09`. Sinh viên vẫn có thể thắc mắc phải làm thế nào nếu một từ khóa không xuất hiện trong bất kỳ tài liệu nào.

Nên đưa điều kiện lên trang đề bài hoặc nói rõ cách bỏ qua danh sách rỗng khi khởi tạo.

#### `lec12-s07-09b` — Giới hạn công thức độ phức tạp cho \(q\geq2\)

**Mức độ thực hiện — Khá tốt, còn thiếu một trường hợp.**

Công thức hiện tại là

\[
O(q)+O(T\log q),\qquad q\geq2.
\]

Việc bổ sung điều kiện đã tránh được cách hiểu sai khi thay \(q=1\) vào biểu thức logarithm.

Tuy nhiên, đề bài ở `lec12-s07-08` vẫn cho phép trường hợp chỉ có một từ khóa. Nhận xét trước đề nghị ghi thêm chi phí của trường hợp ấy. Phần này chưa được thực hiện.

Chỉ cần bổ sung một dòng ngắn.

> Nếu chỉ có một danh sách, duyệt và xuất các mã của danh sách đó, mất \(O(1+T)\) thời gian.

### 3. Những điểm tốt được duy trì từ vòng trước

Các chi tiết dưới đây vẫn có giá trị sư phạm cao. Chúng đã được ghi nhận trong `nhan-xet-truoc.md`, do đó không nên tính lại thành cải tiến mới của vòng này.

- **`lec12-s07-02`** — Quy tắc chép và chuyển khóa, hình gốc tạm năm con, phép chia ba trái hai phải và công thức chọn khóa 19.
- **`lec12-s07-03`** — Đường tìm 8 cùng hai khoảng kề mốc 9.
- **`lec12-s07-05`** — Cột “Trước tách”, giúp đối chiếu trạng thái của thùng với điều kiện tăng độ sâu.
- **`lec12-s07-05b`** — Hình trước và sau khi chèn 29, các tiền tố được khoanh, số bit tự do và số mục bảng tra.
- **`lec12-s07-07`** — Bảng bitmap căn thẳng cột và hàng lương thực tế để đối chiếu.
- **`lec12-s07-09b`** — Diễn biến chi tiết lượt đầu của đống, số lần lấy và đẩy, phép tính liên hệ ví dụ với độ phức tạp.

Trong số này, `lec12-s07-05b` vẫn là hình liên kết ví dụ với công thức hiệu quả nhất.

### 4. Những đề xuất chưa được thực hiện đầy đủ

- **`lec12-s07-00`** — Chưa có hai câu hỏi xuyên suốt, hình phân nhóm bốn bài và nhiệm vụ chung cho sinh viên.
- **`lec12-s07-01`** — Chưa có cây mẫu hoặc quy ước chia nút trong ngay trên trang đề bài.
- **`lec12-s07-02`** — Chưa định nghĩa trực tiếp \(t\), chưa minh họa riêng lần tràn lá đầu tiên, chưa thể hiện đầy đủ cây sau từng lần tách.
- **`lec12-s07-03`** — Chưa có ba trạng thái liên tiếp khi chèn 9, 10, 8.
- **`lec12-s07-04`** — Chưa có hình định nghĩa độ sâu chung và độ sâu cục bộ.
- **`lec12-s07-05`** — Đã sửa điều kiện công thức, chưa minh họa quá trình nhân đôi bảng tra.
- **`lec12-s07-05b`** — Chưa tổng kết ba trường hợp xử lý thùng đầy, chưa có ví dụ nối thùng tràn. Hai thời điểm chèn 29 và 31 vẫn được biểu diễn trong cùng một hình.
- **`lec12-s07-06`** — Chưa có trục lương làm rõ hai ngưỡng 70 và 80.
- **`lec12-s07-07`** — Chưa có biến thể giúp quan sát ứng viên bị loại.
- **`lec12-s07-08`** — Chưa dẫn dắt từ nhu cầu tìm mã đầu nhỏ nhất đến lựa chọn dùng đống.
- **`lec12-s07-09`** — Chưa chuyển phần minh họa lượt đầu sang trang thuật toán.
- **`lec12-s07-09b`** — Chưa bổ sung lời giải cho trường hợp một danh sách, trường hợp tài liệu không đạt ngưỡng và cách xử lý danh sách rỗng trong thuật toán tổng quát.
- **`lec12-s07-00`–`lec12-s07-09b`** — Chưa thấy các câu chuyển bài và trang tổng kết được đề xuất.

---

## III. Những điểm cần sửa trước hết

### 1. `lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b` — Làm cho sinh viên tự quyết định khi nào phải nhân đôi bảng tra

Đây là khoảng trống trực quan lớn nhất của mạch.

Sau lần sửa này, sinh viên đã có thể kiểm tra điều kiện bằng ký hiệu. Nhưng nếu che công thức đi và chỉ cho xem trạng thái trước khi chèn, nhiều em vẫn khó trả lời vì sao phải nhân đôi bảng tra.

Nên biến câu hỏi sau thành trung tâm của bài băm.

> Khi chia một thùng thành hai, bảng tra hiện có đã có đủ địa chỉ để phân biệt hai thùng mới chưa?

Câu hỏi này giải thích được cả hai tình huống quan trọng trong ví dụ.

- Khi chèn 19, C chỉ có một mục `01` trỏ đến. Muốn chia C thành hai thùng, phải tạo thêm địa chỉ.
- Khi chèn 29, B đã có bốn mục trỏ đến. Có thể phân bốn mục thành hai nhóm ngay trong bảng hiện tại.

Sau khi người học hiểu bằng số mục, công thức so sánh hai độ sâu trở thành cách viết ngắn gọn của một quyết định đã hiểu.

#### Một điểm cần chỉnh về tính chính xác ở `lec12-s07-05`

Công thức hiện tại vẫn nên có dòng dẫn “Khi cần chèn vào thùng đã đầy”.

Chẳng hạn, trước khi chèn 5, độ sâu của thùng ban đầu và độ sâu chung đều bằng không. Điều kiện bằng nhau và nhỏ hơn ba đã thỏa, nhưng thùng vẫn còn chỗ. Không có lý do để nhân đôi bảng tra.

Nên trình bày đầy đủ quy tắc theo thứ tự sau.

1. Nếu thùng còn chỗ, chèn trực tiếp.
2. Nếu thùng đầy và \(g_j<g\), tách thùng rồi phân lại các mục hiện có.
3. Nếu thùng đầy và \(g_j=g<3\), nhân đôi bảng tra rồi tách thùng.
4. Nếu thùng đầy và \(g_j=3\), nối thùng tràn theo quy ước của bài.

Khi một lần tách vẫn chưa tạo đủ chỗ cho khóa cần chèn, tiếp tục xét lại thùng đích theo các quy tắc trên.

### 2. `lec12-s07-02` — Làm rõ bản chất của việc chép và chuyển khóa

Đây là một điểm mà sinh viên có thể tính đúng nhưng giải thích sai.

Trên hình hiện tại, 19 vừa được chuyển lên gốc vừa còn xuất hiện ở lá. Một sinh viên lần đầu học rất có thể hỏi rằng nếu 19 vẫn còn ở dưới thì tại sao gọi là chuyển, trong khi 29 lại gọi là chép.

Cần phân biệt rõ vai trò của từng lần xuất hiện.

- **29 ở lá** là khóa dữ liệu. Khi tách lá, khóa này vẫn được giữ ở lá phải và một bản sao được đưa lên làm mốc.
- **19 ở nút trong cũ** là mốc phân cách. Khi chia nhóm con, mốc này rời nút trong cũ để phân cách hai nhánh ở gốc mới.
- **19 ở lá** vẫn tồn tại vì đây là khóa dữ liệu.

Nên thêm câu ngắn ngay dưới hình.

> Chép hoặc chuyển là thao tác đối với khóa của nút đang tách. Các khóa dữ liệu vẫn được giữ ở tầng lá.

Sau đó định nghĩa trực tiếp hai ký hiệu.

> \(t\) là số con được chia về bên trái. \(K_t\) là khóa phân cách giữa con thứ \(t\) và con thứ \(t+1\).

Việc chọn ba con trái, hai con phải là quy ước của bài. Cần nói rõ điều này để sinh viên không hiểu rằng mọi cách cài đặt B+-Tree đều bắt buộc phải chọn cùng một phía khi chia lẻ.

### 3. `lec12-s07-08`–`lec12-s07-09b` — Hoàn thiện lập luận từ danh sách tăng đến thuật toán dùng đống

Trang `lec12-s07-09b` viết:

> Đống giữ đầu chưa lấy của mỗi danh sách, nên đỉnh \(u\) ở đầu mọi danh sách chứa \(u\).

Ý chính đúng trong ngữ cảnh chạy thuật toán, nhưng sinh viên vẫn phải tự bổ sung một bước suy luận quan trọng.

**Vì sao một danh sách có chứa mã đang xét lại không thể giấu mã ấy ở phía sau phần tử đầu?**

Nên cho sinh viên quan sát chính trạng thái sau lượt xử lý tài liệu 1.

- `data` đang ở mã 2.
- `clean` đang ở mã 3.
- `base` đang ở mã 2.

Đặt câu hỏi:

> Danh sách `clean` đã đến mã 3. Liệu còn có mã 2 ở phía sau không?

Từ đây rút ra ba ý.

1. Danh sách tăng nghiêm ngặt nên mỗi mã xuất hiện nhiều nhất một lần trong mỗi danh sách.
2. Danh sách có đầu lớn hơn mã đang xét không thể còn mã ấy ở phía sau.
3. Vì vậy, lấy hết những đầu bằng mã đang xét sẽ đếm đúng số danh sách chứa mã đó.

Phát biểu bất biến nên chính xác hơn về thời điểm và phạm vi.

> Đống giữ đúng một phần tử đầu chưa xử lý của mỗi danh sách còn dữ liệu. Ở đầu mỗi lượt, mã nhỏ nhất \(u\) nằm ở đầu mọi danh sách còn chứa \(u\).

#### Hoàn thiện trường hợp danh sách rỗng

Ở `lec12-s07-09`, thay câu khởi tạo bằng:

> Với mỗi danh sách không rỗng, lấy một cặp gồm mã đầu và tên danh sách. Vun các cặp này thành đống nhỏ nhất.

Ở `lec12-s07-09b`, nếu muốn trình bày tổng quát, gọi \(r\) là số danh sách không rỗng.

\[
\underbrace{T}_{\text{số lần lấy}}
+
\underbrace{(T-r)}_{\text{số lần đẩy sau khởi tạo}}.
\]

Trong ví dụ, \(r=q=3\), nên phép tính hiện tại vẫn được giữ nguyên.

Nếu muốn giảm số ký hiệu, có thể tiếp tục dùng giả thiết mọi danh sách không rỗng như bản hiện tại, nhưng cần nêu giả thiết đó ở `lec12-s07-08` trước khi sinh viên bắt đầu giải.

---

## IV. Đề xuất cải thiện trực quan theo từng cụm trang

### 1. `lec12-s07-00` — Biến trang mở đầu thành hai câu hỏi chung

Trang mở đầu hiện tại đã phân nhóm đúng bốn bài. Tuy nhiên, sinh viên chủ yếu biết mình sắp làm gì, chưa thấy rõ vấn đề cần giải quyết.

Nên thay dòng liệt kê cuối bằng hai nhóm hình.

**Nhóm bên trái — Khi dữ liệu tăng, chỉ mục thay đổi thế nào?**

- Vẽ một lá `[2, 3, 5]` nhận thêm 7 rồi tách thành hai lá.
- Vẽ một thùng `[2, 3, 5]` nhận thêm 7 rồi chia theo bit đầu.
- Ghi “Cùng mười khóa, hai cách tổ chức”.

**Nhóm bên phải — Khi truy vấn có nhiều điều kiện, làm sao tìm đúng kết quả?**

- Vẽ hai hàng bitmap có một số cột cùng được đánh dấu.
- Vẽ ba danh sách với mã 1 xuất hiện ở hai hàng.
- Ghi “Lọc ứng viên và đếm điều kiện thỏa”.

Dòng cuối giao một nhiệm vụ chung cho cả bốn bài.

> Sau mỗi bài, hãy chỉ ra dữ liệu nào ta có thể bỏ qua và dữ liệu nào vẫn phải kiểm tra để trả lời đúng.

Câu này cũng giúp mạch bài tập kết nối trở lại chủ đề dữ liệu ngoài bộ nhớ.

### 2. B+-Tree — Cho thấy trạng thái ngay trước khi cấu trúc thay đổi

#### `lec12-s07-01` — Bổ sung cây mẫu cạnh đề bài

Nửa phải của trang hiện có nhiều khoảng trắng. Có thể đặt một cây hai tầng nhỏ.

- Gốc chứa mốc 5.
- Lá trái `[2, 3, □]`.
- Lá phải `[5, 7, □]`.
- Nhánh trái ghi “nhỏ hơn 5”.
- Nhánh phải ghi “từ 5 trở lên”.

Đặt ba quy ước cạnh hình.

1. Nút trong tối đa bốn con và ba khóa phân cách.
2. Lá có bốn khóa thì chia đều, chép khóa nhỏ nhất của lá phải lên cha.
3. Nút trong có năm con thì chia ba trái, hai phải theo quy ước của bài.

Có thể để hình xuất hiện sau khi sinh viên đã thử chèn bốn khóa đầu tiên.

#### `lec12-s07-02` — Tách hai tình huống quan trọng thành hai lượt trình chiếu lớn

Trang này hiện chứa đồng thời bảng bốn dòng, câu nhắc quy tắc, công thức và sơ đồ cây. Phần sơ đồ ở sát cuối trang có chữ và ô khóa khá nhỏ so với diện tích trình chiếu.

Nên tổ chức thành hai trạng thái.

**Trạng thái thứ nhất — Chèn 7 làm tràn lá**

Vẽ lần lượt:

1. Lá `[2, 3, 5]`, khóa 7 đang chờ chèn.
2. Lá tạm `[2, 3, 5, 7]`, ô thứ tư được tô nổi, ghi “4 khóa, tối đa 3”.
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

**Một điểm cần khớp lời giải với đề bài.** `lec12-s07-01` yêu cầu ghi cây sau mỗi lần tách nút. Bảng hiện tại chỉ ghi các lá vừa tách và gốc sau khi chèn.

Có thể bổ sung ba hình cây thu nhỏ sau khi chèn 7, 17 và 23, với các lá lần lượt là:

- Sau 7 — `[2, 3]`, `[5, 7]`.
- Sau 17 — `[2, 3]`, `[5, 7]`, `[11, 17]`.
- Sau 23 — `[2, 3]`, `[5, 7]`, `[11, 17]`, `[19, 23]`.

Khi đó, sinh viên có thể đối chiếu toàn bộ cây mình tự dựng với đáp án ở từng mốc.

#### `lec12-s07-03` — Phóng lớn nhánh thay đổi

Đường tìm 8 và hai khoảng kề mốc 9 là chi tiết nên giữ.

Tuy nhiên, hình hiện tại chỉ cho thấy cây cuối cùng. Nên cho nhánh trái thay đổi qua ba lượt.

- **Chèn 9.** `[5, 7, □]` thành `[5, 7, 9]`.
- **Chèn 10.** `[5, 7, 9, 10]` tách thành `[5, 7]` và `[9, 10]`. Mốc 9 xuất hiện ở cha.
- **Chèn 8.** Tô khoảng \([5,9)\), cho 8 đi xuống rồi hiện `[5, 7, 8]`.

Làm nhạt phần cây không thay đổi để sinh viên tập trung vào nhánh đang xét.

Kết thúc bằng một câu kiểm tra dấu bằng tại mốc phân cách.

> Nếu tìm khóa 9, em đi cùng nhánh với 8 hay với 10?

### 3. Băm mở rộng — Minh họa sự khác nhau giữa nhân đôi bảng tra và tách thùng

#### `lec12-s07-04` — Định nghĩa hai độ sâu bằng hình

Đặt một hình mẫu gồm bốn mục bảng tra `00`, `01`, `10`, `11`.

- `00`, `01` cùng trỏ đến A.
- `10`, `11` cùng trỏ đến B.
- Khoanh cả hai bit của mỗi mục bảng tra, ghi “Bảng tra đọc 2 bit, \(g=2\)”.
- Tô bit `1` chung của hai mục cuối, ghi “Thùng B được xác định bởi 1 bit, \(g_B=1\)”.

Đặt hai định nghĩa ngay cạnh hình.

> \(g\) là số bit đầu dùng để tra bảng.
> \(g_j\) là số bit đầu dùng để xác định thùng \(j\).

Bổ sung một phép tính mẫu.

\[
19\bmod8=3=(011)_2.
\]

Lần lượt khoanh `0`, `01`, `011` để sinh viên thấy cách sử dụng cùng một mã băm khi độ sâu chung tăng.

#### `lec12-s07-05` — Minh họa trọn vẹn lần chèn 17

Đây là hình nên ưu tiên bổ sung nhất.

Bảng hiện tại chính xác nhưng một dòng như `A (00) [17] 2` yêu cầu sinh viên đồng thời giải mã tên thùng, địa chỉ, khóa và độ sâu.

Nên cho xem ba khung trước khi hiện bảng tổng hợp.

**Khung trái — Trước khi chèn 17**

- Mục `0` trỏ đến A `[2, 3, 11]`.
- Mục `1` trỏ đến B `[5, 7, □]`.
- Khóa 17 mang mã `001` đang đi vào A.
- Tô viền A và ghi “Đầy”.

Đặt câu hỏi dự đoán.

> A chỉ có một mục bảng tra trỏ tới. Nếu chia A thành hai thùng, em lấy đâu ra hai địa chỉ để phân biệt chúng?

**Khung giữa — Nhân đôi bảng tra**

Vẽ `0` tách thành `00`, `01` và `1` tách thành `10`, `11`. Trong thời điểm này, cho hai mục đầu cùng trỏ A và hai mục cuối cùng trỏ B.

Đây là trạng thái trung gian quan trọng nhất vì giúp sinh viên thấy bảng tra đã lớn gấp đôi trong khi số thùng vẫn giữ nguyên.

**Khung phải — Tách A và phân phối lại khóa**

- `00` trỏ đến A `[17]`.
- `01` trỏ đến C `[2, 3, 11]`.
- `10`, `11` cùng trỏ đến B `[5, 7]`.

Tô bit thứ hai của các mã `001`, `010`, `011`, `011`.

Chú thích:

> Bảng tra đọc thêm một bit để phân biệt A và C. B giữ nguyên dữ liệu dù số mục trỏ đến B đã tăng.

Sau khi quan sát ba khung, sinh viên có thể tự dự đoán điều gì xảy ra khi chèn 19.

#### `lec12-s07-05b` — Đặt hai quyết định đối lập cạnh nhau

Hình hiện tại có nhiều chi tiết tốt, đặc biệt là tiền tố chung, số bit tự do và số đường nối. Cần tận dụng chúng để giải thích quyết định của thuật toán.

Có thể đổi tiêu đề thành:

> Vì sao chèn 19 phải nhân đôi bảng tra, còn chèn 29 thì không?

Dùng hai hình nhỏ có cùng cách bố trí.

- **Trước chèn 19.** C chỉ có mục `01` trỏ đến. Muốn chia C, phải tạo hai địa chỉ `010` và `011`.
- **Trước chèn 29.** B đã có bốn mục `100`, `101`, `110`, `111`. Chỉ cần phân lại bốn mục này thành hai nhóm.

Đặt trực tiếp trên hình:

\[
\underbrace{1**}_{4\text{ mục}}
\quad\longrightarrow\quad
\underbrace{10*}_{2\text{ mục vào B}}
\quad
\underbrace{11*}_{2\text{ mục vào E}}.
\]

Ghi rõ dấu `*` là bit có thể nhận 0 hoặc 1.

Sau đó mới hiện công thức tổng quát với tên đại lượng ở vế trái.

\[
\boxed{\text{Số mục trỏ đến thùng }j=2^{g-g_j}}
\]

Có thể dùng luôn công thức này để giải thích lần chèn 19. Trước khi tách, C nhận \(2^{2-2}=1\) mục. Trước khi chèn 29, B nhận \(2^{3-1}=4\) mục.

Đây là cách liên kết hai trang `lec12-s07-05` và `lec12-s07-05b` bằng một công thức duy nhất.

**Tách thời điểm chèn 31.** Khung hiện có mang nhãn “sau 29” nhưng đã chứa số 31 trong ô nét đứt. Chú thích “chèn tiếp 31” giúp phân biệt hai thời điểm, song vẫn dễ gây nhầm khi nhìn từ xa. Nên để ô đó trống cho đến lượt trình chiếu thao tác chèn 31.

**Bổ sung tình huống nối thùng tràn.** Sau khi dựng xong cấu trúc cuối, yêu cầu chèn thêm 27.

- Mã băm của 27 là `011`.
- D đã chứa `[3, 11, 19]`.
- D đã sử dụng đủ ba bit.
- Vẽ thêm một thùng chứa 27 nối với D bằng mũi tên.

Một khóa bổ sung là đủ để sinh viên quan sát cả ba trường hợp xử lý thùng đầy.

### 4. Bitmap — Làm cho cả hai bước lọc đều có tác dụng trong ví dụ

#### `lec12-s07-06` — Đặt hai ngưỡng 70 và 80 trên cùng một trục

Nên bổ sung một trục lương nằm ngang, đơn vị nghìn.

- Đánh dấu 50, 60, 70, 80.
- Chia trục thành bốn vùng S1–S4.
- Vẽ đường đứng tại 80, ghi “Ngưỡng truy vấn”.
- Tô cam vùng từ 70 đến dưới 80, ghi “Thuộc S4 nhưng chưa đủ”.
- Đặt 72 và 75 trong vùng cam.
- Đặt 80 và 90 trong vùng đạt yêu cầu.

Câu hỏi trước khi xem lời giải:

> Chỉ biết một người thuộc S4, em đã chắc chắn người đó có lương từ 80 nghìn chưa?

Hình này giúp sinh viên tự phát hiện lý do phải kiểm tra dữ liệu gốc.

#### `lec12-s07-07` — Thêm một biến thể phân biệt ứng viên với kết quả

**Đây là thay đổi ít tốn công nhất và có hiệu quả sư phạm rất cao.**

Trong ví dụ hiện tại, ba tập sau đều chứa đúng bản ghi 2 và 9.

- Người thuộc Finance.
- Người thuộc Finance và S4.
- Người thuộc Finance có lương từ 80 nghìn.

Sinh viên có thể bỏ qua cả phép AND lẫn bước kiểm tra lương mà vẫn tình cờ trả lời đúng. Vì vậy, ví dụ hiện tại chưa kiểm tra được mức độ hiểu thuật toán.

Nên giữ nguyên lời giải gốc rồi thêm một biến thể nhỏ với Finance gồm các bản ghi 2, 5, 9, 10.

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

- Bản ghi 5 bị gạch ở bước AND vì lương 60 nghìn.
- Bản ghi 10 vượt qua bước AND nhưng bị gạch khi đọc lương vì chỉ có 72 nghìn.
- Bản ghi 2 và 9 được giữ lại đến cuối.
- Khoanh riêng bản ghi 9 để nhấn mạnh lương đúng 80 nghìn vẫn đạt yêu cầu.

Kết thúc bằng câu:

> Bitmap giúp thu hẹp tập bản ghi cần đọc. Lương thực tế quyết định ứng viên nào đạt ngưỡng truy vấn.

Sinh viên lúc này có thể nhìn thấy lợi ích và giới hạn của từng bước.

### 5. Danh sách đảo — Dẫn từ nhu cầu đến thuật toán rồi mới phân tích chi phí

#### `lec12-s07-08` — Cho sinh viên phát hiện thao tác cần tối ưu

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

Sau đó giới thiệu đống nhỏ nhất.

> Ta cần giữ một phần tử đầu của mỗi danh sách còn dữ liệu và luôn tìm nhanh được phần tử nhỏ nhất trong số đó.

Đặt ba chú thích cạnh hình.

- \(q=3\) vì có ba hàng.
- \(k=2\) vì cần ít nhất hai hàng cùng chứa một mã.
- \(T=6\) vì có tổng cộng sáu ô.

Khi đó, mỗi đại lượng trong công thức đều có một đối tượng cụ thể trên hình để sinh viên chỉ vào.

#### `lec12-s07-09` — Chuyển phần minh họa lượt đầu sang trang thuật toán

Đây vẫn là đề xuất quan trọng chưa được thực hiện từ lần nhận xét trước.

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

Cần làm nổi bật sự thay đổi của bộ đếm **0 → 1 → 2** ngay cạnh các thao tác.

Đây là biến quyết định đầu ra của thuật toán, trong khi hình hiện tại chủ yếu làm nổi bật các phần tử lấy ra và đẩy vào.

Nên thêm chú thích “Ô đầu là đỉnh đống” để tránh khiến sinh viên hiểu rằng toàn bộ các phần tử trong đống luôn được sắp tăng.

#### `lec12-s07-09b` — Dành không gian cho tính đúng và chi phí

Sau khi chuyển lượt chạy chi tiết sang trang trước, trang này có thể tập trung vào hai câu hỏi.

**Vì sao đã đếm đủ?**

Vẽ lại ba danh sách sau lượt xử lý mã 1, làm mờ hai ô đã lấy. Dùng trạng thái các đầu danh sách 2, 3, 2 để dẫn đến lập luận về tính tăng nghiêm ngặt như đã trình bày ở mục III.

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

Cách trình bày này giữ được các điều kiện vừa bổ sung trong vòng chỉnh sửa hiện tại, đồng thời giải thích rõ nguồn gốc từng số hạng.

Có thể bổ sung bộ nhớ phụ \(O(q)\), tương ứng với số đại diện tối đa cần giữ trong đống.

**Một bài kiểm tra ngắn cuối trang.** Thêm mã tài liệu 4 vào cuối danh sách `base`, giữ nguyên ngưỡng hai từ khóa.

- Mã 4 xuất hiện đúng một lần.
- Thuật toán vẫn lấy mã 4 ra.
- Bộ đếm chưa đạt ngưỡng nên không xuất 4.

Nếu sử dụng biến thể này, cần cập nhật tổng số phần tử thành bảy và số lần đẩy bổ sung thành bốn.

Đây là một cách đơn giản để kiểm tra xem sinh viên có thực sự hiểu vai trò của điều kiện xuất kết quả hay chưa.

---

## V. Cải thiện mạch dẫn dắt giữa bốn bài

### 1. Dùng cùng một khóa để kết nối cây và băm

`lec12-s07-03` → `lec12-s07-04`

Hai bài đầu đã sử dụng cùng mười khóa. Đây là một lựa chọn rất tốt nhưng chưa được khai thác đầy đủ.

Nên chọn khóa 19 làm ví dụ chuyển bài.

> Với cùng mười khóa, nếu cần tìm riêng khóa 19, ngoài việc đi theo các mốc phân cách của cây, ta có thể tính địa chỉ thùng chứa nó bằng cách nào?

Sau khi hoàn thành bài băm, đặt hai hình cạnh nhau.

- Cây sau mười khóa có gốc 19. Đường tìm đi sang phải, qua nút 29 rồi tới lá `[19, 23]`.
- Bảng băm sử dụng mã `011`, dẫn tới D chứa `[3, 11, 19]`.

Khoanh số 19 trong cả hai hình.

Một chi tiết đáng nhấn mạnh là trên cây, gặp 19 ở gốc vẫn phải tiếp tục xuống lá để tìm dữ liệu. Trong bảng băm, tìm được thùng D vẫn phải kiểm tra khóa cụ thể trong thùng.

Nhờ vậy, sinh viên hiểu được cả điểm chung và sự khác nhau giữa hai cách tìm kiếm.

### 2. Chuyển từ tìm một khóa sang tìm một tập bản ghi

`lec12-s07-05b` → `lec12-s07-06`

Có thể dùng câu hỏi:

> Nếu cần tìm cả một nhóm người thỏa nhiều điều kiện, ta có thể biểu diễn các tập bản ghi như thế nào để kết hợp chúng nhanh?

Dùng hai hàng bit ngắn để giới thiệu trực quan thao tác giao trước khi đưa ra bảng 12 bản ghi.

### 3. Chuyển từ giao điều kiện sang đếm điều kiện

`lec12-s07-07` → `lec12-s07-08`

Đây là cơ hội tốt để kết nối hai bài cuối về mặt toán học.

> Nếu có ba điều kiện và mỗi tài liệu chỉ cần thỏa hai trong số đó, ta còn có thể lấy giao của cả ba tập hay không?

Với chính ví dụ `data`, `clean`, `base`, sinh viên có thể nhận thấy:

- Không có tài liệu nào chứa cả ba từ khóa.
- Cả ba tài liệu đều chứa hai từ khóa.

Vì thế, lấy giao cả ba danh sách sẽ cho tập rỗng và bỏ sót toàn bộ kết quả cần tìm.

Đây là động cơ rất tự nhiên để chuyển từ phép giao sang thuật toán gom mã và đếm số lần xuất hiện.

### 4. Bổ sung trang tổng kết sau `lec12-s07-09b`

**Mã đề xuất `lec12-s07-10` — Bốn cách thu hẹp phạm vi tìm kiếm**

Nên vẽ bốn hình nhỏ theo bố cục hai hàng, hai cột.

- **B+-Tree** — Một đường đi từ gốc đến lá chứa 19. Chú thích “Dùng mốc phân cách để bỏ qua các nhánh khác”.
- **Băm mở rộng** — Mã `011` dẫn đến D chứa 3, 11, 19. Chú thích “Dùng tiền tố mã băm để chọn thùng, sau đó kiểm tra khóa”.
- **Bitmap** — Bốn bản ghi Finance thu hẹp còn ba ứng viên rồi hai kết quả. Chú thích “Kết hợp điều kiện và kiểm tra giá trị thực”.
- **Danh sách đảo** — Ba đầu danh sách 1, 1, 2. Chú thích “Gom mã trùng để đếm số từ khóa thỏa mãn”.

Kết thúc bằng câu hỏi đã giao ở `lec12-s07-00`.

> Trong mỗi bài, ta đã tránh phải đọc những dữ liệu nào? Những dữ liệu nào vẫn bắt buộc phải kiểm tra?

Riêng bài cuối cần nhấn mạnh rằng thuật toán đã trình bày vẫn duyệt toàn bộ phần tử của các danh sách được chọn. Lợi ích là có thể xử lý truy vấn từ chỉ mục mà không cần đọc nội dung của mọi tài liệu trong kho.

---

## VI. Thứ tự ưu tiên cho vòng chỉnh sửa tiếp theo

Nếu thời gian biên tập có hạn, tôi đề xuất thứ tự sau.

1. **`lec12-s07-04`, `lec12-s07-05`, `lec12-s07-05b` — Minh họa nguyên nhân nhân đôi bảng tra.** Định nghĩa hai độ sâu, vẽ ba trạng thái khi chèn 17, đối chiếu chèn 19 với chèn 29 và bổ sung tình huống chèn 27.
2. **`lec12-s07-08`, `lec12-s07-09`, `lec12-s07-09b` — Phân bố lại nội dung bài dùng đống.** Dẫn dắt nhu cầu tìm mã nhỏ nhất, chuyển lượt chạy chi tiết sang trang thuật toán, hoàn thiện bất biến và trường hợp biên.
3. **`lec12-s07-06`, `lec12-s07-07` — Thêm biến thể bitmap có bản ghi bị loại.** Đây là thay đổi nhỏ có thể làm rõ ngay giá trị của cả hai bước lọc.
4. **`lec12-s07-01`, `lec12-s07-02`, `lec12-s07-03` — Giải thích chép và chuyển khóa.** Bổ sung trạng thái trước khi tách, định nghĩa vị trí khóa phân cách và phóng lớn nhánh thay đổi.
5. **`lec12-s07-00` và sau `lec12-s07-09b` — Hoàn thiện mục tiêu chung và tổng kết.** Dùng các câu chuyển bài để biến bốn bài tập thành một quá trình tìm hiểu thống nhất.

**Nhận định cuối cùng.** Bản hiện tại đủ tốt để sinh viên đối chiếu đáp án sau khi đã học lý thuyết. Để phần này phát huy hết vai trò của bài tập trên lớp, cần tạo thêm những thời điểm sinh viên được nhìn trạng thái hiện tại, tự dự đoán thao tác tiếp theo và giải thích quyết định của mình trước khi xem đáp án.

## VII. Chấm điểm

So với lần nhận xét trước, tôi giữ nguyên điểm ở phần lớn tiêu chí. Ba điều kiện mới được bổ sung giúp phần toán chặt chẽ hơn, nên tăng điểm cho tiêu chí cân bằng trực giác–chứng minh. Các cải thiện này chưa làm thay đổi đáng kể khả năng tự kể lại thuật toán từ hình vẽ.

Ba tiêu chí có điều kiện đạt từ 9 điểm vẫn chưa đạt ngưỡng. Phần mở đầu còn thiếu động cơ chung, nguyên nhân của một số quyết định thuật toán chưa được minh họa, và cách sử dụng một số công thức trong trường hợp biên vẫn chưa được giải thích đầy đủ.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
