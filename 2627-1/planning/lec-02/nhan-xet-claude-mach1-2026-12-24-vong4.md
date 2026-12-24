# Nhận xét của Claude CLI (thay Codex): mạch 1 "Mô hình tính toán MapReduce", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 11 trang (lec02-s01-01, lec02-s01-02, lec02-s01-03, lec02-s01-04, lec02-s01-05, lec02-s01-06, lec02-s01-07, lec02-s01-08, lec02-s01-09, lec02-s01-10, lec02-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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

**Tóm tắt.** Bản sửa này xử lý được lỗi nặng nhất mà ba vòng trước đều nêu: dòng mạng ở lec02-s01-05 không còn khiến sinh viên hiểu ngược. Các chỗ đã sửa:

- **lec02-s01-05:** dòng mạng mới ghi "chia ≥ 8 máy: gửi hết ≥ 7 giờ". Đặt cạnh "3,2 giờ" đọc đĩa, sinh viên thấy ngay gửi qua mạng chậm hơn đọc.
- **lec02-s01-06:** hộp tác vụ đã nằm trong máy 3. Hai nhãn đã gộp thành một ("đọc tại chỗ, một bản"). Nét đứt "đếm trùng" chỉ đúng hai bản A tô xám.
- **lec02-s01-07:** hình đã có số liệu: d₁ 3 từ, d₂ 2 từ, I = 3 + 2 = 5 từ, m = r = 2.
- **lec02-s01-09:** có nhãn "qua mạng" và nhãn "n = 16 bản ghi, giữ cả số 0".
- **lec02-s01-11:** tiêu đề cột đổi thành "Mỗi số đầu vào góp vào". Dòng kết nay nêu hệ quả: góp vào 1 tổng thì gom, góp vào N tổng thì gửi nhiều bản. Bảng hiện dần theo hàng, 4 lượt bấm.

Các sửa về cấu trúc thì sang vòng thứ tư vẫn chưa làm:

- lec02-s01-07 vẫn đứng trước ba bài toán. Vì hình vừa thêm ví dụ d₁, d₂, trang này giờ **dùng dữ liệu mà đến lec02-s01-08 mới định nghĩa**. Đây là lỗi tham chiếu xuôi mới phát sinh.
- Ứng dụng vẫn dồn ở bảng cuối.
- Chưa có bài tập cuối mạch.
- lec02-s01-06, 07, 08, 09 vẫn hiện tất cả cùng lúc.
- Dấu "≤ N" ở lec02-s01-11 vẫn chưa có lý do.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Kho web có 400 TB. Một máy đọc hết mất 132 ngày, còn 1 000 máy, mỗi máy đọc 400 GB của mình, thì mất 3,2 giờ. Vì vậy dữ liệu phải nằm trên nhiều máy. Nhưng mạng 1 Gb/s phải chia cho từ 8 máy trở lên, nên mỗi máy muốn gửi hết phần của mình thì mất ít nhất 7 giờ, lâu hơn cả thời gian đọc. Trong khi đó các kết quả cần tính, như số lần một từ xuất hiện, một thành phần của Av hay một ô của AB, đều là tổng có số hạng nằm ở nhiều máy. Vậy phải tính đúng mà gửi ít nhất.

Phần này đi theo thứ tự:
1. Số liệu thời gian (s01-05).
2. Cụm máy và tệp phân tán (s01-06).
3. Thước đo C = I + H (s01-07).
4. Ba bài toán (s01-08 đến s01-10).
5. Bảng so sánh: mỗi số đầu vào góp vào 1 tổng hay N tổng (s01-11).

