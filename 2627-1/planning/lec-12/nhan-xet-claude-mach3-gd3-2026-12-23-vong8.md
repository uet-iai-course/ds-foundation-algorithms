# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 14 trang (lec12-s03-00, lec12-s03-00b, lec12-s03-01, lec12-s03-02, lec12-s03-02b, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong7.md`.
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
# Nhận xét bản sửa: Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

Tôi đã đọc 14 ảnh trang, `mach.md`, nhận xét lần trước và chữ của các mạch khác.

## Tóm tắt

Vòng này sửa ít. Tôi so từng trang với nhận xét trước và chỉ thấy bốn thay đổi:

1. **lec12-s03-00b có lại làn "B+-Tree, đệm 3 mức: 2 khối · 8,2 ms".** Hình giờ có ba làn, khớp với lec12-s02-17b. Mâu thuẫn với mạch 2 không còn.
2. **lec12-s03-08** bỏ hai biến chưa định nghĩa `dau`, `so_muc`. Ô của tach_thung giờ ghi "nửa sau của j sang z".
3. **lec12-s03-10** đổi tên cột thành "Trong bộ nhớ".
4. **lec12-s03-10** sửa "f_r + 1 khóa" thành "f_r + 1 giá trị băm khác, chung k bit đầu".

Các trang lec12-s03-01, 02, 02b, 03, 04, 05, 06, 07, 09, 11 không đổi. Năm việc quan trọng nhất của lần trước vẫn chưa làm:

- cột chữ lec12-s03-07 (Brandt, Kim);
- ca tách hai lần;
- hình "nửa sau các mục ⇔ bit β = 1";
- câu định nghĩa (I3);
- lý do cần băm khi B+-Tree có đệm đã dưới 10 ms.

Việc thêm lại làn 8,2 ms còn làm câu hỏi cuối lộ rõ hơn: trên hình bài toán, cả B+-Tree có đệm lẫn băm đều nằm trái vạch 10 ms.

---

## Kể lại như sinh viên

*Chỉ dựa vào ảnh và chữ của 14 trang, cộng những gì đã học ở mạch 1–2:*
- *t_S = 4 ms, t_T = 0,1 ms, một lần đọc rời 4,1 ms;*
- *takes có 10 000 bản ghi, f_r = 25, 400 khối;*
- *B+-Tree đệm rỗng 5 khối, 20,5 ms; đệm ba mức 2 khối, 8,2 ms, giữ ≤ 111 nút trong;*
- *bảng giảng viên 12 mã; B+-Tree theo tên.*

### 1. Ý đồ của phần này

Bài toán là tra một khóa A = v trên takes (400 khối) trong ≤ 10 ms. Hình ba làn ở lec12-s03-00b cho thấy:
- B+-Tree đệm rỗng đọc 5 khối, mất 20,5 ms, vượt vạch;
- B+-Tree đệm 3 mức đọc 2 khối, mất 8,2 ms;
- băm tính thẳng ra thùng 0 nên chỉ đọc 1 khối, mất 4,1 ms.

Phần này đi qua ba chặng:
1. Băm tĩnh: số thùng cố định, thùng đầy thì nối chuỗi tràn.
2. Chỗ yếu của băm tĩnh: tệp lớn lên thì chuỗi tràn dài ra, mà đổi số thùng thì phải băm lại cả tệp. Băm mở rộng giữ nguyên h, chỉ thêm một bit để chia riêng thùng đầy.
3. Kiểm bất biến, tính chi phí, rồi kết luận: tra điểm dùng băm, tra khoảng dùng B+-Tree.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00b:** cả làn 8,2 ms và làn 4,1 ms đều nằm trái vạch 10 ms. Bài toán như đang ghi ("≤ 10 ms") đã được B+-Tree có đệm giải xong ở lec12-s02-17b. Vậy cần băm để làm gì? Nhanh gấp đôi có đáng đổi lấy việc mất thứ tự khóa không? Trang không trả lời. Lợi thế thật của băm là:
  - đọc ít hơn (1 khối so với 2);
  - bộ nhớ: băm tĩnh không cần giữ gì, vì tính h(v) là ra địa chỉ; băm mở rộng chỉ giữ một bảng con trỏ; còn B+-Tree phải giữ ≤ 111 nút.

  Trang không nêu lợi thế nào. Trang bìa lec12-s03-00 vẫn chỉ so với "5 khối, 20,5 ms".
