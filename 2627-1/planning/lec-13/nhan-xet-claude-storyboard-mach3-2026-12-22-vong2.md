# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard, nhận xét trước và mục 3 của ghi chú. Giờ tôi đối chiếu từng đề xuất cũ với bản mới và viết báo cáo.

# Báo cáo rà soát storyboard Bài 13, mạch 3 (bản sau chỉnh sửa): Khối đệm cho mỗi đoạn và chọn thay thế

Trong báo cáo, mã trang viết gọn `s03-xx`, tức `lec13-s03-xx`. Các mã P1–P11 là số hiệu đề xuất trong `nhan-xet-truoc.md`.

**Tóm tắt:** Bản này sửa được bốn chỗ:
- `s03-06` có câu kết luận về độ dài đoạn 1.
- `s03-09` có lại dòng $M=3$, nên bài toán mở ra ở mạch 2 đã được đóng lại.
- `s03-02` có giả thiết chia hết, và cột biểu đồ `s03-04` có nhãn "số đếm".
- `s03-08` có hàng chi phí.

Bốn đề xuất ưu tiên 1 thì gần như còn nguyên:
- bản đồ hai cải tiến (P1);
- cái giá của lô viết thành chữ (P2);
- nhãn cho mọi số hạng ở `s03-02` (P3);
- listing đầy đủ (P4).

