# Nhận xét của Claude CLI (thay Codex): storyboard mạch 2 "— Xếp hạng trang: phép lặp lũy thừa", Bài 03 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-03/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach2-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 2 "— Xếp hạng trang: phép lặp lũy thừa", Bài 03: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét bản sửa storyboard mạch 2, Bài 03: "Xếp hạng trang: phép lặp lũy thừa"

Bản sửa đã làm phần lớn đề xuất của lần trước, và làm tốt. Cải tiến lớn nhất là chạy tay `s02-06`: bảng giờ đi theo cách MỘT-VÒNG duyệt từng nguồn. Hình `s02-04` cũng tốt hơn rõ. Còn ba nhóm việc:

- Vài chỗ sinh viên vẫn không tự kể lại được.
- Hai chỗ nhắc tới thứ chưa được giới thiệu (`s02-03` nhắc listing, `s02-09` nhắc đồ thị đường).
- Hai số liệu sinh viên không tự kiểm được: $83/96$ ở `s02-07` và điểm cố định của đồ thị đường ở `s02-11`.

---

## Kể lại như sinh viên

Mục này chỉ dùng mục "Mặt trang" và mô tả hình.

### 1. Ý đồ của phần

Mạch 1 cho tôi quy tắc chia điểm, nhưng hình ở `s02-04` cho thấy điểm còn đổi sau mỗi vòng: A được $1/4$, rồi $3/8$, rồi $5/16$. Vì vậy mạch này tìm một bộ điểm mà làm thêm một vòng cũng không đổi, gọi là $r^*$. Cách tìm là lặp vòng chia điểm từ điểm đều cho tới khi điểm thôi đổi. Mạch đi theo thứ tự: viết một vòng thành phép nhân với $M_0$, đặt hai cấu trúc xấu (nút cụt, bẫy), nêu ý tưởng lặp, đưa listing, chạy tay trên bốn trang, nêu lưu ý cài đặt, chứng minh đúng, đếm chi phí. Cuối mạch là ba đồ thị làm phép lặp hỏng, kèm điều kiện đủ để hội tụ.

Hai chỗ chưa đủ để kể lại:

- **Vì sao lặp thay vì giải thẳng hệ $r=M_0r$.** Ở bước ý tưởng (`s02-04`), điều này không rút ra được từ trang chiếu. Phải đến `s02-09` mới có "khử Gauss $10^{27}$", và $10^{27}$ ở đó cũng không có nguồn gốc ($n^3$).
- **Câu trả lời của mạch.** `storyboard-chung.md` ghi câu hỏi của mạch được trả lời ở dòng "Kết luận:" của `s02-11`, nhưng mặt trang `s02-11` không có dòng "Kết luận:". Sinh viên phải tự ghép "Đủ để hội tụ" với ba hình hỏng thành câu trả lời "có, khi …; không, trên ba đồ thị này". Câu trả lời tường minh không rút ra được từ trang chiếu (`s02-11`). Câu hỏi cũng chỉ được ngầm định trong lead của `s02-00`, không được hỏi thành câu.

### 2. Phương pháp và thuật toán

**(a) Phép lặp lũy thừa: LẶP-LŨY-THỪA, MỘT-VÒNG, ĐỘ-THAY-ĐỔI** (`s02-04` đến `s02-06`)

- **Ý tưởng trong một câu:** bắt đầu từ điểm đều, chia điểm vòng này sang vòng khác, dừng khi tổng thay đổi không quá ngưỡng.
- **Kể bằng lời từng bước** (kể được từ `s02-05`):
  1. Cho mọi trang cùng điểm $1/n$.
  2. Mỗi vòng, MỘT-VÒNG mở một bảng điểm mới toàn số 0. Mỗi trang có liên kết ra chia điểm cũ của nó đều cho các đích, và phần đó được cộng vào bảng mới.
  3. ĐỘ-THAY-ĐỔI cộng các chênh lệch tuyệt đối giữa bảng cũ và bảng mới.
  4. Thay bảng cũ bằng bảng mới. Nếu thay đổi không quá $\tau$ thì trả kết quả và số vòng. Hết $K$ vòng mà chưa dừng thì vẫn trả.
