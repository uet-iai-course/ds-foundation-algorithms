# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9` cộng thay đổi chưa commit; 12 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 6,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa (vòng 4): Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

**Tóm tắt.** Vòng này chỉ sửa ở ba trang: lec12-s03-00, lec12-s03-02 và lec12-s03-07. Cả 14 đề xuất của vòng trước đều chưa xong: 4 đề xuất làm một phần, 10 đề xuất chưa làm. Ba thay đổi có ích nhất:

- Phụ đề lec12-s03-00 ghi thêm thời gian (20,5 ms; 4,1 ms).
- Nhãn trên lec12-s03-02 đổi thành "băm lại: đọc, ghi tệp", không còn số 400 lạc chỗ.
- lec12-s03-07 có nhãn "tách lệch: thùng rỗng / thử lại" cho Kim, và có thẻ màu "chỉ tách", "nối tràn" trên các ô khóa đang chờ.

Phần "bù trình tự" vẫn chưa được làm: chưa có trang bài toán và vai trò, chưa có trang tính chất, chưa có mã giả tra cứu cho băm mở rộng, bảng chi phí chưa tách các trường hợp. Lượt đọc này còn tìm ra ba điều mới:

- Mã Python ở lec12-s03-08 chép bản ghi sang thùng mới mà không xóa ở thùng cũ.
- Kim không phải ca khiến vòng "lặp" chạy hai lần tách. Bài chưa có ví dụ nào như vậy, dù ví dụ đó dựng được ngay từ trạng thái cuối của lec12-s03-07.
- Dù có đổi mod 8 → mod 16, các mã trùng tổng chữ số vẫn rơi chung thùng.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 12 trang, cộng những gì đã học ở mạch 1–2: t_S = 4 ms, t_T = 0,1 ms, một lần đọc rời mất 4,1 ms; takes có 400 khối, f_r = 25; mục tiêu 10 ms; B+-Tree đọc 5 khối = 20,5 ms, có đệm còn 2 khối = 8,2 ms; định lý h_i ≤ ⌈log_{⌈n/2⌉} N⌉.)*

### 1. Ý đồ của phần này

Để tra một khóa, B+-Tree phải đọc 5 khối (20,5 ms). Băm tính thẳng ra thùng chứa khóa, nên chỉ đọc 1 khối (4,1 ms), đổi lại mất thứ tự khóa. Băm tĩnh có số thùng cố định, nên khi tệp lớn lên gấp 10 lần thì mỗi thùng kéo theo một chuỗi tràn 9 khối, thua B+-Tree. Muốn thêm thùng thì phải băm lại, tức là đọc và ghi cả tệp.

Băm mở rộng giữ nguyên hàm băm. Thùng nào đầy thì xét thêm một bit để chia đôi riêng thùng đó, tốn 1 lần đọc và 2 lần ghi. Mạch đi từ băm tĩnh sang băm mở rộng, kiểm tính đúng, tính chi phí, rồi kết luận: tra điểm dùng băm, truy vấn khoảng dùng B+-Tree.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00:** mạch 2 đã kết luận B+-Tree có đệm chỉ mất 8,2 ms, dưới mục tiêu 10 ms. Phụ đề mới so băm (4,1 ms) với bản B+-Tree *không đệm* (20,5 ms). Sinh viên không biết băm còn giải quyết điều gì mà B+-Tree có đệm chưa làm được: nhanh gấp đôi, hay không cần giữ ba mức trên của cây trong bộ đệm? Trong khi đó lec12-s06-01 lại đặt hai con số "4,1; 8,2" cạnh nhau.
- **lec12-s03-10:** 4,1 ms đúng khi bảng địa chỉ nằm trong bộ nhớ. Nhưng với takes, bảng có bao nhiêu mục và có vừa bộ nhớ không thì trang không nói.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02)**
- *Ý tưởng:* hàm băm biến khóa thành số thùng, nên đọc thẳng thùng đó mà không phải đi qua các mức cây.
- *Từng bước:*
  - Tra: tính số thùng, đọc thùng, lần lượt đọc các thùng tràn nối sau, lấy mọi bản ghi đúng khóa.
  - Chèn: tính số thùng, đi tới khối cuối của chuỗi. Còn chỗ thì đặt bản ghi vào, hết chỗ thì nối thêm một thùng tràn.
