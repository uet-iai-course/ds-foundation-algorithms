# Nhận xét của Claude CLI (thay Codex): mạch 5 "Chia khối và gộp theo hàng khối", Bài 03 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-03-pagerank-mo-hinh-va-tinh-toan.html` tại `d2561ad` cộng thay đổi chưa commit; 12 trang (lec03-s05-00, lec03-s05-01, lec03-s05-02, lec03-s05-03, lec03-s05-04, lec03-s05-05, lec03-s05-06, lec03-s05-07, lec03-s05-08, lec03-s05-09, lec03-s05-10, lec03-s05-11).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach5-2026-12-24-vong3.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sửa vòng 4, mạch 5 "Chia khối và gộp theo hàng khối" (lec03-s05-00 → lec03-s05-11)

## Tóm tắt

- **Bản này sửa nhiều hơn hẳn vòng trước.** Trong 10 nhóm đề xuất, 7 nhóm đã được làm toàn bộ hoặc một phần. Ba trong bốn chỗ ★ đã gỡ được:
  - Thẻ ở s05-04 nay ghi giá trị, bỏ dấu "+" hai nghĩa.
  - s05-06 có thêm dòng "gom theo cột: 8n tổng".
  - Thanh ở s05-10 vẽ theo thang tuyến tính, có chú giải "$B_{\text{task}}>B_{\max}$".
  - Ngoài ra, bất biến ở s05-09 đã tách ba dòng và có "$4n+m$". Chú thích khối chéo ở s05-02 đã có lý do. Bảng ở s05-08 đã ghi rõ $r_1=(r_{\mathrm A},r_{\mathrm B})$, $r_2=(r_{\mathrm C},r_{\mathrm D})$.
- **Những gì chưa đụng tới:**
  - s05-05: vẫn nguyên như cũ, gồm tiêu đề, ngưỡng $k\ge4{,}1$, cận của $H$ và hiện dần.
  - Mã giả: thiếu LẬP-KHỐI; chữ ký thiếu $L$; s05-07 thiếu Đầu ra và tên hàm cho thân Map.
  - Không có trang Cài đặt.
  - Thời gian Map chưa có tốt nhất và xấu nhất.
  - Câu hỏi dẫn ở s05-00 và câu (b) ở s05-11 chưa có.
  - Mũi tên điều hướng vẫn đè lên tiêu đề s05-07.
- **Một chỗ ★ còn hụt:** trang nói "đổi lại 5 tác vụ thay 25" nhưng không nói gỡ thế nào (tăng $k$) và gỡ thì phải trả gì ($I$ tăng). Sinh viên rời mạch với ấn tượng hàng khối chậm hơn mà không có lối ra.
- **Lỗi bố cục mới:** ở s05-02, chú thích dòng 1 của MAP-KHỐI quá dài nên bị xuống dòng. Chữ "khối chéo" rơi về đầu dòng sau, trông như một dòng mã không đánh số.

---

## Kể lại như sinh viên

*(Tôi đã học mạch 1–4. Tôi chỉ đọc 12 ảnh trang và chữ trên trang.)*

### 1. Ý đồ của phần này

Cuối mạch 4 (s04-10), mỗi tác vụ MapReduce có Combine phải giữ cả $r$ lẫn mảng tổng của mọi trang. Với một tỷ trang, phần này cần $16n=1{,}6\cdot10^{10}$ byte, vượt $B_{\max}=4\cdot10^9$. Mạch 5 chia cả trang nguồn lẫn trang đích thành $k$ đoạn, để mỗi tác vụ chỉ giữ $1/k$ điểm và $1/k$ tổng (s05-01). Mạch đi từ cách $k^2$ khối (mỗi trang tới $k$ cặp vào Reduce) sang cách gom mỗi hàng khối vào một tác vụ (mỗi trang một cặp), rồi so sánh ba cách ở s05-10.

