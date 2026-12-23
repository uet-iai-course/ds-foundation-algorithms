# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard mạch 2 (Bài 09), bản sau chỉnh sửa: Đếm phần tử phân biệt bằng thuật toán Flajolet–Martin

Trong báo cáo, `s02-mm` là viết tắt của `lec09-s02-mm`.

---

## 1. Kể lại như sinh viên

*Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến của `s02-00` đến `s02-12`.*

### 1.1 Ý đồ của phần này

Em cần đếm số phần tử khác nhau đã đi qua một dòng mà không giữ lại các phần tử. Trang `s02-01` cho biết: thuật toán tất định mà lúc nào cũng trả đúng thì có lúc phải giữ ít nhất $\lvert\mathcal U\rvert$ bit. Vì vậy muốn ít bộ nhớ hơn thì phải chấp nhận sai và dùng băm ngẫu nhiên. Từ đó mạch đi sang Flajolet–Martin theo các bước sau:

- băm từng phần tử, nhớ đuôi 0 dài nhất $R$ (khoảng 7 bit), rồi trả $2^R$;
- chạy tay trên dòng mười lăm phần tử, ra 4;
- chứng minh $R$ chỉ phụ thuộc tập phần tử đã gặp;
- cận xác suất cho ước lượng lệch quá $\lambda$ lần. Với $d=1\,000$, $\lambda=4$, giá trị đúng là $0{,}763$, còn định lý chỉ bảo đảm $0{,}615$;
- cuối mạch ghi giới hạn: một hàm băm chỉ cho ra lũy thừa của 2.

Phần ý đồ giờ kể được trọn chỉ từ mặt trang. Đây là chỗ tiến bộ rõ nhất so với bản trước.

### 1.2 Các phương pháp và thuật toán

**(a) Lập luận chuồng bồ câu (`s02-01`, `s02-02`)**

- *Ý tưởng:* có ít trạng thái hơn số tập con, nên hai tập khác nhau phải chung một trạng thái. Khi đó một phần tử thêm vào làm một trong hai đáp số sai.
- *Kể từng bước:* hai tập $S=\{a,b\}$ và $S'=\{b,c\}$ cùng tới σ. Đọc thêm $a$ thì đáp số đúng là 2 và 3, nhưng thuật toán chỉ trả được một số. Em kể được nhờ H4.
- **Không rút ra được từ trang chiếu (`s02-02`):**
  - trường hợp hai tập khác cỡ;
  - vì sao phải *thêm* $a$: hai tập cùng cỡ thì tại σ thuật toán chưa sai.

  Lỗi này còn nguyên từ bản trước.
- *Nhỏ (`s02-02`):* "ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái" đến từ giả sử phản chứng "trạng thái dưới $\lvert\mathcal U\rvert$ bit", nhưng mặt trang không ghi giả sử này.

**(b) Flajolet–Martin (`s02-03` đến `s02-07`)**

- *Ý tưởng:* một đuôi 0 dài $\ell$ rất hiếm, phải có cỡ $2^\ell$ phần tử khác nhau mới gặp. Vì vậy đuôi dài nhất cho biết bậc độ lớn của $d$. Em rút ra từ tiêu đề `s02-03` và dòng trực quan của `s02-04`.
- *Kể từng bước:*
  1. lúc đầu $R=-1$, nghĩa là chưa đọc gì;
  2. mỗi phần tử đến: băm, đếm số bit 0 ở cuối, rồi giữ số lớn hơn giữa $R$ cũ và số vừa đếm;
  3. khi có truy vấn: trả $2^R$, hoặc 0 với dòng rỗng.

  Trên bảng vết, $R$ lên 1 ở $a$, lên 2 ở $c$, rồi đứng yên. Cột $2^R$ là 2, 2, 4, 4, 4, so với $d$ thật là 1, 2, 3, 3, 4. Hàng $r=1$ hiện ba bước riêng nên em thấy rõ *băm*, *đo đuôi*, *giữ đuôi dài nhất*.