- *Vì sao giải được:* tìm 22222 chỉ đọc 1 khối. Tìm 98345 phải đọc 2 khối, vì thùng 5 bị lệch nên phải nối tràn.
- *Khác B+-Tree:* không có các mức nút trong.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-02:** nhãn "băm lại: đọc, ghi tệp" đứng cạnh "mod 8". Nhãn này đã đúng, nhưng sinh viên không thấy *vì sao* đổi số thùng thì phải dời gần hết bản ghi. Trang không có hàng mod 16 nào để nhìn ra điều đó.
  - **lec12-s03-02:** dòng "100 000 bản ghi" đặt trên một chuỗi 9 khối, ngay dưới tám thùng, nên dễ hiểu là một thùng *của hình này*. Trang không ghi đây là một trong 480 thùng của takes, và 208,3 = 100 000/480.
  - **lec12-s03-02:** con số kỳ vọng f_r/(1+d) chỉ đúng khi giả sử hàm băm rải đều, nhưng giả thiết "băm đều" không xuất hiện. Trong khi đó lec12-s06-02 lại dùng nó như điều đã học.
  - **lec12-s03-02:** trang không nói "xấu nhất một chuỗi" là chuỗi dài bao nhiêu. Nếu mọi khóa rơi vào một thùng thì chuỗi dài 400 khối, chậm hơn cả quét.
  - **lec12-s03-02:** trang không nói vì sao hình có 8 thùng. Lấy 12 bản ghi chia 2 bản ghi mỗi thùng, nhân 1,2 thì được 7,2, làm tròn lên 8. Công thức có đủ để giải thích, nhưng không được áp vào hình.
  - **lec12-s03-01:** CHÈN-BĂM-TĨNH không có bước ghi khối.
  - **lec12-s03-02 → lec12-s03-10:** việc băm làm các mã liền nhau rơi vào những thùng xa nhau (10101, 12121, 15151 vào thùng 3, 7, 5) thấy được ngay trên hình này. Nhưng phải tới trang chi phí điều này mới được nói ra.

**Băm mở rộng: ý tưởng (lec12-s03-03)**
- *Ý tưởng:* giá trị băm cố định ("h không đổi"), chỉ thay đổi số bit đầu được dùng. Thùng nào đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- *Hình:* với g = 0, một thùng chứa [Srinivasan, Wu]. Mozart tới thì thùng đầy. Lên g = 1: khoa có bit đầu 0 vào một thùng, bit đầu 1 vào thùng kia.
- *Khác băm tĩnh:* không đổi hàm băm, nên không phải dời cả tệp, chỉ dời các bản ghi của một thùng.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-03: số 400 trong "2·400" là số khối của takes, không thuộc hình đang vẽ (12 giảng viên).
  - lec12-s03-03: vì sao lấy bit *đầu* mà không lấy bit cuối.
  - lec12-s03-03: vì sao đổi khóa sang dept_name, và việc khóa có thể trùng giá trị sẽ dẫn tới luật dừng ở sau.
  - lec12-s03-03: dải chỉ in 4 bit, còn mã giả nói 32 bit.
  - lec12-s03-03: ba khung hiện cùng lúc, không theo lượt bấm.

**TRA-BẢNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của giá trị băm làm số mục, theo con trỏ của mục tới thùng. Ví dụ tra Wu: Finance bắt đầu bằng "10", nên vào mục 10, tới thùng [Wu, Einstein].
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-04: "(I3) đúng tiền tố" vẫn chỉ là một nhãn. Sinh viên phải tự đoán từ các chữ "tiền tố 0 / 10 / 11" rằng nghĩa của nó là "mọi bản ghi trong thùng j có g_j bit đầu bằng tiền tố của j".
  - lec12-s03-04: không có mã giả tra cứu đầy đủ (đọc thùng, đi theo chuỗi tràn, xuất bản ghi). Dòng "tra cứu" ở lec12-s03-10 không ứng với hàm nào.
  - lec12-s03-04: trạng thái mẫu ghi "sau khi chèn Einstein", nhưng thao tác chèn phải hai trang sau mới dạy.

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Nếu thùng đầy và mọi bản ghi trùng hẳn giá trị băm với khóa mới thì nối thùng tràn, dừng.
  4. Nếu chỉ một mục trỏ tới thùng thì nhân đôi bảng trước.
  5. Tách thùng, rồi quay lại bước 1.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục, cả hai cùng trỏ thùng cũ; g tăng 1. Không đọc hay ghi đĩa.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục đang trỏ tới thùng cũ chuyển sang trỏ thùng mới. Bản ghi có bit β = 1 sang thùng mới. Cả hai thùng tăng độ sâu cục bộ lên 1.
