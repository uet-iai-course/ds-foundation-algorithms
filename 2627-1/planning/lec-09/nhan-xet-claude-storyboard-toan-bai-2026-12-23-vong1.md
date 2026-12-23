# Nhận xét của Claude CLI (thay Codex): storyboard toàn bài "toàn bài", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `2615e9b` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của Bài 09, phần kế hoạch chung (câu hỏi trung tâm, bảng mạch, danh sách trang): tệp `storyboard-chung.md`. Đây là kịch bản lập trước khi dựng trang chiếu. Nhận xét mạch truyện của cả bài: thứ tự các mạch, câu hỏi và đầu ra của từng mạch, liên kết giữa các mạch.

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
# Nhận xét storyboard Bài 09: mạch truyện cả bài

## Tóm tắt

- Thứ tự sáu mạch giảng hợp lý: hai bài toán, rồi mỗi bài toán có thuật toán chính và cải tiến. Bài đủ 71/72 trang. Mỗi listing đều có trang chạy tay ngay sau. Cả bài dùng chung một bộ dữ liệu (dòng mười lăm phần tử, cửa sổ hai mươi lăm bit), nhờ vậy ví dụ và công thức nối với nhau tốt.
- Chỗ yếu nhất là **ý đồ ở mạch 1**. Ở mạch 1, sinh viên không thấy lời giải chính xác tốn bao nhiêu: 512 MiB chỉ có từ `s02-01`, còn 125 MB chỉ có ở `s06-03`. Câu hỏi trung tâm `s01-05` cũng chỉ nói tới hai trong năm đại lượng. Trang `s01-06` còn câu "Ba số đầu…" nhưng ba số đó không còn trên trang.
- Một số chỗ sinh viên **không tự kể lại được thuật toán**: vì sao AMS dùng $2v-1$ trước trang chứng minh (`s03-07`); $\kappa$, $\varepsilon$ của Count-Min nghĩa là gì (`s03-15`); vì sao gộp hai thùng *cũ nhất* (`s04-05`); vì sao điểm được giữ không vượt điểm thật (`s05-06`).
- **Lệch trình tự NT-DSFA-14:**
  - Mạch 3 cho cải tiến và hai thuật toán phụ đi gần đủ vòng, trong khi quy tắc chỉ cần vòng rút gọn.
  - Bài toán "phần tử phổ biến" chỉ được phát biểu ở mạch 5.
  - Mạch 4 chưa nêu ý tưởng truy vấn trước listing.
  - Hình của `s04-06` lộ đáp án trước lượt bấm.
  - Bốn trang chạy tay chỉ có bảng, không có hình.
  - Flajolet–Martin thiếu dòng tốt nhất/xấu nhất/trung bình.
- Các đề xuất ở mục 5 giữ nguyên **71 trang**: thêm một trang hình cho AMS và bỏ `s03-10`; mọi thay đổi khác làm trên trang có sẵn.

---

## 1. Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến.)*

### 1.1 Ý đồ của bài

Dữ liệu đến thành dòng, mỗi phần tử chỉ đọc một lần. Ta muốn đếm năm thứ: số phần tử khác nhau, mức lặp ($F_2$), số lần một phần tử xuất hiện, số bit 1 trong $k$ vị trí cuối, và phần tử nào đang phổ biến gần đây. Bộ nhớ phải nhỏ hơn dòng rất nhiều, nên ta chấp nhận sai nhưng có bảo đảm. Bài đi theo thứ tự: định nghĩa mômen và hai bài toán (đếm trên toàn dòng, đếm trong cửa sổ), Flajolet–Martin, gộp ước lượng, AMS và Count-Min cho toàn dòng, rồi DGIM và cửa sổ suy giảm cho đoạn gần đây, cuối cùng là bảng chọn cấu trúc theo đại lượng.

**Không rút ra được từ trang chiếu:**
- *Vì sao phải giải bài này, tính bằng con số, ngay ở mạch 1.* `s01-08` và `s01-10` chỉ ghi "Bộ nhớ ít hơn nhiều so với $d$ phần tử / $N$", không nói lời giải chính xác tốn bao nhiêu. Tôi gặp 512 MiB lần đầu ở `s02-01`; 125 MB chỉ có ở `s06-03`.
- *"Ba số đầu" ở `s01-06` là gì.* Trang chỉ còn hai số ("4" và "ba lần trong 8 vị trí cuối"); 59 đã chuyển sang `s01-07`; tiêu đề hứa "bốn câu hỏi đếm".
- *Vì sao cần AMS, Count-Min và phần tử phổ biến.* Câu hỏi trung tâm `s01-05` chỉ hỏi số IPv4 khác nhau và số lượt truy cập gần đây.

### 1.2 Từng thuật toán

