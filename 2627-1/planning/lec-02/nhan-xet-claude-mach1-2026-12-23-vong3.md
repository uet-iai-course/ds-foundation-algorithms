# Nhận xét của Claude CLI (thay Codex): mạch 1 "Mô hình tính toán MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `378d244`; 11 trang (lec02-s01-01, lec02-s01-02, lec02-s01-03, lec02-s01-04, lec02-s01-05, lec02-s01-06, lec02-s01-07, lec02-s01-08, lec02-s01-09, lec02-s01-10, lec02-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mô hình tính toán MapReduce" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec02-s01-01, lec02-s01-02, lec02-s01-03, lec02-s01-04, lec02-s01-05, lec02-s01-06, lec02-s01-07, lec02-s01-08, lec02-s01-09, lec02-s01-10, lec02-s01-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa mạch 1 "Mô hình tính toán MapReduce" (lec02-s01-01 … lec02-s01-11)

**Tóm tắt.** Lần này tác giả sửa đúng chỗ sai nội dung mà nhận xét trước nêu, và làm thêm phần lớn các đề xuất về nhãn hình:
- lec02-s01-01: phụ đề mới không còn chữ "khóa".
- lec02-s01-09: hình có giá trị của v.
- lec02-s01-10: hình ghi rõ "tới máy 3", "tới máy 4", "gửi 2 lần".
- lec02-s01-11: bảng sửa đúng cột "góp vào", có thêm cột "Chỉ số tổng", và cột "Giới hạn" đã khớp với lec02-s01-05.
- lec02-s01-07: hộp Map ghi "tách số hạng", hộp Reduce ghi "cộng số hạng", gọn hơn cách đề xuất trước.

Các sửa về cấu trúc thì vẫn chưa làm, sang vòng thứ ba vẫn y nguyên:
- **Dòng mạng ở lec02-s01-05 vẫn khiến sinh viên hiểu ngược**: theo số trên trang, mạng nhanh hơn đĩa.
- lec02-s01-07 vẫn là định nghĩa đứng trước mọi bài toán và không có ví dụ số.
- Ứng dụng vẫn dồn ở trang cuối.
- Chưa có bài tập cuối mạch.
- Gần như không trang nào hiện dần theo lượt bấm.

Bản sửa cũng tạo thêm một lỗi nhỏ: tiêu đề cột "Một số đầu vào góp vào" ở lec02-s01-11 dễ đọc thành "vài đầu vào góp vào".

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Kho web có 400 TB. Một máy đọc hết mất 132 ngày. Nếu chia cho 1 000 máy, mỗi máy đọc 400 GB của mình thì chỉ mất 3,2 giờ, nên dữ liệu phải nằm trên nhiều máy. Nhưng kết quả cần tính, như số lần một từ xuất hiện, một thành phần của Av hay một ô của AB, đều là một tổng mà các số hạng nằm ở nhiều máy. Muốn cộng thì phải gửi số hạng qua mạng, và mạng thì dùng chung. Vì vậy cần tính đúng mà gửi ít nhất.

Phần này đi theo thứ tự:
1. Số liệu thời gian (s01-05).
2. Cụm máy và tệp phân tán (s01-06).
3. Thước đo chi phí C = I + H (s01-07).
4. Ba bài toán mẫu (s01-08 đến s01-10).
5. Bảng so sánh: mỗi đầu ra là một tổng; một số đầu vào góp vào 1 tổng hay N tổng (s01-11).

Chỗ tôi chưa kể lại được:
- **Vì sao mạng là nút thắt:** *không rút ra được từ trang chiếu* (lec02-s01-05). Trang ghi "mạng 1 Gb/s" và "đọc đĩa 35 MB/s". Đổi ra thì 1 Gb/s ≈ 125 MB/s, tức mạng nhanh gấp khoảng 3,5 lần đĩa. Dòng "nhiều máy dùng chung" không cho biết bao nhiêu máy, nên tôi không tính được mỗi máy còn bao nhiêu. Câu hỏi "ít dữ liệu qua mạng nhất" vì thế thiếu lý do.

### 2. Các phương pháp xuất hiện

