# Nhận xét của Claude CLI (thay Codex): mạch 5 "Cửa sổ suy giảm mũ và phần tử phổ biến", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html` tại `38d9d3b` cộng thay đổi chưa commit; 8 trang (lec09-s05-00, lec09-s05-01, lec09-s05-02, lec09-s05-03, lec09-s05-04, lec09-s05-05, lec09-s05-06, lec09-s05-07).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Cửa sổ suy giảm mũ và phần tử phổ biến" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-09-dong-du-lieu-dem-momen-va-cua-so.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sửa: Mạch 5, "Cửa sổ suy giảm mũ và phần tử phổ biến" (lec09-s05-00 → lec09-s05-07)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–4 và chỉ đọc mặt 8 trang chiếu.)*

### 1. Ý đồ của phần này

Có 10⁸ sản phẩm và cần biết sản phẩm nào đang được mua nhiều. Nếu mỗi sản phẩm dùng một DGIM như mạch 4 thì tốn tới 26,6 GB, và cửa sổ còn cắt cứng ở biên: tuần −9 nặng 1, tuần −10 nặng 0. Phần này thay cửa sổ cắt bằng trọng số giảm dần theo tuổi. Khi đó mỗi dòng chỉ cần một số, cập nhật trong một bước. Tiếp theo, mỗi phần tử có một "điểm", và chỉ giữ điểm của những phần tử đạt ngưỡng θ. Vì tổng mọi điểm nhỏ hơn 1/c nên bảng có ít hơn 1/(cθ) điểm, dù có bao nhiêu sản phẩm. Trình tự đi qua: động cơ → định nghĩa → điểm và bài toán → thuật toán → chạy tay → định lý → bài tập.

Những chỗ tôi không kể lại được:
- **Không rút ra được từ trang chiếu (lec09-s05-01):** vì sao biên cứng là **xấu**. Trang ghi "tuần −9 nặng 1, tuần −10 nặng 0", nhưng tuần −10 không có trong hình. Trang cũng không nói hậu quả: điểm tụt đột ngột khi một tuần rời khung, và phải nhớ cái gì rời đi (đó chính là lý do DGIM cần thùng). Trên hình, cửa sổ 10 tuần và trọng số 0,9^i cho **cùng** kết luận (A thắng), nên tôi không thấy suy giảm hơn ở đâu. Lợi ích "cập nhật O(1)" chỉ xuất hiện ở trang sau.
- **Không rút ra được từ trang chiếu (lec09-s05-01):** 266 byte lấy từ đâu. Tôi đoán là 2 130 bit của DGIM (lec09-s04-00), nhưng con số đó ứng với N = 10⁹, mà ở đây cửa sổ tính theo tuần. Tôi không biết 10 tuần ứng với bao nhiêu lượt.
- **Không rút ra được từ trang chiếu (lec09-s05-01 → lec09-s05-02):** tuổi tính theo tuần (s05-01) hay theo lượt (s05-02 trở đi).
- **Không rút ra được từ trang chiếu (cả mạch):** cuối cùng bài toán 10⁸ sản phẩm tốn bao nhiêu bộ nhớ. Ở bài toán đó, c và θ không được chọn lần nào, nên không thể đặt số nào cạnh 26,6 GB.

### 2. Các phương pháp và thuật toán

**(a) Một DGIM cho mỗi sản phẩm (lec09-s05-01).** Mỗi sản phẩm là một dòng bit, mỗi dòng đếm bằng DGIM. Bị loại vì tốn 26,6 GB và có biên cứng. Các bước chạy tôi kể lại được nhờ mạch 4.

**(b) Ba cách cân trên hình A/B (lec09-s05-01).** Cửa sổ 1 tuần thì B thắng (1 < 2). Cửa sổ 10 tuần thì A thắng (10 > 2). Trọng số 0,9^i thì A cũng thắng (6,51 > 2). Từ hình, tôi kể được rằng độ dài cửa sổ quyết định đáp án, và 0,9^i "giống" một cửa sổ 10 tuần.

