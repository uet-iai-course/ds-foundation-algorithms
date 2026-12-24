# Nhận xét của Claude CLI (thay Codex): mạch 1 "Biểu diễn tương đồng: tập shingle và chữ ký MinHash", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 11 trang (lec05-s01-01, lec05-s01-02, lec05-s01-03, lec05-s01-04, lec05-s01-05, lec05-s01-06, lec05-s01-07, lec05-s01-08, lec05-s01-09, lec05-s01-10, lec05-s01-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach1-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Biểu diễn tương đồng: tập shingle và chữ ký MinHash" (mạch 1) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/1

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec05-s01-01, lec05-s01-02, lec05-s01-03, lec05-s01-04, lec05-s01-05, lec05-s01-06, lec05-s01-07, lec05-s01-08, lec05-s01-09, lec05-s01-10, lec05-s01-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s01-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét mạch 1 (bản sửa lần hai, lec05-s01-01 … lec05-s01-11): Biểu diễn tương đồng: tập shingle và chữ ký MinHash

## Kể lại như sinh viên

*Tôi học phần này lần đầu và chỉ đọc mặt trang. Từ các bài trước tôi đã biết Jaccard, cách trộn hai tập đã sắp, và phương sai của biến chỉ báo.*

### 1. Ý đồ của phần này

Có một kho 10⁶ tài liệu, mỗi tài liệu 50 000 ký tự. Cần tìm các cặp gần trùng, như bài đạo văn, trang phản chiếu hay bản tin đăng lại. Nếu biến mỗi tài liệu thành tập khoảng 50 000 phần tử rồi trộn từng cặp, mỗi cặp tốn tới 10⁵ phép so. Có 5·10¹¹ cặp nên tổng cộng tới 5·10¹⁶ phép so, tức tới 579 ngày (lec05-s01-05).

Phần này tách việc thành hai bài toán:
- Bài toán 1: biến tài liệu thành tập, sao cho Jaccard đo được mức giống nhau.
- Bài toán 2: thay mỗi tập bằng một chữ ký ngắn n số. Tỷ lệ tọa độ trùng có trung bình bằng Jaccard. Mỗi cặp chỉ còn 256 phép so, cả kho còn 1,48 ngày, dù vẫn so mọi cặp (lec05-s01-10).

Mạch đi từ con số 579 ngày tới hai đề bài. Mỗi đề bài có một ví dụ và một trang ứng dụng.

Chỗ chưa kể lại được:
- Giống đến mức nào thì gọi là "gần trùng": **không rút ra được từ trang chiếu (lec05-s01-05)**. Con số 0,8 chỉ xuất hiện ở câu cuối của lec05-s01-11, nằm trong một câu về Lee 2022.
- lec05-s01-05 nói dãy ngắn "giữ Jaccard". lec05-s01-01 và lec05-s01-09 lại nói "ước lượng", và lec05-s01-10 cho ŝ = 1/2 trong khi SIM = 1/4. Tôi chỉ hiểu "giữ" nghĩa là "đúng trung bình" khi đã tới lec05-s01-10.

### 2. Các phương pháp xuất hiện

**Trộn hai tập đã sắp** (nhắc lại, lec05-s01-02 và lec05-s01-05)
- Hai tập đã sắp được duyệt song song, nên tốn |S|+|T| phép so.
- Trang ghi "tập ≈ 50 000 phần tử", nên tôi tự suy được 10⁵ = 50 000 + 50 000. Kể được.

