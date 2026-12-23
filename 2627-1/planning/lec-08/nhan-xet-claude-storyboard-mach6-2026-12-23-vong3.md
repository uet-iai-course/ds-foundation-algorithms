# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 7,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Tôi đã đọc xong storyboard, nhận xét trước, phần chung và các mục liên quan trong ghi chú. Báo cáo ở dưới.

# Rà soát storyboard mạch 6 "Tổng kết", Bài 08: bản sau vòng 2 (`lec08-s06-00` … `lec08-s06-06`)

**Tóm tắt:** vòng này sửa được phần lớn năm chỗ mà lần trước sinh viên không kể lại được. Các đề xuất B1–B4 đã được thực hiện gần đủ. Còn hai chỗ làm sinh viên hiểu sai thuật toán:

- **Hàng HỒ-CHỨA** thiếu bước *nạp hồ*.
- **Hàng ngưỡng giảm dần** viết "bỏ thùng lớn nhất", câu này mơ hồ. Hàng này cũng không còn nói $\tau$ được hạ.

Ngoài ra có một chỗ mất so với bản trước: ý "tại $k^*$ nửa mảng là bit 1" đã bị bỏ, và $\beta^*$ vẫn là hộp đen. Mọi đề xuất dưới đây giữ nguyên 7 trang.

---

## Kể lại như sinh viên

*Chỉ dựa vào mục "Mặt trang" của bảy trang và hình H17.*

### 1. Ý đồ của phần này

Phần này trả lời câu hỏi "đọc mỗi bộ một lần thì giữ gì?" cho hai việc đã theo suốt bài: đo tỷ lệ lặp của người dùng và lọc thư theo danh sách địa chỉ. Phải chọn giữ gì vì không giữ được toàn bộ dữ liệu. Dòng có $3\cdot10^9$ bộ mà mẫu chỉ được $\le10^8$ bộ; danh sách $S$ từ 20 GB mà mảng chỉ có 1 GB (H17). Mạch đi theo thứ tự sau:

1. Đáp số (`s06-01`): tỷ lệ lặp thì giữ trọn khóa, lọc thư thì chỉ giữ bit.
2. Hai bảng, mỗi bảng một bài toán; hàng dưới sửa giới hạn của hàng trên (`s06-02`, `s06-03`).
3. Một bài chọn khóa, cấu trúc, tham số (`s06-04`), rồi câu hỏi tự kiểm tra (`s06-05`).

- **Kể lại được:** câu hỏi trung tâm, hai việc, cỡ dữ liệu so với cỡ trạng thái, cái giá ở mỗi bên (chỉ $1/30$ số người được giữ trọn; $21\,600$ trên $10^6$ thư lạ phải tra đĩa), thứ tự của mạch.
- **Chưa cân hai vế (`s06-01`):** dòng lọc thư có vế bảo đảm ("không loại nhầm"), dòng tỷ lệ lặp thì không. Vì sao giữ trọn khóa thì đo đúng: **không rút ra được từ trang chiếu** (`s06-01`). Hàng 1 của `s06-02` ghi "lệch: $1/29$ thay $1/2$" nhưng không nói đó là số của ai, cũng không nói vì sao lệch (cặp truy vấn lặp bị tách).

### 2. Từng phương pháp

