# Nhận xét của Claude CLI (thay Codex): mạch 2 "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b`; 13 trang (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,8; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,8; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa mạch 2: Sắp xếp quan hệ lớn hơn bộ nhớ (lec13-s02-00 → lec13-s02-12)

**Kết luận chính:** tôi đã so 13 ảnh và `mach.md` với trạng thái mà `nhan-xet-truoc.md` mô tả. **Tôi không thấy thay đổi nào trên mặt trang.** Chữ, công thức, hình, lượt bấm, khung viền đậm ở s02-07, chỗ chật ở s02-11 và chữ "lượt trộn j" đều y như cũ. Vì vậy mọi đề xuất còn mở của vòng trước vẫn còn mở. Báo cáo này kiểm lại từ đầu, chỉ ra thêm một chỗ sai nhỏ (s02-09) và viết sẵn chữ để dán vào trang.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên, chỉ đọc ảnh và chữ trên trang. Từ mạch 1 tôi đã biết:*
- *công thức chi phí b·t_T + S·t_S, với t_T = 0,1 ms, t_S = 4 ms (s01-02);*
- *mô hình "khối liền: một lần định vị" và dãy 12 bản ghi với M = 3 (s01-06);*
- *sắp bảng đăng ký học 400 khối qua chỉ mục tốn 41 000 ms, còn quét liền chỉ 44 ms (s01-08).*

### 1. Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ. Đi theo chỉ mục thì mỗi bản ghi tốn một lần định vị, nên rất chậm. Đọc các khối nằm liền nhau thì rẻ hơn khoảng 37 lần: 44 ms so với 400 · (t_S + t_T) = 1 640 ms (s02-02). Vì vậy cần một cách sắp chỉ đọc ghi theo khối, mỗi khối vài lần.

Phần này đi từ thuật ngữ và tính chất, qua ý tưởng "cắt thành đoạn M khối rồi trộn M − 1 đoạn một lúc", mã giả và hai ví dụ chạy tay, tới tính đúng và chi phí. Cuối phần, với bảng 400 khối: M = 3 tốn 25 752 ms, M = 25 chỉ tốn 1 848 ms.

→ **Kể lại được trọn vẹn từ mặt trang.**

### 2. Từng thuật toán

**a) Sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN)**

- *Ý tưởng:* sắp từng phần vừa bộ nhớ thành đoạn, rồi trộn nhiều đoạn một lúc để số đoạn giảm nhanh.
- *Từng bước:*
  1. Nếu cả bảng vừa bộ nhớ thì sắp một lần rồi thôi.
  2. Nếu không, mỗi lần đọc M khối liền nhau, sắp trong bộ nhớ, ghi liền ra thành một đoạn. Làm tới hết bảng thì được D đoạn.
  3. Khi còn nhiều hơn M − 1 đoạn: gom các đoạn liền nhau thành nhóm M − 1 đoạn (nhóm cuối có thể ít hơn), trộn mỗi nhóm thành một đoạn mới. Đó là một lượt.
  4. Khi còn không quá M − 1 đoạn, trộn lần cuối và đưa thẳng kết quả ra, không ghi đĩa.
- *Vì sao giải được vấn đề:*
  - Mỗi lượt đọc và ghi cả bảng theo khối.
  - Mỗi lượt chia số đoạn cho M − 1. Hai thang số ở s02-03 cho thấy rõ: 134 → 1 mất 8 lượt, còn 16 → 1 chỉ mất 1 lượt.
  - Phải có ít nhất 2 đường thì số đoạn mới giảm. Với M = 2, số đoạn đứng yên (s02-09).
