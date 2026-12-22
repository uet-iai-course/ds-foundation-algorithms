# Nhận xét của Claude CLI (thay Codex): mạch 3 "Băm tĩnh và băm mở rộng", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `683b6b9`; 12 trang (lec12-s03-00, lec12-s03-01, lec12-s03-02, lec12-s03-03, lec12-s03-04, lec12-s03-05, lec12-s03-06, lec12-s03-07, lec12-s03-08, lec12-s03-09, lec12-s03-10, lec12-s03-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-gd3-2026-12-22-vong2.md`.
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
# Nhận xét bản sửa (vòng 3): Mạch 3 "Băm tĩnh và băm mở rộng" (lec12-s03-00 → lec12-s03-11)

**Tóm tắt.** Vòng này sửa một số lỗi chữ và chú thích, cấu trúc của mạch vẫn như cũ.

Đã sửa:
- Tiêu đề lec12-s03-03 đã đúng thuật ngữ ("Thùng **đầy**").
- Bỏ được nhãn sai "đổi mod: mọi khóa dời" ở lec12-s03-02.
- lec12-s03-04 có thêm ngoặc "2 = 2^{2−1}" và nhãn "sau khi chèn Einstein".
- lec12-s03-07 ghi khoa và mã băm cho Katz, Brandt, Kim, và có thêm lớp chèn Kim.
- Kết luận ở lec12-s03-10 đã ghi rõ "4,1 ms, bảng địa chỉ trong bộ nhớ".

Còn lại:
- Ví dụ Kim chính là ca "tách xong thùng mới rỗng, phải thử lại", nhưng mặt trang không nói ra. Sinh viên vẫn không hiểu vì sao CHÈN-MỞ-RỘNG cần vòng "lặp".
- Nhãn thay thế "băm lại: 2·400" ở lec12-s03-02 lại thành một chỗ khó hiểu mới.
- Chưa có trang bài toán, ứng dụng, tính chất.
- lec12-s03-02 vẫn quá tải.
- Các trang lec12-s03-08, s03-09, s03-10 gần như chưa đổi.

---

## Kể lại như sinh viên

*(Chỉ dựa vào ảnh và chữ trên 12 trang, cộng những gì đã học ở mạch 1–2: t_S = 4 ms, t_T = 0,1 ms, một lần đọc rời 4,1 ms, takes 400 khối, mục tiêu 10 ms, B+-Tree 5 khối = 20,5 ms, có đệm 2 khối = 8,2 ms.)*

### 1. Ý đồ của phần này

Để tra một khóa, B+-Tree phải đi từ gốc xuống lá. Băm thì tính thẳng ra thùng chứa khóa, nên chỉ đọc 1 khối. Băm tĩnh có số thùng cố định, nên khi tệp tăng 10 lần thì mỗi thùng kéo theo chuỗi tràn 9 khối, thua B+-Tree. Muốn đổi số thùng thì phải băm lại cả tệp, khoảng 800 lần đọc/ghi.

Băm mở rộng giữ nguyên hàm băm, chỉ dùng thêm một bit để chia riêng thùng đầy, tốn 1 lần đọc và 2 lần ghi. Mạch đi từ băm tĩnh sang băm mở rộng, rồi kiểm tính đúng, tính chi phí và kết luận: tra điểm dùng băm (4,1 ms, bảng địa chỉ nằm trong bộ nhớ), truy vấn khoảng dùng B+-Tree.

**Không rút ra được từ trang chiếu:**
- **lec12-s03-00, lec12-s03-10:** mạch 2 đã kết luận B+-Tree có đệm chỉ tốn 8,2 ms, dưới 10 ms. Vậy băm giải quyết vấn đề gì còn sót? Phụ đề lec12-s03-00 lấy "B+-Tree đọc 5 khối" làm mốc so sánh (bản không đệm), còn kết luận nêu 4,1 ms mà không đặt cạnh 8,2 ms hay vạch 10 ms. Sinh viên không biết khoản lợi là "nhanh gấp đôi" hay "từ trượt mục tiêu thành đạt mục tiêu".
- **lec12-s03-10:** chỉ nói bảng địa chỉ "trong bộ nhớ", không nói với takes bảng có bao nhiêu mục, chiếm bao nhiêu chỗ, nên sinh viên không tự kiểm được giả thiết này.

