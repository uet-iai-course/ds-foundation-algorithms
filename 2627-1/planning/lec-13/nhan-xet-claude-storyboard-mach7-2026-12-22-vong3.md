# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Bài tập trên lớp", Bài 13: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Đã đọc xong storyboard, nhận xét trước, phần chung và các mục liên quan của ghi chú. Tôi đã tính lại toàn bộ số liệu. Báo cáo ở dưới.

# Rà soát lần 3: storyboard mạch 7 "Bài tập trên lớp" (Bài 13)

**Phạm vi.** Báo cáo dùng `s07-xx` thay cho `lec13-s07-xx`. Mã trang của bản này giống bản được nhận xét lần trước.

**Số liệu.** Tôi tính lại mọi số trên mặt trang, kể cả số trong hình mới. Tất cả đều khớp:
- 13.7: 53 010 s và 6 510 s, tỉ số 8,1; định vị chiếm 94%.
- 13.8: 500,04 s và 506,04 s, chênh +200 s và −194 s.
- 13.9 (a): 201 800 và 201 500 lần truyền.
- 13.9 (b): 14 500 lần truyền và 10 054 lần định vị với $M=30$.
- 13.9 (c): ngưỡng 29, với 29 + 1 > 28 và 28 + 1 ≤ 29. Cận $4\,600+4n_h$ khớp MĐ 13.32(c) khi $b_b=1$.
- 13.9 (d): bảng ba miền (47 300, 43 700, 8 300, 6 800, 7 012); 19 090 ms và 18 250 ms; bảng sáu hàng; bảng $M=30$.

Báo cáo vì vậy chỉ góp ý về cách trình bày, trình tự và tính nhất quán.

---

## 1. Kể lại như sinh viên

*Tôi đóng vai sinh viên học lần đầu, chỉ đọc mục "Mặt trang" và hình dự kiến.*

### 1.1. Ý đồ của phần này

"Phần này cho em ba bài tính. Bài 13.7 tính thời gian sắp một quan hệ 40 GB trên đĩa từ, với lô 1 khối và lô 100 khối. Bài 13.8 tính lại phép sắp đó trên flash và thấy kết luận đảo chiều. Bài 13.9 so ba cách kết nối hai quan hệ khi $M$ chạy từ 3 tới 799. Ở 13.9, đếm lần truyền thì băm thắng khi $M\le201$, nhưng tính thời gian thì kết nối theo khối thắng ở mọi $M$."

- **Vì sao cần làm ba bài này:** không rút ra được từ trang chiếu (`s07-00`). Trang tiêu đề vẫn chỉ liệt kê việc phải làm. Từ khóa vẫn là thao tác: "đổi dữ kiện · số lượt trộn · …".
- **Sợi chỉ chung:** bản này tiến bộ một chút. Dòng "Kết luận" ở `s07-13` giờ đã đóng được câu (d): "băm ít lần truyền hơn khi $M\le201$; theo khối nhanh hơn ở mọi $M$". Từ đó em hiểu được ý "đếm lần truyền và tính thời gian cho hai kết luận khác nhau" của riêng 13.9.
- **Ý chung của cả mạch:** không rút ra được từ trang chiếu (`s07-00`, `s07-13`). Ý đó là: *tỉ số giữa giá một lần định vị và giá một lần truyền quyết định cách nào nhanh*. Đĩa từ ở 13.7 có $t_S/t_T=50$, ở 13.9 bằng 40; flash bằng 2. Không trang nào nối 13.7 và 13.8 với 13.9.

### 1.2. Từng phương pháp

**(1) Sắp xếp–trộn ngoài bộ nhớ, $b_b=1$ (`s07-02`)**
- **Ý tưởng em đoán được:** "Cắt quan hệ thành 1 000 đoạn vừa bộ nhớ, sắp từng đoạn, rồi trộn tất cả trong một lượt vì trộn được 9 999 đoạn một lúc."
- **Không rút ra được từ trang chiếu (`s07-02`):**
  - $K$ là "số đoạn trộn cùng lúc". Em chỉ đoán được qua bất đẳng thức $K\ge D$.
  - Tên hai bước *tạo đoạn* (đọc, sắp, ghi) và *lượt cuối* (trộn rồi xuất thẳng, không ghi). Vì thiếu hai tên này, em không giải thích được hệ số $2p+1$.
  - Vì sao số lần định vị là $2D$ cộng $b_r(2p-1)$.