→ **Rút ra được**, nhưng phải nhớ s04-10. s05-00 không đặt câu hỏi nào. s05-01 viết "bộ nhớ chia $k$" mà không nhắc con số $1{,}6\cdot10^{10}>4\cdot10^9$. $B_{\max}$ chỉ xuất hiện lại ở s05-05.

### 2. Các phương pháp

**(a) Một vòng theo $k^2$ khối** (s05-01 → s05-05)

- *Ý tưởng:* cắt ma trận liên kết thành lưới $k\times k$. Tác vụ $(a,b)$ chỉ cần điểm của đoạn nguồn $b$ và chỉ cộng tổng cho đoạn đích $a$.
- *Từng bước:*
  1. Làm một lần, trước mọi vòng: tách bản ghi của mỗi nguồn trong $L$ theo đoạn đích. Bậc ghi vào vẫn là bậc toàn đồ thị (s05-03).
  2. Mỗi vòng: đọc $L$ để cộng điểm của các nút cụt (các nút này không có bản ghi trong khối), rồi tính phần chung $c$.
  3. Chạy $k^2$ tác vụ Map. Tác vụ $(a,b)$ đọc khối $M_{ab}$ và đoạn $r_b$, rồi với mỗi cạnh gửi "điểm nguồn chia bậc" tới trang đích. Riêng tác vụ khối chéo gửi thêm cặp 0 cho mỗi trang trong đoạn, vì mỗi trang nằm trong đúng một khối chéo.
  4. Combine cộng các cặp cùng khóa trong một tác vụ. Reduce cộng nốt rồi tính "$\beta$ nhân tổng, cộng $c$".
- *Vì sao giải được:* mỗi tác vụ chỉ giữ $n/k$ điểm và $n/k$ tổng. Với $k=5$, bộ nhớ là $3{,}3\cdot10^9<4\cdot10^9$ (s05-05).
- *Khác mạch 4:*
  - chia cả phía đích;
  - mỗi đoạn $r_b$ bị đọc $k$ lần;
  - mỗi trang nhận từ 1 tới $k$ cặp (s05-04).
- *Chỗ hụt:*
  - Bước lập khối chỉ có ở ví dụ (s05-03), không có trong mã giả.
  - Thẻ ở s05-04 không còn hiện số 0 của cặp khởi tạo ở M₁₁ ("A 1/8"). Phải đọc bảng bên trái mới thấy "$0+\tfrac18$". Riêng viền đứt của "D 0" thì hiểu được nhờ quy ước ở s04-03.

**(b) Một vòng theo hàng khối** (s05-06 → s05-09)

- *Ý tưởng:* một tác vụ nhận cả hàng khối $a$. Nó giữ tổng của $V_a$ suốt lúc chạy và lần lượt thay các đoạn điểm $r_1,\dots,r_k$, nên cộng xong tổng ngay trong Map.
- *Từng bước:*
  1. Tính tổng nút cụt và phần chung như cách khối.
  2. Mỗi hàng khối chạy một tác vụ. Tác vụ đặt tổng của mọi trang trong đoạn về 0.
  3. Lần lượt với từng đoạn nguồn: nạp đoạn điểm đó (đè lên đoạn trước), đọc khối tương ứng, và cộng phần mỗi cạnh mang tới vào tổng của trang đích.
  4. Hết hàng, mọi nguồn đã được tính, nên tác vụ áp luôn "$\beta$ nhân tổng cộng $c$" và gửi đúng một cặp cho mỗi trang.
  5. Reduce chỉ ghép các cặp lại.
