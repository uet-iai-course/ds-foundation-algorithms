# Nhận xét của Claude CLI (thay Codex): mạch 1 "Dòng dữ liệu: mô hình, lấy mẫu và lọc", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 15 trang (lec08-s01-01, lec08-s01-02, lec08-s01-03, lec08-s01-04, lec08-s01-05, lec08-s01-06, lec08-s01-07, lec08-s01-08, lec08-s01-09, lec08-s01-10, lec08-s01-11, lec08-s01-12, lec08-s01-13, lec08-s01-14, lec08-s01-15).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Dòng dữ liệu: mô hình, lấy mẫu và lọc" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/1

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
# Báo cáo góp ý mạch 1: Dòng dữ liệu, mô hình, lấy mẫu và lọc (lec08-s01-01 … lec08-s01-15)

## Kể lại như sinh viên

### 1. Ý đồ của phần này

Dữ liệu đến thành dòng rất lớn ("3,5 TB/ngày", lec08-s01-07). Mỗi bản ghi chỉ đọc được một lần, nên phải quyết định giữ lại gì trong bộ nhớ nhỏ. Câu hỏi cần trả lời quyết định phải giữ gì. Ba câu hỏi dễ (lớn nhất, trung bình, trung bình 24 số cuối) chỉ cần vài từ máy. Hai bài toán thì không: đo tỷ lệ lặp truy vấn qua một mẫu, và lọc thư theo danh sách 10⁹ địa chỉ trong 1 GB. Phần này đi từ mô hình một lượt, qua thuật toán khởi động GIÁ-TRỊ-LỚN-NHẤT, đến cách phát biểu hai bài toán khó, rồi các hệ thống thật dùng chúng.

Những chỗ tôi không tự kể được:
- **"Tỷ lệ lặp" là gì:** không rút ra được từ trang chiếu (lec08-s01-05, lec08-s01-11). Trang s01-05 nêu từ này mà không định nghĩa. Nhãn "An: 1/2" trên s01-11 đứng một mình, không nói 1/2 là gì. Chỉ có chú thích ở s01-02 ("μ₁, μ₂: số truy vấn một người gõ một, hai lần") cho đoán ngược ra.
- **Vì sao hai bài toán không làm được với trạng thái cỡ hằng:** không rút ra được từ trang chiếu (lec08-s01-10). Tiêu đề khẳng định "hai bài toán sau thì không", nhưng các ô chỉ có dấu "?". Trang không cho biết dòng truy vấn lớn bao nhiêu và kho mẫu chứa được bao nhiêu.
- **Vì sao lọc thư cần bộ lọc thay vì tra đĩa luôn:** không rút ra được từ trang chiếu (lec08-s01-13). Trang không nói đĩa chứa gì và tra đĩa chậm hay tốn ra sao.

### 2. Các phương pháp và thuật toán xuất hiện

