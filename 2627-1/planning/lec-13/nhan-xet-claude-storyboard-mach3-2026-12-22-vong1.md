# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà soát storyboard Bài 13, mạch 3: Khối đệm cho mỗi đoạn và chọn thay thế

Mã trang viết gọn `s03-xx`, tức `lec13-s03-xx`.

---

## Kể lại như sinh viên

*Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của `s03-00` … `s03-09`. Ghi chú bài giảng và ghi chú diễn giả tôi không đọc.*

### 1. Ý đồ của phần này

Ở mạch trước, sắp xếp–trộn bảng đăng ký học với $M=25$ mất 1 848 ms. Trong đó 1 728 ms là thời gian định vị (`s03-01`). Với $M=3$ thì cần tới 8 lượt trộn (`s03-04`). Phần này đưa ra hai cách sửa, đúng như câu dẫn của `s03-00`: đọc cả lô khối liền nhau để bớt lần định vị, và dùng chọn thay thế để bớt số đoạn. Đi hết mạch, tôi biết $b_b=5$ cho 1 288 ms. Tôi cũng biết chọn thay thế cho đoạn dài trung bình $2M$.

Có ba chỗ tôi không kể được:
- **Bớt số đoạn thì được gì?** Tôi đoán là bớt lượt. Nhưng không trang nào nói số lượt phụ thuộc số đoạn: $\tC p=\lceil\log_K D\rceil$. Chỗ này không rút ra được từ trang chiếu (`s03-05`).
- **Chọn thay thế có rút ngắn phép sắp 8 lượt khi $M=3$ không?** Ví dụ duy nhất trên mặt trang kết luận "vẫn cần 2 lượt" (`s03-07`). `s03-09` thì chỉ nói "đoạn trung bình $2M$". Bài toán mở ra ở `s03-04` không được đóng lại. Không rút ra được từ trang chiếu (`s03-07`, `s03-09`).
- **Hai cải tiến cùng sửa một công thức chi phí ở hai chỗ khác nhau.** Không trang nào đặt chúng cạnh nhau, nên tôi không thấy được điều đó.

### 2. Từng phương pháp

**a) Khối đệm $b_b$: đọc theo lô (ĐỌC-LÔ, TRỘN-NHIỀU-ĐƯỜNG theo lô)**

- *Ý tưởng trong một câu:* mỗi lần cần dữ liệu của một đoạn, đọc liền $b_b$ khối, nên một lần định vị phục vụ $b_b$ khối.
- *Từng bước:* thuật toán giữ nguyên cách trộn cũ. Khi nạp khối đầu hay khối kế tiếp của một đoạn, nó gọi ĐỌC-LÔ: định vị một lần rồi đọc tối đa $b_b$ khối liền nhau. Khối ra cũng gồm $b_b$ khối và được ghi một mạch khi đầy (`s03-02`).
- *Vì sao giải được vấn đề:* định vị chiếm phần lớn thời gian, và mỗi lô chỉ tốn một lần định vị (`s03-01`, `s03-02`).
- *Cái giá:* tôi thấy $K$ giảm từ 24 xuống 4. Nhưng **$K$ nhỏ thì sao?** Câu "ít đường trộn thì có thể thêm lượt" không có trên `s03-01`. Nó chỉ có ở mục "Mục đích". Ở `s03-02`, tôi không biết $b_b=5$ cần 2 lượt thay cho 1. Tôi cũng không biết số "200" trong $200+272\cdot4$ là 2 000 lần truyền. Hai điều này không rút ra được từ trang chiếu (`s03-01`, `s03-02`). Tôi chỉ hiểu được ở `s03-04`, khi đọc "p = …" trên đầu cột.
- *Khác phương pháp trước:* trước đây mỗi đoạn chiếm 1 khối đệm. Bây giờ mỗi đoạn chiếm $b_b$ khối.
- *Điều tôi không giải thích được:* $b_b=5$ cũng thêm một lượt ($K=4<16$) mà vẫn nhanh nhất. Lời giải ở `s03-04` lại nói $b_b=2$ chậm vì "thêm một lượt". Vậy vì sao thêm lượt làm $b_b=2$ chậm đi mà $b_b=5$ thì không? Không rút ra được từ trang chiếu (`s03-04`).

