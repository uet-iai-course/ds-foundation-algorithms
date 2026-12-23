# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-09/storyboard.md` tại `a46d209` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Gộp ước lượng, biến AMS và phác thảo Count-Min", Bài 09: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 3, Bài 09 (vòng 3): gộp ước lượng, biến AMS và phác thảo Count-Min

Phạm vi: 18 trang, từ `lec09-s03-00` tới `lec09-s03-17` (dưới đây viết gọn `s03-xx`). Tôi đối chiếu `storyboard-mach.md` với `nhan-xet-truoc.md`, `storyboard-chung.md` và ghi chú §3 (`ghi-chu.md`, dòng 505–982).

---

## 1. Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến, không dùng ghi chú diễn giả.

### 1.1 Ý đồ của mạch

Một hàm băm Flajolet–Martin cho ước lượng thô: khi $d=4$ nó có thể cho 2, 8 hay 16 (lead `s03-00`). Lấy trung bình nhiều hàm thì bị giá trị lớn kéo lệch, còn lấy trung vị thì kẹt ở lũy thừa của 2. Vì vậy mạch này gộp hai tầng để thu hẹp sai số. Tiếp theo, mạch đo thêm hai đại lượng mà $F_0$ không cho biết: mức lặp $F_2$ (vì hai dòng cùng $F_0=11$ có $F_2$ là 910 và 8 110) và tần suất $f_u$ của từng phần tử. Mạch đi từ "một hàm băm chưa đủ" tới đủ ba đại lượng của bài toán đếm trên toàn dòng, rồi kết thúc bằng việc chọn tham số cho Count-Min.

Phần này giờ **kể lại được**. Câu cầu nối 2, 8, 16 đã thành câu trong lead.

### 1.2 Từng phương pháp

**a) Gộp ước lượng (GỘP-ƯỚC-LƯỢNG)**
- *Ý tưởng một câu.* Trung vị chống được giá trị lệch hiếm, còn trung bình trong nhóm thoát khỏi lũy thừa của 2 (`s03-02`).
- *Các bước.* Có $q$ ước lượng từ $q$ hàm băm độc lập. Chia thành $g$ nhóm liên tiếp bằng nhau, $g$ lẻ, rồi lấy trung bình mỗi nhóm. Sắp các trung bình tăng dần và trả giá trị đứng giữa. Trên 4, 4, 2, 8, 16, 4: các trung bình nhóm là 4, 5, 10, trung vị là 5. Giá trị 16 chỉ làm hỏng nhóm thứ ba và nhóm đó bị bỏ; 5 không phải lũy thừa của 2 (`s03-03`, H8).
- *Vì sao giải được vấn đề.* `s03-01` nêu hai khuyết tật: trung bình bị kéo (kỳ vọng 33 khi $d=1$) và trung vị bị kẹt (sai ≥ 28% khi $d=400$). `s03-03` cho thấy phép gộp chữa được cả hai.
- *Chi phí.* $q$ lần cập nhật Flajolet–Martin cho mỗi phần tử, $7q$ bit (dòng `▷` ở `s03-02`). Số 7 lấy từ "R trong 7 bit" của mạch 2, chấp nhận được.
- *Bảo đảm (mẹo trung vị, `s03-04`, `s03-05`).*
  - Kể lại được: trung vị chỉ ra ngoài khoảng $G$ khi ít nhất một nửa số giá trị cũng ra ngoài về cùng phía. Cận hợp chạy trên các cách chọn nửa đó, độc lập cho phép nhân xác suất. $\eta$ gồm phần "cao quá $\lambda$ lần" và phần "thấp quá $\lambda$ lần".
  - Ba chỗ còn hở:
    - Kết luận của Hệ quả, $\Pr[M\notin G]\le(4\eta)^{q/2}$, không được viết ra. Sinh viên thấy con số $(0{,}573)^{10{,}5}\approx0{,}0029$ nhưng phải tự đoán rằng $0{,}573=4\eta$ và $10{,}5=q/2$. **Rút ra được một phần (`s03-04`).**
    - Bảo đảm trên trang là của trung vị thuần ($g=q$). Thuật toán vừa viết và vừa chạy tay dùng $g=3<q$. Dòng ý tưởng ở `s03-02` có chia việc cho hai tầng, nhưng không trang nào nói Bổ đề cũng áp dụng được cho các trung bình nhóm. Sinh viên không trả lời được câu "GỘP-ƯỚC-LƯỢNG với $g=3$ có bảo đảm không?". **Không rút ra được từ trang chiếu (`s03-04`).**
    - Việc của sinh viên ở `s03-05` hỏi bước nào dùng "$G$ là một khoảng". Mặt trang chỉ nói "bên trái", không nói "bên trái hoặc bên phải", nên câu hỏi không có chỗ bám. **Rút ra được một phần (`s03-05`).**