- Dòng "Nhắc lại" giữ nguyên so với bản trước.

**(2) Trộn theo lô, $b_b=100$ (`s07-03`)**
- **Ý tưởng em kể được:** "Đọc 100 khối liền nhau một lần, nên ít định vị hơn, nhưng chỉ trộn được 99 đường." Em kể được nhờ hình hai thanh.
- **Không rút ra được từ trang chiếu (`s07-03`):**
  - Lượt 1 biến 1 000 đoạn thành 11 đoạn, lượt cuối biến 11 đoạn thành kết quả. Trang chỉ có "$99<1\,000\le9\,801$".
  - Vì sao trừ 1 trong $K$: một lô dành cho đầu ra.
  - Vì sao mỗi lượt tốn $\lceil b_r/b_b\rceil$ lần định vị: mỗi lô một lần.
- **Khác cách (1):** bớt rất nhiều định vị, thêm một lượt truyền. Em kể được nhờ hình.

**(3) Cùng phép sắp trên flash (`s07-05`)**
- **Kể được đầy đủ.** Thuật toán không đổi, chỉ $t_T$ và $t_S$ đổi. Bảng tách cột truyền và cột định vị. Hình có thêm nhãn "+200 s" và "−194 s". Dòng lời giải nêu đúng cơ chế: lượt thêm tốn hơn phần định vị bớt được.
- **Còn thiếu:** tỉ số 50 của đĩa từ không đứng cạnh tỉ số 2 của flash. Em phải lật về `s07-02`.

**(4) Kết nối vòng lặp lồng theo khối (`s07-07`)**
- **Hình mới giúp em kể được:** "$r_1$ chia thành 134 nhóm 6 khối và nhóm cuối chỉ có 2 khối. $r_2$ chia đúng 250 nhóm."
- **Không rút ra được từ trang chiếu (`s07-07`):**
  - Vì sao nhóm có 6 khối ($M-2$: hai khối còn lại để đệm quan hệ trong và đầu ra).
  - **Mỗi nhóm quét trọn quan hệ kia một lần**, nên $\ell$ cũng là số lần quét. Đây là ý của thuật toán, nhưng cả hình lẫn chữ đều không nói.
  - Vì sao có $2\ell$ lần định vị.
  - Vì sao nhóm cuối viền đậm lại quan trọng. Em thấy $r_2$ làm quan hệ ngoài ít hơn, nhưng không biết điều đó trái với quy tắc "quan hệ ít khối hơn làm ngoài" (HQ 13.23). Em cũng không biết lý do: nhóm 2 khối vẫn quét trọn 1 500 khối của $r_2$. Mục "Mục đích" nêu ý này, nhưng mặt trang không nêu.

**(5) Kết nối trộn khi chưa sắp (`s07-08`)**
- **Kể được:** "Sắp $r_1$, ghi bản đã sắp; sắp $r_2$, ghi bản đã sắp; rồi trộn." Có thêm dòng thay số $M=30$.
- **Không rút ra được từ trang chiếu (`s07-08`):**
  - Hai hàng "sắp" chính là công thức của 13.7 với $b_r=800$ và $b_r=1\,500$. Trang không nhắc, nên em không thấy cầu nối giữa hai bài.
  - Vì sao phải ghi bản đã sắp: lượt cuối của phép sắp không ghi ra đĩa.
  - Vì sao trộn tốn một lần định vị cho mỗi khối.
- **Thứ tự đọc:** dòng "$M=30$: … 14 500 …" đứng *trước* bảng. Em đọc tổng trước khi thấy các phần cộng lại thành tổng đó.

**(6) Kết nối băm (`s07-09`)**
- **Hình mới giúp em kể được:** "Phân hoạch cần một ô ra cho mỗi phần và một ô vào. Với $M=28$ cần 30 ô nên thiếu 2. Với $M=29$ thì vừa." Lý do "+1" đã rõ.
- **Không rút ra được từ trang chiếu (`s07-09`):**
  - Phân hoạch xong thì làm gì (*dựng* bảng băm trên $r_{1,i}$, *dò* bằng $r_{2,i}$).
  - Vì sao $6\,900=3\cdot2\,300$ (đọc, ghi, đọc lại).
  - Vì sao có số hạng $4\lceil800/M\rceil$ và dấu "$\le$" (khối chưa đầy).
  - Hàng đệ quy bỏ qua những gì, và vì sao cơ số là $M-1$.

