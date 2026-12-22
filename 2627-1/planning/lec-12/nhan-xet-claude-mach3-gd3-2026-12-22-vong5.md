# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 13 trang (lec12-s03-00, lec12-s03-00b, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong4.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 13 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-00b, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-01). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa (vòng 5): Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

**Tóm tắt.** Vòng này sửa nhiều hơn hẳn vòng trước. Trong 14 đề xuất cũ, 1 đề xuất đã xong, 1 đề xuất làm được phần lớn, 7 đề xuất làm một phần, 5 đề xuất chưa làm. Các thay đổi chính:

- **Trang mới lec12-s03-00b "Bài toán: tra một khóa trong 10 ms".** Trang có đầu vào và một hình ba làn thời gian (20,5 / 8,2 / 4,1 ms) với vạch 10 ms. Bên trái là bảng bốn tính chất: cùng khóa cùng thùng; băm đều; mất thứ tự; số thùng cố định thì đổi số thùng phải dời 7/12 mã.
- **lec12-s03-04** có thêm mã giả TRA-MỞ-RỘNG. TRA-BẢNG ghi rõ "h(v) dài 32 bit".
- **lec12-s03-07** có thêm nhãn "Kim: bit 2 = 1" và "Mozart, Crick: ở lại". Khung đậm ba bit 1–3 của lượt Kim (lớp 5) đã được xóa.
- **lec12-s03-08** đã sửa lỗi chép bản ghi sang thùng mới mà không xóa ở thùng cũ. Mã giờ dùng danh sách `giu`.
- **lec12-s03-09** ghi "giữ" ở cả ba hàng của cột "chèn, dừng", và thêm câu "(I3): v chỉ ở thùng TRA-BẢNG(v)".

Ba việc còn lại quan trọng nhất:

1. **Bảng tính chất ở lec12-s03-00b đứng trước mọi định nghĩa.** Các số trong bảng (thùng 0, 20,8, mod 16, 7/12) phải hai trang sau mới giải thích được. Trang cũng trộn bảng takes (400 khối) với bảng giảng viên (mã 76766).
2. **Ca Kim vẫn chưa có lời ở cột chữ, và bài vẫn chưa có ca hai lần tách.**
3. **Phần "đánh giá" vẫn ở mức từ khóa.** Bất biến chưa có lập luận. Bảng chi phí chưa tách tốt nhất và xấu nhất. Dòng "480 thùng liền" vẫn nằm dưới tiêu đề băm mở rộng.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 13 trang, cộng những gì đã học ở mạch 1–2:*
- *t_S = 4 ms, t_T = 0,1 ms; một lần đọc rời mất 4,1 ms;*
- *takes có 400 khối, f_r = 25; mục tiêu 10 ms;*
- *B+-Tree đệm rỗng đọc 5 khối, mất 20,5 ms; đệm 3 mức đọc 2 khối, mất 8,2 ms;*
- *ví dụ ID = 76766 trên bảng giảng viên 12 bản ghi;*
- *định lý h_i ≤ ⌈log_{⌈n/2⌉} N⌉.)*

### 1. Ý đồ của phần này

Bài toán là tra một khóa A = v trên bảng 400 khối vẫn đang nhận thêm bản ghi, mỗi lần tra không quá 10 ms. Hình ba làn ở lec12-s03-00b cho thấy B+-Tree đệm rỗng (20,5 ms) vượt vạch 10 ms. B+-Tree có đệm (8,2 ms) và băm (4,1 ms, một lần đọc) đều nằm dưới vạch. Đổi lại, băm làm mất thứ tự khóa.

