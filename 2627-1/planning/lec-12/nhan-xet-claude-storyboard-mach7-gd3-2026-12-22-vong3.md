# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Phần chung của storyboard (câu hỏi trung tâm, bảng mạch, danh sách trang) ở `storyboard-chung.md`. Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc xong các tệp và tự kiểm lại bốn lời giải. Báo cáo đầy đủ ở dưới.

# Nhận xét storyboard mạch 7 "Bài tập trên lớp", Bài 12 (bản v3, sau vòng nhận xét trước)

**Đã đọc:** `storyboard-mach.md` (v3), `nhan-xet-truoc.md`, `storyboard-chung.md` (§0–§5), `ghi-chu.md` §2.3 (TL 12.16) và §5.3 (TL 12.39, TL 12.40, VD 12.26, MĐ 12.41).

**Tự tính lại để kiểm số trên trang chiếu:**
- **B+-Tree $n=4$:** lá tách ở các lần chèn 7, 17, 23 và 31. Lần chèn 31 kéo theo tách gốc 5 con thành 3 | 2 và tạo gốc mới [19]. Sau đó 9 vào [5, 7, 9]; 10 tách lá thành [5, 7] và [9, 10], cha thành [5 | 9 | 11]; 8 vào [5, 7, 8].
- **Băm $x \bmod 8$:** ba lần nhân đôi ở các lần chèn 7, 17, 19. Lần chèn 29 chỉ tách thùng, không nhân đôi. Cấu trúc cuối có 5 thùng.
- **Bitmap S1–S4 và VÀ với Finance:** các chuỗi bit ra `001…`, `000…`, `100010010000`, `010101101111`, `010000001000`.
- **K-TRONG-Q:** ra 6 lần LẤY-ĐỈNH, 3 lần ĐẨY-VÀO, xuất {1, 2, 3}.

Mọi số trên mặt trang đều khớp với kết quả trên. Có một chỗ lệch với listing: chuỗi lời gọi ①–⑤ ở s07-02b (mục 3.1).

---

## 1. Kể lại như sinh viên

*(Đóng vai sinh viên học lần đầu, chỉ đọc "Mặt trang" và hình dự kiến.)*

### 1.1. Ý đồ

Buổi này là giờ luyện. Mình chạy tay ba cấu trúc đã học: chèn vào B+-Tree cho tới khi cây cao thêm, chèn vào bảng băm mở rộng cho tới khi bảng nhân đôi, và dùng bitmap theo khoảng lương để lọc giảng viên. Sau đó mình học thêm một thuật toán mới: tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa bằng cách trộn các danh sách qua cấu trúc heap (s07-00). Trang cuối cho thấy mỗi bài có một tính chất kiểm được bằng một con số (s07-10).

**Không rút ra được từ trang chiếu (s07-00):**
- Vì sao chọn bốn bài này.
- Mỗi bài nối với bài toán nào của chương ("tìm theo khóa" hay "nhiều điều kiện"), và nối thế nào với câu hỏi "cấu trúc nào chỉ ra các khối cần đọc". Chỉ s07-07 chạm tới chuyện đếm khối.

### 1.2. Từng phương pháp

**a) Chèn vào B+-Tree (12.9: s07-01 tới s07-03)**
- *Ý tưởng:* chèn vào lá. Lá tràn thì tách đôi và chép khóa đầu của lá mới lên cha. Nút trong tràn thì tách 3 | 2 và chuyển khóa giữa lên. Gốc tràn thì tạo gốc mới.
- *Từng bước:*
  - s07-02: dải ba cây cho thấy gốc lớn dần [5], rồi [5 | 11], rồi [5 | 11 | 19].
  - s07-02b, lần chèn 31: lá [19, 23, 29, 31] tách và 29 được chép lên (29 vẫn ở lá). Gốc có 5 con nên tách, 19 được chuyển lên và rời nút. Gốc mới làm chiều cao tăng từ 2 lên 3.
  - s07-03: 9 và 8 vào lá [5, 7] mà không tách. 10 làm lá tách, chép 9 lên, cha có 4 con nên dừng.