**(7) So sánh ở câu (d) (`s07-10` … `s07-12`)**
- **Kể được:**
  - Trang đề riêng cho em thời gian dự đoán trước khi xem lời giải.
  - Hình trục $M$ cho thấy ba miền và hai vạch 29, 202.
  - Từ ô "($\ell_1\le4$)", em suy được: từ $M=202$, theo khối quét $r_2$ không quá 4 lần, nên tốn không quá 6 800 lần truyền, ít hơn 6 900.
  - Lập luận kẹp theo thời gian có đủ hai vế: băm ≥ 19 090 ms, theo khối ≤ 18 250 ms khi $M\ge9$, cộng bảng sáu hàng cho $M\le8$.
- **Không rút ra được từ trang chiếu:**
  - Ý "băm đọc mỗi khối 3 lần, theo khối đọc $r_2$ $\ell$ lần, nên băm thắng khi $\ell>3$" (`s07-11`).
  - Số 4 600 lấy từ đâu: bước *phân hoạch* đọc rồi ghi mỗi khối, mỗi lần một lần định vị (`s07-12`).
  - Hình cho kết luận "không đổi chỗ" khi tính theo thời gian. Hình trục $M$ chỉ có ở `s07-11` (`s07-12`).

### 1.3. Từng công thức chính

| Công thức (trang) | Em kể được | Không rút ra được từ trang chiếu |
|---|---|---|
| $K=\lfloor M/b_b\rfloor-1$ (`s07-02`) | $b_b=1$ cho $K=M-1$; lô lớn thì $K$ nhỏ | $K$ là số đường trộn; "$-1$" là lô ra (`s07-02`) |
| Xác định $p$ bằng cách so $K$ với $D$ (`s07-02`, `s07-03`) | $K\ge D$ thì 1 lượt; $K<D\le K^2$ thì 2 lượt | Mỗi lượt chia số đoạn cho $K$; dãy 1 000 → 11 → 1 (`s07-03`) |
| $b_r(2p+1)$ (`s07-02`) | khoảng 3 lần số khối khi $p=1$ | *tạo đoạn* $2b_r$, *lượt trộn* $2b_r(p-1)$, *lượt cuối* $b_r$ (`s07-02`) |
| $2D+b_r(2p-1)$; $2D+\lceil b_r/b_b\rceil(2p-1)$ | thay $b_r$ bằng số lô (so `s07-02` với `s07-03`) | $2D$: mỗi đoạn đọc, ghi liền một mạch; mỗi khối, hay mỗi lô, một lần định vị ở mỗi lượt (`s07-02`, `s07-03`) |
| truyền·$t_T$ + định vị·$t_S$ | kể được nhờ bảng cột và hình thanh | — |
| $\ell=\lceil800/(M-2)\rceil$; $1\,500\ell_1+800$; $2\ell_1$ (`s07-07`) | $\ell$ là số nhóm (nhờ hình) | $\ell$ cũng là số lần quét quan hệ kia; 800 là một lần đọc $r_1$; $2\ell$ là nạp nhóm và quét (`s07-07`) |
| bảng năm hàng, $p_1$, $p_2$ (`s07-08`) | thứ tự các bước; tổng tại $M=30$ | hàng "sắp" là công thức 13.7; vì sao "ghi" và "trộn" tốn một lần định vị mỗi khối (`s07-08`) |
| $\lceil800/M\rceil+1\le M$ (`s07-09`) | kể được nhờ hình ô | — |
| $6\,900+4\lceil800/M\rceil$; $4\,600+4\lceil800/M\rceil$ (`s07-09`) | — | đọc, ghi, đọc lại; khối chưa đầy; "$\le$" (`s07-09`) |
| $4\,600q+2\,300$, $q=\lceil\log_{M-1}(800/M)\rceil$ (`s07-09`) | $q$ là số lượt phân hoạch | mỗi lượt đọc và ghi cả hai quan hệ; giả thiết bỏ qua khối chưa đầy (`s07-09`) |
| $158\ell_1+80$ (`s07-12`) | kể được nhờ dòng thay số | — |
| "băm ≥ 4 600 lần định vị, 19 090 ms" (`s07-12`) | cận dưới của băm | 4 600 = 2 · 2 300 của bước *phân hoạch* (`s07-12`) |

**Tổng kết phần kể lại.** Ba hình mới (`s07-07`, `s07-09`, `s07-11`) cho sinh viên kể thêm được ba điều: nhóm thiếu, lý do "+1", và ba miền của $M$.