- *Khác cách qua chỉ mục:* trả giá theo khối và theo lượt, không theo từng bản ghi.
- *Vì sao trong lượt trộn mỗi khối tốn một lần định vị:* tôi chỉ ghép ra được khi đặt ba trang cạnh nhau. Hình s02-03 có vùng "đoạn mới" riêng. Bảng s02-07 cho thấy lấy-ghi và nạp xen kẽ nhau. Dòng "Trực quan" ở s02-10 nói "đọc, ghi xen kẽ". Nhưng **không trang nào vẽ đầu đĩa nhảy giữa L₁, L₂ và vùng ra**. Ý này **không rút ra được trực tiếp từ trang chiếu (lec13-s02-07).**
- *Chỗ hụt:*
  - **Tốt nhất, xấu nhất, trung bình:**
    - s02-07 viết "12 định vị, mô hình xấu nhất". Tự đếm, tôi ra 11, vì e16 và g24 được ghi liền nhau.
    - s02-11 lại viết "Không phụ thuộc thứ tự đầu vào". Nếu 12 là xấu nhất thì số định vị *có* phụ thuộc đầu vào.
    - Trang không tách hai ý: số lần truyền và số lượt cố định, còn số định vị chỉ là chặn trên.
    - **Không rút ra được từ trang chiếu (lec13-s02-10, lec13-s02-11).**
  - **Bộ nhớ, đĩa tạm và chi phí CPU** của thuật toán chính: **không rút ra được từ trang chiếu (lec13-s02-10).**
  - **Lượt cuối "chuyển thẳng" bằng cách nào:** hai lời gọi TRỘN-NHIỀU-ĐƯỜNG ở s02-04 giống hệt nhau, chỉ khác chú thích. **Mã giả không thể hiện (lec13-s02-04, lec13-s02-06).**
  - **Điều kiện dừng:** s02-09 ghi kết thúc là "còn 1". Nhưng vòng lặp ở s02-04 dừng khi còn **≤ K** đoạn, chứ không phải 1. Tôi phải tự hiểu là "lượt cuối trộn ≤ K đoạn thành 1". **Trang tính đúng lệch với mã giả (lec13-s02-09).**

**b) Trộn nhiều đường (TRỘN-NHIỀU-ĐƯỜNG)**

- *Ý tưởng:* các đoạn đã sắp, nên bản ghi nhỏ nhất còn lại luôn nằm ở đầu một đoạn. Heap giữ các đầu đoạn đó (chú thích dòng 2, s02-06).
- *Từng bước:*
  1. Đọc khối đầu của mỗi đoạn và vun heap.
  2. Lấy đỉnh heap bỏ vào khối ra. Khối ra đầy thì ghi đĩa (lượt cuối: chuyển thẳng ra).
  3. Nếu khối của đoạn vừa lấy đã hết thì nạp khối kế của đoạn đó, rồi đẩy bản ghi kế của đoạn vào heap.
  4. Lặp tới khi heap rỗng.

  Bảng s02-07 cho tôi theo dõi trọn 6 bản ghi.