Chỗ tôi chưa kể lại được:
- **Vì sao "chia ≥ 8 máy"**: tám máy là những máy nào, vì sao chúng dùng chung một đường. *Không rút ra được từ trang chiếu* (lec02-s01-05). Khái niệm tủ chỉ xuất hiện ở trang sau, và cũng không nói máy cùng tủ dùng chung đường mạng.
- **"Chia" ở đây là gì.** Ở cột "1 000 máy", "chia" nghĩa là chia dữ liệu. Tôi phải đoán ở dòng mạng nó nghĩa là "dùng chung đường truyền".
- **Phép tính ra 7 giờ.** Tôi tự đổi 1 Gb/s ≈ 125 MB/s, chia 8 được ≈ 15,6 MB/s, rồi 400 GB ÷ 15,6 MB/s ≈ 7,1 giờ. Trang không ghi bước đổi bit sang byte. Kết luận thì đọc thẳng được, nhưng phép tính thì không.

### 2. Các phương pháp xuất hiện

**(a) Chia kho cho nhiều máy cùng đọc (lec02-s01-05)**
- *Ý tưởng:* mỗi máy đọc phần trên đĩa của mình, các máy chạy cùng lúc.
- *Từng bước:* 400 TB chia cho 1 000 máy, mỗi máy 400 GB. Đọc ở 35 MB/s thì mất 3,2 giờ thay vì 132 ngày.
- *Vì sao giải được vấn đề:* giải chuyện đọc chậm. Nhưng nó sinh ra chuyện mới: số hạng nằm rải rác, gửi chúng đi thì chậm, mất ≥ 7 giờ.

**(b) Tệp phân tán, bản sao, đọc tại chỗ (lec02-s01-06)**
- *Ý tưởng:* tệp chia thành khối, mỗi khối có ba bản sao đặt ở hai tủ. Tác vụ chạy ngay trên máy giữ khối và chỉ đọc một bản.
- *Từng bước:*
  - Máy 1 hỏng, hoặc mất cả tủ 1, thì A và B vẫn còn bản ở tủ 2.
  - Khi đọc, tác vụ đặt trong máy 3, lấy bản A ngay cạnh nó.
  - Nếu đọc thêm các bản A ở máy 1 và máy 4 thì số liệu bị đếm trùng.
- *Vì sao giải được vấn đề:* dữ liệu không mất, việc đọc không đi qua mạng, và mỗi số hạng chỉ đọc một lần.
- *Khác (a) ở đâu:* (a) nói chia ra để đọc nhanh; (b) nói chia ra mà vẫn an toàn và không đếm trùng.
- Lần này tôi kể lại được trọn vẹn từ hình. Đây là tiến bộ rõ so với vòng trước.

**(c) Hai đợt Map/Reduce và chi phí truyền thông (lec02-s01-07)**
- *Ý tưởng:* đo chi phí bằng tổng dữ liệu đi vào mọi tác vụ.
- *Từng bước:*
  - Đợt 1: m = 2 tác vụ Map đọc d₁ (3 từ) và d₂ (2 từ) từ đĩa vào bộ nhớ rồi tách số hạng. Phần đọc là I = 5 từ, ít nhất bằng cả kho.
  - Số hạng đi qua dải "mạng" tới r = 2 tác vụ Reduce để cộng. Phần gửi là H, "tùy thiết kế".
  - Đầu ra của Reduce không tính, vì đã đếm ở tác vụ sau.
- *Vì sao giải được vấn đề:* có một con số chung để so sánh các thiết kế. Phần có thể giảm được là H.
- *Chỗ chưa rõ:*
  - d₁, d₂ là gì, "số hạng" là số hạng của tổng nào: *không rút ra được từ trang chiếu* (lec02-s01-07). Đến s01-08 mới biết d₁ = "mèo chó mèo", d₂ = "chó chim".
  - Trang trước vừa dạy Map "đọc tại chỗ", không qua mạng, vậy sao I lại nằm trong "chi phí truyền thông"? *Không rút ra được từ trang chiếu* (lec02-s01-07). Dòng "quét F khối: F lần truyền" ở s01-02 có thể giải thích điều này, nhưng không được nhắc tới.
  - H bằng bao nhiêu trong ví dụ, đo bằng gì, và đổi cái gì thì H đổi: *không rút ra được từ trang chiếu* (lec02-s01-07).
  - Vì sao mỗi Map gửi tới cả hai Reduce (các mũi tên chéo nhau): không rút ra được. Có thể để mạch 2 trả lời, nhưng trang nên báo trước.

