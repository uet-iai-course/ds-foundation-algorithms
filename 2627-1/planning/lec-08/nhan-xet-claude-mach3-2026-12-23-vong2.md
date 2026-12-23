# Nhận xét của Claude CLI (thay Codex): mạch 3 "Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa", Bài 08 (2026-12-23)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html` tại `a46d209` cộng thay đổi chưa commit; 15 trang (lec08-s03-00, lec08-s03-01, lec08-s03-02, lec08-s03-03, lec08-s03-04, lec08-s03-05, lec08-s03-06, lec08-s03-07, lec08-s03-08, lec08-s03-09, lec08-s03-10, lec08-s03-11, lec08-s03-12, lec08-s03-13, lec08-s03-14).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-23-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-08-dong-du-lieu-mo-hinh-lay-mau-va-loc.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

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
# Nhận xét bản sửa mạch 3 "Mẫu cỡ cố định: ngưỡng giảm dần và lấy mẫu hồ chứa" (lec08-s03-00 … s03-14)

**Tóm tắt.** Bản sửa chỉ đổi phần chữ trên bốn trang: s03-01, s03-03, s03-08 và s03-14. Ba chỗ hổng lớn nhất của lần trước vẫn còn nguyên:

- **s03-04:** ví dụ ngưỡng giảm dần không có dải dòng, và hình vẫn lộ đáp án trước lời giải.
- **s03-07:** chưa có quy tắc để tự dựng lại các hàng của bảng.
- **s03-14:** lời giải dựa trên một tính chất chưa có trên trang. Bản sửa chỉ đặt tên cho tính chất đó ("Mệnh đề 08.18"), vẫn không phát biểu nó.

Các bước Cài đặt, xấu nhất/tốt nhất và Cải tiến vẫn chưa có. Mạch vẫn 15 trang, toàn bài vẫn 72 trang, đúng bằng trần.

---

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ trên 15 trang, cộng với những gì đã học ở mạch 1–2.)*

### 1. Ý đồ của phần này

Mẫu theo khóa ở mạch 2 giữ một tỷ lệ cố định a/b, nên mẫu lớn theo dòng. Dòng có 3·10⁹ bộ mỗi tháng, kho chỉ chứa G = 10⁸ bộ. Với tỷ lệ 1/10, mẫu vượt kho sau 1/3 tháng; với 1/30, sau 1 tháng. Tỷ lệ cố định nào rồi cũng vượt kho (s03-01), nên cần một mẫu có cỡ bị chặn.

Phần này đưa ra hai cách:

- **Ngưỡng giảm dần**, cho thống kê theo khóa: hạ ngưỡng băm mỗi khi mẫu vượt ngân sách. Mẫu vẫn trọn khóa, nhưng khóa nhiều bộ dễ bị bỏ.
- **Hồ chứa**, cho thống kê theo từng bộ khi độ dài dòng r chưa biết (ví dụ trung vị độ dài truy vấn): giữ đúng s bộ, mỗi bộ có mặt với xác suất s/r.

Bài tập cuối mạch cho thấy hồ chứa không giữ trọn khóa.

- *Đã khá hơn lần trước:* số 3·10⁹ bộ/tháng đã có trên s03-01, và "theo bộ; r chưa biết" đã có trên s03-08.
- **Không rút ra được từ trang chiếu (s03-07 → s03-08):** vì sao bài toán theo bộ không dùng luôn ngưỡng giảm dần, chẳng hạn coi mỗi bộ là một khóa như Bài tập 08.2 ở mạch 2.
- **Không rút ra được từ trang chiếu (s03-08):** vì sao "r chưa biết" lại quan trọng. Nếu biết trước r, chỉ cần rút sẵn s vị trí từ đầu.
- **Không rút ra được từ trang chiếu (s03-01):** bài toán chưa có Đầu vào/Đầu ra trước khi vào ý tưởng. Mãi đến khung mã giả (s03-03) mới có.

### 2. Các phương pháp

