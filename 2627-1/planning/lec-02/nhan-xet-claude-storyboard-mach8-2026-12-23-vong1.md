# Nhận xét của Claude CLI (thay Codex): storyboard mạch 8 "— Tổng kết", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 6,0; Hiểu trực quan thuật toán 4,5; Mạch dẫn dắt 6,5; Trực quan hóa 3,5; Liên kết ví dụ–toán 5,0; Cân bằng trực giác–chứng minh 6,0; Từ lý thuyết đến thuật toán 6,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 8 "— Tổng kết", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 8 "Tổng kết", Bài 02

Tôi đã đọc `storyboard-mach.md`, `storyboard-chung.md` và các mục 7, "Tóm tắt chương", "Câu hỏi ôn cuối chương" của `ghi-chu.md`. Tôi đã tính lại các số ở `s08-04`. Bốn giá trị $H$, $q$ và cận dưới đều đúng (3456/24, 864/96, 1296/32, $\rho\ge9$, $H\ge2592$).

---

## Kể lại như sinh viên

*(Chỉ dựa vào mục "Mặt trang" của `s08-00` … `s08-07`. Mạch 8 không có hình nào.)*

### 1. Ý đồ của phần này

"Phần này đặt ba bài toán cạnh nhau: đếm từ, nhân ma trận với véc-tơ, nhân hai ma trận. Mỗi bài xem giả thiết nào giữ cho kết quả đúng và phải gửi bao nhiêu dữ liệu qua mạng. Phần này đi từ hai bảng tổng kết, tới bảng 'Vấn đề trung tâm', rồi một bài tập ở cấp 12, rồi câu hỏi tự kiểm tra, bài tập về nhà và tài liệu."

Ba chỗ tôi không kể lại được:
- **Vấn đề trung tâm là câu hỏi gì.** `s08-03` chỉ có tiêu đề và bảng "Gửi qua mạng", không nêu lại câu hỏi. **Không rút ra được từ trang chiếu (`s08-03`).**
- **Vì sao lượng gửi qua mạng là thứ cần giảm.** **Không rút ra được từ trang chiếu (`s08-00`, `s08-03`).**
- **"Khóa" của mỗi bài toán.** Lead `s08-00` hứa nói về "khóa", nhưng không trang nào ghi khóa của bài toán nào. **Không rút ra được từ trang chiếu (`s08-01`–`s08-03`).**

### 2. Từng thuật toán

| Thuật toán | Ý tưởng trong một câu | Các bước bằng lời | Vì sao giải được vấn đề | Khác thuật toán trước ở đâu |
|---|---|---|---|---|
| Đếm từ (`s08-01`, `s08-02`) | Mỗi khóa gọi REDUCE một lần trên danh sách của nó. | Không rút ra được từ trang chiếu (`s08-02`): chỉ có đầu vào "$n$ văn bản" và đầu ra $(w,c(w))$. | Một phần: hàng "tính đúng" của `s08-01` nêu ba giả thiết. Không rõ "phần rời nhau" là phần của gì, cũng không rõ bỏ giả thiết thì hỏng ra sao. | Thuật toán đầu tiên. |
| Combine (`s08-01`, `s08-03`) | Mỗi tác vụ Map gộp các cặp cùng từ trước khi gửi. Ý này đoán được nhờ "một cặp mỗi từ mỗi tác vụ" ở `s08-03`. | Gộp bằng $\oplus$ trong từng tác vụ, rồi gửi. | Gửi ít cặp hơn. Vì sao vẫn đúng: chỉ biết "$\oplus$ kết hợp, giao hoán", không có ví dụ. | So với đếm từ: gửi ít hơn. Không biết ít hơn bao nhiêu trên ví dụ. |
| Trung bình $(s,c)$ (`s08-02`) | **Không rút ra được từ trang chiếu (`s08-02`).** Không biết $s$, $c$ là gì, cũng không biết vì sao không gộp thẳng các trung bình. | Không rút ra được. | Không rút ra được. "$H\le m$" có đúng không khi không có Combine? | Không rút ra được. |
| Nhân ma trận–véc-tơ theo hàng (`s08-02`) | **Không rút ra được từ trang chiếu (`s08-02`, `s08-03`).** Tên "theo hàng" gợi ý khóa là hàng, nhưng không trang nào nói. | Không rút ra được. | Không rút ra được. | Không rút ra được. |
| Theo dải (`s08-02`, `s08-03`) | "Thêm $\beta$", đọc thêm $mN/\beta$. **Không rút ra được** dải là gì và vì sao cần (`s08-02`). | Không rút ra được. | Không thấy giới hạn mà dải sửa, vì bảng không có cột bộ nhớ. | $I$ nhỏ hơn bản theo hàng. Đó là điều duy nhất đọc được. |
| Một công việc (`s08-02`) | **Không rút ra được** khóa là gì (`s08-02`). | Không rút ra được. | Không rút ra được. | — |
| Nhóm hàng–cột (`s08-02`) | Có lẽ là gom nhiều hàng và nhiều cột về một nơi ("thêm $g$"). **Không rút ra được** từ trang. | Không rút ra được. | Không rút ra được. Bảng ghi $H$ theo $q$, đầu vào lại là $g$, và không có quan hệ $g$–$q$. | $H$ nhỏ hơn $2N^3$. Không biết điều kiện. |
| Hai công việc (`s08-02`, `s08-04`) | **Không rút ra được từ trang chiếu (`s08-02`).** Không biết công việc 1 làm gì, công việc 2 làm gì. | Không rút ra được. | Ở `s08-04`, 1296 có vẻ nhỏ hơn 2592. Trang không nói phép so sánh này có nghĩa gì. | `s08-04` có vẻ cho "nhóm" thắng (864 < 1296), nhưng trang không cảnh báo rằng hai số này ở hai $q$ khác nhau. |

