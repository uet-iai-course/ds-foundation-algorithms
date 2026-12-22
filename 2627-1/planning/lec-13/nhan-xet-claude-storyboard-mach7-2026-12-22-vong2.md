# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Bài tập trên lớp", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-13/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 6,0; Mạch dẫn dắt 7,5; Trực quan hóa 5,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 6,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
Đã đọc xong storyboard và tính lại toàn bộ số liệu. Dưới đây là báo cáo.

# Rà soát lần 2: storyboard mạch 7 "Bài tập trên lớp" (Bài 13)

**Đầu vào:** `storyboard-mach.md` (bản đã sửa), `nhan-xet-truoc.md`, `storyboard-chung.md`, và các mục của `ghi-chu.md` mà mạch dùng: ĐL 13.10, MĐ 13.13, MĐ 13.22, HQ 13.23, MĐ 13.28, MĐ 13.32, NX 13.33, §1.3, §3.2.

**Số liệu:** tôi tính lại mọi số trên mặt trang và tất cả đều khớp:
- 53 010 s, 6 510 s, tỉ số 8,1;
- 500,04 s, 506,04 s, chênh 1,2%;
- 201 800 và 201 500 lần truyền;
- bảng năm hàng ở `s07-08`, thay $M=30$ cho 14 500 lần truyền và 10 054 lần định vị;
- các ngưỡng 29, 202, 19 090 ms, 18 250 ms;
- bảng sáu hàng ở `s07-12` và bảng $M=30$ ở `s07-13`.

Vì vậy báo cáo chỉ góp ý về cách trình bày.

**Đánh số trang:** bản sửa gộp trang đổi dữ kiện với trang $b_b=1$ và thêm trang đề câu (d). Do đó mã trang lệch so với nhận xét trước:

| Mã cũ | Mã mới |
|---|---|
| `s07-02` + `s07-03` | `s07-02` |
| `s07-04` … `s07-10` | `s07-03` … `s07-09` |
| (không có) | `s07-10` (đề câu (d)) |
| `s07-11` … `s07-13` | `s07-11` … `s07-13` |

Báo cáo này dùng mã mới, viết tắt `s07-xx` cho `lec13-s07-xx`.

---

## 1. Kể lại như sinh viên

*Tôi đóng vai sinh viên học lần đầu và chỉ đọc mục "Mặt trang" cùng hình dự kiến.*

### 1.1. Ý đồ của phần này

"Phần này cho em ba bài tính. Bài thứ nhất tính thời gian sắp một quan hệ 40 GB trên đĩa từ, với lô 1 khối và lô 100 khối. Bài thứ hai tính lại phép sắp đó trên flash. Bài thứ ba so ba cách kết nối hai quan hệ khi bộ nhớ $M$ thay đổi, trước hết theo số lần truyền, sau đó theo thời gian."

- **Vì sao cần giải quyết:** không rút ra được từ trang chiếu (`s07-00`). Trang tiêu đề vẫn chỉ nêu việc phải làm ("Tính chi phí… và so…"), và từ khóa vẫn là thao tác ("đổi dữ kiện · số lượt trộn…").
- **Sợi chỉ chung:** bản này cho em nhiều manh mối hơn bản trước:
  - "định vị chiếm khoảng 94%" (`s07-02`);
  - "nhanh hơn khoảng 8,1 lần" (`s07-03`);
  - "định vị chỉ bằng hai lần truyền" (`s07-05`);
  - "theo khối nhanh hơn ở mọi $M$" (`s07-12`), sau khi `s07-11` vừa nói băm ít lần truyền hơn.

  Em ghép lại thành ý: *số lần truyền chưa đủ để chọn; tỉ lệ giữa giá một lần định vị và giá một lần truyền mới quyết định*. Tuy vậy không trang nào phát biểu ý này, kể cả trang cuối. "Kết luận" ở `s07-13` chỉ nói về $M=30$. Ý chung của mạch: không rút ra được từ trang chiếu (`s07-00`, `s07-13`).

### 1.2. Từng phương pháp

