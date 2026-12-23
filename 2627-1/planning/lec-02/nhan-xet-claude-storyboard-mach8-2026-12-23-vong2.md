# Nhận xét của Claude CLI (thay Codex): storyboard mạch 8 "— Tổng kết", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `2929819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach8-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 6,5; Hiểu trực quan thuật toán 5,0; Mạch dẫn dắt 7,0; Trực quan hóa 3,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 8 "— Tổng kết", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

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
# Nhận xét bản sửa storyboard mạch 8 "Tổng kết", Bài 02 (`lec02-s08-00` … `lec02-s08-07`)

**Tóm tắt.** Bản sửa làm tốt các thay đổi nhỏ về chữ và công thức. Ba vấn đề lớn của lần trước vẫn còn:

- **Khóa của mỗi bài toán** không có trên trang nào, dù lead `s08-00` vẫn hứa.
- **Không có số của các ví dụ xuyên suốt** ở `s08-01`–`s08-03`.
- **Mạch 8 không có hình nào.**

Nếu chỉ đọc mặt trang, sinh viên kể lại được *kết quả*. Sinh viên vẫn chưa kể lại được *mỗi thuật toán gom theo cái gì*.

Tôi đã đọc `storyboard-mach.md`, `nhan-xet-truoc.md`, `storyboard-chung.md` và các mục 2–7, "Tóm tắt chương", "Câu hỏi ôn cuối chương" của `ghi-chu.md`. Các số ở `s08-04` tôi đã tính lại và đều đúng:

- $2N^3=3456$, $q=24$;
- $2gN^2=864$, $q=2N^2/g=96$;
- $864+432=1296$, $q=2N^2/g^2=32$;
- $\rho\ge288/32=9$, $H\ge2592$;
- điều kiện $q<8N^2/9=128$ thỏa.

Công thức $\tA I=2N^2+gN^2$ của hai công việc ở `s08-03` khớp ghi chú (công việc 2 đọc $\lvert Y_1\rvert=gN^2$).

---

## Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `s08-00` … `s08-07`. Mạch 8 không có hình dự kiến nào.)*

### 1. Ý đồ của phần này

"Phần này đặt ba bài toán cạnh nhau: đếm từ, nhân ma trận với véc-tơ, nhân hai ma trận. Với mỗi bài, phần này nhắc lại giả thiết nào giữ cho kết quả đúng, thuật toán đọc vào bao nhiêu ($I$) và gửi qua mạng bao nhiêu ($H$), và cải tiến nào sửa giới hạn nào của thuật toán trước. Phần này đi từ bảng giả thiết, tới bảng bảy thuật toán, tới bảng 'Vấn đề trung tâm' (mỗi bài toán gửi ít nhất được bao nhiêu), rồi một bài tập so sánh ba thuật toán nhân ma trận ở cấp 12, rồi câu hỏi tự kiểm tra và bài về nhà."

Những chỗ vẫn không kể lại được:

- **Vấn đề trung tâm là câu hỏi gì.** Câu "tính đúng tổng, gửi ít nhất" không nói tổng nào, cũng không nói *gom các số hạng bằng gì*. **Không rút ra được từ trang chiếu (`s08-03`).**
- **Khóa.** Lead `s08-00` nói "một khóa gom đủ số hạng", nhưng không trang nào ghi khóa của bài toán nào. **Không rút ra được từ trang chiếu (`s08-00`–`s08-03`).** Đây là chỗ lần trước đã nêu và chưa sửa.
- **Vì sao phải giảm lượng gửi qua mạng.** Ở mạch tổng kết, chỗ này chấp nhận được, vì ghi chú diễn giả có câu về kho web. Tuy vậy, mặt trang vẫn không trả lời (`s08-03`).

### 2. Từng thuật toán

