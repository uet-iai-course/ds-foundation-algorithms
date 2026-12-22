# Nhận xét của Claude CLI (thay Codex): mạch 6 "Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex vì Codex hết hạn mức; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html` tại `e1baaca`; 10 trang (lec12-s06-00, lec12-s06-03b, lec12-s06-03, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-22-gd2-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 6,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Tổng kết" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

Hãy phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 10 trang của phần này, đúng thứ tự trình chiếu (lec12-s06-00, lec12-s06-03b, lec12-s06-03, lec12-s06-01, lec12-s06-02, lec12-s06-04, lec12-s06-05, lec12-s06-06, lec12-s06-07, lec12-s06-08), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec12-s06-03). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản sau chỉnh sửa: Mạch 6 "Tổng kết", Bài 12

Tôi đã đọc 10 ảnh trang, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Thứ tự trang giữ như cũ: s06-00 → s06-03b → s06-03 → s06-01 → s06-02 → s06-04 → s06-05 → s06-06 → s06-07 → s06-08. `mach.md` không có dấu ⟨bấm k⟩, nên mỗi trang hiện hết nội dung cùng lúc.

**Vòng này có ba thay đổi, tất cả ở s06-03 và s06-05. Tám trang còn lại giữ nguyên:**
- **lec12-s06-03:** nhãn nhánh "khoảng" đổi từ "phân cụm: b ≤ 1" thành "phân cụm: b khối liền".
- **lec12-s06-05:** thêm bất đẳng thức (3) b_B·t_T > t_S + h_i(t_S + t_T), chú thích "(3) phân cụm, bỏ b_B khối Brooklyn". Cột "Chọn" của (b) đổi thành "thường quét; (3): chỉ mục".
- **lec12-s06-05:** cột "Chọn" của (a) đổi "hay" thành "hoặc".

---

## 1. Kể lại như sinh viên

*Mục này chỉ dùng chữ và hình trên 10 trang của mạch 6.*

### 1.1. Ý đồ của phần này

Bảng đăng ký học có 400 khối và phải phục vụ 100 truy vấn mỗi giây, nên mỗi truy vấn chỉ có 10 ms. Một lần đọc khối rời tốn 4,1 ms, nên mỗi truy vấn chỉ đọc được 2 khối rời ("mục tiêu 2 khối rời"). Trong năm cách ở s06-03b, chỉ B+-Tree giữ ba mức trên trong bộ nhớ và băm không tràn đạt mục tiêu.

Với truy vấn khoảng, mốc so là quét: 44 ms, tức khoảng 10 lần đọc rời ("hòa vốn 10 khối rời"). Chỉ mục không phân cụm chỉ thắng khi m ≤ 6. Sơ đồ ở s06-03 gom cả bài thành quy tắc "loại truy vấn → cấu trúc → điều kiện". Tiếp theo là hai bảng tra cứu, bài tập phép chọn có phủ định, rồi câu hỏi, bài tập về nhà, tài liệu.

Phần ý đồ kể lại được gần trọn, như lần trước.

**Không rút ra được từ trang chiếu:**
- **Khi nào chỉ mục phân cụm thắng quét ở truy vấn khoảng.** Nhãn mới "phân cụm: b khối liền" chỉ mô tả cách đọc, không phải điều kiện. Ba nhãn cùng hàng đều là điều kiện: "10 ms: ≤ 2 khối", "không phân cụm: m ≤ 6", "ít giá trị". Sinh viên đọc nhánh này không biết lúc nào nên dùng chỉ mục (lec12-s06-03).

### 1.2. Các phương pháp và thuật toán

