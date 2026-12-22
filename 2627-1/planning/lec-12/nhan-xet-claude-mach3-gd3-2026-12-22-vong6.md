# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `270c7c2` cộng thay đổi chưa commit; 13 trang (lec12-s03-00, lec12-s03-00b, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong5.md`.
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
# Nhận xét bản sửa: Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

**Tóm tắt.** So với lần trước, vòng này sửa rất ít. Mình thấy ba thay đổi:

- **lec12-s03-01** giờ viết "1 khối, thay vì 5 khối (đệm rỗng), 2 (đệm ba mức)". Điểm này đã sửa xong.
- **lec12-s03-00b**: đầu vào ghi rõ "takes 400 khối". Bảng có thêm hàng tiêu đề "Tính chất | instructor", và dòng băm đều ghi "takes: 20,8 < 25". Đây là sửa một phần chuyện lẫn hai bảng dữ liệu. Tuy vậy, tiêu đề cột "instructor" lại nằm ngay trên một dòng của takes, nên sinh viên dễ rối thêm.
- **lec12-s03-07**: hình có nhãn "luật dừng: không" dưới ô Katz, nhưng lời giải ở cột chữ vẫn chưa nhắc tới luật dừng.

Các trang còn lại (lec12-s03-02, -03, -05, -08, -09, -10) giống bản trước. Vì vậy ba việc quan trọng nhất của lần trước vẫn còn nguyên:

1. Bảng tính chất ở lec12-s03-00b dùng h, mod 8, n_B trước khi các khái niệm này được định nghĩa.
2. Cột chữ của lec12-s03-07 chưa nói gì về Brandt và Kim. Bài cũng chưa có ca tách hai lần.
3. Phần đánh giá vẫn chỉ là từ khóa: bất biến chưa có lập luận, chi phí chưa tách tốt nhất và xấu nhất, dòng "480 thùng liền" vẫn đứng dưới tiêu đề băm mở rộng.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 13 trang, cộng những gì đã học ở mạch 1–2: t_S = 4 ms, t_T = 0,1 ms; takes 10 000 bản ghi, f_r = 25, 400 khối; B+-Tree đệm rỗng 5 khối, 20,5 ms; đệm 3 mức 2 khối, 8,2 ms; bảng giảng viên 12 mã từ 10101 tới 98345.)*

### 1. Ý đồ của phần này

Bài toán: tra một khóa A = v trên takes (400 khối, vẫn đang nhận thêm bản ghi) trong không quá 10 ms. Hình ba làn ở lec12-s03-00b cho thấy:

- B+-Tree đệm rỗng mất 20,5 ms, vượt vạch 10 ms.
- B+-Tree có đệm mất 8,2 ms, dưới vạch.
- Băm chỉ đọc 1 khối, mất 4,1 ms, nhưng làm mất thứ tự khóa.

Phần này đi qua ba bước:

1. Băm tĩnh: số thùng cố định, thùng đầy thì nối chuỗi tràn. Khi tệp lớn lên, chuỗi dài ra. Muốn đổi số thùng thì phải đọc và ghi lại cả tệp.
2. Băm mở rộng: giữ nguyên h, dùng thêm bit đầu để chia riêng thùng bị đầy.
3. Kiểm bất biến, tính chi phí, rồi kết luận: tra điểm dùng băm, tra khoảng dùng B+-Tree.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00b:** B+-Tree có đệm *đã* đạt dưới 10 ms, vậy băm giúp thêm được gì? Trang không trả lời. Có thể là nhanh gấp đôi, hoặc tốn ít bộ nhớ hơn (bảng địa chỉ so với 111 nút trong), nhưng không chỗ nào nói. Điều kiện để băm đạt 4,1 ms (bảng địa chỉ nằm trong bộ nhớ, thùng không tràn) phải tới lec12-s03-10 mới có.
- **lec12-s03-00b:** tiêu đề cột ghi "instructor", nhưng dòng thứ hai lại ghi "takes: 20,8 < 25". Sinh viên không biết cột này nói về bảng nào.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02)**
- *Ý tưởng:* hàm băm tính thẳng ra số thùng, nên chỉ cần đọc một khối, không phải đi qua các mức của cây.
- *Từng bước:*
  - Tra: tính h(v), đọc thùng đó, rồi đọc lần lượt các thùng tràn nối phía sau, lấy mọi bản ghi đúng khóa.
  - Chèn: tính h(v), đi tới khối cuối của chuỗi. Còn chỗ thì đặt bản ghi vào. Hết chỗ thì nối thêm một thùng tràn.
