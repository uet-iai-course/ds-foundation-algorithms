# Nhận xét của Claude CLI (thay Codex): mạch 1 "Dòng dữ liệu: mô hình, lấy mẫu và lọc", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 15 trang (lec08-s01-01, lec08-s01-02, lec08-s01-03, lec08-s01-04, lec08-s01-05, lec08-s01-06, lec08-s01-07, lec08-s01-08, lec08-s01-09, lec08-s01-10, lec08-s01-11, lec08-s01-12, lec08-s01-13, lec08-s01-14, lec08-s01-15).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Dòng dữ liệu: mô hình, lấy mẫu và lọc" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 15 trang của phần này, đúng thứ tự trình chiếu (lec08-s01-01, lec08-s01-02, lec08-s01-03, lec08-s01-04, lec08-s01-05, lec08-s01-06, lec08-s01-07, lec08-s01-08, lec08-s01-09, lec08-s01-10, lec08-s01-11, lec08-s01-12, lec08-s01-13, lec08-s01-14, lec08-s01-15), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 1: Dòng dữ liệu: mô hình, lấy mẫu và lọc (lec08-s01-01 … lec08-s01-15)

Tôi biết trạng thái của bản trước qua phần mô tả trong `nhan-xet-truoc.md`, rồi so với 15 ảnh hiện tại và `mach.md`.

---

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu đến thành dòng rất lớn ("3,5 TB/ngày", lec08-s01-07). Mỗi bản ghi chỉ đọc được một lần, nên phải quyết định giữ gì trong một trạng thái nhỏ, và câu hỏi cần trả lời quyết định phải giữ gì (lec08-s01-06). Ba câu hỏi đầu (lớn nhất, trung bình, trung bình 24 số cuối) chỉ cần vài từ máy. Hai bài toán thì không: đo tỷ lệ lặp truy vấn, và lọc thư theo 10⁹ địa chỉ trong 1 GB. Phần này đi từ mô hình một lượt, qua thuật toán khởi động GIÁ-TRỊ-LỚN-NHẤT, đến đặc tả và ví dụ của hai bài toán, rồi kết bằng các hệ thống thật.

Những chỗ tôi chưa tự kể được:
- **Vì sao không tính tỷ lệ lặp chính xác được mà phải lấy mẫu:** không rút ra được từ trang chiếu (lec08-s01-05, lec08-s01-10, lec08-s01-11).
  - Mạch 1 không có con số nào về cỡ nhật ký hay cỡ kho.
  - Nhãn "chỉ lưu 1/10" ở s01-11 là một ràng buộc từ trên trời rơi xuống.
  - Tiêu đề s01-10 khẳng định "hai bài toán sau thì không [đủ trạng thái cỡ hằng]". Nhưng các ô của trang đó ghi chi phí của lời giải sẽ học sau ("kỳ vọng r/10 bộ", "8 bit mỗi khóa"), không ghi giá của cách làm chính xác.
- **Trung bình 24 số cuối khác trung bình chung ở đâu:** không rút ra được từ trang chiếu (lec08-s01-06). Với 8 số, hai đáp án đều là 27/8.

### 2. Các phương pháp và thuật toán

