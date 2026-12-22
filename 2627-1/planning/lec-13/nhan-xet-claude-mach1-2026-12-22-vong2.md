# Nhận xét của Claude CLI (thay Codex): mạch 1 "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 11 trang (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 6,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec13-s01-01, lec13-s01-02, lec13-s01-03, lec13-s01-04, lec13-s01-05, lec13-s01-06, lec13-s01-07, lec13-s01-08, lec13-s01-09, lec13-s01-10, lec13-s01-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa: Mạch 1, "Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối" (Bài 13)

Tôi đã đọc 11 ảnh trong `trang/`, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Mạch 1 đến mạch 6 cộng lại là 11 + 13 + 11 + 12 + 18 + 7 = 72 trang, đúng bằng trần NT-DSFA-15. Vì vậy mọi trang thêm vào dưới đây đều đi kèm một trang được gộp. Mạch 1 hiện không có `fragment` nào. Điều này đúng với quy tắc mới, vì mạch không có ví dụ chạy tay sau listing.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên lần đầu học phần này và chỉ đọc chữ và hình trên 11 trang.*

### 1. Ý đồ của phần này

Có hai bảng: sinh viên (100 khối) và đăng ký học (400 khối). Bộ nhớ chỉ có 3 (hay 25) khối. Cần sắp một bảng, hoặc ghép hai bảng theo ID, và tính xem việc đó tốn bao nhiêu thời gian. Thời gian bằng số lần truyền khối nhân 0,1 ms cộng số lần định vị nhân 4 ms. Mạch phát biểu hai bài toán (sắp xếp ngoài, kết nối) rồi đo hai cách làm ngây thơ. Sắp qua chỉ mục tốn 41 000 ms, trong khi "mốc dưới" là một lần quét 44 ms. Vòng lặp lồng tốn 141 640 đến 220 410 ms. Mạch kết bằng bảng ứng dụng và khẩu hiệu "đọc khối liền nhau, ít lần".

Có hai chỗ tôi không kể được. Thứ nhất, con số 25 khối ở lec13-s01-05 không xuất hiện lại ở trang nào trong mạch. Vì sao trang lại hỏi "3 hay 25": **không rút ra được từ trang chiếu (lec13-s01-05).** Thứ hai, lý do thực tế cần sắp hay ghép (ORDER BY, truy vấn nhiều bảng) chỉ xuất hiện ở trang cuối, lec13-s01-11, sau khi đã học xong thuật toán.

### 2. Các phương pháp xuất hiện

**(a) Sắp bảng đăng ký học bằng cách đi theo lá của B+-Tree (lec13-s01-07, lec13-s01-08)**
- *Ý tưởng:* các lá đã xếp theo ID, nên đi lá từ trái sang phải và lấy từng bản ghi là ra thứ tự đã sắp.
- *Các bước:* các lá đã nằm trong bộ đệm. Với mỗi ID theo thứ tự lá, đi theo mũi tên tới khối chứa bản ghi, định vị tới đó rồi đọc khối lên.
- *Vì sao đúng:* thứ tự lá chính là thứ tự ID.
- *Vì sao đắt:* trên hình, tám ID liên tiếp trỏ tới tám khối rải rác. Từ đó tôi hiểu được vì sao **mỗi bản ghi tốn một lần định vị**, tức 10 000 lần định vị. Phần còn lại thì trang không giải thích. Trang cũng tính 10 000 lần truyền: khối chứa ID 1 còn 24 bản ghi khác, vậy tại sao phải đọc lại nó? lec13-s01-02 vừa dạy "khối ở bộ đệm không tốn I/O". Trên hai trang này không nhắc tới M = 3, và hình không có khối nào bị ghé hai lần. → **Lý do 10 000 lần truyền chứ không phải 400: không rút ra được từ trang chiếu (lec13-s01-07, lec13-s01-08).**
- *So với "quét, chưa sắp":* nhãn "mốc dưới" giúp tôi hiểu rằng cách sắp nào cũng phải đọc mỗi khối ít nhất một lần, nên 44 ms là sàn. Trang chưa nói thành lời rằng mục tiêu là đi tới gần mốc này. Con số "932 lần" đứng lơ lửng giữa hai thanh, tôi phải tự đoán đó là "chậm gấp".

