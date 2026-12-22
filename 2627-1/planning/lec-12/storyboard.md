# Storyboard Bài 12 — Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ (giai đoạn 3: dựng lại theo NT-DSFA-14)

Tệp này thay storyboard giai đoạn 2 (bản đồng bộ v40; bản sao ở scratchpad `storyboard-before-gd3-rewrite.md`, lịch sử trong git). Deck dựng lại theo trình tự mười bước của tác giả; điểm và vòng rà của giai đoạn 2 không chuyển sang.

- **Deck:** `2627-1/lecture-12-chi-muc-va-tim-kiem-tren-du-lieu-ngoai-bo-nho.html`; bản đầu vào để giữ mặt trang: `deck.frozen-v41.html` (scratchpad). Mã nguồn "v41 `sKK-mm`" trong tệp này là mã trang của bản đó.
- **Nguồn nội dung (P1):** `materials/lec-12/lecture-note.md` commit `008bc55` (bản cuối của ghi chú dựng lại); `materials/lec-12/exercises.md` (Bài tập 12.5–12.18, số không đổi); gói thực hành `materials/lec-12/code/` (`bplus_tree.py`, `bam_mo_rong.py`, `tron_danh_sach.py`, `dem_khoi.py`). Sách: Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7 (2019), viết tắt DSC. Mọi số hiệu khối 12.k trong tệp này lấy từ ghi chú `008bc55`, không từ bảng đánh số của kế hoạch.
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md`: NT-DSFA-13 (64 + 14 trang; trang tình huống), **NT-DSFA-14** (trình tự mười bước, bố cục mạch, listing, ví dụ chạy tay bằng fragment), VP-DSFA-9 ("cấu trúc heap"), **VP-DSFA-10** (tiếng Việt chủ đạo), GC-DSFA-9 (giả mã tiếng Việt); `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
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

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14:** 1 Mở đầu (khung NT11 cộng bài toán, ví dụ, ứng dụng của cả hai bài toán); 2 Tìm bản ghi theo khóa trên đĩa và B+-Tree; 3 Băm tĩnh và băm mở rộng; 4 Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp; 5 Chỉ mục bitmap và chỉ mục đảo; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú, trừ mạch 5: ghi chú "Chỉ mục bitmap, chỉ mục đảo và trộn bằng cấu trúc heap", deck "Chỉ mục bitmap và chỉ mục đảo" (điều phối viên, 2026-12-22), vì thuật toán heap K-TRONG-Q chỉ lên deck ở lời giải Bài tập 12.15 của recitation.
2. **Số trang: 64 + 14, đúng trần NT-DSFA-13.** Mạch 1: 11; mạch 2: 19; mạch 3: 12; mạch 4: 7; mạch 5: 8; mạch 6: 7; recitation 14. Không tách trang (điều phối viên, 2026-12-22): mọi việc của vòng rà 1 đặt vào các trang có sẵn; `s02-12` và `s03-02` rút chữ để vừa một trang (mục 10).
3. **Bài toán, thuật toán chính, cải tiến:**
   - bài toán 1, tìm bản ghi theo khóa: hai cách cơ sở QUÉT, TÌM-NHỊ-PHÂN-KHỐI nằm trong phần tính chất của mạch 2; thuật toán chính B+-Tree (CHỌN-CON, TÌM-LÁ, TÌM, TÌM-KHOẢNG, CHÈN, TÁCH-LÁ, CHÈN-VÀO-CHA, TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI), vòng đầy đủ; cải tiến: băm tĩnh (vòng rút gọn), băm mở rộng (vòng đầy đủ, có cài đặt);
   - bài toán 2, chọn bản ghi theo nhiều điều kiện: thuật toán chính TRỘN, vòng đầy đủ; cải tiến: phép toán trên bitmap VÀ, HOẶC, KHÔNG; chỉ mục đảo; TRỘN-LẦN-LƯỢT (đều vòng rút gọn: ý tưởng, mã giả, chi phí). K-TRONG-Q ở recitation.
4. **Listing (NT-DSFA-14 bước 6):** mỗi thủ tục của ghi chú có một listing trên deck, tên viết hoa trùng tên trong khối thuật toán của ghi chú và trùng tên hàm Python (`quet`, `tim_nhi_phan_khoi` trong `dem_khoi.py`; `chon_con` … `k_trong_q`; VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO là `vun_heap`, `lay_dinh`, `day_vao`), mỗi thủ tục định nghĩa một lần rồi chỉ gọi lại. Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ 24 px, không thu nhỏ; mật độ theo quy tắc tạm "Mật độ trang listing" của NT-DSFA-14: mỗi thủ tục ≤ 20 dòng, mỗi cột ≤ 14 dòng, tối đa hai cột bằng `div.ex-grid2`, chữ ngoài `<pre>` tính theo NT17. Chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (GC29), để fragment của trang chạy tay gọi cùng tên. `deck_lint.py` không đếm chữ trong `<pre>`.
5. **Ví dụ chạy tay (▶):** 11 trang (`s02-03`, `s02-09`, `s02-12`, `s03-02`, `s03-04`, `s03-06`, `s03-07`, `s04-03`, `s05-03`, `s05-06`, `s07-09b`), mỗi trang ngay sau listing của nó; fragment theo NT-DSFA-14 bước 6 (mục 2). Dữ liệu chỉ lấy từ ghi chú. Đây là các trang duy nhất có `fragment` (ngoại lệ P7) và mang thuộc tính `data-handrun`.
6. **Cài đặt (bước 7):** ba trang "điểm cần lưu ý" (`s02-13`, `s03-08`, `s04-04`), lấy từ phần cài đặt §2.4, §3.3, §4.3 của ghi chú và mã gói thực hành; không mã trên mặt trang.
7. **Ứng dụng (bước 3):** trang `s01-04b` (Tình huống 12.1) và bảng `s01-10` (năm hàng trên ba loại hệ thống, mỗi hàng một trang DSC ở ghi chú diễn giả). Không số hiệu năng ngoài nguồn.
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-07`; mạch 2 `s02-12`; mạch 3 `s03-07`; mạch 4 `s04-03`; mạch 5 `s05-03`; mạch 6 `s06-04`; mạch 7 mỗi bài một "Câu hỏi (Bài tập 12.k):". Câu hỏi của mạch 2–5 là một bước của ví dụ chạy tay, lời giải hiện ở fragment kế (quyết định E9 của tác giả, NT33).
9. **Bài tập cuối mạch (bước 10):** 12.2 (`s02-18`), 12.3 (`s03-11`), 12.16 (`s04-06`), 12.4 (`s05-07`) chỉ đề; 12.8 ở Tổng kết (`s06-03`) chỉ đề, lời giải tóm tắt ở ghi chú diễn giả; recitation 12.9, 12.11, 12.13, 12.15.
10. **VP-DSFA-10:** tên tiếng Việt đứng trước, cả trong tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3); chỉ giữ tiếng Anh cho B+-Tree, bitmap, heap và chữ viết tắt (I/O). "Bitmap Index" của v41 đổi thành "chỉ mục bitmap" ở mọi mặt trang, kể cả recitation, tiếng Anh trong ngoặc viết thường "bitmap index" như DSC; "đống" đổi thành "cấu trúc heap" (VP-DSFA-9).
11. **Rà soát chạy lại từ đầu:** cấu trúc mọi mạch đổi, nên storyboard qua vòng rà toàn bài rồi từng mạch, deck qua vòng Claude CLI mới cho từng mạch (đếm lượt lại từ 1, tối đa ba chu kỳ), cùng bảy tiêu chí, cùng điều kiện dừng và các tiêu chí đã miễn (mạch 1: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán; mạch 6: Hiểu trực quan thuật toán). `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung; nêu hai bài toán (đầu vào, đầu ra, mô hình chi phí), ví dụ, ứng dụng; vấn đề trung tâm | Bài 01 ($t_T$, $t_S$, khối), CTDL (tìm nhị phân, băm) | hai bài toán có số: 76766 trên 4 khối (4,4 ms và 12,3 ms), $\{2,9\}\cap\{9,12\}=\{9\}$; 100 truy vấn mỗi giây trên 400 khối | đặt câu hỏi: cấu trúc nào chỉ ra các khối cần đọc | Mở đầu, Mục tiêu, Kiến thức tiên quyết, §1.3, §1.4, Tình huống 12.1; `topic-01`, `-04`, `-05`, `-22` | — (bìa `s01-01`) | 11 | 20 | cách nào đọc xong trước (`s01-07`) / `s01-08` |
| 2 | Tìm bản ghi theo khóa trên đĩa và B+-Tree | thuật toán | bốn tính chất của bài toán 1; QUÉT, TÌM-NHỊ-PHÂN-KHỐI làm mốc; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí của B+-Tree; Bài tập 12.2 | mô hình chi phí, bài toán 1, VD 12.4 | tra cứu điểm, khoảng, chèn trên B+-Tree; $(h_i+1)(t_S+t_T)$, cận khoảng, $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$; truy vấn điểm trên `takes` 20,5 ms, 8,2 ms khi ba mức trên ở bộ đệm | trả lời nửa "một khóa, một khoảng" | §2.1–§2.4; `topic-06` … `-09` | `s02-00` | 19 | 38 | khóa nào được thêm vào gốc (`s02-12`) / `s02-12` lượt 6 |
| 3 | Băm tĩnh và băm mở rộng | thuật toán (cải tiến) | cải tiến 1 (băm tĩnh, vòng rút gọn) và cải tiến 2 (băm mở rộng, vòng đầy đủ); giới hạn với truy vấn khoảng; Bài tập 12.3 | truy vấn điểm B+-Tree đọc $h_i+1=5$ khối | tra 1 thùng; $(1+c)$ khối; chèn trên băm mở rộng, (I1)–(I3); 52 ms cho truy vấn khoảng | trả lời "một khóa" bằng 1 khối, và vì sao B+-Tree vẫn giữ truy vấn khoảng | §3.1–§3.4; `topic-10` … `-13` | `s03-00` | 12 | 26 | CHÈN-MỞ-RỘNG làm gì với Katz (`s03-07`) / `s03-07` lượt 3 |
| 4 | Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp | thuật toán | năm tính chất của bài toán 2; ý tưởng, listing, chạy tay, cài đặt, bất biến, chi phí của TRỘN; Bài tập 12.16 | bài toán 2, VD 12.5; chỉ mục trả tập con trỏ | giao, hợp, hiệu hai danh sách; $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so sánh; $2t_S+(b_1+b_2)t_T$ | trả lời "nhiều điều kiện": chỉ đọc khối của phần giao | §4.1–§4.3; `topic-14` … `-16` | `s04-00` | 7 | 14 | TRỘN với phép hiệu xuất gì (`s04-03`) / `s04-03` lượt 6 |
| 5 | Chỉ mục bitmap và chỉ mục đảo | thuật toán (cải tiến) | cải tiến cho thuộc tính ít giá trị (bitmap) và cho từ khóa (chỉ mục đảo, TRỘN-LẦN-LƯỢT); Bài tập 12.4 | TRỘN tốn tới $10\,000$ phép so sánh khi mỗi điều kiện khớp $5\,000$ bản ghi | VÀ, HOẶC, KHÔNG trên từ máy, $\lceil n_r/w\rceil$; chỉ mục đảo; ít nhất $k$ trong $q$, cận $T(q+1)/2-T/q$ | trả lời "nhiều điều kiện" khi thuộc tính ít giá trị và khi điều kiện là từ khóa | §5.1–§5.3; `topic-17` … `-19` | `s05-00` | 8 | 14 | mấy bản ghi thỏa ba điều kiện bit (`s05-03`) / `s05-03` lượt 2 |
| 6 | Tổng kết | tổng kết | trả lời câu hỏi trung tâm có điều kiện; bảng tổng kết; bài tập tổng hợp 12.8; câu hỏi tự kiểm tra; bài tập về nhà; tài liệu | đầu ra mạch 2–5 | chọn cấu trúc theo loại truy vấn và nêu giả thiết làm lựa chọn hỏng | trả lời | §6, Tình huống 12.1–12.2, Tóm tắt; `topic-20`, `-22`, `-23`, `-25` | `s06-00` | 7 | 8 | năm câu tự kiểm tra (`s06-04`) / ghi chú diễn giả `s06-04` (NT15) |
| 7 | Bài tập trên lớp | thực hành | chạy tay bốn cấu trúc, kiểm bất biến | mạch 2–5 | lời giải 12.9, 12.11, 12.13, 12.15 khớp `exercises.md` | luyện | `exercises.md`; `topic-24` | `s07-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 12.k):" / trang lời giải kế tiếp |

Phần giảng 11 + 19 + 12 + 7 + 8 + 7 = 64 trang; 20 + 38 + 26 + 14 + 14 + 8 = 120 phút. Recitation 14 trang, 60 phút (12.9: 17; 12.11: 15; 12.13: 10; 12.15: 14; trang tiêu đề và `s07-10`: 4).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Mạch 1 để lại hai con số của VD 12.4 (quét 4,4 ms; tìm nhị phân 12,3 ms vì mỗi khối một lần định vị) và mục tiêu 10 ms mỗi truy vấn của Tình huống 12.1. Mạch 2 mở bằng tính chất "định vị đắt".
- **2 → 3.** Truy vấn điểm qua B+-Tree trên `takes` đọc $h_i+1=5$ khối, 20,5 ms khi bộ đệm rỗng, 8,2 ms khi ba mức trên ở bộ đệm (VD 12.15, NX 12.20). Mạch 3 hỏi cách đọc 1 khối.
- **3 → 4.** Chỉ mục băm và B+-Tree trả lời một điều kiện trên một khóa; điều kiện "Finance và lương 80 000" của bài toán 2 cần kết hợp hai tập con trỏ (VD 12.5).
- **4 → 5.** TRỘN tốn một phép so sánh cho mỗi định danh nó vượt qua: hai điều kiện, mỗi điều kiện khớp $5\,000$ bản ghi của `takes`, tốn tới $10\,000$ phép so sánh (câu cuối §4.3). Mạch 5 thay danh sách bằng hàng bit: 313 phép AND; phép so sánh và phép toán trên từ máy cùng được đếm là một phép toán (§1.4).
- **5 → 6.** Mỗi cấu trúc rẻ cho một loại điều kiện: bitmap trên khóa của `takes` cần $10^4$ bitmap, băm đọc mọi thùng cho truy vấn khoảng (câu cuối §5). Mạch 6 chọn cấu trúc theo loại truy vấn.
- **6 → 7.** Recitation chạy tay chèn B+-Tree, băm mở rộng, bitmap theo khoảng và trộn bằng cấu trúc heap, kiểm bất biến ở mỗi bước.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="12">`, lớp gốc `course-deck`; không `<style>`. `data-slide-id` dạng `lec12-sKK-mm`; trang tiêu đề mạch `lec12-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 12". Mã trang mới đánh lại theo mạch mới; mã trùng với v41 không có nghĩa là cùng trang (cột "Quyết định" nêu trang nguồn).
- **Fragment (ngoại lệ P7, chỉ trên trang ▶):**
  - mỗi fragment là một bước, gọi theo tên thủ tục trong listing (CHỌN-CON, TÁCH-LÁ, …) hay nhãn bước in nghiêng của ghi chú (*đọc khối giữa*, *thu hẹp đoạn*, *quét lá*, …);
  - phần đổi ở bước đó được tô (viền đậm hay nền nhạt, kèm nhãn chữ, không chỉ màu);
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`);
  - khi hiện hết, trang chứa đủ mọi bước (NT23), nên bản in và ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng chồng lớp: `figure.handrun-stack` chứa `<img>` lớp 0 (trạng thái đầu, `role="img"`, `alt` mô tả trạng thái cuối đủ mọi bước) và các lớp `-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`; mọi lớp cùng `viewBox`. Lớp CSS `.handrun-stack` (vị trí tương đối, lớp con tuyệt đối) thêm vào `lecture-course.css`, phạm vi `.lecture-12` nếu chưa dùng chung;
  - trang ▶ mang `data-handrun="true"`, kể cả trang lời giải `s07-09b` của recitation (quyết định điều phối 2026-12-22: chạy tay sau listing là bước 6 của NT-DSFA-14, không phải nới P7) và trang `s03-04` (một lượt TRA-BẢNG); `deck_lint.py` nên báo `fragment` ở trang không có thuộc tính này (việc công cụ của điều phối viên, mục 14 N4);
  - phần tử đã dùng xong (khóa đã lấy ra, ô đã vượt qua) được gạch ngang hay tô xám, không ẩn.
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái, tách bằng khoảng trắng, ngoài KaTeX (số đứng riêng cũng tính ngoài bảng), cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái, số và công thức không tính; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang chữ), 30 (trang có hình; nhắm 20), 60 (mục tiêu, nội dung, bảng tổng kết, tiêu đề "Tổng kết …", "So sánh …", tài liệu tham khảo, trang "Bài tập …" không có "Lời giải:"; công cụ nhận các loại này theo tiêu đề). Bảng chi phí NT-DSFA-7, bảng so sánh và bảng ứng dụng có tiêu đề khác cũng trần 60 nhưng công cụ báo `SYLL40`: ngoại lệ ở mục 11. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số ước theo cách đếm này; người viết deck đo lại bằng `deck_lint.py`.
- **Mật độ trang listing** (quy tắc tạm của điều phối viên, ghi ở NT-DSFA-14 đoạn "Mật độ trang listing" của `NGUYEN-TAC-HOC-PHAN.md`, chờ tác giả xác nhận; thay dòng "mã giả tính vào mật độ" của NT-DSFA-7): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục có tên ≤ 20 dòng; mỗi trang tối đa hai cột, mỗi cột ≤ 14 dòng, không thu cỡ chữ; chữ ngoài `<pre>` (dòng dẫn, Đầu vào, Đầu ra, Bất biến, Trực quan, bảng ✓) tính bình thường. Listing dài hơn thì tách thành thủ tục con có tên trùng tên trong ghi chú; mọi listing của bài đã đạt (bảng listing ở mục 4, dòng "Mật độ trang listing" ở mỗi trang listing).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 12, §k (…); Silberschatz và cộng sự 2019, …</p>`. Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trực quan.`, `Định nghĩa.`, `Thuật toán.`, `Ví dụ.`; danh sách nhãn của học phần không có "Ý tưởng", nên bước ý tưởng là một câu thường mở bằng động từ ("Đặt …", "Chia …"), trên mặt trang hay ở tiêu đề dạng câu ≤ 16 âm tiết (E1 = B: `s02-06`, `s05-01`, `s05-05`); dấu thập phân phẩy; không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); không câu từ 8 từ trở lên chép nguyên văn ghi chú (NOTECOPY).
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

- **Bảng màu (NT32)**, giữ của v41: `\tA` (term-a) cho $t_T$ và mọi số hạng truyền; `\tB` (term-b) cho $t_S$ và mọi số hạng định vị; `\tC` (term-c) cho độ sâu toàn cục $g$; `\tD` (term-d) cho độ sâu cục bộ $g_j$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình hay bảng). Phần đổi của fragment tô bằng viền đậm hay nền nhạt không màu, để không trùng bốn màu này.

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
| chỉ mục phân cụm; không phân cụm | clustering index; nonclustering index | `s02-16` | $m$ |
| thuộc tính phân biệt | uniquifier | `s02-13` | |
| băm tĩnh; thùng; thùng tràn | static hashing; bucket; overflow bucket | `s03-01` | $h$, $n_B$, $c$ |
| băm mở rộng; bảng địa chỉ thùng | extendable hashing; bucket address table | `s03-03` | |
| độ sâu toàn cục; độ sâu cục bộ | global depth; local depth | `s03-04` | $\tC{g}$; $\tD{g_j}$ |
| phép trộn | merge | `s04-02` | $L_1$, $L_2$, $\odot$ |
| chỉ mục bitmap; bitmap tồn tại | bitmap index; existence bitmap | `s05-01`; `s05-02` | $B_a$, $E$, $w$ |
| chỉ mục đảo; danh sách đảo | inverted index; posting list | `s05-04` | $L(x)$ |
| cấu trúc heap nhỏ nhất | min-heap | `s07-08` | VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO |

Ký hiệu khác: $n_r$, $f_r$, $b_r$ (`s01-02`, "Ký hiệu:"); $N$ (`s02-17`); $T$, $q$, $k$ (`s05-05`). Trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`Kⱼ₋₁`, `Pₜ₊₁`, `gⱼ`, `L₁`); chỉ số không có dạng Unicode viết bằng ngoặc vuông (`L[ℓ]`, `L[1..q]`); khóa nhỏ nhất, lớn nhất của khối viết `Kmin`, `Kmax` ở listing, ở bảng chạy tay và ở hình của cùng trang.

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục). Mật độ theo quy tắc tạm "Mật độ trang listing" của NT-DSFA-14 (mục 2): mỗi thủ tục ≤ 20 dòng, mỗi cột ≤ 14 dòng, tối đa hai cột; chữ ngoài `<pre>` tính theo NT17. Mọi listing dưới đây đã đạt, không cần tách thủ tục con.

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Chữ ngoài `<pre>` | Khối ghi chú | Hàm Python |
|---|---|---|---|---|---|---|
| `s02-02` | QUÉT (7) | TÌM-NHỊ-PHÂN-KHỐI (11) | 11 | ≈ 30 | TL 12.5, 12.6 | `quet`, `tim_nhi_phan_khoi` (`dem_khoi.py`) |
| `s02-08` | CHỌN-CON, TÌM-LÁ, TÌM (13) | TÌM-KHOẢNG (8) | 8 | ≈ 38 | TL 12.14, 12.15 | `chon_con`, `tim_la`, `tim`, `tim_khoang` |
| `s02-10` | CHÈN (7) | CHÈN-VÀO-CHA (9) | 9 | ≈ 34 | TL 12.16 | `chen`, `chen_vao_cha` |
| `s02-11` | TÁCH-LÁ (6) | TÁCH-NÚT-TRONG, TẠO-GỐC-MỚI (9) | 6 | ≈ 24 | TL 12.16 | `tach_la`, `tach_nut_trong`, `tao_goc_moi` |
| `s03-01` | TRA-BĂM-TĨNH, CHÈN-BĂM-TĨNH (9, một cột) | — | 5 | ≈ 38 | TL 12.24 | `tra_bam_tinh`, `chen_bam_tinh` |
| `s03-04` | TRA-BẢNG (3, một cột) | — | 3 | ≈ 30 (trang có hình) | TL 12.28 | `tra_bang` |
| `s03-05` | CHÈN-MỞ-RỘNG (11) | NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG (11) | 11 | ≈ 38 | TL 12.28 | `chen_mo_rong`, `nhan_doi_bang`, `tach_thung` |
| `s04-02` | TRỘN (14, một cột) | bảng ✓ | 14 | ≈ 40 | TL 12.32 | `tron` |
| `s05-02` | VÀ, HOẶC, KHÔNG (11, một cột) | — | 6 | ≈ 40 | TL 12.35 | `va`, `hoac`, `khong` |
| `s05-05` | TRỘN-LẦN-LƯỢT (7, một cột) | — | 7 | ≈ 40 | TL 12.39 | `tron_lan_luot` |
| `s07-09` | K-TRONG-Q (11, một cột) | — | 11 | ≈ 30 | TL 12.40 | `k_trong_q` |

**Công thức trung tâm** (NT31: nhãn ≤ 4, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)}$ (Đ 12.3) | `s01-06` | (1) truyền $b$ khối · (2) định vị $S$ lần | `takes`: $400\cdot\tA{0{,}1}+1\cdot\tB{4}=44$ ms (VD 12.3); `s02-01`: rải rác 1 640 ms | "Trực quan. Một lần định vị bằng 40 lần truyền." |
| $\underbrace{(\lfloor\log_2b_r\rfloor+1)}_{(1)}\underbrace{(\tB{t_S}+\tA{t_T})}_{(2)}$ (MĐ 12.7(b)) | `s02-03` ▶ | (1) số vòng · (2) một lần đọc rời | VD 12.4: 12,3 ms; `takes`: 36,9 ms | "Trực quan. Mỗi vòng bỏ nửa đoạn." |
| $(h_i+1)(t_S+t_T)$ (MĐ 12.18(b)) | `s02-15` | bảng chi phí theo đại lượng (khối đọc, thời gian, bộ đệm, bộ nhớ) | Katz 16,4 ms; `takes` 20,5 ms; ba mức trên ở bộ đệm 8,2 ms | "Trực quan. Mỗi mức một khối." |
| $\underbrace{h_i}_{(1)}+\underbrace{\lfloor m/\lceil(n-1)/2\rceil\rfloor}_{(2)}+\underbrace{1}_{(3)}$ nút (MĐ 12.18(c)) | `s02-16` | (1) gốc tới lá đầu · (2) lá giữa · (3) lá cuối | El Said–Kim theo nhãn a, c, d: $3+1+1=5\le6$ | "Trực quan. Lá giữa chỉ chứa khóa khớp và đầy từ một nửa." |
| $h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$ (ĐL 12.19) | `s02-17` | hình cây ít khóa nhất | $n=4$: $N\ge2^{h_i}$, 4, 8, 16; $N=12$: $4\ge3$; $n=100$, $N=10^6$: $h_i\le4$ | "Trực quan. Trừ gốc, nút trong chia ít nhất $\lceil n/2\rceil$ nhánh." |
| $(1+c)(t_S+t_T)$ (MĐ 12.25) | `s03-02` ▶ | (1) thùng và $c$ thùng tràn; kỳ vọng $f_r/(1+d)$ | `takes`: $10\,000/480\approx20{,}8<25$ | — (ba trường hợp ở dòng hiển thị) |
| $2^{\tC{g}-\tD{g_j}}$ mục trỏ tới thùng $j$ ((I2), Đ 12.27) | `s03-09` | bảng thủ tục × bất biến; "Nhắc lại:" $g$, $g_j$ | [Mozart]: $2^{1-1}=1$, $2^{2-1}=2$, $2^{3-1}=4$ | "Trực quan. Bit sau tiền tố không đổi thùng."; ở `s03-05`: $g_j<g$ tách ngay, $g_j=g$ nhân đôi trước |
| $\underbrace{\tB{2t_S}}_{(1)}+\underbrace{\tA{(b_1+b_2)\,t_T}}_{(2)}$ và số phép so (MĐ 12.33) | `s04-05` | bảng đánh giá; (1) mỗi danh sách một lần định vị · (2) truyền $b_1+b_2$ khối | VD 12.20: 8,2 ms; $3+3-1=5$ phép so | bảng đánh giá là bảng thành phần (NT31); hình tô "đã vượt qua" ở `s04-03` |
| $\lceil n_r/w\rceil$ phép toán (MĐ 12.36(b)) | `s05-02` | dòng "Trực quan." mang công thức | `takes`: $\lceil10\,000/32\rceil=313$ | "Trực quan. Một phép toán trên từ máy xử lý $w$ vị trí." |
| $T(q+1)/2-T/q$ phép so sánh (TL 12.39) | `s05-06` ▶ | (1) lần trộn thứ $i$, danh sách cùng dài $T/q$ | $q=3$, $T=6$: $5\le10$; $q=32$: $\approx16{,}5\,T$ | "Trực quan. Mỗi định danh của $L(x_1)$ bị so ở $q-1$ lần trộn." |

**Kết quả chính và trang:**

| Kết quả | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|
| MĐ 12.7 (quét, tìm nhị phân) | `s02-02` (QUÉT), `s02-03` ▶ (fragment cuối) | dòng "Bất biến:" với vế duy trì trên `s02-03` |
| MĐ 12.17 (chèn giữ B+-Tree) | `s02-14` | bảng `Thủ tục \| Chia \| Cho phép \| Giữ` trên `s02-14` |
| MĐ 12.22 (chi phí chèn) | `s02-14` | một dòng: tốt nhất ghi 1 nút, xấu nhất $2h_i+1$; Lamport $5\le7$ |
| ĐL 12.19 (cận chiều cao) | `s02-17` | dòng $N\ge2^{h_i}$ với $n=4$ và bước then chốt $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$; chứng minh đủ ở ghi chú |
| MĐ 12.18 (tra cứu đúng; chi phí điểm, khoảng); NX 12.20 (bộ nhớ) | `s02-15`, `s02-16` | dòng "Bất biến:" trên `s02-15` |
| MĐ 12.25 (băm tĩnh) | `s03-02` ▶ (fragment cuối) | tốt nhất, xấu nhất, kỳ vọng ở dòng hiển thị |
| MĐ 12.29 (bất biến băm mở rộng) | `s03-09` | bảng thủ tục × (I1)–(I3) theo chứng minh |
| MĐ 12.30 (chi phí băm mở rộng) | `s03-10` | — |
| MĐ 12.33 (trộn đúng, chi phí, bộ nhớ) | `s04-05` | bảng: bất biến, khởi tạo, duy trì, kết thúc, phép so, bộ nhớ |
| MĐ 12.36 (kích thước, chi phí bitmap) | `s05-02` | — |
| MĐ 12.41 (trộn bằng cấu trúc heap) | `s07-09b` ▶ | dòng "Bất biến:" |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Bộ sinh hình ở `tools/courses/ds-foundation-algorithms/2627-1/img/lec-12/`; mọi nhãn ≤ 5 âm tiết (nhãn dài hơn tính đủ âm tiết vào số đếm), chữ ≥ 16 px khi deck rộng 390 px, `role="img"`, `<title>`, `alt` nêu khẳng định và số then chốt. Hình chạy tay là chồng lớp `<tên>-run-0.svg` … `-run-k.svg` (mục 2); lớp k chỉ chứa phần thêm ở fragment k. Phần đổi tô bằng viền đậm kèm nhãn chữ, không viền đỏ (NT32: bốn màu `term-a` … `term-d` giữ cho bốn đại lượng).

