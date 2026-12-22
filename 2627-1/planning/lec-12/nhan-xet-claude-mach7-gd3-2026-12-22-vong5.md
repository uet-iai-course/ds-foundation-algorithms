# Nhận xét của Claude CLI (thay Codex): mạch 7 "Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 15 trang (lec12-s07-00, lec12-s07-01, lec12-s07-02, lec12-s07-02b, lec12-s07-03, lec12-s07-04, lec12-s07-05, lec12-s07-05b, lec12-s07-06, lec12-s07-07, lec12-s07-08, lec12-s07-09, lec12-s07-09b, lec12-s07-09c, lec12-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-gd3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Đã đọc xong 15 trang, `mach.md`, nhận xét trước và các mạch 4–6; đang viết báo cáo.

# Nhận xét bản chỉnh sửa mạch 7 "Bài tập trên lớp" (lec12-s07), vòng 5

**Tóm tắt.** So với vòng trước, bản này chỉ thêm một trang mới là lec12-s07-09c "Tính đúng: K-TRONG-Q". Mười bốn trang còn lại vẫn như mô tả ở nhận xét trước. Trang mới đáp ứng một phần đề xuất đã nêu ba vòng liền: nay đã có bảng khởi tạo, duy trì, đếm đúng, kết thúc, cùng khuôn với lec12-s04-05 và lec12-s05-03b. Tuy vậy, trang mới có hai chỗ yếu:
- Hàng "duy trì" bỏ mất đúng mắt xích quan trọng nhất: phần tử vừa đẩy vào lớn hơn u, nên không chen vào nhóm của u.
- Đề xuất "đưa con số cụ thể" được thay bằng dấu ≪ giữa một biểu thức O(·) và 16,5T. Phép so này không đúng về hình thức, và với q = 32 thì cũng không đúng về con số.

---

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên đã học mạch 1–6 và chỉ đọc mặt 15 trang của mạch 7.)*

### 1. Ý đồ của phần này

Phần này cho em chạy tay ba cấu trúc đã học trên một bộ dữ liệu nhỏ: chèn mười số nguyên tố vào B+-Tree bậc 4, chèn cũng mười số đó vào bảng băm mở rộng với h(x) = x mod 8, và lọc 12 giảng viên bằng bitmap lương chia bốn khoảng. Mỗi bài kết thúc bằng một con số dùng để kiểm một tính chất. Bài cuối làm lại bài toán "ít nhất k trong q từ khóa" của mạch 5, nhưng thay TRỘN-LẦN-LƯỢT (≈ 16,5T khi q = 32) bằng một heap, có thêm một trang chứng minh tính đúng.

Phần không rút ra được từ trang chiếu (lec12-s07-00):
- Các bài này giúp gì cho vấn đề trung tâm vừa tổng kết ở mạch 6 (bảng `takes` 400 khối, mục tiêu dưới 10 ms).
- Heap thắng TRỘN-LẦN-LƯỢT bao nhiêu. Trang mở đầu vẫn chỉ có câu "bài cuối thay trộn lần lượt bằng heap", và câu "Bốn bài kiểm bất biến của B+-Tree, băm mở rộng, bitmap" nêu bốn bài nhưng chỉ kể ba cấu trúc.

### 2. Từng phương pháp

**a) Chèn vào B+-Tree bậc 4 (lec12-s07-01 → s07-03)**
- *Ý tưởng:* đặt khóa vào lá. Lá thừa thì tách lá và chép khóa đầu của lá mới lên cha. Nút trong thừa con trỏ thì tách nút và chuyển khóa giữa lên. Cây chỉ cao thêm khi gốc tách.
- *Từng bước:* lá tạm 4 khóa chia thành hai lá, khóa 5, 11, 19 lần lượt được chép lên gốc. Khi chèn 31:
  - lá [19, 23, 29, 31] tách, 29 được chép lên;
  - gốc thành nút tạm 5 con trỏ: P1–P3 "ở lại", P4–P5 "sang 29", khóa 19 "rời nút" và thành gốc mới;
  - cây cao từ 2 lên 3, có 5 nút mang huy hiệu "ghi".

  Chèn 10 làm lá [5, 7, 9, 10] tách, 9 được chép lên, cha có 4 con nên dừng. Chèn 8: vì 8 < 9 nên 8 vào lá [5, 7].