**(a) Chia kho cho nhiều máy cùng đọc (lec02-s01-05)**
- *Ý tưởng:* mỗi máy đọc phần nằm trên đĩa của mình, các máy chạy cùng lúc.
- *Từng bước:* chia 400 TB cho 1 000 máy, mỗi máy 400 GB. Các máy cùng đọc ở 35 MB/s, nên thời gian giảm từ 132 ngày xuống 3,2 giờ. Tôi tự kiểm được phép chia nhờ các hàng "dung lượng" và "đọc đĩa".
- *Vì sao giải được vấn đề:* giải được chuyện đọc chậm. Còn chuyện "tính đúng tổng" thì trang chỉ đặt câu hỏi.

**(b) Cụm máy và hệ thống tệp phân tán (lec02-s01-06)**
- *Ý tưởng:* tệp được chia thành khối, mỗi khối có ba bản sao đặt ở hai tủ.
- *Từng bước:*
  - Máy 1 hỏng, hoặc mất cả tủ 1, thì A và B vẫn còn bản ở tủ 2.
  - Khi đọc, tác vụ lấy bản A ở máy 3. Tác vụ chỉ đọc một bản, vì đọc thêm bản ở máy 4 sẽ đếm trùng.
- *Vì sao giải được vấn đề:* dữ liệu không mất, và mỗi số hạng chỉ được đọc một lần.
- *Khác (a) ở đâu:* thêm độ an toàn và chỗ đặt tác vụ.
- *Chỗ chưa rõ:* trong hình, hộp "tác vụ" nằm **bên ngoài, phía trên tủ 2**, và mũi tên từ máy 3 đi ra khỏi tủ. Nhìn hình, tôi tưởng tác vụ ở một máy khác và đọc qua mạng, trái với nhãn "đọc tại chỗ". Nhãn "đọc một bản" lại nằm trên tủ 1, cách xa mũi tên. Vì vậy "tác vụ chạy ngay trên máy giữ khối" chỉ rút ra được một nửa từ trang chiếu (lec02-s01-06).

**(c) Hai đợt Map/Reduce và chi phí truyền thông (lec02-s01-07)**
- *Ý tưởng:* đo chi phí bằng tổng dữ liệu đi vào mọi tác vụ.
- *Từng bước:*
  - Đợt 1 có m = 3 tác vụ Map. Mỗi tác vụ đọc đĩa vào bộ nhớ và tách số hạng. Phần này là I, ít nhất bằng cả kho.
  - Số hạng đi qua dải "mạng" tới r = 2 tác vụ Reduce để cộng. Phần này là H, tùy thiết kế.
  - Đầu ra của Reduce không tính ở đây, vì sẽ được đếm ở tác vụ sau.
- *Vì sao giải được vấn đề:* có một con số để so sánh các thiết kế, và phần đổi theo thiết kế là H. Lần này tôi kể được Map và Reduce làm gì, nhờ nhãn "tách số hạng" và "cộng số hạng". Đây là tiến bộ rõ.
- *Khác (b) ở đâu:* (b) lo chuyện an toàn và chỗ đọc; (c) đổi sang đo lượng dữ liệu.
- *Chỗ chưa rõ:*
  - I và H đo bằng gì (byte, khối, số mục): *không rút ra được từ trang chiếu* (lec02-s01-07). Dòng đơn vị cũ đã bị bỏ hẳn.
  - Một ví dụ C bằng số: *không rút ra được từ trang chiếu* (lec02-s01-07).
  - "Tùy thiết kế" nghĩa là đổi cái gì thì H đổi: *không rút ra được từ trang chiếu* (lec02-s01-07).

**(d) Gom số hạng qua mạng trong ba bài toán (lec02-s01-08 … lec02-s01-10)**
- *Ý tưởng:* số hạng của mỗi tổng nằm ở nhiều máy, nên phải gửi về một nơi để cộng.
- *Từng bước:*
  - **Đếm từ (s01-08):** máy 1 có một lần "chó", máy 2 có một lần "chó". Hai số đi qua mạng, cộng thành c(chó) = 2.
  - **Ma trận–véc-tơ (s01-09):** v = (1, 2, 3, 4) ghi trên đầu cột. Hàng 4 bị cắt đôi: nửa ở máy 3 cần v₁, v₂; nửa ở máy 4 cần v₃, v₄. Bốn tích gom về y₄ = 11.
  - **Hai ma trận (s01-10):** số 7 của B ở máy 2 được gửi 2 lần, tới máy 3 tính ô 19 và tới máy 4 tính ô 43. Hai ô 22 và 50 không cần số 7.
