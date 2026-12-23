# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Nhóm hàng–cột và khối vuông", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `8954d7a` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach7-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Nhóm hàng–cột và khối vuông", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Nhận xét storyboard mạch 7 "Nhóm hàng–cột và khối vuông", Bài 02, bản sau chỉnh sửa

Tôi đã đối chiếu `storyboard-mach.md` với `nhan-xet-truoc.md`, `storyboard-chung.md` và §7 của `ghi-chu.md`, rồi tính lại mọi số. Các số sau đều đúng: 16, 64, 128, 96, 2·10⁸, 3·10⁷, ρ ≥ 100, 8N²/9, 1024 = 4·4⁴ và các tích, tổng 5, 14, …, 50. Có một lỗi nội dung ở `s07-03`: ô "Ra" của hàng REDUCE-KHỐI (mục 3, P1). Mã trang dưới đây viết gọn `s07-xx`, tức `lec02-s07-xx`.

---

## 1. Kể lại như sinh viên (chỉ dựa vào "Mặt trang" và hình dự kiến)

### 1.1 Ý đồ của phần này

Ở mạch 6, nhân hai ma trận bằng một công việc gửi H = 2·10⁹ cặp khi N = 1000, vì mỗi reducer chỉ nhận q = 2N giá trị. Ở đây reducer được nhận tới q = 2·10⁴ giá trị (`s07-01`), nên mạch tìm cách dùng chỗ nhớ đó để mỗi phần tử cần ít bản sao hơn. Mạch đi qua bốn chặng:

1. Nhóm hàng–cột: một công việc, H = 4N⁴/q.
2. Cận dưới: không thuật toán một công việc nào làm tốt hơn.
3. Hai công việc với khối vuông: vượt qua cận đó.
4. Đồ thị H theo q: so ba thuật toán.

**Kể được.** Chỗ hụt duy nhất là câu kết của chặng 2. **Không rút ra được từ trang chiếu (`s07-04`):** câu "muốn H nhỏ hơn 2·10⁸ ở cùng q thì phải dùng hơn một công việc". Trang dừng ở "nhóm hàng–cột đạt cận". `s07-05` mở bằng "Bỏ bước 1 của cận dưới", nên sinh viên phải tự nối ý.

### 1.2 Từng phương pháp

**(a) Nhóm hàng–nhóm cột (`s07-01` → `s07-03`)**

- **Ý tưởng:** một reducer tính cả một khối ô của AB, nên các ô trong khối dùng chung hàng của A và cột của B.
- **Cách chạy:**
  - Map gửi mỗi phần tử của A tới các reducer cùng nhóm hàng với nó, mỗi nhóm cột một reducer. Phần tử của B làm tương tự theo nhóm cột.
  - Mỗi reducer duyệt từng ô trong khối của mình, gom hàng i và cột k, rồi gọi phép tích vô hướng của mạch 6.
- **Vì sao giải được:** mỗi phần tử có 2 bản sao thay cho 4 (hình). Một reducer nhận 16 giá trị thay cho 32 của bốn reducer riêng ("8 + 8 = 16" so với "4 ô riêng: 32").
- **Khác mạch 6:** khóa là cặp nhóm, không còn là một ô.
- **Không rút ra được:**
  - `s07-01`: g là gì. Chữ "g" xuất hiện ("N = 4, g = 2") nhưng không trang nào nói "g là số nhóm". `s07-02` chỉ ghi "thêm g chia hết N". Ký hiệu (î, k̂) cũng xuất hiện ở `s07-01` trước khi được định nghĩa. Lý do là dòng γ đã chuyển sang `s07-02`.
  - `s07-03`: cách chọn g khi biết q (g = 2N²/q). Đây chính là câu trả lời cho "cho phép q = 2·10⁴" ở dòng mở `s07-01`.
  - `s07-03`: hàng REDUCE-KHỐI ghi "Ra: 16 giá trị". Sinh viên sẽ hiểu reducer phát 16 giá trị, trong khi reducer nhận 16 và phát 4 ô.
  - `s07-02`, `s07-03`: g = N quay về thuật toán mạch 6. Bảng `s07-09` dùng nhãn "một công việc (g = N)" mà trước đó chưa nói.

**Cận dưới cho một công việc (`s07-04`)**