**Flajolet–Martin (mạch 2)**
- *Ý tưởng:* băm mỗi phần tử, nhớ số bit 0 dài nhất ở cuối giá trị băm ($R$), rồi đoán $d\approx2^R$.
- *Các bước* (`s02-05`, `s02-06`): đặt $R=-1$. Mỗi phần tử đến thì băm, đếm số bit 0 ở cuối, giữ số lớn hơn giữa số đó và $R$. Khi được hỏi thì trả $2^R$, hoặc 0 nếu chưa đọc gì.
- *Vì sao đúng:* `s02-04` cho biết số phần tử có đuôi dài ít nhất $\ell$ trung bình là $d\cdot2^{-\ell}$, nên đuôi dài nhất thường gần $\log_2d$. Phần tử lặp lại cho cùng giá trị băm nên không đổi $R$ (`s02-08`).
- *Khác lời giải trước:* lời giải chính xác nhớ cả tập phần tử ($\lvert\mathcal U\rvert$ bit); FM chỉ nhớ một số 7 bit (`s02-07`).
- **Không rút ra được:**
  - Vì sao một đuôi dài $\ell$ có xác suất $2^{-\ell}$: chứng minh nằm ở ghi chú diễn giả. Mặt trang không có hình ảnh kiểu "mỗi bit cuối là 0 với xác suất 1/2" (`s02-03`, `s02-04`).
  - Từ "đếm đúng cần $\lvert\mathcal U\rvert$ bit" sang "nên dùng hàm băm ngẫu nhiên và chấp nhận sai": `s02-01` giao việc "nêu phần giả thiết FM bỏ" nhưng không trang nào nói ra (`s02-01` → `s02-03`).

**Gộp ước lượng (mạch 3, cải tiến)**
- *Ý tưởng:* chạy nhiều hàm băm, lấy trung bình từng nhóm, rồi lấy trung vị các trung bình.
- *Các bước* (`s03-02`, `s03-03`): chia $q$ ước lượng thành $g$ nhóm liên tiếp, tính trung bình mỗi nhóm, sắp các trung bình và lấy giá trị giữa.
- *Vì sao đúng:* lấy trung bình thì một giá trị lớn hiếm gặp kéo lệch cả kết quả (kỳ vọng 33 khi $d=1$, `s03-01`). Lấy trung vị thuần thì kết quả kẹt ở lũy thừa của 2 (sai ít nhất 28% khi $d=400$, hình H7). Gộp hai tầng thì giá trị 16 chỉ làm hỏng một nhóm, và trung vị bỏ qua nhóm đó (H8). Trung vị chỉ hỏng khi quá nửa số giá trị hỏng (`s03-04`).
- *Khác FM:* dùng $q$ hàm thay cho một; kết quả không còn bị kẹt ở lũy thừa của 2.
- **Không rút ra được:**
  - Một hàm băm thật sự sai bao nhiêu trên chính dòng mười lăm phần tử (các ước lượng 2, 8, 16 khi $d=4$). Ý này ở cầu nối 2 → 3 của bảng mạch nhưng không có trên mặt trang nào (`s02-11`, `s03-01`).
  - Ở `s03-04`, $G$ và $\eta$ ứng với gì trong FM: mặt trang không ghi $G=(d/\lambda,\lambda d)$ và $\eta$ lấy từ hai phía của định lý FM.

**Biến AMS (mạch 3, thuật toán phụ cho $F_2$)**
- *Ý tưởng:* chọn một vị trí ngẫu nhiên, đếm số lần phần tử ở đó còn xuất hiện từ vị trí ấy về sau, rồi ước lượng $r(2v-1)$.
- *Các bước* (`s03-07`, `s03-08`): rút trước $s$ vị trí. Với mỗi phần tử, tăng bộ đếm của các biến đang giữ phần tử đó, rồi mở biến mới nếu vị trí hiện tại được rút. Cuối dòng, tính $r(2v-1)$ cho từng biến và lấy trung bình.
- *Vì sao đúng:* chỉ biết được sau khi đọc `s03-09`: các vị trí của $u$ có $v=f_u,\ldots,1$, và $1+3+\cdots+(2f_u-1)=f_u^2$.
- *Khác FM:* FM không phân biệt hai dòng cùng $d$ nhưng khác mức lặp (`s03-06`).
- **Không rút ra được:**
  - Vì sao lại là $2v-1$ và vì sao nhân $r$, lúc đang ở trang listing (`s03-07`). Dòng "Trực quan. Phần tử lặp nhiều dễ được chọn, bộ đếm lớn" chỉ cho biết ước lượng tăng nhanh, chưa cho biết nó đúng bằng $F_2$.
  - Vì sao *tăng đếm* phải chạy trước *mở biến* (`s03-07`): lời giải chỉ ở ghi chú diễn giả.
  - Bảng ở `s03-08` bỏ qua các vị trí 4–6 và 9–10 mà không nói lý do.

