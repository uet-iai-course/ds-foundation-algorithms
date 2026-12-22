# Nhận xét của Claude CLI (thay Codex): mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree", Bài 12 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `c5370f9`; 20 trang (lec12-s02-00, lec12-s02-01, lec12-s02-02, lec12-s02-03, lec12-s02-04, lec12-s02-05, lec12-s02-06, lec12-s02-07, lec12-s02-08, lec12-s02-09, lec12-s02-10, lec12-s02-11, lec12-s02-12, lec12-s02-13, lec12-s02-14, lec12-s02-15, lec12-s02-16, lec12-s02-17, lec12-s02-17b, lec12-s02-18).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach2-gd3-2026-12-22-vong7.md`.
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
# Nhận xét bản sau chỉnh sửa: Mạch 2 "Tìm bản ghi theo khóa trên đĩa và B+-Tree" (lec12-s02-00 … lec12-s02-18, 20 trang)

Tôi đã xem đủ 20 ảnh trang và đọc `mach.md`, `nhan-xet-truoc.md`, `cac-mach-khac.md`.

## Tóm tắt

So với bản mà `nhan-xet-truoc.md` mô tả, vòng này chỉ có **một thay đổi**. Thay đổi này làm đúng và gọn:

- **lec12-s02-06:** "nút đầy thì tách đôi" đổi thành "**nút thừa thì tách đôi**".
- **lec12-s02-10:** "lá đầy thì tách đôi" đổi thành "**lá có $n$ khóa thì tách đôi**, đưa một khóa lên cha".

Nhờ vậy, cách gọi tên đã thống nhất từ s02-06 ("thừa") qua s02-10 ("$n$ khóa"), s02-12 ("thừa 1") đến s02-14 ("chỉ nút đang xét thừa một mục"). Sinh viên không còn bị dẫn tới chỗ tách sớm một khóa. Đây là mục cuối trong danh sách ưu tiên lần trước (mục 8).

Bảy nhóm đề xuất còn lại vẫn chưa được làm, kể cả ba ưu tiên đầu: s02-17, s02-16, s02-04. Các trang s02-00, 02, 03, 04, 05, 07, 09, 12, 13, 14, 15, 16, 17, 17b, 18 giống hệt bản trước. Vì vậy những chỗ "không rút ra được từ trang chiếu" vẫn còn nguyên.

Khung mạch vẫn tốt:
- bốn tính chất có số liệu, được ghép thành B+-Tree bằng các huy hiệu ①–④;
- mã giả có hàm con đặt tên, và CHÈN-VÀO-CHA gọi lại chính nó;
- ba ví dụ chạy tay hiện dần, đặt ngay sau mã giả (s02-03, s02-09, s02-12);
- hình cây 4 → 8 → 16 khóa minh họa chứng minh cận chiều cao;
- mạch khép lại bằng hai làn cùng tỉ lệ, 20,5 → 8,2 ms.

Vòng này có thêm vài phát hiện, đánh dấu **[mới]**:
1. $n=20$ xuất hiện lần đầu ở s02-15, sớm hơn chữ "giả định" ở s02-16.
2. Ba cây bậc 4 ở s02-15 đạt **đúng bằng** cận, nhưng trang không nói ra.
3. Có thể giải thích "B+-Tree cao hơn chỉ mục tĩnh" bằng chính số liệu của s02-04: $\lceil\log_{50}10^6\rceil=4>3$.
4. Mã giả TÌM-KHOẢNG đọc thêm lá d ở s02-09 dù đã gặp $K=ub$; đây chính là nguồn của số hạng (3) ở s02-17.
5. Ở s02-05, mũi tên đè lên chữ "khối 2 đầy".

Để gỡ các chỗ chặn điểm, tôi gom thành một **gói sửa tối thiểu** gồm khoảng 10 dòng chữ, có câu chữ viết sẵn (mục "Góp ý theo trang", phần A).

---

## Kể lại như sinh viên

*Tôi chỉ đọc ảnh và chữ trên 20 trang. Từ mạch 1, tôi đã biết:*
- *$t_S=4$ ms, $t_T=0{,}1$ ms;*
- *`takes` có 10 000 bản ghi, 25 bản ghi một khối, 400 khối, xếp theo khóa chính;*
- *mục tiêu là 10 ms mỗi truy vấn; bốn làn 44 / 36,9 / 20,5 / 8,2 ms (s01-04b);*
- *ví dụ 76766 trên bảng giảng viên 4 khối: quét 4,4 ms, tìm nhị phân 12,3 ms.*