| Phương pháp | Sinh viên kể lại được | Vì sao giải được vấn đề, khác cách trước ở đâu | Không rút ra được từ trang chiếu |
|---|---|---|---|
| **Quét** (s06-03b, s06-02) | Định vị một lần rồi đọc liền 400 khối. | Dùng được với mọi điều kiện, nên là mốc so (44 ms mỗi truy vấn). | (đủ) |
| **Tìm nhị phân** (s06-03b, s06-01, s06-02) | Tệp xếp theo khóa; đọc tối đa 9 khối, mỗi khối một lần định vị. | Đọc ít khối hơn quét nhưng mỗi khối tốn một lần định vị, nên 3 690 ms vẫn vượt 1 giây. | Đọc khối nào, bỏ nửa nào. Câu 1 ở s06-06 hỏi đúng điều này nhưng không có đáp án (s06-01, s06-06). |
| **B+-Tree tìm điểm, đệm rỗng** (s06-03b) | Gốc → nút trong → nút trong → lá → khối bản ghi: 5 lần đọc rời. | Ít hơn tìm nhị phân (5 so với 9), nhưng 2 050 ms vẫn vượt 1 giây. | Ở mỗi nút chọn nhánh thế nào (s06-01, s06-02). |
| **B+-Tree đệm 3 mức** (s06-03b) | Ba mức trên nằm trong bộ nhớ; chỉ còn đọc lá và khối bản ghi (k = 2). | Bớt 3 lần định vị, nên lọt dưới vạch 1 giây. | Giữ ba mức tốn bao nhiêu bộ nhớ (s06-03b). |
| **Băm không tràn** (s06-03b, s06-02) | Bảng địa chỉ nằm trong bộ nhớ, đọc đúng một thùng (k = 1). | Thanh ngắn nhất, 410 ms. | Tra bảng bằng gì; g, g_j là gì. Hình bên phải không có đường tra của băm (s06-03b, s06-01). |
| **B+-Tree tìm khoảng, không phân cụm** (s06-03, s06-05 (2)) | 4 lần đọc từ gốc tới lá, rồi mỗi bản ghi khớp một lần đọc rời. Tổng không quá 10 lần đọc thì m ≤ 6; nếu đọc thêm lá kế thì m ≤ 5. | Mỗi bản ghi khớp thêm một lần định vị, nên m lớn thì thua quét. | (đủ) |
| **B+-Tree tìm khoảng, phân cụm, câu (a)** (s06-03, s06-05 (1)) | Đi từ gốc xuống lá, đi dọc các lá, rồi định vị một lần và đọc liền b khối. | Bản ghi nằm liền nhau nên chỉ tốn một lần định vị. | Tệp đã xếp thì vì sao còn phải đi dọc lá (một lần đọc rời cho mỗi lá). Ngưỡng b là bao nhiêu (s06-03, s06-05). |
| **Phân cụm, câu (b), "bỏ b_B khối Brooklyn"** (s06-05 (3), mới) | Kế hoạch này **không đi dọc lá**: đọc liền, nhảy qua khúc Brooklyn, rồi đọc liền tiếp. Tiết kiệm được b_B lần truyền. | Giải thích được chữ "thường quét": nhảy chỉ đáng khi khúc Brooklyn đủ dài. | Vế phải t_S + h_i(t_S + t_T) gồm những bước nào. Khúc Brooklyn phải dài bao nhiêu thì đáng nhảy (s06-05). |
| **B+-Tree chèn** (s06-01) | Chỉ có "n ≥ 3: giữ định nghĩa". | — | Các bước tìm lá, tách nút, đưa khóa lên cha (s06-01). |
| **Bitmap** (s06-01, s06-02, s06-06) | Thuộc tính ít giá trị; tính bằng phép toán trên bit. | Dải đáy s06-03: kết quả ≤ 10 khối rời thì mới thắng quét. | Bit j nghĩa là gì; E là gì; ⌈n_r/w⌉ chưa tính việc đọc khối kết quả (s06-01, s06-02, s06-06). |
| **Trộn danh sách** (s06-01, s06-02) | Hai danh sách tăng nghiêm ngặt; số lần so không quá tổng độ dài. | — | Trộn để giao hay để hợp; hai con trỏ đi thế nào (s06-01). |
| **Cây chọn cấu trúc** (s06-03) | Loại truy vấn → cấu trúc → điều kiện; mọi nhánh so với quét 44 ms. | Gom cả bài thành một quyết định. | Nhánh phân cụm không có điều kiện; không có nhánh tìm nhị phân (s06-03). |

### 1.3. Các công thức chính

