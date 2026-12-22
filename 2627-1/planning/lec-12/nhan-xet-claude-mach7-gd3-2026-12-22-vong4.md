# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 14 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Bài tập trên lớp" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 7 "Bài tập trên lớp" (lec12-s07), vòng 4

Tôi đã đọc 14 ảnh trang, `mach.md`, nhận xét trước và phần nền ở mạch 2, 3, 5, 6 trong `cac-mach-khac.md`.

**Tóm tắt.** Vòng này chỉ sửa thật sự trang lec12-s07-02b, và sửa tốt. Trang lec12-s07-02 có thêm nhãn "gốc đủ 4 con". Câu (b) ở lec12-s07-05 nay có đủ hai vế của luật dừng. Mười một trang còn lại giữ nguyên. Hai lỗ hổng lớn đã nêu ba vòng liền vẫn còn: lập luận vì sao K-TRONG-Q đúng, và heap thắng TRỘN-LẦN-LƯỢT bao nhiêu.

---

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–6 và chỉ đọc mặt 14 trang của mạch 7.)*

### 1. Ý đồ của phần này

Phần này cho em chạy tay ba cấu trúc đã học trên dữ liệu nhỏ:
- chèn mười số nguyên tố vào B+-Tree bậc 4;
- chèn cũng mười số đó vào bảng băm mở rộng với h(x) = x mod 8;
- lọc 12 giảng viên bằng bitmap lương chia bốn khoảng.

Mỗi bài kết thúc bằng một con số để kiểm một tính chất. Bài cuối làm lại bài toán "ít nhất k trong q từ khóa" của mạch 5, nhưng thay TRỘN-LẦN-LƯỢT (≈ 16,5T khi q = 32) bằng một heap. Trang cuối gom bốn bài thành bảng "bất biến – số kiểm".

**Không rút ra được từ trang chiếu (lec12-s07-00):**
- Vì sao cần kiểm các tính chất này: mỗi bài liên quan gì tới vấn đề trung tâm của bài học (bảng `takes` 400 khối, mục tiêu 10 ms mỗi truy vấn).
- Heap thắng TRỘN-LẦN-LƯỢT bao nhiêu. Trang mở đầu vẫn chỉ có câu "bài cuối thay trộn lần lượt bằng heap".

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (lec12-s07-01 → s07-03)**
- *Ý tưởng:*
  - Đặt khóa vào lá. Lá thừa thì tách và chép khóa đầu lá mới lên cha.
  - Cha thừa con trỏ thì tách và chuyển khóa giữa lên.
  - Khi gốc tách, cây cao thêm một mức.
- *Từng bước:*
  - Lá tạm 4 khóa chia thành hai lá. Khóa đầu lá mới (5, rồi 11, rồi 19) được chép lên gốc.
  - Chèn 31:
    - Lá [19, 23, 29, 31] tách, 29 được chép lên. Gốc thành nút tạm 5 con trỏ.
    - Nút cũ giữ P1–P3 (màu sẫm, nhãn "ở lại"). P4, P5 (màu xanh) sang nút 29. Khóa 19 rời nút và lên gốc mới.
    - Cây cao từ 2 lên 3. Đúng 5 nút mang huy hiệu "ghi".
  - Chèn 10: lá [5, 7, 9, 10] tách, 9 được chép lên. Cha lúc đó có 4 con nên dừng.
  - Chèn 8: 8 < 9 nên 8 vào lá [5, 7].
- *Vì sao đúng:* cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- *Khác trước:* vẫn là CHÈN của mạch 2, chỉ chạy trên số.
- *Chỗ chưa kể được:*
  - Lá tạm 4 khóa chia **2 | 2** theo quy tắc nào: **không rút ra được từ trang chiếu (lec12-s07-01)**. Em phải nhớ s02-11 ("C giữ ⌈n/2⌉ khóa đầu") hoặc tự suy ra từ hình ở s07-02.
  - Ở lec12-s07-02, cây thứ ba ghi "sau 29" nhưng nhãn trên khóa 19 lại là "chép (lần 23)". Bảng chỉ có 4 lần chèn trong 10. Em phải tự dựng cây "sau 23".
  - Ở lec12-s07-10 ghi "cả 5 lá", nhưng cây cuối cùng (sau 8) có 6 lá. Em phải tự hiểu "5 lá" là cây sau khi chèn 31.

