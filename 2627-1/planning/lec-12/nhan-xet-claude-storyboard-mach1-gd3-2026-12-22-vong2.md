# Nhận xét của Claude CLI (thay Codex): storyboard mạch 1 "— Mở đầu", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `e1f7819` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach1-gd3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 8,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,5; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 1 "— Mở đầu", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này.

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
# Rà storyboard mạch 1 "Mở đầu", Bài 12, bản sau chỉnh sửa

**Tóm tắt.** Bản này đã sửa được chỗ hổng nặng nhất của lần rà trước. Quy tắc "khối liền nhau chung một lần định vị, khối rời thì mỗi khối một lần" nay có trên `s01-06`, tức là trước câu hỏi `s01-07`. Nhờ vậy sinh viên tự giải được câu hỏi của mạch. Trang `s01-04b` có ba làn đặt tên, cùng tính theo ms cho một truy vấn. Trang `s01-09` có hình 12 ô chia 4 khối, nên sinh viên thấy được vì sao chỉ đọc khối 3.

Còn bốn loại chỗ hổng:
- **Số và thuật ngữ chưa có nguồn trên trang:** số "9" ở `s01-04b`; "bộ đệm", "lá", "mức" ở `s01-04b`; giả thiết `takes` nằm liền nhau ở `s01-06`; tập định danh lấy từ đâu ở `s01-09`.
- **Hình chưa ghi rõ khóa trong khối** (`s01-07`), nên sinh viên chưa kể được vì sao tìm nhị phân "sang phải".
- **So sánh chưa ngang nhau:** chỉ làn B+-Tree được dùng bộ đệm (`s01-04b`).
- **Bài toán 1 chưa có ví dụ truy vấn khoảng**, và phần phát biểu bỏ mất thao tác chèn.

---

## Kể lại như sinh viên

*(Chỉ dựa trên mục "Mặt trang" và hình dự kiến.)*

### 1. Ý đồ của phần này

Bảng dữ liệu nằm trên đĩa, chia thành khối. Mỗi khối truyền mất 0,1 ms. Mỗi lần đầu đọc nhảy tới chỗ mới mất 4 ms, bằng 40 lần truyền. Các khối liền nhau chỉ cần một lần định vị (`s01-02`, `s01-06`).

Hệ đăng ký môn học nhận 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms. Quét cả bảng 400 khối tốn 44 ms, tìm nhị phân tốn 36,9 ms, cả hai đều vượt. Vì vậy cần một cấu trúc chỉ ra phải đọc khối nào (`s01-04b`, `s01-05`).

Phần này đi theo các bước: mô hình chi phí → ví dụ ngược trực giác (đọc ít khối hơn mà chậm hơn) → ngân sách 10 ms → bài toán thứ hai (giao các tập điều kiện) → các bài toán này nằm ở đâu trong hệ thật → câu hỏi trung tâm.

→ Kể lại gần đủ. Hai chỗ **không rút ra được từ trang chiếu**:
- **`s01-04b`:** vì sao B+-Tree chỉ đọc 2 khối. Trang dùng "bộ đệm (buffer)", "ba mức trên", "lá" mà không giải nghĩa từ nào.
- **`s01-05`:** truy vấn khoảng. Câu hỏi trung tâm nhắc "khoảng", nhưng trong mạch 1 sinh viên chưa thấy ví dụ truy vấn khoảng nào, chỉ có ký hiệu $lb\le A\le ub$ ở `s01-06`.

### 2. Các phương pháp xuất hiện

**Quét tuyến tính** (`s01-07`, `s01-08`)
- *Ý tưởng:* đọc lần lượt các khối từ đầu cho tới khi gặp bản ghi.
- *Từng bước:* định vị một lần ở khối 1, rồi đọc liền khối 1, 2, 3, 4. Mã 76766 nằm ở khối 4.
- *Vì sao rẻ:* các khối liền nhau nên chỉ định vị một lần (quy tắc ở `s01-06`). Ý này **nay rút ra được**.