**(b) Bài toán sắp xếp ngoài (lec13-s01-06)**
- Đầu vào, đầu ra và khóa đều đọc được: "A: chữ, rồi số". Khung "bộ nhớ: M = 3" cho thấy mỗi lúc chỉ thấy 3 trong 12 khối, nên a14 nằm cuối đĩa mà lại phải đứng đầu. Tôi tự nhận ra được chỗ khó của bài toán. Nhãn "chuyển thẳng, không ghi đĩa" cho biết kết quả cuối không bị ghi xuống. Kết quả đi đâu thì trang không nói, nhưng điều này không cản việc hiểu.

**(c) Bài toán kết nối (lec13-s01-09)**
- Đọc được: r(A, B), s(A, C). Hai bản ghi cùng A thì ghép, ví dụ "a3 · aA = a3A" là bản ghi ghép. Có 35 cặp phải xét, f7, q6 và cL không ghép được với ai. Tôi đếm ra 5 cặp khớp, trang không ghi con số này. Trang cũng không nối hình nhỏ này với bài toán thật (sinh viên ⋈ đăng ký học).

**(d) Vòng lặp lồng (lec13-s01-10)**
- *Ý tưởng (lấy từ tiêu đề):* với mỗi bản ghi của r, quét toàn bộ s.
- *Các bước:* đọc một khối của r. Với từng bản ghi trong khối, quay về khối đầu của s, đọc hết s, gặp cặp nào thỏa θ thì đưa vào khối ra. Xong khối này thì quay về r đọc khối kế tiếp.
- *Vì sao đúng:* mọi cặp đều được xét. Tôi tự suy ra điều này, trang không nói.
- *Khác (a):* đây là bài toán khác. Mỗi lần quét s chỉ tốn một lần định vị vì các khối nằm liền nhau, nhưng phải quét s n_r lần.
- *Dòng "tốt nhất: s vừa bộ nhớ" (500, 2, 58):* dựa vào quy tắc "khối ở bộ đệm không tốn I/O" ở s02, tôi đoán được rằng s chỉ phải đọc một lần. Nhưng ngay trên trang ghi "Giả thiết: xấu nhất, M = 3", mà s có 100 khối. Muốn s vừa bộ nhớ thì cần bao nhiêu khối? → **Điều kiện bộ nhớ của dòng tốt nhất: không rút ra được từ trang chiếu (lec13-s01-10).**
- Vì sao để đăng ký học (bảng lớn hơn) làm quan hệ ngoài lại rẻ hơn: tôi tự so được 10 000·100 với 5 000·400, nhưng trang không chỉ ra.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| b·t_T + S·t_S (s02, s08) | Số khối truyền nhân 0,1 ms cộng số lần định vị nhân 4 ms. Màu đỏ gạch là truyền, màu xanh là định vị, khớp với thanh ở s08. | Tỉ lệ "1 lần định vị = 40 lần truyền" chưa được nói ra, tôi phải tự chia. |
| b_r = ⌈n_r/f_r⌉ (s02) | Số khối bằng số bản ghi chia số bản ghi mỗi khối, làm tròn lên. | Ngay tại s02, f_r chưa được định nghĩa. Ba trang sau, tiêu đề cột "Mỗi khối (f_r)" ở s05 mới cho biết. |
| 10 000·0,1 + 10 000·4 = 41 000; 400·0,1 + 1·4 = 44 (s08) | Qua chỉ mục, mỗi bản ghi tốn một lần truyền và một lần định vị. Quét thì đọc 400 khối liền nhau với một lần định vị. | **Thừa số 10 000 của phần truyền: không rút ra được từ trang chiếu (s07, s08).** Không có dạng tổng quát n_r(t_T + t_S). |
| r ⋈_θ s = mọi t_r·t_s thỏa θ (s09) | Xét mọi cặp, giữ cặp thỏa θ và nối thành một bản ghi (a3·aA = a3A). | Đủ để kể lại. |
| Truyền n_r b_s + b_r, định vị n_r + b_r (s10) | (1) mỗi bản ghi ngoài quét trọn b_s khối của s; (2) đọc r một lần; (3) mỗi lần quét s tốn một lần định vị; (4) mỗi khối r tốn một lần định vị để quay về r. | Mã giả không có dòng "đọc khối" hay "định vị", nên tôi chỉ đoán được (1) đến (4) ứng với dòng nào. Công thức không được thử trên dữ liệu nhỏ ở s09. |

