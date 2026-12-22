# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `b114f16` cộng thay đổi chưa commit; 12 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 6,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa: Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

**Tóm tắt.** Bản sửa đã giải quyết các chỗ khó hiểu nhỏ, nằm gọn trong một trang. Ba bất biến được giới thiệu ngay ở lec12-s03-04, kèm một trạng thái ổn định. Câu về chuỗi tràn đã rõ. Phép tính 2^{g−g_j} có nhãn g = 1, 2, 3. Trang tính đúng thêm hai câu "(I3) ⇒ TRA-BẢNG" và "Dừng". Phép so ">6 (h_i ≤ 5)" đã sửa đúng.

Phần cấu trúc gần như chưa đổi. Mạch vẫn thiếu trang bài toán, ứng dụng và tính chất. Mục tiêu 10 ms vẫn chưa được khép lại. lec12-s03-02 vẫn chở quá nhiều thứ trên một trang. Chưa có mã giả tra cứu đầy đủ cho băm mở rộng. Bảng chi phí chưa tách tốt nhất / xấu nhất. Kết luận ở lec12-s03-10 vẫn mơ hồ.

Bản này còn có thêm vài lỗi mới hoặc trước đây chưa ai nêu: tiêu đề lec12-s03-03 dùng sai thuật ngữ, câu "mọi khóa dời" ở lec12-s03-02 sai về nội dung, và một cột của bảng chi phí ghi sai loại số liệu.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 12 trang, cộng những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Ở mạch 2, B+-Tree tra một khóa phải đọc 5 khối. Mạch này hỏi: có cách nào tính thẳng ra khối chứa khóa để chỉ đọc 1 khối không? Băm tĩnh làm được. Nhưng số thùng của băm tĩnh cố định, nên khi tệp tăng 10 lần thì chuỗi tràn dài 9 khối, tệ hơn 6 khối của B+-Tree. Muốn đổi số thùng thì phải băm lại cả tệp, khoảng 800 lần đọc/ghi. Băm mở rộng giữ nguyên hàm băm, chỉ dùng thêm một bit để tách riêng thùng đầy (1 đọc, 2 ghi). Mạch kết thúc bằng tính đúng, chi phí, và việc băm thua quét ở truy vấn khoảng.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00, lec12-s03-10:** mục tiêu 10 ms (100 truy vấn/giây) không được nhắc lại. Con số "băm 1 khối = 4,1 ms" không được tính ra. Mạch 2 đã cho B+-Tree có đệm chỉ tốn 8,2 ms < 10 ms, nên sinh viên không biết băm hơn B+-Tree có đệm ở điểm nào.
- **lec12-s03-10:** câu "băm hợp chỉ mục trong bộ nhớ" vẫn mơ hồ. Sinh viên không biết nó nghĩa là "bảng địa chỉ để trong bộ nhớ" hay "chỉ nên dùng băm khi chỉ mục nằm trọn trong bộ nhớ". Nó cũng không khớp với kết luận ở lec12-s06-01 ("băm khi chỉ tra điểm").

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02)**
- *Ý tưởng:* hàm băm biến khóa thành số thùng, đọc thẳng thùng đó, không đi qua các mức cây.
- *Từng bước:*
  - Tra: tính thùng, đọc thùng, lần theo chuỗi thùng tràn, xuất bản ghi đúng khóa.
  - Chèn: tính thùng, đi tới khối cuối của chuỗi. Còn chỗ thì đặt vào, hết chỗ thì nối thêm một thùng tràn.