**b) Chọn thay thế (CHỌN-THAY-THẾ)**

- *Ý tưởng trong một câu:* heap giữ $m$ bản ghi, mỗi lần xuất bản ghi nhỏ nhất. Bản ghi mới đọc vào mà nhỏ hơn bản ghi vừa xuất thì để dành cho đoạn sau (`s03-05`).
- *Từng bước:*
  1. Vun heap từ $m$ bản ghi đầu.
  2. Lặp: lấy đỉnh, ghi vào cuối đoạn, rồi đọc bản ghi kế. Nếu nó không nhỏ hơn bản ghi vừa xuất thì cho vào heap, ngược lại thì cho vào ngăn để dành.
  3. Khi heap cạn, đóng đoạn, vun heap từ ngăn để dành và mở đoạn mới (listing `s03-05`, chạy tay `s03-06`, `s03-07`).
- *Vì sao giải được vấn đề:* bản ghi đọc vào sau vẫn vào được đoạn hiện tại, nên đoạn dài hơn $m$. Hình `s03-06` cho đoạn 1 dài 6 với $m=3$. Câu kết luận "6 = $2m$, gấp đôi TẠO-ĐOẠN" lại không có trên mặt trang `s03-06`. Nó chỉ nằm ở mục "Mục đích".
- *Khác phương pháp trước:* tôi chỉ biết qua kết quả: TẠO-ĐOẠN cho 4 đoạn dài 3 (`s03-07`). Khác biệt về cách làm thì không trang nào đặt cạnh nhau. TẠO-ĐOẠN đọc đủ $M$ khối, sắp rồi ghi một lần. Chọn thay thế xuất một bản ghi rồi nạp một bản ghi, liên tục. Chỗ này không rút ra được từ trang chiếu (`s03-05`).
- *Độ phức tạp của chính bước chọn thay thế:* thời gian heap, số lần truyền, bộ nhớ. Không rút ra được từ trang chiếu (không trang nào).

**c) Xe ủi tuyết (`s03-09`)**

Tôi thấy một đường tròn, một xe ủi và một lớp tuyết hình nêm, có nhãn "đoạn hiện tại", "để dành", "mỗi vòng: 2m". Tôi không kể lại được:
- đường tròn ứng với gì (miền khóa);
- tuyết rơi là gì (bản ghi mới với khóa ngẫu nhiên);
- vị trí xe là gì (khóa vừa xuất);
- lớp tuyết trên đường là gì ($m$ bản ghi trong bộ nhớ);
- vì sao lớp nêm bằng nửa lượng dọn một vòng (độ dày tăng đều theo thời gian từ lúc xe đi qua, nên phần dưới đường dốc là một tam giác).

Không rút ra được từ trang chiếu (`s03-09`). Câu "Trực quan." đã bị chuyển xuống ghi chú diễn giả.

### 3. Các công thức chính

