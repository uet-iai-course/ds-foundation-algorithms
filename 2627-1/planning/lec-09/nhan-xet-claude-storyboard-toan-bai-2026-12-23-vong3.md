# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `216ee54` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 9,0; Liên kết ví dụ–toán 9,0; Cân bằng trực giác–chứng minh 9,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 09, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mục "Mặt trang" và hình dự kiến, và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mục "Mặt trang" và hình dự kiến.
Chỗ nào mục "Mặt trang" và hình dự kiến không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Nội dung nguồn là ghi chú bài giảng, tệp `ghi-chu.md`.
Mặt trang và hình dự kiến của mọi mạch (không có ghi chú diễn giả) ở `storyboard-cac-mach.md`; dùng tệp này để kể lại và chấm cả bài.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ L10-4-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mục "Mặt trang" và hình dự kiến. "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét storyboard Bài 09 (bản sau vòng 2): mạch truyện cả bài

Mã trang viết gọn `sKK-mm` cho `lec09-sKK-mm`. Các con số mật độ lấy từ mục 10 của storyboard. Ghi chú bài giảng là nguồn đối chiếu.

## Tóm tắt

- **Phần lớn đề xuất lần trước đã làm.** P1, P3, P6, P7, P8, P10, P11, P12 làm tốt. P2, P4, P9, P14 làm một phần. P5 làm theo cách khác: lý do của $2^{-\ell}$ nay nằm ở công thức của `s02-04` thay vì trên H5. P13 chưa làm, có lý do.
- **Còn bốn chỗ sinh viên không tự kể lại được:**
  1. `s01-11`: đặc tả bài toán cửa sổ không có giới hạn bộ nhớ, dù Định nghĩa 09.4 có. Thiếu giới hạn thì bộ đệm vòng đã là lời giải, và tính chất ở `s04-01` ("dưới $N$ bit") không có chỗ dựa.
  2. `s06-01`: Count-Min "$14\,000$ bộ đếm" không so được với lời giải chính xác. `s01-05` chỉ ghi "mỗi IP một bộ đếm", không nói có bao nhiêu IP.
  3. `s03-02`, `s03-04`: Hệ quả nói "trung vị của $q$ ước lượng", nhưng không nối với thủ tục trên listing (GỘP-ƯỚC-LƯỢNG với $g=q$). Mặt trang cũng không trả lời câu "$g=1$, $g=q$ cho gì" của trang listing. Cận cho trường hợp gộp nhóm chỉ có ở ghi chú diễn giả.
  4. Mạch 5 trả lời một câu hỏi không có trong câu hỏi trung tâm. Hàng 3 của `s06-02` còn chọn "DGIM" cho "từng IP", trong khi `s05-01` vừa nói mỗi phần tử một DGIM là quá tốn.
- **Lệch trình tự NT-DSFA-14 còn lại đều nhẹ:**
  - `s02-07` đặt chi phí trước bất biến. Quyết định của trang ghi lý do "(mục 12)", nhưng mục 12 không có dòng đó.
  - Độ phức tạp của gộp ước lượng và AMS chỉ nằm trong chú thích `▷` của listing. Như vậy trái quy ước `▷` của chính storyboard (mục 0, điểm 4).
  - Bài toán phần tử phổ biến chưa có ứng dụng ở mạch 1.
- **Đồng bộ tài liệu:** còn tám chỗ lệch giữa storyboard chung và tệp các mạch (mục 6).
- **Ngân sách trang:** mọi đề xuất đều sửa tại chỗ, phần giảng giữ **72/72**. Trung vị mật độ phần giảng đang đúng 30 (34 trên 66 trang ≤ 30). Vì vậy đề xuất nào đẩy một trang ≤ 30 lên quá 30 cũng nêu luôn chỗ bù.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa trên "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của bài

Một trang web cần ba con số:
- số IPv4 khác nhau;
- số yêu cầu của từng IP;
- số đó trong $10^9$ yêu cầu gần nhất.

Đếm chính xác thì phải giữ $2^{32}$ bit (512 MiB), mỗi IP một bộ đếm 30 bit, và mỗi IP $10^9$ bit (125 MB) (`s01-05`). Bài hỏi: nhớ ít hơn nhiều thì sai bao nhiêu?

