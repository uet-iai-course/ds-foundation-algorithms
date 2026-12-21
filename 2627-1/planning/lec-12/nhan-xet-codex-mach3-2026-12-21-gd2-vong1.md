# Nhận xét của Codex: mạch 3 "Chỉ mục có thứ tự và B+-Tree", Bài 12 (2026-12-21)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-zz-codex-frozen.html` tại `c1bf9a0` cộng thay đổi chưa commit; 17 trang (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04, lec12-s03-04b, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach3-2026-12-21-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,8; Mạch dẫn dắt 8,4; Trực quan hóa 8,9; Liên kết ví dụ–toán 8,9; Cân bằng trực giác–chứng minh 9,3; Từ lý thuyết đến thuật toán 9,3. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục có thứ tự và B+-Tree" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 17 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-01, lec12-s03-01b, lec12-s03-03, lec12-s03-02, lec12-s03-04, lec12-s03-04b, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11, lec12-s03-12, lec12-s03-13, lec12-s03-14), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-01b). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét sau chỉnh sửa – Mạch 3. Chỉ mục có thứ tự và B+-Tree

Báo cáo dựa trên 17 ảnh đính kèm, đối chiếu công thức với `mach.md`, kiến thức đã học với `cac-mach-khac.md` và các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được [bản bài giảng trên web](https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-zz-codex-frozen.html#/3). Tệp `mach.md` không có dấu `⟨bấm k⟩`, nên tôi đánh giá trạng thái cuối của từng trang. Các lượt bấm mô tả trong báo cáo là phương án đề xuất.

# I. Kể lại như sinh viên

## 1. Ý đồ của phần này

Ở phần trước, em thấy tìm nhị phân trên 400 khối có thể mất 36,9 ms, tệp xếp theo mã cũng không giúp em tìm nhị phân theo tên, và bản ghi mới đưa vào khối tràn có thể bị bỏ sót. Em muốn có một cấu trúc giúp tìm đến đúng bản ghi bằng ít lần đọc, vẫn tìm được sau khi chèn thêm dữ liệu và có thể lấy cả một khoảng khóa. Phần này đi từ chỉ mục nhiều mức đến B+-Tree, giải thích chiều cao của cây, cách tìm kiếm, tính chi phí, chèn và kiểm tra lại đường tìm sau khi chèn.

Em đã thấy một ví dụ chèn khiến đường tìm cũ bỏ sót bản ghi. Tuy nhiên, vì sao việc sửa chỉ mục nhiều mức có thể làm tràn tiếp những mức phía trên, và B+-Tree giải quyết chính khó khăn đó như thế nào ngay trong ví dụ ban đầu — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-01b`, `lec12-s03-03`).

## 2. Các phương pháp và thuật toán

### 2.1. Tìm nhị phân trên chỉ mục dày

`lec12-s03-01`

**Ý tưởng.** Em đọc khối giữa của chỉ mục đã sắp xếp để loại khoảng một nửa số khối còn phải xét.

Dựa vào thuật toán đã học ở mạch 2, em sẽ làm như sau.

1. Xét toàn bộ mười nghìn khối chỉ mục.
2. Đọc khối ở giữa và so sánh khóa cần tìm với các khóa trong khối.
3. Nếu khóa nhỏ hơn vùng khóa của khối thì tìm tiếp bên trái. Nếu lớn hơn thì tìm tiếp bên phải.
4. Nếu khóa nằm trong vùng của khối thì kiểm tra ngay trong khối đó.
5. Lặp lại cho đến khi tìm được hoặc không còn nơi nào có thể chứa khóa.

Mỗi lần đọc giúp em loại được một phần lớn những khối chắc chắn không chứa kết quả. Trong trường hợp xấu nhất, em đọc 14 khối chỉ mục.

Khác với tìm nhị phân trên tệp dữ liệu ở phần trước, lần này em đang tìm trên một cấu trúc chỉ mục.

Một mục của chỉ mục dày chứa những gì, vì sao một triệu bản ghi tương ứng với một triệu mục và sau khi tìm được mục thì em đọc bản ghi bằng cách nào — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 2.2. Chỉ mục thưa và chỉ mục nhiều mức

`lec12-s03-01`

**Ý tưởng.** Em lưu một mốc đại diện cho mỗi khối bên dưới để biết cần đọc khối nào.

Ví dụ, khi tìm mã 58583, em làm như sau.

1. Xem bốn mốc 10101, 22222, 45565 và 76766.
2. Chọn 45565 vì đây là mốc lớn nhất chưa vượt quá 58583.
3. Theo con trỏ đến khối dữ liệu số 3.
4. Tìm thấy 58583 trong khối đó.

Cách làm đúng vì tệp được sắp theo mã. Khóa em cần tìm nằm sau mốc bắt đầu khối 3 và trước mốc bắt đầu khối 4.

Nếu chỉ mục vẫn chiếm nhiều khối, em có thể lập thêm một chỉ mục thưa phía trên nó. Khi tìm, em bắt đầu ở mức trên cùng, chọn một khối của mức tiếp theo rồi tiếp tục đi xuống.

Trong ví dụ một triệu bản ghi, em chỉ cần đọc ba khối chỉ mục.

So với tìm nhị phân, mỗi lần đọc bây giờ giúp em chọn giữa nhiều khối ở mức dưới, nên đường tìm ngắn hơn.

### 2.3. Chèn vào tệp có chỉ mục thưa

`lec12-s03-01b`

**Ý tưởng.** Khi khối đáng lẽ chứa bản ghi mới đã đầy, em có thể đưa bản ghi vào một khối tràn ở cuối tệp.

Em thử chèn giảng viên Verdi có mã 32222.

1. Mã này nằm giữa 22222 và 45565 nên thuộc phạm vi của khối 2.
2. Khối 2 đã đủ ba bản ghi.
3. Bản ghi mới được đưa vào khối tràn cuối tệp.
4. Bốn mục của chỉ mục thưa vẫn giữ nguyên.
5. Khi tìm lại 32222, em vẫn đi đến khối 2.
6. Trong khối 2 không có mã này nên em báo không tìm thấy, mặc dù bản ghi thực sự tồn tại.

Em hiểu rằng đường tìm cũ đã không bao quát hết dữ liệu sau khi chèn.

Điều này giống vấn đề khối tràn ở cuối mạch 2. Điểm mới là ngay cả khi có chỉ mục thưa, em vẫn có thể bỏ sót bản ghi nếu không cập nhật đường dẫn đến nó.

Cách cập nhật chỉ mục để tìm được bản ghi mới, khối nào của chính chỉ mục sẽ bị tràn và việc sửa đổi lan lên trên như thế nào — **không rút ra được từ trang chiếu** (`lec12-s03-01b`).

### 2.4. Tổ chức chỉ mục bằng B+-Tree

`lec12-s03-03`, `lec12-s03-02`

**Ý tưởng.** Em tổ chức các mốc chỉ đường thành một cây có nhiều nhánh, giữ tất cả các lá ở cùng độ sâu và nối các lá theo thứ tự khóa.

Em thấy cây được tổ chức như sau.

1. Gốc có mốc Mozart, chia các tên thành hai nhóm.
2. Nhóm trước Mozart đi đến nút có hai mốc Einstein và Gold.
3. Hai mốc này chia nhóm thành ba phần.
   - Trước Einstein.
   - Từ Einstein đến trước Gold.
   - Từ Gold đến trước Mozart.
4. Mỗi phần dẫn đến một lá chứa các tên tương ứng.
5. Các tên ở lá dẫn đến bản ghi trong tệp dữ liệu.
6. Các lá nối với nhau từ trái sang phải.

Em hiểu ba nhóm chỉ cần hai ranh giới. Mozart ở gốc cũng giới hạn những tên có thể đi vào nút Einstein, Gold.

Khác với chỉ mục thưa vừa học, em thấy cấu trúc này có quy định về số con, số khóa tối thiểu và tối đa, cùng mức của các lá. Những quy định đó giúp em giới hạn chiều dài đường tìm.

Em nhận ra trong hình, Einstein và Gold đều là tên đầu tiên của lá bên phải tương ứng. Việc đây có phải quy ước chọn mốc chung của bài hay chỉ là đặc điểm của ví dụ — **không rút ra được từ trang chiếu** (`lec12-s03-02`, `lec12-s03-03`).

### 2.5. Tìm một khóa trên B+-Tree

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

**Ý tưởng.** Ở mỗi nút, em chọn đúng một nhánh có thể chứa khóa cần tìm, rồi tiếp tục đến lá.

Khi tìm Katz, em làm như sau.

1. Đọc gốc Mozart. Katz đứng trước Mozart nên em đi sang trái.
2. Đọc nút Einstein, Gold. Katz đứng sau Gold nên em chọn nhánh thứ ba.
3. Đọc lá Gold, Katz, Kim và thấy Katz.
4. Theo con trỏ của Katz đến khối dữ liệu số 3.

Nếu đến lá mà không có tên cần tìm thì em báo không có.

Nếu tìm đúng tên Gold, em phải đi theo nhánh bắt đầu từ Gold. Em vẫn phải xuống lá vì ở đó mới có con trỏ đến bản ghi.

Cách làm đúng vì sau mỗi lần chọn nhánh, nếu khóa tồn tại thì nó vẫn thuộc phần cây em vừa chọn.

So với tìm nhị phân, mỗi bước có thể chia vùng tìm kiếm thành nhiều phần hơn. So với chỉ mục nhiều mức ở đầu bài, cây còn có quy tắc giữ các đường từ gốc đến lá dài bằng nhau.

### 2.6. Tìm một khoảng khóa

`lec12-s03-06`, `lec12-s03-08`

**Ý tưởng.** Em tìm đến nơi bắt đầu khoảng một lần, sau đó đi ngang qua những lá liên tiếp.

Với khoảng từ El Said đến Kim, em làm như sau.

1. Từ Mozart đi xuống nút Einstein, Gold.
2. Chọn lá Einstein, El Said.
3. Bỏ qua Einstein vì đứng trước đầu khoảng.
4. Lấy El Said.
5. Theo con trỏ sang lá kế tiếp, lấy Gold, Katz và Kim.
6. Sang lá Mozart, Singh, thấy Mozart đã vượt Kim nên dừng.

Em thu được bốn tên.

Cách làm đúng vì các tên ở lá có thứ tự, nên khi đã vượt đầu phải thì những tên phía sau cũng không thể thuộc khoảng.

Khác với tìm từng tên riêng biệt, em chỉ phải đi xuống từ gốc một lần.

Nếu đầu trái không tồn tại thì em có báo không có ngay như phần chữ bên trái hay tiếp tục tìm tên lớn hơn? Nếu đã lấy Kim và các khóa đôi một khác nhau, tại sao em vẫn cần đọc Mozart? Khi hết danh sách lá mà chưa gặp khóa vượt đầu phải thì xử lý thế nào? Những trường hợp này **không rút ra được từ trang chiếu** (`lec12-s03-06`).

### 2.7. Lấy bản ghi bằng chỉ mục phân cụm và không phân cụm

`lec12-s03-08`

**Ý tưởng.** Sau khi tìm được các khóa ở lá, em dùng địa chỉ của chúng để lấy bản ghi, và cách bố trí tệp quyết định chi phí đọc.

Với tệp được sắp theo khóa tìm kiếm, em có thể lấy các bản ghi của khoảng theo thứ tự của tệp.

Với tệp được sắp theo thứ tự khác, em phải lần theo địa chỉ của từng bản ghi.

Trong ví dụ hiện tại, em thấy các tên tương ứng với các khối sau.

- El Said ở khối 2.
- Gold cũng ở khối 2.
- Katz ở khối 3.
- Kim ở khối 4.

Như vậy, bốn bản ghi nằm trong ba khối dữ liệu khác nhau.

Em hiểu tại sao hai truy vấn cùng trả về bốn bản ghi vẫn có thể tốn thời gian khác nhau.

Việc em có phải đọc khối 2 hai lần hay không, và điều kiện nào cho phép trường hợp phân cụm chỉ cần định vị một lần — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 2.8. Chèn một khóa và tách lá

`lec12-s03-09`, `lec12-s03-10`

**Ý tưởng.** Khi lá vượt sức chứa, em chia nó thành hai lá cùng mức, nối lại danh sách lá và bổ sung đường dẫn đến lá mới.

Em chèn Adams như sau.

1. Tìm đến lá đầu chứa Brandt, Califieri và Crick.
2. Đặt Adams vào trước Brandt.
3. Lá có bốn tên trong khi chỉ được chứa ba tên.
4. Giữ Adams và Brandt ở lá cũ.
5. Đưa Califieri và Crick sang lá mới bên phải.
6. Nối lá cũ với lá mới, rồi nối lá mới với lá Einstein, El Said.
7. Chép Califieri lên cha và thêm con trỏ đến lá mới.
8. Cha có bốn con, vẫn vừa sức chứa nên dừng.

Califieri ở cha dùng để chỉ đường. Califieri ở lá vẫn cần được giữ lại để tìm bản ghi.

Nếu chèn vào lá còn chỗ, em chỉ cần thêm khóa theo đúng thứ tự rồi dừng.

So với cách đưa Verdi ra cuối tệp, sau khi tách lá em đã có đường dẫn đến cả hai phần của vùng khóa cũ.

### 2.9. Tách nút trong và tạo gốc mới

`lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`, `lec12-s03-13`

**Ý tưởng.** Nếu việc thêm một lá khiến nút cha cũng tràn, em chia các con của cha thành hai nhóm rồi chuyển mốc phân cách hai nhóm lên mức trên.

Em chèn Lamport vào cây đã có Adams.

1. Tìm đến lá Gold, Katz, Kim.
2. Thêm Lamport sau Kim.
3. Tách thành hai lá Gold, Katz và Kim, Lamport.
4. Chép Kim lên cha.
5. Cha có năm con, vượt sức chứa bốn con.
6. Chia năm con thành nhóm ba con và nhóm hai con.
7. Ba con đầu cần hai mốc Califieri và Einstein.
8. Hai con sau cần một mốc Kim.
9. Gold nằm giữa hai nhóm nên được chuyển lên gốc.
10. Gốc trở thành Gold, Mozart.

Vậy đáp án là **Gold**.

Em hiểu Kim được chép từ lá lên cha nên vẫn nằm ở lá. Gold rời nút trong cũ để lên gốc, còn bản thân khóa Gold ở lá vẫn được giữ nguyên.

Nếu nút vừa tách là gốc, em tạo gốc mới có hai con. Nếu chưa phải gốc, em tiếp tục đưa mốc lên cha và kiểm tra xem cha có tràn không.

Việc tách diễn ra ở cùng mức. Khi tạo gốc mới, mọi lá cùng tăng một mức, nên các lá vẫn có độ sâu bằng nhau.

Em kể được quy tắc tạo gốc mới từ lưu đồ. Một lần tạo gốc mới cụ thể với các khóa trước và sau khi chèn — **không rút ra được từ trang chiếu** (`lec12-s03-10`, `lec12-s03-13`).

### 2.10. Tìm lại sau khi chèn

`lec12-s03-14`

**Ý tưởng.** Em tìm lại một khóa cũ để kiểm tra xem các mốc mới có còn dẫn đến đúng bản ghi và đường tìm có dài thêm hay không.

Sau khi chèn Adams và Lamport, em tìm Katz.

1. Đọc gốc Gold, Mozart.
2. Katz nằm giữa Gold và Mozart nên chọn nhánh giữa.
3. Đọc nút Kim, rồi đi sang trái vì Katz đứng trước Kim.
4. Đọc lá Gold, Katz.
5. Theo con trỏ đến khối dữ liệu số 3.

Đường tìm đã thay đổi, nhưng em vẫn chỉ đọc ba khối chỉ mục và một khối dữ liệu.

Em hiểu thêm hai khóa không nhất thiết làm cây cao thêm.

Adams và Lamport được lưu trong những khối dữ liệu nào, và liệu các khối dữ liệu mới có cần cấp phát thêm hay không — **không rút ra được từ trang chiếu** (`lec12-s03-09`, `lec12-s03-12`, `lec12-s03-14`). Các hình cho em theo dõi việc cập nhật cây chỉ mục.

## 3. Kể lại các công thức chính

### 3.1. Số khối của chỉ mục nhiều mức

`lec12-s03-01`

Em thấy một triệu bản ghi, mỗi khối chỉ mục chứa 100 mục. Các con số trên hình cho phép em tính ngược lại.

- Một triệu mục chia cho 100 được 10.000 khối chỉ mục dày.
- Mỗi khối này có một mục đại diện ở mức trên, nên cần 100 khối.
- Mức tiếp theo cần một khối.

Vì mỗi mức chỉ đọc một khối nên tổng cộng đọc ba khối chỉ mục.

Với tìm nhị phân,

\[
\lfloor\log_2 10^4\rfloor+1=14.
\]

- \(10^4\) là số khối chỉ mục dày ban đầu.
- Cơ số 2 thể hiện việc chia đôi.
- Làm tròn xuống rồi cộng một cho số lần đọc tối đa, kể cả lần đọc khối cuối cùng.

Dãy 10.000, 5.000, …, 1 cho biết số khối còn phải xét trước từng lần đọc.

Em dùng kết quả để so sánh 14 lần đọc với ba lần đọc. Cả hai đều chưa tính khối dữ liệu.

Giả thiết một mục chỉ mục dày tương ứng với một bản ghi được suy đoán từ các con số, còn định nghĩa trực tiếp — **không rút ra được từ trang chiếu** (`lec12-s03-01`).

### 3.2. Bậc, sức chứa và chiều cao

`lec12-s03-03`, `lec12-s03-02`

- \(n\) là số con tối đa của nút trong.
- \(n-1\) là số khóa tối đa của lá.
- \(h_i\) là số mức từ gốc đến lá, tính cả gốc và lá.
- \(N\) là tổng số khóa ở các lá. Các mốc lặp lại ở nút trong không được cộng thêm.

Lá khác gốc phải chứa từ

\[
\left\lceil\frac{n-1}{2}\right\rceil
\quad\text{đến}\quad n-1
\]

khóa. Em hiểu là lá phải đầy ít nhất khoảng một nửa, với số khóa được làm tròn lên để có số nguyên.

Nút trong khác gốc phải có từ

\[
\left\lceil\frac n2\right\rceil
\quad\text{đến}\quad n
\]

con.

Gốc có thể là một lá chứa từ 0 đến \(n-1\) khóa. Nếu là nút trong, gốc phải có ít nhất hai con.

Với bậc 4, em kiểm tra được lá khác gốc có hai hoặc ba khóa, nút trong khác gốc có từ hai đến bốn con.

Em dùng bảng này để kiểm tra một cây có hợp lệ hay không và quyết định khi nào cần tách nút.

### 3.3. Khoảng khóa và quy tắc chọn con

`lec12-s03-02`, `lec12-s03-03`, `lec12-s03-06`

\[
K_{j-1}\le v<K_j,\qquad
K_0=-\infty,\quad K_p=+\infty.
\]

- \(v\) là khóa cần tìm.
- \(p\) là số con thực sự của nút.
- \(P_j\) là con trỏ thứ \(j\).
- \(K_{j-1}\) và \(K_j\) là hai mốc giới hạn phạm vi của nhánh đó.
- Hai giá trị vô cùng giúp viết chung quy tắc cho nhánh đầu và nhánh cuối.

Em chọn nhánh có mốc bên trái không vượt khóa cần tìm và mốc bên phải lớn hơn khóa cần tìm.

Dấu bằng ở bên trái cho em biết nếu khóa bằng một mốc, em phải đi sang phía phải của mốc ấy.

Ở nút Einstein, Gold, em còn phải nhớ mình đã đi vào nhánh trước Mozart ở mức trên. Vì thế, nhánh cuối của nút này chỉ chứa những tên từ Gold đến trước Mozart.

### 3.4. Cận chiều cao của B+-Tree

`lec12-s03-04`

\[
h_i\le
\left\lceil\log_{\lceil n/2\rceil}N\right\rceil,
\qquad n\ge4,\quad N\ge2.
\]

Em hiểu công thức này cho biết với số khóa đã biết, cây có thể cao nhiều nhất bao nhiêu mức.

- \(N\) là số khóa ở lá.
- \(\lceil n/2\rceil\) là số nhánh tối thiểu của nút trong khác gốc.
- Logarit giúp em suy ngược từ số khóa sang số mức.
- Làm tròn lên vì chiều cao phải là số nguyên.

Với 12 tên, bậc 4, công thức cho cận bốn mức. Cây đang xem có ba mức nên thỏa mãn cận.

Với một triệu khóa, bậc 100, công thức cho cận bốn mức.

Để biết có thể chỉ dùng ba mức hay không, em tính sức chứa lớn nhất.

\[
100^2\cdot99=990\,000<1\,000\,000.
\]

Gốc có nhiều nhất 100 con, mỗi con lại có nhiều nhất 100 lá, mỗi lá chứa nhiều nhất 99 khóa. Ba mức không đủ, mà cây cũng không thể cao hơn bốn mức, nên phải có đúng bốn mức.

Em thấy chỉ mục nhiều mức ở đầu bài dùng ba mức cho một triệu bản ghi, còn cây này cần bốn mức. Lý do nên đánh đổi thêm một mức đọc để dùng B+-Tree chưa được giải thích trực tiếp — **không rút ra được từ trang chiếu** (`lec12-s03-01`, `lec12-s03-04`).

### 3.5. Cây ít khóa nhất theo chiều cao

`lec12-s03-04b`

Với cây bậc 4,

\[
\delta=\lceil n/2\rceil=2,
\]

trong đó \(\delta\) là số con tối thiểu của một nút trong khác gốc.

\[
N_{\min}
=\underbrace{2}_{(1)}
\cdot\underbrace{2^{h_i-2}}_{(2)}
\cdot\underbrace{2}_{(3)}
=2^{h_i}.
\]

Em có thể nhìn hình để giải thích ba thừa số.

1. Gốc có ít nhất hai con.
2. Dưới mỗi con của gốc, mỗi mức tiếp theo làm số nhánh tối thiểu tăng gấp đôi.
3. Mỗi lá chứa ít nhất hai khóa.

Cây hai mức cần ít nhất bốn khóa. Cây ba mức cần ít nhất tám khóa. Cây bốn mức cần ít nhất 16 khóa.

Vì cây giảng viên chỉ có 12 khóa nên nó chưa thể cao đến bốn mức.

Em hiểu phép đếm này cho kết quả sát hơn cận logarit ở trang trước.

Dòng cuối

\[
N\ge2^{h_i}>2^{h_i-1}
\]

giúp em chuyển từ kết quả đếm cụ thể sang dạng bất đẳng thức sẽ được dùng trong chứng minh tổng quát.

### 3.6. Chứng minh cận chiều cao và phản ví dụ

`lec12-s03-05`

Em thay số hai trong ví dụ trước bằng số nhánh tối thiểu của cây bậc bất kỳ.

Với cây có ít nhất hai mức,

\[
N\ge
2\delta^{h_i-2}
\left\lceil\frac{n-1}{2}\right\rceil.
\]

- Số 2 là số con tối thiểu của gốc.
- Lũy thừa ở giữa đếm số lá tối thiểu dưới mỗi con của gốc.
- Thừa số cuối là số khóa tối thiểu trong mỗi lá.

Khi bậc ít nhất bằng bốn,

\[
2\left\lceil\frac{n-1}{2}\right\rceil>\delta.
\]

Em dùng điều này để suy ra

\[
N>\delta^{h_i-1}.
\]

Lấy logarit giúp em chuyển số mũ xuống, từ đó giới hạn được chiều cao của cây. Vì chiều cao là số nguyên nên em thu được cận làm tròn lên.

Nếu cây chỉ có một mức thì kiểm tra riêng bằng giả thiết có ít nhất hai khóa.

Với bậc 3, mỗi lá chỉ cần một khóa. Hình cho thấy bốn lá chứa tổng cộng bốn khóa nhưng cây có ba mức.

\[
3>\lceil\log_2 4\rceil=2.
\]

Em hiểu vì sao định lý phải loại bậc 3. Khi đó, bất đẳng thức nghiêm ngặt dùng trong chứng minh không còn đúng.

### 3.7. Chi phí truy vấn điểm

`lec12-s03-07`, `lec12-s03-14`

\[
T=(h_i+1)(t_S+t_T).
\]

Em đã học ở mạch 1 và 2 rằng \(t_S\) là thời gian định vị, \(t_T\) là thời gian truyền một khối.

Với bộ đệm ban đầu rỗng và mỗi khối được đọc rời,

- \(h_i-1\) lần đọc dành cho các nút trong.
- Một lần đọc dành cho lá.
- Một lần đọc dành cho khối chứa bản ghi.
- Mỗi lần mất \(4+0,1=4,1\) ms.

Tìm Katz cần hai nút trong, một lá và một khối dữ liệu.

\[
(2+1+1)\cdot4,1=16,4\ \mathrm{ms}.
\]

Với `takes`, nếu cây có bốn mức thì tổng cộng phải đọc năm khối.

\[
5\cdot4,1=20,5\ \mathrm{ms}.
\]

Em nhớ ở mạch trước, tìm nhị phân trên 400 khối cần tối đa chín lần đọc, tức 36,9 ms. Như vậy B+-Tree trong ví dụ này nhanh hơn tìm nhị phân nhưng vẫn vượt mức 10 ms đặt ra từ đầu bài.

Vì sao cây của `takes` có bốn mức, bậc của cây này là bao nhiêu — **không rút ra được từ trang chiếu** (`lec12-s03-07`).

### 3.8. Số khối chỉ mục khi tìm khoảng

`lec12-s03-06`, `lec12-s03-08`

\[
h_i+
\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor+1.
\]

Em hiểu đây là cận trên của số khối chỉ mục cần đọc.

- \(h_i\) là số khối để đi từ gốc đến lá đầu tiên.
- \(m\) là tổng số khóa khớp.
- \(\lceil(n-1)/2\rceil\) là số khóa tối thiểu trong mỗi lá khác gốc.
- Các lá nằm hoàn toàn giữa hai đầu khoảng chỉ chứa khóa khớp. Vì vậy em lấy số khóa khớp chia cho số khóa tối thiểu mỗi lá rồi làm tròn xuống để giới hạn số lá giữa.
- Cộng thêm một để dự phòng lá cuối.

Trong hình tìm từ El Said đến Kim, số khóa khớp là

\[
m=1+3+0=4.
\]

Số khối chỉ mục đọc theo hình là

\[
3+1+1=5.
\]

Ba khối để đến lá đầu, một khối cho lá giữa và một khối cho lá cuối.

Cận tổng quát cho phép tới

\[
3+\lfloor4/2\rfloor+1=6
\]

khối.

Em hiểu năm là số đọc theo lần chạy đang xem, còn sáu là giới hạn trên khi chỉ biết chiều cao, bậc cây và số khóa khớp.

### 3.9. Chi phí lấy bản ghi khi tìm khoảng

`lec12-s03-08`

Với chỉ mục phân cụm,

\[
T_{\text{dữ liệu}}=t_S+b\,t_T.
\]

Em hiểu \(b\) là số khối dữ liệu cần lấy. Công thức tính một lần định vị rồi truyền lần lượt các khối.

Với chỉ mục không phân cụm,

\[
T_{\text{dữ liệu}}\le m(t_S+t_T).
\]

Trong trường hợp mỗi bản ghi khớp phải đọc riêng một khối, em có tối đa \(m\) lần định vị và truyền.

Với ví dụ bốn tên,

\[
T_{(4)}\le4\cdot4,1=16,4\ \mathrm{ms}.
\]

Cộng với năm khối chỉ mục mà hình đã đọc,

\[
5\cdot4,1+T_{(4)}
\le20,5+16,4=36,9\ \mathrm{ms}.
\]

Em hiểu đây là cận thời gian của ví dụ theo đường quét trên hình.

Em thấy El Said và Gold cùng ở khối 2. Tuy nhiên, cách tận dụng thông tin này để tính chi phí sát hơn, và thời gian thực tế với các địa chỉ đã cho — **không rút ra được từ trang chiếu** (`lec12-s03-08`).

### 3.10. Công thức tách nút và kiểm tra tính đúng

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`, `lec12-s03-13`

Khi lá tràn, em chia \(n\) khóa thành hai nhóm.

- \(\lceil n/2\rceil\) khóa ở lá cũ.
- \(\lceil(n-1)/2\rceil\) khóa ở lá mới.

Khi nút trong tràn, em chia \(n+1\) con thành hai nhóm.

- \(\lceil(n+1)/2\rceil\) con ở nhóm đầu.
- \(\lceil n/2\rceil\) con ở nhóm sau.

Mốc ở vị trí \(\lceil(n+1)/2\rceil\) được chuyển lên cha.

Với bậc 4, bốn khóa ở lá chia thành hai và hai. Năm con của nút trong chia thành ba và hai.

Ở ví dụ Lamport,

\[
(3-1)+1+(2-1)=4.
\]

Em giải thích được từng số hạng.

- Ba con bên trái cần hai mốc.
- Một mốc Gold ngăn hai nhóm.
- Hai con bên phải cần một mốc.
- Tổng cộng vẫn đủ bốn mốc của cha tạm.

Trong biểu thức

\[
[K_{j-1},K'),\qquad[K',K_j),
\]

mốc mới \(K'\) chia khoảng cũ thành hai khoảng liền nhau. Khóa bằng mốc mới thuộc khoảng bên phải.

Em dùng các công thức này để kiểm tra hai nút sau tách có đủ số khóa hoặc số con và các khóa vẫn được dẫn đến đúng nhánh.

### 3.11. Chiều cao và chi phí sau hai lần chèn

`lec12-s03-14`

Sau khi thêm Adams và Lamport, số khóa tăng lên 14.

\[
\lceil\log_2 14\rceil=4,\qquad h_i=3\le4.
\]

Cận cho phép bốn mức, còn cây thực tế vẫn có ba mức.

\[
T_{\text{Katz}}=(3+1)(4+0,1)=16,4\ \mathrm{ms}.
\]

Em dùng kết quả để so sánh với lần tìm Katz trước khi chèn. Số lần đọc và thời gian đều giữ nguyên.

Công thức cuối cho em biết có thể dùng cận chiều cao để giới hạn số lần đọc khi tìm một khóa và lấy bản ghi tương ứng.

---

# II. Đối chiếu với nhận xét lần trước

## 1. Đánh giá chung

**Đây là một vòng chỉnh sửa có tiến bộ rõ rệt về cách dạy, đặc biệt ở phần cấu tạo cây, trực giác chiều cao và kết thúc mạch.**

Bản trước có 14 trang. Bản hiện tại có 17 trang, với ba trang mới.

- `lec12-s03-01b` minh họa chèn vào tệp có chỉ mục thưa.
- `lec12-s03-04b` minh họa các cây có số khóa tối thiểu.
- `lec12-s03-14` tìm lại Katz sau hai lần chèn.

Ngoài ra, việc đưa `lec12-s03-03` lên trước `lec12-s03-02` và bổ sung hình phóng to nút Einstein, Gold là một thay đổi quan trọng.

Trong năm ưu tiên lớn của nhận xét trước, hai ưu tiên đã được xử lý khá tốt, một ưu tiên được xử lý một phần và hai ưu tiên về tìm khoảng, chi phí lấy bản ghi vẫn còn nguyên phần lớn vấn đề.

## 2. Những đề xuất đã được thực hiện tốt

### 2.1. Cho xem cây cụ thể trước bảng định nghĩa

`lec12-s03-03`, `lec12-s03-02`

**Mức thực hiện rất tốt.**

Ở bản trước, sinh viên phải đọc bảng sức chứa và công thức khoảng khóa trước khi nhìn thấy cấu trúc một nút.

Bản hiện tại đã đảo thứ tự đúng như đề xuất.

Sinh viên bây giờ có thể nhìn thấy gốc, nút trong, lá và khối dữ liệu trước khi gặp các ký hiệu tổng quát. Khi đọc bảng định nghĩa, các em đã có một cây cụ thể để đối chiếu.

Nên giữ nguyên thay đổi này.

### 2.2. Phóng to nút Einstein, Gold

`lec12-s03-03`

**Mức thực hiện rất tốt, gần trọn vẹn đề xuất cũ.**

Hình mới có đủ năm ô xen kẽ

\[
P_1\mid\text{Einstein}\mid P_2
\mid\text{Gold}\mid P_3.
\]

Ba khoảng được ghi đúng ngay dưới hình. Đặc biệt, nhánh cuối đã có giới hạn Mozart do gốc đặt ra.

Nhãn “3 con, 2 mốc” và “2 con” giúp sinh viên nhận ra quan hệ giữa số mốc và số con.

Đây là cải tiến có giá trị vì nó phục vụ đồng thời ba nội dung về sau.

- Quy tắc chọn nhánh.
- Giải thích sức chứa của nút.
- Giải thích vì sao Gold phải chuyển lên gốc sau khi chèn Lamport.

Phần còn thiếu là phát biểu trực tiếp quy tắc tổng quát \(p\) con cần \(p-1\) mốc và kiểm tra trường hợp tìm đúng bằng mốc.

### 2.3. Minh họa cây có 4, 8, 16 khóa

`lec12-s03-04b`

**Mức thực hiện rất tốt về nội dung, khá về vị trí trong mạch.**

Đây là trang mới có giá trị sư phạm lớn nhất.

Hình đã thực hiện gần đầy đủ phương án được đề nghị trước đó.

- Ba cây có số mức tăng dần.
- Các lá đặt cùng hàng.
- Mỗi lá có hai ô khóa.
- Mũi tên “gấp đôi” nối các cây.
- Ba thừa số của công thức được đánh số tương ứng với hình.
- Dùng 12 khóa để loại trừ trường hợp bốn mức.

Lần đầu tiên trong mạch, sinh viên có thể tự đếm để tìm ra một giới hạn chiều cao mà chưa cần thao tác với logarit.

Hạn chế là trang này vẫn xuất hiện sau định lý ở `lec12-s03-04`. Sinh viên đã gặp kết quả tổng quát trước khi phát hiện quy luật bằng hình.

### 2.4. Tìm lại Katz sau hai lần chèn

`lec12-s03-14`

**Mức thực hiện rất tốt.**

Đây là thay đổi làm cho mạch có một kết thúc rõ ràng hơn hẳn.

Trang cuối đã sử dụng lại đúng những thành phần cần thiết.

- Cây sau khi chèn đủ 14 khóa.
- Gốc Gold, Mozart.
- Hai lá mới được đánh dấu.
- Đường tìm Katz đi qua nút Kim.
- Khối dữ liệu số 3.
- Chi phí vẫn là 16,4 ms.
- Đối chiếu với cận chiều cao.

Sinh viên có thể kiểm tra bằng mắt rằng việc tách nút làm thay đổi đường đi nhưng chưa làm tăng số mức.

Điểm còn thiếu là đặt đường tìm cũ và mới cạnh nhau, đồng thời kiểm tra lại một truy vấn khoảng.

## 3. Những đề xuất đã được thực hiện một phần

### 3.1. Cho sinh viên chứng kiến vấn đề khi chèn

`lec12-s03-01`, `lec12-s03-01b`

**Mức thực hiện khá về tình huống, còn thiếu về cơ chế.**

Việc dùng lại mã 32222 rất hợp lý. Sinh viên đã gặp mã này ở `lec12-s02-05b` và `lec12-s02-07`, nên hiểu ngay bối cảnh.

Trang mới cũng thể hiện rõ mục chỉ đường, khối 2 đầy, bản ghi Verdi ở cuối tệp và đường tìm bị thiếu.

Tuy nhiên, đề xuất cũ muốn sinh viên chứng kiến một lần chèn làm thay đổi cả hai mức. Trang mới chỉ minh họa tình huống giữ nguyên chỉ mục rồi tìm không thấy.

Câu hỏi ở `lec12-s03-01` nói về **khối chỉ mục đầy**, trong khi `lec12-s03-01b` cho thấy **khối dữ liệu đầy**.

Hai tình huống có liên quan nhưng còn thiếu bước nối quan trọng. Đây là hạn chế lớn nhất còn lại ở phần mở đầu.

### 3.2. Giải thích vì sao ba con chỉ cần hai mốc

`lec12-s03-01`, `lec12-s03-03`

**Mức thực hiện khá tốt.**

Hình phóng to đã giúp sinh viên quan sát được sự khác nhau giữa ba con trỏ và hai mốc.

Tuy nhiên, trang chưa giải thích vì sao chỉ mục thưa ở trang trước cần một mục cho mỗi khối, còn nút B+-Tree lại dùng ít hơn một mốc so với số con.

Chỉ cần thêm một hình ba khoảng liên tiếp hoặc một câu về hai ranh giới là có thể hoàn thiện điểm này.

### 3.3. Đếm trước khi chứng minh

`lec12-s03-04`, `lec12-s03-04b`, `lec12-s03-05`

**Mức thực hiện tốt một phần.**

Sinh viên nay được đếm trước khi đọc chứng minh tổng quát. Đây là một cải tiến thực chất.

Tuy vậy, trình tự hiện tại vẫn là định lý, ví dụ đếm, chứng minh. Đề xuất lần trước hướng đến trình tự quan sát, phát hiện quy luật, phát biểu định lý, chứng minh.

Có thể đạt mục tiêu này bằng cách chuyển vị trí trang và sửa nhẹ nội dung.

### 3.4. Kết thúc bằng việc kiểm tra lại truy vấn

`lec12-s03-14`

**Mức thực hiện tốt đối với truy vấn điểm.**

Đề xuất tìm lại Katz đã được thực hiện.

Đề xuất tìm lại cùng một khoảng sau khi chèn chưa được thực hiện. Vì thế, sinh viên đã kiểm tra được việc cập nhật mốc ở nút trong, nhưng chưa trực tiếp kiểm tra việc nối lại các lá.

## 4. Những điểm tốt từ bản trước đã được giữ lại

Các chi tiết sau đã có ở bản trước và tiếp tục hoạt động tốt.

- `lec12-s03-01` phân biệt ba lần đọc chỉ mục với lần đọc dữ liệu.
- `lec12-s03-03` đánh số bốn lần đọc khi tìm Katz.
- `lec12-s03-04` dùng sức chứa tối đa để chứng minh một triệu khóa cần đúng bốn mức.
- `lec12-s03-05` có phản ví dụ bậc 3 đủ cạnh và liên kết lá.
- `lec12-s03-08` có biểu thức chi phí đầy đủ và địa chỉ của bốn bản ghi.
- `lec12-s03-09` phân biệt Califieri dùng để chỉ đường với Califieri trỏ bản ghi.
- `lec12-s03-10` có lưu đồ phân biệt chép, chuyển, nối lá và tạo gốc mới.
- `lec12-s03-11` cho sinh viên dự đoán trước khi xem lời giải.
- `lec12-s03-12` giải thích Gold bằng số mốc cần thiết trong từng nhóm con.

Cần phân biệt những điểm mạnh được giữ lại này với những thay đổi mới của vòng chỉnh sửa hiện tại.

## 5. Những đề xuất chưa được thực hiện đáng kể

### Động cơ và định nghĩa

- `lec12-s03-00` vẫn hứa tìm một khoảng bằng vài lần đọc mà chưa nêu sự phụ thuộc vào số kết quả.
- `lec12-s03-01` chưa định nghĩa chỉ mục dày hoặc minh họa một lần tìm nhị phân cụ thể trên nó.
- `lec12-s03-01`, `lec12-s03-04` chưa đối chiếu trực tiếp ba mức với bốn mức cho một triệu khóa.
- `lec12-s03-02` chưa phát biểu đầy đủ thứ tự khóa và liên kết lá.

### Tìm kiếm và chi phí

- `lec12-s03-06` vẫn ghép phần chữ tìm điểm với hình tìm khoảng.
- `lec12-s03-06` vẫn sử dụng khoảng có cả hai đầu mút tồn tại.
- `lec12-s03-07` vẫn đặt bất biến tìm kiếm sau bảng chi phí.
- `lec12-s03-07` chưa giải thích nguồn gốc chiều cao của cây `takes`.
- `lec12-s03-08` chưa đặt hình quét lá cạnh phép đếm.
- `lec12-s03-08` chưa khai thác hai bản ghi dùng chung khối và chưa minh họa hai cách bố trí dữ liệu.

### Phép chèn và tính đúng

- `lec12-s03-09` chưa có trạng thái lá Adams tạm thời chứa bốn khóa.
- `lec12-s03-09`, `lec12-s03-10` chưa làm nổi việc sửa hai liên kết lá.
- `lec12-s03-10`, `lec12-s03-13` chưa có ví dụ cụ thể tạo gốc mới trong mạch này.
- `lec12-s03-12` chưa sửa điểm xuất phát của mũi tên “rời nút trong”.
- `lec12-s03-13` vẫn thiếu đơn vị khóa và con trong bảng tính đúng, chưa kiểm tra thứ tự, liên kết lá và sự kết thúc.

---

# III. Những điểm cần sửa trước hết

## Ưu tiên 1. Hoàn thành tình huống mở đầu bằng một lần tràn lan lên mức trên

`lec12-s03-00`, `lec12-s03-01`, `lec12-s03-01b`

Đây là vấn đề quan trọng nhất còn lại về ý đồ của mạch.

### 1.1. Phân biệt một cách cập nhật sai với khó khăn thực sự của chỉ mục nhiều mức

Trang `lec12-s03-01b` hiện cho sinh viên thấy một chỉ mục không tìm được bản ghi mới vì không có đường dẫn đến khối tràn.

Kết luận đó đúng với hình đang xét. Tuy nhiên, sinh viên có thể hỏi rất hợp lý.

> Em chỉ cần nối khối 2 với khối tràn hoặc bổ sung một mục chỉ đường. Vì sao phải học cả B+-Tree?

Một chỉ mục thưa hoàn toàn có thể được duy trì đúng khi chèn. Người thiết kế có thể dùng chuỗi khối tràn, tổ chức lại tệp hoặc tách khối và cập nhật chỉ mục.

Khó khăn cần được minh họa là chi phí duy trì cấu trúc và sự lan truyền của thay đổi.

Nên giữ toàn bộ ví dụ Verdi rồi bổ sung một phương án sửa ngay trên cùng trang.

### 1.2. Hình đề xuất dùng chính mã 32222

**Lượt 1 – Giữ hình hiện tại**

Đường tìm dừng ở khối 2 và bỏ sót Verdi.

Đặt nhãn cho tình huống này là “Giữ nguyên đường dẫn cũ”.

**Lượt 2 – Chèn đúng thứ tự**

Phóng to khối 2 và cho xuất hiện trạng thái tạm thời

\[
[22222,\ \boxed{32222},\ 32343,\ 33456].
\]

Khung có ba chỗ, ô thứ tư vượt ra ngoài. Ghi “4 bản ghi, 3 chỗ”.

**Lượt 3 – Tách khối dữ liệu**

Chia thành hai khối

\[
[22222,32222]
\qquad
[32343,33456].
\]

Gọi khối thứ hai là khối \(2'\). Vẽ nó ở giữa khối 2 và khối 3 theo thứ tự khóa, không cần ngụ ý địa chỉ vật lý của nó cũng nằm giữa hai khối đó.

Đặt câu hỏi.

> Bây giờ tìm 33456 bằng chỉ mục cũ thì chuyện gì xảy ra?

Sinh viên sẽ nhận thấy khóa 33456 đã chuyển sang khối mới, nhưng đường dẫn cũ vẫn đưa về khối 2.

Đây là một tình huống rất đáng giá. Ngay cả bản ghi cũ cũng có thể bị bỏ sót sau khi tổ chức lại dữ liệu.

**Lượt 4 – Cập nhật chỉ mục**

Thêm mục \((32343,2')\) vào giữa hai mục \((22222,2)\) và \((45565,3)\).

Giả sử khối chỉ mục trên cùng chỉ chứa tối đa bốn mục. Bây giờ nó có năm mục.

Vẽ mục thứ năm vượt khỏi khung và ghi “5 mục, 4 chỗ”.

Kết thúc bằng câu hỏi.

> Tách khối dưới làm khối trên cũng tràn. Nếu tiếp tục tách, làm thế nào để mọi đường tìm vẫn ngắn bằng nhau?

Câu hỏi này dẫn thẳng sang quy tắc tách nút trong B+-Tree.

### 1.3. Làm rõ chỉ mục dày và chỉ mục thưa

`lec12-s03-01`

Hiện tại hình một triệu bản ghi và hình bốn khối giảng viên được đặt cạnh nhau, nhưng hai hình đang minh họa hai tầng trừu tượng khác nhau.

Nên bổ sung hai dòng định nghĩa.

- **Chỉ mục dày** trong ví dụ này lưu một cặp khóa và địa chỉ cho mỗi bản ghi.
- **Chỉ mục thưa** lưu một cặp mốc và địa chỉ cho mỗi khối của mức dưới đã sắp xếp.

Hình đề xuất gồm một khối dữ liệu chứa ba bản ghi, phía trên có ba mục chỉ mục dày và một mục chỉ mục thưa đặt ở hai hàng riêng.

Tô cùng màu các khóa tương ứng và vẽ con trỏ.

Sau đó mới thu nhỏ hình để chuyển sang ví dụ một triệu bản ghi.

Việc minh họa lại tìm nhị phân có thể gọn hơn đề xuất lần trước vì `lec12-s02-05b` đã dạy đầy đủ thuật toán. Chỉ cần một khối giữa, một lần so sánh và một nửa dãy bị làm mờ để cho thấy thuật toán cũ đang được áp dụng trên chỉ mục.

### 1.4. Sửa lời hứa ở trang mở đầu

`lec12-s03-00`

Cụm “tìm một khóa hay một khoảng bằng vài lần đọc” dễ tạo kỳ vọng rằng truy vấn khoảng luôn rẻ.

Trong trường hợp khoảng chứa phần lớn bảng, số lá và khối dữ liệu phải đọc có thể rất lớn.

Đề nghị thay bằng đoạn sau.

> Khi chèn thêm dữ liệu, việc tách một khối có thể làm mức trên cũng tràn. B+-Tree tách nút để giữ cây cân bằng, tìm một khóa bằng ít lần đọc và tìm một khoảng bằng cách đi xuống một lần rồi quét các lá liên tiếp.

Đoạn này dự báo được cả ba thao tác trọng tâm của mạch.

---

## Ưu tiên 2. Tách thuật toán tìm điểm khỏi thuật toán tìm khoảng

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`, `lec12-s03-08`

Đây là vấn đề quan trọng nhất còn lại đối với khả năng tự thực hiện thuật toán.

### 2.1. Phần chữ và hình ở trang tìm kiếm đang trả lời hai câu hỏi khác nhau

`lec12-s03-06`

Bên trái kết thúc bằng câu “Tới lá: trả con trỏ, hoặc báo không có”.

Bên phải lại thực hiện truy vấn khoảng, bỏ khóa đầu, lấy nhiều khóa, theo liên kết lá và gặp khóa vượt giới hạn thì dừng.

Một sinh viên làm đúng từng câu bên trái vẫn chưa thể thực hiện đầy đủ thuật toán bên phải.

Đặc biệt, nếu đầu trái của khoảng không tồn tại, câu “báo không có” có thể dẫn đến một thuật toán sai.

**Đây là điểm cần sửa về nội dung thuật toán, ngoài vấn đề bố cục.**

### 2.2. Đặt thuật toán tìm điểm cạnh đường tìm Katz

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-07`

Chuyển phần chọn con và trả con trỏ của `lec12-s03-06` về cạnh hình Katz.

Cho hiện lần lượt bốn bước.

1. Mozart, chọn trái.
2. Einstein và Gold, chọn phải.
3. Lá Gold, Katz, Kim, tìm thấy Katz.
4. Khối dữ liệu số 3, lấy bản ghi.

Sau mỗi bước cập nhật bộ đếm ở góc hình.

\[
1\longrightarrow2\longrightarrow3
\longrightarrow3+1.
\]

Đặt bất biến hiện ở cuối `lec12-s03-07` ngay dưới hình.

> Sau mỗi lần chọn nhánh, nếu Katz tồn tại thì nó vẫn nằm trong cây con vừa chọn.

Khi chuyển sang tính chi phí, giữ lại bốn ô đã đọc theo hàng ngang. Đặt từng số hạng dưới đúng nhóm ô tương ứng.

\[
\underbrace{h_i-1}_{\text{nút trong}}
+\underbrace{1}_{\text{lá}}
+\underbrace{1}_{\text{dữ liệu}}
=h_i+1.
\]

Sinh viên sẽ có lý do cụ thể để quan tâm đến chiều cao trước khi bước vào phần định lý.

### 2.3. Viết đầy đủ thuật toán tìm khoảng

`lec12-s03-06`

Nên dành phần chữ bên trái cho các bước thực sự xuất hiện trong hình.

1. Tìm lá có thể chứa đầu trái của khoảng.
2. Bỏ qua các khóa nhỏ hơn đầu trái.
3. Lấy lần lượt các khóa chưa vượt đầu phải.
4. Hết lá thì theo con trỏ sang lá kế tiếp.
5. Dừng khi gặp khóa vượt đầu phải hoặc hết danh sách lá.

Nếu lá đầu chưa có khóa đủ lớn thì tiếp tục sang lá kế.

Đặt một câu ghi nhớ dưới hình.

> Đi xuống từ gốc một lần. Sau đó chỉ đi ngang theo các lá.

Làm mờ cạnh từ nút Einstein, Gold đến lá Gold, Katz, Kim sau khi đã tìm được lá đầu. Cạnh này hiện vẫn khá nổi, có thể khiến sinh viên tưởng rằng thuật toán quay lên cha để tìm lá tiếp theo.

### 2.4. Nên đổi khoảng thành [Eklund, Lamport]

`lec12-s03-06`, `lec12-s03-08`, `lec12-s03-12`, `lec12-s03-14`

Đề xuất này của lần trước vẫn rất đáng thực hiện.

Trước khi chèn Lamport, Eklund và Lamport đều chưa có trong cây.

Quá trình tìm diễn ra như sau.

- Eklund nằm sau Einstein và trước El Said. Tới lá Einstein, El Said, bỏ Einstein và bắt đầu lấy El Said.
- Sang lá Gold, Katz, Kim, lấy cả ba tên.
- Sang lá Mozart, Singh, thấy Mozart đã vượt Lamport nên dừng.

Kết quả vẫn là El Said, Gold, Katz và Kim.

Toàn bộ số liệu hiện có ở `lec12-s03-08` được giữ nguyên.

Thay đổi này giải quyết đồng thời ba vấn đề.

- Sinh viên học được cách tìm khi đầu trái không tồn tại.
- Việc đọc thêm lá chứa Mozart có lý do rõ ràng.
- Lamport trở thành một phần của câu chuyện trước khi xuất hiện ở bài toán chèn.

Nếu giữ nguyên khoảng [El Said, Kim], cần ghi rõ hình chọn quy tắc quét đến khóa đầu tiên vượt đầu phải.

Với giả thiết khóa đôi một khác nhau, một cách cài đặt khác có thể dừng ngay sau khi lấy Kim. Khi ấy chỉ đọc bốn khối chỉ mục. Phép đếm năm khối hiện tại vẫn đúng với quy tắc quét được minh họa.

---

## Ưu tiên 3. Làm rõ số khóa, số khối và số lần đọc trong truy vấn khoảng

`lec12-s03-08`

Đây vẫn là trang khó tự học nhất của mạch.

Trang có nhiều công thức đúng, nhưng yêu cầu sinh viên nhớ lại cây ở hai trang trước, đọc các dấu ngoặc đánh số, nhận ra địa chỉ dữ liệu rồi phân biệt nhiều loại cận.

### 3.1. Đặt bốn đại lượng cạnh hình

Trong ví dụ hiện tại có bốn con số dễ nhầm lẫn.

- **4** khóa khớp.
- **5** khối chỉ mục đọc theo hình.
- **6** khối chỉ mục theo cận trên.
- **3** khối dữ liệu khác nhau chứa bốn bản ghi.

Nên biến việc phân biệt bốn đại lượng này thành nhiệm vụ chính của trang.

**Hình đề xuất**

Phía trên là hai nút Mozart và Einstein, Gold.

Phía dưới là ba lá được phóng to.

- Lá Einstein, El Said có một khóa khớp.
- Lá Gold, Katz, Kim có ba khóa khớp.
- Lá Mozart, Singh có không khóa khớp.

Đặt nhãn “3 khối để đến lá đầu” trên đường đi xuống. Mỗi mũi tên ngang ghi “thêm 1 khối”.

Phía dưới hình, cho hiện hai phép đếm.

\[
\text{Khóa khớp}=1+3+0=4.
\]

\[
\text{Khối chỉ mục đã đọc}=3+1+1=5.
\]

Sau đó mới đặt câu hỏi.

> Mỗi lá giữa chứa ít nhất hai khóa khớp. Với bốn khóa khớp, có thể có nhiều nhất bao nhiêu lá giữa?

Khi sinh viên trả lời hai, hiện cận sáu khối.

\[
\underbrace{h_i}_{\text{đến lá đầu}}
+
\underbrace{\left\lfloor
\frac{m}{\lceil(n-1)/2\rceil}
\right\rfloor}_{\text{lá giữa tối đa}}
+
\underbrace{1}_{\text{dự phòng lá cuối}}.
\]

Nên ghi thêm rằng lá đầu và lá cuối có thể trùng nhau. Số hạng cuối là phần dự phòng trong cận.

### 3.2. Khai thác việc hai bản ghi cùng nằm trong khối 2

`lec12-s03-08`

Đây là đề xuất quan trọng của lần trước nhưng bản hiện tại chưa xử lý thêm.

Trang đã cung cấp đủ dữ liệu

\[
(\text{El Said},\text{Gold},\text{Katz},\text{Kim})
\longmapsto(2,2,3,4).
\]

Hãy vẽ ba khối dữ liệu bên dưới các lá. Hai con trỏ đầu cùng đi đến khối 2, hai con trỏ còn lại đi đến khối 3 và 4.

Đặt câu hỏi.

> Có bốn bản ghi nhưng chỉ có ba khối khác nhau. Em có cần đọc khối 2 hai lần không?

Nếu giữ khối 2 trong bộ đệm để dùng lại và mỗi khối dữ liệu khác nhau được tính như một lần đọc rời, ta có

\[
T_{\text{dữ liệu}}=3\cdot4,1=12,3\ \mathrm{ms}.
\]

\[
T_{\text{tổng}}=(5+3)\cdot4,1
=32,8\ \mathrm{ms}.
\]

Đây là dịp giải thích rằng bộ đệm rỗng lúc bắt đầu truy vấn vẫn có thể giữ lại một khối vừa đọc trong khi thực hiện truy vấn.

### 3.3. Dùng cùng một ví dụ để dạy ba mức cận

`lec12-s03-08`

Có thể cho hiện ba kết quả theo lượng thông tin mà sinh viên biết.

**Chỉ biết bậc, chiều cao và số khóa khớp**

Tối đa sáu khối chỉ mục và bốn lần đọc dữ liệu.

\[
T\le(6+4)\cdot4,1=41\ \mathrm{ms}.
\]

**Biết chính xác đường quét trên hình**

Năm khối chỉ mục và tối đa bốn lần đọc dữ liệu.

\[
T\le(5+4)\cdot4,1=36,9\ \mathrm{ms}.
\]

**Biết thêm hai bản ghi dùng chung khối và có thể tái sử dụng khối đó**

Năm khối chỉ mục và ba lần đọc dữ liệu rời.

\[
T=(5+3)\cdot4,1=32,8\ \mathrm{ms}.
\]

Có thể trình bày thành một dãy ngắn

\[
41\longrightarrow36,9\longrightarrow32,8
\quad\mathrm{ms}.
\]

Dưới mỗi mũi tên ghi thông tin vừa biết thêm.

Điều sinh viên học được ở đây là vì sao một phép tính có dấu bằng, một phép tính có dấu bất đẳng thức và vì sao biết cấu trúc dữ liệu cụ thể giúp tính chi phí sát hơn.

### 3.4. Minh họa hai cách bố trí tệp

`lec12-s03-08`

Dãy địa chỉ 2, 2, 3, 4 khiến sinh viên dễ tưởng rằng các bản ghi theo thứ tự tên đang nằm gần nhau trong tệp.

Nên dành một lượt riêng để so sánh hai bố trí giả định cho cùng bốn kết quả.

**Hàng phân cụm**

- Khối 7 chứa El Said và Gold.
- Khối 8 chứa Katz và Kim.
- Hai khối nằm liền nhau về vật lý.

Vẽ một mũi tên định vị đến khối 7 và một mũi tên đọc tuần tự sang khối 8.

\[
4+2\cdot0,1=4,2\ \mathrm{ms}.
\]

**Hàng không phân cụm**

- Khối 2 chứa El Said và Gold.
- Khối 9 chứa Katz.
- Khối 24 chứa Kim.
- Giữa chúng là những khối màu xám không cần đọc.

Nếu mỗi khối được đọc một lần và đọc rời,

\[
3(4+0,1)=12,3\ \mathrm{ms}.
\]

Cộng cùng chi phí chỉ mục 20,5 ms, hai trường hợp lần lượt mất 24,7 ms và 32,8 ms.

Cần ghi rõ đây là hai cách bố trí giả định để so sánh. Công thức \(t_S+b\,t_T\) cần giả thiết có thể đọc tuần tự sau một lần định vị. Tệp được sắp theo khóa chưa tự nó bảo đảm các khối liền nhau về vật lý.

---

## Ưu tiên 4. Khép lại câu hỏi về ba mức, bốn mức và mục tiêu 10 ms

`lec12-s03-01`, `lec12-s03-04`, `lec12-s03-07`, `lec12-s03-14`

### 4.1. Vì sao chỉ mục nhiều mức có ba mức còn B+-Tree cần bốn?

Đây là câu hỏi rất tự nhiên sau khi sinh viên xem hai ví dụ một triệu bản ghi.

Nên đặt hai hình nhỏ cạnh nhau ở cuối `lec12-s03-04`.

**Hình bên trái – Chỉ mục nhiều mức xếp đầy**

- Một khối trên cùng.
- 100 khối ở mức giữa.
- 10.000 khối ở mức cuối.
- Mỗi khối cuối chứa 100 mục.

\[
100^2\cdot100=1\,000\,000.
\]

**Hình bên phải – B+-Tree bậc 100 có ba mức**

- Một gốc.
- Tối đa 100 nút trong ở mức hai.
- Tối đa 10.000 lá.
- Mỗi lá chứa tối đa 99 khóa.

\[
100^2\cdot99=990\,000.
\]

Làm nổi hai số 100 và 99 bằng cùng một vị trí trên hai hình.

Đặt câu kết luận.

> Với sức chứa đang giả sử, B+-Tree cần thêm một mức. Đổi lại, cây có quy tắc xử lý tràn, duy trì độ đầy tối thiểu và bảo đảm chiều cao tăng chậm khi dữ liệu thay đổi.

Trong ví dụ cụ thể này, nguyên nhân trực tiếp của việc cần thêm mức là sức chứa tối đa 99 khóa mỗi lá. Độ đầy thực tế trong quá trình cập nhật còn có thể thấp hơn nữa.

### 4.2. Nêu rõ giả thiết chiều cao của `takes`

`lec12-s03-07`

Đây là một điểm cần sửa thêm sau khi đối chiếu với các mạch trước.

Ở `lec12-s01-02`, bảng `takes` có 10.000 bản ghi, 25 bản ghi mỗi khối, tổng cộng 400 khối.

Ở `lec12-s03-04`, ví dụ cây bậc 100 có **một triệu khóa** và cần đúng bốn mức.

Đến `lec12-s03-07`, trang chuyển sang `takes` với \(h_i=4\).

Phép tính 20,5 ms đúng nếu giả sử cây có bốn mức. Tuy nhiên, sinh viên có thể hiểu rằng bốn mức này vừa được suy ra ở trang định lý.

Nếu tiếp tục dùng bậc 100 và giả sử một khóa cho mỗi bản ghi của `takes`, chính định lý trong bài cho

\[
h_i\le\lceil\log_{50}10\,000\rceil=3.
\]

Hai mức chỉ chứa tối đa

\[
100\cdot99=9\,900<10\,000.
\]

Vậy trường hợp này có đúng ba mức.

Có hai cách sửa hợp lý.

**Cách sửa gọn nhất**

Ghi rõ “Giả sử `takes` có B+-Tree bốn mức” và nhắc lại con số chín từ tìm nhị phân trên 400 khối.

**Cách sửa có giá trị luyện tập hơn**

Chọn cây bậc 20 cho `takes`. Khi ấy,

\[
\lceil\log_{10}10\,000\rceil=4,
\]

trong khi sức chứa ba mức là

\[
20^2\cdot19=7\,600<10\,000.
\]

Sinh viên có thể tự suy ra đúng bốn mức bằng phương pháp vừa học. Toàn bộ kết quả 20,5 ms và các so sánh sử dụng cây bốn mức ở phần tổng kết vẫn được giữ nguyên.

Đây là bậc đề xuất cho ví dụ, cần nêu rõ nếu lựa chọn sử dụng.

### 4.3. Trả lời vấn đề trung tâm của cả bài ngay khi tính xong

`lec12-s03-07`

Sinh viên đã biết từ `lec12-s01-05` rằng với 100 truy vấn mỗi giây, ngân sách trung bình là 10 ms mỗi truy vấn.

Nên viết phép so sánh

\[
10<20,5<36,9<44
\qquad\mathrm{ms}.
\]

Gắn nhãn lần lượt cho mức yêu cầu, B+-Tree bốn mức, tìm nhị phân và quét.

Sau đó kết luận.

> B+-Tree giảm thời gian tìm một bản ghi, nhưng với bộ đệm rỗng vẫn chưa đạt 10 ms. Có thể giảm tiếp số lần đọc bằng cách nào?

Câu hỏi này tạo động cơ tự nhiên cho mạch băm và cho việc giữ các mức trên trong bộ nhớ ở phần tổng kết.

Không nhất thiết phải giải quyết hết bài toán bộ đệm ngay tại đây. Điều cần làm là cho sinh viên biết phương pháp vừa học đã giải quyết được phần nào của vấn đề ban đầu.

---

# IV. Hoàn thiện phần trực giác và chứng minh chiều cao

## 1. Đưa trang đếm cây lên trước định lý

`lec12-s03-04b`, `lec12-s03-04`, `lec12-s03-05`

Tôi đề nghị đổi thứ tự ba trang thành

\[
\texttt{04b}\longrightarrow
\texttt{04}\longrightarrow
\texttt{05}.
\]

Trang `lec12-s03-04b` nên bắt đầu bằng câu hỏi.

> Với 12 khóa, cây bậc 4 có thể cao tới bốn mức không?

Sau đó cho hiện lần lượt ba cây.

- Hai mức cần ít nhất 4 khóa.
- Ba mức cần ít nhất 8 khóa.
- Bốn mức cần ít nhất 16 khóa.

Đặt số 12 vào giữa 8 và 16.

\[
8\le\boxed{12}<16.
\]

Khi sinh viên đã tự trả lời được câu hỏi, mới đưa ra công thức số khóa tối thiểu.

Với trình tự này, động cơ lấy logarit sẽ tự nhiên hơn. Mỗi mức làm số khóa tối thiểu tăng theo phép nhân, nên muốn đi ngược từ số khóa sang số mức, ta dùng logarit.

## 2. Làm nổi hai hướng đếm khác nhau

`lec12-s03-04`, `lec12-s03-04b`

Hai trang hiện đã có đủ dữ liệu để dạy một ý tưởng chứng minh rất hay.

**Muốn biết cây có thể quá cao hay không**, hãy để các nút vơi nhất được phép rồi đếm số khóa tối thiểu.

\[
N_{\min}(4)=2\cdot2^2\cdot2=16.
\]

Có 12 khóa thì bốn mức là quá cao.

**Muốn biết cây có thể quá thấp hay không**, hãy để các nút đầy nhất có thể rồi đếm sức chứa tối đa.

\[
N_{\max}(3)=100^2\cdot99=990\,000.
\]

Có một triệu khóa thì ba mức là quá thấp.

Nên đặt hai câu hỏi này trực tiếp trên hai hình. Hiện sinh viên thấy hai phép nhân nhưng phải tự phát hiện vì sao một lần dùng sức chứa tối thiểu, lần khác dùng sức chứa tối đa.

## 3. Sửa nhẹ phạm vi công thức ở trang cây ít khóa nhất

`lec12-s03-04b`

Nên ghi rõ

\[
n=4,\qquad h_i\ge2,\qquad N_{\min}=2^{h_i}.
\]

Công thức đang xét dùng giả thiết gốc có ít nhất hai con. Với cây chỉ có một mức, gốc là lá và có quy tắc khác.

Trang đã minh họa từ hai mức trở lên nên lập luận trong ví dụ vẫn đúng. Việc thêm điều kiện giúp sinh viên tránh áp dụng công thức cho cây rỗng hoặc cây chỉ có một khóa.

Ngoài ra, có thể chuyển dòng

\[
N\ge2^{h_i}>2^{h_i-1}
\]

sang phần đầu `lec12-s03-05`. Ở trang đếm cây, sinh viên vừa thu được một kết quả chặt hơn. Việc lập tức thay bằng một kết quả yếu hơn dễ gây thắc mắc nếu chưa biết mục đích tổng quát hóa.

## 4. Dùng phản ví dụ bậc 3 để giải thích vai trò của độ đầy

`lec12-s03-05`

Hình phản ví dụ hiện đúng và đủ để kiểm tra.

Nên đặt thêm một hình cây cùng cấu trúc ngay bên cạnh.

- Bậc 3 có bốn lá, mỗi lá một khóa, tổng cộng bốn khóa.
- Bậc 4 có bốn lá, mỗi lá ít nhất hai khóa, tổng cộng ít nhất tám khóa.

Cả hai đều có ba mức và mỗi nút trong có hai con. Chỉ làm nổi số ô khóa trong mỗi lá.

Đặt hai dòng dưới hình.

\[
n=3:\quad2\cdot1=2=\delta,
\]

\[
n=4:\quad2\cdot2=4>\delta.
\]

Sinh viên sẽ hiểu nguyên nhân mất dấu lớn hơn nghiêm ngặt khi chuyển sang bậc 3.

Phần chứng minh hiện đã khá đầy đủ về toán học. Cải tiến cần thiết là giúp sinh viên thấy từng bước đại số đang đếm bộ phận nào của cây.

---

# V. Hoàn thiện phần chèn và tính đúng

Chuỗi `lec12-s03-09` đến `lec12-s03-14` tiếp tục là phần mạnh nhất của mạch. Ví dụ Adams dạy trường hợp cơ bản, câu hỏi Lamport yêu cầu vận dụng cho trường hợp khó hơn, và trang Katz mới đã kiểm tra được kết quả sau cập nhật.

## 1. Cho thấy trạng thái tràn khi chèn Adams

`lec12-s03-09`

Hình hiện có trạng thái trước và sau. Trạng thái khiến sinh viên hiểu lý do phải tách vẫn chỉ xuất hiện bằng lời.

Nên thêm một lượt với lá tạm

\[
[\boxed{\text{Adams}},\text{Brandt},
\text{Califieri},\text{Crick}].
\]

Vẽ khung có ba chỗ và ô thứ tư vượt ra ngoài. Sau đó kẻ vạch giữa Brandt và Califieri rồi chia thành hai lá.

\[
[\text{Adams},\text{Brandt}]
\qquad
[\text{Califieri},\text{Crick}].
\]

Việc này giúp sinh viên tự nhìn thấy cách chia hai và hai trước khi gặp công thức làm tròn.

## 2. Phân biệt đầy với tràn

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-11`, `lec12-s03-12`

Hai lần chèn cung cấp một cặp ví dụ rất tốt để giải thích điều kiện dừng.

Sau Adams, cha có bốn con. Sau khi tách lá do Lamport, cha có năm con.

Nên sử dụng ba nhãn nhất quán.

- **Còn chỗ** khi số phần tử nhỏ hơn sức chứa.
- **Đầy** khi vừa bằng sức chứa.
- **Tràn** khi vượt sức chứa.

Tại `lec12-s03-09`, bổ sung nhãn “4/4 con, đầy, dừng”.

Tại `lec12-s03-12`, bổ sung nhãn “5/4 con, tràn, phải tách”.

Đây là lý do trực quan cho dấu nhỏ hơn hoặc bằng trong hai điều kiện dừng của lưu đồ.

## 3. Làm nổi thao tác nối lại các lá

`lec12-s03-09`, `lec12-s03-10`, `lec12-s03-13`

Hiện sinh viên có thể suy ra liên kết lá đã thay đổi bằng cách so sánh hai hình. Tuy nhiên, thao tác này rất dễ bị bỏ qua khi tự cài đặt thuật toán.

Nên dành một lượt chỉ hiển thị các lá liên quan.

**Trước khi tách**

\[
[\text{Brandt, Califieri, Crick}]
\longrightarrow
[\text{Einstein, El Said}].
\]

**Sau khi tách**

\[
[\text{Adams, Brandt}]
\longrightarrow
[\text{Califieri, Crick}]
\longrightarrow
[\text{Einstein, El Said}].
\]

Làm mờ mũi tên cũ và làm nổi hai mũi tên mới.

Đặt câu hỏi.

> Nếu quên nối lá mới vào danh sách, tìm khoảng từ Brandt đến Einstein sẽ bỏ sót những tên nào?

Sinh viên có thể trả lời ngay Califieri và Crick.

Câu hỏi này liên kết trực tiếp việc cập nhật con trỏ với tính đúng của thuật toán tìm khoảng.

## 4. Hoàn thiện hình giải thích Gold

`lec12-s03-11`, `lec12-s03-12`

### 4.1. Giữ cách đếm mốc hiện tại

Phần giải thích Gold vẫn là một trong những ví dụ kết nối toán với hình tốt nhất của mạch.

Nên đặt tên trực tiếp dưới từng số hạng

\[
\underbrace{(3-1)}_{\text{mốc nhóm trái}}
+
\underbrace{1}_{\text{Gold}}
+
\underbrace{(2-1)}_{\text{mốc nhóm phải}}
=4.
\]

Khi trình chiếu, cho sinh viên thấy hai nhóm con trước, sau đó xác định những mốc được giữ lại trong mỗi nhóm. Cuối cùng mới khoanh Gold và công bố đáp án.

### 4.2. Sửa mũi tên “rời nút trong”

Ở trạng thái sau tách, mũi tên vẫn xuất phát gần nút Califieri, Einstein, nơi không còn Gold.

Nên kéo mũi tên trực tiếp từ ô Gold được khoanh trong hình cha tạm đến ô Gold ở gốc kết quả.

Đồng thời đánh dấu ba vị trí.

- Gold ở cha tạm được chuyển lên.
- Gold ở gốc trở thành mốc phân cách.
- Gold ở lá vẫn được giữ nguyên.

Nên đặt nhãn “Kim vẫn ở lá” ngay tại Kim và “Gold vẫn ở lá” ngay tại Gold. Điều này giúp sinh viên phân biệt khóa được chuyển giữa các nút trong với khóa chứa thông tin tra bản ghi.

### 4.3. Phân biệt thay đổi gốc và tạo gốc mới

Sau Lamport, gốc `[Mozart]` trở thành `[Gold, Mozart]`.

Nên ghi ngay cạnh hình.

> Gốc cũ nhận thêm một mốc, vẫn đủ chỗ. Chiều cao giữ nguyên.

Câu này chuẩn bị cho trường hợp gốc thực sự bị tách.

## 5. Minh họa một lần cây thực sự tăng chiều cao

`lec12-s03-10`, `lec12-s03-13`

Cả Adams và Lamport trong mạch này đều không làm cây tăng chiều cao.

Tôi đã đối chiếu `cac-mach-khac.md`. Ví dụ tách gốc rất đầy đủ xuất hiện ở bài tập `lec12-s07-02b`. Tuy nhiên, sinh viên chưa học bài tập đó khi đang đọc mạch 3.

Không cần lặp lại toàn bộ bài tập. Chỉ cần một ví dụ nhỏ ngay cạnh nhánh tạo gốc mới trong lưu đồ.

**Trước khi chèn**

Gốc đồng thời là lá, chứa `[10, 20, 30]`. Cây có một mức.

**Chèn 25**

Lá tạm chứa `[10, 20, 25, 30]`.

**Sau khi tách**

- Gốc mới chứa mốc 25.
- Lá trái chứa `[10, 20]`.
- Lá phải chứa `[25, 30]`.
- Hai lá được nối với nhau.

Vẽ ngoặc bên phải ghi chiều cao tăng từ một lên hai mức.

Đặt kết luận.

> Chỉ khi tạo gốc mới, cây mới cao thêm. Mọi lá cùng tăng một mức nên cây vẫn cân bằng.

Ví dụ này giải thích trực tiếp cơ chế duy trì cân bằng được hứa ở `lec12-s03-00`.

## 6. Hoàn thiện bảng tính đúng

`lec12-s03-13`

### 6.1. Ghi rõ đơn vị đang chia

Hai hàng đầu của bảng hiện vẫn dễ được đọc thành cùng chia số khóa.

Nên ghi rõ ngay trong ô ví dụ.

- Tách lá chia 4 **khóa** thành 2 khóa và 2 khóa.
- Tách nút trong chia 5 **con** thành 3 con và 2 con.

Đây là một chi tiết nhỏ nhưng có ảnh hưởng lớn khi sinh viên tự dựng cây.

### 6.2. Bổ sung thứ tự và liên kết lá

Sau khi tách lá, việc giữ đủ số khóa và cùng mức chưa bao quát hết những điều thuật toán tìm khoảng cần dùng.

Nên bổ sung vào cột “Giữ” hai tính chất.

- Khóa vẫn được sắp tăng dần.
- Lá mới nằm đúng vị trí trong danh sách lá.

Ở dòng đưa lên cha, vẽ một đoạn khoảng từ \(K_{j-1}\) đến \(K_j\), sau đó đặt một vạch mới \(K'\) chia đoạn thành hai phần.

Nhấn mạnh hai phần phủ hết khoảng cũ và không chồng lấn.

### 6.3. Giải thích thuật toán kết thúc

Bổ sung một câu dưới bảng.

> Mỗi lần tách lan lên, ta chuyển sang một mức cao hơn. Khi tới gốc, nếu cần thì tạo gốc mới rồi kết thúc.

Từ đây có thể suy ra thêm chi phí cập nhật ngắn gọn, chuẩn bị cho công thức được sử dụng ở bảng tổng kết `lec12-s06-01`.

- Đọc đường từ gốc đến lá gồm \(h_i\) nút.
- Mỗi mức tách nhiều nhất một nút thành hai nút cần ghi.
- Có thể ghi thêm một gốc mới.

Trong mô hình giữ đường tìm để cập nhật và chỉ đếm các nút chỉ mục, số nút phải ghi không vượt quá \(2h_i+1\).

Hiện công thức này xuất hiện ở phần tổng kết nhưng chưa được giải thích trong mạch 3. Có thể thêm nó dưới dạng hệ quả ngắn, không cần mở rộng thành một chứng minh riêng.

### 6.4. Kiểm tra bằng một trường hợp bậc lẻ

`lec12-s03-13`

Việc chỉ dùng bậc 4 khiến sinh viên dễ thuộc hai cách chia 2–2 và 3–2 mà chưa hiểu các dấu làm tròn.

Có thể thêm một câu hỏi nhỏ với \(n=5\).

- Lá tràn có năm khóa, chia thành ba khóa và hai khóa.
- Nút trong tràn có sáu con, chia thành ba con và ba con.
- Mốc thứ ba được chuyển lên cha.

Ví dụ này giúp kiểm tra sinh viên có phân biệt được công thức chia khóa với công thức chia con hay không.

---

# VI. Khai thác tốt hơn trang kết thúc mới

## 1. Dùng 14 khóa để chứng minh cây phải có đúng ba mức

`lec12-s03-04`, `lec12-s03-04b`, `lec12-s03-14`

Đây là một cơ hội sư phạm mới xuất hiện nhờ trang kết thúc vừa bổ sung.

Trang hiện tính

\[
N=14,\qquad
\lceil\log_2 14\rceil=4,\qquad
h_i=3\le4.
\]

Kết quả đúng, nhưng sinh viên có thể chứng minh một kết luận mạnh hơn bằng chính hai kỹ thuật đã học.

**Cây có thể chỉ cao hai mức không?**

Với bậc 4, gốc có nhiều nhất bốn lá, mỗi lá có nhiều nhất ba khóa.

\[
N_{\max}(2)=4\cdot3=12.
\]

Có 14 khóa nên hai mức không đủ.

**Cây có thể cao tới bốn mức không?**

Từ `lec12-s03-04b`,

\[
N_{\min}(4)=2\cdot2^2\cdot2=16.
\]

Có 14 khóa nên bốn mức cũng không thể.

Kết hợp hai kết quả

\[
\boxed{12<14<16\quad\Rightarrow\quad h_i=3.}
\]

Đây là phép tính tôi khuyến nghị bổ sung nhất ở trang cuối.

Sinh viên vừa vận dụng được sức chứa tối đa, độ đầy tối thiểu, vừa giải thích được chiều cao chính xác của cây sau hai lần chèn.

Hơn nữa, với 12 khóa ban đầu, cây bậc 4 có thể có hai hoặc ba mức tùy cấu trúc. Với 14 khóa, chiều cao ba mức đã được xác định hoàn toàn bởi các điều kiện sức chứa. Sự khác biệt này rất hữu ích để phân biệt chiều cao quan sát được, cận trên và chiều cao bắt buộc.

## 2. Đặt đường tìm Katz trước và sau cạnh nhau

`lec12-s03-03`, `lec12-s03-14`

Trang hiện đã vẽ rất tốt đường tìm mới. Chỉ cần thêm một dải nhỏ phía trên hoặc phía dưới thể hiện đường tìm cũ.

**Trước khi chèn**

\[
[\text{Mozart}]
\to[\text{Einstein, Gold}]
\to[\text{Gold, Katz, Kim}].
\]

**Sau khi chèn**

\[
[\text{Gold, Mozart}]
\to[\text{Kim}]
\to[\text{Gold, Katz}].
\]

Hai hàng cùng kết thúc tại khối dữ liệu số 3.

Đặt ba cột của hai hàng thẳng nhau, ghi mức 1, mức 2 và mức 3.

Sinh viên sẽ nhìn thấy ngay đường tìm đã đổi trong khi số mức và chi phí vẫn giữ nguyên.

## 3. Tìm lại cùng một khoảng sau khi chèn

`lec12-s03-06`, `lec12-s03-08`, `lec12-s03-14`

Nếu sử dụng khoảng [Eklund, Lamport] như đề xuất, có thể thêm một lượt kiểm tra ngay trên cây cuối.

**Trước khi chèn**

- `[Einstein, El Said]` lấy một tên.
- `[Gold, Katz, Kim]` lấy ba tên.
- `[Mozart, Singh]` gặp tên vượt giới hạn nên dừng.

Bốn kết quả, năm khối chỉ mục.

**Sau khi chèn**

- `[Einstein, El Said]` lấy một tên.
- `[Gold, Katz]` lấy hai tên.
- `[Kim, Lamport]` lấy hai tên.
- `[Mozart, Singh]` gặp tên vượt giới hạn nên dừng.

Năm kết quả, sáu khối chỉ mục nếu tiếp tục quét đến khóa đầu tiên vượt đầu phải.

\[
\begin{aligned}
\text{Trước}\quad &m=4,\qquad 3+1+1=5,\\
\text{Sau}\quad &m=5,\qquad 3+2+1=6.
\end{aligned}
\]

Chiều cao vẫn bằng ba.

Qua đó, sinh viên tự phát hiện hai kết quả khác nhau của cùng hai lần chèn.

- Chi phí tìm Katz giữ nguyên.
- Chi phí quét khoảng tăng thêm một lá theo quy tắc đang sử dụng.

Đây là cách kiểm tra trực tiếp việc nối lại lá, đồng thời giải thích vì sao chiều cao chưa quyết định toàn bộ chi phí truy vấn khoảng.

## 4. Làm rõ phạm vi của kết luận “không cần khối tràn”

`lec12-s03-01b`, `lec12-s03-14`

Đây là điểm cần sửa về độ chính xác của thông điệp kết thúc.

Trang đầu minh họa khối tràn của **tệp dữ liệu**. Các trang chèn Adams và Lamport lại minh họa việc tách **nút chỉ mục**. Trang cuối kết luận “không cần khối tràn”.

Sinh viên có thể hiểu rằng sử dụng B+-Tree sẽ tự động giải quyết mọi vấn đề cấp phát và lưu bản ghi của tệp dữ liệu.

Trong khi đó, cây đang được minh họa có lá chứa con trỏ đến các khối dữ liệu riêng. Việc tổ chức những khối dữ liệu đó cần được phân biệt với việc duy trì cây.

Hình cuối vẫn có bốn khối dữ liệu như trước khi chèn, dù số khóa đã tăng từ 12 lên 14. Nếu tiếp tục giả sử mỗi khối dữ liệu chỉ chứa ba bản ghi như ví dụ `lec12-s03-01b`, bốn khối không đủ chứa 14 bản ghi.

Có thể giải quyết bằng một chú thích ngắn.

> Hình chỉ minh họa cập nhật chỉ mục và khối dữ liệu chứa Katz. Việc cấp phát chỗ cho bản ghi mới được xét riêng.

Nếu muốn nối trực tiếp với vấn đề mở đầu, nên sửa câu kết thành

> B+-Tree xử lý nút chỉ mục tràn bằng cách tách nút và cập nhật cha. Mọi lá vẫn cùng mức, nên đường tìm trong chỉ mục không phải đi qua một chuỗi khối tràn.

Công thức cận cuối cũng nên nhắc lại điều kiện \(n\ge4,\ N\ge2\), truy vấn điểm thành công và bộ đệm ban đầu rỗng. Điều này tránh làm sinh viên quên phản ví dụ bậc 3 vừa học.

---

# VII. Đề xuất về mạch dẫn dắt và trình bày trực quan

## 1. Thứ tự trình bày đề xuất

Có thể giữ phần lớn 17 trang hiện tại và chuyển một số nội dung giữa các trang.

### Bước 1. Vì sao cần một chỉ mục có thể cập nhật?

`lec12-s03-00` → `lec12-s03-01` → `lec12-s03-01b`

Tìm 58583, chèn Verdi, thấy đường cũ bỏ sót, sửa bằng tách khối rồi quan sát mức trên cũng tràn.

### Bước 2. B+-Tree được tổ chức như thế nào?

`lec12-s03-03` → `lec12-s03-02`

Giữ thứ tự mới. Quan sát cây, phóng to nút, chọn nhánh khi khóa bằng mốc, sau đó tổng quát hóa bằng bảng định nghĩa.

### Bước 3. Tìm Katz cần đọc bao nhiêu khối?

Phần tìm điểm của `lec12-s03-06` → `lec12-s03-07`

Theo đường tìm, phát biểu bất biến, đếm khối, tính 16,4 ms.

Đặt câu hỏi tiếp theo.

> Nếu bảng có một triệu khóa, đường tìm có thể dài đến mức nào?

### Bước 4. Vì sao cây không thể quá cao?

`lec12-s03-04b` → `lec12-s03-04` → `lec12-s03-05`

Đếm 4, 8, 16 khóa, phát hiện quy luật, phát biểu cận, chứng minh và kiểm tra phản ví dụ.

Có thể đặt phép so sánh `takes` sau khi đã giải thích cách xác định chiều cao.

### Bước 5. Muốn tìm cả một khoảng thì sao?

Phần tìm khoảng của `lec12-s03-06` → `lec12-s03-08`

Tìm đầu trái, đi ngang qua các lá, đếm khóa, đếm khối chỉ mục, lấy bản ghi rồi so sánh hai cách bố trí tệp.

### Bước 6. Lá đầy thì làm gì?

`lec12-s03-09` → `lec12-s03-10`

Chèn Adams, thấy lá tạm vượt sức chứa, tách lá, sửa liên kết, chép mốc lên cha rồi tổng quát thành lưu đồ.

### Bước 7. Nếu cha cũng tràn thì làm gì?

`lec12-s03-11` → `lec12-s03-12` → `lec12-s03-13`

Dự đoán kết quả chèn Lamport, đếm mốc Gold, kiểm tra độ đầy và khoảng khóa, minh họa thêm một trường hợp tạo gốc mới.

### Bước 8. Sau khi chèn còn tìm đúng và tìm nhanh không?

`lec12-s03-14`

Tìm lại Katz, tìm lại khoảng cũ, dùng 14 khóa để chứng minh chiều cao chính xác và kết luận về cơ chế duy trì đường tìm.

Trình tự này giúp mỗi công thức xuất hiện sau một câu hỏi cụ thể mà sinh viên đã có lý do để quan tâm.

## 2. Tăng diện tích dành cho hình có thao tác

`lec12-s03-01`, `lec12-s03-03`, `lec12-s03-04b`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-12`, `lec12-s03-14`

Các hình mới có nội dung tốt hơn, nhưng phần lớn vẫn khá nhỏ so với mặt trang 1600 × 900.

Đặc biệt, nhiều nhãn con trỏ, khoảng khóa và chữ trong lá chỉ cao khoảng 15–18 pixel. Khi chiếu trong phòng học, sinh viên ngồi xa sẽ khó đọc những thông tin cần thiết nhất để thực hiện thuật toán.

Một số điều chỉnh cụ thể.

- `lec12-s03-01` cho hình một triệu bản ghi và hình bốn khối xuất hiện lần lượt, mỗi hình sử dụng toàn bộ vùng minh họa.
- `lec12-s03-03` rút ba dòng chữ bên trái thành hai dòng phía trên, dành diện tích lớn hơn cho hình phóng to và cây.
- `lec12-s03-04b` phóng lớn ba cây, làm rõ từng ô khóa ở lá. Công thức tổng quát có thể xuất hiện sau khi đếm.
- `lec12-s03-06` ưu tiên phóng to ba lá thực sự được đọc. Những nhánh không tham gia chỉ cần xuất hiện mờ.
- `lec12-s03-09` giữ vị trí các lá không đổi giữa các lượt. Chỉ di chuyển phần tách ra và mốc được chép lên cha.
- `lec12-s03-12` mở rộng hình cha tạm và hình sau tách khi giải thích Gold.
- `lec12-s03-14` tận dụng phần chữ bên trái cho phép so sánh 12, 14, 16 và dành thêm chiều rộng cho đường tìm mới.

## 3. Giảm việc tra cứu ngược giữa hình và công thức

`lec12-s03-04b`, `lec12-s03-05`, `lec12-s03-07`, `lec12-s03-08`, `lec12-s03-12`

Các ngoặc dưới số hạng là một điểm tốt của bài giảng.

Tuy nhiên, khi dưới ngoặc chỉ có số thứ tự, sinh viên phải tìm dòng giải thích ở nơi khác, đôi khi còn phải nhớ lại hình ở trang trước.

Nên ghi tên trực tiếp khi đủ diện tích.

Ví dụ ở `lec12-s03-08`,

\[
\underbrace{3}_{\text{đến lá đầu}}
+\underbrace{1}_{\text{lá giữa}}
+\underbrace{1}_{\text{lá cuối}}
=5.
\]

Ở `lec12-s03-04b`,

\[
\underbrace{2}_{\text{con của gốc}}
\cdot
\underbrace{2^{h_i-2}}_{\text{lá dưới mỗi con}}
\cdot
\underbrace{2}_{\text{khóa mỗi lá}}.
\]

Ở `lec12-s03-08`, có thể đổi \(T_{(4)}\) thành \(T_{\text{dữ liệu}}\) để đọc được ý nghĩa ngay tại công thức.

## 4. Thống nhất ý nghĩa của màu, viền và mũi tên

`lec12-s03-03`, `lec12-s03-06`, `lec12-s03-09`, `lec12-s03-10`, `lec12-s03-12`, `lec12-s03-14`

Viền đậm hiện đang đảm nhận nhiều vai trò, gồm nút đang đọc, khóa khớp, khóa mới chèn và mốc được đưa lên.

Có thể thống nhất một quy ước xuyên suốt.

- Xanh đậm cho đường đang tìm và nút đang đọc.
- Xanh lá cho khóa khớp hoặc khóa mới chèn.
- Cam cho vị trí tràn và mốc đang được đưa lên.
- Xám nhạt cho phần cây không tham gia thao tác.
- Mũi tên đi xuống cho con trỏ đến cây con.
- Mũi tên ngang cho liên kết lá.
- Mũi tên đi lên nét đứt cho thao tác chép.
- Mũi tên đi lên nét liền cho thao tác chuyển.

Tiếp tục kết hợp màu với viền và nhãn chữ để sinh viên vẫn phân biệt được khi máy chiếu có độ tương phản thấp.

## 5. Bổ sung những câu hỏi dự đoán ngắn

Câu hỏi Lamport ở `lec12-s03-11` là một hình thức dạy hiệu quả. Nên sử dụng thêm ở những điểm sinh viên dễ hiểu nhầm.

- `lec12-s03-01b` – Sau khi tách khối 2, tìm 33456 bằng chỉ mục cũ sẽ đi đâu?
- `lec12-s03-03` – Tìm Gold thì chọn con trỏ nào? Có thể dừng ở nút trong chưa?
- `lec12-s03-04b` – Với 12 khóa, cây có thể cao bốn mức không?
- `lec12-s03-06` – Eklund không có trong cây thì khoảng bắt đầu bằng Eklund có thể có kết quả không?
- `lec12-s03-08` – Bốn bản ghi ở các khối 2, 2, 3, 4 cần đọc ít nhất bao nhiêu khối dữ liệu khác nhau?
- `lec12-s03-09` – Cha có bốn con thì đã cần tách chưa?
- `lec12-s03-14` – Sau hai lần chèn, tìm Katz có phải đọc thêm khối nào không?

Mỗi câu chỉ cần một lượt dự đoán và một lượt hiện kết quả ngay trên hình. Cách làm này giúp sinh viên chuyển từ quan sát lời giải sang tự thực hiện thuật toán.

---

# VIII. Kết luận và chấm điểm

Bản hiện tại đã tiến bộ đáng kể so với bản 14 trang. Ba thay đổi đáng giữ nhất là hình phóng to nút Einstein, Gold ở `lec12-s03-03`, ba cây 4–8–16 khóa ở `lec12-s03-04b` và đường tìm Katz sau hai lần chèn ở `lec12-s03-14`.

**Sinh viên hiện có thể tự kể lại khá đầy đủ cấu trúc B+-Tree, cách chọn nhánh, cơ chế tách lá, tách nút trong và lý do chiều cao tăng chậm.** Đây là kết quả tốt của vòng chỉnh sửa.

Ba khoảng trống lớn nhất còn lại là sự lan truyền của tràn khi cập nhật chỉ mục nhiều mức, thuật toán tìm khoảng tổng quát và cách chuyển từ địa chỉ bản ghi sang chi phí đọc thực tế.

Nếu chỉ thực hiện thêm một vòng chỉnh sửa, tôi đề nghị ưu tiên theo thứ tự sau.

1. **`lec12-s03-01b`** – Dùng chính Verdi để minh họa tách khối dữ liệu, thêm mốc 32343 và làm tràn khối chỉ mục phía trên.
2. **`lec12-s03-06`, `lec12-s03-07`** – Tách tìm điểm khỏi tìm khoảng, ghép Katz với chi phí và đổi khoảng thành [Eklund, Lamport].
3. **`lec12-s03-08`** – Phân biệt bốn khóa khớp, năm khối chỉ mục đã đọc, cận sáu khối và ba khối dữ liệu khác nhau. Minh họa các kết quả 41, 36,9 và 32,8 ms.
4. **`lec12-s03-04b`, `lec12-s03-04`, `lec12-s03-05`** – Cho sinh viên đếm trước khi gặp định lý, làm rõ hai hướng đếm sức chứa và giải thích giả thiết chiều cao của `takes` ở `lec12-s03-07`.
5. **`lec12-s03-09` đến `lec12-s03-14`** – Minh họa tạo gốc mới, kiểm tra liên kết lá bằng truy vấn khoảng sau chèn và dùng \(12<14<16\) để chứng minh chiều cao chính xác.

So với lần chấm trước, tôi tăng điểm rõ nhất ở ý đồ, mạch dẫn dắt, trực quan hóa và cân bằng trực giác–chứng minh. Điểm liên kết ví dụ–toán được giữ ở 8,9 vì phần chiều cao đã tốt hơn nhưng những thiếu sót ở chi phí truy vấn khoảng và giả thiết của `takes` vẫn chưa được giải quyết.

Ba tiêu chí có điều kiện dựa trên khả năng tự kể lại từ mặt trang vẫn chưa đủ cơ sở để đạt 9.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,8 |
| Mạch dẫn dắt | 8,4 |
| Trực quan hóa | 8,9 |
| Liên kết ví dụ–toán | 8,9 |
| Cân bằng trực giác–chứng minh | 9,3 |
| Từ lý thuyết đến thuật toán | 9,3 |
