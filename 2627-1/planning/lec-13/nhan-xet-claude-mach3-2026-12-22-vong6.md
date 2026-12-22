# Nhận xét của Claude CLI (thay Codex): mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `911985b` cộng thay đổi chưa commit; 11 trang (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-22-vong5.md`.
- Điểm: Ý đồ của mạch 8,5; Hiểu trực quan thuật toán 8,5; Mạch dẫn dắt 8,5; Trực quan hóa 8,5; Liên kết ví dụ–toán 8,0; Cân bằng trực giác–chứng minh 7,5; Từ lý thuyết đến thuật toán 8,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
- Prompt:

```text
Xem phần "Khối đệm cho mỗi đoạn và chọn thay thế" (mạch 3) của bài giảng https://courses.iaidev.com/ds-foundation-algorithms/2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html#/3

Phần này đã được chỉnh sửa theo nhận xét lần trước (tệp `nhan-xet-truoc.md`). Hãy nhận xét bản sau chỉnh sửa: đề xuất nào đã được thực hiện và thực hiện tốt đến đâu, còn điều gì cần sửa.

phân tích dưới góc nhìn của sinh viên để gợi ý cách trình bày tốt hơn, trực quan hơn. Kiểm thêm trình tự trình bày của tác giả (NT-DSFA-14): bài toán → ví dụ → ứng dụng thực tế (vai trò của thuật toán trong hệ thống thật) → tính chất của bài toán (có chứng minh nếu có) → ý tưởng → mã giả đầy đủ các bước (hàm con có tên, gọi lại) và ví dụ chạy tay ngay sau mã giả, số liệu và hình hiện dần theo lượt bấm → cài đặt (các điểm cần lưu ý) → đánh giá (bất biến và cách giữ; thời gian, bộ nhớ; tốt nhất, xấu nhất, trung bình) → cải tiến (lặp lại từ ý tưởng) → bài tập cuối mạch; thuật toán chính đi đủ vòng, thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Chỉ ra mọi chỗ lệch trình tự này. Phần giảng đang đúng trần 72 trang (NT-DSFA-15): mọi đề xuất thêm trang phải nêu trang được gộp hay bỏ. Cải tiến và thuật toán phụ đi vòng rút gọn (ý tưởng, mã giả, độ phức tạp). Ứng dụng nêu một lần cho mỗi bài toán ở mạch 1. Không `fragment` ngoài ví dụ chạy tay ngay sau listing.

Trước khi góp ý, hãy đóng vai một sinh viên lần đầu học phần này, chỉ đọc mặt trang (ảnh và chữ trên trang), và viết mục **Kể lại như sinh viên**:
1. Ý đồ của phần này: vấn đề gì, vì sao cần giải quyết, phần này đi từ đâu tới đâu (2–3 câu).
2. Với mỗi phương pháp hoặc thuật toán xuất hiện: ý tưởng trong một câu; nó làm gì, kể bằng lời từng bước, không công thức; vì sao nó giải được vấn đề đã nêu; nó khác phương pháp trước ở đâu.
3. Với mỗi công thức chính xuất hiện: mỗi thành phần đo gì và làm gì với kết quả, kể bằng lời, chỉ từ mặt trang (ảnh và chữ trên trang).
Chỗ nào mặt trang (ảnh và chữ trên trang) không đủ để kể lại, ghi "không rút ra được từ trang chiếu" kèm mã trang. Đó là những chỗ cần sửa trước hết; đề xuất phải giúp sinh viên tự kể lại được ý đồ, ý tưởng và cách thuật toán chạy một cách trực quan.

---
Ảnh đính kèm là 11 trang của phần này, đúng thứ tự trình chiếu (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10), chụp từ bản hiện tại, có thể mới hơn trang web. Tệp `mach.md` trong thư mục làm việc chứa văn bản và công thức (TeX) trên mặt từng trang. Đọc theo ảnh; dùng `mach.md` để đọc chính xác công thức. Ảnh chụp trạng thái cuối của mỗi trang, khi mọi lượt bấm đã hiện; trong `mach.md`, ⟨bấm k⟩ đánh dấu phần hiện ở lượt bấm thứ k của trang.
Tệp `cac-mach-khac.md` chứa chữ trên mặt trang của các mạch khác trong bài, đúng thứ tự. Sinh viên đã học các mạch trước trước khi đến phần này; dùng tệp này để biết những gì đã được dạy (ký hiệu, ví dụ, số liệu, thuật toán) và vai trò của phần này trong cả bài. Chỉ nhận xét và chấm điểm phần này.
Khi nêu vấn đề hoặc đề xuất, ghi mã trang (ví dụ lec13-s03-02). Viết báo cáo bằng tiếng Việt, định dạng Markdown; hình đề xuất thì mô tả bằng lời (thành phần, số liệu, chú thích).
Cuối báo cáo, chấm điểm phần này trên thang 10 theo 7 tiêu chí, ghi đúng một bảng Markdown hai cột `Tiêu chí | Điểm`, mỗi tiêu chí một dòng, điểm là một số (ví dụ 8,5): Ý đồ của mạch; Hiểu trực quan thuật toán; Mạch dẫn dắt; Trực quan hóa; Liên kết ví dụ–toán; Cân bằng trực giác–chứng minh; Từ lý thuyết đến thuật toán. "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chỉ được từ 9 trở lên khi mục Kể lại như sinh viên làm được đầy đủ chỉ từ mặt trang (ảnh và chữ trên trang). "Liên kết ví dụ–toán" chỉ được từ 9 trở lên khi ý 3 làm được đầy đủ.
```

