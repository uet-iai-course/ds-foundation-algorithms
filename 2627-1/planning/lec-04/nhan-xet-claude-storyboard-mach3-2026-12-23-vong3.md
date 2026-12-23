# Nhận xét của Claude CLI (thay Codex): storyboard mạch 3 "— Ghép các véc-tơ chủ đề tính trước", Bài 04 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-04/storyboard.md` tại `e399cc5` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach3-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 3 "— Ghép các véc-tơ chủ đề tính trước", Bài 04: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
Mình đã đọc xong bốn tệp đầu vào và tính lại các số. Dưới đây là báo cáo; không có tệp nào được ghi.

# Rà soát storyboard mạch 3 (vòng 3): "Ghép các véc-tơ chủ đề tính trước", Bài 04

**Phạm vi.** Chín trang, từ `lec04-s03-00` đến `lec04-s03-08`. Tôi đối chiếu bản này với `nhan-xet-truoc.md` (nhận xét vòng 2, các đề xuất P1–P9, H1, H2), `storyboard-chung.md` và `ghi-chu.md` §3.

**Kiểm số.** Tôi đã tính lại mọi số trên mặt trang, và tất cả đều khớp ghi chú:
- tỷ số $8\cdot10^{18}/1{,}28\cdot10^{11}\approx6\cdot10^7$;
- bảng hai quy tắc bù: $5/9$, $1/9$, $1/3$; $3/5$, $0$, $3/10$;
- $18/47\approx0{,}383$;
- $g=(3/10,13/60,4/15,13/60)$ và thứ hạng trong ngoặc của cả ba cột;
- dòng kiểm $\tfrac45(\tfrac12\cdot\tfrac{13}{60}+\tfrac4{15})=\tfrac3{10}$;
- $2{,}06\cdot10^{13}$, $1{,}28\cdot10^{11}$, $31\,000$, $1{,}3\cdot10^{12}$;
- hai số sinh viên phải ước: $\approx4\cdot10^7$ và hoàn vốn sau 16 truy vấn;
- $r^*_{\{\mathrm A\}}$ ở `s03-08`.

---

## Kể lại như sinh viên

*Tôi đóng vai sinh viên học phần lần đầu và chỉ dựa vào mục "Mặt trang" cùng hình dự kiến.*

### 1. Ý đồ của phần này

"Mạch trước đã tính được PageRank theo chủ đề cho một phân phối dịch chuyển, nhưng mỗi truy vấn lại cần một phân phối riêng. Hình ba cột cho em thấy hai cách làm thẳng đều không dùng được: lưu cho từng người thì tốn $8\cdot10^{18}$ byte, còn tính khi người dùng hỏi thì mất $1{,}3\cdot10^{12}$ phép toán. Cách thứ ba là tính trước 16 véc-tơ, mỗi chủ đề một véc-tơ. Khi có truy vấn, chỉ cần cộng các véc-tơ đó theo trọng số lấy từ các trang người dùng vừa xem. Mạch đi theo thứ tự: chứng minh phép cộng ấy cho đúng PageRank của phân phối trộn, chỉ ra một cách bù nút cụt làm phép cộng sai, viết thuật toán hai pha, chạy tay, tính chi phí (ô "?" của hình được điền 31 000), rồi làm bài tập."

So với vòng trước, cả ba chỗ hở đều đã được lấp: nhãn "k = 16 chủ đề", nhãn "từ trang vừa xem", và tiêu đề `s03-02` trả lời câu hỏi "ghép có đúng không". Còn một chỗ:

- **`s03-01`: câu hỏi "tổng có trọng số có còn là PageRank không?" — không rút ra được từ trang chiếu.** Tiêu đề `s03-02` trả lời câu hỏi này, nhưng câu hỏi chưa từng được đặt ra. Ô "?" trên hình `s03-01` hỏi về *chi phí*, không hỏi về *tính đúng*. Sinh viên đọc `s03-01` chưa thấy có lý do để nghi ngờ phép cộng.

### 2. Các phương pháp xuất hiện

**(a) Hai cách làm thẳng: lưu từng người, tính khi hỏi (`s03-01`).**
- Kể lại được đủ: hai nhãn số trên hình, nền xám, hình đồng hồ.