| Công thức | Kể lại bằng lời | Không rút ra được từ trang chiếu |
|---|---|---|
| 1 000/100 = 10 ms; k(4 + 0,1) ≤ 10 ⟺ k ≤ 2; 2·4,1 ≤ 10 < 3·4,1 (s06-03b) | Mỗi truy vấn có 10 ms. Một lần đọc rời gồm 4 ms định vị (xanh) và 0,1 ms truyền (cam). Đọc 2 khối thì vừa, 3 khối thì vượt. | (đủ) |
| 100(4 + 400·0,1) = 4 400; 100k·4,1 = 410k (s06-03b) | Tổng thời gian của 100 truy vấn. Thay k = 9, 5, 2, 1 theo nhãn trên các thanh. | (đủ). Chỉ phải tự chia cho 100 để so với 10 ms. |
| (4 + m)·4,1 ≤ 44 ⟺ m ≤ 6 (s06-03) | 4 = h_i lần đọc nút, m lần đọc khối bản ghi, mỗi lần 4,1 ms; tổng không quá giá quét. | (đủ) |
| (2): (h_i + m)(t_S + t_T) ≤ t_S + b_r·t_T (s06-05) | Dòng ở s06-03, viết bằng chữ. | `branch` không có b_r, h_i nên không thay số được (s06-05). |
| (1): (h_i + ⌊m/⌈(n−1)/2⌉⌋ + 1)(t_S + t_T) + t_S + b·t_T ≤ t_S + b_r·t_T (s06-05) | Vế phải là giá quét. Vế trái: đi xuống cây, đi dọc các lá (mỗi lá một lần đọc rời), rồi định vị một lần và đọc liền b khối. | ⌈(n−1)/2⌉ đo gì; m và b liên hệ ra sao; vì sao tệp đã xếp mà vẫn đi dọc lá, trong khi (3) không đi (s06-05). |
| (3): b_B·t_T > t_S + h_i(t_S + t_T) (s06-05, mới) | Vế trái là thời gian truyền khúc Brooklyn mà ta bỏ qua. Vế phải là cái giá phải trả để nhảy qua khúc đó. | Vì sao giá nhảy gồm đúng một lần định vị thêm (nối lại việc đọc liền) cộng h_i lần đọc nút (tìm chỗ hết Brooklyn). Không có số nào, nên chưa thấy vì sao "thường quét" (s06-05). |
| h_i ≤ ⌈log_⌈n/2⌉ N⌉; 2^(g−g_j); ⌈n_r/w⌉; ≤ \|L₁\| + \|L₂\| (s06-01) | Cận số mức; số mục trỏ vào thùng j; số phép toán trên từ máy; số lần so. | n, N, g, g_j, w là gì; vì sao có các cận này (s06-01). |

**Tóm lại:** chuỗi "10 ms → k ≤ 2 → cấu trúc nào đạt → m ≤ 6" vẫn kể lại liền mạch. (3) là bước tiến: lần đầu trên trang có lý do cho chữ "thường quét". Còn ba lỗ hổng:
1. Nhánh phân cụm mất ngưỡng.
2. (1) và (3) dùng hai kế hoạch phân cụm khác nhau mà không nói vì sao.
3. Năm thuật toán ở hai bảng (chèn, băm mở rộng, bitmap, trộn, tìm nhị phân) vẫn chỉ còn tên và công thức.

---

## 2. Đối chiếu với nhận xét lần trước

### 2.1. Đã thực hiện

| Đề xuất trước | Trang | Đánh giá |
|---|---|---|
| 3.1: gỡ "b ≤ 1" (con số không kể lại được, mâu thuẫn với s06-05) | s06-03 | **Làm một nửa.** Mâu thuẫn đã hết. Nhưng nhãn thay thế "b khối liền" không phải điều kiện. Nhánh "khoảng" nay chỉ còn một nửa quy tắc. Đề xuất ghi ngưỡng theo cách B (b ≤ 236, tức bỏ qua ≥ 164 khối) chưa làm. |
| 3.1 cách B cho câu (b): đọc liền hai đầu, nhảy khúc Brooklyn | s06-05 | **Làm đúng về toán.** (3) khớp kế hoạch: định vị + đọc phần trước Brooklyn, h_i lần đọc nút, định vị + đọc phần sau. Trừ cho giá quét thì ra đúng (3). Còn thiếu ba thứ: kể bằng lời các bước của kế hoạch, một con số, và hình. |
| 3.5: đổi "hay" thành "hoặc" ở cột Chọn (a) | s06-05 | **Có làm, chưa đủ.** "(1) hoặc (2): chỉ mục" vẫn đọc được thành "lúc nào cũng chọn chỉ mục". Ý đúng là: (1) cho phân cụm, (2) cho không phân cụm; bất đẳng thức tương ứng đúng thì chọn chỉ mục, sai thì quét. |
| 3.5: viết công thức cho "tìm hai khoảng" | s06-05 | **Làm cho trường hợp phân cụm** (là (3)). Trường hợp không phân cụm của (b) chưa có một dòng nào. |

