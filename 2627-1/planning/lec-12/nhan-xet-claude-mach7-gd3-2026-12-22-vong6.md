# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 15 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-09c, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 15 trang của phần này, đúng thứ tự trình chiếu (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-09c, lec12-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 7 "Bài tập trên lớp" (lec12-s07)

**Tóm tắt.** Lần này phần sửa tập trung vào bài 12.15 (K-TRONG-Q) và trang tổng kết, gồm năm thay đổi:

- **lec12-s07-09c:** có thêm cột ví dụ xám; hàng "duy trì" có thêm lý do "kế > u: tăng nghiêm ngặt"; dấu ≪ sai đã bỏ.
- **lec12-s07-09b:** nhãn (2) đã ghi đủ "T − q lần ĐẨY-VÀO"; câu "Bất biến" lặp lại đã bỏ.
- **lec12-s07-10:** đã sửa "sau 31: cả 5 lá ở mức 3"; số kiểm của dòng 12.15 nay kiểm đúng bất biến.
- **lec12-s07-00:** đã viết lại, có thêm cách chia nhóm "tìm theo khóa / nhiều điều kiện".
- **lec12-s07-07:** có thêm nhãn "7, 10: dưới 80" và câu "S4 chứa trọn 'từ 80'".

Những phần chưa đổi:

- Các trang B+-Tree và băm mở rộng gần như giữ nguyên.
- Bài 12.15 vẫn không có con số nào cho biết heap nhanh hơn bao nhiêu.
- Trang lec12-s07-08 vẫn chưa có Đầu vào/Đầu ra và chưa có ứng dụng.

Có thêm một lỗi về nội dung mà vòng trước chưa nêu. Câu "(b) Luật dừng không chạy: g_j < 3, và không thùng đầy nào có mọi giá trị băm trùng nhau" ở lec12-s07-05, đọc theo nghĩa đen, mâu thuẫn với chính cấu trúc cuối ở lec12-s07-05b: C và D có g_j = 3, còn E = [7, 23, 31] đã đầy và cả ba khóa đều băm ra 111.

---

## Kể lại như sinh viên

*(Em đóng vai sinh viên đã học mạch 1–6 và chỉ đọc mặt 15 trang của mạch 7.)*

### 1. Ý đồ của phần này

Mạch này là bốn bài tập. Ba bài đầu cho em chạy tay ba cấu trúc đã học trên mười số nguyên tố hoặc 12 giảng viên:
- B+-Tree bậc 4 và băm mở rộng, thuộc nhóm "tìm theo khóa";
- bitmap lương theo khoảng, thuộc nhóm "nhiều điều kiện".

Mỗi bài kết thúc bằng một con số dùng để kiểm một bất biến của mạch 2, 3 hoặc 5. Bài cuối giải lại bài toán "ít nhất k trong q từ khóa" của mạch 5, nhưng thay TRỘN-LẦN-LƯỢT bằng một heap, rồi chứng minh cách mới đúng. Trang cuối gom bốn bất biến cùng bốn số kiểm vào một bảng.

Những điều **không rút ra được từ trang chiếu (lec12-s07-00)**:
- Vì sao cần làm bốn bài này, chúng giúp gì cho vấn đề trung tâm của mạch 6 (bảng `takes` 400 khối, mục tiêu dưới 10 ms).
- Bài cuối "thay trộn lần lượt bằng heap" để được lợi bao nhiêu.

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (lec12-s07-01 → s07-03)**
- *Ý tưởng:* đặt khóa vào lá. Lá thừa khóa thì tách đôi và chép khóa đầu của lá mới lên cha. Nút trong thừa con trỏ thì tách đôi và chuyển khóa giữa lên. Cây chỉ cao thêm khi gốc bị tách.
- *Từng bước:*
  - Chèn 7, 17, 23: mỗi lần làm một lá tạm 4 khóa tách thành hai lá; 5, 11, 19 lần lượt được chép lên gốc. Chèn 29 không gây tách, nhưng gốc đã đủ 4 con.
  - Chèn 31: lá [19, 23, 29, 31] tách và 29 được chép lên. Gốc thành nút tạm 5 con trỏ: P1–P3 ở lại, P4–P5 sang nút 29, khóa 19 rời nút và thành gốc mới. Cây cao từ 2 lên 3 và có 5 nút phải ghi.
  - Chèn 9 vào [5, 7]. Chèn 10 làm lá tách và 9 được chép lên; cha có 4 con nên dừng. Chèn 8: vì 8 < 9 nên 8 vào lá [5, 7].