### 2. Từng phương pháp

**Băm tĩnh (lec12-s03-01, lec12-s03-02)**
- *Ý tưởng:* hàm băm biến khóa thành số thùng, đọc thẳng thùng đó, không đi qua các mức cây.
- *Từng bước:*
  - Tra: tính thùng, đọc thùng, lần theo chuỗi thùng tràn, lấy mọi bản ghi đúng khóa.
  - Chèn: tính thùng, đi tới khối cuối của chuỗi. Còn chỗ thì đặt vào, hết chỗ thì nối thêm một thùng tràn.
- *Vì sao giải được:* tìm 22222 chỉ đọc 1 khối. Tìm 98345 đọc 2 khối, vì thùng 5 bị lệch và phải nối tràn.
- *Khác B+-Tree:* không có các mức nút. Nhưng các mã gần nhau bị rải ra nhiều thùng (10101, 12121, 15151 vào thùng 3, 7, 5), mà điều này đến lec12-s03-10 mới nói.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-02: nhãn "băm lại: 2·400" đứng cạnh "mod 8" trên hình 12 mã giảng viên. Sinh viên không biết 400 là gì (tệp giảng viên chỉ có 4 khối), cũng không biết vì sao đổi mod lại phải "băm lại". Nhãn này chỉ có nghĩa sau khi xem lec12-s03-03.
  - lec12-s03-02: giả thiết "băm đều" không xuất hiện, trong khi "thùng chứa kỳ vọng f_r/(1+d)" cần nó. lec12-s06-02 lại ghi "băm đều" như một giả thiết đã học.
  - lec12-s03-02: không giải thích vì sao chọn d = 0,2, cũng không nói vì sao hình có 8 thùng.
  - lec12-s03-02: chuỗi "100 000 bản ghi, chuỗi 9 khối" vẽ ngay dưới tám thùng, nên dễ hiểu là một thùng của *hình này*. Trang không ghi rằng đây là một thùng trong 480 thùng của takes, và 208,3 = 100 000/480.
  - lec12-s03-02: "xấu nhất một chuỗi" là chuỗi dài bao nhiêu? (Mọi khóa vào một thùng thì chuỗi dài 400 khối, chậm hơn cả quét.)
  - lec12-s03-01: CHÈN-BĂM-TĨNH không có bước ghi khối.

**Băm mở rộng: ý tưởng (lec12-s03-03)**
- *Ý tưởng:* giá trị băm cố định ("h không đổi"). Bảng địa chỉ chỉ dùng g bit đầu. Thùng đầy thì xét thêm một bit để chia đôi riêng thùng đó.
- *Hình:* với g = 0, một thùng chứa [Srinivasan, Wu]. Mozart tới thì thùng đầy. Lên g = 1: khoa có bit đầu 0 về một thùng, bit đầu 1 về thùng kia.
- *Khác băm tĩnh:* không đổi hàm băm, nên không phải dời cả tệp.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-03: vì sao lấy bit *đầu* mà không lấy bit cuối.
  - lec12-s03-03: vì sao đổi khóa sang dept_name.
  - lec12-s03-03: số 400 trong 2·400 là khối của takes, không thuộc hình đang vẽ.
  - lec12-s03-03: vì sao băm tĩnh muốn đổi số thùng thì phải đọc và ghi *cả* tệp (câu sai trước đây đã bỏ, nhưng chưa có lập luận đúng thay vào).
  - lec12-s03-03: dải chỉ in 4 bit, còn mã giả nói 32 bit.