**(1) Sắp xếp–trộn ngoài bộ nhớ, $b_b=1$ (`s07-02`)**
- **Ý tưởng:** "Cắt quan hệ thành $D=1\,000$ đoạn rồi trộn các đoạn lại."
- **Em kể được:** công thức $D=\lceil b_r/M\rceil$ cho em đoán mỗi đoạn dài $M$ khối. Dòng "Nhắc lại" mới định nghĩa $K=M-1$ khi $b_b=1$. Từ "$K=9\,999\ge D=1\,000$" em đoán được: trộn được $K$ đoạn một lúc, nên một lượt là đủ.
- **Không rút ra được từ trang chiếu (`s07-02`):**
  - Trang không nói $K$ là "số đoạn trộn cùng lúc". Em phải tự suy từ bất đẳng thức.
  - Trang không gọi tên các bước *tạo đoạn* (sắp từng đoạn trong bộ nhớ rồi ghi ra) và *lượt cuối* (trộn rồi xuất thẳng, không ghi).
  - Trang không giải thích vì sao số lần định vị là $2D$ cộng $b_r$.
- **Vì sao giải được vấn đề:** em tự suy được rằng bộ nhớ chỉ chứa $10^4$ trong $10^7$ khối, nên phải sắp từng phần rồi trộn. Trang không nói câu này.

**(2) Trộn theo lô $b_b=100$ (`s07-03`)**
- **Ý tưởng:** "Mỗi lần đọc 100 khối liền nhau nên ít định vị hơn, nhưng trộn được ít đường hơn."
  - Em kể được nhờ hai thứ: công thức $K=\lfloor M/b_b\rfloor-1$ ở `s07-02`, và hình hai thanh có phần định vị co lại.
- **Từng bước:**
  - Lượt 1 trộn 99 đoạn một lúc, biến 1 000 đoạn thành 11 đoạn. Lượt 2 trộn 11 đoạn đó thành kết quả. Không rút ra được từ trang chiếu (`s07-03`): trang chỉ có bất đẳng thức "$99<1\,000\le9\,801$".
  - Vì sao trừ 1 (một lô dành cho khối ra): không rút ra được (`s07-02`).
  - Vì sao mỗi lượt tốn $\lceil b_r/b_b\rceil$ lần định vị (mỗi lô một lần): không rút ra được (`s07-03`).
- **Khác cách (1):** bớt khoảng 48 500 s định vị, thêm 2 000 s truyền. Em kể được nhờ hình hai thanh.

**(3) Cùng phép sắp trên flash (`s07-05`)**
- **Kể được đầy đủ.** Thuật toán không đổi, chỉ $t_T$ và $t_S$ đổi. Bảng tách sẵn cột truyền và cột định vị: lượt thêm tốn thêm 200 s truyền, chỉ bớt được 194 s định vị. Dòng lời giải nói thẳng cơ chế này.
  - Đây là chỗ tiến bộ rõ nhất so với bản trước.
- **Còn thiếu:** trang không đặt hai tỉ số cạnh nhau: đĩa từ $t_S/t_T=50$, flash bằng 2. Em phải lật về `s07-02` để so.

**(4) Kết nối vòng lặp lồng theo khối (`s07-07`)**
- **Không rút ra được từ trang chiếu (`s07-07`):**
  - ý tưởng (nạp một nhóm $M-2$ khối của quan hệ ngoài, quét trọn quan hệ trong một lần cho mỗi nhóm);
  - $\ell$ là gì;
  - vì sao chia cho $M-2$;
  - vì sao có $2\ell$ lần định vị.
- **Em kể được:** dòng "Cả hai gần $1\,200\,000/(M-2)$" cho em thấy hai cách đặt quan hệ ngoài gần như ngang nhau.
- **Vì sao kết quả "$M=8$: $r_2$ ngoài ít hơn" đáng chú ý:** không rút ra được (`s07-07`). Mục đích của trang là cho thấy HQ 13.23 cần giả thiết chia hết, nhưng mặt trang không nhắc quy tắc "quan hệ ít khối hơn làm ngoài", cũng không nhắc chuyện $800/6$ không chia hết.

**(5) Kết nối trộn khi chưa sắp (`s07-08`)**
- **Kể được:** "Sắp $r_1$, ghi bản đã sắp; sắp $r_2$, ghi bản đã sắp; rồi trộn hai bản." Bảng năm hàng làm rõ các bước. Đây là đề xuất của lần trước, đã được làm.
- **Không rút ra được (`s07-08`):**
  - Vì sao phải có hàng "ghi bản đã sắp" riêng: lượt cuối của phép sắp không ghi ra đĩa, như đề 13.7 có nói "bỏ lần ghi kết quả cuối".
  - Vì sao bước trộn tốn một lần định vị cho mỗi khối.
- **Thiếu tổng:** trang không có dòng tổng, không có dòng thay số. "Việc của sinh viên" (thay $M=30$) không có đáp án trên trang. Đáp án chỉ xuất hiện ở `s07-13`.