- **lec12-s03-00b:** đầu vào không có "nhận thêm bản ghi", trong khi lec12-s01-06 có. Vì vậy động cơ của băm mở rộng (tệp lớn lên) không xuất phát từ bài toán.
- **lec12-s03-00b:** dòng "chỉ mục tạm trong bộ nhớ của phép nối băm" nói về một phép toán chưa học, lại "trong bộ nhớ", trong khi hình ngay trên tính băm trên đĩa.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02, lec12-s03-02b)**
- *Ý tưởng:* hàm băm tính thẳng ra số thùng, nên chỉ đọc một khối thay vì đi qua các mức của cây.
- *Từng bước:*
  - Tra: tính h(v), đọc thùng đó, rồi đọc lần lượt các thùng tràn nối sau. Xuất mọi bản ghi đúng khóa.
  - Chèn: tính h(v), đi tới khối cuối của chuỗi. Còn chỗ thì đặt bản ghi vào, hết chỗ thì nối thêm thùng tràn.
- *Ví dụ (lec12-s03-02):* h là tổng chữ số rồi lấy mod 8, mỗi thùng 2 bản ghi. Tìm 22222 đọc 1 khối. Tìm 98345 đọc 2 khối, vì thùng 5 nhận 4 bản ghi trong khi thùng 4 rỗng.
- *Vì sao giải được bài toán:* không có nút trong, nên một lần đọc là đủ nếu thùng không tràn.
- *Khác B+-Tree:* mất thứ tự (10101, 12121, 15151 rơi vào thùng 3, 7, 5). Số thùng cố định nên không theo kịp tệp.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-02:** nhãn "băm lại: đọc, ghi tệp" treo cạnh "mod 8", không có chữ "nếu đổi số thùng".
  - **lec12-s03-02:** chuỗi "100 000 bản ghi / chuỗi 9 khối" nằm dưới hình 8 thùng giảng viên. Trang không nói đây là một trong 480 thùng của takes sau khi tệp lớn gấp 10.
  - **lec12-s03-02b:** "mod 16: 7/12 dời" không có hình chỉ ra mã nào dời. Sinh viên phải tự tính 12 tổng chữ số.
  - **lec12-s03-02b:** bảng tính chất chỉ ghép "tính chất – ví dụ". Không ô nào nói tính chất đó dẫn tới đâu, chẳng hạn "thùng cố định" dẫn sang lec12-s03-03, "mất thứ tự" dẫn tới 52 ms ở lec12-s03-10.
  - **lec12-s03-01:** CHÈN-BĂM-TĨNH không có bước ghi khối.

**Băm mở rộng, ý tưởng (lec12-s03-03)**
- *Ý tưởng:* giữ h, chỉ tăng số bit đầu được dùng. Thùng nào đầy thì xét thêm một bit để chia riêng thùng đó.
- *Hình hiện dần:*
  1. g = 0: một thùng chứa [Srinivasan, Wu].
  2. Mozart tới thì thùng đầy.
  3. Lên g = 1: khoa có bit đầu 0 sang một thùng, bit đầu 1 sang thùng kia.
- *Khác băm tĩnh:* chỉ dời bản ghi của một thùng (1 đọc, 2 ghi), thay vì đọc và ghi cả tệp (800 lần).
- **Không rút ra được từ trang chiếu:**
  - Số 400 là của takes, còn hình vẽ bảng giảng viên.
  - Bảng băm tĩnh của takes có 480 thùng (lec12-s03-02), vậy sao lại là 2 · 400?
  - Vì sao lấy bit *đầu* mà không lấy bit cuối?

**TRA-BẢNG, TRA-MỞ-RỘNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của h(v) làm số mục, theo con trỏ của mục tới thùng. Đọc thùng và chuỗi tràn, xuất các bản ghi có khóa v.
- *Ví dụ:* Finance bắt đầu bằng 10, nên tra Wu vào mục 10, rồi tới [Wu, Einstein]. Phần này kể lại trọn vẹn được.
- **Không rút ra được từ trang chiếu:**
  - (I3) chỉ ghi "đúng tiền tố", không thành câu.
  - Trạng thái mẫu ghi "sau khi chèn Einstein", trong khi thao tác chèn hai trang sau mới dạy.

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Nếu mọi bản ghi trong thùng trùng cả 32 bit giá trị băm với khóa mới, thì nối tràn rồi dừng.
  4. Nếu chỉ một mục trỏ tới thùng, nhân đôi bảng.
  5. Tách thùng, rồi thử lại từ đầu.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục cùng trỏ thùng cũ; g tăng 1.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục đang trỏ thùng cũ chuyển sang thùng mới. Bản ghi có bit β = 1 sang thùng mới.
- *Ví dụ lec12-s03-06:*
  - Einstein: nhân đôi, tách theo bit 2.
  - El Said: thùng còn chỗ, chèn thẳng.
  - Gold: thùng đầy, Wu khác khoa nên luật dừng không chạy; nhân đôi, tách theo bit 3.