| Phương pháp | Ý tưởng một câu | Kể bằng lời từng bước | Vì sao giải được, khác cái trước ở đâu |
|---|---|---|---|
| Thuật toán dòng một lượt (s01-07) | Chỉ giữ một trạng thái nhỏ, cập nhật mỗi khi phần tử đến, trả lời từ trạng thái | Lập trạng thái ban đầu; mỗi phần tử đi vào hộp "cập nhật" cùng trạng thái cũ và cho ra trạng thái mới; khi có câu hỏi, hộp "trả lời" chỉ đọc trạng thái; kho lưu trữ có chép dòng nhưng không được đọc lại | Kể được từ hình. Đây là khuôn chung, không có "phương pháp trước" để so. |
| GIÁ-TRỊ-LỚN-NHẤT (s01-08, s01-09) | So số mới với số lớn nhất đang giữ, giữ số lớn hơn | Đầu tiên đặt M thấp hơn mọi số; mỗi số đến thì so với M, lớn hơn thì thay; hỏi thì trả M | Kể được. Bất biến "M là số lớn nhất đã thấy" giải thích vì sao bỏ được các số cũ. |
| Trung bình (s01-06, s01-09) | Giữ tổng và số lượng | Cộng số mới vào tổng, tăng đếm, trả tổng chia đếm | Kể được, nhưng chỉ từ dòng đầu s01-09 ("T ← T + x_r"). Mã giả s01-08 không có T, nên bảng vết chạy một thuật toán khác mã giả. |
| Trung bình 24 số cuối (s01-06, s01-10) | Giữ 24 số gần nhất | Không rút ra được từ trang chiếu (lec08-s01-10). "24 số; tổng, vị trí, đếm" và "4 phép" không cho biết "vị trí" là gì và bốn phép là những phép nào. | Khác trung bình ở chỗ phải nhớ số cũ để trừ đi. Ý này tôi tự đoán, trang không nói. |
| Lấy mẫu từng bộ 1/10 (s01-12, s01-02) | Mỗi bộ tung đồng xu riêng | Mỗi bộ đến được giữ với xác suất 1/10, độc lập | Hàng "thiếu một" ở s01-12 cho thấy cặp "đồ thị" bị tách, nên An trông như không lặp lần nào. Kể được nhờ ví dụ. |
| Lấy mẫu theo khóa (s01-11) | Giữ hoặc bỏ cả người dùng | Chỉ có đặc tả đầu vào/đầu ra. Làm sao, khi bộ thứ 4 của An đến, biết lần trước đã giữ An mà không nhớ hết mọi người? Không rút ra được từ trang chiếu (lec08-s01-11). Đó là việc của mạch 2, nhưng trang cũng chưa nêu ra cái khó này. | Khác lấy mẫu từng bộ: đơn vị là người, nên tỷ lệ lặp của người có mặt vẫn đúng. Kể được từ s01-12. |
| Lọc thành viên (s01-13, s01-14) | Bộ nhớ nhỏ hơn S 20 lần; được cho qua nhầm, cấm loại nhầm | Chỉ có đặc tả. Kể được phía sai nào chấp nhận được. Thư bị loại đi đâu, thư cho qua thì đĩa làm gì: không rút ra được từ trang chiếu (lec08-s01-13). | |
| Ứng dụng (s01-15) | | "Theo bộ, cỡ cố định … phân vị" (Dropwizard): không rút ra được từ trang chiếu (lec08-s01-15). Bài toán "cỡ cố định" chưa được phát biểu trong mạch 1, và "phân vị" chưa xuất hiện. | |

### 3. Các công thức chính

- **s01-02: μ₂/(10μ₁+19μ₂) < μ₂/(μ₁+μ₂).**
  - Vế phải (2) là tỷ lệ lặp thật: trong các truy vấn khác nhau một người gõ, phần gõ hai lần. Kể được từ chú thích.
  - Vế trái (1) là tỷ lệ đo "trên mẫu". Hệ số 10 và 19 từ đâu ra, vì sao mẫu làm tăng mẫu số: không rút ra được từ trang chiếu (lec08-s01-02). Trang chỉ ghi "nhắc lại", nhưng chính mạch 2 mới chứng minh kết quả này (Mệnh đề 08.6, lec08-s02-02).
  - Phần số (μ₁=μ₂=10 cho 1/29 < 1/2) thì đọc được: mẫu báo người dùng lặp khoảng 3%, sự thật là 50%.
- **s01-08 / s01-09: M = max{x₁,…,x_r}.** Kể được: M là số lớn nhất trong mọi số đã đến tới lượt r, và đó cũng là bất biến.
- **s01-09: T ← T + x_r, trả T/r.** Kể được: T cộng dồn, chia cho số phần tử đã đến ra trung bình 27/8 = 3,375.
- **s01-11: tỷ lệ a/b.** Đọc được "có mặt với a/b". Vì sao viết a/b thay vì 1/10, và b liên quan gì đến "số thùng" ở s01-02: không rút ra được từ trang chiếu (lec08-s01-11).
- **s01-13: 1 GB = 8·10⁹ bit, 10⁹ địa chỉ × 160 bit.** Kể được 8 bit mỗi địa chỉ, gấp 20 lần nhỏ hơn. Nhãn "S: từ 20 GB" khó đọc ("từ" ở đây nghĩa là gì?), và phép nhân 10⁹ × 160 bit = 20 GB không được viết ra.

