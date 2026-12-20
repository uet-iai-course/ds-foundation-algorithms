# Nhận xét của Codex: mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 14 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục có thứ tự và B+-Tree" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3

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
# Báo cáo đánh giá mạch 3 – Chỉ mục có thứ tự và B+-Tree

*Góc nhìn của sinh viên lần đầu học cấu trúc chỉ mục trên bộ nhớ ngoài.*

Báo cáo dựa trên 14 ảnh được cung cấp, từ `lec12-s03-00` đến `lec12-s03-13`, và đối chiếu công thức với `mach.md`. Tôi không truy cập được bản web. Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên phần đánh giá dựa trên trạng thái cuối của từng trang. Các lượt bấm được mô tả trong phần đề xuất là phương án trình bày mới.

# I. Kể lại như sinh viên

## 1. Ý đồ của phần này

Khi có rất nhiều bản ghi trên đĩa, em muốn tìm một bản ghi hoặc một khoảng bản ghi mà chỉ phải đọc vài khối. Khó khăn là khi chèn thêm dữ liệu, các khối chỉ mục có thể đầy, trong khi em vẫn muốn đường tìm ngắn.

Phần này đi từ chỉ mục nhiều mức đến B+-Tree, giải thích tại sao cây thấp, cách tìm một khóa và một khoảng khóa, rồi cách tách các nút khi chèn để cây vẫn cân bằng.

**Điều em chưa kể lại được:** Vì sao chỉ mục nhiều mức đang tìm được trong ba lần đọc lại chưa đủ tốt khi có thao tác chèn, và chính xác B+-Tree khắc phục điểm yếu nào của cấu trúc đó — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-02`).

## 2. Các phương pháp và thuật toán

### 2.1. Tìm nhị phân trên chỉ mục dày

`lec12-s03-01`

**Ý tưởng:** Tìm trên một chỉ mục đã sắp thứ tự thay vì tìm trực tiếp trong một triệu bản ghi.

Em thấy chỉ mục dày chiếm 10.000 khối và hình ghi cần 14 lần đọc.

Tuy nhiên, nếu chỉ nhìn trang này, em chưa kể được mỗi lần đọc khối nào, loại bỏ những khối nào, và vì sao cần 14 lần đọc — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.2. Chỉ mục thưa và chỉ mục nhiều mức

`lec12-s03-01`

**Ý tưởng:** Làm một chỉ mục nhỏ hơn để chỉ đường đến đúng khối của chỉ mục lớn hơn.

Em hiểu cách tìm mã 58583 như sau.

1. Nhìn vào bốn mốc của chỉ mục thưa.
2. Chọn mốc lớn nhất chưa vượt quá 58583, tức 45565.
3. Theo con trỏ của mốc này đến khối số 3.
4. Tìm thấy 58583 trong khối đó.

Nếu chỉ mục vẫn lớn, em tiếp tục đặt một tầng chỉ mục nhỏ hơn lên trên. Với một triệu bản ghi, em đi lần lượt qua ba tầng, mỗi tầng đọc một khối.

Cách này nhanh vì mỗi lần đọc cho em biết phải đi đến đâu ở tầng dưới. So với tìm nhị phân trên chỉ mục dày, số lần đọc trong hình giảm từ 14 xuống 3.

**Điều em chưa hiểu:** Khi một khối đầy, việc thêm một khối mới làm thay đổi các tầng phía trên như thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.3. Tổ chức chỉ mục bằng B+-Tree

`lec12-s03-02`, `lec12-s03-03`

**Ý tưởng:** Tổ chức các khối chỉ mục thành một cây nhiều nhánh, mọi đường từ gốc xuống lá đều dài bằng nhau.

Em đọc hình cây tên giảng viên như sau.

1. Gốc chứa Mozart, giúp em quyết định đi sang trái hay phải.
2. Nút phía dưới chứa các tên làm mốc để chia nhỏ khoảng cần tìm.
3. Các tên cần tìm nằm ở những lá phía dưới cùng.
4. Từ một tên ở lá, em có thể đi đến khối dữ liệu tương ứng.
5. Các lá còn nối với nhau từ trái sang phải.

Mỗi nút chỉ chiếm một khối. Một nút có thể dẫn đến nhiều nút con nên cây có thể chứa nhiều tên mà vẫn ít mức.

So với chỉ mục nhiều mức, B+-Tree quy định rõ mỗi nút được chứa bao nhiêu khóa hoặc bao nhiêu con, và mọi lá phải cùng mức.

**Điều em còn vướng:**

- Vì sao Mozart, Einstein và Gold xuất hiện cả ở nút trong lẫn ở lá, trong khi định nghĩa nói các khóa đôi một khác nhau — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).
- Vì sao một nút trong có ba con lại chỉ cần hai mốc, và mỗi mốc được lấy từ đâu — **không rút ra được đầy đủ từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).
- Hai loại mũi tên xuất phát từ lá có chức năng gì khác nhau thì em phải tự suy đoán từ hình (`lec12-s03-03`).

### 2.4. Tìm một khóa

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng:** Mỗi lần đọc một nút, chọn đúng nhánh còn có thể chứa khóa cần tìm.

Ví dụ tìm Katz.

1. Đọc gốc Mozart. Katz đứng trước Mozart nên đi sang trái.
2. Đọc nút Einstein, Gold. Katz đứng sau Gold nên đi theo nhánh ngoài cùng bên phải của nút này.
3. Đọc lá Gold, Katz, Kim và tìm thấy Katz.
4. Theo con trỏ của Katz đến khối dữ liệu số 3.

Nếu đến lá mà không có tên cần tìm thì báo không có.

Cách này đúng vì sau mỗi lần chọn nhánh, nếu khóa tồn tại thì nó vẫn nằm trong cây con vừa chọn. So với tìm nhị phân, mỗi lần đọc có thể chia vùng tìm kiếm thành nhiều phần hơn.

Em kể được ví dụ này khi ghép ba trang lại. Riêng trang thuật toán tìm lại minh họa một truy vấn khoảng.

### 2.5. Tìm một khoảng khóa

`lec12-s03-06`, `lec12-s03-08`

**Ý tưởng:** Tìm vị trí bắt đầu một lần, sau đó đọc tiếp các lá theo thứ tự.

Với yêu cầu lấy các tên từ El Said đến Kim, em làm như sau.

1. Từ gốc, tìm đến lá chứa El Said.
2. Bỏ qua Einstein và lấy El Said.
3. Theo mũi tên sang lá kế, lấy Gold, Katz và Kim.
4. Sang lá tiếp theo, gặp Mozart đã vượt quá Kim nên dừng.

Em thu được bốn tên. Cách này tận dụng việc các lá được xếp theo thứ tự và nối với nhau. Em không cần tìm lại từ gốc cho từng tên.

**Điều em chưa hiểu:**

- Nếu tên bắt đầu không tồn tại thì bắt đầu quét từ đâu — **không rút ra được từ trang chiếu** (`lec12-s03-06`).
- Vì sao đã gặp đúng Kim mà vẫn phải đọc thêm lá Mozart, trong khi các khóa được giả thiết khác nhau — **không rút ra được từ trang chiếu** (`lec12-s03-06`, `lec12-s03-08`).

### 2.6. Lấy bản ghi bằng chỉ mục phân cụm và không phân cụm

`lec12-s03-08`

**Ý tưởng:** Vị trí lưu các bản ghi trên đĩa ảnh hưởng đến chi phí lấy kết quả sau khi đã tìm được các khóa.

Em hiểu rằng nếu tệp dữ liệu được xếp theo khóa thì các bản ghi cần lấy có thể nằm gần nhau. Nếu tệp xếp theo thứ tự khác, các bản ghi có thể nằm rải rác.

Hai trường hợp có cùng kết quả tìm kiếm nhưng chi phí lấy dữ liệu khác nhau.

Tuy nhiên, em chưa hình dung bốn tên vừa tìm được sẽ dẫn đến những khối dữ liệu nào, cần đọc chúng theo thứ tự nào, và tại sao một trường hợp chỉ tính một lần chi phí định vị — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 2.7. Chèn khóa và tách lá

`lec12-s03-09`, `lec12-s03-10`

**Ý tưởng:** Khi một lá không còn chỗ, chia nó thành hai lá cùng mức rồi cập nhật chỉ đường ở nút cha.

Ví dụ chèn Adams.

1. Tìm đến lá đầu tiên, đang có Brandt, Califieri và Crick.
2. Đặt Adams vào đầu lá theo thứ tự tên.
3. Lá có bốn tên, vượt sức chứa ba tên.
4. Giữ Adams và Brandt ở lá cũ.
5. Đưa Califieri và Crick sang lá mới.
6. Chép Califieri lên cha để phân biệt hai lá.
7. Cha có bốn con, vẫn vừa chỗ nên dừng.

Các tên vẫn có thứ tự, các lá vẫn cùng mức và không lá nào bị quá đầy.

Khác với tìm kiếm, sau khi đi xuống đến lá, thao tác chèn có thể phải quay lên sửa nút cha.

### 2.8. Tách nút trong và tạo gốc mới

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`, `lec12-s03-13`