- *Vì sao đúng:* cây chỉ cao thêm ở gốc nên mọi lá vẫn cùng mức (s07-10).
- **Không rút ra được từ trang chiếu:**
  - **s07-02:** hàng bảng "23 | [11, 17], [19, 23] | 19" đi cùng cây có nhãn "sau 29", trong đó lá là [19, 23, 29]. Bảng không có hàng nào nói 29 đã vào lá. Mình phải tự đoán vì sao lá có 3 khóa trong khi bảng ghi 2.
  - **s07-02b:** sau TÁCH-NÚT-TRONG, ai gọi TẠO-GỐC-MỚI? Chuỗi ①–⑤ cho cảm giác TÁCH-NÚT-TRONG gọi thẳng TẠO-GỐC-MỚI. Trong listing (TL 12.16), CHÈN-VÀO-CHA phải gọi lại chính nó, và chính lần gọi lại đó thấy nút là gốc.
  - **s07-03:** vì sao 9 không làm tách mà 10 lại làm tách. Trang không cho thấy lá [5, 7, 9] đã đủ 3 khóa. Trang s07-01 chỉ ghi "tối đa 4 con trỏ", không nói lá giữ tối đa 3 khóa. Hình chỉ có cây cuối, đã có cả 8 và 10.

**b) Chèn vào bảng băm mở rộng (12.11: s07-04 tới s07-05b)**
- *Ý tưởng:* tra $g$ bit đầu của giá trị băm để chọn thùng. Thùng đầy thì tách. Nếu chỉ một mục trỏ tới thùng ($g_j=g$) thì phải nhân đôi bảng trước rồi mới tách.
- *Từng bước:*
  - Kiểm luật dừng. Ở bài này luật dừng không chạy vì $g_j<3$ và các giá trị băm khác nhau.
  - Nếu $g_j=g$: NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG, rồi thử chèn lại khóa đang chờ. Lần chèn 17 là ví dụ: A rỗng sau khi tách, rồi 17 vào A.
  - Nếu $g_j<g$: chỉ TÁCH-THÙNG, và số mục trỏ tới thùng giảm một nửa (lần chèn 29: 4 mục còn 2).
- *Vì sao giải được:* bảng chỉ lớn lên khi cần, và mọi thùng giữ được tối đa 3 bản ghi mà không phải nối tràn (c).
- *Khác B+-Tree:* tra bằng bit, không so khóa. Bảng nhân đôi chứ không có chuyện cây cao thêm.
- **Không rút ra được từ trang chiếu:**
  - **s07-05:** vì sao $g_j=g$ thì *bắt buộc* nhân đôi. Dạng $2^{g-g_j}$ chỉ xuất hiện ở s07-05b, một trang sau.
  - **s07-04, s07-05:** khi luật dừng chạy thì làm gì. Trang không có chữ "nối thùng tràn" như một hành động, chỉ có câu "không thùng nào phải nối tràn" ở s07-05b.
  - **s07-05b:** hình trước lần chèn 29 trông thế nào. Hình được mô tả là cấu trúc cuối, nên ngay từ lượt "chèn 23", E [7, 23, 31] đã hiện sẵn.

**c) Bitmap theo khoảng và VÀ (12.13: s07-06, s07-07)**
- *Ý tưởng:* lương có 11 mức nhưng chỉ dùng 4 bitmap theo khoảng. Lấy VÀ với bitmap Finance để có tập ứng viên, rồi kiểm lại lương trên bản ghi, vì S4 rộng hơn điều kiện "từ 80".
- *Vì sao đúng:* S4 chứa mọi lương từ 80 nên không sót bản ghi nào. Bước kiểm lại loại phần thừa.
- *Chi phí:* bitmap nằm trong bộ nhớ. Đọc rời hai khối tốn 8,2 ms, nhiều hơn quét 4,4 ms. Vậy bảng 4 khối thì quét rẻ hơn.
- **Không rút ra được từ trang chiếu (s07-07):**
  - Vì sao đọc *hai* khối, và là khối nào. Bản ghi 2 nằm ở khối 1, bản ghi 9 ở khối 3, nhưng bảng khối chỉ có ở storyboard chung, không có trên trang nào của mạch 7.
  - Bước kiểm lại có tác dụng gì. Cả hai bản ghi đều thỏa, nên ví dụ không loại ai.
  - Muốn kiểm bit nào ứng với lương nào thì phải lật lại s07-06, vì chuỗi bit đứng tách khỏi hàng lương.

