# Nhận xét của Claude CLI (thay Codex): mạch 3 "Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle", Bài 05 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html` tại `d2561ad`; 11 trang (lec05-s03-00, lec05-s03-01, lec05-s03-02, lec05-s03-03, lec05-s03-04, lec05-s03-05, lec05-s03-06, lec05-s03-07, lec05-s03-08, lec05-s03-09, lec05-s03-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-05-bieu-dien-tuong-dong-shingling-va-minhash.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec05-s03-00, lec05-s03-01, lec05-s03-02, lec05-s03-03, lec05-s03-04, lec05-s03-05, lec05-s03-06, lec05-s03-07, lec05-s03-08, lec05-s03-09, lec05-s03-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec05-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc xong 11 ảnh trang, `mach.md`, `cac-mach-khac.md` và nhận xét lần trước; báo cáo đầy đủ ở dưới.

# Nhận xét bản sửa lần này: mạch 3 "Chuẩn hóa khoảng trắng, chọn độ dài và băm shingle" (lec05-s03-00 … s03-10)

**Tóm tắt.** Lần sửa này rất nhỏ, chỉ chạm vào hai trang:

- **lec05-s03-02:** đã tách thành hai tiêu chí, có đánh số (1) "tài liệu lạ ít chung shingle" và (2) "mã 4 byte: 20^k > 2³² mới dùng hết mã". Câu khó hiểu "trải gần hết 2³²" đã bị bỏ.
- **lec05-s03-08:** dòng mệnh đề đã có giả thiết "Nếu g ngẫu nhiên".

Chín trang còn lại giữ nguyên. Hai chỗ ưu tiên số 1 và số 2 lần trước mới sửa được một nửa:

- Trang vẫn không nói vì sao chọn k = 9. Bây giờ chỗ này còn lộ rõ hơn, vì tiêu chí (2) và bài tập ở s03-10 đều cho kết quả k = 8.
- "g ngẫu nhiên" ở s03-08 vẫn chưa được nối với câu "g cố định, như CRC32" ở s03-06.

Toàn bộ phần hiện dần theo lượt bấm, các tiêu đề, câu nối sang mạch 4 và bài tập vẫn như cũ.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên trang, cộng với những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Mạch 2 cho em tập k-shingle. Mạch này chỉ ra tập ấy còn ba giới hạn:
- Một bài dàn dòng lại chỉ khác ký tự trắng, vậy mà Jaccard tụt còn 1/3 (s03-01).
- Tập 9-shingle tốn bộ nhớ gấp chín tài liệu (s03-01).
- Nếu k nhỏ thì hai tài liệu lạ cũng chung nhiều shingle (s03-02).

Mạch sửa bằng ba quyết định: chuẩn hóa khoảng trắng, chọn k đủ lớn (k = 9), băm mỗi shingle thành mã 4 byte. Gộp lại thành thuật toán TẠO-TẬP-MÃ. Sau đó mạch kiểm ba điều: băm giữ được Jaccard khi g đơn ánh; trùng mã hiếm (kỳ vọng khoảng 1 cặp); thời gian cùng bậc với TẠO-TẬP-SHINGLE và bộ nhớ chỉ còn 4/9.

Những chỗ em **không rút ra được từ trang chiếu**:
- Ở quy mô thật (50 000 ký tự), dàn dòng lại làm Jaccard giảm bao nhiêu? Trang chỉ có ví dụ 5 và 7 ký tự, cho 1/3, nghe rất quá đà. (lec05-s03-01)
- Làm xong tập mã thì còn vướng gì để mạch 4 phải giải tiếp? (lec05-s03-09)

### 2. Từng phương pháp

