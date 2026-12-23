# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chia dải véc-tơ", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `2d13b51` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach5-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chia dải véc-tơ", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard Mạch 5 — Chia dải véc-tơ (Bài 02), bản sau chỉnh sửa

Tôi đã đọc `storyboard-mach.md`, nhận xét lần trước, phần chung và §4–§5 của ghi chú. Các con số của ví dụ 4×4 tôi tính lại đều khớp: các cặp sau Combine, $y=(9,8,9,11)$, $I=32/24/20$, $H$ và $C=40$.

---

## A. Kể lại như sinh viên

*(Chỉ dựa vào "Mặt trang" và hình dự kiến của `s05-00` … `s05-04`, kể cả mô tả hình ở mục 5 phần chung.)*

### 1. Ý đồ của mạch

Khi nhân theo hàng, mỗi tác vụ Map phải giữ cả véc-tơ $v$. Với một nghìn tỷ thành phần, mỗi thành phần 8 byte, $v$ chiếm 8 TB, trong khi một máy chỉ có 64 GB, nên cách cũ không chạy được. Mạch này cắt các cột của $A$ thành dải và cắt $v$ thành đoạn tương ứng, để mỗi tác vụ chỉ giữ một đoạn. Mạch đi theo thứ tự: giới hạn bộ nhớ, ý tưởng, mã giả, chạy tay với hai dải trên ma trận 4×4, rồi chi phí khi đổi số dải.

Những chỗ chưa kể lại được:
- **$\beta$ là gì:** không rút ra được từ trang chiếu (`s05-01`). Công thức $8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}$ xuất hiện trước mọi định nghĩa. Dòng "Dải (stripe) $\delta$: …" định nghĩa dải số $\delta$, nhưng không nói $\beta$ là *số dải*. Phải sang `s05-02` (vòng lặp "với δ = 1,…,β") sinh viên mới đoán ra.
- **Vì sao tác vụ của $A_{11}$ chỉ dùng $v_1$, $v_2$:** không rút ra được từ trang chiếu (`s05-01`). Trang chỉ khẳng định, không có lý do "bản ghi ở cột $j$ chỉ nhân với $v_j$". Hình «trước/sau» trong mục 5 vẫn mô tả chung chung ("mỗi tác vụ nối với cả $v$"), không có số và không chỉ ra phần $v$ bị đọc thừa.
- **Dải gồm bao nhiêu cột, có liền nhau không, có bằng nhau không:** không rút ra được từ trang chiếu (`s05-01`). Định nghĩa "nhóm cột của $A$ cùng đoạn $v^{(\delta)}$" vòng quanh, vì đoạn $v^{(\delta)}$ cũng chưa được định nghĩa.

### 2. Thuật toán NHÂN-THEO-DẢI (kèm CHIA-DẢI)

- **Ý tưởng trong một câu:** chia cột của $A$ thành dải, cắt $v$ đúng chỗ đó, để tác vụ Map của mỗi dải chỉ đọc và giữ đoạn $v$ của dải mình.
- **Các bước, kể bằng lời:**
  1. *Chia dải:* xếp mỗi bản ghi vào dải chứa cột của nó và cắt $v$ thành các đoạn tương ứng. Trong hình: cột 1–2 thuộc dải 1, đi với $(1,2)$; cột 3–4 thuộc dải 2, đi với $(3,4)$.
  2. *Chia đầu vào:* mỗi dải lại chia thành vài phần. Ở ví dụ, dải 1 thành $A_{11}$, $A_{21}$ và dải 2 thành $A_{12}$, $A_{22}$.
  3. *Chạy Map:* mỗi phần chạy Map có Combine, nhưng chỉ đọc đoạn $v$ của dải mình. Đây là dòng duy nhất khác (có nhãn «chỉ dòng này khác»).
  4. *Phân phối, Reduce, điền hàng vắng:* làm như nhân theo hàng. Kết quả $y=(9,8,9,11)$.
- **Vì sao giải được vấn đề:** mỗi tác vụ chỉ giữ $N/\beta$ số. Với $\beta\ge125$, đoạn đó vừa 64 GB.
- **Khác nhân theo hàng ở đâu:** chỉ khác ở dòng 3. Trong ví dụ, các phần và các cặp giống hệt mạch 4.