- *Vì sao đúng:* chỉ TẠO-GỐC-MỚI làm cây cao thêm, nên mọi lá luôn cùng mức. Em suy ra được điều này từ hình ở s07-02b và dòng 12.9 ở s07-10, dù không trang nào nói thẳng.
- *Chỗ chưa kể được:*
  - Lá tạm 4 khóa chia 2 | 2 theo quy tắc nào: **không rút ra được từ trang chiếu (lec12-s07-01)**. Em phải nhớ lại bảng ⌈n/2⌉, ⌊n/2⌋ ở mạch 2.
  - Ở s07-02b, công thức t = ⌈5/2⌉ = 3 thuộc bước TÁCH-NÚT-TRONG, nhưng trên trang nó đứng sau dòng TẠO-GỐC-MỚI. Công thức hiện ở lượt bấm 2, dòng TẠO-GỐC-MỚI hiện ở lượt bấm 3, nên ở lượt bấm 2 em thấy một khoảng trống rồi mới đến công thức.

**b) Băm mở rộng (lec12-s07-04 → s07-05b)**
- *Ý tưởng:* tra thùng theo g bit đầu của h(x). Gặp thùng đầy thì tách thùng theo thêm một bit. Nếu chỉ có một mục trỏ tới thùng đó (g_j = g) thì phải nhân đôi bảng trước khi tách.
- *Từng bước:*
  - Chèn 7: g lên 1, được A = [2, 3] và B = [5, 7].
  - Chèn 17: g lên 2. Cả 2, 3, 11 sang C nên A rỗng ("tách lệch"); thử lại thì 17 vào A.
  - Chèn 19: g lên 3, C = [2], D = [3, 11, 19].
  - Chèn 23: 23 vào B. Chèn 29: B đầy nhưng g_B = 1 < 3, nên chỉ tách thùng; số mục trỏ tới B giảm từ 4 xuống 2. Chèn 31: 31 vào E.
  - Kiểm: 2 + 1 + 1 + 2 + 2 = 8.
- *Chỗ chưa kể được:*
  - Lần chèn 11, và trạng thái g = 0 có một thùng [2, 3, 5], không có trên hình (s07-05).
  - Trong thùng, khóa ghi bằng số thập phân, nên muốn hiểu vì sao "A rỗng" em phải dò lại bảng (a).
  - Câu (b) ở s07-05 nói "g_j < 3" và "không thùng đầy nào có mọi giá trị băm trùng nhau". Nhưng ở cấu trúc cuối, C và D có g_j = 3, còn E đầy và cả ba khóa đều là 111. Em không biết câu này nói về thời điểm nào: **không rút ra được từ trang chiếu (lec12-s07-05)**.
  - Chèn thêm một khóa 111 vào E thì sao: **không rút ra được từ trang chiếu (lec12-s07-05b)**. Nhãn "luật dừng chưa chạy" nằm ngay cạnh thùng E, là thùng sẽ kích hoạt luật dừng ở lần chèn sau.

**c) Bitmap theo khoảng (lec12-s07-06, s07-07)**
- *Ý tưởng:* 11 mức lương được gộp thành 4 khoảng, nên chỉ cần 4 bitmap. S4 ("từ 70") chứa trọn điều kiện "từ 80". Lấy S4 VÀ Finance được tập ứng viên {2, 9}, rồi đọc bản ghi để kiểm lương.
- *Vì sao phải kiểm:* em thấy nhãn "7, 10: dưới 80". Đó là những bản ghi có trong S4 nhưng không thỏa điều kiện. Từ đó em hiểu tập ứng viên có thể rộng hơn đáp án.
- *Chỗ chưa kể được:*
  - Trong ví dụ, bước kiểm không loại ai, nên em chưa thấy trường hợp bước này thực sự cần.
  - Trang kết luận "quét 4 khối rẻ hơn". Vậy khi nào bitmap theo khoảng có ích, nhất là với bảng 400 khối của mạch 6: **không rút ra được từ trang chiếu (lec12-s07-07)**.

