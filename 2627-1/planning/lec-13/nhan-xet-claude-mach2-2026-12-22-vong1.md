# Nhận xét của Claude CLI (thay Codex): mạch 2 "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `b114f16` cộng thay đổi chưa commit; 13 trang (lec13-s02-00, lec13-s02-01, lec13-s02-02, lec13-s02-03, lec13-s02-04, lec13-s02-05, lec13-s02-06, lec13-s02-07, lec13-s02-08, lec13-s02-09, lec13-s02-10, lec13-s02-11, lec13-s02-12).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/2

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Báo cáo phân tích mạch 2: Sắp xếp quan hệ lớn hơn bộ nhớ: sắp xếp–trộn ngoài bộ nhớ (lec13-s02-00 → lec13-s02-12)

## Kể lại như sinh viên

*(Tôi đóng vai sinh viên, chỉ dựa vào ảnh và chữ trên trang. Tôi đã học mạch 1: bảng đăng ký học 400 khối, bộ nhớ 3 hoặc 25 khối, sắp qua chỉ mục tốn 41 000 ms, quét liền 400 khối chỉ tốn 44 ms, t_T = 0,1 ms, t_S = 4 ms, ví dụ 12 bản ghi g24, a19, …)*

### 1. Ý đồ của phần này

Bảng cần sắp lớn hơn bộ nhớ nên không đọc hết vào rồi sắp được. Sắp qua chỉ mục thì mỗi bản ghi tốn một lần định vị (41 000 ms). Phần này chỉ ra cách sắp mà chỉ đọc ghi cả bảng vài lần. Đầu tiên cắt bảng thành các đoạn vừa bộ nhớ và sắp từng đoạn. Sau đó trộn nhiều đoạn một lúc, lặp lại cho tới khi còn một đoạn, và đếm được chính xác số lần truyền và định vị. Phần này đi từ thuật ngữ (đoạn, trộn K đường, lượt trộn), qua tính chất, ý tưởng, mã giả, ví dụ 12 bản ghi, tính đúng, chi phí, rồi áp vào bảng 400 khối (25 752 ms với M = 3; 1 848 ms với M = 25).

Chỗ hụt: trong mạch không có trang nhắc lại vì sao cần thuật toán này. Tôi phải tự lấy từ s01-05…s01-08. Trang lec13-s02-02 có số "44 so với 1 640 ms", nhưng con số 1 640 không có ở mạch 1 và trang không nói nó đến từ đâu. Tôi đoán là đọc 400 khối rời, mỗi khối một lần định vị: 400 × 4,1. Phép tính này **không rút ra được từ trang chiếu (lec13-s02-02)**.

### 2. Từng thuật toán

**a) Sắp xếp–trộn ngoài bộ nhớ (SẮP-XẾP-NGOÀI, TẠO-ĐOẠN, MỘT-LƯỢT-TRỘN)**
- *Ý tưởng một câu:* sắp từng phần vừa bộ nhớ thành các đoạn, rồi trộn mỗi lần M − 1 đoạn cho tới khi còn một.
- *Kể từng bước:*
  - Đọc M khối liền nhau, sắp trong bộ nhớ, ghi ra đĩa thành một đoạn liền. Lặp tới hết bảng, được D đoạn.
  - Một lượt trộn: lấy từng nhóm M − 1 đoạn liền nhau, trộn mỗi nhóm thành một đoạn dài hơn. Nhóm cuối có thể ít hơn M − 1 đoạn.
  - Còn nhiều hơn M − 1 đoạn thì làm thêm lượt. Đến khi còn không quá M − 1 đoạn thì trộn lần cuối và đưa thẳng kết quả ra, không ghi đĩa.