- *Vì sao đúng:* cây chỉ cao thêm ở gốc, nên mọi lá luôn cùng mức.
- *Chỗ chưa kể được:*
  - Lá tạm 4 khóa chia 2 | 2 theo quy tắc nào: **không rút ra được từ trang chiếu (lec12-s07-01)**. Em phải nhớ lại mạch 2.
  - Cây thứ ba ở lec12-s07-02 ghi "sau 29" nhưng mang nhãn "chép (lần 23)". Bảng chỉ có 4 trong 10 lần chèn.
  - Ở lec12-s07-10, "cả 5 lá" không khớp với cây cuối cùng có 6 lá.

**b) Băm mở rộng (lec12-s07-04 → s07-05b)**
- *Ý tưởng:* tra thùng theo g bit đầu của h(x). Thùng đầy thì tách thùng theo thêm một bit. Nếu chỉ một mục trỏ tới thùng đó thì phải nhân đôi bảng trước.
- *Từng bước:*
  - Chèn 7: g lên 1, được A = [2, 3] và B = [5, 7].
  - Chèn 17: g lên 2. Cả 2, 3, 11 sang C, A rỗng ("tách lệch"), thử lại thì 17 vào A.
  - Chèn 19: g lên 3. Số 2 ở lại C, còn 3, 11, 19 vào D.
  - Chèn 23: 23 vào B, B đầy.
  - Chèn 29: g_B = 1 < 3 nên chỉ tách thùng; số mục trỏ tới B giảm từ 4 xuống 2.
  - Chèn 31: 31 vào E.
  - Kiểm: 2 + 1 + 1 + 2 + 2 = 8.
- *Chỗ chưa kể được:*
  - Lần chèn 11 không có trên hình (lec12-s07-05).
  - Thùng ghi khóa bằng số thập phân, nên muốn hiểu "tách lệch" em phải dò lại bảng (a).
  - Công thức "g_j = g: 2⁰ = 1" thiếu vế kết luận "nên nhân đôi trước", và hiện trước khi có khung hình mà nó giải thích.
  - E = [7, 23, 31] đầy và cả ba băm ra 111. Chèn thêm một khóa 111 thì sao: **không rút ra được từ trang chiếu (lec12-s07-05b)**.

**c) Bitmap theo khoảng (lec12-s07-06, s07-07)**
- *Ý tưởng:* 11 mức lương gộp thành 4 khoảng. Lấy S4 VÀ Finance được tập ứng viên {2, 9}, rồi đọc bản ghi để kiểm lương.
- *Chỗ chưa kể được:*
  - Quy tắc chung "khoảng chỉ cho tập ứng viên chứa đáp án, nên phải kiểm lại": **không rút ra được từ trang chiếu (lec12-s07-07)**. Trong ví dụ, bước kiểm không loại ai.
  - Trang kết luận "quét 4 khối rẻ hơn", nên em không biết khi nào bitmap theo khoảng có ích, nhất là với bảng 400 khối của mạch 6.

**d) K-TRONG-Q bằng min-heap (lec12-s07-08 → s07-09c), thuật toán mới**
- *Ý tưởng:* heap giữ phần tử đầu chưa lấy của mỗi danh sách. Đỉnh luôn là định danh nhỏ nhất chưa xét, nên các bản sao của nó ra liền nhau và em chỉ việc đếm.
- *Từng bước:*
  1. Dựng heap từ các phần tử đầu, mỗi phần tử kèm tên danh sách của nó.
  2. Xem u ở đỉnh, đặt đếm = 0.
  3. Lấy liên tiếp mọi phần tử có định danh u. Mỗi lần lấy thì tăng đếm và đẩy phần tử kế của danh sách vừa nhả vào heap.
  4. Nếu đếm ≥ k thì xuất u. Lặp lại tới khi heap rỗng.