**(a) Tỷ lệ cố định a/b (mạch 2, nhắc lại ở s03-01)**

- Ý tưởng: giữ khóa có h(κ) < a, với a chọn từ trước.
- Vì sao chưa đủ: cỡ mẫu tăng tuyến tính theo thời gian, nên sớm muộn cũng vượt G.

**(b) Ngưỡng giảm dần (s03-02 → s03-07)**

- **Ý tưởng trong một câu:** nhận bộ khi thùng của khóa không vượt vạch τ; khi mẫu vượt G thì bỏ trọn thùng lớn nhất còn có bộ và dời vạch về ngay bên trái thùng đó.
- **Từng bước:**
  1. Lúc đầu vạch nằm ở thùng cuối, nên mọi bộ đều được nhận.
  2. Mỗi bộ đến: tính thùng của khóa; nếu thùng không vượt vạch thì ghi vào mẫu.
  3. Nếu mẫu đông hơn G: tìm thùng lớn nhất có bộ, bỏ hết các bộ trong thùng đó, dời vạch sang trái thùng đó. Các thùng trống được nhảy qua.
  4. Lặp bước 3 đến khi mẫu không vượt G.
- **Vì sao giải được vấn đề:** mỗi lần bỏ là bỏ trọn một thùng, và quyết định chỉ nhìn thùng của khóa, nên khóa nào có mặt thì có đủ bộ. Vòng lặp bảo đảm cỡ mẫu không vượt G.
- **Khác (a):** vạch không cố định từ trước mà chỉ dời sang trái, tùy theo dữ liệu.
- **Hạn chế (s03-07):** An có 3 bộ, chỉ còn trong mẫu ở 2/6 số thứ tự băm; Bình và Chi còn ở 3/6.

Những chỗ không rút ra được từ trang chiếu:

- **s03-02:** trang không ghi G. Ngoặc "vượt G" chỉ trùm 6 bộ ở thùng 0–4, không trùm 2 bộ ở thùng 6. Đọc đúng theo hình thì 6 bộ đã vượt G, nên bỏ cột thùng 6 vẫn chưa đủ. Hình đang nói ngược với thuật toán.
- **s03-04:**
  - Trang không ghi thứ tự đến của năm bộ (An, Bình, An, An, Chi).
  - Cột "G = 3: 3, 4→3, 4→3" không có nhãn r.
  - Hộp vàng không ghi là bộ mới đến.
  - Sinh viên phải tự dựng lại dòng từ s01-11 và s02-08.
- **s03-04 và s03-07 lệch nhau bề ngoài:** lời giải s03-04 viết "mẫu theo khóa a = 4", gợi nhớ xác suất a/b = 4/10 của mạch 2. Nhưng s03-07 cho An 2/6.
- **s03-05:** trang không nói vì sao vòng HẠ-NGƯỠNG dừng.
- **s03-06:**
  - Không nói vì sao tổng số lần bỏ không vượt r: mỗi bộ vào một lần và ra tối đa một lần.
  - Không nói một bộ đơn lẻ có thể kéo theo việc bỏ cỡ G bộ. Thiếu ý này thì sinh viên không hiểu vì sao phải nói "khấu hao".
- **s03-07:** trang thiếu quy tắc "mẫu cuối = các khóa có băm nhỏ nhất, cộng dồn số bộ không vượt G", nên sinh viên không tự lập lại được từng hàng. Tiêu đề nói "tỷ lệ lặp nghiêng" nhưng bảng không có con số tỷ lệ lặp nào.

**(c) Giữ mỗi phần tử độc lập với xác suất 2/5 (phương án hỏng, nửa phải s03-08)**

- Ý tưởng: mỗi phần tử tự tung một đồng xu riêng.
- Vì sao hỏng: số phần tử được giữ là ngẫu nhiên. Nhãn mới "giữ ≥ 3: 0,32" đã đọc được, nhưng chưa nói rõ 0,32 là xác suất (có thể bị hiểu nhầm là tỷ lệ).