| Tệp | Trang | Trạng thái | Nội dung |
|---|---|---|---|
| `takes-lookup-lanes-slide.svg` | `s01-04b` | sửa | ba làn cùng tỉ lệ: "quét" 44 ms, "tìm nhị phân" 36,9 ms (9 khối), "B+-Tree, đệm" 8,2 ms (2 khối); vạch "10 ms mỗi lượt" |
| `instructor-blocks-search-slide.svg` | `s01-07` | giữ | bốn khối, đường quét và đường tìm nhị phân 1–3 |
| `instructor-time-bars-slide.svg` | `s01-08` | sửa | hai thanh 4,4 ms và 12,3 ms, mỗi thanh hai đoạn: định vị (`term-b`, 4 và 12 ms), truyền (`term-a`, 0,4 và 0,3 ms), nhãn chữ "định vị", "truyền" |
| `instructor-ids-blocks-slide.svg` | `s01-09` | mới (bố cục của `instructor-blocks-search-slide.svg`) | 12 ô số 1–12 chia 4 khối; hàng "Finance" tô ô 2, 9; hàng "80 000" tô ô 9, 12; ô 9 viền đậm, nhãn "chỉ đọc khối 3" |
| `io-seq-random-slide.svg` | `s02-01` | giữ | 44 ms và 1 640 ms cùng tỉ lệ |
| `binary-search-run-0..3.svg` | `s02-03` ▶ | mới (từ `binary-search-rules-slide.svg`) | bốn khối 1–4 với ngoặc $[lo,hi]$; lớp 1–3: khối giữa 2, 3, 4 viền đậm, `Kmin`, `Kmax` dưới khối, nhãn phép so "v > Kmax", ngoặc mới $[3,4]$, $[4,4]$, "lo ← 3", "lo ← 4", "thấy 76766"; hình thay bảng vết |
| `multilevel-index-slide.svg` | `s02-04` | sửa nhãn | ba mức, ngoặc "3 mức"; tầng đáy "chỉ mục dày", "10 000 khối"; khung phóng chỉ mục thưa 4 mục, mục (45565, 3) tô, nhãn "khóa ≤ v lớn nhất"; tìm 58583 |
| `multilevel-overflow-slide.svg` | `s02-05` | sửa nhãn | khối tràn chứa 32222, con trỏ từ bản ghi 22222; đường nét đứt "TÌM-NHỊ-PHÂN-KHỐI: không có" dừng ở khối 2; đường nét liền "theo con trỏ: +1 khối"; bỏ "không thấy" và "12.6" |
| `bplus-instructor-slide.svg` | `s02-06` | sửa | cây $n=4$, khung phóng ba khoảng của [Einstein \| Gold], nhãn "$n=4$", "mức 3"; bỏ đường tìm Katz |
| `bplus-search-run-0..7.svg` | `s02-09` ▶ | mới (từ `bplus-find-range-slide.svg`) | lớp 0: cây VD 12.9; lớp 1–3: đường Katz nét liền, số ①②③; lớp 4–7: đường El Said nét đứt, chữ a–d, bốn tên khớp tô nền, Mozart gạch "dừng" |
| `bplus-lamport-run-0..6.svg` | `s02-12` ▶ | mới (từ `bplus-before-lamport-slide.svg`, `bplus-insert-lamport-slide.svg`) | lớp 0: cây sau Adams, nhãn "sau Adams"; mỗi lớp thêm một hàng trạng thái bên dưới cây (không che cây): lá tạm 4 khóa, "thừa 1"; hai lá, "chép Kim"; cha tạm 5 con, "thừa 1"; hai nút trong, "chuyển Gold"; gốc [Gold \| Mozart], "3 con: dừng" |
| `bplus-min-trees-slide.svg` | `s02-17` | giữ | ba cây ít khóa nhất $h_i=2,3,4$: 4, 8, 16 khóa |
| `static-hash-run-0..4.svg` | `s03-02` ▶ | mới (từ `static-hash-id-slide.svg`) | lớp 0: tám thùng rỗng; lớp 1: mười hai mã ở thùng của chúng, tổng chữ số dưới mỗi mã; lớp 2: thùng 5 đầy, thùng tràn [58583, 98345]; lớp 3: đường 22222 "1 khối"; lớp 4: đường 98345 "2 khối" |
| `extendable-hash-step1-slide.svg` | `s03-03` | sửa | ba lần chèn đầu; dải bảy khoa với bốn bit đầu, bit đầu tách bằng khoảng trắng; tên khoa cạnh tên giảng viên; tên bước chữ xám ("nhân đôi", "tách") |
| `extendable-hash-depths-run-0..1.svg` | `s03-04` ▶ | sửa (từ `extendable-hash-depths-slide.svg`) | lớp 0: $g=2$ sau nhân đôi khi chèn Einstein, thùng [Mozart] và [Srinivasan, Wu] mỗi thùng "2 mục", chú thích trạng thái, dải bit; lớp 1: TRA-BẢNG(Wu), "10" của Finance 1010 tô, mục 10 viền đậm, nhãn "π = 10" |
| `extendable-run-a-0..6.svg` | `s03-06` ▶ | mới (từ `extendable-hash-einstein-slide.svg`, `extendable-hash-step3-slide.svg`) | lớp 0: trạng thái $g=1$; mỗi lớp thêm một hàng trạng thái có nhãn thủ tục: TRA-BẢNG, NHÂN-ĐÔI $g=2$, TÁCH, thử lại; El Said; NHÂN-ĐÔI $g=3$; TÁCH, thử lại; thùng đầy viền đậm, nhãn "đầy"; $g$, $g_j$ màu `term-c`, `term-d` kèm chữ; bit đang xét đóng khung |
| `extendable-run-b-0..4.svg` | `s03-07` ▶ | mới (từ `extendable-hash-step3-slide.svg`, `-step4-`, `-final-`) | lớp 0: trạng thái sau Gold, Katz chờ; lớp 1: đường 111; lớp 2: hai thùng mới 110, 111; lớp 3: Katz vào 111; lớp 4: Califieri, Singh, Crick vào thùng; nhãn "cùng giá trị băm"; thùng tràn [Brandt] dưới 111; "8 mục, 5 thùng" |
| `merge-run-0..7.svg` | `s04-03` ▶ | mới (bố cục của `posting-merge-slide.svg`, dữ liệu VD 12.20, VD 12.5) | hai hàng $L_1$ "Comp. Sci.", $L_2$ "lương ≥ 90 000", mũi tên $i$, $j$; ba dải kết quả $\cap$, $\cup$, $\setminus$; mỗi lớp: mũi tên tiến, nhãn phép so, ô vừa vượt qua tô xám, số vào dải; lớp 7: $[2,9]$, $[9,12]$, ô 12 "phần còn lại" |
| `bitmap-grid-slide.svg` | `s05-01` | mới (từ hình ghi chú `bitmap-ops.svg`) | lưới 12 cột, đầu cột là tên giảng viên; trái: Finance, "lương 80 000", AND, ô 9 "Singh"; phải: hai khoảng lương "< 80 000", "≥ 80 000", nhãn "mỗi cột một bit 1" |
| `bitmap-run-0..5.svg` | `s05-03` ▶ | mới (từ hình ghi chú `bitmap-ops.svg`) | lớp 0: mười hai cột có tên ở đầu cột, hàng Comp. Sci., Physics, $\ge$80 000, $E$; lớp 1: hàng HOẶC; lớp 2: hàng VÀ, ba ô tô; lớp 3: bit 4 về 0 ở $E$, Physics, $\ge$80 000; lớp 4: hàng bù, ô 4 viền đậm, nhãn "đã xóa, bù thành 1"; lớp 5: hàng VÀ $E$, 8 ô tô |
| `inverted-index-slide.svg` | `s05-04` | mới | cột từ khóa data, clean, base, mũi tên tới hộp danh sách $[1,2]$, $[1,3]$, $[2,3]$, nhãn "tăng dần"; hai thanh cùng tỉ lệ "bitmap: $10^6$ bit", "danh sách: 64 000 bit" |
| `kofq-count-run-0..4.svg` | `s05-06` ▶ | mới (từ `kofq-count-merge-slide.svg`) | lớp 0: ba danh sách, nhãn "q = 3, k = 2, T = 6"; lớp 1–3: danh sách đếm $D$ sau mỗi bước; lớp 4: ô có số lần ≥ 2 tô |
| `throughput-bars-slide.svg` | `s06-01` | sửa | ô trái: năm thanh 100 truy vấn (4 400, 3 690, 2 050, 820, 410 ms), cặp "khối · định vị" và giả thiết dưới thanh; ô phải: đường $(4+m)\cdot4{,}1$ và vạch 44 ms, giao tại $m=6$, nhãn "không phân cụm"; mũi tên "$m$ = 2 000: ≥ 8 646,9 ms" |
| `recit-bplus-a-slide.svg`, `recit-bplus-31-slide.svg`, `recit-bplus-d-slide.svg`, `recit-hash-29-slide.svg` | `s07-02`, `s07-02b`, `s07-03`, `s07-05b` | giữ | như v41 |
| `kofq-heap-run-0..4.svg` | `s07-09b` ▶ | mới (từ `kofq-heap-slide.svg`) | lớp 0: ba danh sách, dải "xuất" rỗng; lớp 1: heap sau VUN-HEAP; lớp 2–4: một lượt mỗi định danh 1, 2, 3: phần tử đã lấy gạch ngang, heap vẽ lại, định danh vào dải "xuất" |

Hình v41 không còn dùng (xóa khỏi `img/lec-12/` khi deck được nhận, sau khi `deck_lint` báo không trang nào liên kết): `binary-search-rules-slide.svg`, `scan-vs-binary-slide.svg`, `overflow-binary-search-slide.svg`, `bplus-find-range-slide.svg`, `bplus-insert-adams-slide.svg`, `bplus-insert-flow-slide.svg`, `bplus-before-lamport-slide.svg`, `bplus-insert-lamport-slide.svg`, `bplus-katz-after-insert-slide.svg`, `static-hash-id-slide.svg`, `extendable-hash-insert-flow-slide.svg`, `extendable-hash-einstein-slide.svg`, `extendable-hash-step3-slide.svg`, `extendable-hash-step4-slide.svg`, `extendable-hash-final-slide.svg`, `extendable-hash-depths-slide.svg` (thành chồng lớp), `extendable-hash-proof-slide.svg` (bảng `s03-09` thay), `posting-merge-slide.svg`, `kofq-count-merge-slide.svg`, `kofq-heap-slide.svg`, `structure-choice-slide.svg`. Hình `merge-invariant-slide.svg` của v1 không dựng (phần tô "đã vượt qua" lên `merge-run`). Hình của ghi chú (không đuôi `-slide`) giữ, vì ghi chú dùng; `chapter-structure.svg` không có bản trang chiếu (`s01-05`).

Mạch có hình (NT29): 1 (`s01-04b`, `s01-07`, `s01-08`, `s01-09`), 2 (8 trang: `s02-01`, `-03`, `-04`, `-05`, `-06`, `-09`, `-12`, `-17`), 3 (5: `s03-02`, `-03`, `-04`, `-06`, `-07`), 4 (`s04-03`), 5 (`s05-01`, `s05-03`, `s05-04`, `s05-06`), 6 (`s06-01`), 7 (5).

## 6. Từng trang

Mỗi trang ghi: mạch và vị trí trong trình tự NT-DSFA-14; mục đích; việc của sinh viên; đối tượng trung tâm; dữ kiện và ký hiệu kế thừa; kiến thức đầu vào; sản phẩm học tập và bằng chứng kiểm; mặt trang; hình; fragment (trang ▶); ghi chú diễn giả; quyết định (`giữ | sửa | gộp | tách | thêm | bỏ`) kèm trang nguồn v41 và lý do; số đếm dự kiến; `note-topic-id` và mục tiêu (NT34).

### Mạch 1 — Mở đầu (`#/1`, 11 trang, 20 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng bước 1–3 của NT-DSFA-14 cho hai bài toán: bài toán 1 (`s01-06`), ví dụ (`s01-07`, `s01-08`), ứng dụng có số (`s01-04b`, Tình huống 12.1, đặt giữa "Nội dung" và "Vấn đề trung tâm" theo NT-DSFA-13(b)); bài toán 2 kèm ví dụ (`s01-09`); bảng ứng dụng của cả hai (`s01-10`). Tiêu chí miễn ở vòng rà (tác giả 2026-12-20, giữ cho mạch mở đầu đã nới): Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán; người rà chấm "Ý đồ", "Dẫn dắt", "Liên kết ví dụ–toán" trên các trang bài toán. Nguồn DSC của bài toán và ứng dụng chỉ ở ghi chú diễn giả.

Thứ tự: `s01-01`, `s01-02`, `s01-03`, `s01-04`, `s01-06`, `s01-07`, `s01-08`, `s01-04b`, `s01-09`, `s01-10`, `s01-05`.

#### `lec12-s01-01` — Bìa

- **Mục đích; việc của sinh viên:** nêu luận điểm của bài; đọc.
- **Mặt trang:** tiêu đề "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ", "Bài 12"; luận điểm "Chỉ mục (index) cho biết cần đọc khối nào để tìm bản ghi, khỏi đọc cả bảng." (17 âm tiết ≤ 22, `THESIS22`); tên học phần, học kỳ, trường.
- **Ghi chú diễn giả:** hai bài toán của bài (tìm theo khóa; chọn theo nhiều điều kiện) và bốn đối tượng (mô hình chi phí, B+-Tree và chỉ mục băm, phép trộn, chỉ mục bitmap và chỉ mục đảo), theo đoạn mở đầu của ghi chú.
- **Quyết định:** sửa (v41 `s01-01`): thêm "(index)" vì đây là lần đầu "chỉ mục" trên mặt trang (VP-DSFA-10).
- **Số đếm:** 16. **note-topic-id:** —. **Mục tiêu:** —.

#### `lec12-s01-02` — Tiên quyết và quy ước

- **Mục đích:** nhắc ba kiến thức dùng ngay: khối với $t_T$, $t_S$ (Bài 01), hàm băm, tìm nhị phân $\lfloor\log_2s\rfloor+1$ lần so (CTDL); ký hiệu $n_r$, $f_r$, $b_r$.
- **Việc của sinh viên:** đọc bảng nhắc lại, tính $10\,000/25=400$.
- **Mặt trang:** giữ v41: bảng `Kiến thức | Nhắc lại` ba hàng; "**Ký hiệu:** $n_r$ bản ghi, $f_r$ bản ghi một khối, $b_r$ khối."; khối hiển thị $\tA{t_T}=0{,}1$ ms, $\tB{t_S}=4$ ms; `takes`: $10\,000/25=400$; $s=8$: 4 lần so. Thêm "(block)" sau "Khối" trong ô đầu, "(transfer)", "(seek)" sau "truyền", "định vị" (VP-DSFA-10).
- **Ghi chú diễn giả:** cấu trúc heap và các phép VUN-HEAP, LẤY-ĐỈNH, ĐẨY-VÀO (Thuật toán 10.14) chỉ cần ở recitation, nên nhắc ở `s07-08`; bất biến vòng lặp (Mệnh đề 05.19) nhắc ở trang có dòng "Bất biến:" đầu tiên (`s02-03`).
- **Quyết định:** sửa nhẹ (v41 `s01-02`): ba chữ tiếng Anh lần đầu; nội dung giữ vì đủ cho mạch 1–5.
- **Số đếm:** khoảng 30. **note-topic-id:** `lec-12-topic-01`, `-02`. **Mục tiêu:** 1.

#### `lec12-s01-03` — Mục tiêu học tập

- **Mặt trang:** năm dòng, mỗi dòng một động từ, ≤ 12 âm tiết (NT34), theo năm mục tiêu của ghi chú:
  1. "Tính thời gian quét, tìm nhị phân theo lần truyền, định vị" (12);
  2. "Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao" (12);
  3. "Chèn trên băm; chứng minh bất biến bảng địa chỉ thùng" (11);
  4. "Tính giao, hợp, hiệu bằng trộn, bitmap, danh sách đảo" (11);
  5. "Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng" (12).
- **Ghi chú diễn giả:** mỗi mục tiêu gắn mạch và bài tập theo mục 7; mục tiêu 3 gồm băm tĩnh và băm mở rộng, mục tiêu 4 kèm chi phí của mỗi cách.
- **Quyết định:** sửa (v41 `s01-03`; vòng 1 K7): dòng 3 thêm "bảng địa chỉ thùng", dòng 4 thêm "danh sách đảo", theo mục tiêu 3, 4 của ghi chú.
- **Số đếm:** trước 58, sau 58 ≤ 60. **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả năm.

#### `lec12-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`: "Mở đầu"; "Tìm bản ghi theo khóa trên đĩa và B+-Tree"; "Băm tĩnh và băm mở rộng"; "Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp"; "Chỉ mục bitmap và chỉ mục đảo"; "Tổng kết"; "Bài tập trên lớp". "**Đọc trước:** Silberschatz, Korth, Sudarshan, *Database System Concepts*, ấn bản 7, §14.1–14.3, §14.5, §15.3, §24.3, §24.5."
- **Quyết định:** sửa (v41 `s01-04`): tên mạch mới (NT-DSFA-14, VP-DSFA-10: "Chỉ mục bitmap" thay "Bitmap Index"); thêm §15.3 (phép chọn hội) và §24.3 (bitmap) vào "Đọc trước".
- **Số đếm:** khoảng 50 ≤ 60. **note-topic-id:** —. **Mục tiêu:** —.

#### `lec12-s01-06` — Bài toán: tìm bản ghi theo khóa trên đĩa

- **Mạch / bước:** mạch 1, bước 1 của bài toán 1.
- **Mục đích:** phát biểu bài toán 1 với đầu vào, đầu ra và mô hình chi phí; đặt công thức dùng cho cả bài, kèm dòng thay số và cách đọc (NT31).
- **Việc của sinh viên:** gọi tên hai số hạng; kiểm dòng thay số 44 ms.
- **Đối tượng trung tâm:** thời gian I/O $\tA{b\,t_T}+\tB{S\,t_S}$.
- **Dữ kiện, ký hiệu kế thừa:** $t_T$, $t_S$, $b_r$, `takes` 400 khối từ `s01-02`.
- **Kiến thức đầu vào:** Định nghĩa 01.4, Nhận xét 01.6.
- **Sản phẩm; bằng chứng:** ở `s01-08`, viết đúng $b$, $S$ của hai cách tìm.
- **Mặt trang:**
  - "**Đầu vào:** tệp $b_r$ khối; điều kiện $A=v$ hay $lb\le A\le ub$. **Đầu ra:** các bản ghi thỏa."
  - "**Mô hình:** khối liền nhau chung một lần định vị:"
  - $$\underbrace{\tA{b\,t_T}}_{(1)}+\underbrace{\tB{S\,t_S}}_{(2)};\qquad\texttt{takes}\colon\ 400\cdot\tA{0{,}1}+1\cdot\tB{4}=44\ \text{ms}$$
  - chú giải `.formula-legend`: "(1) truyền $b$ khối · (2) định vị $S$ lần; khối rời, mỗi khối một lần"
  - "**Trực quan.** Một lần định vị bằng 40 lần truyền: $\tB{t_S}=40\,\tA{t_T}$."
- **Hình:** không.
- **Ghi chú diễn giả:** điều kiện $A=v$ là truy vấn điểm, $lb\le A\le ub$ là truy vấn khoảng (tên và tiếng Anh lên mặt trang ở `s01-07` và `s02-09`); kết quả là phép chọn (selection). $t_S$ gồm dịch đầu đọc và độ trễ quay (Định nghĩa 12.3); mô hình bỏ qua thời gian tính toán. Nguồn: ghi chú §1.2–§1.3, Đ 12.3, VD 12.3; DSC §15.2, tr. 692.
- **Quyết định:** thêm (kế hoạch `s01-06`, công thức từ v41 `s02-03`); vòng 1 M1-1, K10: dòng "Mô hình:" theo câu cuối Đ 12.3, bỏ "bộ đệm" (thuật ngữ đi trước định nghĩa), thêm dòng thay số và "Trực quan."; hai cụm tiếng Anh "point query", "range query" chuyển sang trang dùng chúng lần đầu để trang về trần.
- **Số đếm:** trước khoảng 40, sau khoảng 39 (trần 40). **note-topic-id:** `lec-12-topic-03`, `-04`. **Mục tiêu:** 1.

#### `lec12-s01-07` — Ví dụ: tìm mã 76766, câu hỏi

- **Mạch / bước:** mạch 1, bước 2 của bài toán 1; câu hỏi của mạch (NT33).
- **Mục đích:** cho sinh viên dự đoán trước khi tính; lộ hiểu nhầm "ít khối hơn thì nhanh hơn".
- **Việc của sinh viên:** chọn một phương án.
- **Đối tượng trung tâm:** bốn khối của bảng giảng viên (VD 12.2, 12.4).
- **Kiến thức đầu vào:** `s01-06`; tìm nhị phân (CTDL).
- **Sản phẩm; bằng chứng:** câu trả lời có lý do, kiểm ở `s01-08`.
- **Mặt trang:** "Bảng giảng viên: 12 bản ghi trên 4 khối, xếp theo `ID`. Truy vấn điểm (point query): $\texttt{ID}=76766$." "**Câu hỏi:** cách nào đọc xong trước?" ba phương án: "tìm nhị phân (binary search)", "quét tuyến tính (linear search)", "như nhau".
- **Hình:** `instructor-blocks-search-slide.svg` (giữ; nhãn không có ms, 76766 ở khối 4).
- **Ghi chú diễn giả:** phương án sai và hiểu nhầm: "tìm nhị phân" (chỉ đếm khối), "như nhau" (coi $t_S$ cùng cỡ $t_T$). Nguồn: ghi chú VD 12.4; DSC Hình 14.1, tr. 625.
- **Quyết định:** sửa (v41 `s02-04`): thêm "Truy vấn điểm (point query)" (lần đầu trên mặt trang, chuyển từ `s01-06`).
- **Số đếm:** trước khoảng 22, sau khoảng 25 (trần 30). **note-topic-id:** `lec-12-topic-02`, `-04`. **Mục tiêu:** 1.

#### `lec12-s01-08` — Ví dụ: tìm mã 76766, lời giải

- **Mạch / bước:** mạch 1, bước 2; lời giải câu hỏi của mạch.
- **Mục đích:** tách thời gian thành lần định vị và lần truyền.
- **Việc của sinh viên:** điền $b$, $S$ cho hai cách và so.
- **Đối tượng trung tâm:** hai thanh 4,4 ms và 12,3 ms, mỗi thanh hai phần.
- **Sản phẩm; bằng chứng:** hai dòng thay số đúng; giải thích được "mỗi khối một lần định vị".
- **Mặt trang:**
  - "**Lời giải:** quét xong trước."
  - "Mỗi vòng tìm nhị phân phải so xong mới biết khối kế, nên 3 khối cần 3 lần định vị."
  - "Quét: $b=4$, $S=1$; tìm nhị phân: $b=3$, $S=3$."
  - $$\tA{0{,}4}+\tB{4}=4{,}4\ \text{ms}\ <\ 12{,}3\ \text{ms}=\tA{0{,}3}+\tB{12}$$
- **Hình:** `instructor-time-bars-slide.svg`, sửa: mỗi thanh chia hai đoạn, định vị màu `term-b` (4 và 12 ms), truyền màu `term-a` (0,4 và 0,3 ms), nhãn chữ "định vị", "truyền" trên đoạn (NT32, không chỉ màu).
- **Ghi chú diễn giả:** bảng vết ba vòng ($lo$, $hi$, $mid$) ở trang chạy tay `s02-03`, sau listing. Nguồn: ghi chú VD 12.4.
- **Quyết định:** sửa (v41 `s02-05`): bỏ bảng vết (sang `s02-03`); vòng 1 G4: hình tách màu định vị và truyền.
- **Số đếm:** khoảng 25, không đổi (trần 30). **note-topic-id:** `lec-12-topic-04`. **Mục tiêu:** 1.

#### `lec12-s01-04b` — Tình huống: hệ đăng ký môn học

- **Mạch / bước:** mạch 1, bước 3 (ứng dụng có số) của bài toán 1; trang tình huống của NT-DSFA-13(b).
- **Mục đích:** đặt mục tiêu 10 ms mỗi truy vấn trên một hệ thật; cho thấy quét và tìm nhị phân không đạt, B+-Tree có bộ đệm thì đạt.
- **Việc của sinh viên:** tính $1\,000/100$ và so ba làn.
- **Đối tượng trung tâm:** ba làn 44 ms, 36,9 ms, 8,2 ms trên `takes`.
- **Mặt trang:**
  - "`takes`: 400 khối liền nhau; 100 truy vấn mỗi giây, mỗi truy vấn tìm một bản ghi theo khóa chính."
  - $$\begin{aligned}1\,000/100&=10\ \text{ms}\\ 400\cdot\tA{0{,}1}+\tB{4}&=44\ \text{ms}\\ 9\,(\tA{0{,}1}+\tB{4})&=36{,}9\ \text{ms}\\ 2\,(\tA{0{,}1}+\tB{4})&=8{,}2\ \text{ms}\end{aligned}$$
  - "8,2 ms: B+-Tree giữ ba mức trên trong bộ đệm (buffer), chỉ đọc lá và khối bản ghi."
- **Hình:** `takes-lookup-lanes-slide.svg`, sửa: ba làn cùng tỉ lệ, nhãn ≤ 5 âm tiết: "quét" 44 ms, "tìm nhị phân" 36,9 ms (9 khối), "B+-Tree, đệm" 8,2 ms (2 khối); vạch "10 ms mỗi lượt" giữ.
- **Ghi chú diễn giả:** 100 truy vấn: 4 400 ms (quét), 3 690 ms (tìm nhị phân), 820 ms (B+-Tree có bộ đệm), chỉ cái cuối vừa một giây (Tình huống 12.1). Tìm nhị phân đọc $\lfloor\log_2400\rfloor+1=9$ khối (VD 12.6). Nguồn: ghi chú Tình huống 12.1, VD 12.6; DSC §14.3, tr. 634.
- **Quyết định:** giữ vị trí (NT-DSFA-13(b)); vòng 1 M1-2(a), M1-3, M1-4, K17: tên của làn 8,2 ms trên mặt trang, thêm làn 36,9 ms, số hạng theo thứ tự $b\,t_T+S\,t_S$. Mốc "tối đa 2 khối rời" không dùng (ĐG3 bị bác).
- **Số đếm:** trước 24, sau khoảng 29 (trần 30). **note-topic-id:** `lec-12-topic-22`. **Mục tiêu:** 1, 5.

#### `lec12-s01-09` — Bài toán: chọn bản ghi theo nhiều điều kiện

- **Mạch / bước:** mạch 1, bước 1 và 2 của bài toán 2.
- **Mục đích:** phát biểu bài toán 2 và cho một ví dụ giao hai tập trên định danh 1–12.
- **Việc của sinh viên:** đọc hai tập trên hình, giao chúng, nói khối cần đọc.
- **Đối tượng trung tâm:** $\{2,9\}\cap\{9,12\}=\{9\}$ (VD 12.5) trên 12 ô, 4 khối.
- **Dữ kiện kế thừa:** bảng giảng viên, bốn khối.
- **Sản phẩm; bằng chứng:** chỉ ra khối 3; viết được tập Comp. Sci. $\{1,7,11\}$ (câu hỏi tự kiểm tra §1, ghi chú diễn giả).
- **Mặt trang:**
  - "**Đầu vào:** điều kiện nối bằng và, hoặc, không; mỗi điều kiện cho một tập định danh (identifier)."
  - "**Đầu ra:** định danh thỏa. **Mô hình:** đếm khối đọc, phép so sánh."
  - $$\underbrace{\{2,9\}}_{\text{Finance}}\cap\underbrace{\{9,12\}}_{80\,000}=\{9\}$$
- **Hình:** `instructor-ids-blocks-slide.svg` (mới, từ bố cục `instructor-blocks-search-slide.svg`): 12 ô đánh số 1–12 chia 4 khối; hàng "Finance" tô ô 2, 9; hàng "80 000" tô ô 9, 12; ô 9 viền đậm, nhãn "chỉ đọc khối 3".
- **Ghi chú diễn giả:** định danh là số thứ tự bản ghi $1,\ldots,n_r$, hay con trỏ bản ghi; điều kiện và, hoặc, không gọi là hội, tuyển, phủ định; với kho văn bản, định danh là số hiệu tài liệu, mỗi từ khóa một tập, và truy vấn "ít nhất $k$ trong $q$ từ khóa" (`s01-10`). Wu, Singh thuộc Finance; Singh, Kim lương 80 000. Nguồn: ghi chú §1.4, VD 12.5; DSC §14.6.1, tr. 662.
- **Quyết định:** thêm (kế hoạch `s01-09`); vòng 1 G9, M1-5: hình 12 ô và 4 khối thay dòng "Kết luận:"; vế "$q$ từ khóa" sang `s01-10`; định danh 1–12 trên hình.
- **Số đếm:** trước khoảng 40, sau khoảng 28 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-05`. **Mục tiêu:** 4.

#### `lec12-s01-10` — Ứng dụng trong hệ cơ sở dữ liệu và máy tìm kiếm

- **Mạch / bước:** mạch 1, bước 3 của cả hai bài toán.
- **Mục đích:** nêu vai trò của từng cấu trúc trong hệ thật (NT-DSFA-14 bước 3), mỗi hàng có nguồn.
- **Việc của sinh viên:** ghép mỗi hệ với cấu trúc và vai trò.
- **Đối tượng trung tâm:** bảng so sánh `Hệ thống | Cấu trúc | Vai trò` (loại "bảng so sánh" của NT17, trần 60; mỗi ô ≤ 6 từ).
- **Mặt trang:**

  | Hệ thống | Cấu trúc | Vai trò |
  |---|---|---|
  | hệ cơ sở dữ liệu | B+-Tree | thông dụng nhất, cả khóa chính |
  | hệ cơ sở dữ liệu | băm | trong bộ nhớ; ít dùng trên đĩa |
  | hệ cơ sở dữ liệu | trộn tập con trỏ | hội điều kiện: đọc phần giao |
  | phân tích dữ liệu | chỉ mục bitmap | đếm bản ghi, không đọc bảng |
  | máy tìm kiếm | chỉ mục đảo, trộn | VÀ, HOẶC; $k$ trong $q$ từ |

- **Ghi chú diễn giả (nguồn từng hàng):** B+-Tree dùng rộng rãi nhất trong các cấu trúc giữ hiệu quả khi chèn, xóa (DSC §14.3, tr. 634); khai báo khóa chính thì phần lớn hệ tự tạo chỉ mục (§14.7, tr. 665); phần lớn hệ không dùng chỉ mục băm cho dữ liệu trên đĩa, chủ yếu vì truy vấn khoảng (§24.5, tr. 1203); phép chọn hội lấy tập con trỏ từ chỉ mục của từng điều kiện, giao rồi chỉ đọc bản ghi của phần giao (§15.3.3, tr. 700); chỉ mục bitmap đếm bản ghi thỏa bằng giao hàng bit rồi đếm bit 1 (§24.3, tr. 1184); máy tìm kiếm giữ danh sách tài liệu cho mỗi từ khóa; truy vấn tài liệu chứa ít nhất $k$ trong $q$ từ khóa rồi xếp hạng (§31.5, tr. 31-13–31-14; Note 15.1, tr. 721).
- **Quyết định:** thêm (kế hoạch `s01-10`); vòng 1 M1-8, K4: ô băm theo ghi chú §1.3; "VÀ, HOẶC" thay "AND, OR" (cùng tên listing `s05-02`); ghi loại trần; ô ≤ 6 từ; nhận vế "$q$ từ khóa" từ `s01-09`.
- **Số đếm:** trước khoảng 55, sau khoảng 50 (bảng so sánh, trần 60). **note-topic-id:** `lec-12-topic-04`, `-05`. **Mục tiêu:** 5.

#### `lec12-s01-05` — Vấn đề trung tâm

- **Mục đích:** nêu câu hỏi trung tâm của ghi chú với dữ liệu, đầu ra, tài nguyên (NT11).
- **Việc của sinh viên:** đọc câu hỏi; giữ nó qua các mạch.
- **Mặt trang:** một hộp, hai câu, mỗi câu ≤ 20 từ: "**Câu hỏi:** bảng 400 khối nhận 100 truy vấn mỗi giây, tức 10 ms mỗi truy vấn. Cấu trúc nào chỉ ra khối cần đọc cho một khóa, khoảng hay nhiều điều kiện?"
- **Hình:** không. Bản trang chiếu của `chapter-structure.svg` (vòng 1 G1) đã thử trên giấy: hộp hai câu đếm 30, cộng nhãn hình thì vượt trần 30 của trang có hình; câu hỏi là phần NT11 bắt buộc, nên bỏ hình.
- **Ghi chú diễn giả (câu trả lời theo mạch, chỉ ở đây):** mạch 2: B+-Tree đọc $h_i+1=5$ khối, 20,5 ms, 8,2 ms khi ba mức trên ở bộ đệm; mạch 3: băm đọc 1 thùng khi không tràn, nhưng đọc mọi thùng cho truy vấn khoảng; mạch 4: trộn hai tập định danh rồi chỉ đọc khối của phần giao; mạch 5: bitmap thay trộn bằng 313 phép AND trên `takes`, chỉ mục đảo cho từ khóa; mạch 6: chọn theo loại truy vấn và giả thiết. Nguồn: đoạn mở đầu của ghi chú.
- **Quyết định:** sửa (v41 `s01-05`); vòng 1 M1-9, K11: tách thành hai câu ≤ 20 từ, thêm "10 ms mỗi truy vấn" (Tình huống 12.1).
- **Số đếm:** trước 31, sau khoảng 30 (trang chữ, trần 40; câu dài nhất 16 từ). **note-topic-id:** đoạn mở đầu. **Mục tiêu:** 5.

### Mạch 2 — Tìm bản ghi theo khóa trên đĩa và B+-Tree (`#/2`, 19 trang, 38 phút)

