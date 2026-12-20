# Nhận xét của Codex: mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `13ce00c`; 14 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach3-2026-12-20.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục có thứ tự và B+-Tree" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Đánh giá sau chỉnh sửa – Mạch 3: Chỉ mục có thứ tự và B+-Tree

Báo cáo dựa trên 14 ảnh của bản hiện tại, đối chiếu công thức với `mach.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được bản web. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên việc đánh giá trực quan dựa trên trạng thái cuối của mỗi trang. Các lượt bấm được đề xuất dưới đây là phương án trình bày mới.

# I. Kể lại như sinh viên

## 1. Ý đồ của phần này

Khi dữ liệu có rất nhiều bản ghi, em muốn tìm một bản ghi hoặc một khoảng bản ghi mà chỉ phải đọc vài khối. Khó khăn là khi chèn thêm dữ liệu, các khối chỉ mục có thể đầy, trong khi em vẫn muốn giữ đường tìm ngắn. Bài học đi từ chỉ mục nhiều mức đến B+-Tree, giải thích tại sao cây có ít mức, cách tìm kiếm và cách tách nút khi chèn để cây vẫn cân bằng.

Vì sao cấu trúc chỉ mục nhiều mức đang tìm được trong ba lần đọc lại gặp khó khăn khi chèn, và khó khăn đó ảnh hưởng thế nào đến đường tìm — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`).

## 2. Các phương pháp và thuật toán

### 2.1. Tìm trên chỉ mục dày

`lec12-s03-01`

**Ý tưởng em hiểu được.** Dùng một chỉ mục đã sắp thứ tự để tìm bản ghi trong tệp dữ liệu lớn.

Em thấy hình vẽ cho biết chỉ mục dày có 10.000 khối và cần 14 lần đọc.

Chỉ mục dày lưu những gì, phương pháp nào đang được dùng để tìm trên đó, mỗi lần đọc loại bỏ được bao nhiêu khối và tại sao cần 14 lần — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.2. Chỉ mục thưa và chỉ mục nhiều mức

`lec12-s03-01`

**Ý tưởng.** Dùng một chỉ mục nhỏ hơn để chỉ đường đến đúng khối ở mức dưới.

Em tìm mã 58583 như sau.

1. Đọc các mốc 10101, 22222, 45565 và 76766.
2. Chọn mốc lớn nhất không vượt quá mã cần tìm, tức 45565.
3. Theo con trỏ đến khối số 3.
4. Tìm thấy 58583 trong khối này.

Cách này có tác dụng vì tệp được xếp theo mã. Mã cần tìm nằm sau mốc 45565 nhưng chưa sang phạm vi của mốc 76766.

Nếu chỉ mục vẫn còn lớn, em tiếp tục xây một mức chỉ mục nhỏ hơn phía trên. Khi tìm, em đi từ trên xuống, mỗi mức chỉ đọc một khối.

So với con số 14 lần đọc của chỉ mục dày, hình cho biết cách nhiều mức chỉ cần ba lần đọc chỉ mục.

Khi một khối đầy, việc thêm khối mới ảnh hưởng thế nào đến các mức phía trên — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.3. Tổ chức chỉ mục bằng B+-Tree

`lec12-s03-02`, `lec12-s03-03`

**Ý tưởng.** Tổ chức chỉ mục thành một cây nhiều nhánh, trong đó mọi đường từ gốc đến lá đều dài bằng nhau.

Em đọc hình cây giảng viên như sau.

1. Gốc Mozart chia các tên thành hai nhóm.
2. Mỗi nút trong tiếp tục chia nhóm của mình thành những nhóm nhỏ hơn.
3. Các tên nằm ở năm lá phía dưới.
4. Từ một tên tại lá, em có thể đi đến khối dữ liệu tương ứng.
5. Các lá nối với nhau theo thứ tự tên.

Một nút có nhiều con nên cây có thể quản lý nhiều tên mà chỉ cần ít mức.

So với chỉ mục nhiều mức ở trước, em thấy B+-Tree quy định thêm sức chứa tối đa, tối thiểu của từng loại nút và yêu cầu mọi lá cùng mức.

Em còn vướng ba điều.

- Vì sao định nghĩa nói các khóa đôi một khác nhau nhưng Mozart, Einstein và Gold xuất hiện cả ở nút trong lẫn ở lá — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).
- Một nút có ba con cần hai mốc như hình, nhưng quy tắc tổng quát để xác định số mốc và chọn giá trị mốc — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).
- Vì sao cách quy định sức chứa này giúp giải quyết tình huống khối đầy ở đầu bài — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`).

### 2.4. Tìm một khóa

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Mỗi lần đọc một nút, chọn nhánh duy nhất còn có khả năng chứa khóa cần tìm.

Để tìm Katz, em thực hiện các bước sau.

1. Đọc gốc Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Đọc nút Einstein, Gold. Katz đứng sau Gold nên đi theo nhánh ngoài cùng bên phải của nút này.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Theo con trỏ của Katz đến khối dữ liệu số 3.

Nếu đến lá mà không tìm thấy tên thì báo không có.

Cách này đúng vì sau mỗi lần chọn nhánh, nếu tên cần tìm tồn tại thì nó vẫn nằm trong cây con em vừa chọn.

So với tìm nhị phân, mỗi lần đọc một nút có thể chia vùng tìm kiếm thành nhiều phần hơn.

Em kể lại được thuật toán khi ghép ba trang trên. Riêng trang mang tên thuật toán tìm lại minh họa việc tìm cả một khoảng.

### 2.5. Tìm một khoảng khóa

`lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Tìm vị trí bắt đầu một lần rồi đi ngang qua những lá liên tiếp.

Với yêu cầu lấy các tên từ El Said đến Kim, em làm như sau.

1. Từ gốc, tìm đến lá chứa El Said.
2. Bỏ qua Einstein và lấy El Said.
3. Sang lá kế tiếp, lấy Gold, Katz và Kim.
4. Sang lá tiếp theo, gặp Mozart đã vượt Kim nên dừng.

Em thu được bốn tên.

Cách này có tác dụng vì các lá được sắp theo thứ tự và nối với nhau. So với tìm từng tên riêng biệt, em không cần quay lại gốc nhiều lần.

Có hai tình huống em chưa giải thích được.

- Nếu tên bắt đầu không tồn tại thì phải bắt đầu quét từ đâu — **không rút ra được từ trang chiếu** (`lec12-s03-06`).
- Khi đã gặp đúng Kim và các khóa đôi một khác nhau, vì sao em vẫn đọc thêm lá Mozart — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

### 2.6. Lấy bản ghi bằng chỉ mục phân cụm và không phân cụm

`lec12-s03-08`

**Ý tưởng.** Sau khi tìm được các khóa, chi phí lấy bản ghi còn phụ thuộc vào cách các bản ghi được bố trí trong tệp.