**(A) tập ký tự, (B) cả chuỗi, (C) tập đoạn hai ký tự** (lec05-s01-07)
- Ý tưởng của (C): cắt mọi đoạn 2 ký tự liên tiếp và giữ mỗi đoạn một lần. Như vậy thứ tự bên trong đoạn được giữ, còn một chỗ sửa chỉ ảnh hưởng tại chỗ.
- (A) lấy tập các ký tự. Cặp gần trùng được 4/5. Nhưng ab và ba khác hẳn mà vẫn được 1 ("khác mà bằng 1"), nên hỏng yêu cầu (2).
- (B) lấy cả chuỗi làm một phần tử. Khác một ký tự là Jaccard bằng 0, nên hỏng yêu cầu (1).
- (C) trượt qua chuỗi abcdabd và lấy ab, bc, cd, da, ab, bd. ab xuất hiện ở vị trí 0 và 4 nhưng tập chỉ giữ một. Đổi d thành x thì 2 đoạn bị phá (cd, da thành cx, xa) và 3 đoạn giữ nguyên. Giao 3, hợp 7, Jaccard 3/7. Cặp khác hẳn được 0. Kết luận: (C) đạt cả hai yêu cầu.
- So với (A): (C) giữ thứ tự bên trong đoạn. So với (B): đoạn ngắn nên một chỗ sửa chỉ phá vài đoạn.

Chỗ chưa kể lại được với (C):
- **k là gì?** lec05-s01-06 viết "đoạn ≤ k ký tự", nhưng k không có ở Đầu vào và cũng không ở dòng Ký hiệu (lec05-s01-02). Tôi đoán (C) ứng với k = 2: **không rút ra được từ trang chiếu (lec05-s01-06)**.
- **"Mọi thứ tự" nghĩa là gì?** lec05-s01-06 đòi "chung nhiều đoạn, mọi thứ tự: Jaccard lớn", nhưng (A) ở trang sau lại hỏng chính vì mất thứ tự. Ví dụ ở lec05-s01-07 chỉ thử việc thay một ký tự, không thử việc đổi chỗ các đoạn. Câu "mọi thứ tự" không có ví dụ nào minh họa: **không rút ra được từ trang chiếu (lec05-s01-06, lec05-s01-07)**.
- **"Tài liệu dài cho gần 1"** (lec05-s01-07, bấm 6). Tôi hiểu câu này là đoạn 2 ký tự dùng tốt cho tài liệu dài. Mạch 3 sẽ dạy điều ngược lại: với k nhỏ, mọi tài liệu dài đều chung gần hết các đoạn. Câu này dễ gây hiểu sai (xem góp ý lec05-s01-07).
- **"Shingle" là gì?** Chữ này có ở tiêu đề và ở "Elasticsearch shingle". Không trang nào nói "đoạn liên tiếp = shingle". Tôi đoán được, nhưng không có chữ nào trên trang xác nhận.

**Chữ ký** (bài toán 2, lec05-s01-09 và lec05-s01-10)
- Ý tưởng: mỗi tập thành n số theo một quy tắc ngẫu nhiên dùng chung cho mọi tập. Đếm số tọa độ trùng rồi chia cho n ra ŝ. Trung bình của ŝ bằng Jaccard.
- Ví dụ: S₁ = {a, d} có chữ ký (1, 0), S₂ = {c} có (3, 2), S₃ = {b, d, e} có (0, 0). S₁ và S₃ chỉ trùng ở tọa độ 2, nên ŝ = 1/2, trong khi SIM thật là 1/4. Lời giải ở bấm 4 nói kết quả không sai, vì chỉ kỳ vọng của ŝ mới bằng SIM. Tôi kể được ý "tập cố định, chữ ký ngẫu nhiên".
- Vì sao giải được vấn đề: mỗi cặp chỉ so 256 số thay vì tới 10⁵. Thanh "chữ ký" ngắn hơn thanh "tập" rất nhiều, nhìn là thấy.

