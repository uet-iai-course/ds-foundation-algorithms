# Nhận xét của Claude CLI (thay Codex): mạch 6 "Nhân hai ma trận theo ô", Bài 02 (2026-12-24)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html` tại `d2561ad` cộng thay đổi chưa commit; 7 trang (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach6-2026-12-23-vong3.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 8,0; Mạch dẫn dắt 7,5; Trực quan hóa 7,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,0; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Nhân hai ma trận theo ô" (mạch 6) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html#/6

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý; không đoạn mã trên trang chiếu theo quy tắc của tác giả) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ và cải tiến đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Trần phần giảng 72 trang (NT-DSFA-16): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 7 trang của phần này, đúng thứ tự trình chiếu (lec02-s06-00, lec02-s06-01, lec02-s06-02, lec02-s06-03, lec02-s06-04, lec02-s06-05, lec02-s06-06), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec02-s06-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
# Nhận xét bản chỉnh sửa lần 4: mạch 6 "Nhân hai ma trận theo ô" (lec02-s06-00 … lec02-s06-06)

## 0. Tóm tắt

Lần này sửa được nhiều hơn lần trước, và sửa đúng những chỗ chặn việc kể lại:

- **lec02-s06-01** đã có lý do: "B vượt bộ nhớ Map: 2, 7 chỉ gặp ở reducer". Lý do này đứng trước mã giả. Hình có chỉ số hàng, cột. Ô 2 của A tô đặc, ô 7 của B gạch chéo. Mỗi phần tử có hai mũi tên, kèm nhãn "hàng 1: 2 ô", "cột 1: 2 ô".
- **lec02-s06-02** đã truyền N vào hàm và nêu lý do "không Combine".
- **lec02-s06-03** đã nhận câu hỏi "Map phát mấy cặp?". Dòng cuối không còn dùng q, ρ trước khi định nghĩa, và đã có H = 16.
- **lec02-s06-04** có tên mới "nhân theo ô". Bảng bất biến có thêm "không tới ô khác" và "Bổ đề: mọi thứ tự".

Còn một lỗi mới và một chỗ lùi:

- **Lỗi mới, nặng:** khung REDUCE-TÍCH-VÔ-HƯỚNG ở lec02-s06-02 **bị cắt mép phải**. Trên ảnh chỉ đọc được "REDUCE-TÍCH-VÔ-HƯỚNG((i,", "a'", "đánh chỉ s", "Σ a'[j]", "có cả a'[". Sinh viên không đọc trọn được hàm Reduce.
- **Lùi:** dòng "Trực quan" ở lec02-s06-05 bỏ mất vế "N³ phép nhân". Mạch 6 nay không còn nhắc N³ phép nhân ở đâu. Dòng "mỗi giá trị gửi đi chỉ dùng cho một phép nhân" không còn nối được với H = 2N³. Mạch 7 (lec02-s07-02) viết "vẫn N³ phép nhân", nhưng chữ "vẫn" giờ không có gì để dựa vào.

Vẫn chưa làm:
- đánh giá thời gian;
- khối cài đặt đặt sau ví dụ;
- cái giá thật ở cấp 1000 và câu nối sang mạch 7;
- hình s06-01 hiện dần, câu hỏi chọn khóa;
- giả thiết "đặc" ở s06-02;
- bài tập 02.4 vẫn hiện lời giải ngay và vẫn chỉ là phép cộng.

---

## 1. Đối chiếu từng đề xuất của lần trước