**Ý tưởng:** Nếu việc thêm một nhánh làm nút cha quá đầy, tiếp tục tách nút cha và đưa một mốc lên tầng trên.

Ví dụ chèn Lamport vào cây đã có Adams.

1. Tìm đến lá Gold, Katz, Kim.
2. Thêm Lamport vào cuối lá.
3. Tách thành hai lá Gold, Katz và Kim, Lamport.
4. Chép Kim lên cha, làm cha có năm con.
5. Chia năm con thành một nhóm ba và một nhóm hai.
6. Chuyển Gold lên gốc để phân cách hai nhóm.
7. Gốc trở thành Gold, Mozart.

Vậy đáp án câu hỏi là Gold. Kim được chép từ lá lên nút trong, còn Gold được chuyển từ nút trong lên gốc.

Nếu việc tách lan đến gốc thì tạo gốc mới có hai con. Khi đó mọi lá cùng xuống thêm một mức nên cây vẫn cân bằng.

**Điều em chưa giải thích được:**

- Vì sao khi tách lá phải **chép**, còn khi tách nút trong phải **chuyển** — **không rút ra được đầy đủ từ trang chiếu** (`lec12-s03-10`, `lec12-s03-12`).
- Cụ thể một cây trước và sau khi gốc bị tách trông như thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`).

## 3. Kể lại các công thức chính bằng lời

### 3.1. Số khối của chỉ mục nhiều mức

`lec12-s03-01`

- Một triệu là số bản ghi cần lập chỉ mục.
- Một trăm là số mục chứa được trong một khối chỉ mục.
- Mười nghìn là số khối chỉ mục dày cần có nếu mỗi bản ghi có một mục.
- Một trăm khối ở tầng tiếp theo dùng để chỉ đến mười nghìn khối phía dưới.
- Một khối trên cùng đủ để chỉ đến một trăm khối đó.

Em dùng kết quả này để biết cần đọc ba khối chỉ mục khi tìm một bản ghi.

Nguồn gốc chính xác của con số 14 và việc phép so sánh này đã tính khối dữ liệu hay chưa — **không rút ra được đầy đủ từ trang chiếu** (`lec12-s03-01`).

### 3.2. Sức chứa của các nút

`lec12-s03-02`, `lec12-s03-03`

Em hiểu \(n\) là số con nhiều nhất của một nút trong.

- \(n-1\) là số khóa tối đa của một lá.
- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu của một lá khác gốc, tức lấy một nửa sức chứa rồi làm tròn lên.
- \(\lceil n/2\rceil\) là số con tối thiểu của một nút trong khác gốc.
- Gốc có quy định riêng. Nếu gốc là lá thì có thể rỗng. Nếu gốc là nút trong thì phải có ít nhất hai con.

Với bậc 4, em kiểm tra được một lá thông thường phải có hai hoặc ba khóa, một nút trong có từ hai đến bốn con.

Em dùng những con số này để nhận biết khi nào nút bị đầy và sau khi tách thì các nút có hợp lệ hay không.

### 3.3. Khoảng khóa và quy tắc chọn con

`lec12-s03-02`, `lec12-s03-06`

Trong \(K_{j-1}\le v<K_j\):

- \(v\) là khóa em đang tìm.
- Hai chữ \(K\) là hai mốc giới hạn khoảng.
- \(P_j\) là con trỏ dẫn đến cây con phụ trách khoảng đó.
- Dấu bằng ở bên trái cho biết nếu khóa đúng bằng một mốc thì chọn khoảng bắt đầu tại mốc ấy.
- Âm vô cùng và dương vô cùng giúp diễn tả hai khoảng ngoài cùng.

Em dùng quy tắc này để quyết định đi theo con trỏ nào.

Ký hiệu \(p\) trong \(K_p\) chưa được định nghĩa rõ trên mặt trang — **không rút ra được từ trang chiếu** (`lec12-s03-06`).

### 3.4. Cận chiều cao

`lec12-s03-04`, `lec12-s03-05`

\[
h_i\le \left\lceil\log_{\lceil n/2\rceil}N\right\rceil
\]

- \(h_i\) là số mức của cây chỉ mục, tính cả gốc và lá.
- \(N\) là tổng số khóa ở các lá.
- \(\lceil n/2\rceil\) là số nhánh ít nhất của một nút trong khác gốc.
- Logarit giúp suy từ lượng khóa ra số mức.
- Làm tròn lên để nhận một giới hạn nguyên cho chiều cao.

Với 12 tên và bậc 4, công thức cho biết cây cao nhiều nhất bốn mức. Cây trong hình thực tế chỉ cao ba mức.

Với một triệu khóa và bậc 100, em được giới hạn bốn mức. Nhờ đó em biết ngay cả khi dữ liệu lớn thì đường tìm vẫn có thể rất ngắn.

### 3.5. Các bất đẳng thức trong chứng minh chiều cao

`lec12-s03-05`

Em hiểu chứng minh đang đếm xem một cây có chiều cao cho trước thì bắt buộc phải chứa ít nhất bao nhiêu khóa.

- \(\delta=\lceil n/2\rceil\) là số con tối thiểu của một nút trong thông thường.
- \(2\delta^{h_i-2}\) là số lá tối thiểu. Số 2 đến từ hai con của gốc. Các tầng còn lại mỗi lần nhân thêm ít nhất \(\delta\).
- Nhân tiếp với số khóa tối thiểu mỗi lá thì được số khóa tối thiểu của toàn cây.
- Bất đẳng thức nghiêm cho phép suy ngược từ số khóa sang giới hạn chiều cao.
- Nếu cây chỉ có một mức thì xét riêng.

Với bậc 3, trang cho biết có thể có bốn khóa mà cây cao ba mức, trong khi công thức chỉ cho hai mức.

Em theo được phép biến đổi, nhưng chưa nhìn thấy cây bốn khóa đó được tổ chức như thế nào — **không rút ra được trực tiếp từ trang chiếu** (`lec12-s03-05`).

### 3.6. Chi phí truy vấn điểm

`lec12-s03-07`

\[
(h_i+1)(t_S+t_T)
\]

- \(h_i-1\) là số nút trong phải đọc khi đi xuống.
- Thêm một lần đọc lá.
- Thêm một lần đọc khối dữ liệu chứa bản ghi.
- \(t_S+t_T\) là chi phí mà trang tính cho mỗi lần đọc một khối.

Đối với Katz, có ba khối chỉ mục và một khối dữ liệu. Mỗi lần đọc mất 4,1 mili giây nên tổng là 16,4 mili giây.

Đối với `takes`, cây cao bốn mức nên cần năm lần đọc, hết 20,5 mili giây.

**Chưa kể lại được:** Ý nghĩa vật lý riêng của \(t_S\), \(t_T\), nguồn gốc hai số 4 và 0,1, bảng `takes` là gì, và phương pháp nào cần chín lần đọc để có 36,9 mili giây — **không rút ra được từ trang chiếu** (`lec12-s03-07`).

### 3.7. Số khối chỉ mục khi tìm khoảng

`lec12-s03-08`

\[
h_i+
\left\lfloor\frac{m}{\lceil(n-1)/2\rceil}\right\rfloor+1
\]

Em hiểu đây là số khối chỉ mục đọc nhiều nhất.

- Phần đầu là đường từ gốc đến lá bắt đầu.
- \(m\) là số khóa khớp truy vấn.
- Mẫu số là số khóa tối thiểu trong một lá thông thường.
- Phép chia cho biết nhiều nhất có thể có bao nhiêu lá nằm hoàn toàn giữa khoảng quét. Làm tròn xuống vì phải đếm nguyên lá.
- Số một cuối cùng dành cho lá kết thúc.

Trong ví dụ, ba lá lần lượt đóng góp một, ba và không khóa. Tổng cộng có bốn khóa khớp.

Thực tế hình minh họa đọc năm khối chỉ mục, còn công thức bảo đảm không vượt quá sáu khối.

Em phân biệt được số khóa kết quả và số khối đọc, nhưng phải quay lại hình ở `lec12-s03-06` để biết các số một, ba, không đến từ đâu.

### 3.8. Chi phí lấy bản ghi sau khi tìm khoảng

`lec12-s03-08`

- Với \(t_S+b\,t_T\), \(b\) là số khối dữ liệu chứa các bản ghi khớp. Trang tính một lần chi phí \(t_S\) và \(b\) lần chi phí \(t_T\).
- Với \(m(t_S+t_T)\), trường hợp tốn kém nhất được tính như mỗi khóa khớp cần một lần đọc khối riêng.

Em dùng hai biểu thức để so sánh chi phí lấy cùng một tập kết quả khi dữ liệu có cách sắp xếp khác nhau.

Tại sao xếp theo khóa lại đủ để chỉ cần tính một lần \(t_S\), và làm sao biết \(b\) từ ví dụ bốn tên — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 3.9. Các công thức tách nút

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`, `lec12-s03-13`