**d) K-TRONG-Q (12.15: s07-08 tới s07-09b)**
- *Ý tưởng:* trộn cả $q$ danh sách trong một lượt. Heap giữ phần tử đầu chưa lấy của mỗi danh sách, nên mỗi định danh qua heap đúng một lần.
- *Từng bước:*
  - Dựng heap từ phần tử đầu của mỗi danh sách.
  - Đọc định danh $u$ ở đỉnh heap.
  - Lấy ra liên tiếp mọi phần tử có định danh $u$ và đếm. Lấy từ danh sách nào thì đẩy phần tử kế của danh sách đó vào.
  - Nếu đếm được ít nhất $k$ thì xuất $u$.
  - Lặp cho tới khi heap rỗng. s07-09b chạy ba nhóm $u=1,2,3$, mỗi nhóm "đếm 2".
- *Khác TRỘN-LẦN-LƯỢT:* cách cũ so một định danh ở tới $q-1$ lần trộn. Cách mới cho mỗi định danh qua heap một lần (s07-09).
- *Vì sao đúng:* trang có bất biến kèm vế duy trì, và nhãn "ra liền nhau".
- **Không rút ra được từ trang chiếu:**
  - **s07-09b:** *vì sao* mọi bản sao của $u$ ra liền nhau, tức đỉnh heap nhỏ nhất trong mọi phần còn lại của mọi danh sách. Cũng không có câu *vì sao* đếm đúng bằng số danh sách chứa $u$. Mình chỉ thấy điều đó đúng trên ví dụ. Cả hai ý đã chuyển xuống ghi chú diễn giả.
  - **s07-09b:** vai trò của điều kiện "đếm ≥ k". Cả ba định danh đều được xuất, nên điều kiện này trông như không làm gì.
  - **s07-09b:** heap trông thế nào sau mỗi lượt. Ô heap "vẽ lại mỗi lớp" ở cùng một chỗ, nhưng các lớp trong suốt chỉ được thêm, nên cây mới sẽ đè lên cây cũ.

### 1.3. Công thức

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $t=\lceil(n+1)/2\rceil$; $t=\lceil5/2\rceil=3$: $P_1,P_2,P_3 \mid P_4,P_5$; $K_t=K_3=19$ (s07-02, s07-02b) | Nút tạm có 5 con trỏ: giữ 3, tách 2; khóa thứ 3 lên cha và không ở lại nút nào | — |
| $h_i=2\to3$ (s07-02b) | Gốc mới làm mọi lá sâu thêm 1 | — |
| $h(x)=x\bmod 8$, 3 bit, $g=0$ (s07-04, s07-05) | Ba bit của số dư chọn thùng; ban đầu tra 0 bit, tức một thùng chung | — |
| $g_j=g$ và $g_j<g$ (s07-05, s07-05b) | Phép so này chọn giữa "nhân đôi rồi tách" và "chỉ tách" | **s07-05:** lý do. Khi $g_j=g$, chỉ $2^0=1$ mục trỏ tới thùng nên không có mục nào để chia |
| $2^{g-g_B}$: $2^{3-1}=4\to2^{3-2}=2$ (s07-05b) | Số mục trỏ tới B trước và sau khi tách | — |
| $2+1+1+2+2=8=2^3$ (s07-05b) | Cộng số mục của năm thùng thì ra đủ 8 mục của bảng | — |
| $2(\tB{4}+\tA{0{,}1})=8{,}2 > \tB{4}+4\cdot\tA{0{,}1}=4{,}4$ (s07-07) | Hai lần đọc rời, mỗi lần một lần định vị và một lần truyền; quét là một lần định vị cộng 4 lần truyền | **s07-07:** "2" là hai khối nào và vì sao hai; "4" là 4 khối của bảng, nhưng số này chỉ xuất hiện ở dòng kết luận |
| $T=\sum_i\lvert L(x_i)\rvert=6$ (s07-08) | Tổng độ dài ba danh sách | — |
| VUN-HEAP $O(q)$; LẤY-ĐỈNH, ĐẨY-VÀO $O(\log(q+1))$ (s07-08) | Chi phí mỗi phép heap | Vì sao là $q+1$ chứ không phải $q$ (nhẹ, ghi chú cũng không giải thích) |
| $\approx16{,}5\,T$ (s07-09) | Chi phí TRỘN-LẦN-LƯỢT khi $q=32$; lý do là so lại ở tới $q-1$ lần trộn | **s07-09:** số 16,5 từ đâu ra. Cận $T(q+1)/2-T/q$ không có trên trang |
| $O(q)+O(T\log(q+1))$ (s07-09b) | (1) dựng heap một lần; (2) $T$ lần LẤY-ĐỈNH, mỗi lần tốn log; ví dụ: 6 LẤY-ĐỈNH | **s07-09b:** so với 16,5 $T$ ở s07-09 thì bên nào hơn và hơn ở đâu. Trang không có câu nối hai chi phí |