- *Vì sao đúng (mới, lec12-s07-09c):* lúc đầu heap chứa các phần tử đầu. Lấy ở danh sách ℓ thì đẩy phần tử kế của ℓ vào. Khi u lên đỉnh, mọi phần tử nhỏ hơn u đã ra, nên mọi bản sao của u đều đang trong heap. Heap rỗng nghĩa là đã xét hết.
- *Khác trước:* TRỘN-LẦN-LƯỢT giữ một danh sách đếm D phình dần qua q − 1 lần trộn. Heap duyệt một lượt, mỗi phần tử qua heap đúng một lần.
- *Chỗ chưa kể được:*
  - Vì sao "phần tử < u đã ra": em chỉ suy được khi tự ghép dòng "Đỉnh nhỏ nhất, danh sách đã xếp" ở lec12-s07-09 với hàng "đếm đúng" ở lec12-s07-09c. Trên s07-09c, hai vế chỉ nối nhau bằng một dấu hai chấm.
  - Vì sao phần tử vừa đẩy không chen vào nhóm u: hàng "duy trì" ở lec12-s07-09c không nói. Lý do ("tăng nghiêm ngặt") nằm ở lec12-s07-09, hai trang trước.
  - Heap nhanh hơn bao nhiêu: **không rút ra được từ trang chiếu (lec12-s07-09b, s07-09c)**. Trang chỉ ghi "theo q / theo log" và dấu ≪.
  - Không có định danh nào bị loại: cả ba đều có đếm = 2 ≥ k, nên trên trang dòng "nếu đếm ≥ k" chưa lần nào sai.

### 3. Từng công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| t = ⌈5/2⌉ = 3; P₁,P₂,P₃ \| P₄,P₅; K₃ = 19 (s07-02b) | Nút tạm 5 con trỏ: nút cũ giữ 3 con trỏ đầu, khóa thứ ba rời nút đi lên. | Đủ. |
| 5 = 2hᵢ + 1 (s07-02b) | Mỗi mức cũ ghi 2 nút, cộng 1 gốc mới; đếm được 5 huy hiệu. | Đủ (hình vẫn ghi "h", chữ ghi "hᵢ"). |
| h(x) = x mod 8, 3 bit (s07-04, 05) | Phần dư khi chia 8, viết thành 3 bit, tra bằng g bit đầu. | Đủ. |
| g_j = g: 2^{g−g_j} = 2⁰ = 1 (s07-05) | Chỉ một mục trỏ tới thùng đầy. | Thiếu vế "nên phải nhân đôi". |
| 2^{3−1} = 4 → 2^{3−2} = 2 (s07-05b) | B có 4 mục trỏ tới, sau khi tách còn 2. | Đủ. |
| 2+1+1+2+2 = 8 = 2³ (s07-05b) | Cộng số mục của từng thùng được đủ bảng. | Đủ. |
| 2(4+0,1) = 8,2 > 4+4·0,1 = 4,4 ms (s07-07) | Hai lần đọc rời so với một lần định vị cộng bốn lần truyền. | Đủ. Màu khớp với mạch 4 và 6. |
| T(q+1)/2 − T/q ≈ 16,5T (s07-09, s07-09c) | Tổng số phép so của q − 1 lần trộn khi các danh sách cùng dài T/q. | Từng số hạng đo gì: **không rút ra được từ trang chiếu (lec12-s07-09)**. Phải nhớ lec12-s05-06. |
| O(log(q+1)) (s07-08) | Chi phí một lần LẤY-ĐỈNH hoặc ĐẨY-VÀO. | Vì sao là q + 1: **không rút ra được từ trang chiếu (lec12-s07-08)**. |
| O(q) + O(T log(q+1)) (s07-09b) | (1) dựng heap; (2) T lần lấy đỉnh. | Nhãn (2) bỏ sót T − q lần ĐẨY-VÀO, dù hình có ghi "3 ĐẨY-VÀO". |
| **O(q + T log(q+1)) ≪ … ≈ 16,5T (s07-09c, mới)** | Heap rẻ hơn nhiều so với trộn lần lượt. | **Không rút ra được từ trang chiếu (lec12-s07-09c)**. Vế trái bỏ hằng số, vế phải là số đếm chính xác, nên em không tự kiểm được dấu ≪. Thay q = 32 vào thì log₂33 ≈ 5, mà hằng số không biết. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Lập luận ba bước cho bất biến | s07-09b → nay ở s07-09c | **Làm một phần** | Có đủ các hàng khởi tạo, duy trì, đếm đúng, kết thúc, và đặt sau chạy tay, đúng trình tự. Nhưng hàng "duy trì" thiếu vế "phần tử kế > u vì L[ℓ] tăng nghiêm ngặt". Hàng "đếm đúng" thiếu vế "vì đỉnh nhỏ nhất và các danh sách đã xếp". Không có ví dụ nào gắn vào, trong khi lec12-s04-05 có ("lần so 4: [2,4] < 7 < [11]"). Bảng hiện một lần, không theo lượt bấm. |
| Hình "biên" | s07-09b | Chưa làm | Trang mới chỉ có chữ. |
| Con số q = 32 và q = 1000 | s07-09b | **Làm sai hướng** | Bảng số được thay bằng dấu ≪ (xem mục dưới). Dòng "TRỘN-LẦN-LƯỢT: theo q · heap: theo log" ở s07-09b vẫn còn. |
| Nhãn ĐẨY-VÀO trong (2); bộ nhớ O(q); trường hợp bị loại | s07-09b | Chưa làm | — |
| Bỏ câu "Bất biến" lặp lại | s07-09b | Chưa làm, nay **lặp ba lần** | Bất biến xuất hiện ở s07-09 (hai câu), s07-09b (dòng "Bất biến:") và s07-09c (hàng đầu). |
| Đầu vào/Đầu ra, ứng dụng, log(q+1) | s07-08 | Chưa làm | — |
| Nối lại nghĩa của 16,5T; đảo thứ tự tính chất/ý tưởng | s07-09 | Chưa làm | — |
| Mục đích có số, hình bốn ô | s07-00 | Chưa làm | — |
| Quy tắc tách lá 2 \| 2 | s07-01 | Chưa làm | — |
| Cây "sau 23"; bảng đủ 10 lần chèn | s07-02 | Chưa làm | — |
| Phóng to K₁…K₄; thống nhất hᵢ | s07-02b | Chưa làm | — |
| Câu dự đoán trước lần chèn 10 | s07-03 | Chưa làm | — |
| Luật dừng đủ hai vế ở "Quy ước" | s07-04 | Chưa làm | — |
| Bit dưới khóa; dòng "11 vào A"; vế "nên nhân đôi" | s07-05 | Chưa làm | — |
| Đặt "trước tách" trước "sau tách"; lý do cho (c); câu hỏi khóa 39 | s07-05b | Chưa làm | — |
| "Ứng viên ⊇ đáp án"; phản ví dụ; quy mô `takes` | s07-07 | Chưa làm | — |
| Sửa "cả 5 lá"; cột bài học; câu tự kiểm | s07-10 | Chưa làm | — |