**TRA-BẢNG (lec12-s03-04)**
- *Từng bước:* lấy g bit đầu của giá trị băm làm số mục, theo con trỏ của mục tới thùng. Ví dụ tra Wu: Finance bắt đầu bằng "10", vào mục 10, tới thùng [Wu, Einstein].
- *Đã rõ hơn:* có nhãn "sau khi chèn Einstein", có ngoặc "2 = 2^{2−1}" gộp mục 00–01 trỏ cùng thùng Mozart, có tiền tố ghi cạnh từng thùng.
- **Không rút ra được từ trang chiếu:**
  - lec12-s03-04: "(I3) đúng tiền tố" vẫn chỉ là nhãn. Sinh viên phải tự đoán nghĩa là "mọi bản ghi trong thùng có g_j bit đầu bằng tiền tố của thùng".
  - lec12-s03-04: không có mã giả tra cứu đầy đủ cho băm mở rộng (đọc thùng, đi chuỗi tràn, xuất bản ghi). TRA-BẢNG chỉ trả về thùng.

**CHÈN-MỞ-RỘNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (lec12-s03-05 → lec12-s03-07)**
- *CHÈN-MỞ-RỘNG, từng bước:*
  1. Tra bảng, đọc thùng.
  2. Còn chỗ thì chèn, ghi, dừng.
  3. Thùng đầy mà mọi bản ghi trùng hẳn giá trị băm thì nối thùng tràn, dừng.
  4. Nếu chỉ một mục trỏ tới thùng (g_j = g) thì nhân đôi bảng trước.
  5. Tách thùng, rồi quay lại bước 1.
- *NHÂN-ĐÔI-BẢNG:* mỗi mục thành hai mục, cùng trỏ thùng cũ. g tăng 1. Không đọc ghi đĩa.
- *TÁCH-THÙNG:* tạo thùng mới. Nửa sau các mục trỏ sang thùng mới. Bản ghi có bit β = 1 sang thùng mới. Cả hai thùng tăng độ sâu cục bộ.
- *Ví dụ:*
  - Einstein: nhân đôi rồi tách theo bit 2.
  - El Said: chèn thẳng.
  - Gold: nhân đôi rồi tách theo bit 3 (Wu khác khoa, nên luật dừng không chạy).
  - Katz: chỉ tách, vì 2 < 3. Trang có câu hỏi dự đoán trước lời giải.
  - Brandt: "cùng giá trị băm, bit nào cũng trùng", nên nối thùng tràn.
  - Kim: tách theo bit 2, Kim vào thùng mới.
- **Không rút ra được từ trang chiếu:**
  - **lec12-s03-07 (Kim):** hình chỉ cho trạng thái cuối, có Kim nằm riêng một thùng, nhãn "tách theo bit 2". Không chỗ nào nói Mozart (0 011) và Crick (0 010) đều có bit 2 = 0 nên *cả hai ở lại, thùng mới rỗng*, rồi vòng lặp chạy *lần thứ hai*, TRA-BẢNG(Kim) = 010 mới đặt Kim vào. Sinh viên sẽ nghĩ TÁCH-THÙNG đã dời Kim. Vì vậy câu hỏi "vì sao mã giả có 'lặp: … thử lại'" vẫn chưa được trả lời, dù ví dụ đã có sẵn.
  - lec12-s03-07: cột chữ bên trái dừng ở "Chèn Brandt.", không có dòng nào về Kim, dù tiêu đề có Kim.
  - lec12-s03-07: Brandt không có lời giải bằng chữ (chỉ có nhãn trong hình).
  - lec12-s03-07: chữ vẫn ghi "Chèn Katz, mã 1111". Chữ "mã" dễ nhầm với mã giảng viên ở băm tĩnh. Hình ghi "1111", còn dải ghi "1 111".
  - lec12-s03-07: Califieri, Singh, Crick "đã chèn" nhưng không ghi khoa, nên không kiểm được vì sao Singh nằm cùng Wu, Crick nằm cùng Mozart.
  - lec12-s03-05, lec12-s03-09: vì sao "nửa sau các mục trỏ tới thùng mới" khớp đúng với "bản ghi có bit β = 1 sang thùng mới". Đây là cốt lõi của (I3).

### 3. Công thức chính