**Tìm nhị phân trên khối** (`s01-07`, `s01-08`)
- *Ý tưởng:* mỗi lần đọc khối ở giữa đoạn còn lại rồi bỏ một nửa.
- *Từng bước:* đọc khối 2, sang phải, đọc khối 3, sang phải, đọc khối 4 thì thấy. Đường đi 1–3 có trên hình.
- *Khác quét ở đâu:* đọc ít khối hơn (3 so với 4), nhưng phải so xong mới biết khối kế, nên mỗi khối một lần định vị: 12 ms so với 4 ms. Ý này **rút ra được** (`s01-08`).
- **Không rút ra được từ trang chiếu (`s01-07`):** vì sao ở mỗi vòng lại "sang phải". Hình được ghi "giữ" và mô tả chỉ có "bốn khối, đường quét, đường tìm nhị phân 1–3". Mô tả không nói trên khối có ghi khóa, hay ít nhất `Kmin`–`Kmax`. Thiếu số đó thì sinh viên không thấy được phép so 33456 < 76766.
- **Không rút ra được từ trang chiếu (`s01-04b`):** vì sao tìm nhị phân trên `takes` mất 9 lần đọc. Trang `s01-02` có công thức $\lfloor\log_2 s\rfloor+1$ nhưng không trang nào nối công thức đó với số 400.

**B+-Tree, xem trước** (`s01-04b`)
- Sinh viên chỉ kể được: "giữ phần trên trong bộ đệm nên chỉ đọc 2 khối, 8,2 ms, dưới 10 ms".
- **Không rút ra được từ trang chiếu (`s01-04b`):** bộ đệm là gì, và vì sao khối nằm trong bộ đệm thì không tốn I/O.
- **Câu hỏi sinh viên sẽ tự đặt:** "sao làn quét và làn tìm nhị phân không được dùng bộ đệm?" Trang chưa có câu trả lời.

**Giao các tập định danh** (`s01-09`)
- *Ý tưởng:* mỗi điều kiện cho một tập số thứ tự bản ghi. Lấy giao các tập, rồi chỉ đọc khối chứa phần giao.
- *Từng bước:* Finance cho {2, 9}, lương 80 000 cho {9, 12}, giao là {9}. Ô 9 nằm trong khối 3, nên chỉ đọc khối 3. Phần này **nay rút ra được nhờ hình 12 ô**.
- **Không rút ra được từ trang chiếu (`s01-09`):**
  1. Lấy tập {2, 9} ở đâu mà không phải đọc bảng. Trang không nói mỗi điều kiện có một chỉ mục.
  2. Vì sao {2, 9} là Finance. Hình không có tên hay khoa của từng ô, nên sinh viên không kiểm được.
  3. Giao trước thì lợi bao nhiêu. Riêng điều kiện Finance phải đọc khối 1 và 3, riêng điều kiện lương phải đọc khối 3 và 4. Trang không nói ra so sánh này.
- *Khác bài toán 1 ở đâu:* kết hợp nhiều điều kiện thay vì một khóa. Ý này rút ra được.

**Băm, trộn, bitmap, chỉ mục đảo** (`s01-10`)
- Sinh viên chỉ biết tên. Đây là bản xem trước nên chấp nhận được.
- **Không rút ra được từ trang chiếu (`s01-10`):** cụm "$k$ trong $q$ từ" ($k$, $q$ chưa định nghĩa) và cụm "cả khóa chính".

### 3. Các công thức chính

| Công thức | Kể lại từ trang | Chỗ hổng |
|---|---|---|
| $b\,t_T+S\,t_S$ (`s01-06`) | (1) số khối truyền nhân 0,1 ms; (2) số lần định vị nhân 4 ms. Khối liền nhau chung một lần định vị, khối rời thì mỗi khối một lần. Một lần định vị bằng 40 lần truyền. | Dòng thay số của `takes` dùng $S=1$, nhưng trang không nói 400 khối nằm liền nhau. Điều này chỉ xuất hiện ở `s01-04b`, sau đó. |
| $0{,}4+4=4{,}4<12{,}3=0{,}3+12$ (`s01-08`) | Phần định vị (màu B) quyết định kết quả: 4 ms so với 12 ms. | Đủ. |
| $10$; $44$; $9(0{,}1+4)=36{,}9$; $2(0{,}1+4)=8{,}2$ (`s01-04b`) | Mỗi truy vấn được 10 ms. Quét vượt, tìm nhị phân vượt. Mỗi lần đọc rời tốn 4,1 ms, nên chỉ được khoảng 2 lần đọc rời. | Số **9** không có nguồn trên trang. Số **2** chỉ có lời giải thích bằng các từ chưa định nghĩa ("bộ đệm", "lá"). |
| $\{2,9\}\cap\{9,12\}=\{9\}$ (`s01-09`) | Giao hai tập; hình cho thấy ô 9 nằm ở khối 3. | Sinh viên không kiểm được vì sao Finance là {2, 9} (hình không có tên trên ô). |

Ý 3 làm được gần đủ, còn hai chỗ hổng ở `s01-04b`.

---