- *Ví dụ:* h là tổng chữ số rồi lấy mod 8. Tìm 22222 đọc 1 khối. Tìm 98345 đọc 2 khối, vì thùng 5 bị lệch (thùng 4 thì rỗng).
- *Khác B+-Tree:* không có các mức nút trong. Đổi lại, các mã liền nhau rơi vào những thùng xa nhau.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-00b:** "76766: thùng 0", "10101, 12121, 15151: 3, 7, 5" và "mod 16: 7/12 dời" xuất hiện khi sinh viên chưa biết h là tổng chữ số mod 8. Riêng "7/12 dời" thì không trang nào chỉ ra mã nào dời, sinh viên phải tự tính lại cho cả 12 mã.
  - **lec12-s03-02:** nhãn "băm lại: đọc, ghi tệp" đặt cạnh "mod 8" mà không có câu nối. Sinh viên không biết nhãn này nói "nếu đổi mod 8 thì phải làm gì".
  - **lec12-s03-02:** chuỗi "100 000 bản ghi / 9 khối" nằm ngay dưới thùng 0–3 của hình 8 thùng. Trang không ghi đây là một trong 480 thùng của takes, cũng không ghi 208,3 = 100 000/480.
  - **lec12-s03-02:** trang tra 22222 chứ không tra 76766, dù trang trước vừa nêu "76766: thùng 0". Trang cũng không nói vì sao hình có 8 thùng.
  - **lec12-s03-01:** CHÈN-BĂM-TĨNH không có bước ghi khối, nên chưa biết chèn tốn bao nhiêu lần ghi.

**Băm mở rộng: ý tưởng (lec12-s03-03)**
- *Ý tưởng:* h không đổi, chỉ tăng số bit đầu được dùng. Thùng nào đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- *Hình:* lúc g = 0 chỉ có một thùng chứa [Srinivasan, Wu]. Mozart tới thì thùng đầy. Tăng lên g = 1: khoa có bit đầu 0 vào một thùng, bit đầu 1 vào thùng kia.
- *Khác băm tĩnh:* chỉ dời bản ghi của một thùng (1 lần đọc, 2 lần ghi), thay vì đọc và ghi cả tệp (800 lần).
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-03:** số 400 là của takes, còn hình đang vẽ bảng giảng viên.
  - **lec12-s03-03:** vì sao lấy bit *đầu* mà không lấy bit cuối.
  - **lec12-s03-03:** ba khung hiện cùng lúc, không theo lượt bấm.

**TRA-BẢNG, TRA-MỞ-RỘNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của h(v) làm số mục, theo con trỏ của mục tới thùng. Đọc thùng đó và chuỗi tràn, xuất các bản ghi có khóa v.
- *Ví dụ:* tra Wu, Finance bắt đầu bằng "10", nên vào mục 10 rồi tới thùng [Wu, Einstein]. Phần này kể lại được trọn vẹn.
- Nhờ các nhãn "tiền tố 0 / 10 / 11" cạnh thùng, sinh viên *đoán* được (I3).
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-04:** (I3) chưa được viết thành câu định nghĩa.
  - **lec12-s03-04:** trạng thái mẫu ghi "sau khi chèn Einstein", nhưng thao tác chèn phải hai trang sau mới dạy.
  - **lec12-s03-04:** dải chỉ in 4 bit, trong khi mã giả nói h dài 32 bit.

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Nếu mọi bản ghi trong thùng trùng cả 32 bit giá trị băm với khóa mới, thì nối thùng tràn rồi dừng.
  4. Nếu chỉ có một mục trỏ tới thùng, nhân đôi bảng trước.
  5. Tách thùng, rồi quay lại bước 1.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục cùng trỏ thùng cũ; g tăng 1.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục đang trỏ thùng cũ chuyển sang trỏ thùng mới. Bản ghi có bit β = 1 sang thùng mới.
