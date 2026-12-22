# Nhận xét của Claude CLI (thay Codex): storyboard mạch 6 "— Tổng kết", Bài 12 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/planning/lec-12/storyboard.md` tại `5d4c169` cộng thay đổi chưa commit.
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-storyboard-mach6-gd3-2026-12-22-vong2.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 7,0; Mạch dẫn dắt 8,0; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,5; Cân bằng trực giác–chứng minh 8,5; Từ lý thuyết đến thuật toán 7,5 (điều kiện dừng của mạch này không xét Hiểu trực quan thuật toán). Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem storyboard của mạch 6 "— Tổng kết", Bài 12: tệp `storyboard-mach.md`. Đây là kịch bản lập trước khi dựng trang chiếu.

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
# Rà storyboard mạch 6 "Tổng kết", Bài 12, bản sửa v3 (`lec12-s06-00` … `s06-06`)

## Kể lại như sinh viên

*Tôi là sinh viên học phần lần đầu. Tôi chỉ đọc mục "Mặt trang" và hình dự kiến của bảy trang.*

### 1. Ý đồ của phần này

Trên bảng đăng ký học 400 khối, chỉ mục chỉ thắng phép quét khi giả thiết của nó đúng với truy vấn (`s06-00`). `s06-01` hỏi lại "cấu trúc nào cho một khóa, khoảng, nhiều điều kiện?". Trang trả lời bằng năm thanh ms mỗi truy vấn đặt cạnh vạch mục tiêu 10 ms, và một đồ thị cho thấy chỉ mục không phân cụm thua quét khi số bản ghi khớp vượt 6. Bảng `s06-02` gom mỗi loại truy vấn với cấu trúc, chi phí, giả thiết và số đo trên `takes`. Mạch kết thúc bằng bài 12.8, ba câu tự kiểm tra, bài về nhà và tài liệu.

So với bản trước, tôi kể lại được gần hết. Còn ba chỗ hở:
- **10 ms ở đâu ra?** Vạch chỉ ghi "10 ms: mục tiêu". Trang không cho biết đó là 100 truy vấn mỗi giây ở giờ cao điểm. **Không rút ra được từ trang chiếu (`s06-01`).**
- **Truy vấn khoảng dùng gì?** Câu hỏi nêu ba loại truy vấn, nhưng kết luận chỉ trả lời "một khóa", "nhiều điều kiện" và "khớp nhiều, không phân cụm". Thứ duy nhất tôi thấy về truy vấn khoảng là ô phải, tức trường hợp chỉ mục *thua*. Tôi dễ hiểu nhầm rằng truy vấn khoảng thì quét. **Không rút ra được (`s06-01`).**
- **Vì sao không chọn băm?** Thanh băm (4,1 ms) cũng nằm dưới vạch, cũng viền đậm "đạt", lại nhanh gấp đôi B+-Tree có bộ đệm. Kết luận vẫn chọn B+-Tree. Nhãn "chỉ điểm" có gợi ý, nhưng "một khóa" thì chính là truy vấn điểm. **Không rút ra được (`s06-01`).**

### 2. Từng phương pháp, kể lại từ trang

