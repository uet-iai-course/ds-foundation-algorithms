# Nhận xét của Claude CLI (thay Codex): storyboard mạch 5 "— Chọn số hàm băm và cỡ mảng bit", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-08/storyboard.md` tại `2615e9b` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 5 "— Chọn số hàm băm và cỡ mảng bit", Bài 08: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà soát storyboard mạch 5 — Chọn số hàm băm và cỡ mảng bit (Bài 08)

## 1. Kể lại như sinh viên

Phần này chỉ dựa vào mục "Mặt trang" và hình dự kiến (H15, H16). Chỗ nào trang chiếu không đủ để kể lại thì ghi **không rút ra được từ trang chiếu**.

### 1.1. Ý đồ của mạch

Bộ lọc Bloom ở mạch trước dành 8 bit cho mỗi khóa, nhưng chưa nói nên dùng mấy hàm băm. Thêm hàm băm không phải lúc nào cũng giảm dương giả (`s05-01`). Mạch này tìm số hàm băm cho dương giả nhỏ nhất (`s05-02`, `s05-03`). Sau đó lật bài toán: cho trước tỷ lệ mục tiêu thì cần bao nhiêu bit cho mỗi khóa (`s05-04`). Hai việc được gói thành một thuật toán định cỡ, chạy tay trên hai mục tiêu (`s05-05`, `s05-06`), rồi chứng minh thuật toán đúng (`s05-07`).

Có hai chỗ sinh viên không kể lại được:

- **Mạch có hai câu hỏi.** Câu thứ hai ("cho $p_0$, tìm $\beta$") chỉ xuất hiện đột ngột ở `s05-04`. `s05-01` chỉ nêu câu thứ nhất. Không rút ra được từ trang chiếu (`s05-01`).
- **Không biết $p_0$ từ đâu ra và vì sao cần đạt nó.** Không có câu nào nối $p_0$ với bộ lọc thư 1 GB hay với số lần tra đĩa. Trên `s05-04`, $p_0$ chỉ có tên nhờ tiêu đề ("tỷ lệ mục tiêu"). Không rút ra được từ trang chiếu (`s05-04`).

### 1.2. Từng thuật toán

**CHỌN-K** (`s05-02`, `s05-03`, `s05-05`)

- *Ý tưởng một câu:* tính số hàm băm tối ưu theo số thực $k^*=\beta\ln2$, rồi chọn một trong hai số nguyên kề nó.
- *Bằng lời:* nhân số bit mỗi khóa với ln 2 để được $k^*$. Nếu $k^*$ nhỏ hơn 1 thì dùng một hàm băm. Nếu không, tính dương giả ở số nguyên ngay dưới và ngay trên $k^*$, lấy số cho dương giả nhỏ hơn.
- *Vì sao giải được:* sinh viên phải tự ghép hai điều. Thứ nhất, H15 và Định lý 08.28 cho thấy $p$ giảm rồi tăng. Thứ hai, chỉ cần xét hai số kề. Mặt trang không nói vì sao chỉ cần hai số kề: Hệ quả 08.29 chỉ nằm ở ghi chú diễn giả. **Không rút ra được từ trang chiếu** (`s05-02`, `s05-05`).
- *Khác cách trước:* mạch 4 cho sẵn $k$ (1, 2, 6). Ở đây $k$ được chọn theo $\beta$.
- *Chi phí:* **không rút ra được từ trang chiếu** (`s05-05`, `s05-07`).

**ĐỊNH-CỠ-BLOOM** (`s05-04`–`s05-07`)

- *Ý tưởng một câu:* bắt đầu từ số bit mỗi khóa mà công thức cho, làm tròn lên. Chọn $k$, kiểm lại dương giả; chưa đạt thì thêm một bit mỗi khóa.
- *Bằng lời:* đọc được từ listing `s05-05` và bảng `s05-06`.
- *Vì sao phải kiểm lại và vì sao có vòng lặp:* sinh viên chỉ thấy một trường hợp bị bác ($p_0=0{,}0215$, $\beta=8$). Mặt trang không giải thích vì sao công thức báo 7,99 bit là đủ mà 8 bit lại không đủ: giá trị liên tục $p(k^*)\approx0{,}02142$ không có trên trang nào. Ý tưởng "$\beta^*$ đúng cho $k$ thực, $k$ phải nguyên" cũng không đứng thành câu trước listing. **Không rút ra được từ trang chiếu** (`s05-04`, `s05-05`, `s05-06`).
- *Vì sao kết quả nhỏ nhất:* đọc được từ `s05-07` (mục 1 và 2). Nhưng sinh viên phải tự nối chúng thành lập luận "thử tăng dần nên gặp số đạt đầu tiên". Mặt trang không có câu bất biến.
- *Khác CHỌN-K:* CHỌN-K giữ $\beta$ cố định. ĐỊNH-CỠ chọn cả $\beta$ và gọi CHỌN-K mỗi vòng. Kể lại được.
- *Chi phí và số vòng:* **không rút ra được từ trang chiếu** (`s05-05`, `s05-07`).