- *Ví dụ:*
  - Einstein: nhân đôi, tách theo bit 2.
  - El Said: thùng còn chỗ, chèn thẳng.
  - Gold: thùng đầy, Wu khác khoa nên luật dừng không chạy; nhân đôi, tách theo bit 3.
  - Katz: chỉ tách, vì 2 < 3.
  - Brandt: nối tràn, vì cùng giá trị băm, bit nào cũng trùng.
  - Kim: tách theo bit 2. Mozart và Crick ở lại, thùng mới rỗng. Thử lại thì Kim vào thùng mới. Ca này kể được, nhưng chỉ nhờ các nhãn trong hình.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-07:** cột chữ dừng ở "Chèn Brandt.". Brandt không có lời giải; Kim không có câu hỏi hay lời giải. Nhãn "thùng rỗng" mô tả một trạng thái mà ảnh cuối không vẽ: lúc đó thùng đã chứa Kim.
  - **lec12-s03-07:** dòng "Chèn Katz, mã 1111" dùng chữ "mã", dễ lẫn với mã giảng viên. Thực ra đây là 4 bit đầu của h(Comp. Sci.).
  - **lec12-s03-06, lec12-s03-07:** ở trạng thái cuối, các khung đậm trên dải trộn bit của nhiều lượt chèn: bit 2 và bit 3 ở lec12-s03-06; bit 3 của lượt Katz và bit 2 của lượt Kim ở lec12-s03-07.
  - **lec12-s03-05, lec12-s03-09:** vì sao vòng "lặp" có thể chạy nhiều lần. Mọi ví dụ chỉ cần một lần thử lại, nên câu "mỗi lần thử lại tăng g_j" không có ví dụ đi kèm.
  - **lec12-s03-05, lec12-s03-09:** vì sao "nửa sau các mục" khớp đúng với "bản ghi có bit β = 1". Đây là lý do (I3) được giữ, nhưng không trang nào nói ra.