- *Ví dụ:*
  - Einstein: nhân đôi, tách theo bit 2.
  - El Said: chèn thẳng.
  - Gold: Wu khác khoa nên không dừng; nhân đôi, tách theo bit 3.
  - Katz: chỉ tách, vì 2 < 3. Trang có câu hỏi dự đoán trước lời giải.
  - Brandt: thẻ "nối tràn", vì cùng giá trị băm, bit nào cũng trùng.
  - Kim: thẻ "chỉ tách", nhãn "tách lệch: thùng rỗng / thử lại".
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-07 (Kim):** nhãn mới cho biết *có* chuyện tách lệch và thử lại, nhưng không nói *vì sao* thùng mới rỗng. Mozart (0 **0**11) và Crick (0 **0**10) đều có bit 2 = 0 nên ở lại thùng cũ. Kim (0 **1**00) vào thùng mới ở lượt thử lại. Trên dải, bit 2 của ba khoa có viền đậm, nhưng ở trạng thái cuối các viền đậm của mọi lớp dồn lại nên không đọc ra được.
  - **lec12-s03-07:** cột chữ dừng ở "Chèn Brandt." Không có dòng nào về Kim, không có lời giải cho Brandt, và không có câu hỏi dự đoán cho Kim, dù đây là ca thú vị nhất.
  - **lec12-s03-07:** chữ vẫn ghi "Chèn Katz, mã 1111". Chữ "mã" dễ lẫn với mã giảng viên ở băm tĩnh. Ngoài ra Califieri, Singh, Crick chỉ có tên màu xám, không ghi khoa, nên không kiểm được vì sao Singh nằm với Wu và Crick nằm với Mozart.
  - **lec12-s03-07:** nhãn "chèn thẳng" đặt cạnh riêng thùng [Mozart, Crick], ngay trên thùng của Kim. Sinh viên dễ đọc thành "Kim chèn thẳng".
  - **lec12-s03-06, lec12-s03-07:** vì sao vòng "lặp" cần thiết. Trong mọi lần tách ở bài, khóa mới đều vào được ngay ở lượt thử lại đầu tiên, kể cả Kim. Chưa có ví dụ nào cho thấy lượt thử lại rơi lại vào một thùng vẫn đầy, buộc phải tách lần nữa.
  - **lec12-s03-05, lec12-s03-09:** vì sao "nửa sau các mục trỏ tới thùng mới" khớp đúng với "bản ghi có bit β = 1 sang thùng mới". Đây là cốt lõi của (I3).

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-02 | (1+c)(t_S+t_T) | đọc 1 thùng chính và c thùng tràn, mỗi thùng một lần đọc rời | không quy ra ms cho hai ví dụ trên hình (22222: 4,1 ms; 98345: 8,2 ms) |
| lec12-s03-02 | n_B=(n_r/f_r)(1+d)=400·1,2=480 | số khối khi xếp đầy, cộng 20% dự phòng | không áp vào hình (12/2·1,2 = 7,2 → 8 thùng) |
| lec12-s03-02 | n_r/n_B≈20,8<25; kỳ vọng f_r/(1+d) | trung bình mỗi thùng chưa đầy, nên thường không tràn | thiếu giả thiết "băm đều" |
| lec12-s03-02 | ⌈208,3/25⌉=9>6 (h_i≤5) | tệp tăng 10 lần thì chuỗi dài 9 khối, thua B+-Tree 6 khối; sinh viên tự suy ra h_i ≤ 5 từ định lý ở lec12-s02-15 | trang không ghi 208,3 = 100 000/480 ("vẫn 480 thùng"); số 6 không có chữ "B+-Tree" đi kèm |
| lec12-s03-03 | 2·400=800 ≫ 1+2=3 | băm lại đọc và ghi mọi khối; tách thì 1 đọc, 2 ghi | 400 là số khối của takes; vì sao đổi số thùng buộc phải dời phần lớn bản ghi |
| lec12-s03-04 | 2^g mục; 2 = 2^{2−1} | bảng 4 mục; thùng Mozart chiếm 2 mục liền nhau | — |
| lec12-s03-05 | 2^{g−g_j}=1: nhân đôi trước; >1: tách ngay | số mục trỏ tới thùng quyết định có phải nhân đôi hay không | — |
| lec12-s03-09 | 2^{1−1}, 2^{2−1}, 2^{3−1} | số mục trỏ thùng Mozart qua ba khung | không nói đây là lập luận giữ (I2) khi nhân đôi |
| lec12-s03-09 | Dừng: g_j tăng, g_j ≤ 32 | mỗi lần thử lại, thùng chứa v sâu thêm 1 bit | — |
| lec12-s03-10 | ≤ 32−g_j lần × (1 đọc, 2 ghi); 2^{g+1} mục | chi phí mỗi lần thử lại; bảng nhân đôi trong bộ nhớ | không cộng ra tổng xấu nhất; "băm lại ≤ f_r bản ghi" là việc tính toán mà lại nằm ở cột "Bộ nhớ" |
| lec12-s03-10 | 4+480·0,1=52>44 ms | đọc liền mọi thùng còn chậm hơn quét | "480 thùng liền" là của băm *tĩnh*, trong khi tiêu đề nói băm *mở rộng*: thùng tạo dần, không nằm liền nhau |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (1) lec12-s03-07: biến Kim thành ca "thử lại" có chữ | **Làm một phần** | Có nhãn "tách lệch: thùng rỗng / thử lại", thẻ "chỉ tách" và viền đậm bit 2 trên dải: đúng hướng. Còn thiếu: dòng chữ cho Kim, lời giải Brandt, câu hỏi dự đoán cho Kim, tách lớp 5a/5b (thùng rỗng rồi mũi tên thử lại). Chưa đổi "mã 1111", chưa ghi khoa cho Califieri, Singh, Crick, viền đậm vẫn dồn lại ở trạng thái cuối. |
| (2) Hình "nửa sau ⇔ bit β = 1" | **Chưa làm** | |
| (3) lec12-s03-02: thay "2·400" bằng phép thử mod 16 | **Làm một phần** | Nhãn mới "băm lại: đọc, ghi tệp" bỏ được số 400 lạc chỗ. Chưa có hàng mod 16, chưa đổi ví dụ sang 76766, chưa ghi "băm đều", chưa chú thích chuỗi 9 khối. |
| (4) Khép vòng mục tiêu 10 ms | **Làm một phần** | Phụ đề lec12-s03-00 có thêm 20,5 ms và 4,1 ms. Vẫn chưa có 8,2 ms và vạch 10 ms, chưa có kích thước bảng của takes. |
| (5) lec12-s03-04: viết (I3) thành câu, ghi "4 bit đầu của 32" | **Chưa làm** | |
| (6) Trang "Bài toán và vai trò" | **Chưa làm** | |
| (7) Trang "Tính chất của băm" | **Chưa làm** | |
| (8) Mã giả TRA-MỞ-RỘNG | **Chưa làm** | |
| (9) Bảng chi phí: tốt nhất/xấu nhất, tách băm tĩnh/mở rộng | **Chưa làm** | |
| (10) lec12-s03-03 hiện dần, chú thích 400, bit đầu | **Chưa làm** | |
| (11) Sơ đồ quyết định bốn nhánh, mã màu từng lần chèn | **Làm một phần nhỏ** | Thẻ "chỉ tách"/"nối tràn" ở lec12-s03-07 là một phần mã màu. Chưa có sơ đồ ở lec12-s03-05. lec12-s03-06 dùng nhãn kiểu khác. Chưa có thẻ "nhân đôi + tách". |
| (12) lec12-s03-09: mỗi ô thành một mệnh đề | **Chưa làm** | |
| (13) lec12-s03-08: định nghĩa biến | **Chưa làm** | Lượt đọc này còn tìm ra một lỗi mới trong mã (xem Ưu tiên 1, mục 4). |
| (14) "Ghi khối" trong CHÈN-BĂM-TĨNH | **Chưa làm** | Sửa chỉ mất một dòng. |

