# Nhận xét của Claude CLI (thay Codex): mạch 7 "Nhóm hàng–cột và khối vuông", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 11 trang (lec02-s07-00, lec02-s07-01, lec02-s07-02, lec02-s07-03, lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-07, lec02-s07-08, lec02-s07-09, lec02-s07-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach7-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 8,0; Từ lý thuyết đến thuật toán 8,5. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhóm hàng–cột và khối vuông" (mạch 7) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/7

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec02-s07-00, lec02-s07-01, lec02-s07-02, lec02-s07-03, lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-07, lec02-s07-08, lec02-s07-09, lec02-s07-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s07-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Mình đã đọc đủ 11 ảnh, `mach.md`, `nhan-xet-truoc.md` và `cac-mach-khac.md`. Báo cáo ở dưới.

# Nhận xét bản sửa lần 4: mạch 7 “Nhóm hàng–cột và khối vuông” (lec02-s07-00 … lec02-s07-10)

## Tóm tắt

So với nhận xét trước, bản này chỉ đổi **hai chỗ**:

- **lec02-s07-04, dòng cuối:** “g = 100, đạt cận” thành “nhóm hàng–cột đạt cận: s = N/g, t = N/g”. Đây là đề xuất #12, nay đã làm phần lớn.
- **lec02-s07-08, dòng Trực quan:** nay là “N³ phép nhân, mỗi giá trị dùng u = N/g lần: H = 3N³/u”. Đây là đề xuất #21–22, mới làm một phần. Câu này còn dễ dẫn sinh viên tính ra 2N³/u thay vì 3N³/u (xem mục 2c bên dưới).

Chín trang còn lại không đổi so với mô tả trong nhận xét trước, kể cả ba chỗ đã xếp “cần sửa trước hết”:

1. Vì sao khối vuông gửi ít hơn khi cùng q (lec02-s07-05).
2. Lời trỏ từ bước cuối của cận dưới tới Bài tập 02.5 (lec02-s07-04).
3. Nhãn a₁₂, b₂₃ và hộp “4 ô riêng: 32” (lec02-s07-01).

Lỗ hổng lớn nhất vẫn nằm ở lec02-s07-05: sinh viên biết khối vuông **làm gì** nhưng không tự nói được **vì sao nó gửi ít hơn**.

---

## Kể lại như sinh viên

*(Mình chỉ dùng ảnh và chữ trên 11 trang, cộng những gì đã học ở mạch 1–6. Từ mạch 6, mình đã biết:*
- *q là số giá trị tối đa mỗi reducer nhận; ρ là số cặp mỗi bản ghi; H = ρ·I với I = 2N²;*
- *nhân theo ô có H = 2N³, và “mỗi giá trị gửi đi chỉ dùng cho một phép nhân”;*
- *ví dụ A = [1 2; 3 4], B = [5 6; 7 8].)*

### 1. Ý đồ của phần này

- **Vấn đề.** Nhân theo ô chỉ cho mỗi reducer q = 2N giá trị, nên phải gửi H = 2·10⁹ cặp ở N = 1000. Nếu reducer chứa được nhiều hơn, chẳng hạn q = 2·10⁴, thì phải gửi thế nào để H nhỏ nhất (lec02-s07-01)?
- **Phần này đi từ đâu tới đâu:**
  1. Gom hàng và cột thành g nhóm để một reducer tính cả một khối. Kết quả là H = 4N⁴/q.
  2. Chứng minh không công việc đơn nào làm tốt hơn, nếu reducer phải tính trọn ô. Nhóm hàng–cột đạt đúng cận này.
  3. Bỏ yêu cầu “tính trọn ô”: cắt thêm chỉ số j, dùng hai công việc. Kết quả là H = 3√2N³/√q, thắng khi q < 8N²/9.
- **Kể được.** Còn một chỗ nhỏ: “cho phép q = 2·10⁴” (lec02-s07-01) không nói ai cho phép, cho phép cái gì. Mình đoán là “mỗi reducer chứa được 2·10⁴ giá trị”.

### 2. Các phương pháp

**(a) Nhân theo nhóm hàng–cột** (lec02-s07-01 → lec02-s07-03)

