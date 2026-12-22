# Nhận xét của Claude CLI (thay Codex): mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế", Bài 13 (2026-12-22)

- Nguồn: phiên Claude CLI độc lập (`claude -p`, model claude-opus-5-5, effort high, chỉ đọc, không chung ngữ cảnh với phiên điều phối), thay Codex; chạy bằng `tools/deck/codex_review.py`.
- Bản được nhận xét: `2627-1/lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` tại `683b6b9` cộng thay đổi chưa commit; 11 trang (lec13-s03-00, lec13-s03-01, lec13-s03-02, lec13-s03-03, lec13-s03-04, lec13-s03-05, lec13-s03-06, lec13-s03-07, lec13-s03-08, lec13-s03-09, lec13-s03-10).
- Vòng sau chỉnh sửa; nhận xét trước: `nhan-xet-claude-mach3-2026-12-22-vong1.md`.
- Điểm: Ý đồ của mạch 8,0; Hiểu trực quan thuật toán 7,5; Mạch dẫn dắt 7,5; Trực quan hóa 8,0; Liên kết ví dụ–toán 7,0; Cân bằng trực giác–chứng minh 6,5; Từ lý thuyết đến thuật toán 7,0. Chưa đạt điều kiện dừng (mọi tiêu chí ≥ 9).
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
# Nhận xét bản sau chỉnh sửa: mạch 3 "Khối đệm cho mỗi đoạn và chọn thay thế" (lec13-s03-00 → lec13-s03-10)

## Kể lại như sinh viên

*(Chỉ dựa trên ảnh và chữ của 11 trang, cộng với những gì mạch 1–2 đã dạy.)*

### 1. Ý đồ của phần này

Ở mạch 2, sắp bảng đăng ký học với M = 25 mất 1 848 ms. Thanh ở s02-11 cho thấy 1 728 ms trong số đó là định vị, nên muốn nhanh hơn thì phải bớt định vị. Mạch này nêu hai cách cải tiến sắp xếp–trộn ngoài bộ nhớ:
- Đọc theo **lô** b_b khối liền nhau: mỗi lô chỉ tốn một lần định vị. Đổi lại, số đường K giảm nên có thể phải thêm lượt. Vì vậy phải chọn b_b.
- **Chọn thay thế**: tạo đoạn dài hơn bộ nhớ, nên có ít đoạn hơn.

Trình tự của mạch: ý tưởng lô (s03-01) → mã giả và chi phí (s03-02) → câu hỏi và lời giải chọn b_b (s03-03, s03-04) → mã giả chọn thay thế (s03-05) → chạy tay (s03-06, s03-07) → tính đúng (s03-08) → đoạn trung bình 2M (s03-09) → bài tập (s03-10).

Tôi kể lại được ý đồ này. Phần "vì sao" (định vị chiếm gần hết thời gian) tôi phải lấy từ s02-11, vì không trang nào của mạch 3 nhắc lại con số này. Đây chỉ là chỗ hụt nhẹ.

### 2. Các phương pháp

**a) Trộn nhiều đường theo lô (s03-01, s03-02)**
- *Ý tưởng:* mỗi lần định vị thì đọc luôn b_b khối liền nhau của một đoạn.
- *Từng bước:*
  - Bộ nhớ chia thành ⌊M/b_b⌋ lô. Một lô làm lô ra, mỗi lô còn lại gắn với một đoạn.
  - Lúc đầu, ĐỌC-LÔ nạp lô đầu của mỗi đoạn.
  - Lô ra đầy thì ghi liền một lần.
  - Lô của đoạn Lᵢ dùng hết mà Lᵢ còn khối thì gọi ĐỌC-LÔ: định vị một lần, đọc tối đa b_b khối.
  - Phần lõi, tức lấy bản ghi nhỏ nhất ra và đẩy bản ghi kế vào heap, bị thay bằng "…". Phần này **không rút ra được từ trang chiếu (lec13-s03-02)**, tôi phải tự ghép với s02-06.
- *Vì sao giải được:* số lô mỗi lượt giảm từ 400 xuống 80 (hình s03-01).
- *Khác trước ở đâu:* mạch 2 dùng một khối cho mỗi đoạn. Ở đây mỗi đoạn có b_b khối, nên K giảm từ 24 xuống 4 và p tăng từ 1 lên 2 (nhãn trong hình s03-01).