**(b) Ghép các véc-tơ chủ đề: pha tính trước và TRẢ-LỜI-TRUY-VẤN (`s03-02`, `s03-05`, `s03-06`).**
- *Ý tưởng trong một câu:* mỗi chủ đề tính trước một véc-tơ PageRank; khi có truy vấn, cộng các véc-tơ theo trọng số của truy vấn rồi xếp hạng.
- *Từng bước:*
  1. Pha tính trước chạy một lần. Với mỗi chủ đề, chạy PageRank theo chủ đề với cùng β, bù nút cụt đều, và dịch chuyển đều trên tập chủ đề. Kết quả cất vào kho R. Các nhãn của hình hai pha cho đủ những điều này.
  2. Khi có truy vấn, với mỗi trang ứng viên (trang chứa từ của truy vấn), lấy điểm của trang trong từng véc-tơ, nhân với trọng số rồi cộng lại.
  3. Xếp các trang ứng viên theo tổng, từ cao xuống thấp.
- *Vì sao đúng:* có thể hình dung một đám người lướt chia thành nhóm theo trọng số. Các nhóm đi chung các liên kết, chỉ khác nơi nhảy về. Gộp các nhóm lại thì được đúng đám người lướt của phân phối trộn (hình H1, thanh của A $=\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10}$). Về công thức: áp $F_v$ lên tổng thì được lại chính tổng, và $F_v$ chỉ có một điểm cố định. Phần kể lại này **đã đủ**, tốt hơn hẳn vòng trước.
- *Khác mạch 2 ở đâu:* mạch 2 lặp trên cả đồ thị cho mỗi $v$. Ở đây phép lặp chạy $k$ lần từ trước, còn mỗi truy vấn chỉ làm $c(2k-1)$ phép toán, không phụ thuộc $n$.
- *Chỗ chưa kể lại được:*
  - **`s03-02`.** Câu "Vế phải là điểm cố định của $F_v$; điểm này duy nhất:" bỏ mất bước kết luận "nên vế phải bằng vế trái". Em suy ra được, nhưng chữ "điểm này duy nhất" đọc như thể vế phải duy nhất, chứ không phải $F_v$ chỉ có một điểm cố định. Đẳng thức cuối của chuỗi ($\beta\bar Mr^*_{v_q}+(1-\beta)v_q=r^*_{v_q}$) cũng không ghi lý do: $r^*_{v_q}$ là điểm cố định của $F_{v_q}$.
  - **`s03-02`.** Không rút ra được từ trang chiếu: số $12/35$ trên thanh của A lấy từ đâu. $R[1]$ chỉ xuất hiện ở `s03-06`. Đây là chỗ hở nhỏ.
  - **`s03-06`.** Việc của sinh viên là "tính $g_{\mathrm C}$ trước khi hàng C hiện", nhưng việc này **không làm được**. $R[1][\mathrm C]=37/105$ và $R[2][\mathrm C]=19/105$ chỉ hiện *cùng* hàng C, vì mỗi fragment là cả một hàng. Trước khi hàng ấy hiện, em không có dữ liệu để tính.

**(c) Biến thể "bù nút cụt theo $v$" (`s03-03`, `s03-04`).**
- *Ý tưởng:* điểm của nút cụt chia theo $v$ thay cho chia đều.
- *Làm gì:* đọc bảng thì thấy với cách chia đều, trung bình bằng tính trực tiếp; với cách theo $v$, trung bình là $3/10$ còn ô trực tiếp là "?". Lời giải $18/47\approx0{,}383>3/10$ có trên mặt trang (**đã sửa**). Cơ chế: theo $\{\mathrm C\}$ mọi điểm kẹt ở C; khi trộn, người kẹt nhảy theo $v$ trộn nên một nửa sang A (**đã sửa**).
- *Chỗ chưa kể lại được:*
  - **`s03-04`.** Không rút ra được từ trang chiếu: vì sao phần dịch chuyển $(1-\beta)v$ cũng phụ thuộc $v$ mà không làm hỏng phép ghép, còn phần bù theo $v$ thì làm hỏng. Câu "Phần nút cụt tùy nơi kẹt" mới chạm tới ý này. Nửa còn lại, "mỗi nhóm luôn dịch chuyển đúng $1-\beta$, bất kể đang đứng đâu", đã bị bỏ khỏi bản sửa.
  - **`s03-02` → `s03-04`.** Không rút ra được từ trang chiếu: $\bar M$ chứa phần bù nút cụt chia đều. `s03-04` viết "bước «$\bar M$ chung» hỏng", nhưng `s03-02` gắn nhãn là "$\forall q$", hình H1 lại ghi "chung liên kết". Em phải tự nối ba cách gọi này, và phải tự nhớ ở mạch 2 rằng $\bar Mr$ gồm cả $\delta(r)/n$.
  - **`s03-03`.** Không rút ra được từ trang chiếu: vì sao cách bù này đáng xét (thư viện đặt mặc định như vậy). Lý do chỉ có ở ghi chú diễn giả.
  - **`s03-03` và `s03-04`.** Không có hình nào cho thấy "người kẹt ở C nhảy đi đâu". Cơ chế chỉ có bằng chữ, trong khi chỉ cần một hình là nó rõ ngay.