- *Vì sao giải được:* bộ nhớ vẫn $16n/k$. Đầu vào Reduce chỉ còn $12n=1{,}2\cdot10^{10}$ byte, thay vì có thể tới $6\cdot10^{10}$ (s05-10).
- *Vì sao gom theo hàng mà không theo cột:* nay **rút ra được, nhưng yếu**. Dòng xám "gom theo cột: 8n tổng" đặt ngay dưới hộp tác vụ hàng (s05-06), nên dễ bị đọc thành thuộc tính của tác vụ hàng. "8n tổng" cũng lẫn đơn vị: thực ra là $n$ tổng, tức $8n$ byte. Sinh viên phải tự nối với kết luận "$8n>B_{\max}$" ở s04-10.
- *Vì sao không cần cặp khởi tạo:* suy được từ dòng 4 (in đậm) và dòng 8 "mọi $i\in V_a$". Trang không nói thẳng điều này.
- *Khác $k^2$ khối:*
  - $k$ tác vụ thay vì $k^2$;
  - không có Combine và cặp khởi tạo;
  - bước hoàn tất chuyển từ Reduce sang Map;
  - tác vụ nặng nhất xử lý $m/k$ cạnh thay vì $m/k^2$ (s05-10).
- *Chỗ hụt:*
  - **Muốn nhiều hơn 5 tác vụ thì làm gì, và phải trả gì.** Kết luận chỉ ghi "đổi lại 5 tác vụ thay 25". **Không rút ra được từ trang chiếu (lec03-s05-10).** Điều này chỉ được nói ở mạch 6 (s06-04: "tăng $k$ … $I$ tăng").
  - Câu "thời gian Map: hàng nặng nhất 4 cạnh, khối 3" (s05-08) đọc được. Nhưng "khối 3" dễ hiểu nhầm thành "khối số 3"; trang không nói đó là M₂₁ với 3 cạnh.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Rút ra được? |
|---|---|---|
| $z_a=\sum_b M_{ab}r_b$ (s05-01) | Tổng nhận của đoạn đích $a$ là phần gửi từ từng đoạn nguồn cộng lại. Hình: A $=\tfrac18$ (từ M₁₁) $+\tfrac14$ (từ M₁₂). | Được. |
| Nhãn "M₁₁: 2", "M₂₁: 3" (s05-01) | Số cạnh trong khối. | Một phần. Nhãn nằm trong ô trống của lưới nên trông như giá trị của ô. Sang s05-03, số "3" đóng khung lại là *bậc*, và M₂₁ có 2 bản ghi chứ không phải 3. Cùng một chỗ, ba con số mang ba nghĩa. |
| $B_{\text{task}}=16n/k+B_{\text{buf}}$ (s05-05) | (1) đoạn điểm và đoạn tổng, mỗi thứ $n/k$ số 8 byte; (2) bộ đệm đọc (s04-09). | Được. |
| Chọn $k$ (s05-05) | Chọn $k$ nhỏ nhất thỏa bất đẳng thức. | Một phần. Muốn biết vì sao là 5 mà không phải 4 thì phải tự tính $16\cdot10^9/4+10^8=4{,}1\cdot10^9>4\cdot10^9$. Ở cột bốn trang, "$k=2$" không suy ra từ bất đẳng thức mà là chọn để minh họa, và trang không nói vậy. |
| $S_{\text{blocks}}=8R+4m$, $R\le kn$ (s05-05) | Mỗi bản ghi khối gồm mã và bậc, tổng 8 byte; mỗi cạnh thêm một mã đích 4 byte. Mỗi nguồn có nhiều nhất $k$ bản ghi. Bốn trang: $R=7$, $S=88$. | Được, nhờ "(mã, bậc)" và lưới s05-03. Trang không nói vì sao khối phải ghi mã nguồn trong khi $L$ thì không (s04-02); chỗ này nhỏ. |
| $I=S_{\text{blocks}}+8kn$ (s05-05) | Đọc hết các khối, cộng thêm việc mỗi $r_b$ bị đọc $k$ lần. | Được. |
| $H=12q$, $q\le\min(kn,n+m)$ (s05-05) | Mỗi trang nhận nhiều nhất một cặp từ mỗi khối trong hàng. | Được, nhờ dòng cuối s05-04. |
| B: $\tfrac45\cdot\tfrac5{24}+\tfrac1{20}=\tfrac{13}{60}$ (s05-04) | Reduce cộng hai thẻ của B rồi hoàn tất. | Được. |
| Bất biến hàng khối (s05-09) | Gồm khởi tạo, duy trì, kết thúc. | **Nay được**, nhờ ba gạch đầu dòng. |
| $n+n+m+n=3n+m$; đo $\Delta$: $4n+m$ (s05-09) | Lần lượt dòng 1, 4, 7, 8. Thêm $n$ cho đo $\Delta$ thì khớp $4n+m$ của s03-07. | **Nay được.** Các số 1, 4, 7, 8 dưới dấu ngoặc không ghi "dòng", nên phải tự đối chiếu với s05-07. |
| Tác vụ nặng nhất $m/k^2$ và $m/k$ (s05-10) | Khi cạnh chia đều, mỗi tác vụ hàng làm gấp $k$ lần việc. | Được. Chưa có số cho một tỷ trang. |
| Thanh $H$ (s05-10) | $1{,}32\cdot10^{11}$; $6\cdot10^{10}$; $1{,}2\cdot10^{10}$ trên thang tuyến tính. Thanh gạch chéo là vì $B_{\text{task}}>B_{\max}$. | **Nay được.** Độ dài thanh khớp tỷ lệ (khoảng 0,45 và 0,09). |