| Phương pháp | Ý tưởng, các bước bằng lời | Vì sao giải được vấn đề | Khác phương pháp trước ở đâu |
|---|---|---|---|
| Khuôn ba thủ tục, GIÁ-TRỊ-LỚN-NHẤT | **Không rút ra được từ trang chiếu** (`s06-00`, `s06-05`). Tên cột "Cập nhật", "Trạng thái" của `s06-02` gợi hai trong ba thủ tục; "trả lời" và bất biến $M=\max$ không có trên trang nào. | — | — |
| Lấy mẫu từng bộ | Gặp bộ nào cũng tung đồng xu, giữ với xác suất $\eta$; cỡ mẫu kỳ vọng $\eta r$. | Không giải được: "lệch". Lệch vì đâu thì **không rút ra được** (`s06-02`). | Điểm xuất phát. |
| LẤY-MẪU-THEO-KHÓA | Băm khóa; giữ bộ khi số thùng nhỏ hơn $a$. | Cùng khóa thì cùng giá trị băm, nên các bộ của một người cùng được giữ hoặc cùng bị bỏ ("trọn khóa"). Mỗi khóa có mặt với xác suất $a/b$; cần $h$ cố định và đều. **Kể được.** | Quyết định theo khóa, không theo bộ. Giới hạn: "cỡ tăng theo $r$". |
| LẤY-MẪU-NGƯỠNG-GIẢM | Giữ khi $h(\kappa)\le\tau$; khi vượt kho $G$ thì "bỏ thùng lớn nhất". | Cỡ mẫu $\le G$ và vẫn trọn khóa. Nhưng "thùng lớn nhất" có thể đọc thành *thùng đông nhất* chứ không phải *thùng có số lớn nhất*. Trang không nói $\tau$ hạ xuống, cũng không nói bộ đến sau thuộc thùng đã bỏ có được nhận lại không. **Không rút ra được** (`s06-02`). | Sửa "cỡ tăng theo $r$". Cái giá: "An (3 bộ) $1/3$, Bình $1/2$". Mình đoán được là khóa nhiều bộ ít có mặt hơn, nhưng trang không ghi Bình có mấy bộ. |
| HỒ-CHỨA (theo bộ) | Có $s$ ô; với bộ thứ $r$ rút đều $j$ từ 1 đến $r$; $j\le s$ thì thay ô $j$. | Mỗi bộ có mặt với xác suất $s/r$, luôn đúng $s$ ô. Nhưng đọc đúng theo chữ thì khi $r\le s$, bộ thứ 2 có thể rút $j=1$ và đè ô 1, nên hồ không bao giờ đầy. Bước *nạp hồ* **không rút ra được** (`s06-02`), và chữ hiện tại dẫn tới cách hiểu sai. | Viền và chữ "(theo bộ)" cho thấy đây là câu hỏi khác. Kể được. |
| XÂY-BLOOM, KIỂM-TRA-BLOOM | Xây: mỗi khóa bật $k$ bit. Kiểm tra: $k$ bit đều là 1 thì cho qua, không thì loại. | Không xóa bit và dùng cùng các $h_i$, nên khóa trong tập luôn thấy đủ $k$ bit 1, tức không âm giả. Dương giả xấp xỉ $p(k)$ dưới mô hình phi tiêu; bộ nhớ $n=\beta m$ bit; tối đa $k$ phép băm. **Kể được.** | Bài toán khác. Vì sao chấp nhận dương giả: hiểu được một phần nhờ "không loại nhầm" và "tra đĩa" (`s06-01`). |
| CHỌN-K | So $p$ tại hai số nguyên kề $k^*$. | "$p$ giảm rồi tăng" nên chỉ cần so hai số. **Kể được.** Vì sao $k^*=\beta\ln2$ thì **không rút ra được** (`s06-03`). Bản trước có "nửa mảng bit 1", bản này đã bỏ. | Chọn $k$ thay vì cho sẵn. |
| ĐỊNH-CỠ-BLOOM | Làm tròn lên, chọn $k$, kiểm lại; "thiếu" thì $\beta+1$. | Ba bước và nhánh lặp kể được. "Làm tròn *cái gì* lên" phải tự đoán từ công thức $\beta^*$; "thiếu" phải tự hiểu là $p>p_0$. | Đi ngược: cho trước $p_0$, tìm $\beta$. |
| Hàng 3 `s06-04` (chạy tay) | *làm tròn lên* $6{,}24$ thành 7; *chọn k* giữa 4 và 5 bằng cách so $p$; *kiểm lại* $0{,}0347\le0{,}05$, $n=7\cdot10^6$ bit. | **Làm lại được.** Tên bước trùng ô ĐỊNH-CỠ-BLOOM. Chỉ cần tự thấy $\ln20=\ln(1/0{,}05)$. | — |

### 3. Từng công thức