**b) Chọn b_b (s03-03, s03-04)**
- Tôi kể lại được: b_b = 2 cho K = 11 < 16, nên thêm một lượt và chậm hơn b_b = 1.
- Biểu đồ chia ba nhóm theo p. Trong nhóm p = 2, cột càng về bên phải càng thấp. b_b = 5 là "lớn nhất còn 2 lượt", nên nhanh nhất.
- Vì sao 5 là giới hạn (cần K ≥ 4, tức ⌊25/b_b⌋ ≥ 5): tôi tự suy được từ các nhóm màu trong biểu đồ, trang không viết ra.
- Con số **2 768 ms**:
  - Theo công thức S ở s03-02, tôi tính được 32 + 200·3 = 632 lần định vị, tức 2 728 ms.
  - Chú giải "đếm: lô cuối ngắn" cho tôi biết có sai lệch, nhưng không cho biết lô nào ngắn và ngắn bao nhiêu.
  - Vì vậy cách ra 2 768 **không rút ra được từ trang chiếu (lec13-s03-04)**.

**c) Chọn thay thế (s03-05 → s03-09)**
- *Ý tưởng:* bản ghi mới đọc vào mà không nhỏ hơn bản ghi vừa xuất thì vẫn nối được vào đoạn đang ghi. Câu này có ở cột phải của s03-05, nhưng nằm *dưới* công thức p, nên tôi đọc nó sau mã giả.
- *Từng bước:*
  - Đổ m bản ghi đầu vào heap H; kho để dành E rỗng.
  - Mỗi bước: lấy bản ghi nhỏ nhất của H ghi ra đoạn, rồi đọc một bản ghi y.
  - Nếu y lớn hơn hoặc bằng bản ghi vừa xuất thì y vào H; nhỏ hơn thì y vào E.
  - Khi H rỗng: đóng đoạn, lấy E làm H mới, mở đoạn mới.
  - Hai trang chạy tay (s03-06, s03-07) cho tôi theo dõi được từng hàng. Dải "m = 3 chỗ" cho thấy mỗi hàng đổi nhiều nhất một ô H thành E.
- *Vì sao giải được:* ví dụ cho 3 đoạn dài 6, 4, 2, còn TẠO-ĐOẠN cho 4 đoạn dài 3. Trang nói rõ với K = 2 thì số lượt không đổi.
- *Khác TẠO-ĐOẠN:* TẠO-ĐOẠN (mạch 2) đọc đầy bộ nhớ, sắp rồi ghi một mạch. Chọn thay thế vừa xuất vừa đọc, xen kẽ liên tục.
  - Vì đọc ghi xen kẽ, mỗi khối có thể tốn một lần định vị, đúng thứ mạch này đang muốn giảm. Hệ quả này **không rút ra được từ trang chiếu (lec13-s03-07, lec13-s03-09)**. Trang chỉ nói "đọc, ghi mỗi khối một lần", tức chỉ đếm truyền.
- *Tính đúng (s03-08):*
  - (a): tôi kể lại được.
  - (b) "đoạn không cuối có ít nhất m bản ghi": trang chỉ ghi "mở với |H| = m; |H| + |E| = m". Mắt xích "mỗi lần xuất, E tăng nhiều nhất 1, nên cần ít nhất m lần xuất thì H mới rỗng" **không rút ra được từ trang chiếu (lec13-s03-08)**.
  - Trường hợp xấu nhất (đầu vào sắp ngược thì mọi đoạn dài đúng m) **không rút ra được từ trang chiếu (lec13-s03-08)**.
- *Xe ủi tuyết (s03-09):*
  - Nhãn mới giúp tôi biết vòng tròn là trục khóa, xe là khóa vừa xuất, trước xe là "đoạn này", sau xe là "để dành", ngay sau xe dày 0, ngay trước xe dày nhất.
  - Vẫn **không rút ra được từ trang chiếu (lec13-s03-09)**:
    - tuyết là gì: bản ghi đang ở trong heap, hay bản ghi mới đọc vào;
    - vì sao tuyết rơi đều (khóa ngẫu nhiên);
    - vì sao lượng tuyết đang nằm là m (bộ nhớ luôn đầy);
    - vì sao một vòng xe ứng với một đoạn;
    - vì sao trong một vòng xe ủi được 2m: lượng tuyết sẵn có m cộng lượng rơi trong vòng m.
  - Nhãn "nêm: nửa vòng" còn gây hiểu nhầm là nêm chiếm nửa vòng tròn.