- *Khác nhau ở đâu:* theo bảng ở s01-11, mỗi lần xuất hiện của một từ góp vào 1 tổng; aᵢⱼ góp vào 1 tổng, vⱼ góp vào "≤ N" tổng; ở bài 3, mỗi số góp vào N tổng. Các ý này khớp với s01-09 và s01-10.
- *Chỗ chưa rõ:*
  - Ở s01-09, bốn nét gom về y₄ không ghi "qua mạng" và không tách theo máy, trong khi s01-08 và s01-10 đều ghi. Tôi không chắc các tích này có đi qua mạng không (lec02-s01-09).
  - Vì sao vⱼ góp vào "≤ N" chứ không phải N: *không rút ra được từ trang chiếu* (lec02-s01-11). Ở s01-09, cả 16 bản ghi, kể cả số 0, đều được giữ, nên mỗi vⱼ dùng cho đủ 4 hàng.
  - Một đầu vào góp vào N tổng thì kéo theo hệ quả gì: *không rút ra được từ trang chiếu* (lec02-s01-11). Dòng kết chỉ nêu điểm chung, không nêu chỗ khác nhau.
  - Zeitgeist là gì, MLlib đóng vai trò gì, "khối con" là gì: *không rút ra được từ trang chiếu* (lec02-s01-11).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời |
|---|---|
| 132 ngày, 3,2 giờ (s01-05) | Thời gian bằng dung lượng chia cho tốc độ đọc đĩa: 400 TB cho một máy, 400 GB cho mỗi máy trong 1 000 máy. Kể được. |
| mạng 1 Gb/s, "nhiều máy dùng chung" (s01-05) | Băng thông mạng. Mạng chậm hay nhanh hơn đĩa, và hệ quả là gì: **không rút ra được** (bit và byte lẫn nhau, không có số máy dùng chung). |
| C = I + H (s01-07) | I (màu cam): lượng đọc từ đĩa vào Map, ít nhất bằng cả kho. H (màu xanh): lượng số hạng gửi qua mạng tới Reduce, tùy thiết kế. Màu trong công thức khớp màu trong hình, rất tốt. Đơn vị và ví dụ số: **không rút ra được**. |
| c(w) = Σᵢ cᵢ(w) (s01-08) | Số lần từ w xuất hiện trong cả kho bằng tổng số lần trong từng văn bản: c(chó) = 1 + 1 = 2. Kể được. |
| yᵢ = Σⱼ aᵢⱼvⱼ (s01-09) | Thành phần i bằng hàng i nhân lần lượt với v rồi cộng lại: y₄ = 1 + 2 + 0 + 8 = 11. Kể được, giá trị v đã có trên hình. |
| (AB)ᵢₖ = Σⱼ aᵢⱼbⱼₖ; (AB)ᵢ₁ = aᵢ₁·5 + aᵢ₂·7 (s01-10) | Ô (i, k) bằng hàng i của A nhân với cột k của B. Số 7 có mặt trong mọi ô của cột 1, tức N = 2 ô, nên phải gửi 2 lần. Kể được. |
| Bảng "Chỉ số tổng", "góp vào" (s01-11) | Chỉ số tổng là w, i, (i, k). Số tổng mà một đầu vào góp vào là 1, 1 hoặc "≤ N", N. Dấu "≤" **không rút ra được**. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Đổi phụ đề, bỏ chữ "khóa" | s01-01 | **Đã làm, tốt** | Đúng nguyên văn. Phụ đề giờ báo trước đúng câu hỏi của s01-05. |
| Gộp s01-02 với s01-03 | s01-02, 03 | Chưa | Vì vậy vẫn không còn trang trống cho bài tập. |
| Hàng "qua mạng", so với đĩa | s01-05 | **Chưa** | Đây là lần thứ ba nêu. Vẫn là lỗ hổng lớn nhất của mạch. |
| Câu cầu nối "đếm 'chó' cần số đếm từ mọi máy" | s01-05 | Chưa | Phụ đề s01-01 bù được một phần. |
| Đổi "nút" thành "máy" | s01-06 | **Đã làm** | |
| Dòng "tác vụ chạy ở máy giữ khối, đọc một bản" | s01-06 | Chưa | Thiếu dòng này càng lộ ra vì hộp tác vụ trong hình nằm ngoài máy 3. |
| Dời nhãn "đọc một bản" | s01-06 | Chưa | |
| Dời s01-07 ra sau bài toán | s01-07 | Chưa | |
| Nói Map, Reduce làm gì | s01-07 | **Đã làm, theo cách khác, tốt** | Nhãn "tách số hạng" và "cộng số hạng" nằm ngay trong hộp, gọn hơn thêm một dòng chữ. |
| Đơn vị của I, H | s01-07 | Một phần | Bỏ được chữ "cặp" chưa định nghĩa, nhưng giờ trang không còn đơn vị nào. |
| Câu "Trực quan" nêu lý do | s01-07 | Một phần | Câu hiện tại chỉ là nửa đầu của đề xuất. Lý do nằm rải ở các nhãn "đĩa vào bộ nhớ" và "đếm ở tác vụ sau". |
| Ví dụ I = 5, H = ? | s01-07 | Chưa | |
| Hiện dần 3 lượt | s01-07 | Chưa | |
| Mục tiêu, ứng dụng, hiện dần | s01-08 | Chưa | |
| Ghi giá trị v | s01-09 | **Đã làm, tốt** | Thanh v = 1, 2, 3, 4 có nhãn v. |
| Nét gom màu xanh, tách theo máy | s01-09 | Một phần | Nét đã màu xanh, nhưng chưa tách theo máy và chưa có nhãn "qua mạng". |
| n ≤ N², giữ cả số 0 | s01-09 | Chưa | |
| Gắn nơi tính ô, ghi "gửi 2 lần" | s01-10 | **Đã làm, tốt** | Sát với đề xuất. |
| Bỏ phép nhân TeX, dùng hình chưa có mũi tên cho câu hỏi | s01-10 | Chưa | Trang vẫn dày, tiêu đề sát mép trên. |
| Sửa cột "góp vào" | s01-11 | **Đã làm, nội dung đúng** | Tiêu đề "Một số đầu vào…" mơ hồ; "vⱼ: ≤ N" chưa có lý do. |
| Thêm cột "Chỉ số tổng" | s01-11 | **Đã làm** | |
| Thống nhất cột "Giới hạn" với s01-05 | s01-11 | **Đã làm** | |
| Bỏ cột ứng dụng, chuyển về từng trang | s01-11 | Chưa | Cột chỉ đổi tên từ "Hệ thống" thành "Ứng dụng". |
| Dòng kết nêu hệ quả (1 tổng hay N tổng) | s01-11 | Chưa | |
| Bài tập cuối mạch | — | Chưa | Mạch 1 vẫn là mạch giảng duy nhất không có bài tập. |