### 1.3. Từng công thức chính

| Công thức | Kể lại từ mặt trang | Chỗ hổng |
|---|---|---|
| $p(k)=(1-e^{-k/\beta})^k$ (`s05-01`, `s05-02`) | Phần trong ngoặc là mật độ bit 1; số mũ $k$ là số bit phải bằng 1; $\beta$ là số bit mỗi khóa. Kể lại được. | Hai hiệu ứng ngược chiều có ghi ở `s05-01`, nhưng không nói hiệu ứng nào làm $p$ giảm, hiệu ứng nào làm $p$ tăng. |
| $k^*=\beta\ln2$, $p(k^*)=2^{-k^*}$ (`s05-02`) | "Tại $k^*$, nửa mảng là bit 1." | Không có câu nối "nửa mảng bit 1, nên mỗi bit thử lọt với xác suất 1/2, nên $p=(1/2)^{k^*}$". Cũng không có bước "$e^{-k/\beta}=1/2$ cho $k=\beta\ln2$". Chỉ đoán được (`s05-02`). |
| $\ln p(k)=-\beta\,g(\theta)$, $g(\theta)=\ln\theta\cdot\ln(1-\theta)$ (`s05-03`) | Đổi biến, đối xứng, đơn điệu, trở lại $k$. | $\theta$ đo gì, $g$ đo gì, và vì sao $\ln p=-\beta g$ (thiếu $k=-\beta\ln\theta$): **không rút ra được từ trang chiếu** (`s05-03`). H16 là một đường cong trừu tượng, không nối với số nào của $\beta=8$. |
| $\beta^*=\ln(1/p_0)/(\ln2)^2$ (`s05-04`) | "$\ln(1/p_0)$ lớn khi $p_0$ nhỏ" chỉ nói chiều tăng giảm. "$(\ln 2)^2$: từ $k^*$" không nói lấy từ $k^*$ bằng cách nào. | Vì sao lại là $(\ln2)^2$ và mỗi thừa số có nghĩa gì: **không rút ra được từ trang chiếu** (`s05-04`). |
| $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$ (`s05-07`) | Vế phải về 0, nên vòng lặp dừng. | Vì sao có cận này: không rút ra được (`s05-07`). Đây là trang tính đúng nên chấp nhận được, nhưng nên có nửa câu lý do. |
| "Bảo đảm: $p(k)$ là cận dưới…" (`s05-07`) | | Sinh viên dễ hiểu ngược thành "thuật toán bảo đảm $p_{FP}\le p_0$". Thật ra kiểm lại dùng cận dưới, nên muốn bảo đảm phải kiểm cận trên riêng. Mặt trang không nói rõ (`s05-07`). |

**Tóm lại:** sinh viên kể lại được *cái gì* (công thức, các bước) nhưng chưa kể được *vì sao*. Ba chỗ cần sửa trước hết:

1. Ý tưởng "hai số kề" và "$k$ thực khác $k$ nguyên" (`s05-02`, `s05-04`, `s05-05`).
2. Nghĩa của $\theta$, $g$ và $(\ln2)^2$ (`s05-03`, `s05-04`).
3. Chi phí (`s05-05`, `s05-07`).

---

## 2. Kiểm trình tự NT-DSFA-14

Mạch 5 là cải tiến của bộ lọc Bloom, nên đi vòng rút gọn: **ý tưởng → mã giả → độ phức tạp**. Mạch có thêm trang chứng minh và trang tính đúng; việc này hợp lệ vì có kết quả chính.