**Kết luận:** trong khoảng 17 nhóm đề xuất, một nhóm được làm một phần (lập luận tính đúng) và một nhóm được làm theo hướng gây hiểu sai (con số so sánh). Các trang về B+-Tree, băm mở rộng, bitmap, cùng trang mở đầu và trang tổng kết, đều không đổi.

---

## Nhận xét riêng về trang mới lec12-s07-09c

**Điểm tốt**
- Trang dùng đúng khuôn "Tính đúng" mà sinh viên đã gặp ở lec12-s04-05 (TRỘN) và lec12-s05-03b (bitmap). Sinh viên nhận ra ngay đây là bước "đánh giá".
- Hàng "đếm đúng" nêu đúng câu then chốt: khi u lên đỉnh, mọi phần tử nhỏ hơn u đã ra, nên mọi bản sao của u đều đang trong heap. Vòng trước, câu này hoàn toàn vắng mặt.
- Vị trí của trang (sau chạy tay, trước tổng kết) đúng với NT-DSFA-14.

**Vấn đề 1: dấu ≪ không đúng cả về hình thức lẫn con số.**
- O(·) đã bỏ hằng số, nên không thể so "≪" với một số đếm chính xác như 16,5T.
- Đếm phép so trong trường hợp xấu nhất với q = 32: heap cao 5 mức, LẤY-ĐỈNH tốn tới 2·5 = 10 phép so, ĐẨY-VÀO tốn tới 5. Tổng là khoảng 15T, so với khoảng 16,5T của trộn lần lượt. Heap chỉ thắng nhẹ. Heap thắng rõ khi q lớn (q = 1000: khoảng 27T so với khoảng 500T), hoặc khi gộp lấy và đẩy thành một phép "thay đỉnh" (q = 32: khoảng 10T).
- Hệ quả: sinh viên học được cách đọc O(·) sai, tức là coi O(T log q) như một con số có thể đặt cạnh 16,5T.

**Vấn đề 2: hàng "duy trì" chỉ nhắc lại mã giả** ("lấy ở ℓ, đẩy phần tử kế của ℓ"). Hàng này không nói vì sao bất biến vẫn đúng và vì sao nhóm u không bị phần tử mới chen vào. Lý do nằm ở lec12-s07-09, cách đó hai trang.