- **Ý tưởng:** reducer chỉ dùng được hàng trọn và cột trọn, nên với q giá trị nó phủ được rất ít ô. Muốn phủ đủ N² ô thì cần nhiều bản sao.
- **Ba bước:**
  1. Muốn tính ô (i,k) phải có trọn hàng i và trọn cột k.
  2. Reducer nhận q_ω giá trị phủ nhiều nhất q_ω²/(4N²) ô.
  3. Cộng trên mọi reducer cho Σq_ω² ≥ 4N⁴, rồi suy ra ρ ≥ 2N²/q.
- **Không rút ra được (`s07-04`, bước 2):** vì sao q_ω²/(4N²). Trang không nói rằng s hàng và t cột tốn N(s + t) ≤ q_ω giá trị. Thiếu ràng buộc này thì "khi s = t" không có nghĩa.

**(b) Hai công việc với khối vuông (`s07-05` → `s07-08`)**

- **Ý tưởng:** nhóm thêm cả chỉ số j. Mỗi reducer chỉ nhận một khối của A và một khối của B, rồi tính một tổng bộ phận. Công việc thứ hai cộng các tổng bộ phận của cùng một ô.
- **Cách chạy:**
  - Công việc 1: Map gửi mỗi phần tử tới g reducer có khóa ba thành phần. Reduce dùng lại REDUCE-KHỐI nhưng chỉ trên các j của nhóm ĵ, nên phát ra tổng bộ phận.
  - Công việc 2: Map chuyển nguyên từng cặp. REDUCE-CỘNG cộng g tổng bộ phận của mỗi ô, đủ N số hạng (`s07-06`).
- **Vì sao giải được:** cách này bỏ được bước 1 của cận dưới, vì một phần hàng giờ đã có ích.
- **Khác (a):** khóa có thêm γ(j), reducer nhận khối thay cho trọn hàng và trọn cột, và cần thêm một công việc.
- **Không rút ra được:**
  - `s07-05`, `s07-08`: khối có cỡ (N/g)², nên q = 2N²/g². Hình và chữ không ghi cỡ khối.
  - `s07-07`, `s07-05`: một tổng bộ phận có từ hai số hạng trở lên. Ví dụ chính suy biến, mỗi khối chỉ có một phần tử. Hình `s07-05` chỉ có nhãn ký hiệu «x₁₁̂₁», «x₁₂̂₁», không có số hạng.
  - `s07-07`: reducer (1,2,1) nhận những gì. Fragment 1 chỉ cho a₁₂ đi; b₂₁ không xuất hiện, nên sinh viên không thấy hai phần tử gặp nhau.
  - `s07-08`, `s07-09`: vì sao so H₁ + H₂ mà không tính lượng đọc Y₁. Sinh viên nhớ C = I + H của mạch 1 sẽ thắc mắc. Giả thiết này chỉ nằm ở ghi chú diễn giả. Theo ghi chú, nếu tính đủ C thì N = 4, q = 8 cho hai bên **hòa nhau ở 160**, trong khi bảng `s07-09` cho thấy 128 so với 96.

### 1.3 Từng công thức

| Công thức (trang) | Sinh viên kể được | Không rút ra được từ trang chiếu |
|---|---|---|
| γ(i) = ⌈ig/N⌉ (`s07-02`) | số thứ tự nhóm của hàng i | ví dụ 1, 2, 3, 4 ↦ 1, 1, 2, 2 (`s07-02`, `s07-03`) |
| ρ = g; q = (N/g)N + (N/g)N (`s07-03`) | ρ đọc từ hai hàng Map; q = phần hàng A + phần cột B (chú giải) | — |
| H = 2gN² = 4N⁴/q (`s07-03`) | "gấp đôi q, H giảm nửa" | 2gN² = (2N² phần tử) × (g bản sao); bước thế g = 2N²/q (`s07-03`) |
| Σq_ω² ≥ 4N⁴ ⇒ ρ ≥ 2N²/q (`s07-04`) | bước 1, bước 3 | N(s + t) ≤ q_ω ở bước 2 (`s07-04`) |
| x_{iĵk}, (AB)_{ik} = Σ_ĵ x (`s07-05`) | tổng theo nhóm j, rồi cộng các nhóm | một tổng bộ phận cụ thể (`s07-05`) |
| q = 2N²/g², g = N√(2/q) (`s07-08`) | g suy ra từ q bằng đại số | vì sao q = 2N²/g² (`s07-08`) |
| H₁ + H₂ = 2gN² + gN² = 3√2N³/√q (`s07-08`) | (1) bản sao, (2) tổng bộ phận; `s07-06` có "g tổng bộ phận mỗi ô" | vì sao không cộng lượng đọc Y₁ (`s07-08`, `s07-09`) |
| tỷ số (2√2/3)·N/√q (`s07-09`) | lớn hơn 1 khi q < 8N²/9, đọc được trên đồ thị | — |
| ρ = Σq_ω/(2N²) (`s07-10`) | tổng cặp chia số phần tử | — |

