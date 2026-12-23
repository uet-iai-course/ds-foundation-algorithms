# Nhận xét của Claude CLI (thay Codex): mạch 2 "Đếm từ bằng MapReduce", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d3e7583` cộng thay đổi chưa commit; 12 trang (lec02-s02-00, lec02-s02-01, lec02-s02-02, lec02-s02-03, lec02-s02-04, lec02-s02-05, lec02-s02-06, lec02-s02-07, lec02-s02-08, lec02-s02-09, lec02-s02-10, lec02-s02-11).
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Đếm từ bằng MapReduce" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/2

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
# Báo cáo góp ý: Mạch 2 — Đếm từ bằng MapReduce (lec02-s02-00 … lec02-s02-11)

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 12 trang, cùng những gì mạch 1 đã dạy: bài toán c(w) = Σᵢ cᵢ(w), ví dụ d₁ = "mèo chó mèo", d₂ = "chó chim", và C = I + H.)*

### 1. Ý đồ của phần này

Hai lần xuất hiện của "chó" nằm ở hai máy, nên không máy nào tự đếm được c(chó) = 2. Phải gom mọi số hạng của cùng một từ về một chỗ rồi cộng (lec02-s02-00). Phần này đi theo thứ tự sau:
- phép cộng gộp theo thứ tự nào cũng được (s02-01);
- mô hình Map → nhóm theo khóa → Reduce (s02-02);
- mã giả và một lần chạy tay trên hai văn bản (s02-03…05);
- lưu ý khi cài đặt (s02-06);
- chứng minh đúng, rồi tính số lượng đọc và gửi (s02-07, s02-08);
- thời gian pha, mức tăng tốc, lệch tải (s02-09, s02-10);
- một bài tập (s02-11).

Tôi kể lại được ý đồ, nhưng **không rút ra được từ trang chiếu (s02-09, s02-10)** vì sao giữa mạch lại đổi sang "Map cộng tại máy". Mã giả đếm từ ở s02-04 nói rõ "Map không cộng trước".

### 2. Các phương pháp và thuật toán

**a) Gộp tổng bộ phận theo thứ tự bất kỳ (Bổ đề, s02-01)**
- *Ý tưởng:* nếu phép gộp vừa kết hợp vừa giao hoán, và mỗi số chỉ góp đúng một lần, thì gộp kiểu nào cũng ra cùng kết quả.
- *Cách làm:* mỗi máy cộng phần của mình (3, 7, 14). Sau đó gộp các tổng bộ phận, đổi chỗ hay đổi nhóm đều ra 24. Nếu một số bị đọc hai lần (do bản sao), kết quả sai thành 26. Phép trung bình không kết hợp, nên gộp theo hai cách cho 6 và 4,25.
- *Vì sao giải được vấn đề:* Reduce nhận các số theo thứ tự bất kỳ mà vẫn cộng đúng.
- **Không rút ra được từ trang chiếu (s02-01):**
  - Vì sao chỉ cần (1) và (2) là *mọi* thứ tự đều như nhau. Chuỗi "3,7,14 = 7,3,14 = 7,14,3" gợi ý cách đổi chỗ hai số kề nhau, nhưng trang không nói vì sao đổi chỗ kề là đủ.
  - Sáu số 2, 1, 4, 3, 9, 5 là gì trong bài đếm từ. Trong đếm từ, giá trị nào cũng là 1.
  - Trung bình đúng là bao nhiêu (5), để biết cả 6 lẫn 4,25 đều sai.

**b) Mô hình Map – nhóm theo khóa – Reduce (s02-02)**
- *Ý tưởng:* tách cách đếm trên một máy (tách từ, sắp xếp, đếm) thành ba pha. Người viết Map và Reduce, hệ thống lo phần nhóm.
- *Cách làm:*
  - mỗi tác vụ Map phát một cặp (chó, 1) cho mỗi lần gặp "chó";
  - hàm phân phối h gửi mọi cặp cùng khóa tới cùng một tác vụ Reduce;
  - ở đó reducer của "chó" nhận danh sách [1, 1] và cộng lại.