Chỗ chưa kể lại được với chữ ký:
- **Các số 1, 0, 3, 2 từ đâu ra?** Trang chỉ có các cụm rời "giá trị băm", "cho sẵn". Không có chỗ nào báo rằng mạch 5 sẽ tính ra đúng các số này: **không rút ra được từ trang chiếu (lec05-s01-10)**.
- **"n = 256: lệch ≤ 1/32"** (lec05-s01-10). Tôi đọc là ŝ không bao giờ lệch khỏi SIM quá 1/32. Thực ra 1/32 là cận của độ lệch chuẩn (mạch 4, lec05-s04-11; mạch 6 cũng ghi "lệch chuẩn ≤ 1/32"). Trang đang dạy sai nghĩa. Dòng chữ này còn đè lên nhãn "chữ ký" của bảng bên phải (trên ảnh hiện thành "1/32chữ ký").
- **"Đọc theo phần tử kèm tập chứa" và "một lượt"** trông như thế nào, và vì sao cần: **không rút ra được từ trang chiếu (lec05-s01-09)**.
- **"MinHash" là gì?** Chữ này có trong tiêu đề mạch và tên lớp ở lec05-s01-11, nhưng mạch 1 không nói chữ ký tên MinHash vì sao. Chấp nhận được nếu có ghi "mạch 4".

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Đủ từ mặt trang? |
|---|---|---|
| SIM(S,T) = \|S∩T\|/\|S∪T\| (lec05-s01-02) | Tử số đếm phần tử chung, mẫu số đếm mọi phần tử của hai tập. Tỷ số đi từ 0 (rời nhau) đến 1 (bằng nhau). Ở lec05-s01-07: "giao: 3, hợp: 7" ra 3/7. | **Đủ.** Lần này "giao: 3" đã ghi trên trang. |
| Trộn tới \|S\|+\|T\| phép so (lec05-s01-02, lec05-s01-05) | Mỗi phần tử của hai tập được chạm một lần. 50 000 + 50 000 = 10⁵. | Đủ. |
| Var = q(1−q), cộng khi độc lập (lec05-s01-02) | Phương sai của một biến chỉ báo xác suất q. Tổng các biến độc lập thì phương sai cộng lại. | Đủ về nghĩa. Nhưng trang không dùng nó để giải thích 1/32 ở lec05-s01-10, nên tôi không thấy nó dùng vào đâu trong mạch. |
| 5·10¹¹ × 10⁵ = 5·10¹⁶, 1 ns mỗi phép, 579 ngày (lec05-s01-05) | Số cặp nhân số phép so mỗi cặp, nhân thời gian một phép so. | Đủ. |
| Phần tử là đoạn ≤ k ký tự; ≤ ℓ phần tử (lec05-s01-06) | Mỗi phần tử ngắn, và tập không lớn hơn số ký tự. | **k là gì: không rút ra được từ trang chiếu (lec05-s01-06).** |
| ŝ = tỷ lệ tọa độ trùng; E[ŝ] = SIM (lec05-s01-09) | Đếm số tọa độ bằng nhau rồi chia cho n. Lấy trung bình qua các lần rút quy tắc ngẫu nhiên thì bằng Jaccard. Ví dụ: trùng 1 trên 2 tọa độ cho ŝ = 1/2, SIM = 1/4. | Gần đủ. Vì sao trung bình lại ra 1/4 khi lần này được 1/2: không rút ra được (thiếu phân phối 9/16, 6/16, 1/16). |
| n = 256: lệch ≤ 1/32 (lec05-s01-10) | (Tôi hiểu thành: sai số tối đa 1/32.) | **Sai nghĩa.** Đây là độ lệch chuẩn. Liên hệ 1/32 = √(¼ : 256) với dòng q(1−q) ở lec05-s01-02: không rút ra được từ trang chiếu. |
| n ≪ \|S\|; nhớ O(nC) (lec05-s01-09) | Mỗi tập giữ n số, có C tập. | Đủ về bộ nhớ. "Một lượt" thì không. |
| 5·10¹¹ × 256 ns = 1,48 ngày (lec05-s01-10) | Vẫn so mọi cặp, nhưng mỗi cặp rẻ hơn khoảng 400 lần. | Đủ. |

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Trả lại "cộng khi **độc lập**" | s01-02 | **Đã làm** | Gỡ được chỗ lùi của vòng trước. |
| Thêm k, n vào Ký hiệu | s01-02 | Chưa làm | Vì vậy k vẫn trôi nổi ở lec05-s01-06. |
| Ngưỡng gần trùng 0,8 ở khung câu hỏi | s01-05 | Chưa làm | |
| "giữ Jaccard" thành "ước lượng Jaccard (đúng trung bình)" | s01-05 | Chưa làm | Mạch 6 (lec05-s06-03) dùng "giữ Jaccard" cho tập mã, theo nghĩa giữ đúng. Để chữ ký cũng "giữ" là chồng nghĩa. |
| Trả lại "≤ ℓ phần tử"; bỏ O(ℓk) khỏi đề | s01-06 | **Đã làm** | Đề bài không còn lẫn chi phí. Gỡ được chỗ lùi thứ hai. |
| Định nghĩa k | s01-06 | Chưa làm | k cũng không có trong Đầu vào, dù TẠO-TẬP-SHINGLE ở mạch 2 nhận (D, k). |
| Đầu ra viết theo SIM(S(D), S(D′)); làm rõ "mọi thứ tự" | s01-06 | Chưa làm | |
| Hình khối P, Q, R: thứ tự giữa khối và trong khối | s01-06 | Chưa làm | Nửa dưới trang vẫn trống. |
| Đổi tên cột, cho cột hiện cùng lời giải | s01-07 | **Đã làm, tốt** | "gần trùng > khác hẳn?" đọc rõ. Theo `mach.md`, cột cuối hiện cùng lời giải nên không lộ đáp án. |
| Ghi "giao: 3" | s01-07 | **Đã làm** | |
| Vế "tài liệu dài cho gần 1" | s01-07 | Làm, **nhưng sai trọng tâm** | Câu này đúng khi đoạn đủ dài (k = 9, mạch 2). Với đoạn 2 ký tự thì tài liệu dài khác hẳn nhau cũng gần 1 (mạch 3, lec05-s03-03). Xem góp ý. |
| Gọi tên 2-shingle | s01-07 | Chưa làm | |
| Cặp khác hẳn abcd/dcba; ví dụ đổi chỗ | s01-07 | Chưa làm | Chấp nhận được nếu thêm ví dụ đổi chỗ (xem dưới). |
| Hình quy trình dùng chung, cột "làm gì trong hệ thống" | s01-08, s01-11 | Chưa làm | Hai trang giữ nguyên. |
| Hình đọc theo phần tử, chú "mạch 5 đạt" | s01-09 | Chưa làm | Trang giữ nguyên, nửa dưới trống. |
| Câu nguồn gốc các số (1, 0), (3, 2), (0, 0) | s01-10 | Làm rất ít | Có thêm cụm "ví dụ: n = 2", các cụm chữ vẫn rời rạc. |
| Thay "n lớn: lệch ít" bằng con số | s01-10 | Làm, **nhưng sai chữ và lỗi bố cục** | Viết "lệch ≤ 1/32" thay cho "độ lệch chuẩn ≤ 1/32", và dòng này đè lên nhãn "chữ ký". |
| Lời giải kèm 6/16; phân phối của ŝ | s01-10 | Chưa làm | |
| Bài tập cuối mạch trên s01-11 | s01-11 | Chưa làm | |
| Không thêm trang | toàn mạch | **Đã giữ** | 11 trang. |