Tóm lại: 0 đề xuất làm xong, 4 làm một phần, 10 chưa làm. Phần đã làm đều là sửa nhãn, chưa thêm trang hay hình mới nào.

---

## Đối chiếu trình tự NT-DSFA-14

Khung chung hợp lý. Băm tĩnh là thuật toán phụ, đi vòng rút gọn (lec12-s03-01, s03-02). Băm mở rộng là cải tiến, đi đủ vòng (lec12-s03-03 → s03-10). Các chỗ lệch:

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00 (một câu) | **Thiếu.** Bài toán chung đã nêu ở lec12-s01-06, nhưng mạch này không nhắc lại đầu vào (A = v, tệp nhận thêm bản ghi), mục tiêu 10 ms và mốc 8,2 ms. |
| Ví dụ bài toán | — | **Thiếu.** lec12-s01-07/08 và lec12-s01-10 đã hứa "băm: tìm ID = 76766". lec12-s03-02 lại tra 22222 và 98345. |
| Ứng dụng thực tế | — | **Thiếu hoàn toàn** trong mạch. lec12-s01-10 chỉ có một dòng. |
| Tính chất (có chứng minh) | rải ở lec12-s03-02, s03-03, s03-10 | **Lệch:** không có trang riêng, không có lập luận. Tính chất "phá thứ tự" bị đẩy xuống phần chi phí. |
| Ý tưởng | lec12-s03-01, s03-03 | Ổn, nhưng lec12-s03-03 không hiện dần. Phép so chi phí 800 ≫ 3 đứng ngay trên trang ý tưởng, trước cả mã giả. Có thể chấp nhận như lời dẫn động cơ, nhưng nên ghi rõ là ước lượng. |
| Mã giả, hàm con có tên | lec12-s03-01, s03-04, s03-05 | Tốt (hàm con, gọi lại, luật dừng). **Thiếu** mã giả tra cứu của băm mở rộng; CHÈN-BĂM-TĨNH thiếu bước ghi. lec12-s03-04 dùng trạng thái "sau khi chèn Einstein" trước khi dạy thao tác chèn. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-02, s03-04, s03-06, s03-07 | Đạt về vị trí. **Lệch:** lec12-s03-07 có chữ không theo kịp hình (Kim, Brandt). Chưa có ca hai lần tách nên vòng "lặp" chưa được minh họa. |
| Cài đặt | lec12-s03-08 | Quá cô đọng, có biến không định nghĩa, và có lỗi chép mà không chuyển bản ghi. Không có mục "điểm cần lưu ý". |
| Đánh giá: bất biến và cách giữ | lec12-s03-04 (định nghĩa), s03-09 | Vị trí đúng, nhưng "cách giữ" chỉ là từ khóa ("nhân đôi", "hai nửa", "bit β"). Mục tiêu học tập ở lec12-s01-03 hứa "chứng minh bất biến bảng địa chỉ thùng", và trang này chưa làm được điều đó. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất/xấu nhất/trung bình | lec12-s03-02 (tĩnh), s03-10 (mở rộng) | Băm mở rộng **không tách ba trường hợp**, không có bộ nhớ xấu nhất. Phép tính truy vấn khoảng dùng số liệu băm tĩnh dưới tiêu đề băm mở rộng. |
| Cải tiến | băm mở rộng | Đạt, nhưng cầu nối sang cải tiến ("tệp lớn: chuỗi 9 khối, băm lại") bị nhét vào dòng công thức cuối của trang ví dụ lec12-s03-02. |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. Câu "bỏ NHÂN-ĐÔI-BẢNG" kiểm đúng bất biến. |

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: chỗ sinh viên chưa kể lại được