- *Khác phương pháp trước.* Flajolet–Martin dùng một hàm băm. Ở đây là nhiều hàm độc lập, gộp theo hai tầng.

**b) Biến AMS (AMS-BIẾT-ĐỘ-DÀI)**
- *Ý tưởng một câu.* Chọn ngẫu nhiên một vị trí, rồi đếm phần tử ở đó xuất hiện bao nhiêu lần kể từ vị trí ấy về sau (`s03-06`, H9: $I=6$, $v=4$, $f_{\mathrm a}=5$).
- *Các bước.* Rút trước $s$ vị trí. Đọc dòng. Ở mỗi phần tử, trước hết tăng bộ đếm của mọi biến đang giữ phần tử đó, rồi mở biến mới $(x,1)$ nếu vị trí hiện tại đã được rút. Làm theo thứ tự này để biến mới không đếm đôi. Hết dòng, mỗi biến cho $r(2v-1)$ và thuật toán trả trung bình. Chi phí: $s$ cặp, tối đa $2s$ phép so (`s03-07`).
- *Chạy tay (`s03-08`).* Dòng có đánh số vị trí, ba vị trí 3, 8, 13 gạch dưới, và cột "bước". Sinh viên dò được từng hàng. Kết quả 75, 45, 45, trung bình 55, còn $F_2=59$.
- *Vì sao giải được vấn đề.* Các vị trí của $u$ có bộ đếm $f_u,\ldots,1$, nên cho các số lẻ $2f_u-1,\ldots,1$, và tổng của chúng là $f_u^2$. Trên ví dụ: 25 + 16 + 9 + 9 = 59 (`s03-07`, `s03-09`). Một biến lệch chuẩn khoảng 61%, còn 100 biến thì khoảng 6%.
- *Chỗ hở:*
  - Vì sao phải đếm từ $I$ về sau mà không đếm cả dòng. Câu hỏi này đã nêu ở `s03-06`. Sinh viên giỏi suy ra được từ dòng Trực quan ở `s03-07`, nhưng con số đối chứng (đếm cả dòng cho 103, không phải 59) không có trên trang nào. **Rút ra được một phần (`s03-06`, `s03-09`).**
  - Kết quả 55 ≠ 59 ở `s03-08` có phải là sai không. Định lý ở `s03-09` nói về kỳ vọng nhưng không nối với con số 55. **Rút ra được một phần (`s03-08`, `s03-09`).**
- *Biến thể chưa biết $r$ (`s03-10`).* Vị trí được giữ như hồ chứa $s$ ô. "Trúng ô $j$" thì biến $j$ đặt lại thành $(x_r,1)$. Mỗi vị trí ở lại với xác suất $s/r$, nên kỳ vọng vẫn là $F_2$. Đẳng thức $2v-1=v^2-(v-1)^2$ dẫn sang $F_p$. Còn thiếu ba bước:
  - "trúng" nghĩa là rút $j$ đều trên $\{1,\ldots,r\}$;
  - $s$ phần tử đầu tiên mở thẳng $s$ biến;
  - *tăng đếm* vẫn chạy trước khi thay biến.

  **Rút ra được một phần (`s03-10`).**
- *Khác phương pháp trước.* Flajolet–Martin băm phần tử. AMS lấy mẫu vị trí, nên phần tử lặp nhiều có tiếng nói lớn hơn.