**Tóm lại:** vòng này sửa đúng hai chỗ lùi (lec05-s01-02, lec05-s01-06) và làm tốt phần lớn ưu tiên 2 (lec05-s01-07). Ưu tiên 3 và 5 chưa động tới (lec05-s01-08, lec05-s01-09, lec05-s01-11 không đổi). Ưu tiên 4 (lec05-s01-10) có làm nhưng sinh ra hai lỗi mới: sai nghĩa "lệch" và chữ đè lên nhau. Cả ba hình đề xuất (lec05-s01-06, lec05-s01-09, dải quy trình) vẫn chưa có.

---

## Kiểm trình tự trình bày (NT-DSFA-14)

Mạch 1 là mạch mở đầu. Mỗi bài toán chỉ cần đi bài toán → ví dụ → ứng dụng (một lần), sau đó là bài tập cuối mạch. Tính chất, ý tưởng, mã giả, cài đặt và đánh giá thuộc mạch 2–5; tôi đã đối chiếu với `cac-mach-khac.md`.

| Bước | Bài toán 1 | Bài toán 2 | Đánh giá |
|---|---|---|---|
| Bài toán | lec05-s01-06 | lec05-s01-09 | Đúng chỗ. Đề bài toán 1 thiếu k ở Đầu vào. |
| Ví dụ | lec05-s01-07 | lec05-s01-10 | Đúng chỗ, nhưng cả hai ví dụ chen một **tính chất** chưa chứng minh (xem 2, 3). |
| Ứng dụng | lec05-s01-08 | lec05-s01-11 | Mỗi bài toán một lần. Vai trò trong hệ thống chưa rõ. |
| Bài tập cuối mạch | — | — | **Lệch: vẫn không có.** |

