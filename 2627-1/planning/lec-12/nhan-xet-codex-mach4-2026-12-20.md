# Nhận xét của Codex: mạch 4 "Chỉ mục băm", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 10 trang (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục băm" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s04-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo đánh giá mạch 4 – Chỉ mục băm

*Góc nhìn của sinh viên lần đầu học chỉ mục băm trên dữ liệu ngoài bộ nhớ.*

Báo cáo dựa trên 10 ảnh đính kèm theo đúng thứ tự trình chiếu và đối chiếu công thức với `mach.md`. Trang web không truy cập được trong lần kiểm tra này. Tệp `mach.md` không có dấu `⟨bấm k⟩`, vì vậy các nhận xét về bố cục dựa trên trạng thái cuối của trang, còn trình tự bấm dưới đây là đề xuất mới.

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em hiểu rằng tìm một bản ghi bằng B+-Tree trên bảng `takes` phải đọc tới năm khối, nên ta muốn có cách tìm chỉ cần đọc một khối. Băm tĩnh có thể làm được điều đó, nhưng khi dữ liệu tăng lên thì các thùng bị tràn và việc tìm kiếm lại trở nên tốn kém. Phần này giới thiệu băm mở rộng để giải quyết vấn đề ấy bằng cách tách thùng, rồi giải thích tại sao sau nhiều lần tách ta vẫn tìm đúng bản ghi.

Em còn hai điều chưa hiểu:

- Vì sao từ một khóa có thể biết ngay khối nào cần đọc, bỏ qua việc đi qua các tầng như B+-Tree — **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).
- Cách tìm này áp dụng cho những loại truy vấn nào, có thể thay B+-Tree trong mọi trường hợp hay không — **không rút ra được từ trang chiếu** (`lec12-s04-00`).

## 1.2. Các phương pháp và thuật toán

### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng em hiểu.** Chia dữ liệu vào một số thùng cố định, dùng khóa của bản ghi để xác định thùng cần tìm.

**Em kể lại cách chạy.**

1. Chuẩn bị sẵn tám thùng, đánh số từ 0 đến 7.
2. Với mã giảng viên cần tìm, cộng các chữ số rồi lấy phần dư khi chia cho tám.
3. Đến thùng có số thứ tự bằng phần dư đó.
4. Tìm bản ghi trong thùng.
5. Nếu chưa thấy và thùng có nối sang thùng tràn thì tìm tiếp ở đó.

Ví dụ, tìm 22222 thì đến thùng 2 và thấy ngay. Tìm 98345 thì đến thùng 5, phải đọc thêm thùng tràn mới thấy.

Khi chèn, em hiểu rằng nếu thùng chính đã đầy thì có thể nối thêm thùng tràn. Bản ghi 58583 làm phát sinh thùng tràn, còn 98345 tận dụng chỗ trống trong thùng tràn ấy.

**Vì sao giải quyết được vấn đề?** Nếu bản ghi nằm ngay trong thùng chính, chỉ cần đọc một khối. Nhược điểm là số thùng chính không đổi nên khi nhiều bản ghi cùng đi vào một thùng, chuỗi thùng tràn có thể dài ra.

**Khác B+-Tree ở đâu?** Em thấy số khối phải đọc có thể giảm từ năm xuống một. Cơ chế nào khiến chi phí tìm kiếm của hai phương pháp khác nhau như vậy — **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).

### B. Băm mở rộng — `lec12-s04-03`, `lec12-s04-04`

**Ý tưởng em hiểu.** Thay vì cứ nối thêm thùng tràn, khi một thùng đầy thì xem thêm một bit của mã băm để chia các bản ghi sang hai thùng.

**Em kể lại ba lần chèn đầu.**

1. Ban đầu chỉ có một thùng chứa được hai bản ghi.
2. Srinivasan và Wu được đưa vào thùng đó.
3. Mozart đến khi thùng đã đầy.
4. Nhìn vào bit đầu tiên của ba mã băm.
5. Mozart bắt đầu bằng 0 nên vào một thùng. Srinivasan và Wu bắt đầu bằng 1 nên vào thùng còn lại.
6. Từ bây giờ, nhìn bit đầu tiên là biết cần đi đến thùng nào.

**Vì sao giải quyết được vấn đề?** Thùng đầy được chia ra, tạo thêm chỗ chứa. Những lần tìm sau có thể đi thẳng đến một trong hai thùng.

**Khác băm tĩnh ở đâu?** Băm tĩnh giữ nguyên số thùng chính và nối thêm thùng tràn. Băm mở rộng có thể tạo thêm thùng chính và thay đổi số bit dùng để tìm thùng.

Nhưng em chưa giải thích được:

- Vì sao tiêu đề nói băm theo **khoa**, trong khi hình chỉ cho tên giảng viên và các dãy bit. Khoa của Mozart là gì, dãy `0011` được tạo từ đâu — **không rút ra được từ trang chiếu** (`lec12-s04-03`).
- Vì sao cần thêm một bảng địa chỉ nằm giữa mã băm và thùng dữ liệu, thay vì dùng các bit để đánh số thùng trực tiếp — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-04`).

### C. Tra cứu trong bảng băm mở rộng — `lec12-s04-03`, `lec12-s04-08`

**Ý tưởng em hiểu.** Dùng một số bit đầu của mã băm để chọn một dòng trong bảng địa chỉ, rồi đi theo mũi tên đến thùng chứa dữ liệu.

**Em kể lại cách tìm Mozart ở trang cuối của ví dụ.**

1. Mozart có mã bắt đầu bằng `0011`.
2. Bảng hiện dùng ba bit đầu nên em lấy `001`.
3. Tìm dòng `001` trong bảng địa chỉ.
4. Đi theo mũi tên đến thùng chứa Mozart.
5. Đọc thùng và tìm bản ghi cần lấy.

Em thấy bảng địa chỉ nằm trong bộ nhớ, còn các thùng nằm trên đĩa. Vì vậy, nếu thùng không tràn thì em chỉ cần đọc một thùng trên đĩa.

**Khác băm tĩnh ở đâu?** Nhiều dòng trong bảng địa chỉ có thể cùng dẫn đến một thùng. Chẳng hạn bốn dòng từ `000` đến `011` đều dẫn đến thùng Mozart.

Em chỉ hiểu rõ cách tổ chức này khi tới `lec12-s04-08`, tức là sau khi đã học định nghĩa, bất biến và thuật toán chèn.

### D. Chèn vào bảng băm mở rộng — `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng em hiểu.** Tìm thùng cần chèn, nếu đầy thì xem có thể dùng các địa chỉ đang có để chia thùng hay phải tạo thêm địa chỉ trước.

