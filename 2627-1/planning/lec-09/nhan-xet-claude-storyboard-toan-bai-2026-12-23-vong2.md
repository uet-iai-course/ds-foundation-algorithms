# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `d163b2b` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-toan-bai-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 9,0; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét storyboard Bài 09 (bản sau vòng 1): mạch truyện cả bài

Mã trang theo storyboard: `sKK-mm` là `lec09-sKK-mm`.

## Tóm tắt

- **Phần lớn đề xuất lần trước đã làm, và làm tốt.**
  - `s01-05` có bảng giá của lời giải chính xác.
  - `s01-06` hiện dần bốn đáp số; `s01-07` có $0^0=0$.
  - Mỗi bài toán có một bảng ứng dụng ngay sau ví dụ của nó (`s01-10`, `s01-13`).
  - `s02-01` có câu nối từ tính chất sang ý tưởng.
  - Câu hỏi của `s02-06` nay hỏi về phần tử lặp.
  - $G$, $\eta$ ở `s03-04` và $\kappa$, $\varepsilon$ ở `s03-15` đã có nghĩa.
  - Mạch 4 có ý tưởng truy vấn trước listing, có lý do "phá quy tắc 6", và H14 thành chồng lớp.
  - `s01-04` là lưới hai nhánh.
  - Ba đề xuất thay đổi cấu trúc chưa làm, có lý do: `s03-06b`, H20 và ý (b) của `s02-12`.
- **Còn năm chỗ sinh viên không tự kể lại được:**
  1. `s03-04`: không rõ cận $0{,}0029$ với $q=21$ nói về trung vị thuần hay gộp nhóm. Trung vị thuần là cách `s03-01` vừa chê "bị kẹt".
  2. Mạch 3 không ghi chi phí của gộp ước lượng và của AMS, dù vòng rút gọn bắt buộc có độ phức tạp.
  3. `s01-05`, hàng 2: "số yêu cầu của một IP | $d$ bộ đếm". Một IP cho trước chỉ cần một bộ đếm, và $d$ chưa được định nghĩa.
  4. `s06-01` chỉ trả lời hai trong ba yêu cầu của `s01-05`.
  5. `s05-03` dùng ký hiệu chỉ báo $\mathbf 1[x_i=u]$ mà chưa giới thiệu; hàng 7–13 của `s05-05` vẫn khó đọc.
- **Lệch trình tự NT-DSFA-14 còn lại đều nhẹ.**
  - Thiếu độ phức tạp ở hai vòng rút gọn (gộp ước lượng, AMS).
  - `s02-07` đặt chi phí trước bất biến và thiếu trường hợp tốt nhất.
  - Bài tập `s02-12` trùng câu hỏi `s02-06`.
  - Bài toán phần tử phổ biến chỉ được phát biểu ở mạch 5.
- **Ngân sách trang:** mọi đề xuất dưới đây sửa tại chỗ, phần giảng giữ **72/72**. Một đề xuất tùy chọn đổi `s03-10` lấy `s03-06b`, số trang không đổi.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa trên "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của bài

Một trang web muốn biết ba điều: số địa chỉ IPv4 khác nhau trong tháng, số yêu cầu của một IP, và số yêu cầu đó trong $10^9$ yêu cầu gần nhất. Đếm chính xác tốn 512 MiB, $d$ bộ đếm và 125 MB (`s01-05`). Bài hỏi: bộ nhớ ít hơn rất nhiều thì đếm sai bao nhiêu?

Bài tách thành hai bài toán:
- đếm trên toàn dòng ($F_0$, $F_2$, $f_u$), đi qua Flajolet–Martin, gộp ước lượng, AMS, Count-Min;
- đếm bit 1 trong cửa sổ, đi qua DGIM rồi cửa sổ suy giảm.

Bài kết bằng hai con số (147 bit, $2\,130$ bit, `s06-01`) và bảng chọn cấu trúc.