**(c) Cửa sổ suy giảm mũ (lec09-s05-02).**
- Ý tưởng: mỗi lượt cũ nhẹ đi một hệ số (1 − c) sau mỗi lượt mới, không bao giờ bị cắt hẳn.
- Các bước: khi phần tử mới đến, nhân tổng đang giữ với (1 − c), vì mọi lượt cũ già thêm một tuổi; sau đó cộng giá trị mới (tuổi 0) vào.
- Vì sao giải được vấn đề: mỗi dòng chỉ cần một số, cập nhật O(1), không phải nhớ cái gì rời cửa sổ.
- Khác DGIM ở đâu: không có thùng, không có biên. Hình cho thấy tuổi 10 (vừa ra ngoài cửa sổ dài 10) vẫn nặng 0,35.
- Trang này giờ kể lại được trọn vẹn.

**(d) Bước trung gian "giữ một điểm suy giảm cho mọi sản phẩm".** **Không rút ra được từ trang chiếu (lec09-s05-02 → lec09-s05-04).** Sau s05-02, câu hỏi tự nhiên của tôi là: "Vậy giữ 10⁸ số, mỗi sản phẩm một số, là xong?" Không trang nào trả lời rằng cách đó vẫn tốn 10⁸ số (cỡ 800 MB) và 10⁸ phép nhân mỗi lượt. Vì thiếu bước này, tôi không thấy ngưỡng θ cần thiết ở chỗ nào.

**(e) Thuật toán phần tử phổ biến (lec09-s05-04, lec09-s05-05).**
- Ý tưởng: chỉ giữ điểm của những phần tử đạt θ.
- Các bước của mỗi lượt:
  1. nhân mọi điểm đang giữ với (1 − c);
  2. cộng 1 vào điểm của phần tử vừa đến, hoặc tạo điểm bằng 1 nếu nó chưa có trong bảng;
  3. xóa mọi điểm dưới θ.

  Khi có truy vấn thì trả bảng điểm.