**b) Băm mở rộng (lec12-s07-04 → s07-05b)**
- *Ý tưởng:* tra thùng theo g bit đầu của h(x). Thùng đầy thì tách theo thêm một bit. Nếu chỉ một mục trỏ tới thùng đó (gⱼ = g) thì phải nhân đôi bảng trước.
- *Từng bước:*
  1. *Chèn 7:* nhân đôi lên g = 1 và tách theo bit 1, được A = [2, 3] và B = [5, 7].
  2. *Chèn 17:* thùng A đầy, gⱼ = g = 2 (sau khi nhân đôi) nên nhân đôi bảng, rồi tách theo bit 2. Cả 2, 3, 11 sang C, A rỗng ("tách lệch"). Thử lại thì 17 vào A.
  3. *Chèn 19:* C đầy, gⱼ = g nên nhân đôi lên g = 3 và tách theo bit 3. Số 2 ở lại C; 3, 11 sang D cùng 19.
  4. *Chèn 23:* 23 vào B, B đầy.
  5. *Chèn 29:* B đầy nhưng g_B = 1 < 3, nên tách ngay, không nhân đôi. Số mục trỏ tới B giảm từ 4 xuống 2.
  6. *Chèn 31:* 31 vào E.
  7. *Kiểm tra:* 2 + 1 + 1 + 2 + 2 = 8 = 2³.
- *Vì sao đúng:* mỗi lần chỉ chia một thùng, và tổng số mục luôn bằng 2^g.
- *Chỗ chưa kể được:*
  - Số 11 xuất hiện trong thùng C ở khung "chèn 17" mà khung "chèn 7" chưa có. Lần chèn 11 không được vẽ (lec12-s07-05).
  - Khóa trong thùng ghi bằng số thập phân. Muốn biết vì sao 2, 3, 11 cùng sang C, em phải dò lại bảng (a) (lec12-s07-05).
  - Câu "gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1" không ghi kết luận "1 mục, nên nhân đôi trước" (lec12-s07-05).
  - E = [7, 23, 31] đầy, cả ba băm ra 111. Nếu chèn thêm một khóa 111 thì luật dừng có chạy không? **Không rút ra được từ trang chiếu (lec12-s07-05b).** Đây là chỗ duy nhất của bài có thể cho em thấy luật dừng chạy thật.

**c) Bitmap theo khoảng (lec12-s07-06, s07-07)**
- *Ý tưởng:* 11 mức lương gộp thành 4 khoảng, mỗi khoảng một hàng bit. VÀ với bitmap Finance cho ra ứng viên, rồi đọc bản ghi để kiểm lương.
- *Từng bước:*
  - Đặt bit 1 vào hàng khoảng chứa lương của từng bản ghi.
  - "Từ 80" nằm trọn trong S4, nên lấy S4 VÀ Finance, được {2, 9}.
  - Đọc khối 1 và khối 3 để kiểm lương: cả hai thỏa.
  - So chi phí: quét 4 khối (4,4 ms) rẻ hơn hai lần đọc rời (8,2 ms).
- *Vì sao phải kiểm:* nhãn "7, 10: dưới 80" cho thấy S4 chứa cả lương dưới 80.
- *Chỗ chưa kể được:*
  - Phép VÀ đã loại 7 và 10 trước bước kiểm, nên trên trang bước kiểm chưa loại ai. Quy tắc chung "khoảng cho ra tập ứng viên chứa đáp án, nên phải kiểm": **không rút ra được từ trang chiếu (lec12-s07-07)**.
  - Kết luận "quét 4 khối rẻ hơn" làm em hỏi: vậy bitmap theo khoảng có ích khi nào? Trang không nói gì về quy mô 400 khối của `takes`.

**d) K-TRONG-Q bằng min-heap (lec12-s07-08 → s07-09b), thuật toán mới**
- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách, nên đỉnh luôn là định danh nhỏ nhất chưa xử lý. Các bản sao của nó ra liền nhau, và em chỉ cần đếm.
- *Từng bước:*
  1. Dựng heap từ phần tử đầu của mỗi danh sách, kèm tên danh sách.
  2. Xem định danh u ở đỉnh và đặt đếm = 0.
  3. Lấy liên tiếp mọi phần tử mang u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp lại tới khi heap rỗng.

  Hình ở s07-09b khớp với các bước này: bốn khung heap, phần tử đã lấy bị gạch kèm số nhóm, cột "xuất" có ngoặc "đếm 2".