**Em kể lại cách chạy.**

1. Tra bảng để tìm thùng của bản ghi mới.
2. Nếu thùng còn chỗ thì chèn và kết thúc.
3. Nếu thùng đầy thì kiểm tra điều kiện trùng mã. Nếu thuộc trường hợp này thì dùng thùng tràn.
4. Nếu có thể tách và chỉ có một dòng địa chỉ dẫn đến thùng, nhân đôi bảng địa chỉ, sao chép các con trỏ.
5. Nếu đã có nhiều dòng dẫn đến thùng thì có thể bỏ qua bước nhân đôi.
6. Tạo thêm một thùng. Dùng bit tiếp theo để chia các dòng địa chỉ và các bản ghi thành hai nhóm.
7. Quay lại tra bảng để thử chèn bản ghi mới.

**Em hiểu các ví dụ như sau.**

- **Einstein.** Thùng chứa Srinivasan và Wu đã đầy, chỉ có một địa chỉ dẫn đến nó. Phải nhân đôi bảng rồi mới tách. Wu và Einstein về cùng một thùng, Srinivasan sang thùng kia.
- **El Said.** Thùng của Srinivasan còn chỗ nên chèn thẳng.
- **Gold.** Thùng của Wu và Einstein đã đầy. Lại nhân đôi và tách. Gold về cùng Einstein.
- **Katz.** Thùng của Srinivasan và El Said đã đầy, nhưng đã có hai địa chỉ `110` và `111` dẫn đến nó. Chỉ cần tách thùng. El Said ở `110`, Srinivasan và Katz ở `111`.

**Vì sao giải quyết được vấn đề?** Khi một thùng quá đông, ta có thể phân chia riêng thùng ấy. Các thùng khác vẫn giữ dữ liệu cũ.

**Điểm em chưa tự giải thích được.**

- “Thùng và v trùng mã” nghĩa là trùng với một bản ghi hay tất cả bản ghi trong thùng? Gold có cùng bốn bit với Einstein, Katz có cùng bốn bit với Srinivasan, nhưng cả hai lần đều không nối tràn. Điều kiện chính xác — **không rút ra được từ trang chiếu** (`lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`).
- Nếu xem thêm một bit mà tất cả bản ghi vẫn về cùng một phía thì chuyện gì xảy ra? Mũi tên “thử lại” cho thấy có lặp, nhưng một lần tách chưa giải quyết được thùng đầy sẽ trông như thế nào — **không rút ra được từ trang chiếu** (`lec12-s04-05`).
- Vì sao nhân đôi bảng địa chỉ mà không cần nhân đôi toàn bộ dữ liệu trên đĩa? Em có thể đoán từ các mũi tên ở ví dụ Einstein, nhưng quan hệ giữa chi phí trên bộ nhớ và trên đĩa — **không rút ra được từ trang chiếu** tại thời điểm thuật toán được giới thiệu (`lec12-s04-05`, `lec12-s04-06`).

## 1.3. Các công thức chính

### Chi phí tìm kiếm bằng băm tĩnh — `lec12-s04-01`

\[
(1+c)(t_S+t_T)
\]

Em hiểu:

- \(1\) là một khối chứa thùng chính.
- \(c\) là số thùng tràn nối với thùng chính.
- \(t_S+t_T\) là thời gian đọc một khối theo mô hình đang dùng.
- Nhân hai đại lượng này để tính tổng thời gian đọc các khối.

Với 98345:

\[
(1+1)(4+0{,}1)=8{,}2\ \text{ms}.
\]

Em đọc thùng chính và một thùng tràn, mỗi lần mất 4,1 ms.

Tuy nhiên:

- \(t_S\) và \(t_T\) lần lượt đo thao tác vật lý nào, tại sao mỗi khối đều cộng hai khoản này — **không rút ra được từ trang chiếu** (`lec12-s04-01`).
- Nếu tìm 15151 trong thùng 5 thì em đã thấy ngay ở khối đầu, nhưng thùng này vẫn có một thùng tràn. Tại sao công thức lại cho hai khối? Đây là chi phí trường hợp xấu nhất, chi phí tìm tất cả bản ghi hay chi phí của mọi lần tìm — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### Số khối khi bảng `takes` tăng — `lec12-s04-01`

\[
n_B=480,\qquad
\left\lceil\frac{100\,000/480}{25}\right\rceil=9=1+8.
\]

Em hiểu:

- 100.000 là tổng số bản ghi.
- 480 là số thùng chính cố định.
- Chia ra để biết trung bình mỗi thùng phải chịu bao nhiêu bản ghi.
- 25 có vẻ là số bản ghi một khối chứa được.
- Chia tiếp rồi làm tròn lên vì không thể cấp phát một phần của khối.
- Kết quả là một khối chính và tám khối tràn cho một thùng có tải bằng mức trung bình.

Ý nghĩa là bảng tăng đủ lớn thì băm tĩnh có thể mất lợi thế ban đầu.

Nguồn gốc của 480 và 25, đặc biệt vì sao hình bên cạnh một khối chỉ chứa hai bản ghi nhưng phép tính lại dùng 25 — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### Độ sâu toàn cục và cục bộ — `lec12-s04-03`, `lec12-s04-04`