Trình tự NT-DSFA-14 của bài toán 1: tính chất (bước 4) với hai cách cơ sở làm mốc: định vị đắt (`s02-01`); tệp xếp theo khóa, kèm listing QUÉT, TÌM-NHỊ-PHÂN-KHỐI và chạy tay (`s02-02`, `s02-03`); một khối chứa nhiều mục (`s02-04`); tệp thay đổi (`s02-05`). Thuật toán chính B+-Tree: ý tưởng (`s02-06`, `s02-07`), mã giả và chạy tay (`s02-08` … `s02-12`), cài đặt (`s02-13`), đánh giá theo thứ tự của ghi chú: tính đúng của phép chèn (`s02-14`), cận chiều cao (`s02-17`), chi phí truy vấn điểm và khoảng (`s02-15`, `s02-16`), bài tập (`s02-18`). Ví dụ chính của mạch (NT23) là chèn Lamport (`s02-12`); hai trang chạy tay kia là bước 6 bắt buộc của NT-DSFA-14 cho listing của chúng (mục 12, chỗ lệch 1).

#### `lec12-s02-00` — 2. Tìm bản ghi theo khóa trên đĩa và B+-Tree (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." + "Tìm bản ghi theo khóa trên đĩa và B+-Tree"; dòng dẫn "B+-Tree dựng từ bốn tính chất của đĩa và tệp, nên mỗi khóa chỉ đọc vài khối." (18 ≤ 25, `LEAD25`); từ khóa "định vị · tệp xếp theo khóa · chỉ mục nhiều mức · B+-Tree · tách nút".
- **Ghi chú diễn giả (40–100 âm tiết):** kế thừa từ mạch 1: bài toán 1 và mô hình $b\,t_T+S\,t_S$, VD 12.4 (4,4 ms và 12,3 ms). Việc của mạch: rút bốn tính chất, dựng B+-Tree từ chúng, chứng minh nó đúng và tính chi phí. Đầu ra cho mạch 3: truy vấn điểm trên `takes` vẫn đọc 5 khối.
- **Quyết định:** sửa (v41 `s02-00` và `s03-00` gộp; mạch 2 cũ "Mô hình chi phí I/O và phép chọn" và mạch 3 cũ "Chỉ mục có thứ tự và B+-Tree" thành một mạch theo NT-DSFA-14); vòng 1 K12: dòng dẫn thành câu khẳng định. Tên khác tiêu đề trang nội dung đầu (NT12).
- **Số đếm:** 18 + 11. **note-topic-id:** `## 2`. **Mục tiêu:** 1, 2.

#### `lec12-s02-01` — Một lần đọc rời bằng 41 lần truyền liền

- **Mạch / bước:** mạch 2, bước 4, tính chất "định vị đắt".
- **Mục đích:** cho thấy chi phí do số lần định vị quyết định, không chỉ số khối.
- **Việc của sinh viên:** thay số vào công thức của `s01-06` cho 400 khối liền nhau và rải rác.
- **Đối tượng trung tâm:** hai thanh 44 ms và 1 640 ms.
- **Dữ kiện kế thừa:** $\tA{b\,t_T}+\tB{S\,t_S}$ (`s01-06`); `takes` 400 khối (`s01-04b`).
- **Sản phẩm; bằng chứng:** tính được tỉ số $1\,640/44\approx37$; nói được cách giải phải giảm số lần định vị.
- **Mặt trang:**
  - "Đọc 400 khối của `takes`:"
  - $$\begin{aligned}400\cdot\tA{0{,}1}+1\cdot\tB{4}&=44\ \text{ms}\\ 400\cdot\tA{0{,}1}+400\cdot\tB{4}&=1\,640\ \text{ms}\end{aligned}$$ (nhãn "liền nhau", "rải rác" ở trên hình, không trong `\text{}`, NT26)
  - "Một lần đọc rời tốn $\tA{t_T}+\tB{t_S}=4{,}1$ ms."
  - "**Kết luận:** cách giải phải giảm số lần định vị."
- **Hình:** `io-seq-random-slide.svg` (giữ).
- **Ghi chú diễn giả:** một lần định vị bằng $t_S/t_T=40$ lần truyền (`s01-06`); một lần đọc rời gồm định vị và truyền, bằng $(t_S+t_T)/t_T=41$ lần truyền (ghi chú §2.1, tính chất "Định vị đắt"). $1\,640/44\approx37$ lần (VD 12.3); bộ đệm giữ khối vừa đọc, nên khối dùng ở mọi truy vấn chỉ đọc từ đĩa một lần (Nhận xét 12.4); mọi phép đếm của bài giả sử bộ đệm rỗng. Nguồn: ghi chú §1.2, §2.1; DSC §15.2, tr. 692.
- **Quyết định:** sửa (v41 `s02-03`); vòng 1 G15, K6: tiêu đề theo câu của ghi chú (41 lần, cùng số với thân trang); số 40 chỉ ở `s01-06`.
- **Số đếm:** trước khoảng 22, sau khoảng 18 (trần 30). **note-topic-id:** `lec-12-topic-03`, `-06`. **Mục tiêu:** 1.

#### `lec12-s02-02` — Thuật toán: quét tuyến tính và tìm nhị phân trên khối

- **Mạch / bước:** mạch 2, bước 4 (tính chất "tệp xếp theo khóa") và bước 6 cho hai cách cơ sở (vòng rút gọn: ý tưởng, mã giả, chi phí; chạy tay và chi phí tìm nhị phân ở `s02-03`).
- **Mục đích:** viết đủ bước hai cách cơ sở, để B+-Tree có mốc so sánh.
- **Việc của sinh viên:** đọc listing; chỉ ra dòng dùng tính chất "tệp xếp theo khóa".
- **Đối tượng trung tâm:** hai listing.
- **Kiến thức đầu vào:** tìm nhị phân trên mảng (CTDL); `s01-08`.
- **Sản phẩm; bằng chứng:** sinh viên chạy được TÌM-NHỊ-PHÂN-KHỐI ở `s02-03`.
- **Mặt trang:**
  - "Tệp xếp theo khóa: một lần so loại mọi khối ở một phía."
  - "**Đầu vào:** $b_r$ khối; điều kiện $\varphi$ hay khóa $v$. **Đầu ra:** bản ghi thỏa hay "không có"."
  - hai cột `<pre>` (listing như v1: QUÉT 7 dòng, TÌM-NHỊ-PHÂN-KHỐI 11 dòng, nhãn bước *đọc khối giữa*, *so với khoảng khóa*, *thu hẹp đoạn*):

```
QUÉT(φ)
  định vị khối 1
  với i ← 1..b_r:
    đọc khối i
    xuất mọi bản ghi của khối thỏa φ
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
      trả bản ghi A = v của khối, hay "không có"
    nếu v < Kmin: hi ← mid − 1   ▷ thu hẹp đoạn
    ngược lại: lo ← mid + 1
  trả "không có"
```

  - dưới cột trái: "QUÉT: $\tB{t_S}+b_r\,\tA{t_T}$; `takes`: 44 ms."
- **Mật độ trang listing:** cột trái 7, cột phải 11 dòng (≤ 14); thủ tục dài nhất 11 dòng (≤ 20); chữ ngoài `<pre>` khoảng 30.
- **Ghi chú diễn giả:** quét không dùng tính chất nào và dừng sớm chỉ khi khóa chính đã khớp; QUÉT định vị một lần rồi truyền $b_r$ khối liền (MĐ 12.7(a)); tìm nhị phân dùng tính chất thứ hai; trường hợp biên: $v$ nằm giữa khóa lớn nhất của một khối và khóa nhỏ nhất của khối kế, *thu hẹp đoạn* làm đoạn rỗng và dòng cuối trả "không có". Nguồn: ghi chú TL 12.5, 12.6, MĐ 12.7.
- **Quyết định:** sửa (v41 `s02-05b`): giả mã dạng công thức thay bằng hai listing đủ bước (NT-DSFA-14 bước 6); hình `binary-search-rules-slide.svg` bỏ; vòng 1 M2-6: thêm chi phí QUÉT (MĐ 12.7(a)); dòng dẫn và Đầu vào rút gọn để chữ ngoài `<pre>` dưới trần.
- **Số đếm:** trước khoảng 30, sau khoảng 30 (trần 40; `<pre>` không tính). **note-topic-id:** `lec-12-topic-06`. **Mục tiêu:** 1.

#### `lec12-s02-03` — Ví dụ: tìm nhị phân trên khối ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay ngay sau listing) và bước 8 (bất biến, chi phí của MĐ 12.7(b)) cho cách cơ sở.
- **Mục đích:** chạy TÌM-NHỊ-PHÂN-KHỐI trên VD 12.4; rút bất biến và cận số lần đọc; thay số cho `takes`.
- **Việc của sinh viên:** dự đoán khối giữa và đoạn $[lo,hi]$ của vòng kế trước khi bấm.
- **Đối tượng trung tâm:** bốn khối với đoạn $[lo,hi]$ thu hẹp dần.
- **Dữ kiện kế thừa:** bốn khối và $v=76766$ (`s01-07`); listing (`s02-02`).
- **Sản phẩm; bằng chứng:** ba vòng đúng; đếm $\lfloor\log_24\rfloor+1=3$; tính 9 lần đọc cho 400 khối.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "Bốn khối, $v=76766$."
  - "**Bất biến:** khối chứa $v$ thuộc $[lo,hi]$; *thu hẹp đoạn* chỉ bỏ khối không chứa $v$."
  - $$\underbrace{(\lfloor\log_2b_r\rfloor+1)}_{(1)}\,\underbrace{(\tB{t_S}+\tA{t_T})}_{(2)}\colon\quad b_r=4\colon\ 3\cdot4{,}1=12{,}3;\qquad b_r=400\colon\ 9\cdot4{,}1=36{,}9\ \text{ms}$$
  - chú giải `.formula-legend`: "(1) số vòng · (2) một lần đọc rời"
  - "**Trực quan.** Mỗi vòng bỏ nửa đoạn."
- **Hình:** chồng lớp `binary-search-run-0..3.svg` (mục 5): bốn khối 1–4, ngoặc $[lo,hi]$; dưới mỗi khối giữa là `Kmin`, `Kmax`; nhãn phép so ≤ 5 âm tiết trên hình ("v > Kmax", "thấy 76766"). Hình thay bảng vết của v1 (NT30): $lo$, $hi$, $mid$, `Kmin`, `Kmax` và phép so đều nằm trên hình.
- **Fragment** (5 lượt; mỗi lượt gọi theo nhãn bước của listing):
  1. *đọc khối giữa*, *so với khoảng khóa*, *thu hẹp đoạn*, vòng 1: khối 2 viền đậm, "22222, 33456", nhãn "v > Kmax", ngoặc mới $[3,4]$, "lo ← 3";
  2. như trên, vòng 2: khối 3, "45565, 76543", "v > Kmax", ngoặc $[4,4]$, "lo ← 4";
  3. *đọc khối giữa*, *so với khoảng khóa*, vòng 3: khối 4, "76766, 98345", nhãn "thấy 76766";
  4. dòng "Bất biến:";
  5. công thức chi phí, chú giải, dòng "Trực quan.".
- **Ghi chú diễn giả:** bất biến: khởi tạo $[1,b_r]$ chứa mọi khối; duy trì: với $v<$ Kmin, mọi khóa từ khối $mid$ trở đi không nhỏ hơn Kmin $>v$, nên bỏ $[mid,hi]$ không mất khối chứa $v$, trường hợp $v>$ Kmax đối xứng; kết thúc: đoạn rỗng thì $v$ không có. Số vòng không quá số chữ số nhị phân của $b_r$, tức $\lfloor\log_2b_r\rfloor+1$; với $b_r=400$: $2^8=256\le400<512$, nên 9; mỗi vòng đọc một khối ở vị trí mới. `takes`: tìm nhị phân nhanh hơn quét $44-36{,}9=7{,}1$ ms (VD 12.6). Nhắc lại: bất biến vòng lặp (Mệnh đề 05.19). Nguồn: ghi chú VD 12.4, MĐ 12.7(b), VD 12.6.
- **Quyết định:** gộp (v41 `s02-06`, `s02-06b`, bảng vết của `s02-05`); vòng 1 M2-5, M2-16, K10: công thức theo đúng dạng MĐ 12.7(b), vế duy trì của bất biến trên mặt trang, chú giải và "Trực quan." (NT31); trang dùng hình hiện dần của mục 5. Bảng vết 3 cột kèm hình đếm khoảng 52, trên trần 30, nên bỏ bảng, giữ hình (phần chạy tay nằm trên hình). Mốc "> 4,4 ms" không thêm (bác ở vòng 1, lặp `s01-08`).
- **Số đếm:** trước khoảng 38 (bảng vết, trang chữ), sau khoảng 29 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-06`. **Mục tiêu:** 1.

#### `lec12-s02-04` — Mỗi lần đọc chọn một trong 100 nhánh

- **Mạch / bước:** mạch 2, bước 4, tính chất "một khối chứa nhiều mục".
- **Mục đích:** thay tìm nhị phân (2 nhánh mỗi lần đọc) bằng chỉ mục (100 nhánh mỗi lần đọc).
- **Việc của sinh viên:** đếm số lần đọc theo mức: 3 so với 14.
- **Đối tượng trung tâm:** chỉ mục ba mức trên một triệu bản ghi (VD 12.8) và chỉ mục thưa 4 mục của bảng giảng viên (VD 12.7).
- **Dữ kiện kế thừa:** bốn khối; `s02-03` (cận $\lfloor\log_2\cdot\rfloor+1$).
- **Sản phẩm; bằng chứng:** tìm 58583 qua mục (45565, 3) (hình); tính $\lceil\log_210\,001\rceil=14$.
- **Mặt trang:**
  - "**Định nghĩa.** Chỉ mục thưa (sparse index) giữ khóa đầu của mỗi khối."
  - "Chỉ mục nhiều mức (multilevel index): chỉ mục thưa trên chỉ mục dày (dense index)."
  - $$\lceil\log_2 10\,001\rceil\cdot4{,}1=14\cdot4{,}1=57{,}4\ \text{ms}\ >\ 3\cdot4{,}1=12{,}3\ \text{ms}$$ (vế trái: tìm nhị phân trên chỉ mục dày; vế phải: một khối mỗi mức; tên hai vế ở nhãn hình)
- **Hình:** `multilevel-index-slide.svg`, sửa nhãn: tầng đáy "chỉ mục dày" và "10 000 khối"; ngoặc ba tầng "3 mức"; khung phóng chỉ mục thưa 4 mục, mục (45565, 3) tô, nhãn "khóa ≤ v lớn nhất" chỉ quy tắc tìm.
- **Ghi chú diễn giả:** một khối 4 KB chứa 100 cặp (khóa, con trỏ) (DSC §14.2.2, tr. 628–630); chỉ mục thưa tìm mục có khóa lớn nhất không vượt $v$, đúng khi tệp xếp theo khóa của chỉ mục; phản ví dụ: chỉ mục thưa theo tên trên tệp xếp theo mã tìm Mozart trả rỗng; vì vậy chỉ mục không phân cụm phải dày (Nhận xét 12.11). Một triệu bản ghi cần 10 000 khối chỉ mục dày; tìm nhị phân trên chúng đọc 14 khối. Cả hai số chưa tính khối dữ liệu. Nguồn: ghi chú §2.2, VD 12.7, 12.8.
- **Quyết định:** sửa (v41 `s03-01`); vòng 1 M2-7: nhãn "10 000 khối", "3 mức", quy tắc "khóa lớn nhất không vượt $v$" (nhãn ≤ 5 âm tiết trên khung phóng); định nghĩa rút gọn để trang có hình dưới trần 30.
- **Số đếm:** trước khoảng 28, sau khoảng 28 (trần 30). **note-topic-id:** `lec-12-topic-07`. **Mục tiêu:** 2.

#### `lec12-s02-05` — Chèn làm tệp lệch thứ tự khóa

- **Mạch / bước:** mạch 2, bước 4, tính chất "tệp thay đổi"; giới hạn của tìm nhị phân và chỉ mục tĩnh (mở bước 5).
- **Mục đích:** cho thấy chèn vào tệp xếp theo khóa đặt bản ghi ngoài thứ tự trên đĩa, mỗi lần tìm nó tốn thêm một lần định vị.
- **Việc của sinh viên:** lần theo hai đường tìm 32222 trên hình.
- **Đối tượng trung tâm:** khối tràn chứa 32222 (Nhận xét 12.8).
- **Dữ kiện kế thừa:** bốn khối; chỉ mục thưa 4 mục (`s02-04`).
- **Sản phẩm; bằng chứng:** nói được vì sao TÌM-NHỊ-PHÂN-KHỐI dừng ở khối 2, và chi phí $+4{,}1$ ms của đường theo con trỏ.
- **Mặt trang:**
  - "Chèn bản ghi 32222: khối 2 đầy, bản ghi vào khối tràn (overflow block)."
  - "**Kết luận:** tìm 32222 tốn thêm $4{,}1$ ms."
- **Hình:** `multilevel-overflow-slide.svg`, sửa nhãn: con trỏ từ bản ghi 22222 tới khối tràn; đường nét đứt dừng ở khối 2, nhãn "TÌM-NHỊ-PHÂN-KHỐI: không có" (7 âm tiết, tính vào số đếm); đường nét liền tới khối tràn, nhãn "theo con trỏ: +1 khối"; mục (22222, 2) của chỉ mục thưa dẫn cùng đường; bỏ "không thấy", bỏ "12.6".
- **Ghi chú diễn giả:** bản ghi chèn là (32222, Verdi, Music, 48 000); khối tràn đặt cuối tệp, nối bằng con trỏ từ 22222. TÌM-NHỊ-PHÂN-KHỐI như đã viết dừng ở khối 2 và báo không có; phép tìm đúng đi theo con trỏ. Sau nhiều lần chèn, thứ tự trên đĩa lệch khỏi thứ tự khóa, tra cứu và quét chậm dần; tệp và chỉ mục tĩnh phải tổ chức lại; khối chỉ mục cũng có khối tràn (DSC §14.3, tr. 634). Giới hạn thứ hai: tìm theo khoa trên tệp xếp theo `ID` không dùng được tìm nhị phân. B+-Tree giữ cân bằng khi chèn. Nguồn: ghi chú NX 12.8, §2.2 (đoạn cuối); DSC Hình 13.8, tr. 599.
- **Quyết định:** gộp (v41 `s03-01b` và hai giới hạn của `s02-07`); vòng 1 M2-3, K3, K19: bỏ "cuối tệp" và câu con trỏ (hình mang), nửa sau "Kết luận:" xuống ghi chú diễn giả, hai nhãn đường theo tên thủ tục.
- **Số đếm:** trước khoảng 32, sau khoảng 29 (gồm nhãn 7 âm tiết; trần 30). **note-topic-id:** `lec-12-topic-06`, `-07`. **Mục tiêu:** 1, 2.

#### `lec12-s02-06` — Ghép bốn tính chất thành B+-Tree

- **Mạch / bước:** mạch 2, bước 5 (ý tưởng của B+-Tree) trên một cây cụ thể.
- **Mục đích:** nêu ý tưởng bằng bốn tính chất vừa rút (`s02-01` … `s02-05`), mỗi tính chất cho một đặc điểm của cây.
- **Việc của sinh viên:** chỉ mỗi đặc điểm trên cây VD 12.9.
- **Đối tượng trung tâm:** cây VD 12.9, $n=4$.
- **Sản phẩm; bằng chứng:** ghép đúng bốn cặp; chỉ ra cây con chứa Katz theo khoảng (chạy đủ ở `s02-09`).
- **Mặt trang:** tiêu đề là câu ý tưởng (động từ "ghép", ≤ 16 âm tiết, E1 = B); bốn dòng `tính chất: đặc điểm`:
  - "định vị đắt: mỗi nút một khối"
  - "khối nhiều mục: nút tới $n$ con"
  - "xếp theo khóa: lá nối theo khóa"
  - "tệp thay đổi: đầy từ nửa, tràn thì tách"
- **Hình:** `bplus-instructor-slide.svg`, sửa: bỏ đường tìm Katz (đường này hiện dần ở `s02-09`), giữ khung phóng ba khoảng; nhãn "$n=4$", "mức 3" trên hình.
- **Ghi chú diễn giả:** 12 tên của bảng giảng viên; mỗi nút tối đa $n=4$ con trỏ; mọi lá ở mức 3, $h_i=3$. Đọc từng dòng: mỗi nút một khối, nên mỗi mức một lần đọc rời; một khối chứa khoảng 100 khóa, nên mỗi lần đọc chọn một trong 100 nhánh; khóa trong nút và chuỗi lá xếp tăng, cho truy vấn khoảng; nút đầy từ một nửa thay cho đầy hẳn, nên chèn không phải sắp lại cả mức; cây chỉ cao thêm khi gốc tách, nên mọi lá cùng độ sâu. Nguồn: ghi chú §2.3 (đoạn dẫn), VD 12.9; DSC Hình 14.9, tr. 636.
- **Quyết định:** sửa (v41 `s03-03`); vòng 1 G5, M2-2: câu ý tưởng mở bằng động từ ở tiêu đề, bốn dòng gọi tên tính chất của `s02-01` … `s02-05`; dòng "12 tên…" xuống ghi chú diễn giả. Tiêu đề cũ "Ví dụ: B+-Tree theo tên giảng viên".
- **Số đếm:** trước khoảng 30, sau khoảng 29 (trần 30). **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-07` — B+-Tree bậc $n$

- **Mạch / bước:** mạch 2, bước 5 (định nghĩa làm rõ ý tưởng).
- **Mục đích:** phát biểu Đ 12.13: độ đầy, cân bằng, tính chất khoảng.
- **Việc của sinh viên:** kiểm từng điều kiện trên cây `s02-06`.
- **Mặt trang:** giữ v41 `s03-02`: "**Định nghĩa.** Bậc $n\ge3$; khóa ở lá đôi một khác nhau."; bảng `Nút | Khác gốc | Gốc`: lá (leaf node) $\lceil(n-1)/2\rceil$ tới $n-1$ khóa, 0 tới $n-1$; nút trong (nonleaf node) $\lceil n/2\rceil$ tới $n$ con, 2 tới $n$ con; "Mọi lá cùng mức $h_i$." "Cây con $P_j$ chứa khóa thuộc $[K_{j-1},K_j)$." Thêm "Con trỏ cuối của lá trỏ tới lá kế."
- **Ghi chú diễn giả:** kiểm trên cây VD 12.9 (lá 2–3 khóa, nút trong 2–4 con, mọi lá độ sâu 3); phi ví dụ: đổi $P_2$, $P_3$ của [Einstein | Gold] thì độ đầy và cân bằng vẫn đúng nhưng tìm Katz dừng sai ở lá [Einstein, El Said]. Khóa trùng: khóa ghép với con trỏ bản ghi. Nguồn: ghi chú Đ 12.13.
- **Quyết định:** giữ (v41 `s03-02`), thêm dòng lá kế (Đ 12.13, cần cho TÌM-KHOẢNG).
- **Số đếm:** khoảng 34 (trần 40). **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-08` — Thuật toán: tìm trên B+-Tree

- **Mạch / bước:** mạch 2, bước 5–6 (ý tưởng một câu, listing).
- **Mục đích:** viết đủ bước của tìm điểm và tìm khoảng, chia thành thủ tục.
- **Việc của sinh viên:** chỉ ra thủ tục nào TÌM và TÌM-KHOẢNG cùng gọi.
- **Đối tượng trung tâm:** bốn thủ tục.
- **Mặt trang:**
  - "Ở mỗi nút trong, chọn cây con duy nhất mà khoảng khóa có thể chứa $v$; tìm khoảng xuống lá của $lb$ rồi đi dọc chuỗi lá."
  - "**Đầu vào:** cây, $v$ hay $[lb,ub]$. **Đầu ra:** con trỏ bản ghi hay "không có"; các khóa trong $[lb,ub]$ theo thứ tự."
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

  Cột trái 13 dòng, cột phải 8 dòng.
- **Mật độ trang listing:** cột trái 13, cột phải 8 dòng (≤ 14); thủ tục dài nhất TÌM-LÁ 6 dòng (≤ 20); chữ ngoài `<pre>` khoảng 38 (trần 40). Không cần tách thủ tục con: CHỌN-CON, TÌM-LÁ, TÌM đã là ba thủ tục riêng, cùng tên với ghi chú.
- **Ghi chú diễn giả:** CHỌN-CON dùng tính chất khoảng, quy ước $K_0=-\infty$, $K_p=+\infty$ cho hai con biên; TÌM-LÁ trả cả đường đi vì phép chèn cần cha; mỗi lần gọi CHỌN-CON xuống một mức, nên TÌM-LÁ đọc $h_i$ nút. Nguồn: ghi chú TL 12.14, 12.15.
- **Quyết định:** sửa (v41 `s03-06`): thay quy tắc dạng công thức bằng bốn listing (NT-DSFA-14 bước 6); hình `bplus-find-range-slide.svg` chuyển thành chồng lớp của `s02-09`.
- **Số đếm:** khoảng 38 (chữ ngoài `<pre>`, trần 40). **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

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
- **Hình:** chồng lớp `bplus-search-run-0..7.svg`; lớp 0 là cây VD 12.9.
- **Fragment** (7 lượt; nhãn trên hình ≤ 5 âm tiết):
  1. CHỌN-CON tại gốc [Mozart]: Katz $<$ Mozart, chọn $P_1$; cạnh tô, nhãn "① < Mozart";
  2. CHỌN-CON tại [Einstein | Gold]: Katz $\ge$ Gold, chọn $P_3$; nhãn "② ≥ Gold";
  3. TÌM, *tìm trong lá* [Gold, Katz, Kim]: Katz $=K_2$, trả con trỏ; ô Katz tô, nhãn "③ trả $P_2$"; dòng 16,4 ms;
  4. TÌM-KHOẢNG, *tìm lá đầu*: TÌM-LÁ(gốc, El Said) chọn $P_1$ rồi $P_2$ (Einstein ≤ El Said < Gold), tới lá [Einstein, El Said]; đường nét đứt, nhãn "a";
  5. *quét lá*: bỏ Einstein, xuất El Said; ô El Said tô, nhãn "b";
  6. *sang lá kế*: lá [Gold, Katz, Kim], xuất ba tên; ba ô tô, nhãn "c";
  7. *sang lá kế*: lá [Mozart, Singh], Mozart $>$ Kim, dừng; ô Mozart gạch, nhãn "d dừng"; dòng "Truy vấn khoảng: …".
- **Ghi chú diễn giả:** đường Katz và đường El Said chung cạnh gốc ($P_1$), tách ở [Einstein | Gold]; truy vấn khoảng đọc lá thứ ba mà không quay lại nút trong, nhờ con trỏ lá kế. Nguồn: ghi chú VD 12.10, 12.11.
- **Quyết định:** thêm (kế hoạch `s02-09`, hình từ v41 `s03-06`): NT-DSFA-14 bước 6 cho listing `s02-08`; dữ liệu VD 12.10, 12.11.
- **Số đếm:** khoảng 26 (trần 30). **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-10` — Thuật toán: chèn vào B+-Tree

- **Mạch / bước:** mạch 2, bước 5–6.
- **Mục đích:** nêu ý tưởng tách nút; listing hai thủ tục chính của phép chèn.
- **Việc của sinh viên:** chỉ ra dòng làm cây cao thêm và dòng gọi lại chính nó.
- **Mặt trang:**
  - "Lá đầy thì tách đôi và đưa một khóa lên cha; cha đầy thì tách tiếp; cây chỉ cao thêm khi gốc tách."
  - "**Đầu vào:** cây bậc $n$, khóa $v$ chưa có. **Đầu ra:** cây có thêm $v$, vẫn là B+-Tree."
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

  Cột trái 7 dòng, cột phải 9 dòng. Thêm "tách nút (node split)" ở câu đầu (lần đầu trên mặt trang).
- **Mật độ trang listing:** cột trái 7, cột phải 9 dòng (≤ 14); thủ tục dài nhất 9 dòng (≤ 20); chữ ngoài `<pre>` khoảng 34 (trần 40).
- **Ghi chú diễn giả:** đường đi do TÌM-LÁ đọc nằm trong bộ đệm suốt phép chèn, nên cha không phải đọc lại; mỗi lần CHÈN-VÀO-CHA gọi lại, nút xét lên một mức, nhiều nhất $h_i-1$ lần. Nguồn: ghi chú TL 12.16.
- **Quyết định:** sửa (v41 `s03-10`): hai dòng "Tách lá: …", "Tách nút trong: …" và hình lưu đồ `bplus-insert-flow-slide.svg` thay bằng listing (NT-DSFA-14 bước 6).
- **Số đếm:** khoảng 34 (trần 40). **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-11` — Thuật toán: chèn vào B+-Tree, tách nút

- **Mạch / bước:** mạch 2, bước 6 (trang tiếp nối cùng tiêu đề, NT-DSFA-14: listing vượt một trang thì tách, không bỏ bước).
- **Mục đích:** listing ba thủ tục con; phân biệt chép lên và chuyển lên.
- **Việc của sinh viên:** với $n=4$, tính số khóa lá cũ giữ (2) và $t$ của nút trong (3).
- **Mặt trang:**
  - "Tách lá: khóa nhỏ nhất của lá mới được chép lên cha và vẫn ở lá. Tách nút trong: $K_t$ được chuyển lên, rời mức này."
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

  Cột trái 6 dòng, cột phải 9 dòng.
- **Mật độ trang listing:** cột trái 6, cột phải 9 dòng (≤ 14); thủ tục dài nhất 6 dòng (≤ 20); chữ ngoài `<pre>` khoảng 24 (trần 40).
- **Ghi chú diễn giả:** "ghi C, C′" khớp dòng chi phí "TÁCH-LÁ hoặc TÁCH-NÚT-TRONG: 2 lần ghi" của TL 12.16 và hàm `tach_la`, `tach_nut_trong`; $n=4$: lá cũ giữ 2 khóa, nút trong giữ 3 con trỏ. Nguồn: ghi chú TL 12.16; DSC Hình 14.13–14.15, tr. 642–643.
- **Quyết định:** thêm (kế hoạch `s02-11`): listing của năm thủ tục không vừa một trang ở 24 px, mỗi cột ≤ 14 dòng.
- **Số đếm:** khoảng 24. **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

#### `lec12-s02-12` — Ví dụ: chèn Lamport ▶

- **Mạch / bước:** mạch 2, bước 6 (chạy tay CHÈN và các thủ tục con); ví dụ chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy một phép chèn có cả TÁCH-LÁ và TÁCH-NÚT-TRONG; cho sinh viên đoán khóa lên gốc.
- **Việc của sinh viên:** chọn phương án; theo từng lượt bấm, kiểm số khóa và số con.
- **Đối tượng trung tâm:** cây sau khi chèn Adams (VD 12.12), chèn Lamport (VD 12.13).
- **Dữ kiện kế thừa:** cây `s02-06`; listing `s02-10`, `s02-11`.
- **Sản phẩm; bằng chứng:** chọn Gold; giải thích Kim chép lên còn Gold chuyển lên.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "Cây sau khi chèn Adams: cha của lá [Gold, Katz, Kim] có 4 con. Chèn Lamport."
  - hiện sẵn: "**Câu hỏi:** khóa nào được thêm vào gốc?" bốn phương án một hàng: "Kim · Gold · Lamport · không khóa nào".
  - lượt 6: "**Lời giải:** Gold; TẠO-GỐC-MỚI không chạy, chiều cao vẫn 3."
- **Hình:** chồng lớp `bplus-lamport-run-0..6.svg`. Lớp 0: cây sau Adams, nhãn "sau Adams" (gốc [Mozart]; [Califieri | Einstein | Gold], [Srinivasan]; sáu lá). Các lớp sau thêm một hàng trạng thái bên dưới cây, không che và không vẽ lại cây; nút đang xét viền đậm trên cây.
- **Fragment** (6 lượt):
  1. TÌM-LÁ: Lamport $<$ Mozart, $P_1$; Lamport $\ge$ Gold, $P_4$; đường tô, lá [Gold, Katz, Kim] viền đậm;
  2. *chèn vào lá*: hàng trạng thái "lá tạm [Gold, Katz, Kim, Lamport]", nhãn "thừa 1";
  3. TÁCH-LÁ: hàng "[Gold, Katz] · [Kim, Lamport]"; Kim tô, nhãn "chép Kim";
  4. CHÈN-VÀO-CHA: hàng "cha tạm [Califieri | Einstein | Gold | Kim]", năm con trỏ đánh số 1–5, nhãn "thừa 1";
  5. TÁCH-NÚT-TRONG: $t=\lceil5/2\rceil=3$; hàng "[Califieri | Einstein], 3 con · [Kim], 2 con"; Gold khoanh, nhãn "chuyển Gold";
  6. CHÈN-VÀO-CHA tại gốc: hàng "gốc [Gold | Mozart]", nhãn "3 con: dừng"; dòng "Lời giải:".
- **Ghi chú diễn giả:** hiểu nhầm của ba phương án sai: "Kim" lẫn khóa chép lên từ lá với khóa lên gốc; "Lamport" nghĩ khóa mới đi lên; "không khóa nào" nghĩ phép tách dừng ở cha dù cha có 5 con trỏ. Kiểm độ đầy: lá mới 2 khóa; nút trong 3, 2, 2 con; gốc 3 con. Phép chèn đọc 3 nút và ghi 5 nút (hai lá, hai nút trong, gốc). Nguồn: ghi chú VD 12.12, 12.13 và lời giải phần TÁCH-LÁ; DSC Hình 14.15, tr. 643.
- **Quyết định:** gộp (v41 `s03-11` câu hỏi, `s03-12` lời giải; trạng thái đầu của v41 `s03-09` Adams thành lớp 0); vòng 1 G6, M2-4, M2-17: kiểu hàng trạng thái dưới cây (mục 5 sửa theo), nhãn "sau Adams", "thừa 1". Không tách trang (điều phối 2026-12-22: giữ 64 trang); hàng trạng thái không vừa thì lớp 2 và 3 dùng chung một hàng.
- **Số đếm:** khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-08`. **Mục tiêu:** 2.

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