## Đề xuất của lần trước đã được thực hiện đến đâu

| Đề xuất trước | Trang | Đã làm | Đánh giá |
|---|---|---|---|
| Đưa quy tắc định vị lên trang bài toán, bỏ "bộ đệm" | `s01-06` | Có: dòng "Mô hình:" và chú giải "khối rời, mỗi khối một lần" | **Tốt.** Đây là sửa đổi quan trọng nhất, câu hỏi `s01-07` nay giải được. Quy tắc bị tách làm hai (một nửa ở nhãn, một nửa ở chú giải); có thể gộp lại. |
| "Một lần định vị = 40 lần truyền" | `s01-06` | Có, dòng "Trực quan." | Tốt. |
| Hình H1 "thước thời gian đọc" | `s01-06` | Không | Trang vẫn chỉ có chữ. Quy tắc khối rời chưa có ví dụ số trên trang (xem đề xuất A2). |
| Đặt tên làn 8,2 ms | `s01-04b` | Có (cách (a)); cách (b) bị tác giả bác (ĐG3) | Đạt một phần. Tên làn đã có nhưng dựa trên thuật ngữ chưa định nghĩa. |
| Thêm làn tìm nhị phân 36,9 ms | `s01-04b` | Có | Tốt, nhưng số 9 thiếu nguồn. |
| Cùng đơn vị ms cho một truy vấn; đúng thứ tự số hạng | `s01-04b` | Có | Tốt. |
| Nói nguồn của tập ("mỗi điều kiện có một chỉ mục") | `s01-09` | Không: trang chỉ ghi "mỗi điều kiện cho một tập định danh" | Chưa đạt. |
| Hình H3, 12 ô chia 4 khối | `s01-09` | Có, kèm nhãn "chỉ đọc khối 3" | Tốt. Thiếu chú thích so sánh "riêng từng điều kiện: 2 khối · giao trước: 1 khối". |
| Đưa "$k$ trong $q$" sang `s01-10` | `s01-09` → `s01-10` | Có | Đã chuyển, nhưng ở `s01-10` cụm này vẫn khó hiểu. |
| "và, hoặc, không" thay "hội, tuyển, phủ định" | `s01-09` | Có | Tốt. |
| Hình câu hỏi không lộ ms | `s01-07` | Có | Tốt. |
| Ghi `Kmin`–`Kmax` dưới mỗi khối | `s01-07` | Không (hình "giữ") | Chưa đạt; đây là nguyên nhân chỗ hổng "vì sao sang phải". |
| Hình thời gian tách hai màu, có nhãn chữ | `s01-08` | Có | Tốt. |
| Dòng nối sang `takes` | `s01-08` | Không | Không cần nữa, vì `s01-04b` đứng ngay sau. |
| Cột "Vai trò" nói về bài toán; ô băm nêu lý do; thêm cột "Mạch" | `s01-10` | Một phần: ô băm có "ít dùng trên đĩa" nhưng không có lý do; không có cột "Mạch" | Đạt một phần. |
| Gắn câu hỏi trung tâm với số | `s01-05` | Có: "10 ms mỗi truy vấn" | Tốt. |
| Sửa "Trang đầu tiên" của "chỉ mục (index)" thành `s01-01` | storyboard chung | Có | Tốt. |

---

## Vấn đề còn lại và đề xuất (theo thứ tự ưu tiên)

### Ưu tiên 1: chỗ sinh viên chưa kể lại được

**A1. `s01-04b`, số 9 và số 2.** Công thức hiển thị không tính vào trần chữ, nên ghi nguồn ngay trong khối `aligned`:
- $(\lfloor\log_2 400\rfloor+1)(\tA{0{,}1}+\tB{4})=9\cdot4{,}1=36{,}9$ ms. Công thức này nối thẳng với $\lfloor\log_2 s\rfloor+1$ của `s01-02`.
- Câu "8,2 ms" sửa thành: "B+-Tree: cây 4 mức; bộ đệm (buffer) là bộ nhớ giữ khối đã đọc. Ba mức trên nằm sẵn ở đó, chỉ đọc lá và bản ghi." Nếu vượt trần 30, chuyển phần "cây 4 mức" vào nhãn làn của hình (≤ 5 âm tiết: "4 mức, 3 đệm").

**A2. `s01-04b`, so sánh chưa ngang nhau.** Ghi chú (Tình huống 12.1) có làn **B+-Tree không bộ đệm: 20,5 ms**. Storyboard đã bỏ làn này, nên trang ngầm so "B+-Tree có bộ đệm" với "quét không bộ đệm". Đề xuất dùng bốn làn cùng tỉ lệ:
- "quét" 44;
- "tìm nhị phân" 36,9;
- "B+-Tree" 20,5 (5 khối);
- "B+-Tree, đệm" 8,2 (2 khối).

Vạch đứt ở 10 ms. Làn thứ ba cho sinh viên thấy cấu trúc tự nó chưa đủ: phải kết hợp cấu trúc với bộ đệm. Câu "Giới hạn" của ghi chú (cả bảng chỉ 1,6 MB, đệm cả bảng thì không cần chỉ mục) để ở ghi chú diễn giả. Câu này phục vụ mục tiêu 5 ("nêu giả thiết làm nó hỏng").

**A3. `s01-06`, giả thiết liền nhau và ví dụ khối rời.** Thêm hai dòng vào công thức hiển thị (không tính vào trần):
- "`takes`, 400 khối liền: $400\cdot\tA{0{,}1}+1\cdot\tB{4}=44$ ms".
- Câu tự kiểm tra 1 của ghi chú: "10 khối liền: $10\cdot\tA{0{,}1}+\tB{4}=5$ ms; 10 khối rời: $10(\tA{0{,}1}+\tB{4})=41$ ms".

Dòng thứ hai cho quy tắc khối rời một ví dụ số mà không lấy mất con số 400 khối rời (1 640 ms) của `s02-01`.

Nếu muốn có hình: dùng H1 cũ, thu nhỏ còn 3 khối. Dải trên "liền": 1 đoạn định vị và 3 ô truyền. Dải dưới "rời": 3 cặp định vị–truyền. Hai dải cùng tỉ lệ, màu `term-b`/`term-a`, có nhãn chữ. Khi đó trang thành trang có hình, trần 30; cần rút dòng "Đầu ra" cho vừa.

**A4. `s01-07`, hình bốn khối.** Đổi trạng thái hình từ "giữ" sang "sửa":
- dưới mỗi khối ghi `Kmin`–`Kmax`: 10101–15151, 22222–33456, 45565–76543, 76766–98345;
- ô 76766 viền đậm;
- đường tìm nhị phân ①②③, mỗi bước có một dấu "định vị";
- đường quét là một mũi tên liền có một dấu "định vị" ở đầu;
- không ghi ms.

Sửa như vậy sinh viên tự kể được "33456 < 76766 nên sang phải". Phần quy tắc $\lfloor(lo+hi)/2\rfloor$ để cho `s02-03`.

**A5. `s01-09`, nguồn và nội dung của tập.**
- Dòng đầu vào: "mỗi điều kiện có một chỉ mục, trả một tập định danh (identifier): số thứ tự bản ghi". Dòng này thêm khoảng 6 từ; có thể bù bằng cách bỏ "phép so sánh" ở dòng "Mô hình:" (phép so sánh chưa có vai trò gì trong mạch 1).
- Hình: dưới mỗi ô ghi tên giảng viên (Wu, Singh, Kim…). Mỗi tên là một nhãn ≤ 5 âm tiết nên không tính vào trần. Hàng "80 000" đổi thành "lương 80 000".
- Chú thích dưới hình: "riêng Finance: khối 1, 3 · giao trước: khối 3".

### Ưu tiên 2: hoàn thiện mạch

**B1. `s01-06`, truy vấn khoảng và phép chèn.** Hai điểm:
- **Truy vấn khoảng chưa có ví dụ.** Bài toán nêu $lb\le A\le ub$, câu hỏi trung tâm có "khoảng", nhưng không ví dụ nào trong mạch 1 là truy vấn khoảng. Thêm một cụm ngắn vào "Đầu vào": "$lb\le A\le ub$, như El Said ≤ tên ≤ Kim". Ví dụ này lấy từ hình cấu trúc chương của ghi chú.
- **Phát biểu bỏ mất "tệp còn nhận thêm bản ghi mới".** Ghi chú §1.3 có ý này, và mục tiêu 2 có chữ "chèn". Thiếu nó, sinh viên sẽ hỏi: "tệp đã xếp sẵn thì cần B+-Tree làm gì?" Thêm vế "tệp nhận thêm bản ghi" vào "Đầu vào".