**(6) Kết nối băm (`s07-09`)**
- **Ý tưởng:** "Băm $r_1$ thành $n_h$ phần để mỗi phần vừa bộ nhớ." Em kể được một phần, nhờ $n_h=\lceil800/M\rceil$.
- **Kể được:** $q$ giờ đã có định nghĩa trên mặt trang ("số lượt phân hoạch").
- **Không rút ra được (`s07-09`):**
  - vì sao cộng 1 trong $\lceil800/M\rceil+1\le M$ (một khối vào, $n_h$ khối ra);
  - phân hoạch đệ quy chạy thế nào, và vì sao cơ số là $M-1$;
  - vì sao $6\,900=3\cdot2\,300$ (*phân hoạch* đọc rồi ghi, *dựng* và *dò* đọc lại);
  - vì sao có số hạng $4\lceil800/M\rceil$ và dấu "$\le$";
  - vì sao hàng đệ quy không còn số hạng $4n_h$.
- **Khác kết nối theo khối:** không quét lại quan hệ trong nhiều lần, nhưng mỗi khối bị đọc, ghi rồi đọc lại. Không có trên trang.

**(7) So sánh ở câu (d) (`s07-10` … `s07-12`)**
- **Kể được:**
  - Trang đề riêng `s07-10` cho em thời gian dự đoán trước khi xem lời giải.
  - Theo số lần truyền, băm ít hơn khi $M\le201$ và theo khối ít hơn khi $M\ge202$.
  - Theo thời gian, băm luôn tốn ít nhất 19 090 ms, còn theo khối chỉ tốn tối đa 18 250 ms từ $M=9$. Bảng sáu hàng phủ $M\le8$. Lập luận kẹp này giờ đã có trên trang, dù tách làm hai dòng.
- **Không rút ra được (`s07-12`):**
  - Số 4 600 lấy từ đâu: bước *phân hoạch* đọc rồi ghi mỗi khối, mỗi lần một lần định vị, nên $2\cdot2\,300$.
  - Vì sao hai đường cắt nhau ở $M=202$: chỉ đọc được bằng cách so từng ô trong bảng ba miền (`s07-11`), không có hình.

### 1.3. Từng công thức chính

| Công thức (trang) | Em kể được | Phần không rút ra được từ trang chiếu |
|---|---|---|
| $K=\lfloor M/b_b\rfloor-1$ (`s07-02`) | "$b_b=1$ cho $K=M-1$"; $K$ giảm khi lô lớn | $K$ là số đường trộn; phần "$-1$" là lô ra (`s07-02`) |
| $p$ qua so $K$ với $D$ (`s07-02`, `s07-03`) | "$K\ge D$ thì một lượt; $K<D\le K^2$ thì hai lượt" | Câu "mỗi lượt chia số đoạn cho $K$" và công thức $p=\lceil\log_K D\rceil$ không có ở mạch này (`s07-02`) |
| $b_r(2p+1)$ lần truyền (`s07-02`) | "khoảng 3 lần số khối" | Tách thành *tạo đoạn* $2b_r$, *lượt trộn* $2b_r(p-1)$, *lượt cuối* $b_r$ (`s07-02`) |
| $2D+b_r(2p-1)$ lần định vị (`s07-02`) | — | $2D$: đọc rồi ghi mỗi đoạn liền một mạch; $b_r(2p-1)$: mỗi khối một lần định vị ở mỗi lượt trộn (`s07-02`) |
| $2D+\lceil b_r/b_b\rceil(2p-1)$ (`s07-03`) | "thay $b_r$ bằng số lô" (suy được khi đặt cạnh `s07-02`) | Mỗi lô một lần định vị (`s07-03`) |
| truyền·$t_T$ + định vị·$t_S$ (`s07-02`, `s07-03`, `s07-05`) | kể được nhờ màu, dòng thay số và bảng cột | — |
| $\ell=\lceil800/(M-2)\rceil$; $1\,500\ell_1+800$; $2\ell_1$ (`s07-07`) | "hai cách gần bằng nhau" | $\ell$ là số nhóm, cũng là số lần quét; $800$ là đọc $r_1$ một lần; $2\ell$ là nạp nhóm và quét (`s07-07`) |
| bảng năm hàng của (b), $p_1$, $p_2$ (`s07-08`) | thứ tự các bước | Vì sao "ghi bản đã sắp" và "trộn" đều tốn mỗi khối một lần định vị (`s07-08`) |
| $\lceil800/M\rceil+1\le M$ (`s07-09`) | "ngưỡng 29" | Vì sao cộng 1 (`s07-09`) |
| $6\,900+4\lceil800/M\rceil$; $4\,600+4\lceil800/M\rceil$ (`s07-09`) | — | Đọc, ghi, đọc lại; khối chưa đầy; dấu "$\le$" (`s07-09`) |
| $4\,600q+2\,300$; $q=\lceil\log_{M-1}(800/M)\rceil$ (`s07-09`) | "$q$ là số lượt phân hoạch" | Mỗi lượt đọc và ghi cả hai quan hệ; cơ số $M-1$; giả thiết bỏ qua khối chưa đầy (`s07-09`) |
| $158\ell_1+80$ (`s07-12`) | kể được, vì có dòng thay số | — |
| "băm: ≥ 4 600 lần định vị, 19 090 ms" (`s07-12`) | "cận dưới của băm" | 4 600 đến từ bước *phân hoạch* (`s07-12`) |