### 2.2. Chưa thực hiện

| Đề xuất trước | Trang |
|---|---|
| 3.1: sửa (1) cho cùng kế hoạch với (3), hoặc giải thích phần đi dọc lá | s06-05 |
| 3.2: hình thước 10 ô với hai vạch (mục tiêu, hòa vốn); tách sơ đồ chọn sang trang riêng, phóng chữ; thêm nhánh tìm nhị phân | s06-03 |
| 3.3: phân vai hai bảng; thêm cột "thao tác chính" và cột ms trên `takes` | s06-01, s06-02 |
| 3.4: dòng 8,2 ≤ 10 < 12,3 đặt trước "⟺ k ≤ 2"; ms mỗi truy vấn cạnh từng thanh; giá bộ nhớ của giả thiết đệm; đường tra của băm | s06-03b |
| 3.5: hình dãy thành phố; số liệu giả định cho `branch` | s06-04, s06-05 |
| 3.6: câu mở đầu dạng câu hỏi; đáp án theo lượt bấm và câu 4; câu nối sang Bài 13 | s06-00, s06-06, s06-08 |

---

## 3. Vấn đề cần sửa, theo thứ tự ưu tiên

### 3.1. Thống nhất kế hoạch phân cụm và đưa số vào (lec12-s06-03, s06-05)

**Vấn đề.** Trên cùng trang s06-05, (1) và (3) dùng hai kế hoạch khác nhau:
- (1), câu (a): đi dọc ⌊m/⌈(n−1)/2⌉⌋ + 1 lá, mỗi lá một lần đọc rời.
- (3), câu (b): không đi dọc lá, chỉ đi xuống cây một lần để nhảy.

Sinh viên tinh ý sẽ hỏi: "tệp đã xếp thì sao câu (a) phải đi lá?". Thay số `takes` vào (1) (n = 20, lá ít nhất 10 khóa, 25 bản ghi mỗi khối) vẫn ra kết quả ngược trực giác là b ≤ 1. Con số này chỉ được gỡ khỏi nhãn, chưa gỡ khỏi công thức.

**Đề xuất: dùng một kế hoạch duy nhất, "đi xuống cây một lần rồi đọc liền", và tính sẵn trên số liệu `takes`.**
- **(1) mới:** h_i(t_S + t_T) + t_S + b·t_T ≤ t_S + b_r·t_T.
  - Trên `takes`: 16,4 + 4 + 0,1b ≤ 44 ⟺ **b ≤ 236**, tức chỉ mục phải bỏ qua **≥ 164 khối** đầu.
  - Nếu muốn giữ mô hình đi lá của s03-08, thêm một dòng giải thích: "đi lá chỉ cần khi tệp không xếp theo khóa".
- **(3) giữ nguyên, thêm số:** 0,1·b_B > 4 + 4·4,1 = 20,4 ⟺ **b_B > 204 khối**, tức khúc Brooklyn phải chiếm hơn nửa bảng. Đây là lý do của "thường quét".
- **Câu tóm tắt cho cả hai** (đặt dưới công thức): "Mỗi lần nhảy tốn một lần xuống cây, 16,4 ms. Nếu phải nối lại việc đọc liền thì tốn thêm 4 ms. Nhảy chỉ đáng khi phần bỏ qua dài hơn 164 khối (a), hoặc 204 khối (b)."
- **s06-03, nhãn nhánh "khoảng":** "không phân cụm: m ≤ 6 bản ghi · phân cụm: bỏ qua ≥ 164 khối". Ghi rõ đơn vị để hai ngưỡng không bị so nhầm.
- **s06-05:**
  - Thêm dòng giả định "giả sử `branch` như `takes`: b_r = 400, h_i = 4".
  - Viết lại cột "Chọn":
    - (a): "phân cụm: (1) đúng → chỉ mục · không phân cụm: (2) đúng → chỉ mục · còn lại quét";
    - (b): "không phân cụm: quét, vì m gần bằng n_r nên (2) sai · phân cụm: (3) đúng → chỉ mục".

