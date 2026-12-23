# Nhận xét của Claude CLI (thay Codex): mạch 5 "Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `a46d209` cộng thay đổi chưa commit; 8 trang (lec09-s05-00, lec09-s05-01, lec09-s05-02, lec09-s05-03, lec09-s05-04, lec09-s05-05, lec09-s05-06, lec09-s05-07).
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 6,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Cửa sổ suy giảm mũ và phần tử phổ biến" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/5

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 8 trang của phần này, đúng thứ tự trình chiếu (lec09-s05-00, lec09-s05-01, lec09-s05-02, lec09-s05-03, lec09-s05-04, lec09-s05-05, lec09-s05-06, lec09-s05-07), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec09-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý: Mạch 5, Cửa sổ suy giảm mũ và phần tử phổ biến (lec09-s05-00 → lec09-s05-07)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–4 và chỉ đọc mặt 8 trang chiếu.)*

### 1. Ý đồ của phần này

Mạch 4 đã đếm bit 1 trong cửa sổ trượt cho **một** dòng bit bằng DGIM. Bây giờ câu hỏi là "sản phẩm nào đang được mua nhiều", với rất nhiều sản phẩm. Nếu mỗi sản phẩm dùng một DGIM thì tốn 26,6 GB, và cửa sổ lại cắt cứng ở biên. Phần này thay cửa sổ cắt bằng trọng số giảm dần theo tuổi, cập nhật được trong một bước (nhân tổng cũ rồi cộng phần mới). Sau đó chỉ giữ điểm của các phần tử có điểm từ ngưỡng θ trở lên. Vì tổng mọi điểm nhỏ hơn 1/c nên số điểm phải giữ dưới 1/(cθ), bất kể có bao nhiêu sản phẩm. Thứ tự đi qua: động cơ → định nghĩa → điểm và bài toán → thuật toán → chạy tay → định lý → bài tập.

Những chỗ tôi không kể lại được:
- **Không rút ra được từ trang chiếu (lec09-s05-01):** con số 26,6 GB lấy từ đâu. Trang không nói 10⁸ là số sản phẩm, cũng không nói cửa sổ dài bao nhiêu, và không nhắc tới con số 2 130 bit của DGIM ở lec09-s04-09.
- **Không rút ra được từ trang chiếu (lec09-s05-01):** vì sao "chọn A" mới đúng là "đang được mua nhiều". B bán gấp đôi ngay tuần này, nên với tôi B cũng là đáp án hợp lý. Trang chỉ nói hai cách cân cho hai đáp án khác nhau, không nói "biên cứng" gây hại ở chỗ nào.
- **Không rút ra được từ trang chiếu (lec09-s05-01 so với lec09-s05-02):** tuổi tính theo tuần hay theo lượt. Ở s05-01, tuổi i là tuần. Từ s05-02 trở đi, tuổi i là số lượt phần tử đến sau.

### 2. Các phương pháp và thuật toán

**(a) Một DGIM cho mỗi sản phẩm (phương án gốc, chỉ có ở lec09-s05-01)**
- Ý tưởng: mỗi sản phẩm là một dòng bit "lượt này có phải sản phẩm này không", và mỗi dòng đếm bằng một DGIM.
- Vì sao bị loại: quá tốn bộ nhớ (26,6 GB) và cửa sổ cắt cứng.
- Các bước chạy: tôi kể lại được nhờ mạch 4.

**(b) Cửa sổ suy giảm mũ (lec09-s05-02)**
- Ý tưởng: thay vì đếm đủ trong cửa sổ rồi bỏ hẳn phần ngoài cửa sổ, mỗi lượt cũ được tính nhẹ dần theo tuổi.
- Các bước: khi có phần tử mới, nhân tổng đang có với một hệ số nhỏ hơn 1 (mọi lượt cũ già thêm một tuổi nên nhẹ đi), rồi cộng giá trị mới vào.
- Vì sao giải được vấn đề: mỗi dòng chỉ cần một con số. Không phải nhớ phần tử nào vừa rời cửa sổ, nên không cần thùng như DGIM.
- Khác DGIM ở đâu: không có biên, không có thùng. Hình cho thấy tổng trọng số gần bằng một cửa sổ dài 10.
- **Không rút ra được từ trang chiếu (lec09-s05-02):** vì sao cột ở tuổi 10 (0,35) được tô đậm. Tôi đoán ý là "vừa rời cửa sổ 10 mà vẫn nặng 0,35", nhưng trang không ghi.