- *Ví dụ lec12-s03-07:*
  - Katz: chỉ tách, vì 2 < 3.
  - Brandt: nối tràn, vì cùng giá trị băm.
  - Kim: tách theo bit 2; Mozart, Crick ở lại; thùng mới rỗng; thử lại thì Kim vào thùng mới.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-07:** cột chữ dừng ở "Chèn Brandt.". Brandt và Kim chỉ kể được nhờ nhãn rải trong hình. Ba thẻ xếp theo vị trí mục (Kim trên, Katz dưới), ngược thứ tự chèn, không đánh số lượt. "Chèn Katz, mã 1111" dễ hiểu nhầm là mã giảng viên, trong khi đây là 4 bit đầu của h(Comp. Sci.).
  - **lec12-s03-05, lec12-s03-09:** vòng "lặp" có thể chạy nhiều lần, nhưng mọi ví dụ chỉ thử lại một lần. Câu "Dừng: mỗi lần thử lại tăng g_j" không có ví dụ đối chiếu.
  - **lec12-s03-05, lec12-s03-09:** không có gì giải thích vì sao "nửa sau các mục" khớp đúng với "bản ghi có bit β = 1". Ô "bit β = 1 sang z, đúng nửa sau" chỉ khẳng định.
  - **lec12-s03-06, lec12-s03-07:** khung đậm trên dải bit trộn hai nghĩa: tiền tố để tra và bit đem ra tách. Có khung cắt ngang chữ số (Physics, History, Finance ở lec12-s03-06; Comp. Sci. ở lec12-s03-07). Sinh viên không biết khung nào thuộc lượt nào.

**Truy vấn khoảng (lec12-s03-10)**
- Đọc liền 480 thùng mất 52 ms, chậm hơn quét (44 ms), nên tra khoảng dùng B+-Tree.
- **Không rút ra được từ trang chiếu:** "480 thùng liền" là bố cục của băm *tĩnh*. Băm mở rộng cấp thùng dần nên thùng không liền nhau, vậy mà tiêu đề trang là "băm mở rộng". Kết luận cũng không còn nêu điều kiện "bảng địa chỉ trong bộ nhớ".

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-00b | ba làn 20,5 / 8,2 / 4,1 ms, vạch 10 ms | mỗi ô một lần đọc rời; băm đọc ít nhất | vì sao cần băm khi 8,2 < 10; điều kiện để băm đạt 4,1 ms (bảng trong bộ nhớ, không tràn) |
| lec12-s03-02 | (1 + c)(t_S + t_T) | 1 thùng chính, c thùng tràn, mỗi thùng một lần đọc rời | chưa quy ra ms cho hai lần tra trong hình (4,1; 8,2) |
| lec12-s03-02 | n_B = (n_r/f_r)(1 + d) = 400 · 1,2 = 480 | số khối khi xếp đầy, cộng phần dự phòng | d = 0,2 chỉ suy ra ngầm từ 1,2; chưa áp vào hình 8 thùng (12/2 · 1,2 = 7,2 → 8) |
| lec12-s03-02 | 10 000/480 ≈ 20,8 < 25 | nếu băm đều thì mỗi thùng chưa đầy | — |
| lec12-s03-02 | ⌈208,3/25⌉ = 9 > 6 (h_i ≤ 5) | tệp lớn gấp 10 thì chuỗi tràn 9 khối, thua B+-Tree | 208,3 = 100 000/480; 6 = h_i + 1; h_i ≤ 5 lấy từ đâu |
| lec12-s03-02b | mod 16: 7/12 dời | đổi số thùng thì phần lớn bản ghi phải dời | những mã nào dời |
| lec12-s03-03 | 2 · 400 = 800 ≫ 1 + 2 = 3 | băm lại thì đọc, ghi mọi khối; tách thì 1 đọc, 2 ghi | 400 là của takes, không phải của hình; vì sao không là 480 |
| lec12-s03-04 | 2^g mục; 2 = 2^{2−1} | bảng 4 mục; thùng Mozart chiếm 2 mục | — |
| lec12-s03-05 | 2^{g−g_j} = 1 hay > 1 | số mục trỏ tới thùng quyết định có phải nhân đôi trước không | — |
| lec12-s03-09 | 2^{1−1}, 2^{2−1}, 2^{3−1} | mỗi lần nhân đôi, số mục của [Mozart] gấp đôi | trang không nói đây là cách giữ (I2) |
| lec12-s03-10 | ≤ 32 − g_j lần × (1 đọc, 2 ghi); 2^{g+1} mục | chi phí mỗi lần thử lại; kích thước bảng sau khi nhân đôi | chưa có tổng chèn xấu nhất; chưa có số cho takes |
| lec12-s03-10 | f_r + 1 giá trị băm, chung k bit ⇒ ≥ 2^{k+1} mục | f_r + 1 bản ghi không vừa một thùng, phải tách tới bit k + 1 | không có ví dụ số |
| lec12-s03-10 | 4 + 480 · 0,1 = 52 > 44 | đọc liền mọi thùng còn chậm hơn quét | số liệu của băm tĩnh nằm dưới tiêu đề băm mở rộng |