- **Ghi chú diễn giả:** nút có `la`, `khoa`, `con`, `ke`, đọc bằng `dia.doc_ngau_nhien`; cha là `duong[-2]`; nối lá: `C1.ke = C.ke` rồi `C.ke = C1.id`; lá giữ $\lceil n/2\rceil$ khóa, nút trong $t=\lceil(n+1)/2\rceil$, trần viết `-(-n // 2)`; mỗi lần tách ghi 2 nút, gốc mới ghi 1 nút; khóa trùng: ghép con trỏ bản ghi làm thuộc tính phân biệt (uniquifier); bộ đếm khối của `dem_khoi.py` kiểm chi phí của Mệnh đề 12.18, 12.22. Nguồn: ghi chú §2.4 (đoạn dẫn, các hàm `tach_la`, `chen_vao_cha`, `tach_nut_trong`), §2.3 (khóa ghép).
- **Quyết định:** thêm (kế hoạch `s02-13`); vòng 1 V30: mỗi ô một tên hàm và một ý ≤ 4 từ; hàng "khóa trùng" và chi tiết mã xuống ghi chú diễn giả.
- **Số đếm:** trước khoảng 40 (ước v1; theo cách đếm của công cụ khoảng 50), sau khoảng 30 (trần 40). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-14` — Tính đúng: chèn vào B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (bất biến và cách giữ; chi phí chèn).
- **Mục đích:** phát biểu MĐ 12.17 và cho thấy mỗi thủ tục giữ phần nào của định nghĩa; nêu MĐ 12.22 và thay số Lamport.
- **Việc của sinh viên:** so cột "Chia" với cột "Cho phép" khi $n=4$.
- **Mặt trang:**
  - "**Kết luận:** với $n\ge3$ và $v$ chưa có, phép chèn giữ định nghĩa B+-Tree."
  - "**Bất biến:** mọi nút dưới mức đang xét thỏa định nghĩa; nút đang xét thừa nhiều nhất một khóa hay một con trỏ."
  - bảng `Thủ tục | Chia, $n=4$ | Cho phép, $n=4$ | Giữ`: TÁCH-LÁ | 2, 2 khóa | 2–3 khóa | độ đầy, cùng mức; TÁCH-NÚT-TRONG | 3, 2 con | 2–4 con | độ đầy, cùng mức; CHÈN-VÀO-CHA | $[K_{j-1},K')$, $[K',K_j)$ | | khoảng; TẠO-GỐC-MỚI | 2 con | 2–4 con | lá thêm 1 mức.
  - "Chi phí: đọc $h_i$ nút; ghi 1 nút khi không tách, nhiều nhất $2h_i+1$. Lamport: đọc 3, ghi $2+2+1=5\le7$."
- **Ghi chú diễn giả:** công thức chia: lá $\lceil n/2\rceil$ và $\lceil(n-1)/2\rceil$ khóa, nút trong $\lceil(n+1)/2\rceil$ và $\lceil n/2\rceil$ con; cho phép: lá $\lceil(n-1)/2\rceil$ tới $n-1$ khóa, nút trong $\lceil n/2\rceil$ tới $n$ con. Sau *chèn vào lá* bất biến đúng; mỗi lần tách khôi phục độ đầy ở mức đang xét và đẩy nhiều nhất một con trỏ thừa lên cha; chỉ TẠO-GỐC-MỚI làm mọi lá sâu thêm 1. Chi phí: đường đi đã đọc nằm trong bộ đệm; không tách thì chỉ ghi lá (tốt nhất); mỗi mức tách ghi 2 nút, nút cuối 1. Lamport (VD 12.13): lá tách (2 nút), nút trong tách (2 nút), gốc nhận Gold (1 nút). Nguồn: ghi chú MĐ 12.17, 12.22, VD 12.13.
- **Quyết định:** sửa (v41 `s03-13`); vòng 1 M2-10: cột "Cho phép, $n=4$", dòng Lamport đối chiếu VD 12.13; tốt nhất "ghi 1 nút" theo MĐ 12.22 (ĐG4 đã nhận); công thức chia tổng quát xuống ghi chú diễn giả.
- **Số đếm:** trước khoảng 38, sau khoảng 40 (trần 40). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-17` — Cận chiều cao của B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (độ phức tạp theo $N$, ĐL 12.19); đứng ngay sau `s02-14`, trước chi phí truy vấn (`s02-15`, `s02-16`) vì chi phí dùng cận $h_i\le4$.
- **Mục đích:** phát biểu cận chiều cao; cho ý chứng minh bằng đếm cây ít khóa nhất, thay số $n=4$.
- **Việc của sinh viên:** đọc số khóa tối thiểu 4, 8, 16 trên hình; tính cận với $n=4$, $N=12$.
- **Mặt trang:**
  - "**Định lý.** Giả thiết: bậc $n\ge4$, $N\ge2$ khóa ở các lá. Kết luận:"
  - $$h_i\le\lceil\log_{\lceil n/2\rceil}N\rceil$$
  - $$\begin{aligned}n=4\colon&\ N\ge2\cdot2^{h_i-2}\cdot2=2^{h_i}\quad(h_i=2,3,4\colon\ 4,\ 8,\ 16)\\ n=4,\ N=12\colon&\ \lceil\log_212\rceil=4\ge h_i=3\\ n=100,\ N=10^6\colon&\ 50^3<10^6\le50^4,\ h_i\le4\end{aligned}$$
  - "Bước then chốt, đúng khi $n\ge4$: $2\lceil(n-1)/2\rceil>\lceil n/2\rceil$."
  - "**Trực quan.** Trừ gốc, nút trong chia ít nhất $\lceil n/2\rceil$ nhánh: đó là cơ số của log."
- **Hình:** `bplus-min-trees-slide.svg` (giữ).
- **Ghi chú diễn giả:** ý chứng minh: gốc ít nhất 2 con, nút trong khác ít nhất $\delta=\lceil n/2\rceil$ con, nên có ít nhất $2\delta^{h_i-2}$ lá, mỗi lá ít nhất $\lceil(n-1)/2\rceil$ khóa; $N\ge2\delta^{h_i-2}\lceil(n-1)/2\rceil>\delta^{h_i-1}$. Với $n=4$: gốc 2 con, nút trong 2 con, lá $\lceil3/2\rceil=2$ khóa. Với $n=3$ cận sai: cây 4 lá một khóa có $h_i=3>\lceil\log_24\rceil=2$. Nguồn: ghi chú ĐL 12.19 và chứng minh, VD 12.14.
- **Quyết định:** gộp (v41 `s03-04` định lý, hình của v41 `s03-04b`; trang "Ý tưởng chứng minh" v41 `s03-05` bỏ); vòng 1 G7, M2-1, M2-11: trang lên trước `s02-15` (V4), dòng $2^{h_i}$ thay dòng $\delta$, câu vế $n\ge4$.
- **Số đếm:** trước khoảng 28, sau khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-15` — Chi phí: truy vấn điểm trên B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (tính đúng và chi phí tra cứu, MĐ 12.18(a)(b); bộ nhớ NX 12.20); đứng sau `s02-17` (cận chiều cao), như thứ tự của ghi chú.
- **Mục đích:** đếm $(h_i+1)(t_S+t_T)$ theo thủ tục; thay số Katz và `takes`; nêu bộ nhớ và tác dụng của bộ đệm; nêu giới hạn mở sang mạch 3.
- **Việc của sinh viên:** điền cột `takes`; so 20,5 ms với 36,9 ms và 44 ms.
- **Mặt trang:**
  - "Bộ đệm rỗng: TÌM-LÁ đọc $h_i$ nút, TÌM đọc thêm khối bản ghi."
  - $$\text{Katz},\ h_i=3\colon\ (3+1)(\tB{4}+\tA{0{,}1})=16{,}4\ \text{ms}$$
  - bảng chi phí `Đại lượng | Công thức | takes ($n_r=10\,000$, $n=20$)`:

    | Đại lượng | Công thức | `takes` ($n_r=10\,000$, $n=20$) |
    |---|---|---|
    | khối đọc, mọi trường hợp | $h_i+1$ | $h_i\le\lceil\log_{10}10\,000\rceil=4$: 5 |
    | thời gian | $(h_i+1)(\tB{t_S}+\tA{t_T})$ | 20,5 ms |
    | ba mức trên ở bộ đệm | $2(\tB{t_S}+\tA{t_T})$ | 8,2 ms |
    | bộ nhớ, $h_i=4$ | $\le1+n+n^2$ nút trong | 421 |

  - "**Bất biến:** $v$ có thì thuộc cây con gốc $C$."
  - "**Trực quan.** Mỗi mức một khối."
- **Ghi chú diễn giả:** mọi lá cùng mức (Đ 12.13), nên mọi truy vấn điểm đọc đúng $h_i+1$ khối: tốt nhất bằng xấu nhất. CHỌN-CON giữ bất biến nhờ tính chất khoảng; sau $h_i-1$ lần, $C$ là lá và *tìm trong lá* trả lời đúng (MĐ 12.18(a)). Bộ nhớ: cây cao 4 có gốc, tối đa $n$ nút mức 2 và $n^2$ nút mức 3; $n=20$: $1+20+400=421$; $n=100$: $10\,101$ nút trong, bộ đệm giữ được (Nhận xét 12.20). Giới hạn mở sang mạch 3: B+-Tree vẫn đọc 5 khối, 20,5 ms, hay 8,2 ms khi ba mức trên ở bộ đệm, cho mỗi truy vấn điểm. Nguồn: ghi chú MĐ 12.18, VD 12.15, NX 12.20.
- **Quyết định:** sửa (v41 `s03-07`); vòng 1 G7, G21, M2-8, M2-12, M2-13: bảng chi phí theo đại lượng, thêm $n_r=10\,000$, "mọi trường hợp", bộ nhớ $1+n+n^2$ (NX 12.20), hàng bộ đệm 8,2 ms; trang chuyển ra sau `s02-17` (V4).
- **Số đếm:** trước khoảng 52, sau khoảng 56 (bảng chi phí, trần 60). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

#### `lec12-s02-16` — Chi phí: truy vấn khoảng trên B+-Tree

- **Mạch / bước:** mạch 2, bước 8 (MĐ 12.18(c), NX 12.21).
- **Mục đích:** đếm nút của truy vấn khoảng; phân biệt chỉ mục phân cụm và không phân cụm; nêu mốc $m\le6$ trên `takes`.
- **Việc của sinh viên:** thay $m=4$ của VD 12.11 theo các nhãn a–d của `s02-09`; giải $(4+m)\cdot4{,}1\le44$.
- **Mặt trang:**
  - "Truy vấn khoảng có $m$ khóa khớp đọc nhiều nhất:"
  - $$\underbrace{h_i}_{(1)}+\underbrace{\lfloor m/\lceil(n-1)/2\rceil\rfloor}_{(2)}+\underbrace{1}_{(3)};\qquad[\text{El Said},\text{Kim}]\colon\ \underbrace{3}_{\text{a}}+\underbrace{1}_{\text{c}}+\underbrace{1}_{\text{d}}=5\le3+\lfloor4/2\rfloor+1=6$$ (đơn vị "nút" ở dòng chữ dẫn, NT26)
  - chú giải "(1) gốc tới lá đầu · (2) lá giữa · (3) lá cuối; a, c, d: nhãn của `s02-09`".
  - bảng `Chỉ mục | Tệp | Lấy bản ghi`: phân cụm (clustering index) | xếp theo khóa; $b$ khối khớp | $t_S+b\,t_T$; không phân cụm | thứ tự khác | tới $m(t_S+t_T)$.
  - "Không phân cụm, `takes`: 4 nút tới lá, rồi mỗi bản ghi một lần đọc rời."
  - $$(4+m)\cdot4{,}1\le44\iff m\le6\qquad(m=6\colon41;\ m=7\colon45{,}1\ \text{ms})$$
  - "**Trực quan.** Lá giữa chỉ chứa khóa khớp và đầy từ một nửa."
- **Ghi chú diễn giả:** nhãn a: TÌM-LÁ(El Said) đọc gốc, [Einstein | Gold], lá [Einstein, El Said] (3 nút); b: quét lá, không đọc; c: lá kế [Gold, Katz, Kim] (1 lá giữa); d: lá [Mozart, Singh], dừng (lá cuối). Đếm lá: mọi lá trừ lá đầu và lá cuối chứa ít nhất $\lceil(n-1)/2\rceil$ khóa khớp. Mốc $m\le6$ giả sử chỉ mục không phân cụm, khóa khớp và khóa dừng nằm trên một lá, bộ đệm rỗng (NX 12.21); Tình huống 12.2 cho trường hợp $m=2\,000$. Nguồn: ghi chú MĐ 12.18(c), NX 12.21.
- **Quyết định:** sửa (v41 `s03-08`); vòng 1 M2-9: dòng thay số theo nhãn a–d, câu cho $(4+m)$; câu nối về `s02-01` không thêm (chỉ đường).
- **Số đếm:** trước khoảng 45, sau khoảng 56 (bảng chi phí, trần 60). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2, 5.

#### `lec12-s02-18` — Bài tập: độ đầy của lá khi chèn theo thứ tự

- **Mạch / bước:** mạch 2, bước 10.
- **Mục đích:** bài tập cuối mạch cho TÁCH-LÁ.
- **Mặt trang:** "Các mục chỉ mục được chèn vào một B+-Tree bậc $n$ theo thứ tự khóa tăng dần." "**Câu hỏi (Bài tập 12.2):**" "(a) xác định số khóa của mỗi lá sau khi chèn xong;" "(b) giải thích vì sao."
- **Ghi chú diễn giả:** gợi ý của ghi chú (mỗi khóa mới lớn hơn mọi khóa đã có; xét lá trái sau mỗi lần TÁCH-LÁ); lời giải: mọi lá trừ lá cuối có đúng $\lceil n/2\rceil$ khóa; kiểm với 2, 3, 5, …, 31, $n=4$ (cây của Bài tập 12.9 ở recitation). Nguồn: ghi chú Bài tập 12.2; DSC Practice Exercise 14.7, tr. 680.
- **Quyết định:** thêm (kế hoạch `s02-18`): NT-DSFA-14 bước 10, chỉ đề.
- **Số đếm:** khoảng 30 (đề sách, trần 60). **note-topic-id:** `lec-12-topic-09`. **Mục tiêu:** 2.

### Mạch 3 — Băm tĩnh và băm mở rộng (`#/3`, 12 trang, 26 phút)

Bước 9 của NT-DSFA-14 cho bài toán 1: hai cải tiến của B+-Tree cho truy vấn điểm, mỗi cải tiến một vòng rút gọn (ý tưởng, mã giả, chạy tay, độ phức tạp); băm mở rộng có thêm cài đặt và bất biến vì nó là cải tiến chính của mạch (mục 12, chỗ lệch 2). Băm tĩnh: `s03-01`, `s03-02`. Băm mở rộng: ý tưởng (`s03-03`, `s03-04`), mã giả (`s03-05`), chạy tay (`s03-06`, `s03-07`), cài đặt (`s03-08`), bất biến (`s03-09`), chi phí và giới hạn với truy vấn khoảng (`s03-10`), bài tập (`s03-11`). Ví dụ chính của mạch (NT23): chuỗi chèn Einstein, El Said, Gold, Katz (VD 12.19), chạy ở `s03-06`, `s03-07`.

#### `lec12-s03-00` — 3. Băm tĩnh và băm mở rộng (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3." + "Băm tĩnh và băm mở rộng"; dòng dẫn "Băm đọc một thùng cho truy vấn điểm; băm mở rộng tách thùng đầy thay vì băm lại cả tệp." (20); từ khóa "băm tĩnh · chuỗi tràn · băm mở rộng · độ sâu toàn cục · độ sâu cục bộ".
- **Ghi chú diễn giả:** kế thừa: B+-Tree đọc $h_i+1=5$ khối, 20,5 ms trên `takes`. Việc của mạch: một hàm băm đưa thẳng tới thùng; khi bảng lớn dần, tách thùng thay cho băm lại. Đầu ra cho mạch 4: băm không trả lời truy vấn khoảng (52 ms), và cả hai cấu trúc đều chỉ trả lời một điều kiện.
- **Quyết định:** sửa (v41 `s04-00`): tên mạch giữ; dòng dẫn mới theo vai trò cải tiến.
- **Số đếm:** 20 + 14. **note-topic-id:** `## 3`. **Mục tiêu:** 3.

#### `lec12-s03-01` — Thuật toán: băm tĩnh

- **Mạch / bước:** mạch 3, cải tiến 1 (băm tĩnh): ý tưởng và mã giả.
- **Mục đích:** nêu giới hạn của B+-Tree bằng một số, ý tưởng của băm, định nghĩa và listing.
- **Việc của sinh viên:** chỉ ra dòng listing đọc thêm khối khi có chuỗi tràn.
- **Đối tượng trung tâm:** $n_B$ thùng, hàm $h$, chuỗi tràn.
- **Dữ kiện kế thừa:** $h_i+1=5$ khối (`s02-15`); hàm băm (CTDL, `s01-02`).
- **Sản phẩm; bằng chứng:** chạy listing ở `s03-02`.
- **Mặt trang:**
  - "B+-Tree đọc $h_i+1$ khối cho một khóa. Băm tính thẳng thùng chứa khóa: đọc 1 khối khi không tràn."
  - "**Định nghĩa.** Băm tĩnh (static hashing): $n_B$ thùng (bucket) **cố định**, bản ghi $A=v$ vào thùng $h(v)$; thùng đầy thì nối thùng tràn (overflow bucket) thành chuỗi."
  - `<pre>` một cột (listing như v1, 9 dòng: TRA-BĂM-TĨNH 4 dòng, CHÈN-BĂM-TĨNH 5 dòng):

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

- **Mật độ trang listing:** một cột 9 dòng (≤ 14); thủ tục dài nhất 5 dòng; chữ ngoài `<pre>` khoảng 38 (trần 40).
- **Ghi chú diễn giả:** $h$ tính trong bộ nhớ; tra cứu đọc thùng và $c$ thùng tràn. TRA-BĂM-TĨNH đọc hết chuỗi vì khóa không duy nhất có thể nằm ở nhiều khối của chuỗi; khi $A$ là khóa chính có thể dừng ở bản ghi đầu (mục 14, B1). Số thùng chọn $n_B=(n_r/f_r)(1+d)$ với hệ số dự phòng $d>0$. Nguồn: ghi chú Đ 12.23, TL 12.24; DSC §24.5.
- **Quyết định:** sửa (v41 `s04-01`): vòng rút gọn của cải tiến 1 (NT-DSFA-14); listing thay dòng "Tra cứu, chèn: …"; vòng 1 M3-12: in đậm "cố định" (giới hạn mà băm mở rộng gỡ).
- **Số đếm:** khoảng 38, không đổi (trần 40). **note-topic-id:** `lec-12-topic-10`. **Mục tiêu:** 3.

#### `lec12-s03-02` — Ví dụ: băm tĩnh theo mã giảng viên ▶

- **Mạch / bước:** mạch 3, cải tiến 1: chạy tay và chi phí (MĐ 12.25).
- **Mục đích:** chạy CHÈN-BĂM-TĨNH và TRA-BĂM-TĨNH trên VD 12.16; nêu chi phí $(1+c)(t_S+t_T)$ với tốt nhất, xấu nhất, kỳ vọng; thay số `takes`.
- **Việc của sinh viên:** tính $h$ của một mã; đếm khối của hai lần tra.
- **Đối tượng trung tâm:** tám thùng, thùng 5 có chuỗi tràn.
- **Dữ kiện kế thừa:** mười hai mã (VD 12.1); listing `s03-01`.
- **Sản phẩm; bằng chứng:** $h(15151)=5$; 1 khối và 2 khối; $n_B=480$, kỳ vọng $20{,}8<25$.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "$h$: tổng chữ số mod 8; 8 thùng, mỗi thùng 2 bản ghi."
  - lượt 5: $$\underbrace{(1+c)}_{(1)}\,(\tB{t_S}+\tA{t_T}),\quad1\le1+c\le\Bigl\lceil\frac{n_r}{f_r}\Bigr\rceil;\qquad\texttt{takes}\colon\ \frac{f_r}{1+d}=\frac{10\,000}{480}\approx20{,}8<25$$
  - chú giải: "(1) thùng và $c$ thùng tràn; kỳ vọng $f_r/(1+d)$ bản ghi mỗi thùng"
- **Hình:** chồng lớp `static-hash-run-0..4.svg`; dưới mỗi mã ghi tổng chữ số (nhãn ≤ 5 âm tiết, như "13").
- **Fragment** (5 lượt):
  1. CHÈN-BĂM-TĨNH, *tính h(v)* cho 12 mã theo thứ tự tăng: mã hiện trong thùng của nó, tổng chữ số dưới mã; thùng 4 rỗng;
  2. CHÈN-BĂM-TĨNH, *đi theo chuỗi tràn*: thùng 5 đầy [15151, 33456], thùng tràn [58583, 98345] nối sau; khung viền đậm;
  3. TRA-BĂM-TĨNH(22222): đường tới thùng 2, nhãn "1 khối";
  4. TRA-BĂM-TĨNH(98345): đường tới thùng 5 rồi thùng tràn, nhãn "2 khối";
  5. dòng chi phí: tốt nhất 1 khối, xấu nhất $\lceil n_r/f_r\rceil$ khối (MĐ 12.25(b)), kỳ vọng thay số `takes` (MĐ 12.25(c)).
- **Ghi chú diễn giả:** tổng chữ số: 10101 là 3, 12121 là 7, 15151 là 13, 22222 là 10, 32343 là 15, 33456 là 21, 45565 và 76543 là 25, 58583 và 98345 là 29, 76766 là 32, 83821 là 22. Tổng chữ số rải lệch: thùng 4 rỗng, thùng 5 tràn ($c=1$); đó là khóa lệch của Nhận xét 12.26, khi đó chi phí tiến về $\lceil n_r/f_r\rceil$ khối. MĐ 12.25(a): phép chèn chỉ đặt bản ghi vào chuỗi của $h(v)$, nên tra cứu đúng. `takes`: $n_B=400\cdot1{,}2=480$. Giới hạn mở sang băm mở rộng: số thùng cố định; 100 000 bản ghi, vẫn 480 thùng: $100\,000/480\approx208{,}3$ bản ghi, chuỗi $\lceil208{,}3/25\rceil=9$ khối (mục 14, mục ghi chú 2). Nguồn: ghi chú VD 12.16, MĐ 12.25, VD 12.17, NX 12.26 và đoạn sau nó.
- **Quyết định:** gộp (v41 `s04-02`; VD 12.16 mới của ghi chú): chạy tay ngay sau listing (NT-DSFA-14 bước 6); vòng 1 M3-3: tổng chữ số dưới mỗi mã; ba trường hợp của MĐ 12.25(b), (c) ở dòng hiển thị lượt 5 (không đếm). Không tách `s03-02b` (điều phối 2026-12-22): câu "100 000 bản ghi …" và dòng "Không tràn: 1 khối, 4,1 ms" xuống ghi chú diễn giả để trang dưới trần.
- **Số đếm:** trước khoảng 30 (ước v1 thấp), sau khoảng 24 (trần 30). **note-topic-id:** `lec-12-topic-10`. **Mục tiêu:** 3.

#### `lec12-s03-03` — Ví dụ: băm mở rộng, ba lần chèn đầu

- **Mạch / bước:** mạch 3, cải tiến 2 (băm mở rộng): giới hạn của băm tĩnh và ý tưởng, trên ví dụ.
- **Mục đích:** cho thấy băm lại cả tệp đắt; nêu ý tưởng dùng thêm một bit để chia đôi một thùng.
- **Việc của sinh viên:** đọc bit đầu của Srinivasan, Wu, Mozart trên dải bit và chia thùng.
- **Đối tượng trung tâm:** bảng $g=1$, hai thùng.
- **Dữ kiện kế thừa:** bảng giảng viên; số thùng cố định (`s03-01`, `s03-02`).
- **Sản phẩm; bằng chứng:** trạng thái $g=1$: mục 0 trỏ [Mozart], mục 1 trỏ [Srinivasan, Wu].
- **Mặt trang:**
  - "Băm lại cả tệp: đọc, ghi mọi khối."
  - "Băm mở rộng (extendable hashing): thùng đầy thì thêm một bit để chia đôi."
  - "Khóa băm: `dept_name`; thùng chứa 2 bản ghi."
- **Hình:** `extendable-hash-step1-slide.svg`, sửa: thêm dải bảy khoa với bốn bit đầu (Biology 0010 … Physics 1001), bit đầu tách bằng khoảng trắng (`1 111`); ba bản ghi ghi "Srinivasan (Comp. Sci.)", "Wu (Finance)", "Mozart (Music)"; tên bước bằng chữ xám nhạt dưới mỗi trạng thái ("nhân đôi", "tách"). Dải bit dùng lại trên hình của `s03-04`, `s03-06`, `s03-07`.
- **Ghi chú diễn giả:** băm lại cả tệp với $n_B$ mới đọc và ghi mọi khối, $2\cdot400$ lần truyền trên `takes`. Băm theo khoa, không theo mã như `s03-02`; ba giảng viên Comp. Sci. cùng giá trị băm, điều dùng ở lần chèn Brandt (`s03-07`). Lúc đầu $g=0$, một mục; Mozart gặp thùng đầy, dùng thêm 1 bit: bit đầu 1 sang thùng mới, bit đầu 0 ở lại cùng Mozart. Lần chèn Mozart là một lượt đủ của thủ tục chèn sẽ viết thành listing. Nguồn: ghi chú §3.2 (đoạn dẫn), VD 12.18; DSC Hình 24.9, tr. 1198.
- **Quyết định:** sửa (v41 `s04-03`); vòng 1 M3-4, M3-9: câu khóa băm `dept_name`, dải bit trong hình hiện có, tên bước chữ xám; hình hai nửa và câu chỉ đường không thêm (bác ở vòng 1). Thuật ngữ "băm mở rộng (extendable hashing)" lên mặt trang (v1 ghi trong quyết định nhưng thiếu ở mặt trang). Số $2\cdot400$ xuống ghi chú diễn giả.
- **Số đếm:** trước khoảng 52 (v1 ước 30 là thấp), sau khoảng 28 (trần 30). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-04` — Độ sâu toàn cục và độ sâu cục bộ ▶

- **Mạch / bước:** mạch 3, cải tiến 2: định nghĩa làm rõ ý tưởng; listing TRA-BẢNG và chạy tay một lần tra (NT-DSFA-14 bước 6).
- **Mục đích:** phát biểu Đ 12.27 (phần cấu trúc); listing TRA-BẢNG; tra một khóa.
- **Việc của sinh viên:** đếm số mục trỏ tới mỗi thùng trên hình; lấy tiền tố của Wu.
- **Đối tượng trung tâm:** bảng $2^{\tC{g}}$ mục, thùng có $\tD{g_j}$.
- **Mặt trang:**
  - "**Định nghĩa.** Bảng địa chỉ thùng (bucket address table): $2^{\tC{g}}$ mục; $\tC{g}$ là độ sâu toàn cục (global depth), $\tD{g_j}$ là độ sâu cục bộ (local depth) của thùng $j$."
  - `<pre>`:

```
TRA-BẢNG(v)                 ▷ h(v) dài 32 bit
  π ← g bit đầu của h(v)    ▷ lấy tiền tố
  trả thùng của mục π
```

- **Hình:** `extendable-hash-depths-slide.svg`, sửa: chú thích "sau nhân đôi, khi chèn Einstein" dưới hình (trạng thái $g=2$ của VD 12.19, không phải trạng thái cuối của VD 12.18, vì chỉ trạng thái này có $g_j<g$); dưới mỗi thùng ghi số mục trỏ tới nó ("2 mục" dưới [Mozart] và [Srinivasan, Wu]); dải bit của `s03-03`.
- **Fragment** (1 lượt): TRA-BẢNG(Wu): dải bit tô "10" của Finance 1010, mục 10 viền đậm, đường tới [Srinivasan, Wu], nhãn "π = 10".
- **Ghi chú diễn giả:** độ sâu cục bộ là số bit đầu chung của các mục trỏ tới thùng. Bảng nằm trong bộ nhớ, nên TRA-BẢNG không đọc khối; $g=0$ thì bảng có một mục, chỉ số 0. Trạng thái cuối của VD 12.18 ($g=1$, hai thùng $g_j=1$, mỗi thùng một mục) cũng thỏa định nghĩa. Ba điều kiện (I1)–(I3) phát biểu ở `s03-09`, nơi chúng là bất biến của phép chèn. Nguồn: ghi chú Đ 12.27, TL 12.28, VD 12.18, 12.19.
- **Quyết định:** sửa (v41 `s04-04`); vòng 1 M3-1, K22: số mục dưới thùng, "32 bit" (chú thích trong `<pre>`), chú thích trạng thái của hình, fragment TRA-BẢNG (trang thành ▶, `data-handrun`). Dòng "Trực quan." về $g_j<g$ và $g_j=g$ đặt ở `s03-05`, cạnh nhánh `nếu gⱼ = g` của listing: định nghĩa đã đếm khoảng 30, trần 30 của trang có hình.
- **Số đếm:** trước khoảng 30, sau khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-05` — Thuật toán: chèn vào bảng băm mở rộng

- **Mạch / bước:** mạch 3, cải tiến 2: mã giả.
- **Mục đích:** listing đủ bước của CHÈN-MỞ-RỘNG và hai thủ tục con; lý do vòng lặp dừng.
- **Việc của sinh viên:** chỉ ra khi nào bảng nhân đôi và khi nào chỉ tách thùng.
- **Mặt trang:**
  - "**Đầu vào:** cấu trúc băm mở rộng, bản ghi khóa $v$. **Đầu ra:** cấu trúc chứa thêm bản ghi."
  - hai cột `<pre>` (listing như v1: CHÈN-MỞ-RỘNG 11 dòng | NHÂN-ĐÔI-BẢNG 4 dòng và TÁCH-THÙNG 7 dòng):