**(c) Thuật toán phần tử phổ biến (lec09-s05-04, lec09-s05-05)**
- Ý tưởng: chỉ giữ một bảng điểm cho các phần tử có điểm từ θ trở lên.
- Các bước của mỗi lượt:
  1. nhân mọi điểm đang giữ với (1 − c);
  2. cộng 1 vào điểm của phần tử vừa đến, hoặc tạo điểm bằng 1 nếu nó chưa có trong bảng;
  3. xóa mọi điểm dưới θ.
- Vì sao giải được vấn đề: mỗi vị trí chỉ góp cho đúng một phần tử, nên tổng mọi điểm nhỏ hơn 1/c. Do đó số phần tử có điểm ≥ θ ít hơn 1/(cθ), và bảng luôn nhỏ.
- Khác (b) ở đâu: không giữ điểm cho mọi sản phẩm, có thêm bước xóa. Cái giá phải trả là xóa rồi tạo lại thì mất phần cũ, nên điểm giữ thấp hơn điểm thật. Ví dụ ở s05-05: a được 3/4 trong khi điểm thật là 0,768.
- **Không rút ra được từ trang chiếu (lec09-s05-04, lec09-s05-06):** việc điểm bị thấp đi có hậu quả gì. Có phần tử thật sự phổ biến mà không được báo không? Trong ví dụ, a và b vẫn được giữ, nên tôi tưởng mất phần cũ là vô hại. Chữ "sót" chỉ xuất hiện ở trang tổng kết lec09-s06-04.
- **Không rút ra được từ trang chiếu (lec09-s05-04):** Λ có thể lên tới 2·10⁶ (theo s05-06), vậy O(Λ) mỗi lượt có chậm không. Trang không nói.
- **Không rút ra được từ trang chiếu (lec09-s05-05, dòng 7–13):** vì sao dòng 7–13 đi đúng một khuôn. Phải tự kiểm rằng không phần tử nào lặp lại trong ba lượt liền.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Thiếu gì |
|---|---|---|
| (1 − c)^i (s05-02) | Trọng số của lượt có tuổi i; c càng lớn thì quên càng nhanh. | Không nói rõ 1/c đóng vai "độ dài cửa sổ tương đương". Tôi chỉ đoán được từ chữ "tổng gần 10". |
| D_r = Σ x_{r−i}(1−c)^i = (1−c)D_{r−1} + x_r (s05-02) | Tổng có trọng số của dòng; (1) là tổng cũ, giảm đi; (2) là phần mới cộng vào. | Vì sao hai vế bằng nhau. Dòng biến đổi không có trên trang, sinh viên phải tự suy ra. |
| D_r = 10(1 − 0,9^r) < 10 = 1/c (s05-02) | Khi mọi x_i = 1, tổng trọng số luôn dưới 1/c. | **Không rút ra được từ trang chiếu (lec09-s05-02):** biểu thức 10(1 − 0,9^r) đến từ tổng cấp số nhân. |
| D_r(u), điểm ≥ θ (s05-03) | Điểm của u là D_r của dòng bit "lượt i có phải u". u phổ biến nếu điểm từ θ trở lên. | Dòng 15 phần tử không đánh số vị trí, nên phải tự đếm mới ra được hàng "tuổi". |
| Tổng < 1/c, dưới 1/(cθ) phần tử đạt (s05-03) | Mỗi vị trí góp cho một phần tử. Tổng nhỏ hơn 1/c thì không thể có nhiều phần tử cùng vượt θ. | Cộng bốn số trong bảng được 0,768 + 1,032 + 0,129 + 0,071 = 2,000, trông như **bằng** 1/c = 2 chứ không nhỏ hơn. Giá trị thật là 2(1 − 2⁻¹⁵). |
| D̂_r(u) ≤ D_r(u) (s05-06) | Điểm giữ không vượt điểm thật. Nhân và cộng giống hệt truy hồi; tạo mới bằng 1, mà 1 ≤ điểm thật. | Bước xóa (coi điểm giữ bằng 0) không được nêu trong cách giữ bất biến. |
| Λθ ≤ Σ D̂ ≤ Σ D < 1/c (s05-06) | (1): Λ điểm, mỗi điểm ≥ θ. (2): cộng thêm cả các điểm không giữ thì tổng chỉ lớn hơn. | Lý do của bước cuối "< 1/c" không có trên trang này. Phải nhớ lại một dòng ở s05-03. |
| O(Λ) mỗi phần tử (s05-04) | Mỗi lượt phải nhân mọi điểm đang giữ. | Không được ghép với Λ < 1/(cθ) để ra O(1/(cθ)). |
| 10⁸ DGIM: 26,6 GB (s05-01) | Không có. | **Không rút ra được từ trang chiếu (lec09-s05-01).** |