| Công thức (trang) | Kể lại được từ mặt trang | Không rút ra được |
|---|---|---|
| $K=\lfloor M/b_b\rfloor-1$ (`s03-01`) | $M/b_b$ là số lô vừa bộ nhớ. Trừ 1 vì khối ra cũng chiếm một lô (hình `bo-nho-lo.svg`). $K$ là số đoạn trộn cùng lúc. | Hệ quả: $K<D$ thì thêm lượt. Hình ghi nhãn "b" chứ không phải "$b_b$". |
| $\tB S=2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2\tC p-1)$ (`s03-02`) | Thành phần (1) là số lô mỗi lượt, mỗi lô một lần định vị. | $2\lceil b_r/M\rceil$ và $(2p-1)$ không có nhãn. Muốn hiểu phải nhớ `s02-10`: bước *tạo đoạn* đọc và ghi mỗi đoạn một mạch; mỗi *lượt trộn j* đọc và ghi; *lượt cuối* chỉ đọc. Chỗ $p$ đổi theo $K$, tức theo $b_b$, cũng không được nói. |
| $200+272\cdot4=1\,288$ (`s03-02`) | 272 lần định vị, mỗi lần 4 ms. | Số 200 lấy từ $400\cdot(2p+1)\cdot0{,}1$ với $p=2$. Công thức số lần truyền không có trên trang. |
| Lời giải $2\,768>1\,848$ (`s03-04`) | Thêm lượt thì chậm hơn. | Thay $b_b=2$ vào công thức `s03-02` được $32+200\cdot3=632$ lần định vị, tức 2 728 ms, không phải 2 768. Mặt trang không nói các cột $b_b=2,4,6,8$ là số **đếm** trên đĩa mô phỏng, vì lô cuối của đoạn 25 khối ngắn hơn $b_b$. Sinh viên sẽ tưởng mình tính sai. |
| $m=Mf_r$ (`s03-05`) | $M$ khối, mỗi khối $f_r$ bản ghi. | Khối đệm vào và khối ra không được tính. Chỗ này không được nói. |
| Bất biến và $\lvert H\rvert+\lvert E\rvert=m$ (`s03-08`) | Đọc được hai câu phát biểu. | Vì sao *xuất* và *nhận vào đoạn hiện tại* giữ bất biến. Vì sao tổng bằng $m$: mỗi lần *xuất* đi kèm một lần đọc. Vì sao điều đó cho đoạn dài ít nhất $m$: đoạn mới mở với đúng $m$ bản ghi trong heap, và cả $m$ đều xuất trong đoạn đó. Cột "lý do" chỉ ghi "bất biến", nên không kể lại được. |
| $\lceil\log_23\rceil=2$ (`s03-07`) | Ba đoạn, trộn hai đường, 2 lượt. | Không có. |
| $2M$ (`s03-09`) | Đoạn trung bình $2M$ khối. | Hệ số 2 đến từ đâu (xem mục c). |

**Kết luận phần kể lại:** tôi kể được cách hai thuật toán chạy, nhờ listing và hai trang chạy tay. Tôi chưa kể được trọn **ý đồ** vì có ba chỗ trống: vì sao bớt đoạn thì bớt lượt, chọn thay thế thắng được bao nhiêu trên bảng đăng ký học, và vì sao có hệ số 2. Tôi cũng chưa nối được các con số với công thức ở `s03-02` và `s03-04`.

---

## Kiểm trình tự NT-DSFA-14

Mạch 3 gồm hai cải tiến, nên mỗi cải tiến đi vòng rút gọn từ bước *ý tưởng*: ý tưởng, mã giả, độ phức tạp. Bài toán, ví dụ, ứng dụng và tính chất đã có ở mạch 1–2.