Nếu tệp được xếp theo khóa, các bản ghi cần lấy có thể nằm gần nhau. Em có thể đọc một nhóm khối chứa chúng.

Nếu tệp được xếp theo thứ tự khác, các bản ghi có thể nằm rải rác. Em có thể phải đọc riêng từng khối theo các con trỏ tìm được.

Hai cách bố trí cho cùng kết quả truy vấn nhưng có chi phí khác nhau.

Bốn tên vừa tìm được nằm trong những khối dữ liệu nào, phải đọc các khối đó theo thứ tự nào và vì sao trường hợp phân cụm chỉ tính một lần định vị — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 2.7. Chèn khóa và tách lá

`lec12-s03-09`, `lec12-s03-10`

**Ý tưởng.** Nếu một lá hết chỗ, chia nó thành hai lá cùng mức và bổ sung một mốc để cha chỉ đường đến lá mới.

Với Adams, em làm như sau.

1. Tìm đến lá đầu tiên chứa Brandt, Califieri và Crick.
2. Đặt Adams vào đầu lá theo thứ tự tên.
3. Lá có bốn tên, vượt sức chứa ba tên.
4. Giữ Adams và Brandt ở lá cũ.
5. Đưa Califieri và Crick sang lá mới.
6. Chép Califieri lên cha.
7. Cha có bốn con, vẫn vừa chỗ nên dừng.

Các tên vẫn đúng thứ tự, hai lá mới đều đủ chỗ và vẫn nằm cùng mức với những lá khác.

Khác với tìm kiếm, thao tác chèn có thể phải đi ngược lên để sửa nút cha.

### 2.8. Tách nút trong và tạo gốc mới

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`, `lec12-s03-13`

**Ý tưởng.** Khi cha cũng hết chỗ, tiếp tục chia các con thành hai nhóm rồi đưa mốc phân cách lên tầng trên.

Em chèn Lamport vào cây đã có Adams.

1. Tìm đến lá Gold, Katz, Kim.
2. Thêm Lamport vào cuối lá.
3. Tách thành hai lá Gold, Katz và Kim, Lamport.
4. Chép Kim lên cha, làm cha có năm con.
5. Chia năm con thành một nhóm ba và một nhóm hai.
6. Chuyển Gold lên gốc để phân cách hai nhóm.
7. Gốc trở thành Gold, Mozart.

Vậy đáp án là Gold. Em thấy Kim vẫn ở lá, Gold rời nút trong cũ để lên gốc, còn tên Gold ở lá vẫn được giữ lại.

Nếu gốc bị tách thì tạo gốc mới có hai con. Khi ấy mọi lá cùng tăng thêm một mức nên cây vẫn cân bằng.

Em còn thiếu ba điểm để có thể tự chạy thuật toán với một cây khác.

- Vì sao tách lá phải chép mốc, còn tách nút trong phải chuyển mốc — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-12`).
- Khi gốc ban đầu cũng là lá và bị tràn thì đi theo nhánh nào trong sơ đồ — **không rút ra được từ trang chiếu** (`lec12-s03-10`).
- Cách cập nhật các liên kết giữa những lá sau khi tách và hình dạng cụ thể của cây khi chiều cao tăng — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`).

## 3. Kể lại các công thức chính bằng lời

### 3.1. Số khối của chỉ mục nhiều mức

`lec12-s03-01`

- Một triệu là số bản ghi cần lập chỉ mục.
- Một trăm là số mục chứa được trong một khối chỉ mục.
- Nếu mỗi bản ghi có một mục thì cần 10.000 khối chỉ mục dày.
- Với mỗi khối dưới có một mục ở mức trên, 10.000 khối cần 100 khối để chỉ đường.
- Một khối trên cùng đủ để chỉ đường đến 100 khối đó.

Em dùng kết quả này để biết đường tìm đi qua ba khối chỉ mục.

Nguồn gốc của con số 14 và phạm vi chi phí được tính trong phép so sánh 14 với 3 — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 3.2. Sức chứa của các nút

`lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là số con tối đa của một nút trong.

- \(n-1\) là số khóa tối đa của một lá.
- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu của một lá khác gốc, bằng một nửa sức chứa làm tròn lên.
- \(\lceil n/2\rceil\) là số con tối thiểu của một nút trong khác gốc.
- Nếu gốc là lá thì có thể có từ không đến \(n-1\) khóa.
- Nếu gốc là nút trong thì phải có từ hai đến \(n\) con.

Với bậc 4, em kiểm tra được một lá thông thường có hai hoặc ba khóa, một nút trong có từ hai đến bốn con.

Em dùng những số này để phát hiện nút tràn và kiểm tra xem sau khi tách, các nút có hợp lệ không.

### 3.3. Khoảng khóa và quy tắc chọn con

`lec12-s03-02`, `lec12-s03-06`

Trong công thức

\[
K_{j-1}\le v<K_j,
\]

- \(v\) là khóa cần tìm.
- Hai chữ \(K\) là hai mốc giới hạn một khoảng.
- \(P_j\) là con trỏ dẫn đến cây con phụ trách khoảng đó.
- Dấu bằng ở bên trái cho biết khóa bằng một mốc thì đi vào khoảng bắt đầu tại mốc ấy.
- Hai giá trị âm vô cùng, dương vô cùng giúp diễn tả hai khoảng ngoài cùng.

Em dùng quy tắc này để chọn con tiếp theo.

Ý nghĩa của \(p\) trong \(K_p\) và quan hệ giữa \(p\) với số mốc thực sự lưu trong nút — **không rút ra được từ trang chiếu** (`lec12-s03-06`).

### 3.4. Cận chiều cao

`lec12-s03-04`