| Phương pháp | Ý tưởng một câu | Kể bằng lời từng bước | Vì sao giải được; khác cái trước ở đâu |
|---|---|---|---|
| Mô hình dòng một lượt (s01-07) | Giữ một trạng thái nhỏ, cập nhật mỗi khi phần tử đến, trả lời chỉ từ trạng thái | Phần tử mới cùng trạng thái cũ vào hộp "cập nhật" và cho ra trạng thái mới. Hộp "trả lời" chỉ đọc trạng thái. Kho lưu trữ có chép dòng nhưng không được đọc lại. | Kể được từ hình. Đây là khuôn chung, không có cái trước để so. |
| GIÁ-TRỊ-LỚN-NHẤT (s01-08, s01-09) | So số mới với M, giữ số lớn hơn | Đặt M thấp hơn mọi số. Mỗi số đến thì so với M, lớn hơn thì thay. Có câu hỏi thì trả M. | Kể được. Bất biến "M là số lớn nhất đã thấy" giải thích vì sao bỏ được các số cũ. Ba ô M viền đậm (r = 1, 2, 4) cho thấy lúc M đổi. |
| Trung bình (s01-06, s01-09, s01-10) | Giữ tổng T và số lượng r | Cộng số mới vào T, trả T/r | Kể được, nhưng chỉ nhờ dòng "T ← T + x_r" ở đầu s01-09. Mã giả s01-08 không có T, nên bảng vết chạy một thuật toán khác mã giả. |
| Trung bình 24 số cuối (s01-06, s01-10) | Giữ 24 số gần nhất trong một vòng | "Vòng 24 ô, tổng" và "4 phép": vòng quay thế nào, 4 phép là những phép nào thì không rút ra được từ trang chiếu (lec08-s01-10). | Phải nhớ số cũ để trừ đi. Ý này tôi tự đoán. |
| Lấy mẫu từng bộ 1/10 (s01-02, s01-12) | Mỗi bộ tung đồng xu riêng | Mỗi bộ được giữ với xác suất 1/10. Cặp "đồ thị" của An có thể bị tách, nên trên mẫu An không lặp. | Kể được nhờ hàng "thiếu một" ở s01-12 và chú thích "cặp đủ 1/100, tách 18/100" ở s01-02. |
| Lấy mẫu theo khóa (s01-11, s01-12) | Giữ hoặc bỏ cả người dùng, không giữ lẻ từng bộ | Chỉ có đặc tả: mỗi người có mặt đủ bộ hoặc vắng, có mặt với xác suất a/b. | Khác lấy mẫu từng bộ: đơn vị là người, nên tỷ lệ lặp của người có mặt vẫn đúng (s01-12). Câu treo "giữ như bộ 1?" nêu đúng cái khó. Nối "cùng khóa, cùng thùng" (s01-02) với "a trong b thùng" (s01-11) thì đoán được a/b là "giữ a thùng trong b thùng". Nhưng trang không nói a/b = 1/10 chính là "chỉ lưu 1/10". |
| Lọc thành viên (s01-13, s01-14) | Bộ lọc 1 GB đứng trước đĩa chứa cả S: được cho qua nhầm, cấm loại nhầm | Thư vào ô "y ∈ S?". Nếu "loại" thì bỏ thư. Nếu "cho qua" thì tra đĩa chứa cả S (chậm). | Kể được, nay rõ hơn bản trước nhờ "loại: bỏ thư", "đĩa: cả S", "tra: chậm". Tra đĩa xong thì làm gì (giao thư hay bỏ) thì không có trên hình, chỉ đoán được. |
| Ứng dụng (s01-15) | | OpenTelemetry và Cassandra/RocksDB kể được. Dòng Dropwizard ("theo bộ, mẫu s bộ", "trung vị trên mẫu"): không rút ra được từ trang chiếu (lec08-s01-15). Ký hiệu s và bài toán "mẫu cỡ cố định theo bộ" chưa xuất hiện trong mạch 1. Tiêu đề ghi "hai bài toán" nhưng bảng có ba loại. | |

### 3. Các công thức chính