| Phương pháp | Điều tôi kể được | Điều tôi không kể được |
|---|---|---|
| Quét | 44 ms = 1 lần định vị + 400 khối đọc liền (cặp "400 · 1", nhãn vạch 44 ở ô phải). Rẻ nhất khi khớp nhiều. | — |
| Tìm nhị phân | 9 khối ở 9 chỗ, 36,9 ms, cần tệp xếp. Đọc 9 khối rời gần đắt bằng đọc 400 khối liền. | Vì sao lại là 9 (không cần ở trang tổng kết). |
| B+-Tree, truy vấn điểm | 5 khối, 20,5 ms khi bộ đệm rỗng. Khi đệm ba mức trên thì còn 2 khối, 8,2 ms, dưới vạch. | Ý "mỗi mức một khối" không có. $h_i$ không được nhắc lại (`s06-02`). |
| Băm | 1 khối, 4,1 ms, "chỉ điểm, băm đều"; bảng ghi "trong bộ nhớ". | "Trong bộ nhớ" là gì của băm? Vì sao không chọn băm? **Không rút ra được (`s06-01`, `s06-02`).** |
| B+-Tree, truy vấn khoảng | Bảng: một cận, giả thiết "phân cụm, hay $m\le6$", "5 nút". | 5 nút cho truy vấn nào: "8 bản ghi" không có trên trang. Không có trong kết luận. **Không rút ra được (`s06-01`, `s06-02`).** |
| Chỉ mục không phân cụm, nhiều bản ghi khớp | Kể được trọn: 4 nút cộng $m$ lần đọc rời, mỗi lần 4,1 ms. Đường thẳng cắt vạch 44 giữa $m=6$ (41) và $m=7$ (45,1). Với $m=2\,000$: 109 nút + 2 000 lần đọc rời, ≥ 8 646,9 ms. | Vì sao "4 nút" thành "109 nút" (nhiều lá). Lỗi nhỏ. |
| TRỘN | Bảng: dùng cho nhiều điều kiện, danh sách xếp theo định danh, tới 10 000 phép so trên `takes`. | Kết luận của `s06-01` không nhắc TRỘN, dù đây là thuật toán chính của bài toán 2. Tôi không biết khi nào dùng TRỘN, khi nào dùng bitmap. **Không rút ra được (`s06-01`).** |
| Bitmap | 2 khối, 313 phép AND. Trong bảng nó cùng nhóm với TRỘN. So 313 với 10 000 thì thấy rẻ hơn. | Cột "Truy vấn" ghi "ít giá trị", không ghi "nhiều điều kiện, ít giá trị". Đường kẻ nhóm không có nhãn. "Số liên tiếp" là số gì? 2 khối là mới tìm ra định danh, còn đọc bản ghi thì sao? **Không rút ra được (`s06-02`).** |
| Chỉ mục đảo | Dùng cho từ khóa, danh sách liền nhau, xếp. | $q$, $b_i$ là gì; không có số trên `takes`. **Không rút ra được (`s06-02`).** |

### 3. Từng công thức, kể lại từ trang

| Công thức | Kể lại được | Không kể lại được |
|---|---|---|
| $(4+m)\cdot4{,}1$ (`s06-01`) | Đủ: 4 nút từ gốc xuống, $m$ lần đọc rời, mỗi lần đọc 4,1 ms. Vượt 44 thì quét rẻ hơn. | — |
| 44 ms; ≥ 8 646,9 ms | 44 = 1 định vị + 400 khối. 8 646,9 = (109 + 2 000) lần đọc × 4,1. | — |
| 10 ms | Là mục tiêu. | Vì sao là 10. **(`s06-01`)** |
| $h_i+1$ | Cộng 1 là khối bản ghi. | $h_i$ đo gì. **(`s06-02`)** |
| $1+c$ | "1" là một thùng. | $c$ là gì; đây là kỳ vọng hay chính xác. **(`s06-02`)** |
| $\le h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | Có dấu ≤ nên là cận trên. | Ba số hạng đo gì; $n$ là gì. **(`s06-02`)** |
| $\le\lvert L_1\rvert+\lvert L_2\rvert$ | Tổng độ dài hai danh sách là cận. | **Mâu thuẫn với `s06-04` câu 3:** với $3+3$, bảng cho 6, đáp án là 5. |
| $\lceil n_r/w\rceil$ | Số bản ghi chia cho một số nào đó; trên `takes` ra 313. | $w$ là gì. **(`s06-02`)** |
| $q$ lần tra $+\,q\,t_S+\sum_ib_i\,t_T$ | Có định vị và truyền. | $q$, $b_i$. **(`s06-02`)** |
| $t_S+b_r\,t_T$ | Khớp với "1 định vị + 400 khối" ở `s06-01`. | — |
| $2h_i+1$ (`s06-03`) | Số nút ghi khi chèn; trên `takes` là 9. | — |

**Hệ quả.** Công thức trung tâm của mạch, $(4+m)\cdot4{,}1$ so với 44, giờ kể lại được trọn. Đây là tiến bộ lớn nhất của bản v3. Ý 1 còn hở ở truy vấn khoảng và ở băm. Ý 3 vẫn hở ở mọi ký hiệu của bảng `s06-02`. Vì vậy "Ý đồ", "Hiểu trực quan" và "Liên kết ví dụ–toán" chưa đạt 9.

---

## Đối chiếu với nhận xét trước