| Bước | Cải tiến 1: khối đệm $b_b$ | Cải tiến 2: chọn thay thế |
|---|---|---|
| Giới hạn mở cải tiến | `s03-01`: có, kèm con số (1 728/1 848 ms) | **Lệch.** Không trang nào nêu giới hạn "TẠO-ĐOẠN cho đúng $\lceil b_r/M\rceil$ đoạn, và $\tC p$ chỉ giảm khi $D$ giảm". Dòng "$M=3$ … vẫn 8 lượt" ở `s03-04` là mầm của giới hạn, nhưng thiếu vế "nên phải làm đoạn dài hơn $M$". |
| Ý tưởng | `s03-01`: có. Cái giá ($K$ nhỏ thì có thể thêm lượt) không thành chữ trên mặt trang. | `s03-05`: một câu, chung trang với listing (chấp nhận được cho vòng rút gọn). Thiếu vế "nên đoạn dài hơn $m$" và thiếu phần so với TẠO-ĐOẠN. |
| Mã giả đầy đủ các bước, hàm con có tên | **Lệch.** `s03-02` viết dạng hiệu: "giữ mọi dòng của TRỘN-NHIỀU-ĐƯỜNG, đổi hai chỗ". Sinh viên phải tự ghép với listing `s02-05`. Dòng $K\leftarrow\lfloor M/b_b\rfloor-1$ trong SẮP-XẾP-NGOÀI không xuất hiện. | `s03-05`: đủ bước, gọi VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO, có nhãn ▷ khớp fragment. Đạt. |
| Chạy tay ngay sau mã giả, hiện dần | Không có. Vòng rút gọn cho phép bỏ, nhưng `s03-03`/`s03-04` là ví dụ tính chi phí, không phải chạy tay. | `s03-06`, `s03-07`: đạt, đúng số liệu (đã kiểm từng bước). Dòng kết luận "đoạn 1 = $2m$" thiếu trên `s03-06`. Bảng không có cột "đoạn hiện tại đến lúc này". |
| Cài đặt | Bỏ (đúng quyết định vòng rút gọn) | Bỏ (đúng quyết định vòng rút gọn) |
| Đánh giá: bất biến và cách giữ | Không cần | **Lệch một phần.** `s03-08` nêu bất biến nhưng không nêu *cách giữ* qua ba bước *xuất*, *nhận vào đoạn hiện tại*, *mở đoạn mới*. |
| Đánh giá: thời gian, bộ nhớ | **Lệch một phần.** Chỉ có số lần định vị. Số lần truyền $b_r(2\tC p+1)$ và việc nó **tăng** theo $\tC p$ không có trên mặt trang, nên số 200 ở `s03-02` thành số lạ. Ràng buộc bộ nhớ $(K+1)b_b\le M$ chỉ có trong hình. | **Lệch.** Không có trên mặt trang: $O(n_r\log m)$ phép heap; khoảng $2b_r$ lần truyền, nhiều nhất $2b_r+D$; bộ nhớ $m$ chỗ dùng chung cho $H$ và $E$. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | Biểu đồ `s03-04` thay vai này (tốt nhất $b_b=5$). Đạt. | **Lệch một phần.** Có trung bình $2M$ (`s03-09`) và cận dưới $m$ (`s03-08`(b)). Tốt nhất, MĐ 13.15(c) "đầu vào đã sắp thì cho một đoạn", nằm trong ghi chú mà không lên trang. Trường hợp xấu không được gọi tên. |
| Ứng dụng thực tế (tùy chọn ở cải tiến) | Nhận xét 13.17: `tuplesort.c` đọc trước theo lô, đúng vai $b_b$. Không có trên trang mạch 3. | Nhận xét 13.17: PostgreSQL 9.6–10 có `replacement_sort_tuples`, PostgreSQL 11 bỏ tham số này. Không có trên trang. |
| Bài tập cuối mạch | Không có bài cho $b_b$. Câu tự kiểm tra 1 của ghi chú ($b_b=3$, đoạn không chia hết) là ứng viên tốt. | Bài tập 13.3 chỉ một dòng ở `s03-09`, chung trang với Nhận xét, không nêu yêu cầu (b) "so số đoạn, số lượt". |

**Lệch thứ tự bên trong trang:** `s03-02` đặt công thức chi phí trước ví dụ (`s03-03`, `s03-04`). Thứ tự này đúng với vòng rút gọn. Nhưng `s03-03` giao việc "tính", trong khi công thức `s03-02` lại cho số khác với đáp án (2 728 so với 2 768). Ví dụ và toán vênh nhau ngay chỗ câu hỏi của mạch.

---

## Vấn đề và đề xuất theo trang

Thứ tự ưu tiên: các chỗ "không rút ra được" trước.

### Ưu tiên 1: những chỗ làm hỏng phần kể lại

**P1. Thiếu một bản đồ cho cả mạch (`s03-00` hoặc đầu `s03-01`).** Đề xuất thêm hình nhỏ `ban-do-cai-tien-slide.svg`:
- Chép công thức định vị của `s02-10` rồi gắn hai mũi tên.
- Mũi tên 1 chỉ số hạng $b_r(2\tC p-1)$, nhãn "lô $b_b$: chia cho $b_b$".
- Mũi tên 2 chỉ $D$ trong $\tC p=\lceil\log_K D\rceil$, nhãn "chọn thay thế: bớt $D$".
- Một ngoặc nhỏ dưới $K$, nhãn "lô lớn: $K$ nhỏ".

Từ một hình này, sinh viên tự kể được ý đồ: hai đòn bẩy và cái giá của đòn bẩy thứ nhất. Trang tiêu đề chạm trần thấp, nên có thể đặt hình ở `s03-01` thay cho dòng $K$. Khi đó dòng $K$ dời sang `s03-02`.