### 3. Từng công thức chính

| Công thức (trang) | Tôi kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| $C=2\sum_i\ell_i$ (`s08-02`) | "Chi phí gấp đôi tổng gì đó của các văn bản." | Nghĩa của $\ell_i$; vì sao có hệ số 2 (do $I$ và $H$ bằng nhau) (`s08-02`). |
| $\sum_p\lvert\mathcal K(Z_p)\rvert\le H\le\lvert Z\rvert$ (`s08-01`) | "$H$ bị kẹp giữa hai số." | Nghĩa của $\mathcal K(Z_p)$ và $Z$; vế nào là tốt nhất, vế nào là xấu nhất; ví dụ "4 ≤ H ≤ 5" (`s08-01`). |
| $T_P=(n/P+P-2)\tau$ (`s08-01`) | "$n/P$ là phần việc của mỗi máy." | Phép tính đang đo là gì (cộng $n$ số); $P-2$ đến từ đâu; $\tau$; $P$ nào cho $T_P$ nhỏ nhất (`s08-01`). |
| $\rho\ge2N^2/q$ (`s08-01`) | "Có cận dưới cho một thứ gọi là $\rho$." | Nghĩa của $\rho$ và $q$; "hàng, cột đủ" là gì; cách đổi sang cận dưới của $H$ (`s08-01`, `s08-04`). |
| $H\le m$ (`s08-02`) | — | $m$ là số tác vụ Map hay gì khác; điều kiện "có Combine" (`s08-02`). |
| $I=n+mN$, $I=n+mN/\beta$ (`s08-02`, `s08-03`) | "Một phần tỷ lệ với $m$ và bị chia cho $\beta$." | $n$ đếm bản ghi của $A$; $mN$ là $m$ bản sao của $v$; bộ nhớ giảm còn $N/\beta$ (`s08-02`). |
| $2N^3$, $4N^4/q$, $3\sqrt2N^3/\sqrt q$ (`s08-02`, `s08-03`) | "$H$ giảm khi $q$ tăng." | Ba công thức nối với nhau thế nào ($2N^3$ là $4N^4/q$ tại $q=2N$); hai công việc ít hơn khi nào ($q<8N^2/9$) (`s08-02`, `s08-03`). |
| Bài tập `s08-04`: $288\cdot3$, $432\cdot3$, $288/9$ | Phép nhân thì đúng. | 288 và 432 là gì ($2N^2$ và $3N^2$); vì sao $H\ge2592$ (cần $H=\rho\cdot2N^2$); kết luận của bài (`s08-04`). |