---
Tôi đã đọc xong 11 trang, `mach.md`, nhận xét trước và các mạch khác. Dưới đây là báo cáo.

# Nhận xét bản sau chỉnh sửa: mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế" (lec13-s03-00 → lec13-s03-10)

**Tóm tắt:** Vòng này chỉ có **một** thay đổi. Ở lec13-s03-04, lời giải ghi thêm "2 768 (số đếm, $b_b\nmid25$)". Câu này giải thích *vì sao* có "số đếm", nhưng chưa giúp sinh viên *tính lại* được con số 2 768. Mười trang còn lại giống hệt bản trước. Ba chỗ hụt lớn của vòng trước vẫn còn nguyên:
1. Chọn thay thế không được tính bằng số lần định vị và ms.
2. Chưa có trường hợp xấu nhất.
3. Xe ủi tuyết thiếu mắt xích "xuất một, đọc một" và ranh giới giữa H và E.

Vòng này tôi thấy thêm một lỗi mới: dòng "(lượt cuối: chuyển thẳng)" của mạch 2 đã rơi khỏi mã giả lec13-s03-02, trong khi công thức $2p-1$ ở lec13-s03-03 cần đến nó.

---

## Kể lại như sinh viên

*Tôi chỉ dựa vào ảnh và chữ của 11 trang, cộng với những gì mạch 1–2 đã dạy: $T=0{,}1b+4S$; bảng s02-10, s02-11; dãy 12 bản ghi ở s01-06.*

### 1. Ý đồ của phần này

Ở mạch 2, sắp bảng đăng ký học mất 1 848 ms khi $M=25$ và 25 752 ms khi $M=3$, và gần hết thời gian là định vị. Mạch 3 đưa ra hai cải tiến, mỗi cải tiến tác động vào một chỗ trong $p=\lceil\log_K D\rceil$:
- **Lô $b_b$ khối liền nhau:** mỗi lần định vị đọc được $b_b$ khối nên bớt định vị. Đổi lại $K$ giảm, có thể phải thêm lượt, nên phải chọn $b_b$.
- **Chọn thay thế:** tạo đoạn dài hơn bộ nhớ, nên số đoạn $D$ giảm.

Mạch đi theo thứ tự: lô → mã giả → chọn $b_b$ bằng biểu đồ → chọn thay thế → chạy tay → tính đúng → trung bình $2M$ → bài tập.