**Chỗ cần sửa trước hết:** định nghĩa tỷ lệ lặp (s01-05, s01-11); công thức "nhắc lại" ở s01-02; lý do trạng thái hằng không đủ (s01-10); vai trò của đĩa (s01-13); bài toán "cỡ cố định" và "phân vị" (s01-15); thuật toán cửa sổ 24 số (s01-10).

---

## Kiểm trình tự NT-DSFA-14

Trình tự hiện tại:
- s05: bài toán trung tâm;
- s06: ví dụ (cho mô hình, không cho bài toán);
- s07: định nghĩa mô hình;
- s08–s09: thuật toán phụ, mã giả và ví dụ chạy tay;
- s10: đánh giá;
- s11–s12: bài toán 1 và ví dụ;
- s13–s14: bài toán 2 và ví dụ;
- s15: ứng dụng.

Các chỗ lệch:

1. **Ứng dụng dồn về cuối (s01-15).** Đúng trình tự phải là bài toán 1, ví dụ, ứng dụng 1, rồi bài toán 2, ví dụ, ứng dụng 2. Hiện cả hai bài toán đều xong rồi mới đến ứng dụng.
2. **s01-15 nêu ứng dụng cho một bài toán chưa được phát biểu.** Dòng Dropwizard ("theo bộ, cỡ cố định") là bài toán của mạch 3. Tiêu đề "Ứng dụng của hai bài toán" lại có ba loại bài toán.
3. **s01-02 đưa tính chất trước bài toán.** Bất đẳng thức 1/29 < 1/2 là Mệnh đề 08.6, chứng minh ở lec08-s02-02, nhưng ở đây được "nhắc lại" như kiến thức tiên quyết trước cả khi tỷ lệ lặp được định nghĩa.
4. **s01-09: ví dụ chạy tay không khớp mã giả.** Mã giả s01-08 chỉ cập nhật M; bảng vết thêm cột T và "T ← T + x_r" mà mã giả không có.
5. **Trung bình 24 số cuối thiếu vòng rút gọn.** Có độ phức tạp ở s01-10 ("4 phép") nhưng không có ý tưởng hay mã giả, nên sinh viên không kiểm được con số 4.
6. **Đánh giá GIÁ-TRỊ-LỚN-NHẤT thiếu ba trường hợp.** Không phân biệt tốt nhất, xấu nhất, trung bình. Số phép so luôn là 1, nhưng số lần ghi M thì khác nhau: tốt nhất 1, xấu nhất r (dòng tăng), trung bình khoảng ln r khi thứ tự ngẫu nhiên. Đây là cầu nối tự nhiên tới "phần tử thứ i được ghi với xác suất s/i" ở lec08-s03-13.
7. **Không có bài tập cuối mạch.** Các mạch 2–5 đều kết bằng bài tập; mạch 1 thì không.
8. **Ví dụ ngay sau bài toán trung tâm (s01-06) là dòng cảm biến,** không phải tỷ lệ lặp hay lọc thư. Ví dụ đúng của hai bài toán đến muộn, ở s12 và s14. Chỗ này chấp nhận được vì s06–s10 dựng mô hình, nhưng s05 cần tự chứa một ví dụ nhỏ (xem đề xuất ở s01-05).

Phần không lệch: thuật toán phụ GIÁ-TRỊ-LỚN-NHẤT đi đủ vòng rút gọn (ý tưởng ở s08, mã giả có hàm con tên KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI được gọi lại, ví dụ chạy tay ngay sau, bất biến ở s09, chi phí ở s10). Số liệu hiện dần theo lượt bấm ở s06, s09, s12, s14. Không có đoạn mã cài đặt trên trang.

---

## Góp ý theo trang

**lec08-s01-02, Tiên quyết.**
- Bỏ công thức 1/29 khỏi trang này; chuyển kết luận số lên s01-12 (xem dưới).
- Thay bằng tiên quyết thật: "hàm băm: cùng khóa, cùng thùng; b số thùng", "từ máy (machine word)", "kỳ vọng của tổng bằng tổng kỳ vọng". Mạch 2 (s02-11) dùng ý cuối mà không nhắc lại.