### 1. Ý đồ của phần này

Bảng `takes` nằm trên đĩa và vẫn nhận thêm bản ghi. Ta cần tìm theo một khóa hoặc một khoảng khóa trong khoảng 10 ms, trong khi quét mất 44 ms và tìm nhị phân mất 36,9 ms.

Phần này rút ra bốn tính chất:
1. định vị đắt gấp 40 lần truyền;
2. tệp xếp theo khóa thì mỗi lần so loại được một phía;
3. một khối chứa khoảng 100 mục, nên mỗi lần đọc chọn được một trong 100 nhánh;
4. chèn làm tệp lệch thứ tự.

Bốn tính chất ghép thành B+-Tree. Sau đó mạch đi qua: tìm điểm và tìm khoảng; chèn có tách nút; tính đúng; cận chiều cao; chi phí 20,5 ms khi đệm rỗng. Cuối cùng là giữ nút trong ở bộ đệm, còn 8,2 ms.

Tôi kể lại được hướng đi. Chỗ hẫng vẫn như cũ. Sau s02-04, tôi tự tính chỉ mục thưa cho `takes`: 400 mục, tức 4 khối, cộng 1 gốc. Như vậy là 2 mức cộng 1 khối dữ liệu, 12,3 ms. Thế mà B+-Tree ở s02-16 tốn 20,5 ms. Vì sao cấu trúc "tốt hơn" lại chậm hơn: **không rút ra được từ trang chiếu (lec12-s02-04, lec12-s02-16)**.

### 2. Các phương pháp

**QUÉT (lec12-s02-02)**
- *Ý tưởng:* trang không có câu ý tưởng riêng. Tôi tự suy ra: định vị một lần, rồi đọc liền mọi khối.
- *Từng bước:* định vị tới khối 1; đọc lần lượt từng khối, xuất bản ghi thỏa; nếu tìm theo khóa chính thì dừng khi đã thấy.
- *Vì sao giải được:* chỉ một lần định vị (tính chất 1).
- *Vai trò:* mốc 44 ms, trường hợp xấu nhất. Trường hợp trung bình không có trên trang.

**TÌM-NHỊ-PHÂN-KHỐI (lec12-s02-02, lec12-s02-03)**
- *Ý tưởng:* đọc khối giữa, so $v$ với khoảng khóa của khối, bỏ nửa không chứa $v$.
- *Từng bước:* giữ đoạn khối [lo, hi]; mỗi vòng đọc khối giữa. Nếu $v$ nằm trong khoảng khóa của khối thì tìm trong khối rồi xong; nếu $v$ nhỏ hơn khóa nhỏ nhất thì kéo hi xuống; ngược lại đẩy lo lên.
- *Ví dụ 76766:* ba ngoặc co dần với các nhãn ①②③ giúp tôi kể lại trọn. Bất biến "khối chứa $v$ thuộc [lo, hi]" hiện ở lượt bấm 4.
- *Khác QUÉT:* đọc ít khối hơn, nhưng mỗi khối tốn một lần định vị. Với 4 khối thì thua quét, với 400 khối thì thắng, nhưng vẫn là 36,9 ms, xa mục tiêu 10 ms.
- *Chỗ trống:* trang không có câu nối sang tính chất 3, kiểu "muốn ít lần đọc hơn thì mỗi lần đọc phải loại nhiều hơn một nửa".

**Chỉ mục thưa, chỉ mục nhiều mức (lec12-s02-04)**
- *Ý tưởng:* mỗi lần đọc một khối chỉ mục, chọn một trong 100 nhánh thay vì một trong 2.
- *Từng bước:* trong khối chỉ mục, lấy mục có khóa lớn nhất ≤ $v$ rồi đi xuống khối mà mục đó trỏ tới. Ví dụ 58583 đi theo mục (45565, 3) tới khối 3.
- *Vì sao giải được:* 3 lần đọc thay cho 14.
- **Không rút ra được từ trang chiếu (lec12-s02-04):**
  - vì sao mức đáy là chỉ mục **dày**, trong khi định nghĩa ngay trên trang nói chỉ mục thưa chỉ cần một mục mỗi khối;
  - với `takes` thì tốn bao nhiêu;
  - vì sao trang này ghi "chưa kể khối dữ liệu", trong khi s02-09 và s02-16 đều cộng khối bản ghi.