**Tổng kết phần kể lại:** so với bản trước, sinh viên kể được thêm bốn điều:
- cơ chế đảo chiều của flash;
- các bước của kết nối trộn;
- nghĩa của $q$;
- lập luận kẹp ở câu (d).

Tuy vậy sinh viên vẫn chưa kể được *vì sao* ba bài đứng cạnh nhau. Phần lớn số hạng chi phí của sắp xếp, kết nối theo khối và kết nối băm vẫn chưa gắn với bước của thuật toán. Mạch vẫn chưa có hình nào cho các bước.

---

## 2. Đối chiếu với nhận xét trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| **Ư1** Câu hỏi chung ở `s07-00` và kết luận chung ở trang cuối | **Chưa làm** ở `s07-00`. **Làm một phần** ở `s07-13` | `strand-lead` và `strand-keys` giữ nguyên. Dòng "Kết luận" ở `s07-13` chỉ nói về $M=30$ ("theo khối, $r_1$ ngoài, nhanh nhất"), không nói ý chung của ba bài. Dòng $b_b=11$ đã bỏ khỏi mặt trang nhưng mục "Mục đích" của `s07-13` vẫn ghi "nêu điều đổi khi … $b_b>1$", nên hai mục không khớp nhau |
| **Ư2** Hình "sơ đồ lượt" và dòng "Nhắc lại" đầy đủ cho 13.7 | **Làm một phần** | Dòng "Nhắc lại" ở `s07-02` đã có $K=\lfloor M/b_b\rfloor-1$, $K=M-1$ và tên MĐ 13.13. Tốt, vì nó lấp chỗ trống "$K=9\,999$ chưa định nghĩa". Chưa có: hình sơ đồ lượt, công thức $p=\lceil\log_K D\rceil$, chú giải thành phần định vị theo tên bước. `s07-02` vẫn ghi "Hình: không" |
| **Ư3** Biểu đồ thác "được, mất" cho flash | **Làm một phần, khá tốt về chữ** | Bảng ở `s07-05` đã tách cột truyền và cột định vị, nên sinh viên tự trừ được +200 và −194. Dòng lời giải nêu đúng cơ chế. Hình vẫn là hai thanh như cũ (mục 5) và chưa đặt tỉ số 50 cạnh tỉ số 2 |
| **Ư4(a)** Hình hai bảng con cho câu (d) | **Chưa làm** | `s07-11` và `s07-12` vẫn chỉ có bảng |
| **Ư4(b)** Hình "nhóm thiếu" cho câu (a) | **Chưa làm** | Có thêm dòng "Cả hai gần $1\,200\,000/(M-2)$". Dòng này có ích nhưng chưa giải thích vì sao HQ 13.23 không áp dụng ở $M=8$ |
| **Ư4(c)** Hình ngưỡng bộ nhớ và chú giải cho câu (c) | **Làm một phần** | Định nghĩa $q$ đã lên mặt trang. Hình ô nhớ, chú giải $3(b_1+b_2)$ và $4n_h$, dòng "Giả thiết:" của hàng đệ quy đều chưa có |
| **Ư5** Tách thành phần ở câu (b), thêm dòng $M=30$ | **Làm phần chính** | Bảng năm hàng đúng như Ví dụ 13.14. Thiếu dòng $M=30$, và trang không có dòng tổng |
| **Ư6** Một giá trị $M$ chạy suốt 13.9 | **Chưa làm** | Trang (a) dùng $M=8$; trang (b) không thay số; trang (c) dùng $M=28$ và $M=29$; $M=30$ chỉ xuất hiện ở trang cuối |
| **Ư6** Tách đề câu (d) khỏi lời giải | **Đã làm, tốt** | Có trang đề riêng `s07-10`, chỗ trống lấy từ việc gộp `s07-02`. Phương án này tốt hơn hai phương án tôi đề xuất trước. Còn sót: mục "Mạch / bước" của `s07-11` vẫn ghi "đề và lời giải" |
| **Ư6** Đổi `s07-13` thành trang tổng hợp | **Làm một phần** | Có dòng "Kết luận" cục bộ (xem Ư1) |
| **Ư7** Ứng dụng thực tế (`tuplesort.c`, MySQL 8.0.20) | **Chưa làm** | Ghi chú có sẵn ở §3.2 dòng "đọc trước … đúng vai của $b_b$" và §1.3, NX 13.24 |
| **Ư8** (tùy chọn) $b_b=250$ | Chưa làm | Có thể bỏ qua |
| Ghi chú nhỏ: $K$ chưa định nghĩa | **Đã làm** | — |
| Ghi chú nhỏ: nhãn "×8,1" trên hình | Làm ở chữ, không làm ở hình | Dòng lời giải đã có "khoảng 8,1 lần"; mô tả hình ở mục 5 không đổi |
| Ghi chú nhỏ: "việc của sinh viên" lộ đáp án ở `s07-07`, `s07-12` | **Chưa làm** | Không có ghi nhận ngoại lệ ở mục 12 |
| Ghi chú nhỏ: lập luận kẹp ở `s07-12` | **Làm phần lớn** | Đã có hai vế; thiếu nguồn gốc của 4 600 |
| Ghi chú nhỏ: màu `\tD` ở `s07-07` theo NT32 | **Chưa làm** | Xem mục 4 |

