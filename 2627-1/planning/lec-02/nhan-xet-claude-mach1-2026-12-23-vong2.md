# Nhận xét của Claude CLI (thay Codex): mạch 1 "Mô hình tính toán MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 11 trang (lec02-s01-01, lec02-s01-02, lec02-s01-03, lec02-s01-04, lec02-s01-05, lec02-s01-06, lec02-s01-07, lec02-s01-08, lec02-s01-09, lec02-s01-10, lec02-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa của mạch 1 (lec02-s01-01 … lec02-s01-11)

**Tóm tắt.** Bản sửa đã làm tốt những đề xuất về hình và nhãn: lec02-s01-05 có nhãn rõ nghĩa, lec02-s01-09 bỏ ma trận TeX trùng lặp, lec02-s01-10 có thêm hình "máy 1: A, máy 2: B, số 7 qua mạng" sát với đề xuất. Các đề xuất về cấu trúc thì chưa làm:
- trang chi phí vẫn đứng trước mọi bài toán;
- ứng dụng vẫn dồn ở trang cuối;
- chưa có bài tập cuối mạch;
- trang bài toán chưa có dòng mục tiêu;
- hình chưa hiện dần theo lượt bấm.

Bản sửa còn tạo thêm một lỗi nội dung. Cột "Số hạng góp vào" ở lec02-s01-11 ghi N cho nhân hai ma trận, nhưng số hạng aᵢⱼbⱼₖ chỉ góp vào một ô. Thứ góp vào N ô là *phần tử đầu vào* b₂₁ = 7, đúng như lec02-s01-10 vừa chỉ ra.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Kho web 400 TB. Một máy đọc hết mất 132 ngày, còn 1 000 máy, mỗi máy đọc 400 GB của mình, thì mất 3,2 giờ. Vì vậy dữ liệu phải chia cho nhiều máy. Nhưng các kết quả cần tính (số lần một từ xuất hiện, một thành phần của Av, một ô của AB) đều là một tổng mà số hạng nằm ở nhiều máy. Muốn cộng thì phải gửi số hạng qua mạng, và mạng thì dùng chung, nên phải tính đúng mà gửi ít nhất. Phần này đi từ số liệu thời gian, qua cụm máy và hệ thống tệp, tới cách đo chi phí C = I + H, rồi ba bài toán mẫu, cuối cùng là bảng so sánh kèm ứng dụng.

Những chỗ tôi chưa kể lại được:
- **Mạng có thật sự là nút thắt không:** *không rút ra được từ trang chiếu* (lec02-s01-05). Tôi đổi ra 1 Gb/s ≈ 125 MB/s, nhanh hơn đĩa 35 MB/s. Trang có ghi "nhiều máy dùng chung", nhưng không nói bao nhiêu máy, cũng không tính hệ quả. Đọc đúng chữ trên trang, tôi lại thấy mạng nhanh hơn đĩa.
- **"Tổng theo khóa" ở lec02-s01-01 nghĩa là gì:** *không rút ra được từ trang chiếu* (lec02-s01-01, lec02-s01-11). Chữ "khóa" chỉ xuất hiện ở dòng "hàm băm: cùng khóa, cùng thùng" (lec02-s01-02). Không trang nào nói khóa của c(w) là w, của yᵢ là i.

### 2. Các phương pháp xuất hiện

**(a) Chia kho cho nhiều máy cùng đọc (lec02-s01-05)**
- *Ý tưởng:* mỗi máy đọc phần trên đĩa của mình, các máy chạy cùng lúc.
- *Từng bước:* 400 TB chia cho 1 000 máy, mỗi máy giữ 400 GB. Các máy đọc song song với tốc độ đĩa 35 MB/s, nên thời gian giảm từ 132 ngày xuống 3,2 giờ.
- *Vì sao giải được vấn đề:* giải được chuyện đọc quá lâu. Còn chuyện "tính đúng tổng" thì trang chỉ đặt câu hỏi.
- Lần này tôi tự kiểm được phép chia (400 TB ÷ 35 MB/s ≈ 132 ngày), nhờ nhãn "dung lượng" và "đọc đĩa" đã rõ.

**(b) Cụm máy và hệ thống tệp phân tán (lec02-s01-06)**
- *Ý tưởng:* tệp chia thành khối, mỗi khối có ba bản sao đặt ở hai tủ.
- *Từng bước:*
  - Máy 1 hỏng, hoặc mất cả tủ 1, thì A và B vẫn còn bản ở tủ 2.
  - Khi đọc, tác vụ chạy ngay trên máy 3 và đọc bản A tại chỗ. Chỉ đọc một bản, vì đọc thêm bản ở máy 4 sẽ đếm trùng.