**a) CHUẨN-HÓA-KHOẢNG-TRẮNG.** Kể lại được đủ.
- *Ý tưởng:* mọi dãy ký tự trắng liền nhau đều thay bằng một dấu cách.
- *Từng bước:* đọc từng ký tự. Gặp ký tự trắng thì chỉ nối một ␣ khi kết quả chưa tận cùng bằng ␣. Gặp ký tự khác thì chép nguyên. (s03-04)
- *Vì sao giải được:* hai bản chỉ khác khoảng trắng trở thành cùng một chuỗi. ab␣␣↵ab thành ab␣ab, Jaccard bằng 1. (s03-05)
- *Khác cách trước ở đâu:* đây là bước mới, chạy trước khi trượt cửa sổ. Nếu cắt rồi mới chuẩn hóa thì sinh ra "shingle" chỉ có một ký tự ␣, Jaccard còn 3/4. (s03-06)
- *Còn thiếu:* ␣ ở đầu và cuối tài liệu có bỏ không? Tab, dấu cách không ngắt có được tính là ký tự trắng không? Không rút ra được từ trang chiếu. (lec05-s03-04, s03-06)

**b) Chọn độ dài k** (s03-02).
- *Ý tưởng:* chọn k sao cho số chuỗi có thể có (20^k) lớn hơn nhiều số shingle của một tài liệu. Ngoài ra, nếu muốn băm về 4 byte thì cần 20^k > 2³².
- *Em kể lại được:*
  - k = 4 "quá sát": 20⁴ chỉ gấp 3,2 lần số shingle của bài báo.
  - k = 5 hợp với thư: gấp 1 600 lần.
  - Tiêu chí (2): k = 4 chỉ dùng 3,7·10⁻⁵ số mã 4 byte.
- *Không rút ra được từ trang chiếu (lec05-s03-02):*
  - **Cơ chế của (1).** Vì sao "lớn hơn nhiều" thì tài liệu lạ ít chung shingle? Trang không nói rằng mỗi tài liệu chỉ chiếm một phần rất nhỏ (w/20^k) trong số các chuỗi có thể có.
  - **Vì sao (2) quan trọng.** "Dùng hết mã" để làm gì? Trang không nói ý: cùng tốn 4 byte cho mỗi phần tử, 4-shingle để nguyên chỉ phân biệt được 1,6·10⁵ giá trị, còn 9-shingle băm về 4 byte phân biệt được tới 4,3·10⁹ giá trị.
  - **Vì sao chọn 9?** Theo (1), nếu lấy mức "gấp 1 600" như thư thì bài báo chỉ cần k = 7. Theo (2) thì cần k ≥ 8 (chính lời giải ở s03-10 cho k = 8). Trang không nói 9 là "dư một" so với cả hai ngưỡng. Vạch k = 9 cũng không có nhãn "gấp bao nhiêu" như k = 4 và k = 5.
  - **Mâu thuẫn trong hình.** Tiêu chí (2) bảo phải vượt 2³², nhưng vùng bên phải vạch 2³² lại ghi "băm có thể trùng", nghe như vùng nên tránh. Đường k = 9 còn cắt ngang chữ "băm | có thể trùng".
  - **Cơ số 20.** Chỉ có chữ "cơ số: 20 ký tự" ở góc hình, không có lý do.

**c) Hàm băm g** (s03-03, s03-05, s03-06, s03-07).
- *Ý tưởng:* đổi mỗi shingle 9 byte thành một số 4 byte. Cả kho dùng chung một g, nên cùng shingle thì cùng mã.
- *Ví dụ:* g(xy) = 4·idx(x) + idx(y), tức ô ở hàng x, cột y của lưới 4×4.
- *Vì sao giữ được Jaccard:* g không gộp hai phần tử khác nhau thì giao và hợp giữ nguyên số phần tử. (s03-07)
- *Không rút ra được từ trang chiếu (lec05-s03-08):* s03-06 nói "g cố định … như CRC32: cùng chuỗi, cùng mã ở mọi lần chạy". s03-08 lại nói "Nếu g ngẫu nhiên". Vậy g là ngẫu nhiên hay cố định? Xác suất ≤ 1/B tính trên cái gì? CRC32 có thỏa giả thiết này không?