**Truy vấn khoảng (lec12-s03-10)**
- Đọc liền 480 thùng mất 52 ms, chậm hơn quét (44 ms), nên tra khoảng dùng B+-Tree.
- **Không rút ra được từ trang chiếu:** "480 thùng liền" chỉ đúng với băm *tĩnh*. Ở băm mở rộng, thùng được cấp dần nên không nằm liền nhau.

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-00b | ba làn 20,5 / 8,2 / 4,1 ms, vạch 10 ms | mỗi ô là một lần đọc rời 4,1 ms | điều kiện để băm đạt 4,1 ms; vì sao cần băm khi 8,2 ms đã đạt mục tiêu |
| lec12-s03-00b | takes: 20,8 < 25 | sau lec12-s03-02: 10 000/480; trung bình một thùng chưa đầy | tại trang này: chưa có số 480; cột ghi "instructor" |
| lec12-s03-00b | mod 16: 7/12 dời | — | mã nào dời, vì sao dời |
| lec12-s03-02 | (1+c)(t_S+t_T) | 1 thùng chính và c thùng tràn, mỗi thùng một lần đọc rời | chưa quy ra ms (22222: 4,1; 98345: 8,2) |
| lec12-s03-02 | n_B = (n_r/f_r)(1+d) = 480 | số khối khi xếp đầy, cộng 20% dự phòng | chưa áp vào hình (12/2 · 1,2 = 7,2, làm tròn lên 8) |
| lec12-s03-02 | f_r/(1+d); 20,8 < 25 | số bản ghi kỳ vọng trong một thùng, nếu băm đều | — |
| lec12-s03-02 | ⌈208,3/25⌉ = 9 > 6 (h_i ≤ 5) | tệp lớn gấp 10 thì chuỗi tràn 9 khối, thua B+-Tree | 208,3 = 100 000/480; số 6 là h_i + 1 của B+-Tree |
| lec12-s03-03 | 2 · 400 = 800 ≫ 1 + 2 = 3 | băm lại đọc và ghi mọi khối; tách thì 1 đọc, 2 ghi | 400 là của takes, không thuộc hình |
| lec12-s03-04 | 2^g mục; 2 = 2^{2−1} | bảng 4 mục; thùng Mozart chiếm 2 mục | — |
| lec12-s03-05 | 2^{g−g_j} = 1 hay > 1 | số mục trỏ tới thùng quyết định có phải nhân đôi hay không | — |
| lec12-s03-09 | 2^{1−1}, 2^{2−1}, 2^{3−1} | số mục trỏ thùng Mozart gấp đôi sau mỗi lần nhân đôi | trang không nói đây là lập luận giữ (I2) |
| lec12-s03-10 | ≤ 32 − g_j lần × (1 đọc, 2 ghi); 2^{g+1} mục | chi phí mỗi lần thử lại | chưa có tổng xấu nhất; chưa có kích thước bảng của takes |
| lec12-s03-10 | 4 + 480 · 0,1 = 52 > 44 | đọc liền mọi thùng còn chậm hơn quét | số liệu của băm tĩnh nằm dưới tiêu đề băm mở rộng |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (1) lec12-s03-07: viết lời cho Brandt, Kim; thêm ca tách hai lần | **Làm một phần, không đổi** | Hình đọc được, nhưng cột chữ vẫn dừng ở "Chèn Brandt.". Vẫn chưa có ca tách hai lần. |
| (2) Hình "nửa sau ⇔ bit β = 1" | **Chưa làm** | |
| (3) lec12-s03-02: tra 76766, phép thử mod 16, chú thích chuỗi 9 khối | **Làm một phần** | lec12-s03-02 không đổi. |
| (4) lec12-s03-08: định nghĩa biến, thêm điểm cần lưu ý | **Làm một phần, không đổi** | `T.so_bit` vẫn chưa định nghĩa; vẫn còn "…". |
| (5) Khép vòng mục tiêu 10 ms | **Làm phần lớn, không đổi** | |
| (6) Viết (I3) thành câu; ghi "4 bit đầu của 32" | **Làm một phần, không đổi** | |
| (7) Trang bài toán và ứng dụng thực tế | **Làm một phần** | Đã ghi "takes 400 khối". Vẫn thiếu "Đầu ra" và phần ứng dụng. |
| (8) Trang tính chất đặt sau định nghĩa | **Làm một phần nhỏ** | Bảng đã có tiêu đề "Tính chất" nhưng vẫn đứng trước h. |
| (9) Mã giả TRA-MỞ-RỘNG | **Đã làm** | |
| (10) Bảng chi phí tốt nhất/xấu nhất; tách băm tĩnh và mở rộng | **Chưa làm** | |
| (11) lec12-s03-09: mỗi ô thành một lập luận | **Làm một phần nhỏ, không đổi** | |
| (12) lec12-s03-03: hiện dần, chú thích 400, nói về bit đầu | **Chưa làm** | |
| (13) Sơ đồ quyết định bốn nhánh | **Chưa làm** | |
| (14) Thêm bước "ghi khối" vào CHÈN-BĂM-TĨNH | **Chưa làm** | Chỉ cần thêm một dòng. |
| Mới 1: lec12-s03-00b, bảng tính chất đứng trước định nghĩa | **Chưa làm** | |
| Mới 2: lec12-s03-00b, lẫn hai bảng takes và giảng viên | **Làm một phần** | Có ghi "takes:", có cột "instructor". Nhưng tiêu đề cột "instructor" mâu thuẫn với dòng "takes: 20,8". |
| Mới 3: lec12-s03-01, ghi 2 khối khi có đệm | **Đã làm** | Đúng như đề xuất. |
| Mới 4: lec12-s03-07, lời giải Katz bỏ bước luật dừng | **Làm một phần** | Hình có "luật dừng: không"; lời giải ở cột chữ vẫn chỉ ghi "2 < 3". |
| Mới 5: lec12-s03-09, "β ≤ g" là nhờ nhân đôi trước | **Chưa làm** | |