Mạch đi theo trình tự sau:
- Băm tĩnh: số thùng cố định, thùng đầy thì nối chuỗi tràn.
- Chỗ yếu của băm tĩnh: tệp lớn gấp 10 lần thì chuỗi tràn dài 9 khối. Muốn đổi số thùng thì phải dời phần lớn bản ghi, tức đọc và ghi lại cả tệp.
- Băm mở rộng: giữ nguyên hàm băm. Thùng nào đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- Kiểm bất biến, tính chi phí.
- Kết luận: tra điểm dùng băm, truy vấn khoảng dùng B+-Tree.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00b:** hình cho thấy B+-Tree có đệm *đã* đạt 10 ms. Vậy băm giải quyết thêm điều gì? Có thể là nhanh gấp đôi, hoặc không phải giữ 111 nút trong ở bộ đệm, nhưng trang không nói. Con số 4,1 ms cũng chỉ đúng khi bảng địa chỉ nằm trong bộ nhớ và thùng không tràn. Điều kiện này phải tới lec12-s03-10 mới xuất hiện.
- **lec12-s03-00b:** "bảng 400 khối" là takes, còn "76766" là mã giảng viên của bảng 12 bản ghi. Trang không nói đó là hai bảng khác nhau.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02)**
- *Ý tưởng:* hàm băm tính thẳng ra số thùng, nên chỉ đọc đúng một thùng, không phải đi qua các mức của cây.
- *Từng bước:*
  - Tra: tính số thùng, đọc thùng đó, rồi đọc lần lượt các thùng tràn nối sau, lấy mọi bản ghi đúng khóa.
  - Chèn: tính số thùng, đi tới khối cuối của chuỗi. Còn chỗ thì đặt bản ghi vào, hết chỗ thì nối thêm một thùng tràn.
- *Vì sao giải được:* tìm 22222 chỉ đọc 1 khối. Tìm 98345 phải đọc 2 khối, vì thùng 5 bị lệch nên đã nối tràn.
- *Khác B+-Tree:* không có các mức nút trong, nhưng các mã liền nhau rơi vào những thùng xa nhau.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-00b:** khi gặp các dòng "76766: thùng 0", "20,8 < 25", "mod 16: 7/12 dời", sinh viên chưa biết h là tổng chữ số mod 8, chưa biết n_B = 480 và chưa thấy mod 8 bao giờ. Ba dòng này chỉ hiểu được sau lec12-s03-02. Riêng "7/12" thì sinh viên phải tự cộng chữ số rồi lấy mod 16 cho 12 mã, vì không trang nào chỉ ra mã nào dời.
  - **lec12-s03-02:** trang vẫn tra 22222 chứ không tra 76766, dù lec12-s03-00b vừa nêu "76766: thùng 0".
  - **lec12-s03-02:** dòng "100 000 bản ghi / chuỗi 9 khối" vẫn dễ hiểu là một thùng của hình 8 thùng. Trang không ghi đây là một trong 480 thùng của takes, và 208,3 = 100 000/480.
  - **lec12-s03-02:** trang không nói vì sao hình có 8 thùng (12/2 · 1,2 = 7,2, làm tròn lên 8). Cũng không nói "xấu nhất một chuỗi" là dài bao nhiêu: nếu mọi khóa rơi vào một thùng thì chuỗi dài tới 400 khối.
  - **lec12-s03-01:** CHÈN-BĂM-TĨNH vẫn không có bước ghi khối.

**Băm mở rộng: ý tưởng (lec12-s03-03)**
- *Ý tưởng:* h không đổi, chỉ tăng số bit đầu được dùng. Thùng nào đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- *Hình:* với g = 0, một thùng chứa [Srinivasan, Wu]. Mozart tới thì thùng đầy. Lên g = 1: khoa có bit đầu 0 vào một thùng, bit đầu 1 vào thùng kia.
- *Khác băm tĩnh:* chỉ dời bản ghi của một thùng (1 lần đọc, 2 lần ghi) thay vì cả tệp (2 · 400 = 800).
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-03:** 400 là số khối của takes, trong khi hình đang vẽ bảng giảng viên.
  - **lec12-s03-03:** vì sao lấy bit *đầu* mà không lấy bit cuối.
  - **lec12-s03-03:** ba khung hiện cùng lúc, không theo lượt bấm.
  - **lec12-s03-03:** khung thứ ba là một lần tách lệch (Srinivasan và Wu cùng có bit 1 = 1), nhưng trang không chỉ ra.