### 3. Các công thức chính

| Công thức (trang) | Kể lại bằng lời | Chỗ thiếu |
|---|---|---|
| K = ⌊M/b_b⌋ − 1 (s03-01) | Số lô bộ nhớ chứa được, bớt một lô ra, phần còn lại là số đoạn trộn cùng lúc | Đủ |
| b_b = 1: K = 24 ≥ 16, p = 1; b_b = 5: K = 4 < 16, p = 2 (s03-01) | K ≥ D thì một lượt là xong. K nhỏ hơn D thì phải thêm lượt | p = 2 là do log₄16 = 2. Phải nhớ từ s02-03, chấp nhận được |
| S = 2⌈b_r/M⌉ + ⌈b_r/b_b⌉(2p − 1) (s03-02) | (1) mỗi đoạn đầu đọc một lần, ghi một lần, khối liền. (2) số lô mỗi lượt. 2p − 1: p − 1 lượt vừa đọc vừa ghi, lượt cuối chỉ đọc | Đủ (đã thêm nhãn 2p − 1) |
| b = 400·5 = 2 000 (s03-02) | Tổng số lần truyền | Số 5 = 2p + 1 **không rút ra được từ trang chiếu (lec13-s03-02)** |
| 2 000·0,1 + 272·4 = 1 288 ms (s03-02) | Thời gian truyền cộng thời gian định vị (t_T, t_S lấy từ s01-02) | Đủ |
| 2 768 (đếm) (s03-04) | Thời gian khi đếm từng lô | Cách ra 642 lần định vị **không rút ra được (lec13-s03-04)** |
| p = ⌈log_K D⌉, nhãn (1) lô, (2) chọn thay thế (s03-05) | Lô tác động vào K, chọn thay thế tác động vào D | Không ghi chiều: K giảm làm p tăng, D giảm làm p giảm |
| m = M·f_r (s03-05) | Số bản ghi heap giữ khi dùng trọn M khối | Không nói khối vào và khối ra nằm ở đâu |
| \|H\| + \|E\| = m (s03-08) | Dải "m = 3 chỗ": H co lại thì E lớn lên | Cách suy ra "ít nhất m bản ghi" thiếu (xem trên) |
| O(n_r log m) (s03-07) | Mỗi bản ghi qua heap một lần | Thiếu số lần định vị |
| 2M; 67 đoạn, 7 lượt; 6 000 thay cho 6 800 (s03-09) | 400/6 ≈ 67, ⌈log₂67⌉ = 7, 400·15 = 6 000 | Nguồn gốc của 2M thiếu như trên. Không có ms, không có số lần định vị |

---

## Đề xuất lần trước: đã làm gì, làm tốt đến đâu

Có hai ràng buộc mới làm thay đổi cách đánh giá:
- Cải tiến và thuật toán phụ chỉ đi **vòng rút gọn** (ý tưởng, mã giả, độ phức tạp).
- Không dùng `fragment` ngoài phần chạy tay; trần 72 trang; phần ứng dụng chỉ nêu ở mạch 1.

Một số đề xuất cũ vì thế **không còn áp dụng**. Tác giả không làm những đề xuất đó là đúng.