Các chỗ lệch:
1. **Không có bài tập cuối mạch.** Mạch kết thúc bằng bảng thư viện (lec05-s01-11).
2. **lec05-s01-07, bấm 6: tính chất đặt vào ví dụ, lại thiếu điều kiện.** "Tài liệu dài cho gần 1" là tính chất của mạch 2 (lec05-s02-03, cận (|A|−k)/(|A|+k)). Cận này chỉ có ý nghĩa khi k đủ lớn (mạch 3). Câu này phải kèm điều kiện và chỉ tới mạch 2–3.
3. **lec05-s01-10: tính chất đặt vào ví dụ mà không chỉ nguồn.** "Lệch ≤ 1/32" là kết quả của mạch 4 (lec05-s04-11), lại ghi sai thành sai số tối đa. Cần ghi "độ lệch chuẩn ≤ 1/32 (mạch 4)".
4. **Mô hình bài toán 2 (lec05-s01-09) chưa thuật toán nào đạt mà không báo trước.** "Một lượt; nhớ O(nC)": CHỮ-KÝ-HOÁN-VỊ ở mạch 4 nhớ nR + nC và đọc theo π (lec05-s04-12), phải tới mạch 5 mới đạt. Sinh viên sẽ thấy mạch 4 như chưa giải được bài toán.
5. **Ứng dụng chưa nêu vai trò trong hệ thống.**
   - lec05-s01-11 chỉ có tên lớp.
   - lec05-s01-08 có cột "Vai trò", nhưng ghi lĩnh vực ("đạo văn mã nguồn"), chưa ghi hệ thống làm gì với tập.
   - Lee 2022 và Elasticsearch có mặt ở cả hai trang mà không nói đây là hai bước của cùng một quy trình, nên trông như nêu ứng dụng hai lần.

---

## Góp ý theo trang

### lec05-s01-10 (sửa trước tiên: có lỗi sai nghĩa và lỗi hiển thị)
- **Sửa bố cục:** chuyển dòng "n = 256 …" xuống dưới bảng cặp | ŝ | SIM ở cột trái, hoặc sang bảng phải ngay dưới "256 phép so". Không để đè lên nhãn "chữ ký".
- **Sửa chữ:** "n = 256: **độ lệch chuẩn** của ŝ ≤ 1/32 (mạch 4)". Có thể thêm nửa dòng nối với lec05-s01-02: "mỗi tọa độ là chỉ báo, q(1−q) ≤ 1/4; 256 tọa độ độc lập: √(1/4 : 256) = 1/32". Như vậy dòng tiên quyết mới có chỗ dùng ngay trong mạch.
- **Thay năm cụm rời** ("tập: cố định / chữ ký: ngẫu nhiên / giá trị băm / ví dụ: n = 2 / cho sẵn") bằng hai câu: "Tập cố định. Chữ ký gồm n = 2 giá trị băm, sinh theo một quy tắc ngẫu nhiên chung cho cả ba tập; ở đây cho sẵn, mạch 5 sẽ tính ra đúng (1,0), (3,2), (0,0)." Mạch 5 (lec05-s05-05) quả thật trả về đúng các số này, nên đây là sợi chỉ xuyên suốt đáng nói ra.
- **Nối dài lời giải ở bấm 4:** "… mỗi tọa độ trùng với xác suất 1/4; với n = 2, ŝ = 0, 1/2, 1 với xác suất 9/16, 6/16, 1/16; trung bình 1/4". Tùy chọn: cùng lượt bấm, một biểu đồ ba cột nhỏ (cao 9, 6, 1 phần 16), vạch dọc "trung bình = 1/4 = SIM", mũi tên "lần này: 1/2".