**TRA-BẢNG, TRA-MỞ-RỘNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của h(v) làm số mục, theo con trỏ của mục tới thùng. Đọc thùng đó và chuỗi tràn, xuất bản ghi có khóa v. Ví dụ tra Wu: Finance bắt đầu bằng "10", nên vào mục 10, tới thùng [Wu, Einstein]. **Hai hàm này giờ kể lại được trọn vẹn.**
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-04:** "(I3) đúng tiền tố" vẫn chỉ là nhãn. Câu ở lec12-s03-09 ("v chỉ ở thùng TRA-BẢNG(v)") cho biết *hệ quả* của (I3), chưa cho biết *định nghĩa*. Sinh viên phải tự suy từ "tiền tố 10" và hai khoa Finance 1010, Physics 1001.
  - **lec12-s03-04:** trạng thái mẫu ghi "sau khi chèn Einstein", nhưng thao tác chèn phải ba trang sau mới dạy.
  - **lec12-s03-04:** dải chỉ in 4 bit, còn mã giả nói 32 bit. Trang không có dòng nào nói "4 bit đầu".

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Nếu mọi bản ghi trong thùng trùng hẳn 32 bit giá trị băm với khóa mới thì nối thùng tràn, dừng.
  4. Nếu chỉ một mục trỏ tới thùng thì nhân đôi bảng trước.
  5. Tách thùng, rồi quay lại bước 1.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục, cùng trỏ thùng cũ; g tăng 1. Không đọc hay ghi đĩa.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục đang trỏ tới thùng cũ chuyển sang trỏ thùng mới. Bản ghi có bit β = 1 sang thùng mới. Hai thùng có độ sâu cục bộ tăng 1.
- *Ví dụ:*
  - Einstein: nhân đôi, tách theo bit 2.
  - El Said: còn chỗ, chèn thẳng.
  - Gold: Wu khác khoa nên luật dừng không chạy; nhân đôi, tách theo bit 3.
  - Katz: chỉ tách, vì 2 < 3.
  - Brandt: nối tràn, vì cùng giá trị băm, bit nào cũng trùng.
  - **Kim (cải thiện):** thùng [Mozart, Crick] đầy. Tách theo bit 2: Mozart và Crick có bit 2 = 0 nên ở lại, thùng mới rỗng (tách lệch). Thử lại: Kim có bit 2 = 1 nên vào thùng mới, nhận qua mục 010. Giờ sinh viên đã kể được ca này từ hình.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-07:** cột chữ vẫn dừng ở "Chèn Brandt.". Không có câu hỏi dự đoán cho Kim, không có dòng lời giải nào cho Brandt hay Kim. Nhãn "thùng rỗng" nói về một trạng thái mà ảnh cuối không vẽ: ở trạng thái cuối, thùng đó đã chứa Kim.
  - **lec12-s03-07:** ở trạng thái cuối, khung đậm trên dải trộn hai lượt: bit 3 của History và Comp. Sci. (lượt Katz), bit 2 của Biology, Elec. Eng. và Music (lượt Kim). Califieri, Singh, Crick vẫn không ghi khoa.
  - **lec12-s03-05, lec12-s03-07:** vì sao vòng "lặp" có thể chạy nhiều lần. Mọi ví dụ đều chỉ cần một lần thử lại. Câu "mỗi lần thử lại tăng g_j" ở lec12-s03-09 vì thế không có ví dụ đi kèm.
  - **lec12-s03-05, lec12-s03-09:** vì sao "nửa sau các mục" khớp đúng với "bản ghi có bit β = 1". Ca Kim có đủ dữ liệu để thấy điều này (mục 010, 011 có bit 2 = 1, trỏ thùng của Kim), nhưng không trang nào nói ra.