| Đề xuất lần trước | Trạng thái | Nhận xét |
|---|---|---|
| s03-01: nêu tính chất đánh đổi | **Đã làm** | Câu "Định vị mỗi lượt giảm theo b_b; K giảm nên p có thể tăng", cùng nhãn "K: 24 → 4, p: 1 → 2" trong hình. Tốt. Chữ "giảm theo b_b" còn mơ hồ, nên viết "chia cho b_b (400 → 80)" |
| s03-01: hiện dần 3 lượt bấm, vẽ cán cân | Không còn áp dụng (cấm fragment) | Nhãn tĩnh hiện có đã đủ |
| s03-02: viết đủ mã giả, bỏ "…", "như cũ" | **Chưa làm** | Vẫn còn "…" hai chỗ. Chú thích vẫn ghi "nạp khối đầu" và "nạp khối kế tiếp" thay vì "lô". Dòng đầu của khung phải bị cắt sát mép |
| s03-02: gắn nhãn (2p − 1) | **Đã làm, tốt** | "2p − 1: p − 1 lượt đọc, ghi; lượt cuối chỉ đọc" |
| s03-02: giải thích b = 2 000 = b_r(2p + 1) | **Chưa làm** | |
| s03-02: tách chi phí ra trang riêng | Không còn áp dụng (vòng rút gọn, trần trang) | Nhưng nên dời S sang s03-03 để lấy chỗ cho mã giả (xem đề xuất 1) |
| Trang mới: chạy tay trộn theo lô | Không còn áp dụng (vòng rút gọn) | Hình s03-01 cùng ĐỌC-LÔ có tên đã cho biết khi nào nạp lô |
| s03-04: nêu quy tắc chọn b_b | **Đã làm** | "b_b = 5: lớn nhất còn 2 lượt" cộng nền nhóm theo p. Rất tốt |
| s03-04: giải thích chữ "đếm" | **Làm một phần** | Có chú giải "đếm: lô cuối ngắn" nhưng không có số. Cột ghi "số đếm" còn chú giải ghi "đếm", không thống nhất |
| s03-03: thêm gợi ý "so K với D" | Chưa làm | Nhẹ |
| Mô tả hình s03-04 lệch ảnh (p = 4, vạch đứt) | **Đã sửa** | Mô tả, ảnh và số liệu nay khớp nhau |
| Trang mới trước s03-05 (bài toán, tính chất, ý tưởng) | Làm theo dạng rút gọn | Câu ý tưởng đã lên s03-05. Hợp với vòng rút gọn, nhưng câu này nằm dưới công thức p, sau mã giả |
| s03-05: ghi chiều tác động cho nhãn p | **Chưa làm** | |
| s03-05: thêm "trả L" | **Đã làm** | "đóng đoạn cuối; trả các đoạn" |
| s03-06/07: cột "cuối đoạn", nhãn chuyển đoạn | **Làm một phần, tốt** | Cột "xuất" in đậm cùng hàng "đã xuất … ← cuối" thay được cột cuối đoạn. Nhãn "mở đoạn mới, H ← E" nay chỉ gắn một lần (hàng 7, hàng 11). Hết lỗi lặp |
| s03-08: khung khởi tạo/duy trì/kết thúc, lập luận (b), xấu nhất | **Chưa làm** | Trang vẫn còn trống hơn nửa |
| s03-09: giải thích xe ủi tuyết | **Làm một phần** | Thêm nhãn trục khóa, xe vừa xuất, trước/sau xe, dày 0/dày nhất. Vẫn thiếu bốn mắt xích lập luận (xem phần Kể lại) |
| s03-09: so sánh bằng ms và số lần định vị | Chưa làm | Xem đề xuất 4. Bảng lần trước cũng tính sai số lần định vị khi tạo đoạn |
| Trang cài đặt, trang ứng dụng | Không còn áp dụng | |
| Bài tập cuối mạch, đưa 13.6 về | **Đã làm** (s03-10) | Nhưng lời giải in ngay dưới câu hỏi và chỉ nhắc lại s03-01, s03-04 (xem đề xuất 6) |
| Giả thiết m = M·f_r bỏ qua khối vào/ra | **Chưa làm** | |
| Ký hiệu L[q] | Chưa sửa | |

Tóm lại: các sửa đổi rẻ về chữ và nhãn đều đã làm và làm tốt, nhất là biểu đồ s03-04 và nhãn 2p − 1. Ba chỗ nặng nhất vẫn còn nguyên: mã giả có "…" (s03-02), lập luận tính đúng (s03-08), và lập luận 2M (s03-09).

---

## Đối chiếu trình tự NT-DSFA-14

**Cách phân loại.** Thuật toán chính là sắp xếp–trộn ngoài bộ nhớ, đã đi đủ vòng ở mạch 2. Cả hai nội dung của mạch 3 đều là **cải tiến**, nên mỗi cái đi vòng rút gọn: ý tưởng → mã giả → độ phức tạp. Ví dụ, tính đúng và bài tập là phần thêm, chấp nhận được vì mục tiêu học tập s01-03 có ghi "chọn số khối đệm, giải thích chọn thay thế".