---

## Cần sửa trước hết

1. **lec09-s05-01: so sánh chưa công bằng, và không nói đáp án nào đúng.** Cửa sổ dài 1 tuần đang được đặt cạnh trọng số 0,9^i, mà 0,9^i có độ dài tương đương 1/c = 10 tuần. Sinh viên sẽ phản bác ngay: "cửa sổ 10 tuần cũng chọn A (10 > 2)". Như vậy khác biệt trong hình là do **độ dài** cửa sổ, chưa phải do "biên cứng".
   - Đề xuất: thêm một hàng "cửa sổ 10 tuần: A 10 > B 2", rồi chốt: "suy giảm 0,9^i cho cùng kết luận với cửa sổ 10 tuần, nhưng mỗi sản phẩm chỉ cần một số, D ← 0,9·D + x. Không phải nhớ tuần nào rời đi, và điểm không tụt bậc khi tuần −9 ra khỏi khung."
   - Ghi nguồn của 26,6 GB: "10⁸ sản phẩm × 2 130 bit (DGIM, N = 10⁹, lec09-s04-09)".
   - Ghi rõ đơn vị: "tuổi tính theo lượt; ở đây gộp theo tuần để vẽ."
2. **Hệ quả của "xóa rồi tạo lại" không xuất hiện trong mạch (lec09-s05-04, s05-06).** Thêm vào định lý: "(c) Hệ quả: phần tử được báo thì thật sự phổ biến; có thể sót." Kèm phản ví dụ ngắn mà tôi đã kiểm tay: c = 1/2, θ = 5/8, dòng u, x, u, x.

   | r | x_r | nhân, cộng | xóa | giữ |
   |---|---|---|---|---|
   | 1 | u | u: 1 | — | u |
   | 2 | x | u: 1/2, x: 1 | u | x |
   | 3 | u | x: 1/2, u: 1 | x | u |
   | 4 | x | u: 1/2, x: 1 | u | x |

   Điểm thật D₄(u) = 1/2 + 1/8 = 5/8 = θ, nên u phổ biến nhưng không có trong bảng. Ví dụ này có thể đặt làm phần (b) của bài tập s05-07.