- Vì sao giải được vấn đề: tổng mọi điểm nhỏ hơn 1/c, nên số điểm ≥ θ ít hơn 1/(cθ).
- Khác (c) ở đâu: có bước xóa. Cái giá là phần tử bị xóa rồi tạo lại thì mất phần điểm cũ, nên điểm giữ thấp hơn điểm thật, và "có thể sót".
- Bảng chạy tay ở s05-05 tôi theo được từng ô. Hai ý hiện ra rõ: ô "xóa" được tô viền, và r = 14 cho 1·½ + 1 = 3/2.
- **Không rút ra được từ trang chiếu (lec09-s05-04, lec09-s05-05, lec09-s05-06):** "sót" trông như thế nào. Trong ví dụ, a và b đều được giữ. Ngoài ra không trang nào nói phần tử được báo có chắc là phổ biến thật không.
- **Không rút ra được từ trang chiếu (lec09-s05-05):** "Điểm thật: 0,768, 1,032" so với cái gì. Phải tự dò xuống dòng r = 15 (a: 3/4, b: 1) mới thấy a mất khoảng 0,018. Trang không nói phần mất đó đến từ các lượt a đã bị xóa.
- **Không rút ra được từ trang chiếu (lec09-s05-05):** vì sao dòng 7–13 chạy đúng một khuôn. Phải tự kiểm rằng ba phần tử liền nhau luôn khác nhau.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| 266 byte → 26,6 GB (s05-01) | 10⁸ sản phẩm nhân một DGIM. | Nguồn 266 byte và N. Thực ra 2 130 bit = 266,25 byte, nên "≤ 266 byte" sai ở chữ số làm tròn. |
| A: 1 + 0,9 + … + 0,9⁹ ≈ 6,51 (s05-01) | Mười tuần, mỗi tuần 1, nhân trọng số giảm dần. | Đủ. |
| (1 − c)^i (s05-02) | Trọng số của lượt có tuổi i. | Không nói 1/c là "độ dài cửa sổ tương đương". Hình ghi "cửa sổ 10", công thức ghi "< 10", nhưng chữ "= 1/c" chỉ xuất hiện ở s05-03. |
| D_r = Σ … = (1 − c)D_{r−1} + x_r (s05-02) | (1): tổng cũ, mọi tuổi tăng 1 nên mọi số hạng nhân thêm (1 − c). (2): phần tử mới, tuổi 0, trọng số 1. | Đủ. Nhãn "(1) mọi tuổi tăng 1 · (2) tuổi 0" đã là một chứng minh bằng lời. |
| D_r = 10(1 − 0,9^r) < 10 (s05-02) | Tổng cấp số nhân khi mọi lượt đều bằng 1, luôn dưới 10. | Đủ. |
| D_r(u); phổ biến khi điểm ≥ θ (s05-03) | Điểm của u là tổng trọng số các lượt mang u. | Đủ. Tôi kiểm lại hàng tuổi và bốn điểm 0,768, 1,032, 0,129, 0,071 đều đúng. |
| Σ_u D_15(u) = 2(1 − 2⁻¹⁵) < 2 = 1/c (s05-03) | Cộng bốn điểm được tổng hơi dưới 2. | **Không rút ra được từ trang chiếu (lec09-s05-03):** vì sao điều này đúng **với mọi dòng**. Ý "mỗi lượt góp cho đúng một phần tử, nên tổng các điểm bằng D_r của dòng toàn 1 ở s05-02" không có trên trang. Tôi chỉ nhận ra được nếu tự so hai công thức. |
| O(Λ), Λ < 1/(cθ) (s05-04) | Mỗi lượt nhân mọi điểm đang giữ. | Không có con số nào cho 10⁸ sản phẩm, nên không so được với 26,6 GB. |
| D̂ ≤ D; giữ < 1/(cθ) (s05-06) | Nhân và cộng giống hệt truy hồi; tạo mới bằng 1, mà điểm thật có ít nhất 1 từ lượt vừa đến; xóa không đụng điểm khác. | Hệ quả quan trọng nhất của (a) không được viết: D̂ ≥ θ kéo theo D ≥ θ, tức **không báo nhầm**. |
| Λθ ≤ Σ D̂ ≤ Σ D < 1/c (s05-06) | (1): Λ điểm, mỗi điểm ≥ θ. (2): cộng thêm cả điểm không giữ thì tổng chỉ lớn hơn. | Bước cuối "< 1/c" không có nhãn, lại vướng đúng chỗ thiếu ở s05-03. |
| "cận 4, chạy tay giữ 2" (s05-06); "3 điểm, dưới 8" (s05-07) | Cận được đối chiếu với số liệu chạy tay. | Đủ. Đây là điểm mới tốt. |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| s05-01: thêm hàng "cửa sổ 10 tuần", cho ba hàng cân | **Đã làm** | Tốt. Ba hàng 1 tuần / 10 tuần / 0,9^i đọc rất nhanh. Phản bác "so sánh không công bằng" không còn. |
| s05-01: câu chốt "cùng kết luận với cửa sổ 10 tuần, nhưng mỗi sản phẩm một số, không phải nhớ cái gì rời đi" | Làm một nửa | Câu "Biên cứng: tuần −9 nặng 1, tuần −10 nặng 0" mới chỉ **mô tả** biên, chưa nói biên hại ở đâu. Tuần −10 lại không có trên hình. |
| s05-01: nêu nguồn 26,6 GB | Làm một nửa | Có "≤ 266 byte" nhưng chưa nói 2 130 bit, N = 10⁹ (lec09-s04-09). "≤ 266" nên sửa thành "≈ 266". |
| s05-01: chú thích trục; đơn vị tuổi (tuần hay lượt) | Chú thích trục: có. Đơn vị tuổi: **chưa** | "nghìn vé" lại lệch với "sản phẩm, lượt mua" ở câu hỏi và s05-00. |
| s05-01: hiện dần ba hàng cân | **Chưa** | |
| s05-02: chứng minh truy hồi | **Đã làm**, theo cách khác | Nhãn "(1) mọi tuổi tăng 1 · (2) tuổi 0" gọn và đúng ý, tốt hơn một dòng đại số. |
| s05-02: ghi rõ tổng cấp số nhân | **Đã làm** | Tốt. |
| s05-02: ghi chú cột 0,35 | **Đã làm** | Tốt ("ngoài cửa sổ vẫn nặng"). |
| s05-02: độ phức tạp của thuật toán phụ | **Đã làm** | Tốt ("Cập nhật O(1), không cắt"). |
| s05-03: tổng < 1/c, không còn hiện thành 2,000 | **Đã làm** | Tốt. |
| s05-03: câu chốt "b đứng đầu" | Làm một nửa | Có "b đứng đầu dù f_a > f_b" nhưng thiếu lý do: b có lượt ở tuổi 0. |
| s05-03: đánh số vị trí; hiện dần; Đầu vào/Đầu ra **của bài toán** | **Chưa** | Tiêu đề đã có chữ "bài toán", nhưng đặc tả vẫn chưa có. |
| s05-04: ý tưởng đủ hai vế, có "sót" | Làm một nửa | Đã có "có thể sót". Vẫn thiếu mắt xích "< 1/(cθ) điểm đạt θ" và lý do không giữ cho mọi sản phẩm. |
| s05-04: đổi chú thích "(mới)" | **Đã làm** | Đúng câu đề xuất ("bước thêm, ngoài truy hồi"). |
| s05-04: hàm TRUY-VẤN, KHỞI-TẠO có tên | **Chưa** | Vẫn lệch với FM (s02-05) và Count-Min (s03-13). |
| s05-05: sửa ngắt dòng ở lời giải | **Đã làm** | Tốt. |
| s05-05: tách dòng "1–2"; chú thích dòng 7–13; tô một ô "tạo lại" | "1–2" thêm chữ "rồi", hai ý kia **chưa** | Thay vào đó, ô "xóa" được tô viền. Cách này hữu ích, nhưng chưa cho thấy "mất phần cũ". |
| s05-05: ghi rõ phần mất 0,768 − 0,75 | **Lùi lại** | Giờ chỉ còn "Điểm thật: 0,768, 1,032", không có điểm giữ đặt cạnh. |
| s05-05: cảnh báo c = 1/2 chỉ tương đương cửa sổ 2 lượt | **Chưa** | |
| s05-06: thêm bước xóa vào cách giữ bất biến; bất biến "mọi điểm ≥ θ" | Làm một nửa | Có "xóa không đổi điểm khác" và nhãn (1) "sau xóa, mỗi điểm ≥ θ". |
| s05-06: thêm (c) hệ quả; nhãn cho "< 1/c"; chi phí; tốt nhất, xấu nhất; hình "chặn" | **Chưa** | Nửa dưới trang vẫn trống. |
| s05-06: đối chiếu cận với chạy tay | Mới, ngoài đề xuất | Tốt ("cận 4, chạy tay giữ 2"). |
| s05-07: phần (b) phản ví dụ "sót" | **Chưa** | Có tô viền hai ô "điểm bằng θ". |
| Trang "Cài đặt"; cải tiến "nhân lười" | **Chưa** | |
| Ba hình đề xuất | **Chưa** | |
| Mạch 1: dòng ứng dụng và đặc tả bài toán phần tử phổ biến | **Chưa** | s01-13 vẫn chỉ có "nhân Linux". |