**Khối tràn (lec12-s02-05)**
- Kể lại được trọn: khối 2 đầy nên 32222 vào khối tràn ở cuối tệp; tìm nhị phân báo "không có" ở khối 2, phải theo con trỏ, mất thêm 4,1 ms.
- **Không rút ra được từ trang chiếu (lec12-s02-05):** "sắp lại" tệp tốn bao nhiêu. Thiếu số này thì tôi không so được với giá của việc tách nút.

**B+-Tree: TÌM-LÁ, CHỌN-CON, TÌM (lec12-s02-06 … lec12-s02-09)**
- *Ý tưởng:* mỗi nút là một khối và có tới $n$ con; nút trong hoạt động như chỉ mục thưa; lá giữ mọi khóa và nối với nhau; nút **thừa** thì tách đôi. Câu "thừa" đã khớp với mã giả.
- *Từng bước:* từ gốc, ở mỗi nút trong chọn con có khoảng chứa $v$, đọc con đó và ghi nó vào "đường". Tới lá thì tìm khóa bằng $v$; có thì trả con trỏ bản ghi, không có thì trả "không có".
- *Ví dụ Katz:* "< Mozart", rồi "≥ Gold", rồi trả P₂. Khung "nếu có, Katz ở đây" cho tôi thấy bất biến. Tổng 4 lần đọc, 16,4 ms.
- *Khác chỉ mục nhiều mức:* tách nút thay cho khối tràn; lá nối nhau nên tìm khoảng được.
- **Không rút ra được từ trang chiếu (lec12-s02-07):**
  - "bậc $n$" là gì; trang chỉ cho hiểu ngầm qua "nút tới $n$ con";
  - vì sao định nghĩa đòi $n\ge3$, còn định lý ở s02-15 lại đòi $n\ge4$.

**TÌM-KHOẢNG (lec12-s02-08, lec12-s02-09)**
- *Ý tưởng:* đi xuống lá chứa lb, rồi đi ngang dọc chuỗi lá.
- *Từng bước:* quét khóa của lá theo thứ tự tăng, xuất các khóa ≥ lb, dừng ở khóa đầu tiên > ub; hết lá thì sang lá kế.
- *Ví dụ [El Said, Kim]:* kể lại được theo các bước a–d.
- *Thắc mắc:* khóa ở lá khác nhau (s02-07), vậy gặp Kim = ub sao không dừng luôn, mà phải đọc lá Mozart (bước d)? Trang không nói.

**CHÈN, CHÈN-VÀO-CHA, TÁCH-LÁ, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (lec12-s02-10 … lec12-s02-12)**
- *Ý tưởng:* đặt khóa vào lá; nút nào thừa một mục thì tách đôi và đưa một khóa lên cha; lặp lại dọc đường đi lên.
- *Từng bước:*
  - tìm lá và nhớ đường đi;
  - lá còn chỗ thì ghi rồi dừng;
  - lá có $n$ khóa thì tách: lá cũ giữ nửa đầu, lá mới nhận nửa sau, khóa đầu của lá mới được **chép** lên cha;
  - cha có $n+1$ con trỏ thì tách tại $K_t$, và $K_t$ được **chuyển** lên;
  - nút vừa tách là gốc thì tạo gốc mới.
- *Hình hai sơ đồ (s02-11):* thấy ngay khác biệt giữa chép và chuyển.
- *Ví dụ Lamport (s02-12):* kể lại được từng hàng; đáp án Gold.
- *Chỗ hẫng:* số 7 trong "ghi 5 nút ≤ 7" (s02-12) chỉ hiểu được sau khi đọc s02-14.

**ĐỌC-NÚT, đệm nút trong (lec12-s02-17b)**
- *Ý tưởng:* nút trong ít, vừa bộ đệm, nên chỉ còn phải đọc lá và khối bản ghi.
- *Từng bước:* nút đã ở bộ đệm thì trả ngay; chưa có thì đọc từ đĩa, và giữ lại nếu là nút trong.
- *Vì sao giải được:* hai làn cùng tỉ lệ cho thấy 5 ô còn 2 ô, nằm trái vạch 10 ms.
- **Không rút ra được từ trang chiếu (lec12-s02-15, lec12-s02-16, lec12-s02-17b):**
  - vì sao $n=20$;
  - vì sao lá ≤ 1 000 và mỗi mức chia 10;
  - vì sao chỉ giữ nút trong mà không giữ lá;
  - 111 nút chiếm bao nhiêu bộ nhớ;
  - khi CHÈN tách một nút trong thì bản trong bộ đệm được xử lý thế nào.

### 3. Các công thức chính

| Trang | Công thức | Kể lại bằng lời | Thiếu |
|---|---|---|---|
| s02-01 | $400\cdot0{,}1+1\cdot4=44$; $400\cdot0{,}1+400\cdot4=1\,640$; $t_S+t_T=41t_T$ | Truyền 400 khối mất 40 ms, cộng 1 hoặc 400 lần định vị, mỗi lần 4 ms. Màu số khớp màu thanh. | Đủ. |
| s02-02 | $t_S+b_rt_T$ | Một lần định vị, cộng truyền mọi khối. | Trường hợp trung bình. |
| s02-03 | $(\lfloor\log_2b_r\rfloor+1)(t_S+t_T)$ | (1) số vòng chia đôi, nhân (2) giá một lần đọc rời. | Đủ, nhưng thiếu câu "36,9 > 10" để chuyển ý. |
| s02-04 | $\lceil\log_{100}10^6\rceil=3$; $14\cdot4{,}1>3\cdot4{,}1$ | Mỗi mức chia 100 nhánh nên 3 mức; tìm nhị phân trên 10 000 khối chỉ mục cần 14 lần đọc. | Vì sao mức đáy dày; con số cho `takes`: **không rút ra được (lec12-s02-04)**. |
| s02-07 | $\lceil(n-1)/2\rceil..n-1$ khóa; $\lceil n/2\rceil..n$ con | Mỗi nút khác gốc đầy ít nhất một nửa. | Nghĩa của "bậc"; vì sao $n\ge3$: **không rút ra được (lec12-s02-07)**. |
| s02-09 | $4\cdot4{,}1=16{,}4$ | 3 nút cộng 1 khối bản ghi. | Đủ. |
| s02-12 | $t=\lceil5/2\rceil=3$; $5=2+2+1\le7$ | Nút tạm 5 con giữ 3 con; ghi 2 lá, 2 nút trong, 1 gốc. | Số 7 chưa có nguồn trên trang. |
| s02-14 | $\lfloor n/2\rfloor\ge\lceil(n-1)/2\rceil$; $\lfloor(n+1)/2\rfloor\ge\lceil n/2\rceil$; ghi 1 tới $2h_i+1$ | Nửa nhỏ hơn sau khi tách vẫn đủ tối thiểu; mỗi mức tách ghi 2 nút, gốc mới ghi 1. | Số lần đọc khi chèn, thời gian ra ms, bộ nhớ. |
| s02-15 | $N\ge2\lceil n/2\rceil^{h_i-2}\lceil(n-1)/2\rceil>\lceil n/2\rceil^{h_i-1}$ | (1) gốc ít nhất 2 con; (2) mỗi mức nút trong nhân ít nhất $\lceil n/2\rceil$; (3) mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa. Hình 4 → 8 → 16 khớp với từng thừa số. | Dòng "$n=3$: $h_i=3>\lceil\log_24\rceil$" dùng cây nào; $n=20$ lấy từ đâu: **không rút ra được (lec12-s02-15)**. |
| s02-16 | $(h_i+1)(t_S+t_T)$; lá ≤ 1 000: 100 + 10 + 1 | Mỗi mức đọc một nút, cộng một khối bản ghi. | $n=20$; "1 000"; "÷10": **không rút ra được (lec12-s02-16)**. |
| s02-17 | $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | (1) gốc tới lá đầu; (2) các lá giữa; (3) lá cuối. Chỉ số a, c, d trỏ về các bước ở s02-09. | Vì sao (2) chia cho $\lceil(n-1)/2\rceil$; $m$ là gì: **không rút ra được (lec12-s02-17)**. |
| s02-17 | $(4+m)\cdot4{,}1\le44\iff m\le6$ | Đi qua 4 nút, cộng $m$ lần đọc rời bản ghi, so với quét 44 ms. | Công thức ngay trên cho $4+0+1=5$ nút, không phải 4. "Một lá" là giả thiết gì; chỉ mục trên thuộc tính nào: **không rút ra được (lec12-s02-17)**. |
| s02-17b | 2 khối thay 5 | Đệm 3 mức trên thì chỉ đọc lá và bản ghi. | Thiếu công thức $2(t_S+t_T)$ và bộ nhớ. |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước (ưu tiên) | Trang | Hiện trạng | Đánh giá |
|---|---|---|---|
| (1) "Một lá" thành giả thiết; nhãn $m$; thuộc tính không phân cụm; dòng phân cụm 24,7 ms; hình chuỗi lá | s02-17 | Không đổi | **Chưa.** |
| (2) Lý do $n=20$; "10 000/10 = 1 000 lá, ÷10"; hình kim tự tháp | s02-16 | Không đổi | **Chưa.** |
| (3) Dòng cho `takes`; vì sao B+-Tree chậm hơn chỉ mục tĩnh; lý do mức đáy dày | s02-04 | Không đổi | **Chưa.** |
| (4) Lý do $n\ge3$; chi phí chèn ra ms; bộ nhớ; tính đúng TÌM-KHOẢNG; "≤ 2·3 + 1" | s02-14, s02-12 | Không đổi | **Chưa.** |
| (5) Phản ví dụ $n=3$; hiện dần | s02-15 | Không đổi | **Chưa.** |
| (6) Công thức, bộ nhớ, CHÈN; hiện dần | s02-17b | Không đổi | **Chưa.** |
| (7) Hình giải phẫu nút, định nghĩa "bậc"; mã mẫu, cột "dễ sai" | s02-07, s02-13 | Nửa trang vẫn trống | **Chưa.** |
| (8a) "đầy" → "thừa" | s02-06, s02-10 | "nút thừa thì tách đôi"; "lá có $n$ khóa thì tách đôi" | **Đã làm, tốt.** Câu ở s02-10 còn cụ thể hơn đề xuất. Chỉ còn thiếu vế nút trong ("nút trong $n+1$ con"); vế này hiện chỉ nằm trong mã giả. |
| (8b–h) Câu chuyển ý ở s02-03; ý tưởng QUÉT; dòng ứng dụng; bất biến hiện dần ở s02-09; tiêu đề phụ 8,2 ms; gợi ý bài tập; thước ms | s02-00, 02, 03, 06, 09, 18 | Không đổi | **Chưa.** |

Nhận xét chung: ba vòng liền, các đề xuất gỡ chỗ "không rút ra được" đều chưa vào trang. Phần lớn chỉ là **một dòng chữ** mỗi chỗ. Vì vậy phần góp ý dưới đây tách riêng một gói chữ tối thiểu (A) khỏi các sửa về hình và hiện dần (B).

---

## Đối chiếu trình tự NT-DSFA-14

| Bước | Vị trí | Lệch |
|---|---|---|
| Bài toán | s01-06; s02-00 | Nhẹ: s02-00 không nêu đủ ba yêu cầu (một khóa, khoảng, chèn), và ghi "tiến tới 10 ms" thay cho đích 8,2 ms. |
| Ví dụ | s01-07/08, dùng lại ở s02-03 | Ổn. |
| Ứng dụng thực tế | chỉ có ở s01-10 | **Lệch:** mạch 2 không có câu nào về vai trò của B+-Tree trong hệ CSDL. |
| Tính chất | s02-01 … s02-05 | Đúng chỗ, có số liệu. Lệch nhỏ: s02-02 mang tên tính chất nhưng phần lớn là mã giả hai thuật toán phụ; s02-04 không quay lại `takes`; s02-05 không ra giá của việc "sắp lại". |
| Thuật toán phụ (vòng rút gọn) | QUÉT, TÌM-NHỊ-PHÂN-KHỐI (s02-02/03); chỉ mục nhiều mức (s02-04) | QUÉT thiếu câu ý tưởng. Chỉ mục nhiều mức có ý tưởng và độ phức tạp nhưng không có mã giả; s02-08 dùng lại ý này qua CHỌN-CON, tốt. |
| Ý tưởng | s02-06 | Tốt, và nay đã đúng chữ "thừa". |
| Định nghĩa | s02-07 | Chưa định nghĩa "bậc", chưa giải thích $n\ge3$; nửa trang trống. |
| Mã giả, ví dụ ngay sau, hiện dần | TÌM s02-08 → s02-09; CHÈN s02-10/11 → s02-12 | **Đúng.** |
| Cài đặt | s02-13 | Mỏng: không có mã, không có điểm dễ sai. Bảng ở s03-08 và s04-04 cụ thể hơn. |
| Đánh giá | s02-14 … s02-17 | **Lệch:** (a) không có tính đúng TÌM-KHOẢNG; (b) chèn chỉ có số lần ghi, không có số lần đọc, không ra ms; (c) không có bộ nhớ (độ đầy ≥ 50 %); (d) không có tốt nhất, xấu nhất, trung bình cho chèn và cho khoảng; (e) "một lá" chưa được phát biểu thành giả thiết; (f) $n=20$ dùng ở s02-15 trước khi được giới thiệu. |
| Cải tiến | s02-17b | Có ý tưởng, mã giả, hình. Thiếu công thức độ phức tạp, bộ nhớ, và tác động lên CHÈN. |
| Hiện dần | s02-03, s02-09, s02-12 | **Lệch:** s02-04, 14, 15, 16, 17, 17b hiện cùng lúc. |
| Bài tập cuối mạch | s02-18 | Đúng chỗ; thiếu dòng gợi ý. |

---

## Góp ý theo trang

### A. Gói chữ tối thiểu: gỡ các chỗ "không rút ra được"

Mỗi dòng dưới đây gỡ đúng một chỗ trong mục Kể lại.

1. **lec12-s02-17**
   - Dòng bảng thứ hai chỉ ghi "không phân cụm | không xếp | tới $m(t_S+t_T)$".
   - Ngay dưới dòng `takes`, thêm: "**Giả thiết:** $m$ khóa khớp và khóa dừng nằm trong lá đầu ⇒ chỉ đọc $h_i=4$ nút. Tràn sang lá kế: $(5+m)\cdot4{,}1\le44\iff m\le5$." Như vậy không còn vênh với công thức ngay phía trên ($4+0+1=5$).
   - Nhãn (2): "lá giữa: toàn khóa khớp, mỗi lá ≥ $\lceil(n-1)/2\rceil$ trong $m$ khóa khớp". Nhãn (3): "lá cuối: gặp khóa > ub".
   - Thêm: "`takes` đã xếp theo khóa chính ⇒ chỉ mục không phân cụm là trên thuộc tính khác, ví dụ grade; $m\ge7$: quét."
   - Thêm dòng phân cụm: "một sinh viên, $m=8$: $4+\lfloor8/10\rfloor+1=5$ nút $+\,t_S+2t_T$ = 24,7 ms". Con số này được trích ở s06-02 nhưng chưa được tính ở đâu.
2. **lec12-s02-15, chỗ dùng $n=20$ lần đầu, và lec12-s02-16:** "$n=20$: một mục là khóa ghép (ID, course_id, sec_id, semester, year) cộng con trỏ, gần bằng một bản ghi `takes` (25 bản ghi/khối) ⇒ khoảng 20 mục/khối." Ở s02-16, thay "lá ≤ 1 000: 100 + 10 + 1" bằng "lá ≥ ⌈19/2⌉ = 10 khóa ⇒ ≤ 10 000/10 = 1 000 lá; nút trong ≥ 10 con ⇒ ≤ 100, ≤ 10, 1".
3. **lec12-s02-04 [mới về cách giải thích]:** thêm hai dòng.
   - "`takes`: chỉ mục thưa tĩnh 4 khối + gốc ⇒ 2 mức + 1 khối dữ liệu = 12,3 ms, nhưng hỏng khi chèn (tính chất 4)."
   - "B+-Tree giữ chỗ trống để chèn tại chỗ, nút chỉ đầy từ nửa: với $n=100$, $10^6$ khóa: $\lceil\log_{50}10^6\rceil=4$ mức thay 3. Đó là giá của chèn tại chỗ; s02-17b lấy lại bằng bộ đệm."

   Hai dòng này trả lời câu "vì sao 20,5 > 12,3" bằng chính số liệu của trang. Thêm lý do mức đáy dày (hoặc đổi mức đáy thành thưa), và đổi "12,3 ms, chưa kể khối dữ liệu" thành "3 mức + 1 khối dữ liệu = 16,4 ms" cho cùng cách đếm với s02-09 và s02-16.