**c) Phác thảo Count-Min**
- *Ý tưởng một câu.* Nhiều phần tử dùng chung một ô, nên mỗi ô của $u$ bằng $f_u$ cộng phần nhiễu, và ô nhỏ nhất là cận trên tốt nhất (H10: đáy $f_u$ bằng nhau, đỉnh 104, 78, 90).
- *Các bước.* Lập bảng $t\times m$, mọi ô bằng 0. Mỗi phần tử đến thì cộng 1 vào ô của nó ở từng hàng. Khi được hỏi về $u$, trả ô nhỏ nhất (`s03-13`). Trên bảng $2\times3$: $\widehat f_{\mathrm a}=\min(8,8)=8=5+3$. Các phần tử $\mathrm b,\mathrm c,\mathrm d$ có ước lượng đúng vì mỗi phần tử có một hàng không va chạm. Hai ô của $\mathrm a$ được viền đậm ở hàng cuối (`s03-14`).
- *Vì sao giải được vấn đề.* Ước lượng không bao giờ thấp. Mỗi hàng thừa quá $2r/m$ với xác suất ≤ 1/2. Muốn thừa thì mọi hàng phải cùng thất bại, và các hàng độc lập, nên xác suất ≤ $2^{-t}$ (`s03-15`, `s03-16`). Trên bảng $2\times3$, ngưỡng là 10 và $8<15$.
- *Chỗ hở:*
  - Ở H10, sinh viên không biết vì sao có ba hàng. "Mỗi hàng một hàm băm" chỉ xuất hiện ở `s03-12`. **Rút ra được một phần (`s03-11`).**
  - Vì sao cần họ phổ dụng mà tính đều chưa đủ. **Không rút ra được từ trang chiếu (`s03-12`).**
  - Vì sao tính phổ dụng cho $\mathbb E[Z_j]\le r/m$, và vì sao $Z_j\ge0$. Cả hai cần câu "$Z_j$ là tổng tần suất của các phần tử khác cùng ô", nhưng câu này không có. **Rút ra được một phần (`s03-12`, `s03-16`).**
- *Khác phương pháp trước.* AMS cho một con số chung và sai cả hai phía. Count-Min trả lời cho từng phần tử và chỉ sai một phía (thừa).

### 1.3 Từng công thức chính

| Công thức | Trang | Sinh viên kể lại bằng lời | Còn thiếu |
|---|---|---|---|
| $\mathbb E[2^R]=\sum2^\ell 2^{-(\ell+1)}+2^L2^{-L}=L/2+1$ | `s03-01` | (1) là ước lượng khi đuôi dài đúng $\ell$, (2) là xác suất của đuôi đó; mỗi tích bằng 1/2, nên trung bình tăng theo $L$ | Hạng tử cuối $2^L2^{-L}$ (mọi bit 0) không có nhãn; nhỏ |
| $\Pr[M\notin G]\le(4\eta)^{g/2}$ | `s03-04` | Xác suất trung vị ra ngoài $G$ giảm theo lũy thừa của $g$ | Vì sao cần $\eta<1/4$ (tức $4\eta<1$) chưa nói |
| $G=(d/\lambda,\lambda d)$, $\eta=1/\lambda+e^{-\lambda/2}$ | `s03-04` | Hai phía của "lệch quá $\lambda$ lần" | Đủ (đã có nhãn) |
| $(0{,}573)^{10{,}5}\approx0{,}0029$ | `s03-04` | Một con số nhỏ | $0{,}573=4\eta$ ở $\lambda=8$ và $10{,}5=q/2$: **rút ra được một phần** |
| $\binom g{g_0}\eta^{g_0}\le2^g\eta^{g/2}$ | `s03-05` | Số cách chọn nửa số giá trị, nhân xác suất cả nửa cùng ra ngoài | Bước rút gọn ($\binom g{g_0}\le2^g$, $g_0\ge g/2$) không có nhãn |
| $X=r(2v_I-1)$ | `s03-07` | $r$ bù xác suất chọn $1/r$; $v$ là số lần ở hậu tố | Đủ |
| $\mathbb E[X]=\sum_u\sum_v(2v-1)=F_2$ | `s03-09` | Ghép theo phần tử: 25 + 16 + 9 + 9 | Đủ |
| $\mathbb E[r(v^p-(v-1)^p)]=F_p$ | `s03-10` | Cầu nối $2v-1=v^2-(v-1)^2$ | Đủ |
| $A_j[h_j(u)]=f_u+Z_j$, $\widehat f_u=\min_j$ | `s03-12` | Ô bằng tần suất cộng nhiễu va chạm | $Z_j$ gồm những gì: rút ra một phần từ H10 |
| $m=\lceil2\kappa/\varepsilon\rceil$, $t=\lceil\log_2(1/\delta)\rceil$, $\le2^{-t}$ | `s03-15` | $r/\kappa$ là mức của phần tử chiếm $1/\kappa$ dòng; $\varepsilon$ là phần được sai của mức đó; thêm một hàng thì xác suất giảm nửa | Đủ |
| $\Pr[Z_j\ge2r/m]\le\tfrac12$, $2r/m\le\varepsilon r/\kappa$, tích trên các hàng | `s03-16` | Markov cho mỗi hàng; mọi hàng cùng thất bại | Nguồn của $\mathbb E[Z_j]\le r/m$: **rút ra được một phần** |