| Trang | Công thức | Sinh viên kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|---|
| lec12-s03-02 | (1+c)(t_S+t_T) | đọc 1 thùng chính và c thùng tràn, mỗi thùng một lần đọc rời | không quy ra 4,1 ms; không so với 8,2 ms và 10 ms |
| lec12-s03-02 | n_B=(n_r/f_r)(1+d)=400·1,2=480 | số khối nếu xếp đầy, cộng 20% dự phòng | vì sao d = 0,2; vì sao hình có 8 thùng |
| lec12-s03-02 | n_r/n_B≈20,8<25; kỳ vọng f_r/(1+d) | trung bình mỗi thùng chưa đầy | cần giả thiết "băm đều" |
| lec12-s03-02 | ⌈208,3/25⌉=9>6 (h_i≤5) | tệp tăng 10 lần, chuỗi 9 khối, thua B+-Tree 6 khối | "vẫn 480 thùng", 208,3 = 100 000/480 không ghi |
| lec12-s03-02 | "băm lại: 2·400" | — | **không rút ra được** trên trang này |
| lec12-s03-03 | 2·400=800 ≫ 1+2=3 | băm lại: đọc và ghi mọi khối; tách: 1 đọc, 2 ghi | 400 là khối của takes; vì sao đổi số thùng buộc phải dời phần lớn bản ghi |
| lec12-s03-04 | 2^g mục; 2 = 2^{2−1} | bảng 4 mục; thùng Mozart chiếm 2 mục liền | — (đã sửa tốt) |
| lec12-s03-05 | 2^{g−g_j}=1: nhân đôi trước; >1: tách ngay | số mục trỏ tới thùng quyết định có nhân đôi hay không | — |
| lec12-s03-09 | 2^{1−1}, 2^{2−1}, 2^{3−1} (g = 1, 2, 3) | số mục trỏ thùng Mozart qua ba khung | — |
| lec12-s03-09 | Dừng: g_j tăng, g_j ≤ 32 | mỗi lần thử lại, thùng của v sâu thêm 1 | — |
| lec12-s03-10 | ≤32−g_j lần × (1 đọc, 2 ghi); 2^{g+1} mục | chi phí mỗi lần thử lại | không cộng ra tổng xấu nhất; "băm lại ≤ f_r bản ghi" là việc tính toán mà nằm ở cột "Bộ nhớ" |
| lec12-s03-10 | 4+480·0,1=52>44 ms | đọc hết các thùng liền nhau, chậm hơn quét | 480 thùng liền là băm *tĩnh*, trong khi tiêu đề nói băm *mở rộng* (thùng tạo dần, không liền) |
| lec12-s03-10 | Kết luận 4,1 ms | 1 lần đọc rời = t_S + t_T (mạch 2) | không so với 8,2 ms và 10 ms; không có kích thước bảng của takes |

---

## Đối chiếu với nhận xét lần trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| (1) Tiêu đề lec12-s03-03 "Thùng đầy…" | **Đã làm tốt** | Thuật ngữ thống nhất cả mạch. |
| (2) Sửa nhãn "đổi mod: mọi khóa dời", thêm hàng mod mới | **Làm một nửa** | Câu sai đã bỏ. Nhãn thay vào ("băm lại: 2·400") khó hiểu, sai cỡ (takes chen vào hình 12 mã). Chưa có minh họa "bao nhiêu mã dời". |
| (3) Ghi khoa, giá trị băm ở lec12-s03-07 | **Phần lớn** | Katz, Brandt, Kim có ô "mã băm + khoa" (tốt). Chữ vẫn "mã 1111". Califieri, Singh, Crick không có khoa. Brandt không có câu "luật dừng: có". |
| (4) Ví dụ Kim, thử lại, ca hai vòng | **Làm một nửa** | Kim có trong hình và đúng nội dung (ca tách lệch). Nhưng không có chữ, không nói "thùng mới rỗng, thử lại", không có câu hỏi, không có ca hai vòng. |
| (5) lec12-s03-04: (I3) đầy đủ, ngoặc (I2), nhãn Einstein, "4 bit đầu của 32" | **Phần lớn** | Có ngoặc và nhãn. (I3) và "4 trong 32 bit" chưa. |
| (6) Nối "nửa sau" ↔ "bit β = 1" | **Chưa làm** | |
| (7) Khép vòng 10 ms | **Làm ít** | Kết luận có 4,1 ms và "bảng địa chỉ trong bộ nhớ" (rõ hơn bản cũ). lec12-s03-00 chưa đổi. Chưa so với 8,2 ms và 10 ms. Chưa có kích thước bảng. |
| (8) Trang "Bài toán và vai trò" | **Chưa làm** | |
| (9) Trang "Tính chất của băm" | **Chưa làm** | |
| (10) Mã giả TRA-MỞ-RỘNG | **Chưa làm** | |
| (11) Tách lec12-s03-02 | **Chưa làm** | Trang còn thêm một nhãn. |
| (12) lec12-s03-03 hiện dần, chú thích 400, bit đầu, dept_name | **Chưa làm** (ngoài tiêu đề) | |
| (13) Sơ đồ quyết định bốn nhánh | **Chưa làm** | |
| (14) Ô bảng tính đúng thành mệnh đề | **Chưa làm** | lec12-s03-09 giữ nguyên. |
| (15) Bảng chi phí: tốt nhất/xấu nhất, cột bộ nhớ, 480 tĩnh | **Chưa làm** | Chỉ sửa câu kết luận. |
| (16) Mã Python ở lec12-s03-08 | **Chưa làm** | `dau`, `so_muc`, `chuoi` vẫn không định nghĩa. |
| (17) "Ghi khối" trong CHÈN-BĂM-TĨNH | **Chưa làm** | |