**Tóm lại:** các sửa nhỏ trên chữ và công thức làm tốt, có chỗ hay hơn đề xuất (nhãn truy hồi, "cận 4, giữ 2"). Các thay đổi về **cấu trúc** chưa làm: hệ quả "sót", chi phí khép lại với 26,6 GB, trang cài đặt, hiện dần, hình mới. Vì vậy các lỗ hổng lớn ở mục Kể lại vẫn còn.

---

## Cần sửa trước hết

1. **"Có thể sót" chỉ là chữ: với tham số của mạch, sót không thể xảy ra (s05-04, s05-05, s05-07).**
   - Với c = 1/2 và θ = 2^{−k} (θ = 1/2 ở ví dụ, θ = 1/4 ở bài tập), phần tử bị xóa khi lần xuất hiện cuối của nó đã ở tuổi j ≥ k + 1. Lúc đó điểm thật nhỏ hơn 2^{1−j} ≤ θ. Nghĩa là **không bao giờ sót**. Sinh viên đọc mạch sẽ tin "mất phần cũ là vô hại".
   - Đề xuất: thay bài tập s05-07 bằng (hoặc thêm phần (b)) phản ví dụ c = 1/2, θ = 5/8, dòng u, x, u, x. Bảng giữ lần lượt {u}, {x}, {u}, {x}. Điểm thật D₄(u) = 1/2 + 1/8 = 5/8 = θ, nên u phổ biến mà không có trong bảng.
   - Kèm một câu: "θ không là lũy thừa của 1/2 mới thấy sót".
