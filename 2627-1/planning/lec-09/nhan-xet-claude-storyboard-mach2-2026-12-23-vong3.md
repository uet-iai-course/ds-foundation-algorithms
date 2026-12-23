# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `216ee54` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 2 (Bài 09), vòng sau chỉnh sửa: Flajolet–Martin

Trong báo cáo, `s02-mm` là viết tắt của `lec09-s02-mm`. Các số liệu tôi đã tính lại: bảng vết `s02-06`; bảng `s02-04`; $(1-2^{-8})^{1000}\approx0{,}020$; $1-(1-2^{-12})^{1000}\approx0{,}217$; tám cột của H6 (0,020; 0,122; 0,235; 0,237; 0,170; 0,102; 0,056; 0,059); $\lceil\log_2 66\rceil=7$. Tất cả đều đúng.

---

## 1. Kể lại như sinh viên

*Chỉ dựa vào "Mặt trang" và hình dự kiến của `s02-00` đến `s02-12`.*

### 1.1 Ý đồ của phần này

Em cần đếm số phần tử khác nhau trên một dòng mà không giữ lại các phần tử. `s02-01` nói rằng thuật toán tất định mà luôn trả đúng thì có lúc phải giữ ít nhất $\lvert\mathcal U\rvert$ bit. Vì vậy muốn ít bộ nhớ hơn thì phải chấp nhận sai và dùng băm ngẫu nhiên.

Mạch đi theo các bước sau:
- Flajolet–Martin băm từng phần tử, chỉ nhớ đuôi 0 dài nhất $R$ (7 bit), rồi trả $2^R$.
- Chạy tay trên dòng mười lăm phần tử ra 4, đúng bằng $d$.
- Chứng minh $R$ chỉ phụ thuộc tập phần tử đã gặp.
- Cận xác suất cho trường hợp ước lượng lệch quá $\lambda$ lần. Với $d=1\,000$, $\lambda=4$, giá trị đúng là 0,763, còn định lý chỉ bảo đảm 0,615.
- Cuối mạch: năm hàm băm khác cho 4, 2, 8, 16, 4, tức một hàm băm dao động mạnh.

**Kể được trọn.** Chỉ có một chỗ hụt: mặt trang mạch 2 không nhắc độ lớn của $\lvert\mathcal U\rvert$ bit (512 MiB của mạch 1). Vì vậy câu "vì sao cần giải quyết" phải dựa vào trí nhớ từ mạch 1.

### 1.2 Các phương pháp và thuật toán

**(a) Lập luận chuồng bồ câu (`s02-01`, `s02-02`)**
- *Ý tưởng:* số tập con nhiều hơn số trạng thái, nên có hai tập khác nhau dùng chung một trạng thái.
- *Từng bước:*
  - Nếu hai tập khác cỡ, thuật toán trả cùng một số cho hai đáp số khác nhau, nên sai ngay.
  - Nếu cùng cỡ ($\{a,b\}$ và $\{b,c\}$ trên H4), đọc thêm $a$ thì đáp số đúng là 2 và 3. Thuật toán chỉ trả được một số, nên một trong hai sai.
- **Đã kể được cả hai trường hợp**, đây là chỗ sửa tốt.
- Còn hụt một chút. **Không rút ra được từ trang chiếu (`s02-02`):** vì sao "ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái". Đây là giả sử phản chứng (trạng thái dưới $\lvert\mathcal U\rvert$ bit), nhưng mặt trang không ghi.

**(b) Flajolet–Martin (`s02-03` đến `s02-07`)**
- *Ý tưởng:* đuôi 0 dài $\ell$ rất hiếm, phải có cỡ $2^\ell$ phần tử khác nhau mới gặp. Vì vậy đuôi dài nhất cho biết bậc độ lớn của $d$.
- *Từng bước:*
  1. Khởi tạo $R=-1$.
  2. Mỗi phần tử đến: băm, đếm số bit 0 ở cuối, giữ số lớn hơn giữa $R$ cũ và số vừa đếm.
  3. Khi có truy vấn: trả $2^R$, hoặc 0 nếu $R=-1$.
  - Trên bảng vết, $R$ lên 1 ở a, lên 2 ở c. b lặp lại ở $r=4$ cho cùng băm, cùng đuôi, nên $R$ đứng yên. Cột $2^R$ là 2, 2, 4, 4, 4, so với $d$ thật là 1, 2, 3, 3, 4.
