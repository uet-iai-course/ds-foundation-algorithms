# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 14 trang (lec12-s03-00, lec12-s03-00b, lec12-s03-01, lec12-s03-02, lec12-s03-02b, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Băm tĩnh và băm mở rộng" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 14 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-00b, lec12-s03-01, lec12-s03-02, lec12-s03-02b, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-01). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc xong 14 ảnh trang, `mach.md`, nhận xét lần trước và các mạch khác. Dưới đây là báo cáo.

# Nhận xét bản sửa: Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

## Tóm tắt

Vòng này sửa nhiều hơn vòng trước, chủ yếu ở bố cục:

- **Trang Bài toán và trang Tính chất đã tách riêng.** lec12-s03-00b chỉ còn bài toán, có "Đầu ra … ≤ 10 ms", hình hai làn và một dòng ứng dụng. Bảng tính chất chuyển sang trang mới lec12-s03-02b, đặt sau định nghĩa h và ví dụ mod 8. Tiêu đề cột đổi thành "Ví dụ".
- **lec12-s03-09** có thêm "(I3): v chỉ ở thùng TRA-BẢNG(v)" và "β ≤ g: nhân đôi trước".
- **lec12-s03-10** có thêm bộ nhớ xấu nhất ("f_r + 1 khóa chung k bit: ≥ 2^{k+1}"). Kết luận ghi điều kiện "bảng địa chỉ trong bộ nhớ".
- **lec12-s03-03** giờ hiện dần theo lớp.
- **lec12-s03-08** bỏ hẳn mã, chỉ còn bảng "Hàm | Điểm cần lưu ý", giống kiểu trang cài đặt của mạch 2.

Ba việc quan trọng nhất của lần trước **vẫn chưa làm**:

1. Cột chữ lec12-s03-07 vẫn dừng ở "Chèn Brandt.". Kim không có câu hỏi hay lời giải.
2. Chưa có ca tách hai lần, nên vòng "lặp" chưa bao giờ được thấy chạy quá một lần thử lại.
3. Chưa có hình hay lập luận "nửa sau các mục ⇔ bản ghi có bit β = 1".

Ngoài ra, lec12-s03-02 không đổi gì: vẫn tra 22222, chuỗi 9 khối chưa chú thích, nhãn "băm lại" vẫn treo cạnh mod 8.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 14 trang, cộng những gì đã học ở mạch 1–2: t_S = 4 ms, t_T = 0,1 ms; takes 10 000 bản ghi, f_r = 25, 400 khối; B+-Tree đệm rỗng 5 khối, 20,5 ms; đệm ba mức 2 khối, 8,2 ms, ≤ 111 nút trong; bảng giảng viên 12 mã.)*

### 1. Ý đồ của phần này

Bài toán là tra một khóa A = v trên takes (400 khối) trong ≤ 10 ms. Hình ở lec12-s03-00b cho thấy B+-Tree đệm rỗng đọc 5 khối, mất 20,5 ms, vượt vạch. Băm tính thẳng ra thùng 0 nên chỉ đọc 1 khối, mất 4,1 ms. Phần này đi qua ba bước:

1. Băm tĩnh: số thùng cố định, thùng đầy thì nối chuỗi tràn.
2. Băm mở rộng: khi tệp lớn lên, chuỗi tràn dài ra và đổi số thùng phải băm lại cả tệp. Băm mở rộng giữ nguyên h và chỉ thêm một bit để chia riêng thùng bị đầy.
3. Kiểm bất biến, tính chi phí, rồi kết luận: tra điểm dùng băm, tra khoảng dùng B+-Tree.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00b:** hình bài toán bỏ làn "B+-Tree đệm 3 mức, 8,2 ms". Nhưng sinh viên vừa học ở lec12-s02-17b rằng B+-Tree có đệm *đã* dưới 10 ms. Vậy băm giải thêm vấn đề gì? Tới lec12-s03-01 ("2 (đệm ba mức)") và lec12-s03-02b (ba làn) câu hỏi càng rõ, mà không trang nào trả lời. Lợi thế thật của băm là cần ít bộ nhớ hơn (bảng địa chỉ vài trăm con trỏ so với 111 nút trong) và nhanh gấp đôi. Trang không nói điều này.
- **lec12-s03-00b:** đầu vào không ghi "nhận thêm bản ghi", trong khi lec12-s01-06 có ghi. Thiếu ý này, động cơ của băm mở rộng (tệp lớn lên) không xuất phát từ bài toán mà tới lec12-s03-02 mới xuất hiện.
- **lec12-s03-00b:** "Băm dùng cho chỉ mục tạm trong bộ nhớ của phép nối băm". Phép nối chưa học. "Trong bộ nhớ" lại trái với hình ngay trên, nơi băm tốn 4,1 ms vì đọc đĩa. Sinh viên không biết dòng này nói băm *trên đĩa* (chủ đề của mạch) dùng ở đâu.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02, lec12-s03-02b)**
- *Ý tưởng:* hàm băm tính thẳng ra số thùng, nên chỉ đọc một khối thay vì đi qua các mức của cây.
- *Từng bước:*
  - Tra: tính h(v), đọc thùng đó, rồi đọc lần lượt các thùng tràn nối sau, lấy mọi bản ghi đúng khóa.
  - Chèn: tính h(v), đi tới khối cuối của chuỗi. Còn chỗ thì đặt bản ghi vào; hết chỗ thì nối thêm một thùng tràn.