**d) K-TRONG-Q bằng min-heap (lec12-s07-08 → s07-09c), thuật toán mới**
- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách. Đỉnh luôn là định danh nhỏ nhất chưa xét, nên các bản sao của nó ra liền nhau và em chỉ việc đếm.
- *Từng bước:*
  1. Dựng heap từ các phần tử đầu, mỗi phần tử kèm tên danh sách của nó.
  2. Xem định danh u ở đỉnh, đặt đếm = 0.
  3. Lấy liên tiếp mọi phần tử có định danh u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp lại tới khi heap rỗng.

  Ví dụ ở s07-09b: nhóm 1, 2, 3, mỗi nhóm đếm được 2, xuất cả ba.
- *Vì sao đúng (s07-09c):*
  - Phần tử vừa đẩy lớn hơn u vì danh sách tăng nghiêm ngặt, nên nó không chen vào nhóm u.
  - Khi u lên đỉnh, mọi phần tử nhỏ hơn u đã ra, nên mọi bản sao của u đều đang trong heap.
  - Heap rỗng nghĩa là đã xét hết.
- *Khác trước:* TRỘN-LẦN-LƯỢT làm q − 1 lần trộn với một danh sách đếm D phình dần. Heap chỉ duyệt một lượt, mỗi phần tử qua heap đúng một lần.
- *Chỗ chưa kể được:*
  - Vì sao "phần tử < u đã ra": trên s07-09c, hai vế chỉ nối nhau bằng một dấu hai chấm. Lý do (đỉnh nhỏ nhất và danh sách đã xếp) nằm ở s07-09, cách hai trang.
  - Heap nhanh hơn TRỘN-LẦN-LƯỢT bao nhiêu: **không rút ra được từ trang chiếu (lec12-s07-09b)**. Trang chỉ ghi "TRỘN-LẦN-LƯỢT: theo q · heap: theo log".
  - Không có định danh nào bị loại, nên trên trang dòng "nếu đếm ≥ k" chưa lần nào sai.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁,P₂,P₃ \| P₄,P₅; K₃ = 19 (s07-02b) | Nút tạm 5 con trỏ: nút cũ giữ 3 con trỏ đầu, khóa thứ ba rời nút đi lên. | Đủ, nhưng công thức đứng sai chỗ (sau dòng TẠO-GỐC-MỚI). |