Ý 3 làm được phần lớn, nhưng còn hở ở 208,3 / 6, 7/12, 2 · 400 và "480 thùng liền".

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (1) lec12-s03-00b: trả lời "vì sao cần băm"; ba làn; "nhận thêm bản ghi"; điều kiện dưới làn băm | **Làm một phần** | Ba làn đã có lại, đúng tỉ lệ, cùng vạch 10 ms. Còn thiếu dòng giải thích lợi thế của băm, "nhận thêm bản ghi" ở đầu vào, và điều kiện "bảng trong bộ nhớ, không tràn". Trang bìa lec12-s03-00 vẫn chỉ so với 20,5 ms. |
| (2) lec12-s03-07: cột chữ cho Brandt, Kim; lời giải Katz đủ bước; đổi "mã 1111"; đánh số thẻ | **Chưa làm** | Cột chữ giữ nguyên, vòng thứ hai liên tiếp. |
| (3) Ca tách hai lần | **Chưa làm** | |
| (4) Hình "nửa sau ⇔ bit β = 1" | **Chưa làm** | |
| (5) lec12-s03-04: (I3) thành câu; nhãn "sau khi chèn Einstein" | **Chưa làm** | |
| (6) lec12-s03-02b: "tính chất → vì sao → dẫn tới"; hình mod 16 | **Chưa làm** | Hình ba làn ở đây giờ *trùng hẳn* hình mới của lec12-s03-00b (xem Vấn đề mới 1). |
| (7) Ứng dụng thực tế | **Chưa làm** | Vẫn chỉ có dòng phép nối băm. |
| (8) lec12-s03-10: sắp lại bảng chi phí | **Làm rất ít** | Có cột "Trong bộ nhớ" và chữ "giá trị băm". Chưa tách tốt nhất / xấu nhất / trung bình, chưa có số cho takes. "480 thùng liền" vẫn nằm dưới băm mở rộng. |
| (9) Bước cải tiến | **Chưa làm** | |
| (10) Sửa nhỏ: ghi khối ở lec12-s03-01; lec12-s03-08; lec12-s03-03 | **Làm một phần nhỏ** | lec12-s03-08 hết biến chưa định nghĩa, nhưng chưa thêm "chia chuỗi tràn theo bit β" và "thử lại phải tra lại bảng". lec12-s03-01 và lec12-s03-03 không đổi. |
| (11) lec12-s03-02: tra 76766, ms, 7,2 → 8, chú thích chuỗi 9 khối, nhãn "băm lại" | **Chưa làm** | |
| (12) Dải bit: tách hai kiểu đánh dấu, xóa theo lượt, canh khung | **Chưa làm** | |
| (13) Sơ đồ quyết định bốn nhánh | **Chưa làm** | |
| Vấn đề mới 1 (vòng trước): bỏ làn 8,2 ms | **Đã làm** | |
| Vấn đề mới 2: dòng phép nối băm | **Chưa làm** | |
| Vấn đề mới 3: lec12-s03-02b lặp hình | **Chưa làm, nặng hơn** | Nay trùng hoàn toàn với lec12-s03-00b. |
| Vấn đề mới 4: "2 · 400" | **Chưa làm** | |
| Vấn đề mới 5: biến `dau`, `so_muc` | **Đã làm phần biến** | Hai điểm dễ sai vẫn chưa có. |
| Vấn đề mới 6: tên cột "Bộ nhớ" | **Đã làm** | |

**Tổng:** 2 đã làm trọn, 4 làm một phần hoặc rất ít, 13 chưa làm (trong đó 1 nặng hơn). Vòng này chỉ sửa những chỗ gọn: một làn hình, một tên cột, một chữ. Các phần giải thích mà sinh viên cần để kể lại thuật toán đều chưa động tới.

---

## Vấn đề mới phát hiện ở vòng này