### 3. Các công thức chính

| Công thức (trang) | Em kể lại được | Không rút ra được từ trang chiếu |
|---|---|---|
| Tỷ số byte (hình `s03-01`) | Hai nhãn byte; em tự chia ra $\approx6\cdot10^7$ | — |
| $r^*_{\sum w_qv_q}=\sum w_qr^*_{v_q}$ (`s03-02`) | (1) PageRank với dịch chuyển trộn; (2) véc-tơ chủ đề $q$; trọng số không âm, tổng 1; điều kiện cùng β | $v_q$ đều trên $S_q$: chỉ thấy qua mũi tên của H1 (đủ dùng) |
| Dòng nhắc $F_{v_q}(r)=\beta\bar Mr+(1-\beta)v_q$ (`s03-02`) | Phần đi theo liên kết giống nhau cho mọi chủ đề ($\forall q$); phần dịch chuyển nhân với $w_q$ | $\bar M$ gồm cả phần bù nút cụt chia đều |
| Chuỗi $F_v(\sum w_qr^*_{v_q})=\dots$ (`s03-02`) | Tách tổng, gom theo $q$, được lại tổng | Lý do của đẳng thức cuối; bước "duy nhất nên bằng vế trái" (lỏng) |
| Thanh A trên H1 (`s03-02`) | Hai đoạn ½·12/35 và ½·9/35 cộng thành 3/10 | Nguồn của 12/35 |
| Bảng hai quy tắc bù (`s03-03`) | Mỗi ô là điểm của A | — |
| $\tfrac{18}{47}\approx0{,}383>\tfrac3{10}$ (`s03-04`) | Ô "?" được điền; lớn hơn trung bình | Vì sao *lớn hơn* (chỉ có bằng chữ, chưa có hình) |
| $g_i=w_1R[1][i]+\dots$ (`s03-05`) | Đủ | — |
| Bảng ghép (`s03-06`) | Đủ, kể cả thứ hạng | — |
| Dòng kiểm hàng A (`s03-06`) | $v=(0,\tfrac14,\tfrac12,\tfrac14)$; phần từ B, từ C, $v_{\mathrm A}=0$. **Đã sửa** | Hệ số ½ của B (bậc ra 2): suy ra được từ đồ thị trên H1 |
| $kK(5n+\ell)$, $K(5n+\ell)$ (`s03-07`) | Tính trước bằng $k$ lần "tính khi hỏi" | — |
| $c(2k-1)=ck+c(k-1)$ (`s03-07`) | $k$ phép nhân, $k-1$ phép cộng. **Đã sửa** | $c$ là gì: trang chỉ định nghĩa tập $C$ (`s03-05`), không định nghĩa $c=\lvert C\rvert$ |
| $O(c\log c)$ xấu nhất (`s03-07`) | Sắp xếp $c$ số, trường hợp xấu nhất | Ô Web vẫn để "—" |
| "Chỉ ghép trộn từ $k$ chủ đề" (`s03-07`) | — | Không rõ đây là một giới hạn, cũng không rõ giới hạn gì: sở thích nằm ngoài $k$ chủ đề thì không ghép được |

**Tóm lại:** sinh viên đã kể lại được ý đồ, cách thuật toán chạy và vì sao nó đúng. Còn hở ba chỗ:
1. câu hỏi "ghép có đúng không" chưa được đặt ra ở `s03-01`;
2. cơ chế làm phản ví dụ hỏng phép ghép chưa có hình và chưa so với phần dịch chuyển (`s03-04`); tên bước "$\bar M$ chung" chưa khớp với nhãn "$\forall q$";
3. việc của sinh viên ở `s03-06` không làm được với cách hiện dần hiện tại.

---