\[
h_i\le\left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

- \(h_i\) là số mức của cây chỉ mục, tính cả gốc và lá.
- \(N\) là số khóa ở các lá.
- Cơ số logarit là số con tối thiểu của một nút trong khác gốc.
- Logarit giúp suy từ số khóa về số mức.
- Làm tròn lên để có một giới hạn nguyên cho chiều cao.

Công thức áp dụng khi bậc ít nhất là 4 và có ít nhất hai khóa.

Với 12 tên và bậc 4, em tính được cận bốn mức. Cây trong hình thực tế cao ba mức.

Với một triệu khóa và bậc 100, em tính được cận bốn mức. Như vậy ngay cả khi có nhiều dữ liệu, đường tìm vẫn có thể rất ngắn.

### 3.5. Các bất đẳng thức trong chứng minh chiều cao

`lec12-s03-05`

Em hiểu bài chứng minh đang đếm số khóa ít nhất mà một cây có chiều cao cho trước phải chứa.

- \(\delta=\lceil n/2\rceil\) là số con tối thiểu của nút trong thông thường.
- \(2\delta^{h_i-2}\) là số lá tối thiểu. Số 2 đến từ hai con của gốc. Sau đó mỗi lần xuống thêm một mức, số nhánh được nhân với ít nhất \(\delta\).
- Nhân số lá tối thiểu với số khóa tối thiểu của mỗi lá thì được số khóa tối thiểu của cây.
- Bất đẳng thức nghiêm cho phép suy ngược từ số khóa ra cận chiều cao.
- Trường hợp cây chỉ có một mức được xét riêng.

Với bậc 3, bất đẳng thức nghiêm không còn đúng. Trang cho biết có thể có bốn khóa mà cây cao ba mức, dù công thức chỉ cho hai mức.

Cấu trúc cụ thể của cây bốn khóa đó để em tự kiểm tra phản ví dụ — **không rút ra được từ trang chiếu** (`lec12-s03-05`).

### 3.6. Chi phí truy vấn điểm

`lec12-s03-07`

\[
(h_i+1)(t_S+t_T)
\]

Trong trường hợp bộ đệm rỗng và tìm được một bản ghi, em đếm như sau.

- \(h_i-1\) là số nút trong phải đọc.
- Thêm một lần đọc lá.
- Thêm một lần đọc khối dữ liệu chứa bản ghi.
- \(t_S+t_T\) là chi phí được tính cho mỗi lần đọc một khối.

Với Katz, em đọc hai nút trong, một lá và một khối dữ liệu. Bốn lần đọc, mỗi lần 4,1 mili giây, hết 16,4 mili giây.

Với `takes`, cây cao bốn mức nên cần năm lần đọc, hết 20,5 mili giây.

Ý nghĩa vật lý riêng của \(t_S,t_T\), nguồn gốc hai số 4 và 0,1, `takes` là gì và phương pháp nào cần chín lần đọc để có 36,9 mili giây — **không rút ra được từ trang chiếu** (`lec12-s03-07`).

### 3.7. Số khối chỉ mục khi tìm khoảng

`lec12-s03-06`, `lec12-s03-08`

\[
h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1
\]

Em hiểu đây là cận trên của số khối chỉ mục phải đọc.

- \(h_i\) tính đường từ gốc đến lá bắt đầu, đã bao gồm lá đầu.
- \(m\) là số khóa khớp.
- Mẫu số là số khóa tối thiểu trong một lá thông thường.
- Mỗi lá nằm hoàn toàn giữa đoạn quét chỉ chứa khóa khớp, nên lấy tổng số khóa khớp chia cho số khóa tối thiểu mỗi lá sẽ cho một giới hạn về số lá giữa.
- Làm tròn xuống vì đếm nguyên lá.
- Số một cuối dành cho lá kết thúc, nếu cần đọc thêm lá này.

Trong ví dụ, ba lá lần lượt đóng góp một, ba và không khóa. Tổng cộng có bốn khóa khớp.

Em đọc ba khối để đến lá đầu, một lá giữa và một lá cuối. Tổng cộng năm khối chỉ mục, nhỏ hơn cận sáu khối.

Em hiểu phép tính khi quay lại hình ở `lec12-s03-06`. Riêng trang công thức không có hình để em tự đếm lại.

### 3.8. Chi phí lấy bản ghi sau khi tìm khoảng

`lec12-s03-08`

- Với \(t_S+b\,t_T\), \(b\) là số khối dữ liệu chứa các bản ghi khớp. Trang tính một lần chi phí \(t_S\) và \(b\) lần chi phí \(t_T\).
- Với \(m(t_S+t_T)\), trường hợp tốn kém nhất được tính như mỗi khóa khớp cần đọc một khối riêng.

Em dùng hai biểu thức để so sánh thời gian lấy cùng một tập kết quả khi dữ liệu được sắp xếp khác nhau.

Làm thế nào xác định \(b\) từ bốn tên vừa tìm được và điều kiện nào cho phép chỉ tính một lần \(t_S\) — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 3.9. Công thức tách nút và kiểm tra tính đúng

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`, `lec12-s03-13`

Khi lá tràn, em chia \(n\) khóa thành hai nhóm.

- \(\lceil n/2\rceil\) là số khóa giữ ở lá cũ.
- \(\lceil(n-1)/2\rceil\) là số khóa sang lá mới.

Khi nút trong tràn, em chia \(n+1\) con thành hai nhóm.

- \(\lceil(n+1)/2\rceil\) là số con của nhóm đầu.
- \(\lceil n/2\rceil\) là số con của nhóm sau.
- Mốc ở vị trí \(\lceil(n+1)/2\rceil\) được chuyển lên cha.

Với bậc 4, bốn khóa lá chia thành hai và hai. Năm con của nút trong chia thành ba và hai. Mốc thứ ba trong Califieri, Einstein, Gold, Kim là Gold.

Mốc mới \(K'\) chia khoảng cũ thành hai khoảng liền nhau. Khóa bằng mốc mới thuộc khoảng bên phải.

Việc tạo gốc mới làm mọi lá cùng tăng một mức. Trong hai lần chèn đã xem, số khóa tăng từ 12 lên 13 rồi 14, còn chiều cao vẫn là ba mức.

---

# II. Đối chiếu với nhận xét lần trước

## 1. Đánh giá chung

**Bản hiện tại đã cải thiện rõ nhất ở cách trình bày thuật toán chèn. Phần động cơ, định nghĩa, tìm kiếm và mô hình chi phí vẫn giữ phần lớn những khó khăn được chỉ ra lần trước.**

Một số nội dung tốt của bản hiện tại đã được nhận xét tích cực trong báo cáo trước. Vì vậy, cần phân biệt giữa điểm mạnh được duy trì và đề xuất thực sự đã được triển khai thêm.

## 2. Những đề xuất đã được thực hiện tốt

### 2.1. Đơn giản hóa sơ đồ thuật toán chèn

`lec12-s03-10`

**Mức thực hiện: Tốt, còn thiếu một trường hợp quan trọng.**

Đây là thay đổi dễ nhận thấy nhất khi đối chiếu với mô tả bản cũ.

- Luồng chính đi từ trên xuống.
- Hai điều kiện đủ chỗ đều rẽ phải và dừng.
- Trường hợp tràn nút trong có một đường quay lại.
- Thao tác chép và chuyển có nhãn riêng.
- Công thức chọn khóa khi tách nút trong đã được trình bày nguyên vẹn.

Sinh viên có thể dùng ngón tay lần theo sơ đồ và đối chiếu với hai ví dụ Adams, Lamport.

Điểm còn thiếu là trường hợp gốc đồng thời là lá. Đây là một thiếu sót trong luồng thuật toán, cần sửa trước khi coi sơ đồ là hoàn chỉnh.

### 2.2. Phân biệt trạng thái trước, trong và sau khi tách nút

`lec12-s03-09`, `lec12-s03-11`, `lec12-s03-12`

**Mức thực hiện: Khá tốt.**

Chuỗi hình hiện tại thể hiện được những chi tiết hữu ích.

- Adams làm lá đầu tràn.
- Califieri xuất hiện ở cả lá mới và cha.
- Cha sau lần chèn Adams có đủ bốn con.
- Lamport làm lá khác tràn và dẫn đến cha có năm con.
- Năm con được đánh số, có vạch chia ba và hai.
- Gold được khoanh tròn để chỉ vị trí chuyển lên gốc.
- Kim được ghi chú là vẫn ở lá.

Đặc biệt, hình cha tạm ở `lec12-s03-12` giúp sinh viên kiểm tra bằng mắt vì sao đáp án là Gold.

Tuy nhiên, phần giải thích nguyên nhân phải chép hoặc chuyển vẫn chưa đầy đủ.

### 2.3. Duy trì liên hệ giữa ví dụ và bảng kiểm tra tính đúng

`lec12-s03-13`

**Mức thực hiện: Khá tốt.**

Các công thức tổng quát đi kèm trường hợp bậc 4, với hai kết quả cụ thể là chia khóa thành 2 và 2, chia con thành 3 và 2.

Dòng \(N=12\to13\to14,\ h_i=3\) giúp người học nhận ra hai phép chèn vừa thực hiện không làm tăng chiều cao.

Đây là một kết thúc tốt cho phần chứng minh tính đúng của phép chèn, dù vẫn chưa tổng kết được toàn bộ mạch.

## 3. Những đề xuất mới được thực hiện một phần

### 3.1. Giúp sinh viên đọc cấu tạo một nút

`lec12-s03-02`, `lec12-s03-03`

**Mức thực hiện: Một phần.**

Hình đã có nhãn “3 con, 2 mốc”, các khoảng dưới nhánh và số mức của cây. Đường đến Katz cũng được đánh số rõ.

Người học có thể đếm được số con và số mốc trong ví dụ. Tuy nhiên, họ vẫn phải tự suy ra quy tắc tổng quát và ý nghĩa của việc một tên xuất hiện nhiều lần.

Đề xuất phóng to một nút trước khi đưa bảng định nghĩa chưa được thực hiện.

### 3.2. Phân biệt chép và chuyển

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`

**Mức thực hiện: Một phần, khá hiệu quả về hình ảnh.**

Các nhãn “chép lên”, “chuyển”, “rời nút trong”, “vẫn ở lá” giúp theo dõi sự thay đổi vị trí của khóa.

Sinh viên có khả năng nhớ đúng quy tắc thao tác. Tuy nhiên, để tự giải thích quy tắc đó, họ cần hiểu mốc ở nút trong có vai trò khác khóa dữ liệu ở lá. Phần định nghĩa chưa tạo đủ nền tảng cho điều này.

### 3.3. Liên kết các thành phần của công thức với bước thực hiện

`lec12-s03-07`, `lec12-s03-08`

**Mức thực hiện: Một phần.**

Bảng chi phí truy vấn điểm và các dấu ngoặc dưới công thức giúp nhận biết mỗi số hạng tương ứng với thao tác nào.

Ở truy vấn khoảng, việc đặt kết quả thực tế năm khối cạnh cận sáu khối là một lựa chọn tốt.

Tuy nhiên, hình và phép tính vẫn nằm ở các trang khác nhau. Đặc biệt, các số thứ tự trên hình truy vấn khoảng và trên công thức chưa biểu thị cùng một thao tác.

### 3.4. Cải thiện cách trình bày hình

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`

**Mức thực hiện: Một phần.**

Các hình có viền đậm, nét đứt, phần làm mờ và các chú thích khá có ích.

Tuy nhiên, nhiều nhãn vẫn nhỏ so với chữ chính. Các trang chứa hai hình cạnh nhau còn nhiều khoảng trắng theo chiều dọc. Ý nghĩa của nét đậm, nét đứt và nền xám chưa hoàn toàn nhất quán giữa các trang.

## 4. Những đề xuất chưa được thực hiện hoặc chưa thấy bằng chứng thực hiện

- **Minh họa tình huống tràn khối trước khi giới thiệu B+-Tree** — `lec12-s03-01` vẫn chỉ đặt câu hỏi.
- **Làm rõ khóa dữ liệu và mốc phân cách** — `lec12-s03-02` vẫn ghi chung “khóa đôi một khác nhau”.
- **Tách thuật toán tìm điểm và tìm khoảng** — `lec12-s03-06` vẫn dùng phần chữ của truy vấn điểm với hình truy vấn khoảng.
- **Giải thích trường hợp đầu khoảng không tồn tại và điều kiện dừng** — `lec12-s03-06` vẫn dùng khoảng có hai đầu mút đều tồn tại.
- **Vẽ các khối dữ liệu phân cụm và không phân cụm** — `lec12-s03-08` vẫn chủ yếu là bảng công thức.
- **Cho sinh viên đếm số khóa trước khi chứng minh chiều cao** — `lec12-s03-04`, `lec12-s03-05` vẫn đi trực tiếp vào định lý và đại số.
- **Vẽ phản ví dụ bậc 3** — `lec12-s03-05` mới có các đẳng thức.
- **Minh họa một lần cây thực sự tăng chiều cao** — `lec12-s03-10`, `lec12-s03-13` chưa có ví dụ cụ thể.
- **Đưa bất biến về trang thuật toán tìm** — `lec12-s03-07` vẫn đặt bất biến ở cuối trang chi phí.
- **Giải thích mô hình thời gian và ví dụ `takes`** — `lec12-s03-07` chưa bổ sung nguồn gốc các số liệu.
- **Sắp xếp lại trình tự để sinh viên dùng chiều cao trước khi chứng minh cận** — `lec12-s03-02` đến `lec12-s03-08` vẫn giữ thứ tự cũ.
- **Kết thúc bằng việc trả lời câu hỏi mở đầu** — `lec12-s03-13` mới tổng kết tính đúng của phép chèn.

Nhìn chung, các thay đổi tập trung vào việc làm rõ thao tác trên hình. Những đề xuất liên quan đến lý do thực hiện thao tác và cách sinh viên tự suy ra công thức vẫn cần được ưu tiên.

---

# III. Những điểm cần sửa trước hết

## Ưu tiên 1. Cho sinh viên nhìn thấy vấn đề dẫn đến B+-Tree

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-01`, `lec12-s03-02`.

### Vấn đề

Trang đầu cho biết B+-Tree luôn cân bằng. Trang tiếp theo cho thấy chỉ mục nhiều mức đã tìm rất nhanh. Sau đó sinh viên gặp một bảng quy định sức chứa.

Người học dễ có câu hỏi rất tự nhiên.

> Chỉ mục hiện tại đã tìm một triệu bản ghi trong ba lần đọc. Vậy tại sao em phải học thêm nhiều quy tắc của B+-Tree?

Đây vẫn là khoảng trống lớn nhất của mạch.

### Đề xuất sửa `lec12-s03-01`

Giữ ví dụ 58583 và cho hình thay đổi qua các lượt bấm.

**Lượt 1 — Tìm thành công**

Giữ nguyên bốn khối dữ liệu. Tô mốc 45565 và bản ghi 58583.

**Lượt 2 — Chèn vào khối đã đầy**

Ghi rõ khối minh họa chứa tối đa ba bản ghi. Đưa 60000 vào giữa 58583 và 76543.

Khối tạm có bốn giá trị.

\[
[45565,\ 58583,\ 60000,\ 76543]
\]

Cho ô thứ tư vượt khỏi khung và tô cam.

**Lượt 3 — Tách khối**

Chia thành hai khối.

\[
[45565,\ 58583]\qquad[60000,\ 76543]
\]

Vẽ thêm mốc 60000 và con trỏ ở mức chỉ mục phía trên.

**Lượt 4 — Tràn lan lên trên**

Giả sử khối chỉ mục đang chứa tối đa bốn mục. Mốc 60000 khiến nó có năm mục. Tô cam phần vượt sức chứa.

Kết thúc bằng câu hỏi.

> Một khối đầy có thể làm khối phía trên đầy theo. Làm sao sửa các khối liên quan mà vẫn giữ mọi đường tìm ngắn như nhau?

Lúc này, sinh viên đã thấy lý do cần học quy tắc tách nút, cập nhật mốc và cân bằng chiều cao.

### Làm rõ phép so sánh 14 với 3

Ở `lec12-s03-01`, nên ghi trực tiếp bên cạnh hình.

- Chỉ mục dày có một mục cho mỗi bản ghi.
- Tìm nhị phân trên 10.000 khối cần tối đa 14 lần đọc khối chỉ mục.
- Chỉ mục ba mức cần ba lần đọc khối chỉ mục.
- Cả hai con số chưa tính lần đọc khối dữ liệu.

Có thể thêm một dòng thu nhỏ minh họa việc liên tục chia đôi số khối còn phải xét.

Điều này giúp sinh viên hiểu hai con số đang so sánh cùng một loại chi phí.

---

## Ưu tiên 2. Dạy cách đọc một nút trước khi đưa định nghĩa tổng quát

**Trang liên quan:** `lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`.

### Vấn đề

Câu “khóa đôi một khác nhau” dễ khiến người học nghĩ rằng mỗi tên chỉ được xuất hiện một lần trong toàn cây.

Ngay trang sau, sinh viên nhìn thấy Mozart, Einstein và Gold xuất hiện ở nhiều mức. Đến phần chèn, họ lại được yêu cầu chép một khóa lên cha.

Đây là cùng một vấn đề xuất hiện ở cả định nghĩa, tìm kiếm và chèn.

### Hình đề xuất

Tại `lec12-s03-02`, phóng to riêng nút Einstein, Gold của cây giảng viên.

Vẽ một nút ngang gồm năm ô xen kẽ.

\[
P_1\mid Einstein\mid P_2\mid Gold\mid P_3
\]

Ba con trỏ đi xuống ba lá.

- \(P_1\) dẫn đến `[Brandt, Califieri, Crick]`.
- \(P_2\) dẫn đến `[Einstein, El Said]`.
- \(P_3\) dẫn đến `[Gold, Katz, Kim]`.

Ghi khoảng khóa dưới từng nhánh.

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold đến trước Mozart.

Việc ghi thêm giới hạn Mozart ở nhánh cuối giúp sinh viên thấy khoảng của một nút đã bị giới hạn bởi tổ tiên.

Tô cùng màu hai lần xuất hiện của Einstein và hai lần xuất hiện của Gold. Bên cạnh hình, ghi hai câu.

> Khóa ở lá dẫn đến bản ghi.
> Mốc ở nút trong giúp chọn nhánh.

Sau đó mới khái quát.

> Một nút trong có \(p\) con cần \(p-1\) mốc phân cách. Trong cách xây cây ở đây, mỗi mốc lấy giá trị nhỏ nhất của cây con ngay bên phải nó.

### Sửa câu định nghĩa

Ở `lec12-s03-02`, nên viết rõ.

> Các khóa dữ liệu ở lá đôi một khác nhau. Nút trong chứa các mốc phân cách và con trỏ đến cây con. Các lá được nối với nhau theo thứ tự khóa.

Đồng thời đổi câu “Mọi lá cùng độ sâu \(h_i\)” thành câu xác định rõ quy ước đếm.

> Gốc ở mức 1. Mọi lá ở cùng mức \(h_i\). Chiều cao chỉ mục được tính bằng số mức.

Quy ước này giúp tránh nhầm lẫn với cách tính chiều cao bằng số cạnh thường gặp khi học cây.

---

## Ưu tiên 3. Ghép đúng thuật toán tìm với hình và chi phí của nó

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`.

### Vấn đề

Trình tự hiện tại buộc sinh viên nhớ hai ví dụ đan xen.

- `lec12-s03-03` minh họa Katz.
- `lec12-s03-04`, `lec12-s03-05` chuyển sang chứng minh.
- `lec12-s03-06` mô tả tìm một khóa nhưng hình tìm một khoảng.
- `lec12-s03-07` quay lại chi phí Katz.
- `lec12-s03-08` quay lại chi phí khoảng.

Khoảng cách giữa hình Katz và phép tính của nó quá dài đối với người học lần đầu.

Ngoài ra, có một điểm chưa nhất quán đáng chú ý. Trên hình `lec12-s03-06`, bước 2 là quét lá đầu và bước 3 là sang lá kế. Trong công thức `lec12-s03-08`, số 2 lại biểu thị các lá giữa và số 3 biểu thị lá cuối.

Sinh viên không thể đối chiếu trực tiếp hai hệ thống đánh số này.

### Cặp A — Tìm Katz và đếm số khối

Dùng lại hình ở `lec12-s03-03`, đặt cạnh thuật toán tìm điểm và cho hiện lần lượt.

1. Đọc Mozart, loại nhánh phải.
2. Đọc Einstein, Gold, loại hai nhánh đầu.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Đọc khối dữ liệu số 3.

Sau mỗi lượt, cập nhật bộ đếm ở góc hình.

> 1 khối → 2 khối → 3 khối chỉ mục → 3 khối chỉ mục + 1 khối dữ liệu.

Đưa bất biến từ `lec12-s03-07` về ngay cạnh hình.

> Sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn thuộc phần cây chưa bị loại.

Sau khi sinh viên tự đếm được bốn khối, mới hiện công thức tổng quát ở `lec12-s03-07`.

Nên giữ một hình thu nhỏ của đường tìm ngay bên cạnh bảng chi phí.

### Cặp B — Tìm khoảng và đếm số khối

Ở `lec12-s03-06`, dành phần chữ cho đúng thuật toán đang được minh họa.

1. Tìm lá có thể chứa đầu trái của khoảng.
2. Tìm khóa đầu tiên không nhỏ hơn đầu trái. Nếu hết lá thì sang lá kế.
3. Lấy các khóa còn thuộc khoảng.
4. Hết lá thì sang lá kế tiếp.
5. Dừng khi gặp khóa vượt đầu phải hoặc hết danh sách lá.

### Đổi ví dụ thành khoảng [El Said, Lamport]

Đây vẫn là đề xuất rất đáng thực hiện từ lần nhận xét trước.

Trên cây ban đầu, Lamport chưa tồn tại. Kết quả gồm El Said, Gold, Katz và Kim.

- Lá đầu cho một kết quả.
- Lá giữa cho ba kết quả.
- Lá Mozart không cho kết quả nào và giúp phát hiện đã vượt Lamport.

Ví dụ này giải thích tự nhiên vì sao phải đọc thêm một lá không chứa kết quả. Nó còn chuẩn bị cho thao tác chèn Lamport ở phần sau.

Nếu giữ khoảng [El Said, Kim], cần giải thích rằng hình đang dùng quy tắc quét đến khi gặp khóa lớn hơn đầu phải. Với giả thiết khóa duy nhất, có thể tối ưu bằng cách dừng ngay khi gặp Kim.

Cả hai cách đều đúng, nhưng số khối thực tế khác nhau.

---

## Ưu tiên 4. Để sinh viên tự đếm trước khi đọc công thức chi phí

**Trang liên quan:** `lec12-s03-07`, `lec12-s03-08`.

### 4.1. Biến công thức đếm khối thành một hình có thể kiểm tra

Trang `lec12-s03-08` có ba đại lượng dễ bị nhầm.

- Số khóa khớp.
- Số khối chỉ mục được đọc.
- Số khối dữ liệu cần lấy.

Nên đặt lại hình ba lá ngay trên phép tính, với hai nút trong thu nhỏ phía trên lá đầu.

**Hình đề xuất**

- Lá đầu `[Einstein, El Said]`, tô El Said.
- Lá giữa `[Gold, Katz, Kim]`, tô cả ba tên.
- Lá cuối `[Mozart, Singh]`, khoanh Mozart bằng nét đứt.
- Dưới mỗi lá ghi lần lượt 1 kết quả, 3 kết quả, 0 kết quả.
- Trên đường từ gốc đến lá đầu đặt nhãn 3 khối chỉ mục.
- Trên hai mũi tên ngang đặt nhãn mỗi lần thêm 1 khối.

Cho hiện hai phép đếm riêng biệt.

\[
\text{Số khóa khớp}=1+3+0=4
\]

\[
\text{Số khối chỉ mục đã đọc}=3+1+1=5
\]

Sau đó hỏi sinh viên.

> Nếu mỗi lá giữa phải chứa ít nhất hai khóa khớp, bốn khóa khớp có thể nằm trên nhiều nhất bao nhiêu lá giữa?

Khi sinh viên trả lời hai, mới hiện cận sáu khối.

Tiếp theo, đặt công thức tổng quát dưới ba nhóm hình tương ứng.

\[
\underbrace{h_i}_{\text{đến lá đầu}}
+
\underbrace{\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor}_{\text{số lá giữa tối đa}}
+
\underbrace{1}_{\text{dự phòng lá cuối}}
\]

Nên ghi rõ đây là **cận trên**, và lá đầu với lá cuối có thể trùng nhau.

### 4.2. Minh họa cùng bốn bản ghi với hai cách bố trí

Ở `lec12-s03-08`, phần chi phí lấy bản ghi cần một hình riêng.

Phía trên đặt bốn tên El Said, Gold, Katz, Kim. Phía dưới vẽ hai hàng khối dữ liệu.

**Hàng phân cụm**

Hai khối liên tiếp.

- Khối 7 chứa El Said và Gold.
- Khối 8 chứa Katz và Kim.

Vẽ một mũi tên định vị đến khối 7 rồi một mũi tên đọc tuần tự sang khối 8.

**Hàng không phân cụm**

Bốn bản ghi nằm trong bốn khối 2, 9, 15 và 24. Giữa các khối có những khối màu xám không cần đọc.

Vẽ bốn con trỏ riêng từ bốn tên đến bốn khối.

Với mô hình định vị mất 4 ms và truyền một khối mất 0,1 ms, sinh viên có thể tự tính chi phí lấy bản ghi.

\[
\text{Hai khối liên tiếp: }4+2\cdot0{,}1=4{,}2\text{ ms}
\]

\[
\text{Bốn lần đọc rời: }4(4+0{,}1)=16{,}4\text{ ms}
\]

Ghi rõ đây chỉ là chi phí lấy bản ghi sau khi tìm được các khóa.

Cần nêu giả thiết các khối phân cụm có thể đọc tuần tự sau một lần định vị. Việc tệp được xếp theo khóa chưa tự nó bảo đảm các khối nằm liên tiếp về mặt vật lý.

### 4.3. Làm rõ `takes` và các tham số thời gian

Ở `lec12-s03-07`, `lec12-s03-08`, nên giữ một chú thích nhỏ cố định.

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.
- Một lần đọc khối rời mất 4,1 ms.
- Bộ đệm ban đầu rỗng.

Dòng `takes` cần nhắc lại tên phương pháp đối chiếu và lý do có chín lần đọc.

Nếu đây là ví dụ từ mạch trước, chỉ cần một dòng nhắc lại giả thiết. Nếu không đủ diện tích thì nên dành chỗ cho hình Katz và chuyển phép so sánh `takes` sang phần tổng hợp.

---

## Ưu tiên 5. Cho sinh viên thấy chiều cao bằng phép đếm

**Trang liên quan:** `lec12-s03-04`, `lec12-s03-05`.

### Vấn đề

Phần chứng minh hiện tại đúng và khá chặt chẽ. Tuy nhiên, câu trực quan ở cuối `lec12-s03-04` mới giải thích cơ số logarit. Nó chưa giúp sinh viên tự nghĩ ra hướng chứng minh.

Nên bắt đầu từ câu hỏi.

> Muốn cây cao thật nhiều mức với một số khóa cố định, ta nên làm các nút đầy nhất hay vơi nhất có thể?

### Hình đề xuất — Ba cây bậc 4 ở độ đầy tối thiểu

Vẽ ba cây nhỏ cạnh nhau, dùng ô vuông thay cho tên giảng viên.

- Cây hai mức có hai lá, mỗi lá hai khóa, tổng cộng ít nhất **4 khóa**.
- Cây ba mức có bốn lá, mỗi lá hai khóa, tổng cộng ít nhất **8 khóa**.
- Cây bốn mức có tám lá, mỗi lá hai khóa, tổng cộng ít nhất **16 khóa**.

Đặt con số 12 của ví dụ giảng viên giữa hai mốc 8 và 16.

> Với 12 khóa, cây bậc 4 chưa thể cao đến bốn mức.

Đây còn là cơ hội giải thích tại sao cận logarit trên trang cho kết quả bốn mức, trong khi phép đếm chi tiết cho biết cây chỉ có thể cao tối đa ba mức.

Sinh viên sẽ hiểu cận trên tổng quát có thể rộng hơn giới hạn chính xác của một trường hợp cụ thể.

### Chuyển từ hình sang chứng minh

Ở `lec12-s03-05`, giữ một cây thu nhỏ và gắn từng biểu thức vào đúng vị trí trên hình.

- Hai nhánh đầu tiên tạo hệ số 2.
- Các tầng nút trong tiếp theo tạo lũy thừa của \(\delta\).
- Mỗi lá đóng góp tối thiểu \(\lceil(n-1)/2\rceil\) khóa.

Sau đó mới viết bất đẳng thức.

\[
N\ge
\underbrace{2}_{\text{con của gốc}}
\underbrace{\delta^{h_i-2}}_{\text{các mức tiếp theo}}
\underbrace{\left\lceil\frac{n-1}{2}\right\rceil}_{\text{khóa mỗi lá}}
\]

Điểm quan trọng cần nói thành lời là ta đang đếm lượng dữ liệu tối thiểu bắt buộc phải có nếu cây muốn cao đến một mức nhất định.

### Minh họa phản ví dụ bậc 3

Ở cuối `lec12-s03-05`, bổ sung hình cây nhỏ.

- Gốc chứa mốc 3.
- Hai nút trong chứa mốc 2 và mốc 4.
- Bốn lá lần lượt chứa `[1]`, `[2]`, `[3]`, `[4]`.

Ghi ngay bên cạnh hình.

- Mỗi nút trong có hai con.
- Mỗi lá có một khóa.
- Cây hợp lệ với bậc 3.
- Có bốn khóa và ba mức.
- Công thức đang xét chỉ cho hai mức.

Người học có thể tự kiểm tra phản ví dụ bằng mắt và hiểu tại sao định nghĩa B+-Tree cho phép bậc 3 nhưng định lý chiều cao ở trang trước lại yêu cầu bậc ít nhất là 4.

---

# IV. Hoàn thiện phần chèn — phần đã tiến bộ rõ nhất

## 1. Giải thích bản chất của chép và chuyển

**Trang liên quan:** `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`.

Hình hiện tại đã đủ tốt để sinh viên nhìn thấy khóa đi đâu. Bước tiếp theo là giúp họ tự giải thích vì sao khóa phải đi như vậy.

### Tách lá

Ở `lec12-s03-09`, thêm ngay dưới hình một câu.

> Califieri vẫn phải ở lá để tìm được bản ghi. Cha nhận thêm một bản sao làm mốc chỉ đường.

Có thể vẽ con trỏ bản ghi nhỏ xuất phát từ Califieri ở lá, còn Califieri ở cha chỉ có chức năng phân chia hai nhánh.

### Tách nút trong

Ở `lec12-s03-12`, tận dụng hình năm con đã có.

Tô nhẹ ba con đầu thành một nhóm, hai con sau thành một nhóm khác. Đặt Gold ngay tại ranh giới hai nhóm.

Thêm câu giải thích.

> Gold phân cách nhóm ba con bên trái với nhóm hai con bên phải. Sau khi tách, cha mới là nơi cần mốc phân cách này.

Duy trì ô Gold ở tầng lá phía dưới để sinh viên thấy khóa dữ liệu Gold vẫn tồn tại.

Hai câu giải thích này có thể giúp sinh viên tự khôi phục quy tắc khi quên công thức.

## 2. Sửa trường hợp gốc đồng thời là lá trong sơ đồ

**Trang liên quan:** `lec12-s03-10`.

Đây là điểm cần sửa về tính đầy đủ của thuật toán.

Trong sơ đồ hiện tại, sau khi tách lá, luồng đi thẳng đến “đưa lên cha”. Tuy nhiên, nếu cây chỉ có một lá thì lá đó chính là gốc và chưa có cha.

Nhánh tạo gốc mới hiện chỉ xuất phát từ bước tách nút trong.

### Đề xuất sửa luồng

Sau mỗi thao tác tách, kiểm tra nút vừa tách có phải gốc hay không.

1. Tìm lá và chèn khóa theo thứ tự.
2. Lá còn vừa thì dừng.
3. Tách lá, nối lại các lá và lấy mốc đầu lá phải.
4. Nếu nút vừa tách là gốc, tạo gốc mới có hai con rồi dừng.
5. Nếu còn cha, thêm mốc và con trỏ vào cha.
6. Cha còn vừa thì dừng.
7. Nếu cha tràn, tách nút trong, lấy mốc phân cách rồi quay lại bước kiểm tra gốc.

Về hình, nên cho cả bước tách lá lẫn tách nút trong dẫn đến cùng một ô kiểm tra “Nút vừa tách là gốc?”.

Giữ hai nhãn chép và chuyển trên đường đi tương ứng. Như vậy vẫn duy trì được ưu điểm của sơ đồ mới và bao quát đủ hai loại gốc.

## 3. Thêm một ví dụ cây thực sự tăng chiều cao

**Trang liên quan:** `lec12-s03-10`, `lec12-s03-13`.

Hai ví dụ Adams và Lamport đều kết thúc với chiều cao ba mức. Vì thế sinh viên chưa từng nhìn thấy cơ chế duy nhất làm cây cao lên.

Nên thêm một hình nhỏ với cây bậc 4.

**Trước khi chèn**

Gốc đồng thời là lá, chứa `[10, 20, 30]`. Cây có một mức.

**Chèn 25**

Lá tạm chứa `[10, 20, 25, 30]`.

**Sau khi tách**

- Gốc mới chứa mốc 25.
- Lá trái chứa `[10, 20]`.
- Lá phải chứa `[25, 30]`.
- Hai lá được nối với nhau.
- Cây có hai mức.

Dùng một mũi tên đi lên để biểu thị gốc mới được tạo phía trên cây cũ.

Đặt kết luận ngay dưới hình.

> Chỉ khi tạo gốc mới, cây mới cao thêm. Mọi lá cùng tăng một mức nên cây vẫn cân bằng.

Ví dụ này đồng thời giải quyết trường hợp còn thiếu trong sơ đồ thuật toán.

## 4. Làm rõ đơn vị đếm trong bảng tính đúng

**Trang liên quan:** `lec12-s03-13`.

Cột “Chia” hiện dùng cùng cách trình bày cho hai loại đại lượng.

- Tách lá chia số **khóa**.
- Tách nút trong chia số **con**.

Sinh viên dễ đọc hai hàng như cùng chia số khóa.

Nên viết trực tiếp vào phần ví dụ.

- Tách lá — 4 khóa thành 2 khóa và 2 khóa.
- Tách nút trong — 5 con thành 3 con và 2 con.

Ở dòng đưa lên cha, đặt một trục khoảng khóa có một vạch mới \(K'\) chia khoảng cũ thành hai phần. Tô hai phần tương ứng với hai nút vừa tách.

Bổ sung thêm điều cần bảo toàn sau khi tách lá là thứ tự và liên kết giữa các lá. Đây chính là điều thuật toán tìm khoảng sẽ sử dụng.

---

# V. Đề xuất về trình tự và thiết kế trực quan

## 1. Sắp xếp lại mạch để câu hỏi dẫn đến công thức

Trình tự sau giúp sinh viên sử dụng một khái niệm cụ thể trước khi phải chứng minh tính chất tổng quát của nó.

1. **Vì sao cần tổ chức lại chỉ mục khi chèn?**
   `lec12-s03-00`, `lec12-s03-01`.

2. **Đọc một cây cụ thể và một nút như thế nào?**
   `lec12-s03-03`, sau đó `lec12-s03-02`.

3. **Tìm Katz và đếm số lần đọc.**
   Phần tìm điểm của `lec12-s03-06` và `lec12-s03-07`.

4. **Vì sao ngay cả khi dữ liệu lớn, số lần đọc vẫn ít?**
   `lec12-s03-04`, `lec12-s03-05`.

5. **Lấy cả một khoảng và các bản ghi tương ứng.**
   Phần tìm khoảng của `lec12-s03-06` và `lec12-s03-08`.

6. **Lá đầy thì làm gì?**
   `lec12-s03-09`.

7. **Nếu cha cũng đầy thì làm gì?**
   `lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`.

8. **Vì sao cây vẫn cân bằng sau khi chèn?**
   `lec12-s03-13`, bổ sung ví dụ tạo gốc mới.

Với trình tự này, sau khi tính chi phí tìm Katz, sinh viên đã có lý do để quan tâm đến chiều cao. Định lý xuất hiện đúng lúc họ muốn biết một triệu khóa thì phải đọc bao nhiêu mức.

## 2. Tăng diện tích dành cho hình có thao tác

**Trang liên quan:** `lec12-s03-01`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-12`.

Trong ảnh 1600 × 900, nhiều nhãn trong hình cây chỉ cao khoảng 15–17 pixel, nhỏ đáng kể so với chữ chính.

Đặc biệt ở `lec12-s03-09`, hình trước và sau bị thu nhỏ vào nửa bên phải dù còn nhiều khoảng trắng phía trên và phía dưới.

Nên thử bố cục sau.

- Tiêu đề và một câu nhiệm vụ ở phía trên.
- Hình cây chiếm gần toàn bộ chiều rộng.
- Một hoặc hai dòng giải thích thao tác ở phía dưới.
- Giữ nguyên vị trí những nút không thay đổi giữa các lượt bấm.

Với Adams, một hình cây biến đổi qua từng lượt sẽ giúp người học theo dõi Califieri dễ hơn việc phải so sánh hai hình nhỏ.

Với Lamport, nên giữ cách chia ba trạng thái hiện tại vì người học cần đối chiếu lá tạm, cha tạm và cây sau tách.

## 3. Thống nhất ý nghĩa của màu và mũi tên

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`.

Đề xuất dùng nhất quán các quy ước sau.

- Xanh đậm cho đường đang tìm và nút đang đọc.
- Xanh lá cho khóa khớp hoặc khóa mới chèn.
- Cam cho vị trí tràn và mốc đang được đưa lên.
- Xám nhạt cho phần cây không tham gia thao tác.
- Mũi tên đi xuống cho con trỏ đến cây con.
- Mũi tên ngang cho liên kết giữa các lá.
- Mũi tên đi lên có nhãn “chép” hoặc “chuyển” cho việc cập nhật cha.

Kết hợp màu với viền, nét và nhãn chữ để hình vẫn đọc được khi máy chiếu có độ tương phản thấp.

## 4. Biến trang cuối thành câu trả lời cho toàn bộ mạch

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-01`, `lec12-s03-13`.

Nên giữ bảng tính đúng hiện tại nhưng bổ sung một hình tổng kết ba trạng thái của cây giảng viên.

- Ban đầu có 12 khóa, năm lá, cao ba mức.
- Sau Adams có 13 khóa, sáu lá, cao ba mức.
- Sau Lamport có 14 khóa, bảy lá, cao ba mức.

Chỉ tô những nút thay đổi sau mỗi phép chèn.

Phía dưới hình, ghi ba câu ngắn.

> **Tìm một khóa:** Đi xuống một nhánh ở mỗi mức.
> **Tìm một khoảng:** Đi xuống một lần rồi đi ngang qua các lá.
> **Chèn một khóa:** Tách nút tràn và cập nhật các mốc phía trên.

Dòng cuối trả lời câu hỏi mở đầu.

> Mọi lá luôn cùng mức và mỗi nút thông thường đều có độ đầy tối thiểu. Vì vậy, khi dữ liệu tăng, chiều cao cây vẫn tăng chậm.

---

# VI. Kết luận và chấm điểm

Bản sau chỉnh sửa có một ví dụ xuyên suốt tốt, phần toán tương đối chặt chẽ và sơ đồ chèn đã dễ theo dõi hơn. Chuỗi Adams – Lamport tiếp tục là phần có giá trị sư phạm cao nhất.

Điểm còn hạn chế là sinh viên có thể lần theo hình và làm đúng phép tính nhưng chưa tự giải thích được đầy đủ vì sao phải tổ chức cây như vậy, vì sao phải chép hoặc chuyển một mốc, và vì sao chi phí đọc dữ liệu có các thành phần khác nhau.

**Nếu chỉ có thời gian sửa bốn việc, tôi đề xuất theo thứ tự sau.**

1. Minh họa tràn khối và ảnh hưởng đến mức phía trên ở `lec12-s03-01`.
2. Phóng to một nút, phân biệt khóa dữ liệu với mốc phân cách ở `lec12-s03-02`.
3. Ghép từng thuật toán tìm với hình đếm khối tương ứng ở `lec12-s03-06` đến `lec12-s03-08`.
4. Sửa nhánh gốc kiêm lá và minh họa một lần tăng chiều cao ở `lec12-s03-10`, `lec12-s03-13`.

So với lần trước, tôi tăng điểm cho khả năng hiểu trực quan thuật toán, trực quan hóa và chuyển từ lý thuyết sang thuật toán nhờ những cải thiện ở phần chèn. Các tiêu chí còn lại chưa có đủ thay đổi để tăng điểm. Ba tiêu chí bị ràng buộc bởi khả năng tự kể lại từ mặt trang đều chưa đạt điều kiện nhận điểm 9.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