- \(h(v)\) là mã băm của giá trị cần tra.
- \(g\) cho biết phải lấy bao nhiêu bit đầu để chọn một dòng của bảng địa chỉ.
- \(g_j\) cho biết thùng \(j\) được xác định bởi bao nhiêu bit đầu.

Em hiểu được định nghĩa bằng chữ. Nhưng ngay sau hai trang này, em chưa hình dung được một trường hợp trong đó hai số khác nhau và tại sao cần lưu cả hai.

Ý nghĩa của sự khác nhau giữa hai độ sâu tại thời điểm học định nghĩa — **không rút ra được từ trang chiếu** (`lec12-s04-04`). Đến ví dụ Einstein và Katz em mới nhìn thấy.

### Ba bất biến — `lec12-s04-04b`

\[
\text{(I1)}\qquad g_j\leq g.
\]

Một thùng không thể đòi hỏi nhiều bit để nhận diện hơn số bit bảng đang dùng để tra.

\[
\text{(I2)}\qquad 2^{g-g_j}.
\]

Đây là số dòng địa chỉ liên tiếp cùng trỏ đến thùng \(j\).

Em hiểu \(g-g_j\) là số bit còn được phép thay đổi mà vẫn đến cùng thùng. Mỗi bit có hai khả năng nên số địa chỉ được tính bằng lũy thừa của hai. Cách hiểu này rõ hơn khi em nhìn lại hình Mozart ở `lec12-s04-08`.

**(I3)** nói rằng mọi bản ghi trong thùng phải có phần đầu của mã băm khớp với phần đầu dùng để xác định thùng.

Ba điều trên giúp em biết bảng địa chỉ có đang dẫn đến đúng dữ liệu hay không.

Với Mozart:

\[
2^{1-1}=1.
\]

Bảng dùng một bit và thùng Mozart cũng cần một bit, nên chỉ có một địa chỉ dẫn đến thùng đó.

Hai trường hợp:

\[
g_j=g\Rightarrow 2^{g-g_j}=1,
\]

\[
g_j<g\Rightarrow 2^{g-g_j}\geq2.
\]

Em có thể dùng kết quả này để biết khi thùng đầy thì đã có đủ địa chỉ để chia thùng hay chưa. Tuy nhiên, mục đích ra quyết định này chưa được nói rõ ngay trên `lec12-s04-04b`.

### Bit dùng để tách thùng — `lec12-s04-05`

\[
g_j+1.
\]

Thùng cũ đã được xác định bằng một số bit đầu. Khi tách, em xem bit ngay sau các bit đó, đưa nhóm có bit 0 về một phía và nhóm có bit 1 về phía còn lại.

Em chưa thấy trên phần chữ của thuật toán dòng nào nói rõ độ sâu cục bộ của **cả hai thùng sau khi tách** sẽ được cập nhật thế nào — **không rút ra được từ trang chiếu** nếu chỉ đọc các bước thuật toán (`lec12-s04-05`). Có thể suy ra từ các hình ví dụ sau đó.

### Số địa chỉ khi chèn Einstein — `lec12-s04-06`

\[
2^{1-1}=1
\longrightarrow 2^{2-1}=2
\longrightarrow 2^{2-2}=1.
\]

Em hiểu:

1. Thùng đầy ban đầu có một địa chỉ.
2. Sau khi nhân đôi bảng, thùng đó có hai địa chỉ nhưng vẫn chứa hai bản ghi cũ.
3. Sau khi tách, mỗi thùng con có một địa chỉ.

Công thức cho thấy nhân đôi bảng và tách thùng là hai thao tác riêng biệt.

### Số địa chỉ khi chèn Katz — `lec12-s04-08`

\[
2^{3-2}=2\longrightarrow 2^{3-3}=1.
\]

Trước khi tách, thùng có hai địa chỉ. Sau khi tách, mỗi thùng con nhận một địa chỉ. Độ sâu toàn cục vẫn bằng ba.

\[
[\text{Mozart}]\colon 2^{3-1}=4.
\]

Thùng Mozart chỉ cần xác định bit đầu, hai bit còn lại có thể thay đổi, nên có bốn địa chỉ dẫn đến nó.

\[
4+1+1+1+1=8=2^3.
\]

Em cộng số địa chỉ của năm thùng để kiểm tra đã tính đủ tám dòng của bảng.

Đây là trang em hiểu rõ nhất công thức đếm số địa chỉ vì có thể đối chiếu trực tiếp từng số với các mũi tên.

### Điều kiện bảo toàn độ sâu — `lec12-s04-09`

\[
g_j<g\Rightarrow g_j+1\leq g.
\]

Nếu độ sâu của thùng còn nhỏ hơn độ sâu của bảng, ta có thể tăng độ sâu của thùng thêm một mà vẫn không vượt quá độ sâu của bảng.

Em hiểu đây là lý do có thể tách mà không nhân đôi trong ví dụ Katz.

Nhưng vì sao sau mọi phép nhân đôi và tách, số địa chỉ trỏ vào từng thùng vẫn chính xác, các địa chỉ vẫn liên tiếp và mọi bản ghi vẫn khớp tiền tố — **không rút ra được đầy đủ từ trang chiếu** (`lec12-s04-09`). Trang này chủ yếu nhắc lại các thao tác và nêu kết luận.

---

# 2. Đánh giá tổng thể dưới góc nhìn sinh viên

**Điểm mạnh nhất của mạch là chuỗi ví dụ Einstein – Gold – Katz. Điểm yếu lớn nhất là sinh viên phải học các khái niệm và công thức trước khi nhìn thấy tình huống khiến chúng trở nên cần thiết.**

Mạch hiện tại có cấu trúc hợp lý về mặt kiến thức:

> Băm tĩnh → Băm mở rộng → Định nghĩa → Bất biến → Thuật toán → Ví dụ → Chứng minh.

Tuy nhiên, quá trình hình thành hiểu biết của sinh viên có thể thuận lợi hơn theo trình tự:

> Thấy chi phí đọc đĩa → Thấy thùng tràn → Thử chia thùng → Phát hiện nhiều địa chỉ trỏ cùng thùng → Đặt tên hai độ sâu → Tự tìm ra quy tắc tách → Tổng quát hóa và chứng minh.

Hiện có ba khoảng cách đáng chú ý.

### Khoảng cách 1. Từ vấn đề đọc đĩa sang thao tác trên bit

`lec12-s04-00`, `lec12-s04-01`, `lec12-s04-03`

Phần mở đầu tạo động lực bằng số khối và mili giây. Nhưng khi sang băm mở rộng, bài giảng gần như chuyển hẳn sang bit, con trỏ và độ sâu.

Sinh viên dễ quên mục tiêu ban đầu là giảm số lần đọc đĩa.

### Khoảng cách 2. Từ định nghĩa sang hình dung

`lec12-s04-04`, `lec12-s04-04b`

Sinh viên vừa biết hai thuật ngữ mới đã phải xử lý ba bất biến và một công thức lũy thừa. Trong ví dụ duy nhất vừa xem, hai độ sâu lại bằng nhau.

Chưa có tình huống trực quan để sinh viên thấy vì sao cần phân biệt chúng.

### Khoảng cách 3. Từ công thức sang quyết định thuật toán

`lec12-s04-04b`, `lec12-s04-05`

Công thức quan trọng nhất của phần này trả lời một câu hỏi rất thực tế:

> **Thùng này đã có đủ địa chỉ để chia thành hai thùng chưa?**

Câu hỏi ấy hiện đang ẩn sau hai bất đẳng thức. Nếu đưa nó lên trước, sinh viên có thể tự suy ra phần lớn thuật toán.

---

# 3. Những chỗ cần sửa trước hết

## Ưu tiên 1. Làm rõ cơ chế giúp băm đọc được một khối

**Trang `lec12-s04-00`, `lec12-s04-01`, `lec12-s04-03`**

Câu mở đầu hiện cho biết kết quả nhưng chưa cho thấy nguyên nhân.

### Đề xuất hình mở đầu

Vẽ hai đường đi song song cho cùng một truy vấn tìm chính xác một khóa trên `takes`.

**Đường trên – B+-Tree**

- Một khóa cần tìm ở bên trái.
- Năm khối đĩa theo đường tìm kiếm của ví dụ trước.
- Mỗi lần đọc hiện một dấu đánh số từ 1 đến 5.
- Cuối đường ghi **5 lần đọc khối**.

**Đường dưới – Chỉ mục băm**

- Cùng khóa đó.
- Một ô tính hàm băm.
- Một ô xác định địa chỉ trong bộ nhớ.
- Một khối đĩa chứa kết quả.
- Cuối đường ghi **1 lần đọc khối nếu không tràn**.

Phân vùng rõ bộ nhớ và đĩa bằng nền màu nhẹ.

Có thể thay câu dẫn bằng:

> **Nếu đã biết chính xác khóa cần tìm, liệu ta có thể tính ra nơi chứa nó thay vì đi qua từng tầng của cây?**

Ghi chú ngắn rằng so sánh đang xét truy vấn bằng khóa và các giả thiết đọc khối của ví dụ `takes`. Điều này cũng tránh khiến sinh viên hiểu rằng băm thay thế được mọi chức năng của B+-Tree.

## Ưu tiên 2. Cho sinh viên nhìn thấy hai độ sâu khác nhau trước khi định nghĩa

**Trang `lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-06`**

Đây là thay đổi có tác động lớn nhất tới khả năng hiểu băm mở rộng.

### Đề xuất hình

Lấy trạng thái ngay sau lần tách khi chèn Einstein ở `lec12-s04-06`.

Vẽ bốn dòng địa chỉ và ba thùng:

```text
Bảng địa chỉ                 Các thùng dữ liệu

00 ─────┐
        ├───────────────► [ Mozart          ]
01 ─────┘

10 ─────────────────────► [ Wu | Einstein   ]

11 ─────────────────────► [ Srinivasan      ]
```

Đặt hai câu hỏi ngay trên hình:

- Muốn chọn một trong bốn dòng địa chỉ, cần đọc mấy bit?
- Muốn biết một bản ghi có thuộc thùng Mozart hay không, cần đọc mấy bit?

Sinh viên sẽ thấy:

- Cần hai bit để chọn dòng địa chỉ.
- Chỉ cần một bit để xác định thùng Mozart.
- Hai thùng còn lại cần hai bit.

Sau đó mới xuất hiện hai định nghĩa \(g\) và \(g_j\).

**Câu chốt nên giữ trên trang:**

> \(g\) cho biết bảng tra bao nhiêu bit. \(g_j\) cho biết riêng thùng này cần bao nhiêu bit để nhận diện.

Nên dùng màu tím cho độ sâu toàn cục và màu xanh lục cho độ sâu cục bộ như hệ màu hiện có.

## Ưu tiên 3. Biến công thức thành thao tác đếm được bằng mắt

**Trang `lec12-s04-04b`, `lec12-s04-08`**

Công thức

\[
2^{g-g_j}
\]

là cầu nối giữa cấu trúc dữ liệu và thuật toán. Hiện sinh viên phải tiếp nhận nó chủ yếu như một mệnh đề toán học.

### Đề xuất hình

Dùng ngay thùng Mozart khi bảng có tám địa chỉ.

```text
Tiền tố cố định     Hai bit tự do

       0                 00    ──┐
       0                 01    ──┤
       0                 10    ──┼──► [ Mozart ]
       0                 11    ──┘
```

