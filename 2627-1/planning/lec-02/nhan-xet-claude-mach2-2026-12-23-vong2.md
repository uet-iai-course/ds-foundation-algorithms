# Nhận xét của Claude CLI (thay Codex): mạch 2 "Đếm từ bằng MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d163b2b` cộng thay đổi chưa commit; 12 trang (lec02-s02-00, lec02-s02-01, lec02-s02-02, lec02-s02-03, lec02-s02-04, lec02-s02-05, lec02-s02-06, lec02-s02-07, lec02-s02-08, lec02-s02-09, lec02-s02-10, lec02-s02-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm từ bằng MapReduce" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec02-s02-00, lec02-s02-01, lec02-s02-02, lec02-s02-03, lec02-s02-04, lec02-s02-05, lec02-s02-06, lec02-s02-07, lec02-s02-08, lec02-s02-09, lec02-s02-10, lec02-s02-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 2, "Đếm từ bằng MapReduce" (lec02-s02-00 … lec02-s02-11)

## Kết luận nhanh

Tôi đã đọc 12 ảnh và đối chiếu với `nhan-xet-truoc.md`. Gần như không đề xuất nào của lần trước hiện ra trên mặt trang:

- Các lỗi được nêu đích danh lần trước vẫn còn nguyên:
  - κ₂, κ₃ ở lec02-s02-02;
  - dấu "." rơi xuống dòng riêng ở lec02-s02-09;
  - "mỗi từ một cặp" ở lec02-s02-07;
  - lời giải lộ sẵn, chưa có mã bài tập ở lec02-s02-11;
  - n = 16 chưa ghi trên lec02-s02-10.
- Thay đổi duy nhất có thể là cụm "3 từ khác nhau" ở lec02-s02-08. Lần trước số 3 bị chê là "không rút ra được" nên có lẽ cụm này mới được thêm. Đó là đề xuất tối thiểu, chưa phải công thức Σ_w(c(w) − 1) đã đề xuất.

Nếu tác giả đã sửa trong mã nguồn thì nên kiểm tra lại bước xuất ảnh hoặc triển khai: ảnh được ghi là "chụp từ bản hiện tại", nhưng nội dung trùng với bản đã nhận xét. Báo cáo dưới đây chấm đúng những gì có trên ảnh. Ngoài các đề xuất cũ, báo cáo nêu thêm một số vấn đề lần trước chưa thấy.

---

## Kể lại như sinh viên

*(Chỉ dựa vào mặt 12 trang, cùng những gì mạch 1 đã dạy: c(w) = Σᵢ cᵢ(w), ví dụ d₁ = "mèo chó mèo", d₂ = "chó chim", C = I + H, "hàm băm: cùng khóa, cùng thùng", "đọc thêm bản sao: đếm trùng".)*

### 1. Ý đồ của phần này

Hai lần "chó" nằm ở hai máy nên không máy nào tự có c(chó) = 2. Mỗi từ là một tổng riêng, phải gom các số hạng của nó về một chỗ rồi cộng (lec02-s02-00). Phần này đi theo thứ tự sau:

1. phép cộng gộp được theo thứ tự nào cũng được (s02-01);
2. mô hình Map → nhóm theo khóa → Reduce (s02-02);
3. mã giả và chạy tay (s02-03 … s02-05);
4. cài đặt (s02-06);
5. tính đúng và chi phí truyền thông (s02-07, s02-08);
6. thời gian pha và lệch tải (s02-09, s02-10);
7. bài tập (s02-11).

Ý đồ chung kể lại được. Có một chỗ không rút ra được từ trang chiếu (s02-01, s02-04, s02-09): trang s02-01 minh họa "mỗi máy cộng trước phần của mình" (3, 7, 14), s02-04 lại nói "Map không cộng trước", rồi s02-09 lại cho Map cộng. Sinh viên không biết thuật toán của mạch này là cách nào, và cách kia là cải tiến hay là một thuật toán khác.