- *Vì sao giải được vấn đề:* mỗi lượt chỉ đọc và ghi mỗi khối một lần, số lượt nhỏ vì mỗi lượt chia số đoạn cho M − 1 (s02-03). Bộ nhớ chỉ cần M − 1 khối vào và 1 khối ra (hình s02-03).
- *Khác cách trước (qua chỉ mục, s01-07):* cách qua chỉ mục định vị theo từng bản ghi (10 000 lần), cách này đọc ghi theo khối.
- Hụt: với M = 3 vẫn tốn 6 268 lần định vị, chỉ nhanh hơn chỉ mục khoảng 1,6 lần (s02-11). Tôi không hiểu vì sao lượt trộn lại tốn đúng một lần định vị cho mỗi khối: chữ "xen kẽ" ở s02-10 không được giải thích. **Không rút ra được từ trang chiếu (lec13-s02-10, lec13-s02-11).**
- Hụt: khóa sắp của a19, d31, … là gì? Tôi phải tự đoán từ kết quả rằng so chữ cái trước, rồi đến số (a14 < a19, d7 < d21). **Không ghi trên trang (lec13-s02-01, lec13-s02-05).**

**b) Trộn nhiều đường (TRỘN-NHIỀU-ĐƯỜNG)**
- *Ý tưởng một câu:* luôn lấy bản ghi nhỏ nhất trong các đầu đoạn; một min-heap giữ các đầu đoạn đó.
- *Kể từng bước:*
  - Đọc khối đầu của mỗi đoạn, đưa bản ghi đầu mỗi đoạn vào heap.
  - Lấy đỉnh heap ra khối ra; khối ra đầy thì ghi đĩa (hoặc chuyển thẳng ra ở lượt cuối).
  - Khối đệm của đoạn vừa lấy mà hết thì đọc khối kế của đoạn đó. Đưa bản ghi kế của đoạn đó vào heap.
  - Lặp tới khi heap rỗng, rồi ghi nốt khối ra.