**(d) Hồ chứa (s03-08 → s03-14)**

- **Ý tưởng trong một câu:** s phần tử đầu nạp thẳng vào hồ; mỗi phần tử sau đó rút một số j đều trong 1…r, nếu j ≤ s thì thay ô j, không thì bỏ.
- **Từng bước:** đếm r; hồ chưa đầy thì nạp vào ô kế tiếp; hồ đã đầy thì rút j. Một số j quyết định cùng lúc nhận hay không (2/5) và ô nào bị thay (mỗi ô 1/5) (s03-09).
- **Vì sao giải được vấn đề:**
  - Hồ luôn có min(r, s) phần tử (s03-11).
  - Phần tử cũ chỉ ở lại khi j không trúng ô của nó, nên xác suất có mặt tụt đúng theo bậc thang s/r (s03-08, s03-12).
- **Khác ngưỡng giảm dần (s03-09):** j được rút mới mỗi lần, không băm từ khóa; mỗi lần chỉ thay một ô.

Những chỗ không rút ra được từ trang chiếu:

- **s03-14:** lời giải dựa vào "mọi tập 100 vị trí đồng khả năng (Mệnh đề 08.18)". Mệnh đề này không có trên trang nào. Định lý 08.17 chỉ nói về từng phần tử riêng lẻ.
- **s03-10:** Đầu ra chỉ ghi "min(r, s) phần tử", không ghi bảo đảm s/r, trong khi đó là cốt lõi của Định nghĩa 08.15.

### 3. Các công thức chính

- **s03-02 / s03-03: nhận khi h(κ) ≤ τ; a = τ + 1; `SO-NGƯỠNG(…, τ+1)`.**
  - h(κ) là thùng của khóa, τ là vạch hiện tại.
  - Nhờ chú thích mới `▷ h(κ) ≤ τ`, sinh viên khớp được với SO-NGƯỠNG "h < a" của mạch 2.
  - Kể được.
- **s03-05: W = {xᵢ : i ≤ r, h(κ(xᵢ)) ≤ τ}, |W| ≤ G.**
  - Mẫu đúng bằng mọi bộ đã đọc có thùng không vượt vạch.
  - "(c, τ] trống": giữa thùng lớn nhất có bộ và vạch không còn bộ nào, nên dời vạch về c − 1 vẫn giữ đúng dạng trên.
  - Kể được. Thiếu ý vòng lặp dừng.
- **s03-06: tổng chi phí chia r ra O(log G).** Kể được ý "trung bình mỗi bộ". **Không rút ra được từ trang chiếu (s03-06):** vì sao tổng bị chặn.
- **s03-07: 2/6 và 3/6.**
  - Kể được: đó là đếm trên 6 thứ tự đồng khả năng.
  - **Không rút ra được từ trang chiếu (s03-07):** vì sao mỗi hàng ra đúng mẫu cuối đó.
- **s03-08: s/r, 0,32.**
  - s/r: bậc thang 1, 1, 2/3, 2/4, … thẳng hàng với dải 7 ô. Kể được.
  - 0,32: hiểu là "khả năng giữ từ 3 trở lên"; cách tính (nhị thức 5 lần, p = 2/5) không có, nhưng không cần cho mạch.
- **s03-12: Pr[xᵢ ∈ W_{r+1}] = s/r · (1 − 1/(r+1)) = s/(r+1).**
  - (1) xᵢ đang có mặt sau bước r.
  - (2) j rút cho phần tử mới không trúng ô của xᵢ, vì "mỗi ô trúng 1/(r+1)".
  - Tích hai thừa số là xác suất còn mặt sau bước r + 1. Kể được.
  - Trang không chỉ ra rằng 2/4 · 4/5 = 2/5 chính là bậc r = 4 → 5 ở s03-08, và (2) chính là hình s03-09.
- **s03-13: s(1 + ln((r+1)/(s+1))) ≤ s + Σ s/i ≤ s(1 + ln(r/s)).**
  - (1) s lần nạp hồ.
  - (2) Phần tử thứ i được ghi với xác suất s/i; tổng là kỳ vọng số lần thay ô.
  - Nhãn "kỳ vọng" và "tích phân 1/x" có trên trang, nên kể được ý chính.
  - **Không rút ra được từ trang chiếu (s03-13):** vì sao cận dưới có (r+1)/(s+1) còn cận trên có r/s, và vì sao số lần ghi lại đáng đếm.
- **s03-14: 𝔼[U] = 10 · 100/1000 = 1; Pr[U = 0] = C(990, 100)/C(1000, 100).**
  - (a) kể được từ Định lý 08.17 cộng tuyến tính kỳ vọng.
  - **(b) không rút ra được từ trang chiếu (s03-14):** dùng Mệnh đề 08.18, mà mệnh đề này không có trên trang.

*Kiểm số:*

| Trang | Số trên trang | Kiểm lại |
|---|---|---|
| s03-08 | 0,32 | Pr[Bin(5; 0,4) ≥ 3] = 0,317 |
| s03-13 | 920,5 | 100·(H₁₀₆ − H₁₀₀) = 920,5 |
| s03-13 | [1 020,0; 1 021,0] | cận 1 020,03 và 1 021,03 |
| s03-13 | 3,57 ∈ [3,39; 3,83] | 3,567 ∈ [3,386; 3,833] |
| s03-14 | 0,347 | 0,347 |
| s03-14 | 6,6·10⁻¹¹ | ≈ 6,6·10⁻¹¹ |
| s03-07 | các hàng của bảng | khớp quy tắc cộng dồn ≤ G |

Tất cả đều đúng.

---

## Đối chiếu với nhận xét lần trước

| Đề xuất lần trước | Trạng thái | Đánh giá |
|---|---|---|
| s03-01: ghi "dòng 3·10⁹ bộ/tháng" | **Đã làm** | Tốt: phép tính 1/10 → 3·10⁸ tự đứng được. |
| s03-01: thêm Đầu vào/Đầu ra của bài toán | Chưa | Bài toán vẫn chỉ được nêu bằng hình. |
| s03-02: ghi G, kéo ngoặc trùm cả cột thùng 6, hiện dần 3 lượt | Chưa | Ngoặc sai lệch vẫn còn (xem Ưu tiên 1). |
| s03-03: chú thích dòng so ngưỡng | **Đã làm** (`▷ h(κ) ≤ τ`) | Tốt, gỡ được chỗ khó hiểu của `τ+1`. |
| s03-03, s03-10: thêm thủ tục trả lời | Chưa | Vẫn lệch khuôn ba thủ tục của s01-08 và s02-07. |
| s03-04: dải dòng, bảng r \| \|W\| \| τ, nhãn "bộ mới", sửa lượt bấm, viết lại lời giải | **Chưa làm mục nào** | Theo `mach.md`, hình có 4 khung, còn lời giải hiện ở lượt bấm 4. Vạch "τ = 3: bỏ Chi" vì vậy hiện trước lời giải: vẫn lộ đáp án. |
| s03-05: thêm ý vòng lặp dừng | Chưa | — |
| s03-06: lý do khấu hao, xấu nhất/tốt nhất | Chưa | — |
| s03-07: quy tắc cộng dồn, cột cộng dồn, Trực quan, con số cho tiêu đề | Chưa | — |
| s03-08: câu cầu nối | **Làm một phần** ("theo bộ; r chưa biết") | Đúng hướng nhưng còn cụt: chưa nói "không cần trọn khóa", "muốn đúng s", và vì sao r chưa biết làm bài toán khó. |
| s03-08: đưa Định nghĩa 08.15 lên trên hình | Chưa | Hình vẫn dùng 2/r trước khi định nghĩa xuất hiện. |
| s03-08: nhãn 0,32 | **Làm một phần** ("giữ ≥ 3: 0,32") | Đọc được; nên ghi rõ "Pr[…]". |
| s03-08: căn trục bậc thang với dải ô | **Đã có** (thêm "mỗi ô: một bộ"; các bậc thẳng hàng với ô 3…7) | Tốt. |
| s03-09: so với ngưỡng giảm dần khi coi mỗi bộ là một khóa | Chưa | — |
| s03-12: thêm Hệ quả về tập s phần tử | **Chưa**; s03-14 chỉ ghi tên "Mệnh đề 08.18" | **Chưa đạt:** khoảng trống vẫn còn, chỉ được đặt tên, và tên trỏ tới một mệnh đề sinh viên không thấy trên trang nào. |
| s03-12: hình nhỏ nối với s03-09 và s03-08 | Chưa | — |
| s03-13: ghi 𝔼, hình tích phân, nối với s03-11, tốt nhất/xấu nhất | **Làm một phần** (chú thích có "kỳ vọng", "tích phân 1/x"; Mô hình ghi "s ô nhớ") | Vế giữa vẫn chưa ghi là 𝔼[số lần ghi]; chưa nối với 4 lần ghi ở s03-11. |
| Cài đặt: gộp vào s03-06 và s03-13 | Chưa | Bước Cài đặt vẫn vắng ở cả hai thuật toán. |
| Cải tiến: một dòng trỏ tới Vitter | Chưa | — |

**Kết luận:** 3 đề xuất đã làm, 4 làm một phần, khoảng 13 chưa làm. Phần đã làm đều đúng hướng nhưng là phần nhẹ nhất. Những đề xuất quyết định sinh viên có tự kể lại được hay không (s03-04, s03-07, s03-12/14) thì chưa được làm.

---

## Đối chiếu trình tự NT-DSFA-14 (bản hiện tại)

Theo mục tiêu học tập ở s01-03 ("Duy trì mẫu theo khóa dưới ngân sách", "Chứng minh xác suất có mặt của hồ chứa"), cả hai thuật toán đều là thuật toán chính, nên cả hai phải đi đủ vòng.

| Bước | Ngưỡng giảm dần | Hồ chứa | Lệch |
|---|---|---|---|
| Bài toán | s03-01, chỉ có hình; Đầu vào/Đầu ra đến s03-03 mới có | s03-08: dòng đầu và Định nghĩa 08.15 nằm dưới hình | **Lệch:** cả hai chưa phát biểu bài toán trước ý tưởng. Chưa có câu chuyển từ thuật toán này sang thuật toán kia. |
| Ví dụ | s03-01 ✓ | s03-08 (dòng a x c y z k c) ✓ | — |
| Ứng dụng | s01-15 (OpenTelemetry) ✓ | s01-15 (Dropwizard) ✓ | Đúng quy tắc nêu một lần ở mạch 1. |
| Tính chất bài toán | s03-01: tỷ lệ cố định nào cũng vượt ✓ | s03-08: phải có lúc thay; giữ độc lập thì tràn ✓ | — |
| Ý tưởng | s03-02 ✓, nhưng hình sai lệch ở ngoặc | s03-09 ✓ | — |
| Mã giả, hàm con có tên, gọi lại | s03-03 ✓ | s03-10 ✓ | **Lệch nhẹ:** thiếu thủ tục trả lời. Đầu ra s03-10 thiếu bảo đảm s/r. |
| Ví dụ chạy tay ngay sau mã giả, hiện dần | s03-04: có hiện dần | s03-11 ✓ | **Lệch ở s03-04:** không có dải dòng; lượt bấm 3 lộ đáp án. |
| **Cài đặt** | **thiếu** | **thiếu** (chỉ có dòng Giả thiết ở s03-10) | **Lệch.** Mạch 2 (s02-09) và mạch 4 (s04-07) đều có trang cài đặt. |
| Đánh giá: bất biến và cách giữ | s03-05 ✓, thiếu ý dừng | s03-12 (quy nạp) ✓ | s03-14 dùng một tính chất mạnh hơn s03-12. Tổng kết s06-05 trích "Mệnh đề 08.14" nhưng s03-05 không đánh số. |
| Đánh giá: thời gian, bộ nhớ | s03-06 ✓ | s03-13 ✓ | — |
| Đánh giá: tốt nhất, xấu nhất, trung bình | **thiếu** | **chỉ có trung bình** | **Lệch.** |
| Cải tiến (vòng rút gọn) | không có | không có | **Lệch.** Vitter (1985) có trong tài liệu tham khảo s06-06 nhưng không được nhắc trong mạch. |
| Bài tập cuối mạch | — | s03-14 ✓ | Một bài cho cả mạch, có đối chiếu với ngưỡng giảm dần; chấp nhận được. |

---

## Vấn đề và đề xuất theo trang

### Ưu tiên 1: những chỗ sinh viên chưa tự kể lại được

**s03-02: hình đang nói ngược với thuật toán.**

- Ghi G = 6 trên hình.
- Kéo ngoặc trùm cả 8 bộ (thùng 0–6), nhãn "8 bộ > G = 6".
- Ghi số cho hai vạch: "τ cũ = 8", "τ ← c − 1 = 5".
- Hiện dần ba lượt:
  1. Mẫu 8 bộ, ngoặc đỏ.
  2. Mũi tên chỉ cột thùng 6, nhãn "c = 6: băm lớn nhất".
  3. Gạch cột thùng 6, dời vạch qua thùng 7–8, ngoặc đổi thành "6 ≤ G ✓".

**s03-04: ví dụ chưa tự đứng được và còn lộ đáp án.** Đây là đề xuất quan trọng nhất còn lại.

- **Dải dòng phía trên trục thùng:** năm ô "r=1 An·0 | r=2 Bình·7 | r=3 An·0 | r=4 An·0 | r=5 Chi·4", nhãn "h = h₃ (s02-08)". Mỗi lượt bấm tô ô đang đến; hộp của bộ mới trên trục thùng tô cùng màu ô đó (thay cho hộp vàng không nhãn).
- **Cột phải thay bằng bảng nhỏ "r | |W| | τ":** "3 | 3 | 9", rồi "4 | 4 > G → 3 | 6", rồi "5 | 4 > G → 3 | 3". Hai ô "4 > G" tô đỏ.
- **Lượt bấm:**
  1. r = 1–3.
  2. r = 4: bỏ Bình, vạch dời về τ = 6.
  3. r = 5: Chi rơi vào thùng 4, nhãn "|W| = 4 > G: c = ?". Chưa vẽ vạch mới.
  4. Gạch Chi, vạch τ = 3, hiện lời giải.
- **Lời giải viết lại:** "c = 4 nên τ = 3. W có dạng mẫu theo khóa a = 4, **nhưng a do dữ liệu chọn**, nên không suy ra xác suất 4/10 (xem s03-07)."

**s03-07: thiếu quy tắc để tự dựng bảng.**

- **Câu đầu trang thay bằng:** "An 3 bộ, Bình 1, Chi 1; G = 3. Mẫu cuối = các khóa có băm nhỏ nhất, cộng dồn số bộ ≤ G."
- **Thêm cột "Cộng dồn"** giữa hai cột hiện có, ví dụ "A: 3 ✓, +B = 4 > 3 ✗" hoặc "B: 1, +C = 2, +A = 5 ✗". Tô ô An trong cột "Mẫu cuối".
- **Thêm dòng Trực quan:** "Khóa nặng chiếm nhiều chỗ: chỉ lọt khi đứng đầu hàng băm."
- **Con số cho tiêu đề:** dùng ngay "An có mặt 2/6 < Bình 3/6: mẫu nghiêng về người gõ ít". Có thể thêm: "tỷ lệ lặp gộp trên mẫu: 1/2 với 2/6, 0 với 4/6; kỳ vọng 1/6 < 1/4 thật".

**s03-12 + s03-14: phát biểu Mệnh đề 08.18 ngay trên trang.**

- **Trên s03-12:** thay dòng "Phần tử mới: …" bằng:
  > **Mệnh đề 08.18** (cùng quy nạp): mọi tập s vị trí có xác suất 1/C(r, s).

  Ý "phần tử mới nhận s/(r+1)" gộp vào chú thích (2).
- Nếu còn chỗ, thêm một dòng lý do: "tập không chứa phần tử mới: ở lại với (r+1−s)/(r+1); tập chứa phần tử mới: đến từ r+1−s tập, mỗi tập 1/(r+1). Cả hai ra (r+1−s)/((r+1)·C(r, s)) = 1/C(r+1, s)."
- **Trên s03-14:** ghi rõ "(a) chỉ cần Định lý 08.17 và cộng kỳ vọng; (b) cần Mệnh đề 08.18".

**s03-08: hoàn thành câu cầu nối.** Dòng đầu đổi thành:

> "Trung vị độ dài truy vấn: tính **theo bộ**, không cần trọn khóa; muốn **đúng s** bộ, mỗi bộ cùng xác suất; **r chưa biết** (biết r thì chỉ cần rút trước s vị trí)."

- Đưa Định nghĩa 08.15 lên ngay dưới dòng này, trên hình.
- Nhãn 0,32 đổi thành "Pr[giữ ≥ 3 trong 5] ≈ 0,32: tràn hồ".

**s03-06: lõi khấu hao.**

- **Thêm dòng Trực quan:** "Mỗi bộ vào chỉ mục một lần, ra tối đa một lần: tổng số lần bỏ ≤ r."
- **Thêm dòng:** "Xấu nhất một bộ: một lần HẠ-NGƯỠNG bỏ cỡ G bộ, ví dụ khóa có G bộ ở thùng lớn nhất. Tốt nhất: không bỏ." Dòng này giải thích vì sao phải nói "khấu hao".

### Ưu tiên 2: nối ví dụ với toán, không thêm trang

- **s03-12:** thêm chú thích nhỏ "(2): hình s03-09, ô của a bị thay 1/5; 2/4 · 4/5 = 2/5 là bậc r = 4 → 5 ở s03-08." Một dòng này nối liền ý tưởng, hình bậc thang và chứng minh.
- **s03-11:** thêm cột "bị loại": x ở r = 3, a ở r = 5. Thêm nhãn "a bị thay ở r = 5: đúng điều s03-08 báo trước". Cuối bảng ghi "4 lần ghi", để s03-13 trỏ về.
- **s03-13:**
  - Vế giữa viết thành 𝔼[số lần ghi] = s + Σ s/i.
  - Dòng s = 2 đổi thành "≈ 3,57; ví dụ s03-11 ghi 4 lần".
  - Thêm "tốt nhất s lần ghi, xấu nhất r lần".
  - Thêm câu "ghi ít (≈ 0,1 % r): hồ đặt được trên đĩa" để trả lời "vì sao đếm số lần ghi".
  - Để có chỗ, bỏ khoảng [1 020,0; 1 021,0].
- **s03-10:** Đầu ra thêm "mỗi phần tử đã đọc có mặt với xác suất s/r (Định nghĩa 08.15)". Thêm dòng `khi có truy vấn: trả TRUNG-VỊ(W) ▷ trả lời`, vừa giữ khuôn ba thủ tục vừa nối về bài toán trung vị.
- **s03-03:** thêm `khi có truy vấn: tính trên W ▷ trả lời`. Nếu thiếu chỗ thì gộp hai lệnh ở dòng khởi tạo đã có sẵn, hoặc giảm cỡ chữ khung mã một bậc.
- **s03-05:**
  - Thêm "mỗi vòng HẠ-NGƯỠNG bỏ ≥ 1 bộ nên dừng".
  - Đánh số khẳng định này là **Mệnh đề 08.14**, vì s06-05 đã trích số này.