- *Vì sao giải được:* thùng không tràn thì đọc 1 khối (tìm 22222). Mỗi thùng tràn thêm 1 khối (tìm 98345 mất 2 khối).
- *Khác B+-Tree:* không có các mức nút. Thứ tự khóa bị phá: 10101, 12121, 15151 rơi vào các thùng 3, 7, 5. Nhưng điều này chỉ nói ở lec12-s03-10.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-02: trang không nêu giả thiết "băm đều". Không có nó thì "thùng chứa kỳ vọng f_r/(1+d)" không có nghĩa. Lec12-s06-02 lại ghi "giả thiết: băm đều" cho băm, như thể mạch 3 đã dạy.
  - lec12-s03-02: vì sao chọn d = 0,2. Vì sao hình có 8 thùng cho 12 bản ghi (12/2 · 1,2 = 7,2 → 8 không ghi ra).
  - lec12-s03-02: nhãn "đổi mod: mọi khóa dời" mâu thuẫn với chính hình. Thử mod 9: 10101 (tổng 3) vẫn ở thùng 3, 12121 (tổng 7) vẫn ở thùng 7. Sinh viên tự kiểm sẽ thấy nhãn sai.
  - lec12-s03-02: chuỗi "100 000 bản ghi, 9 khối" vẽ ngay dưới hình 8 thùng, nhưng không nói đây là một thùng của bảng 480 thùng không đổi. Con số 208,3 = 100 000/480 cũng không ghi ra.

**Băm mở rộng: ý tưởng (lec12-s03-03)**
- *Ý tưởng:* hàm băm 32 bit cố định. Bảng địa chỉ chỉ dùng g bit đầu. Thùng đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- *Hình:* g = 0, một thùng [Srinivasan, Wu]. Mozart tới thì thùng đầy. g = 1: bit đầu 0 về một thùng, bit đầu 1 về thùng kia.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-03: tiêu đề "**Thùng tràn** thì thêm một bit" dùng đúng thuật ngữ "thùng tràn" (overflow bucket) vừa định nghĩa ở lec12-s03-01. Sinh viên sẽ hiểu là "thùng tràn được thêm bit", trong khi ý đúng là *thùng đầy*.
  - lec12-s03-03: vì sao lấy bit **đầu** mà không lấy bit cuối.
  - lec12-s03-03: vì sao đổi khóa từ mã giảng viên sang dept_name.
  - lec12-s03-03: dải chỉ in 4 bit, còn mã giả nói h dài 32 bit. Trang không ghi "4 bit đầu của 32".
  - lec12-s03-03: số 400 trong 2 · 400 là số khối của takes, không phải của bảng giảng viên đang vẽ.

**TRA-BẢNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của giá trị băm làm số mục, theo con trỏ của mục tới thùng. Ví dụ tra Wu: Finance bắt đầu bằng 10, nên vào mục 10, tới thùng [Wu, Einstein].
- *Điều đã sửa tốt:* bảng có nhãn "trong bộ nhớ". Ba bất biến được ghi ngay cạnh hình, kèm "Mozart: tiền tố 0", "tiền tố 10", "tiền tố 11".
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-04: "(I3) đúng tiền tố" nghĩa chính xác là gì. Sinh viên phải tự đoán là "mọi bản ghi trong thùng có g_j bit đầu bằng tiền tố của thùng".
  - lec12-s03-04: (I2) "2^{g−g_j} mục liền" không có số minh họa trên hình. Thiếu ngoặc 00–01 kèm "2 = 2^{2−1}".
  - lec12-s03-04: Einstein đã nằm trong thùng, nhưng tới lec12-s03-06 mới "chèn Einstein" từ trạng thái g = 1. Sinh viên thấy thời gian bị đảo mà không có chú thích.
  - lec12-s03-04: mã giả tra cứu đầy đủ (đọc thùng, đi chuỗi tràn, xuất bản ghi). TRA-BẢNG chỉ trả về thùng.

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Đầy mà mọi bản ghi trùng hẳn giá trị băm (hoặc đã dùng hết 32 bit) thì nối thùng tràn, dừng.
  4. Nếu chỉ có một mục trỏ tới thùng (g_j = g) thì nhân đôi bảng trước.
  5. Tách thùng, rồi quay lại bước 1.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục, cùng trỏ thùng cũ. g tăng 1. Không đụng đĩa.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục trỏ tới thùng mới. Bản ghi (kể cả bản ghi trong chuỗi tràn) có bit β bằng 1 sang thùng mới. Độ sâu cục bộ của cả hai thùng tăng 1.