**Vấn đề 3: không gắn với ví dụ.** Ví dụ data/clean/base nằm ngay trang trước nhưng không được dùng. Lec12-s04-05 đã làm mẫu cách gắn: nêu một lần so cụ thể làm minh họa cho bước duy trì.

**Vấn đề 4: trang "Tính đúng" lại chứa một dòng chi phí,** trong khi nhãn chi phí đã có ở lec12-s07-09b. Chi phí bị chia ra hai trang và không trang nào có con số cụ thể.

---

## Trình tự NT-DSFA-14

Ba bài 12.9, 12.11, 12.13 luyện các thuật toán đã đi đủ vòng ở mạch 2, 3, 5, nên khuôn "đề → chạy tay → kiểm bằng số" là hợp lý. K-TRONG-Q là thuật toán mới và là bước cải tiến của TRỘN-LẦN-LƯỢT, nên ít nhất phải đi vòng rút gọn.

| Bước | K-TRONG-Q | Ba bài luyện | Chỗ lệch |
|---|---|---|---|
| Bài toán | s07-08 | s07-01, 04, 06 | s07-08 thiếu Đầu vào/Đầu ra, nhất là giả thiết "tăng nghiêm ngặt" mà s07-09 và s07-09c dùng. Lec12-s05-05 đã có sẵn khuôn này. |
| Ví dụ | data/clean/base | dữ liệu nhỏ | Không có định danh nào bị loại (heap), không có ứng viên nào bị loại (bitmap). |
| Ứng dụng thực tế | **Thiếu** | **Thiếu** | Không nhắc máy tìm kiếm (thẻ tài liệu ở s05-04), không nối về `takes` 400 khối. |
| Tính chất bài toán | s07-09, hai câu | — | **Lệch:** "Lời giải: trộn bằng heap" (ý tưởng) đứng trước hai câu tính chất, và hai câu đó là tính chất của thuật toán chứ không phải của bài toán. |
| Ý tưởng | một dòng ở s07-09 | — | Không nói heap chứa gì. |
| Mã giả có hàm con | s07-09 | "Nhắc lại" ở s07-01 | Không lệch. |
| Chạy tay ngay sau mã giả, hiện dần | s07-09b, 5 lượt bấm | s07-02 → 05b | Tốt. Riêng s07-05: công thức g_j = g hiện trước các khung mà nó giải thích. |
| Cài đặt | **Thiếu** | đã có ở mạch 2, 3 | Thiếu ý: cặp (định danh, ℓ) trong heap, phép "thay đỉnh", đọc danh sách theo khối. |
| Đánh giá: bất biến và cách giữ | **Mới có ở s07-09c**, còn thiếu lý do ở hàng duy trì | có số kiểm | Bảng không hiện theo lượt bấm, không gắn ví dụ. Bất biến lặp ba lần. |
| Đánh giá: thời gian, bộ nhớ, trường hợp | O(·) và dấu ≪ | 12.9, 12.13 có chi phí | Thiếu con số, thiếu bộ nhớ O(q), thiếu tốt nhất/xấu nhất. Dấu ≪ không đúng ở q = 32. |
| Cải tiến | **Thiếu** | — | Thay đỉnh; k = q thì dùng giao; q nhỏ thì hai cách xấp xỉ nhau. |
| Bài tập cuối mạch | s07-10 chỉ là bảng tổng kết | — | Không có câu tự kiểm. |

---

## Vấn đề và đề xuất theo trang

### Cần sửa trước hết

**lec12-s07-09c: hoàn thiện chứng minh, bỏ dấu ≪**
1. Viết lại các hàng và cho hiện theo lượt bấm, mỗi hàng một lượt, mỗi hàng kèm một ví dụ in xám lấy từ s07-09b:
   - *bất biến:* "mỗi danh sách chưa hết có đúng một phần tử trong heap, là phần tử đầu chưa lấy của nó". Ví dụ: sau u = 1, heap là (2, data), (2, base), (3, clean).
   - *khởi tạo:* VUN-HEAP q phần tử đầu, nên bất biến đúng ngay từ đầu.
   - *duy trì:* "lấy (u, ℓ), đẩy phần tử kế của L[ℓ]. **Phần tử này > u vì L[ℓ] tăng nghiêm ngặt**, nên không chen vào nhóm u, và đỉnh không giảm." Ví dụ: lấy (1, clean), đẩy (3, clean), 3 > 1.
   - *đếm đúng:* "u ở đỉnh, nên mọi đầu danh sách ≥ u. Các danh sách đã xếp, nên mọi phần tử < u đã ra. Vì vậy danh sách nào chứa u thì u đang là đầu của nó, tức đang trong heap, và đếm = số danh sách chứa u." Ví dụ: u = 2: (2, data) và (2, base) cùng trong heap; clean không chứa 2, đầu của clean là 3.
   - *kết thúc:* heap rỗng khi mọi danh sách đã hết; mỗi u được xét trong đúng một nhóm.