**(1) lec12-s03-07: nói ra ca Kim, thêm ca "hai lần tách".**
- Cột chữ, theo lượt bấm:
  - "⟨bấm 4⟩ Brandt (Comp. Sci., h = 1 111…): thùng 111 đầy; Srinivasan, Katz, Brandt trùng cả 32 bit → luật dừng: có → nối thùng tràn."
  - "⟨bấm 5⟩ **Câu hỏi:** Kim (Elec. Eng., 0 100) vào thùng [Mozart, Crick] đã đầy. Tách theo bit 2 thì Mozart, Crick đi đâu?"
  - "⟨bấm 6⟩ **Lời giải:** Mozart 0 **0**11 và Crick 0 **0**10 có bit 2 = 0 nên ở lại; thùng mới rỗng (tách lệch). Thử lại: TRA-BẢNG(Kim) = 010 → thùng mới, còn chỗ."
- Hình: ở lớp 6, tắt các viền đậm của lớp trước. Chỉ để lại bit 2 của Biology, Music và Elec. Eng.; tô bit 0 màu xám, bit 1 màu cam. Thêm mũi tên cong từ ô Kim về mục 010, ghi "thử lại".
- Chuyển nhãn "chèn thẳng" thành một chú thích riêng dưới bảng: "chèn thẳng: Califieri (History, 110), Singh (Finance, 101), Crick (Biology, 001)". Đổi "Chèn Katz, mã 1111" thành "Chèn Katz (Comp. Sci., h = 1 111…)".
- **Ca hai lần tách** (bài tập cuối trang hoặc thêm vào lec12-s03-11): "Từ trạng thái cuối, chèn thêm một giảng viên Biology (0 010). CHÈN-MỞ-RỘNG chạy mấy vòng?" Lời giải:
  - *Vòng 1:* mục 001 trỏ [Mozart, Crick], thùng đầy, g_j = 2 < 3 nên chỉ tách theo bit 3. Mozart 0 0**1**1 và Crick 0 0**1**0 đều có bit 3 = 1, nên cả hai sang thùng mới, thùng cũ (000) rỗng.
  - *Vòng 2:* thử lại vào mục 001, lại gặp thùng đầy. Lần này g_j = 3 = g nên nhân đôi bảng (g = 4), rồi tách theo bit 4: Crick (bit 4 = 0) ở lại mục 0010, Mozart (bit 4 = 1) sang mục 0011.
  - *Vòng 3:* bản ghi mới vào thùng [Crick].

  Đây là ví dụ duy nhất cho thấy vì sao mã giả cần "lặp". Nó cũng minh họa luật dừng ở lec12-s03-09: g_j của thùng chứa khóa mới tăng 2 → 3 → 4.