3. **lec09-s05-03: tổng hiển thị bằng 2,000.** Ghi thêm cột Σ = 2(1 − 2⁻¹⁵) ≈ 1,99994 < 2 = 1/c. Đánh số vị trí 1…15 và ghi tuổi ngay dưới dòng. Thêm câu chốt: "a mua nhiều nhất (f = 5) nhưng b điểm cao nhất, vì b vừa được mua ở tuổi 0". Ý "gần đây quan trọng" hiện chỉ nằm ngầm trong bảng.
4. **Chi phí chưa được khép lại với động cơ (lec09-s05-04, s05-06).** Thêm một dòng "thời gian O(Λ) = O(1/(cθ)) mỗi lượt; bộ nhớ < 1/(cθ) cặp (khóa, số thực)". Với c = 10⁻⁶, θ = 1/2 là dưới 2·10⁶ cặp, khoảng 32 MB nếu mỗi cặp 16 byte, so với 26,6 GB ở s05-01. Đồng thời nói thẳng rằng 2·10⁶ phép nhân mỗi lượt là chậm. Điểm này dẫn sang trang cài đặt (mục đề xuất bên dưới).

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính của mạch là **phần tử phổ biến**. Thuật toán phụ là **truy hồi của cửa sổ suy giảm cho một dòng**, chỉ cần đi vòng rút gọn.

| Bước chuẩn | Hiện ở đâu | Lệch |
|---|---|---|
| Bài toán | Câu hỏi ở s05-01; định nghĩa "phổ biến" ở s05-03; Đầu vào/Đầu ra ở **s05-04** | Đặc tả bài toán bị tách ra ba trang. Đầu vào/Đầu ra nằm trên trang thuật toán, và "Đầu ra: điểm giữ D̂_r(u)" là đầu ra của **thuật toán**, không phải yêu cầu của bài toán. Thiếu câu "trả các u có D_r(u) ≥ θ; được phép sót, không được báo nhầm". |
| Ví dụ | s05-01 (A/B), s05-03 (bảng D₁₅) | Ví dụ s05-01 chưa công bằng (xem mục Cần sửa, ý 1). |
| Ứng dụng (một lần, ở mạch 1) | lec09-s01-13 có "nhân Linux: tải trung bình, trọng số giảm theo tuổi" | Đây là ứng dụng của cửa sổ suy giảm. **Bài toán phần tử phổ biến không có trong mạch 1**: không có đặc tả ở s01-11, không có dòng ứng dụng ở s01-13. Đề xuất thêm một dòng vào bảng s01-13 (không thêm trang), ví dụ "xếp hạng 'đang thịnh hành': điểm giảm theo tuổi, giữ khóa trên ngưỡng". Tác giả cần chọn một hệ thống thật đã kiểm chứng. Mạch 5 đúng quy tắc khi không lặp lại trang ứng dụng. |
| Tính chất (có chứng minh) | s05-02 (truy hồi; tổng < 1/c cho x_i = 1), s05-03 (dưới 1/(cθ) phần tử đạt) | Truy hồi không có dòng chứng minh. "Tổng < 1/c" chỉ minh họa với x_i = 1; trường hợp tổng quát (x_i ∈ {0,1}, mỗi vị trí góp cho đúng một phần tử, tổng cấp số nhân) mới được nói trong một câu. |
| Ý tưởng | Dòng đầu s05-04 | Bị gộp vào trang mã giả và chỉ nêu cái giá phải trả ("mất phần cũ"). Thiếu bước trung gian: giữ một điểm cho mọi sản phẩm thì tốn 10⁸ số và 10⁸ phép nhân mỗi lượt, rồi nhờ tính chất < 1/(cθ) mới xóa dưới ngưỡng được. |
| Mã giả đủ bước, hàm con có tên | s05-04 | Đạt phần lớn. Truy vấn và khởi tạo không có hàm riêng (các mạch khác có KHỞI-TẠO-…, TRUY-VẤN-…). Chú thích "(mới)" ở XÓA-DƯỚI-NGƯỠNG dễ lẫn với nhãn "(2) mới" ở s05-02 (ở đó nghĩa là phần tử mới). Nên đổi thành "▷ bước thêm, ngoài truy hồi". |
| Chạy tay ngay sau mã giả, hiện dần | s05-05 | Đạt: có câu hỏi dự đoán ở r = 14, 12 lượt bấm. Còn mấy chỗ: dòng "1–2" gộp hai bước; dòng 7–13 viết theo dạng ký hiệu mà không nói vì sao khuôn đúng; không đánh dấu lần "tạo lại, mất phần cũ" nào (ví dụ d ở r = 8, mất 1/8). |
| Cài đặt (điểm cần lưu ý) | **Không có** | Thiếu cả bước. Mạch 2 và mạch 4 đều có trang này (s02-07, s04-07). |
| Đánh giá: bất biến và cách giữ | s05-06 | Thiếu cách giữ ở bước xóa (điểm giữ thành 0 ≤ D). Thiếu bất biến thứ hai: "sau mỗi lượt, mọi điểm giữ ≥ θ". Chặn Λ cần bất biến này. |
| Đánh giá: thời gian, bộ nhớ | O(Λ) ở s05-04; Λ < 1/(cθ) ở s05-06 | Hai mảnh không được ghép lại. Bộ nhớ không tính ra con số, không quay lại 26,6 GB. |
| Tốt nhất, xấu nhất, trung bình | **Không có** | Tốt nhất: dòng chỉ một phần tử, Λ = 1. Xấu nhất: Λ < 1/(cθ). Trung bình: phụ thuộc phân bố; nên nói một câu. |
| Cải tiến (vòng rút gọn) | **Không có** | Ứng viên tự nhiên là nhân lười (hệ số chung), đưa O(Λ) về O(log Λ) khấu hao. Xem đề xuất bên dưới. |
| Bài tập cuối mạch | s05-07 | Đạt. Kiểm được trường hợp biên "điểm bằng θ thì giữ". Nhưng chưa kiểm hệ quả quan trọng nhất (sót). |
| Thuật toán phụ: ý tưởng, mã giả, độ phức tạp | s05-02 | Có ý tưởng và truy hồi (một dòng, coi như mã giả). Thiếu câu độ phức tạp "một số thực, O(1) mỗi lượt", vốn là lý do nó thắng DGIM. |
| Hiện dần theo lượt bấm | Chỉ s05-05 | s05-01 (các hàng cân), s05-03 (hàng tuổi rồi hàng D₁₅) và s05-06 (từng vế của chuỗi bất đẳng thức) hiện ra một lần. |