**Tổng:** trong 19 mục, 2 đã làm, 1 làm phần lớn, 10 làm một phần, 6 chưa làm. Vòng này chỉ đóng thêm được "Mới 3" và làm một phần "Mới 2" và "Mới 4".

---

## Vấn đề mới phát hiện ở vòng này

1. **lec12-s03-00b, tiêu đề cột "instructor".** Cột này có cả số của bảng giảng viên (76766, 10101, mod 16) lẫn số của takes (20,8). Nên đổi tiêu đề thành "Ví dụ", và ghi rõ bảng ở đầu từng ô: "giảng viên: 76766 → thùng 0", "takes: 20,8 < 25".
2. **lec12-s03-06, dải bit.** Ảnh cuối còn giữ khung đậm của mọi lượt: bit 1 của Physics từ khung đầu, bit 2 từ lượt Einstein, bit 3 từ lượt Gold. Tác giả đã xóa khung cũ ở lượt Kim (lec12-s03-07); nên làm giống vậy ở lec12-s03-06 và ở lượt Katz.
3. **lec12-s03-02, nhãn "băm lại: đọc, ghi tệp".** Nhãn treo cạnh "mod 8", không có chữ "nếu đổi số thùng". Nên chuyển nhãn này xuống cạnh chuỗi 9 khối, như mắt xích dẫn sang lec12-s03-03.
4. **lec12-s03-08, phần bị lược.** Mã giả có dòng "chuỗi tràn của j cũng chia theo bit β", nhưng mã Python lược mất dòng này cùng hai lần ghi, chỉ để lại "…". Phần lược chính là chỗ dễ sai khi cài đặt.
5. **lec12-s03-10, bộ nhớ trong trường hợp xấu nhất.** Bảng không nói chuyện gì xảy ra khi khóa lệch. Nếu hai khóa khác nhau có chung 20 bit đầu của h, thì g phải tăng tới ít nhất 21, tức bảng có khoảng 2 triệu mục, dù tệp chỉ có vài trăm thùng. Ô "NHÂN-ĐÔI-BẢNG: 0 khối" cũng chỉ đúng khi bảng địa chỉ nằm trong bộ nhớ.

---

## Đối chiếu trình tự NT-DSFA-14

Có hai cách hiểu vai trò của băm tĩnh:
- Băm tĩnh là thuật toán phụ, đi vòng rút gọn ở lec12-s03-01 và lec12-s03-02.
- Hoặc băm mở rộng là "cải tiến" của băm tĩnh.