- *Vì sao đúng:* s07-09 nêu hai ý. Đỉnh nhỏ nhất và danh sách đã xếp, nên các bản sao của u ra liền nhau. Danh sách tăng nghiêm ngặt, nên mỗi danh sách góp u một lần.
- *Khác trước:* TRỘN-LẦN-LƯỢT cho danh sách đếm D phình dần qua q − 1 lần trộn. Heap duyệt một lượt, mỗi phần tử qua heap một lần.
- *Chỗ chưa kể được:*
  - Bước then chốt: khi u lên đỉnh, *mọi* danh sách chứa u đều đang có u trong heap, vì mọi định danh nhỏ hơn đã được lấy hết. **Không rút ra được từ trang chiếu (lec12-s07-09, s07-09b).** Trang chỉ nêu bất biến, không nêu cách giữ nó.
  - Heap nhanh hơn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s07-09b)**. Trang chỉ ghi "TRỘN-LẦN-LƯỢT: theo q · heap: theo log".
  - Ví dụ không có định danh nào bị loại (ba định danh đều có đếm 2 ≥ k). Vì vậy trên trang, dòng "nếu đếm ≥ k" chưa lần nào sai.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁,P₂,P₃ \| P₄,P₅; K_t = K₃ = 19 (s07-02b) | Nút tạm 5 con trỏ: nút cũ giữ 3 con trỏ đầu, khóa thứ 3 rời nút và đi lên. | Đủ. Màu sẫm/xanh trên hình trùng với vạch "\|" trong công thức. |
| hᵢ = 2 → 3; 5 = 2hᵢ + 1 (s07-02b) | Mỗi mức cũ ghi 2 nút, cộng 1 gốc mới. Đếm được 5 huy hiệu "ghi". | Đủ. Hình ghi "h", chữ ghi "hᵢ". |
| h(x) = x mod 8, 3 bit (s07-04, s07-05) | Phần dư khi chia 8, viết 3 bit; tra bảng bằng g bit đầu. | Đủ. |
| gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1 (s07-05) | Chỉ một mục trỏ tới thùng đầy. | Thiếu vế "nên nhân đôi trước" (mạch 3 có ở s03-05). |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | B có 4 mục trỏ tới; sau tách còn 2, E nhận 2. | Đủ; hình có nhãn "4 mục còn 2". |
| 2_A + 1_C + 1_D + 2_B + 2_E = 8 = 2³ (s07-05b) | Cộng số mục từng thùng được đủ bảng, tức bất biến (I2). | Đủ. |
| 2(4 + 0,1) = 8,2 > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời so với một lần định vị cộng bốn lần truyền. | Đủ. Màu xanh/cam khớp định vị/truyền ở mạch 6. |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09) | Số phép so của TRỘN-LẦN-LƯỢT khi các danh sách cùng dài T/q. | **Không rút ra được từ trang chiếu (lec12-s07-09)** từng số hạng đo gì. Kể được chỉ khi em nhớ s05-06 ("D tới (i−1)T/q"). |
| O(log(q+1)) (s07-08) | Chi phí một lần LẤY-ĐỈNH hay ĐẨY-VÀO. | **Không rút ra được từ trang chiếu (lec12-s07-08)** vì sao là q + 1 chứ không phải q. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) dựng heap; (2) T lần lấy đỉnh. | Nhãn (2) bỏ sót T − q lần ĐẨY-VÀO, dù hình ghi "3 ĐẨY-VÀO". Không có con số để so với 16,5T. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Vạch đứt chỉ cắt hàng khóa; tô P₁–P₃ / P₄–P₅ hai màu có nhãn | s07-02b | **Đã làm tốt** | Hết hiểu lầm "P3, P4 bị gạch". Ngoặc "ở lại" và "sang 29" làm phép chia 3 \| 2 đọc được bằng mắt. |
| Huy hiệu "ghi" trên 5 nút | s07-02b | **Đã làm tốt** | Đếm đúng 5 nút: gốc 19, 5 \| 11, 29, lá [19, 23], lá [29, 31]. Đếm huy hiệu ra đúng 5 = 2hᵢ + 1. |
| Phóng to K₁…K₄; thống nhất hᵢ | s07-02b | Chưa làm | Chỉ số K vẫn rất nhỏ. Hình vẫn ghi "h = 2 → 3". |
| Nhãn cây "sau 29" báo trước lần tách kép | s07-02 | Làm một phần | Có "gốc đủ 4 con", nhưng thiếu "lá đầy 3: lần sau tách cả hai". Nhãn "chép (lần 23)" vẫn nằm ở cây "sau 29". Bảng vẫn chỉ có 4 dòng. |
| Luật dừng đủ hai vế | s07-04 / s07-05 | Làm một phần | Câu (b) ở s07-05 đã có vế "mọi giá trị băm trùng nhau". Dòng "Quy ước" ở s07-04 vẫn chỉ có "gⱼ = 3". |
| Mục đích có số, hình bốn ô | s07-00 | Chưa làm | — |
| Quy tắc tách lá 2 \| 2 | s07-01 | Chưa làm | — |
| Câu dự đoán "Chèn 10: cây có cao thêm không?" | s07-03 | Chưa làm | Cột trái vẫn để trống nhiều. |
| Bit dưới khóa trong thùng; dòng "11 vào A"; kết luận "nên nhân đôi" | s07-05 | Chưa làm | — |
| Đặt "trước tách" trước "sau tách"; lý do cho (c); dòng chi phí; câu hỏi khóa 39 | s07-05b | Chưa làm | — |
| Quy tắc "ứng viên ⊇ đáp án"; phản ví dụ; quy mô `takes` | s07-07 | Chưa làm | — |
| Đầu vào/Đầu ra; ứng dụng; giải thích log(q+1) | s07-08 | Chưa làm | — |
| Nhắc lại nghĩa của 16,5T; đảo thứ tự tính chất/ý tưởng | s07-09 | Chưa làm | — |
| **Lập luận ba bước cho bất biến** | s07-09b | **Chưa làm (vòng thứ ba)** | — |
| **Con số q = 32, q = 1000** | s07-09b | **Chưa làm (vòng thứ ba)** | — |
| Nhãn ĐẨY-VÀO trong (2); bộ nhớ; trường hợp bị loại | s07-09b | Chưa làm | — |
| Sửa "cả 5 lá"; cột bài học/chi phí; câu tự kiểm | s07-10 | Chưa làm | — |