**P2. `s03-01`: viết cái giá thành chữ.** Thêm dòng "Đổi lại: $b_b=5$ cho $K=4$ thay cho 24; $K<D=16$ thì thêm lượt". Tách số 432 thành "432 = 32 (*tạo đoạn*) + 400 (*lượt cuối*, mỗi khối một lần)", để sinh viên thấy lô nhắm vào số hạng 400. Đổi nhãn "b" trong `bo-nho-lo.svg` thành "$b_b$".

**P3. `s03-02`: thêm nhãn cho mọi số hạng và cho thấy $\tC p$ đổi.**
- Chú giải ba nhãn, khớp nhãn bảng `s02-10`: (1) *tạo đoạn* · (2) số lô mỗi lượt · (3) lượt đọc ghi: *lượt trộn j* hai lần, *lượt cuối* một lần.
- Dòng thay số viết đủ: "$b_b=5$: $K=4$, $\tC p=\lceil\log_4 16\rceil=2$; truyền $400\cdot5=2\,000$; định vị $32+80\cdot3=272$; $200+1\,088=1\,288$ ms".
- Thêm dòng số lần truyền $b_r(2\tC p+1)$, vì lô không đổi số lần truyền mỗi lượt nhưng có thể làm tăng số lượt.
- Câu "Trực quan." đổi thành "Mỗi lô một lần định vị; lô lớn thì ít đường, có thể thêm lượt". Câu cũ chỉ nói nửa ý.
- Ghi chú phụ: trang không có hình hay bảng mà vẫn tô $\tB S$, $\tC p$. Như vậy trái quy ước màu ở mục 2 của `storyboard-chung.md`. Bỏ màu, hoặc thêm bảng nhỏ ở P5.

**P4. `s03-02`: viết listing đầy đủ thay cho dạng hiệu (NT-DSFA-14 bước 6).**
- Cột phải: chép lại TRỘN-NHIỀU-ĐƯỜNG 12 dòng của `s02-05`, hai dòng đổi đánh dấu `▷ đổi`, nằm trong trần 14 dòng.
- Cột trái: ĐỌC-LÔ 3 dòng, thêm một dòng "SẮP-XẾP-NGOÀI: $K\leftarrow\lfloor M/b_b\rfloor-1$".

Sinh viên nhìn thấy thuật toán là một thể thống nhất mà vẫn thấy chỗ đổi.

**P5. `s03-03`/`s03-04`: số trên biểu đồ vênh với công thức.**
- Trên `s03-04`, thêm chú thích dưới hình: "$b_b=2,4,6,8$: đếm trên đĩa mô phỏng; đoạn 25 khối không chia hết $b_b$, lô cuối ngắn". Hoặc đặt giả thiết "đoạn chia hết cho $b_b$" ngay cạnh câu hỏi `s03-03`.
- Viết lời giải theo **tỉ số** thay cho chỉ "thêm một lượt". Số lần định vị của lượt trộn xấp xỉ $b_r\cdot(2\tC p-1)/b_b$. Với $b_b=2$, mỗi lượt chia đôi nhưng số lượt đọc ghi từ 1 lên 3: $3/2>1$, nên chậm hơn. Với $b_b=5$: $3/5<1$, nên nhanh hơn. Một dòng này trả lời đúng hiểu nhầm mà `s03-03` muốn làm lộ.
- Hình `thoi-gian-theo-bb-slide.svg` thêm hai thứ:
  - một vạch ngang đứt nét ở 1 848 ms, nhãn "$b_b=1$";
  - dưới mỗi cột, một hàng nhỏ ghi $(2\tC p-1)/b_b$: 1 · 1,5 · 0,75 · 0,6 · 0,83 · 0,88.

  Thứ tự các cột gần như theo đúng tỉ số này. Riêng $b_b=8$ còn chịu thêm 3 600 lần truyền.

**P6. `s03-05`: thêm câu nêu giới hạn và câu so sánh trước listing.**
- "TẠO-ĐOẠN: đoạn dài đúng $M$ khối, nên $D=\lceil b_r/M\rceil$. Muốn bớt lượt phải làm đoạn dài hơn." Có thể chuyển một vế xuống cuối `s03-04` thành câu nối.
- Câu ý tưởng thêm vế kết quả: "… bản ghi không nhỏ hơn vẫn vào đoạn hiện tại, nên đoạn dài hơn $m$."