2. **Định lý thiếu hệ quả quan trọng nhất (s05-06).** Thêm dòng "(c) Hệ quả: D̂ ≥ θ ⇒ D ≥ θ: phần tử được báo đều phổ biến; ngược lại có thể sót." Dòng này rút thẳng từ (a) và trả lời đúng câu hỏi ở s05-01. Tổng kết s06-03 đã ghi "có thể sót", nên mạch 5 phải có trước.
3. **Thiếu mắt xích "giữ điểm cho mọi sản phẩm" (s05-04, dòng ý tưởng).** Viết lại dòng ý tưởng thành: "Giữ điểm cho mọi sản phẩm: 10⁸ số, 10⁸ phép nhân mỗi lượt. Tổng < 1/c nên dưới 1/(cθ) điểm đạt θ: chỉ giữ những điểm đó. Giá phải trả: xóa rồi tạo lại mất phần cũ, có thể sót."
4. **Chi phí chưa quay về động cơ, và phải nói thẳng khi nào có lợi (s05-04, s05-06).**
   - Nếu sinh viên tự ghép số của mạch (DGIM với N = 10⁹ lượt, tức c ≈ 10⁻⁹, θ < 1), cận 1/(cθ) > 10⁹, **lớn hơn** 10⁸ sản phẩm. Khi đó "bất kể số sản phẩm" ở s05-00 đúng về hình thức nhưng không có lợi trong trường hợp xấu nhất.
   - Đề xuất một dòng trên s05-06 (phần đang trống): "c = 10⁻⁶ (cửa sổ tương đương 10⁶ lượt), θ = 1/2: dưới 2·10⁶ cặp, khoảng 32 MB. So với 10⁸ DGIM cùng N = 10⁶ (1 020 bit mỗi DGIM): 12,8 GB. Lợi khi 1/(cθ) ≪ số sản phẩm; thực tế Λ còn nhỏ hơn nhiều vì lượt mua dồn vào ít sản phẩm."
   - Thêm "thời gian O(1/(cθ)) mỗi lượt; tốt nhất Λ = 1 (dòng một phần tử)".