- *Vì sao đúng:* heap luôn giữ bản ghi nhỏ nhất chưa lấy của mỗi đoạn, nên đỉnh heap là nhỏ nhất toàn cục (Mệnh đề, s02-06).
- *Khác TRỘN hai dãy (s01-02):* trộn q dãy cùng lúc, mỗi dãy chỉ giữ một khối trong bộ nhớ.
- *Chỗ hụt:*
  - **Vì sao dùng heap mà không dò lần lượt q đầu đoạn:** trang không có gì để so với O(log(q+1)). Ngoài ra "q + 1" trùng với "q + 1 khối bộ nhớ" ở cột phải, nên tôi tưởng heap có q + 1 phần tử. **Không rút ra được từ trang chiếu (lec13-s02-06).**
  - **Vì sao khóa trùng thì heap phải giữ "(khóa, đoạn, bản ghi)":** **không rút ra được từ trang chiếu (lec13-s02-08).**
  - **Khung viền đậm** ở cả cột "Lấy, ghi" và ô nạp đầu tiên (s02-07) không có chú giải. Nếu nó đánh dấu lần truy cập đĩa thì sao các ô nạp d31, c33, e16, g24 lại không có khung? **Không rút ra được (lec13-s02-07).**

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Trang / chỗ hụt |
|---|---|---|
| D = ⌈b_r/M⌉ | Mỗi lần đọc M khối được một đoạn. Đoạn cuối có thể ngắn hơn, nên làm tròn lên. | s02-03: kể được. s02-02 vẫn viết "đoạn đầu", dễ đọc thành "đoạn thứ nhất". |
| p = ⌈log_{M−1} D⌉ | Số lần chia số đoạn cho M − 1 cho tới khi còn 1, kể cả lượt cuối. | s02-03 (có nhãn p), s02-05 (⌈log₂4⌉ = 2): kể được. Thang ghi "÷2" nhưng 67 → 34 và 17 → 9 là làm tròn lên; **trang không nói vì sao có ⌈ ⌉**. |
| 400 · (t_S + t_T) = 1 640 | Mỗi khối rải rác tốn một lần định vị và một lần truyền. | s02-02: kể được. |
| Truyền b_r(2p + 1) | Tạo đoạn đọc ghi cả bảng; p − 1 lượt giữa cũng đọc ghi cả bảng; lượt cuối chỉ đọc. | s02-10, khớp 60 ở s02-05: kể được. |
| Định vị 2⌈b_r/M⌉ + b_r(2p − 1) | Tạo đoạn: mỗi đoạn 2 lần (đọc liền, ghi liền). Lượt trộn: mỗi khối một lần. | Kể được, khớp 44. Nhưng dòng Mô hình ở s02-10 **không ghi "xấu nhất"**, dù s02-07 có ghi. |
| Bộ đếm 24·8 → 48·32 → 60·44 | Số truyền và định vị cộng dồn qua các pha. | s02-05: +24·+24 và +12·+12 có lời. **+8 không có lời** (= 4 đoạn × 2), phải đợi tới s02-10. |
| T = 0,1 b + 4 S | Đổi số truyền và định vị ra mili giây. | s02-11: kể được. |
| 20·19 = 380 < 400 ≤ 420 = 21·20 | M = 20 chưa đủ một lượt, M = 21 thì đủ. | Kể được nhưng phải tự nối. Bất đẳng thức nằm chung dòng với T và đứng *trên* câu Nhận xét mà nó chứng minh. Ý "D ≤ K" không được ghi ra (s02-11). |
| K ≥ 2: ⌈D/K⌉ < D; M = 2: ⌈D/1⌉ = D | Có ít nhất 2 đường thì số đoạn giảm; 1 đường thì đứng yên. | s02-09: kể được. Thiếu chữ "⇒ vòng lặp không dừng ⇒ đòi M ≥ 3". |
| O(log(q+1)) | Chi phí một lần lấy đỉnh heap. | Không có tổng CPU, không có cách so; dễ lẫn với q + 1 khối (s02-06). |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái vòng này | Ghi chú |
|---|---|---|
| s02-10: "xấu nhất", bộ nhớ, CPU, tốt/xấu/trung bình (ưu tiên 1) | **Chưa làm** | Trang giữ nguyên. Đây vẫn là chỗ lệch trình tự lớn nhất. |
| s02-08: viết lại thành điểm cài đặt thật (ưu tiên 2) | **Chưa làm** | Ba vòng liền không đổi. Ba trên bốn dòng lặp lại mã giả hoặc mô hình chi phí. |
| s02-06: khung độ phức tạp, O(log q), so với dò tuần tự | **Chưa làm** | |
| s02-07: cột "Đĩa", xử lý khung viền đậm | **Chưa làm** | Khung viền đậm vẫn không có chú giải. |
| s02-11: tách dòng công thức ghép, bớt chữ | **Chưa làm** | Tiêu đề vẫn chạm mũi tên ▲; dòng Nhận xét sát chân trang. |
| s02-02: "đoạn ban đầu", lý do dòng 3 | **Chưa làm** | |
| s02-03: làm tròn lên, thu hình | **Chưa làm** | Nhãn "1 lượt" vẫn chạm chân trang. |
| s02-04: tham số đích, chữ "j" | **Chưa làm** | |
| s02-05: lời cho +8 | **Chưa làm** | |
| s02-09: dẫn về Mệnh đề, câu sau M = 2 | **Chưa làm** | Thêm lỗi mới phát hiện: "còn 1" lệch điều kiện vòng lặp (xem dưới). |
| s02-12: câu luyện công thức | **Chưa làm** | |