- **$\mathbb E=\eta r$, $\mathbb E=ar/b$, $\le G$, $s$ ô** (`s06-02`): đây là cỡ trạng thái. Có $\mathbb E$ là kỳ vọng, không có $\mathbb E$ là chặn chắc chắn. $ar/b$ là $r$ bộ, mỗi bộ có mặt với xác suất $a/b$. **Kể được.** Thời gian mỗi bộ thì không có.
- **$h(\kappa)<a$, $h(\kappa)\le\tau$, $s/r$:** **kể được.**
- **$p(k)=(1-e^{-k/\beta})^k$** (`s06-03`): (1) là tỷ lệ bit 1, tức xác suất một bit thử là 1; (2) là số bit thử, và cả $k$ bit đều phải là 1 nên lấy lũy thừa $k$. Khi $k$ tăng, (2) làm $p$ nhỏ đi còn (1) làm $p$ lớn lên; từ đó đọc được vì sao $p$ "giảm rồi tăng". **Kể được.** Đây là chỗ sửa tốt nhất của vòng này.
- **$\beta=n/m$:** đọc được qua "$n=\beta m$" và "10 bit". Chữ "bit mỗi khóa" không còn trên trang. Hiểu được một phần.
- **$k^*=\beta\ln2$:** **không rút ra được từ trang chiếu** (`s06-03`).
- **$\beta^*=\ln(1/p_0)/(\ln2)^2$:** **không rút ra được từ trang chiếu** (`s06-03`). Mình chỉ áp được như hộp đen; vì sao có $\ln(1/p_0)$ và vì sao bình phương $\ln2$ thì không biết.

**Những chỗ cần sửa trước hết** (xếp theo mức gây hiểu sai):

1. `s06-02` HỒ-CHỨA: thiếu *nạp hồ*. Chữ hiện tại mô tả sai thuật toán khi $r\le s$.
2. `s06-02` ngưỡng giảm: "thùng lớn nhất" mơ hồ, mất $\tau\leftarrow c-1$, mất số bộ của Bình.
3. `s06-03`: mất trực giác của $k^*$; $\beta^*$ không có nghĩa từng thành phần.
4. `s06-03` ĐỊNH-CỠ-BLOOM: "làm tròn lên" không có $\beta^*$; chữ "thiếu" mơ hồ.
5. `s06-01`: dòng tỷ lệ lặp không có vế bảo đảm.
6. Khuôn ba thủ tục vẫn không có trên trang nào của mạch (`s06-00` keys, `s06-05` câu 3). Mức ưu tiên thấp, xem C5.

---

## Đề xuất của vòng trước: đã làm gì, làm tốt đến đâu

| Đề xuất | Trạng thái | Đánh giá |
|---|---|---|
| B1 `s06-01` | **Đã làm.** Câu hỏi lên tiêu đề. Có hai dòng "giữ gì", "trọn khóa", "chỉ giữ bit", "không loại nhầm", "từ 20 lần". H17 có nhãn "giữ trọn: 1/30 số người". | Tốt: tầng 3 của hai cột giờ song song (phần người đo được, phần thư phải tra đĩa). Còn thiếu vế bảo đảm ở dòng 1 (C1). |
| B2 `s06-02` | **Làm phần lớn.** Có tiêu đề theo bài toán, cột "Cập nhật/Trạng thái", "mỗi khóa $a/b$", "An (3 bộ) $1/3$". Hàng HỒ-CHỨA có viền, nền nhạt và "(theo bộ)". Cột trạng thái dùng $\mathbb E$, cách này gọn hơn đề xuất "luôn". Ô giới hạn tô nền nhạt. | Ba chỗ chưa đạt: (a) "bỏ thùng lớn nhất" mất ý "hạ $\tau$" và mơ hồ; (b) "Bình (1 bộ)" bị bỏ, "An" ở hàng 1 không được thêm; (c) phần bù số đếm (tiêu đề cột "Không được bỏ") không làm và thời gian mỗi bộ mất hẳn. Riêng việc thiếu *nạp hồ* là lỗi vòng trước bỏ sót, không phải lỗi sửa. |
| B3 `s06-03` | **Làm phần lớn, có một chỗ mất.** Tiêu đề, "cùng $h_i$", "$n=\beta m$; $\le k$ băm", "$p$ giảm rồi tăng", "thiếu: $\beta+1$" đều có. Ngoặc dưới của $p(k)$ được đưa ra công thức hiển thị kèm chú giải; cách này tốt hơn đặt trong ô. | Mất: "nửa mảng bit 1" (có ở bản trước), "$\beta^*$" trong "làm tròn lên", "bit mỗi khóa" của $\beta$. Không thêm "$\beta=8,k=6$: $0{,}0216$"; chấp nhận được vì `s06-01` đã có $21\,600$. |
| B4 `s06-04` | **Đã làm đủ.** Có tên bước, phép thay số, câu hỏi chung đã rút, `CELL6`, "kho $1\,000$". | Trang tốt nhất của mạch. |
| B5, B7 | Không cần sửa. | — |
| B6 `s06-05` | Giữ ba câu. | Câu 3 vẫn chỉ dựa vào hai tên cột (C5). |
| Màu NT32 | Giữ: `\tA`, `\tC`, `\tD` trong bảng. | Ổn. |