5. **Hai ví dụ có vẻ kéo theo hai chiều ngược nhau (s05-01, s05-03).** Ở s05-01, suy giảm chọn A đều đặn thay vì B tăng vọt. Ở s05-03, suy giảm chọn b vừa mua thay vì a mua nhiều. Sinh viên sẽ hỏi: "suy giảm ưu tiên số lần hay độ gần?" Thêm một câu ở s05-03: "c quyết định: c = 0,1 nhớ khoảng 10 lượt nên đều đặn thắng (A, s05-01); c = 1/2 chỉ nhớ khoảng 2 lượt nên lượt ở tuổi 0 của b (góp 1) thắng 5 lượt của a." Câu này cũng giải thích vì sao bảng chạy tay ở s05-05 gần như chỉ giữ hai phần tử cuối.
6. **Vì sao tổng mọi điểm < 1/c với mọi dòng (s05-03, s05-06).** Thêm một dòng ở s05-03: "Mỗi lượt mang đúng một phần tử, nên Σ_u D_r(u) bằng D_r của dòng toàn 1 ở s05-02, nhỏ hơn 1/c." Ở s05-06, đặt nhãn (3) dưới vế "< 1/c" và trỏ về dòng này.

---

## Đối chiếu trình tự NT-DSFA-14

Thuật toán chính là **phần tử phổ biến**, phải đi đủ vòng. Thuật toán phụ là **truy hồi suy giảm** cho một dòng, đi vòng rút gọn.

| Bước chuẩn | Hiện ở đâu | Lệch |
|---|---|---|
| Bài toán | Câu hỏi ở s05-01, định nghĩa ở s05-03, Đầu vào/Đầu ra ở s05-04 | Không có đặc tả bài toán (đầu vào, đầu ra, bảo đảm "không báo nhầm, được sót"). Đầu ra ở s05-04 là đầu ra của **thuật toán** (điểm giữ). Định nghĩa bài toán (s05-03) đứng **sau** công cụ (s05-02). Thứ tự này chấp nhận được nếu s05-02 được coi là "tính chất", nhưng nên nói rõ. |
| Ví dụ | s05-01 (A/B), s05-03 (bảng D₁₅) | Đạt. Hai ví dụ chưa được nối với nhau (xem Cần sửa, ý 5). |
| Ứng dụng (một lần, ở mạch 1) | s01-13 chỉ có "nhân Linux: suy giảm theo tuổi" | Bài toán phần tử phổ biến không có đặc tả ở mạch 1 (s01-08, s01-11) và không có dòng ứng dụng. Nên thêm một dòng vào bảng s01-13, không thêm trang. Mạch 5 không lặp lại trang ứng dụng: đúng quy tắc. |
| Tính chất (có chứng minh) | s05-02 (truy hồi, có lời giải thích), s05-03 (tổng < 1/c, chỉ trên ví dụ) | Tính chất "tổng < 1/c với mọi dòng" thiếu lý do (Cần sửa, ý 6). |
| Ý tưởng | Dòng đầu s05-04 | Gộp vào trang mã giả và thiếu mắt xích (Cần sửa, ý 3). |
| Mã giả, hàm con có tên | s05-04 | Ba hàm con tốt. Khởi tạo và truy vấn chưa có tên. "trả điểm" nên là TRUY-VẤN-PHỔ-BIẾN(): trả mọi u trong bảng (đều ≥ θ). |
| Chạy tay ngay sau, hiện dần | s05-05 | Đạt: 12 lượt bấm, có câu dự đoán. Còn thiếu: ô "tạo lại", phần mất, chú thích khuôn 7–13. Câu hỏi về r = 14 hiện từ đầu, trước khi chạy tới r = 3, nên cho hiện ở bấm 9. |
| Cài đặt | **Không có** | Mạch 2 có s02-07, mạch 4 có s04-07. Các điểm cần nêu: θ < 1 nên phần tử vừa cộng luôn sống qua bước xóa; nhân lười bằng một hệ số chung; chuẩn hóa định kỳ vì 1/(1 − c)^r tăng theo hàm mũ. |
| Đánh giá: bất biến và cách giữ | s05-06 | Gần đạt. Thiếu hệ quả (c). |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | Chỉ có O(Λ) ở s05-04 | Thiếu (Cần sửa, ý 4). |
| Cải tiến (vòng rút gọn) | **Không có** | Nhân lười đưa O(Λ) về O(log Λ) khấu hao. Vì ngân sách trang, có thể đặt nó như một điểm cài đặt (xem mục Ngân sách trang). |
| Bài tập cuối mạch | s05-07 | Có. Nhưng gần trùng ví dụ: cùng c, cùng đầu dòng a b c b d, nên ít giá trị thêm. Nên đổi thành bài "sót" (Cần sửa, ý 1). |
| Thuật toán phụ: ý tưởng, mã giả, độ phức tạp | s05-02 | Đạt: ý tưởng, truy hồi một dòng, O(1). |
| Hiện dần theo lượt bấm | Chỉ s05-05 | s05-01, s05-03, s05-06 hiện ra một lần. |