**Tổng hợp:** em đọc được *kết quả*, nhưng không đọc được *vì sao*. Ở mỗi trang, phần còn thiếu là khóa, nghĩa của ký hiệu, giới hạn mà mỗi cải tiến sửa, và số của các ví dụ xuyên suốt.

---

## Kiểm trình tự NT-DSFA-14

Mạch 8 là mạch tổng kết, không có khái niệm mới, nên không phải đi đủ mười bước. Nhưng bảng tổng kết nên giữ lại dấu vết của các bước 1, 2, 8, 9 cho mỗi bài toán. Các chỗ lệch:

| # | Bước | Chỗ lệch | Trang |
|---|---|---|---|
| 1 | Bài toán (bước 1) | Câu hỏi trung tâm không được nêu lại. Bảng không có cột "khóa", tức nửa đầu của câu hỏi ("gom số hạng của mỗi tổng bằng khóa nào"). Lead hứa "khóa" mà không trang nào trả. | `s08-00`, `s08-03` |
| 2 | Ví dụ (bước 2) | Ba bảng không còn số nào của các ví dụ xuyên suốt (hai văn bản 5 còn 4; ma trận $4\times4$: 32 còn 24; $N=4$, $q=8$: 128 và 96). Mối nối giữa ví dụ và kết quả bị cắt. | `s08-01`–`s08-03` |
| 3 | Đánh giá (bước 8): bộ nhớ | Không có cột bộ nhớ, mà bộ nhớ ($N$ so với $N/\beta$; $q$) là lý do tồn tại của mạch 5 và mạch 7. | `s08-02` |
| 4 | Đánh giá: tốt nhất / xấu nhất | Hai vế của cận Combine chính là trường hợp tốt nhất và xấu nhất, nhưng không có nhãn. $T_P$ không ghi điểm nhỏ nhất $P=\sqrt n$ (có trong Tóm tắt chương). | `s08-01` |
| 5 | Đánh giá: bất biến, tính đúng | Có giả thiết, nhưng không có kết luận ("đầu ra không đổi") và không có hệ quả khi bỏ giả thiết. "Reduce không theo thứ tự" nên viết là "không phụ thuộc thứ tự". | `s08-01` |
| 6 | Cải tiến (bước 9) | Không thấy vòng lặp cải tiến: bảng không ghi cải tiến nào là của thuật toán nào và sửa giới hạn gì. Cột chi phí lẫn ba đại lượng $C$, $I$, $H$. | `s08-02` |
| 7 | Bài tập (bước 10) | Có `s08-04`, nhưng thiếu dòng kết luận. Bảng đặt ba $H$ ở ba $q$ khác nhau (24, 96, 32) mà không cảnh báo. Ghi chú chỉ rõ đây là bẫy, ở câu tự kiểm tra 2 của mục 7. | `s08-04` |
| 8 | Ứng dụng | **Đạt.** Không nêu lại ứng dụng. Dòng nối PageRank ở `s08-07` là liên kết sang bài sau, không phải ứng dụng. | — |
| 9 | Cài đặt, không mã | **Đạt.** | — |
| 10 | Bài tập cuối mạch của mạch khác | Mạch 3 và mạch 5 không có trang bài tập cuối mạch. `s08-06` bù bằng cách đưa 02.10, 02.11, 02.3, 02.13 sang bài về nhà. Đây là lệch ở mạch khác, chỉ ghi để điều phối viên biết. | `s08-06` |

---

## Góp ý theo trang

Mọi đề xuất dưới đây **giữ nguyên 8 trang** của mạch 8: không thêm trang, không bỏ trang. Phần giảng vẫn là 72 trang. Muốn có chỗ cho chữ mới thì đổi cột hoặc cắt chữ, cách làm ghi ở từng trang.

### `s08-00`: trang tiêu đề

Lead hiện tại hứa "khóa". Giữ lời hứa đó và thực hiện ở `s08-03`. Có thể sửa lead để nêu luôn câu hỏi: "Ba bài toán đặt cạnh nhau: khóa nào gom đủ số hạng, giả thiết nào giữ tính đúng, gửi bao nhiêu qua mạng."