**Tóm lại:**

- Ý 1 kể lại được.
- Ý 2 còn một chỗ không rút ra được (s05-10: lối ra khi muốn nhiều tác vụ hơn) và hai chỗ yếu (s05-06: lý do hàng hay cột; s05-08: "khối 3").
- Ý 3 gần đầy đủ. Còn hụt ở nhãn số trong lưới s05-01 và ngưỡng $k$ ở s05-05.

---

## Đề xuất lần trước đã thực hiện đến đâu

| Đề xuất (trang) | Trạng thái | Nhận xét |
|---|---|---|
| 1. Vì sao theo hàng: dòng chữ, ô "cột khối" ✗, cận dưới $H\ge12n$, hiện dần (s05-06) | **Một phần** | Chỉ có dòng xám "gom theo cột: 8n tổng". Chưa có ô đối chứng, chưa có cận dưới, chưa có lượt bấm. Dòng xám đặt sai chỗ và lẫn đơn vị (xem mục A bên dưới). |
| 2. Giá của ít tác vụ (s05-10, s05-08) | **Phần lớn** | Đã có thang tuyến tính, chú giải $B_{\text{task}}>B_{\max}$, "đều: $m/k^2$ / $m/k$", và "thời gian Map:" ở s05-08. Chưa có: số cho một tỷ trang, cách gỡ bằng $k$ lớn, tách hàng "một tỷ trang", hiện dần. |
| 3. Thẻ ghi giá trị, bỏ "+" (s05-04) | **Làm tốt** | Thẻ đã có giá trị, viền đứt "D 0" khớp quy ước s04-03. Chưa có chú giải một dòng. Số 0 của cặp khởi tạo ở M₁₁, M₂₂ chỉ còn trong bảng. |
| 4. Giải nghĩa con số (s05-05) | **Chưa** | Tiêu đề, chú thích (2), ngưỡng 4,1, cận $12n\le H\le12kn$, hiện dần: đều như cũ. |
| 5. Mã giả hàng khối (s05-07) | **Một phần** | Dòng 4–5 đã in đậm. Chưa có Đầu ra, $L$ trong chữ ký, tên thân Map, câu nối với s04-07. Mũi tên điều hướng vẫn đè lên "KHỐI". |
| 6. Mã giả $k^2$ khối (s05-02) | **Một phần** | Đã có lý do khối chéo và câu "$L$ còn cần cho $\delta$". Chưa có LẬP-KHỐI; chữ ký thiếu $L$, dù Đầu vào có $L$. Chú thích bị xuống dòng. |
| 7. Đánh giá hàng khối (s05-09) | **Phần lớn** | Bất biến ba dòng và $4n+m$: tốt. Chưa có thời gian Map tốt nhất, xấu nhất; tiêu đề vẫn là "Tính đúng". |
| 8. Gộp s05-03 với s05-04; trang Cài đặt | **Chưa** | |
| 9. Ghi rõ đoạn điểm (s05-08) | **Phần lớn** | Bảng đã có. Hộp bộ nhớ vẫn ghi "r₂ = (1/4, 1/4)", không có tên trang. |
| 10. s05-01 nhãn ngoài lưới, hiện dần; s05-00 câu hỏi; s05-11 câu (b) | **Chưa** | Nhãn đã chuyển sang chữ nghiêng màu xám nhưng vẫn nằm trong ô. |