- *Ví dụ (lec12-s03-02):* h là tổng chữ số rồi lấy mod 8, mỗi thùng 2 bản ghi. Tìm 22222 đọc 1 khối. Tìm 98345 đọc 2 khối, vì thùng 5 bị lệch (4 bản ghi) trong khi thùng 4 rỗng.
- *Tính chất (lec12-s03-02b):*
  - cùng khóa thì cùng thùng;
  - nếu băm đều thì mỗi thùng trung bình chưa đầy;
  - mã liền nhau rơi vào thùng xa nhau, nên mất thứ tự;
  - số thùng cố định: đổi sang mod 16 thì 7/12 bản ghi phải dời.
- *Khác B+-Tree:* không có nút trong. Đổi lại mất thứ tự, và số thùng không theo kịp tệp.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-02b, "mod 16: 7/12 dời":** không có hình hay bảng nào chỉ ra mã nào dời. Sinh viên phải tự tính 12 tổng chữ số mod 16 mới kiểm được.
  - **lec12-s03-02b:** bảng chỉ có "ví dụ", không có "vì sao" hay "dẫn tới đâu". Ví dụ: tính chất "mất thứ tự" dẫn tới 52 ms ở lec12-s03-10; "thùng cố định" dẫn tới lec12-s03-03. Trang không nối các tính chất này với các trang sau.
  - **lec12-s03-02:** nhãn "băm lại: đọc, ghi tệp" treo cạnh "mod 8", không có chữ "nếu đổi số thùng".
  - **lec12-s03-02:** chuỗi "100 000 bản ghi / 9 khối" nằm dưới hình 8 thùng. Trang không ghi rằng đây là một trong 480 thùng của takes sau khi tệp lớn gấp 10, cũng không ghi 208,3 = 100 000/480.
  - **lec12-s03-02:** "xấu nhất một chuỗi" chưa quy ra số. Nếu mọi bản ghi rơi vào một thùng thì chuỗi dài 400 khối rời, khoảng 1 640 ms.
  - **lec12-s03-01:** CHÈN-BĂM-TĨNH không có bước ghi khối.

**Băm mở rộng: ý tưởng (lec12-s03-03)**
- *Ý tưởng:* giữ nguyên h, chỉ tăng số bit đầu được dùng. Thùng nào đầy thì xét thêm một bit để chia riêng thùng đó.
- *Hình (hiện dần):* lúc g = 0 chỉ có một thùng chứa [Srinivasan, Wu]. Mozart tới thì thùng đầy. Lên g = 1: khoa có bit đầu 0 sang một thùng, bit đầu 1 sang thùng kia.
- *Khác băm tĩnh:* chỉ dời bản ghi của một thùng (1 đọc, 2 ghi), thay vì đọc và ghi cả tệp (800 lần).
- **Không rút ra được từ trang chiếu:**
  - Số 400 là của takes, còn hình đang vẽ bảng giảng viên.
  - Bảng băm tĩnh của takes có 480 thùng (lec12-s03-02), nên băm lại phải đọc ≥ 480 thùng chứ không phải 400.
  - Trang không nói vì sao lấy bit *đầu*.

**TRA-BẢNG, TRA-MỞ-RỘNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của h(v) làm số mục, theo con trỏ của mục tới thùng. Đọc thùng đó và chuỗi tràn, xuất các bản ghi có khóa v.
- *Ví dụ:* Finance bắt đầu bằng "10", nên tra Wu vào mục 10 rồi tới thùng [Wu, Einstein]. Phần này kể lại được trọn vẹn. Nhờ nhãn "tiền tố 0 / 10 / 11" và "2 = 2^{2−1}", sinh viên đoán được (I2) và (I3).
- **Không rút ra được từ trang chiếu:**
  - (I3) chỉ ghi "đúng tiền tố", chưa thành câu định nghĩa: "mọi bản ghi của thùng j có g_j bit đầu bằng tiền tố của j".
  - Trạng thái mẫu ghi "sau khi chèn Einstein", nhưng thao tác chèn phải hai trang sau mới dạy.

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Nếu mọi bản ghi trùng cả 32 bit giá trị băm với khóa mới, thì nối thùng tràn rồi dừng.
  4. Nếu chỉ một mục trỏ tới thùng, nhân đôi bảng trước.
  5. Tách thùng, rồi quay lại bước 1.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục cùng trỏ thùng cũ; g tăng 1.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục đang trỏ thùng cũ chuyển sang trỏ thùng mới. Bản ghi có bit β = 1 sang thùng mới.