Bài tách thành hai bài toán (`s01-04`, `s01-08`, `s01-11`):
- đếm trên toàn dòng ($F_0$, $F_2$, $f_u$): đi qua Flajolet–Martin, gộp ước lượng, AMS, Count-Min;
- đếm bit 1 trong cửa sổ: đi qua DGIM, rồi cửa sổ suy giảm và phần tử phổ biến.

Bài kết bằng H18 (147 bit thay cho $2^{32}$ bit; $2\,130$ bit thay cho $10^9$ bit), một câu hỏi chọn thuật toán, hai bảng kể lại thuật toán và một bảng giả thiết.

**Không rút ra được từ trang chiếu:**
- `s01-11`: vì sao không dùng bộ đệm vòng. Trang đặc tả không có "Giới hạn". Sinh viên phải tự nhớ hàng 3 của `s01-05` mới hiểu vì sao bài toán khó.
- `s06-01`: Count-Min "$14\,000$ bộ đếm" nhỏ hơn đếm chính xác bao nhiêu. Hai hàng còn lại có tỷ số ("≈ 29 triệu lần", "≈ 469 nghìn lần"), hàng này thì không. Khi $d=1\,000$ (câu tự kiểm tra 3 của ghi chú), đếm chính xác còn rẻ hơn. Ý cần nói ra là Count-Min **không phụ thuộc $d$**.
- Mạch 5 bắt đầu từ "sản phẩm nào đang được mua nhiều?" (`s05-01`). Câu này không thuộc ba yêu cầu của `s01-05`, dù đoạn mở của ghi chú có liệt kê "phần tử phổ biến gần đây" trong năm đối tượng.

### 1.2 Từng thuật toán

**Flajolet–Martin (mạch 2)**
- *Ý tưởng:* băm từng phần tử, nhớ độ dài lớn nhất $R$ của đoạn bit 0 ở cuối giá trị băm (đuôi), rồi đoán $d\approx2^R$.
- *Các bước* (`s02-05`, `s02-06`):
  - khởi tạo $R=-1$;
  - mỗi phần tử: băm, đo đuôi, giữ số lớn hơn;
  - khi được hỏi: trả $2^R$, hoặc 0 nếu chưa đọc gì.
- *Vì sao giải được:*
  - có $2^{L-\ell}$ trong $2^L$ chuỗi có đuôi ít nhất $\ell$ (`s02-04`), nên số phần tử đuôi dài trung bình là $d\,2^{-\ell}$;
  - số này giảm một nửa mỗi bậc và còn khoảng 1 khi $2^\ell\approx d$;
  - phần tử lặp cho lại cùng giá trị băm nên không đổi $R$ (`s02-06`, `s02-08`, `s02-12`).
- *Khác lời giải trước:* đếm đúng cần $\lvert\mathcal U\rvert$ bit (`s02-01`, H4); thuật toán chỉ giữ 7 bit (`s02-07`).
- *Đủ.* Sinh viên phải tự đếm "ℓ bit cuối cố định, $L-\ell$ bit tự do", nhưng làm được.

**Gộp ước lượng (mạch 3, cải tiến)**
- *Ý tưởng:* chạy $q$ hàm băm, lấy trung bình trong từng nhóm, rồi lấy trung vị các trung bình. Trung vị lo độ tin cậy, trung bình nhóm lo việc thoát khỏi lũy thừa của 2 (`s03-02`).
- *Các bước:* chia $q$ ước lượng thành $g$ nhóm liên tiếp, tính trung bình từng nhóm, sắp tăng, lấy giá trị giữa. Ví dụ: 4, 5, 10 cho trung vị 5 (H8).
- *Vì sao giải được:*
  - trung bình thuần bị giá trị lớn hiếm kéo lệch: kỳ vọng 33 khi $d=1$;
  - trung vị thuần kẹt ở lũy thừa của 2: sai ≥ 28% khi $d=400$ (H7);
  - một giá trị 16 chỉ làm hỏng một nhóm.