**(2) lec12-s03-05 hoặc s03-09: hình "nửa sau ⇔ bit β = 1", dùng đúng lần tách Kim.**
- Bốn mục 000, 001, 010, 011 xếp dọc, chữ số thứ hai tô màu: hai mục trên có bit 2 = 0, hai mục dưới có bit 2 = 1.
- Bên phải: Mozart 0**0**11 và Crick 0**0**10 cùng màu "0" nên ở lại; Kim 0**1**00 màu "1" nên vào thùng mà nửa sau trỏ tới.
- Chú thích một dòng: "các mục liền nhau có chung tiền tố g_j bit; nửa sau là các mục có bit β = 1, khớp với các bản ghi chuyển sang z, nên (I3) giữ".

**(3) lec12-s03-02: cho thấy vì sao "băm lại" phải dời gần cả tệp.**
- Thêm một hàng dưới tám thùng: "mod 8 → mod 16", ghi số thùng mới dưới mỗi mã.
  - Mã đứng yên tô xanh: 76766, 10101, 33456, 83821, 12121.
  - Mã phải dời tô cam: 45565, 76543, 22222, 15151, 32343, 58583, 98345.
  - Nhãn: "7/12 mã dời chỗ → đọc, ghi lại gần cả tệp".
- Một nhận xét đáng thêm: với mod 16, 15151, 58583 và 98345 vẫn cùng vào thùng 13, vẫn tràn. Đổi số thùng không chữa được lệch do hàm băm kém. Đây là chỗ dẫn tự nhiên tới giả thiết "băm đều".
- Đổi ví dụ tra 22222 thành **76766**: thùng 0, 1 khối = 4,1 ms, đúng truy vấn đã hứa ở lec12-s01-10. Tìm 98345 ghi thêm "= 8,2 ms".
- Ghi "giả thiết: băm đều" cạnh "kỳ vọng f_r/(1+d)". Ghi "hình: 12/2·1,2 = 7,2 → 8 thùng" cạnh công thức n_B.
- Dưới chuỗi 9 khối ghi "một trong 480 thùng của takes; 100 000/480 ≈ 208,3 bản ghi". Cạnh số 6 ghi "B+-Tree: h_i + 1".

**(4) lec12-s03-08: sửa lỗi trong mã và định nghĩa biến.**
- Vòng `for r in B["ban_ghi"]` chỉ `append` bản ghi vào `Z` mà không xóa khỏi `B`. Bản ghi có bit β = 1 vì thế nằm ở cả hai thùng, trái với chú thích "chuyển". Nên viết thành hai danh sách: `giu, sang = [], []`, chia bản ghi theo bit, rồi gán `B["ban_ghi"] = giu; Z["ban_ghi"] = sang`.
- Định nghĩa `T.so_bit = 32`. Ghi rõ `T.bang` là danh sách số thùng nằm trong bộ nhớ.
- Ghi chú "điểm cần lưu ý": `T.bang.index(j)` chỉ đúng nhờ (I2), vì các mục trỏ tới j nằm liền nhau. Nên thay bằng phép tính `dau = (pi >> (g − g_j)) << (g − g_j)` để không phải dò cả bảng.
- `chuoi[beta − 1]`: bit β đếm từ 1, chuỗi đánh chỉ số từ 0. Nên giữ chú thích này.