| # | Đề xuất lần trước | Trang | Trạng thái | Bằng chứng, chất lượng |
|---|---|---|---|---|
| 1 | Nêu lý do Map không tự nhân (B không vừa bộ nhớ) | s06-01 | **Đã làm, khá** | "B vượt bộ nhớ Map: 2, 7 chỉ gặp ở reducer." Câu này đứng trước mã giả. Còn thiếu: vế đối chiếu với mạch 4 ("ở đó Map giữ cả v"); và chữ "ở cấp lớn", vì B 2×2 trên hình rõ ràng vừa bộ nhớ |
| 2 | Thống nhất tên NHÂN-THEO-Ô | s06-02, 04, 06 | **Một phần** | Tiêu đề cả ba trang đã có "nhân theo ô". Tên hàm vẫn là NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC, và s06-06 vẫn có cả hai tên trên một trang. Ở mạch 7, nhóm hàng–cột cũng là một công việc, nên tên hàm vẫn gây lẫn |
| 3 | Hình s06-01: hiện dần, hai màu, hai mũi tên, chỉ số, chữ thập, câu hỏi chọn khóa | s06-01 | **Phần lớn** | Đã làm: chỉ số i, j cạnh A và số 1–2 quanh B; đặc với gạch chéo; hai mũi tên mỗi phần tử; nhãn "A", "B". Chưa làm: hình tĩnh (mach.md không có ⟨bấm⟩); ô (1,1) chỉ có thẻ 2, 7, chưa có 1, 5 (chữ thập hàng 1 – cột 1); chưa có câu hỏi chọn khóa; B chưa ghi j (hàng), k (cột); hai số đóng khung trong công thức chưa dùng kiểu đặc/gạch như trên hình |
| 4a | X dạng cặp; Map nhận N | s06-02 | **Phần lớn** | Đã có NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC(X, **N**, m, r, h) và "▷ N: tham số của công việc". Đầu vào vẫn là "bản ghi của A, B", chưa ghi N |
| 4b | Giả thiết "A, B đặc" | s06-02 | **Chưa** | Chú thích "chỉ các j có cả a′[j], b′[j]" vẫn gợi tới ma trận thưa, và nay còn bị cắt |
| 4c | Lý do đứng trước mã giả | s06-01 | **Đã làm** | Dòng "Map không nhân được" ở s06-02 đã bỏ |
| 5a | Câu hỏi "Map phát mấy cặp?" lên đầu trang chạy tay | s06-03 | **Đã làm** | Câu hỏi ở khung đầu trang, lời giải ở bấm 1 |
| 5b | Ghi rõ j trong bộ giá trị | s06-03 | **Một phần, đủ dùng** | Lớp nhóm có chú thích "(ma trận, j, giá trị)". Bảng a′/b′ có tiêu đề j = 1, j = 2. Riêng thẻ (A,1,1), (A,2,2) vẫn để j trùng giá trị |
| 5c | Lớp Map vẽ phẳng; nhãn "thứ tự đến tùy ý" | s06-03 | **Một phần** | Đã có nhãn. A, B vẫn xếp chồng ở góc trái |
| 5d | Dòng bấm 5 gọi tên q, ρ, H | s06-03 | **Đã làm, cách khác** | "Mỗi ô nhận 2N = 4 giá trị, mỗi phần tử tới N = 2 ô: H = 16". Bỏ ký hiệu nên hết lỗi dùng trước định nghĩa. Cách này hợp lý |
| 6 | Khối cài đặt | s06-04 | **Chưa** | Chỉ thêm lý do "không Combine", nhưng đặt ở s06-02, trước ví dụ |
| 7a | Bảng bất biến trỏ về dòng mã giả và Bổ đề | s06-04 | **Phần lớn, tốt** | Đã có "không tới ô khác" và "Bổ đề: mọi thứ tự". Chưa trỏ về dòng mã giả |
| 7b | Thời gian; tốt nhất = xấu nhất = trung bình | s06-04/05 | **Chưa, lùi thêm** | Không còn nhắc "N³ phép nhân" ở đâu |
| 7c | Cái giá ở cấp 1000; viết đủ dòng "Trực quan" | s06-05 | **Một phần, có lùi** | Thêm "gấp 1000 lần" nhưng chưa có byte, bộ nhớ. Dòng Trực quan bị rút còn nửa sau, mất vế N³ × 2 thừa số |
| 8 | Bài tập phải nghĩ, lời giải sau một lần bấm | s06-06 | **Chưa** | Lời giải hiện ngay. Bài vẫn chỉ cộng I + H, cả hai số đã có ở s06-05 |
| P5 | Câu nối sang mạch 7 | s06-05 | **Chưa** | Mạch dừng ở bảng số |
| — | (mới) Khung REDUCE bị cắt | s06-02 | **Lỗi mới** | Xem mục 4 |