**Tóm lại:** sinh viên kể lại được ý đồ, hai bài toán, thuật toán vòng lặp lồng và gần hết các công thức. Ba chỗ vẫn không kể được: (i) vì sao qua chỉ mục tốn 10 000 lần **truyền**; (ii) điều kiện của dòng "tốt nhất" so với giả thiết M = 3; (iii) vai trò của "25 khối" trong mạch.

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| s02 | Định nghĩa f_r, M; tỉ lệ 1 định vị = 40 truyền; quy ước không tính lần ghi kết quả | **Chưa** | f_r chỉ được gỡ gián tiếp nhờ tiêu đề cột ở s05. |
| s05 | Tên cột (f_r), (b_r) | **Đã làm** | Tốt: sinh viên tự kiểm được 5 000/50 = 100. |
| s05 | Tách câu hỏi; hình bộ nhớ so với bảng vẽ cùng tỉ lệ; nói rõ vai trò của 25 | **Chưa** | "Câu hỏi: bộ nhớ 3 hay 25 khối." vẫn đọc như một câu hỏi lựa chọn. |
| s06 | Ghi rõ khóa A | **Đã làm** | "A: chữ, rồi số", khớp với lec13-s03-06. |
| s06 | Giải nghĩa "chuyển thẳng" | **Một phần** | Đã có "không ghi đĩa", đủ dùng. |
| s06 | Hiện dần 4 lượt | **Không còn áp dụng** | Quy tắc mới cấm `fragment` ngoài ví dụ chạy tay. Tác giả không thêm là đúng. Nhãn tĩnh "bộ nhớ: M = 3" và "1 ô = 1 khối" đã thay được phần lớn ý đồ. |
| s07 | Hình có khối bị đọc lại, hộp bộ nhớ M = 3; hỏi thêm "vì sao không phải 400" | **Chưa** | Đây là ưu tiên số 1 lần trước. Hình vẫn vẽ 8 ID trỏ tới 8 khối khác nhau. |
| s08 | Lời giải có lý do, công thức n_r(t_S + t_T) | **Chưa** | Câu "Trực quan" vẫn chỉ giải thích dòng quét. |
| s08 | Gắn vai trò mốc cho 44 ms | **Một phần, tốt** | Đã có nhãn "mốc dưới" trên thanh. Còn thiếu một câu nói ý nghĩa của mốc. |
| s08 | "chậm gấp 932 lần" | **Chưa** | |
| s08 | Lỗi dàn trang (tiêu đề bị đè, nhãn 20 000) | **Đã sửa** | |
| s09 | θ và phép "·"; tên cột; 35 cặp | **Phần lớn đã làm** | Nhãn "a3 · aA = a3A, bản ghi ghép" rất trực quan. Còn thiếu "5 cặp khớp". |
| s09 | Nối với sinh viên ⋈ đăng ký học; báo trước dữ liệu sẽ dùng lại | **Chưa** | |
| s10 | Mã giả có I/O tường minh | **Chưa** | |
| s10 | Tách tốt nhất/xấu nhất | **Một phần** | Đã gắn nhãn "tốt nhất" và "Giả thiết: xấu nhất", nhưng mâu thuẫn với M = 3 vẫn còn, chỉ là được gọi tên. |
| s10 | Số bị ngắt dòng | **Đã sửa** | |
| s10 | Chạy tay; câu hỏi chọn quan hệ ngoài | **Chưa** | Với thuật toán phụ (vòng rút gọn), chạy tay không bắt buộc. Xem đề xuất thay thế ở dưới, không tốn trang. |
| s11 | Tách ứng dụng theo bài toán và đặt đúng chỗ; sửa "kết nối bằng" | **Chưa** | Lệch trình tự vẫn còn nguyên. |
| — | Bài tập cuối mạch | **Chưa** | Mạch 2, 3, 4 đều kết bằng bài tập, riêng mạch 1 thì không. |

**Đánh giá chung:** các sửa đổi đều đúng hướng nhưng chỉ chạm phần **nhãn và chữ trên hình** (s05, s06, s08, s09, s10). Ba việc nặng nhất vẫn chưa làm: lý do 10 000 lần (s07, s08), mã giả có I/O (s10), và vị trí của ứng dụng cùng bài tập (s11). Đây cũng là những chỗ quyết định điểm "Hiểu trực quan thuật toán" và "Mạch dẫn dắt".

---

## Đối chiếu trình tự NT-DSFA-14