**Kết luận phần kể lại:**
- Ý 1 gần đủ.
- Ý 2 kể được ở mức thủ tục, so với lần trước đã có thêm mắt xích "vì sao tiết kiệm" (hình 16/32) và "vì sao hai công việc" ("Bỏ bước 1"). Vẫn hụt ba chỗ: g là gì, khối cỡ bao nhiêu, và tổng bộ phận thật trông ra sao.
- Ý 3 còn hụt ở H = 4N⁴/q, bước 2 của cận dưới và q của khối vuông.

---

## 2. Đề xuất của lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất trước | Trang | Trạng thái | Đánh giá |
|---|---|---|---|
| Bước 3 chỉ giữ tổng bình phương, bước cuối thành bài tập | `s07-04` | **Đã làm** | Tốt: `s07-10` không còn bị lộ lời giải. |
| Bước 2 thêm "tích lớn nhất khi s = t" | `s07-04` | **Làm một phần** | Có "khi s = t" nhưng thiếu ràng buộc N(s + t) ≤ q_ω, nên vẫn không kể lại được. |
| Dòng nối "Bỏ bước 1 của cận dưới" | `s07-05` | **Đã làm** | Tốt. Ý "nhóm thêm j" chuyển thành nhãn hình, chấp nhận được. |
| Câu "muốn ít hơn thì phải hơn một công việc" | `s07-04` | **Chưa làm** | Chỉ ngầm hiểu qua `s07-05`. |
| Nhãn «phải trọn hàng» | `can-duoi-slide.svg` | **Đã làm** | Hình vẫn là một lưới N×N trơn, chưa có A, B (xem P4). |
| Dòng mở có q cho phép | `s07-01` | **Đã làm** | Tốt: bài toán giờ là "cho q, làm H nhỏ nhất". |
| Chuyển γ sang "Đầu vào" | `s07-02` | **Đã làm** | Có tác dụng phụ: g, î, k̂ trên `s07-01` chưa được định nghĩa. |
| Nhãn hình «2 bản sao», «8 + 8 = 16», «4 ô riêng: 32» | `s07-01` | **Đã làm** | Tốt, mắt xích "vì sao tiết kiệm" đã lên hình. Bố cục hình chưa được mô tả. |
| Thêm g = 2N²/q | `s07-03` | **Chưa làm** | Đây là chỗ hụt chính của ý 3. |
| Underbrace cho q | `s07-03` | **Đã làm** | Tốt. |
| g = N√(2/q); câu Trực quan song song | `s07-08` | **Đã làm** | Tốt. |
| Chú giải "mỗi phần tử / mỗi ô" | `s07-08` | **Làm một phần** | Rút còn "(1) g bản sao; (2) g tổng bộ phận", mất chữ "mỗi phần tử" và "mỗi ô". |
| Giả thiết "Y₁ không truyền" lên mặt trang | `s07-08` | **Không làm** (đưa vào ghi chú diễn giả, lý do số đếm) | Lý do hợp lệ ở `s07-08`, nhưng `s07-09` còn chỗ (P5). |
| Dòng chi phí dưới listing | `s07-02` | **Đã làm, vượt đề xuất** | Thêm cả dòng tính đúng "Ô (i,k) ở đúng reducer (γ(i),γ(k))". |
| Dòng tính đúng dưới listing | `s07-06` | **Đã làm** | Tốt. Thiếu N²(g−1) phép cộng của công việc 2 (nhỏ). |
| Fragment theo tên thủ tục; bảng xếp theo ô; "khác q" | `s07-07` | **Đã làm** | Tốt. Map chỉ có a₁₂, thiếu b₂₁; không thấy khóa reducer. |
| Khử suy biến bằng số hạng thật | `s07-05`, `s07-07` | **Chưa làm** | Nhãn hình chỉ có «x₁₁̂₁», «x₁₂̂₁». |
| Sửa nhãn "một công việc (g = N)"; đồ thị H theo q | `s07-09` | **Đã làm** | Tốt. Nhãn vùng «không với tới» dễ gây hiểu sai (P5). |
| H1 khối lập phương | `khoi-vuong-slide.svg` | **Dùng phương án lùi vẽ phẳng** | Hợp lý, nhưng chưa tô khối và chưa ghi cỡ khối. |
| Tốt nhất / xấu nhất / trung bình | — | **Chưa làm** | Chỉ cần nửa câu. |