| Thuật toán | Ý tưởng trong một câu | Làm gì, từng bước | Vì sao giải được vấn đề | Khác thuật toán trước ở đâu |
|---|---|---|---|---|
| Đếm từ (`s08-01`, `s08-02`) | Mỗi khóa được REDUCE một lần, trên đủ danh sách của nó. | Không rút ra được từ trang chiếu (`s08-02`): không biết khóa là từ, cũng không biết Map phát gì. | Hàng "tính đúng" nêu ba giả thiết. "Phần rời nhau" không nói phần của gì (`s08-01`). | Thuật toán đầu tiên. |
| Combine (`s08-01`, `s08-03`) | **Không rút ra được từ trang chiếu.** Lần trước `s08-03` còn câu "một cặp mỗi từ mỗi tác vụ" để đoán; bản này đổi thành "không Combine", nên mất luôn. | Không rút ra được. | Thấy giả thiết $\oplus$ kết hợp, giao hoán và cận $H$, nhưng không biết hai vế của cận là tốt nhất và xấu nhất. | Không rút ra được: bảng `s08-02` không có hàng nào cho đếm từ có Combine. |
| Trung bình $(s,c)$ (`s08-02`) | **Không rút ra được** $s$, $c$ là gì (`s08-02`). | Không rút ra được. | "Combine được" và "$H\le m$" cho biết kết quả, không cho biết lý do. | Không rút ra được. |
| Theo hàng (`s08-02`) | Tên gợi ý khóa là hàng. **Không rút ra được** từ mặt trang. | Không rút ra được. | Đọc được $I=n+mN$, bộ nhớ $N$. "$H$ từ $N$ tới $n$" không kèm điều kiện "có Combine" (`s08-02`). | — |
| Theo dải (`s08-02`, `s08-03`) | Cắt $v$ để vừa bộ nhớ. **Đọc được** nhờ ô Bảo đảm "khi $v$ vượt bộ nhớ" và bộ nhớ $N/\beta$. Lần trước không đọc được. | Không rút ra được $\beta$ là số dải ("thêm $\beta$"). | Bộ nhớ giảm $\beta$ lần. | Đọc $v$ ít hơn $\beta$ lần, bộ nhớ nhỏ hơn. |
| Một công việc (`s08-02`) | **Không rút ra được** khóa là ô $(i,k)$. | Không rút ra được. | — | — |
| Nhóm hàng–cột (`s08-02`) | Có lẽ gom $g$ nhóm. **Không rút ra được** $g$ là gì. | Không rút ra được. | "$q$ lớn hơn $2N$" dễ hiểu nhầm thành "bắt buộc $q>2N$". Ý thật là: được chọn $q$ lớn hơn, đổi lại $H$ nhỏ hơn. | $H$ giảm khi $q$ tăng. Không có công thức $q$ theo $g$, nên không tự tính được $q=96$ ở `s08-04`. |
| Hai công việc (`s08-02`, `s08-03`, `s08-04`) | **Không rút ra được** công việc 1 và công việc 2 làm gì. | Không rút ra được. | "Dưới cận một công việc, khi $q<8N^2/9$". Đọc được, và lần trước chưa có. | Không có $q=2N^2/g^2$, nên không tự ra $q=32$ (`s08-04`). |

### 3. Từng công thức chính

| Công thức (trang) | Kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $T_P=(n/P+P-2)\tau$, nhỏ nhất ở $P=\sqrt n$ (`s08-01`) | "Thời gian một pha khi chia đều cho $P$ máy, ngắn nhất khi $P=\sqrt n$." Lần trước chưa có ý này. | $n$ ở đây là số các số cần cộng, khác $n$ văn bản và $n$ bản ghi của `s08-02`. Còn thiếu $\tau$, và $P-2$ đến từ đâu (`s08-01`). |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le\tB H\le\lvert Z\rvert$ (`s08-01`) | "$H$ bị kẹp giữa hai số." | Nghĩa của $\mathcal K(Z_p)$ và $Z$; vế nào là tốt nhất, vế nào là xấu nhất; ví dụ $4\le H\le5$ (`s08-01`). |
| $\tC\rho\ge2N^2/\tD q$ (`s08-01`, `s08-04`) | $q$ là kích thước reducer (dòng Ký hiệu `s08-02`). Từ "$H=\rho\cdot2N^2$" ở `s08-04` đoán được $\rho$ là số lần mỗi phần tử được gửi. | $\rho$ không có trong dòng Ký hiệu. "Reducer tính trọn ô" không nói reducer phải giữ trọn hàng $i$ và trọn cột $k$ (`s08-01`). |
| $\tA I=n+mN$, $n+mN/\beta$ (`s08-02`, `s08-03`) | "Phần thứ hai giảm $\beta$ lần." | $n$ là số bản ghi, $m$ là số tác vụ, $mN$ là $m$ bản sao của $v$, $\beta$ là số dải (`s08-02`). |
| $2N^3$, $4N^4/q$, $3\sqrt2N^3/\sqrt q$, $q<8N^2/9$ (`s08-02`, `s08-03`) | "$H$ giảm khi $q$ tăng; hai công việc ít hơn khi $q<8N^2/9$." | $2N^3$ chính là $4N^4/q$ tại $q=2N$. Ngoài ra, $4N^4/q$ là **cận của mọi** thuật toán một công việc, không chỉ là chi phí của "nhóm" (`s08-03`). |
| Bài tập cấp 12 (`s08-04`) | Tính lại được 3456, 864, 864 + 432 và $\rho\ge9$, $H\ge2592$ nhờ cột Công thức và dòng "$2N^2=288$". | Các giá trị $q$ 24, 96, 32 (thiếu $q$ theo $g$). Vì sao không được so 864 với 1296 (`s08-04`). |