| 5 = 2hᵢ + 1 (s07-02b) | Mỗi mức cũ ghi 2 nút, cộng 1 gốc mới; đếm được 5 huy hiệu "ghi". | Đủ. Hình vẫn ghi "h = 2 → 3", chữ ghi hᵢ. |
| h(x) = x mod 8, 3 bit (s07-04, s07-05) | Lấy phần dư khi chia 8, viết thành 3 bit, tra bằng g bit đầu. | Đủ. |
| g_j = g: 2^{g−g_j} = 2⁰ = 1 (s07-05) | Khi độ sâu cục bộ bằng độ sâu chung, chỉ một mục trỏ tới thùng. | Thiếu vế kết luận "không chia được mục, nên nhân đôi bảng trước". Em phải nhớ dòng "Trực quan" ở lec12-s03-05. |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | B có 4 mục trỏ tới; sau khi g_B tăng thì còn 2. | Đủ. |
| 2+1+1+2+2 = 8 = 2³ (s07-05b) | Cộng số mục của từng thùng được đủ bảng 8 mục, đúng (I2). | Đủ. |
| 2(4 + 0,1) = 8,2 > 4 + 4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời (mỗi lần một định vị và một truyền) so với một định vị cộng bốn khối truyền liền. | Đủ nhờ màu xanh/cam quen từ mạch 1, 6. Thiếu câu "bảng lớn thì sao". |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09) | Chi phí của TRỘN-LẦN-LƯỢT khi các danh sách cùng dài T/q. | Đơn vị là gì (phép so) và từng số hạng đo gì: **không rút ra được từ trang chiếu (lec12-s07-09)**. Phải nhớ lec12-s05-06. |
| O(log(q+1)) (s07-08) | Chi phí một lần LẤY-ĐỈNH hoặc ĐẨY-VÀO trên heap ≤ q phần tử. | Vì sao là q + 1 chứ không phải q: **không rút ra được từ trang chiếu (lec12-s07-08)**. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) dựng heap; (2) T lần lấy đỉnh và T − q lần đẩy vào, mỗi lần một log. Khớp với "T = 6: 6 LẤY-ĐỈNH, 3 ĐẨY-VÀO". | Đủ. Nhưng không có con số nào để đặt cạnh 16,5T. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Bỏ dấu ≪ sai | s07-09c | **Đạt** | Trang "Tính đúng" nay chỉ còn tính đúng. |
| Hàng "duy trì" có lý do "kế > u vì tăng nghiêm ngặt" | s07-09c | **Đạt** | Ví dụ "lấy (1, clean), đẩy 3 > 1" gắn đúng chỗ. |
| Mỗi hàng kèm ví dụ xám | s07-09c | **Phần lớn** | Có ở 3/5 hàng. Hàng "đếm đúng" chỉ ghi "data, base trong heap"; nên ghi thêm "đầu của clean là 3 > 2" để thấy vì sao clean không góp vào nhóm 2. Hàng "kết thúc" không có ví dụ. |
| Viết lại bất biến thành câu đủ chủ ngữ | s07-09c | Chưa | Ô vẫn là "đầu chưa lấy, mỗi danh sách". s07-10 viết rõ hơn: "heap giữ đầu chưa lấy của mỗi danh sách". |
| Lý do cho "đếm đúng" và "kết thúc" | s07-09c | Chưa | "phần tử < u đã ra" chưa có vế "vì"; "heap rỗng: xét hết" chưa dựa vào bất biến. |
| Hiện bảng theo lượt bấm | s07-09c | Chưa | `mach.md` không có ⟨bấm⟩ nào cho trang này. |
| Hình "biên" | s07-09c | Chưa | — |
| Bảng số q = 32 / q = 1000 | s07-09b | **Chưa**, nhưng phần sai đã bỏ | Dòng "theo q · theo log" vẫn còn. Câu "nhanh hơn bao nhiêu" chưa có câu trả lời. |
| Bỏ dòng "Bất biến" ở s07-09b | s07-09b | **Đạt** | — |
| Nhãn (2) có T − q lần ĐẨY-VÀO | s07-09b | **Đạt** | Khớp với "6 LẤY-ĐỈNH, 3 ĐẨY-VÀO". |
| "≤ q nút: bộ nhớ O(q)" | s07-09b | **Một phần** | Có "≤ q nút" ở đầu hình, chưa có chữ "bộ nhớ O(q)". |
| Thêm trường hợp bị loại | s07-09b | Chưa | — |
| Đầu vào/Đầu ra, ứng dụng, log(q+1) | s07-08 | Chưa | — |
| Nghĩa của 16,5T; đảo tính chất trước ý tưởng | s07-09 | Chưa | — |
| Mục đích có số, hình bốn ô | s07-00 | **Một phần** | Câu mới nói đúng "mạch 2, 3, 5" và chia hai nhóm bài, nhưng chưa có số và chưa có hình. |
| Quy tắc tách lá 2 \| 2 | s07-01 | Chưa | — |
| Cây "sau 23"; bảng đủ 10 lần chèn | s07-02 | **Một phần** | Thêm nhãn "gốc đủ 4 con" báo trước lần chèn 31. Chưa có nhãn "lá đầy" ở [19, 23, 29]; bảng vẫn 4 dòng. |
| Phóng to K₁…K₄; thống nhất hᵢ | s07-02b | Chưa | — |
| Câu dự đoán trước chèn 10 | s07-03 | Chưa | — |
| Luật dừng đủ hai vế | s07-04 / s07-05 | **Một phần, có lỗi** | s07-05 có đủ hai vế, nhưng câu viết như một khẳng định về mọi thùng, nên sai với cấu trúc cuối (xem mục dưới). |
| Bit dưới khóa; "chèn 11"; vế "nên nhân đôi" | s07-05 | Chưa | — |
| "Trước tách" → "sau tách"; lý do (c); câu khóa 39 | s07-05b | **Một phần** | B cũ đã dời xuống dưới bảng và có nhãn "luật dừng chưa chạy". Chưa có mũi tên từ trước sang sau, chưa có câu hỏi khóa 39. |
| "Ứng viên ⊇ đáp án"; phản ví dụ; quy mô `takes` | s07-07 | **Một phần** | Có "S4 chứa trọn 'từ 80': VÀ cho ứng viên" và nhãn "7, 10: dưới 80". Chưa có trường hợp bị loại thật, chưa nói tới quy mô. |
| Sửa "cả 5 lá"; số kiểm dòng 12.15 | s07-10 | **Đạt** | — |
| Cột bài học; câu tự kiểm | s07-10 | Chưa | — |