Hai chỗ hụt:
- Trang mở đầu không có con số nào cho thấy định vị là vấn đề, nên tôi phải tự nhớ lại s02-11 (lec13-s03-00, hụt nhẹ).
- **Chọn thay thế có nhanh hơn tính bằng ms không, và nên dùng nó hay dùng lô:** không rút ra được từ trang chiếu (lec13-s03-07, lec13-s03-09). Trang chỉ so số lần truyền (6 000 với 6 800), trong khi cả mạch đo bằng định vị.

### 2. Các phương pháp

**a) Trộn nhiều đường theo lô (lec13-s03-01, lec13-s03-02)**
- *Ý tưởng:* mỗi lần định vị đọc hoặc ghi trọn $b_b$ khối liền nhau.
- *Từng bước:*
  - Bộ nhớ $M$ khối chia thành $\lfloor M/b_b\rfloor$ lô: một lô ra, các lô còn lại mỗi lô giữ một đoạn.
  - Gọi ĐỌC-LÔ để nạp lô đầu của mọi đoạn, rồi vun heap các bản ghi đầu.
  - Lặp: lấy bản ghi nhỏ nhất bỏ vào lô ra. Lô ra đủ $b_b$ khối thì ghi liền. Lô của đoạn nào cạn thì gọi lại ĐỌC-LÔ.
  - Kể lại được. Chữ đậm chỉ đúng những dòng khác mạch 2.
- *Vì sao giải được:* hình lec13-s03-01 cho thấy 400 lô mỗi lượt khi $b_b=1$, còn 80 lô khi $b_b=5$.
- *Khác trộn từng khối:* $K$ giảm từ 24 xuống 4, nên $p$ tăng từ 1 lên 2.
- *Chỗ vấp mới:* mã giả mạch 2 (s02-06) ghi "(lượt cuối: chuyển thẳng)". Ở lec13-s03-02 dòng tương ứng chỉ còn "lô ra đủ $b_b$ khối: ghi liền". Tôi phải tự nhớ rằng lượt cuối không ghi; nếu không thì không hiểu vì sao ở trang sau là $2p-1$ chứ không phải $2p$.

**b) Chọn $b_b$ (lec13-s03-03, lec13-s03-04)**
- *Kể lại được:*
  - $b_b=2$ cho $K=11<16$, phải thêm một lượt nên chậm hơn.
  - Trong nhóm $p=2$, $b_b$ càng lớn càng ít định vị.
  - $b_b=5$ là giá trị lớn nhất còn giữ $p=2$; nhìn cột $b_b=6$ (đã sang $p=3$) là thấy.
- *Mới:* "$b_b\nmid25$" cho tôi hiểu đại khái rằng đoạn 25 khối không chia đều thành lô 2 khối, nên có lô lẻ tốn thêm định vị. Vì sao $b_b=5$ không bị đánh dấu "số đếm" giờ cũng hiểu được, vì 5 chia hết 25.
- *Vẫn vấp:*
  - Dùng công thức $S$ ở lec13-s03-03, tôi tính được $32+200\cdot3=632$ lần định vị, tức 2 728 ms, không phải 2 768. Thêm bao nhiêu lô lẻ, ở lượt nào: **không rút ra được từ trang chiếu (lec13-s03-04)**.
  - "25" ở đây là $M$ hay độ dài đoạn? Hai số này trùng nhau, trang không nói rõ.
  - Ký hiệu $\nmid$ chưa xuất hiện ở đâu trong bài.
  - Nhãn "lớn nhất" đặt trên cột thấp nhất. Lần đầu nhìn tôi tưởng cột $b_b=5$ chậm nhất.

**c) Chọn thay thế (lec13-s03-05 → lec13-s03-07)**
- *Bài toán:* TẠO-ĐOẠN với $M=3$ cho 134 đoạn, 8 lượt.
- *Ý tưởng (trang ghi):* bản ghi đọc vào không nhỏ hơn bản ghi vừa xuất thì nối vào đoạn hiện tại. Vế "nhỏ hơn thì để dành cho đoạn sau" chỉ có trong mã giả.
- *Từng bước:*
  - Đổ $m$ bản ghi đầu vào heap H; kho để dành E rỗng.
  - Mỗi bước: xuất bản ghi nhỏ nhất của H, đọc một bản ghi y. Nếu y không nhỏ hơn bản ghi vừa xuất thì y vào H, ngược lại y vào E.
  - H rỗng thì đóng đoạn, lấy E làm H mới, mở đoạn mới.
  - Hai trang chạy tay theo dõi được. Dải "m = 3 chỗ" cho thấy H co lại thì E lớn lên.