**Kết luận bước kể lại:** so với lần trước, phần kể lại đầy hơn rõ rệt. Lý do cải tiến đã có cơ chế, chép và chuyển đã phân biệt được, bước thử lại đã hiện. Còn sáu lỗ:
1. Đếm đúng và vai trò của $k$ (s07-09b).
2. Lời gọi lại CHÈN-VÀO-CHA (s07-02b).
3. Trạng thái trung gian (s07-03, s07-05b).
4. Lý do phải nhân đôi (s07-05).
5. Hai khối nào (s07-07).
6. Nguồn của 16,5 $T$ (s07-09).

---

## 2. Đề xuất lần trước đã thực hiện thế nào

| # | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| 1 | s07-09: lý do cải tiến có cơ chế, đặt trước listing | **Đã làm, tốt** | Câu "so một định danh ở tới $q-1$ lần trộn" đứng trước "Lời giải:"; đã bỏ $O(\cdot)$. Chỉ còn thiếu nguồn của 16,5 (mục 3.2, đề xuất 9). |
| 2 | s07-09b: nhãn "k = 3: không xuất"; ngoặc dưới mỗi nhóm | **Làm một nửa** | Đã có ngoặc "đếm 2". **Chưa có "k = 3"**, và mục "Quyết định" không ghi lý do bỏ. |
| 3 | s07-09b: vế duy trì của bất biến; thay số $T=6$ | **Đã làm, khá** | Đã có câu "giữ được vì mỗi LẤY-ĐỈNH kèm ĐẨY-VÀO phần tử kế" và nhãn "6 LẤY-ĐỈNH, 3 ĐẨY-VÀO". Vế "đỉnh nhỏ nhất trong mọi phần còn lại, nên ra liền nhau" mới chỉ là nhãn hai chữ. |
| 4 | s07-07: giả thiết và kết luận cho dòng chi phí | **Đã làm** | Đã có "Bitmap trong bộ nhớ" và "Kết luận:". Thiếu "khối 1, 3". |
| 5 | s07-07: phản ví dụ cho bước lọc (Katz) | **Chưa làm** | Không có lý do trong "Quyết định". |
| 6 | s07-02: dải ba cây, cây cuối sang s07-02b | **Đã làm, tốt** | Đã sửa đúng "sau 29". Còn lệch nhỏ giữa hàng 23 của bảng và cây "sau 29" (đề xuất 4). |
| 7 | s07-09b: bố cục cố định cho chồng lớp | **Làm phần lớn** | Đã có ba ô cố định, tên đủ data, clean, base, và dải xuất theo nhóm. **Ô heap "vẽ lại mỗi lớp" vẫn trái quy tắc chỉ thêm** (đề xuất 2). |
| 8 | s07-02b: phân biệt chép và chuyển; chuỗi lời gọi | **Đã làm, nhưng chuỗi sai một mắt** | Viền đậm và nhãn "chép: 29 còn ở lá", "chuyển: 19 rời nút" tốt. Chuỗi ①–⑤ **bỏ mất lần gọi lại CHÈN-VÀO-CHA** trước TẠO-GỐC-MỚI. Đề xuất lần trước đã ghi lần gọi này. |
| 9 | s07-03: tô phần đổi trên cây cuối | **Đã làm** | Đã có "lá mới", "chép 9", "8 < 9". Trạng thái lá [5, 7, 9] trước khi 10 tới vẫn không có (đề xuất 3). |
| 10 | s07-05: bước thử lại; nhãn luật dừng ở D | **Làm một nửa** | Đã có "A rỗng; thử lại: 17 vào A". Chưa có nhãn ở D. |
| 11 | s07-05b: mũi tên đứt, "4 mục còn 2", $2^{g-g_B}$ | **Đã làm, tốt** | |
| 12 | Đổi "Quy ước:" thành "Giả thiết:" | **Giải quyết bằng quy tắc** | `storyboard-chung` §2 đã thêm "Quy ước:" vào danh sách nhãn được phép, vì nhãn này có trong đề sách. Chấp nhận được. |
| 13 | s07-08: định nghĩa $T$, nói đầu ra | **Đã làm** | |
| 14 | s07-10: đổi tên cột hoặc thêm cột "Chỗ dễ sai" | **Đã đổi tên cột** | Nhưng dòng "**Kết luận:** mỗi bước chạy tay giữ một bất biến" vẫn dùng chữ "bất biến", **mâu thuẫn với lý do đổi tên cột**. |
| 15 | s07-00: báo "thuật toán mới" | **Đã làm** | |
| 3.4 | Trang lời giải hiện dần | **Đã làm** (quyết định điều phối) | Đây là thay đổi có lợi nhất cho buổi luyện. Nhưng **hình của các trang này chưa được đặc tả thành chồng lớp** (đề xuất 1). |

---

## 3. Còn cần sửa

### 3.1. Ưu tiên 1: sai lệch và những chỗ sinh viên chưa kể lại được

**1. Các trang lời giải có fragment nhưng hình vẫn là một tệp tĩnh (s07-02, s07-02b, s07-03, s07-05b).**

Mục 2 của storyboard chung quy định hình chạy tay là chồng lớp `-run-k.svg`, mỗi lớp trong suốt và chỉ thêm. Thế nhưng mục 5 và các trang này vẫn ghi một tệp `…-slide.svg`. Nếu dựng đúng như ghi, đáp án hiện sẵn trước khi bấm, và việc hiện dần mất tác dụng. Rõ nhất là s07-05b: E [7, 23, 31] hiện ngay từ lượt "chèn 23".

Đề xuất đổi tên tệp và ghi rõ từng lớp:
- **s07-02:** `recit-bplus-a-run-0..2.svg`, mỗi lớp một cây của dải.
- **s07-02b:** `recit-bplus-31-run-0..2.svg`, mỗi lớp một giai đoạn.
- **s07-03:** xem đề xuất 3.
- **s07-05b:** `recit-hash-29-run-0..3.svg`.
  - Lớp 0 là trạng thái sau 19: bảng 8 mục, B(100–111) [5, 7] với $g_B=1$, 4 mũi tên liền tới B.
  - Lớp 1: thêm 23 vào B, nhãn "đầy".
  - Lớp 2: thêm bên phải một cột "sau tách" gồm B [5, 29] và E [7, 23], cả hai $g_j=2$. Thùng B cũ tô xám, nhãn "trước tách". Mũi tên 110, 111 tới B cũ thành nét đứt, mũi tên liền tới E. Thêm nhãn "4 mục còn 2".
  - Lớp 3: thêm 31 vào E.

  Cách này đúng quy tắc chỉ thêm, không cần xóa khóa 7, 23 khỏi B.

**2. s07-09b: ô heap vẽ lại trên cùng một chỗ, trái quy tắc chỉ thêm.**

Thay bằng **bốn khe cố định** trong ô giữa, xếp trái sang phải, có nhãn "sau VUN-HEAP", "u = 1 xong", "u = 2 xong", "rỗng". Lớp $k$ chỉ điền khe thứ $k$. Nội dung theo bảng của VD 12.26:
- {(1, data), (1, clean), (2, base)};
- {(2, data), (2, base), (3, clean)};
- {(3, clean), (3, base)};
- khe rỗng.