**Kết luận đối chiếu:** trong khoảng 24 đề xuất, 6 đề xuất đã đạt, 7 đề xuất đạt một phần, 11 đề xuất chưa làm. Phần đạt tập trung ở s07-09b, s07-09c và s07-10, đúng những chỗ vòng trước đánh dấu "cần sửa trước hết". Riêng mục con số so sánh mới chỉ gỡ được phần sai, chưa có phần thay thế.

---

## Lỗi và vấn đề mới cần nêu riêng

1. **lec12-s07-05, câu (b):** câu này sai nếu đọc theo nghĩa đen. Ở cấu trúc cuối, C và D có g_j = 3, còn E đã đầy với 7, 23, 31 đều là 111. Ý tác giả là: "ở **mỗi lần gặp thùng đầy**, luật dừng không kích hoạt". Cần viết lại theo thời điểm (đề xuất ở dưới).
2. **lec12-s07-02b, thứ tự hiện:** khối công thức t = ⌈5/2⌉ hiện ở lượt bấm 2 nhưng đứng sau dòng TẠO-GỐC-MỚI (lượt bấm 3). Vì vậy ở lượt bấm 2 có một khoảng trống, và trên trang cuối công thức bị tách khỏi bước mà nó giải thích.
3. **lec12-s07-10, kết luận:** câu "mỗi tính chất kiểm được bằng một số" gần như chỉ nhắc lại tiêu đề. Trang tổng kết chưa cho sinh viên mang về bài học nào nối với bảng chọn cấu trúc của mạch 6.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 là bài luyện cho các thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên khuôn "đề → chạy tay → kiểm bằng số" là hợp lý. K-TRONG-Q là thuật toán mới, đóng vai bước cải tiến của TRỘN-LẦN-LƯỢT, nên ít nhất phải đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Thực tế phần này đi gần đủ vòng.

| Bước | K-TRONG-Q | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 | s07-01, 04, 06 | s07-08 thiếu Đầu vào/Đầu ra, nhất là giả thiết **tăng nghiêm ngặt** mà s07-09 và s07-09c dùng. Lec12-s05-05 đã có sẵn khuôn này. |
| Ví dụ | data/clean/base, s07-08 | dữ liệu nhỏ | Không có định danh nào bị loại (heap), không có ứng viên nào bị loại (bitmap). |
| Ứng dụng thực tế | **Thiếu** | **Thiếu** | Không nhắc máy tìm kiếm (thẻ tài liệu ở s05-04), không nối về `takes` 400 khối hay về dòng "Finance, lương 80 000: 12,3 ms ✗" ở s06-01b. |
| Tính chất bài toán | s07-09, hai câu | — | **Lệch:** "Lời giải: trộn bằng heap" (ý tưởng) đứng trước hai câu tính chất. |
| Ý tưởng | một dòng, s07-09 | — | Không nói heap chứa gì; điều đó chỉ xuất hiện ở s07-09c và s07-10. |
| Mã giả có hàm con | s07-09 | "Nhắc lại" ở s07-01, s07-04 | Không lệch. |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 5 lượt bấm | s07-02 → s07-05b | Tốt. Riêng s07-02b có thứ tự hiện lệch (xem trên). |
| Cài đặt | **Thiếu** | đã có ở mạch 2, 3 | Thiếu các ý: heap giữ cặp (định danh, ℓ); đọc mỗi danh sách theo khối, cần q bộ đệm. |
| Đánh giá: bất biến | s07-09c | số kiểm | **Lệch nhẹ:** chi phí (s07-09b) đứng trước tính đúng (s07-09c). Bảng hiện một lần, chưa theo lượt bấm. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | O(·) ở s07-09b | 12.13 có ms | Không có con số; bộ nhớ chỉ có "≤ q nút"; không có tốt nhất/xấu nhất. |
| Cải tiến | **Thiếu** | — | Có thể nêu: thay đỉnh; dừng khi heap còn < k phần tử; k = q thì dùng TRỘN giao. |
| Bài tập cuối mạch | s07-10 là bảng tổng kết | — | Không có câu tự kiểm. |