---

## Kiểm trình tự NT-DSFA-14 (mạch tổng kết phản chiếu mười bước của mạch 1–5)

| # | Bước | Chỗ lệch còn lại | Trang |
|---|---|---|---|
| 1 | Bài toán | Đã có câu hỏi và đáp số có số. Dòng tỷ lệ lặp thiếu vế bảo đảm. | `s06-01` |
| 2 | Ví dụ | Không lệch: số của Tình huống 08.1, 08.2; bài tính mới ở `s06-04`. | — |
| 3 | Ứng dụng | Không lệch. Hệ thống thật chỉ có trong tài liệu (`s06-06`). Hai tình huống ở `s06-01` là ví dụ chạy suốt bài, không phải ứng dụng giới thiệu lại. | — |
| 4 | Tính chất của bài toán | Bài toán 1: hàng "từng bộ: lệch", nhưng không nói vì sao. Bài toán 2: "8 bit không đủ để luôn đúng, nên chọn sai một phía" chỉ hiện gián tiếp qua "không loại nhầm" và "tra đĩa". Đây là lựa chọn có lý do (trần 60), chấp nhận được. | `s06-02`, `s06-01` |
| 5 | Ý tưởng | Ngưỡng giảm: ý "bỏ trọn giá trị băm lớn nhất, hạ $\tau$" bị viết mơ hồ. Hồ chứa: thiếu *nạp hồ*. $k^*$: mất "nửa mảng bit 1". | `s06-02`, `s06-03` |
| 6 | Mã giả, chạy tay | Hàng 3 `s06-04` gọi đúng tên bước. Ô ĐỊNH-CỠ-BLOOM thiếu đối tượng của bước 1 ($\beta^*$). | `s06-03` |
| 7 | Cài đặt | Không có trên mạch tổng kết, chấp nhận được. Cột giả thiết mang được ý cài đặt ("$h$ cố định", "cùng $h_i$"). | — |
| 8 | Đánh giá | Bộ nhớ đã tách kỳ vọng với chặn chắc chắn. **Thời gian mỗi bộ mất ở `s06-02`** ($O(1)$, $O(\log G)$ khấu hao), trong khi `s06-03` có. Bất biến không được gọi tên. Ở hàng 2, 3 của `s06-03`, cột "Chi phí" chứa ví dụ ("$\beta=8$: $k=6$"), không chứa chi phí. | `s06-02`, `s06-03` |
| 9 | Cải tiến | Bài toán 1: chuỗi rõ, hồ chứa được tách riêng. Bài toán 2: chuỗi chỉ đọc ngầm qua "$p(k)$", "giảm rồi tăng", "$p_0$"; không có tô cặp giới hạn và cách sửa như `s06-02`. | `s06-03` |
| 10 | Bài tập cuối mạch | `s06-04` tốt; `s06-05` ổn. | — |
| — | Thuật toán phụ | GIÁ-TRỊ-LỚN-NHẤT chỉ có ở câu 3 `s06-05`; khuôn ba thủ tục không có trên mặt trang. Lệch nhẹ so với keys của `s06-00`. | `s06-00`, `s06-05` |
| — | Thứ tự trong mạch | Đúng: vấn đề, hai bảng, bài tổng hợp, tự kiểm tra, tài liệu. | — |

---

## Đề xuất theo trang