- **s01-02:**
  $\dfrac{\mu_2\cdot\frac1{100}}{\mu_1\cdot\frac1{10}+\mu_2(\frac{18}{100}+\frac1{100})}=\dfrac{\mu_2}{10\mu_1+19\mu_2}<\dfrac{\mu_2}{\mu_1+\mu_2}$
  - **μ_j:** số truy vấn gõ j lần. Kể được.
  - **(2):** trong các truy vấn khác nhau, phần gõ hai lần. Đây là tỷ lệ lặp. Kể được, và đây là chỗ sửa tốt nhất so với bản trước.
  - **(1), tử số:** truy vấn gõ hai lần mà mẫu giữ cả hai bản, 1/100 = 1/10 · 1/10. Kể được.
  - **(1), mẫu số:** số truy vấn khác nhau thấy trên mẫu, gồm truy vấn đơn được giữ (1/10), cặp bị tách còn một bản (18/100) và cặp đủ (1/100). Kể được nhờ nhãn "cặp đủ", "tách".
  - **Không rút ra được từ trang chiếu (lec08-s01-02):**
    - vì sao "tách" là 18/100 (= 2 · 1/10 · 9/10);
    - (1) là tỷ số hai kỳ vọng, không phải kỳ vọng của tỷ số;
    - kết luận bằng lời "lấy mẫu từng bộ kéo tỷ lệ lặp xuống, μ₁ = μ₂ thì 1/29 thay vì 1/2". Con số 1/29 đã biến mất khỏi mạch 1.
  - Trang ghi "Nhắc lại", nhưng đây là Mệnh đề 08.6, được chứng minh lần đầu ở lec08-s02-02.
- **s01-08 / s01-09: M = max{x₁,…,x_r}, T/r = 27/8 = 3,375.** Kể được.
- **s01-10: "kỳ vọng r/10 bộ".** Kể được: r bộ, mỗi bộ vào mẫu với 1/10. Nhưng đây là chi phí của một thuật toán chưa học.
- **s01-11: "có mặt với a/b".** Kể được một nửa: biết là xác suất, nhưng a, b là gì phải ghép từ s01-02.
- **s01-13: 1 GB = 8·10⁹ bit; 10⁹ địa chỉ; mỗi địa chỉ 160 bit.**
  - Kể được 8 bit/địa chỉ nếu tự chia.
  - Phép nhân 10⁹ × 160 bit = 20 GB không được viết ra.
  - Nhãn "S: từ 20 GB" khó đọc: "từ" nghĩa là "ít nhất" thì chỉ đến lec08-s06-01 mới được giải nghĩa.

**Chỗ cần sửa trước hết:**
- lý do phải lấy mẫu, kèm con số cỡ (s01-05, s01-10, s01-11);
- công thức "nhắc lại" ở s01-02 đặt sai chỗ và mất kết luận bằng số;
- mã giả không khớp vết chạy (s01-08 và s01-09);
- 24 số cuối trùng đáp án (s01-06);
- dòng Dropwizard ứng dụng cho một bài toán chưa phát biểu (s01-15).

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trạng thái | Nhận xét |
|---|---|---|
| s01-02: bỏ công thức, thay bằng tiên quyết thật | **Một phần** | Đã thêm "cùng khóa, cùng thùng" và "b số thùng". Công thức không bị bỏ mà được tách thành phần ((1) cặp đủ / tách, (2) tỷ lệ lặp, μ_j). Nhờ đó tỷ lệ lặp có định nghĩa, nên đây là thay đổi có ích. Nhưng trang vẫn trình bày như kiến thức cũ một mệnh đề chứng minh ở s02-02, đặt trước cả bài toán, và số 1/29 đã mất. |
| s01-05: hình hai ô (nhật ký / máy chủ thư) | **Chưa làm** | Trang vẫn hai dòng chữ trong khung. |
| s01-06: đổi 24 thành 4 số cuối | **Chưa làm** | Hai đáp án vẫn cùng là 27/8. |
| s01-07: ghi nguồn hoặc đổi "3,5 TB/ngày" | **Chưa làm** | |
| s01-08: trạng thái (M, T, r) cho khớp vết | **Chưa làm** | s01-09 vẫn có cột T mà mã giả không có. |
| s01-09: cột "x_r > M?", dòng "ghi 3 lần / dòng tăng ghi 8 lần" | **Chưa làm** | Chỉ có ba ô viền đậm như cũ. |
| s01-10: thay "?" bằng lý do; giải nghĩa 4 phép; ba trường hợp | **Làm khác ý** | Các ô "?" đã được điền bằng chi phí lời giải ("kỳ vọng r/10 bộ", "8 bit mỗi khóa", "do mẫu", "cho qua nhầm"). Trang trông đầy đủ hơn, nhưng vẫn không nói vì sao cách chính xác không vừa bộ nhớ. Nó còn nêu đánh giá trước khi bài toán được phát biểu. Hàng cửa sổ thành "vòng 24 ô, tổng", vẫn không giải nghĩa 4 phép. Ba trường hợp chưa có. |
| s01-11: nhãn An 1/2 rõ; bộ = (người, truy vấn); câu treo ở bộ 4; nối a/b với 1/10 | **Phần lớn đã làm** | Có ngoặc "gõ hai lần: lặp", "gõ một lần", "An: lặp 1/2", "giữ như bộ 1?", "chỉ lưu 1/10". Còn thiếu: phép chia "1 lặp / 2 truy vấn khác nhau"; lý do không nhớ được người đã giữ; câu nối a/b = 1/10. |
| s01-12: chú thích "vắng"; dòng 1/29; dải ứng dụng | **Chưa làm** | |
| s01-13: viết phép tính 20 GB, 8 bit; nhánh loại; ô đĩa | **Một nửa** | Nhánh "loại: bỏ thư", "đĩa: cả S", "tra: chậm" đã có và làm rõ vai trò của đĩa. Phép tính chưa viết; "từ 20 GB" vẫn còn. |
| s01-14: đổi cột "Trả sai"; câu chốt "sai một phía"; ứng dụng | **Chưa làm** | |
| s01-15: bỏ trang, thay bằng bài tập cuối mạch | **Chưa làm** | Chỉ sửa chữ dòng Dropwizard ("theo bộ, mẫu s bộ", "trung vị"). Dòng này vẫn nói về một bài toán chưa phát biểu. Mạch 1 vẫn không có bài tập. |