Ý 3 làm được gần đủ. Còn hở ba chỗ: $4\eta$ và $q/2$ ở `s03-04`, nguồn của $\mathbb E[Z_j]\le r/m$ ở `s03-16`, và bước rút gọn ở `s03-05`.

### 1.4 Những chỗ cần sửa trước hết

1. **`s03-04`.** Viết kết luận $\Pr[M\notin G]\le(4\eta)^{q/2}$ và $4\eta\approx0{,}573$ vào công thức hiển thị. Nói trên mặt trang rằng Bổ đề cũng áp dụng cho các trung bình nhóm. Đây là chỗ "từ lý thuyết đến thuật toán" còn đứt.
2. **`s03-08`/`s03-09`, `s03-06`.** Nối 55 với kỳ vọng 59. Đổi việc của sinh viên ở `s03-09` sang câu "đếm cả dòng thì sao" (đáp số 103).
3. **`s03-10`.** Viết đủ bước hồ chứa.
4. **`s03-12`, `s03-16`.** Nói $Z_j$ là gì bằng lời, lý do phải dùng họ phổ dụng, và nguồn của $r/m$.
5. **`s03-05`, `s03-11`.** Sửa "bên trái hoặc phải" ở `s03-05`; thêm nhãn "mỗi hàng một hàm" vào H10.
6. **Đồng bộ `storyboard-chung.md`** (§3).

---

## 2. Đề xuất của lần trước: đã làm gì, làm tốt đến đâu