**Kết luận phần đối chiếu:** trong khoảng 17 nhóm đề xuất, 2 nhóm làm tốt và 2 nhóm làm một phần, tất cả đều thuộc B+-Tree và câu luật dừng. Phần heap, vốn quyết định hai tiêu chí "Cân bằng trực giác–chứng minh" và "Liên kết ví dụ–toán", hoàn toàn chưa đổi.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 luyện các thuật toán đã đi đủ vòng ở mạch 2, 3, 5. Với chúng, khuôn "đề → chạy tay → kiểm bằng số" là hợp lý. K-TRONG-Q là thuật toán **mới**, và là bước *cải tiến* của TRỘN-LẦN-LƯỢT. Vì vậy nó phải đi ít nhất vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Đề 12.15(a) còn đòi "giải thích vì sao đúng".

| Bước | K-TRONG-Q (s07-08 → 09b) | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 | s07-01, 04, 06 | s07-08 thiếu Đầu vào/Đầu ra, nhất là giả thiết "danh sách **tăng nghiêm ngặt**" mà s07-09 dùng. s05-05 đã có sẵn khuôn này. |
| Ví dụ | data/clean/base | dữ liệu nhỏ | Ví dụ heap không có định danh bị loại. Ví dụ bitmap không có ứng viên bị loại ở bước kiểm. |
| Ứng dụng thực tế | **Thiếu** | **Thiếu** | Không nhắc máy tìm kiếm (s05-04 đã vẽ). Không bài nào nối về `takes` hay 10 ms. |
| Tính chất của bài toán | Hai câu ở s07-09 | — | **Lệch thứ tự:** "Lời giải: trộn bằng heap" (ý tưởng) đứng *trước* hai câu tính chất. Hai câu đó lại là tính chất của *thuật toán heap*, không phải của *bài toán*. Tính chất bài toán ("u thỏa ⇔ u có mặt ở ≥ k danh sách; mỗi danh sách có u nhiều nhất một lần") chưa được nêu. |
| Ý tưởng | Một dòng | — | Không nói heap chứa gì. Câu đó chỉ có ở dòng "Bất biến" ở s07-09b. |
| Mã giả có hàm con | VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO; chú thích đúng | "Nhắc lại" ở s07-01 | Không lệch. |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 5 lượt bấm | s07-02, 02b, 03, 05, 05b | Tốt. Ở s07-05, câu (b) và công thức gⱼ = g hiện cùng lúc với cả trang, *trước* khung "chèn 7". Công thức nói về khung 2 và 3 nhưng xuất hiện trước khi sinh viên thấy chúng. |
| Cài đặt | **Thiếu** | Mạch 2, 3 đã có | Thiếu: cặp (định danh, ℓ) trong heap; gộp LẤY-ĐỈNH + ĐẨY-VÀO thành một phép "thay đỉnh"; đọc danh sách theo khối. |
| Đánh giá: bất biến và cách giữ | Chỉ *nêu* | Có số kiểm | Thiếu khởi tạo / giữ / kết thúc nhóm. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | Chỉ có O(·) | 12.9, 12.13 có chi phí; 12.11 không | Thiếu con số so với 16,5T; thiếu bộ nhớ (heap ≤ q); thiếu tốt nhất/xấu nhất. |
| Cải tiến | **Thiếu** | — | Thay đỉnh; k = q thì dùng giao; q nhỏ thì hai cách xấp xỉ nhau. |
| Bài tập cuối mạch | s07-10 chỉ là bảng tổng kết | — | Không có câu tự kiểm. |

