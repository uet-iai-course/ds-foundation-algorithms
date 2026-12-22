# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `911985b` cộng thay đổi chưa commit; 20 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong6.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (mạch 2) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/2

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 20 trang của phần này, đúng thứ tự trình chiếu (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s02-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc hết 20 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo đầy đủ ở dưới.

# Nhận xét bản sau chỉnh sửa: Mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (lec12-s02-00 … lec12-s02-18, 20 trang)

## Tóm tắt

Tôi so ảnh chụp và `mach.md` hiện tại với phần mô tả bản cũ trong `nhan-xet-truoc.md`. Có ba thay đổi thấy được:

1. **lec12-s02-17:** cụm "không phân cụm, **một lá**" đã trở lại. Nhờ vậy, dòng $(4+m)\cdot4{,}1\le44\iff m\le6$ không còn mâu thuẫn trực tiếp với công thức đọc tối đa ngay phía trên. Tuy vậy, cụm này nằm ở cột "Chỉ mục", nên dễ bị đọc thành *tên một loại chỉ mục* hơn là *giả thiết về truy vấn*. Nhãn (2) cũng mất chữ "m khóa khớp" mà bản trước đã thêm, nên có một bước lùi nhỏ.
2. **lec12-s02-16:** dòng cuối nay ghi "lá ≤ 1 000: 100 + 10 + 1". Cách viết này cho thấy số nút được đếm **từ lá đi lên**. Đây là một phần của đề xuất ưu tiên số 1, nhưng trang vẫn chưa nói vì sao lá ≤ 1 000, vì sao mỗi mức chia 10, và vì sao chọn $n=20$ ("giả định").
3. **lec12-s02-16:** dòng thời gian và câu kết luận ghi rõ "đệm rỗng". Như vậy câu "truy vấn đầu tiên tốn bao nhiêu" được trả lời ở đây, nhưng lec12-s02-17b chưa nối lại với ý này.

Các trang còn lại (s02-00, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 17b, 18) khớp với bản mà nhận xét trước đã mô tả. Phần lớn đề xuất cũ vẫn chưa được làm. Khung mạch vẫn tốt:
- bốn tính chất được ghép thành B+-Tree, có huy hiệu ①–④;
- mã giả có hàm con đặt tên, và CHÈN-VÀO-CHA gọi lại chính nó;
- ví dụ chạy tay hiện dần nằm ngay sau mã giả;
- hình cây 4 → 8 → 16 khóa minh họa chứng minh;
- mạch khép bằng con số 8,2 ms.

Vòng này tôi thêm năm phát hiện mới (đánh dấu **[mới]** ở phần góp ý):
- lý do $n\ge3$ thực ra đã nằm sẵn trong lec12-s02-14;
- sinh viên tự tính sẽ thấy B+-Tree (20,5 ms) **chậm hơn** chỉ mục tĩnh của s02-04 trên `takes` (12,3 ms) mà không ai giải thích;
- số 24,7 ms (phân cụm) mà mạch 6 trích lại không được tính ở mạch 2;
- con số $n=20$ có thể suy ra từ dữ liệu đã cho ở s01-02;
- chữ "đầy" và "thừa" lệch nhau giữa s02-06, s02-10 và mã giả.

---

## Kể lại như sinh viên

*Tôi chỉ đọc ảnh và chữ trên 20 trang. Từ mạch 1, tôi đã biết:*
- *$t_S=4$ ms, $t_T=0{,}1$ ms;*
- *`takes(ID, course_id, sec_id, semester, year, grade)` có 10 000 bản ghi, 25 bản ghi một khối, 400 khối, xếp theo khóa chính;*
- *mục tiêu 10 ms mỗi truy vấn; bốn làn 44 / 36,9 / 20,5 / 8,2 ms (s01-04b);*
- *ví dụ 76766 trên bảng giảng viên 4 khối: quét 4,4 ms, tìm nhị phân 12,3 ms (s01-08).*

### 1. Ý đồ của phần này

Bảng `takes` nằm trên đĩa và vẫn nhận thêm bản ghi. Ta cần tìm theo một khóa hoặc một khoảng khóa trong 10 ms, trong khi quét mất 44 ms và tìm nhị phân mất 36,9 ms.

Phần này rút ra bốn tính chất của dữ liệu trên đĩa: định vị đắt; tệp xếp theo khóa; một khối chứa nhiều mục; chèn làm lệch thứ tự. Bốn tính chất ghép thành B+-Tree. Sau đó lần lượt có: tìm điểm và tìm khoảng; chèn có tách nút; chứng minh chèn giữ cấu trúc; cận chiều cao; chi phí 20,5 ms khi đệm rỗng. Cuối cùng là giữ nút trong ở bộ đệm, còn 8,2 ms.

Tôi kể lại được trọn hướng đi. Có một chỗ hẫng: sau s02-04 tôi biết chỉ mục nhiều mức chỉ tốn vài lần đọc. Khi tự tính cho `takes` (400 khối, 100 mục mỗi khối, tức chỉ mục thưa 4 khối cộng 1 gốc), tôi được 2 mức cộng 1 khối dữ liệu, 12,3 ms. Thế mà B+-Tree ở s02-16 lại tốn 20,5 ms. Vì sao cấu trúc "tốt hơn" lại chậm hơn: **không rút ra được từ trang chiếu (lec12-s02-04, lec12-s02-16)**.

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng riêng; câu "Một lần so loại cả một phía" thuộc về tìm nhị phân. Tôi tự suy ra: định vị một lần, rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1; đọc lần lượt từng khối và xuất bản ghi thỏa; nếu tìm theo khóa chính thì dừng khi đã thấy.
- *Vì sao giải được:* chỉ có một lần định vị (tính chất 1).
- *Khác gì:* đây là mốc 44 ms, trường hợp xấu nhất. Trường hợp trung bình (khoảng $b_r/2$ khối) không có trên trang.

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* đọc khối giữa, so $v$ với khoảng khóa của khối đó, bỏ nửa không chứa $v$.
- *Từng bước:* giữ đoạn khối [lo, hi]; mỗi vòng định vị và đọc khối giữa. Nếu $v$ nằm trong khoảng khóa của khối thì tìm trong khối rồi xong; nếu $v$ nhỏ hơn khóa nhỏ nhất thì kéo hi xuống; ngược lại đẩy lo lên.
- *Ví dụ 76766:* ba ngoặc co dần cùng ba vòng ①②③ giúp tôi kể lại trọn. Bất biến "khối chứa $v$ thuộc [lo, hi]" hiện ở lượt bấm 4.
- *Khác QUÉT:* đọc ít khối hơn, nhưng khối nào cũng tốn một lần định vị; với 4 khối thì thua quét, với 400 khối thì thắng.

**Chỉ mục thưa, chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* mỗi lần đọc một khối chỉ mục, ta chọn một trong 100 nhánh thay vì một trong 2.
- *Từng bước:* trong khối chỉ mục, lấy mục có khóa lớn nhất ≤ $v$ rồi đi xuống khối mà mục đó trỏ tới. Ví dụ 58583 đi theo mục (45565, 3) tới khối 3.
- *Vì sao giải được:* 3 lần đọc thay cho 14.
- **Không rút ra được từ trang chiếu (lec12-s02-04):**
  - vì sao mức đáy là chỉ mục **dày**, dù định nghĩa ngay trên trang đã nói chỉ mục thưa chỉ cần một mục mỗi khối;
  - với `takes` thì tốn bao nhiêu;
  - vì sao trang này "chưa kể khối dữ liệu", trong khi s02-09 và s02-16 đều cộng khối bản ghi.

**Khối tràn (lec12-s02-05)**
- Kể lại được trọn: khối 2 đầy nên 32222 vào khối tràn ở cuối tệp; tìm nhị phân báo "không có" ở khối 2, phải theo con trỏ, mất thêm 4,1 ms.
- **Không rút ra được từ trang chiếu (lec12-s02-05):** "sắp lại" tệp tốn bao nhiêu. Thiếu con số này thì tôi không so được với giá của tách nút ở s02-14.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối và có tới $n$ con; nút trong hoạt động như chỉ mục thưa; lá giữ mọi khóa và nối với nhau; nút thừa thì tách đôi. Bốn huy hiệu ①–④ nối từng quyết định thiết kế với từng tính chất.
- *Từng bước:* từ gốc, ở mỗi nút trong chọn con có khoảng chứa $v$, đọc con đó và ghi nó vào "đường". Tới lá thì tìm khóa bằng $v$; có thì trả con trỏ bản ghi, không có thì trả "không có".
- *Ví dụ Katz:* "< Mozart", rồi "≥ Gold", rồi trả P₂; 4 lần đọc, 16,4 ms.
- *Khác chỉ mục nhiều mức:* tách nút thay cho khối tràn; lá nối nhau nên tìm khoảng được.
- **Không rút ra được từ trang chiếu (lec12-s02-07):**
  - "bậc $n$" là gì: trang chỉ cho hiểu ngầm qua "nút tới $n$ con";
  - vì sao định nghĩa đòi $n\ge3$, còn định lý ở s02-15 lại đòi $n\ge4$.
- *Bất tiện (lec12-s02-07):* cột "$n=4$, cây: 3, 2, 3, 2, 2 ✓" buộc tôi lật lại s02-06 để đếm khóa ở từng lá.

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* đi xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét khóa của lá theo thứ tự tăng, xuất các khóa ≥ lb, dừng ở khóa đầu tiên > ub; hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể lại được theo các bước a–d; $m=4$ tên.
- *Khác TÌM:* chỉ đi từ gốc xuống một lần, sau đó đi ngang.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá; nút nào thừa một mục thì tách đôi và đưa một khóa lên cha; lặp lại dọc đường đi lên.
- *Từng bước:*
  - tìm lá và nhớ đường đi;
  - lá còn chỗ thì ghi rồi dừng;
  - lá thừa thì tách, và khóa đầu của lá mới được **chép** lên cha;
  - cha thừa con trỏ thì tách tại $K_t$, và $K_t$ được **chuyển** lên;
  - nút vừa tách là gốc thì tạo gốc mới.
- *Hình hai sơ đồ (s02-11):* thấy ngay khác biệt giữa chép và chuyển.
- *Ví dụ Lamport (s02-12):* kể lại được từng hàng; đáp án Gold.
- **Chỗ hẫng:**
  - "lá đầy thì tách đôi" (s02-10) và "nút đầy thì tách đôi" (s02-06) mâu thuẫn với mã giả, vốn chỉ tách khi lá có **n** khóa, tức thừa 1;
  - số 7 trong "ghi 5 nút ≤ 7" (s02-12) chỉ hiểu được sau khi đọc s02-14.

**ĐỌC-NÚT, đệm nút trong (lec12-s02-17b)**
- *Ý tưởng:* nút trong ít, vừa bộ đệm, nên chỉ còn phải đọc lá và khối bản ghi.
- *Từng bước:* nút đã ở bộ đệm thì trả ngay; chưa có thì đọc từ đĩa, và giữ lại nếu là nút trong.
- *Vì sao giải được:* hai làn cùng tỉ lệ cho thấy 5 ô còn 2 ô, nằm trái vạch 10 ms.
- *Khác bản trước:* thuật toán tìm không đổi, chỉ đổi chỗ lấy nút.
- **Không rút ra được từ trang chiếu (lec12-s02-16, lec12-s02-17b):**
  - vì sao $n=20$, trong khi s02-06 ghi "thực tế n ≈ 100";
  - vì sao lá ≤ 1 000 và mỗi mức chia 10;
  - vì sao chỉ giữ nút trong, mà không giữ lá;
  - khi CHÈN tách một nút trong thì bản trong bộ đệm được xử lý thế nào.

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | $400\cdot0{,}1+1\cdot4=44$; $400\cdot0{,}1+400\cdot4=1\,640$; $t_S+t_T=41t_T$ | Truyền 400 khối mất 40 ms, cộng 1 hoặc 400 lần định vị 4 ms. Màu của số khớp màu của thanh. | Đủ. |
| s02-02 | $t_S+b_rt_T$ | Một lần định vị, cộng truyền mọi khối. | Thiếu trường hợp trung bình. |
| s02-03 | $(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ | (1) số vòng chia đôi nhân (2) giá một lần đọc rời. | "4,4" không có chú thích "quét 4 khối, s01-08"; không có câu "36,9 > 10". |
| s02-04 | $\lceil\log_{100}10^6\rceil=3$; $14\cdot4{,}1=57{,}4>12{,}3$ | Mỗi mức chia 100 nhánh, nên 3 mức; tìm nhị phân trên 10 000 khối chỉ mục cần 14 lần đọc. | Vì sao mức đáy dày; con số cho `takes`: **không rút ra được (lec12-s02-04)**. |
| s02-07 | $\lceil(n-1)/2\rceil..n-1$ khóa; $\lceil n/2\rceil..n$ con | Mỗi nút khác gốc đầy ít nhất một nửa. | Nghĩa của "bậc"; vì sao $n\ge3$: **không rút ra được (lec12-s02-07)**. |
| s02-09 | $4\cdot4{,}1=16{,}4$ | 3 nút cộng 1 khối bản ghi. | Đủ. |
| s02-12 | $t=\lceil5/2\rceil=3$; $5=2+2+1\le7$ | Nút tạm 5 con giữ lại 3 con; ghi 2 lá, 2 nút trong, 1 gốc. | Số 7 chưa có nguồn trên trang. |
| s02-14 | $\lfloor n/2\rfloor\ge\lceil(n-1)/2\rceil$; $\lfloor(n+1)/2\rfloor\ge\lceil n/2\rceil$; ghi 1 tới $2h_i+1$ | Nửa nhỏ hơn sau khi tách vẫn đạt độ đầy tối thiểu; mỗi mức tách ghi 2 nút, gốc mới ghi 1. | Không có số lần đọc khi chèn, không ra ms, không có độ đầy hay bộ nhớ. |
| s02-15 | $N\ge2\lceil n/2\rceil^{h_i-2}\lceil(n-1)/2\rceil>\lceil n/2\rceil^{h_i-1}$ | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất $\lceil n/2\rceil$; (3) mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa. Hình 4 → 8 → 16 khớp với từng thừa số. | Dòng "$n=3$: $h_i=3>\lceil\log_24\rceil$" dùng cây nào: **không rút ra được (lec12-s02-15)**. Tôi phải tự dựng cây 2·2·1 = 4 khóa. |
| s02-16 | $(h_i+1)(t_S+t_T)$; lá ≤ 1 000: 100 + 10 + 1 | Mỗi mức đọc một nút, cộng một khối bản ghi; khóa vắng thì $h_i$ khối. | $n=20$, "1 000", "÷10": **không rút ra được (lec12-s02-16)**. |
| s02-17 | $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | (1) gốc tới lá đầu; (2) các lá giữa; (3) lá cuối. Ví dụ $3_a+1_c+1_d=5\le6$, chỉ số a, c, d trỏ về các bước của s02-09. | Vì sao (2) chia cho $\lceil(n-1)/2\rceil$; $m$ là gì (nhãn đã mất chữ "m khóa khớp"): **không rút ra được (lec12-s02-17)**. |
| s02-17 | $(4+m)\cdot4{,}1\le44\iff m\le6$ | Đi qua 4 nút, cộng $m$ lần đọc rời bản ghi, so với quét 44 ms. | "Một lá" là giả thiết gì; chỉ mục trên thuộc tính nào (`takes` đã xếp theo khóa chính); $m\ge7$ thì làm gì: **không rút ra được (lec12-s02-17)**. |
| s02-17b | 2 khối thay 5 | Đệm 3 mức trên thì chỉ đọc lá và bản ghi. | Không có công thức $2(t_S+t_T)$, không có bộ nhớ. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| (1) Lý do $n=20$ | s02-16 | Vẫn ghi "(giả định)" | **Chưa.** |
| (1) Đếm 1 + 10 + 100 từ dưới lên | s02-16 | "lá ≤ 1 000: 100 + 10 + 1" | **Một phần, tốt về hướng.** Đã đếm từ lá lên, nhưng chưa có "10 000 / ≥ 10 khóa mỗi lá" và "÷ 10 mỗi mức". |
| (2) Khôi phục "một lá" | s02-17 | Đã khôi phục, ở cột "Chỉ mục" | **Làm được, nhưng đặt sai chỗ.** Mâu thuẫn được gỡ về hình thức; sinh viên đọc như tên một loại chỉ mục, không như giả thiết "khoảng nằm gọn trong lá đầu". |
| (2) Thuộc tính không phân cụm; "$m\ge7$ thì quét"; $b$ đầy đủ; chú thích (2); hình chuỗi lá | s02-17 | Không có; nhãn (2) còn mất "m khóa khớp" | **Chưa**, kèm một bước lùi nhỏ. |
| (3) s02-17b: công thức, lần đầu, bộ nhớ, CHÈN, hiện dần | s02-17b | Trang không đổi; s02-16 có ghi "đệm rỗng" | **Rất ít.** Ý "lần đầu" có ở s02-16 nhưng s02-17b không nhắc. |
| (4) Lý do mức đáy dày; "16,4 ms"; dòng cho `takes` | s02-04 | Không đổi | **Chưa.** |
| (5) "≤ 2·3 + 1"; hình thẻ thừa đi lên; chi phí chèn ra ms; tính đúng TÌM-KHOẢNG; bộ nhớ | s02-12, s02-14 | Không đổi | **Chưa.** |
| (6) Phản ví dụ $n=3$; hiện dần | s02-15 | Không đổi | **Chưa.** |
| (7) Hình giải phẫu nút; mã mẫu và cột "dễ sai" | s02-07, s02-13 | Nửa trang vẫn trống; vẫn 5 dòng | **Chưa.** |
| (8) Câu chuyển ý; ý tưởng QUÉT; dòng ứng dụng; bất biến hiện dần; "lá thừa"; tiêu đề phụ 8,2 ms; gợi ý bài tập | s02-03, 02, 06, 09, 10, 00, 18 | Không đổi | **Chưa.** |

Nhận xét chung: hai vòng liền, phần lớn đề xuất bằng chữ (mỗi đề xuất chỉ một dòng) vẫn chưa được đưa vào trang. Phần "Góp ý theo trang" dưới đây vì vậy chỉ giữ những sửa đổi gỡ được chỗ "không rút ra được", và viết sẵn câu chữ để dán.

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | s01-06; s02-00 | Nhẹ: s02-00 không nêu ba yêu cầu (một khóa, khoảng, chèn), và ghi "tiến tới 10 ms" thay cho đích 8,2 ms. |
| Ví dụ | s01-07/08, dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | chỉ có ở s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ CSDL (chỉ mục mặc định cho khóa chính, phục vụ BETWEEN và ORDER BY, nhận chèn liên tục). |
| Tính chất | s02-01 … s02-05 | Đúng chỗ, có số liệu. Lệch nhỏ: s02-02 mang tên "Tính chất 2" nhưng phần lớn là mã giả hai thuật toán phụ; s02-04 đổi sang tệp $10^6$ bản ghi mà không quay lại `takes`; s02-05 không ra giá của việc "sắp lại". |
| Thuật toán phụ (vòng rút gọn) | QUÉT, TÌM-NHỊ-PHÂN-KHỐI (s02-02/03); chỉ mục nhiều mức (s02-04) | QUÉT thiếu câu ý tưởng. Chỉ mục nhiều mức có ý tưởng và độ phức tạp nhưng không có mã giả; CHỌN-CON ở s02-08 bao hàm nó nhưng không nói ra như vậy. |
| Ý tưởng | s02-06 | Tốt. |
| Định nghĩa | s02-07 | Đúng chỗ, nhưng chưa định nghĩa "bậc" và chưa giải thích $n\ge3$. |
| Mã giả, ví dụ ngay sau, hiện dần | TÌM s02-08 → s02-09; CHÈN s02-10/11 → s02-12 | **Đúng.** |
| Cài đặt | s02-13 | Đúng chỗ nhưng mỏng: không có mã, không có điểm dễ sai. Mạch 3 và mạch 4 đều có bảng "điểm cần lưu ý" cụ thể hơn. |
| Đánh giá | s02-14 … s02-17 | **Lệch:** (a) không có tính đúng TÌM-KHOẢNG; (b) chèn chỉ có số lần ghi, không có số lần đọc, không ra ms; (c) không có bộ nhớ (độ đầy ≥ 50 %), dù bài tập s02-18 hỏi đúng về độ đầy; (d) không có trường hợp tốt nhất, xấu nhất, trung bình cho chèn; (e) giả thiết "một lá" ở s02-17 chưa được phát biểu như một giả thiết. |
| Cải tiến | s02-17b | Có ý tưởng, mã giả, số đo. Thiếu công thức độ phức tạp, bộ nhớ, và tác động lên CHÈN. |
| Hiện dần | s02-03, s02-09, s02-12 | **Lệch:** s02-04, 14, 15, 16, 17, 17b hiện cùng lúc. s02-15 (cây 4 → 8 → 16) và s02-17b (hai làn) rất hợp để hiện dần. |
| Bài tập cuối mạch | s02-18 | Đúng chỗ; thiếu dòng nhắc TÁCH-LÁ và độ đầy. |

---

## Góp ý theo trang (xếp theo ưu tiên)

### 1. lec12-s02-17: phát biểu "một lá" thành giả thiết, và trả lại nhãn $m$

- Bỏ "một lá" khỏi cột "Chỉ mục": dòng bảng chỉ còn "không phân cụm | không xếp | tới $m(t_S+t_T)$".
- Ngay dưới dòng `takes`, ghi: "Giả thiết: $m$ khóa khớp và khóa dừng cùng nằm ở lá đầu ⇒ chỉ đọc $h_i=4$ nút. Tràn sang lá kế: $(5+m)\cdot4{,}1\le44\iff m\le5$." Như vậy s06-01 và s06-02 có chỗ dựa rõ ràng.
- Nhãn (2): "lá giữa: toàn khóa khớp, mỗi lá ≥ ⌈(n−1)/2⌉ khóa". Nhãn này giải thích luôn vì sao chia, và khôi phục nghĩa của $m$.
- **[mới]** Thêm thuộc tính: "`takes` đã xếp theo khóa chính (s01-04b) ⇒ chỉ mục không phân cụm phải trên thuộc tính khác, ví dụ grade". Thêm luôn "$m\ge7$: quét rẻ hơn".
- **[mới]** Thêm một dòng phân cụm cho `takes`: "một sinh viên, $m=8$: $4+\lfloor8/10\rfloor+1=5$ nút $+\,t_S+2t_T$ = 24,7 ms". s06-02 trích đúng số này nhưng mạch 2 chưa tính ở đâu.
- **Hình chuỗi lá, hiện dần bốn lượt:**
  1. đường từ gốc tới lá đầu, nhãn (1);
  2. các lá giữa tô đậm, nhãn (2), ghi "≥ ⌈(n−1)/2⌉ khóa khớp mỗi lá";
  3. lá cuối, nhãn (3), có khóa > ub bị gạch;
  4. hai cách lấy bản ghi: phân cụm là một mũi tên tới dải $b$ khối liền (một ô định vị lam, $b$ lát cam); không phân cụm là $m$ mũi tên tới $m$ khối rời ($m$ ô 4,1 ms).

### 2. lec12-s02-16: hoàn tất cách đếm, và nói vì sao $n=20$

- **[mới] Lý do $n=20$, suy được từ s01-02:** "Mục chỉ mục = khóa ghép (ID, course_id, sec_id, semester, year) + con trỏ, gần bằng một bản ghi `takes` (25 bản ghi/khối) ⇒ khoảng 20 mục/khối. Khóa ngắn như ID: $n\approx100$ (s02-06)."
- **Hoàn tất cách đếm:** "lá ≥ ⌈19/2⌉ = 10 khóa ⇒ ≤ 10 000/10 = 1 000 lá; nút trong ≥ ⌈20/2⌉ = 10 con ⇒ mức 3 ≤ 100, mức 2 ≤ 10, gốc 1".
- **Hình "kim tự tháp", đặt vào khoảng trống một phần ba trên trang:**
  - bốn tầng nằm ngang: gốc 1 · mức 2 ≤ 10 · mức 3 ≤ 100 · lá ≤ 1 000; giữa các tầng ghi "÷10";
  - ba tầng trên nằm trong khung tím nét đứt "bộ đệm ≤ 111 khối", cùng màu với khung ở s02-17b;
  - bên phải mỗi tầng ghi tỉ lệ truy vấn đi qua một nút của tầng đó: 100 %, ~10 %, ~1 %, ~0,1 %.

  Hình này trả lời luôn câu "vì sao chỉ giữ nút trong".

### 3. lec12-s02-04: nối với `takes` và giải thích vì sao B+-Tree chậm hơn **[mới]**

Sinh viên dễ tự tính chỉ mục thưa cho `takes`: 400 mục, tức 4 khối, cộng 1 gốc, tức 2 mức + 1 khối dữ liệu = 3 lần đọc, 12,3 ms. Con số này nhanh hơn B+-Tree (20,5 ms, s02-16). Cần nói thẳng ở s02-04, hoặc ở s02-16:

> "`takes`: chỉ mục thưa tĩnh 2 mức + 1 khối = 12,3 ms, nhưng hỏng khi chèn (s02-05). B+-Tree dày, nút chỉ đầy từ nửa, nên cao hơn (20,5 ms). Đó là giá của chèn tại chỗ; s02-17b lấy lại bằng bộ đệm."

Thêm vào đó:
- lý do mức đáy dày: "tệp không xếp theo khóa này ⇒ mỗi bản ghi cần một mục";
- đổi "12,3 ms, chưa kể khối dữ liệu" thành "3 mức + 1 khối dữ liệu = 16,4 ms", cho cùng cách đếm với s02-09 và s02-16.

### 4. lec12-s02-14 (và s02-07, s02-12): hoàn tất phần đánh giá chèn

- **[mới] Lý do $n\ge3$ nằm sẵn ở đây.** Thêm dòng "TÁCH-NÚT-TRONG: nửa phải $\lfloor(n+1)/2\rfloor\ge2$ con ⟺ $n\ge3$". Ở s02-07, sau "Bậc $n\ge3$" thêm "(vì sao: s02-14)", và thêm "bậc $n$ = số con trỏ tối đa của một nút" (s07-01 đã dùng đúng câu này).
- **Chi phí chèn cho `takes` ($h_i=4$):** "đọc 4 nút; ghi 1 tới 9 nút; tốt nhất $(4+1)\cdot4{,}1=20{,}5$ ms, xấu nhất $(4+9)\cdot4{,}1=53{,}3$ ms. Sắp lại tệp ≈ đọc và ghi 400 khối." Đưa số "sắp lại" này vào kết luận s02-05 luôn.
- **Bộ nhớ:** "mỗi nút khác gốc đầy ≥ 50 % ⇒ ≤ 1 000 lá cho 10 000 khóa". Dòng này cũng là cầu nối sang bài tập s02-18.
- **Tính đúng TÌM-KHOẢNG:** "mọi khóa ở lá, lá nối tăng ⇒ đi ngang từ lá của lb không bỏ sót; dừng ở khóa đầu tiên > ub".
- **s02-12:** đổi "ghi 5 nút ≤ 7" thành "ghi 5 nút ≤ 2·3 + 1 = 7 (cả gốc tách, s02-14)".
- **Hình "thẻ thừa đi lên":** một cột ba mức ($h_i=3$):
  - lá "4 > 3" tách 2 | 2, ghi 2;
  - nút trong "5 > 4" tách 3 | 2, ghi 2;
  - gốc tách, ghi 2; gốc mới ghi 1;
  - tổng 7.

  Đặt cạnh trường hợp Lamport, dừng ở gốc: 2 + 2 + 1 = 5.

### 5. lec12-s02-15: vẽ phản ví dụ $n=3$, hiện dần

- Thêm cây thứ tư, nhỏ, màu xám: "$n=3$: gốc 2 con, mỗi nút trong 2 con, 4 lá mỗi lá 1 khóa ⇒ $N=4$, $h_i=3>\lceil\log_24\rceil=2$: định lý sai, nên cần $n\ge4$". Ghi thêm "$h_i=1$ (gốc là lá): hiển nhiên; công thức dùng cho $h_i\ge2$".
- Hiện dần theo thứ tự:
  1. cây 4 → 8 → 16 khóa;
  2. (1), (2), (3) lần lượt sáng lên trên cây $h_i=4$;
  3. bất đẳng thức, rồi bước lấy log;
  4. phản ví dụ $n=3$;
  5. số kiểm.

### 6. lec12-s02-17b: đủ vòng rút gọn

- Công thức: "có đệm: $2(t_S+t_T)=8{,}2$ ms, không phụ thuộc $h_i$; khóa vắng: 1 lần đọc".
- Nhắc lần đầu: "đệm rỗng: 5 khối (s02-16); đệm ấm dần, từ đó 2 khối". Có thể thêm làn thứ ba, mờ, nhãn "lần đầu".
- Bộ nhớ: "≤ 111 khối". Với CHÈN: "tách nút trong thì sửa bản trong đệm rồi ghi xuống đĩa".
- Với khoảng không phân cụm: "$(1+m)\cdot4{,}1\le44\iff m\le9$".
- Hiện dần bốn lượt: mã ĐỌC-NÚT → hàng 5 ô → làn đệm rỗng → làn đệm 3 mức kèm vạch 10 ms và kết luận.

### 7. lec12-s02-07, lec12-s02-13: dùng nửa trang đang trống

- **s02-07, hình giải phẫu nút ($n=4$):**
  - nút trong `P₁ | K₁ | P₂ | K₂ | P₃ | K₃ | P₄`, dưới mỗi $P_j$ ghi khoảng $[K_{j-1},K_j)$, hai đầu ghi $K_0=-\infty$, $K_p=+\infty$. Định nghĩa luôn $p$ = số con trỏ của nút; s02-08 hiện dùng $K_p$ mà không định nghĩa $p$;
  - lá `K₁→bản ghi | K₂→bản ghi | K₃→bản ghi | Pₙ→lá kế`;
  - thêm thu nhỏ cây của s02-06, mỗi lá ghi số khóa, để cột "$n=4$, cây" kiểm được ngay trên trang.
- **s02-13:** thêm 8–10 dòng mã `tach_la` hoặc `chen_vao_cha`, và cột "dễ sai":
  - nút tạm có $n$ khóa hoặc $n+1$ con trỏ, chỉ tồn tại trong bộ nhớ;
  - quên nối con trỏ lá kế khi tách;
  - chỉ số trong mã giả tính từ 1, trong Python tính từ 0;
  - khóa trùng thì ghép định danh bản ghi vào khóa;
  - có đệm thì sửa cả bản trong đệm.

### 8. Sửa nhẹ, mỗi chỗ một dòng

- **lec12-s02-06, lec12-s02-10 [mới]:** đổi "nút đầy thì tách đôi" và "lá đầy thì tách đôi" thành "nút **thừa** (lá $n$ khóa, nút trong $n+1$ con) thì tách đôi". Chữ "đầy" ($n-1$ khóa) khiến sinh viên tách sớm một khóa, trái với mã giả và với s02-14.
- **lec12-s02-06:** thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL cho khóa chính; phục vụ truy vấn điểm, khoảng (BETWEEN, ORDER BY) và chèn liên tục". Đổi "thực tế n ≈ 100" thành "n = 4 để vẽ; thực tế n ≈ 100 (khóa ngắn), 20 (khóa ghép của `takes`)".
- **lec12-s02-03:** thêm câu chuyển ý: "36,9 > 10 ms: mỗi lần đọc mới loại một nửa; muốn ít lần đọc hơn, mỗi lần đọc phải loại nhiều hơn → tính chất 3". Ghi "4,4 (quét 4 khối, s01-08)".
- **lec12-s02-02:** câu ý tưởng cho QUÉT ("một lần định vị, đọc liền mọi khối"); trường hợp trung bình khi tìm theo khóa chính ≈ $b_r/2$ khối.
- **lec12-s02-01 … s02-05 [mới, trực quan]:** ở góc phải mỗi trang tính chất, đặt một "thước ms" thu nhỏ, lấy từ làn ở s01-04b: 44 → 36,9 → 12,3 (chỉ mục tĩnh) → hỏng khi chèn. Tô vị trí mà tính chất của trang vừa tạo ra, để sinh viên thấy mỗi tính chất đẩy con số đi đâu.
- **lec12-s02-09:** biến khung "nếu có, Katz ở đây" thành bất biến hiện dần: khung nét đứt thu nhỏ qua ba lượt, từ cả cây xuống cây con trái rồi xuống lá Gold, Katz, Kim. Gắn chữ "bất biến TÌM-LÁ (s02-14)".
- **lec12-s02-00:** đổi tiêu đề phụ thành "… B+-Tree ghép bốn tính chất; giữ nút trong ở bộ đệm thì còn 8,2 ms".
- **lec12-s02-18:** thêm gợi ý: "TÁCH-LÁ (s02-11) giữ ⌈n/2⌉ khóa đầu; khóa mới luôn vào lá cuối".

---

## Ưu tiên sửa

1. **lec12-s02-17:** chuyển "một lá" thành giả thiết; nhãn (2) có $m$; thuộc tính không phân cụm; "$m\ge7$ thì quét"; dòng phân cụm 24,7 ms; sau đó thêm hình chuỗi lá.
2. **lec12-s02-16:** lý do $n=20$, suy từ s01-02; "10 000 / 10 = 1 000 lá, ÷10 mỗi mức"; hình kim tự tháp.
3. **lec12-s02-04 (và s02-16):** dòng cho `takes`, và câu giải thích vì sao B+-Tree (20,5 ms) chậm hơn chỉ mục tĩnh (12,3 ms).
4. **lec12-s02-14:** lý do $n\ge3$; chi phí chèn ra ms; bộ nhớ; tính đúng TÌM-KHOẢNG. **lec12-s02-12:** "≤ 2·3 + 1".
5. **lec12-s02-15:** cây phản ví dụ $n=3$; hiện dần.
6. **lec12-s02-17b:** công thức, bộ nhớ, CHÈN; hiện dần.
7. **lec12-s02-07, lec12-s02-13:** hình giải phẫu nút, định nghĩa "bậc"; mã mẫu.
8. Các sửa nhẹ ở mục 8, trước hết là "đầy" → "thừa" (s02-06, s02-10) và dòng ứng dụng (s02-06).

## Chấm điểm

Mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu" ở lec12-s02-04, 05, 07, 15, 16 và 17. Vì vậy ba tiêu chí có điều kiện chưa thể từ 9 trở lên.

So với vòng trước:
- Mâu thuẫn ở s02-17 đã được gỡ về hình thức, nên "Liên kết ví dụ–toán" trở lại 8,5. Điểm này chưa lên cao hơn vì giả thiết "một lá" đặt sai chỗ và nhãn $m$ đã mất.
- s02-16 tiến được nửa bước trong cách đếm, nhưng chưa đủ để đổi điểm.
- Các tiêu chí khác giữ nguyên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