| Trang | Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|---|
| `s03-00` | Lead chứa cầu nối 2, 8, 16; bỏ khỏi keys | **Đã làm, tốt** | Đúng nguyên văn đề xuất. L1 đã khép |
| `s03-02` | Dòng chi phí | **Đã làm, khá** | Đặt thành `▷` trong `<pre>`, không tốn số đếm. Thiếu chi phí truy vấn ($q$ phép cộng, sắp $g$ số); chấp nhận được |
| `s03-02` | Ý tưởng chia việc hai tầng | **Đã làm, tốt** | Câu "Trung vị: hiếm lệch quá $\lambda$ lần; trung bình nhóm: thoát lũy thừa của 2" xóa được mâu thuẫn bề ngoài với `s03-01` |
| `s03-04` | Gọi tên $M$ | **Đã làm** | "Trung vị $M$ của $q$ ước lượng" |
| `s03-04` | Nhãn cho $\eta$ | **Đã làm, tốt** | Hai nhãn đúng phía |
| `s03-04` | Viết kết luận $(4\eta)^{q/2}$ | **Không làm** | Con số có, công thức không có |
| `s03-04` | Lưu ý về trung bình nhóm | **Chuyển xuống ghi chú diễn giả** | Sinh viên không đọc ghi chú diễn giả, nên trên mặt trang chỗ hở vẫn còn |
| `s03-04` | Đổi việc của sinh viên | **Đã làm, tốt** | $\lambda=6$ cho $\eta\approx0{,}216$, đáp số không in sẵn |
| `s03-05` | "trái hoặc phải, vì $G$ là khoảng" | **Không làm** | Việc của sinh viên vẫn không có chỗ bám |
| `s03-07` | Lý do *tăng đếm* trước; đổi việc của sinh viên; chi phí | **Đã làm, tốt** | Ba điểm đều vào trang. Việc mới ($X=105$) rất tốt |
| `s03-07` | Chú giải $r$ | **Đã làm, tốt** | "bù xác suất $1/r$" |
| `s03-08` | Đánh số vị trí trên dòng | **Đã làm, tốt** | |
| `s03-09` | Đổi việc của sinh viên sang câu hỏi 103 | **Không làm** | Việc "cộng mười lăm số" nay vô nghĩa, vì tổng đã in ngay dòng trên |
| `s03-10` | Viết đủ bước của biến thể | **Không làm** | Trường "Mục đích" vẫn ghi "chi phí", trong khi chi phí đã chuyển sang `s03-07` |
| `s03-11` | Nhắc lại "$F_2$ không chỉ ra phần tử lặp" | **Đã làm** | |
| `s03-12` | Lý do cần họ phổ dụng | **Không làm** | |
| `s03-14` | Gán fragment cho dòng "b, c, d đúng"; viền ô của a | **Đã làm, tốt** | |
| `s03-15` | Đổi việc của sinh viên; sửa trường "Quyết định" | **Đã làm, tốt** | Định lý nay nối thẳng với ví dụ chính |
| `s03-16` | Đổi thứ tự dòng thay số | **Đã làm** | Vế "dưới ngưỡng 10: không hàng nào thất bại" chưa thêm |
| chung | Đồng bộ `storyboard-chung.md` | **Không làm** | Xem §3 |

Tóm lại, nhóm sửa về chi phí và cài đặt (`s03-02`, `s03-07`) cùng nhóm sửa về việc của sinh viên (`s03-04`, `s03-07`, `s03-15`) làm tốt; phần thụt lùi của vòng trước đã khắc phục. Còn bốn đề xuất chưa làm: kết luận Hệ quả và trung bình nhóm (`s03-04`), "trái hoặc phải" (`s03-05`), câu hỏi 103 (`s03-09`), các bước hồ chứa (`s03-10`). Lý do họ phổ dụng (`s03-12`) cũng chưa làm.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 3 gồm một cải tiến và hai thuật toán phụ, nên đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Storyboard giữ thêm chạy tay và định lý chính, vẫn trong trần trang. Bài toán, ví dụ và ứng dụng của $F_0$, $F_2$, $f_u$ đã có ở mạch 1 (`s01-07`–`s01-10`), và mạch 3 không lặp lại ứng dụng. Như vậy là đúng quy tắc.

| Bước | GỘP-ƯỚC-LƯỢNG | Biến AMS | Count-Min |
|---|---|---|---|
| Giới hạn mở bước | `s03-00` lead, `s03-01` ✓ | `s03-06` ✓ | `s03-11` ✓ |
| Ý tưởng | `s03-02` dòng đầu ✓ | `s03-06`, Trực quan ở `s03-07` ✓ | `s03-11` ✓ |
| Mã giả có hàm con | `s03-02` ✓ | `s03-07` ✓ | `s03-13` ✓ |
| Chạy tay ngay sau, hiện dần | `s03-03` ✓ | `s03-08` ✓ | `s03-14` ✓ |
| Điểm cài đặt | $g$ lẻ ở Đầu vào ✓ | `▷` tăng trước ✓ | ghi chú diễn giả (hàng từ 0) ✓ |
| Độ phức tạp | `▷` ở `s03-02` ✓ | `▷` ở `s03-07` ✓ | `s03-13` ✓ |
| Đánh giá | `s03-04`, `s03-05` (chỉ cho $g=q$) | `s03-09` ✓ | `s03-15`, `s03-16` ✓ |
| Cải tiến | — | `s03-10` (chỉ có lời) | — |
| Bài tập cuối mạch | — | — | `s03-17` ✓ |