Tóm lại: hai lỗ hổng nặng nhất về nội dung đã được vá, là định nghĩa tỷ lệ lặp và vai trò của đĩa. Các đề xuất về cấu trúc (ứng dụng sau từng bài toán, bài tập cuối mạch, mã giả khớp vết) đều chưa làm.

---

## Kiểm trình tự NT-DSFA-14

Trình tự hiện tại:
- s02: tính chất (bất đẳng thức lệch);
- s05: bài toán trung tâm;
- s06: ví dụ (cho mô hình);
- s07: định nghĩa mô hình;
- s08: ý tưởng và mã giả của thuật toán phụ;
- s09: ví dụ chạy tay và bất biến;
- s10: đánh giá, kèm chi phí của hai bài toán;
- s11–s12: bài toán 1 và ví dụ;
- s13–s14: bài toán 2 và ví dụ;
- s15: ứng dụng.

Các chỗ lệch:

1. **Tính chất đứng trước bài toán (lec08-s01-02).** Bất đẳng thức lệch là tính chất của bài toán 1. Nó phải đứng sau bài toán 1, ví dụ và ứng dụng (tức sau s01-12), không phải ở trang tiên quyết. Gọi là "Nhắc lại" cũng sai, vì s02-02 mới chứng minh nó.
2. **Đánh giá đứng trước ý tưởng (lec08-s01-10).** Hai hàng cuối nêu chi phí của lấy mẫu theo khóa và của bộ lọc ("r/10 bộ", "8 bit mỗi khóa", O(1)) khi chưa có ý tưởng, chưa có cả bài toán.
3. **Ví dụ chạy tay không khớp mã giả (lec08-s01-08 → lec08-s01-09).** Vết có cột T, mã giả thì không.
4. **Hai thuật toán phụ không có mã giả.** Trung bình và trung bình cửa sổ chỉ có ở bảng s01-06 và s01-10. Vòng rút gọn cần ý tưởng, mã giả và độ phức tạp, nên con số "4 phép" không kiểm được.
5. **Đánh giá GIÁ-TRỊ-LỚN-NHẤT thiếu tốt nhất / xấu nhất / trung bình (lec08-s01-10).** Số phép so luôn là 1, nhưng số lần ghi M thì thay đổi:
   - tốt nhất 1 lần;
   - xấu nhất r lần (dòng tăng);
   - trung bình H_r ≈ ln r (thứ tự ngẫu nhiên). Trên dòng cảm biến, M ghi 3 lần, sát H₈ ≈ 2,72.