**Count-Min (mạch 3, thuật toán phụ cho $f_u$)**
- *Ý tưởng:* nhiều phần tử dùng chung ô đếm. Ô của $u$ bằng $f_u$ cộng phần nhiễu nên không bao giờ nhỏ hơn $f_u$; vì vậy lấy ô nhỏ nhất (H10: 104, 78, 90 cho $f_u\le78$).
- *Các bước* (`s03-13`, `s03-14`): bảng $t$ hàng × $m$ ô, ban đầu bằng 0. Mỗi phần tử cộng 1 vào ô của nó ở mỗi hàng. Khi hỏi về $u$, trả ô nhỏ nhất trong $t$ ô của $u$.
- *Vì sao đúng:* nhiễu của một hàng có kỳ vọng $\le r/m$, nên theo Markov một hàng vượt $2r/m$ với xác suất $\le1/2$. Các hàng độc lập, nên mọi hàng cùng hỏng với xác suất $\le2^{-t}$ (`s03-16`).
- *Khác AMS:* trả lời cho từng phần tử chứ không cho cả dòng; chỉ có thể đếm thừa, không đếm thiếu.
- **Không rút ra được:** $\kappa$ và $\varepsilon$ nghĩa là gì (`s03-15`). Dòng "$\kappa=1\,000$, $\varepsilon=0{,}5$: sai cho phép $0{,}0005\,r$" cho ra con số nhưng không nói $r/\kappa$ là ngưỡng của phần tử "nặng" và $\varepsilon$ là tỷ lệ sai so với ngưỡng ấy.

**DGIM (mạch 4)**
- *Ý tưởng:* chia các bit 1 gần đây thành thùng có cỡ là lũy thừa của 2, thùng càng cũ càng lớn, mỗi cỡ một hoặc hai thùng. Mỗi thùng chỉ lưu mốc phải và cỡ.
- *Các bước* (`s04-04`, `s04-05`, `s04-06`):
  - Cập nhật: tăng $r$; bỏ thùng cũ nhất nếu nó đã ra khỏi cửa sổ; nếu bit mới là 1 thì thêm thùng cỡ 1; khi có ba thùng cùng cỡ thì gộp hai thùng cũ nhất, rồi lặp ở cỡ kế tiếp.
  - Truy vấn: tìm thùng cũ nhất còn mốc phải trong $k$ vị trí cuối; cộng đủ các thùng mới hơn nó, cộng thêm nửa thùng đó.
- *Vì sao đúng:* chỉ thùng biên bị đoán (`s04-06`). Các thùng mới hơn có đủ mọi cỡ nhỏ hơn, nên chứa ít nhất $2^\mu-1$ bit 1, và phần đoán sai không vượt nửa đáp số (H15).
- *Khác Flajolet–Martin, AMS và Count-Min:* đếm trong cửa sổ chứ không trên toàn dòng; bảo đảm tất định chứ không theo xác suất.
- **Không rút ra được:**
  - Vì sao phải gộp hai thùng *cũ nhất*, không phải hai thùng mới nhất (`s04-05`). Lý do "phá quy tắc 6" chỉ có trong bảng nhầm lẫn của ghi chú diễn giả.
  - Ý tưởng truy vấn trước khi đọc listing (`s04-02` – `s04-04`). Nó chỉ xuất hiện sau, ở `s04-06`.
  - Phép so sánh với "cộng 1 vào số nhị phân" nằm trong mục đích của `s04-04` nhưng không có trên mặt trang.

**Phần tử phổ biến trên cửa sổ suy giảm (mạch 5)**
- *Ý tưởng:* mỗi phần tử có một điểm giảm dần theo tuổi; chỉ giữ những điểm từ $\theta$ trở lên.
- *Các bước* (`s05-04`, `s05-05`): mỗi phần tử đến thì nhân mọi điểm với $1-c$, cộng 1 cho phần tử vừa đến (tạo điểm 1 nếu chưa có), rồi xóa các điểm dưới $\theta$.
- *Vì sao đúng:* tổng mọi điểm nhỏ hơn $1/c$, nên có ít hơn $1/(c\theta)$ điểm đạt ngưỡng (`s05-03`, `s05-06`).
- *Khác DGIM:* không có biên cửa sổ cứng, và chỉ cần một bảng cho mọi phần tử thay vì một DGIM cho mỗi phần tử (26,6 GB, `s05-01`).
- **Không rút ra được:**
  - Vì sao điểm được giữ không vượt điểm thật, tức ý (a) mà ý (b) dựa vào (`s05-06`).
  - Hàng "7–13 | lặp | $1/4$, $1/2$, $1$ | điểm $1/4$ | hai" ở `s05-05`: tôi không giải mã được.