Số đếm theo quy tắc mục 2 của `storyboard-chung.md`: trong ô bảng chỉ tính từ có chữ cái; KaTeX trong ô và công thức hiển thị không tính. Người dựng deck đo lại bằng `deck_lint.py`.

### C1. `s06-01`: cho dòng tỷ lệ lặp vế bảo đảm, song song với dòng lọc thư

- Dòng 2: "Tỷ lệ lặp: giữ trọn khóa (ngưỡng giảm); ai có mặt đo đúng." (+2). Câu này đúng với ghi chú: với mỗi người có mặt, tỷ lệ trên mẫu bằng tỷ lệ thật. Nó không nói quá thành "không lệch", vì trung bình trên mẫu vẫn nghiêng về người gõ ít. Nhãn "giữ trọn: 1/30 số người" của H17 cho biết "ai có mặt" là bao nhiêu người.
- Dòng 3: "Lọc thư: chỉ giữ bit (Bloom); không loại nhầm." Bỏ $k=6$ (−1), vì $k=6$ đã có ở `s06-03`.
- Dòng khẳng định: "Trạng thái nhỏ hơn dữ liệu $\ge20$ lần." (−1).
- Tổng vẫn 30/30. H17 giữ nguyên.

### C2. `s06-02`: sửa hai hàng mô tả sai hoặc mơ hồ, đưa thời gian vào

Bảng đề xuất:

| Thuật toán | Cập nhật | Bảo đảm, giới hạn | Không được bỏ | Trạng thái |
|---|---|---|---|---|
| từng bộ | xác suất $\eta$ | lệch: An $1/29$ thay $1/2$ | — | $\mathbb E=\eta r$ · $O(1)$ |
| LẤY-MẪU-THEO-KHÓA | $h(\kappa)<\tA a$ | trọn khóa, mỗi khóa $\tA a/b$; cỡ tăng theo $r$ | $h$ cố định, đều (một ô gộp hai hàng) | $\mathbb E=\tA ar/b$ · $O(1)$ |
| LẤY-MẪU-NGƯỠNG-GIẢM | $h(\kappa)\le\tA\tau$; vượt $G$: bỏ mọi bộ có $h=c_{\max}$, $\tA\tau\gets c_{\max}-1$ | trọn khóa; An (3 bộ) $1/3$, Bình (1 bộ) $1/2$ | (gộp) | $\le G$ · $O(\log G)$ |
| HỒ-CHỨA (theo bộ) | $r\le\tD s$: nạp; sau: rút $j\le r$, $j\le\tD s$: thay ô $j$ | $\tD s/r$ mỗi bộ; không trọn khóa | $j$ đều, độc lập | $\tD s$ ô · $O(1)$ |

Thay đổi số đếm:

- tiêu đề cột "Giả thiết không được bỏ" thành "Không được bỏ": −2 (lead của `s06-00` đã nói "giả thiết");
- gộp ô "$h$ cố định, đều" cho hàng 2 và 3: −2. Xác suất $1/3$, $1/2$ cũng cần $h$ đều, nên gộp vẫn đúng;
- hàng 3, cột cập nhật: 0;
- "(1 bộ)": +1;
- hàng HỒ-CHỨA thêm "nạp", "sau": +2;
- "An" ở hàng 1: +1.

Tổng vẫn 60/60. Các $O(\cdot)$ viết bằng KaTeX nên không tốn số đếm, và lấp đúng chỗ hụt "thời gian" của bước 8.

**Trực quan tĩnh (thay cho việc tô cả ô):** tô theo cặp, mỗi cặp một kiểu nền hoặc viền, kèm nhãn chữ, không dùng mũi tên (NT18):

- "lệch" (hàng 1) với "$h(\kappa)<a$" (hàng 2);
- "cỡ tăng theo $r$" (hàng 2) với "vượt $G$: bỏ…" (hàng 3).

Ô "An $1/3$, Bình $1/2$" (hàng 3) và ô "không trọn khóa" (hàng 4) cùng viền đứt. Hai ô này là hai mặt của một giới hạn không sửa được dưới kho cố định. Cách tô này cho sinh viên đọc được kết luận của mạch 3 mà không tốn thêm chữ.

### C3. `s06-03`: kể lại trực giác của $k^*$ và $\beta^*$ bằng công thức hiển thị