**P7. `s03-06`: thiếu kết luận trên mặt trang.** Dòng cuối, hiện cùng lượt 6: "Đoạn 1 dài 6 $=2m$; TẠO-ĐOẠN cho đoạn dài 3."

**P8. `s03-09`: đóng bài toán mở ở `s03-04` ngay trên mặt trang.**
- Đưa dòng $M=3$ trở lại mặt trang: "$M=3$, khóa ngẫu nhiên: $D\approx\lceil400/6\rceil=67$, $\tC p=7$ thay cho 8; 6 000 thay cho 6 800 lần truyền." Không có dòng này, mạch kết thúc ở "vẫn 2 lượt" (`s03-07`), và sinh viên rút ra rằng chọn thay thế vô ích.
- Thay hình xe ủi bằng hình ở mục "Hình đề xuất" bên dưới, có chú giải ánh xạ.
- Nếu vượt trần chữ, tách Bài tập 13.3 ra trang riêng `s03-10`, đúng bước 10. Hoặc bỏ câu "Knuth 1998" khỏi mặt trang và để nó ở chú thích hình.

### Ưu tiên 2: đánh giá chưa đủ

**P9. `s03-08`: cột lý do phải là lý do.**
- (a) "*xuất* lấy nhỏ nhất, nên phần còn lại ≥ $x$; *nhận* chỉ đẩy $y\ge x$; *mở đoạn mới* bắt đầu từ đoạn rỗng."
- (b) "mỗi *xuất* đi kèm một lần đọc, nên $\lvert H\rvert+\lvert E\rvert=m$; đoạn mới mở với $\lvert H\rvert=m$, và cả $m$ đều xuất trong đoạn đó."
- Thêm hàng (c) "đầu vào đã sắp: một đoạn", để có trường hợp tốt nhất.
- Nếu vượt trần 40, rút câu "Bất biến:" vào hàng (a).

**P10. Độ phức tạp của CHỌN-THAY-THẾ chưa có trên trang nào.** Thêm một dòng ở `s03-08` hoặc `s03-09`: "Đọc $r$ một lần, ghi đoạn một lần: khoảng $2b_r$ lần truyền; $O(n_r\log m)$ phép heap; $H$ và $E$ chung $m$ chỗ."

Sinh viên cẩn thận sẽ hỏi thêm về số lần định vị của bước này. Thuật toán đọc và ghi xen kẽ từng khối. Theo mô hình đếm của chương, như vậy có thể tốn khoảng $2b_r$ lần định vị, so với $2\lceil b_r/M\rceil$ của TẠO-ĐOẠN. Ghi chú chỉ so số lần truyền. Đề nghị tác giả quyết định: hoặc nói rõ "so theo lần truyền", hoặc thêm một câu ở ghi chú diễn giả.

**P11. Trường hợp xấu (gợi ý; ghi chú chưa có, tác giả cân nhắc).** Với đầu vào sắp ngược, mỗi bản ghi đọc vào đều bị để dành, nên mỗi đoạn dài đúng $m$, bằng TẠO-ĐOẠN. Ghép với (b), (c) và $2M$ là đủ ba ca tốt nhất, trung bình, xấu nhất. Nếu không muốn đưa nội dung ngoài ghi chú lên mặt trang, đặt ở ghi chú diễn giả.

### Ưu tiên 3: tinh chỉnh