**Không rút ra được từ trang chiếu:**
- `s01-05`, hàng 2: vì sao đếm cho *một* IP cần "$d$ bộ đếm". Một IP cho trước chỉ cần một bộ đếm, và $d$ chỉ được định nghĩa ở `s01-07`. `s06-02` lặp cùng chỗ hở ("một IP cho trước … Count-Min").
- `s06-01`: câu trả lời cho hàng 2 (Count-Min, $14\,000$ bộ đếm). Bảng ba hàng mở ở `s01-05` chỉ được khép hai hàng.

### 1.2 Từng thuật toán

**Flajolet–Martin (mạch 2)**
- *Ý tưởng:* băm mỗi phần tử, nhớ số bit 0 dài nhất ở cuối giá trị băm, rồi đoán $d\approx2^R$.
- *Các bước* (`s02-05`, `s02-06`):
  - đặt $R=-1$;
  - mỗi phần tử đến thì băm, đếm bit 0 cuối, giữ số lớn hơn;
  - khi được hỏi thì trả $2^R$, hoặc 0 nếu chưa đọc gì.
- *Vì sao giải được:*
  - đuôi dài $\ell$ hiếm, nên phải có cỡ $2^\ell$ phần tử khác nhau mới thường gặp (tiêu đề `s02-03`);
  - số phần tử có đuôi $\ge\ell$ trung bình là $d\,2^{-\ell}$, còn khoảng 1 khi $2^\ell\approx d$ (`s02-04`);
  - phần tử lặp cho lại giá trị băm cũ, nên không đổi $R$ (`s02-06`, `s02-08`).
- *Khác lời giải trước:* đếm đúng cần $\lvert\mathcal U\rvert$ bit (`s02-01`); thuật toán này chỉ giữ 7 bit (`s02-07`).
- **Không rút ra được:**
  - Vì sao xác suất là $2^{-\ell}$ (`s02-04`). "Mỗi bậc còn một nửa" là nhận xét về bảng số, không nói "mỗi bit cuối là 0 với xác suất 1/2".
  - Hàm băm nào thì hỏng (`s02-03`). Trường "việc của sinh viên" còn yêu cầu giải thích $2x\bmod32$, nhưng dòng đó đã rời mặt trang.
  - HyperLogLog ở `s01-10` liên quan gì tới Flajolet–Martin. Không trang nào nói.

**Gộp ước lượng (mạch 3, cải tiến)**
- *Ý tưởng:* chạy nhiều hàm băm, lấy trung bình trong từng nhóm, rồi lấy trung vị các trung bình (`s03-02`).
- *Các bước:* chia $q$ ước lượng thành $g$ nhóm liên tiếp, tính trung bình từng nhóm, sắp các trung bình, lấy giá trị giữa.
- *Vì sao giải được:*
  - trung bình bị giá trị lớn hiếm gặp kéo lệch: kỳ vọng 33 khi $d=1$ (`s03-01`);
  - trung vị thuần kẹt ở lũy thừa của 2: sai $\ge28\%$ khi $d=400$ (H7);
  - giá trị 16 chỉ làm hỏng một nhóm, trung vị bỏ nhóm đó, và 5 không là lũy thừa của 2 (H8).
- *Khác Flajolet–Martin:* dùng $q$ hàm thay cho một hàm.
- **Không rút ra được:**
  - `s03-04`: hệ quả "$\lambda=8$, $q=21$: $0{,}0029$" áp cho trung vị của 21 ước lượng (trung vị thuần, $g=q$) hay cho phép gộp nhóm? Trang không ghi. Vì `s03-01` vừa chê trung vị thuần, tôi hiểu thành mâu thuẫn. 147 bit ở `s06-01` cũng là 21 hàm của trung vị thuần.
  - Chi phí của gộp ước lượng ($q$ lần cập nhật mỗi phần tử, $q\cdot7$ bit). Không có ở mạch 3; 147 bit chỉ xuất hiện ở mạch 6.

**Biến AMS (mạch 3, thuật toán phụ)**
- *Ý tưởng:* chọn một vị trí ngẫu nhiên, đếm phần tử ở đó xuất hiện bao nhiêu lần từ vị trí ấy về sau (`s03-06`, H9).
- *Các bước* (`s03-07`, `s03-08`):
  - rút trước $s$ vị trí;
  - với mỗi phần tử, tăng bộ đếm của các biến đang giữ nó, rồi mở biến mới nếu vị trí hiện tại được rút;
  - cuối dòng, tính $r(2v-1)$ cho từng biến và lấy trung bình.