Theo cách hiểu thứ hai, bước cầu nối "chuỗi 9 khối → muốn đổi số thùng → phải dời 7/12 bản ghi → chỉ tách thùng đầy" đang rải ở ba trang (lec12-s03-00b, cuối lec12-s03-02, lec12-s03-03) thay vì đứng thành một bước rõ ràng.

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00b | Thiếu "Đầu ra". Thiếu câu trả lời cho "băm cần cho gì khi B+-Tree có đệm đã đạt 8,2 ms". "≤ 10 ms" là yêu cầu, không phải đầu vào. |
| Ví dụ bài toán | nhãn "76766: thùng 0" | **Mỏng.** lec12-s03-02 lại tra 22222, không tra 76766. |
| Ứng dụng thực tế | — | **Thiếu.** lec12-s01-10 chỉ có một dòng "băm: tìm ID = 76766". |
| Tính chất (có chứng minh) | lec12-s03-00b | **Sai chỗ:** đứng trước ý tưởng và định nghĩa h. Không có lập luận nào. |
| Ý tưởng | lec12-s03-01, lec12-s03-03 | Ổn. lec12-s03-03 chưa hiện dần. |
| Mã giả, hàm con có tên | lec12-s03-01, -04, -05 | Tốt. CHÈN-BĂM-TĨNH thiếu bước ghi. lec12-s03-04 dùng trạng thái của thao tác chèn trước khi dạy chèn. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-02, -06, -07 | Đúng vị trí, hình hiện dần. **Lệch:** cột chữ của lec12-s03-07 không theo kịp hình. Chưa có ca tách hai lần. lec12-s03-00b và lec12-s03-03 không hiện dần. |
| Cài đặt | lec12-s03-08 | Chỉ có mã, không có "điểm cần lưu ý". Phần khó nhất bị lược. |
| Bất biến và cách giữ | lec12-s03-09 | Chỉ có từ khóa. Lời hứa "chứng minh bất biến" ở lec12-s01-03 chưa được thực hiện. |
| Thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | lec12-s03-02 (tĩnh), lec12-s03-10 (mở rộng) | Băm mở rộng chưa tách ba trường hợp, chưa có bộ nhớ xấu nhất. Phép tính truy vấn khoảng dùng số liệu băm tĩnh. |
| Cải tiến | lec12-s03-03 | Động cơ bị rải ra ba trang (xem trên). |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. Câu "bỏ NHÂN-ĐÔI-BẢNG" kiểm đúng bất biến. |

---

## Đề xuất theo trang

### Ưu tiên 1: những chỗ sinh viên chưa kể lại được

**(1) lec12-s03-00b: tách trang Bài toán và trang Tính chất.**
- **Trang Bài toán** chỉ giữ đầu vào, đầu ra ("các bản ghi có A = v") và hình ba làn. Thêm hai dòng, mỗi dòng hiện ở một lượt bấm:
  - "B+-Tree đạt 8,2 ms phải giữ ≤ 111 nút trong ở bộ đệm. Băm chỉ cần 1 lần đọc và một bảng địa chỉ cỡ 512 mục."
  - "Giá phải trả: mất thứ tự khóa."

  Dưới làn băm ghi "nếu bảng địa chỉ trong bộ nhớ, không tràn".
- **Trang Tính chất** đặt ngay sau lec12-s03-02. Cột ví dụ ghi rõ bảng ở từng ô. Mỗi dòng hiện một lượt bấm, có thêm cột "vì sao":
  - (T1) 76766: tổng chữ số 32, 32 mod 8 = 0, nên đọc 1 khối.
  - (T2) Nếu băm đều: takes trung bình 20,8 < 25 bản ghi một thùng; hình 12/8 = 1,5 < 2.
  - (T3) 10101, 12121, 15151 nằm liền nhau trong khối 1 của mạch 1, nhưng vào thùng 3, 7, 5.
  - (T4) Thêm một hàng dưới tám thùng, ghi thùng mới khi đổi sang mod 16. Năm mã đứng yên tô xanh (76766, 10101, 33456, 83821, 12121), bảy mã phải dời tô cam. Nhãn: "7/12 dời → đọc, ghi lại gần cả tệp".

**(2) lec12-s03-07: viết cột chữ theo lượt bấm.**
- "⟨bấm 4⟩ Brandt (Comp. Sci.): thùng 111 đầy; Srinivasan, Katz, Brandt trùng cả 32 bit, luật dừng chạy, nối tràn."
- "⟨bấm 5⟩ Câu hỏi: Kim (Elec. Eng., 0100) vào thùng [Mozart, Crick] đã đầy. Tách theo bit 2 thì ai đi đâu?"
- "⟨bấm 6⟩ Lời giải: Mozart 0**0**11 và Crick 0**0**10 ở lại; thùng mới rỗng; thử lại, Kim vào thùng của mục 010."