**Tỷ lệ:** đã làm 5 mục (1, 4c, 5a, 5d, và 7a gần đủ), làm một phần 6 mục, chưa làm 5 mục, lùi 1 mục (7b/7c), lỗi mới 1.

---

## 2. Kể lại như sinh viên (chỉ từ mặt trang)

### 2.1 Ý đồ của phần này

Bài toán 3 (mạch 1) là nhân hai ma trận. Mỗi ô của tích cộng các tích "phần tử hàng i của A × phần tử cột k của B". Vì B lớn hơn bộ nhớ một tác vụ Map, Map không giữ B để tự nhân được như đã giữ v ở mạch 4. Hai thừa số 2 và 7 chỉ gặp nhau ở reducer (lec02-s06-01). Do mỗi phần tử góp vào N ô, phần này lấy ô (i,k) làm khóa và cho Map gửi bản sao mỗi phần tử tới mọi ô cần nó. Phần này đi qua mã giả, chạy tay ví dụ 2×2 ra [19 22; 43 50], chứng minh tính đúng bằng bất biến, rồi đo chi phí: H = 2N³, gấp N lần lượng đọc I = 2N².

- **Không rút ra được từ trang chiếu (lec02-s06-05, lec02-s06-06):** đo q để làm gì. q được định nghĩa, có trong bảng (4; 2000), nhưng không trang nào dùng q vào việc gì. Cũng không rõ "gấp 1000 lần" tệ cỡ nào (bao nhiêu byte, so với bộ nhớ một máy) và mạch dẫn sang đâu.
- **Không rút ra được từ trang chiếu (lec02-s06-01):** vì sao khóa phải là ô, chứ không phải j (gom theo chỉ số chung) hay (i,j). Sinh viên vừa học chia dải ở mạch 5 sẽ hỏi: chia dải B theo j thì sao? Trang chỉ nêu đáp án "khóa là ô", không loại các lựa chọn khác.

### 2.2 Thuật toán: nhân theo ô (tên hàm: NHÂN-MA-TRẬN-MỘT-CÔNG-VIỆC)

- **Ý tưởng trong một câu:** mỗi ô (i,k) của tích là một khóa. Map chép mỗi phần tử tới mọi ô cần nó, nên reducer của ô có đủ hàng i của A và cột k của B để tính tích vô hướng.
- **Kể bằng lời từng bước:**
  1. Map đọc một phần tử của A ở hàng i, cột j, rồi gửi N bản tới mọi ô của hàng i. Mỗi bản ghi kèm nhãn "A" và số j.
  2. Map đọc một phần tử của B ở hàng j, cột k, rồi gửi N bản tới mọi ô của cột k, kèm nhãn "B" và j.
  3. Hệ thống gom theo ô. Mỗi ô nhận 2N giá trị, đến không theo thứ tự.
  4. Reducer dùng nhãn A/B và j để xếp giá trị vào hai hàng a′, b′ theo j. Rồi nó nhân từng cột và cộng lại (hình s06-03: 5 + 14 = 19).
- **Vì sao giải được:** ô (i,k) cần đúng hàng i và cột k. Map gửi mỗi phần tử tới đúng các ô ấy và không tới ô khác. h gom mọi bản của một ô về một chỗ, và Bổ đề cho phép cộng theo thứ tự bất kỳ (bảng s06-04).
- **Khác nhân theo hàng (mạch 4):**
  - Map không nhân, chỉ chép.
  - Mỗi bản ghi phát N cặp thay vì 1.
  - Khóa là một cặp chỉ số.
  - Không có Combine, vì ở Map chỉ có thừa số chưa ghép cặp (lý do nay đã có trên trang).
- **Không rút ra được từ trang chiếu:**
  - **(lec02-s06-02)** Ba dòng của REDUCE-TÍCH-VÔ-HƯỚNG không đọc trọn được vì khung bị cắt. Sinh viên phải đoán hàm Reduce từ bảng a′/b′ ở s06-03.
  - **(lec02-s06-04, lec02-s06-05)** Thuật toán làm bao nhiêu phép nhân, mất bao lâu khi N² reducer chạy song song, vì sao tốt nhất bằng xấu nhất. Trang không có.
  - **(lec02-s06-02, lec02-s06-04)** Map cần bao nhiêu bộ nhớ. Câu này là điểm khác lớn nhất với mạch 4 (8N byte mỗi tác vụ) nhưng không được nói ra.