| Đề xuất của lần trước | Đã làm? | Mức độ |
|---|---|---|
| `s06-01`: sửa cặp quét thành "400 · 1" | Có | Tốt. |
| `s06-01`: ô trái về ms mỗi truy vấn, vạch 10 ms | Có | Tốt. Nhãn vạch ghi "10 ms: mục tiêu" thay vì "10 ms: 100 lượt/giây", nên mất nguồn của con số. |
| `s06-01`: năm giả thiết dưới thanh, "chỉ điểm" cho băm | Có | Nhãn có, nhưng thanh băm vẫn viền đậm "đạt" và kết luận không nói vì sao bỏ băm. Mâu thuẫn chưa gỡ. |
| `s06-01`: ngoặc ba phần của $(4+m)\cdot4{,}1$, nhãn vạch 44, hai vùng có chữ, điểm $m=6$, $m=7$, nhãn 109 nút | Có | Rất tốt. Ô phải giờ là một chứng minh bằng hình. |
| `s06-01`: "Nhắc lại" theo câu hỏi trung tâm | Có | Câu hỏi nêu ba loại truy vấn, nhưng kết luận chỉ trả lời hai loại cộng trường hợp thua. Câu hỏi trung tâm của ghi chú có vế "chỉ đọc vài khối", mà bản nhắc lại đã bỏ. |
| `s06-01`: bài toán 2 dùng số trên `takes` (bitmap 2 khối, 313 AND) | Có | Tốt, không còn số của bảng giảng viên. Nhưng TRỘN, thuật toán chính của bài toán 2, biến mất khỏi kết luận, và "nhiều điều kiện: bitmap" bỏ điều kiện "ít giá trị". |
| `s06-01`: "không phân cụm" ở ý thứ ba | Có | Tốt. |
| `s06-01`: dòng ứng dụng PostgreSQL | Bác (M6-8) | Chấp nhận. Còn một hệ quả: xem `s06-02`, bitmap. |
| `s06-02`: nhóm theo hai bài toán | Có một phần | Có đường kẻ đậm nhưng không có nhãn. Hàng "ít giá trị" chưa đổi thành "nhiều điều kiện, ít giá trị". |
| `s06-02`: tách giả thiết của băm | Có | Tốt (hàng riêng). |
| `s06-02`: đơn vị cột `takes` | Có | Tốt. Thiếu "8 bản ghi" ở hàng khoảng, nên "5 nút" không gắn với truy vấn nào. |
| `s06-02`: $m\le6$ sang cột giả thiết; "≤" ở hàng khoảng | Có | Tốt. |
| `s06-02`: dòng "Ký hiệu:" | **Không** (xuống ghi chú diễn giả vì trần 60) | Sinh viên không đọc ghi chú diễn giả. Đây là lý do chính khiến ý 3 hở. |
| `s06-02`: bỏ tham chiếu sai, đặt câu hỏi (b) lên trang | Có một phần | Tham chiếu giờ đúng (câu 1, 2 của `s06-04`) nhưng vẫn trỏ tới trang sau hai trang. |
| `s06-03`: số 9 nút | Có | Tốt. |
| `s06-04`: hai câu chọn cấu trúc §6 (b), (c); bỏ câu trùng hình | Có một phần | Có câu chọn cấu trúc, nhưng **mất vế "hỏng khi?"**, tức nửa sau của mục tiêu 5. Câu 3 mới mâu thuẫn với cận trong bảng. |
| `s06-05`: đánh dấu 12.8 trên lớp | Có | Tốt (cột "Trên lớp"). Đủ 12.1–12.18. |
| `s06-06`: §15.3.2 riêng, §14.6.1, Note 15.1 | Có | Tốt. Còn thiếu Chương 2 Hình 2.8 (nguồn của `takes`) và §31.7, vốn có trong danh mục của ghi chú. |

---

## Kiểm trình tự NT-DSFA-14

Mạch 6 không có khái niệm mới, nên các bước 5–7 và 9 không áp dụng. Các bước còn lại xét theo chức năng tổng kết.