1. **Hai trang mang cùng một hình (lec12-s03-00b và lec12-s03-02b).** Cả hai đều là ba làn 20,5 / 8,2 / 4,1 ms với vạch 10 ms, chỉ khác cách tô (ô trắng có nhãn và thanh lam–cam). Sinh viên xem cùng một kết quả hai lần, cách nhau ba trang. Trong khi đó tính chất duy nhất chưa có hình, "mod 16: 7/12 dời", lại là cầu nối sang lec12-s03-03.
2. **Bài toán lec12-s03-00b không còn tạo áp lực cho băm.** Đầu ra "≤ 10 ms" đã đạt bằng B+-Tree có đệm, và hình nói đúng điều đó. Cần đổi đầu ra hoặc thêm một ràng buộc (ít bộ nhớ đệm, tệp lớn lên) để băm có lý do tồn tại.
3. **lec12-s03-00b, chi tiết hình.** Vạch 10 ms cắt chữ "mức 3" và đè lên nhãn "2 khối · 8,2 ms". Hình này cũng không tô định vị / truyền như lec12-s02-17b và lec12-s03-02b, nên hai trang cùng nội dung lại dùng hai cách mã hóa khác nhau.
4. **lec12-s03-00 lệch với lec12-s03-00b.** Dòng phụ đề của trang bìa vẫn là "B+-Tree: 5 khối, 20,5 ms; băm: 1 khối, 4,1 ms", tức chỉ so với cây đệm rỗng.
5. **lec12-s03-10, kết luận.** Theo nhận xét trước, bản cũ có ghi điều kiện "bảng địa chỉ trong bộ nhớ". Bản này chỉ còn "tra điểm: băm, 4,1 ms; khoảng: B+-Tree". Dòng NHÂN-ĐÔI-BẢNG "0 khối" cũng chỉ đúng khi bảng nằm trong bộ nhớ, và ý này chỉ hiện qua một nhãn nhỏ ở lec12-s03-04.

---

## Đối chiếu trình tự NT-DSFA-14

Băm tĩnh là thuật toán phụ (lec12-s03-01, lec12-s03-02), băm mở rộng là thuật toán chính (lec12-s03-03 → lec12-s03-10).

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00b | Có đầu vào, đầu ra. **Lệch:** đầu ra đã được B+-Tree có đệm đạt nên không tạo động cơ cho băm; thiếu "nhận thêm bản ghi", động cơ của băm mở rộng. |
| Ví dụ bài toán | lec12-s03-00b: h(76766) = 0 trong hình | **Mỏng:** một nhãn. lec12-s03-02 không tra lại 76766 mà tra 22222. |
| Ứng dụng thực tế | lec12-s03-00b, một dòng | **Lệch chủ đề:** phép nối băm trong bộ nhớ, chưa học. Không có vai trò của chỉ mục băm trên đĩa trong hệ CSDL (lec12-s01-10 đã nêu "băm · tìm ID = 76766"). |
| Thuật toán phụ: ý tưởng, mã giả, độ phức tạp | lec12-s03-01, lec12-s03-02 | Đủ, có cả ví dụ. CHÈN-BĂM-TĨNH thiếu bước ghi; "xấu nhất một chuỗi" chưa quy ra số. |
| Tính chất (có chứng minh) | lec12-s03-02b | Đúng chỗ so với thuật toán chính. **Lệch:** không có lập luận, chỉ có ví dụ; hình trùng lec12-s03-00b; không hiện dần; không có câu nối "thùng cố định ⇒ cần băm mở rộng". |
| Ý tưởng | lec12-s03-03 | Tốt, hiện dần. Thiếu lý do chọn bit đầu; số 400 không khớp hình và không khớp 480. |
| Mã giả, hàm con có tên, gọi lại | lec12-s03-04, lec12-s03-05 | Tốt: TRA-MỞ-RỘNG gọi TRA-BẢNG; CHÈN-MỞ-RỘNG gọi NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG. **Lệch:** lec12-s03-04 dùng trạng thái "sau khi chèn Einstein" trước khi dạy chèn. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-06, lec12-s03-07 | Đúng vị trí, hình hiện dần. **Lệch:** cột chữ lec12-s03-07 không theo kịp hình; chưa có ca thử lại nhiều lần; dải bit dồn khung của nhiều lượt. |
| Cài đặt | lec12-s03-08 | Bảng bốn hàm, hết biến lạ. **Thiếu:** chia chuỗi tràn theo bit β; thử lại phải gọi lại tra_bang; bit đếm từ 1 (bit đầu). |
| Bất biến và cách giữ | lec12-s03-09 | Có bảng ba bất biến × ba thao tác. **Lệch:** ô giữ (I2), (I3) khi tách vẫn là từ khóa. Lời hứa ở lec12-s01-03 "chứng minh bất biến bảng địa chỉ thùng" mới đạt một nửa. Trang không hiện dần. |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec12-s03-10 | Có từng bước và bộ nhớ xấu nhất. **Thiếu:** cột tốt nhất / xấu nhất / trung bình; tổng chèn xấu nhất; tra trung bình (giả thiết băm đều); kích thước bảng cho takes. Phép tính khoảng là của băm tĩnh. |
| Cải tiến (lặp lại từ ý tưởng) | — | **Thiếu hẳn.** |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. Câu "bỏ NHÂN-ĐÔI-BẢNG" kiểm đúng bất biến. |