---

## Kiểm trình tự (NT-DSFA-14)

$k^2$ khối là thuật toán chính nên phải đi đủ vòng. Hàng khối là cải tiến; nó đang đi gần đủ vòng, và nên giữ như vậy vì mạch 6 (s06-04, s06-05) chốt hàng khối là cách dùng thật.

| Bước | $k^2$ khối | Hàng khối | Chỗ lệch còn lại |
|---|---|---|---|
| Bài toán, ví dụ, ứng dụng | kế thừa s01, s04-10 | — | Đúng: ứng dụng không nêu lại. s05-00 và s05-01 không nhắc lại con số của bài toán ($16n>B_{\max}$). |
| Tính chất bài toán | $z_a=\sum_bM_{ab}r_b$ (s05-01) | — | **Lệch:** thiếu cận dưới "mỗi trang ít nhất một cặp, nên $H\ge12n$". Có cận này thì hàng khối được thấy là tối ưu về $H$. |
| Ý tưởng | s05-01 | s05-06 | Đối chứng "theo cột" mới có một dòng xám. |
| Mã giả, hàm con có tên, gọi lại | s05-02 | s05-07 | **Lệch:** thiếu LẬP-KHỐI, dù s05-03 chạy tay đúng bước này; chữ ký thiếu $L$; thân Map hàng khối không có tên (s05-02 thì có MAP-KHỐI); s05-07 thiếu Đầu ra. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s05-03, s05-04 | s05-08 | Đúng vị trí. s05-03 là ví dụ cho bước *lập khối*, không có trong mã giả. Ở s05-03, lời giải hiện ở lượt 5. Nếu ô bậc "3" của A trong M₁₁ hiện cùng khối ở lượt 1 thì đáp án lộ trước câu hỏi; nên để "?" cho tới lượt 5. |
| Cài đặt | — | — | **Lệch:** không có trang Cài đặt (mạch 4 có s04-07). Các ý cài đặt đang rải ở s05-02 (cần $L$ cho $\delta$) và s05-03 (bậc toàn cục). |
| Đánh giá: bất biến | s05-05, một dòng quy về s04-08 | s05-09, ba dòng | Đủ. |
| Đánh giá: thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình | s05-05 | s05-09 | **Lệch:** $k^2$ khối không có số phép toán. Cận $12n\le H\le12kn$ không nằm ở trang đánh giá s05-05 mà ở s05-04 và s05-10. Thời gian Map của cả hai cách chỉ có trường hợp "đều" (tốt nhất); thiếu xấu nhất ($m$ cạnh, khi mọi cạnh đổ về một đoạn đích hoặc một khối). Tiêu đề "Tính đúng" không khớp nội dung, vì phần lớn trang là chi phí. |
| Cải tiến xuất phát lại từ ý tưởng | — | s05-06 → s05-10 | Đúng. |
| Bài tập cuối mạch | s05-11 | — | Chỉ luyện lập khối, không luyện chạy hàng khối. |
| Hiện dần | — | — | s05-01, s05-05, s05-06, s05-09, s05-10 vẫn không có lượt bấm nào. |