| Bước rút gọn | Trộn theo lô | Chọn thay thế |
|---|---|---|
| Ý tưởng | s03-01 ✓ | s03-05, cột phải ✓, nhưng đặt **sau** mã giả trong thứ tự đọc |
| Mã giả (hàm con có tên, có lời gọi lại) | s03-02: ĐỌC-LÔ có tên, có lời gọi ✓. Thân hàm bị "…" che ✗. SẮP-XẾP-NGOÀI ghi "như cũ" | s03-05 đầy đủ ✓, có lời gọi lại "CHỌN-THAY-THẾ thay TẠO-ĐOẠN" ✓ |
| Chạy tay ngay sau mã giả (chỉ chỗ này có fragment) | Không có, chấp nhận được với vòng rút gọn | s03-06, s03-07 ✓, hiện dần 6 lượt bấm ✓ |
| Độ phức tạp | S ở s03-02 ✓, ví dụ chọn b_b ở s03-03, s03-04 ✓ | s03-07: truyền và O(n_r log m) ✓. **Thiếu số lần định vị**, mà đó lại là thước đo chính của mạch |
| Phần thêm: tính đúng, trung bình | — | s03-08 đứng *sau* độ phức tạp ở s03-07, trong khi NT đặt bất biến trước thời gian. Lệch nhẹ. Có tốt nhất (c) và trung bình (s03-09), **thiếu xấu nhất** |
| Bài tập cuối mạch | s03-10 ✓ | Không có phần nào cho chọn thay thế |

Các chỗ lệch cụ thể:
- **lec13-s03-02:** mã giả không đủ bước ("…").
- **lec13-s03-05:** câu ý tưởng đứng sau công thức p và sau mã giả trong thứ tự đọc. Nên đưa câu ý tưởng lên đầu cột phải và hạ công thức p xuống dưới.
- **lec13-s03-07 → lec13-s03-08:** độ phức tạp đi trước bất biến.
- **Fragment:** chỉ có ở s03-06, s03-07, ngay sau listing s03-05. Đúng quy định ✓.
- **Ứng dụng:** không lặp lại trong mạch ✓.

---

## Vấn đề và đề xuất theo trang

Mọi đề xuất dưới đây **không thêm trang**: số trang của mạch giữ nguyên 11, cả bài vẫn 72.

### Đề xuất 1 (ưu tiên cao): lec13-s03-02 viết đủ mã giả, dời công thức chi phí sang lec13-s03-03
- **lec13-s03-03** đang chỉ có hai dòng. Chuyển công thức S (gồm nhãn (1), (2), 2p − 1) từ s03-02 sang đây.
  - Thêm một dòng kiểm với số quen thuộc: "b_b = 1: S = 32 + 400·1 = 432; b = 400·3 = 1 200; 120 + 1 728 = 1 848 ms". Số này khớp s02-11, nên công thức được kiểm ngay trước mắt.
  - Sau đó đặt câu hỏi b_b = 2. Sinh viên có công thức trong tay để tự tính.
  - Thêm gợi ý: "so K với D = 16".
  - Đổi tiêu đề thành "Chi phí trộn theo lô; chọn b_b khi M = 25, câu hỏi".
- **lec13-s03-02** dùng chỗ trống vừa có để viết đủ TRỘN-NHIỀU-ĐƯỜNG theo lô. Tô màu đúng ba dòng khác s02-06:
  ```
  TRỘN-NHIỀU-ĐƯỜNG(L₁, …, L_q; b_b)
    với i ← 1..q: ĐỌC-LÔ(Lᵢ)                  ▷ nạp lô đầu
    H ← VUN-HEAP(bản ghi đầu của mỗi Lᵢ)
    trong khi H khác rỗng:
      (t, i) ← LẤY-ĐỈNH(H); thêm t vào lô ra
      lô ra (b_b khối) đầy: ghi liền một lần
      nếu lô của Lᵢ hết và Lᵢ còn khối: ĐỌC-LÔ(Lᵢ)   ▷ nạp lô kế
      nếu Lᵢ còn bản ghi: ĐẨY-VÀO(H, bản ghi kế của Lᵢ)
    ghi lô ra cuối nếu còn bản ghi
  ```
  - Viết SẮP-XẾP-NGOÀI(r, M; b_b) thành ba dòng như s02-04, chỉ đổi dòng K ← ⌊M/b_b⌋ − 1, thay cho chữ "như cũ".
  - Thống nhất ký hiệu L_q.
  - Sửa khung code bên phải để chữ không bị cắt sát mép.