---

## Góp ý theo từng trang

- **lec09-s05-00.** Giữ nguyên.
- **lec09-s05-01.**
  - Kéo trục về tuần −12, vẽ A ở cả ba tuần −10, −11, −12. Khung "cửa sổ 10 tuần" dừng ở −9 với nhãn "cắt" và hai trọng số 1 | 0. Hàng 0,9^i tiếp tục sang trái bằng ba cột nhạt 0,35 · 0,31 · 0,28. Câu "tuần −10 nặng 0" khi đó có hình để chỉ vào.
  - Đổi câu cuối thành: "Biên cứng: tuần −9 nặng 1, tuần −10 nặng 0 → phải nhớ tuần nào rời đi (thùng DGIM). Suy giảm: cùng kết luận như cửa sổ 10 tuần, chỉ một số."
  - Sửa "≤ 266 byte" thành "2 130 bit ≈ 266 byte, N = 10⁹ (s04-09)".
  - Thống nhất "vé" với "lượt mua".
  - Thêm chú thích "gộp theo tuần để vẽ; từ trang sau tuổi tính theo lượt".
  - Ba hàng cân hiện dần theo ba lượt bấm.
- **lec09-s05-02.** Trang tốt nhất của mạch.
  - Nhãn "tổng gần 10" nên tách thành hai: "cửa sổ: tổng 10 · suy giảm: tổng 9,62 < 1/c".
  - Công thức cuối nên kết thúc bằng "< 10 = 1/c".
- **lec09-s05-03.**
  - Đánh số vị trí 1…15 dưới dòng, hoặc ghi tuổi 14…0.
  - Thêm câu về vai trò của c (Cần sửa, ý 5) và câu "mỗi lượt góp cho đúng một phần tử" (Cần sửa, ý 6).
  - Hiện dần: dòng → hàng tuổi → hàng điểm → khung a, b → tổng.
- **lec09-s05-04.**
  - Sửa dòng ý tưởng (Cần sửa, ý 3).
  - Đặt tên hàm truy vấn.
  - Ghép dòng chi phí thành "O(Λ) ⊂ O(1/(cθ)) mỗi lượt".
- **lec09-s05-05.**
  - Đưa câu hỏi r = 14 về lượt bấm 9.
  - Ở r = 8 (d được tạo lại), ghi chú nhỏ "d: giữ 1, thật 1 + 1/8".
  - Ghi chú dòng 7–13: "ba lượt liền khác nhau → chỉ hai điểm mới nhất sống".
  - Đổi câu cuối thành "Giữ 3/4, 1 · thật 0,768, 1,032: a mất 0,018 từ các lượt 1, 6, 9 đã bị xóa".
- **lec09-s05-06.**
  - Thêm (c) "không báo nhầm, có thể sót".
  - Đặt nhãn (3) cho vế "< 1/c".
  - Thêm dòng chi phí có con số (Cần sửa, ý 4).
  - Hiện chuỗi bất đẳng thức từng vế.
  - Nửa dưới trang đủ chỗ cho tất cả các mục trên.
- **lec09-s05-07.** Thay bằng bài "sót" (Cần sửa, ý 1). Nếu giữ bài θ = 1/4 thì đưa nó thành phần (a) ngắn, một dòng đáp số, và thêm phần (b) "sót".

---