- *Vì sao giải được:*
  - các vị trí của $u$ cho $2v-1=1,3,\ldots$, cộng lại được $f_u^2$ (dòng "Trực quan." ở `s03-07`);
  - ví dụ số: $25+16+9+9=59$ (`s03-09`).
- *Khác Flajolet–Martin:* phân biệt được hai dòng cùng $F_0=11$ (`s03-06`).
- **Không rút ra được:**
  - Vì sao nhân $r$, lúc đang ở `s03-07`. Chú giải chỉ ghi "độ dài dòng"; lý do (bù xác suất $1/r$) chỉ có ở `s03-09`.
  - Bộ nhớ và thời gian của AMS (`s03-07`, `s03-10`). Trường "mục đích" của `s03-10` nói có chi phí, nhưng mặt trang không có.
  - Vì sao *tăng đếm* chạy trước *mở biến* (việc của sinh viên ở `s03-07`): không có lời giải trên mặt trang.

**Count-Min (mạch 3, thuật toán phụ)**
- *Ý tưởng:* nhiều phần tử dùng chung ô đếm. Ô bằng tần suất cộng nhiễu, nên ô nhỏ nhất là cận trên tốt nhất (H10: 104, 78, 90 cho $f_u\le78$).
- *Các bước* (`s03-13`, `s03-14`): mỗi phần tử cộng 1 vào ô của nó ở mỗi hàng; khi hỏi thì lấy ô nhỏ nhất.
- *Vì sao giải được:*
  - một hàng nhiễu quá $2r/m$ với xác suất $\le1/2$;
  - mọi hàng cùng hỏng với xác suất $\le2^{-t}$;
  - $r/\kappa$ là mức của phần tử chiếm $1/\kappa$ dòng, $\varepsilon$ là phần được sai của mức đó (`s03-15`, `s03-16`);
  - trên bảng $2\times3$: $r/m=5$, thực tế $Z=3$.
- *Khác AMS:* trả lời cho từng phần tử, và chỉ đếm thừa.
- **Không rút ra được** (nhẹ): vì sao cần họ phổ dụng chứ không chỉ "đều" (`s03-12`).

**DGIM (mạch 4)**
- *Ý tưởng:* gom bit 1 gần đây thành thùng cỡ lũy thừa của 2, càng cũ càng lớn. Truy vấn chỉ cắt ngang tối đa một thùng (`s04-02`).
- *Các bước:*
  - cập nhật: tăng $r$, bỏ thùng hết hạn, bit 1 thì thêm thùng cỡ 1; ba thùng cùng cỡ thì gộp hai thùng cũ nhất, như phép nhớ khi cộng 1 nhị phân (`s04-04`, `s04-05`);
  - truy vấn: tìm thùng biên, cộng đủ các thùng mới hơn, cộng nửa thùng biên (`s04-06`).
- *Vì sao giải được:*
  - gộp hai thùng mới nhất thì phá quy tắc 6 (`s04-05`);
  - các thùng mới hơn có đủ mọi cỡ nhỏ hơn, nên phần đoán sai không quá nửa đáp số (H15, `s04-11`).
- *Khác ba cấu trúc trước:* đếm trong cửa sổ, bảo đảm tất định.
- **Đủ.**

**Phần tử phổ biến (mạch 5)**
- *Ý tưởng:* mỗi phần tử có điểm giảm theo tuổi; chỉ giữ điểm $\ge\theta$.
- *Các bước* (`s05-04`, `s05-05`): nhân mọi điểm với $1-c$, cộng 1 cho phần tử vừa đến, xóa điểm dưới $\theta$.
- *Vì sao giải được:*
  - tổng mọi điểm nhỏ hơn $1/c$, nên có ít hơn $1/(c\theta)$ điểm đạt ngưỡng;
  - điểm giữ đi theo cùng truy hồi (nhãn (1), (2) trong listing), xóa rồi tạo lại thì mất phần cũ.