6. **Ứng dụng dồn về cuối (lec08-s01-15).** Lẽ ra phải theo thứ tự bài toán 1 → ví dụ → ứng dụng 1, rồi bài toán 2 → ví dụ → ứng dụng 2.
7. **Ứng dụng cho bài toán chưa phát biểu (lec08-s01-15, dòng Dropwizard).** Bài toán mẫu cỡ cố định theo bộ chỉ xuất hiện ở lec08-s03-08. Quy tắc "ứng dụng nêu một lần cho mỗi bài toán ở mạch 1" đòi bài toán đó phải được gọi tên trong mạch 1.
8. **Không có bài tập cuối mạch.** Mạch 2–5 đều có, mạch 1 thì không.
9. **s01-05 không có ví dụ riêng cho hai bài toán.** Ví dụ ngay sau là dòng cảm biến (s01-06). Chấp nhận được vì s01-06 đến s01-10 dựng mô hình, nhưng s01-05 cần tự chứa lý do và con số.

Phần không lệch:
- GIÁ-TRỊ-LỚN-NHẤT có ý tưởng một câu, đầu vào/đầu ra, mã giả với hàm con có tên (KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI) được gọi lại.
- Vết chạy đứng ngay sau mã giả, hiện từng hàng theo lượt bấm (s01-09), có bất biến.
- Số liệu hiện dần ở s01-06, s01-12, s01-14, s01-15.
- Không có đoạn mã cài đặt trên trang.

---

## Góp ý theo trang

**lec08-s01-02, Tiên quyết.**
- Giữ hai dòng "Nhắc lại: cùng khóa, cùng thùng" và "Ký hiệu: b số thùng". Thêm "r: số phần tử đã đến".
- Chuyển định nghĩa tỷ lệ lặp μ₂/(μ₁+μ₂) sang s01-11, nơi bài toán được phát biểu.
- Chuyển bất đẳng thức sang s01-12 dưới dạng một dòng phát biểu (xem dưới). Bỏ chữ "Nhắc lại". Phần tách 1/100, 18/100 để lại cho cây xác suất ở lec08-s02-01, vốn làm việc này rất tốt.

**lec08-s01-05, Vấn đề trung tâm.** Giữ khung câu hỏi. Thêm bảng hai hàng, mỗi hàng hiện ở một lượt bấm:

| Bài toán | Muốn đúng phải nhớ | So với bộ nhớ |
|---|---|---|
| Tỷ lệ lặp | mọi cặp (người, truy vấn) đã gặp, để biết lần này có phải gõ lại | nhật ký 3·10⁹ bộ/tháng (số của lec08-s03-01) |
| Lọc thư | cả S: 10⁹ địa chỉ × 160 bit = 20 GB | 1 GB |

Câu chốt: "Không nhớ hết được: chấp nhận sai, nhưng chọn kiểu sai." Trang này sẽ trả lời ý "vì sao" mà hiện chưa trang nào trả lời.

**lec08-s01-06.**
- Đổi "24 số cuối" thành "4 số cuối". Đáp án thành (4+0+3+5)/4 = 3, khác 27/8, và hiện ở lượt bấm 3.
- Sửa đồng bộ s01-10 ("vòng 4 ô, tổng").

**lec08-s01-07.** Đổi nhãn "dòng: 3,5 TB/ngày" thành "nhật ký tìm kiếm: ≈ 10⁸ bộ/ngày". Con số này khớp 3·10⁹ bộ/tháng ở mạch 3 và nối hình với bài toán 1. Phần còn lại của hình giữ nguyên.