**(d) Gom số hạng qua mạng trong ba bài toán (lec02-s01-08 … lec02-s01-10)**
- *Ý tưởng:* số hạng của mỗi tổng nằm ở nhiều máy, nên phải gửi về một nơi để cộng.
- *Từng bước:*
  - **Đếm từ (s01-08):** máy 1 có một "chó", máy 2 có một "chó". Hai số đi qua mạng, cộng thành c(chó) = 2. Không máy nào tự có đủ.
  - **Ma trận–véc-tơ (s01-09):** hàng 4 bị cắt đôi. Nửa ở máy 3 cần v₁, v₂; nửa ở máy 4 cần v₃, v₄. Bốn tích 1·1, 1·2, 0·3, 2·4 qua mạng về y₄ = 11.
  - **Hai ma trận (s01-10):** số 7 của B nằm ở máy 2 phải gửi 2 lần, tới máy 3 để tính ô 19 và tới máy 4 để tính ô 43. Hai ô 22 và 50 không cần số 7.
- *Khác nhau ở đâu (bảng s01-11):*
  - Mỗi lần xuất hiện của một từ góp vào 1 tổng.
  - aᵢⱼ góp vào 1 tổng, vⱼ góp vào "≤ N" tổng.
  - Ở bài 3, mỗi số góp vào N tổng.
  - Dòng kết: góp vào 1 tổng thì chỉ cần gom, góp vào N tổng thì phải gửi nhiều bản.
- *Chỗ chưa rõ:*
  - Vì sao "≤ N" mà không phải N: *không rút ra được từ trang chiếu* (lec02-s01-11). Ở s01-09, cả 16 bản ghi, kể cả số 0, đều được giữ, nên vⱼ dùng cho đủ 4 hàng.
  - Bài 2 thuộc loại "gom" hay loại "gửi nhiều bản"? Theo bảng thì A thuộc loại này, v thuộc loại kia, nhưng dòng kết không nói. Thêm nữa, "N tổng" không phải số bản cần gửi: hình s01-09 cho thấy v₁ chỉ cần ở 2 máy. Mối nối giữa "góp vào ≤ N tổng" và "gửi mấy bản": *không rút ra được từ trang chiếu* (lec02-s01-11).
  - Zeitgeist là gì, MLlib làm gì, "ma trận khối" là gì: *không rút ra được từ trang chiếu* (lec02-s01-11).
  - "A vượt bộ nhớ": giới hạn bộ nhớ chưa xuất hiện ở trang nào trước đó. s01-05 chỉ nói về thời gian đọc (lec02-s01-11).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời |
|---|---|
| 132 ngày, 3,2 giờ (s01-05) | Thời gian bằng dung lượng chia cho tốc độ đọc đĩa. 400 TB cho một máy; 400 GB cho mỗi máy trong 1 000 máy. Kể được. |
| mạng 1 Gb/s, "chia ≥ 8 máy: gửi hết ≥ 7 giờ" (s01-05) | Băng thông chung chia cho từ 8 máy trở lên. Mỗi máy gửi 400 GB của mình mất từ 7 giờ trở lên, gấp đôi thời gian đọc. Kết luận "mạng là nút thắt" kể được. Bước đổi bit sang byte và lý do có 8 máy dùng chung: **không rút ra được**. |
| C = I + H (s01-07) | I (màu cam): lượng đọc từ đĩa vào Map. Ví dụ I = 3 + 2 = 5 từ, ít nhất bằng cả kho. H (màu xanh): lượng gửi qua mạng tới Reduce, tùy thiết kế. Màu trong công thức khớp màu trong hình. Giá trị và đơn vị của H, và lý do I tính vào "truyền thông": **không rút ra được**. |
| c(w) = Σᵢ cᵢ(w) (s01-08) | Số lần w trong cả kho bằng tổng số lần trong từng văn bản: c(chó) = 1 + 1 = 2. Kể được. |
| yᵢ = Σⱼ aᵢⱼvⱼ (s01-09) | Hàng i nhân lần lượt với v rồi cộng: y₄ = 1 + 2 + 0 + 8 = 11. Kể được. |
| (AB)ᵢₖ = Σⱼ aᵢⱼbⱼₖ; (AB)ᵢ₁ = aᵢ₁·5 + aᵢ₂·7 (s01-10) | Ô (i, k) bằng hàng i của A nhân với cột k của B. Số 7 có mặt ở mọi ô cột 1, tức N = 2 ô, nên phải gửi 2 lần. Kể được. |
| Bảng "Chỉ số tổng", "Mỗi số đầu vào góp vào" (s01-11) | Chỉ số tổng là w, i, (i, k). Mỗi số góp vào 1, 1 hoặc "≤ N", N tổng. Dấu "≤", và việc bài 2 thuộc loại nào: **không rút ra được**. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Sửa dòng mạng, so với đĩa | s01-05 | **Đã làm, theo cách khác, khá tốt** | "≥ 7 giờ" so với "3,2 giờ" đã đúng chiều. Còn thiếu "1 Gb/s ≈ 125 MB/s". Chữ "chia ≥ 8 máy" mơ hồ và không có lý do. |
| Câu cầu nối "đếm 'chó' cần số đếm từ mọi máy" | s01-05 | Chưa | Câu hỏi vẫn nói "tổng" chung chung. |
| Đặt hộp tác vụ trong máy 3 | s01-06 | **Đã làm, tốt** | Mũi tên ngắn, không ra khỏi máy. |
| Gộp nhãn "đọc tại chỗ, một bản" | s01-06 | **Đã làm, tốt** | |
| Nét đứt tới các bản xám | s01-06 | **Đã làm, tốt** | Có nét tới cả máy 1 và máy 4. |
| Dòng chữ thứ tư "tác vụ chạy ở máy giữ khối…" | s01-06 | Chưa | Hình đã đủ rõ, nên đây giờ là việc phụ. |
| Hiện dần 2 lượt | s01-06 | Chưa | |
| Dời s01-07 ra sau s01-11 | s01-07 | **Chưa** | Vòng thứ tư vẫn chưa làm. Nay còn gây tham chiếu xuôi d₁, d₂. |
| Hình theo ví dụ đếm từ, I = 5, m = r = 2 | s01-07 | **Đã làm phần lớn** | Có I = 3 + 2 = 5 từ. Hộp Map chưa ghi "mèo chó mèo", "chó chim". |
| "H = ? (mạch 2)" | s01-07 | Chưa | |
| Đơn vị | s01-07 | Một phần | I có đơn vị "từ"; H chưa có. |
| "Đĩa vào bộ nhớ = truyền khối (s01-02)" | s01-07 | Chưa | Vì vậy s01-02 vẫn chưa được dùng ở mạch này. |
| Hiện dần 3 lượt | s01-07 | Chưa | |
| Gộp s01-02 vào s01-03 và trang bài tập cuối mạch | s01-02, 03 | Chưa | |
| Phương án không tốn trang: hàng bài tập trong bảng s01-11 | s01-11 | Chưa | |
| Sửa tiêu đề cột "góp vào" | s01-11 | **Đã làm, tốt** | "Mỗi số đầu vào góp vào" đã hết mơ hồ. |
| Viết các ô cùng một mẫu, bỏ "≤" | s01-11 | Chưa | Ba ô vẫn ba kiểu viết: "1 tổng"; "aᵢⱼ: 1; vⱼ: ≤ N"; "N tổng". |
| Dòng kết nêu hệ quả | s01-11 | **Đã làm, gọn** | Chưa chỉ tới mạch 2–5 và mạch 6–7. Chưa xếp bài 2 vào loại nào. |
| Hiện dần theo hàng | s01-11 | **Đã làm, tốt** | 4 lượt. |
| Bỏ cột Ứng dụng, chuyển về từng trang | s01-08…11 | Chưa | |
| Lượt bấm cho s01-08 | s01-08 | Chưa | |
| Nhãn "qua mạng" | s01-09 | **Đã làm** | Nhãn đứng cạnh hộp y₄, chưa nằm trên các nét. |
| Tách nét theo máy | s01-09 | Một phần | Các tích đã nằm dưới đúng máy, nhưng cả bốn nét chụm về một điểm. |
| "n = 16 bản ghi, giữ cả số 0" | s01-09 | **Đã làm** | |
| Hiện dần 3 lượt | s01-09 | Chưa | |
| Thay phép nhân TeX bằng hình chưa có mũi tên (tùy chọn) | s01-10 | Chưa | Trang vẫn dày. |