Thêm hai nhãn ở khe đầu:
- "đỉnh: nhỏ nhất" (4 âm tiết). Đây là tính chất mà cả thuật toán dựa vào.
- "≤ 3 nút" (3 âm tiết). Nhãn này đưa ý bộ nhớ $q$ phần tử lên mặt trang mà không tốn chữ.

**3. s07-03: không thấy vì sao 10 làm tách.**

Thay cây cuối bằng **dải ba cây con**, chỉ vẽ nút [5 | 11] (sau đó là [5 | 9 | 11]) cùng các lá của nó, mỗi cây là một lớp:
- "sau 9": lá [5, 7, 9], 9 viền đậm, nhãn "đủ 3 khóa".
- "sau 10": lá tạm [5, 7, 9, 10] viền nét đứt, nhãn "4 > 3"; tách thành [5, 7] và [9, 10]; cha [5 | 9 | 11] với 9 viền đậm, nhãn "chép 9" và "4 con: dừng".
- "sau 8": lá [5, 7, 8], 8 gạch dưới, nhãn "8 < 9".

Nhánh [19] → [29] vẽ mờ một lần ở cây cuối, nhãn "không đổi". Thêm vào s07-01 vế "lá giữ tối đa 3 khóa".

**4. s07-02: hàng bảng và cây không khớp.**

Thêm hàng "29 | không tách | —". Ô số không tính vào số đếm, nên chỉ tốn 2 từ. Lượt 3 hiện hàng 23, lượt 4 hiện hàng 29 cùng cây "sau 29". Như vậy cây thứ ba có hàng bảng tương ứng, và sinh viên thấy 29 lấp chỗ trống cuối cùng của lá, sẵn sàng cho s07-02b.

**5. s07-02b: chuỗi lời gọi phải khớp listing TL 12.16.**

Viết đủ sáu lời gọi:
① TÌM-LÁ · ② TÁCH-LÁ · ③ CHÈN-VÀO-CHA · ④ TÁCH-NÚT-TRONG · ⑤ CHÈN-VÀO-CHA (gọi lại, nút là gốc) · ⑥ TẠO-GỐC-MỚI.

Fragment 3 hiện ⑤⑥. Đây là chỗ duy nhất trong mạch 7 cho sinh viên *thấy* một hàm con gọi lại chính nó, đúng yêu cầu "hàm con có tên, gọi lại" của NT-DSFA-14. Bỏ lời gọi này là mất đúng chỗ đó.

**6. s07-09b: cho thấy đếm đúng và vai trò của $k$.**
- Ở ô "danh sách", khi một phần tử bị LẤY-ĐỈNH, ngoài gạch ngang thì ghi thêm số nhóm ①, ② hay ③ cạnh nó. Sau lượt 2, số 1 trong data và số 1 trong clean cùng mang ①. Sinh viên đếm được trên hình: "đếm 2" đúng bằng số hàng có ①.
- Ở ô "xuất", thêm nhãn "k = 3: không xuất" (4 âm tiết) cạnh dải. Nhãn này cho thấy điều kiện "đếm ≥ k" có chặn.
- Dòng bất biến lượt 5 nối thêm vế "đỉnh nhỏ nhất, nên $u$ ra liền nhau". Bù chữ bằng cách rút chú giải "(2) $T$ lần LẤY-ĐỈNH" thành "(2) mỗi phần tử một lần".

**7. s07-05: lý do phải nhân đôi.**

Thêm dòng hiển thị dưới tên cột "Thùng đầy": $$g_j=g\colon\ 2^{g-g_j}=2^0=1\ \text{mục, không chia được}$$ Công thức hiển thị không tính vào số đếm. Khi đó s07-05b chỉ còn nhắc lại $2^{g-g_B}$.

**8. s07-07: hai khối nào, và bước lọc có tác dụng.**

Đổi bảng `Bitmap | Bit` thành **lưới 13 cột**:
- cột đầu là tên hàng; 12 cột sau là bản ghi 1–12;
- hàng trên cùng là "Lương" (65 … 80); dưới đó là S1–S4, Finance, VÀ, mỗi ô một bit.