- *Vì sao giải được vấn đề:* dữ liệu không mất, và việc đọc không phải qua mạng.
- *Khác (a) ở đâu:* thêm độ an toàn và nơi đặt tác vụ.
- *Chỗ chưa rõ:* "nút" và "máy" có phải một thứ không? Trang dùng cả hai từ.

**(c) Hai đợt Map/Reduce và chi phí truyền thông (lec02-s01-07)**
- *Ý tưởng:* đo chi phí bằng tổng dữ liệu đi vào mọi tác vụ.
- *Từng bước:*
  - Đợt 1 có m = 3 tác vụ Map, mỗi tác vụ đọc đĩa của mình vào bộ nhớ. Phần này là I, ít nhất bằng cả kho.
  - Dữ liệu qua dải "mạng" tới r = 2 tác vụ Reduce. Phần này là H, tùy thiết kế.
  - Đầu ra của Reduce không tính ở đây, vì sẽ được đếm ở tác vụ sau.
- *Vì sao giải được vấn đề:* có một con số để so sánh các thiết kế, và phần thay đổi theo thiết kế là H.
- *Khác (b) ở đâu:* (b) nói chuyện an toàn và chỗ đọc; (c) đổi thước đo sang lượng dữ liệu.
- *Chỗ chưa rõ:*
  - Map và Reduce tính gì, mũi tên xanh chở gì, và "cặp" (trong "Đơn vị: byte hay cặp") là cặp gì: *không rút ra được từ trang chiếu* (lec02-s01-07).
  - Vì sao đọc tại chỗ vẫn tính, trong khi lec02-s01-06 vừa khen đọc tại chỗ: trang chỉ khẳng định "đĩa vào bộ nhớ", không nêu lý do. *Không rút ra được từ trang chiếu* (lec02-s01-07).

**(d) Gom số hạng qua mạng ở ba bài toán (lec02-s01-08 … lec02-s01-10)**
- *Ý tưởng:* số hạng của mỗi tổng nằm ở nhiều máy, nên phải gửi về một nơi để cộng.
- *Từng bước:*
  - **Đếm từ:** máy 1 có một lần "chó", máy 2 có một lần "chó". Hai số qua mạng, cộng lại được c(chó) = 2.
  - **Ma trận–véc-tơ:** hàng 4 bị cắt đôi, nửa ở máy 3, nửa ở máy 4. Máy 3 cần v₁, v₂, máy 4 cần v₃, v₄. Bốn tích gom về y₄ = 11.
  - **Hai ma trận:** số 7 của B nằm ở máy 2 và phải tới hai ô (1,1) và (2,1) của AB. Hai ô 22 và 50 không cần số 7.
- *Khác nhau ở đâu:* theo bảng lec02-s01-11, ở hai bài đầu mỗi thứ góp vào 1 tổng, ở bài 3 góp vào N tổng.
- *Chỗ chưa rõ:*
  - Giá trị của v: *không rút ra được từ trang chiếu* (lec02-s01-09). Tôi phải đoán v = (1, 2, 3, 4) từ phép tính y₄.
  - Vì sao có cả n lẫn N: *không rút ra được từ trang chiếu* (lec02-s01-09).
  - Ô (1,1) và (2,1) được tính ở máy nào, và "tới 2 ô" có nghĩa là gửi 2 lần không: *không rút ra được từ trang chiếu* (lec02-s01-10). Nếu cả hai ô tính ở cùng một máy thì chỉ cần gửi số 7 một lần.
  - Bảng lec02-s01-11 ghi "Số hạng góp vào: N" cho hai ma trận. Nhưng ở lec02-s01-10, số hạng 2·7 chỉ có trong ô 19. Thứ đi tới 2 ô là *số 7*, không phải số hạng. Hai trang mâu thuẫn nhau.
  - Ở bài 2, v_j dùng cho mọi hàng, vậy v_j góp vào N tổng chứ không phải 1. Bảng không nói điều này, dù lec02-s01-09 vừa viết "máy nào cũng cần một phần v".
  - Zeitgeist là gì, MLlib làm gì, "khối con" là gì: *không rút ra được từ trang chiếu* (lec02-s01-11).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời |
|---|---|
| 132 ngày, 3,2 giờ (s01-05) | Thời gian bằng dung lượng chia cho tốc độ đọc đĩa. Một máy chia 400 TB, mỗi máy trong 1 000 máy chia 400 GB. Kể được, dù trang không ghi phép chia. |
| "Mạng ≈ 1 Gb/s, nhiều máy dùng chung" (s01-05) | Băng thông mạng. So với đĩa thì mạng chậm hơn hay nhanh hơn: **không rút ra được** (đơn vị bit và byte lẫn nhau, không có số máy dùng chung). |
| C = I + H (s01-07) | I là lượng đọc từ đĩa vào Map, ít nhất bằng cả kho. H là lượng gửi qua mạng tới Reduce, tùy thiết kế. Tổng hai phần là chi phí cần làm nhỏ. Đơn vị "cặp" và một ví dụ số **không rút ra được**. |
| c(w) = Σᵢ cᵢ(w) (s01-08) | Số lần từ w xuất hiện trong cả kho bằng tổng số lần trong từng văn bản: c(chó) = 1 + 1. |
| yᵢ = Σⱼ aᵢⱼvⱼ (s01-09) | Thành phần i bằng hàng i nhân lần lượt với v rồi cộng: y₄ = 11. Giá trị v phải tự đoán. |
| (AB)ᵢₖ = Σⱼ aᵢⱼbⱼₖ; (AB)ᵢ₁ = aᵢ₁·5 + aᵢ₂·7 (s01-10) | Ô (i, k) bằng hàng i của A nhân với cột k của B. Số 7 có mặt trong mọi ô của cột 1, tức N = 2 ô. Kể được rõ. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Nhãn "Kho web", "đọc đĩa 35 MB/s" | s01-05 | **Đã làm, tốt** | Bảng có hàng "dung lượng" và "đọc đĩa"; sinh viên tự kiểm được 132 ngày. |
| Dòng "thời gian = dung lượng ÷ tốc độ" | s01-05 | Chưa | Thiếu không nghiêm trọng, nhưng nên có để nối sang dòng mạng. |
| Dòng mạng có số liệu, so với đĩa, nêu hệ quả | s01-05 | **Một phần** | Có "1 Gb/s, nhiều máy dùng chung". Không có phép so sánh, nên đọc đúng chữ trên trang thì mạng (125 MB/s) lại nhanh hơn đĩa. Sửa xong mà vẫn có thể làm sinh viên hiểu ngược. |
| Cầu nối "c(chó) cần số đếm từ mọi máy" | s01-05 | Chưa | Câu hỏi "tổng có số hạng ở nhiều máy" vẫn xuất hiện đột ngột. |
| Quy tắc bản sao ở tủ khác | s01-06 | **Đã làm** | "Bản sao ở hai tủ: mất tủ 1, khối vẫn còn". Ngắn gọn, khớp hình. |
| Thống nhất "máy"/"nút" | s01-06 | Chưa | |
| Nối "đếm trùng" với "mỗi số hạng đúng một lần" | s01-06 | Chưa | |
| Dời trang chi phí ra sau đếm từ | s01-07 | Chưa | C = I + H vẫn là định nghĩa không có ví dụ. |
| Một dòng nói Map, Reduce là gì | s01-07 | Chưa | Hình "đợt 1/đợt 2" cho biết ai đọc, ai nhận, nhưng chưa cho biết chúng làm gì. |
| Đơn vị của I, H | s01-07 | **Một phần** | Có "byte hay cặp", nhưng "cặp" chưa được định nghĩa trước mạch 2. |
| Lý do đọc tại chỗ vẫn tính | s01-07 | **Một phần** | Có nhãn "đĩa vào bộ nhớ" và "đầu ra: không tính, đếm ở tác vụ sau". Nhãn thứ hai rất tốt, nhưng câu "Trực quan" chỉ nhắc lại nhãn, không nói vì sao. |
| Ví dụ số I = 5, H = ? | s01-07 | Chưa | |
| Mục tiêu, ứng dụng, hiện dần ở trang đếm từ | s01-08 | Chưa | |
| Bỏ ma trận TeX trùng lặp | s01-09 | **Đã làm, tốt** | Trang thoáng hơn, hình là trọng tâm. |
| Ghi giá trị v trên đầu cột | s01-09 | **Một phần** | Có "cần v₁, v₂", nhưng thiếu giá trị. |
| Tên khối A₁₁…A₂₂; mũi tên xanh "qua mạng"; n ≤ N² | s01-09 | Chưa (riêng n chỉ có "16 bản ghi") | Các nét gom về y₄ vẫn màu xám, lệch mã màu với s01-08 và s01-10. |
| Hình máy cho bài 3 | s01-10 | **Đã làm, tốt** | Sát đề xuất: ô 7 viền đậm, hai mũi tên xanh "qua mạng", 22 và 50 tô xám "không cần 7". |
| Lượt bấm câu hỏi → mũi tên → công thức | s01-10 | Một phần | Có một lượt bấm, từ câu hỏi sang lời giải cùng hình. |
| Bỏ "chia cả j" | s01-11 | **Đã làm** | |
| Bỏ cột "Hệ thống", chuyển ứng dụng về từng trang | s01-11 | Chưa | Tiêu đề còn được đổi thành "… và ứng dụng", tức là giữ ý đồ dồn ứng dụng về cuối. |
| Thêm cột "Chỉ số của tổng" | s01-11 | Chưa | Thay bằng cột "Số hạng ở". Cột này hữu ích nhưng không nối được với chữ "khóa". |
| Đổi tên cột "góp vào" | s01-11 | **Làm nhưng sai** | "Số hạng góp vào: N" sai với bài 3 (xem tóm tắt). |
| Thống nhất cột "Giới hạn" với s01-05; dòng kết hệ quả | s01-11 | Chưa | |
| Gộp s01-02 với s01-03 để lấy chỗ cho bài tập cuối mạch | s01-02, 03 | Chưa | Mạch 1 vẫn là mạch duy nhất không có bài tập. |