- *Khác Flajolet–Martin:* dùng $q$ hàm, tốn $7q$ bit (chú thích `▷` của listing).
- **Không rút ra được:**
  - `s03-04`: Hệ quả có áp cho GỘP-ƯỚC-LƯỢNG với $g<q$ không? Trang không nói. Lời giải cho việc của sinh viên ở `s03-02` ("$g=1$, $g=q$") cũng không có trên mặt trang. Ghi chú có cả hai ý: "Trường hợp biên" của Thuật toán 09.14 và câu sau Hệ quả 09.16.
  - Vì sao cận $0{,}0029$ của trung vị thuần không mâu thuẫn với "kẹt ở lũy thừa của 2". Câu trả lời là sai 28% vẫn nằm trong mức "lệch 8 lần", nhưng sinh viên phải tự suy.

**Biến AMS (mạch 3, thuật toán phụ)**
- *Ý tưởng:* chọn một vị trí ngẫu nhiên, đếm phần tử ở đó xuất hiện bao nhiêu lần từ vị trí ấy về sau (H9).
- *Các bước* (`s03-07`, `s03-08`):
  - rút trước $s$ vị trí;
  - mỗi phần tử: tăng bộ đếm của các biến đang giữ nó, rồi mở biến mới nếu vị trí hiện tại được rút; tăng trước để không đếm đôi;
  - cuối dòng: lấy trung bình các $r(2v-1)$.
- *Vì sao giải được:*
  - các vị trí của $u$ cho $1,3,\ldots,2f_u-1$, cộng lại được $f_u^2$;
  - nhân $r$ để bù xác suất $1/r$;
  - ví dụ số: $25+16+9+9=59$ (`s03-09`).
- *Khác Flajolet–Martin:* tách được hai dòng cùng $F_0=11$.
- *Đủ.* Chi phí chỉ đọc được trong chú thích `▷`.

**Count-Min (mạch 3, thuật toán phụ)**
- *Ý tưởng:* nhiều phần tử dùng chung ô đếm. Ô bằng tần suất cộng nhiễu, nên ô nhỏ nhất gần nhất (H10: 104, 78, 90).
- *Các bước:* mỗi phần tử cộng 1 vào ô của nó ở mỗi hàng; khi hỏi thì lấy ô nhỏ nhất (`s03-13`, `s03-14`).
- *Vì sao giải được:*
  - mỗi hàng nhiễu quá $2r/m$ với xác suất ≤ ½ (Markov);
  - mọi hàng cùng hỏng với xác suất ≤ $2^{-t}$;
  - $r/\kappa$ và $\varepsilon$ có nghĩa bằng lời (`s03-15`).
- *Khác AMS:* trả lời cho từng phần tử, và chỉ đếm thừa.
- *Đủ.* Còn nhẹ: vì sao họ hàm hằng không phổ dụng (việc của sinh viên ở `s03-12`) chưa có lời giải trên mặt trang.

**DGIM (mạch 4)**
- *Ý tưởng:* gom bit 1 gần đây thành thùng cỡ lũy thừa của 2, càng cũ càng lớn; truy vấn chỉ cắt ngang tối đa một thùng (H12).
- *Các bước:*
  - cập nhật: tăng $r$, xóa thùng hết hạn; bit 1 thì thêm thùng cỡ 1; ba thùng cùng cỡ thì gộp hai thùng cũ nhất, như phép nhớ khi cộng 1 nhị phân (`s04-04`, H13);
  - truy vấn: tìm thùng biên, cộng đủ các thùng mới hơn, cộng nửa thùng biên (H14).
- *Vì sao giải được:*
  - các thùng mới hơn có đủ mọi cỡ nhỏ hơn, nên phần đoán sai không quá nửa đáp số (H15, `s04-11`);
  - gộp hai thùng mới nhất sẽ phá quy tắc 6.
- *Khác ba cấu trúc trước:* làm việc trong cửa sổ, bảo đảm tất định.
- *Đủ.* Việc của sinh viên ở `s04-07` (vì sao lưu mốc theo modulo $N$ vẫn khôi phục được vị trí) chưa có lời giải trên mặt trang. Mức nhẹ.

**Phần tử phổ biến (mạch 5, cải tiến)**
- *Ý tưởng:* mỗi phần tử có điểm giảm theo tuổi; chỉ giữ điểm ≥ $\theta$.
- *Các bước* (`s05-04`, `s05-05`): nhân mọi điểm với $1-c$, cộng 1 cho phần tử vừa đến, xóa điểm dưới $\theta$.
- *Vì sao giải được:*
  - tổng mọi điểm nhỏ hơn $1/c$, nên có ít hơn $1/(c\theta)$ điểm đạt ngưỡng;
  - điểm giữ đi cùng truy hồi; tạo mới bằng 1, không vượt điểm thật (`s05-06`).