- **s03-09:** dòng cuối nối thêm: "Coi mỗi bộ là một khóa (Bài tập 08.2) thì ngưỡng giảm dần cũng giữ ≤ G bộ, nhưng cần băm và tốn O(log G) mỗi bộ; hồ chứa giữ đúng s bộ, O(1)." Câu này lấp khoảng hở "vì sao đổi thuật toán".
- **s03-01:** dưới câu kết thêm "Bài toán: sau mỗi bộ, W trọn khóa và |W| ≤ G; r chưa biết."

### Ưu tiên 3: bước còn thiếu trong trình tự (gộp, không thêm trang)

- **Cài đặt ngưỡng giảm dần:**
  - Đổi s03-06 thành "Cài đặt và chi phí khấu hao" và đặt trước s03-05, theo tiền lệ s04-07 → s04-08.
  - Ba ý cần lưu ý:
    1. Chỉ mục theo giá trị băm, mỗi nút giữ danh sách bộ, nên bỏ cả nút tốn O(1) mỗi bộ.
    2. Hạt giống của h rút một lần, như s02-09.
    3. b lớn để ít trùng băm, vì trùng băm làm bỏ nhiều khóa một lúc.
- **Cài đặt hồ chứa:**
  - Đổi s03-13 thành "Cài đặt và chi phí: hồ chứa".
  - Hai ý cần lưu ý:
    1. RÚT-VỊ-TRÍ phải đều trên {1…r}: tránh lấy dư làm lệch; r dùng số nguyên 64 bit.
    2. Rút mới mỗi lần, không dùng băm của phần tử thay cho số rút.
- **Cải tiến:** thêm một dòng trỏ trên s03-13: "RÚT-VỊ-TRÍ vẫn gọi r lần; nhảy cóc (Vitter 1985) rút thẳng số phần tử bị bỏ qua, nên số lần rút ≈ số lần ghi (Ghi chú bài giảng)." Vòng rút gọn đầy đủ (ý tưởng, mã giả, độ phức tạp) đưa vào ghi chú bài giảng.
- **s03-14 (tùy chọn):** cho lời giải hiện ở một lượt bấm, để sinh viên thử trước khi xem đáp án.

---

## Ngân sách trang (NT-DSFA-16)

| Mạch | Số trang |
|---|---|
| 1 | 15 |
| 2 | 13 |
| 3 | 15 |
| 4 | 13 |
| 5 | 9 |
| 6 | 7 |
| **Phần giảng** | **72** |

Phần giảng đúng bằng trần; mạch 7 (bài tập trên lớp) không tính vào. **Mọi đề xuất trên đều không thêm trang:**

- Dải dòng và bảng r \| \|W\| \| τ thay cột đếm hiện có trên s03-04.
- Cột cộng dồn nằm trong bảng s03-07.
- Mệnh đề 08.18 thay dòng "Phần tử mới" trên s03-12.
- Cài đặt gộp vào s03-06 và s03-13. Chỗ trống trên s03-13 lấy từ việc bỏ khoảng [1 020,0; 1 021,0].
- Cải tiến chỉ là một dòng trỏ; phần đầy đủ đưa vào ghi chú bài giảng.

Mạch 3 giữ nguyên 15 trang.

---

## Chấm điểm

Bản sửa cải thiện phần cầu nối ở s03-01 và s03-08 và chú thích mã giả ở s03-03, nên "Ý đồ của mạch" nhích lên. Mục Kể lại vẫn chưa làm đầy đủ được chỉ từ mặt trang:

- Ý 1 thiếu lý do đổi thuật toán.
- Ý 2 thiếu dòng của ví dụ s03-04, quy tắc của s03-07 và lý do khấu hao. Hình s03-02 còn sai lệch.
- Ý 3 thiếu Mệnh đề 08.18 cho s03-14 và nguồn gốc hai cận ở s03-13.

Vì vậy cả ba tiêu chí có điều kiện vẫn dưới 9.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