- *Chỗ vấp:*
  - Mũi tên đứt "để dành" vẫn dừng ở mép cột **H**, giống hệt mũi tên "nhận" (lec13-s03-06, lec13-s03-07).
  - Dải đầu vào bắt đầu từ c33. Ba bản ghi ban đầu g24, a19, d31 lấy từ đâu, tôi phải nhớ s01-06 (lec13-s03-06).
- *Vì sao giải được:* đoạn không dừng khi bộ nhớ đầy. Kết quả là 3 đoạn dài 6, 4, 2, so với 4 đoạn dài 3 của TẠO-ĐOẠN. Trang cũng nói thẳng rằng với $K=2$ thì vẫn 2 lượt. Tốt.
- *Khác TẠO-ĐOẠN:* đọc một, xuất một, xen kẽ, thay vì đọc $M$ khối, sắp, rồi ghi liền.
  - Mạch 2 đã dạy "đọc, ghi xen kẽ: mỗi khối một lần định vị" (s02-07, s02-10). Vậy chọn thay thế tốn bao nhiêu định vị: **không rút ra được từ trang chiếu (lec13-s03-07)**. Trang chỉ ghi "đọc, ghi mỗi khối một lần".
  - Heap chiếm trọn $M$ khối, vậy khối vào và khối ra ở đâu: **không rút ra được từ trang chiếu (lec13-s03-05)**.

**d) Tính đúng (lec13-s03-08)**
- (a) Đoạn đã sắp: kể lại được.
- (b) Đoạn không cuối có ít nhất $m$ bản ghi, vì khi mở đoạn thì $|H|=m$ và bản ghi chỉ rời H khi được xuất: kể lại được. Trang không nối với đoạn 3 dài 2 ở lec13-s03-07, mà đó chính là "đoạn cuối".
- (c) Đầu vào đã sắp thì E luôn rỗng (tốt nhất): kể lại được.
- **Trường hợp xấu nhất: không rút ra được từ trang chiếu (lec13-s03-08).**