- **Vì sao giải được vấn đề:**
  - Hình `s02-04` cho thấy cột A tiến về đường đứt "r*". Kể bằng hình thì được.
  - Lý lẽ "điểm thôi đổi thì $r^t=M_0r^t$, tức là đã tới $r^*$" chỉ có ở `s02-08` (dạng "$\Delta_t=0$ thì $r^t$ cố định"). Ở bước ý tưởng, câu này không rút ra được từ trang chiếu (`s02-04`).
  - $r^*=(1/3,2/9,2/9,2/9)$ có thật là điểm cố định không thì không trang nào kiểm. Sinh viên có thể tự nhân với $M_0$ ở `s02-01`, nhưng trang không làm sẵn.
- **Người lướt:** đọc được. Mỗi cạnh ra của A mang $1/12$, tức xác suất người lướt đi qua cạnh đó. Riêng phép tính "$1/12=1/4\cdot1/3$" thì sinh viên phải tự nghĩ ra.
- **Chạy tay (`s02-06`):** theo được ba vòng. Cột "phần gửi" khớp với dòng 3 của MỘT-VÒNG, cột "$\Delta$ so với $\tau$" khớp với dòng 6. Còn ba chỗ hổng:
  - **Phần nào đi tới đâu.** Ô "$\tfrac18+\tfrac14$" không ghi nguồn. Ở vòng 1, phần gửi của B và của D cùng là $1/8$, nên sinh viên không biết $1/8$ trong ô A đến từ B hay từ D. Hình bên phải là biểu đồ cột, không có đồ thị. Chỗ này không rút ra được từ trang chiếu (`s02-06`).
  - **Vì sao B = C = D, nên bảng được gộp ba cột.** Không rút ra được từ trang chiếu (`s02-06`). Dòng báo trước Bài tập 03.1 đã bị chuyển xuống ghi chú diễn giả.
  - **Từ vòng 3 nhảy tới vòng 9.** $\Delta$ giảm một nửa mỗi vòng ($1/4, 1/8, 1/16$) nên đoán được $2^{-10}$. Để ra $683/2048$ thì nhãn "lệch × (−1/2)" chỉ đủ khi hình có đường mốc $1/3$ và các số lệch. Mô tả hình chỉ nêu các số lệch trong ngoặc, không rõ chúng có được ghi lên hình hay không.
- **Khác phương pháp trước:**
  - So với mạch 1: lặp nhiều vòng và có điều kiện dừng.
  - So với khử Gauss: ở đây không giải hệ, chỉ nhân lặp. Nhưng khử Gauss làm gì thì không rút ra được từ trang chiếu (`s02-09`), trang chỉ có con số.