### lec05-s01-07
- **Viết lại dòng bấm 6** để không dạy sai: "3/7 thấp vì chuỗi chỉ có năm đoạn. Tài liệu 50 000 ký tự, đoạn 9 ký tự: một chỗ sửa còn Jaccard ≥ 0,9996 (mạch 2). Đoạn 2 ký tự thì quá ngắn: tài liệu dài nào cũng chung gần hết (mạch 3)." Câu này còn báo trước lý do mạch 3 phải chọn k.
- **Thêm ví dụ đổi chỗ** để kiểm được vế "mọi thứ tự" của đề bài. Đặt cùng lượt bấm 6, một dòng: "xyzabc ↔ abcxyz: (B) 0; (C) {xy, yz, za, ab, bc} và {ab, bc, cx, xy, yz}, giao 4, hợp 6, Jaccard 2/3". Không cần thêm trang.
- Nhãn hàng: "(C) đoạn hai ký tự liên tiếp (2-shingle)".

### lec05-s01-06
- **Đầu vào:** "D (ℓ ký tự), độ dài đoạn k". Mô hình: "phần tử: k ký tự liên tiếp (k = 1: cách (A); k = ℓ: cách (B); chọn k ở mạch 3)". Cách viết này khớp với lec05-s02-01 ("k = 1 là cách (A), k = ℓ là cách (B)").
- **Đầu ra:** "với hai tài liệu D, D′: (1) chung nhiều đoạn, **kể cả khi các đoạn văn đổi chỗ**, thì SIM(S(D), S(D′)) lớn; (2) chung ít đoạn thì nhỏ".
- **Hình cho nửa dưới đang trống**, gồm ba hàng khối màu:
  - D = [P xanh][Q cam][R tím].
  - D′ = [Q cam][P xanh][R′ tím, một ô vàng], chú thích "đổi chỗ khối, sửa một ký tự: (1) SIM lớn".
  - D″ = ba khối xám, chú thích "(2) SIM nhỏ".
  - Dòng cuối: "thứ tự **giữa** khối: bỏ qua; thứ tự ký tự **trong** khối: phải giữ (vì vậy (A) hỏng)".

### lec05-s01-09
- Dòng Mô hình: "n ≪ |S| (256 so với ≈ 50 000); một lượt; nhớ O(nC). Mạch 4 chưa đạt, mạch 5 đạt."
- **Hình cho nửa dưới trống**, dùng đúng ba tập của lec05-s01-10:
  - Trái: dòng dữ liệu "a → {S₁}, b → {S₃}, c → {S₂}, d → {S₁, S₃}, e → {S₃}", mũi tên "đọc một lượt, không lưu lại".
  - Phải: ba cột, mỗi cột 2 ô; ở trạng thái cuối, các ô điền (1,0), (3,2), (0,0).
  - Chú thích: "chỉ giữ n·C = 6 ô". Hình này nối thẳng sang lec05-s04-01 ("đọc hàng (r, K(r)) một lượt").

### lec05-s01-05
- Khung câu hỏi: "… tìm cặp gần trùng (Jaccard > 0,8)".
- Đổi "giữ Jaccard" thành "ước lượng Jaccard (đúng trung bình)", cho khớp lec05-s01-01, lec05-s01-09 và nghĩa "giữ" ở mạch 6.