- Giữ phép tính b_b = 5 (S = 32 + 80·3 = 272, 1 288 ms) cho lời giải ở s03-04. Viết **b = b_r(2p + 1) = 400·5 = 2 000** để sinh viên thấy số 5 từ đâu ra.

### Đề xuất 2: lec13-s03-04 cho số cụ thể của "đếm"
- Thay chú giải "đếm: lô cuối ngắn" bằng: "số đếm: đoạn 25 khối, b_b = 2 cần 13 lô (lô cuối 1 khối), công thức tính 12,5. Đếm 642, công thức 632 lần định vị."
- Dùng thống nhất một chữ: "số đếm".
- Có thể vẽ thêm trên mỗi cột "số đếm" một vạch ngắn rỗng ở giá trị công thức: 2 728, 1 528, 1 748, 1 888 ms. Chú thích: "vạch: công thức (giả thiết chia hết)".
- **Nên thêm cột b_b = 3:** K = 7, p = 2, số đếm 446 lần định vị, **1 984 ms** (công thức cho 1 936). Nhóm p = 2 khi đó giảm đều 2 768 → 1 984 → 1 600 → 1 288. Sinh viên nhìn thấy ngay quy luật "trong cùng p, b_b càng lớn càng nhanh", và chỗ trống ở b_b = 3 không còn gây thắc mắc.

### Đề xuất 3: lec13-s03-05 đặt câu ý tưởng trước, ghi chiều tác động
- Cột phải đọc từ trên xuống theo thứ tự:
  1. Câu ý tưởng: "bản ghi đọc vào không nhỏ hơn bản ghi vừa xuất thì nối vào đoạn hiện tại; nhỏ hơn thì để dành".
  2. Câu bài toán: "TẠO-ĐOẠN, M = 3: 134 đoạn, 8 lượt".
  3. m = M·f_r, ghi kèm "(chưa kể khối vào, ra)".
  4. Công thức p, nhãn đổi thành "(1) lô: K giảm ⇒ p có thể tăng · (2) chọn thay thế: D giảm ⇒ p có thể giảm".

### Đề xuất 4 (ưu tiên cao): lec13-s03-07 và lec13-s03-09 thêm số lần định vị của chọn thay thế
- Mạch này lấy *định vị* làm thước đo. Nhưng chọn thay thế đọc và ghi xen kẽ, nên theo mô hình s02-10, mỗi khối tốn một lần định vị: **2b_r** khi tạo đoạn, thay vì 2⌈b_r/M⌉ của TẠO-ĐOẠN.
- Thay dòng cuối s03-07 bằng: "Truyền: mỗi khối đọc, ghi một lần. Định vị: 2b_r nếu đọc, ghi từng khối xen kẽ (TẠO-ĐOẠN: 2⌈b_r/M⌉). Heap: O(n_r log m) phép so."
- Trên s03-09, thay dòng chỉ đếm truyền bằng một dòng so sánh:
  - **M = 3:** TẠO-ĐOẠN 6 800 truyền, 6 268 định vị, 25 752 ms. Chọn thay thế 6 000 truyền, 800 + 400·13 = 6 000 định vị, 24 600 ms.
  - **M = 25:** D giảm từ 16 xuống 8 nhưng p vẫn bằng 1, trong khi định vị tăng từ 432 lên 1 200. Kết quả 4 920 ms so với 1 848 ms.
  - Kết luận: "đoạn dài hơn chỉ có lợi khi bớt được lượt; đọc, ghi theo lô để giữ lợi thế định vị".
- Dòng này nối hai nửa của mạch với nhau. Sinh viên đọc xong biết khi nào nên dùng chọn thay thế, đúng tiêu chí "từ lý thuyết đến thuật toán".

### Đề xuất 5 (ưu tiên cao): lec13-s03-08 viết đủ lập luận, thêm trường hợp xấu nhất
Trang còn trống hơn nửa nên không cần thêm trang.
- Viết lại theo khung của s02-09:
  - *Khởi tạo:* đoạn rỗng, H gồm m bản ghi đầu.
  - *Duy trì:* chỉ xuất phần tử nhỏ nhất của H, chỉ nhận y lớn hơn hoặc bằng x, nên mọi phần tử của H vẫn lớn hơn hoặc bằng bản ghi cuối.
  - *Kết thúc:* H rỗng thì đóng đoạn; đoạn đã sắp.