Tính chung: 9 đề xuất đã làm (8 làm tốt, 1 làm đúng nội dung nhưng còn sót chữ), 4 làm một phần, khoảng 13 chưa làm. Phần đã làm vẫn là nhãn và nội dung tại chỗ. Phần dời trang, gộp trang, lượt bấm và bài tập thì chưa động tới.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 là mạch đặt bài toán, không có thuật toán riêng. Vì vậy chỉ xét các bước bài toán → ví dụ → ứng dụng → tính chất → (ý tưởng chung) → bài tập cuối mạch, cộng thêm việc hiện dần theo lượt bấm. Các bước mã giả, cài đặt, đánh giá, cải tiến nằm ở mạch 2–7.

| Bước | Bài 1 (s01-08) | Bài 2 (s01-09) | Bài 3 (s01-10) | Lệch |
|---|---|---|---|---|
| Bài toán | có đầu vào, đầu ra | có | có | Không lệch: mục tiêu chung đã nêu ở s01-01 và s01-05. |
| Ví dụ | chó: 1 + 1 | y₄ = 11, có v | 2 × 2, số 7 | Không lệch. |
| Ứng dụng | ở s01-11 | ở s01-11 | ở s01-11 | **Lệch:** ứng dụng đứng sau tính chất của cả ba bài. Quy tắc "nêu một lần cho mỗi bài toán" thì đạt. Zeitgeist và MLlib chưa nói vai trò trong hệ thống. |
| Tính chất | "Không máy nào có đủ hai lần chó" | "Hàng 4 ở hai máy" | (AB)ᵢ₁ chứa 7 ở mọi i, có lập luận tổng quát | Bảng s01-11 đúng, nhưng "≤ N" không có chỗ dựa. |
| Ý tưởng chung, thước đo | s01-07 đứng **trước** cả ba bài | | | **Lệch:** đánh giá (C = I + H) và ý tưởng (hai đợt Map/Reduce) đứng trước bài toán và ví dụ. Bản thân trang cũng không có ví dụ. |
| Hiện dần | không | không | 1 lượt | **Lệch:** s01-06, s01-07, s01-08, s01-09, s01-11 hiện tất cả cùng lúc. |
| Bài tập cuối mạch | — | — | — | **Lệch:** không có. |