Hai lỗ hổng lớn vẫn còn:
- Sinh viên chưa kể được *vì sao* ba bài đứng chung một mạch (`s07-00`, `s07-13`).
- Sinh viên chưa kể được *thuật toán làm gì ở mỗi bước* để sinh ra từng số hạng chi phí. Chỗ này rõ nhất ở `s07-02`, `s07-03`, `s07-07`, `s07-09`.

Hình mới vẽ *dữ kiện* (nhóm, ô nhớ, miền). Chưa hình nào vẽ *hoạt động* (quét, lượt, đọc–ghi–đọc lại).

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| **Ư1** Câu hỏi chung ở `s07-00`, kết luận chung ở `s07-13` | `s07-00` **chưa làm**; `s07-13` **làm một phần** | `strand-lead` và `strand-keys` giữ nguyên. "Kết luận" ở `s07-13` đã chuyển từ chuyện riêng $M=30$ sang kết luận của cả 13.9. Đây là tiến bộ, nhưng dòng này chỉ lặp lại `s07-11` và `s07-12`, không nối 13.7 và 13.8 với 13.9. Mục "Mục đích" và "Mạch / bước" của `s07-13` vẫn hứa nội dung "$b_b>1$" mà mặt trang không có |
| **Ư2** Hình sơ đồ lượt cho 13.7; "Nhắc lại" có $p=\lceil\log_K D\rceil$; chú giải định vị theo tên bước | **Chưa làm** | `s07-02` không đổi; `sap-40gb-slide.svg` vẫn là hai thanh |
| **Ư3** Tỉ số $t_S/t_T$ cạnh nhau; biểu đồ thác cho flash | **Làm một phần** | Hình có thêm nhãn "+200 s" và "−194 s". Đặc tả chưa nói phần "+200 s" vẽ thế nào trên một thanh chồng (xem Ư5 dưới). Chưa có "50 so với 2" |
| **Ư4(a)** Hình "nhóm thiếu" ở `s07-07` | **Làm phần hình**, chưa làm phần chữ | Hình đúng ý và đúng số. Chưa có nhãn "quét $r_2$: 134 lần", chưa có dòng nói vì sao nhóm thiếu làm đảo quy tắc HQ 13.23. Dải 800 khối chia 134 nhóm sẽ có nhóm cuối rộng khoảng 1–2 px, nên cần khung phóng to |
| **Ư4(b)** Hình ô bộ nhớ ở `s07-09`, chú giải $3(b_1+b_2)$, $4n_h$, dòng "Giả thiết:" | **Làm phần hình** | Hình giải thích tốt lý do "+1". Chú giải 6 900, $4n_h$, "$\le$" và giả thiết của hàng đệ quy vẫn chưa có |
| **Ư4(c)** Hình cho câu (d) | **Làm một phần** | `mien-m-slide.svg` là trục một chiều ba đoạn. Hình đúng nhưng chỉ ghi kết luận, không cho thấy *vì sao* đổi chỗ ở 202. `s07-12` không có hình, nên chỗ "đảo chiều" là điểm nhấn của bài mà không được vẽ |
| **Ư5** Tách thành phần ở (b), thêm dòng $M=30$ | **Đã làm** | Có dòng $M=30$ với 14 500 và 10 054. Dòng này đặt trước bảng, nên nên chuyển xuống thành hàng tổng |
| **Ư6** Một giá trị $M$ chạy suốt 13.9 | **Làm một phần** | Chỉ `s07-08` dùng $M=30$; `s07-07` vẫn dùng $M=8$ |
| **Ư6** Tách đề câu (d) | Đã làm ở vòng trước | Mục "Mạch / bước" của `s07-11` đã sửa ("đề ở `s07-10`") |
| **Ư7** Ứng dụng thực tế (PostgreSQL, MySQL 8.0.20) | **Chưa làm** | Ghi chú có sẵn ở §1.3 (dòng 207) và §3.2 (dòng 765) |
| **Ư7** Phân bổ phút | **Đã làm** | Đầu mạch và bảng mạch cùng ghi 20, 10, 28, 2 |
| **Ư7** "Việc của sinh viên" lộ đáp án | **Đã làm, theo hướng ngoại lệ có chủ ý** | `s07-07` và `s07-12` ghi "lời giải trên mặt trang là thiết kế của recitation, mục 12". Riêng `s07-12` vẫn ghi "tự tính hàng $M=4$" trong khi hàng đó hiện sẵn, nên nên đổi thành "che hàng $M=4$ khi giảng" hay "kiểm hàng $M=4$" |
| **Ư7** Màu NT32 | **Đã làm phần lớn** | `s07-02` đã bỏ màu; `\tD` ở `s07-07` hợp lệ nhờ hình mới. Còn sót `\tC p` ở `s07-03`: hình hai thanh không biểu diễn $p$ |
| Ư8 ($b_b=250$) | Không làm | Có thể bỏ qua |