Tóm lại: 1 đề xuất làm tốt, 2 làm phần lớn, 3 làm một nửa hoặc ít, 11 chưa làm. Toàn bộ nhóm ưu tiên 2 (bù trình tự) vẫn chưa được động tới.

---

## Đối chiếu trình tự NT-DSFA-14

Khung chung vẫn hợp lý. Băm tĩnh là thuật toán phụ, đi vòng rút gọn (lec12-s03-01, s03-02). Băm mở rộng là cải tiến, lặp lại từ ý tưởng và đi đủ vòng (lec12-s03-03 → s03-10). Các chỗ lệch:

| Bước chuẩn | Có ở đâu | Lệch |
|---|---|---|
| Bài toán | lec12-s03-00 (một câu) | **Thiếu trang bài toán:** đầu vào (A = v, tệp nhận thêm bản ghi), mục tiêu 10 ms, mốc 20,5 ms và 8,2 ms. Phụ đề lấy mốc 5 khối, lệch với kết luận mạch 2. |
| Ví dụ bài toán | — | **Thiếu.** Mạch vào thẳng "Thuật toán: băm tĩnh". Mạch 1 (lec12-s01-07/08, s01-10) đã dùng "tìm ID = 76766", nhưng lec12-s03-02 lại tra 22222 và 98345, nên bỏ lỡ một mối nối có sẵn. |
| Ứng dụng thực tế | — | **Thiếu hoàn toàn.** |
| Tính chất (có chứng minh) | rải ở lec12-s03-02 ("lệch", "băm lại"), s03-03 (800 ≫ 3), s03-10 ("không thùng kế") | **Lệch:** không có trang riêng, không có lập luận. Tính chất "phá thứ tự" bị đẩy xuống phần chi phí. |
| Ý tưởng | lec12-s03-01, lec12-s03-03 | Ổn. lec12-s03-03 không hiện dần. |
| Mã giả, hàm con có tên | lec12-s03-01, s03-04, s03-05 | Tốt (hàm con, gọi lại, luật dừng). **Thiếu** mã giả tra cứu đầy đủ của băm mở rộng. CHÈN-BĂM-TĨNH thiếu bước ghi. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | lec12-s03-02, s03-04 (tra Wu), s03-06, s03-07 | Đạt về vị trí. Ca "thử lại" có (Kim) nhưng không được gọi tên. lec12-s03-07: chữ bên trái không theo kịp lớp hình cuối. |
| Cài đặt | lec12-s03-08 | Quá cô đọng, có biến không định nghĩa. |
| Đánh giá: bất biến | lec12-s03-04 (định nghĩa), s03-09 (giữ) | Vị trí đúng. "Cách giữ" vẫn chỉ là từ khóa. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất/xấu nhất/trung bình | lec12-s03-02 (tĩnh), s03-10 (mở rộng) | Băm mở rộng **không tách ba trường hợp**, không có bộ nhớ xấu nhất. Phép tính truy vấn khoảng dùng số liệu băm tĩnh dưới tiêu đề băm mở rộng. |
| Cải tiến | băm mở rộng | Đạt. Nhưng "vấn đề khi tệp lớn" (chuỗi 9 khối, băm lại) là cầu nối sang cải tiến, lại bị nhét vào cuối trang ví dụ lec12-s03-02. |
| Bài tập cuối mạch | lec12-s03-11 | Đạt. |