4. **lec12-s02-07:** "Bậc $n$: số con trỏ tối đa của một nút (lá: $n-1$ khóa + con trỏ lá kế). $n\ge3$: tách nút trong để mỗi nửa ≥ 2 con, vì $\lfloor(n+1)/2\rfloor\ge2\iff n\ge3$ (s02-14)." Thêm "$K_0=-\infty$, $K_p=+\infty$, $p$ = số con trỏ của nút", vì s02-08 dùng $K_p$ mà chưa định nghĩa $p$.
5. **lec12-s02-15:** "$n=3$: gốc 2 con, mỗi nút trong 2 con, 4 lá × 1 khóa ⇒ $N=4$, $h_i=3>\lceil\log_24\rceil=2$: định lý sai, nên cần $n\ge4$."
6. **lec12-s02-05:** "sắp lại = đọc và ghi cả 400 khối: $2(t_S+400t_T)\approx88$ ms mỗi lần, khóa bảng trong lúc đó." Như vậy có con số để so với tách nút ở s02-14.
7. **lec12-s02-17b:** "có đệm: $2(t_S+t_T)=8{,}2$ ms, không phụ thuộc $h_i$; giữ lá thì cần ≥ 1 000 khối, không vừa"; "CHÈN tách nút trong: sửa bản trong đệm rồi ghi xuống đĩa".
8. **lec12-s02-12:** "ghi 5 nút ≤ $2h_i+1$ = 7 (cả gốc tách, s02-14)".

### B. Hình và hiện dần (sau khi xong A)

**lec12-s02-17: hình chuỗi lá, hiện dần bốn lượt**
1. Đường từ gốc tới lá đầu, nhãn (1).
2. Các lá giữa tô đậm, nhãn (2), ghi "≥ ⌈(n−1)/2⌉ khóa khớp".
3. Lá cuối, nhãn (3), khóa > ub bị gạch.
4. Hai cách lấy bản ghi, vẽ cùng tỉ lệ với các làn ở s02-17b:
   - phân cụm: một ô định vị lam, rồi $b$ lát cam liền nhau;
   - không phân cụm: $m$ ô 4,1 ms rời nhau.

**lec12-s02-16: hình kim tự tháp, đặt vào một phần ba trang đang trống**
- Bốn tầng: gốc 1 · mức 2 ≤ 10 · mức 3 ≤ 100 · lá ≤ 1 000; giữa các tầng ghi "÷10".
- Ba tầng trên nằm trong khung tím nét đứt "bộ đệm ≤ 111 khối", cùng màu với khung ở s02-17b.
- Bên phải mỗi tầng ghi số nút. Hình cho thấy ngay vì sao giữ ba tầng trên thì rẻ, còn giữ lá thì đắt.

**lec12-s02-15 [mới]**
- Dưới ba cây 4 → 8 → 16 khóa, ghi "$\lceil\log_24\rceil=2$, $\lceil\log_28\rceil=3$, $\lceil\log_216\rceil=4$: cận chạm đúng $h_i$". Sinh viên thấy ngay rằng cây ít khóa nhất là trường hợp xấu nhất, và cận không thể tốt hơn.
- Thêm cây thứ tư, nhỏ, màu xám, cho $n=3$ (mục A5).
- Hiện dần theo thứ tự:
  1. ba cây;
  2. (1), (2), (3) lần lượt sáng lên trên cây $h_i=4$;
  3. bất đẳng thức, rồi bước lấy log;
  4. phản ví dụ $n=3$;
  5. hai số kiểm.

**lec12-s02-17b:** hiện dần bốn lượt: mã ĐỌC-NÚT → hàng 5 ô → làn đệm rỗng → làn đệm 3 mức kèm vạch 10 ms và kết luận. Có thể thêm làn thứ ba, mờ, nhãn "lần đầu: 5 ô; đệm ấm dần".

**lec12-s02-07: hình giải phẫu nút ($n=4$), đặt vào nửa trang trống**
- Nút trong `P₁ | K₁ | P₂ | K₂ | P₃ | K₃ | P₄`, dưới mỗi $P_j$ ghi khoảng $[K_{j-1},K_j)$, hai đầu ghi $-\infty$ và $+\infty$.
- Lá `K₁→bản ghi | K₂→bản ghi | K₃→bản ghi | P₄→lá kế`.
- Thu nhỏ cây của s02-06, mỗi lá ghi số khóa, để cột "$n=4$, cây" kiểm được ngay trên trang.

**lec12-s02-13:** thêm 8–10 dòng mã `tach_la` hoặc `chen_vao_cha`, và cột "dễ sai":
- nút tạm có $n$ khóa hoặc $n+1$ con trỏ, chỉ tồn tại trong bộ nhớ;
- quên nối con trỏ lá kế khi tách;
- chỉ số trong mã giả tính từ 1, trong Python tính từ 0;
- có bộ đệm thì sửa cả bản trong đệm.