Những chỗ chưa kể lại được:
- **Vì sao kết quả vẫn đúng:** chỉ kể được một nửa (`s05-02`). Dòng "Cặp phát ra như nhân theo hàng." chỉ khẳng định. Lý do "$v_j$ luôn nằm trong đoạn của dải chứa cột $j$" và "hàng $i$ nhận tổng bộ phận từ mọi dải rồi Reduce cộng lại" không có trên trang. Lớp 4 của hình chỉ ghi "*phân phối*, *Reduce*: $y$", không có các danh sách $L_i$ và không có mũi tên từ hai dải về cùng một hàng.
- **Vì sao Map phát $(1,5)$:** không rút ra được từ trang chiếu (`s05-03`). Lớp 1 chỉ ghi các cột và đoạn $v$, không nói hình có vẽ các số của $A$. Không có số thì sinh viên không kiểm được $1\cdot1+2\cdot2=5$.
- **Mỗi tác vụ cầm đoạn $v$ nào:** chỉ có nhãn «2 thành phần $v$» (`s05-03`). Hình không đặt $(1,2)$ hay $(3,4)$ cạnh từng khung tác vụ, nên sự thay đổi duy nhất của thuật toán lại không hiện trên hình.
- **$y_i$ được ghép thế nào:** listing `s05-02` ghi "trả y", nhưng không dòng nào gán $y$. Dòng 4 chỉ liệt kê tên thủ tục.

### 3. Các công thức chính

- **$v:10^{12}\cdot8\,\mathrm B=8\,\mathrm{TB}$ (`s05-01`):** kể được: $10^{12}$ thành phần (lấy từ lead `s05-00`), mỗi thành phần 8 byte.
- **$8\,\mathrm{TB}/\beta\le64\,\mathrm{GB}\iff\beta\ge125$ (`s05-01`):** vế trái là kích thước một đoạn $v$, vế phải là bộ nhớ một máy. Sinh viên chỉ kể được nếu đã biết $\beta$ là số dải, mà điều này không rút ra được từ trang chiếu (`s05-01`).
- **$\lceil j\beta/N\rceil=\delta$ (`s05-02`):** chỉ đoán được nghĩa "cột $j$ thuộc dải số mấy" nhờ lớp 1 của hình. Không trang nào thay số, ví dụ $j=3$: $\lceil 3\cdot2/4\rceil=2$.
- **$I=16+4\cdot2=24$ (`s05-03`, fragment 5):** số 2 khớp nhãn «2 thành phần $v$», số 4 khớp "bốn tác vụ". Số 16 (bản ghi) không có nhãn. Trang cũng không so với 32 của nhân theo hàng.
- **$I=n+m\cdot N/\beta$ (`s05-04`):** chú giải đủ ba thành phần: bản ghi, tác vụ, đoạn $v$. Sinh viên kể được: đọc mọi bản ghi một lần, cộng với mỗi tác vụ đọc một đoạn $v$. Trang không đặt cạnh $n+mN$ của mạch 4, nên ý "chỉ $N$ thành $N/\beta$" phải tự suy.
- **Cột "$H$ có Combine" 8, 8, 16 (`s05-04`):** không rút ra được từ trang chiếu. Trang không nói các phần được chia ra sao (khối 2×2 hay cột) và không nhắc quy tắc "mỗi phần gửi một cặp cho mỗi hàng nó chạm". Dòng Trực quan "phần một cột không gộp" giải thích được số 16 nếu sinh viên biết ở $\beta=4$ mỗi phần là một cột, nhưng điều đó cũng không ghi.
- **$C=2n+mN/\beta=32+8=40$ (`s05-04`):** số $2n$ là $n$ của $I$ cộng $n$ của $H$ khi không Combine. Trang không tách ra, nên sinh viên phải tự nhận ra $H=n$ từ cột 16.

**Tóm lại:** so với bản trước, sinh viên đã kể được đủ bốn bước của ví dụ và đầu ra, nguồn gốc 8 TB và số 125. Còn thiếu ba điều: định nghĩa $\beta$, lý do của quan sát $A_{11}$ và của tính đúng, và cơ sở của cột $H$ có Combine.

---