**Truy vấn khoảng trên băm (lec12-s03-10)**
- Đọc liền 480 thùng mất 52 ms, chậm hơn quét (44 ms), nên truy vấn khoảng dùng B+-Tree.
- **Không rút ra được từ trang chiếu:** "480 thùng liền" là của băm *tĩnh*. Ở băm mở rộng, thùng được tạo dần nên không nằm liền nhau.

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-00b | ba làn 20,5 / 8,2 / 4,1 ms, vạch 10 ms | mỗi ô một lần đọc rời 4,1 ms; số ô bằng số khối đọc (đã học ở lec12-s01-04b, lec12-s02-17b) | điều kiện để băm đạt 4,1 ms (bảng trong bộ nhớ, không tràn) |
| lec12-s03-00b | 20,8 < 25 | sau lec12-s03-02: 10 000/480 = 25/1,2; trung bình một thùng chưa đầy | tại trang này: 480 chưa xuất hiện; "băm đều" là giả thiết nhưng trang trình bày như một con số |
| lec12-s03-00b | mod 16: 7/12 dời | — | mã nào dời, vì sao dời; phải tự tính từ tổng chữ số ở lec12-s03-02 |
| lec12-s03-00b | 10101, 12121, 15151: 3, 7, 5 | sau lec12-s03-02: tổng chữ số 3, 7, 13, lấy mod 8 | tại trang này: chưa biết h |
| lec12-s03-02 | (1+c)(t_S+t_T) | 1 thùng chính và c thùng tràn, mỗi thùng một lần đọc rời | chưa quy ra ms cho hai ví dụ (22222: 4,1 ms; 98345: 8,2 ms) |
| lec12-s03-02 | n_B = (n_r/f_r)(1+d) = 480 | số khối khi xếp đầy, cộng 20% dự phòng | chưa áp vào hình (7,2 → 8 thùng) |
| lec12-s03-02 | f_r/(1+d) | 25/1,2 = 20,8, khớp với lec12-s03-00b | giả thiết "băm đều" không đứng cạnh công thức |
| lec12-s03-02 | ⌈208,3/25⌉ = 9 > 6 (h_i ≤ 5) | tệp tăng 10 lần thì chuỗi tràn 9 khối, thua B+-Tree 6 khối | 208,3 = 100 000/480; số 6 không có chữ "B+-Tree" đi kèm |
| lec12-s03-03 | 2 · 400 = 800 ≫ 1 + 2 = 3 | băm lại đọc và ghi mọi khối; tách thì 1 đọc, 2 ghi | 400 là số khối của takes, không thuộc hình |
| lec12-s03-04 | 2^g mục; 2 = 2^{2−1} | bảng 4 mục; thùng Mozart chiếm 2 mục liền | — |
| lec12-s03-05 | 2^{g−g_j} = 1: nhân đôi; > 1: tách ngay | số mục trỏ tới thùng quyết định có phải nhân đôi hay không | — |
| lec12-s03-09 | 2^{1−1}, 2^{2−1}, 2^{3−1} | số mục trỏ thùng Mozart tăng gấp đôi qua ba lần nhân đôi | trang không nói đây là lập luận giữ (I2) |
| lec12-s03-09 | g_j tăng, g_j ≤ 32 | mỗi lần thử lại, thùng chứa v sâu thêm 1 bit | không có ví dụ nhiều lần thử lại |
| lec12-s03-10 | ≤ 32 − g_j lần × (1 đọc, 2 ghi); 2^{g+1} mục | chi phí mỗi lần thử lại; bảng nhân đôi trong bộ nhớ | chưa cộng ra tổng xấu nhất; "băm lại ≤ f_r bản ghi" là phép tính nhưng nằm ở cột "Bộ nhớ" |
| lec12-s03-10 | 4 + 480 · 0,1 = 52 > 44 ms | đọc liền mọi thùng còn chậm hơn quét | dùng số liệu băm tĩnh dưới tiêu đề băm mở rộng |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (1) lec12-s03-07: nói ra ca Kim, thêm ca hai lần tách | **Làm một phần** | Đã có "Kim: bit 2 = 1" và "Mozart, Crick: ở lại"; khung bit 1–3 của lớp 5 đã xóa. Giờ đọc hình là hiểu được ca Kim. Còn thiếu: dòng chữ và câu hỏi dự đoán cho Kim, lời giải Brandt, ca hai lần tách, đổi "mã 1111", ghi khoa cho Califieri, Singh, Crick. |
| (2) Hình "nửa sau ⇔ bit β = 1" | **Chưa làm** | Ca Kim có sẵn dữ liệu nhưng chưa có chú thích. |
| (3) lec12-s03-02: phép thử mod 16, 76766, băm đều, chú thích chuỗi | **Làm một phần** | "mod 16: 7/12 dời", "76766: thùng 0" và "băm đều" đã lên lec12-s03-00b, nhưng chỉ là chữ, đặt trước khi định nghĩa h. lec12-s03-02 không đổi gì. |
| (4) lec12-s03-08: sửa lỗi, định nghĩa biến | **Làm một phần (lỗi chính đã sửa)** | `giu` và `B["ban_ghi"] = giu` đã đúng. Chưa định nghĩa `T.so_bit`, chưa có "điểm cần lưu ý". |
| (5) Khép vòng mục tiêu 10 ms | **Làm phần lớn** | Hình ba làn có vạch 10 ms ở lec12-s03-00b là bổ sung tốt nhất vòng này. Còn thiếu điều kiện của 4,1 ms và kích thước bảng địa chỉ của takes ở lec12-s03-10. |
| (6) (I3) thành câu; "4 bit đầu của 32" | **Làm một phần** | Có "h(v) dài 32 bit" và hệ quả "(I3): v chỉ ở thùng TRA-BẢNG(v)". Định nghĩa (I3) vẫn chỉ là nhãn. |
| (7) Trang "Bài toán và vai trò" | **Làm một phần** | Phần bài toán đã có (lec12-s03-00b). Phần ứng dụng thực tế vẫn thiếu hoàn toàn. Thiếu dòng "Đầu ra". |
| (8) Trang "Tính chất của băm" | **Làm một phần** | Bốn tính chất dồn thành bốn dòng trên trang bài toán: không có lập luận, không có biểu đồ T4, đứng trước định nghĩa. |
| (9) Mã giả TRA-MỞ-RỘNG | **Đã làm** | Đúng ý, khớp dòng TRA-MỞ-RỘNG ở lec12-s03-10. |
| (10) Bảng chi phí tốt nhất/xấu nhất, tách băm tĩnh/mở rộng | **Chưa làm** | lec12-s06-01 vẫn chép lại "52 ms, 480 thùng liền". |
| (11) lec12-s03-09: mỗi ô thành một lập luận | **Làm một phần nhỏ** | Cột "chèn, dừng" đã ghi "giữ" ở cả ba hàng, và có câu hệ quả của (I3). Các ô vẫn là từ khóa. |
| (12) lec12-s03-03 hiện dần, chú thích 400, bit đầu | **Chưa làm** | |
| (13) Sơ đồ quyết định bốn nhánh | **Chưa làm** | |
| (14) "Ghi khối" trong CHÈN-BĂM-TĨNH | **Chưa làm** | Sửa chỉ mất một dòng. |