**(b) Biến thể "ghi đè" ở `s02-07`.** Đây không phải thuật toán, chỉ là phản ví dụ. Trang ghi "ghi đè cho tổng $83/96$" mà không nói thứ tự tính. Nếu tính tự nhiên theo A, B, C, D và ghi ngay, tổng ra $9/8$, không phải $83/96$. Con số $83/96$ chỉ ra được khi tính theo thứ tự D, C, B, A. Không rút ra được từ trang chiếu (`s02-07`).

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ hổng |
|---|---|---|
| $(M_0)_{ij}=1/d_j$ nếu $j\to i$ (`s02-01`) | Cột $j$ là cách trang $j$ chia điểm. Hàng $i$ là các nguồn trỏ tới $i$. Hình có "1/3" trên cạnh ra của A, "tổng cột: 1 1 1 1" và hàng A nét đứt "nguồn: B, C". | Đủ. |
| $(M_0r)_i=\sum_{j\to i}r_j/d_j$ (`s02-02`) | Điểm mới của $i$ là tổng các phần nhận từ các nguồn. Hàng A cho $3/8$, khớp mạch 1. | Đủ. |
| Chứng minh (c) (`s02-02`) | Tổng điểm mới bằng tổng theo từng nguồn của điểm nguồn nhân tổng cột. Tổng cột bằng 1 nên tổng vẫn là 1. | Đọc được. Nhưng công thức không đánh dấu dấu bằng nào dùng (b), mà đó lại là chỗ hỏng khi có nút cụt (`s02-10`). |
| $r^{t+1}=M_0r^t$, $r^t=M_0^tu$ (`s02-04`) | Mỗi bước người lướt, điểm nhân thêm một lần $M_0$. Lũy thừa $t$ của $M_0$ cho ra tên "lũy thừa". | Đủ. |
| $r^*=M_0r^*$ (`s02-04`) | Bộ điểm mà một vòng giữ nguyên. Bốn trang: $(1/3,2/9,2/9,2/9)$. | Không có phép kiểm. Mối nối "thôi đổi thì đã tới $r^*$" thiếu (xem 2(a)). |
| $\Delta=\sum_i\lvert r'_i-r_i\rvert$, $\tau$, $K$ (`s02-05`) | Đo tổng chênh lệch. $\tau$ là ngưỡng dừng. $K$ là chặn khi không dừng. | Đủ. |
| Bất biến theo cạnh (`s02-08`) | Sau mỗi cạnh đã xét, điểm mới của $i$ bằng tổng các phần đã nhận qua những cạnh đó. | Đủ. Chưa nối với số của chạy tay (chẳng hạn sau cạnh B→A, $r'_{\mathrm A}=1/8$). |
| $2n+m$; $1{,}2\cdot10^{10}$; $16n$; $10^{27}$ (`s02-09`) | Mỗi trang tốn hai phép (đặt 0, đo), mỗi cạnh một phép. Tổng chi phí bằng chi phí một vòng nhân số vòng ($9\cdot16$). | Không rút ra được từ trang chiếu (`s02-09`): $m=10^{10}$ (cần để kiểm $1{,}2\cdot10^{10}$), $10^{27}=n^3$, trường hợp trung bình. |
| Điều kiện đủ để hội tụ (`s02-11`) | Liên thông mạnh, không nút cụt, ước chung lớn nhất các độ dài chu trình bằng 1. Hình ghi đồ thị đường vi phạm vì "chu trình độ dài 2". | Vì sao đồ thị bốn trang thỏa điều kiện (có chu trình độ dài 2 và 3) thì không rút ra được từ trang chiếu (`s02-11`). |
| Đồ thị đường "lệch × (−1)" (`s02-11`) | Dãy luân phiên giữa $u$ và $(1/6,2/3,1/6)$. | Việc giao nhắc điểm cố định $(1/4,1/2,1/4)$, nhưng con số này không có trên mặt trang hay hình. "Lệch" so với gì thì không rút ra được từ trang chiếu (`s02-11`). |

**Những chỗ cần sửa trước:**

- `s02-04`: mối nối "thôi đổi thì là $r^*$"; phép kiểm $r^*$.
- `s02-06`: nguồn của mỗi phần gửi; lý do B = C = D; mốc $1/3$ trên hình.
- `s02-07`: thứ tự tính cho con số ghi đè.
- `s02-11`: dòng "Kết luận:"; $r^*$ của đồ thị đường; vì sao bốn trang hội tụ.
- `s02-09`: $m$, $n^3$, trường hợp trung bình.

---

## Đối chiếu với nhận xét trước

| Đề xuất trước | Trạng thái | Đánh giá |
|---|---|---|
| `s02-04` hình: nhóm cột vòng 2 "còn đổi" | Đã làm | Tốt. Lý do phải lặp được nói bằng hình. |
| `s02-04` hình: "1/12" trên cạnh ra của A | Đã làm | Nên ghi rõ "1/4 × 1/3" trên một cạnh để thấy phép nhân xác suất. |
| `s02-04` hình: đường đứt $r^*$ | Đã làm | Tốt. Nhãn "về lâu dài: tỷ lệ thời gian" dài 7 âm tiết, vượt quy ước ≤ 5 âm tiết (mục 5). |
| `s02-04` mặt trang: $r^t=M_0^tu$, giá trị $r^*$ | Đã làm | Tốt. Chưa có phép kiểm hàng A của $r^*$. |
| `s02-04` câu "$\Delta_t=0$ thì là $r^*$" | Chưa làm | Ghi là chuyển sang listing, nhưng `s02-05` không có câu này. Mối nối then chốt của ý tưởng vẫn thiếu. |
| `s02-04` câu khử Gauss | Chuyển sang `s02-09` | Lần trước cho phép làm vậy khi thiếu chỗ. Hệ quả: bước ý tưởng mất lý do "vì sao không giải thẳng hệ". |
| Câu hỏi của mạch trên `s02-00` | Làm một phần | Lead nêu kế hoạch, chưa đặt thành câu hỏi. Chỗ trả lời ở `s02-11` cũng thiếu (xem trên). |
| `s02-06`: cột phần gửi theo MỘT-VÒNG | Đã làm | Cải tiến lớn nhất của bản này. Còn thiếu tên nguồn trong ô tổng. |
| `s02-06`: so $\Delta$ với $\tau$ trong ô | Đã làm | Tốt. |
| `s02-06`: thống nhất chỉ số | Đã làm | "Vòng thứ 9" khớp với "vòng" của bảng. Dòng cuối chưa nói thuật toán trả $(r,9)$. |
| `s02-06`: cầu nối "lệch × (−1/2)" | Đã làm | Mô tả hình chưa nêu đường mốc $1/3$ và chưa rõ các số lệch có được ghi lên hình không. |
| `s02-06`: báo trước Bài tập 03.1 | Chuyển xuống ghi chú diễn giả | Vì vậy lý do B = C = D biến mất khỏi mặt trang. |
| `s02-02`: chứng minh (c) | Đã làm | Tốt. Thiếu nhãn "(dùng b)" dưới dấu bằng thứ hai. |
| `s02-03`: việc của sinh viên nối tới listing | Đã làm | Lại sinh ra một chỗ nhắc tới thứ chưa giới thiệu: MỘT-VÒNG đến `s02-05` mới có. |
| `s02-09`: thêm số vòng và các trường hợp | Đã làm | Có tốt nhất, xấu nhất và $9\cdot16$. Thiếu trường hợp trung bình và $m=10^{10}$. Ô "$9\cdot16$" lộ luôn đáp án 16 của việc giao. |
| `s02-11`: thuật toán trả gì trên mỗi đồ thị, "lệch × (−1)" | Đã làm (bằng nhãn hình) | Tốt và trực quan. Thiếu mốc $r^*=(1/4,1/2,1/4)$. |
| `s02-07`: bỏ hàng NetworkX | Đã làm | Đúng quy tắc "ứng dụng nêu một lần ở mạch 1". |
| `s02-07`: hàng $\tau$, $K$; số trung gian cho $83/96$ | Chưa làm | Trang đã chạm trần 40. Con số $83/96$ không tự kiểm được (xem 2(b)). |
| `s02-01`: hình tổng cột, hàng A nét đứt | Đã làm | Tốt. |
| `s02-05`: $n$ và vai trò $K$ ở dòng Đầu vào | Đã làm | Tốt. |

---

## Kiểm trình tự NT-DSFA-14

| Bước | Trang | Nhận xét |
|---|---|---|
| Bài toán, ví dụ, ứng dụng | mạch 1 | Đạt. Mạch 2 không nêu lại ứng dụng. |
| Tính chất (có chứng minh) | `s02-01` đến `s02-03` | Đạt; (c) đã có chứng minh. **Lệch:** việc của sinh viên ở `s02-03` dùng MỘT-VÒNG, hai trang trước khi listing xuất hiện. **Chưa liền mạch:** hệ quả của nút cụt và bẫy đến `s02-10` mới có. |
| Ý tưởng | `s02-04` | Đúng chỗ. **Lệch nhẹ:** lý do chọn lặp thay vì giải hệ (chi phí Gauss) đã dời sang bước đánh giá. Thiếu mối nối "thôi đổi thì là điểm cố định". |
| Mã giả, hàm con có tên | `s02-05` | Đạt. Nhãn "▷ đo" lệch với nhãn bước *đo thay đổi* ở fragment của `s02-06`. |
| Chạy tay ngay sau, hiện dần | `s02-06` | Đạt; lần theo đúng MỘT-VÒNG. |
| Cài đặt (không mã) | `s02-07` | Đạt quy tắc. Một số liệu không tự kiểm được. |
| Đánh giá: bất biến | `s02-08` | Đạt. |
| Đánh giá: thời gian, bộ nhớ | `s02-09` | Đạt. |
| Đánh giá: tốt nhất, xấu nhất, trung bình | `s02-09` | **Lệch:** thiếu trường hợp trung bình. Ô xấu nhất nhắc "đồ thị đường", mà đồ thị này đến `s02-10` mới xuất hiện. |
| Giới hạn | `s02-10`, `s02-11` | Đạt, trực quan. Thiếu "Kết luận:" trả lời câu hỏi của mạch. |
| Cải tiến | mạch 3 | Đạt. Mạch 2 không có thuật toán phụ. |
| Bài tập cuối mạch | `s02-12` | Đạt. |

---

## Góp ý theo trang

Xếp theo mức ưu tiên.

### `lec03-s02-04`: mối nối "thôi đổi thì là $r^*$"
Trang đang 26/30, nên đưa ý vào nhãn hình thay vì thêm chữ.

- **Hình `nguoi-luot-slide.svg`:**
  - Thay nhãn 7 âm tiết bằng hai nhãn: "r*: thôi đổi" đặt cạnh đường đứt, và "tỷ lệ thời gian" đặt cạnh người lướt.
  - Trên một cạnh ra của A ghi "1/4 × 1/3", các cạnh còn lại giữ "1/12".
  - Thêm nhãn "giải hệ: cỡ n³" ở góc, nói lý do lặp mà không tốn chữ.
- **Sửa mô tả "bốn nhóm cột $r^0, r^1, r^2$"** (chỉ có ba vòng) thành "ba nhóm, mỗi nhóm bốn cột A–D". Ghi đủ B, C, D: $1/4$, $5/24$, $11/48$, để đường đứt $2/9$ có cột đối chiếu.

### `lec03-s02-06`: ghi nguồn của phần gửi, giải thích B = C = D
Trang đang 20/30, còn chỗ.

- **Tiêu đề hai cột điểm:**
  - "$r_{\mathrm A}$ (từ B, C)";
  - "$r_{\mathrm B}=r_{\mathrm C}$ (từ A, D) $=r_{\mathrm D}$ (từ A, B)".

  Như vậy ô "$\tfrac18+\tfrac14$" đọc được là "B gửi $\tfrac18$, C gửi $\tfrac14$". Sinh viên cũng tự thấy: khi B và D gửi cùng phần thì ba trang B, C, D nhận bằng nhau. Đó chính là ý của Bài tập 03.1. Ước tính thêm khoảng 6 từ, thành khoảng 26/30.
- **Hình `lap-bon-trang-run-*`:**
  - Thêm đường đứt $1/3$ (và $2/9$), dùng lại từ hình `s02-04`.
  - Lớp $k$ ghi số lệch trên cột A: "−1/12", "+1/24", "−1/48", "+1/96".
  - Nhãn "lệch × (−1/2)" giữ ở lớp 3.
- **Dòng cuối:** "… dừng, trả $(r^9,9)$; $r_{\mathrm A}=683/2048$". Lệch $\tfrac1{12}\cdot2^{-9}$ thì sinh viên tự tính được từ hình.

### `lec03-s02-11`: dòng "Kết luận:" và mốc $r^*$ của đồ thị đường
Trang đang 29/30.

- **Mặt trang:** thay "Đủ để hội tụ:" bằng "**Kết luận:** lặp hội tụ khi đồ thị liên thông mạnh, không nút cụt, các độ dài chu trình nguyên tố cùng nhau." Câu mới ngắn hơn câu "ước chung lớn nhất…", nên bù được chữ "Kết luận". Đồng thời sửa `storyboard-chung.md` cho khớp.
- **Hình `ba-do-thi-hong-ket-qua-slide.svg`:**
  - Ô đồ thị đường: thêm đường đứt ở các mức $1/4$, $1/2$, $1/4$, nhãn "r* có, không tới". Nhãn "lệch × (−1)" khi đó có mốc để so.
  - Thêm một ô nhỏ thứ tư, bốn trang, nhãn "chu trình 2, 3" và "hội tụ", làm đối chứng cho ba ô hỏng.
  - Đổi "dừng, r ≈ 0" thành "dừng nhưng sai" ở hai ô đầu (hay thêm nhãn này dưới hai ô). Thông điệp cho mạch 3 là: dừng không có nghĩa là đúng.

### `lec03-s02-07`: con số ghi đè phải tự kiểm được
Đổi ô thành "riêng mỗi vòng; ghi đè theo A, B, C, D: tổng $9/8$". Số chữ giữ nguyên. Thứ tự A, B, C, D là cách sinh viên tự làm, nên con số khớp với việc giao "giải thích vì sao tổng khác 1". Nếu giữ $83/96$ thì phải ghi "theo D, C, B, A".

### `lec03-s02-03`: bỏ chỗ nhắc tới listing chưa có
Đổi việc giao thành: "Cột C của $M_0$ ở biến thể C cụt là gì? Chứng minh (c) ở `s02-02` hỏng ở dấu bằng nào?". Chuyển câu "dòng 2 của MỘT-VÒNG bỏ qua C" sang việc của sinh viên ở `s02-05`. Hình thêm nhãn "cột C: toàn 0" dưới biến thể C cụt và "cột C: tổng 1" dưới biến thể bẫy C. Định nghĩa khi đó nối được với tính chất (b).

### `lec03-s02-09`: đủ các trường hợp
Trang đang 38/60, còn chỗ.

- Thêm hàng "trung bình | tùy đồ thị; cận số vòng: mạch 3".
- Sửa ô xấu nhất thành "hết $K$ vòng (dãy dao động)", bỏ chữ "đồ thị đường" chưa giới thiệu.
- Dòng một tỷ trang: "$n=10^9$, $m=10^{10}$: một vòng $1{,}2\cdot10^{10}$ phép toán, $16n$ byte; khử Gauss cỡ $n^3=10^{27}$".
- Đổi việc của sinh viên từ "tính 16" sang "một tỷ trang, 100 vòng thì bao nhiêu phép toán, so với $10^{27}$?". Lý do: 16 đã lộ trên trang.

### `lec03-s02-02`, `lec03-s02-05`: chi tiết nhỏ
- `s02-02`: đặt nhãn "tổng cột $j$ = 1, theo (b)" dưới dấu bằng thứ hai. Công thức hiển thị không tính vào số đếm.
- `s02-05`: dòng 4 viết "ĐỘ-THAY-ĐỔI(r,r')" (bỏ một khoảng trắng) để nhãn đủ "▷ đo thay đổi" trong 40 ký tự.
- **Một mẫu lặp lại ở `s02-01`, `s02-02`, `s02-05`, `s02-08`:** việc giao có đáp án in sẵn trên trang (ma trận đầy đủ, dòng hàng A, câu "chỉ đọc $r$", hàng "duy trì"). Nên đổi sang một hàng hay cột khác, ví dụ "tính hàng D của $M_0u$" ở `s02-02`.

---

## Ngân sách trang

Báo cáo không đề xuất thêm trang. Mọi thay đổi nằm trong 13 trang hiện có: nhãn hình, ô bảng, công thức hiển thị. Phần giảng giữ 70 trên trần 72. Hai trang cần đo lại bằng `deck_lint.py`:

- `s02-06`: khoảng 26/30 sau khi thêm tiêu đề cột.
- `s02-11`: phải giữ ≤ 30 sau khi đổi sang "Kết luận:".

---

## Chấm điểm

"Ý đồ của mạch" và "Hiểu trực quan thuật toán" còn dưới 9, vì mục Kể lại vẫn có chỗ không rút ra được từ trang chiếu (`s02-04`, `s02-06`, `s02-11`). "Liên kết ví dụ–toán" dưới 9 vì ý 3 chưa làm được đầy đủ (`s02-09`, `s02-11`, `s02-07`). So với lần trước, mọi tiêu chí đều tăng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