- *Ý tưởng:* chia N hàng của A và N cột của B thành g nhóm. Mỗi reducer nhận trọn một nhóm hàng và một nhóm cột, rồi tính cả một khối (N/g)×(N/g) của AB.
- *Từng bước:*
  - Map gửi mỗi phần tử của A tới g reducer có cùng nhóm hàng, mỗi nhóm cột một reducer. Phần tử của B được gửi tương tự theo nhóm cột.
  - Reducer duyệt từng ô trong khối, nhặt hàng i và cột k, rồi gọi lại hàm tích vô hướng của mạch 6.
- *Vì sao giải được:* mỗi phần tử chỉ có g bản sao thay vì N. Reducer nhận 16 giá trị thay vì 8, nhưng tính được 4 ô thay vì 1.
- *Khác nhân theo ô:* khóa là một khối chứ không phải một ô. Lấy g = N thì quay về nhân theo ô.
- *Kể được,* nhưng còn ba chỗ phải đoán:
  - Hình ghi “a”, “b”, trong khi bảng ở lec02-s07-03 gọi là a₁₂, b₂₃ (lec02-s07-01).
  - Hộp nét đứt “4 ô riêng: 32” (lec02-s07-01). Mình đoán là 4 reducer theo ô × 8 giá trị.
  - Giá trị nay mang thêm i, khác (A, j, a) ở mạch 6. Trang không nói vì sao (lec02-s07-02). Mình đoán là vì một reducer giữ nhiều hàng.

**(b) Cận dưới cho một công việc** (lec02-s07-04)

- *Ý tưởng:* ô (i,k) chỉ tính được ở reducer có đủ hàng i và cột k. Reducer có s hàng và t cột thì tốn N(s+t) giá trị nhưng chỉ phủ st ô, nhiều nhất khi s = t. Muốn phủ đủ N² ô thì phải gửi nhiều.
- *Từng bước:*
  1. Chặn số ô mỗi reducer phủ được bằng bình phương lượng nó nhận.
  2. Cộng trên mọi reducer; tổng đó phải ít nhất N².
  3. Suy ra ρ ≥ 2N²/q.
  4. Nhóm hàng–cột có s = t = N/g, nên đạt đúng cận.
- *Nay kể được* vì sao nhóm hàng–cột tối ưu: dòng cuối mới “s = N/g, t = N/g” khớp với ô phụ “lớn nhất khi s = t”. Đây là tiến bộ thật.
- **Không rút ra được từ trang chiếu (lec02-s07-04):**
  - *Bước ⟹ cuối,* từ Σq_ω² ≥ 4N⁴ sang ρ ≥ 2N²/q. Trang này không nói bước đó được chứng minh ở đâu. Đến lec02-s07-10 mình mới biết đó là Bài tập 02.5.
  - *Nhãn “phần hàng: bỏ”:* nhãn không nói phần hàng không trọn vẫn chiếm chỗ trong q_ω. Đó mới là lý do bất đẳng thức vẫn đúng khi reducer nhận cả phần hàng.

**(c) Hai công việc với khối vuông** (lec02-s07-05 → lec02-s07-08)

- *Ý tưởng:* chia thêm chỉ số j thành g nhóm. Mỗi reducer nhận một khối vuông của A và một khối vuông của B, rồi tính tổng bộ phận. Công việc 2 cộng g tổng bộ phận của mỗi ô.
- *Từng bước:*
  - Map gửi a_ij tới g reducer cùng nhóm i, cùng nhóm j, mỗi nhóm k một reducer. b_jk được gửi tương tự.
  - REDUCE-TỔNG-BỘ-PHẬN gọi lại REDUCE-KHỐI. Vì L chỉ có các j trong một nhóm, mỗi ô chỉ ra một tổng bộ phận.
  - Công việc 2 giữ nguyên cặp, gom theo ô, rồi cộng.
- *Khác (a):*
  - khóa có ba thành phần, nên có g³ reducer;
  - reducer nhận 2(N/g)² giá trị thay vì 2N²/g;
  - phải trả thêm lượng gửi của công việc 2.
- *Vì sao gửi ít hơn khi cùng q:* **không rút ra được từ trang chiếu (lec02-s07-05, lec02-s07-08).**
  - Câu đầu lec02-s07-05 nói cái gì được nới (“reducer chỉ tính tổng bộ phận”), nhưng không nói vì sao nới thì lợi.
  - Lý do thật là: không phải nhận trọn hàng dài N, nên cùng q thì khối to hơn, cần ít nhóm hơn, ít bản sao hơn. Ở N = 4, q = 8: g = 2 thay vì 4. Mình chỉ thấy được điều này khi tự đặt hai cột g = 4 và g = 2 ở bảng lec02-s07-09 cạnh nhau và tự suy.