### 2. Các phương pháp và thuật toán

**a) Gộp theo thứ tự bất kỳ (Bổ đề, s02-01)**
- *Ý tưởng:* phép gộp vừa kết hợp vừa giao hoán, mỗi số góp đúng một lần, thì gộp kiểu nào cũng ra cùng kết quả.
- *Từng bước theo hình:* ba máy giữ (2, 1), (4, 3), (9, 5) và cộng ra 3, 7, 14. Đổi chỗ hay đổi nhóm ba tổng này đều ra 24. Nếu số 2 bị đếm hai lần (bản sao) thì ra 26. Phép trung bình gộp theo hai cách ra 6 và 4,25, nên trung bình không kết hợp.
- *Vì sao cần:* Reduce nhận các số theo thứ tự nào cũng phải cộng đúng.
- **Không rút ra được từ trang chiếu (s02-01):**
  - Vì sao chỉ hai tính chất (1), (2) đã đủ cho *mọi* thứ tự: trang không có chứng minh.
  - Sáu số 2, 1, 4, 3, 9, 5 là gì trong bài đếm từ, nơi mọi giá trị đều là 1.
  - Trung bình đúng là bao nhiêu (5).
  - "Reduce dùng" nói về Reduce, nhưng đến s02-02 Reduce mới được giới thiệu.

**b) Map – nhóm theo khóa – Reduce (s02-02)**
- *Ý tưởng:* tách cách đếm trên một máy (tách từ, sắp xếp, đếm) thành ba pha. Người viết Map và Reduce, hệ thống làm phần nhóm.
- *Từng bước:* Map phát (chó, 1) cho mỗi lần gặp "chó". Hàm h gửi cùng khóa tới cùng tác vụ Reduce. Reducer của "chó" nhận [1, 1].
- *Khác cách một máy:* bước "sắp xếp" được thay bằng gửi theo h, và các máy chạy song song.
- κ₂, κ₃ không có nghĩa với sinh viên (s02-02).

**c) CÔNG-VIỆC-MAPREDUCE với MAP-ĐẾM-TỪ, REDUCE-CỘNG (s02-03, s02-04, chạy tay ở s02-05)**
- *Từng bước:*
  1. Chia các văn bản thành m đoạn, mỗi văn bản thuộc đúng một đoạn.
  2. Mỗi tác vụ Map duyệt từng từ và phát (từ, 1).
  3. Mỗi cặp được gửi tới tác vụ Reduce h(từ), ở đó các số 1 cùng từ xếp vào một danh sách.
  4. Mỗi tác vụ Reduce cộng danh sách của từng từ nó giữ.
  5. Nối các kết quả.
- *Chạy tay:* 5 cặp; mèo và chim về Reduce 0, chó về Reduce 1; 3 lần gọi ra (mèo, 2), (chim, 1), (chó, 2). Kể lại được đầy đủ.
- **Không rút ra được từ trang chiếu (s02-04):**
  - Mã giả gom L_κ theo thứ tự p = 1…m cố định, vậy "thứ tự bất kỳ, nhờ Bổ đề" xuất hiện ở đâu?
  - Pha Reduce có chờ mọi Map xong không? (s02-03)

**d) "Map cộng tại máy" / "Combine" (s02-09, s02-10)**
- *Ý tưởng theo hình:* mỗi máy cộng trước phần của mình, reducer chỉ cộng P tổng, nên 3τ thay vì 5τ.
- **Không rút ra được từ trang chiếu (s02-09):**
  - Combine là gì: chưa định nghĩa, không có mã giả.
  - Vì sao cách này vẫn đúng: phải tự nối với ô "đổi nhóm" ở s02-01.
  - Đây là cải tiến của thuật toán ở mục c hay một thuật toán khác.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ không rút ra được |