**Nhận xét chung:** khoảng ba phần tư đề xuất đã được làm, và được làm gọn, có kiểm số đếm. Phần còn thiếu tập trung vào **các bước suy công thức**: g = 2N²/q, N(s + t) ≤ q_ω, cỡ khối (N/g)². Cả ba đều sửa được bằng **công thức hiển thị**, loại chữ không tính vào số đếm.

---

## 3. Kiểm trình tự NT-DSFA-14

Bài toán, ví dụ và ứng dụng của nhân hai ma trận đã nêu ở mạch 1. Thuật toán chính đã đi đủ vòng ở mạch 6. Hai thuật toán ở mạch này là cải tiến, nên chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp. Chạy tay là phần thêm hợp lệ.

| Bước | Trang | Đúng chỗ? | Lệch còn lại |
|---|---|---|---|
| Giới hạn mở cải tiến 1 | `s07-01` dòng mở | đúng | — |
| Ý tưởng (a) | `s07-01` | đúng | g, î, k̂ chưa định nghĩa |
| Mã giả (a), gọi lại REDUCE-TÍCH-VÔ-HƯỚNG | `s07-02` | đúng | thiếu "g = N là nhân theo ô" để nối với phương pháp trước |
| Chạy tay ngay sau mã giả | `s07-03` | đúng | **lỗi ô "Ra"**; hai phần tử chạy tay không gặp nhau ở reducer được chạy; đặc tả fragment "hàng 1–2 / 3–4" không khớp bảng 3 hàng |
| Độ phức tạp (a) | `s07-02` dòng dưới, `s07-03` | đúng | thiếu g = 2N²/q; thiếu nửa câu tốt nhất = xấu nhất |
| Tính chất của bài toán (cận dưới) | `s07-04` | **lệch có chủ ý:** đặt sau (a), không đặt trước ý tưởng | Chấp nhận được, vì trang này vừa đánh giá (a) đạt tối ưu vừa là giới hạn mở cải tiến 2. Cần nói vai trò mở bằng chữ (thiếu câu nối). |
| Ý tưởng (b) | `s07-05` | đúng, có dòng nối | thiếu cỡ khối, thiếu tổng bộ phận cụ thể |
| Mã giả (b) | `s07-06` | đúng | đánh số dòng "phát" không thống nhất với `s07-02`: ở `s07-06` có số 3, 6, ở `s07-02` là dòng nối không số; vi phạm quyết định #76 |
| Chạy tay (b) | `s07-07` | đúng | ví dụ suy biến; Map thiếu b₂₁ |
| Độ phức tạp (b) | `s07-08` | đúng | q không có nguồn; thiếu N²(g−1) phép cộng; giả thiết Y₁ không ở mặt trang |
| So sánh, lời giải câu hỏi | `s07-09` | đúng NT33 | nhãn vùng đồ thị; thiếu giả thiết |
| Cài đặt | — | vòng rút gọn không bắt buộc | đạt |
| Ứng dụng | — | chỉ ở mạch 1 | đạt |
| Bài tập cuối mạch | `s07-10` | đúng | không ghi số "Bài tập 02.5", trong khi `s07-04` hẹn tới số đó |

Trình tự tổng thể đã khớp NT-DSFA-14. Các lệch còn lại đều là lệch trong trang, không có lệch thứ tự.

---

## 4. Đề xuất theo trang (ưu tiên giảm dần)

Không thêm, không bỏ trang. Mạch 7 giữ 11 trang, phần giảng giữ 72 trang. Mỗi chỗ tăng số đếm có ghi phần bù.

### P1. Sửa chạy tay `s07-03` (lỗi nội dung, và hai phần tử phải gặp nhau)

- Đổi b₂₁ thành **b₂₃**. Với N = 4, g = 2: γ(3) = 2, nên b₂₃ đi tới (1,2) và (2,2). Khi đó a₁₂, đi tới (1,1) và (1,2), và b₂₃ **cùng gặp ở reducer (1,2)**. Đây đúng là reducer đang tô trên hình `s07-01`.
- Viết lại hàng REDUCE-KHỐI (1,2):
  - Vào: "16 giá trị: hàng 1–2 của A, cột 3–4 của B";
  - Ra: "4 ô: (1,3), (1,4), (2,3), (2,4)".
  - Có thể thêm một ô ghi "a₁₂b₂₃ vào ô (1,3)" để sinh viên thấy hai phần tử vừa theo dõi được nhân với nhau. CELL6 không tính ký hiệu.