- *Hệ số 3 trong H = 3N³/u:* **không rút ra được từ câu Trực quan (lec02-s07-08).**
  - Câu “N³ phép nhân, mỗi giá trị dùng u lần” đọc theo kiểu mạch 6 (mỗi phép nhân 2 giá trị) cho ra 2N³/u, không phải 3N³/u.
  - Muốn ra 3, mình phải tự thay g = N/u vào (1) + (2): 2N³/u + N³/u. Phần N³/u là tổng bộ phận chứ không phải “giá trị dùng u lần”. Câu hiện tại không nói điều đó.
- *Ví dụ 2×2* (lec02-s07-07): kể được.
  - Ô viền 2·7 = 14 nối với dòng MAP của a₁₂, b₂₁.
  - Các thừa số 1, 5, 2, 7 lấy từ A, B ở mạch 6, nhưng trang không nhắc.
  - Câu kết “96 so với 128” không ghi số nào thuộc thuật toán nào.

### 3. Các công thức chính

| Công thức (trang) | Kể bằng lời | Kể được? |
|---|---|---|
| γ(i) = ⌈ig/N⌉ (s07-02) | số thứ tự nhóm chứa hàng i | được, nhờ nhãn nhóm hàng ở hình s07-01; chưa có ví dụ số |
| q = (N/g)N + (N/g)N = 16 (s07-03) | các hàng trọn của nhóm hàng cộng các cột trọn của nhóm cột | được |
| ρ = g; g = 2N²/q; H = ρ·2N² = 4N⁴/q = 64 (s07-03) | mỗi phần tử có g bản sao; viết theo q thì q gấp đôi làm H còn nửa | được (số và tổng quát hiện chung một lượt) |
| “dùng cho N/g = q/(2N) phép nhân” (s07-03) | một giá trị gửi đi được dùng mấy lần | được, nhưng chưa gọi là u, chưa nối với H = 2N³/u |
| st ≤ ((s+t)/2)² ≤ q_ω²/(4N²) (s07-04) | số ô một reducer phủ bị chặn bởi lượng nó nhận | được, nhờ ô phụ “4 ô so với 3 ô” |
| Σq_ω = H = 2N²ρ; Σq_ω²/(4N²) ≥ N² (s07-04) | tổng nhận bằng tổng gửi; các reducer phải phủ đủ N² ô | được |
| Σq_ω² ≥ 4N⁴ ⟹ ρ ≥ 2N²/q (s07-04) | — | **không rút ra được tại s07-04**; được ở s07-10, nhưng s07-04 không trỏ tới đó |
| s = N/g, t = N/g đạt cận (s07-04) | khối của nhóm hàng–cột chính là trường hợp s = t | **được** (mới) |
| x_{iĵk} = Σ_{γ(j)=ĵ} a_ij b_jk; (AB)_ik = Σ_ĵ x_{iĵk} (s07-05) | tổng trên một nhóm j; cộng mọi nhóm j thì ra ô | được (có x_{12̂1}) |
| q = 2(N/g)², g = N√(2/q) (s07-08) | hai khối vuông; đảo lại để tìm g theo q | được |
| H₁ + H₂ = 2N²g + N²g = 3√2N³/√q (s07-08) | (1) mỗi phần tử g bản sao; (2) mỗi ô g tổng bộ phận | được |
| H = 3N³/u, u = N/g (s07-08) | — | **chỉ ra được bằng đại số**; câu Trực quan gợi 2N³/u, **không rút ra được hệ số 3 từ lời trên trang** |
| H = 2N³/u, u = q/2N; H = 3N³/u, u = √(q/2) (đồ thị s07-09) | số lần dùng u của mỗi thuật toán | chỉ ra được bằng cách tự thay g; không có lời nào đặt hai giá trị u cạnh nhau |
| (4N⁴/q)/(3√2N³/√q) > 1 ⟺ q < 8N²/9 (s07-09) | hai công việc thắng bên trái giao điểm | được |
| 4N⁴ ≤ Σq_ω² ≤ q·Σq_ω = q·2N²ρ (s07-10) | mỗi q_ω ≤ q, nên tổng bình phương ≤ q nhân tổng | được |