### 2.3 Các công thức chính

| Công thức | Kể bằng lời | Trạng thái |
|---|---|---|
| (AB)_ik = Σ_j a_ij b_jk; (AB)₁₁ = 1·5 + 2·7 = 19 (s06-01) | Ô (i,k) cộng N tích. Mỗi tích ghép phần tử thứ j của hàng i (A) với phần tử thứ j của cột k (B). Số 2 và 7 đóng khung là hai ô tô trên hình | Kể lại được. Nhưng hình chưa cho thấy j là chỉ số chung: cột j của A ứng với hàng j của B, mà B không ghi chữ j |
| "Mỗi ô nhận 2N = 4 giá trị, mỗi phần tử tới N = 2 ô: H = 16" (s06-03) | Đếm trên hình: mỗi reducer 4 thẻ; 8 phần tử × 2 bản = 16 | Kể lại được. Ở N = 2, 2N = N² = 4, nên sinh viên chưa tách được "2N" với "N²". Phải sang dòng cấp 1000 ở s06-05 mới tách được |
| Bất biến L_(i,k) gồm đúng hàng i, cột k (s06-04) | Map gửi a_ij tới các ô hàng i, b_jk tới các ô cột k, không tới ô khác; h là hàm; Reduce ghép theo j, thứ tự tùy ý | Kể lại được. Ký hiệu "(i,·)" chưa rõ là "mọi ô" hay "một ô" của hàng i |
| q; ρ; H = ρ·I = N·2N² = 2N³ (s06-05) | q: số giá trị nhiều nhất một reducer nhận; ρ: số cặp mỗi bản ghi phát (= N, theo vòng lặp Map); I: 2N² bản ghi đọc; H: tổng cặp gửi | Kể lại được. Chữ "I = 2N²: N² bản ghi mỗi ma trận" chưa viết ra, nhưng tự suy được từ cột I = 8 |
| Dòng cấp 1000: 2·10⁹, "gấp 1000 lần" (s06-05) | — | **Không rút ra được từ trang chiếu (lec02-s06-05):** "gấp 1000 lần" so với cái gì (I hay cấp 2)? 2·10⁹ cặp là bao nhiêu byte? q = 2000 so với bộ nhớ máy thì sao? |
| "Mỗi giá trị gửi đi chỉ dùng cho một phép nhân" (s06-05) | — | **Không rút ra được từ trang chiếu (lec02-s06-05):** câu này giải thích H = 2N³ ra sao. Thiếu vế "N³ phép nhân × 2 thừa số". Bản trước có vế này |
| C = I + H = 2N² + 2N³ (s06-06) | Đọc 2N² số, gửi 2N³ cặp | Kể lại được |

**Kết quả:**
- Ý 1 đã có "vì sao" cho cơ chế, nhưng chưa có "vì sao đo q" và chưa loại các khóa khác.
- Ý 2 đầy đủ về cơ chế, trừ hàm Reduce bị cắt và phần thời gian.
- Ý 3 còn hai chỗ trống, đều ở s06-05.

---

## 3. Kiểm trình tự NT-DSFA-14

Mạch 6 là thuật toán chính đầu tiên của bài toán 3, nên phải đi đủ vòng.