**lec08-s01-05, Vấn đề trung tâm.** Trang chỉ có hai dòng chữ. Đề xuất một hình hai ô:
- **Ô trái, "Nhật ký tìm kiếm":**
  - Một dải bộ (An, đồ thị), (Bình, lọc), … chạy qua.
  - Bộ đếm "3·10⁹ bộ mỗi tháng" đặt cạnh hộp "kho mẫu: 10⁸ bộ". Hai số này khớp với lec08-s03-01 và lec08-s06-01.
  - Một bong bóng định nghĩa: "Tỷ lệ lặp của một người = số truy vấn gõ lại ÷ số truy vấn khác nhau. An: đồ thị ×2, đệ quy ×1, nên 1/2."
- **Ô phải, "Máy chủ thư":**
  - Thư đến đi qua "bộ lọc: 1 GB RAM", rồi tới "đĩa: S đầy đủ, 20 GB, tra chính xác nhưng chậm".
  - Mũi tên "loại" đi sang thùng thư rác.
- **Câu hỏi giữ nguyên:** "giữ gì?"

**lec08-s01-06.**
- Đổi "24 số cuối" thành "4 số cuối". Với 8 số, trung bình 24 số cuối trùng trung bình chung (27/8), nên sinh viên không thấy khác biệt. Với 4 số cuối, đáp án là (4+0+3+5)/4 = 3, khác 27/8, và hiện ra ở lượt bấm 3.
- Hàng "số thứ ba, không còn" rất tốt; giữ viền nhấn.

**lec08-s01-07.**
- Ghi nguồn cho "dòng: 3,5 TB/ngày" (dòng của hệ thống nào?), hoặc đổi thành số của chính bài ("nhật ký tìm kiếm: 10⁸ bộ/ngày") để hình nối với bài toán 1.
- Hình ba hộp và mũi tên gạch chéo "không đọc lại" đã rõ; giữ nguyên.

**lec08-s01-08.**
- Mở rộng trạng thái thành bộ ba (M, T, r) để mã giả khớp bảng vết s01-09:
  - KHỞI-TẠO trả (−∞, 0, 0);
  - CẬP-NHẬT: thay M nếu x lớn hơn, cộng x vào T, tăng r;
  - TRẢ-LỜI trả (M, T/r).
- Tên có thể đổi thành LỚN-NHẤT-VÀ-TRUNG-BÌNH. Cách này phủ luôn hàng "trung bình" của s01-10 mà không thêm trang.

**lec08-s01-09.**
- Thêm cột "x_r > M?" (có/không), hiện cùng lượt bấm của mỗi hàng. Ba ô "có" (r = 1, 2, 4) trùng ba ô M đang viền đậm, nên sinh viên thấy số lần ghi M là 3 trên 8 phần tử.
- Dòng trả lời thêm: "M ghi 3 lần; dòng tăng 1, 2, …, 8 thì ghi 8 lần."

**lec08-s01-10.**
- Thay dấu "?" ở cột "Bộ nhớ" bằng lý do, vẫn để "?" ở "Phép mỗi số" và "Sai số" làm câu treo:
  - tỷ lệ lặp: "nhớ hết (người, truy vấn): 3·10⁹ bộ > kho 10⁸";
  - lọc thư: "nhớ hết S: 20 GB > 1 GB".
- Hàng cửa sổ: "4 số cuối: mảng vòng 4 ô, tổng, vị trí. Mỗi số: trừ số cũ nhất, cộng số mới, ghi đè ô, dời vị trí = 4 phép."
- Thêm một dòng ghi chú về ba trường hợp: "lớn nhất: luôn 1 phép so; số lần ghi M tốt nhất 1, xấu nhất r, trung bình khoảng ln r (thứ tự ngẫu nhiên)."

**lec08-s01-11.**
- Đổi nhãn "An: 1/2" thành "Tỷ lệ lặp của An: 1 lặp / 2 truy vấn khác nhau = 1/2".
- Ghi rõ "bộ = một bản ghi (người dùng, truy vấn)". Mạch 1 đang dùng lẫn "bản ghi" (s02, s05), "bộ" (s11) và "phần tử" (s07).
- Dưới bộ 4 thêm nhãn câu treo: "bộ 4 đến: lần trước đã giữ An chưa? Không nhớ hết được 10⁸ người (mạch 2)."
- "Đầu ra … a/b" thêm "(ví dụ a/b = 1/10)".