**Chỗ lệch còn lại:**

- **L3 (`s03-04`), còn một phần.** Đánh giá không phủ thuật toán đã viết ($g<q$).
- **L11 (`s03-10`), lệch mới ghi nhận.** Biến thể "chưa biết $r$" là một cải tiến, nên vòng rút gọn cần ý tưởng, các bước và chi phí. Trang chỉ có một câu ý tưởng; các bước thiếu (xem §1.2b), chi phí không nói là giữ nguyên. Ghi chú không có khối thuật toán cho biến thể này, nên không lập listing mới. Chỉ cần viết các bước thành hai dòng chữ.
- **L8 (`s03-12`), lệch nhẹ, còn nguyên.** Định nghĩa họ phổ dụng đứng trước mã giả nhưng chỉ phục vụ phần đánh giá. Chấp nhận được nếu trang nói vì sao cần nó.
- **Trường "Mục đích" của `s03-10`** còn ghi "chi phí": sửa thành "nêu mômen bậc $p$".
- **Lệch với `storyboard-chung.md`:**
  - mục 4, dòng của `s03-01`: ghi "không nhãn", trong khi mặt trang đã có (1), (2);
  - mục 4, dòng của `s03-07`: chú giải (1) còn ghi "độ dài dòng", Trực quan còn ghi "Phần tử lặp nhiều dễ được chọn, bộ đếm lớn";
  - mục 4, dòng của `s03-09`: dòng thay số còn theo vị trí ($9,7,5,5,\ldots$), không theo phần tử;
  - bảng listing: `s03-07` còn ghi 8 và 9 dòng, nay là 9 và 10;
  - §0 điểm 6: ghi *tăng đếm* trước *mở biến* "ở ghi chú diễn giả", nay đã ở `▷` trong listing.

---

## 4. Đề xuất theo trang

Mọi đề xuất sửa ngay trong trang; mạch 3 giữ 18 trang. Công thức hiển thị không tính số đếm, nên ưu tiên đưa quan hệ vào đó. Số đếm cần đo lại bằng `deck_lint.py`.

### Gộp ước lượng

**`s03-01`.** Thêm nhãn (3) dưới hạng tử $2^L\cdot2^{-L}$, chú giải "(3) mọi bit 0". Tốn khoảng 3 token; trang vẫn ≤ 30.

**`s03-02`.** Giữ nguyên. Có thể nối dài dòng `▷` chi phí: "▷ truy vấn: q phép cộng, sắp g số". Dòng này nằm trong `<pre>`, không tính số đếm.

**`s03-04`** (ưu tiên số 1).
- Rút dòng Bổ đề bằng KaTeX để có chỗ: "**Bổ đề.** $W_1,\ldots,W_g$ độc lập, $g$ lẻ, trung vị $M$, $\Pr[W_\gamma\notin G]\le\eta$:". Một biểu thức KaTeX thay cho sáu từ "ra ngoài khoảng $G$ xác suất $\le\eta$".
- Thêm nửa câu "($W_\gamma$: ước lượng hay trung bình nhóm)" ngay sau "độc lập". Đây là câu nối Bổ đề với thuật toán có $g<q$.
- Công thức hiển thị của Hệ quả gồm hai dòng:
  - $G=(d/\lambda,\lambda d),\quad\eta=\underbrace{1/\lambda}_{(1)}+\underbrace{e^{-\lambda/2}}_{(2)}<\tfrac14,\quad\Pr[M\notin G]\le(4\eta)^{q/2}$
  - $\lambda=8:\ 4\eta\approx0{,}573;\qquad q=21:\ 0{,}573^{10{,}5}\approx0{,}0029$
- Nếu còn chỗ, thêm "$\eta<\tfrac14$: $4\eta<1$, cận giảm theo $q$" vào chú giải. Nếu vượt 40, để vế này ở công thức hiển thị dưới dạng $(4\eta<1)$.