| Bước | Trang | Đánh giá |
|---|---|---|
| Bài toán | lec02-s01-10; đầu vào, đầu ra ở s06-02 | Đạt |
| Ví dụ | s06-01 (cùng A, B với mạch 1) | Đạt |
| Ứng dụng | lec02-s01-11 (MLlib) | Đạt, nêu một lần ở mạch 1 |
| Tính chất (có chứng minh) | s06-01: "Mỗi phần tử góp vào N ô"; "B vượt bộ nhớ Map" | Đạt mức đủ. Công thức Σ_j trên trang là chứng minh một dòng. **Lệch nhẹ:** chưa phát biểu "ô (i,k) cần và chỉ cần hàng i, cột k" |
| Ý tưởng | s06-01: "Khóa là ô (i,k)" | Đứng trước mã giả. **Lệch:** không loại các khóa khác như mạch 4 đã làm ở lec02-s04-01 |
| Mã giả | s06-02 | Có hàm con có tên, gọi lại CÔNG-VIỆC-MAPREDUCE, có N. **Lệch:** khung REDUCE bị cắt; tên hàm khác tên thuật toán; thiếu giả thiết "đặc" |
| Chạy tay ngay sau mã giả | s06-03 | Đạt: câu hỏi ở đầu trang, 4 lớp hiện dần, ghi dòng mã giả |
| Cài đặt | "Lưu ý" và "Không Combine" ở s06-02 | **Lệch:** đặt trước ví dụ, trên trang mã giả, và chính nó chiếm chỗ khiến khung REDUCE bị cắt. Thiếu bộ nhớ Map và cách giữ a′, b′ |
| Đánh giá: bất biến | s06-04 | Đạt, có Bổ đề |
| Đánh giá: thời gian | — | **Thiếu hoàn toàn.** Kể cả số N³ phép nhân cũng đã bị bỏ |
| Đánh giá: bộ nhớ | s06-05 (q = 2N) | Có bộ nhớ reducer. Thiếu bộ nhớ Map |
| Đánh giá: tốt nhất / xấu nhất / trung bình | s06-04: "Ma trận đặc… không lệch tải" | Chỉ ngầm hiểu, chưa phát biểu |
| Cải tiến | Mạch 7 | Hợp lệ. **Lệch nhẹ:** mạch 6 không kết bằng mâu thuẫn "q rất nhỏ mà H rất lớn"; cầu nối chỉ có ở lec02-s07-01 |
| Bài tập cuối mạch | s06-06 | Đúng vị trí, có số bài. **Lệch:** lời giải hiện ngay; bài không đòi suy nghĩ |

---

## 4. Vấn đề theo trang

- **lec02-s06-00:** không có vấn đề.

- **lec02-s06-01** (trang tốt nhất của mạch):
  - Hình tĩnh, nên ba ý "2 đi ngang", "7 đi dọc", "gặp ở (1,1)" hiện cùng lúc.
  - Đường mũi tên của 2 tới (1,2) vòng xuống dưới ô (1,1) và **cắt** đường đứt của 7 tới (2,1). Hai luồng "ngang" và "dọc" vì thế khó tách bằng mắt.
  - Ô (1,1) chỉ có thẻ 2, 7. Câu "gom hàng i của A, cột k của B" chưa được vẽ: còn thiếu 1 và 5.
  - B chưa ghi j cạnh hàng và k trên cột. Sinh viên không thấy j là chỉ số chung ghép cột của A với hàng của B.
  - Câu "B vượt bộ nhớ Map" đặt cạnh một B 2×2. Cần chữ "ở cấp lớn" và vế đối chiếu "khác v ở mạch 4".
  - Hai số đóng khung trong công thức có cùng kiểu, chưa ăn với kiểu đặc/gạch trên hình.
  - Σ_j thiếu cận j = 1..N (lec02-s01-10 có ghi).

- **lec02-s06-02:**
  - **Khung REDUCE bị cắt mép phải** (lỗi trình bày nặng nhất của mạch).
  - Tên hàm vẫn là "MỘT-CÔNG-VIỆC".
  - Đầu vào chưa ghi N và giả thiết "đặc".
  - Chú thích "chỉ các j có cả a′[j], b′[j]" thừa nếu ma trận đặc.
  - Hai dòng "Lưu ý" và "Không Combine" thuộc phần cài đặt.
  - *Nên giữ:* chú thích "N: tham số của công việc"; đầu ra "N² cặp".

- **lec02-s06-03:**
  - Thẻ A và thẻ B cùng kiểu, không theo quy ước đặc/gạch của s06-01.
  - Lớp Map vẫn xếp chồng A, B.
  - Dòng cuối sát chân trang.
  - *Nên giữ:* câu hỏi ở đầu trang; bảng a′/b′/tích có tiêu đề j; ô tổng đóng khung; ngoặc "= AB"; nhãn "REDUCE dòng 1–3".