**e) Xe ủi tuyết (lec13-s03-09)**
- *Kể lại được:* vòng tròn là trục khóa, xe là bản ghi vừa xuất, một vòng là một đoạn. Tuyết đang có là $m$ bản ghi, nêm bằng nửa hình chữ nhật "tuyết rơi một vòng", nên một vòng dọn $2m$.
- *Không rút ra được từ trang chiếu (lec13-s03-09):*
  - Vì sao lượng tuyết luôn là $m$. Thiếu mắt xích "mỗi lần xuất một bản ghi thì đọc vào một".
  - Ranh giới giữa "trước xe: đoạn này" và "sau xe: để dành". Trên vòng tròn, điểm nào cũng vừa ở trước xe vừa ở sau xe; thiếu mốc "khóa nhỏ nhất: đầu đoạn".

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| $K=\lfloor M/b_b\rfloor-1$ (s03-01) | Số lô bộ nhớ chứa được, trừ một lô ra, là số đoạn trộn cùng lúc | Đủ |
| $b_b=5$: $K=4<16$, $p=\lceil\log_4 16\rceil=2$ (s03-01) | Ít đường hơn số đoạn thì thêm lượt | Đủ |
| $S=2\lceil b_r/M\rceil+\lceil b_r/b_b\rceil(2p-1)$ (s03-03) | (1) mỗi đoạn đầu đọc liền một lần, ghi liền một lần; (2) mỗi lô định vị $2p-1$ lần | "−1" là do lượt cuối không ghi; s03-02 đã bỏ chi tiết này |
| $b=b_r(2p+1)$; $S=432$; $T=1\,848$ (s03-03) | Kiểm với $b_b=1$, khớp s02-11 | Đủ |
| $b=2\,000$; $S=272$; 1 288 ms (s03-04) | $b_b=5$: 80 lô mỗi lượt, mỗi lô 3 lần | Đủ |
| 2 768 (số đếm, $b_b\nmid25$) (s03-04) | Có lô lẻ nên tốn hơn công thức | **Định tính được, định lượng không** (công thức cho 2 728) |
| $p=\lceil\log_K D\rceil$, (1) lô, (2) chọn thay thế (s03-05) | Lô tác động vào $K$, chọn thay thế tác động vào $D$ | Không ghi chiều: $K$ giảm là bất lợi, $D$ giảm là có lợi |
| $m=Mf_r$ (s03-05) | Heap chứa $M$ khối bản ghi | Khối vào, khối ra ở đâu |
| $\lvert H\rvert+\lvert E\rvert=m\Rightarrow\lvert H\rvert=m$ khi mở; $D\le\lceil n_r/m\rceil$ (s03-08) | Mỗi bước bớt 1 ở H, thêm 1 vào H hoặc E | Đủ; nên ghi "khi còn đầu vào" |
| $O(n_r\log m)$ (s03-07) | Mỗi bản ghi vào heap và ra heap một lần | **Thiếu định vị** |
| $2M$; nêm = nửa chữ nhật (s03-09) | Lượng tuyết $m$ bằng nửa lượng xe dọn trong một vòng | **Thiếu "xuất một, đọc một", thiếu mốc H/E** |
| 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền (s03-09) | $\lceil400/6\rceil=67$, $\lceil\log_2 67\rceil=7$ | **Thiếu định vị và ms** |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| 1. s03-08 thêm xấu nhất, chi phí, "khi còn đầu vào" | Chưa làm | Trang vẫn trống khoảng 40% |
| 2. s03-09 so bằng ms ($M=3$ và $M=25$) | Chưa làm | Vẫn chỉ so lần truyền |
| 3. s03-09 mốc H/E, "xuất một, đọc một" | Chưa làm | |
| 4. s03-04 làm cho 2 768 tính lại được, sửa nhãn "lớn nhất" | **Làm một phần nhỏ** | Thêm "$b_b\nmid25$": đúng, và khớp với mọi cột (chỉ 1 và 5 chia hết 25). Nhưng chưa có số 2 728 / 2 768, vẫn còn nhãn "lớn nhất", và nay có tới bốn cách viết: "(số đếm, $b_b\nmid25$)", "đếm: lô cuối ngắn", "số đếm", "Giả thiết: $b_b$ chia hết độ dài đoạn" |
| 5. Mũi tên "để dành", dải đầu vào đủ 12 ô, $m=3\cdot1$ (s03-06, s03-07) | Chưa làm | |
| 6. s03-05 thêm vế "để dành", chiều của nhãn $p$, khối vào/ra | Chưa làm | |
| Sửa nhỏ s03-00, s03-02 ($L[q]$, lề khung mã), s03-03 | Chưa làm | Tên hàm vẫn sát mép trái khung mã (s03-02, s03-05) |

**Tóm lại:** một trong khoảng tám đề xuất được làm, và mới làm khoảng một phần ba. Hai đề xuất ưu tiên cao (1, 2) chưa được động tới.

---

## Đối chiếu trình tự NT-DSFA-14

Cả hai nội dung là **cải tiến** của sắp xếp–trộn (thuật toán đã đi đủ vòng ở mạch 2), nên chỉ cần vòng rút gọn: ý tưởng → mã giả → độ phức tạp.

Chọn thay thế đi quá vòng rút gọn: có chạy tay, tính đúng, trung bình. Điều này có lý do: mục tiêu s01-03 ghi "giải thích chọn thay thế", và bảng s06-01 dùng kết quả "≥ M khối; trung bình 2M". Nhưng đã đi quá thì phải đi đủ: bất biến → chi phí → tốt nhất, xấu nhất, trung bình.