### 3.2. Hình "dải 400 khối" cho s06-04 và s06-05 (hình còn thiếu quan trọng nhất của vòng này)

(3) chỉ dễ hiểu khi *thấy* được cú nhảy. Đề xuất:
- **Dải ngang 400 ô khối**, tệp xếp theo `branch_city`. Ba vùng: "< Brooklyn" (xám nhạt), "Brooklyn" (cam), "> Brooklyn" (xám nhạt). Đầu dải ghi "đọc liền: 4 ms định vị + 0,1 ms/khối".
- **s06-04, theo lượt bấm:**
  - Lượt 1: tô vùng "< Brooklyn" (điều kiện gốc của (a)).
  - Lượt 2: đảo phần tô; (a) thành **một đoạn liền** từ Brooklyn tới cuối.
  - Lượt 3: tô vùng "≠ Brooklyn"; (b) thành **hai đoạn ở hai đầu**, khúc cam ở giữa bị bỏ.
- **s06-05, hình nhỏ cạnh (1) và (3):**
  - (a): mũi tên cong từ cây xuống đầu khúc Brooklyn, ghi "xuống cây 4 × 4,1 = 16,4 ms". Ngoặc trên phần bỏ qua ghi "tiết kiệm 0,1 ms/khối".
  - (b): đọc liền tới Brooklyn, rồi mũi tên nhảy vòng qua khúc cam, ghi "nhảy: 16,4 + 4 = 20,4 ms". Ngoặc dưới khúc cam ghi "tiết kiệm 0,1·b_B ms".
  - Hai cán cân nhỏ: "20,4 ms ↔ 0,1·b_B ms" dẫn tới "b_B > 204"; "16,4 ms ↔ 0,1·(bỏ qua)" dẫn tới "≥ 164".

Có hình này, sinh viên tự kể lại được từng thành phần của (1) và (3) mà không cần thuộc công thức.

### 3.3. Hình "thước ô đọc" cho s06-03 (giữ đề xuất cũ, nay thêm hàng phân cụm)

- **Thước:** 10 ô, mỗi ô "4,1 ms, 1 lần đọc rời". Vạch đỏ sau ô 2 ghi "mục tiêu 10 ms"; vạch đen sau ô 10 ghi "hòa vốn với quét 44 ms".
- **Các hàng, mỗi lượt bấm một hàng:**
  1. tìm điểm, đệm rỗng: 5 ô;
  2. tìm điểm, đệm 3 mức: 2 ô;
  3. khoảng không phân cụm: 4 ô xám rồi 6 ô trắng, ghi "m ≤ 6"; thêm ô "lá kế" nét đứt thì còn "m ≤ 5";
  4. khoảng phân cụm: 4 ô xám, 1 ô định vị, rồi một dải mỏng "0,1 ms/khối" kéo dài tới vạch đen khi b = 236.
- Hàng 4 cho thấy ngay vì sao phân cụm chịu được khoảng dài: mỗi khối chỉ tốn 1/41 ô.
- Nếu trang chật, chuyển sơ đồ chọn cấu trúc sang trang riêng, phóng chữ nhãn lên khoảng 22 px, thêm nhánh xám "tệp xếp, không chỉ mục: tìm nhị phân, 9 ô".

### 3.4. Hai bảng tổng kết vẫn là danh sách công thức (lec12-s06-01, s06-02)

Không đổi so với lần trước, và vẫn là nguyên nhân chính khiến "Hiểu trực quan thuật toán" thấp.

- **s06-01: "Giả thiết và điều gì xảy ra khi bỏ nó".** Mỗi giả thiết kèm phản ví dụ đã gặp trong bài:
  - tìm nhị phân trên tệp có tràn: bản ghi bị sót (s02);
  - n = 3: cận chiều cao sai (s03-05);
  - băm tràn: 8,2 ms thay vì 4,1 ms (s04);
  - NOT không AND với E: đếm 9 thay vì 8 (s05).