Các sửa của những vòng trước vẫn giữ nguyên và vẫn tốt: 4,1 = t_S + t_T, nhãn p, T = 0,1b + 4S, ngưỡng M ≥ 21, "mô hình xấu nhất", phi ví dụ M = 2. Vì trang không đổi nên điểm cũng không đổi (xem cuối báo cáo).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Ở đâu | Đánh giá |
|---|---|---|
| Bài toán → ví dụ → ứng dụng | s01-06…s01-08, s01-11; s02-01 nhắc lại | Đúng: ứng dụng nêu một lần ở mạch 1, mạch 2 không lặp lại. |
| Tính chất (có chứng minh) | s02-02 | Dòng 1 có phép tính; dòng 4 được thang ở s02-03 minh họa. **Lệch nhẹ:** dòng 2 và 3 chỉ khẳng định, không có lý do. |
| Ý tưởng | s02-03 | Tốt. Công thức p (thuộc phần đánh giá) đứng trước hình, chấp nhận được vì có thang đi kèm. |
| Mã giả chính, hàm con có tên | s02-04 | Đủ hàm con và trường hợp biên. **Lệch:** TRỘN-NHIỀU-ĐƯỜNG được gọi nhưng hai trang sau mới định nghĩa. Hai lời gọi không phân biệt đích ghi. Chú thích "j" không có biến trong mã. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s02-05 | Đúng. |
| Thuật toán phụ, vòng rút gọn | s02-06, s02-07 | **Lệch:** (1) ý tưởng chỉ có dạng chú thích; (2) độ phức tạp rải ở ba chỗ, chưa gom; (3) s02-07 là một ví dụ chạy tay đầy đủ, vượt khuôn rút gọn (xem đề xuất s02-07). |
| Cài đặt | s02-08 | **Lệch về nội dung:** đúng chỗ nhưng không có điểm cài đặt nào mới. |
| Đánh giá: bất biến | s02-09 | Có khởi tạo, duy trì, kết thúc. **Sai nhỏ:** "kết thúc: còn 1" lệch với điều kiện vòng lặp "≤ K". Dòng duy trì chưa dẫn về Mệnh đề trộn. |
| Đánh giá: thời gian, bộ nhớ; tốt/xấu/trung bình | s02-10, s02-11 | Có I/O. **Thiếu** bộ nhớ, đĩa tạm, CPU. Tốt/xấu/trung bình chỉ có nửa câu, nằm **sai chỗ** (trang ví dụ s02-11), **không có lý do**, và trái với "mô hình xấu nhất" ở s02-07. |
| Cải tiến | mạch 3 | Đúng; câu "Định vị chiếm 97%" ở s02-11 là cầu nối tự nhiên sang đó. |
| Bài tập cuối mạch | s02-12 | Có, nhưng chỉ luyện chạy tay, không luyện công thức. |

**Ràng buộc khác:**
- **Fragment:** chỉ có ở s02-05 và s02-07, đều là ví dụ chạy tay ngay sau listing: đúng quy tắc.
- **Số trang:** mọi đề xuất dưới đây sửa tại chỗ, **không thêm trang**, nên vẫn đúng trần 72. Chỗ trống dùng được:
  - s02-06: cột phải, dưới Mệnh đề;
  - s02-08: nửa phải và nửa dưới;
  - s02-09: dưới công thức;
  - s02-10: dưới dòng "Trực quan".
- s02-11 thì ngược lại: phải **bớt** chữ.

---

## Vấn đề và đề xuất theo trang

### lec13-s02-10 (ưu tiên 1: đánh giá cho đủ)
- Dòng Mô hình, viết lại: "b_r > M; một khối đệm mỗi đoạn; lượt trộn: mỗi khối một lần định vị (**xấu nhất**; s02-07: thực tế 11 ≤ 12)."
- Đổi "(2) *lượt trộn j*" thành "(2) *lượt trộn giữa*".
- Thêm ba dòng dưới "Trực quan" (trang còn đủ chỗ):
  - **Bộ nhớ:** M khối (M − 1 vào, 1 ra). Đĩa tạm ≤ 2b_r khối, vì đoạn mới ghi sang vùng khác và hai vùng luân phiên.
  - **CPU:** tạo đoạn O(n_r log(M f_r)); mỗi lượt trộn O(n_r log K); tổng cỡ O(n_r log n_r).
  - **Tốt nhất = xấu nhất = trung bình** về số lần truyền và số lượt, vì D và p chỉ phụ thuộc b_r và M. Riêng số định vị: công thức là xấu nhất, thực tế ít hơn khi ghi liền nhau. Kể cả đầu vào đã sắp vẫn tốn đủ p lượt; mạch 3 sẽ sửa điều này.
- Câu cuối thay cho "Không phụ thuộc thứ tự đầu vào" ở s02-11, và gỡ luôn mâu thuẫn với s02-07.

