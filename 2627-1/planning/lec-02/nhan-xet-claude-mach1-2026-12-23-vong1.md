# Nhận xét của Claude CLI (thay Codex): mạch 1 "Mô hình tính toán MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 11 trang (lec02-s01-01, lec02-s01-02, lec02-s01-03, lec02-s01-04, lec02-s01-05, lec02-s01-06, lec02-s01-07, lec02-s01-08, lec02-s01-09, lec02-s01-10, lec02-s01-11).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mô hình tính toán MapReduce" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/1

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
# Báo cáo góp ý: Mạch 1, "Ba bài toán trên nhiều máy" (lec02-s01-01 … lec02-s01-11)

Mạch 1 không có thuật toán. Nó đặt vấn đề, mô tả cụm máy, đưa ra mô hình chi phí C = I + H và nêu ba bài toán: đếm từ, nhân ma trận–véc-tơ, nhân hai ma trận. Vì vậy tôi kiểm trình tự NT-DSFA-14 ở các bước bài toán → ví dụ → ứng dụng → tính chất → bài tập cuối mạch. Các bước từ ý tưởng đến cải tiến thuộc mạch 2–7.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu web khoảng 400 TB. Một máy đọc hết mất 132 ngày, còn 1 000 máy cùng đọc phần của mình thì mất 3,2 giờ. Vì vậy phải chia dữ liệu ra nhiều máy. Nhưng các kết quả cần tính (số lần một từ xuất hiện, một thành phần của Av, một ô của AB) đều là **một tổng mà các số hạng nằm rải trên nhiều máy**. Muốn cộng được thì phải chuyển số hạng qua mạng, và mục tiêu là chuyển ít nhất. Phần này đi từ con số thời gian, qua cụm máy và hệ thống tệp phân tán, rồi tới cách đo chi phí C = I + H, sau đó là ba bài toán mẫu và bảng so sánh: đầu ra nào cũng là một tổng có số hạng ở nhiều máy.

Có hai chỗ tôi không kể lại được:
- **Vì sao phải tiết kiệm mạng chứ không phải tiết kiệm phép tính hay đọc đĩa:** không rút ra được từ trang chiếu (lec02-s01-05, lec02-s01-07). Trang chỉ có số liệu về đọc đĩa, không có số nào về mạng.
- **"MapReduce" là gì, trong khi đó là tên bài:** không rút ra được từ trang chiếu (lec02-s01-02, lec02-s01-07). Map và Reduce chỉ xuất hiện như tên hộp, chưa trang nào nói chúng làm gì.

### 2. Các phương pháp xuất hiện

**(a) Chia dữ liệu cho nhiều máy cùng đọc (lec02-s01-05)**
- *Ý tưởng:* mỗi máy đọc phần dữ liệu trên đĩa của mình, cùng lúc với các máy khác.
- *Từng bước:* chia 400 TB cho 1 000 máy, mỗi máy giữ 400 GB, các máy đọc song song, thời gian giảm từ 132 ngày xuống 3,2 giờ.
- *Vì sao giải được vấn đề:* giải được phần "đọc quá lâu". Phần "tính đúng tổng" thì chưa: trang chỉ đặt câu hỏi.
- *Chỗ chưa rõ:* "35 MB/s" là tốc độ gì (đọc đĩa? mạng?) không rút ra được từ trang chiếu (lec02-s01-05). "400 TB" là dữ liệu gì cũng không rõ; mãi tới lec02-s01-07 mới có chữ "Kho web".

**(b) Cụm máy và hệ thống tệp phân tán (lec02-s01-06)**
- *Ý tưởng:* chia tệp thành khối, mỗi khối có ba bản sao nằm ở nhiều máy, nhiều tủ.
- *Từng bước:* máy xếp trong tủ. Khối A nằm ở máy 1, 3, 4; khối B nằm ở máy 1, 2, 3. Hỏng máy 1, hay mất cả tủ 1, thì A và B vẫn còn bản ở tủ 2. Khi đọc, tác vụ chạy ngay trên máy 3 và đọc bản A tại chỗ. Chỉ đọc một bản, vì đọc thêm bản ở máy 1 hay máy 4 sẽ đếm trùng.
- *Vì sao giải được vấn đề:* dữ liệu không mất khi hỏng máy, và việc đọc không cần qua mạng.
- *Chỗ chưa rõ:*
  - Quy tắc đặt bản sao (phải có bản ở tủ khác) thì tôi chỉ đoán từ hình, trang không nói (lec02-s01-06).
  - "Nút" và "máy" có phải một thứ không? Trang dùng cả hai từ.