### `s08-01`: Bảng tổng kết (giả thiết)

**Vấn đề.** Cột công thức chi phí trùng với `s08-02`. "Giả thiết không được bỏ" không cho biết bỏ thì sao. Ký hiệu $\mathcal K(Z_p)$, $\tau$, $\rho$, $q$ không được nhắc nghĩa. Lần cuối các ký hiệu này xuất hiện đã cách hơn năm trang (NT9).

**Đề xuất.** Đổi thành bảng `Kết quả | Giả thiết | Bỏ giả thiết thì`:

| Kết quả | Giả thiết | Bỏ giả thiết thì |
|---|---|---|
| mỗi khóa đúng một lần REDUCE | mỗi bản ghi thuộc đúng một phần; $h$ là hàm; Reduce không phụ thuộc thứ tự | chó tới hai tác vụ: hai cặp (chó, 1) |
| Combine giữ nguyên đầu ra | $\oplus$ kết hợp, giao hoán; Reduce là $\phi(\bigoplus L)$ | trung bình cục bộ 3 và 9 cho 6, không phải 5 |
| cộng $n$ số: $T_P=(n/P+P-2)\tau$, nhỏ nhất ở $P=\sqrt n$ | tải chia đều $P$ máy | $n=16$: $P=4$ cho $6\tau$ (bảng `s02-10`) |
| một công việc: $\tC\rho\ge2N^2/\tD q$ | reducer cần trọn hàng $i$ và trọn cột $k$ | hai công việc dùng tổng bộ phận, xuống dưới cận (`s08-04`) |

Chuyển công thức $\sum_p\lvert\mathcal K(Z_p)\rvert\le H$ sang `s08-02`. Phần đó bù cho số chữ của cột mới. Trang vẫn nên đủ trần 60, vì ô bảng chỉ tính từ có chữ cái.

### `s08-02`: Bảng tổng kết (tiếp)

**Vấn đề.** Cột "Đầu vào" và "Bảo đảm" ít thông tin: đầu ra của các bài toán đã nêu ở mạch 1. Cột "Chi phí" lẫn $C$, $I$, $H$. Không có cột khóa, không có cột bộ nhớ. Không thấy cải tiến nào sửa giới hạn nào. Hàng "trung bình" thiếu điều kiện "có Combine".

**Đề xuất.** Gom theo bài toán, mỗi đại lượng một cột (bỏ "Đầu vào" và "Bảo đảm"). Cột "Sửa giới hạn" làm hiện ra vòng cải tiến:

| Bài toán | Thuật toán | Khóa | Đọc $\tA I$ | Gửi $\tB H$ | Bộ nhớ hay $\tD q$ | Sửa giới hạn |
|---|---|---|---|---|---|---|
| đếm từ | cơ bản | từ | $\sum\ell_i$ | $\sum\ell_i$ | — | — |
| | có Combine | từ | $\sum\ell_i$ | $\ge\sum_p\lvert\mathcal K(Z_p)\rvert$ (tốt nhất) | — | cặp trùng trong tác vụ |
| trung bình | $(s,c)$, có Combine | $\kappa_0$ | $n$ | $\le m$ | — | trung bình cục bộ sai |
| $y=Av$ | theo hàng | $i$ | $n+mN$ | $n$ | $N$ | — |
| | theo dải | $i$ | $n+mN/\beta$ | $n$ | $N/\beta$ | $v$ vượt bộ nhớ |
| $AB$ | một công việc | $(i,k)$ | $2N^2$ | $2N^3$ | $q=2N$ | — |
| | nhóm | $(\hat\imath,\hat k)$ | $2N^2$ | $2gN^2=4N^4/q$ | $q=2N^2/g$ | $q$ lớn hơn $2N$ |
| | hai công việc | $(\hat\imath,\hat\jmath,\hat k)$, rồi $(i,k)$ | $2N^2$ | $3gN^2=3\sqrt2N^3/\sqrt q$ | $q=2N^2/g^2$ | cận một công việc |

Dưới bảng thêm một dòng "**Ký hiệu:**" ngắn: "$I$ đọc vào Map; $H$ gửi tới Reduce; $q$ số giá trị một reducer nhận." Dòng này bù cho chỗ thiếu ở ý 3 phần Kể lại.

