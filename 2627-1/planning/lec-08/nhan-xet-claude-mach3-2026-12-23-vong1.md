# Nhận xét của Claude CLI (thay Codex): mạch 3 "Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 15 trang (lec08-s03-00, lec08-s03-01, lec08-s03-02, lec08-s03-03, lec08-s03-04, lec08-s03-05, lec08-s03-06, lec08-s03-07, lec08-s03-08, lec08-s03-09, lec08-s03-10, lec08-s03-11, lec08-s03-12, lec08-s03-13, lec08-s03-14).
- Điểm: Ý đồ của mạch 7,5; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,0; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/3

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 15 trang của phần này, đúng thứ tự trình chiếu (lec08-s03-00, lec08-s03-01, lec08-s03-02, lec08-s03-03, lec08-s03-04, lec08-s03-05, lec08-s03-06, lec08-s03-07, lec08-s03-08, lec08-s03-09, lec08-s03-10, lec08-s03-11, lec08-s03-12, lec08-s03-13, lec08-s03-14), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec08-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Báo cáo góp ý mạch 3: “Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa” (lec08-s03-00 … s03-14)

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ trên 15 trang, cộng với những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Ở mạch 2, mẫu theo khóa giữ một tỷ lệ cố định a/b, nên mẫu lớn dần theo dòng. Kho chỉ chứa được G = 10⁸ bộ, và tỷ lệ cố định nào rồi cũng làm mẫu vượt kho: 1/10 vượt sau 1/3 tháng, 1/30 vượt sau 1 tháng (s03-01). Vì vậy cần mẫu có cỡ bị chặn.

Phần này đi qua hai lời giải. Nếu thống kê tính theo khóa (người dùng), ta hạ ngưỡng băm mỗi khi mẫu vượt ngân sách, nhờ đó mẫu vẫn trọn khóa nhưng khóa nhiều bộ dễ bị bỏ. Nếu thống kê tính theo từng bộ (trung vị độ dài truy vấn), ta dùng hồ chứa: giữ đúng s bộ, mỗi bộ có mặt với xác suất s/r. Phần kết bằng bài tập cho thấy hồ chứa không giữ trọn khóa.

Những chỗ không rút ra được từ trang chiếu:
- Con số 3·10⁸ bộ mỗi tháng (s03-01) đến từ đâu. Trang không ghi dòng có 3·10⁹ bộ/tháng; con số này chỉ xuất hiện ở mạch 6, tức sau phần này.
- Vì sao phải chuyển từ ngưỡng giảm dần sang hồ chứa (giữa s03-07 và s03-08). Không trang nào nói “khi câu hỏi theo từng bộ thì không cần trọn khóa, và ta muốn đúng s bộ”.
- Điều kiện làm hồ chứa không tầm thường là **độ dài dòng r chưa biết trước** (nếu biết r thì chỉ cần rút s vị trí từ đầu). Điều kiện này không được nêu ở s03-08 và s03-10.

### 2. Các phương pháp

**(a) Tỷ lệ cố định a/b (mạch 2, nhắc ở s03-01)**
- Ý tưởng: giữ khóa có h(κ) < a, với a cố định từ trước.
- Vấn đề: cỡ mẫu tăng tuyến tính theo thời gian, nên luôn có lúc vượt G.

**(b) Lấy mẫu với ngưỡng giảm dần (s03-02 → s03-07)**
- Ý tưởng trong một câu: nhận khóa có băm không vượt ngưỡng τ; khi mẫu vượt G thì bỏ trọn giá trị băm lớn nhất đang có và hạ τ xuống ngay dưới nó.
- Từng bước:
  1. Lúc đầu ngưỡng nằm ở thùng cuối, nên nhận mọi bộ.
  2. Mỗi bộ đến: tính thùng của khóa; nếu thùng không vượt ngưỡng thì cho vào mẫu.
  3. Nếu mẫu đông hơn ngân sách: tìm thùng lớn nhất còn có bộ, bỏ toàn bộ các bộ ở thùng đó, dời vạch ngưỡng về ngay bên trái thùng đó. Các thùng trống ở giữa được nhảy qua.
  4. Lặp bước 3 đến khi mẫu vừa ngân sách.
- Vì sao giải được vấn đề: mỗi lần bỏ là bỏ cả một thùng, mà quyết định chỉ phụ thuộc thùng của khóa, nên khóa nào có mặt thì có đủ bộ. Vòng lặp bảo đảm |W| ≤ G.
- Khác (a): ngưỡng không cố định mà chỉ dời sang trái, theo dữ liệu.
- Hạn chế (s03-07): khóa nhiều bộ dễ bị bỏ. An có 3 bộ chỉ còn trong 2/6 thứ tự băm; Bình và Chi còn trong 3/6.

Những chỗ không rút ra được từ trang chiếu:
- **s03-02:** không ghi G bằng bao nhiêu. Ngoặc “vượt G” chỉ trùm thùng 0–4, không trùm cột ở thùng 6, trong khi chính cột này làm mẫu vượt. Sinh viên không biết vì sao bỏ một cột là đủ.
- **s03-03:** sinh viên không tự hiểu vì sao gọi `SO-NGƯỠNG(…, τ+1)`. Phải nhớ rằng SO-NGƯỠNG ở mạch 2 là phép so “h < a”. Ngoài ra b dùng ở dòng khởi tạo nhưng không có trong Đầu vào.
- **s03-04:**
  - Trang không ghi dòng năm bộ theo thứ tự (An, Bình, An, An, Chi) và không ghi các giá trị băm 0/7/4 lấy từ h₃ của mạch 2.
  - Cột “G = 3: 3, 4→3, 4→3” không có nhãn “sau bộ r = …”.
  - Không ghi hộp vàng là bộ An mới đến.
  - Muốn kể lại từng bước, sinh viên phải tự dựng lại dòng từ mạch 1.
- **s03-04 và s03-07 mâu thuẫn bề ngoài.** Lời giải s03-04 ghi “mẫu theo khóa a = 4”, gợi ý mỗi khóa có mặt với xác suất 4/10 như mạch 2. Nhưng s03-07 cho An 2/6. Trang không giải thích rằng ở đây a do dữ liệu và h quyết định, nên công thức a/b của mạch 2 (vốn cần a cố định trước) không còn áp dụng.
- **s03-06:** trang không nói vì sao tổng số lần bỏ ≤ r. Lý do là mỗi bộ vào một lần và ra tối đa một lần, và đây chính là lõi của lập luận khấu hao. Trang cũng không nói một bước đơn lẻ có thể tốn đến cỡ G thao tác (xấu nhất), và không giải thích vì sao “bỏ một bộ” chỉ O(1) trên chỉ mục có thứ tự.
- **s03-07:** trang không nêu quy tắc “mẫu cuối là các khóa băm nhỏ nhất, cộng dồn số bộ ≤ G”. Thiếu quy tắc này thì sinh viên không tự lập lại được bảng. Trang cũng không cho thấy “tỷ lệ lặp nghiêng về người gõ ít” bằng con số nào.

**(c) Giữ mỗi phần tử độc lập với xác suất s/r (phương án hỏng, s03-08 phải)**
- Ý tưởng: mỗi phần tử tự tung đồng xu 2/5.
- Hỏng vì số phần tử được giữ là ngẫu nhiên, có thể vượt 2 ô.
- **Không rút ra được từ trang chiếu (s03-08):** con số “tràn: 0,32” là Pr[≥ 3 trong 5 phần tử được giữ] nhưng trang không ghi.

**(d) Lấy mẫu hồ chứa (s03-08 → s03-14)**
- Ý tưởng trong một câu: s phần tử đầu nạp thẳng vào hồ; từ phần tử thứ r trở đi rút một số j đều trong 1…r. Nếu j ≤ s thì phần tử mới thay ô j, còn không thì bỏ.
- Từng bước:
  1. Đếm r.
  2. Hồ chưa đầy thì nạp vào ô kế tiếp.
  3. Hồ đã đầy thì rút một số; số đó vừa quyết định có nhận hay không (xác suất s/r) vừa quyết định ô nào bị thay (mỗi ô 1/r) (s03-09).
- Vì sao giải được vấn đề:
  - Hồ luôn có đúng min(r, s) phần tử.
  - Mỗi phần tử có mặt với xác suất s/r. Theo bậc thang ở s03-08, một phần tử đã giữ phải có lúc bị thay thì xác suất mới tụt đúng mức được. Theo s03-12, phần tử cũ sống sót vì j không trúng ô của nó.
- Khác ngưỡng giảm dần:
  - Số rút mới mỗi lần, không băm từ khóa, nên không trọn khóa.
  - Chỉ thay đúng một ô, không bỏ cả cụm.
  - Cỡ đúng s, không chỉ ≤ G.
  - O(1) mỗi phần tử thay vì O(log G).

Những chỗ không rút ra được từ trang chiếu:
- **s03-08:** dòng a x c y z k c toàn chữ cái, không thấy liên hệ với “độ dài truy vấn”. Định nghĩa 08.15 đặt dưới hình, nhưng hình đã dùng xác suất 2/r của định nghĩa.
- **s03-14:** lời giải dùng “mọi tập 100 vị trí như nhau”. Định lý 08.17 (s03-12) chỉ chứng minh xác suất có mặt của **từng** phần tử, không chứng minh phân phối đều trên các tập s phần tử. Vì vậy Pr[U = 0] và Pr[U = 10] dựa trên một khẳng định chưa có trên trang.

### 3. Các công thức chính

- **s03-02: nhận khi h(κ) ≤ τ; a = τ + 1.**
  - h(κ) là thùng của khóa, τ là vạch ngưỡng hiện tại.
  - a = τ + 1 đổi sang ngôn ngữ mạch 2 (số thùng được giữ).
  - Kể được.
- **s03-05: W = {xᵢ : i ≤ r, h(κ(xᵢ)) ≤ τ}, |W| ≤ G.**
  - Mẫu đúng bằng mọi bộ đã đọc có thùng không vượt τ, và không vượt ngân sách.
  - Ý 2 “(c, τ] trống” nghĩa là giữa thùng lớn nhất có bộ và vạch ngưỡng không có bộ nào đã đọc. Do đó dời vạch về c − 1 sau khi bỏ c vẫn giữ đúng dạng trên.
  - Kể được, nhưng phải tự vẽ trục thùng trong đầu. Trang thiếu ý vòng lặp dừng vì mỗi vòng bỏ ít nhất một bộ.
- **s03-06: tổng chi phí chia r ra O(log G).**
  - Kể được “chi phí trung bình mỗi bộ”.
  - Không rút ra được vì sao tổng bị chặn (s03-06), như đã nêu ở mục 2(b).
- **s03-07: 2/6 và 3/6.** Đây là đếm thứ tự đều. Kể được kết quả nhưng không kể được cách ra từng hàng (thiếu quy tắc cộng dồn ≤ G).
- **s03-08: tràn 0,32.** Không rút ra được từ trang chiếu (s03-08).
- **s03-12: Pr[xᵢ ∈ W_{r+1}] = (s/r)·(1 − 1/(r+1)) = s/(r+1).**
  - (1) xᵢ đang có mặt sau bước r.
  - (2) Số j rút cho phần tử mới không trúng ô của xᵢ.
  - Tích hai thừa số là xác suất còn mặt sau bước r + 1.
  - Ví dụ 2/4·4/5 = 2/5 khớp bậc thang ở s03-08 (bậc r = 4 → 5), nhưng trang không chỉ ra sự khớp này.
  - Kể được.
- **s03-13: s(1 + ln((r+1)/(s+1))) ≤ s + Σ s/i ≤ s(1 + ln(r/s)).**
  - (1) s lần nạp hồ.
  - (2) Phần tử thứ i được ghi với xác suất s/i; cộng lại ra số lần thay ô.
  - Ba điều không rút ra được từ trang chiếu (s03-13):
    - Đại lượng ở giữa là **kỳ vọng**; trang không ghi 𝔼.
    - Hai cận ln đến từ đâu (so tổng với tích phân 1/x).
    - Vì sao đếm số lần ghi lại quan trọng.
- **s03-14: 𝔼[U] = 10·100/1000; Pr[U = 0] = C(990,100)/C(1000,100).**
  - 𝔼[U] kể được: mỗi bộ của An có mặt với 1/10, cộng lại.
  - Hai xác suất dùng tính chất chưa chứng minh (xem mục 2(d)).

---

## Đối chiếu trình tự NT-DSFA-14

Theo mục tiêu học tập ở mạch 1 (“Duy trì mẫu theo khóa dưới ngân sách”, “Chứng minh xác suất có mặt của hồ chứa”), **cả hai thuật toán đều là thuật toán chính**, nên cả hai phải đi đủ vòng.