- *Khác DGIM:* không biên cứng; một bảng cho mọi phần tử thay vì 26,6 GB.
- **Không rút ra được:**
  - "$D_r$ của dòng chỉ báo $\mathbf 1[x_i=u]$" (`s05-03`): ký hiệu chỉ báo không có ở `s01-02` hay trang nào trước.
  - Hàng 7–13 của `s05-05`: "cũ nhất $1/4$, trước $1/2$, mới 1". Không rõ "cũ nhất" là của cái gì.
  - Lý do của (a) ở `s05-06`: trang chỉ ghi "quy nạp theo $r$". Phải tự ghép với `s05-04` mới ra.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Còn thiếu |
|---|---|---|
| $F_p$ (`s01-07`) | Lũy thừa $p$ của số lần xuất hiện, cộng theo phần tử; $0^0=0$ nên $F_0$ chỉ đếm phần tử đã gặp | Đủ |
| $d\cdot2^{-\ell}$ (`s02-04`) | Số phần tử nhân xác suất đuôi dài, ra số phần tử đuôi dài trung bình | Vì sao $2^{-\ell}$: chỉ gợi |
| $(1-2^{-\ell})^d$ (`s02-09`) | Một phần tử đuôi ngắn; độc lập nên mũ $d$ | Đủ |
| Hai cận (`s02-09`, `s02-10`) | Cao quá: một đuôi dài, nên cộng xác suất; thấp quá: mọi đuôi ngắn, nên nhân | Đủ (dòng "Trực quan." của `s02-10` rất tốt) |
| $\mathbb E[2^R]=L/2+1$ (`s03-01`) | Ước lượng nhân xác suất đuôi đúng $\ell$; mỗi số hạng $1/2$ | "Đúng $\ell$" bằng $2^{-\ell}-2^{-(\ell+1)}$ phải tự suy; trang không ghi ý "trung bình $q$ hàm tiến về 33" |
| $(4\eta)^{g/2}$ (`s03-04`, `s03-05`) | Cách chọn quá nửa nhóm nhân xác suất chúng cùng ra ngoài | $M$ là trung vị của gì ($g=q$ hay nhóm) |
| $X=r(2v_I-1)$ (`s03-07`) | Bộ đếm hậu tố thành số lẻ, nhân $r$ | Vai của $r$ chỉ rõ ở `s03-09` |
| $\mathbb E[X]=F_2$ (`s03-09`) | Mỗi phần tử góp $1+3+\cdots=f_u^2$ | Đủ |
| $A_j=f_u+Z_j$, min (`s03-12`) | Ô bằng tần suất cộng nhiễu va chạm; ô nhỏ nhất ít nhiễu nhất | Đủ |
| Bảo đảm Count-Min (`s03-15`, `s03-16`) | $m$ đủ lớn để $2r/m\le\varepsilon r/\kappa$; mỗi hàng hỏng với xác suất $\le1/2$; nhân qua $t$ hàng | Đủ |
| $\widehat y_k=T+\lvert b^*\rvert/2$ (`s04-06`) | Cộng đủ thùng mới hơn, đoán nửa thùng biên | Đủ |
| $y_k=T+\pi$ (`s04-11`) | Phần cộng đủ $\ge2^\mu-1$; phần đoán sai $\le2^{\mu-1}$ | Đủ |
| $D_r=(1-c)D_{r-1}+x_r$ (`s05-02`) | Tổng cũ giảm một tỷ lệ, cộng phần tử mới | Đủ |
| $\Lambda\theta\le\sum\widehat D\le\sum D<1/c$ (`s05-06`) | $\Lambda$ điểm, mỗi điểm $\ge\theta$, tổng không vượt tổng điểm thật | Bất đẳng thức giữa dựa vào (a), lý do phải ghép từ `s05-04` |

---

## 2. Đề xuất lần trước: đã làm gì, tốt đến đâu