### `s08-03`: Vấn đề trung tâm

**Vấn đề.** Câu hỏi không được nêu lại. Không có khóa. Các công thức lặp lại `s08-02`. Cột "Gửi qua mạng" chứa cả lượng đọc ("đọc thêm $mN/\beta$"). Thiếu điều kiện hai công việc tốt hơn ($q<8N^2/9$). Trang không có hình.

**Đề xuất.**
- Dòng đầu trang: "**Câu hỏi:** khóa nào gom đủ số hạng của mỗi tổng, và phải gửi bao nhiêu?"
- Thêm hình `gom-theo-khoa-tong-ket-slide.svg`: ba ô ngang, mỗi ô một fragment (thay ba hàng bảng hiện nay). Chỉ ghép lại hình đã vẽ ở `s01-08`, `s04-02`, `s07-05`/`s06-02`, không cần dữ liệu mới.
  - **Ô 1, "đếm từ":** máy 1 "mèo chó mèo", máy 2 "chó chim". Hai mũi tên (chó, 1) từ hai máy hội về hộp "chó: 2" có viền đậm. Nhãn khóa "từ". Dòng số: "$H$: 5; Combine: 4".
  - **Ô 2, "$y=Av$":** ma trận $4\times4$, hàng 4 tô viền. Bốn tích 1, 2, 0, 8 về hộp "khóa 4: 11". Nhãn khóa "hàng $i$". Dòng số: "$I$: 32; hai dải: 24".
  - **Ô 3, "$AB$":** lưới ô, ô $(1,1)$ tô viền, nhận hàng 1 của $A$ và cột 1 của $B$. Nhãn khóa "ô $(i,k)$". Dòng số: "cùng $q=8$: 128 và 96".
  - Nhãn ≤ 5 âm tiết. Phần đổi tô bằng viền đậm, không dùng `term-a` … `term-d`.
- Dưới hình là bảng ba hàng `Bài toán | Gửi $\tB H$ | Điều kiện`, ô chủ yếu là công thức:

| Bài toán | Gửi $\tB H$ | Điều kiện |
|---|---|---|
| đếm từ | một cặp mỗi từ mỗi tác vụ | có Combine |
| $y=Av$ | $n$ | dải khi $v$ vượt bộ nhớ |
| $AB$ | $\ge4N^4/q$ hoặc $3\sqrt2N^3/\sqrt q$ | hai công việc ít hơn khi $q<8N^2/9$ |

- Trang có hình thì trần 30. Câu hỏi khoảng 14 từ, ô bảng khoảng 15 từ có chữ cái, nên vừa trần nếu người viết deck đo lại.

### `s08-04`: Bài tập tổng hợp, cấp 12

**Vấn đề.**
- 288 và 432 xuất hiện mà không có nguồn gốc.
- Hàng "một công việc" không dùng $g=3$, sinh viên sẽ thắc mắc.
- Ba $H$ nằm ở ba $q$ khác nhau, mà không có lời cảnh báo.
- Fragment 4 cho $H\ge2592$ nhưng không nói đó là cận ở $q=32$ và đem so với gì.
- Không có dòng kết luận.

**Đề xuất.**
1. Thêm cột công thức vào bảng, và tách $H$ của hai công việc thành hai phần:

| Thuật toán | Công thức | $\tB H$ | $\tD q$ |
|---|---|---|---|
| một công việc | $2N^3$ | 3456 | 24 |
| nhóm, $g=3$ | $2gN^2$ | 864 | 96 |
| hai công việc, $g=3$ | $2gN^2+gN^2$ | $864+432=1296$ | 32 |

   Thêm dòng nhắc: "$2N^2=288$ phần tử; $H=\rho\cdot2N^2$." Fragment 4 khi đó tự suy được: $9\cdot288=2592$.