Trang s01-06 (cụm máy, tệp phân tán) đứng trước bài toán là chấp nhận được: đó là bối cảnh của bài toán ("dữ liệu ở nhiều máy"), không phải cài đặt của thuật toán.

**Ngân sách trang.** Các mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đúng bằng trần NT-DSFA-16. Mọi đề xuất dưới đây giữ mạch 1 ở 11 trang.

---

## Góp ý theo trang (xếp theo mức ưu tiên)

### 1. lec02-s01-05: sửa dòng mạng (ưu tiên cao nhất)

Đây là lần thứ ba nêu. Nếu không sửa, sinh viên chịu đọc số sẽ kết luận ngược với ý đồ của cả bài. Đề xuất thay hàng "mạng" bằng hàng dưới đây, chữ màu xanh lam theo mã màu "qua mạng":

| Kho web | một máy | 1 000 máy |
|---|---|---|
| gửi qua mạng: 40 máy chung đường 1 Gb/s ≈ 125 MB/s, mỗi máy ≈ 3 MB/s | — | 400 GB mỗi máy: ≈ 36 giờ |

Phép tính: 400·10⁹ ÷ 3,1·10⁶ ≈ 1,3·10⁵ giây ≈ 36 giờ. Số 40 máy là giả định để minh họa; tác giả có thể thay bằng số đúng với cụm máy mình muốn kể. Đặt 3,2 giờ (đọc) cạnh 36 giờ (gửi) là đủ để câu hỏi "ít dữ liệu qua mạng nhất" tự hiện ra. Viết rõ "1 Gb/s ≈ 125 MB/s" để sinh viên không phải tự đổi bit sang byte.

Nếu muốn giữ một con số đơn giản hơn: *"cả kho qua một đường 1 Gb/s: ≈ 37 ngày"*.

### 2. lec02-s01-07: thêm ví dụ, đơn vị, lượt bấm; dời ra sau s01-11

- **Dời** trang này ra sau s01-11. Khi đó trang thành "ý tưởng chung" trả lời cho dòng kết của bảng: mỗi đầu ra là một tổng có số hạng ở nhiều máy, nên ta tách số hạng ở máy giữ dữ liệu, gửi về nơi cộng, và đo chi phí bằng C = I + H. Thứ tự này khớp NT-DSFA-14 (tính chất → ý tưởng) và dẫn thẳng sang mạch 2.
- **Đổi hình về ví dụ đếm từ:** m = 2, r = 2, khớp với s02-05.
  - Hai hộp Map ghi "mèo chó mèo" và "chó chim".
  - Nhãn cam: *"I = 3 + 2 = 5 từ"*.
  - Các mũi tên xanh qua mạng ghi *"H = ? (mạch 2)"*.
- **Đơn vị:** thêm một dòng: *"Đo bằng số mục dữ liệu (từ, số); với kho thật thì đổi ra byte."*
- **Lý do I vẫn tính:** dưới nhãn "đĩa vào bộ nhớ" thêm *"= truyền khối (nhắc lại s01-02)"*. Như vậy dòng "quét F khối: F lần truyền" ở s01-02 có chỗ dùng ngay.
- **Hiện dần 3 lượt:** (1) đĩa → Map, I = 5; (2) dải mạng, H = ?; (3) đầu ra bị gạch, "đếm ở tác vụ sau".

Nếu tác giả muốn giữ vị trí hiện tại thì ít nhất cũng phải có ví dụ số và lượt bấm. Không có ví dụ, đây là trang duy nhất của mạch mà công thức không đi kèm số.

### 3. Bài tập cuối mạch (trang mới, lấy chỗ từ việc gộp s01-02 vào s01-03)