Tính chung: 6 đề xuất làm tốt, 5 làm một phần, 1 làm sai, khoảng 15 chưa làm. Phần đã làm chủ yếu là hình và nhãn; phần về trình tự và cấu trúc gần như còn nguyên.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 không có thuật toán. Vì vậy chỉ xét các bước bài toán → ví dụ → ứng dụng → tính chất → bài tập cuối mạch, cộng thêm việc hiện dần theo lượt bấm. Các bước ý tưởng, mã giả, cài đặt, đánh giá, cải tiến thuộc mạch 2–7, nên không áp dụng ở đây.

| Bước | Bài 1 (s01-08) | Bài 2 (s01-09) | Bài 3 (s01-10) | Lệch |
|---|---|---|---|---|
| Bài toán | có đầu vào, đầu ra; thiếu mục tiêu | như bài 1 | như bài 1 | Mục tiêu "đúng, H nhỏ" chỉ nằm ở s01-05, không lặp lại ở trang bài toán. |
| Ví dụ | có (chó) | có (y₄ = 11), thiếu giá trị v | có (2×2) | |
| Ứng dụng | ở s01-11 | ở s01-11 | ở s01-11 | **Lệch:** ứng dụng đứng sau tính chất của cả ba bài. Mỗi bài được nêu ứng dụng một lần, nên quy tắc này đạt. Riêng MLlib chưa nói rõ vai trò. |
| Tính chất | "Không máy nào có đủ hai lần chó" | "Hàng 4 nằm ở hai máy…" | b₂₁ tới N ô, có công thức tổng quát (AB)ᵢ₁ | Bảng s01-11 nêu sai tính chất của bài 3 và bỏ sót tính chất v_j dùng cho N tổng ở bài 2. |
| Mô hình chi phí | s01-07 đứng **trước** mọi bài toán | | | **Lệch:** định nghĩa đứng trước ví dụ. Hình dùng các hộp Map, Reduce chưa được giải thích. |
| Hiện dần | không | không | một lượt | **Lệch:** s01-07, s01-08, s01-09 hiện cả hình một lần. |
| Bài tập cuối mạch | — | — | — | **Lệch:** không có. |

**Ngân sách trang:** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đúng bằng trần. Mọi đề xuất dưới đây giữ nguyên 11 trang cho mạch 1.

---

## Góp ý theo trang (những gì còn cần sửa)

**lec02-s01-01.** Đổi phụ đề thành *"Tính đúng các tổng có số hạng ở nhiều máy, chuyển ít dữ liệu qua mạng nhất."* Phụ đề hiện tại dùng chữ "khóa", mà trong mạch 1 sinh viên chưa biết khóa là gì. Nếu muốn giữ chữ "khóa" thì phải có cột nối ở s01-11 (xem dưới).