**Những chỗ cần sửa trước hết:**
1. Vì sao khối vuông gửi ít hơn khi cùng q (s07-05, s07-09).
2. Hệ số 3 trong 3N³/u, và tên u ở lần xuất hiện đầu (s07-08, s07-03).
3. Lời trỏ “Bài tập 02.5” và nghĩa của “phần hàng: bỏ” (s07-04).

---

## Đối chiếu với nhận xét trước

| # | Đề xuất lần trước | Trang | Trạng thái nay | Nhận xét |
|---|---|---|---|---|
| 1 | Phát biểu bài toán con | s07-01 | Đã làm (giữ) | Chữ “cho phép” vẫn mơ hồ |
| 2 | Nhãn a₁₂, b₂₃ trên hình | s07-01 | **Chưa làm** | Ảnh vẫn ghi “a”, “b” |
| 3 | Thay “4 ô riêng: 32” | s07-01 | **Chưa làm** | |
| 4 | Chú thích “▷ giữ i” | s07-02 | **Chưa làm** | |
| 5 | Ví dụ γ(3) = 2 | s07-02 | **Chưa làm** | |
| 6 | Đặt tên u ở s07-03 | s07-03 | **Chưa làm** | Vẫn “dùng cho N/g = q/(2N) phép nhân” |
| 7 | Tách lượt “Tổng quát” | s07-03 | **Chưa làm** | |
| 8, 10 | Giả thiết “cùng reducer”, định nghĩa ω | s07-04 | Đã làm (giữ) | |
| 9 | Giải thích “phần hàng: bỏ” | s07-04 | **Chưa làm** | |
| 11 | Nhãn “Bài tập 02.5” cạnh ⟹ cuối | s07-04 | **Chưa làm** | |
| 12 | Nối s = t = N/g với khối của nhóm | s07-04 | **Đã làm, phần lớn** | Dòng cuối mới đúng ý. Nhưng nó nằm ở cột phải, còn ô “lớn nhất khi s = t” ở góc trái dưới. Hai chỗ chưa được nối bằng nhãn hay màu. Số g = 100 cũng mất khỏi trang. |
| 13 | Đưa s07-04 lên sau s07-01 | — | **Chưa làm** | |
| 14 | Ô so sánh cùng q = 8 ở s07-05 | s07-05 | **Chưa làm** | Vẫn là chỗ thiếu lớn nhất |
| 15–16 | “4 tổng bộ phận”, “nhóm thêm j” | s07-05 | Đã có (giữ) | |
| 17 | Đọc Map trước Reduce | s07-06 | **Chưa làm** | |
| 18 | “mỗi ô phát …” thành dòng đánh số | s07-06 | **Chưa làm** | |
| — | Dòng tính đúng đối xứng s07-02 | s07-06 | **Chưa làm** | |
| 19, 20 | q = 2 ở ví dụ 2×2; câu kết | s07-07 | Đã làm (giữ) | Vẫn thiếu: “96” thuộc hai việc, “128” thuộc một việc; lời trỏ sang s07-09; nguồn của A, B |
| 21–22 | Trực quan s07-08: tách 2N³/u + N³/u, so hai u | s07-08 | **Một phần** | Đã đưa H = 3N³/u lên trang, nhưng không tách hai phần. Câu “N³ phép nhân, mỗi giá trị dùng u lần” gợi 2N³/u, nên hệ số 3 trông như rơi từ trên xuống. |
| — | Dòng N = 1000 ở s07-08 | s07-08 | **Chưa làm** | 3·10⁷ chỉ có trên đồ thị |
| 23 | Nhãn H₁ trên đồ thị | s07-09 | Đã làm (giữ) | |
| 24 | Bảng khớp tiêu đề “ba thuật toán” | s07-09 | **Chưa làm** | Bảng vẫn hai dòng |
| 25 | Ghi 2·10⁹ và mũi tên ba điểm | s07-09 | **Chưa làm** | |
| 26 | Nhãn “ngoài tầm một việc” | s07-09 | **Chưa làm** | Chữ vẫn nghiêng, nhạt, bị đường đứt dọc cắt ngang |
| 27 | Lời giải hiện ở ⟨bấm 1⟩ | s07-10 | **Chưa làm** | `mach.md` không có lượt bấm |
| 28 | Dấu chấm rớt dòng | s07-10 | **Chưa làm** | Vẫn thấy “.” đứng riêng dưới câu hỏi |
| — | Hiện dần s07-04 | s07-04 | **Chưa làm** | |