- **`s03-06`, `s03-07`: tạo chỗ để dự đoán.** Mỗi fragment hiện cả $y$ lẫn mũi tên "nhận/để dành" cùng lúc, nên việc "dự đoán" trên giấy không có khoảnh khắc nào để làm. Với hai lượt quyết định đầu (lượt 2 với b14, lượt 5 với d21), tách thành hai fragment: hiện $x$, $y$ trước, mũi tên sau. Trang có thêm 2 lượt bấm.
- **Phép so cặp khóa.** Ghi phép so cạnh mũi tên ở những hàng dễ nhầm: "e16 ≥ d31 (e > d)", "d21 < g24". Sinh viên dễ so theo số và hiểu nhầm.
- **Ứng dụng thực tế** (Nhận xét 13.17). Thêm một dòng ở `s03-04`: "PostgreSQL `tuplesort.c` đọc trước theo lô, đúng vai $b_b$". Thêm một dòng ở `s03-09`: "PostgreSQL 9.6–10 dùng chọn thay thế cho đoạn đầu; bản 11 bỏ". Có thể để cả hai ở ghi chú diễn giả. Mặt trang mạch 3 hiện không có hệ thống thật nào.
- **Bài tập cho $b_b$.** Thêm một dòng: "$b_r=400$, $M=25$, $b_b=3$: tính $K$, $\tC p$. MĐ 13.13 có đúng không?" Dòng Bài tập 13.3 nên nêu đủ hai yêu cầu (a), (b).

---

## Hình đề xuất

1. **`ban-do-cai-tien-slide.svg`** (`s03-01` hoặc `s03-00`): công thức định vị $2\lceil b_r/M\rceil+b_r(2\tC p-1)$, $\tC p=\lceil\log_K D\rceil$, viết to.
   - Mũi tên khung liền nét trỏ vào $b_r$ của số hạng thứ hai, nhãn "lô $b_b$: $b_r\to b_r/b_b$".
   - Mũi tên khung đứt nét trỏ vào $D$, nhãn "chọn thay thế: $D\to D/2$".
   - Ngoặc dưới $K$, nhãn "giá: $K$ nhỏ".
   - Hai kiểu khung (liền, đứt) phân biệt hai cải tiến mà không cần màu.

2. **`s03-04`, bổ sung cho biểu đồ cột:**
   - Vạch tham chiếu 1 848 ms.
   - Hàng số $(2\tC p-1)/b_b$ dưới trục.
   - Cột $b_b=2$: nhãn "$K=11<16$: thêm lượt". Cột $b_b=5$: nhãn "$K=4$: thêm lượt, lô ×5".
   - Chú thích "$b_b=2,4,6,8$: số đếm".

3. **`s03-06`, `s03-07`: bộ nhớ vẽ thành $m=3$ ô chung.** Thay hai nhóm $H$, $E$ tách rời bằng một dải 3 ô.
   - Mỗi ô ghi bản ghi và một nhãn chữ: "H" (nền trắng, viền liền) hoặc "E" (nền chấm, viền đứt).
   - Bên phải là một cột "đoạn hiện tại", dài dần qua từng hàng. Bản ghi cuối của đoạn có viền đậm, nhãn "ngưỡng".
   - Qua các hàng, ô "H" chuyển dần sang ô "E". Khi cả 3 ô là "E", hiện nhãn "mở đoạn mới".

   Hình này cho thấy trực tiếp $\lvert H\rvert+\lvert E\rvert=3$ của `s03-08`(b) và cơ chế kết thúc đoạn. Nó cũng nối thẳng với hình xe ủi: ô H là tuyết trước xe, ô E là tuyết sau xe.

4. **`xe-ui-tuyet-slide.svg` (`s03-09`) làm lại thành hai tầng:**
   - *Tầng trên:* đường tròn và xe ủi như kế hoạch. Thêm chú giải bốn dòng ngắn: "vòng tròn: khóa" · "xe: khóa vừa xuất" · "tuyết rơi: bản ghi đọc vào" · "tuyết trên đường: $m$ bản ghi trong bộ nhớ".
   - *Tầng dưới:* cắt đường tròn tại vị trí xe và trải phẳng thành trục ngang "khóa".
     - Một tam giác: độ dày bằng 0 ngay sau xe, tăng đều tới tối đa ngay trước xe. Nhãn "trong bộ nhớ: $m$".
     - Một hình chữ nhật viền đứt cùng đáy, cao bằng đỉnh tam giác. Nhãn "dọn trong 1 vòng: $2m$".
     - Một dấu "=½" giữa hai hình.

   Sinh viên tự suy được hệ số 2 bằng diện tích tam giác, không cần chứng minh của Knuth.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,0 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 7,5 |