- *Ví dụ:*
  - Einstein: nhân đôi + tách theo bit 2.
  - El Said: chèn thẳng.
  - Gold: nhân đôi + tách theo bit 3.
  - Katz: tách không nhân đôi, vì 2 < 3.
  - Brandt: nối thùng tràn.
  - Có câu hỏi dự đoán trước lời giải.
- *Vì sao giải được:* chỉ một thùng bị chia, chèn tốn 1 đọc 2 ghi thay vì băm lại cả tệp.
- *Khác băm tĩnh:* số thùng tăng theo dữ liệu, nhiều mục có thể chung một thùng, có thêm bảng địa chỉ trong bộ nhớ.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-05, lec12-s03-09: vì sao "nửa sau các mục" ứng đúng với "bản ghi có bit β = 1". Mối nối này là cốt lõi của (I3) nhưng không có trên trang nào.
  - lec12-s03-06, lec12-s03-07: vòng "lặp" chưa bao giờ phải quay lại lần hai. Mọi lần chèn trong ví dụ đều xong sau một lần tách. Sinh viên không thấy vì sao mã giả cần "thử lại".
  - lec12-s03-07: Katz ghi là "mã 1111". Sinh viên dễ nhầm với mã giảng viên của băm tĩnh. Trang không nói Katz thuộc Comp. Sci.
  - lec12-s03-07: khoa của Brandt (Comp. Sci.), Califieri (History), Singh (Finance), Crick (Biology) không ghi. Vì vậy không kiểm được "cùng giá trị băm, bit nào cũng trùng".

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-02 | (1+c)(t_S+t_T) | 1 thùng chính và c thùng tràn, mỗi thùng một lần đọc rời | không quy ra 4,1 ms; không so với 10 ms, 8,2 ms |
| lec12-s03-02 | n_B=(n_r/f_r)(1+d)=400·1,2=480 | số khối nếu xếp đầy, cộng phần dự phòng | lý do d = 0,2; trang không nói 400 là takes; không áp vào hình (7,2 → 8 thùng) |
| lec12-s03-02 | n_r/n_B≈20,8<25; kỳ vọng f_r/(1+d) | trung bình mỗi thùng chưa đầy | giả thiết "băm đều" để kỳ vọng có nghĩa |
| lec12-s03-02 | ⌈208,3/25⌉=9>6 (h_i≤5) | tệp tăng 10 lần, vẫn 480 thùng, chuỗi 9 khối, thua B+-Tree | 208,3 = 100 000/480 và "vẫn 480 thùng" không ghi; h_i ≤ 5 phải tự tính ⌈log₁₀ 100 000⌉ |
| lec12-s03-03 | 2·400=800 ≫ 1+2=3 | băm lại: đọc và ghi cả tệp; tách: đọc 1, ghi 2 | 400 là khối của takes; chưa có lập luận vì sao đổi mod buộc phải dời gần hết khóa |
| lec12-s03-04, s03-05 | 2^g mục; 2^{g−g_j} mục; "=1: nhân đôi trước" | nhãn "1 mục / 2 mục / 4 mục" ở lec12-s03-06 | trên hình lec12-s03-04 thiếu con số minh họa |
| lec12-s03-09 | 2^{1−1}=1, 2^{2−1}=2, 2^{3−1}=4 (g = 1, 2, 3) | số mục trỏ tới thùng Mozart qua ba khung | — (đã sửa tốt) |
| lec12-s03-09 | Dừng: g_j tăng, g_j ≤ 32 | mỗi lần thử lại, thùng của v có độ sâu cục bộ lớn hơn 1 | — |
| lec12-s03-10 | ≤32−g_j lần; 1 đọc 2 ghi; 2^{g+1} mục | mỗi lần thử lại đọc 1, ghi 2 | không cộng ra tổng xấu nhất; "băm lại ≤ f_r bản ghi" là việc tính, lại nằm ở cột "Bộ nhớ"; takes có g bao nhiêu, bảng bao nhiêu mục |
| lec12-s03-10 | 4+480·0,1=52>44 ms | truy vấn khoảng: đọc hết các thùng liền nhau, chậm hơn quét | 480 là số thùng của băm *tĩnh* trong khi tiêu đề nói băm *mở rộng*; thùng của băm mở rộng không liền nhau thì tốn bao nhiêu |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (a) Định nghĩa (I1)–(I3) ở lec12-s03-04, trạng thái ổn định | **Đã làm, phần lớn** | Có hình ổn định g = 2 và ba nhãn bất biến cạnh thùng, kèm tiền tố từng thùng. Còn thiếu: phát biểu đầy đủ của (I3); ngoặc "2 = 2^{2−1}" cho (I2); câu báo "trạng thái sau khi chèn Einstein". |
| (b) Khép vòng 10 ms (lec12-s03-00, s03-10) | **Chưa làm** | Không có 4,1 ms, không có vạch 10 ms, không so với 8,2 ms. |
| (c) Bảng địa chỉ ở đâu; sửa kết luận | **Làm một nửa** | Có nhãn "trong bộ nhớ" ở lec12-s03-04, giải thích được "NHÂN-ĐÔI-BẢNG: 0 khối". Kết luận ở lec12-s03-10 chưa sửa. |
| (d) Phi ví dụ ở lec12-s03-09; ghi g dưới từng số hạng | **Làm một nửa** | Đã bỏ phi ví dụ khó hiểu và thêm nhãn g = 1, 2, 3 (tốt). Không có hình "đúng / sai". Câu hỏi phản ví dụ chỉ nằm ở bài tập lec12-s03-11. |
| (e) "Chuỗi tràn cũng chia theo bit β" | **Đã làm tốt** | Có ở cả lec12-s03-05 và lec12-s03-08. |
| (f) Trang "Bài toán và vai trò" | **Chưa làm** | |
| (g) Trang "Tính chất của băm" (T1–T5, mod 8 → mod 9) | **Chưa làm** | "Không thùng kế" vẫn nằm ở lec12-s03-10; "đổi mod: mọi khóa dời" vẫn chỉ là một nhãn, lại sai. |
| (h) Tách lec12-s03-02 thành hai trang | **Chưa làm** | Chỉ sửa ">5" thành ">6 (h_i ≤ 5)" (đúng) và vẽ chuỗi 9 ô. Chuỗi này vẫn đặt trong hình 8 thùng, dễ hiểu nhầm. |
| (i) Mã giả TRA-MỞ-RỘNG | **Chưa làm** | |
| (j) lec12-s03-03: hiện dần, giải thích bit đầu, "400 khối của takes", lý do đổi khóa | **Chưa làm** | Ba trạng thái vẫn hiện cùng lúc. |
| (k) Sơ đồ quyết định bốn nhánh; nhãn màu cho từng lần chèn | **Làm rất ít** | Có chú thích ▷ trong mã giả và dòng "Trực quan 2^{g−g_j}=1". Không có sơ đồ. |
| (l) Mũi tên "thử lại"; ca tách hai vòng | **Chưa làm** | |
| (m) Mã Python ở lec12-s03-08 | **Chưa làm** | `dau`, `so_muc`, `chuoi` vẫn không được định nghĩa. |
| (n) Biến bảng bất biến thành lập luận | **Làm một nửa** | Thêm "(I3): v chỉ ở thùng TRA-BẢNG(v)" và "Dừng: …" (tốt). Các ô vẫn chỉ là từ khóa ("hai nửa", "bit β"). |
| (o) Tốt nhất / xấu nhất; bộ nhớ xấu nhất; 480 là băm tĩnh | **Chưa làm** | |