- **lec02-s06-04:**
  - Khoảng một phần tư trang trên và một phần ba trang dưới còn trống, mà phần cài đặt lại đang thiếu.
  - "(i,·)" nên viết rõ là "mọi ô (i,k)".
  - Bảng chưa trỏ về dòng mã giả.

- **lec02-s06-05:**
  - Mất vế N³ trong dòng Trực quan.
  - "gấp 1000 lần" mơ hồ.
  - Thiếu thời gian, bộ nhớ Map, cái giá thật ở cấp 1000, câu nối sang mạch 7.
  - Một phần tư trang dưới còn trống.

- **lec02-s06-06:**
  - Hai tên thuật toán trên cùng trang.
  - Lời giải hiện ngay.
  - Bài chỉ cộng hai số có sẵn.
  - Dòng "H gấp N lần I" lặp "gấp 1000 lần" ở s06-05.
  - Hơn nửa trang trống.

---

## 5. Lượng trang

Mạch 1–8 có 11 + 12 + 10 + 8 + 5 + 7 + 11 + 8 = **72 trang, đúng trần NT-DSFA-16**. Mọi đề xuất dưới đây **giữ nguyên 7 trang**: chỉ đổi nội dung hoặc dùng phần trống ở s06-01 (góc dưới trái), s06-04, s06-05, s06-06. Không thêm, gộp hay bỏ trang nào.

| Trang | Hiện tại | Đề xuất |
|---|---|---|
| s06-00 | Tiêu đề | Giữ |
| s06-01 | Tính chất và ý tưởng, hình tĩnh | Hiện dần; mũi tên theo hàng, cột; chữ thập; câu hỏi chọn khóa ở góc dưới trái |
| s06-02 | Mã giả, REDUCE bị cắt | Sửa bố cục; đổi tên; thêm giả thiết; chuyển "Lưu ý" sang s06-04 |
| s06-03 | Chạy tay | Sửa nhỏ: kiểu thẻ A/B, nâng dòng cuối |
| s06-04 | Tính đúng | **Cài đặt và tính đúng** |
| s06-05 | Chi phí | **Đánh giá**: trả lại N³, thêm thời gian, bộ nhớ, cái giá ở cấp 1000, câu nối |
| s06-06 | Bài tập | Lời giải sau một lần bấm; thêm câu (b) |

---

## 6. Đề xuất (ưu tiên theo mức giúp sinh viên tự kể lại được)

### P0. lec02-s06-02: sửa khung REDUCE bị cắt, gom phần cài đặt sang s06-04

- **Bố cục.** Giữ hai khung cạnh nhau, mỗi khung rộng chừng một nửa trang.
  - **Khung trái:** hàm chính và MAP-NHÂN-BẢN. Rút chú thích dòng 1 của hàm chính thành "▷ không Combine (s06-04)" để bớt hai dòng.
  - **Khung phải:** REDUCE ngắt dòng cho vừa:
    ```
    REDUCE-TÍCH-VÔ-HƯỚNG((i, k), L)
    1  với (A, j, x) ∈ L: a′[j] ← x
    2  với (B, j, x) ∈ L: b′[j] ← x
    3  phát ((i, k),
          Σⱼ a′[j]·b′[j])
    ```
    Bỏ "▷ a′, b′ đánh chỉ số theo j", vì "[j]" đã nói điều đó. Bỏ "▷ chỉ các j có cả…", vì giả thiết "đặc" đã có ở dưới.
  - Hai dòng "Lưu ý…" và "Không Combine…" chuyển sang s06-04 (xem P3). Chỗ trống dưới khung phải đủ cho REDUCE.
- **Tên hàm:** NHÂN-MA-TRẬN-THEO-Ô, cho cùng kiểu với NHÂN-MA-TRẬN-THEO-NHÓM ở lec02-s07-02. Câu hỏi ở s06-06 đổi theo. Cụm "một công việc" để dành cho cả họ thuật toán ở mạch 7.
- **Đầu vào:** "X: bản ghi (A, i, j, a_ij), (B, j, k, b_jk); cấp N. **Giả thiết:** A, B đặc, đủ 2N² bản ghi."