- *Vì sao giải được:* nhờ "cùng khóa, cùng đích", mọi số hạng của c(chó) gặp nhau ở một chỗ.
- *Khác cách một máy:* phần "sắp xếp" được thay bằng gửi theo h, và các pha chạy song song trên nhiều máy.
- Hai khóa κ₂, κ₃ tô xám không có tên, dù thực chất chính là mèo và chim.

**c) CÔNG-VIỆC-MAPREDUCE và MAP-ĐẾM-TỪ, REDUCE-CỘNG (s02-03, s02-04, chạy tay ở s02-05)**
- *Cách chạy:*
  1. Chia đầu vào thành m đoạn liền nhau, mỗi vị trí thuộc đúng một đoạn.
  2. Mỗi tác vụ Map duyệt đoạn của mình và nối các cặp nó phát ra.
  3. Mỗi cặp được gửi tới tác vụ Reduce h(κ), các giá trị cùng khóa được xếp vào một danh sách.
  4. Mỗi tác vụ Reduce gọi REDUCE đúng một lần cho mỗi khóa nó giữ.
  5. Nối các đầu ra.
- Với đếm từ, Map phát (từ, 1) cho mỗi vị trí, còn Reduce cộng cả danh sách.
- Chạy tay: 5 cặp; mèo và chim tới Reduce 0, chó tới Reduce 1; ra 3 lần gọi REDUCE: (mèo, 2), (chim, 1), (chó, 2). Kể lại được đầy đủ.
- Chỗ chưa rõ: mã giả gom L_κ theo thứ tự p = 1…m cố định. Vậy vì sao vẫn cần Bổ đề về "thứ tự tùy ý"? **Không rút ra được từ trang chiếu (s02-04).** Trang không nói hệ thống thật nhận các cặp theo thứ tự bất kỳ.

**d) Map cộng tại máy (s02-09, s02-10)**
- *Ý tưởng:* mỗi máy cộng trước phần của mình, nên reducer chỉ phải cộng P tổng. Các phép cộng chạy song song nên nhanh hơn: 3τ so với 5τ.
- *Khác "Map không cộng":* khi Map không cộng, một reducer phải tự làm cả 5 phép cộng, thêm máy cũng không nhanh hơn.
- **Không rút ra được từ trang chiếu (s02-09):**
  - Cách cài cải tiến này. "Combine làm việc này" nhưng Combine chưa được định nghĩa; không có mã giả.
  - Vì sao cải tiến vẫn đúng. Phải tự nối lại với ô "đổi nhóm" ở s02-01.

### 3. Các công thức chính