Tóm lại: 1 đề xuất làm tốt (e), 1 làm phần lớn (a), 4 làm một nửa hoặc rất ít (c, d, k, n), 9 chưa làm. Các đề xuất ưu tiên 2 (bù trình tự) chưa được động tới.

---

## Đối chiếu trình tự NT-DSFA-14

Cấu trúc thực tế: băm tĩnh đi vòng rút gọn (lec12-s03-01, lec12-s03-02), sau đó băm mở rộng là "cải tiến, lặp lại từ ý tưởng" và đi đủ vòng (lec12-s03-03 → lec12-s03-10). Cách sắp xếp này hợp lý. Nhưng các bước chung của bài toán phải đứng trước băm tĩnh, và mạch đang thiếu chúng.

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00 (một câu) | **Thiếu trang bài toán.** Không có đầu vào/đầu ra (A = v, tệp nhận thêm bản ghi), mục tiêu 10 ms, các mốc 20,5 ms và 8,2 ms. |
| Ví dụ bài toán | — | **Thiếu.** lec12-s03-01 vào thẳng "Thuật toán: băm tĩnh". Ví dụ đầu tiên (lec12-s03-02) là ví dụ chạy tay. |
| Ứng dụng thực tế | — | **Thiếu hoàn toàn.** Chỉ có một dòng ở lec12-s01-10. |
| Tính chất (có chứng minh) | rải ở lec12-s03-02 ("lệch", "đổi mod"), lec12-s03-03 (800 ≫ 3), lec12-s03-10 ("không thùng kế") | **Lệch:** không có trang riêng, không có lập luận. Câu "mọi khóa dời" sai. Tính chất "phá thứ tự" bị đẩy xuống phần chi phí. |
| Ý tưởng | lec12-s03-01 (băm tĩnh, một câu); lec12-s03-03 (băm mở rộng) | Ổn. Tiêu đề lec12-s03-03 dùng sai thuật ngữ "thùng tràn". Không hiện theo lượt bấm. |
| Mã giả, hàm con có tên | lec12-s03-01; lec12-s03-04; lec12-s03-05 | Tốt: có hàm con, gọi lại, vòng lặp, luật dừng. **Thiếu** mã giả tra cứu đầy đủ cho băm mở rộng. CHÈN-BĂM-TĨNH không có bước "ghi khối", nên không khớp với "1 đọc, 1 ghi". TRA-BẢNG nằm chung trang định nghĩa (chấp nhận được). |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-02 (5 lượt), lec12-s03-06 (7 lớp), lec12-s03-07 (5 lớp) | Đạt. Chưa có ca phải "thử lại" thêm một vòng. lec12-s03-03 không hiện dần. |
| Cài đặt | lec12-s03-08 | Quá cô đọng: biến không định nghĩa, không có đoạn mã, không nói hàm băm 32 bit, không nói thùng là một khối. |
| Đánh giá: bất biến | lec12-s03-04 (giới thiệu), lec12-s03-09 (giữ) | Đã hết lệch vị trí (tiến bộ). Phần "cách giữ" vẫn chỉ là từ khóa. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất / xấu nhất / trung bình | lec12-s03-02 (băm tĩnh); lec12-s03-10 | Băm tĩnh đủ ba trường hợp. **Băm mở rộng không tách ba trường hợp**, không quy ra ms, không có bộ nhớ xấu nhất (g tăng vọt). Cột "Bộ nhớ" ghi sai loại số liệu. |
| Cải tiến | băm mở rộng là cải tiến của băm tĩnh | Đạt. |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. 12.3 bám băm tĩnh; câu "bỏ NHÂN-ĐÔI-BẢNG" bám bất biến. |
| Vòng rút gọn cho băm tĩnh | lec12-s03-01, lec12-s03-02 | Đủ ý tưởng, mã giả, độ phức tạp. Nhưng lec12-s03-02 dồn ví dụ, tính chất và chi phí lên một trang. |

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: sửa lỗi nội dung và chỗ sinh viên không kể lại được