---

## Đề xuất theo trang (theo thứ tự ưu tiên)

### Ưu tiên 1: chỗ sinh viên chưa kể lại được

**(1) lec12-s03-07: biến lớp Kim thành ca "thử lại" có chữ.** Nội dung đã đúng, chỉ cần nói ra.
- Thêm vào cột chữ, theo lượt bấm:
  - "⟨bấm 4⟩ Chèn Brandt (Comp. Sci., 1 111): thùng 111 đầy, Srinivasan, Katz, Brandt trùng cả 32 bit → luật dừng: có → nối thùng tràn."
  - "⟨bấm 5⟩ Chèn Kim (Elec. Eng., 0 100). Câu hỏi: sau TÁCH-THÙNG theo bit 2, Mozart và Crick đi đâu?"
  - "⟨bấm 6⟩ Lời giải: cả hai có bit 2 = 0 nên ở lại. Thùng mới **rỗng** (tách lệch). Vòng lặp chạy lần 2: TRA-BẢNG(Kim) = 010, thùng mới còn chỗ, chèn."
- Hình, chia lớp 5 thành hai bước:
  - **5a**: thùng mới rỗng, viền nét đứt, nhãn "tách lệch: 0 bản ghi dời". Trên dải, bit 2 của Music (0 **0** 11) và Biology (0 **0** 10) viền đậm.
  - **5b**: mũi tên cong từ ô Kim quay về mục 010, nhãn "thử lại (vòng 2)", rồi Kim vào thùng mới.
- Dùng đúng chữ "tách lệch" và "thử lại" như lời giải bài 12.11 ở mạch 7 (lec12-s07-05), để sinh viên gặp thuật ngữ này trước khi làm bài.
- Đổi "Chèn Katz, mã 1111" thành "Chèn Katz (Comp. Sci., h = 1 111…)". Ghi khoa trong ngoặc cho Califieri (History), Singh (Finance), Crick (Biology).
- Trong trạng thái cuối, các ô viền đậm trên dải nên chỉ hiện cho lớp đang xét. Nếu không, chúng dồn lại và sinh viên không biết bit nào thuộc bước nào.

**(2) lec12-s03-05 (hoặc s03-09): hình "nửa sau ⇔ bit β = 1", dùng đúng lần tách Kim.**
- Bốn mục 000, 001, 010, 011 xếp dọc, chữ số thứ 2 tô màu: hai mục trên có bit 2 = 0, hai mục dưới có bit 2 = 1.
- Bên phải: Mozart 0**0**11, Crick 0**0**10 cùng màu "0", nên ở lại; Kim 0**1**00 màu "1", nên vào thùng của nửa sau.
- Chú thích một dòng: "mục liền nhau có chung tiền tố; nửa sau = bit β bằng 1 = bản ghi sang z ⇒ (I3) giữ".
- Hình này cũng giải thích luôn "mục i thành 2i, 2i+1" ở lec12-s03-08.

**(3) lec12-s03-02: thay nhãn "băm lại: 2·400" bằng một phép thử nhìn thấy được.**
- Thêm một hàng nhỏ dưới tám thùng: "đổi mod 8 → mod 16", ghi thùng mới dưới mỗi mã.
  - Mã đứng yên tô xanh: 76766, 10101, 33456, 83821, 12121.
  - Mã phải dời tô cam: 45565, 76543, 22222, 15151, 32343, 58583, 98345.
  - Nhãn: "7/12 mã dời → phải đọc, ghi lại gần cả tệp; takes: 2·400 khối".