| Đề xuất | Trạng thái | Nhận xét |
|---|---|---|
| Đ1 `s01-05` bảng giá | Đã làm, tốt | Câu hỏi trung tâm có số. Còn hai chỗ: hàng 2 hở lôgic, $d$ chưa định nghĩa. Phần "dùng lại bảng ở mạch 6" chưa làm: `s06-01` khép 2/3 |
| Đ2 `s01-06` bốn câu | Đã làm, tốt | Đáp số hiện dần; H1 bỏ cột đếm, không lộ đáp án |
| Đ3 $0^0=0$ | Đã làm, tốt | Thêm "$F_1=r$" |
| Đ4 ứng dụng | Đã làm, tốt hơn đề xuất | Tách hai bảng, mỗi bảng ngay sau ví dụ; có `PFMERGE` và Linux. Còn: HyperLogLog chưa được nối với Flajolet–Martin |
| Đ5 nối tính chất – ý tưởng, trực giác đuôi | Một phần | Câu nối `s02-01` và tiêu đề `s02-03` tốt. "Thang 1/2, 1/4, 1/8" không vẽ, nên lý do $2^{-\ell}$ vẫn mờ. Trường "việc của sinh viên" `s02-03` còn nhắc $2x\bmod32$ |
| Đ6 câu hỏi `s02-06`, xấu nhất | Phần lớn | Câu hỏi phần tử lặp, cột $2^R$ và $d$ thật, tô bit 0, "Xấu nhất $0^L$" đều tốt. Dòng "2, 8, 16" chỉ ở keys `s03-00`; keys không ngữ cảnh nên sinh viên không hiểu |
| Đ7 $G$, $\eta$ | Đã làm | Lộ ra vấn đề mới: $g=q$ (mục 1.2) |
| Đ8 `s03-06b`, bỏ `s03-10` | Chưa làm (cấu trúc) | Dòng "Trực quan." ở `s03-07` bù được phần lớn; "Chỉ ghi vị trí làm đổi một biến" đã có |
| Đ9 H20 Count-Min | Chưa làm | Ô bảng ghi thành phần $[\mathrm a{+}\mathrm d,\mathrm b,\mathrm c]$: chấp nhận được |
| Đ10 $\kappa$, $\varepsilon$ | Đã làm, tốt | |
| Đ11 mạch 4 | Đã làm, tốt | Ý tưởng truy vấn ở `s04-02`; phép nhớ nhị phân; quy tắc 6; H14 ba lớp, lớp 0 không lộ đáp án |
| Đ12 mạch 5 | Một phần | Dòng "Cuối dòng" và câu hỏi $r=14$ tốt. Hàng 7–13 còn khó; câu chỉ báo ở `s05-03` không đổi |
| Đ13 ý (b) `s02-12` | Chưa làm, lý do hợp lệ | Bài tập vẫn trùng `s02-06` |
| Đ14 lưới "Nội dung" | Đã làm, tốt | |

Mười một chỗ lệch NT-DSFA-14 nêu lần trước:
- Đã sửa: 3, 6, 7, 8.
- Sửa một phần: 1 (ứng dụng của biến thể đã có ở `s01-13`, bài toán phần tử phổ biến vẫn mới ở mạch 5), 4 (có xấu nhất; chưa có tốt nhất; chi phí vẫn đứng trước bất biến), 10.
- Giữ nguyên có lý do: 2, 5, 9.
- Còn nguyên: 11.

---

## 3. Mạch truyện: thứ tự, câu hỏi, đầu ra, liên kết