**Gộp:** đưa nội dung s01-02 thành một dòng cuối của trang "Mục tiêu học tập": *"Nhắc lại: quét F khối tốn F lần truyền; hàm băm đưa cùng khóa vào cùng thùng. Ký hiệu: m tác vụ Map, r tác vụ Reduce, mỗi tác vụ một máy."* Nên thêm một mục tiêu cho mạch 1: *"Viết đầu ra thành tổng, chỉ ra chỉ số của tổng và số tổng mỗi đầu vào góp vào."*

**Trang bài tập.** *Câu hỏi:* với mỗi bài dưới đây, viết đầu ra thành tổng, nêu chỉ số của tổng, và cho biết mỗi số đầu vào góp vào mấy tổng.
- (a) Doanh thu theo cửa hàng, từ các hóa đơn (cửa hàng, số tiền) nằm trên nhiều máy.
- (b) Tổng từng cột của ma trận ở s01-09.
- (c, nâng cao) Ô (j, k) của AᵀA.

*Lời giải (hiện sau một lượt bấm):*
- (a) Chỉ số là cửa hàng; mỗi hóa đơn góp vào 1 tổng; I ít nhất bằng số hóa đơn.
- (b) z = (4, 4, 3, 4); chỉ số là j; mỗi aᵢⱼ góp vào 1 tổng. Cột 4 nằm ở máy 2 và máy 4.
- (c) aᵢⱼ góp vào hàng j và cột j của AᵀA, tức 2N − 1 ô.

**Phương án không tốn trang:** thêm vào bảng s01-11 một hàng thứ tư, ghi *"Bài tập: tổng từng cột của A (s01-09)"*, các ô để trống và hiện sau một lượt bấm: chỉ số j; mỗi aᵢⱼ góp vào 1 tổng; z = (4, 4, 3, 4).

### 4. lec02-s01-11: sửa tiêu đề cột, dấu "≤", dòng kết

- Đổi tiêu đề cột **"Một số đầu vào góp vào"** thành **"Mỗi số đầu vào góp vào mấy tổng"**. "Một số" trong tiếng Việt dễ đọc thành "vài".
- Viết các ô theo cùng một mẫu:
  - đếm từ: *mỗi lần xuất hiện: 1*;
  - ma trận–véc-tơ: *aᵢⱼ: 1; vⱼ: N (mọi hàng)*;
  - hai ma trận: *aᵢⱼ, bⱼₖ: N*.

  Bỏ dấu "≤", vì ví dụ ở s01-09 giữ cả số 0. Nếu muốn giữ thì phải ghi lý do: *"ít hơn N nếu bỏ số 0"*.
- **Dòng kết** đổi thành: *"Mỗi đầu ra là một tổng có số hạng ở nhiều máy. Góp vào 1 tổng thì chỉ cần gom (mạch 2–5); góp vào N tổng thì phải gửi nhiều bản (mạch 6–7)."* Dòng này cho sinh viên lý do để học năm mạch tiếp theo theo đúng thứ tự đó.
- Có thể ghi *"(sẽ là khóa)"* dưới tiêu đề cột "Chỉ số tổng", để nối với dòng "cùng khóa, cùng thùng" ở s01-02 mà vẫn để câu hỏi "khóa nào?" ở s04-01.
- **Hiện dần theo hàng:** mỗi lượt bấm hiện một bài toán.
- Nếu chuyển ứng dụng về từng trang (mục 6) thì bỏ cột "Ứng dụng". Bảng sẽ đủ rộng để "ma trận–véc-tơ" và "N ≈ 10¹²" không bị ngắt dòng, và tiêu đề trang thành "So sánh ba bài toán".

### 5. lec02-s01-06: chỉnh hình "khi đọc"

- Vẽ hộp "tác vụ" **bên trong máy 3**, cạnh bản A, với mũi tên ngắn không ra khỏi máy. Hình hiện tại đặt tác vụ ngoài tủ 2 và mũi tên đè lên chữ "tủ 2", trái với nhãn "đọc tại chỗ".
- Gộp hai nhãn "đọc tại chỗ" và "đọc một bản" thành một nhãn sát mũi tên.
- Kéo thêm nét đứt từ "đọc thêm: đếm trùng" tới bản A xám ở máy 1, hoặc ghi chú *"bản xám: không đọc"*.
- Hiện dần hai lượt: (1) ô "khi hỏng"; (2) ô "khi đọc".
- Thêm dòng chữ thứ tư: *"Tác vụ chạy ở máy giữ khối, đọc đúng một bản: không qua mạng, không đếm trùng."*