---

## Góp ý theo từng trang

- **lec09-s05-00.** Câu dẫn "Lượt mua cũ nhẹ dần; chỉ giữ ít điểm, bất kể số sản phẩm" tốt, nói đúng hai ý của mạch. Giữ nguyên.
- **lec09-s05-01.** Xem mục Cần sửa, ý 1. Hình cột A/B dễ đọc. Đề xuất thêm:
  - ba hàng cân hiện dần: cửa sổ 1 tuần, cửa sổ 10 tuần, 0,9^i;
  - chú thích trục "nghìn vé";
  - câu chốt: "Muốn có cửa sổ 10 tuần mà không phải nhớ tuần nào rời đi."

  Khi đó hình 0,9^i theo tuổi 0…30 ở s05-02 trùng vai trò với hàng 0,9^i ở đây. Xem đề xuất gộp ở phần ngân sách trang.
- **lec09-s05-02.** Thêm một dòng chứng minh truy hồi: "tách số hạng i = 0 ra; mỗi số hạng còn lại có thêm một thừa số (1 − c)". Ghi "10(1 − 0,9^r) = tổng cấp số nhân 1 + 0,9 + … + 0,9^{r−1}". Ghi chú cho cột 0,35 được tô: "rời cửa sổ 10 mà vẫn nặng 0,35". Thêm câu độ phức tạp của thuật toán phụ: "một số, O(1) mỗi lượt".
- **lec09-s05-03.** Xem mục Cần sửa, ý 3. Thêm hiện dần: dòng có đánh số → hàng tuổi → hàng điểm → khung a, b. Nên đổi tên trang để nói rõ đây là trang **bài toán** và đưa Đầu vào/Đầu ra của bài toán về đây.
- **lec09-s05-04.** Dòng ý tưởng nên nói đủ hai vế: "Tổng < 1/c nên chỉ < 1/(cθ) điểm đạt θ: giữ đúng những điểm đó. Giá phải trả: điểm bị xóa rồi tạo lại thì mất phần cũ, điểm giữ thấp hơn thật." Sửa chú thích "(mới)". Thêm hàm TRUY-VẤN có tên cho nhất quán với các mạch trước.
- **lec09-s05-05.**
  - Phần lời giải ở góc phải trên bị ngắt dòng xấu ("1 <" rồi xuống dòng "1,032"). Dòng r = 15 sát chân trang.
  - Tách dòng "1–2" thành hai dòng hoặc ghi rõ "hai bước".
  - Ghi chú dòng 7–13: "không lặp trong ba lượt liền, nên chỉ hai điểm mới nhất sống".
  - Tô một ô "tạo lại" (d ở r = 8: giữ 1, thật 1 + 1/8) để thấy tận mắt "mất phần cũ".
  - Thêm một câu cảnh báo: với c = 1/2, cửa sổ tương đương chỉ dài 1/c = 2, nên chỉ phần tử lặp sát nhau mới tích lũy được điểm (a ở r = 13, 14 cho 3/2). Thiếu câu này, sinh viên dễ kết luận thuật toán chỉ là "giữ hai phần tử cuối".
  - Câu cuối "a: 3/4 < 0,768" nên ghi rõ phần mất: 0,768 − 0,75 ≈ 0,018. Đó là phần góp của các lượt a ở vị trí 1, 6, 9, đã bị xóa.