- *Khác DGIM:* không biên cứng; một bảng nhỏ cho mọi phần tử thay vì 26,6 GB.
- *Gần đủ.* Hàng "tuổi" ở `s05-03` cho tính lại $0{,}768$. Hàng 7–13 của `s05-05` nay đọc được. Còn một chỗ: chú thích "▷ xóa dưới ngưỡng **(mới)**" của listing không rõ "mới" là phần tử mới hay bước mới.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| $F_p$ (`s01-07`) | Lấy số lần xuất hiện của mỗi phần tử, nâng lũy thừa $p$, cộng lại; $0^0=0$ nên $F_0$ chỉ đếm phần tử đã gặp; riêng $\mathrm a$ góp 25/59 | Đủ |
| $2^{L-\ell}/2^L$, $d\cdot2^{-\ell}$ (`s02-04`) | Tỷ lệ chuỗi có ℓ bit cuối là 0; nhân số phần tử ra số phần tử đuôi dài trung bình | Phải tự hiểu $2^{L-\ell}$ đếm gì; làm được |
| $(1-2^{-\ell})^d$ (`s02-09`) | Một phần tử đuôi ngắn; độc lập nên mũ $d$ | Đủ |
| Hai phía (`s02-10`) | Cao quá chỉ cần một đuôi dài, nên cộng xác suất; thấp quá cần mọi đuôi ngắn, nên nhân | Đủ |
| $\mathbb E[2^R]=L/2+1$ (`s03-01`) | Mỗi đuôi $\ell$ góp ước lượng $2^\ell$ nhân xác suất $2^{-(\ell+1)}$, mỗi số hạng ½; số hạng cuối là chuỗi toàn 0 | Đủ |
| $(4\eta)^{g/2}$ (`s03-04`, `s03-05`) | Trung vị ra ngoài thì quá nửa ra ngoài; đếm cách chọn nhân xác suất cùng ra ngoài | Áp cho nhóm hay không: thiếu (mục 1.2) |
| $X=r(2v_I-1)$ (`s03-07`) | Bộ đếm hậu tố thành số lẻ; nhân $r$ để bù xác suất chọn | Đủ |
| $\mathbb E[X]=F_2$ (`s03-09`) | Mỗi $u$ góp $1+3+\cdots=f_u^2$ | Đủ |
| $A_j=f_u+Z_j$, min (`s03-12`) | Ô bằng tần suất cộng nhiễu va chạm | Đủ |
| Bảo đảm Count-Min (`s03-15`, `s03-16`) | $m$ đủ lớn để $2r/m\le\varepsilon r/\kappa$; mỗi hàng hỏng ≤ ½; nhân qua $t$ hàng | Đủ |
| $\widehat y_k=T+\lvert b^*\rvert/2$ (`s04-06`) | Cộng đủ các thùng mới hơn, đoán nửa thùng biên | Đủ |
| $y_k=T+\pi$ (`s04-11`) | Phần cộng đủ ≥ $2^\mu-1$, phần đoán sai ≤ $2^{\mu-1}$ | Đủ |
| $D_r=(1-c)D_{r-1}+x_r$ (`s05-02`) | Tổng cũ giảm theo tỷ lệ, cộng phần tử mới | Đủ |
| $\Lambda\theta\le\sum\widehat D\le\sum D<1/c$ (`s05-06`) | $\Lambda$ điểm, mỗi điểm ≥ $\theta$; điểm giữ không vượt điểm thật (dòng bất biến); tổng điểm thật < $1/c$ | Đủ |

Ý 3 làm được đầy đủ. Chỗ hở duy nhất ($M$ áp cho nhóm hay không) là chuyện thuật toán áp kết quả nào, không phải chuyện đọc công thức.

---

## 2. Đề xuất lần trước: đã làm gì, tốt đến đâu