**d) TẠO-TẬP-MÃ** (s03-04). Kể lại được đủ.
- *Ý tưởng:* làm như TẠO-TẬP-SHINGLE, nhưng chuẩn hóa trước và cất mã thay cho chuỗi.
- *Từng bước:* chuẩn hóa D thành D*, đếm ℓ*, trượt cửa sổ k ký tự trên D*. Mỗi cửa sổ băm thành mã v; v chưa có trong bảng băm thì chèn vào. Cuối cùng trả S.
- *Khác TẠO-TẬP-SHINGLE:* hai hộp vàng "mới" ở s03-03. Trên mã giả, các dòng mới không được đánh dấu.
- *Được gì:* thời gian cùng bậc; bộ nhớ 199 968 byte thay 449 928 byte (s03-09).

### 3. Từng công thức

| Công thức (trang) | Kể lại bằng lời | Đủ từ trang? |
|---|---|---|
| Giao 2, hợp 6, Jaccard 1/3 (s03-01) | Hai bản chung 2 trong 6 shingle khác nhau | Đủ |
| 449 928 = 49 992 × 9 (s03-01) | Số cửa sổ × 9 byte | Đủ |
| 20^k ≫ số shingle; "gấp 3,2", "gấp 1 600" (s03-02) | Số chuỗi có thể có chia cho số chuỗi tài liệu dùng | Đủ ý; **thiếu cơ chế, thiếu ngưỡng và thiếu tỷ lệ của k = 9** |
| 20^k > 2³²; 3,7·10⁻⁵ (s03-02) | Số chuỗi có thể có so với số mã; 1,6·10⁵ / 4,3·10⁹ | Con số đủ; **vì sao "dùng hết mã" là điều cần thì không rút ra được từ trang chiếu** |
| g(q) ∈ {0,…,B−1}, B = 2³² (s03-03) | Mã vừa 4 byte | Đủ |
| Đầu ra g(S_k(D*)) (s03-04) | Ảnh qua g của tập shingle của chuỗi đã chuẩn hóa | Đủ |
| g(xy) = 4·idx(x) + idx(y) (s03-05) | Hàng x, cột y; idx của a, b, ␣, ↵ là 0, 1, 2, 3 | Đủ |
| SIM(g(S), g(T)) = SIM(S, T); g(S∩T) = g(S)∩g(T), \|g(X)\| = \|X\| (s03-07) | Đổi tên một-một thì giao và hợp giữ nguyên số phần tử | Đủ |
| E[N] ≤ C(\|S∪T\|, 2) · 1/B (s03-08) | (1) số cặp phần tử trong hợp; (2) xác suất một cặp trùng mã | Phần lớn đủ. **Vì sao nhân được** (kỳ vọng của tổng bằng tổng các kỳ vọng) chỉ được gợi bằng chữ "tổng chỉ báo". **Xác suất tính theo cái gì** thì không rút ra được từ trang chiếu |
| E[N] ≤ 1,16; "Jaccard đổi cỡ 10⁻⁵" (s03-08) | Khoảng một cặp trùng mỗi cặp tài liệu | Con số đủ; **vì sao một lần trùng đổi Jaccard cỡ 1/\|S∪T\| thì không rút ra được từ trang chiếu** |
| O(ℓ + w*k), 4w* byte (s03-09) | Chuẩn hóa một lượt, cộng w* lần cắt và băm | Đủ |
| 20⁷ < 2³² < 20⁸, k = 8 (s03-10) | k nhỏ nhất để số chuỗi có thể có vượt số mã | Đủ; **nhưng nó mâu thuẫn ngầm với k = 9 ở s03-02** |

---

## Đối chiếu với nhận xét lần trước

Bảng chỉ liệt kê những đề xuất lần trước còn ở trạng thái "chưa làm" hoặc "làm một phần". Các mục đã làm tốt ở vòng trước (mã giả chuẩn hóa, dòng giả thiết, idx, dòng chứng minh đơn ánh, w*, số bài tập…) vẫn giữ nguyên và vẫn tốt.