**lec02-s01-02 và lec02-s01-03: gộp thành một trang.** Trang "Mục tiêu học tập" thêm dòng cuối: *"Nhắc lại: hàm băm đưa cùng khóa vào cùng thùng; quét F khối tốn F lần truyền. Ký hiệu: m tác vụ Map, r tác vụ Reduce, mỗi tác vụ một máy."* Dòng "quét F khối" chỉ dùng ở s08-05, nên chỉ cần nhắc một dòng. Trang được giải phóng dùng cho bài tập cuối mạch.

**lec02-s01-05 (sửa quan trọng nhất).** Dòng mạng phải làm sinh viên thấy được nút thắt, chứ không chỉ nêu một con số. Đề xuất thêm một hàng vào bảng, chữ màu xanh lam theo mã màu "qua mạng" của s01-07, s01-08 và s01-10:
- Cột 1: *"gửi qua một đường mạng 1 Gb/s ≈ 125 MB/s"*.
- Cột 1 000 máy: *"400 TB: ≈ 37 ngày"*, vì 4·10¹⁴ ÷ 1,25·10⁸ ≈ 3,2·10⁶ giây.

Hai con số 3,2 giờ và 37 ngày đặt cạnh nhau sẽ tự nói lên câu hỏi trong hộp. Nếu tác giả có số máy dùng chung một đường thì ghi thêm tốc độ còn lại cho mỗi máy, ví dụ chia cho 1 000 máy còn ≈ 0,125 MB/s, chậm hơn đĩa khoảng 280 lần. Đặt ngay trên hộp câu hỏi một dòng cầu nối: *"Nhưng đếm 'chó' cần số đếm từ mọi máy."*

**lec02-s01-06.**
- Đổi "nút trong tủ" thành "máy trong tủ".
- Thêm dòng thứ tư: *"Tác vụ chạy ở máy giữ khối, đọc đúng một bản: không qua mạng, không đếm trùng."* Dòng này nối hình "khi đọc" với I ở s01-07 và với tính đúng ở mạch 2.
- Nhãn "đọc một bản" đang lơ lửng phía trên tủ 1. Nên dời sát mũi tên từ bản A ở máy 3.

**lec02-s01-07: dời ra sau lec02-s01-08.**
- Thêm một dòng dưới tiêu đề: *"Map, Reduce: hai đợt tác vụ; người dùng viết hàm cho mỗi đợt (mạch 2)."*
- Đổi đơn vị thành *"byte khi ước lượng kho; số mục (từ, số đếm) khi chạy tay"*, để chưa phải dùng chữ "cặp".
- Thay câu "Trực quan" bằng lý do: *"Mỗi dữ liệu tính đúng một lần, khi vào tác vụ dùng nó: đọc từ đĩa cũng là vào bộ nhớ; đầu ra tính ở tác vụ sau."* Câu này dùng lại ý của nhãn "đếm ở tác vụ sau" vốn đã có.
- Thêm ví dụ trên hình, đặt sau trang đếm từ: d₁, d₂ có I = 5 từ; trên các mũi tên xanh ghi "H = ? (mạch 2)".
- Hiện dần theo ba lượt: (1) đĩa → Map và I; (2) dải mạng và H; (3) đầu ra bị gạch, "không tính".

**lec02-s01-08.**
- Thêm dòng *"Mục tiêu: đúng mọi c(w), gửi ít nhất."*
- Thêm dòng ứng dụng, chuyển từ s01-11 về: *"Google Zeitgeist: đếm số lần mỗi truy vấn trong nhật ký tìm kiếm để xếp hạng xu hướng; mỗi truy vấn là một c(w)."*
- Hiện dần theo ba lượt: (1) hai máy cùng văn bản; (2) c₁(chó), c₂(chó); (3) mũi tên "qua mạng" và c(chó) = 2.

**lec02-s01-09.**
- Ghi *"v₁ = 1, v₂ = 2"* và *"v₃ = 3, v₄ = 4"* trên đầu cột, giống hình s04-02.
- Tô các nét gom theo máy, cùng màu xanh "qua mạng": hai nét 1·1, 1·2 xuất phát từ máy 3, hai nét 0·3, 2·4 từ máy 4. Như vậy câu "hàng 4 nằm ở hai máy" hiện ra trên hình.
- Đổi nhãn "16 bản ghi" thành *"n = 16 bản ghi (giữ cả số 0; n ≤ N²)"*.
- Thêm dòng mục tiêu và dòng ứng dụng: *"PageRank (Bài 03): mỗi vòng lặp là một lần y = Av, N ≈ 10¹² trang."*
- Hiện dần: hàng 4 viền đậm → bốn tích → y₄ = 11.