---

## Vấn đề và đề xuất theo trang

### Cần sửa trước hết (ảnh hưởng trực tiếp tới mục Kể lại)

**lec12-s07-09b: tính đúng và con số (vòng thứ ba)**

1. **Thay câu "Bất biến" bằng lập luận ba bước**, hiện ở lượt bấm 5:
   - *Khởi tạo:* heap chứa đúng phần tử đầu của mỗi danh sách khác rỗng.
   - *Giữ:* lấy (u, ℓ) thì đẩy phần tử kế của L[ℓ]. Phần tử này lớn hơn u vì L[ℓ] tăng nghiêm ngặt, nên nó không chen vào nhóm u.
   - *Kết thúc nhóm:* khi u lên đỉnh, mọi định danh nhỏ hơn u đã được lấy. Vì vậy mỗi danh sách chứa u đang có u ở đầu, tức u đang ở trong heap. Khi đỉnh lớn hơn u, đếm đúng bằng số danh sách chứa u.
2. **Hình "biên"** trong ô "danh sách":
   - Thêm một vạch dọc màu cam cắt qua ba hàng data/clean/base. Bên trái vạch là các ô đã gạch; các ô ngay bên phải vạch chính là nội dung heap.
   - Mỗi lượt bấm, vạch dịch sang phải một nhóm.
   - Nhãn: "mọi ô < u đã ở trái biên, nên mọi bản sao của u nằm ngay tại biên".

   Sinh viên sẽ *thấy* các nút heap trùng với cột ô ngay phải vạch. Đây chính là chứng minh bằng hình.
3. **Thay "theo q / theo log" bằng con số**, kèm giả thiết "đếm phép so, trường hợp xấu nhất". Heap q phần tử cao ⌊log₂q⌋. LẤY-ĐỈNH tốn ≤ 2⌊log₂q⌋ phép so, ĐẨY-VÀO tốn ≤ ⌊log₂q⌋.

   | q | TRỘN-LẦN-LƯỢT | Heap, LẤY + ĐẨY tách rời | Heap, thay đỉnh |
   |---|---|---|---|
   | 32 | ≈ 16,5T | ≲ 15T | ≲ 10T |
   | 1000 | ≈ 500T | ≲ 27T | ≲ 18T |

   Bảng này trung thực: với q = 32 thì heap tách rời chỉ nhỉnh hơn một chút, và heap thắng rõ khi q lớn hoặc khi dùng thay đỉnh. Nó trả lời luôn câu "nhanh hơn bao nhiêu" và lấp được hai bước "cài đặt" và "cải tiến" của trình tự.
4. Ghi nhãn (2) đủ "T lần LẤY-ĐỈNH, T − q lần ĐẨY-VÀO". Đổi "≤ 3 nút" thành "≤ q = 3 nút: bộ nhớ O(q)".
5. Thêm một trường hợp bị loại. Cách gọn: một dòng "k = 3: mọi đếm = 2 < 3, không xuất". Cách trực quan hơn: thêm L(index) = [4], nhóm 4 có đếm 1, ô "xuất" ghi "loại".

