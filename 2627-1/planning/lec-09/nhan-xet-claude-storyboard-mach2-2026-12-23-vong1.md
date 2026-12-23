# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `022f7c2` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Đếm phần tử phân biệt: thuật toán Flajolet–Martin", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard mạch 2 (Bài 09): Đếm phần tử phân biệt bằng thuật toán Flajolet–Martin

Trong báo cáo, mã `sKK-mm` là viết tắt của `lec09-sKK-mm`.

---

## 1. Kể lại như sinh viên

*Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến của các trang `s02-00` đến `s02-12`.*

### 1.1 Ý đồ của phần này

Em cần đếm xem một dòng dữ liệu có bao nhiêu phần tử khác nhau, ví dụ bao nhiêu địa chỉ IPv4 khác nhau đã vào một trang web, mà không lưu lại tất cả. Phần này mở đầu bằng một mệnh đề: nếu thuật toán tất định và lúc nào cũng phải trả đúng thì nó cần $\lvert\mathcal U\rvert$ bit, tức 512 MiB cho mỗi trang web. Sau đó phần này đưa ra Flajolet–Martin. Thuật toán chỉ giữ một số $R$ khoảng 7 bit, được chạy thử trên dòng mười lăm phần tử, có chứng minh rằng $R$ chỉ phụ thuộc tập phần tử đã gặp, và có cận xác suất cho việc ước lượng lệch quá $\lambda$ lần.

- **Không rút ra được từ trang chiếu (`s02-01` → `s02-03`):** vì sao từ "đếm đúng thì tốn bộ nhớ" lại đi sang "băm rồi đếm số bit 0 ở cuối". Mặt trang `s02-01` không nói thuật toán sắp bỏ giả thiết nào (bỏ "trả đúng", thêm "ngẫu nhiên"). Ý này chỉ có ở trường "Mục đích" và "Việc của sinh viên".
- **Không rút ra được từ trang chiếu (`s02-11`, `s02-12`):** mạch dừng ở đâu và còn thiếu gì để mở sang mạch 3. Mặt trang không có câu nào về giới hạn "chỉ một hàm băm, ước lượng luôn là lũy thừa của 2".

### 1.2 Các phương pháp và thuật toán

**(a) Lập luận chuồng bồ câu (`s02-01`, `s02-02`)**

- *Ý tưởng trong một câu:* có quá ít trạng thái thì hai tập khác nhau sẽ trông giống hệt nhau, và một phần tử thêm vào sẽ làm một trong hai đáp số sai.
- *Kể từng bước:* số tập con nhiều hơn số trạng thái, nên có hai tập $S=\{a,b\}$ và $S'=\{b,c\}$ cho cùng trạng thái σ. Đọc thêm $a$ thì đáp số đúng là 2 và 3, nhưng thuật toán chỉ trả được một số. Em kể lại được nhờ hình H4.
- *Không rút ra được từ trang chiếu (`s02-02`):* trường hợp hai tập khác cỡ. Mặt trang chỉ có trường hợp "thêm $a\in S\setminus S'$", trong khi trường "Mục đích" ghi "hai trường hợp".

**(b) Flajolet–Martin (`s02-03` đến `s02-06`)**

- *Ý tưởng trong một câu:* băm từng phần tử, nhớ độ dài lớn nhất của dãy bit 0 ở cuối giá trị băm (gọi là $R$), rồi trả $2^R$.
- *Kể từng bước:*
  1. Lúc đầu đặt $R=-1$, nghĩa là chưa đọc gì.
  2. Mỗi phần tử đến: băm nó, đếm số bit 0 ở cuối, rồi lấy số lớn hơn giữa $R$ cũ và số vừa đếm.
  3. Khi có truy vấn: trả $2^R$, hoặc 0 nếu chưa đọc gì.
  4. Trên dòng mười lăm phần tử, $R$ lên 1 ở $a$, lên 2 ở $c$, rồi đứng yên. Kết quả là $2^2=4$.