**(5) lec12-s03-00 và lec12-s03-10: khép vòng mục tiêu 10 ms.**
- Phụ đề lec12-s03-00: "B+-Tree: 5 khối, 20,5 ms; có đệm: 2 khối, 8,2 ms. Băm: 1 khối, 4,1 ms nếu bảng địa chỉ nằm trong bộ nhớ, nhưng mất thứ tự khóa."
- lec12-s03-10: thêm một dòng số cho takes: khoảng 480 thùng nên g ≥ 9, bảng ≥ 512 con trỏ, cỡ vài KB, vừa bộ nhớ. Vẽ thanh thời gian ba làn (20,5 / 8,2 / 4,1) với vạch 10 ms, dùng lại kiểu hình ở lec12-s01-04b.

**(6) lec12-s03-04:** viết (I3) thành câu: "mọi bản ghi của thùng j có g_j bit đầu bằng tiền tố của j". Ví dụ bên cạnh: Wu (Finance **10**10) và Einstein (Physics **10**01) đều bắt đầu bằng 10. Trên dải ghi "4 bit đầu của h(v) 32 bit".

### Ưu tiên 2: bù trình tự

**(7) Thêm trang "Bài toán và vai trò" sau lec12-s03-00.**
- Đầu vào: takes 400 khối, nhận thêm bản ghi, truy vấn ID = 76766. Đầu ra: bản ghi thỏa. Mục tiêu ≤ 10 ms.
- Khung ứng dụng, mỗi dòng ghi "vì sao chỉ cần tra điểm": chỉ mục băm theo khóa trong hệ CSDL, bảng băm của phép nối băm, kho khóa–giá trị. Tác giả tự chọn hệ cụ thể và kiểm nguồn.

**(8) Trang "Tính chất của băm"** (nửa sau của lec12-s03-02 khi tách trang). Mỗi tính chất một dòng, lấy số từ hình 12 mã:
- (T1) Cùng khóa thì cùng thùng, nên tra chỉ đọc 1 khối.
- (T2) Nếu băm đều, mỗi thùng trung bình có n_r/n_B bản ghi: hình là 12/8 = 1,5 < 2; takes là 20,8 < 25.
- (T3) Băm phá thứ tự: 10101, 12121, 15151 vào thùng 3, 7, 5.
- (T4) Nếu n_B cố định thì chuỗi tràn dài lên theo n_r. Biểu đồ: trục ngang n_r từ 10 000 tới 100 000; đường băm tĩnh đi từ 1 lên 9 khối, đường B+-Tree từ 5 lên 6; đánh dấu giao điểm.
- (T5) Đổi số thùng thì phần lớn khóa phải dời (mod 8 → 16 dời 7/12 mã). Băm mở rộng chỉ dời ≤ f_r bản ghi.

**(9) lec12-s03-04: mã giả TRA-MỞ-RỘNG(v):** "j ← TRA-BẢNG(v); đọc thùng j; đi theo chuỗi tràn; xuất bản ghi có A = v".

**(10) lec12-s03-10: sắp lại bảng chi phí.**
- Các cột: Bước | Khối, tốt nhất | Khối, xấu nhất | Bộ nhớ.
  - Tra cứu: 1 / 1 + c.
  - Chèn: 1 đọc 1 ghi / (32 − g_j)·(1 đọc + 2 ghi) + 1 ghi.
  - NHÂN-ĐÔI-BẢNG: 0 khối, 2^{g+1} mục.
- Chuyển "băm lại ≤ f_r bản ghi" sang ghi chú "tính toán trong bộ nhớ".
- Thêm bộ nhớ xấu nhất: f_r + 1 khóa trùng k bit đầu (nhưng khác giá trị băm) buộc g ≥ k + 1. Ví dụ Biology ở đề xuất (1) cho thấy bảng nhân đôi chỉ vì một thùng.
- Truy vấn khoảng tách hai dòng:
  - băm tĩnh, 480 thùng liền: 4 + 48 = 52 ms;
  - băm mở rộng: thùng tạo dần, không liền nhau, mỗi thùng một lần định vị, cỡ 480 · 4,1 ≈ 2 s.