**lec02-s01-10.**
- Gắn nơi tính cho hai ô trong hình, ví dụ ghi "máy 3" cạnh ô 19 và "máy 4" cạnh ô 43, kèm chú thích *"mỗi ô tính ở một máy: 7 qua mạng N = 2 lần"*. Không có chú thích này thì "tới 2 ô" chưa có nghĩa là gửi hai lần.
- Bỏ phép nhân TeX 2×2 ở đầu trang. Thay bằng chính hình máy ở trạng thái chưa có mũi tên, dùng cho câu hỏi. Lượt bấm 1 hiện mũi tên và các phương trình có ô vuông. Trang sẽ bớt dày và tiêu đề không còn sát mép trên.
- Thêm dòng ứng dụng bằng lời thường: *"Spark MLlib (BlockMatrix): nhân hai ma trận lớn phân tán trên cụm máy."*

**lec02-s01-11: thành trang tính chất.**
- Bỏ cột "Hệ thống", vì ứng dụng đã chuyển về từng trang. Đổi tiêu đề thành "So sánh ba bài toán".
- **Sửa cột "Số hạng góp vào"** thành **"Mỗi số đầu vào góp vào mấy tổng"**:
  - đếm từ: *mỗi lần xuất hiện: 1*;
  - ma trận–véc-tơ: *aᵢⱼ: 1; vⱼ: N (vì thế máy nào cũng cần v)*;
  - hai ma trận: *aᵢⱼ, bⱼₖ: N*.

  Cột sửa như vậy sẽ khớp với s01-09 và s01-10, và báo trước hai hướng của cả bài: góp vào 1 tổng thì chỉ cần gom (mạch 2–5); góp vào N tổng thì phải nhân bản (mạch 6–7).
- Thêm cột **"Chỉ số của tổng"**: w, i, (i, k). Cột này cho chữ "khóa" ở s01-01 một chỗ dựa, và vẫn để câu hỏi "khóa nào?" ở s04-01 cho sinh viên tự trả lời.
- Thống nhất cột "Giới hạn" với s01-05: đếm từ ghi *"đọc một máy 132 ngày"* thay cho "vượt đĩa một máy".

**Trang mới: bài tập cuối mạch** (dùng chỗ được giải phóng khi gộp s01-02 với s01-03).

*Câu hỏi:* viết đầu ra thành tổng, nêu chỉ số của tổng, và cho biết mỗi số đầu vào góp vào mấy tổng.
- (a) Doanh thu theo cửa hàng, từ các hóa đơn (cửa hàng, số tiền) nằm trên nhiều máy.
- (b) Tổng từng cột của ma trận ở s01-09.
- (c, nâng cao) Ô (j, k) của AᵀA.

*Lời giải (hiện sau một lượt bấm):*
- (a) Chỉ số là cửa hàng; mỗi hóa đơn góp vào 1 tổng.
- (b) z = (4, 4, 3, 4); chỉ số là j; mỗi aᵢⱼ góp vào 1 tổng. Cột 4 nằm ở máy 2 và máy 4.
- (c) aᵢⱼ góp vào hàng j và cột j của AᵀA, tức 2N − 1 ô.

### Cấu trúc đề xuất (giữ 11 trang)

| Thứ tự | Trang | Thay đổi |
|---|---|---|
| 1 | s01-01 | sửa phụ đề |
| 2 | s01-02 + s01-03 | **gộp** |
| 3 | s01-04 | giữ |
| 4 | s01-05 | thêm hàng "qua mạng ≈ 37 ngày", thêm cầu nối |
| 5 | s01-06 | đổi "nút" thành "máy", thêm dòng đọc tại chỗ, đọc một bản |
| 6 | s01-08 | thêm mục tiêu, ứng dụng, hiện dần |
| 7 | s01-07 | **dời ra sau đếm từ**; thêm dòng Map/Reduce, lý do, ví dụ I = 5 |
| 8 | s01-09 | thêm giá trị v, nét xanh theo máy, mục tiêu, ứng dụng |
| 9 | s01-10 | gắn nơi tính ô, bỏ phép nhân TeX, thêm ứng dụng |
| 10 | s01-11 | bảng tính chất: sửa cột "góp vào", thêm cột chỉ số |
| 11 | **mới** | bài tập cuối mạch |

---

## Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang: còn thiếu lý do mạng là nút thắt, nghĩa của "khóa", giá trị v, nơi tính các ô, và bảng s01-11 mâu thuẫn với s01-10. Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,0 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