| Đề xuất | Trạng thái | Nhận xét |
|---|---|---|
| P1 `s03-02`, `s03-04` vai của hai tầng | Phần lớn | Dòng ý tưởng chia việc rõ; Hệ quả ghi "trung vị của $q$ ước lượng". Còn thiếu: chưa gọi thẳng "GỘP-ƯỚC-LƯỢNG với $g=q$" như ghi chú, chưa có trường hợp biên, chưa có câu "cùng cận cho trung bình nhóm" |
| P2 `s06-01` đủ ba hàng | Một phần | Hàng Count-Min chỉ là dòng chữ, không có thanh, không có tỷ số. Trường "Mục đích" vẫn ghi "hai yêu cầu" |
| P3 `s01-05` hàng 2 | Tốt | "mỗi IP một bộ đếm 30 bit" hết hở lôgic và bỏ được $d$. Hệ quả mới: không biết số IP thì không so được với Count-Min |
| P4 độ phức tạp | Một phần | Có, nhưng chỉ trong chú thích `▷` của listing (`s03-02`, `s03-07`). Chi phí truy vấn (sắp $g$ số) bị bỏ |
| P5 H5 "½" | Làm khác | $2^{L-\ell}/2^L$ trong công thức `s02-04` là đủ. Phản ví dụ $2x\bmod32$ trở lại mặt trang `s02-03`, khớp việc của sinh viên |
| P6 `s02-12` câu nối | Tốt | "4, 2, 8, 16, 4" khớp H8 và lead `s03-00` |
| P7 `s05-03`, `s05-05`, `s05-06` | Tốt | "dòng bit “$x_i=u$”" nối với mạch 1. Hàng tuổi cho tính lại $0{,}768$. Hàng 7–13 theo $x_{r-2}$, $x_{r-1}$, $x_r$ đúng (đã kiểm: bộ ba cuối khác nhau ở mọi $r=7..13$). Bất biến có lý do |
| P8 `s03-07` chú giải | Tốt | |
| P9 HyperLogLog | Một phần | "đuôi dài nhất mỗi nhóm giá trị băm" nối với mạch 2. Chữ "nhóm" dễ lẫn với "trung bình nhóm" của mạch 3 (mục 5, Đ8) |
| P10 `s01-02` | Tốt | Ba công thức hiển thị theo thứ tự cận hợp, độc lập, Markov |
| P11 `s02-07` tốt nhất | Tốt | Thứ tự chi phí trước bất biến giữ, nhưng chưa ghi vào mục 12 như Quyết định nói |
| P12 `s01-13` Flink | Tốt | "$86\,400$ giá trị" khớp ghi chú §1.3 |
| P13 `s03-06b` | Chưa làm, hợp lệ | Cần tác giả quyết |
| P14 đồng bộ | Một phần | Bảng mạch hàng 3 và liên kết 2 → 3 đã sửa. Mục 16 vẫn ghi dòng chi phí `s03-02` cũ; còn lỗi mới (mục 6) |

---

## 3. Mạch truyện: thứ tự, câu hỏi, đầu ra, liên kết

| Mạch | Câu hỏi mở (mặt trang) | Đầu ra thấy được | Nhận xét |
|---|---|---|---|
| 1 | `s01-05` bảng giá; `s01-12` cửa sổ | Hai đặc tả có giá chính xác | Tốt. Đặc tả `s01-11` thiếu "Giới hạn" |
| 2 | `s02-01` đếm đúng cần $\lvert\mathcal U\rvert$ bit | 7 bit; $0{,}615$ so với $0{,}763$ (H6) | Tốt. Câu nối `s02-12` bằng số |
| 3 | `s03-01`; `s03-06`, `s03-11` mở bằng "Nhắc lại:" | $0{,}0029$; $\mathbb E[X]=F_2$; $\widehat f_u\ge f_u$ | Ba phần có mốc rõ. Nút $g$ / $g=q$ còn lỏng |
| 4 | `s04-01` | 60 thùng, $2\,130$ bit; sai ≤ 50% | Tốt nhất bài |
| 5 | `s05-01` "sản phẩm nào…" | ít hơn $1/(c\theta)$ điểm | Câu hỏi ngoài câu hỏi trung tâm |
| 6 | `s06-01` | H18; `s06-02` – `s06-05` | Hàng Count-Min thiếu tỷ số; hàng DGIM "từng IP" ngược với `s05-01` |