| Bước | Mạch 6 làm gì | Lệch |
|---|---|---|
| 1. Bài toán | "Nhắc lại" ở `s06-01` | **Lệch nhỏ.** Câu hỏi nêu ba loại truy vấn, kết luận không trả lời loại "khoảng". |
| 2. Ví dụ | Mọi số trên `takes` | Đạt. Đã thống nhất về một bảng. |
| 3. Ứng dụng thực tế | Vạch 10 ms (Tình huống 12.1), ô phải $m=2\,000$ (Tình huống 12.2) | **Lệch.** Không nói 10 ms đến từ "100 truy vấn mỗi giây, giờ cao điểm". Ô phải không nhắc `grade`, nên không thấy đây là một tình huống thật. Giới hạn của Tình huống 12.1 (cả bảng chỉ 1,6 MB, bộ đệm giữ được) không có ở đâu, nên câu "B+-Tree có bộ đệm" thiếu đối trọng. |
| 4. Tính chất, có chứng minh | Ô phải `s06-01`: $(4+m)\cdot4{,}1\le44\iff m\le6$ bằng hình | Đạt. |
| 8. Đánh giá | Cột chi phí `s06-02` | **Lệch.** Cận TRỘN ghi $\lvert L_1\rvert+\lvert L_2\rvert$, trong khi MĐ 12.33, `s04-05` và đáp án câu 3 dùng $\lvert L_1\rvert+\lvert L_2\rvert-1$. Bỏ chữ "kỳ vọng" nên $1+c$ đọc như số chính xác. Không có bộ nhớ, dù 12.8 ngay sau hỏi về chi phí lưu và cập nhật. |
| 10. Bài tập cuối mạch | `s06-03` (12.8) đứng **trước** câu tự kiểm tra `s06-04` | **Lệch thứ tự.** Bài tập cuối mạch nên đứng sau cùng (trước bài về nhà). Thứ tự hiện tại còn buộc `s06-02` trỏ tới trang sau hai trang. Đổi `s06-03` ↔ `s06-04` thì gỡ được cả hai. |
| Mục tiêu 5 | Bảng mạch: "chọn cấu trúc … và nêu giả thiết làm lựa chọn hỏng" | **Lệch.** Không câu nào ở `s06-04` hỏi "hỏng khi?". |

Ngoài mạch: bảng mạch ở storyboard chung ghi cột câu hỏi của mạch 6 là "bốn câu tự kiểm tra", trong khi `s06-04` có ba câu. `s06-04` gắn `topic-23` (Tóm tắt), nhưng ba câu lấy từ §6 (`topic-20`).

---

## Vấn đề và đề xuất theo trang

### `lec12-s06-00` — Trang tiêu đề
Đạt. Không sửa.

### `lec12-s06-01` — Vấn đề trung tâm (ưu tiên 1)

**1. Kết luận phải trả lời đủ câu hỏi, và nêu điều kiện.** Để vừa trần 30, đưa câu hỏi lên tiêu đề (tiêu đề không tính vào số đếm): "Vấn đề trung tâm: cấu trúc nào cho từng loại truy vấn?". Mặt trang khi đó chỉ còn kết luận, khoảng 23 từ:
- "**Kết luận:**"
- "một khóa, khoảng: B+-Tree, có đệm;"
- "nhiều điều kiện: TRỘN; ít giá trị thì bitmap;"
- "khớp nhiều, không phân cụm: quét."

Như vậy cả ba loại truy vấn đều có câu trả lời. TRỘN trở lại đúng vai thuật toán chính, bitmap đúng vai cải tiến, và mỗi lựa chọn mang điều kiện của nó, khớp với dòng dẫn "chỉ thắng khi giả thiết đúng".

**2. Gỡ mâu thuẫn ở thanh băm.** Đổi nhãn giả thiết của thanh băm thành "chỉ điểm; khoảng 52 ms" (số ở §3.4 của ghi chú). Bỏ viền đậm "đạt" của thanh này, hoặc viền nét đứt kèm nhãn "chỉ điểm". Sinh viên khi đó thấy ngay: băm nhanh nhất cho một giá trị, nhưng hệ cũng cần truy vấn khoảng.

**3. Hình `throughput-bars-slide.svg`: một trục ms chung cho hai ô.** Hiện ô trái đặt ms theo chiều ngang, ô phải đặt ms theo chiều dọc. Cùng con số 44 vì thế là một vạch đứng bên trái và một vạch ngang bên phải, và sinh viên phải tự xoay hình trong đầu. Đề xuất:
- **Trục dọc chung "ms mỗi truy vấn", 0–60**, ở mép trái. Hai đường ngang kéo suốt cả hai ô:
  - nét đứt ở 10 ms, nhãn "10 ms: 100 lượt/giây";
  - nét liền ở 44 ms, nhãn "quét: 1 định vị + 400 khối".