- Bổ sung công thức hiển thị (không tính số đếm): ρ = g = 2; **g = 2N²/q**; H = ρ·2N² = 2gN² = 4N⁴/q = 64. Ký hiệu "ρ·2N²" gọi lại H = ρ|𝓘| của `s06-05`.
- Sửa đặc tả fragment: "hàng Map (2 hàng) ở fragment 1, hàng Reduce ở fragment 2". Bảng chỉ có 3 hàng dữ liệu.

### P2. Cỡ khối và q của khối vuông (`s07-05`, `s07-08`)

- **`s07-05`, công thức hiển thị:** thêm dòng thứ ba bằng số, không tính số đếm: "N = 4, g = 2: x₁₂̂₁ = a₁₃b₃₁ + a₁₄b₄₁". Sinh viên thấy được tổng bộ phận là *tổng*, và ví dụ chính 2×2 hết suy biến về mặt ý.
- **Hình `khoi-vuong-slide.svg`:**
  - Tô khối A gồm hàng 1–2, cột 3–4 và khối B gồm hàng 3–4, cột 1–2.
  - Gắn nhãn «khối 2×2» cho mỗi khối.
  - Vẽ mũi tên từ hai khối tới ô (1,1) của AB, nhãn «x₁₂̂₁». Mũi tên thứ hai từ khối cột 1–2 của A và khối hàng 1–2 của B, nhãn «x₁₁̂₁».
  - Một ngoặc «công việc 2» gom hai nhãn về (AB)₁₁.
- **`s07-08`:** viết q thành tổng có ngoặc dưới (N/g)² (3) + (N/g)² (4) = 2N²/g², chú giải "(3) khối A; (4) khối B".
  - Sửa chú giải H thành "(1) mỗi phần tử g bản sao; (2) mỗi ô g tổng bộ phận".
  - Phần tăng (khoảng +7) bù bằng cách bỏ dòng "N = 2, g = 2: 16 + 8 = 24" (khoảng −4), vì số này đã có ở fragment 4 `s07-07`. Rút ba phương án của hộp câu hỏi về dạng chỉ ký hiệu (khoảng −3). Đo lại cho ≤ 40.

### P3. Định nghĩa g, î, k̂ và nối với mạch 6 (`s07-01`, `s07-02`)

- **`s07-01`:** đổi thành "Reducer (nhóm hàng î, nhóm cột k̂): một khối của AB." (khoảng +4, ≈ 28/30).
- **Hình `nhom-hang-cot-slide.svg`:** dùng bố cục phẳng thống nhất: A bên trái, B phía trên, lưới AB ở giữa.
  - Vạch chia A thành hai dải ngang, nhãn «nhóm hàng 1», «nhóm hàng 2». Chia B thành hai dải dọc, nhãn «nhóm cột 1», «nhóm cột 2». Thêm nhãn chung «g = 2».
  - Hai mũi tên từ a₁₂ tới hai khối (1,1), (1,2) mang nhãn «2 bản sao».
  - Khối (1,2) tô nền nhạt, nhãn «8 + 8 = 16».
  - Ô phụ «4 ô riêng: 32» giữ nguyên.
  - Nhãn hình ≤ 5 âm tiết và không tính số đếm.
- **`s07-02`, dòng dưới listing:** thêm "g = N là nhân theo ô." (khoảng +5, ≈ 35/40). Dòng này trả lời "khác phương pháp trước ở đâu" và giải thích trước nhãn "(g = N)" ở `s07-09`.

### P4. Bước 2 của cận dưới và câu nối (`s07-04`)