2. Thay dòng ≪ bằng một bảng nhỏ hoặc biểu đồ cột, ghi rõ giả thiết "đếm phép so, trường hợp xấu nhất, heap cao ⌊log₂q⌋":

   | q | TRỘN-LẦN-LƯỢT | Heap: LẤY + ĐẨY | Heap: thay đỉnh |
   |---|---|---|---|
   | 32 | ≈ 16,5T | ≲ 15T | ≲ 10T |
   | 1000 | ≈ 500T | ≲ 27T | ≲ 18T |

   Có thể vẽ thành hai nhóm cột (q = 32 và q = 1000), mỗi nhóm ba cột, trục là "phép so / T". Kèm nhãn "q nhỏ: gần nhau; q lớn: heap thắng hơn 18 lần". Bảng này trả lời trung thực câu "nhanh hơn bao nhiêu", và lấp luôn bước "cải tiến" (thay đỉnh).
3. Hình "biên" đặt cạnh bảng: ba hàng data, clean, base; các ô đã lấy ở bên trái một vạch dọc màu cam; các ô ngay bên phải vạch chính là nội dung heap. Nhãn: "mọi ô < u đã ở trái biên, nên mọi bản sao của u nằm ngay tại biên". Đây là cách chứng minh hàng "đếm đúng" bằng hình.

**lec12-s07-09b**
- Bỏ dòng "Bất biến: …", vì đã có ở s07-09c.
- Thay "TRỘN-LẦN-LƯỢT: theo q · heap: theo log" bằng một dòng chuyển trang: "q = 32: ≈ 16,5T so với ≲ 15T; xem s07-09c".
- Đổi nhãn (2) thành "T lần LẤY-ĐỈNH, T − q lần ĐẨY-VÀO". Đổi "≤ 3 nút" thành "≤ q = 3 nút: bộ nhớ O(q)".
- Thêm một trường hợp bị loại. Cách gọn nhất: dòng "k = 3: mọi đếm = 2 < 3, không xuất gì". Cách trực quan hơn: thêm L(index) = [4], nhóm 4 có đếm 1, ô "xuất" ghi "loại".

**lec12-s07-09: thứ tự và nghĩa của 16,5T**
- Dòng đầu: "TRỘN-LẦN-LƯỢT (s05-06): D phình tới (i − 1)T/q qua q − 1 lần trộn; q = 32: ≈ 16,5T".
- Sắp lại theo thứ tự:
  1. Tính chất bài toán: "u thỏa khi và chỉ khi u có mặt ở ≥ k danh sách; mỗi danh sách tăng nghiêm ngặt nên chứa u nhiều nhất một lần".
  2. Ý tưởng: "duyệt định danh theo thứ tự tăng; mỗi bước chỉ cần phần tử nhỏ nhất trong q đầu danh sách, nên giữ q đầu đó trong một heap".
  3. Mã giả.

**lec12-s07-08**
- Thêm: "Đầu vào: q danh sách đảo **tăng nghiêm ngặt**, tổng dài T; k. Đầu ra: các định danh nằm trong ≥ k danh sách, theo thứ tự tăng."
- Thêm một dòng ứng dụng: máy tìm kiếm trả các trang chứa ít nhất 2 trong 3 từ của truy vấn (nối với thẻ tài liệu ở s05-04).
- Đổi O(log(q+1)) thành O(log q), hoặc thêm nửa câu giải thích.

**lec12-s07-00**
- Thêm một dòng có số: "Mỗi bài kiểm một tính chất đã chứng minh ở mạch 2, 3, 5 bằng một con số; bài cuối: q = 1000 thì ≈ 500T xuống ≲ 27T."
- Hình bốn ô ngang, mỗi ô một bài kèm tính chất của nó. Ô heap viền đậm, nhãn "mới".

### Các trang khác (như vòng trước, vẫn cần làm)