|---|---|---|
| (1) kết hợp, (2) giao hoán (s02-01) | (1): gộp cặp đầu trước hay cặp sau trước đều như nhau. (2): đổi chỗ hai số không đổi kết quả. | Vì sao (1) + (2) cho ra *mọi* thứ tự (s02-01). |
| tb(tb(2,4),9) = 6, tb(2,tb(4,9)) = 4,25 (s02-01) | Lấy trung bình hai lần thì kết quả phụ thuộc cách gộp. | Giá trị đúng 5; vì sao điều này quan trọng với Reduce (s02-01). |
| h(κ) (s02-02) | Nhận khóa, trả số hiệu tác vụ Reduce. | Ở ví dụ, h(mèo) = h(chim) = 0, h(chó) = 1 chỉ suy ra được từ mũi tên (s02-05). |
| X = ((1,d₁),…,(n,dₙ)) (s02-04) | Mỗi văn bản là một cặp (số hiệu, nội dung). | Ổn. |
| I = Σℓᵢ, H = Σℓᵢ, C = 10 (s02-08) | I: mỗi từ được đọc một lần. H: mỗi lần xuất hiện gửi một cặp. | X có 2 cặp nhưng I = 5: đơn vị của I ở đây là *từ*, còn s01-07 nói "byte hay cặp", và s02-11 lại tính I theo bản ghi (s02-08). "Mỗi từ một cặp" dùng *từ* theo nghĩa lần xuất hiện. |
| Reduce cộng c(w) − 1 lần; 5 − 3 = 2 (s02-08) | Danh sách c(w) số cần c(w) − 1 phép cộng; cộng qua mọi từ ra 5 − 3. | Bước tổng quát Σ_w(c(w) − 1) = Σℓᵢ − số từ khác nhau không được viết ra (s02-08). |
| S_P = T₁/T_P; T₁ = 5τ, T₃ = 3τ (s02-09) | Nhanh gấp mấy lần một máy; một pha xong khi máy chậm nhất xong. | Mô hình bỏ qua thời gian truyền: trang không nói (s02-09). Bốn thanh 1, 1, 1, 5 giây là pha nào, của bài nào (s02-09). |
| T_P = (n/P − 1 + P − 1)τ (s02-10) | (1) mỗi máy cộng n/P số của mình; (2) một máy cộng P tổng. | Công thức chỉ đúng khi Map cộng tại máy, tiêu đề không nói. n = 16 không ghi. n đã dùng cho *số văn bản*. "Hai pha bằng nhau" không nói đó là điểm T_P nhỏ nhất, cũng không nói vì sao (s02-10). |
| Pha Reduce ≥ (c(w*) − 1)τ (s02-10) | Reducer của từ nhiều nhất phải tự cộng hết, thêm máy không giúp. | Không gọi là trường hợp xấu nhất, không có số ví dụ (s02-10). |
| C = 2n (s02-11) | Mỗi bản ghi đọc một lần, gửi một cặp. | "Gộp nhóm theo a" là cộng b hay chỉ gom: không rõ (s02-11). |

---

## Đề xuất lần trước: đã làm đến đâu