---

## Đề xuất theo trang

### Cần sửa trước hết

**lec12-s07-05: viết lại câu (b) thành một bảng nhỏ "các lần gặp thùng đầy"**

| Chèn | Thùng đầy | g_j | Giá trị băm trong thùng | Luật dừng | Làm gì |
|---|---|---|---|---|---|
| 7 | thùng duy nhất [2, 3, 5] | 0 = g | 010, 011, 101 | không | nhân đôi, tách bit 1 |
| 17 | A [2, 3, 11] | 1 = g | 010, 011, 011 | không | nhân đôi, tách bit 2; lệch; thử lại |
| 19 | C [2, 3, 11] | 2 = g | 010, 011, 011 | không | nhân đôi, tách bit 3 |
| 29 | B [5, 7, 23] | 1 < g = 3 | 101, 111, 111 | không | chỉ tách |

- Kèm một câu: "Ở mỗi lần gặp thùng đầy, g_j < 3 và các giá trị băm chưa trùng hết, nên luật dừng không chạy."
- Ở dòng công thức, viết thêm vế kết luận: "g_j = g: 2^{g−g_j} = 1 mục, không chia được, nên nhân đôi trước".
- Bảng này cũng lấp được lần chèn 11 đang thiếu (A = [2, 3, 11] là thùng đầy ở lần chèn 17).

**lec12-s07-09b: thay "theo q · theo log" bằng con số**
- Một bảng nhỏ, ghi rõ giả thiết "đếm phép so, trường hợp xấu nhất, heap cao ⌊log₂q⌋":

  | q | TRỘN-LẦN-LƯỢT | Heap: LẤY + ĐẨY | Heap: thay đỉnh |
  |---|---|---|---|
  | 32 | ≈ 16,5T | ≲ 15T | ≲ 10T |
  | 1000 | ≈ 500T | ≲ 27T | ≲ 18T |

- Hoặc vẽ thành hai nhóm cột (q = 32, q = 1000), trục là "phép so / T", kèm nhãn "q nhỏ: gần nhau; q lớn: heap thắng ~18 lần". Cột "thay đỉnh" đồng thời là bước *cải tiến* đang thiếu.
- Đổi "≤ q nút" thành "≤ q nút: bộ nhớ O(q)".
- Thêm một trường hợp bị loại. Cách gọn: một dòng "k = 3: mọi đếm = 2 < 3, không xuất gì". Cách trực quan hơn: thêm L(index) = [4]; nhóm 4 có đếm 1, ô "xuất" ghi "loại".