**`s03-05`.**
- Dòng đầu: "$M$ bên trái (hay phải) khoảng $G$ kéo theo $g_0=(g+1)/2$ giá trị cùng phía." Thêm khoảng 2 token.
- Thêm một dòng hiển thị ví dụ, không tính số đếm: $g=5:\ W_{(1)}\le W_{(2)}\le\underbrace{W_{(3)}}_{M}<d/\lambda$. Dòng này chở bước 1 của chứng minh mà không cần hình.
- Gắn nhãn (3) cho dấu $\le$ thứ hai, chú giải "(3) $\binom g{g_0}\le2^g$, $g_0\ge g/2$". Trang vẫn dưới trần 50.

### Biến AMS

**`s03-08`.**
- Đổi dòng cuối thành: "*ước lượng*: 75, 45, 45; trung bình 55 cho lần rút này, kỳ vọng $F_2=59$." Câu này nối thẳng sang `s03-09`.
- Ghi chỉ dẫn "chỉ ghi vị trí làm đổi một biến" thành chữ trên mặt trang, ngay trên bảng. Không có nó, sinh viên sẽ hỏi vì sao hàng 4, 5, 6 bị bỏ.

**`s03-09`.** Đổi việc của sinh viên thành: "Nếu bộ đếm là $f_{x_I}$ của cả dòng, kỳ vọng bằng bao nhiêu?" Đáp số $2F_2-F_1=103\ne59$ (ghi chú, câu hỏi tự kiểm tra 2). Câu này đồng thời trả lời câu "vì sao vị trí 1 không được đếm" của `s03-06`.

**`s03-10`.** Viết lại dòng đầu thành hai dòng:
- "Chưa biết $r$: $s$ phần tử đầu mở $s$ biến; phần tử thứ $r$ rút $j$ đều trên $\{1,\ldots,r\}$."
- "$j\le s$: biến $j$ thành $(x_r,1)$; *tăng đếm* vẫn chạy trước; vẫn $s$ cặp."

Hai dòng thêm khoảng 15 token. Để giữ ≤ 40, đưa vế $\mathbb E\bigl[r(v_I^{\,p}-(v_I-1)^p)\bigr]=F_p$ của Hệ quả thành công thức hiển thị. Sửa trường "Mục đích" (§3).

### Count-Min

**`s03-11`.** Trong H10, thêm một nhãn "mỗi hàng một hàm" (5 âm tiết) ở mép trái ba hàng; hình lên 7 nhãn, vẫn trong giới hạn.

**`s03-12`.**
- Dòng Định nghĩa, thêm ở cuối: "đều từng giá trị chưa đủ." Việc của sinh viên (hàm hằng) khi đó trả lời luôn cho "vì sao".
- Đổi dòng Trực quan thành: "**Trực quan.** $Z_j$ cộng tần suất các phần tử khác cùng ô: không âm; ô nhỏ nhất ít nhiễu nhất."
- Hai sửa đổi thêm khoảng 10 token, cần đo lại. Nếu vượt 40, bỏ dòng Ký hiệu, vì $h_j$ đã có trong công thức và trên H10 nếu thêm nhãn như trên.

**`s03-14`.** Tô $\tC{3}$ ở dòng "Lời giải: $5+\tC3$" theo NT32, vì trang có biểu diễn thứ hai của $Z_j$ (bảng). Đổi ô $x_r$ của hàng 15 từ "—" thành "cuối dòng".

**`s03-16`.**
- Thay câu "Phổ dụng cho $\mathbb E[Z_j]\le r/m$; Markov cho mỗi hàng:" bằng câu dẫn ngắn "Phổ dụng, rồi Markov cho mỗi hàng:" và đưa phép tính vào công thức hiển thị: $\mathbb E[Z_j]\le\sum_{u'\ne u}f_{u'}\cdot\underbrace{\tfrac1m}_{(2)}\le\tfrac rm,\quad\Pr[Z_j\ge2r/m]\le\tfrac12$. Chú giải: "(2) trùng ô với $u$".
- Nối dài dòng bảng: "… thực tế $Z_1=Z_2=3$, dưới ngưỡng $2r/m=10$: không hàng nào thất bại."