## Đối chiếu với nhận xét vòng trước

| Đề xuất | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| P1: tiêu đề trả lời câu hỏi còn treo | `s03-02` | Đã làm | Tiêu đề tốt. Nhưng câu hỏi chưa được *đặt ra* ở `s03-01` (xem Q1) |
| P2: dòng nhắc $F_{v_q}$ có nhãn | `s03-02` | Đã làm, nhãn bằng ký hiệu ($\forall q$, $\times w_q$) theo quy tắc không có chữ Việt trong `\text{}` | Tốt, nhưng `s03-04` vẫn gọi "$\bar M$ chung" chứ không dùng nhãn "$\forall q$" (Q3) |
| P2: câu về tính duy nhất | `s03-02` | Làm một phần | "điểm này duy nhất" vẫn lỏng (Q2) |
| P2: H1 thay dòng Trực quan | `s03-02` | Đã làm | **Tốt nhất vòng này.** Chấm đặc/rỗng, nét liền/đứt; thanh A mang dòng thế số; không dựa vào màu |
| P2: định nghĩa $v_q$ | `s03-02`, `s03-05` | Làm qua hình (mũi tên H1, nhãn "đều trên S_q" ở hình hai pha) | Chấp nhận được |
| P3: điền $18/47$ bằng công thức hiển thị | `s03-04` | Đã làm | Tốt |
| P3: cơ chế "người kẹt nhảy theo $v$" | `s03-04` | Đã làm | Tốt |
| P3: so với phần dịch chuyển ("dịch chuyển chia sẵn theo $w$") | `s03-04` | Bỏ | Chưa trả lời được "vì sao $(1-\beta)v$ không làm hỏng" (Q3) |
| P3: Kết luận "chia đều" | `s03-04` | Đã làm | Khớp với hàng bảng |
| P4: "nên C cụt" | `s03-03` | Đã làm | Tốt |
| P4: lý do thực tế (thư viện) | `s03-03`/`s03-04` | Để ở ghi chú diễn giả (theo quyết định #34) | Có thể đưa lên nếu Q3 giải phóng được số đếm |
| P5: nhãn "k = 16 chủ đề", "từ trang vừa xem", "bù đều", "đều trên S_q"; "Đầu vào (mỗi truy vấn)" | `s03-01`, `s03-05` | Đã làm đủ | Tốt; không tốn số đếm |
| P6: nhãn hệ số của dòng kiểm | `s03-06` | Đã làm ($\mathrm B\to\mathrm A$, $\mathrm C\to\mathrm A$, $v_{\mathrm A}$) | Tốt; nhãn ký hiệu còn gọn hơn đề xuất |
| P7: hàng "tính khi hỏi" | `s03-07` | Đã làm | Tốt; trùng nhãn cột giữa của hình |
| P7: điền ô "?" | `s03-07` | Đã làm bằng H2 (hình ba phương án bản điền) | Tốt; khép vòng với `s03-01` |
| P7: "xấu nhất"; tách $ck+c(k-1)$ | `s03-07` | Đã làm | Tốt |
| P7: ô Web của *xếp hạng* "≈10⁴" | `s03-07` | Chưa làm | Ô trong bảng không chứa chữ cái nên không tốn số đếm (Q6) |
| P8: đổi việc của sinh viên | `s03-07` | Đã làm | Tốt; cả hai số đều không có trên trang |
| P9: "($=R[1]$ của ví dụ)" | `s03-08` | Đã làm | Tốt |

Khoảng 85% đề xuất đã được làm, và phần lớn làm tốt. Vòng này đạt được hai điều: có hình nhóm người lướt (H1) và khép vòng ô "?" (H2). Chỗ còn yếu dồn vào cặp `s03-03`/`s03-04`, nơi vẫn chỉ có chữ.

---

## Đối chiếu trình tự NT-DSFA-14 (vòng rút gọn của cải tiến)

| Bước | Trang | Đánh giá |
|---|---|---|
| Giới hạn của thuật toán chính | `s03-01` | Đúng; có đủ hai giới hạn trên hình |
| Bài toán của cải tiến (đầu vào, đầu ra) | `s03-05` | Lệch nhẹ, chấp nhận được: phát biểu muộn, nhưng hình `s03-01` đã nêu ràng buộc |
| Ý tưởng | `s03-01` | Đúng (tiêu đề dạng câu cùng dòng thứ hai) |
| Tính chất, có chứng minh | `s03-02` → `s03-04` | Hợp lý khi tính chất đứng sau ý tưởng, vì tính chất là lý do ý tưởng đúng. **Còn lệch:** `s03-01` chưa để lại câu hỏi để `s03-02` trả lời (Q1). Mệnh đề trên mặt trang chỉ ghi "Cùng β", còn giả thiết thứ hai (bù chia đều, nằm ẩn trong $\bar M$) chỉ lộ ra ở `s03-04`. Đó là một lựa chọn sư phạm hay, với điều kiện `s03-04` chỉ thẳng được vào số hạng bị phá (Q3) |
| Mã giả: hàm con có tên, gọi lại | `s03-05` | Đúng: TRẢ-LỜI-TRUY-VẤN có tên; vòng tính trước gọi lại PAGERANK-THEO-CHỦ-ĐỀ |
| Chạy tay ngay sau mã giả, hiện dần | `s03-06` | Đúng vị trí. **Lệch:** đơn vị hiện dần là cả hàng, nên đầu vào ($R$) và bước tính ($g$) hiện cùng lúc. Trang không cho thấy "đầu vào có sẵn, *ghép* làm từng trang", và việc của sinh viên không làm được (Q4) |
| Cài đặt | — | Vòng rút gọn được miễn. Lưu ý cài đặt quan trọng duy nhất (thư viện bù theo $v$) chỉ nằm ở ghi chú diễn giả (Q3, tùy chọn) |
| Đánh giá: thời gian, bộ nhớ, các trường hợp | `s03-07` | Có thời gian, bộ nhớ và trường hợp xấu nhất của *xếp hạng*. *Ghép* như nhau trong mọi trường hợp, nên chỉ cần nói ở ghi chú diễn giả. Bất biến không áp dụng cho phép ghép không lặp |
| Cải tiến | — | Không có (mạch này đã là cải tiến) |
| Bài tập cuối mạch | `s03-08` | Đúng |
| Ứng dụng chỉ nêu ở mạch 1 | — | Đúng; nhãn "từ trang vừa xem" là nguồn của $w$, không phải nhắc lại ứng dụng |
| Trang tiêu đề | `s03-00` | Lệch nhỏ: `p.strand-keys` có "tính tuyến tính", nhưng từ này không xuất hiện trên mặt trang nào của mạch, vì đã chuyển xuống ghi chú diễn giả (Q7) |

---

## Góp ý theo trang (theo thứ tự ưu tiên)

### Q1. `lec04-s03-01`: đặt câu hỏi "ghép có đúng không" bằng nhãn hình (0 đơn vị)
- Trên `ba-phuong-an-slide.svg`, cột "chủ đề rồi ghép": thêm mũi tên từ chồng 16 thanh và hộp "trọng số w" tới một thanh kết quả. Gắn nhãn **"đúng PageRank?"** (4 âm tiết), viền nét đứt.
- Tiêu đề `s03-02` "Ghép theo trọng số cho đúng PageRank của phân phối trộn" khi đó trả lời đúng câu hỏi trên hình. Sinh viên có hai câu hỏi treo: "?" về chi phí (trả lời ở `s03-07`) và "đúng?" về tính đúng (trả lời ở `s03-02`). Cả hai cùng nằm trên một hình.
- Thêm nhãn ví dụ trên hai trong 16 thanh: "thể thao", "động vật", rồi "…". Hai chủ đề này có sẵn trong đoạn mở của ghi chú. Sinh viên lần đầu học sẽ hình dung được "chủ đề" là gì.

### Q2. `lec04-s03-02`: làm chặt bước "duy nhất" và đẳng thức cuối
- Sửa câu dẫn thành: "Vế phải là điểm cố định của $F_v$; $F_v$ chỉ có một:" (tăng khoảng 1 đơn vị, lên khoảng 28/30; cần đo).
- Trong khối `aligned` (không đếm):
  - đặt underbrace dưới ngoặc $\big(\beta\bar Mr^*_{v_q}+(1-\beta)v_q\big)$ với nhãn $F_{v_q}(r^*_{v_q})=r^*_{v_q}$;
  - nối thêm ở cuối $\;\Rightarrow\;\sum_qw_qr^*_{v_q}=r^*_v$.
- Khi đó chuỗi khép đủ ba bước: tách theo $q$, mỗi véc-tơ thành phần là điểm cố định của ánh xạ của nó, và điểm cố định duy nhất nên hai vế bằng nhau.

### Q3. `lec04-s03-04`: thêm hình "người kẹt ở C" và chỉ thẳng vào số hạng bị phá
Đây là đề xuất ưu tiên số 1 về trực quan.

**Mặt trang mới (ước khoảng 21–23/30, cần đo):**
- "**Lời giải:** (b)", kèm công thức hiển thị $\tfrac{18}{47}\approx0{,}383>\tfrac3{10}$ (giữ nguyên).
- Thêm công thức hiển thị (không đếm), dùng lại ký hiệu của `s02-01`:
  $$\underbrace{\beta\,\tfrac{\delta(r)}{n}}_{\forall q}\;\longrightarrow\;\beta\,\delta(r)\,v_i$$
- "Phần bù tùy nơi kẹt, nên $\beta\bar Mr$ không còn chung $\forall q$." Câu này thay "bước «$\bar M$ chung» hỏng" và dùng đúng nhãn $\forall q$ của dòng nhắc ở `s03-02`.
- "**Kết luận:** cùng $\beta$, bù nút cụt chia đều." (giữ nguyên)
- Bỏ câu "Theo $\{\mathrm C\}$, điểm kẹt ở C; trộn thì người kẹt nhảy theo $v$, nửa sang A." (khoảng 16 đơn vị). Hình H3 bên dưới mang ý của câu này.
- Nếu đo được ≤ 30, thêm "Có thư viện mặc định bù theo $v$." (khoảng 8 đơn vị) để sinh viên biết vì sao cách bù này đáng xét.

**Vì sao làm được:** dùng hình thì trần giảm từ 40 xuống 30. Bỏ câu cơ chế bằng chữ giúp trang xuống dưới trần mới. Công thức hiển thị trả lời câu hỏi "vì sao $(1-\beta)v$ không làm hỏng phép ghép": phần dịch chuyển luôn là $(1-\beta)$ lần tổng, còn phần bù là $\delta(r)$, tức lượng đang kẹt, nhân với $v$. Ghi chú diễn giả nên nói ra câu "mỗi nhóm luôn dịch chuyển đúng $1-\beta$, còn lượng kẹt thì khác nhau giữa các nhóm".

### Q4. `lec04-s03-06`: cho đầu vào hiện sẵn, bước *ghép* hiện dần
- Hai cột $R[1]$, $R[2]$ (kèm hạng) hiện sẵn từ đầu, vì đó là đầu vào đã tính trước. Mỗi fragment chỉ thêm ô $g$ của một hàng (*ghép*). Tiếp theo là fragment *xếp hạng*, rồi fragment kiểm. Số fragment vẫn là 5.
- Lợi ích kép:
  - việc của sinh viên "tính $g_{\mathrm C}$ trước khi ô hiện" trở nên làm được;
  - trang cho thấy đúng hai pha của hình `s03-05`: kho có sẵn, truy vấn chỉ ghép.
- Kỹ thuật: quy ước chung hiện ghi "hàng bảng dùng `<tr class="fragment">`". Có hai cách:
  - cho phép `<td class="fragment">` trên trang ▶ (cần kiểm `deck_lint.py`);
  - tách thành hai bảng đặt cạnh nhau: bảng $R$ tĩnh bên trái, bảng $g$ với từng `<tr class="fragment">` bên phải, cùng chiều cao hàng.

### Q5. `lec04-s03-03`: hỏi chiều thay cho hỏi số
- Sửa thành "**Câu hỏi:** ô dấu hỏi (a) bằng, (b) lớn hơn, (c) nhỏ hơn $\tfrac3{10}$?" (tăng khoảng 2, lên khoảng 40/40; cần đo).
- Lý do: phương án $18/47$ không tính tay được, nên hiện nay sinh viên chỉ đoán. Hỏi chiều buộc sinh viên lập luận "điểm kẹt ở C, khi trộn đi đâu", và lập luận đó chính là cơ chế của `s03-04` và hình H3.
- Nếu vượt 40, đưa "Điểm của A:" vào ô đầu của tiêu đề bảng: "Bù nút cụt (điểm A)".

### Q6. `lec04-s03-07`: định nghĩa $c$, điền ô Web, làm rõ giới hạn
- Trong công thức hiển thị tham số: viết $c=\lvert C\rvert=1000$ (không đếm).
- Ô Web của *xếp hạng*: "$\approx10^4$" ($1000\cdot\log_2 1000\approx10^4$; không có chữ cái nên không đếm).
- Sửa "Chỉ ghép trộn từ $k$ chủ đề." thành "Chỉ ghép được $v$ trộn từ $k$ chủ đề." (tăng khoảng 2). Bù lại: chuyển "Truy vấn không phụ thuộc $n$." (khoảng 6) thành nhãn trên hình H2, đặt ngay dưới ô "31 000 phép toán": "không phụ thuộc n" (≤ 5 âm tiết). Số đếm ước khoảng 25/30.

### Q7. `lec04-s03-00`: khóa của mạch
- Trong `p.strand-keys`, thay "tính tuyến tính" bằng "ghép đúng" hay "điều kiện ghép". Từ "tính tuyến tính" không còn trên mặt trang nào của mạch, nên sinh viên gặp một khóa không có chỗ neo.

### Q8. Ghi chú nhỏ
- `s03-05`: chú thích tiếng Anh "(candidate page)" đặt sau "tập trang ứng viên" thì lệch số ít/số nhiều và lệch "tập". Nên viết "tập trang ứng viên (candidate pages) $C$", hoặc đặt chú thích ngay sau "trang ứng viên".
- `s03-02`, hình H1: thêm nhãn phụ "R[1]" dưới đoạn "½ · 12/35" và "R[2]" dưới đoạn "½ · 9/35" (không đếm). Khi đến `s03-06`, sinh viên nhận ra đó là hai cột của bảng.
- Thời lượng 12 phút cho 8 trang nội dung, trong đó có một câu hỏi của mạch, là sát. Nên dành khoảng 2 phút cho `s03-03`/`s03-04` và đi nhanh `s03-08` (trang chỉ đề).

---

## Hình đề xuất

**H3. `nguoi-ket-o-c-slide.svg` (`s03-04`, mới; thay câu cơ chế bằng chữ).**
- **Bố cục:** hai khung ngang hàng, cùng đồ thị bốn trang. Cạnh C → A đã bỏ, vẽ nét mờ kèm nhãn "đã bỏ". Nút C có cụm chấm đặc, nhãn "người kẹt".
- **Khung trái "tính riêng {C}":** mũi tên bù nút cụt từ C vòng về C (nét liền), nhãn "về C". Dưới nút A ghi nhãn "A: 0".
- **Khung phải "trộn":** từ C tách hai mũi tên bù có độ dày bằng nhau: một mũi tên tới A (nét đứt, viền đậm), nhãn "½ sang A"; một mũi tên về C, nhãn "½ về C". Dưới nút A ghi nhãn "A: 18/47".
- **Đáy hình:** hai thanh ngang cùng thang đo, cho điểm của A: thanh "trung bình 3/10" (rỗng) và thanh "trực tiếp 18/47" (đặc). Phần chênh có ngoặc, nhãn "+0,083".
- **Quy ước:** phân biệt bằng nét liền/đứt và đặc/rỗng, không chỉ dựa vào màu. Mọi nhãn ≤ 5 âm tiết. Kiểu chấm giống H1, để hình nối với hình ảnh nhóm người lướt.
- **Câu khẳng định của hình:** tính riêng thì người kẹt ở C quay về C; khi trộn thì một nửa sang A, nên A được nhiều hơn trung bình.

**Sửa nhãn trên các hình đã có (không đếm):**
- `ba-phuong-an-slide.svg`: "đúng PageRank?", "thể thao", "động vật" (Q1);
- `ba-phuong-an-dien-slide.svg`: "không phụ thuộc n" (Q6);
- `nhom-nguoi-luot-slide.svg`: "R[1]", "R[2]" (Q8).

---

## Ngân sách trang

Không thêm và không bỏ trang. Mạch giữ 9 trang; phần giảng giữ 71/72. Các phần bổ sung được bù như sau:
- `s03-04` đổi câu cơ chế lấy hình H3 (khoảng 40 xuống khoảng 23, theo trần 30);
- `s03-07` chuyển "không phụ thuộc $n$" lên nhãn hình;
- mọi bổ sung khác nằm trong công thức hiển thị, ô bảng không có chữ cái, hoặc nhãn hình ≤ 5 âm tiết.

Mọi số đếm ở trên là ước tính, cần đo lại bằng `dem.py`. `s03-03` (Q5) sát trần nhất.

---

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