| Đề xuất trước | Trang | Trạng thái vòng này | Đánh giá |
|---|---|---|---|
| Tách hai tiêu chí chọn k | s03-02 | **Đã làm** | Tốt: (1) ở đầu trang, (2) ở cuối trang, bỏ câu "trải gần hết". Nhưng (2) chỉ nêu điều kiện, chưa nói vì sao cần |
| Biện minh k = 9 ("đạt cả hai, dư một") | s03-02 | **Chưa làm** | Nay nặng hơn: trang ghi 20^k > 2³² ngay bên cạnh vạch k = 9, còn s03-10 tính ra k = 8 |
| Vạch 20⁶, 20⁷; đổi nhãn "băm có thể trùng" | s03-02 | Chưa làm | Nhãn này ngược nghĩa với (2); đường k = 9 còn đè lên chữ |
| Giải thích cơ số 20 | s03-02 | Chưa làm | |
| Gỡ mâu thuẫn "g cố định" với "xác suất" | s03-06, s03-08 | **Làm một phần** | "Nếu g ngẫu nhiên" đã thành giả thiết của mệnh đề, nhưng chưa nói g được chọn ngẫu nhiên *một lần* rồi cố định, và chưa nói gì về CRC32 |
| Dòng chứng minh E[N] | s03-08 | Chưa làm | Vẫn chỉ có "tổng chỉ báo". Câu "thì" nay bị cắt lửng sang dòng định nghĩa N |
| Lý do của "10⁻⁵" | s03-08 | Chưa làm | |
| Hình dải B ô | s03-08 | Chưa làm | Nửa dưới trang vẫn trống |
| Tốt nhất và xấu nhất | s03-09 | Chưa làm | |
| Câu nối sang mạch 4 | s03-09 | Chưa làm | s06-02 vẫn ghi mũi tên đỏ "tập mã tới 10⁵ phép so mỗi cặp", nhưng mạch 3 không nói |
| Đánh dấu dòng mới trong mã giả | s03-04 | Chưa làm | |
| Chú giải ô xám, "g đơn ánh trên 16 chuỗi" | s03-05 | Chưa làm | Nhãn "chưa chuẩn hóa" vẫn lơ lửng |
| Bảng "Cần lưu ý" | s03-06 | Chưa làm | |
| Tiêu đề "Tính đúng" cho s03-07; chú thích dưới hộp băm ở s03-03 | s03-07, s03-03 | Chưa làm | |
| Sửa tiêu đề "trước khi cắt cửa sổ"; nhãn ①②③ | s03-03 | Chưa làm | |
| Mũi tên ␣a ↔ ↵a; số liệu quy mô thật | s03-01 | Chưa làm | |
| Đánh số lại câu; viết đủ lời giải câu 3; lời giải hiện theo bấm | s03-10 | Chưa làm | |
| Hiện dần theo bấm ở s03-01, 02, 03, 06, 07, 10 | nhiều trang | Chưa làm | Chỉ s03-05 có lượt bấm |
| Thêm TẠO-TẬP-MÃ vào dòng từ khóa | s03-00 | Chưa làm | |

**Đếm lại:** trong 19 mục còn mở, 1 mục đã làm, 1 mục làm một phần, 17 mục chưa làm. Phần sửa lần này đúng hướng nhưng dừng ở nửa đường. Tách được (1) và (2), nhưng thiếu câu kết "k = 9 thỏa cả hai", nên việc tách lại làm lộ ra câu hỏi "vì sao không phải 8?".

---

## Kiểm trình tự NT-DSFA-14