| Mạch | Câu hỏi mở (mặt trang) | Đầu ra thấy được | Nhận xét |
|---|---|---|---|
| 1 | `s01-05` bảng giá, `s01-12` câu hỏi cửa sổ | Hai đặc tả có giá chính xác (`s01-08`, `s01-11`) | Tốt. Hàng 2 của `s01-05` cần sửa chữ |
| 2 | `s02-01`: đếm đúng cần $\lvert\mathcal U\rvert$ bit, nên phải cho phép sai | 7 bit; $0{,}615$ so với $0{,}763$ (H6) | Tốt. Câu nối sang mạch 3 (`s02-12`) còn trừu tượng |
| 3 | `s03-01`; `s03-06`, `s03-11` mở bằng "Nhắc lại:" | $0{,}0029$; $\mathbb E[X]=F_2$; $\widehat f_u\ge f_u$ | Ba phần có mốc rõ. Nút thắt: `s03-04` mâu thuẫn bề ngoài với `s03-01` |
| 4 | `s04-01` | 60 thùng, $2\,130$ bit; sai $\le50\%$ | Tốt nhất bài |
| 5 | `s05-01` "sản phẩm nào đang được mua nhiều?" | $<1/(c\theta)$ điểm | Đổi sang câu hỏi mới. Lead `s05-00` và hàng Linux `s01-13` báo trước, nhưng câu hỏi không có trong `s01-05` |
| 6 | `s06-01` | H18 hai cặp thanh; `s06-02` – `s06-05` | Thiếu hàng 2 của `s01-05` |

| Liên kết | Trên mặt trang | Còn thiếu |
|---|---|---|
| 1 → 2 | `s01-08` 512 MiB, `s02-01` | — |
| 2 → 3 | `s02-12` "2^R luôn là lũy thừa của 2"; keys `s03-00` | Chưa có số cụ thể trên cùng dòng (2, 8, 16) |
| 3 → 4 | `s03-17` "$f_{\mathrm a}=5$; 8 vị trí cuối: 3" | — |
| 4 → 5 | `s05-01` 26,6 GB, biên cứng, H16 | — |
| 5 → 6 | `s05-05` "Cuối dòng: … điểm thật 0,768" | — |

Thứ tự bảy mạch hợp lý, không cần đảo.

---

## 4. Kiểm trình tự NT-DSFA-14 (bản hiện tại)

| # | Trang | Bước | Chỗ lệch |
|---|---|---|---|
| 1 | `s03-02` | 9, vòng rút gọn | Cải tiến gộp ước lượng không có độ phức tạp trên mặt trang. Nhật ký mục 16 ghi đã thêm "Mỗi truy vấn: $q$ phép cộng, sắp $g$ số.", nhưng mặt trang hiện tại không có dòng đó |
| 2 | `s03-07`, `s03-10` | vòng rút gọn | AMS không có độ phức tạp ($s$ cặp; $\le2s$ phép so mỗi phần tử) |
| 3 | `s03-04` | 9 → 8 | Kết quả chứng minh cho trung vị thuần, còn thuật toán là gộp nhóm. Trang không nói kết quả áp cho trường hợp nào |
| 4 | `s02-07` | 7, 8 | Chi phí đứng trước bất biến `s02-08`; có xấu nhất, thiếu tốt nhất (bit cuối là 1: đọc 1 bit). Ghi chú không có số trung bình, chấp nhận thiếu |
| 5 | `s03-06` – `s03-17` | vòng rút gọn | Hai thuật toán phụ gần đủ vòng: 5 và 7 trang, có trang chứng minh. Mục tiêu 3, 4 đòi chứng minh nên lệch có chủ đích; riêng `s03-10` (mở rộng) vượt vòng rút gọn |
| 6 | `s05-03` | 1 | Bài toán phần tử phổ biến phát biểu ở mạch 5. Ứng dụng của biến thể suy giảm đã ở `s01-13`. Lệch nhẹ |
| 7 | `s02-12` | 10 | Bài tập trùng câu hỏi `s02-06` và dòng cuối `s02-08` |
| 8 | `s02-06`, `s03-08`, `s03-14`, `s05-05` | 6 | Hiện dần bằng bảng, không hình. Đạt "số liệu hiện dần" (NT30); chấp nhận |

**Đã đạt:**
- listing có thủ tục con đặt tên và gọi lại;
- bảy trang chạy tay đứng ngay sau listing, fragment chỉ thêm;
- không mã Python trên mặt trang;
- tính chất của hai bài toán có chứng minh (`s02-02`, `s04-01`);
- DGIM đi đủ vòng, có tốt nhất, xấu nhất và khấu hao;
- ứng dụng nêu đúng một lần cho mỗi bài toán, ở mạch 1.