Tổng: 1 đề xuất đã làm, 1 làm được phần lớn, 7 làm một phần, 5 chưa làm.

---

## Vấn đề mới phát hiện ở vòng này

1. **lec12-s03-00b, trình tự bên trong trang.** Bảng bốn tính chất dùng h, n_B, mod 8 trước khi chúng được định nghĩa. Bảng không có tiêu đề cột hay tên "Tính chất", và mach.md cho thấy trang không có lượt bấm nào, nên mọi thứ hiện cùng lúc. Dòng "băm đều | 20,8 < 25" đọc như một sự kiện, trong khi đó là *giả thiết* kèm hệ quả.
2. **lec12-s03-00b, hai bảng dữ liệu.** "Bảng 400 khối" là takes, nhưng "76766: thùng 0" và "10101, 12121, 15151" thuộc bảng giảng viên 8 thùng. Nên ghi rõ đâu là takes, đâu là bảng giảng viên.
3. **lec12-s03-01** vẫn ghi "1 khối, thay vì 5 khối của B+-Tree". Nhưng trang ngay trước đã cho thấy B+-Tree có đệm chỉ đọc 2 khối. Nên viết "thay vì 5 khối (đệm rỗng), 2 khối (đệm 3 mức)".
4. **lec12-s03-07, lời giải Katz.** "Tách thùng, vì g_j < g: 2 < 3" bỏ qua một bước của mã giả: phải kiểm luật dừng trước (Srinivasan và El Said khác khoa, nên luật dừng không chạy). Ở lec12-s03-06, lời giải của Gold có ghi bước này.
5. **lec12-s03-09, ô (I1)/TÁCH-THÙNG "β ≤ g".** Trang không nói đẳng thức này đúng *nhờ* NHÂN-ĐÔI-BẢNG chạy trước khi g_j = g. Đây là chỗ nối giữa mã giả và bất biến mà sinh viên dễ bỏ qua.

---

## Đối chiếu trình tự NT-DSFA-14