| Công thức | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| (1) kết hợp, (2) giao hoán (s02-01) | (1): gộp hai số đầu trước hay hai số sau trước đều như nhau. (2): đổi chỗ hai số không đổi kết quả. | Không có chứng minh rằng (1) + (2) cho ra *mọi* thứ tự (s02-01). |
| tb(tb(2,4),9) = 6 ≠ tb(2,tb(4,9)) = 4,25 | Trung bình của trung bình phụ thuộc cách gộp, nên không đem gộp theo thứ tự tùy ý được. | Không ghi giá trị đúng 5 (s02-01). |
| h(κ) (s02-02) | Nhận một khóa, trả số hiệu tác vụ Reduce sẽ nhận khóa đó. | Ổn. |
| I = Σℓᵢ, H = Σℓᵢ, C = 10 (s02-08) | I: mỗi từ được đọc một lần. H: mỗi lần gặp một từ thì gửi một cặp. C cộng hai lượng này: 5 + 5. | "Mỗi từ một cặp" lẫn giữa *lượt xuất hiện* và *từ khác nhau*. |
| Reduce cộng c(w) − 1 lần: 5 − 3 = 2 (s02-08) | Mỗi danh sách gồm c(w) số thì cần c(w) − 1 phép cộng. | Số **3** là gì: **không rút ra được từ trang chiếu (s02-08)**. Phải tự đoán đó là số từ khác nhau (mèo, chó, chim). |
| T_P = (n/P − 1 + P − 1)τ (s02-10) | (1): mỗi máy cộng n/P số của mình. (2): một máy cộng P tổng bộ phận. | Giá trị **n = 16** không có trên trang, phải suy ngược từ cột P = 1. Trang chỉ nói "hai pha bằng nhau khi P = √n", không nói đó là điểm nhỏ nhất và không có lý do (s02-10). Ký hiệu n đã dùng cho *số văn bản* ở s02-04 và *số bản ghi* ở s02-11. |
| S_P = T₁/T_P (s02-09) | Nhanh gấp bao nhiêu lần so với một máy: 5/3. | Mô hình bỏ qua thời gian truyền qua mạng, nhưng trang không nói điều đó. |
| Pha Reduce ≥ (c(w*) − 1)τ (s02-10) | Reducer của từ xuất hiện nhiều nhất phải tự cộng hết các số 1 của từ đó, thêm máy cũng không giúp gì. | Không nêu đây là trường hợp xấu nhất. |

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (s01-08, s01-11) | Đúng quy định: ứng dụng nêu một lần ở mạch 1, mạch 2 không lặp lại. |
| Tính chất (có chứng minh) | s02-01 | **Lệch:** Bổ đề không có chứng minh, dù chứng minh chỉ cần 2 dòng (đổi chỗ kề). |
| Ý tưởng | s02-02 | Đạt. |
| Mã giả đủ hàm con | s02-03, s02-04 | Đạt: các hàm con có tên và được gọi lại. Thiếu chú thích "chờ mọi Map xong" và "thứ tự đến tùy ý". |
| Chạy tay ngay sau mã giả, hiện dần | s02-05 | Đạt: 5 lớp hiện dần, câu hỏi trắc nghiệm tốt. |
| Cài đặt, không có mã | s02-06 | Đạt về hình thức. Câu chữ quá nén, thiếu điểm về bộ nhớ của reducer. |
| Đánh giá: bất biến và cách giữ | s02-07 | **Lệch một phần:** bảng liệt kê kết quả sau từng bước, không phát biểu một bất biến chung rồi chứng minh nó được giữ. |
| Đánh giá: thời gian, bộ nhớ | s02-08…10 | **Lệch:** không có bộ nhớ (Map, Reduce). Thời gian Map và Reduce của đếm từ không được tổng hợp. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | — | **Thiếu:** không nói I, H như nhau ở mọi trường hợp. Lệch tải (s02-10) là trường hợp xấu nhất nhưng không gọi tên như vậy. |
| Cải tiến (vòng rút gọn: ý tưởng, mã giả, độ phức tạp) | s02-09 (dưới), s02-10 | **Lệch:** cải tiến "Map cộng tại máy" chen vào *giữa* phần đánh giá. Độ phức tạp của nó có trước cả ý tưởng và mã giả (mã giả nằm ở mạch 3, s03-02). |
| Bài tập cuối mạch | s02-11 | Có, nhưng lời giải hiện ngay không cần bấm, không ghi mã bài tập (mạch 8 ghi mục 2 là "02.1"), và bài chỉ lặp lại s02-08. |

---

## Vấn đề và đề xuất theo trang

### lec02-s02-01 — Bổ đề (ưu tiên cao)
- **Thêm chứng minh 2 dòng, không cần thêm trang.** Đặt dưới Bổ đề:
  - "Đổi chỗ hai số kề: (a⊕b)⊕c = a⊕(b⊕c) = a⊕(c⊕b) = (a⊕c)⊕b, dùng (1), (2), (1).
  - Thứ tự nào cũng đi tới được bằng các lần đổi chỗ kề, như sắp xếp nổi bọt."