| Bước | Trộn theo lô | Chọn thay thế |
|---|---|---|
| Bài toán, động cơ bằng số | s03-00 không có số ✗ (nhẹ) | s03-05 "134 đoạn, 8 lượt" ✓ |
| Ý tưởng | s03-01 ✓ | s03-05, thiếu vế "để dành" ✗ (nhẹ) |
| Mã giả, hàm con có tên, gọi lại | s03-02 ✓ (ĐỌC-LÔ gọi lại); mất "lượt cuối: chuyển thẳng" ✗ | s03-05 ✓ |
| Chạy tay ngay sau mã giả, hiện dần | Không có, chấp nhận được với vòng rút gọn | s03-06, s03-07 ✓ |
| Cài đặt | Lô cuối ngắn: nay có "$b_b\nmid25$" (một phần) | Khối vào/ra không nêu ✗ |
| Độ phức tạp | s03-03 (công thức nằm trên trang "Ví dụ", chấp nhận được) | s03-07: truyền và phép so; **thiếu định vị** ✗ |
| Đánh giá | — | Chi phí (s03-07) đứng **trước** bất biến (s03-08) ✗. Tốt nhất ✓, trung bình ✓, **xấu nhất** ✗ |
| Bài tập | 13.6 ✓ | 13.3 ✓ |

Các chỗ lệch cụ thể:
- **lec13-s03-00:** thiếu bước "bài toán bằng số" cho lô.
- **lec13-s03-02:** mã giả bỏ mất chi tiết lượt cuối, chi tiết mà công thức chi phí ở trang sau cần đến.
- **lec13-s03-07 → lec13-s03-08:** dòng chi phí là fragment trên trang chạy tay. Đây là nội dung đánh giá, nên đứng sau bất biến và không hiện theo lượt bấm.
- **lec13-s03-07, lec13-s03-09:** chọn thay thế không được đánh giá bằng định vị và ms. Đây là chỗ lệch nặng nhất. Nó trái với thước đo của cả mạch, và trái với bài học "lần truyền hay thời gian" của mạch 7.
- **lec13-s03-08:** thiếu trường hợp xấu nhất.
- Ứng dụng không lặp lại ✓. Fragment chỉ có ở hai trang chạy tay ✓, trừ dòng chi phí nói trên.

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây **không thêm trang**: mạch vẫn 11 trang, cả bài vẫn 72 trang. Đề xuất chỉ bớt fragment, không thêm. Vì vòng trước chỉ làm được ít, tôi xếp theo thứ tự nên làm và ghi sẵn câu chữ để chép.

### Đề xuất 1 (ưu tiên cao nhất): lec13-s03-09 so bằng ms

Thay dòng "$M=3$, đoạn $2M$: 67 đoạn, 7 lượt; 6 000 thay cho 6 800 lần truyền." bằng hai dòng:
- "$M=3$: 67 đoạn, 7 lượt; truyền 6 000, định vị $800+400\cdot13=6\,000$ → **24 600 ms** (TẠO-ĐOẠN: 25 752)."
- "$M=25$: 8 đoạn, vẫn 1 lượt; định vị $800+400=1\,200$ → **4 920 ms** (TẠO-ĐOẠN: 1 848; lô 5: 1 288). Đoạn dài chỉ có lợi khi bớt được lượt."

Để có chỗ, thu hình tròn và dải duỗi lại khoảng 15%.

Lý do đây là sửa quan trọng nhất:
- Đây là chỗ duy nhất nối hai nửa mạch, trả lời câu "nên dùng lô hay chọn thay thế".
- Nó khớp với thanh "lô 5, M = 25: 1 288 ms" ở s06-03.
- Nó dạy đúng điều mạch 7 nhấn mạnh: so sánh bằng thời gian, không bằng lần truyền.

### Đề xuất 2 (ưu tiên cao): lec13-s03-08 thành "Tính đúng và chi phí: chọn thay thế"