- *Vì sao đúng:* mỗi đoạn đã sắp, nên đầu đoạn là bản ghi nhỏ nhất còn lại của đoạn đó. Nhỏ nhất trong các đầu đoạn vì thế là nhỏ nhất toàn cục. Mệnh đề ở s02-06 chỉ nói "heap giữ bản ghi nhỏ nhất chưa lấy mỗi đoạn"; bước "đoạn đã sắp nên đầu đoạn nhỏ nhất" tôi phải tự thêm.
- *Khác TRỘN hai dãy đã học:* trộn q dãy một lúc, chỉ giữ một khối mỗi dãy trong bộ nhớ.
- Hụt:
  - Vì sao dùng heap thay vì so q đầu dãy, và tốn bao nhiêu phép so? **Không rút ra được từ trang chiếu (lec13-s02-06).**
  - Vì sao heap phải giữ "(khóa, đoạn, bản ghi)" khi khóa trùng? **Không rút ra được từ trang chiếu (lec13-s02-08).**

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Nguồn trên trang |
|---|---|---|
| D = ⌈b_r/M⌉ | Số đoạn ban đầu: mỗi lần đọc M khối được một đoạn, đoạn cuối có thể ngắn hơn nên làm tròn lên. | s02-03, chú thích (1) |
| p = ⌈log_{M−1} D⌉ | Mỗi lượt chia số đoạn cho M − 1 (một khối để ra nên chỉ M − 1 khối vào). p là số lần chia cho tới khi còn 1 đoạn. | s02-03 "Trực quan" và hình. Ở s02-03 chưa gọi tên p là "số lượt trộn kể cả lượt cuối"; phải tới s02-05 ("2 lượt, p = ⌈log₂4⌉") mới biết. Trang không chứng minh vì sao đủ đúng ⌈log⌉ lượt. |
| Truyền b_r(2p + 1) | Tạo đoạn đọc và ghi cả bảng (2b_r). Mỗi lượt giữa (p − 1 lượt) đọc và ghi lại (2b_r). Lượt cuối chỉ đọc (b_r). | s02-10, kể lại được |
| Định vị 2⌈b_r/M⌉ + b_r(2p − 1) | Phần đầu: mỗi đoạn một lần định vị khi đọc và một lần khi ghi, vì đoạn là khối liền. Phần sau: mỗi khối một lần định vị ở mỗi lượt trộn. | s02-10. **Vì sao lượt trộn tốn một định vị cho mỗi khối ("xen kẽ") thì không rút ra được từ trang chiếu (lec13-s02-10).** |
| Số đếm 24 · 8 → 48 · 32 → 60 · 44 | Bộ đếm cộng dồn sau mỗi pha của ví dụ 12 bản ghi. | s02-05. Khi xem trang này tôi chưa biết vì sao là 8 và 32; sang s02-10 mới khớp được (12·5 = 60; 2·4 + 12·3 = 44). |
| ms = truyền × 0,1 + định vị × 4 | Đổi số lần ra thời gian. | Không ghi trên s02-11, phải nhớ từ s01-02 |
| "M ≥ 21: một lượt" | Cần M − 1 ≥ ⌈400/M⌉. | Phép thử M = 20 và M = 21 **không có trên trang (lec13-s02-11)** |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước chuẩn | Ở đâu trong mạch | Đánh giá |
|---|---|---|
| Bài toán | Không có trong mạch (chỉ có ở s01-06) | **Lệch.** Mạch mở bằng thuật ngữ (s02-01) chứ không nhắc lại bài toán: đầu vào b_r khối, M < b_r, đầu ra theo A, mô hình khối liền. |
| Ví dụ | Không có trong mạch trước ý tưởng (12 bản ghi ở s01-06) | **Lệch nhẹ.** Ví dụ chỉ xuất hiện sau mã giả. |
| Ứng dụng thực tế | Không có (chỉ một dòng PostgreSQL ở s01-11) | **Thiếu.** Không nói thuật toán đóng vai trò gì trong hệ thống thật (work_mem ↔ M, ORDER BY, GROUP BY, CREATE INDEX, kết nối trộn ở mạch 5). |
| Tính chất (có chứng minh) | s02-02 | **Có nhưng không chứng minh.** Dùng D trước khi định nghĩa (D có ở s02-03). Cụm "bớt K lần" mơ hồ. Số 1 640 không có nguồn. |
| Ý tưởng | s02-03 | Tốt: hình bộ nhớ M khối rất rõ. Nhưng công thức p (thuộc bước đánh giá) được đưa ra sớm và không được chứng minh ở đâu cả. |
| Mã giả + ví dụ ngay sau, hiện dần | s02-04 → s02-05; s02-06 → s02-07 | Chủ yếu đúng. s02-05 hiện theo 4 lượt bấm có câu hỏi dự đoán; s02-07 hiện 7 lượt bấm. **Lệch:** TRỘN-NHIỀU-ĐƯỜNG được gọi ở s02-04 nhưng hai trang sau mới định nghĩa. Ví dụ s02-05 dùng nó như hộp đen. Mệnh đề về tính đúng của trộn (bước đánh giá) nằm trên trang mã giả s02-06. |
| Cài đặt | s02-08 | **Mỏng và lẫn nội dung.** "Đọc, ghi một khối: một lần định vị" là mô hình chi phí, không phải điểm cài đặt. "Gói đếm" không được giải thích. Thiếu: chỗ ghi đoạn tạm, nhóm lẻ, lượt cuối dạng bộ lặp, bộ nhớ cho heap. |
| Đánh giá: bất biến | s02-09 | Có khung khởi tạo/duy trì/kết thúc, nhưng rất gọn. Không nói rõ vì sao cần M ≥ 3 (K = 1 thì lặp mãi). |
| Đánh giá: thời gian, bộ nhớ | s02-10, s02-11 | Thời gian I/O đủ. **Thiếu** bộ nhớ (M khối RAM, đĩa tạm khoảng b_r) và thời gian CPU (sắp trong bộ nhớ, heap O(n log K) mỗi lượt). |
| Đánh giá: tốt nhất/xấu nhất/trung bình | Một câu ở s02-11 | **Thiếu lập luận:** "không phụ thuộc thứ tự đầu vào" chưa nói lý do (thuật toán luôn đọc ghi trọn mỗi lượt). |
| Cải tiến (lặp lại từ ý tưởng) | Không có; để sang mạch 3 | **Lệch.** Không có trang cầu nối kiểu "định vị 97% → tăng K hoặc giảm D". Vì thế bài tập s02-12 đứng trước phần cải tiến của chính thuật toán này. |
| Bài tập cuối mạch | s02-12 | Có. Chỉ hỏi các đoạn, không hỏi số lượt và chi phí. |
| Thuật toán phụ (vòng rút gọn) | TRỘN-NHIỀU-ĐƯỜNG: s02-06, s02-07 | **Thiếu ý tưởng** (ý rải ở s02-02 dòng 3 và hình s02-03) và **thiếu độ phức tạp** (phép so O(n log q); I/O mỗi khối một lần chỉ nằm trong mệnh đề). |