### P1. lec02-s06-01: cho hình hiện dần, mũi tên đi theo hàng và cột, thêm câu hỏi chọn khóa

Giữ bố cục vẽ phẳng. Thêm chữ **j** cạnh chỉ số hàng của B và **k** trên chỉ số cột của B. Đánh dấu nhẹ "j" ở cả cột của A lẫn hàng của B để thấy đây là chỉ số chung.

- **Nền:** công thức, A, B, lưới AB đã có 19, 22, 43, 50.
- **Bấm 1:** ô 2 của A tô đặc. Một mũi tên liền **chạy thẳng dọc hàng 1 của AB**, có đầu mũi tên ở cả (1,1) và (1,2), nhãn "hàng 1: N = 2 ô". Số 2 đóng khung trong công thức tô đặc theo.
- **Bấm 2:** ô 7 của B gạch chéo. Một mũi tên đứt **chạy thẳng dọc cột 1**, có đầu mũi tên ở (1,1) và (2,1), nhãn "cột 1: N = 2 ô". Số 7 trong công thức gạch theo. Hai đường chỉ giao nhau đúng ở ô (1,1), nên chỗ giao chính là "gặp ở ô (1,1)". Cách vẽ này bỏ được đường vòng cắt nhau như hiện nay.
- **Bấm 3:** hàng 1 của A (1, 2) và cột 1 của B (5, 7) tô nhạt thành chữ thập. Ô (1,1) hiện đủ bốn thẻ: 1, 2 đặc và 5, 7 gạch. Nhãn: "đủ hàng 1, cột 1: 2N = 4 giá trị". Cùng lúc hiện dòng chữ: "Ở cấp lớn B (N² số) vượt bộ nhớ một tác vụ Map, không giữ được như v ở mạch 4: 2 và 7 chỉ gặp ở reducer."
- **Bấm 4,** ở góc dưới trái đang trống: "**Câu hỏi:** khóa nào để một reducer tính trọn (AB)₁₁? (A) j (B) (i,k) (C) (i,j)".
- **Bấm 5,** lời giải:
  > "(B). Khóa j hay (i,j), hoặc chia dải theo j như mạch 5: reducer chỉ có tích a₁ⱼb_j1, còn phải cộng qua j ở công việc thứ hai (mạch 7)."

  Sau đó hiện dòng "Khóa là ô (i,k): gom hàng i của A, cột k của B."

Câu hỏi này giúp sinh viên kể được vì sao chọn ô, đúng mẫu lec02-s04-01. Nó cũng đặt sẵn "khóa j" cho khối vuông ở lec02-s07-05.

### P2. lec02-s06-03: sửa nhỏ

- Thẻ A nền đặc nhạt, thẻ B gạch chéo nhạt, cùng quy ước với s06-01. Nhìn reducer (1,1) sẽ thấy ngay hai thẻ "A" và hai thẻ "B".
- Ở lớp Map: nếu còn chỗ, đặt B trên, A trái như s06-01 (tức là chính hình s06-01 mở rộng ra 8 phần tử). Nếu không đủ chỗ, giữ như cũ.
- Nâng dòng cuối lên cách chân trang ít nhất một dòng. Thêm ngoặc nhỏ: "2N = 4 (ở N = 2 trùng với N²; xem cấp 1000, s06-05)".

### P3. lec02-s06-04: "Cài đặt và tính đúng"

**Phần trên, dùng khoảng trống phía trên bảng: ba dòng cài đặt, không có mã.**
1. Giá trị mang nhãn A/B và j, vì L đến không theo thứ tự (chuyển từ s06-02).
2. Không Combine: ở một tác vụ Map, các giá trị cùng khóa (i,k) chỉ là thừa số chưa ghép cặp (chuyển từ s06-02).
3. Bộ nhớ: Map chỉ cần N, không giữ B (O(1), khác 8N byte mỗi tác vụ ở lec02-s04-06). Reducer giữ a′, b′ dạng bảng j ↦ giá trị, tổng 2N số.