Số trong ô không tính, nên trang còn bớt được 6 từ so với hiện nay, vì mỗi chuỗi bit đang tính 1 từ. Trên lưới:
- gạch dưới ô 7 và ô 10 của hàng S4, nhãn "dưới 80";
- đặt ngoặc khối dưới đầu cột: "khối 1" trên cột 1–3, …, "khối 4" trên cột 10–12;
- viền đậm cột 2 và cột 9.

Sinh viên thấy ngay hai ứng viên nằm ở khối 1 và khối 3, và vì sao S4 cần kiểm lại. Câu chi phí đổi thành "đọc rời khối 1, 3:".

Phản ví dụ Comp. Sci. (bản ghi 7, 11, loại Katz 75) vẫn đáng thêm nếu còn chỗ. Nếu không thêm, ghi lý do vào "Quyết định".

### 3.2. Ưu tiên 2: trực quan hóa và liên kết

9. **s07-09: nguồn của 16,5 $T$.** Đổi vế số thành dòng hiển thị $$\tfrac{T(q+1)}{2}-\tfrac{T}{q}\ \overset{q=32}{\approx}\ 16{,}5\,T$$ Ở s07-09b, cạnh chú giải công thức, thêm một nhãn so sánh có trong ghi chú §5.3: "mỗi định danh: TRỘN-LẦN-LƯỢT tăng theo $q$, heap theo $\log(q+1)$". Nếu vượt trần 30, đặt vế này dưới dạng hai nhãn ngắn "theo q" và "theo log". Không đặt số cụ thể như "≈ 5 $T$", vì $O(\cdot)$ che hằng số và ghi chú không có số đó.

10. **s07-05: thêm hình dải ba bảng địa chỉ.** Đặt ba bảng nhỏ $g=1$, $g=2$, $g=3$ trái sang phải, mỗi bảng là một lớp đi cùng một hàng bảng:
    - mục vừa nhân đôi tô nền nhạt, nhãn "nhân đôi";
    - thùng vừa tách viền đậm, nhãn "tách";
    - ở bảng $g=2$, A(00) rỗng mang nhãn "2, 3, 11: 01".

    Bảng chữ khi đó bỏ cột "Mục, nội dung, $g_j$" để về trần 30. Hiện s07-05 là trang duy nhất trong ba bài cấu trúc mà lần nhân đôi chỉ có chữ, không có hình.

11. **s07-05b: nhãn ở D(011)** "$g_D=3$: kế tiếp nối tràn". Nhãn này cho sinh viên thấy luật dừng sẽ chạy ở đâu, đúng thứ tự "kiểm luật dừng trước" mà s07-04 đặt ra.

### 3.3. Ưu tiên 3: nhất quán và văn phong

12. **s07-10:** đổi dòng kết luận thành "mỗi bài có một tính chất kiểm được bằng một số", cho khớp với cột vừa đổi tên.
13. **s07-00:** thêm vào từ khóa một vế nối với hai bài toán của chương, ví dụ "tìm theo khóa: 12.9, 12.11 · nhiều điều kiện: 12.13, 12.15". Vế này trả lời câu "vì sao bốn bài này".
14. **s07-02:** đưa "Nhắc lại:" (chép và chuyển, công thức $t$) lên s07-01, đứng trước "Câu hỏi". Sinh viên làm bài khi đang ở trang đề; đặt nhắc lại ở trang lời giải thì chậm một nhịp.
15. **s07-08:** nếu còn chỗ dưới trần 60, thêm vế động cơ có ở §5.3: "$k=q$: VÀ, quá ít; $k=1$: HOẶC, quá nhiều". Vế này nói vì sao bài toán cần "ít nhất $k$".

---

## 4. Kiểm trình tự NT-DSFA-14