- **lec09-s05-06.**
  - Thêm cách giữ ở bước xóa và bất biến "mọi điểm giữ ≥ θ".
  - Dưới vế "< 1/c" ghi nhãn (3): "mỗi vị trí góp cho một phần tử, cấp số nhân".
  - Thêm (c) hệ quả "không báo nhầm, có thể sót".
  - Thêm dòng chi phí đã nêu ở mục Cần sửa, ý 4, cùng tốt nhất và xấu nhất.
  - Nửa dưới trang đang trống, đủ chỗ cho hình "thanh tổng" mô tả bên dưới.
- **lec09-s05-07.** Giữ phần hiện có. Thêm phần (b) là phản ví dụ u, x, u, x (c = 1/2, θ = 5/8), đáp số một dòng: "giữ {x: 1}; D₄(u) = 5/8 = θ: u phổ biến nhưng bị sót".

---

## Hình đề xuất (mô tả bằng lời)

1. **Hình "dòng thành điểm"** (cho trang s05-02 và s05-03 sau khi gộp). Hàng trên: 15 ô a b c b d a c d a b d c a a b, ghi vị trí 1…15 và tuổi 14…0. Dưới mỗi ô là một cột cao (1/2)^tuổi, tô màu theo phần tử (bốn màu cho a, b, c, d). Bên phải, bốn cột chồng gom các cột cùng màu: a 0,768, b 1,032, c 0,129, d 0,071, có vạch nét đứt θ = 1/2. a và b vượt vạch nên viền đậm. Dưới cùng là một thanh tổng dài 2(1 − 2⁻¹⁵), đặt cạnh mốc 1/c = 2. Hiện dần: các cột trọng số → gom theo màu → vạch θ → thanh tổng. Một hình làm được ba việc: định nghĩa điểm, cho thấy "mỗi vị trí góp cho đúng một phần tử", và cho thấy tổng < 1/c.
2. **Hình "một lượt cập nhật"** (đặt ở s05-04 hoặc s05-05). Ba khung liền nhau cho lượt r = 14: trước (c: 1/2, a: 1) → sau khi nhân (1/4, 1/2) → sau khi cộng (c: 1/4, a: 3/2) → sau khi xóa (vạch θ = 1/2 nét đứt; cột 1/4 dưới vạch gạch chéo rồi biến mất). Tổng kết lec09-s06-04 đã có một hình gần giống, nên hình này cần xuất hiện ngay trong mạch 5, không để đến tổng kết sinh viên mới thấy lần đầu.
3. **Hình "chặn số điểm"** (s05-06). Một đoạn thẳng dài 1/c = 2 chia thành các đoạn con, mỗi đoạn là điểm thật của một phần tử. Đoạn của các phần tử được giữ (≥ θ) tô đậm, còn lại nhạt. Thước chia vạch mỗi θ = 1/2 cho thấy đoạn dài 2 chỉ chứa được dưới 4 đoạn con dài từ 1/2 trở lên. Hình này là phép chứng minh (b) bằng mắt.

