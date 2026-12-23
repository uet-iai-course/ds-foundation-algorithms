# Storyboard Bài 04 — PageRank theo chủ đề, liên kết rác và HITS (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 04 (3 251 dòng, theo bộ quy tắc trước NT34); bản cũ còn trong lịch sử git. Deck dựng lại từ ghi chú; deck cũ (72 trang) chỉ dùng để tham khảo hình, không giữ mặt trang.

- **Deck:** `2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html` (viết lại toàn bộ ở bước dựng deck).
- **Nguồn nội dung (P1):** `materials/lec-04/lecture-note.md` (commit b4c07e7, 16 954 từ theo `wc -w`); `materials/lec-04/exercises.md` (commit a5b51ce; Bài tập 04.6–04.11); gói mã `materials/lec-04/code/` (`pagerank_chu_de.py`, `lien_ket_rac.py`, `hits.py`, `do_thi.py`, `diem_co_dinh.py`, `ham_bai_03.py`, `check_practice.py`). Ghi chú là chuẩn; MMDS 3e Chương 5 (§5.3–5.5) và slide MMDS/CS246 chỉ để đối chiếu.
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md`: NT-DSFA-14 (trình tự mười bước, listing, chạy tay bằng fragment), NT-DSFA-16 (72 + 14 trang, tối đa 8 mạch, không mã trên trang), NT-DSFA-7, -8, -10, -12, VP-DSFA-1, -4, -9, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25. Trần mật độ lấy theo `deck_lint.py` (40; 30 khi có hình; 60 cho tiêu đề `CAP60_TITLE` và đề bài tập), không ngoại lệ, kể cả trang "Tính đúng:".
- **Kế hoạch gốc:** `planning/lec-04/outline.md` §4.3 (bảy mạch, 68 + 12 trang), §5 (thuật ngữ), §11.4 (hình H1–H15), §12–§14. Chỗ storyboard lệch kế hoạch ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại bằng gói mã (mục 9). Bản vòng 2 (2026-12-23) sửa theo bảng phân loại vòng 1 đã duyệt; năm tác tử sửa mạch (Opus 5.5, `high`) viết từng mạch, tác tử viết storyboard ghép, đo và viết các mục chung (mục 16).

## 0. Tóm tắt quyết định

**Câu hỏi trung tâm** (`s01-05`, chép đúng ghi chú): "ngoài một điểm PageRank chung, liên kết giữa các trang còn cho những điểm xếp hạng nào?"; ba câu con trên mặt trang: "Điểm theo chủ đề?", "Điểm chống rác?", "Hai điểm mỗi trang?"; `s07-03` chép lại đúng câu này.

1. **Tám mạch theo bố cục NT-DSFA-14 (NT-DSFA-16(d): tối đa 8):** 1 Mở đầu (khung NT11 cộng ba bài toán, mỗi bài một ví dụ có số, một bảng ứng dụng chung); 2 Xếp hạng theo chủ đề: PageRank theo chủ đề (thuật toán chính, vòng đầy đủ); 3 Ghép các véc-tơ chủ đề tính trước (cải tiến, vòng ngắn); 4 Phát hiện liên kết rác: TrustRank (thuật toán chính); 5 Khối lượng rác (cải tiến, vòng ngắn); 6 Xếp hạng theo hai vai trò: HITS (thuật toán chính); 7 Tổng kết; 8 Bài tập trên lớp.
2. **Số trang: 71 + 12** (trần 72 + 14). Mạch 1: 12; mạch 2: 11; mạch 3: 9; mạch 4: 12; mạch 5: 8; mạch 6: 12; mạch 7: 7; mạch 8 (recitation): 12. Thời lượng 120 + 60 phút (mục 10).
3. **Bài toán, thuật toán chính, cải tiến:**
   - xếp hạng theo chủ đề: cách làm thô là lưu một véc-tơ cho mỗi người dùng ($8\cdot10^{18}$ byte, mạch 1); thuật toán chính PAGERANK-THEO-CHỦ-ĐỀ (MỘT-VÒNG-THEO-CHỦ-ĐỀ); cải tiến TRẢ-LỜI-TRUY-VẤN trên $k$ véc-tơ tính trước (Mệnh đề 04.8);
   - liên kết rác: cách làm thô là PageRank đều, bị cụm thao túng khuếch đại (Hệ quả 04.13); thuật toán chính TRUSTRANK; cải tiến KHỐI-LƯỢNG-RÁC;
   - hai vai trò: thuật toán chính HITS (LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM, CHUẨN-HÓA-MAX, ĐỘ-THAY-ĐỔI-MAX); không có cải tiến trong deck (tốc độ hội tụ ở mục Đọc thêm của ghi chú, không lên deck).
4. **Listing (NT-DSFA-14 bước 6):** năm thuật toán của ghi chú (04.4, 04.9, 04.16, 04.20, 04.24) mỗi cái một listing, tên viết hoa và nhãn bước in nghiêng trùng khối thuật toán của ghi chú và trùng tên hàm của gói (`pagerank_theo_chu_de`, `mot_vong_theo_chu_de`, `trustrank`, `khoi_luong_rac`, `hits`, `luot_uy_tin`, `luot_trung_tam`, `chuan_hoa_max`, `do_thay_doi_max`). Mỗi cột `<pre>` ≤ 13 dòng, mỗi dòng ≤ 40 ký tự (mục 4). Listing TRẢ-LỜI-TRUY-VẤN đứng sau một vòng tính trước không tên (T4).
5. **Ví dụ chạy tay (▶):** 6 trang, mỗi ví dụ ngay sau listing của nó: `s02-05` (Ví dụ 04.4), `s03-06` (Ví dụ 04.7), `s04-06` (Ví dụ 04.10), `s05-04` (Ví dụ 04.12), `s06-05` và `s06-06` (Ví dụ 04.13, vòng 1 và vòng 2). Dữ liệu chỉ lấy từ ghi chú: đồ thị bốn trang (MMDS Hình 5.1 và 5.15), đồ thị bảy trang (bốn trang cộng cụm Y, P₁, P₂), đồ thị năm trang (MMDS Hình 5.18). Ngoài sáu trang này, `s01-09`, `s01-11` (mạch mở đầu) và `s07-04` (Tổng kết) cũng mang `data-handrun="true"` vì hiện từng bước một ví dụ hay một lời giải (NT-DSFA-16(c)).
6. **Cài đặt (bước 7) và đánh giá (bước 8):** ba trang "Cài đặt PageRank theo chủ đề" (`s02-06`), "Cài đặt TrustRank" (`s04-07`), "Cài đặt HITS" (`s06-07`), lấy từ §2.3, §4.3, §6.3 của ghi chú và mã gói; không mã Python trên mặt trang (NT-DSFA-16(e)). TrustRank có trang "Đánh giá TrustRank" riêng (`s04-08`: bất biến, thời gian, bộ nhớ, số vòng). Hai cải tiến (mạch 3, 5) đi vòng ngắn, không có trang cài đặt.
7. **Ứng dụng (bước 3):** một bảng `s01-12` cột `Bài toán | Hệ thống | Vai trò`, mỗi bài toán một hệ thống có nguồn ở ghi chú diễn giả và trang "Tài liệu tham khảo": Pinterest Pixie (xếp hạng theo chủ đề, Eksombatchai và cộng sự 2018), Google Search (chính sách liên kết rác, Google Search Central), Twitter WTF (hai vai trò, Gupta và cộng sự 2013). AltaVista và Yahoo! (dữ liệu đánh giá của Gyöngyi 2004, 2006) và NetworkX chỉ ở ghi chú diễn giả. Bảng chung thay cho một trang ứng dụng sau mỗi ví dụ (T8, lý do ở mục 12).
8. **Câu hỏi của mạch (NT33):** mạch 1 `s01-09` (trang đứng đầu đồ thị bảy trang; lời giải ở fragment); mạch 2 ▶ `s02-05` (điểm của A sau vòng 1; lời giải ở fragment); mạch 3 `s03-03` (ô dấu hỏi khi bù nút cụt theo $v$, ba phương án; lời giải `s03-04`); mạch 4 `s04-09` (cách nào tăng được $y_\rho$; lời giải `s04-10`); mạch 5 ▶ `s05-04` (ngưỡng $s>0$ bắt trang nào; lời giải ở fragment cuối); mạch 6 ▶ `s06-05` ($h_{\mathrm C}$ qua các vòng; lời giải ở fragment cuối của ▶ `s06-06`); mạch 7 `s07-05` (câu hỏi tự kiểm tra, NT15); recitation mỗi bài một "Câu hỏi (Bài tập 04.k):".
9. **Ví dụ của mạch (NT23), đúng một ví dụ tính tay mỗi mạch:** mạch 1 đồ thị bảy trang (`s01-09`; hai ví dụ bốn trang và năm trang chỉ để kết quả trên hình và bảng); mạch 2 Ví dụ 04.4; mạch 3 Ví dụ 04.7; mạch 4 Ví dụ 04.10; mạch 5 Ví dụ 04.12; mạch 6 Ví dụ 04.13; mạch 7 bài tập tổng hợp (câu hỏi ôn cuối chương, câu 1). Ví dụ khác (04.5, 04.6, 04.8, 04.9, 04.11, 04.14, 04.15) để lại một dòng kết quả hay vào ghi chú diễn giả.
10. **Bài tập cuối mạch (bước 10):** 04.1 (`s02-10`), 04.2 (`s03-08`), 04.3 (`s04-11`), 04.4 (`s05-07`), 04.5 (`s06-11`) chỉ đề trên mặt trang, không dòng nguồn (NT-DSFA-8), lời giải ở ghi chú diễn giả; 04.10, 04.11 (thực hành) ở câu bài tập về nhà của `s07-06`; 04.6–04.9 là recitation (mạch 8).
11. **VP-DSFA-10:** tên tiếng Việt đứng trước, tiếng Anh trong ngoặc ở lần đầu trên mặt trang hay trên nhãn hình (mục 3); giữ nguyên tên riêng PageRank, TrustRank, HITS; dấu thập phân phẩy.
12. **Mật độ (đo bằng bộ mô phỏng `deck_lint.py`, mục 10):** 75 trang được đếm (bỏ bìa và 7 trang tiêu đề mạch); trung vị **30** (vòng 3, đúng trần NT17 của deck); **0 trang vượt trần** của công cụ; 35 trang có hình, trung vị 28. Số đếm ghi ở mỗi trang là số đo, không phải số ước tay. Trung vị đã ở trần: mọi chữ thêm khi dựng deck phải kèm phần bù.
13. **Hình:** 35 hình mới `*-slide.svg` trong `img/lec-04/` (mục 5; chưa vẽ ở bước này), không hình dùng lại; 35 trang có hình; mọi mạch, kể cả Tổng kết, có ít nhất một hình (NT29). Hình mới gồm bản đồ chương (`s01-04`) và bản có câu hỏi trung tâm, nhãn "vì sao cần", nhãn ý tưởng, ký hiệu, mũi tên gọi và giả thiết ở đáy cột (`s07-03`, không lộ lời giải của `s07-04`); đồ thị bốn trang có mũi tên dịch chuyển; người kẹt ở C (`s03-04`); ba phương án lưu (hai bản); nhóm người lướt; hai pha; cụm ba nguồn điểm; thanh phân rã điểm của Y; tin cậy trên đồ thị bảy trang; trục số TrustRank; cột PageRank/TrustRank; hai trục ngưỡng; HITS vòng 1 và vòng 2; sai số HITS; ba hình lời giải và chuỗi có khuyên của recitation. Không hình nào mang số hình MMDS hay nhãn (a)/(b)/(c) trong `<title>`.
14. **Màu (NT32):** `\tA` phần dịch chuyển, `\tB` phần đi theo liên kết và đóng góp từ ngoài, `\tD` số trang hỗ trợ $m$ và phần vào trang hỗ trợ; chỉ tô trên trang có hình mang cùng đại lượng: `s02-03`, `s04-01`, `s04-02` (mục 2); `\tC` (bù nút cụt) không dùng.
15. **Rà soát kế tiếp:** vòng 3 của `codex_review.py` trên storyboard (toàn bài, rồi từng `### Mạch k`, `--prev` là báo cáo vòng 2), bảy tiêu chí và điều kiện dừng; mạch 1 miễn ba tiêu chí, mạch 7 miễn "Hiểu trực quan thuật toán".

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trên "Nội dung": "Ba bài toán xếp hạng liên kết") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung (danh sách và bản đồ chương), vấn đề trung tâm; ba bài toán (đầu vào, đầu ra, giới hạn), mỗi bài một ví dụ có số; bảng ứng dụng | Bài 03: $F$, $\bar M$, PAGERANK, $4n+\ell$, Định lý 03.15 | $8\cdot10^{18}$ byte cho mỗi người dùng; Y đứng đầu với $9/29\approx0{,}310$, gấp 3 lần A; trang danh mục có hai vai trò | đặt ba câu hỏi con: điểm theo chủ đề, điểm chống rác, hai điểm cho mỗi trang | §1, Mục tiêu, Tiên quyết; `topic-01` đến `-04` | không (bìa) | 12 | 15 | `s01-09`: trang nào đứng đầu? / fragment cùng trang |
| 2 | Xếp hạng theo chủ đề: PageRank theo chủ đề | thuật toán | định nghĩa $F_v$; tính chất giữ phân phối (một trang); ý tưởng so với Thuật toán 03.12; listing; chạy tay; cài đặt; tính đúng; hội tụ; chi phí; Bài tập 04.1 | $8\cdot10^{18}$ byte; $F$ của Bài 03 | $r^*_v=(9/35,59/210,19/105,59/210)$; $5n+\ell$ mỗi vòng; $\le2\beta^t$; $1{,}3\cdot10^{12}$ phép toán mỗi truy vấn | trả lời "điểm theo chủ đề" cho một $v$ | §2; `topic-05` đến `-09` | `s02-00` | 11 | 25 | ▶ `s02-05`: A sau vòng 1 / fragment cùng trang |
| 3 | Ghép các véc-tơ chủ đề tính trước | thuật toán (cải tiến) | ba phương án lưu và tính; tính tuyến tính; phản ví dụ; listing có vòng tính trước; chạy tay; chi phí; Bài tập 04.2 | $r^*_v$ và chi phí của mạch 2 | $g=(3/10,13/60,4/15,13/60)$; tính trước $2{,}06\cdot10^{13}$, $1{,}28\cdot10^{11}$ byte; truy vấn 31 000 phép toán | trả lời "điểm theo chủ đề" cho mọi truy vấn với chi phí chịu được | §3; `topic-10` đến `-12` | `s03-00` | 9 | 12 | `s03-03`: ô dấu hỏi khi bù theo $v$ / `s03-04` |
| 4 | Phát hiện liên kết rác: TrustRank | thuật toán | cụm thao túng, ba nguồn điểm và hệ số khuếch đại; trang không tới được có điểm 0; tập tin cậy; listing; chạy tay; cài đặt; đánh giá; TrustRank của trang đích; giới hạn ngưỡng; Bài tập 04.3 | Y $0{,}310$ (mạch 1); PAGERANK-THEO-CHỦ-ĐỀ (mạch 2) | $y=x/(1-\beta^2)+\dots$; $\rho$ của bảy trang, Y $38/261$; $y_\rho$ không phụ thuộc $m$; ngưỡng 0,16 bắt cụm Y, P₁, P₂ cùng A, C | trả lời một nửa "điểm chống rác": điểm tin cậy | §4; `topic-13` đến `-17` | `s04-00` | 12 | 22 | `s04-09`: cách nào tăng được $y_\rho$ / `s04-10` |
| 5 | Khối lượng rác | thuật toán (cải tiến) | TrustRank thấp chưa chắc là rác (ý tưởng); định nghĩa $s_i$; listing; chạy tay; ngưỡng $s>0$; giả thiết cách ly bị vi phạm; Bài tập 04.4 | $r^*$ (Ví dụ 04.2), $\rho$ (mạch 4); ngưỡng TrustRank bắt cả A, C | $s$ của bảy trang; $s>0$ đúng Y, P₁, P₂; $K(9n+2\ell)+2n$ | trả lời nửa còn lại: trang có điểm chủ yếu từ rác | §5, Tình huống 04.3; `topic-18`, `-25` | `s05-00` | 8 | 12 | ▶ `s05-04`: ngưỡng $s>0$ bắt trang nào / fragment cuối |
| 6 | Xếp hạng theo hai vai trò: HITS | thuật toán | phép lặp không chia tăng 6, 29, 139; định nghĩa $L$, $N$, $(a,h)$; ý tưởng so với Thuật toán 03.6; listing; chạy tay hai vòng; cài đặt; tính đúng; giới hạn; chi phí; Bài tập 04.5 | trang danh mục (mạch 1); MỘT-VÒNG, ĐỘ-THAY-ĐỔI (Bài 03) | $a^2$, $h^2$; $h^*\approx(1;0{,}358;0;0{,}717;0)$; $8n+2\ell$ | trả lời "hai điểm cho mỗi trang" | §6; `topic-19` đến `-23` | `s06-00` | 12 | 24 | ▶ `s06-05`: $h_{\mathrm C}$ qua các vòng / fragment cuối của ▶ `s06-06` |
| 7 | Tổng kết | tổng kết | bảng kết quả; bảng thuật toán; vấn đề trung tâm trên bản đồ chương; bài tập tổng hợp; câu hỏi tự kiểm tra; tài liệu tham khảo | đầu ra mạch 1–6 | chọn phương pháp theo đầu ra; giả thiết không được bỏ | trả lời có điều kiện | Tóm tắt, Tình huống 04.1–04.2; `topic-26`, `-25` | `s07-00` | 7 | 10 | `s07-05` (NT15) |
| 8 | Bài tập trên lớp | thực hành (recitation) | Bài tập 04.6–04.9 (MMDS 5.4.1(a), (c), (b); 5.5.2) | Hệ quả 04.13 (mạch 4); Định lý 04.28 (mạch 6) | ba hệ số của $x$: 1; $460/171$; $\to1$; $h^*=(1,0,\dots,0)$ | luyện mục tiêu 3 và 5 | `exercises.md` | `s08-00` | 12 | 60 | mỗi bài một "Câu hỏi (Bài tập 04.k):" |

Tổng: 71 trang bài giảng (120 phút) + 12 trang recitation (60 phút) = 83 trang.

**Liên kết giữa các mạch:**

- 1 → 2: lưu một véc-tơ cho mỗi người dùng tốn $8\cdot10^{18}$ byte, nên cần tính $r^*_v$ theo yêu cầu; mạch 2 nhận $F$ và PAGERANK của Bài 03, chỉ đổi phần dịch chuyển.
- 2 → 3: một lần tính $r^*_v$ tốn $86(5n+\ell)\approx1{,}3\cdot10^{12}$ phép toán, quá chậm khi người dùng đang chờ; mạch 3 dùng tính tuyến tính để ghép $k$ véc-tơ tính trước.
- 2 → 4: TrustRank là PageRank theo chủ đề với $S=T$, tập các trang đã kiểm; mạch 4 gọi lại PAGERANK-THEO-CHỦ-ĐỀ với $v=v_T$.
- 4 → 5: ngưỡng TrustRank 0,16 bắt cụm Y, P₁, P₂ nhưng cũng bắt A, C (Ví dụ 04.11); mạch 5 so TrustRank với PageRank của chính trang.
- 5 → 6: ba phương pháp trên cho mỗi trang một điểm; trang danh mục của mạch 1 cần hai điểm. Mạch 6 tách hai vai trò, vẫn dùng phép lặp có đo thay đổi.
- 6 → 7: bốn thuật toán, ba loại đầu ra; mạch 7 so chúng trên hai bảng và trả lời câu hỏi trung tâm trên bản đồ chương.
- 7 → 8: recitation luyện mục tiêu 3 (ba biến thể cụm) và mục tiêu 5 (giới hạn HITS).

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="04">`, lớp gốc `course-deck lecture-04`; không `<style>`. `data-slide-id` dạng `lec04-sKK-mm`; trang tiêu đề mạch `lec04-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 04".
- **Fragment:** chỉ trên các trang mang `data-handrun="true"`: sáu trang ▶ (`s02-05`, `s03-06`, `s04-06`, `s05-04`, `s06-05`, `s06-06`) và ba trang hiện từng bước theo NT-DSFA-16(c) (`s01-09`, `s01-11` của mạch mở đầu, `s07-04` của Tổng kết). `deck_lint.py` (`fragments: handrun-only`) chấp nhận cả chín trang, nên không cần ngoại lệ.
  - mỗi fragment là một bước, gọi theo nhãn bước in nghiêng của ghi chú (*khởi tạo*, *một vòng*, *chia điểm*, *dịch chuyển*, *đo thay đổi*, *dừng*, *ghép*, *xếp hạng*, *tập tin cậy*, *lan tin cậy*, *PageRank*, *TrustRank*, *so sánh*, *lượt uy tín*, *lượt trung tâm*, *chuẩn hóa*);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu, không dùng bốn màu `term-a` … `term-d`;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện; khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình hiện dần dùng `figure.handrun-stack` (các lớp SVG cùng viewBox chồng lên nhau, mỗi lớp một fragment) ở `s01-09`, `s01-11`, `s02-05`, `s04-06`, `s06-05`, `s06-06`; dòng chữ hay hàng bảng và lớp hình đi cùng mang chung `data-fragment-index` (`s01-09`, `s01-11`: 3 lượt; `s02-05`: lớp 1, 2, 3 đi cùng fragment 1, 2, 5; `s06-05`: 4 lượt; `s06-06`: 6 lượt, hàng $h^1$ hiện sẵn; `s07-04`: 3 ô lời giải, mỗi ô kèm số lý do, fragment đặt trên `td` (deck_lint chỉ đòi `data-handrun`); `s03-06`: bảng $R$ hiện sẵn, bảng $g$ dùng `tr.fragment`); CSS của `figure.handrun-stack`, nếu `lecture-course.css` chưa có, thêm theo lớp gốc `lecture-04` ở bước dựng deck;
  - câu hỏi của mạch 2, 5 và 6 đứng sẵn trên mặt trang ▶, lời giải hiện ở fragment (NT33); câu hỏi của mạch 3 và 4 có lời giải ở trang kế.
- **Số đếm (NT17), theo `deck_lint.py`:** từ có chữ cái hay số đứng riêng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang không hình), 30 (trang có hình; nhắm 20), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng:" theo trần 40 của công cụ. Trung vị deck ≤ 30. Không ngoại lệ trần. Số đo bằng bộ mô phỏng `lec04/sb2/dem.py` (các hàm `unit`, `words`, `svg_labels`, `CAP60_TITLE` lấy thẳng từ `deck_lint.py`); nhãn của hình mới chưa vẽ tính 0, nên mọi nhãn hình mới ≤ 5 âm tiết.
- **Mật độ trang listing:** chữ trong `<pre>` không tính; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng, mỗi dòng ≤ 40 ký tự; không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường.
- **Chỉ số ngoài KaTeX:** trong `<pre>` dùng chữ chỉ số Unicode khi có (`rᵢ`, `vᵢ`, `zᵢ`, `aⱼ`, `hᵢ`, `gᵢ`, `sᵢ`, `ρᵢ`), $r^*$ viết `r*`; chỉ số chạy khác viết trong ngoặc vuông (`R[q][i]`, `v[q]`).
- **Mặt trang:** `Đầu vào:` và `Đầu ra:` mỗi nhãn một dòng; mỗi dòng hay câu trong hộp ≤ 20 đơn vị (LINE20); không đoạn hai câu ngoài hộp (PARA2); không công thức nội dòng có từ hai quan hệ ngoài bảng (INLINEREL): đưa vào công thức hiển thị hay ô bảng; trang bài tập trong mạch không dòng nguồn (NT-DSFA-8).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, bài tập và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không "Mạch này …", không mã trang, không "Bước k"; gọi trang khác bằng tên đối tượng; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §k (…); Leskovec, Rajaraman và Ullman 2020, §5.x</p>`. Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Ý tưởng chứng minh.`; không nhãn "Ý tưởng" (bước ý tưởng là câu thường hay tiêu đề dạng câu ≤ 16 âm tiết); tiêu đề không mở bằng "Định lý:", "Mệnh đề:", "Hệ quả:", "Định nghĩa:", "Phản ví dụ:"; không "→" nối hai cụm chữ (NT18); không mã nội bộ, không định danh mã (`personalization`, `hits`, `ugc`); số hiệu kết quả của ghi chú ("Mệnh đề 04.8") tối đa một lần mỗi trang, sau câu phát biểu.
- **Ba đồ thị mẫu (dùng ở mọi mạch, gọi theo đối tượng, VP-DSFA-6):**
  - *đồ thị bốn trang* A, B, C, D: A → B, C, D; B → A, D; C → A; D → B, C (Bài 03, Ví dụ 03.1; MMDS Hình 5.1); $\beta=4/5$; không nút cụt;
  - *đồ thị bảy trang*: đồ thị bốn trang thêm C → Y, Y → P₁, P₂, P₁ → Y, P₂ → Y (C có bậc ra 2); $n=7$, $m=2$; không nút cụt;
  - *đồ thị năm trang* A, …, E: A → B, C, D; B → A, D; C → E; D → B, C; E không có liên kết ra (MMDS Hình 5.18).
- **Bảng màu (NT32):** `\tA` (term-a) cho phần dịch chuyển $(1-\beta)v_i$, $b$ và mọi số hạng đến từ dịch chuyển; `\tB` (term-b) cho phần đi theo liên kết $\beta\sum r_j/d_j$ và đóng góp từ ngoài $x$, $x_\rho$; `\tC` (term-c) cho phần bù nút cụt $\beta\delta/n$; `\tD` (term-d) cho số trang hỗ trợ $m$ và số hạng $\beta m/((1+\beta)n)$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng: `s02-03` (`\tA`, `\tB` với `bon-trang-dich-chuyen-slide.svg`), `s04-01` (`\tA`, `\tB`, `\tD` với `cum-ba-nguon-slide.svg`) và `s04-02` (`\tA`, `\tB`, `\tD` với `thanh-phan-ra-y-slide.svg`); `\tC` không dùng trong bài. Các trang công thức không hình (`s02-01`, `s04-09`, `s05-02`) không tô; không bao giờ chỉ dựa vào màu.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

| Tiếng Việt | Tiếng Anh | Trang đầu tiên trên mặt trang (hay nhãn hình) | Ký hiệu |
|---|---|---|---|
| tập chủ đề | topic set | `s01-06` | $S$ |
| phân phối dịch chuyển | teleport distribution | `s02-01` | $v$, $v_S$ |
| PageRank theo chủ đề | topic-sensitive PageRank | `s02-01` (tiêu đề) | $r^*_v$ |
| tập trang ứng viên | candidate page | `s03-05` | $C$, $c$ |
| liên kết rác | link spam | `s01-08` | |
| cụm thao túng | spam farm | `s01-08` (nhãn hình) | |
| trang đích; trang hỗ trợ | target page; supporting page | `s01-08` (nhãn hình) | $y$, $p$, $m$ |
| hệ số khuếch đại | (thuật ngữ của học phần, không ghi tiếng Anh) | `s04-02` | $1/(1-\beta^2)$ |
| tập tin cậy | trusted set | `s04-04` | $T$, $v_T$ |
| giả thiết cách ly gần đúng | approximate isolation | `s04-04` | |
| tập hạt giống | seed set | `s04-08` | |
| TrustRank | (tên riêng) | `s04-04` | $\rho$ |
| khối lượng rác | spam mass | `s05-02` | $s_i$ |
| trang trung tâm; điểm trung tâm | hub | `s01-10` (nhãn hình) | $h$ |
| trang uy tín; điểm uy tín | authority | `s01-10` (nhãn hình) | $a$ |
| HITS | hyperlink-induced topic search | `s06-02` | |
| ma trận kề | adjacency matrix | `s06-01` | $L$ |
| chuẩn hóa theo giá trị lớn nhất | (không lên mặt trang; chỉ ký hiệu) | `s06-02` | $N(z)$ |
| trị riêng lớn nhất; véc-tơ riêng | (không ghi tiếng Anh: thuật ngữ đại số tuyến tính đã có) | `s06-09` | $\lambda_1$, $\psi_1$ |

"Tập dịch chuyển (teleport set)" và "PageRank cá nhân hóa (personalized PageRank)" không lên mặt trang (#26, #45); ghi chú diễn giả dùng khi cần. Thuật ngữ của Bài 03 dùng lại không ghi tiếng Anh: nút cụt, bẫy liên kết, bù nút cụt, ma trận liên kết, điểm cố định, phép lặp lũy thừa, ánh xạ co, bước dịch chuyển. Ký hiệu $d_j$ (bậc ra) và $\delta(r)$ (tổng điểm nút cụt) có ở dòng "Ký hiệu:" của `s01-02`.

## 4. Listing, công thức trung tâm, kết quả chính

**Listing (khớp ghi chú, mục "Các bước" của mỗi khối thuật toán):**

| Thuật toán của ghi chú | Thủ tục trên deck | Trang | Hàm của gói |
|---|---|---|---|
| 04.4 | PAGERANK-THEO-CHỦ-ĐỀ; MỘT-VÒNG-THEO-CHỦ-ĐỀ | `s02-04` (hai cột) | `pagerank_theo_chu_de`; `mot_vong_theo_chu_de` |
| 04.9 | vòng tính trước không tên; TRẢ-LỜI-TRUY-VẤN | `s03-05` | (`check_practice.py`, phép ghép trong `kiem_muc_3`) |
| 04.16 | TRUSTRANK | `s04-05` | `trustrank` |
| 04.20 | KHỐI-LƯỢNG-RÁC | `s05-03` | `khoi_luong_rac` |
| 04.24 | HITS; LƯỢT-UY-TÍN, LƯỢT-TRUNG-TÂM, CHUẨN-HÓA-MAX, ĐỘ-THAY-ĐỔI-MAX | `s06-04` (hai cột, 13 + 13 dòng) | `hits`; `luot_uy_tin`, `luot_trung_tam`, `chuan_hoa_max`, `do_thay_doi_max` |

**Công thức trung tâm (NT31; ≤ 4 số hạng gắn nhãn, nhãn ≤ 6 âm tiết, một dòng thế số, một dòng "Trực quan." hay một biểu diễn trực quan thay nó):**

| Trang | Công thức | Số hạng gắn nhãn | Dòng thế số (ví dụ của mạch) |
|---|---|---|---|
| `s01-02` | $F(r)=\beta\bar Mr+(1-\beta)u$ (nhắc lại, Bài 03) | (1) theo liên kết, (2) dịch chuyển đều | — |
| `s02-01` | $F_v(r)_i=\beta\sum_{j\to i}r_j/d_j+\beta\delta(r)/n+(1-\beta)v_i$ | (1) đi theo liên kết, (2) bù nút cụt, (3) dịch chuyển về $S$ | hàng B: $\tfrac45(\tfrac13\cdot\tfrac9{35}+\tfrac12\cdot\tfrac{59}{210})+0+\tfrac15\cdot\tfrac12=\tfrac{59}{210}$ |
| `s02-08` | $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$ | (1) hệ số phóng đại, (2) đo được sau mỗi vòng | $t=1$: $4\cdot\tfrac4{25}=\tfrac{16}{25}$, sai số thật $\tfrac8{175}$ |
| `s03-02` | $r^*_{\sum_qw_qv_q}=\sum_qw_q\,r^*_{v_q}$ | (1) PageRank với dịch chuyển trộn, (2) véc-tơ chủ đề $q$ | A: $\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10}$ |
| `s04-02` | $y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\cdot\frac mn+\frac1{n(1+\beta)}$ | (1) từ ngoài, khuếch đại; (2) dịch chuyển vào hỗ trợ; (3) dịch chuyển vào đích | $\tfrac{190}{1827}+\tfrac8{63}+\tfrac5{63}=\tfrac9{29}$; thanh 0,104 / 0,127 / 0,079 |
| `s04-09` | $y_\rho=\frac{x_\rho}{1-\beta^2}$, $p_\rho=\beta y_\rho/m$ (công thức chồng, hai số hạng dịch chuyển bị gạch) | (1) từ ngoài, khuếch đại | $\tfrac{38/725}{9/25}=\tfrac{38}{261}$ |
| `s05-02` | $s_i=\frac{r^*_i-\rho_i}{r^*_i}=1-\rho_i/r^*_i$ | (1) phần không đến từ $T$, (2) toàn bộ PageRank | Y: $1-\tfrac{38}{81}=\tfrac{43}{81}\approx0{,}53$ |
| `s06-02` | $a=N(L^{\mathsf T}h)$, $h=N(La)$ | (1) cộng $h$ trang nguồn, (2) cộng $a$ trang đích, (3) chia cho số lớn nhất | $La^*=(2{,}791;1;0;2;0)\to h^*$ |

**Kết quả chính trên deck:** Định nghĩa 04.1, 04.2, 04.15, 04.19, 04.23; Mệnh đề 04.3, 04.5, 04.7, 04.8, 04.10, 04.12, 04.14, 04.17, 04.21, 04.26, 04.29; Bổ đề 04.27; Định lý 04.6, 04.28; Hệ quả 04.13. Không lên deck: Định lý 04.30 (Đọc thêm); Nhận xét 04.11, 04.18, 04.22, 04.25 chỉ ở ghi chú diễn giả hay trang cài đặt.

## 5. Kế hoạch hình (NT25, NT29, NT30)

Hình mới vẽ ở bước dựng deck bằng script trong `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-04/scripts/`; chữ trong hình ≥ 22 px khi hiển thị ở 1600 × 900 (đo ở kích thước thật, bài học Bài 13); mọi nhãn ≤ 5 âm tiết, đặt trên phần tử; `<title>` và `<desc>` không mang số hình MMDS hay nhãn (a)/(b)/(c); `role="img"` và `alt` theo `<desc>`. Mô tả đủ (nhãn, phần tô, lớp chồng) ở trường **Hình:** của từng trang trong mục 6.

| Tệp | Trang | Trạng thái | Nội dung chính |
|---|---|---|---|
| `ban-do-chuong-slide.svg` | `s01-04` | mới (từ `note-cau-truc-chuong-04.svg`, #16) | ba cột bài toán; hàng thuật toán chính và cải tiến; mũi tên "dùng lại" từ PageRank theo chủ đề sang TrustRank; không liên kết trong hình |
| `hinh-5-15-slide.svg`, `hai-bang-diem-slide.svg` | `s01-07` | mới | đồ thị bốn trang, B, D viền đôi; hai nhóm cột "PageRank chung" / "về S = {B, D}"; nhãn "ngoài S" ở A, C |
| `hinh-5-16-cum-thao-tung-slide.svg` | `s01-08` | mới (thay `hinh-5-16-cum-thao-tung.svg`, #9) | ba vùng trang; tên tiếng Anh của cụm thao túng, trang đích, trang hỗ trợ trên nhãn; vùng $T$ "đã kiểm tốt" |
| `cum-thao-tung-slide.svg` (+ ba lớp `cum-thao-tung-lop1/2/3-slide.svg`) | `s01-09` | mới (#22, #23) | đồ thị bảy trang trên ba dải nền như `s01-08`; ba lớp: lời giải, thế số, vòng quanh cụm |
| `cap-vai-tro-hits-slide.svg` | `s01-10` | mới | hai danh mục cùng trỏ tới ba trang học phần; nhãn "trung tâm (hub)", "uy tín (authority)" |
| `hinh-5-18-slide.svg` (+ ba lớp `hinh-5-18-lop1/2/3-slide.svg`) | `s01-11`; nền của `s06-05`, `s06-06` (`s06-01` dùng `hinh-5-18-hang-cot-slide.svg`) | mới | đồ thị năm trang; E nhãn "không liên kết ra"; ba lớp của `s01-11`: "vòng 1", "góc trái: trung tâm" (lớp 1), "góc phải: uy tín", "= số cạnh vào" (lớp 2) |
| `bon-trang-dich-chuyen-slide.svg` | `s02-03` (lớn), `s02-05` (nhỏ) | mới (H1, thay `hai-nhanh-di-chuyen-slide.svg`, #32) | đồ thị bốn trang, cạnh `term-b` mang "×1/3", "×1/2", "×1"; mũi tên dịch chuyển `term-a` "+1/10" vào B, D |
| `ba-phuong-an-slide.svg` | `s03-01` | mới (thay `luu-vector-theo-chu-de.svg`, #47) | "lưu từng người" $8\cdot10^{18}$ byte; "tính khi hỏi" $1{,}3\cdot10^{12}$ phép toán; "chủ đề rồi ghép" $1{,}28\cdot10^{11}$ byte, ô "?" |
| `hai-pha-slide.svg` | `s03-05` | mới (#55) | "Tính trước (một lần)" và "Mỗi truy vấn"; nhãn "cùng β", "chứa từ truy vấn" |
| `cum-ba-nguon-slide.svg` | `s04-01` | mới (#60, #61) | cụm Y, P₁, P₂; mũi tên $x$ từ ngoài, $\beta y/m$, $\beta p$; "không có" vào trang hỗ trợ; vòng "giữ β²" |
| `thanh-phan-ra-y-slide.svg` | `s04-02` | mới (#62) | thanh 0,310 chia 0,104 / 0,127 / 0,079; "dịch chuyển: 0,206" |
| `cat-lien-ket-slide.svg` | `s04-03` | mới | C → Y gạch; "tới được từ B, D", "không lối ra", "dịch chuyển đều: 0,206" |
| `tin-cay-bay-trang-slide.svg` | `s04-04` | mới (#64) | $T$ viền đôi; "đường tin cậy"; "cửa duy nhất"; cụm không nhận dịch chuyển |
| `tin-cay-hien-dan-slide.svg` (năm lớp) | `s04-06` | mới (#67) | đồ thị bảy trang tô dần theo hàng; nhãn cạnh "½·⅕", "½·2/25"; "một liên kết mỗi vòng" (T5) |
| `trustrank-truc-so-slide.svg` | `s04-10` | mới (thay `note-trustrank-truc-so.svg`, #9, #70) | trục 0–0,25; ngưỡng 0,16 bắt Y, P₁, P₂, A, C |
| `cot-pr-tr-slide.svg` | `s05-01` | mới (#73) | cột nhóm PageRank/TrustRank bảy trang; ngưỡng 0,16; khoảng hở 0,164 ở Y |
| `hai-truc-nguong-slide.svg` | `s05-05` | mới (thay `g7-khoi-luong-rac.svg`, #79) | trục TrustRank và trục $s$; ngưỡng 0,16 và ngưỡng 0 |
| `t-c-vi-pham-slide.svg` | `s05-06` | mới (#80) | $T=\{\mathrm C\}$; nhãn "$s$ cũ / $s$ mới" (B, D −1,47 / 0,41); "nghi nhất" |
| `nam-trang-hits-slide.svg` (lớp) | `s06-06` | mới (H2, #88) | đồ thị năm trang hiện cùng từng hàng; "trung tâm nhất", "uy tín nhất", "chỉ tới E" |
| `sai-so-hits-slide.svg` | `s06-10` | mới (H3, #92) | cột sai số 0,167; 0,056; 0,023; "×0,42", "≈ λ₂/λ₁"; "τ = 10⁻³: vòng 7" |
| `ban-do-chuong-tra-loi-slide.svg` | `s07-03` | mới (#97) | bản đồ chương thêm lớp trả lời: ô được chọn, chi phí trên Web, giả thiết ở đáy cột |
| `ho-tro-tu-khuyen-slide.svg` | `s08-01` | mới (thay `ho-tro-tu-khuyen.svg`) | trang hỗ trợ có khuyên; "x từ ngoài", "m trang" |
| `ho-tro-khuyen-va-dich-slide.svg` | `s08-03` | mới (thay `ho-tro-khuyen-va-dich.svg`) | như trên, thêm "về đích" |
| `ho-tro-nut-cut-slide.svg` | `s08-06` | mới (thay `note-ho-tro-nut-cut.svg`) | trang hỗ trợ nét đứt, "không liên kết ra" |
| `nhom-nguoi-luot-slide.svg` | `s03-02` | mới (vòng 2, #32) | người lướt chia nhóm theo trọng số $w_q$; thay dòng "Trực quan." |
| `ba-phuong-an-dien-slide.svg` | `s03-07` | mới (vòng 2, #37) | bản đầy đủ của ba phương án: ô "?" điền 31 000 |
| `hinh-5-18-hang-cot-slide.svg` | `s06-01` | mới (vòng 2, #55) | đồ thị năm trang tĩnh, nhãn "hàng A", "cột B" |
| `nam-trang-hits-vong1-slide.svg` (lớp 0–4) | `s06-05` | mới (vòng 2, #57) | "khởi tạo: h = 1"; "nhận: số cạnh vào" 1, 2, 2, 2, 1; "÷2"; "+1, +1, +1"; "÷3", "h = 1/6" trên C |
| `dong-gop-hits-slide.svg` | `s06-03` | mới (vòng 2, #62; thay `dong-gop-hits.svg`) | cạnh $i\to j$ và nút $k$; "một vòng: k → j → i" |
| `ho-tro-tu-khuyen-loi-giai-slide.svg`, `ho-tro-khuyen-va-dich-loi-giai-slide.svg`, `ho-tro-nut-cut-loi-giai-slide.svg` | `s08-02`, `s08-04`, `s08-07` | mới (vòng 2, #8) | hình đề thêm nhãn cạnh "βy/m", "βp", "βp/2", "b", "không quay về" |
| `chuoi-co-khuyen-slide.svg` | `s08-09` | mới (vòng 3, thay `chuoi-co-khuyen.svg`) | chuỗi năm nút, khuyên ở nút 1; "trang 1", "trang giữa", "trang n"; "2 đích", "1 đích", "0 đích" |
| `nguoi-ket-o-c-slide.svg` | `s03-04` | mới (vòng 3) | hai khung cùng đồ thị bốn trang; cạnh C → A mờ, "đã bỏ"; cụm chấm ở C, "người kẹt" |

Tổng: 35 tệp hình mới (không kể các tệp lớp chồng), không hình dùng lại; 35 trang có hình. Nhãn bổ sung ở vòng 3 (mô tả đủ ở trường **Hình:** của từng trang): `hinh-5-16-cum-thao-tung-slide` "liên kết rác (link spam)"; lớp 3 của `cum-thao-tung` bảy mũi tên "1/35", "cụm hứng 3/35"; `cap-vai-tro-hits-slide` "ít nội dung riêng"; `ba-phuong-an-slide` "đúng PageRank?", "thể thao", "động vật"; `nhom-nguoi-luot-slide` "R[1]", "R[2]"; `ba-phuong-an-dien-slide` "không phụ thuộc n"; `cum-ba-nguon-slide` "giữ β² = 0,64"; `thanh-phan-ra-y-slide` khúc 0,037 | 0,024 | 0,015 | …, "mỗi vòng giữ β²"; `trustrank-truc-so-slide` mốc "x_ρ: 0,052", "×25/9", "T không trỏ vào cụm", "ngoài T"; `hai-truc-nguong-slide` trục dưới đảo chiều; `dong-gop-hits-slide` "k, i cùng trỏ j", "h_k tới h_i"; `nam-trang-hits-vong1-slide` "+1/2" (C → E), "h¹ = (6,3,1,4,0)/6"; `nam-trang-hits-slide` thêm lớp 0, "+1", "+2/3", "+1/10"; `sai-so-hits-slide` trục "sai số so với h*", "×0,41"; `ban-do-chuong-tra-loi-slide` mũi tên gọi "tính trước k lần", "gọi", ký hiệu "S: trang chủ đề", "T: trang đã kiểm", "s = 1 − ρ/r*", "dịch chuyển đều", "bù chia đều", "ghép cần:"; hai hình lời giải `ho-tro-*` mũi tên "b" vào cả trang đích. Nhãn bổ sung ở vòng 2 (mô tả đủ ở trường **Hình:** của từng trang): `hai-bang-diem-slide` "về S = {B, D}", "ngoài S"; `hinh-5-16-cum-thao-tung-slide` "liên kết rác"; lớp 2–3 của `cum-thao-tung` 19/203, 31/203, "1/35", "dịch chuyển vào cụm"; `ban-do-chuong-slide` "tách hai vai trò"; `hinh-5-18-slide` "vòng 1"; `bon-trang-dich-chuyen-slide` "×1/3", "×1/2", "×1", "+1/10"; `ba-phuong-an-slide` "k = 16 chủ đề", "từ trang vừa xem"; `hai-pha-slide` "bù đều", "đều trên S_q"; `thanh-phan-ra-y-slide` "x: 0,037", "×25/9", "tăng theo m", thanh mờ "A: 0,103"; `cat-lien-ket-slide` "giả sử bỏ", "giữ trọn tổng 1"; `tin-cay-bay-trang-slide` "mất (2), (3)", "ngoài T"; `trustrank-truc-so-slide` "sát nhau"; `cot-pr-tr-slide` "tập T", "nhận thêm từ T"; `hai-truc-nguong-slide` cùng tỷ lệ với trục số TrustRank, "gần như bằng"; `t-c-vi-pham-slide` "trỏ tới rác", "có bình luận", "tin cậy qua A", "vẫn bắt, yếu"; `nam-trang-hits-slide` "5/3", "h = 1/29"; `sai-so-hits-slide` khoảng ngắt, "λ₂ gần λ₁: chậm", "Δ không cho cận"; `ban-do-chuong-tra-loi-slide` bỏ lớp "chọn" và nhãn chi phí. Không còn dùng trên deck: `hinh-5-16-cum-thao-tung.svg`, `note-trustrank-truc-so.svg`, `g7-khoi-luong-rac.svg`, `tap-tin-cay.svg`, `luu-vector-theo-chu-de.svg`, `hai-nhanh-di-chuyen.svg`, `luong-hang-trong-cum.svg`, `dong-gop-hits.svg` (các hình này vẫn ở ghi chú). Không vẽ hình cho Định lý 04.6: trang công thức sẽ chuyển sang trần 30.

## 6. Từng trang

Mỗi trang ghi: chức năng và bước NT-DSFA-14; việc của sinh viên và sản phẩm kiểm được; nguồn trong ghi chú; mặt trang (chữ gần bản cuối); hình; ghi chú diễn giả (tóm tắt); dòng cuối gom loại nội dung NT30, số đếm đo bằng bộ mô phỏng (NT17), fragment, mục tiêu (NT34), `note-topic-id`, quyết định.

### Mạch 1 — Mở đầu (`#/1`, 12 trang, 15 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu học tập, nội dung, vấn đề trung tâm), rồi ba bài toán theo thứ tự của ghi chú §1.1–1.3, mỗi bài một trang bài toán (đầu vào, đầu ra, giới hạn) và một trang ví dụ có số; bảng ứng dụng chung ở cuối (`s01-12`, lý do ở §12). Trang "Nội dung" có danh sách tám mạch (liên kết `#/k`) cạnh hình bản đồ chương `ban-do-chuong-slide.svg`. Ví dụ tính tay của mạch (NT23) là đồ thị bảy trang (`s01-09`), đồng thời là câu hỏi của mạch; hai ví dụ bốn trang và năm trang chỉ để kết quả trên hình và bảng, phần tính ở mạch 2 và mạch 6. Mạch mở đầu được dùng fragment (NT-DSFA-16(c)): `s01-09` và `s01-11` mang `data-handrun="true"`, mỗi lượt bấm thêm một dòng hay một lớp hình chồng (`figure.handrun-stack`, CSS theo lớp gốc `lecture-04`).

#### `lec04-s01-01` — PageRank theo chủ đề, liên kết rác và HITS (bìa)

- **Chức năng:** bìa NT11; luận điểm một câu.
- **Mặt trang:**
  - `h1` "PageRank theo chủ đề, liên kết rác và HITS"; dòng phụ "Bài 04".
  - `p.thesis`: "Đổi nơi dịch chuyển hoặc tách hai vai trò của trang để giải ba bài toán xếp hạng mới." (19 âm tiết ≤ 22, `THESIS22`; một câu, không `<br>`; từ đã có từ Bài 03: "dịch chuyển", "xếp hạng", "vai trò").
  - dòng học phần, học kỳ, đơn vị theo `lecture-template.html`: "Giải thuật nền tảng của Khoa học dữ liệu"; "Học kỳ 1 · Năm học 2026–2027"; "Trường Đại học Công nghệ · Đại học Quốc gia Hà Nội".
  - dòng nguồn (NT-DSFA-8, chỉ ở bìa): "Dựa trên Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ấn bản 3, Chương 5 (mmds.org)."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** Ba bài toán: xếp hạng theo chủ đề, phát hiện liên kết rác, xếp hạng theo hai vai trò. Đổi nơi dịch chuyển về một tập trang thuộc chủ đề cho PageRank theo chủ đề. Đổi nơi dịch chuyển về một tập trang đã kiểm cho TrustRank; so TrustRank với PageRank của chính trang cho khối lượng rác. Tách mỗi trang thành hai vai trò cho HITS. Cả bốn phương pháp vẫn là phép lặp có đo thay đổi như Bài 03. Nguồn: ghi chú bài giảng Bài 04, phần mở đầu; Leskovec, Rajaraman và Ullman 2020, §5.3–5.5.
- **NT30:** —. **Số đếm:** không tính (bìa). **Fragment:** không. **Mục tiêu:** —. **note-topic-id:** `lec-04-topic-01`. **Quyết định:** thêm; luận điểm khớp năm phương pháp (#13).

#### `lec04-s01-02` — Tiên quyết và quy ước

- **Chức năng:** NT11; nhắc kết quả Bài 03 dùng lại, gắn nhãn hai số hạng của $F$ (số hạng (2) là chỗ bài này đổi); quy ước ký hiệu.
- **Việc của sinh viên; sản phẩm:** nhớ lại $F$, $d_j$, $\delta(r)$ và chi phí $4n+\ell$; dùng lại ở `s02-01`, `s02-04`, `s02-09`.
- **Nguồn:** ghi chú, Kiến thức tiên quyết và Bảng ký hiệu (Định nghĩa 03.10, 03.11, Thuật toán 03.12, Định lý 03.15).
- **Mặt trang:**
  - "**Nhắc lại:** $F$ có đúng một điểm cố định $r^*$; PAGERANK tốn $4n+\ell$ phép toán mỗi vòng."
  - $$r^*=F(r^*),\qquad F(r)=\underbrace{\beta\bar Mr}_{(1)}+\underbrace{(1-\beta)u}_{(2)}$$
  - `p.formula-legend`: "(1) theo liên kết; (2) dịch chuyển đều."
  - "**Ký hiệu:** $\ell$ liên kết; $d_j$ bậc ra; $\delta(r)$ tổng điểm nút cụt; $\beta=4/5$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 150 âm tiết):** Số hạng (1) chia điểm theo liên kết, phần của nút cụt chia đều cho $n$ trang; số hạng (2) là bước dịch chuyển đều. Bài này đổi số hạng (2) cho hai bài toán đầu và tách điểm làm hai cho bài toán thứ ba. Bài 03 viết $m$ cho số liên kết; bài này dùng $\ell$, vì $m$ dành cho số trang hỗ trợ của cụm thao túng. Điểm cố định duy nhất theo Định lý 03.15; PAGERANK là Thuật toán 03.12; mọi ví dụ của bài dùng $\beta=4/5$. Kết quả về ma trận đối xứng chỉ dùng cho HITS và được nhắc lại ở đó. Ba câu ôn nhanh: một vòng từ $u$ cho A điểm $7/20$; số hạng $(1-\beta)u$ triệt tiêu trong $F(x)-F(y)$; ma trận $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ có trị riêng 3 và 1. Nguồn: ghi chú bài giảng Bài 04, Kiến thức tiên quyết, Bảng ký hiệu.
- **NT30:** công thức có nhãn số hạng (NT31). **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** —. **note-topic-id:** `lec-04-topic-01`. **Quyết định:** sửa (#14): $F$ thành công thức hiển thị có nhãn (1)(2), không chữ Việt trong `\text{}`; dòng Ký hiệu bỏ $m$, $k$, thêm $d_j$, $\delta(r)$.

#### `lec04-s01-03` — Mục tiêu học tập

- **Chức năng:** NT11, NT34; sáu mục tiêu của ghi chú, mỗi dòng động từ cộng đối tượng, ≤ 12 âm tiết (`OBJ12`).
- **Mặt trang:** danh sách đánh số:
  1. "Tính PageRank theo một tập chủ đề"
  2. "Ghép véc-tơ chủ đề cho một truy vấn"
  3. "Tính điểm trang đích của cụm thao túng"
  4. "Tính TrustRank và khối lượng rác"
  5. "Chạy tay hai vòng HITS"
  6. "Chọn phương pháp theo đầu ra cần có"
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 70 âm tiết):** Mục tiêu 1 và 2 ứng với PageRank theo chủ đề và phép ghép véc-tơ tính trước; mục tiêu 3 và 4 ứng với TrustRank, khối lượng rác và ba bài cụm thao túng trên lớp; mục tiêu 5 ứng với HITS và bài giới hạn của HITS trên lớp; mục tiêu 6 ứng với phần Tổng kết. Nguồn: ghi chú bài giảng Bài 04, Mục tiêu học tập.
- **NT30:** —. **Số đếm:** 42 (đo; trần 60). **Fragment:** không. **Mục tiêu:** 1–6. **note-topic-id:** `lec-04-topic-01`. **Quyết định:** sửa tiêu đề "Mục tiêu học tập" (#8).

#### `lec04-s01-04` — Nội dung

- **Chức năng:** NT11; danh sách đánh số tám mạch (cột trái, mỗi mục là liên kết `#/k`, tên trùng trang tiêu đề mạch, đúng yêu cầu `<li>` của `deck_lint.py`) cạnh bản đồ chương (cột phải, #16, NT30): ba cột bài toán, hàng thuật toán chính và cải tiến, mũi tên "dùng lại".
- **Việc của sinh viên; sản phẩm:** chỉ trên hình bài toán nào dẫn tới thuật toán nào, và thuật toán nào dùng lại thuật toán khác.
- **Nguồn:** ghi chú §1 (hình bản đồ chương và đoạn sau hình); `lec-04-topic-01`.
- **Mặt trang (`div.ex-grid2`, cột trái 40 %, cột phải 60 %):**
  - cột trái, `<ol>` tám mục, mỗi mục `<a href="#/k">`:
    1. "Ba bài toán xếp hạng liên kết"
    2. "Xếp hạng theo chủ đề: PageRank theo chủ đề"
    3. "Ghép các véc-tơ chủ đề tính trước"
    4. "Phát hiện liên kết rác: TrustRank"
    5. "Khối lượng rác"
    6. "Xếp hạng theo hai vai trò: HITS"
    7. "Tổng kết"
    8. "Bài tập trên lớp"
  - dưới danh sách: "**Đọc trước:** ghi chú bài giảng Bài 04, §1."
  - cột phải: hình `ban-do-chuong-slide.svg` (`<img>`, không chứa liên kết, để dãy `#/k` của trang chỉ đến từ danh sách).
- **Hình:** `ban-do-chuong-slide.svg` (mới, dựng từ hình ghi chú note-cau-truc-chuong-04.svg; bỏ "Mục k"). viewBox 1200 × 600; hình rộng khoảng 740 px trên trang 1280, nên chữ ≥ 29 đơn vị viewBox để đạt ≥ 22 px ở 1600 × 900; người vẽ nới chiều rộng ô (tới 330) và ngắt nhãn ô thành hai dòng khi cần, giữ tỷ lệ bố cục dưới đây. Bố cục (tọa độ viewBox, để bản `ban-do-chuong-tra-loi-slide.svg` của mạch 7 dựng chồng lên, giữ nguyên mọi phần tử và tọa độ):
  - ô trên cùng `id="o-bai03"`, x 215–1185, y 10–64, nền xám: "Bài 03: PageRank chung"; ba mũi tên xuống ba cột.
  - cột nhãn hàng bên trái, x = 105, chữ nghiêng: "1. Ba bài toán" (y 166), "thuật toán chính" (y 316), "cải tiến" (y 466).
  - ba cột, tâm x = 340 (xanh lam, như bản ghi chú), 700 (cam), 1060 (lục); mỗi ô rộng 250, cao 92; chữ ô ở dòng trên (y ô + 36); dòng dưới (y ô + 72) để trống, dành cho lớp trả lời của mạch 7.
  - hàng bài toán (y 120–212): `o-bt1` "Theo chủ đề" kèm biểu tượng hai đỉnh viền đôi; `o-bt2` "Liên kết rác" kèm biểu tượng ba đỉnh trong khung nét đứt; `o-bt3` "Hai vai trò" kèm biểu tượng một đỉnh trỏ tới ba đỉnh; cả hàng trong một khung nét đứt.
  - hàng thuật toán chính (y 270–362): `o-m2` "2. PageRank theo chủ đề", `o-m4` "4. TrustRank", `o-m6` "6. HITS".
  - hàng cải tiến (y 420–512): `o-m3` "3. Ghép véc-tơ", `o-m5` "5. Khối lượng rác"; cột phải để trống (HITS không có cải tiến trong bài).
  - mũi tên dọc hàng bài toán → hàng thuật toán chính: một nhãn chung "đổi nơi dịch chuyển" đặt giữa hai mũi tên cột trái và cột giữa (x ≈ 520, y 244); nhãn "tách hai vai trò" cạnh mũi tên cột phải (x ≈ 1150, y 244; cùng chữ với luận điểm bìa).
  - mũi tên ngang nét đứt `o-dung-lai` từ cạnh phải `o-m2` (x 465, y 316) tới cạnh trái `o-m4` (x 575, y 316), nhãn "dùng lại" phía trên (y 302).
  - hàng cuối (y 536–590): `o-m7` "7. Tổng kết" (x 215–690), `o-m8` "8. Bài tập trên lớp" (x 710–1185).
  - nhãn hàng và nhãn ô cách nhau theo chiều dọc hơn 1,5 cỡ chữ, nên công cụ không gộp hai nhãn thành một nhãn dài; mọi nhãn ≤ 5 âm tiết; tô: không có phần tô riêng (trang mục lục); `<title>` "Bản đồ Bài 04", `<desc>` kể ba cột, các số mạch và mũi tên "dùng lại", không số hình MMDS.
- **Ghi chú diễn giả (khoảng 70 âm tiết):** Mỗi cột đọc từ trên xuống: bài toán, thuật toán chính, cải tiến. Hai cột đầu đổi nơi dịch chuyển; cột phải tách hai vai trò của trang thành hai điểm. Mũi tên "dùng lại": TrustRank là PageRank theo chủ đề với tập dịch chuyển là các trang đã kiểm. Phép ghép véc-tơ và khối lượng rác là hai cải tiến ngắn. Nguồn: ghi chú bài giảng Bài 04, §1.
- **NT30:** cấu trúc (bản đồ chương thay danh sách tám dòng). **Số đếm:** 55 (đo; trần 60). **Fragment:** không. **Mục tiêu:** —. **note-topic-id:** `lec-04-topic-01`. **Quyết định:** sửa (#16, T3): thêm hình bản đồ cạnh danh sách; danh sách tám mục giữ lại vì NT11 đòi tên mục trùng tên trang tiêu đề mạch và `deck_lint.py` đếm `<li>` của trang "Nội dung" (STRUCT).

#### `lec04-s01-05` — Vấn đề trung tâm

- **Chức năng:** NT11; một hộp "Câu hỏi:" chép đúng câu hỏi trung tâm của ghi chú (dòng 3), ≤ 20 đơn vị (`LINE20`); dưới hộp ba câu hỏi con, mỗi câu ứng một cột của bản đồ chương và một câu trả lời của trang "Vấn đề trung tâm" ở Tổng kết; quy mô và câu trả lời từng phần chỉ ở ghi chú diễn giả.
- **Mặt trang:** một hộp, rồi danh sách đánh số 1–3 ngoài hộp, theo thứ tự ba cột của bản đồ chương:
  - "**Câu hỏi:** ngoài một điểm PageRank chung, liên kết giữa các trang còn cho những điểm xếp hạng nào?"
  - "Điểm theo chủ đề?"
  - "Điểm chống rác?"
  - "Hai điểm mỗi trang?"
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 125 âm tiết, câu trả lời từng phần chỉ ở đây):** Ba câu hỏi con: điểm theo chủ đề người dùng quan tâm; điểm mà trang tự dựng không nâng được; hai điểm cho mỗi trang. Web có $n=10^9$ trang, $\ell=10^{10}$ liên kết. Điểm theo chủ đề: $r^*_v$, khoảng $1{,}3\cdot10^{12}$ phép toán cho một phân phối $v$; ghép 16 véc-tơ tính trước, $1{,}28\cdot10^{11}$ byte, 31 000 phép toán mỗi truy vấn. Điểm chống rác: TrustRank và khối lượng rác, $K(9n+2\ell)+2n\approx2{,}50\cdot10^{12}$ phép toán. Hai điểm cho mỗi trang: HITS, $8n+2\ell$ phép toán mỗi vòng. Mỗi câu trả lời có điều kiện: hai phép lặp dùng cùng $\beta$, $v$ là phân phối, tập tin cậy không trỏ vào cụm, $\lambda_1$ đơn. Nguồn: ghi chú bài giảng Bài 04, phần mở đầu và Tóm tắt chương.
- **NT30:** —. **Số đếm:** 30 (đo; trần 40). **Fragment:** không. **Mục tiêu:** —. **note-topic-id:** `lec-04-topic-01`. **Quyết định:** sửa (#17 vòng 1): đúng câu của ghi chú, bỏ vế quy mô và chi phí; sửa (#17 vòng 2): thêm ba câu hỏi con dưới hộp; sửa (vòng 3, M1 góp ý s01-05): đánh số 1–3 theo ba cột của bản đồ.

#### `lec04-s01-06` — Bài toán: xếp hạng theo chủ đề

- **Chức năng:** bước 1 (bài toán) cho bài toán theo chủ đề: đầu vào, đầu ra, giới hạn có số; cách làm thô.
- **Việc của sinh viên; sản phẩm:** tính dung lượng của cách lưu một véc-tơ cho mỗi người dùng; nêu được vì sao cần tính theo yêu cầu.
- **Nguồn:** §1.1, Ví dụ 04.1 (quy mô); `lec-04-topic-02`.
- **Mặt trang:**
  - "Tìm «jaguar» về xe: trang về xe lên trước."
  - "**Đầu vào:** tập chủ đề (topic set) $S$: trang về xe."
  - "**Đầu ra:** điểm cao cho $S$ và trang $S$ trỏ tới."
  - "Mỗi người một véc-tơ điểm; $10^9$ người:"
  - $$10^9\cdot8n=10^9\cdot\underbrace{8\cdot10^9}_{8\ \text{GB}}=8\cdot10^{18}\ \text{byte}\qquad(n=10^9)$$
- **Hình:** không (một phép nhân; hình hai phương án lưu ở `s03-01`, nơi có phương án thứ hai để so).
- **Ghi chú diễn giả (khoảng 120 âm tiết):** «Jaguar» có thể là con báo đốm, một hãng ô tô hay một phiên bản hệ điều hành. PageRank của Bài 03 chỉ phụ thuộc đồ thị, nên mọi người dùng nhận cùng một thứ tự. Đầu vào còn có đồ thị web và $\beta$. Tập chủ đề là tập trang đã biết thuộc chủ đề, không phải tập tên chủ đề. Mỗi người cần cả một véc-tơ cỡ PageRank chung, 8 GB; lưu sẵn cho mọi người cần $8\cdot10^{18}$ byte. Giới hạn thứ hai: mỗi véc-tơ cần một lần lặp trên cả đồ thị, nên tính khi người dùng gửi truy vấn cũng tốn. Nguồn: ghi chú bài giảng Bài 04, §1.1, Ví dụ 04.1; Leskovec, Rajaraman và Ullman 2020, §5.3.1.
- **NT30:** quy mô (công thức hiển thị). **Số đếm:** 38 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-02`. **Quyết định:** sửa (#18): ví dụ «jaguar», $S$ là tập trang, Đầu vào và Đầu ra mỗi nhãn một dòng (#4), đầu ra khớp §1.1; sửa (#19 vòng 2): tiêu đề "Bài toán: xếp hạng theo chủ đề", mốc 8 GB trong công thức hiển thị; vế "mỗi véc-tơ một lần lặp trên cả đồ thị" không lên mặt trang (đo 47 > 40), để ở ghi chú diễn giả.

#### `lec04-s01-07` — Ví dụ: dịch chuyển về B và D

- **Chức năng:** bước 2 (ví dụ) cho bài toán theo chủ đề; hai nhóm cột "PageRank chung" và "về S = {B, D}"; phép tính ở mạch 2 (NT23: ví dụ tính tay của mạch 1 là `s01-09`).
- **Việc của sinh viên; sản phẩm:** đọc hai nhóm cột; chỉ ra trang tăng, trang giảm, và vì sao A vẫn cao.
- **Nguồn:** §1.1, Ví dụ 04.1 và đoạn sau Định nghĩa 04.1 ($r^*_v$ với $S=\{\mathrm B,\mathrm D\}$); `lec-04-topic-02`.
- **Mặt trang:**
  - "Đồ thị bốn trang: PageRank chung cho B, C, D cùng $0{,}226$."
  - "Người quan tâm B, D cần B, D vượt C."
- **Hình:** hai hình cạnh nhau: `hinh-5-15-slide.svg` (mới: đồ thị bốn trang; B, D viền đôi, nhãn "tập S") và `hai-bang-diem-slide.svg` (mới: hai nhóm cột, mỗi nhóm bốn cột A, B, C, D, số trên đầu cột; nhóm trái nhãn "PageRank chung" 0,321; 0,226; 0,226; 0,226, một đường ngang nét đứt ở mức 0,226 qua ba cột B, C, D; nhóm phải nhãn "về S = {B, D}" 0,257; 0,281; 0,181; 0,281; tô: cột B, D nhóm phải viền đậm; nhãn "ngoài S" ở chân cột A và cột C nhóm phải; nhãn "B trỏ tới A" trên đỉnh cột A nhóm phải, cách nhãn "ngoài S" hơn 1,5 cỡ chữ (không gộp nhãn); không nhãn chỉ mạch).
- **Ghi chú diễn giả (khoảng 110 âm tiết):** Nhóm trái là PageRank của Bài 03 trên đồ thị này: $(9/28,19/84,19/84,19/84)$, B, C, D đồng hạng. Nhóm phải là điểm khi bước dịch chuyển chỉ về B, D: $(9/35,59/210,19/105,59/210)$. B, D lên đầu; C xuống $0{,}181$ vì không nhận phần dịch chuyển; A không thuộc $S$ nhưng vẫn $0{,}257$ vì B trỏ tới A và A nhận trọn điểm của C. Cách tính và phép kiểm hai hàng ở phần PageRank theo chủ đề. Câu tự kiểm tra: với $S=\{\mathrm A\}$, $v_S=(1,0,0,0)$ và thành phần A của $F_{v_S}(u)$ là $\tfrac45\cdot\tfrac38+\tfrac15=\tfrac12$. Nguồn: ghi chú bài giảng Bài 04, §1.1; Leskovec, Rajaraman và Ullman 2020, §5.3.2, Hình 5.15.
- **NT30:** so sánh (biểu đồ cột) và cấu trúc (đồ thị). **Số đếm:** 22 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-02`. **Quyết định:** sửa (#19 vòng 1): hai nhóm cột, nhãn "B trỏ tới A", bỏ nhãn chỉ mạch; sửa (#16 vòng 2): nhãn nhóm phải "về S = {B, D}", nhãn "ngoài S" trên A, C.

#### `lec04-s01-08` — Bài toán: liên kết rác và cụm thao túng

- **Chức năng:** bước 1 cho bài toán liên kết rác: đầu vào $T$, đầu ra, giới hạn; ba vùng trang người dựng cụm tác động được; ra mắt bốn thuật ngữ (liên kết rác, cụm thao túng, trang đích, trang hỗ trợ); tiếng Anh của cả bốn thuật ngữ ở lần đầu, trên nhãn hình.
- **Việc của sinh viên; sản phẩm:** chỉ trên hình vùng nào người dựng cụm đặt được liên kết, và các trang $T$ nằm ở vùng nào.
- **Nguồn:** §1.2, Định nghĩa 04.2 (ý), Hình 5.16 của MMDS; `lec-04-topic-03`.
- **Mặt trang:**
  - "**Đầu vào:** tập nhỏ $T$ trang tốt đã kiểm."
  - "**Đầu ra:** điểm cụm không nâng được; thứ tự rà soát."
  - "Người kiểm xem ít trang; cụm lớn tùy ý."
- **Hình:** `hinh-5-16-cum-thao-tung-slide.svg` (mới, thay hinh-5-16-cum-thao-tung.svg theo #9: bỏ nhãn "đóng góp từ ngoài vào đích", `<title>` không mang số hình MMDS, chữ ≥ 22 px). Ba vùng nền nhạt trái sang phải; tên vùng ở đầu vùng, ví dụ ở chân vùng, cách nhau hơn 1,5 cỡ chữ (không gộp nhãn):
  - vùng "không tác động", chân vùng "phần lớn Web"; ba đỉnh viền đôi, nhãn "T: đã kiểm tốt".
  - vùng "tác động được", chân vùng "blog, diễn đàn"; một đỉnh có biểu tượng bình luận.
  - vùng "sở hữu", chân vùng "trang tự dựng"; khung nét đứt nhãn "cụm thao túng (spam farm)" quanh trang đích nhãn "trang đích (target page)" và $m$ trang hỗ trợ nhãn "trang hỗ trợ (supporting page)"; trang đích trỏ tới mọi trang hỗ trợ, mỗi trang hỗ trợ trỏ lại.
  - mũi tên đậm từ đỉnh bình luận vào trang đích, nhãn "liên kết rác (link spam)" (5 đơn vị theo `syll` của `deck_lint.py`, mỗi từ cách nhau bằng khoảng trắng tính một); tô: mũi tên này.
- **Ghi chú diễn giả (khoảng 145 âm tiết):** Liên kết rác là liên kết tạo ra chủ yếu để tăng thứ hạng của một trang, như mũi tên đậm trên hình. Người dựng rác không chạm tới phần lớn Web; ở blog, diễn đàn, họ đặt được liên kết trong bình luận; các trang tự dựng họ điều khiển hoàn toàn. Trang hỗ trợ trỏ về trang đích. $T$ là các trang người kiểm đã xác nhận là tốt, nên nằm ngoài vùng sở hữu. Đầu ra là một điểm cho mỗi trang cùng thứ tự rà soát, trang nghi vấn nhất đứng đầu. Câu tự kiểm tra: trên đồ thị bảy trang, A, B, D không tác động được, C tác động được, Y, P₁, P₂ là trang sở hữu; cụm có dạng đơn giản. Nguồn: ghi chú bài giảng Bài 04, §1.2, Định nghĩa 04.2; Leskovec, Rajaraman và Ullman 2020, §5.4.1.
- **NT30:** cấu trúc (hình ba vùng mang ví dụ vùng và $T$). **Số đếm:** 29 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 3. **note-topic-id:** `lec-04-topic-03`. **Quyết định:** sửa (#20, #21, #9): thêm Đầu vào $T$ và giới hạn, bỏ nhãn 6 âm tiết, ví dụ mỗi vùng, đỉnh "đã kiểm" là $T$; tiêu đề giữ tiếng Việt, tiếng Anh ra mắt trong thân trang; sửa (#18 vòng 2): tiêu đề theo tên §1.2, nhãn "liên kết rác" trên mũi tên, "(link spam)" xuống ghi chú diễn giả, Đầu ra có thứ tự rà soát; sửa (vòng 3, M1-2): nhãn mũi tên "liên kết rác (link spam)", tiếng Anh trở lại mặt trang, không tốn số đếm.

#### `lec04-s01-09` — Ví dụ: một bình luận trên trang C

- **Chức năng:** bước 2 cho bài toán liên kết rác; ví dụ tính tay của mạch (NT23) và câu hỏi của mạch 1 (NT33); ví dụ là một trường hợp của hình ba vùng; `data-handrun="true"`, ba lượt bấm.
- **Việc của sinh viên; sản phẩm:** dự đoán trang đứng đầu trước khi xem lời giải; thế điểm của C, P₁, P₂ vào hàng Y và ra lại $9/29$.
- **Nguồn:** §1.2, Ví dụ 04.2; `lec-04-topic-03`.
- **Mặt trang:**
  - "**Câu hỏi:** trang nào có PageRank lớn nhất: A, B, Y hay P₁?"
  - bố cục: hình ở nửa trên, trọn chiều ngang (ba dải nền trái sang phải, cao khoảng 280 px); câu hỏi, lời giải và công thức ở nửa dưới; không đặt hình và công thức cạnh nhau.
  - bấm 1 (`data-fragment-index` = 1): "**Lời giải:** Y, gấp 3 lần A." cùng lớp hình chồng thanh điểm.
  - bấm 2 (`data-fragment-index` = 2): "Kiểm hàng Y của $r^*=F(r^*)$:" rồi công thức (cùng lớp hình 2). Công thức hiển thị hai dòng, dòng dưới là dòng thế số giữ hệ số $\tfrac45$ của $\beta$; nhãn dưới số hạng là tên cạnh, không chữ Việt):
    $$\begin{aligned}r^*_{\mathrm Y}&=\tfrac45\Big(\underbrace{\tfrac12\,r^*_{\mathrm C}}_{\mathrm C\to\mathrm Y}+\underbrace{r^*_{\mathrm P_1}+r^*_{\mathrm P_2}}_{\mathrm P_1,\mathrm P_2\to\mathrm Y}\Big)+\underbrace{\tfrac15\cdot\tfrac17}_{(1-\beta)/n}\\&=\tfrac45\Big(\tfrac12\cdot\tfrac{19}{203}+2\cdot\tfrac{31}{203}\Big)+\tfrac1{35}=\tfrac9{29}\approx0{,}310\end{aligned}$$
  - bấm 3 (`data-fragment-index` = 3): chỉ lớp hình 3 (dịch chuyển vào cụm và vòng quanh cụm, nhãn trên hình).
- **Hình:** `cum-thao-tung-slide.svg` (mới, thay note-g4-cum-thao-tung.svg trên deck): đồ thị bảy trang không ghi điểm trên ba dải nền nhạt giống `s01-08`: "không tác động" (A, B, D), "tác động được" (C, có biểu tượng bình luận), "sở hữu" (Y, P₁, P₂ trong khung nét đứt "cụm thao túng"); cạnh C → Y đậm, nhãn "bình luận". Ba lớp chồng (`figure.handrun-stack`, mỗi lớp một `img.fragment` mang `data-fragment-index` của lượt bấm, cùng viewBox):
  - `cum-thao-tung-lop1-slide.svg` (bấm 1): cạnh mỗi đỉnh một thanh ngang ngắn ghi điểm: A 0,103; B, C, D 0,094; Y 0,310; P₁, P₂ 0,153; tô: thanh Y; thanh A dài một phần ba thanh Y.
  - `cum-thao-tung-lop2-slide.svg` (bấm 2): tô ba cạnh C → Y (nhãn "½"), P₁ → Y, P₂ → Y (nhãn "toàn bộ"); phân số cạnh đỉnh nguồn: "19/203" cạnh C, "31/203" cạnh P₁ và cạnh P₂.
  - `cum-thao-tung-lop3-slide.svg` (bấm 3): bảy mũi tên ngắn nét chấm từ mép trên hình vào mọi đỉnh, mỗi mũi tên nhãn "1/35"; bốn mũi tên vào A, B, C, D mờ, không tô; ba mũi tên vào Y, P₁, P₂ đậm, tô, nhãn chung "cụm hứng 3/35"; mũi tên vòng cong quanh Y, P₁, P₂, nhãn "điểm quay về Y". Cùng cách vẽ với hình ba nguồn điểm của trang đích ở mạch 4 (`cum-ba-nguon-slide.svg`).
- **Ghi chú diễn giả (khoảng 145 âm tiết):** Ba phương án sai và hiểu nhầm đứng sau: A, vì A đứng đầu đồ thị bốn trang và người chọn nghĩ thêm trang không đổi thứ tự; B, vì người chọn nghĩ trang có nhiều liên kết vào nhất thắng; P₁, vì người chọn nghĩ trang hỗ trợ giữ nửa điểm của Y nên cao hơn Y. Y chia điểm cho P₁, P₂, và hai trang này trả toàn bộ về Y; mọi trang hứng cùng $1/35$, nên cụm ba trang hứng $3/35$ rồi dồn về Y; dịch chuyển về tập trang đã kiểm cắt nguồn điểm này. C có bậc ra 2 nên chỉ chia nửa điểm cho Y. Dòng thế số là phép kiểm điểm cố định: thế điểm đã có vào vế phải, ra lại đúng điểm của Y. Nguồn: ghi chú bài giảng Bài 04, §1.2, Ví dụ 04.2.
- **NT30:** cấu trúc (đồ thị trên ba vùng) và quá trình (ba lớp chồng). **Số đếm:** 25 (đo; trần 30). **Fragment:** 3 lượt bấm (`data-fragment-index` 1–3; `data-handrun="true"`, mạch mở đầu, NT-DSFA-16(c)). **Mục tiêu:** 3. **note-topic-id:** `lec-04-topic-03`. **Quyết định:** sửa (#22, #23): ba dải nền, ba lượt bấm, dòng thế số có $\tfrac45$ và ra $9/29$ (kiểm bằng `Fraction`), tên $r^*_{\mathrm C}$, $r^*_{\mathrm P_1}$ trên dòng ký hiệu của công thức; câu kết thành nhãn hình; sửa (#15 vòng 2): dòng "Kiểm hàng Y của $r^*=F(r^*)$:", phân số trên lớp 2, mũi tên dịch chuyển vào cụm ở lớp 3, hình nửa trên, `data-fragment-index`; sửa (vòng 3, M1-3): lớp 3 có mũi tên "1/35" mờ vào A, B, C, D, nhãn chung "cụm hứng 3/35"; dòng thế số thêm $\approx0{,}310$.

#### `lec04-s01-10` — Bài toán: trang danh mục có hai vai trò

- **Chức năng:** bước 1 cho bài toán hai vai trò: vì sao PageRank không đủ, đầu vào, đầu ra, giới hạn; định nghĩa qua lại của hai điểm nằm trên hình.
- **Việc của sinh viên; sản phẩm:** phân biệt trang trỏ tới nguồn tốt với chính nguồn tốt; chỉ trên hình trang học phần được cả hai danh mục trỏ tới.
- **Nguồn:** §1.3; `lec-04-topic-04`.
- **Mặt trang:**
  - "PageRank gộp hai vai trò."
  - "**Đầu vào:** các trang liên quan tới một truy vấn."
  - "**Đầu ra:** hai điểm mỗi trang."
  - "Mỗi vòng duyệt liên kết hai lần."
- **Hình:** `cap-vai-tro-hits-slide.svg` (mới, thay cap-vai-tro-hits.svg): cột trái hai trang "Danh mục khoa" và "Danh mục trường", cột phải ba trang "Học phần 1", "Học phần 2", "Học phần 3"; cả hai danh mục trỏ tới "Học phần 2", mỗi danh mục trỏ thêm một trang khác; tô: "Học phần 2" viền đậm. Đầu cột trái nhãn "trung tâm (hub)", chân cột trái "trỏ tới uy tín"; đầu cột phải nhãn "uy tín (authority)", chân cột phải "được trung tâm trỏ"; cạnh hai trang danh mục nhãn "ít nội dung riêng", đặt bên trái hai đỉnh, khác hoành độ với nhãn chân cột; nhãn đầu cột và chân cột cách nhau hơn 1,5 cỡ chữ (không gộp nhãn).
- **Ghi chú diễn giả (khoảng 115 âm tiết):** Trang danh mục ít nội dung riêng nhưng dẫn tới nhiều trang học phần tốt; trang học phần có nội dung và được nhiều danh mục trỏ tới. PageRank cho mỗi trang một số, nên trộn hai vai trò. Điểm uy tín cao khi nhiều trang trung tâm tốt trỏ tới; điểm trung tâm cao khi trang trỏ tới nhiều trang uy tín tốt. Hai định nghĩa dùng lẫn nhau, nên cần một phép lặp. Đồ thị con gồm các trang liên quan tới một truy vấn có khoảng 1000–5000 trang (Kleinberg); mỗi vòng duyệt danh sách liên kết một lần theo mỗi chiều. Nguồn: ghi chú bài giảng Bài 04, §1.3; Leskovec, Rajaraman và Ullman 2020, §5.5.1; Kleinberg 1999.
- **NT30:** cấu trúc (hai danh mục, ba trang học phần). **Số đếm:** 28 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-04`. **Quyết định:** sửa (#24): câu so với PageRank, Đầu vào, Đầu ra hai điểm, giới hạn hai lượt duyệt mỗi vòng; định nghĩa qua lại và tiếng Anh vào nhãn hình; sửa (#20 vòng 2): Đầu vào "các trang liên quan tới một truy vấn"; sửa (vòng 3, M1-6): nhãn hình "ít nội dung riêng" cạnh hai trang danh mục.

#### `lec04-s01-11` — Ví dụ: hai điểm trên đồ thị năm trang

- **Chức năng:** bước 2 cho bài toán hai vai trò; vòng 1 từ điểm trung tâm ban đầu 1, hàng bảng mang nhãn bước *khởi tạo*, *lượt uy tín*, *lượt trung tâm* của listing mạch 6 (GC29); "lượt" chỉ nghĩa lượt duyệt, "vòng" chỉ một bước lặp; `data-handrun="true"`, mỗi hàng bảng cùng lớp hình của nó là một lượt bấm (`data-fragment-index` 1, 2, 3).
- **Việc của sinh viên; sản phẩm:** kiểm hàng "trung tâm" của A: $2+2+2=6$.
- **Nguồn:** §1.3, Ví dụ 04.3; `lec-04-topic-04`.
- **Mặt trang:** bảng `Vòng 1 | Cách tính | A | B | C | D | E` (mỗi ô ≤ 6 chữ, `CELL6`):
  - bấm 1 (`<tr class="fragment" data-fragment-index="1">`): "khởi tạo | trung tâm bằng 1 | 1 | 1 | 1 | 1 | 1"
  - bấm 2 (`<tr class="fragment" data-fragment-index="2">`): "lượt uy tín | cộng trung tâm trỏ vào | 1 | 2 | 2 | 2 | 1"
  - bấm 3 (`<tr class="fragment" data-fragment-index="3">`): "lượt trung tâm | cộng uy tín trang mình trỏ | 6 | 3 | 1 | 4 | 0"
- **Hình:** `hinh-5-18-slide.svg` (mới, thay hinh-5-18.svg): đồ thị năm trang; E viền nét đứt, nhãn "không liên kết ra"; nhãn "vòng 1" ở góc hình. Ba lớp chồng (`figure.handrun-stack`, cùng viewBox, lớp $k$ mang `data-fragment-index="k"` cùng hàng bảng thứ $k$, số của các lớp đặt ở ba phía khác nhau của đỉnh, không chồng nhau):
  - `hinh-5-18-lop1-slide.svg` (bấm 1): số 1 ở phía trên bên trái mỗi đỉnh; chú giải góc dưới bên trái hình "góc trái: trung tâm".
  - `hinh-5-18-lop2-slide.svg` (bấm 2): số liên kết vào ở phía trên bên phải mỗi đỉnh (A 1; B, C, D 2; E 1); tô: B, C, D, nhãn "uy tín nhất"; chú giải góc dưới bên phải hình "góc phải: uy tín", ngay bên phải trên cùng dòng chữ "= số cạnh vào" (khác hoành độ, công cụ không gộp hai nhãn).
  - `hinh-5-18-lop3-slide.svg` (bấm 3): tô ba cạnh ra của A, mỗi cạnh nhãn "2"; A nhãn "trung tâm nhất".
- **Ghi chú diễn giả (khoảng 135 âm tiết):** Mọi trang bắt đầu với điểm trung tâm 1, nên lượt uy tín cho mỗi trang đúng số liên kết vào. Lượt trung tâm cộng điểm uy tín của các trang được trỏ tới: A trỏ tới B, C, D nên được 6; E không trỏ tới đâu nên được 0. Đây mới là vòng 1. Lặp tiếp, các số tăng nhanh (6, 29, 139 cho A), nên HITS chia cho phần tử lớn nhất ở mỗi vòng; sau khi lặp, điểm trung tâm của C về 0, vì C chỉ trỏ tới E. Câu tự kiểm tra: từ $(6,3,1,4,0)$, lượt uy tín của vòng 2 cho $(3,10,10,9,1)$ chưa chuẩn hóa. Nguồn: ghi chú bài giảng Bài 04, §1.3, Ví dụ 04.3; Leskovec, Rajaraman và Ullman 2020, §5.5.2, Hình 5.18.
- **NT30:** cấu trúc (đồ thị), quá trình (ba lớp chồng) và bảng. **Số đếm:** 30 (đo; trần 30). **Fragment:** 3 lượt bấm (`data-fragment-index` 1–3; `data-handrun="true"`, mạch mở đầu, NT-DSFA-16(c)). **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-04`. **Quyết định:** sửa (#25): hàng "trung tâm ban đầu", ba lượt bấm kèm lớp chồng, kết luận thành nhãn hình; sửa (#20 vòng 2): nhãn "vòng 1", hàng mang tên lượt và phép cộng, `data-fragment-index`; sửa (vòng 3, M1-5): chú giải "góc trái: trung tâm", "góc phải: uy tín", "= số cạnh vào".

#### `lec04-s01-12` — Ứng dụng của ba bài toán

- **Chức năng:** bước 3 (ứng dụng), một bảng chung cho ba bài toán (lý do ở §12, T8); mỗi hàng một hệ thống thật và vai trò của phép xếp hạng trong hệ thống; mọi hệ thống có nguồn ở ghi chú diễn giả.
- **Việc của sinh viên; sản phẩm:** nối mỗi hệ thống với bài toán của nó và nói thuật toán làm gì trong hệ thống.
- **Nguồn:** khối ứng dụng của §1.1, §1.2, §1.3; `lec-04-topic-02`, `-03`, `-04`.
- **Mặt trang:** bảng `Bài toán | Hệ thống | Vai trò`, mỗi bài toán một hệ thống, mỗi ô ≤ 6 chữ (`CELL6`):
  - "theo chủ đề | Pinterest Pixie | gợi ý, quay về ảnh gốc"
  - "liên kết rác | Google Search | nhãn: liên kết người dùng đăng"
  - "hai vai trò | Twitter WTF | uy tín: tài khoản gợi ý"
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 150 âm tiết):** WTF của Twitter đi ngẫu nhiên có quay về người dùng để tìm vòng tin cậy, rồi dùng SALSA, cùng họ với HITS: vòng tin cậy là bên trung tâm, tài khoản có điểm uy tín cao được gợi ý. Pixie của Pinterest đi ngắn nhiều lần, quay về các ghim (pin, ảnh người dùng lưu) của truy vấn, gợi ý ghim được ghé nhiều. Chính sách chống nội dung rác của Google Search coi bình luận chứa liên kết tối ưu hóa là liên kết rác và đề nghị gắn giá trị `ugc`. TrustRank được đánh giá trên AltaVista 2003, khoảng 31 triệu website; khối lượng rác trên Yahoo! 2004, khoảng 73,3 triệu máy chủ. Nguồn: ghi chú bài giảng Bài 04, §1.1–1.3; Gupta và cộng sự 2013, §5.1–5.2; Eksombatchai và cộng sự 2018, §3.1; Google Search Central; Gyöngyi và cộng sự 2004, §6.1; 2006, §4.1.
- **NT30:** so sánh (bảng). **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 6. **note-topic-id:** `lec-04-topic-02`, `-03`, `-04`. **Quyết định:** sửa (#26, #7): cột vai trò; bỏ NetworkX, TrustRank, SALSA, PageRank cá nhân hóa và định danh mã khỏi mặt trang; hàng liên kết rác là Google Search; AltaVista, Yahoo! xuống ghi chú diễn giả; sửa (#21 vòng 2): cột vai trò nói thuật toán làm gì, tên hệ thống rút gọn, không định danh mã; sửa (vòng 3, M1-4, TB-10): tên hệ thống đầy đủ, ô vai trò Pixie, Google, WTF mới (≤ 6 chữ).

### Mạch 2 — Xếp hạng theo chủ đề: PageRank theo chủ đề (`#/2`, 11 trang, 25 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán theo chủ đề: định nghĩa (`s02-01`), tính chất có chứng minh và hệ quả cho thuật toán (`s02-02`, gộp hai trang cũ), ý tưởng so với Thuật toán 03.12 có hình đồ thị bốn trang (`s02-03`), listing (`s02-04`), chạy tay ▶ mang câu hỏi của mạch (`s02-05`), cài đặt (`s02-06`), tính đúng (`s02-07`), hội tụ (`s02-08`), chi phí gồm bộ nhớ, số vòng xấu nhất và thực tế (`s02-09`), bài tập (`s02-10`). Ví dụ của mạch: Ví dụ 04.4. Hình của mạch: `bon-trang-dich-chuyen-slide.svg`, cỡ lớn ở `s02-03` (tô `\tA`, `\tB`), cỡ nhỏ ba lớp chồng (`figure.handrun-stack`) ở `s02-05`.

#### `lec04-s02-00` — Xếp hạng theo chủ đề: PageRank theo chủ đề (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." trong `span.strand-number`; `h2` "Xếp hạng theo chủ đề: PageRank theo chủ đề"; `p.strand-lead` "Người quan tâm B, D cần B, D lên đầu mà không lưu sẵn một véc-tơ cho mỗi người." (19 âm tiết ≤ 25; không công thức); `p.strand-keys` "phân phối dịch chuyển · giữ phân phối · chạy tay · hội tụ · chi phí một vòng".
- **Ghi chú diễn giả (khoảng 60 âm tiết):** PageRank chung xếp A đầu, còn B, C, D đồng hạng 0,226. Lưu sẵn một véc-tơ cho mỗi người dùng tốn $8\cdot10^{18}$ byte. Phần tiếp giữ phép lặp của Bài 03 và chỉ đổi nơi người lướt dịch chuyển tới, chứng minh phép lặp đúng và hội tụ với mọi phân phối, rồi đếm $1{,}3\cdot10^{12}$ phép toán cho mỗi phân phối mới. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §1.1 (Ví dụ 04.1), §2; Leskovec, Rajaraman và Ullman 2020, §5.3</p>
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề; dòng dẫn 19 âm tiết). **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-05`. **Quyết định:** sửa (vòng 2 #22: «lên đầu» thay «vượt C», khớp ghi chú và hàng PageRank chung ở trang chạy tay; vòng 1 #29: câu dẫn nêu vấn đề, thay khuôn cũ).

#### `lec04-s02-01` — PageRank theo chủ đề (topic-sensitive PageRank)

- **Chức năng:** bước 4, phần định nghĩa; công thức trung tâm của mạch (NT31).
- **Việc của sinh viên; sản phẩm:** đọc ba số hạng; kiểm hàng B của $r^*_v$ bằng dòng thế số.
- **Nguồn:** §1.1, Định nghĩa 04.1; `lec-04-topic-02` (định nghĩa đứng ở §1.1 của ghi chú, lên deck ở mạch 2 để mạch 1 chỉ đặt bài toán).
- **Mặt trang:**
  - "**Định nghĩa.** $r^*_v$ là điểm cố định của $F_v$:"
  - $$F_v(r)_i=\underbrace{\beta\textstyle\sum_{j\to i}r_j/d_j}_{(1)}+\underbrace{\beta\,\delta(r)/n}_{(2)}+\underbrace{(1-\beta)\,v_i}_{(3)}$$
  - `.formula-legend`: "(1) theo liên kết, chia $d_j$ · (2) nút cụt $\delta$, chia đều · (3) về $S$"
  - "Phân phối dịch chuyển (teleport distribution) của $S$:"
  - $$(v_S)_i=\begin{cases}1/\lvert S\rvert, & i\in S\\ 0, & i\notin S\end{cases}$$
  - dòng thế số, một khối `aligned` hai dòng, không nhãn chữ:
    $$\begin{aligned}S=\{\mathrm B,\mathrm D\},\ \beta=\tfrac45:\quad r^*_v&=\Big(\tfrac9{35},\tfrac{59}{210},\tfrac{19}{105},\tfrac{59}{210}\Big)\\ r^*_{v,\mathrm B}&=\tfrac45\Big(\underbrace{\tfrac13\cdot\tfrac9{35}}_{\mathrm A\to\mathrm B}+\underbrace{\tfrac12\cdot\tfrac{59}{210}}_{\mathrm D\to\mathrm B}\Big)+\underbrace{0}_{(2)}+\underbrace{\tfrac15\cdot\tfrac12}_{(3)}=\tfrac{59}{210}\end{aligned}$$
  - "**Trực quan.** Người lướt nhảy về $S$."
- **Hình:** không (trang công thức; hình đồ thị bốn trang có mũi tên dịch chuyển ở trang ý tưởng, nơi so với Thuật toán 03.12). Không tô màu (không có biểu diễn thứ hai trên trang).
- **Ghi chú diễn giả (khoảng 110 âm tiết):** người lướt web đi theo liên kết với xác suất $\beta$ và nhảy về một trang chọn đều trong $S$ với xác suất $1-\beta$. $d_j$ là bậc ra của $j$, $\delta(r)$ là tổng điểm trên nút cụt, như Bài 03; người lướt không nhảy về mọi trang như ở Bài 03. Dòng thế số kiểm hàng B của điểm cố định: A có ba liên kết ra nên B nhận một phần ba điểm của A; D có hai nên B nhận nửa điểm của D; đồ thị không có nút cụt nên số hạng (2) bằng 0; $v_{\mathrm B}=1/2$. Khi $v=u$, $F_v$ là $F$ của Bài 03. Khi $v$ không đều trên một tập, $r^*_v$ còn gọi là PageRank cá nhân hóa. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §1.1 (Định nghĩa 04.1); Leskovec, Rajaraman và Ullman 2020, §5.3.2</p>
- **NT30:** công thức có nhãn. **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-02`. **Quyết định:** sửa (vòng 3, M2-Đ4: $\beta$ vào đầu dòng thế số; legend nêu $d_j$, $\delta$; Trực quan rút còn «Người lướt nhảy về $S$.», vế tương phản xuống ghi chú diễn giả; vòng 2 #23: dòng thế số thành khối hiển thị hai dòng có véc-tơ đủ, nhãn ký hiệu $\mathrm A\to\mathrm B$, $\mathrm D\to\mathrm B$, (2), (3), không chữ Việt trong `\text{}`; không thêm câu hẹn trước định lý hội tụ (cấm chỉ đường); vòng 1 #30: dòng $v_S$ thay cụm «với $v$ là một phân phối dịch chuyển», thuật ngữ tiếng Anh chuyển sang dòng $v_S$; Trực quan theo người lướt; legend rút).

#### `lec04-s02-02` — $F_v$ biến phân phối thành phân phối

- **Chức năng:** bước 4, tính chất của bài toán (Mệnh đề 04.3) với chứng minh một dòng và hệ quả cho thuật toán; gộp hai trang cũ (mệnh đề có câu hỏi, lời giải). Câu hỏi của mạch chuyển sang trang chạy tay ▶.
- **Việc của sinh viên; sản phẩm:** đọc chứng minh bằng ba số hạng (1)(2)(3) của định nghĩa; nêu vì sao thuật toán khởi tạo $r^0=v$.
- **Nguồn:** §2.1, Mệnh đề 04.3 và chứng minh; `lec-04-topic-06`.
- **Mặt trang:**
  - "**Mệnh đề.** Với phân phối $v$, $r$: $F_v(r)$ là phân phối."
  - $$\sum_iF_v(r)_i=\underbrace{\textstyle\sum_i\big[(1)+(2)\big]}_{=\ \beta\sum_jr_j\ =\ \beta}+\underbrace{\textstyle\sum_i(3)}_{=\ (1-\beta)\sum_iv_i\ =\ 1-\beta}=1,\qquad F_v(r)_i\ge0$$
  - "**Trực quan.** Mỗi trang, cả nút cụt (2), gửi đi $\beta$ phần điểm."
  - "**Hệ quả.** Mọi $r^t$ là phân phối:"
  - $$r^0=v,\qquad r^{t+1}=F_v(r^t)$$
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 90 âm tiết):** Trang $j$ có liên kết gửi $\beta r_j/d_j$ cho mỗi trang nó trỏ tới, tổng là $\beta r_j$; nút cụt $j$ góp $\beta r_j$ vào $\delta$, chia đều cho $n$ trang. Theo liên kết hay chia đều khi cụt, mỗi trang gửi đi đúng $\beta$ phần điểm, nên tổng của (1) và (2) là $\beta$ lần tổng của $r$. Phần dịch chuyển (3) thêm $(1-\beta)$ lần tổng của $v$. Mọi số hạng không âm, nên $F_v(r)$ không âm. Do đó tổng là $\beta+(1-\beta)=1$. Thuật toán khởi tạo bằng $v$ để mọi vòng là phân phối; tính chất này là bước duy trì của phần tính đúng. Nếu quên chia cho $\lvert S\rvert$, $v=(0,1,0,1)$ có tổng 2 và mọi vòng có tổng 2. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.1 (Mệnh đề 04.3); Leskovec, Rajaraman và Ullman 2020, §5.3.2</p>
- **NT30:** công thức có nhãn (chứng minh trong công thức hiển thị). **Số đếm:** 31 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-06`. **Quyết định:** gộp (vòng 3, M2-Đ3: Trực quan nêu nút cụt cũng gửi đi $\beta$ qua số hạng (2); phép lặp định nghĩa $r^t$ chuyển vào công thức hiển thị; câu đầy đủ «qua liên kết (1), hay chia đều nếu là nút cụt (2)» vượt LINE20 và đẩy trung vị mạch quá 30, nên rút; vòng 2 #26: chứng minh viết bằng (1)(2)(3) của định nghĩa, bỏ $\bar M$; vế không âm trong công thức hiển thị; Trực quan nói vì sao (1) + (2) bằng $\beta$; vòng 1 #34, #35, #36: gộp hai trang cũ; câu hỏi với $v=(0,1,0,1)$ bỏ; hệ quả $r^0=v$ lên mặt trang; Trực quan bằng lời).

#### `lec04-s02-03` — Lặp $F_v$ như PageRank, chỉ đổi nơi dịch chuyển

- **Chức năng:** bước 5 (ý tưởng; tiêu đề dạng câu 12 âm tiết), so với Thuật toán 03.12 «tương tự … nhưng khác ở hai chỗ».
- **Việc của sinh viên; sản phẩm:** chỉ hai chỗ khác Thuật toán 03.12 (dòng cập nhật và khởi tạo); đọc trên hình phần mỗi đỉnh nhận.
- **Nguồn:** §1.1 (đoạn mô hình người lướt), §2.2 (đoạn ý tưởng); `lec-04-topic-07`.
- **Mặt trang:**
  - hai cột `div.ex-grid2`: cột trái là hai công thức **chồng dọc**, mỗi hàng một nhãn ở ô trái và một công thức hiển thị căn trái; hai công thức có cùng phần đầu nên số hạng `\tA` thẳng cột; cột phải là hình:
    - "Bài 03:" $$r'_i\leftarrow\tB{\beta z_i}+\tfrac{\beta\delta}{n}+\tA{\tfrac{1-\beta}{n}}$$
    - "Theo chủ đề:" $$r'_i\leftarrow\tB{\beta z_i}+\tfrac{\beta\delta}{n}+\tA{(1-\beta)v_i}$$
  - "Khởi tạo $r\leftarrow v$ thay cho $r\leftarrow u$."
  - "Trang của $S$ nhận phần dịch chuyển; trang $S$ trỏ tới nhận theo liên kết."
- **Hình:** `bon-trang-dich-chuyen-slide.svg` (mới, thay `hai-nhanh-di-chuyen-slide.svg`), cỡ lớn bên phải hai công thức. Đồ thị bốn trang theo bố cục của `hinh-5-15-slide.svg`; B, D viền đôi, nhãn "tập S". Cạnh nét liền (`term-b`) ghi tỷ lệ của điểm trang nguồn: ba cạnh ra của A "×1/3", hai cạnh ra của B và của D "×1/2", cạnh C → A "×1". Một ô nét đứt nhãn "nhảy 1 − β" với hai mũi tên nét đứt (`term-a`) tới B và D, mỗi mũi tên ghi lượng cố định mỗi vòng "+1/10"; không mũi tên nào tới A, C. Chú giải: "nhánh β: theo liên kết", "nhánh 1 − β: về S" (5 âm tiết mỗi nhãn). Màu trùng `\tB{\beta z_i}` và `\tA{(1-\beta)v_i}` của công thức; hai loại mũi tên còn phân biệt bằng nét. Câu khẳng định của hình: dòng cuối của mặt trang.
- **Ghi chú diễn giả (khoảng 90 âm tiết):** Thuật toán 03.12 cộng cho mọi trang cùng một phần chung: phần bù và phần dịch chuyển chia đều cho $n$ trang. Ở đây phần bù vẫn chia đều, còn phần dịch chuyển đi theo $v$, nên chỉ B, D nhận $\tfrac15\cdot\tfrac12=\tfrac1{10}$ mỗi vòng. A không thuộc $S$ nhưng vẫn có điểm, vì B trỏ tới A. Cộng riêng từng trang tốn thêm $n$ phép toán mỗi vòng. Thủ tục MỘT-VÒNG-DỊCH-CHUYỂN của Bài 03 chỉ đổi dòng cập nhật; khởi tạo đổi từ $u$ sang $v$. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §1.1, §2.2; Leskovec, Rajaraman và Ullman 2020, §5.3.2</p>
- **NT30:** quá trình và cấu trúc (đồ thị có mũi tên dịch chuyển), so sánh (hai công thức cạnh nhau). **Số đếm:** 26 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-07`. **Quyết định:** sửa (vòng 2 #30: hai công thức chồng dọc, thẳng cột ở số hạng khác nhau; nhãn hình «×1/3» là tỷ lệ, «+1/10» là lượng; vòng 1 #32, #37: hình H1 thay hình hai nhánh, tô `\tA`/`\tB`; hai dòng công thức thay bảng ba hàng; câu về trang của $S$ và trang $S$ trỏ tới).

#### `lec04-s02-04` — Thuật toán: PageRank theo chủ đề

- **Chức năng:** bước 6 (listing); hai thủ tục, nhãn bước trùng ghi chú.
- **Việc của sinh viên; sản phẩm:** chỉ ba dòng khác Thuật toán 03.12; nói mỗi hàm con trả gì.
- **Nguồn:** §2.2, Thuật toán 04.4; `lec-04-topic-07`.
- **Mặt trang:**
  - "**Đầu vào:** $G,\beta,v,\tau,K$."
  - "**Đầu ra:** $r$ và số vòng đã chạy."
  - hai cột `div.ex-grid2`:

```
PAGERANK-THEO-CHỦ-ĐỀ(G, β, v, τ, K)
  r ← v                 ▷ khởi tạo
  với t = 0, 1, …, K − 1:
    r′ ← MỘT-VÒNG-THEO-CHỦ-ĐỀ(
            G, r, β, v) ▷ một vòng
    Δ ← ĐỘ-THAY-ĐỔI(r, r′) ▷ đo thay đổi
    r ← r′
    nếu Δ ≤ τ:
      trả (r, t + 1)    ▷ dừng
  trả (r, K)
```

```
MỘT-VÒNG-THEO-CHỦ-ĐỀ(G, r, β, v)
  δ ← TỔNG-NÚT-CỤT(G, r)
                    ▷ tổng nút cụt
  z ← MỘT-VÒNG(G, r)  ▷ chia điểm
  e ← βδ/n            ▷ phần bù
  với mọi trang i:    ▷ dịch chuyển
    r′ᵢ ← βzᵢ + e + (1 − β)vᵢ
  trả r′
```

  - hai khung viền đậm, nhãn chữ đặt ngoài `<pre>`: khung quanh dòng `r ← v` của cột trái, nhãn "thay $r\leftarrow u$"; khung quanh dòng `e ← βδ/n` và hai dòng *dịch chuyển* của cột phải, nhãn "khác Bài 03"
  - "**Nhắc lại:** TỔNG-NÚT-CỤT: tổng $r$ ở nút cụt; MỘT-VÒNG: $z_i=\sum_{j\to i}r_j/d_j$; ĐỘ-THAY-ĐỔI: $\lVert r'-r\rVert_1$."
- **Hình:** không (listing).
- **Ghi chú diễn giả (khoảng 80 âm tiết):** đọc listing theo nhãn: $v$ là phân phối dịch chuyển; *khởi tạo* từ $v$ chứ không từ $u$; *một vòng* gọi thủ tục bên phải; *đo thay đổi* lấy chuẩn $\ell_1$ của hiệu hai vòng; *dừng* khi độ thay đổi không quá $\tau$, nhiều nhất $K$ vòng. Bên phải, *phần bù* tính một lần mỗi vòng và chỉ còn $\beta\delta/n$; Bài 03 gộp nó với $(1-\beta)/n$ thành một phần chung. *Dịch chuyển* cộng $(1-\beta)v_i$ riêng cho từng trang. Ba hàm con gọi lại nguyên văn từ Bài 03. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.2 (Thuật toán 04.4); Leskovec, Rajaraman và Ullman 2020, §5.3.2</p>
- **NT30:** listing. **Số đếm:** 28 ngoài `<pre>` (đo; trần 40); `<pre>` 10 và 8 dòng (≤ 14 mỗi cột), mọi dòng ≤ 40 ký tự. **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-07`. **Quyết định:** sửa (vòng 3, M2-Đ7: «▷ đo thay đổi» lên dòng `Δ ←` (40 ký tự); «▷ một vòng» giữ ở dòng đối số, vì đặt lên dòng gọi hàm thì dòng dài 42 ký tự, quá 40; vòng 2 #27: hai khung khớp hai chỗ khác ở trang ý tưởng, khung thứ nhất quanh `r ← v`, khung thứ hai thêm dòng `e`; vòng 1 #4: Đầu vào, Đầu ra mỗi nhãn một dòng; #38: Nhắc lại nêu giá trị trả, khung có nhãn chữ quanh dòng *dịch chuyển*, dòng `<pre>` ≤ 40 ký tự).

#### `lec04-s02-05` — Ví dụ: chạy tay trên đồ thị bốn trang ▶

- **Chức năng:** bước 6, chạy tay ngay sau listing (`data-handrun="true"`); ví dụ của mạch (NT23); câu hỏi của mạch (NT33), lời giải ở fragment.
- **Việc của sinh viên; sản phẩm:** chọn phương án cho A sau vòng 1 trước khi fragment 2 hiện; tính vòng 1 từ trọng số trên cạnh của hình; đọc ra vì sao B hơn C đúng $\tfrac1{10}$.
- **Nguồn:** §2.2, Ví dụ 04.4; §1.1 (giới hạn $r^*_v$); `lec-04-topic-07`.
- **Mặt trang:**
  - bố cục hai cột: cột trái là hình nhỏ và, dưới hình, công thức của vòng 1; cột phải là bảng.
  - "$\beta=\tfrac45$, $\tau=\tfrac1{10}$"
  - "**Câu hỏi:** A sau vòng 1: (a) 0; (b) $\tfrac15$; (c) $\tfrac14$."
  - bảng `$t$ | $\mathrm A$ | $\mathrm B=\mathrm D$ | $\mathrm C$ | $\Delta_{t-1}$` (cột cuối là $\Delta_{t-1}=\lVert r^t-r^{t-1}\rVert_1$, thay đổi so với hàng trên, cùng quy ước với các bảng chạy tay khác), mỗi hàng một fragment: "0 | 0 | 1/2 | 0 | —"; "1 | 1/5 | 3/10 | 1/5 | $\tfrac45>\tau$"; "2 | 7/25 | 41/150 | 13/75 | $\tfrac4{25}>\tau$"; "3 | 31/125 | 71/250 | 23/125 | $\tfrac8{125}\le\tau$, *dừng*"; hai hàng cuối ghi số thập phân: "$r^*_v$ | 0,257 | **0,281** | 0,181 | —" và "PageRank chung | **0,321** | 0,226 | 0,226 | —"; ô đứng đầu mỗi hàng in đậm và có viền, không chỉ dựa vào màu.
  - fragment 1, *khởi tạo*: hàng $t=0$ ($r^0=v$).
  - fragment 2, vòng 1: "*chia điểm:*" và "*dịch chuyển:*" đứng đầu hai cột của công thức hiển thị
    $$\delta=0,\ e=0;\qquad z_{\mathrm A}=\tfrac12\cdot\tfrac12=\tfrac14,\quad r^1_{\mathrm A}=\tfrac45\cdot\tfrac14=\tfrac15;\qquad z_{\mathrm B}=\tfrac12\cdot\tfrac12=\tfrac14,\quad r^1_{\mathrm B}=\tfrac45\cdot\tfrac14+\tfrac15\cdot\tfrac12=\tfrac3{10}$$
    (nhãn *tổng nút cụt*, *phần bù* ứng với $\delta=0$, $e=0$ ở đầu công thức; ba dòng `aligned` ở 390 px), hàng $t=1$ và "**Lời giải:** (b)."
  - fragment 3: hàng $t=2$; fragment 4: hàng $t=3$ với ô *dừng*.
  - fragment 5: hai hàng $r^*_v$, PageRank chung và "PageRank chung: $\mathrm B=\mathrm C$; còn $r_{\mathrm B}-r_{\mathrm C}=\tfrac1{10}$."
- **Hình:** `bon-trang-dich-chuyen-slide.svg` cỡ nhỏ trong `figure.handrun-stack` (thêm `s02-05` vào danh sách trang dùng lớp chồng ở mục 2 của `storyboard-chung.md`); các lớp chỉ thêm, không ẩn:
  - lớp nền, đứng sẵn: đồ thị với nhãn cạnh "×1/3", "×1/2", "×1" như hình cỡ lớn, hai mũi tên dịch chuyển nét đứt "+1/10";
  - lớp 1, cùng fragment 1 (*khởi tạo*): ô nhỏ cạnh mỗi đỉnh ghi $r^0$: "0" ở A, C, "1/2" ở B, D;
  - lớp 2, cùng fragment 2 (vòng 1): viền đậm hai cạnh vào A (B → A, C → A), nhãn "z_A = 1/4" và "không +1/10" cạnh A; không ghi điểm vòng mới lên đỉnh;
  - lớp 3, cùng fragment 5: tô nền nhạt hai cặp cạnh vào B và C (từ A, từ D), viền và nhãn "cùng nguồn vào" giữa B và C, nhãn "B hơn 1/10" cạnh B.
  - Mọi nhãn ≤ 5 âm tiết; phần được tô có viền và nhãn, không chỉ màu. Công thức trên trang không tô màu.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** hiểu nhầm sau mỗi phương án sai: (a) nghĩ trang ngoài $S$ có điểm 0, trong khi B trỏ tới A nên A nhận nửa điểm của B; (c) lấy $z_{\mathrm A}=\tfrac14$ mà quên nhân $\beta$. Phân số của $r^*_v$ là $(9/35,59/210,19/105,59/210)$, PageRank chung là $(9/28,19/84,19/84,19/84)$. Cột cuối ở hàng $t$ là $\Delta_{t-1}$, đo ngay khi tính xong vòng $t$; ở vòng 3, $\Delta_2=\tfrac8{125}=0{,}064$ không quá $\tau$, nên thuật toán trả $(r^3,3)$. B và C nhận cùng phần theo liên kết, vì cả hai nhận $\tfrac13$ điểm của A và $\tfrac12$ điểm của D; từ vòng 1, B hơn C đúng phần dịch chuyển $\tfrac15\cdot\tfrac12$. PageRank chung xếp A đầu, B, C, D bằng nhau; ở đây B, D lên đầu, C xuống $0{,}181$. Kiểm: $r^3$ có tổng $\tfrac{62+71+46+71}{250}=1$. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.2 (Ví dụ 04.4), §1.1; Leskovec, Rajaraman và Ullman 2020, §5.3.2</p>
- **NT30:** vết thực thi (bảng một hàng mỗi vòng) và cấu trúc (đồ thị có trọng số cạnh). **Số đếm:** 29 (đo; trần 30). **Fragment:** 5. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-07`. **Quyết định:** sửa (vòng 3, M2-Đ5: hai hàng cuối ghi số thập phân, ô đứng đầu in đậm có viền; TB-1: tiêu đề cột $\Delta_{t-1}$; vòng 2 #22: hàng PageRank chung, dòng cuối nêu B = C ở PageRank chung; #24: hình thành lớp chồng ba lớp, ô thay đổi ghi «> τ» ở mọi hàng, $\delta=0$, $e=0$ vào công thức; #30: hai cột, hình và công thức vòng 1 bên trái, bảng bên phải; dòng cuối bỏ «từ vòng 1» (hàng $t=1$ và nhãn «B hơn 1/10» mang ý này) để giữ ≤ 30; vòng 1 #39: hình H1 nhỏ thay dòng «chia điểm… các $z_i$ khác»; cột thay đổi so với hàng trên; hàng giới hạn và dòng B − C; câu hỏi mạch chuyển tới đây; dòng tính có hai quan hệ đưa vào công thức hiển thị, #3).

#### `lec04-s02-06` — Cài đặt PageRank theo chủ đề

- **Chức năng:** bước 7; chỉ điểm cần lưu ý, không mã (NT-DSFA-16(e)).
- **Việc của sinh viên; sản phẩm:** nêu cách phát hiện mỗi lỗi.
- **Nguồn:** §2.3, §2.4 (chứng minh Mệnh đề 04.5, «không ghi vào $r$»); `pagerank_chu_de.py` (`mot_vong_theo_chu_de`, `pagerank_theo_chu_de`); `lec-04-topic-08`.
- **Mặt trang:** ba lỗi, mỗi lỗi một hậu quả:
  - "$v$ thiếu một trang: phép tra $v_i$ báo lỗi."
  - "Quên chia cho $\lvert S\rvert$: tổng điểm thành $\lvert S\rvert$."
  - "Ghi đè $r$ giữa vòng: kết quả không còn là $F_v(r)$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 110 âm tiết):** hàm của gói giữ đúng tên thủ tục, viết thường không dấu, và gọi lại ba hàm tổng nút cụt, một vòng, độ thay đổi của Bài 03. Đồ thị là từ điển trang tới danh sách đích; nút cụt có danh sách rỗng; $v$ là từ điển trên mọi trang; thiếu một trang thì phép tra trọng số báo lỗi khóa. Với $S=\{\mathrm B,\mathrm D\}$ mà quên chia, $v=(0,1,0,1)$ và mọi vòng có tổng 2. Ghi đè $r$ giữa vòng làm các trang sau đọc điểm mới, nên $z$ trộn điểm cũ và mới, bất biến hỏng. Phép tự kiểm rẻ: tổng $r$ bằng 1 sau mỗi vòng. Truyền phân số cho kết quả khớp bảng chạy tay; số thực chạy nhanh. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.3, §2.4</p>
- **NT30:** —(ba lỗi, mỗi lỗi một hậu quả). **Số đếm:** 28 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-08`. **Quyết định:** sửa (vòng 2 #29: mỗi lỗi một hậu quả cụ thể, ba dòng; «tổng thành $\lvert S\rvert$» thay số 2 chỉ đúng khi $\lvert S\rvert=2$; vòng 1 #8: tiêu đề; #40: còn hai ý, bỏ ý từ điển và số vòng; số vòng chuyển sang trang chi phí).

#### `lec04-s02-07` — Tính đúng: PageRank theo chủ đề

- **Chức năng:** bước 8 (đánh giá: bất biến, khởi tạo–duy trì–kết thúc); trần 40 theo công cụ.
- **Việc của sinh viên; sản phẩm:** gắn mỗi số hạng của $F_v$ với một phần của dòng *dịch chuyển*.
- **Nguồn:** §2.4, Mệnh đề 04.5 và chứng minh; `lec-04-topic-09`.
- **Mặt trang:**
  - "**Bất biến** (số học chính xác): sau vòng $t$, $r=r^t$ là phân phối, với"
  - $$r^0=v,\qquad r^{t+1}=F_v(r^t).$$
  - danh sách ba ý:
    - "*khởi tạo:* $r^0=v$, phân phối."
    - "*duy trì:* $F_v$ giữ phân phối; *dịch chuyển* cộng đủ ba số hạng:"
    - $$\underbrace{\beta z_i}_{(1)}+\underbrace{e}_{(2)}+\underbrace{(1-\beta)v_i}_{(3)}=F_v(r)_i$$
    - "*kết thúc:* dừng khi $\Delta\le\tau$; $\Delta=0$ cho $r=r^*_v$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 80 âm tiết):** *chia điểm* trả $z_i=\sum_{j\to i}r_j/d_j$, nên $\beta z_i$ là số hạng (1); *phần bù* $e=\beta\delta/n$ là số hạng (2); $(1-\beta)v_i$ là số hạng (3). Một vòng ghi vào $r'$ và không đọc điểm mới, nên $r'=F_v(r^t)=r^{t+1}$. Mệnh đề về tính giữ phân phối cho phần còn lại của bước duy trì. Khi $\Delta=0$, vòng mới trùng vòng cũ, tức $r=F_v(r)$, nên $r$ là điểm cố định $r^*_v$. Dừng với $\Delta\le\tau$ và $\tau>0$ thì $r$ chỉ xấp xỉ $r^*_v$. Một vòng không ghi vào $r$, nên bước duy trì đúng. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.4 (Mệnh đề 04.5)</p>
- **NT30:** công thức có nhãn (ba số hạng gắn với dòng *dịch chuyển*). **Số đếm:** 40 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-09`. **Quyết định:** sửa (vòng 3, M2-Đ2: *kết thúc* giữ điều kiện dừng thật, trường hợp $\Delta=0$ cho $r=r^*_v$ (Mệnh đề 04.5(b)); bỏ cận $\tfrac{\beta}{1-\beta}\tau$ vì chưa phát biểu, cận ở trang hội tụ; cụm «không ghi vào $r$» ở ghi chú diễn giả vì trang ở 40; vòng 2 #25: *kết thúc* xét điều kiện dừng thật $\Delta\le\tau$ và cho cận sai số, không câu chỉ đường; trần 40 theo công cụ; vòng 1 #41: bước duy trì nối (1)(2)(3) với $\beta z_i$, $e$, $(1-\beta)v_i$; bỏ «$\Delta\le\tau>0$» và dòng chỉ đường; định nghĩa bất biến chuyển vào công thức hiển thị để về ≤ 40).

#### `lec04-s02-08` — Hội tụ với mọi phân phối dịch chuyển

- **Chức năng:** bước 8 (hội tụ, cận sai số); công thức trung tâm thứ hai (NT31).
- **Việc của sinh viên; sản phẩm:** tính cận từ $\Delta_1=\tfrac4{25}$ ở hàng $t=2$ của bảng chạy tay và so với sai số thật.
- **Nguồn:** §2.4, Định lý 04.6, Ví dụ 04.5; `lec-04-topic-09`.
- **Mặt trang:**
  - "**Định lý.** Với mọi phân phối $v$, $r^0$: $r^*_v$ duy nhất và"
  - $$\lVert r^t-r^*_v\rVert_1\le\beta^t\underbrace{\lVert r^0-r^*_v\rVert_1}_{\le\,1+1},\qquad\lVert r^{t+1}-r^*_v\rVert_1\le\underbrace{\frac{\beta}{1-\beta}}_{(1)\;=\;\beta+\beta^2+\cdots}\;\underbrace{\Delta_t}_{(2)\;=\;\lVert r^{t+1}-r^t\rVert_1}$$
  - `.formula-legend`: "(1) cộng các vòng sau · (2) đo được mỗi vòng"
  - $$\Delta_t\le\tau\ \Longrightarrow\ \lVert r^{t+1}-r^*_v\rVert_1\le4\tau\ \ \big(\beta=\tfrac45\big);\qquad \lVert r^2-r^*_v\rVert_1=\tfrac8{175}\approx0{,}046\ \le\ 4\underbrace{\tfrac4{25}}_{\Delta_1\,(t=2)}=0{,}64$$
  - "**Trực quan.** Hai véc-tơ nhận cùng phần dịch chuyển, nên khác biệt nhân $\beta$ mỗi vòng."
- **Hình:** không (dòng thế số mang cặp sai số–cận).
- **Ghi chú diễn giả (khoảng 90 âm tiết):** $r^{t+1}=F_v(r^t)$ là phép lặp của thuật toán. $F_v(x)-F_v(y)=\beta\bar M(x-y)$: phần dịch chuyển triệt tiêu, và $\bar M$ không tăng chuẩn $\ell_1$, nên khoảng cách giảm ít nhất $\beta$ lần mỗi vòng. Hai phân phối cách nhau không quá 2, nên sai số sau $t$ vòng không quá $2\beta^t$. Cận theo $\Delta_t$: thay đổi ở mỗi vòng sau nhỏ hơn vòng trước ít nhất $\beta$ lần, nên phần còn đi được không quá $(\beta+\beta^2+\cdots)\Delta_t$; hệ số $\beta/(1-\beta)$ bằng 4 khi $\beta=4/5$. $\Delta_1=\tfrac4{25}$ nằm ở hàng $t=2$ của bảng chạy tay. Vậy nên khi thuật toán dừng ở $\Delta_t\le\tau$, sai số không quá $4\tau$; muốn sai số $10^{-3}$ thì chọn $\tau=2{,}5\cdot10^{-4}$. Cận $0{,}64$ lớn gấp 14 lần sai số thật nhưng đúng với mọi đồ thị cùng $\beta$ và mọi $v$. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.4 (Định lý 04.6, Ví dụ 04.5); Leskovec, Rajaraman và Ullman 2020, §5.3.2</p>
- **NT30:** công thức có nhãn. **Số đếm:** 38 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-09`. **Quyết định:** sửa (vòng 3, M2-Đ1, TB-1, TB-4: nhãn (1) $=\beta+\beta^2+\cdots$, nhãn (2) định nghĩa $\Delta_t$, nhãn $\le1+1$; legend (1) «cộng các vòng sau»; dòng thế số ghi $\beta=\tfrac45$ và nhãn $\Delta_1\,(t=2)$, chỉ ký hiệu, không chữ Việt trong `\text{}`; không làm hình H2 tùy chọn vì trần 30 buộc bỏ legend; vòng 2 #25: $2\beta^t$ thành công thức hiển thị có nhãn $\le2$ dưới khoảng cách ban đầu; «$\Delta_t\le\tau\Rightarrow$ sai số $\le4\tau$» trong công thức hiển thị cạnh dòng thế số; vòng 1 #8: tiêu đề bỏ tiền tố «Định lý:»; #42: giả thiết «mọi phân phối $v$, $r^0$», legend nêu vai trò, Trực quan về khác biệt nhân $\beta$; không thêm «khoảng cách ≤ 2», để ở ghi chú diễn giả).

#### `lec04-s02-09` — Chi phí: PageRank theo chủ đề

- **Chức năng:** bước 8 (chi phí): bảng bước × phép toán mỗi vòng, bộ nhớ, số vòng xấu nhất, đủ chính xác và thực tế, quy mô Web; câu nối sang cải tiến.
- **Việc của sinh viên; sản phẩm:** cộng bảng ra $5n+\ell$; giải $2\beta^K\le\varepsilon$ ra 86; nhân hai số ra $1{,}3\cdot10^{12}$.
- **Nguồn:** §2.2 (bảng chi phí của Thuật toán 04.4), §2.4 (Mệnh đề 04.7 và đoạn sau), §2.3 (số vòng số thực); `lec-04-topic-09`.
- **Mặt trang:**
  - bảng `Mục | Chi phí`: "*tổng nút cụt*, *đo thay đổi* | $2n$"; "*chia điểm* | $n+\ell$"; "*phần bù*, *dịch chuyển* | $2n$ (Bài 03: $n$)"; "một vòng | $5n+\ell$"; "bộ nhớ | $16n$ byte cho $r,r'$, cộng $v$"; "số vòng tốt nhất | 1 ($\Delta_0\le\tau$)"; "xấu nhất, bảo đảm $\varepsilon$ | 86"; "thường gặp, bốn trang, $\tau=10^{-8}$ | 20–23 (B, D: 21)".
  - $$2\beta^{K}\le\varepsilon\iff K\ge\frac{\ln(2/\varepsilon)}{\ln(1/\beta)},\qquad K_\varepsilon=86\ \ \big(\lVert r^{K}-r^*_v\rVert_1\le10^{-8},\ \forall v\big)$$
  - "Mỗi truy vấn:"
  - $$86\,(5n+\ell)=86\cdot1{,}5\cdot10^{10}\approx1{,}3\cdot10^{12}\quad(n=10^9,\ \ell=10^{10})$$
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 100 âm tiết):** mô hình đếm phép toán trên số thực trong một vòng. Nhiều hơn $4n+\ell$ của Bài 03 đúng $n$ phép, cho phần dịch chuyển khác nhau giữa các trang; $e$ và $1-\beta$ tính một lần mỗi vòng. Bộ nhớ ngoài danh sách kề là $16n$ byte cho hai véc-tơ, cộng $v$. 86 là số vòng bảo đảm trước khi chạy, cho mọi $v$; giới hạn $K$ của đầu vào thường đặt bằng số này. Số vòng đo được thì đổi theo $v$: 20 vòng với $v=u$, 21 với $S=\{\mathrm B,\mathrm D\}$, 22 với $\{\mathrm A\}$, 23 với $\{\mathrm C\}$. Tốt nhất một vòng, khi $r^0=v$ đã gần điểm cố định. Với $\tau=10^{-3}$, cùng ví dụ dừng sau 8 vòng. Mỗi truy vấn tốn $1{,}3\cdot10^{12}$ phép toán trong lúc người dùng đang chờ: quá chậm để tính lại cho mỗi người. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.2 (Thuật toán 04.4), §2.3, §2.4 (Mệnh đề 04.7)</p>
- **NT30:** bảng chi phí. **Số đếm:** 40 (đo; trần 40; bảng 37, ngoài bảng 3). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-09`. **Quyết định:** sửa (vòng 3, TB-6, M2-Đ6: ba hàng tốt nhất / xấu nhất, bảo đảm $\varepsilon$ / thường gặp; bỏ hàng $K$; $K_\varepsilon$ ghi điều kiện sai số bằng ký hiệu; bỏ «tùy $S$» để giữ ≤ 40, khoảng 20–23 và «B, D: 21» mang ý này; vòng 2 #28: so sánh với Bài 03 chuyển vào ô *phần bù*, *dịch chuyển*; $K_\varepsilon$ thành công thức hiển thị suy từ $2\beta^K\le\varepsilon$, bỏ hàng $K_\varepsilon$ của bảng; hàng tốt nhất; hàng thực tế «20–23 tùy $S$ (B, D: 21)»; câu nối «Mỗi truy vấn:» là dòng chữ ngoài công thức, «lúc người dùng chờ» ở ghi chú diễn giả để giữ ≤ 40; vòng 1 #44: thêm bộ nhớ theo ghi chú, «$16n$ byte cho $r$, $r'$, cộng $v$»; số vòng xấu nhất $K$, $K_\varepsilon=86$, thực tế 21; «Bài 03: $4n+\ell$» trong ô hàng một vòng; bỏ dòng Mô hình, mô hình ở ghi chú diễn giả; câu nối «Mỗi $v$ mới»; $K_\varepsilon$ có hai quan hệ chuyển vào công thức hiển thị, #3).

#### `lec04-s02-10` — Bài tập: tập chủ đề gồm một trang

- **Chức năng:** bước 10 (bài tập cuối mạch), chỉ đề; lời giải trong ghi chú diễn giả.
- **Nguồn:** §2.4, Bài tập 04.1 (MMDS Bài 5.3.1(a), §5.3.5, tr.199); `lec-04-topic-09`.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.1):** tính PageRank theo chủ đề với $S=\{\mathrm A\}$."
  - "Đồ thị bốn trang, $\beta=4/5$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 60 âm tiết):** gợi ý: với $v=(1,0,0,0)$, viết bốn phương trình của $r=F_v(r)$; trừ hàng D khỏi hàng B thì $r_{\mathrm B}=r_{\mathrm D}$, hàng B và hàng C cùng vế phải, nên còn hai ẩn. Lời giải: $(3/7,4/21,4/21,4/21)$; A cao hơn $9/28$ của PageRank chung vì mọi phần dịch chuyển về A. Lỗi hay gặp: quên nhân $1-\beta$ vào $v_{\mathrm A}=1$. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, Bài tập 04.1; Leskovec, Rajaraman và Ullman 2020, Bài 5.3.1(a), §5.3.5, tr.199</p>
- **NT30:** —. **Số đếm:** 17 (đo; trần 60, trang chỉ đề). **Fragment:** không. **Mục tiêu:** 1. **note-topic-id:** `lec-04-topic-09`. **Quyết định:** sửa (#45: «tập chủ đề $S=\{\mathrm A\}$» thay «tập dịch chuyển (teleport set)», cả tiêu đề; không thêm câu dự đoán; #6: dòng nguồn sách xuống ghi chú diễn giả).

### Mạch 3 — Ghép các véc-tơ chủ đề tính trước (`#/3`, 9 trang, 12 phút)

Vòng rút gọn của cải tiến (NT-DSFA-14 bước 9): hai giới hạn có số và ý tưởng, hình ba phương án (`s03-01`); tính chất làm cải tiến đúng, có ý tưởng chứng minh và hình nhóm người lướt (`s03-02`); giả thiết không được bỏ, bằng phản ví dụ có bảng đối chứng và câu hỏi của mạch (`s03-03`), lời giải nêu cơ chế bằng hình người kẹt ở C (`s03-04`); listing có vòng tính trước trong `<pre>` và hình hai pha (`s03-05`); chạy tay ▶ (`s03-06`); chi phí đặt cạnh cách tính khi hỏi, hình ba phương án bản điền (`s03-07`); bài tập (`s03-08`). Ví dụ của mạch: Ví dụ 04.7. Ký hiệu tập trang ứng viên giữ $C$ (Chờ tác giả T6, mặc định).

#### `lec04-s03-00` — Ghép các véc-tơ chủ đề tính trước (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3."; `h2` "Ghép các véc-tơ chủ đề tính trước"; `p.strand-lead` "Trả lời truy vấn trộn nhiều chủ đề bằng tổng có trọng số của các véc-tơ tính trước." (18 âm tiết); `p.strand-keys` "tính trước · điều kiện ghép · phản ví dụ · ghép · chi phí truy vấn".
- **Ghi chú diễn giả (khoảng 60 âm tiết):** PageRank theo chủ đề tốn $1{,}3\cdot10^{12}$ phép toán cho mỗi phân phối mới, quá chậm khi người dùng đang chờ; lưu sẵn cho mỗi người dùng tốn $8\cdot10^{18}$ byte. Phần tiếp tính trước $k$ véc-tơ, một véc-tơ cho mỗi chủ đề, chứng minh phép ghép cho đúng PageRank theo chủ đề của phân phối trộn, rồi đếm chi phí mỗi truy vấn. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.4 (đoạn cuối), §3; Leskovec, Rajaraman và Ullman 2020, §5.3.3</p>
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề; dòng dẫn 18 âm tiết). **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-10`. **Quyết định:** sửa (vòng 3, M3-Q7: khóa «điều kiện ghép» thay «tính tuyến tính», cụm này không còn trên mặt trang nào); sửa (#46: «tính sẵn» thành «tính trước»; #5: ghi chú diễn giả không mở bằng «Mạch này»).

#### `lec04-s03-01` — Tính trước một véc-tơ cho mỗi chủ đề

- **Chức năng:** giới hạn của thuật toán chính (thời gian) và của cách lưu cho mỗi người (bộ nhớ), ý tưởng cải tiến (tiêu đề dạng câu 10 âm tiết).
- **Việc của sinh viên; sản phẩm:** ước tỷ số bộ nhớ giữa cột trái và cột phải của hình, $8\cdot10^{18}/1{,}28\cdot10^{11}\approx6\cdot10^7$.
- **Nguồn:** §2.4 (đoạn cuối), §3 (đoạn mở), §3.2 (số liệu Web); `lec-04-topic-10`.
- **Mặt trang:**
  - "Hai cột đầu: quá nhiều byte hoặc quá nhiều phép toán."
  - "Mỗi chủ đề một véc-tơ tính trước; truy vấn chỉ mang $k$ trọng số."
- **Hình:** `ba-phuong-an-slide.svg` (mới, thay `luu-vector-theo-chu-de.svg` trên deck), ba cột ngang hàng:
  - cột "lưu từng người": chồng nhiều thanh véc-tơ, nhãn "8·10¹⁸ byte";
  - cột "tính khi hỏi": một thanh véc-tơ cạnh hình đồng hồ, nhãn "1,3·10¹² phép toán";
  - cột "chủ đề rồi ghép": 16 thanh véc-tơ, nhãn "k = 16 chủ đề", hai thanh đầu ghi "thể thao", "động vật", rồi "…"; một hộp "trọng số w" có nhãn phụ "từ trang vừa xem"; mũi tên từ chồng thanh và hộp $w$ tới một thanh kết quả viền nét đứt, nhãn "đúng PageRank?"; nhãn "1,28·10¹¹ byte" và "? phép toán".
  - tô: cột thứ ba viền đôi kèm nhãn "tính trước"; hai cột đầu nền xám nhạt; không chỉ dựa vào màu. Mọi nhãn ≤ 5 âm tiết; bỏ nhãn 6 âm tiết của hình cũ. Ô "?" (chi phí) được điền ở trang chi phí; nhãn "đúng PageRank?" được trả lời ở trang kế. Câu khẳng định của hình: dòng thứ hai của mặt trang.
- **Ghi chú diễn giả (khoảng 110 âm tiết):** cột trái là $10^9$ người dùng nhân $8n$ byte với $n=10^9$. Cột giữa chạy lại phép lặp 86 vòng cho mỗi truy vấn. Hai cột đầu: quá nhiều byte, hoặc quá nhiều phép toán khi người dùng đang chờ. Cột phải lưu $k=16$ véc-tơ, một cho mỗi chủ đề cấp một của danh mục web Open Directory (DMOZ): $16\cdot8n=1{,}28\cdot10^{11}$ byte, nhỏ hơn cột trái khoảng $6\cdot10^7$ lần. Trọng số $w$ lấy từ lựa chọn trên thực đơn, từ các trang người dùng vừa xem hay từ sở thích đã khai. Câu hỏi còn lại: tổng có trọng số của các véc-tơ chủ đề có là PageRank theo chủ đề của một phân phối không. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §2.4, §3, §3.2 (Nhận xét 04.11); Leskovec, Rajaraman và Ullman 2020, §5.3.3–5.3.4</p>
- **NT30:** so sánh (hình ba phương án, số trên nhãn). **Số đếm:** 25 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-10`. **Quyết định:** sửa (vòng 3, M3-Q1: nhãn hình «đúng PageRank?», «thể thao», «động vật»; không đổi chữ trên mặt trang); sửa (#47: hai giới hạn; hình ba phương án thay hình hai phương án; việc của sinh viên là ước tỷ số; vòng 2 #35: nhãn «k = 16 chủ đề», «từ trang vừa xem»).

#### `lec04-s03-02` — Ghép theo trọng số cho đúng PageRank của phân phối trộn

- **Chức năng:** tính chất làm cải tiến đúng (Mệnh đề 04.8, tính tuyến tính theo $v$) với ý tưởng chứng minh bằng công thức hiển thị; công thức trung tâm (NT31). Tiêu đề trả lời câu hỏi còn treo từ hình ba phương án.
- **Việc của sinh viên; sản phẩm:** chỉ số hạng đánh dấu (3), $\bar M$ chung, trong chuỗi; đọc trên thanh của A phép thế số $\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10}$.
- **Nguồn:** §3.1, Mệnh đề 04.8 và chứng minh; Ví dụ 04.7 (số $R[1]$, $R[2]$); `lec-04-topic-11`.
- **Mặt trang:**
  - "**Mệnh đề.** Cùng $\beta$:"
  - $$\underbrace{r^*_{\,\sum_qw_qv_q}}_{(1)}=\sum_qw_q\,\underbrace{r^*_{v_q}}_{(2)},\qquad w_q\ge0,\ \ \textstyle\sum_qw_q=1$$
  - `.formula-legend`: "(1) PageRank với dịch chuyển trộn · (2) véc-tơ chủ đề $q$ · (3) $\bar M$ chung"
  - "Vế phải là điểm cố định của $F_v$; $F_v$ chỉ có một:"
  - một khối `aligned` hai dòng (dòng nhắc, rồi chuỗi):
    $$\begin{aligned}F_{v_q}(r)&=\underbrace{\beta\bar Mr}_{(3)}+\underbrace{(1-\beta)v_q}_{\times\,w_q}\\ F_v\Big(\sum_qw_qr^*_{v_q}\Big)&=\sum_qw_q\underbrace{\big(\beta\bar Mr^*_{v_q}+(1-\beta)v_q\big)}_{F_{v_q}(r^*_{v_q})\,=\,r^*_{v_q}}=\sum_qw_qr^*_{v_q}\;\Rightarrow\;\sum_qw_qr^*_{v_q}=r^*_v,\quad v=\textstyle\sum_qw_qv_q\end{aligned}$$
- **Hình:** `nhom-nguoi-luot-slide.svg` (mới; thay dòng «Trực quan.», NT31 cho phép biểu diễn trực quan thay dòng này). Đồ thị bốn trang ở giữa, cạnh nét xám, nhãn chung "chung liên kết". Hai nhóm người lướt rải trên cùng các cạnh: chấm đặc, nhãn "nhóm C · ½"; chấm rỗng, nhãn "nhóm B, D · ½". Mũi tên dịch chuyển nét liền từ khung "nhóm C" về C; nét đứt từ khung "nhóm B, D" về B và D; nhãn "chỉ khác nơi nhảy". Bên phải, thanh điểm của A gồm hai đoạn chồng: "½ · 12/35" (đặc, nhãn phụ "R[1]"), "½ · 9/35" (rỗng, nhãn phụ "R[2]"), nhãn tổng "3/10". Hai nhóm phân biệt bằng chấm đặc/rỗng và nét liền/đứt, không dùng màu. Mọi nhãn ≤ 5 âm tiết. Câu khẳng định của hình: các nhóm đi chung liên kết, chỉ khác nơi nhảy về; gộp các nhóm được điểm của phân phối trộn. Thanh của A là dòng thế số (dòng thế số cũ bỏ khỏi mặt trang).
- **Ghi chú diễn giả (khoảng 130 âm tiết):** tính chất này gọi là tính tuyến tính theo phân phối dịch chuyển. Chia người lướt thành nhóm theo chủ đề: nhóm $q$ chiếm tỷ lệ $w_q$ và nhảy về $S_q$. Mọi nhóm đi theo cùng liên kết và cùng cách bù nút cụt; đó là số hạng (3), $\beta\bar Mr$ với $\bar M$ chung cho mọi $q$. Nhãn dưới ngoặc: mỗi $r^*_{v_q}$ là điểm cố định của ánh xạ của chủ đề $q$. Chỉ phần dịch chuyển khác nhau, và phần này nhân đúng với $w_q$. Vì vậy vế phải là một điểm cố định của $F_v$; điểm cố định là duy nhất theo định lý hội tụ, nên hai vế bằng nhau. Chuỗi dùng hai điều: cùng $\beta$, và phần bù nút cụt chia đều. Trên hình, $\tfrac{12}{35}$ là điểm của A khi dịch chuyển về C, $\tfrac9{35}$ khi dịch chuyển về B, D. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §3.1 (Mệnh đề 04.8); Leskovec, Rajaraman và Ullman 2020, §5.3.3</p>
- **NT30:** công thức có nhãn, chuỗi chứng minh trong công thức hiển thị, hình nhóm người lướt thay dòng Trực quan. **Số đếm:** 30 (đo; trần 30, trang có hình). **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-11`. **Quyết định:** sửa (vòng 3, M3-Q2, TB-2, M3-Q8: câu dẫn «$F_v$ chỉ có một»; nhãn dưới ngoặc $F_{v_q}(r^*_{v_q})=r^*_{v_q}$ và vế $\Rightarrow\sum_qw_qr^*_{v_q}=r^*_v$; nhãn $\forall q$ đổi thành (3) với legend «(3) $\bar M$ chung», vì «chung» là chữ Việt, không đặt trong `\text{}`; nhãn hình «R[1]», «R[2]»; vòng 2 #31: tiêu đề trả lời câu hỏi; #32: dòng nhắc $F_{v_q}$ với nhãn ký hiệu $\forall q$, $\times w_q$, không chữ Việt trong `\text{}`; câu «điểm cố định … duy nhất»; hình H1 thay dòng Trực quan và mang dòng thế số. Vòng 1: #8, #48).

#### `lec04-s03-03` — Bù nút cụt theo $v$

- **Chức năng:** giả thiết không được bỏ của Mệnh đề 04.8 (phản ví dụ); câu hỏi của mạch (NT33), ba phương án, lời giải ở trang sau.
- **Việc của sinh viên; sản phẩm:** đoán chiều của ô dấu hỏi so với $\tfrac3{10}$, bằng lập luận điểm kẹt ở C đi đâu khi trộn, trước khi sang trang sau.
- **Nguồn:** §3.1, Ví dụ 04.6; `lec-04-topic-11`.
- **Mặt trang:**
  - "Đồ thị bốn trang, bỏ cạnh $\mathrm C\to\mathrm A$, nên C cụt; $\beta=\tfrac12$; trộn $w=(\tfrac12,\tfrac12)$."
  - bảng `Bù nút cụt (điểm A) | $\{\mathrm A\}$ | $\{\mathrm C\}$ | trung bình | trực tiếp`: "chia đều | 5/9 | 1/9 | 1/3 | 1/3"; "theo $v$ | 3/5 | 0 | 3/10 | ?".
  - "**Câu hỏi:** ô dấu hỏi (a) bằng, (b) lớn hơn, (c) nhỏ hơn $\tfrac3{10}$."
- **Hình:** không (bảng đối chứng; trần 30 không đủ chỗ cho bảng và câu hỏi nếu thêm đồ thị).
- **Ghi chú diễn giả (khoảng 120 âm tiết):** biến thể C cụt của Bài 03. NetworkX mặc định chia điểm nút cụt theo phân phối dịch chuyển. $\beta=\tfrac12$ giữ đúng dữ kiện của ví dụ trong ghi chú; mọi số của bảng đã tính với giá trị này. C cụt nên phần bù quyết định điểm. Hàng trên dùng phần bù chia đều của định nghĩa: trung bình và tính trực tiếp trùng nhau. Hàng dưới chia điểm của nút cụt theo $v$: ánh xạ một vòng là $\beta M_0r+\beta\delta(r)v+(1-\beta)v$. Theo chủ đề $\{\mathrm C\}$, mọi điểm ở C. Hiểu nhầm sau mỗi phương án sai: (a) nghĩ phép ghép đúng với mọi cách bù nút cụt; (c) nghĩ điểm kẹt ở C vẫn quay về C như khi tính riêng $\{\mathrm C\}$. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §3.1 (Ví dụ 04.6)</p>
- **NT30:** so sánh (bảng hai quy tắc bù, thay hai dòng chữ). **Số đếm:** 39 (đo; trần 40; bảng 12). **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-11`. **Quyết định:** sửa (vòng 3, M3-Q5: câu hỏi hỏi chiều so với $\tfrac3{10}$, vì $\tfrac{18}{47}$ không tính tay được; «Điểm của A:» vào ô đầu tiêu đề bảng để giữ ≤ 40); sửa (vòng 2 #34: «nên C cụt», trộn ghi bằng $w$ để giữ ≤ 40, câu về thư viện ở ghi chú diễn giả; vòng 1 #8; #50: bảng hai quy tắc, câu hỏi ba phương án, gọi chủ đề là $\{\mathrm A\}$, $\{\mathrm C\}$, $\beta=\tfrac12$ giữ, lý do ở ghi chú diễn giả, không thêm hình H2).

#### `lec04-s03-04` — Bù nút cụt theo $v$, lời giải

- **Chức năng:** lời giải câu hỏi của mạch; cơ chế làm phép ghép hỏng; giả thiết pha tính trước phải giữ.
- **Việc của sinh viên; sản phẩm:** chỉ bước của chuỗi chứng minh bị hỏng; nêu hai điều kiện để ghép được.
- **Nguồn:** §3.1, Ví dụ 04.6 và đoạn sau; Nhận xét 04.11 (ý thứ hai); `lec-04-topic-11`.
- **Mặt trang:**
  - "**Lời giải:** (b)."
  - $$\tfrac{18}{47}\approx0{,}383\;>\;\tfrac3{10}$$
  - $$\underbrace{\beta\,\delta(r)/n}_{u}\;\longrightarrow\;\underbrace{\beta\,\delta(r)\,v_i}_{v}$$
  - "Phần bù tùy nơi kẹt, nên bước «$\bar M$ chung» hỏng."
  - "**Kết luận:** cùng $\beta$, bù nút cụt chia đều."
- **Hình:** `nguoi-ket-o-c-slide.svg` (mới; mang câu cơ chế bằng chữ đã bỏ). Hai khung ngang hàng, cùng đồ thị bốn trang; cạnh C → A vẽ nét mờ, nhãn "đã bỏ"; nút C có cụm chấm đặc, nhãn "người kẹt" (kiểu chấm như hình nhóm người lướt).
  - khung trái "tính riêng {C}": mũi tên bù từ C vòng về C (nét liền), nhãn "về C"; dưới A nhãn "A: 0";
  - khung phải "trộn": từ C hai mũi tên bù dày bằng nhau, một tới A (nét đứt, viền đậm) nhãn "½ sang A", một về C nhãn "½ về C"; dưới A nhãn "A: 18/47";
  - đáy hình: hai thanh ngang cùng thang cho điểm của A, "trung bình 3/10" (rỗng) và "trực tiếp 18/47" (đặc); phần chênh có ngoặc, nhãn "+0,083".
  - Phân biệt bằng nét liền/đứt và đặc/rỗng, không chỉ màu; mọi nhãn ≤ 5 âm tiết. Câu khẳng định của hình: tính riêng thì người kẹt ở C quay về C; khi trộn thì nửa sang A, nên A được hơn trung bình.
- **Ghi chú diễn giả (khoảng 120 âm tiết):** tính trực tiếp với $v=(\tfrac12,0,\tfrac12,0)$ cho $(18/47,4/47,21/47,4/47)$, A có $\tfrac{18}{47}\approx0{,}383$; kiểm hàng C: $\tfrac12(\tfrac13\cdot\tfrac{18}{47}+\tfrac12\cdot\tfrac4{47})+(\tfrac12\cdot\tfrac{21}{47}+\tfrac12)\cdot\tfrac12=\tfrac{21}{47}$. Theo chủ đề $\{\mathrm C\}$, C giữ cả điểm của mình vì phần bù trả về C. Khi trộn, phần bù chia điểm của C theo $v$ mới, nửa sang A, nên A được hơn trung bình $\tfrac3{10}$. Với NetworkX, truyền phân phối đều cho phần bù thì phép ghép đúng. Mỗi nhóm luôn dịch chuyển đúng $1-\beta$ phần điểm, nên phần dịch chuyển chia sẵn theo $w_q$; phần gửi đi từ nút cụt phụ thuộc lượng điểm đang kẹt, tức phụ thuộc $r$. Bước hỏng là số hạng (3), $\bar M$ chung, của chuỗi chứng minh: với bù theo $v$, mỗi chủ đề có một ma trận riêng. Chia đều chính là bù theo $u$ của định nghĩa. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §3.1 (Ví dụ 04.6), §3.2 (Nhận xét 04.11); tài liệu NetworkX, `networkx.pagerank`</p>
- **NT30:** quá trình (hình người kẹt ở C thay câu cơ chế), công thức số hạng bù đổi từ $u$ sang $v$. **Số đếm:** 22 (đo; trần 30, trang có hình). **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-11`. **Quyết định:** sửa (vòng 3, M3-Q3: hình H3 thay câu «Theo $\{\mathrm C\}$ …»; công thức số hạng bù $u\to v$ với nhãn ký hiệu; dòng cơ chế dùng tên bước «$\bar M$ chung» của legend trang tính chất; không thêm câu về thư viện (vượt 30), câu này ở ghi chú diễn giả trang trước); sửa (vòng 2 #33: lời giải với $\tfrac{18}{47}\approx0{,}383>\tfrac3{10}$ trong công thức hiển thị; cơ chế «người kẹt nhảy theo $v$» và «phần nút cụt tùy nơi kẹt»; Kết luận viết «chia đều» cho khớp hàng bảng; vòng 1: #52: cơ chế điểm kẹt ở C và bước «$\bar M$ chung» thay dòng «phụ thuộc cả $r$ lẫn $v$»; #51: câu NetworkX ở ghi chú diễn giả, không nêu tên tham số; không còn công thức nội dòng hai quan hệ, #3).

#### `lec04-s03-05` — Thuật toán: trả lời truy vấn bằng các véc-tơ chủ đề

- **Chức năng:** listing của cải tiến, gồm vòng tính trước không tên và thủ tục trả lời truy vấn; hình hai pha.
- **Việc của sinh viên; sản phẩm:** chỉ bước dùng Mệnh đề 04.8; nói pha nào chạy một lần, pha nào chạy mỗi truy vấn.
- **Nguồn:** §3.2, đoạn mở, Thuật toán 04.9 (mục Giả thiết cho vòng tính trước); `lec-04-topic-12`.
- **Mặt trang:**
  - "**Đầu vào (mỗi truy vấn):** $R[1..k]$ tính trước, trọng số $w$, tập trang ứng viên (candidate pages) $C$."
  - "**Đầu ra:** $C$ theo $g$ giảm dần."
  - hai cột `div.ex-grid2`:

```
với q = 1, …, k:      ▷ tính trước
  R[q] ← PAGERANK-THEO-CHỦ-ĐỀ(
           G, β, v[q], τ, K)
```

```
TRẢ-LỜI-TRUY-VẤN(R, w, C)
  với mỗi trang i ∈ C:     ▷ ghép
    gᵢ ← w₁·R[1][i] + … + wₖ·R[k][i]
  trả C theo g giảm dần ▷ xếp hạng
```

- **Hình:** `hai-pha-slide.svg` (mới; thay hình `tien-tinh-va-truy-van.svg` của ghi chú, vốn ghi «Tiền tính»), dưới hai cột listing, hai hộp ngang hàng:
  - hộp trái "Tính trước (một lần)": "đồ thị G" → "k lần PageRank" (nhãn "cùng β", "bù đều"; nhãn "đều trên S_q" ở mũi tên v[q]) → kho "R[1..k]";
  - hộp phải "Mỗi truy vấn": "trọng số w" (nhãn phụ "từ trang vừa xem") và "trang ứng viên" (nhãn phụ ngay dưới: "chứa từ truy vấn", định nghĩa trang ứng viên) → *ghép* → *xếp hạng*;
  - mũi tên từ kho sang *ghép*; nhãn bước in nghiêng trùng tên trong listing; mọi nhãn ≤ 5 âm tiết; tô: hộp phải viền đậm kèm nhãn "chạy khi hỏi", không chỉ màu. Câu khẳng định của hình: mỗi truy vấn chỉ chạy *ghép* và *xếp hạng*.
- **Ghi chú diễn giả (khoảng 70 âm tiết):** vòng tính trước gọi thuật toán chính một lần cho mỗi chủ đề, cùng $G$, $\beta$, $\tau$, $K$; trường hợp $q$ dùng $v_q$ đều trên $S_q$. Bước *ghép* đúng nhờ Mệnh đề 04.8: $g$ trùng PageRank theo chủ đề của $v=\sum_qw_qv_q$ trên các trang ứng viên. Chỉ tính $g$ cho $c$ trang ứng viên, không cho cả $n$ trang. Trường hợp biên: $w$ dồn vào một chủ đề $q$ cho $g=R[q]$. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §3.2 (Thuật toán 04.9); Leskovec, Rajaraman và Ullman 2020, §5.3.3</p>
- **NT30:** listing và quá trình (hình hai pha). **Số đếm:** 25 (đo; trần 30); `<pre>` 3 và 4 dòng, mọi dòng ≤ 36 ký tự. **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-12`. **Quyết định:** sửa (vòng 3, M3-Q8: «candidate pages» số nhiều cho khớp «tập trang ứng viên»); sửa (vòng 2 #35: «Đầu vào (mỗi truy vấn)», «$R[1..k]$ tính trước»; nhãn «bù đều», «đều trên S_q», «từ trang vừa xem»; vòng 1: định nghĩa trang ứng viên chuyển thành nhãn phụ trên hình, NT30; #53: vòng tính trước không tên trong `<pre>`, nhãn ▷ *tính trước* (T4 mặc định); #55: hình hai pha thay dòng chữ, định nghĩa trang ứng viên; #54: giữ $C$, viết «tập trang ứng viên $C$»; #4: Đầu vào, Đầu ra mỗi nhãn một dòng).

#### `lec04-s03-06` — Ví dụ: truy vấn trộn hai chủ đề ▶

- **Chức năng:** chạy tay ngay sau listing (`data-handrun="true"`); ví dụ của mạch (NT23); kiểm khép vòng với Mệnh đề 04.8.
- **Việc của sinh viên; sản phẩm:** tính $g_{\mathrm C}$ từ bảng trái trước khi ô $g$ của hàng C hiện; đọc hạng trong ngoặc của ba cột.
- **Nguồn:** §3.2, Ví dụ 04.7; `lec-04-topic-12`.
- **Mặt trang:**
  - "Đồ thị bốn trang, $\beta=\tfrac45$, $w=(\tfrac12,\tfrac12)$; mọi trang là ứng viên."
  - hai bảng đặt cạnh nhau, cùng chiều cao hàng (`div.ex-grid2`):
    - bảng trái, hiện sẵn (đầu vào đã tính trước): bảng `Trang | $R[1]$: $S_1=\{\mathrm C\}$ (hạng) | $R[2]$: $S_2=\{\mathrm B,\mathrm D\}$ (hạng)`: "A | 12/35 (2) | 9/35 (2)"; "B = D | 16/105 (3) | 59/210 (1)"; "C | 37/105 (1) | 19/105 (3)".
    - bảng phải, mỗi hàng một `<tr class="fragment">` (*ghép*): bảng `$g$ (hạng)`: "$\tfrac12\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac9{35}=\tfrac3{10}$ (1) |"; "$\tfrac12\cdot\tfrac{16}{105}+\tfrac12\cdot\tfrac{59}{210}=\tfrac{13}{60}$ (3) |"; "$\tfrac12\cdot\tfrac{37}{105}+\tfrac12\cdot\tfrac{19}{105}=\tfrac4{15}$ (2) |".
  - fragment *xếp hạng*: "A không đứng đầu ở chủ đề nào, nhưng đứng đầu khi trộn."
  - fragment cuối, kiểm: "Hàng A của $r=F_v(r)$:" $$v=\tfrac12v_{S_1}+\tfrac12v_{S_2}=\big(0,\tfrac14,\tfrac12,\tfrac14\big),\qquad \tfrac45\Big(\underbrace{\tfrac12\cdot\tfrac{13}{60}}_{\mathrm B\to\mathrm A}+\underbrace{\tfrac4{15}}_{\mathrm C\to\mathrm A}\Big)+\underbrace{0}_{v_{\mathrm A}}=\tfrac3{10}$$
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 80 âm tiết):** $R[2]$ là véc-tơ của ví dụ dịch chuyển về B, D; $R[1]$ thỏa $r=F_v(r)$ với $v=(0,0,1,0)$, kiểm hàng C: $\tfrac45(\tfrac13\cdot\tfrac{12}{35}+\tfrac12\cdot\tfrac{16}{105})+\tfrac15=\tfrac{37}{105}$. $R[1]$ đặt C đầu, $R[2]$ đặt B, D đầu; tổng đặt A đầu, vì A nhận điểm từ cả B và C. Số thập phân: A $0{,}300$, C $0{,}267$, B = D $0{,}217$. Phép kiểm dùng chính định nghĩa: A nhận nửa điểm của B và cả điểm của C, còn $v_{\mathrm A}=0$; $g$ thỏa $r=F_v(r)$ ở hàng A. Bước *ghép* tốn $c(2k-1)=4\cdot3=12$ phép toán. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §3.2 (Ví dụ 04.7)</p>
- **NT30:** vết thực thi (bảng, phép tính trong ô $g$). **Số đếm:** 36 (đo; trần 40). **Fragment:** 5 (ba ô $g$, *xếp hạng*, kiểm). **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-12`. **Quyết định:** sửa (vòng 3, M3-Q4: cột $R[1]$, $R[2]$ hiện sẵn ở bảng trái, mỗi fragment *ghép* chỉ thêm ô $g$ ở bảng phải (`<tr class="fragment">`, không cần `<td class="fragment">`); số fragment giữ 5; câu hỏi của mạch không chuyển sang đây, để tác giả quyết); sửa (vòng 2 #36: dòng kiểm thành công thức hiển thị, nhãn ký hiệu $\mathrm B\to\mathrm A$, $\mathrm C\to\mathrm A$, $v_{\mathrm A}$ thay «từ B», «từ C» để không có chữ Việt trong `\text{}`; vòng 1: #56: hạng trong ngoặc, phép tính trong ô $g$, câu về A ở fragment *xếp hạng*, kiểm $F_v$ hàng A; nguồn của $R[2]$ ghi bằng $S_2$, không ghi tên mạch; #54: «mọi trang là ứng viên»; $c(2k-1)=12$ xuống ghi chú diễn giả, trang chi phí giữ công thức).

#### `lec04-s03-07` — Chi phí: tính trước và trả lời truy vấn

- **Chức năng:** chi phí của cải tiến (Mệnh đề 04.10), quy mô Web, đặt cạnh cách tính lại mỗi truy vấn; giới hạn của phép ghép. Điền ô «?» của hình ba phương án.
- **Việc của sinh viên; sản phẩm:** ước tỷ số tính khi hỏi chia cho *ghép* ($\approx4\cdot10^7$) và số truy vấn để pha tính trước hoàn vốn (16); cả hai số không có trên trang.
- **Nguồn:** §3.2, Thuật toán 04.9 (bảng chi phí), Mệnh đề 04.10, đoạn số liệu Web và đoạn cuối §3; `lec-04-topic-12`.
- **Mặt trang:**
  - bảng `Bước | Chi phí | Web`: "tính trước | $kK(5n+\ell)$ | $2{,}06\cdot10^{13}$"; "bộ nhớ | $8kn$ | $1{,}28\cdot10^{11}\,\mathrm B$"; "*ghép* | $c(2k-1)$ | $31\,000$"; "*xếp hạng* | $O(c\log c)$ xấu nhất | $\approx10^4$"; "tính khi hỏi | $K(5n+\ell)$ | $1{,}3\cdot10^{12}$".
  - $$k=16,\quad K=86,\quad n=10^9,\quad \ell=10^{10},\quad c=\lvert C\rvert=1000;\qquad c(2k-1)=\underbrace{ck}_{\times}+\underbrace{c(k-1)}_{+}$$
  - "Chỉ ghép được $v$ trộn từ $k$ chủ đề."
- **Hình:** `ba-phuong-an-dien-slide.svg` (mới, bản nhỏ của hình ba phương án): ô "? phép toán" của cột "chủ đề rồi ghép" thay bằng "31 000 phép toán" viền đậm, ngay dưới ô nhãn "không phụ thuộc n"; hai cột kia giữ nhãn cũ. Tô: ô vừa điền viền đậm kèm chữ, không chỉ màu. Câu khẳng định của hình: hàng *ghép* của bảng.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** pha tính trước đếm một lần cho mọi truy vấn: 16 lần thuật toán chính, chạy ngoài giờ truy vấn, nên hoàn vốn sau 16 truy vấn; với MapReduce, mỗi vòng một công việc, tổng $16\cdot86=1376$ công việc. *Ghép* cần $k$ phép nhân và $k-1$ phép cộng cho mỗi trang ứng viên; *xếp hạng* đếm phép so sánh của sắp xếp trộn trong trường hợp xấu nhất. Mỗi truy vấn nhanh hơn tính khi hỏi khoảng $1{,}3\cdot10^{12}/31\,000\approx4\cdot10^7$ lần. *Xếp hạng* trên $c=1000$ trang cỡ $1000\log_21000\approx10^4$ phép so sánh. Chi phí truy vấn không phụ thuộc $n$. Sở thích hẹp hơn mọi chủ đề, như của một người dùng, cần một phép đi bộ ngẫu nhiên riêng, như WTF và Pixie. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, §3.2 (Thuật toán 04.9, Mệnh đề 04.10, Tình huống 04.1), §3 (đoạn cuối)</p>
- **NT30:** bảng chi phí (mỗi ô một số) và so sánh (hình ba phương án bản điền). **Số đếm:** 25 (đo; trần 30, trang có hình; bảng 16). **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-12`. **Quyết định:** sửa (vòng 3, M3-Q6: $c=\lvert C\rvert$ trong công thức tham số; ô Web của *xếp hạng* $\approx10^4$; giới hạn «Chỉ ghép được $v$ trộn từ $k$ chủ đề»; «không phụ thuộc $n$» chuyển thành nhãn hình); sửa (vòng 2 #37: hàng «tính khi hỏi» trùng nhãn cột giữa của hình; ô dấu hỏi điền bằng hình H2 bản điền (đo ≤ 30), không thêm dòng chữ; tách $c(2k-1)=ck+c(k-1)$ trong công thức hiển thị; việc của sinh viên đổi; giới hạn rút còn «Chỉ ghép được trộn từ $k$ chủ đề»; «bộ nhớ» bỏ «(byte)», đơn vị B trong ô; ô *xếp hạng* thêm «xấu nhất»; vòng 1: #57: bỏ dòng Mô hình, mô hình ở ghi chú diễn giả; cột «Web», mỗi ô một số; hàng «tính lại» (tính lại cho mỗi truy vấn, không ghi tên mạch); dòng số viết bằng chữ bỏ, tham số Web thành công thức hiển thị; giữ «không phụ thuộc $n$» và giới hạn; hoàn vốn xuống ghi chú diễn giả).

#### `lec04-s03-08` — Bài tập: tập chủ đề gồm hai trang

- **Chức năng:** bước 10, chỉ đề; lời giải trong ghi chú diễn giả.
- **Nguồn:** §3.2, Bài tập 04.2 (MMDS Bài 5.3.1(b), §5.3.5, tr.199); `lec-04-topic-12`.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.2):** trên đồ thị bốn trang, $\beta=4/5$, tính PageRank theo chủ đề với $S=\{\mathrm A,\mathrm C\}$."
  - "Dùng $r^*_{\{\mathrm A\}}=(\tfrac37,\tfrac4{21},\tfrac4{21},\tfrac4{21})$ và $r^*_{\{\mathrm C\}}=(\tfrac{12}{35},\tfrac{16}{105},\tfrac{37}{105},\tfrac{16}{105})$ ($=R[1]$ của ví dụ)."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 50 âm tiết):** gợi ý: $v_{\{\mathrm A,\mathrm C\}}=\tfrac12v_{\{\mathrm A\}}+\tfrac12v_{\{\mathrm C\}}$, rồi dùng Mệnh đề 04.8; đồ thị không có nút cụt và hai véc-tơ cùng $\beta$. Lời giải: $\tfrac12(\tfrac37,\tfrac4{21},\tfrac4{21},\tfrac4{21})+\tfrac12R[1]=(27/70,6/35,19/70,6/35)$; kiểm hàng A: $\tfrac25\cdot\tfrac6{35}+\tfrac45\cdot\tfrac{19}{70}+\tfrac1{10}=\tfrac{27}{70}$. Tổng $\tfrac{81+36+57+36}{210}=1$. $r^*_{\{\mathrm C\}}$ là $R[1]$ của ví dụ truy vấn trộn hai chủ đề. Lỗi hay gặp: giải lại hệ bốn ẩn thay cho ghép. <p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 04, Bài tập 04.2; Leskovec, Rajaraman và Ullman 2020, Bài 5.3.1(b), §5.3.5, tr.199</p>
- **NT30:** —. **Số đếm:** 26 (đo; trần 60, trang chỉ đề). **Fragment:** không. **Mục tiêu:** 2. **note-topic-id:** `lec-04-topic-12`. **Quyết định:** sửa (vòng 2 #38: «($=R[1]$ của ví dụ)»; vòng 1: #58: kết quả Bài tập 04.1 và $R[1]$, viết $r^*_{\{\mathrm C\}}$, ghi thẳng trên mặt trang; #6: dòng nguồn sách xuống ghi chú diễn giả; «tập chủ đề» thay «tập dịch chuyển», cả tiêu đề).

### Mạch 4 — Phát hiện liên kết rác: TrustRank (`#/4`, 12 trang, 22 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán liên kết rác. Tính chất (bước 4): cụm dạng đơn giản và ba nguồn điểm của trang đích, định nghĩa trong hình (`s04-01`); hệ số khuếch đại và phân rã điểm của Y (`s04-02`); trang không tới được từ nơi dịch chuyển có điểm 0 (`s04-03`, quan sát dẫn tới ý tưởng). Ý tưởng gộp định nghĩa TrustRank (`s04-04`); listing (`s04-05`); chạy tay ▶ ngay sau listing (`s04-06`); cài đặt (`s04-07`); đánh giá: bất biến, thời gian, bộ nhớ, số vòng, chi phí người kiểm (`s04-08`), TrustRank của trang đích với câu hỏi của mạch (`s04-09`), lời giải cùng giới hạn của quy tắc ngưỡng (`s04-10`); bài tập (`s04-11`). Ví dụ của mạch: Ví dụ 04.10. Trang Đánh giá được trả bằng phép gộp định nghĩa cụm với Mệnh đề 04.12 vào một hình (phân loại #60, #66; T2 mặc định).

#### `lec04-s04-00` — Phát hiện liên kết rác: TrustRank (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4."; `h2` "Phát hiện liên kết rác: TrustRank"; `p.strand-lead` "Cụm ba trang đưa Y lên đầu PageRank: cần điểm mà cụm không nâng được." (16 âm tiết); `p.strand-keys` "cụm thao túng · hệ số khuếch đại · tập tin cậy · lan tin cậy · ngưỡng".
- **Ghi chú diễn giả (khoảng 50 âm tiết):** Trên đồ thị bảy trang, Y đứng đầu PageRank với $0{,}310$, gấp 3 lần A, chỉ nhờ một bình luận trên C. Hệ số khuếch đại của cụm giải thích con số đó. TrustRank dùng lại PAGERANK-THEO-CHỦ-ĐỀ với phân phối dịch chuyển đều trên các trang người kiểm đã xác nhận là tốt. Nguồn: ghi chú bài giảng Bài 04, §4 (đoạn mở); Leskovec, Rajaraman và Ullman 2020, §5.4.
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề mạch không đếm). **Mục tiêu:** 3, 4. **note-topic-id:** `lec-04-topic-13`. **Quyết định:** sửa câu dẫn (#59); vòng 2: câu dẫn nêu vấn đề (#39).

#### `lec04-s04-01` — Cụm dạng đơn giản và ba nguồn điểm của trang đích

- **Chức năng:** bước 4: định nghĩa cụm dạng đơn giản (Định nghĩa 04.2) gộp với tính chất (Mệnh đề 04.12); ba điều kiện của định nghĩa nằm trong hình, không viết thành ba dòng chữ.
- **Việc của sinh viên; sản phẩm:** đọc trên hình ba điều kiện của cụm Y, P₁, P₂; giải thích vì sao $m$ mất trong $\beta^2y$ nhưng còn trong $\beta mb$.
- **Nguồn:** §1.2, Định nghĩa 04.2; §4.1, Mệnh đề 04.12 và chứng minh; `lec-04-topic-14`.
- **Mặt trang:**
  - "**Định nghĩa.** Cụm dạng đơn giản: một trang đích và $m\ge1$ trang hỗ trợ, nối như hình."
  - "**Ký hiệu:** $J$ là các trang ngoài trỏ tới trang đích."
  - $$\tB x=\sum_{j\in J}\frac{\beta\,r^*_j}{d_j},\qquad \tA b=\frac{1-\beta}{n}$$
  - $$p=\frac{\beta y}{\tD m}+\tA b,\qquad y=\tB x+\beta\,\tD m\,p+\tA b$$
  - $$y=\tB x+\beta^2y+\beta\,\tD m\,\tA b+\tA b\quad\Longrightarrow\quad y=\frac{\tB x+\beta\,\tD m\,\tA b+\tA b}{1-\beta^2}$$
- **Hình:** `cum-ba-nguon-slide.svg` (mới, vẽ lại từ hình ba nguồn điểm của ghi chú, luong-hang-trong-cum; thay luong-hang-trong-cum-slide của bản trước). Nút trang đích ghi "Y", nhãn "trang đích"; khối hai nút "P₁", "P₂", nhãn "trang hỗ trợ"; mũi tên trang đích → mỗi trang hỗ trợ, nhãn "$\beta y/m$"; mũi tên mỗi trang hỗ trợ → trang đích, nhãn "$\beta p$" (`term-d`, nét liền); hộp "từ ngoài" chứa nút C nhãn "bình luận", mũi tên "$x$" vào trang đích (`term-b`, nét đậm); mũi tên từ hộp ngoài vào khối hỗ trợ bị gạch chéo, nhãn "không có"; viền khung cụm nhãn "không lối ra"; mũi tên chấm "$b$" vào cả ba trang, nhãn "dịch chuyển" (`term-a`, nét chấm); cung vòng trang đích → trang hỗ trợ → trang đích, nhãn "giữ β² = 0,64" (#61; vòng 3, TB-3). Mọi nhãn ≤ 5 âm tiết; ba loại mũi tên khác nét, không chỉ khác màu. Tô: `\tB` trên $x$, `\tD` trên $m$, `\tA` trên $b$, trùng màu và nét của hình. Khẳng định của hình: ba nguồn điểm của trang đích, đọc ra hai phương trình.
- **Ghi chú diễn giả (khoảng 120 âm tiết):** Ba điều kiện của cụm dạng đơn giản: trang đích chỉ trỏ tới $m$ trang hỗ trợ; mỗi trang hỗ trợ chỉ trỏ về trang đích; liên kết từ ngoài vào cụm chỉ tới trang đích. Cụm Y, P₁, P₂ của đồ thị bảy trang thỏa cả ba, với $m=2$ và $J=\{\mathrm C\}$. Đồ thị không có nút cụt, nên mọi trang có $r^*_i=\beta\sum_{j\to i}r^*_j/d_j+b$. Trang hỗ trợ chỉ nhận từ trang đích, có bậc ra $m$: $p=\beta y/m+b$. Trang đích nhận $x$ từ $J$ và $\beta p$ từ mỗi trang hỗ trợ. Thế $p$ vào phương trình của $y$: $y=x+\beta^2y+\beta mb+b$. Điểm đi từ trang đích sang trang hỗ trợ rồi quay về sau hai liên kết, còn lại phần $\beta^2=0{,}64$; $m$ mất vì $m$ trang hỗ trợ chia rồi gộp lại, còn phần dịch chuyển $mb$ vào trang hỗ trợ thì tăng theo $m$. Nguồn: ghi chú bài giảng Bài 04, §1.2 (Định nghĩa 04.2), §4.1 (Mệnh đề 04.12); Leskovec, Rajaraman và Ullman 2020, §5.4.1–5.4.2.
- **NT30:** cấu trúc và dòng điểm (hình) cộng công thức; định nghĩa trong hình. **Số đếm:** 28 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 3. **note-topic-id:** `lec-04-topic-14`. **Quyết định:** gộp `s04-01` cũ với `s04-02` cũ (#60, #61); dòng thế số sang trang sau; vòng 2: dòng trung gian có $\beta^2y$, khớp cung "giữ β²" (#41); sửa (vòng 3, M4-P5, TB-3): việc của sinh viên hỏi vì sao $m$ mất trong $\beta^2y$; nhãn cung "giữ β² = 0,64".

#### `lec04-s04-02` — Hệ số khuếch đại của cụm

- **Chức năng:** bước 4, công thức trung tâm của mạch (Hệ quả 04.13, NT31); phân rã điểm của Y thành ba nguồn, móc nối sang ý tưởng (hai số hạng dịch chuyển là phần TrustRank cắt bỏ).
- **Việc của sinh viên; sản phẩm:** cộng ba số hạng ra $9/29$; đọc trên thanh phần điểm của Y đến từ dịch chuyển.
- **Nguồn:** §4.1, Hệ quả 04.13, đoạn sau Hệ quả, Ví dụ 04.8; §4.4, Ví dụ 04.11 (đoạn PageRank); `lec-04-topic-14`.
- **Mặt trang:**
  - $$y=\underbrace{\tB{\frac{x}{1-\beta^2}}}_{(1)}+\underbrace{\tD{\frac{\beta}{1+\beta}\cdot\frac mn}}_{(2)}+\underbrace{\tA{\frac1{n(1+\beta)}}}_{(3)}$$
  - `.formula-legend`: "(1) từ ngoài, khuếch đại · (2) dịch chuyển vào hỗ trợ · (3) dịch chuyển vào đích"
  - $$\tB{\frac{x}{1-\beta^2}}=\tB x+\beta^2\tB x+\beta^4\tB x+\dots$$
  - $$\tfrac{38}{1015}\cdot\tfrac{25}{9}+\tfrac8{63}+\tfrac5{63}=\tfrac{190}{1827}+\tfrac{13}{63}=\tfrac9{29}\qquad(\beta=\tfrac45,\ m=2,\ n=7)$$
  - "**Trực quan.** Hai phần ba điểm của Y đến từ dịch chuyển."
- **Hình:** `thanh-phan-ra-y-slide.svg` (mới): một thanh ngang dài $0{,}310$, nhãn "Y: 0,310" ở đầu thanh; ba đoạn: "0,104" (`term-b`, gạch chéo, nhãn "(1) từ ngoài"), "0,127" (`term-d`, chấm, nhãn "(2) vào hỗ trợ"), "0,079" (`term-a`, nền nhạt, nhãn "(3) vào đích"); ngoặc dưới đoạn (2) và (3), nhãn "dịch chuyển: 0,206"; dưới đoạn (2) nhãn "tăng theo m"; đoạn (1) chia thành các khúc giảm dần "0,037" (khúc đầu, nhãn "x"), "0,024", "0,015", "…" (phần còn lại 0,027), các cung nối khúc này sang khúc sau, nhãn chung "mỗi vòng giữ β²" (vòng 3, TB-3; số kiểm bằng `Fraction`: $x\beta^{2k}$ với $x=38/1015$); ngoặc trên cả đoạn (1), nhãn "×25/9" (#40); dưới thanh Y một thanh mờ ngắn "A: 0,103", nhãn "trang tốt cao nhất" (#39). Mọi nhãn ≤ 5 âm tiết; ba đoạn khác hoa văn, không chỉ khác màu. Tô: `\tB`, `\tD`, `\tA` trên ba số hạng của công thức, trùng ba đoạn của thanh (trang có biểu diễn thứ hai của cùng đại lượng; thêm vào danh sách trang tô của §2). Khẳng định của hình: dòng "Trực quan." của trang.
- **Ghi chú diễn giả (khoảng 110 âm tiết):** Số hạng (1) nhân đóng góp từ ngoài với hệ số khuếch đại $1/(1-\beta^2)$, bằng $25/9\approx2{,}78$ khi $\beta=4/5$: mỗi vòng Y, trang hỗ trợ, Y giữ lại $\beta^2=0{,}64$, nên $x=0{,}037$ quay về thành $0{,}024$, rồi $0{,}015$, cộng lại $0{,}104$. Số hạng (2) và (3) là phần dịch chuyển đều rơi vào cụm; trên đồ thị bảy trang tổng của chúng là $13/63\approx0{,}206$. Trên Web, với $\beta=0{,}85$, $n=10^9$ và $m=10^6$, hệ số khuếch đại là $400/111\approx3{,}60$; số hạng (2) khoảng $4{,}6\cdot10^{-4}$, gấp $4{,}6\cdot10^5$ lần điểm trung bình $10^{-9}$. Số hạng (2) tăng tuyến tính theo $m$, và người dựng cụm thêm trang hỗ trợ với giá rẻ. Trên thanh, A, trang tốt cao nhất, chỉ có $0{,}103$, bằng một phần ba Y. Kiểm trang hỗ trợ: $p=\tfrac25\cdot\tfrac9{29}+\tfrac1{35}=\tfrac{31}{203}$. Nguồn: ghi chú bài giảng Bài 04, §4.1 (Hệ quả 04.13, Ví dụ 04.8), §4.4 (Ví dụ 04.11); Leskovec, Rajaraman và Ullman 2020, §5.4.2.
- **NT30:** công thức có nhãn cộng thanh phân rã (hình). **Số đếm:** 28 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 3. **note-topic-id:** `lec-04-topic-14`. **Quyết định:** sửa (#62): legend nói rõ (2), (3) là dịch chuyển; thêm thanh phân rã; dòng thế số giữ bằng phân số; ví dụ quy mô Web xuống ghi chú diễn giả; vòng 2: số hạng (1) viết $x\cdot\tfrac{25}9$, mốc "×25/9", nhãn "tăng theo m", thanh mờ của A (#39, #40); sửa (vòng 3, TB-3): dòng hiển thị $x/(1-\beta^2)=x+\beta^2x+\beta^4x+\dots$, đoạn (1) chia khúc giảm dần, nhãn "mỗi vòng giữ β²"; dòng tùy chọn $\beta mb/(1-\beta^2)$ (M4-P5) không thêm, để trang không quá ba công thức hiển thị.

#### `lec04-s04-03` — Trang không tới được từ nơi dịch chuyển có điểm 0

- **Chức năng:** bước 4, quan sát cấu trúc dẫn tới ý tưởng (Mệnh đề 04.14, Ví dụ 04.9), kèm lý do một dòng; tiêu đề dạng câu 11 âm tiết.
- **Việc của sinh viên; sản phẩm:** chỉ trên hình vùng tới được từ B, D và nêu vì sao điểm không rời vùng đó.
- **Nguồn:** §4.1, Mệnh đề 04.14 và chứng minh, Ví dụ 04.9; `lec-04-topic-14`.
- **Mặt trang:**
  - "**Mệnh đề.** Vùng tới được từ $\{i:v_i>0\}$ không có nút cụt thì trang ngoài vùng có điểm 0."
  - "Vùng không có lối ra và nhận mọi dịch chuyển."
- **Hình:** `cat-lien-ket-slide.svg` (mới, đã có trong §5; sửa nhãn): đồ thị bảy trang; cạnh C → Y nét đứt có dấu gạch, nhãn "giả sử bỏ"; vùng A, B, C, D tô nền, nhãn "tới được từ B, D"; B, D nhãn "đã kiểm" (vòng 3, M4-P5); "không lối ra" và "giữ trọn tổng 1" trên viền vùng; hai mũi tên chấm "dịch chuyển" chỉ vào B, D; Y, P₁, P₂ xám, nhãn "điểm 0"; cạnh Y một thẻ nhỏ "dịch chuyển đều: 0,206" (đối chứng của Ví dụ 04.9, thay bảng "đều / về B, D"). Mọi nhãn ≤ 5 âm tiết. Khẳng định của hình: câu thứ hai của trang.
- **Ghi chú diễn giả (khoảng 120 âm tiết):** Chứng minh có ba bước. Vùng $U$ tới được từ nơi dịch chuyển đóng với liên kết: trang trong $U$ chỉ trỏ tới trang trong $U$. Mỗi vòng, $U$ giữ toàn bộ điểm của nó và nhận toàn bộ phần dịch chuyển, nên tổng điểm trên $U$ ở điểm cố định bằng 1, và trang ngoài $U$ có điểm 0. Ví dụ trên hình: bỏ C → Y, dịch chuyển về B, D; bốn trang đầu giữ $(9/35,59/210,19/105,59/210)$. Với dịch chuyển đều, cụm vẫn có điểm chỉ nhờ dịch chuyển: Y được $13/63\approx0{,}206$, mỗi trang hỗ trợ $1/9$. Điều kiện không nút cụt trở lại ở trang cài đặt. Ý tưởng TrustRank: dịch chuyển chỉ về trang tốt, để cụm chỉ nhận điểm qua vài liên kết từ trang tốt. Nguồn: ghi chú bài giảng Bài 04, §4.1 (Mệnh đề 04.14, Ví dụ 04.9); Leskovec, Rajaraman và Ullman 2020, §5.4.3.
- **NT30:** cấu trúc (đồ thị, vùng tới được). **Số đếm:** 28 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-14`. **Quyết định:** sửa (#63): thêm dòng lý do; bỏ dòng "Bỏ C → Y…" vì hình mang; đối chứng dịch chuyển đều là nhãn hình; vòng 2: nhãn "giả sử bỏ", "giữ trọn tổng 1" (#41); sửa (vòng 3, M4-P5): B, D nhãn "đã kiểm".

#### `lec04-s04-04` — TrustRank: dịch chuyển về các trang đã kiểm

- **Chức năng:** bước 5 (ý tưởng) gộp định nghĩa (Định nghĩa 04.15) và giả thiết cách ly gần đúng; tiêu đề dạng câu 10 âm tiết.
- **Việc của sinh viên; sản phẩm:** chỉ trên hình các đường tin cậy từ $T$ tới Y (D → C → Y, B → A → C → Y) và cạnh duy nhất vào cụm.
- **Nguồn:** §4.2, Định nghĩa 04.15, đoạn giả thiết cách ly gần đúng, đoạn đường tin cậy; `lec-04-topic-15`.
- **Mặt trang:**
  - "**Định nghĩa.** TrustRank: PageRank theo chủ đề với tập tin cậy (trusted set) $T$:"
  - $$\rho=r^*_{v_T},\qquad (v_T)_i=\begin{cases}1/\lvert T\rvert, & i\in T\\ 0, & i\notin T\end{cases}$$
  - "**Giả thiết:** cách ly gần đúng (approximate isolation): trang tốt ít trỏ vào cụm."
- **Hình:** `tin-cay-bay-trang-slide.svg` (mới, thay hình tap-tin-cay dùng lại của bản trước): đồ thị bảy trang; B, D viền đôi, nhãn "tập T"; hai mũi tên chấm "dịch chuyển" chỉ vào B, D, không vào trang nào khác; các đường D → C → Y và B → A → C → Y tô đậm, nhãn "đường tin cậy"; C nhãn "ngoài T" và "có bình luận"; cạnh C → Y nhãn "cửa duy nhất"; cụm Y, P₁, P₂ trong khung nét đứt, nhãn "mất (2), (3)" (nối với chú giải của trang hệ số khuếch đại); cạnh nhãn hai ô mẫu nhỏ cùng hoa văn với đoạn (2) (chấm) và đoạn (3) (nền nhạt) của `thanh-phan-ra-y-slide.svg`, có gạch ngang (vòng 3, M4-P5). Tô bằng nét đậm và viền đôi, không chỉ màu. Khẳng định của hình: tin cậy tới cụm chỉ qua một cạnh từ trang tốt.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** TrustRank là PageRank theo chủ đề với tập chủ đề là các trang đã kiểm, nên mọi kết quả của PageRank theo chủ đề dùng lại: hội tụ, duy nhất, chi phí mỗi vòng. Khi $T$ không chứa trang nào của cụm, hai số hạng dịch chuyển của hệ số khuếch đại biến mất; chỉ còn phần từ ngoài. Giả thiết cách ly gần đúng cho phép vài liên kết từ trang tốt vào cụm, như bình luận trên C. Với $T=\{\mathrm B,\mathrm D\}$, mọi đường từ $T$ tới Y đi qua C → Y. Vì vậy trang cho người dùng đăng liên kết không được vào tập tin cậy. Nguồn: ghi chú bài giảng Bài 04, §4.2 (Định nghĩa 04.15); Leskovec, Rajaraman và Ullman 2020, §5.4.4; Gyöngyi, Garcia-Molina và Pedersen 2004.
- **NT30:** quá trình (lan tin cậy trên đồ thị, hình). **Số đếm:** 28 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-15`. **Quyết định:** sửa (#64): hình bảy trang thay hình chung; định nghĩa rút gọn, $v_T$ trong công thức hiển thị; vòng 2: dịch chuyển chỉ vào B, D, nhãn "mất (2), (3)", "ngoài T" (#42); sửa (vòng 3, M4-P5): hai ô mẫu hoa văn gạch ngang cạnh "mất (2), (3)".

#### `lec04-s04-05` — Thuật toán: TrustRank

- **Chức năng:** bước 6 (listing); gọi lại thủ tục của PageRank theo chủ đề; một dòng tính đúng kế thừa.
- **Việc của sinh viên; sản phẩm:** nêu TRUSTRANK khác PAGERANK-THEO-CHỦ-ĐỀ ở bước nào.
- **Nguồn:** §4.3, Thuật toán 04.16; §4.4 (câu mở); `lec-04-topic-16`.
- **Mặt trang:**
  - "**Đầu vào:** như PAGERANK-THEO-CHỦ-ĐỀ, thay $v$ bằng tập tin cậy $T\ne\varnothing$."
  - "**Đầu ra:** $\rho$ và số vòng."

```
TRUSTRANK(G, T, β, τ, K)
  ▷ tập tin cậy
  với mọi trang i:
    vᵢ ← 1/|T| nếu i ∈ T, 0 nếu không
  ▷ lan tin cậy
  trả PAGERANK-THEO-CHỦ-ĐỀ(G,β,v,τ,K)
```

  - "Đúng, hội tụ như PAGERANK-THEO-CHỦ-ĐỀ với $v=v_T$."
  - "**Trường hợp biên:** $T=V$ cho PageRank của Bài 03."
- **Hình:** không (listing).
- **Ghi chú diễn giả (khoảng 60 âm tiết):** Bước *tập tin cậy* lập $v_T$ đều trên $T$; bước *lan tin cậy* gọi lại PAGERANK-THEO-CHỦ-ĐỀ, không viết phép lặp mới. TrustRank chỉ khác PageRank theo chủ đề ở cách lập $v$, nên tính đúng và hội tụ kế thừa Mệnh đề 04.5 và Định lý 04.6. Khi $T=V$, $v_T$ là phân phối đều $u$. Đầu ra gồm $\rho$ và số vòng đã chạy, như Thuật toán 04.4. Nguồn: ghi chú bài giảng Bài 04, §4.3 (Thuật toán 04.16), §4.4; Leskovec, Rajaraman và Ullman 2020, §5.4.4.
- **NT30:** listing. **Số đếm:** 33 ngoài `<pre>` (đo; trần 40); `<pre>` 6 dòng, mọi dòng ≤ 40 ký tự (một cột). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-16`. **Quyết định:** sửa (#65): bỏ dòng chi phí (sang trang Đánh giá); thêm dòng tính đúng; "▷ lan tin cậy" trên dòng `trả`; Đầu vào, Đầu ra hai dòng (#4); vòng 2: nhãn bước trên dòng riêng, mọi dòng ≤ 40 ký tự; gọi tên PAGERANK-THEO-CHỦ-ĐỀ thay số hiệu thuật toán (#43); không chép vòng ngoài của hàm con.

#### `lec04-s04-06` — Ví dụ: chạy tay TrustRank trên đồ thị bảy trang ▶

- **Chức năng:** chạy tay ngay sau listing (`data-handrun="true"`); ví dụ của mạch (NT23); hình nhỏ hiện dần cùng bảng.
- **Việc của sinh viên; sản phẩm:** tính $\rho^2_{\mathrm Y}$ từ nhãn cạnh C → Y trước khi hàng 2 hiện; nêu vì sao Y có điểm từ vòng 2, P₁ từ vòng 3.
- **Nguồn:** §4.3, Ví dụ 04.10; §4.4 (TrustRank và PageRank của Y); `lec-04-topic-16`.
- **Mặt trang:**
  - "$T=\{\mathrm B,\mathrm D\}$, $\beta=\tfrac45$, $\tau=10^{-8}$; *tập tin cậy*: $\rho^0=v_T$."
  - "*dịch chuyển*: B, D thêm $\tfrac15\cdot\tfrac12=\tfrac1{10}$ mỗi vòng."
  - bảng `t | A | B, D | C | Y | P₁, P₂ | $\lVert\rho^t-\rho^{t-1}\rVert_1$`, mỗi hàng một fragment (*lan tin cậy*, một vòng; hàng *dừng* và hàng đối chứng PageRank ở cuối; cặp $0{,}310$, $0{,}146$ của cột Y in đậm):
    - "0 | 0 | 1/2 | 0 | 0 | 0 | —"
    - "1 | 1/5 | 3/10 | 1/5 | 0 | 0 | 4/5"
    - "2 | 1/5 | 41/150 | 13/75 | 2/25 | 0 | 4/25"
    - "3 | 67/375 | 197/750 | 61/375 | 26/375 | 4/125 | 16/125"
    - "74 (dừng) | 0,145 | 0,231 | 0,131 | **0,146** | 0,058 | $<10^{-8}$"
    - "PageRank | 0,103 | 0,094 | 0,094 | **0,310** | 0,153 | —"
- **Hình:** `tin-cay-hien-dan-slide.svg` (mới, nhỏ, bên phải bảng; bản thu nhỏ của `tin-cay-bay-trang-slide.svg` không mang nhãn đường): đồ thị bảy trang, B, D viền đôi; năm lớp chồng (`figure.handrun-stack`), mỗi lớp hiện cùng một hàng bảng và chỉ thêm; nhãn hệ số cạnh hiện trước hàng dùng nó: hàng 0 tô nền B, D; hàng 1 hiện hai mũi tên chấm "+1/10" vào B, D (không dùng màu `term-a`; vòng 3, M4-P4: chuyển từ lớp hàng 0 sang lớp hàng 1, để không đọc $\tfrac12$ của hàng 0 là đã gồm $\tfrac1{10}$), tô A, C và hiện nhãn cạnh C → Y "×⅘·½"; hàng 2 tô Y và hiện nhãn cạnh Y → P₁ "×⅘·½"; hàng 3 tô P₁, P₂; hàng *dừng* hiện nhãn chung "một liên kết mỗi vòng" (5 âm tiết; T5 mặc định: bất biến khoảng cách chỉ làm nhãn hình). Phần đổi ở mỗi lượt tô nền kèm viền đậm, không chỉ màu. Khẳng định của hình: tin cậy tiến một liên kết mỗi vòng, nên Y có điểm từ vòng 2, P₁ từ vòng 3.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** Vòng 1 trùng chạy tay PageRank theo chủ đề trên bốn trang đầu: Y chưa có điểm vì $\rho^0_{\mathrm C}=0$. Vòng 2: C có bậc ra 2, nên Y nhận $\tfrac45\cdot\tfrac12\cdot\tfrac15=\tfrac2{25}$, còn A chỉ nhận nửa điểm của C: $\rho^2_{\mathrm A}=\tfrac45(\tfrac12\cdot\tfrac3{10}+\tfrac12\cdot\tfrac15)=\tfrac15$. Vòng 3: tin cậy tới P₁, P₂, $\tfrac45\cdot\tfrac12\cdot\tfrac2{25}=\tfrac4{125}$. Cụm không nhận dịch chuyển, nên tin cậy chỉ đi thêm một liên kết mỗi vòng. Giới hạn: $(21/145,67/290,19/145,67/290,38/261,76/1305,76/1305)$; kiểm hàng Y: $\tfrac45(\tfrac12\cdot\tfrac{19}{145}+2\cdot\tfrac{76}{1305})=\tfrac{38}{261}$. Cột cuối ghi $\lVert\rho^t-\rho^{t-1}\rVert_1$, cùng quy ước với hàng dừng. Với số thực, $\lVert\rho^{74}-\rho^{73}\rVert_1\approx9{,}6\cdot10^{-9}\le\tau$, nên phép lặp dừng sau 74 vòng; ba chữ số thập phân của $\rho^{74}$ trùng giới hạn. Y từ $0{,}310$ của PageRank xuống $0{,}146$. Nguồn: ghi chú bài giảng Bài 04, §4.3 (Ví dụ 04.10), §4.4.
- **NT30:** vết thực thi (bảng một hàng mỗi vòng) cộng đồ thị hiện dần (hình). **Số đếm:** 25 (đo; trần 30). **Fragment:** 6 (mỗi hàng một lượt; lớp hình đi cùng hàng). **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-16`. **Quyết định:** sửa (#67): hình nhỏ hiện dần; hai dòng chữ thành nhãn cạnh; thêm dòng *dịch chuyển* và hàng PageRank; dòng dừng 74 vòng xuống ghi chú diễn giả; cột "B, D", "P₁, P₂" thay "B = D"; vòng 2 (#44): nhãn cạnh "×⅘·½" hiện trước hàng dùng nó, mũi tên "+1/10"; hàng "74 (dừng)" thay "giới hạn" (đã kiểm bằng gói mã: dừng sau 74 vòng, $\Delta_{73}\approx9{,}6\cdot10^{-9}$, ba chữ số trùng giới hạn); in đậm $0{,}310$, $0{,}146$; sửa (vòng 3, TB-1, M4-P4): cột cuối $\lVert\rho^t-\rho^{t-1}\rVert_1$, hàng 0 "—", hàng 1–3 là $\tfrac45$, $\tfrac4{25}$, $\tfrac{16}{125}$ (kiểm bằng `Fraction` và gói mã), bỏ $\tfrac{176}{1875}$, hàng dừng "$<10^{-8}$"; dòng dữ kiện thêm $\tau=10^{-8}$; mũi tên "+1/10" sang lớp hàng 1 (số fragment giữ 6).

#### `lec04-s04-07` — Cài đặt TrustRank

- **Chức năng:** bước 7; điểm cần lưu ý, không mã (NT-DSFA-16(e)).
- **Việc của sinh viên; sản phẩm:** nêu lỗi khi $T$ rỗng và đường rò của phần bù nút cụt vào cụm.
- **Nguồn:** §4.1 (đoạn sau Ví dụ 04.9: C cụt), §4.3 (hàm `trustrank`), Nhận xét 04.18; `lien_ket_rac.py`; `lec-04-topic-16`, `-17`.
- **Mặt trang:** hai ý (danh sách):
  - "Lập $v_T$ đủ $n$ trang, kiểm $T\ne\varnothing$ vì chia cho $\lvert T\rvert$, rồi gọi lại hàm PageRank theo chủ đề."
  - "Nút cụt: phần bù chia đều cho mọi trang, kể cả cụm; bỏ $\mathrm C\to\mathrm Y$ và $\mathrm C\to\mathrm A$, Y vẫn được $0{,}120$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 110 âm tiết):** Hàm `trustrank` của gói lập $v_T$ đủ mọi trang rồi gọi `pagerank_theo_chu_de`; tham số `mot` chọn kiểu số như Bài 03. Với $T=\{\mathrm B,\mathrm D\}$, số hữu tỷ, $\tau=0$ và 3 vòng, hàm trả Y bằng $26/375$, khớp bảng chạy tay. Khi C thành nút cụt, phần bù $\beta\delta/n$ chia đều cho mọi trang, kể cả ba trang của cụm, nên Y có $988/8235\approx0{,}120$ dù không trang nào trỏ tới Y. Chọn tập hạt giống theo hai cách: các trang có PageRank cao nhất, hay các miền cấp tên có kiểm soát như `.edu`, `.gov`, `.mil`. Tập hạt giống cần nhỏ để người kiểm xem hết, và đủ lớn để mọi trang tốt tới được từ $T$ bằng đường ngắn. Nguồn: ghi chú bài giảng Bài 04, §4.1, §4.3, Nhận xét 04.18; Leskovec, Rajaraman và Ullman 2020, §5.4.4.
- **NT30:** —(danh sách hai ý). **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-16`. **Quyết định:** sửa (#68): tiêu đề "Cài đặt TrustRank" (#8); kiểm $T\ne\varnothing$ và nút cụt lên mặt trang; ý chọn tập hạt giống xuống ghi chú diễn giả (ba ý đo 52 > 40); vòng 2: ý hai nêu cơ chế rò (#45); cách xử lý rò không lên trang (C3, chờ sửa ghi chú §4.3).

#### `lec04-s04-08` — Đánh giá TrustRank

- **Chức năng:** bước 8 (NT-DSFA-14): bất biến và cách giữ; thời gian; bộ nhớ; số vòng (tốt nhất, xấu nhất, trung bình chỉ khác ở số vòng); chi phí người kiểm. Trang mới, trả bằng phép gộp ở `s04-01` (#60, #66).
- **Việc của sinh viên; sản phẩm:** nêu vì sao $\rho^t$ luôn là phân phối; so chi phí với PageRank theo chủ đề.
- **Nguồn:** §2.4, Mệnh đề 04.5, Mệnh đề 04.7 và đoạn $K_\varepsilon=86$; §4.3, Thuật toán 04.16 (bảng chi phí, câu về tập hạt giống), Ví dụ 04.10 (74 vòng); §4.4 (câu mở); `lec-04-topic-16`, `-17`.
- **Mặt trang:**
  - "**Bất biến:** $\rho^t$ là phân phối ($\rho^0=v_T$; $F_{v_T}$ giữ phân phối)."
  - bảng `Đại lượng | TrustRank`:
    - "Thời gian | $n+K(5n+\ell)$ (thêm $n$)"
    - "Bộ nhớ | $16n$ byte, cộng $v_T$"
    - "Số vòng | tốt nhất 1; ví dụ 74; xấu nhất 86"
    - "Người kiểm | xem hết tập hạt giống (seed set) để chọn $T$"
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 110 âm tiết):** Bất biến giữ vì $\rho^0=v_T$ là phân phối và $F_{v_T}$ biến phân phối thành phân phối (Mệnh đề 04.5). Thời gian: $n$ phép gán cho bước *tập tin cậy*, mỗi vòng $5n+\ell$ như PageRank theo chủ đề. Mọi vòng tốn như nhau, nên các trường hợp chỉ khác ở số vòng. Tốt nhất 1 vòng, khi $v_T$ đã là điểm cố định, chẳng hạn $T=V$ trên một chu trình. Xấu nhất $K_\varepsilon=\lceil\ln(2/\varepsilon)/\ln(1/\beta)\rceil$, bằng 86 với $\beta=4/5$, $\varepsilon=10^{-8}$, với mọi $T$. Số vòng thực đổi theo $T$: đồ thị bảy trang dừng sau 74 vòng. Bộ nhớ ngoài danh sách kề: $16n$ byte cho $\rho$, $\rho'$, cộng $v_T$. Chi phí lớn nhất không nằm trong phép tính: người kiểm phải xem mọi trang của tập hạt giống để chọn $T$. Nguồn: ghi chú bài giảng Bài 04, §2.4 (Mệnh đề 04.5, Mệnh đề 04.7), §4.3 (Thuật toán 04.16, Ví dụ 04.10); Leskovec, Rajaraman và Ullman 2020, §5.4.4.
- **NT30:** —(bảng chi phí). **Số đếm:** 40 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-17`. **Quyết định:** thêm (#66, T2 mặc định); bất biến khoảng cách không lên mặt trang (T5 mặc định); bộ nhớ ghi theo ghi chú; vòng 2: hàng "Xấu nhất / ví dụ", ô thời gian "(thêm $n$)", cặp $(\beta,\varepsilon)$ xuống ghi chú diễn giả (#46); sửa (vòng 3, TB-6, M4-P3): một hàng "Số vòng | tốt nhất 1; ví dụ 74; xấu nhất 86" (tốt nhất 1 kiểm bằng gói mã: chu trình ba trang, $T=V$, dừng sau 1 vòng); trung bình không phân tích riêng vì mỗi vòng tốn như nhau, chỉ số vòng đổi theo $T$; hàng Người kiểm thêm "để chọn $T$", bù bằng bỏ "cho $\rho$, $\rho'$" ở hàng Bộ nhớ và rút dòng bất biến (bỏ "vì", "và").

#### `lec04-s04-09` — TrustRank của trang đích

- **Chức năng:** bước 8 (đánh giá chất lượng đầu ra; Mệnh đề 04.17); câu hỏi của mạch 4 (NT33), ba phương án dựng trên hiểu nhầm; công thức chồng có gạch thay dòng "Trực quan." bằng chữ (#69).
- **Việc của sinh viên; sản phẩm:** đọc hai công thức chồng nhau, chỉ số hạng biến mất; chọn phương án.
- **Nguồn:** §4.4, Mệnh đề 04.17 và chứng minh, Ví dụ 04.11; `lec-04-topic-17`.
- **Mặt trang:**
  - "**Mệnh đề.** Không nút cụt, $T$ không chứa trang của cụm thì:"
  - $$\begin{aligned}y&=\frac{x}{1-\beta^2}+\cancel{\frac{\beta}{1+\beta}\cdot\frac mn}+\cancel{\frac1{n(1+\beta)}}\\[2pt] \xrightarrow{\;b_{\mathrm Y}\,=\,b_{\mathrm P_k}\,=\,0\;}\quad y_\rho&=\underbrace{\frac{x_\rho}{1-\beta^2}}_{(1)},\qquad p_\rho=\frac{\beta\,y_\rho}{m}\end{aligned}$$
  - $$\begin{aligned}x_\rho&=\sum_{j\in J}\frac{\beta\,\rho_j}{d_j}=\tfrac45\cdot\tfrac12\cdot\underbrace{\tfrac{19}{145}}_{\rho_{\mathrm C}\,\approx\,0{,}131}=\tfrac{38}{725}\\ x&=\tfrac45\cdot\tfrac12\cdot\underbrace{\tfrac{19}{203}}_{r^*_{\mathrm C}\,\approx\,0{,}094}=\tfrac{38}{1015}\;<\;x_\rho\end{aligned}$$
  - $$y_\rho=\frac{38/725}{9/25}=\frac{38}{261}\approx0{,}146$$
  - `.formula-legend`: "(1) từ ngoài, khuếch đại"
  - "**Câu hỏi:** cách nào tăng $y_\rho$?" (`<p>`), ba phương án là ba mục `<li>`:
    - "(a) thêm 1000 trang hỗ trợ"
    - "(b) xin liên kết $\mathrm D\to\mathrm Y$"
    - "(c) cả hai như nhau"
- **Hình:** không (hai công thức chồng có gạch là biểu diễn trực quan của trang; không tô màu).
- **Ghi chú diễn giả (khoảng 100 âm tiết):** Lập luận ba nguồn điểm lặp lại với $b=0$ trên cụm: các trang của cụm không thuộc $T$, nên không nhận dịch chuyển. Giả thiết không nút cụt cần thiết: khi C cụt, phần bù chia đều cho cả cụm. Hai số hạng bị gạch là phần dịch chuyển vào cụm; chỉ còn phần từ ngoài, vẫn nhân hệ số khuếch đại. C ở cạnh $T$ nên có TrustRank $0{,}131$, lớn hơn PageRank $0{,}094$; vì vậy $x_\rho>x$, và Y vẫn được $0{,}146$. Hiểu nhầm sau các phương án: (a) mang số hạng chứa $m$ của PageRank sang TrustRank; (c) nghĩ mỗi cách đều thêm chút điểm như nhau. Lời giải ở trang sau. Nguồn: ghi chú bài giảng Bài 04, §4.4 (Mệnh đề 04.17, Ví dụ 04.11); Leskovec, Rajaraman và Ullman 2020, §5.4.4.
- **NT30:** công thức có nhãn, công thức chồng có gạch, câu hỏi. **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 3, 4. **note-topic-id:** `lec-04-topic-17`. **Quyết định:** sửa (#69): tiêu đề bỏ tiền tố (#8); $x_\rho$ vào công thức hiển thị; legend ≤ 6 âm tiết; câu hỏi mới ba phương án; vòng 2: công thức $x_\rho>x$; câu hỏi bỏ "gấp đôi" (chưa có số kiểm), phương án (b) là liên kết D → Y (#47; đã kiểm bằng gói mã: thêm D → Y thì $y_\rho$ tăng, thêm trang hỗ trợ thì không đổi; không ghi số lên trang); sửa (vòng 3, M4-P2): mệnh đề thêm giả thiết không nút cụt (khớp Mệnh đề 04.12, gỡ mâu thuẫn với $0{,}120$ ở trang cài đặt); nhãn mũi tên $b_{\mathrm Y}=b_{\mathrm P_k}=0$ (không chữ Việt trong `\text{}`); dòng $x$ có ngoặc dưới $r^*_{\mathrm C}\approx0{,}094$ đặt dưới dòng $x_\rho$; câu hỏi bỏ chữ "được" để bù.

#### `lec04-s04-10` — TrustRank của trang đích, lời giải

- **Chức năng:** lời giải câu hỏi của mạch; giới hạn của quy tắc ngưỡng TrustRank, dẫn sang khối lượng rác.
- **Việc của sinh viên; sản phẩm:** đọc trên trục số các trang bị ngưỡng bắt.
- **Nguồn:** §4.4, đoạn sau Mệnh đề 04.17, Ví dụ 04.11, đoạn thứ tự và quy tắc ngưỡng, câu cuối §4; `lec-04-topic-17`.
- **Mặt trang:**
  - "**Lời giải:** (b); $y_\rho$ chỉ tăng theo $x_\rho$, không theo $m$."
  - "Ngưỡng nào bắt Y cũng bắt A, C."
  - "Trang tốt ngoài $T$ cũng thấp: một số không tách được."
- **Hình:** `trustrank-truc-so-slide.svg` (mới, bản `-slide` của note-trustrank-truc-so, #9; chữ ≥ 22 px khi hiển thị ở 1600 × 900): trục 0–0,25; điểm P₁, P₂ (0,058), C (0,131), A (0,145), Y (0,146), B, D (0,231); vạch nét đứt "ngưỡng 0,16"; ngoặc "bị đánh dấu" phủ P₁, P₂, C, A, Y; Y, P₁, P₂ trong khung nét đứt nhãn "cụm"; A, C viền đậm nhãn "bắt nhầm" và "ngoài T"; phía trên trục một mốc mờ "$x_\rho$: 0,052" ở vị trí 0,052, ngay trái P₁, P₂, cung mũi tên từ mốc tới Y nhãn "×25/9", cùng dạng với ngoặc "×25/9" của `thanh-phan-ra-y-slide.svg`; dưới mốc nhãn "T không trỏ vào cụm" (5 âm tiết; vòng 3, TB-12: mặt trang đã ở trần 30, vế giả thiết thành nhãn hình) (vòng 3, M4-P1; $38/725\approx0{,}052$, $\tfrac{38}{725}\cdot\tfrac{25}9=\tfrac{38}{261}$); ngoặc nhỏ giữa A và Y, nhãn "sát nhau" (#48; không ghi "hơn 0,001": hiệu đúng $29/37845\approx0{,}0008$). Mọi nhãn ≤ 5 âm tiết; phân biệt bằng nét và viền, không chỉ màu. Khẳng định của hình: dòng thứ hai của trang.
- **Ghi chú diễn giả (khoảng 130 âm tiết):** Hai số hạng dịch chuyển của hệ số khuếch đại, tổng $13/63$ trên đồ thị bảy trang, biến mất vì $v_T$ bằng 0 trên cụm, nên người dựng cụm không còn lợi khi thêm trang hỗ trợ. $y_\rho$ chỉ tăng theo $x_\rho$, tức theo liên kết từ trang gần $T$, và giả thiết cách ly gần đúng giữ $x_\rho$ nhỏ. Ngưỡng $0{,}16$ trên hình bắt cụm Y, P₁, P₂ và cả A, C. A ($0{,}145$) đứng sát dưới Y ($0{,}146$), C ở $0{,}131$, nên mọi ngưỡng bắt được Y đều bắt cả A và C. A, C ở ngoài $T$, không nhận dịch chuyển, nên TrustRank thấp; cụm vẫn nhân $x_\rho\approx0{,}052$ lên $25/9$ lần, đẩy Y lên ngang A. Một con số không tách được hai nguyên nhân. Phương án (b) thắng vì D thuộc $T$: liên kết từ $T$ vào cụm phá giả thiết cách ly. Nguồn: ghi chú bài giảng Bài 04, §4.4 (Mệnh đề 04.17, Ví dụ 04.11); Leskovec, Rajaraman và Ullman 2020, §5.4.4.
- **NT30:** so sánh trên trục số (hình). **Số đếm:** 30 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-17`. **Quyết định:** sửa (#70, #12): hình trục số bản `-slide`; vòng 2 (#48): câu tổng quát "Ngưỡng nào bắt Y cũng bắt A, C"; bỏ chữ "xa"; phát biểu ngưỡng 0,16 đủ Y, P₁, P₂ cùng A, C còn ở trang ý tưởng khối lượng rác và ở ghi chú diễn giả; sửa (vòng 3, M4-P1): lời giải thêm "không theo $m$"; dòng ba "Trang tốt ngoài $T$ cũng thấp: một số không tách được."; hình thêm mốc $x_\rho$, cung "×25/9" tới Y, nhãn "ngoài T" ở A, C; sửa (vòng 3, TB-12): vế "T không trỏ vào cụm" là nhãn dưới mốc $x_\rho$ (thêm vào mặt trang sẽ vượt 30).

#### `lec04-s04-11` — Bài tập: TrustRank với một trang tin cậy

- **Chức năng:** bước 10, chỉ đề; không dòng nguồn trên mặt trang (#6, NT-DSFA-8).
- **Nguồn:** §4.4, Bài tập 04.3 (MMDS Bài 5.4.2(a), §5.4.6, tr.204); `lec-04-topic-17`.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.3):** chỉ B là trang tin cậy của đồ thị bốn trang."
  - "Tính TrustRank của mỗi trang với $\beta=\tfrac45$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 40 âm tiết):** Gợi ý: $v_T=(0,1,0,0)$; giải bốn phương trình $\rho=F_{v_T}(\rho)$, để ý hàng C bằng hàng B trừ $\tfrac15$. Lời giải: $\rho=(198,263,116,158)/735$; B cao nhất, C thấp nhất vì B không trỏ tới C. Lỗi hay gặp: chia $1-\beta$ cho bốn trang thay cho dồn cả vào B. Nguồn: ghi chú bài giảng Bài 04, Bài tập 04.3; Leskovec, Rajaraman và Ullman 2020, Bài 5.4.2(a), §5.4.6, tr.204.
- **NT30:** —. **Số đếm:** 23 (đo; trần 60, trang chỉ đề). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-17`. **Quyết định:** sửa (#6): bỏ dòng nguồn; tách đề thành hai dòng (PARA2).

### Mạch 5 — Khối lượng rác (`#/5`, 8 trang, 12 phút)

Vòng rút gọn của cải tiến (NT-DSFA-14 bước 9: lặp lại từ ý tưởng): giới hạn của ngưỡng TrustRank và ý tưởng so với PageRank, có hình cột (`s05-01`); định nghĩa (`s05-02`); listing kèm chi phí (`s05-03`); chạy tay ▶ có câu hỏi của mạch (`s05-04`); đánh giá: ngưỡng $s>0$ so với ngưỡng TrustRank, Mệnh đề 04.21 và hệ quả (nghi vấn khi $s$ gần 1) (`s05-05`); giả thiết không được bỏ: tập tin cậy chứa trang có bình luận (`s05-06`, Tình huống 04.3); bài tập (`s05-07`). Ví dụ của mạch: Ví dụ 04.12. Trang ý tưởng là trang thêm (phân loại #73, T1 mặc định), trả bằng phép gộp hai trang ở mạch 2 (#34).

#### `lec04-s05-00` — Khối lượng rác (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5."; `h2` "Khối lượng rác"; `p.strand-lead` "TrustRank thấp vì trang ở xa T hay vì trang là rác; so với PageRank của chính trang để tách hai lý do." (23 âm tiết; chữ T thường, không KaTeX); `p.strand-keys` "hai lý do TrustRank thấp · khối lượng rác · s gần 1 · cùng hệ số β · cách ly gần đúng". (Chữ "β" là ký tự thường, không công thức; nếu lint coi là công thức, thay "cùng hệ số".)
- **Ghi chú diễn giả (khoảng 40 âm tiết):** Ngưỡng TrustRank $0{,}16$ bắt cụm Y, P₁, P₂ và cả A, C. Trang tốt nằm xa $T$ có TrustRank thấp, nhưng PageRank của nó cũng thấp; trang của cụm có TrustRank thấp mà PageRank cao. So hai điểm của cùng một trang tách được hai trường hợp. Nguồn: ghi chú bài giảng Bài 04, §4.4 (câu cuối), §5 (đoạn mở); Leskovec, Rajaraman và Ullman 2020, §5.4.5.
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề mạch không đếm). **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** sửa câu dẫn và khóa (#71, #72); sửa (vòng 3, M5-P1): khóa "ngưỡng 0" thành "s gần 1" (chữ s thường, không KaTeX).

#### `lec04-s05-01` — TrustRank thấp chưa chắc là rác

- **Chức năng:** bước 9, mở vòng cải tiến từ giới hạn của thuật toán chính; ý tưởng (so TrustRank với PageRank của chính trang), bằng hình cột; tiêu đề dạng câu 7 âm tiết.
- **Việc của sinh viên; sản phẩm:** đọc trên hình trang nào có hai cột cùng thấp, trang nào có khoảng hở lớn giữa hai cột.
- **Nguồn:** §4.4 (thứ tự TrustRank, quy tắc ngưỡng, câu cuối); §5, đoạn mở; Ví dụ 04.2 ($r^*$), Ví dụ 04.10 ($\rho$); `lec-04-topic-18`.
- **Mặt trang:**
  - "Ngưỡng TrustRank $0{,}16$ bắt cụm Y, P₁, P₂ và cả A, C."
  - "So TrustRank với PageRank của chính trang thì bỏ được yếu tố khoảng cách."
- **Hình:** `cot-pr-tr-slide.svg` (mới; cùng kiểu với hình cột hai bảng điểm của trang ví dụ dịch chuyển về B, D): biểu đồ cột nhóm, năm nhóm xếp theo vai trò "B, D", A, C, Y, "P₁, P₂" (vòng 3, M5-P4); dưới trục ba ngoặc "tập T" (B, D, viền đôi; #49), "trang tốt" (A, C), "cụm" (Y, P₁, P₂); trên nhóm B, D nhãn "nhận hết dịch chuyển" (5 âm tiết); mỗi nhóm hai cột, "PageRank" (nền xám đặc) và "TrustRank" (gạch chéo), tên cột ghi trực tiếp trên hai cột của nhóm A; số trên đầu cột: A 0,103 / 0,145; B, D 0,094 / 0,231; C 0,094 / 0,131; Y 0,310 / 0,146; P₁, P₂ 0,153 / 0,058; đường nét đứt ngang ở 0,16, nhãn "ngưỡng TrustRank"; chỉ bốn cột TrustRank dưới ngưỡng (A, C, Y, nhóm P₁, P₂) có viền đậm, cột PageRank không viền; ở Y một ngoặc phủ khoảng hở 0,164 giữa hai cột, nhãn "không đến từ T" và cạnh đó "s > 0" (vòng 3, TB-11); một ngoặc trên hai nhóm liền nhau A, C, nhãn "ngoài T, cả hai thấp" (5 âm tiết; không còn mũi tên vượt qua nhóm B, D); ở A, phần cột TrustRank vượt cột PageRank có nhãn "nhận thêm từ T" (#51). Mọi nhãn ≤ 5 âm tiết; phân biệt bằng nền và gạch chéo, không chỉ màu. Khẳng định của hình: A, C ở ngoài $T$, hai cột cùng thấp; Y có PageRank gấp đôi TrustRank vì điểm đến từ cụm.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** A và C ở ngoài $T$ nên có TrustRank thấp, nhưng PageRank của chúng cũng thấp, và phần lớn PageRank đó đến từ các trang tốt. B, D nhận hết phần dịch chuyển của TrustRank, nên cột TrustRank của chúng cao hơn cột PageRank. Y có PageRank $0{,}310$, gấp đôi TrustRank $0{,}146$: khoảng hở $0{,}164$ là phần không đến từ $T$. PageRank của Y có phần dịch chuyển đều rơi vào cụm, $13/63\approx0{,}206$; TrustRank không có phần đó. Chia TrustRank cho PageRank của chính trang đưa mọi trang về cùng thang, nên trang xa $T$ không còn bị phạt vì khoảng cách. Nguồn: ghi chú bài giảng Bài 04, §4.4 (Ví dụ 04.11), §5 (đoạn mở); Leskovec, Rajaraman và Ullman 2020, §5.4.5.
- **NT30:** so sánh (hình cột). **Số đếm:** 26 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** thêm (#73, T1 mặc định); vòng 2: nhãn "tập T", "ngoài T, cả hai thấp", "nhận thêm từ T", chỉ viền cột TrustRank dưới ngưỡng (#49, #51); phát biểu ngưỡng ghi đủ Y, P₁, P₂ cùng A, C, trùng câu ở trang lời giải TrustRank (#12); sửa (vòng 3, M5-P4, TB-11): nhóm cột xếp B, D | A | C | Y | P₁, P₂ với ba ngoặc vai trò; nhãn "nhận hết dịch chuyển" trên B, D; nhãn "s > 0" ở Y; mô tả sửa "năm cột" thành "bốn cột".

#### `lec04-s05-02` — Khối lượng rác của một trang

- **Chức năng:** định nghĩa (Định nghĩa 04.19); công thức trung tâm của mạch (NT31).
- **Việc của sinh viên; sản phẩm:** tính $s$ của P₁ từ hình cột: $1-0{,}058/0{,}153\approx0{,}62$ (#54; không chọn A, để không lộ lời giải câu hỏi của mạch).
- **Nguồn:** §5, Định nghĩa 04.19, hai đoạn sau định nghĩa; Ví dụ 04.12 (hàng Y); `lec-04-topic-18`.
- **Mặt trang:**
  - "**Định nghĩa.** Khối lượng rác (spam mass), với PageRank $r^*$ và TrustRank $\rho$ cùng $\beta$:"
  - $$s_i=\frac{\overbrace{r^*_i-\rho_i}^{(1)}}{\underbrace{r^*_i}_{(2)}}=1-\frac{\rho_i}{r^*_i}$$
  - `.formula-legend`: "(1) PageRank trừ TrustRank · (2) toàn bộ PageRank"
  - $$s_{\mathrm Y}=\frac{0{,}310-0{,}146}{0{,}310}\approx0{,}53,\qquad 1-\frac{38/261}{9/29}=1-\frac{38}{81}=\frac{43}{81}$$
  - $$s_{\mathrm P_1}=1-\frac{0{,}058}{0{,}153}\approx\;?$$
  - "**Trực quan.** $s_i$ gần 1: nghi vấn; $s_i<0$: trang nhận thêm từ $T$."
- **Hình:** không (trang công thức; không tô màu vì không có biểu diễn thứ hai).
- **Ghi chú diễn giả (khoảng 90 âm tiết):** $r^*_i\ge(1-\beta)/n>0$ vì mọi trang nhận phần dịch chuyển đều, nên $s_i$ xác định. Hiệu $r^*_i-\rho_i$ là phần PageRank vượt quá phần nhận được khi mọi bước dịch chuyển đi tới $T$; $s_i$ là tỷ lệ của phần đó trong PageRank. Trang có $s_i$ gần 1, tức hầu hết PageRank không đến từ $T$, là trang nghi vấn; trang có $s_i$ âm hay gần 0 không nghi vấn. Tử số âm khi trang nhận từ $T$ nhiều hơn PageRank của nó, như A; vì vậy chú giải gọi tử số là hiệu, không gọi là một phần. Nguồn: ghi chú bài giảng Bài 04, §5 (Định nghĩa 04.19); Leskovec, Rajaraman và Ullman 2020, §5.4.5.
- **NT30:** công thức có nhãn. **Số đếm:** 36 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** sửa (#76): tiêu đề bỏ tiền tố (#8); nhãn mới cho tử và mẫu; dòng thế số thập phân kèm $43/81$; Trực quan nêu $s<0$; vòng 2: Trực quan nêu cả "$s$ gần 1: nghi vấn" (#50); sửa (vòng 3, TB-11, M5 điểm nhỏ): chú giải (1) "PageRank trừ TrustRank" (đúng cả khi âm); dòng hiển thị $s_{\mathrm P_1}$ để trống kết quả cho việc của sinh viên; vế sau của Trực quan "trang nhận thêm từ $T$", cùng chữ với nhãn hình cột.

#### `lec04-s05-03` — Thuật toán: khối lượng rác

- **Chức năng:** listing của cải tiến, kèm chi phí (vòng rút gọn: ý tưởng, mã giả, độ phức tạp); chi phí ở lại trang này (#77 bác bỏ việc chuyển).
- **Việc của sinh viên; sản phẩm:** câu hỏi miệng: thử hai tập $T$ tốn bao nhiêu, khi PageRank không phụ thuộc $T$; đáp: $K(4n+\ell)+2\big(K(5n+\ell)+2n\big)$ (#54).
- **Nguồn:** §5, Thuật toán 04.20 (đầu vào, giả thiết, trường hợp biên, bảng chi phí); `lec-04-topic-18`.
- **Mặt trang:**
  - "**Đầu vào:** như TrustRank."
  - "**Đầu ra:** véc-tơ $s$."

```
KHỐI-LƯỢNG-RÁC(G, T, β, τ, K)
  r* ← PAGERANK(G, β, τ, K)        ▷ PageRank
  ρ ← TRUSTRANK(G, T, β, τ, K)     ▷ TrustRank
  với mọi trang i:                 ▷ so sánh
    sᵢ ← 1 − ρᵢ / r*ᵢ
  trả s
```

  - "**Trường hợp biên:** $T=V$ cho $\rho=r^*$ và $s=0$, nhờ cùng $\beta$."
  - $$\underbrace{K(4n+\ell)}_{(1)}+\underbrace{K(5n+\ell)+n}_{(2)}+\underbrace{n}_{(3)}=K(9n+2\ell)+2n$$
  - `.formula-legend`: "(1) PageRank · (2) TrustRank, kể lập $v_T$ · (3) so sánh"
  - "phép toán, tối đa; bộ nhớ $24n$ byte."
- **Hình:** không (listing).
- **Ghi chú diễn giả (khoảng 80 âm tiết):** PAGERANK là Thuật toán 03.12, mỗi vòng $4n+\ell$; TRUSTRANK tốn thêm $n$ phép gán cho bước *tập tin cậy* và $5n+\ell$ mỗi vòng. Bước *so sánh* chia hợp lệ vì $r^*_i\ge(1-\beta)/n>0$. Hai phép lặp dùng cùng $\beta$: khác $\beta$ thì $T=V$ vẫn cho $s\ne0$. Công thức chi phí là cận tối đa, khi mỗi phép lặp chạy đủ $K$ vòng. Bộ nhớ $24n$ byte cho ba véc-tơ $r^*$, $\rho$, $s$, cộng các véc-tơ làm việc của phép lặp. Với $n=10^9$, $\ell=10^{10}$, $K=86$: khoảng $2{,}50\cdot10^{12}$ phép toán; thử nhiều tập tin cậy thì PageRank chỉ cần tính một lần. Nguồn: ghi chú bài giảng Bài 04, §5 (Thuật toán 04.20); Leskovec, Rajaraman và Ullman 2020, §5.4.5.
- **NT30:** listing cộng công thức chi phí có nhãn. **Số đếm:** 37 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** sửa: Đầu vào, Đầu ra hai dòng (#4); chi phí gắn nhãn theo bước; "cùng $\beta$" vào dòng Đầu vào; vòng 2: nhãn (2) "TrustRank, kể lập $v_T$"; việc của sinh viên là hai tập $T$ (#54); sửa (vòng 3, M5-P2): "cùng $\beta$" chuyển từ Đầu vào sang Trường hợp biên làm lý do; dòng chi phí thêm "tối đa", bỏ "cho $r^*$, $\rho$, $s$" (xuống ghi chú diễn giả).

#### `lec04-s05-04` — Ví dụ: khối lượng rác trên đồ thị bảy trang ▶

- **Chức năng:** chạy tay ngay sau listing (`data-handrun="true"`); ví dụ của mạch (NT23); câu hỏi của mạch 5 (NT33) đứng sẵn, lời giải ở fragment cuối. Bảng chuyển vị: cột là trang, hàng là bước của listing (#78).
- **Việc của sinh viên; sản phẩm:** sau hàng *TrustRank*, so hai hàng theo từng cột và đoán dấu của $s$ ($\rho<r^*$ thì $s>0$), rồi chọn phương án (#53).
- **Nguồn:** §5, Ví dụ 04.12; `lec-04-topic-18`.
- **Mặt trang:**
  - "**Câu hỏi:** với $T=\{\mathrm B,\mathrm D\}$, ngưỡng $s_i>0$ bắt: (a) chỉ Y; (b) Y, P₁, P₂; (c) Y, P₁, P₂, A, C?"
  - bảng ` | B, D | A | C | Y | P₁, P₂` (ô đầu để trống; cột xếp theo vai trò như hình cột, vòng 3, M5-P4), mỗi hàng một fragment; trên tiêu đề cột một hàng nhóm, ô gộp trên hai cột cuối ghi «cụm», hai cột đó viền đậm chung (#53):
    - " | | | | cụm" (hàng nhóm, không phải fragment)
    - "*PageRank* $r^*$ | 0,094 | 0,103 | 0,094 | 0,310 | 0,153"
    - "*TrustRank* $\rho$ | 0,231 | 0,145 | 0,131 | 0,146 | 0,058"
    - "*so sánh* $s$ | −1,47 | −0,40 | −0,40 | 0,53 | 0,62"
  - hiện cùng hàng *so sánh*: $$\frac{\rho_{\mathrm A}}{r^*_{\mathrm A}}=\frac{21/145}{3/29}=\frac75,\qquad\frac{\rho_{\mathrm C}}{r^*_{\mathrm C}}=\frac{19/145}{19/203}=\frac75,\qquad s_{\mathrm A}=s_{\mathrm C}=-\frac25$$
  - fragment cuối: "**Lời giải:** (b); A, C có $s=-0{,}40$."
- **Hình:** không (bảng; hình hai trục ngưỡng ở trang sau).
- **Ghi chú diễn giả (khoảng 110 âm tiết):** Hai hàng đầu lấy từ PageRank của đồ thị bảy trang và từ bảng chạy tay TrustRank, cùng $\beta=4/5$. Hàng Y: $\tfrac{38}{261}\cdot\tfrac{29}9=\tfrac{38}{81}$, $s_{\mathrm Y}=\tfrac{43}{81}$. Hàng *so sánh* tính từ giá trị đúng (phân số của ghi chú), không từ hai hàng số thập phân: chia hai số đã làm tròn, chẳng hạn $0{,}231:0{,}094$, cho $s\approx-1{,}46$ thay cho $-1{,}47$. Dòng mẫu tính A và C bằng phân số đúng: cả hai có tỷ số $7/5$, nên cùng $s=-2/5$. Hiểu nhầm sau các phương án: (a) nghĩ chỉ trang đích bị đẩy điểm, trong khi trang hỗ trợ cũng nhận điểm từ Y; (c) mang ngưỡng TrustRank sang. B, D có $s\approx-1{,}47$ vì thuộc $T$: tin cậy của chúng gồm cả phần dịch chuyển. Nguồn: ghi chú bài giảng Bài 04, §5 (Ví dụ 04.12).
- **NT30:** vết thực thi (bảng một hàng mỗi bước). **Số đếm:** 39 (đo; trần 40). **Fragment:** 4 (ba hàng, lời giải). **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** sửa (#78): chuyển vị bảng, gộp B, D và P₁, P₂ còn năm cột; bỏ hàng $\rho/r^*$; dòng mẫu A bằng công thức hiển thị; tỷ số của C tính bằng phân số; câu hỏi rút gọn; vòng 2: câu hỏi ghi $T=\{\mathrm B,\mathrm D\}$ (#49); hàng $r^*$, $\rho$ số thập phân, dòng mẫu A giữ phân số, việc của sinh viên là đoán dấu, ô "cụm" (#53); sửa (vòng 3, M5-P3, M5-P4): dòng mẫu thêm tỷ số của C (kiểm bằng `Fraction`: cả hai bằng $7/5$); cột xếp B, D | A | C | Y | P₁, P₂, hàng *so sánh* tăng dần, dấu đổi ở biên ô «cụm».

#### `lec04-s05-05` — Trên đồ thị bảy trang, $s>0$ tách đúng cụm

- **Chức năng:** đánh giá cải tiến: so ngưỡng $s>0$ với ngưỡng TrustRank trên hai trục; tính chất Mệnh đề 04.21 giải thích dấu âm của bốn trang tốt; hệ quả: $s>0$ chưa đủ để kết luận rác, nghi vấn khi $s$ gần 1.
- **Việc của sinh viên; sản phẩm:** đọc trên hình trang nào đổi phía khi chuyển từ trục TrustRank sang trục khối lượng rác.
- **Nguồn:** §5, Ví dụ 04.12 (kết quả), Mệnh đề 04.21 và chứng minh, Nhận xét 04.22; `lec-04-topic-18`.
- **Mặt trang:**
  - "Ngưỡng $s_i>0$ đánh dấu đúng Y, P₁, P₂."
  - "**Mệnh đề.** $s_i\le1$ và $\sum_ir^*_is_i=0$."
  - $$s_i=1-\frac{\rho_i}{r^*_i}\le1,\qquad \sum_ir^*_is_i=\sum_i\big(r^*_i-\rho_i\big)=\underbrace{\textstyle\sum_ir^*_i}_{1}-\underbrace{\textstyle\sum_i\rho_i}_{1}=0$$
  - "$s\ne0$ thì luôn có trang $s_i>0$, có thể là trang tốt; nghi vấn khi $s_i$ gần 1."
- **Hình:** `hai-truc-nguong-slide.svg` (mới, thay hình g7-khoi-luong-rac dùng lại của bản trước, bỏ chú giải 9 âm tiết; #79): hai trục số song song. Trục trên, nhãn "TrustRank", 0–0,25: P₁, P₂ 0,058; C 0,131; A 0,145; Y 0,146; B, D 0,231; vạch "ngưỡng 0,16", vùng "bị đánh dấu" phủ P₁, P₂, C, A, Y; trục trên cùng tỷ lệ và cùng vị trí ngưỡng với hình trục số TrustRank của trang lời giải TrustRank; A (0,145) và Y (0,146) dời ngang một chút, nhãn A trên trục, nhãn Y dưới trục, đường dẫn ngắn, nhãn "gần như bằng". Trục dưới, nhãn "khối lượng rác", chiều ngược: 1 ở bên trái, −1,5 ở bên phải (vòng 3, M5-P4): P₁, P₂ 0,62; Y 0,53; A, C −0,40; B, D −1,47; vạch "ngưỡng 0", vùng "bị đánh dấu" chỉ phủ Y, P₁, P₂, nằm bên trái như vùng của trục trên; mũi tên "càng nghi" chỉ sang trái trên cả hai trục; vùng bị đánh dấu trên hai trục tô cùng một kiểu gạch, thay ngoặc (#52). Mỗi trang một đoạn nối giữa hai trục: đoạn của P₁, P₂, A, C và B, D gần thẳng đứng, chỉ đoạn của Y xiên, rời A, C để vào vùng gạch cùng P₁, P₂; đoạn của A, C nét đậm, đi từ vùng gạch xuống vùng trắng, nhãn "hết bắt nhầm". Mọi nhãn ≤ 5 âm tiết; phân biệt bằng nét, không chỉ màu. Khẳng định của hình: dòng thứ nhất của trang (A, Y sát nhau trên trục trên, xa nhau trên trục dưới).
- **Ghi chú diễn giả (khoảng 130 âm tiết):** Chứng minh mệnh đề: $r^*_is_i=r^*_i-\rho_i$, và $r^*$, $\rho$ đều là phân phối, nên tổng bằng $1-1=0$. Trung bình của $s$ theo trọng số PageRank bằng 0, nên khi $s\ne0$ luôn có trang dương và trang âm; trên đồ thị bảy trang, bốn trang A, B, C, D âm. Trên đồ thị không có rác, trang tốt vẫn có $s>0$: ở Bài tập 04.4, A, C, D dương nhưng đều gần 0, nên không trang nào nghi vấn. Cân bằng đọc được trên hình cột: tổng khoảng hở ở cụm $0{,}164+2\cdot0{,}095\approx0{,}35$ bằng tổng phần vượt ở trang tốt $0{,}042+2\cdot0{,}137+0{,}037\approx0{,}35$. Hai phép lặp phải cùng $\beta$: với $T=V$, cùng $\beta$ cho $\rho=r^*$ và $s=0$, không trang nào bị nghi khi mọi trang được tin cậy. Trên đồ thị bốn trang với $T=V$, TrustRank với $\beta=4/5$ là $(9/28,19/84,19/84,19/84)$, còn phép lặp không dịch chuyển ($\beta=1$) cho $(1/3,2/9,2/9,2/9)$, nên $s_{\mathrm A}=\tfrac1{28}\ne0$. Nguồn: ghi chú bài giảng Bài 04, §5 (Ví dụ 04.12, Mệnh đề 04.21, Nhận xét 04.22); Leskovec, Rajaraman và Ullman 2020, §5.4.5.
- **NT30:** so sánh trên hai trục số (hình). **Số đếm:** 30 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** sửa (#79): hình hai trục; Mệnh đề 04.21 một dòng; ví dụ khác $\beta$ xuống ghi chú diễn giả; vòng 2: chứng minh $1-1=0$ bằng công thức hiển thị, hình tách nhãn A, Y, cùng tỷ lệ, tô vùng (#52); dòng đầu nói rõ ngưỡng 0 của ví dụ, vế "A, C không còn bị bắt nhầm" để cho nhãn hình "hết bắt nhầm" (#50); sửa (vòng 3, M5-P1, M5-P4): tiêu đề "Trên đồ thị bảy trang, $s>0$ tách đúng cụm"; dòng đầu bỏ vế đã ở tiêu đề; mệnh đề rút gọn, thêm dòng hệ quả "$s\ne0$ thì luôn có trang $s_i>0$, có thể là trang tốt; nghi vấn khi $s_i$ gần 1" (đúng vì $r^*_i>0$ và $\sum_ir^*_is_i=0$; viết "$s\ne0$" vì $T=V$ cho $s=0$); hai số 1 của chứng minh có ngoặc dưới; trục dưới đổi chiều, mũi tên "càng nghi".

#### `lec04-s05-06` — Tập tin cậy chứa trang có bình luận

- **Chức năng:** giả thiết không được bỏ (cách ly gần đúng) bằng một tình huống có số (Tình huống 04.3).
- **Việc của sinh viên; sản phẩm:** giải thích vì sao B, D bị nghi nhất khi $T=\{\mathrm C\}$.
- **Nguồn:** Tình huống 04.3; §4.2 (giả thiết cách ly gần đúng); `lec-04-topic-25`.
- **Mặt trang:**
  - "**Giả thiết:** cách ly gần đúng; $T=\{\mathrm C\}$ vi phạm."
  - "$\rho_{\mathrm Y}=0{,}284$, cao nhất; B, D bị nghi nhất."
  - "Trang có bình luận của người dùng không vào $T$."
- **Hình:** `t-c-vi-pham-slide.svg` (mới, đã có trong §5; sửa nhãn theo #80): đồ thị bảy trang; C viền đôi, nhãn "tập T"; cạnh C → Y đậm, nhãn "trỏ tới rác"; C thêm nhãn "có bình luận"; đường C → A → B và A → D tô đậm, nhãn "tin cậy qua A"; khung cụm nhãn "vẫn bắt, yếu"; dưới mỗi đỉnh nhãn "$s$ cũ / $s$ mới", $s$ cũ nhạt và nhỏ, $s$ mới đậm (vòng 3, M5 điểm nhỏ): A −0,40 / −0,20; B, D −1,47 / 0,41; C −0,40 / −1,73; Y 0,53 / 0,09; P₁, P₂ 0,62 / 0,26; khóa đọc ở góc "s cũ: T = {B, D}" và "s mới"; B, D viền đậm, nhãn "nghi nhất". Mọi nhãn ≤ 5 âm tiết. Khẳng định của hình: dòng thứ hai của trang.
- **Ghi chú diễn giả (khoảng 100 âm tiết):** Giả thiết cách ly gần đúng: trang tốt hiếm khi trỏ tới trang rác. C có nội dung tốt nhưng có ô bình luận chứa liên kết C → Y, nên chọn $T=\{\mathrm C\}$ vi phạm giả thiết. Mệnh đề về TrustRank của trang đích vẫn đúng vì C không thuộc cụm, nhưng $x_\rho=\tfrac45\cdot\tfrac12\cdot\tfrac{37}{145}=\tfrac{74}{725}$ lớn, nên Y có TrustRank $74/261\approx0{,}284$, trên cả C ($37/145$). B, D chỉ nhận tin cậy gián tiếp qua A, nên $s=39/95\approx0{,}41$, đứng đầu thứ tự nghi rác; rồi P₁, P₂ ($359/1395$), rồi Y ($7/81$). Cách sửa: loại khỏi $T$ trang có nội dung do người dùng đăng, như trang có liên kết gắn `ugc` theo chính sách của Google Search. Nguồn: ghi chú bài giảng Bài 04, Tình huống 04.3, §1.2; Leskovec, Rajaraman và Ullman 2020, §5.4.4.
- **NT30:** cấu trúc có nhãn số (hình). **Số đếm:** 27 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-25`. **Quyết định:** sửa (#80, #7): tên giả thiết và $\rho_{\mathrm Y}$ lên mặt trang (không ghi $\rho$ của trang khác); nhãn hình $s$ cũ / $s$ mới với $s$ cũ của B, D là $-1{,}47$; bỏ định danh `ugc` khỏi mặt trang; vòng 2: nhãn "trỏ tới rác", "có bình luận", "tin cậy qua A", "vẫn bắt, yếu" (#54); sửa (vòng 3, M5 điểm nhỏ): $s$ cũ nhạt, $s$ mới đậm; khóa đọc "s cũ: T = {B, D}".

#### `lec04-s05-07` — Bài tập: khối lượng rác với một trang tin cậy

- **Chức năng:** bước 10, chỉ đề; không dòng nguồn trên mặt trang (#6); ghi thẳng $r^*$ (#81).
- **Nguồn:** §5, Bài tập 04.4 (MMDS Bài 5.4.2(b), §5.4.6, tr.204); `lec-04-topic-18`.
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.4):** đồ thị bốn trang, tập tin cậy $\{\mathrm B\}$, $\beta=\tfrac45$."
  - "Tính khối lượng rác mỗi trang; chỉ ra trang nghi vấn."
  - "PageRank cùng $\beta$: $r^*=(\tfrac9{28},\tfrac{19}{84},\tfrac{19}{84},\tfrac{19}{84})$."
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 90 âm tiết):** Gợi ý: TrustRank của Bài tập 04.3 là $\rho=(66/245,263/735,116/735,158/735)$; tính $\rho_i/r^*_i$ cho từng trang. Lời giải: A $17/105\approx0{,}162$, B $-387/665\approx-0{,}582$, C $201/665\approx0{,}302$, D $33/665\approx0{,}050$; không trang nào nghi vấn. Ngưỡng 0 đánh dấu ba trang A, C, D, nhưng cả bốn giá trị gần 0 hơn gần 1, nên không trang nào nghi vấn; ngưỡng 0 chỉ là ngưỡng của ví dụ bảy trang. Kiểm lại: $\sum_ir^*_is_i=0$. B, trang tin cậy, có khối lượng rác âm; C lớn nhất vì B không trỏ tới C. Lỗi hay gặp: dùng $\beta=1$ cho PageRank, trong khi hai phép lặp phải cùng $\beta$. Nguồn: ghi chú bài giảng Bài 04, Bài tập 04.4; Leskovec, Rajaraman và Ullman 2020, Bài 5.4.2(b), §5.4.6, tr.204.
- **NT30:** —. **Số đếm:** 29 (đo; trần 60, trang chỉ đề). **Fragment:** không. **Mục tiêu:** 4. **note-topic-id:** `lec-04-topic-18`. **Quyết định:** sửa (#6, #81); vòng 2: thêm "đồ thị bốn trang" (#54), bỏ "như Bài tập 04.3" khỏi mặt trang (TrustRank của bài đó ở gợi ý) để giữ trung vị mạch; ghi chú diễn giả gỡ mâu thuẫn ngưỡng 0 với lời giải (#50); sửa (vòng 3, M5-P1): thêm "Trang nào nghi vấn?" (lời giải của ghi chú đã kết luận không trang nào nghi vấn).

### Mạch 6 — Xếp hạng theo hai vai trò: HITS (`#/6`, 12 trang, 24 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán hai vai trò: tính chất (ma trận kề cạnh đồ thị năm trang, phép lặp không chia, `s06-01`), định nghĩa và công thức trung tâm có phép kiểm điểm cố định (`s06-02`), ý tưởng so với Thuật toán 03.6 (`s06-03`), listing (`s06-04`), chạy tay ▶ hai trang, mỗi trang một hình hiện dần theo hàng bảng (`s06-05` vòng 1 với câu hỏi của mạch về $h_{\mathrm C}$, `s06-06` vòng 2 với đo thay đổi của hai vòng và lời giải), cài đặt (`s06-07`), tính đúng (`s06-08`), giới hạn (`s06-09`), chi phí và tốc độ có hình H3 (`s06-10`), bài tập (`s06-11`). Không có cải tiến trên deck. Ví dụ của mạch: Ví dụ 04.13 (hai trang vì bảng vết bảy hàng mỗi vòng; NT23 cho phép trang tiếp).

#### `lec04-s06-00` — Xếp hạng theo hai vai trò: HITS (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6."; `h2` "Xếp hạng theo hai vai trò: HITS"; `p.strand-lead` "Ba phương pháp trước cho mỗi trang một điểm; HITS cho mỗi trang hai: trung tâm và uy tín." (19 âm tiết; NT12: nêu đầu ra của mạch); `p.strand-keys` "ma trận kề · chuẩn hóa · hai lượt cộng · lặp lũy thừa · chi phí một vòng" (khóa viết bằng chữ, không KaTeX).
- **Ghi chú diễn giả (82 âm tiết ngoài công thức):** PageRank, PageRank theo chủ đề, TrustRank và khối lượng rác cho mỗi trang một điểm. Trang danh mục học phần cần hai điểm, và mỗi điểm tính từ điểm kia. HITS giữ khung lặp của Bài 03 (một lượt, đo thay đổi, dừng), thay một véc-tơ bằng hai và thay phép chia cho bậc ra bằng phép chia cho phần tử lớn nhất. Đầu ra là cặp $(a,h)$ và chi phí một vòng $8n+2\ell$. Nguồn: ghi chú bài giảng Bài 04, §6; Kleinberg 1999.
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề mạch, không đếm). **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-19`. **Quyết định:** sửa (dòng dẫn nêu hai vai trò, #82; vòng 3, TB-9: dòng dẫn nối với ba phương pháp một điểm).

#### `lec04-s06-01` — Ma trận kề và phép lặp không chia

- **Chức năng:** bước 4 (tính chất): ma trận $L$ đọc trên đồ thị; phép lặp hai lượt cộng không chia làm điểm tăng nhanh, nên cần chuẩn hóa (định nghĩa $N$ ở trang sau).
- **Việc của sinh viên; sản phẩm:** đọc hàng A, cột B của $L$ trên hình: hàng A ghi B, C, D; cột B ghi A, D.
- **Nguồn:** §6 (đoạn mở), §6.1, Định nghĩa 04.23 (phần ma trận kề), đoạn sau Định nghĩa 04.23; `lec-04-topic-20`.
- **Mặt trang:** hai cột, hình bên trái, ma trận bên phải.
  - "**Định nghĩa.** Ma trận kề (adjacency matrix): $L_{ij}=1$ khi $i\to j$, 0 khi không."
  - $$L=\begin{array}{c|ccccc}&\mathrm A&\mathbf B&\mathrm C&\mathrm D&\mathrm E\\\hline\mathbf A&0&\mathbf 1&\mathbf 1&\mathbf 1&0\\\mathrm B&1&0&0&1&0\\\mathrm C&0&0&0&0&1\\\mathrm D&0&\mathbf 1&1&0&0\\\mathrm E&0&0&0&0&0\end{array}$$ (hàng A và cột B in đậm, nền nhạt bằng lớp CSS của học phần, không dùng `term-a`…`term-d`)
  - "Lặp như vòng 1, không chia, điểm trung tâm tăng nhanh:"
  - $$h:\quad(6,3,1,4,0)\ \to\ (29,12,1,20,0)\ \to\ (139,53,1,98,0)$$
  - $$\frac{h_{\mathrm B}}{h_{\mathrm A}}:\ 0{,}50\to0{,}41\to0{,}38\to\cdots\to0{,}358,\qquad\frac{h_{\mathrm D}}{h_{\mathrm A}}:\ 0{,}67\to0{,}69\to0{,}71\to\cdots\to0{,}717$$
- **Hình:** `hinh-5-18-hang-cot-slide.svg` (mới, biến thể tĩnh của `hinh-5-18-slide.svg`, không fragment): đồ thị năm trang cùng bố cục trang ví dụ hai điểm; ba cạnh A → B, C, D viền đậm, nhãn "hàng A" ở gốc chùm cạnh gần A; hai cạnh A → B, D → B nét đôi, nhãn "cột B" sát đầu mũi tên vào B; cạnh A → B mang cả hai kiểu tô (viền đậm và nét đôi); E viền nét đứt, nhãn "không liên kết ra". Nhãn ≤ 5 âm tiết, đặt trên phần tử; tô bằng viền và nét, không dùng màu `term-*`; khớp phần in đậm trên ma trận.
- **Ghi chú diễn giả (117 âm tiết ngoài công thức):** hàng A của $L$ là $(0,1,1,1,0)$: A trỏ tới B, C, D. Cột B là $(1,0,0,1,0)$: A và D trỏ tới B. $L$ khác ma trận liên kết $M_0$ của Bài 03 ở hai chỗ: $M_0$ đặt nguồn ở cột, và chia cho bậc ra; $L$ đặt nguồn ở hàng, và A chuyển nguyên $h_{\mathrm A}$ tới mỗi trang nó trỏ tới. Dãy $h$ lặp ba lần vòng 1 của ví dụ hai điểm, xuất phát từ $h=\mathbf 1$: số lớn nhất tăng gần năm lần mỗi vòng. Dòng tỷ số cho thấy tỷ số giữa các trang dừng dần, nên chia cho một số dương sau mỗi lượt không làm mất thứ tự. Nguồn: ghi chú bài giảng Bài 04, §6, §6.1; Leskovec, Rajaraman và Ullman 2020, §5.5.2.
- **NT30:** cấu trúc (hình) và bảng (ma trận). **Số đếm:** 24 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-20`. **Quyết định:** sửa (#83: hình, dãy $h$ đủ véc-tơ, $N$ sang trang sau; vòng 2 #55: dòng tỷ số, tô «hàng A», «cột B» trên hình, "như vòng 1"; vòng 3, M6-s06-01: dòng tỷ số dẫn tới giới hạn 0,358 và 0,717 của $h^*$, vị trí hai nhãn hình).

#### `lec04-s06-02` — Điểm uy tín và điểm trung tâm

- **Chức năng:** bước 4, định nghĩa (Định nghĩa 04.23, phần chuẩn hóa và hai vai trò); công thức trung tâm của mạch (NT31); phép kiểm điểm cố định trên đồ thị năm trang làm dòng thế số.
- **Việc của sinh viên; sản phẩm:** kiểm thành phần A của $La^*$: $1+1+0{,}791=2{,}791$; chia cho 2,791 ra $h^*$; kiểm nửa còn lại: $L^{\mathsf T}h^*=(0{,}358;\,1{,}717;\,1{,}717;\,1{,}358;\,0)$, chia cho 1,717 ra $a^*$.
- **Nguồn:** §6.1, Định nghĩa 04.23 và đoạn sau; Bổ đề 04.27 (chứng minh, ý "chuẩn hóa bỏ qua hệ số dương"); Ví dụ 04.14 (số $a^*$, $h^*$); `lec-04-topic-20`.
- **Mặt trang:**
  - "**Định nghĩa.** HITS (hyperlink-induced topic search) tìm cặp $(a,h)$ không âm thỏa"
  - $$a=N\big(\underbrace{L^{\mathsf T}h}_{(1)}\big),\qquad h=\underbrace{N}_{(3)}\big(\underbrace{La}_{(2)}\big),\qquad N(z)=\frac{z}{\max_iz_i},\qquad N(cz)=\frac{cz}{c\max_iz_i}=N(z)\ \ (c>0)$$
  - `.formula-legend`: "(1) cộng $h$ trang nguồn · (2) cộng $a$ trang đích · (3) chia cho số lớn nhất"
  - $$\overbrace{a^*\approx(\underbrace{0{,}209}_{a^*_{\mathrm A}};\,1;\,1;\,0{,}791;\,0):\qquad La^*=(2{,}791;\,1;\,0;\,2;\,0)\ \xrightarrow{\ N\ }\ (\underbrace{1}_{h^*_{\mathrm A}};\,0{,}358;\,0;\,0{,}717;\,0)=h^*}^{(a^*,\,h^*)\,=\,\lim_{t\to\infty}(a^t,\,h^t)}$$
  - "**Trực quan.** Điểm này tính từ điểm kia, nên phải lặp."
- **Hình:** không.
- **Ghi chú diễn giả (113 âm tiết ngoài công thức):** thành phần $j$ của $L^{\mathsf T}h$ là tổng $h_i$ trên các trang $i$ trỏ tới $j$; thành phần $i$ của $La$ là tổng $a_j$ trên các trang $j$ mà $i$ trỏ tới: đúng hai tổng của trang danh mục. Sau $N$, phần tử lớn nhất bằng 1. $N(cz)=N(z)$ với mọi $c>0$, nên $N$ chỉ đổi thang đo, giữ tỷ số giữa các trang. Cặp $(a^*,h^*)$ là giới hạn của HITS trên đồ thị năm trang, tính ở trang giới hạn. Dòng kiểm: A trỏ tới B, C, D nên nhận $1+1+0{,}791$; D nhận $a_{\mathrm B}+a_{\mathrm C}=2$; chia cho 2,791 ra đúng $h^*$. A có điểm trung tâm 1 nhưng điểm uy tín chỉ 0,209. Nguồn: ghi chú bài giảng Bài 04, §6.1, Định nghĩa 04.23, Ví dụ 04.14; Leskovec, Rajaraman và Ullman 2020, §5.5.2.
- **NT30:** công thức có nhãn. **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-20`. **Quyết định:** sửa (#84: nhãn (3) cho $N$, phép kiểm điểm cố định thay dòng thế số cũ; "Trực quan." không mã trang; vòng 2 #56: nhãn $a^*_{\mathrm A}$, $h^*_{\mathrm A}$ bằng ký hiệu dưới 0,209 và 1; câu "Trực quan." mới đo 43/40 nên giữ câu cũ; vòng 3, M6-s06-02: nhãn "đích của phép lặp" viết bằng ký hiệu $\lim_{t\to\infty}(a^t,h^t)$, tính chất $N(cz)=N(z)$ thành công thức hiển thị, nửa kiểm $L^{\mathsf T}h^*$ vào việc của sinh viên; nhãn chữ "A: uy tín" không làm vì không đặt chữ Việt trong `\text{}`).

#### `lec04-s06-03` — Hai lượt cộng xen kẽ, chia cho phần tử lớn nhất

- **Chức năng:** bước 5 (ý tưởng; tiêu đề dạng câu 12 âm tiết), so với Thuật toán 03.6 "tương tự … nhưng khác ở ba chỗ".
- **Việc của sinh viên; sản phẩm:** nêu ba chỗ khác; chỉ trên hình chiều đi của mỗi lượt.
- **Nguồn:** §6.2, đoạn ý tưởng; `lec-04-topic-21`.
- **Mặt trang:**
  - bảng `| Thuật toán 03.6 | HITS`: "véc-tơ | một: $r$ | hai: $h$, $a$"; "qua cạnh $i\to j$ | $r_i/d_i$ | nguyên $h_i$ sang $a_j$, nguyên $a_j$ về $h_i$"; "sau mỗi lượt | giữ tổng bằng 1 | chia cho phần tử lớn nhất".
- **Hình:** `dong-gop-hits-slide.svg` (mới, từ `dong-gop-hits.svg`): hai cạnh $i\to j$ và $k\to j$ vào cùng đích $j$; mũi tên "$h_i$ → $a_j$" (lượt uy tín) và "$a_j$ mới → $h_i$" (lượt trung tâm) như hình cũ; thêm nút $k$ với mũi tên "$h_k$ → $a_j$"; nhãn "k, i cùng trỏ j" (5 âm tiết) ở đích $j$, cùng nghĩa với legend "(1) A, D cùng trỏ B, C" ở trang tính đúng; nhãn "$h_k$ tới $h_i$" dọc đường cong viền đậm từ $k$ qua $j$ về $i$. Nhãn ≤ 5 âm tiết, đặt trên phần tử; tô bằng viền đậm, không chỉ màu.
- **Ghi chú diễn giả (89 âm tiết ngoài công thức):** Thuật toán 03.6 lặp MỘT-VÒNG trên một véc-tơ và chia điểm theo bậc ra. HITS mỗi vòng chạy hai lượt trên cùng danh sách liên kết, theo hai chiều; lượt trung tâm dùng $a$ vừa tính, không dùng $a$ của vòng trước. Phép đo thay đổi lấy hiệu lớn nhất, khớp phép chuẩn hóa theo phần tử lớn nhất. Trong một vòng, điểm trung tâm của $k$ tới $h_i$ qua đích chung $j$: hai trang cùng trỏ tới một trang thì góp điểm cho nhau. Nguồn: ghi chú bài giảng Bài 04, §6.2, §6.4.
- **NT30:** so sánh (bảng) và quá trình (hình). **Số đếm:** 24 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-21`. **Quyết định:** sửa (vòng 2 #62: nút $k$ trên hình; vòng 3, M6-s06-03: ô PageRank "giữ tổng bằng 1", nhãn «k, i cùng trỏ j» và «$h_k$ tới $h_i$» thay «một vòng: k → j → i»).

#### `lec04-s06-04` — Thuật toán: HITS

- **Chức năng:** bước 6 (listing); thủ tục chính và bốn thủ tục con, hai cột; mỗi dòng `<pre>` ≤ 40 ký tự.
- **Việc của sinh viên; sản phẩm:** chỉ dòng dùng $a$ vừa tính.
- **Nguồn:** §6.2, Thuật toán 04.24; `lec-04-topic-21`.
- **Mặt trang:**
  - "**Đầu vào:** $G$ có ít nhất một liên kết; ngưỡng $\tau$; số vòng tối đa $K$."
  - "**Đầu ra:** $h$, $a$ và số vòng đã chạy."
  - hai cột `div.ex-grid2`:

```
HITS(G, τ, K)
  hᵢ ← 1 với mọi trang i ▷ khởi tạo
  với t = 0, 1, …, K − 1:
    ▷ lượt uy tín
    a ← CHUẨN-HÓA-MAX(LƯỢT-UY-TÍN(G, h))
    ▷ lượt trung tâm
    h′ ← CHUẨN-HÓA-MAX(
          LƯỢT-TRUNG-TÂM(G, a))
    ▷ đo thay đổi
    Δ ← ĐỘ-THAY-ĐỔI-MAX(h, h′)
    h ← h′
    nếu Δ ≤ τ: trả (h, a, t + 1) ▷ dừng
  trả (h, a, K)
```

```
LƯỢT-UY-TÍN(G, h)
  aⱼ ← 0 với mọi trang j
  với mỗi liên kết i → j:
    aⱼ ← aⱼ + hᵢ
  trả a
LƯỢT-TRUNG-TÂM(G, a)
  với mọi trang i:
    hᵢ ← tổng aⱼ trên các j mà i → j
  trả h
CHUẨN-HÓA-MAX(z)       ▷ chuẩn hóa
  μ ← maxᵢ zᵢ; trả z/μ
ĐỘ-THAY-ĐỔI-MAX(h, h′)
  trả maxᵢ |h′ᵢ − hᵢ|
```

- **Hình:** không (listing).
- **Ghi chú diễn giả (76 âm tiết ngoài công thức):** đọc theo nhãn: *khởi tạo* $h=\mathbf 1$; *lượt uy tín* đẩy $h_i$ qua mỗi liên kết sang đích; *lượt trung tâm* cộng $a$ của các trang được trỏ tới; *chuẩn hóa* chia cho phần tử lớn nhất; *đo thay đổi* lấy hiệu lớn nhất. Phép quyết định là dòng lượt trung tâm: nó dùng $a$ của chính vòng đó. Giả thiết có ít nhất một liên kết loại trường hợp $\mu=0$. Nguồn: ghi chú bài giảng Bài 04, §6.2, Thuật toán 04.24.
- **NT30:** listing. **Số đếm:** 25 (đo; trần 40); `<pre>` 13 và 13 dòng, dòng dài nhất 40 ký tự. **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-21`. **Quyết định:** sửa (#4: Đầu vào, Đầu ra mỗi nhãn một dòng; #85: "với mọi trang i" ở LƯỢT-TRUNG-TÂM, mỗi dòng ≤ 40 ký tự, nhãn bước dòng riêng).

#### `lec04-s06-05` — Ví dụ: chạy tay HITS trên đồ thị năm trang, vòng 1 ▶

- **Chức năng:** chạy tay ngay sau listing (`data-handrun="true"`); ví dụ của mạch (NT23), phần 1; câu hỏi của mạch 6 (NT33) đứng sẵn trên mặt trang, lời giải ở fragment cuối của trang vòng 2; hình vòng 1 hiện cùng từng hàng bảng.
- **Việc của sinh viên; sản phẩm:** chọn phương án; đếm trên hình liên kết vào của mỗi trang; tính hàng *lượt trung tâm* của A từ hàng $a^1$.
- **Nguồn:** §6.2, Ví dụ 04.13 (khởi tạo, vòng 1); `lec-04-topic-21`.
- **Mặt trang:** hình bên trái, bảng bên phải.
  - "**Câu hỏi:** $h_{\mathrm C}$ qua các vòng:"
  - danh sách: "(a) 0 từ vòng 1;" "(b) giảm dần về 0;" "(c) giữ nguyên."
  - bảng `| $\mathrm A$ | $\mathrm B$ | $\mathrm C$ | $\mathrm D$ | $\mathrm E$` (ô góc trống; tên trang viết bằng KaTeX như trong $h_{\mathrm A}$), hàng $h^0$ hiện sẵn, mỗi hàng sau một fragment: "$h^0$ | 1 | 1 | 1 | 1 | 1"; "*lượt uy tín* | 1 | 2 | 2 | 2 | 1"; "*chuẩn hóa* $\div2$, $a^1$ | 1/2 | 1 | 1 | 1 | 1/2"; "*lượt trung tâm* | 3 | 3/2 | 1/2 | 2 | 0"; "*chuẩn hóa* $\div3$, $h^1$ | 1 | 1/2 | 1/6 | 2/3 | 0".
- **Hình:** `nam-trang-hits-vong1-slide.svg` (mới): đồ thị năm trang cùng bố cục `hinh-5-18-slide.svg`, nhỏ hơn; lớp 0 hiện sẵn, mỗi lớp sau là một fragment hiện cùng hàng bảng, chỉ thêm, không ẩn:
  - lớp 0 (cùng hàng $h^0$): nhãn góc "khởi tạo: h = 1";
  - lớp 1 (cùng *lượt uy tín*): mỗi cạnh viền đậm; ô nhỏ bên phải mỗi đỉnh ghi số nhận được "1", "2", "2", "2", "1"; nhãn góc "nhận: số cạnh vào";
  - lớp 2 (cùng *chuẩn hóa*, $a^1$): nhãn góc "÷2";
  - lớp 3 (cùng *lượt trung tâm*): ba cạnh A → B, C, D nét đôi, nhãn "+1", "+1", "+1" gần đầu nguồn; ô trên A ghi "3"; cạnh C → E nét đôi, nhãn "+1/2"; ô trên C ghi "1/2";
  - lớp 4 (cùng *chuẩn hóa*, $h^1$): nhãn góc "÷3"; ô trên C ghi "h = 1/6", viền đậm (đặt cạnh ô "1/2", không đè); nhãn góc "h¹ = (6,3,1,4,0)/6".
  - mọi nhãn ≤ 5 âm tiết, đặt trên phần tử, không đè nhãn lớp trước; tô bằng viền đậm, nét đôi kèm nhãn chữ, không chỉ màu, không dùng `term-a`…`term-d`. Câu khẳng định của hình: bảng vết.
- **Ghi chú diễn giả (90 âm tiết ngoài công thức):** *khởi tạo* $h^0=\mathbf 1$. *Lượt uy tín* từ $h^0$ đếm liên kết vào. *Lượt trung tâm*: A trỏ tới B, C, D nên được $a^1_{\mathrm B}+a^1_{\mathrm C}+a^1_{\mathrm D}=1+1+1=3$; B được $\tfrac12+1=\tfrac32$ từ A, D; C chỉ trỏ tới E nên được $\tfrac12$; E không có liên kết ra nên được 0. Phép đo thay đổi của vòng này ở trang vòng 2, cạnh $\Delta_1$. Hiểu nhầm của câu hỏi: (a) coi C như nút cụt; (c) cho rằng trang có liên kết ra thì giữ nguyên điểm trung tâm. Nguồn: ghi chú bài giảng Bài 04, §6.2, Ví dụ 04.13.
- **NT30:** vết thực thi (bảng một hàng mỗi bước) và trạng thái trên đồ thị (hình). **Số đếm:** 29 (đo; trần 30). **Fragment:** 4 (bốn hàng tính, mỗi hàng cùng một lớp hình). **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-21`. **Quyết định:** sửa (#86 câu hỏi về C thay câu về E; #87 khởi tạo thành hàng đầu, dòng mẫu A xuống ghi chú diễn giả; #85 nhãn hàng trùng nhãn listing; vòng 2 #57: hình xếp lớp vòng 1, hàng *đo thay đổi* và $\tau$ sang trang vòng 2, nhãn *khởi tạo* lên hình; vòng 3, M6-s06-05: cạnh C → E ở lớp 3, phương án (c) "giữ nguyên" không lộ $h^1_{\mathrm C}$; TB-8: nhãn $h^1=(6,3,1,4,0)/6$ ở lớp 4).

#### `lec04-s06-06` — Ví dụ: chạy tay HITS trên đồ thị năm trang, vòng 2 ▶

- **Chức năng:** trang tiếp của ví dụ của mạch (NT23); cùng `data-handrun="true"`; *đo thay đổi* của hai vòng; lời giải câu hỏi của mạch ở fragment cuối; hình H2 hiện cùng từng hàng.
- **Việc của sinh viên; sản phẩm:** tính hàng *lượt uy tín* của B từ $h^1$; đọc kết quả hai vòng; giải thích vì sao $h_{\mathrm C}$ về 0.
- **Nguồn:** §6.2, Ví dụ 04.13 (vòng 2, kết quả, vòng thứ ba); §6.1 (dãy không chia); `lec-04-topic-21`.
- **Mặt trang:** hình bên trái, bảng bên phải.
  - bảng `| $\mathrm A$ | $\mathrm B$ | $\mathrm C$ | $\mathrm D$ | $\mathrm E$` (ô góc trống, như trang vòng 1); hàng $h^1$ hiện sẵn, mỗi hàng sau một fragment: "$h^1$, $\Delta_0=1$ ở E | 1 | 1/2 | 1/6 | 2/3 | 0"; "*lượt uy tín* | 1/2 | 5/3 | 5/3 | 3/2 | 1/6"; "*chuẩn hóa* $\div\tfrac53$, $a^2$ | 3/10 | 1 | 1 | 9/10 | 1/10"; "*lượt trung tâm* | 29/10 | 6/5 | 1/10 | 2 | 0"; "*chuẩn hóa* $\div\tfrac{29}{10}$, $h^2$ | 1 | 12/29 | 1/29 | 20/29 | 0".
  - fragment: "*đo thay đổi:*" $$\Delta_1=\max_i\lvert h^2_i-h^1_i\rvert=\tfrac{23}{174}\approx0{,}13\ (\mathrm C)>\tau=10^{-3}$$
  - fragment cuối: "**Lời giải:** (b); không chia, $h_{\mathrm C}$ luôn bằng 1, còn $h_{\mathrm A}$ tăng."
  - cùng fragment cuối: $$h^2=\tfrac1{29}(29,12,1,20,0),\qquad h^t_{\mathrm C}=\tfrac16,\ \tfrac1{29},\ \tfrac1{139}\ \longrightarrow\ 0$$
- **Hình:** `nam-trang-hits-slide.svg` (mới, H2): đồ thị năm trang cùng bố cục `hinh-5-18-slide.svg`, nhỏ hơn; mỗi lớp là một fragment hiện cùng hàng bảng, chỉ thêm, không ẩn:
  - lớp 0 (hiện sẵn, cùng hàng $h^1$): "h = 1", "h = 1/2", "h = 1/6", "h = 2/3", "h = 0" bên trái mỗi đỉnh;
  - lớp 1 (cùng *lượt uy tín*): hai cạnh A → B, D → B viền đậm, nhãn trên cạnh "+1" và "+2/3"; "5/3" trong ô nhỏ bên phải B, sát đầu hai mũi tên vào (không đặt dưới B, chỗ của nhãn lớp 2);
  - lớp 2 (cùng *chuẩn hóa*, $a^2$): nhãn dưới mỗi đỉnh "a = 3/10", "a = 1", "a = 1", "a = 9/10", "a = 1/10";
  - lớp 3 (cùng *lượt trung tâm*): ba cạnh A → B, C, D nét đôi, nhãn "+1", "+1", "+9/10"; nhãn trên A "29/10"; cạnh C → E nét đôi, nhãn "+1/10";
  - lớp 3b (cùng *chuẩn hóa*, $h^2$): ô trên C ghi "h = 1/29", viền đậm;
  - lớp 4 (cùng lời giải): khung nhãn "trung tâm nhất" quanh A, "uy tín nhất" quanh B, C; khung nhãn "chỉ tới E" cạnh C (không vẽ lại cạnh C → E).
  - mọi nhãn ≤ 5 âm tiết, đặt trên phần tử; tô bằng viền đậm, nét đôi, nét đứt kèm nhãn chữ, không chỉ màu, không dùng `term-a`…`term-d`. Câu khẳng định của hình: dòng lời giải.
- **Ghi chú diễn giả (116 âm tiết ngoài công thức):** *lượt uy tín* từ $h^1$: B nhận từ A và D $1+\tfrac23=\tfrac53$; E nhận từ C $\tfrac16$. *Lượt trung tâm*: A được $1+1+\tfrac9{10}=\tfrac{29}{10}$. *Đo thay đổi*: $\Delta_0=1$ ở E, vì $h_{\mathrm E}$ từ 1 xuống 0; $\Delta_1$ lớn nhất ở C, còn lớn hơn $\tau$, nên chạy tiếp. Lời giải: không chia thì điểm trung tâm của C luôn là 1, vì C chỉ trỏ tới E và E chỉ nhận điểm từ C; điểm của A tăng 6, 29, 139. Sau chuẩn hóa, $h_{\mathrm C}$ dương nhưng giảm về 0. Vòng 3: $h^3=(1,\tfrac{53}{139},\tfrac1{139},\tfrac{98}{139},0)$. A là trang trung tâm lớn nhất; B, C là hai trang uy tín lớn nhất, còn A chỉ có uy tín $\tfrac3{10}$. Nguồn: ghi chú bài giảng Bài 04, §6.1, §6.2, Ví dụ 04.13.
- **NT30:** vết thực thi (bảng) và trạng thái trên đồ thị (hình). **Số đếm:** 27 (đo; trần 30). **Fragment:** 6 (bốn hàng, dòng đo thay đổi, lời giải cùng lớp 4). **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-21`. **Quyết định:** sửa (#88: H2 hiện theo hàng; "B nhận từ A, D" thành nhãn cạnh; lời giải câu hỏi về C ở fragment cuối; kết quả hai vai trò thành khung nhãn trên hình; vòng 2 #58: $\Delta_0$, $\Delta_1$ đủ dạng max, «5/3» bên phải B, lớp «h = 1/29» trên C, "không chia"; vòng 3, M6-s06-06: hàng $h^1$ hiện sẵn mang $\Delta_0$ (đo thay đổi của vòng 1 đứng trước vòng 2, không thêm fragment), lớp 0 của hình, cạnh C → E ở lớp 3, nhãn "+1", "+2/3").

#### `lec04-s06-07` — Cài đặt HITS

- **Chức năng:** bước 7; ba điểm cần lưu ý, không mã.
- **Việc của sinh viên; sản phẩm:** nêu vì sao đẩy điểm không cần danh sách liên kết ngược, và vì sao HITS không cần bù nút cụt.
- **Nguồn:** §6.2 (đoạn sau Ví dụ 04.13, dòng 1226), §6.3, Nhận xét 04.25; `hits.py`; `lec-04-topic-22`.
- **Mặt trang:** danh sách ba ý:
  - "*Lượt uy tín* đẩy $h_i$ từ nguồn sang đích: không cần liên kết ngược."
  - "Chia cho tổng thay cho số lớn nhất: cùng thứ tự trang, vì $N(cz)=N(z)$ khi $c>0$."
  - "Nút cụt không cản phép lặp: E chỉ có $h_{\mathrm E}=0$."
- **Hình:** không.
- **Ghi chú diễn giả (140 âm tiết ngoài công thức):** hàm `luot_uy_tin` duyệt danh sách kề theo nguồn. Một hệ cho mỗi nút kéo điểm từ các nút trỏ tới nó cần thêm chỉ mục theo chiều ngược; thủ tục HITS của Neo4j cần chỉ mục này. Hàm `hits` của NetworkX chia cho tổng, Kleinberg chia cho căn tổng bình phương; hai cách khác phép chia cho số lớn nhất một hệ số dương. PageRank phải bù nút cụt vì tổng điểm phải giữ bằng 1; HITS chia cho phần tử lớn nhất sau mỗi lượt, nên E không làm mất điểm: E vẫn có điểm uy tín từ C, chỉ có điểm trung tâm 0. Kleinberg chạy HITS trên đồ thị con của truy vấn, khoảng 1000–5000 trang (Kleinberg 1999, §2–3). Nguồn: ghi chú bài giảng Bài 04, §6.2, §6.3, Nhận xét 04.25; Leskovec, Rajaraman và Ullman 2020, §5.5.2.
- **NT30:** —(danh sách). **Số đếm:** 40 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-22`. **Quyết định:** sửa (#89: lý do cho ý 2, tên NetworkX, Kleinberg xuống ghi chú diễn giả; tiêu đề "Cài đặt HITS", #8; vòng 2 #59: ý "không lập $LL^{\mathsf T}$" chuyển sang trang tính đúng, thay bằng ý nút cụt).

#### `lec04-s06-08` — Tính đúng: HITS

- **Chức năng:** bước 8 (bất biến; Mệnh đề 04.26, Bổ đề 04.27); trần 40 của công cụ; cho $LL^{\mathsf T}$ hiện trên mặt trang và nối bất biến với dãy không chia ở trang ma trận kề.
- **Việc của sinh viên; sản phẩm:** viết bước duy trì bằng tính chất $N(cz)=N(z)$; đọc $LL^{\mathsf T}\mathbf 1$ là tổng hàng; kiểm $(LL^{\mathsf T})^2\mathbf 1$ chia cho 29 ra $h^2$; nêu lý do của Mệnh đề: trang có liên kết ra luôn có $h>0$, nên trang có liên kết vào luôn có $a>0$.
- **Nguồn:** §6.4, Mệnh đề 04.26, Bổ đề 04.27, đoạn sau Bổ đề 04.27; Ví dụ 04.14 (ma trận $LL^{\mathsf T}$); câu tự kiểm tra 3 của §6; `lec-04-topic-23`.
- **Mặt trang:**
  - "**Mệnh đề.** Khi $\ell\ge1$, CHUẨN-HÓA-MAX chia cho số dương."
  - "**Bất biến:** $h^t=N\big((LL^{\mathsf T})^th^0\big)$, $t\ge0$."
  - danh sách ba ý:
    - "*khởi tạo:* $h^0=\mathbf 1$;"
    - "*duy trì:* $N(cz)=N(z)$ với $c>0$, nên" $$h^{t+1}=N\big(L\,N(L^{\mathsf T}h^t)\big)=N(LL^{\mathsf T}h^t)=N\big((LL^{\mathsf T})^{t+1}h^0\big)$$
    - "*kết thúc:* trả bước $t$ của lặp lũy thừa trên $LL^{\mathsf T}$."
  - $$LL^{\mathsf T}=\begin{pmatrix}3&1&0&\underbrace{2}_{(1)}&0\\1&2&0&0&0\\0&0&1&0&0\\2&0&0&2&0\\0&0&0&0&0\end{pmatrix},\qquad LL^{\mathsf T}\mathbf 1=(6,3,1,4,0),\qquad(LL^{\mathsf T})^2\mathbf 1=(29,12,1,20,0)\ \xrightarrow{\ N\ }\ h^2$$
  - `.formula-legend`: "(1) A, D cùng trỏ B, C"
- **Hình:** không.
- **Ghi chú diễn giả (119 âm tiết ngoài công thức):** Mệnh đề 04.26: có ít nhất một liên kết; quy nạp cho mọi trang có liên kết ra có $h_i>0$, nên trang có liên kết vào có tổng dương, và phần tử lớn nhất của mỗi véc-tơ sau chuẩn hóa bằng 1. Bước duy trì: $h^t$ là bội dương của $(LL^{\mathsf T})^th^0$, và $N$ bỏ qua hệ số dương. Phần tử $(i,k)$ của $LL^{\mathsf T}$ đếm số trang mà $i$ và $k$ cùng trỏ tới; $LL^{\mathsf T}\mathbf 1$ là tổng hàng, đúng dãy không chia đã thấy. Khi dừng sau $t$ vòng, thuật toán trả $N((LL^{\mathsf T})^t\mathbf 1)$. Thuật toán không lập $LL^{\mathsf T}$: ma trận này có thể dày hơn $L$ nhiều, còn hai lượt chỉ duyệt $\ell$ liên kết hai lần. Nguồn: ghi chú bài giảng Bài 04, §6.4, Mệnh đề 04.26, Bổ đề 04.27, Ví dụ 04.14.
- **NT30:** —(chứng minh ba phần). **Số đếm:** 40 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-23`. **Quyết định:** sửa (#90: chuỗi duy trì đủ trong công thức hiển thị, dòng kiểm, bước kết thúc; trần 40 theo công cụ, #2; vòng 2 #59: ma trận $LL^{\mathsf T}$ và tổng hàng hiển thị, nhãn (1) thành legend, *kết thúc* nêu "không lập $LL^{\mathsf T}$", bất biến từ $t\ge0$; vòng 3, TB-7: *kết thúc* là kết luận khi dừng, "không lập $LL^{\mathsf T}$" xuống ghi chú diễn giả).

#### `lec04-s06-09` — Giới hạn của HITS

- **Chức năng:** bước 8 (giới hạn; Định lý 04.28) với ý tưởng chứng minh bằng khai triển theo véc-tơ riêng, đường từ $LL^{\mathsf T}h=\nu h$ tới $\lambda_1$, $\lambda_2$ trên đồ thị năm trang (Ví dụ 04.14) và trường hợp biên (Ví dụ 04.15).
- **Việc của sinh viên; sản phẩm:** chỉ số hạng nào còn lại khi $t$ lớn; thế $h_{\mathrm B}$, $h_{\mathrm D}$ vào hàng A của $LL^{\mathsf T}$ để được $\nu^2-5\nu+1=0$; thấy nghiệm nhỏ 0,209 của phương trình này nhỏ hơn 2, nên $\lambda_2=2$.
- **Nguồn:** §6.4, Định lý 04.28 và chứng minh, Ví dụ 04.14, 04.15; `lec-04-topic-23`.
- **Mặt trang:**
  - "**Định lý.** Nếu trị riêng lớn nhất $\lambda_1$ của $LL^{\mathsf T}$ đơn, với véc-tơ riêng $\psi_1\ge0$, thì $h^t\to N(\psi_1)$."
  - $$\mathbf 1=\sum_i\underbrace{\gamma_i}_{(1)}\psi_i\ \Rightarrow\ \frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}=\underbrace{\gamma_1\psi_1}_{(2)}+\sum_{i\ge2}\gamma_i\underbrace{\Big(\frac{\lambda_i}{\lambda_1}\Big)^t}_{(3)}\psi_i,\qquad h^t=N\Big(\frac{(LL^{\mathsf T})^t\mathbf 1}{\lambda_1^t}\Big)\longrightarrow N(\psi_1)=h^*$$
  - `.formula-legend`: "(1) phần $\psi_i$ trong $\mathbf 1$ · (2) phần còn lại · (3) co về 0 khi $\lambda_i<\lambda_1$"
  - $$\begin{aligned}&LL^{\mathsf T}h=\nu h:\ \ h_{\mathrm C}=h_{\mathrm E}=0,\ h_{\mathrm B}=\tfrac{h_{\mathrm A}}{\nu-2},\ h_{\mathrm D}=\tfrac{2h_{\mathrm A}}{\nu-2}\ \Rightarrow\ \nu^2-5\nu+1=0,\ \ \lambda_1\approx4{,}791\approx\tfrac{139}{29}\\&\mathrm{tr}\,(LL^{\mathsf T})_{\mathrm{ABD}}=3+2+2=7=\underbrace{5}_{\nu^2-5\nu+1}+\lambda_2\ \Rightarrow\ \lambda_2=2\end{aligned}$$ (hai hàng căn trái, không vượt bề ngang 1280 px)
  - "**Trường hợp biên:** giới hạn tùy $h^0$."
  - $$\mathrm A\to\mathrm B,\ \mathrm C\to\mathrm D:\ \ \lambda_1=\lambda_2=1;\qquad h^0=(1,1,1,1)\mapsto(1,0,1,0),\qquad h^0=(1,1,\tfrac12,1)\mapsto(1,0,\tfrac12,0)$$
- **Hình:** không.
- **Ghi chú diễn giả (114 âm tiết ngoài công thức):** $LL^{\mathsf T}$ đối xứng, có cơ sở trực chuẩn gồm véc-tơ riêng $\psi_i$. Khai triển $\mathbf 1$ theo cơ sở này; nhân $t$ lần với $LL^{\mathsf T}$ rồi chia cho $\lambda_1^t$, mọi số hạng $i\ge2$ co về 0; $\gamma_1>0$ vì $\psi_1\ge0$ khác 0. Theo bất biến, $h^t$ là $N$ của vế trái, nên $h^t\to N(\psi_1)$; tương tự $a^t\to N(L^{\mathsf T}\psi_1)$. Đồ thị năm trang: với $\nu\notin\{0,1,2\}$, hàng C, E, B, D cho các quan hệ trên; thế vào hàng A được $\nu=3+5/(\nu-2)$. Các trị riêng là $\lambda_1\approx4{,}791$, 2, 1, $(5-\sqrt{21})/2$, 0; $\lambda_2=2$ ứng với véc-tơ riêng $(0,-2,0,1,0)$. $h^*$ là véc-tơ ở trang điểm uy tín; $h^3$ đã gần nó. Trường hợp biên: $LL^{\mathsf T}=\mathrm{diag}(1,0,1,0)$, hai véc-tơ khởi tạo cho hai giới hạn. Nguồn: ghi chú bài giảng Bài 04, §6.4, Định lý 04.28, Ví dụ 04.14, 04.15; Leskovec, Rajaraman và Ullman 2020, §5.5.2.
- **NT30:** công thức có nhãn (giới hạn). **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-23`. **Quyết định:** sửa (#91: bỏ "Nhắc lại", ý tưởng chứng minh có nhãn, thế số $\nu^2-5\nu+1=0$, trường hợp biên đủ số trong công thức hiển thị; tiêu đề không tiền tố, #8; vòng 2 #60: khai triển $\mathbf 1=\sum\gamma_i\psi_i$ có nhãn, đường tới $\nu^2-5\nu+1=0$, $\lambda_1$, $\lambda_2=2$ thay dòng $h^*$, bỏ vế $a^t$ khỏi định lý; vòng 3, M6-s06-09 và TB-5: mắt nối $h^t=N(\cdot)\to N(\psi_1)=h^*$, nguồn của $\lambda_2$ qua vết khối A, B, D, $139/29\approx\lambda_1$).

#### `lec04-s06-10` — Chi phí: HITS

- **Chức năng:** bước 8 (chi phí; Mệnh đề 04.29) và tốc độ: chi phí một vòng như nhau với mọi đồ thị, số vòng do $\lambda_2/\lambda_1$ quyết định (NT-DSFA-14 bước 8).
- **Việc của sinh viên; sản phẩm:** cộng bảng ra $8n+2\ell$; đọc trên hình hệ số giảm sai số mỗi vòng.
- **Nguồn:** §6.2 (bảng chi phí của Thuật toán 04.24), §6.4, Mệnh đề 04.29, đoạn sau Mệnh đề 04.29 (dòng 1395); `lec-04-topic-23`.
- **Mặt trang:** bảng bên trái, hình bên phải.
  - bảng `Bước | Phép toán ($n$ trang, $\ell$ liên kết)`: "LƯỢT-UY-TÍN | $n+\ell$"; "LƯỢT-TRUNG-TÂM | $n+\ell$"; "*chuẩn hóa*, hai lần | $4n$"; "*đo thay đổi* | $2n$"; "một vòng, mọi đồ thị | $8n+2\ell$"; "bộ nhớ | $24n$ byte".
  - $$K\,(8n+2\ell),\qquad\max_i\lvert h^{t+1}_i-h^*_i\rvert\approx\frac{\lambda_2}{\lambda_1}\max_i\lvert h^t_i-h^*_i\rvert=\frac{2}{4{,}791}\max_i\lvert h^t_i-h^*_i\rvert$$
  - "Tốt khi $\lambda_2\ll\lambda_1$, xấu khi $\lambda_2\approx\lambda_1$."
- **Hình:** `sai-so-hits-slide.svg` (mới, H3): biểu đồ cột, trục ngang "vòng" 1, 2, 3, trục dọc "sai số so với h*"; ba cột 0,167; 0,056; 0,023, số ghi trên đầu cột; mũi tên cong từ cột 2 sang cột 3 nhãn "×0,41"; nhãn cạnh mũi tên "≈ λ₂/λ₁"; trục ngang có khoảng ngắt "⋯" sau vòng 3 rồi vạch ở vòng 7, nhãn "τ = 10⁻³: vòng 7" (vạch dừng của thuật toán, không vẽ thành đường ngang trên trục sai số); góc trên phải "λ₂ gần λ₁: chậm"; góc dưới "Δ không cho cận". Nhãn ≤ 5 âm tiết, không chỉ dựa vào màu. `<desc>`: sai số lớn nhất của $h^t$ so với $h^*$ trên đồ thị năm trang sau ba vòng.
- **Ghi chú diễn giả (118 âm tiết ngoài công thức):** mô hình như Thuật toán 04.4, đếm cho một vòng: mỗi lượt gán $n$ lần và cộng $\ell$ lần; mỗi lần chuẩn hóa một phép so sánh và một phép chia cho mỗi trang; bộ nhớ là ba véc-tơ $h$, $a$, $h'$, mỗi phần tử 8 byte. Một vòng PageRank tốn $4n+\ell$, nên một vòng HITS gấp đôi. Chi phí một vòng như nhau với mọi đồ thị; số vòng thì khác. Khác Định lý 04.6, HITS không có hệ số co chọn trước, và $\Delta$ nhỏ không cho cận sai số. Trên đồ thị năm trang, $\lambda_2/\lambda_1=5-\sqrt{21}\approx0{,}417$; bản số thực dừng sau 7 vòng. Trường hợp xấu là $\lambda_2$ gần $\lambda_1$; khi $\lambda_1=\lambda_2$ giới hạn tùy $h^0$. Nguồn: ghi chú bài giảng Bài 04, §6.2, §6.4, Mệnh đề 04.29.
- **NT30:** bảng chi phí và biểu đồ (so sánh qua các vòng). **Số đếm:** 29 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-23`. **Quyết định:** sửa (#92: bỏ cột "Số lần" và dòng Mô hình; thêm H3; vòng 2 #61: hàng "một vòng, mọi đồ thị", tiêu đề cột định nghĩa $n$, $\ell$, nhãn «Δ không cho cận», «λ₂ gần λ₁: chậm», trục có khoảng ngắt; "gấp đôi PageRank" xuống ghi chú diễn giả vì đo 33/30; vòng 3, M6-s06-10 và TB-3.2 6(c): tổng $K(8n+2\ell)$ và hệ số sai số trong công thức hiển thị, tốt nhất / xấu nhất thành câu trên mặt trang, nhãn trục "sai số so với h*", "×0,41" khớp hai cột).

#### `lec04-s06-11` — Bài tập: HITS trên đồ thị bốn trang

- **Chức năng:** bước 10, chỉ đề; đề tách hai ý, không đổi yêu cầu.
- **Nguồn:** §6.4, Bài tập 04.5 (MMDS Bài 5.5.1, §5.5.3, tr.208); `lec-04-topic-23`.
- **Mặt trang:**
  - "**Câu hỏi:** trên đồ thị bốn trang (Bài tập 04.5):"
  - $$\mathrm A\to\mathrm B,\mathrm C,\mathrm D;\qquad\mathrm B\to\mathrm A,\mathrm D;\qquad\mathrm C\to\mathrm A;\qquad\mathrm D\to\mathrm B,\mathrm C$$
  - danh sách: "(a) chạy hai vòng HITS: $h^2$, $a^2$;" "(b) giải $LL^{\mathsf T}h=\nu h$: $\lambda_1$, $h^*$, $a^*$, bốn chữ số thập phân."
- **Hình:** không.
- **Ghi chú diễn giả (48 âm tiết ngoài công thức):** lời giải: (a) $a^1=(1,1,1,1)$, $h^1=(1,\tfrac23,\tfrac13,\tfrac23)$; $a^2=(\tfrac35,1,1,1)$, $h^2=(1,\tfrac8{15},\tfrac15,\tfrac23)$. (b) $h_{\mathrm C}=h_{\mathrm B}/(\nu-1)$, $h_{\mathrm D}=2h_{\mathrm A}/(\nu-2)$; thế vào hàng A được $\nu^3-8\nu^2+17\nu-8=0$, đổi dấu trên $[4,5]$; $\lambda_1\approx4{,}8136$, $h^*\approx(1;0{,}3919;0{,}1028;0{,}7108)$, $a^*\approx(0{,}2892;1;1;0{,}8136)$. Kiểm: $(LL^{\mathsf T})^2\mathbf 1=(30,16,6,20)$, chia cho 30 ra $h^2$. Lỗi hay gặp: dùng $a$ của vòng trước trong lượt trung tâm. Nguồn: ghi chú bài giảng Bài 04, §6.4, Bài tập 04.5; Leskovec, Rajaraman và Ullman 2020, Bài 5.5.1, §5.5.3, tr.208.
- **NT30:** —. **Số đếm:** 28 (đo; trần 60, trang chỉ đề). **Fragment:** không. **Mục tiêu:** 5. **note-topic-id:** `lec-04-topic-23`. **Quyết định:** sửa (#6: dòng nguồn sách xuống ghi chú diễn giả; đề tách hai ý theo LINE20; danh sách liên kết hiển thị).

### Mạch 7 — Tổng kết (`#/7`, 7 trang, 10 phút)

Khung NT15: trang tiêu đề, bảng kết quả, bảng thuật toán (P4), vấn đề trung tâm có hình bản đồ chương và lớp trả lời, bài tập tổng hợp có lời giải (câu hỏi ôn cuối chương 1 của ghi chú, mục tiêu 6; lý do ở §12), câu hỏi tự kiểm tra, tài liệu tham khảo gộp câu bài tập về nhà (như Bài 13). Không khái niệm mới. Chỉ `s07-04` dùng fragment và mang `data-handrun="true"` (NT-DSFA-16(c)): lời giải hiện theo hàng.

#### `lec04-s07-00` — Tổng kết (trang tiêu đề mạch, điểm vào mạch 7)

- **Mặt trang:** "7."; `h2` "Tổng kết"; `p.strand-lead` "Chọn phương pháp xếp hạng theo đầu ra cần có và nêu giả thiết không được bỏ." (17 âm tiết); `p.strand-keys` "bảng kết quả · bảng thuật toán · bản đồ chương · chọn phương pháp · tự kiểm tra".
- **Ghi chú diễn giả (khoảng 55 âm tiết):** năm thuật toán cho ba loại đầu ra: điểm theo chủ đề, điểm nghi rác, hai điểm trung tâm và uy tín. Phần tổng kết đặt chúng cạnh nhau trên hai bảng và một hình, rồi trả lời câu hỏi trung tâm kèm giả thiết của từng câu trả lời. Nguồn: ghi chú, Tóm tắt chương.
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề mạch, không đếm). **Mục tiêu:** 6. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa danh mục khóa theo bố cục mới (vòng 2 #5: "bản đồ chương").

#### `lec04-s07-01` — Bảng tổng kết

- **Chức năng:** NT15, bảng kết quả và giả thiết không được bỏ.
- **Nguồn:** Tóm tắt chương; Mệnh đề 04.14, 04.17, 04.21; `lec-04-topic-26`.
- **Mặt trang:** bảng `Kết quả | Giả thiết cần giữ | Công thức` năm hàng:
  - "$r^t$ hội tụ về $r^*_v$ | $v$ là phân phối, $0<\beta<1$ | $\lVert r^{t+1}-r^*_v\rVert_1\le\frac{\beta}{1-\beta}\Delta_t$"
  - "ghép véc-tơ | cùng $\beta$, bù nút cụt chia đều | $r^*_{\sum_qw_qv_q}=\sum_qw_qr^*_{v_q}$"
  - "cụm thao túng | cụm đơn giản, không nút cụt, $T$ ngoài cụm; $x$: từ ngoài, $m$: số trang hỗ trợ | $y=\frac{x}{1-\beta^2}+\frac{\beta}{1+\beta}\frac mn+\frac1{n(1+\beta)}$; $y_\rho=\frac{x_\rho}{1-\beta^2}$; Y: $0{,}310\to0{,}146$"
  - "khối lượng rác | $r^*$, $\rho$ là phân phối | $s_i=1-\rho_i/r^*_i$; $\sum_ir^*_is_i=0$: luôn có trang $s\le0$"
  - "giới hạn HITS | $\ell\ge1$, $\lambda_1$ đơn | $h^*=N(\psi_1)$, $\psi_1$ của $LL^{\mathsf T}$"
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 145 âm tiết):** ở hàng cụm thao túng, TrustRank bỏ hai số hạng đến từ dịch chuyển, có số hạng chứa $m$; trang ngoài tầm $T$ có điểm 0. Mỗi giả thiết ở cột giữa có một phản ví dụ trong bài. $v$ không là phân phối cho tổng 2 sau một vòng. Bù nút cụt theo $v$ cho A điểm $18/47$ thay cho $3/10$ của phép ghép. Bỏ liên kết C → A để C thành nút cụt thì phần bù đưa Y lên $988/8235$. $T=\{\mathrm C\}$ trỏ thẳng vào Y và đẩy B, D lên đầu thứ tự nghi rác. Đẳng thức $\sum_ir^*_is_i=0$ chỉ cần $r^*$ và $\rho$ là hai phân phối; để ngưỡng $s>0$ bắt đúng cụm còn cần tập tin cậy không trỏ vào cụm, như ô đáy của bản đồ chương. Khác $\beta$ cho $s_{\mathrm A}=1/28$ dù $T=V$. $\lambda_1$ không đơn cho giới hạn phụ thuộc véc-tơ khởi tạo; $a^*=N(L^{\mathsf T}\psi_1)$. Nguồn: ghi chú, Tóm tắt chương; Mệnh đề 04.14, 04.17, 04.21.
- **NT30:** bảng tổng kết. **Số đếm:** 54 (đo; trần 60). **Fragment:** không. **Mục tiêu:** 1–5. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa (#95; vòng 2 #2: giả thiết của hàng khối lượng rác, $\psi_1$ của $LL^{\mathsf T}$); sửa (vòng 3, M7 §4.3, TB-13): gộp hàng hệ số khuếch đại và TrustRank thành "cụm thao túng", thêm định nghĩa $s_i$, "bù nút cụt chia đều".

#### `lec04-s07-02` — Bảng tổng kết (tiếp)

- **Chức năng:** NT15, P4 (bài nhiều thuật toán): bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí, bộ nhớ`; chi phí cùng đơn vị "mỗi vòng" như bảng của ghi chú.
- **Nguồn:** bảng của Tóm tắt chương; Mệnh đề 04.7, 04.10, 04.29; chi phí của Thuật toán 04.16, 04.20; `lec-04-topic-26`.
- **Mặt trang:**
  - bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí mỗi vòng, bộ nhớ` năm hàng:
    - "PAGERANK-THEO-CHỦ-ĐỀ | $G$, $\beta$, $v$ | $r^*_v$, sai số $\le2\beta^t$ | $5n+\ell$; $16n$"
    - "TRẢ-LỜI-TRUY-VẤN | $k$ véc-tơ tính trước, $w$, $C$ | đúng $r^*_{\sum_qw_qv_q}$ trên $C$ | $c(2k-1)$ mỗi truy vấn; $8kn$"
    - "TRUSTRANK | $G$, $\beta$, $T$ | thêm trang hỗ trợ không tăng $y_\rho$ | $5n+\ell$, cộng $n$; $16n$"
    - "KHỐI-LƯỢNG-RÁC | $G$, $\beta$, $T$ | $\sum_ir^*_is_i=0$, $s_i\le1$ | $9n+2\ell$, cộng $2n$; $24n$"
    - "HITS | $G$, $\ell\ge1$ | $h^*=N(\psi_1)$ khi $\lambda_1$ đơn; không cận sai số từ $\Delta$ | $8n+2\ell$; $24n$"
  - dòng dưới bảng: "Tối đa $K$ vòng, dừng sớm khi thay đổi $\Delta\le\tau$; «cộng»: một lần; bộ nhớ tính bằng byte."
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 120 âm tiết):** mọi chi phí đếm phép toán trên số thực theo cùng một mô hình; bộ nhớ không kể danh sách kề, và PageRank theo chủ đề, TrustRank cần thêm $8n$ byte cho véc-tơ $v$. PageRank theo chủ đề và TrustRank có cùng $5n+\ell$ mỗi vòng; TrustRank thêm $n$ phép gán cho tập tin cậy. Khối lượng rác chạy hai phép lặp, $4n+\ell$ cộng $5n+\ell$ mỗi vòng, rồi $2n$ cho tập tin cậy và bước so sánh. TRẢ-LỜI-TRUY-VẤN cần pha tính trước $kK(5n+\ell)$ phép toán, chạy một lần cho mọi truy vấn, và $8kn$ byte cho $k$ véc-tơ. PageRank theo chủ đề có cận sai số $2\beta^t$ chọn trước; HITS không có hệ số co, nên $\Delta$ nhỏ không cho cận sai số. Nguồn: ghi chú, Tóm tắt chương, §2.4, §3.2, §5, §6.4.
- **NT30:** bảng so sánh. **Số đếm:** 60 (đo; trần 60). **Fragment:** không. **Mục tiêu:** 6. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa (#96; vòng 2 #3: "mỗi vòng" lên tiêu đề cột, dừng sớm, bảo đảm của TrustRank bằng lời); tiêu đề "Bảng tổng kết (tiếp)" để trang thuộc trần 60 của `CAP60_TITLE`; sửa (vòng 3, M7 §4.4): chú thích «cộng» và $\Delta$, bộ nhớ của $v$ xuống ghi chú diễn giả.

#### `lec04-s07-03` — Vấn đề trung tâm

- **Chức năng:** NT15; trả lời câu hỏi trung tâm bằng hình bản đồ chương (cùng nền với trang Nội dung) có thêm lý do cần mỗi bài toán, ý tưởng của mỗi phương pháp và giả thiết không được bỏ. Hình không chỉ ra phương pháp nào được chọn: phần đó là lời giải của bài tập tổng hợp ở trang kế.
- **Nguồn:** phần mở đầu, Tóm tắt chương; `lec-04-topic-26`.
- **Mặt trang:**
  - "**Câu hỏi:** ngoài một điểm PageRank chung, liên kết giữa các trang còn cho những điểm xếp hạng nào?"
  - hình bản đồ (dưới);
  - "Mỗi cột đúng khi giả thiết ở đáy cột còn giữ."
- **Hình:** `ban-do-chuong-tra-loi-slide.svg` (mới, dựng trên `ban-do-chuong-slide.svg` của trang Nội dung, từ `img/lec-04/note-cau-truc-chuong-04.svg`, bỏ số mục):
  - nền giữ nguyên: ô trên "PageRank chung"; ba cột bài toán "Theo chủ đề", "Liên kết rác", "Hai vai trò"; hàng thuật toán chính "PageRank theo chủ đề", "TrustRank", "HITS"; hàng cải tiến "Ghép véc-tơ", "Khối lượng rác"; mũi tên nét đứt "dùng lại"; nhãn hàng bên trái "bài toán", "thuật toán chính", "cải tiến", "giả thiết";
  - ô trên cùng thêm nhãn phụ "dịch chuyển đều";
  - nhãn "vì sao cần" trên ba mũi tên từ ô "PageRank chung" xuống ba ô bài toán: "sở thích khác nhau", "cụm thổi điểm", "dẫn đường, nội dung"; hình đọc thành câu "PageRank chung → sở thích khác nhau → Theo chủ đề";
  - nhãn ý tưởng in nghiêng trong mỗi ô thuật toán: "dịch chuyển về S", "dịch chuyển về T", "h, a tính lẫn nhau", "cộng k véc-tơ", "so ρ với r*";
  - ký hiệu cạnh ô, mỗi nhãn một phần tử `<text>` riêng: "S: trang chủ đề" cạnh "dịch chuyển về S"; "T: trang đã kiểm" cạnh "dịch chuyển về T"; "s = 1 − ρ/r*" dưới "so ρ với r*"; trong ô HITS "h: trung tâm", "a: uy tín", "N: chia cho max";
  - mũi tên gọi, nét liền (khác mũi tên nét đứt "dùng lại"): "Ghép véc-tơ" → "PageRank theo chủ đề", nhãn "tính trước k lần"; "Khối lượng rác" → "TrustRank", nhãn "gọi"; "Khối lượng rác" → ô "PageRank chung", vòng qua lề trái cột giữa, nhãn "gọi";
  - đáy mỗi cột một ô viền đậm: "cùng β, bù chia đều"; "T không trỏ vào cụm"; "λ₁ đơn"; vạch ngắn nối ô đáy cột trái với ô "Ghép véc-tơ", nhãn "ghép cần:";
  - không ô nào bị làm nhạt, không nhãn "chọn", không nhãn chi phí;
  - mọi nhãn ≤ 5 âm tiết; nhãn ý tưởng và nhãn "vì sao cần" là phần tử `<text>` riêng, không cùng x và không liền dòng với tên ô, để công cụ không gộp thành nhãn dài; phần tô: viền đậm và nhãn chữ, không dùng bốn màu `term-a` … `term-d`; câu khẳng định của hình là dòng cuối mặt trang.
- **Ghi chú diễn giả (khoảng 135 âm tiết):** câu hỏi ở đầu bài hỏi liên kết còn cho điểm xếp hạng nào. Khối lượng rác gọi PageRank chung và TrustRank, rồi so hai kết quả; ghép dùng $k$ véc-tơ PageRank theo chủ đề tính trước. Ba câu trả lời theo ba cột: đổi nơi dịch chuyển về một tập chủ đề, rồi ghép các véc-tơ tính trước; đổi nơi dịch chuyển về các trang đã kiểm, rồi so TrustRank với PageRank của chính trang; tách mỗi trang thành hai vai trò, điểm trung tâm và điểm uy tín tính lẫn nhau. Mỗi câu trả lời chỉ đúng khi giả thiết ở đáy cột còn giữ: ghép cần cùng $\beta$ và bù nút cụt chia đều; khối lượng rác cần tập tin cậy không trỏ vào cụm; giới hạn HITS cần $\lambda_1$ đơn. Nguồn: ghi chú, phần mở đầu, Tóm tắt chương.
- **NT30:** cấu trúc (hình thay bảng). **Số đếm:** 30 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 6. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa (vòng 2 #1): bỏ lớp "chọn" và nhãn chi phí khác đơn vị; thêm nhãn "vì sao cần" và nhãn ý tưởng; sửa (vòng 3, M7 §4.2, TB-13): câu hỏi chép đúng `s01-05`, mũi tên gọi, ký hiệu cạnh ô, nhãn "dịch chuyển đều", "bù chia đều", nối giả thiết với ô Ghép.

#### `lec04-s07-04` — Bài tập: chọn phương pháp theo đầu ra

- **Chức năng:** NT15, bài tập tổng hợp có lời giải; ví dụ của mạch 7. Đề là câu hỏi ôn cuối chương 1 của ghi chú, vì không bài nào của `exercises.md` kiểm mục tiêu 6 (lý do ở §12, đề xuất ở §13). Trang mang `data-handrun="true"`; lời giải hiện bằng ba fragment, mỗi fragment là ô phải của một hàng: phương pháp, đầu ra và số lý do lấy từ các mạch trước.
- **Việc của sinh viên; sản phẩm:** chọn phương pháp và đầu ra cho mỗi danh sách trên bản đồ chương của trang trước, rồi so với ô lời giải.
- **Nguồn:** Tóm tắt chương, câu hỏi ôn cuối chương 1 và lời giải; Tình huống 04.1; Ví dụ 04.2, 04.10, 04.12; `lec-04-topic-26`.
- **Mặt trang:**
  - "**Câu hỏi:** chọn phương pháp, đầu ra."
  - bảng `Danh sách | Lời giải:`; ô phải mỗi hàng một fragment:
    - "chủ đề «thể thao» | ghép, $g$: $31\,000\ll1{,}3\cdot10^{12}$ nếu tính lại"
    - "trang nghi rác | khối lượng rác, $s$: $\rho_{\mathrm Y}\approx\rho_{\mathrm A}$, $s_{\mathrm Y}=0{,}53$, $s_{\mathrm A}=-0{,}40$"
    - "trang tổng hợp cho truy vấn | HITS trên đồ thị con, $h$: trang trung tâm"
- **Hình:** không (bảng; trang trước mang bản đồ).
- **Ghi chú diễn giả (khoảng 155 âm tiết):** một cổng thông tin cần ba danh sách. Danh sách thứ nhất: trọng số $w$ dồn vào chủ đề thể thao, nên $g$ là véc-tơ tính trước của chủ đề đó. Ghép tốn $c(2k-1)=31\,000$ phép toán mỗi truy vấn với $c=1000$, $k=16$; tính lại $r^*_v$ khi người dùng đang chờ tốn khoảng $1{,}3\cdot10^{12}$. Danh sách thứ hai dành cho người kiểm: TrustRank của Y là $0{,}146$, ngang A với $0{,}145$, nên ngưỡng TrustRank bắt cả A; khối lượng rác tách theo dấu, Y $0{,}53$, A $-0{,}40$. Danh sách thứ ba: trang tổng hợp là trang trung tâm, nên xếp theo $h$ của HITS chạy trên đồ thị con của truy vấn, như Kleinberg đề xuất. Lỗi hay gặp: chọn PageRank theo chủ đề cho danh sách thứ ba. Nguồn: ghi chú, Tóm tắt chương, Tình huống 04.1.
- **NT30:** bảng. **Số đếm:** 39 (đo; trần 40). **Fragment:** 3 (ô phải của ba hàng). **Mục tiêu:** 6. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa (vòng 2 #1): lời giải mang số lý do; ba lớp "chọn" của bản đồ chuyển về đây; sửa (vòng 3, M7 §4.5): lý do của hàng (a), (c) trên ô lời giải. Fragment đặt trên ô `td`; `deck_lint` chỉ đòi `data-handrun` cho trang có fragment, nên chấp nhận (§2 cần ghi ngoại lệ so với `<tr class="fragment">`).

#### `lec04-s07-05` — Câu hỏi tự kiểm tra

- **Chức năng:** NT15; câu hỏi của mạch 7 (NT33). Ba câu buộc nối hai kết quả hay vận dụng sang tình huống mới; lời giải ở ghi chú diễn giả.
- **Nguồn:** câu hỏi ôn cuối chương 2; câu hỏi tự kiểm tra 3 của §5; Tình huống 04.2; `lec-04-topic-26`, `-25`.
- **Mặt trang:**
  - "**Câu hỏi:** nêu căn cứ."
  - danh sách đánh số:
    1. "Y với $S=\{\mathrm B,\mathrm D\}$: PageRank theo chủ đề trùng kết quả nào?"
    2. "$T=\{\mathrm B\}$: ngưỡng $s>0$, ngưỡng TrustRank còn tách cụm không?"
    3. "Hai tập tin cậy trên Web: tính PageRank một lần tiết kiệm bao nhiêu?"
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 145 âm tiết):** 1. Với $T=S=\{\mathrm B,\mathrm D\}$, PageRank theo chủ đề chính là TrustRank, nên Y được $38/261\approx0{,}146$ của ví dụ chạy tay TrustRank. 2. Với $T=\{\mathrm B\}$, khối lượng rác của Y là $0{,}59$, của P₁, P₂ là $0{,}67$, mọi trang khác âm: ngưỡng $s>0$ vẫn bắt đúng ba trang của cụm. TrustRank của Y là $8/63\approx0{,}127$, vẫn trên C với $4/35\approx0{,}114$: ngưỡng TrustRank bắt Y thì bắt cả C. 3. Với $n=10^9$, $\ell=10^{10}$, $K=86$, mỗi lần gọi KHỐI-LƯỢNG-RÁC tốn $86(4n+\ell)+86(5n+\ell)+2n\approx2{,}50\cdot10^{12}$ phép toán, hai lần $\approx4{,}99\cdot10^{12}$. PageRank không phụ thuộc $T$; tính một lần thì còn $1{,}204\cdot10^{12}+2(1{,}29\cdot10^{12}+2\cdot10^9)\approx3{,}79\cdot10^{12}$, tiết kiệm khoảng $1{,}2\cdot10^{12}$: phép so là với gọi KHỐI-LƯỢNG-RÁC hai lần, và phần tiết kiệm bằng một phép lặp PageRank $K(4n+\ell)\approx1{,}2\cdot10^{12}$. Nguồn: ghi chú, Tóm tắt chương, §5 (câu hỏi tự kiểm tra 3), Tình huống 04.2.
- **NT30:** —. **Số đếm:** 39 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 1, 4, 6. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa (#100; vòng 2 #4: câu 3 về hai tập tin cậy, số kiểm với ghi chú §5); sửa (vòng 3, M7 §4.6): ghi chú diễn giả nêu rõ phép so.

#### `lec04-s07-06` — Tài liệu tham khảo

- **Chức năng:** NT15, trang cuối của phần bài giảng; câu bài tập về nhà gộp vào trang tài liệu như Bài 13 (ngân sách 72 trang). Đủ nguồn cho mọi hệ thống trong bảng ứng dụng của mạch 1 (NT-DSFA-14 bước 3) và ghi công MMDS (NT-DSFA-6).
- **Nguồn:** Hướng dẫn đọc thêm và tài liệu tham khảo của ghi chú; `exercises.md`.
- **Mặt trang:**
  - danh sách tài liệu:
    - "Leskovec, Rajaraman, Ullman (2020), *Mining of Massive Datasets*, §5.3–5.5, mmds.org."
    - "Gyöngyi và cộng sự (2004), *Combating Web Spam*; (2006), *Link Spam Detection*."
    - "Kleinberg (1999), *Authoritative Sources*."
    - "Gupta và cộng sự (2013), *WTF*."
    - "Eksombatchai và cộng sự (2018), *Pixie*."
    - "Tài liệu hệ thống: NetworkX, Google Search Central."
  - "Bài tập 04.1–04.5 trong ghi chú; 04.6–04.11 trong tệp bài tập (04.6–04.9 trên lớp)." («ghi chú» là liên kết `material-viewer.html?doc=materials/lec-04/lecture-note.md&deck=lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html`; «tệp bài tập» là liên kết tới `materials/lec-04/exercises.md` qua trình xem; không nhãn đậm.)
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 145 âm tiết):** bài tập theo mục: 04.1 PageRank theo chủ đề, 04.2 ghép véc-tơ, 04.3 TrustRank, 04.4 khối lượng rác, 04.5 HITS; 04.6–04.9 làm trên lớp; 04.10 viết lượt trung tâm và chạy HITS, 04.11 khối lượng rác bằng gói mã, chạy bằng Python 3.10 trở lên. Tên đầy đủ: Gyöngyi, Garcia-Molina, Pedersen (2004), *Combating Web Spam with TrustRank*; Gyöngyi, Berkhin, Garcia-Molina, Pedersen (2006), *Link Spam Detection Based on Mass Estimation*; Kleinberg (1999), *Authoritative Sources in a Hyperlinked Environment*, J. ACM; Gupta và cộng sự (2013), *WTF: The Who to Follow Service at Twitter*; Eksombatchai và cộng sự (2018), Pixie của Pinterest. Tài liệu hệ thống: NetworkX `pagerank`, `hits`; chính sách liên kết rác của Google Search. Blum, Hopcroft, Kannan, Neo4j ở danh mục của ghi chú. Nguồn: ghi chú, Hướng dẫn đọc thêm và tài liệu tham khảo.
- **NT30:** tài liệu. **Số đếm:** 60 (đo; trần 60). **Fragment:** không. **Mục tiêu:** —. **note-topic-id:** `lec-04-topic-26`. **Quyết định:** sửa (#101): tiêu đề "Tài liệu tham khảo"; thêm Gupta 2013, Eksombatchai 2018, tài liệu hệ thống; bỏ dòng "Bài tiếp"; bảng bài tập theo mục xuống ghi chú diễn giả.

### Mạch 8 — Bài tập trên lớp (`#/8`, 12 trang, 60 phút)

Recitation sau Tổng kết (NT-DSFA-10), Bài tập 04.6–04.9 của `exercises.md` (commit a5b51ce), thứ tự theo mức: 04.6 nhận biết, 04.7 và 04.8 tính toán, 04.9 vận dụng. Mỗi bài một trang đề có "Câu hỏi (Bài tập 04.k):" và dòng nguồn sách (NT-DSFA-8), rồi một đến hai trang lời giải. Trang đề chỉ ghi điều kiện mà hình không mang; các câu (a), (b), (c) là ba mục danh sách. Ghi chú diễn giả chỉ có gợi ý, lời giải, lỗi hay gặp và nguồn sách (NT-DSFA-12). Không fragment. Đề dịch từ MMDS, không đổi nhiệm vụ toán; các biến thể (a), (b), (c) của MMDS 5.4.1 xếp lại theo độ khó (04.6 = (a), 04.7 = (c), 04.8 = (b)), như `exercises.md`.

#### `lec04-s08-00` — Bài tập trên lớp (trang tiêu đề mạch, điểm vào mạch 8)

- **Mặt trang:** "8."; `h2` "Bài tập trên lớp"; `p.strand-lead` "Cách trang hỗ trợ trỏ ra đổi hệ số khuếch đại ra sao, và HITS dồn điểm về đâu?" (19 âm tiết); `p.strand-keys` "chỉ khuyên · khuyên và về đích · không liên kết ra · chuỗi có khuyên".
- **Ghi chú diễn giả (khoảng 60 âm tiết):** ba bài đầu đổi cách trang hỗ trợ trỏ đi và so hệ số của $x$ với $1/(1-\beta^2)$ của Hệ quả 04.13; bài cuối kiểm Định lý 04.28 trên chuỗi có khuyên, một đồ thị có $LL^{\mathsf T}$ chéo. Mỗi bài có một trang đề, rồi một hay hai trang lời giải; lời giải khớp tệp bài tập. Nguồn: MMDS Bài 5.4.1, 5.5.2.
- **NT30:** —. **Số đếm:** 0 (trang tiêu đề mạch, không đếm). **Mục tiêu:** 3, 5. **note-topic-id:** — (`exercises.md`). **Quyết định:** sửa (vòng 3, M8 §4.3): `strand-lead` thành câu hỏi của mạch; khóa "không liên kết ra" như tiêu đề `s08-06`.

#### `lec04-s08-01` — Bài tập: trang hỗ trợ chỉ trỏ tới chính nó

- **Chức năng:** đề Bài tập 04.6 (MMDS Bài 5.4.1(a), §5.4.6, tr.203–204).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.6):** cụm như hình, đồ thị không nút cụt, $b=(1-\beta)/n$."
  - "Trang hỗ trợ chỉ trỏ tới chính nó."
  - danh sách:
    - "(a) Viết hai phương trình điểm cố định."
    - "(b) Giải ra $y$, $p$ theo $x,m,n,\beta$."
    - "(c) So hệ số của $x$ với hệ số khuếch đại $1/(1-\beta^2)$, $\beta=0{,}85$."
  - "**Nguồn:** MMDS, Bài 5.4.1(a), tr.203–204."
- **Hình:** `ho-tro-tu-khuyen-slide.svg`: mũi tên nhãn "x từ ngoài" vào ô "trang đích y"; trang đích trỏ tới các ô "trang hỗ trợ p" (nhãn "m trang"); mỗi trang hỗ trợ có khuyên; không nhãn (a), không số hình sách. Nhãn nút $y$, $p$ thay dòng ký hiệu: $y$, $p$ là PageRank của trang đích và của một trang hỗ trợ.
- **Ghi chú diễn giả (khoảng 70 âm tiết):** gợi ý: liệt kê các trang trỏ tới mỗi trang và bậc ra của chúng, như chứng minh Mệnh đề 04.12. Mỗi trang hỗ trợ chỉ nhận liên kết từ trang đích và từ chính nó; $x$ là tổng $\beta r^*_j/d_j$ trên các trang ngoài cụm trỏ tới trang đích. Nguồn: MMDS Bài 5.4.1(a); Bài tập 04.6.
- **NT30:** cấu trúc (hình mang cấu trúc cụm và mũi tên $x$). **Số đếm:** 55 (đo; trần 60, đề recitation). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa (#103; vòng 2 #7: $y$, $p$ thành nhãn nút, (c) có $\beta=0{,}85$).

#### `lec04-s08-02` — Bài tập: trang hỗ trợ chỉ trỏ tới chính nó, lời giải

- **Chức năng:** lời giải 04.6.
- **Mặt trang:**
  - "**Lời giải:** (a)"
  - $$p=\frac{\beta y}{m}+\beta p+b,\qquad y=x+b$$
  - "(b)" $$p=\frac{\beta(x+b)/m+b}{1-\beta}$$
  - "(c) Hệ số của $x$ là 1; dạng đơn giản: $\tfrac{400}{111}\approx3{,}60$."
  - "**Trực quan.** Trang hỗ trợ không trả gì về trang đích."
- **Hình:** `ho-tro-tu-khuyen-loi-giai-slide.svg` (mới, từ hình đề `ho-tro-tu-khuyen-slide.svg`): cùng bố cục; nhãn cạnh đích → hỗ trợ "βy/m", nhãn khuyên "βp", mũi tên dịch chuyển "b" vào trang đích và vào mỗi trang hỗ trợ; một mũi tên mờ, gạch chéo, từ trang hỗ trợ về trang đích, nhãn "không quay về". Mỗi số hạng của hai phương trình có một cạnh mang đúng ký hiệu đó.
- **Ghi chú diễn giả (khoảng 175 âm tiết):** (a): trang hỗ trợ nhận $\beta y/m$ từ trang đích và $\beta p$ từ khuyên; trang đích chỉ nhận $x$ và phần dịch chuyển $b$. (c): $\tfrac{400}{111}$ là hệ số khuếch đại $1/(1-\beta^2)$ của cụm dạng đơn giản khi $\beta=0{,}85$. $y$ không chứa $m$, nên thêm trang hỗ trợ không tăng điểm trang đích. Mỗi trang hỗ trợ là một bẫy liên kết, nên $p$ có mẫu số $1-\beta$. Kiểm trên đồ thị bảy trang, thay P₁ → Y, P₂ → Y bằng hai khuyên: $x=38/1015$, $y=\tfrac{38}{1015}+\tfrac{29}{1015}=\tfrac{67}{1015}$, $p=\tfrac{279}{1015}$; tổng $\tfrac{390}{1015}+\tfrac{67+558}{1015}=1$. Cụm dạng đơn giản cho Y $9/29$. Lỗi hay gặp: cho trang hỗ trợ bậc ra 2. Nguồn: MMDS Bài 5.4.1(a); Bài tập 04.6.
- **NT30:** công thức và hình (nhãn cạnh). **Số đếm:** 26 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa (#104; vòng 2 #8: hình lời giải có nhãn cạnh; dòng Trực quan lấy ý của lời giải 04.7 trong `exercises.md`); sửa (vòng 3, M8 §4.4): mũi tên "b" vào cả trang đích.

#### `lec04-s08-03` — Bài tập: trang hỗ trợ trỏ tới chính nó và trang đích

- **Chức năng:** đề Bài tập 04.7 (MMDS Bài 5.4.1(c), §5.4.6, tr.203–204).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.7):** cụm như hình; ký hiệu như trước."
  - "**Nhắc lại (dạng đơn giản):**" $$y=\underbrace{\frac{x}{1-\beta^2}}_{(1)}+\underbrace{\frac{\beta}{1+\beta}\cdot\frac mn}_{(2)}+\underbrace{\frac1{n(1+\beta)}}_{(3)}$$
  - `.formula-legend` "(1) từ ngoài · (2) vào hỗ trợ · (3) vào đích"
  - danh sách:
    - "(a) Viết hai phương trình điểm cố định."
    - "(b) Viết $y$ theo dạng trên."
    - "(c) $\beta=0{,}85$: so hai hệ số với dạng đơn giản, Bài tập 04.6."
  - "**Nguồn:** MMDS, Bài 5.4.1(c), tr.203–204."
- **Hình:** `ho-tro-khuyen-va-dich-slide.svg`: như hình trước, thêm liên kết từ mỗi trang hỗ trợ về trang đích, nhãn "về đích"; không nhãn (c).
- **Ghi chú diễn giả (khoảng 95 âm tiết):** công thức nhắc lại là Hệ quả 04.13, cụm dạng đơn giản; ba số hạng: đóng góp từ ngoài nhân hệ số khuếch đại, phần dịch chuyển vào trang hỗ trợ rồi chuyển về đích, phần dịch chuyển vào chính trang đích. Đề đầy đủ: như Bài tập 04.6, nhưng mỗi trang hỗ trợ trỏ tới đúng hai trang, chính nó và trang đích, và chỉ nhận liên kết từ trang đích và từ chính nó. Gợi ý: mỗi trang hỗ trợ có bậc ra 2, nên mỗi liên kết ra mang $\beta p/2$; giải $p$ theo $y$ trước. Nguồn: MMDS Bài 5.4.1(c); Bài tập 04.7.
- **NT30:** cấu trúc (hình). **Số đếm:** 59 (đo; trần 60, đề recitation). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa (#103; vòng 2 #9: "Nhắc lại:" Hệ quả 04.13 có ba nhãn số hạng; rút "đồ thị và"). Nhãn số hạng dùng `\underbrace{…}_{(k)}` và dòng `.formula-legend`, không chữ Việt trong `\text{}`.

#### `lec04-s08-04` — Bài tập: trỏ tới chính nó và trang đích, lời giải (a), (b)

- **Chức năng:** lời giải 04.7(a)(b).
- **Mặt trang:**
  - "**Lời giải:** (a)" $$p=\frac{\beta y}m+\frac{\beta p}2+b,\qquad y=x+\frac{\beta mp}2+b$$
  - "(b) Phương trình đầu cho:" $$\frac{\beta mp}{2}=\frac{\beta^2}{2-\beta}\,y+\frac{\beta mb}{2-\beta}$$
  - "Thế vào, dùng $2-\beta-\beta^2=(1-\beta)(2+\beta)$:" $$y=\underbrace{\frac{2-\beta}{(1-\beta)(2+\beta)}\,x}_{(1)}+\underbrace{\frac{\beta}{2+\beta}\cdot\frac mn}_{(2)}+\underbrace{\frac{2-\beta}{n(2+\beta)}}_{(3)}$$
  - "**Trực quan.** Mỗi trang hỗ trợ trả về đích một nửa, nửa kia theo khuyên."
- **Hình:** `ho-tro-khuyen-va-dich-loi-giai-slide.svg` (mới, từ hình đề `ho-tro-khuyen-va-dich-slide.svg`): nhãn cạnh đích → hỗ trợ "βy/m", khuyên "βp/2", cạnh hỗ trợ → đích "βp/2", mũi tên dịch chuyển "b" vào trang đích và vào mỗi trang hỗ trợ; mũi tên "x từ ngoài". Mỗi số hạng của hai phương trình (a) có một cạnh mang đúng ký hiệu đó.
- **Ghi chú diễn giả (khoảng 90 âm tiết):** bước trung gian: $(2-\beta)y=(2-\beta)(x+b)+\beta^2y+\beta mb$, nên $y=\frac{(2-\beta)(x+b)+\beta mb}{(1-\beta)(2+\beta)}$. Ba số hạng ứng với ba nguồn điểm như Hệ quả 04.13: đóng góp từ ngoài được nhân lên, dịch chuyển vào $m$ trang hỗ trợ, dịch chuyển vào chính trang đích. Lỗi hay gặp: quên $\beta p/2$ trong phương trình của chính trang hỗ trợ. Nguồn: MMDS Bài 5.4.1(c); Bài tập 04.7.
- **NT30:** công thức và hình (nhãn cạnh). **Số đếm:** 27 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa tiêu đề (#8: 13 âm tiết ≤ 15); vòng 2 #8: hình lời giải có nhãn cạnh; sửa (vòng 3, M8 §4.3–§4.4): (b) tách hệ số của $y$ thành công thức hiển thị, ba nhãn $(1)$–$(3)$ như trang đề, dòng Trực quan theo lời giải 04.7 của `exercises.md`, mũi tên "b" vào cả trang đích.

#### `lec04-s08-05` — Bài tập: trỏ tới chính nó và trang đích, lời giải (c)

- **Chức năng:** lời giải 04.7(c), bảng so ba cụm.
- **Mặt trang:**
  - "**Lời giải:** (c) $\beta=0{,}85$, tức $\tfrac{17}{20}$:"
  - bảng `Cụm | Hệ số của $x$ | Hệ số của $m/n$`: "dạng đơn giản | $400/111\approx3{,}60$ | $17/37\approx0{,}46$"; "khuyên và về đích | $460/171\approx2{,}69$ | $17/57\approx0{,}30$"; "chỉ khuyên | 1 | 0".
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 140 âm tiết):** mỗi trang hỗ trợ trả về trang đích $\beta p/2$ thay cho $\beta p$, nên cụm vẫn khuếch đại $x$, nhưng ít hơn cụm dạng đơn giản. $\beta=0{,}85$; Hệ quả 04.13 cho hai hệ số $1/(1-\beta^2)$ và $\beta/(1+\beta)$, câu (b) cho $\tfrac{2-\beta}{(1-\beta)(2+\beta)}$ và $\beta/(2+\beta)$. Kiểm với $\beta=\tfrac45$ trên đồ thị bảy trang (P₁ trỏ tới P₁, Y; P₂ trỏ tới P₂, Y): ba hệ số $\tfrac{15}7$, $\tfrac27$, $\tfrac37$; $y=\tfrac{15}7\cdot\tfrac{38}{1015}+\tfrac27\cdot\tfrac27+\tfrac37\cdot\tfrac17=\tfrac{317}{1421}\approx0{,}223$; $p=\tfrac{279}{1421}$; tổng $\tfrac{546+875}{1421}=1$. Bài tập 04.6 là trường hợp trang hỗ trợ không trả gì về trang đích. Nguồn: MMDS Bài 5.4.1(c); Bài tập 04.7.
- **NT30:** bảng so sánh. **Số đếm:** 22 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa (#104; vòng 2 #10: ghi $\beta=0{,}85$ cạnh $\tfrac{17}{20}$, hai công thức riêng để tránh INLINEREL).

#### `lec04-s08-06` — Bài tập: trang hỗ trợ không có liên kết ra

- **Chức năng:** đề Bài tập 04.8 (MMDS Bài 5.4.1(b), §5.4.6, tr.203–204).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.8):** cụm như hình, $m<n$; ký hiệu như Bài tập 04.6."
  - "Chỉ trang hỗ trợ là nút cụt, bù đều cho $n$ trang."
  - danh sách:
    - "(a) Viết hai phương trình điểm cố định."
    - "(b) Giải ra $y$ theo $x,m,n,\beta$."
    - "(c) Hệ số của $x$ khi $n\to\infty$; so với ba cụm trước."
  - "**Nguồn:** MMDS, Bài 5.4.1(b), tr.203–204."
- **Hình:** `ho-tro-nut-cut-slide.svg`: mũi tên "x từ ngoài" vào trang đích; trang đích trỏ tới các trang hỗ trợ viền nét đứt, nhãn "không liên kết ra"; không nhãn (b).
- **Ghi chú diễn giả (khoảng 85 âm tiết):** đề đầy đủ: như Bài tập 04.6, với $1\le m<n$, nhưng trang hỗ trợ không trỏ tới trang nào; ngoài chúng, đồ thị không có nút cụt, và điểm của nút cụt chia đều cho $n$ trang (Định nghĩa 03.11). Gợi ý: các trang hỗ trợ là nút cụt duy nhất, nên $\delta=mp$ và mọi trang, kể cả trang đích, nhận thêm $\beta mp/n$ (Định nghĩa 03.11). Nguồn: MMDS Bài 5.4.1(b); Bài tập 04.8.
- **NT30:** cấu trúc (hình). **Số đếm:** 58 (đo; trần 60, đề recitation). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa (#103); "$1\le m<n$" viết "$m<n$" (INLINEREL).

#### `lec04-s08-07` — Bài tập: trang hỗ trợ không có liên kết ra, lời giải (a), (b)

- **Chức năng:** lời giải 04.8(a)(b).
- **Mặt trang:**
  - "**Lời giải:** (a) $\delta=mp$:" $$p=\frac{\beta y}m+\frac{\beta mp}n+b,\qquad y=x+\frac{\beta mp}n+b$$
  - "(b) Khử $p$; vế phải có $b(n-\beta m)+\beta mb=1-\beta$:" $$y=\frac{n-\beta m}{n-\beta m-\beta^2}\,x+\frac{1-\beta}{n-\beta m-\beta^2}$$
  - "Mẫu số dương, vì $m\le n-1$:" $$n-\beta m-\beta^2\ge m(1-\beta)+(1-\beta^2)>0$$
  - "**Trực quan.** Điểm của trang hỗ trợ chia đều cho $n$ trang."
- **Hình:** `ho-tro-nut-cut-loi-giai-slide.svg` (mới, từ hình đề `ho-tro-nut-cut-slide.svg`): trang hỗ trợ viền nét đứt; nhãn cạnh đích → hỗ trợ "βy/m"; từ các trang hỗ trợ một mũi tên rải ra ô "n trang", nhãn "βmp/n mỗi trang"; mũi tên từ ô "n trang" về trang đích, nhãn "chỉ phần 1/n"; mũi tên "x từ ngoài".
- **Ghi chú diễn giả (khoảng 125 âm tiết):** (a): mọi trang, kể cả trang đích, nhận thêm phần bù $\beta mp/n$. Phương trình đầu cho $\frac{\beta mp}n=\frac{\beta^2y+\beta mb}{n-\beta m}$; thế vào phương trình sau và nhân với $n-\beta m$; vế phải $b(n-\beta m)+\beta mb=bn$. Kiểm trên đồ thị bảy trang bỏ P₁ → Y, P₂ → Y: phần bù tới cả A, B, C, D nên phải giải đủ bảy phương trình: $r^*_{\mathrm C}=\tfrac{475}{2843}$, $x=\tfrac{190}{2843}$, $y=\tfrac{335}{2843}$, $p=\tfrac{279}{2843}$; công thức cho cùng $y$. Lỗi hay gặp: giữ $x=38/1015$ của Bài tập 04.6. Nguồn: MMDS Bài 5.4.1(b); Bài tập 04.8.
- **NT30:** công thức và hình (nhãn cạnh). **Số đếm:** 28 (đo; trần 30). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa dòng (b) (INLINEREL); vòng 2 #8: hình lời giải, dòng Trực quan theo lời giải 04.8(c) của `exercises.md`; sửa (vòng 3, M8 §4.3): ghi giả thiết $m\le n-1$, bất đẳng thức thành công thức hiển thị.

#### `lec04-s08-08` — Bài tập: trang hỗ trợ không có liên kết ra, lời giải (c)

- **Chức năng:** lời giải 04.8(c), so bốn cụm.
- **Mặt trang:**
  - "**Lời giải:** (c) với $m\le n-1$:" $$\frac{n-\beta m}{n-\beta m-\beta^2}=1+\frac{\beta^2}{n-\beta m-\beta^2}\le1+\frac{\beta^2}{(1-\beta)(n+\beta)}\xrightarrow[n\to\infty]{}1$$
  - "Với $n$ lớn, $y\approx x$: cụm không khuếch đại."
  - "$\beta=0{,}85$, $n=10^9$, $m=10^6$:"
  - bảng `Cụm | Hệ số của $x$`: "dạng đơn giản | $400/111\approx3{,}60$"; "khuyên và về đích | $460/171\approx2{,}69$"; "không liên kết ra | $\approx1+7{,}2\cdot10^{-10}$"; "chỉ khuyên | 1".
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 115 âm tiết):** với $n$ lớn, cụm không khuếch đại, như Bài tập 04.6. Số hạng thứ hai của $y$ khoảng $1{,}5\cdot10^{-10}$, so với $4{,}6\cdot10^{-4}$ của cụm dạng đơn giản. Với $m\le n-1$, mẫu số $n-\beta m-\beta^2\ge(1-\beta)(n+\beta)$. Số hạng thứ hai không quá $1/(n+\beta)$, nhỏ hơn điểm trung bình $1/n$. Điểm trang đích gửi tới trang hỗ trợ dừng ở đó rồi chia đều cho $n$ trang, nên trang đích chỉ nhận lại phần $1/n$. Hệ số của $x$ khi $\beta=0{,}85$: $3{,}60$ (dạng đơn giản), $2{,}69$ (Bài tập 04.7), nhỉnh hơn 1 (bài này), đúng 1 (Bài tập 04.6). Nguồn: MMDS Bài 5.4.1(b); Bài tập 04.8.
- **NT30:** công thức và số. **Số đếm:** 33 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 3. **Quyết định:** sửa (vòng 2 #10): bảng so đủ bốn cụm như đề (c) yêu cầu; sửa (vòng 3, M8 §5): ghi giả thiết $m\le n-1$ của bất đẳng thức.

#### `lec04-s08-09` — Bài tập: HITS trên chuỗi có khuyên

- **Chức năng:** đề Bài tập 04.9 (MMDS Bài 5.5.2, §5.5.3, tr.208; Hình 5.9, tr.189).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 04.9):** chuỗi $n\ge1$ trang như hình: khuyên $1\to1$ và liên kết $i\to i+1$, $i<n$."
  - danh sách:
    - "(a) Lập $LL^{\mathsf T}$ với $n\ge2$."
    - "(b) Tính $h^t$, $a^t$ của thuật toán HITS theo $t$ và $n$."
    - "(c) Tìm $h^*$, $a^*$, kể cả $n=1$ và $n=2$; đối chiếu với Định lý 04.28."
  - "**Nguồn:** MMDS, Bài 5.5.2, tr.208; Hình 5.9, tr.189."
- **Hình:** `chuoi-co-khuyen-slide.svg` (mới, thay `chuoi-co-khuyen.svg` dùng lại): chuỗi năm nút, khuyên ở nút 1; ngoặc dưới các nút, nhãn "trang 1", "trang giữa", "trang n"; dưới mỗi nút số đích: "2 đích", "1 đích", "0 đích". Số đích là dữ kiện của đề, không lộ $LL^{\mathsf T}$.
- **Ghi chú diễn giả (khoảng 60 âm tiết):** trang $n$ không có liên kết ra khi $n\ge2$. Gợi ý: chạy một vòng từ $h^0=\mathbf 1$, đoán dạng của $h^t$ rồi quy nạp theo $t$; ở (a), hai hàng khác nhau của $L$ có số 1 ở các cột khác nhau. Nguồn: MMDS Bài 5.5.2; Bài tập 04.9.
- **NT30:** cấu trúc (hình). **Số đếm:** 57 (đo; trần 60, đề recitation). **Fragment:** không. **Mục tiêu:** 5. **Quyết định:** sửa (vòng 3, M8 §4.3–§4.4): hình mới định nghĩa "trang giữa" và số đích; sửa trước: "$1\le i<n$" viết "$i<n$" (INLINEREL); (a)(b)(c) thành danh sách (PARA2).

#### `lec04-s08-10` — Bài tập: HITS trên chuỗi có khuyên, lời giải (a), (b)

- **Chức năng:** lời giải 04.9(a)(b).
- **Mặt trang:**
  - "**Lời giải:** (a) phần tử $(i,k)$ của $LL^{\mathsf T}$ đếm đích chung của $i$, $k$; không hai trang nào chung đích:" $$LL^{\mathsf T}=\mathrm{diag}(2,\underbrace{1,\ldots,1}_{n-2},0)$$
  - "**Nhắc lại:**" $$a^t=N(L^{\mathsf T}h^{t-1}),\quad h^t=N(La^t),\quad N(z)=\frac{z}{\max_iz_i}$$
  - "(b) $n\ge3$, Bổ đề 04.27:" $$h^t=N\big((LL^{\mathsf T})^t\mathbf 1\big)=N(2^t,1,\ldots,1,0)$$
  - $$h^t=(1,\underbrace{2^{-t},\ldots,2^{-t}}_{n-2},0),\qquad a^t=(1,1,\underbrace{2^{-(t-1)},\ldots,2^{-(t-1)}}_{n-2})$$
- **Hình:** không.
- **Ghi chú diễn giả (khoảng 170 âm tiết):** (a): đường chéo là bậc ra, $(2,1,\dots,1,0)$. (b): chia $(2^t,1,\dots,1,0)$ cho $2^t$ được $h^t$; $a^t=N(L^{\mathsf T}h^{t-1})$, vì mỗi trang có đúng một liên kết vào, và $a^1=\mathbf 1$. Kiểm bằng quy nạp: lượt uy tín cho trang 1 và trang 2 cùng nhận $h_1=1$, trang $i\ge3$ nhận $2^{-t}$; lượt trung tâm cho trang 1 tổng $1+1=2$, trang $i$ giữa nhận $a_{i+1}=2^{-t}$, trang $n$ được 0; chia cho 2. Kiểm $n=4$: $h=(1,\tfrac12,\tfrac12,0)$, $(1,\tfrac14,\tfrac14,0)$, $(1,\tfrac18,\tfrac18,0)$; $a=(1,1,1,1)$, $(1,1,\tfrac12,\tfrac12)$, $(1,1,\tfrac14,\tfrac14)$. Lỗi hay gặp: chuẩn hóa theo tổng. Nguồn: MMDS Bài 5.5.2; Bài tập 04.9.
- **NT30:** công thức. **Số đếm:** 27 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 5. **Quyết định:** sửa (vòng 2 #11): lý do của (a) lên mặt trang; (b) theo Bổ đề 04.27; sửa (vòng 3, M8 §5): nhắc lại $N$ và hai lượt của HITS. Trang chạy tay $n=5$ không làm (chờ tác giả, v2 #12).

#### `lec04-s08-11` — Bài tập: HITS trên chuỗi có khuyên, lời giải (c)

- **Chức năng:** lời giải 04.9(c), đối chiếu Định lý 04.28; bảng ba trường hợp của $n$.
- **Mặt trang:**
  - "**Lời giải:** (c)"
  - bảng `$n$ | $\lambda_1$ | $\lambda_2$ | $h^*$ | $a^*$ | hội tụ`: "1 | 1 | — | $(1)$ | $(1)$ | ngay"; "2 | 2 | 0 | $(1,0)$ | $(1,1)$ | từ vòng 1"; "$\ge3$ | 2 | 1 | $(1,0,\dots,0)$ | $(1,1,0,\dots,0)$ | $(\lambda_2/\lambda_1)^t=2^{-t}$".
  - "Ma trận chéo: $\psi_1=e_1$, véc-tơ đơn vị của trang 1."
  - "Mọi $n$, $\lambda_1$ đơn, Định lý 04.28: $h^*=N(e_1)$, $a^*=N(L^{\mathsf T}e_1)$."
  - "**Kết luận:** trang giữa dương ở mọi vòng, về 0 ở giới hạn."
- **Hình:** không (bảng).
- **Ghi chú diễn giả (khoảng 130 âm tiết):** $n=1$: $LL^{\mathsf T}=(1)$, nên $\lambda_1=1$; khuyên là liên kết duy nhất, $\ell=1$, và Mệnh đề 04.26 áp dụng được. $n=2$: $LL^{\mathsf T}=\mathrm{diag}(2,0)$, $\lambda_2=0$, nên $h^t$, $a^t$ đứng yên từ vòng 1. $n\ge3$: $\lambda_2=1$, và trang giữa có $h^t_i=(\lambda_2/\lambda_1)^t=2^{-t}$. $L^{\mathsf T}e_1$ là hàng 1 của $L$, nên $a^*=(1,1,0,\dots,0)$. Trang 1 là trang trung tâm duy nhất vì chỉ nó trỏ tới hai trang; trang 1 và 2 là hai trang uy tín vì cùng được trang 1 trỏ tới. Thực hành: Bài tập 04.10 chạy `hits` trên chuỗi $n=1,\dots,5$ (1, 2, 10, 10, 10 vòng với $\tau=10^{-3}$). Nguồn: MMDS Bài 5.5.2; Bài tập 04.9.
- **NT30:** bảng và số. **Số đếm:** 40 (đo; trần 40). **Fragment:** không. **Mục tiêu:** 5. **Quyết định:** sửa (vòng 2 #13): $\lambda_1=1$ khi $n=1$, bảng ba trường hợp; định nghĩa $e_1$; dòng Kết luận; sửa (vòng 3, M8 §4.3, §5): $\psi_1=e_1$ nêu trước Định lý, có lý do (ma trận chéo); Định lý áp dụng cho mọi $n$ ($n=1$: trị riêng duy nhất, đơn); ô hội tụ ghi $(\lambda_2/\lambda_1)^t$.

## 7. Bản đồ mục tiêu (NT34)

| Mục tiêu (ghi chú) | Trang dạy | Trang luyện, kiểm | Bài tập |
|---|---|---|---|
| 1. Tính PageRank theo một tập chủ đề | `s01-06`, `s01-07`, `s02-01`, `s02-03`, `s02-04`, `s02-08` | `s02-02`, `s02-05` | 04.1 (`s02-10`); 04.11 (về nhà) |
| 2. Ghép véc-tơ chủ đề cho một truy vấn | `s03-01`, `s03-02`, `s03-05` | `s03-03`, `s03-06` | 04.2 (`s03-08`) |
| 3. Tính điểm trang đích của cụm thao túng | `s01-08`, `s04-01`, `s04-02` | `s01-09`, `s04-09` | 04.6, 04.7, 04.8 (`s08-01`–`s08-08`) |
| 4. Tính TrustRank và khối lượng rác | `s04-04`, `s04-05`, `s05-01`, `s05-02`, `s05-03` | `s04-06`, `s05-04` | 04.3 (`s04-11`), 04.4 (`s05-07`); 04.11 (về nhà) |
| 5. Chạy tay hai vòng HITS | `s01-10`, `s06-02`, `s06-03`, `s06-04` | `s01-11`, `s06-05`, `s06-06` | 04.5 (`s06-11`), 04.9 (`s08-09`–`s08-11`); 04.10 (về nhà) |
| 6. Chọn phương pháp theo đầu ra cần có | `s01-12`, `s07-01`, `s07-02`, `s07-03` | `s07-04` | câu hỏi ôn cuối chương, câu 1 (`s07-04`) |

Không ô trống. Trang không phục vụ mục tiêu nào là khung bắt buộc: bìa, tiên quyết, nội dung, vấn đề trung tâm (NT11), tài liệu tham khảo (NT15). Mọi trang khác ghi mục tiêu ở dòng cuối của mục 6.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi | Phương án | Hiểu nhầm nhắm tới | Lời giải trên mặt trang |
|---|---|---|---|---|---|
| 1 | `s01-09` | Trang nào có PageRank lớn nhất trên đồ thị bảy trang? | A, B, Y, P₁ | A đứng đầu đồ thị bốn trang nên vẫn đứng đầu; trang nhiều liên kết vào thắng; trang hỗ trợ cao hơn trang đích | fragment: Y, $9/29\approx0{,}310$, gấp 3 lần A; dòng thế số có hệ số $\tfrac45$ |
| 2 | ▶ `s02-05` | Điểm của A sau vòng 1 | (a) 0; (b) $\tfrac15$; (c) $\tfrac14$ | trang ngoài $S$ có điểm 0; quên nhân $\beta$ | fragment hàng $t=1$: (b) |
| 3 | `s03-03` | Ô dấu hỏi (bù nút cụt theo $v$, tính trực tiếp) bằng | (a) $\tfrac3{10}$; (b) $\tfrac{18}{47}$; (c) $\tfrac35$ | tính tuyến tính đúng với mọi cách bù nút cụt; lấy điểm của một chủ đề, quên trọng số | `s03-04`: (b) |
| 4 | `s04-09` | Cách nào tăng được $y_\rho$ | (a) thêm 1000 trang hỗ trợ; (b) xin liên kết $\mathrm D\to\mathrm Y$; (c) cả hai như nhau | mang số hạng chứa $m$ của PageRank sang TrustRank; mỗi trang mới đều thêm điểm như nhau | `s04-10`: (b), $y_\rho=x_\rho/(1-\beta^2)$ không chứa $m$ |
| 5 | ▶ `s05-04` | Ngưỡng $s_i>0$ bắt trang nào? | (a) chỉ Y; (b) Y, P₁, P₂; (c) Y, P₁, P₂, A, C | chỉ trang đích bị đẩy điểm; mang ngưỡng TrustRank sang | fragment cuối: (b); A, C có $s=-0{,}40$ |
| 6 | ▶ `s06-05` | $h_{\mathrm C}$ qua các vòng | (a) 0 từ vòng 1; (b) giảm dần về 0; (c) giữ $\tfrac16$ | trỏ tới một trang thì còn điểm trung tâm; HITS giữ điểm như PageRank | fragment cuối của ▶ `s06-06`: (b), $\tfrac16\to\tfrac1{29}\to0$ |
| 7 | `s07-05` | Ba câu tự kiểm tra (NT15) | — | dùng sai giả thiết cùng $\beta$; lẫn TrustRank với PageRank theo chủ đề; tập tin cậy trỏ vào cụm | ghi chú diễn giả (NT15) |

Câu hỏi của mạch 3 và 4 có lời giải ở trang kế, cùng tiêu đề thêm ", lời giải", vì fragment chỉ được dùng trên trang mang `data-handrun`.

## 9. Số đã tính lại

Gói mã chép vào thư mục tạm của phiên (`/tmp/claude-1000/s/763206321260/scratchpad/lec04/sb/code/`), chạy `python -B check_practice.py` bằng venv chung ngày 2026-12-23: "Mọi phép kiểm của Bài 04 đều đạt." Cổng storyboard kiểm 101 số của bản vòng 1 (`chk-sb-so.py`, 0 lệch); người phân loại kiểm 54 số mới do các báo cáo vòng 1 đề xuất (`chk-tl-1.py`, 54/54 khớp) và chỉ ra ba số đề xuất sai, bản này dùng số đúng: dòng thế số `s01-09` có hệ số $\tfrac45$ và ra $9/29$; tỷ số của C ở `s05-04` là $\tfrac{19}{145}:\tfrac{19}{203}=\tfrac75$ (thập phân $0{,}131/0{,}094\approx1{,}39$); $s$ cũ của B với $T=\{\mathrm B,\mathrm D\}$ là $-1{,}47$ (`s05-06`).

| Số | Trang | Cách kiểm |
|---|---|---|
| $r^*=(9/28,19/84,19/84,19/84)$; $r^*_v=(9/35,59/210,19/105,59/210)$ | `s01-07`, `s02-01` | `check_practice.py`, mục 1 |
| $r^*$ đồ thị bảy trang $(3/29,19/203,19/203,19/203,9/29,31/203,31/203)$; $\tfrac45(\tfrac12\cdot\tfrac{19}{203}+2\cdot\tfrac{31}{203})+\tfrac1{35}=\tfrac9{29}$ | `s01-09`, `s05-04` | `giai_pagerank` độc lập; `chk-tl-1.py` |
| $8\cdot10^{18}$ byte; $1{,}28\cdot10^{11}$ byte; $2{,}06\cdot10^{13}$; 31 000; tỷ số $6{,}25\cdot10^7$ | `s01-06`, `s03-01`, `s03-07` | `check_practice.py`, mục 3; `chk-tl-1.py` |
| tổng 2 khi $v=(0,1,0,1)$ | `s02-02` | `check_practice.py`, mục 1 |
| Ví dụ 04.4: $r^1$–$r^3$, $r^1_{\mathrm A}=\tfrac15$, $\Delta=4/5,4/25,8/125$, B − C $=1/10$ ở mọi hàng; 8 và 21 vòng số thực | `s02-05`, `s02-09` | `check_practice.py`, mục 2; `chk-tl-1.py` |
| cận $16/25$, sai số $8/175$; $K_\varepsilon=86$ | `s02-08`, `s02-09` | `check_practice.py`, mục 2 |
| $86\cdot1{,}5\cdot10^{10}\approx1{,}3\cdot10^{12}$ | `s02-09`, `s03-01` | tính tay: $5\cdot10^9+10^{10}=1{,}5\cdot10^{10}$ |
| Bài tập 04.1 $(3/7,4/21,4/21,4/21)$; 04.2 $(27/70,6/35,19/70,6/35)$ | `s02-10`, `s03-08` | `check_practice.py`; 04.2 tính lại bằng trung bình với $R[1]$ |
| bù chia đều: $5/9$, $1/9$, $1/3$; bù theo $v$: $3/5$, 0, $3/10$ so với $18/47$ | `s03-03`, `s03-04` | `check_practice.py`, mục 3; `chk-tl-1.py` |
| Ví dụ 04.7: $g=(3/10,13/60,4/15,13/60)$; hạng ba véc-tơ; $F_v$ hàng A $=3/10$ | `s03-06` | `check_practice.py`, mục 3; `chk-tl-1.py` |
| $x=38/1015$, $y=9/29$, $p=31/203$; $190/1827+8/63+5/63$; thanh 0,104 / 0,127 / 0,079, dịch chuyển 0,206 | `s04-01`, `s04-02`, `s04-03` | `check_practice.py`, mục 1; `chk-tl-1.py` |
| Ví dụ 04.9: Y, P điểm 0 khi dịch chuyển về B, D | `s04-03` | `check_practice.py`, mục 1 |
| Ví dụ 04.10: $\rho^0$–$\rho^3$, $\Delta$, giới hạn $\rho$; 74 vòng; C cụt thì Y được $988/8235\approx0{,}120$ | `s04-06`, `s04-07`, `s04-08` | `check_practice.py`, mục 4; `chk-tl-1.py` |
| $x_\rho=38/725$, $y_\rho=38/261$; ngưỡng 0,16 bắt Y, P₁, P₂ (0,058), A, C; Bài tập 04.3 $(198,263,116,158)/735$ | `s04-09`, `s04-10`, `s04-11` | `check_practice.py`, mục 4; `chk-tl-1.py` |
| Ví dụ 04.12: hàng $r^*$, $\rho$, $s$; $\sum r^*_is_i=0$; Bài tập 04.4 | `s05-01`–`s05-07` | `check_practice.py`, mục 5 |
| $T=\{\mathrm C\}$: $\rho_{\mathrm Y}=74/261\approx0{,}284$; $s_{\mathrm B}=s_{\mathrm D}=39/95\approx0{,}41$, $s_{\mathrm Y}=7/81\approx0{,}09$ | `s05-06` | `check_practice.py`, Tình huống; `chk-tl-1.py` |
| $K(9n+2\ell)+2n\approx2{,}50\cdot10^{12}$; HITS $8n+2\ell$ mỗi vòng | `s05-03`, `s06-10`, `s07-02`, `s07-03` | `check_practice.py`, mục 5 và Tình huống |
| HITS không chia: $(6,3,1,4,0)$, $(29,12,1,20,0)$, $(139,53,1,98,0)$ | `s06-01`, `s06-08` | `check_practice.py`, mục 6; `chk-tl-1.py` |
| Ví dụ 04.13: $a^1,h^1,a^2,h^2$, A uy tín $3/10$; $\Delta_0=1$, $\Delta_1=23/174$; 7 vòng | `s06-05`, `s06-06`, `s06-07` | `check_practice.py`, mục 6; `chk-tl-1.py` |
| $\lambda_1=(5+\sqrt{21})/2\approx4{,}791$, $\nu^2-5\nu+1=0$, $h^*$, $a^*$; $h^3\approx(1;0{,}381;0{,}007;0{,}705;0)$; sai số 0,167 / 0,056 / 0,023, tỷ số 0,42 | `s06-02`, `s06-09`, `s06-10` | `check_practice.py`, mục 6; `chk-tl-1.py` |
| Bài tập 04.5: $h^2=(1,8/15,1/5,2/3)$, $\lambda_1\approx4{,}8136$ | `s06-11` | `check_practice.py`, mục 6 |
| Câu tự kiểm tra 2 ($T=\{\mathrm B\}$): $\rho_{\mathrm Y}=8/63\approx0{,}127$, $\rho_{\mathrm C}=4/35\approx0{,}114$; chỉ Y, P₁, P₂ có $s>0$ | `s07-05` | `chk-tl-1.py` |
| 04.6: $67/1015$, $279/1015$; 04.7: $317/1421$, $460/171$, $17/57$; 04.8: $335/2843$ | `s08-02`, `s08-05`, `s08-07` | `check_practice.py`, bài tập củng cố |
| 04.8, $n=10^9$, $m=10^6$, $\beta=0{,}85$: hệ số $1+7{,}23\cdot10^{-10}$; số hạng sau $1{,}50\cdot10^{-10}$ | `s08-08` | tính độc lập bằng `Fraction` |
| 04.9: $h^t$, $a^t$ theo $t$; chuỗi $n=1,\dots,5$ | `s08-10`, `s08-11` | `check_practice.py`, bài tập củng cố, thực hành |

## 10. Ngân sách và mật độ

| Mạch | Trang | Phút | Trang có hình | Trang ▶ | Trung vị đo |
|---|---|---|---|---|---|
| 1 Mở đầu | 12 | 15 | 6 | — | 30 |
| 2 PageRank theo chủ đề | 11 | 25 | 2 | 1 | 30 |
| 3 Ghép véc-tơ chủ đề | 9 | 12 | 5 | 1 | 25,5 |
| 4 TrustRank | 12 | 22 | 6 | 1 | 28 |
| 5 Khối lượng rác | 8 | 12 | 3 | 1 | 30 |
| 6 HITS | 12 | 24 | 5 | 2 | 29 |
| 7 Tổng kết | 7 | 10 | 1 | — | 46,5 |
| Bài giảng | 71 (trần 72) | 120 | 28 | 6 | 30 |
| 8 Bài tập trên lớp | 12 (trần 14) | 60 (04.6: 8; 04.7: 16; 04.8: 16; 04.9: 18; trang tiêu đề 2) | 7 | — | 33 |

**Số đếm đo (NT17), vòng 3:** bộ mô phỏng `lec04/sb2/dem.py` (các hàm `unit`, `words`, `svg_labels`, `CAP60_TITLE` lấy thẳng từ `deck_lint.py`) trên toàn tệp: 75 trang được đếm (bỏ bìa và 7 trang tiêu đề mạch); trung vị **30** (64 trang giảng: 30), đúng trần trung vị của deck; **0 trang vượt trần** của công cụ; 35 trang có hình, trung vị 28. Trung vị mạch 7 cao vì bốn trong sáu trang đếm có trần 60 hay là trang Vấn đề trung tâm và câu hỏi tự kiểm tra; mạch 8 có bốn trang đề trần 60. Vòng 3 thêm chữ ở mạch 2, 5, 7, 8 và bớt ở mạch 3, nên trung vị deck lên 30 (vòng 2: 29).

**Trang sát trần, đo lại trước tiên khi dựng deck:** đúng trần: `s02-07`, `s02-09`, `s04-08`, `s06-07`, `s06-08`, `s08-11` (40/40), `s01-11`, `s03-02`, `s04-10`, `s05-05`, `s07-03` (30/30), `s07-02`, `s07-06` (60/60). Trung vị deck đúng 30: một trang ≤ 30 lên quá 30 thì trung vị vượt. Hình mới tính 0 nhãn dài trong bộ mô phỏng: nhãn > 5 âm tiết trên hình vẽ thật sẽ cộng vào số đếm, nên người vẽ giữ mọi nhãn ≤ 5 âm tiết. Nếu số đo trên deck vượt, chuyển chữ xuống ghi chú diễn giả, không thu chữ, không đổi chữ thành ký hiệu.

**Listing:** mọi cột `<pre>` ≤ 13 dòng, mỗi dòng ≤ 40 ký tự, tối đa hai cột (`s02-04`, `s06-04`).

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do |
|---|---|---|
| STRUCT | `s01-01` | bìa mang `-01`, không `-00` (mạch mở đầu không có trang tiêu đề), như Bài 13; tham số P7 của học phần (`NGUYEN-TAC-HOC-PHAN.md` mục 3) |
| STRUCT | mạch 8, `s08-11` | mạch cuối là recitation sau Tổng kết (NT-DSFA-10); trang cuối của deck không phải "Tài liệu tham khảo" |

Không còn ngoại lệ mật độ (`SYLL40`, `FIG30`), ngoại lệ `STRANDFIG` (mạch 7 có hình ở `s07-03`), `INLINEREL` (công thức nhiều quan hệ ở công thức hiển thị hay ô bảng) hay fragment (chín trang có fragment đều mang `data-handrun`). Ghi chú diễn giả giữ trong 150 âm tiết, 250 ở trang tiêu đề có "Bài tập", "Lời giải", "Chứng minh", nên không cần ngoại lệ `NOTES150`.

## 12. Chỗ lệch kế hoạch và nguồn

1. **Tên mạch theo ghi chú (b4c07e7):** mạch 4 "Phát hiện liên kết rác: TrustRank" (outline: "Chống liên kết rác: TrustRank"); mạch 6 "Xếp hạng theo hai vai trò: HITS" (outline: "Hai vai trò của trang: HITS"). Tên mạch trùng tiêu đề `##` của ghi chú để mạch và mục khớp nhau.
2. **Số trang 71 + 12 thay 68 + 12:**
   - mạch 1: 12 thay 10, vì mỗi bài toán có một trang bài toán và một trang ví dụ có số (NT-DSFA-14 bước 1–2), thêm bảng ứng dụng;
   - mạch 2: 11; tính chất giữ phân phối và lời giải câu hỏi cũ gộp một trang, câu hỏi của mạch chuyển sang trang chạy tay (#34);
   - mạch 3: 9 thay 7, vì câu hỏi phản ví dụ và lời giải tách hai trang để giữ trần 40;
   - mạch 4: 12 thay 13; định nghĩa cụm gộp vào hình ba nguồn điểm (#60), thêm trang "Đánh giá TrustRank" (#66);
   - mạch 5: 8, thêm trang ý tưởng "TrustRank thấp chưa chắc là rác" (#73), giữ 12 phút;
   - mạch 6: 12 thay 13, chạy tay trải hai trang; không trang riêng cho tốc độ hội tụ (Đọc thêm của ghi chú);
   - mạch 7: 7 thay 6, vì NT15 cần bài tập tổng hợp có lời giải; câu bài tập về nhà nằm trên trang tài liệu như Bài 13, bảng bài tập theo mục ở ghi chú diễn giả.
3. **Mục tiêu:** dùng sáu mục tiêu của ghi chú, không dùng bảy mục tiêu M1–M7 của outline (ghi chú là chuẩn, P1).
4. **Câu hỏi của mạch:** mạch 2 hỏi điểm của A sau vòng 1 trên trang chạy tay (TB vòng 1); mạch 3 dùng phản ví dụ bù nút cụt theo $v$ (Ví dụ 04.6) với ba phương án có số, thay câu về hai $\beta$ của outline (câu đó thành câu tự kiểm tra); mạch 4 hỏi cách gấp đôi $y_\rho$ (M4 vòng 1); mạch 6 hỏi $h_{\mathrm C}$ thay $h_{\mathrm E}$ (#86).
5. **Hình:** H5 (`note-pr-chu-de-cac-vong.svg`) không dùng, vì vết chạy tay là bảng (NT30); H6 (`tien-tinh-va-truy-van.svg`) thay bằng `hai-pha-slide.svg` vì ghi "Tiền tính" (mục 13); H3 (`luu-vector-theo-chu-de.svg`) thay bằng `ba-phuong-an-slide.svg` có thêm phương án "tính khi hỏi"; `note-cau-truc-chuong-04.svg` thành bản đồ chương ở `s01-04` và `s07-03` (T3); các hình dùng lại có chữ nhỏ hay nhãn dài được vẽ lại thành bản `-slide` (#9). Hình mới `t-c-vi-pham-slide.svg` cho Tình huống 04.3 (không có trong outline).
6. **Ý tưởng chứng minh:** không trang "Ý tưởng chứng minh:" riêng; ý chứng minh của Định lý 04.6, Mệnh đề 04.8 và Định lý 04.28 nằm trên chính trang phát biểu bằng công thức hiển thị (chuỗi chứng minh ở `s03-02`, $(\lambda_i/\lambda_1)^t$ ở `s06-09`), phần lời ở ghi chú diễn giả; chứng minh đầy đủ ở ghi chú (NT4, NT6). `s03-02` không gắn nhãn "Ý tưởng chứng minh." để giữ ≤ 40 (#48).
7. **Số của outline khác ghi chú:** outline (§3.1, §4.3) ghi chi phí một truy vấn $86(4n+\ell)\approx1{,}2\cdot10^{12}$, tức chi phí một vòng PageRank của Bài 03; storyboard dùng $86(5n+\ell)\approx1{,}3\cdot10^{12}$ của ghi chú (Thuật toán 04.4, Mệnh đề 04.7: phần dịch chuyển riêng từng trang thêm $n$ phép mỗi vòng). Bộ nhớ ghi theo ghi chú: "$16n$ byte cho $r$, $r'$, cộng $v$" (#44, #96).
8. **Thứ tự recitation:** 04.6, 04.7, 04.8 là MMDS 5.4.1 (a), (c), (b), theo thứ tự của `exercises.md` (mức nhận biết trước); không đổi nhiệm vụ toán.
9. **Bài 03 dẫn theo bản đã commit:** Thuật toán 03.12 (PAGERANK, MỘT-VÒNG-DỊCH-CHUYỂN, TỔNG-NÚT-CỤT; $4n+\ell$ mỗi vòng), Định nghĩa 03.10–03.11, Mệnh đề 03.13, Định lý 03.15, Bổ đề 03.14, Hệ quả 03.16.
10. **T4, vòng tính trước không tên:** Thuật toán 04.9 của ghi chú chỉ có pha truy vấn; `s03-05` thêm trong `<pre>` một vòng không tên "với q = 1..k: R[q] ← PAGERANK-THEO-CHỦ-ĐỀ(G, β, v[q], τ, K)", nhãn ▷ *tính trước*, thay cho thủ tục TÍNH-TRƯỚC mà ghi chú không có; đề xuất sửa ghi chú ở mục 13.
11. **T5, bất biến khoảng cách:** "$\rho^t_i>0$ chỉ khi $i$ cách $T$ không quá $t$ liên kết" đúng khi không có nút cụt, nhưng ghi chú không có; deck không đưa lên làm "Bất biến:", chỉ để nhãn hình "một liên kết mỗi vòng" ở `s04-06`. Bất biến trên trang "Đánh giá TrustRank" là $\rho^t$ là phân phối (như Thuật toán 04.4).
12. **T6, ký hiệu tập ứng viên:** giữ $C$ như ghi chú; mặt trang viết "tập trang ứng viên $C$" và "mọi trang là ứng viên", để không lẫn với trang C.
13. **T7, bài tập tổng hợp `s07-04`:** lấy câu hỏi ôn cuối chương (câu 1) của ghi chú, không lấy từ `exercises.md`, sau khi xét đủ 04.6–04.11 theo NT-DSFA-10: 04.6–04.9 là bài recitation (không được trùng); 04.10 là nhiệm vụ chạy mã HITS, chỉ phủ mạch 6; 04.11 chỉ phủ mạch 4–5, câu (b) cần chạy mã và câu (c) trùng Tình huống 04.3 đã có ở `s05-06`. Không bài nào của `exercises.md` kiểm mục tiêu 6 (bảng mục tiêu của `exercises.md` ghi "—"); đề xuất thêm bài ở mục 13.
14. **T8, một bảng ứng dụng chung:** NT-DSFA-14 bước 3 đặt ứng dụng sau mỗi ví dụ; mạch 1 gom ứng dụng của ba bài toán vào một bảng `s01-12` vì mỗi bài toán chỉ có một hệ thống tiêu biểu, ba trang riêng sẽ vượt ngân sách 72 trang, và ba trang ví dụ đã sát trần 30. Hàng liên kết rác ghi Google Search (chính sách liên kết rác); AltaVista và Yahoo! là dữ liệu đánh giá của bài báo, nên xuống ghi chú diễn giả.
15. **Trang "Nội dung" (`s01-04`):** giữ danh sách tám mục có liên kết `#/k` (NT11: tên mục trùng tên trang tiêu đề mạch; `deck_lint.py` đếm `<li>` của trang "Nội dung") và đặt hình bản đồ chương bên cạnh (#16), thay cho phương án chỉ có hình mà người sửa mạch 1 đề xuất; hình không chứa liên kết để dãy `#/k` của trang đúng thứ tự.
16. **Thời lượng mạch 5:** lên 8 trang nhưng giữ 12 phút; trang ý tưởng mới thay phần lời dẫn của trang định nghĩa.

## 13. Đề xuất sửa ghi chú (không sửa trong bước này; chờ tác giả, NT3)

| Mức độ | Vị trí | Vấn đề | Bằng chứng | Đề xuất sửa |
|---|---|---|---|---|
| nhẹ | `img/lec-04/tien-tinh-va-truy-van.svg` (ghi chú §3.2) | nhãn "Tiền tính" lệch thuật ngữ "tính trước" của ghi chú | nhãn SVG "Tiền tính"; ghi chú viết "pha tính trước", "véc-tơ tính trước" | đổi nhãn thành "Tính trước" |
| nhẹ | ghi chú §3.2, Thuật toán 04.9 | khối thuật toán chỉ có pha truy vấn; pha tính trước chỉ có trong lời (T4) | mục "Các bước" của Thuật toán 04.9 | thêm bước *tính trước* "với $q=1,\dots,k$: $R[q]\leftarrow$ PAGERANK-THEO-CHỦ-ĐỀ$(G,\beta,v_q,\tau,K)$" vào khối thuật toán, để listing của deck khớp ghi chú |
| nhẹ | ghi chú §4.4 | bất biến "$\rho^t_i>0$ chỉ khi $i$ cách $T$ không quá $t$ liên kết" (đúng khi không có nút cụt) giải thích vì sao TrustRank lan một liên kết mỗi vòng, nhưng ghi chú không nêu (T5) | `chk-tl-1.py`; Ví dụ 04.10 | thêm một nhận xét ngắn sau Ví dụ 04.10, nếu tác giả muốn deck đưa lên làm bất biến |
| nhẹ | `<title>` của `hinh-5-15.svg`, `hinh-5-16-cum-thao-tung.svg`, `hinh-5-18.svg`, `cap-vai-tro-hits.svg` | tên truy cập mang số hình, số ví dụ của MMDS ("Hình 5.15", "Ví dụ 5.13") không có trong ghi chú; "Ví dụ 5.13" không khớp Ví dụ 04.3 | `grep '<title' img/lec-04/*.svg` | đặt tên theo đối tượng ("Đồ thị bốn trang với tập chủ đề", "Trang danh mục và hai trang học phần") |
| nhẹ | `<title>` của `ho-tro-tu-khuyen.svg`, `ho-tro-khuyen-va-dich.svg`, `note-ho-tro-nut-cut.svg` (`exercises.md`) | nhãn "(a)", "(c)", "(b)" theo MMDS 5.4.1, lệch số Bài tập 04.6, 04.7, 04.8 | `<title>` "(a) Chỉ tự liên kết", "(c) Khuyên và liên kết tới đích", "(b) Hỗ trợ không có cạnh ra" | bỏ nhãn chữ cái khỏi `<title>` |
| nhẹ | `exercises.md`, bảng "Mục tiêu và bài tập" | mục tiêu 2 và mục tiêu 6 không có bài trong tệp bài tập; deck dùng Bài tập 04.2 của ghi chú cho mục tiêu 2 và câu hỏi ôn cuối chương (câu 1) cho bài tập tổng hợp (T7) | dòng "2. Ghép véc-tơ chủ đề … \| 04.2 \| —" và "6. Chọn phương pháp … \| câu hỏi ôn cuối chương (câu 1) \| —" | thêm vào `exercises.md` một bài sách cho mục tiêu 6 (chọn phương pháp theo đầu ra), nếu MMDS Chương 5 có bài phù hợp, để bài tập tổng hợp của deck lấy từ đó |

| nhẹ | `exercises.md`, lời giải 04.6–04.8 (C1, vòng 2) | bốn cụm của recitation không có chung một thước đo; người đánh giá mạch 8 đề nghị trang "Bốn cụm, một thước đo" với hệ số $1/(1-g)$, nhưng `exercises.md` không có $g$ (NT3) | `nhan-xet-claude-storyboard-mach8-…-vong2.md`, mục 3; `s08-08` nay dùng bảng bốn cụm theo hệ số của $x$ | thêm vào lời giải 04.6–04.8 dòng "hệ số của $x$ bằng $1/(1-g)$, $g$ là phần điểm cụm giữ lại sau một vòng"; khi đó deck có thể thêm trang so sánh |
| nhẹ | `exercises.md`, đề 04.6(c) | đề không ghi $\beta=0{,}85$ nhưng lời giải dùng số này | đề 04.6(c) và lời giải | ghi $\beta=0{,}85$ ngay trong đề |
| nhẹ | `exercises.md`, Bài tập 04.9 (C2, vòng 2) | lời giải chỉ có dạng tổng quát; không bảng chạy tay với $n$ cụ thể | đề nghị của người đánh giá mạch 8: trang chạy tay $n=5$ | thêm bảng $h^t$, $a^t$ với $n=5$, $t=0,1,2,3$ vào lời giải; khi đó `s08-10` có thể thành trang chạy tay |
| nhẹ | ghi chú §4.3 (C3, vòng 2) | ghi chú nêu nút cụt làm rò điểm TrustRank nhưng không nêu cách bù (bù theo $v_T$ như PageRank theo chủ đề) | `s04-07` nêu cơ chế rò trên mặt trang | thêm một câu về cách bù chỗ rò theo $v_T$ sau Thuật toán 04.16 |
| nhẹ | ghi chú §6.4, đoạn sau Mệnh đề 04.29 (dòng 1395) | ghi chú viết mỗi vòng nhân sai số "khoảng $0{,}42$", nhưng hai cột $0{,}056$, $0{,}023$ của chính đoạn đó cho $0{,}41$ | tính lại: $0{,}05554\to0{,}02304$, tỷ số $0{,}4148$; $\lambda_2/\lambda_1\approx0{,}4174$ | viết "khoảng $0{,}41$, gần $\lambda_2/\lambda_1\approx0{,}417$"; `s06-10` đã dùng "×0,41" |

Không thấy sai số hay sai lập luận trong ghi chú khi tính lại (mục 9).

## 14. Điểm chờ điều phối viên hay tác giả

1. Ngân sách 71/72 và trung vị đo 30/30 (vòng 3): còn một trang giảng; mười ba trang đúng trần (mục 10) phải đo lại trên deck; trung vị không còn chỗ.
2. Câu hỏi của mạch 3 và 4 có lời giải ở trang kế, không dùng fragment.
3. Mạch 1 có 12 trang trong 15 phút: ba bài toán, mỗi bài hai trang; nếu thời gian không đủ, gộp `s01-10` và `s01-11`.
4. T4, T5 (mục 12, 13): chờ tác giả quyết có sửa Thuật toán 04.9 và §4.4 của ghi chú hay không; deck đã theo phương án mặc định.
5. T7: chờ tác giả quyết có thêm bài cho mục tiêu 6 vào `exercises.md` hay không; nếu có, bài tập tổng hợp `s07-04` đổi sang bài đó.
6. `figure.handrun-stack` dùng ở sáu trang (`s01-09`, `s01-11`, `s02-05`, `s04-06`, `s06-05`, `s06-06`): kiểm `lecture-course.css` đã có lớp này hay phải thêm theo lớp gốc `lecture-04` ở bước dựng deck.

## 15. Nhật ký

- 2026-12-23: tác tử viết storyboard (Opus 5.5, `high`) dựng mới toàn bộ tệp theo NT-DSFA-14, NT-DSFA-16, mẫu Bài 13 và mục III.1 của `prompt-mau-xay-dung-bai-giang.md`; ghi chú b4c07e7, bài tập a5b51ce; chạy `check_practice.py` (đạt) và tính lại độc lập các số ở mục 9; `no-ai-slop` chế độ Edit cho mặt trang và ghi chú diễn giả. Chưa vẽ hình, chưa qua cổng NT và Codex.
- 2026-12-23, vòng 2: sửa theo bảng phân loại vòng 1 đã duyệt (`lec04/phan-loai-sb-v1.md`, nguồn: `lec04/cong-storyboard.md` và tám báo cáo `nhan-xet-claude-storyboard-*-vong1.md`). Năm tác tử sửa mạch (general-purpose, Opus 5.5, `high`, mỗi tác tử một tệp phần trong `lec04/sb2/`: mạch 1; mạch 2–3; mạch 4–5; mạch 6; mạch 7–8) viết lại mục 6 theo bản giao việc `lec04/sb2/brief-sua-mach.md`; tác tử viết storyboard ghép (`merge.py`), sửa trang "Nội dung", ba chỗ PARA2/LINE20 (`s03-03`, `s04-09`, `s05-07`), đo lại toàn tệp (`dem.py`: trung vị 28, 0 trang vượt trần), kiểm lại các số đề xuất sai (`s01-09`, `s05-04`, `s05-06`) và viết lại mục 0–5, 7–16. `chk-sb-inl.py`: 0 công thức nội dòng nhiều quan hệ. Chưa vẽ hình; chờ vòng 2 của Codex.
- 2026-12-23, vòng 3 (sửa theo phân loại vòng 2): bảng `lec04/phan-loai-sb-v2.md` (62 dòng; nguồn chín báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong2.md`). Năm tác tử sửa mạch như vòng trước (general-purpose, Opus 5.5, `high`, tiếp tục bằng SendMessage, mỗi tác tử một tệp phần, không hai tác tử cùng một đoạn) sửa mục 6; tác tử viết storyboard ghép, rút một chữ ở `s01-08`, `s01-10`, `s02-02`, `s03-07`, cập nhật mục 0, 2, 5, 10, 13, 14 và thêm mục 17. Không thêm trang (71 + 12). `dem.py`: 75 trang đếm, trung vị 29, 0 trang vượt trần; `chk-sb-inl.py` 0 lỗi; PARA2/LINE20 0 lỗi; `git diff --check` sạch. Hai mục chờ tác giả theo mặc định: không trang $1/(1-g)$, không chạy tay $n=5$; C3 không lên trang. Chưa vẽ hình; chờ vòng 3 của Codex.
- 2026-12-23, vòng 4 (lượt sửa cuối sau vòng rà 3): theo chín báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`; điều phối viên dừng rà sau ba vòng (mạch 1 đạt; toàn bài 8,5–9; mạch 2–6: 8–9; mạch 7: 6–8; mạch 8: 7–7,5). Năm tác tử sửa mạch như trước (general-purpose, Opus 5.5, `high`, tiếp tục bằng SendMessage, bản giao việc `lec04/sb2/brief-vong3.md`) chỉ sửa nội dung, số, nhãn, câu khẳng định; không thêm trang, không đổi cấu trúc. Tác tử viết storyboard ghép, đổi dòng dẫn `s06-00` để nêu đầu ra (NT12), tách câu ở `s05-07` (PARA2), sửa bốn chỗ kế hoạch chung lệch mặt trang (báo cáo toàn bài §3.3), cập nhật mục 0, 2, 5, 10, 13, 14 và thêm mục 18, 19. `dem.py`: 75 trang đếm, trung vị 30, 0 trang vượt trần; `chk-sb-inl.py` 0; PARA2 0; `git diff --check` sạch. Đề xuất cấu trúc ở mục 18, chờ tác giả.

## 16. Phản hồi vòng 1

Theo thứ tự của bảng phân loại `lec04/phan-loai-sb-v1.md`. "Đã làm" kèm trang (ID mới); dòng bác bỏ không làm.

| # | Kết quả |
|---|---|
| 1 | đã làm: số đếm mỗi trang là số đo bằng bộ mô phỏng; trung vị 28, 0 trang vượt trần (mục 10) |
| 2 | đã làm: mục 11 chỉ còn hai ngoại lệ cấu trúc của học phần; không ngoại lệ mật độ, `STRANDFIG`, `INLINEREL`, fragment; trang "Tính đúng:" ≤ 40 |
| 3 | đã làm: không còn công thức nội dòng nhiều quan hệ ngoài bảng (`chk-sb-inl.py`: 0) |
| 4 | đã làm: Đầu vào, Đầu ra mỗi nhãn một dòng; `s01-05` 19 đơn vị; tách câu ở `s03-03`, `s04-09`, `s05-07` |
| 5 | đã làm: ghi chú diễn giả không còn "Mạch này …" và mã trang |
| 6 | đã làm: bỏ dòng nguồn ở `s02-10`, `s03-08`, `s04-11`, `s05-07`, `s06-11` |
| 7 | đã làm: `personalization`, `hits`, `ugc` chỉ còn ở ghi chú diễn giả |
| 8 | đã làm: "Mục tiêu học tập"; "Cài đặt PageRank theo chủ đề / TrustRank / HITS"; bỏ tiền tố "Định lý:/Mệnh đề:/Hệ quả:/Định nghĩa:/Phản ví dụ:"; tiêu đề `s08-04` 13 âm tiết |
| 9 | đã làm: `hinh-5-16-cum-thao-tung-slide.svg` (`s01-08`), `trustrank-truc-so-slide.svg` (`s04-10`); `g7-khoi-luong-rac` thay bằng `hai-truc-nguong-slide.svg` |
| 10 | đã làm: liên kết 2 → 4 "TrustRank là PageRank theo chủ đề với $S=T$" (mục 1) |
| 11 | đã làm: liên kết 1 → 2 ghi $8\cdot10^{18}$ byte |
| 12 | đã làm: `s04-10` và `s05-01` cùng phát biểu "ngưỡng 0,16 bắt cụm Y, P₁, P₂ và cả A, C" |
| 13 | đã làm: luận điểm bìa 19 âm tiết theo năm phương pháp; thêm dòng học phần, học kỳ, đơn vị |
| 14 | đã làm: `s01-02` $F$ hiển thị có nhãn (1)(2), legend ngắn; Ký hiệu có $d_j$, $\delta(r)$, bỏ $m$, $k$; 39/40 |
| 15 | không làm: bác bỏ |
| 16 | đã làm, có điều chỉnh: hình bản đồ chương ở `s01-04` đặt cạnh danh sách tám mạch (mục 12, điểm 15) |
| 17 | đã làm: hộp `s01-05` chép đúng câu hỏi trung tâm của ghi chú; quy mô xuống ghi chú diễn giả |
| 18 | đã làm: `s01-06` theo bản nháp M1 (ví dụ "jaguar", Đầu ra khớp §1.1); 39/40 |
| 19 | đã làm: `s01-07` hai nhóm cột; bỏ nhãn chỉ đường |
| 20 | đã làm: `s01-08` Đầu vào $T$, giới hạn, ví dụ mỗi vùng; 30/30 |
| 21 | đã làm: tiêu đề giữ thuật ngữ Việt; tiếng Anh trên nhãn hình `s01-08` |
| 22 | đã làm: `s01-09` ba dải nền như `s01-08` |
| 23 | đã làm: ba lượt bấm; dòng thế số có $\tfrac45$, ra $9/29$; legend gọi tên $r^*_{\mathrm C}$ và $p$ |
| 24 | đã làm: `s01-10` câu so với PageRank, Đầu vào, Đầu ra hai điểm, hình hai danh mục; 28/30 |
| 25 | đã làm: `s01-11` thêm hàng trung tâm ban đầu, ba fragment kèm hình chồng |
| 26 | đã làm: `s01-12` cột `Bài toán \| Hệ thống \| Vai trò trong hệ thống`; Pixie, Google Search, WTF; AltaVista, Yahoo!, NetworkX xuống ghi chú diễn giả (T8) |
| 27, 28 | không làm: bác bỏ |
| 29 | đã làm: câu dẫn `s02-00` một câu ≤ 25 âm tiết |
| 30 | đã làm: `s02-01` dòng $v_S$ thay chữ cũ, Trực quan ≤ 15; 39/40 |
| 31 | không làm: bác bỏ |
| 32 | đã làm: H1 `bon-trang-dich-chuyen-slide.svg` lớn ở `s02-03` (tô `\tA`, `\tB`), nhỏ ở `s02-05` |
| 33 | không làm: bác bỏ |
| 34, 35, 36 | đã làm: gộp hai trang thành `s02-02` (mệnh đề, chứng minh hiển thị, hệ quả $r^0=v$); câu hỏi chuyển sang ▶ `s02-05` |
| 37 | đã làm: `s02-03` hai công thức đặt cạnh nhau cùng H1 |
| 38 | đã làm: `s02-04` dòng Nhắc lại, khung "khác Bài 03" có nhãn chữ, dòng `<pre>` ≤ 40 ký tự |
| 39 | đã làm: ▶ `s02-05` H1 nhỏ, cột thay đổi, fragment cuối "B − C = 1/10", câu hỏi của mạch; 26/30 |
| 40 | đã làm: `s02-06` hai ý; số vòng sang trang chi phí |
| 41 | đã làm: `s02-07` bước duy trì nối (1)(2)(3); "Với $\tau>0$ và $\Delta\le\tau$"; 39/40 |
| 42 | đã làm: `s02-08` "Với mọi phân phối $v$ và $r^0$", legend vai trò, Trực quan |
| 43 | không làm: bác bỏ |
| 44 | đã làm: `s02-09` bộ nhớ "$16n$ cộng $v$", ba trường hợp số vòng, bỏ dòng Mô hình |
| 45 | đã làm, một phần: "tập chủ đề $S=\{\mathrm A\}$"; câu dự đoán không thêm (theo phân loại) |
| 46, 47 | đã làm: "tính trước"; `s03-01` hình ba phương án, hai giới hạn, việc ước tỷ số |
| 48 | đã làm: `s03-02` chuỗi chứng minh hiển thị, underbrace chỉ $S_1=\{\mathrm C\}$; không nhãn "Ý tưởng chứng minh." để giữ ≤ 40 |
| 49 | không làm: bác bỏ |
| 50 | đã làm: `s03-03` bảng hai quy tắc bù, câu hỏi ba phương án; 38/40 |
| 51 | đã làm: câu về thư viện ở ghi chú diễn giả `s03-04` |
| 52 | đã làm: `s03-04` cơ chế điểm kẹt ở C và bước "$\bar M$ chung" hỏng |
| 53 | đã làm: vòng tính trước không tên trong `<pre>` (T4) |
| 54 | đã làm theo mặc định T6: giữ $C$, "tập trang ứng viên $C$" |
| 55 | đã làm: `s03-05` hình hai pha |
| 56 | đã làm: ▶ `s03-06` hạng trong ngoặc, fragment "A đứng đầu khi trộn", kiểm $F_v$ hàng A $=3/10$; $c(2k-1)=12$ xuống ghi chú diễn giả |
| 57 | đã làm: `s03-07` số vào ô bảng, bỏ dòng Mô hình |
| 58 | đã làm: `s03-08` ghi thẳng $R[1]$ |
| 59 | đã làm: câu dẫn `s04-00` một câu ≤ 25 âm tiết |
| 60, 61 | đã làm: `s04-01` gộp định nghĩa và mệnh đề vào hình `cum-ba-nguon-slide.svg` có nhãn "giữ β²" |
| 62 | đã làm: `s04-02` thanh phân rã 0,104 / 0,127 / 0,079, legend ≤ 6 âm tiết, tô màu, giữ dòng thế số phân số |
| 63 | đã làm: `s04-03` nhãn hình thay dòng chữ và bảng đối chứng |
| 64 | đã làm: `s04-04` hình `tin-cay-bay-trang-slide.svg`, định nghĩa rút gọn |
| 65 | đã làm: `s04-05` bỏ dòng chi phí, thêm dòng tính đúng như Thuật toán 04.4 |
| 66 | đã làm: trang mới `s04-08` "Đánh giá TrustRank"; bất biến khoảng cách chỉ làm nhãn hình `s04-06` (T5) |
| 67 | đã làm: ▶ `s04-06` hình hiện dần năm lớp, nhãn cạnh; dòng dừng 74 vòng xuống ghi chú diễn giả |
| 68 | đã làm, một phần: `s04-07` hai ý trên mặt trang (kiểm $T\ne\varnothing$, nút cụt rò vào cụm 0,120); ý tập hạt giống xuống ghi chú diễn giả vì ba ý đo 52 |
| 69 | đã làm: `s04-09` công thức chồng có gạch, $x_\rho$ hiển thị, câu hỏi ba phương án; 38/40 |
| 70 | đã làm: `s04-10` lời giải, ngưỡng có đủ P₁, P₂, hình trục số bản `-slide` |
| 71, 72 | đã làm: câu dẫn và danh mục khóa `s05-00` |
| 73 | đã làm: trang mới `s05-01` với hình cột PageRank/TrustRank (T1) |
| 74, 75 | không làm: bác bỏ |
| 76 | đã làm: `s05-02` $s=(r^*-\rho)/r^*$, legend mới, Trực quan có $s<0$ |
| 77 | không làm: bác bỏ |
| 78 | đã làm: ▶ `s05-04` bảng chuyển vị năm cột, ba hàng; tỷ số của C bằng phân số $\tfrac75$ (không dùng 1,40) |
| 79 | đã làm: `s05-05` hình hai trục ngưỡng; Mệnh đề $\sum_ir^*_is_i=0$ một dòng |
| 80 | đã làm: `s05-06` nhãn "$s$ cũ / $s$ mới" với B −1,47 / 0,41; chỉ ghi $\rho_{\mathrm Y}$ |
| 81 | đã làm: `s05-07` ghi thẳng $r^*$ |
| 82 | đã làm: câu dẫn `s06-00` 19 âm tiết |
| 83 | đã làm: `s06-01` dùng `hinh-5-18-slide.svg`, tô hàng A và cột B trên ma trận, dãy $h$ không chia |
| 84 | đã làm: `s06-02` phép kiểm $La^*\to h^*$, nhãn (3) cho $N$; 39/40 |
| 85 | đã làm: nhãn bước khớp listing; "với mọi trang i"; dòng ≤ 40 ký tự |
| 86 | đã làm: câu hỏi về $h_{\mathrm C}$ ở ▶ `s06-05`, lời giải ở fragment cuối của ▶ `s06-06` |
| 87 | đã làm: ▶ `s06-05` khởi tạo thành hàng đầu, dòng mẫu A xuống ghi chú diễn giả, không hình; 39/40 (đã thay ở vòng 2, #57: nay có hình, 29/30) |
| 88 | đã làm: ▶ `s06-06` H2 hiện cùng hàng; 27/30 |
| 89 | đã làm: `s06-07` ba ý, lý do $N(cz)=N(z)$, không lập $LL^{\mathsf T}$ |
| 90 | đã làm: `s06-08` chuỗi duy trì đủ, dòng kiểm $(LL^{\mathsf T})^2\mathbf 1$; 35/40 |
| 91 | đã làm: `s06-09` $(\lambda_i/\lambda_1)^t$, $\nu^2-5\nu+1=0$, trường hợp biên đủ số |
| 92 | đã làm: `s06-10` hình sai số H3, bỏ cột "Số lần" và dòng Mô hình |
| 93 | đã làm: danh mục khóa `s07-00` |
| 94 | không làm: bác bỏ |
| 95 | đã làm: `s07-01` hàng khối lượng rác $\sum_ir^*_is_i=0$, Mệnh đề 04.14 ở hàng TrustRank, tên giả thiết thống nhất |
| 96 | đã làm: `s07-02` "Bảng tổng kết (tiếp)", chi phí mỗi vòng, bộ nhớ theo ghi chú |
| 97 | đã làm: `s07-03` bản đồ chương có lớp trả lời; dòng Y xuống ghi chú diễn giả |
| 98 | không làm: bác bỏ |
| 99 | đã làm: `s07-04` thêm "Lời giải:", `data-handrun="true"`; giữ câu ôn của ghi chú sau khi xét `exercises.md` (T7, mục 12) |
| 100 | đã làm: `s07-05` ba câu ≤ 12 từ, câu 2 theo $T=\{\mathrm B\}$ |
| 101 | đã làm: `s07-06` "Tài liệu tham khảo" đủ nguồn ứng dụng (Gupta 2013, Eksombatchai 2018, Google Search Central, NetworkX) cùng MMDS, Gyöngyi 2004, 2006, Kleinberg 1999; 60/60 |
| 102 | không làm: bác bỏ |
| 103 | đã làm: `s08-01`, `s08-03`, `s08-06` ≤ 60 |
| 104 | đã làm: `s08-02` 20, `s08-05` 20; mọi trang lời giải của mạch 8 ≤ 30 |
| T1–T8 | đã làm theo phương án mặc định; riêng T7 xét `exercises.md` trước, không bài nào tổng hợp được, nên giữ câu ôn (mục 12, điểm 13) |

## 17. Phản hồi vòng 2

Theo bảng `lec04/phan-loai-sb-v2.md`; số đếm là số đo của `dem.py` sau khi ghép.

| # | Kết quả |
|---|---|
| 1 | đã làm: `s07-03` bỏ lớp "chọn" và nhãn chi phí, thêm ba nhãn "vì sao cần" và năm nhãn ý tưởng, 22/30; `s07-04` ba ô lời giải thành fragment (`data-handrun="true"`, NT-DSFA-16(c)), mỗi ô kèm số lý do: $31\,000\ll1{,}3\cdot10^{12}$; $\rho_{\mathrm Y}\approx\rho_{\mathrm A}$, $s_{\mathrm Y}=0{,}53$, $s_{\mathrm A}=-0{,}40$; đồ thị con; 37/40 |
| 2 | đã làm: `s07-01` giả thiết "$r^*$, $\rho$ là phân phối" ở hàng khối lượng rác, HITS "$\psi_1$ của $LL^{\mathsf T}$"; $a^*$ xuống ghi chú diễn giả; 58/60 |
| 3 | đã làm: `s07-02` ô bảo đảm TrustRank "… không tăng $y_\rho$"; 58/60 |
| 4 | đã làm: `s07-05` kiểm với ghi chú ($4{,}99\cdot10^{12}$ và $3{,}79\cdot10^{12}$, tiết kiệm $\approx1{,}2\cdot10^{12}$); mục tiêu 1, 4, 6; 39/40 |
| 5 | đã làm: danh mục khóa `s07-00` có "bản đồ chương" |
| 6 | không làm: bác bỏ |
| 7 | đã làm: `s08-01` nhãn nút "trang đích y", "trang hỗ trợ p"; $b$ lên dòng câu hỏi; 55/60 |
| 8 | đã làm: ba hình lời giải mới ở `s08-02` (26/30), `s08-04` (18/30), `s08-07` (27/30); dòng Trực quan theo lời giải của `exercises.md` |
| 9 | đã làm: `s08-03` Nhắc lại có ba nhãn `\underbrace{}_{(k)}` và `.formula-legend`; 59/60 |
| 10 | đã làm: `s08-08` bảng đủ bốn cụm (dạng đơn giản, khuyên và về đích, không liên kết ra, chỉ khuyên), 31/40; `s08-05` ghi "$\beta=0{,}85$, tức $\tfrac{17}{20}$", 22/40 |
| 11 | đã làm: `s08-10` lý do bằng đích chung; Bổ đề 04.27 $h^t=N(2^t,1,\dots,1,0)$; 25/40 |
| 12 | không làm: chờ tác giả, theo mặc định (C2); đề xuất bảng $n=5$ cho `exercises.md` ở mục 13 |
| 13 | đã làm: `s08-11` bảng $n=1$ ($\lambda_1=1$), $n=2$, $n\ge3$; "$n\ge2$" trước Định lý 04.28; định nghĩa $e_1$; dòng Kết luận; 38/40 |
| 14 | không làm: chờ tác giả, theo mặc định (C1); thay bằng bảng bốn cụm (#10) và nhãn trên hình lời giải (#8); đề xuất $1/(1-g)$ cho `exercises.md` ở mục 13 |
| 15 | đã làm: `s01-09` dòng "Kiểm hàng Y của $r^*=F(r^*)$:"; lớp 2 ghi 19/203, 31/203; lớp 3 ba mũi tên "1/35", "dịch chuyển vào cụm"; 25/30 |
| 16 | đã làm: `s01-07` nhãn "về S = {B, D}", "ngoài S"; 22/30 |
| 17 | đã làm, có điều chỉnh: `s01-05` ba câu con rút còn "Điểm theo chủ đề?", "Điểm chống rác?", "Hai điểm mỗi trang?" để trung vị ≤ 30; câu đầy đủ ở ghi chú diễn giả; 30/40 |
| 18 | đã làm: `s01-08` tiêu đề theo §1.2, nhãn "liên kết rác"; "(link spam)" xuống ghi chú diễn giả; Đầu ra thêm thứ tự rà soát; 29/30 |
| 19 | đã làm, một phần: `s01-06` đổi tiêu đề, thêm mốc 8 GB vào công thức; vế "mỗi véc-tơ một lần lặp trên cả đồ thị" đo 47/40 nên ở ghi chú diễn giả; 38/40 |
| 20 | đã làm: "tách hai vai trò" (`s01-04`), Đầu vào mới (`s01-10`, 28/30), "vòng 1" và bảng thêm cột "Cách tính" vì CELL6 (`s01-11`, 30/30) |
| 21 | đã làm: `s01-12` ba ô vai trò ≤ 6 chữ; Pixie, Google, WTF; không `ugc`; 36/40 |
| 22 | đã làm: ▶ `s02-05` hàng PageRank chung; câu dẫn `s02-00` "lên đầu"; 29/30 |
| 23 | đã làm: `s02-01` nhãn $\mathrm A\to\mathrm B$, $\mathrm D\to\mathrm B$, (2), (3) |
| 24 | đã làm: ▶ `s02-05` hình chồng ba lớp (fragment 1, 2, 5), ô "> τ", $\delta=0$ |
| 25 | đã làm: `s02-07` "$\Delta\le\tau$ thì sai số $\le\frac{\beta}{1-\beta}\tau$"; `s02-08` hiển thị "≤ 2" và "⇒ 4τ" |
| 26 | đã làm: `s02-02` ý cơ chế xuống ghi chú diễn giả; 29/40 |
| 27 | đã làm: `s02-04` hai khung |
| 28 | đã làm: `s02-09` câu nối "Mỗi truy vấn:"; "người dùng chờ" ở ghi chú diễn giả |
| 29 | đã làm: `s02-06` ba lỗi, mỗi lỗi một hậu quả |
| 30 | đã làm: nhãn "×1/3", "×1/2", "×1", "+1/10" trên `bon-trang-dich-chuyen-slide.svg` |
| 31, 32 | đã làm: `s03-02` tiêu đề theo quy ước, nhãn $\forall q$, $\times w_q$; hình mới `nhom-nguoi-luot-slide.svg` thay dòng Trực quan; 27/30 |
| 33 | đã làm: `s03-04`; 39/40 |
| 34 | đã làm: `s03-03` trộn ghi bằng $w$; 38/40 |
| 35, 36 | đã làm: nhãn "k = 16 chủ đề", "từ trang vừa xem", "bù đều", "đều trên S_q" (`s03-01`, `s03-05`); ▶ `s03-06` 36/40 |
| 37 | đã làm: `s03-07` dòng "Ô ?" thay bằng hình `ba-phuong-an-dien-slide.svg`; 29/30 |
| 38 | đã làm: `s03-08`; 26/60 |
| 39–43 | đã làm: câu dẫn `s04-00`; `s04-02` thanh có "x: 0,037", "×25/9", thanh mờ "A: 0,103" (28/30); `s04-01`, `s04-03` nhãn mới (28/30); `s04-04` "mất (2), (3)", "ngoài T" (28/30); `s04-05` không chép vòng lặp của hàm con (33/40) |
| 44 | đã làm: ▶ `s04-06` nhãn cạnh "×⅘·½" hiện trước hàng dùng nó; hàng "74 (dừng)", ô "$\Delta_{73}<10^{-8}$" (gói mã: $\Delta_{73}\approx9{,}6\cdot10^{-9}$); 25/30 |
| 45 | đã làm: `s04-07` cơ chế rò của nút cụt lên trang; cách bù (C3) không lên, đề xuất ở mục 13; 39/40 |
| 46 | đã làm: `s04-08` "$K_\varepsilon=86$ mọi $T$ / 74 vòng", thời gian "$n+K(5n+\ell)$"; 39/40 |
| 47 | đã làm: `s04-09` lời giải theo gói mã (thêm D → Y: $y_\rho$ từ 0,146 lên 0,239; thêm trang hỗ trợ: $y_\rho$ không đổi), số không lên trang; 37/40 |
| 48 | đã làm, có điều chỉnh: `s04-10` nhãn "sát nhau" thay "hơn 0,001", vì hiệu đúng là $29/37845\approx0{,}0008$; 26/30 |
| 49–54 | đã làm: `s05-01` "tập T", "nhận thêm từ T" (26/30); `s05-02` 36/40; `s05-03` 39/40; ▶ `s05-04` thêm hàng nhóm "cụm" không phải fragment (39/40); `s05-05` cùng tỷ lệ với trục số TrustRank, bỏ vế "A, C không còn bị bắt nhầm" vì nhãn hình mang (25/30); `s05-06` "trỏ tới rác", "có bình luận", "tin cậy qua A", "vẫn bắt, yếu" (27/30); `s05-07` bỏ "như Bài tập 04.3" (25/60) |
| 55 | đã làm: `s06-01` dòng tỷ số $h_{\mathrm B}/h_{\mathrm A}$, $h_{\mathrm D}/h_{\mathrm A}$, hình tĩnh `hinh-5-18-hang-cot-slide.svg`; 24/30 |
| 56 | đã làm, một phần: `s06-02` nhãn $a^*_{\mathrm A}$, $h^*_{\mathrm A}$; câu Trực quan mới đo 43/40 nên giữ câu cũ; 39/40 |
| 57 | đã làm: ▶ `s06-05` hình `nam-trang-hits-vong1-slide.svg` (lớp 0–4, 4 fragment); *đo thay đổi* và $\tau$ sang `s06-06`; tiêu đề cột ghi tên trang bằng KaTeX; 29/30 |
| 58 | đã làm: ▶ `s06-06` $\Delta_0$, $\Delta_1$ dạng max, "5/3", lớp "h = 1/29", "không chia"; 6 fragment; 25/30 |
| 59 | đã làm: `s06-07` ý nút cụt thay ý $LL^{\mathsf T}$ (40/40); `s06-08` ma trận $LL^{\mathsf T}$ và tổng hàng, $t\ge0$, *kết thúc* "HITS lặp lũy thừa trên $LL^{\mathsf T}$, không lập $LL^{\mathsf T}$" (40/40) |
| 60 | đã làm: `s06-09` khai triển $\mathbf 1=\sum\gamma_i\psi_i$ có nhãn, đường tới $\nu^2-5\nu+1=0$; bỏ vế $a^t$; $h^*$ xuống ghi chú diễn giả; 39/40 |
| 61 | đã làm: `s06-10` "gấp đôi PageRank" xuống ghi chú diễn giả (trên mặt trang đo 33/30); 30/30 |
| 62 | đã làm: `s06-03` hình mới `dong-gop-hits-slide.svg`, nút $k$, "một vòng: k → j → i"; 23/30 |
| C3 | không lên trang, theo mặc định; đề xuất sửa ghi chú §4.3 ở mục 13 |

## 18. Đề xuất vòng 3 chưa làm (cho tác giả)

Các đề xuất cấu trúc của vòng rà 3: lượt sửa cuối không thêm trang, không đổi thứ tự hay cấu trúc, nên giữ lại để tác giả quyết.

| Nguồn | Trang | Đề xuất | Lý do để tác giả quyết |
|---|---|---|---|
| TB §4 đề xuất 2 | `s03-03`, `s03-04` | gộp hai trang phản ví dụ thành một trang có hình "Bù nút cụt phải chia đều" (mạch 3 bớt một trang, 71 → 70) | vòng rút gọn của cải tiến đang dài 8 trang nội dung; `s03-04` đã có hình `nguoi-ket-o-c-slide.svg` và 22/30, nên gộp khả thi |
| TB §4 đề xuất 2 | ▶ `s03-06` | chuyển câu hỏi của mạch 3 sang trang chạy tay: "trang nào đứng đầu khi trộn?" ((a) C; (b) B, D; (c) A) | câu hỏi hiện ở `s03-03` hỏi trên nhánh phụ (đồ thị khác, $\beta$ khác); đổi kéo theo mục 0 điểm 8 và mục 8 |
| M7 §4.1 | `s07-01`–`s07-04` | đổi thứ tự mạch 7: Vấn đề trung tâm, bài tập chọn phương pháp, rồi hai bảng tổng kết | sinh viên thấy câu hỏi trước 116 đơn vị ký hiệu; NT15 nêu khung theo thứ tự bảng kết quả, bảng thuật toán, vấn đề trung tâm, nên cần tác giả quyết |
| M7 §4.6 | `s07-06` | thêm Blum, Hopcroft, Kannan (nguồn chứng minh Định lý 04.28) | trang đang 60/60; phải bỏ một dòng khác |
| M8 §4.1–§4.2 (C1, vòng 2) | `s08-05`, `s08-08` | trang "Bốn cụm, một thước đo" với $g$ và $1/(1-g)$ | `exercises.md` chưa có $g$ (NT3); đề xuất sửa `exercises.md` ở mục 13 |
| M8 §4.3 (C2, vòng 2) | `s08-10` | trang chạy tay $n=5$, bốn fragment | lời giải trong `exercises.md` chỉ có dạng tổng quát; đề xuất ở mục 13 |
| M1 trình tự | mạch 1 | ghi rõ mạch giới thiệu không có bài tập cuối mạch (miễn bước 10) và `s01-07` xem trước ý tưởng của mạch 2 là có chủ ý | chỉ là ghi chép, cần tác giả xác nhận cách đọc NT-DSFA-14 cho mạch mở đầu |
| M1 | `s01-04` | chụp thử 1280 × 720 khi dựng deck để xem cột trái (danh sách tám mạch, 55/60) có tràn không | không kiểm được ở bước storyboard |

## 19. Phản hồi vòng 3

Nguồn: M1–M8 là báo cáo mạch, TB là báo cáo toàn bài; số đếm đo bằng `dem.py` sau khi ghép.

| Nguồn | Trang | Kết quả |
|---|---|---|
| M1-1 | `s01-02` | không làm: chú thích "(2) … sẽ đổi nơi đến" là câu chỉ đường, trùng v1 #15 đã bác |
| M1-2 | `s01-08` | đã làm: nhãn "liên kết rác (link spam)"; tiêu đề giữ tiếng Việt (v1 #21); 29/30 |
| M1-3 | `s01-09` | đã làm: lớp 3 bảy mũi tên "1/35", "cụm hứng 3/35"; dòng thế số thêm $\approx0{,}310$; 25/30 |
| M1-4, TB-10 | `s01-12` | đã làm, có điều chỉnh: ô WTF "uy tín: tài khoản gợi ý" thay "trung tâm: vòng tin cậy", để ô nói hệ thống gợi ý gì; vòng tin cậy ở ghi chú diễn giả; 39/40 |
| M1-5, M1-6 | `s01-11`, `s01-10` | đã làm: "góc trái: trung tâm", "góc phải: uy tín", "= số cạnh vào"; "ít nội dung riêng" |
| M1-7 | mạch 1 | đã làm: ghi chú diễn giả thêm "C có bậc ra 2" và ba câu tự kiểm tra của §1 |
| M1 | `s01-05` | đã làm: ba câu con đánh số theo ba cột của bản đồ |
| M2-Đ1, TB-1, TB-4 | `s02-05`, `s02-08` | đã làm: chỉ số $\Delta$ thống nhất; underbrace $\Delta_1\,(t=2)$; $\frac{\beta}{1-\beta}=\beta+\beta^2+\dots$, legend "cộng các vòng sau"; hình H2 tùy chọn không làm (trần 30) |
| M2-Đ2 | `s02-07` | đã làm: "dừng khi Δ ≤ τ; Δ = 0 cho r = r*_v"; 40/40 |
| M2-Đ3 | `s02-02` | đã làm, rút gọn: "Mỗi trang, cả nút cụt (2), gửi đi β phần điểm."; 31/40 |
| M2-Đ4, Đ5, Đ8 | `s02-01`, `s02-05`, `s02-06` | đã làm |
| M2-Đ6, TB-6 | `s02-09` | đã làm: tốt nhất / xấu nhất / thường gặp có nhãn; bỏ "tùy S"; 40/40 |
| M2-Đ7 | `s02-04` | một phần: dòng $\Delta$ sửa; dòng gọi hàm không đổi vì dài 42 ký tự (> 40) |
| M3-Q1–Q8, TB-2 (nhãn) | `s03-00`–`s03-07` | đã làm: "$\bar M$ chung" ở legend (3) của `s03-02` (chữ Việt không vào `\underbrace`); hình mới `nguoi-ket-o-c-slide.svg` ở `s03-04` (22/30); ▶ `s03-06` bảng $R$ hiện sẵn, bảng $g$ dùng `tr.fragment`; các số 8/175, 0,257 / 0,281 / 0,181 / 0,321 / 0,226, 39/470 đã kiểm |
| TB-2 (cấu trúc) | `s03-03`, `s03-04`, `s03-06` | không làm: mục 18 |
| TB-1, M4-P4 | ▶ `s04-06` | đã làm: cột cuối $\lVert\rho^t-\rho^{t-1}\rVert_1$: "—", $\tfrac45$, $\tfrac4{25}$, $\tfrac{16}{125}$; hàng 74 "$<10^{-8}$"; 25/30 |
| TB-3 | `s04-01`, `s04-02` | đã làm: $x/(1-\beta^2)=x+\beta^2x+\beta^4x+\dots$; thanh khúc 0,037 / 0,024 / 0,015 (tổng 0,104); "mỗi vòng giữ β²", "giữ β² = 0,64" |
| TB-6, M4-P3 | `s04-08` | đã làm: "tốt nhất 1; ví dụ 74; xấu nhất 86" (tốt nhất kiểm bằng gói mã); 40/40 |
| M4-P1, TB-12 | `s04-10` | đã làm: "không theo m", mốc $x_\rho$: 0,052 với "×25/9"; vế giả thiết của TB-12 thành nhãn hình "T không trỏ vào cụm"; 30/30 |
| M4-P2, M4-P5 | `s04-09`, `s04-01`, `s04-03`, `s04-04` | đã làm; dòng $\beta mb/(1-\beta^2)$ tùy chọn ở `s04-02` không làm (đã ba công thức hiển thị) |
| M5-P1–P4, TB-11 | `s05-00`–`s05-07` | đã làm: legend (1) "PageRank trừ TrustRank"; "s > 0" trên `s05-01`; hệ quả "s ≠ 0 thì luôn …" vì $T=V$ cho $s=0$; `s05-07` câu đề tách thành một câu (PARA2) |
| TB-9 | `s06-00` | đã làm, có điều chỉnh: "Ba phương pháp trước cho mỗi trang một điểm; HITS cho mỗi trang hai: trung tâm và uy tín." (nêu đầu ra, NT12) |
| M6 | `s06-01`–`s06-03` | đã làm: tỷ số tới 0,358 và 0,717; $\lim_{t\to\infty}(a^t,h^t)$, $N(cz)=N(z)$ hiển thị; "giữ tổng bằng 1", "k, i cùng trỏ j", "$h_k$ tới $h_i$"; nhãn chữ Việt trong `\text{}` không làm (NT32) |
| M6, TB-8 | ▶ `s06-05`, ▶ `s06-06` | đã làm: "+1/2", phương án (c) "giữ nguyên", "h¹ = (6,3,1,4,0)/6"; hàng $h^1$ hiện sẵn mang $\Delta_0$, lớp 0, "+1/10" |
| TB-7 | `s06-08` | đã làm: *kết thúc* "trả bước $t$ của lặp lũy thừa trên $LL^{\mathsf T}$"; "không lập" xuống ghi chú diễn giả; 40/40 |
| M6, TB-5 | `s06-09` | đã làm: $\lambda_2=2$ suy từ vết khối A, B, D; $139/29\approx\lambda_1$ (kiểm bằng numpy) |
| M6, TB-3.2 | `s06-10` | đã làm: $K(8n+2\ell)$, hệ số sai số hiển thị; "Tốt khi …, xấu khi …"; "×0,41" (tính lại 0,4148; đề xuất sửa ghi chú ở mục 13) |
| M6 tùy chọn | `s06-11` | không làm: thêm 12 đơn vị, đẩy trung vị |
| M7-4.2, TB-13 | `s07-03` | đã làm: câu hỏi chép đúng `s01-05`; mũi tên gọi, ký hiệu cạnh ô, "dịch chuyển đều", "bù chia đều", "ghép cần:"; 30/30 |
| M7-4.3, TB-13 | `s07-01` | đã làm: hàng "cụm thao túng" gộp hai công thức, Y: $0{,}310\to0{,}146$; $s_i=1-\rho_i/r^*_i$; "bù nút cụt chia đều"; 54/60 |
| M7-4.4 | `s07-02` | đã làm; bộ nhớ của $v$ xuống ghi chú diễn giả; 60/60 |
| M7-4.5 | `s07-04` | đã làm, rút: hàng (c) "cho truy vấn", "$h$: trang trung tâm"; bỏ "$w$ dồn vào «thể thao»" để vừa trần; fragment trên `td` ghi ở mục 2; 39/40 |
| M7-4.5, 4.6 | `s07-05`, `s07-06` | `s07-05` đã làm (ghi chú diễn giả so với gọi hai lần, $K(4n+\ell)$); `s07-06` không làm: mục 18 |
| M7-4.1 | mạch 7 | không làm: mục 18 |
| M8-4.3, §5 | `s08-00`, `s08-03`, `s08-04`, `s08-07`–`s08-11` | đã làm: `s08-04` tách hệ số của $y$ với `\underbrace` (1)–(3); "với $m\le n-1$" ở `s08-08`; "Nhắc lại:" $N$ và hai lượt ở `s08-10`; hình mới `chuoi-co-khuyen-slide.svg` (`s08-09`); `s08-11` 40/40 |
| M8-4.4 | `s08-02`, `s08-04` | đã làm: mũi tên "b" vào cả trang đích |
| M8-4.1, 4.2, 4.3 (chạy tay) | `s08-05`, `s08-08`, `s08-10` | không làm: chờ tác giả (v2 #12, #14), mục 18 |
| TB §3.3 | mục 0, 5, 8, 16 | đã làm: câu hỏi mạch 4 "cách nào tăng được $y_\rho$" ở mục 0 và mục 8; hàng `hinh-5-18-slide.svg` ở mục 5; câu hỏi trung tâm ở đầu mục 0; dòng #87 của mục 16 ghi đã thay |