---

## Đề xuất còn lại, xếp theo tác dụng chia công sửa

### A. lec03-s05-06 ★: làm rõ đối chứng "theo cột"

Dòng xám hiện tại đúng hướng nhưng đặt sai chỗ.

- **Thay dòng xám bằng một ô thứ ba, nhỏ, có dấu ✗**, đặt bên phải hoặc dưới hai ô hiện có:
  - tiêu đề "cột khối";
  - hộp "tác vụ cột 1 (M₁₁, M₂₁)";
  - ngăn trên "$r_1$: giữ suốt";
  - ngăn dưới viền đỏ "tổng A, B, C, D: $n$ tổng = $8n$ byte";
  - nhãn "$8n>B_{\max}$, như s04-10".
- **Nếu không đủ chỗ,** ít nhất sửa câu chữ thành "gom theo cột: giữ tổng mọi đích, $8n$ byte $>B_{\max}$ (s04-10) ✗" và đặt dưới đường kẻ giữa hai ô, không dưới hộp hàng khối.
- **Thêm dòng tính chất bài toán dưới hai định nghĩa:** "Cận dưới: mỗi trang ít nhất một cặp tới Reduce, $H\ge12n$; hàng khối đạt cận này."
- **Hiện dần:** (1) $k^2$ khối, 2 cặp tới A; (2) hàng khối, 1 cặp; (3) cột khối ✗; (4) cận dưới.

### B. lec03-s05-10 ★: cho sinh viên lối ra khi muốn nhiều tác vụ hơn

- **Nối dài kết luận:** "…đổi lại 5 tác vụ thay 25. Muốn nhiều tác vụ hơn thì tăng $k$. Ví dụ $k=25$: 25 tác vụ, bộ nhớ $7{,}4\cdot10^8$ byte, $H$ vẫn $12n$; đổi lại $I$ tăng thêm $8\cdot20\cdot n=1{,}6\cdot10^{11}$ byte."
- **Hàng "tác vụ nặng nhất":** thêm số cho một tỷ trang, $k=5$: "$4\cdot10^8$ cạnh" và "$2\cdot10^9$ cạnh".
- **Tách hàng "một tỷ trang"** thành hai hàng, "vừa $B_{\max}$?" (✗ / ✓ / ✓) và "$H$", để hai loại tiêu chí không lẫn vào nhau.
- **Hiện dần theo cột:** MapReduce → $k^2$ khối → hàng khối → thanh → kết luận.

### C. lec03-s05-05: trang chưa đổi qua hai vòng

- **Tiêu đề:** "Tính đúng và chi phí: một vòng theo khối" (sửa giống vậy ở s05-09).
- **Hàng chọn $k$:**
  - cột tỷ trang: "$k\ge16n/(B_{\max}-B_{\text{buf}})\approx4{,}1\Rightarrow k=5$: $3{,}3\cdot10^9$";
  - cột bốn trang: "$k=2$ (minh họa)".
- **Hàng $H$:** ghi "$12n\le H\le12kn$", kèm "tốt nhất: mọi cạnh trong khối chéo · xấu nhất: mỗi trang có liên kết vào từ đủ $k$ đoạn".
- **Thêm hàng "phép toán":** "$3n+m$, như hàng khối: cặp khởi tạo thay đặt 0; Combine và Reduce cộng $m$ lần". Hàng này cho thấy hai cách khác nhau ở *byte*, không ở *phép toán*. Câu này cũng nên vào kết luận của s05-10.
- **Chỗ trống:** trang đang chạm chân trang. Bỏ công thức $B_{\text{task}}$ đứng riêng, vì hàng "chọn $k$" đã chứa nó, rồi chuyển chú thích (1), (2) thành một dòng dưới tiêu đề bảng.
- **Hiện dần:** dòng tính đúng → $k$ → $S$ → $I$ → $H$ → phép toán.

### D. lec03-s05-02 và lec03-s05-07: mã giả