- Cho ô "đổi chỗ kề" trong hình hiện theo lượt bấm, mỗi mũi tên "=" ghi (1) hoặc (2).
- **Nối số liệu với bài toán.** Ghi phía trên ba máy: "sáu số hạng của một khóa (ví dụ số đếm cục bộ)". Đổi nhãn "Reduce dùng" thành hai nhãn:
  - "mọi thứ tự → Reduce (s02-04)";
  - "đổi nhóm → cộng tại máy (s02-09)".
- Thêm "đúng: (2+4+9)/3 = 5" cạnh hai giá trị 6 và 4,25.
- Hình hiện dần theo 3 lượt: ba máy → ba tổng bộ phận → ba ô tính chất.

### lec02-s02-02 — Ý tưởng
- Thay κ₂, κ₃ bằng **mèo** và **chim**. Đây chính là ví dụ ở s02-05, nên sinh viên gặp lại cùng các cặp.
- Thêm một bảng nhỏ cạnh vòng tròn h: "h(mèo) = 0, h(chim) = 0, h(chó) = 1".

### lec02-s02-03, s02-04 — Mã giả
- Thêm chú thích sau dòng 3 của CÔNG-VIỆC-MAPREDUCE: "▷ chờ mọi tác vụ Map xong". Chú thích này mở đường cho "pha xong khi máy chậm nhất xong" ở s02-09.
- Thêm chú thích ở PHÂN-PHỐI-VÀ-NHÓM dòng 4: "▷ hệ thống thật: thứ tự đến tùy ý, vì thế cần Bổ đề". Cách ghi này giống ghi chú ở s03-02 của mạch 3.
- Thêm chú thích ở CHIA-ĐẦU-VÀO: "▷ mỗi vị trí đúng một đoạn: không đọc bản sao hai lần (s02-01: 26)".

### lec02-s02-05 — Chạy tay
- Hình tốt. Chỉ cần:
  - ghi tên hàm người viết lên hai cột: "MAP-ĐẾM-TỪ" ở cột chạy Map, "REDUCE-CỘNG: 1+1 = 2" ở cột chạy Reduce;
  - ghi rõ giá trị h trên các mũi tên.

### lec02-s02-06 — Cài đặt
Trang còn nhiều chỗ trống. Đề xuất viết lại ba ý và thêm một hình nhỏ:
1. "Map phải trả **dãy**, không trả **tập**: nếu dùng tập, hai cặp (mèo, 1) chập làm một, ra c(mèo) = 1, sai."
2. "**Mọi máy phải dùng cùng một h**: băm CRC-32 lấy dư r. Không dùng hàm băm có hạt ngẫu nhiên theo tiến trình. Nếu không, hai cặp chó có thể tới hai reducer khác nhau và phát ra hai cặp (chó, 1)."
3. Hadoop Streaming:
   - Thêm hình: cột dòng đã sắp theo khóa "chim 1 | chó 1 | chó 1 | mèo 1 | mèo 1", có vạch đậm ở chỗ khóa đổi.
   - Nhãn: "Reduce giữ một biến tổng, phát ra khi khóa đổi".
   - Từ đó suy ra **bộ nhớ của reducer là O(1)**, không phải c(w).

### lec02-s02-07 — Tính đúng
- Phát biểu **một bất biến chung**, giống s04-05: "Từ sau chạy Map, tổng các giá trị mang khóa w, tính trên mọi máy, luôn bằng c(w)."
- Viết lại bảng thành các cột: Bước | Vì sao bất biến được giữ | **Ví dụ chó**. Cột ví dụ: 2 cặp → L_chó = [1, 1] → 1 lần gọi → 2.
- Sửa "mỗi từ một cặp" thành "**mỗi lần xuất hiện** một cặp (w, 1)". Câu "mỗi từ một cặp" mâu thuẫn với hình s02-05, nơi mèo có hai cặp.