| Bước | Ngưỡng giảm dần | Hồ chứa | Lệch |
|---|---|---|---|
| Bài toán | s03-01 (chỉ có hình); Đầu vào/Đầu ra mãi đến s03-03 mới có | s03-08 (Định nghĩa 08.15, đặt dưới hình) | **Lệch nhẹ:** cả hai thiếu phát biểu bài toán trước ý tưởng. Hồ chứa thiếu “r chưa biết trước”. Không có câu chuyển từ ngưỡng sang hồ chứa. |
| Ví dụ | s03-01 ✓ | s03-08 ✓ | — |
| Ứng dụng | mạch 1 (s01-15: OpenTelemetry) ✓ | mạch 1 (Dropwizard) ✓ | Đúng quy tắc nêu một lần. |
| Tính chất bài toán | s03-01 (tỷ lệ cố định nào cũng vượt) ✓ | s03-08 (phải có lúc thay; giữ độc lập thì tràn) ✓ | Ngưỡng thiếu tính chất “bỏ trọn khóa nên cỡ mẫu chỉ ≤ G, có thể ≪ G”. |
| Ý tưởng | s03-02 ✓ | s03-09 ✓ | — |
| Mã giả, hàm con có tên | s03-03 ✓ (HẠ-NGƯỠNG; gọi lại TRÍCH-KHÓA, SO-NGƯỠNG) | s03-10 ✓ (NẠP-HỒ, RÚT-VỊ-TRÍ) | **Lệch nhẹ:** cả hai bỏ thủ tục trả lời (“khi có truy vấn”) của khuôn ba thủ tục (s01-08, s02-07). `τ+1` không chú thích. |
| Ví dụ chạy tay ngay sau, hiện dần | s03-04 ✓ (hình hiện dần) | s03-11 ✓ (bảng hiện dần) | **s03-04:** lượt bấm 3 vẽ vạch “τ = 3: bỏ Chi” trước khi lời giải hiện ở lượt 4, nên lộ đáp án câu hỏi. Không có dải dòng r, khóa, h. |
| **Cài đặt** | **thiếu** | **thiếu** | **Lệch:** mạch 2 (s02-09) và mạch 4 (s04-07) đều có trang cài đặt. |
| Đánh giá: bất biến | s03-05 ✓ | s03-12 (quy nạp, nhưng không gọi là bất biến) ✓ | Ngưỡng thiếu ý dừng vòng lặp. s03-14 dùng tính chất mạnh hơn s03-12. |
| Đánh giá: thời gian, bộ nhớ | s03-06 ✓ (bộ nhớ chỉ nằm trong “Mô hình”) | s03-13 ✓ | — |
| Đánh giá: tốt nhất, xấu nhất, trung bình | **thiếu** (xấu nhất một bước ~G; tốt nhất không bỏ) | **thiếu** (ghi ít nhất s, nhiều nhất r; mới có trung bình) | **Lệch.** |
| Cải tiến (vòng rút gọn) | không có | không có (Vitter 1985 đã có trong tài liệu tham khảo s06-06) | **Lệch.** Xem đề xuất ở phần ngân sách trang. |
| Bài tập cuối mạch | — | s03-14 ✓ | Một bài cho cả mạch, có so sánh với ngưỡng (“An không trọn khóa”); chấp nhận được. |

---

## Vấn đề và đề xuất theo trang (ưu tiên giảm dần)

### Ưu tiên 1: những chỗ sinh viên không tự kể lại được

**s03-14 + s03-12: lời giải dùng tính chất chưa chứng minh.**
Thêm một dòng vào s03-12, thay chỗ của dòng “Phần tử mới: …” (gộp dòng đó vào chú thích (2)):

> *Hệ quả.* Cùng quy nạp: mọi tập s vị trí có xác suất 1/C(r, s).

Trên s03-14, ghi rõ (a) chỉ cần Định lý 08.17 (tuyến tính kỳ vọng), còn (b) cần Hệ quả.

**s03-04: ví dụ ngưỡng giảm dần không tự đứng được.**
- Thêm **dải dòng** phía trên trục thùng: năm ô r = 1…5 ghi “An 0 · Bình 7 · An 0 · An 0 · Chi 4” và nhãn “h = h₃ (mạch 2)”. Mỗi lượt bấm tô ô đang đến.
- Cột đếm đổi thành bảng nhỏ ba cột “r | |W| | τ” với các dòng 3 | 3 | 9 → 4 | 4→3 | 6 → 5 | 4→3 | 3. Dòng vượt G tô đỏ “4 > G”.
- Hộp vàng ghi nhãn “bộ mới”.
- **Sửa thứ tự lượt bấm:** lượt 3 chỉ hiện Chi vào thùng 4 với nhãn “|W| = 4 > G, c = ?”. Vạch “τ = 3: bỏ Chi” hiện cùng lời giải ở lượt 4.
- Viết lại lời giải: “c = 4 nên τ = 3: W có dạng mẫu theo khóa với a = 4, **nhưng a do dữ liệu chọn**, nên không còn xác suất a/b (xem s03-07).”