Điểm mạnh nên giữ:
- Một ví dụ 12 bản ghi xuyên suốt từ mạch 1.
- Nhãn chú thích trong mã giả (▷ tạo đoạn, ▷ lượt trộn j, ▷ lượt cuối) được dùng lại trong bảng bất biến (s02-09) và bảng chi phí (s02-10).
- Bộ đếm 60 · 44 ở s02-05 khớp đúng công thức ở s02-10.
- Biểu đồ thanh ở s02-11 cùng trục với mạch 1.

---

## Vấn đề và đề xuất theo trang

### Thêm trang trước lec13-s02-01: "Bài toán và vì sao cần"
- Nhắc lại bằng một dòng: r có b_r = 400 khối, bộ nhớ M = 3 hoặc 25 khối, cần r theo A. Qua chỉ mục tốn 41 000 ms, còn một lần quét liền chỉ 44 ms.
- **Hình:** hai thanh ngang cùng trục (lấy từ s01-08): "qua chỉ mục 41 000 ms" và "quét liền 44 ms". Thêm một vạch đứt "mục tiêu: vài lần quét ≈ vài × 44 ms", chú thích "đọc ghi cả bảng vài lần thay vì định vị từng bản ghi".
- Thêm một khung "Ứng dụng":
  - PostgreSQL: khi dữ liệu vượt `work_mem` (đóng vai M), `EXPLAIN ANALYZE` báo "Sort Method: external merge".
  - Dùng cho ORDER BY, GROUP BY, DISTINCT, CREATE INDEX (nạp B+-Tree từ dữ liệu đã sắp).
  - Là bước sắp của kết nối trộn ở mạch 5.

### lec13-s02-01 (thuật ngữ)
- Ghi rõ khóa: "khóa A: so chữ cái trước, rồi đến số; ví dụ a14 < a19 < b14".
- Thêm hình nhỏ dưới bảng: 4 đoạn màu của ví dụ, mũi tên trộn 2 đường thành 2 đoạn. Nhãn "một lượt trộn: 4 đoạn → 2 đoạn".

### lec13-s02-02 (tính chất)
Thêm cột "vì sao", mỗi dòng một câu chứng minh:
1. "Khối liền rẻ hơn": ghi rõ 44 = 400·0,1 + 1·4 và 1 640 = 400·(0,1 + 4).
2. "Sắp được M khối": M khối vừa bộ nhớ, nên mỗi đoạn đầu dài M khối và có D = ⌈b_r/M⌉ đoạn. Định nghĩa D ngay tại đây.
3. "Trộn chỉ cần đầu dãy": dãy đã sắp thì phần tử nhỏ nhất chưa lấy nằm ở đầu, nên mỗi dãy chỉ cần một khối trong bộ nhớ.
4. Đổi "bớt K lần" thành "số dãy chia cho K". Chứng minh ngắn: sau j lượt còn ⌈D/K^j⌉ đoạn, dừng khi còn 1, nên p = ⌈log_K D⌉.

### lec13-s02-03 (ý tưởng)
- Gọi tên p: "p: số lượt trộn, kể cả lượt cuối".
- Ghi nguồn số liệu: "b_r = 400: bảng đăng ký học".
- **Hình "thang số đoạn"** bên phải hình bộ nhớ:
  - M = 3: dãy ô 134 → 67 → 34 → 17 → 9 → 5 → 3 → 2 → 1, mỗi mũi tên ghi "÷2". Đếm được 8 mũi tên = p.
  - M = 25: 16 → 1, một mũi tên "÷24".
  - Chú thích: "số lượt = số lần chia cho M − 1".

  Sinh viên tự kể được ⌈log⌉ mà không cần công thức.