**Nhận định chung.** Vòng này làm đúng hướng ở nhóm *hình cho 13.9* (thêm ba hình) và dọn gần hết các chỗ không nhất quán. Hai đề xuất có trọng số lớn nhất vẫn chưa được làm: *câu hỏi chung của mạch* (Ư1) và *hình hoặc chú giải gắn số hạng chi phí với bước thuật toán* (Ư2, phần chữ của Ư4).

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 7 là bước 10 (bài tập cuối) của cả bài, nên không phải đi lại mười bước. Mỗi bài tập vẫn nên đi một vòng thu gọn: bài toán và lý do → nhắc ý tưởng, tên bước → tính → giả thiết, đánh giá → kết luận.

| # | Bước | Chỗ lệch còn lại | Trang | So với vòng trước |
|---|---|---|---|---|
| L1 | Bài toán, vì sao cần | Không có câu hỏi chung, không nối với câu hỏi trung tâm "đọc ghi đĩa bao nhiêu lần, và tốn bao lâu" | `s07-00` | giữ nguyên |
| L2 | Ứng dụng thực tế | Không dòng nào nối với hệ thật: PostgreSQL đọc trước theo lô (vai của $b_b$); MySQL 8.0.20 thay kết nối theo khối bằng băm, trái với kết luận câu (d) ở $b_b=1$ | `s07-03`, `s07-13` | giữ nguyên |
| L3 | Nhắc ý tưởng | Chỉ `s07-02` có "Nhắc lại". `s07-07`, `s07-08`, `s07-09` không có câu nào nói thuật toán làm gì | `s07-07` … `s07-09` | giữ nguyên |
| L4 | Tên bước của listing (gọi lại) | Không số hạng chi phí nào mang tên bước: *tạo đoạn*, *lượt trộn j*, *lượt cuối*, *nạp nhóm j*, *quét s*, *phân hoạch*, *dựng*, *dò*. Hình mới cũng không dùng các tên này | `s07-02`, `s07-03`, `s07-07`, `s07-09`, `s07-12` | giữ nguyên |
| L5 | Hiện dần | Đã ghi nhận lời giải hiện sẵn là thiết kế của recitation. Còn chữ "tự tính hàng $M=4$" ở `s07-12` | `s07-12` | gần xong |
| L6 | Ví dụ cụ thể xuyên suốt | (a) dùng $M=8$; (b) dùng $M=30$; (c) dùng $M=28$, 29; $M=30$ không có trên hình trục $M$ | `s07-07`, `s07-09`, `s07-11` | tốt hơn một chút |
| L7 | Giả thiết, đánh giá | Có ba chỗ thiếu: "$\le$" và $4n_h$ chưa giải thích; hàng đệ quy không ghi "Giả thiết:"; chưa kiểm giả thiết chia hết của MĐ 13.13 cho 13.7 (thỏa: $10^4/100$ và $99\cdot10^4/100$ đều nguyên) | `s07-03`, `s07-09` | giữ nguyên |
| L8 | Cải tiến | "Mục đích" và "Mạch / bước" của `s07-13` hứa phần "$b_b>1$" nhưng mặt trang không có | `s07-13` | giữ nguyên |
| L9 | Kết thúc mạch | Kết luận đã đóng được 13.9 nhưng chưa đóng cả mạch | `s07-13` | tốt hơn |
| L10 | Quy tắc riêng của mạch | **Mới phát hiện:** đầu mạch ghi "mỗi bài mở bằng trang đề có … một dòng 'Nguồn:' (NT-DSFA-8)", nhưng `s07-06` đã chuyển dòng nguồn xuống ghi chú diễn giả | `s07-06` | mới |
| L11 | Trần số đếm | **Mới phát hiện:** `s07-13` ghi "trần 60". Theo mục 2 của phần chung, trang có "Lời giải:" và tiêu đề ngoài `cap60` giữ trần 40. Hiện khoảng 28 nên chưa vượt, nhưng mọi dòng thêm phải tính theo trần 40 | `s07-13` | mới |