**lec08-s01-12.**
- Ô "vắng: ✓" thêm chú: "An không góp số liệu, nhưng không làm lệch".
- Sau lời giải, thêm dòng (hiện ở cùng lượt bấm): "Trên cả dòng, giữ từng bộ 1/10 làm tỷ lệ lặp đo được thành 1/29 thay vì 1/2 (μ₁ = μ₂ = 10, mạch 2 chứng minh)." Đây là chỗ đúng của con số đang nằm ở s01-02.
- Thêm một dải "Trong hệ thống thật", hiện ở lượt bấm 2, gồm hai dòng chuyển từ s01-15:
  - "OpenTelemetry: khóa là mã vết, giữ mọi span của một yêu cầu hoặc không giữ span nào; thiếu span thì không dựng lại được đường đi của yêu cầu."
  - "Dropwizard: câu hỏi theo từng số đo (phân vị thời gian đáp ứng), nên đơn vị là bộ, giữ cỡ cố định (mạch 3)."
  - Hai dòng này đặt cạnh nhau minh họa đúng câu chủ đề của bài: chọn đúng đơn vị lấy mẫu.

**lec08-s01-13.**
- Hình trái: đổi "S: từ 20 GB" thành "S: 10⁹ địa chỉ × 160 bit = 20 GB". Dưới cột thấp ghi "8·10⁹ bit ÷ 10⁹ địa chỉ = 8 bit/địa chỉ".
- Hình phải: thêm nhánh "loại → thư rác". Ô đĩa ghi "S đầy đủ: tra chính xác, chậm". Nhãn nét đứt "chỉ khi cho qua" giữ nguyên.

**lec08-s01-14.**
- Đổi tên cột "Trả sai" thành "Nếu bộ lọc trả ngược lại". Nội dung ô:
  - "cho qua nhầm, tra đĩa rồi loại: chấp nhận được";
  - "loại nhầm, mất thư hợp lệ: cấm".
- Dòng chốt: "Sai một phía: chỉ được cho qua nhầm" (gắn với phụ đề trang s01-01).
- Thêm dải "Trong hệ thống thật" (lượt bấm 4): "Cassandra, RocksDB: S là khóa trong một tệp trên đĩa; bộ lọc nói vắng thì bỏ qua không đọc tệp."

**lec08-s01-15.** Xóa sau khi các dòng đã chuyển sang s12 và s14. Thay bằng trang bài tập cuối mạch:
- *Câu hỏi:* trạng thái nhỏ nhất (đếm bằng từ máy) cho ba câu hỏi trên dòng cảm biến 1, 5, 2, 7, 4, 0, 3, 5:
  - (a) số lớn thứ hai;
  - (b) số lần M bị thay;
  - (c) "đã có số nào xuất hiện hai lần chưa?".
- *Lời giải:*
  - (a) 2 từ, đáp án 5;
  - (b) 1 từ, đáp án 3;
  - (c) phải nhớ mọi giá trị đã gặp nên không có trạng thái cỡ hằng. Đây là cùng cái khó của tỷ lệ lặp, và dẫn sang mạch 2.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng gồm mạch 1–6: 15 + 13 + 15 + 13 + 9 + 7 = **72 trang**, đúng bằng trần. Mọi đề xuất trên đều sửa tại chỗ, trừ một cặp:
- **Bỏ** lec08-s01-15: ứng dụng gộp vào s01-12 và s01-14.
- **Thêm** một trang bài tập cuối mạch, đặt vào chỗ của s01-15.

Số trang không đổi: vẫn 15 trang ở mạch 1 và 72 trang toàn phần giảng. Mỗi bài toán của mạch 1 vẫn có ứng dụng nêu đúng một lần. Ứng dụng của bài toán cỡ cố định (Dropwizard) nằm ở s01-12, nơi bài toán đó được gọi tên như một biến thể của lấy mẫu.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