Mạch 1 là phần mở đầu cho cả hai bài toán. Thuật toán chính nằm ở mạch 2 đến mạch 5. Trong mạch này, "sắp qua chỉ mục" (s07–s08) đóng vai **ví dụ** của bài toán sắp. "Vòng lặp lồng" (s10) là **thuật toán phụ** làm mốc, chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Bước theo NT-DSFA-14 | Sắp xếp ngoài | Kết nối |
|---|---|---|
| Bài toán | s06 ✓ | s09 ✓ |
| Ví dụ | s07–s08 ✓ (thiếu lý do) | hình ở s09 ✓ (gộp chung với bài toán, chấp nhận được) |
| Ứng dụng thực tế | **lệch: ở s11, sau thuật toán** | **lệch: ở s11, sau thuật toán** |
| Tính chất | mạch 2 (lec13-s02-02) ✓ | mạch 4 (lec13-s04-01), nhưng **sau** vòng lặp lồng ở s10 |
| Thuật toán phụ (rút gọn) | — | s10: ý tưởng ✓ (tiêu đề), mã giả ✓ nhưng thiếu I/O, độ phức tạp ✓ nhưng trộn tốt nhất với xấu nhất |
| Bài tập cuối mạch | **thiếu** | **thiếu** |

Các chỗ lệch:

1. **Ứng dụng dồn về cuối và gộp hai bài toán (lec13-s01-11).** Ứng dụng của sắp xếp ngoài phải đứng ngay sau s08, ứng dụng của kết nối phải đứng ngay sau s09. Bảng ứng dụng còn dùng "băm" và "kết nối bằng", hai khái niệm phải đến lec13-s04-01 và mạch 5 mới dạy.
2. **Vòng lặp lồng đứng trước tính chất của bài toán kết nối.** Tính chất "θ tùy ý: xét mọi cặp" nằm ở lec13-s04-01, mà đó chính là ý tưởng của s10. Chấp nhận được nếu s10 được ghi rõ là thuật toán mốc. Đề xuất: thêm vào s10 một dòng ý tưởng kèm lý do đúng, "θ tùy ý nên phải xét mọi cặp; mỗi cặp được xét đúng một lần", để vòng rút gọn đủ ý tưởng và tính đúng mà không phải đảo trang.
3. **Mã giả ở s10 không có thao tác I/O.** Vì vậy không nối được các thành phần (1) đến (4) với từng dòng. Mạch 4 (lec13-s04-04) lại có "định vị tới khối đầu của s", "đọc khối C_k", tức hai mã giả không cùng mức chi tiết. Đây là chỗ cản bước "cải tiến" ở mạch 4: sinh viên khó thấy kết nối theo khối chỉ thay "1 bản ghi" bằng "nhóm M − 2 khối".
4. **Phần đánh giá ở s10 lẫn trường hợp.** "Giả thiết: xấu nhất, M = 3" đứng trên một bảng có dòng "tốt nhất: s vừa bộ nhớ". Trang cũng không nói đến trường hợp trung bình. Ở đây chỉ cần một câu: chi phí không phụ thuộc dữ liệu, chỉ phụ thuộc M.
5. **Không có bài tập cuối mạch.**
6. `fragment`: không có, đúng quy tắc.

---

## Góp ý theo trang (mọi thay đổi trong trần 72 trang)

### lec13-s01-02: Tiên quyết và quy ước
- Thêm vào dòng Ký hiệu: "f_r: số bản ghi mỗi khối; M: số khối bộ nhớ".
- Thêm sau công thức: "t_S = 40·t_T: một lần định vị đắt bằng 40 lần truyền". Câu này là chìa khóa để đọc mọi thanh màu về sau, đến lec13-s07-13 vẫn còn dùng.
- Không thêm trang.

### lec13-s01-05: Vấn đề trung tâm
- Viết lại câu hỏi thành: "M = 3 hoặc M = 25 khối. (a) Sắp đăng ký học theo ID; (b) ghép sinh viên với đăng ký học theo ID. Mỗi việc tốn bao nhiêu lần truyền, bao nhiêu lần định vị, bao nhiêu ms?"
- Thêm một dòng dưới khung: "Mạch này: cách ngây thơ, M = 3. Mạch 2–5: cách tốt, M = 3 và M = 25." Như vậy con số 25 có lý do xuất hiện.
- **Hình đề xuất** (khoảng trống dưới khung đủ chỗ): ba dải ô vẽ cùng tỉ lệ. Đăng ký học 400 ô nhỏ, sinh viên 100 ô, bộ nhớ 3 ô tô đậm, thêm vạch đứt ở ô thứ 25. Nhãn: "bộ nhớ = 0,75% bảng đăng ký học".