## Hình đề xuất (mô tả bằng lời)

1. **"Một lượt cập nhật"** (s05-05, ngay trên hoặc cạnh dòng r = 14).
   - Bốn khung cột liền nhau, chung một vạch θ = 1/2 nét đứt:
     - trước: c 1/2, a 1;
     - nhân: c 1/4, a 1/2 (mũi tên "× ½" trên mỗi cột);
     - cộng: a thêm một khối cao 1 xếp chồng lên, thành 3/2;
     - xóa: cột c 1/4 dưới vạch bị gạch chéo rồi mờ đi.
   - Ba khung ứng với ba hàm con NHÂN-SUY-GIẢM, CỘNG-ĐIỂM, XÓA-DƯỚI-NGƯỠNG, ghi đúng tên hàm dưới mỗi khung.
   - Tổng kết s06-03 đã có một hình gần giống, nên hình phải xuất hiện lần đầu ở đây.
2. **"Sót"** (s05-07, phần lời giải).
   - Bốn hàng thời gian r = 1…4, dòng u x u x.
   - Mỗi hàng có hai cột: điểm giữ (đặc) và điểm thật (viền), vạch θ = 5/8.
   - Ở r = 4: cột thật của u chạm đúng vạch 5/8, còn cột giữ của u đã biến mất từ r = 4 (bị xóa). Chú thích: "phổ biến nhưng không có trong bảng".
3. **"Chặn số điểm"** (s05-06).
   - Một thanh dài 1/c = 2, chia thành các đoạn bằng điểm thật của a, b, c, d (0,768 · 1,032 · 0,129 · 0,071).
   - Thước chia vạch mỗi θ = 1/2. Các đoạn ≥ θ tô đậm.
   - Câu dưới hình: "thanh dài 2 chứa không quá 3 đoạn dài ≥ 1/2". Đây là phép chứng minh (b) bằng mắt.

---

## Ngân sách trang (NT-DSFA-16)

Đếm trên `cac-mach-khac.md`, phần giảng mạch 1–6 có 13 + 13 + 18 + 13 + 8 + 7 = **72 trang, đúng trần**. Không thêm trang nếu không bù.

- **Không tốn trang:**
  - Cần sửa ý 2, 4 và hình 3: đặt vào nửa dưới đang trống của s05-06.
  - Ý 3: thay dòng ý tưởng ở s05-04.
  - Ý 5, 6: mỗi ý một dòng ở s05-03.
  - Ý 1 và hình 2: thay nội dung s05-07.
  - Hình 1: đặt vào s05-05, bỏ cột "giữ" vì nó suy ra được từ "nhân, cộng" trừ "xóa".
- **Trang "Cài đặt và chi phí: điểm cần lưu ý" (mới, sau s05-05).** Nội dung: θ < 1; nhân lười bằng hệ số chung và đống nhỏ nhất, O(log Λ) khấu hao; chuẩn hóa định kỳ; dòng chi phí có con số. Bù bằng cách:
  - chuyển thông điệp "ngoài cửa sổ vẫn nặng" của hình s05-02 sang hàng 0,9^i mở rộng ở s05-01 (như đề xuất cho s05-01);
  - **bỏ hình** ở s05-02;
  - **gộp s05-02 với s05-03**: định nghĩa, truy hồi kèm nhãn, tổng cấp số nhân, định nghĩa điểm, bảng D₁₅, tổng < 1/c.

  Tổng vẫn 8 trang.
- **Phương án dự phòng, nếu không muốn gộp:** đặt ba dòng cài đặt dưới khung mã bên phải ở s05-04 (cột phải còn trống) và chấp nhận lệch thứ tự (cài đặt đứng trước chạy tay). Cải tiến "nhân lười" không có trang riêng mà ghi như một điểm cài đặt.
- **Ngoài mạch:** thêm một dòng vào bảng s01-13 và một dòng đặc tả bài toán ở mạch 1. Không thêm trang.

---

## Điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7 |