| Yêu cầu | Trang | Tình trạng |
|---|---|---|
| Giới hạn mở cải tiến | `s05-01` | Đạt. Nhưng chỉ nêu câu hỏi chọn $k$, không nêu câu hỏi định cỡ (ghi chú mở §5 bằng **hai** dạng bài toán). |
| Tính chất (có chứng minh) | `s05-02`, `s05-03`; `s05-04` | Đạt về nội dung. **Nhãn bước lệch**: `s05-02` ghi "bước 5", `s05-03` ghi "bước 8", `s05-04` ghi "bước 9", `s05-05` ghi "bước 6", `s05-07` ghi "bước 8", nên thứ tự nhãn là 5 → 8 → 9 → 6 → ▶ → 8 → 10. Thực chất `s05-02`/`s05-03` là tính chất và chứng minh (bước 4) làm nền cho CHỌN-K, còn `s05-04` là tính chất của bài toán ngược (bước 4). Nên ghi nhãn lại cho khớp. |
| **Ý tưởng** của CHỌN-K | không có | **Lệch.** Hệ quả 08.29 (hàm giảm rồi tăng, nên chỉ cần so hai số nguyên kề) chỉ ở ghi chú diễn giả. Dòng thay số $p(5)$, $p(6)$ ở `s05-02` có mặt nhưng không có kết luận "chọn 6". |
| **Ý tưởng** của ĐỊNH-CỠ-BLOOM | không có | **Lệch.** `s05-04` → `s05-05` nhảy thẳng từ mệnh đề sang listing. Câu "$\beta^*$ chỉ đủ cho $k$ thực; làm tròn lên, chọn $k$ nguyên, kiểm lại, thiếu thì tăng" không có trên mặt trang. |
| Mã giả (hàm con có tên, được gọi lại) | `s05-05` | Đạt: ĐỊNH-CỠ-BLOOM gọi CHỌN-K, nhãn ▷ khớp nhãn fragment. Lệch nhỏ: "Đầu ra: $\beta$ nguyên nhỏ nhất, $n$, $k$" nhưng listing trả $(n,k)$. |
| Chạy tay ngay sau mã giả, hiện dần | `s05-06` | Đạt về vị trí. **Lệch quy ước chung (mục 2 của `storyboard-chung.md`, NT33):** "Lời giải:" phải là fragment cuối, nhưng ở đây "Lời giải" là lượt 4 và hàng vòng hai là lượt 5. Hàng "kiểm lại" của $p_0=0{,}01$ cũng thiếu kết quả $n=10^{10}$ bit (1,25 GB), là chỗ nối với câu hỏi trung tâm. |
| Cài đặt | — | Đúng quy tắc: vòng rút gọn được bỏ, đã chuyển sang ghi chú diễn giả. |
| **Độ phức tạp** | không có | **Lệch.** Vòng rút gọn bắt buộc có độ phức tạp. Quyết định của `s05-05` đưa chi phí vào ghi chú diễn giả. Thiếu chi phí mỗi vòng, số vòng, tốt nhất/xấu nhất, bộ nhớ. |
| Đánh giá: bất biến và cách giữ | `s05-07` | **Lệch một phần.** Có hai ý ("Nhỏ nhất", "Kiểm lại") nhưng không phát biểu bất biến "mọi số nguyên nhỏ hơn $\beta$ đang thử đều không đạt", cũng không nói nó đúng lúc đầu và được giữ khi tăng $\beta$. |
| Bài tập cuối mạch | `s05-08` | Đạt vị trí. Bài chỉ luyện CHỌN-K, không luyện ĐỊNH-CỠ-BLOOM (thuật toán chính của mạch). Lời giải thiếu ý chốt "gấp khoảng 10 lần". |
| Ứng dụng nêu một lần ở mạch 1 | — | Đạt: mạch 5 không lặp Cassandra hay `bloom_filter_fp_chance`. Không cần thêm. |

---

## 3. Góp ý theo trang

Không đề xuất thêm trang: mạch giữ 9 trang, phần giảng giữ 72. Mọi chữ thêm vào đều kèm chỗ cắt. Số đếm phải đo lại bằng `deck_lint.py`.

### `s05-01` — nêu đủ hai câu hỏi, nói rõ chiều của từng hiệu ứng