| Liên kết | Trên mặt trang | Còn thiếu |
|---|---|---|
| 1 → 2 | `s01-08` $2^{32}$ bit; `s02-01` | — |
| 2 → 3 | `s02-12` "4, 2, 8, 16, 4"; lead `s03-00` | — |
| 3 → 4 | `s03-17` "$f_{\mathrm a}=5$; 8 vị trí cuối: 3" | — |
| 4 → 5 | `s05-01` 26,6 GB, biên cứng, H16 | Câu hỏi đổi sang "sản phẩm", không quay về trang web |
| 5 → 6 | `s05-05` "Cuối dòng: …" | — |

Thứ tự bảy mạch hợp lý, không cần đảo.

---

## 4. Kiểm trình tự NT-DSFA-14

| # | Trang | Bước | Chỗ lệch |
|---|---|---|---|
| 1 | `s01-11` | 1 | Đặc tả bài toán 2 thiếu giới hạn bộ nhớ ("ít hơn nhiều so với $N$ bit", Định nghĩa 09.4). Đặc tả bài toán 1 ở `s01-08` thì có |
| 2 | `s01-11` → `s04-01` | 1–3 → 4 | Bài toán 2 được đặt ở mạch 1, nhưng phải qua hai mạch (khoảng 30 trang) mới tới tính chất. Đây là hệ quả của quy tắc "ứng dụng ở mạch 1"; `s04-01` có "Nhắc lại:" nên chấp nhận |
| 3 | `s02-07` → `s02-08` | 7, 8 | Chi phí đứng trước bất biến. Lý do "như Bài 08" chưa ghi vào mục 12. Trường hợp trung bình không có vì ghi chú không có số; chấp nhận |
| 4 | `s03-02`, `s03-07` | vòng rút gọn | Độ phức tạp chỉ nằm trong chú thích `▷`. Mục 0 điểm 4 quy định `▷` mang nhãn bước in nghiêng của ghi chú (GC29), nhưng nay có `▷ chi phí: …`, `▷ tăng trước: không đếm đôi`, `▷ ban đầu r = 0 …`, `▷ … (mới)` |
| 5 | `s03-04` | 9 → 8 | Kết quả chứng minh cho $g=q$; listing đặt $g$ tổng quát; trường hợp biên của Thuật toán 09.14 không có trên mặt trang |
| 6 | `s03-06` – `s03-17` | vòng rút gọn | Hai thuật toán phụ dài 5 và 7 trang, có trang chứng minh. Đây là lệch có chủ đích (mục tiêu 3, 4); `s03-10` (mở rộng) vượt vòng rút gọn |
| 7 | `s05-03` | 1, 3 | Bài toán phần tử phổ biến được phát biểu ở mạch 5 và không có ứng dụng ở mạch 1. Nhân Linux ở `s01-13` là ứng dụng của tổng suy giảm, không phải của phần tử phổ biến |
| 8 | `s02-06`, `s03-08`, `s03-14`, `s05-05` | 6 | Hiện dần bằng bảng vết, không hình; đạt "số liệu hiện dần", chấp nhận |

**Đã đạt:**
- listing có thủ tục con đặt tên và được gọi lại;
- bảy trang chạy tay đứng ngay sau listing, fragment chỉ thêm, không ẩn;
- không mã Python trên mặt trang;
- tính chất của hai bài toán có chứng minh (`s02-02`, `s04-01`);
- DGIM đi đủ vòng, có trường hợp tốt nhất, xấu nhất và khấu hao;
- ứng dụng nêu một lần cho mỗi bài toán, ở mạch 1;
- mỗi mạch 2–5 có bài tập cuối mạch, có lời giải.

---

## 5. Đề xuất (theo thứ tự ưu tiên)

Số đếm dưới đây là ước lượng; người viết deck đo lại bằng `deck_lint.py`.

**Đ1. `s01-11`: thêm giới hạn vào đặc tả.**
- Thêm dòng "**Giới hạn:** bộ nhớ ít hơn nhiều so với $N$ bit." (khoảng 30 → 38/40).
- Trang này đang ≤ 30, nên trung vị bị ảnh hưởng. Bù ở `s05-05`: bỏ "; giữ nhiều nhất 2" ở dòng "Cuối dòng" (32 → khoảng 28). Số "giữ 2" đã có ở `s05-06`.
- Kết quả: `s04-01` ("dưới $N$ bit") có chỗ dựa, và hai đặc tả cùng một khuôn.