**(1) lec12-s03-03: đổi tiêu đề** thành "Thùng **đầy** thì thêm một bit để chia". Cả mạch nên giữ nhất quán: "đầy" là hết chỗ, "thùng tràn" là khối nối thêm.

**(2) lec12-s03-02: sửa nhãn "đổi mod: mọi khóa dời"** thành "đổi mod 8 → mod 9: 10/12 khóa dời". Nếu có chỗ, thêm hàng nhỏ dưới tám thùng:
- ghi thùng mới (mod 9) dưới mỗi mã;
- mã đứng yên (10101: 3 → 3; 12121: 7 → 7) tô xanh, các mã dời tô cam.

Đây là chứng minh trực quan cho 800 ≫ 3 ở trang sau.

**(3) lec12-s03-07: ghi khoa và giá trị băm cạnh mỗi tên.**
- "Katz (Comp. Sci., 1 111)" thay cho "mã 1111".
- Nhãn "đã chèn": Califieri (History 1 100), Singh (Finance 1 010), Crick (Biology 0 010).
- Brandt: "Comp. Sci., 1 111…: trùng 32 bit với Srinivasan, Katz → luật dừng: có".

Khi đó sinh viên tự kiểm được vì sao Brandt phải vào thùng tràn.

**(4) Thêm ví dụ "chèn Kim" sau lec12-s03-07 (lượt bấm mới hoặc trang mới).** Ví dụ này dùng nốt giảng viên thứ 12 và cho thấy vì sao cần "thử lại".
- Kim thuộc Elec. Eng., giá trị băm 0 100. Ba bit đầu 010 dẫn tới thùng [Mozart, Crick]: đầy, g_j = 1 < g = 3, nên tách, không nhân đôi.
- TÁCH-THÙNG theo bit 2: bốn mục 000–011 chia đôi. 000, 001 giữ thùng cũ; 010, 011 trỏ thùng mới. Mozart (0 0 11) và Crick (0 0 10) đều có bit 2 = 0, nên **cả hai ở lại, thùng mới rỗng**.
- Mũi tên cong "thử lại: TRA-BẢNG(Kim) = 010" dẫn tới thùng mới, Kim vào đó. Nhãn cuối: "8 mục, 6 thùng".
- Thêm một câu hỏi tiếp, ở trang này hoặc ở lec12-s03-11: "chèn thêm một giảng viên Biology (0 010)". Lời giải phải chạy hai vòng:
  1. Tách theo bit 3: cả Mozart lẫn Crick sang thùng 001, thùng 000 rỗng.
  2. Thử lại: thùng 001 đầy, g_j = 3 = g, nên nhân đôi lên g = 4 rồi tách theo bit 4: Mozart → 0011, Crick và bản ghi mới → 0010.

  Đây là ca có đủ "tách, thử lại, nhân đôi, tách, thử lại".