Tính chung có 11 đề xuất đã làm, 4 làm một phần và khoảng 12 chưa làm. Phần đã làm vẫn là nhãn và nội dung tại chỗ, lần này cộng thêm lượt bấm ở s01-11. Dời trang, gộp trang, bài tập cuối mạch và chuyển ứng dụng thì chưa động tới.

---

## Kiểm trình tự NT-DSFA-14

Mạch 1 là mạch đặt bài toán, không có thuật toán riêng: mã giả, cài đặt, đánh giá và cải tiến nằm ở mạch 2–7. Vì vậy chỉ xét các bước bài toán → ví dụ → ứng dụng → tính chất → ý tưởng chung → bài tập cuối mạch, và việc hiện dần theo lượt bấm.

| Bước | Bài 1 (s01-08) | Bài 2 (s01-09) | Bài 3 (s01-10) | Lệch |
|---|---|---|---|---|
| Bài toán | đầu vào, đầu ra, công thức tổng | có | có (thiếu "A, B cấp N") | Không lệch. |
| Ví dụ | chó: 1 + 1 | y₄ = 11 | 2 × 2, số 7 | Không lệch. |
| Ứng dụng | ở s01-11 | ở s01-11 | ở s01-11 | **Lệch:** ứng dụng đứng sau các câu tính chất ở s01-08…10, và chưa nói vai trò trong hệ thống thật (Zeitgeist? MLlib?). Quy tắc "nêu một lần cho mỗi bài toán" thì đạt. |
| Tính chất | "Không máy nào có đủ hai lần chó" | "Hàng 4 ở hai máy" | (AB)ᵢ₁ chứa 7 ở mọi i, có lập luận tổng quát | Bảng s01-11 đúng. **"vⱼ: ≤ N" không có chỗ dựa.** |
| Ý tưởng chung, thước đo | s01-07 đứng **trước** cả ba bài | | | **Lệch:** mô hình hai đợt và thước đo C = I + H đứng trước bài toán và ví dụ. Nay còn dùng d₁, d₂ trước khi chúng được định nghĩa ở s01-08. |
| Hiện dần | không | không | 1 lượt | **Lệch:** s01-05, 06, 07, 08, 09 hiện tất cả cùng lúc. s01-11 đã có 4 lượt. |
| Bài tập cuối mạch | — | — | — | **Lệch:** không có. Mạch 2–7 đều có bài tập; mạch 1 vẫn là ngoại lệ duy nhất. |

Hai chỗ không tính là lệch:
- Trang s01-06 (cụm máy) đứng trước bài toán: đó là bối cảnh "dữ liệu ở nhiều máy", không phải cài đặt.
- Câu hỏi trắc nghiệm ở s01-10 là câu kiểm tra trong trang, không thay được bài tập cuối mạch.

**Ngân sách trang.** Các mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = 72 trang, đúng bằng trần NT-DSFA-16. Mọi đề xuất dưới đây giữ mạch 1 ở 11 trang.

---

## Góp ý theo trang (xếp theo mức ưu tiên)