### lec05-s01-02
- Dòng Ký hiệu: "ℓ ký tự; k ký tự mỗi đoạn; n số mỗi chữ ký; C tài liệu".

### lec05-s01-08 và lec05-s01-11
- Đặt cùng một dải quy trình ở đầu hai trang: tài liệu → **tập đoạn** → **chữ ký** → cặp ứng viên → Jaccard thật > 0,8 → bỏ bản trùng hoặc báo cáo.
  - lec05-s01-08 tô ô "tập đoạn".
  - lec05-s01-11 tô ô "chữ ký".
- Đổi cột "Vai trò" ở lec05-s01-08 thành "Hệ thống làm gì với tập":
  - MOSS: báo cặp bài nộp nghi chép.
  - Broder 1997: gom cụm trang gần trùng.
  - Lee 2022: tập 5 từ, đưa sang chữ ký.
  - Elasticsearch `shingle`: tạo cụm từ, chuyển cho `min_hash`.
- Thêm cột "Làm gì" ở lec05-s01-11:
  - `MinHash`: tạo chữ ký, ước lượng Jaccard một cặp.
  - `MinHashLSH`: chữ ký trên cụm máy, tìm cặp gần (Bài 06).
  - `min_hash`: tạo chữ ký khi lập chỉ mục.

### Bài tập cuối mạch (phần trống cuối lec05-s01-11, không thêm trang)
- **Câu hỏi:**
  - (a) Jaccard theo đoạn 2 ký tự của abcab và cabab?
  - (b) Chữ ký n = 4 của hai tập này trùng 1 tọa độ, nên ŝ = 1/4. Chữ ký sai à?
  - (c) Vì sao Lee 2022 vẫn kiểm lại Jaccard thật > 0,8?
- **Lời giải (bấm hiện):**
  - (a) {ab, bc, ca} và {ca, ab, ba}: giao 2, hợp 4, Jaccard 1/2.
  - (b) Không sai: E[ŝ] = 1/2, còn độ lệch chuẩn với n = 4 là 1/4, nên lệch 1/4 là bình thường.
  - (c) ŝ chỉ đúng trung bình, nên cặp ứng viên phải được kiểm lại bằng Jaccard thật.
- Câu này dùng lại cả hai bài toán, ngưỡng 0,8 và bài học về kỳ vọng.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 11 + 11 + 11 + 14 + 16 + 9 = **72 trang, đúng trần**.
- Mọi đề xuất trên đều sửa tại chỗ: hình đặt vào nửa trống của lec05-s01-06 và lec05-s01-09, thêm dòng hoặc lượt bấm ở lec05-s01-07 và lec05-s01-10, bài tập đặt ở phần trống của lec05-s01-11. **Không thêm trang.**
- Nếu muốn bài tập có trang riêng, phải gộp lec05-s01-03 (Mục tiêu) với lec05-s01-04 (Nội dung) thành một trang hai cột. Tổng vẫn 72.

## Thứ tự ưu tiên sửa

1. **lec05-s01-10:** sửa chữ đè, đổi "lệch" thành "độ lệch chuẩn (mạch 4)", thêm câu nguồn gốc các số, thêm 9/16, 6/16, 1/16 vào lời giải.
2. **lec05-s01-07:** viết lại dòng bấm 6 (k đủ lớn mới gần 1), thêm ví dụ đổi chỗ xyzabc/abcxyz, gọi tên 2-shingle.
3. **lec05-s01-06:** k vào Đầu vào và Mô hình, viết lại Đầu ra theo cặp tài liệu, thêm hình khối giữa và trong.
4. **lec05-s01-09:** hình dòng phần tử và cột chữ ký, chú "mạch 5 đạt".
5. **lec05-s01-11:** bài tập cuối mạch. Cùng với lec05-s01-08: dải quy trình và cột vai trò.
6. **lec05-s01-05 và lec05-s01-02:** ngưỡng 0,8, sửa chữ "giữ Jaccard", thêm k, n vào Ký hiệu.

---

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