**(5) lec12-s03-04.**
- Viết đầy đủ (I3): "mọi bản ghi của thùng j có g_j bit đầu bằng tiền tố của j".
- Thêm ngoặc gộp mục 00–01, ghi "2 mục = 2^{2−1}" cho (I2).
- Thêm chú thích nhỏ dưới hình: "trạng thái sau khi chèn Einstein, cách đi tới đây ở lec12-s03-06".
- Trên dải khoa ghi "4 bit đầu của h(v) 32 bit".

**(6) Nối "nửa sau" với "bit β = 1" (lec12-s03-05 hoặc lec12-s03-09).** Dùng chính lần tách của Kim ở (4). Vẽ bốn mục 000, 001, 010, 011 xếp dọc, tô bit thứ 2: hai mục đầu có bit 2 = 0, hai mục sau có bit 2 = 1. Ghi "nửa sau ⇔ bit β = 1 ⇔ bản ghi sang z ⇒ (I3) giữ". Hình này biến ô "bit β" của bảng tính đúng thành một lập luận nhìn thấy được.

**(7) Khép vòng 10 ms (lec12-s03-00, lec12-s03-10).**
- Phụ đề lec12-s03-00: "B+-Tree: 5 khối = 20,5 ms, có đệm 8,2 ms; băm: 1 khối = 4,1 ms, nếu bảng địa chỉ nằm trong bộ nhớ".
- Ở lec12-s03-10, thêm một hàng số cho takes. Cỡ 400–800 thùng nên g ≈ 9–10, bảng 512–1 024 con trỏ, chỉ vài KB, vừa bộ nhớ. Từ đó tra cứu = 1 lần đọc rời = 4,1 ms < 8,2 < 10 ms.
- Sửa kết luận thành: "truy vấn điểm: băm 1 khối (4,1 ms), khi băm đều và bảng địa chỉ vừa bộ nhớ; truy vấn khoảng: B+-Tree". Cách viết này khớp với lec12-s06-01.