### lec13-s01-07: Ví dụ sắp qua chỉ mục, câu hỏi (ưu tiên 1)
Dùng hình tĩnh, không `fragment`, nêu sự kiện mà chưa nêu kết luận:
- Thêm vào chữ: "Bộ nhớ M = 3 khối; mỗi khối 25 bản ghi."
- Sửa hình: cho **hai ID ở hai lá xa nhau trỏ vào cùng một khối**, ví dụ ID 1 và ID 7 cùng vào khối thứ năm của dải. Tô khối đó viền đậm, ghi nhãn "chứa ID 1, 7, …".
- Thêm cạnh dải một hộp "bộ nhớ: 3 khối". Hộp vẽ ba ô đang giữ khối của ID 4, 5, 6 vào lúc cần đến ID 7. Khối của ID 1 vẽ xám bên ngoài hộp, nhãn "đã bị đẩy ra".
- Giữ ba lựa chọn 4 / 400 / 10 000, đổi câu hỏi thành "mấy lần định vị, mấy lần truyền?". Như vậy sinh viên phải nghĩ về chuyện đọc lại.

### lec13-s01-08: Lời giải
- Viết lại lời giải: "ID kế tiếp gần như luôn ở khối khác, và khối cũ đã bị đẩy khỏi 3 khối bộ nhớ, nên mỗi bản ghi tốn **1 lần định vị + 1 lần truyền**: n_r(t_S + t_T) = 10 000 · 4,1 = 41 000 ms. Mỗi khối bị đọc 25 lần (10 000/400)."
  - Cụm "mỗi khối đọc k lần" khớp với cách đo ở lec13-s06-03 ("mỗi khối 17 lần", "3 lần") và với phụ đề ở lec13-s01-01 ("chỉ cần đọc mỗi khối vài lần").
- Đổi "932 lần" thành "chậm gấp 932 lần".
- Thêm cạnh nhãn "mốc dưới" mấy chữ: "cách sắp nào cũng đọc mỗi khối ≥ 1 lần".
- Câu "Trực quan" có thể bỏ, vì lời giải mới đã chứa ý của nó, nhờ vậy dòng mới không làm chật trang.

### Ứng dụng của sắp xếp ngoài: chuyển lec13-s01-11 lên ngay sau s08 (không thêm trang)
- Đổi tiêu đề thành "Ứng dụng của sắp xếp ngoài". Giữ dạng bảng ba cột:
  - PostgreSQL: ORDER BY vượt `work_mem` (mặc định 4 MB). `EXPLAIN ANALYZE` in ra "Sort Method: external merge Disk: … kB". Nên đặt ảnh chụp dòng này lên trang.
  - Dựng chỉ mục B+-Tree (CREATE INDEX), GROUP BY, DISTINCT: đều sắp trước.
  - Kết nối trộn: cần hai đầu vào đã sắp (báo trước mạch 5).
- Bỏ dòng MySQL băm khỏi trang này. "Kết luận: đọc khối liền nhau, ít lần" chuyển xuống trang bài tập cuối mạch.

### lec13-s01-09: Bài toán kết nối
- Thêm "5 cặp khớp" cạnh "xét 35 cặp", ghi thành "7 × 5 = 35 cặp, 5 cặp khớp". Đây đúng là cụm từ mà lec13-s04-02 dùng lại.
- Thêm vào khoảng trống bên trái hình hai dòng:
  - **Bài toán mẫu:** sinh viên ⋈ đăng ký học, A = ID: 5 000 × 10 000 = 5·10⁷ cặp, ra 10 000 bản ghi.
  - **Ứng dụng:** mọi truy vấn ghép nhiều bảng. Bộ tối ưu của PostgreSQL, MySQL ước lượng b·t_T + S·t_S cho từng thuật toán kết nối rồi chọn cách rẻ nhất (mạch 4–6).
- Đây là chỗ "ứng dụng nêu một lần" cho bài toán kết nối, đặt ngay sau bài toán và ví dụ. Không thêm trang, và không nhắc "băm" trước khi dạy.