| Đề xuất lần trước | Trang | Trạng thái |
|---|---|---|
| Chứng minh Bổ đề hai dòng (đổi chỗ kề) | s02-01 | Chưa làm |
| Ghi (1)/(2) trên các dấu "=" ở ô "đổi chỗ kề"; hình hiện dần ba lượt | s02-01 | Chưa làm (không có ⟨bấm⟩) |
| Nhãn "sáu số hạng của một khóa"; tách "Reduce dùng" thành hai nhãn | s02-01 | Chưa làm |
| Ghi "đúng: 5" cạnh 6 và 4,25 | s02-01 | Chưa làm |
| Thay κ₂, κ₃ bằng mèo, chim; bảng h | s02-02 | Chưa làm |
| Chú thích "chờ mọi Map xong", "thứ tự đến tùy ý", "không đọc bản sao hai lần" | s02-03, s02-04 | Chưa làm |
| Ghi tên MAP-ĐẾM-TỪ / REDUCE-CỘNG lên cột; ghi giá trị h trên mũi tên | s02-05 | Chưa làm |
| Viết lại ba ý cài đặt, thêm hình Hadoop Streaming, bộ nhớ O(1) | s02-06 | Chưa làm |
| Một bất biến chung; cột ví dụ "chó"; sửa "mỗi từ một cặp" | s02-07 | Chưa làm |
| Viết rõ Σ_w(c(w) − 1) = Σℓᵢ − số từ khác nhau | s02-08 | **Làm một phần**: có "5 cặp, 3 từ khác nhau", chưa có công thức tổng quát |
| Tốt nhất = xấu nhất; bộ nhớ; hình 5 ô → 5 cặp | s02-08 | Chưa làm |
| Đổi vai s02-09 (đánh giá) ↔ s02-10 (cải tiến rút gọn); chuyển lệch tải sang s02-09 | s02-09, s02-10 | Chưa làm |
| Sửa dấu "." rơi dòng | s02-09 | Chưa làm (vẫn thấy rõ trên ảnh) |
| Ghi n = 16, đổi ký hiệu n, chứng minh cực tiểu tại √n, thay bảng bằng đồ thị | s02-10 | Chưa làm |
| Mã "Bài tập 02.1", giấu lời giải, thêm câu (b) | s02-11 | Chưa làm |
| Thêm "chi phí truyền thông", "tính đúng" vào từ khóa | s02-00 | Chưa làm |

**Tỷ lệ thực hiện: khoảng 0,5/16.** Mọi điểm yếu lần trước vẫn còn, kể cả những chỗ chỉ cần sửa một từ (κ₂ → mèo) hoặc một dấu chấm.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-08, s01-11) | Đúng: mạch 2 không nhắc lại ứng dụng. |
| Tính chất có chứng minh | s02-01 | **Lệch:** Bổ đề không có chứng minh. Hình minh họa tổng bộ phận, tức là cải tiến, chứ không minh họa điều Reduce cần ("mọi thứ tự"). Có tham chiếu tới Reduce trước khi Reduce được giới thiệu. |
| Ý tưởng | s02-02 | Đạt. Khóa xám κ₂, κ₃ làm giảm sức nối với ví dụ. |
| Mã giả đủ hàm con | s02-03, s02-04 | Đạt về cấu trúc. Thiếu chú thích rào chắn giữa hai pha và chú thích thứ tự đến. |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | Đạt: 5 lớp, có câu hỏi, cột "dòng 1 / 2–3 / 4 / 5–6" nối với mã giả. |
| Cài đặt, không có mã | s02-06 | Đạt về hình thức; nội dung quá nén, nửa trang trống. |
| Bất biến và cách giữ | s02-07 | **Lệch:** cột "Bất biến" ghi điều đạt được sau từng bước, không phải một mệnh đề được giữ suốt quá trình. |
| Thời gian, bộ nhớ | s02-08 … s02-10 | **Lệch:** không có bộ nhớ. Thời gian pha của chính thuật toán ở mục c chỉ có một dải ("Map không cộng: vẫn 5τ"). |
| Tốt nhất, xấu nhất, trung bình | — | **Thiếu:** không nói I, H như nhau ở mọi đầu vào. Lệch tải không được gọi là trường hợp xấu nhất. |
| Cải tiến, vòng rút gọn | s02-09 (dưới), s02-10 | **Lệch:** độ phức tạp đi trước cả ý tưởng và mã giả, và chen vào giữa phần đánh giá. "Combine" được dùng khi chưa định nghĩa. |
| Bài tập cuối mạch | s02-11 | Có. Lời giải hiện ngay, không có mã 02.1 (s08-06 ghi mục 2 là "02.1"), chỉ lặp lại s02-08. |

---

## Vấn đề và đề xuất theo trang

Xếp theo ưu tiên. Các mục có dấu **[mới]** là điều lần trước chưa nêu.