- *Vì sao giải được vấn đề:*
  - Kể được (`s02-04`): mỗi phần tử có đuôi dài ít nhất $\ell$ với xác suất $2^{-\ell}$; trong $d$ phần tử, kỳ vọng còn $d\,2^{-\ell}$ cái; số này còn khoảng 1 khi $2^\ell\approx d$.
  - **Không rút ra được từ trang chiếu (`s02-04`):** bước cuối "nên $R\approx\log_2d$". Bản trước có câu "Đuôi dài nhất thường gần $\log_2d$", bản này bỏ mất. Em phải tự nối cột $\ell=2$ (kỳ vọng 1) của bảng với "R = 2" của H5 ở trang trước.
  - **Không rút ra được từ trang chiếu (`s02-04`):** $u_1,\ldots,u_d$ là các phần tử *khác nhau*. Đây chính là lý do thuật toán đếm phần tử *phân biệt* chứ không đếm độ dài dòng.
  - **Không rút ra được từ trang chiếu (`s02-03`):** vì sao bit cuối của hàm băm phải ngẫu nhiên. Ví dụ $2x\bmod32$ không còn trên mặt trang, dù trường "Việc của sinh viên" vẫn hỏi về nó. Đây là chỗ **lùi** so với bản trước.
  - **Gây rối (`s02-03`):** H5 có chuỗi `00000` với "ρ = L" (tức 5), lớn hơn "R = 2". Em không biết vì sao $R$ không bằng 5, vì hình không nói `00000` không thuộc dòng.
  - **Gây rối (`s02-03`):** khẳng định "Phần tử lặp cho lại giá trị băm cũ" không có trên H5, vì không phần tử nào trên hình xuất hiện hai lần.
- *Khác lời giải chính xác ở đâu:* chỉ giữ một số $R$, đổi lại phải chấp nhận sai và dùng băm. Kể được từ `s02-00`, `s02-01` và `s02-05`.

**(c) Bất biến và phép gộp (`s02-08`)**