---

## Đề xuất theo trang

### Ưu tiên 1: những chỗ sinh viên chưa kể lại được

**(1) lec12-s03-00b: cho băm một lý do khi B+-Tree có đệm đã dưới 10 ms.**
- Đầu vào: "takes 400 khối, **nhận thêm bản ghi**; A = v". Viết giống lec12-s01-06.
- Đầu ra: "bản ghi có A = v, ≤ 10 ms, **giữ ít trong bộ nhớ**".
- Giữ ba làn. Bên phải mỗi làn thêm cột "giữ trong bộ nhớ":
  - đệm rỗng: 0;
  - đệm 3 mức: ≤ 111 nút;
  - băm tĩnh: 0, vì tính h(v) là ra địa chỉ;
  - băm mở rộng: một bảng con trỏ (takes 480 thùng ⇒ g ≥ 9, ≥ 512 mục).
- Lượt bấm cuối ghi một dòng: "Băm: 1 lần đọc, gần như không cần bộ đệm. Giá phải trả: mất thứ tự khóa; số thùng phải theo kịp tệp."
- Sửa dòng phụ đề ở lec12-s03-00 cho khớp: "B+-Tree có đệm: 2 khối, giữ 111 nút; băm: 1 khối; mất thứ tự khóa."
- Dời vạch 10 ms hoặc nhãn "8,2 ms" để hai thứ không chồng lên nhau. Tô định vị / truyền như lec12-s02-17b.

**(2) lec12-s03-07: viết cột chữ theo từng lượt bấm** (việc này còn tồn từ hai vòng trước).
- ⟨bấm 2⟩ "Lời giải: thùng 111 đầy; El Said khác khoa nên luật dừng không chạy; g_j = 2 < g = 3 nên chỉ tách theo bit 3."
- ⟨bấm 4⟩ "Brandt (Comp. Sci.): thùng [Srinivasan, Katz] đầy; cả ba cùng khoa, trùng đủ 32 bit; luật dừng chạy, nối tràn."
- ⟨bấm 5⟩ "Câu hỏi: Kim (Elec. Eng., 0**1**00) vào [Mozart, Crick], thùng đầy, g_j = 1. Tách theo bit 2 thì ai đi đâu?"
- ⟨bấm 6⟩ "Lời giải: Mozart 0**0**11 và Crick 0**0**10 ở lại; thùng mới rỗng; thử lại, Kim vào thùng của mục 010."
- Đổi "mã 1111" thành "h(Comp. Sci.) bắt đầu bằng 1111".
- Gắn số ①②③ lên ba thẻ theo thứ tự chèn Katz → Brandt → Kim.

**(3) Thêm ca tách hai lần** (một trang ngay sau lec12-s03-07). Tôi đã kiểm số. Từ trạng thái cuối của lec12-s03-07, chèn một giảng viên mới khoa Biology (h bắt đầu bằng 0010):
- *Lần 1:* mục 001 dẫn tới [Mozart, Crick]: đầy, Mozart khác khoa nên luật dừng không chạy. g_j = 2 < 3, nên chỉ tách theo bit 3. Mozart 00**1**1 và Crick 00**1**0 đều có bit 3 = 1, nên cả hai sang thùng mới. Thùng của mục 000 rỗng.
- *Lần 2:* thử lại, mục 001 lại dẫn tới thùng đầy. Lần này g_j = 3 = g, nên nhân đôi lên g = 4, rồi tách theo bit 4: Crick (001**0**) ở lại mục 0010, Mozart (001**1**) sang mục 0011.
- *Lần 3:* bản ghi mới vào [Crick].
- Hình chỉ cần vẽ bốn mục 0000–0011 kèm nhãn xám "12 mục còn lại: mỗi mục cũ thành hai". Cạnh thùng đặt ô "g_j: 2 → 3 → 4" và mũi tên "thử lại" đếm 1, 2. Đây sẽ là ví dụ đối chiếu cho câu "Dừng: mỗi lần thử lại tăng g_j" ở lec12-s03-09.