**lec12-s07-09c: hoàn thiện lập luận, hiện theo lượt bấm**
- Mỗi hàng hiện ở một lượt bấm.
- Hàng *bất biến:* "heap chứa đúng phần tử đầu chưa lấy của mỗi danh sách chưa hết". Ví dụ: sau u = 1, heap là (2, data), (2, base), (3, clean).
- Hàng *đếm đúng:* "u ở đỉnh nên mọi đầu danh sách ≥ u; các danh sách đã xếp nên mọi phần tử < u đã ra; vì vậy danh sách nào chứa u thì u là đầu của nó, tức đang trong heap". Ví dụ: "u = 2: data, base trong heap; đầu của clean là 3 > 2".
- Hàng *kết thúc:* "heap rỗng ⇒ theo bất biến, mọi danh sách đã hết; mỗi u ra trong đúng một nhóm".
- Hình "biên" đặt cạnh bảng: ba hàng data, clean, base; các ô đã lấy nằm bên trái một vạch dọc màu cam; các ô ngay bên phải vạch chính là nội dung heap. Nhãn: "mọi ô < u đã ở trái biên, nên mọi bản sao của u nằm ngay tại biên".

**lec12-s07-02b: đặt khối t = ⌈5/2⌉ = 3, P₁P₂P₃ | P₄P₅, K₃ = 19 ngay dưới dòng "TÁCH-NÚT-TRONG"**, cùng lượt bấm 2; dòng TẠO-GỐC-MỚI và câu "Ghi 2 lá…" để sau. Trên hình, đổi "h = 2 → 3" thành "hᵢ = 2 → 3", và phóng to K₁…K₄.

### Ý đồ và dẫn dắt

**lec12-s07-00**
- Thêm một dòng có số: "Mỗi bài kiểm một bất biến bằng một con số; bài cuối: q = 1000 thì ≈ 500T phép so xuống ≲ 27T."
- Hình bốn ô ngang, chia hai nhóm "tìm theo khóa" và "nhiều điều kiện". Mỗi ô có tên bài, một hình nhỏ (cây, bảng địa chỉ, lưới bit, heap) và số kiểm (5 lá ở mức 3; 8 = 2³; S4 ⊇ "từ 80"; đếm 2). Ô heap viền đậm, nhãn "mới".

**lec12-s07-08**
- Thêm: "Đầu vào: q danh sách đảo **tăng nghiêm ngặt**, tổng dài T; k. Đầu ra: các định danh nằm trong ≥ k danh sách, theo thứ tự tăng."
- Thêm một dòng ứng dụng: "máy tìm kiếm trả các trang chứa ít nhất 2 trong 3 từ của truy vấn" (nối với các thẻ tài liệu ở s05-04).
- Đổi O(log(q+1)) thành O(log q), hoặc thêm nửa câu giải thích vì sao là q + 1.

**lec12-s07-09**
- Dòng đầu: "TRỘN-LẦN-LƯỢT (s05-06): D phình tới (i − 1)T/q qua q − 1 lần trộn; tổng **phép so** T(q+1)/2 − T/q; q = 32: ≈ 16,5T, tức mỗi phần tử bị so lại khoảng q/2 lần."
- Sắp lại theo thứ tự tính chất → ý tưởng → mã giả:
  1. Tính chất bài toán: "u thỏa khi và chỉ khi u có mặt trong ≥ k danh sách; danh sách tăng nghiêm ngặt nên chứa u nhiều nhất một lần".
  2. Ý tưởng: "duyệt định danh theo thứ tự tăng; mỗi bước chỉ cần phần tử nhỏ nhất trong q đầu danh sách, nên giữ q đầu đó trong một heap".
  3. Mã giả.

### Các bài luyện

- **lec12-s07-01:** thêm vào "Nhắc lại": "lá tạm [a b c d] → [a b] | [c d], c chép lên (⌈n/2⌉, ⌊n/2⌋)".
- **lec12-s07-02:**
  - Thêm nhãn "lá đầy" dưới [19, 23, 29], để cùng với "gốc đủ 4 con" báo trước rằng lần sau tách cả hai.
  - Thêm các lần chèn không tách bằng chữ xám (2, 3, 5 vào một lá; 11 vào [5, 7]; 19 vào [11, 17]).