---

## 4. Vấn đề và đề xuất theo thứ tự ưu tiên

Mọi đề xuất giữ 14 trang. Số âm tiết ghi kèm là ước lượng.

### Ư1. Câu hỏi chung ở đầu mạch, câu trả lời ở cuối mạch (L1, L9; kể lại 1.1)

Đây là chỗ duy nhất quyết định sinh viên có kể được ý đồ của mạch hay không, và đã hai vòng chưa sửa.

- **`s07-00`:**
  - `p.strand-lead`: "Đếm lần truyền có đủ để chọn cỡ lô và cách kết nối không?" (khoảng 15 âm tiết).
  - `p.strand-keys`: "đĩa từ: định vị đắt · flash: định vị rẻ · lần truyền hay thời gian".
- **`s07-13`:** thay dòng "Kết luận" hiện tại bằng:
  - "**Kết luận:** đĩa từ, định vị đắt gấp 40–50 lần truyền: đếm lần truyền chọn sai (13.7, 13.9). Flash, gấp 2 lần: chọn gần đúng (13.8)."
  - Khoảng 30 âm tiết, thay cho khoảng 15, nên tổng lên khoảng 43. Phải rút ở chỗ khác cho dưới trần 40, ví dụ rút nhãn hàng "(a) $r_1$, $\ell_1=29$" thành "(a) $r_1$ ngoài", vì $\ell$ đã có ở `s07-07`.
- **Sửa mục "Mục đích" và "Mạch / bước" của `s07-13`:** bỏ vế "$b_b>1$". Nếu muốn giữ nội dung này, đặt dòng $b_b=11$ cùng lý do "$(n_h+1)b_b=9\cdot11=99\le100$" vào ghi chú diễn giả và ghi rõ ở "Quyết định". Đồng thời sửa "trần 60" thành "trần 40".

### Ư2. Gắn số hạng chi phí của 13.7 với bước thuật toán (L3, L4; kể lại 1.2(1)(2), 1.3)

**Đổi `sap-40gb-slide.svg` ở `s07-03` thành hình hai tầng.**

- **Tầng trên, "các lượt":** hai làn cùng trục ngang.
  - Làn "$b_b=1$": hộp "10⁷ khối" → mũi tên *tạo đoạn* (nhãn "đọc, ghi") → hộp "1 000 đoạn" → mũi tên *lượt cuối* (nhãn "trộn 1 000", "chỉ đọc") → "kết quả".
  - Làn "$b_b=100$": "1 000 đoạn" → mũi tên *lượt trộn 1* viền đậm (nhãn "trộn 99", "thêm 1 lượt") → hộp "11 đoạn" → *lượt cuối* → "kết quả".
  - Cạnh mỗi làn một dải bộ nhớ $10^4$ ô.
    - Làn trên: 9 999 ô "vào" và 1 ô "ra".
    - Làn dưới: 100 lô 100 ô, gồm 99 lô "vào" và 1 lô "ra", nhãn "K = 99".
    - Hai dải này trả lời câu "vì sao trừ 1".
- **Tầng dưới:** giữ hai thanh chồng, cùng tỉ lệ:
  - định vị (`term-b`): 50 010 s và 1 510 s;
  - truyền (`term-a`): 3 000 s và 5 000 s;
  - nhãn "×8,1" giữa hai thanh.
- **Bù số đếm:** câu (b) đã hiện trên hình ("1 lượt", "2 lượt"), nên rút dòng lời giải `s07-03` còn "(a) 6 510 s, nhanh hơn 8,1 lần." Phần âm tiết bớt được dùng cho Ư6. `\tC p` khi đó hợp lệ vì hình có số lượt.

**`s07-02`** (trang chữ, trần 40, hiện khoảng 37):
- Đổi dòng "Nhắc lại" thành: "**Nhắc lại:** đoạn dài $M$ khối; trộn $K=\lfloor M/b_b\rfloor-1$ đoạn một lúc; mỗi lượt chia số đoạn cho $K$."
- Thêm nhãn dưới dòng hai và dòng ba của khối `aligned`, dùng `\underbrace` trong công thức hiển thị (không tính vào số đếm):
  - truyền: $\underbrace{2b_r}_{\text{tạo đoạn}}+\underbrace{b_r}_{\text{lượt cuối}}$;
  - định vị: $\underbrace{2D}_{\text{tạo đoạn}}+\underbrace{b_r}_{\text{lượt cuối}}$.