Băm tĩnh là thuật toán phụ, đi vòng rút gọn (lec12-s03-01, lec12-s03-02). Băm mở rộng là cải tiến, đi đủ vòng (lec12-s03-03 → lec12-s03-10). Các chỗ lệch:

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00b | **Đạt một phần.** Có đầu vào, mục tiêu và hình 10 ms. Thiếu đầu ra. Thiếu câu "băm cần cho gì khi B+-Tree có đệm đã đạt 8,2 ms". |
| Ví dụ bài toán | lec12-s03-00b (nhãn "76766: thùng 0") | **Mỏng.** Chỉ là một nhãn. lec12-s03-02 lại tra 22222 và 98345, không tra 76766. |
| Ứng dụng thực tế | — | **Thiếu hoàn toàn.** |
| Tính chất (có chứng minh) | lec12-s03-00b (bảng bốn dòng) | **Lệch:** đứng trước ý tưởng và định nghĩa nhưng lại dùng số của ví dụ chưa xuất hiện. Không có lập luận nào. |
| Ý tưởng | lec12-s03-01, lec12-s03-03 | Ổn. lec12-s03-03 chưa hiện dần, và có phép so chi phí 800 ≫ 3 đứng trước mã giả (chấp nhận được nếu coi là lời dẫn động cơ). |
| Mã giả, hàm con có tên | lec12-s03-01, lec12-s03-04, lec12-s03-05 | **Tốt hơn:** đã có TRA-MỞ-RỘNG. Còn thiếu bước ghi trong CHÈN-BĂM-TĨNH. lec12-s03-04 dùng trạng thái "sau khi chèn Einstein" trước khi dạy thao tác chèn. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-02, lec12-s03-04, lec12-s03-06, lec12-s03-07 | Đạt về vị trí. **Lệch:** cột chữ của lec12-s03-07 không theo kịp hình (Brandt, Kim). Chưa có ca hai lần tách. lec12-s03-00b và lec12-s03-03 không hiện dần. |
| Cài đặt | lec12-s03-08 | **Tốt hơn:** đã sửa lỗi. Vẫn thiếu "điểm cần lưu ý" (`index` dựa vào (I2), bit đếm từ 1, ghi j và z bị lược bằng "…"). `T.so_bit` chưa định nghĩa. |
| Đánh giá: bất biến và cách giữ | lec12-s03-04 (định nghĩa), lec12-s03-09 | "Cách giữ" vẫn là từ khóa. Lời hứa "chứng minh bất biến" ở lec12-s01-03 chưa được thực hiện. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất/xấu nhất/trung bình | lec12-s03-02 (tĩnh), lec12-s03-10 (mở rộng) | Băm mở rộng **chưa tách ba trường hợp**, chưa có bộ nhớ xấu nhất. Phép tính truy vấn khoảng dùng số liệu băm tĩnh. |
| Cải tiến | băm mở rộng | Đạt. Động cơ "số thùng cố định, đổi thì dời 7/12" đã được nêu sớm ở lec12-s03-00b, đây là điểm tốt. Nhưng cầu nối chính (chuỗi 9 khối) vẫn nằm ở dòng công thức cuối của lec12-s03-02. |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. |

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: chỗ sinh viên chưa kể lại được

**(1) Tách lec12-s03-00b thành "Bài toán" và "Tính chất"; đưa trang tính chất ra sau lec12-s03-02.**
- *lec12-s03-00b* chỉ giữ đầu vào, đầu ra và hình ba làn. Thêm hai dòng theo lượt bấm:
  - "B+-Tree có đệm đạt 8,2 ms nhờ giữ ≤ 111 nút trong ở bộ đệm. Băm: 1 lần đọc, chỉ cần giữ bảng địa chỉ (vài KB)."
  - "Giá phải trả: mất thứ tự khóa."

  Ghi dưới làn băm: "nếu bảng địa chỉ trong bộ nhớ, không tràn".
- *Trang "Tính chất của băm"*, đặt ngay sau lec12-s03-02. Mỗi dòng hiện theo một lượt bấm, có cột "vì sao" lấy số từ hình 12 mã:
  - (T1) Cùng khóa thì cùng thùng: 76766 có tổng chữ số 32, 32 mod 8 = 0, nên tra chỉ đọc 1 khối.
  - (T2) Giả thiết băm đều: mỗi thùng chứa trung bình f_r/(1+d) = 25/1,2 = 20,8 < 25 bản ghi (takes); hình 12/8 = 1,5 < 2.
  - (T3) Mất thứ tự: 10101, 12121, 15151 có tổng 3, 7, 13, nên vào thùng 3, 7, 5.
  - (T4) Số thùng cố định: thêm một hàng dưới tám thùng, ghi thùng mới khi đổi sang mod 16. Mã đứng yên (76766, 10101, 33456, 83821, 12121) tô xanh. Bảy mã phải dời tô cam. Nhãn "7/12 dời → đọc, ghi lại gần cả tệp".