---

## Cấu trúc đề xuất và ngân sách trang (NT-DSFA-16)

Theo cách đếm của tôi trên `cac-mach-khac.md`, phần giảng (mạch 1–6) đang có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang, chạm trần**. Vì vậy mọi trang thêm phải được bù ngay trong mạch 5. Đề xuất giữ nguyên 8 trang:

| # | Trang | Nội dung | Thay đổi |
|---|---|---|---|
| 1 | s05-00 | Tiêu đề | Giữ |
| 2 | s05-01 | Bài toán và ví dụ A/B: so cửa sổ 10 tuần với 0,9^i, nêu nguồn 26,6 GB | Sửa. Hàng 0,9^i ở đây thay cho hình 0,9^i theo tuổi 0…30 của s05-02 |
| 3 | **s05-02 + s05-03 gộp** | Định nghĩa (1 − c)^i, truy hồi kèm một dòng chứng minh, điểm, phần tử phổ biến, Đầu vào/Đầu ra của bài toán, hình "dòng thành điểm", tính chất < 1/c và < 1/(cθ) | **Gộp hai trang thành một.** Hình 0,9^i theo tuổi 0…30 của s05-02 bị **bỏ**, vai trò chuyển sang s05-01. Bảng D₁₅ chuyển thành hình |
| 4 | s05-04 | Ý tưởng đủ hai vế, mã giả (thêm TRUY-VẤN, sửa "(mới)") | Sửa nhẹ |
| 5 | s05-05 | Chạy tay | Sửa nhẹ, thêm hình "một lượt cập nhật" thay cho phần chữ lời giải đang ngắt dòng |
| 6 | **Mới: "Cài đặt: điểm cần lưu ý"** | (i) θ < 1 nên phần tử vừa cộng luôn qua được bước xóa. (ii) **Nhân lười**: giữ hệ số chung s = (1 − c)^r và lưu e[u] = điểm/s; nhân suy giảm chỉ còn cập nhật s; cộng điểm thành e[u] += 1/s; xóa dưới ngưỡng bằng đống nhỏ nhất theo e, mỗi điểm bị lấy ra một lần, O(log Λ) khấu hao. (iii) 1/s tăng theo hàm mũ nên phải chuẩn hóa lại định kỳ; với c = 10⁻⁶ cần chú ý sai số làm tròn. Không có đoạn mã. | **Thêm**, bù bằng trang gộp ở dòng 3 |
| 7 | s05-06 | Hai bất biến và cách giữ (có bước xóa), chặn Λ, thời gian (O(1/(cθ)) nếu nhân thẳng, O(log Λ) khấu hao nếu nhân lười), bộ nhớ (~32 MB so với 26,6 GB), tốt nhất và xấu nhất, hệ quả "có thể sót", hình "chặn số điểm" | Sửa |
| 8 | s05-07 | Bài tập θ = 1/4, thêm (b) phản ví dụ sót | Sửa |

Nhân lười được trình bày như một **điểm cài đặt**, nên không cần thêm trang "cải tiến" riêng. Nếu tác giả muốn đi đủ vòng rút gọn (ý tưởng, mã giả, độ phức tạp), trang đó phải bù bằng cách đưa phần (b) của bài tập lên s05-06 và rút s05-07 thành một bảng lời giải duy nhất. Tôi khuyên không làm vậy: mạch đã chạm trần, và nhân lười đặt ở trang cài đặt là đủ.

Ngoài mạch 5, chỉ cần **thêm một dòng vào bảng lec09-s01-13**, tức ứng dụng của bài toán phần tử phổ biến, và một dòng đặc tả bài toán này ở mạch 1. Không thêm trang nào.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |
