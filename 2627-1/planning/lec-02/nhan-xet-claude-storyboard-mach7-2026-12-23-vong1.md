# Nhận xét của Claude CLI (thay Codex): storyboard mạch 7 "— Nhóm hàng–nhóm cột và hai công việc với khối vuông", Bài 02 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-02/storyboard.md` tại `1342335` cộng thay đổi chưa commit.
- Điểm: Ý đồ của mạch 7,0; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 7,5; Trực quan hóa 6,5; Liên kết ví dụ–toán 6,5; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 7,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 7 "— Nhóm hàng–nhóm cột và hai công việc với khối vuông", Bài 02: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Báo cáo rà storyboard mạch 7 (Bài 02): Nhóm hàng–nhóm cột và hai công việc với khối vuông

Tôi đã đối chiếu `storyboard-mach.md` với `storyboard-chung.md` và §7 của `ghi-chu.md`, và tính lại mọi số trên mặt trang. Các số đều đúng: 64/128, 2·10⁸, 3·10⁷, 96, 4/3, 8N²/9, các tích 5, 14, …, 32 và các tổng 19, 22, 43, 50. Các vấn đề dưới đây nằm ở cách trình bày và trình tự, không nằm ở số liệu.

---

## 1. Kể lại như sinh viên (chỉ dựa vào "Mặt trang" và hình dự kiến)

### 1.1 Ý đồ của phần này

Mạch 6 nhân hai ma trận bằng một công việc. Cách đó gửi quá nhiều cặp: H = 2·10⁹ khi N = 1000 (`s07-01`). Phần này tìm cách gửi ít hơn. Bước đầu là cho mỗi reducer tính cả một khối ô thay vì một ô. Sau đó phần này chứng minh rằng mọi thuật toán một công việc không thể gửi ít hơn một mức nhất định. Bước cuối là chia việc thành hai công việc để xuống dưới mức đó, rồi so ba thuật toán.

**Không rút ra được từ trang chiếu (`s07-01`):** vì sao reducer được phép nhận nhiều giá trị hơn. Ở đầu mạch, sinh viên không biết bài toán thật là "**cho trước q** (bộ nhớ của một reducer), làm H nhỏ nhất". Con số q = 2·10⁴ chỉ xuất hiện lần đầu ở `s07-04`, tức trang thứ tư của mạch. Vì vậy bản kể ở mức "giảm H" đúng, nhưng sinh viên không thấy được đánh đổi giữa q và ρ.

### 1.2 Từng phương pháp

**(a) Nhóm hàng–nhóm cột (`s07-01` → `s07-03`)**

- **Ý tưởng:** gom các hàng của A thành g nhóm và các cột của B thành g nhóm. Mỗi reducer tính khối ô nằm ở giao của một nhóm hàng và một nhóm cột.
- **Cách chạy:**
  - Map gửi mỗi phần tử của A tới g reducer: các reducer có nhóm hàng của nó, mỗi reducer ứng với một nhóm cột.
  - Map làm tương tự với mỗi phần tử của B.
  - Mỗi reducer lấy từng ô trong khối, lấy hàng và cột tương ứng, rồi gọi lại phép tích vô hướng của mạch 6.
- **Vì sao giải được vấn đề:** mỗi phần tử chỉ có g bản sao thay cho N bản sao (hình: 2 thay cho 4).
- **Khác mạch 6 ở đâu:** khóa là cặp nhóm, không còn là một ô.
- **Không rút ra được (`s07-01`):** *vì sao* tính chung một khối lại tiết kiệm. Ghi chú có câu "4 ô dùng chung 4N giá trị thay vì 8N" nhưng câu này không có trên mặt trang và không có trong hình.
- **Không rút ra được (`s07-03`):** cái giá phải trả là reducer nhận nhiều hơn. Lý do q = 2N²/g ("N/g hàng và N/g cột, mỗi hàng N giá trị") không có trên mặt trang.
- **Không rút ra được (`s07-03`):** cách *chọn g* khi biết q, tức g = 2N²/q. Trang tiêu đề hứa mục tiêu này, nhưng công thức không được viết ra. Bảng ở `s07-09` cho giá trị g mà không nói từ đâu ra.

**Cận dưới cho một công việc (`s07-04`)**

- **Ý tưởng:** một reducer nhận q giá trị thì chỉ phủ được một số ô có hạn. Muốn phủ đủ N² ô thì phải có đủ nhiều bản sao.
- **Ba bước:**
  1. Muốn tính một ô thì phải có trọn hàng và trọn cột của ô đó.
  2. Có s hàng và t cột thì phủ được s·t ô, và s + t bị chặn bởi q/N.
  3. Cộng trên mọi reducer rồi suy ra ρ ≥ 2N²/q.
- **Không rút ra được (bước 2):** vì sao st ≤ q²/(4N²). Trang không nói "tích lớn nhất khi s = t".
- **Không rút ra được (`s07-04` → `s07-05`):** vì sao cận dưới dẫn sang hai công việc. Trang dừng ở "nhóm hàng–cột đạt đúng cận này". Hai ý không có trên mặt trang:
  - câu nối "muốn ít hơn thì phải dùng hơn một công việc";
  - lý do sâu hơn: cận dựa vào bước 1 (một phần hàng vô dụng), còn tổng bộ phận làm cho một phần hàng trở nên có ích.

**(b) Hai công việc với khối vuông (`s07-05` → `s07-08`)**

- **Ý tưởng:** nhóm cả chỉ số j. Mỗi reducer chỉ nhận một khối vuông của A và một khối vuông của B, rồi tính một tổng bộ phận. Công việc thứ hai cộng các tổng bộ phận của cùng một ô.
- **Cách chạy:**
  - Map của công việc 1 gửi mỗi phần tử tới g reducer có khóa ba thành phần.
  - Reduce tính tổng bộ phận cho từng ô của khối.
  - Map của công việc 2 chuyển nguyên từng cặp; Reduce của công việc 2 cộng theo ô.
- **Khác (a) ở đâu:** khóa có ba thành phần, reducer nhận khối thay cho trọn hàng và trọn cột, và cần thêm một công việc.
- **Không rút ra được (`s07-06`):** vì sao kết quả đúng. Ý "ô (i,k) nhận g tổng bộ phận, đủ N số hạng" không có dòng nào nói ra, trong khi `s07-02` có dòng tương ứng.
- **Không rút ra được (`s07-07`):** trong ví dụ chạy tay, mỗi khối chỉ có một phần tử. Vì thế "tổng bộ phận" chỉ là một tích, và sinh viên không thấy tổng bộ phận là *tổng* của nhiều số hạng. Bước Map cũng không được chạy: không thấy phần tử nào đi tới reducer nào.
- **Không rút ra được (`s07-07`, `s07-08`):** hai công việc trên ví dụ 2×2 gửi 24 cặp, nhiều hơn 16 cặp của mạch 6. Không trang nào nói phải so ở cùng q. Sinh viên dễ kết luận sai rằng hai công việc tệ hơn.

### 1.3 Từng công thức

| Công thức (trang) | Sinh viên kể được | Không rút ra được |
|---|---|---|
| γ(i) = ⌈ig/N⌉ (`s07-01`) | số thứ tự nhóm của hàng i | không có bảng nhỏ minh họa i = 1…4 ↦ 1, 1, 2, 2 |
| ρ = g, q = 2N²/g, H = 2gN² = 4N⁴/q (`s07-03`) | ρ = g đọc từ Map; "gấp đôi q thì H giảm một nửa" | q = 2N²/g có từ đâu; H = ρ·2N² (mặt trang không nhắc 2N² phần tử); g = 2N²/q |
| ρ ≥ 2N²/q (`s07-04`) | ba bước đánh số | bất đẳng thức AM–GM ở bước 2 |
| x_{iĵk}, (AB)_{ik} = Σ x (`s07-05`) | tổng bộ phận theo nhóm ĵ, rồi cộng các nhóm | không có số hạng cụ thể (ví dụ x_{1 2̂ 1} = a₁₃b₃₁ + a₁₄b₄₁) |
| H₁ + H₂ = 2gN² + gN² = 3√2N³/√q, q = 2N²/g² (`s07-08`) | (1) công việc 1, (2) công việc 2 | vì sao H₂ = gN² (mỗi ô nhận g tổng); vì sao q = 2N²/g² (hai khối, mỗi khối (N/g)²); vì sao bỏ được lượng đọc Y₁ (giả thiết Map 2 chạy tại chỗ) |
| tỷ số (2√2/3)·N/√q (`s07-09`) | > 1 khi q < 8N²/9 | đủ |

**Kết luận phần kể lại:** ý 1 và ý 2 kể được ở mức thủ tục, nhưng thiếu hai mắt xích "vì sao": vì sao gom khối thì tiết kiệm, và vì sao cần hai công việc. Ý 3 hụt ở q và H₂ của cả hai thuật toán.

---

## 2. Kiểm trình tự NT-DSFA-14

Bài toán, ví dụ và ứng dụng của nhân hai ma trận đã nêu ở mạch 1 (`s01-11`). Thuật toán chính đi vòng đầy đủ ở mạch 6. Mạch 7 gồm hai cải tiến, nên mỗi cải tiến chỉ cần vòng rút gọn: ý tưởng, mã giả, độ phức tạp.

| Bước | Trang | Nhận xét | Lệch |
|---|---|---|---|
| Giới hạn mở cải tiến 1 | `s07-01` dòng mở | có H = 2·10⁹ | **Lệch nhẹ:** thiếu q cho phép, nên giới hạn chưa thành bài toán tối ưu "cho q" |
| Ý tưởng (a) | `s07-01` | có hình | thiếu lý do tiết kiệm (4N thay cho 8N) |
| Mã giả (a) | `s07-02` | gọi lại REDUCE-TÍCH-VÔ-HƯỚNG, có dòng tính đúng | đạt |
| Chạy tay (a) | — | vòng rút gọn không bắt buộc | đạt |
| Độ phức tạp (a) | `s07-03` | chỉ có ρ, q, H | **Lệch:** thiếu thời gian (vẫn N³ phép nhân, chia cho g² reducer) và cái giá về song song (g² reducer thay cho N²); thiếu g = 2N²/q |
| Tính chất của bài toán (cận dưới) | `s07-04` | đặt sau (a), có ý tưởng chứng minh | **Lệch về vai trò:** trang này vừa là đánh giá vừa là giới hạn mở cải tiến 2, nhưng chức năng mở không được nói ra, nên "cải tiến lặp lại từ ý tưởng" bị đứt. Bước 3 viết sẵn lời giải Bài tập 02.5, **trùng `s07-10`** |
| Ý tưởng (b) | `s07-05` | có công thức và hình | thiếu câu nối với cận dưới |
| Mã giả (b) | `s07-06` | gọi lại REDUCE-KHỐI, REDUCE-CỘNG | **Lệch:** không có dòng tính đúng hay chi phí tính toán dưới listing (chỉ ≈ 12/40 chữ, còn chỗ) |
| Chạy tay (b) | `s07-07` | thêm ngoài vòng rút gọn (chấp nhận được) | **Lệch quy ước fragment:** fragment chưa theo tên thủ tục, thiếu MAP-KHỐI-VUÔNG; ví dụ suy biến |
| Độ phức tạp (b) | `s07-08` | có H₁ + H₂ | **Lệch:** thiếu giả thiết "Y₁ không truyền lại" (ghi chú tính đủ C thì N = 4, q = 8 hòa nhau ở 160); thiếu N³ phép nhân, g³ reducer, N²(g−1) phép cộng |
| Tốt nhất / xấu nhất / trung bình | — | chi phí không phụ thuộc giá trị phần tử (ma trận đặc) | thiếu, chỉ cần một vế câu |
| Cài đặt | — | vòng rút gọn không bắt buộc, không có mã trên trang | đạt; giả thiết Map 2 chạy tại chỗ thuộc phần độ phức tạp, xem dòng trên |
| Ứng dụng | — | chỉ ở mạch 1 | đạt (BlockMatrix chỉ nên nhắc ở ghi chú diễn giả) |
| So sánh, câu hỏi của mạch | `s07-08`, `s07-09` | đúng NT33 | nhãn hàng 1 của bảng sai (xem mục 3) |
| Bài tập cuối mạch | `s07-10` | 02.5 | bị lộ lời giải ở `s07-04` |

---

## 3. Đề xuất theo trang (ưu tiên giảm dần)

### P1. Nêu rõ "vì sao cần hai công việc" (`s07-04`, `s07-05`)

- **`s07-04`, bước 3:** chỉ giữ "Phủ đủ N² ô: Σ q_ω² ≥ 4N⁴", rồi viết công thức ρ ≥ 2N²/q kèm "(bước cuối: Bài tập 02.5)". Bỏ "vì q_ω² ≤ q·q_ω và Σq_ω = 2N²ρ", khoảng −8 đơn vị đếm. Cách này trả lại `s07-10` đúng vai bài tập và khớp ghi chú (NX 02.39 để bước cuối cho bài tập).
- **`s07-04`, bước 2:** thêm "(tích lớn nhất khi s = t)", khoảng +4. Tổng số đếm vẫn ≤ 50.
- **`s07-05`:** thay dòng đầu bằng "Bỏ bước 1 của cận dưới: nhóm thêm j, reducer chỉ nhận một khối của A, một khối của B." Số đếm giữ khoảng ≤ 30.
- **Hình `can-duoi-slide.svg`:** tô viền đậm "trọn hàng i" kèm nhãn "phải trọn hàng" để bước 1 thành điểm tựa thị giác mà `s07-05` gọi lại.

### P2. Để sinh viên thấy được q và cái giá phải trả (`s07-01`, `s07-03`, `s07-08`)

- **`s07-01`, dòng mở:** "Một công việc: q = 2N, H = 2·10⁹ khi N = 1000; reducer nhận được q = 2·10⁴."
- **`s07-01`, chuyển dòng γ(i):** đưa sang dòng "Đầu vào" của `s07-02` để bù số đếm (`s07-01` ≈ 28 → 30; `s07-02` ≈ 26 → 31).
- **`s07-01`, hình `nhom-hang-cot-slide.svg`:**
  - mũi tên từ hàng 1 của A tới hai reducer (1,1) và (1,2), nhãn "2 bản sao";
  - nhãn tại reducer (1,2): "8 + 8 = 16";
  - ô nhỏ bên cạnh ghi "4 ô riêng: 32" để hiện ra "4N thay cho 8N".
- **`s07-03`, công thức hiển thị (không tính vào số đếm):** thêm vế g = 2N²/q. Thêm underbrace cho q: q = (N/g)·N (2) + (N/g)·N (3), chú giải "(2) nhóm hàng của A; (3) nhóm cột của B".
- **`s07-08`:**
  - thêm g = N√(2/q) vào công thức hiển thị;
  - đổi chú giải thành "(1) mỗi phần tử g bản sao; (2) mỗi ô g tổng bộ phận" (mỗi nhãn 6 âm tiết);
  - thêm "**Giả thiết:** Map công việc 2 chạy tại chỗ, Y₁ không truyền." Để bù chỗ, rút gọn ba phương án của hộp câu hỏi xuống còn ký hiệu, rồi đo lại bằng `deck_lint`;
  - đổi dòng "Trực quan." thành "Gấp 4 lần q thì H giảm một nửa", cho song song với `s07-03`.

### P3. Thêm tính đúng và chi phí tính toán dưới listing

- **`s07-02`:** thêm vào dòng dưới listing "g² reducer; tổng vẫn N³ phép nhân" (≈ 37/40).
- **`s07-06`**, còn nhiều chỗ (≈ 12/40). Thêm dòng dưới listing: "Công việc 2 là REDUCE-CỘNG của đếm từ, khóa (i,k): ô (i,k) nhận g tổng bộ phận, đủ N số hạng. g³ reducer, vẫn N³ phép nhân." Dòng này bù tính đúng, gọi lại mạch 2 và nêu chi phí tính toán.

### P4. Sửa chạy tay `s07-07` cho hết suy biến và theo đúng quy ước fragment

- **Fragment 1, MAP-KHỐI-VUÔNG:** chỉ hiện hàng "Khóa" cùng hàng "nhận", ví dụ (1,1,1): "1, 5". Tô viền a₁₁ = 1 ở hai cột (1,1,1) và (1,1,2), nhãn "2 bản sao", để thấy ρ = g = 2.
- **Fragment 2, REDUCE-TỔNG-BỘ-PHẬN:** hiện hàng "tích". Thêm hàng đầu "ô (i,k)" gộp từng cặp cột (1,1), (1,2) / (2,1), (2,2). Bảng của storyboard đã xếp theo cặp, chỉ thiếu nhãn gộp.
- **Fragment 3, REDUCE-CỘNG:** viết các tổng dưới ngoặc của từng cặp.
- **Fragment 4, đếm:** "H₁ = 16 (8 khóa × 2), H₂ = 8, q = 2; một công việc (`s06-04`): 16 cặp với q = 4: khác q, chưa so được." Câu này chặn đúng hiểu nhầm (A) của `s07-08`.
- **Số hạng thật của tổng bộ phận:** đưa vào hình `s07-05`, xem mục 4. Số đếm `s07-07` lên khoảng 40, cần đo lại. Nếu vượt, bỏ chữ "Ví dụ." ở dòng đầu.

### P5. `s07-09`