**lec08-s01-08.**
- Mở rộng trạng thái thành (M, T, r) để khớp vết:
  - KHỞI-TẠO trả (−∞, 0, 0);
  - CẬP-NHẬT thay M nếu x lớn hơn, cộng x vào T, tăng r;
  - TRẢ-LỜI trả (M, T/r).
- Đổi tên thành LỚN-NHẤT-VÀ-TRUNG-BÌNH.
- Nếu muốn giữ mã giả gọn thì phải làm ngược lại: bỏ cột T ở s01-09 và bỏ "T/r = 3,375" ở dòng trả lời.

**lec08-s01-09.**
- Thêm cột "ghi M?" (có/không), hiện cùng lượt bấm của mỗi hàng. Ba ô "có" (r = 1, 2, 4) trùng ba ô M viền đậm.
- Dòng trả lời (lượt bấm 9) thêm: "M ghi 3 lần trên 8 số".
- Dòng bất biến nên hiện cùng lượt bấm 9, vì nó là kết luận rút ra từ vết.

**lec08-s01-10.** Đổi cột cho khớp ý đồ. Bỏ cột "Lượt đọc", vì cả cột đều là 1 và mô hình đã nói điều đó. Bảng mới:

| Câu hỏi | Muốn đúng cần nhớ | Ta giữ | Phép mỗi phần tử | Giá phải trả |
|---|---|---|---|---|
| lớn nhất | 1 từ | 1 từ | 1 phép so | không |
| trung bình | 2 từ | 2 từ | 2 | không |
| 4 số cuối | 4 ô, tổng, vị trí | 4 ô, tổng, vị trí | 4: trừ số cũ nhất, cộng số mới, ghi đè ô, dời vị trí | không |
| tỷ lệ lặp | mọi cặp đã gặp, ≈ r bộ | ⟨bấm⟩ mẫu theo khóa, kỳ vọng r/10 bộ (mạch 2) | O(1) | ⟨bấm⟩ chỉ thấy người có mặt |
| lọc thư | cả S, 20 GB | ⟨bấm⟩ 8 bit/địa chỉ, 1 GB (mạch 4) | O(1) | ⟨bấm⟩ cho qua nhầm, tra đĩa |

- Cột "Muốn đúng cần nhớ" chứng minh tiêu đề. Các ô "Ta giữ" và "Giá" hiện theo lượt bấm và trỏ về mạch sau, nên không còn nêu đánh giá trước ý tưởng.
- Chân bảng: "Lớn nhất: luôn 1 phép so; số lần ghi M tốt nhất 1, xấu nhất r, trung bình H_r ≈ ln r; dòng cảm biến: 3 ≈ H₈ = 2,72."

**lec08-s01-11.**
- Đổi tiêu đề thành "Bài toán 1: lấy mẫu theo đơn vị thống kê". Tiêu đề hiện nay trùng tên mạch 2 nên dễ tưởng đã sang mạch mới.
- Góc phải: "Tỷ lệ lặp của An = 1 truy vấn gõ lại / 2 truy vấn khác nhau = 1/2", kèm công thức μ₂/(μ₁+μ₂) chuyển từ s01-02.
- Nhãn dưới bộ 4 nối dài: "giữ như bộ 1? Không nhớ được ai đã giữ (mạch 2)."
- Đầu ra: "có mặt với a/b (ví dụ giữ 1 trong 10 thùng: 1/10)".
- Thêm một dòng phát biểu biến thể: "Câu hỏi theo bộ (ví dụ trung vị độ dài truy vấn): đơn vị là bộ, giữ từng bộ là đúng; mẫu cỡ cố định s bộ (mạch 3)." Dòng này hợp thức hóa ứng dụng Dropwizard.