- Để bù chữ, rút dòng lời giải còn "**Lời giải (a):** 53 010 s; định vị 94%."

**`s07-03`:** thêm vào ghi chú diễn giả, hay một dòng trên trang nếu còn chỗ: "MĐ 13.13 cần lô chia hết đoạn: $10^4/100$ nguyên" (L7).

### Ư3. Hoàn thiện chữ cho hai hình mới của 13.9 (L3, L4, L7; kể lại 1.2(4)(6))

**(a) `s07-07`.** Hình hiện tại cho thấy nhóm, nhưng không cho thấy hoạt động "quét".

- **Hình:**
  - Thêm nhãn "6 = M − 2" trên một nhóm.
  - Thêm mũi tên cong từ dải $r_1$ sang một bản thu nhỏ của dải $r_2$, nhãn "quét r₂: 134 lần". Đối xứng ở dải dưới: "quét r₁: 250 lần".
  - Đuôi dải $r_1$ cần một **khung phóng to**: ba nhóm cuối, gồm hai nhóm 6 khối và một nhóm 2 khối viền đậm, nhãn "nhóm thiếu". Lý do: ở cùng tỉ lệ, nhóm 2 khối trong dải 800 khối chỉ rộng khoảng 1–2 px.
- **Chữ:** thay dòng "Cả hai gần 1 200 000/(M − 2) lần truyền" bằng:
  - "$r_1$ ít khối hơn vẫn thua: nhóm 2 khối vẫn quét trọn $r_2$. HQ 13.23 cần $M-2$ chia hết $b_1$; $800/6$ không nguyên."
  - Nếu cần một con số làm bằng chứng, đặt ở ghi chú diễn giả: nếu bỏ phần làm tròn, $r_1$ ngoài tốn $1\,500\cdot800/6+800=200\,800<201\,500$.

**(b) `s07-09`** (hiện khoảng 27/30, trang có hình).
- Thêm một công thức hiển thị (không tính vào số đếm) ngay dưới bảng: $6\,900=\underbrace{2\,300}_{(1)}+\underbrace{2\,300}_{(2)}+\underbrace{2\,300}_{(3)}$, chú giải ngắn "(1) *phân hoạch* đọc · (2) ghi · (3) *dựng*, *dò* đọc lại".
- Hàng đệ quy: thêm chữ "Giả thiết:" vào dòng $q$: "**Giả thiết:** khối đầy. $q$: số lượt phân hoạch."
- Để vừa trần 30, bỏ vế "$r_1$ dựng: $n_h=\lceil800/M\rceil$;" ở dòng đầu (đề đã nói $r_1$ dựng, hình đã cho $n_h$). Có thể thêm "khối chưa đầy" làm nhãn ≤ 5 âm tiết cho số hạng $4n_h$ trong bảng.

### Ư4. Vẽ điểm nhấn "đảo chiều" của câu (d) (kể lại 1.2(7))

Kết luận mạnh nhất của 13.9 là: *theo lần truyền thì đổi chỗ ở 202, theo thời gian thì không đổi chỗ*. Kết luận này đáng có hình.

- **Đổi `mien-m-slide.svg` thành hai biến thể cùng trục $M$ (thang log, 3 tới 799):**
  - `mien-m-slide.svg` (ở `s07-11`), một hàng "lần truyền": ba đoạn như hiện tại.
    - Thêm chấm "M = 30" để nối với `s07-13` (L6).
    - Trên đoạn cuối thêm nhãn "quét ≤ 4 lần"; trên hai đoạn đầu thêm nhãn "băm: đọc 3 lần".
    - Hai nhãn này mang trực giác "băm thắng khi $\ell>3$" mà sinh viên chưa kể được.
  - `mien-m-thoi-gian-slide.svg` (ở `s07-12`), hai hàng:
    - hàng trên lặp lại hàng "lần truyền";
    - hàng dưới "thời gian" là một dải liền "theo khối nhanh hơn", nhãn "không đổi chỗ".