2. Thêm fragment 5, "**Kết luận:**": "Cùng $q=32$, mọi thuật toán một công việc gửi ít nhất 2592; hai công việc gửi 1296, bằng một nửa." Đây là câu trả lời có điều kiện của bài toán thứ ba.
3. **Hình** `h-theo-q-cap12-slide.svg`, đặt ở cột phải:
   - Trục hoành $q$ (20–110), trục tung $H$ (0–3600).
   - Đường cong liền $H=4N^4/q=82944/q$, nhãn "cận một công việc".
   - Ba điểm hiện theo ba fragment hàng bảng: ● $(24,3456)$ "một công việc" và ● $(96,864)$ "nhóm", cả hai nằm **đúng trên** đường cong; ★ $(32,1296)$ "hai công việc" nằm **dưới** đường cong.
   - Fragment 4 thêm đường đứng nét đứt tại $q=32$ cắt đường cong ở 2592, và mũi tên hai đầu từ 1296 tới 2592, nhãn "một nửa".
   - Hình cho thấy ngay vì sao không được so 864 với 1296: hai điểm nằm ở hai $q$ khác nhau.
4. Về số chữ: thêm hình thì trần là 30, trang hiện ước 39. Rút câu hỏi còn "$N=12$, $g=3$: $H$, $q$ của ba thuật toán; cận dưới ở $q=32$." Nếu vẫn vượt, bỏ cột $q$ của bảng, vì $q$ đã là trục hoành.
5. Về thời gian: tổng kết có 8 phút. Nên để sinh viên tự tính một hàng (hai công việc) và cận dưới trong khoảng 2 phút, các hàng còn lại hiện theo fragment.

### `s08-05`: Câu hỏi tự kiểm tra

- Câu 3, "bộ nhớ $10^5$", dễ hiểu là $10^5$ byte. Sửa thành "mỗi máy giữ $10^5$ thành phần của $v$: $\beta$ nhỏ nhất, $I$?". Số chữ đang đúng 40, nên bù bằng cách rút câu 1 ("Đọc $A$, $v$ bằng $m$ tác vụ: mấy lần truyền khối?"; $F_A$, $F_v$ là ký hiệu, tính 1 mỗi cái).
- Lời giải chỉ có ở ghi chú diễn giả (NT15). Nên thêm một dòng trỏ tới "Lời giải câu hỏi ôn cuối chương" trong ghi chú bài giảng, để sinh viên tự kiểm tra sau buổi học.

### `s08-06`: Bài tập về nhà

- Nhãn "(trên lớp)" đang dùng cho hai nghĩa: bài cuối mạch trong phần giảng, và bài ở recitation. Riêng "02.14 (trên lớp: câu b, c)" là bài tổng hợp ở `s08-04`. Đề xuất ghi rõ: "(trang bài tập)", "(recitation)", "02.14: b, c ở Tổng kết".

### `s08-07`: Tài liệu tham khảo

Đạt. Dòng nối sang Bài 03 (PageRank lặp phép nhân ma trận–véc-tơ) rất tốt cho mạch dẫn dắt.

---

## Ngân sách trang

| Thay đổi | Trang | Thêm / bỏ |
|---|---|---|
| Đổi cột `s08-01`, chuyển công thức Combine sang `s08-02` | `s08-01`, `s08-02` | 0 |
| Hình ba ô và câu hỏi ở `s08-03` | `s08-03` | 0 |
| Hình $H$ theo $q$, cột công thức, kết luận ở `s08-04` | `s08-04` | 0 |
| Sửa chữ `s08-05`, `s08-06` | — | 0 |
| **Tổng mạch 8** | | **8 trang, phần giảng giữ 72** |

---

## Chấm điểm

Mục 15 của storyboard chung miễn tiêu chí "Hiểu trực quan thuật toán" cho mạch 8, nhưng tôi vẫn chấm theo yêu cầu. Mục Kể lại như sinh viên không làm được đầy đủ: ý đồ thiếu câu hỏi trung tâm và khóa; ý tưởng của sáu trên tám thuật toán và nghĩa của hầu hết công thức không rút ra được. Vì vậy ba tiêu chí bị chặn đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 6,0 |
| Hiểu trực quan thuật toán | 4,5 |
| Mạch dẫn dắt | 6,5 |
| Trực quan hóa | 3,5 |
| Liên kết ví dụ–toán | 5,0 |
| Cân bằng trực giác–chứng minh | 6,0 |
| Từ lý thuyết đến thuật toán | 6,0 |