**lec12-s07-09: nối lại 16,5T và sắp lại thứ tự**
- Dòng đầu: "TRỘN-LẦN-LƯỢT (s05-06): D phình tới (i−1)T/q qua q − 1 lần trộn; q = 32: … ≈ 16,5T".
- Thứ tự theo NT-DSFA-14:
  1. Tính chất bài toán: "u thỏa ⇔ có mặt ở ≥ k danh sách; mỗi danh sách tăng nghiêm ngặt nên có u nhiều nhất một lần".
  2. Ý tưởng: "duyệt định danh theo thứ tự tăng; chỉ cần phần tử nhỏ nhất trong q đầu danh sách, nên dùng heap giữ q đầu đó".
  3. Mã giả.

  Hai câu "đỉnh nhỏ nhất…" và "tăng nghiêm ngặt…" chuyển sang lập luận ở s07-09b.

**lec12-s07-00: ý đồ**
- Thêm một dòng có số, ví dụ: "Mỗi bài kiểm bằng một con số một tính chất đã chứng minh ở mạch 2, 3, 5. Bài cuối đưa ≈ 16,5T (q = 32) xuống ≲ 10T, và ≈ 500T xuống ≲ 18T khi q = 1000."
- Hình bốn ô ngang: B+-Tree ("mọi lá cùng mức"), Băm mở rộng ("tổng số mục = 2^g"), Bitmap ("ứng viên ⊇ đáp án"), Heap (viền đậm, nhãn "mới: thay TRỘN-LẦN-LƯỢT").

**lec12-s07-08: bài toán**
- Thêm "Đầu vào: q danh sách đảo **tăng nghiêm ngặt**, tổng dài T; k. Đầu ra: các định danh nằm trong ≥ k danh sách, tăng dần."
- Thêm một dòng ứng dụng: máy tìm kiếm trả các trang chứa ít nhất 2 trong 3 từ của truy vấn (nối với thẻ tài liệu ở s05-04).
- Giải thích log(q+1) bằng nửa câu ("để q = 1 vẫn tính ≥ 1 phép so"), hoặc đổi về O(log q).

### Các trang khác

**lec12-s07-01**
- Thêm vào "Nhắc lại": "TÁCH-LÁ: lá tạm [a b c d] → [a b] | [c d], c chép lên (giữ ⌈4/2⌉ = 2)".

**lec12-s07-02**
- Đổi cây thứ ba thành "sau 23" (gốc 5 | 11 | 19, lá [19, 23]) để nhãn "chép (lần 23)" khớp với cây của nó. Cây "sau 29" có thể vẽ nhỏ, giữ "gốc đủ 4 con" và thêm "lá [19, 23, 29] đầy: lần sau tách cả lá lẫn gốc".
- Thêm các dòng chèn không tách (2, 3, 5, 11, 19) bằng chữ xám, để bảng đủ 10 lần chèn như câu (a) hỏi.

**lec12-s07-02b**
- Phóng to chỉ số K₁…K₄. Đổi "h = 2 → 3" trên hình thành "hᵢ = 2 → 3".

**lec12-s07-03**
- Trước lượt bấm 2, thêm câu dự đoán vào cột trái đang trống: "Chèn 10: cây có cao thêm không?". Đáp án "4 con: dừng" đã có sẵn trên hình.

**lec12-s07-04**
- Ghi đủ hai vế của luật dừng ở dòng "Quy ước": "gⱼ = 3 (mạch 3: 32) **hoặc** mọi bản ghi trong thùng cùng 3 bit với khóa mới".

**lec12-s07-05**
- Dưới mỗi khóa trong thùng, ghi 3 bit nhỏ và làm đậm bit đang xét. Ví dụ ở khung "chèn 17": 2 → 0**1**0, 3 → 0**1**1, 11 → 0**1**1. Khi đó "tách lệch" đọc được ngay trong thùng.
- Ở khung "chèn 7", thêm một dòng xám "chèn 11 → A = [2, 3, 11], đầy".
- Viết công thức thành "gⱼ = g: 2^{g−gⱼ} = 2⁰ = 1 mục, nên nhân đôi trước". Cho nó hiện cùng khung "chèn 17", không hiện trước khung "chèn 7".