### 1.3 Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Thiếu |
|---|---|---|
| $F_p=\sum_u f_u^{\,p}$ (`s01-07`) | Lấy số lần xuất hiện của từng phần tử, nâng lên lũy thừa $p$ rồi cộng lại; bậc cao thì phần tử lặp nhiều nặng hơn. | Vì sao $F_0=d$ chứ không phải $\lvert\mathcal U\rvert$: tổng chạy trên mọi $u\in\mathcal U$ mà không có quy ước $0^0=0`. **Không rút ra được** (`s01-07`). |
| $d\cdot2^{-\ell}$ (`s02-04`) | Số phần tử nhân xác suất một phần tử có đuôi dài, ra số phần tử đuôi dài trung bình; bằng khoảng 1 khi $\ell\approx\log_2d$. | Vì sao xác suất là $2^{-\ell}$ (xem trên). |
| $\Pr[R<\ell]=(1-2^{-\ell})^d$ (`s02-09`) | Xác suất một phần tử có đuôi ngắn, nhân $d$ lần vì các phần tử độc lập, ra xác suất mọi đuôi đều ngắn. | Đủ. |
| $\mathbb E[2^R]=L/2+1$ (`s03-01`) | Mỗi số hạng bằng 1/2, có $L$ số hạng, cộng thêm 1. | Vì sao $\Pr[R=\ell]=2^{-(\ell+1)}$. **Không rút ra được** (`s03-01`). |
| $\binom g{g_0}\eta^{g_0}\le(4\eta)^{g/2}$ (`s03-05`) | Số cách chọn quá nửa số nhóm, nhân xác suất các nhóm đó cùng ra ngoài. | $G$, $\eta$ trong ngữ cảnh FM (`s03-04`). |
| $X=r(2v_I-1)$ (`s03-07`) | Độ dài dòng nhân một số lẻ lấy từ bộ đếm hậu tố. | Vì sao $2v-1$ và vì sao nhân $r$ (`s03-07`). |
| $\sum_u\sum_{v}(2v-1)=F_2$ (`s03-09`) | Các vị trí của $u$ góp $1+3+\cdots=f_u^2$. | Đủ. |
| $A_j[h_j(u)]=f_u+Z_j$, $\min_j$ (`s03-12`) | Ô gồm tần suất thật cộng nhiễu va chạm; ô nhỏ nhất là ô ít nhiễu nhất. | Đủ. |
| $\Pr[\widehat f_u\ge f_u+\varepsilon r/\kappa]\le2^{-t}$ (`s03-15`, `s03-16`) | Mọi hàng cùng hỏng, mỗi hàng với xác suất $\le1/2$. | Nghĩa của $\kappa$, $\varepsilon$ (`s03-15`). |
| $\widehat y_k=T+\lvert b^*\rvert/2$ (`s04-06`) | Cộng đủ các thùng mới hơn, cộng nửa thùng biên. | Đủ. |
| $y_k=T+\pi$, sai $\le2^{\mu-1}\le y_k/2$ (`s04-11`) | Phần cộng đủ có ít nhất $2^\mu-1$ bit 1; phần đoán sai không quá nửa thùng biên. | Đủ (nhờ H15). |
| $D_r=(1-c)D_{r-1}+x_r$ (`s05-02`) | Tổng cũ giảm đi một tỷ lệ, cộng phần tử mới. | Đủ. |
| $\Lambda\theta\le\sum\widehat D\le\sum D<1/c$ (`s05-06`) | Có $\Lambda$ điểm, mỗi điểm $\ge\theta$, tổng không vượt tổng trọng số. | Bất đẳng thức giữa dựa vào (a), mà (a) không có lý do (`s05-06`). |

---

## 2. Mạch truyện: thứ tự, câu hỏi, đầu ra và liên kết

### 2.1 Từng mạch

| Mạch | Câu hỏi mở mạch (trên mặt trang) | Đầu ra thấy được trên mặt trang | Nhận xét |
|---|---|---|---|
| 1 | `s01-05`: "vài trăm byte… sai bao nhiêu?" | Đặc tả hai bài toán (`s01-08`, `s01-10`) | Bảng mạch ghi đầu ra là "lời giải chính xác tốn 512 MiB và 125 MB", nhưng không trang nào của mạch 1 có hai số này. Câu hỏi trung tâm không nói tới $F_2$, $f_u$ hay phần tử phổ biến. |
| 2 | Ngầm trong `s02-01`: đếm đúng cần $\lvert\mathcal U\rvert$ bit, vậy phải bỏ gì? | $R$ chiếm 7 bit; $(d/4,4d)$ với xác suất $\ge0{,}615$ (`s02-07`, `s02-11`) | Đầu ra khớp. Câu hỏi chưa được nói thành câu. |
| 3 | `s03-01`: trung bình bị kéo, trung vị bị kẹt | $0{,}0029$ (`s03-04`); $\mathbb E[X]=F_2$ (`s03-09`); $\widehat f_u\ge f_u$ (`s03-15`) | Có ba câu hỏi con nhưng mới nêu câu của gộp ước lượng. AMS và Count-Min mở bằng "Nhắc lại", tức là được. |
| 4 | `s04-01`: dưới $N$ bit thì có dòng sai | 60 thùng, $2\,130$ bit (`s04-09`); sai $\le50\%$ (`s04-10`) | Số 125 MB (đầu vào ghi trong bảng mạch) không có trên mặt trang mạch 4, nên không thấy được "266 byte so với 125 MB". |
| 5 | `s05-01`: 26,6 GB và biên cứng | Ít hơn $1/(c\theta)$ điểm (`s05-06`) | Mạch này đổi sang một bài toán mới (phần tử phổ biến), không chỉ cải tiến DGIM. |
| 6 | `s06-03` | Hai cặp thanh (H18) | Khép lại tốt hai yêu cầu của `s01-05`, nhưng không khép AMS, Count-Min hay phần tử phổ biến. |

### 2.2 Liên kết giữa các mạch

| Liên kết | Trên mặt trang | Thiếu |
|---|---|---|
| 1 → 2 | `s02-01` "IPv4: 512 MiB mỗi trang web" | Số này nên có từ mạch 1. |
| 2 → 3 | `s03-01` (H7) | Câu "ba hàm băm khác cho 2, 8, 16 khi $d=4$" của bảng mạch không có trên trang nào. Sinh viên vừa thấy FM cho đúng $4=d$ ở `s02-06` thì `s03-01` lại nói về $d=1$ và $d=400$. |
| 3 → 4 | `s03-17`, dòng cuối | Tốt. |
| 4 → 5 | `s05-01` | Tốt, nhưng bài toán "phần tử phổ biến" chưa từng được giới thiệu. |
| 5 → 6 | — | So sánh "$3/4$ với $0{,}768$" có trong bảng mạch nhưng không có trên mặt trang. |

Thứ tự mạch theo đúng ghi chú, không cần đảo. Riêng mạch 3 (18 trang, 34 phút) ôm ba ý tưởng khác nhau. Sinh viên sẽ dễ lạc giữa trung vị, $2v-1$ và họ băm phổ dụng nếu không có mốc rõ cho từng phần.

---

## 3. Kiểm trình tự NT-DSFA-14

| # | Trang | Bước | Chỗ lệch |
|---|---|---|---|
| 1 | `s05-03` | 1–3 | Bài toán phần tử phổ biến được phát biểu ở mạch 5, không ở mạch 1, và không có hàng ứng dụng ở `s01-12`. Ghi chú có ứng dụng cho cửa sổ suy giảm (tải trung bình của nhân Linux, Nhận xét 09.40), nhưng storyboard chỉ để nó ở ghi chú diễn giả. |
| 2 | `s01-09` | 2 | Ví dụ của bài toán 1 chỉ minh họa đại lượng $F_2$, không minh họa đầu ra "ước lượng kèm bảo đảm $\delta$". Lệch nhẹ, chấp nhận được. |
| 3 | `s02-01` → `s02-03` | 4 → 5 | Thiếu câu nối từ tính chất sang ý tưởng: bỏ "tất định, trả đúng", thay bằng hàm băm ngẫu nhiên và chấp nhận sai. |
| 4 | `s02-07` | 7, 8 | Chi phí (thuộc bước 8) gộp vào trang cài đặt và đứng trước bất biến `s02-08`. Thiếu dòng tốt nhất/xấu nhất/trung bình của FM: *đo đuôi* xấu nhất đọc $L$ bit khi giá trị băm là $0^L$; ước lượng luôn là lũy thừa của 2. |
| 5 | `s03-04` – `s03-16` | 9 | Cải tiến (gộp ước lượng) và hai thuật toán phụ (AMS, Count-Min) đều có định lý kèm **trang chứng minh riêng** (`s03-05`, `s03-09`, `s03-16`) và một trang mở rộng (`s03-10`). Quy tắc chỉ yêu cầu ý tưởng, mã giả, độ phức tạp. Storyboard tự ghi "vòng rút gọn nhưng giữ…", thực chất là gần đủ vòng. |
| 6 | `s03-07` | 5 → 6 | Ý tưởng của AMS ($2v-1$) chưa đủ trước mã giả: lý do đến ở `s03-09`, sau cả chạy tay. |
| 7 | `s04-02` – `s04-04` | 5 | Ý tưởng truy vấn ("chỉ thùng cắt biên bị đoán") chưa có trước listing; nó xuất hiện ở `s04-06`. |
| 8 | `s04-06` | 6 (hiện dần) | H14 là hình tĩnh và đã có sẵn nhãn "thùng biên", "T = 4": đáp án lộ trước lượt *tìm thùng biên* và *cộng thùng*. |
| 9 | `s02-06`, `s03-08`, `s03-14`, `s05-05` | 6 (hình hiện dần) | Chỉ có bảng hiện dần, không có hình. Count-Min (`s03-14`) cần hình nhất, vì ý chính "ô = tần suất + nhiễu" là một hình ảnh. |
| 10 | `s05-06` | 8 rút gọn | Ý (a) không có lý do trên mặt trang, trong khi (b) dựa vào (a). |
| 11 | `s02-12` | 10 | Đáp án của bài tập đã in sẵn ở `s02-08` ("$h$ tất định: $R$ không phụ thuộc thứ tự, số lần lặp"), nên bài tập không còn gì để làm. |

Các bước đã đạt: mỗi listing có các thủ tục con có tên và được gọi lại; chú thích `▷` trùng với nhãn fragment; không có mã Python trên mặt trang; chạy tay đứng ngay sau listing ở cả sáu chỗ. DGIM đi đủ vòng, có cả chi phí xấu nhất và khấu hao. Ứng dụng chỉ xuất hiện một lần, ở `s01-12`.

---

## 4. Góc nhìn sinh viên: chỗ trình bày gây vấp

1. **`s01-06`:** tiêu đề hứa "bốn câu hỏi đếm" nhưng trang chỉ có hai số, rồi khẳng định về "ba số đầu".
2. **`s02-06`:** câu hỏi "$R$ mới: 0, 2 hay 3?" ở $r=5$ quá dễ (chỉ là lấy max). Nó không kiểm ý quan trọng nhất của FM: phần tử lặp không làm đổi $R$.
3. **`s03-04`:** các ký hiệu $W$, $G$, $\eta$ xuất hiện mà không gắn với FM.
4. **`s03-15`:** $\kappa$, $\varepsilon$ chưa có nghĩa.
5. **`s04-05`:** lời giải nói "hai thùng cũ nhất" nhưng không nói vì sao.
6. **`s05-05`:** hàng 7–13 khó đọc.
7. **`s05-03`:** câu "$D_r$ của dòng chỉ báo $\mathbf 1[x_i=u]$" nặng ký hiệu. Có thể nói "cộng $(1-c)^{\text{tuổi}}$ trên các lần $u$ xuất hiện".
8. **`s01-04`:** danh sách "Nội dung" dạng chữ không cho thấy hai nhánh của bài (toàn dòng và cửa sổ), dù ghi chú có sẵn hình sơ đồ (`note-cau-truc-chuong-09.svg`).

---

## 5. Đề xuất (theo thứ tự ưu tiên)

Số đếm là ước lượng; người viết deck đo lại bằng `deck_lint.py`.

**Đ1. `s01-05`: câu hỏi trung tâm thành bảng có giá của lời giải chính xác** (sửa trang, không thêm trang).
- Đổi thành bảng `Yêu cầu | Lời giải chính xác | Bộ nhớ`:
  - số IP khác nhau trong tháng | véc-tơ đánh dấu | 512 MiB;
  - số yêu cầu của một IP | một bộ đếm mỗi IP | $d$ bộ đếm;
  - yêu cầu của một IP trong $10^9$ yêu cầu cuối | bộ đệm vòng | 125 MB.
- Thêm dòng "**Câu hỏi:** bộ nhớ nhỏ hơn rất nhiều thì sai bao nhiêu?" (bỏ chữ "vài trăm byte", vì Count-Min cần $14\,000$ bộ đếm). Khoảng 35/40.
- Ba yêu cầu này trùng với `s06-04`, nên bài có một tình huống xuyên suốt. `s06-03` nên dùng lại bảng này với thêm cột "Cấu trúc | Bộ nhớ" (147 bit; $mt$ bộ đếm; 266 byte) và giữ H18.

**Đ2. `s01-06`: viết lại bốn câu hỏi.** "(1) mấy phần tử khác nhau? 4 · (2) $\mathrm a$ mấy lần? 5 · (3) tổng bình phương số lần? · (4) $\mathrm a$ mấy lần trong 8 vị trí cuối? 3". Đổi khẳng định thành "Ba câu đầu chỉ cần cột số lần; câu cuối cần vị trí." Khoảng 30/30h.

**Đ3. `s01-07`:** thêm "(quy ước $0^0=0$)" sau "$F_0=d$". Khoảng 39/40.

**Đ4. `s01-12`: thêm ứng dụng cho bài toán biến thể của mạch 5 và nói rõ vai trò của phép gộp.**
- Gộp hai hàng HyperLogLog thành một: "Redis, BigQuery, Spark SQL | đếm khác nhau | người ghé một trang; gộp ngày thành tháng". Phần "gộp" lấy từ `PFMERGE` và `HLL_COUNT.MERGE_PARTIAL`, Nhận xét 09.12.
- Thêm hàng "Linux | trọng số giảm theo tuổi | tải trung bình" (Nhận xét 09.40). Số chữ gần như không đổi.
- Ở `s02-08`, dòng "Gộp hai dòng cùng $h$: $\max(R',R'')$" khi đó có chỗ bám vào hệ thống thật.

**Đ5. `s02-01` và `s02-03`: nối tính chất với ý tưởng và cho trực giác của đuôi.**
- `s02-01`: thêm "Flajolet–Martin bỏ cả hai: được sai, dùng hàm băm ngẫu nhiên." Khoảng 38/40.
- `s02-03`: chuyển dòng "$2x\bmod32$" sang ghi chú diễn giả (Bài tập 09.8(c) ở recitation đã luyện ý này), thay bằng "Đuôi dài $\ell$ hiếm, xác suất $2^{-\ell}$: thường cần cỡ $2^\ell$ phần tử khác nhau." Khoảng 29/30h.
- **Sửa hình H5:** giữ ba chuỗi bên trái. Bên phải thêm một "thang" ba bậc gồm hàng chữ nhật thu hẹp dần, nhãn "đuôi ≥ 1: 1/2", "≥ 2: 1/4", "≥ 3: 1/8"; bit 0 cuối tô `term-a`. Tổng 6 nhãn.

**Đ6. `s02-06`: đổi câu hỏi và nối sang mạch 3.**
- Câu hỏi đặt ở hàng $r=4$: "$\mathrm b$ đến lần hai. $R$ có đổi không, vì sao?" Lời giải: "Cùng giá trị băm, cùng đuôi 0; $R$ giữ 2."
- Trong cột *băm*, tô nền nhạt các bit 0 ở cuối.
- Dòng "Lời giải" cuối thêm "Hàm băm khác cho 2, 8 hay 16." (Ví dụ 09.7). Khoảng 36/40. Cầu nối 2 → 3 khi đó có trên mặt trang.
- `s02-07`: thêm "Xấu nhất: giá trị băm $0^L$, đọc $L$ bit." để đủ khía cạnh "trường hợp" của bước 8.

**Đ7. `s03-04`:** thêm "**Ký hiệu:** $G=(d/\lambda,\lambda d)$; $\eta$ là hai phía của định lý FM cộng lại." Để giữ ≤ 40, rút giả thiết của bổ đề thành "$W_\gamma$ độc lập, $g$ lẻ, mỗi $W_\gamma\notin G$ với xác suất $\le\eta$".

**Đ8. Trang mới `s03-06b` "Vì sao $2v-1$: các lớp của hình vuông", đặt giữa `s03-06` và `s03-07`. Bù bằng cách bỏ `s03-10`.**
- **Hình H19** `ams-so-le-slide.svg`:
  - Bên trái, năm ô các vị trí của $\mathrm a$ (1, 6, 9, 13, 14), mỗi ô ghi số $2v-1$: 9, 7, 5, 3, 1 (lấy từ dãy $9,7,5,5,5,7,3,3,5,3,1,1,3,1,1$ của ghi chú).
  - Bên phải, hình vuông $5\times5$ chấm chia thành năm lớp hình chữ L có 9, 7, 5, 3, 1 chấm. Mỗi lớp cùng nền `term-b` đậm nhạt xen kẽ với ô tương ứng.
  - Nhãn: "vị trí của a", "2v − 1", "25 = f_a²".
- **Mặt trang:** công thức hiển thị $X=r(2v_I-1)$ kèm chú giải (chuyển từ `s03-07`); "Vị trí của $\mathrm a$: $9+7+5+3+1=25=f_{\mathrm a}^2$."; "**Trực quan.** Mỗi vị trí góp một lớp của hình vuông." Khoảng 30/30h.
- **`s03-07`** chỉ còn listing, "**Đầu vào:** dòng dài $r$ biết trước (chưa biết $r$: hồ chứa, Bài 08)" và "Bộ nhớ $s$ cặp; mỗi phần tử $\le2s$ phép so." Khoảng 34/40.
- **`s03-08`** thêm "Chỉ ghi vị trí làm đổi một biến." Khoảng 29/40.
- **Bỏ `s03-10`:** Hệ quả $F_p$ và lập luận hồ chứa chuyển sang ghi chú diễn giả của `s03-09`. Việc này ngược với quyết định Q2 của dàn ý; cần điều phối viên chốt. Đổi lại, mạch 3 gần hơn với vòng rút gọn của NT-DSFA-14.

**Đ9. `s03-14`: thay bảng mảng bằng chồng hình H20 `cm-bang-run-0..6.svg`** (sửa trang).
- Lưới 2 hàng × 3 ô. Mỗi ô là một cột xếp các khối nhỏ; mỗi khối mang chữ của phần tử ($\mathrm a$, $\mathrm b$, $\mathrm c$, $\mathrm d$) và kiểu nền riêng.
- Lượt 1–5 (*cộng ô*): mỗi lượt thêm một khối vào mỗi hàng theo $h_1$, $h_2$; khối mới viền đậm.
- Lượt 6: nhảy tới $r=15$. Ô $A_1[0]$ có 5 khối $\mathrm a$ và 3 khối $\mathrm d$; ô $A_2[1]$ có 5 khối $\mathrm a$ và 3 khối $\mathrm c$; nhãn "8 = 5 + 3".
- Lượt 7 (*lấy cực tiểu*): mũi tên từ "a" tới hai ô, nhãn "min = 8", phần nhiễu tô `term-c` với nhãn "nhiễu 3". Tổng ≤ 7 nhãn mỗi lớp.
- Giữ dòng $h_1$, $h_2$ cùng câu hỏi và lời giải. Mặt trang đổi sang trần 30h; chữ giảm vì không còn ô bảng.

**Đ10. `s03-15`:** thay dòng số bằng "$r/\kappa$: ngưỡng phần tử nặng; $\varepsilon$: tỷ lệ sai so với ngưỡng." Số cụ thể đã có ở bài tập `s03-17`.

**Đ11. Mạch 4.**
- `s04-00` (lead): "Vài chục thùng thay cho cả cửa sổ; chỉ thùng cắt biên bị đoán."
- `s04-04`: dòng ý tưởng thành "Ba thùng một cỡ: gộp hai thùng cũ nhất, như phép nhớ khi cộng 1 nhị phân." Khoảng 32/40.
- `s04-05`: lời giải thành "hai thùng cũ nhất, thành $(2,r-1)$; gộp hai thùng mới nhất phá quy tắc 6." Chữ "dừng" đã có ở nhãn lớp 3 của H13. Khoảng 30/30h.
- `s04-06`: chuyển H14 thành chồng lớp `dgim-truy-van-run-0..3.svg`:
  - lớp 0: 25 ô, các khung thùng, vạch "k = 10";
  - lớp 1 (*tìm thùng biên*): nền `term-d` cho thùng $(4,r-8)$, ba bit 1 ngoài hậu tố nét đứt nhãn "ngoài";
  - lớp 2 (*cộng thùng*): viền đậm ba thùng mới hơn, nhãn "T = 4";
  - lớp 3: nhãn "thật: 5".

**Đ12. Mạch 5.**
- `s05-05`: hàng 7–13 viết lại thành "mỗi bước: điểm $1/4$ bị xóa; còn $1/2$ và 1". Thêm dòng cuối "$\mathrm a$: $3/4<0{,}768$: xóa rồi tạo lại làm mất điểm." Khoảng 34/40. Dòng này cho lý do của (a) và nối sang mạch 6.
- `s05-03`: "Điểm của $u$: cộng $(1-c)^{\text{tuổi}}$ trên các lần $u$ xuất hiện." thay cho dòng chỉ báo.

**Đ13. `s02-12`:** giữ Bài tập 09.2, thêm ý (b) lấy từ đoạn ngay sau Mệnh đề 09.10 của ghi chú: "Nếu mỗi lần gọi $h$ trả chuỗi mới, $R$ đo gì?" (Đáp: độ dài dòng.) Như vậy bài tập không còn trùng dòng cuối của `s02-08`. Cần tác giả đồng ý vì thêm ý vào bài tập.

**Đ14 (tùy chọn). `s01-04`:** trình bày "Nội dung" bằng lưới HTML hai cột, vẫn là liên kết `#/N`. Cột "toàn dòng" gồm 2, 3; cột "cửa sổ" gồm 4, 5; mũi tên nhãn "kẹt lũy thừa 2", "chỉ toàn dòng", "một DGIM mỗi phần tử". Không phải ảnh, nên không đổi trần.

### Ngân sách trang

| Thay đổi | Trang | Phần giảng |
|---|---|---|
| Thêm `s03-06b` (H19) | mạch 3 | +1 |
| Bỏ `s03-10` (nội dung sang `s03-07`, `s03-09` và ghi chú diễn giả) | mạch 3 | −1 |
| Đ1–Đ7, Đ9–Đ14 | sửa tại chỗ | 0 |
| **Tổng** | | **71/72** (không đổi) |

Số hình mới: H19 (1 tệp), H20 (7 tệp chồng lớp), H14 chuyển thành chồng lớp (4 tệp thay 1).

---

## 6. Chấm điểm

Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 khi phần Kể lại làm được đầy đủ từ mặt trang, nhưng mục 1 còn nhiều chỗ "không rút ra được": `s01-06`, `s01-08`/`s01-10`, `s02-03`, `s03-07`, `s04-05`, `s05-06`. "Liên kết ví dụ–toán" chỉ được từ 9 khi ý 3 đủ, nhưng còn thiếu $0^0$ ở `s01-07`, $\Pr[R=\ell]$ ở `s03-01`, $\kappa$/$\varepsilon$ ở `s03-15` và lý do của (a) ở `s05-06`. Vì vậy cả ba tiêu chí này đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