Mạch 7 là bước 10 (bài tập cuối mạch) của cả bài. Ba bài 12.9, 12.11, 12.13 gọi lại thủ tục của mạch 2, 3, 5, nên trình tự hợp lý là đề → nhắc lại → lời giải chạy tay hiện dần → kiểm. K-TRONG-Q là **thuật toán phụ mới** (cải tiến TRỘN-LẦN-LƯỢT) nên phải đi vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Bước | K-TRONG-Q (s07-08 tới s07-09b) | 12.9, 12.11, 12.13 |
|---|---|---|
| Bài toán, ví dụ | Đạt (s07-08: ba danh sách, $q$, $k$, $T$) | Đạt (s07-01, s07-04, s07-06) |
| Ứng dụng, tính chất của bài toán | **Lệch nhẹ:** trang không nói vì sao cần "ít nhất $k$" (VÀ quá ít, HOẶC quá nhiều; đề xuất 15). Vòng rút gọn cho phép bỏ, nhưng giờ luyện không có động cơ | — |
| Lý do cải tiến, rồi ý tưởng | **Đạt:** lý do đứng trước "Lời giải:". Còn thiếu nguồn của 16,5 $T$ (đề xuất 9) | Nhắc lại có ở s07-02 và s07-04. **Lệch nhẹ:** 12.9 nhắc lại *sau* đề (đề xuất 14); 12.13 không có dòng nhắc lại |
| Mã giả, hàm con có tên, gọi lại | Đạt: listing 11 dòng, VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO | **Lệch:** chuỗi ①–⑤ ở s07-02b bỏ lần CHÈN-VÀO-CHA gọi lại chính nó (đề xuất 5) |
| Chạy tay ngay sau, hiện dần | Đạt về thứ tự. **Lệch:** ô heap vẽ đè, trái quy tắc chỉ thêm (đề xuất 2) | Đạt về fragment. **Lệch:** hình chưa đặc tả thành chồng lớp nên lộ đáp án (đề xuất 1); s07-03 thiếu trạng thái trung gian (đề xuất 3); s07-05 không có hình (đề xuất 10) |
| Cài đặt | Không bắt buộc ở vòng rút gọn | — |
| Đánh giá | Bất biến với vế duy trì, thời gian, thay số "6 LẤY-ĐỈNH": đạt. **Lệch:** bước "đếm đúng" và bộ nhớ chỉ có ở ghi chú diễn giả (đề xuất 2, 6). Thời gian đọc đĩa $q\,t_S+\sum_ib_it_T$ của MĐ 12.41 không có, vòng rút gọn cho phép bỏ. Tốt nhất bằng xấu nhất ($T$ lần LẤY-ĐỈNH với mọi đầu vào), trang chưa nói | s07-10 có số kiểm cho cả bốn bài; dòng kết luận mâu thuẫn với tên cột (đề xuất 12). Chi phí 12.13 ở s07-07: đạt |
| Cải tiến | Bản thân K-TRONG-Q là cải tiến của mạch 5 | — |
| Bài tập cuối mạch | s07-10 | s07-10 |

---

## 5. Tóm tắt

**Đã tốt:**
- Lời giải hiện dần, và dải cây của 12.9(a) đúng trạng thái.
- Chép và chuyển có nhãn chữ.
- Bước thử lại của băm hiện trên bảng.
- Dòng chi phí bitmap có giả thiết và kết luận.
- Lý do cải tiến của K-TRONG-Q đứng trước listing và có cơ chế.

**Còn hai loại lỗi:**
- **Lỗi đặc tả:** hình của các trang hiện dần chưa thành chồng lớp; ô heap vẽ đè; chuỗi lời gọi thiếu lần gọi lại. Ba lỗi này sẽ thành lỗi deck nếu không sửa ở storyboard.
- **Lỗ kể lại:** đếm đúng và vai trò của $k$; vì sao phải nhân đôi; hai khối nào; trạng thái lá trước khi 10 tới.

**Năm việc có lợi nhất cho sinh viên:**
1. Chồng lớp cho s07-02, s07-02b, s07-03, s07-05b (đề xuất 1).
2. Bốn khe heap, cùng số nhóm ①②③ trên các danh sách và nhãn "k = 3: không xuất" (đề xuất 2, 6).
3. Dải ba cây con ở s07-03 (đề xuất 3).
4. Chuỗi sáu lời gọi ở s07-02b (đề xuất 5).
5. Lưới 13 cột có hàng lương và ngoặc khối ở s07-07 (đề xuất 8).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