### 6. Ứng dụng về từng trang bài toán (không tốn trang)

Mỗi trang thêm một dòng, nói rõ vai trò trong hệ thống thật:
- **lec02-s01-08:** *"Google Trends (trước là Zeitgeist): đếm số lần mỗi truy vấn trong nhật ký tìm kiếm; mỗi truy vấn là một c(w)."*
- **lec02-s01-09:** *"PageRank (Bài 03): mỗi vòng lặp là một lần y = Av, N ≈ 10¹² trang."*
- **lec02-s01-10:** *"Spark MLlib (BlockMatrix): nhân hai ma trận lớn đã chia khối trên cụm máy; cách chia khối học ở mạch 7."*

Như vậy mỗi bài toán vẫn chỉ được nêu ứng dụng một lần, và ứng dụng đứng trước tính chất.

### 7. lec02-s01-08, lec02-s01-09, lec02-s01-10: lượt bấm và chi tiết

- **s01-08**, ba lượt: (1) hai máy và hai văn bản; (2) c₁(chó), c₂(chó); (3) hai mũi tên "qua mạng" và c(chó) = 2, kèm câu "Không máy nào có đủ…".
- **s01-09:**
  - Thêm nhãn *"qua mạng"* trên các nét xanh để khớp với s01-08 và s01-10. Tách hai nét 1·1, 1·2 xuất phát từ máy 3 và hai nét 0·3, 2·4 từ máy 4.
  - Đổi nhãn thành *"n = 16 bản ghi, giữ cả số 0"*.
  - Hiện dần ba lượt: hàng 4 viền đậm → bốn tích → y₄ = 11.
- **s01-10:** trước lượt bấm, có thể thay phép nhân TeX bằng chính hình máy 1: A, máy 2: B ở trạng thái chưa có mũi tên. Lượt bấm 1 hiện mũi tên, "gửi 2 lần" và các phương trình có ô vuông. Trang sẽ thoáng hơn. Đây là việc nên làm nhưng không gấp.
- Dòng "Mục tiêu" riêng cho từng trang bài toán: tôi rút lại đề xuất này. Phụ đề s01-01 và câu hỏi ở s01-05 đã nêu mục tiêu chung; lặp lại ba lần chỉ làm trang đông thêm.

### Cấu trúc đề xuất (giữ 11 trang)

| Thứ tự | Trang | Thay đổi |
|---|---|---|
| 1 | s01-01 | giữ |
| 2 | s01-03 + s01-02 | **gộp**; thêm mục tiêu của mạch 1 |
| 3 | s01-04 | giữ |
| 4 | s01-05 | hàng "gửi qua mạng ≈ 36 giờ" |
| 5 | s01-06 | tác vụ đặt trong máy 3; dòng thứ tư; 2 lượt bấm |
| 6 | s01-08 | thêm ứng dụng; 3 lượt bấm |
| 7 | s01-09 | thêm ứng dụng; nhãn "qua mạng"; 3 lượt bấm |
| 8 | s01-10 | thêm ứng dụng; (tùy chọn) hình thay phép nhân TeX |
| 9 | s01-11 | bảng tính chất: sửa tiêu đề cột, bỏ "≤", dòng kết nêu hệ quả, bỏ cột ứng dụng |
| 10 | s01-07 | **dời** về đây: ví dụ I = 5, H = ?; đơn vị; 3 lượt bấm |
| 11 | **mới** | bài tập cuối mạch (hoặc dùng phương án hàng thêm vào bảng s01-11) |

---

## Chấm điểm

Mục Kể lại như sinh viên tốt hơn rõ so với vòng trước: Map và Reduce làm gì, giá trị v, nơi tính các ô của AB, và bảng s01-11 nay đều kể lại được. Nhưng vẫn chưa đầy đủ chỉ từ mặt trang:
- vì sao mạng là nút thắt (s01-05), đây là chỗ hỏng ý đồ;
- đơn vị và ví dụ số của C (s01-07);
- vì sao "vⱼ: ≤ N" (s01-11);
- vai trò của các ứng dụng (s01-11).

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" vẫn dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,0 |