### lec13-s02-08 (ưu tiên 2: cài đặt thật)
Bỏ hai dòng "b_r ≤ M" và "Lượt cuối", vì mã giả đã có. Chuyển dòng "Đọc, ghi một khối: một lần định vị" sang dòng Mô hình của s02-10. Thay bằng:
1. **Vùng đĩa tạm:** L chỉ lưu (khối đầu, số khối) của mỗi đoạn. Đoạn mới ghi sang vùng khác với đoạn cũ, hai vùng luân phiên qua các lượt.
2. **Lượt cuối là một bộ lặp:** mỗi khi phép toán kế (ví dụ kết nối trộn ở mạch 5) xin một bản ghi thì lấy một đỉnh heap. Không có khối nào được ghi ra đĩa.
3. **Khóa trùng:** heap so theo cặp (khóa, i), với i là số đoạn, đúng như (t, i) trong mã giả và cột "(1)", "(2)" ở s02-07. Lý do: thứ tự lấy ra được xác định rõ, và bản ghi cùng khóa giữ đúng thứ tự đoạn.

### lec13-s02-06 (thuật toán phụ, vòng rút gọn)
- Đổi chú thích thành `▷ O(log q)` cho khỏi lẫn với "q + 1 khối".
- Bỏ dòng cuối của listing ("▷ bộ nhớ q + 1 khối; mỗi khối đọc một lần"). Thêm khung **Chi phí** ngay dưới Mệnh đề ở cột phải:
  - I/O: mỗi khối đọc 1 lần, ghi 1 lần (lượt cuối: không ghi).
  - Bộ nhớ: q khối vào + 1 khối ra; với q = K thì đúng bằng M (khớp hình s02-03).
  - So sánh: O(n log q). Nếu dò lần lượt q đầu đoạn thì tốn O(nq). Với q = 24: heap cao khoảng 5 tầng, so với 23 phép so mỗi bản ghi.
- Rút bullet 2 của Mệnh đề vào khung Chi phí, giữ bullet "đầu ra không giảm".

### lec13-s02-04
- `TRỘN-NHIỀU-ĐƯỜNG(L, ra)   ▷ lượt cuối: không ghi đĩa`
- Trong MỘT-LƯỢT-TRỘN: `đoạn mới ← TRỘN-NHIỀU-ĐƯỜNG(nhóm, đĩa)`
- Ở s02-06, đổi chữ ký thành `TRỘN-NHIỀU-ĐƯỜNG(L₁, …, L_q, đích)` và dòng "khối ra đầy: gửi tới đích".
- Đổi `▷ lượt trộn j` thành `▷ một lượt trộn`, và sửa đồng bộ "lượt j" ở s02-09 và s02-10.

### lec13-s02-07 (trực quan hóa chỗ hụt nhất)
- **Lệch khuôn rút gọn:** đây là ví dụ chạy tay đầy đủ của thuật toán phụ. Đề xuất giữ trang, nhưng đổi vai trò cho rõ: nó là **phóng to lượt 1 của s02-05** và là nguồn của dòng "mỗi khối một lần định vị" trong chi phí thuật toán chính. Tiêu đề: "Ví dụ: phóng to lượt 1, đầu đĩa nhảy giữa L₁, L₂ và vùng ra".
- **Thêm cột "Đĩa · định vị cộng dồn"**, hiện cùng từng hàng (vẫn là fragment của ví dụ chạy tay nên được phép):

  | Hàng | Đĩa | Định vị |
  |---|---|---|
  | nạp đầu | đọc L₁, đọc L₂ | 2 |
  | a19 | ghi Ra, đọc L₁ | 4 |
  | b14 | ghi Ra, đọc L₂ | 6 |
  | c33 | ghi Ra, đọc L₂ | 8 |
  | d31 | ghi Ra, đọc L₁ | 10 |
  | e16 | ghi Ra | 11 |
  | g24 | ghi Ra, liền khối trước | 11 (mô hình: 12) |

- **Khung viền đậm:** bỏ ở trạng thái cuối. Nếu muốn giữ để đánh dấu truy cập đĩa thì phải đóng khung mọi ô có I/O và thêm chú giải.
- **Dòng kết:** "Đọc 6, ghi 6: 12 lần truyền. Mô hình tính 12 lần định vị (xấu nhất); ở đây e16, g24 ghi liền nên thực tế 11."