- **s05-02, chú thích MAP-KHỐI dòng 1:** rút gọn thành "▷ i ở đúng một khối chéo" để không xuống dòng.
- **s05-02, thêm hàm con LẬP-KHỐI** vào ô trống dưới MAP-KHỐI, thay câu "Khối lập một lần từ $L$":
  ```
  LẬP-KHỐI(L, V₁..Vₖ)          ▷ một lần, trước mọi vòng
  1 mỗi bản ghi (j, dⱼ, đích) của L, j ∈ V_b:
  2   mỗi a có đích ∩ Vₐ ≠ ∅: ghi (j, dⱼ, đích ∩ Vₐ) vào M_ab
  ```
  Giữ câu "$L$ còn cần cho $\delta$…" làm chú thích ngay dưới hàm.
- **Chữ ký cả hai trang:** thêm $L$, ví dụ `MỘT-VÒNG-THEO-KHỐI(L, khối, r, β)`, cho khớp với Đầu vào và dòng 1.
- **s05-07:**
  - Viết "Đầu vào, đầu ra: như một vòng theo khối".
  - Tách dòng 4–8 thành `MAP-HÀNG-KHỐI(a, Mₐ₁..Mₐₖ, r)`; dòng 3 thành "mỗi hàng khối a: MAP-HÀNG-KHỐI(…)". Như vậy đúng quy tắc "hàm con có tên, gọi lại" và đối xứng với MAP-KHỐI.
  - Thêm chú thích cuối dòng 8: "▷ mọi i, kể cả trang không liên kết vào: không cần cặp (i, 0)".
  - Nối dài câu cuối: "…; một khối $M_{ab}$ chỉ có phần từ $V_b$, nên cách khối phải hoàn tất ở Reduce (s04-07)."
  - Dời tiêu đề xuống hoặc thu nhỏ để mũi tên điều hướng không đè lên "KHỐI".

### E. lec03-s05-09: thời gian Map tốt nhất và xấu nhất

- Hàng "thời gian Map" tách hai:
  - tốt nhất: cạnh chia đều, $m/k$;
  - xấu nhất: mọi cạnh đổ vào một đoạn đích, $m$, khi đó không còn song song.
- Dưới dấu ngoặc ghi "dòng 1, 4, 7, 8" thay vì chỉ "1, 4, 7, 8".

### F. lec03-s05-08 và lec03-s05-04: chỉnh chữ nhỏ

- **s05-08:**
  - Đổi câu cuối thành "thời gian Map theo số cạnh: mỗi tác vụ hàng 4 cạnh (M₁₁+M₁₂; M₂₁+M₂₂), khối nặng nhất M₂₁ 3 cạnh".
  - Hộp bộ nhớ ghi "r₂ = (r_C, r_D) = (1/4, 1/4)".
- **s05-04:**
  - Trên thẻ A của M₁₁ và thẻ C của M₂₂, thêm "0+" màu xám trước giá trị.
  - Thêm chú giải một dòng dưới hình: "0 xám, viền đứt: cặp khởi tạo của khối chéo". Khi đó hình tự đủ nghĩa và bảng bên trái có thể bỏ (xem mục G).

### G. Gộp lec03-s05-03 với lec03-s05-04; thêm trang Cài đặt

- **Trang gộp "Ví dụ: một vòng theo $k^2$ khối trên bốn trang":**
  - Trái: lưới bản ghi khối của s05-03, thu nhỏ; ô bậc của A trong M₁₁ ghi "?".
  - Giữa: thẻ như mục F.
  - Phải: bốn hộp Reduce.
  - Bỏ bảng "Gửi sau Combine"; giữ dòng tính của B và dòng "8 cặp".
  - Lượt bấm: (1) câu hỏi bậc; (2) lời giải, "?" thành "3"; (3)–(6) lần lượt từng khối sáng lên và phát thẻ; (7) Reduce và phép tính của B; (8) "8 cặp $=kn$; ít nhất $n$".