- Khi đó con số 800 ở lec12-s03-03 có gốc, và câu "h không đổi" của băm mở rộng có điểm đối chiếu.
- Đổi ví dụ tra 22222 thành **tìm 76766** (thùng 0, 1 khối = 4,1 ms). Đặt cạnh mốc ở lec12-s01-08: quét 4,4 ms, nhị phân 12,3 ms. Đây là đúng truy vấn mạch 1 đã hứa ở lec12-s01-10.
- Ghi "giả thiết: băm đều" ngay cạnh "kỳ vọng f_r/(1+d)".
- Dưới chuỗi 9 khối ghi "một thùng của takes: vẫn 480 thùng, 100 000/480 ≈ 208,3 bản ghi".

**(4) lec12-s03-00 và lec12-s03-10: khép vòng mục tiêu 10 ms.**
- Phụ đề lec12-s03-00: "B+-Tree: 5 khối (20,5 ms), có đệm 2 khối (8,2 ms). Băm: 1 khối (4,1 ms) nếu bảng địa chỉ nằm trong bộ nhớ, nhưng mất thứ tự khóa."
- lec12-s03-10: thêm một dòng số cho takes. 480 thùng nên g ≈ 9, bảng 2^9 = 512 con trỏ, vài KB, vừa bộ nhớ. Tra cứu = 1 lần đọc rời = 4,1 ms < 8,2 < 10 ms. Có thể vẽ thanh thời gian ba làn (20,5 / 8,2 / 4,1) với vạch 10 ms, giống lec12-s01-04b.

**(5) lec12-s03-04.**
- Viết (I3) thành câu: "mọi bản ghi của thùng j có g_j bit đầu bằng tiền tố của j". Ví dụ ngay bên cạnh: Wu (Finance 1 0…) và Einstein (Physics 1 0…) đều bắt đầu bằng 10.
- Trên dải ghi "4 bit đầu của h(v) 32 bit".

### Ưu tiên 2: bù trình tự

**(6) Thêm trang "Bài toán và vai trò" sau lec12-s03-00.**
- Đầu vào: takes 400 khối, nhận thêm bản ghi, truy vấn A = v. Đầu ra: bản ghi thỏa. Mục tiêu: ≤ 10 ms.
- Khung ứng dụng, mỗi dòng ghi "vì sao chỉ cần tra điểm": chỉ mục băm theo khóa chính trong hệ CSDL, bảng băm của phép nối băm, kho khóa–giá trị. Tác giả tự chọn hệ cụ thể và kiểm nguồn.

**(7) Thêm trang "Tính chất của băm"** (nửa sau của lec12-s03-02 khi tách trang), mỗi tính chất một dòng, lấy số từ hình 12 mã:
- (T1) Cùng khóa thì cùng thùng: tra 1 khối.
- (T2) Nếu băm đều, mỗi thùng có trung bình n_r/n_B bản ghi: hình 12/8 = 1,5 < 2; takes 20,8 < 25.
- (T3) Băm phá thứ tự: 10101, 12121, 15151 vào thùng 3, 7, 5. Chuyển câu này từ lec12-s03-10 về đây.
- (T4) n_B cố định thì chuỗi dài lên theo n_r. Biểu đồ: trục ngang n_r từ 10 000 tới 100 000; đường băm tĩnh từ 1 lên 9 khối; đường B+-Tree từ 5 lên 6; đánh dấu giao điểm.
- (T5) Đổi số thùng thì phần lớn khóa dời: mod 8 → 16 dời 7/12 mã (hình ở đề xuất 3). Băm mở rộng chỉ dời ≤ f_r bản ghi.

**(8) lec12-s03-04: mã giả TRA-MỞ-RỘNG(v).** "j ← TRA-BẢNG(v); đọc thùng j; đi theo chuỗi tràn; xuất bản ghi có A = v". Dòng "tra cứu" ở lec12-s03-10 khi đó có hàm ứng với nó.

**(9) lec12-s03-10: sắp lại bảng chi phí.**
- Cột: Bước | Khối, tốt nhất | Khối, xấu nhất | Bộ nhớ.
  - Tra cứu: 1 / 1 + c.
  - Chèn: 1 đọc 1 ghi / (32 − g_j)·(1 đọc + 2 ghi).
  - NHÂN-ĐÔI-BẢNG: 0 khối, 2^{g+1} mục.