Khi lá tràn, em chia \(n\) khóa thành hai nhóm.

- \(\lceil n/2\rceil\) là số khóa giữ ở lá cũ.
- \(\lceil(n-1)/2\rceil\) là số khóa sang lá mới.

Khi nút trong tràn, em chia \(n+1\) con thành hai nhóm.

- \(\lceil(n+1)/2\rceil\) là số con của nhóm đầu.
- \(\lceil n/2\rceil\) là số con của nhóm sau.
- Mốc ở vị trí \(\lceil(n+1)/2\rceil\) được chuyển lên cha.

Với bậc 4, bốn khóa lá chia thành hai và hai, còn năm con của nút trong chia thành ba và hai. Mốc thứ ba trong Califieri, Einstein, Gold, Kim là Gold.

Mốc mới \(K'\) chia khoảng cũ thành hai khoảng liền nhau. Khóa bằng mốc mới thuộc khoảng bên phải.

Cuối cùng, số khóa tăng từ 12 lên 13 rồi 14, nhưng cây vẫn cao ba mức. Chỉ khi phải tạo gốc mới thì mọi lá mới tăng thêm một mức.

---

# II. Đánh giá tổng thể

**Điểm mạnh nhất của mạch là ví dụ 12 tên giảng viên được sử dụng xuyên suốt từ tìm kiếm đến chèn. Điểm yếu nhất là sinh viên thường phải tự nối hình ở một trang với thuật toán và công thức ở những trang khác.**

Mạch hiện có đầy đủ các thành phần quan trọng của một bài giảng về B+-Tree. Có động cơ, định nghĩa, định lý, chứng minh, thuật toán, mô hình chi phí, ví dụ và câu hỏi kiểm tra.

Tuy nhiên, nếu là sinh viên lần đầu học, em có thể làm đúng bài tập thay số và chọn đúng đáp án Gold mà vẫn chưa giải thích được ba điều căn bản.

1. Vì sao cần một cấu trúc mới khi chỉ mục nhiều mức đã rất nhanh?
2. Vì sao các khóa ở nút trong và ở lá có vai trò khác nhau?
3. Vì sao số lần đọc đĩa lại được tính đúng như các công thức?

Đây là ba điểm nên sửa trước khi bổ sung thêm kiến thức.

## Những phần nên giữ

- **`lec12-s03-03`** — Cây 12 tên có kích thước vừa đủ để minh họa ba mức, nhiều nhánh, lá chưa đầy và lá đã đầy.
- **`lec12-s03-04`** — Đặt chiều cao thực tế cạnh cận trên giúp tránh đồng nhất hai đại lượng.
- **`lec12-s03-05`** — Phản ví dụ bậc 3 có giá trị sư phạm, cho thấy điều kiện của định lý có lý do.
- **`lec12-s03-09` đến `lec12-s03-12`** — Adams rồi Lamport tạo thành một chuỗi ví dụ tăng dần độ khó rất tốt.
- **`lec12-s03-11`** — Câu hỏi yêu cầu dự đoán trước khi xem lời giải. Các phương án nhiễu đều gắn với những nhầm lẫn có thể xảy ra.
- **`lec12-s03-13`** — Quay lại định nghĩa để kiểm tra tính đúng của phép chèn là cách kết thúc có cơ sở toán học.

# III. Những thay đổi nên ưu tiên

## Ưu tiên 1. Cho sinh viên thấy vấn đề trước khi giới thiệu định nghĩa B+-Tree

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-01`, `lec12-s03-02`.

### Vấn đề

Trang mở đầu đã nói ngay rằng cây luôn cân bằng. Trang tiếp theo cho thấy một cấu trúc tìm kiếm rất hiệu quả. Sau đó bài giảng chuyển sang một bảng các điều kiện của B+-Tree.

Sinh viên chưa chứng kiến tình huống khiến những điều kiện ấy trở nên cần thiết.

### Đề xuất

Dùng một câu hỏi xuyên suốt mạch.

> Một triệu bản ghi, chỉ cần vài lần đọc để tìm một tên. Nếu ngày mai có thêm một triệu bản ghi, làm sao vẫn giữ đường tìm ngắn?

Trên `lec12-s03-01`, sau ví dụ tìm 58583, bổ sung tình huống chèn ngay trên hình đang có.

**Hình đề xuất**

- Giữ khối số 3 đang chứa `45565 | 58583 | 76543`.
- Ghi rõ khối minh họa chứa tối đa ba bản ghi.
- Đưa thêm `60000` vào giữa 58583 và 76543.
- Hiện một ô thứ tư vượt khỏi khung khối, tô cam.
- Tách thành hai khối `[45565, 58583]` và `[60000, 76543]`.
- Hiện thêm mốc 60000 ở chỉ mục phía trên.
- Nếu khối chỉ mục phía trên cũng đầy, đánh dấu vị trí tràn tiếp theo.

Kết thúc bằng câu hỏi.

> Một khối đầy có thể làm khối phía trên đầy theo. Làm sao chỉ sửa những khối liên quan mà vẫn giữ mọi đường tìm ngắn như nhau?

Như vậy, khi sang `lec12-s03-02`, sinh viên đã có lý do để quan tâm đến giới hạn sức chứa, độ đầy tối thiểu và độ sâu của lá.

## Ưu tiên 2. Dạy cách đọc một nút trước khi dạy toàn bộ định nghĩa

**Trang liên quan:** `lec12-s03-02`, `lec12-s03-03`.

### Vấn đề

Bảng định nghĩa xuất hiện trước khi sinh viên nhìn thấy một nút B+-Tree cụ thể. Các khái niệm khóa, mốc, con, con trỏ, lá và độ sâu xuất hiện gần như đồng thời.

Đặc biệt, câu “khóa đôi một khác nhau” dễ gây bối rối khi ngay sau đó người học nhìn thấy Gold ở nhiều nơi.

### Đề xuất

Đưa hình cây lên trước bảng định nghĩa, hoặc chia trang định nghĩa thành hai bước.

**Hình đề xuất – phóng to nút Einstein, Gold**

Vẽ một nút ngang gồm năm ô xen kẽ.

\[
P_1\quad|\quad Einstein\quad|\quad P_2
\quad|\quad Gold\quad|\quad P_3
\]

Ba con trỏ đi xuống ba lá tương ứng.

- Nhánh trái dẫn đến Brandt, Califieri, Crick.
- Nhánh giữa dẫn đến Einstein, El Said.
- Nhánh phải dẫn đến Gold, Katz, Kim.

Ghi ngay dưới ba nhánh:

- Trước Einstein.
- Từ Einstein đến trước Gold.
- Từ Gold trở đi, trong phạm vi nút đang xét.

Tô cùng màu hai lần xuất hiện của Einstein, rồi làm tương tự với Gold. Ghi chú bên cạnh.

> Mốc trong nút cha chỉ đường đến một nhóm khóa. Khóa ở lá dẫn đến bản ghi.

Sau đó mới khái quát.

> Có ba khoảng thì cần hai mốc phân cách. Có \(p\) con thì cần \(p-1\) mốc.

Bổ sung vào định nghĩa rằng các **khóa dữ liệu ở lá** đôi một khác nhau, còn nút trong có thể chứa bản sao dùng làm mốc.

Đây là thay đổi có tác dụng lớn đối với cả phần tìm kiếm lẫn phần chèn.

## Ưu tiên 3. Tách rõ tìm một khóa và tìm một khoảng

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`.

### Vấn đề

Ở `lec12-s03-06`, phần chữ mô tả tìm một khóa và trả về một con trỏ. Hình lại minh họa việc lấy nhiều khóa trong một khoảng.

Sang `lec12-s03-07`, các số bước 1, 2, 3, 4 quay về hình Katz ở `lec12-s03-03`. Đến `lec12-s03-08`, ví dụ lại quay về hình khoảng ở `lec12-s03-06`.

Sinh viên phải nhớ hai thuật toán và hai hệ thống đánh số đan xen.

### Đề xuất

Tổ chức thành hai cặp trang liền nhau.

### Cặp A – Tìm Katz và tính chi phí

Dùng lại hình cây ở `lec12-s03-03`.

- Lượt 1 hiện yêu cầu tìm Katz.
- Lượt 2 tô gốc Mozart, hiện phép so sánh và bộ đếm **1 khối**.
- Lượt 3 tô nút Einstein, Gold, hiện bộ đếm **2 khối**.
- Lượt 4 tô lá Gold, Katz, Kim, hiện **3 khối chỉ mục**.
- Lượt 5 theo con trỏ đến khối dữ liệu, hiện **3 + 1 = 4 khối**.

Ở trang chi phí, giữ hình thu nhỏ bên trái và đặt phép tính bên phải.

\[
\underbrace{2}_{\text{nút trong}}
+\underbrace{1}_{\text{lá}}
+\underbrace{1}_{\text{dữ liệu}}
=4
\]

Sau khi sinh viên đã đếm được bốn khối, mới thay 2 bằng \(h_i-1\) để suy ra công thức tổng quát.

### Cặp B – Tìm khoảng và tính chi phí

Dùng hình ở `lec12-s03-06`, nhưng viết rõ thuật toán ngay cạnh hình.

1. Tìm vị trí đầu tiên có khóa không nhỏ hơn đầu trái.
2. Lấy các khóa còn nằm trong khoảng.
3. Hết lá thì sang lá kế.
4. Dừng khi vượt đầu phải hoặc hết danh sách lá.

Nên đổi khoảng minh họa thành **[El Said, Lamport]**, trên cây ban đầu chưa chứa Lamport.

Kết quả vẫn là El Said, Gold, Katz, Kim. Lá Mozart vẫn phải được đọc để phát hiện đã vượt đầu phải. Ví dụ này giải thích tự nhiên vì sao xuất hiện lá cuối có không khóa khớp.

Nếu muốn giữ khoảng [El Said, Kim], cần nói rõ đang minh họa cách quét đến khi gặp khóa lớn hơn đầu phải. Với giả thiết khóa duy nhất, có thể dừng sớm ngay khi gặp Kim và tiết kiệm một lần đọc.

## Ưu tiên 4. Biến công thức chi phí thành hình các khối được đọc

**Trang liên quan:** `lec12-s03-07`, `lec12-s03-08`.

### Vấn đề

Trang chi phí truy vấn khoảng hiện có hai bài toán khác nhau:

- Đếm số khối chỉ mục phải đọc.
- Tính thời gian lấy các bản ghi tương ứng.

Cả hai đều được trình bày chủ yếu bằng công thức. Sinh viên dễ cộng lẫn số khóa, số lá, số khối dữ liệu và thời gian.

### Đề xuất cho phần đếm khối chỉ mục

Trên `lec12-s03-08`, đặt hình ba lá ngay phía trên phép tính.

**Hình đề xuất**

- Lá đầu `[Einstein, El Said]`, tô một khóa khớp.
- Lá giữa `[Gold, Katz, Kim]`, tô ba khóa khớp.
- Lá cuối `[Mozart, Singh]`, không tô khóa nào.
- Dưới từng lá ghi lần lượt **1 kết quả**, **3 kết quả**, **0 kết quả**.
- Phía trên lá đầu vẽ thu nhỏ hai nút trong đã đọc.

Bên dưới hiện hai dòng độc lập.

\[
\text{Số khóa tìm được}=1+3+0=4
\]

\[
\text{Số khối chỉ mục đã đọc}=3+1+1=5
\]

Sau đó mới đặt câu hỏi.

> Nếu mỗi lá giữa chỉ chứa hai khóa, bốn kết quả có thể trải trên nhiều nhất bao nhiêu lá giữa?

Sinh viên sẽ tự tìm ra con số hai và hiểu nguồn gốc của phép chia làm tròn xuống.

Cuối cùng mới hiện cận sáu khối.

### Đề xuất cho phần lấy bản ghi

Tách phần bảng cuối `lec12-s03-08` thành một trang hình riêng nếu có thể.

**Hình đề xuất – cùng bốn kết quả, hai cách bố trí dữ liệu**

Phía trên giữ bốn tên El Said, Gold, Katz, Kim.

Phía dưới vẽ hai hàng khối dữ liệu.

- **Hàng phân cụm:** Hai khối liên tiếp, mỗi khối chứa hai bản ghi cần lấy.
- **Hàng không phân cụm:** Bốn bản ghi nằm trong bốn khối cách xa nhau, xen giữa là các khối không cần đọc.

Vẽ con trỏ từ từng tên đến bản ghi tương ứng. Dùng những số liệu đã xuất hiện ở trang trước, đồng thời ghi rõ giả thiết định vị mất 4 ms và truyền một khối mất 0,1 ms.

Trong mô hình đọc tuần tự hai khối liên tiếp:

\[
4+2\cdot0{,}1=4{,}2\text{ ms}.
\]

Nếu phải thực hiện bốn lần đọc rời rạc:

\[
4(4+0{,}1)=16{,}4\text{ ms}.
\]

Thông điệp sinh viên có thể tự rút ra là tìm được bốn khóa giống nhau nhưng vị trí của bốn bản ghi trên đĩa có thể làm thời gian lấy dữ liệu khác nhau gần bốn lần trong ví dụ này.

## Ưu tiên 5. Cho sinh viên tự đếm trước khi chứng minh cận chiều cao

**Trang liên quan:** `lec12-s03-04`, `lec12-s03-05`.

### Vấn đề

Định lý được phát biểu chính xác và phần chứng minh khá chặt chẽ. Tuy nhiên, trang chứng minh chuyển rất nhanh từ số con tối thiểu sang lũy thừa rồi đến logarit.

Sinh viên có thể theo từng dòng đại số mà chưa hiểu vì sao bài toán chiều cao lại được giải bằng cách đếm số khóa tối thiểu.

### Đề xuất

Đặt câu hỏi ngược trước khi đưa định lý.

> Muốn cây cao thật nhiều mức mà chỉ có ít khóa, ta nên làm các nút đầy nhất hay vơi nhất có thể?

**Hình đề xuất – cây bậc 4 ở độ đầy tối thiểu**

Vẽ ba cây nhỏ cạnh nhau, dùng ô vuông đơn giản thay cho tên giảng viên.

- Cây cao hai mức có hai lá, mỗi lá hai khóa, tổng ít nhất **4 khóa**.
- Cây cao ba mức có bốn lá, mỗi lá hai khóa, tổng ít nhất **8 khóa**.
- Cây cao bốn mức có tám lá, mỗi lá hai khóa, tổng ít nhất **16 khóa**.

Đặt 12 khóa của ví dụ vào giữa hai mốc 8 và 16.

> Chỉ có 12 khóa thì cây bậc 4 chưa thể cao bốn mức.

Sau đó quay lại cận tổng quát ở `lec12-s03-04`, giải thích rằng cận logarit trên trang cho kết quả bốn mức và có thể rộng hơn kết quả đếm chính xác.

Đến `lec12-s03-05`, dùng cùng hình để thay các con số bằng ký hiệu.

- Hai nhánh đầu tiên tạo ra hệ số 2.
- Mỗi tầng tiếp theo nhân số nhánh với ít nhất \(\delta\).
- Mỗi lá đóng góp tối thiểu một lượng khóa.
- Đảo chiều câu hỏi bằng logarit để tìm giới hạn số mức.

### Minh họa phản ví dụ bậc 3

Ở cuối `lec12-s03-05`, thay một phần công thức bằng hình cây sau.

- Gốc có mốc 3.
- Hai nút trong có mốc 2 và 4.
- Bốn lá lần lượt chứa `[1]`, `[2]`, `[3]`, `[4]`.

Ghi rõ mọi nút đều hợp lệ đối với bậc 3.

Sinh viên có thể tự đếm bốn khóa, ba mức và đối chiếu với kết quả hai mức do công thức dự đoán. Phản ví dụ sẽ trở thành một tình huống kiểm tra được bằng mắt.

---

# IV. Cải thiện phần thuật toán chèn

Đây là phần được tổ chức tốt nhất của mạch hiện tại. Nên giữ chuỗi Adams – Lamport và tập trung hoàn thiện ba điểm sau.

## 1. Giải thích bản chất của “chép” và “chuyển”

**Trang liên quan:** `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`.

### Vấn đề

Hiện tại sinh viên có thể thuộc hai quy tắc:

- Tách lá thì chép.
- Tách nút trong thì chuyển.

Nhưng rất dễ quên quy tắc nào áp dụng ở đâu nếu chưa hiểu vai trò của khóa.

### Hình đề xuất

Đặt hai trường hợp cạnh nhau trên `lec12-s03-10`.

**Bên trái – Tách lá**

\[
[Adams,\ Brandt,\ Califieri,\ Crick]
\]

Chia thành:

\[
[Adams,\ Brandt]\qquad[Califieri,\ Crick]
\]

Tô Califieri ở lá phải và vẽ thêm một bản sao Califieri ở cha.

Chú thích:

> Califieri vẫn là một khóa dữ liệu cần tìm được ở lá. Cha chỉ cần một bản sao để chỉ đường.

**Bên phải – Tách nút trong**

\[
[Califieri,\ Einstein,\ Gold,\ Kim]
\]

Vẽ đủ năm con trỏ, đánh số từ 1 đến 5. Chia ba con trái và hai con phải. Đưa Gold lên cha.

Chú thích:

> Gold đang phân cách hai nhóm con. Sau khi chia nhóm, vị trí phân cách ấy thuộc về cha.

Giữ một ô Gold nhỏ ở tầng lá phía dưới để sinh viên thấy khóa dữ liệu Gold vẫn tồn tại.

Đây là hình quan trọng nhất nên bổ sung cho phần chèn.

## 2. Làm cho sinh viên theo được từng bước của giải thuật tổng quát

**Trang liên quan:** `lec12-s03-10`.

### Vấn đề

Sơ đồ thuật toán có nhiều mũi tên quay lại, các điều kiện dừng nằm ở vị trí khác nhau. Phần chữ bên trái chỉ nêu hai thao tác tách.

Đặc biệt, công thức chọn khóa khi tách nút trong đang bị xuống dòng giữa biểu thức.

### Đề xuất

Chuyển sơ đồ thành một luồng chính từ trên xuống.

1. **Tìm lá và chèn theo thứ tự.**
2. **Lá còn vừa không?** Nếu vừa, dừng.
3. **Tách lá.** Nối lại các lá và chép mốc đầu lá phải lên cha.
4. **Cha còn vừa không?** Nếu vừa, dừng.
5. **Tách nút trong.** Chuyển mốc phân cách lên cha tiếp theo.
6. **Nếu nút vừa tách là gốc**, tạo gốc mới có hai con. Nếu còn cha, quay lại kiểm tra sức chứa của cha.

Cần thể hiện rõ trường hợp gốc ban đầu cũng là lá và bị tách.

Khi trình chiếu, dùng Adams để tô đường đi qua các bước 1–4. Dùng Lamport để tô tiếp bước 5. Sinh viên sẽ thấy các ví dụ chính là những lần chạy khác nhau của cùng một thuật toán.

## 3. Bổ sung một ví dụ thật sự làm cây cao lên

**Trang liên quan:** `lec12-s03-10`, `lec12-s03-12`, `lec12-s03-13`.

### Vấn đề

Cả hai ví dụ chèn đều kết thúc với chiều cao ba mức. Trường hợp duy nhất làm tăng chiều cao chỉ xuất hiện trong sơ đồ nhỏ và một dòng của bảng tính đúng.

Đây lại là trường hợp giải thích rõ nhất vì sao cây luôn cân bằng.

### Hình đề xuất

Dùng một cây bậc 4 nhỏ, tránh phải chèn thêm quá nhiều tên vào cây giảng viên.

**Trước khi chèn**

- Gốc đồng thời là lá.
- Gốc chứa `[10, 20, 30]`.
- Chiều cao bằng một.

**Chèn 25**

- Lá tạm có `[10, 20, 25, 30]`.
- Tách thành `[10, 20]` và `[25, 30]`.
- Tạo gốc mới chứa mốc 25.
- Chiều cao bằng hai.

Vẽ hai đường từ gốc mới đến hai lá, cùng chiều dài.

Đặt kết luận ngay dưới hình.

> Cây chỉ cao thêm khi tạo gốc mới. Gốc mới nằm phía trên toàn bộ cây cũ nên mọi lá cùng tăng một mức.

Sau đó trở lại `lec12-s03-13` để tổng kết cả hai trường hợp có và không tăng chiều cao.

---

# V. Góp ý về trình tự và thiết kế trực quan

## 1. Cân nhắc thay đổi thứ tự trình bày

Hiện tại sinh viên gặp định lý và hai trang chứng minh trước khi được học chính thức thuật toán tìm.

Đối với lần tiếp xúc đầu tiên, tôi đề xuất trình tự sau.

1. **Vì sao cần cây chỉ mục?** — `lec12-s03-00`, `lec12-s03-01`.
2. **Đọc một cây cụ thể như thế nào?** — `lec12-s03-03`.
3. **Những quy tắc nào làm nên B+-Tree?** — `lec12-s03-02`.
4. **Tìm Katz và đếm số khối** — phần tìm điểm của `lec12-s03-06`, `lec12-s03-07`.
5. **Vì sao số khối phải đọc lại ít?** — `lec12-s03-04`, `lec12-s03-05`.
6. **Tìm cả một khoảng và lấy dữ liệu** — phần tìm khoảng của `lec12-s03-06`, `lec12-s03-08`.
7. **Khi lá đầy thì làm gì?** — `lec12-s03-09`.
8. **Khi cha cũng đầy thì làm gì?** — `lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`.
9. **Tại sao sau khi chèn cây vẫn cân bằng?** — `lec12-s03-13`.

Ưu điểm của thứ tự này là sinh viên đã trực tiếp sử dụng chiều cao để tính chi phí trước khi được yêu cầu chứng minh cận chiều cao. Định lý lúc đó trả lời một câu hỏi vừa phát sinh.

## 2. Tăng diện tích dành cho hình cây

**Trang liên quan:** `lec12-s03-01`, `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`.

Trong ảnh 1600 × 900, nhiều nhãn trong hình chỉ cao khoảng 14–16 pixel, trong khi phần chữ chính lớn gần gấp đôi. Một số trang còn nhiều khoảng trắng ở phía trên và dưới.

Nên dành khoảng hai phần ba chiều rộng cho hình trên những trang giải thích thuật toán. Các trang có hai trạng thái trước và sau nên cân nhắc đặt hình chiếm toàn chiều rộng, phần chữ rút thành một hoặc hai câu phía trên.

Đặc biệt, ở `lec12-s03-09`, có thể dùng một hình duy nhất biến đổi qua từng lượt bấm để người học theo dõi được Adams đi vào đâu và Califieri đi lên đâu.

## 3. Quy ước màu sắc và kiểu mũi tên nhất quán

**Trang liên quan:** `lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-12`.

Hiện tại nhiều ý nghĩa khác nhau cùng được thể hiện bằng màu xanh đậm, viền đậm hoặc nền xám.

Đề xuất sử dụng một hệ thống xuyên suốt:

- **Xanh dương đậm** cho đường đang tìm và nút đang đọc.
- **Xanh lá** cho khóa khớp truy vấn hoặc khóa vừa được chèn.
- **Cam** cho nút bị tràn và mốc đang được đưa lên cha.
- **Xám nhạt** cho phần cây không tham gia thao tác.
- **Mũi tên liền đi xuống** cho con trỏ đến cây con.
- **Mũi tên ngang** cho liên kết giữa các lá.
- **Mũi tên nét đứt đi lên** cho thao tác chép hoặc chuyển mốc.

Kết hợp màu với viền và nhãn chữ để vẫn đọc được khi chiếu trên màn hình có độ tương phản thấp.

## 4. Đưa bất biến về đúng thời điểm

**Trang liên quan:** `lec12-s03-06`, `lec12-s03-07`.

Câu “\(v\), nếu có, nằm dưới nút đang xét” rất quan trọng đối với tính đúng của thuật toán tìm. Hiện câu này nằm gần cuối trang chi phí.

Nên chuyển sang trang tìm kiếm và minh họa ngay khi loại bỏ các nhánh.

Ví dụ với Katz, sau mỗi lần chọn nhánh, làm mờ toàn bộ vùng đã loại bỏ. Sinh viên nhìn thấy tập tên còn có thể chứa Katz thu nhỏ dần.

Khi đó bất biến là lời giải thích cho điều họ vừa quan sát.

## 5. Làm rõ mô hình chi phí và ví dụ `takes`

**Trang liên quan:** `lec12-s03-07`, `lec12-s03-08`.

Nên đặt một chú thích nhỏ cố định trên hai trang.

- \(t_S=4\) ms là thời gian định vị trong mô hình đang xét.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.
- Một lần đọc khối rời rạc mất \(4{,}1\) ms.
- Bộ đệm ban đầu rỗng.

Ví dụ `takes` cần ghi lại phương pháp đối chiếu và nguồn gốc của chín lần đọc. Nếu đây là kết quả từ mạch trước, chỉ cần nhắc lại tên phương pháp và giả thiết bằng một dòng.

Nếu không còn diện tích, nên giữ riêng ví dụ Katz để mạch 3 có thể tự đứng vững.

## 6. Đổi trang kết thúc thành một lần trả lời lại câu hỏi mở đầu

**Trang liên quan:** `lec12-s03-00`, `lec12-s03-13`.

Bảng tính đúng ở trang cuối nên giữ, nhưng có thể bổ sung một kết luận giúp sinh viên nhớ được toàn bộ mạch.

**Hình đề xuất**

Đặt ba cây thu nhỏ cạnh nhau.

- Ban đầu có 12 khóa, năm lá, cao ba mức.
- Sau Adams có 13 khóa, sáu lá, cao ba mức.
- Sau Lamport có 14 khóa, bảy lá, cao ba mức.

Tô phần thay đổi ở mỗi cây và ghi ba kết luận.

> Tìm một khóa bằng cách đi xuống đúng một nhánh ở mỗi mức.
> Tìm một khoảng bằng cách đi xuống một lần rồi đi ngang qua các lá.
> Chèn bằng cách tách những nút bị tràn và sửa các mốc phía trên.

Dòng cuối trả lời câu hỏi mở đầu.

> Các nút luôn có độ đầy tối thiểu và mọi lá luôn cùng mức. Vì vậy, khi dữ liệu tăng, chiều cao cây vẫn tăng chậm.

---

# VI. Đánh giá và chấm điểm

Mạch hiện tại có nền tảng toán học tốt và ví dụ chèn được lựa chọn có chủ đích. Sinh viên có thể theo được phần lớn thao tác cụ thể, nhất là chuỗi Adams – Lamport.

Điểm cần cải thiện nhất là khả năng **tự giải thích bằng lời sau khi chỉ nhìn trang chiếu**. Phần động cơ chuyển từ chỉ mục nhiều mức sang B+-Tree, ý nghĩa của mốc phân cách, sự khác nhau giữa chép và chuyển, cùng mô hình chi phí truy vấn khoảng vẫn phụ thuộc khá nhiều vào lời giảng.

Nếu chỉ có thời gian sửa ba việc, tôi sẽ ưu tiên minh họa tình huống tràn khối ở `lec12-s03-01`, phóng to cấu tạo một nút ở `lec12-s03-02` và ghép từng thuật toán tìm với chính hình đếm chi phí của nó ở `lec12-s03-06` đến `lec12-s03-08`.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