### Ưu tiên 2: bù các bước còn thiếu trong trình tự

**(8) Thêm trang "Bài toán và vai trò" sau lec12-s03-00.**
- Đầu vào: takes 400 khối, nhận thêm bản ghi, truy vấn A = v.
- Đầu ra: bản ghi thỏa.
- Mục tiêu: ≤ 10 ms.
- Hình: thanh thời gian giống lec12-s01-04b, thêm làn "băm: 1 ô 4,1 ms" và vạch 10 ms nét đứt.
- Khung ứng dụng, mỗi dòng ghi "vì sao chỉ cần tra điểm":
  - chỉ mục băm trong hệ CSDL (tra theo khóa chính);
  - bảng băm của phép nối băm;
  - kho khóa–giá trị.

  Có thể dẫn nguồn gốc thuật toán (Fagin và cộng sự, 1979, ACM TODS). Tác giả tự chọn hệ cụ thể và kiểm nguồn.

**(9) Thêm trang "Tính chất của băm" (hoặc nửa sau của lec12-s03-02 sau khi tách).** Mỗi tính chất một dòng, lấy số từ hình 12 mã:
- (T1) Cùng khóa thì cùng thùng: 1 khối.
- (T2) Nếu băm đều, mỗi thùng có trung bình n_r/n_B bản ghi. Ở hình: 12/8 = 1,5 < 2. Ở takes: 20,8 < 25.
- (T3) Băm phá thứ tự: 10101, 12121, 15151 vào thùng 3, 7, 5. Chuyển câu này từ lec12-s03-10 về đây.
- (T4) n_B cố định thì chuỗi dài n_r/(n_B f_r) khối. Vẽ biểu đồ đường: trục ngang n_r từ 10 000 tới 100 000; đường băm tĩnh với 480 thùng đi từ 1 lên 9; đường B+-Tree đi từ 5 lên 6; đánh dấu chỗ hai đường cắt nhau.
- (T5) Đổi số thùng thì phần lớn khóa phải dời:
  - mod 8 → 9: 10/12 khóa dời;
  - mod 8 → 16: 7/12 khóa dời;
  - băm mở rộng: chỉ dời tối đa f_r bản ghi.

**(10) Mã giả TRA-MỞ-RỘNG(v) ở lec12-s03-04:** "j ← TRA-BẢNG(v); đọc thùng j; đi theo chuỗi tràn; xuất bản ghi có A = v". Dòng "tra cứu" ở lec12-s03-10 sẽ có hàm ứng với nó.

**(11) Tách lec12-s03-02.**
- Trang ví dụ: tám thùng, tra 22222 và 98345, ghi "12/2 · 1,2 = 7,2 → 8 thùng".
- Trang chi phí và tăng trưởng: công thức n_B, kỳ vọng, chuỗi 9 khối (ghi rõ "vẫn 480 thùng, 100 000/480 = 208,3 bản ghi mỗi thùng"), và biểu đồ ở (9).