- Chuyển "băm lại ≤ f_r bản ghi" sang ghi chú "tính toán trong bộ nhớ".
- Thêm dòng bộ nhớ xấu nhất: f_r + 1 khóa trùng k bit đầu (nhưng khác giá trị băm) buộc g ≥ k + 1, bảng 2^{k+1} mục chỉ vì một thùng.
- Truy vấn khoảng tách hai dòng:
  - "băm tĩnh, 480 thùng liền: 4 + 48 = 52 ms";
  - "băm mở rộng: thùng tạo dần, không liền, mỗi thùng một lần định vị, khoảng 400 · 4,1 ≈ 1 640 ms".

### Ưu tiên 3: tăng tính trực quan

**(10) lec12-s03-03.**
- Hiện ba khung theo ba lượt bấm.
- Chú thích "(2) 400 khối của takes".
- Một dòng "bit đầu: mục π tách thành π0, π1 nằm liền nhau → (I2)".
- Một dòng "dept_name có giá trị trùng → cần luật dừng (xem Brandt)".

**(11) lec12-s03-05: sơ đồ quyết định bốn nhánh**, khớp bốn đáp án của câu hỏi ở lec12-s03-07:
- còn chỗ → chèn thẳng;
- trùng hết 32 bit → nối thùng tràn;
- g_j = g → nhân đôi rồi tách;
- g_j < g → chỉ tách.

Mỗi nhánh một màu. Gắn màu đó lên nhãn từng lần chèn ở lec12-s03-06/07: Einstein và Gold (nhân đôi rồi tách), El Said (chèn thẳng), Katz và Kim (chỉ tách), Brandt (nối thùng tràn). Thêm mũi tên "thử lại" từ nhánh tách quay về đầu sơ đồ.

**(12) lec12-s03-09: viết mỗi ô thành một mệnh đề ngắn.**
- NHÂN-ĐÔI-BẢNG/(I2): "mỗi mục thành hai mục liền: số mục mỗi thùng nhân đôi, khớp với g + 1".
- TÁCH-THÙNG/(I2): "2^{g−g_j} mục chia hai nửa liền, mỗi nửa 2^{g−g_j−1}".
- TÁCH-THÙNG/(I3): trỏ tới hình ở đề xuất (2).

**(13) lec12-s03-08: thêm 6–10 dòng mã có định nghĩa biến.**
- `chuoi`: chuỗi 32 bit của h(v);
- `so_muc = 2 ** (g - gj)`;
- `dau = (pi >> (g - gj)) << (g - gj)`: mục đầu tiên trỏ tới j;
- bảng là list con trỏ trong bộ nhớ, mỗi thùng một khối, có con trỏ tới thùng tràn.

**(14) lec12-s03-01:** thêm "ghi khối" vào CHÈN-BĂM-TĨNH cho khớp chi phí "1 đọc, 1 ghi".

---

## Điểm mạnh giữ lại

- lec12-s03-04 là trang định nghĩa tốt: trạng thái mẫu có nhãn, ngoặc 2 = 2^{2−1}, bất biến ngay cạnh thùng, tra Wu với π = 10 viền đậm, bảng ghi "trong bộ nhớ".
- lec12-s03-06 và lec12-s03-07 vẫn là điểm sáng: cùng một dải giá trị băm xuyên suốt, nhãn số mục và g_j, câu hỏi dự đoán trước lời giải. Ví dụ Kim (tách lệch) là chất liệu rất tốt, chỉ cần nói ra.
- Tiêu đề lec12-s03-03 đã đúng thuật ngữ. Không còn câu sai về nội dung ở lec12-s03-02.
- Kết luận ở lec12-s03-10 đã gắn 4,1 ms với giả thiết "bảng địa chỉ trong bộ nhớ".
- Màu ký hiệu nhất quán (g tím, g_j xanh lục). Mã giả có hàm con đặt tên, có gọi lại và luật dừng rõ.

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