## B. Các đề xuất lần trước đã làm được đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| `s05-03`: chạy đủ bốn bước, có $y$, hình xếp lớp | **Đã làm, khá tốt** | Bốn lớp `chia-dai-run-1…4`, đủ *chia dải* → *Reduce*, có $y=(9,8,9,11)$ và fragment 5. Còn thiếu: số của $A$ ở lớp 1; đoạn $v$ cạnh từng tác vụ; $L_1,\dots,L_4$ và mũi tên "từ hai dải" ở lớp 4. Lời giải chỉ là công thức trần, thiếu lời "16 bản ghi + 4 tác vụ × 2" và thiếu so sánh với 32. |
| `s05-03`: sửa ký hiệu $\{A_{11},A_{21}\}$ | **Đã làm** | "dải 1 thành $A_{11}$, $A_{21}$" rõ nghĩa. |
| `s05-01`: nguồn gốc 8 TB, phép tính 125 | **Đã làm** | Công thức hiển thị đúng `INLINEREL`. Nhưng $\beta$ dùng trước khi được định nghĩa (xem A.1). |
| `s05-01`: quan sát $A_{11}$ | **Làm một nửa** | Có câu khẳng định, thiếu lý do "cột $j$ chỉ nhân với $v_j$". |
| `s05-01`: bỏ dòng $\lceil j\beta/N\rceil$ | **Đã làm** | |
| `s05-01`: vẽ lại hình «trước/sau» có số, ô $v_3$, $v_4$ xám «không dùng» | **Chưa làm** | Mục 5 phần chung vẫn giữ mô tả cũ. Đây là chỗ trực quan nhất của ý tưởng mà vẫn trống. |
| `s05-02`: gọi CHIA-ĐẦU-VÀO, PHÂN-PHỐI-VÀ-NHÓM, CHẠY-REDUCE | **Làm một nửa** | Có tên, nhưng là liệt kê bằng lời, không phải lời gọi có đối số và phép gán. Không gán $y$ mà vẫn "trả y". |
| `s05-02`: thêm $\sum_\delta m_\delta=m$; viền dòng khác | **Đã làm** | |
| `s05-02` hoặc `s05-04`: dòng tính đúng | **Làm một nửa** | Dòng đã đặt dưới listing, nhưng 6 từ chỉ khẳng định, không có lý do. |
| `s05-04`: chú giải đủ ba thành phần | **Đã làm** | Chú giải ngắn nhưng đủ dùng. |
| `s05-04`: dòng "nhân theo hàng: $n+mN$" | **Chưa làm** | |
| `s05-04`: cột "cách chia", nhắc cách đếm $H$ | **Chưa làm** | Vì vậy cột $H$ có Combine vẫn chưa có cơ sở trên trang (A.3). |
| `s05-04`: cột $H$ không Combine, dòng $C=40$ | **Đã làm** | Nhưng lại sinh ra vấn đề mới, xem B.1. |
| `s05-04`: sửa câu "Trực quan." | **Đã làm, đúng** | Câu mới khớp số liệu. |
| Quy tắc chọn $\beta$ | **Không cần nữa** | Lead mới không còn hứa "chọn được số dải". Số 125 ở `s05-01` là đủ. |

### B.1. Vấn đề mới: `s05-04` đang giải sẵn bài về nhà

`s05-04` ghi $C=2n+mN/\beta$. Đây đúng là đáp án tổng quát của Bài tập 02.3 (ghi chú: "Vậy $C=2n+mN/\beta$"), trong khi bài 02.3 vẫn được giao ở bảng bài tập về nhà. Sinh viên làm bài về nhà sẽ chỉ chép lại trang chiếu.

**Đề xuất:** chỉ giữ dòng kiểm tra bằng số, viết dạng $C=\tA I+\tB H=24+16=40$, để dạng tổng quát cho bài về nhà. Số đếm không đổi.

Nếu tác giả muốn giữ dạng tổng quát, phải bỏ 02.3 khỏi bảng bài về nhà và sửa lý do ở mục 12.

---

## C. Kiểm trình tự NT-DSFA-14 (vòng rút gọn của cải tiến)

| Bước | Trang | Lệch |
|---|---|---|
| Ứng dụng: chỉ nêu ở mạch 1 | — | Đạt, không nhắc lại. |
| Giới hạn có số → ý tưởng | `s05-01` | **Lệch thứ tự trong trang.** Phép tính dùng $\beta$ đứng trước quan sát $A_{11}$ và trước định nghĩa dải. Thứ tự đúng là: quan sát (đọc thừa) → lý do → chia dải ($\beta$ dải) → $\beta\ge125$. |
| Mã giả đủ bước, hàm con có tên, gọi lại | `s05-02` | **Lệch nhẹ.** Bước 4 gộp ba thủ tục vào một dòng lời; $y$ không được gán mà vẫn được trả. |
| Chạy tay ngay sau mã giả, hiện dần | `s05-03` | Đạt về vị trí và fragment. Nội dung hình còn thiếu như đã nêu ở mục B. |
| Cài đặt | — | Chấp nhận được với vòng rút gọn. Ghi chú diễn giả có thể nói: CHIA-DẢI duyệt bản ghi một lần; hệ thống thật lưu sẵn $A$ theo dải. |
| Đánh giá: tính đúng | dưới listing `s05-02` | **Lệch nội dung.** Chỉ có khẳng định, không có lý do (A.2). |
| Đánh giá: thời gian, bộ nhớ | `s05-04` | Bộ nhớ đạt. Thời gian ($n$ phép nhân, như mạch 4) không có trên mặt trang; nên ít nhất có ở ghi chú diễn giả. |
| Bài tập cuối mạch | không có trang | Ngoại lệ đã ghi ở mục 11 và 12. Nhưng `s05-04` đang chứa sẵn lời giải tổng quát (B.1), nên ngoại lệ hiện thành ra mâu thuẫn. |