- Nếu sửa trang này thì lec12-s06-01 phải sửa theo, vì trang đó đang ghi "52 ms, 480 thùng liền" cạnh cột băm.

**(11) lec12-s03-09: biến bảng từ khóa thành lập luận ngắn** (thực hiện lời hứa "chứng minh" ở lec12-s01-03):
- NHÂN-ĐÔI-BẢNG/(I2): "mỗi mục thành hai mục liền nhau, nên số mục của mỗi thùng nhân đôi, khớp với g + 1".
- TÁCH-THÙNG/(I2): "2^{g−g_j} mục chia thành hai nửa liền nhau, mỗi nửa 2^{g−g_j−1} mục".
- TÁCH-THÙNG/(I3): dẫn tới hình ở đề xuất (2).
- Nếu cột "chèn, dừng" là ô gộp ba hàng thì kẻ rõ hơn. Hiện ô này chỉ có chữ "giữ" ở hàng (I1), sinh viên dễ hiểu là chỉ (I1) được giữ.

### Ưu tiên 3: tăng tính trực quan

**(12) lec12-s03-03:**
- Hiện ba khung theo ba lượt bấm.
- Chú thích "(2) 400 khối của takes".
- Thêm một dòng "lấy bit đầu: mục π tách thành π0, π1 nằm liền nhau → (I2)".
- Lưu ý khung thứ ba cũng là một lần tách lệch: Srinivasan và Wu đều có bit 1 = 1 nên cùng sang thùng mới. Có thể dùng chính nhận xét này làm lời báo trước cho ca Kim.

**(13) lec12-s03-05: sơ đồ quyết định bốn nhánh**, mỗi nhánh một màu:
- còn chỗ → chèn thẳng;
- trùng hết 32 bit → nối tràn;
- g_j = g → nhân đôi + tách;
- g_j < g → chỉ tách.

Thêm mũi tên "thử lại" từ hai nhánh tách quay về đầu sơ đồ. Thẻ "chỉ tách"/"nối tràn" ở lec12-s03-07 đã có, chỉ cần dùng cùng bảng màu. Gắn thêm thẻ "nhân đôi + tách" cho Einstein, Gold và thẻ "chèn thẳng" cho El Said ở lec12-s03-06.

**(14) lec12-s03-01:** thêm "ghi khối" vào CHÈN-BĂM-TĨNH cho khớp chi phí "1 đọc, 1 ghi".

---

## Điểm mạnh giữ lại

- lec12-s03-06 và lec12-s03-07 vẫn là điểm sáng. Cùng một dải giá trị băm xuyên suốt; mỗi thùng có nhãn số mục và g_j; có câu hỏi dự đoán trước lời giải. Thẻ màu "chỉ tách"/"nối tràn" là bước đầu tốt của việc mã màu các nhánh quyết định.
- Nhãn "tách lệch: thùng rỗng / thử lại" ở lec12-s03-07 dùng đúng thuật ngữ của lời giải bài 12.11 (lec12-s07-05).
- lec12-s03-04 là trang định nghĩa tốt: có trạng thái mẫu, ngoặc 2 = 2^{2−1}, tiền tố ghi cạnh từng thùng, tra Wu với π = 10 viền đậm.
- Phụ đề lec12-s03-00 đã có số ms. Nhãn "băm lại: đọc, ghi tệp" đúng nội dung.
- Mã giả có hàm con đặt tên, có gọi lại và luật dừng rõ. Màu ký hiệu nhất quán (g tím, g_j xanh lục). Mọi số liệu đều kiểm lại khớp: tổng chữ số mod 8, các lần tách theo bit, "8 mục, 6 thùng".

## Chấm điểm

Điểm giữ nguyên như vòng trước. Các sửa đổi đúng hướng nhưng nhỏ. Hai tiêu chí có ngưỡng vẫn chưa lên 9 được, vì mục Kể lại như sinh viên còn nhiều chỗ "không rút ra được từ trang chiếu": ca Kim chưa có lời, chưa có ca hai lần tách, (I3) chưa thành câu, mốc 10 ms và 8,2 ms chưa xuất hiện. Ý 3 cũng chưa kể lại được đầy đủ (208,3, giả thiết băm đều, 400 của takes, 480 thùng liền).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