- *Vì sao giải được vấn đề:*
  - Em kể được rằng phần tử lặp có cùng giá trị băm nên không làm $R$ tăng (`s02-06`, `s02-12`), và rằng hàm băm phải có bit cuối ngẫu nhiên (ví dụ $2x\bmod32$ ở `s02-03`).
  - **Không rút ra được từ trang chiếu (`s02-03`, `s02-04`):** vì sao thấy một đuôi dài thì suy ra có nhiều phần tử khác nhau. `s02-03` đưa ra "ước lượng $2^R$" mà không nêu lý do. `s02-04` chỉ khẳng định "Đuôi dài nhất thường gần $\log_2d$". Bước "số kỳ vọng $d\,2^{-\ell}$ còn khoảng 1 khi $2^\ell\approx d$" không có trên mặt trang.
  - **Không rút ra được từ trang chiếu (`s02-04`):** $u_1,\ldots,u_d$ là gì, và khác $x_i$ của `s02-03` ở đâu (phần tử khác nhau so với vị trí trong dòng). Mà đây chính là chỗ giải thích vì sao thuật toán đếm phần tử *phân biệt*.
- *Khác lời giải trước ở đâu:* lời giải chính xác giữ mọi phần tử, còn thuật toán này giữ một số, đổi lại là chấp nhận sai và dùng hàm băm ngẫu nhiên. Em kể được ý này nhờ lead của `s02-00` và dòng "Trạng thái là một số" ở `s02-05`.

**(c) Bất biến và phép gộp (`s02-08`)**

