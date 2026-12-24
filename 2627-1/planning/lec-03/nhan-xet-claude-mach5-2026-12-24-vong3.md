# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia khối và gộp theo hàng khối", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad`; 12 trang (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-23-vong2.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Chia khối và gộp theo hàng khối" (mạch 5) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html#/5

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 12 trang của phần này, đúng thứ tự trình chiếu (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec03-s05-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sửa vòng 3, mạch 5 “Chia khối và gộp theo hàng khối” (lec03-s05-00 → lec03-s05-11)

## Tóm tắt

- **Bản này gần như chưa đổi so với lần nhận xét trước.** Tôi so từng trang với `nhan-xet-truoc.md` và chỉ thấy một thay đổi: lec03-s05-09 thêm “chưa đo $\Delta$” sau $3n+m$. Như vậy chỉ một đề xuất được làm, và mới làm một phần. Các đề xuất còn lại chưa được làm, kể cả bốn chỗ ★ mà sinh viên không tự kể lại được.
- **Bốn lỗ hổng chính vẫn còn:**
  - không thấy vì sao gom theo hàng mà không theo cột (s05-06);
  - không biết “5 tác vụ thay 25” phải trả giá bao nhiêu (s05-08, s05-10);
  - ký hiệu “+” và viền đứt trên thẻ chưa được giải thích (s05-04);
  - $8R$ và cận của $R$ chưa được giải thích (s05-05).
- **Đính chính hai ý của nhận xét trước:**
  1. $B_{\text{buf}}$ **đã được định nghĩa** là “bộ đệm đọc” ở s04-09 (“$B_{\text{buf}}$: bộ đệm đọc”), không phải chỉ ở s06-04. Sinh viên đã học mạch 4 nên kể lại được. Chỗ này hạ xuống mức chữ viết tắt (“đệm”).
  2. Lượt đọc $L$ để tính $\delta$ không nằm trong $I$. Điều này **đúng quy ước của mạch 4** (s04-04 ghi “$\delta$: một lượt đọc $L$ trước Map”; $I$ ở s04-09 cũng không tính lượt này), nên không phải lỗi mới của mạch 5. Ý này chỉ nên đưa vào trang Cài đặt: cần lưu $L$ cạnh các khối, hoặc chỉ giữ mảng bậc hay danh sách nút cụt.
- **Phát hiện mới:** dấu “+” trên thẻ ở s05-04 mang **hai nghĩa**.
  - Ở M₁₁ và M₂₂, “A +”, “B +”, “C +” là cặp khởi tạo gộp với một cặp: $0+\tfrac18$, $0+\tfrac1{12}$, $0+\tfrac18$.
  - Ở M₂₁, “D +” là hai cạnh A→D và B→D gộp lại: $\tfrac1{12}+\tfrac18$, không có cặp khởi tạo.
  - Ngay mô tả hình trong `mach.md` cũng chỉ giải nghĩa “+” theo nghĩa thứ nhất. Sinh viên không thể đoán được một quy tắc chung.
- **Cách trình bày lần này:** vòng trước có khoảng 30 đề xuất mà gần như chưa đề xuất nào được làm. Vì vậy tôi xếp lại thành một danh sách ngắn, theo thứ tự “tác dụng lớn, sửa rẻ”. Mỗi mục kèm câu chữ có thể dán thẳng lên trang.

---

## Kể lại như sinh viên

*(Tôi đã học mạch 1–4 và chỉ đọc 12 ảnh trang cùng chữ trên trang.)*

### 1. Ý đồ của phần này

Cuối mạch 4 (s04-10), cách MapReduce có Combine bắt mỗi tác vụ giữ cả $r$ lẫn mảng tổng của mọi trang. Với một tỷ trang, phần này là $16n=1{,}6\cdot10^{10}$ byte, vượt $B_{\max}=4\cdot10^9$. Mạch 5 chia cả trang nguồn lẫn trang đích thành $k$ đoạn, để mỗi tác vụ chỉ giữ $1/k$ điểm và $1/k$ tổng (s05-01). Mạch đi từ cách $k^2$ khối sang cách gom mỗi hàng khối vào một tác vụ, để mỗi trang chỉ gửi một cặp tới Reduce (s05-06), rồi kết thúc bằng bảng so sánh ba cách (s05-10).

→ **Rút ra được**, nhờ nhớ s04-10. Chỗ hụt nhỏ: trang tiêu đề s05-00 không đặt câu hỏi nào, và con số $B_{\max}$ chỉ xuất hiện lại ở s05-05.

### 2. Các phương pháp

**(a) Một vòng theo $k^2$ khối** (s05-01 → s05-05)

- *Ý tưởng:* cắt ma trận liên kết thành lưới $k\times k$. Tác vụ $(a,b)$ chỉ cần điểm của đoạn nguồn $b$ và chỉ cộng tổng cho đoạn đích $a$.
- *Từng bước:*
  1. Làm một lần, trước mọi vòng: tách mỗi bản ghi nguồn của $L$ thành nhiều bản ghi khối, mỗi đoạn đích một bản ghi. Bậc vẫn là bậc toàn đồ thị (câu cuối s05-02, ví dụ s05-03).
  2. Mỗi vòng: đọc $L$ để cộng điểm của các nút cụt, rồi tính phần chung $c$.
  3. Chạy $k^2$ tác vụ Map. Tác vụ $(a,b)$ đọc khối $M_{ab}$ và đoạn $r_b$. Với mỗi cạnh, nó gửi “điểm nguồn chia bậc” tới trang đích. Riêng tác vụ ở khối chéo gửi thêm cặp 0 cho mỗi trang trong đoạn.
  4. Combine cộng các cặp cùng khóa trong một tác vụ. Reduce cộng nốt rồi tính “$\beta$ nhân tổng, cộng $c$”.
- *Vì sao giải được:* mỗi tác vụ chỉ giữ $r_b$ và mảng tổng của $V_a$, mỗi thứ $n/k$ số. Với $k=5$, bộ nhớ là $3{,}3\cdot10^9<4\cdot10^9$ (s05-05).
- *Khác mạch 4:*
  - chia cả phía đích;
  - mỗi đoạn $r_b$ bị đọc $k$ lần;
  - mỗi trang nhận từ 1 tới $k$ cặp (s05-04).
- *Chỗ hụt:*
  - **Vì sao cặp khởi tạo đặt ở khối chéo.** Chú thích “khối chéo: mỗi i một lần” cho kết quả nhưng không cho lý do: mỗi trang nằm trong đúng một khối chéo. **Không rút ra được từ trang chiếu (lec03-s05-02).**
  - **Thẻ “A +”, “D +”, “D” viền đứt nghĩa là gì.** Đối chiếu với bảng thì “+” ở M₁₁ là $0+\tfrac18$, còn ở M₂₁ là $\tfrac1{12}+\tfrac18$. **Không rút ra được từ trang chiếu (lec03-s05-04).**
  - Bước lập khối được minh họa ở s05-03 nhưng không có tên trong mã giả.

**(b) Một vòng theo hàng khối** (s05-06 → s05-09)

- *Ý tưởng:* một tác vụ nhận cả hàng khối $a$. Nó giữ mảng tổng của $V_a$ suốt lúc chạy và lần lượt thay đoạn điểm $r_1,\dots,r_k$, nên cộng xong tổng ngay trong Map.
- *Từng bước:*
  1. Tính $\delta$ và $c$ như cách khối.
  2. Mỗi hàng khối chạy một tác vụ. Tác vụ đặt tổng của mọi trang trong đoạn về 0.
  3. Lần lượt với đoạn nguồn 1 đến $k$: nạp đoạn điểm đó (đè lên đoạn trước), đọc khối tương ứng, và cộng phần mỗi cạnh mang tới vào tổng của trang đích.
  4. Hết hàng, tác vụ tính “$\beta$ nhân tổng cộng $c$” và gửi đúng một cặp cho mỗi trang.
  5. Reduce chỉ ghép các cặp lại.
- *Vì sao giải được:* bộ nhớ vẫn $16n/k$, còn $H=12n=1{,}2\cdot10^{10}$ thay vì có thể tới $6\cdot10^{10}$ (s05-09, s05-10).
- *Vì sao lần này Map được hoàn tất, trái với lời cấm ở s04-07:* rút ra được từ câu cuối s05-07.
- *Vì sao không cần cặp khởi tạo:* suy được nếu đọc kỹ dòng 4 và dòng 8 (“mọi i ∈ Vₐ”). Nhưng trang không nói ra, và dòng 4 cũng không in đậm.
- *Khác $k^2$ khối:*
  - $k$ tác vụ thay vì $k^2$;
  - không còn Combine và cặp khởi tạo;
  - phép hoàn tất dời từ Reduce sang Map.
- *Chỗ hụt:*
  - **Vì sao gom theo hàng chứ không theo cột.** Muốn tự trả lời, sinh viên phải nối lại với “dải dọc: giữ 4 tổng” ở s05-01, mà s05-06 không gợi ý gì. **Không rút ra được từ trang chiếu (lec03-s05-06).**
  - **“5 tác vụ thay 25” chậm hơn bao nhiêu.** Câu “hàng khối nặng nhất 4 cạnh, khối nặng nhất 3” không nói đây là thước đo thời gian Map, và không có số cho một tỷ trang. **Không rút ra được từ trang chiếu (lec03-s05-08, lec03-s05-10).**
  - Ở s05-08, vì $r=u$ nên $r_1$ và $r_2$ đều là $(1/4,1/4)$. Bước “thay r₁” trông như không đổi gì, và hình không ghi rằng $r_2$ là điểm của C và D.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| $z_a=\sum_b M_{ab}r_b$ (s05-01) | Tổng nhận của đoạn đích $a$ bằng phần gửi từ từng đoạn nguồn $b$ cộng lại. Hình: A $=\tfrac18$ (M₁₁, từ B) $+\tfrac14$ (M₁₂, từ C). | Được. Định nghĩa gọi $M_{ab}$ là “cạnh”, còn công thức nhân nó như ma trận; sinh viên phải nhớ $M_0$ từ s02-01. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (s05-05) | (1) đoạn điểm và đoạn tổng, mỗi thứ $n/k$ số 8 byte; (2) bộ đệm đọc. | Được, nhờ s04-09. |
| Chọn $k$: $16n/k+B_{\text{buf}}\le B_{\max}$ (s05-05) | Chọn $k$ nhỏ nhất để vừa máy: $k=4$ cho $4{,}1\cdot10^9$, vượt mức, nên $k=5$. | Một phần. Phép thử $k=4$ phải tự làm. “$k=2$” cho bốn trang không suy ra từ bất đẳng thức, vì đó chỉ là lựa chọn để minh họa. |
| $S_{\text{blocks}}=8R+4m$ (s05-05) | $R$ bản ghi, mỗi bản ghi 8 byte; mỗi cạnh thêm một mã đích 4 byte. Bốn trang: $8\cdot7+4\cdot8=88$. | Một phần. Đoán được 8 = mã 4 + bậc 4, nhưng s04-02 nói $L$ *không* ghi mã nguồn, nên không biết vì sao khối phải ghi. $R=7$ phải tự đếm ở s05-03. Cận $\le8\cdot10^{10}$ cần $R\le kn$. **Không rút ra được từ trang chiếu (lec03-s05-05).** |
| $I=S_{\text{blocks}}+8kn$ (s05-05) | Đọc mọi khối, cộng thêm việc mỗi đoạn $r_b$ bị đọc $k$ lần. | Được, nhờ dòng “Trực quan”. |
| $H=12q$, $q\le\min(kn,n+m)$ (s05-05) | Mỗi cặp 12 byte. Mỗi trang nhận nhiều nhất một cặp từ mỗi khối trong hàng, tức tối đa $k$ cặp. | Được, nhờ dòng cuối s05-04. |
| B: $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$ (s05-04) | Reduce cộng hai cặp từ M₁₁ và M₁₂ rồi hoàn tất. | Được. |
| Bất biến hàng khối (s05-09) | Đọc xong $b$ đoạn thì tổng đã chứa đúng phần từ $b$ đoạn đó; đọc thêm một khối thì thêm đúng phần của đoạn mới. | Được. Bước khởi tạo ($b=0$, tổng bằng 0) phải tự suy. |
| $n+n+m+n=3n+m$, chưa đo $\Delta$ (s05-09) | Lần lượt dòng 1, 4, 7, 8 của mã giả. | **Nay được** (nhờ thay đổi duy nhất của vòng này). Sinh viên vẫn phải tự cộng thêm $n$ để khớp $4n+m$ ở s03-07. |
| Thanh $H$ (s05-10) | Ba mức $1{,}32\cdot10^{11}$; $6\cdot10^{10}$; $1{,}2\cdot10^{10}$. | Thang log gốc $10^{10}$ không được ghi. Thanh hàng khối dài khoảng 1/9 thanh $k^2$ khối, trong khi thực tế chỉ nhỏ hơn 5 lần. **Không rút ra được từ trang chiếu (lec03-s05-10).** |

**Tóm lại:**

- Ý 1 kể lại được.
- Ý 2 hụt ba chỗ: vì sao theo hàng, giá của ít tác vụ, ký hiệu thẻ.
- Ý 3 hụt ở $S_{\text{blocks}}$ và ở thanh thang log.

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất (trang) | Trạng thái |
|---|---|
| “Chưa kể đo $\Delta$; cộng vào thành $4n+m$ như s03-07” (s05-09) | **Một phần.** Đã có “chưa đo $\Delta$”, chưa có vế “$+n=4n+m$, như s03-07”. |
| Bất biến ba dòng; thời gian Map tốt nhất/xấu nhất (s05-09) | Chưa |
| Tiêu đề; $B_{\text{buf}}$; $8R$; $R$; $k\ge4{,}1$; cận $H$; hiện dần (s05-05) | Chưa |
| Ô đối chứng “cột khối”; hiện dần (s05-06) | Chưa |
| Số cho tác vụ nặng nhất; cách gỡ bằng $k$ lớn; tách hàng “một tỷ trang”; thang thanh; hiện dần (s05-10) | Chưa |
| Nghĩa của “4 cạnh / 3” (s05-08) | Chưa |
| Chữ ký có $L$; LẬP-KHỐI; lý do khối chéo (s05-02) | Chưa |
| Đầu ra; tên hàm con; in đậm dòng 4–5; nối câu cuối với s04-07; mũi tên đè tiêu đề (s05-07) | Chưa. Ảnh vẫn cho thấy mũi tên điều hướng đè lên chữ “KHỐI”. |
| Gộp s05-03 với s05-04; thẻ có giá trị và chú giải | Chưa |
| Trang “Cài đặt” | Chưa |
| Nhãn số cạnh ra ngoài lưới; hiện dần (s05-01) | Chưa |
| Câu hỏi dẫn (s05-00); câu (b) chạy hàng khối (s05-11) | Chưa |

---

## Kiểm trình tự (NT-DSFA-14)

Theo đúng chữ của quy tắc, $k^2$ khối là thuật toán chính của mạch nên phải đi đủ vòng. Hàng khối là cải tiến, chỉ cần vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Hiện hàng khối đi gần đủ vòng: có ví dụ và bất biến. Phần dư này đáng giữ, vì mạch 6 (s06-04, s06-05) chốt hàng khối là cách dùng thật. Vì vậy chỗ lệch chủ yếu nằm ở thuật toán chính.

| Bước | $k^2$ khối | Hàng khối | Chỗ lệch |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | kế thừa s01-12, s01-13 | — | Đúng: ứng dụng không nêu lại. |
| Tính chất bài toán | — | — | **Lệch:** thiếu cận dưới “mỗi trang cần ít nhất một cặp tới Reduce, nên $H\ge12n$”. Có cận này thì thấy ngay hàng khối đạt tối ưu về $H$. |
| Ý tưởng | s05-01 | s05-06 | s05-06 thiếu đối chứng “vì sao không theo cột”. |
| Mã giả, hàm con có tên | s05-02 | s05-07 | **Lệch:** thiếu LẬP-KHỐI, dù s05-03 lại chạy tay bước này; chữ ký thiếu $L$; thân Map của hàng khối và Reduce ở dòng 9 không có tên; s05-07 thiếu Đầu ra; dòng 4–5 là chỗ khác cốt lõi mà không in đậm. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03, s05-04 | s05-08 | Đúng vị trí. s05-03 là ví dụ *lập dữ liệu* nên lệch khỏi mã giả. Chưa kiểm được ô bậc “3” trong M₁₁ có lộ ra trước lượt 5 hay không; nên để “?” cho tới lượt 5. |
| Cài đặt | — | — | **Lệch:** không có trang Cài đặt, dù mạch 4 có (s04-07). |
| Đánh giá: bất biến | s05-05, một dòng | s05-09 | Bất biến của hàng khối chưa tách thành khởi tạo, duy trì, kết thúc như s02-08. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất | s05-05 | s05-09 | **Lệch:** $k^2$ khối thiếu số phép toán. Cận $12n\le H\le12kn$ nằm ở s05-04 và s05-10, không ở trang đánh giá. Hàng khối chỉ ghi “hàng khối nặng nhất”, không có tốt nhất ($m/k$ cạnh) hay xấu nhất ($m$ cạnh). Tiêu đề “Tính đúng” ở s05-05 và s05-09 không khớp nội dung, vì phần lớn trang là chi phí. |
| Cải tiến xuất phát lại từ ý tưởng | — | s05-06 → s05-10 | Đúng. |
| Bài tập cuối mạch | s05-11 | — | Chỉ luyện lập khối, không luyện chạy hàng khối. |
| Hiện dần | — | — | s05-01, s05-05, s05-06, s05-09, s05-10 không có lượt bấm nào. |

---

## Đề xuất, xếp theo tác dụng chia công sửa

Các mục 1–4 (★) là nơi sinh viên không tự kể lại được, và cũng là chỗ sửa rẻ nhất.

### 1. lec03-s05-06 ★: vì sao theo hàng (thêm một dòng và một ô nhỏ)

- **Thêm dòng chữ dưới định nghĩa:** “Gom theo cột khối thì giữ được một $r_b$, nhưng phải giữ tổng của mọi đích: đó là dải dọc ‘giữ 4 tổng’ ở s05-01, chỗ đã vỡ ở s04-10.”
- **Thêm ô thứ ba, nhỏ, mờ, có dấu ✗:** tiêu đề “cột khối”.
  - Hộp “tác vụ cột 1” gồm M₁₁ và M₂₁.
  - Ngăn trên ghi “$r_1$: giữ suốt”.
  - Ngăn dưới ghi “tổng A, B, C, D: $8n$”, viền đỏ.
  - Nhãn: “bộ nhớ $8n/k+8n$”.
- **Thêm dòng tính chất bài toán:** “Cận dưới: mỗi trang ít nhất một cặp, $H\ge12n$; hàng khối đạt đúng cận này.”
- **Hiện dần:** (1) $k^2$ khối, 2 cặp tới A; (2) hàng khối, 1 cặp; (3) cột khối ✗; (4) cận dưới.

### 2. lec03-s05-10 và lec03-s05-08 ★: cái giá của ít tác vụ

- **s05-10, hàng “tác vụ nặng nhất”:** ghi thêm số cho trường hợp cạnh chia đều, một tỷ trang, $k=5$:
  - $k^2$ khối: “$m/k^2=4\cdot10^8$ cạnh”;
  - hàng khối: “$m/k=2\cdot10^9$ cạnh”.
- **s05-10, nối dài kết luận:** “Muốn nhiều tác vụ hơn thì tăng $k$: $k=25$ cho 25 tác vụ hàng khối, bộ nhớ $7{,}4\cdot10^8$, $H$ vẫn $12n$; đổi lại $I$ tăng ít nhất $8\cdot20\cdot n=1{,}6\cdot10^{11}$.” Câu này cho thấy số tác vụ là một nút vặn đổi lấy $I$, không phải nhược điểm cố định của hàng khối.
- **s05-10, tách hàng “một tỷ trang”** thành hai hàng:
  - “vừa $B_{\max}$?”: ✗ / ✓ / ✓;
  - “$H$”: $\le1{,}32\cdot10^{11}$ / $\le6\cdot10^{10}$ / $1{,}2\cdot10^{10}$.
- **s05-10, hình thanh:** vẽ thang tuyến tính, đơn vị $10^{10}$ byte, với ba thanh dài 13,2 / 6 / 1,2. Nếu giữ thang log thì phải ghi vạch $10^{10}$ và $10^{11}$. Chú giải gạch chéo đổi thành “$B_{\text{task}}>B_{\max}$”, để không ai hiểu rằng thanh bị loại vì $H$.
- **s05-08, đổi câu cuối** thành: “Thời gian Map theo số cạnh: tác vụ chậm nhất có 4 cạnh (M₁₁ + M₁₂) với hàng khối, 3 cạnh (M₂₁) với $k^2$ khối.”

### 3. lec03-s05-04 ★: thẻ ghi giá trị, bỏ dấu “+”

- **Ghi giá trị lên từng thẻ, bỏ dấu “+”:**

  | Khối | Thẻ 1 | Thẻ 2 |
  |---|---|---|
  | M₁₁ | A $0+\tfrac18$ | B $0+\tfrac1{12}$ |
  | M₁₂ | A $\tfrac14$ | B $\tfrac18$ |
  | M₂₁ | C $\tfrac1{12}$ | D $\tfrac1{12}+\tfrac18$ |
  | M₂₂ | C $0+\tfrac18$ | D $0$, viền đứt |

  Số $0$ đứng đầu (màu xám) là cặp khởi tạo đã được Combine gộp vào.
- **Chú giải một dòng dưới hình:** “0 xám: cặp khởi tạo của khối chéo · viền đứt: chỉ có cặp khởi tạo”.
- **Bỏ bảng “Gửi sau Combine”**, vì thẻ đã mang đủ thông tin. Chỗ trống dùng cho việc gộp với s05-03 (mục 8).

### 4. lec03-s05-05 ★: giải nghĩa con số

- **Tiêu đề:** “Tính đúng và chi phí: một vòng theo khối”.
- **Chú thích (2):** “bộ đệm đọc khối (s04-09), giả sử $10^8$”.
- **Thêm dòng nhỏ dưới hàng $S_{\text{blocks}}$:** “8 = mã nguồn 4 + bậc 4: khối không chứa đủ mọi nguồn nên phải ghi mã (khác $L$, s04-02) · mỗi nguồn nhiều nhất $k$ bản ghi, nên $R\le\min(kn,m)$ · bốn trang $R=2+2+2+1=7$.”
- **Hàng chọn $k$:**
  - cột tỷ trang: “$k\ge16n/(B_{\max}-B_{\text{buf}})\approx4{,}1\Rightarrow k=5$”;
  - cột bốn trang: “$k=2$ để minh họa”.
- **Hàng $H$:** ghi “$12n\le H\le12kn$”, kèm “tốt nhất: mọi cạnh trong khối chéo · xấu nhất: mỗi trang có liên kết vào từ đủ $k$ đoạn”.
- **Chỗ trống:** trang đã chật sát chân trang. Có thể bỏ công thức $B_{\text{task}}$ đứng riêng, vì hàng “chọn $k$” đã chứa nó, và chuyển hai chú thích (1), (2) xuống dưới bảng.
- **Hiện dần** bảng theo hàng: $k$ → $S$ → $I$ → $H$.

### 5. lec03-s05-07: mã giả hàng khối

- **In đậm dòng 4 và dòng 5.** Đây mới là chỗ khác cốt lõi: tổng đặt 0 trong tác vụ thay cho cặp khởi tạo, và vòng $b$ thay cho $k$ tác vụ riêng.
- **Thêm câu:** “Dòng 8 phát cho mọi $i\in V_a$, kể cả trang không có liên kết vào, nên không cần cặp khởi tạo.”
- **Gộp hai dòng đầu vào và đầu ra** thành “Đầu vào, đầu ra: như một vòng theo khối”.
- **Chữ ký:** `MỘT-VÒNG-THEO-HÀNG-KHỐI(L, các khối, r, β)`. Sửa tương tự ở s05-02.
- **Đặt tên thân Map** là `MAP-HÀNG-KHỐI(a, Ma1..Mak, r1..rk)`. Dòng 9 đổi thành `Reduce: GHÉP-VÉC-TƠ`.
- **Nối dài câu cuối:** “…; một khối $M_{ab}$ chỉ có phần từ $V_b$, nên cách khối phải chờ Reduce, như lời cấm áp $\phi$ trong Combine ở s04-07.”
- **Dời tiêu đề xuống** để mũi tên điều hướng không đè lên chữ “KHỐI”.

### 6. lec03-s05-02: mã giả $k^2$ khối

- **Chú thích dòng 1 của MAP-KHỐI** đổi thành: “mỗi trang nằm trong đúng một khối chéo, nên nhận đúng một cặp $(i,0)$”.
- **Thay câu chữ cuối trang bằng hàm con LẬP-KHỐI**, đặt vào ô trống dưới MAP-KHỐI:
  ```
  LẬP-KHỐI(L, V₁..Vₖ)            ▷ một lần, trước mọi vòng
  1 mỗi bản ghi (j, dⱼ, đích) của L, j ∈ V_b:
  2   mỗi a có đích ∩ Vₐ ≠ ∅: ghi (j, dⱼ, đích ∩ Vₐ) vào M_ab
  ```
- **Dòng chú thích nhỏ dưới hàm:** “nút cụt không có bản ghi trong khối nào; $\delta$ vẫn đọc $L$ (hoặc mảng bậc)”.

### 7. lec03-s05-09: đánh giá hàng khối

- **Hàng “phép toán”:** “$3n+m$, cộng $n$ đo $\Delta$ thành $4n+m$, như s03-07.”
- **Bất biến thành ba dòng,** như s02-08:
  - khởi tạo: $b=0$, $z_i=0$;
  - duy trì: đọc $M_{ab}$ thì cộng mỗi cạnh từ $V_b$ đúng một lần;
  - kết thúc: $b=k$, $z_i=(M_0r)_i$, nên được áp $\beta z_i+c$.
- **Hàng “thời gian Map”** tách thành hai:
  - tốt nhất: cạnh chia đều, $m/k$;
  - xấu nhất: mọi cạnh đổ vào một đoạn đích, $m$.
- **Tiêu đề:** “Tính đúng và chi phí: một vòng theo hàng khối”.

### 8. Gộp lec03-s05-03 với lec03-s05-04, thêm trang Cài đặt

- **Trang gộp “Ví dụ: một vòng theo $k^2$ khối trên bốn trang”:**
  - **Trái:** lưới 2×2 bản ghi khối như s05-03 hiện nay, chữ nhỏ lại. Ô bậc của A trong M₁₁ ghi “?”.
  - **Giữa:** thẻ có giá trị như mục 3.
  - **Phải:** bốn hộp Reduce.
  - **Lượt bấm:**
    1. câu hỏi về bậc;
    2. lời giải “3: bậc toàn đồ thị; ghi 1 thì A gửi B $\tfrac14$ thay vì $\tfrac1{12}$”;
    3. đến 6. lần lượt từng khối sáng lên và phát thẻ;
    7. Reduce và phép tính của B;
    8. “8 cặp $=kn$ nhiều nhất; ít nhất $n$”.
- **Trang mới “Cài đặt: chia khối và hàng khối”**, đặt sau s05-08, trước s05-09. Bảng *Điểm | Lưu ý, kèm số*:
  1. **Bậc toàn đồ thị.** Ghi bậc 1 thì A gửi B $\tfrac14$ thay vì $\tfrac1{12}$.
  2. **Nút cụt không có bản ghi khối.** Giữ mảng bậc hoặc danh sách nút cụt để tính $\delta$. Với biến thể C cụt, thiếu danh sách này thì $c=\tfrac1{20}$ thay vì $\tfrac1{10}$ (cùng con số với s04-07).
  3. **Lưu $M_{a1},\dots,M_{ak}$ liền nhau** để tác vụ hàng đọc tuần tự; $r$ ghi thành $k$ tệp đoạn.
  4. **Chỉ số trong đoạn.** Mảng tổng có $n/k$ ô; ô của trang $i$ là $i$ trừ vị trí đầu đoạn.
  5. **Chọn $k$ nhỏ nhất vừa $B_{\max}$, rồi cân tải.** Chia đoạn theo số cạnh vào thì thời gian Map đều hơn.

### 9. lec03-s05-08: ghi rõ đoạn điểm

- Ghi “$r_1=(r_{\mathrm A},r_{\mathrm B})$” và “$r_2=(r_{\mathrm C},r_{\mathrm D})$”, cả trong bảng lẫn trong hộp bộ nhớ.
- Lý do: vì $r=u$, nếu không có tên trang thì việc “thay r₁” trông như không đổi gì.

### 10. lec03-s05-01, lec03-s05-00, lec03-s05-11

- **s05-01:**
  - Đưa nhãn số cạnh ra ngoài lưới, ví dụ “M₁₁ · 2 cạnh” ở góc ngoài. Hiện nhãn nằm trong ô trống nên dễ bị đọc thành giá trị của ô, và ngay trang s05-03 số “2” trong ô viền lại mang nghĩa *bậc*.
  - Chú giải dải dọc thêm “= cách s04-10”.
  - Hiện dần: lưới → dải dọc → khối M₂₁ → phép cộng $\tfrac18+\tfrac14$.
- **s05-00:** thêm câu hỏi dẫn: “Chia thế nào để mỗi tác vụ giữ $1/k$ điểm **và** $1/k$ tổng, và trả giá ở đâu: $I$, $H$ hay số tác vụ?”
- **s05-11, thêm câu (b):** “Chạy tác vụ hàng 1 với $r=u$, $\beta=\tfrac45$; $\delta$ lấy từ đâu?”
  - Đáp án: M₁₂ chỉ còn bản ghi (D, 2, [B]); $\delta=\tfrac14$, $c=\tfrac1{10}$.
  - $F_{\mathrm A}=\tfrac45\cdot\tfrac18+\tfrac1{10}=\tfrac15$; $F_{\mathrm B}=\tfrac45\cdot\tfrac5{24}+\tfrac1{10}=\tfrac4{15}$.
  - Hai giá trị khớp s03-06, nên sinh viên tự kiểm được đáp án.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng hiện có 13 + 13 + 14 + 12 + 12 + 8 = 72 trang, đúng bằng trần (mạch 7 là bài tập trên lớp). Đề xuất duy nhất làm thay đổi số trang là:

| Thay đổi | Trang |
|---|---|
| Gộp s05-03 với s05-04 thành một trang chạy tay | −1 |
| Thêm trang Cài đặt sau s05-08 | +1 |

Mạch giữ 12 trang, toàn bài giữ 72. Mọi đề xuất khác đều là sửa ngay trên trang hiện có.

---

## Chấm điểm

Bản này chỉ thêm “chưa đo $\Delta$” ở s05-09. Thay đổi đó lấp được một ô của ý 3, nhưng các chỗ hụt của ý 2 vẫn còn nguyên: vì sao theo hàng, giá của ít tác vụ, ký hiệu thẻ. Ý 3 cũng còn hụt ở $S_{\text{blocks}}$ và thanh thang log. Vì vậy ba tiêu chí có điều kiện vẫn dưới 9. Trực quan hóa không đổi: không có hình hay lượt bấm mới, và dấu “+” hai nghĩa vẫn còn.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
