# Nhận xét của Codex: mạch 4 "Chỉ mục băm", Bài 12 (2026-12-20)

- Nguồn: `codex exec` (gói ChatGPT), model mặc định của cấu hình Codex, mức suy luận high; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `40efb49` cộng thay đổi chưa commit; 10 trang (lec12-s04-00, lec12-s04-01, lec12-s04-03, lec12-s04-04, lec12-s04-04b, lec12-s04-05, lec12-s04-06, lec12-s04-07, lec12-s04-08, lec12-s04-09).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-codex-mach4-2026-12-20.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chỉ mục băm" (mạch 4) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/4

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Báo cáo đánh giá sau chỉnh sửa – Mạch 4. Chỉ mục băm

*Bài 12 – Giải thuật nền tảng của Khoa học dữ liệu, học kỳ 1, 2026–2027.*

Báo cáo dựa trên 10 ảnh theo đúng thứ tự trình chiếu, đối chiếu công thức với `mach.md` và đánh giá mức độ thực hiện các đề xuất trong `nhan-xet-truoc.md`. Tôi không truy cập được trang web trong lần kiểm tra này. Tệp `mach.md` hiện không có dấu `⟨bấm k⟩`, nên các nhận xét về bố cục dựa trên trạng thái cuối của trang. Những trình tự bấm được nêu dưới đây là đề xuất.

# 1. Kể lại như sinh viên

## 1.1. Ý đồ của phần này

Em hiểu rằng trong ví dụ bảng `takes`, tìm bằng B+-Tree phải đọc năm khối, nên ta muốn tìm cách giảm xuống còn một khối. Băm tĩnh làm được điều đó khi thùng không tràn, nhưng khi dữ liệu tăng thì chuỗi thùng tràn có thể khiến việc tìm kiếm lại tốn nhiều lần đọc đĩa. Phần này giới thiệu băm mở rộng để chia những thùng quá đầy, rồi chứng minh rằng sau nhiều lần thay đổi cấu trúc, ta vẫn tìm đến đúng thùng.

Em còn hai điều chưa giải thích được.

- Vì sao từ khóa tìm kiếm có thể biết ngay khối cần đọc, trong khi B+-Tree phải đọc năm khối — **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).
- Lợi ích này áp dụng cho loại truy vấn nào, liệu có thể thay B+-Tree bằng băm trong mọi trường hợp hay không — **không rút ra được từ trang chiếu** (`lec12-s04-00`).

## 1.2. Các phương pháp và thuật toán

### A. Băm tĩnh — `lec12-s04-01`

**Ý tưởng em hiểu.** Chuẩn bị sẵn một số thùng cố định và dùng khóa của bản ghi để tính xem bản ghi thuộc thùng nào.

**Em kể lại cách tìm một bản ghi.**

1. Có tám thùng chính, đánh số từ 0 đến 7. Mỗi thùng trong hình chứa được hai bản ghi.
2. Lấy mã giảng viên cần tìm, cộng các chữ số rồi lấy phần dư khi chia cho tám.
3. Đến thùng có số thứ tự bằng phần dư vừa tính.
4. Tìm bản ghi trong thùng đó.
5. Nếu chưa thấy và còn thùng tràn nối tiếp thì sang thùng tràn tìm tiếp.

Chẳng hạn, tìm 22222 thì đến thùng 2 và thấy ngay. Tìm 98345 thì đến thùng 5, ở đó đã có 15151 và 33456, phải sang thùng tràn mới thấy.

**Em kể lại cách chèn khi thùng đầy.**

- Khi 58583 đến, thùng 5 đã đầy nên phải nối thêm một thùng.
- Khi 98345 đến, thùng tràn vừa tạo còn chỗ nên đặt bản ghi vào đó.

**Vì sao giải quyết được vấn đề?** Khi bản ghi nằm trong thùng chính, em chỉ cần đọc một khối. Khi số bản ghi tăng mà số thùng chính giữ nguyên, em có thể phải đọc nhiều khối liên tiếp.

**Khác B+-Tree ở đâu?** Em thấy sự khác biệt về số khối phải đọc. Cơ chế dẫn đến sự khác biệt ấy chưa được trình bày trực tiếp trên hình — **không rút ra được từ trang chiếu** (`lec12-s04-00`, `lec12-s04-01`).

### B. Băm mở rộng — `lec12-s04-03`, `lec12-s04-04`

**Ý tưởng em hiểu.** Khi một thùng đầy, xem thêm một bit của mã băm để chia các bản ghi sang hai thùng và dùng bảng địa chỉ để tìm đến chúng.

**Em kể lại ba lần chèn đầu.**

1. Ban đầu chỉ có một thùng, chứa được hai bản ghi.
2. Srinivasan và Wu vào thùng đó.
3. Mozart đến khi thùng đã đầy.
4. Xem bit đầu tiên của mã băm của ba bản ghi.
5. Mozart bắt đầu bằng 0 nên vào một thùng. Srinivasan và Wu bắt đầu bằng 1 nên vào thùng còn lại.
6. Bảng địa chỉ bây giờ có hai dòng. Dòng 0 dẫn đến thùng Mozart, dòng 1 dẫn đến thùng Srinivasan và Wu.

**Vì sao giải quyết được vấn đề?** Sau khi chia, các bản ghi được phân bố sang hai thùng. Lần tìm tiếp theo có thể chọn thùng dựa vào bit đầu tiên.

**Khác băm tĩnh ở đâu?** Băm tĩnh giữ số thùng chính cố định và nối thêm thùng tràn. Băm mở rộng cho phép tăng số thùng chính và thay đổi số bit dùng để tra bảng.

Em vẫn chưa hiểu hai điểm.