---

## D. Đề xuất theo trang (giữ 5 trang)

### `lec02-s05-00` — trang tiêu đề
Giữ nguyên. Lead đã có $10^{12}$ và 8 TB.

### `lec02-s05-01` — Chia $A$ và $v$ thành dải (sửa trước tiên)

**Hình `chia-dai-slide.svg` vẽ lại, hai nửa:**
- **Nửa trái «trước»:**
  - $A$ 4×4 có đủ số, khung $A_{11}$ tô viền.
  - Mũi tên từ tác vụ $A_{11}$ tới $v=(1,2,3,4)$. Ô $v_3$, $v_4$ tô xám, gạch chéo, nhãn «đọc thừa».
  - Nhãn «chỉ dùng $v_1,v_2$».
- **Nửa phải «sau»:**
  - Đường cắt dọc đậm giữa cột 2 và 3, nhãn «dải 1», «dải 2».
  - $v$ cắt thành $(1,2)\,|\,(3,4)$, cùng màu với dải tương ứng.
  - Mỗi dải nối tới đúng đoạn của nó, nhãn «giữ 2 số».
- **Góc hình:** hộp máy «bộ nhớ 64 GB».

Mọi nhãn ≤ 5 âm tiết, không cộng vào số đếm. Cần cập nhật mô tả hình ở mục 5 phần chung.

**Cột phải, theo thứ tự (ước ≈ 28, trần 30):**
1. "Bộ nhớ một máy 64 GB:"
2. "Bản ghi cột $j$ chỉ nhân với $v_j$." (lý do của quan sát; quan sát $A_{11}$ chuyển thành nhãn hình)
3. "Chia $\beta$ dải (stripe), mỗi dải $N/\beta$ cột liền nhau; $v$ cắt cùng chỗ."
4. Công thức hiển thị như hiện tại, đặt **sau** dòng 3.

Bỏ dòng "Dải (stripe) $\delta$: nhóm cột…", vì dòng 3 đã thay nó.

### `lec02-s05-02` — listing

**Cột phải viết thành lời gọi đủ (≈ 10 dòng, chữ ký theo `s02-03`, `s02-04`):**
```
NHÂN-THEO-DẢI(X, v, β, m₁,…,m_β, r, h)
1  các (X⁽ᵟ⁾, v⁽ᵟ⁾) ← CHIA-DẢI(X, v, β)       ▷ chia dải
2  với δ = 1,…,β:
3      X₁,…,X_{m_δ} ← CHIA-ĐẦU-VÀO(X⁽ᵟ⁾, m_δ)  ▷ chia đầu vào
4      với mỗi Xₚ: Zₚ ← CHẠY-MAP-CÓ-COMBINE(Xₚ,
           MAP-TÍCH với v⁽ᵟ⁾, REDUCE-CỘNG)     ▷ chạy Map
5  G ← PHÂN-PHỐI-VÀ-NHÓM(các Zₚ, h, r)        ▷ phân phối và nhóm
6  Y ← CHẠY-REDUCE(G, REDUCE-CỘNG)            ▷ chạy Reduce
7  y ← (0,…,0); với (i, x) trong Y: yᵢ ← x; trả y   ▷ điền hàng vắng
```
- Viền đậm dòng 4. Đổi nhãn thành «đọc $v^{(\delta)}$, không cả $v$» để nói luôn khác ở đâu.
- **Dòng tính đúng:** "**Tính đúng.** $v_j$ thuộc đoạn của dải chứa cột $j$: cặp như nhân theo hàng." (≈ 15, tăng 9 so với hiện tại.)
- **"Giả thiết:"** viết "mỗi tác vụ giữ $N/\beta$ số", tức thêm chủ ngữ. Tổng ước ≈ 39 trên trần 40, cần đo bằng `chk-sb-dem.py`.

### `lec02-s05-03` — chạy tay ▶

Bổ sung nội dung từng lớp:

| Lớp | Thêm |
|---|---|
| 1 *chia dải* | Ma trận $A=\begin{bmatrix}1&2&0&1\\0&1&2&0\\2&0&1&1\\1&1&0&2\end{bmatrix}$ có đủ số. Dưới cột 3 có nhãn «$\lceil3\cdot2/4\rceil=2$», giúp sinh viên đọc được công thức của CHIA-DẢI. |
| 2 *chia đầu vào* | Bốn khung tác vụ. Mỗi khung mang nhãn «4 bản ghi» và một ô nhỏ cạnh khung ghi đoạn nó giữ: $(1,2)$ cho $A_{11}$, $A_{21}$; $(3,4)$ cho $A_{12}$, $A_{22}$. Nhãn «giữ 2 số» thay cho «2 thành phần $v$». |
| 3 *chạy Map* | Giữ các cặp hiện có. Thêm nhãn «mỗi hàng 1 cặp» (quy tắc Combine, dùng lại ở `s05-04`) và «như nhân theo hàng». |
| 4 *phân phối*, *Reduce* | $L_1=[5,4]$, $L_2=[2,6]$, $L_3=[2,7]$, $L_4=[3,8]$. Mỗi danh sách có hai mũi tên tô theo màu dải. $L_1$ viền đậm, nhãn «từ hai dải». Kết quả $y=(9,8,9,11)$. |

Lớp 4 cho thấy tính đúng bằng hình: mỗi $y_i$ là tổng hai phần, mỗi phần đến từ một dải.

**Fragment 5:** "**Lời giải:** (B); nhân theo hàng đọc 32." và công thức hiển thị $\tA I=16+4\cdot2=24$. Nhờ các nhãn «4 bản ghi», «giữ 2 số» trên hình, mỗi số trong công thức đều có chỗ dựa. Ước ≈ 24, trần 30.

### `lec02-s05-04` — Chi phí

1. **Đổi hàng $\beta=1$ sang chia trọn hàng, thêm cột "cách chia":**

   | $\beta$ | cách chia | $\tA I$ | $\tB H$ không Combine | $\tB H$ có Combine | Bộ nhớ (số $v_j$) |
   |---|---|---|---|---|---|
   | 1 | hàng | 32 | 16 | 4 | 4 |
   | 2 | khối $2\times2$ | 24 | 16 | 8 | 2 |
   | 4 | cột | 20 | 16 | 16 | 1 |

   - Ba hàng của bảng khớp đúng ba lưới «$H=4$, 8, 16» ở `s04-06`, nên sinh viên nhận ra hình đã gặp.
   - Bảng lộ ra cái giá thật mà ghi chú nêu: mỗi hàng cắt qua $\beta$ dải nên gửi ít nhất $\beta$ cặp.
   - Hàng $\beta=1$ chia khối như hiện tại cho $H=8$, làm che mất điều này.
2. **"Trực quan."** viết lại: "Dải hẹp đọc, giữ ít $v$; mỗi hàng cắt $\beta$ dải nên gửi ít nhất $\beta$ cặp."
3. **Dòng $C$:** viết $C=\tA I+\tB H=24+16=40$ (xem B.1).
4. **Thêm vào ghi chú diễn giả:**
   - $\beta=1$ là nhân theo hàng ($n+mN$).
   - Thời gian vẫn là $n$ phép nhân.
   - Khi $m=\beta$, mỗi $v_j$ được đọc đúng một lần.
   - $\beta\ge250$ nếu máy chỉ có 32 GB.

Ước ≈ 37, trần 40.

---

## E. Ngân sách trang (NT-DSFA-16)

- **Không thêm trang.** Mạch 5 giữ 5 trang, phần giảng giữ 72.
- Các bổ sung được đặt vào nhãn hình (không cộng số đếm), ô số và phần thay thế cho các dòng bị bỏ ở `s05-01` và `s05-04`.
- Mỗi trang cần đo lại bằng bộ đếm của cổng.

## F. Ưu tiên sửa

1. `s05-01`: định nghĩa $\beta$ trước phép tính; viết lý do "cột $j$ chỉ nhân với $v_j$"; vẽ lại hình «trước/sau» có số và «đọc thừa».
2. `s05-03`: thêm số của $A$, đoạn $v$ cạnh từng tác vụ, các $L_i$ «từ hai dải».
3. `s05-04`: bỏ dạng tổng quát của $C$ (bài về nhà 02.3); đổi bảng sang chia hàng, khối, cột; viết lại "Trực quan.".
4. `s05-02`: viết lời gọi có gán $G$, $Y$, $y$; thêm lý do vào dòng tính đúng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