### 1. lec02-s01-07: dời ra sau s01-11 (không tốn trang)

Giờ lý do dời là rõ nhất. Hình đã dùng d₁ (3 từ), d₂ (2 từ) và "tách số hạng". Sinh viên chỉ hiểu các chữ này sau khi xem s01-08. Đặt sau s01-11, trang này trả lời đúng câu hỏi của s01-05: mỗi đầu ra là một tổng có số hạng ở nhiều máy, vậy Map tách số hạng tại máy giữ dữ liệu, Reduce cộng, và chi phí đo bằng C = I + H. Sau đó dẫn thẳng sang mạch 2.

Khi dời, sửa thêm:
- **Hộp Map ghi đúng văn bản:** "mèo chó mèo" và "chó chim" (nối với s01-08), giữ nhãn "3 từ", "2 từ".
- **Nhãn H:** dưới "tùy thiết kế" thêm *"H = ? → mạch 2"*. Sinh viên biết con số này sẽ được tính, và thấy H đổi theo thiết kế (mạch 3 giảm từ 5 xuống 4).
- **Lý do I nằm trong "truyền thông":** dưới nhãn "đĩa vào bộ nhớ" thêm *"= F lần truyền (s01-02)"*. Câu này gỡ mâu thuẫn bề ngoài với "đọc tại chỗ" ở s01-06, và cho dòng nhắc lại ở s01-02 một chỗ dùng ngay trong mạch.
- **Đổi tiêu đề** thành *"Mô hình MapReduce và chi phí truyền thông"*. Mạch mang tên "Mô hình tính toán MapReduce", nên trang trình bày mô hình nên có chữ "mô hình" trong tiêu đề.
- **Hiện dần 3 lượt:** (1) hai đĩa → Map, I = 3 + 2 = 5 từ; (2) dải mạng và mũi tên xanh, H = ?; (3) đầu ra bị gạch, "đếm ở tác vụ sau", rồi công thức C = I + H.

### 2. Bài tập cuối mạch (một trang mới, lấy chỗ bằng cách gộp s01-02 vào s01-03)

**Gộp:** đưa s01-02 thành hai dòng cuối của "Mục tiêu học tập":
- *"Nhắc lại: quét F khối tốn F lần truyền; hàm băm đưa cùng khóa vào cùng thùng."*
- *"Ký hiệu: m tác vụ Map, r tác vụ Reduce, mỗi tác vụ một máy."*

Trang s01-03 hiện chỉ có 6 dòng, đủ chỗ. Nên thêm một mục tiêu cho mạch 1: *"Viết đầu ra thành tổng; chỉ ra chỉ số tổng và số tổng mỗi đầu vào góp vào."*

**Trang bài tập**, dùng lại ma trận và hình ở s01-09 để sinh viên không phải đọc dữ liệu mới.

*Câu hỏi:*
- (a) Tổng từng cột zⱼ của A: viết zⱼ thành tổng, nêu chỉ số tổng, và cho biết mỗi aᵢⱼ góp vào mấy tổng. Cột 4 nằm ở những máy nào?
- (b) v₃ = 3 phải có mặt ở những máy nào? Ít nhất mấy bản?

*Lời giải (hiện sau một lượt bấm):*
- (a) zⱼ = Σᵢ aᵢⱼ, chỉ số j, mỗi aᵢⱼ góp vào 1 tổng; z = (4, 4, 3, 4). Cột 4 nằm ở máy 2 và máy 4, nên số hạng phải đi qua mạng.
- (b) v₃ phải có ở máy 2 và máy 4, ít nhất 2 bản. Như vậy "góp vào N tổng" không có nghĩa là gửi N bản, mà là gửi tới mọi máy giữ cột 3. Câu này nối sẵn với mạch 5 (I = 16 + 4·2).

**Phương án không tốn trang:** thêm hàng thứ tư "Bài tập: tổng từng cột của A (s01-09)" vào bảng s01-11, các ô để trống và hiện sau một lượt bấm. Phương án này dễ làm nếu bỏ cột Ứng dụng (mục 4).