- **lec12-s07-01:** thêm vào "Nhắc lại": "lá tạm [a b c d] → [a b] | [c d], c chép lên".
- **lec12-s07-02:**
  - Đổi cây thứ ba thành "sau 23" để khớp với nhãn "chép (lần 23)". Cây "sau 29" vẽ nhỏ, thêm nhãn "lá đầy và gốc đủ 4 con: lần sau tách cả hai".
  - Thêm các lần chèn không tách bằng chữ xám, để bảng đủ 10 dòng.
- **lec12-s07-02b:** phóng to K₁…K₄; đổi "h = 2 → 3" trên hình thành "hᵢ = 2 → 3".
- **lec12-s07-03:** thêm câu dự đoán vào cột trái đang trống: "Chèn 10: cây có cao thêm không?".
- **lec12-s07-04:** ghi đủ hai vế của luật dừng ở dòng "Quy ước".
- **lec12-s07-05:**
  - Ghi 3 bit nhỏ dưới mỗi khóa trong thùng và làm đậm bit đang xét.
  - Thêm dòng xám "chèn 11 → A = [2, 3, 11], đầy".
  - Viết công thức thành "… = 1 mục, nên nhân đôi trước", và cho hiện cùng khung "chèn 17".
- **lec12-s07-05b:**
  - Đặt "trước tách" bên trái "sau tách", nối bằng mũi tên.
  - Câu (c) thêm lý do: "vì luật dừng chưa lần nào chạy".
  - Thêm câu tự kiểm: "chèn 39 (111) thì sao?".
- **lec12-s07-07:**
  - Thêm quy tắc "khoảng chứa trọn điều kiện thì bitmap cho tập ứng viên ⊇ đáp án".
  - Thêm phản ví dụ "nếu 7 (75) thuộc Finance thì bước kiểm loại 7".
  - Thêm dòng quy mô: "`takes` 400 khối: 2 lần đọc rời 8,2 ms ≪ quét 44 ms".
- **lec12-s07-10:**
  - Sửa "cả 5 lá" thành "sau 31: cả 5 lá ở mức 3".
  - Ở dòng 12.15, ô "Số kiểm" đang kiểm chi phí ("6 lần LẤY-ĐỈNH bằng T") chứ không kiểm tính chất ở cột bên cạnh. Đổi thành một số kiểm đúng bất biến, ví dụ "heap luôn ≤ 3 = q nút; u = 2: data, base cùng trong heap, đếm 2".
  - Thêm cột "bài học / chi phí" và một câu tự kiểm.

---

## Điểm mạnh nên giữ

- **s07-02b:** vạch đứt chỉ cắt hàng khóa; P1–P3 "ở lại" và P4–P5 "sang 29" tô hai màu; huy hiệu "ghi" trên đúng 5 nút; các bước ①–⑥ đúng tên hàm con.
- **s07-03:** lá tạm đặt đúng chỗ; nhánh phải vẽ mờ với nhãn "không đổi"; các nhãn "4 con: dừng" và "8 < 9".
- **s07-05, s07-05b:** bit đang xét được gạch dưới; nhãn "tách lệch / thử lại"; B cũ tô xám; ngoặc ghi tên thùng dưới tổng (I2).
- **s07-07:** lưới chia khối; màu định vị/truyền khớp mạch 4 và 6.
- **s07-09b:** heap vẽ theo từng nhóm, khớp với cột "xuất" và số nhóm trên các ô đã gạch.
- **s07-09c:** chọn đúng khuôn "Tính đúng" quen thuộc của bài và đặt đúng chỗ trong trình tự.

---

## Chấm điểm

Mục Kể lại vẫn còn những chỗ không rút ra được từ trang chiếu: ý đồ có số (s07-00), quy tắc tách lá (s07-01), luật dừng thật sự chạy (s07-05b), quy tắc "ứng viên ⊇ đáp án" (s07-07), mức thắng của heap (s07-09b, s07-09c). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9.

Ở ý 3, công thức 16,5T, log(q+1) và dấu ≪ mới đều chưa kể được chỉ từ trang. Dấu ≪ còn là một khẳng định sai ở q = 32, nên "Liên kết ví dụ–toán" giảm nhẹ.

"Cân bằng trực giác–chứng minh" tăng nhờ trang s07-09c, nhưng hàng duy trì còn thiếu lý do và bảng không gắn ví dụ. Các tiêu chí còn lại không đổi.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