```
CHÈN-MỞ-RỘNG(bản ghi, v)
  lặp:
    j ← TRA-BẢNG(v); đọc thùng j
    nếu j có < fᵣ bản ghi:        ▷ chèn khi còn chỗ
      chèn vào j; ghi j; dừng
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

  - dưới hai cột: "**Dừng:** mỗi lần *thử lại*, $\tD{g_j}$ của thùng chứa $v$ tăng 1, tới 32 thì luật dừng chạy."
  - "**Trực quan.** $\tD{g_j}<\tC{g}$: nhiều mục trỏ tới thùng, tách ngay; $\tD{g_j}=\tC{g}$: một mục, nhân đôi trước."
- **Mật độ trang listing:** cột trái 11, cột phải 11 dòng (≤ 14); thủ tục dài nhất CHÈN-MỞ-RỘNG 11 dòng (≤ 20); chữ ngoài `<pre>` khoảng 38 (trần 40). Không cần thêm thủ tục con: hai thủ tục con đã mang tên của ghi chú.
- **Ghi chú diễn giả:** luật dừng tránh lặp vô hạn khi mọi bản ghi cùng giá trị băm: tách theo bit nào cũng không chia được chúng. Sau TÁCH-THÙNG, thùng nhận tiền tố của $v$ có độ sâu $\beta=g_j+1$; giá trị băm dài 32 bit, nên sau nhiều nhất 32 lần, $g_j=32$ và luật dừng chạy. $g_j<g$ nghĩa là $2^{g-g_j}\ge2$ mục trỏ tới thùng, nên chia được các mục mà không đổi $g$. Nhân đôi chỉ chép con trỏ, không đọc ghi khối. Nguồn: ghi chú TL 12.28 (phần "Dừng"), Đ 12.27.
- **Quyết định:** sửa (v41 `s04-05`): bỏ lưu đồ và bốn dòng mô tả; listing đủ bước (NT-DSFA-14 bước 6); vòng 1 M3-2, K2: dòng "Dừng:" theo TL 12.28, hai cột ≤ 14 dòng; "Trực quan." của M3-1 đặt ở đây (lý do ở `s03-04`).
- **Số đếm:** trước khoảng 16, sau khoảng 38 (chữ ngoài `<pre>`, trần 40). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-06` — Ví dụ: chèn Einstein, El Said, Gold ▶

- **Mạch / bước:** mạch 3, cải tiến 2: chạy tay ngay sau listing.
- **Mục đích:** chạy hai lần nhân đôi, hai lần tách và một lần chèn thẳng.
- **Việc của sinh viên:** trước mỗi lượt, nói thủ tục kế được gọi và $\tC{g}$, $\tD{g_j}$.
- **Đối tượng trung tâm:** bảng địa chỉ qua $g=1,2,3$.
- **Dữ kiện kế thừa:** trạng thái cuối `s03-03`; listing `s03-05`.
- **Sản phẩm; bằng chứng:** trạng thái sau Gold: $g=3$; mục 100 trỏ [Einstein, Gold], 101 trỏ [Wu], 110 và 111 trỏ [Srinivasan, El Said], 000–011 trỏ [Mozart].
- **Mặt trang (khi hiện hết):** hai cột: trái là chữ, phải là hình.
  - hiện sẵn, cột trái: "Từ $\tC{g}=1$: mục 0 trỏ tới [Mozart], mục 1 trỏ tới [Srinivasan, Wu]."
  - "Chèn Einstein (Physics), El Said (History), Gold (Physics)."
  - phần còn lại trên hình; $\tC{g}$ và $\tD{g_j}$ trên hình dùng màu `term-c`, `term-d` kèm chữ "g", "g_j" (NT32).
- **Hình:** chồng lớp `extendable-run-a-0..6.svg`; mỗi lớp một hàng trạng thái có nhãn thủ tục ≤ 5 âm tiết; thùng đang xét viền đậm kèm nhãn "đầy" (không dùng viền đỏ); bit đang xét đóng khung trên dải bit.
- **Fragment** (6 lượt):
  1. Einstein, TRA-BẢNG: mục 1, thùng đầy, $g_j=g=1$; *kiểm luật dừng*: khác giá trị băm, không dừng; thùng viền đậm, nhãn "đầy";
  2. NHÂN-ĐÔI-BẢNG: $g=2$; mục 00, 01 trỏ [Mozart]; mục 10, 11 trỏ [Srinivasan, Wu];
  3. TÁCH-THÙNG theo bit 2: mục 10 trỏ [Wu], mục 11 trỏ [Srinivasan], $g_j=2$; *thử lại*: [Wu, Einstein];
  4. El Said, TRA-BẢNG 11, *chèn khi còn chỗ*: [Srinivasan, El Said];
  5. Gold, TRA-BẢNG 10: [Wu, Einstein] đầy, $g_j=g=2$; NHÂN-ĐÔI-BẢNG: $g=3$;
  6. TÁCH-THÙNG theo bit 3: mục 100 trỏ [Einstein], 101 trỏ [Wu]; *thử lại*: [Einstein, Gold].
- **Ghi chú diễn giả:** bốn bit đầu: Physics 1001, History 1100, Finance 1010. Sau lượt 5, mục 000–011 trỏ [Mozart] ($g_j=1$, $2^{3-1}=4$ mục), mục 110, 111 trỏ [Srinivasan, El Said] ($g_j=2$, 2 mục): số mục đúng $2^{g-g_j}$. Nguồn: ghi chú VD 12.19 và lời giải bước Gold; DSC tr. 1199–1201, Hình 24.11–24.14.
- **Quyết định:** sửa (v41 `s04-06`): chạy tay theo tên thủ tục; vòng 1 M3-7, K14, K18: hai cột, `\tC`, `\tD`, viền đậm thay viền đỏ, câu "mục 0 trỏ tới [Mozart]" thay mũi tên; câu hỏi Gold không thêm (câu hỏi của mạch ở `s03-07`).
- **Số đếm:** trước khoảng 18, sau khoảng 20 (trần 30). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-07` — Ví dụ: chèn Katz và Brandt ▶

- **Mạch / bước:** mạch 3, cải tiến 2: chạy tay tiếp; câu hỏi của mạch (NT33).
- **Mục đích:** phân biệt tách không nhân đôi ($g_j<g$) với luật dừng (cùng giá trị băm).
- **Việc của sinh viên:** chọn phương án cho Katz; nói vì sao Brandt vào thùng tràn.
- **Đối tượng trung tâm:** thùng của mục 110, 111 khi $g=3$.
- **Dữ kiện kế thừa:** trạng thái sau Gold (`s03-06`).
- **Sản phẩm; bằng chứng:** chọn "tách thùng"; giải thích $g_j=2<3$.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "Chèn Katz (Comp. Sci., 1111)."
  - hiện sẵn: "**Câu hỏi:** CHÈN-MỞ-RỘNG làm gì?" bốn phương án một hàng: "nhân đôi bảng · tách thùng · nối thùng tràn · chèn thẳng".
  - lượt 3: "**Lời giải:** tách thùng, vì $\tD{g_j}=2<\tC{g}=3$."
  - lượt 4: "Đã chèn: Califieri, Singh, Crick. Chèn Brandt (Comp. Sci.)."
- **Hình:** chồng lớp `extendable-run-b-0..4.svg`; dải bit của `s03-03`.
- **Fragment** (4 lượt):
  1. TRA-BẢNG(1111): mục 111 trỏ [Srinivasan, El Said], đầy, $g_j=2<3$; đường tô;
  2. TÁCH-THÙNG theo bit 3: mục 110 trỏ [El Said], 111 trỏ [Srinivasan], $g_j=3$;
  3. *thử lại*: [Srinivasan, Katz]; dòng "Lời giải:";
  4. dòng "Đã chèn …"; ba bản ghi hiện trong thùng của chúng; Brandt: TRA-BẢNG 111, thùng đầy, *kiểm luật dừng*: nhãn "cùng giá trị băm" trên ba bản ghi Comp. Sci.; thùng tràn [Brandt] nối dưới 111; nhãn trạng thái "8 mục, 5 thùng".
- **Ghi chú diễn giả:** hiểu nhầm của phương án sai: "nhân đôi bảng" coi mọi thùng đầy đều làm bảng nhân đôi; "nối thùng tràn" nghĩ Srinivasan cùng khoa nên Katz vào chuỗi tràn, nhưng El Said khác giá trị băm nên thùng còn chia được; "chèn thẳng" quên thùng đầy. Califieri (History 1100) vào [El Said], Singh (Finance 1010) vào [Wu], Crick (Biology 0010) vào [Mozart], đều còn chỗ. Kim (0100) chèn sau Brandt: tới [Mozart, Crick] đầy với $g_j=1<3$, TÁCH-THÙNG theo bit 2 giữ Mozart, Crick ở 000, 001, thùng mới của 010, 011 nhận Kim. Trạng thái cuối: tám mục, sáu thùng, một thùng tràn. Nguồn: ghi chú VD 12.19 và đoạn "Năm bản ghi còn lại"; DSC tr. 1201–1202, Hình 24.15–24.16.
- **Quyết định:** gộp (v41 `s04-07`, `s04-08`, `s04-08b`): câu hỏi là một bước của ví dụ (NT33, E9); vòng 1 M3-8, K20: dòng "Đã chèn: Califieri, Singh, Crick", nhãn "cùng giá trị băm". Nhãn số thùng ghi "8 mục, 5 thùng", đúng lúc chèn Brandt; "8 mục, 6 thùng" của triage là trạng thái sau Kim (ghi chú diễn giả). Phương án và lời giải rút ngắn để trang dưới trần.
- **Số đếm:** trước khoảng 38 (v1 ước 30 là thấp), sau khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-11`. **Mục tiêu:** 3.

#### `lec12-s03-08` — Cài đặt băm mở rộng

- **Mạch / bước:** mạch 3, cải tiến 2: cài đặt.
- **Mục đích:** nêu các điểm cần lưu ý khi viết `bam_mo_rong.py`; mã ở ghi chú (khối thu gọn) và gói thực hành.
- **Việc của sinh viên:** ghép mỗi điểm với một dòng listing `s03-05`.
- **Mặt trang:** bảng `Điểm | Hàm` (mỗi ô một tên hàm và một ý ≤ 4 từ):

  | Điểm | Hàm |
  |---|---|
  | tiền tố | `tra_bang`: $g$ bit đầu |
  | nhân đôi | `nhan_doi_bang`: chỉ chép con trỏ |
  | tách | `tach_thung`: nửa sau sang $z$ |
  | chuỗi tràn | `tach_thung`: đi theo bản ghi |
  | luật dừng | `noi_thung_tran`: nối khối cuối |

- **Ghi chú diễn giả:** thùng là từ điển `ban_ghi`, `tran`, `g_j`; tiền tố là $g$ ký tự đầu của $h(v)$ viết thành chuỗi `so_bit` bit, $g=0$ cho mục 0; nhân đôi: mục $i$ thành $2i$, $2i+1$; các mục trỏ tới $j$ bắt đầu ở `dau = bang.index(j)`, có `so_muc` $=2^{g-g_j}$ mục; bit $\beta$ là `chuoi[beta - 1]`, vì chuỗi đánh chỉ số từ 0; `tach_thung` chuyển chuỗi tràn cùng bản ghi (`Z["tran"], B["tran"] = B["tran"], None` khi các bản ghi sang $z$) và ghi 2 thùng; vòng *thử lại* nằm trong `chen_mo_rong`; `noi_thung_tran` đặt bản ghi vào khối cuối của chuỗi, nối khối mới chỉ khi khối đó đầy; không có luật dừng, ba bản ghi Comp. Sci. làm vòng lặp tách mãi. Nguồn: ghi chú §3.3 (đoạn dẫn, các hàm `tra_bang`, `nhan_doi_bang`, `tach_thung`); gói thực hành `bam_mo_rong.py`.
- **Quyết định:** thêm (kế hoạch `s03-08`); vòng 1 M3-10, K5, V30: mỗi ô một tên hàm và một ý; hàng "chuỗi tràn" theo `tach_thung`; chi tiết chỉ số xuống ghi chú diễn giả.
- **Số đếm:** trước khoảng 50, sau khoảng 30 (trần 40). **note-topic-id:** `lec-12-topic-12`. **Mục tiêu:** 3.

#### `lec12-s03-09` — Tính đúng: băm mở rộng

- **Mạch / bước:** mạch 3, cải tiến 2: bất biến và cách giữ (MĐ 12.29).
- **Mục đích:** phát biểu (I1)–(I3) như bất biến; cho thấy mỗi thủ tục giữ chúng, theo chứng minh MĐ 12.29.
- **Việc của sinh viên:** đọc từng ô; kiểm (I2) trên [Mozart] qua ba giá trị của $g$.
- **Đối tượng trung tâm:** bảng `Bất biến | chèn | NHÂN-ĐÔI-BẢNG | TÁCH-THÙNG` (loại bảng so sánh của NT17, trần 60).
- **Mặt trang:**
  - "**Nhắc lại:** $\tC{g}$ bit đầu chọn mục; thùng $j$ có $\tD{g_j}$ bit chung."
  - bảng:

    | Bất biến | chèn, luật dừng | NHÂN-ĐÔI-BẢNG | TÁCH-THÙNG |
    |---|---|---|---|
    | (I1) $\tD{g_j}\le\tC{g}$ | giữ | $g$ tăng | $\beta\le g$ |
    | (I2) $2^{\tC{g}-\tD{g_j}}$ mục liên tiếp | giữ | mỗi mục thành hai | hai nửa, $2^{g-\beta}$ mục |
    | (I3) bản ghi mang tiền tố | đúng tiền tố | không dời | chia theo bit $\beta$ |

  - $$[\text{Mozart}],\ \tD{g_j}=1\colon\quad2^{1-1}=1,\quad2^{2-1}=2,\quad2^{3-1}=4$$ (số mục khi $g=1,2,3$; chữ "mục" ở chú giải, NT26)
  - "**Trực quan.** Bit sau tiền tố không đổi thùng."
- **Hình:** không; bảng thay hình `extendable-hash-proof-slide.svg` (NT30: bảng mang đúng nội dung của hai ô hình, cho cả ba thủ tục).
- **Ghi chú diễn giả (ý chứng minh theo thủ tục, MĐ 12.29):** khởi tạo $g=g_j=0$, một mục; *chèn khi còn chỗ*: mục $\pi$ trỏ tới $j$, nên $h(v)$ mang tiền tố của $j$; luật dừng chỉ thêm bản ghi cùng giá trị băm; NHÂN-ĐÔI-BẢNG: mỗi mục thành hai mục liền nhau, $g$ tăng, $g_k$ giữ nguyên, không bản ghi nào di chuyển; TÁCH-THÙNG chạy khi $g_j<g$, nên có ít nhất 2 mục; nửa đầu bit $\beta$ bằng 0 giữ $j$, nửa sau sang $z$; bản ghi theo bit $\beta$; chuỗi tràn có cùng giá trị băm nên đi một phía. Kết luận: tra cứu đúng. Phản ví dụ (câu hỏi tự kiểm tra 1 của §3.3): bỏ NHÂN-ĐÔI-BẢNG, chèn Einstein khi $g_j=g=1$: TÁCH-THÙNG theo bit 2 chuyển mục 1 sang thùng mới cùng Srinivasan, thùng cũ giữ Wu mà không mục nào trỏ tới; $g_j=2>g$, nên (I1), (I2) hỏng, và Wu không còn tra được. Phi ví dụ của ghi chú: [Srinivasan] ở mục 0, [Mozart, Wu] ở mục 1 chỉ hỏng (I3), tra Mozart báo không có. Nguồn: ghi chú Đ 12.27, MĐ 12.29 và chứng minh, §3.3.
- **Quyết định:** gộp (v41 `s04-04b`, `s04-09`): bất biến sau cài đặt (NT-DSFA-14 bước 8); vòng 1 M3-5, G19, K16: bảng thủ tục × bất biến theo chứng minh, "Nhắc lại: $g$, $g_j$"; phản ví dụ Wu ở ghi chú diễn giả (không còn chỗ); hình chứng minh bỏ (mục 5).
- **Số đếm:** trước khoảng 30, sau khoảng 56 (bảng so sánh, trần 60). **note-topic-id:** `lec-12-topic-12`. **Mục tiêu:** 3.

#### `lec12-s03-10` — Chi phí: băm mở rộng và truy vấn khoảng

- **Mạch / bước:** mạch 3, cải tiến 2: độ phức tạp (MĐ 12.30); giới hạn của cả hai cách băm (NX 12.31), đầu ra cho mạch 4.
- **Mục đích:** đếm I/O theo thủ tục, tốt nhất và xấu nhất của phép chèn; cho thấy băm không có thùng kế theo thứ tự khóa.
- **Việc của sinh viên:** tính $4+480\cdot0{,}1$ và so với 44 ms.
- **Mặt trang:**
  - "**Mô hình:** bảng $2^{\tC{g}}$ mục trong bộ nhớ; không chuỗi tràn."
  - bảng chi phí `Bước | Khối | Bộ nhớ`: tra cứu | 1 đọc | —; chèn không tách | 1 đọc, 1 ghi | —; mỗi TÁCH-THÙNG | 2 ghi | $\le f_r$ bản ghi; mỗi NHÂN-ĐÔI-BẢNG | 0 | $2^{g+1}$ mục.
  - "Ba mã 10101, 12121, 15151 cùng thuộc $[10\,000,20\,000]$ nhưng ở thùng 3, 7, 5."
  - "Không có thùng kế theo thứ tự khóa, nên đọc cả 480 thùng: $\tB{4}+480\cdot\tA{0{,}1}=52>44$ ms."
- **Ghi chú diễn giả:** tốt nhất: chèn không tách, 1 đọc, 1 ghi; mỗi lần tách băm lại tối đa $f_r$ bản ghi; trường hợp xấu: chuỗi tràn của luật dừng, khi nhiều bản ghi cùng giá trị băm, đọc $1+c$ khối như băm tĩnh. Ba mã có tổng chữ số 3, 7, 13. Băm nhanh hơn B+-Tree cho truy vấn điểm ($4{,}1$ so với $20{,}5$ ms, hay $8{,}2$ ms có bộ đệm), nhưng chỉ cho một điều kiện $A=v$; truy vấn khoảng dùng B+-Tree, đi dọc chuỗi lá; mạch 4 xét nhiều điều kiện. Phần lớn hệ cơ sở dữ liệu không dùng chỉ mục băm trên đĩa vì truy vấn khoảng (`s01-10`). Nguồn: ghi chú MĐ 12.30, NX 12.31; DSC §24.5, tr. 1203.
- **Quyết định:** thêm (kế hoạch `s03-10`); vòng 1 M3-6: chi phí chèn theo MĐ 12.30, $2^g$ mục ở "Mô hình:", hai ví dụ truy vấn khoảng thành hai câu; số chèn Music và hệ thật không thêm (bác ở vòng 1). "Kết luận:" xuống ghi chú diễn giả để giữ trần.
- **Số đếm:** trước khoảng 48, sau khoảng 58 (bảng chi phí, trần 60). **note-topic-id:** `lec-12-topic-12`, `-13`. **Mục tiêu:** 3, 5.

#### `lec12-s03-11` — Bài tập: bảng băm tĩnh trên nhiều dải khối và luật nhân đôi

- **Mạch / bước:** mạch 3, bước 10.
- **Mặt trang:**
  - "Mỗi lần chỉ cấp được $C$ khối liên tiếp, trong khi bảng băm tĩnh lớn hơn $C$ khối nhiều lần." "**Câu hỏi (Bài tập 12.3):**" "(a) đề xuất cách cài đặt bảng băm;" "(b) giải thích vì sao truy cập một thùng vẫn hiệu quả."
  - "**Câu hỏi:** bỏ lời gọi NHÂN-ĐÔI-BẢNG rồi chạy lần chèn Einstein của ví dụ; điều kiện nào hỏng, bản ghi nào không còn tra được?"
- **Ghi chú diễn giả:** Bài tập 12.3, gợi ý của ghi chú: tính khối chứa thùng $j$ từ $j$ và $C$; xét cần lưu thêm gì. Lời giải: $\lceil n_B/C\rceil$ dải và một bảng dải gồm địa chỉ khối đầu, giữ trong bộ nhớ; thùng $j$ ở khối $a_{\lfloor j/C\rfloor}+(j\bmod C)$, vẫn đọc 1 khối; với $n_B=480$, $C=100$: 5 dải, thùng 237 ở khối $a_2+37$. Câu thứ hai là câu hỏi tự kiểm tra 1 của §3.3: TÁCH-THÙNG chạy khi $g_j=g=1$; theo `tach_thung`, nửa sau bắt đầu ở `dau + so_muc // 2` = mục 1, nên mục 1 trỏ sang thùng mới cùng Srinivasan, thùng cũ giữ Wu mà không mục nào trỏ tới: (I1), (I2) hỏng và Wu không còn tra được; lời giải đủ ở ghi chú. Nguồn: ghi chú Bài tập 12.3, §3.3; DSC Exercise 24.15, tr. 1206.
- **Quyết định:** thêm (kế hoạch `s03-11`): NT-DSFA-14 bước 10, chỉ đề; vòng 1 M3-13, G17: thêm một câu băm mở rộng từ câu hỏi tự kiểm tra của §3.3 (câu Wu, vì dùng trạng thái có trên mặt trang `s03-06`; câu Music cần trạng thái sau Kim, chỉ có ở ghi chú diễn giả).
- **Số đếm:** trước khoảng 32, sau khoảng 50 (đề sách, trần 60). **note-topic-id:** `lec-12-topic-10`, `-12`. **Mục tiêu:** 3.

### Mạch 4 — Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp (`#/4`, 7 trang, 14 phút)

Trình tự NT-DSFA-14 của bài toán 2 (bài toán, ví dụ, ứng dụng ở `s01-09`, `s01-10`): tính chất (`s04-01`), ý tưởng và mã giả TRỘN (`s04-02`), chạy tay (`s04-03`), cài đặt (`s04-04`), bất biến và chi phí (`s04-05`), bài tập (`s04-06`). Ví dụ chính (NT23): VD 12.20.

#### `lec12-s04-00` — 4. Chọn bản ghi theo nhiều điều kiện và trộn danh sách đã xếp (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4." + tên mạch; dòng dẫn "Mỗi điều kiện cho một danh sách định danh đã xếp; phép trộn tính giao, hợp, hiệu của hai danh sách trong một lượt." (25); từ khóa "tập định danh · trộn hai con trỏ · giao, hợp, hiệu · bất biến".
- **Ghi chú diễn giả:** kế thừa: B+-Tree và băm trả lời một điều kiện; bài toán 2 và VD 12.5 (`s01-09`). Việc của mạch: rút năm tính chất của phép chọn nhiều điều kiện, viết TRỘN, chứng minh bằng bất biến hai con trỏ. Đầu ra cho mạch 5: hai điều kiện mỗi điều kiện khớp 5 000 bản ghi cần tới 10 000 phép so sánh.
- **Quyết định:** thêm (kế hoạch `s04-00`); vòng 1 M4-1: "hiệu" thay "trừ", thống nhất với `s04-01` … `s04-03`; vai trò trong hệ thật không thêm (đã ở `s01-10`).
- **Số đếm:** 25 + 13. **note-topic-id:** `## 4`. **Mục tiêu:** 4.

#### `lec12-s04-01` — Năm tính chất của phép chọn nhiều điều kiện

- **Mạch / bước:** mạch 4, bước 4.
- **Mục đích:** nêu năm tính chất, mỗi tính chất kèm một số trên bảng giảng viên.
- **Việc của sinh viên:** đọc mỗi hàng; nói tính chất nào làm TRỘN đúng (xếp được) và tính chất nào cần tập mọi định danh còn tồn tại (phủ định).
- **Đối tượng trung tâm:** bảng năm hàng (trang chữ có bảng, trần 40; không thuộc loại bảng trần 60).
- **Dữ kiện kế thừa:** bảng giảng viên, bốn khối; bài toán 2 (`s01-09`).
- **Sản phẩm; bằng chứng:** sinh viên xếp $[2,11,4]$ và chỉ ra khối 4.
- **Mặt trang:**
  - "**Nhắc lại:** Comp. Sci. cho $[1,7,11]$; B+-Tree theo lương từ 90 000 cho $[2,11,4]$."
  - bảng `Tính chất | Trên bảng giảng viên` (mỗi ô ≤ 6 từ):

    | Tính chất | Trên bảng giảng viên |
    |---|---|
    | xếp được theo định danh | $[2,11,4]$ thành $[2,4,11]$ |
    | hội khớp ít | giao trước: chỉ đọc khối 4 |
    | định danh liên tiếp 1–12 | Finance: `010000001000` |
    | số giá trị ít, hay rất nhiều | 7 khoa; từ khóa: rất nhiều |
    | phủ định | $A$ và không $B$: $L_A\setminus L_B$ |

- **Ghi chú diễn giả:** B+-Tree trên khóa ghép ($A$, con trỏ bản ghi) trả con trỏ khớp điều kiện bằng theo thứ tự tăng; điều kiện khoảng trả theo thứ tự lương (90 000, 92 000, 95 000), nên tập $[2,11,4]$ phải xếp lại. Hội chỉ khớp Brandt: theo Comp. Sci. rồi lọc thì đọc khối 1, 3, 4; giao trước thì chỉ đọc khối 4 (VD 12.2). Ba tính chất sau dẫn tới cấu trúc của mạch 5: định danh liên tiếp cho phép viết mỗi tập thành một dãy bit; ít giá trị thì mỗi giá trị một dãy bit, rất nhiều giá trị (từ khóa) thì mỗi giá trị một danh sách; phủ định cần tập mọi định danh còn tồn tại (không Comp. Sci.: 9 bản ghi; xóa bản ghi 4: 8). Nguồn: ghi chú §4.1; DSC §15.3.3, tr. 700.
- **Quyết định:** thêm (kế hoạch `s04-01`); vòng 1 M4-2 … M4-5, K4: "Nhắc lại:" kèm nguồn hai danh sách; hàng 2 "giao trước: chỉ đọc khối 4" (vế "khối 1, 3, 4" ở ghi chú diễn giả để ô ≤ 6 từ); hàng 5 "$L_A\setminus L_B$"; cột "Dùng cho" bỏ, vì nó đặt "bitmap", "chỉ mục đảo" trước định nghĩa ở mạch 5; ghép tính chất với cấu trúc ở ghi chú diễn giả.
- **Số đếm:** trước khoảng 58, sau khoảng 40 (trần 40). **note-topic-id:** `lec-12-topic-14`. **Mục tiêu:** 4.

#### `lec12-s04-02` — Thuật toán: trộn hai danh sách đã xếp

- **Mạch / bước:** mạch 4, bước 5–6.
- **Mục đích:** nêu ý tưởng hai con trỏ; listing TRỘN đủ ba phép toán; bảng nhánh nào xuất với phép nào.
- **Việc của sinh viên:** đọc bảng ✓ rồi chỉ dòng xuất tương ứng trong listing.
- **Mặt trang:**
  - "So hai phần tử đang chỉ, xuất theo phép toán, tiến con trỏ nhỏ hơn hay cả hai."
  - "**Đầu vào:** $L_1$, $L_2$ tăng nghiêm ngặt (không trùng); $\odot\in\{\cap,\cup,\setminus\}$. **Đầu ra:** $L_1\odot L_2$."
  - cột trái `<pre>` (14 dòng; bỏ chú thích `▷ ⊙ ∈ {∩, ∪, ∖}` ở dòng đầu, vì Đầu vào đã nêu):

```
TRỘN(L₁, L₂, ⊙)
  i ← 1; j ← 1
  trong khi i ≤ |L₁| và j ≤ |L₂|:
    nếu L₁[i] = L₂[j]:               ▷ bằng nhau
      nếu ⊙ ≠ ∖: xuất L₁[i]
      i ← i + 1; j ← j + 1
    ngược lại nếu L₁[i] < L₂[j]:     ▷ L₁[i] nhỏ hơn
      nếu ⊙ ≠ ∩: xuất L₁[i]
      i ← i + 1
    ngược lại:                       ▷ L₂[j] nhỏ hơn
      nếu ⊙ = ∪: xuất L₂[j]
      j ← j + 1
  nếu ⊙ ≠ ∩: xuất L₁[i..]            ▷ xử lý phần còn lại
  nếu ⊙ = ∪: xuất L₂[j..]
```

  - cột phải, bảng ✓ (ô chỉ có ký hiệu): hàng $L_1[i]=L_2[j]$, $L_1[i]<L_2[j]$, $L_1[i]>L_2[j]$; cột $\cap$, $\cup$, $\setminus$; ✓ ở (=, ∩), (=, ∪), (<, ∪), (<, ∖), (>, ∪).
- **Mật độ trang listing:** một cột 14 dòng (≤ 14), thủ tục 14 dòng (≤ 20); chữ ngoài `<pre>` khoảng 40 gồm bảng ✓ (trần 40).
- **Ghi chú diễn giả:** tăng nghiêm ngặt nghĩa là tăng và không có hai phần tử bằng nhau. Mỗi lần lặp tăng ít nhất một con trỏ, nên vòng lặp dừng; phép $\cup$ xuất phần còn lại của cả hai danh sách, phép $\setminus$ chỉ của $L_1$. Nguồn: ghi chú TL 12.32.
- **Quyết định:** sửa (v41 `s05-07`): listing đủ bước, ba phép toán; vòng 1 M4-7: bảng ✓ 3 × 3, bỏ chú thích ⊙, giải nghĩa "tăng nghiêm ngặt"; câu ý tưởng rút gọn để chữ ngoài `<pre>` không quá 40. Hình Venn không thêm (trang listing).
- **Số đếm:** trước khoảng 34, sau khoảng 40 (trần 40). **note-topic-id:** `lec-12-topic-15`. **Mục tiêu:** 4.

#### `lec12-s04-03` — Ví dụ: trộn Comp. Sci. và lương từ 90 000 ▶