**Bảng bất biến:** giữ nguyên, sửa nhẹ.
- Dòng Map: "MAP dòng 2, 4: a_ij tới **mọi** ô (i,k), k = 1..N; b_jk tới mọi ô (i,k), i = 1..N; không tới ô khác."
- Dòng Reduce: "REDUCE dòng 1–3: ghép theo j; Bổ đề: mọi thứ tự."

### P4. lec02-s06-05: trả lại N³; thêm thời gian, cái giá, câu nối

Dùng một phần tư trang đang trống.

- **Trực quan,** viết đủ:
  > "N³ phép nhân, mỗi phép cần hai thừa số gửi riêng: H = 2·N³. Mỗi giá trị gửi đi chỉ dùng cho một phép nhân."

  Câu này cũng làm chỗ dựa cho chữ "vẫn N³ phép nhân" ở lec02-s07-02.
- **Thời gian và bộ nhớ,** một dòng theo mô hình lec02-s02-09:
  > "N² reducer song song, mỗi reducer N phép nhân, N − 1 phép cộng: pha Reduce (2N − 1)τ. Ma trận đặc: số phép tính chỉ phụ thuộc N, nên tốt nhất = xấu nhất = trung bình. Map không giữ B; reducer giữ q = 2N số."
- **Dòng cấp 1000:** thay "gấp 1000 lần" bằng "= 1000·I". Thêm một dòng cái giá:
  > "8 byte mỗi số: đọc 16 MB, gửi ≥ 16 GB; mỗi reducer chỉ dùng 2000 số ≈ 16 KB trên 64 GB bộ nhớ (lec02-s05-01)."
- **Câu nối sang mạch 7:**
  > "q rất nhỏ mà ρ = N rất lớn: cho reducer nhận nhiều hơn thì gửi ít đi được không? (mạch 7)"

  Câu này trả lời "đo q để làm gì" trên chính mạch 6.

### P5. lec02-s06-06: Bài tập 02.4 phải nghĩ

- Câu hỏi đổi thành "tính C của NHÂN-MA-TRẬN-THEO-Ô theo N", một tên duy nhất.
- **(a)** Giữ câu hiện tại.
- **(b)** Thêm câu mới, cùng dạng với lec02-s04-07:
  > "A cỡ N₁×N₂, B cỡ N₂×N₃: bản ghi A và B có cùng ρ không? Tính q, I, H, C."
- **Lời giải hiện ở bấm 1:**
  - (a) Cấp 2: 8 + 16 = 24; tổng quát C = 2N² + 2N³.
  - (b) Bản ghi A tới N₃ ô, bản ghi B tới N₁ ô. q = 2N₂. I = N₁N₂ + N₂N₃. H = 2N₁N₂N₃. C = I + H. Thay N₁ = N₂ = N₃ = N cho lại (a).
- Bỏ dòng "H gấp N lần I" vì s06-05 đã nói, hoặc giữ ở đây và bỏ "gấp 1000 lần" ở s06-05; chỉ giữ một chỗ.

---

## 7. Chấm điểm

- **Tăng so với lần trước:**
  - Có lý do "B vượt bộ nhớ" đứng trước mã giả.
  - Có lý do "không Combine".
  - Câu hỏi đặt đúng trang chạy tay.
  - Hết lỗi dùng ký hiệu trước định nghĩa.
  - Bảng bất biến có Bổ đề và "không tới ô khác".
  - Tên "nhân theo ô" đã lên các tiêu đề.
- **Kéo xuống:**
  - Khung REDUCE bị cắt.
  - Mất vế N³ ở dòng Trực quan.
  - Vẫn không có thời gian, khối cài đặt đặt sau ví dụ, câu nối, hay bài tập phải nghĩ.
- **"Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể ≥ 9:** mặt trang chưa cho kể "đo q để làm gì" và "vì sao không chọn khóa khác". Hàm Reduce không đọc trọn được.
- **"Liên kết ví dụ–toán" chưa thể ≥ 9:** ý 3 còn trống ở dòng cấp 1000 và dòng Trực quan (s06-05).

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,0 |
| Hiểu trực quan thuật toán | 8,0 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 7,5 |
| Liên kết ví dụ–toán | 8,0 |
| Cân bằng trực giác–chứng minh | 7,0 |
| Từ lý thuyết đến thuật toán | 8,0 |