**s03-07: thiếu quy tắc và hệ quả.**
- Thêm câu đầu trang: “Dòng: An 3 bộ, Bình 1, Chi 1. Mẫu cuối = các khóa có băm nhỏ nhất, cộng dồn số bộ ≤ G.”
- Thêm cột “Cộng dồn” (ví dụ hàng 1: “A 3 | +B = 4 > 3”) và cột “|W| cuối” (3, 3, 1, 2, 2, 1). Cột sau cho thấy hai điều cùng lúc: khóa nặng dễ bị bỏ, và ngân sách có thể bị dùng rất ít (hàng Bình: 1/3). Cũng nên tô màu ô An trong cột “Mẫu cuối”.
- Thêm dòng **Trực quan**: “Khóa nặng chiếm nhiều chỗ: chỉ lọt khi đứng đầu hàng băm.”
- Thêm con số cho tiêu đề “tỷ lệ lặp nghiêng”: mẫu đo được tỷ lệ lặp 1/2 với xác suất 2/6, và đo được 0 với xác suất 4/6.

**s03-08: cầu nối và nhãn số.**
- Câu đầu trang thay bằng: “Trung vị độ dài truy vấn: câu hỏi theo **từng bộ**, không cần trọn khóa; dòng dài **chưa biết trước**; muốn **đúng s** bộ, mỗi bộ cùng xác suất.”
- Đưa Định nghĩa 08.15 lên trên hình.
- Nhãn “tràn: 0,32” đổi thành “Pr[≥ 3 trong 5 được giữ] ≈ 0,32”.
- Trục bậc thang thêm vạch r = 1…7 thẳng hàng với các ô dòng phía trên, và nhãn đường “2/r”.

**s03-06: lõi khấu hao chưa hiện.**
- Thêm câu **Trực quan**: “Mỗi bộ vào chỉ mục một lần, ra tối đa một lần: tổng số lần bỏ ≤ r.”
- Có thể vẽ mỗi bộ mang hai “đồng xu” (vào, ra), mỗi thao tác tiêu một đồng.
- Thêm dòng “Xấu nhất một bộ: một lần HẠ-NGƯỠNG bỏ tới cỡ G bộ. Tốt nhất: không bỏ.”
- Ghi rõ bộ nhớ: G + 1 bộ cộng τ.

**s03-13: kỳ vọng và cận.**
- Viết 𝔼[số lần ghi] ở vế giữa.
- Thêm hình nhỏ: các cột cao s/i với i = s+1…r nằm giữa hai đường cong s/x lệch nhau một đơn vị. Diện tích dưới đường cong cho ra ln, giải thích hai cận.
- Nối với s03-11: “ví dụ chạy tay ghi 4 lần, kỳ vọng 3,57”.
- Thêm “tốt nhất s lần ghi, xấu nhất r lần”.

### Ưu tiên 2: trực quan hóa và độ chính xác

- **s03-02:**
  - Ghi G = 6 trên hình (6 bộ ở thùng 0–4 cộng 2 bộ ở thùng 6 thành 8 > 6). Kéo ngoặc “vượt G” trùm cả cột thùng 6, đổi nhãn thành “8 bộ > G = 6”.
  - Hiện dần ba lượt: (1) mẫu vượt; (2) tìm c = 6; (3) gạch cột, dời vạch, nhảy qua thùng 7–8.
- **s03-03:**
  - Chú thích dòng so ngưỡng thành `▷ so ngưỡng: h ≤ τ`.
  - Đầu vào thêm b.
  - Thêm dòng `khi có truy vấn: tính trên W ▷ trả lời` để giữ khuôn ba thủ tục; làm tương tự ở s03-10.