- **Bước 2:** viết lại "Reducer nhận q_ω ≤ q giá trị: s hàng, t cột tốn N(s + t) ≤ q_ω, phủ st ≤ q_ω²/(4N²) ô." Mỗi `$…$` chỉ có một quan hệ, đúng INLINEREL. Chuyển "lớn nhất khi s = t" thành nhãn hình.
- **Bước 3:** thêm vào công thức hiển thị vế đầu Σ_ω q_ω²/(4N²) ≥ N² trước Σq_ω² ≥ 4N⁴.
- **Dòng cuối:** "N = 1000, q = 2·10⁴: ρ ≥ 100, H ≥ 2·10⁸; muốn ít hơn, cần hai công việc." (khoảng +6, ≈ 49/50).
- **Hình `can-duoi-slide.svg`:** dùng cùng bố cục phẳng như P3.
  - A bên trái với s hàng trọn tô đậm, nhãn «s hàng».
  - B phía trên với t cột trọn tô đậm, nhãn «t cột».
  - Trong lưới AB, hình chữ nhật s×t tô nhạt, nhãn «st ô».
  - Một nửa hàng của A tô xám gạch chéo, nhãn «phần hàng: bỏ». `s07-05` sẽ "dùng lại" đúng phần này.
  - Thêm nhãn «lớn nhất khi s = t».

  Ba hình `s07-01`, `s07-04`, `s07-05` cùng một bố cục thì sinh viên thấy ngay ba cách cắt trên cùng một bức tranh.

### P5. Giả thiết so sánh và nhãn đồ thị (`s07-09`)

- **Mặt trang `s07-09`** (≈ 22/30): thêm "**Giả thiết:** Y₁ không truyền lại." (khoảng +5, ≈ 27/30). Ghi chú diễn giả nói rõ: tính đủ C thì N = 4, q = 8 hòa nhau ở 160. Ở N = 1000 hai công việc vẫn ít hơn khoảng 4,8 lần.
- **Nhãn vùng «không với tới»** đổi thành **«ngoài tầm một việc»** (5 âm tiết). Đường "hai công việc" đi xuyên vào vùng này ở bên trái giao điểm, nên nhãn cũ đọc như một mâu thuẫn. Nhãn mới làm phần đường nằm trong vùng thành chính thông điệp: hai công việc vượt được cận.

### P6. Chạy tay `s07-07`

- Dòng "**Ví dụ.**" thêm "mỗi khối một phần tử" (khoảng +4).
- Fragment 1 thêm "b₂₁ tới (1,2,1), (2,2,1)" và "(1,2,1) nhận a₁₂, b₂₁" (khoảng +8, ≈ 37/40). Sinh viên thấy hai phần tử gặp nhau, rồi ở fragment 2 thấy 2·7 = 14 tại ô (1,1), cột ĵ = 2.
- Đổi tiêu đề cột 2–3 thành "reducer (i,1,k)" và "reducer (i,2,k)" để mỗi ô bảng được đọc là một reducer.

### P7. Chi tiết nhỏ

- **`s07-06`:** đánh số dòng "phát" của MAP-KHỐI-VUÔNG như `s07-02`, tức dòng nối không số. Thêm dòng dưới listing "Khác MAP-THEO-NHÓM: khóa thêm γ(j); công việc 2: N²(g−1) phép cộng." (khoảng +9, ≈ 38/40).
- **`s07-10`:** "**Câu hỏi (Bài tập 02.5):**" cho khớp lời hẹn ở `s07-04`. Đặt dòng kiểm Σq_ω² = 4·16² = 4·4⁴ trước "ρ = 2, đúng bằng cận" và gọi nó là "giả thiết đạt dấu bằng".
- **Tốt nhất / xấu nhất / trung bình:** ghi chú diễn giả `s07-03` thêm "chi phí không phụ thuộc giá trị phần tử: tốt nhất = xấu nhất".

---

## 5. Ngân sách trang

Mọi đề xuất đều sửa tại chỗ. Mạch 7 giữ 11 trang, phần giảng giữ 72 trang. Các trang tăng số đếm và phần bù:

| Trang | Hiện tại | Sau sửa (ước) | Trần |
|---|---|---|---|
| `s07-01` | 24 | 28 | 30 |
| `s07-02` | 30 | 35 | 40 |
| `s07-04` | 43 | 49 | 50 |
| `s07-06` | 29 | 38 | 40 |
| `s07-07` | 25 | 37 | 40 |
| `s07-08` | 38 | ≈ 38, có bù | 40 |
| `s07-09` | 22 | 27 | 30 |

Các công thức thêm ở `s07-03`, `s07-04`, `s07-05`, `s07-08` là công thức hiển thị, không tính số đếm. Cần đo lại bằng `deck_lint.py --counts`.

---

## 6. Chấm điểm

Mục Kể lại như sinh viên chưa làm được đầy đủ: còn thiếu g, cỡ khối, bước 2 của cận dưới, H = 4N⁴/q và giả thiết Y₁. Vì vậy hai tiêu chí đầu và "Liên kết ví dụ–toán" chưa được từ 9 trở lên.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 8,5 |