**Nhận định chung:** bản sửa xử lý tốt các lỗi *cấu trúc* có thể sửa bằng chữ: tách đề câu (d), tách bảng (b), định nghĩa $K$ và $q$, nói rõ cơ chế flash. Bản sửa chưa đụng tới hai nhóm có trọng số lớn nhất: *câu hỏi chung của mạch* và *hình cho các bước*. Mạch 7 vẫn chỉ có hai hình trên 14 trang, và 13.9 (8 trang, 26–28 phút) không có hình nào.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 7 là bước 10 (bài tập cuối) của cả bài, nên các bước 2–9 không áp dụng nguyên vẹn. Mỗi bài tập vẫn nên đi một vòng thu gọn: bài toán và lý do → nhắc ý tưởng và tên bước → ví dụ cụ thể → tính → giả thiết và đánh giá → kết luận. Các chỗ còn lệch:

| # | Bước | Chỗ lệch còn lại | Trang |
|---|---|---|---|
| L1 | Bài toán, vì sao cần | Không có câu hỏi chung. Trang tiêu đề không nối với câu hỏi trung tâm "đọc ghi đĩa bao nhiêu lần, và tốn bao lâu" | `s07-00` |
| L2 | Ứng dụng thực tế | Không có trang hay dòng nào nối với hệ thật: PostgreSQL đọc trước theo lô, MySQL 8.0.20 bỏ kết nối theo khối để dùng băm, flash và SSD trong hệ thật | `s07-03`, `s07-05`, `s07-13` |
| L3 | Ý tưởng (nhắc lại) | Chỉ `s07-02` có "Nhắc lại". Không nêu tên hay ý: MĐ 13.22, HQ 13.23 (`s07-07`); ĐL 13.10 và MĐ 13.28(c) (`s07-08`, dù có công thức $p$); MĐ 13.32, NX 13.33 (`s07-09`) | `s07-07` … `s07-09` |
| L4 | Mã giả: tên bước, gọi lại | Không số hạng chi phí nào mang tên bước của listing: *tạo đoạn*, *lượt trộn j*, *lượt cuối*, *nạp nhóm j*, *quét s*, *phân hoạch*, *dựng*, *dò*. Đây là cầu nối duy nhất từ recitation về mạch 2–5 | `s07-02`, `s07-03`, `s07-07` … `s07-09`, `s07-12` |
| L5 | Hiện dần theo lượt bấm | Mục 0 điểm 5 cấm fragment ngoài trang ▶. Tách trang đề (d) đã sửa được chỗ nặng nhất. Còn lại: "việc của sinh viên" ở `s07-07` (thay $M=8$) và `s07-12` (tính hàng $M=4$) có đáp án hiện sẵn trên cùng trang, và không có ghi nhận ngoại lệ | `s07-07`, `s07-12` |
| L6 | Ví dụ cụ thể trước, tổng quát sau | 13.9 viết theo $M$ tổng quát nhưng thay số ở những $M$ khác nhau. Ví dụ chung $M=30$ cho cả ba cách chỉ đến sau câu (d) | `s07-07` … `s07-13` |
| L7 | Đánh giá, giả thiết | Các chỗ thiếu: <br>• Dấu "$\le$" và số hạng $4n_h$ chưa được giải thích. <br>• Hàng đệ quy bỏ qua khối chưa đầy và định vị của *dựng*, *dò* nhưng không ghi "Giả thiết:". <br>• Giả thiết chia hết của MĐ 13.13 không được kiểm ở 13.7. Giả thiết này thỏa: $10^4/100$ và $99\cdot10^4/100$ đều nguyên, nên chỉ cần một dòng | `s07-03`, `s07-09` |
| L8 | Cải tiến | Dòng $b_b>1$ cho kết nối băm đã rời khỏi mặt trang `s07-13`, nhưng mục "Mục đích" vẫn hứa nội dung này | `s07-13` |
| L9 | Kết thúc mạch | Kết luận chỉ nói về $M=30$, không đóng câu hỏi chung | `s07-13` |
| L10 | Nhất quán với phần chung | Phân bổ phút trong mạch (13.7: 20, 13.9: 28) khác bảng mạch ở `storyboard-chung.md` (13.7: 22, 13.9: 26). Tổng vẫn là 60 | đầu mạch, bảng mạch |