- *Ví dụ:*
  - Einstein: nhân đôi, tách theo bit 2.
  - El Said: thùng còn chỗ, chèn thẳng.
  - Gold: thùng đầy, Wu khác khoa nên luật dừng không chạy; nhân đôi, tách theo bit 3.
  - Katz: chỉ tách, vì 2 < 3.
  - Brandt: nối tràn, vì cùng giá trị băm.
  - Kim: tách theo bit 2. Mozart và Crick ở lại, thùng mới rỗng; thử lại thì Kim vào thùng mới.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-07:** cột chữ dừng ở "Chèn Brandt.". Brandt và Kim chỉ kể được nhờ nhãn trong hình. Ảnh cuối xếp thẻ theo vị trí mục (Kim trên cùng, Katz dưới cùng), ngược thứ tự chèn, và không có số thứ tự lượt.
  - **lec12-s03-07:** "Chèn Katz, mã 1111" dùng chữ "mã", dễ lẫn với mã giảng viên. Thực ra đây là 4 bit đầu của h(Comp. Sci.).
  - **lec12-s03-06, lec12-s03-07:** ở ảnh cuối, khung đậm trên dải bit trộn nhiều nghĩa: tiền tố dùng để tra (History "11", Physics "10") lẫn bit đem ra tách (bit 2, bit 3). Có khung còn lệch, cắt ngang chữ số (Physics, History ở lec12-s03-06; Finance ở lec12-s03-04).
  - **lec12-s03-05, lec12-s03-09:** vì sao vòng "lặp" có thể chạy nhiều lần. Mọi ví dụ chỉ cần một lần thử lại.
  - **lec12-s03-05, lec12-s03-09:** vì sao "nửa sau các mục" khớp đúng với "bản ghi có bit β = 1". Ô "bit β = 1 sang z, đúng nửa sau" ở lec12-s03-09 chỉ khẳng định, không giải thích.

**Truy vấn khoảng (lec12-s03-10)**
- Đọc liền 480 thùng mất 52 ms, chậm hơn quét (44 ms), nên tra khoảng dùng B+-Tree.
- **Không rút ra được từ trang chiếu:** "480 thùng liền" chỉ đúng với băm *tĩnh*. Ở băm mở rộng, thùng được cấp dần nên không nằm liền nhau. Tiêu đề trang lại là "Chi phí: băm mở rộng và truy vấn khoảng".

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-00b | hai làn 20,5 / 4,1 ms, vạch 10 ms | mỗi ô là một lần đọc rời 4,1 ms | vì sao bỏ làn 8,2 ms; điều kiện để băm đạt 4,1 ms |
| lec12-s03-02 | (1+c)(t_S+t_T) | 1 thùng chính và c thùng tràn, mỗi thùng một lần đọc rời | chưa quy ra ms (22222: 4,1; 98345: 8,2) |
| lec12-s03-02 | n_B = (n_r/f_r)(1+d) = 400 · 1,2 = 480 | số khối khi xếp đầy, cộng 20% dự phòng | d = 0,2 chỉ suy ra từ 1,2; chưa áp vào hình 8 thùng |
| lec12-s03-02 | f_r/(1+d); 10 000/480 ≈ 20,8 < 25 | số bản ghi kỳ vọng một thùng, nếu băm đều, còn dưới sức chứa | — |
| lec12-s03-02 | ⌈208,3/25⌉ = 9 > 6 (h_i ≤ 5) | tệp lớn gấp 10 thì chuỗi tràn 9 khối, thua B+-Tree | 208,3 = 100 000/480; 6 = h_i + 1; h_i ≤ 5 lấy từ đâu |
| lec12-s03-02b | mod 16: 7/12 dời | đổi số thùng thì phần lớn bản ghi phải dời | mã nào dời |
| lec12-s03-03 | 2 · 400 = 800 ≫ 1 + 2 = 3 | băm lại đọc và ghi mọi khối; tách thì 1 đọc, 2 ghi | 400 là của takes; vì sao không phải 480 |
| lec12-s03-04 | 2^g mục; 2 = 2^{2−1} | bảng 4 mục; thùng Mozart chiếm 2 mục | — |
| lec12-s03-05 | 2^{g−g_j} = 1 hay > 1 | số mục trỏ tới thùng quyết định có phải nhân đôi hay không | — |
| lec12-s03-09 | 2^{1−1}, 2^{2−1}, 2^{3−1} | mỗi lần nhân đôi, số mục trỏ thùng Mozart gấp đôi | trang không nói đây là lập luận giữ (I2) |
| lec12-s03-10 | ≤ 32 − g_j lần × (1 đọc, 2 ghi) | chi phí mỗi lần thử lại | chưa có tổng chèn xấu nhất |
| lec12-s03-10 | f_r + 1 khóa chung k bit ⇒ ≥ 2^{k+1} mục | f_r + 1 bản ghi không vừa một thùng, phải tách tới bit k + 1 | "khóa" hay "giá trị băm"; chưa có số cho takes (480 thùng: g ≥ 9, ≥ 512 mục) |
| lec12-s03-10 | 4 + 480 · 0,1 = 52 > 44 | đọc liền mọi thùng còn chậm hơn quét | số liệu băm tĩnh dưới tiêu đề băm mở rộng |