- **Trang mới "Cài đặt: chia khối và hàng khối"**, đặt sau s05-08, trước s05-09. Bảng *Đúng | Sai | Hậu quả*, theo mẫu s04-07:
  1. Bậc toàn đồ thị. Nếu ghi bậc trong khối là 1 thì A gửi B $\tfrac14$ thay vì $\tfrac1{12}$.
  2. Nút cụt không có bản ghi khối. Cần giữ mảng bậc hoặc danh sách nút cụt để tính $\delta$. Với biến thể C cụt, thiếu danh sách này thì $c=\tfrac1{20}$ thay vì $\tfrac1{10}$.
  3. Lưu $M_{a1},\dots,M_{ak}$ liền nhau để tác vụ hàng đọc tuần tự; $r$ ghi thành $k$ tệp đoạn.
  4. Chỉ số trong đoạn: mảng tổng có $n/k$ ô; ô của trang $i$ là $i$ trừ vị trí đầu đoạn.
  5. Chọn $k$ nhỏ nhất vừa $B_{\max}$, rồi chia đoạn theo số cạnh vào để cân tải.

### H. lec03-s05-01, lec03-s05-00, lec03-s05-11

- **s05-01:**
  - Đưa "M₁₁ · 2 cạnh" ra góc ngoài lưới, để không ai đọc số đó thành giá trị của ô hay bậc (như ở s05-03).
  - Chú giải dải dọc thêm "= cách s04-10, $8n>B_{\max}$".
  - Hiện dần: lưới → dải dọc → khối M₂₁ → $\tfrac18+\tfrac14$.
- **s05-00:** thêm câu hỏi dẫn: "Chia thế nào để mỗi tác vụ giữ $1/k$ điểm **và** $1/k$ tổng, và trả giá ở đâu: $I$, $H$ hay số tác vụ?"
- **s05-11, thêm câu (b):** "Chạy tác vụ hàng 1 với $r=u$, $\beta=\tfrac45$; $\delta$ lấy từ đâu?"
  - Đáp án: $\delta=\tfrac14$, $c=\tfrac1{10}$, $F_{\mathrm A}=\tfrac15$, $F_{\mathrm B}=\tfrac4{15}$.
  - Hai giá trị này khớp s03-06, nên sinh viên tự kiểm được đáp án.

---

## Ngân sách trang (NT-DSFA-16)

Phần giảng đang đúng bằng trần 72 trang. Chỉ mục G làm thay đổi số trang:

| Thay đổi | Trang |
|---|---|
| Gộp s05-03 vào s05-04 (bỏ bảng, giữ hình thẻ) | −1 |
| Thêm trang Cài đặt sau s05-08 | +1 |

Mạch giữ 12 trang, toàn bài giữ 72. Mọi đề xuất còn lại đều là sửa trên trang hiện có. Ở s05-05, chỗ cho hàng "phép toán" lấy từ việc bỏ công thức $B_{\text{task}}$ đứng riêng.

---

## Chấm điểm

So với vòng trước, bản này tiến bộ rõ ở bốn chỗ: thẻ ở s05-04, thanh ở s05-10, bất biến ở s05-09, lý do khối chéo ở s05-02. Sinh viên nay kể lại được gần trọn hai thuật toán và hầu hết công thức. Vẫn còn một chỗ không rút ra được từ trang (lối ra khi muốn nhiều tác vụ, s05-10) và hai chỗ yếu (lý do hàng hay cột ở s05-06; nhãn số trong lưới s05-01). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9. Ý 3 gần đủ nhưng còn hụt ở ngưỡng $k$ và nhãn lưới, nên "Liên kết ví dụ–toán" cũng dừng dưới 9. Ba tiêu chí còn lại bị kéo xuống bởi s05-05 chưa sửa, mã giả chưa đủ hàm con và chưa có trang Cài đặt.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8 |
