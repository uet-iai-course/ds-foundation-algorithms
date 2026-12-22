# Storyboard Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ (giai đoạn 3: dựng lại theo NT-DSFA-14)

Tệp này thay storyboard giai đoạn 2 (bản đồng bộ v40; bản sao ở scratchpad `storyboard-before-gd3-rewrite.md`, lịch sử trong git). Deck dựng lại theo trình tự mười bước của tác giả; điểm và vòng rà của giai đoạn 2 không chuyển sang.

- **Deck:** `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html`; bản đầu vào để giữ mặt trang: `deck.frozen-v41.html` (scratchpad). Mã nguồn "v41 `sKK-mm`" trong tệp này là mã trang của bản đó.
- **Nguồn nội dung (P1):** `materials/lec-12/lecture-note.md` commit `270c7c2` (bản dựng lại `008bc55`, các sửa ĐG1, ĐG2, ĐG4, ĐG5 của `1614f75`, và các bổ sung của vòng rà deck: ĐỌC-NÚT và số 111 nút trong (NX 12.20), TRA-MỞ-RỘNG (TL 12.28), CHỌN-HỘI, LỌC-SAU (TL 12.32), bất biến vòng VÀ và 8,2 ms đọc hai bitmap (sau MĐ 12.36), câu "bảng nhỏ không cần chỉ mục" (§6), cận $-1$ ở bảng §6); `materials/lec-12/exercises.md` (Bài tập 12.5–12.18, số không đổi); gói thực hành `materials/lec-12/code/` (`bplus_tree.py`, `bam_mo_rong.py`, `tron_danh_sach.py`, `dem_khoi.py`). Sách: Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019), viết tắt DSC. Mọi số hiệu khối 12.k trong tệp này lấy từ ghi chú (số hiệu không đổi giữa `1614f75` và `270c7c2`), không từ bảng đánh số của kế hoạch.
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md`: NT-DSFA-13 (trang tình huống), **NT-DSFA-14** (trình tự mười bước, bố cục mạch, listing, ví dụ chạy tay bằng fragment; đoạn "Số trang" với bốn mục nới trần của tác giả 2026-12-22: (a) 70 trang giảng, 15 trang recitation; (b) trang "Tính đúng: …", "Ý tưởng chứng minh: …" trần 50; (c) hiện dần ở mạch Tổng kết; (d) ghi chú trần 20 300 chữ không kể mã), VP-DSFA-9 ("cấu trúc heap"), **VP-DSFA-10** (tiếng Việt chủ đạo), GC-DSFA-9 (giả mã tiếng Việt); `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `ke-hoach-cau-truc-v2.md` mục 5 (scratchpad, điều phối viên duyệt 2026-12-22). Chỗ storyboard lệch kế hoạch ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard, `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả.
- **Bản sửa v2 (2026-12-22), sau vòng rà 1:** áp danh sách việc V1–V33 của bản phân loại `gd3-storyboard-triage-v1.md` (scratchpad) và sáu quyết định của điều phối viên: giữ 64 + 14 trang, không tách trang; `s07-09b` có fragment, `data-handrun`; K-TRONG-Q chỉ ở recitation, tên mạch 5 giữ; mật độ trang listing theo quy tắc tạm của NT-DSFA-14; Tổng kết giữ bảng, không cây quyết định; đề xuất ghi chú ĐG1, ĐG2, ĐG4, ĐG5 coi như đã có trong ghi chú, ĐG3 bị bác. Thay đổi chính:
  - mạch 1: `s01-06` có dòng thay số và "Trực quan."; `s01-04b` ba làn có tên; `s01-09` hình 12 ô; `s01-10` theo ghi chú; `s01-05` hai câu ≤ 20 từ; mục tiêu 3, 4 theo ghi chú;
  - mạch 2: `s02-17` (cận chiều cao) lên trước `s02-15`; `s02-03` chạy tay bằng hình, có vế duy trì của bất biến; `s02-06` câu ý tưởng gọi tên bốn tính chất; `s02-12` hàng trạng thái dưới cây; `s02-13`–`s02-16` thêm thay số, bộ nhớ, tốt nhất của phép chèn;
  - mạch 3: `s03-04` thành ▶ (tra Wu); `s03-05` có lý do dừng và "Trực quan."; `s03-09` bảng thủ tục × (I1)–(I3); `s03-10` chi phí chèn theo MĐ 12.30; `s03-11` thêm câu băm mở rộng;
  - mạch 4: `s04-03` chạy tay bằng hình hai con trỏ, ba dải $\cap$, $\cup$, $\setminus$; `s04-05` thành bảng đánh giá (khởi tạo, duy trì, kết thúc, phép so từ $\min$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$, bộ nhớ); `s04-01` về trần 40;
  - mạch 5: `s05-01` hình lưới có tên; $E$ sang `s05-02`; `s05-04` hình chỉ mục đảo; `s05-05` bất biến và lý do của bài toán (ĐG5); `s05-06` vai trò của $k$;
  - mạch 6: `s06-01` ba ý kết luận và ô phải theo $m$; `s06-02` theo bảng §6 của ghi chú; `s06-04` năm câu;
  - mạch 7: mặt trang đủ cho mọi trang; `s07-09b` fragment; luật dừng kiểm trước ở `s07-04`, `s07-05`;
  - số đếm ước lại theo cách đếm của `deck_lint.py` (mục 10); trang ▶ thành 11.
- **Bản sửa v3 (2026-12-22), sau vòng rà 2 (vòng rà storyboard cuối):** áp toàn bộ danh sách việc V1–V16 (§10) của bản phân loại `gd3-storyboard-triage-v2.md` (scratchpad) và các mục vòng 1 người rà vòng 2 còn thấy thiếu (§9), cùng bốn quyết định của điều phối viên: ĐG6 bác, ghi chú giữ nguyên, vết $\cup$ trên deck lấy từ VD 12.25 (`s05-04`), dải $\cup$ và lượt 7 của `s04-03` bỏ, câu 3 của `s06-04` thành câu số phép so (MĐ 12.33: 3 và 5); fragment chạy tay ở các trang lời giải recitation sau listing được phép (không phải câu hỏi cho tác giả); giới hạn 20 000 từ của ghi chú tính không kể mã (GC-DSFA-16), đã đóng; vòng rà toàn bài nhận mọi mục trang không kèm ghi chú diễn giả, nên trường "Mặt trang" và "Hình" của mọi trang viết đủ để kể lại bài từ chúng. Thay đổi chính:
  - mạch 1: `s01-06` ba dòng thay số 44, 5, 41 ms và "Trực quan." mới; `s01-04b` bốn làn và định nghĩa bộ đệm; `s01-07` câu hỏi mang truy vấn điểm, hình có dấu định vị; `s01-09` tên dưới ô, nhãn số khối; `s01-10` sáu hàng, ô hệ thống gộp;
  - mạch 2: tiêu đề "Tính chất k"; `s02-03` khối bị bỏ tô xám; `s02-07` rút về trần 40; `s02-12` bố cục hai ô; `s02-14` cột "Lamport ghi", trần 60; cận chiều cao có ngoặc (1)–(3); mã `s02-15` (cận chiều cao), `s02-16` (điểm), `s02-17` (khoảng) theo thứ tự trình bày;
  - mạch 3: `s03-02` khối `aligned` 480, 20,8, 208,3, 9; `s03-03` dòng $800\gg3$; `s03-04` tiền tố; `s03-05` chú thích luật dừng trong listing (12 dòng); `s03-08` bảng chỗ dễ sai theo mã; `s03-09` cột "Phi ví dụ"; `s03-10` số lần thử lại và kết luận;
  - mạch 4: `s04-01` truy vấn lên tiêu đề cột; `s04-02` câu ý tưởng có lý do, ba chú thích nhánh; `s04-03` nhãn ①–⑤, chỉ hai dải $\cap$, $\setminus$; `s04-04` bảng rút gọn; `s04-05` duy trì hai trường hợp, lần so ④, "Trực quan."; `s04-06` câu TRỘN trước 12.16;
  - mạch 5: dòng dẫn có 10 000 và 313; `s05-01` tập cạnh mỗi hàng; `s05-02` dòng chia từ máy, $n_A$, hai chú thích; `s05-04` tiêu đề câu ý tưởng, thẻ tài liệu, quy tắc $64m<n_r$ hai chiều, ba lời gọi TRỘN theo VD 12.25; `s05-05` ba nhánh; `s05-06` chấm đếm, cung so sánh, $4+6\ge2+3$;
  - mạch 6: `s06-01` ms mỗi truy vấn, vạch 10 ms, năm giả thiết, ô phải theo $m$ có nhãn 109 nút; `s06-02` nhóm theo bài toán, đơn vị, băm tách hàng; `s06-03` 9 nút; `s06-04` dòng mở bắt buộc, ba câu; `s06-05` cột "Trên lớp"; `s06-06` §14.6.1, §15.3.2, Note 15.1;
  - mạch 7: sáu trang lời giải hiện dần (`data-handrun`); `s07-02` dải ba cây theo lời giải; `s07-02b` chép 29, chuyển 19, chuỗi ①–⑤; `s07-04`, `s07-06` số vào dòng hiển thị và bảng; `s07-07` "Kết luận:"; `s07-09` giới hạn trước listing; `s07-09b` ba ô cố định, "đếm 2"; `s07-10` cột "Tính chất được kiểm";
  - chung: mục 2 thêm nhãn "Quy ước:" và ngoại lệ màu cho $g$, $g_j$; mục 3, 4, 5, 9 theo các trang mới; số đếm đếm lại theo `deck_lint.py` (mục 10: trung vị ước 30); mục 11–15 cập nhật.

- **Bản đồng bộ v4 (2026-12-22), theo deck `270c7c2`:** storyboard theo đúng deck đã đẩy sau hai chu kỳ rà deck và bốn mục nới trần của tác giả (NT-DSFA-14, "Số trang"); tệp này không còn là kế hoạch trước bản nháp mà là bản đối chiếu của deck. Thay đổi:
  - số trang 70 + 15 (mạch 1: 11; 2: 20; 3: 13; 4: 9; 5: 9; 6: 8; recitation 15); bảy trang mới có mục riêng: `s02-17b` (cải tiến: nút trong trong bộ đệm), `s03-00b` (bài toán: tra một khóa trong 10 ms), `s04-00b` (ví dụ: lọc sau hay giao trước), `s04-01b` (CHỌN-HỘI, LỌC-SAU), `s05-03b` (tính đúng của bitmap), `s06-01b` (trả lời từng truy vấn), `s07-09c` (tính đúng của K-TRONG-Q);
  - mục viết lại vì tiêu đề, mục đích hay đối tượng trung tâm đổi: `s02-02`, `s02-15`, `s02-16`, `s03-03`, `s03-07` (thêm Kim), `s03-08` và `s04-04` (deck có mã Python; storyboard giữ điểm cần lưu ý theo N9 đã quyết), `s04-05`, `s04-06`, `s06-01`, `s06-02`, `s06-04` (đứng trước `s06-03` như deck), `s07-05`, `s07-07` (hình chồng lớp thay bảng); `s02-11` thêm hình;
  - mọi trang có số đo thật trên deck ("đo trên deck `270c7c2`" ở trường "Số đếm"); mục 10 theo số đo, trung vị 30;
  - fragment ở mạch 6 (`s06-01`, `s06-01b`, `s06-02`, `s06-04`) theo NT-DSFA-14 nới (c); mục 2, 11;
  - ngoại lệ `deck_lint.py` ở mục 11: trần 50 (`s02-14`, `s02-15`, `s03-09`, `s04-05`, `s05-03b`, `s07-09c`), bảng chi phí ≤ 60 (`s02-16`, `s03-10`), `NOTECOPY` ở `s01-04`, ba `STRUCT` của recitation sau Tổng kết, bốn `STRUCT` fragment ở mạch 6;
  - mục 0, 1, 7, 8, 9, 12, 13, 14, 15 và đoạn đầu mỗi mạch cập nhật; ngân sách thời gian 120 + 60 phút cho 70 + 15 trang.

- **Bản v5 (2026-12-22), theo T1–T14 tác giả duyệt** (`NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-14 "Số trang" và §6; kế hoạch `gd3-plan-T.md` phần 2, scratchpad). Trần mới: 75 trang giảng, 16 trang recitation; ghi chú 20 550 chữ không kể mã; CHỌN-CẤU-TRÚC và cây quyết định ở Tổng kết (ngoại lệ NT15); bảng tổng kết trần 75; trần 50 cho trang tính đúng kể cả khi có hình; hiện dần ở mạch mở đầu và ở `s03-03`. Thay đổi:
  - sáu trang mới có mục riêng: `s01-11` (Bài tập 12.1, T10), `s03-02b` (tính chất của băm, T2), `s04-05b` (danh sách lệch kích thước, T4), `s05-03a` (cài đặt bitmap, T3), `s06-01a` (CHỌN-CẤU-TRÚC, cây quyết định, T5), `s07-08b` (dữ liệu, đầu vào, đầu ra của 12.15, T8, T14); `s03-00b` viết lại thành bài toán, ví dụ, ứng dụng (T2);
  - dữ liệu T1: $L(\text{base})=[2,4]$, bốn tài liệu; viết lại `s05-04`, `s05-06`, `s07-08`, `s07-09b` (thêm bảng T7); `s07-09c`, `s07-10` (T14) theo;
  - viết lại `s05-03b` (hình hòa vốn, T3, T13), `s06-01b` (chạy tay CHỌN-CẤU-TRÚC, T5), `s06-02` (cột ms, chú giải, T6);
  - dòng "Bản v5" ở `s01-01`, `s01-04b`, `s01-06`, `s01-07` (T10), `s02-15`, `s02-16` (T11), `s03-03` (T2), `s03-10` (T12), `s04-05` (T4, T13), `s07-00`, `s07-01` (T8), `s07-09c`, `s07-10` (T14);
  - mục 0, 1, 2, 5, 7, 8, 9, 10, 11, 12, 14, 15 và đầu mỗi mạch; thời gian 120 + 60 phút cho 75 + 16 trang;
  - số đếm của trang mới và trang sửa là số dự kiến theo kế hoạch; người dựng deck đo lại bằng `deck_lint.py`.

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14:** 1 Mở đầu (khung NT11 cộng bài toán, ví dụ, ứng dụng của cả hai bài toán); 2 Tìm bản ghi theo khóa trên đĩa và B+-Tree; 3 Băm tĩnh và băm mở rộng; 4 Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp; 5 Chỉ mục bitmap và chỉ mục đảo; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú, trừ mạch 5: ghi chú "Chỉ mục bitmap, chỉ mục đảo và trộn bằng cấu trúc heap", deck "Chỉ mục bitmap và chỉ mục đảo" (điều phối viên, 2026-12-22), vì thuật toán heap K-TRONG-Q chỉ lên deck ở lời giải Bài tập 12.15 của recitation.
2. **Số trang: 75 + 16, đúng trần tác giả duyệt 2026-12-22 (T1–T14).** Mạch 1: 12; mạch 2: 20; mạch 3: 14; mạch 4: 10; mạch 5: 10; mạch 6: 9; recitation 16. Bảy trang thêm ở deck `270c7c2` (`s02-17b`, `s03-00b`, `s04-00b`, `s04-01b`, `s05-03b`, `s06-01b`, `s07-09c`); sáu trang thêm ở v5 (`s01-11`, `s03-02b`, `s04-05b`, `s05-03a`, `s06-01a`, `s07-08b`).
3. **Bài toán, thuật toán chính, cải tiến:**
   - bài toán 1, tìm bản ghi theo khóa: hai cách cơ sở QUÉT, TÌM-NHỊ-PHÂN-KHỐI nằm trong phần tính chất của mạch 2; thuật toán chính B+-Tree (CHỌN-CON, TÌM-LÁ, TÌM, TÌM-KHOẢNG, CHÈN, TÁCH-LÁ, CHÈN-VÀO-CHA, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI), vòng đầy đủ; cải tiến: giữ nút trong trong bộ đệm (ĐỌC-NÚT, vòng rút gọn ở cuối mạch 2, `s02-17b`), băm tĩnh (vòng rút gọn, mở bằng bài toán con `s03-00b`; tính chất `s03-02b`), băm mở rộng (vòng đầy đủ, có cài đặt);
   - bài toán 2, chọn bản ghi theo nhiều điều kiện: ví dụ lọc sau và giao trước (`s04-00b`), CHỌN-HỘI và LỌC-SAU (`s04-01b`) gọi thủ tục chính TRỘN, vòng đầy đủ; cải tiến: tìm nhị phân khi hai danh sách lệch kích thước (`s04-05b`, T4); phép toán trên bitmap VÀ, HOẶC, KHÔNG (cài đặt `s05-03a`, tính đúng `s05-03b`); chỉ mục đảo; TRỘN-LẦN-LƯỢT (vòng rút gọn: ý tưởng, mã giả, chi phí). K-TRONG-Q ở recitation, có trang tính đúng `s07-09c`.
   - Tổng kết: thủ tục CHỌN-CẤU-TRÚC, cây quyết định (`s06-01a`) và chạy tay trên năm truy vấn (`s06-01b`) (T5; ngoại lệ NT15 tác giả duyệt);
4. **Listing (NT-DSFA-14 bước 6):** mỗi thủ tục của ghi chú có một listing trên deck, tên viết hoa trùng tên trong khối thuật toán của ghi chú và trùng tên hàm Python (`quet`, `tim_nhi_phan_khoi` trong `dem_khoi.py`; `chon_con` … `k_trong_q`; VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO là `vun_heap`, `lay_dinh`, `day_vao`), mỗi thủ tục định nghĩa một lần rồi chỉ gọi lại. Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ 24 px, không thu nhỏ; mật độ theo quy tắc tạm "Mật độ trang listing" của NT-DSFA-14: mỗi thủ tục ≤ 20 dòng, mỗi cột ≤ 14 dòng, tối đa hai cột bằng `div.ex-grid2`, chữ ngoài `<pre>` tính theo NT17. Chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên. `deck_lint.py` không đếm chữ trong `<pre>`.
5. **Ví dụ chạy tay (▶):** 11 trang (`s02-03`, `s02-09`, `s02-12`, `s03-02`, `s03-04`, `s03-06`, `s03-07`, `s04-03`, `s05-03`, `s05-06`, `s07-09b`), mỗi trang ngay sau listing của nó; fragment theo NT-DSFA-14 bước 6 (mục 2). Dữ liệu chỉ lấy từ ghi chú. Cùng sáu trang lời giải chạy tay của recitation (`s07-02`, `s07-02b`, `s07-03`, `s07-05`, `s07-05b`, `s07-07`), 17 trang này mang thuộc tính `data-handrun` (bước 6 của NT-DSFA-14, không phải nới P7). Ngoài chúng, bảy trang có `fragment` mà không `data-handrun`: mạch mở đầu `s01-07` (3 lượt), `s01-04b` (4) (T10); `s03-03` (3) (T2); mạch 6 `s06-01` (7), `s06-01b` (5), `s06-02` (3), `s06-04` (3) (mục nới (c)); đều theo quyết định tác giả 2026-12-22. `s07-09b` có 6 lượt (thêm $u=4$, T1).
6. **Cài đặt (bước 7):** ba trang (`s02-13`, `s03-08`, `s04-04`), lấy từ phần cài đặt §2.4, §3.3, §4.3 của ghi chú và mã gói thực hành. Cả ba là bảng điểm cần lưu ý; mã ở ghi chú (khối thu gọn) và gói thực hành. Deck `270c7c2` có mã Python ở `s03-08`, `s04-04`; bản sửa cuối thay bằng điểm cần lưu ý (N9, điều phối viên 2026-12-22).
7. **Ứng dụng (bước 3):** trang `s01-04b` (Tình huống 12.1) và bảng `s01-10` (năm hàng trên ba loại hệ thống, mỗi hàng một trang DSC ở ghi chú diễn giả). Không số hiệu năng ngoài nguồn.
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-07`; mạch 2 `s02-12`; mạch 3 `s03-07`; mạch 4 `s04-03` (cùng câu hỏi mở ví dụ ở `s04-00b`); mạch 5 `s05-03`; mạch 6 `s06-04` (cùng câu hỏi "mỗi truy vấn có dưới 10 ms không?" của `s06-01b`); mạch 7 mỗi bài một "Câu hỏi (Bài tập 12.k):". Câu hỏi của mạch 2–5 là một bước của ví dụ chạy tay, lời giải hiện ở fragment kế (quyết định E9 của tác giả, NT33).
9. **Bài tập cuối mạch (bước 10):** 12.1 (`s01-11`, mạch mở đầu, T10), 12.2 (`s02-18`), 12.3 (`s03-11`), 12.16 (`s04-06`), 12.4 (`s05-07`) chỉ đề; 12.8 ở Tổng kết (`s06-03`, sau câu hỏi tự kiểm tra) chỉ đề, lời giải tóm tắt ở ghi chú diễn giả; recitation 12.9, 12.11, 12.13, 12.15.
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, cả trong tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3); chỉ giữ tiếng Anh cho B+-Tree, bitmap, heap và chữ viết tắt (I/O). "Bitmap Index" của v41 đổi thành "chỉ mục bitmap" ở mọi mặt trang, kể cả recitation, tiếng Anh trong ngoặc viết thường "bitmap index" như DSC; "đống" đổi thành "cấu trúc heap" (VP-DSFA-9).
11. **Rà soát chạy lại từ đầu:** cấu trúc mọi mạch đổi, nên storyboard qua vòng rà toàn bài rồi từng mạch, deck qua vòng Claude CLI mới cho từng mạch (đếm lượt lại từ 1, tối đa ba chu kỳ), cùng bảy tiêu chí, cùng điều kiện dừng và các tiêu chí đã miễn (mạch 1: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán; mạch 6: Hiểu trực quan thuật toán). `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung; nêu hai bài toán (đầu vào, đầu ra, mô hình chi phí), ví dụ, ứng dụng; Bài tập 12.1; vấn đề trung tâm | Bài 01 ($t_T$, $t_S$, khối), CTDL (tìm nhị phân, băm) | hai bài toán có số: 76766 trên 4 khối (4,4 ms và 12,3 ms), $\{2,9\}\cap\{9,12\}=\{9\}$; 100 truy vấn mỗi giây trên 400 khối | đặt câu hỏi: cấu trúc nào chỉ ra các khối cần đọc | Mở đầu, Mục tiêu, Kiến thức tiên quyết, §1.3, §1.4, Tình huống 12.1; `topic-01`, `-04`, `-05`, `-22` | — (bìa `s01-01`) | 12 | 20 | cách nào đọc xong trước (`s01-07`) / `s01-08` |
| 2 | Tìm bản ghi theo khóa trên đĩa và B+-Tree | thuật toán | bốn tính chất của bài toán 1; QUÉT, TÌM-NHỊ-PHÂN-KHỐI làm mốc; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí của B+-Tree; cải tiến giữ nút trong trong bộ đệm (ĐỌC-NÚT); Bài tập 12.2 | mô hình chi phí, bài toán 1, VD 12.4 | tra cứu điểm, khoảng, chèn trên B+-Tree; $(h_i+1)(t_S+t_T)$, cận khoảng, $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$; truy vấn điểm trên `takes` 20,5 ms, 8,2 ms khi ba mức trên ở bộ đệm | trả lời nửa "một khóa, một khoảng" | §2.1–§2.4; `topic-06` … `-09` | `s02-00` | 20 | 33 | khóa nào được thêm vào gốc (`s02-12`) / `s02-12` lượt 6 |
| 3 | Băm tĩnh và băm mở rộng | thuật toán (cải tiến) | bài toán con "một khóa trong 10 ms" (ví dụ, ứng dụng); cải tiến 1 rồi bốn tính chất của băm; cải tiến 1 (băm tĩnh, vòng rút gọn) và cải tiến 2 (băm mở rộng, vòng đầy đủ, cài đặt `tach_thung`); giới hạn với truy vấn khoảng; Bài tập 12.3 | truy vấn điểm B+-Tree đọc $h_i+1=5$ khối | tra 1 thùng; $(1+c)$ khối; chèn trên băm mở rộng, (I1)–(I3); 52 ms cho truy vấn khoảng | trả lời "một khóa" bằng 1 khối, và vì sao B+-Tree vẫn giữ truy vấn khoảng | §3.1–§3.4; `topic-10` … `-13` | `s03-00` | 14 | 24 | CHÈN-MỞ-RỘNG làm gì với Katz (`s03-07`) / `s03-07` lượt 3 |
| 4 | Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp | thuật toán | ví dụ lọc sau và giao trước; năm tính chất của bài toán 2; CHỌN-HỘI, LỌC-SAU; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí của TRỘN; cải tiến danh sách lệch kích thước; Bài tập 12.16 | bài toán 2, VD 12.5; chỉ mục trả tập con trỏ | giao, hợp, hiệu hai danh sách; $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh; $2t_S+(b_1+b_2)t_T$ | trả lời "nhiều điều kiện": chỉ đọc khối của phần giao | §4.1–§4.3; `topic-14` … `-16` | `s04-00` | 10 | 17 | TRỘN với phép hiệu xuất gì (`s04-03`) / `s04-03` lượt 6 |
| 5 | Chỉ mục bitmap và chỉ mục đảo | thuật toán (cải tiến) | cải tiến cho thuộc tính ít giá trị (bitmap, có cài đặt và tính đúng) và cho từ khóa (chỉ mục đảo, TRỘN-LẦN-LƯỢT); Bài tập 12.4 | TRỘN tốn tới $10\,000$ phép so sánh khi mỗi điều kiện khớp $5\,000$ bản ghi | VÀ, HOẶC, KHÔNG trên từ máy, $\lceil n_r/w\rceil$; chỉ mục đảo; ít nhất $k$ trong $q$, cận $T(q+1)/2-T/q$ | trả lời "nhiều điều kiện" khi thuộc tính ít giá trị và khi điều kiện là từ khóa | §5.1–§5.3; `topic-17` … `-19` | `s05-00` | 10 | 16 | mấy bản ghi thỏa ba điều kiện bit (`s05-03`) / `s05-03` lượt 2 |
| 6 | Tổng kết | tổng kết | trả lời câu hỏi trung tâm theo loại truy vấn (`s06-01`), bằng thủ tục CHỌN-CẤU-TRÚC (`s06-01a`) và cho từng truy vấn (`s06-01b`); bảng tổng kết; câu hỏi tự kiểm tra; bài tập tổng hợp 12.8; bài tập về nhà; tài liệu | đầu ra mạch 2–5 | chọn cấu trúc theo loại truy vấn và nêu giả thiết làm lựa chọn hỏng | trả lời | §6, Tình huống 12.1–12.2, Tóm tắt; `topic-20`, `-22`, `-23`, `-25` | `s06-00` | 9 | 10 | mỗi truy vấn có dưới 10 ms không (`s06-01b`); ba câu tự kiểm tra (`s06-04`) / hàng hiện dần của `s06-01b`; ô lời giải hiện dần của `s06-04` |
| 7 | Bài tập trên lớp | thực hành | chạy tay bốn cấu trúc, kiểm bất biến; bài toán, tính đúng và chi phí của K-TRONG-Q | mạch 2–5 | lời giải 12.9, 12.11, 12.13, 12.15 khớp `exercises.md` | luyện | `exercises.md`; `topic-24` | `s07-00` | 16 | 60 | mỗi bài một "Câu hỏi (Bài tập 12.k):" / trang lời giải kế tiếp |

Phần giảng 12 + 20 + 14 + 10 + 10 + 9 = 75 trang; 20 + 33 + 24 + 17 + 16 + 10 = 120 phút. Recitation 16 trang, 60 phút (12.9: 16; 12.11: 14; 12.13: 10; 12.15 gồm `s07-08b`, `s07-09c`: 17; trang tiêu đề và `s07-10`: 3). Mỗi trang mới của v5 khoảng 1,5 phút, lấy từ các trang chạy tay dài: mạch 2 bớt 3 phút (`s02-03`, `s02-09`, `s02-12`), mạch 3 và 4 giữ tổng (bớt ở `s03-06`, `s03-07`, `s04-03`), mạch 1, 5, 6 thêm 1 phút mỗi mạch.

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Mạch 1 để lại hai con số của VD 12.4 (quét 4,4 ms; tìm nhị phân 12,3 ms vì mỗi khối một lần định vị) và mục tiêu 10 ms mỗi truy vấn của Tình huống 12.1. Mạch 2 mở bằng tính chất "định vị đắt".
- **2 → 3.** Truy vấn điểm qua B+-Tree trên `takes` đọc $h_i+1=5$ khối, 20,5 ms khi bộ đệm rỗng, 8,2 ms khi ba mức trên ở bộ đệm (VD 12.15, NX 12.20; `s02-16`, `s02-17b`). Mạch 3 mở bằng bài toán con "một khóa trong 10 ms" và hỏi cách đọc 1 khối (`s03-00b`).
- **3 → 4.** Chỉ mục băm và B+-Tree trả lời một điều kiện trên một khóa; điều kiện "Comp. Sci. và lương từ 90 000" của bài toán 2 cần kết hợp hai tập con trỏ: giao trước 12,3 ms, lọc sau 16,4 ms (§4.1, `s04-00b`).
- **4 → 5.** TRỘN tốn một phép so sánh cho mỗi định danh nó vượt qua: hai điều kiện, mỗi điều kiện khớp $5\,000$ bản ghi của `takes`, tốn tới $10\,000$ phép so sánh (câu cuối §4.3). Mạch 5 thay danh sách bằng hàng bit: 313 phép AND; phép so sánh và phép toán trên từ máy cùng được đếm là một phép toán (§1.4).
- **5 → 6.** Mỗi cấu trúc rẻ cho một loại điều kiện: bitmap trên khóa của `takes` cần $10^4$ bitmap, băm đọc mọi thùng cho truy vấn khoảng (câu cuối §5). Mạch 6 chọn cấu trúc theo loại truy vấn.
- **6 → 7.** Recitation chạy tay chèn B+-Tree, băm mở rộng, bitmap theo khoảng và trộn bằng cấu trúc heap, kiểm bất biến ở mỗi bước.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="12">`, lớp gốc `course-deck`; không `<style>`. `data-slide-id` dạng `lec12-sKK-mm`; trang tiêu đề mạch `lec12-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 12". Mã trang mới đánh lại theo mạch mới; mã trùng với v41 không có nghĩa là cùng trang (cột "Quyết định" nêu trang nguồn).
- **Fragment (ngoại lệ P7: trang ▶ và, từ deck `270c7c2`, mạch Tổng kết):**
  - mỗi fragment là một bước, gọi theo tên thủ tục trong listing (CHỌN-CON, TÁCH-LÁ, …) hay nhãn bước in nghiêng của ghi chú (*đọc khối giữa*, *thu hẹp đoạn*, *quét lá*, …);
  - phần đổi ở bước đó được tô (viền đậm hay nền nhạt, kèm nhãn chữ, không chỉ màu);
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`);
  - khi hiện hết, trang chứa đủ mọi bước (NT23), nên bản in và ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng chồng lớp: `figure.handrun-stack` chứa `<img>` lớp 0 (trạng thái đầu, `role="img"`, `alt` mô tả trạng thái cuối đủ mọi bước) và các lớp `-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`; mọi lớp cùng `viewBox`. Lớp CSS `.handrun-stack` (vị trí tương đối, lớp con tuyệt đối) thêm vào `lecture-course.css`, phạm vi `.lecture-12` nếu chưa dùng chung;
  - ngoại lệ ngoài trang ▶ (tác giả 2026-12-22): mạch mở đầu được hiện dần: `s01-07` (①②③ của tìm nhị phân), `s01-04b` (bốn dòng thời gian và làn); `s03-03` hiện dần ba khung (T2); mạch Tổng kết được hiện dần: `s06-01` (lớp hình theo từng cột, rồi "Kết luận:"), `s06-01b` (từng hàng truy vấn), `s06-02` (ba nhóm hàng), `s06-04` (từng ô lời giải); cùng luật chỉ thêm, không ẩn; các trang này không mang `data-handrun`;
  - trang ▶ mang `data-handrun="true"`, kể cả trang `s03-04` (một lượt TRA-BẢNG) và các trang lời giải chạy tay của recitation: `s07-09b` và `s07-02`, `s07-02b`, `s07-03`, `s07-05`, `s07-05b`, `s07-07` (quyết định điều phối 2026-12-22: fragment chạy tay ở recitation, sau listing của bài, là bước 6 của NT-DSFA-14, không phải nới P7; không phải câu hỏi cho tác giả); `deck_lint.py` nên báo `fragment` ở trang không có thuộc tính này (việc công cụ của điều phối viên, mục 14 N4);
  - phần tử đã dùng xong (khóa đã lấy ra, ô đã vượt qua) được gạch ngang hay tô xám, không ẩn.
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái, tách bằng khoảng trắng, ngoài KaTeX (số đứng riêng cũng tính ngoài bảng), cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái, số và công thức không tính; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang chữ), 30 (trang có hình; nhắm 20), 50 cho trang có tiêu đề "Tính đúng: …" hay "Ý tưởng chứng minh: …", kể cả khi có hình (NT-DSFA-14 mục nới (b), T13; nhắm vẫn 30; công cụ vẫn báo `SYLL40` hay `SYLL30`), 75 cho bảng tổng kết `s06-02` (T6; công cụ báo `SYLL60`), 60 (mục tiêu, nội dung, bảng tổng kết, tiêu đề "Tổng kết …", "So sánh …", tài liệu tham khảo, trang "Bài tập …" không có "Lời giải:"; công cụ nhận các loại này theo tiêu đề). Bảng chi phí NT-DSFA-7, bảng so sánh và bảng ứng dụng có tiêu đề khác cũng trần 60 nhưng công cụ báo `SYLL40`: ngoại lệ ở mục 11. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số ước theo cách đếm này; người viết deck đo lại bằng `deck_lint.py`.
- **Mật độ trang listing** (quy tắc tạm của điều phối viên, ghi ở NT-DSFA-14 đoạn "Mật độ trang listing" của `NGUYEN-TAC-HOC-PHAN.md`, chờ tác giả xác nhận; thay dòng "mã giả tính vào mật độ" của NT-DSFA-7): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục có tên ≤ 20 dòng; mỗi trang tối đa hai cột, mỗi cột ≤ 14 dòng, không thu cỡ chữ; chữ ngoài `<pre>` (dòng dẫn, Đầu vào, Đầu ra, Bất biến, Trực quan, bảng ✓) tính bình thường. Listing dài hơn thì tách thành thủ tục con có tên trùng tên trong ghi chú; mọi listing của bài đã đạt (bảng listing ở mục 4, dòng "Mật độ trang listing" ở mỗi trang listing).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 12, §k (…); Silberschatz và cộng sự 2019, …</p>`. Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Quy ước:` (có trong danh sách nhãn của `CLAUDE.md` học phần và trong đề 12.9, 12.11), `Kết luận:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trực quan.`, `Định nghĩa.`, `Thuật toán.`, `Ví dụ.`; danh sách nhãn của học phần không có "Ý tưởng", nên bước ý tưởng là một câu thường mở bằng động từ ("Đặt …", "Chia …"), trên mặt trang hay ở tiêu đề dạng câu ≤ 16 âm tiết (E1 = B: `s02-06`, `s05-01`, `s05-04`, `s05-05`); dấu thập phân phẩy; không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu từ 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY).
- **Bảng giảng viên** (Ví dụ 12.1; số thứ tự = định danh; khối theo Ví dụ 12.2, $f_r=3$):

| Số | `ID` | `name` | `dept_name` | `salary` | Khối |
|---:|---|---|---|---:|---:|
| 1 | 10101 | Srinivasan | Comp. Sci. | 65 000 | 1 |
| 2 | 12121 | Wu | Finance | 90 000 | 1 |
| 3 | 15151 | Mozart | Music | 40 000 | 1 |
| 4 | 22222 | Einstein | Physics | 95 000 | 2 |
| 5 | 32343 | El Said | History | 60 000 | 2 |
| 6 | 33456 | Gold | Physics | 87 000 | 2 |
| 7 | 45565 | Katz | Comp. Sci. | 75 000 | 3 |
| 8 | 58583 | Califieri | History | 62 000 | 3 |
| 9 | 76543 | Singh | Finance | 80 000 | 3 |
| 10 | 76766 | Crick | Biology | 72 000 | 4 |
| 11 | 83821 | Brandt | Comp. Sci. | 92 000 | 4 |
| 12 | 98345 | Kim | Elec. Eng. | 80 000 | 4 |

- **Bảng màu (NT32)**, giữ của v41: `\tA` (term-a) cho $t_T$ và mọi số hạng truyền; `\tB` (term-b) cho $t_S$ và mọi số hạng định vị; `\tC` (term-c) cho độ sâu toàn cục $g$; `\tD` (term-d) cho độ sâu cục bộ $g_j$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình hay bảng). Ngoại lệ: $g$, $g_j$ giữ `\tC`, `\tD` ở mọi trang của mạch 3 có chúng (`s03-04` … `s03-10`), kể cả trang không có hình, để sinh viên nhận ra hai độ sâu qua các trang; màu luôn đi kèm ký hiệu, không đứng một mình. Phần đổi của fragment tô bằng viền đậm hay nền nhạt không màu, để không trùng bốn màu này.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang đầu tiên mà thuật ngữ xuất hiện trên mặt trang; tiêu đề trang không mang tiếng Anh. Giữ nguyên tiếng Anh: **B+-Tree** (tên cấu trúc dùng trong mọi hệ và giáo trình), **bitmap** (dùng như danh từ chung: "hàng bit" là cách diễn đạt khác, không là tên), **heap** trong "cấu trúc heap" (VP-DSFA-9), chữ viết tắt **I/O**, phép logic **AND, OR, NOT** khi nói về phép trên từ máy (tên thủ tục giả mã là VÀ, HOẶC, KHÔNG). Bảng thuật ngữ của `outline.md` cần ghi ba từ giữ nguyên kèm lý do (mục 13).

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên | Ký hiệu |
|---|---|---|---|
| khối; lần truyền; lần định vị | block; transfer; seek | `s01-02` | $t_T$, $t_S$ |
| phép chọn | selection | ghi chú diễn giả `s01-06` (mặt trang dùng "chọn bản ghi") | |
| truy vấn điểm; truy vấn khoảng | point query; range query | `s01-07`; `s02-09` | $v$; $lb$, $ub$ |
| quét tuyến tính | linear search | `s01-07` | |
| tìm nhị phân | binary search | `s01-07` | |
| định danh | identifier | `s01-09` | |
| chỉ mục | index | `s01-01` (luận điểm bìa) | |
| chỉ mục thưa; chỉ mục dày; chỉ mục nhiều mức | sparse index; dense index; multilevel index | `s02-04` | |
| khối tràn | overflow block | `s02-05` | |
| nút lá; nút trong | leaf node; nonleaf node | `s02-07` | $n$, $h_i$, $P_j$, $K_j$ |
| tách nút | node split | `s02-10` | |
| bộ đệm | buffer | `s01-04b` | |
| chỉ mục phân cụm; không phân cụm | clustering index; nonclustering index | `s02-17` | $m$ |
| thuộc tính phân biệt | uniquifier | ghi chú diễn giả `s02-13` (không lên mặt trang) | |
| băm tĩnh; thùng; thùng tràn | static hashing; bucket; overflow bucket | `s03-01` | $h$, $n_B$, $c$ |
| băm mở rộng | extendable hashing | `s03-03` | |
| bảng địa chỉ thùng | bucket address table | `s03-04` | |
| độ sâu toàn cục; độ sâu cục bộ | global depth; local depth | `s03-04` | $\tC{g}$; $\tD{g_j}$ |
| phép trộn | merge | `s04-02` | $L_1$, $L_2$, $\odot$ |
| chỉ mục bitmap; bitmap tồn tại | bitmap index; existence bitmap | `s05-01`; `s05-02` | $B_a$, $E$, $w$, $n_A$ |
| chỉ mục đảo; danh sách đảo | inverted index; posting list | `s05-04` | $L(x)$ |
| cấu trúc heap nhỏ nhất | min-heap | `s07-08` | VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO |

Ký hiệu khác: $n_r$, $f_r$, $b_r$ (`s01-02`, "Ký hiệu:"); $N$ (`s02-15`); $T$, $q$, $k$ (`s05-05`, $T$ ở "Đầu vào:"). Trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`Kⱼ₋₁`, `Pₜ₊₁`, `gⱼ`, `L₁`); chỉ số không có dạng Unicode viết bằng ngoặc vuông (`L[ℓ]`, `L[1..q]`); khóa nhỏ nhất, lớn nhất của khối viết `Kmin`, `Kmax` ở listing, ở bảng chạy tay và ở hình của cùng trang.

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục). Mật độ theo quy tắc tạm "Mật độ trang listing" của NT-DSFA-14 (mục 2): mỗi thủ tục ≤ 20 dòng, mỗi cột ≤ 14 dòng, tối đa hai cột; chữ ngoài `<pre>` tính theo NT17. Mọi listing dưới đây đã đạt, không cần tách thủ tục con.

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Chữ ngoài `<pre>` | Khối ghi chú | Hàm Python |
|---|---|---|---|---|---|---|
| `s02-02` | QUÉT (7) | TÌM-NHỊ-PHÂN-KHỐI (11) | 11 | ≈ 30 | TL 12.5, 12.6 | `quet`, `tim_nhi_phan_khoi` (`dem_khoi.py`) |
| `s02-08` | CHỌN-CON, TÌM-LÁ, TÌM (13) | TÌM-KHOẢNG (8) | 8 | ≈ 39 | TL 12.14, 12.15 | `chon_con`, `tim_la`, `tim`, `tim_khoang` |
| `s02-10` | CHÈN (7) | CHÈN-VÀO-CHA (9) | 9 | ≈ 39 | TL 12.16 | `chen`, `chen_vao_cha` |
| `s02-11` | TÁCH-LÁ (6) | TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (9) | 6 | ≈ 30 | TL 12.16 | `tach_la`, `tach_nut_trong`, `tao_goc_moi` |
| `s03-01` | TRA-BĂM-TĨNH, CHÈN-BĂM-TĨNH (9, một cột) | — | 5 | ≈ 40 | TL 12.24 | `tra_bam_tinh`, `chen_bam_tinh` |
| `s03-04` | TRA-BẢNG (3, một cột) | — | 3 | ≈ 30 (trang có hình) | TL 12.28 | `tra_bang` |
| `s03-05` | CHÈN-MỞ-RỘNG (12) | NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (11) | 12 | ≈ 38 | TL 12.28 | `chen_mo_rong`, `nhan_doi_bang`, `tach_thung` |
| `s04-02` | TRỘN (14, một cột) | bảng ✓ | 14 | ≈ 28 | TL 12.32 | `tron` |
| `s05-02` | VÀ, HOẶC, KHÔNG (11, một cột) | — | 6 | ≈ 39 | TL 12.35 | `va`, `hoac`, `khong` |
| `s05-05` | TRỘN-LẦN-LƯỢT (8, một cột) | — | 8 | ≈ 39 | TL 12.39 | `tron_lan_luot` |
| `s07-09` | K-TRONG-Q (11, một cột) | — | 11 | ≈ 39 | TL 12.40 | `k_trong_q` |

**Công thức trung tâm** (NT31: nhãn ≤ 4, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$ (Đ 12.3) | `s01-06` | (1) truyền $b\le b_r$ khối · (2) định vị $S$ lần | khối `aligned`: `takes` $b=400$, $S=1$: 44 ms (VD 12.3); $b=10$, $S=1$: 5 ms; $b=10$, $S=10$: 41 ms (câu tự kiểm tra 1 của §1); `s02-01`: rải rác 1 640 ms | "Trực quan. Khối liền chung một lần định vị, bằng 40 lần truyền." |
| $\underbrace{(\lfloor\log_2b_r\rfloor+1)}_{(1)}\underbrace{(\tB{t_S}+\tA{t_T})}_{(2)}$ (MĐ 12.7(b)) | `s02-03` ▶ | (1) số vòng · (2) một lần đọc rời | khối `aligned`: $b_r=4$: $12{,}3>4{,}4$; $b_r=400$: $36{,}9<44$ | "Trực quan. Mỗi vòng bỏ nửa đoạn; thắng quét khi tệp lớn." |
| $(h_i+1)(t_S+t_T)$ (MĐ 12.18(b)) | `s02-16` | bảng chi phí theo đại lượng (khối đọc, thời gian, bộ đệm, bộ nhớ) | Katz 16,4 ms; `takes` 20,5 ms; ba mức trên ở bộ đệm 8,2 ms | "Trực quan. Mỗi mức một khối." |
| $\underbrace{h_i}_{(1)}+\underbrace{\lfloor m/\lceil(n-1)/2\rceil\rfloor}_{(2)}+\underbrace{1}_{(3)}$ nút (MĐ 12.18(c)) | `s02-17` | (1) gốc tới lá đầu · (2) lá giữa · (3) lá cuối | El Said–Kim theo nhãn a, c, d: $3+1+1=5\le6$; $(4+m)\cdot4{,}1\le44\iff m\le6$ | "Trực quan. Lá giữa toàn khóa khớp, đầy từ nửa." |
| $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (ĐL 12.19), bước then chốt $N\ge\underbrace{2}_{(1)}\cdot\underbrace{\lceil n/2\rceil^{h_i-2}}_{(2)}\cdot\underbrace{\lceil(n-1)/2\rceil}_{(3)}$ | `s02-15` | (1) gốc · (2) mỗi mức nút trong · (3) mỗi lá; hình cây ít khóa nhất có ngoặc (1)–(3) | khối `aligned`: $n=4$: $N\ge2^{h_i}$, 4, 8, 16; $N=12$: $4\ge3$; `takes`, $n=20$: 4; $n=100$, $N=10^6$: $h_i\le4$ | "Trực quan. Nút trong chia ít nhất $\lceil n/2\rceil$ nhánh." |
| $(1+c)(t_S+t_T)$ (MĐ 12.25) | `s03-02` ▶ | (1) thùng và $c$ thùng tràn | khối `aligned`: `takes` $n_B=480$, $10\,000/480\approx20{,}8<25$; $n_r=100\,000$: $\approx208{,}3$, chuỗi $\lceil208{,}3/25\rceil=9$ khối | — (dòng tên ba trường hợp: đều, lệch, tràn) |
| $\underbrace{2\cdot400=800}_{(1)}\gg\underbrace{1+2=3}_{(2)}$ (§3.2, câu đầu) | `s03-03` | (1) băm lại cả tệp · (2) một lần tách | chính dòng này | câu ý tưởng của trang |
| $2^{\tC{g}-\tD{g_j}}$ mục trỏ tới thùng $j$ ((I2), Đ 12.27) | `s03-09` | bảng thủ tục × bất biến; "Nhắc lại:" $g$, $g_j$ | [Mozart]: $2^{1-1}=1$, $2^{2-1}=2$, $2^{3-1}=4$ | "Trực quan. Bit sau tiền tố không đổi thùng."; ở `s03-05`: $g_j<g$ tách ngay, $g_j=g$ nhân đôi trước |
| $\underbrace{\tB{2t_S}}_{(1)}+\underbrace{\tA{(b_1+b_2)\,t_T}}_{(2)}$ và số phép so (MĐ 12.33) | `s04-05` | bảng đánh giá; (1) mỗi danh sách một lần định vị · (2) truyền $b_1+b_2$ khối | VD 12.20: 8,2 ms đọc hai danh sách; $3+3-1=5$ phép so | "Trực quan. Mỗi lần so, ít nhất một con trỏ tiến."; bảng đánh giá là bảng thành phần (NT31); hình tô "đã vượt qua" ở `s04-03` |
| $\lceil n_r/w\rceil$ phép toán (MĐ 12.36(b)) | `s05-02` | dòng "Trực quan." mang công thức | dòng hiển thị chia $X$ thành $\lceil n_r/w\rceil$ từ; `takes`: $\lceil10\,000/32\rceil=313\ll10\,000$ | "Trực quan. Một phép toán trên từ máy xử lý $w$ vị trí, không phụ thuộc số bản ghi khớp." |
| $T(q+1)/2-T/q$ phép so sánh (TL 12.39) | `s05-06` ▶ | (1) lần $i$: $D$ tới $(i-1)T/q$, $L[i]$ dài $T/q$ | $T=6$, $q=3$: $\underbrace{4}_{i=2}+\underbrace{6}_{i=3}=10\ge2+3=5$; $q=32$: $\approx16{,}5\,T$ | "Trực quan. Mỗi định danh của $L(x_1)$ bị so ở $q-1$ lần trộn." |

**Kết quả chính và trang:**

| Kết quả | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|
| MĐ 12.7 (quét, tìm nhị phân) | `s02-02` (QUÉT), `s02-03` ▶ (fragment cuối) | dòng "Bất biến:" với vế duy trì trên `s02-03` |
| MĐ 12.17 (chèn giữ B+-Tree) | `s02-14` | bảng thủ tục × tính chất trên `s02-14` (trang bảng, trần 60, ngoại lệ mục 11) |
| MĐ 12.22 (chi phí chèn) | `s02-14` | một dòng: tốt nhất ghi 1 nút, xấu nhất $2h_i+1$; Lamport $5\le7$ |
| ĐL 12.19 (cận chiều cao) | `s02-15` | dòng $N\ge2^{h_i}$ với $n=4$ và bước then chốt $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$; chứng minh đủ ở ghi chú |
| MĐ 12.18 (tra cứu đúng; chi phí điểm, khoảng); NX 12.20 (bộ nhớ) | `s02-16`, `s02-17` | dòng "Bất biến:" trên `s02-16` |
| MĐ 12.25 (băm tĩnh) | `s03-02` ▶ (fragment cuối) | tốt nhất, xấu nhất, kỳ vọng ở dòng hiển thị |
| MĐ 12.29 (bất biến băm mở rộng) | `s03-09` | bảng thủ tục × (I1)–(I3) theo chứng minh |
| MĐ 12.30 (chi phí băm mở rộng) | `s03-10` | — |
| MĐ 12.33 (trộn đúng, chi phí, bộ nhớ) | `s04-05` | bảng: bất biến, khởi tạo, duy trì (hai trường hợp, lần so ④ của `s04-03`), kết thúc, phép so, bộ nhớ |
| MĐ 12.36 (kích thước, chi phí bitmap) | `s05-02` | — |
| MĐ 12.41 (trộn bằng cấu trúc heap) | `s07-09b` ▶ | dòng "Bất biến:" với vế duy trì |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Bộ sinh hình ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-12/`; mọi nhãn ≤ 5 âm tiết (nhãn dài hơn tính đủ âm tiết vào số đếm), chữ ≥ 16 px khi deck rộng 390 px, `role="img"`, `<title>`, `alt` nêu khẳng định và số then chốt. Hình chạy tay là chồng lớp `<tên>-run-0.svg` … `-run-k.svg` (mục 2); lớp k chỉ chứa phần thêm ở fragment k. Phần đổi tô bằng viền đậm kèm nhãn chữ, không viền đỏ (NT32: bốn màu `term-a` … `term-d` giữ cho bốn đại lượng).

| Tệp | Trang | Trạng thái | Nội dung |
|---|---|---|---|
| `takes-lookup-lanes-slide.svg` | `s01-04b` | sửa | bốn làn cùng tỉ lệ ms mỗi truy vấn: "quét" 44 (400 khối, 1 định vị), "tìm nhị phân" 36,9 (9 khối), "B+-Tree, đệm rỗng" 20,5 (5 khối), "B+-Tree, đệm 3 mức" 8,2 (2 khối); vạch nét đứt "10 ms"; chỉ làn cuối trái vạch, viền đậm |
| `instructor-blocks-search-slide.svg` | `s01-07` | sửa nhẹ | bốn khối có mã từng khối, đường quét và đường tìm nhị phân 1–3; thêm dấu "định vị" (1 so với 3) và nhãn "4 khối · 12 bản ghi" |
| `instructor-time-bars-slide.svg` | `s01-08` | sửa | hai thanh 4,4 ms và 12,3 ms, mỗi thanh hai đoạn: định vị (`term-b`, 4 và 12 ms), truyền (`term-a`, 0,4 và 0,3 ms), nhãn chữ "định vị", "truyền" |
| `instructor-ids-blocks-slide.svg` | `s01-09` | mới (bố cục của `instructor-blocks-search-slide.svg`) | 12 ô số 1–12 chia 4 khối, tên giảng viên dưới ô; hàng "Finance" tô ô 2, 9; hàng "80 000" tô ô 9, 12; ô 9 viền đậm; nhãn "riêng Finance: khối 1, 3", "giao trước: khối 3" |
| `io-seq-random-slide.svg` | `s02-01` | giữ | 44 ms và 1 640 ms cùng tỉ lệ |
| `binary-search-run-0..3.svg` | `s02-03` ▶ | mới (từ `binary-search-rules-slide.svg`) | bốn khối 1–4 với ngoặc $[lo,hi]$; lớp 1–3: khối giữa 2, 3, 4 viền đậm, `Kmin`, `Kmax` dưới khối, nhãn phép so "v > Kmax", ngoặc mới $[3,4]$, $[4,4]$, "thấy 76766"; khối bị bỏ tô xám, nhãn "không chứa v"; hình thay bảng vết |
| `multilevel-index-slide.svg` | `s02-04` | sửa nhãn | ba tầng, ngoặc "3 mức · 12,3 ms"; tầng đáy "chỉ mục dày", "10 000 khối", nhãn "nhị phân: 14 khối"; khung phóng chỉ mục thưa 4 mục, mục (45565, 3) tô, nhãn "khóa ≤ v lớn nhất"; tìm 58583 |
| `multilevel-overflow-slide.svg` | `s02-05` | sửa nhãn | khối tràn chứa 32222, con trỏ từ bản ghi 22222; đường nét đứt "TÌM-NHỊ-PHÂN-KHỐI: không có" dừng ở khối 2; đường nét liền "theo con trỏ: +1 khối"; bỏ "không thấy" và "12.6" |
| `bplus-instructor-slide.svg` | `s02-06` | sửa | cây VD 12.9, $n=4$, nhãn "lá nối nhau", "chọn 1 con", "đầy từ nửa", "mức 3", "thực tế n ≈ 100"; khung phóng ba khoảng của [Einstein \| Gold]; bỏ đường tìm Katz |
| `bplus-search-run-0..7.svg` | `s02-09` ▶ | mới (từ `bplus-find-range-slide.svg`) | lớp 0: cây VD 12.9; lớp 1–3: đường Katz nét liền, số ①②③; lớp 4–7: đường El Said nét đứt, chữ a–d, bốn tên khớp tô nền, Mozart gạch "dừng" |
| `bplus-lamport-run-0..6.svg` | `s02-12` ▶ | mới (từ `bplus-before-lamport-slide.svg`, `bplus-insert-lamport-slide.svg`) | hai ô: cây 60 %, ô trạng thái 40 %; lớp 0: cây sau Adams (VD 12.12), phần đổi do Adams tô nền nhạt, nhãn "Adams: tách lá", "cha: 4 con"; mỗi lớp thêm một hàng trạng thái ở ô phải (lá tạm 4 khóa; hai lá, "chép Kim"; cha tạm 5 con; hai nút trong, "chuyển Gold"); lớp 6: cây hai mức nhỏ sau Lamport, gốc [Gold \| Mozart], "3 con: dừng" |
| `bplus-min-trees-slide.svg` | `s02-15` | sửa nhãn | ba cây ít khóa nhất $h_i=2,3,4$: 4, 8, 16 khóa; ngoặc theo mức "(1)", "(2)", "(3)" khớp chú giải gốc, nút trong, lá |
| `static-hash-run-0..4.svg` | `s03-02` ▶ | mới (từ `static-hash-id-slide.svg`) | lớp 0: tám thùng rỗng; lớp 1: mười hai mã ở thùng của chúng, tổng chữ số dưới mỗi mã, thùng 4 rỗng và thùng 5 đầy nhãn "lệch"; lớp 2: thùng tràn [58583, 98345]; lớp 3: "22222: 1 khối"; lớp 4: "98345: 2 khối" |
| `extendable-hash-step1-slide.svg` | `s03-03` | sửa | ba trạng thái $g=0$ → Mozart tới, thùng đầy → $g=1$; tên bước chữ xám "thùng đầy", "thêm 1 bit"; dải bảy khoa với bốn bit đầu; nhãn góc "khóa: dept_name", "thùng: 2 bản ghi" |
| `extendable-hash-depths-run-0..1.svg` | `s03-04` ▶ | sửa (từ `extendable-hash-depths-slide.svg`) | lớp 0: $g=2$ sau nhân đôi khi chèn Einstein; [Mozart] và [Srinivasan, Wu] mỗi thùng "$g_j=1$", "tiền tố 0"/"tiền tố 1", "2 mục"; dải bit; lớp 1: TRA-BẢNG(Wu), "10" của Finance 1010 tô, mục 10 viền đậm, nhãn "π = 10" |
| `extendable-run-a-0..6.svg` | `s03-06` ▶ | mới (từ `extendable-hash-einstein-slide.svg`, `extendable-hash-step3-slide.svg`) | bốn hàng trạng thái A ($g=1$), B (Einstein, $g=2$), C (El Said), D (Gold, $g=3$), nhãn thủ tục đầu hàng; thùng đầy viền đậm "đầy"; mũi tên đổi đích gạch ngang; $g$, $g_j$ màu `term-c`, `term-d` kèm chữ; bit đang xét đóng khung |
| `extendable-run-b-0..4.svg` | `s03-07` ▶ | mới (từ `extendable-hash-step3-slide.svg`, `-step4-`, `-final-`) | lớp 0: trạng thái sau Gold, Katz chờ; lớp 1: đường 111, "đầy" (không lộ $g_j<g$); lớp 2: tách theo bit 3, "$g_j=3$"; lớp 3: Katz vào 111; lớp 4: Califieri, Singh, Crick; Brandt tới 111, "cùng giá trị băm", thùng tràn [Brandt]; "8 mục, 5 thùng" |
| `merge-run-0..6.svg` | `s04-03` ▶ | mới (bố cục của `posting-merge-slide.svg`, dữ liệu VD 12.20) | hai hàng $L_1$ "Comp. Sci.", $L_2$ "lương ≥ 90 000, đã xếp", mũi tên $i$, $j$; hai dải kết quả $\cap$, $\setminus$ (không dải $\cup$: ghi chú không có vết $\cup$ cho hai danh sách này, ĐG6 bác); lớp 1–5: phép so ①–⑤ kèm tên nhánh, ô vừa vượt qua tô xám ("đã vượt qua"), số vào dải; lớp 6: "cả hai hết", "5 = 3 + 3 − 1" |
| `bitmap-grid-slide.svg` | `s05-01` | mới (từ hình ghi chú `bitmap-ops.svg`) | lưới 12 cột, đầu cột số và tên giảng viên; trái: "Finance {2, 9}", "= 80 000 {9, 12}", AND, ô 9 "Singh · khối 3"; phải, "theo khoảng lương": "< 80 000", "≥ 80 000", nhãn "mỗi cột một bit 1" |
| `bitmap-run-0..5.svg` | `s05-03` ▶ | mới (từ hình ghi chú `bitmap-ops.svg`) | lớp 0: mười hai cột có tên, hàng Comp. Sci., Physics, $\ge$80 000, $E$; nhãn "12 bit: 1 từ máy", "1 phép" cạnh mỗi hàng kết quả; lớp 1: HOẶC; lớp 2: VÀ, ba ô tô; lớp 3: bit 4 về 0 ở $E$, Physics, $\ge$80 000; lớp 4: hàng bù, ô 4 "đã xóa, bù thành 1"; lớp 5: VÀ $E$, 8 ô tô, nhãn "bỏ VÀ với E: 9" |
| `inverted-index-slide.svg` | `s05-04` | mới; sửa ở v5 (T1) | bốn thẻ tài liệu "1: data clean", "2: data base", "3: clean", "4: base"; nhãn "đọc ngược"; cột từ khóa data, clean, base, mũi tên tới $[1,2]$, $[1,3]$, $[2,4]$, "tăng dần"; hai thanh "bitmap: $10^6$ bit", "danh sách: 64 000 bit" |
| `kofq-count-run-0..4.svg` | `s05-06` ▶ | mới (từ `kofq-count-merge-slide.svg`) | lớp 0: ba danh sách, "q = 3, k = 2", "T = 6", hàng $D$ trống; mỗi định danh trong $D$ có chấm đếm; lớp 2: cung so sánh ①② với clean, ô 3 "phần còn lại"; lớp 3: cung ①②③ với base; lớp 4: ba ô hai chấm tô, "≥ 2" |
| `throughput-bars-slide.svg` | `s06-01` | vẽ lại | ô trái "ms mỗi truy vấn": năm thanh 44, 36,9, 20,5, 8,2, 4,1; vạch "10 ms: mục tiêu"; cặp "khối · định vị" 400 · 1, 9 · 9, 5 · 5, 2 · 2, 1 · 1; giả thiết "đọc liền", "tệp xếp", "đệm rỗng", "đệm ba mức", "chỉ điểm, băm đều"; dưới ô: "nhiều điều kiện", "bitmap: 2 khối · 313 AND"; ô phải "khoảng, không phân cụm": đường $(4+m)\cdot4{,}1$ có ngoặc "4 nút", "$m$ lần đọc rời", "4,1 ms"; vạch 44 "1 định vị + 400 khối"; điểm $m=6$ (41), $m=7$ (45,1); vùng "chỉ mục rẻ hơn", "quét rẻ hơn"; mũi tên "m = 2 000:", "109 nút +", "2 000 lần đọc rời", "≥ 8 646,9 ms" |
| `recit-bplus-a-strip.svg` (mới), `recit-bplus-31-slide.svg`, `recit-bplus-d-slide.svg`, `recit-hash-29-slide.svg` (sửa) | `s07-02`, `s07-02b`, `s07-03`, `s07-05b` | mới, sửa | dải ba cây "sau 7", "sau 17", "sau 29" theo lời giải 12.9(a); 31: "chép: 29 còn ở lá", "chuyển: 19 rời nút", chuỗi ①–⑤ TÌM-LÁ … TẠO-GỐC-MỚI; (b)–(d): lá mới [9, 10] tô, "chép 9", "8 < 9"; 29: mũi tên đứt 110, 111, "4 mục còn 2"; các trang này hiện dần (`data-handrun`) |
| `kofq-heap-run-0..5.svg` | `s07-09b` ▶ | mới; v5 thêm lớp (T1) | ba ô cố định "danh sách" (data $[1,2]$, clean $[1,3]$, base $[2,4]$, "k = 2"), "heap", "xuất" (nhóm, ngoặc "đếm 2" hay "đếm 1", "loại", "ra liền nhau"); lớp 5: "kết quả {1, 2}", "6 LẤY-ĐỈNH, 3 ĐẨY-VÀO" |

**Hình mới hay đổi ở v5** (T1–T14; nhãn ≤ 5 âm tiết, `role="img"`, `alt` nêu khẳng định):

| Tệp | Trang | Trạng thái | Nội dung |
|---|---|---|---|
| `block-contig-scattered.svg` | `s01-06` | mới (T10) | 10 khối liền, 1 lần định vị, 5 ms; 10 khối rời, 10 lần định vị, 41 ms |
| `instructor-blocks-search-slide.svg` | `s01-07` | tách lớp (T10) | ①②③ của đường tìm nhị phân, mỗi lớp một khối và phép so với khóa cuối khối |
| `takes-lookup-lanes-slide.svg` | `s01-04b` | tách lớp (T10) | bốn làn hiện dần cùng bốn dòng thời gian |
| `hash-problem-slide.svg` | `s03-00b` | mới (T2) | B+-Tree 5 khối, 20,5 ms; $v\to h(v)\to$ 1 thùng, 4,1 ms; vạch 10 ms |
| `hash-vs-tree-lanes-slide.svg` | `s03-02b` | chuyển từ `s03-00b` (T2) | ba làn 20,5; 8,2; 4,1 ms |
| `extendable-hash-step1-run-0..2.svg` | `s03-03` | tách lớp (T2) | ba khung $g=0$, thùng đầy, thêm 1 bit |
| `merge-path-grid.svg` | `s04-05` | mới (T4, T13) | lưới $i\times j$, đường đi 5 bước, "chạm mép: dừng" |
| `skew-binary-search.svg` | `s04-05b` | mới (T4) | $L_1$ 2 ô, $L_2$ 5 000, cung chia đôi, "13 lần so" |
| `bitmap-merge-breakeven.svg` | `s05-03b` | mới (T3) | TRỘN $2m-1$ cắt AND 313 tại $m=157$ |
| `kofq-count-run-0..4.svg` | `s05-06` | sửa (T1) | base $[2,4]$, lần trộn 2: ①②③ rồi chép 4; ô 3, 4 mờ "< 2: bỏ" |
| `choose-structure-tree.svg` | `s06-01a` | mới (T5) | cây CHỌN-CẤU-TRÚC bốn nhánh, ô "≥ quét?" |

Hình v41 không còn dùng (xóa khỏi `img/lec-12/` khi deck được nhận, sau khi `deck_lint` báo không trang nào liên kết): `binary-search-rules-slide.svg`, `scan-vs-binary-slide.svg`, `overflow-binary-search-slide.svg`, `bplus-find-range-slide.svg`, `bplus-insert-adams-slide.svg`, `bplus-insert-flow-slide.svg`, `bplus-before-lamport-slide.svg`, `bplus-insert-lamport-slide.svg`, `bplus-katz-after-insert-slide.svg`, `static-hash-id-slide.svg`, `extendable-hash-insert-flow-slide.svg`, `extendable-hash-einstein-slide.svg`, `extendable-hash-step3-slide.svg`, `extendable-hash-step4-slide.svg`, `extendable-hash-final-slide.svg`, `extendable-hash-depths-slide.svg` (thành chồng lớp), `extendable-hash-proof-slide.svg` (bảng `s03-09` thay), `posting-merge-slide.svg`, `kofq-count-merge-slide.svg`, `kofq-heap-slide.svg`, `structure-choice-slide.svg`, `recit-bplus-a-slide.svg` (dải `recit-bplus-a-strip.svg` thay; cây cuối ở `recit-bplus-31-slide.svg`). Hình `merge-invariant-slide.svg` của v1 không dựng (phần tô "đã vượt qua" lên `merge-run`). Hình của ghi chú (không đuôi `-slide`) giữ, vì ghi chú dùng; `chapter-structure.svg` không có bản trang chiếu (`s01-05`).

Mạch có hình (NT29): 1 (`s01-04b`, `s01-07`, `s01-08`, `s01-09`), 2 (8 trang: `s02-01`, `-03`, `-04`, `-05`, `-06`, `-09`, `-12`, `-15`), 3 (5: `s03-02`, `-03`, `-04`, `-06`, `-07`), 4 (`s04-03`), 5 (`s05-01`, `s05-03`, `s05-04`, `s05-06`), 6 (`s06-01`), 7 (5).

## 6. Từng trang

Mỗi trang ghi: mạch và vị trí trong trình tự NT-DSFA-14; mục đích; việc của sinh viên; đối tượng trung tâm; dữ kiện và ký hiệu kế thừa; kiến thức đầu vào; sản phẩm học tập và bằng chứng kiểm; mặt trang; hình; fragment (trang ▶); ghi chú diễn giả; quyết định (`giữ | sửa | gộp | tách | thêm | bỏ`) kèm trang nguồn v41 và lý do; số đếm dự kiến; `note-topic-id` và mục tiêu (NT34).

### Mạch 1 — Mở đầu (`#/1`, 12 trang, 20 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng bước 1–3 của NT-DSFA-14 cho hai bài toán: bài toán 1 (`s01-06`), ví dụ (`s01-07`, `s01-08`), ứng dụng có số (`s01-04b`, Tình huống 12.1, đặt giữa "Nội dung" và "Vấn đề trung tâm" theo NT-DSFA-13(b)); bài toán 2 kèm ví dụ (`s01-09`); bảng ứng dụng của cả hai (`s01-10`); Bài tập 12.1 (`s01-11`, bước 10, T10). Bản v5: `s01-07`, `s01-04b` hiện dần (mạch mở đầu được hiện dần, tác giả 2026-12-22). Tiêu chí miễn ở vòng rà (tác giả 2026-12-20, giữ cho mạch mở đầu đã nới): Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán; người rà chấm "Ý đồ", "Dẫn dắt", "Liên kết ví dụ–toán" trên các trang bài toán. Nguồn DSC của bài toán và ứng dụng chỉ ở ghi chú diễn giả.

Thứ tự: `s01-01`, `s01-02`, `s01-03`, `s01-04`, `s01-06`, `s01-07`, `s01-08`, `s01-04b`, `s01-09`, `s01-10`, `s01-11`, `s01-05`. Người dựng deck đặt trang theo thứ tự này, không theo mã: `s01-04b` đứng sau `s01-08`, `s01-05` đứng cuối mạch (mã giữ như v41 để đối chiếu).

#### `lec12-s01-01` — Bìa

- **Mục đích; việc của sinh viên:** nêu luận điểm của bài; đọc.
- **Mặt trang:** tiêu đề "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", "Bài 12"; luận điểm "Chỉ mục (index) cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng." (17 âm tiết ≤ 22, `THESIS22`); tên học phần, học kỳ, trường.
- **Hình:** không.
- **Bản v5:** luận điểm thay bằng "Chỉ mục (index) chỉ ra vài khối cần đọc, thay vì quét cả bảng trong 44 ms." (khoảng 19 âm tiết, một ý; T10) **chỉ khi** `THESIS22` sạch; không thì giữ luận điểm hiện có. Không đưa "10 ms" lên bìa (hai ý).
- **Ghi chú diễn giả:** hai bài toán của bài (tìm theo khóa; chọn theo nhiều điều kiện) và bốn đối tượng (mô hình chi phí, B+-Tree và chỉ mục băm, phép trộn, chỉ mục bitmap và chỉ mục đảo), theo đoạn mở đầu của ghi chú.
- **Quyết định:** sửa (v41 `s01-01`): thêm "(index)" vì đây là lần đầu "chỉ mục" trên mặt trang (VP-DSFA-10).
- **Số đếm:** 16. **note-topic-id:** —. **Mục tiêu:** —.

#### `lec12-s01-02` — Tiên quyết và quy ước

- **Mục đích:** nhắc ba kiến thức dùng ngay: khối với $t_T$, $t_S$ (Bài 01), hàm băm, tìm nhị phân $\lfloor\log_2s\rfloor+1$ lần so (CTDL); ký hiệu $n_r$, $f_r$, $b_r$.
- **Việc của sinh viên:** đọc bảng nhắc lại, tính $10\,000/25=400$.
- **Mặt trang:** giữ v41: bảng `Kiến thức | Nhắc lại` ba hàng; "**Ký hiệu:** $n_r$ bản ghi, $f_r$ bản ghi một khối, $b_r$ khối."; khối hiển thị $\tA{t_T}=0{,}1$ ms, $\tB{t_S}=4$ ms; `takes`: $10\,000/25=400$; $s=8$: 4 lần so. Thêm "(block)" sau "Khối" trong ô đầu, "(transfer)", "(seek)" sau "truyền", "định vị" (VP-DSFA-10).
- **Hình:** không.
- **Ghi chú diễn giả:** cấu trúc heap và các phép VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO (Thuật toán 10.14) chỉ cần ở recitation, nên nhắc ở `s07-08`; bất biến vòng lặp (Mệnh đề 05.19) nhắc ở trang có dòng "Bất biến:" đầu tiên (`s02-03`).
- **Quyết định:** sửa nhẹ (v41 `s01-02`): ba chữ tiếng Anh lần đầu; nội dung giữ vì đủ cho mạch 1–5.
- **Số đếm:** khoảng 30; đo trên deck `270c7c2`: 38. **note-topic-id:** `lec-12-topic-01`, `-02`. **Mục tiêu:** 1.

#### `lec12-s01-03` — Mục tiêu học tập

- **Mặt trang:** năm dòng, mỗi dòng một động từ, ≤ 12 âm tiết (NT34), theo năm mục tiêu của ghi chú:
  1. "Tính thời gian quét, tìm nhị phân theo lần truyền, định vị" (12);
  2. "Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao" (12);
  3. "Chèn trên băm; chứng minh bất biến bảng địa chỉ thùng" (11);
  4. "Tính giao, hợp, hiệu bằng trộn, bitmap, danh sách đảo" (11);
  5. "Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng" (12).
- **Hình:** không.
- **Ghi chú diễn giả:** mỗi mục tiêu gắn mạch và bài tập theo mục 7; mục tiêu 3 gồm băm tĩnh và băm mở rộng, mục tiêu 4 kèm chi phí của mỗi cách.
- **Quyết định:** sửa (v41 `s01-03`; vòng 1 K7): dòng 3 thêm "bảng địa chỉ thùng", dòng 4 thêm "danh sách đảo", theo mục tiêu 3, 4 của ghi chú.
- **Số đếm:** trước 58, sau 58 ≤ 60; đo trên deck `270c7c2`: 57. **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả năm.

#### `lec12-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`: "Mở đầu"; "Tìm bản ghi theo khóa trên đĩa và B+-Tree"; "Băm tĩnh và băm mở rộng"; "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp"; "Chỉ mục bitmap và chỉ mục đảo"; "Tổng kết"; "Bài tập trên lớp". "**Đọc trước:** Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7, §14.1–14.3, §14.5, §15.3, §24.3, §24.5."
- **Hình:** không.
- **Quyết định:** sửa (v41 `s01-04`): tên mạch mới (NT-DSFA-14, VP-DSFA-10: "Chỉ mục bitmap" thay "Bitmap Index"); thêm §15.3 (phép chọn hội) và §24.3 (bitmap) vào "Đọc trước".
- **Số đếm:** khoảng 50 ≤ 60; đo trên deck `270c7c2`: 59. **note-topic-id:** —. **Mục tiêu:** —.

#### `lec12-s01-06` — Bài toán: tìm bản ghi theo khóa trên đĩa

- **Mạch / bước:** mạch 1, bước 1 của bài toán 1.
- **Mục đích:** phát biểu bài toán 1 với đầu vào, đầu ra và mô hình chi phí; đặt công thức dùng cho cả bài, kèm dòng thay số và cách đọc (NT31).
- **Việc của sinh viên:** gọi tên hai số hạng; kiểm ba dòng thay số 44, 5 và 41 ms.
- **Đối tượng trung tâm:** thời gian I/O $\tA{b\,t_T}+\tB{S\,t_S}$.
- **Dữ kiện, ký hiệu kế thừa:** $t_T$, $t_S$, $b_r$, `takes` 400 khối từ `s01-02`.
- **Kiến thức đầu vào:** Định nghĩa 01.4, Nhận xét 01.6.
- **Sản phẩm; bằng chứng:** ở `s01-08`, viết đúng $b$, $S$ của hai cách tìm.
- **Mặt trang:**
  - "**Đầu vào:** $b_r$ khối, nhận thêm bản ghi; $A=v$ hay $lb\le A\le ub$. **Đầu ra:** bản ghi thỏa."
  - "**Mô hình:**" rồi dòng hiển thị $$\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$$
  - chú giải `.formula-legend`: "(1) truyền $b\le b_r$ khối · (2) định vị $S$ lần"
  - dòng hiển thị thay số (§1.2, VD 12.3, câu tự kiểm tra 1 của §1): $$\begin{aligned}\texttt{takes},\ b=400,\ S=1&:\ 400\cdot\tA{0{,}1}+1\cdot\tB{4}=44\ \text{ms}\\ b=10,\ S=1&:\ 10\cdot\tA{0{,}1}+\tB{4}=5\ \text{ms}\\ b=10,\ S=10&:\ 10\,(\tA{0{,}1}+\tB{4})=41\ \text{ms}\end{aligned}$$
  - "**Trực quan.** Khối liền chung một lần định vị, bằng 40 lần truyền."
- **Hình:** `block-contig-scattered.svg` (mới, v5, T10): hai làn cùng tỉ lệ: 10 khối liền, 1 lần định vị, nhãn "5 ms"; 10 khối rời, 10 lần định vị, nhãn "41 ms"; định vị màu lam, lát truyền màu cam. Hình thay dòng "Trực quan." (NT30).
- **Bản v5:** dòng "**Trực quan.** Khối liền chung một lần định vị, bằng 40 lần truyền." bỏ khỏi mặt trang; hình `block-contig-scattered` mang ý này (T10). Mật độ 39 thành khoảng 25.
- **Ghi chú diễn giả:** điều kiện $A=v$ là truy vấn điểm, $lb\le A\le ub$ là truy vấn khoảng (tên và tiếng Anh lên mặt trang ở `s01-07` và `s02-09`), ví dụ khoảng El Said ≤ tên ≤ Kim (VD 12.11); kết quả là phép chọn (selection). Đọc $b$ khối liền nhau tốn một lần định vị, $b$ khối rải rác tốn $b$ lần (câu cuối Đ 12.3). $t_S$ gồm dịch đầu đọc và độ trễ quay; mô hình bỏ qua thời gian tính toán. Nguồn: ghi chú §1.2–§1.3, Đ 12.3, VD 12.3; DSC §15.2, tr. 692.
- **Quyết định:** thêm (kế hoạch `s01-06`, công thức từ v41 `s02-03`); vòng 1 M1-1, K10; vòng 2 M1-3, M1-6, M1-10: vế "nhận thêm bản ghi" của §1.3 (đầu vào của bài toán có phép chèn, nên mạch 2 phải giữ cây khi chèn); ba dòng thay số gộp trong một khối `aligned` (không đếm); chú giải $b\le b_r$; ví dụ khoảng ở ghi chú diễn giả vì trang chạm trần; "Mô hình:" và "Trực quan." gộp ý "khối liền chung một lần định vị".
- **Số đếm (theo `deck_lint.py`: mọi token có chữ hay số, cộng 1 mỗi `$…$`):** trước khoảng 54 (ước v2 thấp), sau khoảng 40 (trần 40; đếm lại v3, "tệp" bỏ); đo trên deck `270c7c2`: 39. **note-topic-id:** `lec-12-topic-03`, `-04`. **Mục tiêu:** 1.

#### `lec12-s01-07` — Ví dụ: tìm mã 76766, câu hỏi

- **Mạch / bước:** mạch 1, bước 2 của bài toán 1; câu hỏi của mạch (NT33).
- **Mục đích:** cho sinh viên dự đoán trước khi tính; lộ hiểu nhầm "ít khối hơn thì nhanh hơn".
- **Việc của sinh viên:** chọn một phương án.
- **Đối tượng trung tâm:** bốn khối của bảng giảng viên (VD 12.2, 12.4).
- **Kiến thức đầu vào:** `s01-06`; tìm nhị phân (CTDL).
- **Sản phẩm; bằng chứng:** câu trả lời có lý do, kiểm ở `s01-08`.
- **Mặt trang:**
  - "**Câu hỏi:** truy vấn điểm (point query) $\texttt{ID}=76766$: cách nào đọc xong trước?" ba phương án: "tìm nhị phân (binary search)", "quét tuyến tính (linear search)", "như nhau".
- **Hình:** `instructor-blocks-search-slide.svg` (giữ; đã đọc nhãn): bốn khối nằm ngang, mỗi khối ghi ba mã: khối 1 [10101, 12121, 15151], khối 2 [22222, 32343, 33456], khối 3 [45565, 58583, 76543], khối 4 [76766, 83821, 98345]; tiêu đề hình "Tìm ID = 76766", nhãn "xếp theo mã" và "4 khối · 12 bản ghi"; đường "quét" đi qua khối 1 tới khối 4 và đường "tìm nhị phân" đánh số 1, 2, 3 ở khối 2, 3, 4 (đã có trong SVG). Sửa nhẹ: thêm dấu "định vị" ở đầu đường quét và ở mỗi bước 1, 2, 3 của đường tìm nhị phân, để đếm được 1 so với 3 lần định vị. Không có số ms trên hình (lời giải ở `s01-08`).
- **Bản v5:** hiện dần ①②③ của đường tìm nhị phân trên hình (mạch mở đầu được hiện dần, tác giả 2026-12-22, T10): mỗi bước một lớp, ghi khối đọc và phép so $76766$ với khóa cuối khối (F12): ① khối 2, $76766>33456$; ② khối 3, $76766>76543$; ③ khối 4, có. Không `data-handrun`. **Fragment** (3 lượt): ①; ②; ③.
- **Ghi chú diễn giả:** phương án sai và hiểu nhầm: "tìm nhị phân" (chỉ đếm khối), "như nhau" (coi $t_S$ cùng cỡ $t_T$). Nguồn: ghi chú VD 12.4; DSC Hình 14.1, tr. 625.
- **Quyết định:** sửa (v41 `s02-04`): thêm "Truy vấn điểm (point query)"; vòng 2 M1-4: mô tả hình liệt kê mã từng khối và các dấu định vị; SVG thêm dấu "định vị" (2 âm tiết); câu "Bảng giảng viên: 12 bản ghi trên 4 khối, xếp theo `ID`" thành nhãn hình, truy vấn điểm vào câu hỏi.
- **Số đếm:** trước khoảng 36 (đếm lại theo deck_lint), sau khoảng 26 (trần 30); đo trên deck `270c7c2`: 25. **note-topic-id:** `lec-12-topic-02`, `-04`. **Mục tiêu:** 1.

#### `lec12-s01-08` — Ví dụ: tìm mã 76766, lời giải

- **Mạch / bước:** mạch 1, bước 2; lời giải câu hỏi của mạch.
- **Mục đích:** tách thời gian thành lần định vị và lần truyền.
- **Việc của sinh viên:** điền $b$, $S$ cho hai cách và so.
- **Đối tượng trung tâm:** hai thanh 4,4 ms và 12,3 ms, mỗi thanh hai phần.
- **Sản phẩm; bằng chứng:** hai dòng thay số đúng; giải thích được "mỗi khối một lần định vị".
- **Mặt trang:**
  - "**Lời giải:** quét xong trước."
  - "Tìm nhị phân phải so xong mới biết khối kế: 3 khối, 3 lần định vị."
  - "Quét: $b=4$, $S=1$; tìm nhị phân: $b=S=3$."
  - $$3=\lfloor\log_24\rfloor+1;\qquad\tA{0{,}4}+\tB{4}=4{,}4\ \text{ms}\ <\ 12{,}3\ \text{ms}=\tA{0{,}3}+\tB{12}$$
- **Hình:** `instructor-time-bars-slide.svg`, sửa: hai thanh ngang cùng tỉ lệ, "quét" 4,4 ms và "tìm nhị phân" 12,3 ms; mỗi thanh chia hai đoạn, định vị màu `term-b` (4 và 12 ms), truyền màu `term-a` (0,4 và 0,3 ms), nhãn chữ "định vị", "truyền" trên đoạn (NT32, không chỉ màu).
- **Ghi chú diễn giả:** bảng vết ba vòng ($lo$, $hi$, $mid$) ở trang chạy tay `s02-03`, sau listing. Nguồn: ghi chú VD 12.4.
- **Quyết định:** sửa (v41 `s02-05`): bỏ bảng vết (sang `s02-03`); vòng 1 G4: hình tách màu; vòng 2 M1-9: số vòng $3=\lfloor\log_24\rfloor+1$ trong dòng hiển thị; câu lý do rút gọn.
- **Số đếm:** trước khoảng 31 (đếm lại), sau khoảng 30 (trần 30); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-04`. **Mục tiêu:** 1.

#### `lec12-s01-04b` — Tình huống: hệ đăng ký môn học

- **Mạch / bước:** mạch 1, bước 3 (ứng dụng có số) của bài toán 1; trang tình huống của NT-DSFA-13(b). Trang đứng sau `s01-08` (thứ tự ở đầu mạch).
- **Mục đích:** đặt mục tiêu 10 ms mỗi truy vấn trên một hệ thật; cho thấy quét, tìm nhị phân và B+-Tree với bộ đệm rỗng không đạt, B+-Tree giữ ba mức trên trong bộ đệm thì đạt.
- **Việc của sinh viên:** tính $1\,000/100$ và so bốn làn với vạch 10 ms.
- **Đối tượng trung tâm:** bốn làn 44; 36,9; 20,5; 8,2 ms mỗi truy vấn trên `takes`.
- **Mặt trang:**
  - "`takes`: 400 khối liền nhau, 100 truy vấn theo khóa chính mỗi giây."
  - "**Bộ đệm** (buffer): bộ nhớ giữ các khối vừa đọc."
  - $$\begin{aligned}1\,000/100&=10\ \text{ms}\\ 400\cdot\tA{0{,}1}+\tB{4}&=44\ \text{ms}\\ (\lfloor\log_2400\rfloor+1)(\tA{0{,}1}+\tB{4})=9\cdot4{,}1&=36{,}9\ \text{ms}\\ 5\,(\tA{0{,}1}+\tB{4})&=20{,}5\ \text{ms}\\ 2\,(\tA{0{,}1}+\tB{4})&=8{,}2\ \text{ms}\end{aligned}$$
- **Hình:** `takes-lookup-lanes-slide.svg`, sửa: bốn làn ngang cùng tỉ lệ ms mỗi truy vấn, mỗi làn một nhãn ≤ 5 âm tiết và số: "quét" 44 ms (400 khối, 1 định vị), "tìm nhị phân" 36,9 ms (9 khối), "B+-Tree, đệm rỗng" 20,5 ms (5 khối), "B+-Tree, đệm 3 mức" 8,2 ms (2 khối); vạch dọc nét đứt "10 ms"; chỉ làn cuối nằm trái vạch, viền đậm. Thứ tự làn cùng thứ tự với khối `aligned`.
- **Bản v5:** khối `aligned` tách thành bốn dòng hiển thị riêng 44; 36,9; 20,5; 8,2 ms, hiện dần, mỗi dòng kèm ✓ hay ✗ so với 10 ms (✗, ✗, ✗, ✓), làn tương ứng của hình hiện cùng lượt (T10; mạch mở đầu được hiện dần). Dòng $1\,000/100=10$ ms hiện sẵn. **Fragment** (4 lượt): một dòng và một làn mỗi lượt. Không `data-handrun`.
- **Ghi chú diễn giả:** 100 truy vấn: 4 400 ms (quét), 3 690 ms (tìm nhị phân), 2 050 ms (B+-Tree, bộ đệm rỗng), 820 ms (ba mức trên trong bộ đệm), chỉ cái cuối vừa một giây (Tình huống 12.1). Cả bảng chỉ khoảng 1,6 MB; khi bộ đệm giữ được cả bảng, không truy vấn nào đọc đĩa (phần Giới hạn của tình huống). Bộ đệm theo NX 12.4; mọi phép đếm của chương giả sử bộ đệm rỗng, trừ khi ghi rõ. Nguồn: ghi chú Tình huống 12.1, NX 12.4, VD 12.6; DSC §14.3, tr. 634.
- **Quyết định:** giữ vị trí (NT-DSFA-13(b)); vòng 1 M1-2(a), M1-3, M1-4, K17; vòng 2 M1-1, M1-2: thêm làn 20,5 ms (Tình huống 12.1) để so B+-Tree có và không bộ đệm; nguồn của số 9 trong dòng hiển thị; định nghĩa bộ đệm theo NX 12.4. Mốc "tối đa 2 khối rời" không dùng (ĐG3 bị bác).
- **Số đếm:** trước khoảng 36 (ước v2 29 thấp), sau khoảng 22 (trang có hình, trần 30; nhãn làn ≤ 5 âm tiết); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-22`. **Mục tiêu:** 1, 5.

#### `lec12-s01-09` — Bài toán: chọn bản ghi theo nhiều điều kiện

- **Mạch / bước:** mạch 1, bước 1 và 2 của bài toán 2.
- **Mục đích:** phát biểu bài toán 2 và cho một ví dụ giao hai tập trên định danh 1–12.
- **Việc của sinh viên:** đọc hai tập trên hình, giao chúng, nói khối cần đọc.
- **Đối tượng trung tâm:** $\{2,9\}\cap\{9,12\}=\{9\}$ (VD 12.5) trên 12 ô, 4 khối.
- **Dữ kiện kế thừa:** bảng giảng viên, bốn khối của `s01-07`.
- **Sản phẩm; bằng chứng:** chỉ ra khối 3; viết được tập Comp. Sci. $\{1,7,11\}$ (câu hỏi tự kiểm tra §1, ghi chú diễn giả).
- **Mặt trang:**
  - "**Đầu vào:** điều kiện nối bằng và, hoặc, không; mỗi điều kiện một chỉ mục, trả tập định danh (identifier)."
  - "**Đầu ra:** định danh thỏa; **mô hình:** đếm khối đọc."
  - $$\underbrace{\{2,9\}}_{\text{Finance}}\cap\underbrace{\{9,12\}}_{80\,000}=\{9\}$$
- **Hình:** `instructor-ids-blocks-slide.svg` (mới, cùng bố cục bốn khối của `instructor-blocks-search-slide.svg`): 12 ô đánh số 1–12 chia 4 khối ba ô, tên giảng viên dưới mỗi ô (1 Srinivasan, 2 Wu, 3 Mozart, 4 Einstein, 5 El Said, 6 Gold, 7 Katz, 8 Califieri, 9 Singh, 10 Crick, 11 Brandt, 12 Kim); hàng "Finance" tô ô 2, 9; hàng "80 000" tô ô 9, 12; ô 9 viền đậm. Hai nhãn bên phải: "riêng Finance: khối 1, 3" và "giao trước: khối 3".
- **Ghi chú diễn giả:** định danh là số thứ tự bản ghi $1,\ldots,n_r$, hay con trỏ bản ghi; điều kiện và, hoặc, không gọi là hội, tuyển, phủ định; tài nguyên còn gồm số phép so sánh hay phép toán trên từ máy (mạch 4, 5 đếm chúng); với kho văn bản, định danh là số hiệu tài liệu, mỗi từ khóa một tập, và truy vấn "ít nhất $k$ trong $q$ từ khóa" (`s01-10`). Nguồn: ghi chú §1.4, VD 12.5; DSC §14.6.1, tr. 662.
- **Quyết định:** thêm (kế hoạch `s01-09`); vòng 1 G9, M1-5; vòng 2 M1-5: nguồn của mỗi tập (một chỉ mục mỗi điều kiện) trên mặt trang; tên dưới ô; hai nhãn số khối cho thấy giao trước thì đọc ít khối hơn; bỏ "phép so sánh" ở "Mô hình:" để bù; v3: câu đầu vào rút gọn.
- **Số đếm:** trước khoảng 32 (đếm lại theo deck_lint), sau khoảng 30 (trang có hình, trần 30; nhãn ≤ 5 âm tiết); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-05`. **Mục tiêu:** 4.

#### `lec12-s01-10` — Ứng dụng trong hệ cơ sở dữ liệu và máy tìm kiếm

- **Mạch / bước:** mạch 1, bước 3 của cả hai bài toán.
- **Mục đích:** nêu vai trò của từng cấu trúc trong hệ thật (NT-DSFA-14 bước 3), mỗi hàng có nguồn.
- **Việc của sinh viên:** ghép mỗi hệ với cấu trúc và vai trò.
- **Đối tượng trung tâm:** bảng so sánh `Hệ thống | Cấu trúc | Vai trò` (loại "bảng so sánh" của NT17, trần 60; mỗi ô ≤ 6 từ).
- **Mặt trang:**

  | Hệ thống | Cấu trúc | Vai trò |
  |---|---|---|
  | hệ cơ sở dữ liệu (ô gộp bốn hàng) | B+-Tree | thông dụng nhất |
  | | B+-Tree khóa chính | kiểm trùng khóa khi chèn |
  | | băm | ít dùng trên đĩa |
  | | trộn con trỏ | chỉ đọc phần giao |
  | phân tích dữ liệu | chỉ mục bitmap | đếm bản ghi thỏa |
  | máy tìm kiếm | chỉ mục đảo, trộn | VÀ, HOẶC; ít nhất $k$ trong $q$ |

- **Hình:** không (bảng).
- **Ghi chú diễn giả (nguồn từng hàng):** B+-Tree dùng rộng rãi nhất trong các cấu trúc giữ hiệu quả khi chèn, xóa (DSC §14.3, tr. 634); khai báo khóa chính thì phần lớn hệ tự tạo chỉ mục để kiểm trùng khóa khi chèn (§14.7, tr. 665); phần lớn hệ không dùng chỉ mục băm cho dữ liệu trên đĩa, chủ yếu vì truy vấn khoảng, băm dùng cho chỉ mục trong bộ nhớ (§24.5, tr. 1203; ghi chú §1.3); phép chọn hội lấy tập con trỏ từ chỉ mục của từng điều kiện, giao rồi chỉ đọc bản ghi của phần giao (§15.3.3, tr. 700); chỉ mục bitmap đếm bản ghi thỏa bằng giao hàng bit rồi đếm bit 1 (§24.3, tr. 1184); máy tìm kiếm giữ danh sách tài liệu cho mỗi từ khóa, trả tài liệu chứa ít nhất $k$ trong $q$ từ khóa rồi xếp hạng (§31.5, tr. 31-13–31-14; Note 15.1, tr. 721).
- **Quyết định:** thêm (kế hoạch `s01-10`); vòng 1 M1-8, K4; vòng 2 M1-7: hàng khóa chính tách riêng ("kiểm trùng khóa mỗi lần chèn"), ô băm "trên đĩa ít dùng vì khoảng", ô máy tìm kiếm có "ít nhất"; cột "Mạch" bị bác (chỉ đường); v3: ô "hệ cơ sở dữ liệu" gộp bốn hàng (`rowspan`), ô vai trò rút gọn, lý do (giữ khi chèn, vì truy vấn khoảng, hội điều kiện) ở ghi chú diễn giả.
- **Số đếm:** trước khoảng 85 (đếm lại theo deck_lint: chữ trong bảng có tính), sau khoảng 58 (bảng so sánh, trần 60; ngoại lệ `SYLL40` ở mục 11); đo trên deck `270c7c2`: 40. **note-topic-id:** `lec-12-topic-04`, `-05`. **Mục tiêu:** 5.

#### `lec12-s01-11` — Bài tập: tệp lớn trên các khối liên tiếp

- **Mạch / bước:** mạch 1, bước 10 cho mô hình chi phí của bài toán 1 (T10); đứng sau bảng ứng dụng `s01-10`, trước "Vấn đề trung tâm" `s01-05`.
- **Mục đích:** bài tập cuối mạch cho mục tiêu 1: vì sao khối liền rẻ (một lần định vị) mà khó giữ khi tệp lớn lên.
- **Việc của sinh viên:** trả lời (a), (b) dựa trên hai số 44 ms và 1 640 ms.
- **Đối tượng trung tâm:** đề Bài tập 12.1 và dòng nhắc lại hai chi phí.
- **Dữ kiện kế thừa:** `s01-06` (mô hình $b\,t_T+S\,t_S$), `s01-04b` (44 ms).
- **Mặt trang:**
  - "**Nhắc lại:**" rồi dòng hiển thị $$b=400\colon\quad S=1\colon\ 400\cdot\tA{0{,}1}+\tB{4}=44\ \text{ms};\qquad S=400\colon\ 400\,(\tA{0{,}1}+\tB{4})=1\,640\ \text{ms}$$
  - "**Câu hỏi (Bài tập 12.1):** lưu mọi khối của một tệp lớn trên các khối đĩa liên tiếp làm số lần định vị khi đọc tuần tự tệp đó nhỏ nhất. (a) Giải thích vì sao cách lưu này không thực tế. (b) Nêu cách hệ điều hành làm thay để giảm số lần định vị khi đọc tuần tự."
  - "**Gợi ý:** xét điều xảy ra khi tệp lớn lên sau khi đã được cấp chỗ, trên một đĩa đã chứa nhiều tệp khác."
- **Hình:** không (trang đề bài).
- **Ghi chú diễn giả:** đề theo ghi chú Bài tập 12.1 (DSC Chương 12, Practice Exercises, bài 12.7, tr. 583). Hai số của dòng nhắc lại: đọc tuần tự 400 khối liền một lần định vị, 44 ms; định vị riêng từng khối, 1 640 ms, chậm khoảng 37 lần (VD 12.3). Lời giải ở `exercises.md`. Nguồn: ghi chú §1.2 (VD 12.3), Bài tập 12.1.
- **Quyết định:** thêm (v5, T10; tác giả 2026-12-22): mạch mở đầu có bài tập cuối mạch như các mạch khác (NT-DSFA-14 bước 10); đề và gợi ý chép nguyên văn ghi chú (đề sách, BT-DSFA). Trang này dùng một trong năm trang thêm của trần 75.
- **Số đếm:** dự kiến khoảng 50 (trang "Bài tập …" không có "Lời giải:", trần 60). **note-topic-id:** `lec-12-topic-03`. **Mục tiêu:** 1.

#### `lec12-s01-05` — Vấn đề trung tâm

- **Mục đích:** nêu câu hỏi trung tâm của ghi chú với dữ liệu, đầu ra, tài nguyên (NT11).
- **Việc của sinh viên:** đọc câu hỏi; giữ nó qua các mạch.
- **Mặt trang:** một hộp, hai câu, mỗi câu ≤ 20 từ: "**Câu hỏi:** bảng 400 khối nhận 100 truy vấn mỗi giây, tức 10 ms mỗi truy vấn. Cấu trúc nào chỉ ra khối cần đọc cho một khóa, khoảng hay nhiều điều kiện?"
- **Hình:** không. Bản trang chiếu của `chapter-structure.svg` (vòng 1 G1) đã thử trên giấy: hộp hai câu đếm 30, cộng nhãn hình thì vượt trần 30 của trang có hình; câu hỏi là phần NT11 bắt buộc, nên bỏ hình.
- **Ghi chú diễn giả (câu trả lời theo mạch, chỉ ở đây):** mạch 2: B+-Tree đọc $h_i+1=5$ khối, 20,5 ms, 8,2 ms khi ba mức trên ở bộ đệm; mạch 3: băm đọc 1 thùng khi không tràn, nhưng đọc mọi thùng cho truy vấn khoảng; mạch 4: trộn hai tập định danh rồi chỉ đọc khối của phần giao; mạch 5: bitmap thay trộn bằng 313 phép AND trên `takes`, chỉ mục đảo cho từ khóa; mạch 6: chọn theo loại truy vấn và giả thiết. Nguồn: đoạn mở đầu của ghi chú.
- **Quyết định:** sửa (v41 `s01-05`); vòng 1 M1-9, K11: tách thành hai câu ≤ 20 từ, thêm "10 ms mỗi truy vấn" (Tình huống 12.1).
- **Số đếm:** trước 31, sau khoảng 30 (trang chữ, trần 40; câu dài nhất 16 từ); đo trên deck `270c7c2`: 28. **note-topic-id:** đoạn mở đầu. **Mục tiêu:** 5.

### Mạch 2 — Tìm bản ghi theo khóa trên đĩa và B+-Tree (`#/2`, 20 trang, 33 phút)

Trình tự NT-DSFA-14 của bài toán 1: tính chất (bước 4) với hai cách cơ sở làm mốc: định vị đắt (`s02-01`); tệp xếp theo khóa, kèm listing QUÉT, TÌM-NHỊ-PHÂN-KHỐI và chạy tay (`s02-02`, `s02-03`); một khối chứa nhiều mục (`s02-04`); tệp thay đổi (`s02-05`). Thuật toán chính B+-Tree: ý tưởng (`s02-06`, `s02-07`), mã giả và chạy tay (`s02-08` … `s02-12`), cài đặt (`s02-13`), đánh giá theo thứ tự của ghi chú: tính đúng của phép chèn (`s02-14`), ý tưởng chứng minh cận chiều cao (`s02-15`), chi phí truy vấn điểm và khoảng (`s02-16`, `s02-17`); cải tiến giữ nút trong trong bộ đệm, vòng rút gọn (`s02-17b`, bước 9); bài tập (`s02-18`). Ví dụ chính của mạch (NT23) là chèn Lamport (`s02-12`); hai trang chạy tay kia là bước 6 bắt buộc của NT-DSFA-14 cho listing của chúng (mục 12, chỗ lệch 1).

#### `lec12-s02-00` — 2. Tìm bản ghi theo khóa trên đĩa và B+-Tree (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." + "Tìm bản ghi theo khóa trên đĩa và B+-Tree"; dòng dẫn "B+-Tree dựng từ bốn tính chất của đĩa và tệp, nên mỗi khóa chỉ đọc vài khối." (18 ≤ 25, `LEAD25`); từ khóa "định vị · tệp xếp theo khóa · chỉ mục nhiều mức · B+-Tree · tách nút".
- **Hình:** không (trang tiêu đề mạch).
- **Ghi chú diễn giả (40–100 âm tiết):** kế thừa từ mạch 1: bài toán 1 và mô hình $b\,t_T+S\,t_S$, VD 12.4 (4,4 ms và 12,3 ms). Việc của mạch: rút bốn tính chất, dựng B+-Tree từ chúng, chứng minh nó đúng và tính chi phí. Đầu ra cho mạch 3: truy vấn điểm trên `takes` vẫn đọc 5 khối.
- **Quyết định:** sửa (v41 `s02-00` và `s03-00` gộp; mạch 2 cũ "Mô hình chi phí I/O và phép chọn" và mạch 3 cũ "Chỉ mục có thứ tự và B+-Tree" thành một mạch theo NT-DSFA-14); vòng 1 K12: dòng dẫn thành câu khẳng định. Tên khác tiêu đề trang nội dung đầu (NT12).
- **Số đếm:** 18 + 11. **note-topic-id:** `## 2`. **Mục tiêu:** 1, 2.

#### `lec12-s02-01` — Tính chất 1: một lần đọc rời bằng 41 lần truyền liền

- **Mạch / bước:** mạch 2, bước 4, tính chất 1 "định vị đắt".
- **Mục đích:** cho thấy chi phí do số lần định vị quyết định, không chỉ số khối.
- **Việc của sinh viên:** thay số vào công thức của `s01-06` cho 400 khối liền nhau và rải rác.
- **Đối tượng trung tâm:** hai thanh 44 ms và 1 640 ms.
- **Dữ kiện kế thừa:** $\tA{b\,t_T}+\tB{S\,t_S}$ (`s01-06`); `takes` 400 khối (`s01-04b`).
- **Sản phẩm; bằng chứng:** tính được tỉ số $1\,640/44\approx37$; nói được cách giải phải giảm số lần định vị.
- **Mặt trang:**
  - "Đọc 400 khối của `takes`:"
  - $$\begin{aligned}400\cdot\tA{0{,}1}+1\cdot\tB{4}&=44\ \text{ms}\\ 400\cdot\tA{0{,}1}+400\cdot\tB{4}&=1\,640\ \text{ms}\approx37\cdot44\end{aligned}$$
  - $$\tB{t_S}=40\,\tA{t_T};\qquad \tB{t_S}+\tA{t_T}=41\,\tA{t_T}=4{,}1\ \text{ms}$$
  - "Một lần đọc rời gồm một định vị và một truyền."
  - "**Kết luận:** cách giải phải giảm số lần định vị."
- **Hình:** `io-seq-random-slide.svg` (giữ): hai thanh ngang cùng tỉ lệ, "liền nhau" 44 ms (một đoạn định vị, 400 đoạn truyền liền), "rải rác" 1 640 ms (400 cặp định vị và truyền).
- **Ghi chú diễn giả:** một lần định vị bằng 40 lần truyền; một lần đọc rời bằng 41 lần truyền (ghi chú §2.1, tính chất "Định vị đắt"). $1\,640/44\approx37$ lần (VD 12.3); mọi phép đếm của bài giả sử bộ đệm rỗng (NX 12.4). Nguồn: ghi chú §1.2, §2.1; DSC §15.2, tr. 692.
- **Quyết định:** sửa (v41 `s02-03`); vòng 1 G15, K6; vòng 2 M2-9, W11: nhãn "Tính chất 1" ở tiêu đề (bước 4 nhìn thấy được); cả hai tỉ số 40 và 41 trong dòng hiển thị.
- **Số đếm:** trước khoảng 26, sau khoảng 21 (trang có hình, trần 30); đo trên deck `270c7c2`: 26. **note-topic-id:** `lec-12-topic-03`, `-06`. **Mục tiêu:** 1.

#### `lec12-s02-02` — Tính chất 2: tệp xếp theo khóa; quét và tìm nhị phân

- **Mạch / bước:** mạch 2, bước 4 (tính chất "tệp xếp theo khóa") và bước 6 cho hai cách cơ sở (vòng rút gọn: ý tưởng, mã giả, chi phí; chạy tay và chi phí tìm nhị phân ở `s02-03`).
- **Mục đích:** viết đủ bước hai cách cơ sở, để B+-Tree có mốc so sánh.
- **Việc của sinh viên:** đọc listing; chỉ ra dòng dùng tính chất "tệp xếp theo khóa".
- **Đối tượng trung tâm:** hai listing.
- **Kiến thức đầu vào:** tìm nhị phân trên mảng (CTDL); `s01-08`.
- **Sản phẩm; bằng chứng:** sinh viên chạy được TÌM-NHỊ-PHÂN-KHỐI ở `s02-03`.
- **Mặt trang:**
  - dòng dẫn: "Một lần so loại cả một phía." (tên tính chất ở tiêu đề)
  - "**Đầu vào:** $b_r$ khối; điều kiện $\varphi$ hay khóa $v$." "**Đầu ra:** bản ghi thỏa."
  - hai cột `<pre>` (listing như v1: QUÉT 7 dòng, TÌM-NHỊ-PHÂN-KHỐI 11 dòng, nhãn bước *đọc khối giữa*, *so với khoảng khóa*, *thu hẹp đoạn*):

```
QUÉT(φ)
  định vị khối 1
  với i ← 1..b_r:
    đọc khối i
    xuất bản ghi thỏa φ của khối
    nếu φ là A = v, A khóa chính,
        và đã xuất 1 bản ghi: dừng
```

```
TÌM-NHỊ-PHÂN-KHỐI(v)
  lo ← 1; hi ← b_r
  trong khi lo ≤ hi:
    mid ← ⌊(lo + hi)/2⌋
    định vị, đọc khối mid   ▷ đọc khối giữa
    Kmin, Kmax ← khóa nhỏ nhất, lớn nhất
    nếu Kmin ≤ v ≤ Kmax:     ▷ so với khoảng khóa
      trả bản ghi A = v của khối,
        hay "không có"
    nếu v < Kmin: hi ← mid − 1   ▷ thu hẹp đoạn
    ngược lại: lo ← mid + 1
  trả "không có"
```

  - dưới cột trái: "QUÉT: $\tB{t_S}+b_r\,\tA{t_T}$ (xấu nhất); `takes`: 44 ms."
- **Mật độ trang listing:** cột trái 7, cột phải 12 dòng (≤ 14); thủ tục dài nhất 12 dòng (≤ 20); chữ ngoài `<pre>` 29.
- **Hình:** không.
- **Ghi chú diễn giả:** quét không dùng tính chất nào và dừng sớm chỉ khi khóa chính đã khớp; QUÉT định vị một lần rồi truyền $b_r$ khối liền (MĐ 12.7(a)); tìm nhị phân dùng tính chất thứ hai; trường hợp biên: $v$ nằm giữa khóa lớn nhất của một khối và khóa nhỏ nhất của khối kế, *thu hẹp đoạn* làm đoạn rỗng và dòng cuối trả "không có". Nguồn: ghi chú TL 12.5, 12.6, MĐ 12.7.
- **Quyết định:** sửa (v41 `s02-05b`): giả mã dạng công thức thay bằng hai listing đủ bước (NT-DSFA-14 bước 6); hình `binary-search-rules-slide.svg` bỏ; vòng 1 M2-6: thêm chi phí QUÉT (MĐ 12.7(a)); dòng dẫn và Đầu vào rút gọn để chữ ngoài `<pre>` dưới trần. Vòng 2 M2-9: nhãn "Tính chất 2." mở trang. Deck `270c7c2` (vòng rà deck mạch 2): tên tính chất lên tiêu đề ("Tính chất 2: …", cùng dạng với `s02-01`, `s02-04`, `s02-05`), nhãn trên mặt trang thành dòng dẫn; "(xấu nhất)" sau chi phí QUÉT; dòng trả của TÌM-NHỊ-PHÂN-KHỐI xuống dòng (12 dòng).
- **Số đếm:** trước khoảng 30, sau khoảng 30 (trần 40; `<pre>` không tính); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-06`. **Mục tiêu:** 1.

#### `lec12-s02-03` — Ví dụ: tìm nhị phân trên khối ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay ngay sau listing) và bước 8 (bất biến, chi phí của MĐ 12.7(b)) cho cách cơ sở.
- **Mục đích:** chạy TÌM-NHỊ-PHÂN-KHỐI trên VD 12.4; rút bất biến và cận số lần đọc; thay số cho `takes` và so với quét.
- **Việc của sinh viên:** dự đoán khối giữa và đoạn $[lo,hi]$ của vòng kế trước khi bấm.
- **Đối tượng trung tâm:** bốn khối với đoạn $[lo,hi]$ thu hẹp dần.
- **Dữ kiện kế thừa:** bốn khối và $v=76766$ (`s01-07`); listing (`s02-02`); quét 4,4 ms (`s01-08`) và 44 ms (`s01-04b`).
- **Sản phẩm; bằng chứng:** ba vòng đúng; đếm $\lfloor\log_24\rfloor+1=3$; tính 9 lần đọc cho 400 khối; nói được tìm nhị phân thua quét ở 4 khối, thắng ở 400 khối.
- **Mặt trang (khi hiện hết):**
  - "**Bất biến:** nếu $v$ có, khối chứa $v$ thuộc $[lo,hi]$."
  - $$\underbrace{(\lfloor\log_2b_r\rfloor+1)}_{(1)}\,\underbrace{(\tB{t_S}+\tA{t_T})}_{(2)}$$
  - chú giải `.formula-legend`: "(1) số vòng · (2) một lần đọc rời"
  - $$\begin{aligned}b_r=4\colon&\ 3\cdot4{,}1=12{,}3>4{,}4\\ b_r=400\colon&\ 9\cdot4{,}1=36{,}9<44\end{aligned}$$
  - "**Trực quan.** Mỗi vòng bỏ nửa đoạn; thắng quét khi tệp lớn."
- **Hình:** chồng lớp `binary-search-run-0..3.svg` (mục 5). Lớp 0: bốn khối 1–4 nằm ngang, mỗi khối ghi ba mã như `s01-07`; ngoặc $[lo,hi]=[1,4]$ trên cả bốn khối; tiêu đề hình "v = 76766". Lớp 1–3 thêm, mỗi lớp một vòng: khối giữa viền đậm, `Kmin`, `Kmax` ghi dưới khối, nhãn phép so trên hình ("v > Kmax" hay "thấy 76766"), ngoặc mới; các khối bị bỏ tô xám, nhãn "không chứa v" (vế duy trì của bất biến, nhìn thấy trên hình). Hình thay bảng vết của v1 (NT30).
- **Fragment** (5 lượt; mỗi lượt gọi theo nhãn bước của listing):
  1. *đọc khối giữa*, *so với khoảng khóa*, *thu hẹp đoạn*, vòng 1: khối 2 viền đậm, "22222, 33456", "v > Kmax", khối 1–2 xám "không chứa v", ngoặc $[3,4]$, "lo ← 3";
  2. vòng 2: khối 3, "45565, 76543", "v > Kmax", khối 3 xám, ngoặc $[4,4]$, "lo ← 4";
  3. vòng 3: khối 4, "76766, 98345", nhãn "thấy 76766";
  4. dòng "Bất biến:";
  5. công thức chi phí, chú giải, dòng thay số, dòng "Trực quan.".
- **Ghi chú diễn giả:** bất biến: khởi tạo $[1,b_r]$ chứa mọi khối; duy trì: với $v<$ Kmin, mọi khóa từ khối $mid$ trở đi không nhỏ hơn Kmin $>v$, nên bỏ $[mid,hi]$ không mất khối chứa $v$, trường hợp $v>$ Kmax đối xứng; kết thúc: đoạn rỗng thì $v$ không có. Số vòng không quá $\lfloor\log_2b_r\rfloor+1$; với $b_r=400$: $2^8=256\le400<512$, nên 9. Bốn khối: tìm nhị phân chậm hơn quét $12{,}3-4{,}4=7{,}9$ ms; `takes`: nhanh hơn quét $44-36{,}9=7{,}1$ ms nhưng vẫn đọc 9 khối, mở tính chất 3. Nhắc lại: bất biến vòng lặp (Mệnh đề 05.19). Nguồn: ghi chú VD 12.4, MĐ 12.7(b), VD 12.6.
- **Quyết định:** gộp (v41 `s02-06`, `s02-06b`, bảng vết của `s02-05`); vòng 1 M2-5, M2-16, K10; vòng 2 W4, M2-12: bất biến theo dạng "nếu $v$ có" (đúng cả khi $v$ không có); vế duy trì chuyển lên hình (khối bị bỏ xám, nhãn "không chứa v") để trang về trần; hai dòng thay số so với quét (4,4 và 44 ms). Câu "thua quét 7,9 ms, nhanh hơn 7,1 ms" nằm ở dòng thay số và ghi chú diễn giả vì trang chạm trần 30.
- **Số đếm:** trước khoảng 34, sau khoảng 28 (trang có hình, trần 30); đo trên deck `270c7c2`: 23. **note-topic-id:** `lec-12-topic-06`. **Mục tiêu:** 1.

#### `lec12-s02-04` — Tính chất 3: mỗi lần đọc chọn một trong 100 nhánh

- **Mạch / bước:** mạch 2, bước 4, tính chất 3 "một khối chứa nhiều mục".
- **Mục đích:** thay tìm nhị phân (2 nhánh mỗi lần đọc) bằng chỉ mục (100 nhánh mỗi lần đọc).
- **Việc của sinh viên:** đếm số lần đọc theo mức: 3 so với 14.
- **Đối tượng trung tâm:** chỉ mục ba mức trên một triệu bản ghi (VD 12.8) và chỉ mục thưa 4 mục của bảng giảng viên (VD 12.7).
- **Dữ kiện kế thừa:** bốn khối; `s02-03` (cận $\lfloor\log_2b\rfloor+1$).
- **Sản phẩm; bằng chứng:** tìm 58583 qua mục (45565, 3) (hình); tính $\lfloor\log_210\,000\rfloor+1=14$.
- **Mặt trang:**
  - "**Định nghĩa.** Chỉ mục dày (dense index): mỗi giá trị khóa một mục; chỉ mục thưa (sparse index): mỗi khối một mục."
  - $$(\lfloor\log_210\,000\rfloor+1)\cdot4{,}1=14\cdot4{,}1=57{,}4\ \text{ms}\ >\ 3\cdot4{,}1=12{,}3\ \text{ms}$$
- **Hình:** `multilevel-index-slide.svg`, sửa nhãn: ba tầng xếp dọc; tầng đáy "chỉ mục dày", "10 000 khối"; hai tầng trên là chỉ mục thưa, nhãn "thưa trên chỉ mục"; ngoặc ba tầng có hai nhãn "chỉ mục nhiều mức" và "(multilevel index)", cùng "3 mức · 12,3 ms"; nhãn "nhị phân: 14 khối" cạnh tầng đáy (tên vế trái của dòng hiển thị); khung phóng chỉ mục thưa 4 mục của bảng giảng viên, mục (45565, 3) tô, nhãn "khóa ≤ v lớn nhất", mũi tên tới khối 3 chứa 58583.
- **Ghi chú diễn giả:** một khối 4 KB chứa 100 cặp (khóa, con trỏ) (DSC §14.2.2, tr. 628–630); chỉ mục thưa tìm mục có khóa lớn nhất không vượt $v$, đúng khi tệp xếp theo khóa của chỉ mục; phản ví dụ: chỉ mục thưa theo tên trên tệp xếp theo mã tìm Mozart trả rỗng; vì vậy chỉ mục không phân cụm phải dày (Nhận xét 12.11). Một triệu bản ghi cần 10 000 khối chỉ mục dày; tìm nhị phân trên chúng đọc $\lfloor\log_210\,000\rfloor+1=\lceil\log_210\,001\rceil=14$ khối. Cả hai số chưa tính khối dữ liệu. Nguồn: ghi chú §2.2, Đ 12.10, 12.12, VD 12.7, 12.8.
- **Quyết định:** sửa (v41 `s03-01`); vòng 1 M2-7; vòng 2 M2-4, M2-9: cận cùng dạng $\lfloor\log_2b\rfloor+1$ với `s02-03` (giá trị 14 của ghi chú giữ); định nghĩa chỉ mục dày theo Đ 12.10; nhãn "Tính chất 3" ở tiêu đề; v3: câu "Chỉ mục nhiều mức (multilevel index): chỉ mục thưa chồng lên chỉ mục." thành hai nhãn của ngoặc ba tầng (đếm thật v2 khoảng 35 trên trần 30).
- **Số đếm:** trước khoảng 35 (đếm lại), sau khoảng 22 (trang có hình, trần 30); đo trên deck `270c7c2`: 30. **note-topic-id:** `lec-12-topic-07`. **Mục tiêu:** 2.

#### `lec12-s02-05` — Tính chất 4: chèn làm tệp lệch thứ tự khóa

- **Mạch / bước:** mạch 2, bước 4, tính chất 4 "tệp thay đổi"; giới hạn của tìm nhị phân và chỉ mục tĩnh (mở bước 5).
- **Mục đích:** cho thấy chèn vào tệp xếp theo khóa đặt bản ghi ngoài thứ tự trên đĩa, mỗi lần tìm nó tốn thêm một lần định vị.
- **Việc của sinh viên:** lần theo hai đường tìm 32222 trên hình.
- **Đối tượng trung tâm:** khối tràn chứa 32222 (Nhận xét 12.8).
- **Dữ kiện kế thừa:** bốn khối; chỉ mục thưa 4 mục (`s02-04`).
- **Sản phẩm; bằng chứng:** nói được vì sao TÌM-NHỊ-PHÂN-KHỐI dừng ở khối 2, và chi phí $+4{,}1$ ms của đường theo con trỏ.
- **Mặt trang:**
  - "Chèn 32222: khối 2 đầy, bản ghi vào khối tràn (overflow block)."
  - "**Kết luận:** tìm 32222 tốn thêm $4{,}1$ ms; chèn nhiều thì tệp phải sắp lại."
- **Hình:** `multilevel-overflow-slide.svg`, sửa nhãn: bốn khối như `s01-07`, khối tràn đặt cuối tệp chứa 32222; con trỏ từ bản ghi 22222 tới khối tràn; đường nét đứt dừng ở khối 2, nhãn "TÌM-NHỊ-PHÂN-KHỐI: không có"; đường nét liền tới khối tràn, nhãn "theo con trỏ: +1 khối"; mục (22222, 2) của chỉ mục thưa dẫn cùng đường; bỏ "không thấy", bỏ "12.6".
- **Ghi chú diễn giả:** bản ghi chèn là (32222, Verdi, Music, 48 000); khối tràn đặt cuối tệp, nối bằng con trỏ từ 22222. TÌM-NHỊ-PHÂN-KHỐI như đã viết dừng ở khối 2 và báo không có; phép tìm đúng đi theo con trỏ. Sau nhiều lần chèn, thứ tự trên đĩa lệch khỏi thứ tự khóa, tra cứu và quét chậm dần; tệp và chỉ mục tĩnh phải tổ chức lại; khối chỉ mục cũng có khối tràn (DSC §14.3, tr. 634). Giới hạn thứ hai: tìm theo khoa trên tệp xếp theo `ID` không dùng được tìm nhị phân. Nguồn: ghi chú NX 12.8, §2.2 (đoạn cuối); DSC Hình 13.8, tr. 599.
- **Quyết định:** gộp (v41 `s03-01b` và hai giới hạn của `s02-07`); vòng 1 M2-3, K3, K19; vòng 2 M2-9, M2-10: nhãn "Tính chất 4" ở tiêu đề; vế "chèn nhiều thì tệp phải sắp lại" trở lại "Kết luận:", bù bằng dòng đầu ngắn hơn. Nhãn "TÌM-NHỊ-PHÂN-KHỐI: không có" là 3 token theo `deck_lint.py`, không tính vào số đếm.
- **Số đếm:** trước khoảng 22, sau khoảng 25 (trang có hình, trần 30); đo trên deck `270c7c2`: 27. **note-topic-id:** `lec-12-topic-06`, `-07`. **Mục tiêu:** 1, 2.

#### `lec12-s02-06` — Ghép bốn tính chất thành B+-Tree

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng của B+-Tree) trên một cây cụ thể.
- **Mục đích:** nêu ý tưởng bằng bốn tính chất vừa rút (`s02-01` … `s02-05`), mỗi tính chất cho một đặc điểm của cây.
- **Việc của sinh viên:** chỉ mỗi đặc điểm trên cây VD 12.9.
- **Đối tượng trung tâm:** cây VD 12.9, $n=4$.
- **Sản phẩm; bằng chứng:** ghép đúng bốn cặp; chỉ ra cây con chứa Katz theo khoảng (chạy đủ ở `s02-09`).
- **Mặt trang:** tiêu đề là câu ý tưởng (động từ "ghép", ≤ 16 âm tiết, E1 = B); bốn dòng `tính chất: đặc điểm`, đánh số như tiêu đề các trang tính chất:
  - "1. định vị đắt: mỗi nút một khối"
  - "2. xếp theo khóa: lá nối theo khóa"
  - "3. khối nhiều mục: nút tới $n$ con"
  - "4. tệp thay đổi: chừa nửa chỗ, đầy thì tách"
- **Hình:** `bplus-instructor-slide.svg`, sửa: cây VD 12.9 ba mức: gốc [Mozart]; nút trong [Einstein | Gold] và [Srinivasan]; năm lá [Brandt, Califieri, Crick], [Einstein, El Said], [Gold, Katz, Kim], [Mozart, Singh], [Srinivasan, Wu] nối bằng mũi tên ngang, nhãn "lá nối nhau"; mũi tên gốc xuống một con, nhãn "chọn 1 con"; một lá hai khóa, nhãn "đầy từ nửa"; nhãn "$n=4$", "mức 3", "thực tế n ≈ 100"; khung phóng [Einstein | Gold] với ba khoảng "< Einstein", "Einstein–Gold", "≥ Gold". Bỏ đường tìm Katz (đường này hiện dần ở `s02-09`).
- **Ghi chú diễn giả:** 12 tên của bảng giảng viên; mỗi nút tối đa $n=4$ con trỏ; mọi lá ở mức 3, $h_i=3$. Đọc từng dòng: mỗi nút một khối, nên mỗi mức một lần đọc rời; khóa trong nút và chuỗi lá xếp tăng, cho truy vấn khoảng; một khối chứa khoảng 100 khóa, nên mỗi lần đọc chọn một trong 100 nhánh; nút đầy từ một nửa thay cho đầy hẳn, nên chèn không phải sắp lại cả mức; cây chỉ cao thêm khi gốc tách, nên mọi lá cùng độ sâu. Nguồn: ghi chú §2.3 (đoạn dẫn), VD 12.9, 12.14; DSC Hình 14.9, tr. 636.
- **Quyết định:** sửa (v41 `s03-03`); vòng 1 G5, M2-2; vòng 2 M2-8, M2-9: các dòng đánh số theo tiêu đề "Tính chất k" (dòng 2 là tính chất của `s02-02`); dòng 4 "chừa nửa chỗ, đầy thì tách"; "chọn 1 con", "lá nối nhau", "thực tế n ≈ 100" là nhãn hình ≤ 5 âm tiết, không tính vào số đếm.
- **Số đếm:** bốn tính chất là danh sách đánh số `<ol>` (số thứ tự do CSS, không đếm); trước khoảng 31, sau khoảng 30 (trang có hình, trần 30); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-07` — B+-Tree bậc $n$

- **Mạch / bước:** mạch 2, bước 5 (định nghĩa làm rõ ý tưởng).
- **Mục đích:** phát biểu Đ 12.13: độ đầy, cân bằng, tính chất khoảng.
- **Việc của sinh viên:** kiểm từng điều kiện trên cây `s02-06` bằng cột $n=4$.
- **Mặt trang:**
  - "**Định nghĩa.** Bậc $n\ge3$, khóa ở lá khác nhau."
  - bảng `Nút | Khác gốc | Gốc | $n=4$`: lá (leaf node) | $\lceil(n-1)/2\rceil$ tới $n-1$ khóa | 0 tới $n-1$ | 2–3; nút trong (nonleaf node) | $\lceil n/2\rceil$ tới $n$ con | 2 tới $n$ con | 2–4.
  - "Mọi lá cùng mức; $P_j$ dẫn tới khóa trong $[K_{j-1},K_j)$; lá nối nhau."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** kiểm trên cây VD 12.9 (lá 2–3 khóa, nút trong 2–4 con, mọi lá độ sâu 3); phi ví dụ: đổi $P_2$, $P_3$ của [Einstein | Gold] thì độ đầy và cân bằng vẫn đúng nhưng tìm Katz dừng sai ở lá [Einstein, El Said]. Khóa ở lá đôi một khác nhau; khóa trùng: khóa ghép với con trỏ bản ghi. Mọi lá ở độ sâu $h_i$; con trỏ cuối của lá trỏ tới lá kế. Nguồn: ghi chú Đ 12.13.
- **Quyết định:** giữ (v41 `s03-02`), thêm dòng lá kế; vòng 2 M2-13: cột "$n=4$" (số trong ô không tính); v3: đếm lại theo deck_lint ra khoảng 54 (chữ trong bảng có tính), nên câu định nghĩa và dòng cuối rút gọn ("$h_i$", "đôi một", "con trỏ cuối…" xuống ghi chú diễn giả), ô cột $n=4$ chỉ còn số.
- **Số đếm:** trước khoảng 54, sau khoảng 40 (trần 40); đo trên deck `270c7c2`: 39. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-08` — Thuật toán: tìm trên B+-Tree

- **Mạch / bước:** mạch 2, bước 5–6 (ý tưởng một câu, listing).
- **Mục đích:** viết đủ bước của tìm điểm và tìm khoảng, chia thành thủ tục; nối CHỌN-CON với chỉ mục thưa của `s02-04`.
- **Việc của sinh viên:** chỉ ra thủ tục nào TÌM và TÌM-KHOẢNG cùng gọi.
- **Đối tượng trung tâm:** bốn thủ tục.
- **Mặt trang:**
  - "Nút trong như chỉ mục thưa: chọn con sau khóa lớn nhất $\le v$. Khoảng: từ lá của $lb$ đi dọc chuỗi lá."
  - "**Đầu vào:** cây, $v$ hay $[lb,ub]$. **Đầu ra:** con trỏ bản ghi hay "không có"; khóa trong $[lb,ub]$."
  - hai cột `<pre>`:

```
CHỌN-CON(C, v)      ▷ K₀ = −∞, Kₚ = +∞
  trả Pⱼ với Kⱼ₋₁ ≤ v < Kⱼ
TÌM-LÁ(gốc, v)
  C ← gốc; đọc C; đường ← [C]
  trong khi C là nút trong:
    C ← CHỌN-CON(C, v); đọc C
    thêm C vào đường
  trả C, đường
TÌM(gốc, v)
  C, đường ← TÌM-LÁ(gốc, v)
  nếu C có khóa Kᵢ = v:   ▷ tìm trong lá
    trả Pᵢ
  trả "không có"
```

```
TÌM-KHOẢNG(gốc, lb, ub)
  C, đường ← TÌM-LÁ(gốc, lb)  ▷ tìm lá đầu
  lặp:
    với mỗi khóa K của C, tăng dần:  ▷ quét lá
      nếu K > ub: dừng
      nếu K ≥ lb: xuất K và con trỏ đi kèm
    nếu C không có lá kế: dừng   ▷ sang lá kế
    C ← lá kế của C; đọc C
```

- **Hình:** không (listing).
- **Mật độ trang listing:** cột trái 13, cột phải 8 dòng (≤ 14); thủ tục dài nhất TÌM-LÁ 6 dòng (≤ 20); chữ ngoài `<pre>` khoảng 39 (trần 40).
- **Ghi chú diễn giả:** CHỌN-CON dùng tính chất khoảng, quy ước $K_0=-\infty$, $K_p=+\infty$ cho hai con biên; nó làm đúng việc của chỉ mục thưa ở `s02-04`: khóa lớn nhất không vượt $v$ chỉ con cần đọc. TÌM-LÁ trả cả đường đi vì phép chèn cần cha; mỗi lần gọi CHỌN-CON xuống một mức, nên TÌM-LÁ đọc $h_i$ nút. Nguồn: ghi chú TL 12.14, 12.15.
- **Quyết định:** sửa (v41 `s03-06`): bốn listing (NT-DSFA-14 bước 6); vòng 2 M2-14: câu ý tưởng nối CHỌN-CON với chỉ mục thưa; "Đầu ra" rút gọn để chữ ngoài `<pre>` về trần 40 (v2 đếm thật khoảng 47).
- **Số đếm:** trước khoảng 47, sau khoảng 39 (chữ ngoài `<pre>`, trần 40; đếm lại v3 ra 42, câu dẫn rút gọn); đo trên deck `270c7c2`: 40. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-09` — Ví dụ: tìm Katz và tìm từ El Said tới Kim ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay ngay sau listing `s02-08`).
- **Mục đích:** chạy CHỌN-CON, TÌM-LÁ, TÌM trên truy vấn điểm Katz, rồi TÌM-KHOẢNG trên $[\text{El Said},\text{Kim}]$.
- **Việc của sinh viên:** trước mỗi lượt bấm, nói con trỏ được chọn hay tên được xuất.
- **Đối tượng trung tâm:** cây VD 12.9 với hai đường tìm.
- **Dữ kiện kế thừa:** cây `s02-06`; listing `s02-08`.
- **Sản phẩm; bằng chứng:** chuỗi $P_1$, $P_3$, $K_2$ cho Katz; bốn tên khớp, 5 nút đọc.
- **Mặt trang (khi hiện hết):**
  - dòng đầu, hiện sẵn: "TÌM(gốc, Katz), rồi TÌM-KHOẢNG(gốc, El Said, Kim)."
  - dòng cuối lượt 3: "Katz: 3 nút và 1 khối bản ghi, $4\cdot4{,}1=16{,}4$ ms."
  - dòng cuối lượt 7: "Truy vấn khoảng (range query): 2 nút trong, 3 lá; $m=4$ tên."
- **Hình:** chồng lớp `bplus-search-run-0..7.svg`; lớp 0 là cây VD 12.9 như `s02-06` (gốc [Mozart]; [Einstein | Gold], [Srinivasan]; năm lá nối nhau), không có đường tìm; lớp 1–3 vẽ đường Katz nét liền, số ①②③; lớp 4–7 vẽ đường El Said nét đứt, chữ a–d, ô tên khớp tô nền.
- **Fragment** (7 lượt; nhãn trên hình ≤ 5 âm tiết):
  1. CHỌN-CON tại gốc [Mozart]: Katz $<$ Mozart, chọn $P_1$; cạnh tô, nhãn "① < Mozart";
  2. CHỌN-CON tại [Einstein | Gold]: Katz $\ge$ Gold, chọn $P_3$; nhãn "② ≥ Gold";
  3. TÌM, *tìm trong lá* [Gold, Katz, Kim]: Katz $=K_2$, trả con trỏ; ô Katz tô, nhãn "③ trả $P_2$"; dòng 16,4 ms;
  4. TÌM-KHOẢNG, *tìm lá đầu*: TÌM-LÁ(gốc, El Said) chọn $P_1$ rồi $P_2$ (Einstein ≤ El Said < Gold), tới lá [Einstein, El Said]; đường nét đứt, nhãn "a ≥ Einstein";
  5. *quét lá*: bỏ Einstein, xuất El Said; ô El Said tô, nhãn "b";
  6. *sang lá kế*: lá [Gold, Katz, Kim], xuất ba tên; ba ô tô, nhãn "c";
  7. *sang lá kế*: lá [Mozart, Singh], Mozart $>$ Kim, dừng; ô Mozart gạch, nhãn "d dừng"; dòng "Truy vấn khoảng: …".
- **Ghi chú diễn giả:** đường Katz và đường El Said chung cạnh gốc ($P_1$), tách ở [Einstein | Gold]; truy vấn khoảng đọc lá thứ ba mà không quay lại nút trong, nhờ con trỏ lá kế. Nguồn: ghi chú VD 12.10, 12.11.
- **Quyết định:** thêm (kế hoạch `s02-09`, hình từ v41 `s03-06`): NT-DSFA-14 bước 6 cho listing `s02-08`; dữ liệu VD 12.10, 12.11; vòng 2 M2-19: nhãn "a ≥ Einstein" ở lượt 4. Lượt phản ví dụ (M2-3) không thêm: ở ghi chú diễn giả `s02-07`.
- **Số đếm:** khoảng 26 (trần 30); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-10` — Thuật toán: chèn vào B+-Tree

- **Mạch / bước:** mạch 2, bước 5–6.
- **Mục đích:** nêu ý tưởng tách nút; listing hai thủ tục chính của phép chèn.
- **Việc của sinh viên:** chỉ ra dòng làm cây cao thêm và dòng gọi lại chính nó.
- **Mặt trang:**
  - "Tách nút (node split): lá đầy thì tách đôi, đưa một khóa lên cha; cha đầy thì tách tiếp; cây chỉ cao thêm khi gốc tách."
  - "**Đầu vào:** B+-Tree, khóa $v$ chưa có. **Đầu ra:** B+-Tree có thêm $v$."
  - hai cột `<pre>`:

```
CHÈN(gốc, v)
  C, đường ← TÌM-LÁ(gốc, v)
  đặt v vào C theo thứ tự   ▷ chèn vào lá
  nếu C có ≤ n − 1 khóa:
    ghi C; dừng
  C′, K′ ← TÁCH-LÁ(C)
  CHÈN-VÀO-CHA(C, K′, C′, đường)
```

```
CHÈN-VÀO-CHA(C, K′, C′, đường)
  nếu C là gốc:
    TẠO-GỐC-MỚI(C, K′, C′); dừng
  Q ← cha của C trên đường
  chèn K′ và con trỏ tới C′ vào Q,
    ngay sau con trỏ tới C
  nếu Q có ≤ n con trỏ: ghi Q; dừng
  Q′, K″ ← TÁCH-NÚT-TRONG(Q)
  CHÈN-VÀO-CHA(Q, K″, Q′, đường)
```

- **Hình:** không (listing).
- **Mật độ trang listing:** cột trái 7, cột phải 9 dòng (≤ 14); thủ tục dài nhất 9 dòng (≤ 20); chữ ngoài `<pre>` khoảng 39 (trần 40).
- **Ghi chú diễn giả:** đường đi do TÌM-LÁ đọc nằm trong bộ đệm suốt phép chèn, nên cha không phải đọc lại; mỗi lần CHÈN-VÀO-CHA gọi lại, nút xét lên một mức, nhiều nhất $h_i-1$ lần. Nguồn: ghi chú TL 12.16.
- **Quyết định:** sửa (v41 `s03-10`): listing thay hai dòng chữ và lưu đồ (NT-DSFA-14 bước 6); vòng 2: "tách nút (node split)" mở câu ý tưởng; "Đầu ra" rút gọn để về trần 40 (v2 đếm thật khoảng 41).
- **Số đếm:** trước khoảng 41, sau khoảng 39 (trần 40; đếm lại v3 ra 41, "cây bậc $n$" thành "B+-Tree"); đo trên deck `270c7c2`: 27. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-11` — Thuật toán: chèn vào B+-Tree, tách nút

- **Mạch / bước:** mạch 2, bước 6 (trang tiếp nối cùng tiêu đề, NT-DSFA-14: listing vượt một trang thì tách, không bỏ bước).
- **Mục đích:** listing ba thủ tục con; phân biệt chép lên và chuyển lên, kèm lý do.
- **Việc của sinh viên:** với $n=4$, tính số khóa lá cũ giữ (2) và $t$ của nút trong (3).
- **Mặt trang:**
  - "Tách lá: khóa đầu lá mới chép lên cha, vẫn ở lá: lá giữ mọi khóa."
  - "Tách nút trong: $K_t$ chuyển lên, rời nút: nút trong chỉ dẫn đường."
  - hai cột `<pre>`:

```
TÁCH-LÁ(C)            ▷ lá C có n khóa
  C giữ ⌈n/2⌉ khóa đầu
  lá mới C′ nhận các khóa còn lại
  nối C′ vào chuỗi lá ngay sau C
  ghi C, C′
  trả C′, khóa nhỏ nhất của C′   ▷ chép lên
```

```
TÁCH-NÚT-TRONG(C)     ▷ n + 1 con trỏ, n khóa
  t ← ⌈(n + 1)/2⌉
  C giữ P₁..Pₜ và K₁..Kₜ₋₁
  nút mới C′ nhận Pₜ₊₁..Pₙ₊₁, Kₜ₊₁..Kₙ
  ghi C, C′
  trả C′, Kₜ                    ▷ chuyển lên
TẠO-GỐC-MỚI(C, K′, C′)
  gốc mới: con C, C′; khóa K′
  ghi gốc mới
```

- **Hình:** `split-copy-move-slide.svg` (mới, deck `270c7c2`), dưới hai câu dẫn: hai sơ đồ tách nút, bậc $n=4$. Trái, "tách lá": hai lá [K1, K2], [K3, K4]; cha nhận K3, viền đậm, mũi tên nét đứt từ K3 ở lá thẳng lên cha; nhãn "chép lên, vẫn ở lá". Phải, "tách nút trong": hai nút [K1, K2], [K4], giữa là ô trống nét đứt; cha nhận K3, mũi tên nét đứt từ ô trống thẳng lên; nhãn "chuyển lên, rời nút".
- **Mật độ trang listing:** cột trái 6, cột phải 9 dòng (≤ 14); thủ tục dài nhất 6 dòng (≤ 20); chữ ngoài `<pre>` khoảng 30 (trần 40).
- **Ghi chú diễn giả:** "ghi C, C′" khớp dòng chi phí "TÁCH-LÁ hoặc TÁCH-NÚT-TRONG: 2 lần ghi" của TL 12.16 và hàm `tach_la`, `tach_nut_trong`; $n=4$: lá cũ giữ 2 khóa, nút trong giữ 3 con trỏ. Lá phải giữ mọi khóa vì truy vấn khoảng chỉ đọc chuỗi lá; khóa ở nút trong chỉ phân khoảng, nên $K_t$ không cần lặp lại (Đ 12.13). Nguồn: ghi chú TL 12.16, Đ 12.13; DSC Hình 14.13–14.15, tr. 642–643.
- **Quyết định:** thêm (kế hoạch `s02-11`): listing của năm thủ tục không vừa một trang ở 24 px, mỗi cột ≤ 14 dòng; vòng 2 M2-7, W13: lý do của chép lên và chuyển lên trên mặt trang; v3: hai câu rút gọn (giữ lý do) để hạ trung vị deck. Deck `270c7c2` (vòng rà deck mạch 2): hình chép lên và chuyển lên thêm cạnh listing (NT30), chữ không đổi.
- **Số đếm:** trước khoảng 36, sau khoảng 30 (trần 40); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-12` — Ví dụ: chèn Lamport ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay CHÈN và các thủ tục con); ví dụ chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy một phép chèn có cả TÁCH-LÁ và TÁCH-NÚT-TRONG; cho sinh viên đoán khóa lên gốc.
- **Việc của sinh viên:** chọn phương án; theo từng lượt bấm, kiểm số khóa và số con.
- **Đối tượng trung tâm:** cây sau khi chèn Adams (VD 12.12), chèn Lamport (VD 12.13).
- **Dữ kiện kế thừa:** cây `s02-06`; listing `s02-10`, `s02-11`.
- **Sản phẩm; bằng chứng:** chọn Gold; giải thích Kim chép lên còn Gold chuyển lên.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "Chèn Lamport vào cây sau Adams."
  - hiện sẵn: "**Câu hỏi:** khóa nào được thêm vào gốc?" bốn phương án một hàng: "Kim · Gold · Lamport · không khóa nào".
  - lượt 6: "**Lời giải:** Gold; chiều cao vẫn 3."
- **Hình:** chồng lớp `bplus-lamport-run-0..6.svg`, bố cục hai ô: cây bên trái (60 % bề rộng), ô trạng thái bên phải (40 %); fragment chỉ thêm, không vẽ lại cây.
  - Lớp 0, cây sau Adams (VD 12.12): gốc [Mozart]; nút trong [Califieri | Einstein | Gold] với bốn lá [Adams, Brandt], [Califieri, Crick], [Einstein, El Said], [Gold, Katz, Kim]; nút trong [Srinivasan] với hai lá [Mozart, Singh], [Srinivasan, Wu]. Phần đổi do Adams tô nền nhạt: hai lá [Adams, Brandt], [Califieri, Crick] và khóa Califieri ở cha; nhãn "Adams: tách lá"; nhãn "cha: 4 con".
  - Ô phải, mỗi lượt một hàng mới bên dưới hàng trước; nút đang xét viền đậm trên cây.
- **Fragment** (6 lượt):
  1. TÌM-LÁ: Lamport $<$ Mozart, $P_1$; Lamport $\ge$ Gold, $P_4$; đường tô trên cây, lá [Gold, Katz, Kim] viền đậm;
  2. *chèn vào lá*: ô phải "lá tạm [Gold, Katz, Kim, Lamport]", nhãn "thừa 1";
  3. TÁCH-LÁ: ô phải "[Gold, Katz] · [Kim, Lamport]"; Kim tô, nhãn "chép Kim";
  4. CHÈN-VÀO-CHA: ô phải "cha tạm [Califieri | Einstein | Gold | Kim]", năm con trỏ đánh số 1–5, nhãn "thừa 1";
  5. TÁCH-NÚT-TRONG: ô phải "$t=\lceil5/2\rceil=3$", "[Califieri | Einstein], 3 con · [Kim], 2 con"; Gold khoanh, nhãn "chuyển Gold";
  6. CHÈN-VÀO-CHA tại gốc: ô phải vẽ cây nhỏ hai tầng trên cùng: gốc [Gold | Mozart], ba con [Califieri | Einstein], [Kim], [Srinivasan]; nhãn "3 con: dừng"; dòng "Lời giải:".
- **Ghi chú diễn giả:** hiểu nhầm của ba phương án sai: "Kim" lẫn khóa chép lên từ lá với khóa lên gốc; "Lamport" nghĩ khóa mới đi lên; "không khóa nào" nghĩ phép tách dừng ở cha dù cha có 5 con trỏ. TẠO-GỐC-MỚI không chạy vì gốc còn chỗ. Kiểm độ đầy: lá mới 2 khóa; nút trong 3, 2, 2 con; gốc 3 con. Phép chèn đọc 3 nút và ghi 5 nút (hai lá, hai nút trong, gốc). Nguồn: ghi chú VD 12.12, 12.13 và lời giải phần TÁCH-LÁ; DSC Hình 14.15, tr. 643.
- **Quyết định:** gộp (v41 `s03-11` câu hỏi, `s03-12` lời giải; trạng thái đầu của v41 `s03-09` Adams thành lớp 0); vòng 1 G6, M2-4, M2-17; vòng 2 M2-11, W13: lớp 0 tô phần đổi do Adams (thay ô chữ); bố cục 60/40 với ô trạng thái; lượt 6 có cây nhỏ hai tầng; câu dẫn và lời giải rút gọn để trang về trần 30 (v2 đếm thật khoảng 40).
- **Số đếm:** trước khoảng 40, sau khoảng 23 (trang có hình, trần 30; nhãn ≤ 5 âm tiết); đo trên deck `270c7c2`: 28. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-13` — Cài đặt B+-Tree

- **Mạch / bước:** mạch 2, bước 7.
- **Mục đích:** nêu các điểm cần lưu ý khi viết `bplus_tree.py`; mã ở ghi chú (khối thu gọn) và gói thực hành.
- **Việc của sinh viên:** ghép mỗi điểm với một dòng listing.
- **Mặt trang:** bảng `Điểm | Hàm` (mỗi ô một tên hàm và một ý ≤ 4 từ):

  | Điểm | Hàm |
  |---|---|
  | nút là khối | `Nut`: đọc một lần |
  | không lưu cha | `tim_la`: trả đường đi |
  | nối lá | `tach_la`: $C'$ sau $C$ |
  | chép lên | `tach_la`: khóa ở lại |
  | chuyển lên | `tach_nut_trong`: $K_t$ rời mức |

- **Hình:** không.
- **Ghi chú diễn giả:** nút có `la`, `khoa`, `con`, `ke`, đọc bằng `dia.doc_ngau_nhien`; cha là `duong[-2]`; nối lá: `C1.ke = C.ke` rồi `C.ke = C1.id`; lá giữ $\lceil n/2\rceil$ khóa, nút trong $t=\lceil(n+1)/2\rceil$, trần viết `-(-n // 2)`; mỗi lần tách ghi 2 nút, gốc mới ghi 1 nút; khóa trùng: ghép con trỏ bản ghi làm thuộc tính phân biệt (uniquifier); bộ đếm khối của `dem_khoi.py` kiểm chi phí của Mệnh đề 12.18, 12.22. Nguồn: ghi chú §2.4 (đoạn dẫn, các hàm `tach_la`, `chen_vao_cha`, `tach_nut_trong`), §2.3 (khóa ghép).
- **Quyết định:** thêm (kế hoạch `s02-13`); vòng 1 V30: mỗi ô một tên hàm và một ý ≤ 4 từ; hàng "khóa trùng" và chi tiết mã xuống ghi chú diễn giả.
- **Số đếm:** trước khoảng 40 (ước v1; theo cách đếm của công cụ khoảng 50), sau khoảng 30 (trần 40); đo trên deck `270c7c2`: 30. **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-14` — Tính đúng: chèn vào B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (bất biến và cách giữ; chi phí chèn).
- **Mục đích:** phát biểu MĐ 12.17 và cho thấy mỗi thủ tục giữ phần nào của định nghĩa; nêu MĐ 12.22 và thay số Lamport.
- **Việc của sinh viên:** so cột "Chia" với cột "Cho phép" khi $n=4$; cộng cột "Lamport ghi".
- **Mặt trang:**
  - "**Kết luận:** $n\ge3$, $v$ chưa có: chèn giữ B+-Tree."
  - "**Bất biến:** chỉ nút đang xét được thừa một mục."
  - bảng `Thủ tục | Chia, $n=4$ | Cho phép | Giữ | Lamport ghi`:

    | Thủ tục | Chia, $n=4$ | Cho phép | Giữ | Lamport ghi |
    |---|---|---|---|---|
    | TÁCH-LÁ | 2, 2 khóa | 2–3 khóa | độ đầy | 2 |
    | TÁCH-NÚT-TRONG | 3, 2 con | 2–4 con | độ đầy | 2 |
    | CHÈN-VÀO-CHA | $[K_{j-1},K')$, $[K',K_j)$ | | khoảng | 1 (gốc) |
    | TẠO-GỐC-MỚI | 2 con | 2–4 con | cùng mức | — |

  - "**Chi phí:** đọc $h_i$ nút, ghi 1 tới $2h_i+1$ nút; Lamport $5\le7$."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** bất biến đầy đủ: mọi nút khác nút đang xét thỏa định nghĩa; nút đang xét thừa nhiều nhất một khóa hay một con trỏ. Công thức chia: lá $\lceil n/2\rceil$ và $\lceil(n-1)/2\rceil$ khóa, nút trong $\lceil(n+1)/2\rceil$ và $\lceil n/2\rceil$ con; cho phép (khác gốc): lá $\lceil(n-1)/2\rceil$ tới $n-1$ khóa, nút trong $\lceil n/2\rceil$ tới $n$ con. Sau *chèn vào lá* bất biến đúng; mỗi lần tách khôi phục độ đầy ở mức đang xét và đẩy nhiều nhất một con trỏ thừa lên cha; chỉ TẠO-GỐC-MỚI làm mọi lá sâu thêm 1, nên mọi lá vẫn cùng mức. Chi phí: đường đi đã đọc nằm trong bộ đệm; không tách thì chỉ ghi lá (tốt nhất, 1 nút); mỗi mức tách ghi 2 nút, nút cuối 1, nên nhiều nhất $2h_i+1$. Lamport (VD 12.13, $h_i=3$): lá tách (2 nút), nút trong tách (2 nút), gốc nhận Gold (1 nút): $5\le2\cdot3+1$. Nguồn: ghi chú MĐ 12.17, 12.22, VD 12.13.
- **Quyết định:** sửa (v41 `s03-13`); vòng 1 M2-10; vòng 2 M2-5, M2-20: cột "Lamport ghi" thay câu "ghi 2 lá, 2 nút trong, gốc" (số trong ô không đếm); ô TẠO-GỐC-MỚI "cùng mức" (v3: "lá sâu thêm 1" xuống ghi chú diễn giả); "Kết luận:" và "Bất biến:" rút gọn, bản đầy đủ ở ghi chú diễn giả. Trang là bảng thủ tục × tính chất cùng loại với `s03-09`: trần 60 theo NT-DSFA-7, ngoại lệ `SYLL40` ở mục 11 (v2 đếm thật khoảng 56 trên trần 40).
- **Số đếm:** trước khoảng 62 (đếm lại v3), sau khoảng 56 (bảng tính đúng và chi phí, trần 60); đo trên deck `270c7c2`: 50. **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-15` — Ý tưởng chứng minh: cận chiều cao của B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (độ phức tạp theo $N$, ĐL 12.19); đứng ngay sau `s02-14`, trước chi phí truy vấn vì chi phí dùng cận $h_i\le4$. Trang "Ý tưởng chứng minh: …", trần 50 (NT-DSFA-14 nới (b)).
- **Mục đích:** phát biểu cận chiều cao; cho ý tưởng chứng minh bằng đếm cây ít khóa nhất, ba thừa số có tên, và lý do của điều kiện $n\ge4$; thay số $n=4$, $N=12$ và `takes`.
- **Việc của sinh viên:** đọc số khóa tối thiểu 4, 8, 16 trên hình; kiểm vì sao $n=3$ làm bước then chốt hỏng; tính cận với $n=4$, $N=12$ và với `takes`.
- **Mặt trang:**
  - "**Định lý.** Bậc $n\ge4,\ N\ge2$ khóa ở lá: $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$."
  - "**Trực quan.** Nút trong chia ít nhất $\lceil n/2\rceil$ nhánh."
  - $$\begin{aligned}n\ge4\colon&\ 2\lceil(n-1)/2\rceil>\lceil n/2\rceil\\ n=3\colon&\ 2\cdot1=\lceil3/2\rceil\Rightarrow n\ge4\end{aligned}$$
  - $$\begin{aligned}N\ &\ge\ \underbrace{2}_{(1)}\cdot\underbrace{\lceil n/2\rceil^{h_i-2}}_{(2)}\cdot\underbrace{\lceil(n-1)/2\rceil}_{(3)}\ >\ \lceil n/2\rceil^{h_i-1}\\ &\Rightarrow\ h_i-1<\log_{\lceil n/2\rceil}N\ \Rightarrow\ h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil\end{aligned}$$
  - chú giải `.formula-legend`: "(1) gốc · (2) mỗi mức nút trong · (3) mỗi lá"
  - $$n=4,\ N=12\colon\ \lceil\log_212\rceil=4\ge h_i=3;\quad\texttt{takes},\ n=20\colon\ \lceil\log_{10}10\,000\rceil=4$$
- **Hình:** `bplus-min-trees-slide.svg` (giữ): ba cây ít khóa nhất với $n=4$, chiều cao 2, 3, 4, cạnh nhau; mỗi cây có gốc 2 con, nút trong 2 con, lá 2 khóa; nhãn dưới mỗi cây "4 khóa", "8 khóa", "16 khóa"; ngoặc theo mức ghi "(1)", "(2)", "(3)" khớp chú giải.
- **Bản v5:** dòng $n=3$ thành phản ví dụ trong công thức hiển thị: "$n=3$: gốc 2 con, bốn lá một khóa: $N=4$, $h_i=3>\lceil\log_24\rceil=2$" (ghi chú, đoạn sau chứng minh ĐL 12.19; T11), thay dòng "$n=3\colon\ 2\cdot1=\lceil3/2\rceil\Rightarrow n\ge4$". Mật độ không đổi (công thức hiển thị).
- **Ghi chú diễn giả:** với $n=4$: $N\ge2\cdot2^{h_i-2}\cdot2=2^{h_i}$, tức 4, 8, 16 khi $h_i=2,3,4$. Chứng minh: gốc ít nhất 2 con, nút trong khác ít nhất $\delta=\lceil n/2\rceil$ con, nên có ít nhất $2\delta^{h_i-2}$ lá, mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa; bước then chốt $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$ đúng khi $n\ge4$ (với $n=3$ hai vế bằng 2), cho $N>\delta^{h_i-1}$. Với $h_i=2$ thừa số (2) bằng 1. Với $n=3$ cận sai: cây 4 lá một khóa có $h_i=3>\lceil\log_24\rceil=2$. Dòng `takes` là chiều cao dùng ở trang chi phí kế tiếp; với $n=100$, $N=10^6$: $50^3<10^6\le50^4$, nên $h_i\le4$. Nguồn: ghi chú §2.4 (ĐL 12.19 và chứng minh, VD 12.14, 12.15).
- **Quyết định:** gộp (v41 `s03-04` định lý, hình của v41 `s03-04b`); vòng 1 G7, M2-1, M2-11; vòng 2 M2-6, W9: dòng chứng minh có ba thừa số đánh dấu (1) gốc, (2) nút trong, (3) lá theo đúng dạng của ghi chú. Deck `270c7c2` (vòng rà deck mạch 2): tiêu đề "Ý tưởng chứng minh: …"; dòng hiển thị riêng cho điều kiện $n\ge4$ (hai vế bằng 2 khi $n=3$); dòng chứng minh viết tiếp tới $h_i\le\lceil\log N\rceil$; dòng $n=4$: $2^{h_i}$ và dòng $n=100$ xuống ghi chú diễn giả. `deck_lint.py` báo `INLINEREL` ở "$n\ge4,\ N\ge2$" (hai điều kiện của định lý, giữ).
- **Số đếm:** trước khoảng 37, sau khoảng 26 (v3); đo trên deck `270c7c2`: 27 (trang có hình, trần 30; nằm trong danh sách trần 50). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-16` — Chi phí: truy vấn điểm trên B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (chi phí tra cứu, MĐ 12.18(a)(b); bộ nhớ NX 12.20); đứng sau trang cận chiều cao, như thứ tự của ghi chú.
- **Mục đích:** đếm $(h_i+1)(t_S+t_T)$ theo thủ tục; thay số Katz và `takes`; so với hai mốc và mục tiêu 10 ms; đếm nút của ba mức trên để mở cải tiến `s02-17b`.
- **Việc của sinh viên:** điền cột `takes`; so 20,5 ms với 36,9 ms, 44 ms và 10 ms; kiểm $1+10+100=111$.
- **Đối tượng trung tâm:** bảng chi phí ba hàng.
- **Mặt trang:**
  - $$\text{Katz},\ h_i=3\colon\ (3+1)(\tB{4}+\tA{0{,}1})=16{,}4\ \text{ms}$$
  - bảng chi phí:

    | Đại lượng | Công thức | `takes`, $n=20$ (giả định) |
    |---|---|---|
    | khối đọc | có $v$: $h_i+1$; không có: $h_i$ | $h_i\le4$: 5 |
    | thời gian, đệm rỗng | $(h_i+1)(\tB{t_S}+\tA{t_T})$ | 20,5 ms $<36{,}9<44$; $>10$ |
    | nút ba mức trên, $h_i=4$ | $\le1+10+100$ | $\le111$ nút trong: vừa bộ đệm |

  - "**Kết luận:** đệm rỗng: 5 khối, 20,5 ms, trên mục tiêu 10 ms."
- **Hình:** không (bảng chi phí).
- **Bản v5:** ô "$\le1+10+100$" thành "lá $\le1\,000$: $100+10+1$", đếm từ dưới lên như ghi chú VD 12.15 (T11). Nhãn "(giả định)" của $n=20$ giữ: lý do chọn $n=20$ không có trong ghi chú và sách (VP6). Mật độ ±1, ≤ 40.
- **Ghi chú diễn giả:** mọi truy vấn điểm có $v$ đọc đúng $h_i+1$ khối, không có $v$ đọc $h_i$; mọi lá cùng mức nên số này không đổi theo $v$. CHỌN-CON giữ bất biến nhờ tính chất khoảng; sau $h_i-1$ lần, $C$ là lá và *tìm trong lá* trả lời đúng. Hai mốc của hàng thời gian: tìm nhị phân 36,9 ms, quét 44 ms; mục tiêu 10 ms của Tình huống 12.1. Bộ nhớ: mỗi lá có 10 tới 19 khóa nên có không quá 1 000 lá; mỗi nút trong khác gốc có ít nhất 10 con, nên ba mức trên có không quá $1+10+100=111$ nút. Nguồn: ghi chú §2.4 (MĐ 12.18, VD 12.15, NX 12.20).
- **Quyết định:** sửa (v41 `s03-07`); vòng 1 G7, G21, M2-8, M2-12, M2-13; vòng 2 M2-1, M2-2, M2-16. Deck `270c7c2` (vòng rà deck mạch 2): hàng khối đọc tách "có $v$" và "không có"; hàng bộ nhớ $1+n+n^2=421$ thay bằng số nút ba mức trên theo số con tối thiểu, $\le1+10+100=111$ (ghi chú `270c7c2`, NX 12.20); hàng "đệm ba mức trên" và "8,2 ms" chuyển sang trang cải tiến `s02-17b`; dòng "Bất biến:" (đã ở `s02-14`) và "Trực quan." bỏ; "Kết luận:" nêu 20,5 ms vượt 10 ms.
- **Số đếm:** trước khoảng 57 (v3); đo trên deck `270c7c2`: 39 (bảng chi phí, trần 60; công cụ không báo). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-17` — Chi phí: truy vấn khoảng trên B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (MĐ 12.18(c), NX 12.21).
- **Mục đích:** đếm nút của truy vấn khoảng; tách số đếm thật của ví dụ và cận; phân biệt chỉ mục phân cụm và không phân cụm; nêu mốc $m\le6$ trên `takes`.
- **Việc của sinh viên:** đếm nút của ví dụ El Said–Kim theo các nhãn a–d của trang chạy tay; giải $(4+m)\cdot4{,}1\le44$.
- **Mặt trang:**
  - "Truy vấn khoảng, $m$ khóa khớp, đọc tối đa:"
  - $$\underbrace{h_i}_{(1)}+\underbrace{\lfloor m/\lceil(n-1)/2\rceil\rfloor}_{(2)}+\underbrace{1}_{(3)}$$
  - chú giải `.formula-legend`: "(1) gốc tới lá đầu · (2) lá giữa · (3) lá cuối"
  - $$[\text{El Said},\text{Kim}]\colon\quad\underbrace{3}_{\text{a}}+\underbrace{1}_{\text{c}}+\underbrace{1}_{\text{d}}=5\ \le\ 3+\lfloor4/2\rfloor+1=6;\qquad(4+m)\cdot4{,}1\le44\iff m\le6$$
  - "Ví dụ El Said–Kim: đếm 5 nút, cận 6 nút."
  - bảng `Chỉ mục | Tệp | Lấy bản ghi`: phân cụm (clustering index) | xếp theo khóa | $t_S+b\,t_T$; không phân cụm | thứ tự khác | tới $m(t_S+t_T)$.
  - "**Trực quan.** Lá giữa toàn khóa khớp, đầy từ nửa."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** nhãn a: TÌM-LÁ(El Said) đọc gốc, [Einstein | Gold], lá [Einstein, El Said] (3 nút); b: quét lá, không đọc; c: lá kế [Gold, Katz, Kim] (1 lá giữa); d: lá [Mozart, Singh], dừng (lá cuối). Đếm thật 5 nhỏ hơn cận 6 vì lá giữa chứa 3 khóa khớp, nhiều hơn mức tối thiểu 2. Không phân cụm, `takes`: 4 nút tới lá, rồi mỗi bản ghi một lần đọc rời; $m=6$: 41 ms, $m=7$: 45,1 ms. Mốc $m\le6$ giả sử khóa khớp và khóa dừng nằm trên một lá, bộ đệm rỗng (NX 12.21); Tình huống 12.2 cho trường hợp $m=2\,000$. Nguồn: ghi chú MĐ 12.18(c), NX 12.21, VD 12.11.
- **Quyết định:** sửa (v41 `s03-08`); vòng 1 M2-9; vòng 2 W8: dòng "đếm 5 nút, cận 6 nút" tách số đếm thật khỏi cận; bỏ mã trang trên mặt trang (VP8: v2 ghi "nhãn của `s02-09`" trên chú giải); câu "Không phân cụm, `takes`: …" xuống ghi chú diễn giả, dòng hiển thị $m\le6$ gộp với dòng thay số để trang về trần.
- **Số đếm:** trước khoảng 57, sau khoảng 40 (đếm lại v3; trang không có bảng nên giữ trần 40) (bảng chi phí, trần 60); đo trên deck `270c7c2`: 40. **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2, 5.

#### `lec12-s02-17b` — Cải tiến: giữ nút trong trong bộ đệm

- **Mạch / bước:** mạch 2, bước 9 (cải tiến của B+-Tree cho truy vấn điểm, vòng rút gọn: ý tưởng, mã giả, chi phí; NX 12.20, VD 12.15); đứng sau hai trang chi phí, trước bài tập cuối mạch.
- **Mục đích:** giữ các nút trong ở bộ đệm để truy vấn điểm chỉ đọc lá và khối bản ghi: 2 khối, 8,2 ms, dưới mục tiêu 10 ms; để lại giới hạn còn 2 khối cho mạch 3.
- **Việc của sinh viên:** đếm ô đọc đĩa trên hai làn; kiểm $2\cdot4{,}1=8{,}2<10$.
- **Đối tượng trung tâm:** thủ tục ĐỌC-NÚT và hai làn đọc rời (5 ô, 2 ô) cùng tỉ lệ.
- **Dữ kiện kế thừa:** `s02-16`: đệm rỗng 5 khối, 20,5 ms; ba mức trên có $\le111$ nút trong.
- **Sản phẩm; bằng chứng:** truy vấn điểm trên `takes` đọc 2 khối, 8,2 ms.
- **Mặt trang:**
  - dòng dẫn: "Nút trong vừa bộ đệm: chỉ đọc lá và khối bản ghi."
  - cột trái, `<pre>` (5 dòng, tên theo đoạn trước VD 12.15 của ghi chú):

```
ĐỌC-NÚT(C)
  nếu C ở bộ đệm: trả C
  đọc C từ đĩa
  nếu C là nút trong: giữ C
  trả C
```

  - cột phải: "TÌM-LÁ gọi ĐỌC-NÚT thay cho đọc $C$." và "**Kết luận:** 2 khối thay 5, dưới 10 ms."
- **Mật độ trang listing:** một thủ tục, 5 dòng (≤ 20); một cột (≤ 14); chữ ngoài `<pre>` 28.
- **Hình:** `buffer-lanes-slide.svg` (mới). Trên: năm ô ngang "gốc", "mức 2", "mức 3", "lá", "bản ghi" nối bằng mũi tên; ba ô đầu nằm trong khung nét đứt màu tím, nhãn "bộ đệm: ≤ 111 nút"; hai ô cuối nhãn "đọc đĩa". Dưới: hai làn cùng tỉ lệ, mỗi ô một lần đọc rời 4,1 ms (định vị màu lam, lát truyền màu cam, như `s01-04b`): "đệm rỗng" 5 ô, 20,5 ms; "đệm 3 mức" 2 ô, 8,2 ms, viền đậm; vạch dọc nét đứt tại 10 ms.
- **Ghi chú diễn giả:** bộ đệm giữ khối vừa đọc. Mỗi lá có 10 tới 19 khóa nên cây có không quá 1 000 lá; mỗi nút trong khác gốc có ít nhất 10 con, nên ba mức trên có không quá $1+10+100=111$ nút, khoảng 0,4 MB. Sau lần đọc đầu, truy vấn điểm chỉ còn 2 lần đọc rời: $2\cdot4{,}1=8{,}2$ ms. Nguồn: ghi chú §2.4 (NX 12.20, VD 12.15).
- **Quyết định:** thêm (deck `270c7c2`, sau vòng rà deck mạch 2; trần 70 trang của NT-DSFA-14 nới (a)): bước 9 của bài toán 1 có một cải tiến trong chính mạch 2 trước khi sang băm; ghi chú `270c7c2` thêm ĐỌC-NÚT vào đoạn trước VD 12.15. Dòng "ba mức trên nằm trong bộ đệm" của `s02-16` v3 chuyển về đây; cột "đệm ba mức" của hình `throughput-bars` (`s06-01`) gọi lại kết quả này.
- **Số đếm:** mới; đo trên deck `270c7c2`: 28 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2, 5.

#### `lec12-s02-18` — Bài tập: độ đầy của lá khi chèn theo thứ tự

- **Mạch / bước:** mạch 2, bước 10.
- **Mục đích:** bài tập cuối mạch cho TÁCH-LÁ.
- **Mặt trang:** "Các mục chỉ mục được chèn vào một B+-Tree bậc $n$ theo thứ tự khóa tăng dần." "**Câu hỏi (Bài tập 12.2):**" "(a) xác định số khóa của mỗi lá sau khi chèn xong;" "(b) giải thích vì sao."
- **Hình:** không.
- **Ghi chú diễn giả:** gợi ý của ghi chú (mỗi khóa mới lớn hơn mọi khóa đã có; xét lá trái sau mỗi lần TÁCH-LÁ); lời giải: mọi lá trừ lá cuối có đúng $\lceil n/2\rceil$ khóa; kiểm với 2, 3, 5, …, 31, $n=4$ (cây của Bài tập 12.9 ở recitation). Nguồn: ghi chú Bài tập 12.2; DSC Practice Exercise 14.7, tr. 680.
- **Quyết định:** thêm (kế hoạch `s02-18`): NT-DSFA-14 bước 10, chỉ đề.
- **Số đếm:** khoảng 30 (đề sách, trần 60); đo trên deck `270c7c2`: 39. **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

### Mạch 3 — Băm tĩnh và băm mở rộng (`#/3`, 14 trang, 24 phút)

Bước 9 của NT-DSFA-14 cho bài toán 1: hai cải tiến của B+-Tree cho truy vấn điểm, mỗi cải tiến một vòng rút gọn (ý tưởng, mã giả, chạy tay, độ phức tạp); băm mở rộng có thêm cài đặt và bất biến vì nó là cải tiến chính của mạch (mục 12, chỗ lệch 2). Bài toán con, ví dụ, ứng dụng: `s03-00b`. Băm tĩnh: `s03-01`, `s03-02`. Tính chất của băm: `s03-02b` (T2). Ý tưởng băm mở rộng `s03-03` hiện dần ba khung (T2). Băm mở rộng: ý tưởng (`s03-03`, `s03-04`), mã giả (`s03-05`), chạy tay (`s03-06`, `s03-07`, tới lần chèn Kim), cài đặt `tach_thung` (`s03-08`), bất biến (`s03-09`), chi phí và giới hạn với truy vấn khoảng (`s03-10`), bài tập (`s03-11`). Ví dụ chính của mạch (NT23): chuỗi chèn Einstein, El Said, Gold, Katz (VD 12.19), chạy ở `s03-06`, `s03-07`.

#### `lec12-s03-00` — 3. Băm tĩnh và băm mở rộng (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3." + "Băm tĩnh và băm mở rộng"; dòng dẫn "Băm đọc một thùng cho truy vấn điểm; băm mở rộng tách thùng đầy thay vì băm lại cả tệp." (20); từ khóa "băm tĩnh · chuỗi tràn · băm mở rộng · độ sâu toàn cục · độ sâu cục bộ".
- **Hình:** không (trang tiêu đề mạch).
- **Ghi chú diễn giả:** kế thừa: B+-Tree đọc $h_i+1=5$ khối, 20,5 ms trên `takes`. Việc của mạch: một hàm băm đưa thẳng tới thùng; khi bảng lớn dần, tách thùng thay cho băm lại. Đầu ra cho mạch 4: băm không trả lời truy vấn khoảng (52 ms), và cả hai cấu trúc đều chỉ trả lời một điều kiện.
- **Quyết định:** sửa (v41 `s04-00`): tên mạch giữ; dòng dẫn mới theo vai trò cải tiến.
- **Số đếm:** 20 + 14. **note-topic-id:** `## 3`. **Mục tiêu:** 3.

#### `lec12-s03-00b` — Bài toán: tra một khóa trong 10 ms

- **Mạch / bước:** mạch 3, bước 1–3 của cải tiến (bài toán con, ví dụ, ứng dụng), trước listing băm tĩnh `s03-01`. Bản v5 viết lại theo T2: bảng bốn tính chất chuyển sang `s03-02b`, sau khi $h$ và $n_B$ đã có.
- **Mục đích:** đặt bài toán con "một khóa trong ≤ 10 ms" trên `takes`; cho ví dụ có số (băm 1 khối, 4,1 ms so với B+-Tree 5 khối, 20,5 ms) và ứng dụng thực của chỉ mục băm.
- **Việc của sinh viên:** đếm khối trên hai đường của hình; nói vì sao 1 khối đủ cho truy vấn điểm.
- **Đối tượng trung tâm:** hình hai đường: B+-Tree 5 khối và $v\to h(v)\to$ 1 thùng.
- **Dữ kiện kế thừa:** `s02-16`, `s02-17b` (20,5 ms; 8,2 ms); mã 76766 của `s01-07`.
- **Sản phẩm; bằng chứng:** $h(76766)=0$, 1 khối, 4,1 ms.
- **Mặt trang:**
  - "**Đầu vào:** `takes` 400 khối; điều kiện $A=v$."
  - "**Đầu ra:** bản ghi có $A=v$ trong ≤ 10 ms."
  - "**Ứng dụng:** chỉ mục trong bộ nhớ; chỉ mục tạm của phép nối băm (hash join)."
- **Hình:** `hash-problem-slide.svg` (mới). Trái: đường B+-Tree gốc, mức 2, mức 3, lá, bản ghi, 5 ô đọc rời, nhãn "5 khối · 20,5 ms". Phải: $v=76766$, mũi tên "h(v) = 0", tới một thùng, ô "1 khối" tô đậm, nhãn "4,1 ms". Vạch "10 ms" dùng chung. Nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** `ID` $=76766$ có tổng chữ số 32, $32\bmod8=0$, nên nằm ở thùng 0: một lần đọc rời, 4,1 ms. B+-Tree trên `takes` đọc 5 khối khi bộ đệm rỗng (VD 12.15). Chỉ mục băm hợp với truy vấn điểm (DSC §14.5, tr. 659) và dùng rộng rãi cho chỉ mục tạm trong bộ nhớ khi xử lý phép nối băm (§24.5, tr. 1203; §15.5.5, tr. 712). Nguồn: ghi chú §1.3 (gạch đầu dòng thứ ba, T9), VD 12.15, VD 12.16, §3.1.
- **Quyết định:** viết lại (v5, T2; tác giả 2026-12-22): trang chỉ còn bài toán, ví dụ, ứng dụng; hình `hash-vs-tree-lanes` và bảng tính chất sang `s03-02b`; ứng dụng phép nối băm theo câu T9 của ghi chú §1.3.
- **Số đếm:** đo trên deck `7f41a9d` (bản cũ): 30; dự kiến v5 ≤ 28 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-10`. **Mục tiêu:** 3, 5.

#### `lec12-s03-01` — Thuật toán: băm tĩnh

- **Mạch / bước:** mạch 3, cải tiến 1 (băm tĩnh): ý tưởng và mã giả.
- **Mục đích:** nêu ý tưởng của băm so với B+-Tree bằng một số, định nghĩa và listing.
- **Việc của sinh viên:** chỉ ra dòng listing đọc thêm khối khi có chuỗi tràn.
- **Đối tượng trung tâm:** $n_B$ thùng, hàm $h$, chuỗi tràn.
- **Dữ kiện kế thừa:** B+-Tree đọc 5 khối trên `takes` (trang chi phí truy vấn điểm); hàm băm (CTDL, `s01-02`).
- **Sản phẩm; bằng chứng:** chạy listing ở `s03-02`.
- **Mặt trang:**
  - "Băm tính thẳng thùng chứa khóa: 1 khối khi không tràn, thay vì 5 khối của B+-Tree."
  - "**Định nghĩa.** Băm tĩnh (static hashing): $n_B$ thùng (bucket) **cố định**; khóa $v$ vào thùng $h(v)$; đầy thì nối thùng tràn (overflow bucket)."
  - `<pre>` một cột (9 dòng: TRA-BĂM-TĨNH 4 dòng, CHÈN-BĂM-TĨNH 5 dòng):

```
TRA-BĂM-TĨNH(v)
  tính h(v); đọc thùng h(v)
  đi theo chuỗi tràn, đọc từng khối:
    xuất mọi bản ghi có A = v
CHÈN-BĂM-TĨNH(bản ghi, v)
  tính h(v); đọc thùng h(v)
  đi theo chuỗi tràn tới khối cuối
  nếu khối cuối còn chỗ: đặt bản ghi vào đó
  ngược lại: nối thùng tràn mới, đặt bản ghi vào đó
```

- **Hình:** không (listing).
- **Mật độ trang listing:** một cột 9 dòng (≤ 14); thủ tục dài nhất 5 dòng; chữ ngoài `<pre>` khoảng 39 (trần 40).
- **Ghi chú diễn giả:** $h$ tính trong bộ nhớ; tra cứu đọc thùng và $c$ thùng tràn. Các thùng tràn nối sau thùng thành chuỗi tràn (overflow chain). TRA-BĂM-TĨNH đọc hết chuỗi vì khóa không duy nhất có thể nằm ở nhiều khối của chuỗi; khi $A$ là khóa chính có thể dừng ở bản ghi đầu (mục 14, B1). Số thùng chọn $n_B=(n_r/f_r)(1+d)$ với hệ số dự phòng $d>0$. Nguồn: ghi chú Đ 12.23, TL 12.24, VD 12.15; DSC §24.5.
- **Quyết định:** sửa (v41 `s04-01`): vòng rút gọn của cải tiến 1 (NT-DSFA-14); vòng 1 M3-12; vòng 2 W14, M3-18: câu ý tưởng đứng đầu, so với 5 khối của B+-Tree trên `takes`; định nghĩa rút gọn ("chuỗi tràn" xuống ghi chú diễn giả) để về trần 40 (v2 đếm thật khoảng 46).
- **Số đếm:** trước khoảng 46, sau khoảng 40 (chữ ngoài `<pre>`, trần 40; "trên `takes`" xuống ghi chú diễn giả); đo trên deck `270c7c2`: 38. **note-topic-id:** `lec-12-topic-10`. **Mục tiêu:** 3.

#### `lec12-s03-02` — Ví dụ: băm tĩnh theo mã giảng viên ▶

- **Mạch / bước:** mạch 3, cải tiến 1: chạy tay và chi phí (MĐ 12.25).
- **Mục đích:** chạy CHÈN-BĂM-TĨNH và TRA-BĂM-TĨNH trên VD 12.16; nêu chi phí $(1+c)(t_S+t_T)$ với tốt nhất, xấu nhất, kỳ vọng; thay số `takes`; cho thấy giới hạn của số thùng cố định.
- **Việc của sinh viên:** tính $h$ của một mã; đếm khối của hai lần tra.
- **Đối tượng trung tâm:** tám thùng, thùng 5 có chuỗi tràn.
- **Dữ kiện kế thừa:** mười hai mã (VD 12.1); listing `s03-01`.
- **Sản phẩm; bằng chứng:** $h(15151)=5$; 1 khối và 2 khối; $n_B=480$, kỳ vọng $20{,}8<25$; 100 000 bản ghi cho chuỗi 9 khối.
- **Mặt trang (khi hiện hết):**
  - lượt 5: $$\begin{aligned}&\underbrace{(1+c)}_{(1)}\,(\tB{t_S}+\tA{t_T}),\qquad1\le1+c\le\lceil n_r/f_r\rceil\\ &\texttt{takes}\colon\ n_B=400\cdot1{,}2=480;\quad10\,000/480\approx20{,}8<25\\ &n_r=100\,000\colon\ 100\,000/480\approx208{,}3;\quad\lceil208{,}3/25\rceil=9\end{aligned}$$
  - chú giải `.formula-legend`: "(1) thùng và $c$ thùng tràn"
  - lượt 5: "Tốt nhất 1 khối; xấu nhất một chuỗi; kỳ vọng $f_r/(1+d)$ bản ghi mỗi thùng."
- **Hình:** chồng lớp `static-hash-run-0..4.svg`. Lớp 0: tám ô thùng 0–7 xếp ngang, rỗng; nhãn trên mũi tên băm "h = tổng chữ số", "mod 8", nhãn góc "thùng: 2 bản ghi". Lớp 1: mười hai mã trong thùng của chúng, tổng chữ số ghi dưới mỗi mã (như "13" dưới 15151); thùng 4 rỗng và thùng 5 đầy cùng nhãn "lệch". Lớp 2: thùng tràn [58583, 98345] nối dưới thùng 5, viền đậm. Lớp 3: đường tới thùng 2, nhãn "22222: 1 khối". Lớp 4: đường tới thùng 5 rồi thùng tràn, nhãn "98345: 2 khối".
- **Fragment** (5 lượt):
  1. CHÈN-BĂM-TĨNH, *tính h(v)* cho 12 mã theo thứ tự tăng (lớp 1);
  2. CHÈN-BĂM-TĨNH, *đi theo chuỗi tràn*: thùng 5 đầy [15151, 33456], thùng tràn nối sau (lớp 2);
  3. TRA-BĂM-TĨNH(22222) (lớp 3);
  4. TRA-BĂM-TĨNH(98345) (lớp 4);
  5. dòng hiển thị chi phí và thay số, chú giải, dòng tên ba trường hợp.
- **Ghi chú diễn giả:** tổng chữ số: 10101 là 3, 12121 là 7, 15151 là 13, 22222 là 10, 32343 là 15, 33456 là 21, 45565 và 76543 là 25, 58583 và 98345 là 29, 76766 là 32, 83821 là 22. Tổng chữ số rải lệch (skew): thùng 4 rỗng, thùng 5 tràn ($c=1$); khi đó chi phí tiến về $\lceil n_r/f_r\rceil$ khối (NX 12.26). MĐ 12.25(a): phép chèn chỉ đặt bản ghi vào chuỗi của $h(v)$, nên tra cứu đúng. Dòng cuối: số thùng cố định khi tạo chỉ mục; bảng tăng lên 100 000 bản ghi mà vẫn 480 thùng thì chuỗi kỳ vọng dài 9 khối; băm lại phải đọc, ghi cả tệp. Nguồn: ghi chú VD 12.16, MĐ 12.25, VD 12.17, NX 12.26 và đoạn sau nó.
- **Quyết định:** gộp (v41 `s04-02`; VD 12.16 mới của ghi chú); vòng 1 M3-3; vòng 2 W5, M3-6, M3-7: dòng hiển thị lượt 5 thành khối `aligned` ba dòng (chi phí; `takes` 480 thùng, 20,8; 100 000 bản ghi, 9 khối); tên ba trường hợp trên mặt trang; nhãn "lệch" trên hình; câu "h: … mỗi thùng 2 bản ghi" rút gọn để bù; v3: câu này thành ba nhãn hình ở lớp 0 (đếm thật v2 khoảng 32).
- **Số đếm:** trước khoảng 32, sau khoảng 21 (trang có hình, trần 30); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-10`. **Mục tiêu:** 3.

#### `lec12-s03-02b` — Tính chất: băm cho truy vấn một khóa

- **Mạch / bước:** mạch 3, bước 4 (tính chất của băm) sau vòng rút gọn băm tĩnh (`s03-01`, `s03-02`) và trước ý tưởng băm mở rộng `s03-03` (T2).
- **Mục đích:** gom bốn tính chất của băm có ví dụ: hai tính chất cho truy vấn điểm, hai giới hạn (mất thứ tự, số thùng cố định) mở cải tiến băm mở rộng và giới hạn với truy vấn khoảng.
- **Việc của sinh viên:** ghép mỗi tính chất với số của `s03-02`; nói tính chất nào băm mở rộng sửa.
- **Đối tượng trung tâm:** bảng `Tính chất | Ví dụ` bốn hàng và ba làn đọc rời.
- **Dữ kiện kế thừa:** $h$, $n_B=8$, 480 thùng của `s03-01`, `s03-02`.
- **Mặt trang:** bảng (chuyển nguyên từ `s03-00b` của deck `7f41a9d`, cột "Ví dụ" theo F13):

  | Tính chất | Ví dụ |
  |---|---|
  | cùng khóa, cùng thùng | 76766: thùng 0 |
  | giả thiết băm đều | `takes`: $20{,}8<25$ |
  | mất thứ tự | 10101, 12121, 15151: 3, 7, 5 |
  | thùng cố định | mod 16: 7/12 dời |

- **Hình:** `hash-vs-tree-lanes-slide.svg` (chuyển từ `s03-00b` cũ): ba làn cùng tỉ lệ, mỗi ô một lần đọc rời 4,1 ms: "B+-Tree, đệm rỗng" 5 ô, 20,5 ms; "B+-Tree, đệm 3 mức" 2 ô, 8,2 ms; "Băm" 1 ô, 4,1 ms, nhãn "76766: thùng 0"; vạch nét đứt 10 ms.
- **Ghi chú diễn giả:** băm đều: 10 000 bản ghi trên 480 thùng, trung bình 20,8, dưới sức chứa 25. Ba mã liền nhau rơi vào thùng 3, 7, 5, nên không có thùng kế tiếp theo khóa. Số thùng cố định: 100 000 bản ghi làm chuỗi tràn dài 9 khối; đổi $n_B$ từ 8 thành 16 thì 7 trong 12 mã đổi thùng. Nguồn: ghi chú §3.1 (Đ 12.23, VD 12.16, 12.17, NX 12.26), §3.4 (NX 12.31).
- **Quyết định:** thêm (v5, T2; tác giả 2026-12-22): tính chất đặt sau khi sinh viên đã có $h$ và $n_B$, đúng thứ tự bài toán → ví dụ → tính chất của NT-DSFA-14.
- **Số đếm:** dự kiến ≤ 30 (trang có hình, trần 30; bảng của `s03-00b` cũ đo 30). **note-topic-id:** `lec-12-topic-10`. **Mục tiêu:** 3. **Bài tập:** 12.11.

#### `lec12-s03-03` — Thùng đầy thì thêm một bit để chia

- **Mạch / bước:** mạch 3, cải tiến 2 (băm mở rộng): bước 5, ý tưởng, trên ví dụ ba lần chèn đầu; tiêu đề dạng câu (E1 = B).
- **Mục đích:** cho thấy băm lại cả tệp đắt (800 lần truyền) còn một lần tách rẻ (3); nêu ý tưởng chọn thùng bằng $g$ bit đầu và dùng thêm một bit khi thùng đầy.
- **Việc của sinh viên:** đọc bit đầu của Srinivasan, Wu, Mozart trên dải bit và chia thùng.
- **Đối tượng trung tâm:** ba trạng thái $g=0$, thùng đầy, $g=1$.
- **Dữ kiện kế thừa:** bảng giảng viên; tính chất "số thùng cố định" (`s03-00b`, `s03-02`).
- **Sản phẩm; bằng chứng:** trạng thái $g=1$: mục 0 trỏ [Mozart], mục 1 trỏ [Srinivasan, Wu].
- **Mặt trang:**
  - "Băm mở rộng (extendable hashing): chọn thùng bằng $\tC{g}$ bit đầu của $h(v)$."
  - $$\underbrace{2}_{(1)}\cdot\underbrace{400}_{(2)}=800\ \gg\ \underbrace{1}_{(3)}+\underbrace{2}_{(4)}=3$$
  - chú giải `.formula-legend`: "(1) đọc, ghi · (2) khối · (3) đọc · (4) ghi"
- **Hình:** `extendable-hash-step1-slide.svg`: dải bảy khoa với bốn bit đầu, bit đầu tách bằng khoảng trắng (Biology 0 010, Comp. Sci. 1 111, Elec. Eng. 0 100, Finance 1 010, History 1 100, Music 0 011, Physics 1 001); nhãn "khóa: dept_name", "h không đổi", "thùng: 2 bản ghi". Ba trạng thái từ trái sang phải: $g=0$, một mục trỏ thùng [Srinivasan (Comp. Sci.), Wu (Finance)]; Mozart (Music) tới, thùng viền đậm, nhãn "thùng đầy"; nhãn "thêm 1 bit": $g=1$, mục 0 trỏ [Mozart], mục 1 trỏ [Srinivasan, Wu], hai thùng có độ sâu cục bộ 1. Dải bit dùng lại trên hình của `s03-04`, `s03-06`, `s03-07`.
- **Bản v5:** ba trạng thái của hình hiện dần ($g=0$; thùng đầy; thêm 1 bit), một lớp mỗi lượt (T2; ngoại lệ P7 cho `s03-03`, tác giả 2026-12-22); dòng hiển thị $800\gg3$ và chú giải hiện sẵn. **Fragment** (3 lượt): lớp ①, ②, ③ của `extendable-hash-step1` (tách thành chồng lớp `-run-0..2`). Không `data-handrun`.
- **Ghi chú diễn giả:** băm lại cả tệp với số thùng mới đọc và ghi mọi khối: $2\cdot400$ lần truyền trên `takes`. Một lần tách đọc 1 thùng, ghi 2 thùng. Hàm $h$ giữ nguyên; bảng địa chỉ chỉ nhân đôi khi cần, bằng cách chép con trỏ. Băm theo khoa, không theo mã như trang trước; ba giảng viên Comp. Sci. cùng giá trị băm, điều dùng ở lần chèn Brandt. Lúc đầu $g=0$, một mục; Mozart gặp thùng đầy, dùng thêm 1 bit: bit đầu 1 sang thùng mới, bit đầu 0 ở lại cùng Mozart. Nguồn: ghi chú §3.2 (đoạn dẫn, VD 12.18, MĐ 12.30); DSC Hình 24.9, tr. 1198.
- **Quyết định:** sửa (v41 `s04-03`); vòng 1 M3-4, M3-9; vòng 2 W6, M3-8. Deck `270c7c2` (vòng rà deck mạch 3): tiêu đề "Ví dụ: …" đổi thành câu ý tưởng (trang là bước 5, ví dụ chỉ minh họa); câu dẫn còn vế "chọn thùng bằng $g$ bit đầu", vế "thêm một bit" lên tiêu đề; dòng hiển thị có bốn thừa số đánh dấu thay hai cụm; $g$ tô `\tC` (mục 2, ngoại lệ màu của mạch 3); nhãn "h không đổi" thêm vào hình.
- **Số đếm:** trước khoảng 30, sau khoảng 29 (v3); đo trên deck `270c7c2`: 22 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-04` — Độ sâu toàn cục và độ sâu cục bộ ▶

- **Mạch / bước:** mạch 3, cải tiến 2: định nghĩa làm rõ ý tưởng; listing TRA-BẢNG và chạy tay một lần tra (NT-DSFA-14 bước 6).
- **Mục đích:** phát biểu Đ 12.27 (phần cấu trúc), gồm nghĩa của $g_j$; listing TRA-BẢNG; tra một khóa.
- **Việc của sinh viên:** đếm số mục trỏ tới mỗi thùng trên hình; lấy tiền tố của Wu.
- **Đối tượng trung tâm:** bảng $2^{\tC{g}}$ mục, thùng có $\tD{g_j}$.
- **Mặt trang:**
  - "Bảng địa chỉ thùng (bucket address table): $2^{\tC{g}}$ mục; $\tC{g}$: độ sâu toàn cục (global depth). Độ sâu cục bộ (local depth) $\tD{g_j}$ của thùng $j$: số bit đầu chung."
  - `<pre>`:

```
TRA-BẢNG(v)                 ▷ h(v) dài 32 bit
  π ← g bit đầu của h(v)    ▷ lấy tiền tố
  trả thùng của mục π
```

- **Hình:** chồng lớp `extendable-hash-depths-run-0..1.svg` (từ `extendable-hash-depths-slide.svg`). Lớp 0: trạng thái $g=2$ của VD 12.19, ngay sau nhân đôi khi chèn Einstein: bốn mục 00, 01, 10, 11; mục 00, 01 trỏ [Mozart], nhãn "$g_j=1$", "tiền tố 0", "2 mục"; mục 10, 11 trỏ [Srinivasan, Wu], nhãn "$g_j=1$", "tiền tố 1", "2 mục"; nhãn "$g=2$"; chú thích dưới hình "sau nhân đôi, chèn Einstein"; dải bit của `s03-03`. Lớp 1: TRA-BẢNG(Wu): dải bit tô "10" của Finance 1010, mục 10 viền đậm, đường tới [Srinivasan, Wu], nhãn "π = 10".
- **Fragment** (1 lượt): lớp 1.
- **Ghi chú diễn giả:** độ sâu cục bộ là số bit đầu chung của các mục trỏ tới thùng, gọi là tiền tố của thùng. Trạng thái này được chọn vì có $g_j<g$: mỗi thùng có $2^{2-1}=2$ mục. Bảng nằm trong bộ nhớ, nên TRA-BẢNG không đọc khối; $g=0$ thì bảng có một mục, chỉ số 0. Trạng thái cuối của VD 12.18 ($g=1$, hai thùng $g_j=1$, mỗi thùng một mục) cũng thỏa định nghĩa. Ba điều kiện (I1)–(I3) phát biểu ở `s03-09`, nơi chúng là bất biến của phép chèn. Nguồn: ghi chú Đ 12.27, TL 12.28, VD 12.18, 12.19.
- **Quyết định:** sửa (v41 `s04-04`); vòng 1 M3-1, K22; vòng 2 M3-1, M3-21: nghĩa của $g_j$ ("số bit đầu chung") trở lại mặt trang; nhãn "tiền tố 0", "tiền tố 1" trên hình; nhãn "Định nghĩa." bỏ để trang về trần 30. Dòng "Trực quan." về $2^{g-g_j}$ ở `s03-05`.
- **Số đếm:** trước khoảng 30, sau khoảng 30 (trang có hình, trần 30); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-05` — Thuật toán: chèn vào bảng băm mở rộng

- **Mạch / bước:** mạch 3, cải tiến 2: mã giả.
- **Mục đích:** listing đủ bước của CHÈN-MỞ-RỘNG và hai thủ tục con; lý do vòng lặp dừng; vai trò của $2^{g-g_j}$.
- **Việc của sinh viên:** chỉ ra khi nào bảng nhân đôi và khi nào chỉ tách thùng.
- **Mặt trang:**
  - "**Đầu vào:** cấu trúc hợp lệ, khóa $v$. **Đầu ra:** vẫn hợp lệ, có thêm $v$."
  - hai cột `<pre>` (CHÈN-MỞ-RỘNG 12 dòng | NHÂN-ĐÔI-BẢNG 4 dòng và TÁCH-THÙNG 7 dòng):

```
CHÈN-MỞ-RỘNG(bản ghi, v)
  lặp:
    j ← TRA-BẢNG(v); đọc thùng j
    nếu j có < fᵣ bản ghi:        ▷ chèn khi còn chỗ
      chèn vào j; ghi j; dừng
    ▷ cùng giá trị băm: thêm bit cũng không tách được
    nếu gⱼ = 32 hoặc mọi bản ghi của j  ▷ kiểm luật dừng
        cùng giá trị băm 32 bit với v:
      đặt vào khối cuối chuỗi tràn của j,
        nối thùng tràn khi đầy; dừng
    nếu gⱼ = g: NHÂN-ĐÔI-BẢNG()
    TÁCH-THÙNG(j)                 ▷ rồi thử lại
```

```
NHÂN-ĐÔI-BẢNG()
  thay mỗi mục π′ bằng π′0, π′1,
    cùng trỏ tới thùng của π′
  g ← g + 1
TÁCH-THÙNG(j)
  β ← gⱼ + 1; tạo thùng mới z
  trong 2^(g − gⱼ) mục liên tiếp trỏ tới j,
    nửa sau trỏ tới z
  gⱼ ← β; độ sâu của z ← β
  bản ghi của j có bit β bằng 1: sang z
  chuỗi tràn của j, nếu có, đi theo bản ghi
```

  - dưới hai cột: "**Dừng:** mỗi lần *thử lại*, $\tD{g_j}$ tăng 1, tối đa 32."
  - "**Trực quan.** $2^{\tC{g}-\tD{g_j}}$ mục trỏ tới thùng: hơn một thì tách ngay, một thì nhân đôi trước."
- **Hình:** không (listing).
- **Mật độ trang listing:** cột trái 12, cột phải 11 dòng (≤ 14); thủ tục dài nhất CHÈN-MỞ-RỘNG 12 dòng (≤ 20); chữ ngoài `<pre>` khoảng 38 (trần 40).
- **Ghi chú diễn giả:** luật dừng tránh lặp vô hạn khi mọi bản ghi cùng giá trị băm: tách theo bit nào cũng không chia được chúng. Sau TÁCH-THÙNG, thùng nhận tiền tố của $v$ có độ sâu $\beta=g_j+1$; giá trị băm dài 32 bit, nên sau nhiều nhất $32-g_j$ lần thử lại, $g_j=32$ và luật dừng chạy. Thùng $j$ có $2^{g-g_j}$ mục liền nhau (I2): $g_j<g$ thì có ít nhất 2 mục, chia được mà không đổi $g$; $g_j=g$ thì chỉ một mục, phải nhân đôi trước. Nhân đôi chỉ chép con trỏ, không đọc ghi khối. "Cấu trúc hợp lệ" là cấu trúc thỏa (I1)–(I3) (`s03-09`). Nguồn: ghi chú TL 12.28 (phần "Dừng"), Đ 12.27.
- **Quyết định:** sửa (v41 `s04-05`): listing đủ bước (NT-DSFA-14 bước 6); vòng 1 M3-2, K2; vòng 2 M3-1, M3-2: "Đầu vào: cấu trúc hợp lệ" theo TL 12.28; "Trực quan." theo số mục $2^{g-g_j}$; chú thích lý do luật dừng thành một dòng `▷` trong `<pre>` (không đếm); "Đầu vào", "Dừng" rút gọn để về trần (v2 đếm thật khoảng 50).
- **Số đếm:** trước khoảng 50, sau khoảng 38 (chữ ngoài `<pre>`, trần 40); đo trên deck `270c7c2`: 27. **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-06` — Ví dụ: chèn Einstein, El Said, Gold ▶

- **Mạch / bước:** mạch 3, cải tiến 2: chạy tay ngay sau listing.
- **Mục đích:** chạy hai lần nhân đôi, hai lần tách và một lần chèn thẳng; kiểm luật dừng ở mỗi thùng đầy.
- **Việc của sinh viên:** trước mỗi lượt, nói thủ tục kế được gọi và $\tC{g}$, $\tD{g_j}$.
- **Đối tượng trung tâm:** bảng địa chỉ qua $g=1,2,3$.
- **Dữ kiện kế thừa:** trạng thái cuối `s03-03`; listing `s03-05`.
- **Sản phẩm; bằng chứng:** trạng thái sau Gold: $g=3$; mục 100 trỏ [Einstein, Gold], 101 trỏ [Wu], 110 và 111 trỏ [Srinivasan, El Said], 000–011 trỏ [Mozart].
- **Mặt trang (khi hiện hết):** hai cột: trái là chữ, phải là hình.
  - hiện sẵn, cột trái: "Từ $\tC{g}=1$: mục 0 trỏ tới [Mozart], mục 1 trỏ tới [Srinivasan, Wu]."
  - "Chèn Einstein (Physics), El Said (History), Gold (Physics)."
  - phần còn lại trên hình; $\tC{g}$ và $\tD{g_j}$ trên hình dùng màu `term-c`, `term-d` kèm chữ "g", "g_j" (NT32).
- **Hình:** chồng lớp `extendable-run-a-0..6.svg`, bốn hàng trạng thái xếp dọc, mỗi hàng là bảng địa chỉ và các thùng, nhãn thủ tục ≤ 5 âm tiết ở đầu hàng; thùng đang xét viền đậm kèm nhãn "đầy" (không dùng viền đỏ); bit đang xét đóng khung trên dải bit. Hàng A: $g=1$ (lớp 0). Hàng B: Einstein, $g=2$ (lớp 1–3). Hàng C: El Said (lớp 4). Hàng D: Gold, $g=3$ (lớp 5–6). Lớp sau chỉ thêm vào hàng của nó; mũi tên mục bị đổi đích được gạch ngang, không xóa.
- **Fragment** (6 lượt):
  1. hàng A, Einstein, TRA-BẢNG: mục 1, thùng [Srinivasan, Wu] đầy, $g_j=g=1$; *kiểm luật dừng*: Physics khác Comp. Sci., Finance, không dừng; nhãn "đầy";
  2. hàng B, NHÂN-ĐÔI-BẢNG: $g=2$; mục 00, 01 trỏ [Mozart]; mục 10, 11 trỏ [Srinivasan, Wu];
  3. hàng B, TÁCH-THÙNG theo bit 2: mục 10 trỏ [Wu], mục 11 trỏ [Srinivasan], $g_j=2$; *thử lại*: [Wu, Einstein];
  4. hàng C, El Said, TRA-BẢNG 11, *chèn khi còn chỗ*: [Srinivasan, El Said];
  5. hàng D, Gold, TRA-BẢNG 10: [Wu, Einstein] đầy, $g_j=g=2$; *kiểm luật dừng*: Wu khác khoa, không dừng (nhãn "Wu khác khoa"); NHÂN-ĐÔI-BẢNG: $g=3$;
  6. hàng D, TÁCH-THÙNG theo bit 3: mục 100 trỏ [Einstein], 101 trỏ [Wu]; *thử lại*: [Einstein, Gold].
- **Ghi chú diễn giả:** bốn bit đầu: Physics 1001, History 1100, Finance 1010. Ở lượt 5, Gold và Einstein cùng khoa Physics, cùng giá trị băm, nhưng Wu (Finance) khác, nên luật dừng không chạy và thùng còn chia được: bit 3 của Wu (1010) là 1, của Einstein (1001) là 0. Sau lượt 5, mục 000–011 trỏ [Mozart] ($g_j=1$, $2^{3-1}=4$ mục), mục 110, 111 trỏ [Srinivasan, El Said] ($g_j=2$, 2 mục): số mục đúng $2^{g-g_j}$. Nguồn: ghi chú VD 12.19 và lời giải bước Gold; DSC tr. 1199–1201, Hình 24.11–24.14.
- **Quyết định:** sửa (v41 `s04-06`); vòng 1 M3-7, K14, K18; vòng 2 M3-5, M3-14: bốn hàng trạng thái thay sáu (mỗi hàng đủ cao để đọc ở 1600×900), lượt 2–3 và 5–6 cùng hàng; lượt 5 kiểm luật dừng có lý do "Wu khác khoa".
- **Số đếm:** khoảng 23 (trang có hình, trần 30); đo trên deck `270c7c2`: 12. **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-07` — Ví dụ: chèn Katz, Brandt và Kim ▶

- **Mạch / bước:** mạch 3, cải tiến 2: chạy tay tiếp; câu hỏi của mạch (NT33).
- **Mục đích:** phân biệt tách không nhân đôi ($g_j<g$) với luật dừng (cùng giá trị băm); chạy tới hết VD 12.19 (Kim, tách lệch rồi thử lại).
- **Việc của sinh viên:** chọn phương án cho Katz; nói vì sao Brandt vào thùng tràn; dự đoán thùng của Kim.
- **Đối tượng trung tâm:** thùng của mục 110, 111 khi $g=3$; thùng [Mozart, Crick] khi chèn Kim.
- **Dữ kiện kế thừa:** trạng thái sau Gold (`s03-06`).
- **Sản phẩm; bằng chứng:** chọn "tách thùng", vì $g_j=2<3$; trạng thái cuối tám mục, sáu thùng, một thùng tràn.
- **Mặt trang (khi hiện hết):** hai cột, chữ trái, hình phải.
  - hiện sẵn: "Chèn Katz, mã 1111."
  - hiện sẵn: "**Câu hỏi:** CHÈN-MỞ-RỘNG làm gì: nhân đôi bảng, tách thùng, nối thùng tràn hay chèn thẳng?"
  - lượt 3: "**Lời giải:** tách thùng, vì $\tD{g_j}<\tC{g}$: $2<3$."
  - lượt 4: "Chèn Brandt."
- **Hình:** chồng lớp `extendable-run-b-run-0..6.svg`; dải bit của `s03-03`.
  - Lớp 0: trạng thái sau Gold: $g=3$; 000–011 trỏ [Mozart] ($g_j$ 1, 4 mục); 100 trỏ [Einstein, Gold]; 101 trỏ [Wu]; 110, 111 trỏ [Srinivasan, El Said] ($g_j$ 2, 2 mục); Katz nét đứt chờ bên trái mục 111.
  - Lớp 1: bit 111 của Comp. Sci. viền đậm; mũi tên Katz tới mục 111 và thùng [Srinivasan, El Said], nhãn "đầy" (chưa lộ $g_j$ so với $g$).
  - Lớp 2: bit 3 của History và Comp. Sci. viền đậm; 110 trỏ [El Said], 111 trỏ [Srinivasan], nhãn "$g_j=3$"; thẻ "tách" trên ô Katz.
  - Lớp 3: Katz vào [Srinivasan, Katz].
  - Lớp 4: Califieri, Singh, Crick chữ xám vào [El Said, Califieri], [Wu, Singh], [Mozart, Crick], nhãn "chèn thẳng"; Brandt tới 111, thùng đầy, nhãn "cùng giá trị băm", "bit nào cũng trùng"; thùng tràn [Brandt] nối dưới 111; nhãn "8 mục, 5 thùng".
  - Lớp 5: Kim (Elec. Eng.), mã 0100, tới mục 010; thùng [Mozart, Crick] viền đậm, nhãn "đầy".
  - Lớp 6: thẻ "tách"; bit 2 của Elec. Eng., Music, Biology viền đậm; 000, 001 trỏ [Mozart, Crick], 010, 011 trỏ [Kim], $g_j$ 2; nhãn "Mozart, Crick: ở lại", "Kim: bit 2 = 1", "tách lệch: thùng rỗng, thử lại"; nhãn "8 mục, 6 thùng".
- **Fragment** (5 lượt, `data-handrun`): lớp 1; lớp 2, lớp 3 và dòng "Lời giải:"; lớp 4 và dòng "Chèn Brandt."; lớp 5; lớp 6.
- **Ghi chú diễn giả:** phương án sai và hiểu nhầm của chúng: "nhân đôi bảng" coi mọi thùng đầy đều làm bảng nhân đôi; "nối thùng tràn" nghĩ Srinivasan cùng khoa nên Katz vào chuỗi tràn, nhưng El Said khác giá trị băm nên thùng còn chia được; "chèn thẳng" quên thùng đầy. Califieri (History 1100), Singh (Finance 1010), Crick (Biology 0010) đều vào thùng còn chỗ. Brandt tới thùng 111 đầy; ba bản ghi Comp. Sci. cùng giá trị băm 32 bit, nên luật dừng nối thùng tràn. Kim (0100) chèn sau: [Mozart, Crick] đầy với $g_j=1<3$, TÁCH-THÙNG theo bit 2, mục 010, 011 trỏ thùng mới nhận Kim. Nguồn: ghi chú §3.2 (VD 12.19, đoạn năm bản ghi còn lại); DSC tr. 1201–1202, Hình 24.15–24.16.
- **Quyết định:** gộp (v41 `s04-07`, `s04-08`, `s04-08b`): câu hỏi là một bước của ví dụ (NT33, E9); vòng 1 M3-8, K20; vòng 2 M3-4, M3-20. Deck `270c7c2` (vòng rà deck mạch 3): lần chèn Kim (tách lệch, thử lại) lên hình ở lớp 5–6 thay vì chỉ ở ghi chú diễn giả, nên tiêu đề thêm "và Kim" và nhãn cuối là "8 mục, 6 thùng" (mục 12 mục 13 cập nhật); bốn phương án viết liền trong câu hỏi.
- **Số đếm:** trước khoảng 35, sau khoảng 30 (v3); đo trên deck `270c7c2`: 29 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-08` — Cài đặt băm mở rộng

- **Mạch / bước:** mạch 3, cải tiến 2: bước 7 (cài đặt).
- **Mục đích:** nêu bốn điểm cần lưu ý khi viết `bam_mo_rong.py`, mỗi điểm đối chiếu được với một dòng mã của ghi chú §3.3 và một bước của listing `s03-05`; mã ở ghi chú (khối thu gọn) và gói thực hành, không trên mặt trang (NT-DSFA-14 bước 7).
- **Việc của sinh viên:** ghép mỗi điểm với một bước của listing `s03-05` (TRA-BẢNG, NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG, *kiểm luật dừng*).
- **Đối tượng trung tâm:** điểm cần lưu ý khi cài đặt, bảng `Hàm | Điểm cần lưu ý` bốn hàng.
- **Dữ kiện kế thừa:** listing `s03-05`; chạy tay `s03-06`, `s03-07` (luật dừng ở lần chèn Brandt).
- **Mặt trang:** bảng (mỗi ô ≤ 6 chữ, tránh `CELL6`; mã trong ô viết bằng `<code>`):

  | Hàm | Điểm cần lưu ý |
  |---|---|
  | `tra_bang` | $g=0$: tiền tố rỗng, trả mục 0 |
  | `nhan_doi_bang` | mục $i$ thành $2i$, $2i+1$ |
  | `tach_thung` | nửa sau từ `dau + so_muc // 2`; bit $\beta$: `chuoi[beta - 1]` |
  | `chen_mo_rong` | luật dừng so cả giá trị băm |

- **Hình:** không (bảng).
- **Ghi chú diễn giả:** thùng là từ điển `ban_ghi`, `tran`, `g_j`; tiền tố là $g$ ký tự đầu của $h(v)$ viết thành chuỗi `so_bit` bit, $g=0$ cho chuỗi rỗng nên phải trả mục 0. Nhân đôi chỉ chép con trỏ: mục ở vị trí $i$ thành hai mục $2i$, $2i+1$, không đọc ghi khối nào. Các mục trỏ tới $j$ bắt đầu ở `dau = bang.index(j)`, có $2^{g-g_j}$ mục; nửa sau bắt đầu từ `dau + so_muc // 2`. Bit $\beta$ là `chuoi[beta - 1]` vì chuỗi đánh chỉ số từ 0. `tach_thung` chuyển chuỗi tràn theo bản ghi khi thùng mới nhận bản ghi, rồi ghi 2 thùng. `chen_mo_rong` so cả giá trị băm, không chỉ $g$ bit đầu; thiếu luật dừng thì ba bản ghi Comp. Sci. làm vòng lặp tách mãi. Mã đầy đủ ở ghi chú §3.3 và tệp `bam_mo_rong.py`. Nguồn: ghi chú §3.3 (đoạn dẫn; `tra_bang`, `chen_mo_rong`, `nhan_doi_bang`, `tach_thung`).
- **Quyết định:** thêm (kế hoạch `s03-08`); vòng 1 M3-10, K5, V30; vòng 2 M3-15. Deck `270c7c2` đặt mã `tach_thung` lên mặt trang, lệch NT-DSFA-14 bước 7; điều phối viên chấp nhận N9 (2026-12-22): bản sửa cuối trở lại "điểm cần lưu ý khi cài đặt", mã ở ghi chú và gói thực hành. Bốn điểm lấy từ đoạn dẫn và chú thích mã §3.3 (`g = 0: chỉ có mục 0`, `pi'0 và pi'1`, `nửa sau trỏ tới z`, `kiểm luật dừng`); điểm chuỗi tràn đi theo bản ghi xuống ghi chú diễn giả để giữ bốn hàng.
- **Số đếm:** deck `270c7c2` (mã): 0; dự kiến sau bản sửa khoảng 25 (trần 40). **note-topic-id:** `lec-12-topic-12`. **Mục tiêu:** 3.

#### `lec12-s03-09` — Tính đúng: băm mở rộng

- **Mạch / bước:** mạch 3, cải tiến 2: bất biến và cách giữ (MĐ 12.29).
- **Mục đích:** phát biểu (I1)–(I3) như bất biến; cho thấy mỗi thủ tục giữ chúng, theo chứng minh MĐ 12.29; một phi ví dụ của (I3).
- **Việc của sinh viên:** đọc từng ô; kiểm (I2) trên [Mozart] qua ba giá trị của $g$.
- **Đối tượng trung tâm:** bảng `Bất biến | chèn, luật dừng | NHÂN-ĐÔI-BẢNG | TÁCH-THÙNG | Phi ví dụ` (loại bảng so sánh của NT17, trần 60).
- **Mặt trang:**
  - bảng:

    | Bất biến | chèn, dừng | NHÂN-ĐÔI-BẢNG | TÁCH-THÙNG | Phi ví dụ |
    |---|---|---|---|---|
    | (I1) $\tD{g_j}\le\tC{g}$ | giữ | $g$ tăng | $\beta\le g$ | |
    | (I2) $2^{\tC{g}-\tD{g_j}}$ mục liên tiếp | giữ | mỗi mục thành hai | hai nửa | |
    | (I3) bản ghi mang tiền tố; tràn: đầy, cùng băm | đúng tiền tố | không dời | theo bit $\beta$; tràn theo bản ghi | 0: [Srinivasan], 1: [Mozart, Wu] |

  - $$[\text{Mozart}],\ \tD{g_j}=1\colon\quad2^{1-1}=1,\quad2^{2-1}=2,\quad2^{3-1}=4$$
  - "**Trực quan.** $\tC{g}$ bit đầu chọn mục; thùng chỉ xét $\tD{g_j}$ bit đầu."
- **Hình:** không; bảng thay hình `extendable-hash-proof-slide.svg` (NT30).
- **Ghi chú diễn giả (ý chứng minh theo thủ tục, MĐ 12.29):** khởi tạo $g=g_j=0$, một mục; *chèn khi còn chỗ*: mục $\pi$ trỏ tới $j$, nên $h(v)$ mang tiền tố của $j$; luật dừng chỉ thêm bản ghi cùng giá trị băm vào thùng đầy, nên vế sau của (I3) giữ; NHÂN-ĐÔI-BẢNG: mỗi mục thành hai mục liền nhau, $g$ tăng, $g_k$ giữ nguyên, không bản ghi nào di chuyển; TÁCH-THÙNG chạy khi $g_j<g$, nên có ít nhất 2 mục; nửa đầu bit $\beta$ bằng 0 giữ $j$, nửa sau sang $z$; bản ghi theo bit $\beta$; chuỗi tràn có cùng giá trị băm nên đi một phía. Kết luận: tra cứu đúng. Dòng Mozart: số mục trỏ tới [Mozart] khi $g=1,2,3$. Phi ví dụ (câu sau Đ 12.27): [Srinivasan] ở mục 0 và [Mozart, Wu] ở mục 1 chỉ hỏng (I3); tra Mozart đọc mục 0, gặp [Srinivasan], báo không có. Phản ví dụ bỏ NHÂN-ĐÔI-BẢNG ở câu hỏi của `s03-11`. Nguồn: ghi chú Đ 12.27, MĐ 12.29 và chứng minh, §3.3.
- **Quyết định:** gộp (v41 `s04-04b`, `s04-09`); vòng 1 M3-5, G19, K16; vòng 2 M3-16, W20: vế sau của (I3) ("tràn: đầy, cùng băm") và ô TÁCH-THÙNG "tràn theo bản ghi"; cột "Phi ví dụ" với trạng thái hỏng (I3) của ghi chú; "Nhắc lại:" của v2 gộp vào dòng "Trực quan." để trang giữ trần 60.
- **Số đếm:** trước khoảng 62 (đếm lại v3), sau khoảng 60 (bảng so sánh, trần 60); đo trên deck `270c7c2`: 49. **note-topic-id:** `lec-12-topic-12`. **Mục tiêu:** 3.

#### `lec12-s03-10` — Chi phí: băm mở rộng và truy vấn khoảng

- **Mạch / bước:** mạch 3, cải tiến 2: độ phức tạp (MĐ 12.30); giới hạn của cả hai cách băm (NX 12.31), đầu ra cho mạch 4.
- **Mục đích:** đếm I/O theo bước, tốt nhất và mỗi lần thử lại của phép chèn; cho thấy băm không có thùng kế theo thứ tự khóa.
- **Việc của sinh viên:** tính $4+480\cdot0{,}1$ và so với 44 ms.
- **Mặt trang:**
  - "**Mô hình:** bảng $2^{\tC{g}}$ mục trong bộ nhớ."
  - bảng chi phí:

    | Bước | Khối | Bộ nhớ |
    |---|---|---|
    | tra cứu | 1 đọc; có tràn: $1+c$ | — |
    | chèn không tách | 1 đọc, 1 ghi | — |
    | mỗi lần thử lại | 1 đọc, 2 ghi | $\le f_r$ bản ghi |
    | mỗi NHÂN-ĐÔI-BẢNG | 0 | $2^{g+1}$ mục |
    | số lần thử lại | $\le32-\tD{g_j}$ | |

  - $$[10\,000,20\,000]\colon\ 10101\mapsto3,\ 12121\mapsto7,\ 15151\mapsto5;\qquad\tB{4}+480\cdot\tA{0{,}1}=52>44\ \text{ms}$$
  - "Không thùng kế theo khóa: khoảng đọc cả 480 thùng."
  - "**Kết luận:** băm chủ yếu dùng cho chỉ mục trong bộ nhớ."
- **Hình:** không (bảng chi phí).
- **Bản v5:** ô bộ nhớ của hàng NHÂN-ĐÔI-BẢNG thành "$2^{g+1}$ mục; $f_r+1$ khóa chung $k$ bit: $\ge2^{k+1}$" (T12, ghi chú đoạn sau MĐ 12.30); chú giải rút còn "(2) 480 thùng liền" để bù chữ; giữ ≤ 48 (bảng chi phí, trần 60). Không bù được thì câu T12 xuống ghi chú diễn giả.
- **Ghi chú diễn giả:** tốt nhất: chèn không tách, 1 đọc, 1 ghi; mỗi lần thử lại gồm một TÁCH-THÙNG (băm lại nhiều nhất $f_r$ bản ghi, ghi 2 thùng) và một lần đọc lại thùng; $g_j$ tăng 1 mỗi lần, nên nhiều nhất $32-g_j$ lần (dòng "Dừng" của TL 12.28). Ghi chú không phân tích trường hợp trung bình; với hàm băm đều, phần lớn lần chèn không tách. Có chuỗi tràn của luật dừng thì tra cứu đọc $1+c$ khối như băm tĩnh. Ba mã có tổng chữ số 3, 7, 13. Băm nhanh hơn B+-Tree cho truy vấn điểm ($4{,}1$ so với $20{,}5$ ms, hay $8{,}2$ ms có bộ đệm), nhưng chỉ cho một điều kiện $A=v$; truy vấn khoảng dùng B+-Tree, đi dọc chuỗi lá; mạch 4 xét nhiều điều kiện. Phần lớn hệ cơ sở dữ liệu không dùng chỉ mục băm trên đĩa vì truy vấn khoảng. Nguồn: ghi chú MĐ 12.30, TL 12.28, NX 12.31, §1.3; DSC §24.5, tr. 1203.
- **Quyết định:** thêm (kế hoạch `s03-10`); vòng 1 M3-6; vòng 2 M3-9, M3-10, M3-12, M3-13, W7: cột "Trong bộ nhớ"; hàng tra cứu có chuỗi tràn; hàng "mỗi lần thử lại" và "số lần thử lại" (MĐ 12.30 cùng dòng "Dừng"); trường hợp trung bình ở ghi chú diễn giả; câu 52 ms nối với kết luận về chỉ mục trong bộ nhớ (không dùng nhãn "Trong hệ thật:"); ba mã chuyển vào dòng hiển thị. Không vẽ hình (W7): trang dưới trần 60 với dòng hiển thị.
- **Số đếm:** trước khoảng 62 (đếm lại v3), sau khoảng 60 (bảng chi phí, trần 60); đo trên deck `270c7c2`: 48. **note-topic-id:** `lec-12-topic-12`, `-13`. **Mục tiêu:** 3, 5.

#### `lec12-s03-11` — Bài tập: bảng băm tĩnh trên nhiều dải khối và luật nhân đôi

- **Mạch / bước:** mạch 3, bước 10.
- **Mặt trang:**
  - "Hệ chỉ cấp được $C$ khối liên tiếp mỗi lần; bảng băm tĩnh lớn gấp nhiều lần $C$ khối." "**Câu hỏi (Bài tập 12.3):**" "(a) đề xuất cách cài đặt bảng băm;" "(b) vì sao truy cập một thùng vẫn hiệu quả?"
  - "**Câu hỏi:** bỏ NHÂN-ĐÔI-BẢNG; chèn Einstein, TÁCH-THÙNG chuyển mục duy nhất sang thùng mới: bất biến nào hỏng?"
- **Hình:** không.
- **Ghi chú diễn giả:** Bài tập 12.3, gợi ý của ghi chú: tính khối chứa thùng $j$ từ $j$ và $C$; xét cần lưu thêm gì. Lời giải: $\lceil n_B/C\rceil$ dải và một bảng dải gồm địa chỉ khối đầu, giữ trong bộ nhớ; thùng $j$ ở khối $a_{\lfloor j/C\rfloor}+(j\bmod C)$, vẫn đọc 1 khối; với $n_B=480$, $C=100$: 5 dải, thùng 237 ở khối $a_2+37$. Câu thứ hai là câu hỏi tự kiểm tra 1 của §3.3: thùng [Srinivasan, Wu] có $g_j=g=1$ và một mục; `so_muc // 2` $=0$, nên mục 1 trỏ sang thùng mới; Srinivasan (1111) sang thùng mới, Wu (1010) ở lại thùng cũ mà không mục nào trỏ tới; hai thùng có độ sâu $2>g$: (I1), (I2) hỏng, Wu không còn tra được. Nguồn: ghi chú Bài tập 12.3, §3.3; DSC Exercise 24.15, tr. 1206.
- **Quyết định:** thêm (kế hoạch `s03-11`): NT-DSFA-14 bước 10, chỉ đề; vòng 1 M3-13, G17; vòng 2 M3-17: câu băm mở rộng nêu cách tách khi chỉ có một mục ("chuyển mục duy nhất sang thùng mới"), rút vế "bản ghi nào không còn tra được" để trang về trần 60 (v2 đếm thật khoảng 65).
- **Số đếm:** trước khoảng 66 (đếm lại v3), sau khoảng 60 (đề sách rút gọn theo BT-DSFA-6) (đề sách, trần 60); đo trên deck `270c7c2`: 60. **note-topic-id:** `lec-12-topic-10`, `-12`. **Mục tiêu:** 3.

### Mạch 4 — Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp (`#/4`, 10 trang, 17 phút)

Trình tự NT-DSFA-14 của bài toán 2 (bài toán, ứng dụng ở `s01-09`, `s01-10`): ví dụ có số, lọc sau hay giao trước (`s04-00b`); tính chất (`s04-01`); CHỌN-HỘI, LỌC-SAU gọi TRỘN (`s04-01b`); ý tưởng và mã giả TRỘN (`s04-02`), chạy tay (`s04-03`), cài đặt `tron` (`s04-04`), tính đúng và chi phí đọc, có hình đường đi trên lưới (`s04-05`), cải tiến danh sách lệch kích thước (`s04-05b`, T4), bài tập (`s04-06`). Ví dụ chính (NT23): VD 12.20. Vết của TRỘN với $\cup$ lấy từ VD 12.25 (ba tài liệu) ở `s05-04`, vì ghi chú chỉ ghi vết $\cap$, $\setminus$ cho VD 12.20 (quyết định điều phối 2026-12-22, ĐG6 bác).

#### `lec12-s04-00` — 4. Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4." + tên mạch; dòng dẫn "Mỗi điều kiện cho một tập định danh, xếp thành danh sách tăng; trộn tính giao, hợp, hiệu trong một lượt." (19 ≤ 25, `LEAD25`); từ khóa "tập định danh · trộn hai con trỏ · giao, hợp, hiệu · bất biến".
- **Hình:** không (trang tiêu đề mạch).
- **Ghi chú diễn giả:** kế thừa: B+-Tree và băm trả lời một điều kiện; bài toán 2 và VD 12.5 (`s01-09`). Việc của mạch: rút năm tính chất của phép chọn nhiều điều kiện, viết TRỘN, chứng minh bằng bất biến hai con trỏ. Đầu ra cho mạch 5: hai điều kiện mỗi điều kiện khớp 5 000 bản ghi cần tới 10 000 phép so sánh.
- **Quyết định:** thêm (kế hoạch `s04-00`); vòng 1 M4-1; vòng 2 M4-1: "tập định danh, xếp thành danh sách tăng", hết mâu thuẫn với $[2,11,4]$ chưa xếp ở `s04-01`; vai trò trong hệ thật không thêm (M4-2 bác, đã ở `s01-10`).
- **Số đếm:** 19 + 13. **note-topic-id:** `## 4`. **Mục tiêu:** 4.

#### `lec12-s04-00b` — Ví dụ: lọc sau hay giao trước

- **Mạch / bước:** mạch 4, bước 2 (ví dụ của bài toán 2 có số, trước tính chất); dữ kiện của tính chất "mỗi điều kiện khớp nhiều, hội khớp ít" (§4.1) trên bảng giảng viên, cùng hai tập của VD 12.20.
- **Mục đích:** so hai cách trả lời "Comp. Sci. và lương từ 90 000": đọc rồi lọc (16,4 ms) và giao tập định danh trước (12,3 ms); cho thấy hội khớp ít hơn từng điều kiện.
- **Việc của sinh viên:** đếm đoạn trên hai thanh; chọn cách rẻ hơn.
- **Đối tượng trung tâm:** mười hai ô định danh trong 4 khối, hai hàng điều kiện, hai thanh thời gian.
- **Dữ kiện kế thừa:** `s01-09` (bài toán 2, VD 12.5: $\{2,9\}\cap\{9,12\}$); mỗi lần đọc rời 4,1 ms.
- **Sản phẩm; bằng chứng:** giao trước 12,3 ms, lọc sau 16,4 ms.
- **Mặt trang:**
  - "**Câu hỏi:** đọc rồi lọc, hay giao trước?"
  - hình;
  - "**Kết luận:** giao trước 12,3 ms $<$ lọc sau 16,4 ms; hệ CSDL giao tập con trỏ rồi chỉ đọc phần giao."
- **Hình:** `filter-vs-intersect-slide.svg` (mới): mười hai ô định danh 1–12 chia 4 khối, mỗi khối ba ô; hàng "Comp. Sci." đánh dấu 1, 7, 11; hàng "lương ≥ 90 000" đánh dấu 2, 4, 11; ô 11 viền đậm. Dưới: hai thanh cùng tỉ lệ, mỗi đoạn một lần đọc rời (định vị 4 ms màu lam, lát truyền 0,1 ms màu cam): "Lọc sau" bốn đoạn $L_1$, khối 1, khối 3, khối 4, 16,4 ms; "Giao trước" ba đoạn $L_1$, $L_2$, khối 4, 12,3 ms.
- **Ghi chú diễn giả:** mỗi danh sách định danh nằm trong một khối. Lọc sau đọc danh sách Comp. Sci. rồi ba khối bản ghi 1, 3, 4 và giữ bản ghi có lương từ 90 000: $4{,}1+3\cdot4{,}1=16{,}4$ ms. Giao trước đọc hai danh sách, giao trong bộ nhớ được $\{11\}$, rồi chỉ đọc khối 4: $2\cdot4{,}1+4{,}1=12{,}3$ ms. Mỗi điều kiện khớp 3 trong 12 bản ghi, còn hội chỉ khớp Brandt. Nguồn: ghi chú §1.4, §4.1.
- **Quyết định:** thêm (deck `270c7c2`, sau vòng rà deck mạch 4; trần 70 trang): mạch 4 có ví dụ bằng số ngay đầu mạch, hình hai thanh như `s01-04b`; ghi chú `270c7c2` thêm phép tính hai thanh vào tính chất "mỗi điều kiện khớp nhiều, hội khớp ít" (§4.1).
- **Số đếm:** mới; đo trên deck `270c7c2`: 30 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-14`. **Mục tiêu:** 4.

#### `lec12-s04-01` — Năm tính chất của phép chọn nhiều điều kiện

- **Mạch / bước:** mạch 4, bước 4.
- **Mục đích:** nêu năm tính chất, mỗi tính chất kèm một số trên bảng giảng viên, cho truy vấn Comp. Sci. và lương từ 90 000.
- **Việc của sinh viên:** đọc mỗi hàng; giải thích vì sao danh sách lương phải xếp lại (chỉ mục lương trả theo thứ tự lương, không theo định danh); nói tính chất nào cần tập mọi định danh còn tồn tại.
- **Đối tượng trung tâm:** bảng năm hàng (trang chữ có bảng, trần 40).
- **Dữ kiện kế thừa:** bảng giảng viên, bốn khối; bài toán 2 (`s01-09`).
- **Sản phẩm; bằng chứng:** sinh viên xếp $[2,11,4]$ và chỉ ra khối 4.
- **Mặt trang:** một bảng, tiêu đề cột thứ hai mang truy vấn của mạch:

  | Tính chất | Comp. Sci. $[1,7,11]$, lương $\ge90\,000$ $[2,11,4]$ |
  |---|---|
  | xếp theo định danh | $[2,11,4]\to[2,4,11]$ |
  | hội khớp ít | lọc sau: khối 1, 3, 4; giao trước: khối 4 |
  | định danh liên tiếp | Finance: `010000001000` |
  | số giá trị | 7 khoa; từ khóa: rất nhiều |
  | phủ định | sau và: hiệu; riêng: mọi định danh |

- **Hình:** không (bảng).
- **Ghi chú diễn giả:** B+-Tree trên khóa ghép ($A$, con trỏ bản ghi) trả con trỏ khớp điều kiện bằng theo thứ tự tăng; điều kiện khoảng trả theo thứ tự lương (Wu 90 000, Brandt 92 000, Einstein 95 000), nên tập $[2,11,4]$ phải xếp lại. Hội chỉ khớp Brandt: đọc bản ghi của từng điều kiện tốn 3 khối, giao trước thì chỉ đọc khối 4 (VD 12.2). Ba tính chất sau dẫn tới cấu trúc của mạch 5: định danh liên tiếp cho phép viết mỗi tập thành một dãy bit; `dept_name` có 7 giá trị, còn kho văn bản có rất nhiều từ khóa; phủ định đi sau "và" là phép hiệu $L_A\setminus L_B$, phủ định đứng riêng cần tập mọi định danh còn tồn tại (không Comp. Sci.: 9 bản ghi; xóa bản ghi 4: 8). Nguồn: ghi chú §4.1; DSC §15.3.3, tr. 700.
- **Quyết định:** thêm (kế hoạch `s04-01`); vòng 1 M4-2 … M4-5, K4; vòng 2 M4-3, M4-4, M4-5, M4-7, M4-9: truy vấn và hai danh sách lên tiêu đề cột (thay dòng "Nhắc lại:", để trang về trần 40; v2 đếm thật khoảng 55); hàng 2 có lại "lọc sau: khối 1, 3, 4"; hàng 5 đủ hai mặt của phủ định; hàng 4 "từ khóa: rất nhiều". Hình 12 ô (M4-8) và chú "(mạch 5)" (M4-6) bác.
- **Số đếm:** trước khoảng 55, sau khoảng 39 (trần 40; số và công thức trong ô không tính); đo trên deck `270c7c2`: 40. **note-topic-id:** `lec-12-topic-14`. **Mục tiêu:** 4.

#### `lec12-s04-01b` — Thuật toán: chọn hội và lọc sau

- **Mạch / bước:** mạch 4, bước 5–6 cho phép chọn hội (TL 12.32: CHỌN-HỘI, LỌC-SAU); đứng sau năm tính chất, trước listing TRỘN mà CHỌN-HỘI gọi.
- **Mục đích:** viết hai cách của ví dụ `s04-00b` thành hai thủ tục; cho thấy CHỌN-HỘI chỉ cần một thủ tục con còn thiếu: TRỘN.
- **Việc của sinh viên:** chỉ ra dòng của CHỌN-HỘI dùng tính chất "chỉ mục trả tập định danh" và dòng đọc ít khối hơn LỌC-SAU.
- **Đối tượng trung tâm:** hai listing.
- **Dữ kiện kế thừa:** `s04-00b`; năm tính chất `s04-01`.
- **Sản phẩm; bằng chứng:** ở ví dụ `s04-00b`, CHỌN-HỘI đọc khối 4; LỌC-SAU đọc khối 1, 3, 4.
- **Mặt trang:**
  - dòng dẫn: "Giao tập định danh trong bộ nhớ, rồi chỉ đọc khối của phần giao."
  - "**Đầu vào:** $\varphi_1$, $\varphi_2$, mỗi điều kiện có chỉ mục trả tập định danh."
  - "**Đầu ra:** bản ghi thỏa $\varphi_1\wedge\varphi_2$."
  - hai cột `<pre>`:

```
CHỌN-HỘI(φ₁, φ₂)
  L₁ ← tập định danh của φ₁
  L₂ ← tập định danh của φ₂
    ▷ xếp tăng
  R ← TRỘN(L₁, L₂, ∩)
  đọc các khối chứa bản ghi của R
```

```
LỌC-SAU(φ₁, φ₂)
  đọc các khối chứa bản ghi
    của tập định danh của φ₁
  giữ các bản ghi thỏa φ₂
```

- **Mật độ trang listing:** cột trái 6, cột phải 4 dòng (≤ 14); thủ tục dài nhất 6 dòng (≤ 20); chữ ngoài `<pre>` 34 (trần 40).
- **Hình:** không (listing; hình của ví dụ ở `s04-00b`).
- **Ghi chú diễn giả:** CHỌN-HỘI chỉ đọc khối chứa bản ghi của phần giao; số khối đó không vượt số khối LỌC-SAU đọc, vì phần giao nằm trong tập của $\varphi_1$. Tập định danh của điều kiện khoảng phải xếp lại trước khi gọi TRỘN. Ở ví dụ trước, CHỌN-HỘI đọc khối 4, LỌC-SAU đọc khối 1, 3, 4. Nguồn: ghi chú §4.2 (TL 12.32: CHỌN-HỘI, LỌC-SAU), §4.1.
- **Quyết định:** thêm (deck `270c7c2`, sau vòng rà deck mạch 4; trần 70 trang): ghi chú `270c7c2` thêm CHỌN-HỘI, LỌC-SAU vào TL 12.32; listing đặt trước TRỘN để bước ý tưởng của mạch đi từ phép chọn tới thủ tục con.
- **Số đếm:** mới; đo trên deck `270c7c2`: 34 (chữ ngoài `<pre>`, trần 40). **note-topic-id:** `lec-12-topic-15`. **Mục tiêu:** 4.

#### `lec12-s04-02` — Thuật toán: trộn hai danh sách đã xếp

- **Mạch / bước:** mạch 4, bước 5–6.
- **Mục đích:** nêu ý tưởng hai con trỏ kèm lý do; listing TRỘN đủ ba phép toán; bảng nhánh nào xuất với phép nào.
- **Việc của sinh viên:** đọc bảng ✓ rồi chỉ dòng xuất tương ứng trong listing.
- **Mặt trang:**
  - "Số nhỏ hơn không có ở danh sách kia: xuất theo phép toán, tiến con trỏ của nó."
  - "**Đầu vào:** $L_1$, $L_2$ tăng nghiêm ngặt; $\odot\in\{\cap,\cup,\setminus\}$. **Đầu ra:** $L_1\odot L_2$."
  - cột trái `<pre>` (14 dòng):

```
TRỘN(L₁, L₂, ⊙)
  i ← 1; j ← 1
  trong khi i ≤ |L₁| và j ≤ |L₂|:
    nếu L₁[i] = L₂[j]:          ▷ bằng nhau: có ở cả hai
      nếu ⊙ ≠ ∖: xuất L₁[i]
      i ← i + 1; j ← j + 1
    ngược lại nếu L₁[i] < L₂[j]: ▷ L₁[i] nhỏ hơn: chỉ ở L₁
      nếu ⊙ ≠ ∩: xuất L₁[i]
      i ← i + 1
    ngược lại:                  ▷ L₂[j] nhỏ hơn: chỉ ở L₂
      nếu ⊙ = ∪: xuất L₂[j]
      j ← j + 1
  nếu ⊙ ≠ ∩: xuất L₁[i..]       ▷ xử lý phần còn lại
  nếu ⊙ = ∪: xuất L₂[j..]
```

  - cột phải, bảng ✓ (ô chỉ có ký hiệu): hàng $L_1[i]=L_2[j]$, $L_1[i]<L_2[j]$, $L_1[i]>L_2[j]$; cột $\cap$, $\cup$, $\setminus$; ✓ ở (=, ∩), (=, ∪), (<, ∪), (<, ∖), (>, ∪). Bảng đọc như hình Venn: hàng "=" là phần chung, hàng "<" là phần chỉ ở $L_1$, hàng ">" là phần chỉ ở $L_2$.
- **Hình:** không (listing và bảng ✓).
- **Mật độ trang listing:** một cột 14 dòng (≤ 14), thủ tục 14 dòng (≤ 20); chữ ngoài `<pre>` khoảng 28 (trần 40; bảng ✓ không có chữ).
- **Ghi chú diễn giả:** tăng nghiêm ngặt nghĩa là tăng và không có hai phần tử bằng nhau. So hai phần tử đang chỉ. Lý do của câu ý tưởng: mọi phần tử chưa xét của danh sách kia không nhỏ hơn phần tử nó đang chỉ, nên số nhỏ hơn không còn gặp lại (chứng minh MĐ 12.33, phần duy trì). Mỗi lần lặp tăng ít nhất một con trỏ, nên vòng lặp dừng; phép $\cup$ xuất phần còn lại của cả hai danh sách, phép $\setminus$ chỉ của $L_1$. Nguồn: ghi chú TL 12.32, §4.2, MĐ 12.33.
- **Quyết định:** sửa (v41 `s05-07`): listing đủ bước, ba phép toán; vòng 1 M4-7; vòng 2 M4-10, M4-11, W14: câu ý tưởng có lý do; ba chú thích `▷` gọi tên phần chung, phần chỉ ở $L_1$, phần chỉ ở $L_2$ (trong `<pre>`, không đếm); bỏ "(không trùng)" để bù; v3: vế "So hai phần tử đang chỉ" của câu ý tưởng có ở dòng `nếu`/`ngược lại` của listing, nên câu chỉ giữ lý do và việc làm.
- **Số đếm:** trước khoảng 40 (đếm lại v3), sau khoảng 28 (trần 40); đo trên deck `270c7c2`: 40. **note-topic-id:** `lec-12-topic-15`. **Mục tiêu:** 4.

#### `lec12-s04-03` — Ví dụ: trộn Comp. Sci. và lương từ 90 000 ▶

- **Mạch / bước:** mạch 4, bước 6 (chạy tay ngay sau listing); ví dụ chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy TRỘN với $\cap$ và $\setminus$ trên cùng một dãy phép so (VD 12.20); đếm phép so.
- **Việc của sinh viên:** dự đoán $L_1\setminus L_2$; trước mỗi lượt, nói nhánh được chọn.
- **Đối tượng trung tâm:** hai danh sách với hai con trỏ và hai dải kết quả.
- **Dữ kiện kế thừa:** hai danh sách của `s04-01`; listing và bảng ✓ `s04-02`.
- **Sản phẩm; bằng chứng:** $\setminus=\{1,7\}$, $\cap=\{11\}$; 5 phép so.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "$L_1=[1,7,11]$, $L_2=[2,4,11]$."
  - hiện sẵn: "**Câu hỏi:** TRỘN($L_1$, $L_2$, $\setminus$) xuất gì?" bốn phương án: "$\{1,7\}$ · $\{2,4\}$ · $\{1,2,4,7\}$ · $\{11\}$".
  - lượt 6: "**Lời giải:** $\{1,7\}$; 5 phép so."
- **Hình:** chồng lớp `merge-run-0..6.svg` (mới, bố cục của `posting-merge-slide.svg`). Lớp 0: hai hàng ô $L_1$ (nhãn "Comp. Sci.") và $L_2$ (nhãn "lương ≥ 90 000, đã xếp"), hai mũi tên $i$, $j$ ở ô đầu; hai dải kết quả rỗng có nhãn $\cap$ và $\setminus$. Lớp 1–5, mỗi lớp một phép so: mũi tên tiến; nhãn phép so đánh số và tên nhánh ("① L₁ nhỏ hơn", "② L₂ nhỏ hơn", "③ L₂ nhỏ hơn", "④ L₁ nhỏ hơn", "⑤ bằng nhau"); ô vừa vượt qua tô nền xám, nhãn "đã vượt qua" ở lớp 1 (phần đã vượt qua của bất biến, dùng ở trang đánh giá); số xuất hiện ở dải của phép toán tương ứng. Lớp 6: nhãn "cả hai hết", ngoặc dưới năm nhãn phép so "5 = 3 + 3 − 1".
- **Fragment** (6 lượt):
  1. ① 1 với 2, *$L_1[i]$ nhỏ hơn*: 1 vào dải $\setminus$; $i$ tiến;
  2. ② 7 với 2, *$L_2[j]$ nhỏ hơn*: không xuất; $j$ tiến;
  3. ③ 7 với 4, *$L_2[j]$ nhỏ hơn*: không xuất;
  4. ④ 7 với 11, *$L_1[i]$ nhỏ hơn*: 7 vào dải $\setminus$;
  5. ⑤ 11 với 11, *bằng nhau*: 11 vào dải $\cap$; cả hai tiến;
  6. cả hai hết, *xử lý phần còn lại* không xuất gì; dòng "Lời giải:".
- **Ghi chú diễn giả:** hiểu nhầm: $\{2,4\}$ là $L_2\setminus L_1$; $\{1,2,4,7\}$ là hiệu đối xứng; $\{11\}$ là giao. Kết quả: hiệu Srinivasan, Katz; giao Brandt; cùng 5 phép so, đúng cận $\lvert L_1\rvert+\lvert L_2\rvert-1$. Lớp đoán trước: hỏi lớp nhánh của lần so ② trước khi bấm. Phép $\cup$ được chạy tay trên ba tài liệu ở trang chỉ mục đảo (VD 12.25); phần còn lại khác rỗng xuất hiện ở đó (3 của $L(\text{base})$). Nguồn: ghi chú VD 12.20, TL 12.32.
- **Quyết định:** thêm (kế hoạch `s04-03`); vòng 1 M4-8, G10; vòng 2 M4-13 … M4-17 và quyết định điều phối 2026-12-22 (ĐG6 bác): dải $\cup$ và lượt 7 (VD 12.5) bỏ vì ghi chú không có vết $\cup$ cho hai danh sách này (NT3); vết $\cup$ của ghi chú (VD 12.25) ở `s05-04`; nhãn ①–⑤ kèm tên nhánh; nhãn "lương ≥ 90 000, đã xếp".
- **Số đếm:** trước khoảng 30, sau khoảng 20 (trang có hình, trần 30); đo trên deck `270c7c2`: 30. **note-topic-id:** `lec-12-topic-15`. **Mục tiêu:** 4.

#### `lec12-s04-04` — Cài đặt phép trộn

- **Mạch / bước:** mạch 4, bước 7.
- **Mục đích:** nêu bốn điểm cần lưu ý khi viết `tron_danh_sach.py`, lấy từ đoạn dẫn của ghi chú §4.3 và tính chất §4.1; mã ở ghi chú (khối thu gọn) và gói thực hành, không trên mặt trang (NT-DSFA-14 bước 7).
- **Việc của sinh viên:** ghép mỗi điểm với một dòng của listing `s04-02`.
- **Đối tượng trung tâm:** điểm cần lưu ý khi cài đặt, bảng `Điểm | Lưu ý` bốn hàng.
- **Dữ kiện kế thừa:** listing TRỘN `s04-02`; giả thiết tăng nghiêm ngặt.
- **Mặt trang:** bảng (mỗi ô ≤ 6 chữ):

  | Điểm | Lưu ý |
  |---|---|
  | ba phép toán | tham số `phep`: `'giao'`, `'hop'`, `'hieu'` |
  | đếm phép so | truyền `DemSoSanh` vào `so` |
  | phần còn lại | `L1[i:]`, `L2[j:]` |
  | đầu vào | tăng nghiêm ngặt; khoảng: xếp trước |

- **Hình:** không (bảng).
- **Ghi chú diễn giả:** hàm `tron` của tệp `tron_danh_sach.py`: `so` trả $-1$, $0$, $1$; truyền `DemSoSanh` thì đếm được phép so. Python đánh chỉ số từ 0, nên điều kiện vòng lặp là `i < len(L1)`. Danh sách lấy từ điều kiện khoảng phải xếp trước khi gọi `tron`; kết quả tăng nghiêm ngặt, làm đầu vào của lần trộn kế. Mỗi danh sách lưu liền nhau là giả thiết của chi phí đọc $2t_S$. Nguồn: ghi chú §4.3 (đoạn dẫn, hàm `tron`), §4.1.
- **Quyết định:** thêm (kế hoạch `s04-04`); vòng 1 M4-9, K5, V30; vòng 2 M4-18 … M4-20. Deck `270c7c2` đặt mã `tron` (21 dòng, hai cột) lên mặt trang, lệch NT-DSFA-14 bước 7; điều phối viên chấp nhận N9 (2026-12-22): bản sửa cuối trở lại bảng điểm cần lưu ý của v3, mã ở ghi chú và gói thực hành; dòng "Chỉ số từ 0; `so` trả $-1$, $0$, $1$" của deck xuống ghi chú diễn giả.
- **Số đếm:** deck `270c7c2` (mã): 14; dự kiến sau bản sửa khoảng 22 (trần 40). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4.

#### `lec12-s04-05` — Tính đúng: trộn hai danh sách

- **Mạch / bước:** mạch 4, bước 8 (bất biến và cách giữ, chi phí đọc; MĐ 12.33). Trang "Tính đúng: …", trần 50 (NT-DSFA-14 nới (b)).
- **Mục đích:** phát biểu bất biến hai con trỏ với khởi tạo, duy trì (lý do của trường hợp nhỏ hơn, kiểm trên lần so 4 của VD 12.20), kết thúc; chi phí đọc $2t_S+(b_1+b_2)t_T$ thay số.
- **Việc của sinh viên:** kiểm bất biến ở lần so 4 trên hình chạy tay `s04-03` ($[2,4]<7<[11]$, nên $7\notin L_2$).
- **Đối tượng trung tâm:** bảng đánh giá bốn hàng và dòng chi phí đọc.
- **Mặt trang:**
  - bảng hai cột không tiêu đề:

    | | |
    |---|---|
    | khởi tạo | chưa xét số nào |
    | bất biến | (i) đã xét $<\min(L_1[i],L_2[j])$; (ii) xuất đúng |
    | duy trì | $L_1[i]<L_2[j]$: $L_2[..j{-}1]<L_1[i]<L_2[j..]$ do (i), $L_2$ tăng; lần so 4: $[2,4]<7<[11]$ |
    | kết thúc | phần còn lại ở một danh sách |

  - "Bằng: thuộc cả hai; $L_2[j]$ nhỏ hơn: đối xứng."
  - $$\underbrace{\tB{2t_S}}_{(1)}+\underbrace{\tA{(b_1+b_2)\,t_T}}_{(2)};\qquad b_1=b_2=1\colon\ \tB{2\cdot4}+\tA{2\cdot0{,}1}=8{,}2\ \text{ms}$$
  - chú giải `.formula-legend`: "(1) định vị · (2) truyền; $b_k$: khối của $L_k$"
- **Hình:** `merge-path-grid.svg` (mới, v5, T4, T13): lưới $i\times j$ cho $L_1=[1,7,11]$, $L_2=[2,4,11]$; đường đi phải (1 < 2), lên (7 > 2), lên (7 > 4), phải (7 < 11), chéo (11 = 11): 5 bước bằng $\lvert L_1\rvert+\lvert L_2\rvert-1$; nhãn "chạm mép: dừng". Trần 50 kể cả hình (T13).
- **Bản v5:** thêm hình đường đi trên lưới (T4, T13); chữ không đổi; mật độ đo 43 (deck `7f41a9d`), ≤ 50.
- **Ghi chú diễn giả:** bất biến: (i) mọi phần tử đứng trước $i$ của $L_1$ và trước $j$ của $L_2$ nhỏ hơn $\min(L_1[i],L_2[j])$; (ii) chúng đã được xuất khi và chỉ khi thuộc kết quả, theo thứ tự tăng. Duy trì: bằng nhau thì $u$ thuộc cả hai, không bị xuất lại vì tăng nghiêm ngặt; $L_1[i]$ nhỏ hơn thì phần tử của $L_2$ từ $j$ lớn hơn $u$, trước $j$ nhỏ hơn $u$, nên $u\notin L_2$; trường hợp còn lại đối xứng. Lần so 4: ô 2, 4 của $L_2$ nhỏ hơn 7, ô 11 lớn hơn 7, nên $7\notin L_2$. Ít nhất $\min(\lvert L_1\rvert,\lvert L_2\rvert)$ phép so khi một danh sách hết trước; ở ví dụ, từ 3 tới 5. Kết thúc: phần còn lại chỉ ở một danh sách. Mỗi danh sách lưu liền nên chỉ định vị một lần. Nguồn: ghi chú §4.3 (MĐ 12.33 và chứng minh).
- **Quyết định:** sửa (v41 `s05-08`); vòng 1 M4-10, M4-12 (ĐG2), M4-13; vòng 2 M4-21, M4-22, M4-25, W12. Deck `270c7c2` (vòng rà deck mạch 4; trần 50 cho trang tính đúng): tiêu đề "Tính đúng: …" thay "Tính đúng và chi phí …"; hàng duy trì viết đủ lý do bằng hai đoạn của $L_2$ quanh $L_1[i]$; hàng "phép so" ($\min$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$) và hàng "bộ nhớ" xuống ghi chú diễn giả (số phép so có ở `s05-03b`, `s06-02`, `s06-04`); "Trực quan." bỏ. `deck_lint.py` báo `SYLL40` (48, dưới 50) và `CELL6` ở ô kết thúc.
- **Số đếm:** trước khoảng 59 (v3); đo trên deck `270c7c2`: 48 (trần 50). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4.

#### `lec12-s04-05b` — Cải tiến: danh sách lệch kích thước

- **Mạch / bước:** mạch 4, bước 9 (cải tiến của TRỘN, vòng rút gọn: ý tưởng, chi phí; T4), sau tính đúng `s04-05`, trước bài tập `s04-06`.
- **Mục đích:** khi một danh sách rất ngắn, tìm nhị phân từng định danh của nó trong danh sách dài rẻ hơn TRỘN; với nhiều điều kiện VÀ, giao từ danh sách ngắn nhất.
- **Việc của sinh viên:** đếm 13 lần so trên hình; so 26 với 5 001.
- **Đối tượng trung tâm:** hai ô của $L_1$ và thanh $L_2$ dài 5 000 với các cung chia đôi.
- **Dữ kiện kế thừa:** cận $\lvert L_1\rvert+\lvert L_2\rvert-1$ (`s04-05`); tìm nhị phân (`s02-02`).
- **Sản phẩm; bằng chứng:** 26 phép so thay cho tới 5 001.
- **Mặt trang:**
  - $$\lvert L_1\rvert=2,\ \lvert L_2\rvert=5\,000\colon\quad\text{TRỘN}\le5\,001;\qquad2\,(\lfloor\log_25\,000\rfloor+1)=26$$
  - "Nhiều điều kiện VÀ: giao từ danh sách ngắn nhất; danh sách trung gian không dài hơn nó."
  - "**Kết luận:** hai danh sách $5\,000$ định danh: TRỘN tới $9\,999$ phép so."
- **Hình:** `skew-binary-search.svg` (mới): hai ô $L_1$; thanh $L_2$ dài, nhãn "5 000"; với một ô của $L_1$, các cung chia đôi trên thanh thu hẹp dần, nhãn "13 lần so"; nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** $2^{12}=4\,096\le5\,000<2^{13}$, nên mỗi định danh của $L_1$ tốn tới 13 lần so; hai định danh tốn 26, thay cho tới $2+5\,000-1=5\,001$ của TRỘN. Với nhiều điều kiện VÀ, giao lần lượt bắt đầu từ danh sách ngắn nhất giữ danh sách trung gian không dài hơn danh sách đó (§5.3). Hai danh sách cùng dài $5\,000$ thì TRỘN tốn tới $9\,999$ phép so (MĐ 12.33). Nguồn: ghi chú §4.3 (đoạn T4), §5.3.
- **Quyết định:** thêm (v5, T4; tác giả 2026-12-22). Dòng kết luận ghi $9\,999$ theo MĐ 12.33, cùng số với `s05-03b`, `s06-04`; câu cuối §4.3 của ghi chú ghi "tới 10 000" (cận làm tròn). Câu kết luận nêu sự kiện, không trỏ sang mạch sau (VP).
- **Số đếm:** dự kiến ≤ 30 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4.

#### `lec12-s04-06` — Bài tập: giả thiết của TRỘN và phép chọn có phủ định

- **Mạch / bước:** mạch 4, bước 10.
- **Mặt trang:**
  - "**Câu hỏi:** TRỘN($[1,2,2,5]$, $[2,5]$, $\cup$) sai giả thiết nào, hỏng bước chứng minh nào?"
  - "Quan hệ `branch`(`branch_name`, `branch_city`, `assets`), khóa chính `branch_name`; một B+-Tree trên `branch_city`, không chỉ mục nào khác."
  - "**Câu hỏi (Bài tập 12.16):** liệt kê cách thực hiện mỗi phép chọn: (a) $\neg(\texttt{branch\_city}<\texttt{"Brooklyn"})$; (b) $\neg(\texttt{branch\_city}=\texttt{"Brooklyn"})$."
  - "Gợi ý: $\neg\varphi$: định danh còn tồn tại trừ $L(\varphi)$."
- **Hình:** không.
- **Ghi chú diễn giả:** câu thứ nhất là câu hỏi tự kiểm tra của §4.3: TRỘN xuất $[1,2,2,5]$, số 2 hai lần, vì $L_1$ không tăng nghiêm ngặt; chứng minh tính đúng dùng giả thiết này ở trường hợp bằng nhau. Bài tập 12.16: viết mỗi phủ định thành một hay hai điều kiện khoảng, rồi so quét với chỉ mục; `branch_city` không duy nhất nên cây dùng khóa ghép; lời giải ở `exercises.md`. Nguồn: ghi chú §4.3, Bài tập 12.16; DSC Practice Exercise 15.6(a)(b), tr. 737.
- **Quyết định:** thêm (kế hoạch `s04-06`): NT-DSFA-14 bước 10; vòng 1 M4-15; vòng 2 M4-29. Deck `270c7c2` (vòng rà deck mạch 4): câu TRỘN hỏi cả bước chứng minh bị hỏng (nối với `s04-05`), nên tiêu đề thêm "giả thiết của TRỘN"; "là hợp hai khoảng" của (b) thay bằng dòng "Gợi ý:" theo bitmap tồn tại (§5.1); "Brooklyn" trong `\texttt{}` (không có chữ Việt trong `\text{}`).
- **Số đếm:** trước khoảng 53 (v3); đo trên deck `270c7c2`: 60 (đề sách, trần 60). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4, 5.

### Mạch 5 — Chỉ mục bitmap và chỉ mục đảo (`#/5`, 10 trang, 16 phút)

Bước 9 của NT-DSFA-14 cho bài toán 2: hai cải tiến của TRỘN, mỗi cải tiến một vòng rút gọn (ý tưởng, mã giả, chạy tay, độ phức tạp). Chỉ mục bitmap: `s05-01` … `s05-03`, cài đặt `s05-03a` (T3), tính đúng và chi phí `s05-03b`. Chỉ mục đảo: `s05-04`, cùng truy vấn ít nhất $k$ trong $q$ từ khóa bằng TRỘN-LẦN-LƯỢT (`s05-05`, `s05-06`); K-TRONG-Q bằng cấu trúc heap ở recitation (Bài tập 12.15, `s07-08` … `s07-10`). Bài tập: `s05-07`. Ví dụ chính (NT23): VD 12.23.

#### `lec12-s05-00` — 5. Chỉ mục bitmap và chỉ mục đảo (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5." + "Chỉ mục bitmap và chỉ mục đảo"; dòng dẫn "TRỘN tốn tới 10 000 phép so; hàng bit làm cùng việc bằng 313 phép AND; từ khóa hiếm dùng danh sách đảo." (23 ≤ 25, `LEAD25`); từ khóa "bitmap · bitmap tồn tại · chỉ mục đảo · ít nhất $k$ trong $q$".
- **Hình:** không (trang tiêu đề mạch).
- **Ghi chú diễn giả:** kế thừa: TRỘN và năm tính chất (mạch 4); hai điều kiện khớp 5 000 bản ghi cần tới 10 000 phép so sánh (câu cuối §4.3). Việc của mạch: dùng tính chất "định danh liên tiếp" (bitmap) và "số giá trị rất nhiều" (chỉ mục đảo). Đầu ra cho mạch 6: bảng chọn cấu trúc theo loại truy vấn.
- **Quyết định:** sửa (v41 `s05-00`): tên mạch theo VP-DSFA-10; vòng 2 M5-1, M4-27: câu dẫn mang hai số 10 000 và 313; vế "từ khóa hiếm" rút gọn để ≤ 25 âm tiết; vai trò hệ thật không thêm (M5-2 bác).
- **Số đếm:** 23 + 11. **note-topic-id:** `## 5`. **Mục tiêu:** 4.

#### `lec12-s05-01` — Viết mỗi tập định danh thành một hàng bit

- **Mạch / bước:** mạch 5, cải tiến 1: giới hạn của TRỘN, ý tưởng trên ví dụ, định nghĩa.
- **Mục đích:** thay tập định danh bằng hàng $n_r$ bit; AND từng bit thay phép giao.
- **Việc của sinh viên:** AND hai hàng bit Finance và lương 80 000 trên hình; dự đoán bitmap hay danh sách gọn hơn khi một điều kiện khớp 5 000 trong 10 000 bản ghi (kiểm ở `s05-04`).
- **Đối tượng trung tâm:** lưới 12 cột có tên giảng viên.
- **Dữ kiện kế thừa:** VD 12.5 ($\{2,9\}\cap\{9,12\}$); tính chất "định danh liên tiếp" (`s04-01`); 10 000 phép so (câu dẫn `s05-00`).
- **Sản phẩm; bằng chứng:** `000000001000`, bản ghi 9, Singh.
- **Mặt trang:** tiêu đề là câu ý tưởng (E1 = B).
  - "**Nhắc lại:** TRỘN tốn tới $5\,000+5\,000$ phép so."
  - "**Định nghĩa.** Chỉ mục bitmap (bitmap index): mỗi giá trị $a$ một bitmap $B_a$; $B_a[j]=1$ khi bản ghi $j$ có $A=a$."
- **Hình:** `bitmap-grid-slide.svg` (mới, từ hình ghi chú `bitmap-ops.svg`): lưới 12 cột, đầu cột là số 1–12 và tên giảng viên (Srinivasan … Kim). Phần trái, ba hàng có tên và tập bên cạnh: "Finance {2, 9}" `010000001000`; "= 80 000 {9, 12}" `000000001001`; "AND" `000000001000`; ô 9 viền đậm, nhãn "Singh · khối 3". Phần phải, nhãn "theo khoảng lương": hai hàng "< 80 000" `101010110100` và "≥ 80 000" `010101001011`, nhãn "mỗi cột một bit 1".
- **Ghi chú diễn giả:** viết mỗi tập định danh thành một hàng $n_r$ bit, phép giao thành AND từng bit; trên `takes`, giao hai tập 5 000 định danh thành 313 phép AND trên từ máy 32 bit (`s05-02`). Từ số thứ tự tính được số khối và vị trí trong khối: bản ghi 9 ở khối 3. Bảy bitmap khoa và hai bitmap theo hai khoảng lương của VD 12.22: mỗi vị trí có đúng một bit 1 trong mỗi nhóm; bitmap theo khoảng dùng ở Bài tập 12.13 (recitation). Phi ví dụ: một bit cho mỗi khối cho Comp. Sci. AND lương từ 80 000 = `1011`, ba khối, thay cho chỉ Brandt. Nguồn: ghi chú VD 12.21, Đ 12.34, VD 12.22, §5 (đoạn dẫn); DSC §14.9, §24.3.
- **Quyết định:** sửa (v41 `s05-01`); vòng 1 M5-1, M5-2, M5-3; vòng 2 M5-3, M5-4, M5-9: dòng "Nhắc lại:" ghi $5\,000+5\,000$ (phân biệt với $n_r$); hình có tập cạnh mỗi hàng, "= 80 000", "theo khoảng lương", "Singh · khối 3"; câu dự đoán chuyển về trang này (không còn ở trang listing, nơi đáp án đứng cạnh).
- **Số đếm:** trước khoảng 29, sau khoảng 28 (trang có hình, trần 30); đo trên deck `270c7c2`: 29. **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-02` — Thuật toán: phép toán trên bitmap

- **Mạch / bước:** mạch 5, cải tiến 1: mã giả và chi phí (MĐ 12.36).
- **Mục đích:** listing VÀ, HOẶC, KHÔNG; định nghĩa $E$ ngay trước KHÔNG; đếm phép toán trên từ máy; kích thước.
- **Việc của sinh viên:** chỉ dòng của KHÔNG dùng $E$ và dòng dùng $B_{\text{null}}$; đếm số từ máy của 10 000 bit.
- **Mặt trang:**
  - cột trái `<pre>` (11 dòng):

```
VÀ(X, Y)
  với t ← 1..⌈nᵣ/w⌉:
    từ t của kết quả ← (từ t của X) AND (từ t của Y)
HOẶC(X, Y)
  như VÀ, với OR thay cho AND
KHÔNG(X)
  Z ← bù từng từ của X
  Z ← VÀ(Z, E)            ▷ bỏ bản ghi đã xóa
  nếu có bitmap giá trị rỗng B_null:
    Z ← VÀ(Z, bù của B_null)  ▷ giá trị rỗng: không trả
  trả Z
```

  - cột phải: "Bitmap tồn tại (existence bitmap) $E$: bản ghi còn có bit 1."
  - $$X=\underbrace{x_1\cdots x_w}_{1}\ \underbrace{x_{w+1}\cdots x_{2w}}_{2}\ \cdots\ \underbrace{\cdots x_{n_r}}_{\lceil n_r/w\rceil};\qquad\texttt{takes},\ w=32\colon\ \lceil10\,000/32\rceil=313\ll10\,000$$
  - "**Trực quan.** Một phép toán trên từ máy xử lý $w$ vị trí, không phụ thuộc số bản ghi khớp."
  - "$n_A$ giá trị: $(n_A+1)\,n_r$ bit, gồm $E$."
- **Hình:** không (listing).
- **Mật độ trang listing:** một cột 11 dòng (≤ 14); thủ tục dài nhất KHÔNG 6 dòng; chữ ngoài `<pre>` khoảng 39 (trần 40).
- **Ghi chú diễn giả:** KHÔNG gọi VÀ với $E$ vì bản ghi bị xóa có bit 0 trong $X$, thành 1 sau phép bù; bản ghi có giá trị rỗng không thuộc "không $a$", nên bỏ bằng $\overline{B_{\text{null}}}$. $n_A$ là số giá trị khác nhau của thuộc tính; $(n_A+1)\,n_r$: $n_A$ bitmap giá trị và $E$ (MĐ 12.36(a)). Dòng hiển thị chia bitmap thành $\lceil n_r/w\rceil$ từ máy, mỗi từ một phép toán (Định nghĩa 08.3); 313 phép không đổi dù điều kiện khớp 1 hay 5 000 bản ghi, trong khi TRỘN tốn tới 10 000 phép so. Một bitmap của `takes` 1 250 byte, vừa một khối. Nguồn: ghi chú TL 12.35, MĐ 12.36.
- **Quyết định:** gộp (v41 `s05-04`, `s05-05`); vòng 1 M5-4; vòng 2 M5-5 … M5-8: quy tắc $64m<n_r$ và dòng $64\cdot5\,000$ chuyển sang `s05-04`, nơi chúng mở đường cho chỉ mục đảo; định nghĩa $n_A$ ở ghi chú diễn giả, ký hiệu trên mặt trang có "$n_A$ giá trị"; dòng hiển thị chia từ máy và $313\ll10\,000$; "không phụ thuộc số bản ghi khớp"; hai chú thích `▷` cho $E$ và $B_{\text{null}}$ (trong `<pre>`); câu dự đoán chuyển sang `s05-01` (M5-9).
- **Số đếm:** trước khoảng 40, sau khoảng 39 (chữ ngoài `<pre>`, trần 40; đếm lại v3); đo trên deck `270c7c2`: 34. **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-03` — Ví dụ: ba truy vấn bitmap ▶

- **Mạch / bước:** mạch 5, cải tiến 1: chạy tay ngay sau listing; ví dụ chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy HOẶC, VÀ, KHÔNG trên VD 12.23; cho thấy vì sao KHÔNG cần $E$.
- **Việc của sinh viên:** tính hàng (b) trước khi bấm; đếm bit 1 khi bỏ bước VÀ với $E$.
- **Đối tượng trung tâm:** bảng bit mười hai cột, đầu cột là tên giảng viên.
- **Dữ kiện kế thừa:** bitmap của VD 12.22 (`s05-01`); listing `s05-02`.
- **Sản phẩm; bằng chứng:** (a) bản ghi 1, 4, 6, 7, 11; (b) 3; (c) 8.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "**Câu hỏi:** Comp. Sci. hoặc Physics, và lương từ 80 000: mấy bản ghi?"
  - lượt 2: "**Lời giải:** 3."
  - lượt 3: "(c) Xóa bản ghi 4; không thuộc Comp. Sci.: mấy bản ghi?"
  - lượt 5: "8."
- **Hình:** chồng lớp `bitmap-run-0..5.svg`, mỗi bit một ô, đầu cột là số 1–12 và tên giảng viên, nhãn hàng là tên thủ tục; nhãn góc "12 bit: 1 từ máy" và nhãn "1 phép" cạnh mỗi hàng kết quả.
  - Lớp 0: bốn hàng Comp. Sci. `100000100010`, Physics `000101000000`, "≥ 80 000" `010101001011`, $E$ `111111111111`.
- **Fragment** (5 lượt):
  1. hàng HOẶC(Comp. Sci., Physics) = `100101100010`: bản ghi 1, 4, 6, 7, 11;
  2. hàng VÀ(kết quả, ≥ 80 000) = `000101000010`: ba ô tô, tên Einstein, Gold, Brandt đậm; dòng "Lời giải:";
  3. dòng (c); xóa bản ghi 4: bit 4 của $E$, Physics, ≥ 80 000 gạch và ghi 0 bên cạnh; $E$ mới `111011111111`;
  4. hàng KHÔNG, bù từng từ: `011111011101`; ô bit 4 viền đậm, nhãn "đã xóa, bù thành 1";
  5. hàng VÀ với $E$: `011011011101`, 8 ô tô; nhãn "bỏ VÀ với E: 9"; dòng "8.".
- **Ghi chú diễn giả:** ô bit 4 ở lượt 4 là bản ghi đã xóa, thành 1 sau phép bù; VÀ với $E$ đưa nó về 0. Bỏ bước này thì kết quả có 9 bit 1, đếm cả bản ghi đã xóa. Kiểm: 11 bản ghi còn lại trừ 3 bản ghi Comp. Sci. là 8. Mười hai bit vừa một từ máy, nên mỗi hàng kết quả là một phép toán. Nguồn: ghi chú VD 12.23 và lời giải câu (b).
- **Quyết định:** gộp (v41 `s05-02`, `s05-03`): câu hỏi là bước (b) của ví dụ (E9); vòng 1 M5-5, K14; vòng 2 M5-10: nhãn "12 bit: 1 từ máy", "1 phép"; câu (c) và dòng cuối rút gọn, "bỏ VÀ với E: 9" thành nhãn hình để trang về trần 30 (v2 đếm thật khoảng 35).
- **Số đếm:** trước khoảng 35, sau khoảng 28 (trang có hình, trần 30); đo trên deck `270c7c2`: 30. **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-03a` — Cài đặt bitmap

- **Mạch / bước:** mạch 5, bước 7 cho bitmap (T3), sau chạy tay `s05-03`, trước tính đúng `s05-03b`.
- **Mục đích:** nêu các điểm cần lưu ý khi cài đặt bitmap (NT-DSFA-14 bước 7) và chi phí đọc so với danh sách định danh.
- **Việc của sinh viên:** tính $\lceil10\,000/32\rceil$ và số khối của hai danh sách $5\,000$ định danh 64 bit.
- **Đối tượng trung tâm:** điểm cần lưu ý khi cài đặt, bảng `Điểm | Lưu ý` ba hàng.
- **Dữ kiện kế thừa:** listing `s05-02`; $E$ (bitmap tồn tại).
- **Mặt trang:**
  - bảng:

    | Điểm | Lưu ý |
    |---|---|
    | từ máy | $w=32$ bit, $\lceil n_r/w\rceil=313$ từ |
    | KHÔNG | bù, rồi VÀ với $E$ |
    | trên đĩa | 1 250 byte, 1 khối |

  - "Đọc: hai bitmap $2\cdot4{,}1=8{,}2$ ms; hai danh sách $5\,000$ định danh $2(4+10\cdot0{,}1)=10$ ms."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** một từ máy giữ $w$ bit, nên VÀ, HOẶC trên $n_r$ bit tốn $\lceil n_r/w\rceil$ phép toán. KHÔNG phải VÀ với bitmap tồn tại $E$ để bỏ bản ghi đã xóa. Một bitmap của `takes` 1 250 byte, vừa một khối. Hai danh sách $5\,000$ định danh 64 bit chiếm $5\,000\cdot8=40\,000$ byte mỗi danh sách, $\lceil40\,000/4\,096\rceil=10$ khối. Nguồn: ghi chú §5.1 (MĐ 12.36 và đoạn sau, đoạn T3 sau NX 12.37).
- **Quyết định:** thêm (v5, T3; tác giả 2026-12-22): hai hàng "cài đặt" và "KHÔNG" chuyển từ `s05-03b` sang; dòng chi phí đọc theo câu T3 của ghi chú.
- **Số đếm:** dự kiến khoảng 26 (trần 40). **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-03b` — Tính đúng: phép toán trên bitmap

- **Mạch / bước:** mạch 5, bước 8 cho bitmap (bất biến, kết thúc, chi phí; TL 12.35, MĐ 12.36); trang "Tính đúng: …", trần 50 kể cả khi có hình (T13, tác giả 2026-12-22).
- **Mục đích:** nêu bất biến của vòng VÀ và chi phí $\lceil n_r/w\rceil$ không phụ thuộc dữ liệu; cho điểm hòa vốn với TRỘN theo số định danh $m$ (T3).
- **Việc của sinh viên:** tính $\lceil10\,000/32\rceil$; đọc giao điểm $m=157$ trên hình; nói vì sao chi phí tốt nhất bằng xấu nhất.
- **Đối tượng trung tâm:** bảng đánh giá và đồ thị TRỘN $2m-1$ cắt đường AND 313.
- **Dữ kiện kế thừa:** listing `s05-02`, chạy tay `s05-03`, cài đặt `s05-03a`; cận TRỘN của `s04-05`.
- **Sản phẩm; bằng chứng:** 313 phép AND so với tới 9 999 phép so; TRỘN rẻ hơn khi $m\le156$.
- **Mặt trang:**
  - bảng hai cột không tiêu đề (hai hàng "cài đặt", "KHÔNG" của deck `7f41a9d` chuyển sang `s05-03a`):

    | | |
    |---|---|
    | bất biến | sau $t$ vòng, $t$ từ đầu của $Z$ đúng |
    | duy trì | vòng $t$ chỉ ghi $Z[t]$ |
    | kết thúc | $t=\lceil n_r/w\rceil$ |
    | chi phí | $\lceil n_r/w\rceil$, mọi trường hợp |
    | TRỘN | theo dữ liệu, tới $\lvert L_1\rvert+\lvert L_2\rvert-1$ |

  - $$\texttt{takes},\ w=32\colon\quad\underbrace{\lceil10\,000/32\rceil=313}_{(1)}\ll\underbrace{9\,999}_{(2)}$$
  - chú giải `.formula-legend`: "(1) AND · (2) TRỘN tối đa, $5\,000+5\,000-1$"
- **Hình:** `bitmap-merge-breakeven.svg` (mới): trục ngang $m$ từ 0 tới 400; đường TRỘN $2m-1$; đường ngang "AND 313"; giao điểm tại $m=157$; vùng trái nhãn "$m\le156$: TRỘN", nhãn "$64m<n_r$" cạnh vùng đó; nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** mỗi vòng của VÀ xử lý một từ máy độc lập với các từ khác, nên bất biến giữ sau mỗi vòng; khi $t=\lceil n_r/w\rceil$ mọi bit đã xét. Số phép toán không phụ thuộc dữ liệu: 313 là tốt nhất và cũng là xấu nhất. TRỘN hai danh sách $m$ định danh tốn tới $2m-1$ phép so, ít hơn 313 khi $m\le156$; mốc này trùng $64m<n_r$: $64\cdot156=9\,984<10^4<64\cdot157$. Nguồn: ghi chú §5.1 (TL 12.35, MĐ 12.36, đoạn T3 sau NX 12.37), §4.3.
- **Quyết định:** thêm ở deck `270c7c2`; vòng rà 3 (deck `7f41a9d`) thêm hàng duy trì và $9\,999$. Bản v5 (T3, T13): hai hàng cài đặt sang `s05-03a`; dòng "8,2 ms đọc 2 bitmap" sang `s05-03a`; hình hòa vốn thêm, trần 50 kể cả hình.
- **Số đếm:** đo trên deck `270c7c2`: 39; dự kiến v5 khoảng 35 (trần 50 kể cả hình; công cụ đếm trần 30 và báo `SYLL30`, mục 11). **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-04` — Lưu cho mỗi từ khóa một danh sách đảo

- **Mạch / bước:** mạch 5, cải tiến 2: giới hạn của bitmap, ý tưởng, định nghĩa; truy vấn VÀ, HOẶC, VÀ KHÔNG là lời gọi TRỘN (VD 12.24, 12.25).
- **Mục đích:** cho thấy bitmap gọn với điều kiện khớp nhiều, phí chỗ với từ khóa hiếm; định nghĩa danh sách đảo; ba truy vấn là ba lời gọi TRỘN.
- **Việc của sinh viên:** kiểm dự đoán của `s05-01`; dịch ba truy vấn sang TRỘN với $\cap$, $\cup$, $\setminus$ trên hình.
- **Đối tượng trung tâm:** ba danh sách đảo của bốn tài liệu.
- **Mặt trang:** tiêu đề là câu ý tưởng (E1 = B).
  - "**Định nghĩa.** Chỉ mục đảo (inverted index): mỗi từ khóa $x$ một danh sách đảo (posting list) $L(x)$, tăng dần."
  - "Danh sách 64 bit mỗi định danh gọn hơn bitmap khi $64m<n_r$:"
  - $$m=5\,000,\ n_r=10^4\colon\ 320\,000>10^4;\qquad m=10^3,\ n_r=10^6\colon\ 64\,000<10^6$$
  - `<pre>` ba dòng (lời gọi, không đếm):

```
data AND clean      TRỘN([1, 2], [1, 3], ∩) = [1]
data OR base        TRỘN([1, 2], [2, 4], ∪) = [1, 2, 4]
data AND NOT clean  TRỘN([1, 2], [1, 3], ∖) = [2]
```

- **Hình:** `inverted-index-slide.svg` (sửa theo T1). Trái: bốn thẻ tài liệu "1: data clean", "2: data base", "3: clean", "4: base". Giữa: mũi tên ngược, nhãn "đọc ngược". Phải: cột từ khóa data, clean, base, mỗi từ một mũi tên tới hộp danh sách $[1,2]$, $[1,3]$, $[2,4]$, nhãn "tăng dần". Dưới: hai thanh cùng tỉ lệ cho một từ có trong $10^3$ của $10^6$ tài liệu: "bitmap: $10^6$ bit" và "danh sách: 64 000 bit".
- **Ghi chú diễn giả:** dòng thứ nhất của dòng hiển thị trả lời câu dự đoán của `s05-01`: 5 000 bản ghi khớp thì bitmap gọn hơn (NX 12.37); dòng thứ hai: từ khóa hiếm thì danh sách gọn hơn (§5.2). Bốn tài liệu dựa trên DSC Bài tập 10.13, tr. 515. Vết của lời gọi $\cup$: 1 nhỏ hơn 2, xuất 1; 2 bằng 2, xuất 2; $L_1$ hết, phần còn lại xuất 4 (lời giải câu data OR base của VD 12.25). Mỗi từ khóa tra trong một từ điển, ví dụ B+-Tree theo từ khóa; mỗi truy vấn hai từ đọc hai danh sách, $2t_S+(b_1+b_2)\,t_T$. Phi ví dụ: $L(\text{data})=[2,1]$ làm phép giao với $[1,3]$ trả rỗng. Nguồn: ghi chú NX 12.37, §5.2, VD 12.24, Đ 12.38, VD 12.25, MĐ 12.33.
- **Quyết định:** sửa (v41 `s05-06`); vòng 1 G11, M5-6; vòng 2 M5-5, M5-12 … M5-15, W16; ĐG6 bác (vết $\cup$ lấy từ VD 12.25). Bản v5 (T1, tác giả 2026-12-22): bốn tài liệu, $L(\text{base})=[2,4]$, data OR base $=[1,2,4]$, phần còn lại xuất 4 (ghi chú VD 12.24, 12.25 đã sửa theo T1).
- **Số đếm:** đo trên deck `270c7c2`: 28; dự kiến v5 không đổi (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-18`. **Mục tiêu:** 4.

#### `lec12-s05-05` — Ít nhất $k$ trong $q$ từ khóa: cộng dồn số lần bằng TRỘN

- **Mạch / bước:** mạch 5, cải tiến 2: bài toán con, ý tưởng, mã giả TRỘN-LẦN-LƯỢT, bất biến.
- **Mục đích:** phát biểu truy vấn ít nhất $k$ trong $q$ và lý do của nó; listing dùng lại TRỘN với ba nhánh; bất biến của danh sách đếm.
- **Việc của sinh viên:** nói $k=q$ và $k=1$ là VÀ và HOẶC.
- **Mặt trang:** tiêu đề là câu ý tưởng (E1 = B).
  - "**Đầu vào:** $q$ danh sách đảo, tổng dài $T$; $1\le k\le q$. **Đầu ra:** định danh có trong $\ge k$ danh sách."
  - "$k=q$: quá ít tài liệu; $k=1$: quá nhiều."
  - `<pre>` một cột (8 dòng):

```
TRỘN-LẦN-LƯỢT(L[1..q], k)
  D ← L[1], mỗi định danh số lần 1      ▷ khởi tạo
  với i ← 2..q:                         ▷ trộn lần lượt
    D ← TRỘN(D, L[i], ∪) theo định danh:
      ▷ bằng nhau: số lần + 1
      ▷ chỉ ở L[i]: số lần 1
      ▷ chỉ ở D: giữ số lần
  xuất mọi định danh của D có số lần ≥ k  ▷ xuất
```

  - "**Bất biến:** sau lần $i$, số lần của $u$ là số danh sách $L[1..i]$ chứa $u$."
- **Hình:** không (listing).
- **Mật độ trang listing:** một cột 8 dòng; chữ ngoài `<pre>` khoảng 39 (trần 40).
- **Ghi chú diễn giả:** với $k=q$ truy vấn là VÀ của $q$ từ khóa, có thể trả quá ít tài liệu; với $k=1$ là HOẶC, quá nhiều; máy tìm kiếm trả tài liệu chứa ít nhất $k$ trong $q$ từ rồi xếp hạng (`s01-10`). Ba chú thích là ba nhánh của TRỘN với $\cup$ (`s04-02`), thêm việc cộng số lần. Bất biến cho bước *xuất* đúng. Nguồn: ghi chú §5.3 (đoạn dẫn, ĐG5 đã nhận), TL 12.39 và câu sau nó; DSC §31.5; Note 15.1, tr. 721.
- **Quyết định:** gộp (v41 `s05-09`, `s05-10`); K-TRONG-Q giữ ở recitation (điều phối 2026-12-22); vòng 1 M5-2, M5-7; vòng 2 M5-16, M5-17, M5-18: ba nhánh thành ba chú thích, thêm "chỉ ở D: giữ số lần" (cột 8 dòng); $T$ định nghĩa ở "Đầu vào:"; câu lý do của bài toán (ĐG5) không kèm nhãn "Máy tìm kiếm:" để giữ trần.
- **Số đếm:** trước khoảng 26, sau khoảng 39 (chữ ngoài `<pre>`, trần 40); đo trên deck `270c7c2`: 40. **note-topic-id:** `lec-12-topic-19`. **Mục tiêu:** 4.

#### `lec12-s05-06` — Ví dụ: ba từ khóa, $k=2$ ▶

- **Mạch / bước:** mạch 5, cải tiến 2: chạy tay ngay sau listing và chi phí.
- **Mục đích:** chạy TRỘN-LẦN-LƯỢT; đếm phép so; thấy vai trò của $k$ và chi phí tăng theo $q$.
- **Việc của sinh viên:** ghi $D$ sau mỗi lần trộn; đọc kết quả với $k=3$ và $k=1$.
- **Đối tượng trung tâm:** danh sách đếm $D$.
- **Dữ kiện kế thừa:** ba danh sách của `s05-04`; listing `s05-05`.
- **Sản phẩm; bằng chứng:** $D=[(1,2),(2,2),(3,1),(4,1)]$; kết quả $\{1,2\}$; 5 phép so $\le10$.
- **Mặt trang (khi hiện hết):**
  - lượt 4: "$k=3$: không định danh nào; $k=1$: cả bốn."
  - lượt 5: $$\underbrace{\sum_{i=2}^{q}\frac{iT}{q}}_{(1)}=\frac{T(q+1)}2-\frac Tq$$
  - lượt 5: $$T=6,\ q=3\colon\ \underbrace{4}_{i=2}+\underbrace{6}_{i=3}=10\ \ge\ 2+3=5;\qquad q=32\colon\ \approx16{,}5\,T$$
  - chú giải `.formula-legend`: "(1) lần $i$: $D$ tới $(i-1)T/q$, $L[i]$ dài $T/q$"
  - lượt 5: "**Trực quan.** Mỗi định danh của $L(x_1)$ bị so ở $q-1$ lần trộn."
- **Hình:** chồng lớp `kofq-count-run-0..4.svg` (sửa theo T1). Lớp 0: ba hàng danh sách data $[1,2]$, clean $[1,3]$, base $[2,4]$, hai nhãn "q = 3, k = 2" và "T = 6"; hàng $D$ trống bên dưới. Mỗi định danh trong $D$ là một ô có chấm đếm số lần.
- **Fragment** (5 lượt):
  1. *khởi tạo*: hàng $D$ = 1, 2, mỗi ô một chấm;
  2. *trộn lần lượt* với clean: cung ① (1 = 1), ② (2 < 3); ô 1 thêm chấm; ô 3 mới một chấm, nhãn "phần còn lại";
  3. *trộn lần lượt* với base: cung ① (1 < 2), ② (2 = 2), ③ (3 < 4); ô 2 thêm chấm; ô 4 mới một chấm, nhãn "phần còn lại";
  4. *xuất*: ô 1, 2 có hai chấm tô, nhãn "≥ 2"; ô 3, 4 một chấm, tô mờ, nhãn "< 2: bỏ"; dòng $k=3$, $k=1$;
  5. dòng chi phí, dòng thay số, chú giải, "Trực quan.".
- **Ghi chú diễn giả:** lần trộn với clean: 1 bằng 1, 2 nhỏ hơn 3, rồi phần còn lại 3 vào $D$; với base: 1 nhỏ hơn 2, 2 bằng 2, 3 nhỏ hơn 4, rồi chép 4 với số lần 1. Định danh 1, 2 có số lần 2, còn 3, 4 có số lần 1, nên $k=2$ trả $\{1,2\}$, $k=3$ không trả gì và $k=1$ trả cả bốn. Cận $iT/q$ giả sử các danh sách cùng dài $T/q$; ở ví dụ, 4 và 6 là cận của hai lần trộn, 2 và 3 là số đếm thật. Với $k=q$, giao lần lượt bắt đầu từ danh sách ngắn nhất. Nguồn: ghi chú §5.3 (đoạn sau TL 12.39, VD theo T1), câu hỏi tự kiểm tra 2 của §5.
- **Quyết định:** thêm (kế hoạch `s05-06`); vòng 1 G12, M5-8, K15; vòng 2 M5-19 … M5-22. Bản v5 (T1, tác giả 2026-12-22): base $[2,4]$; lần trộn 2 so 1–2, 2–2, 3–4 rồi chép 4; kết quả $\{1,2\}$; "$k=1$: cả bốn"; dòng $4+6=10\ge2+3=5$ không đổi.
- **Số đếm:** đo trên deck `270c7c2`: 27; dự kiến v5 không đổi (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-19`. **Mục tiêu:** 4.

#### `lec12-s05-07` — Bài tập: tính bitmap tồn tại

- **Mạch / bước:** mạch 5, bước 10.
- **Mặt trang:** "Bitmap tồn tại: mỗi vị trí bản ghi một bit, 1 nếu có bản ghi, 0 nếu trống, ví dụ bản ghi đã xóa." "**Câu hỏi (Bài tập 12.4):**" "(a) chỉ ra cách tính bitmap tồn tại từ các bitmap khác;" "(b) giữ cách tính đúng khi có giá trị rỗng, bằng một bitmap giá trị rỗng."
- **Hình:** không.
- **Ghi chú diễn giả:** gợi ý: mỗi bản ghi tồn tại có đúng một giá trị, hoặc giá trị rỗng, trên $A$. Lời giải: $E=B_{a_1}\vee\cdots\vee B_{a_{n_A}}\vee B_{\text{null}}$; kiểm: OR bảy bitmap khoa = `111111111111`. Nguồn: ghi chú Bài tập 12.4; DSC Exercise 14.24, tr. 683.
- **Quyết định:** thêm (kế hoạch `s05-07`): NT-DSFA-14 bước 10; vòng 1 M5-9: câu dẫn theo đề của ghi chú ("ví dụ vị trí của bản ghi đã xóa"); câu trỏ sang 12.15 không thêm.
- **Số đếm:** trước khoảng 70 (đếm lại v3), sau khoảng 57 (đề sách rút gọn theo BT-DSFA-6, trần 60); đo trên deck `270c7c2`: 59. **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

### Mạch 6 — Tổng kết (`#/6`, 9 trang, 10 phút)

Khung NT15: trang tiêu đề, "Vấn đề trung tâm" trả lời có điều kiện theo loại truy vấn (`s06-01`), thủ tục CHỌN-CẤU-TRÚC bằng cây quyết định (`s06-01a`, T5; ngoại lệ NT15 tác giả duyệt 2026-12-22) và chạy tay trên từng truy vấn (`s06-01b`), bảng tổng kết, câu hỏi tự kiểm tra, bài tập cuối mạch cho mục tiêu 5, bài tập về nhà, tài liệu tham khảo; thứ tự trên deck: `s06-00`, `s06-01`, `s06-01a`, `s06-01b`, `s06-02`, `s06-04`, `s06-03`, `s06-05`, `s06-06`. Ngoài CHỌN-CẤU-TRÚC, không có khái niệm mới. Bốn trang `s06-01`, `s06-01b`, `s06-02`, `s06-04` hiện dần (mục nới (c) của NT-DSFA-14, tác giả 2026-12-22), không mang `data-handrun`. Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán (tác giả 2026-12-20).

#### `lec12-s06-00` — 6. Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6." + "Tổng kết"; dòng dẫn "Trên 400 khối của bảng đăng ký học, chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn." (21); từ khóa "loại truy vấn · giả thiết · quét 44 ms".
- **Hình:** không (trang tiêu đề mạch).
- **Ghi chú diễn giả:** kế thừa: bốn cấu trúc và chi phí của mạch 2–5. Việc của mạch: trả lời câu hỏi trung tâm theo loại truy vấn, mỗi lựa chọn kèm giả thiết làm nó hỏng. Đầu ra cho recitation: bốn bài chạy tay kiểm bất biến.
- **Quyết định:** sửa (v41 `s06-00`): bỏ "mục tiêu 2 khối rời", "hòa vốn 10 khối rời" khỏi từ khóa (không có trong ghi chú); vòng 1 M6-1: từ khóa "loại truy vấn · giả thiết · quét 44 ms".
- **Số đếm:** 21 + 9. **note-topic-id:** `## 6`. **Mục tiêu:** 5.

#### `lec12-s06-01` — Vấn đề trung tâm: cấu trúc cho từng loại truy vấn

- **Mạch / bước:** mạch 6; trả lời câu hỏi trung tâm của `s01-05` theo loại truy vấn (một khóa, khoảng, nhiều điều kiện), và nêu trường hợp chỉ mục thua quét.
- **Việc của sinh viên:** trước mỗi cột, nói thời gian và giả thiết của nó; nói giá trị $m$ làm chỉ mục không phân cụm thua quét.
- **Đối tượng trung tâm:** năm cột ms mỗi truy vấn điểm trên cùng trục với vạch 10 ms và vạch quét 44 ms; đường $(4+m)\cdot4{,}1$ cắt vạch 44 ms.
- **Mặt trang (khi hiện hết):**
  - hình chiếm gần cả trang;
  - lượt 7: "**Kết luận:** một khóa: băm, B+-Tree có đệm; khoảng không phân cụm: chỉ mục khi $m\le6$ (đệm rỗng)."
- **Hình:** chồng lớp `throughput-bars-run-0..6.svg` (vẽ lại; `throughput-bars-slide.svg` của v3 không còn dùng trên deck). Trục dọc chung "ms mỗi truy vấn", 0–60; vạch nét đứt "10 ms: 100 lượt/giây"; vạch liền "44 ms" nhãn "quét: 1 định vị + 400 khối", kéo qua hai ô.
  - Lớp 0: ô trái "Một khóa", cột quét 4 + 40 = 44, "1 lần", "đọc liền"; mỗi cột chia phần định vị (lam) và phần truyền (cam).
  - Lớp 1: cột tìm nhị phân 36,9, "9 lần", "tệp xếp".
  - Lớp 2: cột B+-Tree 20,5, "5 lần", "đệm rỗng".
  - Lớp 3: cột B+-Tree có bộ đệm 8,2, "2 lần", "đệm ba mức".
  - Lớp 4: cột băm 4,1, "1 lần", "chỉ điểm", viền nét đứt; trên cột ghi "khoảng 52 ms", "480 thùng liền".
  - Lớp 5: ô phải "Không phân cụm, đệm rỗng": trục $m$ 0–10 ("m: số bản ghi khớp"), đường $(4+m)\cdot4{,}1$ với ngoặc "4 nút", "m lần đọc rời", "4,1 ms"; điểm 41 ($m=6$) và 45,1 ($m=7$); vùng "chỉ mục rẻ hơn" tô nhạt, vùng "quét rẻ hơn" gạch chéo. Cột phải dưới vạch 10 ms "Nhiều điều kiện", "trong bộ nhớ": "TRỘN: 10 000 phép so", "bitmap: 313 AND", "chưa kể đọc bản ghi".
  - Lớp 6: mũi tên ra ngoài khung: "grade phổ biến", "khóa (grade, con trỏ)", "m = 2 000", "109 = 3 + 106 nút", "n = 20: lá ≤ 19", "(109 + 2 000)·4,1", "≥ 8 646,9 ms".
- **Fragment** (7 lượt, NT-DSFA-14 nới (c)): lớp 1 tới lớp 6, rồi dòng "Kết luận:". Lớp sau chỉ thêm; khi hiện hết, hình đủ mọi cột.
- **Ghi chú diễn giả:** câu hỏi trung tâm: bảng 400 khối nhận 100 truy vấn mỗi giây, tức 10 ms mỗi truy vấn; cấu trúc nào chỉ ra khối cần đọc cho một khóa, khoảng hay nhiều điều kiện. Ô trái: chỉ B+-Tree có bộ đệm và băm nằm dưới vạch 10 ms; băm chỉ dùng được khi chỉ mục nằm trong bộ nhớ hay hệ hỗ trợ băm trên đĩa, và chỉ cho truy vấn điểm. Ô phải: chỉ mục không phân cụm đọc 4 nút rồi mỗi bản ghi khớp một lần đọc rời, $(4+6)\cdot4{,}1=41\le44<45{,}1$. Với grade phổ biến, $m=2\,000$: ít nhất $(109+2\,000)\cdot4{,}1=8\,646{,}9$ ms, vì lá chứa nhiều nhất 19 khóa. Ô nhiều điều kiện: bitmap trên hai thuộc tính ít giá trị, 2 khối bitmap, 313 phép AND. Cả bảng chỉ 1,6 MB, vừa bộ đệm. Nguồn: ghi chú Tình huống 12.1, 12.2, §6, NX 12.21.
- **Quyết định:** sửa (v41 `s06-03b`); vòng 1 M6-2, G14; vòng 2 M6-1 … M6-7, W10. Deck `270c7c2` (vòng rà deck mạch 6; hiện dần ở Tổng kết, NT-DSFA-14 nới (c)): tiêu đề thêm "cấu trúc cho từng loại truy vấn" (trang thứ hai `s06-01b` trả lời từng truy vấn); thanh ngang thành cột chung trục với ô phải, vạch 44 ms kéo qua hai ô; mỗi cột hiện một lượt; số 52 ms của băm với truy vấn khoảng lên hình; ô "nhiều điều kiện" thành cột riêng; dòng "Nhắc lại:" bỏ (câu hỏi ở ghi chú diễn giả và ở `s06-01b`); "Kết luận:" nêu băm và $m\le6$ (đệm rỗng).
- **Số đếm:** trước khoảng 30 (v3); đo trên deck `270c7c2`: 18 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-22`. **Mục tiêu:** 5.

#### `lec12-s06-01a` — Thủ tục CHỌN-CẤU-TRÚC: cây quyết định

- **Mạch / bước:** mạch 6, ý tưởng và thủ tục CHỌN-CẤU-TRÚC (T5); ngoại lệ NT15 tác giả đã duyệt 2026-12-22 (Tổng kết có CHỌN-CẤU-TRÚC và cây quyết định). Sau `s06-01`, trước trang chạy tay `s06-01b`.
- **Mục đích:** gom các cấu trúc của mạch 2–5 thành một thủ tục chọn theo loại truy vấn, có bước so với quét.
- **Việc của sinh viên:** đi theo cây cho một truy vấn bất kỳ; nói khi nào lá dẫn tới "quét".
- **Đối tượng trung tâm:** cây quyết định CHỌN-CẤU-TRÚC.
- **Dữ kiện kế thừa:** chi phí của bảng tổng kết (`s06-02`, mạch 2–5).
- **Mặt trang:**
  - hình;
  - "**Kết luận:** mỗi nhánh cho một chỉ mục và chi phí; chỉ mục không rẻ hơn quét thì quét."
- **Hình:** `choose-structure-tree.svg` (mới): gốc "loại truy vấn?" bốn nhánh: "một khóa" → "băm · B+-Tree"; "khoảng" → "B+-Tree"; "nhiều điều kiện" → "ít giá trị?", có → "bitmap", không → "TRỘN"; "từ khóa" → "chỉ mục đảo". Mọi lá dẫn vào ô "≥ quét?", có → "quét". Chi phí ở lá bằng công thức ($h_i+1$, $1+c$, $\lceil n_r/w\rceil$, …); nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** thủ tục CHỌN-CẤU-TRÚC đọc bảng tổng kết theo loại truy vấn: lấy cấu trúc và chi phí ở dòng tương ứng, rồi chọn quét khi chi phí đó không nhỏ hơn $t_S+b_r\,t_T$. Năm truy vấn ở trang kế chạy thủ tục này. Nguồn: ghi chú §6 (đoạn T5).
- **Quyết định:** thêm (v5, T5; tác giả 2026-12-22); NT15 "không thêm thuật toán ở Tổng kết" được nới cho CHỌN-CẤU-TRÚC (`NGUYEN-TAC-HOC-PHAN.md` §6). Không fragment.
- **Số đếm:** dự kiến ≤ 20 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-22`. **Mục tiêu:** 5. **Bài tập:** 12.8, câu hỏi tự kiểm tra §6.

#### `lec12-s06-01b` — Vấn đề trung tâm: trả lời từng truy vấn

- **Mạch / bước:** mạch 6; chạy tay CHỌN-CẤU-TRÚC (`s06-01a`) trên năm truy vấn của mạch 1 và Tình huống 12.1–12.2 (T5).
- **Mục đích:** với mỗi truy vấn, đi theo nhánh của cây, so chi phí chỉ mục với quét, chọn và đánh dấu truy vấn đạt hay vượt 10 ms; cho thấy bảng nhỏ không cần chỉ mục và trường hợp mọi cấu trúc đều vượt 10 ms.
- **Việc của sinh viên:** trước mỗi hàng, nói nhánh và cấu trúc được chọn, đoán ✓ hay ✗.
- **Đối tượng trung tâm:** bảng `Truy vấn | Nhánh | Chỉ mục (ms) | Quét (ms) | Chọn`, năm hàng hiện dần.
- **Dữ kiện kế thừa:** cây `s06-01a`; VD 12.4, 12.5, 12.11, 12.15, 12.16; Tình huống 12.1, 12.2.
- **Sản phẩm; bằng chứng:** bốn truy vấn dưới 10 ms, một truy vấn trên.
- **Mặt trang:**
  - hộp câu hỏi: "**Câu hỏi:** dưới 10 ms?"
  - bảng:

    | Truy vấn | Nhánh | Chỉ mục (ms) | Quét (ms) | Chọn |
    |---|---|---|---|---|
    | giảng viên: $\texttt{ID}=76766$ | một khóa | băm 4,1 | 4,4 | băm ✓ |
    | giảng viên: El Said tới Kim | khoảng | B+-Tree 20,5 | 4,4 | quét ✓ |
    | giảng viên: Finance, lương 80 000 | nhiều điều kiện | giao trước 12,3 | 4,4 | quét ✓ |
    | `takes`: một khóa | một khóa | B+-Tree, đệm 8,2 | 44 | B+-Tree ✓ |
    | `takes`: grade = 'A' | khớp nhiều | > 44 | 44 | quét ✗ |

- **Hình:** không (bảng; hình của bước này là cây `s06-01a`).
- **Fragment** (5 lượt, NT-DSFA-14 mục nới (c)): mỗi lượt một hàng (`<tr class="fragment">`); khi hiện hết, trang đủ năm hàng. Không mang `data-handrun` (trang hiện dần của mạch Tổng kết).
- **Ghi chú diễn giả:** mã 76766 băm vào thùng 0: một khối, 4,1 ms, rẻ hơn quét 4,4 ms. Bảng giảng viên chỉ 4 khối: quét tốn $4+4\cdot0{,}1=4{,}4$ ms, ít hơn 5 nút B+-Tree (20,5 ms) và ít hơn giao trước (đọc hai danh sách rồi khối 3, 12,3 ms), nên bảng nhỏ không cần chỉ mục. Trên `takes`, khóa chính cần ba mức trên trong bộ đệm: 8,2 ms. Với grade phổ biến, $m=2\,000$: chỉ mục không phân cụm tốn ít nhất $(109+2\,000)\cdot4{,}1$ ms, quét 44 ms cũng vượt 10 ms. Nguồn: ghi chú §6 (đoạn bảng nhỏ, đoạn T5), §4.1, NX 12.20, NX 12.21, Tình huống 12.2.
- **Quyết định:** thêm ở deck `270c7c2`; vòng rà 3 (`7f41a9d`): Finance chọn quét 4,4 ms. Bản v5 (T5, tác giả 2026-12-22): trang thành chạy tay của CHỌN-CẤU-TRÚC, thêm cột "Nhánh", "Chỉ mục (ms)", "Quét (ms)".
- **Số đếm:** dự kiến ≤ 40 (trần 40). **note-topic-id:** `lec-12-topic-22`. **Mục tiêu:** 1, 5.

#### `lec12-s06-02` — Bảng tổng kết

- **Mạch / bước:** mạch 6, bảng tổng kết (NT15); trần 75 (tác giả 2026-12-22, T6).
- **Mục đích:** gom mỗi loại truy vấn với cấu trúc, chi phí, thời gian trên ví dụ của bài và giả thiết không được bỏ, theo bảng §6 của ghi chú; hàng nhóm theo hai bài toán.
- **Việc của sinh viên:** trước mỗi nhóm hàng, nói cấu trúc và giả thiết; chọn hàng cho các câu của `s06-04`.
- **Mặt trang:** bảng năm cột; đường kẻ đậm sau nhóm "khoảng" và sau hàng "từ khóa"; ô gộp như deck `7f41a9d`; số và công thức trong ô không đếm:

  | Truy vấn | Cấu trúc | Chi phí | ms | Giả thiết |
  |---|---|---|---|---|
  | một khóa: điểm | B+-Tree | $h_i+1=5$ khối; có đệm: 2 | 20,5; có đệm: 8,2 | nút trong vừa đệm |
  | | băm | $1+c=1$ khối | 4,1 | băm đều, chỉ điểm |
  | khoảng | B+-Tree | $\le4+\lfloor8/10\rfloor+1=5$ nút ($m=8$) | 24,7 | phân cụm |
  | | | $(4+m)(t_S+t_T)$ | ≤ 41 ($m=6$) | không phân cụm, một lá: $m\le6$ |
  | nhiều điều kiện | TRỘN | $\min(\lvert L_1\rvert,\lvert L_2\rvert)$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$ | 8,2 | tăng nghiêm ngặt |
  | ít giá trị | bitmap | $\lceil10\,000/32\rceil=313$ AND | 8,2 | đánh số liền |
  | từ khóa | chỉ mục đảo | $q\,t_S+\sum_ib_i\,t_T$ | 8,2 ($q=2$, $b_i=1$) | $64m<n_r$ |
  | khớp nhiều | quét | $t_S+400\,t_T$ | 44 | $m>6$ |

  - dòng chú giải dưới bảng: "$h_i$: chiều cao · $c$: thùng tràn · $q$: số từ khóa · $b_i$: khối của $L_i$ · $m$: bản ghi khớp"
- **Hình:** không (bảng tổng kết).
- **Fragment** (3 lượt, NT-DSFA-14 mục nới (c)): hai hàng "một khóa: điểm"; hai hàng "khoảng"; bốn hàng còn lại và dòng chú giải.
- **Ghi chú diễn giả:** đơn vị của cột "Chi phí": khối, nút, phép so, phép toán trên từ máy; cột "ms" đổi sang thời gian với $t_S=4$, $t_T=0{,}1$ ms trên `takes` hay ví dụ của bài. Khoảng phân cụm, $m=8$: $5\cdot4{,}1+4+2\cdot0{,}1=24{,}7$ ms (§6, lời giải (b)); không phân cụm: $(4+6)\cdot4{,}1=41$ ms. TRỘN: đọc hai danh sách một khối, 8,2 ms (MĐ 12.33); bitmap: hai bitmap một khối, 8,2 ms; chỉ mục đảo $q=2$, $b_i=1$: 8,2 ms. Băm: $1+c$ khối là kỳ vọng với băm đều, xấu nhất $\lceil n_r/f_r\rceil$. Giả thiết làm lựa chọn hỏng: tệp không xếp theo khóa và $m>6$; hàm băm lệch; thuộc tính nhiều giá trị, $64m<n_r$. Mọi chi phí tính cho đĩa từ và bộ đệm rỗng. Nguồn: ghi chú §6 và tóm tắt chương; MĐ 12.22, 12.25, 12.30, 12.33, 12.36; NX 12.21, 12.26, 12.37.
- **Quyết định:** gộp (v41 `s06-01`, `s06-02`); vòng 1 M6-3, M6-4; vòng 2 M6-9 … M6-14; deck `270c7c2`: bốn cột, hiện dần. Bản v5 (T6, tác giả 2026-12-22): cột "ms" và dòng chú giải ký hiệu; trần 75; nếu lint vượt 75, rút ô "Giả thiết".
- **Số đếm:** đo trên deck `270c7c2`: 60; dự kiến v5 khoảng 70 (trần 75; công cụ báo `SYLL60`, mục 11). **note-topic-id:** `lec-12-topic-20`. **Mục tiêu:** 5.

#### `lec12-s06-04` — Câu hỏi tự kiểm tra

- **Mạch / bước:** mạch 6, câu hỏi tự kiểm tra (NT15: 2–4 câu); câu hỏi của mạch 6 (NT33). Trên deck, trang này đứng trước `s06-03`.
- **Mục đích:** ba câu chọn cấu trúc trên `takes`, lời giải hiện dần trong ô cạnh mỗi câu.
- **Việc của sinh viên:** trả lời từng câu trước khi ô lời giải hiện; nêu kết quả đã dùng.
- **Đối tượng trung tâm:** bảng `Chọn cấu trúc | Lời giải`, ba hàng.
- **Mặt trang (khi hiện hết):**
  - "**Câu hỏi:** trả lời và nêu kết quả đã dùng."
  - bảng:

    | Chọn cấu trúc | Lời giải |
    |---|---|
    | `semester`, `grade` ít giá trị | bitmap; hỏng khi nhiều giá trị |
    | 8 bản ghi, không phân cụm | quét: $(4+8)\cdot4{,}1>44$ |
    | hai danh sách $5\,000$ định danh | bitmap 313 AND; TRỘN $9\,999$ |

- **Hình:** không.
- **Fragment** (3 lượt, NT-DSFA-14 nới (c)): mỗi lượt một ô "Lời giải".
- **Ghi chú diễn giả (kết quả đã dùng):** (1) chỉ mục bitmap trên hai thuộc tính: 2 khối bitmap, 313 phép AND; hỏng khi thuộc tính có nhiều giá trị (MĐ 12.36, NX 12.37). (2) `ID` đứng đầu khóa chính, nên các bản ghi của một sinh viên nằm liền nhau: truy vấn khoảng trên B+-Tree phân cụm, $4+\lfloor8/10\rfloor+1=5$ nút, cộng $t_S+2t_T$ (MĐ 12.18(c)); không phân cụm thì $m=8>6$: $(4+8)\cdot4{,}1=49{,}2>44$, quét rẻ hơn (NX 12.21). (3) TRỘN tới $5\,000+5\,000-1=9\,999$ phép so (MĐ 12.33); bitmap $\lceil10\,000/32\rceil=313$ phép AND, nên chọn bitmap khi thuộc tính ít giá trị. Nguồn: ghi chú §6, câu hỏi tự kiểm tra và lời giải; MĐ 12.33.
- **Quyết định:** sửa (v41 `s06-06`); vòng 1 M6-7; vòng 2 M6-16 … M6-19. Deck `270c7c2` (vòng rà deck mạch 6; hiện dần ở Tổng kết): ba câu thành bảng hai cột, lời giải ngắn hiện dần trên mặt trang thay vì chỉ ở ghi chú diễn giả; câu 2 hỏi trường hợp không phân cụm (lời giải: quét); câu 3 đổi từ "$\lvert L_1\rvert=\lvert L_2\rvert=3$: mấy phép so" sang so TRỘN với bitmap trên hai danh sách $5\,000$ định danh (MĐ 12.33 và 12.36).
- **Số đếm:** trước khoảng 37 (v3); đo trên deck `270c7c2`: 40 (trần 40). **note-topic-id:** `lec-12-topic-23`. **Mục tiêu:** 2, 4, 5.

#### `lec12-s06-03` — Bài tập: chỉ mục trên mọi thuộc tính

- **Mạch / bước:** mạch 6, bài tập cho mục tiêu 5 (NT-DSFA-14 bước 10).
- **Mặt trang:**
  - "**Nhắc lại:** chèn vào B+-Tree ghi tối đa $2h_i+1$ nút; trên `takes` ($h_i=4$): tới 9 nút mỗi chỉ mục."
  - "**Câu hỏi (Bài tập 12.8):** chỉ mục làm truy vấn nhanh hơn. Giải thích vì sao tạo chỉ mục trên mọi thuộc tính và mọi tổ hợp thuộc tính có thể dùng làm khóa tìm kiếm thường là lựa chọn tồi."
- **Hình:** không.
- **Ghi chú diễn giả (lời giải tóm tắt):** gợi ý: xét việc phải làm với mỗi chỉ mục khi chèn, xóa, sửa bản ghi. $k$ B+-Tree cao $h_i$: mỗi lần chèn ít nhất $k(h_i+1)$ lần truy cập khối, tới $2h_i+1=9$ nút ghi mỗi chỉ mục khi tách lan tới gốc (MĐ 12.22); `instructor` có $k=15$ tập thuộc tính hay 64 khóa có thứ tự; $k-1$ chỉ mục không phân cụm phải dày: ít nhất $(k-1)n_r$ mục; lợi ích giảm dần vì chỉ mục không phân cụm khớp nhiều bản ghi còn chậm hơn quét. Kiểm: $15\cdot4=60$ lần, 246 ms, so với 8,2 ms. Lời giải đủ ở `exercises.md`. Nguồn: Bài tập 12.8; DSC Practice Exercise 14.1, tr. 679.
- **Quyết định:** thêm (kế hoạch `s06-03`): chỉ đề; vòng 1 M6-6; vòng 2 M6-15: dòng "Nhắc lại:" có số trên `takes`, $2\cdot4+1=9$ (gọi lại MĐ 12.22, không phải nội dung mới, NT15).
- **Số đếm:** trước khoảng 46, sau khoảng 54 (đề sách, trần 60); đo trên deck `270c7c2`: 58. **note-topic-id:** `lec-12-topic-20`. **Mục tiêu:** 5.

#### `lec12-s06-05` — Bài tập về nhà

- **Mặt trang:** bảng ba cột `Mục | Bài tập | Trên lớp` (cột "Trên lớp" thay dấu "(trên lớp)" sau từng số; số trong ô không đếm):

  | Mục | Bài tập | Trên lớp |
  |---|---|---|
  | Hai bài toán tra cứu trên đĩa | 12.1 | — |
  | Tìm bản ghi theo khóa trên đĩa và B+-Tree | 12.5, 12.10, 12.14, 12.17 | 12.2, 12.9 |
  | Băm tĩnh và băm mở rộng | 12.6, 12.7, 12.12 | 12.3, 12.11 |
  | Chọn bản ghi theo nhiều điều kiện | — | 12.16 |
  | Chỉ mục bitmap, chỉ mục đảo | 12.18 | 12.4, 12.13, 12.15 |
  | Chọn cấu trúc theo loại truy vấn | — | 12.8 |

  Dòng cuối: liên kết "Ghi chú bài giảng · Bài tập".
- **Hình:** không.
- **Ghi chú diễn giả:** cột "Trên lớp" là các bài có trên trang chiếu: 12.2, 12.3, 12.16, 12.4, 12.8 ở cuối mạch, 12.9, 12.11, 12.13, 12.15 ở recitation. Nguồn: `exercises.md`, bảng mục tiêu và bài tập.
- **Quyết định:** sửa (v41 `s06-07`): tên mục theo ghi chú; 12.16 về Mục 4; vòng 2 M6-20: mọi bài có trên trang chiếu được đánh dấu (NT15); v3 đặt dấu này thành cột "Trên lớp", vì chín lần "(trên lớp)" đưa bảng lên khoảng 69 trên trần 60.
- **Số đếm:** trước khoảng 45 (v2 ước), sau khoảng 53 (trần 60); đo trên deck `270c7c2`: 53. **note-topic-id:** `lec-12-topic-24`. **Mục tiêu:** cả năm.
#### `lec12-s06-06` — Tài liệu tham khảo

- **Mặt trang:** Silberschatz, Korth, Sudarshan (2019), *Database System Concepts*, ấn bản 7: §12.3; §13.2–13.3; §13.5; §14.1–14.5; §14.6.1; §14.7; §14.9; §15.2; §15.3.2; §15.3.3; §15.5.3; Note 15.1; §24.3; §24.5; Chương 31 §31.5. Cormen và cộng sự (2022), *Introduction to Algorithms*, ấn bản 4: Chương 2, 18. Liên kết ghi chú. "Bài 13: sắp xếp ngoài bộ nhớ và phép kết nối."
- **Hình:** không.
- **Quyết định:** sửa (v41 `s06-08`): thêm §14.7, Chương 31; vòng 1 M6-8; vòng 2 M6-21: §15.3.2 ghi riêng; thêm §14.6.1 và Note 15.1 (phần tài liệu của ghi chú).
- **Số đếm:** khoảng 52 (trang tham khảo, trần 60); đo trên deck `270c7c2`: 59. **note-topic-id:** `lec-12-topic-25`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 16 trang, 60 phút)

Giữ mã trang, thứ tự và lời giải của v41 (bốn bài 12.9, 12.11, 12.13, 12.15; tác giả cho phép 14 trang). Sửa: tên thủ tục trong "Nhắc lại:" và trong cột bước khớp listing của mạch 2–5; VP-DSFA-9 ("cấu trúc heap" thay "đống"); VP-DSFA-10 ("chỉ mục bitmap" thay "Bitmap Index" trong tiêu đề); K-TRONG-Q có trang bài toán (`s07-08b`: ứng dụng, đầu vào, đầu ra, dữ liệu; T8, T14), listing (`s07-09`), chạy tay hiện dần (`s07-09b`, bảng phép so T7) và trang tính đúng (`s07-09c`, trần 50; mục nới (a), (b) của tác giả 2026-12-22: recitation 15 trang). Các trang lời giải chạy tay listing của mạch 2–5 (`s07-02`, `s07-02b`, `s07-03`, `s07-05`, `s07-05b`, `s07-07`) cũng hiện dần theo bước của lời giải, với `data-handrun` (quyết định điều phối 2026-12-22: fragment chạy tay ở recitation sau listing được phép; đây là bước 6 của NT-DSFA-14, không phải nới P7, không phải câu hỏi cho tác giả). Mỗi trang đề ghi số bài sách ở ghi chú diễn giả. Ghi chú diễn giả không chứa hướng dẫn chấm (NT-DSFA-12). Bản v2 ghi "Mặt trang" cho mọi trang (vòng 1 V20b), theo mặt trang v41 đã sửa.

#### `lec12-s07-00` — 7. Bài tập trên lớp (trang tiêu đề mạch)

- **Mặt trang:** "7." + "Bài tập trên lớp"; dòng dẫn "Ba bài chạy tay tách nút, tách thùng, phép trên bit, và một thuật toán mới: trộn bằng cấu trúc heap." (21 ≤ 25); từ khóa "dựng B+-Tree · tách thùng · chỉ mục bitmap theo khoảng · ít nhất $k$ trong $q$ · bất biến".
- **Hình:** không (trang tiêu đề mạch).
- **Bản v5:** dòng dẫn (NT12, ≤ 25 âm tiết): "Bốn bài kiểm bằng số một bất biến; với 1 000 từ khóa, heap so ≤ 29T lần thay cho 500T." (T8, T7).
- **Ghi chú diễn giả:** mỗi bài dùng listing của một mạch: 12.9 mạch 2, 12.11 mạch 3, 12.13 mạch 5 (bitmap); 12.15 cần một thuật toán mới, K-TRONG-Q, trộn $q$ danh sách một lượt bằng cấu trúc heap; sau mỗi bước, kiểm bất biến của thủ tục vừa chạy.
- **Quyết định:** sửa (v41 `s07-00`); vòng 1 M7-2, K21; vòng 2 M7-17: câu dẫn tách ba bài chạy tay với một thuật toán mới.
- **Số đếm:** 21 + 14.

#### `lec12-s07-01` — Bài tập: dựng B+-Tree bậc 4

- **Mặt trang:** "B+-Tree rỗng, mỗi nút tối đa $n=4$ con trỏ." "Quy ước: nút trong tách 3 | 2 con trỏ." "Chèn lần lượt 2, 3, 5, 7, 11, 17, 19, 23, 29, 31." "**Câu hỏi (Bài tập 12.9):** (a) dựng cây sau mười khóa, ghi cây sau mỗi lần tách; (b) chèn 9; (c) chèn tiếp 10; (d) chèn tiếp 8."
- **Hình:** không.
- **Bản v5:** câu quy ước tách lá viết bằng công thức: "TÁCH-LÁ: $[a,b,c,d]\to[a,b]\mid[c,d]$, $c$ chép lên" thay câu chữ; không dùng khóa thật để khỏi lộ lời giải (T8). Ròng khoảng −3, ≤ 60.
- **Ghi chú diễn giả:** đề 12.9; DSC Practice Exercise 14.3(a), 14.4(a)–(c), tr. 679–680. Quy ước 3 | 2 là $t=\lceil(n+1)/2\rceil=3$ của TÁCH-NÚT-TRONG.
- **Quyết định:** giữ (v41 `s07-01`).
- **Số đếm:** ≈ 45 (đề sách, trần 60); đo trên deck `270c7c2`: 60.

#### `lec12-s07-02` — Bài tập: dựng B+-Tree bậc 4, chèn mười khóa

- **Thuộc tính trang:** `data-handrun="true"`; fragment theo thứ tự lời giải (quyết định điều phối 2026-12-22: chạy tay ở recitation được hiện dần).
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "**Nhắc lại:** TÁCH-LÁ chép khóa đầu của lá mới lên cha; TÁCH-NÚT-TRONG chuyển $K_t$, $t=\lceil(n+1)/2\rceil$."
  - "**Lời giải:**" bảng `Chèn | TÁCH-LÁ | Khóa lên cha`, ba hàng: 7 | [2, 3], [5, 7] | 5; 17 | [5, 7], [11, 17] | 11; 23 | [11, 17], [19, 23] | 19.
- **Hình:** `recit-bplus-a-strip.svg` (mới, thay `recit-bplus-a-slide.svg` ở trang này): dải ba cây nhỏ cùng tỉ lệ, trái sang phải, đúng các trạng thái của lời giải 12.9(a):
  - "sau 7": gốc [5] trên hai lá [2, 3], [5, 7];
  - "sau 17": gốc [5 | 11] trên ba lá [2, 3], [5, 7], [11, 17];
  - "sau 29": gốc [5 | 11 | 19] trên bốn lá [2, 3], [5, 7], [11, 17], [19, 23, 29]; nhãn "gốc đủ 4 con".
  Ở mỗi cây, khóa vừa chép lên gốc viền đậm, nhãn "chép".
- **Fragment** (3 lượt): mỗi lượt hiện một hàng của bảng cùng cây tương ứng (hàng 23 đi với cây "sau 29", sau khi 29 vào lá [19, 23]).
- **Ghi chú diễn giả:** 2, 3, 5 vào lá gốc; 7 làm lá tạm có 4 khóa, TÁCH-LÁ và TẠO-GỐC-MỚI cho gốc [5]; 11 và 19 vào lá cuối không tách; 29 vào lá [19, 23]. Cây sau 29 có gốc đủ 4 con, nên khóa 31 làm gốc tách (trang sau). Nguồn: `exercises.md`, lời giải 12.9(a).
- **Quyết định:** sửa (v41 `s07-02`); vòng 2 M7-7, M7-18 (quyết định điều phối: fragment được phép): hình thành dải ba cây theo đúng các trạng thái của lời giải (nhãn "sau 29", không "sau 23"); cây cuối và hàng 31 sang `s07-02b`.
- **Số đếm:** trước ≈ 29 (deck), sau khoảng 26 (hình, trần 30; số trong bảng không đếm); đo trên deck `270c7c2`: 9. **Mục tiêu:** 2.

#### `lec12-s07-02b` — Bài tập: dựng B+-Tree bậc 4, chèn 31

- **Thuộc tính trang:** `data-handrun="true"`; fragment theo năm lời gọi.
- **Mặt trang (khi hiện hết):** "TÁCH-LÁ: 29 chép lên cha, vẫn ở lá." "TÁCH-NÚT-TRONG ở gốc 5 con: 19 chuyển lên; TẠO-GỐC-MỚI: $h_i=2\to3$." $$t=\lceil5/2\rceil=3\colon\quad P_1,P_2,P_3\ \mid\ P_4,P_5;\qquad K_t=K_3=19$$
- **Hình:** `recit-bplus-31-slide.svg`, sửa: ba giai đoạn trái sang phải.
  - Giai đoạn 1: lá tạm [19, 23, 29, 31] tách thành [19, 23] và [29, 31]; khóa 29 có ở lá mới và ở cha, cả hai viền đậm, nhãn "chép: 29 còn ở lá".
  - Giai đoạn 2: gốc tạm [5 | 11 | 19 | 29] với 5 con, nhãn "5 con > n"; khóa 19 viền đậm.
  - Giai đoạn 3 (cây cuối của 12.9(a)): gốc mới [19]; nút trong [5 | 11] trên [2, 3], [5, 7], [11, 17]; nút trong [29] trên [19, 23], [29, 31]; 19 không còn ở nút trong nào, nhãn "chuyển: 19 rời nút".
  - Chuỗi lời gọi đánh số đặt trên các giai đoạn: "① TÌM-LÁ", "② TÁCH-LÁ", "③ CHÈN-VÀO-CHA", "④ TÁCH-NÚT-TRONG", "⑤ TẠO-GỐC-MỚI".
- **Fragment** (3 lượt): giai đoạn 1 cùng ①②; giai đoạn 2 cùng ③④; giai đoạn 3 cùng ⑤ và dòng hiển thị.
- **Ghi chú diễn giả:** lá giữ mọi khóa, nên 29 vừa ở lá vừa ở cha (chép); nút trong chỉ giữ mốc, nên 19 rời nút trong khi lên gốc (chuyển). Đây là trang duy nhất của bài có TẠO-GỐC-MỚI chạy ở mức nút trong.
- **Quyết định:** sửa (v41 `s07-02b`); vòng 2 M7-8: tô chép 29 và chuyển 19 bằng viền đậm có nhãn chữ; chuỗi lời gọi ①–⑤; cây cuối từ `s07-02` sang đây.
- **Số đếm:** trước ≈ 29 (deck), sau khoảng 24 (hình, trần 30; nhãn ≤ 5 âm tiết); đo trên deck `270c7c2`: 29. **Mục tiêu:** 2.

#### `lec12-s07-03` — Bài tập: dựng B+-Tree bậc 4, chèn 9, 10, 8

- **Thuộc tính trang:** `data-handrun="true"`; fragment theo ba câu (b), (c), (d).
- **Mặt trang:** "**Lời giải:** (b) 9 vào lá [5, 7]." "(c) 10: TÁCH-LÁ, chép 9; CHÈN-VÀO-CHA: cha 4 con, dừng." "(d) 8 vào lá [5, 7]." (các lá sau tách đọc trên hình)
- **Hình:** `recit-bplus-d-slide.svg`, sửa: gốc [19]; nút trong [5 | 9 | 11] trên [2, 3], [5, 7, 8], [9, 10], [11, 17]; nút trong [29] trên [19, 23], [29, 31]. Lá mới [9, 10] tô nền và viền đậm, nhãn "lá mới"; khóa 9 trong [5 | 9 | 11] viền đậm, nhãn "chép 9"; khóa 8 trong [5, 7, 8] gạch dưới, nhãn "8 < 9".
- **Fragment** (3 lượt): (b); (c) cùng lá mới và "chép 9"; (d) cùng khóa 8.
- **Ghi chú diễn giả:** lá [5, 7, 9] đầy khi chèn 10: lá tạm 4 khóa, lá cũ giữ $\lceil4/2\rceil=2$; cha có 4 con, bằng $n$, nên dừng. Lá [5, 7, 9] tách thành [5, 7] và [9, 10]; cha [5 | 9 | 11]. TÌM-LÁ cho 8: $8<19$, rồi $5\le8<9$, lá [5, 7].
- **Quyết định:** sửa (v41 `s07-03`); vòng 1 M7-13; vòng 2 M7-9: tô lá mới [9, 10] và nhãn "chép 9"; v3: số đếm theo deck_lint của mặt trang v2 là 42 (mỗi số trong ngoặc vuông là một từ), nên nội dung lá sau tách chỉ ở hình.
- **Số đếm:** trước khoảng 42 (mặt trang v2), sau khoảng 24 (hình, trần 30); đo trên deck `270c7c2`: 24. **Mục tiêu:** 2.

#### `lec12-s07-04` — Bài tập: băm mở rộng cho mười khóa

- **Mặt trang:** $$x\in\{2,3,5,7,11,17,19,23,29,31\},\qquad h(x)=x\bmod8,\qquad g=0$$ "Mỗi thùng 3 bản ghi; $h(x)$ viết thành 3 bit." "Quy ước: tra $g$ bit đầu; thùng đầy: *kiểm luật dừng* trước, rồi NHÂN-ĐÔI-BẢNG hay TÁCH-THÙNG." "**Câu hỏi (Bài tập 12.11):** (a) tính $h(x)$; (b) chèn lần lượt; sau mỗi lần tách, ghi $g$, các mục, nội dung, $g_j$; (c) ghi cấu trúc cuối."
- **Hình:** không.
- **Ghi chú diễn giả:** đề 12.11; DSC Exercise 24.6, tr. 1205. Luật dừng của bài: $g_j=3$, hay mọi bản ghi của thùng cùng giá trị băm, thì nối thùng tràn (điều kiện này ghi trên mặt trang lời giải `s07-05`). Ở bài này giá trị băm dài 3 bit, nên luật dừng chạy khi $g_j=3$, thay cho 32 ở `s03-05`.
- **Quyết định:** giữ đề (v41 `s07-04`); vòng 1 M7-3: dòng "Quy ước:" đặt *kiểm luật dừng* trước nhân đôi và tách, theo thứ tự của listing `s03-05`; ghi đủ $h$, sức chứa 3, bit đầu; v3: mười khóa vào dòng hiển thị (v2 đếm thật khoảng 83), điều kiện luật dừng sang dòng (b) của lời giải.
- **Số đếm:** trước khoảng 83, sau khoảng 53 (đề sách, trần 60); đo trên deck `270c7c2`: 57.

#### `lec12-s07-05` — Bài tập: băm mở rộng cho mười khóa, lời giải (1)

- **Thuộc tính trang:** `data-handrun="true"`; fragment theo lớp hình.
- **Mặt trang:**
  - "**Lời giải:** (a)" bảng hai hàng: hàng $x$: 2, 3, 5, 7, 11, 17, 19, 23, 29, 31; hàng $h(x)$: 010, 011, 101, 111, 011, 001, 011, 111, 101, 111.
  - "(b) Luật dừng không chạy: $g_j<3$, và không thùng đầy nào có mọi giá trị băm trùng nhau."
  - $$g_j=g\colon\quad2^{g-g_j}=2^0=1$$
- **Hình:** chồng lớp `recit-hash-19-run-0..3.svg` (mới; thay bảng `Chèn | Thùng đầy | g | Mục, nội dung, g_j` của v3): ba bảng địa chỉ thùng, mỗi thùng 3 ô, bit đang xét gạch dưới và đậm, khóa vừa chèn viền đậm. Chèn 7: $g=1$; mục 0 trỏ A [2, 3], mục 1 trỏ B [5, 7], cả hai $g_j=1$; nhãn "nhân đôi, tách bit 1". Chèn 17: $g=2$; 00 trỏ A [17], 01 trỏ C [2, 3, 11], 10, 11 trỏ B [5, 7]; nhãn "tách lệch: A rỗng", "thử lại: 17 vào A". Chèn 19: $g=3$; 000, 001 trỏ A [17]; 010 trỏ C [2]; 011 trỏ D [3, 11, 19]; 100–111 trỏ B [5, 7]; nhãn "nhân đôi, tách bit 3".
- **Fragment** (3 lượt): mỗi lượt một bảng địa chỉ (chèn 7, 17, 19).
- **Ghi chú diễn giả:** chèn 17: TÁCH-THÙNG theo bit 2 đưa cả 2, 3, 11 (bit 2 bằng 1) sang C, A rỗng, *thử lại* đặt 17 vào A. Chèn 19: C có 3 và 11 cùng giá trị băm 011 nhưng 2 khác, nên luật dừng không chạy.
- **Quyết định:** sửa (v41 `s07-05`); vòng 1 M7-3; vòng 2 M7-10. Deck `270c7c2` (vòng rà deck mạch 7): bảng trạng thái thành hình chồng lớp (mục 12 mục 22: nội dung thùng ở hình, không lặp trên chữ); dòng hiển thị $2^{g-g_j}=1$ ghi vì sao thùng đầy với $g_j=g$ phải nhân đôi.
- **Số đếm:** trước khoảng 38 (v3); đo trên deck `270c7c2`: 21 (trang có hình, trần 30). **Mục tiêu:** 3.

#### `lec12-s07-05b` — Bài tập: băm mở rộng cho mười khóa, lời giải (2)

- **Thuộc tính trang:** `data-handrun="true"`; fragment theo ba lần chèn.
- **Mặt trang:** "Chèn 23 vào B. Chèn 29: B đầy, $g_B<g$: TÁCH-THÙNG, không NHÂN-ĐÔI-BẢNG." "Số mục trỏ tới B:" $$2^{g-g_B}\colon\quad2^{3-1}=4\ \to\ 2^{3-2}=2$$ "Chèn 31 vào E. (c) Không thùng nào phải nối tràn:" $$2+1+1+2+2=8=2^3$$
- **Hình:** `recit-hash-29-slide.svg`, sửa: bảng địa chỉ 8 mục 000–111 bên trái, thùng bên phải, cấu trúc cuối $g=3$: A(000, 001) [17]; C(010) [2]; D(011) [3, 11, 19]; B(100, 101) [5, 29]; E(110, 111) [7, 23, 31]. Hai mũi tên từ mục 110, 111 vẽ nét đứt tới vị trí cũ B và nét liền tới E mới; nhãn cạnh B "4 mục còn 2"; mỗi thùng ghi $g_j$ ở góc.
- **Fragment** (3 lượt): chèn 23; chèn 29 cùng hai mũi tên đứt và nhãn "4 mục còn 2"; chèn 31 và dòng (c).
- **Ghi chú diễn giả:** TÁCH-THÙNG theo bit 2: 5 (101) ở B, 7 và 23 (111) sang E; *thử lại* đặt 29 vào B. Tổng số mục trỏ tới các thùng bằng $2^g$, đúng (I2).
- **Quyết định:** sửa (v41 `s07-05b`); vòng 2 M7-12: mũi tên đứt 110, 111, nhãn "4 mục còn 2", công thức $2^{g-g_B}$ trong dòng hiển thị.
- **Số đếm:** trước ≈ 29 (deck), sau khoảng 28 (hình, trần 30; v3 đếm lại ra 36 rồi để nội dung thùng ở hình); đo trên deck `270c7c2`: 29. **Mục tiêu:** 3.

#### `lec12-s07-06` — Bài tập: chỉ mục bitmap trên lương theo bốn khoảng

- **Mặt trang:** hai bảng nhỏ (số trong ô không đếm):

  | Bản ghi | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | Lương (nghìn) | 65 | 90 | 40 | 95 | 60 | 87 | 75 | 62 | 80 | 72 | 92 | 80 |

  | Khoảng | S1 | S2 | S3 | S4 |
  |---|---|---|---|---|
  | Lương (nghìn) | dưới 50 | 50 tới dưới 60 | 60 tới dưới 70 | từ 70 |

  "11 mức lương; theo khoảng: 4 bitmap." "**Câu hỏi (Bài tập 12.13):** (a) dựng chỉ mục bitmap trên lương theo bốn khoảng; (b) dùng nó tìm giảng viên Finance (bản ghi 2, 9) có lương từ 80 nghìn."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** đề 12.13; DSC Practice Exercise 14.13, tr. 681. Bitmap theo khoảng như hai khoảng lương của `s05-01`.
- **Quyết định:** sửa (v41 `s07-06`): tiêu đề và câu (a) theo VP-DSFA-10; v3: lương và bốn khoảng thành hai bảng nhỏ (v2 đếm thật khoảng 76, mỗi số một từ).
- **Số đếm:** trước khoảng 76, sau khoảng 55 (đề sách, trần 60); đo trên deck `270c7c2`: 55.

#### `lec12-s07-07` — Bài tập: chỉ mục bitmap trên lương theo bốn khoảng, lời giải

- **Thuộc tính trang:** `data-handrun="true"`; fragment: bốn bitmap khoảng, hàng Finance và VÀ, phần kiểm và chi phí.
- **Mặt trang (khi hiện hết):**
  - hình;
  - lượt 3: "S4 chứa trọn “từ 80”: VÀ cho ứng viên; kiểm lương 2, 9: cả hai thỏa." "Đọc rời khối 1, 3:" $$2\,(\tB{4}+\tA{0{,}1})=8{,}2\ \text{ms}\ >\ \tB{4}+4\cdot\tA{0{,}1}=4{,}4\ \text{ms}$$ "**Kết luận:** quét 4 khối rẻ hơn."
- **Hình:** chồng lớp `recit-bitmap-run-0..3.svg` (mới; thay bảng `Bitmap | Bit` của v3): lưới 12 cột bản ghi, vạch đậm chia khối 1–4; hàng "Lương (nghìn)": 65, 90, 40, 95, 60, 87, 75, 62, 80, 72, 92, 80. Lớp 1: S1 `001000000000`, S2 `000000000000`, S3 `100010010000`, S4 `010101101111` (từ 70). Lớp 2: Finance `010000001000` và VÀ `010000001000`. Lớp 3: ô 7, 10 của S4 gạch dưới, nhãn "7, 10: dưới 80"; cột 2 và 9 viền đậm, nhãn "2, 9: kiểm lương".
- **Fragment** (3 lượt): lớp 1; lớp 2; lớp 3 cùng khối chữ.
- **Ghi chú diễn giả:** mỗi cột có đúng một bit 1 trong bốn bitmap khoảng. Bitmap nằm trong bộ nhớ, nên phép VÀ không đọc khối nào. Bản ghi 2 ở khối 1, bản ghi 9 ở khối 3; hai khối rời, mỗi khối một lần định vị (VD 12.4); quét bảng 4 khối liền nhau tốn $4+4\cdot0{,}1=4{,}4$ ms (VD 12.2). Với 400 khối của `takes`, phép so đổi chiều.
- **Quyết định:** sửa (v41 `s07-07`); vòng 2 M7-5. Deck `270c7c2` (vòng rà deck mạch 7): bảng bit thành lưới hình chồng lớp có hàng lương và vạch khối; câu "S4 gồm cả lương dưới 80" thành nhãn hình; chữ và chi phí hiện ở lượt cuối.
- **Số đếm:** trước khoảng 40 (v3); đo trên deck `270c7c2`: 28 (trang có hình, trần 30). **Mục tiêu:** 4.

#### `lec12-s07-08` — Bài tập: tài liệu chứa ít nhất $k$ trong $q$ từ khóa

- **Mặt trang:**
  - "**Nhắc lại:** cấu trúc heap nhỏ nhất (min-heap), $q$ phần tử: VUN-HEAP $O(q)$; LẤY-ĐỈNH, ĐẨY-VÀO $O(\log(q+1))$."
  - "**Câu hỏi (Bài tập 12.15):** tìm tài liệu chứa ít nhất $k$ trong $q$ từ khóa: (a) đề xuất thuật toán hiệu quả, giải thích vì sao đúng; (b) tính chi phí theo $q$ và $T$."
- **Hình:** không.
- **Ghi chú diễn giả:** đề 12.15; DSC Exercise 15.13, tr. 738. VUN-HEAP dựng heap từ $q$ phần tử; LẤY-ĐỈNH lấy phần tử nhỏ nhất; ĐẨY-VÀO thêm một phần tử. Dữ liệu, đầu vào, đầu ra ở trang kế.
- **Quyết định:** sửa (v41 `s07-08`); VP-DSFA-9; vòng 1 M7-6; vòng 2 M7-14. Bản v5 (T8, tác giả 2026-12-22): dòng dữ liệu và dòng $k=q$, $k=1$ chuyển sang `s07-08b`; giữ "Nhắc lại" và câu hỏi nguyên văn.
- **Số đếm:** đo trên deck `270c7c2`: 60; dự kiến v5 khoảng 45 (đề sách, trần 60). **Mục tiêu:** 4.

#### `lec12-s07-08b` — Bài tập 12.15: dữ liệu, đầu vào, đầu ra

- **Mạch / bước:** recitation, bài toán của Bài tập 12.15 (T8, T14; NT24: dữ liệu từ bài tập), sau đề `s07-08`, trước listing `s07-09`.
- **Mục đích:** nêu ứng dụng thực, đầu vào, đầu ra và dữ liệu của bài toán ít nhất $k$ trong $q$ từ khóa; hai trường hợp biên $k=q$, $k=1$.
- **Việc của sinh viên:** đọc ba danh sách; nói kết quả khi $k=q$ và $k=1$.
- **Đối tượng trung tâm:** ba danh sách đảo của bốn tài liệu.
- **Dữ kiện kế thừa:** VD 12.24 (bốn tài liệu, `s05-04`); TRỘN-LẦN-LƯỢT `s05-05`.
- **Mặt trang:**
  - "**Ứng dụng:** máy tìm kiếm trả tài liệu chứa ít nhất $k$ trong $q$ từ khóa."
  - "**Đầu vào:** $q$ danh sách đảo tăng nghiêm ngặt, tổng dài $T$; $k$."
  - "**Đầu ra:** định danh có trong ít nhất $k$ danh sách, theo thứ tự tăng."
  - $$\begin{aligned}L(\text{data})&=[1,2]\\L(\text{clean})&=[1,3]\\L(\text{base})&=[2,4]\end{aligned}\qquad q=3,\ k=2,\ T=6$$
  - "$k=q$: VÀ; $k=1$: HOẶC."
- **Hình:** không.
- **Ghi chú diễn giả:** hệ truy hồi thông tin thường trả tài liệu chứa nhiều, không nhất thiết mọi, từ khóa; bước trộn sửa dễ để xuất tài liệu chứa ít nhất $k$ trong $n$ từ khóa (DSC Note 15.1, tr. 721). Bốn tài liệu "data clean", "data base", "clean", "base"; $T$ là tổng độ dài ba danh sách. Nguồn: ghi chú §1.4 (ứng dụng), VD 12.24; `exercises.md`, Bài tập 12.15.
- **Quyết định:** thêm (v5, T8, T14; tác giả 2026-12-22): `s07-08` đã đúng 60; thêm Đầu vào, Đầu ra, ứng dụng vào đó vượt trần, nên tách trang (recitation 16, trần đã duyệt); dữ liệu theo T1 ($L(\text{base})=[2,4]$).
- **Số đếm:** dự kiến khoảng 34 (trang "Bài tập …", trần 60). **Mục tiêu:** 4. **Bài tập:** 12.15.

#### `lec12-s07-09` — Bài tập: tài liệu chứa ít nhất $k$ trong $q$ từ khóa, lời giải (1)

- **Mặt trang:**
  - "TRỘN-LẦN-LƯỢT so một định danh ở tới $q-1$ lần trộn; $q=32$: $\approx16{,}5\,T$ phép so."
  - "**Lời giải:** trộn cả $q$ danh sách một lượt bằng cấu trúc heap; mỗi định danh qua heap đúng một lần."
  - `<pre>` một cột (11 dòng; điều kiện vòng trong theo TL 12.40, ĐG1 đã nhận):

```
K-TRONG-Q(L[1..q], k)
  H ← VUN-HEAP(phần tử đầu của mỗi
        L[ℓ] khác rỗng, kèm ℓ)
  trong khi H khác rỗng:
    u ← định danh ở đỉnh H; đếm ← 0      ▷ lấy ra
    trong khi H khác rỗng
          và đỉnh H có định danh u:
      (u, ℓ) ← LẤY-ĐỈNH(H); đếm ← đếm + 1
      nếu L[ℓ] còn phần tử:
        ĐẨY-VÀO(H, phần tử kế của L[ℓ], ℓ)
    nếu đếm ≥ k: xuất u                  ▷ xuất
```

- **Hình:** không (listing).
- **Mật độ trang listing:** một cột 11 dòng (≤ 14); chữ ngoài `<pre>` khoảng 39 (trần 40).
- **Ghi chú diễn giả:** dòng đầu là giới hạn của TRỘN-LẦN-LƯỢT: mỗi định danh của $L(x_1)$ bị so ở cả $q-1$ lần trộn (§5.3); $16{,}5\,T$ là $T(q+1)/2-T/q$ với $q=32$ (`s05-06`). Điều kiện "H khác rỗng" ở vòng trong cần cho lần lấy định danh cuối: sau LẤY-ĐỈNH cuối, heap rỗng và không còn đỉnh để so. Chi phí $O(q)+O(T\log(q+1))$ ở trang sau.
- **Quyết định:** sửa (v41 `s07-09`); vòng 1 M7-8; vòng 2 M7-1: dòng giới hạn đặt trước listing, theo câu của ghi chú §5.3, bỏ $O(\cdot)$ (chi phí của K-TRONG-Q ở `s07-09b`); câu lời giải thêm "mỗi định danh qua heap đúng một lần" (§5.3).
- **Số đếm:** trước ≈ 40 (deck), sau khoảng 39 (chữ ngoài `<pre>`, trần 40); đo trên deck `270c7c2`: 40. **Mục tiêu:** 4.

#### `lec12-s07-09b` — Bài tập: tài liệu chứa ít nhất $k$ trong $q$ từ khóa, lời giải (2) ▶

- **Thuộc tính trang:** `data-handrun="true"`; fragment như trang chạy tay của phần giảng (NT-DSFA-14 bước 6).
- **Mặt trang (khi hiện hết):**
  - lượt 6: "**Bất biến:** heap giữ phần tử đầu chưa lấy của mỗi danh sách còn phần tử; giữ được vì mỗi LẤY-ĐỈNH kèm ĐẨY-VÀO phần tử kế."
  - lượt 6: $$\underbrace{O(q)}_{(1)}+\underbrace{O(T\log(q+1))}_{(2)}$$ chú giải "(1) VUN-HEAP · (2) $T$ lần LẤY-ĐỈNH".
  - lượt 6, bảng so phép so (T7, số của `exercises.md` 12.15):

    | $q$ | trộn lần lượt | heap | thay đỉnh |
    |---|---|---|---|
    | 32 | $16{,}5T$ | $\le17T$ | $\le12T$ |
    | 1 000 | $\approx500T$ | $\le29T$ | $\le20T$ |

  - dòng chú giải: "LẤY-ĐỈNH $\le2\lfloor\log_2q\rfloor$, ĐẨY-VÀO $\le\lfloor\log_2q\rfloor$, so với $u$ $\le2T$"
- **Hình:** chồng lớp `kofq-heap-run-0..5.svg` (6 lớp, thêm 1 so với v4), ba ô cố định:
  - ô trái "danh sách": data $[1,2]$, clean $[1,3]$, base $[2,4]$, nhãn "k = 2"; phần tử vừa LẤY-ĐỈNH gạch ngang tại chỗ;
  - ô giữa "heap": cây nhỏ, mỗi nút (định danh, tên danh sách);
  - ô phải "xuất": nhóm các bản sao của một định danh, ngoặc ghi "đếm 2" hay "đếm 1"; định danh xuất ghi bên phải, nhóm bị loại ghi "loại"; nhãn chung "ra liền nhau".
- **Fragment** (6 lượt):
  1. VUN-HEAP: (1, data), (1, clean), (2, base);
  2. *lấy ra* $u=1$: LẤY-ĐỈNH (1, data), ĐẨY-VÀO (2, data); LẤY-ĐỈNH (1, clean), ĐẨY-VÀO (3, clean); "đếm 2", *xuất* 1;
  3. *lấy ra* $u=2$: LẤY-ĐỈNH (2, data), data hết; LẤY-ĐỈNH (2, base), ĐẨY-VÀO (4, base); "đếm 2", *xuất* 2;
  4. *lấy ra* $u=3$: LẤY-ĐỈNH (3, clean), clean hết; "đếm 1", **loại**;
  5. *lấy ra* $u=4$: LẤY-ĐỈNH (4, base), base hết; "đếm 1", **loại**; heap rỗng; nhãn "kết quả {1, 2}", "6 LẤY-ĐỈNH, 3 ĐẨY-VÀO";
  6. dòng "Bất biến:", công thức, bảng T7 và dòng chú giải.
- **Ghi chú diễn giả:** 6 lần LẤY-ĐỈNH bằng $T$, 3 lần ĐẨY-VÀO bằng $T-q$. Đỉnh heap nhỏ nhất trong mọi phần tử còn lại, nên mọi bản sao của $u$ ra liền nhau và vòng trong đếm đủ (MĐ 12.41). Bảng: với $q=32$, heap thường ($\le17T$) ngang trộn lần lượt ($16{,}5T$), chỉ bản thay đỉnh ($\le12T$) thắng; với $q=1\,000$, heap thắng khoảng 17 lần. Lợi thế chắc chắn của heap là bộ nhớ: $q$ phần tử thay cho tới $T$ cặp. Nguồn: ghi chú TL 12.40, VD 12.26, MĐ 12.41; `exercises.md`, Bài tập 12.15, lời giải (b).
- **Quyết định:** sửa (v41 `s07-09b`); vòng 1 M7-10 … M7-12, K12; vòng 2 M7-3, M7-4, M7-19, M7-20. Bản v5 (T1, T7, tác giả 2026-12-22): vết bốn nhóm theo base $[2,4]$, thêm lớp $u=4$; bảng phép so của T7 (đếm cả phép so với $u$) ở lượt cuối.
- **Số đếm:** đo trên deck `270c7c2`: 27; dự kiến v5 ≤ 30 (trang có hình, trần 30; số trong ô bảng không đếm). **Mục tiêu:** 4.

#### `lec12-s07-09c` — Tính đúng: K-TRONG-Q

- **Mạch / bước:** recitation, Bài tập 12.15, bước 8 của K-TRONG-Q (bất biến, chi phí; MĐ 12.41); trang "Tính đúng: …", trần 50 (NT-DSFA-14 nới (b)).
- **Mục đích:** nêu bất biến của cấu trúc heap với khởi tạo, duy trì, đếm đúng, kết thúc; so chi phí $O(q+T\log(q+1))$ với TRỘN-LẦN-LƯỢT khi $q=32$.
- **Việc của sinh viên:** kiểm bất biến trên vết `s07-09b`; tính $\log_233\approx5$ và $(q+1)/2=16{,}5$.
- **Đối tượng trung tâm:** bảng đánh giá năm hàng và dòng so chi phí.
- **Dữ kiện kế thừa:** listing `s07-09`, chạy tay `s07-09b`; cận TRỘN-LẦN-LƯỢT `s05-05`.
- **Sản phẩm; bằng chứng:** khoảng 5 so với 16,5 phép so mỗi phần tử.
- **Mặt trang:**
  - bảng hai cột không tiêu đề:

    | | |
    |---|---|
    | bất biến | heap: đầu chưa lấy của mỗi danh sách |
    | khởi tạo | VUN-HEAP các phần tử đầu |
    | duy trì | lấy ở $\ell$, đẩy phần tử kế của $\ell$ |
    | đếm đúng | phần tử $<u$ đã ra: mọi bản sao $u$ trong heap |
    | kết thúc | heap rỗng: xét hết |

  - $$O(q+T\log(q+1));\qquad q=32\colon\ \log_2 33\approx5\ <\ \tfrac{q+1}{2}=16{,}5$$
  - chú giải `.formula-legend`: "$\log_2 33$: heap · $\tfrac{q+1}{2}$: TRỘN-LẦN-LƯỢT"
- **Hình:** không (bảng đánh giá; hình của bài ở `s07-09b`).
- **Bản v5:** các ô ví dụ "khởi tạo", "duy trì", "đếm đúng" vẫn đúng với base $[2,4]$ (T1), không đổi; ≤ 50. Ghi chú diễn giả: "3 phần tử vào heap khi khởi tạo, 3 phần tử vào sau" giữ.
- **Ghi chú diễn giả:** bất biến đúng sau VUN-HEAP. Mỗi LẤY-ĐỈNH lấy phần tử của danh sách $\ell$, ĐẨY-VÀO đưa vào phần tử kế của $\ell$, nên bất biến giữ. Đỉnh heap bé nhất trong mọi phần tử còn lại, nên định danh ra theo thứ tự không giảm; danh sách tăng nghiêm ngặt chứa $u$ đúng một lần, nên vòng trong đếm đúng số danh sách chứa $u$. Mỗi trong $T$ phần tử vào và ra heap đúng một lần, mỗi lần $O(\log(q+1))$. Ở ví dụ ba danh sách, 3 phần tử vào heap khi khởi tạo, 3 phần tử vào sau. Nguồn: ghi chú §5.3 (MĐ 12.41 và chứng minh, TL 12.39); `exercises.md`, lời giải Bài tập 12.15.
- **Quyết định:** thêm (deck `270c7c2`, sau vòng rà deck mạch 7; trần 15 trang recitation, trần 50 cho trang tính đúng): K-TRONG-Q chỉ lên deck ở recitation (mục 12 mục 10), nên bước 8 của nó cũng ở đây. `deck_lint.py` báo `SYLL40` (47, dưới trần 50 đã nới) và `CELL6` ở ba ô.
- **Số đếm:** mới; đo trên deck `270c7c2`: 47 (trần 50). **Mục tiêu:** 4.

#### `lec12-s07-10` — Tổng kết bốn bài tập: bất biến được kiểm

- **Mặt trang:** bảng `Bài | Bước chạy tay | Tính chất được kiểm | Số kiểm`:

  | Bài | Bước chạy tay | Tính chất được kiểm | Số kiểm |
  |---|---|---|---|
  | 12.9 | TÁCH-LÁ, TÁCH-NÚT-TRONG | mọi lá cùng mức | $h_i=2\to3$, cả 5 lá |
  | 12.11 | NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG | $2^{g-g_j}$ mục mỗi thùng | $2+1+1+2+2=8$ |
  | 12.13 | VÀ | S4 chứa mọi lương từ 80 | 2, 4, 6, 9, 11, 12 thuộc S4 |
  | 12.15 | LẤY-ĐỈNH, ĐẨY-VÀO | heap giữ phần tử đầu chưa lấy của mỗi danh sách | 6 lần LẤY-ĐỈNH bằng $T$ |

  "**Kết luận:** mỗi bước chạy tay giữ một bất biến; kiểm bằng một số."
- **Hình:** không (bảng).
- **Bản v5:** dòng "Kết luận: mỗi tính chất kiểm được bằng một số." thay bằng "**Câu hỏi:** 12.15 với $k=1$? **Lời giải:** $\{1,2,3,4\}$, mọi định danh." (T14; đáp án theo `exercises.md` 12.15, "Kiểm tra lại"). Hàng 12.15 của bảng: "$u=2$: data, base trong heap, đếm 2" vẫn đúng với base $[2,4]$. Ròng khoảng 0, ≤ 60.
- **Ghi chú diễn giả:** tính chất của 12.9 là phần "cân bằng" của Đ 12.13; của 12.11 là (I2); của 12.13 là định nghĩa bitmap theo khoảng; của 12.15 là bất biến của MĐ 12.41.
- **Quyết định:** sửa (v41 `s07-10`); vòng 2 M7-15: cột "Bất biến" đổi tên "Tính chất được kiểm" (cột gồm cả định nghĩa bitmap theo khoảng, không chỉ bất biến).
- **Số đếm:** trước khoảng 64 (đếm lại v3), sau khoảng 60 (tiêu đề "Tổng kết …", trần 60); đo trên deck `270c7c2`: 60. **Mục tiêu:** 2, 3, 4.

## 7. Bảng `Mục tiêu | Trang deck | Bài tập` (NT34)

| Mục tiêu (`s01-03`) | Trang deck | Bài tập cuối mạch, trên lớp | Bài tập về nhà |
|---|---|---|---|
| 1. Tính thời gian quét, tìm nhị phân theo lần truyền, định vị | `s01-02`, `s01-06`, `s01-07`, `s01-08`, `s01-04b`, `s01-11`, `s02-01`, `s02-02`, `s02-03`, `s02-05`, `s06-01`, `s06-01b` | 12.1 (`s01-11`) | 12.1, 12.14, 12.16 |
| 2. Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao | `s02-04` … `s02-18` (gồm `s02-17b`), `s06-04` | 12.2 (`s02-18`); 12.9 (`s07-01` … `s07-03`) | 12.5, 12.10, 12.14, 12.16, 12.17 |
| 3. Chèn trên băm; chứng minh bất biến bảng địa chỉ thùng | `s03-00b`, `s03-01` … `s03-11` (gồm `s03-02b`) | 12.3 và câu băm mở rộng (`s03-11`); 12.11 (`s07-04` … `s07-05b`) | 12.6, 12.7, 12.12 |
| 4. Tính giao, hợp, hiệu bằng trộn, bitmap, danh sách đảo | `s01-09`, `s04-00b`, `s04-01`, `s04-01b`, `s04-02` … `s04-06` (gồm `s04-05b`), `s05-01` … `s05-07` (gồm `s05-03a`, `s05-03b`), `s06-04` | 12.16 và câu TRỘN (`s04-06`), 12.4 (`s05-07`); 12.13, 12.15 (`s07-06` … `s07-10`, gồm `s07-08b`, `s07-09c`) | 12.18 |
| 5. Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng | `s01-10`, `s01-05`, `s02-17`, `s02-17b`, `s03-00b`, `s03-10`, `s06-01`, `s06-01a`, `s06-01b`, `s06-02`, `s06-04`, `s06-03` | 12.8 (`s06-03`); câu hỏi tự kiểm tra §6 (`s06-04`) | 12.16, 12.17 |

Mọi trang nội dung phục vụ ít nhất một mục tiêu (cột "Mục tiêu" của mục 6); trang bìa, nội dung, tài liệu tham khảo là khung NT11, NT15. Bảy trang thêm của bản v4 đều có mục tiêu: `s02-17b` (2, 5), `s03-00b` (3, 5), `s04-00b` (4), `s04-01b` (4), `s05-03b` (4), `s06-01b` (1, 5), `s07-09c` (4). Sáu trang thêm của v5 cũng vậy: `s01-11` (1; Bài tập 12.1), `s03-02b` (3; 12.11), `s04-05b` (4), `s05-03a` (4), `s06-01a` (5; 12.8 và câu hỏi tự kiểm tra §6), `s07-08b` (4; 12.15). Không có trang nào chỉ phục vụ nội dung ngoài mục tiêu, nên không trang nào chuyển xuống ghi chú diễn giả theo NT34. Năm dòng mục tiêu trên `s01-03` không đổi so với v3.

## 8. Câu hỏi của các mạch (NT33)

| Mạch | Trang | Câu hỏi | Phương án hay kết quả | Hiểu nhầm nhắm tới | Lời giải trên mặt trang |
|---|---|---|---|---|---|
| 1 | `s01-07` | cách nào đọc xong trước? | tìm nhị phân · quét tuyến tính · như nhau | chỉ đếm khối; coi $t_S$ cùng cỡ $t_T$ | `s01-08`: quét, 4,4 so với 12,3 ms |
| 2 | `s02-12` ▶ | khóa nào được thêm vào gốc? | Kim · Gold · Lamport · không khóa nào | lẫn chép lên với chuyển lên; khóa mới đi lên; dừng ở cha 5 con | lượt 6: Gold |
| 3 | `s03-07` ▶ | CHÈN-MỞ-RỘNG làm gì? (chèn Katz) | nhân đôi bảng · tách thùng · nối thùng tràn · chèn thẳng | thùng đầy luôn nhân đôi; cùng khoa thì tràn; quên thùng đầy | lượt 3: tách thùng, $g_j=2<g=3$ |
| 4 | `s04-00b` | đọc rồi lọc, hay giao trước? | lọc sau · giao trước | đọc bản ghi của từng điều kiện rồi lọc | "Kết luận:" trên cùng trang: 12,3 < 16,4 ms |
| 4 | `s04-03` ▶ | TRỘN($L_1$, $L_2$, $\setminus$) xuất gì? | $\{1,7\}$ · $\{2,4\}$ · $\{1,2,4,7\}$ · $\{11\}$ | $L_2\setminus L_1$; hiệu đối xứng; giao | lượt 6: $\{1,7\}$ |
| 5 | `s05-03` ▶ | Comp. Sci. hoặc Physics, và lương từ 80 000: mấy bản ghi? | một số | quên VÀ sau HOẶC | lượt 2: 3 (tên trên hình) |
| 6 | `s06-01b` | dưới 10 ms? (chạy CHỌN-CẤU-TRÚC trên năm truy vấn) | nhánh, chỉ mục hay quét, ✓ hay ✗ | chỉ mục luôn thắng quét; mọi truy vấn đạt 10 ms | hàng hiện dần: băm ✓ 4,1; quét ✓ 4,4; quét ✓ 4,4; B+-Tree ✓ 8,2; quét ✗ 44 ms |
| 6 | `s06-04` | ba câu chọn cấu trúc, mở bằng "trả lời và nêu kết quả đã dùng": `semester`, `grade` ít giá trị; 8 bản ghi, không phân cụm; hai danh sách $5\,000$ định danh | cấu trúc kèm giả thiết; bitmap 313 AND so với TRỘN $9\,999$ phép so | cho sẵn cấu trúc thay vì để chọn; chỉ mục không phân cụm luôn thắng quét | ô "Lời giải" hiện dần trên mặt trang (NT-DSFA-14 mục nới (c)) |
| 7 | mỗi trang đề | "Câu hỏi (Bài tập 12.k):" | theo đề sách | — | trang "lời giải" kế tiếp |
| 7 | `s07-10` | 12.15 với $k=1$? (T14) | một tập định danh | quên rằng $k=1$ là HOẶC | cùng trang: $\{1,2,3,4\}$ |

Câu hỏi của mạch 2–5 là một bước của ví dụ chạy tay; đề hiện sẵn, lời giải hiện ở fragment kế (E9, NT33). Câu hỏi của `s04-00b` mở ví dụ đầu mạch 4, lời giải ở dòng "Kết luận:" cùng trang. Câu hỏi của mạch 6 trả lời trên mặt trang bằng fragment (mục nới (c)), không chỉ ở ghi chú diễn giả như v3. Câu hỏi của mạch 4 chỉ dùng phép hiệu: ghi chú ghi vết $\cap$, $\setminus$ cho VD 12.20, vết $\cup$ lấy từ VD 12.25 ở `s05-04` (ĐG6 bác). Câu hỏi của mạch 2 và 3 đứng ở trang chạy tay thứ ba và thứ hai của mạch, không ở trang nội dung đầu (mục 12, chỗ lệch 1). Bảng mạch (mục 1) có cột "Câu hỏi của mạch / trang trả lời".

## 9. Các con số đã tính lại

Mọi số dưới đây đã tính lại từ dữ kiện của ghi chú (`1614f75`, đã gồm ĐG1, ĐG2, ĐG4, ĐG5; các dòng của bản v4 theo ghi chú `270c7c2`) và `exercises.md`; người rà độ chính xác kiểm lại trên deck.

| Trang | Phép tính | Kết quả | Khối ghi chú |
|---|---|---|---|
| `s01-04b`, `s06-01` | $100(4+400\cdot0{,}1)$; $100\cdot20{,}5$; $100\cdot8{,}2$ (ghi chú diễn giả); mỗi truy vấn: 44; 20,5; 8,2 ms | 4 400; 2 050; 820 ms | Tình huống 12.1 |
| `s01-04b` | $9(0{,}1+4)$; $5(0{,}1+4)$; $2(0{,}1+4)$ | 36,9; 20,5; 8,2 ms | VD 12.6, VD 12.15, NX 12.20 |
| `s01-06` | $400\cdot0{,}1+1\cdot4$; $10\cdot0{,}1+4$; $10(0{,}1+4)$; $t_S/t_T$ | 44; 5; 41 ms; 40 | VD 12.3, câu tự kiểm tra 1 của §1 |
| `s01-08` | $4\cdot0{,}1+4$; $3\cdot0{,}1+3\cdot4$; $\lfloor\log_24\rfloor+1$ | 4,4; 12,3 ms; 3 | VD 12.4 |
| `s02-01` | $400\cdot0{,}1+4$; $400(0{,}1+4)$; $1\,640/44$; $(t_S+t_T)/t_T$ | 44; 1 640 ms; $\approx37$; 41 | VD 12.3, §2.1 |
| `s02-02` | $t_S+b_r\,t_T$ | 44 ms | MĐ 12.7(a) |
| `s02-03` | $\lfloor\log_24\rfloor+1$; $\lfloor\log_2400\rfloor+1$ ($256\le400<512$); $9\cdot4{,}1$; $44-36{,}9$ | 3; 9; 36,9 ms; 7,1 ms | VD 12.4, MĐ 12.7(b), VD 12.6 |
| `s02-04` | $\lceil\log_210\,001\rceil\cdot4{,}1$; $3\cdot4{,}1$ | 57,4; 12,3 ms | VD 12.8 |
| `s02-09` | $4\cdot4{,}1$ | 16,4 ms | VD 12.10 |
| `s02-12`, `s02-14` | $\lceil5/2\rceil$; ghi $2+2+1$; $2\cdot3+1$ | $t=3$; $5\le7$ | VD 12.13, MĐ 12.22 |
| `s02-14` | $n=4$: chia $\lceil4/2\rceil,\lceil3/2\rceil$; $\lceil5/2\rceil,\lceil4/2\rceil$; cho phép lá 2–3 khóa, nút trong 2–4 con | 2, 2; 3, 2 | MĐ 12.17, Đ 12.13 |
| `s02-16` | $\lceil\log_{10}10^4\rceil$; $5\cdot4{,}1$; $1+10+100$ (lá 10–19 khóa, $\le1\,000$ lá, nút trong ít nhất 10 con) | 4; 20,5 ms; $\le111$ nút trong | VD 12.15, NX 12.20 (`270c7c2`) |
| `s02-17b` | $2\cdot4{,}1$; $1+10+100$ | 8,2 ms $<10$; 111 nút, khoảng 0,4 MB | NX 12.20, VD 12.15 |
| `s02-17` | nhãn a, c, d: $3+1+1$; $3+\lfloor4/2\rfloor+1$; $(4+m)4{,}1\le44$ | 5; 6; $m\le6$ (41; 45,1 ms) | MĐ 12.18, NX 12.21 |
| `s02-15` | $n=4$: $2\cdot2^{h_i-2}\cdot2$; $h_i=2,3,4$; $\lceil\log_212\rceil$; $50^3<10^6\le50^4$ | $2^{h_i}$: 4, 8, 16; 4; $h_i\le4$ | ĐL 12.19, VD 12.14 |
| `s03-00b` | tổng chữ số của 76766, $32\bmod8$; $10\,000/480$; thùng của 10101, 12121, 15151; mod 16 trên 12 mã | thùng 0, 4,1 ms; 20,8 < 25; 3, 7, 5; 7 trong 12 mã dời | Đ 12.23, VD 12.16, 12.17, NX 12.26, 12.31 |
| `s03-02` | tổng chữ số mod 8 của 12 mã; $400\cdot1{,}2$; $10\,000/480$; $100\,000/480$; $\lceil208{,}3/25\rceil$ | 15151: $13\bmod8=5$; 480; 20,8; 208,3; 9 | VD 12.16, 12.17, đoạn sau NX 12.26 |
| `s03-03` | $2\cdot400$; $1+2$ | 800 ≫ 3 | §3.2, câu đầu |
| `s03-06` | số mục trỏ tới [Mozart] sau lượt 5 | $2^{3-1}=4$ | VD 12.19 |
| `s03-09` | $2^{1-1},2^{2-1},2^{3-1}$ | 1, 2, 4 | Đ 12.27 |
| `s03-10` | $4+480\cdot0{,}1$; số lần thử lại | 52 ms > 44 ms; $\le32-g_j$ | NX 12.31, MĐ 12.30 |
| `s04-00b` | $4{,}1+3\cdot4{,}1$; $2\cdot4{,}1+4{,}1$; $\{1,7,11\}\cap\{2,4,11\}$ | 16,4; 12,3 ms; $\{11\}$ (Brandt) | §4.1 (`270c7c2`) |
| `s04-03` | số phép so; $\setminus$; $\cap$ | 5; $\{1,7\}$; $\{11\}$ | VD 12.20 |
| `s04-05` | $2\cdot4+2\cdot0{,}1$; phép so ít nhất, nhiều nhất (ghi chú diễn giả) $\min(3,3)$, $3+3-1$ | 8,2 ms; 3; 5 | MĐ 12.33 (ĐG2), §4.3 |
| `s05-01` | `010000001000` AND `000000001001` | `000000001000` | VD 12.21 |
| `s05-02` | $\lceil10\,000/32\rceil$; $10\,000/8$ | 313; 1 250 byte | MĐ 12.36 |
| `s05-03` | OR; AND; bù; AND $E$ | `100101100010`; `000101000010` (3); `011111011101` (9); `011011011101` (8) | VD 12.23 |
| `s05-03b` | $\lceil10\,000/32\rceil$; $2\cdot4{,}1$; $\lceil10\,000/(8\cdot4096)\rceil$ | 313; 8,2 ms; 1 khối | MĐ 12.36 và đoạn sau (`270c7c2`) |
| `s05-04` | $64\cdot5\,000$; $10^3\cdot64$; TRỘN với $\cap$, $\cup$, $\setminus$ trên $[1,2]$, $[1,3]$, $[2,4]$ (T1) | $320\,000>10^4$; $64\,000<10^6$; $[1]$, $[1,2,4]$, $[2]$ | NX 12.37, §5.2, VD 12.25 |
| `s05-06` | $6\cdot4/2-6/3$; $2\cdot6/3+3\cdot6/3$; phép so thật $2+3$ (lần 2: 1–2, 2–2, 3–4, chép 4); $D$ sau lần 2; $33/2-1/32$ | 10; $4+6=10$; 5; $[(1,2),(2,2),(3,1),(4,1)]$, $k=2$: $\{1,2\}$, $k=1$: $\{1,2,3,4\}$; $\approx16{,}5$ | §5.3, VD theo T1 |
| `s06-01` | thanh ms mỗi truy vấn 44; 36,9; 20,5; 8,2; 4,1; $(4+6)4{,}1$; $(4+7)4{,}1$ | 41; 45,1 ms | Tình huống 12.1, VD 12.6, 12.15, 12.17, NX 12.20, 12.21 |
| `s06-01` | $3+\lceil2\,000/19\rceil$; $(109+2\,000)\cdot4{,}1$ | 109 nút; 8 646,9 ms (nhãn "109 nút + 2 000 lần đọc rời", không nằm trên đường $(4+m)\cdot4{,}1$) | Tình huống 12.2 |
| `s06-01` | cột băm với truy vấn khoảng $4+480\cdot0{,}1$ | 52 ms | NX 12.31 |
| `s06-01b` | $4+4\cdot0{,}1$; $5\cdot4{,}1$; $3\cdot4{,}1$; $\{2,9\}\cap\{9,12\}$ | 4,4; 20,5; 12,3 ms; $\{9\}$ | VD 12.4, 12.5, 12.11, §6 (`270c7c2`) |
| `s06-04` | $(4+8)\cdot4{,}1$; $5\,000+5\,000-1$; $\lceil10\,000/32\rceil$ | 49,2 > 44 ms; 9 999 phép so; 313 AND | câu hỏi tự kiểm tra §6, MĐ 12.33, 12.36, NX 12.21 |
| `s06-03` (ghi chú diễn giả) | $15\cdot4$; $60\cdot4{,}1$ | 60; 246 ms | Bài tập 12.8 |
| `s07-05` | $x\bmod8$ cho 10 khóa | 010, 011, 101, 111, 011, 001, 011, 111, 101, 111 | Bài tập 12.11 |
| `s07-05b` | $2^{3-1}\to2^{3-2}$; $2+1+1+2+2$ | 4 → 2 mục; $8=2^3$ | Bài tập 12.11 |
| `s07-07` | VÀ(Finance, S4); $2(4+0{,}1)$; $4+4\cdot0{,}1$ | `010000001000`; 8,2 ms > 4,4 ms | Bài tập 12.13 |
| `s07-09b` | LẤY-ĐỈNH; ĐẨY-VÀO; vết bốn nhóm (T1); T7: $q=32$: $\lfloor\log_232\rfloor=5$, $(2\cdot5+5)T+2T$, thay đỉnh $2\cdot5T+2T$; $q=1\,000$: $\lfloor\log_21\,000\rfloor=9$, $27T+2T$, $18T+2T$; $1\,001T/2-T/1\,000$ | $T=6$; $T-q=3$; kết quả $\{1,2\}$; $\le17T$, $\le12T$; $\le29T$, $\le20T$; $\approx500T$ | Bài tập 12.15 (`exercises.md`, T7), MĐ 12.41 |
| `s07-09c` | $\log_233$; $(32+1)/2$ | $\approx5$; 16,5 | MĐ 12.41, §5.3 |
| `s01-06` | $10\cdot0{,}1+4$; $10(0{,}1+4)$ (hình T10) | 5; 41 ms | VD 12.3 |
| `s01-11` | $400\cdot0{,}1+4$; $400(0{,}1+4)$ | 44; 1 640 ms | VD 12.3 |
| `s03-00b` | $h(76766)$: $32\bmod8$; $5\cdot4{,}1$ | thùng 0, 4,1 ms; 20,5 ms | VD 12.16, VD 12.15 |
| `s03-10` | $f_r+1$ khóa chung $k$ bit (T12) | $g\ge k+1$, $\ge2^{k+1}$ mục | đoạn sau MĐ 12.30 (T12) |
| `s04-05` | đường đi trên lưới (T4, T13) | 5 bước $=3+3-1$ | MĐ 12.33, VD 12.20 |
| `s04-05b` | $2(\lfloor\log_25\,000\rfloor+1)$, $2^{12}\le5\,000<2^{13}$; $2+5\,000-1$; $5\,000+5\,000-1$ | 26; 5 001; 9 999 | §4.3 (T4), MĐ 12.33 |
| `s05-03a` | $\lceil10\,000/32\rceil$; $2\cdot4{,}1$; $5\,000\cdot8=40\,000$ byte, $\lceil40\,000/4\,096\rceil=10$; $2(4+10\cdot0{,}1)$ | 313; 8,2 ms; 10 khối; 10 ms | MĐ 12.36, §5.1 (T3) |
| `s05-03b` | $2m-1<313\iff m\le156$; $64\cdot156=9\,984<10^4<64\cdot157$ | giao tại $m=157$ | §5.1 (T3) |
| `s06-01b` | băm 4,1; quét $4+4\cdot0{,}1$; B+-Tree $5\cdot4{,}1$; giao trước $3\cdot4{,}1$; đệm $2\cdot4{,}1$ | 4,1; 4,4; 20,5; 12,3; 8,2 ms | §6, §4.1, NX 12.20, 12.21 |
| `s06-02` | cột ms (T6): $5\cdot4{,}1$; $2\cdot4{,}1$; $4{,}1$; $5\cdot4{,}1+4+2\cdot0{,}1$; $(4+6)\cdot4{,}1$; $2\cdot4{,}1$ ($q=2$, $b_i=1$); $4+400\cdot0{,}1$ | 20,5; 8,2; 4,1; 24,7; ≤ 41; 8,2; 44 ms | §6 lời giải (b), MĐ 12.33, MĐ 12.36, NX 12.21 |
| `s07-08b` | $T=2+2+2$ | 6 | Bài tập 12.15, VD 12.24 (T1) |
| `s07-10` | 12.15 với $k=1$ (T14) | $\{1,2,3,4\}$ | `exercises.md` 12.15 |

Số của v41 không còn dùng vì ghi chú `008bc55` không có: ngưỡng 330 khối, chuỗi chia đôi $400\to\cdots\to1$, $20^2\cdot19=7\,600$, $g\ge12$ và bảng 32 KB, hòa vốn 10 khối rời, $k\le2$ khối rời và $410\,k$, $m\le5$ khi đọc lá kế, $b_{\mathrm B}>204$; mốc "tối đa 2 lần đọc rời" (ĐG3 bị bác).

## 10. Ngân sách trang và mật độ

**Bản v5 (dự kiến, 75 + 16 trang):** trang nội dung (trừ bìa, trang tiêu đề mạch) từ 78 lên 84. Dự kiến ≤ 30: 41 trang đo ở deck `7f41a9d` cộng `s03-02b`, `s04-05b`, `s05-03a`, `s06-01a` và `s01-06` (39 xuống khoảng 25 nhờ hình) = 46; > 30: 37 cộng `s01-11` (khoảng 50), `s07-08b` (khoảng 34), trừ `s01-06` = 38. Trung vị dự kiến ≤ 30, lề 4 trang. Trang sửa có trần riêng: `s06-02` khoảng 70/75, `s05-03b` khoảng 35/50 và `s04-05` 43/50 (có hình), `s07-08` khoảng 45/60, `s07-09b` ≤ 30. Thời gian 120 + 60 phút: mạch 1 20, mạch 2 33, mạch 3 24, mạch 4 17, mạch 5 16, mạch 6 10; recitation 12.9 16, 12.11 14, 12.13 10, 12.15 17, trang tiêu đề và `s07-10` 3. Người dựng deck đo bằng `deck_lint.py` ngay sau bản nháp; bảng dưới là số đo của bản v4.

Số đếm v4 là số đo của `deck_lint.py` trên deck `270c7c2` (mục 2: mỗi token có chữ hay số ngoài KaTeX là một từ, mỗi `$…$` cộng 1, trong ô bảng chỉ tính từ có chữ cái, nhãn SVG ≤ 5 âm tiết không tính, `<pre>` không tính). Mỗi mục trang ghi số này sau số ước của v3 ("đo trên deck `270c7c2`"). Ước v3 cao hơn số đo ở nhiều trang có bảng (`s03-08`, `s04-04` nay là mã; `s04-05` 59 thành 48; `s06-01` 30 thành 18), thấp hơn ở `s04-06` (53 thành 60) và `s06-03` (54 thành 58).

| Mạch | Trang | Trang có hình | Trung vị đo (trừ trang tiêu đề mạch) | Trang > 30 | Trang ≥ 38 |
|---|---|---|---|---|---|
| 1 | 11 | 4 | 33,5 | 5 | `s01-02` 38, `s01-06` 39, `s01-10` 40/40, `s01-03` 57/60, `s01-04` 59/60 |
| 2 | 20 | 10 | 29 | 6 | `s02-07` 39, `s02-16` 39, `s02-18` 39, `s02-08` 40/40, `s02-17` 40/40, `s02-14` 50/50 |
| 3 | 13 | 6 | 29 | 4 | `s03-01` 38, `s03-10` 48/60, `s03-09` 49/50, `s03-11` 60/60 |
| 4 | 9 | 2 | 37 | 5 | `s04-01` 40/40, `s04-02` 40/40, `s04-05` 48/50, `s04-06` 60/60 |
| 5 | 9 | 4 | 32 | 4 | `s05-03b` 39/50, `s05-05` 40/40, `s05-07` 59/60 |
| 6 | 8 | 1 | 53 | 6 | `s06-04` 40/40, `s06-05` 53/60, `s06-03` 58/60, `s06-06` 59/60, `s06-02` 60/60 |
| 7 | 15 | 7 | 34,5 | 7 | `s07-09` 40/40, `s07-09c` 47/50, `s07-06` 55/60, `s07-04` 57/60, `s07-01` 60/60, `s07-08` 60/60, `s07-10` 60/60 |

**Trung vị (NT17, `DECKMED30`):** `deck_lint.py` tính trên mọi trang trừ bìa và trang tiêu đề mạch, kể cả recitation: 78 trang, 41 trang ≤ 30, 37 trang > 30, trung vị 30 (đạt, không còn lề: thêm một trang > 30 làm trung vị vượt). Phần giảng riêng: 64 trang, trung vị 30. Trang có hình: 34, trung vị 28,5. Trang mới nào sau này cũng phải ≤ 30, hoặc kèm một trang khác hạ xuống ≤ 30.

**Mật độ trang listing** (quy tắc tạm, mục 2): các trang listing giả mã đều đạt: cột dài nhất 14 dòng (`s04-02`), thủ tục dài nhất 14 dòng (TRỘN); `s02-02` 12 dòng (TÌM-NHỊ-PHÂN-KHỐI), `s02-17b` 5 dòng (ĐỌC-NÚT), `s04-01b` 6 và 4 dòng. Hai trang cài đặt `s03-08`, `s04-04` có mã Python trên deck `270c7c2` (`tron` 21 dòng); bản sửa cuối thay bằng bảng điểm cần lưu ý (N9), nên không còn trang mã. Hai bảng dự kiến khoảng 25 và 22 chữ, đều ≤ 30, nên trung vị deck không tăng. Chữ ngoài `<pre>` ≤ 40 ở mọi trang listing; không trang nào thu cỡ chữ.

**Số trang và thời gian:** 70 + 15 trang, đúng trần đã nới (NT-DSFA-14 mục nới (a)). Phần giảng 120 phút: mạch 1 19, mạch 2 36, mạch 3 24, mạch 4 17, mạch 5 15, mạch 6 9; trung bình khoảng 1,7 phút mỗi trang, trang ▶ khoảng 3 phút, trang khung (bìa, tiêu đề mạch, nội dung, tài liệu) dưới 1 phút. Recitation 60 phút: 12.9 16, 12.11 14, 12.13 10, 12.15 cùng `s07-09c` 16, trang tiêu đề và `s07-10` 4.

## 11. Ngoại lệ `deck_lint.py` (NT28), đo trên deck `270c7c2`

**Dự kiến thêm ở v5:** `STRUCT` "có fragment ngoài trang chạy tay" thêm ba trang `s01-07`, `s01-04b`, `s03-03` (tác giả 2026-12-22: mạch mở đầu và `s03-03` được hiện dần), tổng bảy trang cùng bốn trang mạch 6; `SYLL60` ở `s06-02` (bảng tổng kết trần 75, T6); `SYLL30` ở `s04-05`, `s05-03b` (trang tính đúng có hình, trần 50, T13); `STRUCT` hay ghi chú NT15 nếu công cụ kiểm thuật toán mới ở Tổng kết (`s06-01a`, ngoại lệ T5). Trang "Bài tập …" mới `s01-11`, `s07-08b` dùng trần 60 công cụ nhận theo tiêu đề.

`deck_lint.py --course ds-foundation-algorithms` trên deck `270c7c2`: 20 mục, không mục chặn bàn giao, 7 nghiêm trọng, 13 trung bình (bỏ qua `SVGMISSING` khi chạy ngoài thư mục khóa học). Mọi mục dưới đây là ngoại lệ có căn cứ; không mục nào cần sửa deck.

- **Trần 50, trang "Tính đúng: …" và "Ý tưởng chứng minh: …"** (NT-DSFA-14 mục nới (b), tác giả 2026-12-22; công cụ vẫn đếm trần 40 và báo `SYLL40`): `s02-14` 50, `s02-15` 27 (trang có hình, dưới 30; trong danh sách vì tiêu đề), `s03-09` 49, `s04-05` 48, `s05-03b` 39, `s07-09c` 47. Bốn trang báo `SYLL40`: `s02-14`, `s03-09`, `s04-05`, `s07-09c`, cả bốn ≤ 50.
- **Bảng chi phí NT-DSFA-7, trần 60** (công cụ không nhận theo tiêu đề): `s02-16` 39 (không báo), `s03-10` 48 (báo `SYLL40`).
- **`NOTECOPY` ở `s01-04` (hai mục):** "Tìm bản ghi theo khóa trên đĩa và B+-Tree", "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp" là tên mạch trùng tên mục `##` của ghi chú (NT4 nhắm câu chép, không nhắm tên mục).
- **`STRUCT` của recitation sau Tổng kết (ba mục; NT-DSFA-10):** "bìa không có ID LNN-1-01" (P7 dùng `lec12-s01-01`); "mạch cuối không tên Tổng kết" (mạch 7 là "Bài tập trên lớp"); "trang cuối không tên Tài liệu tham khảo" (`s07-10`).
- **`STRUCT` "có fragment ngoài trang chạy tay" ở mạch 6 (bốn mục):** `s06-01`, `s06-01b`, `s06-02`, `s06-04`; hiện dần ở mạch Tổng kết theo NT-DSFA-14 mục nới (c) (tác giả 2026-12-22). Mười bảy trang có `data-handrun` không bị báo.
- **`CELL6` (năm mục, ô bảng trên 6 chữ):** `s04-05` ô kết thúc; `s05-03b` ô cài đặt; `s07-09c` ba ô (bất biến, duy trì, đếm đúng). Bảng đánh giá hai cột, mỗi ô là một mệnh đề của chứng minh; tách ô làm bảng dài hơn trần.
- **`INLINEREL` ở `s02-15`:** "$n\ge4,\ N\ge2$" là hai giả thiết của định lý trong một công thức nội dòng; giữ.
- **Không báo, ghi để theo dõi:** `NOTES150` không báo. Hàm `tron` 21 dòng của `s04-04` trên deck `270c7c2` hết khi bản sửa cuối thay mã bằng điểm cần lưu ý (N9).

## 12. Chỗ lệch có chủ đích

1. **Một ví dụ mỗi mạch (NT23) và chạy tay mỗi listing (NT-DSFA-14):** mạch 2 có ba trang chạy tay (TÌM-NHỊ-PHÂN-KHỐI, TÌM và TÌM-KHOẢNG, CHÈN), mạch 3 có ba (băm tĩnh, TRA-BẢNG, chuỗi chèn). Quy tắc học phần đứng trên tệp chung; ví dụ chính của mạch (in đủ mọi bước để tự tính lại) là: mạch 2 chèn Lamport, mạch 3 chuỗi Einstein–Katz, mạch 4 VD 12.20, mạch 5 VD 12.23. Các trang chạy tay khác cũng in đủ bước. Câu hỏi của mạch 2, 3 đặt ở trang chạy tay của ví dụ chính, không ở trang nội dung đầu của mạch (mục 14 N7).
2. **Băm mở rộng có vòng đầy đủ** (cài đặt `s03-08`, bất biến `s03-09`) dù là cải tiến: ghi chú có §3.3 riêng cho cài đặt và tính đúng, và mục tiêu 3 đòi chứng minh bất biến.
3. **Năm tính chất ở `s04-01`:** kế hoạch ghi bốn (Q1–Q4); ghi chú §4.1 có năm.
4. **Một bảng tổng kết (`s06-02`)** thay hai bảng bắt buộc của `CLAUDE.md` (bảng `Kết quả | Giả thiết | Công thức` và bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`): bốn cột `Truy vấn | Cấu trúc | Chi phí | Giả thiết` theo đúng các hàng của bảng §6 ghi chú, số trên `takes` nằm trong cột "Chi phí" (deck `270c7c2` bỏ cột `takes` của v3). Không thêm cây quyết định (điều phối 2026-12-22).
5. **Bỏ số không có trong ghi chú** (mục 9, đoạn cuối).
6. **Bảng vết của VD 12.4 chuyển từ `s01-08` sang `s02-03`,** nay mang trên hình hiện dần (bảng vết kèm hình vượt trần 30).
7. **Bài tập 12.8 (`s06-03`) chỉ đề:** trang Tổng kết không đưa nội dung mới (NT15), lời giải ở ghi chú diễn giả và `exercises.md`.
8. **Hình của mạch 4 ở `s04-00b` và trang chạy tay `s04-03`;** `s04-05` là bảng đánh giá không hình, vì bất biến và chi phí không vừa trần 30 của trang có hình; số phép so và bộ nhớ ở ghi chú diễn giả của `s04-05`.
9. **`s01-10` sáu hàng**, ô "hệ cơ sở dữ liệu" gộp bốn hàng (`rowspan`) để vừa trần 60; lý do của từng vai trò ở ghi chú diễn giả.
10. **K-TRONG-Q chỉ ở recitation** (Bài tập 12.15), dù là thuật toán của ghi chú §5.3: giữ ngân sách 64 và tên mạch 5 (điều phối 2026-12-22).
11. **Kế hoạch H8:** thứ tự (a) HOẶC, (b) VÀ, (c) KHÔNG theo VD 12.23, sửa ánh xạ sai của kế hoạch.
12. **Dòng "Trực quan." về $g_j<g$ và $g_j=g$ ở `s03-05`,** không ở `s03-04` như bản phân loại vòng 1 (M3-1): `s03-04` đã ở trần 30 với định nghĩa ba thuật ngữ; dòng này đứng cạnh nhánh `nếu gⱼ = g` của listing.
13. **Hai nhãn số thùng ở `s03-07`:** "8 mục, 5 thùng" ở lớp 4 (lúc chèn Brandt, M3-8), "8 mục, 6 thùng" ở lớp 6 sau lần chèn Kim; deck `270c7c2` đưa Kim lên hình, v3 chỉ có Kim ở ghi chú diễn giả.
14. **Không hình bậc thang ở `s05-06`** (G12, M5-8, điều kiện "nếu ≤ 30"): trang đã ở trần 30, và $D$ của ví dụ dài 2, 3, 3.
15. **Không hình `chapter-structure` ở `s01-05`** (G1, điều kiện "bỏ nếu > 30").
16. **Câu ý tưởng ở tiêu đề dạng câu** (`s02-06`, `s05-01`, `s05-04`, `s05-05`; E1 = B), vì nhãn "Ý tưởng" không có trong danh sách nhãn và trang có hình đã sát trần.
17. **`s06-04` ba câu** (NT15 cho 2–4), bảng `Chọn cấu trúc | Lời giải` với lời giải ngắn hiện dần (deck `270c7c2`): câu §6(c), câu §6(b) ở trường hợp không phân cụm, câu so TRỘN với bitmap trên hai danh sách $5\,000$ định danh (thay câu "$\lvert L_1\rvert=\lvert L_2\rvert=3$" của v3). Câu "B+-Tree bậc 6, 20 khóa", câu tìm nhị phân, câu KHÔNG và câu băm mở rộng bỏ để trang dưới trần 40 với dòng mở bắt buộc; mục tiêu 3 được kiểm ở `s03-11` và Bài tập 12.11.
18. **Không vết $\cup$ ở `s04-03`** (ĐG6 bác, quyết định điều phối 2026-12-22): ghi chú chỉ ghi vết $\cap$, $\setminus$ cho VD 12.20, nên dải $\cup$ và lượt 7 (VD 12.5) bỏ; vết $\cup$ trên deck là lời gọi TRỘN của VD 12.25 ở `s05-04` (1 nhỏ hơn 2, 2 bằng 2, phần còn lại 3). Câu 3 của `s06-04` dùng phương án thay của bản phân loại (MĐ 12.33: 3 và 5).
19. **`s06-02` không cột nhóm** (M6-9): hai bài toán phân bằng đường kẻ đậm và ba nhóm hàng hiện dần; cột nhóm đưa bảng quá trần 60.
20. **`s06-05` cột "Trên lớp"** thay chín dấu "(trên lớp)" sau từng số bài: cùng thông tin NT15 đòi, dưới trần 60.
21. **Điều kiện luật dừng của Bài tập 12.11 ở dòng (b) của lời giải `s07-05`,** không ở đề `s07-04`: đề với mười khóa và điều kiện đầy đủ vượt trần 60; dòng "Quy ước:" của đề vẫn đặt *kiểm luật dừng* trước nhân đôi và tách.
22. **Nội dung lá, thùng và bitmap ở hình** (`s07-03`, `s07-05`, `s07-05b`, `s07-07`), không lặp trên chữ: mỗi số trong ngoặc vuông là một từ của `deck_lint.py`. Deck `270c7c2` đổi bảng trạng thái của `s07-05` và bảng bit của `s07-07` thành hình chồng lớp.
23. **Bảy trang thêm so với v3** (deck `270c7c2`, trần 70 + 15 đã nới): mỗi trang lấp một bước NT-DSFA-14 mà vòng rà deck thấy thiếu: cải tiến của B+-Tree (`s02-17b`, bước 9), bài toán con của băm (`s03-00b`, bước 1, 4), ví dụ có số của bài toán 2 (`s04-00b`, bước 2), thủ tục gọi TRỘN (`s04-01b`, bước 5–6), bước 8 của bitmap (`s05-03b`) và của K-TRONG-Q (`s07-09c`), câu trả lời cho từng truy vấn (`s06-01b`).
24. **Trần 50 cho trang tính đúng và ý tưởng chứng minh** (`s02-14`, `s02-15`, `s03-09`, `s04-05`, `s05-03b`, `s07-09c`), bảng chi phí ≤ 60 (`s02-16`, `s03-10`): mục nới (b) và NT-DSFA-7; mục 11.
25. **Fragment ở mạch Tổng kết** (`s06-01`, `s06-01b`, `s06-02`, `s06-04`): mục nới (c); trang khung NT15 khác (`s06-03`, `s06-05`, `s06-06`) không hiện dần.
26. **Mã Python trên mặt trang ở bước 7** (`s03-08` `tach_thung`, `s04-04` `tron`) của deck `270c7c2`, lệch NT-DSFA-14 bước 7. Đã quyết (N9, điều phối viên 2026-12-22): bản sửa cuối trở lại bảng "điểm cần lưu ý khi cài đặt", mỗi trang bốn điểm từ phần cài đặt §3.3, §4.3 của ghi chú; mã ở ghi chú và gói thực hành. Storyboard ghi bản đích.
27. **`s06-04` đứng trước `s06-03` trên deck:** câu hỏi tự kiểm tra ngay sau bảng tổng kết, bài tập tổng hợp 12.8 sau; mã trang giữ.
28. **Sáu trang thêm ở v5 và trần 75 + 16** (T1–T14, tác giả 2026-12-22): `s01-11` (bước 10 của mạch mở đầu), `s03-02b` (tính chất sau ví dụ, T2), `s04-05b` (cải tiến của TRỘN, T4), `s05-03a` (bước 7 của bitmap, T3), `s06-01a` (CHỌN-CẤU-TRÚC, T5), `s07-08b` (bài toán của 12.15, T8, T14; `s07-08` đã đúng 60).
29. **CHỌN-CẤU-TRÚC ở Tổng kết** (`s06-01a`, `s06-01b`): ngoại lệ NT15 tác giả duyệt (T5); thủ tục gom các cấu trúc đã học, không thêm cấu trúc mới.
30. **Hiện dần ở mạch mở đầu và `s03-03`** (T10, T2): `s01-07`, `s01-04b`, `s03-03` có fragment không `data-handrun`.
31. **Dữ liệu T1 ($L(\text{base})=[2,4]$) không đổi đề 12.18:** đề là Bài tập 10.13 của DSC, chép nguyên văn (BT-DSFA; điều phối viên chốt); deck chỉ dùng dữ liệu T1 ở VD 12.24–12.26 và Bài tập 12.15.
32. **Dòng kết luận `s04-05b` ghi $9\,999$** theo MĐ 12.33, cùng `s05-03b`, `s06-04`; câu cuối §4.3 của ghi chú ghi "tới 10 000" (cận làm tròn).

## 13. Đề xuất sửa ghi chú (NT3)

1. **Thuật toán 12.24 (giữ từ R12, B1):** ghi lý do TRA-BĂM-TĨNH đọc cả chuỗi tràn (khóa không duy nhất có thể nằm ở nhiều khối của chuỗi; với khóa chính có thể dừng ở bản ghi đầu). Deck nêu ý này ở ghi chú diễn giả `s03-01`.
2. **Đoạn sau Nhận xét 12.26 (giữ từ đề xuất ghi chú 2 cũ):** "mỗi thùng chứa kỳ vọng 208,3 bản ghi, tức chuỗi dài 9 khối" ghép tải kỳ vọng với độ dài chuỗi; đề xuất "chuỗi dài kỳ vọng khoảng $\lceil208{,}3/25\rceil=9$ khối khi băm đều".
3. **Tình huống 12.1 (mới, nhẹ):** thanh 3 690 ms (tìm nhị phân) và 410 ms (băm không tràn) của hình `throughput-bars` là $100\cdot36{,}9$ và $100\cdot4{,}1$; ghi chú chỉ có ba dòng 4 400, 2 050, 820. Đề xuất thêm hai dòng vào Tình huống 12.1, hoặc bỏ hai thanh khỏi hình nếu tác giả muốn hình chỉ mang số của ghi chú. Làn 36,9 ms của `s01-04b` cũng thuộc đề xuất này.

4. **Đoạn §5.2 (dòng 1546 của `270c7c2`) và tóm tắt chương (dòng 1738), quan sát v3, nhẹ, còn mở:** "so nhiều nhất $\lvert L_1\rvert+\lvert L_2\rvert$ lần (Mệnh đề 12.33)" và "tối đa $\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh (Mệnh đề 12.33)" đúng như một cận nhưng lệch con số $\lvert L_1\rvert+\lvert L_2\rvert-1$ của chính Mệnh đề 12.33 (dòng 1344) và bảng chi phí (dòng 1286). Đề xuất thêm "$-1$" ở hai chỗ, hoặc ghi "$\le$". Bảng §6 của ghi chú `270c7c2` đã có $-1$. Deck dùng $-1$ ở `s05-03b`, `s06-02`, `s06-04` và ghi chú diễn giả `s04-05`.

**Đề xuất của vòng rà 1 (bản phân loại §11):**

- **ĐG1 (đã nhận):** TL 12.40, bước *lấy ra*: "trong khi heap khác rỗng và đỉnh heap có định danh $u$". Deck: listing `s07-09`.
- **ĐG2 (đã nhận):** MĐ 12.33: ít nhất $\min(\lvert L_1\rvert,\lvert L_2\rvert)$, nhiều nhất $\lvert L_1\rvert+\lvert L_2\rvert-1$ phép so sánh, đạt ở VD 12.20; hai chỉ số ngoài kết quả. Deck: `s04-05`.
- **ĐG3 (bị bác):** mốc "tối đa 2 lần đọc rời" ở Tình huống 12.1. Deck không dùng.
- **ĐG4 (đã nhận):** MĐ 12.22: chèn không tách ghi 1 nút. Deck: `s02-14`.
- **ĐG5 (đã nhận):** §5.3: đòi đủ $q$ từ thì quá ít tài liệu, một từ thì quá nhiều. Deck: `s05-05`.

**Đề xuất của vòng rà 2:**

- **ĐG6 (bị bác, điều phối 2026-12-22):** thêm vết $\cup$ cho VD 12.20 vào ghi chú. Ghi chú giữ nguyên; deck lấy vết $\cup$ từ VD 12.25 (mục 12 mục 18).
- **Giới hạn 20 000 từ của ghi chú (đã đóng):** đếm không tính mã (GC-DSFA-16); ghi chú ở 19 994 từ.

## 14. Đề xuất chờ tác giả

**Giữ (còn hiệu lực sau khi dựng lại):**

- **B1/R12.** Dừng sớm của TRA-BĂM-TĨNH theo khóa chính, và lý do đọc cả chuỗi (mục 13 mục 1).
- **R3.** Bài giảng không có ví dụ chạy TẠO-GỐC-MỚI (Lamport dừng ở gốc 3 con); lần chạy duy nhất ở recitation `s07-02b` (chèn 31). Tác giả chọn: giữ, hay đổi ví dụ chính của mạch 2.
- **Đề xuất ghi chú 2 cũ.** Câu "chuỗi dài 9 khối" (mục 13 mục 2).
- **R7.** Miễn "Từ lý thuyết đến thuật toán" cho mạch "Tổng kết", như đã miễn "Hiểu trực quan thuật toán".
- **R6/R26.** Cột "vì sao đúng" cho bảng tổng kết: bảng `s06-02` có cột giả thiết, chưa có cột lý do đúng (không vừa trần 60).
- **R28 (gồm R16, R21).** Recitation: sợi chỉ "đọc đĩa" ở `s07-00`, `s07-10`; dữ liệu ngoài đề (NT24) ở câu (c) của 12.13 và $q=100$.
- **A11/A7.** Các đề xuất vướng NT26, NT-DSFA-12, NT25 và trần hình 30 (FIG30) của giai đoạn 2, chưa có quyết định.

**Mới (v4, theo deck `270c7c2`):**

- **N9 (đã quyết, điều phối viên 2026-12-22).** `s03-08`, `s04-04` trở lại bảng điểm cần lưu ý ở bản sửa cuối (mục 12 mục 26).
- **N10 (đóng theo N9).** Hàm `tron` 21 dòng không còn trên mặt trang.
- **N11. Trung vị deck đúng 30, không còn lề** (mục 10): trang thêm sau này phải ≤ 30.

**Mới (v1–v3):**

- **N2. Miễn tiêu chí cho mạch 1 lớn hơn:** mạch 1 nay có hai bài toán, ví dụ và bảng ứng dụng (11 trang); ba tiêu chí đã miễn cho khung NT11 vẫn áp dụng, nhưng người rà có thể chấm "Liên kết ví dụ–toán" trên `s01-06` … `s01-09`.
- **N3. Bài tập 12.8 chỉ đề** ở `s06-03` (mục 12 mục 7).
- **N4. Công cụ và CSS cho fragment:** `deck_lint.py` bỏ qua `fragment` trên trang `data-handrun="true"`; lớp `.handrun-stack` trong `lecture-course.css` (phạm vi `.lecture-12`, hay chung cho Bài 13 trở đi).
- **N5. Rà soát chạy lại từ lượt 1** cho storyboard và từng mạch (mục 0 mục 11).
- **N7. Câu hỏi của mạch 2, 3 ở trang chạy tay** và nhiều trang chạy tay trong một mạch (mục 12 mục 1).
- **N8. Xác nhận quy tắc tạm "Mật độ trang listing"** (NT-DSFA-14; mục 2) và kiểm số dòng listing trong `deck_lint.py`.
- **K8. K-TRONG-Q chỉ ở recitation; tên mạch 5 "Chỉ mục bitmap và chỉ mục đảo" khác `## 5` của ghi chú.** Điều phối viên đã quyết giữ như vậy (2026-12-22); ghi lại để tác giả xem khi duyệt.

**Đã quyết T1–T14 (tác giả, 2026-12-22):** "T1: ok đề xuất / T5 và T6: ok đề xuất / T2 và T4: ok đề xuất / Các mục nhỏ hơn, ok thêm chữ vào ghi chú nhưng tối thiểu thôi": 75 + 16 trang; ghi chú 20 550; CHỌN-CẤU-TRÚC ở Tổng kết; bảng tổng kết trần 75; hiện dần ở mạch mở đầu và `s03-03`; trần 50 trang tính đúng kể cả có hình; đề 12.18 giữ (điều phối viên). N11 (lề trung vị) theo dõi lại khi đo bản v5. R3, R6/R26 còn mở.

**Đã quyết sau vòng rà deck (tác giả, 2026-12-22):** bốn mục nới trần cho Bài 12, ghi ở NT-DSFA-14 "Số trang": (a) 70 trang giảng, 15 trang recitation; (b) trang "Tính đúng: …", "Ý tưởng chứng minh: …" trần 50; (c) hiện dần ở mạch Tổng kết; (d) ghi chú trần 20 300 chữ không kể mã. N1 (giữ 64 trang) và "fragment chỉ ở trang ▶" của v3 hết hiệu lực theo (a), (c); N4 còn phần công cụ: `deck_lint.py` nên bỏ qua fragment ở mạch Tổng kết.

**Đã quyết ở vòng rà 2 (điều phối viên, 2026-12-22):** fragment cho các trang lời giải chạy tay của recitation sau listing (M7-18): được phép, không phải câu hỏi cho tác giả (mục 2, mục 11); ĐG6 bác, vết $\cup$ lấy từ VD 12.25 (mục 12 mục 18); giới hạn 20 000 từ của ghi chú tính không kể mã (GC-DSFA-16), đã đóng; vòng rà toàn bài nhận mọi mục trang không kèm ghi chú diễn giả, nên trường "Mặt trang" và "Hình" của mọi trang được viết đủ để kể lại bài từ chúng.

**Đã quyết ở vòng rà 1 (điều phối viên, 2026-12-22):** N1 (giữ 64 trang, không tách: `s02-12`, `s03-02`, `s03-02b`, `s04-05b`, `s06-01b`, `s02-19` không thêm); fragment cho trang chạy tay của recitation (`s07-09b`, `data-handrun`); bảng tổng kết giữ, không cây chọn cấu trúc; ĐG1, ĐG2, ĐG4, ĐG5 nhận, ĐG3 bác; N6 đóng (bảng thuật ngữ mục 3 đã ghi danh sách giữ tiếng Anh và lý do; `outline.md` theo khi tác giả duyệt).

**Bỏ (bản dựng lại hay ghi chú `008bc55` đã giải quyết):** R1, R19, C0, R17, R25 (cơ chế chỉ mục ở mạch 1: nay có bài toán, ví dụ, ứng dụng và chạy tay ở mạch 2); R2 (mốc 10 ms trên `s03-07` cũ); R4 (hình vướng trần, các hình đổi); R5 (dữ liệu ngoài ghi chú, mục 9); R8 (`s07-08` thay "Nhắc lại:"); R9, R11, R22, A4 (từ khóa hiếm: §5.2 và NX 12.37 của ghi chú); R10 (giả thiết của NX 12.21 đã sửa); R13 (lối sang Bài tập 12.15); R14, R18 ($g\ge12$ và các số suy ra, bỏ); R15; R20 (trang Verdi `s03-14` bỏ, Verdi ở `s02-05`); R23 (điều kiện tràn: (I3) và NX 12.26); R24 (`s07-09b` viết lại); R27 (kế hoạch phân cụm: trang `s06-03`, `s06-05` cũ bỏ); đề xuất ghi chú 1 cũ (mỗi khối một lần định vị, nay ở VD 12.4); các mục A1, A2, A3, A5, A6, A10, A12; mục B 2–7 của vòng 1 giai đoạn 2; các bảng điểm vòng và bảng "Còn thiếu sau sáu lượt" của giai đoạn 2 (lưu trong git và `review-log.md`); các mục đã quyết của giai đoạn 2 (Q-P5, trần số trang, E1–E5).

## 15. Nhật ký thay đổi

- **2026-12-22, giai đoạn 3:** viết lại toàn bộ theo NT-DSFA-14, VP-DSFA-10 và ghi chú `008bc55`, trên kế hoạch `ke-hoach-cau-truc-v2.md` mục 5: bảy mạch (11, 19, 12, 7, 8, 7 trang giảng; 14 trang recitation); 11 nhóm listing; 10 trang chạy tay có fragment; 3 trang cài đặt; bảng ứng dụng; bản đồ mục tiêu; mục 14 rút gọn. Bản giai đoạn 2 ở scratchpad `storyboard-before-gd3-rewrite.md` và trong git.
- **2026-12-22, v2 sau vòng rà 1:** áp V1–V33 của `gd3-storyboard-triage-v1.md` và sáu quyết định của điều phối viên (đầu tệp). Số trang giữ 64 + 14; trang ▶ 11 (thêm `s03-04`); `s02-17` đứng trước `s02-15`; hình mới `instructor-ids-blocks`, `merge-run`, `bitmap-grid`, `inverted-index`, `extendable-hash-depths-run`; hình bỏ `extendable-hash-proof`, `merge-invariant`; mặt trang đủ cho mười bốn trang recitation; số đếm ước lại theo `deck_lint.py`; chỗ lệch mới 12–17 ở mục 12. Bản v1 ở scratchpad `storyboard.frozen-gd3-v1.md`.
- **2026-12-22, v3 sau vòng rà 2:** áp danh sách việc V1–V16 của `gd3-storyboard-triage-v2.md` (§10) và các mục vòng 1 người rà còn thấy thiếu (§9), cùng bốn quyết định của điều phối viên (đầu tệp). Số trang giữ 64 + 14; mã `s02-15`, `s02-16`, `s02-17` đánh lại theo thứ tự trình bày (cận chiều cao, điểm, khoảng); hình mới hay vẽ lại `recit-bplus-a-strip`, `throughput-bars` (ms mỗi truy vấn và ô theo $m$), `inverted-index` (thẻ tài liệu); `merge-run` còn 0..6, không dải $\cup$; sáu trang lời giải recitation có fragment; mọi trang có trường "Hình"; số đếm đếm lại theo `deck_lint.py`, trung vị ước 30 (37 trong 71 trang ≤ 30); chỗ lệch mới 18–22 ở mục 12; quan sát ghi chú 4 ở mục 13. Bản v2 ở scratchpad `sbv2/storyboard-v2.md`.
- **2026-12-22, v4 đồng bộ với deck `270c7c2`:** storyboard theo deck đã đẩy sau hai chu kỳ rà deck và bốn mục nới trần của tác giả: 70 + 15 trang (11, 20, 13, 9, 9, 8; 15); mục mới cho `s02-17b`, `s03-00b`, `s04-00b`, `s04-01b`, `s05-03b`, `s06-01b`, `s07-09c`; viết lại `s02-15`, `s02-16`, `s03-03`, `s03-07`, `s03-08`, `s04-04`, `s04-05`, `s04-06`, `s06-01`, `s06-02`, `s06-04`, `s07-05`, `s07-07`; sửa `s02-02`, `s02-11`; `s06-04` đứng trước `s06-03`; số đo `deck_lint.py` cho mọi trang (trung vị 30, 41 trong 78 trang ≤ 30); fragment ở mạch 6; ngoại lệ đo được ở mục 11; chỗ lệch 23–27 ở mục 12; N9–N11 ở mục 14; thời gian 120 + 60 phút. Nguồn nội dung theo ghi chú `270c7c2`. Bản v3 ở scratchpad `sbv4/storyboard-before.md` và trong git.
- **2026-12-22, v4.1 (N9):** `s03-08`, `s04-04` viết lại theo NT-DSFA-14 bước 7: đối tượng trung tâm là điểm cần lưu ý khi cài đặt, mỗi trang bốn điểm từ §3.3, §4.3 của ghi chú; mã ở ghi chú và gói thực hành; mục 0, 10, 11, 12, 14 theo.
- **2026-12-22, v5 (T1–T14):** 75 + 16 trang (12, 20, 14, 10, 10, 9; 16); mục mới `s01-11`, `s03-02b`, `s04-05b`, `s05-03a`, `s06-01a`, `s07-08b`; viết lại `s03-00b`, `s05-03b`, `s05-04`, `s05-06`, `s06-01b`, `s06-02`, `s07-08`, `s07-09b`; dòng "Bản v5" ở 13 trang; dữ liệu T1; bảng hình v5 ở mục 5; mục 0, 1, 2, 7, 8, 9, 10, 11, 12, 14 theo; thời gian 120 + 60 phút. Bản v4.1 ở scratchpad `sbv4/storyboard-v41.md` và trong git.