---

## 5. Đề xuất (theo thứ tự ưu tiên)

Số đếm là ước lượng; người viết deck đo lại bằng `deck_lint.py`.

**P1. `s03-04`, `s03-02`: nói rõ trung vị lo phần nào, trung bình nhóm lo phần nào.**
- `s03-02`: đổi dòng ý tưởng thành "Trung vị: hiếm lệch quá $\lambda$ lần; trung bình nhóm: thoát lũy thừa của 2." (khoảng 29/40).
- `s03-04`: "**Hệ quả.** Mẹo trung vị (median trick), $g=q$, $\lambda\ge6$:" (39/40).
- Ghi chú diễn giả nói rằng nhóm nhiều ước lượng cho cùng cận khi mỗi trung bình nhóm lệch với xác suất $\le\eta$ (đoạn sau Hệ quả 09.16).
- Storyboard chung, bảng mạch hàng 3, cột "Đầu ra": ghi "trung vị 21 hàm".

**P2. `s06-01`: khép đủ ba hàng của `s01-05`.**
- Thay hai dòng chữ bằng bảng `Yêu cầu | Bộ nhớ | Bảo đảm`:
  - IPv4 khác nhau | 147 bit | lệch quá 8 lần: $\le0{,}0029$
  - mỗi IP | $14\,000$ bộ đếm | thừa quá $0{,}001\,r$: $\le0{,}01$
  - $10^9$ yêu cầu cuối | $2\,130$ bit | sai $\le50\%$, chắc chắn
- Khẳng định của hình rút thành "Nhỏ hơn trên 470 nghìn lần."; giữ H18.
- Ô bảng chỉ đếm từ có chữ, nên khoảng 30/30h. Nếu vượt, bỏ chữ "chắc chắn": `s06-04` đã có.

**P3. `s01-05`, hàng 2:** đổi thành "số yêu cầu của từng IP | bộ đếm mỗi IP"; câu hỏi rút thành "bộ nhớ nhỏ hơn nhiều thì sai bao nhiêu?" (khoảng 40/40). `s06-02` cần tác giả sửa ghi chú: "địa chỉ được hỏi sau" (đã ở mục 18 của storyboard).

**P4. Độ phức tạp cho hai vòng rút gọn.**
- `s03-02`: thêm sau `<pre>`: "Chi phí: $q$ lần CẬP-NHẬT-FM mỗi phần tử; $q\cdot7$ bit khi $L=64$." (khoảng 38/40).
- `s03-10`:
  - rút dòng hồ chứa thành "Chưa biết $r$: giữ $s$ vị trí bằng hồ chứa (Bài 08)."
  - thêm "Chi phí: $s$ cặp (phần tử, bộ đếm); mỗi phần tử $\le2s$ phép so."
  - khoảng 40/40.

**P5. `s02-03`, H5: cho thấy vì sao xác suất là $2^{-\ell}$ mà không thêm chữ.**
- Trên hai bit 0 cuối của chuỗi c (`11100`) đặt hai dấu "½", nhãn "mỗi bit: ½" (nhãn thứ 7, ≤ 5 âm tiết, không tính vào NT17).
- Chuỗi `00000` tách xuống dưới trong khung nét đứt, nhãn "0⁵: ρ = 5" thay "ρ = L", để khỏi lẫn với giá trị của $h^{(1)}$.
- Sửa trường "việc của sinh viên" của `s02-03`: bỏ $2x\bmod32$.

**P6. `s02-12`: câu nối sang mạch 3 bằng số trên cùng dòng.** Thay "Một hàm băm: $2^R$ luôn là lũy thừa của 2." bằng "Năm hàm băm khác trên dòng này: 4, 2, 8, 16, 4." (Ví dụ 09.7; khoảng 40/40). Sinh viên gặp lại đúng các số này ở H8 (`s03-03`).