- Kể được: $R$ luôn bằng max độ dài đuôi trên tập phần tử đã gặp. Dòng thay số ngay trên trang là $\mathcal S_4=\{a,b,c\}$, $\max(1,0,2)=2$.
- **Không rút ra được từ trang chiếu (`s02-08`):**
  - phép gộp $\max(R',R'')$ dùng để làm gì;
  - nếu $h$ không tất định thì hỏng ra sao. Bảng "Kết quả chính" ở §4 của storyboard chung hứa trang này có "phản ví dụ", nhưng mặt trang không có.

**(d) Ngưỡng hai phía (`s02-09` đến `s02-11`)**

- Kể được: ước lượng cao quá chỉ cần *một* phần tử có đuôi dài, nên cộng xác suất và được $1/\lambda$. Thấp quá cần *mọi* phần tử có đuôi ngắn, nên nhân xác suất và giảm theo hàm mũ (`s02-10`). $\ell_1$, $\ell_2$ là ngưỡng của $R$ ứng với $\lambda d$ và $d/\lambda$.
- **Không rút ra được từ trang chiếu (`s02-10`):** $\lambda/2$ trong $e^{-\lambda/2}$ đến từ đâu. Bước $2^{\ell_2}\le2d/\lambda$ bị ẩn.
- **Không rút ra được từ trang chiếu (`s02-09`, `s02-10`):** `s02-10` chứng minh "(c) Phần bù của hợp hai biến cố", nhưng `s02-09` không phát biểu (c). Em chỉ đoán được (c) là gì nhờ chữ "nằm giữa" ở `s02-11`.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $2^{\lvert\mathcal U\rvert}$ tập con, ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái (`s02-02`) | số tập nhiều hơn số trạng thái, nên hai tập dùng chung một trạng thái | đủ; thiếu chữ "giả sử" của phản chứng |
| $\rho(\mathbf s)$; $R=\max_i\rho(h(x_i))$; $2^R$ (`s02-03`) | $\rho$ đếm số 0 ở cuối; $R$ giữ số lớn nhất; lấy mũ vì đuôi dài $\ell$ cần cỡ $2^\ell$ phần tử | đủ; tiêu đề mới trả lời được câu "vì sao lấy mũ" |
| $\Pr[\rho\ge\ell]=2^{-\ell}$; $d\cdot2^{-\ell}$ (`s02-04`) | (2) xác suất một phần tử có đuôi dài; nhân với (1) số phần tử ra số phần tử đuôi dài, tính theo kỳ vọng | bảng đã có nguồn số liệu (H5 ở trang trước). **Không rút ra được** "nên $R\approx\log_2d$" và "$u_i$ khác nhau" |
| $\lceil\log_2(L+2)\rceil$ bit (`s02-07`) | $R$ nhận $L+2$ giá trị từ $-1$ tới $L$; với $L=32$ cần 6 bit | đủ (đã sửa) |
| $O(L)$ (`s02-07`) | xấu nhất khi giá trị băm là $0^L$ | không có tốt nhất, trung bình |
| $R=\max_{u\in\mathcal S_r}\rho(h(u))$ (`s02-08`) | max trên các phần tử khác nhau đã gặp; kiểm ngay tại chỗ ở hàng $r=4$ | đủ (đã sửa) |
| $\max(R',R'')$ (`s02-08`) | $R$ của dòng ghép | **không rút ra được** công thức dùng để làm gì |
| $\Pr[R<\ell]=(1-2^{-\ell})^d$ (`s02-09`) | (1) một phần tử có đuôi ngắn; (2) mũ $d$ vì $d$ phần tử độc lập | dòng thay số "$\Pr[2^R<256]\approx0{,}020$" đọc được là "ước lượng dưới 256 rất hiếm", nhưng **không rút ra được** vì sao chọn 256: đó là ngưỡng thấp khi $\lambda=4$, vì $d/\lambda=250$ |
| $\Pr[2^R\ge\lambda d]\le1/\lambda$; $\Pr[2^R\le d/\lambda]\le e^{-\lambda/2}$ (`s02-09`) | xác suất cao quá, thấp quá $\lambda$ lần | đủ ("lệch $\lambda\ge2$ lần" cho biết nghĩa của $\lambda$) |
| chuỗi bất đẳng thức của (a), (b) (`s02-10`) | (a) cận hợp, $2^{\ell_1}\ge\lambda d$; (b) độc lập, $1-z\le e^{-z}$ | (a) đủ; (b) **không rút ra được** $\lambda/2$ |
| 0,217 / 0,020 / 0,763 so với 0,25 / 0,135 / 0,615 (`s02-11`) | giá trị đúng tốt hơn cận ở cả ba vùng | hình không vẽ hai ranh giới 250 và 4 000, nên em không chắc cột 256 thuộc vùng "giữa" |

---

## 2. Đề xuất lần trước đã được thực hiện đến đâu

| # | Đề xuất lần trước | Trang | Tình trạng | Nhận xét |
|---|---|---|---|---|
| 1 | Dòng lối ra "cho phép sai, băm ngẫu nhiên" | `s02-01` | **Đã làm, tốt** | Nối thẳng sang `s02-03`. Hệ quả phụ: "Việc của sinh viên" giờ đã có đáp án sẵn trên mặt trang. |
| 2 | Trường hợp khác cỡ | `s02-02` | **Chưa làm** | Trường "Mục đích" vẫn ghi "hai trường hợp". |
| 3 | Tiêu đề `s02-03` thành câu ý tưởng | `s02-03` | **Đã làm, tốt** | Câu "cần cỡ $2^\ell$ phần tử khác nhau" trả lời được "vì sao lấy mũ". |
| 4 | Dòng "mỗi phần tử khác nhau là một lần tung mới; phần tử lặp cho lại băm cũ" | `s02-03` | **Làm một nửa** | Chỉ còn vế "phần tử lặp", lại đặt làm khẳng định của H5, mà H5 không thể hiện điều đó. |
| 5 | Vẽ lại H5 bằng dữ liệu của mạch | `s02-03` | **Đã làm** | Còn ba lỗi: chuỗi `00000` gây rối; màu `term-a` tô đuôi của mọi chuỗi, trong khi theo NT32 màu này dành cho $R$; "Việc của sinh viên" vẫn ghi "ba chuỗi" dù hình có năm. |
| 6 | Đưa giả thiết băm lý tưởng lên cạnh ví dụ $2x\bmod32$ | `s02-03` | **Chưa làm, và lùi** | Ví dụ $2x\bmod32$ biến khỏi mặt trang, dù "Việc của sinh viên" vẫn hỏi về nó. |
| 7 | Bảng thay bằng hình bậc thang H5b | `s02-04` | Không làm | Lỗi nguồn số liệu đã hết nhờ H5 mới, nên bảng chấp nhận được. Nhưng chữ "bậc" của dòng trực quan không chỉ vào hình nào. |
| 8 | Ghi "$u_1,\ldots,u_d$: các phần tử khác nhau" | `s02-04` | **Chưa làm** | |
| 9 | Dòng trực quan có vế kết luận "nên $R\approx\log_2d$" | `s02-04` | **Làm một nửa, mất vế kết luận** | Bản trước có vế này, bản này bỏ mất. |
| 10 | Dòng thay số $d=1\,000$ | `s02-04` | Chưa làm | |
| 11 | Chú thích `▷ chưa đọc gì` ở KHỞI-TẠO-FM | `s02-05` | Chưa làm | Nhỏ: chữ trong `<pre>` không tính vào số đếm, nên thêm không tốn gì. |
| 12 | Tô bit 0; thêm cột $2^R$, $d$ thật; tách hàng $r=1$ thành ba lượt | `s02-06` | **Đã làm, tốt** | Là trang tốt nhất của mạch. |
| 13 | Câu hỏi đổi sang $r=5$ | `s02-06` | Tác giả chọn $r=4$ (phần tử lặp) | Có lý do và chấp nhận được. Nhưng cùng một ý "lặp không đổi $R$" giờ xuất hiện năm lần: `s02-03`, `s02-06`, `s02-07`, `s02-08`, `s02-12`. |
| 14 | Tách cài đặt và chi phí | `s02-07` | Tác giả giữ gộp (như Bài 08) | Đã thêm $\lceil\log_2(L+2)\rceil$: **tốt**. Lý do của trường hợp $0^L$ (vòng chia 2 không dừng) vẫn chưa có. |
| 15 | Dòng thay số $r=4$; bỏ cụm "số lần lặp" | `s02-08` | **Đã làm, tốt** | Phản ví dụ và mục đích của phép gộp vẫn chưa có. |
| 16 | Gộp `s02-09` và `s02-11` | — | Không làm | Ý nghĩa của $\lambda$ được thêm một phần ("lệch $\lambda$ lần"). |
| 17 | Dòng trực quan nêu nguyên nhân; nghĩa của $\ell_1$, $\ell_2$ | `s02-10` | **Đã làm, tốt** | |
| 18 | Trang chi phí tốt nhất, xấu nhất, trung bình | — | **Không làm** | Lệch trình tự còn nguyên (mục 3). |
| 19 | H6′ phân phối của $2^R$ chia ba vùng | `s02-11` | **Đã làm, tốt** | Em tính lại: $\Pr[R=\ell]$ là 0,020; 0,122; 0,235; 0,237; 0,170; 0,102; 0,056; 0,059. Số của storyboard chung đúng; số trong nhận xét trước lệch ở chữ số cuối. |
| 20 | Bài tập câu (b); câu nối sang mạch 3 | `s02-12` | Có câu nối; không có câu (b) | |

Tóm lại: các sửa ở `s02-06`, `s02-07` (số bit), `s02-08` (dòng thay số), `s02-10` và H6′ đều tốt. Còn bốn chỗ chưa sửa hoặc lùi:

- `s02-02`: thiếu trường hợp khác cỡ;
- `s02-03`: mất ví dụ $2x\bmod32$, H5 có chuỗi `00000` và khẳng định không khớp hình;
- `s02-04`: mất vế "nên $R\approx\log_2d$";
- trình tự đánh giá: chi phí vẫn đứng trước bất biến, chưa có tốt nhất, trung bình.

---

## 3. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Kết luận |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 | Đúng. Mạch 2 không nêu lại hệ thống thật. |
| Tính chất có chứng minh | `s02-01`, `s02-02` | Đúng thứ tự, có câu chuyển sang ý tưởng. **Lệch:** chứng minh thiếu trường hợp khác cỡ. |
| Ý tưởng | `s02-03`, `s02-04` | Gần đúng: tiêu đề `s02-03` là câu ý tưởng. **Lệch nhỏ:** định nghĩa đứng trước lý do; chuỗi lập luận dừng trước kết luận $R\approx\log_2d$; lý do cần băm ngẫu nhiên vắng mặt. |
| Mã giả đủ bước, hàm con có tên | `s02-05` | Đúng: năm thủ tục có tên và được gọi lại. **Nhỏ:** bảng §4 ghi cột phải 7 dòng, ĐỘ-DÀI-ĐUÔI 3 dòng; listing thực có 8 và 4 dòng (dòng ngắt "ở cuối s"). |
| Chạy tay ngay sau mã giả, hiện dần | `s02-06` | **Đúng và tốt:** 10 lượt, hàng $r=1$ tách ba bước gọi đúng tên bước. |
| Cài đặt, không đoạn mã | `s02-07` | Đúng: không đoạn mã. Điểm $0^L$ chỉ nêu chi phí, không nêu lý do cài đặt. |
| Đánh giá: bất biến → thời gian, bộ nhớ → tốt nhất, xấu nhất, trung bình | `s02-07`, `s02-08`, `s02-09`…`s02-11` | **Lệch hai chỗ, như bản trước:** (i) chi phí (`s02-07`) đứng trước bất biến (`s02-08`); (ii) thời gian chỉ có xấu nhất, không có tốt nhất, trung bình. Với độ chính xác, phần "trung bình" ($\mathbb E[2^R]$) nằm ở `s03-01`; chấp nhận được nhưng nên ghi ở trường "Quyết định". |
| Cải tiến | mạch 3 | Đúng chỗ. Câu nối ở `s02-12` đã có. |
| Bài tập cuối mạch | `s02-12` | Đúng chỗ. **Yếu:** lời giải đã có sẵn ở `s02-06` (hàng $r=4$), `s02-08` (dòng thay số) và `s02-07` ("phần tử lặp cùng băm"). Lời giải đứng cùng mặt trang với câu hỏi, nên việc "làm trong một phút trước khi xem lời giải" chỉ làm được bằng lời dặn của giảng viên. |

---

## 4. Đề xuất theo trang

Mọi đề xuất dưới đây giữ nguyên số trang (mạch 2 vẫn 13 trang, phần giảng vẫn 72/72).

### Ưu tiên 1: sửa các chỗ "không rút ra được" và chỗ lùi

**`s02-02`: đủ hai trường hợp, không vượt trần 30.** Hiện trang ước chừng 29 điểm đếm, nên phải rút gọn để có chỗ:

- dòng 1: "Giả sử dưới $\lvert\mathcal U\rvert$ bit: có $2^{\lvert\mathcal U\rvert}$ tập con, ít hơn $2^{\lvert\mathcal U\rvert}$ trạng thái";
- dòng 2 rút gọn: "Chuồng bồ câu (pigeonhole principle): $S\ne S'$ cùng $\sigma$";
- dòng 3, cũng là khẳng định của hình: "Khác cỡ: sai ngay tại $\sigma$. Cùng cỡ: thêm $\mathrm a\in S\setminus S'$, một đáp số sai."

Đo lại bằng `deck_lint.py`. Nếu vượt trần, bỏ chữ "Giả sử" và để ghi chú diễn giả nói ý này.

**`s02-03`: sửa H5 và lấy lại ví dụ $2x\bmod32$.**

- Bỏ hàng `00000` khỏi H5. Trường hợp biên đã có ở listing (ĐỘ-DÀI-ĐUÔI) và `s02-07`. Hình còn năm nhãn.
- Đổi màu: chỉ đuôi `00` của c và nhãn "R = 2" dùng `term-a`, vì theo NT32 màu này dành cho $R$. Đuôi của các chuỗi khác tô nền xám nhạt.
- Đổi khẳng định của hình thành "Đuôi dài nhất ở $\mathrm c$: $2^{\tA R}=4$." Ý "phần tử lặp" để dành cho câu hỏi của mạch ở `s02-06`, như vậy câu hỏi không bị lộ trước.
- Dùng chỗ chữ dư ra cho lại dòng: "Băm $2x\bmod32$ luôn chẵn: $R\ge1$ cả khi $d=1$." Theo ước tính, trang lên khoảng 30, đúng trần.
- Sửa trường "Việc của sinh viên": "ba chuỗi" thành "bốn chuỗi".
- Sửa trường "Quyết định": hiện ghi "khẳng định của hình là dòng 1" nhưng mặt trang đặt khẳng định ở dòng 3. Cần cho hai chỗ khớp nhau.

**`s02-04`: lấy lại vế kết luận và nói rõ "phần tử khác nhau".**

- Chú giải đổi thành "(1) số phần tử khác nhau · (2) xác suất đuôi dài." Như vậy $u_i$ có nghĩa mà không cần thêm dòng.
- Dòng trực quan: "**Trực quan.** Mỗi bậc còn nửa; còn 1 khi $2^\ell\approx d$, nên $\tA R\approx\log_2d$."
- Bảng:
  - thêm cột $\ell=0$ (quan sát 4, kỳ vọng 4) để thấy dãy giảm một nửa 4 → 2 → 1 → 0,5;
  - đổi tên hàng "quan sát" thành "đuôi $\ge\ell$" và ghi tên phần tử trong ô: "a b c d", "a c", "c", "—";
  - cột $\ell=2$ viền đậm `term-a`, dưới cột ghi "$\tA R=2$".

  Ô số không tính vào số đếm. Trang ước chừng 40; nếu vượt, đổi "quan sát" thành "thấy".

**`s02-08`: đưa phản ví dụ lên mặt trang và nêu mục đích của phép gộp** (trần 50, ước chừng còn chỗ):

- "Gộp hai dòng cùng $h$: $\max(R',R'')$, không đọc lại dòng."
- Dòng cuối "$h$ tất định: $R$ không phụ thuộc thứ tự" đổi thành phản ví dụ, đúng như bảng §4 của storyboard chung hứa: "$h$ tung lại mỗi lần: $R$ theo độ dài dòng, không theo $d$."

### Ưu tiên 2: nối số với công thức

**`s02-09`.**

- Dòng thay số (công thức hiển thị, không tính số đếm) viết lại để nối với $\lambda$: $\lambda=4:\ d/\lambda=250,\ 2^R\le250\iff R<8;\quad(1-2^{-8})^{1\,000}\approx0{,}020$.
- Thêm (c) vào công thức hiển thị của hai cận: $\Pr[d/\lambda<2^R<\lambda d]\ge1-1/\lambda-e^{-\lambda/2}$. Công thức hiển thị không tính số đếm, nên lý do "giữ ≤ 40" ở trường "Quyết định" không còn đứng được. Nếu muốn giữ, thì bỏ "(c)" khỏi `s02-10` cho khớp.
- Đổi trường "Việc của sinh viên" (kết quả đã nằm trên trang) thành: "vì sao chọn $\ell=8$ khi $\lambda=4$?"

**`s02-10`.** Dòng (b) đổi thành: "(b) Độc lập; $\ell_2=\lfloor\log_2(d/\lambda)\rfloor+1$, nên $2^{\ell_2}\le2d/\lambda$; dùng $1-z\le e^{-z}$:". Ghi chữ "Độc lập" ngay đầu dòng thì việc của sinh viên ("chỉ ra bước dùng độc lập") có chỗ dựa trên mặt trang.

**`s02-11`.** Trên H6′, thêm hai vạch nét đứt tại $d/4=250$ và $4d=4\,000$, nhãn "d/4" và "4d"; hình lên 6 nhãn, dưới mức 7. Ghi ở mục 9: tổng các cột vùng giữa sau khi làm tròn là 0,764, còn giá trị đúng là 0,763.

**`s02-05`.** Thêm `▷ chưa đọc gì` ở dòng KHỞI-TẠO-FM. Sửa số dòng ở bảng §4 (cột phải 8 dòng, ĐỘ-DÀI-ĐUÔI 4 dòng).

**`s02-06`.** Ô $R$ viền đậm cả ở $r=1$ (từ $-1$ lên 1), không chỉ ở $r=3$, để mọi lần $R$ đổi đều thấy được.

### Ưu tiên 3: trình tự đánh giá và bài tập

**`s02-07`: bổ sung tốt nhất và trung bình, không thêm trang.**

- Thay dòng "Xấu nhất $0^L$…" bằng: "*Đo đuôi:* tốt nhất 1 bit (bit cuối là 1), trung bình dưới 2, xấu nhất $L$ ($0^L$)." Lý do trung bình dưới 2: bit thứ $\ell+1$ chỉ phải đọc khi $\rho\ge\ell$, nên số bit kỳ vọng là $\sum_\ell2^{-\ell}<2$, theo Bổ đề 09.8.
- Câu "trung bình dưới 2" chưa có trong ghi chú. Theo P1, cần thêm một câu vào ghi chú §2.3 hoặc ghi rõ ở mục 9 trước khi đưa lên mặt trang.
- Trường "Quyết định" ghi rõ hai ngoại lệ có chủ ý: chi phí đứng trước bất biến vì gộp như Bài 08; phần "trung bình" của độ chính xác nằm ở `s03-01`.
- Nếu muốn theo đúng trình tự, cách còn lại là gộp `s02-09` với `s02-11` (định lý cùng H6′) và dùng trang dư cho "Chi phí" đặt sau `s02-08`.

**`s02-12`.** Giữ Bài tập 09.2 vì đó là bài của ghi chú. Đổi trường "Việc của sinh viên" để buộc sinh viên dùng bất biến: "viết $\mathcal S_r$ trước và sau $10^6$ lần $u$ đến". Như vậy bài tập không chỉ lặp lại hàng $r=4$.

---

## 5. Hình đề xuất

**H5 (sửa, `s02-03`): đuôi băm của bốn phần tử.**

- Thành phần: bốn chuỗi 5 bit xếp dọc, giá trị của $h^{(1)}$, mỗi chuỗi một `<text>`: `10110`, `01011`, `11100`, `00111`.
- Nhãn: "a: ρ = 1", "b: ρ = 0", "c: ρ = 2", "d: ρ = 0"; một ngoặc ở chuỗi của c, nhãn "R = 2". Tổng 5 nhãn.
- Tô: bit 0 cuối của a nền xám nhạt; đuôi `00` của c nền `term-a`, viền đậm; b và d không có bit nào được tô.
- Bỏ hàng `00000`.
- Khẳng định: "Đuôi dài nhất ở c: $2^{\tA R}=4$."

**Bảng `s02-04` (thay cho H5b).**

| | $\ell=0$ | 1 | 2 | 3 |
|---|---|---|---|---|
| đuôi $\ge\ell$ | a b c d | a c | c | — |
| kỳ vọng $4\cdot2^{-\ell}$ | 4 | 2 | 1 | 0,5 |

- Cột $\ell=2$ viền đậm `term-a`, dưới cột ghi "$R=2$".
- Hàng trên dùng thẻ tên phần tử cùng kiểu với nhãn của H5, để sinh viên thấy đây chính là bốn chuỗi ở trang trước.

**H6′ (bổ sung, `s02-11`).**

- Giữ tám cột của H6′.
- Thêm hai vạch đứng nét đứt mảnh tại 250 (giữa cột ≤128 và cột 256), nhãn "d/4", và tại 4 000 (giữa cột 2 048 và cột 4 096), nhãn "4d".
- Ba vùng nền nằm giữa các vạch này, nên ranh giới của "thấp", "giữa", "cao" trùng đúng với $d/\lambda$ và $\lambda d$ của định lý.

---

## 6. Ngân sách trang (trần 72, NT-DSFA-16)

| Thay đổi | Trang | Bù bằng |
|---|---|---|
| Đủ hai trường hợp, $2x\bmod32$, H5 sửa, bảng `s02-04` | 0 | sửa trong trang, rút gọn chữ (đo lại `s02-02`, `s02-03` trần 30; `s02-04` trần 40) |
| Phản ví dụ, mục đích phép gộp ở `s02-08` | 0 | thay dòng cuối (trần 50) |
| Tốt nhất, trung bình ở `s02-07` | 0 | thay dòng "Xấu nhất" (trần 40) |
| (c), dòng thay số có $\lambda$ ở `s02-09` | 0 | công thức hiển thị, không tính số đếm |

Mạch 2 vẫn 13 trang; phần giảng vẫn 72/72. Chỉ khi chọn cách theo đúng trình tự (thêm trang "Chi phí") mới phải gộp `s02-09` với `s02-11`.

---

## 7. Chấm điểm

Mục Kể lại làm được đầy đủ ở ý 1, nhưng ý 2 và ý 3 còn chỗ không rút ra được ở `s02-02`, `s02-03`, `s02-04`, `s02-08`, `s02-09`, `s02-10`. Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