**lec08-s01-12.**
- Ô "?" ở hàng giữa đổi thành "0" ở lượt bấm 1, cùng lúc với lời giải.
- Ô "vắng ✓" thêm chú thích nhỏ: "không góp số liệu, không làm lệch".
- Lượt bấm 2, thêm dòng tính chất: "Trên cả dòng, giữ từng bộ 1/10 cho μ₂/(10μ₁+19μ₂) < μ₂/(μ₁+μ₂); μ₁ = μ₂ thì 1/29 thay vì 1/2. Cặp bị tách làm lệch (Mệnh đề 08.6, chứng minh ở mạch 2)." Bất đẳng thức như vậy đứng đúng chỗ và nối thẳng với hàng "thiếu một" của An.
- Lượt bấm 3, thêm dải "Trong hệ thống thật":
  - "OpenTelemetry: khóa = mã vết; giữ mọi span của một yêu cầu hoặc không span nào, thiếu span thì không dựng lại được đường đi."
  - "Dropwizard: câu hỏi theo bộ (trung vị thời gian đáp ứng), giữ s bộ."
  - Hai dòng đặt cạnh nhau minh họa đúng phụ đề của bài: chọn đúng đơn vị lấy mẫu.

**lec08-s01-13.**
- Đổi tiêu đề thành "Bài toán 2: lọc thành viên, 8 bit cho mỗi địa chỉ".
- Cột cao: "S: 10⁹ × 160 bit = 1,6·10¹¹ bit = 20 GB". Bỏ chữ "từ".
- Dưới cột thấp: "8·10⁹ bit ÷ 10⁹ địa chỉ = 8 bit/địa chỉ".
- Từ ô "đĩa: cả S" thêm hai mũi tên ngắn: "có: giao thư", "không: bỏ thư". Như vậy sinh viên thấy đĩa sửa được sai lầm "cho qua nhầm".

**lec08-s01-14.**
- Thêm một dòng: "Địa chỉ được mã thành số; S = {25, 159, 585} dùng lại ở mạch 4."
- Đổi cột "Trả sai" thành "Nếu bộ lọc trả ngược lại":
  - "cho qua nhầm → đĩa sửa: chấp nhận";
  - "loại nhầm → mất thư: cấm".
- Lượt bấm 4: câu chốt "Sai một phía: chỉ được cho qua nhầm" (nối với phụ đề s01-01) và dải "Trong hệ thống thật: Cassandra, RocksDB: S = khóa trong một tệp trên đĩa; bộ lọc nói vắng thì không đọc tệp."

**lec08-s01-15.** Ứng dụng đã chuyển sang s01-12 và s01-14, nên thay trang này bằng **Bài tập cuối mạch**.
- *Câu hỏi:* trên dòng 1, 5, 2, 7, 4, 0, 3, 5, trạng thái nhỏ nhất (đếm bằng từ máy) để trả lời:
  - (a) số lớn thứ hai;
  - (b) số lần M được ghi;
  - (c) "đã có số nào xuất hiện hai lần chưa?".
- *Lời giải* (hiện theo lượt bấm):
  - (a) 2 từ, đáp án 5;
  - (b) 1 từ, đáp án 3, so với H₈ ≈ 2,72;
  - (c) phải nhớ mọi giá trị đã gặp nên không có trạng thái cỡ hằng. Đây là cùng cái khó của tỷ lệ lặp, dẫn sang mạch 2.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng gồm mạch 1–6: 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, đúng bằng trần. Mọi đề xuất trên đều sửa tại chỗ, trừ một cặp:
- **Bỏ** lec08-s01-15: ba ứng dụng gộp vào s01-12 (OpenTelemetry, Dropwizard) và s01-14 (Cassandra, RocksDB).
- **Thêm** trang bài tập cuối mạch, đặt vào chỗ của s01-15.

Mạch 1 vẫn 15 trang, toàn phần giảng vẫn 72. Mỗi bài toán của mạch 1 có ứng dụng nêu đúng một lần. Bài toán theo bộ (Dropwizard) được gọi tên ở s01-11 trước khi có ứng dụng.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