**P7. `s05-03`, `s05-05`, `s05-06`: bỏ ký hiệu lạ và cho lý do của (a).**
- `s05-03`: "Điểm (score) $D_r(u)$: cộng $(1-c)^{\text{tuổi}}$ mọi lần $u$ xuất hiện." thay dòng chỉ báo (giữ 40/40).
- `s05-05`, hàng 7–13: "ba phần tử khác nhau: $1/4$, $1/2$, $1$ | điểm $1/4$ | hai cuối" (giữ 40/40).
- `s05-06`:
  - đổi "quy nạp theo $r$" thành "cùng truy hồi; tạo lại chỉ mất phần cũ";
  - chuyển dòng "$c=10^{-6}$, …" sang ghi chú diễn giả (số này đã ở `s06-04`);
  - khoảng 46/50.

**P8. `s03-07`:** chú giải (1) đổi từ "độ dài dòng" thành "bù xác suất $1/r$" (6 âm tiết, không đổi số đếm).

**P9. `s01-10`:** ô "Cấu trúc" của hai hàng HyperLogLog thành "HyperLogLog (họ Flajolet–Martin)" (khoảng 33/40). Ứng dụng khi đó nói rõ vai trò của thuật toán sắp học, mà vẫn chỉ nêu ở mạch 1.

**P10. `s01-02`:** thay "Cận hợp, độc lập, Markov:" bằng "Cận hợp: xác suất của hợp $\le$ tổng; độc lập: của giao bằng tích." rồi dòng Markov (khoảng 40/40). Dòng "Trực quan." của `s02-10` (cộng xác suất / nhân xác suất) khi đó dựa thẳng vào trang này.

**P11. `s02-07`:** thêm "Tốt nhất: bit cuối là 1, đọc 1 bit." (khoảng 38/40). Thứ tự chi phí trước bất biến giữ như Bài 08, ghi vào mục 12.

**P12 (tùy chọn). `s01-13`:** ô Flink `AggregateFunction` thành "một giá trị mỗi cửa sổ: $86\,400$ giá trị". Số này suy trực tiếp từ đoạn Flink của ghi chú, và cho sinh viên thấy DGIM hơn ở đâu: vài chục thùng, mọi $k$.

**P13 (tùy chọn, cấu trúc). `s03-06b` thay `s03-10`:**
- Trang hình "các lớp của hình vuông": năm vị trí của $\mathrm a$ ghi 9, 7, 5, 3, 1; hình vuông $5\times5$ chia năm lớp chữ L cùng nền `term-b`; nhãn "25 = f_a²".
- Hồ chứa, chi phí và $F_p$ của `s03-10` chuyển xuống `s03-07` và ghi chú diễn giả `s03-09`.
- Số trang không đổi, mạch 3 gần vòng rút gọn hơn. Cần tác giả chốt, vì ngược quyết định Q2.

**P14. Đồng bộ storyboard chung:**
- bảng mạch hàng 3 (P1);
- liên kết 2 → 3 ghi theo P6;
- dòng `s03-02` ở mục 16 không còn khớp mặt trang.

### Ngân sách trang

| Thay đổi | Phần giảng |
|---|---|
| P1 – P12, P14: sửa tại chỗ | 0 |
| P13 (tùy chọn): thêm `s03-06b`, bỏ `s03-10` | +1 −1 |
| **Tổng** | **72/72** |

Hình: P5 sửa H5 (một nhãn, một khung). P13 thêm một tệp nếu được duyệt.

---

## 6. Chấm điểm

So với lần trước, bản này tiến bộ rõ: mọi cầu nối giữa các mạch đã nằm trên mặt trang, và mạch 4 đạt đủ các bước.

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" vẫn dưới 9, vì mục 1 còn chỗ "không rút ra được" ở `s01-05`, `s06-01`, `s03-04`, `s03-02`, `s03-07`/`s03-10`, `s05-03`, `s05-05`. "Liên kết ví dụ–toán" cũng dưới 9, vì ý 3 còn hở ở `s03-04` (trung vị của gì), `s02-04` (vì sao $2^{-\ell}$) và `s05-06` (lý do của (a)). Mạch dẫn dắt được 9: thứ tự đúng, sáu liên kết đều có trên mặt trang, câu hỏi trung tâm mở và khép bằng số.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 9 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