Ý 3 làm được phần lớn. Còn hở ở 208,3, 7/12, 2 · 400 và "480 thùng liền".

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (1) lec12-s03-00b: tách trang Bài toán và trang Tính chất | **Làm phần lớn** | Đã tách, có "Đầu ra", trang tính chất đặt sau ví dụ, tiêu đề cột "Ví dụ". Còn thiếu: dòng "vì sao cần băm khi B+-Tree có đệm đạt 8,2 ms"; cột "vì sao"; hàng mod 16 có tô màu mã dời. Hình bài toán lại bỏ làn 8,2 ms, làm câu hỏi "vì sao cần băm" bị che đi chứ không được trả lời. |
| (2) lec12-s03-07: viết cột chữ cho Brandt, Kim; sửa lời giải Katz; đổi "mã 1111" | **Chưa làm** | Cột chữ giống hệt bản trước. |
| (3) Ca tách hai lần | **Chưa làm** | |
| (4) lec12-s03-04: viết (I3) thành câu | **Làm một phần** | lec12-s03-09 có "(I3): v chỉ ở thùng TRA-BẢNG(v)". Đây là *hệ quả* của (I3), không phải định nghĩa. lec12-s03-04 vẫn ghi "đúng tiền tố". |
| (5) Hình "nửa sau ⇔ bit β = 1" | **Chưa làm** | |
| (6) Ứng dụng thực tế | **Làm một phần nhỏ** | Một dòng về phép nối băm (chưa học, lại "trong bộ nhớ"). Chưa có vai trò của chỉ mục băm trên đĩa trong hệ CSDL. |
| (7) lec12-s03-09: mỗi ô thành một câu lập luận | **Làm một phần** | Có "β ≤ g: nhân đôi trước" (đóng "Mới 5") và dòng (I3). Các ô còn lại vẫn là từ khóa: "không dời", "chia hai nửa liền". |
| (8) lec12-s03-10: sắp lại bảng chi phí | **Làm một phần** | Có bộ nhớ xấu nhất và điều kiện "bảng địa chỉ trong bộ nhớ". Chưa tách tốt nhất/xấu nhất; chưa có kích thước bảng cho takes; "480 thùng liền" vẫn dưới tiêu đề băm mở rộng. |
| (9) Ghi khối trong CHÈN-BĂM-TĨNH; lec12-s03-08 | **Làm một phần** | lec12-s03-01 vẫn thiếu bước ghi. lec12-s03-08 bỏ mã nên hết lỗi `T.so_bit` và "…". Nhưng `dau`, `so_muc` chưa định nghĩa, và điểm dễ sai nhất (chia chuỗi tràn theo bit β; bit đếm từ 1) không có trong bảng. |
| (10) lec12-s03-02: tra 76766, ms, 7,2 → 8, chú thích chuỗi 9 khối | **Chưa làm** | Trang không đổi. |
| (11) lec12-s03-03: hiện dần, chú thích 400, nói về bit đầu | **Làm một phần** | Đã hiện dần. Chưa chú thích 400, chưa nói về bit đầu. |
| (12) Sơ đồ quyết định bốn nhánh | **Chưa làm** | |
| Mới 1: tính chất đứng trước định nghĩa | **Đã làm** | lec12-s03-02b đứng sau lec12-s03-02. |
| Mới 2: lẫn bảng takes và giảng viên | **Đã làm phần lớn** | Cột "Ví dụ", ô ghi "takes:". Các ô còn lại chưa ghi "giảng viên:". |
| Mới 3: lec12-s03-01, ghi 2 khối khi có đệm | **Đã làm** (từ vòng trước) | |
| Mới 4: lời giải Katz bỏ bước luật dừng | **Chưa làm** ở cột chữ | Hình có "luật dừng: không". |
| Mới 5: "β ≤ g" là nhờ nhân đôi trước | **Đã làm** | |
| Vấn đề mới 2 (vòng trước): khung bit dồn lại trên dải | **Chưa làm** | lec12-s03-06 vẫn dồn khung của mọi lượt, có khung lệch. lec12-s03-07 chỉ xóa khung ở lượt Kim. |
| Vấn đề mới 3: nhãn "băm lại" cạnh mod 8 | **Chưa làm** | |
| Vấn đề mới 5: bộ nhớ xấu nhất | **Đã làm** | Viết gọn, cần một ví dụ số (xem đề xuất 8). |