### Ưu tiên 1: những chỗ sinh viên không tự kể lại được

**lec02-s02-01: Bổ đề và hình**
- **Thêm chứng minh dưới Bổ đề (giữ từ lần trước).** Nội dung: "(1) cho phép bỏ ngoặc. (1), (2), (1) cho phép đổi chỗ hai số kề: x⊕(y⊕z) = x⊕(z⊕y). Mọi thứ tự đều đạt được bằng các lần đổi chỗ kề, như sắp xếp nổi bọt." Chỗ trống bên phải, dưới dòng "4,25", đủ cho hai dòng này.
- **[mới] Hình đang minh họa cải tiến chứ không minh họa thuật toán chính.** Đề xuất đổi nhãn để sinh viên thấy hai vai trò:
  - ô "đổi chỗ kề / mọi thứ tự": "Reduce nhận [1, 1] theo thứ tự đến (s02-04)";
  - ô "đổi nhóm": "cộng tại máy, cải tiến cuối mạch (s02-10)".
- **[mới] Dàn trang:** "= 24" đặt sát hình tròn 14 nên đọc thành "14 = 24". Chuyển "= 24" xuống dưới hàng ba hình tròn, ghi "3 + 7 + 14 = 24", hoặc nối ba hình tròn bằng một ngoặc nhọn.
- Ghi "đúng: (2 + 4 + 9)/3 = 5" cạnh 6 và 4,25. Bộ số này sẽ gặp lại ở s03-06, nên đây là chỗ gieo trước cho mạch 3.
- Hiện dần theo ba lượt: ba máy → ba tổng bộ phận → ba ô tính chất.

**lec02-s02-09, lec02-s02-10: tách đánh giá khỏi cải tiến (vẫn 2 trang)**
- **s02-09, "Thời gian pha của đếm từ":** chỉ giữ thuật toán ở mục c.
  - [mới] Ghi nhãn cho bốn thanh 1, 1, 1, 5 s: "bốn tác vụ Reduce; tác vụ 4 giữ từ phổ biến". Hiện bốn thanh này không gắn với bài nào.
  - Giữ hai dải "một máy" và "không cộng tại máy" (5τ, S = 1). Đưa dải "cộng tại máy" sang s02-10.
  - Chuyển Nhận xét lệch tải từ s02-10 sang đây, ghi **xấu nhất**: một từ chiếm gần hết văn bản, pha Reduce ≈ (Σℓᵢ − 1)τ dù có bao nhiêu máy. Ghi **tốt nhất**: mọi từ khác nhau, mỗi reducer không phải cộng lần nào.
  - Ghi chú "mô hình chỉ đếm phép cộng; truyền qua mạng đã tính trong C (s02-08)". Xóa dấu "." rơi dòng.
- **s02-10, "Cải tiến: cộng tại máy" (vòng rút gọn):**
  1. Ý tưởng: dải "cộng tại máy" chuyển từ s02-09 sang, ba thanh 2+1, 4+3, 9+5.
  2. Mã giả hai dòng: "CHẠY-MAP rồi REDUCE-CỘNG từng khóa trong Z_p ▷ đầy đủ: CHẠY-MAP-CÓ-COMBINE, s03-02". Đúng nhờ "đổi nhóm" (s02-01).
  3. Độ phức tạp: công thức T_P, ghi "n = 16 số hạng của một khóa". Nên đổi n thành chữ khác, ví dụ ν, vì n đã là số văn bản.
  4. Một dòng chứng minh: n/P + P ≥ 2√n, bằng khi P = √n, nên **T_P nhỏ nhất ở P = 4**. Hiện trang chỉ nói "hai pha bằng nhau".
  5. Thay bảng bằng đồ thị chữ U:
     - trục hoành P = 1, 2, 4, 8, 16, thang log;
     - đường Map đi xuống 15 → 0, đường Reduce đi lên 0 → 15;
     - đường tổng 15, 8, 6, 8, 15, đáy khoanh ở P = 4;
     - đường ngang 15 cho "không cộng tại máy";
     - mỗi đường hiện ở một lượt bấm; dòng S_P thu nhỏ đặt bên cạnh.