- **Ô trái, "Một khóa"**: năm cột đứng (thay cho thanh ngang), giảm dần 44, 36,9, 20,5, 8,2, 4,1. Mỗi cột **chia hai đoạn**, giống hình `s01-08`:
  - đoạn định vị màu `term-b`, nhãn "định vị", lần lượt 4, 36, 20, 8, 4 ms;
  - đoạn truyền màu `term-a`, nhãn "truyền", lần lượt 40, 0,9, 0,5, 0,2, 0,1 ms.

  Hình chia đoạn thay được cặp "khối · định vị" (bỏ được khoảng 10 nhãn) và cho thấy ngay bài học "định vị đắt": cột quét gần như toàn đoạn truyền, bốn cột còn lại gần như toàn đoạn định vị. Dưới chân cột là tên và giả thiết, chữ xám, mỗi nhãn ≤ 5 âm tiết. Nếu giữ cặp số, phải có tiêu đề cột "khối · định vị" một lần, vì "400 · 1" đứng một mình thì khó đọc.
- **Ô phải, "Khớp nhiều, không phân cụm"** (đổi từ "khoảng", vì Tình huống 12.2 là điều kiện bằng trên `grade`): giữ nguyên đường $(4+m)\cdot4{,}1$, ngoặc ba phần, hai điểm 41 và 45,1, hai vùng có chữ. Đường thẳng bắt đầu ở 16,4 ms khi $m=0$, cắt đường 44 kéo sang từ ô trái. Mũi tên ra ngoài khung ghi thêm "`grade` phổ biến" phía trên "m = 2 000". Nhãn "109 nút" nên có "(nhiều lá)", để sinh viên không thắc mắc vì sao 4 nút thành 109.
- **Dưới ô trái, dải "Nhiều điều kiện"**: hai nhãn "TRỘN: 10 000 phép so" và "bitmap: 313 AND · 2 khối", với "313 ≪ 10 000" làm điểm nhấn. Thêm nhãn nhỏ "chưa kể đọc bản ghi", vì 2 khối chỉ là khối bitmap. Nhãn này gợi lại đúng ý PostgreSQL đã bị bác ở mặt trang mà không cần thêm câu.

Mật độ: bản hiện tại có khoảng 38 nhãn trên hai ô, khó giữ chữ ≥ 16 px khi deck rộng 390 px. Dùng cột chia đoạn và bỏ cặp số thì còn khoảng 28 nhãn.

### `lec12-s06-02` — Bảng tổng kết (ưu tiên 2)

1. **Nhãn cho hai nhóm.** Đổi ô "điểm" thành "một khóa: điểm", và ô "ít giá trị" thành "…, ít giá trị", đặt ngay dưới "nhiều điều kiện" để đọc nối tiếp. Đường kẻ đậm khi đó có nghĩa.
2. **Sửa cận TRỘN** thành "$\min$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$" theo MĐ 12.33 và `s04-05`. Công thức trong ô không tính vào số đếm. Bảng sẽ khớp đáp án 3 và 5 của câu 3 ở `s06-04`.
3. **Gắn ký hiệu vào số, không tốn chữ.** Gộp cột "Chi phí" và `takes` thành một cột "Chi phí (`takes`)", có phép thay số trong ô:
   - $h_i+1=4+1$: 5 khối, 20,5 ms;
   - $1+c=1+0$: 1 khối, 4,1 ms;
   - $\le4+\lfloor8/10\rfloor+1=5$ nút (khi 8 bản ghi);
   - $\lceil10\,000/32\rceil=313$ phép AND;
   - $t_S+400\,t_T=44$ ms.

   Sinh viên tự đọc ra $h_i=4$, $n_r=10\,000$, $w=32$, $m=8$, $b_r=400$. Bỏ cột tiết kiệm được một tiêu đề. Ký hiệu còn treo là $c$ (thùng tràn), $w$ (bit mỗi từ), $q$, $b_i$. Muốn sinh viên kể lại đủ ý 3, cần xin điều phối viên ngoại lệ cho một dòng "Ký hiệu:" khoảng 9–13 từ ngoài trần 60. Nếu không, ghi rõ trong storyboard rằng mạch này chấp nhận ý 3 hở ở bốn ký hiệu đó.