**Đ2. `s03-02`, `s03-04`: nối Hệ quả với thủ tục trên listing.**
- `s03-02`: listing tách hai cột.
  - Cột trái: GỘP-ƯỚC-LƯỢNG và TRUNG-BÌNH-NHÓM.
  - Cột phải: TRUNG-VỊ, rồi hai dòng `▷ g = 1: trung bình thuần; g = q: trung vị thuần` và dòng chi phí hiện có.
  - Đó chính là "Trường hợp biên" của Thuật toán 09.14 và là lời giải cho việc của sinh viên. Chữ trong `<pre>` không tính, nên số đếm không đổi.
- `s03-04`:
  - Hệ quả thành "**Hệ quả.** GỘP-ƯỚC-LƯỢNG, $g=q$, $\lambda\ge6$:". Ghi chú viết đúng như vậy: "tức Thuật toán 09.14 với $g=q$". Bớt khoảng 7 từ.
  - Bổ đề thêm "($W_\gamma$: một ước lượng hay trung bình một nhóm)". Thêm khoảng 6 từ, nên trang giữ 40/40.
- Sinh viên khi đó kể được: cận $0{,}0029$ đúng cho trung vị thuần, và vẫn đúng khi gộp nhóm nếu mỗi trung bình nhóm lệch với xác suất ≤ $\eta$.

**Đ3. `s06-01`: nói đúng điều Count-Min tiết kiệm.**
- Đổi dòng thành "Từng IP: Count-Min $14\,000$ bộ đếm, không theo $d$; thừa quá $0{,}001\,r$ với xác suất $\le0{,}01$." (thêm 3).
- Bù bằng cách rút "**Giả thiết:** trung vị 21 hàm băm lý tưởng." thành "**Giả thiết:** băm lý tưởng." (bớt 3). Nhãn "FM, 21 hàm: 147 bit" của H18 đã ghi 21 hàm. Trang giữ 30/30h.
- Sửa trường "Mục đích" thành "ba yêu cầu".

**Đ4. `s06-02`: khép mạch 5 vào câu hỏi trung tâm.**
- Ô "Thuật toán" của hàng 3: "DGIM cho một IP; mọi IP cùng lúc: phần tử phổ biến".
- Bù: "IP khác nhau trong tháng" thành "IP khác nhau"; "chọn trong năm thuật toán" thành "chọn thuật toán". Nếu vẫn quá 40 thì bỏ "cho một IP".
- Sinh viên khi đó thấy vì sao `s05-01` nói "mỗi sản phẩm một DGIM: quá tốn", và mạch 5 có chỗ trong câu hỏi trung tâm. Ghi chú đoạn mở đã liệt kê "phần tử phổ biến gần đây", nên ý này không cần sửa ghi chú.
- Nếu tác giả muốn mạch 5 cũng mở bằng trang web, thì câu hỏi `s05-01` có thể thành "IP hay sản phẩm nào đang nhiều?". Đây là đổi lời văn so với ghi chú, cần tác giả quyết.

**Đ5. Quy ước `▷` (mục 0 điểm 4, mục 2).**
- Ghi rõ hai loại chú thích:
  - `▷` cuối dòng: nhãn bước của ghi chú (GC29);
  - `▷` trên dòng riêng: lưu ý về chi phí, thứ tự gọi, trạng thái ban đầu.
- Deck tô loại thứ hai bằng màu chữ phụ để sinh viên không tưởng đó là một bước.
- `s05-04`: "▷ xóa dưới ngưỡng (mới)" thành "▷ xóa dưới ngưỡng (ngoài truy hồi)".

**Đ6. `s02-07`:** thêm vào mục 12.3 một dòng: "Chi phí đứng trước bất biến, gộp với cài đặt như Bài 08 `s04-07`." Quyết định của trang đã trỏ tới mục 12.

**Đ7 (nhẹ). `s02-03`, H5:** thêm nhãn "mỗi bit: ½" trên đuôi `00` của c (nhãn thứ 6, không tính NT17). Hình khi đó chở đúng ý của công thức $2^{L-\ell}/2^L$ ở trang sau.