### 3. lec02-s01-11: dấu "≤", mẫu ô thống nhất, dòng kết, biểu tượng

- **Viết các ô theo cùng một mẫu:**
  - đếm từ: *mỗi lần xuất hiện: 1*;
  - ma trận–véc-tơ: *aᵢⱼ: 1 · vⱼ: N (mọi hàng)*;
  - hai ma trận: *aᵢⱼ, bⱼₖ: N*.

  Bỏ dấu "≤", vì s01-09 giữ cả số 0. Nếu muốn giữ thì ghi *"≤ N: bỏ số 0 thì ít hơn"*.
- **Thêm biểu tượng nhỏ** trong cột "Mỗi số đầu vào góp vào":
  - với 1 tổng: một chấm, một mũi tên tới một ô vuông;
  - với N tổng: một chấm, mũi tên tỏa ra nhiều ô vuông, ghi "N".

  Dùng màu xanh "qua mạng" như ở s01-08…10. Sinh viên nhìn biểu tượng là nhớ lại hình số 7 gửi 2 lần.
- **Dòng kết nói rõ bài 2:** *"Góp vào 1 tổng: chỉ cần gom (đếm từ, A; mạch 2–4). Góp vào N tổng: gửi nhiều bản (v: mạch 5; A, B: mạch 6–7)."*
- **Cột "Giới hạn"** của bài 2 và bài 3 nói "vượt bộ nhớ", một ý chưa có ở trang nào trước. Có hai cách:
  - thêm vào s01-09 một nhãn ngắn, ví dụ *"PageRank: N ≈ 10¹², A không vừa một máy"* (đặt ở đây nếu chuyển ứng dụng về trang, xem mục 4);
  - hoặc đổi ô thành *"A ở nhiều máy"* cho khớp với hình s01-09.

### 4. Ứng dụng về từng trang bài toán (không tốn trang)

Mỗi trang thêm một dòng nói vai trò trong hệ thống thật, đặt **giữa ví dụ và câu tính chất**:
- **lec02-s01-08:** *"Google Trends (trước là Zeitgeist): đếm số lần mỗi truy vấn trong nhật ký tìm kiếm; mỗi truy vấn là một c(w)."*
- **lec02-s01-09:** *"PageRank (Bài 03): mỗi vòng lặp là một lần y = Av, N ≈ 10¹² trang."*
- **lec02-s01-10:** *"Spark MLlib (BlockMatrix): nhân hai ma trận lớn đã chia khối trên cụm máy; cách chia khối học ở mạch 7."*

Sau đó bỏ cột "Ứng dụng" và đổi tiêu đề s01-11 thành "So sánh ba bài toán". Bảng sẽ rộng ra, nên "ma trận–véc-tơ" và "132 ngày" không còn bị ngắt dòng như trong ảnh hiện tại.

### 5. lec02-s01-05: hoàn thiện dòng mạng

- Viết lại ô thành: *"≥ 8 máy chung một đường 1 Gb/s ≈ 125 MB/s: gửi hết 400 GB ≥ 7 giờ"*. Tránh chữ "chia", vì ngay cột này "chia" đang mang nghĩa chia dữ liệu.
- Ở s01-06 thêm nhãn nhỏ trên viền tủ: *"máy cùng tủ chung đường mạng ra ngoài"*. Nhãn này trả lời "vì sao 8 máy dùng chung".
- Câu hỏi thêm một ví dụ: *"… tổng có số hạng ở nhiều máy (vd. số lần 'chó' trong cả kho) …"*, để nối sang s01-08.
- Hiện dần 3 lượt: (1) hàng đọc đĩa; (2) hàng mạng, tô xanh "≥ 7 giờ" cạnh "3,2 giờ"; (3) câu hỏi.

### 6. Lượt bấm cho s01-06, s01-08, s01-09