**(c) Mô hình chi phí truyền thông (lec02-s01-07)**
- *Ý tưởng:* tính chi phí bằng tổng đầu vào của mọi tác vụ.
- *Từng bước:* đợt 1 có m = 3 tác vụ Map, mỗi tác vụ đọc đĩa của mình; phần này là I. Đợt 2 có r = 2 tác vụ Reduce, nhận dữ liệu gửi qua mạng từ mọi tác vụ Map; phần này là H. Đầu ra của Reduce không tính.
- *Vì sao giải được vấn đề:* có một con số để so sánh các thiết kế, và phần thay đổi theo thiết kế nằm ở H.
- *Chỗ chưa rõ:*
  - Mũi tên giữa Map và Reduce chở gì, và H đo bằng đơn vị gì (byte? số cặp?): không rút ra được từ trang chiếu (lec02-s01-07).
  - Vì sao đọc đĩa tại chỗ cũng tính là "truyền thông", trong khi lec02-s01-06 vừa khen đọc tại chỗ: không rút ra được từ trang chiếu (lec02-s01-07).
  - Map và Reduce làm gì: không rút ra được.
- *Khác (a), (b) ở đâu:* (a) và (b) nói về thời gian đọc và độ an toàn; (c) đổi thước đo sang lượng dữ liệu.

**(d) "Gom số hạng qua mạng" trong ba bài toán (lec02-s01-08 … lec02-s01-10)**
- *Ý tưởng:* số hạng của một tổng nằm ở nhiều máy, nên phải đưa về một nơi để cộng.
- *Từng bước:*
  - Đếm từ: máy 1 có một lần "chó", máy 2 có một lần "chó", hai số gửi qua mạng thành c(chó) = 2.
  - Nhân ma trận–véc-tơ: hàng 4 bị cắt đôi giữa máy 3 và máy 4. Máy 3 cần v₁, v₂, máy 4 cần v₃, v₄. Bốn tích gom về y₄ = 11.
  - Nhân hai ma trận: b₂₁ = 7 có mặt trong cả (AB)₁₁ và (AB)₂₁. Nếu mỗi ô tính ở một nơi thì 7 phải gửi tới N nơi.
- *Khác nhau ở đâu:* ở hai bài đầu, mỗi số góp vào một tổng; ở bài 3, mỗi số góp vào N tổng (lec02-s01-11).
- *Chỗ chưa rõ:*
  - Ở bài 3, dữ liệu nằm trên những máy nào: không có hình (lec02-s01-10).
  - Bảng lec02-s01-11 ghi "bản ghi góp vào 1" cho đếm từ. Nhưng d₁ = "mèo chó mèo" góp vào cả c(mèo) lẫn c(chó). Vậy "bản ghi" ở đây là văn bản hay một lần xuất hiện của từ? Không rút ra được từ trang chiếu.
  - "Zeitgeist" là gì, và "MLlib: khối con, chia cả j" nghĩa là gì: không rút ra được từ trang chiếu (lec02-s01-11).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời |
|---|---|
| Bảng 132 ngày / 3,2 giờ (s01-05) | Thời gian bằng lượng dữ liệu chia cho tốc độ đọc. Một máy đọc 400 TB, mỗi máy trong 1 000 máy đọc 400 GB. Phép chia này và ý nghĩa của 35 MB/s **không rút ra được từ trang chiếu** (s01-05); tôi phải tự đoán đó là tốc độ đọc đĩa. |
| C = I + H (s01-07) | I là lượng đọc vào các tác vụ Map, ít nhất bằng cả kho. H là lượng gửi tới Reduce, tùy thiết kế. Cộng lại được chi phí cần làm nhỏ. Đơn vị của H và ví dụ số cho H **không rút ra được** (s01-07). |
| I ≥ 4·10¹⁴ B (s01-07) | Kho web 400 TB phải đọc ít nhất một lần, nên I không thể nhỏ hơn cỡ kho. |
| c(w) = Σᵢ cᵢ(w) (s01-08) | Số lần từ w xuất hiện trong mọi văn bản bằng tổng số lần trong từng văn bản. Ví dụ: c(chó) = 1 + 1 = 2. |
| yᵢ = Σⱼ aᵢⱼvⱼ (s01-09) | Thành phần i của kết quả bằng hàng i nhân lần lượt với v rồi cộng lại. Ví dụ: y₄ = 1·1 + 1·2 + 0·3 + 2·4 = 11. |
| (AB)ᵢₖ = Σⱼ aᵢⱼbⱼₖ (s01-10) | Ô (i, k) bằng hàng i của A nhân với cột k của B. Số b₂₁ = 7 xuất hiện trong mọi ô của cột 1, tức N ô. |