### lec13-s02-11
- Bỏ dòng công thức ghép.
  - Dưới bảng ghi chú thích nhỏ: "ms = 0,1 · truyền + 4 · định vị".
  - Nhận xét viết lại: "Một lượt khi D ≤ K, tức b_r ≤ M(M − 1): M = 20: 380 < 400, chưa đủ; M = 21: 400 ≤ 420, đủ."
- Bỏ "Không phụ thuộc thứ tự đầu vào" (đã chuyển sang s02-10).
- Thu biểu đồ khoảng 15% để tiêu đề và dòng Nhận xét có khoảng thở. Giữ "Định vị chiếm 97% khi M = 3" làm cầu nối sang s03-00.

### lec13-s02-09
- Kết thúc: "còn ≤ K đoạn: lượt cuối trộn thành một dãy theo A" (khớp điều kiện vòng lặp ở s02-04).
- Duy trì: "đoạn mới sắp (Mệnh đề, s02-06); mỗi đoạn cũ vào đúng một nhóm ⇒ rời nhau, phủ r".
- Sau công thức M = 2, thêm: "⇒ vòng lặp không dừng ⇒ đầu vào đòi M ≥ 3 (s02-04)".

### lec13-s02-03
- Đổi nhãn mũi tên thành "⌈÷2⌉", kèm chữ nhỏ dưới 67 → 34: "số lẻ: đoạn thừa đi một mình (nhóm cuối < K)". Nhờ vậy dấu ⌈ ⌉ trong p gắn được với dòng "nhóm cuối có thể ít hơn K" của mã giả.
- Thu hình khoảng 10% để nhãn "1 lượt" rời chân trang.

### lec13-s02-02
- Dòng 2 và 4: đổi "đoạn đầu" thành "đoạn ban đầu".
- Dòng 3, cột phải: "đoạn đã sắp ⇒ nhỏ nhất chưa lấy nằm ở đầu đoạn ⇒ một khối mỗi dãy".

### lec13-s02-05
- Dưới "+24 · +8" thêm chữ nhỏ "4 đoạn × (đọc liền + ghi liền)", hiện cùng hàng tạo đoạn.

### lec13-s02-12
- Thêm (b): "Tính D, K, p, số truyền và định vị theo s02-10." Đáp số 4, 2, 2; 60 · 44, trùng s02-05 nên sinh viên tự kiểm được.
- Thêm (c): "Bộ nhớ bốn khối thì sao?" Đáp số 3, 3, 1; 36 · 18: thêm một khối bộ nhớ bớt được một lượt.

---

## Thứ tự ưu tiên sửa

1. **s02-10:** "xấu nhất" ở dòng Mô hình; bộ nhớ, đĩa tạm, CPU; tốt/xấu/trung bình có lý do. Gỡ luôn mâu thuẫn với s02-07 và s02-11.
2. **s02-08:** ba điểm cài đặt thật (vùng đĩa tạm, bộ lặp lượt cuối, khóa trùng theo (khóa, i)).
3. **s02-07:** cột "Đĩa · định vị", bỏ khung đậm, sửa dòng kết.
4. **s02-06 cùng s02-04:** khung Chi phí, O(log q), so với dò tuần tự; tham số đích.
5. **s02-09:** sửa "còn 1" thành "≤ K", dẫn về Mệnh đề.
6. **s02-11:** tách dòng công thức ghép, bớt chữ.
7. Sửa nhỏ: s02-02, s02-03, s02-05, s02-12.

## Chấm điểm

- Phần 1 của mục Kể lại làm được trọn từ mặt trang.
- Phần 2 còn nhiều chỗ "không rút ra được": tốt/xấu/trung bình, bộ nhớ và CPU, lý do dùng heap, khóa trùng, đầu đĩa, điều kiện dừng. Vì vậy hai tiêu chí đầu chưa được 9.
- Phần 3 còn hụt ở ⌈÷2⌉, +8 và O(log(q+1)), nên "Liên kết ví dụ–toán" chưa được 9.
- Mặt trang không đổi so với vòng trước, nên điểm giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,0 |
| Trực quan hóa | 8,0 |
| Liên kết ví dụ–toán | 8,8 |
| Cân bằng trực giác–chứng minh | 8,0 |
| Từ lý thuyết đến thuật toán | 8,0 |