**(4) Hình "nửa sau các mục ⇔ bit β = 1"** (đặt ở lec12-s03-09, hoặc cạnh TÁCH-THÙNG ở lec12-s03-05), dùng lại lượt Kim:
- Cột bốn mục 0**0**0, 0**0**1, 0**1**0, 0**1**1; tô riêng chữ số thứ hai. Ngoặc "nửa đầu: bit 2 = 0" và "nửa sau: bit 2 = 1".
- Bên phải: Mozart 0**0**11, Crick 0**0**10 nối vào nửa đầu; Kim 0**1**00 nối vào nửa sau.
- Ba dòng chú thích:
  - "Các mục trỏ tới j có chung g_j bit đầu, nên nằm liền nhau (I2)."
  - "Trong khối liền đó, nửa đầu có bit g_j + 1 = 0, nửa sau có bit g_j + 1 = 1."
  - "Bản ghi có bit β = 1 sang z, và z nhận đúng nửa sau, nên (I3) giữ."
- Ô TÁCH-THÙNG × (I3) trong bảng đổi thành "xem hình".

**(5) lec12-s03-04: viết (I3) thành câu.**
- "(I3): mọi bản ghi của thùng j có g_j bit đầu của h bằng tiền tố của j." Ví dụ: Wu (Finance **10**10), Einstein (Physics **10**01) ở thùng tiền tố 10.
- Đổi nhãn "sau khi chèn Einstein" thành "trạng thái mẫu (cách đạt được: lec12-s03-06)".

### Ưu tiên 2: bù các bước còn thiếu trong trình tự

**(6) lec12-s03-02b: bỏ hình trùng, thay bằng hình mod 16.**
- Dưới tám thùng mod 8, thêm một hàng ghi thùng mới theo mod 16.
- Năm mã đứng yên tô xanh: 76766, 10101, 33456, 83821, 12121.
- Bảy mã phải dời tô cam: 45565, 76543, 22222, 15151, 32343, 58583, 98345.
- Nhãn: "7/12 dời ⇒ đọc, ghi lại gần cả tệp ⇒ lec12-s03-03".

Bảng thêm cột "dẫn tới", mỗi hàng hiện một lượt bấm:
- cùng khóa, cùng thùng ⇒ tra 1 thùng;
- băm đều ⇒ (1 + c) khối;
- mất thứ tự ⇒ tra khoảng đọc mọi thùng (lec12-s03-10);
- thùng cố định ⇒ băm mở rộng.

**(7) Ứng dụng thực tế (lec12-s03-00b, hoặc một khung riêng).** Mỗi dòng nêu một ứng dụng và lý do nó chỉ cần tra điểm:
- chỉ mục băm trên đĩa cho điều kiện "ID = v" trong hệ CSDL, nối với lec12-s01-10;
- bảng băm tạm của phép nối băm, ghi rõ "trong bộ nhớ, học ở bài xử lý truy vấn";
- kho khóa–giá trị.

Tác giả tự chọn hệ cụ thể và kiểm lại nguồn.

**(8) lec12-s03-10: sắp lại bảng chi phí.**
- Các cột: Bước | Tốt nhất | Xấu nhất | Trung bình (giả thiết) | Dung lượng bộ nhớ.
- TRA: tốt nhất 1 khối, 4,1 ms; xấu nhất 1 + c.
- Chèn: tốt nhất 1 đọc + 1 ghi; xấu nhất (32 − g_j) × (1 đọc + 2 ghi), rồi 1 ghi.
- Bộ nhớ:
  - takes 480 thùng ⇒ g ≥ 9, ≥ 512 mục;
  - xấu nhất: 26 bản ghi có giá trị băm chung 20 bit đầu ⇒ ≥ 2²¹ ≈ 2 triệu mục.
- Truy vấn khoảng tách hai dòng: băm tĩnh đọc 480 thùng liền, 52 ms; băm mở rộng có thùng rời nhau, khoảng 480 × 4,1 ms ≈ 2 s. Nếu sửa trang này thì cột băm ở lec12-s06-01 phải sửa theo.
- Kết luận ghi lại điều kiện: "tra điểm: băm, 4,1 ms, **nếu bảng địa chỉ trong bộ nhớ và không tràn**".

**(9) Bước cải tiến** (một trang rút gọn trước lec12-s03-11). Xuất phát từ dòng bộ nhớ xấu nhất vừa tính: khóa lệch làm bảng địa chỉ phình. Trang gồm ý tưởng khắc phục, mã giả ngắn, chi phí. Tác giả chọn phương án và kiểm lại nguồn. Nếu không thêm trang, ít nhất ghi một dòng "giới hạn" cuối lec12-s03-10 và dẫn sang bài tập.