- **`s07-12` thành trang có hình (trần 30).** Thay dòng "Băm: ít nhất 4 600 lần định vị, 19 090 ms" bằng một công thức hiển thị:

  $$\text{băm}\ \ge\ 4\cdot(\underbrace{2\,300}_{\text{đọc}}+\underbrace{2\,300}_{\text{ghi}})+0{,}1\cdot6\,900=19\,090\ \text{ms}$$

  Công thức này cho nguồn gốc của 4 600 mà không tốn âm tiết. Đổi "Việc của sinh viên" thành "kiểm hàng $M=4$".

### Ư5. Đặc tả lại hình flash ở `s07-05` (kể lại 1.2(3))

Hai nhãn "+200 s" và "−194 s" chỉ đọc được khi đặc tả nói rõ chỗ vẽ:
- Thanh $b_b=100$: phần truyền chia hai đoạn, gồm 300 s (thẳng hàng với phần truyền của thanh $b_b=1$) và 200 s gạch chéo, nhãn "+200 s, thêm lượt".
- Thanh $b_b=100$: phần định vị vẽ 6,04 s đặc, theo sau là một khung đứt nét dài 194 s (bóng của phần định vị bên $b_b=1$), nhãn "−194 s".

Đổi dòng lời giải thành: "**Lời giải:** $b_b=1$ nhanh hơn 1,2%: $t_S/t_T$ bằng 2, so với 50 ở đĩa từ." Câu này đặt hai tỉ số cạnh nhau (khoảng 25 âm tiết, vừa trần 30).

### Ư6. Ứng dụng thực tế (L2)

- **`s07-03`:** dùng phần âm tiết bớt được ở Ư2, thêm "PostgreSQL đọc trước mỗi đoạn một lô: vai của $b_b$." (khoảng 12 âm tiết; nguồn: ghi chú §3.2, dòng 765).
- **`s07-13`, ghi chú diễn giả:** câu hỏi thảo luận "MySQL 8.0.20 thay kết nối theo khối bằng băm (ghi chú §1.3). Có trái với câu (d) không?"
  - Gợi ý trả lời: hệ thật dùng $b_b$ lớn và $M$ lớn, nên định vị của băm co lại như ở 13.7. Băm đọc mỗi khối khoảng 3 lần; theo khối quét $\ell$ lần; băm thắng khi $\ell\gg3$ (VD 13.16).
  - Câu này nối lại đúng kết luận chung ở Ư1.

### Ư7. Sửa nhỏ còn lại

- **`s07-06`:** trả dòng "Nguồn: Silberschatz, bài tập 15.3(b)–(d), tr. 736–737." lên mặt trang, đúng quy tắc của chính mạch (L10). Để vừa trần 60, rút câu (c) còn "(c) băm, $r_1$ dựng: ngưỡng $M$ một lượt" và rút cụm "số lần truyền, lần định vị của" thành "chi phí của".
- **`s07-08`:** chuyển dòng "$M=30$: …" xuống dưới bảng, thành hàng "tổng, $M=30$ | 14 500 | 10 054". Thêm chú thích bên hàng "sắp $r_1$": "công thức 13.7, $b_r=800$". Chú thích này là cầu nối 13.7 → 13.9.
- **`s07-03`:** nếu không làm Ư2, bỏ `\tC` (NT32).
- **`s07-07`:** nếu đủ chỗ, thêm dòng "$M=30$: $\ell_1=29$, 44 300 lần truyền" để $M=30$ chạy suốt (a), (b), (c), (d) (L6). Nếu không đủ chỗ, chấm "M = 30" trên hình trục $M$ (Ư4) đã nối được phần nào.

---

## 5. Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** vẫn dưới 9. Phần kể lại còn nhiều chỗ "không rút ra được từ trang chiếu": lý do của mạch (`s07-00`, `s07-13`), các bước sắp xếp–trộn (`s07-02`, `s07-03`), hoạt động "quét" của kết nối theo khối (`s07-07`), và các bước đọc–ghi–đọc lại của băm (`s07-09`, `s07-12`). Ba hình mới nâng phần hiểu trực quan một chút.
- **Liên kết ví dụ–toán** dưới 9 vì ý 3 chưa làm được đầy đủ. Bản này tăng nhờ hình ô nhớ (lý do "+1"), dòng $M=30$ ở (b) và nhãn flash.
- **Trực quan hóa** tăng rõ, từ hai lên năm hình. Hình vẫn vẽ dữ kiện hơn là vẽ bước, và điểm nhấn "đảo chiều" chưa có hình.
- **Mạch dẫn dắt** tăng nhẹ nhờ kết luận của 13.9, nhưng vẫn thiếu câu hỏi chung.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 6,5 |