- Đổi dòng số "$\beta=8$: $p(1)\approx…$" thành **công thức hiển thị** (không bị đếm). Số chữ được giải phóng dùng cho dòng mới: "**Hai câu hỏi:** $\beta$ cho trước, chọn $k$ nào? $p_0$ cho trước, cần $\beta$ bao nhiêu?"
- Viết lại dòng hai hiệu ứng thành: "Thêm hàm băm: thêm một bit phải là 1, $p$ giảm; nhưng mảng đầy hơn, $p$ tăng."
- Sửa H15 (xem mục 4): vẽ thêm đường mật độ bit 1 để thấy mật độ chạm 1/2 đúng tại $k^*$.

### `s05-02` — nối "nửa mảng bit 1" với $2^{-k^*}$ và nêu ý tưởng CHỌN-K

- Dòng thay số thêm $p(k^*)=2^{-5{,}545}\approx0{,}02142$ (Ví dụ 08.17). Đây là dòng hiển thị, không bị đếm. Số này cần sẵn cho `s05-06`.
- Dòng Trực quan: "**Trực quan.** Tại $k^*$, nửa mảng là bit 1: mỗi bit thử lọt với xác suất 1/2, nên $p=2^{-k^*}$."
- Thêm một dòng ý tưởng của CHỌN-K (Hệ quả 08.29): "$k$ phải nguyên: $p$ giảm rồi tăng, nên chỉ so $\lfloor k^*\rfloor=5$ với $\lceil k^*\rceil=6$; chọn 6."
- Số đếm hiện là 30, trang chữ có trần 40, nên còn chỗ.
- Tùy chọn: đổi tiêu đề thành câu khẳng định, ví dụ "Số hàm băm tối ưu làm nửa mảng là bit 1".

### `s05-03` — cho $\theta$ và $g$ một nghĩa

- Bước 1: "*Đổi biến:* $\theta=e^{-k/\beta}$ là tỷ lệ bit 0, $k=-\beta\ln\theta$." Công thức hiển thị viết đủ chuỗi $\ln p=k\ln(1-\theta)=-\beta\,\ln\theta\cdot\ln(1-\theta)=-\beta\,g(\theta)$ để sinh viên kiểm từng dấu bằng.
- Bước 2: "*Đối xứng:* đổi vai bit 0 và bit 1, $g$ không đổi." Đây là cách nói trực quan của $g(\theta)=g(1-\theta)$.
- Bước 4 chuyển vào công thức hiển thị: $\theta=\tfrac12\Rightarrow k^*=\beta\ln2$.
- Sửa "Việc của sinh viên". Câu hiện tại ("vì sao đối xứng cho điểm cực đại tại 1/2") gieo hiểu lầm, vì riêng đối xứng thì hàm vẫn có thể có hai đỉnh. Nên sửa thành: "chỉ trên hình: đối xứng và tăng ở nửa trái, nên đỉnh nằm ở 1/2".
- Trang có hình, trần 30, hiện đã 28. Để bù chữ thêm, chuyển "*Trở lại $k$*" vào công thức hiển thị và rút gọn bước 3 thành "*Đơn điệu:* $g$ tăng trên $(0,1/2]$ (hình)".

### `s05-04` — nói rõ bài toán ngược và giải thích $(\ln2)^2$

- Dòng đầu: "Cho $m$ khóa và tỷ lệ dương giả mục tiêu $p_0$; tìm $\beta$ nhỏ nhất."
- Thêm một dòng hiển thị suy từ `s05-02`: $p(k^*)=2^{-k^*}\le p_0 \iff k^*=\beta\ln2\ge\log_2(1/p_0)$. Từ đó có $\beta^*=\dfrac{\overbrace{\log_2(1/p_0)}^{(1)}}{\underbrace{\ln2}_{(2)}}=\dfrac{\ln(1/p_0)}{(\ln2)^2}$.
- Chú giải mới: "(1) số bit thử cần, mỗi bit lọt 1/2" và "(2) $1/\ln2\approx1{,}44$ bit mỗi khóa cho một hàm băm". Câu sau là nghĩa của $k^*=\beta\ln2$.
- Thay số: $p_0=0{,}01$: $\log_2100\approx6{,}64$ bit thử, $\times1{,}44\approx9{,}585$.
- Giữ dòng "Giảm $p_0$ mười lần thêm khoảng 4,8 bit". Nó giờ tự suy được: $\log_2 10\approx3{,}32$ và $3{,}32\times1{,}44\approx4{,}8$.
- Hai số 1,44 và 6,64 là phép biến đổi đại số của công thức trong ghi chú. Cần ghi vào mục 9 (tính lại) theo P1.