- **Mạch / bước:** mạch 4, bước 6 (chạy tay ngay sau listing); ví dụ chính của mạch (NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy TRỘN với $\cap$, $\cup$, $\setminus$ trên cùng một dãy phép so; đếm phép so; cho thấy *xử lý phần còn lại* khi một danh sách còn phần tử.
- **Việc của sinh viên:** dự đoán $L_1\setminus L_2$; trước mỗi lượt, nói nhánh được chọn.
- **Đối tượng trung tâm:** hai danh sách với hai con trỏ và ba dải kết quả.
- **Dữ kiện kế thừa:** hai danh sách của `s04-01`; listing và bảng ✓ `s04-02`.
- **Sản phẩm; bằng chứng:** $\setminus=\{1,7\}$, $\cap=\{11\}$, $\cup=[1,2,4,7,11]$; 5 phép so.
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "$L_1=[1,7,11]$, $L_2=[2,4,11]$."
  - hiện sẵn: "**Câu hỏi:** TRỘN($L_1$, $L_2$, $\setminus$) xuất gì?" bốn phương án: "$\{1,7\}$ · $\{2,4\}$ · $\{1,2,4,7\}$ · $\{11\}$".
  - lượt 6: "**Lời giải:** $\{1,7\}$; 5 phép so."
  - lượt 7: "Phần còn lại: $\{2,9\}\cup\{9,12\}$ xuất 12 sau khi $L_1$ hết."
- **Hình:** chồng lớp `merge-run-0..7.svg` (mới, bố cục của `posting-merge-slide.svg`). Lớp 0: hai hàng ô $L_1$ (nhãn "Comp. Sci.") và $L_2$ (nhãn "lương ≥ 90 000"), hai mũi tên $i$, $j$ ở ô đầu; ba dải kết quả rỗng có nhãn $\cap$, $\cup$, $\setminus$. Mỗi lớp: mũi tên tiến, nhãn phép so ("1 < 2"), ô vừa vượt qua tô nền xám (phần đã vượt qua của bất biến, dùng lại ở `s04-05`), số xuất hiện ở dải của phép toán tương ứng. Lớp 7: hai hàng nhỏ $[2,9]$, $[9,12]$, ô 12 viền đậm, nhãn "phần còn lại".
- **Fragment** (7 lượt):
  1. 1 với 2, *$L_1[i]$ nhỏ hơn*: 1 vào dải $\cup$, $\setminus$; $i$ tiến;
  2. 7 với 2, *$L_2[j]$ nhỏ hơn*: 2 vào dải $\cup$; $j$ tiến;
  3. 7 với 4, *$L_2[j]$ nhỏ hơn*: 4 vào dải $\cup$;
  4. 7 với 11, *$L_1[i]$ nhỏ hơn*: 7 vào dải $\cup$, $\setminus$;
  5. 11 với 11, *bằng nhau*: 11 vào dải $\cap$, $\cup$; cả hai tiến;
  6. cả hai hết, *xử lý phần còn lại* không xuất gì; dòng "Lời giải:";
  7. VD 12.5: $[2,9]$ với $[9,12]$ theo $\cup$; sau *bằng nhau* ở 9, $L_1$ hết, *xử lý phần còn lại* xuất 12.
- **Ghi chú diễn giả:** hiểu nhầm: $\{2,4\}$ là $L_2\setminus L_1$; $\{1,2,4,7\}$ là hiệu đối xứng; $\{11\}$ là giao. Kết quả: hiệu Srinivasan, Katz; giao Brandt; hợp năm định danh, cùng 5 phép so. VD 12.5: $\{2,9\}\cup\{9,12\}=\{2,9,12\}$; bước *xử lý phần còn lại* là nơi duy nhất 12 được xuất. Nguồn: ghi chú VD 12.20, VD 12.5, TL 12.32.
- **Quyết định:** thêm (kế hoạch `s04-03`); vòng 1 M4-8, G10: hình hai con trỏ hiện dần thay bảng vết 7 cột (bảng vết kèm hình đếm khoảng 60, trên trần 30); cột $\cup$ thành dải thứ ba; dòng VD 12.5 cho phần còn lại khác rỗng; câu hỏi và lời giải trên một trang (E9).
- **Số đếm:** trước khoảng 38 (bảng vết), sau khoảng 30 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-15`. **Mục tiêu:** 4.

#### `lec12-s04-04` — Cài đặt phép trộn

- **Mạch / bước:** mạch 4, bước 7.
- **Mục đích:** nêu các điểm cần lưu ý khi viết `tron_danh_sach.py`.
- **Mặt trang:** bảng `Điểm | Hàm` (mỗi ô một tên hàm và một ý ≤ 4 từ):

  | Điểm | Hàm |
  |---|---|
  | ba phép toán | `tron`: tham số `phep` |
  | đếm phép so | `DemSoSanh`: truyền vào `so` |
  | phần còn lại | `tron`: cắt `L1[i:]`, `L2[j:]` |
  | đầu vào có trùng | `tron([1,2,2,5], [2,5])`: 2 xuất hai lần |
  | danh sách liền nhau | mỗi danh sách 1 định vị |

- **Ghi chú diễn giả:** `phep` nhận `'giao'`, `'hop'` hoặc `'hieu'`; `so` trả $-1$, $0$, $1$; Python đánh chỉ số từ 0, nên điều kiện vòng lặp là `i < len(L1)`; danh sách lấy từ điều kiện khoảng phải xếp trước khi gọi `tron`; kết quả tăng nghiêm ngặt, làm đầu vào của lần trộn kế. Đầu vào $[1,2,2,5]$ vi phạm giả thiết tăng nghiêm ngặt: $\cup$ xuất $[1,2,2,5]$. Mỗi danh sách lưu liền nhau là giả thiết của MĐ 12.33, cho $2t_S$. Nguồn: ghi chú §4.3 (đoạn dẫn, hàm `tron`, câu hỏi tự kiểm tra 1), MĐ 12.33.
- **Quyết định:** thêm (kế hoạch `s04-04`); vòng 1 M4-9, K5, V30: hai hàng "đầu vào có trùng" và "liền nhau: 1 định vị"; chi tiết chỉ số, kiểu tham số xuống ghi chú diễn giả; hai hàng lỗi không có trong ghi chú không thêm.
- **Số đếm:** trước khoảng 50, sau khoảng 38 (trần 40). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4.

#### `lec12-s04-05` — Tính đúng và chi phí của phép trộn

- **Mạch / bước:** mạch 4, bước 8 (bất biến và cách giữ, độ phức tạp, bộ nhớ; MĐ 12.33).
- **Mục đích:** phát biểu bất biến hai con trỏ với khởi tạo, duy trì, kết thúc; nêu số phép so ít nhất, nhiều nhất, chi phí đọc và bộ nhớ; mở sang mạch 5.
- **Việc của sinh viên:** kiểm bất biến ở lần so thứ tư trên hình `s04-03` (ô xám 1; 2, 4 nhỏ hơn $\min=7$); kiểm $3+3-1=5$.
- **Đối tượng trung tâm:** bảng đánh giá (bảng chi phí của NT-DSFA-7, trần 60).
- **Mặt trang:**
  - bảng `Phần | Nội dung`:

    | Phần | Nội dung |
    |---|---|
    | bất biến | đã vượt qua $<\min(L_1[i],L_2[j])$, đã xuất đúng |
    | khởi tạo | chưa vượt qua phần tử nào |
    | duy trì | vừa vượt qua nhỏ hơn hai số đang chỉ |
    | kết thúc | phần còn lại không thuộc danh sách hết |
    | phép so | $\min(\lvert L_1\rvert,\lvert L_2\rvert)$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$; ví dụ: $3+3-1=5$ |
    | bộ nhớ | hai chỉ số ngoài kết quả |

  - $$\underbrace{\tB{2t_S}}_{(1)}+\underbrace{\tA{(b_1+b_2)\,t_T}}_{(2)};\qquad b_1=b_2=1\colon\ \tB{2\cdot4}+\tA{2\cdot0{,}1}=8{,}2\ \text{ms}$$ chú giải "(1) mỗi danh sách một lần định vị · (2) truyền $b_1+b_2$ khối".
  - "`takes`, hai điều kiện 5 000 bản ghi: tới 10 000 phép so."
- **Hình:** không; phần đã vượt qua tô xám trên hình chạy tay `s04-03` (hình của mạch, NT29).
- **Ghi chú diễn giả:** (i) mọi phần tử đứng trước $i$ của $L_1$ và trước $j$ của $L_2$ nhỏ hơn $\min(L_1[i],L_2[j])$; (ii) chúng đã được xuất khi và chỉ khi thuộc kết quả, mỗi giá trị một lần, theo thứ tự tăng. Duy trì: *bằng nhau*: $u$ thuộc cả hai, không lặp lại vì tăng nghiêm ngặt; *$L_1[i]$ nhỏ hơn*: phần tử của $L_2$ từ $j$ lớn hơn $u$, trước $j$ nhỏ hơn $u$ theo (i), nên $u\notin L_2$. Kết thúc: phần còn lại của một danh sách không thuộc danh sách đã hết. Số phép so: mỗi lần so tăng $i$, $j$ hay cả hai; phép cuối tăng cả hai hay để lại một phần tử, nên nhiều nhất $\lvert L_1\rvert+\lvert L_2\rvert-1$; VD 12.20 đạt đúng 5. Mỗi phép so là một bước của mỗi định danh vượt qua; trên `takes`, $5\,000+5\,000$ định danh cho tới 10 000 phép so, đầu vào của mạch 5. Nguồn: ghi chú MĐ 12.33 (ĐG2 đã nhận) và chứng minh, đoạn cuối §4.3.
- **Quyết định:** sửa (v41 `s05-08`); vòng 1 M4-10, M4-12 (ĐG2), M4-13: khởi tạo, duy trì, kết thúc trên mặt trang; số phép so từ $\min$ tới $\lvert L_1\rvert+\lvert L_2\rvert-1$, bộ nhớ hai chỉ số; dòng 10 000 phép so. Ba phần của bất biến và chi phí không vừa trần 30 của trang có hình (khoảng 54), nên trang thành bảng đánh giá trần 60; hình `merge-invariant-slide.svg` bỏ, phần tô "đã vượt qua" chuyển lên hình `s04-03`. Không tách trang.
- **Số đếm:** trước khoảng 30, sau khoảng 56 (bảng chi phí, trần 60). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4.

#### `lec12-s04-06` — Bài tập: phép chọn có phủ định

- **Mạch / bước:** mạch 4, bước 10.
- **Mặt trang:**
  - "Quan hệ `branch`(`branch_name`, `branch_city`, `assets`), khóa chính `branch_name`; một B+-Tree trên `branch_city`, không chỉ mục nào khác." "**Câu hỏi (Bài tập 12.16):** liệt kê các cách thực hiện mỗi phép chọn:" "(a) $\neg(\texttt{branch\_city}<\text{"Brooklyn"})$;" "(b) $\neg(\texttt{branch\_city}=\text{"Brooklyn"})$, là hợp hai khoảng."
  - "**Câu hỏi:** chạy TRỘN($[1,2,2,5]$, $[2,5]$, $\cup$); kết quả vi phạm giả thiết nào?"
- **Ghi chú diễn giả:** Bài tập 12.16: viết mỗi phủ định thành một hay hai điều kiện khoảng, rồi so quét (MĐ 12.7(a)) với chỉ mục (MĐ 12.18(c)); `branch_city` không duy nhất nên cây dùng khóa ghép; lời giải ở `exercises.md`. Câu thứ hai là câu hỏi tự kiểm tra 1 của §4.3: TRỘN xuất $[1,2,2,5]$, 2 hai lần, vì $L_1$ không tăng nghiêm ngặt; chứng minh MĐ 12.33 dùng giả thiết này ở trường hợp *bằng nhau*. Nguồn: Bài tập 12.16; DSC Practice Exercise 15.6(a)(b), tr. 737; ghi chú §4.3.
- **Quyết định:** thêm (kế hoạch `s04-06`): NT-DSFA-14 bước 10; vòng 1 M4-15: thêm câu chạy TRỘN (Bài tập 12.16 không luyện TRỘN) và gợi ý "(b) là hợp hai khoảng".
- **Số đếm:** trước khoảng 34, sau khoảng 50 (đề sách, trần 60). **note-topic-id:** `lec-12-topic-16`. **Mục tiêu:** 4, 5.

### Mạch 5 — Chỉ mục bitmap và chỉ mục đảo (`#/5`, 8 trang, 14 phút)

Bước 9 của NT-DSFA-14 cho bài toán 2: hai cải tiến của TRỘN, mỗi cải tiến một vòng rút gọn (ý tưởng, mã giả, chạy tay, độ phức tạp). Chỉ mục bitmap: `s05-01` … `s05-03`. Chỉ mục đảo: `s05-04`, cùng truy vấn ít nhất $k$ trong $q$ từ khóa bằng TRỘN-LẦN-LƯỢT (`s05-05`, `s05-06`); K-TRONG-Q bằng cấu trúc heap ở recitation (Bài tập 12.15, `s07-08` … `s07-10`). Bài tập: `s05-07`. Ví dụ chính (NT23): VD 12.23.

#### `lec12-s05-00` — 5. Chỉ mục bitmap và chỉ mục đảo (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5." + "Chỉ mục bitmap và chỉ mục đảo"; dòng dẫn "Thuộc tính ít giá trị dùng hàng bit và phép AND trên từ máy; từ khóa hiếm dùng danh sách đảo và phép trộn." (24); từ khóa "bitmap · bitmap tồn tại · chỉ mục đảo · ít nhất $k$ trong $q$".
- **Ghi chú diễn giả:** kế thừa: TRỘN và năm tính chất (mạch 4); hai điều kiện khớp 5 000 bản ghi cần tới 10 000 phép so sánh. Việc của mạch: dùng tính chất "định danh liên tiếp" (bitmap) và "số giá trị rất nhiều" (chỉ mục đảo). Đầu ra cho mạch 6: bảng chọn cấu trúc theo loại truy vấn.
- **Quyết định:** sửa (v41 `s05-00`): tên mạch theo VP-DSFA-10 ("Chỉ mục bitmap" thay "Bitmap Index").
- **Số đếm:** 24 + 11. **note-topic-id:** `## 5`. **Mục tiêu:** 4.

#### `lec12-s05-01` — Viết mỗi tập định danh thành một hàng bit

- **Mạch / bước:** mạch 5, cải tiến 1: giới hạn của TRỘN, ý tưởng trên ví dụ, định nghĩa.
- **Mục đích:** thay tập định danh bằng hàng $n_r$ bit; AND từng bit thay phép giao.
- **Việc của sinh viên:** AND hai hàng bit Finance và lương 80 000 trên hình.
- **Đối tượng trung tâm:** lưới 12 cột có tên giảng viên.
- **Dữ kiện kế thừa:** VD 12.5 ($\{2,9\}\cap\{9,12\}$); tính chất "định danh liên tiếp" (`s04-01`); 10 000 phép so (`s04-05`).
- **Sản phẩm; bằng chứng:** `000000001000`, bản ghi 9, Singh.
- **Mặt trang:**
  - "**Nhắc lại:** TRỘN tới 10 000 phép so."
  - "**Định nghĩa.** Chỉ mục bitmap (bitmap index): mỗi giá trị $a$ một bitmap $B_a$, $B_a[j]=1$ khi bản ghi $j$ có $A=a$."
  - tiêu đề là câu ý tưởng (E1 = B).
- **Hình:** `bitmap-grid-slide.svg` (mới, từ hình ghi chú `bitmap-ops.svg`): lưới 12 cột, đầu cột là tên giảng viên (Srinivasan … Kim) và số 1–12. Phần trái: hàng Finance `010000001000`, hàng "lương 80 000" `000000001001`, hàng AND `000000001000`, ô 9 viền đậm, nhãn "Singh". Phần phải: hai hàng của hai khoảng lương, "< 80 000" `101010110100` và "≥ 80 000" `010101001011`, nhãn "mỗi cột một bit 1".
- **Ghi chú diễn giả:** viết mỗi tập định danh thành một hàng $n_r$ bit, phép giao thành AND từng bit; trên `takes`, giao hai tập 5 000 định danh thành 313 phép AND trên từ máy 32 bit (`s05-02`). Từ số thứ tự tính được số khối và vị trí trong khối. Bảy bitmap khoa và hai bitmap theo hai khoảng lương của VD 12.22: mỗi vị trí có đúng một bit 1 trong mỗi nhóm; bitmap theo khoảng dùng ở Bài tập 12.13 (recitation). Phi ví dụ: một bit cho mỗi khối cho Comp. Sci. AND lương từ 80 000 = `1011`, ba khối, thay cho chỉ Brandt. Nguồn: ghi chú VD 12.21, Đ 12.34, VD 12.22; DSC §14.9, §24.3.
- **Quyết định:** sửa (v41 `s05-01`); vòng 1 M5-1, M5-2, M5-3: "Nhắc lại:" 10 000 phép so; câu ý tưởng ở tiêu đề; hình lưới 12 cột có tên, phần bitmap theo khoảng (VD 12.22); chuỗi bit chuyển từ mặt trang lên hình; định nghĩa $E$ chuyển sang `s05-02`, ngay trước KHÔNG.
- **Số đếm:** trước khoảng 40 (trang chữ), sau khoảng 29 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-02` — Thuật toán: phép toán trên bitmap

- **Mạch / bước:** mạch 5, cải tiến 1: mã giả và chi phí (MĐ 12.36, NX 12.37).
- **Mục đích:** listing VÀ, HOẶC, KHÔNG; định nghĩa $E$ ngay trước KHÔNG; đếm phép toán trên từ máy; kích thước; nêu khi nào danh sách gọn hơn bitmap.
- **Việc của sinh viên:** trước dòng thay số, dự đoán bitmap hay danh sách gọn hơn khi một điều kiện khớp 5 000 bản ghi; chỉ dòng của KHÔNG dùng $E$.
- **Mặt trang:**
  - cột trái `<pre>` (11 dòng; dòng `Z ← VÀ(Z, E)` có chú thích lý do):

```
VÀ(X, Y)
  với t ← 1..⌈nᵣ/w⌉:
    từ t của kết quả ← (từ t của X) AND (từ t của Y)
HOẶC(X, Y)
  như VÀ, với OR thay cho AND
KHÔNG(X)
  Z ← bù từng từ của X
  Z ← VÀ(Z, E)        ▷ bản ghi đã xóa: bù thành 1
  nếu có bitmap giá trị rỗng B_null:
    Z ← VÀ(Z, bù của B_null)
  trả Z
```

  - cột phải: "Bitmap tồn tại (existence bitmap) $E$: bản ghi còn có bit 1."
  - "**Trực quan.** Một phép toán trên từ máy xử lý $w$ vị trí: VÀ, HOẶC tốn $\lceil n_r/w\rceil$ phép." $$\texttt{takes},\ w=32\colon\ \lceil10\,000/32\rceil=313$$
  - "Kích thước $(n_A+1)\,n_r$ bit; danh sách số 64 bit gọn hơn khi $64m<n_r$:" $$m=5\,000\colon\ 64\cdot5\,000=320\,000>10\,000$$
- **Mật độ trang listing:** một cột 11 dòng (≤ 14); thủ tục dài nhất KHÔNG 6 dòng; chữ ngoài `<pre>` khoảng 40 (trần 40).
- **Ghi chú diễn giả:** KHÔNG gọi VÀ với $E$ vì bản ghi bị xóa có bit 0 trong $X$, thành 1 sau phép bù. $(n_A+1)\,n_r$: $n_A$ bitmap giá trị và $E$ (MĐ 12.36(a)). Một bitmap của `takes` 1 250 byte, vừa một khối. Với 5 000 bản ghi khớp, danh sách cần 320 000 bit, bitmap 10 000 bit, nên bitmap gọn hơn (NX 12.37). So với TRỘN: 313 phép AND thay tới 10 000 phép so sánh. Nguồn: ghi chú TL 12.35, MĐ 12.36, NX 12.37; Định nghĩa 08.3 (từ máy).
- **Quyết định:** gộp (v41 `s05-04`, `s05-05`); vòng 1 M5-4: $E$ chuyển từ `s05-01`, đặt trước KHÔNG kèm lý do (chú thích trong listing); thêm $(n_A+1)n_r$, dòng thay số $64\cdot5\,000$, "một phép toán trên từ máy" ở dòng "Trực quan."; sửa trường việc của sinh viên (bản v1 lộ đáp số 313). Hình chia từ máy không thêm (trang listing).
- **Số đếm:** trước khoảng 34, sau khoảng 40 (chữ ngoài `<pre>`, trần 40). **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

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
  - lượt 3: "(c) Xóa bản ghi 4. Không thuộc Comp. Sci.: mấy bản ghi?"
  - lượt 5: "8; bỏ VÀ với $E$: 9."
- **Hình:** chồng lớp `bitmap-run-0..5.svg`, mỗi bit một ô, đầu cột là tên giảng viên, nhãn hàng là tên thủ tục.
- **Fragment** (5 lượt):
  1. HOẶC(Comp. Sci., Physics) = `100101100010`: bản ghi 1, 4, 6, 7, 11;
  2. VÀ(kết quả, lương từ 80 000) = `000101000010`: ba ô tô, tên Einstein, Gold, Brandt đậm; dòng "Lời giải:";
  3. dòng (c); xóa bản ghi 4: bit 4 về 0 ở $E$, Physics, lương từ 80 000; $E$ = `111011111111`;
  4. KHÔNG(Comp. Sci.), bù từng từ: `011111011101`; ô bit 4 viền đậm, nhãn "đã xóa, bù thành 1";
  5. KHÔNG, VÀ với $E$: `011011011101`, 8 ô tô; dòng "8; bỏ VÀ với $E$: 9.".
- **Ghi chú diễn giả:** ô bit 4 ở lượt 4 là bản ghi đã xóa, thành 1 sau phép bù; VÀ với $E$ đưa nó về 0. Bỏ bước này thì kết quả có 9 bit 1, đếm cả bản ghi đã xóa. Kiểm: 11 bản ghi còn lại trừ 3 bản ghi Comp. Sci. là 8. Nguồn: ghi chú VD 12.23 và lời giải câu (b).
- **Quyết định:** gộp (v41 `s05-02`, `s05-03`): câu hỏi là bước (b) của ví dụ (E9); vòng 1 M5-5, K14: tên ở đầu cột, đề (c) ở lượt 3, nhãn chữ thay viền đỏ, dòng "bỏ VÀ với $E$: 9"; tên ba giảng viên của lời giải lên hình.
- **Số đếm:** trước khoảng 26, sau khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

#### `lec12-s05-04` — Chỉ mục đảo

- **Mạch / bước:** mạch 5, cải tiến 2: giới hạn của bitmap, ý tưởng, định nghĩa; truy vấn VÀ, HOẶC, VÀ KHÔNG là TRỘN; chi phí.
- **Mục đích:** cho thấy bitmap phí chỗ với từ khóa hiếm; định nghĩa danh sách đảo; nhắc chi phí TRỘN.
- **Việc của sinh viên:** dịch ba truy vấn sang TRỘN với $\cap$, $\cup$, $\setminus$ trên hình.
- **Đối tượng trung tâm:** ba danh sách đảo của ba tài liệu.
- **Mặt trang:**
  - "**Định nghĩa.** Chỉ mục đảo (inverted index): mỗi từ khóa $x$ một danh sách đảo (posting list) $L(x)$."
  - $$\text{data}\wedge\text{clean}\colon[1,2]\cap[1,3]=\{1\};\quad\text{data}\vee\text{base}\colon[1,2]\cup[2,3]=\{1,2,3\};\quad\text{data}\wedge\neg\,\text{clean}\colon[1,2]\setminus[1,3]=\{2\}$$
  - "Mỗi truy vấn hai từ: $\le\lvert L_1\rvert+\lvert L_2\rvert$ phép so, như TRỘN."
- **Hình:** `inverted-index-slide.svg` (mới): cột từ khóa data, clean, base, mỗi từ một mũi tên tới hộp danh sách ($[1,2]$, $[1,3]$, $[2,3]$), nhãn "tăng dần"; bên dưới hai thanh cùng tỉ lệ cho một từ có trong $10^3$ của $10^6$ tài liệu: "bitmap: $10^6$ bit" và "danh sách: 64 000 bit".
- **Ghi chú diễn giả:** ý tưởng: lưu cho mỗi từ khóa danh sách tài liệu chứa nó thay cho một bitmap, vì từ khóa hiếm: kho $10^6$ tài liệu, từ có trong $10^3$ tài liệu, danh sách $10^3\cdot64=64\,000<10^6$ bit. Ba tài liệu: 1 "data clean", 2 "data base", 3 "clean base" (DSC Bài tập 10.13, tr. 515). Danh sách tăng nghiêm ngặt. Mỗi từ khóa tra trong một từ điển, ví dụ B+-Tree theo từ khóa; mỗi truy vấn hai từ đọc hai danh sách, $2t_S+(b_1+b_2)\,t_T$. Phi ví dụ: $L(\text{data})=[2,1]$ làm phép giao với $[1,3]$ trả rỗng. Nguồn: ghi chú §5.2, VD 12.24, Đ 12.38, VD 12.25, MĐ 12.33.
- **Quyết định:** sửa (v41 `s05-06`); vòng 1 G11, M5-6: hình "đảo" với hai thanh $10^6$ và 64 000 bit, mang nội dung ba danh sách và dòng kích thước; dòng chi phí $\le\lvert L_1\rvert+\lvert L_2\rvert$; ba truy vấn thành một dòng hiển thị (NT23: ví dụ thứ hai chỉ ghi kết quả); bảng truy vấn bỏ.
- **Số đếm:** trước khoảng 38 (trang chữ), sau khoảng 27 (trang có hình, trần 30). **note-topic-id:** `lec-12-topic-18`. **Mục tiêu:** 4.

#### `lec12-s05-05` — Ít nhất $k$ trong $q$ từ khóa: cộng dồn số lần bằng TRỘN

- **Mạch / bước:** mạch 5, cải tiến 2: bài toán con, ý tưởng, mã giả TRỘN-LẦN-LƯỢT, bất biến.
- **Mục đích:** phát biểu truy vấn ít nhất $k$ trong $q$ và lý do của nó; listing dùng lại TRỘN; bất biến của danh sách đếm.
- **Việc của sinh viên:** nói $k=q$ và $k=1$ là VÀ và HOẶC.
- **Mặt trang:**
  - "**Đầu vào:** $q$ danh sách đảo, $1\le k\le q$. **Đầu ra:** định danh có trong ít nhất $k$ danh sách."
  - "$k=q$: quá ít tài liệu; $k=1$: quá nhiều."
  - `<pre>` một cột (7 dòng):

```
TRỘN-LẦN-LƯỢT(L[1..q], k)
  D ← L[1], mỗi định danh số lần 1         ▷ khởi tạo
  với i ← 2..q:                            ▷ trộn lần lượt
    D ← TRỘN(D, L[i], ∪)       ▷ bằng nhau: cộng số lần
      có ở cả hai: số lần + 1;
      chỉ ở L[i]: số lần 1
  xuất mọi định danh của D có số lần ≥ k     ▷ xuất
```

  - "**Bất biến:** sau lần thứ $i$, số lần của $u$ bằng số danh sách chứa $u$ trong $L[1..i]$."
  - tiêu đề là câu ý tưởng (E1 = B).
- **Mật độ trang listing:** một cột 7 dòng; chữ ngoài `<pre>` khoảng 40 (trần 40).
- **Ghi chú diễn giả:** với $k=q$ truy vấn là VÀ của $q$ từ khóa, có thể trả quá ít tài liệu; với $k=1$ là HOẶC, quá nhiều; máy tìm kiếm trả tài liệu chứa ít nhất $k$ trong $q$ từ rồi xếp hạng (`s01-10`). Bất biến cho bước *xuất* đúng. Tổng độ dài các danh sách là $T$. Nguồn: ghi chú §5.3 (đoạn dẫn, ĐG5 đã nhận), TL 12.39 và câu sau nó; DSC §31.5; Note 15.1, tr. 721.
- **Quyết định:** gộp (v41 `s05-09`, `s05-10`): listing đủ bước; K-TRONG-Q giữ ở recitation (điều phối 2026-12-22); vòng 1 M5-2, M5-7: câu ý tưởng ở tiêu đề, câu lý do theo §5.3 (ĐG5), "Bất biến:", chú thích `▷ bằng nhau: cộng số lần`. Tiêu đề cũ "Thuật toán: ít nhất $k$ trong $q$ từ khóa".
- **Số đếm:** trước khoảng 30, sau khoảng 40 (chữ ngoài `<pre>`, trần 40). **note-topic-id:** `lec-12-topic-19`. **Mục tiêu:** 4.

#### `lec12-s05-06` — Ví dụ: ba từ khóa, $k=2$ ▶

- **Mạch / bước:** mạch 5, cải tiến 2: chạy tay ngay sau listing và chi phí.
- **Mục đích:** chạy TRỘN-LẦN-LƯỢT; đếm phép so; thấy vai trò của $k$ và chi phí tăng theo $q$.
- **Việc của sinh viên:** ghi $D$ sau mỗi lần trộn; đọc kết quả với $k=3$ và $k=1$.
- **Đối tượng trung tâm:** danh sách đếm $D$.
- **Dữ kiện kế thừa:** ba danh sách của `s05-04`; listing `s05-05`.
- **Sản phẩm; bằng chứng:** $D=[(1,2),(2,2),(3,2)]$; 5 phép so $\le10$.
- **Mặt trang (khi hiện hết):**
  - lượt 4: "$k=3$: không định danh nào; $k=1$: cả ba."
  - lượt 5: $$\underbrace{\sum_{i=2}^{q}\frac{iT}{q}}_{(1)}=\frac{T(q+1)}2-\frac Tq;\qquad T=6,\ q=3\colon\ 5\le10;\qquad q=32\colon\ \approx16{,}5\,T$$ chú giải "(1) lần trộn thứ $i$, danh sách cùng dài $T/q$".
  - lượt 5: "**Trực quan.** Mỗi định danh của $L(x_1)$ bị so ở $q-1$ lần trộn."
- **Hình:** chồng lớp `kofq-count-run-0..4.svg`; lớp 0 ghi ba danh sách và nhãn "q = 3, k = 2, T = 6" (dòng hiện sẵn của v1 lên hình).
- **Fragment** (5 lượt):
  1. *khởi tạo*: $D=[(1,1),(2,1)]$;
  2. *trộn lần lượt* với clean (2 phép so): $[(1,2),(2,1),(3,1)]$;
  3. *trộn lần lượt* với base (3 phép so): $[(1,2),(2,2),(3,2)]$;
  4. *xuất*: số lần $\ge2$: $\{1,2,3\}$; ba ô tô; dòng $k=3$, $k=1$;
  5. dòng chi phí và "Trực quan.".
- **Ghi chú diễn giả:** lần trộn với clean: 1 bằng 1, 2 nhỏ hơn 3, rồi xuất phần còn lại 3; với base: 1 nhỏ hơn 2, 2 bằng 2, 3 bằng 3. Ba định danh đều có số lần 2, nên $k=3$ không trả gì và $k=1$ trả cả ba. Cận $iT/q$ giả sử các danh sách cùng dài $T/q$: lần thứ $i$, $D$ có tối đa $(i-1)T/q$ định danh. Với $k=q$, giao lần lượt bắt đầu từ danh sách ngắn nhất giữ danh sách trung gian ngắn; chi phí lớn chỉ khi $k<q$. Nguồn: ghi chú §5.3 (đoạn sau TL 12.39), câu hỏi tự kiểm tra §5.
- **Quyết định:** thêm (kế hoạch `s05-06`); vòng 1 G12, M5-8, K15: dòng $k=3$, $k=1$; giả thiết "cùng dài $T/q$" ở chú giải; câu giới hạn của ghi chú; "Kết luận:" thành "Trực quan."; dòng dữ liệu lên hình. Hình bậc thang không thêm: trang đã ở trần 30, và trong ví dụ $D$ dài 2, 3, 3 nên bậc thang không hiện rõ. Câu trỏ sang K-TRONG-Q không thêm.
- **Số đếm:** trước khoảng 26, sau khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-19`. **Mục tiêu:** 4.

#### `lec12-s05-07` — Bài tập: tính bitmap tồn tại

- **Mạch / bước:** mạch 5, bước 10.
- **Mặt trang:** "Bitmap tồn tại có một bit cho mỗi vị trí bản ghi: 1 nếu bản ghi tồn tại, 0 nếu vị trí trống, ví dụ vị trí của bản ghi đã xóa." "**Câu hỏi (Bài tập 12.4):**" "(a) chỉ ra cách tính bitmap tồn tại từ các bitmap khác;" "(b) bảo đảm cách tính vẫn đúng khi thuộc tính có giá trị rỗng, bằng một bitmap cho giá trị rỗng."
- **Ghi chú diễn giả:** gợi ý: mỗi bản ghi tồn tại có đúng một giá trị, hoặc giá trị rỗng, trên $A$. Lời giải: $E=B_{a_1}\vee\cdots\vee B_{a_{n_A}}\vee B_{\text{null}}$; kiểm: OR bảy bitmap khoa = `111111111111`. Nguồn: ghi chú Bài tập 12.4; DSC Exercise 14.24, tr. 683.
- **Quyết định:** thêm (kế hoạch `s05-07`): NT-DSFA-14 bước 10; vòng 1 M5-9: câu dẫn theo đề của ghi chú ("ví dụ vị trí của bản ghi đã xóa"); câu trỏ sang 12.15 không thêm.
- **Số đếm:** khoảng 44 (đề sách, trần 60). **note-topic-id:** `lec-12-topic-17`. **Mục tiêu:** 4.

### Mạch 6 — Tổng kết (`#/6`, 7 trang, 8 phút)

Khung NT15: trang tiêu đề, "Vấn đề trung tâm" trả lời có điều kiện, bảng tổng kết, bài tập cuối mạch cho mục tiêu 5, câu hỏi tự kiểm tra, bài tập về nhà, tài liệu tham khảo. Không có khái niệm mới. Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán (tác giả 2026-12-20).

#### `lec12-s06-00` — 6. Tổng kết (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6." + "Tổng kết"; dòng dẫn "Trên 400 khối của bảng đăng ký học, chỉ mục chỉ thắng quét khi giả thiết của nó đúng với truy vấn." (21); từ khóa "loại truy vấn · giả thiết · quét 44 ms".
- **Ghi chú diễn giả:** kế thừa: bốn cấu trúc và chi phí của mạch 2–5. Việc của mạch: trả lời câu hỏi trung tâm theo loại truy vấn, mỗi lựa chọn kèm giả thiết làm nó hỏng. Đầu ra cho recitation: bốn bài chạy tay kiểm bất biến.
- **Quyết định:** sửa (v41 `s06-00`): bỏ "mục tiêu 2 khối rời", "hòa vốn 10 khối rời" khỏi từ khóa (không có trong ghi chú); vòng 1 M6-1: từ khóa "loại truy vấn · giả thiết · quét 44 ms".
- **Số đếm:** 21 + 9. **note-topic-id:** `## 6`. **Mục tiêu:** 5.

#### `lec12-s06-01` — Vấn đề trung tâm

- **Mạch / bước:** mạch 6; trả lời câu hỏi của `s01-05` cho cả hai bài toán, và nêu trường hợp chỉ mục thua quét.
- **Việc của sinh viên:** đọc năm thanh và ô phải; nói giả thiết của thanh vừa một giây và giá trị $m$ làm chỉ mục thua quét.
- **Đối tượng trung tâm:** năm thanh thời gian đĩa của 100 truy vấn điểm; đường $(4+m)\cdot4{,}1$ cắt 44 ms.
- **Mặt trang:**
  - "**Nhắc lại:** cấu trúc nào đạt 10 ms mỗi truy vấn?"
  - "**Kết luận:**"
    - "truy vấn điểm: B+-Tree có bộ đệm, 8,2 ms;"
    - "nhiều điều kiện: TRỘN hai danh sách, 8,2 ms;"
    - "khớp $m>6$ bản ghi: quét, 44 ms."
- **Hình:** `throughput-bars-slide.svg`, sửa. Ô trái (giữ): năm thanh 100 truy vấn: quét 4 400, tìm nhị phân 3 690, B+-Tree 2 050, B+-Tree có bộ đệm 820, băm không tràn 410 ms; dưới mỗi thanh cặp "khối · định vị" (1 · 1, 9 · 9, 5 · 5, 2 · 2, 1 · 1) và giả thiết ≤ 5 âm tiết ("bộ đệm rỗng", "ba mức đệm", "băm đều"). Ô phải (mới): trục $m$ từ 0 tới 10, đường $(4+m)\cdot4{,}1$ và vạch ngang 44 ms, giao tại $m=6$ (41 ms) và $m=7$ (45,1 ms), nhãn "không phân cụm"; mũi tên ra ngoài trục, nhãn "$m$ = 2 000: ≥ 8 646,9 ms".
- **Ghi chú diễn giả:** thanh 3 690 và 410 ms là $100\cdot36{,}9$ (VD 12.6) và $100\cdot4{,}1$ (VD 12.17); băm chỉ là lựa chọn khi chỉ mục nằm trong bộ nhớ hay hệ hỗ trợ băm trên đĩa. Cả bảng chỉ 1,6 MB: bộ đệm giữ được cả bảng thì không truy vấn nào đọc đĩa. TRỘN đọc hai danh sách liền nhau, $2\cdot4+2\cdot0{,}1=8{,}2$ ms (§4.3). Ô phải: chỉ mục không phân cụm, $(4+6)\cdot4{,}1=41\le44<45{,}1$ (NX 12.21); Tình huống 12.2: $m=2\,000$, chỉ mục đọc 109 tới 205 nút, ít nhất $(109+2\,000)\cdot4{,}1=8\,646{,}9$ ms; quét chỉ mục bitmap của PostgreSQL đưa phần đọc bản ghi về khoảng 44 ms nhưng phần chỉ mục vẫn 446,9 tới 840,5 ms. Truy vấn khoảng và từ khóa ở bảng `s06-02`. Nguồn: ghi chú Tình huống 12.1, 12.2, §4.3, NX 12.21; DSC §15.3.2, tr. 698–699.
- **Quyết định:** sửa (v41 `s06-03b`); vòng 1 M6-2, G14: dòng "Nhắc lại:" câu hỏi trung tâm, ba ý "Kết luận:" cho cả hai bài toán, bỏ khối `aligned` (lặp đúng ba thanh); hình thêm cặp khối · định vị, giả thiết dưới thanh, ô phải theo $m$ với Tình huống 12.2. Mũi tên ghi "≥ 8 646,9 ms" (số của ghi chú; "≥ 8 647" của triage làm tròn lên nên sai chiều). Không tách `s06-01b`.
- **Số đếm:** trước khoảng 30, sau khoảng 30 (trần 30). **note-topic-id:** `lec-12-topic-22`. **Mục tiêu:** 5.

#### `lec12-s06-02` — Bảng tổng kết

- **Mạch / bước:** mạch 6, bảng tổng kết (NT15).
- **Mục đích:** gom mỗi loại truy vấn với cấu trúc, chi phí, giả thiết không được bỏ và số trên `takes`, theo đúng bảng §6 của ghi chú.
- **Việc của sinh viên:** chọn hàng cho một truy vấn cho trước (ba truy vấn ở `s06-04`).
- **Mặt trang:** bảng (mỗi ô chữ ≤ 6 từ; số và công thức trong ô không đếm):

  | Truy vấn | Cấu trúc | Chi phí (≤: xấu nhất) | Giả thiết | `takes` |
  |---|---|---|---|---|
  | điểm | B+-Tree; băm | $h_i+1$; $1+c$ kỳ vọng | băm đều; trong bộ nhớ | 5; 1 |
  | khoảng | B+-Tree | $h_i+\lfloor m/\lceil(n-1)/2\rceil\rfloor+1$ | phân cụm, hay $m$ nhỏ | $m\le6$ |
  | nhiều điều kiện | TRỘN | $\le\lvert L_1\rvert+\lvert L_2\rvert$ | xếp theo định danh | 10 000 |
  | ít giá trị | bitmap | $\lceil n_r/w\rceil$ | số liên tiếp | 313 |
  | từ khóa | chỉ mục đảo | $q$ lần tra, $q\,t_S+\sum_ib_i\,t_T$ | liền nhau, xếp | — |
  | khớp phần lớn | quét | $t_S+b_r\,t_T$ | số bản ghi khớp lớn | 44 |

- **Ghi chú diễn giả:** đơn vị: khối cho truy vấn điểm, nút cho truy vấn khoảng, phép so sánh cho TRỘN, phép toán trên từ máy cho bitmap, ms cho quét. Băm: kỳ vọng $1+c$ khối với băm đều, xấu nhất $\lceil n_r/f_r\rceil$ (MĐ 12.25); chỉ mục băm dùng khi nó nằm trong bộ nhớ hoặc hệ hỗ trợ băm trên đĩa. Khoảng: cộng $t_S+b\,t_T$ khi phân cụm. Bitmap: ít giá trị khác nhau, bản ghi đánh số liên tiếp. Từ khóa: $q$ lần tra từ điển; danh sách lưu liền nhau, xếp theo định danh. Mỗi hàng nêu một giả thiết làm lựa chọn hỏng: tệp không xếp theo khóa và $m>6$ trên `takes` (NX 12.21); hàm băm lệch (NX 12.26); thuộc tính nhiều giá trị, $64m<n_r$ (NX 12.37). Phép chèn: ghi $\le2h_i+1$ nút (MĐ 12.22), băm mở rộng 1 đọc 1 ghi khi không tách (MĐ 12.30). Mọi chi phí tính cho đĩa từ và bộ đệm rỗng. Nguồn: ghi chú §6, tóm tắt chương.
- **Quyết định:** gộp (v41 `s06-01`, `s06-02`): một bảng theo loại truy vấn (mục 12, chỗ lệch 4); vòng 1 M6-3, M6-4, NT3: các hàng theo bảng §6 của ghi chú (giả thiết của băm, "ít giá trị", hàng từ khóa, hàng quét), cột "Cấu trúc", cột số trên `takes`, nhãn xấu nhất và kỳ vọng; hàng "chèn" bỏ (bảng §6 không có), chi phí chèn ở ghi chú diễn giả và `s06-03`. Giữ bảng, không thêm cây quyết định (điều phối 2026-12-22).
- **Số đếm:** trước khoảng 58 (ước v1, chưa trừ số trong ô), sau khoảng 60 (bảng tổng kết, trần 60; vượt thì "kỳ vọng" xuống ghi chú diễn giả). **note-topic-id:** `lec-12-topic-20`. **Mục tiêu:** 5.

#### `lec12-s06-03` — Bài tập: chỉ mục trên mọi thuộc tính

- **Mạch / bước:** mạch 6, bài tập cho mục tiêu 5 (NT-DSFA-14 bước 10).
- **Mặt trang:**
  - "**Nhắc lại:** chèn vào B+-Tree ghi tối đa $2h_i+1$ nút."
  - "**Câu hỏi (Bài tập 12.8):** chỉ mục làm truy vấn nhanh hơn. Giải thích vì sao tạo chỉ mục trên mọi thuộc tính và mọi tổ hợp thuộc tính có thể dùng làm khóa tìm kiếm thường là lựa chọn tồi."
- **Ghi chú diễn giả (lời giải tóm tắt):** gợi ý: xét việc phải làm với mỗi chỉ mục khi chèn, xóa, sửa bản ghi. $k$ B+-Tree cao $h_i$: mỗi lần chèn ít nhất $k(h_i+1)$ lần truy cập khối (MĐ 12.22); `instructor` có $k=15$ tập thuộc tính hay 64 khóa có thứ tự; $k-1$ chỉ mục không phân cụm phải dày: ít nhất $(k-1)n_r$ mục; lợi ích giảm dần vì chỉ mục không phân cụm khớp nhiều bản ghi còn chậm hơn quét. Kiểm: $15\cdot4=60$ lần, 246 ms, so với 8,2 ms. Lời giải đủ ở `exercises.md`. Nguồn: Bài tập 12.8; DSC Practice Exercise 14.1, tr. 679.
- **Quyết định:** thêm (kế hoạch `s06-03`): chỉ đề (mục 12, chỗ lệch 7); vòng 1 M6-6: dòng "Nhắc lại:" (gọi lại MĐ 12.22, không phải nội dung mới, NT15).
- **Số đếm:** trước khoảng 36, sau khoảng 46 (đề sách, trần 60). **note-topic-id:** `lec-12-topic-20`. **Mục tiêu:** 5.

#### `lec12-s06-04` — Câu hỏi tự kiểm tra

- **Mặt trang:** "**Câu hỏi:**" năm câu:
  1. "Tìm nhị phân, 400 khối: mấy lần đọc?"
  2. "KHÔNG: vì sao VÀ với $E$?"
  3. "TRỘN($[1,7,11]$, $[2,4,11]$, $\cup$): mấy phép so?"
  4. "8 bản ghi liền nhau, B+-Tree phân cụm, $h_i=4$, $n=20$: mấy nút?"
  5. "Băm mở rộng, $g=3$, $g_j=1$: mấy mục trỏ tới thùng?"
- **Ghi chú diễn giả (lời giải, mỗi câu nêu kết quả đã dùng):** (1) $\lfloor\log_2400\rfloor+1=9$ (MĐ 12.7); (2) bản ghi đã xóa có bit 0, thành 1 sau phép bù (TL 12.35); (3) 5, kết quả $[1,2,4,7,11]$ (MĐ 12.33); (4) mọi bản ghi của một sinh viên trên bảng đăng ký học nằm liền nhau: $4+\lfloor8/10\rfloor+1=5$ nút, cộng $t_S+2t_T$ (MĐ 12.18(c); câu hỏi tự kiểm tra §6(b)); (5) $2^{3-1}=4$ mục ((I2), Đ 12.27).
- **Quyết định:** sửa (v41 `s06-06`); vòng 1 M6-7: thêm câu mục tiêu 5 (§6(b)) và câu băm mở rộng (mục tiêu 3); câu "B+-Tree bậc 6, 20 khóa: tối đa mấy mức?" của v1 bỏ (mục tiêu 2 đã có câu 4) và dòng "trả lời và nêu kết quả đã dùng" xuống ghi chú diễn giả, để trang dưới trần 40.
- **Số đếm:** trước khoảng 40, sau khoảng 38 (trần 40). **note-topic-id:** `lec-12-topic-23`. **Mục tiêu:** 1, 2, 3, 4, 5.

#### `lec12-s06-05` — Bài tập về nhà

- **Mặt trang:** bảng `Mục | Bài tập`: Hai bài toán tra cứu trên đĩa | 12.1; Tìm bản ghi theo khóa trên đĩa và B+-Tree | 12.2, 12.5, 12.9 (trên lớp), 12.10, 12.14, 12.17; Băm tĩnh và băm mở rộng | 12.3, 12.6, 12.7, 12.11 (trên lớp), 12.12; Chọn bản ghi theo nhiều điều kiện | 12.16; Chỉ mục bitmap, chỉ mục đảo | 12.4, 12.13 (trên lớp), 12.15 (trên lớp), 12.18; Chọn cấu trúc theo loại truy vấn | 12.8. Dòng cuối: liên kết "Ghi chú bài giảng · Bài tập".
- **Quyết định:** sửa (v41 `s06-07`): tên mục theo ghi chú `008bc55`; 12.16 về Mục 4.
- **Số đếm:** khoảng 45 (trần 60). **note-topic-id:** `lec-12-topic-24`. **Mục tiêu:** cả năm.

#### `lec12-s06-06` — Tài liệu tham khảo

- **Mặt trang:** Silberschatz, Korth, Sudarshan (2019), *Database System Concepts*, ấn bản 7: §12.3, §13.2–13.3, §13.5, §14.1–14.5, §14.7, §14.9, §15.2, §15.3.2–15.3.3, §15.5.3, §24.3, §24.5, Chương 31 §31.5. Cormen và cộng sự (2022), *Introduction to Algorithms*, ấn bản 4: Chương 2, 18. Liên kết ghi chú. "Bài 13: sắp xếp ngoài bộ nhớ và phép kết nối."
- **Quyết định:** sửa (v41 `s06-08`): thêm §14.7, Chương 31 (bảng ứng dụng `s01-10`); vòng 1 M6-8: §15.3.2 (nguồn của ô phải `s06-01`) ghi riêng.
- **Số đếm:** khoảng 50 (trang tham khảo, trần 60). **note-topic-id:** `lec-12-topic-25`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 14 trang, 60 phút)