TẠO-TẬP-MÃ là cải tiến của TẠO-TẬP-SHINGLE, nên chỉ cần đi vòng rút gọn (ý tưởng → mã giả → độ phức tạp). Thực tế mạch đi gần đủ vòng: giới hạn (s03-01, 02) → ý tưởng (03) → mã giả (04) → chạy tay (05) → cài đặt (06) → trùng mã và tính chất (07, 08) → chi phí (09) → bài tập (10). Mạch không nhắc lại ứng dụng: đúng quy tắc, vì ứng dụng đã nêu ở s01-08.

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| T1 | **Tính chất đứng sau cài đặt mà tiêu đề không ghi là "Tính đúng".** Mạch 2 (s02-08) và mạch 5 (s05-06) đặt trang tính đúng ở chỗ này và ghi rõ tiêu đề "Tính đúng: …". Ở đây s03-07 có tiêu đề kiểu bài toán ("Trùng mã đổi Jaccard"), nên s03-03 và s03-04 dùng băm khi chưa có lý do nào cho thấy băm an toàn | s03-07, s03-08 | Trung bình |
| T2 | **Hiện dần theo bấm chỉ có ở ví dụ chạy tay.** Các hình nhiều số liệu (s03-01, 02, 03, 06, 07) và lời giải bài tập (s03-10) hiện cả một lần | nhiều trang | Trung bình |
| T3 | **Đánh giá thiếu tốt nhất và xấu nhất**, trong khi s02-09 có. Bất biến không có cách giữ (chấp nhận được với vòng rút gọn) | s03-09 | Nhẹ |
| T4 | **Thiếu giới hạn dẫn sang mạch sau** (so tập mã vẫn tới 10⁵ phép so mỗi cặp) | s03-09 | Trung bình |
| T5 | **Bài tập nhảy từ câu 1 sang câu 3**, lời giải hiện ngay | s03-10 | Nhẹ |
| T6 | **Tiêu đề ý tưởng sai với hình:** "trước khi cắt cửa sổ", nhưng hộp băm nằm sau hộp cửa sổ | s03-03 | Nhẹ |
| T7 | **Tên giới hạn không khớp giữa các trang:** "khoảng trắng" (s03-01), "ngắt dòng" (s03-03), "tài liệu lạ Jaccard cao" (s03-03), còn s03-02 không gọi tên | s03-01 → s03-03 | Nhẹ |
| T8 (mới) | **Kết luận của trang chọn k không khớp bài tập cuối mạch.** s03-02 chọn k = 9, s03-10 tính ra k = 8 theo đúng tiêu chí (2), và không trang nào nối hai con số | s03-02, s03-10 | Trung bình |

---

## Góp ý theo trang (giữ nguyên 11 trang)

**Ngân sách trang:** phần giảng là 11 + 11 + 11 + 14 + 16 + 9 = 72 trang, đúng bằng trần (mạch 7 là bài tập trên lớp, không tính). Mọi đề xuất dưới đây chỉ thêm lượt bấm hoặc thay chữ trên trang sẵn có; **không thêm trang**. Các trang s03-08, s03-09, s03-10 còn trống một phần ba, đủ chỗ cho phần thêm.

### lec05-s03-02: cần sửa trước hết

1. **Tiêu chí (1), thêm cơ chế trong nửa dòng:** "(1) Tài liệu lạ ít chung shingle: mỗi bài chỉ chiếm w/20^k số chuỗi có thể có; cần 20^k ≫ w."
2. **Tiêu chí (2), nói vì sao cần:** "(2) Cùng 4 byte mỗi phần tử: 4-shingle để nguyên chỉ có 1,6·10⁵ giá trị (dùng 3,7·10⁻⁵ số mã); băm k-shingle về 4 byte thì dùng hết mã khi 20^k > 2³², tức k ≥ 8."
3. **Dòng kết luận** (hiện ở lượt bấm cuối): "**k = 9:** gấp 10⁷ số shingle bài báo (1) và vượt 2³² (2); dư một so với k = 8 (Bài tập 05.2)."
4. **Hình:**
   - Thêm ngoặc ôm từ vạch k = 4 tới vạch 2³², ghi "chỉ dùng 3,7·10⁻⁵ số mã". Đây là hình ảnh của tiêu chí (2).
   - Thêm ngoặc ôm từ chấm bài báo tới vạch k = 9, ghi "gấp 10⁷", cùng kiểu với ngoặc "gấp 1 600".
   - Đổi nhãn vùng xám thành "20^k > 2³²: dùng hết mã; trùng hiếm (s03-08)". Dời nhãn sang phải để đường k = 9 không cắt chữ.
   - Thay "cơ số: 20 ký tự" bằng "cơ số 20: chữ thường và dấu cách chiếm phần lớn văn bản".