- Tô xanh bit đầu tiên.
- Tô nhạt hai bit được thay đổi.
- Dùng ngoặc ôm bốn dòng và ghi **4 địa chỉ, cùng một thùng**.

Cho hiện lần lượt:

\[
0**\quad\longrightarrow\quad
000,\ 001,\ 010,\ 011
\]

\[
\underbrace{3}_{\text{bit tra bảng}}
-
\underbrace{1}_{\text{bit cố định}}
=
\underbrace{2}_{\text{bit tự do}}
\]

\[
2^2=4\ \text{địa chỉ}.
\]

Sau ví dụ cụ thể mới tổng quát hóa thành \(2^{g-g_j}\).

Cuối trang, thay hai dòng suy luận thuần ký hiệu bằng hai kết luận gắn với hành động:

- **Một địa chỉ** → muốn tách phải tạo thêm địa chỉ.
- **Từ hai địa chỉ trở lên** → đã có thể chia các địa chỉ thành hai nhóm.

Áp dụng khi thùng đầy và các mã băm còn phân biệt được.

## Ưu tiên 4. Sửa điều kiện xử lý trùng mã

**Trang `lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`**

Đây là điểm dễ dẫn tới hiểu sai thuật toán nhất.

Nút quyết định hiện ghi:

> thùng và \(v\) trùng mã?

Trong khi Gold và Einstein cùng hiện `1001`, Katz và Srinivasan cùng hiện `1111`.

Sinh viên có lý do chính đáng để chọn phương án nối thùng tràn trong câu hỏi Katz nếu hiểu rằng chỉ cần trùng với một bản ghi.

### Đề xuất sửa

Đổi nút quyết định thành:

> **Mọi bản ghi trong thùng và bản ghi mới đều có cùng toàn bộ mã băm?**

Ghi rõ trên các hình ví dụ rằng bốn bit đang hiển thị là bốn bit đầu của mã băm, nếu đó là quy ước được sử dụng.

Thêm hai hình nhỏ đối chiếu.

**Trường hợp vẫn tách được**

```text
Thùng đầy: [ Wu 1010 | Einstein 1001 ]
Chèn thêm: Gold 1001

Bit thứ ba khác nhau
        ↓
100 → [ Einstein | Gold ]
101 → [ Wu              ]
```

**Trường hợp phải dùng thùng tràn**

```text
Thùng đầy: [ A | B ]
Chèn thêm: C

h(A), h(B), h(C) giống nhau trên toàn bộ mã băm
        ↓
[ A | B ] ───► [ C |   ]
```

Câu chốt:

> Trùng mã với một bản ghi vẫn có thể tách thùng. Khi mọi mã băm đều giống hệt nhau, xem thêm bit cũng không phân chia được chúng.

## Ưu tiên 5. Phân biệt số thùng tràn với số khối thực sự phải đọc

**Trang `lec12-s04-01`**

Chính hình hiện có đủ dữ liệu để minh họa điểm này rất tốt.

Cho sinh viên tìm lần lượt ba khóa:

- **22222** → đọc một khối.
- **15151** → đọc một khối dù thùng 5 có thùng tràn.
- **98345** → đọc hai khối.

Trong mỗi lượt, chỉ làm nổi những khối thực sự được đọc.

Nếu tiếp tục dùng \(c\) là số thùng tràn của cả chuỗi, nên ghi rõ:

\[
T_{\text{đọc hết chuỗi}}
=(1+c)(t_S+t_T).
\]

Hoặc dùng \(k\) là số khối thực sự phải đọc cho truy vấn đang xét:

\[
T=k(t_S+t_T).
\]

Bổ sung chú thích ngay dưới công thức theo mô hình chi phí truy cập đĩa của bài:

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.

Như vậy sinh viên có thể nhìn đường đi trên hình, đếm khối rồi tự lập phép tính.

---

# 4. Góp ý chi tiết theo từng trang

## `lec12-s04-00` — Chỉ mục băm

**Điểm tốt.** Có mục tiêu định lượng ngay từ đầu bằng so sánh năm khối và một khối.

**Vấn đề.** Câu mở đầu đồng thời đưa ra cả lợi ích, điều kiện và cách xử lý khi tăng trưởng. Sinh viên chưa biết thùng là gì nên khó hình dung.

**Đề xuất.**

- Đặt câu hỏi tìm kiếm chính xác một khóa làm tiêu đề phụ.
- Vẽ hai đường đi B+-Tree và băm như đề xuất ở trên.
- Giữ lại một câu hỏi dẫn sang trang tiếp theo:

> Nếu nhiều khóa cùng được đưa đến một khối thì sao?

## `lec12-s04-01` — Băm tĩnh

**Điểm tốt.** Có hình dữ liệu cụ thể, có truy vấn một khối, hai khối và có phép tính chi phí.

**Vấn đề.** Trang đang chứa hai ví dụ khác nhau về quy mô và sức chứa, cùng hai loại phép tính. Hình minh họa lại khá nhỏ so với diện tích dành cho công thức.

Đặc biệt, sinh viên chưa thực hiện phép băm nào trước khi gặp công thức chi phí.

**Đề xuất chia thành hai nhịp hoặc hai trang.**

### Nhịp A – Từ khóa đến khối

Phóng lớn hình tám thùng.

Cho hiện phép tính:

\[
h(98345)=(9+8+3+4+5)\bmod8=5.
\]

Sau đó lần lượt làm sáng thùng 5 và thùng tràn. Cuối cùng mới hiện phép tính 8,2 ms.

### Nhịp B – Khi dữ liệu tăng

Dành riêng một hình cho `takes`, ghi rõ:

- 480 thùng chính cố định.
- Mỗi khối chứa 25 bản ghi.
- Tổng cộng 100.000 bản ghi.
- Giả sử phân bố đều.

Vẽ một chuỗi gồm một khối chính và tám khối tràn, với khối cuối chưa đầy.

Cho hiện:

\[
100\,000/480\approx208{,}3
\]

rồi mới chuyển sang:

\[
\lceil208{,}3/25\rceil=9.
\]

Nên gọi đây là số khối cần cho **một thùng có tải bằng mức trung bình**, tránh đồng nhất với số khối đọc trung bình của mọi truy vấn.

Câu chuyển trang:

> Thay vì nối thêm khối thứ mười, ta có thể chia thùng này thành hai thùng dễ tìm hơn không?

## `lec12-s04-03` — Ba lần chèn đầu

**Điểm tốt.** Thùng có sức chứa hai là lựa chọn phù hợp để minh họa. Trạng thái trước và sau Mozart khá dễ đối chiếu.

**Vấn đề.**

- Tiêu đề nói ba lần chèn nhưng hình tập trung vào lần thứ ba.
- Chưa giải thích quan hệ giữa tên giảng viên, khoa và mã băm.
- Khái niệm bảng địa chỉ được giới thiệu bằng một câu tương đối dài.

**Đề xuất.**

Cho hiện ba trạng thái liên tiếp:

```text
[ Srinivasan |            ]

[ Srinivasan | Wu         ]

[ Srinivasan | Wu         ]  ← Mozart đến, hết chỗ
```

Tiếp theo phóng lớn ba mã, chỉ tô bit đầu:

```text
1 111    Srinivasan
1 010    Wu
0 011    Mozart
```

Đặt câu hỏi trước khi tách:

> Chỉ nhìn một bit, ta đã chia được ba bản ghi thành hai nhóm chưa?

Sau khi tách mới vẽ bảng địa chỉ và hai mũi tên.

Bổ sung một chú thích về dữ liệu đầu vào, chẳng hạn:

> Mỗi bản ghi được biểu diễn bằng tên giảng viên. Dãy bit bên cạnh là bốn bit đầu của giá trị băm theo khoa.

Nếu có dữ liệu khoa tương ứng, nên minh họa ít nhất một đường chuyển đổi từ khoa sang mã băm.

## `lec12-s04-04` — Độ sâu toàn cục và cục bộ

**Điểm tốt.** Định nghĩa ngắn, ký hiệu nhất quán.

**Vấn đề.** Đây là trang trống nhiều nhất nhưng lại chứa hai khái niệm khó phân biệt nhất.

**Đề xuất.** Dùng hình bốn địa chỉ, ba thùng sau Einstein. Cho sinh viên tự trả lời hai câu hỏi về số bit trước khi hiện định nghĩa.

Nên bổ sung ngay công thức kích thước bảng:

\[
\text{Số mục của bảng địa chỉ}=2^g.
\]

Hiện quan hệ này chỉ xuất hiện rõ ở phép kiểm tra cuối ví dụ Katz.

## `lec12-s04-04b` — Bất biến

**Điểm tốt.** Ba bất biến được phát biểu rõ, có phân màu ký hiệu và đưa ra hai trường hợp quan trọng.

**Vấn đề.** Ví dụ \(2^{1-1}=1\) quá đơn giản để giải thích sức mạnh của công thức. Sinh viên chưa thấy vai trò của phần số mũ.

**Đề xuất.**

Dùng cùng một hình có tám địa chỉ, tô lần lượt ba nhóm:

```text
0**  → 4 địa chỉ
11*  → 2 địa chỉ
100  → 1 địa chỉ
```

Sau đó gắn từng bất biến vào một đặc điểm của hình:

- I1 – Số bit cố định không vượt quá số bit của dòng địa chỉ.
- I2 – Đếm những mũi tên cùng dẫn đến một thùng.
- I3 – So phần đầu của mã băm trong thùng với phần đầu của các địa chỉ.

Chuyển phần trình bày trang từ “ba điều phải nhớ” thành “ba điều có thể kiểm tra trên hình”.

## `lec12-s04-05` — Thuật toán chèn

**Điểm tốt.** Lưu đồ có đầy đủ nhánh còn chỗ, xử lý tràn, nhân đôi, tách và thử lại.

**Vấn đề.** Phần chữ chỉ mô tả hai bước trong khi lưu đồ có nhiều quyết định hơn. Sinh viên đọc phần chữ dễ bỏ qua nhánh quan trọng. Lưu đồ bị thu nhỏ và các nhãn khá khó đọc.

**Đề xuất.** Dùng gần toàn bộ chiều ngang cho lưu đồ, ưu tiên cách diễn đạt bằng hành động:

```text
Tìm thùng cần chèn
         ↓
      Còn chỗ? ── Có ──► Chèn, kết thúc
         │
       Không
         ↓
Mọi mã băm giống hệt nhau?
         ├── Có ───────► Dùng thùng tràn
         │
       Không
         ↓
Chỉ có một địa chỉ trỏ tới thùng?
         ├── Có ───────► Nhân đôi bảng địa chỉ
         │                         │
       Không                       │
         └────────────┬────────────┘
                      ↓
      Tách thùng theo bit tiếp theo
                      ↓
                 Tra lại
```

Bên cạnh câu hỏi về số địa chỉ, đặt nhỏ \(g_j=g\). Như vậy sinh viên hiểu điều kiện bằng lời trước khi học cách kiểm tra bằng ký hiệu.

Bổ sung hai chú thích:

- Nhân đôi bảng làm tăng \(g\) thêm một, giữ nguyên các thùng dữ liệu.
- Tách thùng làm tăng độ sâu cục bộ của cả hai thùng con thêm một.

## `lec12-s04-06` — Einstein, El Said, Gold

**Điểm tốt.** Đây là một trong những trang có giá trị giảng dạy cao nhất. Ba khung trước, sau nhân đôi và sau tách thể hiện đúng sự khác biệt giữa hai thao tác.

**Vấn đề.** Ba khung, một chuỗi công thức và ba hàng bảng cùng cạnh tranh sự chú ý. Einstein được giải thích bằng hình, trong khi Gold cần thêm một lần nhân đôi nhưng chỉ được mô tả bằng chữ.