**(10) Sửa nhỏ.**
- lec12-s03-01: thêm "ghi khối" vào CHÈN-BĂM-TĨNH.
- lec12-s03-08, thêm ba hàng:
  - "tach_thung: chia cả chuỗi tràn theo bit β";
  - "chen_mo_rong: sau khi tách phải gọi lại tra_bang, không chèn thẳng vào j";
  - "bit β đếm từ bit đầu (bit cao nhất)".
- lec12-s03-03:
  - đổi "2 · 400" thành "≥ 2 · 480" (480 thùng của bảng băm tĩnh takes), hoặc chú thích "400 = khối của takes";
  - thêm một dòng "dùng bit đầu: các mục của một thùng nằm liền nhau trong bảng".

### Ưu tiên 3: tăng tính trực quan

**(11) lec12-s03-02.**
- Tra 76766 thay cho 22222, ghi "= 4,1 ms". Tìm 98345 ghi thêm "= 8,2 ms".
- Cạnh n_B ghi "hình: 12/2 · 1,2 = 7,2 → 8 thùng".
- Tách chuỗi 9 khối ra một khung riêng, ghi "takes × 10: một trong 480 thùng; 100 000/480 ≈ 208,3". Cạnh số 6 ghi "B+-Tree: h_i + 1".
- Chuyển nhãn "băm lại" xuống cạnh chuỗi 9 khối, viết thành "đổi số thùng ⇒ băm lại: đọc, ghi cả tệp".

**(12) Dải bit ở lec12-s03-04, lec12-s03-06, lec12-s03-07.**
- Gạch chân cho *tiền tố để tra*, tô nền cho *bit đem ra tách*.
- Xóa đánh dấu của lượt trước khi sang lượt mới.
- Canh khung đúng một chữ số.

**(13) lec12-s03-05: sơ đồ quyết định bốn nhánh.** Chèn thẳng / nối tràn / nhân đôi rồi tách / chỉ tách, với mũi tên "thử lại" quay về đầu sơ đồ. Dùng đúng màu và chữ của các thẻ ở lec12-s03-07. Gắn cùng loại thẻ cho Einstein, El Said, Gold ở lec12-s03-06.

**(14) Hiện dần ở lec12-s03-02b, lec12-s03-09, lec12-s03-10.** Mỗi hàng một lượt bấm, để sinh viên đoán trước ô kế tiếp.

---

## Điểm mạnh nên giữ

- **lec12-s03-00b** có lại ba làn cùng tỉ lệ, khớp lec12-s02-17b, nên không còn mâu thuẫn với kết luận của mạch 2.
- **Bố cục** hợp lý: bài toán → băm tĩnh (thuật toán phụ) → tính chất → ý tưởng băm mở rộng → mã giả → ví dụ → cài đặt → bất biến → chi phí → bài tập.
- **lec12-s03-06 và lec12-s03-07** vẫn là phần mạnh nhất:
  - dải giá trị băm dùng xuyên suốt;
  - mỗi thùng ghi g_j và số mục;
  - có câu hỏi dự đoán;
  - có thẻ "chỉ tách / nối tràn";
  - có nhãn "luật dừng: không", "Wu khác khoa", "tách lệch: thùng rỗng, thử lại".
- **lec12-s03-08** gọn và cụ thể: "mục i thành 2i, 2i + 1" là gợi ý cài đặt thật.
- **Số liệu đều đúng.** Tôi đã kiểm lại:
  - 12 tổng chữ số mod 8;
  - 7/12 mã dời khi đổi sang mod 16;
  - các lần tách theo bit 2, bit 3 cho Einstein, Gold, Katz, Kim;
  - "8 mục, 6 thùng";
  - 400 · 1,2 = 480; 10 000/480 ≈ 20,8; ⌈8,33⌉ = 9; 4 + 48 = 52.

## Chấm điểm

- **Ý đồ của mạch, Hiểu trực quan thuật toán: chưa lên 9.** Mục Kể lại vẫn còn ba chỗ không rút ra được: vì sao cần băm khi B+-Tree có đệm đã dưới 10 ms (lec12-s03-00b); vòng thử lại chạy nhiều lần; vì sao nửa sau các mục khớp với bit β = 1. Cột chữ lec12-s03-07 vẫn chưa kể Brandt và Kim.
- **Liên kết ví dụ–toán: chưa lên 9.** Còn hở ở 208,3 / 6, 7/12, 2 · 400 và "480 thùng liền".
- **Trực quan hóa: giữ 8,5.** Ba làn ở lec12-s03-00b là cải thiện, nhưng lec12-s03-02b giờ trùng hẳn hình đó, và dải bit chưa sửa.
- **Các tiêu chí còn lại không đổi**, vì các trang bất biến, chi phí, cải tiến gần như không sửa.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