Giữ mã trang, thứ tự và lời giải của v41 (bốn bài 12.9, 12.11, 12.13, 12.15; tác giả cho phép 14 trang). Sửa: tên thủ tục trong "Nhắc lại:" và trong cột bước khớp listing của mạch 2–5; VP-DSFA-9 ("cấu trúc heap" thay "đống"); VP-DSFA-10 ("chỉ mục bitmap" thay "Bitmap Index" trong tiêu đề); K-TRONG-Q có listing (`s07-09`) và chạy tay hiện dần (`s07-09b`, `data-handrun`, quyết định điều phối 2026-12-22: đây là bước 6 của NT-DSFA-14, không phải nới P7). Mỗi trang đề ghi số bài sách ở ghi chú diễn giả. Ghi chú diễn giả không chứa hướng dẫn chấm (NT-DSFA-12). Bản v2 ghi "Mặt trang" cho mọi trang (vòng 1 V20b), theo mặt trang v41 đã sửa.

#### `lec12-s07-00` — 7. Bài tập trên lớp (trang tiêu đề mạch)

- **Mặt trang:** "7." + "Bài tập trên lớp"; dòng dẫn "Bốn bài chạy tay: tách nút, tách thùng, phép trên bit và trộn bằng cấu trúc heap." (17); từ khóa "dựng B+-Tree · tách thùng · chỉ mục bitmap theo khoảng · ít nhất $k$ trong $q$ · bất biến".
- **Ghi chú diễn giả:** mỗi bài dùng listing của một mạch: 12.9 mạch 2, 12.11 mạch 3, 12.13 mạch 5 (bitmap), 12.15 mạch 5 (chỉ mục đảo); sau mỗi bước, kiểm bất biến của thủ tục vừa chạy.
- **Quyết định:** sửa (v41 `s07-00`); vòng 1 M7-2, K21: dòng dẫn không hứa "kiểm bất biến sau mỗi bước" trên mặt trang (việc này ở trang `s07-10`), câu trần thuật.
- **Số đếm:** 17 + 14.

#### `lec12-s07-01` — Bài tập: dựng B+-Tree bậc 4

- **Mặt trang:** "B+-Tree rỗng, mỗi nút tối đa $n=4$ con trỏ." "Quy ước: nút trong tách 3 | 2 con trỏ." "Chèn lần lượt 2, 3, 5, 7, 11, 17, 19, 23, 29, 31." "**Câu hỏi (Bài tập 12.9):** (a) dựng cây sau mười khóa, ghi cây sau mỗi lần tách; (b) chèn 9; (c) chèn tiếp 10; (d) chèn tiếp 8."
- **Ghi chú diễn giả:** đề 12.9; DSC Practice Exercise 14.3(a), 14.4(a)–(c), tr. 679–680. Quy ước 3 | 2 là $t=\lceil(n+1)/2\rceil=3$ của TÁCH-NÚT-TRONG.
- **Quyết định:** giữ (v41 `s07-01`).
- **Số đếm:** ≈ 45 (đề sách, trần 60).

#### `lec12-s07-02` — Bài tập: dựng B+-Tree bậc 4, chèn mười khóa

- **Mặt trang:**
  - "**Nhắc lại:** TÁCH-LÁ chép khóa đầu của lá mới lên cha; TÁCH-NÚT-TRONG chuyển $K_t$, $t=\lceil(n+1)/2\rceil$."
  - "**Lời giải:**" bảng `Chèn | TÁCH-LÁ | Khóa lên cha | Gốc sau khi chèn`: 7 | [2, 3], [5, 7] | 5 | [5]; 17 | [5, 7], [11, 17] | 11 | [5 \| 11]; 23 | [11, 17], [19, 23] | 19 | [5 \| 11 \| 19]; 31 | [19, 23], [29, 31] | 29 | [19] (TÁCH-NÚT-TRONG chuyển 19 lên gốc mới).
- **Hình:** `recit-bplus-a-slide.svg` (giữ): gốc [19]; nút trong [5 | 11] trên các lá [2, 3], [5, 7], [11, 17]; nút trong [29] trên [19, 23], [29, 31].
- **Ghi chú diễn giả:** sau 2, 3, 5 lá gốc đầy; mỗi lần TÁCH-LÁ lá cũ giữ 2 khóa; khi chèn 31, gốc có 5 con nên tách (trang sau).
- **Quyết định:** sửa (v41 `s07-02`): dòng "Nhắc lại:" theo tên thủ tục; cột "Tách" thành "TÁCH-LÁ".
- **Số đếm:** ≈ 30 (hình; số trong bảng không đếm).

#### `lec12-s07-02b` — Bài tập: dựng B+-Tree bậc 4, chèn 31

- **Mặt trang:** "TÁCH-LÁ: 29 chép lên cha, vẫn ở lá." "TÁCH-NÚT-TRONG ở gốc 5 con: 19 chuyển lên; TẠO-GỐC-MỚI: $h_i=2\to3$." $$t=\lceil5/2\rceil=3\colon\quad P_1,P_2,P_3\ \mid\ P_4,P_5;\qquad K_t=K_3=19$$
- **Hình:** `recit-bplus-31-slide.svg` (giữ): ba giai đoạn, lá tách, gốc 5 con, gốc mới [19].
- **Ghi chú diễn giả:** lá giữ mọi khóa; nút trong chỉ giữ mốc; đây là trang duy nhất của bài có TẠO-GỐC-MỚI chạy (mục 14 R3).
- **Quyết định:** sửa (v41 `s07-02b`): hai dòng mở bằng tên thủ tục.
- **Số đếm:** ≈ 28 (hình).

#### `lec12-s07-03` — Bài tập: dựng B+-Tree bậc 4, chèn 9, 10, 8

- **Mặt trang:** "**Lời giải:** (b) 9 vào lá [5, 7], không tách." "(c) 10: TÁCH-LÁ [5, 7, 9, 10] thành [5, 7] và [9, 10], chép 9; CHÈN-VÀO-CHA: [5 | 9 | 11], 4 con, dừng." "(d) 8 < 9: vào lá [5, 7], không tách."
- **Hình:** `recit-bplus-d-slide.svg` (giữ): gốc [19]; nút trong [5 | 9 | 11] trên [2, 3], [5, 7, 8], [9, 10], [11, 17]; nút trong [29] trên [19, 23], [29, 31].
- **Ghi chú diễn giả:** lá [5, 7, 9] đầy khi chèn 10: lá tạm 4 khóa, lá cũ giữ $\lceil4/2\rceil=2$; cha có 4 con, bằng $n$, nên dừng.
- **Quyết định:** sửa (v41 `s07-03`); vòng 1 M7-13: kết quả tách "[5, 7] và [9, 10]; chép 9" ghi rõ.
- **Số đếm:** ≈ 30 (hình).

#### `lec12-s07-04` — Bài tập: băm mở rộng cho mười khóa

- **Mặt trang:** "Khóa 2, 3, 5, 7, 11, 17, 19, 23, 29, 31; $h(x)=x\bmod8$, viết thành 3 bit; bắt đầu $g=0$; mỗi thùng chứa 3 bản ghi." "Quy ước: tra $g$ bit đầu; thùng đầy thì *kiểm luật dừng* trước ($g_j=3$, hay mọi bản ghi cùng giá trị băm: nối thùng tràn), rồi mới NHÂN-ĐÔI-BẢNG hay TÁCH-THÙNG." "**Câu hỏi (Bài tập 12.11):** (a) tính $h(x)$; (b) chèn lần lượt; sau mỗi lần tách, ghi $g$, các mục, nội dung, $g_j$; (c) ghi cấu trúc cuối."
- **Ghi chú diễn giả:** đề 12.11; DSC Exercise 24.6, tr. 1205. Ở bài này giá trị băm dài 3 bit, nên luật dừng chạy khi $g_j=3$, thay cho 32 ở `s03-05`.
- **Quyết định:** giữ đề (v41 `s07-04`); vòng 1 M7-3: dòng "Quy ước:" đặt *kiểm luật dừng* trước nhân đôi và tách, theo thứ tự của listing `s03-05`; ghi đủ $h$, sức chứa 3, bit đầu.
- **Số đếm:** ≈ 55 (đề sách, trần 60).

#### `lec12-s07-05` — Bài tập: băm mở rộng cho mười khóa, lời giải (1)

- **Mặt trang:**
  - "**Lời giải:** (a)" bảng hai hàng (không mũi tên trong câu): hàng $x$: 2, 3, 5, 7, 11, 17, 19, 23, 29, 31; hàng $h(x)$: 010, 011, 101, 111, 011, 001, 011, 111, 101, 111.
  - "(b) Thùng đầy: luật dừng không chạy ($g_j<3$, giá trị băm khác nhau); $g_j=g$: NHÂN-ĐÔI-BẢNG rồi TÁCH-THÙNG."
  - bảng `Chèn | Thùng đầy | g | Các mục và nội dung, g_j`: 7 | [2, 3, 5], $g_j=g=0$ | 1 | A(0) [2, 3] 1; B(1) [5, 7] 1; 17 | A [2, 3, 11], $g_A=g=1$ | 2 | A(00) [17] 2; C(01) [2, 3, 11] 2; B(10, 11) [5, 7] 1; 19 | C [2, 3, 11], $g_C=g=2$ | 3 | A(000, 001) [17] 2; C(010) [2] 3; D(011) [3, 11, 19] 3; B(100–111) [5, 7] 1.
- **Ghi chú diễn giả:** chèn 17: TÁCH-THÙNG theo bit 2 đưa cả 2, 3, 11 (bit 2 bằng 1) sang C, A rỗng, *thử lại* đặt 17 vào A. Chèn 19: C có 3 và 11 cùng giá trị băm 011 nhưng 2 khác, nên luật dừng không chạy.
- **Quyết định:** sửa (v41 `s07-05`); vòng 1 M7-3: dòng (a) ghi đủ giá trị băm 3 bit; dòng (b) kiểm luật dừng trước; cột "Thùng đầy" ghi điều kiện $g_j=g$.
- **Số đếm:** ≈ 40 (bảng; số trong bảng không đếm).

#### `lec12-s07-05b` — Bài tập: băm mở rộng cho mười khóa, lời giải (2)

- **Mặt trang:** "Chèn 23 vào B [5, 7, 23]. Chèn 29: B đầy, $g_B<g$: TÁCH-THÙNG, không NHÂN-ĐÔI-BẢNG." "Số mục trỏ tới B:" $$2^{3-1}=4\ \to\ 2^{3-2}=2$$ "Chèn 31 vào E [7, 23, 31]. (c) Mười khóa, không thùng nào phải nối tràn:" $$2+1+1+2+2=8=2^3$$
- **Hình:** `recit-hash-29-slide.svg` (giữ): cấu trúc cuối, $g=3$; A(000, 001) [17]; C(010) [2]; D(011) [3, 11, 19]; B(100, 101) [5, 29]; E(110, 111) [7, 23, 31].
- **Ghi chú diễn giả:** TÁCH-THÙNG theo bit 2: 5 (101) ở B, 7 và 23 (111) sang E; *thử lại* đặt 29 vào B. Tổng số mục trỏ tới các thùng bằng $2^g$, đúng (I2).
- **Quyết định:** sửa (v41 `s07-05b`): tên thủ tục.
- **Số đếm:** ≈ 30 (hình).

#### `lec12-s07-06` — Bài tập: chỉ mục bitmap trên lương theo bốn khoảng

- **Mặt trang:** "Lương (nghìn) của 12 bản ghi: 65, 90, 40, 95, 60, 87, 75, 62, 80, 72, 92, 80." "Bốn khoảng: S1 dưới 50; S2 từ 50 tới dưới 60; S3 từ 60 tới dưới 70; S4 từ 70." "11 mức lương; theo khoảng: 4 bitmap." "**Câu hỏi (Bài tập 12.13):** (a) dựng chỉ mục bitmap trên lương theo bốn khoảng; (b) dùng nó tìm giảng viên Finance (bản ghi 2, 9) có lương từ 80 nghìn."
- **Ghi chú diễn giả:** đề 12.13; DSC Practice Exercise 14.13, tr. 681. Bitmap theo khoảng như hai khoảng lương của `s05-01`.
- **Quyết định:** sửa (v41 `s07-06`): tiêu đề và câu (a) theo VP-DSFA-10.
- **Số đếm:** ≈ 50 (đề sách, trần 60).

#### `lec12-s07-07` — Bài tập: chỉ mục bitmap trên lương theo bốn khoảng, lời giải

- **Mặt trang:**
  - "**Lời giải:**" bảng `Bitmap | Bit`: S1 | `001000000000`; S2 | `000000000000`; S3 | `100010010000`; S4 | `010101101111`; Finance | `010000001000`; VÀ(Finance, S4) | `010000001000`.
  - "S4 gồm cả lương dưới 80 (bản ghi 7, 10), nên phải kiểm bản ghi 2, 9: cả hai thỏa."
  - "VÀ không đọc khối nào; đọc rời hai khối: $2\,(\tB{4}+\tA{0{,}1})=8{,}2$ ms > 4,4 ms của quét 4 khối."
- **Ghi chú diễn giả:** mỗi cột có đúng một bit 1 trong bốn bitmap khoảng. Bản ghi 2 ở khối 1, bản ghi 9 ở khối 3; hai khối rời, mỗi khối một lần định vị (VD 12.4).
- **Quyết định:** sửa (v41 `s07-07`): tiêu đề; dòng "AND" thành "VÀ(Finance, S4)".
- **Số đếm:** ≈ 40 (bảng; chuỗi bit trong mã đếm 1 từ mỗi chuỗi).

#### `lec12-s07-08` — Bài tập: tài liệu chứa ít nhất $k$ trong $q$ từ khóa

- **Mặt trang:**
  - "$L(\text{data})=[1,2]$, $L(\text{clean})=[1,3]$, $L(\text{base})=[2,3]$; $q=3$, $k=2$, $T=6$."
  - "**Nhắc lại:** cấu trúc heap nhỏ nhất (min-heap) có ba phép: VUN-HEAP dựng heap từ $q$ phần tử, $O(q)$; LẤY-ĐỈNH lấy phần tử nhỏ nhất, ĐẨY-VÀO thêm một phần tử, mỗi phép $O(\log(q+1))$."
  - "**Câu hỏi (Bài tập 12.15):** (a) đề xuất thuật toán hiệu quả và giải thích vì sao đúng; (b) tính chi phí theo $q$ và $T$."
- **Ghi chú diễn giả:** đề 12.15; DSC Exercise 15.13, tr. 738. Ba tài liệu như `s05-04`.
- **Quyết định:** sửa (v41 `s07-08`); VP-DSFA-9 ("cấu trúc heap" thay "đống"); vòng 1 M7-6: nói rõ việc của ba phép.
- **Số đếm:** ≈ 55 (đề sách, trần 60).

#### `lec12-s07-09` — Bài tập: tài liệu chứa ít nhất $k$ trong $q$ từ khóa, lời giải (1)

- **Mặt trang:**
  - "**Lời giải:** trộn cả $q$ danh sách một lượt bằng cấu trúc heap giữ phần tử đầu chưa lấy của mỗi danh sách."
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

  - "TRỘN-LẦN-LƯỢT, $q=32$: $\approx16{,}5\,T$ phép so; K-TRONG-Q: $O(T\log(q+1))$."
- **Mật độ trang listing:** một cột 11 dòng (≤ 14); chữ ngoài `<pre>` khoảng 30 (trần 40).
- **Ghi chú diễn giả:** điều kiện "H khác rỗng" ở vòng trong cần cho lần lấy định danh cuối: sau LẤY-ĐỈNH cuối, heap rỗng và không còn đỉnh để so. $16{,}5\,T$ là $T(q+1)/2-T/q$ với $q=32$ (`s05-06`).
- **Quyết định:** sửa (v41 `s07-09`): bốn dòng chữ thay bằng câu lời giải và listing K-TRONG-Q; vòng 1 M7-8: dòng giới hạn $16{,}5\,T$, điều kiện "H khác rỗng" ở vòng trong.
- **Số đếm:** ≈ 30 (chữ ngoài `<pre>`).

#### `lec12-s07-09b` — Bài tập: tài liệu chứa ít nhất $k$ trong $q$ từ khóa, lời giải (2) ▶

- **Thuộc tính trang:** `data-handrun="true"`; fragment như trang chạy tay của phần giảng (quyết định điều phối 2026-12-22, NT-DSFA-14 bước 6).
- **Mặt trang (khi hiện hết):**
  - hiện sẵn: "data $[1,2]$, clean $[1,3]$, base $[2,3]$; $k=2$."
  - lượt 5: "**Bất biến:** heap giữ phần tử nhỏ nhất chưa lấy của mỗi danh sách còn phần tử, nên mọi bản sao của $u$ ra liền nhau." $$\underbrace{O(q)}_{(1)}+\underbrace{O(T\log(q+1))}_{(2)}$$ chú giải "(1) VUN-HEAP · (2) $T$ lần LẤY-ĐỈNH, ĐẨY-VÀO".
- **Hình:** chồng lớp `kofq-heap-run-0..4.svg` (chữ d, c, b là data, clean, base). Lớp 0: ba danh sách; dải kết quả rỗng nhãn "xuất". Mỗi lớp: phần tử vừa LẤY-ĐỈNH bị gạch ngang trong danh sách của nó (không ẩn); heap vẽ lại dưới dạng cây nhỏ; định danh được xuất thêm vào dải kết quả.
- **Fragment** (5 lượt):
  1. VUN-HEAP: (1, d), (1, c), (2, b);
  2. *lấy ra* $u=1$: LẤY-ĐỈNH (1, d), ĐẨY-VÀO (2, d); LẤY-ĐỈNH (1, c), ĐẨY-VÀO (3, c); đếm 2, *xuất* 1;
  3. *lấy ra* $u=2$: LẤY-ĐỈNH (2, d), data hết; LẤY-ĐỈNH (2, b), ĐẨY-VÀO (3, b); đếm 2, *xuất* 2;
  4. *lấy ra* $u=3$: LẤY-ĐỈNH (3, c), (3, b), cả hai hết; đếm 2, *xuất* 3; heap rỗng;
  5. dòng "Bất biến:", công thức và chú giải.