**Tổng hợp.** Ý 3 làm được khoảng một nửa, tốt hơn lần trước rõ rệt nhờ `s08-04`. Ý 2 vẫn hỏng ở cùng một chỗ: không có khóa, và không nhắc nghĩa của các tham số $\beta$, $g$, $\rho$, $\mathcal K(Z_p)$.

---

## Đề xuất lần trước đã làm đến đâu

| Đề xuất lần trước | Trang | Trạng thái | Nhận xét |
|---|---|---|---|
| Sửa lead, nêu câu hỏi trung tâm | `s08-00` | **Chưa làm** | Lead vẫn hứa "khóa" nhưng không trang nào trả lời. |
| Đổi cột thành "Bỏ giả thiết thì" | `s08-01` | Bác (#64, giữ cột NT15) | Chấp nhận được. Nhưng giả thiết vẫn không có hệ quả, và ký hiệu không được nhắc nghĩa. |
| "Không phụ thuộc thứ tự"; điểm nhỏ nhất $P=\sqrt n$; đủ giả thiết Combine | `s08-01` | **Làm tốt** | Có một lỗi mới: "gọi mấy lần cũng được" là kết quả, không phải giả thiết (xem bên dưới). |
| Chuyển cận Combine sang `s08-02` | `s08-01` | Chưa làm | Hàng Combine vẫn ghép giả thiết của Mệnh đề 02.21 (tính đúng) với kết luận của Mệnh đề 02.22 (lượng $H$). |
| Tách $I$, $H$, bộ nhớ hay $q$ trong ô Chi phí | `s08-02` | **Làm tốt** | Bỏ được $C$ lẫn vào ô. |
| Cho thấy mỗi cải tiến sửa giới hạn gì | `s08-02` | **Làm tốt, theo cách khác** | Ghi giới hạn vào ô Bảo đảm thay vì thêm cột. Đây là cách gọn và hợp lý. |
| Dòng "Ký hiệu:" | `s08-02` | **Làm một phần** | Có $I$, $H$, $q$. Thiếu $\rho$, $\beta$, $g$. |
| Cột khóa | `s08-02`, `s08-03` | **Chưa làm** | Đây là lỗ hổng lớn nhất còn lại. |
| Thêm hàng đếm từ có Combine | `s08-02` | Chưa làm | Bài có bảy thuật toán, nhưng cải tiến đầu tiên của bài không có hàng nào. |
| Câu nhắc lại câu hỏi | `s08-03` | **Làm nhưng yếu** | Câu "tính đúng tổng, gửi ít nhất" không có khóa, không có "bao nhiêu". |
| Tách $I$, $H$; thêm điều kiện $q<8N^2/9$ | `s08-03` | **Làm tốt** | — |
| Hình ba ô "gom theo khóa" | `s08-03` | Bác ("không hình") | Trang ước ≈ 28 chữ, dưới trần 30 của trang có hình, nên số chữ không phải lý do bác (xem đề xuất). |
| Cột công thức, dòng 288, dòng kết luận | `s08-04` | **Làm tốt** | Dòng kết luận đúng ý. |
| Hình $H$ theo $q$ ở cấp 12 | `s08-04` | Bác (đã có `s07-09`) | Lý do hợp lý. Tuy vậy, cảnh báo "ba $q$ khác nhau" vẫn chưa hiện ra; có cách không cần hình (xem đề xuất). |
| Câu 3 đổi sang "thành phần"; rút câu 1 | `s08-05` | **Làm**, có tác dụng phụ | Câu 1 bị rút mất $F_A$, $F_v$. Không có số khối thì không trả lời được "mấy lần truyền khối". |
| Trỏ tới lời giải câu hỏi ôn | `s08-05` | Chưa làm | — |
| Sửa nhãn "(trên lớp)" | `s08-06` | Bác (#69) | Chấp nhận. Còn một chỗ không nhất quán ở 02.3 (xem bên dưới). |
| Bỏ dòng bộ mã | `s08-07` | **Làm** | — |

---

## Kiểm trình tự NT-DSFA-14

Mạch 8 là mạch tổng kết theo NT15. Mạch này không phải đi đủ mười bước. Nhưng các bảng phải giữ được dấu vết của bước 1 (bài toán, khóa), bước 2 (ví dụ), bước 8 (đánh giá) và bước 9 (cải tiến) cho từng bài toán. Thứ tự trang (hai bảng → vấn đề trung tâm → bài tập tổng hợp → tự kiểm tra → về nhà → tham khảo) đúng NT15.

| # | Bước | Chỗ lệch | Trang |
|---|---|---|---|
| 1 | Bài toán | Câu hỏi trung tâm nêu lại mơ hồ, không có khóa. Lead hứa "khóa" mà không trang nào trả. Bảng mạch (`storyboard-chung` §1) ghi đầu ra của mạch 8 là "khóa, giả thiết, lượng truyền", nhưng mặt trang chỉ có hai trong ba thứ. | `s08-00`, `s08-03` |
| 2 | Ví dụ | `s08-01`–`s08-03` không có số nào của các ví dụ xuyên suốt: 5 còn 4 cặp; $(6,2)\oplus(9,1)=(15,3)$; $I$ 32 còn 24; cấp 2 có $H=16$; cùng $q=8$ thì 128 so với 96. Bài toán 1 và 2 không có kiểm tra bằng số nào ở mạch 8. | `s08-01`–`s08-03` |
| 3 | Ứng dụng | **Đạt.** Không nêu lại ứng dụng. Dòng nối PageRank ở `s08-07` là liên kết sang bài sau. | — |
| 4 | Tính chất | Hàng Combine đặt giả thiết của Mệnh đề 02.21 (tính đúng) cạnh công thức của Mệnh đề 02.22 (lượng $H$). Sinh viên sẽ nghĩ phải có tính kết hợp thì mới có cận $H$. "Gọi mấy lần cũng được" nằm ở cột "Giả thiết", nhưng đó là điều được bảo đảm. | `s08-01` |
| 5 | Ý tưởng | Không có câu ý tưởng nào. Ở bảng tổng kết, khóa chính là ý tưởng một dòng của mỗi thuật toán: từ; $\kappa_0$; hàng $i$; ô $(i,k)$; nhóm $(\hat\imath,\hat k)$; khối $(\hat\imath,\hat\jmath,\hat k)$. | `s08-02` |
| 6 | Cài đặt, không mã | **Đạt.** | — |
| 7 | Đánh giá | Hai vế cận Combine không có nhãn tốt nhất / xấu nhất. "$H$ từ $N$ tới $n$" thiếu điều kiện "có Combine". Cột bộ nhớ đã có một phần (bộ nhớ $N$, $N/\beta$, $q=2N$). Còn thiếu $q$ của nhóm ($2N^2/g$) và của hai công việc ($2N^2/g^2$). | `s08-01`, `s08-02` |
| 8 | Cải tiến | Đã thấy rõ hơn qua ô Bảo đảm. Còn thiếu hàng "đếm từ có Combine". "Thêm $\beta$", "thêm $g$" không nói $\beta$, $g$ là gì. "$q$ lớn hơn $2N$" dễ đọc nhầm. | `s08-02` |
| 9 | "Vấn đề trung tâm" | Hàng 1 ghi đếm từ ở bản **chưa** cải tiến ("không Combine"), trong khi hàng 2–4 ghi bản tốt nhất. Câu hỏi là "gửi ít nhất", nên hàng 1 phải là bản có Combine. Cột "Điều kiện" lúc là điều kiện ("không Combine", "$q<8N^2/9$"), lúc là tên thuật toán ("theo dải", "nhóm hàng–cột"). Hàng 3 ghi $4N^4/q$ như chi phí của "nhóm", không nói đây là **cận của mọi** thuật toán một công việc. Đó lại chính là câu trả lời "ít nhất". | `s08-03` |
| 10 | Bài tập | `s08-04` đạt hơn lần trước. Còn thiếu: $q$ không tự tính được; không thấy ngay vì sao 864 (ở $q=96$) không so được với 1296 (ở $q=32$). | `s08-04` |
| 11 | Câu hỏi của mạch (NT33) | Bảng mạch ghi lời giải của mạch 8 ở ghi chú diễn giả. `storyboard-chung` §0.9 lại quy định "trả lời trên mặt trang". Hai chỗ mâu thuẫn. | `s08-05` |

---

## Góp ý theo trang

Mọi đề xuất **giữ nguyên 8 trang**. Phần giảng vẫn 72 trang. Không có đề xuất nào thêm trang, nên không có trang nào phải gộp hay bỏ. Theo quy ước đếm ở `storyboard-chung` §2, trong ô bảng chỉ tính từ có chữ cái, nên công thức và số trong ô không làm tăng số đếm. Đề xuất dưới đây dùng điều đó để đưa số ví dụ vào bảng. Người dựng nên đo lại bằng `chk-sb-dem.py`.

### `s08-00`: trang tiêu đề

Giữ lead nếu `s08-03` thực sự ghi khóa (đề xuất bên dưới). Nếu không thêm khóa, phải bỏ chữ "khóa" khỏi lead, vì lead không được hứa điều mà mạch không trả lời.

### `s08-01`: Bảng tổng kết (giả thiết)

Trang đã ở trần 60, nên mọi chỗ thêm phải đi kèm chỗ cắt:

1. **Tách hai mệnh đề trong hàng Combine.** Ô công thức của hàng này đổi thành $(6,2)\oplus(9,1)=(15,3)$: một công thức, gần 0 chữ, và nối thẳng về ví dụ của mạch 3. Cận $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ chuyển sang hàng mới "đếm từ, có Combine" ở `s08-02`.
2. **Chuyển "gọi mấy lần cũng được"** từ cột Giả thiết sang cột Kết quả: "Combine: đầu ra không đổi, gọi mấy lần cũng được". Số chữ giữ nguyên.
3. **Đổi "phần rời nhau" thành "mỗi bản ghi một phần"** (+2 chữ). Bù bằng việc bỏ chữ "pha" ở "thời gian pha".
4. **Đổi Kết quả "thời gian pha" thành "cộng $n$ số"**, để $n$ không lẫn với $n$ văn bản, $n$ bản ghi ở `s08-02`.
5. **Đổi "reducer tính trọn ô" thành "reducer giữ trọn hàng, cột"** (cùng số chữ). Đây là đúng giả thiết của bước 1 trong `s07-04`.

### `s08-02`: Bảng tổng kết (tiếp)

1. **Thay cột "Đầu vào" bằng cột "Khóa".** Cột Đầu vào ít thông tin: "$n$ văn bản", "$A$, $v$" đã nêu ở mạch 1. Phần còn giá trị của nó ("thêm $\beta$", "thêm $g$") chuyển vào tên thuật toán: "$\beta$ dải", "$g$ nhóm hàng–cột", "hai công việc, $g^3$ khối". Cột Khóa ghi: từ; $\kappa_0$; hàng $i$; hàng $i$; ô $(i,k)$; $(\hat\imath,\hat k)$; $(\hat\imath,\hat\jmath,\hat k)$ rồi $(i,k)$. Phần lớn là công thức, tốn khoảng 3 chữ.
2. **Thêm hàng "đếm từ, có Combine"**: khóa "từ"; Bảo đảm "cặp trùng trong tác vụ"; Chi phí "$\tB H$: tốt nhất $\sum_p\lvert\mathcal K(Z_p)\rvert$, xấu nhất $\sum_i\ell_i$". Hàng này nhận cận chuyển từ `s08-01` và gắn nhãn tốt nhất / xấu nhất mà bước 8 cần.
3. **Ghi $q$ theo $g$ ở ô Chi phí**: nhóm "$\tD q=2N^2/g$"; hai công việc "$\tD q=2N^2/g^2$". Đây là mắt xích để sinh viên tự ra 96 và 32 ở `s08-04`.
4. **Hàng theo hàng:** "$\tB H$: $n$; có Combine từ $N$".
5. **Hàng nhóm, ô Bảo đảm:** đổi "$q$ lớn hơn $2N$" thành "chọn được $q\ge2N$".
6. **Dòng Ký hiệu** thêm "$\tC\rho$ bản sao mỗi phần tử" (+4 chữ). Bù bằng phần cắt ở mục 1.
7. **Cột "Ví dụ" chỉ chứa số** (không tốn chữ): 5; 4; $(15,3)\to5$; $\tA I=32$; $\tA I=24$; cấp 2: $\tB H=16$; $N=4$, $q=16$: $\tB H=64$; cấp 2: $16+8$. Nếu bảng quá rộng ở 1280 px, gộp số vào ô Chi phí dưới dạng "… (ví dụ: 32)".

### `s08-03`: Vấn đề trung tâm

Đây là trang nên mang **hình duy nhất của mạch**. Trang ước ≈ 28 chữ, dưới trần 30 của trang có hình, và nhãn SVG ≤ 5 âm tiết không được tính. Vì vậy hình là cách *rẻ nhất* để đưa khóa lên trang.

- **Câu đầu trang:** "**Câu hỏi:** khóa nào gom đủ mỗi tổng, gửi ít nhất bao nhiêu?" (khoảng +3 chữ). Bù bằng cách để trống ô "hai ma trận" lặp lại ở hàng 4 (−3).
- **Bảng** giữ bốn hàng, mỗi hàng một fragment, và sửa:
  - Hàng 1: $\tB H$ là $\sum_p\lvert\mathcal K(Z_p)\rvert$; điều kiện "có Combine". Lý do: "ít nhất" là bản có Combine.
  - Hàng 2: điều kiện "$v$ vượt bộ nhớ".
  - Hàng 3: $\tB H$ là $\ge4N^4/q$; điều kiện "mọi một công việc".
  - Hàng 4: giữ $q<8N^2/9$.
- **Hình `khoa-ba-bai-toan-slide.svg`**, dải ngang ba ô phía trên bảng, cao khoảng 240 px. Ô thứ $k$ hiện cùng fragment của hàng tương ứng (ô 3 hiện ở fragment 3). Chỉ ghép lại số đã có ở `s01-08`, `s04-02`, `s07-01`:
  - **Ô 1, đếm từ:** máy 1 "mèo chó mèo", máy 2 "chó chim". Hai mũi tên (chó, 1) hội về hộp «chó: 2», viền đậm. Nhãn «khóa: từ». Dòng số «5 còn 4 cặp».
  - **Ô 2, $y=Av$:** lưới $4\times4$, hàng 4 viền đậm. Bốn số 1, 2, 0, 8 chạy về hộp «$y_4$ = 11». Nhãn «khóa: hàng». Dòng số «$I$: 32 còn 24».
  - **Ô 3, $AB$:** lưới $4\times4$ chia bốn khối $2\times2$. Khối (1, 2) viền đậm, nhận nhóm hàng 1–2 của $A$ và nhóm cột 3–4 của $B$. Nhãn «khóa: nhóm ô». Dòng số «cùng $q$ = 8: 128, 96».
  - Phần đổi tô dùng viền đậm kèm nhãn chữ, không dựa vào màu.

  Có hình này, sinh viên tự kể được "ba bài toán, ba cách chọn khóa, mỗi cải tiến bớt được bao nhiêu". Đó đúng là ý 1 và ý 2 đang hỏng.

### `s08-04`: Bài tập cấp 12

Lý do bác hình (đã có `s07-09`) là hợp lý. Ý "phải so ở cùng $q$" có thể hiện ra mà không cần hình:

1. **Đổi tên hàng 1 thành "theo ô, $g=N$"**, công thức $2gN^2$ với $g=12$. Hai hàng đầu khi đó cùng một công thức, nên sinh viên thấy "một công việc" là cả một họ thuật toán.
2. **Thêm cột $\tB H\cdot\tD q$** (chỉ có số, không tốn chữ):

   | Thuật toán | $\tB H$ | $\tD q$ | $\tB H\cdot\tD q$ |
   |---|---|---|---|
   | theo ô, $g=12$ | 3456 | 24 | 82944 |
   | nhóm, $g=3$ | 864 | 96 | 82944 |
   | hai công việc, $g=3$ | 1296 | 32 | 41472 |
   | cận một công việc (fragment 4) | 2592 | 32 | 82944 |

   Chú thích dưới cột: "$4N^4=82944$". Mọi thuật toán một công việc có cùng tích $Hq=4N^4$. Hai công việc chỉ đạt một nửa. Đây là "nằm dưới đường cong" của `s07-09`, viết bằng số.
3. **Ghi $q$ cạnh công thức $H$:** "$2gN^2$, $q=2N^2/g$" và "$3gN^2$, $q=2N^2/g^2$".
4. **Kết luận ngắn lại:** "**Kết luận:** cùng $q=32$, hai công việc gửi một nửa." Câu này ngắn hơn câu hiện tại 2–3 chữ. Phần dư bù cho chữ "cận một công việc" ở hàng 4. Câu hỏi bỏ chữ "tính".

### `s08-05`: Câu hỏi tự kiểm tra

- **Câu 1 thiếu dữ kiện:** không có số khối thì không trả lời được "mấy lần truyền khối". Đề xuất: "$A$ có $F_A$ khối, $v$ có $F_v$ khối, $m$ tác vụ: mấy lần truyền khối?" (+3 chữ). Bù bằng cách rút câu dẫn thành "**Câu hỏi:** nêu kết quả đã dùng."
- **Mâu thuẫn NT33:** chọn câu hỏi của mạch là câu của `s08-04`, vì `s08-04` đã trả lời trên mặt trang ở fragment 4, rồi sửa bảng mạch cho khớp. Lời giải ba câu ở đây vẫn để ghi chú diễn giả theo NT15.

### `s08-06`: Bài tập về nhà

- Dòng liên kết đổi thành "Ghi chú bài giảng (có lời giải câu hỏi ôn) · Bài tập". Trang ≈ 30 trên trần 60, nên còn chỗ. Đây cũng là chỗ trỏ tới lời giải của `s08-05`.
- **02.3:** `storyboard-chung` §0.10 nói phép tính của 02.3 nằm trên `s05-04`, nhưng bảng không gắn nhãn "(trên lớp)" cho 02.3. Cần thống nhất một trong hai.

### `s08-07`: Tài liệu tham khảo

Đạt.

---

## Ngân sách trang

| Thay đổi | Trang | Thêm / bỏ trang |
|---|---|---|
| Sửa hàng Combine; đổi chữ trong giả thiết | `s08-01` | 0 |
| Cột Khóa thay cột Đầu vào; hàng "có Combine"; $q$ theo $g$; số ví dụ | `s08-02` | 0 |
| Câu hỏi; sửa bốn hàng; hình ba ô khóa | `s08-03` | 0 |
| Cột $H\cdot q$; hàng cận; $q$ theo $g$ | `s08-04` | 0 |
| Sửa câu 1; đổi câu hỏi của mạch | `s08-05` | 0 |
| Dòng liên kết lời giải; 02.3 | `s08-06` | 0 |
| **Tổng mạch 8** | | **8 trang; phần giảng giữ 72** |

---

## Chấm điểm

Mục Kể lại như sinh viên vẫn chưa làm được đầy đủ chỉ từ mặt trang. Câu hỏi trung tâm mơ hồ và không có khóa. Ý tưởng của khoảng sáu trên tám thuật toán không rút ra được. Ý 3 làm được khoảng một nửa. Vì vậy ba tiêu chí có điều kiện đều dưới 9. So với lần trước, điểm tăng nhờ ba thay đổi:

- `s08-04` có cột công thức, dòng 288 và dòng kết luận;
- ô Bảo đảm cho thấy vòng cải tiến;
- `s08-03` tách $I$, $H$ và có điều kiện $q<8N^2/9$.

Trực quan hóa gần như không đổi, vì mạch vẫn không có hình nào.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,5 |
| Hiểu trực quan thuật toán | 5,0 |
| Mạch dẫn dắt | 7,0 |
| Trực quan hóa | 3,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7,0 |