---

## 4. Vấn đề và đề xuất theo thứ tự ưu tiên

Mọi đề xuất giữ 14 trang. Trang có hình theo trần 30, trang chữ theo trần 40.

### Ư1. Đặt câu hỏi chung ở đầu mạch và trả lời ở cuối mạch (L1, L9; kể lại 1.1)

- **`s07-00`:**
  - `p.strand-lead`: "Đếm lần truyền có đủ để chọn cỡ lô và cách kết nối không?" (khoảng 15 âm tiết).
  - `p.strand-keys`: "đĩa từ: định vị đắt · flash: định vị rẻ · lần truyền hay thời gian".
- **`s07-13`:** thay dòng "Kết luận" cục bộ bằng hai dòng:
  - "**Kết luận:** $M=30$: theo khối, $r_1$ ngoài, nhanh nhất."
  - "**Kết luận chung:** khi định vị đắt gấp nhiều lần truyền (đĩa từ: 50 lần), số lần truyền chọn sai; trên flash (2 lần), số lần truyền chọn gần đúng."

  Trang hiện khoảng 25 âm tiết, trần 60, nên còn chỗ.
- **Sửa mục "Mục đích" của `s07-13`:** bỏ vế "$b_b>1$", hoặc trả lại dòng $b_b=11$ kèm lý do "$(n_h+1)b_b=9\cdot11=99\le100$" ở ghi chú diễn giả.

### Ư2. Hình sơ đồ lượt kết hợp hình thời gian cho 13.7 (L3, L4; kể lại 1.2(1)(2), 1.3)

**Đổi `sap-40gb-slide.svg` ở `s07-03` thành hình hai tầng.** Trang hiện khoảng 18 âm tiết, trần 30.

- **Tầng trên, "các lượt":** hai làn cùng trục ngang.
  - **Làn "$b_b=1$":**
    - hộp "10⁷ khối" → mũi tên *tạo đoạn* → hộp "1 000 đoạn" → mũi tên *lượt cuối*, nhãn "trộn 1 000" → "kết quả";
    - dưới mũi tên đầu ghi "đọc, ghi"; dưới mũi tên cuối ghi "chỉ đọc".
  - **Làn "$b_b=100$":**
    - "1 000 đoạn" → *lượt trộn 1*, nhãn "trộn 99" → hộp "11 đoạn" → *lượt cuối* → "kết quả";
    - mũi tên lượt giữa viền đậm, nhãn "thêm 1 lượt".
  - **Ô bộ nhớ** cạnh mỗi làn: dải $10^4$ ô.
    - Làn trên tô 1 000 ô "vào" và 1 ô "ra", phần còn lại để trống với nhãn "9 000 rỗi".
    - Làn dưới chia thành 100 lô 100 khối, gồm 99 lô "vào" và 1 lô "ra".

    Hai dải này trả lời câu "vì sao $K=\lfloor M/b_b\rfloor-1$" và "vì sao thử lô lớn".