- **Ghi chú diễn giả:** 6 lần LẤY-ĐỈNH bằng $T$, 3 lần ĐẨY-VÀO bằng $T-q$; đỉnh heap nhỏ nhất trong mọi phần tử còn lại, nên khi $u$ ra lần đầu, mọi danh sách chứa $u$ có $u$ trong heap, và vòng trong đếm đủ (MĐ 12.41). Thời gian đọc $q\,t_S+\sum_ib_i\,t_T$. Nguồn: ghi chú TL 12.40, VD 12.26, MĐ 12.41; Bài tập 12.15.
- **Quyết định:** sửa (v41 `s07-09b`): khối `gathered` bốn dòng thay bằng fragment theo tên thủ tục; vòng 1 M7-10 … M7-12, K12: "mọi bản sao của $u$ ra liền nhau", gạch phần tử đã lấy, dải kết quả, bỏ hướng dẫn chấm khỏi ghi chú diễn giả (NT-DSFA-12); dòng so với TRỘN-LẦN-LƯỢT chuyển sang `s07-09`.
- **Số đếm:** ≈ 28 (hình, trần 30).

#### `lec12-s07-10` — Tổng kết bốn bài tập: bất biến được kiểm

- **Mặt trang:** bảng `Bài | Bước chạy tay | Bất biến | Số kiểm`:

  | Bài | Bước chạy tay | Bất biến | Số kiểm |
  |---|---|---|---|
  | 12.9 | TÁCH-LÁ, TÁCH-NÚT-TRONG | mọi lá cùng mức | $h_i=2\to3$, cả 5 lá |
  | 12.11 | NHÂN-ĐÔI-BẢNG, TÁCH-THÙNG | $2^{g-g_j}$ mục mỗi thùng | $2+1+1+2+2=8$ |
  | 12.13 | VÀ | S4 chứa mọi lương từ 80 | 2, 4, 6, 9, 11, 12 thuộc S4 |
  | 12.15 | LẤY-ĐỈNH, ĐẨY-VÀO | heap giữ phần tử đầu chưa lấy của mỗi danh sách | 6 lần LẤY-ĐỈNH bằng $T$ |

  "**Kết luận:** mỗi bước chạy tay giữ một bất biến của mạch tương ứng; kiểm nó bằng một số."
- **Ghi chú diễn giả:** bất biến của 12.9 là phần "cân bằng" của Đ 12.13; của 12.11 là (I2); của 12.13 là định nghĩa bitmap theo khoảng; của 12.15 là bất biến của MĐ 12.41.
- **Quyết định:** sửa (v41 `s07-10`): cột "Bước chạy tay" theo tên thủ tục; ô 12.15 theo VP-DSFA-9.
- **Số đếm:** ≈ 50 (tiêu đề "Tổng kết …", trần 60).

## 7. Bảng `Mục tiêu | Trang deck | Bài tập` (NT34)

| Mục tiêu (`s01-03`) | Trang deck | Bài tập cuối mạch, trên lớp | Bài tập về nhà |
|---|---|---|---|
| 1. Tính thời gian quét, tìm nhị phân theo lần truyền, định vị | `s01-02`, `s01-06`, `s01-07`, `s01-08`, `s01-04b`, `s02-01`, `s02-02`, `s02-03`, `s02-05`, `s06-04` | — | 12.1, 12.14, 12.16 |
| 2. Tra cứu điểm, khoảng, chèn trên B+-Tree; chứng minh cận chiều cao | `s02-04` … `s02-18`, `s06-04` | 12.2 (`s02-18`); 12.9 (`s07-01` … `s07-03`) | 12.5, 12.10, 12.14, 12.16, 12.17 |
| 3. Chèn trên băm; chứng minh bất biến bảng địa chỉ thùng | `s03-01` … `s03-11`, `s06-04` | 12.3 và câu băm mở rộng (`s03-11`); 12.11 (`s07-04` … `s07-05b`) | 12.6, 12.7, 12.12 |
| 4. Tính giao, hợp, hiệu bằng trộn, bitmap, danh sách đảo | `s01-09`, `s04-01` … `s04-06`, `s05-01` … `s05-07`, `s06-04` | 12.16 và câu TRỘN (`s04-06`), 12.4 (`s05-07`); 12.13, 12.15 (`s07-06` … `s07-10`) | 12.18 |
| 5. Chọn cấu trúc theo truy vấn, nêu giả thiết làm nó hỏng | `s01-10`, `s01-05`, `s02-16`, `s03-10`, `s06-01`, `s06-02`, `s06-03`, `s06-04` | 12.8 (`s06-03`) | 12.16, 12.17 |

Mọi trang nội dung phục vụ ít nhất một mục tiêu (cột "Mục tiêu" của mục 6); trang bìa, nội dung, tài liệu tham khảo là khung NT11, NT15. Không có trang nào chỉ phục vụ nội dung ngoài mục tiêu, nên không trang nào chuyển xuống ghi chú diễn giả theo NT34. Dòng 3, 4 của `s01-03` sửa theo mục tiêu 3, 4 của ghi chú (vòng 1 K7).

## 8. Câu hỏi của các mạch (NT33)

| Mạch | Trang | Câu hỏi | Phương án hay kết quả | Hiểu nhầm nhắm tới | Lời giải trên mặt trang |
|---|---|---|---|---|---|
| 1 | `s01-07` | cách nào đọc xong trước? | tìm nhị phân · quét tuyến tính · như nhau | chỉ đếm khối; coi $t_S$ cùng cỡ $t_T$ | `s01-08`: quét, 4,4 so với 12,3 ms |
| 2 | `s02-12` ▶ | khóa nào được thêm vào gốc? | Kim · Gold · Lamport · không khóa nào | lẫn chép lên với chuyển lên; khóa mới đi lên; dừng ở cha 5 con | lượt 6: Gold |
| 3 | `s03-07` ▶ | CHÈN-MỞ-RỘNG làm gì? (chèn Katz) | nhân đôi bảng · tách thùng · nối thùng tràn · chèn thẳng | thùng đầy luôn nhân đôi; cùng khoa thì tràn; quên thùng đầy | lượt 3: tách thùng, $g_j=2<g=3$ |
| 4 | `s04-03` ▶ | TRỘN($L_1$, $L_2$, $\setminus$) xuất gì? | $\{1,7\}$ · $\{2,4\}$ · $\{1,2,4,7\}$ · $\{11\}$ | $L_2\setminus L_1$; hiệu đối xứng; giao | lượt 6: $\{1,7\}$ |
| 5 | `s05-03` ▶ | Comp. Sci. hoặc Physics, và lương từ 80 000: mấy bản ghi? | một số | quên VÀ sau HOẶC | lượt 2: 3 (tên trên hình) |
| 6 | `s06-04` | năm câu tự kiểm tra | kết quả số | — | ghi chú diễn giả (NT15) |
| 7 | mỗi trang đề | "Câu hỏi (Bài tập 12.k):" | theo đề sách | — | trang "lời giải" kế tiếp |

Câu hỏi của mạch 2–5 là một bước của ví dụ chạy tay; đề hiện sẵn, lời giải hiện ở fragment kế (E9, NT33). Câu hỏi của mạch 2 và 3 đứng ở trang chạy tay thứ ba và thứ hai của mạch, không ở trang nội dung đầu (mục 12, chỗ lệch 1). Bảng mạch (mục 1) có cột "Câu hỏi của mạch / trang trả lời".

## 9. Các con số đã tính lại

Mọi số dưới đây đã tính lại từ dữ kiện của ghi chú `008bc55` và các đề xuất ghi chú ĐG1, ĐG2, ĐG4, ĐG5 đã nhận; người rà độ chính xác kiểm lại trên deck.

| Trang | Phép tính | Kết quả | Khối ghi chú |
|---|---|---|---|
| `s01-04b`, `s06-01` | $100(4+400\cdot0{,}1)$; $100\cdot20{,}5$; $100\cdot8{,}2$ | 4 400; 2 050; 820 ms | Tình huống 12.1 |
| `s01-04b` | $9(0{,}1+4)$; $2(0{,}1+4)$ | 36,9; 8,2 ms | VD 12.6, Tình huống 12.1 |
| `s01-06` | $400\cdot0{,}1+1\cdot4$; $t_S/t_T$ | 44 ms; 40 | VD 12.3 |
| `s01-08` | $4\cdot0{,}1+4$; $3\cdot0{,}1+3\cdot4$ | 4,4; 12,3 ms | VD 12.4 |
| `s02-01` | $400\cdot0{,}1+4$; $400(0{,}1+4)$; $1\,640/44$; $(t_S+t_T)/t_T$ | 44; 1 640 ms; $\approx37$; 41 | VD 12.3, §2.1 |
| `s02-02` | $t_S+b_r\,t_T$ | 44 ms | MĐ 12.7(a) |
| `s02-03` | $\lfloor\log_24\rfloor+1$; $\lfloor\log_2400\rfloor+1$ ($256\le400<512$); $9\cdot4{,}1$; $44-36{,}9$ | 3; 9; 36,9 ms; 7,1 ms | VD 12.4, MĐ 12.7(b), VD 12.6 |
| `s02-04` | $\lceil\log_210\,001\rceil\cdot4{,}1$; $3\cdot4{,}1$ | 57,4; 12,3 ms | VD 12.8 |
| `s02-09` | $4\cdot4{,}1$ | 16,4 ms | VD 12.10 |
| `s02-12`, `s02-14` | $\lceil5/2\rceil$; ghi $2+2+1$; $2\cdot3+1$ | $t=3$; $5\le7$ | VD 12.13, MĐ 12.22 |
| `s02-14` | $n=4$: chia $\lceil4/2\rceil,\lceil3/2\rceil$; $\lceil5/2\rceil,\lceil4/2\rceil$; cho phép lá 2–3 khóa, nút trong 2–4 con | 2, 2; 3, 2 | MĐ 12.17, Đ 12.13 |
| `s02-15` | $\lceil\log_{10}10^4\rceil$; $5\cdot4{,}1$; $2\cdot4{,}1$; $1+20+20^2$; $1+100+100^2$ | 4; 20,5; 8,2 ms; 421; 10 101 | VD 12.15, NX 12.20 |
| `s02-16` | nhãn a, c, d: $3+1+1$; $3+\lfloor4/2\rfloor+1$; $(4+m)4{,}1\le44$ | 5; 6; $m\le6$ (41; 45,1 ms) | MĐ 12.18, NX 12.21 |
| `s02-17` | $n=4$: $2\cdot2^{h_i-2}\cdot2$; $h_i=2,3,4$; $\lceil\log_212\rceil$; $50^3<10^6\le50^4$ | $2^{h_i}$: 4, 8, 16; 4; $h_i\le4$ | ĐL 12.19, VD 12.14 |
| `s03-02` | tổng chữ số mod 8 của 12 mã; $400\cdot1{,}2$; $10\,000/480$; $\lceil(100\,000/480)/25\rceil$ | 15151: $13\bmod8=5$; 480; 20,8; 9 | VD 12.16, 12.17 |
| `s03-06` | số mục trỏ tới [Mozart] sau lượt 5 | $2^{3-1}=4$ | VD 12.19 |
| `s03-09` | $2^{1-1},2^{2-1},2^{3-1}$ | 1, 2, 4 | Đ 12.27 |
| `s03-10` | $4+480\cdot0{,}1$ | 52 ms | NX 12.31 |
| `s04-03` | số phép so; $\cup$ | 5; $[1,2,4,7,11]$ | VD 12.20 |
| `s04-05` | $3+3-1$; $\min(3,3)$; $2\cdot4+2\cdot0{,}1$; $5\,000+5\,000$ | 5; 3; 8,2 ms; 10 000 | MĐ 12.33 (ĐG2), §4.3 |
| `s05-01` | `010000001000` AND `000000001001` | `000000001000` | VD 12.21 |
| `s05-02` | $\lceil10\,000/32\rceil$; $10\,000/8$; $64\cdot5\,000$ | 313; 1 250 byte; $320\,000>10\,000$ | MĐ 12.36, NX 12.37 |
| `s05-03` | OR; AND; bù; AND $E$ | `100101100010`; `000101000010` (3); `011111011101` (9); `011011011101` (8) | VD 12.23 |
| `s05-04` | $10^3\cdot64$ | 64 000 bit | §5.2 |
| `s05-06` | $6\cdot4/2-6/3$; $33/2-1/32$ | 10; $\approx16{,}5$ | §5.3 |
| `s06-01` | $100\cdot36{,}9$; $100\cdot4{,}1$ (thanh của hình); $(4+6)4{,}1$; $(4+7)4{,}1$ | 3 690; 410; 41; 45,1 ms | VD 12.6, 12.17, NX 12.21 |
| `s06-01` | $(109+2\,000)\cdot4{,}1$ | 8 646,9 ms | Tình huống 12.2 |
| `s06-04` | $\lfloor\log_2400\rfloor+1$; $4+\lfloor8/10\rfloor+1$; $2^{3-1}$ | 9; 5; 4 | MĐ 12.7, câu hỏi tự kiểm tra §6, Đ 12.27 |
| `s06-03` (ghi chú diễn giả) | $15\cdot4$; $60\cdot4{,}1$ | 60; 246 ms | Bài tập 12.8 |
| `s07-05` | $x\bmod8$ cho 10 khóa | 010, 011, 101, 111, 011, 001, 011, 111, 101, 111 | Bài tập 12.11 |
| `s07-07` | VÀ(Finance, S4); $2(4+0{,}1)$ | `010000001000`; 8,2 ms > 4,4 | Bài tập 12.13 |

Số của v41 không còn dùng vì ghi chú `008bc55` không có: ngưỡng 330 khối, chuỗi chia đôi $400\to\cdots\to1$, $20^2\cdot19=7\,600$, $g\ge12$ và bảng 32 KB, hòa vốn 10 khối rời, $k\le2$ khối rời và $410\,k$, $m\le5$ khi đọc lá kế, $b_{\mathrm B}>204$; mốc "tối đa 2 lần đọc rời" (ĐG3 bị bác).

## 10. Ngân sách trang và mật độ

Số đếm ước lại cho bản v2 theo cách đếm của `deck_lint.py` (mục 2): số đứng riêng ngoài bảng tính một từ, "10 000" tính hai; bảng chỉ đếm từ có chữ cái. Nhiều ước của v1 thấp hơn cách đếm này (`s03-03` 52, `s03-07` 38, các bảng cài đặt 50), nên v2 hạ chúng bằng hình thay chữ và chuyển câu giải thích xuống ghi chú diễn giả, không đổi chữ thành ký hiệu.

| Mạch | Trang | Trang có hình | Trung vị ước (trừ trang tiêu đề mạch) | Trang sát trần |
|---|---|---|---|---|
| 1 | 11 | 4 | 30 | `s01-06` 39/40, `s01-04b` 29/30, `s01-03` 58/60, `s01-10` 50/60 |
| 2 | 19 | 8 | 30 | `s02-03` 29/30, `s02-05` 29/30, `s02-06` 29/30, `s02-12` 30/30, `s02-17` 30/30, `s02-14` 40/40, `s02-15`, `s02-16` 56/60 |
| 3 | 12 | 5 | 30 | `s03-04` 30/30, `s03-07` 30/30, `s03-05` 38/40, `s03-09` 56/60, `s03-10` 58/60 |
| 4 | 7 | 1 | 40 | `s04-01` 40/40, `s04-02` 40/40, `s04-03` 30/30, `s04-05` 56/60 |
| 5 | 8 | 4 | 30 | `s05-02` 40/40, `s05-05` 40/40, `s05-03` 30/30, `s05-06` 30/30 |
| 6 | 7 | 1 | 45 | `s06-01` 30/30, `s06-02` 60/60 |
| 7 | 14 | 5 | 40 | `s07-04` 55/60, `s07-08` 55/60 |

Trung vị ước của phần giảng: 30 (30 trong 58 trang tính có số ≤ 30); cả deck kể recitation: 30 (36 trong 71). Hai trung vị đều sát mức NT17 (≤ 30), nên người viết deck đo bằng `deck_lint.py` ngay sau bản nháp; nếu trung vị vượt 30, hạ trước hết các trang 31–40 không có hình (`s02-07` 34, `s02-10` 34, `s04-04` 38, `s06-04` 38) bằng cách chuyển câu giải thích sang ghi chú diễn giả.

**Mật độ trang listing** (quy tắc tạm, mục 2): mười một trang listing đều đạt (bảng ở mục 4): cột dài nhất 14 dòng (`s04-02`), thủ tục dài nhất 14 dòng; chữ ngoài `<pre>` ≤ 40 ở mọi trang; không trang nào thu cỡ chữ.

**Số trang:** 64 + 14, không tách trang (điều phối viên, 2026-12-22). Hai nguy cơ của v1 xử lý trong trang: `s02-12` dùng hàng trạng thái dưới cây (lớp 2 và 3 dùng chung một hàng nếu thiếu chỗ); `s03-02` chuyển câu "100 000 bản ghi …" và dòng "Không tràn" xuống ghi chú diễn giả, ba trường hợp chi phí ở dòng hiển thị.

## 11. Ngoại lệ `deck_lint.py` dự kiến (NT28)

- `fragment` trên mười một trang ▶ (`data-handrun="true"`), gồm `s03-04` (một lượt TRA-BẢNG) và `s07-09b` của recitation: bước 6 của NT-DSFA-14 (quyết định điều phối 2026-12-22 cho `s07-09b`). Công cụ hiện báo mọi `fragment`; cần cấu hình bỏ qua trang có `data-handrun` (mục 14 N4).
- `SYLL40` ở bảng trần 60 mà công cụ không nhận theo tiêu đề: bảng chi phí NT-DSFA-7 (`s02-15`, `s02-16`, `s03-10`, `s04-05` bảng đánh giá), bảng so sánh (`s03-09` thủ tục × bất biến), bảng ứng dụng (`s01-10`). `s04-01` không còn trong danh sách (về trần 40).
- Listing: chữ trong `<pre>` không được đếm (dòng 312 của `deck_lint.py`); quy tắc tạm "Mật độ trang listing" (mục 2) cần công cụ kiểm số dòng mỗi cột ≤ 14 và mỗi thủ tục ≤ 20 (mục 14 N8).
- `SVGLABEL5` ở nhãn "TÌM-NHỊ-PHÂN-KHỐI: không có" (`s02-05`, 7 âm tiết, đã tính vào số đếm của trang).
- `STRUCT` "bìa không có ID LNN-1-01" (P7 dùng `lec12-s01-01`); `STRUCT` "mạch cuối không tên Tổng kết", "trang cuối không tên Tài liệu tham khảo" (recitation sau Tổng kết, NT-DSFA-10); số mạch 7 khi đếm recitation.
- `NOTECOPY` ở `s01-04` nếu tên mạch trùng tên mục `##` của ghi chú (tên mạch, không phải câu chép, NT4).
- `NOTES150` ở trang tính đúng và lời giải có ghi chú diễn giả dưới 250 âm tiết.

## 12. Chỗ lệch có chủ đích

1. **Một ví dụ mỗi mạch (NT23) và chạy tay mỗi listing (NT-DSFA-14):** mạch 2 có ba trang chạy tay (TÌM-NHỊ-PHÂN-KHỐI, TÌM và TÌM-KHOẢNG, CHÈN), mạch 3 có ba (băm tĩnh, TRA-BẢNG, chuỗi chèn). Quy tắc học phần đứng trên tệp chung; ví dụ chính của mạch (in đủ mọi bước để tự tính lại) là: mạch 2 chèn Lamport, mạch 3 chuỗi Einstein–Katz, mạch 4 VD 12.20, mạch 5 VD 12.23. Các trang chạy tay khác cũng in đủ bước. Câu hỏi của mạch 2, 3 đặt ở trang chạy tay của ví dụ chính, không ở trang nội dung đầu của mạch (mục 14 N7).
2. **Băm mở rộng có vòng đầy đủ** (cài đặt `s03-08`, bất biến `s03-09`) dù là cải tiến: ghi chú có §3.3 riêng cho cài đặt và tính đúng, và mục tiêu 3 đòi chứng minh bất biến.
3. **Năm tính chất ở `s04-01`:** kế hoạch ghi bốn (Q1–Q4); ghi chú §4.1 có năm.
4. **Một bảng tổng kết (`s06-02`)** thay hai bảng bắt buộc của `CLAUDE.md` (bảng `Kết quả | Giả thiết | Công thức` và bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`): năm cột `Truy vấn | Cấu trúc | Chi phí | Giả thiết | takes` theo đúng các hàng của bảng §6 ghi chú; tiết kiệm một trang cho ngân sách 64. Không thêm cây quyết định (điều phối 2026-12-22).
5. **Bỏ số không có trong ghi chú** (mục 9, đoạn cuối).
6. **Bảng vết của VD 12.4 chuyển từ `s01-08` sang `s02-03`,** nay mang trên hình hiện dần (bảng vết kèm hình vượt trần 30).
7. **Bài tập 12.8 (`s06-03`) chỉ đề:** trang Tổng kết không đưa nội dung mới (NT15), lời giải ở ghi chú diễn giả và `exercises.md`.
8. **Hình của mạch 4 ở trang chạy tay `s04-03`;** `s04-05` là bảng đánh giá không hình, vì bất biến ba phần cùng chi phí và bộ nhớ không vừa trần 30 của trang có hình.
9. **`s01-10` năm hàng** thay sáu: hàng "khóa chính tự tạo chỉ mục" gộp vào hàng B+-Tree.
10. **K-TRONG-Q chỉ ở recitation** (Bài tập 12.15), dù là thuật toán của ghi chú §5.3: giữ ngân sách 64 và tên mạch 5 (điều phối 2026-12-22).
11. **Kế hoạch H8:** thứ tự (a) HOẶC, (b) VÀ, (c) KHÔNG theo VD 12.23, sửa ánh xạ sai của kế hoạch.
12. **Dòng "Trực quan." về $g_j<g$ và $g_j=g$ ở `s03-05`,** không ở `s03-04` như bản phân loại vòng 1 (M3-1): `s03-04` đã ở trần 30 với định nghĩa ba thuật ngữ; dòng này đứng cạnh nhánh `nếu gⱼ = g` của listing.
13. **Nhãn "8 mục, 5 thùng" ở `s03-07`,** không "8 mục, 6 thùng" (M3-8): lúc chèn Brandt có 5 thùng; thùng thứ sáu xuất hiện khi chèn Kim, chỉ ở ghi chú diễn giả.
14. **Không hình bậc thang ở `s05-06`** (G12, M5-8, điều kiện "nếu ≤ 30"): trang đã ở trần 30, và $D$ của ví dụ dài 2, 3, 3.
15. **Không hình `chapter-structure` ở `s01-05`** (G1, điều kiện "bỏ nếu > 30").
16. **Câu ý tưởng ở tiêu đề dạng câu** (`s02-06`, `s05-01`, `s05-05`; E1 = B), vì nhãn "Ý tưởng" không có trong danh sách nhãn và trang có hình đã sát trần.
17. **Câu "B+-Tree bậc 6, 20 khóa" của `s06-04` bỏ** để nhận câu §6(b) và câu băm mở rộng (M6-7) trong trần 40.

## 13. Đề xuất sửa ghi chú (NT3)

1. **Thuật toán 12.24 (giữ từ R12, B1):** ghi lý do TRA-BĂM-TĨNH đọc cả chuỗi tràn (khóa không duy nhất có thể nằm ở nhiều khối của chuỗi; với khóa chính có thể dừng ở bản ghi đầu). Deck nêu ý này ở ghi chú diễn giả `s03-01`.
2. **Đoạn sau Nhận xét 12.26 (giữ từ đề xuất ghi chú 2 cũ):** "mỗi thùng chứa kỳ vọng 208,3 bản ghi, tức chuỗi dài 9 khối" ghép tải kỳ vọng với độ dài chuỗi; đề xuất "chuỗi dài kỳ vọng khoảng $\lceil208{,}3/25\rceil=9$ khối khi băm đều".
3. **Tình huống 12.1 (mới, nhẹ):** thanh 3 690 ms (tìm nhị phân) và 410 ms (băm không tràn) của hình `throughput-bars` là $100\cdot36{,}9$ và $100\cdot4{,}1$; ghi chú chỉ có ba dòng 4 400, 2 050, 820. Đề xuất thêm hai dòng vào Tình huống 12.1, hoặc bỏ hai thanh khỏi hình nếu tác giả muốn hình chỉ mang số của ghi chú. Làn 36,9 ms của `s01-04b` cũng thuộc đề xuất này.

**Đề xuất của vòng rà 1 (bản phân loại §11):**

- **ĐG1 (đã nhận):** TL 12.40, bước *lấy ra*: "trong khi heap khác rỗng và đỉnh heap có định danh $u$". Deck: listing `s07-09`.
- **ĐG2 (đã nhận):** MĐ 12.33: ít nhất $\min(\lvert L_1\rvert,\lvert L_2\rvert)$, nhiều nhất $\lvert L_1\rvert+\lvert L_2\rvert-1$ phép so sánh, đạt ở VD 12.20; hai chỉ số ngoài kết quả. Deck: `s04-05`.
- **ĐG3 (bị bác):** mốc "tối đa 2 lần đọc rời" ở Tình huống 12.1. Deck không dùng.
- **ĐG4 (đã nhận):** MĐ 12.22: chèn không tách ghi 1 nút. Deck: `s02-14`.
- **ĐG5 (đã nhận):** §5.3: đòi đủ $q$ từ thì quá ít tài liệu, một từ thì quá nhiều. Deck: `s05-05`.

## 14. Đề xuất chờ tác giả

**Giữ (còn hiệu lực sau khi dựng lại):**

- **B1/R12.** Dừng sớm của TRA-BĂM-TĨNH theo khóa chính, và lý do đọc cả chuỗi (mục 13 mục 1).
- **R3.** Bài giảng không có ví dụ chạy TẠO-GỐC-MỚI (Lamport dừng ở gốc 3 con); lần chạy duy nhất ở recitation `s07-02b` (chèn 31). Tác giả chọn: giữ, hay đổi ví dụ chính của mạch 2.
- **Đề xuất ghi chú 2 cũ.** Câu "chuỗi dài 9 khối" (mục 13 mục 2).
- **R7.** Miễn "Từ lý thuyết đến thuật toán" cho mạch "Tổng kết", như đã miễn "Hiểu trực quan thuật toán".
- **R6/R26.** Cột "vì sao đúng" cho bảng tổng kết: bảng `s06-02` có cột giả thiết, chưa có cột lý do đúng (không vừa trần 60).
- **R28 (gồm R16, R21).** Recitation: sợi chỉ "đọc đĩa" ở `s07-00`, `s07-10`; dữ liệu ngoài đề (NT24) ở câu (c) của 12.13 và $q=100$.
- **A11/A7.** Các đề xuất vướng NT26, NT-DSFA-12, NT25 và trần hình 30 (FIG30) của giai đoạn 2, chưa có quyết định.

**Mới:**

- **N2. Miễn tiêu chí cho mạch 1 lớn hơn:** mạch 1 nay có hai bài toán, ví dụ và bảng ứng dụng (11 trang); ba tiêu chí đã miễn cho khung NT11 vẫn áp dụng, nhưng người rà có thể chấm "Liên kết ví dụ–toán" trên `s01-06` … `s01-09`.
- **N3. Bài tập 12.8 chỉ đề** ở `s06-03` (mục 12 mục 7).
- **N4. Công cụ và CSS cho fragment:** `deck_lint.py` bỏ qua `fragment` trên trang `data-handrun="true"`; lớp `.handrun-stack` trong `lecture-course.css` (phạm vi `.lecture-12`, hay chung cho Bài 13 trở đi).
- **N5. Rà soát chạy lại từ lượt 1** cho storyboard và từng mạch (mục 0 mục 11).
- **N7. Câu hỏi của mạch 2, 3 ở trang chạy tay** và nhiều trang chạy tay trong một mạch (mục 12 mục 1).
- **N8. Xác nhận quy tắc tạm "Mật độ trang listing"** (NT-DSFA-14; mục 2) và kiểm số dòng listing trong `deck_lint.py`.
- **K8. K-TRONG-Q chỉ ở recitation; tên mạch 5 "Chỉ mục bitmap và chỉ mục đảo" khác `## 5` của ghi chú.** Điều phối viên đã quyết giữ như vậy (2026-12-22); ghi lại để tác giả xem khi duyệt.

**Đã quyết ở vòng rà 1 (điều phối viên, 2026-12-22):** N1 (giữ 64 trang, không tách: `s02-12`, `s03-02`, `s03-02b`, `s04-05b`, `s06-01b`, `s02-19` không thêm); fragment cho trang chạy tay của recitation (`s07-09b`, `data-handrun`); bảng tổng kết giữ, không cây chọn cấu trúc; ĐG1, ĐG2, ĐG4, ĐG5 nhận, ĐG3 bác; N6 đóng (bảng thuật ngữ mục 3 đã ghi danh sách giữ tiếng Anh và lý do; `outline.md` theo khi tác giả duyệt).

**Bỏ (bản dựng lại hay ghi chú `008bc55` đã giải quyết):** R1, R19, C0, R17, R25 (cơ chế chỉ mục ở mạch 1: nay có bài toán, ví dụ, ứng dụng và chạy tay ở mạch 2); R2 (mốc 10 ms trên `s03-07` cũ); R4 (hình vướng trần, các hình đổi); R5 (dữ liệu ngoài ghi chú, mục 9); R8 (`s07-08` thay "Nhắc lại:"); R9, R11, R22, A4 (từ khóa hiếm: §5.2 và NX 12.37 của ghi chú); R10 (giả thiết của NX 12.21 đã sửa); R13 (lối sang Bài tập 12.15); R14, R18 ($g\ge12$ và các số suy ra, bỏ); R15; R20 (trang Verdi `s03-14` bỏ, Verdi ở `s02-05`); R23 (điều kiện tràn: (I3) và NX 12.26); R24 (`s07-09b` viết lại); R27 (kế hoạch phân cụm: trang `s06-03`, `s06-05` cũ bỏ); đề xuất ghi chú 1 cũ (mỗi khối một lần định vị, nay ở VD 12.4); các mục A1, A2, A3, A5, A6, A10, A12; mục B 2–7 của vòng 1 giai đoạn 2; các bảng điểm vòng và bảng "Còn thiếu sau sáu lượt" của giai đoạn 2 (lưu trong git và `review-log.md`); các mục đã quyết của giai đoạn 2 (Q-P5, trần số trang, E1–E5).

## 15. Nhật ký thay đổi

- **2026-12-22, giai đoạn 3:** viết lại toàn bộ theo NT-DSFA-14, VP-DSFA-10 và ghi chú `008bc55`, trên kế hoạch `ke-hoach-cau-truc-v2.md` mục 5: bảy mạch (11, 19, 12, 7, 8, 7 trang giảng; 14 trang recitation); 11 nhóm listing; 10 trang chạy tay có fragment; 3 trang cài đặt; bảng ứng dụng; bản đồ mục tiêu; mục 14 rút gọn. Bản giai đoạn 2 ở scratchpad `storyboard-before-gd3-rewrite.md` và trong git.
- **2026-12-22, v2 sau vòng rà 1:** áp V1–V33 của `gd3-storyboard-triage-v1.md` và sáu quyết định của điều phối viên (đầu tệp). Số trang giữ 64 + 14; trang ▶ 11 (thêm `s03-04`); `s02-17` đứng trước `s02-15`; hình mới `instructor-ids-blocks`, `merge-run`, `bitmap-grid`, `inverted-index`, `extendable-hash-depths-run`; hình bỏ `extendable-hash-proof`, `merge-invariant`; mặt trang đủ cho mười bốn trang recitation; số đếm ước lại theo `deck_lint.py`; chỗ lệch mới 12–17 ở mục 12. Bản v1 ở scratchpad `storyboard.frozen-gd3-v1.md`.