### `s05-05` — câu ý tưởng trước listing, độ phức tạp sau listing

- Trên listing (chữ ngoài `<pre>`, số đếm hiện 12 trên trần 40): "$\beta^*$ đủ cho $k$ thực; $k$ phải nguyên, nên làm tròn $\beta$ lên, chọn $k$, kiểm lại, thiếu thì tăng $\beta$."
- Dưới listing: "**Chi phí:** mỗi vòng hai lần tính $p$ và một phép so, $O(1)$; số vòng $\beta-\lceil\beta^*\rceil+1$ (hai ví dụ: 1 và 2 vòng)." Lấy từ mục "Chi phí" của Thuật toán 08.32.
- Có thể thêm "xấu nhất 3 vòng". Từ mục "Dừng": mọi $\beta\ge\lceil\log_2(1/p_0)\rceil/\ln2\le\beta^*+1{,}44$ đều đạt, nên vòng lặp dừng chậm nhất ở $\lceil\beta^*\rceil+2$. **Ghi chú hiện chưa viết hệ quả này.** Nếu muốn đưa lên trang, phải bổ sung vào ghi chú trước (P1).
- Sửa "Đầu ra" cho khớp giá trị trả: "**Đầu ra:** $n=\beta m$ với $\beta$ nguyên nhỏ nhất đạt, và $k$."

### `s05-06` — thấy khe hở giữa $k$ thực và $k$ nguyên; Lời giải là fragment cuối

- Đổi thứ tự fragment: lượt 4 là hàng vòng hai, **lượt 5** là "Lời giải:". Câu lời giải: "**Lời giải:** tăng lên $\beta=9$; ở $\beta=8$ chỉ $k$ thực đạt ($0{,}02142$), $k=6$ cho $0{,}021577>0{,}0215$." Sửa bảng mạch cho khớp ("fragment 5").
- Ô kiểm lại của $p_0=0{,}01$: "$0{,}008194\le0{,}01$: trả $n=10^{10}$ bit (1,25 GB), $k=7$". Câu hỏi hoặc tiêu đề cột ghi $m=10^9$. Như vậy trang trả lời luôn câu hỏi của mạch về bộ lọc thư.
- Thêm hình H22 (mục 4) dạng `handrun-stack`, lớp hiện cùng lượt "kiểm lại". Trang có hình nên trần là 30, nhưng số đếm hiện là 35. Để về dưới 30: ô bảng chỉ đếm từ có chữ, nên rút gọn các ô thành nhãn ngắn và rút câu hỏi thành "**Câu hỏi:** $p_0=0{,}0215$: $\beta=8$ đủ không?".

### `s05-07` — phát biểu bất biến, sửa câu "Bảo đảm"

Đề xuất mặt trang (khoảng 48 âm tiết, cần đo lại):

1. "*Bất biến:* mọi số nguyên nhỏ hơn $\beta$ đang thử đều không đạt."
2. "*Lúc đầu:* $\beta<\beta^*$ thì $p(k)>p_0$ với mọi $k$ thực (Mệnh đề 08.31)."
3. "*Khi tăng $\beta$:* kiểm lại chỉ bác khi không $k$ nguyên nào đạt (Hệ quả 08.29)."
4. "*Điều kiện dừng:* với $\beta\ge2$, $p(k)\le2^{-\lfloor\beta\ln2\rfloor}$, về 0."
- "**Lưu ý:** kiểm lại dùng $p(k)$, cận *dưới* của $p_{FP}$; muốn bảo đảm phải kiểm cận trên: $p_{FP}\le0{,}008229<0{,}01$."

Chữ "Bảo đảm:" hiện tại gợi ý sai rằng thuật toán tự bảo đảm $p_{FP}\le p_0$. Chi phí đã chuyển sang `s05-05`, nên trang này còn chỗ cho bất biến.

### `s05-08` — chốt ý và nối sang mạch 6