### lec02-s02-08 — Chi phí
- Viết rõ: "Σ_w (c(w) − 1) = Σℓᵢ − (số từ khác nhau) = 5 − 3 = 2 (mèo 1, chó 1, chim 0)".
- Thêm một dòng "**tốt nhất = xấu nhất**: I = H = Σℓᵢ với mọi đầu vào; số phép cộng nằm giữa 0 (mọi từ khác nhau) và Σℓᵢ − 1 (chỉ một từ)".
- Thêm một dòng **bộ nhớ**: Map O(1) mỗi cặp; Reduce O(1) nếu cộng dần (xem s02-06).
- Hình nhỏ: 5 ô từ → 5 mũi tên cặp, đánh số khớp với I và H.

### lec02-s02-09, s02-10 — Thời gian pha và cải tiến (sửa trình tự, giữ nguyên 2 trang)
- **s02-09: chỉ đánh giá thuật toán đếm từ đã học.**
  - Giữ hình 4 máy (1, 1, 1, 5 s) cùng hai dải "một máy" và "Map không cộng".
  - Chuyển **Nhận xét lệch tải** từ s02-10 sang đây, ghi rõ là **trường hợp xấu nhất**: từ phổ biến nhất chiếm gần hết văn bản, pha Reduce ≈ (Σℓᵢ − 1)τ.
  - Ghi chú: "mô hình chỉ đếm phép cộng; thời gian truyền nằm trong C (s02-08)".
  - Sửa lỗi dàn trang: dấu "." rơi xuống dòng riêng dưới S₃.
- **s02-10: "Cải tiến: cộng tại máy" theo vòng rút gọn.**
  - Ý tưởng: dời dải "Map cộng tại máy" của s02-09 sang đây.
  - Mã giả 2 dòng: "CHẠY-MAP rồi cộng các cặp cùng khóa trong Z_p ▷ đầy đủ: CHẠY-MAP-CÓ-COMBINE, mạch 3". Đúng nhờ "đổi nhóm" ở s02-01.
  - Độ phức tạp: giữ công thức T_P, ghi **n = 16** trên trang và đổi ký hiệu n thành chữ khác (hoặc "n số hạng của một khóa") để không trùng với "n văn bản".
  - Thêm một dòng chứng minh: n/P + P ≥ 2√n, dấu bằng khi P = √n, nên **T_P nhỏ nhất** tại đó (không chỉ "hai pha bằng nhau").
  - Thay bảng bằng **đồ thị**: trục hoành P = 1, 2, 4, 8, 16 (thang log). Đường Map giảm 15 → 0, đường Reduce tăng 0 → 15, tổng hình chữ U đáy 6 tại P = 4. Đường ngang 15 cho "Map không cộng". Các đường hiện theo lượt bấm, giữ bảng S_P thu nhỏ bên cạnh.

### lec02-s02-11 — Bài tập
- Ghi mã "**Bài tập 02.1**" cho khớp mục 2 ở s08-06.
- Giấu lời giải sau một lượt bấm.
- Thêm câu (b) để kiểm tra phần thời gian: "100 bản ghi, 60 bản có a = 1, Map không gộp: pha Reduce ít nhất bao nhiêu τ? Nếu Map gộp tại 4 máy chia đều thì sao?" Đáp số câu đầu là 59τ.

### lec02-s02-00 — Trang mở mạch
- Thêm "chi phí truyền thông" và "tính đúng" vào dòng từ khóa. Hiện tại "thời gian pha" có mặt nhưng hai mục chiếm 2 trang này lại không.

---

## Ngân sách trang (NT-DSFA-16)

Nếu tính phần giảng là mạch 1–8 (mạch 9 là bài tập trên lớp), bài đang có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng bằng trần**. Vì vậy mọi đề xuất trên đều **sửa tại chỗ, không thêm trang**:
- chứng minh Bổ đề đặt trên s02-01;
- hình Hadoop Streaming đặt vào chỗ trống của s02-06;
- bất biến và ví dụ chó thay bảng ở s02-07;
- tốt nhất/xấu nhất và bộ nhớ thêm vào s02-08;
- s02-09 và s02-10 chỉ đổi vai (đánh giá ↔ cải tiến), vẫn 2 trang.

Mạch 2 giữ nguyên 12 trang.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 8 |