**Tổng:** 4 đã làm, 2 làm phần lớn, 7 làm một phần, 7 chưa làm. Vòng này đóng được các lỗi về *vị trí*. Các lỗi về *nội dung giải thích* (lec12-s03-07, ca tách nhiều lần, lập luận (I3)) vẫn còn nguyên.

---

## Vấn đề mới phát hiện ở vòng này

1. **lec12-s03-00b bỏ làn 8,2 ms.** Bài toán trông như "B+-Tree trượt, băm đạt", trong khi mạch 2 vừa kết luận "2 khối thay 5, dưới 10 ms" (lec12-s02-17b). Sinh viên sẽ thấy mâu thuẫn, rồi lại gặp làn 8,2 ms ở lec12-s03-02b mà không có lời bàn. Nên giữ làn 8,2 ms ngay trên trang bài toán và nói thẳng lợi thế của băm: số lần đọc ít hơn, bộ nhớ ít hơn.
2. **lec12-s03-00b, dòng phép nối băm.** Dòng này đứng trên trang bài toán đĩa nhưng nói về bảng băm "trong bộ nhớ" cho một phép toán chưa học. Hoặc chuyển sang một khung ứng dụng riêng có giải thích, hoặc thay bằng vai trò chỉ mục băm trên đĩa (lec12-s01-10 đã có "hệ CSDL · băm · tìm ID = 76766").
3. **lec12-s03-02b lặp hình.** Hình ba làn gần trùng hình lec12-s03-00b. Chỗ đó nên dành cho hình mod 16, minh họa tính chất duy nhất chưa có hình ("7/12 dời"). Tính chất này cũng là cầu nối sang lec12-s03-03.
4. **lec12-s03-03, "2 · 400".** Bảng băm tĩnh của takes có 480 thùng (lec12-s03-02), nên băm lại đọc ≥ 480 thùng và ghi bảng mới. Nên ghi "≥ 2 · 400" hoặc dùng 480 cho khớp.
5. **lec12-s03-08 mất mã.** Cách làm này nhất quán với lec12-s02-13, nên chấp nhận được. Nhưng "dau + so_muc // 2" dùng hai biến chưa từng xuất hiện. Hàng "chen_mo_rong" chỉ ghi luật dừng, bỏ qua hai điểm dễ sai: vòng thử lại phải tra lại bảng sau khi tách, và chuỗi tràn cũng phải chia.
6. **lec12-s03-10, cột "Bộ nhớ".** Ô "băm lại ≤ f_r bản ghi" là việc tính trong bộ nhớ, không phải dung lượng bộ nhớ. Nên đổi tiêu đề cột thành "Trong bộ nhớ" hoặc tách thành hai cột "Việc tính" và "Dung lượng".

---

## Đối chiếu trình tự NT-DSFA-14