- **s03-05:** thêm câu “mỗi vòng bỏ ≥ 1 bộ nên vòng dừng”. Nếu còn chỗ, thêm trục thùng nhỏ tô khoảng (c, τ] “không có bộ đã đọc”.
- **s03-09:** dòng cuối bổ sung so sánh mà sinh viên sẽ hỏi: “Dùng ngưỡng giảm dần với khóa = bộ cũng giữ được ≤ G bộ, nhưng tốn O(log G) và cần băm; hồ chứa O(1), đúng s.” Câu này nối với bài 08.2 của mạch 2 (khóa mỗi bộ một giá trị).
- **s03-12:** thêm hình nhỏ bên phải, dùng lại hình s03-09 với r + 1 = 5: hồ hai ô, xᵢ = a ở ô 1, dải j = 1…5, ô j = 1 viền đỏ “a bị thay: 1/5”, bốn ô còn lại “a còn: 4/5”. Chú thích nối với ví dụ: “2/4 · 4/5 = 2/5: bậc r = 4 → 5 của s03-08”.
- **s03-01:** câu đầu thêm “dòng 3·10⁹ bộ/tháng”. Thêm Đầu vào/Đầu ra của bài toán: “dòng bộ, khóa, kho G, r chưa biết; mẫu trọn khóa, |W| ≤ G sau mỗi bộ”.

### Ưu tiên 3: bước còn thiếu trong trình tự

- **Cài đặt (cả hai thuật toán):** không thêm trang, gộp vào trang chi phí.
  - **s03-06** đổi tên thành “Cài đặt và chi phí khấu hao” và chuyển lên **trước s03-05**, theo đúng thứ tự tác giả dùng ở mạch 4 (s04-07 trước s04-08). Điểm cần lưu ý:
    - Chỉ mục theo giá trị băm, mỗi nút một nhóm bộ: bỏ cả nhóm khi nút ở đỉnh; giải thích “bỏ một bộ O(1)”.
    - Hạt giống của h rút một lần như mạch 2.
    - b lớn để ít trùng băm, vì trùng băm làm bỏ nhiều khóa một lúc.
  - **s03-13** đổi tên thành “Cài đặt và chi phí: hồ chứa”. Thêm hai gạch đầu dòng:
    - RÚT-VỊ-TRÍ phải đều trên {1…r}: tránh lấy dư lệch, r dùng số nguyên 64 bit.
    - Rút mới mỗi lần, không dùng băm của phần tử thay cho số rút (phần tử lặp sẽ tương quan).
  - Để có chỗ trên s03-13, rút dòng s = 100 còn “≈ 1 020,5 ≈ 0,1 % r” và bỏ khoảng [1 020,0; 1 021,0].
- **Cải tiến:** đề xuất **không thêm trang**, vì trần đã kín (xem dưới). Ghi một dòng trỏ trên s03-13: “Cải tiến: nhảy cóc qua các phần tử bị bỏ, số lần rút ≈ số lần ghi (Vitter 1985, Ghi chú bài giảng)”. Vòng rút gọn đầy đủ (ý tưởng, mã giả, độ phức tạp) đưa vào ghi chú bài giảng. Nhờ vậy độ lệch này được thừa nhận rõ ràng thay vì im lặng.

---

## Ngân sách trang (NT-DSFA-16)

Đếm theo `cac-mach-khac.md` và mạch này:

| Mạch | Số trang |
|---|---|
| 1 | 15 |
| 2 | 13 |
| 3 | 15 |
| 4 | 13 |
| 5 | 9 |
| 6 | 7 |
| **Phần giảng** | **72** |

Phần giảng đúng bằng trần. Mạch 7 (bài tập trên lớp) không tính vào phần giảng.

Mọi đề xuất trên **không thêm trang**:
- Cài đặt gộp vào s03-06 và s03-13.
- Hệ quả về tập s phần tử gộp vào s03-12, thay dòng “Phần tử mới”.
- Cầu nối, bảng trace và cột bổ sung nằm trên các trang sẵn có (s03-04, s03-07, s03-08).
- Cải tiến chỉ là một dòng trỏ; phần đầy đủ đưa ra ghi chú bài giảng.

Số trang mạch 3 giữ nguyên 15.

---

## Chấm điểm

Mục Kể lại chưa làm được đầy đủ chỉ từ mặt trang:
- Ý 1 thiếu cầu nối và điều kiện r chưa biết.
- Ý 2 thiếu dòng của ví dụ s03-04, quy tắc ở s03-07 và lý do khấu hao.
- Ý 3 thiếu nguồn số 0,32, ý nghĩa kỳ vọng và cận ln, và tính chất dùng ở s03-14.

Vì vậy ba tiêu chí có điều kiện đều dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 7,5 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