4. **"Số liên tiếp"** viết thành "đánh số liền", hoặc như ghi chú: "bản ghi đánh số liên tiếp".
5. **"Việc của sinh viên"**: sau khi đổi `s06-03` ↔ `s06-04` (xem dưới), câu hỏi tự kiểm tra đứng ngay sau bảng, nên tham chiếu thành "trang kế".

### Đổi thứ tự `s06-03` ↔ `s06-04`

Thứ tự đề xuất: bảng `s06-02`, rồi câu tự kiểm tra (dùng bảng ngay), rồi 12.8 (bài tổng hợp, bước 10, đứng cuối mạch), rồi bài về nhà. Không đổi số trang, không đổi nội dung.

### `lec12-s06-04` — Câu hỏi tự kiểm tra (ưu tiên 2)

- **Đưa vế "hỏng khi?" trở lại** để kiểm đủ mục tiêu 5. Câu 2 hiện có đáp án "5 nút" in sẵn trong bảng, nên nó thành câu tra bảng. Đề xuất viết lại: "8 bản ghi của một sinh viên: cấu trúc nào? Nếu chỉ mục không phân cụm?" Đáp án: B+-Tree phân cụm, 5 nút; không phân cụm thì $m=8>6$, quét rẻ hơn (NX 12.21). Câu này buộc sinh viên dùng ô phải của `s06-01`, chứ không chỉ chép một ô của bảng.
- **Câu 1**: "`semester` và `grade` cùng lúc, vài giá trị: cấu trúc nào, hỏng khi?". Chữ "cùng lúc" tránh việc đọc thành hai truy vấn riêng.
- **Giữ trần 40**: hai thay đổi trên thêm khoảng 6 từ. Bù bằng cách rút câu 3 thành "$3+3$ định danh: TRỘN so ít nhất, nhiều nhất?" (bớt khoảng 3 từ). Nếu vẫn vượt, bỏ "hỏng khi" ở câu 1 và giữ ở câu 2.

### `lec12-s06-03` — Bài tập 12.8
Đạt. Nếu `exercises.md` có số tổ hợp thuộc tính của `takes`, thêm vào dòng nhắc lại, chẳng hạn "6 thuộc tính: 63 tổ hợp, mỗi tổ hợp tới 9 nút mỗi lần chèn". Sinh viên khi đó tự thấy chi phí chèn nhân lên bao nhiêu. Không có số trong nguồn thì giữ nguyên.

### `lec12-s06-05` — Bài tập về nhà
Đạt.

### `lec12-s06-06` — Tài liệu tham khảo
Thêm "Chương 2, Hình 2.8" (nguồn của `takes`) và §31.7, theo danh mục của ghi chú.

### Storyboard chung
Sửa cột "Câu hỏi của mạch" của mạch 6 từ "bốn câu" thành "ba câu". Xem lại `note-topic-id` của `s06-04` (§6 là `topic-20`).

---

## Tóm tắt ưu tiên

1. **`s06-01`:**
   - đưa câu hỏi lên tiêu đề;
   - viết lại kết luận cho đủ ba loại truy vấn, có TRỘN, kèm điều kiện "ít giá trị";
   - gỡ mâu thuẫn ở thanh băm ("khoảng 52 ms", bỏ viền "đạt");
   - nhãn "10 ms: 100 lượt/giây";
   - dùng trục ms dọc chung cho hai ô, cột chia đoạn định vị/truyền.
2. **`s06-04`:** thêm "hỏng khi?" cho mục tiêu 5; viết lại câu 2 để hỏi trường hợp không phân cụm.
3. **`s06-02`:** sửa cận TRỘN thành $\lvert L_1\rvert+\lvert L_2\rvert-1$; thay số vào ô chi phí; đặt nhãn cho hai nhóm; xin quyết định về dòng ký hiệu.
4. **Thứ tự:** đổi `s06-03` ↔ `s06-04`.
5. **Nhỏ:**
   - `s06-06`: thêm Chương 2 Hình 2.8 và §31.7;
   - bảng mạch ở storyboard chung: "ba câu";
   - `note-topic-id` của `s06-04`.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 7 |
| Mạch dẫn dắt | 8 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7,5 |
| Cân bằng trực giác–chứng minh | 8,5 |
| Từ lý thuyết đến thuật toán | 7,5 |