Ba lỗ hổng còn nguyên: nghịch lý $b_b=2$ chậm mà $b_b=5$ nhanh, hình xe ủi tuyết không có chú giải, cột lý do của `s03-08`. Bản sửa còn sinh thêm một số chỗ mâu thuẫn bên trong storyboard, nhất là ở `s03-09`.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s03-00` … `s03-09`.*

### 1. Ý đồ của phần này

Ở mạch trước, sắp bảng đăng ký học với $M=25$ mất 1 848 ms, trong đó 1 728 ms là định vị (`s03-01`). Với $M=3$, TẠO-ĐOẠN cho 134 đoạn, cần 8 lượt (`s03-05`). Phần này đưa ra hai cách sửa. Cách 1 đọc cả lô khối liền nhau, để bớt lần định vị. Kết quả là $b_b=5$ còn 1 288 ms. Cách 2 dùng chọn thay thế để đoạn dài hơn, nên bớt số đoạn. Kết quả là đoạn trung bình $2M$, tức 67 đoạn và 7 lượt thay cho 8 (`s03-09`).

Tôi kể được đường đi đó. So với bản trước, phần đóng lại ở `s03-09` là điểm mới. Ba chỗ dưới đây tôi vẫn không kể được:
- **Vì sao chuyển từ $M=25$ sang $M=3$?** `s03-05` mở bằng "TẠO-ĐOẠN, $M=3$: 134 đoạn, 8 lượt", nhưng không nói vì sao lô không cứu được trường hợp này (với $M=3$, $\lfloor3/2\rfloor-1=0$). Không rút ra được từ trang chiếu (`s03-05`; `s03-04` có ghi trong "Mục đích" nhưng mặt trang không có).
- **Vì sao bớt đoạn thì bớt lượt?** Tôi chỉ đoán được từ mẫu "$\lceil\log_2 3\rceil=2$" ở `s03-07` và cặp "67 đoạn, 7 lượt" ở `s03-09`. Không trang nào của mạch viết $\tC p=\lceil\log_K D\rceil$. Không rút ra được trực tiếp (`s03-05`).
- **Hai cải tiến tác động vào chỗ nào của chi phí?** Lô chia số lần định vị, còn chọn thay thế bớt $D$. Không trang nào đặt hai đòn bẩy này cạnh nhau. Không rút ra được từ trang chiếu (`s03-00`, `s03-01`).

### 2. Từng phương pháp

**a) Khối đệm $b_b$ (ĐỌC-LÔ, TRỘN-NHIỀU-ĐƯỜNG theo lô)**
- *Ý tưởng:* mỗi lần nạp, đọc liền $b_b$ khối của một đoạn, nên một lần định vị phục vụ $b_b$ khối (`s03-01`).
- *Các bước:* trộn như cũ. Khi cần khối của đoạn $L_i$, gọi ĐỌC-LÔ: định vị một lần, đọc tối đa $b_b$ khối liền nhau. Khối ra cũng là $b_b$ khối, đầy thì ghi một mạch (`s03-02`). Muốn thấy cả thuật toán, tôi phải tự ghép với listing của mạch 2, vì trang chỉ ghi "đổi hai chỗ".
- *Vì sao giải được vấn đề:* định vị chiếm phần lớn thời gian, và mỗi lô chỉ tốn một lần định vị.
- *Cái giá:* hình có nhãn "K giảm" và công thức cho $K=4$. Tôi vẫn không biết **$K$ giảm thì hậu quả là gì**, và $b_b=5$ cần 2 lượt trong khi $b_b=1$ chỉ cần 1. Không rút ra được từ trang chiếu (`s03-01`, `s03-02`). Tôi chỉ hiểu khi tới `s03-04`.
- *Chỗ không giải thích được:* $b_b=2$ chậm vì "thêm một lượt". Nhưng `s03-04` lại viết "$b_b=5$: **vẫn** 2 lượt", tức $b_b=5$ cũng thêm lượt mà lại nhanh nhất. Vì sao? Không rút ra được từ trang chiếu (`s03-04`). Chữ "vẫn" còn làm tôi tưởng $b_b=1$ cũng 2 lượt.
- *Khác cách trước:* trước đây mỗi đoạn có 1 khối đệm, bây giờ có $b_b$ khối.

**b) Chọn thay thế (CHỌN-THAY-THẾ)**
- *Ý tưởng:* heap giữ $m$ bản ghi, xuất bản ghi nhỏ nhất. Bản ghi đọc vào mà nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau (`s03-05`). Vế kết quả, "vì vậy đoạn dài hơn $m$", chỉ hiện ra ở `s03-06`.
- *Các bước:* vun heap từ $m$ bản ghi đầu. Lặp lại: lấy đỉnh, ghi vào đoạn, đọc bản ghi kế. Bản ghi không nhỏ hơn thì cho vào heap, nhỏ hơn thì cho vào $E$. Heap cạn thì đóng đoạn, vun heap từ $E$, mở đoạn mới. Listing và hai trang chạy tay đủ để tôi chạy lại được. Câu "khóa là cặp (chữ cái, số)" giúp tôi so đúng.
- *Vì sao giải được vấn đề:* "Đoạn 1 dài 6 bản ghi, gấp đôi $m=3$" (`s03-06`). "Ba đoạn dài 6, 4, 2" so với 4 đoạn dài 3 (`s03-07`). "67 đoạn, 7 lượt" (`s03-09`). Tôi kể được.
- *Khác TẠO-ĐOẠN:* tôi chỉ thấy khác ở kết quả. Về cách làm, TẠO-ĐOẠN nạp đầy bộ nhớ, sắp, ghi cả mẻ; chọn thay thế xuất một bản ghi rồi nạp một bản ghi, chạy liên tục. Không trang nào nói ý này (`s03-05`).
- *Tính đúng:* `s03-08` ghi "Bất biến: xuất lấy nhỏ nhất của $H$; nhận chỉ khi $y.A\ge x.A$". Đây là **cách giữ**, còn bản thân bất biến ("mọi bản ghi trong $H$ không nhỏ hơn bản ghi cuối của đoạn") không được phát biểu. Ở (b), tôi đọc được $\lvert H\rvert+\lvert E\rvert=m$ nhưng không biết vì sao điều đó cho đoạn dài ít nhất $m$. Không rút ra được từ trang chiếu (`s03-08`).
- *Chi phí:* "$O(n_r\log m)$ phép so; đọc, ghi mỗi khối một lần" (`s03-08`). Kể được. Còn thiếu bộ nhớ (H và E dùng chung $m$ chỗ) và số lần định vị.
- *Ca tốt nhất, xấu nhất:* không có trên trang nào.

**c) Xe ủi tuyết (`s03-09`)**

Tôi thấy đường tròn, xe ủi, lớp tuyết hình nêm và ba nhãn. Tôi không kể lại được:
- vòng tròn là gì, tuyết rơi là gì, xe đứng ở đâu so với khóa;
- vì sao "mỗi vòng: $2m$".

Không rút ra được từ trang chiếu (`s03-09`). Đề xuất về hình ở P8 lần trước chưa được làm.

### 3. Các công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $K=\lfloor M/b_b\rfloor-1$ (`s03-01`) | Số lô vừa bộ nhớ, trừ một lô ra (hình). $K$ là số đoạn trộn cùng lúc. | $K=24$ khi $b_b=1$ không có trên mặt trang (chỉ có ở "Việc"). Không nói $K<D$ thì thêm lượt. |
| MĐ 13.13 (`s03-02`) | (1) tạo đoạn, (2) số lô mỗi lượt, mỗi lô một lần định vị. | Vì sao có hệ số 2 trong (1). Thừa số $(2\tC p-1)$ không có nhãn ("mỗi lô qua đĩa mấy lần"). $\tC p$ đổi theo $b_b$. |
| $200+272\cdot4=1\,288$ (`s03-02`) | 272 lần định vị × 4 ms. | Số 200 là $2\,000\cdot0{,}1$. Số lần truyền $b_r(2\tC p+1)$ không có trên trang nào của mạch. |
| Lời giải 2 768 ms (`s03-04`) | Thêm lượt thì chậm hơn. Nhãn "số đếm" cộng giả thiết "đoạn chia hết cho $b_b$" (`s03-02`) cho tôi đoán rằng công thức không áp dụng. | Thay vào công thức, tôi được 2 728 chứ không phải 2 768, mà trang không nói lô cuối ngắn hơn tốn thêm định vị. Thiếu lý do định lượng: vì sao $b_b=5$ thắng dù thêm lượt. |
| $m=Mf_r$ (`s03-05`) | $M$ khối, mỗi khối $f_r$ bản ghi. | Khối đệm vào và ra không được tính. |
| Bất biến, $\lvert H\rvert+\lvert E\rvert=m$ (`s03-08`) | Hai bước giữ thứ tự. | Bất biến chưa phát biểu. Bước *mở đoạn mới* không được nhắc. Chuỗi suy luận từ đếm chỗ tới đoạn dài ít nhất $m$ không có. |
| $\lceil\log_2 3\rceil=2$ (`s03-07`) | Ba đoạn, trộn hai đường, hai lượt. | — |
| $2M$; 67 đoạn, 7 lượt, 6 000 so với 6 800 (`s03-09`) | 67 suy được từ 400/6. 7 suy được theo mẫu ở `s03-07`. | Hệ số 2. Hai số 6 000 và 6 800 đến từ đâu: cần công thức $b_r(2\tC p+1)$. |

**Kết luận phần kể lại:**
- Cách chạy của hai thuật toán: kể được.
- Ý đồ: kể được phần lớn nhờ dòng $M=3$ ở `s03-09`. Vẫn hụt ở chỗ nối giữa hai cải tiến (`s03-05`).
- Cái giá của lô và nghịch lý $b_b=2$ / $b_b=5$ (`s03-01`, `s03-02`, `s03-04`): chưa kể được.
- Hệ số 2 (`s03-09`) và lý do của tính đúng (`s03-08`): chưa kể được.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| P1 bản đồ hai đòn bẩy | **Chưa làm** | `s03-00` giữ câu dẫn cũ. Không có hình hay công thức nào chỉ ra chỗ hai cải tiến tác động. |
| P2 `s03-01` viết cái giá thành chữ, tách 432, đổi nhãn "b" | **Chưa làm** | Mặt trang giữ nguyên. `storyboard-chung.md` mục 5 vẫn ghi nhãn "b". |
| P3 `s03-02` nhãn cho mọi số hạng, dòng truyền, câu "Trực quan." đủ ý | **Chưa làm** | Chú giải vẫn hai nhãn. Số 200 chưa giải thích, chưa có $\lceil\log_4 16\rceil$. Câu "Trực quan." vẫn nửa ý. Trang vẫn tô $\tB S$, $\tC p$ mà không có hình hay bảng, trái quy ước màu ở mục 2. |
| P4 listing đầy đủ | **Chưa làm** | Vẫn "giữ mọi dòng …, đổi hai chỗ". |
| P5 khớp số giữa biểu đồ và công thức | **Làm một phần** | Thêm "**Giả thiết:** đoạn chia hết cho $b_b$" (`s03-02`) và nhãn "số đếm" trên bốn cột (`s03-04`). Tốt, nhưng hai thứ này nằm cách nhau hai trang, và chưa có câu "lô cuối ngắn". Lời giải theo tỉ số, vạch 1 848 ms và hàng $(2\tC p-1)/b_b$ đều chưa có. |
| P6 giới hạn và câu so sánh trước listing chọn thay thế | **Làm một phần** | Có "TẠO-ĐOẠN, $M=3$: 134 đoạn, 8 lượt." Còn thiếu "vì sao lô không giúp" và "muốn bớt lượt phải làm đoạn dài hơn". Câu ý tưởng chưa có vế kết quả. |
| P7 kết luận trên `s03-06` | **Đã làm tốt** | "Đoạn 1 dài 6 bản ghi, gấp đôi $m=3$." Thêm câu "khóa là cặp (chữ cái, số)" cũng giải được một phần lo ngại về phép so cặp khóa. |
| P8 `s03-09`: đóng bài toán, làm lại hình | **Làm một phần** | Dòng $M=3$ đã lên mặt trang, đúng ý. Hình xe ủi chưa có chú giải ánh xạ. Mục "Quyết định" và "Sản phẩm" lại ghi dòng $M=3$ "chuyển xuống ghi chú diễn giả", mâu thuẫn với mặt trang (xem phần mâu thuẫn bên dưới). |
| P9 cột lý do ở `s03-08` | **Làm rất ít** | (a) có hai bước giữ nhưng mất phát biểu bất biến và bước *mở đoạn mới*. (b) giữ nguyên. Chưa có (c) ca tốt nhất. |
| P10 độ phức tạp của chọn thay thế | **Làm một phần, tốt** | Hàng "chi phí" ở `s03-08`. Thiếu bộ nhớ dùng chung $m$ chỗ, và chưa quyết định cách nói về số lần định vị. |
| P11 ca xấu nhất | Chưa làm (đề xuất tùy chọn) | — |
| Fragment tách để dự đoán | Chưa làm | Fragment vẫn hiện $y$ và mũi tên cùng một lượt bấm. |
| Ứng dụng thực tế (NX 13.17) | Chưa làm | Mặt trang mạch 3 vẫn không có hệ thống thật nào. |
| Bài tập cho $b_b$; Bài tập 13.3 đủ (a), (b) | **Lùi** | Dòng Bài tập 13.3 cũng biến mất khỏi mặt trang `s03-09` (xem bên dưới). |
| Hình đề xuất 3 (dải $m$ ô chung cho H và E) | Chưa làm | — |

---

## Mâu thuẫn bên trong storyboard (mới hoặc còn sót)

1. **`s03-09`, dòng $M=3$:** mặt trang có dòng "$M=3$, đoạn $2M$: 67 đoạn, 7 lượt…". Nhưng "Quyết định" ghi "dòng $M=3$ … chuyển xuống ghi chú diễn giả", và "Sản phẩm" ghi "(ghi chú diễn giả)". Cần sửa hai trường này cho khớp mặt trang.
2. **Bài tập 13.3:** câu dẫn của mạch ghi "Bài tập 13.3 một dòng ở `s03-09`". "Quyết định" của `s03-09` cũng ghi "Bài tập 13.3 một dòng thay cho trang đề riêng". Nhưng mặt trang `s03-09` không có dòng này, còn `storyboard-chung.md` mục 0, điểm 9 ghi "13.3 chỉ ở bảng 'Bài tập về nhà' (v3)". Ba chỗ nói ba cách khác nhau. Hệ quả: mạch 3 không có bước 10 trên trang chiếu.
3. **`s03-04`:** "Mục đích" ghi "nêu giới hạn của cải tiến khi $M=3$", mặt trang thì không có. `s03-05` ("Dữ kiện kế thừa: giới hạn $D$ (`s03-04`)") và `s03-09` ("$M=3$, 8 lượt (`s03-04`)") đều trỏ về một dòng không tồn tại.
4. **`s03-04`, chữ "vẫn 2 lượt":** $b_b=1$ chỉ có 1 lượt, nên chữ "vẫn" sai nghĩa. Nên viết "cũng 2 lượt như $b_b=2$".
5. **`s03-02`, màu:** trang không có biểu diễn thứ hai mà vẫn tô $\tB S$, $\tC p$, trái quy ước ở mục 2 ("Chỉ tô khi trang có biểu diễn thứ hai").
6. **`s03-08`, nhãn "Bất biến:":** nhãn này đứng trước hai bước giữ chứ không đứng trước bất biến, nên sinh viên sẽ ghi nhầm "bất biến là: xuất lấy nhỏ nhất".

---

## Kiểm trình tự NT-DSFA-14

Hai cải tiến đi vòng rút gọn. Bài toán, ví dụ, ứng dụng và tính chất kế thừa từ mạch 1–2.

| Bước | Cải tiến 1: lô $b_b$ | Cải tiến 2: chọn thay thế |
|---|---|---|
| Giới hạn mở cải tiến | `s03-01`: đạt (1 728/1 848). | `s03-05`: có số (134 đoạn, 8 lượt). **Lệch:** thiếu lý do lô không giúp được, và thiếu mối nối "bớt $D$ thì bớt $\tC p$". |
| Ý tưởng | `s03-01`: đạt. **Lệch:** cái giá chỉ có nhãn "K giảm". | `s03-05`: có, chung trang với listing (chấp nhận cho vòng rút gọn). Thiếu vế "nên đoạn dài hơn $m$". |
| Mã giả đầy đủ, hàm con có tên | **Lệch:** listing dạng hiệu. Thiếu dòng $K\leftarrow\lfloor M/b_b\rfloor-1$ của SẮP-XẾP-NGOÀI. | `s03-05`: đạt. |
| Chạy tay ngay sau mã giả, hiện dần | Không có. Vòng rút gọn cho phép bỏ. `s03-03`, `s03-04` là ví dụ tính chi phí. | `s03-06`, `s03-07`: đạt, số liệu khớp Ví dụ 13.8. **Lệch nhỏ:** fragment không chừa khoảnh khắc để dự đoán. |
| Cài đặt | Bỏ, đúng quyết định. | Bỏ, đúng quyết định. |
| Bất biến và cách giữ | Không cần. | `s03-08`: **lệch một phần.** Có cách giữ, thiếu phát biểu bất biến và bước *mở đoạn mới*. (b) không có lý do. |
| Thời gian, bộ nhớ | **Lệch một phần:** có số lần định vị, không có số lần truyền (số 200 thành số lạ). Ràng buộc $(K+1)b_b\le M$ chỉ có trong hình. | `s03-08`: thời gian có. Bộ nhớ ($H$, $E$ chung $m$ chỗ) chưa có. |
| Tốt nhất, xấu nhất, trung bình | Biểu đồ `s03-04` thay vai này: đạt. | **Lệch một phần:** trung bình $2M$ (`s03-09`) và cận dưới $m$ có. Tốt nhất (MĐ 13.15(c)) không lên trang. Xấu nhất không có. |
| Ứng dụng thực tế | **Thiếu** (NX 13.17: `tuplesort.c`). | **Thiếu** (PostgreSQL 9.6–10, bỏ ở 11). |
| Bài tập cuối mạch | **Thiếu.** | **Thiếu trên mặt trang** (mâu thuẫn 2 ở trên). |

Thứ tự các trang hợp lý: ý tưởng → mã giả và chi phí → câu hỏi → lời giải → ý tưởng 2 → listing → chạy tay → tính đúng → trung bình. Chỗ lệch thực sự là các bước bị bỏ hoặc chỉ nằm ở "Mục đích", không phải thứ tự.

---

## Đề xuất theo trang

Lưu ý chung: công thức hiển thị không tính vào số đếm (mục 2). Nhiều đề xuất dưới đây đặt số liệu vào công thức hiển thị để thêm thông tin mà không vượt trần.

### Ưu tiên 1: sửa các chỗ "không rút ra được"

**`s03-01`: cái giá của lô.** Thay công thức hiển thị bằng:
$$K=\Bigl\lfloor\frac{M}{b_b}\Bigr\rfloor-1:\quad b_b=1\Rightarrow K=24\ge D=16\ (1\text{ lượt});\quad b_b=5\Rightarrow K=4<16\ (2\text{ lượt})$$
- Đổi nhãn hình "K giảm" thành "K: 24 → 4" và nhãn "b" thành "$b_b$".
- Sinh viên thấy ngay hai đại lượng đi ngược chiều: lô lớn thì ít đường hơn và có thể thêm lượt. Câu hỏi ở `s03-03` vì vậy trở thành câu hỏi thật: biết có thêm lượt, liệu có lợi không.

**`s03-02`: tách hai việc của trang.** Trang hiện vừa listing dạng hiệu, vừa công thức, vừa dòng thay số.
- **`s03-02` chỉ giữ listing đầy đủ (P4).**
  - Cột trái: ĐỌC-LÔ (3 dòng) và dòng "SẮP-XẾP-NGOÀI: $K\leftarrow\lfloor M/b_b\rfloor-1$ ▷ đổi".
  - Cột phải: TRỘN-NHIỀU-ĐƯỜNG 12 dòng của `s02-06`. Hai dòng *nạp khối đầu*, *nạp khối kế tiếp* thay bằng `ĐỌC-LÔ(Lᵢ) ▷ đổi`; dòng khối ra thêm `▷ đổi`.
  - Mỗi cột đều ≤ 14 dòng.
- **Đưa MĐ 13.13 sang đầu `s03-03`.** Trang này hiện mới 26/40 chữ và không có hình. Công thức đứng ngay trước câu hỏi nên được dùng để trả lời câu hỏi.
  - Ba nhãn: (1) tạo đoạn · (2) số lô mỗi lượt · (3) mỗi lô qua đĩa mấy lần.
  - Dòng thay số hiển thị:
    $$b_b=5:\ \tC p=\lceil\log_4 16\rceil=2;\ \text{truyền }400\cdot5=2\,000;\ \tB S=32+80\cdot3=272;\ 2\,000\cdot0{,}1+272\cdot4=1\,288\ \text{ms}$$
  - Câu "Trực quan." viết đủ hai vế: "Mỗi lô một lần định vị; lô lớn thì ít đường, có thể thêm lượt."
  - Giữ màu, vì trang này có biểu đồ ở trang kế. Nếu muốn chặt, chỉ tô khi biểu đồ cũng dùng `term-b`.

**`s03-04`: trả lời bằng tỉ số.** Thay hai dòng lời giải:
- "**Lời giải:** tăng. $K=11<16$: thêm một lượt; mỗi lô qua đĩa 3 lần thay cho 1, lô chỉ gấp 2: $3/2>1$."
- "$b_b=5$: **cũng** 2 lượt, nhưng $3/5<1$: 272 lần định vị, 1 288 ms."
- Một dòng nhỏ dưới hình: "$b_b=2$: công thức 2 728; đếm 2 768 vì lô cuối của đoạn 25 khối ngắn hơn." Dòng này nối nhãn "số đếm" với giả thiết chia hết.
- Thêm vào hình một vạch đứt ngang ở 1 848 ms, nhãn "$b_b=1$". Dưới trục, thêm hàng $(2\tC p-1)/b_b$: 1 · 1,5 · 0,75 · 0,6 · 0,83 · 0,88. Thứ tự chiều cao các cột gần như theo hàng số này.

**`s03-05`: cầu nối giữa hai cải tiến** (bản rút gọn của P1, không cần hình mới). Câu đầu trang đổi thành "$M=3$: lô không dùng được, $\lfloor3/2\rfloor-1=0$; TẠO-ĐOẠN cho 134 đoạn, 8 lượt." Thêm công thức hiển thị có ngoặc dưới:
$$\underbrace{\Bigl\lceil\frac{b_r}{b_b}\Bigr\rceil}_{\text{lô: chia }b_b}(2\tC p-1),\qquad \tC p=\bigl\lceil\log_K \underbrace{D}_{\text{bớt }D}\bigr\rceil$$
- Câu ý tưởng thêm vế "…nên đoạn dài hơn $m$".
- Dời hàng "chi phí" từ `s03-08` về đây, như khối Thuật toán 13.14 của ghi chú. Khi đó vòng rút gọn (ý tưởng, mã giả, độ phức tạp) nằm gọn trên một trang, và `s03-08` có chỗ cho lý do.

**`s03-08`: viết lại ba hàng** (tổng vẫn khoảng 40 chữ, vì hàng chi phí đã dời đi):
- (a) "mỗi đoạn đã sắp" | "**Bất biến:** mọi bản ghi trong $H$ ≥ cuối đoạn. *Xuất* lấy nhỏ nhất; *nhận* chỉ khi $y\ge x$; *mở đoạn mới*: đoạn rỗng."
- (b) "mọi đoạn trừ đoạn cuối dài ít nhất $m$" | "Mỗi *xuất* kèm một lần đọc: $\lvert H\rvert+\lvert E\rvert=m$; đoạn mở với $\lvert H\rvert=m$, cả $m$ xuất trong đoạn."
- (c) "đầu vào đã sắp: một đoạn" | "không lần *để dành* nào". Ca tốt nhất này có trong MĐ 13.15(c).
- Ca xấu nhất (đầu vào sắp ngược: mọi $y$ đều bị để dành, mỗi đoạn dài đúng $m$, bằng TẠO-ĐOẠN) không có trong ghi chú. Tác giả quyết định đưa vào ghi chú diễn giả hay bỏ.

**`s03-09`: chú giải xe ủi và số có nguồn.**
- Đổi dòng $M=3$ thành công thức hiển thị:
  $$M=3:\ D\approx\Bigl\lceil\tfrac{400}{6}\Bigr\rceil=67,\ \tC p=\lceil\log_2 67\rceil=7;\ 400(2\cdot7+1)=6\,000\ \text{thay cho}\ 400\cdot17=6\,800$$
  Cách này nối số với công thức và tiết kiệm khoảng 10 chữ.
- Dùng chỗ tiết kiệm được cho:
  - dòng "**Bài tập 13.3.** Chọn thay thế, $m=3$, dữ liệu Bài tập 13.2: viết các đoạn; so số đoạn, số lượt.";
  - hoặc dòng ứng dụng "PostgreSQL 9.6–10 dùng chọn thay thế cho đoạn đầu; bản 11 bỏ."
- Sửa "Quyết định" và "Sản phẩm" cho khớp mặt trang. Thống nhất chỗ đặt Bài tập 13.3 với `storyboard-chung.md` mục 0, điểm 9.
- Làm lại hình (mô tả ở mục Hình đề xuất bên dưới).

### Ưu tiên 2

- **`s03-06`, `s03-07`: chừa chỗ dự đoán.** Ở hai quyết định "để dành" đầu tiên (b14 ở lượt 2, d21 ở lượt 5), tách thành hai fragment: hiện $x$, $y$ trước, mũi tên sau. Ghi phép so cạnh mũi tên ở các hàng dễ nhầm: "e16 ≥ d31 (e > d)", "d21 < g24".
- **`s03-06`: thêm một dải "đoạn 1" dài dần qua từng hàng.** Sinh viên thấy đoạn lớn lên trong khi heap co lại.
- **`s03-07`: câu cuối thêm "12 bản ghi: quá ít để bớt lượt; 400 khối: xem tiếp".** Câu này dẫn sang `s03-09` và tránh để sinh viên kết luận rằng chọn thay thế vô ích.
- **`s03-04`: ứng dụng.** Một dòng "PostgreSQL `tuplesort.c` đọc trước theo lô, đúng vai $b_b$", hoặc đặt ở ghi chú diễn giả nếu chạm trần.
- **`s03-03`: bài tập cho $b_b$.** Có thể dùng câu tự kiểm tra 1 của ghi chú ($b_b=3$: 434 theo công thức, 446 theo số đếm) làm bài tập về nhà kèm theo.

---

## Hình đề xuất

1. **`thoi-gian-theo-bb-slide.svg` (`s03-04`), bổ sung:**
   - vạch đứt ở 1 848 ms, nhãn "$b_b=1$";
   - hàng số $(2\tC p-1)/b_b$ dưới trục;
   - nhãn đầu cột $b_b=2$ "K=11: thêm lượt", cột $b_b=5$ "K=4: lô ×5";
   - giữ nhãn "số đếm".
2. **`chon-thay-the-run-a/b` (`s03-06`, `s03-07`):** vẽ bộ nhớ thành một dải đúng 3 ô.
   - Mỗi ô ghi bản ghi và nhãn "H" (viền liền) hoặc "E" (viền đứt, nền chấm).
   - Bên phải là dải "đoạn hiện tại" dài dần; bản ghi cuối viền đậm, nhãn "ngưỡng".
   - Khi cả 3 ô là "E", hiện nhãn "mở đoạn mới".
   - Hình này minh họa trực tiếp $\lvert H\rvert+\lvert E\rvert=3$ của `s03-08`(b), và nối sang hình xe ủi.
3. **`xe-ui-tuyet-slide.svg` (`s03-09`), hai tầng:**
   - *Tầng trên:* đường tròn và xe ủi, kèm chú giải bốn dòng: "vòng tròn: khóa" · "xe: khóa vừa xuất" · "tuyết rơi: bản ghi đọc vào" · "tuyết trên đường: $m$ bản ghi". Mỗi nhãn ≤ 5 âm tiết, hoặc tính đủ âm tiết vào số đếm.
   - *Tầng dưới:* cắt vòng tại vị trí xe và trải thành trục ngang "khóa".
     - Một tam giác: dày 0 ngay sau xe, dày nhất ngay trước xe; nhãn "trong bộ nhớ: $m$".
     - Một hình chữ nhật viền đứt cùng đáy, cao bằng đỉnh tam giác; nhãn "dọn 1 vòng: $2m$".
     - Dấu "= ½" giữa hai hình.
   - Sinh viên tự suy được hệ số 2 bằng diện tích tam giác, đúng lập luận của Nhận xét 13.16, mà không cần chứng minh của Knuth.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