- **lec12-s07-03:** đặt câu dự đoán vào chỗ trống phía trên "Lời giải": "Chèn 10: cây có cao thêm không?".
- **lec12-s07-05:** ghi 3 bit nhỏ dưới mỗi khóa trong thùng, làm đậm bit đang xét. Khi đó "tách lệch: A rỗng" tự hiện ra: 2, 3, 11 đều có bit 2 bằng 1.
- **lec12-s07-05b:**
  - Thêm mũi tên từ "trước tách" sang "sau tách", trên mũi tên ghi "bit 2: 5, 29 → 0; 7, 23 → 1".
  - Thêm câu tự kiểm: "Chèn 39 (h = 111) thì sao?". Lời giải ở lượt bấm sau: "E đầy, mọi giá trị băm trùng 111 → luật dừng: nối tràn".
- **lec12-s07-07:**
  - Thêm phản ví dụ: "nếu 7 (75) thuộc Finance: VÀ cho 7, kiểm lương loại 7".
  - Thêm dòng nối với mạch 6: "s06-01b: giao trước 3 khối 12,3 ms; bitmap: 2 khối 8,2 ms; quét 4 khối 4,4 ms. Bảng nhỏ: quét thắng. `takes` 400 khối: 2 lần đọc rời 8,2 ms ≪ quét 44 ms."
- **lec12-s07-10:**
  - Thêm cột "Bài học", mỗi dòng một câu, ví dụ: "cây chỉ cao ở gốc"; "g_j < g thì tách, không nhân đôi"; "khoảng cho ứng viên, phải kiểm"; "heap: một lượt thay q − 1 lần trộn".
  - Thêm một câu tự kiểm, ví dụ "chèn 39 vào bảng băm; k = 3 trong ví dụ heap".
  - Thay câu kết luận bằng một câu nối về bảng chọn cấu trúc của mạch 6.

---

## Điểm mạnh nên giữ

- **s07-02b:** vạch đứt chỉ cắt hàng khóa; P1–P3 "ở lại" và P4–P5 "sang 29" tô hai màu; nhãn "chép: 29 còn ở lá" và "chuyển: 19 rời nút" đặt cạnh nhau; huy hiệu "ghi" trên đúng 5 nút.
- **s07-03:** lá tạm đặt ngay dưới hai lá con; nhánh phải vẽ mờ, nhãn "không đổi"; các nhãn "4 con: dừng" và "8 < 9".
- **s07-05, s07-05b:** gạch dưới bit đang xét ở bảng địa chỉ; nhãn "tách lệch / thử lại"; ngoặc ghi tên thùng dưới tổng (I2).
- **s07-07:** lưới chia khối; nhãn "7, 10: dưới 80" cho thấy tập ứng viên rộng hơn đáp án; màu định vị/truyền khớp với mạch 1 và 6.
- **s07-09b:** heap vẽ theo từng nhóm, khớp với cột "xuất" và với số nhóm khoanh tròn trên các ô đã gạch; nhãn (2) nay đã đủ.
- **s07-09c:** dùng đúng khuôn "Tính đúng" quen thuộc của bài; cột ví dụ xám lấy trực tiếp từ lần chạy tay.

---

## Chấm điểm

Mục Kể lại vẫn còn những chỗ không rút ra được từ trang chiếu:
- ý đồ có số (s07-00);
- quy tắc tách lá (s07-01);
- thời điểm luật dừng được xét, và chuyện gì xảy ra khi chèn thêm vào E (s07-05, s07-05b);
- khi nào bitmap theo khoảng có lợi (s07-07);
- heap thắng bao nhiêu (s07-09b).

Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9.

Ở ý 3, công thức 16,5T và log(q+1) vẫn chưa kể được chỉ từ trang. Nhưng dấu ≪ sai đã bỏ và s07-09c đã gắn ví dụ, nên "Liên kết ví dụ–toán" tăng.

"Cân bằng trực giác–chứng minh" tăng nhờ hàng "duy trì" đã có lý do và cột ví dụ. Hai hàng "đếm đúng" và "kết thúc" vẫn chưa có lý do.

"Mạch dẫn dắt" chỉ tăng nhẹ: s07-00 đã viết lại, nhưng s07-09 vẫn sai thứ tự và s07-02b có thứ tự hiện lệch.

Câu (b) ở s07-05 sai khi đọc theo nghĩa đen, nên "Hiểu trực quan thuật toán" không tăng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