5. **Lượt bấm:**
   - (1) hai chấm thư, bài báo;
   - (2) k = 4 "quá sát";
   - (3) k = 5 cho thư, "gấp 1 600";
   - (4) vạch 2³² và dòng (2);
   - (5) k = 9 và dòng kết luận.

### lec05-s03-08: cần sửa trước hết

1. **Tách giả thiết khỏi mệnh đề, nối với s03-06:**
   - Dòng 1: "**Giả thiết:** g chọn ngẫu nhiên *một lần*, rồi cố định cho cả kho (s03-06); mỗi cặp shingle khác nhau trùng mã với xác suất ≤ 1/B, tính theo lần chọn đó. CRC32 không ngẫu nhiên, nhưng thường được dùng như thể thỏa giả thiết."
   - Dòng 2: "**Mệnh đề.** N = số cặp trùng mã trong S ∪ T. Khi đó E[N] ≤ (1)·(2)."

   Như vậy câu không còn bị cắt lửng ở chữ "thì".
2. **Một dòng chứng minh:** "N là tổng các chỉ báo 'cặp này trùng'. Kỳ vọng của tổng bằng tổng các kỳ vọng, mỗi kỳ vọng ≤ 1/B, có C(|S∪T|, 2) số hạng."
3. **Thay "Trực quan. Jaccard đổi cỡ 10⁻⁵"** bằng "**Hệ quả.** Mỗi cặp trùng gộp hai phần tử thành một: hợp mất 1 hoặc giao thêm 1 (s03-07), nên Jaccard đổi cỡ 1/|S∪T| ≈ 10⁻⁵."
4. **Hình nhỏ ở nửa dưới trang:**
   - Một dải dài ghi "B = 4,3·10⁹ ô", với khoảng 10⁵ chấm rải trên đó.
   - Một khung phóng to một đoạn: hầu hết ô trống, đúng một ô chứa hai chấm, khoanh đỏ, ghi "≈ 1 cặp".
   - Hiện ở lượt bấm sau công thức.

### lec05-s03-09

- Thêm dòng: "Xấu nhất (mọi mã rơi vào một thùng): O(ℓ + w*k + w*²). So hai mã chỉ tốn O(1), thay cho O(k) khi so hai chuỗi."
- Thêm dòng nối, có thể hiện ở lượt bấm: "**Còn lại:** so hai tập mã vẫn tới |S| + |T| ≈ 10⁵ phép so mỗi cặp; cả kho tới 579 ngày (s01-05). Mạch 4 thay tập bằng n số."
- Nếu còn chỗ thì viết bất biến kèm cách giữ: "trước lượt j, S = {g(D*[i:i+k]) : i < j}; giữ được vì chỉ chèn v khi v chưa có."

### lec05-s03-07

- Đổi tiêu đề thành "**Tính đúng:** g đơn ánh giữ Jaccard". Cặp s03-07, s03-08 khi đó thành mục đánh giá, cùng kiểu với s02-08 (sửa T1).
- Lượt bấm: cột phải (đơn ánh, giữ nguyên) → cột trái (trùng mã, hợp mất một, 1/3 thành 1/2) → mệnh đề và dòng chứng minh.

### lec05-s03-03

- Đổi tiêu đề thành "Ý tưởng: chuẩn hóa trước, băm sau khi cắt" (sửa T6).
- Gắn nhãn ①②③ trên ba quyết định, cùng nhãn với s03-01 (① khoảng trắng, ② bộ nhớ) và s03-02 (③ tài liệu lạ) (sửa T7).
- Chú thích nhỏ dưới hộp "băm": "an toàn khi g đơn ánh trên S ∪ T, xem trang tính đúng".
- Lượt bấm: hàng xám TẠO-TẬP-SHINGLE → hộp chuẩn hóa → k = 9 → hộp băm → "449 928 → ≤ 199 968".

### lec05-s03-01

- Nối ␣a (hàng trên) với ↵a (hàng dưới) bằng mũi tên đứt, ghi "cùng chỗ, khác ký tự trắng". Bỏ nhãn "bản kia: ↵a".
- Thêm một dòng ở quy mô thật, ví dụ "bài báo dàn dòng lại: mỗi chỗ xuống dòng khác chạm tới 9 cửa sổ (s02-02)". Tác giả cần tự tính và kiểm lại Jaccard ước lượng cho dòng này.
- Lượt bấm: hai chuỗi → giao 2 → ba ô "do ngắt dòng" và Jaccard 1/3 → hai thanh bộ nhớ.