Trang đang trống khoảng 40%, đủ chỗ cho:
- **Bất biến:** thêm "(khi còn đầu vào)" sau $|H|+|E|=m$. Hàng (b) thêm "đoạn cuối có thể ngắn: đoạn 3 dài 2 (s03-07)".
- **Hàng (d) xấu nhất:** "đầu vào sắp ngược: mọi đoạn dài đúng $m$ | mọi y nhỏ hơn bản ghi vừa xuất ⇒ vào E". Ví dụ ngay trên 12 bản ghi đảo ngược: r16, p2, m3, g24, e16, d31, d21, d7, c33, b14, a19, a14. Kết quả là [m3, p2, r16], [d31, e16, g24], [c33, d7, d21], [a14, a19, b14]: bốn đoạn dài 3, như TẠO-ĐOẠN.
- **Hàng chi phí**, chuyển từ s03-07 sang và bỏ fragment: "Truyền $2b_r$ như TẠO-ĐOẠN; định vị $2b_r$ vì đọc, ghi xen kẽ (TẠO-ĐOẠN: $2\lceil b_r/M\rceil$); heap $O(n_r\log m)$ phép so."
- **Hình nhỏ tùy chọn** cạnh hàng (d): dải "m = 3 chỗ" đổi dần H H H → H H E → H E E → E E E, chú thích "mọi bản ghi đọc vào đều để dành". Hình dùng cùng màu với s03-06.

Sau sửa này, s03-07 bớt một fragment. Thứ tự thành bất biến → chi phí, và có đủ tốt nhất (c), xấu nhất (d), trung bình (s03-09).

### Đề xuất 3: lec13-s03-09, nối mắt xích của xe ủi tuyết

- **Hình tròn:** thêm một vạch bán kính đậm, cố định, nhãn "khóa nhỏ nhất: đầu đoạn".
  - Phần tuyết từ xe chạy tới vạch: tô trắng viền đậm, nhãn "H: đoạn này".
  - Phần tuyết từ vạch chạy tới xe: tô xám, nhãn "E: để dành".
  - Hai màu này trùng với ô trắng H, ô xám E ở s03-06.
- **Nhãn "tuyết rơi một vòng":** đổi thành "tuyết rơi một vòng: xuất một, đọc một ⇒ tuyết luôn $m$".

### Đề xuất 4: lec13-s03-04, làm xong phần đã bắt đầu

- **Lời giải:** đổi thành "tăng: $K=11<16$, thêm một lượt; công thức cho 2 728, đếm thật **2 768 ms**: đoạn 25 khối = 12 lô đủ + 1 lô 1 khối, nên lượt 1 đọc 208 lô thay vì 200." Bỏ ký hiệu $\nmid$, hoặc viết bằng chữ "2 không chia hết 25 (độ dài đoạn)".
- **Thống nhất một cách viết:** chú giải thành "số đếm: $b_b$ không chia hết độ dài đoạn ⇒ lô cuối ngắn". Giả thiết ở s03-02 thêm "(không chia hết: xem s03-04)".
- **Nhãn trên cột $b_b=5$:** đổi "lớn nhất" thành "nhanh nhất: $b_b$ lớn nhất còn $p=2$".
- **Tùy chọn:** trên mỗi cột "số đếm", thêm một vạch rỗng ở giá trị theo công thức: 2 728, 1 936, 1 528, 1 748, 1 888 ms. Sinh viên khi đó thấy ngay khoảng chênh của lô lẻ, và thấy thứ tự các cột không đổi.

### Đề xuất 5: lec13-s03-06, lec13-s03-07, mũi tên và dải đầu vào

- **Mũi tên đứt "để dành":** cho chạy qua cột H, cong xuống ô E mới thêm. Ô E mới này vốn đã viền đậm ở hàng ⑥, nên làm như vậy ở mọi hàng.
- **Dải đầu vào (s03-06):** thêm ba ô gạch g24, a19, d31 trước c33, nhãn "vun heap". Dải khi đó đủ 12 ô như s01-06.
- **Câu dẫn (s03-06):** "$m=Mf_r=3\cdot1=3$".

### Đề xuất 6: lec13-s03-05, cột chữ

- **Câu ý tưởng:** thêm vế "…; nhỏ hơn thì để dành (E) cho đoạn sau".
- **Chú thích $p$:** "(1) lô: $K$ giảm ⇒ $p$ có thể tăng · (2) chọn thay thế: $D$ giảm ⇒ $p$ có thể giảm".
- **Ghi chú:** "bỏ qua khối vào, khối ra".