Trong bản này, băm tĩnh đóng vai thuật toán phụ (lec12-s03-01, lec12-s03-02). Trang tính chất lec12-s03-02b làm cầu nối sang thuật toán chính là băm mở rộng (lec12-s03-03 → lec12-s03-10). Cách sắp này hợp lý hơn bản trước.

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00b | Đủ đầu vào, đầu ra. **Thiếu** "nhận thêm bản ghi", là động cơ của băm mở rộng. Bỏ làn 8,2 ms nên không nêu vì sao cần băm. |
| Ví dụ bài toán | lec12-s03-00b: h(76766) = 0 | Mỏng. lec12-s03-02 không tra lại 76766 mà tra 22222. |
| Ứng dụng thực tế | lec12-s03-00b, một dòng | **Mỏng, lệch chủ đề:** phép nối băm trong bộ nhớ, chưa học. Không nói vai trò của chỉ mục băm trên đĩa. |
| Thuật toán phụ (băm tĩnh): ý tưởng, mã giả, độ phức tạp | lec12-s03-01, lec12-s03-02 | Đủ, có cả ví dụ. CHÈN-BĂM-TĨNH thiếu bước ghi; "xấu nhất một chuỗi" chưa có số. |
| Tính chất (có chứng minh) | lec12-s03-02b | **Đúng chỗ** so với thuật toán chính (trước ý tưởng lec12-s03-03). **Lệch:** không có lập luận nào, chỉ có cặp "tính chất – ví dụ". "7/12 dời" không có hình. |
| Ý tưởng | lec12-s03-03 | Tốt, đã hiện dần. Thiếu lý do chọn bit đầu. |
| Mã giả, hàm con có tên, gọi lại | lec12-s03-04, lec12-s03-05 | Tốt. TRA-MỞ-RỘNG gọi TRA-BẢNG; CHÈN-MỞ-RỘNG gọi NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG. **Lệch nhỏ:** lec12-s03-04 dùng trạng thái "sau khi chèn Einstein" trước khi dạy chèn. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-06, lec12-s03-07 | Đúng vị trí, hình hiện dần. **Lệch:** cột chữ lec12-s03-07 không theo kịp hình (Brandt, Kim). Chưa có ca thử lại nhiều lần. Dải bit dồn khung của nhiều lượt. lec12-s03-02b không hiện dần. |
| Cài đặt | lec12-s03-08 | Có bảng "điểm cần lưu ý". Biến chưa định nghĩa; thiếu điểm chia chuỗi tràn và thử lại. |
| Bất biến và cách giữ | lec12-s03-09 | Có thêm hai câu. Phần giữ (I2), (I3) khi tách vẫn chỉ là từ khóa. Lời hứa "chứng minh bất biến bảng địa chỉ thùng" ở lec12-s01-03 mới thực hiện được một nửa. |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec12-s03-10 | Có bộ nhớ xấu nhất. **Thiếu:** chèn xấu nhất (tổng), tra trung bình (cần giả thiết băm đều, không tràn), bộ nhớ cho takes. Phép tính khoảng là của băm tĩnh. |
| Cải tiến (lặp lại từ ý tưởng) | — | **Thiếu.** Sau đánh giá không có bước cải tiến nào. Có thể là một trang rút gọn: khóa lệch làm bảng phình (vừa tính ở lec12-s03-10), cách khắc phục là gì. Tác giả tự chọn phương án và kiểm lại nguồn. |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. Câu "bỏ NHÂN-ĐÔI-BẢNG" kiểm đúng bất biến. |

---

## Đề xuất theo trang

### Ưu tiên 1: những chỗ sinh viên chưa kể lại được

**(1) lec12-s03-00b: trả lời "vì sao cần băm".**
- Giữ ba làn như lec12-s02-17b: đệm rỗng 20,5; đệm 3 mức 8,2; băm 4,1.
- Ở lượt bấm cuối, thêm hai dòng:
  - "B+-Tree 8,2 ms: giữ ≤ 111 nút trong ở bộ đệm. Băm 4,1 ms: giữ bảng địa chỉ vài trăm con trỏ (takes: 480 thùng ⇒ g ≥ 9, ≥ 512 mục)."
  - "Giá phải trả: mất thứ tự khóa."
- Đầu vào thêm "nhận thêm bản ghi", giống lec12-s01-06.
- Dưới làn băm ghi "nếu bảng địa chỉ trong bộ nhớ, không tràn".

**(2) lec12-s03-07: viết cột chữ theo lượt bấm.**
- Lời giải Katz: "thùng 111 đầy; El Said khác khoa nên luật dừng không chạy; g_j = 2 < 3 nên chỉ tách."
- "⟨bấm 4⟩ Brandt (Comp. Sci.): thùng [Srinivasan, Katz] đầy; ba người cùng khoa, trùng cả 32 bit; luật dừng chạy, nối tràn."
- "⟨bấm 5⟩ Câu hỏi: Kim (Elec. Eng., 0**1**00) vào thùng [Mozart, Crick] đã đầy, g_j = 1. Tách theo bit 2 thì ai đi đâu?"
- "⟨bấm 6⟩ Lời giải: Mozart 0**0**11 và Crick 0**0**10 ở lại; thùng mới rỗng; thử lại, Kim vào thùng của mục 010."
- Đổi "mã 1111" thành "h(Comp. Sci.) = 1111…".
- Gắn số ①②③ lên các thẻ "chỉ tách / nối tràn / chỉ tách", theo thứ tự Katz, Brandt, Kim.

**(3) Ca tách hai lần** (một lớp cuối của lec12-s03-07, hoặc một trang riêng). Từ trạng thái cuối, chèn một giảng viên mới khoa Biology (0010):
- *Vòng 1:* mục 001 dẫn tới [Mozart, Crick], g_j = 2 < 3, nên chỉ tách theo bit 3. Mozart 00**1**1 và Crick 00**1**0 đều có bit 3 = 1, nên cả hai sang thùng mới. Thùng của mục 000 rỗng.
- *Vòng 2:* thử lại, mục 001 lại dẫn tới thùng đầy. Lần này g_j = 3 = g, nên nhân đôi lên g = 4, rồi tách theo bit 4: Crick ở lại mục 0010, Mozart sang mục 0011.
- *Vòng 3:* bản ghi mới vào [Crick].