- Ghi rõ: "takes: 400 khối, 480 thùng; hình: bảng giảng viên, 12 bản ghi, 8 thùng".

**(2) lec12-s03-07: viết cột chữ cho Brandt và Kim, thêm ca hai lần tách.**
- Cột chữ theo lượt bấm:
  - "⟨bấm 4⟩ Brandt (Comp. Sci.): thùng 111 đầy; Srinivasan, Katz, Brandt trùng cả 32 bit → luật dừng chạy → nối tràn."
  - "⟨bấm 5⟩ **Câu hỏi:** Kim (Elec. Eng., 0100) vào [Mozart, Crick] đã đầy; tách theo bit 2 thì Mozart, Crick đi đâu?"
  - "⟨bấm 6⟩ **Lời giải:** Mozart 0**0**11 và Crick 0**0**10 ở lại; thùng mới rỗng; thử lại: mục 010 → thùng mới."
- Hình: chen một lớp trung gian vẽ thùng mới *rỗng* trước khi Kim vào. Ở lớp Kim, tắt khung đậm bit 3 của lượt Katz.
- Đổi "Chèn Katz, mã 1111" thành "Chèn Katz (Comp. Sci., h = 1111…)". Sửa lời giải Katz thành "đầy; Srinivasan, El Said khác khoa → luật dừng không chạy; g_j = 2 < 3 → chỉ tách". Ghi khoa cạnh Califieri, Singh, Crick.
- **Ca hai lần tách** (thêm vào cuối trang hoặc vào lec12-s03-11): từ trạng thái cuối, chèn một giảng viên Biology (0010).
  - *Vòng 1:* mục 001 trỏ [Mozart, Crick], g_j = 2 < 3, nên chỉ tách theo bit 3. Mozart 00**1**1 và Crick 00**1**0 đều có bit 3 = 1, nên cả hai sang thùng mới; thùng cũ (mục 000) rỗng.
  - *Vòng 2:* thử lại, lại gặp thùng đầy. Lần này g_j = 3 = g nên nhân đôi bảng (g = 4), rồi tách theo bit 4: Crick ở lại mục 0010, Mozart sang mục 0011.
  - *Vòng 3:* bản ghi mới vào thùng [Crick].

  Đây là ví dụ duy nhất làm hiện ra vòng "lặp" và luật dừng của lec12-s03-09: g_j của thùng chứa khóa tăng 2 → 3 → 4.

**(3) lec12-s03-04: viết (I3) thành câu.**
"(I3): mọi bản ghi của thùng j có g_j bit đầu bằng tiền tố của j. Ví dụ Wu (Finance **10**10), Einstein (Physics **10**01)." Trên dải ghi thêm "4 bit đầu của h(v) 32 bit".

**(4) lec12-s03-05 hoặc lec12-s03-09: hình "nửa sau ⇔ bit β = 1", dùng lại lần tách Kim.**
- Bốn mục 000, 001, 010, 011, tô màu chữ số thứ hai: 0 ở hai mục trên, 1 ở hai mục dưới.
- Bên phải: Mozart 0**0**11, Crick 0**0**10 (bit 2 = 0) ở lại; Kim 0**1**00 (bit 2 = 1) đi theo nửa sau.
- Chú thích: "các mục trỏ tới j liền nhau và có chung g_j bit đầu; nửa sau là những mục có bit β = 1, nên (I3) giữ".

### Ưu tiên 2: bù trình tự

**(5) Ứng dụng thực tế.** Thêm một khung trên trang bài toán (hoặc một trang riêng), mỗi dòng ghi "vì sao chỉ cần tra điểm": chỉ mục băm theo khóa trong hệ CSDL, bảng băm của phép nối băm, kho khóa–giá trị. Tác giả tự chọn hệ cụ thể và kiểm lại nguồn.

**(6) lec12-s03-09: biến bảng từ khóa thành lập luận ngắn.**
- (I1)/TÁCH-THÙNG: "nếu g_j = g thì đã nhân đôi trước, nên g_j < g và β = g_j + 1 ≤ g".
- (I2)/NHÂN-ĐÔI-BẢNG: "mỗi mục thành hai mục liền nhau, số mục mỗi thùng nhân đôi, khớp với g + 1". Dãy 1, 2, 4 của Mozart minh họa đúng câu này.
- (I2)/TÁCH-THÙNG: "2^{g−g_j} mục liền nhau chia thành hai nửa 2^{g−g_j−1} mục".
- (I3)/TÁCH-THÙNG: dẫn tới hình ở đề xuất (4).