- Lời giải (a) thêm "gấp khoảng 10 lần $0{,}0216$" (có trong ghi chú).
- Lời giải (b) thêm nửa câu: "chọn lại $k$ chỉ còn $0{,}1469$; mảng đã xây không đổi cỡ được." Câu này dẫn sang 5 → 6.
- Tùy chọn: dòng "Việc của sinh viên" ở `s05-04` đã luyện định cỡ với $p_0=0{,}001$ (đáp án: $\beta=15$, $k=10$). Nên giữ việc đó để mạch có một bài luyện ĐỊNH-CỠ-BLOOM.

---

## 4. Hình đề xuất

**H15 sửa (`s05-01`, `fpr-curve-slide.svg`)**

- Giữ đường $p(k)$ cho $\beta=8$, $k=1..10$.
- Thêm trục phải "mật độ bit 1" và đường $1-e^{-k/8}$ (nét chấm, màu `term-b`): đi từ 0,12 ở $k=1$, qua 0,5 ở $k^*\approx5{,}545$, tới 0,71 ở $k=10$.
- Chấm giao đường mật độ với vạch $k^*$ mang nhãn "nửa mảng 1".
- Giữ hai nhãn vùng "thêm bit thử" và "mảng đầy hơn". Tổng cộng 7 nhãn.
- Khẳng định trên hình: dương giả đáy đúng lúc mật độ bằng 1/2. Hình này nối luôn lead `s05-00` với dòng Trực quan của `s05-02`.

**H16 sửa (`s05-03`, `g-doi-xung-slide.svg`)**

- Trục ngang đổi nhãn thành "θ: tỷ lệ bit 0".
- Thêm trục phụ phía trên ghi $k$ ứng với $\beta=8$: $\theta\approx0{,}88\leftrightarrow k=1$, $\theta=0{,}5\leftrightarrow k\approx5{,}5$, $\theta\approx0{,}29\leftrightarrow k=10$. Có mũi tên "k tăng" chỉ sang trái.
- Đánh dấu ba điểm này trên đường $g$: $g\approx0{,}268$, $0{,}480$, $0{,}422$. Ghi chú cạnh hình: "$g$ cao ↔ $p$ thấp" (vì $\ln p=-8g$; ví dụ $-8\cdot0{,}268=-2{,}14$ cho $p(1)\approx0{,}1175$).
- Hình trừu tượng giờ thành ảnh gương của H15.

**H22 mới (`s05-06`, `khe-k-nguyen-slide.svg`, một lớp fragment)**

- Phóng to đường $p(k)$ của $\beta=8$ quanh đáy, $k$ từ 4 tới 7.5. Chấm tại $k=4$ (0,0240), $k=5$ (0,021679), $k=6$ (0,021577), $k=7$ (0,0229). Chấm rỗng tại $k^*$ với nhãn "k thực: 0,02142".
- Đường ngang nét đứt "$p_0$ = 0,0215".
- Tô nền đoạn trục $k$ nơi đường cong nằm dưới $p_0$, khoảng $(5{,}22;\,5{,}88)$ theo phép tính của tôi; cần tính lại bằng `p_xap_xi` và ghi vào mục 9. Nhãn đoạn tô: "không số nguyên".
- Khẳng định trên mặt trang: "Chỉ $k$ thực trong một khoảng hẹp đạt; không $k$ nguyên nào đạt."
- Đây là hình giúp sinh viên tự kể được vì sao ĐỊNH-CỠ-BLOOM cần bước kiểm lại và vòng tăng $\beta$.

---

## 5. Ngân sách trang

- Không thêm, không bỏ trang. Mạch 5 giữ 9 trang, phần giảng giữ 72/72.
- Chữ thêm được bù như sau:
  - `s05-01`: dòng số thành công thức hiển thị.
  - `s05-03`: bước 4 vào công thức hiển thị, bước 3 rút gọn.
  - `s05-06`: rút câu hỏi và ô bảng.
  - `s05-07`: chi phí chuyển sang `s05-05`.
- Số hình của mạch tăng từ 2 lên 3 (thêm H22). Sau khi sửa phải đo lại `s05-03` và `s05-06` với trần 30.

---

## 6. Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ chỉ từ mặt trang, nên "Ý đồ của mạch" và "Hiểu trực quan thuật toán" không được từ 9 trở lên. Ý 3 cũng chưa đủ ($\theta$, $g$, $(\ln2)^2$), nên "Liên kết ví dụ–toán" cũng không được từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