- *Vì sao giải được vấn đề:* **giờ kể được trọn chuỗi lập luận** (`s02-04`):
  - mỗi phần tử khác nhau có đuôi dài ít nhất $\ell$ với xác suất $2^{-\ell}$;
  - trong $d$ phần tử, số phần tử có đuôi dài như vậy giảm một nửa mỗi bậc (bảng: 4, 2, 1, 0,5);
  - số này còn khoảng 1 khi $2^\ell\approx d$, nên $R\approx\log_2d$ và $2^R\approx d$.
- *Vì sao băm phải tốt* (`s02-03`): $2x\bmod32$ luôn chẵn nên $R\ge1$ dù $d=1$. Muốn thấy đây là sai, em phải tự tính $2^1=2\ne1$: kể được, nhưng hơi gián tiếp.
- **Không rút ra được từ trang chiếu (`s02-04`):** vì sao tử số là $2^{L-\ell}$ (ℓ bit cuối bằng 0, các bit còn lại tùy ý). Công thức có phân số, nhưng không có nhãn nào cho tử số.
- **Không rút ra được từ trang chiếu (`s02-03`):** bốn chuỗi trên H5 là giá trị của hàm băm nào. Hình chỉ ghi "a: ρ = 1", không ghi $h^{(1)}$. Tên $h^{(1)}$ chỉ xuất hiện lần đầu ở bảng của `s02-04`.
- **Không rút ra được từ trang chiếu (`s02-07`):** "Hạt giống cố định" là hạt giống của cái gì (của $h$), và vì sao đây là điểm *cài đặt*.
- *Khác lời giải chính xác ở đâu:* chỉ giữ một số $R$ thay vì $\lvert\mathcal U\rvert$ bit; đổi lại chấp nhận sai và cần băm.

**(c) Bất biến và phép gộp (`s02-08`)**
- Kể được:
  - $R$ luôn bằng max độ dài đuôi trên tập phần tử đã gặp; dòng thay số $\max(1,0,2)=2$ cho $\mathcal S_4=\{a,b,c\}$.
  - Nếu $h$ cho chuỗi mới mỗi lần gọi, phần tử lặp có nhiều cơ hội ra đuôi dài, nên $R$ đo độ dài dòng chứ không đo $d$. Phản ví dụ này **mới lên mặt trang, tốt**.