**`s03-03`, `s03-06`, `s03-07`, `s03-13`, `s03-15`, `s03-17`.** Giữ nguyên. Ở `s03-03`, ghi rõ dòng khẳng định và dòng "Trung bình thuần …" là một hay hai fragment.

**`storyboard-chung.md`.** Đồng bộ năm chỗ đã liệt kê ở §3.

---

## 5. Hình đề xuất

| Mã | Trang | Thay đổi | Thành phần, số liệu, chú thích |
|---|---|---|---|
| H10 | `s03-11` | thêm một nhãn | Mép trái ba hàng có một ngoặc dọc, nhãn "mỗi hàng một hàm". Giữ sáu nhãn cũ ("104", "78", "90", "f_u", "nhiễu", "f_u ≤ 78"); tổng 7 nhãn |
| Dòng sắp năm giá trị | `s03-05` | KaTeX hiển thị, không phải SVG | $W_{(1)}\le W_{(2)}\le W_{(3)}$, ngoặc dưới $W_{(3)}$ nhãn $M$, bên phải "$<d/\lambda$". Đây là bước "quá nửa ra ngoài" ở dạng nhìn được |
| H7, H8, H9 | `s03-01`, `s03-03`, `s03-06` | giữ | Đạt yêu cầu |
| Bảng `s03-14` | `s03-14` | thêm tô màu | Hai ô "8" của a viền đậm (đã có); thêm $\tC{3}$ ở dòng Lời giải |

---

## 6. Cân đối số trang (trần 72)

Mọi đề xuất ở §4 sửa ngay trong trang, nên mạch 3 vẫn 18 trang và phần giảng vẫn 72/72. Nếu `s03-04` vẫn vượt 40 sau khi rút gọn bằng KaTeX, dùng phương án B của vòng trước. Gộp `s03-12` vào `s03-13` (công thức $A_j=f_u+Z_j$ lên đầu trang listing, định nghĩa họ phổ dụng chuyển sang `s03-16`) cho −1 trang. Tách `s03-04` thành Bổ đề và "Mẹo trung vị cho phép gộp" cho +1 trang. Tổng thay đổi bằng 0.

---

## 7. Kiểm số liệu

Tôi đã tính lại; mọi số khớp ghi chú:
- $\eta(6)=1/6+e^{-3}\approx0{,}216$; $\eta(8)\approx0{,}1433$; $4\eta\approx0{,}573$; $0{,}573^{10{,}5}\approx0{,}0029$.
- Đổi thứ tự hai lời gọi ở `s03-07`: biến 1 thành $(\mathrm c,4)$, $X=15\cdot7=105$.
- AMS: 75, 45, 45, trung bình 55. Ghép theo phần tử: 25 + 16 + 9 + 9 = 59.
- Bảng $2\times3$: các hàng 1–5 đúng; hàng cuối $[8,4,3]$, $[3,8,4]$.
- Việc ở `s03-15`: $2r/m=10$, $5+10=15>8$.
- Bài tập 09.4: $m=2\,000$, $t=7$, $mt=14\,000$, sai cho phép $0{,}001\,r$.

---

## 8. Chấm điểm

Bản này khắc phục được phần thụt lùi về chi phí, khép cầu nối mở mạch và làm tốt các việc của sinh viên. Phần Kể lại như sinh viên vẫn còn một chỗ "không rút ra được": bảo đảm cho GỘP-ƯỚC-LƯỢNG với $g<q$ ở `s03-04`. Lý do phải dùng họ phổ dụng ở `s03-12` cũng chưa rút ra được, nhưng là chỗ nhỏ hơn. Còn vài chỗ chỉ "rút ra được một phần" (`s03-05`, `s03-09`, `s03-10`, `s03-16`). Vì thế "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa được 9. Ý 3 còn hở $4\eta$ và nguồn của $r/m$, nên "Liên kết ví dụ–toán" cũng chưa được 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8 |