Vẽ ô "g_j: 2 → 3 → 4" cạnh thùng và mũi tên "thử lại" đếm 1, 2. Đây là chỗ để câu "Dừng: mỗi lần thử lại tăng g_j" ở lec12-s03-09 có ví dụ đối chiếu.

**(4) Hình "nửa sau ⇔ bit β = 1"** (lec12-s03-09 hoặc cạnh TÁCH-THÙNG ở lec12-s03-05), dùng lại lượt Kim:
- Cột bốn mục 0**0**0, 0**0**1, 0**1**0, 0**1**1, tô riêng chữ số thứ hai: 0 ở hai mục trên, 1 ở hai mục dưới. Ngoặc "nửa đầu", "nửa sau".
- Bên phải: Mozart 0**0**11, Crick 0**0**10 nối vào nửa đầu; Kim 0**1**00 nối vào nửa sau.
- Chú thích ba dòng:
  - "Các mục trỏ tới j có chung g_j bit đầu, nên nằm liền nhau (I2)."
  - "Trong khối liền đó, nửa đầu có bit g_j + 1 = 0, nửa sau có bit = 1."
  - "Bản ghi có bit β = 1 sang z, mà z nhận đúng nửa sau, nên (I3) giữ."
- Thay ô "bit β = 1 sang z, đúng nửa sau" bằng "xem hình".

**(5) lec12-s03-04: viết (I3) thành câu.** "(I3): mọi bản ghi của thùng j có g_j bit đầu của h bằng tiền tố của j." Ví dụ: Wu (Finance **10**10), Einstein (Physics **10**01). Đổi nhãn "sau khi chèn Einstein" thành "trạng thái mẫu (cách đạt được: lec12-s03-06)".

### Ưu tiên 2: bù các bước còn thiếu trong trình tự

**(6) lec12-s03-02b: biến bảng tính chất thành "tính chất → vì sao → dẫn tới".** Mỗi dòng hiện một lượt bấm:
- (T1) cùng khóa, cùng thùng. *Vì sao:* h là hàm, cùng đầu vào cho cùng kết quả. *Dẫn tới:* tra chỉ đọc 1 thùng, 4,1 ms.
- (T2) băm đều. *Ví dụ:* takes 20,8 < 25; giảng viên: thùng 5 có 4 bản ghi, thùng 4 rỗng, nên lệch. *Dẫn tới:* (1 + c) khối.
- (T3) mất thứ tự. *Ví dụ:* 10101, 12121, 15151 cùng khối 1 ở mạch 1, nhưng vào thùng 3, 7, 5. *Dẫn tới:* tra khoảng đọc mọi thùng (lec12-s03-10).
- (T4) thùng cố định. Thay hình ba làn bằng hình mod 16: dưới tám thùng thêm một hàng ghi thùng mới. Năm mã đứng yên tô xanh: 76766, 10101, 33456, 83821, 12121. Bảy mã phải dời tô cam: 45565, 76543, 22222, 15151, 32343, 58583, 98345. Nhãn: "7/12 dời, đọc và ghi lại gần cả tệp, nên cần lec12-s03-03".

**(7) Ứng dụng thực tế (lec12-s03-00b hoặc một khung riêng).** Mỗi dòng ghi một ứng dụng và lý do nó chỉ cần tra điểm:
- chỉ mục băm cho điều kiện "ID = v" trong hệ CSDL (nối với lec12-s01-10);
- bảng băm tạm của phép nối băm (ghi rõ "trong bộ nhớ; sẽ học ở bài xử lý truy vấn");
- kho khóa–giá trị.

Tác giả tự chọn hệ cụ thể và kiểm lại nguồn.

**(8) lec12-s03-10: sắp lại bảng chi phí.**
- Các cột: Bước | Tốt nhất | Xấu nhất | Dung lượng trong bộ nhớ.
- TRA: tốt nhất 1 khối (4,1 ms); xấu nhất 1 + c.
- Chèn: tốt nhất 1 đọc + 1 ghi; xấu nhất (32 − g_j) × (1 đọc + 2 ghi) + 1 ghi.
- Bộ nhớ: takes 480 thùng ⇒ g ≥ 9, ≥ 512 mục. Xấu nhất: f_r + 1 = 26 bản ghi có *giá trị băm* chung 20 bit đầu ⇒ ≥ 2²¹ ≈ 2 triệu mục, dù tệp chỉ vài trăm thùng.
- Truy vấn khoảng tách hai dòng: băm tĩnh đọc 480 thùng liền, 52 ms; băm mở rộng có thùng rời nhau, khoảng 480 × 4,1 ≈ 2 s. Nếu sửa trang này thì cột băm ở lec12-s06-01 phải sửa theo.

**(9) Bước cải tiến (một trang rút gọn trước lec12-s03-11).** Xuất phát từ dòng bộ nhớ xấu nhất vừa tính: "khóa lệch làm bảng địa chỉ phình". Trang gồm ý tưởng khắc phục, mã giả ngắn và chi phí. Nếu không muốn thêm trang, ít nhất ghi một dòng "giới hạn" ở cuối lec12-s03-10 và dẫn sang bài tập.