### Sửa nhỏ

- **lec13-s03-00:** câu dẫn thêm số, ví dụ "$M=25$: định vị 1 728 trong 1 848 ms; $M=3$: 134 đoạn, 8 lượt".
- **lec13-s03-02:**
  - Dòng in đậm thành "lô ra đủ $b_b$ khối: ghi liền (lượt cuối: chuyển thẳng)". Đây là lỗi mới, cần cho $2p-1$.
  - Đổi $L[q]$ thành $L_q$.
  - Thêm lề trong cho hai khung mã (cả s03-05). Tên hàm đang sát mép trái khung; ở s03-05, "▷ mở đoạn mới" chạm mép phải.
- **lec13-s03-03:** rút dòng "$b_b=1$: $K=24$, $p=1$, 1 848 ms" thành "$b_b=1$: $K=24\ge D$, $p=1$". Kết quả 1 848 đã có ở dòng $T$.
- **lec13-s03-04 (hình):** chữ "truyền" chỉ ghi trong cột 6 và 8. Hoặc ghi trong mọi cột, hoặc bỏ, vì chú giải đã có.

---

## Số liệu đã kiểm

- **s03-01:** $K=24$ và 4; 400 và 80 lô mỗi lượt; $\lceil\log_4 16\rceil=2$ ✓.
- **s03-03:** $S=32+400=432$; $T=120+1\,728=1\,848$ ✓.
- **s03-04, kiểm theo công thức:**
  - $b_b=5$: $200+272\cdot4=1\,288$ ✓.
- **s03-04, đếm từng lô:**
  - $b_b=2$: $32+208+201+201=642$ lần định vị, tức 2 768 ms ✓. Lượt 1 ra hai đoạn 275 và 125 khối, tức 138 + 63 lô.
  - $b_b=3$: $32+144+135+135=446$, tức 1 984 ms ✓.
  - $b_b=4$: $32+112+103+103=350$, tức 1 600 ms ✓.
  - $b_b=6$: $32+80+70+70+68+68=388$, $T=280+1\,552=1\,832$ ✓.
- **s03-04, tiêu chí "$b_b\nmid25$":** đúng với mọi cột có ghi "số đếm" (2, 3, 4, 6, 8). Với $b_b=5$, đoạn sau lượt 1 dài 100 khối, vẫn chia hết ✓.
- **s03-06, s03-07:** chạy lại CHỌN-THAY-THẾ ra đúng ba đoạn [a19 … r16], [b14, d21, m3, p2], [a14, d7] và đúng H, E ở từng hàng ✓.
- **s03-09:** $\lceil400/6\rceil=67$; $\lceil\log_2 67\rceil=7$; $400\cdot15=6\,000$; $400\cdot17=6\,800$ ✓.
- **Số trong đề xuất:**
  - $M=3$: $S=800+5\,200=6\,000$, $T=600+24\,000=24\,600$ ms.
  - $M=25$: $D=8$, $p=1$, $S=1\,200$, $T=120+4\,800=4\,920$ ms.
  - Đầu vào sắp ngược cho bốn đoạn dài 3 ✓.

## Chấm điểm

Điểm giữ như vòng trước. Thay đổi duy nhất (giải thích "$b_b\nmid25$" ở s03-04) chưa đủ để nâng tiêu chí nào. Hai tiêu chí "Ý đồ của mạch" và "Hiểu trực quan thuật toán" chưa thể đạt 9, vì mục Kể lại vẫn còn những chỗ "không rút ra được từ trang chiếu" ở lec13-s03-05, s03-07, s03-08, s03-09. "Liên kết ví dụ–toán" chưa thể đạt 9, vì ý 3 chưa đủ: 2 768, định vị của chọn thay thế, và mắt xích $2M$.

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8,5 |
| Hiểu trực quan thuật toán | 8,5 |
| Mạch dẫn dắt | 8,5 |
| Trực quan hóa | 8,5 |
| Liên kết ví dụ–toán | 8 |
| Cân bằng trực giác–chứng minh | 7,5 |
| Từ lý thuyết đến thuật toán | 8 |