### lec05-s03-04

Tô nền nhạt hai dòng `D* ← CHUẨN-HÓA-KHOẢNG-TRẮNG(D)` và `v ← g(q)`, cùng màu vàng với hai hộp "mới" ở s03-03.

### lec05-s03-05

- Thay nhãn lơ lửng "chưa chuẩn hóa" bằng chú giải có ô mẫu: "ô xám 10, 11, 12: chỉ có khi chưa chuẩn hóa".
- Đổi "16 mã khác nhau" thành "16 chuỗi, 16 mã: g đơn ánh". s03-07 khi đó nhắc lại được ví dụ này.

### lec05-s03-06

- Hàng "cắt rồi chuẩn hóa" hiện ở lượt bấm thứ hai.
- Thay dòng CRC32 bằng bảng nhỏ "Cần lưu ý", cùng kiểu với s02-07 và s04-08:

  | Bước | Cần lưu ý |
  |---|---|
  | thứ tự | chuẩn hóa trước khi cắt |
  | ký tự trắng | ↵, tab, dấu cách không ngắt; ␣ ở hai đầu tài liệu |
  | băm | một hàm cố định cho cả kho (CRC32); hash() của Python đổi mã giữa các tiến trình |
  | byte | 1 ký tự = 1 byte chỉ là mô hình; chữ tiếng Việt trong UTF-8 chiếm 2–3 byte |

### lec05-s03-10

- Đánh số lại thành câu 1 và câu 2. Có thể thêm hẳn câu 2 để khép T8: "Vì sao trang chọn k = 9 chứ không phải 8?" Đáp: dư một bậc so với cả hai tiêu chí, và trùng mã vẫn hiếm (E[N] ≤ 1,16).
- Viết đủ lời giải câu 3: "{0, 1} và {0, 2}: giao 1, hợp 3. ab và cd vốn ở hai tập rời nhau, trùng mã nên Jaccard tăng từ 0 lên 1/3."
- Lời giải hiện ở lượt bấm.

### lec05-s03-00

Thêm "TẠO-TẬP-MÃ" vào dòng từ khóa, như s02-00 có ghi TẠO-TẬP-SHINGLE.

---

## Thứ tự ưu tiên sửa

1. **s03-02:** thêm cơ chế cho (1), lý do cho (2), dòng kết luận "k = 9 thỏa cả hai, dư một so với 8"; đổi nhãn vùng xám (sửa T8).
2. **s03-08:** tách giả thiết "g chọn ngẫu nhiên một lần rồi cố định", nối với CRC32; thêm dòng chứng minh và lý do của "10⁻⁵".
3. **s03-09:** thêm trường hợp xấu nhất; thêm câu nối sang mạch 4.
4. **Tiêu đề:** s03-07 thành "Tính đúng"; s03-03 sửa cho khớp hình; nhãn ①②③ thống nhất.
5. **Hiện dần theo bấm** ở s03-01, 02, 03, 06, 07, 10.
6. **s03-10:** đánh số lại câu, viết đủ lời giải; **s03-06:** bảng "Cần lưu ý"; **s03-04, s03-05:** đánh dấu dòng mới, chú giải ô xám.

---

## Chấm điểm

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ chỉ từ mặt trang: còn hổng ở s03-01, s03-02, s03-08 và s03-09. Ý 3 cũng chưa đủ ở s03-02 và s03-08. Vì vậy cả ba tiêu chí có điều kiện đều dưới 9.

Việc tách (1) và (2) ở s03-02 và thêm "Nếu g ngẫu nhiên" ở s03-08 là tiến bộ thật, nhưng mỗi chỗ lại mở thêm một câu hỏi mới: "vì sao không phải 8?" và "ngẫu nhiên hay cố định?". Vì vậy điểm gần như giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