**(10) Sửa nhỏ.**
- lec12-s03-01: thêm bước "ghi khối" vào CHÈN-BĂM-TĨNH.
- lec12-s03-08: thêm hàng "biến: `dau` = mục đầu của khối mục trỏ tới j; `so_muc` = 2^(g − g_j)". Thêm hàng "chia chuỗi tràn cùng bit β". Thêm hàng "sau khi tách phải gọi lại tra_bang, không chèn thẳng vào j".
- lec12-s03-03: chú thích "400 = khối của takes" (hoặc dùng 480); thêm một dòng "dùng bit đầu: các mục của một thùng nằm liền nhau trong bảng".

### Ưu tiên 3: tăng tính trực quan

**(11) lec12-s03-02.**
- Tra 76766 thay cho 22222, ghi "= 4,1 ms". Tìm 98345 ghi thêm "= 8,2 ms".
- Cạnh n_B ghi "hình: 12/2 · 1,2 = 7,2 → 8 thùng".
- Tách chuỗi 9 khối ra một khung riêng, ghi "takes × 10: một trong 480 thùng; 100 000/480 ≈ 208,3". Cạnh số 6 ghi "B+-Tree: h_i + 1".
- Chuyển nhãn "băm lại: đọc, ghi tệp" xuống cạnh chuỗi 9 khối, viết thành "đổi số thùng ⇒ băm lại: đọc, ghi cả tệp".

**(12) Dải bit ở lec12-s03-04, lec12-s03-06, lec12-s03-07.**
- Dùng hai kiểu đánh dấu: gạch chân cho *tiền tố dùng để tra*, nền tô màu cho *bit đem ra tách*.
- Xóa đánh dấu của lượt trước khi sang lượt mới.
- Canh khung đúng một chữ số: hiện có khung cắt ngang chữ số ở Finance (lec12-s03-04), Physics và History (lec12-s03-06).

**(13) lec12-s03-05: sơ đồ quyết định bốn nhánh.** Chèn thẳng / nối tràn / nhân đôi rồi tách / chỉ tách, với mũi tên "thử lại" quay về đầu sơ đồ. Dùng đúng màu và chữ của các thẻ ở lec12-s03-07, và gắn cùng loại thẻ cho Einstein, El Said, Gold ở lec12-s03-06.

---

## Điểm mạnh nên giữ

- Bố cục mới hợp lý: Bài toán → băm tĩnh (thuật toán phụ) → Tính chất → ý tưởng băm mở rộng. Trang tính chất giờ dùng được h và mod 8 đã định nghĩa.
- lec12-s03-03 hiện dần đúng ba trạng thái g = 0, thùng đầy, g = 1. Công thức 800 ≫ 3 có chú thích từng hạng.
- lec12-s03-06 và lec12-s03-07 vẫn là phần mạnh nhất: dải giá trị băm dùng xuyên suốt; mỗi thùng ghi g_j và số mục; có câu hỏi dự đoán, thẻ "chỉ tách / nối tràn", nhãn "tách lệch: thùng rỗng, thử lại".
- lec12-s03-09 giờ có câu (I3) ở dạng dùng được ("v chỉ ở thùng TRA-BẢNG(v)") và lý do β ≤ g.
- lec12-s03-10 có bộ nhớ xấu nhất; kết luận nêu rõ điều kiện "bảng địa chỉ trong bộ nhớ".
- Số liệu đều đúng. Tôi kiểm lại:
  - đúng 7/12 mã đổi thùng khi chuyển sang mod 16;
  - Katz tách theo bit 3 đưa El Said (1100) về 110 và Srinivasan (1111) về 111;
  - Kim cho ra "8 mục, 6 thùng";
  - 25/1,2 ≈ 20,8; 4 + 48 = 52.

## Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** chưa lên 9 được. Mục Kể lại còn ba chỗ "không rút ra được": vì sao cần băm khi B+-Tree có đệm đã đạt 8,2 ms (lec12-s03-00b); vòng thử lại chạy nhiều lần; vì sao nửa sau các mục khớp với bit β = 1. Cột chữ lec12-s03-07 cũng chưa kể Brandt và Kim.
- **Liên kết ví dụ–toán** chưa lên 9 được. Còn hở ở 208,3, 7/12, 2 · 400, và "480 thùng liền" đứng dưới băm mở rộng.
- **Mạch dẫn dắt** tăng nhờ tách bài toán và tính chất, nhưng vẫn thiếu bước cải tiến và ứng dụng còn lệch.
- **Cân bằng trực giác–chứng minh** tăng nhẹ nhờ hai câu mới ở lec12-s03-09.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