**Đ8 (nhẹ). `s01-10`:** "mỗi nhóm giá trị băm" thành "mỗi nhóm theo vài bit đầu", để chữ "nhóm" không lẫn với "trung bình nhóm" của mạch 3. Nếu ghi chú Nhận xét 09.12 dùng cách tách khác thì lấy chữ của ghi chú. Khoảng 40/40 (thêm 1 từ, bỏ "giá trị").

**Đ9 (nhẹ). Lời giải cho việc của sinh viên:**
- `s03-12` (họ hàm hằng: mọi cặp trùng ô với xác suất 1);
- `s04-07` (vị trí thật khôi phục từ $r\bmod N$).

Cả hai đặt vào ghi chú diễn giả nếu trang không còn chỗ. Đây là chỗ sinh viên tự học dễ kẹt.

### Ngân sách trang

| Thay đổi | Phần giảng | Trung vị |
|---|---|---|
| Đ1 (`s01-11` lên, `s05-05` xuống) | 0 | giữ 34/66 trang ≤ 30 |
| Đ2 – Đ9: sửa tại chỗ | 0 | không đổi |
| **Tổng** | **72/72** | **30** |

---

## 6. Đồng bộ storyboard chung với tệp các mạch

1. Mục 0 điểm 11 ghi "20 trang có hình; 19 hình mới; ba chồng `-run-0..2`, một chồng `-run-0..3`; 28 tệp". Thực tế:
   - mục 5 ghi 22 trang có hình;
   - có H20 (năm tệp `tk-*.svg`);
   - H13, H14 đều là chồng `-run-0..3`, nên có hai chồng `-run-0..2` (H3, H8) và hai chồng `-run-0..3`;
   - tổng là 15 + 14 + 5 = 34 tệp.
2. Bảng mạch hàng 5, cột câu hỏi: "lượt 9 của `s05-05`". Fragment của trang và mục 8 ghi lời giải ở **lượt 10** (bước *cộng điểm*).
3. Mục 4, hàng $D_r$, và mục 5, H17: khẳng định "Trực quan. Không cắt; tuổi 10 còn $0{,}35$." Mặt trang `s05-02` ghi "Không cắt, không nhớ phần tử rời đi." Cần chọn một câu.
4. `s06-01`, "Mục đích": "hai yêu cầu", trong khi Quyết định ghi đã đủ ba.
5. `s03-10`, "Mục đích": "và chi phí". Chi phí nay ở listing `s03-07`.
6. Mục 16, hàng `s03-02`: vẫn ghi dòng "Mỗi truy vấn: $q$ phép cộng, sắp $g$ số.", không còn trên mặt trang. Nên thêm ghi chú "(thay ở vòng 2)".
7. `s02-07`, Quyết định: trỏ "(mục 12)" nhưng mục 12 không có dòng tương ứng (Đ6).
8. Tên biến `c ← q/g` trong TRUNG-BÌNH-NHÓM trùng với hằng số suy giảm $c$ của mạch 5 và tên phần tử $\mathrm c$. Mã Python của ghi chú cũng dùng `c`. Nếu tác giả đồng ý, đổi thành `n` hay `cỡ` trên listing.

---

## 7. Chấm điểm

So với vòng trước, bản này tiến rõ ở các điểm sau:
- mạch 5 đọc được và tính lại được;
- AMS có lý do của $r$ và của thứ tự hai lời gọi;
- lý do của $2^{-\ell}$ đã nằm trên trang;
- bảng tổng kết kể lại được thuật toán;
- mọi công thức chính kể lại được bằng lời.

Vì ý 3 làm được đầy đủ, "Liên kết ví dụ–toán" lên 9.

"Ý đồ của mạch" vẫn dưới 9, vì phần Kể lại còn ba chỗ không rút ra được:
- `s01-11` thiếu giới hạn;
- `s06-01` không cho so Count-Min với đếm chính xác;
- mạch 5 nằm ngoài câu hỏi trung tâm.

"Hiểu trực quan thuật toán" vẫn dưới 9 vì chỗ hở $g$ / $g=q$ ở `s03-02`, `s03-04`. Chỗ này cũng giữ "Từ lý thuyết đến thuật toán" ở 8,5: định lý chưa được nối với thủ tục như nó được viết trên listing.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 9 |
| Liên kết ví dụ–toán | 9 |
| Cân bằng trực giác–chứng minh | 9 |
| Từ lý thuyết đến thuật toán | 8,5 |