**Đề xuất.**

Giữ lại ba khung Einstein và đặt con số tương ứng ngay bên dưới từng khung:

- Khung 1 — **1 địa chỉ, 1 thùng đầy**.
- Khung 2 — **2 địa chỉ, vẫn 1 thùng đầy**.
- Khung 3 — **Mỗi thùng con nhận 1 địa chỉ**.

Đặt từng phần của chuỗi

\[
2^{1-1}=1\quad\longrightarrow\quad
2^{2-1}=2\quad\longrightarrow\quad
2^{2-2}=1
\]

thẳng hàng với ba khung.

Dùng màu để phân biệt hai thao tác:

- Nhân đôi chỉ làm sáng những dòng địa chỉ mới.
- Tách chỉ làm sáng thùng mới, những con trỏ đổi hướng và bản ghi di chuyển.

Với El Said và Gold, nên có thêm một lượt hình cho thấy bảng chuyển từ bốn sang tám địa chỉ. Đây cũng là cách chuẩn bị trạng thái ban đầu của câu hỏi Katz.

## `lec12-s04-07` — Câu hỏi Katz

**Điểm tốt.** Đây là câu hỏi kiểm tra đúng chỗ khó nhất của thuật toán. Các phương án nhiễu phản ánh những nhầm lẫn có thể xảy ra.

**Vấn đề.** Sinh viên có thể chọn đúng bằng cách nhớ điều kiện so sánh độ sâu nhưng chưa thực sự hiểu cơ chế.

**Đề xuất.** Giữ nguyên bốn phương án và yêu cầu sinh viên trả lời thêm ba câu ngắn trước khi chọn:

1. Katz đi đến dòng địa chỉ nào?
2. Thùng đó còn chỗ không?
3. Có bao nhiêu dòng đang cùng trỏ đến thùng này?

Chỉ sau khi sinh viên dự đoán mới làm sáng `110`, `111` và hai mũi tên chung đích.

Có thể bổ sung câu hỏi phụ:

> Thùng Wu còn chỗ. Vì sao không thể đưa Katz sang đó?

Câu này kiểm tra trực tiếp I3 và giúp sinh viên hiểu tại sao không thể tùy ý tận dụng mọi ô trống.

## `lec12-s04-08` — Lời giải Katz

**Điểm tốt.** Đây là trang kết nối hình, công thức và kết quả tốt nhất trong mạch. Việc phân biệt bộ nhớ và đĩa rất hữu ích.

**Vấn đề.** Trang đang giải quyết đồng thời ba việc:

- Trả lời câu hỏi Katz.
- Giải thích bốn địa chỉ của Mozart.
- Kiểm tra tổng số địa chỉ.

Đường tra Mozart còn được nhấn mạnh khá mạnh trong khi tiêu đề là chèn Katz. Biểu thức \(g_j<g\) bị xuống dòng giữa chừng, làm ngắt mạch đọc.

**Đề xuất trình tự bấm.**

1. Giữ nguyên hình trước khi chèn Katz.
2. Tô hai địa chỉ `110`, `111`.
3. Khoanh bit thứ ba của Srinivasan, El Said và Katz.
4. Tách thành hai thùng và chuyển từng bản ghi đến đúng vị trí.
5. Hiện phép tính \(2^{3-2}=2\to2^{3-3}=1\).
6. Sau khi hoàn tất Katz mới chuyển sự chú ý sang Mozart và phép kiểm tra tổng.

Nên đưa dòng chốt lên đầu:

> **Hai địa chỉ đã có sẵn. Chỉ cần tách thùng.**

Phần tra cứu Mozart có thể chuyển lên trước, khi giới thiệu hai độ sâu, để tận dụng giá trị giải thích của hình này sớm hơn.

## `lec12-s04-09` — Ý tưởng chứng minh

**Điểm tốt.** Mạch có kết thúc bằng lập luận đúng đắn của thuật toán, giới hạn phạm vi rõ ở trường hợp chỉ chèn.

**Vấn đề.** Bốn dòng chứng minh hiện quá cô đọng. Sinh viên dễ đọc chúng như bản tóm tắt thuật toán. Công thức duy nhất trên trang chủ yếu giải thích I1.

**Đề xuất.** Dùng hình minh họa hai phép biến đổi quan trọng nhất.

### Khi nhân đôi bảng

```text
Trước                 Sau

0 → A                 00 → A
                      01 → A

1 → B                 10 → B
                      11 → B
```

Giải thích mỗi địa chỉ cũ sinh ra hai địa chỉ mới cùng trỏ đến thùng cũ.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Số địa chỉ tăng gấp đôi đúng như số mũ dự đoán. Các bản ghi chưa di chuyển nên tiền tố của chúng vẫn khớp.

### Khi tách thùng

```text
Trước                 Sau

110 ──┐               110 → [ El Said ]
      ├→ B
111 ──┘               111 → [ Srinivasan | Katz ]
```

Giải thích các địa chỉ và bản ghi đều được chia theo cùng một bit.

\[
2^{g-(g_j+1)}
=\frac{1}{2}2^{g-g_j}.
\]

Mỗi thùng con nhận một nửa số địa chỉ. Các địa chỉ vẫn liên tiếp vì được nhóm theo cùng một tiền tố.

Kết thúc bằng câu hỏi trở lại động lực ban đầu:

> Sau mọi lần nhân đôi và tách, vì sao ta vẫn có thể tính địa chỉ rồi đọc đúng thùng chứa bản ghi?

Câu trả lời chính là ba bất biến vừa được bảo toàn.

---

# 5. Đề xuất tổ chức lại mạch trình bày

Có thể giữ nguyên hầu hết hình và ví dụ hiện tại, chủ yếu thay đổi thời điểm xuất hiện của chúng.