- **[mới] Thống nhất thuật ngữ.** Hiện có năm cách gọi cho cùng một việc: "tổng bộ phận" (s02-01), "Map không cộng trước" (s02-04), "Map không cộng" / "Map cộng tại máy" / "Combine" (s02-09, s02-10), "Map không gộp" (s02-11). Chọn một cặp: "không cộng tại máy" và "cộng tại máy", và chỉ nói "mạch 3 gọi là Combine" một lần ở s02-10.

**lec02-s02-02: κ₂, κ₃ → mèo, chim**
- Sửa ba chữ là xong. Sinh viên sẽ nhận ra đúng các cặp của s02-05.
- Thêm nhãn nhỏ dưới vòng tròn h: "h(mèo) = h(chim) = 0, h(chó) = 1".

### Ưu tiên 2: tính đúng và chi phí

**lec02-s02-07**
- **[mới] Mâu thuẫn ngay trong bảng.** Dòng 1 viết "mỗi từ một cặp", với *từ* là lần xuất hiện. Kết luận viết "mỗi từ đúng một cặp (w, c(w))", với *từ* là từ khác nhau. Cùng một cụm từ, hai nghĩa, trên cùng một trang. Sửa dòng 1 thành "mỗi lần xuất hiện một cặp (w, 1)". Sửa kết luận thành "mỗi từ **có mặt** đúng một cặp (w, c(w)); từ vắng không có cặp", khớp với chú thích của REDUCE-CỘNG ở s02-04.
- Phát biểu một bất biến, theo mẫu s04-05 mà sinh viên sẽ gặp: "Từ sau chạy Map, tổng các giá trị mang khóa w trên mọi máy luôn bằng c(w)."
- Đổi bảng thành ba cột: Bước | Vì sao giữ | Ví dụ chó. Cột ví dụ chó lần lượt: 2 cặp → L = [1, 1] → 1 lần gọi → 2.
- Trang còn trống phía trên, đủ chỗ cho cột thêm.

**lec02-s02-08**
- Viết đủ: "Σ_w (c(w) − 1) = Σℓᵢ − (số từ khác nhau) = 5 − 3 = 2: mèo 1, chó 1, chim 0".
- **[mới] Đơn vị của I.** X có 2 cặp mà I = 5, còn s02-11 lại tính I theo bản ghi. Thêm "(đơn vị: từ)" cạnh I, hoặc một dòng "mỗi cặp (i, dᵢ) dài ℓᵢ từ".
- **[mới] Nối Mệnh đề với mã giả.** "H: MAP-ĐẾM-TỪ dòng 2 phát một cặp mỗi vị trí; = 5 cặp ở s02-05". Đây là lý do của Mệnh đề, hiện trang chưa có.
- Thêm dòng "tốt nhất = xấu nhất: I = H = Σℓᵢ với mọi đầu vào".
- Thêm dòng bộ nhớ: reducer cộng dần nên O(1) mỗi khóa (xem s02-06).
- Sửa "Trực quan. Mỗi từ một cặp qua mạng" thành "Mỗi **lần xuất hiện** một cặp qua mạng".

**lec02-s02-06**
- Đề xuất cũ vẫn đúng: viết rõ hậu quả "tập: hai (mèo, 1) chập làm một, ra c(mèo) = 1, sai".
- Ghi "mọi máy cùng một h".
- Thêm hình cột dòng đã sắp "chim 1 | chó 1 | chó 1 | mèo 1 | mèo 1", có vạch đậm ở chỗ khóa đổi và nhãn "giữ một biến tổng, phát khi khóa đổi". Hình này đặt vừa nửa trang đang trống.