**Tổng hợp:**
- Vòng này làm thêm được 1 đề xuất phần lớn (#12) và 1 đề xuất một phần (#21–22).
- Khoảng 20 đề xuất vẫn chưa làm, trong đó có cả ba mục ưu tiên 1 về “vì sao”.

---

## Kiểm trình tự NT-DSFA-14

**Khung đánh giá:**
- Bài toán nhân hai ma trận và ứng dụng (MLlib) đã nêu ở lec02-s01-11; nhân theo ô đã đi đủ vòng ở mạch 6.
- Mạch 7 gồm một tính chất của bài toán (cận dưới) và hai cải tiến. Hai cải tiến chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.
- Các trang chạy tay là phần thêm, có ích.

| Bước | Trang | Hiện trạng | Lệch? |
|---|---|---|---|
| Bài toán con | s07-01 | Có | — |
| Ví dụ | s07-01 | Hình N = 4, g = 2 | — |
| Ứng dụng | s01-11 | Không nhắc lại, đúng quy tắc | — |
| Tính chất: cận dưới, có chứng minh | s07-04 (+ s07-10) | Đứng **sau** ý tưởng, mã giả, chạy tay của cải tiến 1. Bước cuối dời sang s07-10 mà không có lời trỏ | **Lệch** (vị trí; thiếu lời trỏ) |
| Cải tiến 1: ý tưởng | s07-01 | Hình tốt; ý tưởng và bài toán chung một trang | — |
| Cải tiến 1: mã giả | s07-02 | Hàm con có tên, gọi lại REDUCE-TÍCH-VÔ-HƯỚNG; có dòng tính đúng | — |
| Cải tiến 1: chạy tay ngay sau, hiện dần | s07-03 | 4 lượt bấm | — |
| Cải tiến 1: độ phức tạp | s07-02 (cuối), s07-03 (lượt 3–4) | Công thức tổng quát chung lượt với số của ví dụ; không đưa về N = 1000 | **Lệch nhẹ** |
| Cải tiến 2: ý tưởng | s07-05 | Có “cái gì”, thiếu “vì sao lợi” | **Lệch** (ý tưởng chưa trọn) |
| Cải tiến 2: mã giả | s07-06 | Gọi lại REDUCE-KHỐI, REDUCE-CỘNG. Reduce đọc trước Map; không có dòng tính đúng | **Lệch nhẹ** |
| Cải tiến 2: chạy tay | s07-07 | 4 lượt bấm | — |
| Cải tiến 2: độ phức tạp | s07-06 (cuối), s07-08 | Đủ: g³ reducer, N³ phép nhân, N²(g − 1) phép cộng, q, H. Lời trực quan không khớp hệ số 3 | **Lệch nhẹ** |
| So sánh | s07-08 → s07-09 | Câu hỏi rồi lời giải; có giả thiết “I của công việc 2 không tính” | — |
| Cài đặt | — | Vòng rút gọn không bắt buộc; không có đoạn mã | — |
| Bài tập cuối mạch | s07-10 | Có; lời giải hiện cùng câu hỏi | **Lệch** (hiện dần) |
| Hiện dần | s07-04, s07-05, s07-08 | Không có lượt bấm; s07-04 dày nhất mà hiện một lần | **Lệch** |

**Trần trang (NT-DSFA-16):** mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng trần**. Mọi đề xuất dưới đây chỉ sửa trong trang hoặc đổi chỗ trang, **không thêm trang**.

---

## Đề xuất theo trang

### Ưu tiên 1: để sinh viên tự kể được “vì sao”

**lec02-s07-05: cho thấy cùng q thì khối vuông to hơn, nên ít bản sao hơn.**

Cách nói này dùng đúng các đại lượng sinh viên đã có (g = ρ = số bản sao), gọn hơn cách nói qua u. Đặt một bảng nhỏ ở cột phải, hiện ở ⟨bấm 1⟩. Lấy chỗ bằng cách:
- bỏ câu “Công việc 1 tính x; công việc 2 cộng theo (i,k)”, vì ngoặc “công việc 2” trên hình đã nói điều này;
- chuyển công thức x_{12̂1} = a₁₃b₃₁ + a₁₄b₄₁ thành chú thích của thẻ x₁₂̂₁ trên hình.

Bảng gồm:

| Cùng q = 8, N = 4 | reducer nhận | khối của AB | g = số bản sao |
|---|---|---|---|
| một việc: trọn hàng, trọn cột | 1 hàng (4) + 1 cột (4) | 1 × 1 ô | 4 |
| khối vuông | khối 2×2 (4) + khối 2×2 (4) | 2 × 2 tổng bộ phận | 2 |

Câu chốt dưới bảng: **“Không cần trọn hàng dài N, nên cùng q được khối to gấp đôi, bản sao còn nửa: 64 thay 128. Giá phải trả: công việc 2 gửi thêm 32 tổng bộ phận, tổng 96.”**

- Các số 64 + 32 = 96 khớp với lớp 6 của lec02-s08-01, nên sinh viên gặp lại đúng hình ảnh ở phần tổng kết.
- Trên hình hiện có, ở ⟨bấm 1⟩, có thể thêm một dải mờ: hàng 1 của A dài trọn 4 ô, nhãn **“một việc phải nhận trọn hàng”**, đặt cạnh khối 2×2 tô màu, nhãn **“khối vuông chỉ nhận đoạn dài N/g”**.

**lec02-s07-08: sửa dòng Trực quan cho khớp hệ số 3, và đóng mạch số N = 1000.** Thay dòng hiện tại bằng:

> **Trực quan.** u = N/g: số lần dùng mỗi giá trị. Công việc 1: N³ phép nhân × 2 giá trị ÷ u = 2N³/u. Công việc 2: N² ô × g tổng bộ phận = N³/u. Cộng lại: H = 3N³/u. Cùng q, g nhỏ hơn của nhóm (u lớn hơn), nhưng hệ số 3 lớn hơn 2.

Thêm một dòng nhỏ: **“N = 1000, q = 2·10⁴: g = 10, H = 3·10⁷ (nhóm: g = 100, H = 2·10⁸)”**.

- Câu hỏi bên dưới khi đó có sẵn manh mối: được ở g, mất ở hệ số. Câu không lộ đáp án 8N²/9.

**lec02-s07-03: gọi tên u ở lần xuất hiện đầu.** Dòng Trực quan đổi thành:

> **u = N/g = q/(2N):** số phép nhân mỗi giá trị gửi đi dùng được. N³ phép nhân, mỗi phép 2 giá trị, mỗi giá trị dùng u lần: H = 2N³/u. Theo ô: u = 1 (lec02-s06-05).

- Đồ thị s07-09 khi đó chỉ nhắc lại cái đã biết.
- Câu này nối thẳng với “mỗi giá trị gửi đi chỉ dùng cho một phép nhân” ở lec02-s06-05.

**lec02-s07-04: lời trỏ, nối hai nửa trang, hiện dần.**
- Dưới mũi tên ⟹ cuối, thêm nhãn nhỏ **“chứng minh: Bài tập 02.5, cuối mạch”**.
- Đổi nhãn “phần hàng: bỏ” thành **“phần hàng: không trọn ô nào, vẫn tính vào q_ω”**.
- Đổi hộp “tổng ≤ q_ω” thành **“sN + tN ≤ q_ω”**, đặt sát hai ngoặc sN, tN.
- Ô “lớn nhất khi s = t” và dòng cuối “s = N/g, t = N/g” nên cùng một màu nhấn. Thêm vào dòng cuối **“(N = 1000: g = 100, s = t = 10)”**.
- Hiện dần theo 4 lượt bấm:
  1. hình và dòng 1;
  2. dòng 2, hộp sN + tN và ô phụ;
  3. bất đẳng thức st và hai dòng tổng;
  4. bước ⟹ cùng dòng N = 1000.

**lec02-s07-01: ba sửa nhỏ trên hình.**
- Nhãn “a”, “b” thành **a₁₂**, **b₂₃**, khớp với bảng s07-03.
- Hộp “4 ô riêng: 32” thành **“theo ô: 4 reducer × 8 = 32”**, đặt ngay dưới “8 + 8 = 16”.
- “cho phép q = 2·10⁴” thành **“nếu mỗi reducer chứa được q = 2·10⁴ giá trị?”**.

### Ưu tiên 2: trình bày và trình tự

- **lec02-s07-02:**
  - thêm “▷ giữ i: reducer có nhiều hàng” cạnh dòng phát của A;
  - thêm vào dòng Đầu vào “N = 4, g = 2: γ(3) = ⌈6/4⌉ = 2”.
- **lec02-s07-03:** tách lượt 3 làm hai:
  - lượt 3: số của ví dụ (ρ = 2, q = 16, H = 64);
  - lượt 4, nhãn **“Tổng quát”**: g = 2N²/q, H = 4N⁴/q, cùng dòng u.
- **lec02-s07-06:**
  - đưa MAP-KHỐI-VUÔNG lên cột trái, ngay dưới hàm điều phối; chuyển REDUCE-TỔNG-BỘ-PHẬN và MAP-ĐỒNG-NHẤT sang cột phải;
  - đưa “mỗi ô phát ((i,k), x_iĵk)” thành dòng 2 có đánh số;
  - thêm dòng tính đúng đối xứng với s07-02: **“Ô (i,k): mỗi ĵ một tổng bộ phận ở reducer (γ(i), ĵ, γ(k)); công việc 2 cộng đủ g số.”**
- **lec02-s07-07:**
  - thêm dòng nhỏ “A = [1 2; 3 4], B = [5 6; 7 8] như mạch 6”;
  - câu kết thành **“… cùng N = 4, q = 8: hai việc 96 < một việc 128 (đồ thị trang sau)”**;
  - tiêu đề trang đang bị đẩy xuống y ≈ 190, thấp hơn hẳn các trang khác; nên đưa lên cùng chỗ.
- **lec02-s07-09:**
  - Ghi **2·10⁹** cạnh chấm “theo ô”, nối ba điểm 2·10⁹ → 2·10⁸ → 3·10⁷ bằng mũi tên.
  - Sửa ba chỗ chữ bị đè:
    - vòng tròn rỗng đè lên số mũ của “2·10⁸”;
    - đường đứt dọc cắt chữ “hai công việc”;
    - đường đứt dọc cắt chữ “ngoài tầm một việc”.
  - Đổi nhãn vùng thành **“dưới cận: một việc không tới được”**, chữ đứng, đậm hơn.
  - Bảng:
    - dòng đầu thành **“theo ô = nhóm (q = 8 buộc g = 2N²/q = 4 = N)”**, để khớp tiêu đề “ba thuật toán”;
    - thêm cột **“H = c·N²·g”**: 2·16·4 = 128 và 3·16·2 = 64 + 32 = 96. Cột này cho thấy ngay hai yếu tố “g nhỏ hơn” và “hệ số 3”.
- **lec02-s07-10:** cho lời giải và phần kiểm số hiện ở ⟨bấm 1⟩; sửa dấu chấm rớt dòng.

### Trình tự (không đổi số trang)

Nên đưa **s07-04 lên ngay sau s07-01**:

s07-00 → s07-01 (bài toán, ví dụ) → **s07-04** (tính chất: cận dưới, lớn nhất khi s = t) → s07-02 → s07-03 → s07-05 → … → s07-10.

- Ý tưởng nhóm hàng–cột trở thành “hiện thực s = t = N/g”, đúng chuỗi tính chất → ý tưởng.
- Câu đầu s07-05 (“Cận dưới cần reducer tính trọn ô…”) vẫn làm cầu nối sang cải tiến 2.
- Nếu tác giả muốn giữ thứ tự hiện tại, xem cận dưới là cầu nối giữa hai cải tiến, thì ít nhất s07-01 phải có câu báo trước: **“Có thể làm tốt hơn nhóm hàng–cột không? Trang 5 trả lời: không, nếu reducer tính trọn ô.”**

Phần giảng giữ 72 trang.

---

## Chấm điểm

Vòng này chỉ có hai thay đổi nhỏ:
- s07-04 làm tốt hơn, sinh viên nay kể được vì sao nhóm hàng–cột tối ưu;
- s07-08 vẫn để hệ số 3 không có lời giải thích.

Ba chỗ “không rút ra được từ trang chiếu” vẫn còn: vì sao khối vuông gửi ít hơn (s07-05), hệ số 3 (s07-08), bước cuối của cận dưới tại s07-04. Vì vậy mục Kể lại như sinh viên chưa đầy đủ, và ba tiêu chí có điều kiện chưa lên được 9. Điểm gần như giữ nguyên; riêng “Từ lý thuyết đến thuật toán” nhích lên nhờ s07-04 nối được cận dưới với thuật toán nhóm.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 8 |
| Từ lý thuyết đến thuật toán | 8,5 |