**lec12-s02-14:** thêm bốn dòng:
- tính đúng TÌM-KHOẢNG: "mọi khóa ở lá, lá nối tăng ⇒ đi ngang từ lá của lb không bỏ sót";
- chi phí chèn cho `takes`: "đọc 4; ghi 1 tới 9; tốt nhất 20,5 ms, xấu nhất 53,3 ms";
- bộ nhớ: "mỗi nút khác gốc đầy ≥ 50 %";
- tách dòng bất biến "tìm" sang đúng chỗ, vì tiêu đề trang là "chèn".

### C. Sửa nhẹ

- **lec12-s02-10:** hoàn tất câu đã sửa: "lá có $n$ khóa, nút trong có $n+1$ con trỏ: tách đôi, đưa một khóa lên cha".
- **lec12-s02-09 hoặc lec12-s02-08 [mới]:** một dòng "khóa khác nhau nên có thể dừng khi $K=ub$; mã giả dừng ở khóa > ub, vì vậy đọc thêm lá d. Đây là số hạng (3) ở s02-17." Câu này trả lời thắc mắc tự nhiên của sinh viên, và nối ví dụ với công thức.
- **lec12-s02-05 [mới]:** mũi tên từ mục (22222, 2) đè lên chữ "khối 2 đầy"; dời nhãn sang trái hoặc lên trên.
- **lec12-s02-06:** thêm dòng ứng dụng: "chỉ mục mặc định của hệ CSDL cho khóa chính; phục vụ truy vấn điểm, khoảng (BETWEEN, ORDER BY) và chèn liên tục". Đổi "thực tế n ≈ 100" thành "n = 4 để vẽ; thực tế n ≈ 100 (khóa ngắn), 20 (khóa ghép của `takes`)".
- **lec12-s02-03:** câu chuyển ý: "36,9 > 10 ms: mỗi lần đọc mới loại một nửa; muốn ít lần đọc hơn, mỗi lần đọc phải loại nhiều hơn → tính chất 3".
- **lec12-s02-02:** câu ý tưởng cho QUÉT: "một lần định vị, đọc liền mọi khối"; trường hợp trung bình khi tìm theo khóa chính ≈ $b_r/2$ khối.
- **lec12-s02-09:** biến khung "nếu có, Katz ở đây" thành bất biến hiện dần: khung thu nhỏ qua ba lượt, từ cả cây xuống cây con trái rồi xuống lá.
- **lec12-s02-00:** tiêu đề phụ "… B+-Tree ghép bốn tính chất; giữ nút trong ở bộ đệm thì còn 8,2 ms".
- **lec12-s02-18:** gợi ý "TÁCH-LÁ giữ ⌈n/2⌉ khóa đầu; khóa mới luôn vào lá cuối".

---

## Ưu tiên sửa

1. **lec12-s02-17:** "một lá" thành giả thiết; nhãn (2), (3); thuộc tính; dòng phân cụm 24,7 ms (A1).
2. **lec12-s02-15/16:** nguồn của $n=20$, đặt ở chỗ dùng lần đầu; "10 000/10 = 1 000 lá, ÷10" (A2); sau đó vẽ hình kim tự tháp.
3. **lec12-s02-04:** dòng cho `takes`, và lý do B+-Tree cao hơn: $\lceil\log_{50}10^6\rceil=4$ (A3).
4. **lec12-s02-07, s02-15:** định nghĩa bậc, lý do $n\ge3$; cây phản ví dụ $n=3$; nhãn "cận chạm" (A4, A5, B).
5. **lec12-s02-05, s02-14, s02-12:** giá của "sắp lại"; chi phí chèn ra ms; bộ nhớ; tính đúng TÌM-KHOẢNG; "≤ 2h_i + 1".
6. **lec12-s02-17b:** công thức, bộ nhớ, CHÈN; hiện dần.
7. **lec12-s02-13:** mã mẫu, cột dễ sai.
8. Các sửa nhẹ ở mục C.

## Chấm điểm

Vòng này chỉ sửa một chỗ dùng từ. Sửa đúng, và gỡ được một chỗ dễ hiểu sai khi chèn. Nhưng mục Kể lại như sinh viên vẫn còn chỗ "không rút ra được từ trang chiếu" ở lec12-s02-04, 05, 07, 15, 16, 17 và 17b. Vì vậy:
- "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể từ 9 trở lên;
- ý 3 chưa đầy đủ, nên "Liên kết ví dụ–toán" cũng chưa thể từ 9 trở lên;
- các tiêu chí còn lại giữ như vòng trước.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9,0 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