### Ưu tiên 3: liên kết mã giả – chạy tay – bài tập

**lec02-s02-03, lec02-s02-04**
- Sau dòng 3 của CÔNG-VIỆC: "▷ chờ mọi tác vụ Map xong". Đây là gốc của câu "pha xong khi máy chậm nhất xong" ở s02-09.
- Ở PHÂN-PHỐI-VÀ-NHÓM dòng 4: "▷ hệ thống thật: thứ tự đến tùy ý, vì vậy cần Bổ đề". Ô trống bên trái, dưới hộp PHÂN-PHỐI ở s02-04, đủ chỗ cho chú thích này.
- **[mới] Nối số phép cộng với mã giả.** Ở REDUCE-CỘNG: "▷ dòng 2–3 chạy |L| − 1 lần". Câu này nối thẳng sang "c(w) − 1" ở s02-08.

**lec02-s02-05**
- **[mới] Mũi tên chéo khó theo dõi.** Năm mũi tên cắt nhau giữa Z₁, Z₂ và hai tác vụ Reduce. Tô mũi tên theo đích, ví dụ đích 0 màu xám, đích 1 màu đậm như hai cặp chó, hoặc ghi "h = 0" / "h = 1" ngay đầu mũi tên.
- Ghi "MAP-ĐẾM-TỪ" trên cột chạy Map, "REDUCE-CỘNG: 1 + 1 = 2" trên cột chạy Reduce.
- Thêm "= H" cạnh nhãn "5 cặp" để s02-08 dùng lại.

**lec02-s02-11**
- Ghi "Bài tập 02.1". Giấu lời giải sau một lượt bấm.
- **[mới] Làm rõ đề:** "n bản ghi (a, b); tính tổng b theo từng a, khóa là a; Map phát (a, b), không cộng tại máy: tính I, H, C."
- Ví dụ (1, 5), (1, 7), (2, 4): ghi thêm đầu ra (1, 12), (2, 4) và "Reduce cộng 3 − 2 = 1 lần" để luyện lại s02-08.
- Thêm câu (b) để kiểm tra phần thời gian: "100 bản ghi, 60 bản có a = 1: pha Reduce ít nhất bao nhiêu τ khi không cộng tại máy? Khi cộng tại 4 máy chia đều?" Đáp số: 59τ; và (25 − 1) + (4 − 1) = 27τ nếu mọi bản ghi cùng khóa. Ghi rõ giả thiết khi đưa đáp số.

**lec02-s02-00**
- Từ khóa: thêm "tính đúng · chi phí truyền thông". Đổi "tổng bộ phận" thành "thứ tự gộp" cho khớp vai trò của s02-01 trong thuật toán chính.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng mạch 1–8 hiện có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng bằng trần**. Mọi đề xuất trên đều sửa tại chỗ, **không thêm trang**:

- s02-01: thêm hai dòng chứng minh vào chỗ trống bên phải;
- s02-06, s02-07: dùng nửa trang đang trống;
- s02-09 và s02-10: đổi vai (đánh giá ↔ cải tiến rút gọn), vẫn 2 trang;
- s02-11: lời giải giấu sau một lượt bấm, câu (b) đặt trên cùng trang.

Mạch 2 giữ 12 trang.

---

## Chấm điểm

Mặt trang gần như không đổi so với lần trước, nên điểm cũng gần như giữ nguyên. Riêng "Trực quan hóa" giảm 0,5 vì lần này thấy thêm lỗi dàn trang ("= 24" đặt sát hình tròn 14, mũi tên chéo ở s02-05), không phải vì trang bị sửa kém đi. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể đạt 9 vì mục Kể lại vẫn còn chỗ "không rút ra được từ trang chiếu" ở s02-01, s02-04, s02-09. "Liên kết ví dụ–toán" chưa thể đạt 9 vì ý 3 chưa làm được đầy đủ: s02-08 và s02-10 còn thiếu.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 8 |