**(7) lec12-s03-10: sắp lại bảng chi phí.**
- Các cột: Bước | Khối, tốt nhất | Khối, xấu nhất | Bộ nhớ.
- Chèn xấu nhất: (32 − g_j)(1 đọc + 2 ghi) + 1 ghi.
- Chuyển "băm lại ≤ f_r bản ghi" sang ghi chú "tính toán trong bộ nhớ".
- Thêm dòng kích thước bảng của takes: khoảng 480 thùng nên g ≥ 9, bảng ≥ 512 mục, vài KB.
- Truy vấn khoảng tách hai dòng:
  - băm tĩnh, 480 thùng liền: 52 ms;
  - băm mở rộng: thùng rời nhau, khoảng 480 · 4,1 ≈ 2 s.

  Nếu sửa trang này thì lec12-s06-01 phải sửa theo.

**(8) lec12-s03-01:** thêm "ghi khối" vào CHÈN-BĂM-TĨNH. **lec12-s03-08:** định nghĩa `T.so_bit = 32`; ghi chú "`T.bang.index(j)` đúng nhờ (I2)"; thay "…" bằng hai dòng ghi j và z.

### Ưu tiên 3: tăng tính trực quan

**(9) lec12-s03-02:**
- Đổi ví dụ tra 22222 thành 76766, ghi "= 4,1 ms". Tìm 98345 ghi thêm "= 8,2 ms".
- Cạnh công thức n_B ghi "hình: 12/2 · 1,2 = 7,2 → 8 thùng".
- Dưới chuỗi 9 khối ghi "một trong 480 thùng của takes; 100 000/480 ≈ 208,3". Cạnh số 6 ghi "B+-Tree: h_i + 1".

**(10) lec12-s03-03:** hiện ba khung theo ba lượt bấm; chú thích "400 khối của takes"; thêm câu "khung 3 là một lần tách lệch, Srinivasan và Wu cùng có bit 1 = 1". Câu này báo trước ca Kim.

**(11) lec12-s03-05:** sơ đồ quyết định bốn nhánh, mỗi nhánh một màu: chèn thẳng / nối tràn / nhân đôi + tách / chỉ tách. Thêm mũi tên "thử lại" quay về đầu sơ đồ. Dùng lại đúng bảng màu của các thẻ ở lec12-s03-07. Gắn thẻ "nhân đôi + tách" cho Einstein, Gold và thẻ "chèn thẳng" cho El Said ở lec12-s03-06.

---

## Điểm mạnh giữ lại

- Hình ba làn có vạch 10 ms ở lec12-s03-00b dùng đúng kiểu hình đã quen từ lec12-s01-04b và lec12-s02-17b. Bài toán của mạch nhờ đó gắn chặt với hai mạch trước.
- Tính chất "số thùng cố định → 7/12 dời" được nêu trước băm tĩnh, nên động cơ cho băm mở rộng xuất hiện sớm, đúng tinh thần NT-DSFA-14. Số liệu kiểm lại đều đúng: tổng chữ số mod 16 dời đúng 7 mã; 25/1,2 = 20,8.
- lec12-s03-04 giờ đủ cặp TRA-BẢNG và TRA-MỞ-RỘNG, có ví dụ tra Wu ngay trên trang.
- lec12-s03-06 và lec12-s03-07 vẫn là điểm sáng: dải giá trị băm xuyên suốt; thùng có nhãn số mục và g_j; có câu hỏi dự đoán; có thẻ "chỉ tách"/"nối tràn"; ca Kim giờ đọc được từ hình.
- Mã ở lec12-s03-08 đã đúng về mặt dời bản ghi.

## Chấm điểm

Điểm tăng nhẹ ở các tiêu chí có thay đổi thật: bài toán, hình 10 ms, TRA-MỞ-RỘNG, ca Kim, lỗi mã. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa lên 9 được, vì mục Kể lại còn ba chỗ "không rút ra được": vì sao cần băm khi B+-Tree có đệm đã đạt 10 ms, ca hai lần tách, và định nghĩa (I3). "Liên kết ví dụ–toán" chưa lên 9, vì các số ở lec12-s03-00b đứng trước định nghĩa và 208,3 vẫn chưa có chú thích.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