- **Tầng dưới:** giữ hai thanh cũ, cùng tỉ lệ:
  - định vị (`term-b`): 50 010 s và 1 510 s;
  - truyền (`term-a`): 3 000 s và 5 000 s;
  - nhãn "×8,1" giữa hai thanh.

**Mặt trang `s07-02`** (trang chữ, trần 40; hiện khoảng 37 âm tiết):
- Thay dòng "Nhắc lại" bằng: "**Nhắc lại:** mỗi đoạn $M$ khối; trộn $K=\lfloor M/b_b\rfloor-1$ đoạn một lúc (MĐ 13.13), $\tC p=\lceil\log_K D\rceil$."
- Thêm chú giải ngắn dưới khối `aligned`: "định vị: $2D$ *tạo đoạn*, $b_r(2p-1)$ *lượt trộn*."
- Để bù số âm tiết, rút dòng lời giải còn "53 010 s; định vị 94%".

**Mặt trang `s07-03`:** thêm một dòng "MĐ 13.13: $10^4$ chia hết cho 100" (L7).

### Ư3. Đặt hai tỉ số cạnh nhau ở `s07-05` (kể lại 1.2(3))

- **Dòng lời giải:** "$t_S/t_T$: đĩa từ 50, flash 2. Lượt thêm: +200 s truyền, chỉ bớt 194 s định vị."
- **Đổi `sap-40gb-flash-slide.svg` thành biểu đồ thác hai nhóm** "đổi $b_b=1$ sang $b_b=100$", mỗi nhóm một trục riêng, ghi rõ đơn vị:
  - nhóm "đĩa từ": +2 000 s ("thêm lượt", `term-a`), −48 500 s ("bớt định vị", `term-b`), −46 500 s ("chênh", viền đậm);
  - nhóm "flash": +200 s, −194 s, +6 s.

  Một thanh "chênh" nằm dưới trục, thanh kia nằm trên trục, nên sinh viên thấy ngay hai kết luận ngược chiều.

### Ư4. Ba hình cho 13.9 (L3, L4, L7; kể lại 1.2(4)(6)(7))

**(a) Hình "nhóm" ở `s07-07`.** Trang hiện khoảng 25 âm tiết. Thêm hình thì theo trần 30, nên cần rút dòng "Cả hai gần…" xuống ghi chú diễn giả, hoặc rút gọn tiêu đề bảng.
- **Hai dải ngang cùng tỉ lệ:**
  - "$r_1$: 800 khối" chia thành 133 nhóm 6 khối, cộng một nhóm cuối "2 khối" viền đậm, nhãn "nhóm thiếu";
  - "$r_2$: 1 500 khối" chia thành 250 nhóm đủ.
- **Dưới mỗi dải:** "quét $r_2$: 134 lần" và "quét $r_1$: 250 lần".
- **Hai dòng chữ:**
  - "$\ell$: số nhóm $M-2$ khối, cũng là số lần *quét s*; $2\ell$: *nạp nhóm* và *quét s*."
  - "HQ 13.23 cần $M-2$ chia hết $b_1$: $800/6$ không nguyên."

Hình này cũng tạo biểu diễn thứ hai cho $\ell$, nên màu `\tD` hợp lệ theo NT32.

**(b) Hình "ô bộ nhớ" ở `s07-09`.**
- **Hai hàng ô vuông:**
  - "$M=28$": 29 ô "ra" cộng 1 ô "vào", tràn khỏi khung 28 ô, nhãn "thiếu 2";
  - "$M=29$": 28 ô "ra" cộng 1 ô "vào", vừa khung 29 ô.
- **Chú giải dưới bảng:**
  - "$6\,900=3\cdot2\,300$: *phân hoạch* đọc, ghi; *dựng*, *dò* đọc lại · $4n_h$: khối chưa đầy, nên '$\le$'."
  - "**Giả thiết:** hàng đệ quy bỏ qua khối chưa đầy và định vị của *dựng*, *dò*."

**(c) Hình hai bảng con cho câu (d).** Bảng con "lần truyền" đặt ở `s07-11`, bảng con "thời gian" đặt ở `s07-12`. Trục ngang của cả hai là $M$ thang log, từ 3 đến 799.

- **`s07-11` (lần truyền, trục dọc thang log):**
  - đường bậc thang "theo khối": 1 200 800 ($M=3$), 201 800 ($M=8$), 44 300 ($M=30$), 8 300 ($M=201$), 6 800 ($M=202$);
  - đường "băm": 43 700 ($M=3$), 11 500 ($M=28$), tụt xuống 7 012 ($M=29$) tại vạch đứt nét "hết đệ quy", rồi gần phẳng từ 6 900 tới 7 012;
  - vạch đứng "$M=202$", nhãn "đổi chỗ".

  Giữ bảng ba miền vì trang mới khoảng 15 âm tiết.