**Tóm lại, những chỗ cần sửa trước:**
1. Vì sao mạng là nút thắt (s01-05, s01-07).
2. Map, Reduce là gì ở mức một dòng (s01-02, s01-07).
3. Đơn vị và ví dụ số của H (s01-07).
4. Vì sao đọc tại chỗ vẫn tính vào I (s01-07).
5. Nghĩa của "35 MB/s" và "400 TB" (s01-05).
6. Định nghĩa "bản ghi" trong cột "góp vào" (s01-11).
7. Vai trò của Zeitgeist và MLlib, và nghĩa của "chia cả j" (s01-11).

---

## Kiểm tra trình tự NT-DSFA-14

| Bước | Có? | Trang | Nhận xét / lệch |
|---|---|---|---|
| Bài toán | Có, nhưng thiếu mục tiêu | s01-08, 09, 10 | Mỗi trang chỉ nêu đầu vào và đầu ra, **thiếu mục tiêu "tính đúng, H nhỏ"**. Mục tiêu chỉ nằm trong câu hỏi chung ở s01-05. |
| Ví dụ | Có | cùng trang | Tốt: mỗi bài có số liệu cụ thể (chó; y₄ = 11; ma trận 2×2). |
| Ứng dụng | Có, sai chỗ | s01-11 | **Lệch:** cả ba ứng dụng dồn vào bảng cuối, sau tính chất của bài 3 (s01-10: "b₂₁ tới N nơi"). Thứ tự ví dụ → ứng dụng → tính chất bị đảo. Ứng dụng chỉ là nhãn, không nói thuật toán đóng vai trò gì trong hệ thống. Mỗi bài toán được nêu ứng dụng một lần: đạt. |
| Tính chất | Có | s01-08 ("không máy nào đủ…"), s01-09, s01-10, s01-11 | Bài 3 có lập luận tốt. Bài 1: con số "góp vào 1" không chính xác (xem trên). Chưa nêu tính chất chung: **chỉ số của tổng** (w, i, (i, k)). Đây chính là cái mạch 2–7 gọi là "khóa". |
| Bối cảnh mô hình (cụm máy, chi phí) | Có | s01-06, s01-07 | **Lệch nhẹ:** định nghĩa chi phí đứng trước mọi bài toán và dùng hộp Map, Reduce chưa ai giải thích. Nên đặt sau bài toán 1 để H có ví dụ cụ thể. |
| Ý tưởng → mã giả → … → cải tiến | Không áp dụng | — | Đúng với vai trò mạch mở đầu. |
| Bài tập cuối mạch | **Không có** | — | **Lệch:** mạch 2–7 đều kết thúc bằng bài tập, riêng mạch 1 thì không. |
| Hiện dần theo lượt bấm | Chỉ một lượt | s01-10 | Các hình s01-08, s01-09 hiện một lần. Nên hiện dần: máy → mũi tên → tổng. |

**Ngân sách trang:** phần giảng gồm mạch 1–8, có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng bằng trần**. Vì vậy mọi đề xuất dưới đây đều giữ nguyên 11 trang cho mạch 1.

---

## Góp ý theo trang

**lec02-s01-01.** Giữ nguyên.

**lec02-s01-02 và lec02-s01-03 (gộp).** Hai trang đều thưa: s01-02 có ba dòng, s01-03 có sáu dòng. Dòng "quét F khối: F lần truyền" không dùng trong mạch 1, chỉ dùng ở s08-05. Đề xuất gộp thành một trang "Mục tiêu học tập", cuối trang có một dòng tiên quyết: *"Nhắc lại: hàm băm đưa cùng khóa vào cùng thùng; quét F khối tốn F lần truyền. Ký hiệu: m tác vụ Map, r tác vụ Reduce."* Trang được giải phóng dùng cho bài tập cuối mạch.

**lec02-s01-04.** Giữ nguyên.