### lec13-s02-04 (mã giả chính)
- Thêm biến đếm `j ← j + 1` để chú thích "lượt trộn j" có nghĩa.
- Cho TRỘN-NHIỀU-ĐƯỜNG một tham số đích (`đĩa` / `ra thẳng`) thay cho câu "hay chuyển thẳng ra ở lượt cuối" giấu bên trong hàm con.
- Thêm nhánh `nếu b_r ≤ M: sắp trong bộ nhớ, chuyển thẳng ra` (hiện chỉ có ở s02-08).
- Ghi cạnh đầu vào: "M ≥ 3 để K ≥ 2: mỗi lượt số đoạn giảm".
- Tô ba màu cho ba pha (tạo đoạn / lượt trộn / lượt cuối), trùng màu với ba hàng ở s02-05.

### lec13-s02-05 (ví dụ các lượt)
Giữ câu hỏi dự đoán. Mỗi lượt bấm đi kèm một dòng giải thích bộ đếm:
- Bấm 1, tạo đoạn: "+12 đọc, +12 ghi; 4 đoạn × (1 định vị đọc + 1 định vị ghi) = 8". Hình nhỏ: khung bộ nhớ 3 ô chứa g24, a19, d31 → sắp → a19, d31, g24.
- Bấm 2, lượt 1: "+24 truyền; +24 định vị vì đọc xen kẽ hai đoạn và ghi đoạn mới ở chỗ khác".
- Bấm 3, lượt cuối: "+12, +12, không ghi".

Như vậy số đếm không còn là "phép màu" chờ tới s02-10.

### lec13-s02-06 (mã giả trộn nhiều đường)
- Thêm dòng ý tưởng ở đầu trang: "luôn lấy nhỏ nhất trong q đầu đoạn; heap tìm nhỏ nhất trong O(log q) thay vì q − 1 phép so".
- Thêm dòng độ phức tạp: "I/O: mỗi khối đọc một lần; CPU: O(n log q) phép so; bộ nhớ: q + 1 khối".
- Chuyển Mệnh đề sang s02-09 (tính đúng). Bổ sung bước còn thiếu: "mỗi đoạn đã sắp ⇒ đầu đoạn nhỏ nhất của đoạn ⇒ đỉnh heap nhỏ nhất toàn cục".

### lec13-s02-07 (ví dụ trộn nhóm đầu)
Bảng hiện chỉ có Heap / Lấy ra / Đọc vào; không thấy bộ nhớ 3 khối, cũng không thấy ghi ra. Đề xuất:
- Thêm cột **"Ghi ra"** và cột **"đầu đĩa ở"** (đoạn 1 / đoạn 2 / đoạn mới).
- **Hình** phía trên bảng:
  - Trái: đĩa có đoạn (1) a19 | d31 | g24 và đoạn (2) b14 | c33 | e16.
  - Giữa: bộ nhớ 3 ô "vào 1", "vào 2", "ra".
  - Phải: đoạn mới trên đĩa.
  - Mỗi lượt bấm: ô vừa lấy sáng lên, một mũi tên ghi ra, một mũi tên đọc vào. Dưới hình có trục thời gian vị trí đầu đĩa: đọc (1) → ghi → đọc (2) → ghi → …, mỗi lần nhảy đánh một chấm "định vị".
  - Kết luận dưới trục: "đọc 6, ghi 6, định vị 12 = mỗi khối một lần".

  Hình này giải luôn chỗ "xen kẽ" ở s02-10.

### lec13-s02-08 (cài đặt)
Viết lại thành các điểm cài đặt thật:
- Đoạn tạm ghi vào hai vùng đĩa luân phiên theo lượt; cần thêm khoảng b_r khối đĩa.
- L chỉ lưu (vị trí đầu, số khối) của mỗi đoạn.
- Nhóm cuối có thể ít hơn K đoạn, kể cả chỉ 1 đoạn; khi đó hoặc chép nguyên (công thức đang giả định thế) hoặc giữ nguyên để bớt I/O.
- Khóa trùng: so thêm chỉ số đoạn để thứ tự xác định và sắp ổn định (giải thích lý do, không chỉ ghi "(khóa, đoạn, bản ghi)").
- Lượt cuối là bộ lặp trả từng bản ghi cho phép toán kế tiếp (pipeline).
- Heap giữ K bản ghi, coi như không tính vào M.