- Vì sao gọi là băm theo khoa trong khi hình chỉ cho tên giảng viên và dãy bit? Khoa của Mozart là gì và từ khoa đó làm sao thu được `0011` — **không rút ra được từ trang chiếu** (`lec12-s04-03`).
- Vì sao phải đặt thêm bảng địa chỉ ở giữa mã băm và thùng dữ liệu? Ngay tại lần chia đầu tiên, em thấy hoàn toàn có thể đánh số hai thùng là 0 và 1 — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-04`). Đến các ví dụ sau em mới thấy nhiều địa chỉ có thể cùng dẫn đến một thùng.

### C. Tra cứu trong bảng băm mở rộng — `lec12-s04-03`, `lec12-s04-08`

**Ý tưởng em hiểu.** Đọc một số bit đầu của mã băm để chọn một dòng trong bảng địa chỉ, rồi đi theo con trỏ đến thùng dữ liệu.

**Em kể lại cách tra bản ghi Mozart ở cuối ví dụ.**

1. Mã băm được minh họa bên cạnh Mozart bắt đầu bằng `0011`.
2. Bảng đang dùng ba bit đầu để tra nên em lấy `001`.
3. Em tìm dòng `001` trong bảng địa chỉ.
4. Đi theo mũi tên đến thùng Mozart.
5. Đọc thùng và tìm bản ghi cần lấy.

Trên hình, bảng địa chỉ nằm trong bộ nhớ, các thùng nằm trên đĩa. Vì vậy em hiểu rằng trong tình huống này, dù phải tra bảng địa chỉ trước, em vẫn chỉ đọc một khối trên đĩa.

**Khác băm tĩnh ở đâu?** Với băm mở rộng, nhiều dòng địa chỉ có thể cùng chỉ đến một thùng. Bốn dòng từ `000` đến `011` đều dẫn đến thùng Mozart.

Em thấy đây là lần đầu tiên trong mạch mà em có thể giải thích tương đối đầy đủ đường đi từ mã băm đến khối đĩa. Tuy nhiên, em đã phải học gần hết phần chèn trước khi nhìn thấy đường đi này.

### D. Chèn vào bảng băm mở rộng — `lec12-s04-05` đến `lec12-s04-08`

**Ý tưởng em hiểu.** Tìm thùng cần chèn, nếu thùng đầy thì xem có thể chia bằng các địa chỉ đang có hay phải tạo thêm địa chỉ trước.

**Em kể lại thuật toán bằng lời.**

1. Dùng mã băm của bản ghi mới để tra bảng và tìm thùng đích.
2. Nếu thùng còn chỗ thì đưa bản ghi vào và kết thúc.
3. Nếu thùng đầy, kiểm tra xem cả thùng và bản ghi mới có cùng mã băm hay không. Nếu có thì dùng thùng tràn.
4. Nếu có thể tách nhưng chỉ có một dòng địa chỉ dẫn đến thùng, nhân đôi bảng địa chỉ và sao chép các con trỏ.
5. Nếu đã có nhiều dòng địa chỉ dẫn đến thùng thì bỏ qua bước nhân đôi.
6. Tạo thêm một thùng. Dùng bit tiếp theo để chia các dòng địa chỉ và các bản ghi thành hai nhóm.
7. Quay lại tra bảng và thử chèn bản ghi mới.

**Em có thể theo dõi bốn trường hợp cụ thể.**

- **Einstein** đến một thùng đầy chỉ có một địa chỉ. Phải nhân đôi bảng rồi tách. Wu và Einstein về thùng `10`, Srinivasan về thùng `11`.
- **El Said** đến thùng `11` còn chỗ nên chèn thẳng.
- **Gold** đến thùng `10` đã đầy. Phải nhân đôi bảng và tách tiếp. Einstein và Gold về `100`, Wu về `101`.
- **Katz** đến thùng chứa Srinivasan và El Said. Thùng đã đầy nhưng có hai địa chỉ `110` và `111` cùng dẫn đến nó. Chỉ cần tách thùng. El Said về `110`, Srinivasan và Katz về `111`.

**Vì sao giải quyết được vấn đề?** Khi một thùng quá đông, ta có thể chia riêng thùng đó. Các thùng khác vẫn giữ những bản ghi cũ ngay cả khi bảng địa chỉ lớn lên.

**Những điểm em chưa tự chạy được với dữ liệu mới**

- Em hiểu phải kiểm tra *cả thùng* đã cùng mã với bản ghi mới hay chưa. Tuy nhiên, bốn bit đang nhìn thấy có đủ để kết luận các mã băm giống hệt nhau hay không — **không rút ra được từ trang chiếu** (`lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`).
- Nếu chia theo bit tiếp theo mà mọi bản ghi vẫn vào cùng một thùng thì trạng thái sau lần chia đó trông như thế nào, thuật toán phải lặp thêm ra sao — **không rút ra được từ trang chiếu** (`lec12-s04-05`).
- Khi đã có thùng tràn rồi lại gặp một bản ghi có mã khác và có thể tách, các bản ghi trong chuỗi tràn được xử lý thế nào — **không rút ra được từ trang chiếu** (`lec12-s04-05`).

## 1.3. Các công thức chính

### A. Từ mã giảng viên đến số hiệu thùng — `lec12-s04-01`

\[
h(98345)=(9+8+3+4+5)\bmod 8=5.
\]

Em hiểu rằng:

- `98345` là khóa cần tìm.
- Các số trong ngoặc là từng chữ số của khóa.
- Số 8 là số thùng chính.
- Phép lấy phần dư cho kết quả nằm từ 0 đến 7.
- Kết quả 5 cho em biết phải bắt đầu tìm ở thùng 5.

Em có thể tự làm lại phép tính với một mã khác rồi kiểm tra trên hình.

### B. Chi phí tìm kiếm bằng băm tĩnh — `lec12-s04-01`

\[
(1+c)(t_S+t_T).
\]

Em hiểu số 1 là khối chính, còn \(c\) là số thùng tràn nối với nó. Tổng \(t_S+t_T\) là thời gian đọc một khối theo mô hình của bài. Lấy số khối nhân với thời gian đọc mỗi khối để tính thời gian tìm kiếm.

Với 98345,

\[
(1+1)(4+0{,}1)=8{,}2\ \text{ms}.
\]

Em đọc hai khối, mỗi khối mất 4,1 ms.

Tuy nhiên, em có hai thắc mắc.

- \(t_S\) và \(t_T\) lần lượt đo thao tác vật lý nào — **không rút ra được từ trang chiếu** (`lec12-s04-01`).
- Nếu tìm 15151 thì em thấy ngay ở khối chính, dù thùng 5 vẫn có một thùng tràn. Vậy công thức đang tính thời gian đọc hết chuỗi hay thời gian của mọi lần tìm — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### C. Số khối khi bảng `takes` tăng — `lec12-s04-01`

\[
n_B=480,\qquad
\left\lceil\frac{100\,000/480}{25}\right\rceil
=9=1+8.
\]

Em hiểu cách tính như sau.

1. Có 100.000 bản ghi và 480 thùng chính.
2. Chia hai số này để biết mỗi thùng nhận trung bình khoảng 208,3 bản ghi.
3. Số 25 có vẻ là sức chứa của một khối trong ví dụ `takes`.
4. Chia số bản ghi cho sức chứa rồi làm tròn lên để có đủ khối chứa dữ liệu.
5. Kết quả là một khối chính và tám khối tràn cho một thùng có tải bằng mức trung bình.

Em hiểu vì sao lợi thế đọc một khối có thể mất đi khi bảng lớn lên.

Nguồn gốc của 480 và 25, đặc biệt vì sao hình bên cạnh chỉ chứa hai bản ghi mỗi khối — **không rút ra được từ trang chiếu** (`lec12-s04-01`).

### D. Hai độ sâu — `lec12-s04-03`, `lec12-s04-04`

- \(v\) là giá trị khóa đang xét.
- \(h(v)\) là mã băm của giá trị đó.
- \(g\) cho biết cần lấy bao nhiêu bit đầu để chọn một dòng của bảng địa chỉ.
- \(g_j\) cho biết cần bao nhiêu bit đầu để xác định riêng thùng \(j\).

Em có thể nhắc lại định nghĩa. Nhưng trong hình vừa xem, cả bảng và từng thùng đều dùng một bit sau khi chèn Mozart.

Vì sao cần hai đại lượng khác nhau và khi nào chúng nhận giá trị khác nhau — **không rút ra được từ trang chiếu** tại thời điểm đọc `lec12-s04-04`. Đến ví dụ Einstein em mới thấy tình huống đó.

### E. Ba bất biến — `lec12-s04-04b`

**Bất biến I1**

\[
g_j\leq g.
\]

Một thùng không thể cần nhiều bit để nhận diện hơn số bit mà bảng đang dùng để tra.

**Bất biến I2**

\[
2^{g-g_j}.
\]

Đây là số dòng địa chỉ liên tiếp cùng dẫn đến thùng \(j\).

Em hiểu số bit dùng để tra bảng trừ đi số bit cố định của thùng sẽ cho số bit còn được thay đổi. Mỗi bit có hai khả năng nên em tính được tổng số địa chỉ có thể dẫn tới thùng đó.

Cách hiểu này rõ hơn nhiều khi em xem hình Mozart có hai bit tự do ở `lec12-s04-08`.

**Bất biến I3**

Mọi bản ghi trong thùng phải có phần đầu của mã băm khớp với phần đầu xác định thùng đó.

**Ví dụ Mozart**

\[
2^{1-1}=1.
\]

Bảng dùng một bit, thùng Mozart cũng cần một bit nên chỉ có một dòng địa chỉ dẫn đến nó.

**Hai trường hợp dùng để quyết định có cần nhân đôi hay không**

\[
g_j=g\Rightarrow 2^{g-g_j}=1.
\]

Nếu hai độ sâu bằng nhau thì thùng chỉ có một địa chỉ. Muốn chia thùng phải tạo thêm địa chỉ.

\[
g_j<g\Rightarrow 2^{g-g_j}\geq 2.
\]

Nếu độ sâu của thùng nhỏ hơn độ sâu của bảng thì đã có ít nhất hai địa chỉ, có thể chia chúng thành hai nhóm.

Em rút ra được cách dùng này sau khi ghép `lec12-s04-04b` với lưu đồ ở `lec12-s04-05` và lời giải Katz ở `lec12-s04-08`.

### F. Bit dùng để tách thùng — `lec12-s04-05`

\[
g_j+1.
\]

Thùng cũ đã được xác định bằng một số bit đầu. Khi tách, em xem bit ngay sau phần đã cố định để chia các địa chỉ và các bản ghi thành hai nhóm.

Từ các hình sau, em thấy độ sâu của hai thùng sau khi tách đều tăng thêm một so với thùng cũ.

Quy tắc cập nhật đầy đủ hai độ sâu nếu chỉ đọc trang thuật toán — **không rút ra được từ trang chiếu** (`lec12-s04-05`).

### G. Số địa chỉ khi chèn Einstein — `lec12-s04-06`

\[
2^{1-1}=1
\longrightarrow
2^{2-1}=2
\longrightarrow
2^{2-2}=1.
\]

Ba phép tính tương ứng với ba hình ngay phía trên.

1. Ban đầu thùng đầy có một địa chỉ.
2. Sau khi nhân đôi bảng, thùng đó có hai địa chỉ nhưng vẫn chứa hai bản ghi cũ.
3. Sau khi tách, mỗi thùng con nhận một địa chỉ.

Em hiểu rõ rằng nhân đôi bảng và tách thùng là hai thao tác khác nhau. Thao tác thứ nhất làm tăng số địa chỉ, thao tác thứ hai phân chia dữ liệu.

### H. Số địa chỉ khi chèn Katz — `lec12-s04-08`

\[
2^{3-2}=2
\longrightarrow
2^{3-3}=1.
\]

Thùng cũ có hai địa chỉ. Sau khi tách, mỗi thùng con nhận một địa chỉ. Bảng vẫn dùng ba bit để tra.

\[
[\text{Mozart}]\colon 2^{3-1}=4.
\]

Thùng Mozart yêu cầu bit đầu bằng 0. Hai bit còn lại có thể thay đổi nên có bốn địa chỉ cùng dẫn đến thùng đó.

\[
4+1+1+1+1=8=2^3.
\]

Em cộng số địa chỉ của năm thùng để kiểm tra bảng có đủ tám dòng. Ba bit dùng để tra bảng tạo được tám tổ hợp khác nhau.

Đây là trang em dễ tự giải thích công thức đếm địa chỉ nhất vì có thể kiểm tra trực tiếp bằng cách đếm các mũi tên.

### I. Công thức trong chứng minh — `lec12-s04-09`

\[
g_j<g\Rightarrow g_j+1\leq g.
\]

Nếu độ sâu của thùng còn nhỏ hơn độ sâu của bảng thì tăng độ sâu của thùng thêm một vẫn không vượt quá độ sâu của bảng. Điều này giải thích trường hợp Katz.

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Khi bảng tăng thêm một bit để tra mà độ sâu của thùng giữ nguyên, số địa chỉ dẫn đến thùng tăng gấp đôi. Em có thể kiểm tra điều này ở bước nhân đôi bảng khi chèn Einstein.

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Khi bảng giữ nguyên và độ sâu của thùng tăng thêm một, mỗi thùng con nhận một nửa số địa chỉ trước đây. Em có thể kiểm tra điều này ở bước tách thùng khi chèn Katz.

Em hiểu ba công thức đang kiểm tra giới hạn độ sâu và số lượng địa chỉ. Nhưng chỉ dựa vào các phép đếm này, vì sao các địa chỉ vẫn **liên tiếp**, và vì sao mọi bản ghi vẫn được tìm thấy đúng sau bất kỳ chuỗi thao tác nào — **không rút ra được đầy đủ từ trang chiếu** (`lec12-s04-09`).

---

# 2. Đánh giá tổng thể sau chỉnh sửa

**Bản hiện tại đã tiến bộ rõ nhất ở việc kết nối công thức với trạng thái cụ thể của bảng băm và ở phần chứng minh. Khoảng trống lớn nhất vẫn là thời điểm xuất hiện của các hình minh họa quan trọng.**

Sinh viên có thể theo dõi khá tốt cách chèn Einstein, Gold và Katz. Tôi đã kiểm tra lại phép băm của các bản ghi trong hình băm tĩnh và toàn bộ chuỗi chèn từ Srinivasan đến Katz. Các trạng thái bảng, tiền tố, độ sâu và số địa chỉ trong những ví dụ này đều nhất quán.

Điều cần cải thiện hiện nay nằm ở khả năng sinh viên **tự suy ra thuật toán trước khi được cung cấp quy tắc**.

Có ba câu hỏi mà sinh viên đáng lẽ nên trả lời được sớm hơn.

1. Vì sao tính một mã băm lại giúp giảm số lần đọc đĩa? (`lec12-s04-00`, `lec12-s04-01`)
2. Vì sao bảng đang tra ba bit mà một thùng chỉ cần một bit để nhận diện? (`lec12-s04-04`, `lec12-s04-04b`)
3. Vì sao biết số địa chỉ dẫn đến một thùng lại giúp quyết định có cần nhân đôi bảng? (`lec12-s04-04b`, `lec12-s04-05`)

Hình ảnh cần thiết để trả lời cả ba câu hỏi phần lớn đã có trong bộ trang hiện tại. Có thể cải thiện đáng kể bằng cách sử dụng chúng sớm hơn.

# 3. Đối chiếu với các đề xuất lần trước

Việc đối chiếu dưới đây dựa trên mô tả phiên bản cũ trong `nhan-xet-truoc.md`. Với những thành phần mà báo cáo cũ đã ghi nhận là có, tôi đánh giá mức độ đáp ứng hiện tại và không tính chúng thành thay đổi mới.

## 3.1. Những đề xuất đã được thực hiện tốt

### Bổ sung phép tính băm cụ thể — `lec12-s04-01`

**Mức độ thực hiện: tốt.**

Phép tính

\[
h(98345)=(9+8+3+4+5)\bmod8=5
\]

đã xuất hiện ngay dưới hình.

Đây là một thay đổi nhỏ nhưng có hiệu quả sư phạm cao. Sinh viên có thể tự tính số hiệu thùng, đối chiếu với hình rồi lần theo đường tìm kiếm.

Phần còn thiếu là làm nổi bật đường đi từ kết quả 5 đến hai khối thực sự được đọc.

### Gắn phép đếm địa chỉ với ba trạng thái Einstein — `lec12-s04-06`

**Mức độ thực hiện: rất tốt.**

Ba nhãn dưới hình đã làm rõ diễn biến:

- Thùng đầy có một mục.
- Sau nhân đôi, thùng đầy có hai mục.
- Sau tách, mỗi thùng con có một mục.

Chuỗi công thức nằm ngay bên dưới và tương ứng với ba trạng thái. Sinh viên có thể giải thích sự thay đổi của số mũ bằng chính những gì vừa nhìn thấy.

Đây là **mẫu trình bày nên được nhân rộng** sang `lec12-s04-04b` và `lec12-s04-09`.

Một chỉnh sửa nhỏ là đổi nhãn cuối từ “hai thùng tách: 1 mục” thành **“Mỗi thùng con nhận 1 mục”** để tránh cách hiểu rằng cả hai thùng dùng chung một mục.

### Bổ sung hai đẳng thức bảo toàn số địa chỉ — `lec12-s04-09`

**Mức độ thực hiện: tốt về toán học, khá về trực quan.**

Hai đẳng thức ứng với bước nhân đôi và bước tách đã được bổ sung đúng theo hướng đề xuất lần trước.

Sinh viên giờ đây có thể giải thích được vì sao số địa chỉ tăng gấp đôi hoặc giảm một nửa, thay vì chỉ đọc kết luận các bất biến được bảo toàn.

Đây là cải thiện đáng kể nhất ở phần chứng minh. Tuy nhiên, hai công thức vẫn cần được đặt cạnh hình biến đổi để sinh viên thấy chúng đang chứng minh điều gì.

## 3.2. Những đề xuất đã được thực hiện một phần

### Làm rõ điều kiện trùng mã — `lec12-s04-03`, `lec12-s04-05`

**Mức độ thực hiện: khá.**

Lưu đồ hiện hỏi “cả thùng, \(v\) cùng mã?”. So với cách diễn đạt cũ được ghi nhận trong báo cáo trước, việc bổ sung “cả thùng” đã xử lý một phần quan trọng của sự nhập nhằng.

Hình Mozart cũng đã có nhãn “4 bit đầu”.

Tuy nhiên, sinh viên vẫn cần phân biệt hai khái niệm:

- Trùng một số bit đang hiển thị.
- Trùng toàn bộ mã băm.

Chưa có ví dụ thực sự đi qua nhánh nối tràn của băm mở rộng. Do đó sinh viên vẫn chưa có cơ hội kiểm tra cách hiểu của mình.

### Biến số mũ thành số bit tự do — `lec12-s04-04b`, `lec12-s04-08`

**Mức độ thực hiện: tốt ở ví dụ Katz, chưa đạt ở thời điểm giới thiệu công thức.**

Hình Mozart ở `lec12-s04-08` có ngoặc ôm bốn địa chỉ và nhãn “2 bit tự do”. Đây là một minh họa có giá trị.

Nhưng công thức tổng quát đã xuất hiện từ `lec12-s04-04b`. Sinh viên phải đi qua lưu đồ và hai trang ví dụ nữa mới gặp hình giúp giải thích công thức đó.

Vấn đề còn lại chủ yếu là thứ tự trình bày.

### Gắn các nhánh thuật toán với hành động — `lec12-s04-05`

**Mức độ thực hiện: khá.**

Các nhãn “1 mục: nhân đôi”, “tách: thêm thùng” và mũi tên “thử lại” giúp đọc lưu đồ theo thao tác cụ thể.

Phần chữ bên trái vẫn chỉ có hai bước, trong khi lưu đồ còn xử lý chèn thẳng, nối tràn và lặp lại. Hai phần có độ đầy đủ khác nhau, khiến sinh viên khó biết nên dùng phần nào để ghi chép thuật toán.

### Giải thích quyết định khi chèn Katz — `lec12-s04-07`, `lec12-s04-08`

**Mức độ thực hiện: tốt ở lời giải, còn thiếu ở bước dẫn dắt.**

Câu “Mục 110 và 111 đã có, nên chỉ chia thùng theo bit thứ ba” giải thích trực tiếp lý do không cần nhân đôi bảng. Đây là cách diễn đạt nên giữ lại.

Trang câu hỏi vẫn chưa yêu cầu sinh viên xác định thùng đích, số địa chỉ và khả năng phân chia trước khi chọn đáp án. Vì vậy một sinh viên thuộc điều kiện so sánh độ sâu vẫn có thể trả lời đúng mà chưa hiểu cơ chế.

## 3.3. Những đề xuất chưa được thực hiện đáng kể

- **`lec12-s04-00`** — Chưa có hình so sánh đường tìm kiếm bằng B+-Tree và băm cho cùng một truy vấn. Chưa giới hạn rõ phạm vi truy vấn bằng khóa.
- **`lec12-s04-01`** — Chưa phân biệt số thùng tràn của cả chuỗi với số khối thực sự được đọc. Chưa có ví dụ tìm 15151 để làm rõ sự khác nhau.
- **`lec12-s04-01`** — Hai ví dụ giảng viên và `takes` vẫn nằm chung một trang, chưa giải thích sự thay đổi sức chứa từ 2 sang 25.
- **`lec12-s04-03`** — Chưa nối được tên giảng viên, khoa và mã băm. Ba lần chèn đầu vẫn chủ yếu được thể hiện bằng trạng thái trước và sau lần chèn thứ ba.
- **`lec12-s04-04`** — Chưa có hình minh họa trường hợp hai độ sâu khác nhau. Đây vẫn là trang có nhiều khoảng trống nhất.
- **`lec12-s04-04b`** — Chưa dùng hình đếm địa chỉ trước khi tổng quát hóa. Ví dụ trực tiếp vẫn là trường hợp hai độ sâu bằng nhau.
- **`lec12-s04-06`** — Chưa có hình diễn biến riêng cho Gold khi bảng tăng từ bốn lên tám địa chỉ.
- **`lec12-s04-09`** — Chưa có hình minh họa hai phép biến đổi trong chứng minh và chưa quay lại bài toán chi phí đọc đĩa để khép mạch.
- **`lec12-s04-03` đến `lec12-s04-09`** — Quy ước màu, kích thước hình và cách nhấn mạnh bit đang xét chưa được sử dụng nhất quán xuyên suốt.

---

# 4. Những điều cần sửa trước hết

## Ưu tiên 1. Làm rõ công thức chi phí tìm kiếm

**Trang `lec12-s04-01`.**

Đây là chỗ cần sửa trước hết về độ chính xác của cách phát biểu.

Trang định nghĩa \(c\) là số thùng tràn rồi ghi công thức tìm \(v\):

\[
(1+c)(t_S+t_T).
\]

Trong khi đó, chính hình minh họa cho phép sinh viên đưa ra phản ví dụ.

Thùng 5 có một thùng tràn. Nếu tìm một bản ghi theo mã duy nhất:

- Tìm 15151 chỉ cần đọc thùng chính.
- Tìm 98345 phải đọc thêm thùng tràn.

Hai lần tìm có cùng \(c=1\) nhưng chi phí khác nhau.

### Đề xuất sửa

Dùng công thức theo số khối thực sự đọc:

\[
T=k(t_S+t_T),
\]

trong đó \(k\) là số khối đã đọc cho truy vấn đang xét.

Sau đó mới giới thiệu trường hợp cần đọc hết chuỗi:

\[
k_{\max}=1+c,\qquad
T_{\max}=(1+c)(t_S+t_T).
\]

Ghi ngay dưới công thức, theo mô hình chi phí của bài:

- \(t_S=4\) ms là thời gian định vị.
- \(t_T=0{,}1\) ms là thời gian truyền một khối.

### Hình đề xuất

Giữ nguyên tám thùng đang có. Cho người học thực hiện ba lần tìm liên tiếp.

1. **Tìm 22222.** Làm sáng thùng 2. Ghi “1 khối · 4,1 ms”.
2. **Tìm 15151.** Làm sáng riêng thùng chính số 5. Giữ thùng tràn màu nhạt. Ghi “1 khối · 4,1 ms”.
3. **Tìm 98345.** Làm sáng thùng chính số 5 rồi thùng tràn. Ghi “2 khối · 8,2 ms”.

Câu chốt nên để ngay dưới hình:

> Chi phí tìm phụ thuộc vào số khối phải đọc trước khi tìm thấy bản ghi hoặc xác định rằng bản ghi không tồn tại.

Sinh viên có thể tự xây dựng công thức sau khi đếm các khối.

## Ưu tiên 2. Cho thấy hai độ sâu khác nhau trước khi định nghĩa

**Trang `lec12-s04-03`, `lec12-s04-04`, `lec12-s04-06`.**

Đây vẫn là thay đổi có tác động lớn nhất đến khả năng hiểu băm mở rộng.

Ở `lec12-s04-03`, trước khi chèn Mozart, hai độ sâu cùng bằng 0. Sau khi chèn Mozart, hai độ sâu đều bằng 1. Ngay sau đó sinh viên được yêu cầu ghi nhớ hai định nghĩa khác nhau ở `lec12-s04-04`.

Một sinh viên hoàn toàn có thể hỏi tại sao không dùng chung một biến.

### Hình đề xuất cho `lec12-s04-04`

Tận dụng trạng thái ngay sau khi chèn Einstein ở `lec12-s04-06`.

Vẽ bảng địa chỉ bên trái có bốn dòng và ba thùng bên phải.

- `00` và `01` cùng trỏ đến thùng Mozart.
- `10` trỏ đến thùng Wu và Einstein.
- `11` trỏ đến thùng Srinivasan.

Trên bảng địa chỉ, tô tím cả hai bit của mỗi dòng. Trên thùng Mozart, tô xanh duy nhất bit đầu bằng 0. Dùng ngoặc ôm hai dòng `00` và `01`.

Đặt hai câu hỏi ngay trên hình:

> Muốn chọn đúng một trong bốn dòng địa chỉ, cần xem mấy bit?

> Muốn biết một bản ghi có thuộc thùng Mozart hay không, cần xem mấy bit?

Sau khi sinh viên trả lời mới hiện hai định nghĩa.

- **Độ sâu toàn cục \(g=2\).** Bảng tra bằng hai bit.
- **Độ sâu cục bộ của thùng Mozart bằng 1.** Chỉ cần bit đầu là 0 để xác định thùng này.

Hai thùng còn lại có độ sâu cục bộ bằng 2.

Bổ sung công thức:

\[
\text{Số mục của bảng địa chỉ}=2^g.
\]

Trang hiện tại có đủ khoảng trống để thực hiện việc này mà không tăng số trang.

## Ưu tiên 3. Để sinh viên tự suy ra công thức và quyết định nhân đôi

**Trang `lec12-s04-04b`, `lec12-s04-05`, `lec12-s04-08`.**

Công thức trung tâm của phần này là

\[
2^{g-g_j}.
\]

Điều sinh viên cần làm được là nhìn một thùng và trả lời:

> Thùng này đã có đủ địa chỉ để chia thành hai nhóm chưa?

Hiện tại công thức xuất hiện trước khi người học có cơ hội đặt câu hỏi đó.

### Hình đề xuất

Dùng trạng thái sau Gold, trước Katz, vốn đã có ở `lec12-s04-07`. Có tám dòng địa chỉ. Lần lượt làm nổi ba nhóm:

- **Nhóm `0**`** gồm `000`, `001`, `010`, `011`, cùng dẫn đến Mozart. Một bit cố định, hai bit tự do, bốn địa chỉ.
- **Nhóm `11*`** gồm `110`, `111`, cùng dẫn đến Srinivasan và El Said. Hai bit cố định, một bit tự do, hai địa chỉ.
- **Nhóm `100`** chỉ gồm một dòng dẫn đến Einstein và Gold. Ba bit cố định, không còn bit tự do, một địa chỉ.

Chú thích dấu `*` có thể là 0 hoặc 1.

Ngay cạnh hình Mozart, cho hiện:

\[
\underbrace{3}_{\text{bit tra bảng}}
-
\underbrace{1}_{\text{bit cố định}}
=
\underbrace{2}_{\text{bit tự do}}.
\]

\[
2^2=4\text{ địa chỉ}.
\]

Sau đó mới tổng quát hóa thành \(2^{g-g_j}\).

### Gắn trực tiếp với thuật toán

Khi thùng đầy và các mã băm còn có thể phân biệt được:

- **Chỉ có một địa chỉ.** Muốn tách phải tạo thêm địa chỉ bằng cách nhân đôi bảng.
- **Có từ hai địa chỉ trở lên.** Có thể chia các địa chỉ đang có thành hai nhóm.

Đặt hai kết luận này ngay dưới hai trường hợp \(g_j=g\) và \(g_j<g\) ở `lec12-s04-04b`.

Khi sang lưu đồ ở `lec12-s04-05`, sinh viên đã biết vì sao phải kiểm tra hai độ sâu.

## Ưu tiên 4. Hoàn thiện nhánh trùng mã và vòng lặp thử lại

**Trang `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`.**

Bản sửa đã làm rõ hơn đối tượng cần so sánh. Phần cần hoàn thiện là phạm vi so sánh và hành vi khi chưa tách được dữ liệu.

### Sửa nút quyết định

Đề nghị dùng câu đầy đủ:

> Mọi bản ghi trong thùng và bản ghi mới có cùng toàn bộ mã băm không?

Đồng thời duy trì chú thích xuyên suốt các hình ví dụ:

> Dãy bốn bit bên cạnh tên là bốn bit đầu của mã băm theo khoa.

### Bổ sung ba tình huống đối chiếu

**Tình huống thứ nhất – Có hai bản ghi trùng phần mã đang hiển thị nhưng vẫn tách được**

Dùng ngay Gold ở `lec12-s04-06`.

- Thùng đầy chứa Wu `1010` và Einstein `1001`.
- Bản ghi mới là Gold `1001`.
- Bit thứ ba của Wu khác bit thứ ba của Einstein và Gold.
- Sau tách, `100` chứa Einstein và Gold, `101` chứa Wu.

Nhấn mạnh rằng chỉ cần nhìn ba bit đầu đã chứng minh được cả nhóm không có cùng một mã.

**Tình huống thứ hai – Tách một lần vẫn chưa đủ**

Bổ sung một ví dụ nhỏ ở `lec12-s04-05`, sức chứa hai, thùng hiện có tiền tố `1`.

- Hai bản ghi cũ có mã bắt đầu bằng `1000` và `1010`.
- Bản ghi mới có mã bắt đầu bằng `1001`.
- Tách theo bit thứ hai, cả ba vẫn thuộc nhóm `10`. Thùng `11` rỗng.
- Thử lại, thùng `10` vẫn đầy.
- Tách tiếp theo bit thứ ba, `100` nhận hai bản ghi, `101` nhận một bản ghi.

Nếu bảng chưa có đủ địa chỉ ở mỗi lần tách thì thực hiện bước nhân đôi tương ứng.

Hình này giúp sinh viên hiểu tại sao mũi tên “thử lại” phải quay về tra bảng và tại sao một lần tách không nhất thiết giải quyết được tình trạng đầy.

**Tình huống thứ ba – Không thể phân biệt bằng bất kỳ bit nào**

Vẽ thùng chứa A và B, bản ghi C đang chờ. Ghi rõ đây là ví dụ giả định với **toàn bộ mã băm** của A, B và C giống hệt nhau.

Vẽ khối chứa A, B nối sang khối tràn chứa C.

Câu chốt:

> Khi mọi mã băm giống hệt nhau, xem thêm bit cũng không thể chia các bản ghi thành hai nhóm khác nhau.

Nếu thuật toán được trình bày như một thuật toán hoàn chỉnh, cần nói thêm khi tách một thùng từng có chuỗi tràn thì phải phân phối lại cả những bản ghi trong chuỗi đó (`lec12-s04-05`).

## Ưu tiên 5. Khép lại động lực giảm số lần đọc đĩa

**Trang `lec12-s04-00`, `lec12-s04-03`, `lec12-s04-08`, `lec12-s04-09`.**

Mạch bắt đầu bằng số khối và mili giây, sau đó chuyển sang bit, con trỏ, độ sâu và bất biến. Sinh viên có thể giải đúng bài Katz mà quên mất vấn đề ban đầu.

### Hình đề xuất cho trang mở đầu

Hai đường tìm kiếm song song cho cùng một truy vấn bằng khóa trong ví dụ `takes`.

**Đường B+-Tree**

- Khóa tìm kiếm ở bên trái.
- Năm khối theo đường tìm kiếm của ví dụ trước.
- Đánh dấu các lần đọc từ 1 đến 5.

**Đường băm**

- Cùng khóa tìm kiếm.
- Ô tính hàm băm.
- Ô xác định địa chỉ trong bộ nhớ.
- Một khối trên đĩa chứa kết quả.

Ghi điều kiện so sánh rõ ràng:

> Xét truy vấn tìm chính xác một khóa trong ví dụ `takes`, khi xác định được địa chỉ trong bộ nhớ và dữ liệu cần tìm nằm trong một khối.

Câu hỏi dẫn sang băm tĩnh:

> Nếu có quá nhiều bản ghi cùng đi đến một khối thì sao?

### Hình kết thúc ở `lec12-s04-09`

Sau phần chứng minh, thực hiện lại một truy vấn trên bảng vừa chèn Katz.

Ví dụ, tra bản ghi có mã băm bắt đầu bằng `1111`:

1. Lấy ba bit `111`.
2. Chọn dòng `111` trong bảng địa chỉ ở bộ nhớ.
3. Đọc thùng chứa Srinivasan và Katz trên đĩa.
4. Kiểm tra khóa cần tìm trong thùng.

Gắn nhãn **“1 lần đọc khối dữ liệu”** với giả thiết bảng địa chỉ nằm trong bộ nhớ và thùng không tràn.

Như vậy, phần chứng minh trực tiếp giải thích vì sao sau nhiều lần thay đổi cấu trúc ta vẫn có thể đi đến đúng khối.

---

# 5. Góp ý thêm theo từng trang

## `lec12-s04-00` — Chỉ mục băm

Câu mở đầu có mục tiêu định lượng tốt nhưng đồng thời đưa ra lợi ích, điều kiện và cách xử lý khi dữ liệu tăng.

Có thể chuyển thành một câu hỏi lớn:

> **Biết chính xác khóa cần tìm, liệu ta có thể tính ra khối chứa bản ghi để chỉ đọc một khối đĩa?**

Giữ so sánh năm khối với một khối trên hình. Làm rõ đây là kết quả trong ví dụ đang xét để tránh khiến sinh viên hiểu rằng mọi B+-Tree đều cần năm lần đọc.

Cũng nên phân biệt hai cơ chế tăng trưởng ngay ở câu dẫn. Băm tĩnh nối tràn, còn băm mở rộng có thể tách thùng.

## `lec12-s04-01` — Băm tĩnh

Đây là trang có mật độ kiến thức cao nhất. Trang đang đồng thời giải thích hàm băm, cách nối tràn, chi phí thời gian và khả năng mở rộng của `takes`.

Nên tách thành hai nhịp.

### Nhịp A – Một khóa đi đến đâu?

Phóng lớn tám thùng. Cho sinh viên tính địa chỉ của 98345, tìm kiếm, đếm khối rồi tính thời gian.

### Nhịp B – Điều gì xảy ra khi dữ liệu tăng?

Chuyển hẳn sang ví dụ `takes` và ghi rõ các tham số.

- 480 thùng chính cố định.
- 25 bản ghi mỗi khối.
- 100.000 bản ghi.
- Giả sử tải được phân bố đều.

Vẽ một chuỗi gồm một khối chính và tám khối tràn, khối cuối chưa đầy.

Hiện lần lượt:

\[
100\,000/480\approx208{,}3
\]

\[
\left\lceil208{,}3/25\right\rceil=9.
\]

Nên giữ cách diễn đạt theo tải trung bình đang có và nhấn mạnh đây là **số khối cần để chứa một lượng bản ghi bằng tải trung bình mỗi thùng**, không đồng nhất với số khối đọc trung bình khi tìm kiếm.

## `lec12-s04-03` — Ba lần chèn đầu

Nhãn “4 bit đầu” có ích. Tuy nhiên, hình cần cho biết bốn bit đầu của đại lượng nào.

Đề xuất thêm một dòng:

> Mỗi ô biểu diễn một bản ghi giảng viên bằng tên. Dãy bit bên dưới là phần đầu của mã băm tính từ khoa của giảng viên.

Nếu có dữ liệu khoa tương ứng, minh họa một đường chuyển từ tên giảng viên sang khoa, qua hàm băm rồi đến dãy bit. Sử dụng đúng dữ liệu của bộ ví dụ.

Ở tiêu đề “ba lần chèn đầu”, nên cho sinh viên quan sát đủ ba trạng thái:

1. Thùng chứa Srinivasan, còn một ô trống.
2. Thùng chứa Srinivasan và Wu, đã đầy.
3. Mozart xuất hiện ở ngoài thùng.

Lúc này mới hỏi:

> Chỉ cần xem một bit, ta có chia được ba bản ghi thành hai nhóm không?

Sau đó làm nổi bit đầu và hiện hai thùng mới.

## `lec12-s04-04` — Độ sâu toàn cục và độ sâu cục bộ

Định nghĩa ngắn và đúng. Khoảng trống lớn trên trang nên được dành cho hình sau Einstein như đã đề xuất ở ưu tiên 2.

Nên giữ một câu giúp sinh viên phân biệt hai đại lượng bằng chức năng:

> \(g\) trả lời “Tra bảng bằng bao nhiêu bit?”. \(g_j\) trả lời “Riêng thùng này được nhận diện bằng bao nhiêu bit?”.

## `lec12-s04-04b` — Bất biến của bảng địa chỉ thùng

Nên cho mỗi bất biến đi kèm một thao tác kiểm tra trên hình.

- **I1.** So độ dài tiền tố của thùng với độ dài địa chỉ.
- **I2.** Đếm các mũi tên cùng dẫn tới thùng và kiểm tra chúng tạo thành một nhóm liên tiếp.
- **I3.** So phần đầu mã băm của từng bản ghi với tiền tố của thùng.

Cụm “số mục giảm nửa” nên được diễn đạt đầy đủ thành:

> Khi giữ nguyên \(g\) và tách một thùng, mỗi thùng con nhận một nửa số mục địa chỉ của thùng cũ.

Điều này tránh nhầm với việc tổng số mục của bảng bị giảm một nửa.

## `lec12-s04-05` — Thuật toán chèn

Đề xuất dành gần toàn bộ chiều ngang cho lưu đồ. Chữ trong các nút hiện còn nhỏ, trong khi phần đầu vào và đầu ra chiếm khá nhiều không gian.

Có thể tổ chức lưu đồ theo chiều dọc với ba câu hỏi chính:

1. Thùng còn chỗ không?
2. Mọi mã băm có giống hệt nhau không?
3. Chỉ có một địa chỉ dẫn đến thùng này không?

Tại bước thứ ba đặt thêm điều kiện \(g_j=g\) ngay cạnh câu hỏi.

Phần còn lại nên dành cho hai quy tắc cập nhật:

- **Nhân đôi bảng.** Tăng \(g\) thêm một, sao chép con trỏ, giữ nguyên các thùng dữ liệu và độ sâu cục bộ.
- **Tách thùng.** Tăng độ sâu cục bộ của cả hai thùng con thêm một so với thùng cũ, chia địa chỉ và bản ghi theo cùng một bit, rồi thử chèn lại.

Đây là thông tin sinh viên cần để tự mô phỏng thuật toán trên giấy.

## `lec12-s04-06` — Einstein, El Said, Gold

Nên giữ nguyên ba hình Einstein và chuỗi công thức tương ứng. Phần này đã đạt hiệu quả cao.

Điểm cần cải thiện là xử lý Gold. Đây là lần thứ hai bảng địa chỉ tăng kích thước, nhưng sinh viên chỉ được nhìn thấy nó dưới dạng một hàng trong bảng.

Đề xuất thêm một lượt hình:

- Giữ thùng Mozart và thùng Srinivasan, El Said tại vị trí ổn định.
- Biến bốn địa chỉ thành tám địa chỉ.
- Làm sáng riêng hai địa chỉ `100` và `101`.
- Khoanh bit thứ ba của Einstein, Gold và Wu.
- Chuyển Wu sang `101`, để Einstein và Gold ở `100`.

Đây cũng là bước chuẩn bị tự nhiên cho hình câu hỏi Katz.

Trong tiêu đề cột “Đầy”, nên ghi “Thùng đầy trước khi chèn?” để xác định rõ thời điểm quan sát.

## `lec12-s04-07` — Câu hỏi Katz

Đây vẫn là câu hỏi kiểm tra có giá trị nhất trong mạch. Nên giữ bốn phương án hiện tại.

Trước khi yêu cầu chọn đáp án, cho sinh viên trả lời lần lượt:

1. Katz đi tới dòng nào?
2. Thùng đích còn chỗ không?
3. Các mã trong thùng và mã của Katz có giống hệt nhau không?
4. Có bao nhiêu dòng cùng dẫn đến thùng này?

Có thể thêm một câu hỏi phụ đặc biệt hữu ích:

> Thùng Wu còn chỗ. Vì sao không đưa Katz sang đó?

Câu hỏi này kiểm tra trực tiếp bất biến I3. Sinh viên phải giải thích bằng tiền tố và đường tra cứu, thay vì chỉ áp dụng điều kiện so sánh độ sâu.

## `lec12-s04-08` — Lời giải Katz

Phần lời giải đã nêu được lý do hai địa chỉ có sẵn. Hình cũng phân biệt bộ nhớ và đĩa, đồng thời minh họa tốt số bit tự do.

Tuy nhiên, ở trạng thái cuối, đường tra Mozart được nhấn mạnh bằng nét đậm và chiếm nhiều sự chú ý trong trang mang tiêu đề chèn Katz.

### Đề xuất trình tự hiện hình

1. Giữ trạng thái trước khi chèn Katz từ trang trước.
2. Tô hai dòng `110` và `111` cùng dẫn tới một thùng.
3. Khoanh bit thứ ba của El Said, Srinivasan và Katz.
4. Tách thùng rồi đưa từng bản ghi về đúng vị trí.
5. Hiện \(2^{3-2}=2\to2^{3-3}=1\).
6. Sau khi hoàn tất Katz, chuyển sang kiểm tra thùng Mozart và tổng số địa chỉ.

Đặt câu kết luận thành một dòng độc lập:

> **Đã có hai địa chỉ `110` và `111`. Chỉ cần tách thùng, giữ nguyên \(g=3\).**

Phần đường tra Mozart có thể được sử dụng sớm hơn ở trang hai độ sâu, giúp giảm lượng thông tin mới phải xử lý tại đây.

## `lec12-s04-09` — Ý tưởng chứng minh

Hai đẳng thức bổ sung đã cải thiện đáng kể phần toán. Bước tiếp theo là làm rõ vì sao việc biến đổi địa chỉ bảo toàn cả ba bất biến.

### Hình thứ nhất – Nhân đôi bảng

Vẽ hai trạng thái trước và sau.

- Trước, dòng `0` trỏ đến A, dòng `1` trỏ đến B.
- Sau, `00` và `01` trỏ đến A, `10` và `11` trỏ đến B.

Giữ nguyên hai thùng A và B ở cùng vị trí.

Đặt cạnh hình:

\[
2^{(g+1)-g_j}=2\cdot2^{g-g_j}.
\]

Giải thích mỗi địa chỉ cũ sinh ra hai địa chỉ liên tiếp cùng trỏ đến thùng cũ. Các bản ghi chưa di chuyển, nên tiền tố xác định thùng vẫn khớp.

### Hình thứ hai – Tách thùng

Dùng lại ví dụ Katz.

- Trước, `110` và `111` cùng trỏ đến thùng chứa Srinivasan và El Said.
- Sau, `110` trỏ đến thùng El Said, `111` trỏ đến thùng Srinivasan.
- Sau khi thử chèn lại, Katz vào thùng `111`.

Đặt cạnh hình:

\[
2^{g-(g_j+1)}
=\frac12\,2^{g-g_j}.
\]

Giải thích các dòng địa chỉ và bản ghi cùng được chia theo bit tiếp theo. Nhóm bit 0 và nhóm bit 1 đều liên tiếp trong thứ tự địa chỉ nhị phân, mỗi nhóm nhận một nửa số địa chỉ.

### Hoàn thiện lập luận

Ở bước khởi tạo, nên ghi rõ bảng có một mục trỏ đến một thùng rỗng, cả hai độ sâu đều bằng 0.

Ở bước nối tràn, nên nói rõ bất biến tiền tố áp dụng cho cả các bản ghi trong chuỗi tràn của thùng.

Cuối cùng, diễn đạt kết luận theo cách sinh viên có thể sử dụng:

> Mỗi bản ghi vẫn nằm trong thùng hoặc chuỗi tràn có tiền tố phù hợp với mã băm của nó. Vì vậy, khi tra lại bằng cùng mã băm, ta luôn đi đến đúng nơi cần tìm.

---

# 6. Đề xuất tổ chức lại mạch trình bày

Có thể giữ nguyên phần lớn nội dung và số trang hiện tại. Thay đổi quan trọng nhất là điều chỉnh thời điểm xuất hiện của hình minh họa.

## Chặng 1. Vì sao cần băm?

**`lec12-s04-00`, `lec12-s04-01`**

- So sánh hai đường tìm kiếm trên cùng một truy vấn.
- Tự tính địa chỉ của 98345.
- Đếm số khối thực sự đọc khi tìm 22222, 15151 và 98345.
- Quan sát một thùng có tải trung bình cần chín khối khi `takes` tăng.

Câu chuyển:

> Có cách nào để một thùng quá đông được chia ra thay vì tiếp tục nối dài chuỗi tràn?

## Chặng 2. Tự khám phá cách chia thùng

**`lec12-s04-03`, phần hình Einstein của `lec12-s04-06`**

- Chèn Mozart, phát hiện có thể chia bằng bit đầu tiên.
- Chèn Einstein, phát hiện cần thêm một bit.
- Nhân đôi bảng địa chỉ, chỉ tách thùng đầy.
- Quan sát thùng Mozart vẫn giữ nguyên dữ liệu.

Câu chuyển:

> Vì sao bảng đã dùng hai bit mà riêng thùng Mozart vẫn chỉ cần một bit?

## Chặng 3. Đặt tên và tổng quát hóa

**`lec12-s04-04`, `lec12-s04-04b`, một phần hình `lec12-s04-08`**

- Đặt tên hai độ sâu trên hình vừa quan sát.
- Đếm các địa chỉ cùng trỏ đến một thùng.
- Nhận ra số bit tự do.
- Tổng quát hóa thành công thức và ba bất biến.

Câu chuyển:

> Khi thùng đầy, làm thế nào biết đã có đủ địa chỉ để tách hay chưa?

## Chặng 4. Từ quy luật đến thuật toán

**`lec12-s04-05`, `lec12-s04-06`, `lec12-s04-07`, `lec12-s04-08`**

- Tổng hợp thành lưu đồ.
- Dùng El Said kiểm tra nhánh còn chỗ.
- Dùng Gold kiểm tra nhánh nhân đôi rồi tách.
- Dùng Katz kiểm tra nhánh chỉ tách.
- Dùng ví dụ bổ sung kiểm tra nhánh nối tràn và vòng lặp tách nhiều lần.

Đến đây sinh viên đã có đủ tình huống để tự chạy thuật toán với dữ liệu mới.

## Chặng 5. Vì sao sau mọi lần chèn vẫn tìm đúng?

**`lec12-s04-09`**

- Kiểm tra trạng thái ban đầu.
- Kiểm tra tác động của nhân đôi và tách lên từng bất biến.
- Dùng lại một truy vấn từ mã băm đến khối đĩa.
- Trở về mục tiêu giảm số lần đọc đĩa ở trang mở đầu.

Trình tự này tạo được mối liên hệ liên tục từ vấn đề thực tế đến cấu trúc dữ liệu, thuật toán và chứng minh.

---

# 7. Quy ước trực quan nên dùng xuyên suốt

## Phân biệt địa chỉ, thùng và bản ghi

**`lec12-s04-03` đến `lec12-s04-09`.**

Ba đại lượng sau rất dễ bị sinh viên nhầm lẫn:

- Số dòng địa chỉ.
- Số thùng dữ liệu.
- Số bản ghi trong một thùng.

Hình sau Katz là cơ hội tốt để phân biệt chúng bằng một chú thích ngắn:

> 8 dòng địa chỉ · 5 thùng dữ liệu · 7 bản ghi.

Khi sinh viên thấy ba số khác nhau ngay trên một hình, ý nghĩa của bảng địa chỉ trở nên rõ ràng hơn.

## Dùng màu theo chức năng

**`lec12-s04-03`, `lec12-s04-04b`, `lec12-s04-06`, `lec12-s04-08`.**

Có thể giữ hệ màu hiện tại và sử dụng nhất quán hơn.

- **Tím** cho độ sâu toàn cục và số bit tra bảng.
- **Xanh lục** cho độ sâu cục bộ và tiền tố cố định của thùng.
- **Cam** cho bit mới đang được dùng để tách.
- **Viền đậm** cho thùng hoặc con trỏ đang thay đổi.
- **Nét đứt** cho bản ghi đang chờ chèn.
- **Hai nền nhạt khác nhau** cho bộ nhớ và đĩa.

Đặc biệt, hình Einstein ở `lec12-s04-06` nên giữ màu của hai độ sâu giống với màu trong công thức để sinh viên đối chiếu ngay được từng số mũ.

## Tăng kích thước thông tin cần đọc trên hình

**`lec12-s04-01`, `lec12-s04-03`, `lec12-s04-05`, `lec12-s04-06`.**

Trong ảnh 1600 × 900, chữ và bit trên nhiều hình chỉ cao khoảng 15–17 pixel, trong khi phần chữ chính lớn gần gấp đôi. Đây là những chi tiết sinh viên bắt buộc phải đọc được để theo dõi thuật toán.

Nên dành khoảng hai phần ba diện tích nội dung cho hình ở các trang mô phỏng. Có thể giảm phần chữ mô tả nếu hình đã thể hiện được thao tác.

Ở `lec12-s04-06`, nên làm nổi riêng từng trạng thái trong lúc giảng rồi mới hiện cả ba để so sánh tổng hợp.

---

# 8. Kết luận và chấm điểm

Bản sau chỉnh sửa đã cải thiện rõ khả năng đối chiếu ví dụ với công thức, đặc biệt ở phép băm 98345, ba trạng thái Einstein và hai đẳng thức trong chứng minh. Cách diễn đạt điều kiện trùng mã cũng đã tiến bộ.

Tuy vậy, phần **Kể lại như sinh viên** cho thấy người học vẫn cần lời giảng bổ sung để giải thích đầy đủ chi phí tìm kiếm, sự cần thiết của hai độ sâu, điều kiện trùng toàn bộ mã băm và cơ chế bảo toàn tiền tố.

Nếu chỉ thực hiện ba thay đổi trong vòng chỉnh sửa tiếp theo, tôi đề xuất:

1. **Sửa mô hình chi phí tìm kiếm và bổ sung trường hợp 15151** ở `lec12-s04-01`. Đây là điểm cần ưu tiên về độ chính xác.
2. **Đưa hình sau Einstein lên trước hai định nghĩa, rồi cho sinh viên đếm các địa chỉ trước khi học công thức** ở `lec12-s04-04`, `lec12-s04-04b`. Đây là thay đổi có tác động lớn nhất đến trực giác.
3. **Hoàn thiện lưu đồ bằng các ví dụ trùng toàn bộ mã và tách nhiều lần** ở `lec12-s04-05`, đồng thời dùng lại hình biến đổi để chứng minh ở `lec12-s04-09`.

So với lần đánh giá trước, mức tiến bộ lớn nhất thuộc về **Liên kết ví dụ–toán** và **Cân bằng trực giác–chứng minh**. Mạch dẫn dắt vẫn cần điều chỉnh vì các hình giải thích quan trọng tiếp tục xuất hiện sau thời điểm sinh viên cần chúng.

| Tiêu chí | Điểm |
|---|---:|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