**lec12-s07-05b**
- Đặt khung "trước tách" bên trái "sau tách", nối bằng mũi tên "TÁCH-THÙNG". Hiện nay "sau" nằm trên còn "trước" nằm dưới, nên mắt đọc ngược thứ tự.
- Câu (c): "Không thùng nào nối tràn, vì luật dừng chưa lần nào chạy".
- Thêm dòng chi phí: "3 lần NHÂN-ĐÔI-BẢNG, 4 lần TÁCH-THÙNG, mỗi lần tách 2 lần ghi".
- Thêm câu tự kiểm: "E = [7, 23, 31] đầy, cả ba là 111. Chèn 39 (h = 111) thì sao?" Đáp án: tách theo bit 3 vẫn lệch hết, khi gⱼ = 3 thì luật dừng chạy và 39 vào thùng tràn.

**lec12-s07-07**
- Thêm quy tắc chung: "khoảng chứa trọn điều kiện thì bitmap cho **tập ứng viên ⊇ đáp án**; phải đọc bản ghi để lọc".
- Thêm phản ví dụ trên lưới, chữ xám, viền đứt: "nếu bản ghi 7 (75) thuộc Finance: VÀ cho {2, 7, 9}; kiểm lương loại 7".
- Thêm dòng quy mô: "bảng 4 khối: quét thắng; `takes` 400 khối: 2 lần đọc rời 8,2 ms ≪ quét 44 ms".

**lec12-s07-10**
- Sửa "cả 5 lá" thành "sau 31: cả 5 lá ở mức 3".
- Dòng 12.13 là tính chất bao hàm, không phải bất biến. Đổi thành "S4 ⊇ {lương ≥ 80}: ứng viên ⊇ đáp án", và đổi tiêu đề trang thành "tính chất được kiểm".
- Thêm cột "Bài học / chi phí": 5 nút ghi khi tạo gốc; mỗi lần tách thùng 2 lần ghi; bitmap theo khoảng phải kiểm lại; heap ≲ 10T so với ≈ 16,5T khi q = 32.
- Kết bằng một câu tự kiểm, ví dụ "k = 3 trên ví dụ data/clean/base: heap xuất gì, sau bao nhiêu lần LẤY-ĐỈNH?".

---

## Điểm mạnh nên giữ

- **s07-02b:** vạch đứt chỉ cắt hàng khóa; P1–P3 sẫm "ở lại", P4–P5 xanh "sang 29"; huy hiệu "ghi" trên đúng 5 nút; các bước ①–⑥ trùng tên hàm; cặp nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút". Đây là trang chạy tay tốt nhất của mạch.
- **s07-03:** lá tạm đặt đúng chỗ, nhánh phải mờ với nhãn "không đổi", các nhãn "4 con: dừng" và "8 < 9".
- **s07-05, s07-05b:** ba bảng địa chỉ cùng phong cách, bit đang xét gạch dưới, nhãn "tách lệch / thử lại", B cũ xám tách riêng, ngoặc tên thùng dưới tổng (I2).
- **s07-07:** lưới chia khối, cột 2 và 9 viền đậm, nhãn "7, 10: dưới 80", màu định vị/truyền khớp với mạch 6.
- **s07-09, s07-09b:** chú thích mã giả đúng; hình heap đánh số nhóm khớp với cột "xuất".

---

## Chấm điểm

Mục Kể lại vẫn còn các chỗ "không rút ra được từ trang chiếu":
- ý đồ và con số ở s07-00;
- quy tắc tách lá ở s07-01;
- bước then chốt của tính đúng và mức thắng của heap ở s07-09 và s07-09b;
- trường hợp luật dừng ở s07-05b;
- quy tắc "ứng viên ⊇ đáp án" ở s07-07.

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9. Ở ý 3, công thức 16,5T và log(q+1) vẫn chưa kể được từ trang, nên "Liên kết ví dụ–toán" cũng chưa đạt 9.

Phần sửa ở s07-02b là tốt thật sự, nhưng trang này đã khá tốt từ trước, nên chỉ giữ chứ không nâng điểm Trực quan hóa. Các tiêu chí khác không đổi, vì phần heap và các trang mở đầu, tổng kết chưa được chạm tới.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