Chuyển "Đọc, ghi một khối: một lần định vị" sang s02-10. Thay "Gói đếm" bằng câu cụ thể, ví dụ "mã đếm trong ghi chú bài giảng chạy ví dụ 12 bản ghi cho 60 lần truyền, 44 lần định vị".

### lec13-s02-09 (tính đúng)
- Thêm hậu điều kiện: "kết thúc: L còn 1 đoạn, đã sắp, phủ r ⇒ r theo A".
- Thêm phi ví dụ: "M = 2 ⇒ K = 1: mỗi lượt 'trộn' 1 đoạn thành 1, số đoạn không giảm, vòng lặp không dừng".
- Đưa Mệnh đề trộn từ s02-06 về đây như bổ đề cho dòng "duy trì".

### lec13-s02-10 (chi phí)
- Thêm hình "đầu đĩa nhảy":
  - Hàng trên, tạo đoạn: một mũi tên dài đọc M khối liền, một mũi tên ghi M khối liền, nhãn "2 định vị / đoạn".
  - Hàng dưới, lượt trộn: đầu đĩa nhảy qua lại giữa đoạn 1, đoạn 2 và vùng ghi, nhãn "1 định vị / khối".
- Thêm dòng **bộ nhớ** (M khối; đĩa tạm khoảng b_r), dòng **CPU** (O(n_r log n_r) phép so) và dòng **tốt nhất = xấu nhất = trung bình về I/O** kèm lý do: số khối đọc ghi mỗi lượt không phụ thuộc giá trị khóa.

### lec13-s02-11 (ví dụ bảng đăng ký học)
- Ghi công thức đổi ms ngay dưới bảng: "ms = 0,1 × truyền + 4 × định vị".
- Giải thích vì sao M = 3 chỉ nhanh hơn chỉ mục 1,6 lần: 8 lượt, mỗi lượt vẫn một định vị cho mỗi khối.
- **Hình thứ hai, biểu đồ bậc thang p theo M** (M = 3…25): p = 8, 5, 4, 3, 3, 3 ở M = 3…8; p = 2 từ M = 9 tới 20; p = 1 từ M = 21. Đánh dấu điểm M = 21 với nhãn "M − 1 ≥ ⌈400/M⌉: 20 ≥ 20", để "M ≥ 21" tự hiện ra từ hình.

### Thêm trang sau lec13-s02-11: "Cải tiến: quay lại ý tưởng"
- Nội dung: "định vị chiếm 97%; p = ⌈log_K D⌉ ⇒ hai hướng: (i) giảm định vị mỗi khối bằng đọc theo lô (mạch 3); (ii) giảm D bằng đoạn dài hơn: chọn thay thế (mạch 3)".
- **Hình:** công thức p với hai mũi tên chú thích, một chỉ vào K, một chỉ vào D, mỗi mũi tên ghi tên kỹ thuật và số trang mạch 3.

### lec13-s02-12 (bài tập)
- Thêm câu (b): "tính D, K, p, số lần truyền, định vị theo công thức s02-10, đối chiếu với bộ đếm khi chạy tay".
- Thêm câu (c): "nếu bộ nhớ 4 khối thì p bằng mấy?".

  Bài tập khi đó dùng cả ba lớp: mã giả, ví dụ, công thức.

---

## Tóm tắt những chỗ phải sửa trước

1. Vì sao lượt trộn tốn một lần định vị cho mỗi khối ("xen kẽ"): s02-07 và s02-10 cần hình đầu đĩa nhảy.
2. Khóa sắp và nguồn các con số (1 640, bộ đếm 24 · 8, M ≥ 21): s02-01, s02-02, s02-05, s02-11.
3. Trang bài toán và ứng dụng ở đầu mạch; trang cầu nối cải tiến ở cuối.
4. Chứng minh ngắn cho p = ⌈log_{M−1} D⌉ ("thang số đoạn") và cho tính đúng của trộn nhiều đường.
5. Vòng rút gọn của TRỘN-NHIỀU-ĐƯỜNG: thêm ý tưởng và độ phức tạp.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,0 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