**B2. `s01-10`.**
- Ô B+-Tree "cả khóa chính" khó hiểu. Đổi thành "mỗi lần chèn, kiểm trùng khóa" (ghi chú §1.3, §14.7). Đây là chỗ bài toán 1 chạy ngay trong thao tác chèn.
- Ô băm: "trong bộ nhớ; trên đĩa ít dùng vì khoảng".
- Ô máy tìm kiếm: "VÀ, HOẶC; đủ $k$ trong $q$ từ" chưa có nghĩa. Đổi thành "VÀ, HOẶC; chứa đủ vài từ khóa"; $k$, $q$ để lại cho `s05-05`.
- Thêm cột "Mạch" (2; 3; 4; 5; 4–5). Hình cấu trúc chương đã bị bỏ, nên bảng này là bản đồ duy nhất nối các bài toán với các mạch.

**B3. `s01-05`.** Trang chữ có trần 40, đang dùng khoảng 30, nên còn chỗ. Gắn mạch vào từng loại truy vấn: "…cho một khóa (mạch 2, 3), một khoảng (mạch 2) hay nhiều điều kiện (mạch 4, 5)?" Như vậy phần nào bù cho hình `chapter-structure.svg` đã bỏ.

**B4. `s01-08`.** Ghi nguồn số 3 vào công thức hiển thị: "$3=\lfloor\log_2 4\rfloor+1$". Công thức này nối với `s01-02` và chuẩn bị cho số 9 ở `s01-04b`.

### Ưu tiên 3: nhất quán

- `s01-06` dùng $b$ (số khối truyền), trong khi "Đầu vào" dùng $b_r$ (số khối của tệp). Chú giải nên nói rõ "$b\le b_r$".
- `s01-04b` đứng trong danh sách sau `s01-08` nhưng mang số "04b". Phần mở đầu của mạch ghi "đặt giữa Nội dung và Vấn đề trung tâm"; ghi thêm "sau ví dụ" cho người dựng trang khỏi nhầm.

---

## Kiểm trình tự NT-DSFA-14

| # | Chỗ lệch | Trang | Mức |
|---|---|---|---|
| 1 | Bước 1 (bài toán) không đủ: bỏ thao tác chèn, nên lý do cần cấu trúc động (B+-Tree) chưa có gốc. | `s01-06` | vừa (B1) |
| 2 | Bước 2 (ví dụ) chỉ có truy vấn điểm; bài toán 1 nêu cả truy vấn khoảng mà không có ví dụ. | `s01-07`, `s01-08` | vừa (B1) |
| 3 | Bước 3 (ứng dụng) của bài toán 1 dùng kết quả đánh giá của B+-Tree (bước 8 của mạch 2: 2 khối, bộ đệm) và cận của tìm nhị phân (bước 4 của mạch 2: 9 lần đọc), trước khi các kết quả này được nêu, và không ghi nguồn. | `s01-04b` | vừa (A1, A2) |
| 4 | Bài toán 2 gộp bước 1 và bước 2 vào một trang. Bước 3 chỉ có lời (`s01-10`), không có số tương ứng với Tình huống 12.1; hai bài toán không cân xứng. | `s01-09`, `s01-10` | nhẹ: chú thích "2 khối · 1 khối" (A5) là đủ cho mạch mở đầu |
| 5 | Ứng dụng của bài toán 1 tách đôi (`s01-04b` có số, `s01-10` có lời), bài toán 2 nằm giữa. Bảng `s01-10` nêu vai trò của bốn cấu trúc chưa có ý tưởng (bước 5). | `s01-04b`, `s01-10` | nhẹ, chấp nhận theo NT-DSFA-13(b); đổi lời trong bảng (B2) |
| 6 | Bước 10 (bài tập cuối mạch): không có. Câu tự kiểm tra §1 chỉ ở ghi chú diễn giả. | sau `s01-10` | nhẹ. Mạch mở đầu có thể miễn; đưa câu 1 vào công thức hiển thị `s01-06` (A3) để có một phép kiểm tại chỗ. |
| 7 | Bước 4–9 không có ở mạch 1, đúng thiết kế: QUÉT, TÌM-NHỊ-PHÂN-KHỐI đi đủ vòng ở `s02-02`, `s02-03`. Hai cách này xuất hiện ở ví dụ trước mã giả, như ví dụ cho bài toán. | — | không lệch |

---

## Điểm

Lần này mục Kể lại làm được phần lớn, nhưng còn chỗ "không rút ra được" ở `s01-04b` (số 9, bộ đệm), `s01-07` (khóa trên khối) và `s01-09` (nguồn tập). Vì vậy "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa đạt 9. Ý 3 còn hổng ở `s01-04b`, nên "Liên kết ví dụ–toán" cũng chưa đạt 9. Mạch 1 được miễn ba tiêu chí (Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán); ba tiêu chí này vẫn được chấm để tham khảo.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,5 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 7,5 |