- (b): "mỗi lần xuất, E tăng nhiều nhất 1 (dải m = 3 chỗ ở s03-06: mỗi hàng đổi nhiều nhất một ô H thành E). H chỉ rỗng khi \|E\| = m, nên cần ít nhất m lần xuất."
- Thêm dòng **(d) xấu nhất: đầu vào sắp ngược**: mọi y đều để dành, mọi đoạn dài đúng m. Ví dụ 12 bản ghi xếp ngược r16, p2, …, a14 cho 4 đoạn dài 3, bằng TẠO-ĐOẠN. Trang khi đó có đủ ba trường hợp: tốt nhất (c), xấu nhất (d), trung bình (s03-09).

### Đề xuất 6: lec13-s03-09 gắn chú thích tĩnh đánh số ①–④ vào hình
Không dùng fragment, cũng không thêm trang. Đặt bốn dòng ngắn dưới hai hình (nếu cần chỗ thì dùng chỗ của dòng "M = 3 … 6 800 lần truyền" sau khi dòng đó đã thay theo đề xuất 4):
1. **Tuyết** là bản ghi đang ở trong heap. Bản ghi mới đọc vào rơi ngẫu nhiên, đều trên trục khóa (vì khóa ngẫu nhiên). Lượng tuyết trên đường luôn là m.
2. **Xe** là khóa vừa xuất. Xe chạy hết **một vòng là một đoạn**.
3. Ngay sau xe tuyết vừa bị ủi nên dày 0. Ngay trước xe tuyết đã tích suốt một vòng nên dày nhất. Lớp tuyết vì thế là một nêm có diện tích m.
4. Trong một vòng, xe ủi phần tuyết có sẵn (m) cộng phần tuyết rơi trước xe trong vòng ấy (m), tức cả hình chữ nhật **2m bản ghi = 2M khối**.

Đổi nhãn "nêm: nửa vòng" thành "nêm = nửa hình chữ nhật".

### Đề xuất 7: lec13-s03-10 không in sẵn lời giải, thêm phần chọn thay thế
- Các trang bài tập ở s02-12 và s04-11 chỉ có câu hỏi. Ở s03-10, lời giải nằm ngay dưới câu hỏi và chép lại câu ở s03-01, nên bài tập mất tác dụng. Nên bỏ ba dòng lời giải (hoặc để vào ghi chú bài giảng).
- Thêm câu (d): "Chạy CHỌN-THAY-THẾ, m = 3, trên 12 bản ghi động vật của Bài tập 13.2 (s02-12)". Đáp án để giảng viên dùng: ba đoạn dài 7, 3, 2: [emu, kangaroo, platypus, wallaby, warthog, wombat, zebra], [hyena, lion, meerkat], [baboon, hornbill]. TẠO-ĐOẠN cho 4 đoạn.

### Sửa nhỏ
- **lec13-s03-01:** "giảm theo b_b" đổi thành "chia cho b_b".
- **lec13-s03-02:** giả thiết "b_b chia hết độ dài đoạn" nên thêm "(không chia hết: lô cuối ngắn, xem s03-04)".
- **lec13-s03-07:** nên kẻ một vạch mảnh giữa hàng 6 và 7, và giữa hàng 10 và 11, để thấy ranh giới đoạn trùng với lúc "H ← E".

## Số liệu đã kiểm
- s03-01, s03-02: 1 288 ms; s03-04: 1 848, 2 768, 1 600, 1 288, 1 832, 2 008 ms. Số đếm của b_b = 2, 4, 6, 8 lần lượt là 642, 350, 388, 412 lần định vị. Tất cả khớp.
- s03-07: ⌈log₂3⌉ = 2. s03-09: ⌈400/6⌉ = 67, ⌈log₂67⌉ = 7, 400·15 = 6 000, 400·17 = 6 800. Khớp.
- **Riêng s03-09:** số "67 đoạn" chỉ đúng khi heap dùng trọn M khối, chưa kể khối vào/ra. Cần ghi rõ giả thiết này (đề xuất 3).

## Chấm điểm

| Tiêu chí | Điểm |
|---|---|
| Ý đồ của mạch | 8 |
| Hiểu trực quan thuật toán | 7,5 |
| Mạch dẫn dắt | 7,5 |
| Trực quan hóa | 8 |
| Liên kết ví dụ–toán | 7 |
| Cân bằng trực giác–chứng minh | 6,5 |
| Từ lý thuyết đến thuật toán | 7 |