**lec02-s01-05 (Vấn đề trung tâm).**
- Đổi ô tiêu đề "400 TB, 35 MB/s" thành hai nhãn rõ nghĩa: *"Kho web 400 TB"* và *"tốc độ đọc đĩa 35 MB/s"*. Thêm một dòng nhỏ: *thời gian = dung lượng ÷ tốc độ*.
- **Hình đề xuất:** hai thanh ngang. Thanh "1 máy: 132 ngày" dài hết trang. Thanh "1 000 máy: 3,2 giờ" ngắn, kèm nhãn "÷ 1 000".
- Thêm một dòng về mạng để câu hỏi "ít dữ liệu qua mạng nhất" có cơ sở: băng thông giữa các tủ chia cho mỗi máy, lấy số liệu có nguồn (MMDS §2.1 hoặc Dean–Ghemawat), so với 35 MB/s. Đồng thời nêu hệ quả: *"nếu gửi mọi từ qua mạng thì ~400 TB phải qua đường liên tủ"*.
- Thêm cầu nối ngay trên câu hỏi: *"Nhưng c(chó) cần số đếm từ mọi máy."* Không có câu này, sinh viên không hiểu vì sao bỗng có "tổng có số hạng ở nhiều máy".

**lec02-s01-06 (Cụm máy).** Hình hai ô "khi hỏng / khi đọc" tốt. Đề xuất:
- Thêm một dòng quy tắc: *"ít nhất một bản sao ở tủ khác"*. Đó là lý do mất cả tủ 1 mà A, B vẫn còn.
- Dùng một từ thống nhất: "máy" hoặc "nút".
- Nối nhãn "đọc thêm: đếm trùng" với tính đúng: *"mỗi số hạng phải được đếm đúng một lần"*. Câu này mở đường cho Bổ đề ở s02-01.

**lec02-s01-07 (Chi phí truyền thông).** Đề xuất chuyển trang này **ra sau trang đếm từ** (xem cấu trúc bên dưới), và sửa như sau:
- Một dòng giới thiệu Map, Reduce: *"Map, Reduce: hai đợt tác vụ; người dùng viết hàm cho mỗi đợt (mạch 2)."*
- Đơn vị: *"I, H đếm bằng byte khi ước lượng kho; bằng số mục (từ, cặp) khi chạy tay."* Như vậy s02-08 (I = 5 từ) khớp với 4·10¹⁴ B.
- Thay câu "Trực quan" bằng lý do: *"Đọc tại chỗ hay qua mạng đều tính, vì tác vụ có thể phải chạy ở máy không giữ khối. Phần dữ liệu gốc của I không tránh được; phần thiết kế quyết định là H và các bản sao đọc thêm (v ở mạch 4–5)."*
- Ví dụ số ngay trên hình: với d₁, d₂ có I = 5 từ. Viết nhãn "(chó, 1)" lên hai mũi tên xanh, và để *"H = ? → mạch 2, 3"*. Như vậy công thức có ví dụ đi kèm mà không giải trước nội dung mạch 2.

**lec02-s01-08 (Đếm từ).**
- Thêm dòng *"Mục tiêu: đúng mọi c(w), H nhỏ nhất."*
- Thêm dòng ứng dụng, chuyển từ s01-11 sang và nói rõ vai trò: *"Google Zeitgeist: đếm số lần mỗi truy vấn trong nhật ký tìm kiếm để xếp hạng xu hướng; mỗi truy vấn là một c(w)."*
- Hiện dần: (1) hai máy cùng văn bản; (2) c₁(chó), c₂(chó); (3) mũi tên "qua mạng" và c(chó) = 2.

**lec02-s01-09 (Ma trận–véc-tơ).** Trang đang quá dày: ma trận xuất hiện hai lần, một lần bằng TeX, một lần bằng lưới, và tiêu đề bị đẩy sát mép trên.
- Bỏ ma trận TeX, chỉ giữ lưới. Ghi giá trị lên đầu cột: v₁ = 1, …, v₄ = 4, như hình s04-02.
- Ghi cả tên khối A₁₁, A₁₂, A₂₁, A₂₂ cạnh "máy 1–4" để mạch 4 nối tiếp liền mạch.
- Tô xanh các nét gom về y₄ và ghi "qua mạng", cùng mã màu với s01-08 và s01-07.
- Ghi chú *"n ≤ N²; ví dụ giữ cả số 0 nên n = 16"*, để sinh viên hiểu vì sao có cả n lẫn N.
- Thêm dòng mục tiêu và dòng ứng dụng: *"PageRank (Bài 03): lặp y = Av trên đồ thị web, N ≈ 10¹² trang; mỗi vòng lặp là một lần chạy bài toán này."*
- Hiện dần: hàng 4 viền đậm → bốn tích → y₄ = 11.