### Ưu tiên 3: tăng tính trực quan và độ chặt

**(12) lec12-s03-03.**
- Hiện ba khung theo lượt bấm.
- Chú thích "(2) 400 khối của takes".
- Một dòng "bit đầu: mục π tách thành π0, π1 nằm liền nhau → (I2); khớp với 'mục i thành 2i, 2i+1' ở lec12-s03-08".
- Một dòng "khóa dept_name có giá trị trùng → cần luật dừng (Brandt)".

**(13) lec12-s03-05: sơ đồ quyết định bốn nhánh** dùng đúng bốn đáp án của câu hỏi ở lec12-s03-07:
- còn chỗ → chèn thẳng;
- trùng hết 32 bit → nối tràn;
- g_j = g → nhân đôi rồi tách;
- g_j < g → tách.

Mỗi nhánh một màu. Gắn màu tương ứng lên nhãn từng lần chèn ở lec12-s03-06/07 (Einstein, El Said, Gold, Katz, Brandt, Kim).

**(14) lec12-s03-09: viết mỗi ô thành một mệnh đề ngắn.**
- NHÂN-ĐÔI-BẢNG/(I2): "mỗi mục thành hai mục liền: số mục mỗi thùng ×2, khớp với g + 1".
- TÁCH-THÙNG/(I2): "2^{g−g_j} mục chia hai nửa liền, mỗi nửa 2^{g−(g_j+1)}".
- TÁCH-THÙNG/(I3): xem hình ở (6).

**(15) lec12-s03-10.**
- Cột "Bộ nhớ" chỉ ghi bộ nhớ (kích thước bảng). Đưa "băm lại ≤ f_r bản ghi" sang cột mới "Tính toán".
- Thêm cột tốt nhất / xấu nhất:
  - tra cứu: 1 / 1 + c;
  - chèn: 1 đọc 1 ghi / (32 − g_j)(1 đọc + 2 ghi).
- Thêm dòng bộ nhớ xấu nhất: hai khóa trùng 20 bit đầu buộc g ≥ 21, bảng ≥ 2^21 ≈ 2 triệu mục chỉ vì một thùng.
- Truy vấn khoảng:
  - Ghi rõ "băm tĩnh, 480 thùng liền: 52 ms".
  - Thêm dòng "băm mở rộng: thùng tạo dần, không liền, mỗi thùng một lần định vị: ≈ 400 · 4,1 ≈ 1 640 ms". Con số này gợi lại đúng Tính chất 1 ở lec12-s02-01.

**(16) lec12-s03-08: thêm 6–10 dòng mã**, có định nghĩa:
- `chuoi`: chuỗi 32 bit của h(v);
- `dau = (pi >> (g - gj)) << (g - gj)`: mục đầu tiên trỏ tới j;
- `so_muc = 2 ** (g - gj)`;
- bảng là list con trỏ trong bộ nhớ, mỗi thùng một khối có con trỏ tới thùng tràn.

**(17) lec12-s03-01:** thêm "ghi khối" vào CHÈN-BĂM-TĨNH cho khớp với chi phí "1 đọc, 1 ghi".

---

## Điểm mạnh giữ lại

- lec12-s03-04 giờ là trang định nghĩa tốt: trạng thái ổn định, ba bất biến ngay cạnh thùng, có lượt tra Wu với π = 10 viền đậm, bảng ghi "trong bộ nhớ".
- lec12-s03-06 và lec12-s03-07 vẫn là điểm sáng: cùng một dải giá trị băm, bit đang xét viền đậm, nhãn số mục, câu hỏi dự đoán trước lời giải.
- lec12-s03-09 đã có "đúng" và "dừng" thành câu, và phép tính 2^{g−g_j} gắn đúng với ba khung của ví dụ.
- Ký hiệu màu nhất quán (g tím, g_j xanh lục). Mã giả có hàm con đặt tên, có gọi lại và luật dừng rõ.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