- **s06-02: đổi cột "Bảo đảm" thành "Thao tác chính", mỗi ô một câu, thêm cột "ms trên `takes`":**
  - tìm nhị phân: đọc khối giữa, bỏ nửa; 36,9 ms;
  - B+-Tree: chọn con có K_{j−1} ≤ v < K_j; 20,5 ms, hoặc 8,2 ms khi đệm 3 mức;
  - băm mở rộng: g bit đầu của h(v) → mục trong bảng → thùng; 4,1 ms;
  - bitmap: AND/OR từng từ máy, rồi **đọc các khối có bit 1**;
  - trộn: bằng nhau thì xuất và tiến cả hai con trỏ, khác thì tiến con trỏ nhỏ hơn.
- **Thêm hàng "B+-Tree phân cụm: lấy khoảng".** Ghi "xuống cây một lần, đọc liền b khối; b ≤ 236" để nối thẳng với mục 3.1.

### 3.5. Hoàn thiện s06-03b

- Ghi sẵn 8,2 và 12,3, và đặt dòng 2·4,1 = 8,2 ≤ 10 < 12,3 = 3·4,1 **trước** "⟺ k ≤ 2".
- Ghi ms mỗi truy vấn sau mỗi thanh: 44; 36,9; 20,5; 8,2; 4,1. Kết luận nói "≤ 10 ms", nhưng các thanh ghi tổng của 100 truy vấn.
- Đổi nhãn "B+-Tree, đệm" thành "B+-Tree, 3 mức trong bộ nhớ".
- Thêm đường tra của băm: ô "bảng địa chỉ" trong khung bộ nhớ → ô "thùng", ngoặc "1 khối".

### 3.6. Các trang khác

- **s06-00:** đổi câu khẳng định thành câu hỏi: "Đã có chỉ mục, khi nào vẫn nên quét 400 khối?".
- **s06-06:** thêm đáp án theo lượt bấm:
  - câu 1: 400 → 200 → … → 1, 9 lần đọc;
  - câu 2: ⌈log₃ 20⌉ = 3;
  - câu 3: bản ghi đã xóa có bit bù bằng 1 nhưng E = 0.
- **s06-06, thêm câu 4** dùng mục 3.1: "Tệp xếp theo thành phố, khúc Brooklyn 150 khối: (b) nên quét hay dùng chỉ mục?" Đáp án: 15 < 20,4 nên quét.
- **s06-08:** thêm câu nối "Bài 13: sắp xếp và kết nối cũng tính bằng số lần định vị và số khối truyền."

---

## 4. Chấm điểm

- **Ý đồ của mạch (8,5):** không đổi. Ý đồ kể lại được gần trọn, nhưng nhánh phân cụm ở s06-03 nay không có điều kiện, nên mục Kể lại chưa đầy đủ.
- **Hiểu trực quan thuật toán (6,5):** hai bảng không đổi. Chèn, băm mở rộng, bitmap, trộn và tìm nhị phân vẫn chỉ có tên và công thức. Kế hoạch (3) đúng nhưng các bước không được kể bằng lời.
- **Mạch dẫn dắt (8,5):** không đổi. Chưa có câu hỏi mở đầu, chưa có câu nối sang Bài 13.
- **Trực quan hóa (8):** không có hình mới. s06-04 và s06-05 là nơi hình dải khối giúp nhiều nhất, nhưng vẫn chỉ có chữ.
- **Liên kết ví dụ–toán (8):** (3) gắn đúng với câu (b). Nhưng `branch` không có số, (1) và (3) không thay số được, và vế phải của (3) không kể lại được từ trang. Ý 3 chưa đầy đủ.
- **Cân bằng trực giác–chứng minh (7,5):** tăng 0,5. (3) lần đầu cho chữ "thường quét" một căn cứ định lượng. Còn thiếu: một con số, và một câu về giả thiết bị bỏ thì hỏng ra sao.
- **Từ lý thuyết đến thuật toán (8):** tăng 0,5. Mâu thuẫn "b ≤ 1" và "khúc Brooklyn dài" đã hết, và (3) là một kế hoạch thực thi đúng. Còn lại: (1) và (3) dùng hai kế hoạch phân cụm khác nhau, và nhánh phân cụm ở s06-03 không có ngưỡng.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 6,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