- **`s07-12` (thời gian, ms):**
  - đường "theo khối": 126 480, 21 252 ($M=8$), 18 250 ($M=9$), 4 662 ($M=30$);
  - đường "băm" nằm trên đường ngang đứt nét "băm ≥ 19 090";
  - nhãn "không đổi chỗ".

  Rút bảng còn ba hàng ($M=3$, 4, 8) để trang không vượt trần 30. Hàng $M=4$ để trống ô đáp án nếu muốn giữ "việc của sinh viên". Thêm nguồn gốc của 4 600: "*phân hoạch*: đọc, ghi mỗi khối, $2\cdot2\,300$ lần định vị."

### Ư5. Một giá trị $M$ chạy suốt 13.9 (L6)

- Mỗi trang (a), (b), (c) kết bằng một dòng "$M=30$: …", lấy số từ `s07-13`:
  - (a): "$\ell_1=29$: 44 300 lần truyền";
  - (b): "$p_1=1$, $p_2=2$: 14 500 lần truyền, 10 054 lần định vị";
  - (c): "$n_h=27$: ≤ 7 008 lần truyền".
- `s07-13` khi đó thành trang tổng hợp và đóng câu hỏi chung (Ư1).
- `s07-07` cũng nên ghi dòng "$b_1=800$, $b_2=1\,500$ khối" trước bảng, để sinh viên đối chiếu phép đổi của mình.

### Ư6. Ứng dụng thực tế (L2)

- **`s07-03`:** thêm một dòng "PostgreSQL `tuplesort.c` đọc trước mỗi đoạn khoảng `work_mem`/số đoạn: đó là $b_b$." Nguồn: ghi chú §3.2.
- **`s07-13`, ghi chú diễn giả:** đặt câu hỏi thảo luận: "MySQL 8.0.20 thay kết nối theo khối bằng băm (ghi chú §1.3). Có mâu thuẫn với câu (d) không?"
  - Gợi ý trả lời: hệ thật dùng $b_b$ lớn và $M$ lớn. Khi đó băm đọc mỗi khối khoảng 3 lần, còn theo khối quét $\ell$ lần. Băm thắng khi $\ell\gg3$, như Ví dụ 13.16.

### Ư7. Sửa chỗ không nhất quán (L5, L10)

- **`s07-11`:** mục "Mạch / bước" đổi "đề và lời giải" thành "lời giải".
- **Phân bổ phút:** thống nhất giữa đầu mạch (20, 10, 28, 2) và bảng mạch (22, 10, 26, 2).
- **"Việc của sinh viên" lộ đáp án** ở `s07-07` và `s07-12`: hoặc để trống một ô rồi điền ở ghi chú diễn giả, hoặc ghi vào mục 12 như ngoại lệ có chủ ý.
- **Màu NT32 ở `s07-02`:** trang tô `\tB` cho số hạng định vị và `\tC` cho $p$, nhưng trang không có hình. Bảng chỉ có $t_T$. Nếu làm Ư2 (hình đặt ở `s07-03`), nên bỏ màu `\tB`, `\tC` ở `s07-02`. Cách khác là tham chiếu sang hình của `s07-03`, nhưng trang sau thì không tính là biểu diễn thứ hai trên cùng trang.
- **Màu `\tD` ở `s07-07`:** chỉ hợp lệ khi có hình ở Ư4(a).

---

## 5. Chấm điểm

- **Ý đồ của mạch** và **Hiểu trực quan thuật toán** vẫn dưới 9. Phần kể lại còn nhiều chỗ "không rút ra được từ trang chiếu": lý do của mạch (`s07-00`, `s07-13`), các bước của sắp xếp–trộn (`s07-02`, `s07-03`), kết nối theo khối (`s07-07`) và kết nối băm (`s07-09`).
- **Liên kết ví dụ–toán** dưới 9 vì ý 3 chưa làm được đầy đủ. Bản này tăng nhờ có bảng năm hàng, $q$, cột truyền và định vị ở flash, và lập luận kẹp.
- **Mạch dẫn dắt** tăng nhờ trang đề riêng cho câu (d).
- **Trực quan hóa** giữ nguyên vì không có hình mới.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 6 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 5 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 6,5 |