**lec02-s01-10 (Hai ma trận).** Trang này không có hình máy, khác hẳn s01-08 và s01-09.
- **Hình đề xuất:** A và B (2×2) nằm ở hai máy khác nhau, lưới AB 2×2 bên phải. Ô 7 của B viền đậm, có hai mũi tên xanh "qua mạng" tới ô (1,1) và (2,1). Ô (1,2) và (2,2) tô xám với nhãn "không cần 7".
- Lượt bấm: câu hỏi → mũi tên → công thức tổng quát (AB)ᵢ₁.
- Thêm dòng mục tiêu và dòng ứng dụng, viết bằng lời thường: *"Spark MLlib (BlockMatrix): nhân hai ma trận phân tán theo khối con."* Bỏ cụm "chia cả j", vì sinh viên chỉ hiểu được sau mạch 7.

**lec02-s01-11 (So sánh).** Khi ứng dụng đã chuyển về từng trang bài toán, bảng này trở thành **trang tính chất**.
- Bỏ cột "Hệ thống" để không nhắc ứng dụng lần thứ hai.
- Thêm cột **"Chỉ số của tổng"** với giá trị w, i, (i, k). Cột này chuẩn bị cho câu hỏi "khóa nào?" ở s04-01 mà không giải sẵn đáp án.
- Đổi tên cột "Bản ghi góp vào" thành **"Mỗi phần tử đầu vào góp vào"**, và ghi chú cho đếm từ: *"phần tử = một lần xuất hiện của từ"*.
- Thống nhất cột "Giới hạn" với s01-05: s01-05 nói "đọc quá lâu", còn bảng ghi "vượt đĩa". Với PageRank thêm *"ở N ≈ 10¹², cả v cũng 8 TB"* để nối sang mạch 5.
- Dòng kết thêm hệ quả: *"góp vào N tổng ⇒ phải gửi N bản (mạch 6–7)"*.

**Trang mới: Bài tập cuối mạch** (dùng trang được giải phóng khi gộp s01-02 với s01-03).

*Câu hỏi:* với mỗi bài toán, viết đầu ra thành một tổng, nêu chỉ số của tổng và cho biết mỗi phần tử đầu vào góp vào mấy tổng.
- (a) Doanh thu theo cửa hàng, từ các hóa đơn (cửa hàng, số tiền) nằm trên nhiều máy.
- (b) Tổng từng cột của A ở trang s01-09: z = Aᵀ·(1, 1, 1, 1).
- (c, nâng cao) Ô (j, k) của AᵀA.

*Lời giải (hiện sau một lượt bấm):*
- (a) Chỉ số là cửa hàng; mỗi hóa đơn góp vào 1 tổng.
- (b) z = (4, 4, 3, 4); chỉ số là j. a₄₄ chỉ góp vào z₄. Cột 4 nằm ở máy 2 và máy 4.
- (c) aᵢⱼ góp vào hàng j và cột j của AᵀA, tức 2N − 1 ô.

---

## Cấu trúc đề xuất (giữ 11 trang)

| Thứ tự mới | Trang | Thay đổi |
|---|---|---|
| 1 | s01-01 | giữ |
| 2 | s01-02 + s01-03 | **gộp** (mục tiêu kèm dòng tiên quyết) |
| 3 | s01-04 | giữ |
| 4 | s01-05 | nhãn rõ nghĩa, hình thanh thời gian, dòng mạng, cầu nối c(chó) |
| 5 | s01-06 | thêm quy tắc đặt bản sao, thống nhất "máy" |
| 6 | s01-08 | thêm mục tiêu, ứng dụng Zeitgeist, hiện dần |
| 7 | s01-07 | **dời ra sau đếm từ**; một dòng Map/Reduce, đơn vị, ví dụ I = 5, H = ? |
| 8 | s01-09 | bỏ ma trận TeX; thêm mục tiêu, ứng dụng PageRank, mũi tên "qua mạng" |
| 9 | s01-10 | thêm hình máy; mục tiêu; ứng dụng MLlib bằng lời thường |
| 10 | s01-11 | bảng tính chất: bỏ cột hệ thống, thêm cột chỉ số của tổng, sửa cột "góp vào" |
| 11 | **mới** | bài tập cuối mạch |

Mạch 1 vẫn 11 trang và phần giảng vẫn 72 trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,0 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