- Em kể được: $R$ luôn bằng max độ dài đuôi trên tập phần tử đã gặp. Lúc đầu tập rỗng và $R=-1$; mỗi bước thêm một phần tử rồi lấy max.
- **Không rút ra được từ trang chiếu (`s02-08`):**
  - Phép gộp $\max(R',R'')$ dùng để làm gì.
  - Nếu $h$ không tất định thì hỏng ra sao. Phản ví dụ này có trong bảng §4 của storyboard chung nhưng không có trên mặt trang.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $2^{\lvert\mathcal U\rvert}$ tập con so với số trạng thái (`s02-02`) | số tập có thể gặp nhiều hơn số trạng thái, nên hai tập phải dùng chung một trạng thái | đủ |
| $\rho(\mathbf s)$, $R=\max_i\rho(h(x_i))$, $2^R$ (`s02-03`) | $\rho$ đếm số 0 ở cuối, $R$ giữ số lớn nhất, $2^R$ là đáp số | **không rút ra được** vì sao lấy *mũ* của $R$ (`s02-03`) |
| $\Pr[\rho\ge\ell]=2^{-\ell}$ và $d\cdot2^{-\ell}$ (`s02-04`) | mỗi phần tử có $\ell$ số 0 cuối với xác suất $2^{-\ell}$; nhân với số phần tử ra số phần tử có đuôi dài, tính theo kỳ vọng | **không rút ra được** hai điều (`s02-04`): (i) bảng "quan sát 2, 1, 0" lấy từ đâu, vì giá trị băm và độ dài đuôi của $a,b,c,d$ chưa xuất hiện trước `s02-06`; (ii) bước "bằng khoảng 1 thì $\ell\approx\log_2d$" |
| $R=\max_{u\in\mathcal S_r}\rho(h(u))$ (`s02-08`) | max trên các phần tử khác nhau đã gặp | đủ; nhưng việc "kiểm trên hàng $r=4$" phải nhớ lại bảng của `s02-06` |
| $\Pr[R<\ell]=(1-2^{-\ell})^d$ (`s02-09`) | $(1)$ một phần tử có đuôi ngắn; $(2)$ mũ $d$ vì phải đúng với cả $d$ phần tử độc lập | **không rút ra được** ý nghĩa dòng thay số "$d=1\,000$, $\ell=8$: $0{,}020$" (`s02-09`): $\ell=8$ ứng với $2^R\le128\le d/4$, tức "ước lượng thấp quá 4 lần" |
| $\Pr[2^R\ge\lambda d]\le1/\lambda$, $\Pr[2^R\le d/\lambda]\le e^{-\lambda/2}$ (`s02-09`) | xác suất ước lượng cao quá $\lambda$ lần và thấp quá $\lambda$ lần | **không rút ra được** hai điều (`s02-09`): $\lambda$ là "hệ số lệch cho phép"; và *vì sao* hai phía lệch nhau. Dòng "Trực quan" chỉ nêu hiện tượng, không nêu nguyên nhân: cao chỉ cần *một* phần tử có đuôi dài, còn thấp cần *mọi* phần tử cùng có đuôi ngắn |
| $\ell_1=\lceil\log_2(\lambda d)\rceil$, $\ell_2=\lfloor\log_2(d/\lambda)\rfloor+1$ (`s02-10`) | — | **không rút ra được** (`s02-10`): đây là ngưỡng nguyên nhỏ nhất của $R$ để $2^R$ vượt $\lambda d$, hay vượt $d/\lambda$ |
| "$R$ chiếm 7 bit khi $L=64$" (`s02-07`) | — | **không rút ra được** (`s02-07`): $R$ nhận $L+2$ giá trị, nên cần $\lceil\log_2(L+2)\rceil$ bit. Thiếu dòng này thì sinh viên không làm được việc được giao (tính số bit khi $L=32$) |

---

## 2. Kiểm trình tự NT-DSFA-14

| Bước | Trang | Kết luận |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 (`s01-08`…`s01-12`) | Đúng. Mạch 2 không nêu lại ứng dụng, khớp yêu cầu nêu một lần ở mạch 1. |
| Tính chất có chứng minh | `s02-01`, `s02-02` | Đúng thứ tự. **Lệch nhỏ:** thiếu câu chuyển từ tính chất sang ý tưởng ("bỏ *đúng*, thêm *ngẫu nhiên*") và thiếu trường hợp khác cỡ. |
| Ý tưởng | `s02-03`, `s02-04` | **Lệch.** Định nghĩa $\rho$, $R$, $2^R$ đứng trước ý tưởng. Câu ý tưởng ("đuôi dài hiếm, nên thấy nó là đã gặp nhiều phần tử") không có trên mặt trang. Phần trực giác chỉ có một câu khẳng định ở cuối `s02-04`. |
| Mã giả đầy đủ (hàm con có tên, được gọi lại) | `s02-05` | Đúng: năm thủ tục, có tên, được gọi lại. |
| Chạy tay ngay sau mã giả, hiện dần | `s02-06` | Đúng vị trí. **Hai điểm yếu:** (i) mỗi lượt bấm hiện cả hàng, nên ba bước *băm*, *đo đuôi*, *giữ đuôi dài nhất* không bao giờ hiện riêng; (ii) câu hỏi đã cho sẵn "đuôi 0", nên chỉ còn lại phép max. |
| Cài đặt (không đoạn mã) | `s02-07` | Đúng: không đoạn mã. Nhưng gộp với chi phí, xem dòng dưới. |
| Đánh giá: bất biến → thời gian, bộ nhớ → tốt nhất, xấu nhất, trung bình | `s02-07` (chi phí), `s02-08` (bất biến), `s02-09`…`s02-11` (cận sai số) | **Lệch hai chỗ:** (i) chi phí (`s02-07`) đứng *trước* bất biến (`s02-08`); (ii) **không có** tốt nhất, xấu nhất, trung bình, cả cho thời gian lẫn độ chính xác. |
| Cải tiến | mạch 3 | Đúng chỗ. **Lệch nhỏ:** mặt trang `s02-11` không có câu giới hạn nào để mở mạch 3. |
| Bài tập cuối mạch | `s02-12` | Đúng chỗ. Nhưng lời giải đã lộ trên mặt trang `s02-08` ("$R$ không phụ thuộc … số lần lặp") và trên hàng $r=4$ của `s02-06`. |

---

## 3. Đề xuất theo trang

Xếp theo mức cần sửa trước. Mỗi đề xuất trả lời một chỗ "không rút ra được" ở mục 1.

### Ưu tiên 1: sinh viên phải tự kể lại được ý tưởng

**`s02-01`.** Thêm một dòng lối ra: "Muốn ít bộ nhớ hơn: cho phép sai và dùng hàm băm chọn ngẫu nhiên." Dòng này nối thẳng sang `s02-03` và trả lời "Việc của sinh viên" ngay trên mặt trang.

**`s02-02`.** Thêm "Khác cỡ: sai ngay tại σ." trước dòng "Thêm $a$". Như vậy mặt trang có đủ hai trường hợp.

**`s02-03`: đổi thành trang ý tưởng.**

- Đổi tiêu đề thành câu ý tưởng (11 âm tiết, đạt giới hạn ≤ 16): *"Đuôi dài ℓ hiếm: cần cỡ $2^\ell$ phần tử khác nhau"*.
- Dòng đầu: "Mỗi phần tử khác nhau là một lần tung mới; phần tử lặp cho lại đúng giá trị băm cũ." Phép so với tung đồng xu (bốn mặt ngửa liên tiếp hiếm cỡ 1/16) đặt ở ghi chú diễn giả.
- **Hình H5 vẽ lại** với dữ liệu của mạch thay cho ba chuỗi rời. Mô tả ở mục 4.
- Đưa "**Giả thiết:** băm lý tưởng" từ `s02-04` lên đây, ngay sau ví dụ $2x\bmod32$. Ví dụ hỏng và giả thiết loại nó nên đứng cạnh nhau. Nếu vượt trần 30, chuyển dòng $2x\bmod32$ xuống ghi chú diễn giả. Nhớ cập nhật bảng §3 (đổi "trang đầu tiên" của *ideal hash model*).

**`s02-04`: thay bảng bằng hình bậc thang (H5b, mục 4).**

- Giữ công thức Bổ đề và chú giải (1), (2).
- Thêm "$u_1,\ldots,u_d$: các phần tử khác nhau".
- Đổi dòng trực quan thành: "**Trực quan.** Mỗi bậc còn một nửa; còn khoảng 1 khi $2^\ell\approx d$, nên $R\approx\log_2d$."
- Thêm dòng thay số: "$d=1\,000$: kỳ vọng $500, 250, \ldots$, còn 1 ở $\ell=10$."
- Bảng "quan sát / kỳ vọng" đưa vào hình. Như vậy giá trị băm của $a,b,c,d$ có mặt trước khi bảng dùng tới (sửa lỗi thiếu nguồn số liệu).

### Ưu tiên 2: chạy tay và nối ví dụ với công thức

**`s02-05`.** Ở dòng `KHỞI-TẠO-FM(): trả −1`, thêm chú thích `▷ chưa đọc gì`. Sinh viên hay hỏi vì sao không bắt đầu từ 0; câu trả lời là để dòng rỗng không bị ước lượng thành 1.

**`s02-06`: ba thay đổi.**

1. Tô nền nhạt các bit 0 ở cuối trong cột *băm*, cùng kiểu với H5, để *đo đuôi* nhìn thấy được.
2. Thêm hai cột "$2^R$" và "$d$ thật". Sinh viên sẽ thấy ước lượng bám theo $d$, chỉ nhảy theo lũy thừa của 2 và không bao giờ giảm:

   | $r$ | 0 | 1 | 2 | 3 | 4 | 5 | 6–15 |
   |---|---|---|---|---|---|---|---|
   | $2^R$ | 0 | 2 | 2 | 4 | 4 | 4 | 4 |
   | $d$ thật | 0 | 1 | 2 | 3 | 3 | 4 | 4 |

   Số trong ô không tính vào số đếm, nên không tốn chữ.
3. **Fragment:** tách hàng $r=1$ thành ba lượt (*băm*, *đo đuôi*, *giữ đuôi dài nhất*); các hàng sau giữ nguyên mỗi lượt một hàng. Tổng tăng từ 7 lên 9 lượt. Câu hỏi đổi thành: "$r=5$: $\mathrm d$ đến, băm $00111$. $R$ mới?". Không cho sẵn đuôi 0, để sinh viên tự làm cả *đo đuôi* lẫn *giữ đuôi dài nhất*.

**`s02-07`: chỉ giữ cài đặt** (chi phí chuyển sang trang mới, xem Ưu tiên 3). Ba điểm, mỗi điểm kèm lý do:

- "Giá trị băm $0^L$: trả $L$ riêng, nếu không vòng chia 2 không dừng." Lấy từ `do_dai_duoi` của gói mã.
- "$R=-1$ cho dòng rỗng."
- "Hạt giống của $h$ cố định suốt dòng: đổi giữa chừng thì phần tử lặp được tung lại."

**`s02-08`.** Thêm dòng thay số "Hàng $r=4$: $\mathcal S=\{a,b,c\}$, $\max(1,0,2)=2=R$", để không phải nhớ lại bảng. Bỏ cụm "số lần lặp" khỏi dòng cuối, để bài tập `s02-12` không bị lộ lời giải trước.

### Ưu tiên 3: định lý, trình tự đánh giá, bài tập

**Gộp `s02-09` và `s02-11` thành một trang** "Ngưỡng hai phía của $2^R$".

- Phát biểu định lý giữ nguyên, thêm "$\lambda$: hệ số lệch cho phép".
- Hình là H6′ (biểu đồ phân phối chia ba vùng, mục 4), thay cho dòng thay số "$\ell=8$: $0{,}020$" và hai dòng "Cận / Đúng".
- Dòng trực quan chuyển xuống `s02-10` để giữ trần 30.

**`s02-10`.** Viết lại dòng trực quan thành nguyên nhân: "**Trực quan.** Cao quá: *một* phần tử đuôi dài là đủ, nên cộng xác suất ($1/\lambda$). Thấp quá: *mọi* phần tử cùng đuôi ngắn, nên nhân xác suất (giảm theo hàm mũ)." Thêm "$\ell_1$, $\ell_2$: ngưỡng nguyên của $R$ ứng với $\lambda d$ và $d/\lambda$."

**Trang mới `s02-09` (đặt ngay sau `s02-08`): "Chi phí: tốt nhất, xấu nhất, trung bình".** Trang này sửa cả hai chỗ lệch của bước đánh giá. Nội dung:

- **Thời gian mỗi phần tử:** tốt nhất 1 lần đọc bit (bit cuối là 1, xác suất ½); xấu nhất $L$ lần (giá trị $0^L$); trung bình dưới 2 lần, vì $\mathbb E[\rho]=\sum_{\ell\ge1}2^{-\ell}<1$ theo Bổ đề 09.8.
- **Bộ nhớ:** $R\in\{-1,\ldots,L\}$, tức $\lceil\log_2(L+2)\rceil$ bit: 7 bit khi $L=64$, 6 bit khi $L=32$.
- **Độ chính xác, trường hợp xấu nhất:** nếu mọi phần tử cùng một giá trị băm (đều nhưng không độc lập), $R$ có phân phối như khi $d=1$.
- **Lưu ý về nguồn:** dòng "trung bình dưới 2" không có nguyên văn trong ghi chú. Theo P1, cần thêm câu này vào ghi chú §2.3 hoặc ghi rõ ở mục 9 trước khi lên mặt trang.

**`s02-12`.** Giữ Bài tập 09.2 làm câu (a). Thêm câu (b) lấy từ đoạn sau chứng minh Mệnh đề 09.10: "Nếu mỗi lần gọi $h$ trả một chuỗi mới, $R$ đo gì?". Lời giải: đo độ dài dòng thay cho $d$. Câu (b) đưa phản ví dụ về tính tất định lên mặt trang mà không làm chật `s02-08`. Thêm câu nối sang mạch 3: "Một hàm băm: $2^R$ luôn là lũy thừa của 2."

---

## 4. Hình đề xuất

**H5 (vẽ lại, `s02-03`): đuôi băm của bốn phần tử.**

- Năm chuỗi 5 bit xếp dọc, nhãn bên trái lần lượt "a", "b", "c", "d", "0⁵": `10110`, `01011`, `11100`, `00111`, `00000`.
- Các bit 0 ở cuối được tô nền nhạt `term-a`, viền liền. Nhãn bên phải: "ρ = 1", "ρ = 0", "ρ = 2", "ρ = 0", "ρ = L".
- Một ngoặc chỉ vào chuỗi của c, nhãn "R = 2".
- Khẳng định của hình: "Đuôi dài nhất: c, $2^2=4$."

**H5b (mới, `s02-04`): bậc thang mỗi bậc còn một nửa.**

- Bốn bậc xếp từ dưới lên, mỗi bậc là một hàng thẻ tên phần tử:
  - $\ell\ge0$: a, b, c, d
  - $\ell\ge1$: a, c
  - $\ell\ge2$: c
  - $\ell\ge3$: bậc trống, viền đứt
- Bên phải mỗi bậc là số kỳ vọng $4\cdot2^{-\ell}$: "4", "2", "1", "0,5".
- Bậc cao nhất còn phần tử có viền đậm `term-a`, nhãn "R = 2". Mũi tên từ bậc "1" sang chữ "log₂ d" (6 nhãn, dưới mức tối đa 7).
- Khẳng định của hình: "Kỳ vọng còn 1 ở bậc 2, đúng chỗ $R$ dừng."

**H6′ (thay H6, trang gộp `s02-09`/`s02-11`): $2^R$ rơi vào đâu khi $d=1\,000$.**

- Biểu đồ cột $\Pr[R=\ell]$. Trục hoành ghi luôn giá trị $2^R$: 128 (gộp mọi $R\le7$), 256, 512, 1 024, 2 048, 4 096, 8 192, ≥16 384. Chiều cao cột lần lượt là 0,020; 0,122; 0,234; 0,238; 0,169; 0,102; 0,056; 0,059. Các số này tính từ $\Pr[R<\ell]=(1-2^{-\ell})^{1000}$, cộng lại bằng 1, và cần thêm vào mục 9.
- Vạch dọc nét đứt nhãn "d = 1 000".
- Ba vùng nền có kiểu nét khác nhau, mỗi vùng ghi giá trị đúng và cận:
  - "thấp: 0,020" (cận ≤ 0,135), gồm cột ≤ 128;
  - "giữa: 0,763" (cận ≥ 0,615), gồm 256–2 048;
  - "cao: 0,217" (cận ≤ 0,25), gồm ≥ 4 096.
- Khẳng định của hình: "Giá trị đúng $0{,}763$, định lý bảo đảm $0{,}615$; mọi ước lượng là lũy thừa của 2."
- Hình này bỏ được nhãn "thấp: 0,020" đặt trên cột cao 0,98 của H6 cũ, vốn dễ gây hiểu nhầm. Trục $2^R$ còn cho thấy giới hạn mở mạch 3 mà không cần thêm chữ.

---

## 5. Ngân sách trang (trần 72, NT-DSFA-16)

| Thay đổi | Trang | Bù bằng |
|---|---|---|
| Thêm "Chi phí: tốt nhất, xấu nhất, trung bình" | +1 (sau `s02-08`) | gộp `s02-09` và `s02-11` (−1) |
| Ý tưởng, H5b, giả thiết băm lý tưởng | 0 | sắp lại trong `s02-03`, `s02-04`; bảng của `s02-04` chuyển vào hình |
| Thêm cột và fragment ở `s02-06` | 0 | chỉ thêm lượt bấm |

Mạch 2 vẫn 13 trang; phần giảng vẫn 71/72. Phải đo lại bằng `deck_lint.py` ở `s02-03`, `s02-04` (trần 30, có hình), trang gộp định lý (trần 30) và `s02-10` (trần 50). Nếu `s02-03` vượt trần, chuyển dòng $2x\bmod32$ xuống ghi chú diễn giả.

---

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