- **Không rút ra được từ trang chiếu (`s02-08`):** phép gộp $\max(R',R'')$ dùng để làm gì (gộp mà không đọc lại dòng).

**(d) Ngưỡng hai phía (`s02-09` đến `s02-11`)**
- Kể được:
  - cao quá chỉ cần *một* đuôi dài, nên cộng xác suất và được $1/\lambda$;
  - thấp quá cần *mọi* đuôi ngắn, nên nhân xác suất và giảm theo hàm mũ;
  - ví dụ $\lambda=4$: $2^R\le250$ nghĩa là $R<8$, xác suất 0,020;
  - H6 có hai vạch tại 250 và 4 000, nên em thấy đúng ba vùng.
- **Không rút ra được từ trang chiếu (`s02-10`):** $\lambda/2$ trong $e^{-\lambda/2}$ đến từ đâu. Bước $2^{\ell_2}\le2d/\lambda$, tức $d\,2^{-\ell_2}\ge\lambda/2$, vẫn bị ẩn, như ở vòng trước.
- **Rút ra được một nửa (`s02-09`):** vì sao số mũ là $d$ (số phần tử khác nhau) mà không phải độ dài dòng 15. Em phải tự ghép giả thiết ở `s02-04` với bất biến ở `s02-08`. Chú giải "(2) độc lập, mũ $d$" không nói đó là $d$ phần tử *khác nhau*.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $2^{\lvert\mathcal U\rvert}$ tập con, ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái (`s02-02`) | số tập nhiều hơn số trạng thái, nên hai tập chung một trạng thái | thiếu giả sử "dưới $\lvert\mathcal U\rvert$ bit" |
| $\rho(\mathbf s)$; $R=\max_i\rho(h(x_i))$; $2^R$ (`s02-03`) | $\rho$ đếm số 0 ở cuối; $R$ giữ số lớn nhất; lấy mũ vì đuôi $\ell$ cần cỡ $2^\ell$ phần tử | đủ |
| $\Pr[\rho\ge\ell]=2^{L-\ell}/2^L=2^{-\ell}$ (`s02-04`) | tỉ lệ chuỗi có đuôi dài trong mọi chuỗi | **không rút ra được** ý nghĩa của $2^{L-\ell}$ |
| $d\cdot2^{-\ell}$ (`s02-04`) | (1) số phần tử khác nhau nhân (2) xác suất đuôi dài, ra số phần tử đuôi dài tính theo kỳ vọng; còn 1 khi $2^\ell\approx d$ | đủ (đã sửa) |
| $\lceil\log_2(L+2)\rceil$ bit; tốt nhất 1, xấu nhất $L$ bit (`s02-07`) | $R$ nhận $L+2$ giá trị; đo đuôi dừng ở bit 1 đầu tiên tính từ cuối | trung bình vắng |
| $R=\max_{u\in\mathcal S_r}\rho(h(u))$ (`s02-08`) | max trên các phần tử khác nhau đã gặp | đủ |
| $\max(R',R'')$ (`s02-08`) | $R$ của dòng ghép | **không rút ra được** công thức dùng để làm gì |
| $\Pr[R<\ell]=(1-2^{-\ell})^d$ (`s02-09`) | (1) một phần tử có đuôi ngắn; (2) $d$ phần tử độc lập, mũ $d$ | chưa nói $d$ là số phần tử *khác nhau* |
| (a), (b), (c) (`s02-09`) | cao quá, thấp quá, nằm giữa | đủ (đã thêm (c)) |
| chuỗi bất đẳng thức (a), (b) (`s02-10`) | (a) cận hợp và $2^{\ell_1}\ge\lambda d$; (b) độc lập và $1-z\le e^{-z}$ | (b) **không rút ra được** $\lambda/2$ |
| 0,217 / 0,020 / 0,763 so với 0,25 / 0,135 / 0,615 (`s02-11`) | giá trị đúng tốt hơn cận ở cả ba vùng | đủ (đã có hai vạch ranh giới) |

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| Đề xuất | Trang | Tình trạng | Nhận xét |
|---|---|---|---|
| Đủ hai trường hợp khác cỡ, cùng cỡ | `s02-02` | **Đã làm, tốt** | Còn thiếu "giả sử dưới $\lvert\mathcal U\rvert$ bit". Bảng H4 ở §5 vẫn ghi khẳng định cũ "Thêm a∈S∖S′: một trong hai đáp số sai", lệch với dòng 3 mới của mặt trang. |
| Bỏ `00000`; chỉ đuôi của c dùng `term-a`; khẳng định "Đuôi dài nhất ở c" | `s02-03` | **Đã làm, tốt** | Hết cả hai chỗ gây rối của vòng trước. |
| Lấy lại $2x\bmod32$ | `s02-03` | **Đã làm** | Ghi "$R\ge1$", trong khi cái sinh viên cần thấy là "ước lượng $2^R\ge2$ thay vì 1". |
| "ba chuỗi" thành "bốn chuỗi"; khớp dòng khẳng định | `s02-03` | **Đã làm** | |
| Chú giải "(1) số phần tử khác nhau" | `s02-04` | **Đã làm, tốt** | |
| Vế "nên $R\approx\log_2d$" | `s02-04` | **Đã làm, tốt** | Bảng §4 "Công thức trung tâm" vẫn ghi dòng trực quan cũ, dòng thay số cũ ($\ell=1,2,3$) và chú giải cũ "(1) số phần tử". |
| Bảng có cột $\ell=0$, tên phần tử trong ô, cột $\ell=2$ viền đậm, "$R=2$" | `s02-04` | **Đã làm, tốt** | Thêm lý do $2^{L-\ell}$ là điểm cộng, nhưng tử số chưa có nhãn. |
| `▷ chưa đọc gì` | `s02-05` | Bác (GC29), **lý do chấp nhận được** | Dòng "nếu R = −1: trả 0" và "0 với dòng rỗng" đủ để suy ra nghĩa của $-1$. |
| Sửa số dòng ở bảng §4 | `s02-05` | **Chưa làm** | Cột phải thực có 8 dòng, ĐỘ-DÀI-ĐUÔI có 4 dòng; bảng §4 vẫn ghi 7 và 3. |
| Viền ô $R$ ở $r=1$ | `s02-06` | **Đã làm** | |
| Tốt nhất, trung bình | `s02-07` | **Làm một nửa** | Có tốt nhất; không có trung bình, lý do là ghi chú không có số (P1). Lý do này đứng được, nhưng bước đánh giá vẫn thiếu một vế. |
| Lý do của trường hợp $0^L$ khi cài đặt | `s02-07` | **Chưa làm** | |
| Phản ví dụ khi $h$ không tất định | `s02-08` | **Đã làm, tốt** | Khớp với lời hứa ở bảng "Kết quả chính" §4. |
| Mục đích của phép gộp ("không đọc lại dòng") | `s02-08` | **Chưa làm** | |
| (c) vào khối hiển thị; dòng thay số nối $\lambda$ với $\ell=8$; đổi "Việc của sinh viên" | `s02-09` | **Đã làm, tốt** | |
| "nên $2^{\ell_2}\le2d/\lambda$" | `s02-10` | **Chưa làm** | Chỗ "không rút ra được" này còn nguyên. Chữ "Độc lập" đầu dòng (b) đã có. |
| Hai vạch "d/4", "4d" trên H6 | `s02-11` | **Đã làm, tốt** | |
| "Việc của sinh viên" buộc dùng bất biến | `s02-12` | **Đã làm** | Câu (b) không thêm. |

**Tóm lại:**
- Cả bốn chỗ lùi hoặc chưa sửa mà vòng trước nêu ở ưu tiên 1 (`s02-02`, `s02-03`, `s02-04`, phản ví dụ `s02-08`) đều đã xử lý, và xử lý đúng hướng.
- Còn ba chỗ "không rút ra được" kéo dài từ vòng trước: $\lambda/2$ ở `s02-10`, mục đích phép gộp ở `s02-08`, giả sử phản chứng ở `s02-02`.
- Thêm hai chỗ mới nhỏ: nhãn $2^{L-\ell}$ ở `s02-04`, tên $h^{(1)}$ trên H5.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Kết luận |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 | Đúng. Mạch 2 không nêu lại ứng dụng. |
| Tính chất có chứng minh | `s02-01`, `s02-02` | Đúng, đủ hai trường hợp. Lệch nhỏ: thiếu giả sử phản chứng trên mặt trang. |
| Ý tưởng | `s02-03`, `s02-04` | Đúng. Chuỗi lập luận giờ đi trọn tới $R\approx\log_2d$. |
| Mã giả đủ bước, hàm con có tên, gọi lại | `s02-05` | Đúng: năm thủ tục, nhãn ▷ trùng tên bước. Chỉ lệch số dòng ở bảng §4. |
| Chạy tay ngay sau, hiện dần | `s02-06` | Đúng và tốt: 10 lượt; hàng $r=1$ tách *băm*, *đo đuôi*, *giữ đuôi dài nhất*. **Lệch quy ước của chính storyboard:** §2 quy định "dòng **Lời giải:** là fragment cuối (NT33)", nhưng ở đây Lời giải là lượt 8, sau đó còn lượt 9, 10. |
| Cài đặt, không đoạn mã | `s02-07` | Không có mã, đúng. **Yếu:** chỉ có một điểm cài đặt thật ("Hạt giống cố định"). Hai dòng còn lại là chi phí. Điểm "kiểm $0^L$ trước khi đếm bit 0" ở listing không được giải thích là điểm cài đặt. |
| Đánh giá: bất biến, rồi thời gian và bộ nhớ, rồi tốt nhất, xấu nhất, trung bình | `s02-07`…`s02-11` | **Còn hai chỗ lệch:** (i) chi phí (`s02-07`) đứng trước bất biến (`s02-08`). Lệch này đã ghi ở "Quyết định" là ngoại lệ có chủ ý theo Bài 08, chấp nhận được. (ii) Thời gian chưa có trung bình. Phần trung bình của độ chính xác ($\mathbb E[2^R]$) nằm ở `s03-01`, cũng nên ghi rõ ở "Quyết định" của `s02-09` hoặc `s02-11`. |
| Cải tiến | mạch 3 | Đúng chỗ; câu nối ở `s02-12`. |
| Bài tập cuối mạch | `s02-12` | Đúng chỗ. Ý "phần tử lặp" vẫn xuất hiện bốn lần (`s02-06`, `s02-07`, `s02-08`, `s02-12`), nên bài tập ít thử thách. |

---

## 4. Đề xuất theo trang

Mọi đề xuất giữ nguyên 13 trang của mạch 2 (phần giảng vẫn 72/72). Số đếm trong mục này là ước lượng của tôi theo quy tắc ở §2; người viết deck cần đo lại bằng `deck_lint.py`.

### Ưu tiên 1: các chỗ "không rút ra được"

**`s02-10`: hiện bước sinh ra $\lambda/2$.** Đây là chỗ hụt lâu nhất. Sửa trong công thức hiển thị nên không tốn số đếm:
$$\Pr[R<\ell_2]=(1-2^{-\ell_2})^d\le e^{-d\,2^{-\ell_2}}\le e^{-\lambda/2},\qquad\text{vì }2^{\ell_2}\le2d/\lambda .$$
Nếu không muốn dùng `\text`, thêm vào khối `aligned` một dòng $d\,2^{-\ell_2}\ge\lambda/2$ ngay trên dòng bất đẳng thức.

**`s02-08`: nêu mục đích của phép gộp mà vẫn trong trần 50.** Trang hiện ước chừng 48.
- Rút dòng 1 thành: "**Bất biến:** $\mathcal S_r$ là tập đã gặp," (bớt khoảng 4).
- Dòng gộp thành: "Gộp hai dòng cùng $h$: $\max(R',R'')$, không đọc lại dòng." (thêm khoảng 4).

Chỉ cần gợi lại `PFMERGE` của `s01-10` bằng ý "không đọc lại dòng", không nêu lại ứng dụng.

**`s02-02`: giả sử phản chứng đi vào hình, không vào chữ.** Trang đã khoảng 29/30, và H4 đã đủ 7 nhãn. Vì vậy đổi nhãn "trạng thái σ" thành "σ: dưới |U| bit" (≤ 5 âm tiết, không tính số đếm). Đồng thời sửa khẳng định của H4 ở bảng §5 cho khớp dòng 3 của mặt trang.

**`s02-04`: thêm nhãn cho tử số $2^{L-\ell}$.**
- Thêm underbrace (3) dưới $2^{L-\ell}$.
- Chú giải thành "(1) số phần tử khác nhau · (2) xác suất đuôi dài · (3) $\ell$ bit cuối là 0." (thêm khoảng 6).
- Trang có thể vượt 40. Nếu vượt, rút dòng trực quan thành "**Trực quan.** Mỗi bậc còn nửa; còn 1 khi $2^\ell\approx d$: $\tA R\approx\log_2d$."
- Ghi dưới cột $\ell=2$ là "$\tA R=2=\log_24$", để sinh viên thấy kết luận khớp ngay trên số.

**`s02-03`: nói thẳng hệ quả và đặt tên hàm băm.**
- Dòng 4 đổi thành "Băm $2x\bmod32$ luôn chẵn: $2^{\tA R}\ge2$ dù $d=1$." Số token không đổi, nhưng sinh viên thấy ngay ước lượng sai.
- Thêm nhãn đầu cột "h⁽¹⁾, 5 bit" trên H5 (lên 6 nhãn, dưới mức 7).

**`s02-07`: thêm một điểm cài đặt thật và làm rõ "hạt giống".** Trang khoảng 27/40, còn chỗ.
- "Chọn $h$ một lần, hạt giống (seed) cố định: phần tử lặp cùng băm."
- "Băm ra số nguyên $L$ bit; kiểm $0^L$ trước vòng đếm bit 0." Đây là điểm `if gia_tri == 0` của `flajolet_martin.py`, nằm trong nguồn P1.

### Ưu tiên 2: nối toán với ví dụ, sửa nhất quán

**`s02-09`.** Chú giải (2) đổi thành "(2) $d$ phần tử khác nhau, độc lập." Sửa này nối số mũ với bất biến của `s02-08` và trả lời câu sinh viên dễ hỏi nhất: "vì sao mũ $d$ mà không mũ 15".

**`s02-06`.** Đưa "Lời giải:" về fragment cuối (lượt 10) cho đúng quy ước ở §2, và tổng quát hóa câu: "**Lời giải:** cùng băm, cùng đuôi: $R$ giữ 2; mười phần tử từ $r=6$ cũng vậy." Hàng $r=4$ hiện ở lượt 7 vẫn là "bước trả lời ở fragment kế". Nếu muốn giữ lời giải ở lượt 8 thì ghi thành ngoại lệ ở "Quyết định".

**`s02-12`.** Câu nối hiện chỉ đưa số mà không nói giới hạn. Đổi thành: "Năm hàm khác cho 4, 2, 8, 16, 4 khi $d=4$: lệch tới 4 lần." Cần đo lại, vì trần là 40.

**`s02-11`.** "Việc của sinh viên" ghi "đọc trên hình hai cột cho hai phía", nhưng hình có tám cột và phía cao gồm ba cột. Đổi thành "đọc tổng ba vùng trên hình và so với cận".

**Bảng §4 và §5 của storyboard chung.** Đồng bộ ba chỗ: số dòng listing `s02-05`; hàng `s02-04` của bảng "Công thức trung tâm" (chú giải, dòng thay số $\ell=0..3$, dòng trực quan mới); khẳng định của H4.

### Ưu tiên 3: trình tự đánh giá

- Trung bình của *đo đuôi*: hiện chỉ ghi lý do vắng ("ghi chú không có số"). Muốn đủ bước 8, cần thêm một câu vào ghi chú §2.3, ngoài phạm vi storyboard. Câu đó là: bit thứ $\ell+1$ chỉ phải đọc khi $\rho\ge\ell$, nên số bit đọc kỳ vọng là $\sum2^{-\ell}<2$ theo Bổ đề 09.8. Sau đó thêm "trung bình dưới 2 bit" vào `s02-07`. Nếu không sửa ghi chú, ghi ở mục 12 rằng đây là lệch có chủ ý.
- Không đề xuất đổi thứ tự `s02-07` và `s02-08`: ngoại lệ đã ghi rõ, và đổi chỗ sẽ đẩy cài đặt ra sau đánh giá, thành một lệch khác.

---

## 5. Hình đề xuất (chỉ sửa nhãn, không hình mới)

- **H4 (`s02-02`):**
  - đổi nhãn hộp giữa thành "σ: dưới |U| bit";
  - giữ 7 nhãn và hộp σ viền đậm;
  - khẳng định của hình là "Khác cỡ: sai ngay; cùng cỡ: thêm a∈S∖S′, một đáp số sai."
- **H5 (`s02-03`):**
  - thêm nhãn đầu cột "h⁽¹⁾, 5 bit" phía trên bốn chuỗi `10110`, `01011`, `11100`, `00111`;
  - giữ "a: ρ = 1", "b: ρ = 0", "c: ρ = 2", "d: ρ = 0", "R = 2" (tổng 6 nhãn);
  - đuôi `00` của c nền `term-a` viền đậm; bit 0 cuối của a nền xám.
- **Bảng `s02-04`:**
  - giữ như hiện tại;
  - dưới cột $\ell=2$ ghi "$R=2=\log_24$";
  - tử số $2^{L-\ell}$ của công thức mang nhãn (3).

## 6. Ngân sách trang (trần 72, NT-DSFA-16)

| Thay đổi | Trang thêm | Bù bằng |
|---|---|---|
| $\lambda/2$ ở `s02-10` | 0 | công thức hiển thị, không tính số đếm |
| Phép gộp ở `s02-08` | 0 | rút dòng "Bất biến" (giữ ≤ 50) |
| Giả sử phản chứng ở `s02-02` | 0 | đổi nhãn H4 (≤ 5 âm tiết) |
| Nhãn (3) ở `s02-04` | 0 | rút dòng trực quan nếu vượt 40 |
| Điểm cài đặt ở `s02-07` | 0 | còn khoảng 13 token trống |
| `s02-06`, `s02-09`, `s02-11`, `s02-12` | 0 | đổi chữ trong trang |

Mạch 2 vẫn 13 trang, phần giảng vẫn 72/72.

---

## 7. Chấm điểm

Bản này tiến bộ rõ: ý đồ kể được trọn, và chuỗi "vì sao $R\approx\log_2d$" giờ đi đủ trên mặt trang. Tuy vậy, mục Kể lại vẫn còn bốn chỗ "không rút ra được": $\lambda/2$ ở `s02-10`, mục đích phép gộp ở `s02-08`, $2^{L-\ell}$ ở `s02-04`, "hạt giống" ở `s02-07`. Thêm hai chỗ hụt nhỏ ở `s02-02` và `s02-03`. Vì vậy ba tiêu chí có điều kiện vẫn dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