## Chặng 1. Vì sao cần băm?

**Dùng `lec12-s04-00`, `lec12-s04-01`.**

- So sánh đường tìm kiếm năm khối với một khối.
- Cho sinh viên tự tính địa chỉ của 98345.
- Thực hiện tìm kiếm trên hình.
- Tăng quy mô `takes` và nhìn thấy chuỗi chín khối.

Câu hỏi chuyển tiếp:

> Có thể ngăn chuỗi thùng tràn cứ dài thêm bằng cách nào?

## Chặng 2. Tự khám phá cách chia thùng

**Dùng `lec12-s04-03` và phần đầu `lec12-s04-06`.**

- Chèn Mozart, dùng bit đầu tiên để chia.
- Chèn Einstein, phát hiện cần thêm một bit.
- Nhân đôi bảng rồi chỉ tách thùng đầy.
- Quan sát thùng Mozart không thay đổi mặc dù bảng địa chỉ lớn lên.

Câu hỏi chuyển tiếp:

> Vì sao bảng đã dùng hai bit mà thùng Mozart vẫn chỉ cần một bit?

## Chặng 3. Đặt tên và tổng quát hóa

**Dùng `lec12-s04-04`, `lec12-s04-04b` và một phần hình `lec12-s04-08`.**

- Định nghĩa hai độ sâu trên chính hình vừa thực hiện.
- Đếm các địa chỉ cùng trỏ đến một thùng.
- Nhận ra quy luật về số bit tự do.
- Tổng quát thành ba bất biến.

Câu hỏi chuyển tiếp:

> Khi thùng đầy, làm sao biết có cần nhân đôi bảng?

## Chặng 4. Từ quy luật đến thuật toán

**Dùng `lec12-s04-05`, phần còn lại của `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`.**

- Tổng hợp thành lưu đồ.
- Dùng El Said kiểm tra nhánh còn chỗ.
- Dùng Gold kiểm tra nhánh nhân đôi rồi tách.
- Dùng Katz kiểm tra nhánh chỉ tách.
- Thêm một ví dụ mã băm hoàn toàn trùng nhau để kiểm tra nhánh dùng thùng tràn.

Sinh viên khi đó đã thấy đầy đủ bốn tình huống chính của thuật toán.

## Chặng 5. Vì sao thuật toán luôn tìm đúng?

**Dùng `lec12-s04-09`.**

- Kiểm tra điều kiện ban đầu.
- Kiểm tra tác động của nhân đôi và tách lên các địa chỉ.
- Giải thích việc bảo toàn tiền tố.
- Thực hiện lại một truy vấn từ khóa đến khối đĩa để khép mạch.

---

# 6. Đề xuất quy ước trực quan xuyên suốt

## Giữ một ngôn ngữ hình ảnh thống nhất

Áp dụng từ `lec12-s04-03` đến `lec12-s04-09`.

- **Tím** cho độ sâu toàn cục và phần bảng địa chỉ.
- **Xanh lục** cho độ sâu cục bộ và tiền tố xác định thùng.
- **Cam** cho bit mới được sử dụng khi tách.
- **Viền đậm** cho thùng đang thao tác.
- **Nét đứt** cho bản ghi đang chờ chèn.
- **Nền nhạt riêng biệt** cho vùng bộ nhớ và vùng đĩa.

Hệ màu hiện tại đã có phần lớn các yếu tố này. Cần sử dụng nhất quán hơn ở tất cả hình.

## Giữ vị trí các đối tượng ổn định

Áp dụng cho `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`.

Khi nhân đôi hoặc tách, giữ nguyên vị trí tương đối của những thùng không thay đổi. Chỉ làm nổi các con trỏ đổi hướng và bản ghi di chuyển.

Sinh viên sẽ quan sát được chi phí và phạm vi của từng thao tác.

## Ưu tiên hình lớn hơn công thức ở lần tiếp xúc đầu tiên

Áp dụng đặc biệt cho `lec12-s04-01`, `lec12-s04-03`, `lec12-s04-05`.

Các hình hiện chứa những chi tiết sinh viên bắt buộc phải đọc được như tên, bit, số thứ tự thùng và nhãn con trỏ. Khi hình chỉ chiếm một phần nhỏ bên phải, các chi tiết này khó theo dõi từ cuối phòng học.

Nên dành khoảng hai phần ba diện tích nội dung cho hình ở các trang mô phỏng thuật toán. Công thức xuất hiện sau khi sinh viên đã thực hiện được thao tác tương ứng trên hình.

---

# 7. Kết luận và chấm điểm

Mạch hiện tại có nền tảng nội dung tốt, đặc biệt ở việc lựa chọn chuỗi ví dụ và xây dựng bất biến. Sinh viên chăm chú có thể lần theo thuật toán và giải được bài Katz. Tuy nhiên, khả năng tự giải thích vì sao thuật toán được thiết kế như vậy còn phụ thuộc khá nhiều vào lời giảng.

Nếu chỉ thực hiện ba thay đổi, tôi đề xuất ưu tiên:

1. **Đưa hình phân biệt bộ nhớ và đĩa lên đầu mạch**, giúp sinh viên luôn nhớ mục tiêu giảm số khối phải đọc (`lec12-s04-00`, `lec12-s04-03`).
2. **Cho xem trường hợp hai độ sâu khác nhau trước khi dạy định nghĩa và bất biến**, rồi suy ra công thức bằng cách đếm mũi tên (`lec12-s04-04`, `lec12-s04-04b`, `lec12-s04-06`).
3. **Làm rõ điều kiện trùng toàn bộ mã băm và gắn từng nhánh thuật toán với một ví dụ**, giúp sinh viên có thể tự chạy thuật toán với dữ liệu mới (`lec12-s04-05` đến `lec12-s04-08`).

Điểm dưới đây đánh giá phiên bản hiện tại, dựa trên khả năng tự học từ mặt trang chiếu.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