- **s01-06**, hai lượt: (1) ô "khi hỏng"; (2) ô "khi đọc".
- **s01-08**, ba lượt: (1) hai máy và hai văn bản; (2) c₁(chó), c₂(chó); (3) mũi tên "qua mạng", c(chó) = 2, câu "Không máy nào…".
- **s01-09**, ba lượt: (1) hàng 4 viền đậm và nhãn "máy 3 | máy 4"; (2) bốn tích, hai nét xuất phát từ vùng máy 3 và hai nét từ vùng máy 4; (3) y₄ = 11 và nhãn "qua mạng" đặt trên nét, không đặt cạnh hộp.

### 7. Lỗi nhỏ

- **lec02-s01-09:** công thức đầu vào bị ngắt giữa chừng, "v ∈" ở cuối dòng và "ℝᴺ." xuống dòng sau. Nên viết "v ∈ ℝᴺ" thành một khối không ngắt, hoặc xuống dòng trước "v".
- **lec02-s01-10:** đầu vào chưa nói "A, B cấp N", trong khi công thức dùng N.
- **lec02-s01-04:** mục 1 tên "Ba bài toán trên nhiều máy", còn trang tựa và yêu cầu gọi phần này là "Mô hình tính toán MapReduce". Nên thống nhất một tên, ví dụ "Mô hình MapReduce: ba bài toán trên nhiều máy".
- **lec02-s01-06:** hộp "tác vụ" chạm sát nhãn "máy 3". Có thể đặt hộp ngay dưới nhãn, cạnh bản A.

### Cấu trúc đề xuất (giữ 11 trang)

| Thứ tự | Trang | Thay đổi |
|---|---|---|
| 1 | s01-01 | giữ |
| 2 | s01-03 + s01-02 | **gộp**; thêm mục tiêu của mạch 1 |
| 3 | s01-04 | thống nhất tên mục 1 |
| 4 | s01-05 | "≥ 8 máy chung đường, 125 MB/s"; ví dụ "chó"; 3 lượt bấm |
| 5 | s01-06 | nhãn "chung đường mạng"; 2 lượt bấm |
| 6 | s01-08 | thêm ứng dụng; 3 lượt bấm |
| 7 | s01-09 | thêm ứng dụng; nhãn "qua mạng" trên nét; sửa ngắt dòng; 3 lượt bấm |
| 8 | s01-10 | thêm ứng dụng; "A, B cấp N" |
| 9 | s01-11 | bỏ cột ứng dụng; bỏ "≤"; biểu tượng 1 tổng / N tổng; dòng kết chỉ mạch |
| 10 | s01-07 | **dời** về đây; hộp Map ghi văn bản; "H = ? → mạch 2"; "= F lần truyền"; 3 lượt bấm |
| 11 | **mới** | bài tập cuối mạch: tổng từng cột của A, các bản sao của v₃ |

---

## Chấm điểm

Mục Kể lại như sinh viên tiến bộ rõ ở hai chỗ:
- ý đồ "mạng là nút thắt" đã kể được (≥ 7 giờ so với 3,2 giờ);
- hình đọc tại chỗ ở s01-06 kể lại được trọn vẹn.

Nhưng vẫn còn chỗ không rút ra được từ trang chiếu:
- lý do có ≥ 8 máy dùng chung và bước đổi bit sang byte (s01-05);
- d₁, d₂ dùng trước khi được định nghĩa, H không có giá trị và đơn vị, và lý do I tính vào "truyền thông" (s01-07);
- dấu "≤ N", và việc bài 2 thuộc loại "gom" hay "gửi nhiều bản" (s01-11);
- vai trò của các ứng dụng (s01-11).

Vì vậy "Ý đồ của mạch", "Hiểu trực quan thuật toán" và "Liên kết ví dụ–toán" vẫn dưới 9. "Mạch dẫn dắt" giữ nguyên mức cũ: dòng kết mới ở s01-11 là điểm cộng, nhưng s01-07 vẫn đứng trước ba bài toán và nay còn tham chiếu xuôi.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