- **Sửa nhãn hàng 1:** "một công việc, nhóm" với g = 4 thực ra là thuật toán cơ bản. Ghi "một công việc (g = N)" cho khớp hàng 3.
- **Thay ba hàng N = 1000 bằng biểu đồ log–log** (mô tả ở mục 4). Giữ hai hàng N = 4 làm bảng nhỏ phục vụ lời giải (B). Số đếm giảm.

---

## 4. Hình đề xuất

**H1. `khoi-vuong-slide.svg` (`s07-05`): khối lập phương tích, vẽ lại.** Ý chính là cho (a) và (b) thành *một nhát cắt thêm*.

- **Thành phần:** hình lập phương 4×4×4 vẽ phối cảnh đẳng cự, trục "i (hàng A)", "j", "k (cột B)". Mỗi ô lập phương đơn vị là một tích a_ij·b_jk (64 tích).
- **Hình nhỏ trái, nhãn "nhóm hàng–cột":** khối cắt thành 4 lăng trụ chạy hết trục j. Một lăng trụ được tô, hình chiếu lên mặt (i,j) là dải 2×4 của A, nhãn "8 của A"; lên mặt (j,k) là dải 4×2 của B, nhãn "8 của B"; nhãn chung "q = 16".
- **Hình chính phải, nhãn "khối vuông":** khối cắt thêm theo j thành 8 khối 2×2×2. Khối (1,2,1) được tô; hình chiếu là khối A hàng 1–2 × cột 3–4 và khối B hàng 3–4 × cột 1–2, nhãn "4 + 4", "q = 8".
- **Cột của ô (1,1) dọc trục j:** viền đậm, cắt qua 2 khối. Hai nhãn x_{1 1̂ 1} = a₁₁b₁₁ + a₁₂b₂₁ và x_{1 2̂ 1} = a₁₃b₃₁ + a₁₄b₄₁. Mũi tên "công việc 2" cộng hai giá trị thành (AB)₁₁.
- **Hình đọc ra được:**
  - ρ = g: một phần tử là một đường thẳng đi qua g khối;
  - q: diện tích hai hình chiếu;
  - H₂ = gN²: mỗi cột dọc j cắt qua g khối.
- **Phương án dự phòng** nếu phối cảnh khó đọc ở chữ 18 px: vẽ phẳng, đặt A bên trái, B phía trên, lưới AB ở giữa, giữ nguyên nhãn và phần tô.

**H2. Biểu đồ H theo q (`s07-09`, cột trái 50 %).**

- **Trục:** cả hai trục log, N = 1000. Trục ngang q từ 2·10³ tới 2·10⁶, trục dọc H từ 10⁶ tới 10¹⁰.
- **Đường "một công việc" (cũng là cận dưới):** đi từ (2·10³; 2·10⁹) tới (2·10⁶; 2·10⁶), nhãn "dốc −1". Vùng dưới đường tô nhạt, nhãn "không với tới".
- **Đường "hai công việc":** đi từ (2·10³; 9,5·10⁷) tới (2·10⁶; 3·10⁶), nhãn "dốc −½".
- **Điểm và nét đánh dấu:**
  - nét đứt dọc tại q = 2·10⁴, chấm 2·10⁸ và 3·10⁷;
  - giao điểm tại q ≈ 8,9·10⁵, H ≈ 4,5·10⁶, nhãn "q = 8N²/9".
- Chữ cạnh đường hay nhãn kèm chữ, không chỉ dựa vào màu.
- **Hình đọc ra được:** "H giảm theo q" so với "H giảm theo √q", hai công việc vượt cận dưới, và lời giải (B) đọc thẳng ra từ hình.

Chỉnh nhỏ cho hai hình hiện có: `nhom-hang-cot-slide.svg` theo P2, `can-duoi-slide.svg` theo P1.

---

## 5. Ngân sách trang

Mọi đề xuất đều sửa tại chỗ. Mạch 7 giữ **11 trang** và phần giảng giữ **72 trang**, không trang nào được thêm hay bỏ. Hình H2 thay ba hàng bảng ở `s07-09`. Hình H1 thay nội dung `khoi-vuong-slide.svg` hiện có. Các chỗ tăng số đếm đã nêu kèm phần bù; người viết deck đo lại bằng `deck_lint.py --counts`.

---

## 6. Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 6,5 |
| Liên kết ví dụ–toán | 6,5 |
| Cân bằng trực giác–chứng minh | 7 |
| Từ lý thuyết đến thuật toán | 7,5 |