### lec13-s01-10: Vòng lặp lồng (vòng rút gọn)
- **Mã giả có I/O, nhãn khớp với (1) đến (4)**, cùng mức chi tiết với lec13-s04-04:
  ```
  VÒNG-LẶP-LỒNG(r, s, θ)
    với mỗi khối của r:                  ▷ (4) định vị về r, (2) đọc khối
      với mỗi tᵣ trong khối:
        định vị tới khối đầu của s        ▷ (3)
        với k ← 1..bₛ: đọc khối Cₖ        ▷ (1)
          với mỗi tₛ ∈ Cₖ:
            nếu θ(tᵣ, tₛ): thêm tᵣ·tₛ vào khối ra
  ```
  Khi đó lec13-s04-04 chỉ cần nói thêm "thay tᵣ bằng nhóm M − 2 khối" là thành bước cải tiến.
- **Một dòng ý tưởng và tính đúng** dưới tiêu đề: "θ tùy ý: xét mọi cặp; mỗi cặp (t_r, t_s) gặp nhau đúng một lần".
- **Bảng chi phí:** đổi dòng thứ ba thành "tốt nhất, M ≥ b_s + 2: s nằm lại bộ nhớ, đọc một lần". Đưa "xấu nhất, M = 3" thành nhãn nhóm cho hai dòng đầu, và ghi thêm "không phụ thuộc dữ liệu".
- **Thay chạy tay bằng một dòng kiểm số** (không thêm trang, không `fragment`): "Dữ liệu ở trang trước, mỗi khối 2 bản ghi: b_r = 4, b_s = 3: 7·3 + 4 = 25 lần truyền, 7 + 4 = 11 lần định vị." Mạch 4 (lec13-s04-05) ra 10 · 4 trên cùng dữ liệu, nên sinh viên có sẵn điểm so sánh.
- Nếu còn chỗ, thêm cạnh bảng: "đăng ký học ngoài rẻ hơn vì n_r·b_s: 10 000·100 < 5 000·400; ở mạch 4 kết luận đảo lại." Đây là móc nối sang lec13-s04-10.

### Trang mới cuối mạch: Bài tập (+1 trang, bù bằng gộp s03 và s04)
- **Bù trang:** gộp lec13-s03-01-03 "Mục tiêu học tập" và lec13-s01-04 "Nội dung" thành một trang hai cột: 5 mục tiêu bên trái, 7 mục nội dung bên phải. Hai trang hiện đều còn nhiều khoảng trống. Tổng số trang giữ nguyên 72.
  - Nếu khuôn bài giảng buộc giữ riêng hai trang này, phương án thay là gộp s07 và s08 (câu hỏi ở trên, lời giải và thanh ở dưới). Cách này kém hơn vì mất khoảnh khắc dừng lại để hỏi.
- **Nội dung đề xuất:**
  - Bài tập 13.1 của ghi chú, nếu đúng là bài về vòng lặp lồng.
  - Hoặc bài sau, dùng dữ liệu nhỏ ở s09 với mỗi khối 2 bản ghi:
    - (a) r ngoài: bao nhiêu lần truyền, định vị? (25 · 11)
    - (b) s ngoài? (5·4 + 3 = 23 · 5 + 3 = 8)
    - (c) Ở bảng mẫu với M = 3, ngoài nào rẻ hơn và vì sao?
- Dòng cuối trang: "Kết luận: đọc khối liền nhau, ít lần."

### Tóm tắt ngân sách trang

| Thay đổi | Trang |
|---|---|
| s11 chuyển lên sau s08, chỉ còn ứng dụng sắp ngoài | 0 |
| Ứng dụng kết nối thành một dòng trên s09 | 0 |
| Thêm trang bài tập cuối mạch | +1 |
| Gộp s03 với s04 | −1 |
| **Tổng mạch 1–6** | **72** |

## Thứ tự ưu tiên sửa
1. s07, s08: cho khối bị đọc lại cùng hộp M = 3 lên hình, viết lời giải n_r(t_S + t_T) và "mỗi khối đọc 25 lần".
2. s10: mã giả có I/O gắn nhãn (1) đến (4); sửa dòng "tốt nhất" thành M ≥ b_s + 2; thêm dòng kiểm số 25 · 11.
3. s11, s09: đặt mỗi ứng dụng ngay sau bài toán của nó.
4. Trang bài tập cuối mạch, bù bằng gộp s03 với s04.
5. s02 và s05: định nghĩa f_r và M, nêu tỉ lệ 40, tách câu hỏi, cho 25 khối một vai trò.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