Thêm vào hình một lớp vẽ thùng mới *rỗng* trước khi Kim vào. Sửa lời giải Katz thành "đầy; Srinivasan, El Said khác khoa, luật dừng không chạy; g_j = 2 < 3, chỉ tách". Đổi "mã 1111" thành "h(Comp. Sci.) = 1111…".

**(3) Ca tách hai lần** (cuối lec12-s03-07, hoặc một trang riêng). Từ trạng thái cuối, chèn thêm một giảng viên khoa Biology (0010):
- *Vòng 1:* thùng [Mozart, Crick] có g_j = 2 < 3, nên chỉ tách theo bit 3. Mozart 00**1**1 và Crick 00**1**0 đều có bit 3 = 1, nên cả hai sang thùng mới. Thùng của mục 000 rỗng.
- *Vòng 2:* thử lại, lại gặp thùng đầy. Lần này g_j = 3 = g, nên nhân đôi bảng lên g = 4, rồi tách theo bit 4: Crick ở lại mục 0010, Mozart sang mục 0011.
- *Vòng 3:* bản ghi mới vào thùng [Crick].

Vẽ ô "g_j: 2 → 3 → 4" cạnh thùng. Đây là ví dụ duy nhất cho thấy vòng "lặp" chạy nhiều lần, và câu "Dừng: mỗi lần thử lại tăng g_j" ở lec12-s03-09 có chỗ để đối chiếu.

**(4) lec12-s03-04: viết (I3) thành câu.**
"(I3): mọi bản ghi của thùng j có g_j bit đầu bằng tiền tố của j." Ví dụ: Wu (Finance **10**10), Einstein (Physics **10**01). Trên dải bit ghi thêm "4 bit đầu của h(v) 32 bit".

**(5) Hình "nửa sau ⇔ bit β = 1"** (đặt ở lec12-s03-05 hoặc lec12-s03-09), dùng lại lần tách của Kim:
- Bốn mục 000, 001, 010, 011, tô riêng chữ số thứ hai: 0 ở hai mục trên, 1 ở hai mục dưới.
- Bên phải: Mozart 0**0**11, Crick 0**0**10 ở lại; Kim 0**1**00 đi theo nửa sau.
- Chú thích: "các mục trỏ tới j liền nhau và có chung g_j bit đầu; nửa sau chính là những mục có bit β = 1, nên (I3) giữ".

### Ưu tiên 2: bù các bước còn thiếu trong trình tự

**(6) Ứng dụng thực tế.** Thêm một khung, mỗi dòng ghi một ứng dụng kèm lý do nó chỉ cần tra điểm: chỉ mục băm trong hệ CSDL, bảng băm trong phép nối băm, kho khóa–giá trị. Tác giả tự chọn hệ cụ thể và kiểm lại nguồn.

**(7) lec12-s03-09: biến mỗi ô thành một câu lập luận.**
- (I1)/TÁCH-THÙNG: "nếu g_j = g thì đã nhân đôi trước, nên β = g_j + 1 ≤ g".
- (I2)/NHÂN-ĐÔI-BẢNG: "số mục của mỗi thùng nhân đôi, khớp với g + 1". Dãy 1, 2, 4 của Mozart đứng ngay cạnh làm minh họa.
- (I2)/TÁCH-THÙNG: "2^{g−g_j} mục liền nhau chia thành hai nửa liền nhau".
- (I3)/TÁCH-THÙNG: dẫn sang hình ở đề xuất (5).