- Công thức hiển thị (không tính số đếm), hai dòng `aligned`:
  - dòng 1: $p(\tC k)=\bigl(\underbrace{1-e^{-\tC k/\beta}}_{(1)}\bigr)^{\underbrace{\tC k}_{(2)}}$;
  - dòng 2: $\tC{k^*}=\beta\ln2:\ \underbrace{1-e^{-\tC{k^*}/\beta}}_{(1)}=\tfrac12,\ p=2^{-\tC{k^*}};\qquad 2^{-\tC{k^*}}=p_0:\ \beta^*=\dfrac{\log_2(1/p_0)}{\ln2}=\dfrac{\ln(1/p_0)}{(\ln2)^2}$.
- Sinh viên kể lại được cả chuỗi: tại $k^*$ nửa mảng là bit 1; mỗi bit thử lọt với xác suất $1/2$; cần $\log_2(1/p_0)$ bit thử để chạm $p_0$; mỗi bit thử tốn $1/\ln2$ bit mỗi khóa. Ý 3 phần kể lại khi đó làm được đủ.
- Chú giải: "(1) tỷ lệ bit 1 · (2) số bit thử · $\beta$: bit mỗi khóa" (+4).
- Hàng ĐỊNH-CỠ-BLOOM, cột việc: "làm tròn $\beta^*$ lên, chọn $\tC k$, kiểm lại; $p>p_0$: $\beta+1$" (−1; "thiếu" thành điều kiện KaTeX). Cột chi phí: "$p_0=0{,}01$: 10 bit, $\tC k=7$" (0).
- Cột giả thiết: đổi tiêu đề thành "Không được bỏ" (−2); gộp "phi tiêu" của hàng 2, 3 (−2). Tổng ≈ 59/60.
- Tô theo cặp như `s06-02`: "$\approx p(\tC k)$" (hàng 1) với "so $p(\lfloor\tC{k^*}\rfloor)$, $p(\lceil\tC{k^*}\rceil)$" (hàng 2); "$\tC{k^*}=\beta\ln2$" ($\beta$ cho sẵn) với "làm tròn $\beta^*$ lên" (hàng 3). Chuỗi cải tiến của bài toán 2 khi đó hiện ra như ở bài toán 1.

### C4. `s06-04`: chỉnh nhỏ

- Ô yêu cầu hàng 1: "số người mỗi truy vấn, kho $G$" (6 chữ, `CELL6`). Câu này nói rõ đại lượng cần đo; "người gõ mỗi truy vấn" có thể đọc thành danh sách người.
- Fragment *làm tròn lên*: "$\beta^*=\ln(1/0{,}05)/(\ln2)^2=\ln20/(\ln2)^2\approx6{,}24$" (KaTeX trong ô, không tốn số đếm).
- Rủi ro thời lượng: 8 phút cho 7 trang, trong khi trang này yêu cầu sinh viên tự làm trước năm lượt hiện. Cần ưu tiên thời gian cho hàng 3, hai bảng thì đi nhanh.

### C5. `s06-05`, `s06-00`

- Giữ ba câu. Sau C2, câu 2 có chỗ dựa rõ ở viền đứt "không trọn khóa".
- Câu 3 là câu nhớ lại mạch 1; NT15 cho phép. Nếu muốn khuôn ba thủ tục hiện trên mạch 6 mà không thêm chữ, cách rẻ nhất là thêm vào ghi chú diễn giả của `s06-02` một câu nối các cột "Cập nhật/Trạng thái" với KHỞI-TẠO, CẬP-NHẬT, TRẢ-LỜI. Thêm chữ trên mặt trang `s06-05` sẽ vượt trần 40.
- `s06-00`, `s06-06`: không cần sửa.

---

## Ngân sách trang

Không đề xuất nào thêm trang: mạch 6 vẫn 7 trang, phần giảng vẫn 72 trang (NT-DSFA-16). Ba trang sát trần sau khi sửa:

| Trang | Số đếm sau sửa | Trần |
|---|---|---|
| `s06-01` | 30 | 30 |
| `s06-02` | 60 | 60 |
| `s06-03` | ≈ 59 | 60 |

Mỗi chỗ thêm đều đã kèm chỗ bớt.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