**(8) lec12-s03-10: sắp lại bảng chi phí.**
- Các cột: Bước | Khối, tốt nhất | Khối, xấu nhất | Bộ nhớ.
- Chèn xấu nhất: (32 − g_j) × (1 đọc + 2 ghi) + 1 ghi.
- Thêm dòng bộ nhớ xấu nhất: khóa lệch làm bảng phình tới 2^g mục (xem vấn đề mới 5).
- Thêm kích thước bảng của takes: khoảng 480 thùng, nên g ≥ 9, bảng ≥ 512 mục.
- Truy vấn khoảng tách thành hai dòng: băm tĩnh đọc 480 thùng liền, 52 ms; băm mở rộng có thùng rời nhau, khoảng 480 × 4,1 ≈ 2 s. Nếu sửa trang này thì lec12-s06-01 phải sửa theo.

**(9) Sửa nhỏ trên lec12-s03-01 và lec12-s03-08.**
- lec12-s03-01: thêm bước "ghi khối" vào CHÈN-BĂM-TĨNH.
- lec12-s03-08: định nghĩa `T.so_bit = 32`. Thay "…" bằng phần chia chuỗi tràn và hai lần ghi. Thêm khung "lưu ý": `index(j)` chỉ đúng nhờ (I2); bit đếm từ 1 nên chỉ số là `beta − 1`.

### Ưu tiên 3: tăng tính trực quan

**(10) lec12-s03-02.**
- Tra 76766 thay cho 22222, ghi "= 4,1 ms". Tìm 98345 ghi thêm "= 8,2 ms".
- Cạnh công thức n_B ghi "hình: 12/2 · 1,2 = 7,2 → 8 thùng".
- Tách chuỗi 9 khối ra một khung riêng, ghi "takes × 10: một trong 480 thùng; 100 000/480 ≈ 208,3". Cạnh số 6 ghi "B+-Tree: h_i + 1".

**(11) lec12-s03-03.** Hiện ba khung theo ba lượt bấm. Chú thích "400 = số khối của takes". Thêm một dòng giải thích vì sao dùng bit đầu: các mục của cùng một thùng nằm liền nhau trong bảng.

**(12) lec12-s03-05.** Vẽ sơ đồ quyết định bốn nhánh: chèn thẳng / nối tràn / nhân đôi rồi tách / chỉ tách. Thêm mũi tên "thử lại" quay về đầu sơ đồ. Dùng màu giống các thẻ ở lec12-s03-07, và gắn cùng loại thẻ cho Einstein, El Said, Gold ở lec12-s03-06.

---

## Điểm mạnh nên giữ

- Hình ba làn có vạch 10 ms ở lec12-s03-00b nối thẳng với hình đã quen từ mạch 2.
- Dòng mới ở lec12-s03-01 (1 khối, thay vì 5 hoặc 2) giờ khớp với hình ở trang trước.
- Số liệu đều đúng. Mình kiểm lại: đúng 7 trong 12 mã đổi thùng khi chuyển sang mod 16; 25/1,2 = 20,8; Kim cho ra "8 mục, 6 thùng".
- lec12-s03-06 và lec12-s03-07 là phần mạnh nhất của mạch: dải giá trị băm dùng xuyên suốt, mỗi thùng ghi g_j và số mục, có câu hỏi dự đoán, có thẻ "chỉ tách" và "nối tràn". Riêng ca Kim đọc được trọn từ hình.
- Câu "bỏ NHÂN-ĐÔI-BẢNG thì bất biến nào hỏng" ở lec12-s03-11 kiểm đúng chỗ.

## Chấm điểm

Vòng này chỉ sửa ở lec12-s03-01 và một phần lec12-s03-00b, nên điểm giữ như lần trước.

- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa lên 9 được. Mục Kể lại còn ba chỗ "không rút ra được": vì sao cần băm khi B+-Tree có đệm đã đạt mục tiêu; vòng thử lại chạy nhiều lần; vì sao nửa sau khớp với bit β = 1.
- "Liên kết ví dụ–toán" chưa lên 9 được. Các số ở lec12-s03-00b xuất hiện trước định nghĩa, và 208,3 cùng "480 thùng liền" vẫn chưa có chú thích.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 8 |
