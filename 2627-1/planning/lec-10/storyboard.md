# Storyboard Bài 10 — Nén dữ liệu không mất thông tin (dựng lại theo NT-DSFA-14, NT-DSFA-16)

Tệp này thay toàn bộ storyboard cũ của Bài 10 (bản cũ còn trong lịch sử git). Deck dựng lại toàn bộ, `data-slide-id` mới dạng `lec10-sKK-mm` (NT-DSFA-16 g); deck cũ và storyboard cũ chỉ được tham khảo về hình và ý.

- **Deck:** `2627-1/lecture-10-nen-du-lieu-khong-mat-thong-tin.html` (giữ tên tệp; dựng lại toàn bộ nội dung).
- **Nguồn nội dung (P1):** `materials/lec-10/lecture-note.md` (bản đã commit 2615e9b, đánh số lại ở 10.26, 10.28, 10.37, 10.40, 10.41); `materials/lec-10/exercises.md` (1985b98, Bài tập 10.8–10.19); gói thực hành `materials/lec-10/code/` (d3e7583: `huffman.py`, `huffman_thich_nghi.py`, `ma_so_hoc.py`, `ma_so_nguyen.py`, `du_lieu.py`, `bo_dem.py`, `check_practice.py`). Sách: Nelson và Gailly, *The Data Compression Book*, ấn bản 2 (NG), Chương 2–5; CMU 15-499 *Data Compression* phần 1–2 và Assignment 1a (CMU-A1); Stanford EE398A bài 1, bài 3; Witten, Neal, Cleary (1987); Knuth (1985). Khi ghi chú khác `outline.md`, dùng ghi chú (mục 12): Thuật toán 10.26 là cả bộ mã thích nghi, Mệnh đề 10.28 là chi phí của nó, Thuật toán 10.37 gồm mã hóa và giải mã nguyên, Mệnh đề 10.40 là đồng bộ, Mệnh đề 10.41 là chi phí.
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-6 … NT-DSFA-16 (đặc biệt NT-DSFA-14: trình tự mười bước, bố cục mạch, listing, chạy tay bằng `fragment`, "Mật độ trang listing"; NT-DSFA-16: trần 72 + 14, trang tính đúng trần 50, fragment ở mạch mở đầu và Tổng kết), VP-DSFA-1, -4, -6, -8, -9, -10, GC-DSFA-9; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25.
- **Kế hoạch gốc:** `planning/lec-10/outline.md` §1, §2, §4.1–§4.2, §5, §6.1, §11.3 (dàn ý dựng lại 2026-12-23). Chỗ storyboard lệch dàn ý ghi ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả. Mọi số đã tính lại: gói mã chạy `check_practice.py` ("Mọi phép kiểm của Bài 10 đều đạt.") cùng phép tính bổ sung ở mục 9.

## 0. Tóm tắt quyết định

1. **Bảy mạch theo bố cục NT-DSFA-14** (hai bài toán): 1 Mở đầu (khung NT11 cộng bước 1–4 của hai bài toán, ghi chú §1); 2 Mã tiền tố tối ưu: thuật toán Huffman; 3 Huffman thích nghi; 4 Mã cả thông điệp: mã số học; 5 Mã số học với thanh ghi hữu hạn; 6 Tổng kết; 7 Bài tập trên lớp. Tên mạch 2–5 trùng tên mục `##` 2–5 của ghi chú (NT2, NT10); tên mạch 1 trên trang "Nội dung" là tên mục `##` 1: "Nén không mất thông tin: mô hình, bộ mã và hai bài toán".
2. **Số trang: 72 + 14** (đúng trần 72 + 14 của NT-DSFA-16 a; trang ▶ của thông điệp a gộp vào `s03-08` theo quyết định của điều phối viên). Mạch 1: 14; mạch 2: 14; mạch 3: 13; mạch 4: 12; mạch 5: 11; mạch 6: 8; recitation 14. Vòng rà 1: trang thứ 72 là `s03-03` (Định lý 10.22 hai chiều); mạch 5 bỏ trang cài đặt riêng, điểm cài đặt chia vào `s05-03`, `s05-05`, `s05-09`; mạch 6 thêm `s06-03` (bốn thuật toán và cách chọn). Dàn ý §4.2 dự kiến 11, 15, 12, 12, 11, 5 (66) và 13 trang recitation; chỗ lệch và lý do ở mục 12.1.
3. **Bài toán, thuật toán chính, cải tiến (NT-DSFA-16 d):**
   - bài toán mã tiền tố tối ưu (Định nghĩa 10.6): tính chất Mệnh đề 10.9, Định lý 10.11 (Kraft), 10.12 (cận dưới entropy), 10.13 (độ dài Shannon); thuật toán chính HUFFMAN (VUN-HEAP, LẤY-ĐỈNH, GHÉP, ĐẨY-VÀO, ĐỘ-SÂU-LÁ, DỰNG-MÃ; Thuật toán 10.14), vòng đầy đủ ở mạch 2; cải tiến Huffman thích nghi (CẬP-NHẬT-CÂY, NÚT-CUỐI-KHỐI, ĐỔI-NÚT của Thuật toán 10.23; THÊM-LÁ, CO-VÀ-DỰNG-LẠI, MÃ-HÓA-THÍCH-NGHI, GIẢI-MÃ-THÍCH-NGHI của Thuật toán 10.26), vòng gần đủ (ngoại lệ của vòng rút gọn: mục tiêu 4 cần chứng minh; vòng rà 2) có định lý (Định lý 10.22, 10.25, Mệnh đề 10.27, 10.28);
   - bài toán mã cả thông điệp (Định nghĩa 10.8): tính chất là giới hạn một bit mỗi ký hiệu của mọi mã ký hiệu (đoạn cuối §3) và Mệnh đề 10.31; thuật toán chính mã số học với số thực (THU-HẸP, CHỌN-ĐIỂM, MÃ-HÓA-SỐ-HỌC, TÌM-KÝ-HIỆU, GIẢI-MÃ-SỐ-HỌC; Thuật toán 10.32), vòng đầy đủ ở mạch 4; cải tiến mã số học nguyên (THU-HẸP-NGUYÊN, PHÁT-BIT, CHUẨN-HÓA, KẾT-THÚC-DÒNG, MÃ-HÓA-NGUYÊN, TÌM-SỐ-ĐẾM, GIẢI-MÃ-NGUYÊN; Thuật toán 10.37), vòng rút gọn có định lý (Bổ đề 10.38, 10.39, Mệnh đề 10.40, 10.41).
4. **Listing (NT-DSFA-14 bước 6):** sáu trang listing (`s02-09`, `s03-05`, `s03-08`, `s04-05`, `s05-03`, `s05-05`), tên thủ tục viết hoa trùng khối thuật toán của ghi chú; tên hàm Python của gói ở ghi chú diễn giả (mục 4). Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`, cỡ chữ của khung, không thu nhỏ; nhãn bước in nghiêng của ghi chú (GC29: *lấy hai đỉnh*, *ghép*, *đẩy vào*, *tìm cuối khối*, *đổi*, *tăng*, *lên cha*, *dời*, *tách #1*, *co*, *đánh số lá*, *dựng lại*, *phát*, *cập nhật*, *đọc từ mã*, *ký hiệu*, *thu hẹp*, *tìm ký hiệu*, *dừng*, *đưa về [0;1)*, *nửa dưới*, *nửa trên*, *khoảng giữa*, *nhân đôi*, *tìm số đếm*, *chuẩn hóa*) đứng đầu dòng trong `<pre>`, để fragment của trang chạy tay gọi cùng tên.
5. **Ví dụ chạy tay (▶):** bảy trang, mỗi trang ngay sau listing của nó hay ngay sau trang ▶ trước cùng ví dụ: `s02-10` (Ví dụ 10.8), `s03-06`, `s03-07` (Ví dụ 10.12, 10.13), `s04-06`, `s04-07` (Ví dụ 10.17), `s05-04`, `s05-06` (Ví dụ 10.20 và đoạn giải mã sau nó). Các trang này mang `data-handrun="true"`; ngoài chúng, fragment chỉ ở mạch 1 (`s01-06`) và mạch 6 (`s06-05`, lời giải bài tập tổng hợp theo hàng) theo NT-DSFA-16 c. Vòng rà 3: `s02-10` bảy lượt ("Lời giải:" cùng lớp 3), `s03-06` sáu lượt, `s06-05` năm lượt; `s01-07` vẽ tĩnh bốn ngoặc đọc dòng bit.
6. **Một ví dụ tính tay mỗi mạch (NT23):** mạch 1 tệp A–E (Ví dụ 10.1, 10.4: bảng tự thông tin ở `s01-12`); mạch 2 tệp A–E (Kraft, độ dài Shannon, chạy Huffman, phép đổi chỗ đều trên A–E); mạch 3 cây A1, B2, C2, D2, E10 (Ví dụ 10.11–10.13); mạch 4 bảy chữ A và `EOS` (Ví dụ 10.5, 10.17, 10.18); mạch 5 cbb (Ví dụ 10.20). Ví dụ khác chỉ để lại một dòng kết quả hay nằm ở ghi chú diễn giả (BILL GATES, Ví dụ 10.14, 10.15, 10.19). Thông điệp một byte `a` cho listing của Thuật toán 10.26 (cây A–E không có ký hiệu mới) chỉ là một dòng kết quả trên `s03-08`, vết ở ghi chú diễn giả (quyết định của điều phối viên sau cổng).
7. **Cài đặt (bước 7):** ba trang "điểm cần lưu ý" (`s02-11`, `s03-09`, `s04-08`); mạch 5 là vòng rút gọn, điểm cài đặt nằm ở "Đầu vào:" `s05-03`, "Lưu ý:" và listing `s05-05`, dòng "Mô hình:" `s05-09` (vòng rà 1), lấy từ ghi chú và mã gói; không mã Python trên mặt trang (NT-DSFA-16 e). Ở mạch 2, phép đổi chỗ và phép co (`s02-07`) là tính chất đứng trước ý tưởng (vòng rà 1: nó là lý do ghép hai nút nhẹ nhất); cài đặt và chi phí chung một trang (`s02-11`, có dòng "Mô hình:") đứng trước tính đúng (`s02-12`): chi phí $O(k\log k)$ đọc thẳng từ listing, còn chứng minh tối ưu dùng hai công cụ của `s02-07`, nên tính đúng đứng ngay trước bài tập; mạch 3–5 giữ thứ tự cài đặt, tính đúng, chi phí.
8. **Ứng dụng (bước 3):** mỗi bài toán một bảng ngay sau ví dụ của nó: `s01-11` cho mã tiền tố (DEFLATE của RFC 1951, HPACK của RFC 7541, `pack(1)` của illumos, `compact(1)` của 4.2BSD), `s01-14` cho mã cả thông điệp (LZMA/xz, AV1); nguồn ở ghi chú diễn giả của trang đó và của trang "Tài liệu tham khảo" (`s06-07`). Không số liệu hiệu năng. Tình huống 10.1–10.3 của ghi chú ở ghi chú diễn giả `s04-01`, `s01-11` và `s03-09`.
9. **Câu hỏi của mạch (NT33):** mạch 1 `s01-06` (lời giải ở fragment); mạch 2 `s02-10` ▶; mạch 3 `s03-06` ▶; mạch 4 `s04-06` ▶; mạch 5 `s05-04` ▶ (mỗi câu là một bước chạy tay, lời giải ở fragment kế); mạch 6 `s06-05` (Bài tập 10.19, lời giải theo hàng); recitation mỗi bài một "Câu hỏi (Bài tập 10.k):". Câu hỏi mạch 4 hỏi bước CHỌN-ĐIỂM (`011011`, `011101` hay `011110`), không hỏi lại $\lambda$ đã in ở `s04-04` (cổng, phát hiện 8).
10. **Bài tập cuối mạch (bước 10):** 10.2 (`s02-13`), 10.5 (`s03-12`), 10.6 (`s04-11`), 10.7 (`s05-10`), mỗi bài có "Lời giải:" trên mặt trang; bài tập tổng hợp 10.19 (`s06-05`, lấy từ `exercises.md`; dòng bit của nó là dòng Bài tập 10.13 của recitation giải mã, móc nối có chủ ý theo vòng rà 2); bốn câu hỏi ôn cuối chương là trang tự kiểm tra `s06-06`; 10.1, 10.3, 10.4, 10.10, 10.15–10.18 ở bảng bài tập về nhà (`s06-07`); recitation 10.14, 10.9, 10.11, 10.8, 10.12, 10.13 (danh sách của `exercises.md` và bản giao việc; thứ tự theo mục của ghi chú).
11. **VP-DSFA-10, VP-DSFA-9:** tên tiếng Việt đứng trước, kể cả tiêu đề; tiếng Anh trong ngoặc ở lần đầu trên mặt trang (mục 3); "cấu trúc heap", không "đống". Giữ nguyên: tên riêng Huffman, Kraft, Shannon, Shannon–Fano; ký hiệu `ESCAPE`, `EOS`; tên định dạng, lệnh và trường (DEFLATE, HPACK, LZMA, xz, AV1, `pack(1)`, `compact(1)`, `Range`, `SymbolRange`); tên thanh ghi `low`, `high`, `range`, `code`, `count`.
12. **Hình (sau vòng rà 2):** 32 trang có hình, 31 hình, 55 tệp (vòng rà 2: H12 năm lớp, H31 thành chồng lớp chín lớp; H10, H11, H14, H15a, H15b, H16, H17, H18, H23, H24 sửa hay vẽ lại). Sau vòng rà 1: 45 tệp (mục 5: thêm H23–H31; H5, H6, H7, H8, H11, H17, H18, H21 vẽ lại). Bản trước vòng rà 1: 23 trang có hình (`s02-01` dùng lại H4); 22 hình mới trong `2627-1/img/lec-10/` (18 tệp `*-slide.svg`, gồm H22 tĩnh cho `s07-09`, và bốn chồng lớp `-run-k.svg`: H1 hai lớp, H7 năm, H11 bốn, H12 ba; tổng 32 tệp; H13 bỏ cùng trang ▶ của thông điệp a), đặc tả ở mục 5; chưa vẽ ở bước này. Hình của ghi chú (`note-*.svg`) giữ nguyên cho ghi chú (NT25). Hình của deck cũ (`*-trang-chieu.svg`, `ba-cach-doc-1011.svg`, `so-bit-a-e*.svg`, `cau-truc-bai-10.svg`, …) chỉ làm mẫu bố cục; nhãn dài hơn 5 âm tiết hay ký hiệu cũ nên vẽ lại; giữ hay xóa ở commit deck (mục 14).
13. **Mật độ (bộ đếm mô phỏng quy tắc `deck_lint.py`, mục 10):** sau vòng rà 3 như sau vòng rà 1 và 2, trung vị phần giảng 30 (34 trên 66 trang ≤ 30), cả deck 30 (40 trên 79), 0 trang vượt trần; chi tiết ở mục 10.
14. **Màu (NT32):** bốn đại lượng giữ màu cố định cả deck: `\tA` lượng tin, tự thông tin $I(x)$, $I(s)$ (số bit mô hình đòi); `\tB` độ dài từ mã $\ell_s$ (số bit bộ mã chi); `\tC` độ rộng khoảng $w$ (cả `range` của thanh ghi); `\tD` số bit chờ $m$. Chỉ tô khi trang có biểu diễn thứ hai của cùng đại lượng (hình, bảng, dòng thay số).
15. **Rà soát:** storyboard qua cổng NT của Claude, rồi vòng rà storyboard toàn bài và từng mạch bằng `codex_review.py` (Claude CLI khi Codex hết lượt), bảy tiêu chí và điều kiện dừng; `--ask` thêm yêu cầu kiểm trình tự NT-DSFA-14.

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi của mạch / trang trả lời |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Mở đầu (trang "Nội dung": "Nén không mất thông tin: mô hình, bộ mã và hai bài toán") | giới thiệu | bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm; giải mã duy nhất và câu hỏi `1011`; Mệnh đề 10.2; mô hình và bộ mã; bài toán mã tiền tố tối ưu, ví dụ bốn mã, ứng dụng; lượng tin và entropy; bài toán mã cả thông điệp, ví dụ bảy chữ A, ứng dụng | Bài 08 (Định nghĩa 08.1), Bài 09 (Định lý 09.27); số bit của $k$ giá trị; cấu trúc heap | hai bài toán có đầu vào, đầu ra, giới hạn; A–E: 312, 117, 102, 89, 87 bit so với $I(x)\approx85{,}25$; bảy chữ A: 8 bit so với $4{,}386$ | đặt câu hỏi: ghi tệp bằng ít bit nhất là bao nhiêu | mở đầu, Mục tiêu, Tiên quyết, §1.1–§1.4; `topic-01`, `-02` | — (bìa `s01-01`) | 14 | 17 | `1011` đọc được mấy cách (`s01-06`) / fragment của `s01-06` |
| 2 | Mã tiền tố tối ưu: thuật toán Huffman | thuật toán | tính chất (Mệnh đề 10.9, Định lý 10.11, 10.12 có ý tưởng chứng minh, 10.13 với DỰNG-MÃ; phép đổi chỗ và phép co); ý tưởng ghép từ dưới lên so với Shannon–Fano; listing, chạy tay, cài đặt; Định lý 10.18; Hệ quả 10.19 và Mệnh đề 10.20; Bài tập 10.2 | tệp A–E, bài toán mã tiền tố tối ưu, $I(x)$ | mã A 0, B 100, C 101, D 110, E 111 (87 bit), tối ưu; $H\le\bar\ell<H+1$; $O(k\log k)$, hai lượt đọc | trả lời bài toán thứ nhất: 87 bit, không mã tiền tố nào ít hơn | §2.1–§2.3; `topic-03` | `s02-00` | 14 | 28 | lượt 3: ghép cặp nào (`s02-10` ▶) / fragment của `s02-10` |
| 3 | Huffman thích nghi | thuật toán (cải tiến) | giới hạn của Huffman tĩnh (hai lượt, đầu mục); tính chất anh em (Định nghĩa 10.21; Định lý 10.22 hai chiều có ý tưởng chứng minh); ý tưởng tăng–đổi; listing, hai trang chạy tay; listing bộ mã thích nghi (thông điệp a một dòng kết quả); cài đặt; Định lý 10.25, Mệnh đề 10.27; Mệnh đề 10.28; Bài tập 10.5 | Huffman tĩnh đọc hai lần, đầu mục 256 hay $65\,536$ byte | một lượt, không đầu mục; cây Huffman sau mỗi ký hiệu; $O(k')$ mỗi ký hiệu | trả lời bài toán thứ nhất khi chỉ đọc được một lượt | §3.1–§3.3; `topic-04` | `s03-00` | 13 | 25 | A ở #1 đổi với nút nào (`s03-06` ▶) / fragment của `s03-06` |
| 4 | Mã cả thông điệp: mã số học | thuật toán | giới hạn một bit mỗi ký hiệu; khoảng chuỗi (Định nghĩa 10.30), Mệnh đề 10.31, 10.33; ý tưởng chọn điểm; listing, chạy tay mã hóa và giải mã; cài đặt; Định lý 10.34(a), (b); độ dài (Định lý 10.34(c), Hệ quả 10.35) và chi phí; Bài tập 10.6 | mã ký hiệu tốn $\ge n$ bit; bảy chữ A: 8 bit so với $4{,}386$ | `011101`, 6 bit; $I(x)\le\lambda<I(x)+2$; mã tiền tố | trả lời bài toán thứ hai với số thực chính xác | §4.1–§4.3; `topic-05` | `s04-00` | 12 | 21 | phát `011011`, `011101` hay `011110` (`s04-06` ▶) / fragment của `s04-06` |
| 5 | Mã số học với thanh ghi hữu hạn | thuật toán (cải tiến) | giới hạn của số thực (20 ký hiệu vượt 64 bit); bit đầu chung trên cbb; thanh ghi, ba trường hợp chuẩn hóa (Định nghĩa 10.36); listing mã hóa, chạy tay; listing giải mã, chạy tay; cài đặt; Bổ đề 10.38, 10.39; Mệnh đề 10.40; Mệnh đề 10.41; Bài tập 10.7 | $a$, $w$ cần số bit tăng theo $I(x)$ | `011001` cho cbb với $R=16$; khoảng con khác rỗng khi $N\le Q$; dòng ra $\le I(x)+\sum_t\delta_{x_t}+2$ | trả lời bài toán thứ hai với phép tính số nguyên cố định, đổi lại phần thừa làm tròn $\sum_t\delta_{x_t}$ tăng theo $n$, nhỏ khi $N\ll Q$ (vòng rà 1, toàn bài mục 1) | §5.1–§5.3; `topic-06` | `s05-00` | 11 | 18 | sau b thứ nhất: phát 0, 1 hay chưa (`s05-04` ▶) / fragment của `s05-04` |
| 6 | Tổng kết | tổng kết | vấn đề trung tâm có số và hình phần thừa; bảng tổng kết `Kết quả \| Giả thiết không được bỏ \| Công thức \| Bỏ giả thiết thì`; bản đồ bốn thuật toán và bảng chọn bộ mã (`s06-03`); bảng P4 có "Đầu vào", "Vì sao đúng" và dòng "Mô hình:"; Bài tập 10.19; câu hỏi tự kiểm tra; tài liệu và bảng bài tập về nhà | đầu ra mạch 2–5 | chọn bộ mã theo cách đọc dữ liệu và mô hình; giả thiết không được bỏ | trả lời | Tóm tắt chương, câu hỏi ôn cuối chương, Tình huống; `topic-08`, `-09` | `s06-00` | 8 | 11 | ba dòng bit của caba dài bao nhiêu (`s06-05`) / fragment theo hàng của `s06-05` |
| 7 | Bài tập trên lớp | thực hành | Bài tập 10.14, 10.9, 10.11, 10.8, 10.12, 10.13 | mạch 1–4 | lời giải khớp `exercises.md` | luyện | `exercises.md` | `s07-00` | 14 | 60 | mỗi bài một "Câu hỏi (Bài tập 10.k):" / trang lời giải kế tiếp |

Phần giảng 14 + 14 + 13 + 12 + 11 + 8 = 72 trang; 17 + 28 + 25 + 21 + 18 + 11 = 120 phút. Recitation 14 trang, 60 phút (trang tiêu đề 2; 10.14: 9; 10.9: 9; 10.11: 8; 10.8: 9; 10.12: 14; 10.13: 9).

Liên kết giữa các mạch (NT13), mỗi liên kết nêu kết quả kế thừa và giới hạn mở mạch sau:

- **1 → 2.** Bài toán mã tiền tố tối ưu có bốn mã ứng viên trên A–E (117, 102, 89, 87 bit) và cận $I(x)\approx85{,}25$; chưa biết 87 có phải nhỏ nhất (§1.3, §1.4). Mạch 2 mở bằng tính chất: mã tiền tố là cây, độ dài bị Kraft ràng buộc.
- **2 → 3.** Huffman tĩnh đọc dữ liệu hai lần và gửi đầu mục: 256 byte với mô hình bậc 0, $65\,536$ byte với bậc 1; dòng một lượt (Định nghĩa 08.1) không đọc lại được (đoạn cuối §2, đoạn mở §3).
- **3 → 4.** Cả hai mã Huffman cho mỗi ký hiệu ít nhất 1 bit: nguồn nhị phân $p_0=0{,}9$ có $H\approx0{,}469$, thừa ít nhất $0{,}531$ bit mỗi ký hiệu; bảy chữ A cần 8 bit thay cho $4{,}386$ (đoạn cuối §3, đoạn mở §4).
- **4 → 5.** $a$ và $w$ cần số bit tăng theo $I(x)$: mỗi ký hiệu xác suất $0{,}1$ thêm $3{,}32$ bit, 20 ký hiệu vượt 64 bit (đoạn cuối §4).
- **5 → 6.** Mã số học nguyên đạt $I(x)+\sum_t\delta_{x_t}+2$ với phép tính số nguyên cố định. Mạch 6 trả lời câu hỏi trung tâm bằng số, đặt bốn tính chất cạnh giả thiết và bốn thuật toán cạnh nhau, rồi mã caba bằng cả hai bộ mã số học.
- **6 → 7.** Recitation tính entropy có điều kiện, chứng minh hai tính chất của mã tiền tố, gán bit trên cây Huffman, chạy tăng–đổi và giải mã số học.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="10">`, lớp gốc `course-deck lecture-10`; không `<style>`. `data-slide-id` dạng `lec10-sKK-mm`; trang tiêu đề mạch `lec10-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 10".
- **Fragment (trang ▶, `data-handrun="true"`):**
  - mỗi fragment là một bước, gọi theo tên thủ tục hay nhãn bước in nghiêng của ghi chú (mục 0, điểm 4);
  - phần đổi ở bước đó được tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ màu;
  - fragment chỉ thêm, không ẩn hay thay phần đã hiện (không `fade-out`, không `current-visible`); khi hiện hết, trang chứa đủ mọi bước (NT23), nên ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment">`; hình dùng `figure.handrun-stack` (lớp CSS có sẵn từ Bài 12) với `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt có lớp `fragment`, `alt=""`, `aria-hidden="true"`, cùng `viewBox`;
  - câu hỏi của mạch 2–5 đứng sẵn trên mặt trang ▶; dòng "**Lời giải:**" hiện cùng bước trả lời hay ngay sau nó, rồi trang ▶ chạy tiếp (NT33; khớp mục 0, điểm 9; vòng rà 3).
- **Trang tiêu đề mạch (NT-DSFA-17, thay phần dòng dẫn của NT12; vòng rà 3):** chỉ `h2` (số và tên mạch) và `p.strand-keys` (≤ 5 cụm danh từ ngăn bằng " · "), không `p.strand-lead`; mỗi cụm là một khái niệm, kết quả hay kỹ thuật sinh viên nắm được sau mạch, gọi bằng thuật ngữ của ghi chú, không số hay đối tượng của ví dụ; ý cốt lõi, kết quả kế thừa và kết quả trao đi ở ghi chú diễn giả, 40–100 âm tiết, câu thường.
- **Fragment ngoài trang ▶ (NT-DSFA-16 c):** mạch mở đầu `s01-06` (lời giải câu hỏi của mạch 1); mạch Tổng kết `s06-05` (lời giải Bài tập 10.19, theo hàng). Không trang nào khác dùng fragment.
- **Số đếm (NT17), theo `deck_lint.py`:** token có chữ hay số tách bằng khoảng trắng, ngoài KaTeX, cộng 1 cho mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần của công cụ: 40 (trang chữ), 30 (trang có hình), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "Tổng kết…" (gồm `s06-04` "Tổng kết: tính đúng và chi phí"), "So sánh…", "Tài liệu tham khảo"; trang "Bài tập …" không có "Lời giải:"). Trang "Tính đúng: …" và "Ý tưởng chứng minh: …" không hình được trần 50 theo NT-DSFA-16 c; `deck_lint.py` vẫn báo `SYLL40` khi số đếm từ 41 tới 50 (ngoại lệ ở mục 11). Trang "Chi phí: …" trần 40. Trang ▶ đếm khi mọi fragment đã hiện. Số trong mục 6 là số đo của bộ đếm mô phỏng (mục 10) trên chữ trong ngoặc kép của trường "Mặt trang" cộng chữ của bảng; người viết deck đo lại bằng `deck_lint.py`.
- **Quy ước ghi mặt trang trong tệp này:** chữ trên mặt trang đặt trong ngoặc kép thẳng `"…"`; ngoặc kép bên trong chữ sinh viên đọc viết `“…”`; bảng ghi `bảng \`Cột 1 | Cột 2\`: ô | ô; ô | ô` (mỗi hàng ngăn bằng `;`) hay dòng con `    - ô | ô`; công thức hiển thị ghi "công thức hiển thị …" (không đếm).
- **Chỉ số ngoài KaTeX:** trong `<pre>`, chỉ số viết bằng ký tự chỉ số Unicode (`xₜ`, `fₛ`, `pₛ`, `ℓₛ`); lũy thừa viết `2ᴿ`, `2^ℓₛ`; vị trí trong danh sách viết `#i`.
- **Mật độ trang listing** (quy tắc tạm của NT-DSFA-14): chữ trong `<pre>` không tính vào NT17; mỗi thủ tục ≤ 20 dòng; mỗi trang tối đa hai cột (`div.ex-grid2`), mỗi cột ≤ 14 dòng, dòng ≤ 34 ký tự kể thụt đầu dòng (bản giao việc vòng rà 3; đo bằng `chk-sb-listing-cong-10.py`); không thu cỡ chữ; chữ ngoài `<pre>` tính bình thường. Mọi listing của bài đạt (bảng ở mục 4).
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng, ý tưởng chứng minh và lời giải; không "chúng ta", "ta thấy", "rõ ràng"; không ghi "Bước k"; không dòng hướng dẫn chấm; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 10, §k (…); …</p>`. Mục 6 ghi tóm tắt ghi chú diễn giả; người viết deck viết đủ câu theo tóm tắt, không chép nguyên văn câu của ghi chú từ 8 từ (NOTECOPY) và không lặp câu của mặt trang (DUPNOTE). Ghi chú diễn giả không gửi cho người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang.
- **Văn phong mặt trang:** nhãn được phép `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bảo đảm:`, `Bất biến:`, `Câu hỏi:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Trường hợp biên:`, `Diễn giải:`, `Lưu ý:`, `Trực quan.`, `Định nghĩa.`, `Mệnh đề.`, `Định lý.`, `Bổ đề.`, `Hệ quả.`, `Nhận xét.`, `Ví dụ.`, `Chứng minh.`, `Ý tưởng chứng minh.`; không nhãn "Ý tưởng": bước ý tưởng là câu thường hay tiêu đề dạng câu ≤ 16 âm tiết; dấu thập phân phẩy (`0{,}9` trong KaTeX, "0,9" trong chữ); không "→" nối hai cụm chữ (NT18); không mã nội bộ (VP8); ví dụ gọi bằng tên đối tượng (VP-DSFA-6): "tệp A–E", "cây A1, B2, C2, D2, E10", "bảy chữ A và EOS", "thông điệp cbb", "thông điệp một byte a"; tên ký hiệu viết chữ đứng (A–E, a, b, c).
- **Năm dữ liệu xuyên suốt** (ghi chú, tính lại ở mục 9):
  - tệp A–E: 39 ký hiệu, A 15, B 7, C 6, D 6, E 5; ASCII 312, mã 3 bit 117, độ dài Shannon 102, Shannon–Fano 89, Huffman 87 bit; $I(x)\approx85{,}25$, $H\approx2{,}186$ (Ví dụ 10.1, 10.4, 10.7, 10.8);
  - cây A1, B2, C2, D2, E10 với danh sách #1–#9 (Ví dụ 10.11; NG tr. 68), tăng A tới 5 (Ví dụ 10.12, 10.13);
  - bảy chữ A và `EOS`, $p_{\mathrm A}=0{,}9$: $I(x)\approx4{,}386$, khoảng cuối $[0{,}43046721;\,0{,}4782969)$, mã `011101` (Ví dụ 10.5, 10.17, 10.18);
  - thông điệp cbb, $f=(1,2,7)$, $R=16$: dòng `011001` (Ví dụ 10.20; CMU-A1);
  - BILL GATES (Ví dụ 10.16, 10.19; NG tr. 97, 101–102) chỉ ở một dòng kết quả và ghi chú diễn giả.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

Tiếng Anh chỉ đứng trong ngoặc, một lần, ở trang nội dung đầu tiên mà thuật ngữ xuất hiện trong thân trang; tiêu đề trang, trang "Nội dung" và trang tiêu đề mạch không mang tiếng Anh. Giữ nguyên tiếng Anh: tên riêng (Huffman, Kraft, Shannon, Shannon–Fano, McMillan), `ESCAPE`, `EOS`, tên định dạng, lệnh, trường và thanh ghi.

| Tiếng Việt | Tiếng Anh (ngoặc, lần đầu) | Trang đầu tiên (chỗ có tiếng Anh) | Ký hiệu | Màu |
|---|---|---|---|---|
| nén không mất thông tin | lossless compression | bìa, tiêu đề deck; tiếng Anh ở ghi chú diễn giả `s01-01` | | |
| bảng chữ cái; ký hiệu; thông điệp | alphabet; symbol; message | `s01-02` dòng "Ký hiệu:"; tiếng Anh ở ghi chú diễn giả `s01-02` | $\Sigma$, $k$, $x=x_1\cdots x_n$, $f_s$ | |
| mã giải mã duy nhất | uniquely decodable | mặt trang `s01-06` | $c^*$ | |
| mô hình xác suất; bộ mã; mô hình tĩnh, thích nghi | statistical model; coder; static, adaptive model | mặt trang `s01-09` (hai từ đầu); "tĩnh, thích nghi" ở ghi chú diễn giả `s01-09`; "thích nghi (adaptive)" trên mặt trang `s03-01` | $P_t$, $p_s$ | |
| bậc của mô hình | order | bảng `s03-01`; tiếng Anh ở ghi chú diễn giả `s03-01` | | |
| ký hiệu kết thúc dòng | end of stream (`EOS`) | mặt trang `s01-13` | `EOS` | |
| mã tiền tố; từ mã; cây mã | prefix code; codeword; code tree | mặt trang `s01-07` | $T$, $\operatorname{depth}_T(s)$, $\operatorname{cost}(T)$ | |
| đầu mục | header | mặt trang `s01-10` | | |
| tự thông tin; lượng tin; entropy | self-information; information content; Shannon entropy | mặt trang `s01-12` | $I(s)$, $I(x)$, $H(P)$ | $\tA{I}$ |
| mã ký hiệu; mã số học | symbol code; arithmetic coding | nhãn "mã ký hiệu" trên hình `s01-06`; tiếng Anh ở mặt trang `s01-14` (dòng đầu; đầu bảng) | $c$, $c(s)$, $\ell_s$; $\lambda$, $\zeta$ | $\tB{\ell_s}$ |
| khoảng mã | code interval | mặt trang `s02-02` | $J(u)$ | |
| tổng Kraft; bất đẳng thức Kraft | Kraft sum; Kraft inequality | mặt trang `s02-03` (tổng); "Kraft inequality" ở ghi chú diễn giả `s02-03` | $K$ | |
| độ dài trung bình | average code length | mặt trang `s02-04` | $\bar\ell$ | |
| độ dài Shannon; dựng mã từ độ dài | Shannon code length; — (DỰNG-MÃ) | mặt trang `s02-06` | $z_i$ | |
| cấu trúc heap; heap nhỏ nhất | min-heap | `s01-02` (Nhắc lại, không tiếng Anh); tiếng Anh ở mặt trang `s02-08` | | |
| mã Shannon–Fano; mã Huffman | Shannon–Fano code; Huffman code | `s02-08`; tiếng Anh ở ghi chú diễn giả `s02-08` | | |
| cây nhị phân đầy đủ | full binary tree | ghi chú diễn giả `s02-07` | | |
| cây có trọng số; tính chất anh em | weighted tree; sibling property | mặt trang `s03-02` (tính chất anh em); "weighted tree" ở ghi chú diễn giả `s03-02` | $\operatorname{wt}$, $\#i$, $k'$ | |
| khối; nút cuối khối | block; block leader | mặt trang `s03-04` (khối); "block leader" trên mặt trang `s03-05` | $\hat v$ | |
| ký hiệu thoát; co trọng số; dựng lại cây | escape symbol (`ESCAPE`); rescaling; rebuilding | mặt trang `s03-08` (ký hiệu thoát); "rescaling", "rebuilding" ở ghi chú diễn giả `s03-08` (hai bước có tên trong listing) | `ESCAPE`, $W_{\max}$, $\omega$ | |
| khoảng chuỗi; xác suất tích lũy; khoảng ký hiệu | sequence interval; cumulative probability; symbol interval | mặt trang `s04-02` (hai từ đầu); "symbol interval" ở ghi chú diễn giả `s04-02` | $F(s)$, $a_t$, $w_t$ | $\tC{w}$ |
| thanh ghi; bit chờ | register; pending bits | mặt trang `s05-02` | $R$, $Q$, `low`, `high`, `range`; $m$ | $\tC{\texttt{range}}$, $\tD{m}$ |
| chuẩn hóa; tràn dưới; số đếm tích lũy | renormalization; underflow; cumulative count | ghi chú diễn giả `s05-01` (tràn dưới), `s05-02` (chuẩn hóa); mặt trang `s05-03` (số đếm tích lũy, dòng "Đầu vào:") | $G(s)$, $N$ | |
| nửa dưới, nửa trên, khoảng giữa | — (không dùng tiếng Anh) | hình `s05-02` | | |
| mã khoảng | range coding | ghi chú diễn giả `s01-14`, `s05-09` | | |

Ký hiệu nhắc tại chỗ (NT9, quá năm trang nội dung): $I(x)$ nhắc ở ghi chú diễn giả `s02-04` và `s04-01`, và đứng cạnh số trên mặt trang ($\tA{I(x)}\approx85{,}25$ ở `s02-04`, cột $I$ ở `s04-01`); quy ước bit của danh sách vị trí (vị trí lẻ nhận bit 1) hiện bằng nhãn bit trên cạnh của hình H9 (`s03-02`) và dòng "**Quy ước:**" trên listing `s03-08`, dòng "**Nhắc lại:**" trên trang đề `s07-09`; $J(u)$ nhắc ở ghi chú diễn giả `s04-09`; $G(s)$ định nghĩa trên mặt trang `s05-03` (công thức hiển thị dưới "Đầu vào:"), nhắc ở dòng dữ kiện `s05-04`; $F(s)$, $p_s$ nhắc ở `s04-05`. Hai nghĩa của $T$: cây mã ở mạch 2, không dùng ở mạch khác. Chữ $R$ là số bit của thanh ghi (mạch 5), không dùng cho nghĩa khác.

## 4. Listing, công thức trung tâm, kết quả chính

**Listing** (toàn văn ở trang của nó trong mục 6; số dòng tính cả dòng tiêu đề thủ tục và dòng trống bên trong cột).

| Trang | Cột trái (dòng) | Cột phải (dòng) | Thủ tục dài nhất | Khối ghi chú | Hàm Python (gói `code/`) |
|---|---|---|---|---|---|
| `s02-09` | HUFFMAN (10), GHÉP (3, có số thứ tự kế tiếp, vòng rà 1); 14 dòng kể một dòng trống | ĐỘ-SÂU-LÁ (2), DỰNG-MÃ (7); 10 dòng kể một dòng trống | 10 | Thuật toán 10.14 | `vun_heap`, `lay_dinh`, `day_vao`, `ghep`, `do_sau_la`, `dung_ma`, `huffman` (`huffman.py`) |
| `s03-05` | CẬP-NHẬT-CÂY (9); 9 dòng (*tìm cuối khối* xuống dòng riêng) | NÚT-CUỐI-KHỐI (3), ĐỔI-NÚT (3); 7 dòng kể một dòng trống | 9 | Thuật toán 10.23 | `nut_cuoi_khoi`, `doi_nut`, `cap_nhat_cay` (`huffman_thich_nghi.py`) |
| `s03-08` | THÊM-LÁ (6), CO-VÀ-DỰNG-LẠI (6); 13 dòng kể một dòng trống (*tách #1* nêu trọng số và chỗ của cha mới; $\omega$ là trọng số lá) | MÃ-HÓA-THÍCH-NGHI (8; khởi tạo có gốc #3), GIẢI-MÃ-THÍCH-NGHI (5); 14 dòng kể một dòng trống | 8 | Thuật toán 10.26 | `them_la`, `co_va_dung_lai`, `ma_hoa_thich_nghi`, `giai_ma_thich_nghi` (`huffman_thich_nghi.py`) |
| `s04-05` | MÃ-HÓA-SỐ-HỌC (6), THU-HẸP (2), CHỌN-ĐIỂM (3); 13 dòng kể hai dòng trống | GIẢI-MÃ-SỐ-HỌC (9), TÌM-KÝ-HIỆU (2); 12 dòng kể một dòng trống | 7 | Thuật toán 10.32 | `thu_hep`, `chon_diem`, `ma_hoa_so_hoc`, `tim_ky_hieu`, `giai_ma_so_hoc` (`ma_so_hoc.py`) |
| `s05-03` | MÃ-HÓA-NGUYÊN (5), THU-HẸP-NGUYÊN (5, dòng tiêu đề "high trước low"), KẾT-THÚC-DÒNG (3, dòng tiêu đề "phát điểm ¼ hay ½"); 14 dòng kể một dòng trống | CHUẨN-HÓA (11), PHÁT-BIT (2); 14 dòng kể một dòng trống | 11 | Thuật toán 10.37 (mã hóa) | `thu_hep_nguyen`, `phat_bit`, `chuan_hoa`, `ket_thuc_dong`, `ma_hoa_nguyen` (`ma_so_nguyen.py`) |
| `s05-05` | GIẢI-MÃ-NGUYÊN (12); 12 dòng (*chuẩn hóa*: như cột phải; đệm bit 0 ngay dưới dòng nạp `code`) | TÌM-SỐ-ĐẾM (3), *chuẩn hóa* của bộ giải mã (8, biến dời $u$, có dòng "dừng"); 12 dòng kể một dòng trống | 12 | Thuật toán 10.37 (giải mã) | `tim_so_dem`, `giai_ma_nguyen` (`ma_so_nguyen.py`) |

**Công thức trung tâm** (NT31: nhãn ≤ 4, mỗi nhãn ≤ 6 âm tiết, dòng thay số từ ví dụ của mạch, một dòng "Trực quan."):

| Công thức | Trang | Chú giải | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\tA{I(x)}=\sum_s\underbrace{f_s}_{(1)}\cdot\underbrace{\tA{I(s)}}_{(2)}$, $H=\sum_sp_sI(s)$, $I(s)=\log_2(1/p_s)$ (Định nghĩa 10.7) | `s01-12` | (1) số lần · (2) bit mỗi lần | tệp A–E, $p_s=f_s/39$: A góp $15\cdot1{,}38=20{,}68$; tổng $I(x)\approx85{,}25<87$, $H\approx2{,}186$; bảng thêm cột $\ell_s$, $f_s\ell_s$ của mã 87 bit (vòng rà 1) | "Trực quan. $p_s=1/8$: một trong 8 khả năng, 3 bit." |
| $K=\sum_s\underbrace{2^{-\tB{\ell_s}}}_{(1)}\le1$ (Định lý 10.11) | `s02-03` | (1) độ rộng khoảng mã | A–E Huffman: $\tfrac12+4\cdot\tfrac18=1$; $(1,1,2)$: $1{,}25>1$, không có mã | "Trực quan. Khoảng mã rời nhau, nằm trong $[0;1)$." |
| $\bar\ell-H=\sum_sp_s\underbrace{\log_2\frac{p_s}{2^{-\ell_s}}}_{(1)}\ge\frac{1-K}{\ln2}\ge0$ (Định lý 10.12) | `s02-05` | (1) độ lệch của $\ell_s$ khỏi $I(s)$ | mã 87 bit: $K=1$, $2{,}231-2{,}186\approx0{,}045\ge0$; mã Shannon: $K=0{,}75$, $0{,}429\ge0{,}361$; số hạng $f_s(\ell_s-I(s))$: $-5{,}68+3{,}65+1{,}80+1{,}80+0{,}18=1{,}75$ (vòng rà 1) | không dòng riêng (trang ý tưởng chứng minh); "Trực quan." ở `s02-04`: "Ngắn chỗ này thì dài chỗ khác." (vòng rà 2); bước 2 có dòng $-\log_2\xi_s\ge(1-\xi_s)/\ln2$ (vòng rà 3) |
| $\tB{\ell_s}=\lceil\tA{I(s)}\rceil$, $z_i=\sum_{j<i}2^{-\ell_j}$ (Định lý 10.13, 10.11(b)) | `s02-06` | không nhãn: hai đại lượng đã có tên và màu ở `s01-12`, `s02-03`; bảng DỰNG-MÃ là phần thay số | A–E: $\lceil1{,}38\rceil=2$, $\lceil2{,}48\rceil=3$; $z=0,\tfrac14,\tfrac38,\tfrac12,\tfrac58$ cho `00`, `010`, `011`, `100`, `101`; 102 bit | "Trực quan. Làm tròn lên bỏ trống $\tfrac14$." (cột $z_i$ nhị phân, vòng rà 1) |
| $\Delta=\operatorname{cost}(T_{s\leftrightarrow s'})-\operatorname{cost}(T)=\underbrace{(f_s-f_{s'})}_{(1)}\underbrace{(d_{s'}-d_s)}_{(2)}$ (Ví dụ 10.9) | `s02-07` | (1) chênh số đếm · (2) chênh độ sâu | từ cây 107 bit, đổi A với E: $(15-5)(1-3)=-20=87-107$ (vòng rà 1) | "Trực quan. Hai lá nhẹ nhất xuống đáy: chi phí không tăng." |
| $\operatorname{cost}(T)=\underbrace{\operatorname{cost}(T')}_{(1)}+\underbrace{f_{s_1}+f_{s_2}}_{(2)}$ (Bổ đề 10.17) | `s02-12` (ở `s02-07` một dòng chữ) | (1) cây đã co · (2) lượng giảm | A–E, co D, E: $87=76+11$; chuỗi bất biến $87=0+87=11+76=24+63=48+39=87+0$ ngay dưới "Bất biến:" (vòng rà 3) | không dòng riêng (vòng rà 1: nhãn (3) "quy nạp" thay dòng "Trực quan.") |
| $a_t=a_{t-1}+\underbrace{\tC{w_{t-1}}}_{(1)}\underbrace{F(x_t)}_{(2)}$, $\tC{w_t}=\tC{w_{t-1}}\underbrace{p_{x_t}}_{(3)}$ (Định nghĩa 10.30) | `s04-02` | (1) độ rộng cũ · (2) xác suất tích lũy (cumulative probability), đầu ô · (3) xác suất | bảy chữ A và `EOS`: $a_8=0+0{,}4782969\cdot0{,}9=0{,}43046721$, $w_8=0{,}4782969\cdot0{,}1$ | "Trực quan. Khoảng rộng đúng xác suất." |
| $\lambda=\lceil\underbrace{-\log_2\tC{w_n}}_{(1)}\rceil+\underbrace{1}_{(2)}$, $I(x)\le\lambda<I(x)+2$ (Thuật toán 10.32, Định lý 10.34) | `s04-04`, `s04-10` | (1) lượng tin $\tA{I(x)}$ · (2) bước lưới $\le w/2$ | $\lceil4{,}386\rceil+1=6$; $4{,}386\le6<6{,}386$ | "Trực quan. Ô lưới chứa trung điểm, rộng $\le w/2$, nằm trọn trong khoảng." (ở `s04-04`; `s04-10` dòng thay số $4{,}386\le6<6{,}386$) |
| $\texttt{high}\gets\texttt{low}+\lfloor\underbrace{\tC{\texttt{range}}}_{(1)}\underbrace{(G(s)+f_s)}_{(2)}/N\rfloor-1$, $\texttt{low}\gets\texttt{low}+\lfloor\tC{\texttt{range}}\,G(s)/N\rfloor$ (Thuật toán 10.37) | `s05-03` | (1) độ rộng cũ · (2) đếm tới hết $s$ · (3) `high` thuộc khoảng; listing ghi `high` trước `low` | dữ kiện cbb ($f$, $G$, $N$, $R$; sau c `low` $=19\,660$, `range` $=45\,876$) rồi b: $\texttt{high}=19\,660+\lfloor45\,876\cdot3/10\rfloor-1=33\,421$, hàng riêng dưới chú giải | "Trực quan. Như THU-HẸP, làm tròn xuống." |
| $\lvert c(x)\rvert\le\underbrace{\tA{I(x)}}_{(1)}+\underbrace{\textstyle\sum_t\delta_{x_t}}_{(2)}+\underbrace{2}_{(3)}$ (Mệnh đề 10.41) | `s05-09` | (1) lượng tin · (2) làm tròn · (3) kết thúc · (4) số đơn vị khoảng con, mất ≤ 1 (nhãn (4) trong công thức $\delta_s$; vòng rà 3) | cbb: $5{,}158+0{,}001+2\approx7{,}16\ge\lvert c(x)\rvert=6$; dòng phần thừa lớn $1\,000$ chữ a, $12\,415+585+2=13\,002$, $\delta_{\mathrm a}\approx\log_2\tfrac32$, ở công thức hiển thị (dòng ra $12\,501$ ở ghi chú diễn giả) | "Trực quan. Cộng dồn theo $n$:" kèm công thức $N\ll Q:\ \delta_s\approx0$; $f_s=1,\ N=Q:\ \delta_s\approx13$ (vòng rà 3) |

**Kết quả chính và trang** (NT6: kết quả chính có trang tính đúng hay ý tưởng chứng minh riêng; kết quả phụ một dòng hay ghi chú diễn giả):

| Kết quả | Loại | Phát biểu | Tính đúng hay chứng minh trên deck |
|---|---|---|---|
| Mệnh đề 10.2 | chính (tính chất của mọi bộ nén) | `s01-08` | chứng minh một dòng trên mặt trang (đếm, nguyên lý Dirichlet) và hình H2 |
| Mệnh đề 10.9 | phụ (tính chất bài toán 1) | `s02-01` | ba phần, mỗi phần một dòng; chứng minh ở ghi chú diễn giả |
| Định lý 10.11 | chính (tính chất bài toán 1) | `s02-03` | hình khoảng mã của `s02-02` chở chứng minh (a); (b) dùng ở `s02-06` |
| Định lý 10.12 | chính (cận dưới) | `s02-04` | "Ý tưởng chứng minh: cận dưới entropy" (`s02-05`) |
| Định lý 10.13 | phụ (cận trên) | `s02-06` | hai dòng thay số trên mặt trang; chứng minh một dòng ở ghi chú diễn giả |
| Bổ đề 10.15, 10.16, 10.17 | phụ (công cụ của Định lý 10.18) | `s02-07` | phép đổi chỗ và phép co trên hình H8; chứng minh ở ghi chú diễn giả |
| Định lý 10.18 | chính | `s02-12` | "Tính đúng: Huffman tối ưu, tệp A–E cần ít nhất 87 bit" (quy nạp theo $k$) |
| Hệ quả 10.19, Mệnh đề 10.20 | phụ (bảo đảm và chi phí) | 10.19 ở `s02-12`, 10.20 ở `s02-11` | dòng hiển thị thay số; lập luận chi phí một dòng mỗi phép ở ghi chú diễn giả |
| Định lý 10.22 | chính (cải tiến) | `s03-03` | "Ý tưởng chứng minh: tính chất anh em và cây Huffman" (hai chiều, hệ quả tối ưu; vòng rà 1) |
| Bổ đề 10.24, Định lý 10.25, Mệnh đề 10.27 | chính (cải tiến) | `s03-10` | "Tính đúng: tăng–đổi giữ tính chất anh em" (bốn bất biến, khởi tạo, duy trì, kết thúc); đồng bộ hai phía ở `s03-09`, Mệnh đề 10.27 ở ghi chú diễn giả |
| Mệnh đề 10.28 | phụ (chi phí) | `s03-11` | bảng chi phí |
| Mệnh đề 10.31, 10.33 | chính (tính chất bài toán 2) | `s04-03` | 10.31: mỗi phần một dòng chứng minh trên mặt trang; 10.33: một dòng phát biểu (ghi chú không chứng minh riêng) |
| Định lý 10.34(a), (b) | chính | `s04-09` | "Tính đúng: khoảng mã nằm trong khoảng chuỗi" (bước lưới, hai đầu, tiền tố) |
| Định lý 10.34(c), Hệ quả 10.35 | chính (bảo đảm) | `s04-10`; nửa cận dưới ở `s04-03` | dòng hiển thị là chứng minh |
| Bổ đề 10.38, 10.39 | chính (cải tiến) | `s05-07` | "Tính đúng: bit chờ và khoảng con khác rỗng" |
| Mệnh đề 10.40 | chính (cải tiến) | `s05-08` | "Ý tưởng chứng minh: bộ giải mã đồng bộ" (theo ghi chú, chỉ ý tưởng) |
| Mệnh đề 10.41 | phụ (chi phí) | `s05-09` | công thức có nhãn, dòng thay số cbb và dòng phần thừa lớn |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới là SVG trong `2627-1/img/lec-10/`, script sinh ở `/data/tqlong/lectures/tools/courses/ds-foundation-algorithms/2627-1/img/lec-10/generate_deck_svg.py`; chữ trong hình ≥ 16 px ở kích thước hiển thị thật (đo theo `object-fit: contain` ở 1600×900 và 390×844), mọi nhãn ≤ 5 âm tiết, đặt sát phần tử; ≤ 7 phần tử có nhãn mỗi khung (số trên trục, chữ số của ô bit và tên lá không tính); mỗi ô, mỗi số, mỗi nhãn là một `<text>` riêng, và hai `<text>` xếp chồng cùng $x$ (±2) cách nhau hơn 1,5 lần cỡ chữ hay lệch $x$, vì `deck_lint.py` gộp chúng thành một nhãn (`SVGLABEL5`); `role="img"`, `<title>`, `<desc>`, `alt` nêu khẳng định và các số then chốt. Tên ký hiệu viết đứng (A–E, a, b, c). Màu theo NT32 (mục 0, điểm 14); không màu nào đứng một mình: phần tô có thêm viền đậm, nét đứt hay nhãn chữ.

| Mã | Tệp | Trang | Loại NT30 | Nội dung và nhãn (mỗi nhãn ≤ 5 âm tiết) | Phần tô | Khẳng định trên mặt trang |
|---|---|---|---|---|---|---|
| H1 | `ba-cach-doc-run-0..1.svg` (chồng lớp) | `s01-06` | cấu trúc, so sánh | lớp 0: bốn ô bit `1 0 1 1`, số vị trí 1–4 phía trên; lớp 1: ba hàng ngoặc dưới bốn ô, hàng 1 ngoặc 1 \| 2–3 \| 4 nhãn "a", "b", "a"; hàng 2 ngoặc 1 \| 2–4 nhãn "a", "d"; hàng 3 ngoặc 1–3 \| 4 nhãn "c", "a" (mỗi tên một `<text>` dưới ngoặc của nó) | ngoặc 1–3 của c (viền đậm): `1` là phần đầu của `101` | "**Lời giải:** 3 cách: aba, ad, ca." (fragment cuối) Vòng rà 1: nhãn "1 là đầu 101" sát ngoặc tô đậm của c. |
| H2 | `dem-chuoi-slide.svg` | `s01-08` | cấu trúc (đếm) | cột trái tám ô `000` … `111`, nhãn "8 chuỗi 3 bit"; nhãn "bộ nén φ" trên chùm mũi tên (vòng rà 2); cột phải bảy ô: ô "rỗng", `0`, `1`, `00`, `01`, `10`, `11`, nhãn "7 chuỗi ngắn"; bảy mũi tên từ trái sang phải; ô `111` mũi tên nét đứt tới ô "≥ 3 bit", nhãn "dư một" | ô `111` và mũi tên nét đứt | dòng "Chứng minh.": "$2^n$ chuỗi $n$ bit, chỉ $2^n-1$ chuỗi ngắn hơn." |
| H3 | `mo-hinh-bo-ma-slide.svg` | `s01-09` | quá trình | hàng ngang: "thông điệp" → hộp "bộ mã" → "dòng bit" → hộp "bộ giải mã" → "thông điệp"; giữa hai hộp, bốn ô chung "bảng chữ cái", "mô hình", "quy tắc mã", "cách dừng" (mỗi ô một `<text>`), nối với cả hai hộp | bốn ô chung (viền đậm) | dòng 2: "Bộ mã (coder) và bộ giải mã dùng chung bốn thành phần trên hình." Vòng rà 1: hai nhãn "thông điệp" thành "ACBE", "dòng bit" thành `0101100111`; hai mũi tên nét đứt "đã xử lý" về ô "mô hình"; khẳng định: "Bộ mã (coder), bộ giải mã dùng chung bốn thứ trên hình." |
| H4 | `cay-ma-a-e-slide.svg` | `s01-07`, `s02-01` | cấu trúc | cây mã của A 0, B 100, C 101, D 110, E 111: cạnh trái nhãn "0", cạnh phải nhãn "1"; năm lá, dưới mỗi lá tên và từ mã ("A", "0"; "B", "100"; …; tên và từ mã là hai `<text>` lệch dọc hơn 1,5 cỡ chữ) | đường gốc tới C (viền đậm) | `s01-07`: "`0101100111` đọc thành A, C, B, E."; `s02-01`: "Trên hình: tới lá thì phát." với nhãn "tới lá: phát" và "độ sâu ℓ = 3" (vòng rà 2, 3). Vòng rà 1 (`s01-07`): mười ô bit `0101100111` dưới cây, bốn ngoặc tên A, C, B, E, mũi tên "về gốc"; khẳng định ở `s01-07`: "Tới lá: ra ký hiệu, về gốc." |
| H5 | `khoang-kraft-slide.svg` | `s02-02` | quan hệ không gian | trên: cây H4 thu nhỏ; dưới: thanh $[0;1)$ chia năm đoạn, nhãn tên lá trong đoạn, mốc "0", "1/2", "5/8", "3/4", "7/8", "1"; ngoặc dưới đoạn A nhãn "2^−1", dưới đoạn C nhãn "2^−3"; đường gióng từ mỗi lá xuống đoạn của nó | đoạn của C (nền `term-b` nhạt, viền đậm) | dòng 2: "Tiền tố khi và chỉ khi khoảng mã rời nhau; A–E: năm khoảng phủ kín $[0;1)$." Vòng rà 1: thêm thanh "mã a–d" với $J(\texttt{101})\subset J(\texttt1)$ nhãn "chồng"; khẳng định: "Trên hình: tiền tố khi và chỉ khi khoảng mã rời nhau; mã a–d chồng nhau." |
| H6 | `ghep-hai-nut-slide.svg` | `s02-08` | quá trình, so sánh | hai ô: trái "chia từ gốc" (Shannon–Fano): gốc tách nhóm "A, B 22" và "C, D, E 17", nhãn "hai nhóm gần bằng", độ sâu "2 2 2 3 3", nhãn "89 bit"; phải "ghép từ lá" (Huffman): hàng A15 B7 C6 D6 E5, khung quanh E5, D6, mũi tên xuống hàng A15 B7 C6 "11", nhãn "nút mới vào lại", "4 ký hiệu", "87 bit" (vòng rà 1–3; đặc tả ở `s02-08`) | khung E5, D6 (viền đậm), nút "11" (nền nhạt) | "Huffman ghép từ lá: hai nút nhẹ nhất của heap nhỏ nhất (min-heap)." |
| H7 | `huffman-a-e-run-0..6.svg` (chồng lớp, bảy lớp) | `s02-10` | trạng thái, quá trình | trái: năm lá cố định E5, D6, C6, B7, A15 ở đáy, số thứ tự "0" … "4" dưới mỗi lá; phải: lưới ba cột *lấy hai đỉnh* \| *ghép* \| *đẩy vào*, mỗi lớp 1–4 thêm một hàng (lớp 1 "E5, D6 \| 11 \| C6 B7 11 A15"; lớp 2 "C6, B7 \| 13 \| 11 13 A15"; lớp 3 "11, 13 \| 24 \| A15 24"; lớp 4 "A15, 24 \| 39 \| 39"); cây mọc dần ở ô trái, lớp $k$ thêm nút trong mới với hai cạnh (vòng rà 3); lớp 5 (*ĐỘ-SÂU-LÁ*): độ sâu "3 3 3 3 1" dưới E, D, C, B, A, "11 + 13 + 24 + 39 = 87"; lớp 6 (*DỰNG-MÃ*): thanh $[0;1)$ theo (độ dài, thứ tự Σ), từ mã `0`, `100`, `101`, `110`, `111` trên các đoạn, đường gióng từ lá (vòng rà 2; đặc tả ở `s02-10`) | ở mỗi lớp: hai nút vừa lấy ra (viền đậm) và nút mới (nền nhạt) | "**Lời giải:** 11 và 13; A15 chờ." (cùng lớp 3); "DỰNG-MÃ chỉ cần độ dài: 87 bit." |
| H8 | `doi-cho-co-slide.svg` | `s02-07` | so sánh | ba ô: trái cây 107 bit (A sâu 3, E sâu 1), mũi tên A ↔ E nhãn "đổi", "−20"; giữa cây 87 bit (H4), vòng nét đứt quanh D, E nhãn "hai lá nhẹ nhất"; phải cây co D, E thành lá "DE 11", nhãn "co", "76 bit", mũi tên ngược "gắn lại"; chú thích chung "87 = 76 + 11" (vòng rà 1, 3) | cặp A, E đổi chỗ (viền đậm); lá DE (nền nhạt) | "**Trực quan.** Hai lá nhẹ nhất xuống đáy: chi phí không tăng."; "Co hai lá anh em: chi phí giảm $f_{s_1}+f_{s_2}$." |
| H9 | `anh-em-slide.svg` | `s03-02` | cấu trúc | cây của A1, B2, C2, D2, E10; mỗi nút một nhãn vị trí "#1" … "#9" và một nhãn trọng số (hai `<text>` lệch $x$); dưới cây hàng chín ô trọng số 1, 2, 2, 2, 3, 4, 7, 10, 17 với bốn ngoặc nối các cặp (#1, #2), (#3, #4), (#5, #6), (#7, #8), nhãn "anh em" một lần; cạnh tới con ở vị trí lẻ nhãn "1", cạnh kia nhãn "0" (quy ước bit, chữ số không tính) | bốn ngoặc (viền đậm) | "Trọng số không giảm; mỗi ngoặc nối hai anh em." Vòng rà 1: trục vị trí thêm nhãn "ra khỏi heap". |
| H10 | `tang-tai-cho-slide.svg` | `s03-04` | so sánh | hai hàng danh sách vị trí của cây sau lần tăng A thứ nhất; hàng 1 nhãn "tăng tại chỗ": ô #1 "A 3" gạch chéo, nhãn "3 > 2"; hàng 2 nhãn "đổi rồi tăng": ô #1 "D 2", ô #4 "A 3", ngoặc trên #1–#4 nhãn "khối 2", mũi tên đổi #1 với #4 nhãn "cuối khối" | ô #4 của hàng 2 (viền đậm); ô gạch chéo của hàng 1 | "Đổi với nút cuối khối rồi tăng: danh sách không giảm." Vòng rà 2: nhãn "#5 vẫn 4", "#6 vẫn 4" dưới hai cha (thay "cha giữ tổng"). |
| H11 | `tang-doi-a-run-0..5.svg` (chồng lớp, sáu lớp) | `s03-06` | trạng thái, quá trình | các hàng danh sách xếp dọc và cây nhỏ bên phải (vòng rà 2); lớp 0: hàng "trước" A2 B2 C2 D2 4 4 8 E10 18, A viền đậm; lớp 1 (*tìm cuối khối*): khối #1–#4 nền nhạt, nhãn "khối 2"; lớp 2: nhãn "cuối khối" trên D, hàng nét đứt "đổi với B: 2, 3, 2, 2" nhãn "giảm"; lớp 3 (*đổi*): hàng D2 B2 C2 A2 …, mũi tên #1 ↔ #4, cây nhỏ (A dưới #6, D dưới #5, đường A → gốc viền đậm, nhãn "lên cha"); lớp 4 (*tăng*): A3, #6 vẫn 4, nhãn "thiếu 1"; lớp 5: #6 thành 5, #7 thành 9, gốc 19 (đặc tả ở `s03-06`) | nút vừa đổi, đường lên cha | "Từ mã A: `111` thành `100`." |
| H12 | `tang-doi-a-5-run-0..4.svg` (chồng lớp, năm lớp, vòng rà 2) | `s03-07` | trạng thái, quá trình | lớp 0: trạng thái cuối của `s03-06` (A3); lớp 1: lên 4, không đổi, D2 B2 C2 A4 4 6 10 E10 20; lớp 2 (*tìm cuối khối*): khối #4–#5, nhãn "nút trong" trên (D, B); lớp 3 (*đổi*, *tăng*): A sang #5, thành 5; lớp 4: #7 đổi với E ở #8, nhãn "cùng cha: chỉ đổi bit", 11, gốc 21; cây nhỏ bên phải: E độ sâu 1, A độ sâu 2 | hai cặp vừa đổi (viền đậm) | "A: `100` thành `01`; E: `0` thành `1`." |
| H14 | `khoang-bay-chu-a-slide.svg` | `s04-02` | quan hệ không gian | bốn thanh cùng chiều dài, chỉ số lượt bên trái (vòng rà 2): $t=0$ mốc 0; 0,9; 1; $t=1$ mốc 0; 0,81; 0,9; dấu "…"; $t=7$ mốc 0; 0,4305; 0,4783; mỗi thanh ô A (nền `term-c` nhạt) và ô `EOS`; đường gióng hình thang từ hai đầu ô A xuống thanh dưới; thanh $t=7$: ô `EOS` viền đậm, nhãn "khoảng cuối", mũi tên "dời $w\cdot0{,}9$" (đặc tả ở `s04-02`) | phần A ở mỗi thanh; khoảng cuối (viền đậm) | "Trực quan. Khoảng rộng đúng xác suất." |
| H15a | `khoang-ma-slide.svg` | `s04-04` | quan hệ không gian | sơ đồ hai hàng (vòng rà 2), cùng khoảng chuỗi rộng $w$, mốc trung điểm, không số của bảy chữ A: hàng "bước ≤ w/2" lưới mau, ô chứa trung điểm "nằm trong"; hàng "bước gần w" lưới thưa, ô chồm qua cận phải "vượt"; ngoặc "w/2"; vạch "cắt a: hụt" (đặc tả ở `s04-04`) | ô chứa trung điểm (viền đậm), phần vượt (nét đứt) | "Trực quan. Ô lưới chứa trung điểm, rộng $\le w/2$, nằm trọn trong khoảng." |
| H15b | `khoang-ma-ba-chuoi-slide.svg` | `s04-09` | so sánh, quan hệ không gian | trục từ 0,42 tới 0,51; khoảng chuỗi như H15a; ba thanh khoảng mã xếp dọc: `011101` $[0{,}4531;\,0{,}4688)$, `01110` $[0{,}4375;\,0{,}4688)$, `0111` $[0{,}4375;\,0{,}5)$ với phần vượt 0,4783 nét đứt nhãn "vượt"; mốc "0,496" nhãn "0111 1111"; vạch lưới $1/64$ ở 0,4219; 0,4375; 0,4531; 0,4688; 0,4844 (vòng rà 2) | phần vượt (nét đứt, viền đậm) | "Trên hình: `011101`, `01110` nằm trong; `0111` vượt ra." |
| H16 | `bit-dau-chung-slide.svg` | `s05-01` | quan hệ không gian | ba thanh trên trục $[0;1)$ có vạch $\tfrac14$, $\tfrac12$, $\tfrac34$: sau c $[0{,}3;1)$; sau cb $[0{,}37;\,0{,}51)$; sau cbb $[0{,}384;\,0{,}412)$; cạnh hai đầu mỗi thanh khai triển nhị phân 5 bit (`01001`, `11111`; `01011`, `10000`; `01100`, `01101`); nhãn "chung: 0110" ở thanh 3, "qua 1/2" ở thanh 2; thanh 4 (vòng rà 2): thanh 3 phóng to "×16" thành $[0{,}144;\,0{,}592)$, điểm ¼ chấm viền đậm nhãn "điểm ¼: 01"; chỉ số lượt "c", "cb", "cbb" ở đầu trái ba thanh (vòng rà 3; bảy nhãn) | các bit đầu chung (nền nhạt, viền đậm), điểm ¼ | "Khoảng chỉ co: bit đầu chung phát ngay, rồi nhân đôi." |
| H17 | `ba-truong-hop-slide.svg` | `s05-02` | quan hệ không gian, quá trình | thanh ghi trên trục số nguyên: vạch "Q", "2Q", "3Q" dưới ¼, ½, ¾, nhãn góc hai `<text>` "R = 16", "Q = 16 384"; bốn trục xếp dọc (vòng rà 2): "nửa dưới: phát 0", "nửa trên: phát 1", "giữa: sau 01, 10", mỗi trục một mũi tên phóng to từ điểm cố định, nhãn chung "nhân đôi"; trục 4 "dừng: phủ ¼, ½" với khoảng $[0{,}144;\,0{,}592)$ của cbb; số cbb trên trục "nửa dưới", "nửa trên" (vòng rà 3; đặc tả đủ ở `s05-02`) | trục khoảng giữa (nền `term-d` nhạt, viền đậm) | "Trên hình: hai nửa phát một bit; khoảng giữa vẫn nhân đôi, nợ bit ngược." |
| H18 | `so-bit-tong-ket-slide.svg` | `s06-01` | so sánh | hai ô phần thừa so với $I(x)$, trục 0–4 (bản 3, vòng rà 2): ô "A–E, n = 39" thanh "Huffman" 1,75, "mã số học" 1,75; ô "bảy A, EOS: n = 8" (vòng rà 3) thanh "Huffman" 3,61, "mã số học" 1,61; vạch nét đứt "cận 2 bit" | thanh mã số học ô phải và vạch 2 bit | "Trên hình: Huffman thừa dưới $n$ bit; mã số học (số thực) dưới 2 bit." |
| H19 | `markov-slide.svg` | `s07-01` | cấu trúc | hai trạng thái "w", "b"; vòng tự lặp nhãn "0,9", "0,8"; cung w → b nhãn "0,1", b → w nhãn "0,2" | không tô | không dòng riêng (đề bài) |
| H20 | `gan-bit-slide.svg` | `s07-07` | cấu trúc | cây Huffman A–E của Ví dụ 10.8: gốc 39 (A15, 24), 24 (11, 13), 11 (E5, D6), 13 (C6, B7); ở mỗi nút trong, con lấy ra trước có nhãn "trước" | bốn con "trước" (viền đậm) | không dòng riêng (đề bài) |
| H21 | `gan-bit-loi-giai-slide.svg` | `s07-08` | cấu trúc, so sánh | hai ô (vòng rà 1): trái cây H20, cạnh "0" tới con lấy ra trước, từ mã A `0`, E `100`, D `101`, C `110`, B `111`; phải mã câu (c), ba nút 24, 11, 13 nhãn "đảo", từ mã A `0`, B `100`, C `101`, D `110`, E `111`, nhãn "mã từ độ dài"; nhãn "C6, D6 hòa" dưới hai lá | cạnh "0" (viền đậm); ba nút "đảo" | dòng lời giải của `s07-08` |
| H22 | `tang-doi-a-5-cuoi-slide.svg` | `s07-09` | trạng thái | tệp tĩnh, cùng bố cục với trạng thái cuối của H12: hàng danh sách D2, B2, C2, (D, B)4, A5, (C, #4)6, E10, (A, #6)11, 21 với nhãn vị trí #1–#9 và cây nhỏ bên phải; `role="img"`, `<title>`, `alt` nêu danh sách (cổng, phát hiện 11) | A ở #5 (viền đậm) | không dòng riêng (đề bài) Vòng rà 1: mỗi nút ghi vị trí #k, mỗi cạnh ghi bit, nút (C, #4) chú thích "C và #4". |
| H23 | `bon-thuat-toan-slide.svg` | `s06-03` | so sánh | bản đồ 2 × 2 (vòng rà 2): bốn hộp tên thủ tục, nhãn ý tưởng "ghép hai nút nhẹ", "đổi cuối khối, tăng", "thu hẹp, lấy giữa", "chốt bit, nhân đôi", mỗi hộp một hình nhỏ không nhãn gợi H6, H10, H14, H17; mũi tên "bỏ lượt thứ hai", "bỏ số thực dài", "từ mã ≥ 1 bit" (từ cả cột trái; đặc tả ở `s06-03`) | ba mũi tên (viền đậm) | dòng khẳng định của `s06-03` |
| H24 | `khoang-caba-slide.svg` | `s06-05` | quan hệ không gian | chuỗi phóng to c, ca, cab, caba như H14 (vòng rà 2), rồi khoảng chuỗi của caba và các khoảng mã 10, 11 bit (mốc 314/1024, 316/1024, 629/2048, 631/2048; đặc tả ở `s06-05`); hiện ở lượt 1 cùng "Lời giải:" (vòng rà 3) | khoảng mã 11 bit nằm trong (viền đậm) | "hình: 10 bit không đủ." |
| H25 | `markov-loi-giai-slide.svg` | `s07-02` | cấu trúc | H19 thêm "2/3", "1/3" dưới w, b nhãn "phần thời gian"; "H = 0,469", "H = 0,722"; hai cung chéo đậm nhãn "cân bằng" | hai cung chéo | dòng (a) của `s07-02` |
| H26 | `mot-ngoi-slide.svg` | `s07-04` | trạng thái, quá trình | sáu ô bit `1 1 0 1 0 0`, ngoặc s1, s2, s3; mũi tên "biết s1", "biết s2", "biết s3"; nhãn "chờ bit kế" | ô 2 và ô 4 (viền đậm) | dòng (b) của `s07-04` |
| H27 | `kraft-gamma-2-slide.svg` | `s07-06` | quan hệ không gian | thanh $[0;1)$ bốn ô rộng ¼; "`0`" hai ô, "`10`", ô 4 chia "`110`", "`111`"; chú thích "3 từ mã dài ≤ 2 thì hết chỗ" | ô 4 (viền đậm) | dòng "Trên hình:" của `s07-06` |
| H28 | `tang-doi-b-slide.svg` | `s07-11` | so sánh | hai cây "trước (b)", "sau (b)", nút ghi vị trí, trọng số, cạnh ghi bit; từ mã A, B, C, D dưới lá; mũi tên "đổi anh em" | cạnh bit thứ hai dưới #8 (viền đậm) | "Trên hình: bit thứ hai đổi, độ dài giữ." |
| H29 | `giai-ma-caba-slide.svg` | `s07-13` | quá trình | bốn thanh $[0;1)$ (vạch 0,1; 0,3), tam giác $\zeta$ ở 0,3076; 0,0109; 0,1088; 0,0441; ô chứa $\zeta$ nền `term-c` nhạt; nhãn "đưa về [0;1)"; chữ c, a, b, a | ô chứa $\zeta$ | "(a) Trên hình: $\zeta$ qua ô c, a, b, a." |
| H30 | `bay-chu-a-thanh-slide.svg` | `s01-14` | so sánh | hai thanh trên trục 0–8 bit: "mã ký hiệu" tám ô 1 bit; "$I(x)$" bảy mẩu 0,152 và mẩu 3,322, mốc "4,386"; ngoặc "thừa 3,6" | các ô 1 bit (viền đậm) | dòng 1 của `s01-14` |
| H31 | `zeta-troi-run-0..8.svg` (chồng lớp, chín lớp, vòng rà 2) | `s04-07` | trạng thái | trục cắt từ 0,4 tới 1 (dấu ngắt "≈" ở đầu trái), tám ô từ trái: $[0{,}4305;0{,}4783)$, …, $[0{,}81;0{,}9)$, ô `EOS` $[0{,}9;1)$, xen kẽ hai nền; nhãn "còn 7 A" dưới ô đầu, "còn 1 A" dưới ô thứ bảy, "EOS" trên ô cuối; lớp $k$ thêm chấm $\zeta_k$ vào ô $[0{,}9^{9-k};\,0{,}9^{8-k})$; chấm 8 trong ô `EOS` (vòng rà 3) | chấm 8 (viền đậm) | dòng "**Kết luận:**" của `s04-07` |

Chồng lớp (H1, H7, H11, H12, H31) dùng `figure.handrun-stack` (mục 2). Sau vòng rà 1: 32 trang có hình (`s01-06`, `s01-07`, `s01-08`, `s01-09`, `s01-14`, `s02-01`, `s02-02`, `s02-07`, `s02-08`, `s02-10`, `s03-02`, `s03-04`, `s03-06`, `s03-07`, `s04-02`, `s04-04`, `s04-07`, `s04-09`, `s05-01`, `s05-02`, `s06-01`, `s06-03`, `s06-05`, `s07-01`, `s07-02`, `s07-04`, `s07-06`, `s07-07`, `s07-08`, `s07-09`, `s07-11`, `s07-13`; `s02-01` dùng lại H4). 31 hình: 26 tệp tĩnh `*-slide.svg` và năm chồng lớp (H1 hai lớp, H7 bảy, H11 sáu, H12 năm, H31 chín; vòng rà 2), tổng 55 tệp. Mỗi mạch nội dung có ít nhất một hình (NT29): mạch 1 năm, mạch 2 năm, mạch 3 bốn, mạch 4 bốn, mạch 5 hai, mạch 6 ba, recitation chín. Các trang chạy tay `s04-06`, `s05-04`, `s05-06` dùng bảng vết hiện dần theo hàng (NT30: bảng vết là bảng tính của NT23); `s04-07` có thêm chồng lớp H31.

## 6. Từng trang

Mỗi trang ghi: mạch và bước NT-DSFA-14; mục đích; việc của sinh viên; loại nội dung NT30; nguồn trong ghi chú; mặt trang (chữ cuối hay gần cuối); hình hay fragment; ghi chú diễn giả (tóm tắt); quyết định; số đếm (bộ đếm mô phỏng, mục 10); `note-topic-id`; mục tiêu (NT34). Trang không có trường "Hình" là trang không hình.

### Mạch 1 — Mở đầu (`#/1`, 14 trang, 17 phút)

Khung NT11 (bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm) cộng bước 1–4 của NT-DSFA-14 cho hai bài toán (ghi chú §1), mỗi bài toán theo thứ tự bài toán → ví dụ → ứng dụng: giải mã duy nhất (`s01-06`, câu hỏi của mạch), giới hạn của mọi bộ nén (`s01-08`), mô hình và bộ mã (`s01-09`); mã tiền tố (`s01-07`), bài toán mã tiền tố tối ưu với bốn mã trên tệp A–E (`s01-10`), ứng dụng (`s01-11`); lượng tin (`s01-12`), bài toán mã cả thông điệp (`s01-13`), ví dụ bảy chữ A và ứng dụng (`s01-14`). Tiêu chí miễn ở vòng rà: Hiểu trực quan thuật toán, Trực quan hóa, Từ lý thuyết đến thuật toán. Ví dụ tính tay chính của mạch: tự thông tin và lượng tin của tệp A–E (`s01-12`).

#### `lec10-s01-01` — Bìa

- **Mục đích; việc của sinh viên:** nêu luận đề của bài; đọc.
- **Mặt trang:**
  - tiêu đề "Nén dữ liệu không mất thông tin", "Bài 10"
  - luận đề "Ký hiệu càng hay gặp càng tốn ít bit, nên cả tệp ngắn lại." (14 âm tiết ≤ 22, một câu, không `<br>`, `THESIS22`)
  - tên học phần, học kỳ, trường (không ghi công mmds.org: Bài 10 không dùng MMDS)
- **Ghi chú diễn giả:** nén không mất thông tin (lossless compression): bên nhận khôi phục đúng từng bit. Luận đề đúng khi số lần gặp lệch nhau (với số đếm đều, mã 3 bit đã là ngắn nhất), cho cả bốn bộ mã: Huffman tĩnh và thích nghi cho ký hiệu hay gặp từ mã ngắn hơn; mã số học thu khoảng ít hơn ở ký hiệu hay gặp, nên tốn khoảng $\log_2(1/p_s)$ bit cho mỗi lần gặp. Trên tệp A–E: 312 bit với ASCII, 87 bit với Huffman. Nguồn: ghi chú Bài 10, đoạn mở đầu và đoạn mở §1.
- **Quyết định:** thêm; luận đề viết lại từ đề xuất của `outline.md` §4.2 để đúng cả cho mã số học, nơi ký hiệu không có chuỗi bit riêng (mục 12.1). Các từ "ký hiệu", "bit", "tệp" sinh viên đã có.
- **Số đếm:** không tính (bìa). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec10-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** mạch 1, khung NT11.
- **Mục đích:** nhắc ba công cụ dùng ngay: số bit của $k$ giá trị (dùng ở `s01-05`), cấu trúc heap (mạch 2), $\ln\xi\le\xi-1$ (`s02-05`); quy ước ký hiệu.
- **Việc của sinh viên:** tính số bit cho năm ký hiệu.
- **Loại NT30:** không thuộc năm loại (nhắc lại).
- **Nguồn:** ghi chú, Kiến thức tiên quyết và câu hỏi ôn nhanh.
- **Mặt trang:**
  - "**Nhắc lại:** $k$ giá trị cần $\lceil\log_2k\rceil$ bit; LẤY-ĐỈNH, ĐẨY-VÀO trên heap cỡ $q$ tốn $O(\log q)$."
  - công thức hiển thị $\ln\xi\le\xi-1\ \ (\xi>0),\qquad\upsilon\le\lceil\upsilon\rceil<\upsilon+1$
  - "**Ký hiệu:** $\Sigma$ có $k$ ký hiệu; thông điệp $x=x_1\cdots x_n$; số đếm $f_s$."
- **Ghi chú diễn giả:** năm ký hiệu cần $\lceil\log_25\rceil=3$ bit, vì $4<5\le8$. Heap nhỏ nhất $q$ phần tử: VUN-HEAP $O(q)$; heap 5 phần tử sau hai lần LẤY-ĐỈNH và một lần ĐẨY-VÀO còn 4. Bảng chữ cái (alphabet) $\Sigma$ có thứ tự cố định. Cây nhị phân đầy đủ được nhắc tại chỗ ở `s02-07`, phân số nhị phân ở `s02-02`; thuật toán dòng một lượt (Định nghĩa 08.1) ở `s03-01`. Dấu bằng của $\ln\xi\le\xi-1$ chỉ khi $\xi=1$. Nguồn: ghi chú, Kiến thức tiên quyết, câu hỏi ôn nhanh 1–3.
- **Quyết định:** thêm; mỗi dòng nhắc đúng một kết quả dùng trong hai mạch tới; phân số nhị phân và cây đầy đủ dời tới trang dùng chúng (`s02-02`, `s02-07`) để trang dưới trần.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-01`. **Mục tiêu:** —.

#### `lec10-s01-03` — Mục tiêu học tập

- **Mặt trang:** sáu dòng, mỗi dòng động từ cộng đối tượng, ≤ 12 âm tiết (NT11, NT34), theo sáu mục tiêu của ghi chú:
  1. "Đặc tả hai bài toán nén, tính lượng tin" (9)
  2. "Dựng mã bằng Kraft, chặn độ dài bằng entropy" (11)
  3. "Chạy Huffman bằng heap, chứng minh tối ưu" (9)
  4. "Cập nhật cây thích nghi, chứng minh tăng–đổi đúng" (11)
  5. "Mã hóa bằng khoảng, chặn độ dài mã số học" (10)
  6. "Chạy mã số học nguyên với bit chờ" (8)
- **Ghi chú diễn giả:** đủ câu của sáu mục tiêu (ghi chú, Mục tiêu học tập), mỗi mục tiêu kèm mạch và bài tập theo mục 7: 1 ở mạch 1, Bài tập 10.1, 10.14; 2 ở mạch 2, Bài tập 10.2, 10.3, 10.9, 10.10, 10.11, 10.15, 10.16; 3 ở mạch 2, Bài tập 10.4, 10.8, 10.17; 4 ở mạch 3, Bài tập 10.5, 10.12, 10.18; 5 ở mạch 4, Bài tập 10.6, 10.13, 10.19; 6 ở mạch 5, Bài tập 10.7, 10.19. Mục tiêu 6 gồm cả điều kiện $N\le2^{R-2}$ trên số đếm. Nguồn: ghi chú Bài 10, Mục tiêu học tập; `exercises.md`, bảng mục tiêu.
- **Quyết định:** thêm; dạng ngắn viết lại từ `outline.md` §6.1 để giữ động từ của ghi chú (dòng 2, 3, 4) và không chép 8 từ liền của ghi chú (NT4, mục 12.1).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** Mục tiêu học tập. **Mục tiêu:** cả sáu.

#### `lec10-s01-04` — Nội dung

- **Mặt trang:** danh sách đánh số khớp `#/N`, xếp trong lưới HTML (không ảnh): mục 1 ở hàng trên; hai cột `div.ex-grid2` có tiêu đề cột "Mã từng ký hiệu" (mục 2, 3) và "Mã cả thông điệp" (mục 4, 5); mục 6, 7 ở hàng dưới.
  1. "Nén không mất thông tin: mô hình, bộ mã và hai bài toán"
  2. "Mã tiền tố tối ưu: thuật toán Huffman"
  3. "Huffman thích nghi"
  4. "Mã cả thông điệp: mã số học"
  5. "Mã số học với thanh ghi hữu hạn"
  6. "Tổng kết"
  7. "Bài tập trên lớp"
- **Ghi chú diễn giả:** mạch 2–3 giải bài toán mã tiền tố tối ưu, mạch 4–5 giải bài toán mã cả thông điệp; mạch 2, 4 là thuật toán chính, mạch 3, 5 là cải tiến khi giới hạn của thuật toán chính lộ ra: Huffman tĩnh đọc hai lượt và gửi đầu mục; mã số học với số thực cần số bit tăng theo độ dài thông điệp. Cột phải cần thiết vì mọi mã ký hiệu tốn ít nhất 1 bit mỗi ký hiệu. Bố cục hai cột lấy từ hình cấu trúc chương của ghi chú (`note-cau-truc-chuong-10.svg`), dựng lại bằng HTML. Đọc trước: ghi chú Bài 10, Mục 1. Nguồn: ghi chú Bài 10, tên các mục `##`.
- **Quyết định:** thêm; tên mạch 2–5 trùng tên mục `##` của ghi chú (`NOTECOPY` dự kiến, mục 11).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** —. **Mục tiêu:** —.

#### `lec10-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** mạch 1, khung NT11: một hộp duy nhất nêu câu hỏi trung tâm của ghi chú trên tệp A–E.
- **Việc của sinh viên:** đoán, trước khi học, tệp A–E xuống được bao nhiêu bit.
- **Mặt trang:** một hộp:
  - bảng `$s$ | A | B | C | D | E`: số lần | 15 | 7 | 6 | 6 | 5
  - "39 ký hiệu: ASCII 312 bit, mã 3 bit 117 bit."
  - "**Câu hỏi:** biết số lần gặp, tệp cần ít nhất bao nhiêu bit để đọc lại đúng?"
- **Ghi chú diễn giả:** $39\cdot8=312$, $39\cdot3=117$ (Ví dụ 10.1). A chiếm 38% tệp mà nhận 3 bit như E. Câu trả lời theo mạch, chỉ ở đây: mạch 1: đo $I(x)\approx85{,}25$ bit; mạch 2: mọi mã tiền tố tốn ít nhất $I(x)$, Huffman cho 87 bit và không mã tiền tố nào ít hơn; mạch 3: cùng mã tối ưu sau mỗi ký hiệu mà không đọc tệp hai lần; mạch 4: mã số học phát dưới $I(x)+2$ bit cho cả thông điệp; mạch 5: điều đó cài được bằng hai thanh ghi 16 bit. Câu hỏi trở lại ở `s06-01`. Nguồn: ghi chú Bài 10, đoạn mở đầu, Ví dụ 10.1, Tóm tắt chương.
- **Quyết định:** thêm; câu hỏi lấy từ câu hỏi trung tâm của ghi chú, nói trên tệp A–E để bài có một tình huống xuyên suốt.
- **Số đếm:** đo ở mục 10. **note-topic-id:** đoạn mở đầu. **Mục tiêu:** —.

#### `lec10-s01-06` — Từ mã ngắn hơn và giải mã duy nhất

- **Mạch / bước:** mạch 1; bước 1 của bài toán thứ nhất (Định nghĩa 10.1); câu hỏi của mạch (NT33).
- **Mục đích:** cho thấy từ mã ngắn cho A làm bộ giải mã mất chỗ cắt; định nghĩa giải mã duy nhất bằng một phản ví dụ.
- **Việc của sinh viên:** tìm mọi cách cắt `1011` thành từ mã trước khi lời giải hiện.
- **Loại NT30:** cấu trúc, so sánh: hình H1.
- **Nguồn:** ghi chú Định nghĩa 10.1 và đoạn sau.
- **Mặt trang:**
  - "Giải mã duy nhất (uniquely decodable): khác thông điệp thì khác dòng bit."
  - "**Câu hỏi:** `1011` đọc được mấy cách: 1, 2 hay 3?"
  - "**Lời giải:** 3: aba, ad, ca."
- **Hình:** `ba-cach-doc-run-0..1.svg` (H1); lớp 0 có thêm bảng mã nhỏ bốn hàng "a 1", "b 01", "c 101", "d 011" bên phải bốn ô bit (mỗi hàng một `<text>`), trên bảng nhãn "mã ký hiệu" (4 âm tiết); sát ngoặc tô đậm của c nhãn "1 là đầu 101" (5 âm tiết), để thuật ngữ có nghĩa trên mặt trang trước `s01-14`.
- **Fragment** (mạch mở đầu, NT-DSFA-16 c): lượt 1 hiện lớp 1 của H1 (ba hàng ngoặc); lượt 2 hiện dòng "Lời giải:".
- **Ghi chú diễn giả:** mã ký hiệu gán cho mỗi ký hiệu một chuỗi bit khác rỗng; dòng bit của thông điệp là các từ mã nối nhau (mở rộng $c^*$). Phương án 1 là nhầm "từ mã khác nhau thì đọc được"; phương án 2 bỏ sót cách cắt ca. Mã 3 bit giải mã duy nhất vì bộ giải mã cắt dòng thành đoạn 3 bit; cho A từ mã ngắn hơn thì mất cách cắt đó. Từ mã `1` của a là phần đầu của `101`: sau bit `1`, bộ giải mã chưa biết đã hết từ mã hay chưa, ý dẫn tới mã tiền tố ở `s01-07`. Nguồn: ghi chú Ví dụ 10.1, Định nghĩa 10.1.
- **Quyết định:** thêm; bảng mã nằm trên hình để mặt trang dưới trần 30; câu hỏi là một kết quả cụ thể dựa trên nhầm lẫn "từ mã khác nhau là đủ" (NT33). Sửa theo vòng rà 1 (mạch 1, mục 5): tiêu đề nối với ý cho A từ mã ngắn hơn; nhãn trên hình chỉ chỗ hỏng.
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-07` — Mã tiền tố và cây mã

- **Mạch / bước:** mạch 1; bước 1 của bài toán thứ nhất (Định nghĩa 10.5, Ví dụ 10.3).
- **Mục đích:** nêu điều kiện tiền tố chữa lỗi của `s01-06`; cho thấy mã tiền tố vẽ được thành cây.
- **Việc của sinh viên:** đọc `1100111` trên cây (D, A, E), chuỗi không có trên hình; nói vì sao trên cây nhỏ của mã a–d, bit `1` chưa đủ để phát a.
- **Loại NT30:** cấu trúc: hình H4.
- **Nguồn:** ghi chú Định nghĩa 10.5, Ví dụ 10.3.
- **Mặt trang:**
  - "Mã tiền tố (prefix code): không từ mã (codeword) là đầu của từ mã khác."
  - "Cây mã (code tree): từ mã là lá."
  - "Tới lá: ra ký hiệu, về gốc." (khẳng định của hình, NT30)
- **Hình:** `cay-ma-a-e-slide.svg` (H4, thêm theo vòng rà 1, 2): mười ô bit `0101100111` dưới cây; bốn ngoặc dưới các ô 1; 2–4; 5–7; 8–10, tên lá A, C, B, E dưới ngoặc; đường gốc tới lá C tô đậm, mũi tên từ lá C về gốc nhãn "về gốc"; góc phải một cây nhỏ của mã a–d (vòng rà 2), nút `1` (a) viền đậm nằm trên đường tới `101` (c), nhãn "a không là lá". Hình tĩnh, không chồng lớp (mạch mở đầu chỉ dùng fragment ở `s01-06`).
- **Ghi chú diễn giả:** cắt ngay khi phần đã đọc là một từ mã: `0` là A; `1`, `10` chưa là từ mã, `101` là C; `100` là B; `111` là E. Mã 3 bit là mã tiền tố; mã a, b, c, d của `s01-06` thì không, vì `1` là phần đầu của `101`. Độ sâu của một lá bằng độ dài từ mã của nó. Nguồn: ghi chú Định nghĩa 10.5, Ví dụ 10.3.
- **Quyết định:** thêm; định nghĩa và ví dụ chung một trang, hình chở cây. Sửa theo vòng rà 1 (mạch 1, mục 4): quy tắc đọc trên cây lên mặt trang, kết quả A, C, B, E trên hình. Dời lên ngay sau `s01-06` theo vòng rà 1 (toàn bài mục 6, Đ6): lỗi `1011` được chữa ở trang kế. Sửa theo vòng rà 2 (mạch 1, ưu tiên 1 mục 5): việc của sinh viên dùng chuỗi không in trên hình; H4 thêm cây nhỏ của mã a–d cho thấy vì sao mã tiền tố chữa lỗi `1011` của `s01-06`.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-08` — Không bộ nén nào rút ngắn mọi chuỗi: phải chọn trước chuỗi được ngắn

- **Mạch / bước:** mạch 1; bước 4, tính chất của mọi bộ nén (Mệnh đề 10.2).
- **Mục đích:** cho thấy bộ nén phải chọn trước những thông điệp nó rút ngắn; đó là lý do cần mô hình xác suất ở trang sau.
- **Việc của sinh viên:** đếm số chuỗi ngắn hơn 3 bit trên hình.
- **Loại NT30:** cấu trúc (đếm): hình H2.
- **Nguồn:** ghi chú Mệnh đề 10.2 và chứng minh.
- **Mặt trang:**
  - "**Mệnh đề.** Mọi đơn ánh $\varphi$ trên chuỗi $n$ bit có chuỗi $u$ với"
  - công thức hiển thị $\lvert\varphi(u)\rvert\ge n.$
  - "**Chứng minh.** $2^n$ chuỗi, chỉ $2^n-1$ chuỗi ngắn hơn."
  - "**Trực quan.** Phải chọn chuỗi được ngắn."
- **Hình:** `dem-chuoi-slide.svg` (H2), $n=3$: tám chuỗi, bảy chỗ; nhãn "bộ nén φ" trên chùm mũi tên (vòng rà 2); khẳng định của hình là dòng "Chứng minh." (hình là trường hợp $n=3$).
- **Ghi chú diễn giả:** số chuỗi ngắn hơn $n$ bit là $1+2+\cdots+2^{n-1}=2^n-1$. Với $n=3$: tám chuỗi 3 bit, bảy chuỗi ngắn hơn (một rỗng, hai chuỗi 1 bit, bốn chuỗi 2 bit). Một bộ nén vì thế phải chọn trước những thông điệp được rút ngắn, qua xác suất nó gán cho ký hiệu. HPACK đặt một bit H trước mỗi chuỗi để bên gửi chọn gửi chuỗi thô khi mã làm chuỗi dài ra (Tình huống 10.2: byte ngẫu nhiên tốn trung bình $18{,}20$ bit). Nguồn: ghi chú Mệnh đề 10.2; Tình huống 10.2; RFC 7541 §5.2.
- **Quyết định:** thêm; tính chất của mọi bộ nén đặt trước mô hình vì nó giải thích vì sao cần mô hình. Sửa theo vòng rà 1 (mạch 1, mục 6): dòng "Trực quan." nêu hệ quả (bộ nén chọn trước chuỗi nào được ngắn, nên cần mô hình); "$n$ bit" bỏ khỏi dòng chứng minh vì mệnh đề đã nói. Sửa theo vòng rà 2 (mạch 1, ưu tiên 2): nhãn "bộ nén φ" gắn $\varphi$ với hình (trang 30/30). Sửa theo vòng rà 3 (mạch 1, ưu tiên 2, mục 7): hệ quả lên tiêu đề, nối sang "xác suất cao thì ít bit".
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-09` — Mô hình xác suất và bộ mã

- **Mạch / bước:** mạch 1; bước 1, đối tượng chung của hai bài toán (Định nghĩa 10.3, Nhận xét 10.4).
- **Mục đích:** tách mô hình khỏi bộ mã; nêu bốn thành phần hai phía phải dùng chung.
- **Việc của sinh viên:** chỉ trên hình thành phần nào bộ giải mã phải tự tính lại.
- **Loại NT30:** quá trình: hình H3.
- **Nguồn:** ghi chú Định nghĩa 10.3, Nhận xét 10.4, Ví dụ 10.2.
- **Mặt trang:**
  - "Mô hình xác suất (statistical model) cho phân phối $P_t$ trước vị trí $t$; xác suất cao thì ít bit."
  - "Bộ mã (coder), bộ giải mã dùng chung bốn thứ."
- **Hình:** `mo-hinh-bo-ma-slide.svg` (H3) đổi nhãn ngoặc giữa thành bốn ô chung "bảng chữ cái", "mô hình", "quy tắc mã", "cách dừng" (mỗi ô một `<text>`); mũi tên "ACBE" → bộ mã → `0101100111` → bộ giải mã → "ACBE" (vòng rà 1: tên ký hiệu và chữ số thay hai nhãn "thông điệp" và nhãn "dòng bit"); hai mũi tên nét đứt từ đầu vào bộ mã và từ đầu ra bộ giải mã quay về ô "mô hình", một nhãn chung "đã xử lý" ở chỗ hai mũi tên nhập lại (vòng rà 2); khẳng định của hình là dòng 2.
- **Ghi chú diễn giả:** quy tắc mã phải chung: nếu bên nhận đổi từ mã của B và E, dòng `100111` đọc thành EB thay vì BE (Bài tập 10.1). mô hình tĩnh (static) giữ một bảng xác suất; mô hình thích nghi (adaptive) cập nhật sau mỗi ký hiệu theo quy tắc hai phía cùng chạy; bậc $d$ khi $P_t$ chỉ nhìn $d$ ký hiệu trước. Chữ u có xác suất $0{,}01$ dưới mô hình bậc 0, tốn khoảng $6{,}64$ bit, và $0{,}95$ sau chữ q dưới mô hình bậc 1, tốn $0{,}074$ bit (Ví dụ 10.2). Bốn thành phần: bảng chữ cái và cách gửi ký hiệu chưa có; mô hình (DEFLATE gửi độ dài từ mã ở đầu mỗi đoạn, RFC 1951 §3.2.7); quy tắc mã, gồm phá hòa và làm tròn; cách dừng, bằng ký hiệu `EOS` hay độ dài $n$. Thiếu một thành phần, bộ giải mã đọc sai dù nhận đúng từng bit (Tình huống 10.3 ở mạch 3). Nguồn: ghi chú Định nghĩa 10.3, Nhận xét 10.4, Ví dụ 10.2.
- **Quyết định:** thêm; Ví dụ 10.2 chỉ ở ghi chú diễn giả (NT23: một ví dụ tính tay mỗi mạch); bốn thành phần nằm trên hình. Sửa theo vòng rà 1 (mạch 1, mục 7): hình cho thấy bộ giải mã tự tính lại mô hình từ ký hiệu đã giải; số phần tử mang nhãn chữ còn 7. Sửa theo vòng rà 2 (mạch 1, ưu tiên 1 mục 4): dòng 1 nói xác suất dùng vào việc gì ("xác suất cao thì ít bit"), nối với `s01-08` và `s01-12`; ghi chú diễn giả nói ô "quy tắc mã": bên nhận đổi từ mã của B và E thì đọc `100111` thành EB.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-10` — Bài toán mã tiền tố tối ưu khi số đếm biết trước

- **Mạch / bước:** mạch 1; bước 1 và 2 của bài toán thứ nhất (Định nghĩa 10.6, bảng bốn mã của §1.3).
- **Mục đích:** đặc tả đầu vào, đầu ra, giới hạn; so bốn mã tiền tố trên tệp A–E.
- **Việc của sinh viên:** kiểm một hàng của bảng: $15\cdot1+24\cdot3=87$.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Định nghĩa 10.6 và bảng sau nó.
- **Mặt trang:**
  - "**Đầu vào:** $k\ge2$ ký hiệu, số đếm $f_s$."
  - "**Đầu ra:** mã tiền tố, từ mã dài $\tB{\ell_s}$, làm nhỏ nhất $\sum_sf_s\tB{\ell_s}$."
  - "Dựng mã trong $O(k\log k)$; bên nhận cần đầu mục (header)."
  - bảng `Mã | Độ dài $\ell_{\mathrm A},\ldots,\ell_{\mathrm E}$ | Phép tính | Số bit`: mã 3 bit | 3, 3, 3, 3, 3 | $39\cdot3$ | 117; `00`, `010`, `011`, `100`, `101` | 2, 3, 3, 3, 3 | $15\cdot2+(7+6+6+5)\cdot3$ | 102; `00`, `01`, `10`, `110`, `111` | 2, 2, 2, 3, 3 | $(15+7+6)\cdot2+(6+5)\cdot3$ | 89; `0`, `100`, `101`, `110`, `111` | 1, 3, 3, 3, 3 | $15\cdot1+(7+6+6+5)\cdot3$ | 87
- **Ghi chú diễn giả:** tương đương: tìm cây mã có lá là các ký hiệu, làm nhỏ nhất $\operatorname{cost}(T)=\sum_sf_s\operatorname{depth}_T(s)$; mã đó gọi là mã tiền tố tối ưu. Đầu mục là bảng số đếm hay bộ độ dài từ mã. Ba hàng giữa: $15\cdot2+24\cdot3=102$; $28\cdot2+11\cdot3=89$; $15\cdot1+24\cdot3=87$. Hàng 102 là độ dài Shannon (`s02-06`), hàng 89 là Shannon–Fano (`s02-08`), hàng 87 là Huffman (`s02-10`). Câu hỏi còn mở: có mã tiền tố nào dưới 87 bit. Nguồn: ghi chú Định nghĩa 10.6 và bảng §1.3.
- **Quyết định:** thêm; ví dụ (bước 2) chung trang với đặc tả (bước 1) để mạch 1 giữ 14 trang. Cột "Phép tính" theo vòng rà 1 (mạch 1, mục 8); câu "87 đã nhỏ nhất chưa" mở ở lead của mạch 2, không đặt dòng chỉ đường ở đây (VP). Sửa theo vòng rà 2 (mạch 1, ưu tiên 2): ô "Phép tính" ghi tổng số đếm của mỗi độ dài; tiêu đề nối $f_s$ với mô hình tĩnh. Sửa theo vòng rà 3 (mạch 1, ưu tiên 1, mục 4): tiêu đề không dùng chữ "tĩnh" trước khi định nghĩa.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-11` — Ứng dụng: mã tiền tố trong định dạng nén

- **Mạch / bước:** mạch 1; bước 3 của bài toán thứ nhất.
- **Mục đích:** cho thấy bài toán mã tiền tố tối ưu là thành phần của định dạng thật, và mỗi định dạng gửi mã theo cách riêng.
- **Việc của sinh viên:** chỉ định dạng nào không gửi gì cho bên nhận.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú bảng ứng dụng §1.3; Nhận xét 10.4.
- **Mặt trang:**
  - bảng `Định dạng | Mã cho | Bên nhận có mã nhờ`: DEFLATE (gzip, PNG) | ký tự, độ dài, khoảng cách | dãy độ dài; HPACK của HTTP/2 | chuỗi phần đầu | ghi sẵn; `pack(1)` | byte | cây đầu tệp; `compact(1)` | byte | tự dựng, không gửi
- **Ghi chú diễn giả:** DEFLATE: đoạn nén mã động gửi hai mã tiền tố (ký tự/độ dài và khoảng cách) bằng dãy độ dài từ mã, bên nhận dựng mã bằng DỰNG-MÃ (RFC 1951 §3.2.2, §3.2.7); đoạn mã cố định dùng mã ghi sẵn (§3.2.6). HPACK: một mã tiền tố cố định 257 từ mã ghi trong Phụ lục B của RFC 7541 (§5.2). `pack(1)` của illumos dựng mã từ số đếm của tệp và đặt cây giải mã ở đầu tệp nén. `compact(1)` của 4.2BSD là Huffman thích nghi một lượt (mạch 3). Nguồn: RFC 1951; RFC 7541; trang hướng dẫn `pack(1)` (illumos), `compact(1)` (4.2BSD); ghi chú §1.3.
- **Quyết định:** thêm; không số liệu hiệu năng; mỗi ô ≤ 6 từ (`CELL6`). Sửa theo vòng rà 2 (mạch 1, ưu tiên 2 mục 8): cột "Mã cho" nói mã tiền tố mã cái gì trong mỗi định dạng.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-12` — Lượng tin: tệp A–E đòi 85,25 bit, mã tốt nhất đã biết chi 87

- **Mạch / bước:** mạch 1; định nghĩa đại lượng đo của hai bài toán (Định nghĩa 10.7); ví dụ tính tay chính của mạch (Ví dụ 10.4, NT23).
- **Mục đích:** đo số bit mà mô hình đòi cho tệp A–E, để so với bảng bốn mã.
- **Việc của sinh viên:** chỉ hàng có $\ell_s<I(s)$ và hàng có $\ell_s>I(s)$; tổng chênh bao nhiêu (A thiếu 5,68, B–E thừa 7,43, tổng $87-85{,}25=1{,}75$).
- **Loại NT30:** không thuộc năm loại (định nghĩa có công thức); bảng tính.
- **Nguồn:** ghi chú Định nghĩa 10.7, đoạn sau, Ví dụ 10.4.
- **Mặt trang:**
  - "**Định nghĩa.** Tự thông tin (self-information) $I(s)=\log_2(1/p_s)$; lượng tin (information content):"
  - công thức hiển thị $\tA{I(x)}=\displaystyle\sum_s\underbrace{f_s}_{(1)}\cdot\underbrace{\tA{I(s)}}_{(2)},\qquad H=\sum_sp_s\tA{I(s)}$
  - "(1) số lần · (2) bit mỗi lần · $H$: entropy (Shannon entropy)." (`.formula-legend`)
  - bảng `$s$ | $f_s$ | $\tA{I(s)}$ | $f_s\,\tA{I(s)}$ | $\tB{\ell_s}$ | $f_s\tB{\ell_s}$` (cột $\ell_s$: mã 87 bit): A | 15 | 1,38 | 20,68 | 1 | 15; B | 7 | 2,48 | 17,35 | 3 | 21; C, D | 6 + 6 | 2,70 | 32,40 | 3 | 36; E | 5 | 2,96 | 14,82 | 3 | 15; tổng | 39 | | 85,25 | | 87
  - công thức hiển thị (dòng thay số) $p_s=f_s/39:\quad\tA{I(x)}\approx20{,}68+17{,}35+32{,}40+14{,}82\approx85{,}25<87,\qquad H=\tA{I(x)}/39\approx2{,}186$
  - "**Trực quan.** $p_s=1/8$: một trong 8 khả năng, 3 bit."
- **Ghi chú diễn giả:** ô $\ell_{\mathrm A}=1$ viền đậm: A nhận ít bit hơn $I(\mathrm A)\approx1{,}38$, mã chỉ bù trừ giữa các ký hiệu, không thắng được trên tổng. mô hình $p_s=f_s/39$ lấy từ chính tệp; khi đó $\sum_sf_s\ell_s=n\bar\ell$ và $I(x)=nH$. Hàng C, D gộp vì hai ký hiệu cùng số đếm; phần góp của mỗi ký hiệu là $16{,}20$. 87 bit của Huffman hơn $I(x)$ chưa tới 2 bit; hai bài toán của bài so mã với $I(x)$. Với mô hình thay đổi theo vị trí, $I(x)$ cộng $-\log_2p_{t,x_t}$ trên từng vị trí. Nguồn: ghi chú Định nghĩa 10.7, Ví dụ 10.4.
- **Quyết định:** thêm; bảng gộp C, D để ≤ 5 hàng; độ dài trung bình $\bar\ell$ định nghĩa ở `s02-04`, nơi dùng nó. Sửa theo vòng rà 1 (mạch 1, mục 1): $I(s)$ định nghĩa theo xác suất của mô hình, tệp A–E thay $p_s=f_s/39$ ở dòng thay số; hai cột $\ell_s$, $f_s\ell_s$ của mã 87 bit đặt cạnh $I(s)$ (A được 1 bit < 1,38; B–E được 3 bit > $I(s)$), hàng tổng 85,25 so với 87; dòng "Trực quan." nối $\log_2$ với $\lceil\log_2k\rceil$ của `s01-02`. Sửa theo vòng rà 2 (mạch 1, ưu tiên 1 mục 1): hàng C, D ghi cả hai chữ nên cột cộng ra 39, 85,25 và 87; nghĩa của phép so 85,25 với 87 lên tiêu đề (không tính số đếm); ô $\ell_{\mathrm A}=1$ viền đậm. Sửa theo vòng rà 3 (mạch 1, ưu tiên 1, mục 2): $H=I(x)/39$ ở dòng thay số; tiêu đề "mã tốt nhất đã biết"; việc của sinh viên không còn đọc đáp số in sẵn.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-13` — Bài toán mã cả thông điệp: khi $p_s$ gần 1, mã ký hiệu thừa nhiều

- **Mạch / bước:** mạch 1; bước 1 của bài toán thứ hai (Định nghĩa 10.8).
- **Mục đích:** đặc tả bài toán so độ dài mã với $I(x)$ trên cả thông điệp, không theo từng ký hiệu.
- **Việc của sinh viên:** tệp A–E lặp 10 lần: mã 87 bit thừa bao nhiêu, có đạt đầu ra không (thừa 17,5 bit, tăng theo $m$, không đạt).
- **Loại NT30:** không thuộc năm loại (đặc tả).
- **Nguồn:** ghi chú Định nghĩa 10.8 và câu trước.
- **Mặt trang:**
  - "**Đầu vào:** $x$ tận cùng `EOS` (end of stream); mô hình $P_t$."
  - "**Đầu ra:** $c(x)$ không là đầu mã thông điệp khác:"
  - công thức hiển thị $\lvert c(x)\rvert\le\underbrace{\tA{I(x)}}_{(1)}+\underbrace{C}_{(2)}$
  - "(1) mô hình đòi · (2) không theo $n$." (`.formula-legend`)
  - công thức hiển thị (dòng thay số) $\text{A–E}\times m:\quad87\,m-\tA{85{,}25\,m}=1{,}75\,m;\qquad\tA{I(x)}=\sum_t\log_2\bigl(1/p_{t,x_t}\bigr)$
  - "Số nguyên cỡ cố định, $O(1)$ phép mỗi ký hiệu."
- **Ghi chú diễn giả:** `EOS` đứng ở cuối và chỉ ở đó, để bộ giải mã biết lúc dừng. Điều kiện không là phần đầu cho phép nối nhiều thông điệp trên một dòng. Mã tiền tố trên từng ký hiệu chỉ bảo đảm thừa dưới $n$ bit (Hệ quả 10.19 ở mạch 2), tăng theo độ dài; bài toán thứ hai đòi phần thừa không theo $n$. Giới hạn số nguyên có số bit cố định là thứ mạch 4 chưa đạt và mạch 5 đạt. Nguồn: ghi chú Định nghĩa 10.8.
- **Quyết định:** thêm; ví dụ bảy chữ A ở trang sau cùng ứng dụng, để trang dưới trần 40. Sửa theo vòng rà 1 (mạch 1, mục 2): công thức có hai nhãn (NT31); tiêu đề nói vì sao đòi hằng số $C$ (mã ký hiệu thừa tăng theo $n$, `s01-14`). Sửa theo vòng rà 2 (mạch 1, ưu tiên 1 mục 2; toàn bài, Đ4, vấn đề 4): lý do của bài toán thứ hai lên tiêu đề; "số nguyên cỡ cố định" (giới hạn tài nguyên mà mạch 5 bám vào). Sửa theo vòng rà 3 (mạch 1, ưu tiên 1, mục 3; ưu tiên 2, mục 9): dòng thay số cho thấy cả mã tốt nhất đã biết thừa $1{,}75\,m$ khi tệp lặp $m$ lần (lý do của hằng số $C$), và $I(x)$ khi $P_t$ đổi theo vị trí.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

#### `lec10-s01-14` — Bảy chữ A và mã số học trong định dạng nén

- **Mạch / bước:** mạch 1; bước 2 và 3 của bài toán thứ hai (Ví dụ 10.5, bảng ứng dụng §1.4).
- **Mục đích:** cho một thông điệp mà mọi mã ký hiệu tốn gần gấp đôi $I(x)$; nêu hai định dạng dùng mã số học.
- **Việc của sinh viên:** dùng dòng thứ hai, tính phần thừa của mã ký hiệu khi $n=100$ (≥ 101 bit so với $I(x)\approx18{,}5$: thừa hơn 82 bit).
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Ví dụ 10.5, bảng ứng dụng §1.4.
- **Mặt trang:**
  - "Bảy chữ A rồi `EOS`: mã ký hiệu (symbol code) ít nhất 8 bit." (khẳng định của hình, NT30)
  - công thức hiển thị (dòng thay số) $p_{\mathrm A}=0{,}9,\ p_{\texttt{EOS}}=0{,}1:\quad\tA{I(x)}=7\cdot\tA{I(\mathrm A)}+\tA{I(\texttt{EOS})}=7\cdot0{,}152+3{,}322\approx4{,}386$
  - công thức hiển thị $\mathrm A^n\,\texttt{EOS}:\quad\lvert c^*(x)\rvert\ge n+1,\qquad\tA{I(x)}\approx0{,}152\,n+3{,}32,\qquad\lvert c^*(x)\rvert-\tA{I(x)}\ge0{,}848\,n-2{,}32$
  - bảng `Định dạng | Mã số học (arithmetic coding)`: LZMA | bit, thích nghi; AV1 | ký hiệu, thích nghi
- **Hình:** `bay-chu-a-thanh-slide.svg` (H30): hai thanh ngang trên cùng trục 0–8 bit; thanh trên nhãn "mã ký hiệu": tám ô rộng 1 bit, dưới ô "A" … "A", "EOS", các ô viền đậm; thanh dưới nhãn "$I(x)$": bảy mẩu rộng 0,152 và một mẩu 3,322 cho `EOS`, mốc "4,386"; ngoặc giữa 4,386 và 8 nhãn "thừa 3,6"; vòng rà 2: nhãn "≥ 1 bit" trên một ô của thanh "mã ký hiệu", ngoặc dưới bảy mẩu hẹp nhãn "7 × 0,152", mẩu `EOS` nhãn "3,322".
- **Ghi chú diễn giả:** LZMA mã từng bit bằng mã số học vì mã ký hiệu trên bảng hai chữ 0, 1 luôn tốn 1 bit cho mỗi bit. $I(x)=-7\log_20{,}9-\log_20{,}1\approx7\cdot0{,}152+3{,}322\approx4{,}386$ bit. Mọi từ mã có ít nhất 1 bit, nên tám ký hiệu tốn ít nhất 8 bit, gần gấp đôi $I(x)$; mạch 4 mã thông điệp này bằng 6 bit. LZMA và LZMA2 của định dạng xz dùng mã khoảng (range coding), một mã số học trên từng bit nhị phân, cập nhật xác suất sau mỗi bit (đặc tả LZMA, phần "Range Decoder"). AV1 mã từng ký hiệu và cập nhật xác suất tích lũy sau mỗi ký hiệu (đặc tả AV1, mục "Symbol decoder"). Nguồn: ghi chú Ví dụ 10.5, bảng §1.4; LZMA specification (LZMA SDK); AV1 Bitstream and Decoding Process Specification.
- **Quyết định:** thêm; ví dụ và ứng dụng chung trang (NT-DSFA-14 cho phép hai bước chung một trang). Sửa theo vòng rà 1 (mạch 1, mục 3): hình hai thanh cho phần thừa tới 1 bit mỗi ký hiệu; dòng thay số cho $I(x)$; LZMA2 và cách cập nhật xác suất ở ghi chú diễn giả. Có hình: trần 30. Sửa theo vòng rà 2 (mạch 1, ưu tiên 1 mục 3; toàn bài, Đ3, vấn đề 1): dòng thay số ghi tên đại lượng, dòng hiển thị cho $n$ chữ A cho thấy phần thừa khoảng $0{,}85\,n$ tăng theo $n$; bảng ứng dụng ghi mã số học đi cùng mô hình thích nghi; H30 thêm ba nhãn. Sửa theo vòng rà 3 (mạch 1, ưu tiên 1, mục 1): dòng hiển thị thứ hai viết $c^*$ (mã ký hiệu áp từng ký hiệu) và phần thừa $\ge0{,}848\,n-2{,}32$ tăng theo $n$; việc của sinh viên tính phần thừa khi $n=100$ (đáp số không in sẵn). Bảng ứng dụng giữ "thích nghi" (trang 30/30).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-02`. **Mục tiêu:** 1.

### Mạch 2 — Mã tiền tố tối ưu: thuật toán Huffman (`#/2`, 14 trang, 28 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán thứ nhất: tính chất (bước 4: `s02-01`–`s02-07`; `s02-07` là tính chất đổi chỗ và co của cây tối ưu, gốc của ý tưởng), ý tưởng (bước 5: `s02-08`), listing (bước 6: `s02-09`), chạy tay (`s02-10` ▶), cài đặt và chi phí (bước 7 và 8: `s02-11`), đánh giá tính đúng (bước 8: `s02-12`), bài tập (bước 10: `s02-13`). Chi phí đứng trước tính đúng là lệch có chủ ý (mục 0, điểm 7), khác thứ tự của mạch 3–5. Bước 9 (cải tiến) là mạch 3. Ví dụ tính tay chính của mạch: tệp A–E, dùng cho Kraft, độ dài Shannon, chạy Huffman và phép đổi chỗ.

#### `lec10-s02-00` — Mã tiền tố tối ưu: thuật toán Huffman (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 2, `id="mach-2"`, `#/2`.
- **Mặt trang:** "2." · "Mã tiền tố tối ưu: thuật toán Huffman" · keys "bất đẳng thức Kraft · cận dưới entropy · độ dài Shannon · thuật toán Huffman · mã tiền tố tối ưu" (NT-DSFA-17: không dòng dẫn).
- **Ghi chú diễn giả:** ý cốt lõi: cận dưới và cận trên kẹp độ dài mọi mã tiền tố quanh lượng tin, rồi Huffman ghép dần hai nút nhẹ nhất để được mã ngắn nhất. Kế thừa bài toán mã tiền tố tối ưu, bốn mã ứng viên và lượng tin $I(x)$ của mạch mở đầu. Trao cho mạch 3: mã Huffman tối ưu, nhưng cần hai lượt đọc và đầu mục. Nguồn: ghi chú §2.
- **Quyết định:** thêm. **Số đếm:** không tính. **note-topic-id:** `lec-10-topic-03`. Lead và keys sửa theo vòng rà 1 (mạch 2, A.3, D.0): câu hỏi "87 đã nhỏ nhất chưa" và lộ trình của mạch lên trang tiêu đề. Vòng rà 3 (NT-DSFA-17, người dùng 2026-12-23): bỏ dòng dẫn, ý cốt lõi sang ghi chú diễn giả; keys là kiến thức sinh viên nắm được sau mạch, thuật ngữ của ghi chú, không số hay đối tượng của ví dụ.

#### `lec10-s02-01` — Mã tiền tố giải mã tức thời

- **Mạch / bước:** mạch 2; bước 4, tính chất (Mệnh đề 10.9).
- **Mục đích:** nối mã tiền tố với cây mã và với giải mã duy nhất; chỉ ra chiều ngược sai.
- **Việc của sinh viên:** nói vì sao sau bit `0` của mã `0`, `01` phải chờ bit sau; câu hỏi "mã không tiền tố có ngắn hơn không" được trả lời ở `s02-04` (McMillan).
- **Loại NT30:** cấu trúc: hình H4 (dùng lại).
- **Nguồn:** ghi chú Mệnh đề 10.9 và đoạn sau.
- **Mặt trang:**
  - "**Nhắc lại:** mã tiền tố làm nhỏ nhất $\operatorname{cost}(T)=\sum_sf_s\ell_s$."
  - "Trên hình: tới lá thì phát." (khẳng định của hình, NT30)
  - "Mã `0`, `01` giải mã duy nhất mà không là mã tiền tố."
- **Hình:** `cay-ma-a-e-slide.svg` (H4), thêm nhãn "tới lá: phát" trên một lá (vòng rà 2) và nhãn "độ sâu ℓ = 3" cạnh lá C (vòng rà 3: $\ell_s$ là độ sâu của lá); khẳng định của hình là dòng 2.
- **Ghi chú diễn giả:** phần (a): nút trong của cây mã là tiền tố thực sự của một từ mã, nên với mã tiền tố, các lá đúng là các từ mã. Phần (b): quy nạp theo độ dài hai thông điệp có cùng dòng bit; từ mã đầu của hai thông điệp là tiền tố của nhau nên trùng nhau. Phần (c): đi từ gốc theo bit, tới lá thì phát ký hiệu và quay về gốc; giải mã $c^*(x)$ tốn $\lvert c^*(x)\rvert$ bước. Mã `0`, `01`: mỗi bit 0 mở một từ mã, nên giải mã duy nhất, nhưng sau `0` phải chờ bit sau mới biết là `0` hay `01`. Nguồn: ghi chú Mệnh đề 10.9.
- **Quyết định:** thêm; ba phần của mệnh đề gói trong hai dòng, chứng minh ở ghi chú diễn giả (kết quả phụ). Sửa theo vòng rà 2 (mạch 2, "bài toán đang giải không rút ra được"; D.1): dòng "Bài toán:" nhắc đầu vào, đầu ra của mạch và định nghĩa $\operatorname{cost}(T)$ dùng ở `s02-07`; mệnh đề "tới lá thì phát" thành nhãn trên H4 và câu "Trên hình:", để trang không lặp `s01-07`. Gộp trang vào `s02-02` không làm (mục 19). Sửa theo vòng rà 3 (mạch 2, a, D): nhãn "Nhắc lại:" (nhãn được phép, mục 2) thay "Bài toán:"; nghĩa độ sâu của $\ell_s$ thành nhãn trên H4.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

#### `lec10-s02-02` — Khoảng mã của một từ mã

- **Mạch / bước:** mạch 2; bước 4, đối tượng của Kraft (Định nghĩa 10.10).
- **Mục đích:** biến điều kiện tiền tố thành điều kiện hình học: các khoảng mã rời nhau.
- **Việc của sinh viên:** đọc khoảng mã của `101` trên hình.
- **Loại NT30:** quan hệ không gian: hình H5.
- **Nguồn:** ghi chú Định nghĩa 10.10, hình `note-cay-ma-khoang-kraft.svg`, đoạn đầu chứng minh Định lý 10.11.
- **Mặt trang:**
  - "Khoảng mã (code interval) $J(u)$: các số nhị phân $0{,}u\ldots$ trong $[0;1)$, rộng $2^{-\lvert u\rvert}$."
  - "Trên hình: tiền tố khi và chỉ khi khoảng mã rời nhau; mã a–d chồng nhau." (khẳng định của hình)
- **Hình:** `khoang-kraft-slide.svg` (H5, thêm thanh thứ hai theo vòng rà 1): thanh 1 của mã A–E như cũ; thanh 2 nhãn "mã a–d": $J(\texttt1)=[\tfrac12;1)$ nền nhạt chứa $J(\texttt{101})=[\tfrac58;\tfrac34)$ viền đậm nhãn "chồng"; $J(\texttt{01})=[\tfrac14;\tfrac12)$ chứa $J(\texttt{011})=[\tfrac38;\tfrac12)$; tên "a", "b", "c", "d" ghi trong đoạn của mỗi từ mã (tên lá không tính nhãn; vòng rà 3).
- **Ghi chú diễn giả:** chuỗi `101` đọc như số nhị phân $0{,}101_2=5/8$; $J(u)=[z(u);\,z(u)+2^{-\lvert u\rvert})$ với $z(u)=\sum_ib_i2^{-i}$; $J(\texttt{101})=[0{,}625;\,0{,}75)$. Nếu $u$ là tiền tố của $u'$ thì $J(u')\subseteq J(u)$; nếu không chuỗi nào là tiền tố của chuỗi kia thì hai khoảng rời nhau. Năm từ mã của A–E cho năm khoảng phủ kín $[0;1)$: $\tfrac12+4\cdot\tfrac18=1$. Mã a `1`, b `01`, c `101`, d `011` của `s01-06`: `1` là tiền tố của `101`, nên $J(\texttt{101})\subset J(\texttt1)$; đó là lý do dòng `1011` đọc được ba cách. Nguồn: ghi chú Định nghĩa 10.10, chứng minh Định lý 10.11.
- **Quyết định:** thêm; tách khỏi trang Kraft để mỗi trang dưới trần (NT17) và hình chở phần chứng minh. Sửa theo vòng rà 1 (mạch 2, D.1): "nhị phân" tránh đọc $0{,}u$ là số thập phân; thanh mã a–d cho thấy chiều ngược của "khi và chỉ khi" và nối với câu hỏi `1011`.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

#### `lec10-s02-03` — Bất đẳng thức Kraft

- **Mạch / bước:** mạch 2; bước 4, tính chất chính của bài toán thứ nhất (Định lý 10.11).
- **Mục đích:** cho điều kiện cần và đủ trên bộ độ dài để có mã tiền tố.
- **Việc của sinh viên:** tính $K$ của $(1,1,2)$ và kết luận.
- **Loại NT30:** không thuộc năm loại (định lý có công thức).
- **Nguồn:** ghi chú Định lý 10.11, Ví dụ 10.6.
- **Mặt trang:**
  - "**Định lý.** Mã tiền tố có tổng Kraft (Kraft sum)"
  - công thức hiển thị $K=\displaystyle\sum_s\underbrace{2^{-\tB{\ell_s}}}_{(1)}\le1.$
  - "(1) độ rộng khoảng mã của $s$." (`.formula-legend`)
  - "Ngược lại, $K\le1$ thì dựng được mã tiền tố trên bộ độ dài đó."
  - công thức hiển thị (dòng thay số) $(1,3,3,3,3):\ \tfrac12+4\cdot\tfrac18=1;\quad(1,2,3,3):\ K=1,\ \texttt{0},\texttt{10},\texttt{110},\texttt{111};\quad(1,1,2):\ \tfrac12+\tfrac12+\tfrac14=1{,}25>1$
  - "**Trực quan.** Khoảng mã rời nhau, nằm trong $[0;1)$."
- **Ghi chú diễn giả:** bất đẳng thức Kraft (Kraft inequality). Phần (a): các khoảng mã rời nhau trong $[0;1)$ (`s02-02`), nên tổng độ rộng không quá 1. Phần (b) là DỰNG-MÃ ở `s02-06`. $(1,1,2)$ không có mã tiền tố: hai từ mã 1 bit đã dùng hết `0` và `1`. Mã a, b, c, d của `s01-06` có $K=1$ mà không là mã tiền tố; $K\le1$ chỉ bảo đảm có một mã tiền tố cùng bộ độ dài, ở đây `0`, `10`, `110`, `111`. Bất đẳng thức McMillan: phần (a) còn đúng với mọi mã giải mã duy nhất, nên tìm mã ngắn nhất chỉ cần xét mã tiền tố. Nguồn: ghi chú Định lý 10.11, Ví dụ 10.6, đoạn sau; EE398A bài 1.
- **Quyết định:** thêm; công thức dạng chú giải (a), một nhãn (NT31). Dòng thay số thêm bộ độ dài của mã a–d (vòng rà 1, mạch 2, D.2): $K\le1$ chỉ bảo đảm có một mã tiền tố cùng bộ độ dài.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

#### `lec10-s02-04` — Cận dưới entropy

- **Mạch / bước:** mạch 2; bước 4, tính chất (Định lý 10.12).
- **Mục đích:** chặn dưới mọi mã tiền tố bằng $I(x)$; trả lời một nửa câu hỏi trung tâm.
- **Việc của sinh viên:** đọc từ định lý: tệp A–E không xuống dưới 85,25 bit với mã tiền tố.
- **Loại NT30:** không thuộc năm loại (định lý).
- **Nguồn:** ghi chú Định nghĩa 10.7 (độ dài trung bình), Định lý 10.12.
- **Mặt trang:**
  - "Độ dài trung bình (average code length) $\bar\ell$:"
  - công thức hiển thị $p_s=f_s/n,\qquad H=\sum_sp_s\tA{I(s)},\qquad\bar\ell=\sum_sp_s\tB{\ell_s}$
  - "**Định lý.** Mã tiền tố, cả mã giải mã duy nhất, có $\bar\ell\ge H$; bằng khi $p_s=2^{-\ell_s}$."
  - "McMillan: chỉ cần xét mã tiền tố."
  - công thức hiển thị $n=39:\quad\displaystyle\sum_sf_s\tB{\ell_s}\ge\tA{I(x)}\approx85{,}25$
  - "**Trực quan.** Ngắn chỗ này thì dài chỗ khác."
- **Ghi chú diễn giả:** nhắc $I(x)=nH$ khi $p_s=f_s/n$ (`s01-12`). Dấu bằng cần mọi $p_s$ là lũy thừa của $\tfrac12$, điều tệp A–E không có, nên mọi mã tiền tố của nó tốn hơn hẳn 85,25 bit. Bỏ điều kiện tiền tố thì cận sai: với $P=(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$, mã `0`, `01`, `10`, `11` có $\bar\ell=1{,}5<H=1{,}75$, nhưng $K=1{,}25>1$, mã đó không giải mã duy nhất. Theo McMillan (Nhận xét 10.44), mọi mã giải mã duy nhất có $K\le1$, nên Định lý 10.11(b) cho một mã tiền tố cùng bộ độ dài: đó là lý do của dòng "chỉ cần xét mã tiền tố". Cận cũng đúng cho mọi mã giải mã duy nhất, nên mã `0`, `01` hay mã không tiền tố nào khác cũng không xuống dưới 85,25 bit trên A–E. Nguồn: ghi chú Định lý 10.12 và đoạn sau.
- **Quyết định:** thêm; phản ví dụ khi bỏ giả thiết ở ghi chú diễn giả để trang dưới trần. Sửa theo vòng rà 1 (mạch 2, A.5, D.3): nhắc lại $p_s$, $H$; định lý nêu cả mã giải mã duy nhất, trả lời câu hỏi do mã `0`, `01` của `s02-01` đặt ra. Sửa theo vòng rà 2 (mạch 2, D.4, "vì sao chỉ xét mã tiền tố không rút ra được"): định lý nêu cả mã giải mã duy nhất và hệ quả "chỉ cần xét mã tiền tố"; dòng "Trực quan." cũ ("lệch thì tốn thêm") sai với A ($\ell_{\mathrm A}<I(\mathrm A)$), thay bằng ý bù trừ; $p_s$, $H$, $\bar\ell$ vào công thức hiển thị (trần 40). Sửa theo vòng rà 3 (mạch 2, C.4): dòng hệ quả gọi tên McMillan, vì "chỉ cần xét mã tiền tố" suy từ Kraft cho mã giải mã duy nhất, không từ cận entropy; chuyển hẳn dòng này sang trang Kraft ghi ở mục 21 (trang Kraft 40/40).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

#### `lec10-s02-05` — Ý tưởng chứng minh: cận dưới entropy

- **Mạch / bước:** mạch 2; bước 4, chứng minh của tính chất chính (NT6).
- **Mục đích:** ba bước: gộp hai tổng, chặn logarit, dùng Kraft.
- **Việc của sinh viên:** chỉ bước dùng giả thiết tiền tố.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú chứng minh Định lý 10.12.
- **Mặt trang:** danh sách đánh số:
  1. "Gộp hai tổng:" công thức hiển thị $\bar\ell-H=\displaystyle\sum_sp_s\bigl(\tB{\ell_s}-\tA{I(s)}\bigr)=\sum_sp_s\underbrace{\log_2\frac{p_s}{2^{-\ell_s}}}_{(1)}$; "(1) độ lệch của $\ell_s$ khỏi $\tA{I(s)}$." (`.formula-legend`)
     - công thức hiển thị (mã 87 bit) $\displaystyle\sum_sf_s\bigl(\ell_s-I(s)\bigr)=\underbrace{-5{,}68}_{\mathrm A}+\underbrace{3{,}65}_{\mathrm B}+1{,}80+1{,}80+0{,}18=1{,}75$
     - "Số hạng A âm: cần Kraft."
  2. "$\xi_s=2^{-\ell_s}/p_s$, $\ln\xi\le\xi-1$:" công thức hiển thị $\underbrace{-\log_2\xi_s}_{(1)}\ \ge\ \dfrac{1-\xi_s}{\ln2}$, rồi $\displaystyle\sum_sp_s\xi_s=\sum_s2^{-\ell_s}=K,\qquad\bar\ell-H\ge\dfrac{1-K}{\ln2}$
  3. "Kraft cho $K\le1$, nên $\bar\ell\ge H$."
  4. "Dấu bằng khi mọi $\xi_s=1$, tức $p_s=2^{-\ell_s}$."
  - công thức hiển thị (dòng thay số) $\text{87 bit, }K=1:\ 2{,}231-2{,}186\approx0{,}045\ge0;\qquad\text{Shannon, }K=0{,}75:\ 2{,}615-2{,}186\approx0{,}429\ge\tfrac{0{,}25}{\ln2}\approx0{,}361$
- **Ghi chú diễn giả:** gộp hai tổng dùng $\ell_s=-\log_22^{-\ell_s}$. Chặn từng logarit: $\sum_sp_s\log_2\xi_s\le\frac1{\ln2}\sum_sp_s(\xi_s-1)=\frac{K-1}{\ln2}$, rồi đổi dấu. Dùng Kraft là chỗ duy nhất cần điều kiện tiền tố, qua Định lý 10.11(a). Dấu bằng: cả hai bất đẳng thức thành đẳng thức khi và chỉ khi mọi $\xi_s=1$, và khi đó $K=\sum_sp_s=1$. Nguồn: ghi chú chứng minh Định lý 10.12.
- **Quyết định:** thêm; bốn bước theo nhãn bước của ghi chú (gộp hai tổng, chặn từng logarit, dùng Kraft, dấu bằng). Sửa theo vòng rà 1 (mạch 2, A.4, D.4): bước 1 viết cả dạng $\ell_s-I(s)$; bảng số cho thấy số hạng của A âm nên phải dùng Kraft; bước 2 có dòng $\sum_sp_s\xi_s=K$; dòng thay số gọi "mã 87 bit" (Huffman chưa giới thiệu) và thêm mã Shannon $K=0{,}75$. Sửa theo vòng rà 3 (mạch 2, D.5): bước 2 có dòng hiển thị $-\log_2\xi_s\ge(1-\xi_s)/\ln2$ với nhãn (1), mắt xích đổi chiều.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

#### `lec10-s02-06` — Độ dài Shannon và DỰNG-MÃ

- **Mạch / bước:** mạch 2; bước 4, cận trên (Định lý 10.13) và phần (b) của Kraft.
- **Mục đích:** dựng một mã tiền tố tốn dưới $I(x)+n$ bit chỉ từ bộ độ dài.
- **Việc của sinh viên:** kiểm hàng E: $5/8=0{,}101_2$ cho `101`.
- **Loại NT30:** quá trình: bảng tính.
- **Nguồn:** ghi chú Định lý 10.13, Định lý 10.11(b), Ví dụ 10.6, Ví dụ 10.7.
- **Mặt trang:**
  - "**Định lý.** Độ dài Shannon (Shannon code length) $\ell_s=\lceil\tA{I(s)}\rceil$ có $K\le1$ và $\bar\ell<H+1$."
  - "DỰNG-MÃ: từ mã $i$ là $\ell_i$ bit đầu của"
  - công thức hiển thị $z_i=\displaystyle\sum_{j<i}2^{-\tB{\ell_j}},\qquad\tB{\ell_1}\le\tB{\ell_2}\le\cdots\le\tB{\ell_k}$
  - bảng `$s$ | $I(s)$ | $\lceil I(s)\rceil$ | $z_i$ nhị phân | từ mã`: A | 1,38 | 2 | 0,000 | `00`; B | 2,48 | 3 | 0,010 | `010`; C | 2,70 | 3 | 0,011 | `011`; D | 2,70 | 3 | 0,100 | `100`; E | 2,96 | 3 | 0,101 | `101`; trống | | | 0,110 | `11`
  - công thức hiển thị $2^{-\lceil I(s)\rceil}\le2^{-I(s)}=p_s\ \Rightarrow\ K\le\sum_sp_s=1$
  - công thức hiển thị (dòng thay số) $15\cdot2+24\cdot3=102,\qquad85{,}25\le102<124{,}25$
  - "**Trực quan.** Làm tròn lên bỏ trống $\tfrac14$."
- **Ghi chú diễn giả:** $\ell_s\ge I(s)$ cho $2^{-\ell_s}\le p_s$, nên $K\le\sum_sp_s=1$; $\ell_s<I(s)+1$ cho $\bar\ell<H+1$. DỰNG-MÃ sắp ký hiệu theo cặp (độ dài, thứ tự trong $\Sigma$); $2^{\ell_i}z_i$ là số nguyên vì mọi $2^{-\ell_j}$ với $j<i$ là bội của $2^{-\ell_i}$. Khoảng $[0{,}75;1)$ còn trống là khoảng mã của `11` (hàng "trống" của bảng). Chi phí của DỰNG-MÃ: sắp $k$ độ dài $O(k\log k)$, mỗi từ mã $O(1)$ (Mệnh đề 10.20). Hai phía biết cùng bộ độ dài thì có cùng mã, nên DEFLATE chỉ gửi độ dài (RFC 1951 §3.2.2). Mã 102 bit không tối ưu: mã của `s01-07` tốn 87. Nguồn: ghi chú Định lý 10.11, 10.13, Ví dụ 10.6, 10.7.
- **Quyết định:** thêm; DỰNG-MÃ đứng cạnh độ dài Shannon để bảng dựng mã có dữ liệu A–E (một ví dụ mỗi mạch, NT23). Sửa theo vòng rà 1 (mạch 2, D.5): cột $z_i$ viết nhị phân để thấy "bit đầu của $z_i$"; hàng "trống" cho thấy phần bỏ phí; chi phí của DỰNG-MÃ ở ghi chú diễn giả (trang 40/40). Sửa theo vòng rà 2 (toàn bài, Đ7; mạch 2, D.6): công thức hiển thị cho lý do $K\le1$. Đầu cột "$s$ theo $\ell$ tăng" không thêm (trần 40). Sửa theo vòng rà 3 (mạch 2, D.6): điều kiện sắp $\ell_1\le\cdots\le\ell_k$ ở công thức $z_i$ (bước "sắp" của DỰNG-MÃ), cột $I(s)$ để kiểm phép làm tròn (số trong ô không tính).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

#### `lec10-s02-07` — Cây tối ưu: đổi chỗ hai lá và co một cặp

- **Mạch / bước:** mạch 2; bước 4, tính chất của cây tối ưu (Ví dụ 10.9, Bổ đề 10.15–10.17), đứng trước ý tưởng vì nó là gốc của ý tưởng ghép hai nút nhẹ nhất (vòng rà 1, mạch 2, lệch 1).
- **Mục đích:** cho hai phép biến đổi cây và tác động của chúng lên chi phí.
- **Việc của sinh viên:** từ cây 107 bit, tính $\Delta$ khi đổi A với E.
- **Loại NT30:** so sánh: hình H8.
- **Nguồn:** ghi chú Ví dụ 10.9, Bổ đề 10.15, 10.16, 10.17.
- **Mặt trang:**
  - công thức hiển thị $\Delta=\operatorname{cost}(T_{s\leftrightarrow s'})-\operatorname{cost}(T)=\underbrace{(f_s-f_{s'})}_{(1)}\underbrace{(d_{s'}-d_s)}_{(2)}$
  - "(1) chênh số đếm · (2) chênh độ sâu." (`.formula-legend`)
  - công thức hiển thị (dòng thay số) $(15-5)(1-3)=-20=87-107$
  - "**Trực quan.** Hai lá nhẹ nhất xuống đáy: chi phí không tăng."
  - "Co hai lá anh em: chi phí giảm $f_{s_1}+f_{s_2}$." (khẳng định của hình)
- **Hình:** `doi-cho-co-slide.svg` (H8, vẽ lại theo vòng rà 1): trái, cây 107 bit (A sâu 3, E sâu 1), mũi tên hai chiều A ↔ E, nhãn "đổi", "−20"; giữa, cây 87 bit (cây H4), vòng nét đứt quanh cặp lá sâu nhất D, E, nhãn "hai lá nhẹ nhất"; phải, cây co D, E thành lá "DE 11", nhãn "co", "76 bit", mũi tên ngược về ô giữa nhãn "gắn lại"; chú thích chung "87 = 76 + 11". Bảy phần tử có nhãn.
- **Ghi chú diễn giả:** $T_{s\leftrightarrow s'}$ là cây $T$ với lá $s$ (độ sâu $d_s$) và lá $s'$ (độ sâu $d_{s'}$) đổi chỗ. Nhắc cây nhị phân đầy đủ (full binary tree): mọi nút trong có hai con. Bổ đề 10.15: cây tối ưu với mọi $f_s\ge1$ là cây đầy đủ, vì nút trong một con thì nối con lên giảm chi phí. Bổ đề 10.16: lấy hai lá anh em sâu nhất (có nhờ Bổ đề 10.15), đổi $s_1$, $s_2$ vào đó; mỗi phép đổi có $\Delta\le0$ vì ký hiệu nhẹ hơn đi xuống sâu hơn. Bổ đề 10.17: hai lá ở độ sâu $d+1$ thành một lá ở độ sâu $d$, chi phí giảm $(f_{s_1}+f_{s_2})(d+1)-(f_{s_1}+f_{s_2})d$. Trên A–E, co D, E: $87=76+11$. Hệ quả của dòng "Trực quan.": có cây tối ưu với hai lá nhẹ nhất là anh em sâu nhất (Bổ đề 10.16); dòng cuối là Bổ đề 10.17. Nguồn: ghi chú Ví dụ 10.9, Bổ đề 10.15–10.17.
- **Quyết định:** thêm; ba bổ đề phụ gói vào hai dòng kết luận và hình, chứng minh ở ghi chú diễn giả. Sửa theo vòng rà 1 (mạch 2, D.6): dời lên trước ý tưởng; ví dụ đi theo chiều cải thiện trên cây 107 bit, không dùng cây Huffman chưa giới thiệu; dòng "Trực quan." là Bổ đề 10.16. Sửa theo vòng rà 3 (mạch 2, D.7): tiêu đề mang chữ "Cây tối ưu"; H8 nhãn "hai lá nhẹ nhất" ở cặp D, E và mũi tên "gắn lại" (chiều ngược của phép co, dùng ở trang tính đúng).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 3.

#### `lec10-s02-08` — Ghép hai nút nhẹ nhất

- **Mạch / bước:** mạch 2; bước 5, ý tưởng, so với thuật toán đã biết.
- **Mục đích:** nêu ý tưởng dựng cây từ lá lên, so với Shannon–Fano dựng từ gốc xuống; vì sao cần heap.
- **Việc của sinh viên:** chỉ trên hình hai lá sẽ ghép đầu tiên.
- **Loại NT30:** quá trình: hình H6.
- **Nguồn:** ghi chú §2.2, hai đoạn mở, Bổ đề 10.16.
- **Mặt trang:**
  - "Huffman ghép từ lá: hai nút nhẹ nhất của heap nhỏ nhất (min-heap)." (khẳng định của hình, NT30)
  - "Cây tối ưu nhận được hai nút đó làm anh em: ghép xong còn $k-1$ ký hiệu."
- **Hình:** `ghep-hai-nut-slide.svg` (H6, vẽ lại thành hai ô theo vòng rà 1; nhãn thêm ở vòng rà 2): ô trái "chia từ gốc" (Shannon–Fano): gốc tách nhóm A, B "22" và nhóm C, D, E "17", nhãn "hai nhóm gần bằng" sát vạch chia 22 | 17, độ sâu "2 2 2 3 3" dưới năm lá, nhãn "89 bit"; ô phải "ghép từ lá" (Huffman): hàng A15 B7 C6 D6 E5, khung đậm quanh E5, D6, mũi tên xuống hàng A15 B7 C6 "11", nhãn "nút mới vào lại" cạnh ô 11, nhãn "4 ký hiệu", nhãn "87 bit" cuối ô (đối với "89 bit"; vòng rà 3). Bảy phần tử có nhãn. Mọi nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** mã Shannon–Fano (Shannon–Fano code) sắp ký hiệu theo số đếm giảm dần, chia thành hai nhóm có tổng gần nhau nhất, gán bit 0 và 1, rồi chia tiếp: lần chia đầu cho $\{\mathrm A,\mathrm B\}$ (22) và $\{\mathrm C,\mathrm D,\mathrm E\}$ (17), độ dài $(2,2,2,3,3)$, 89 bit. Mã Huffman (Huffman code): trong một cây tối ưu, hai ký hiệu ít gặp nhất đặt được làm hai lá anh em sâu nhất (trang đổi chỗ và co ngay trước); ghép chúng thành một ký hiệu có số đếm bằng tổng, còn bài toán cùng loại với $k-1$ ký hiệu. Các nút chưa có cha nằm trong heap nhỏ nhất theo trọng số. Nguồn: ghi chú §2.2.
- **Quyết định:** thêm; câu so sánh "tương tự … khác ở" nói bằng hai dòng song song (từ gốc, từ lá). Sửa theo vòng rà 1 (mạch 2, A.1, D.7): dòng 2 nêu lý do (Bổ đề 10.16, đã có ở trang trước) và bài toán $k-1$ ký hiệu; Shannon–Fano lên hình hai ô, nên câu "tương tự … khác ở" là hai ô đặt cạnh nhau. Sửa theo vòng rà 2 (mạch 2, "quy tắc chia không rút ra được", D.8; toàn bài, Đ7): H6 có nhãn quy tắc chia, độ sâu của Shannon–Fano và nhãn "nút mới vào lại" (lý do dùng heap). Sửa theo vòng rà 3 (mạch 2, D.8): dòng 2 nói Bổ đề 10.16 bằng chữ "cây tối ưu"; H6 nhãn "87 bit".
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 3.

#### `lec10-s02-09` — Thuật toán: Huffman

- **Mạch / bước:** mạch 2; bước 6, listing.
- **Mục đích:** viết đủ các bước, tách thủ tục theo tên của ghi chú.
- **Việc của sinh viên:** chỉ dòng làm số nút trong heap giảm 1 mỗi lượt.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 10.14.
- **Mặt trang:**
  - "**Đầu vào:** $k\ge2$ ký hiệu theo một danh sách lá cố định, số đếm $f_s$."
  - "**Đầu ra:** mã tiền tố $c$."
  - "Khóa của nút: (trọng số `wt`, số thứ tự)."

```
HUFFMAN(Σ, f):                      │ ĐỘ-SÂU-LÁ(T):
  H ← VUN-HEAP(các lá (fₛ, i, s))   │   duyệt T; ℓₛ ← độ sâu của lá s
  lặp k − 1 lượt:                   │
    lấy hai đỉnh: a ← LẤY-ĐỈNH(H);  │ DỰNG-MÃ(ℓ):
      b ← LẤY-ĐỈNH(H)               │   sắp s theo (ℓₛ, thứ tự trong Σ)
    ghép: v ← GHÉP(a, b)            │   z ← 0
    đẩy vào: ĐẨY-VÀO(H, v)          │   với mỗi s theo thứ tự đó:
  T ← LẤY-ĐỈNH(H)                   │     c(s) ← số 2^ℓₛ·z viết ℓₛ bit
  ℓ ← ĐỘ-SÂU-LÁ(T)                  │     z ← z + 2^(−ℓₛ)
  trả DỰNG-MÃ(ℓ)                    │   trả c
                                    │
GHÉP(a, b): nút mới nặng            │
  wt(a) + wt(b), hai con a, b,      │
  số thứ tự kế tiếp                 │
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột (`div.ex-grid2`), 14 và 10 dòng (mỗi cột một dòng trống), thủ tục dài nhất 10 dòng. Lá nhận số thứ tự $0,\ldots,k-1$ theo danh sách cố định hai phía cùng biết; nút trong mới nhận số tiếp theo; heap so khóa theo thứ tự từ điển, nên hai nút cùng trọng số thì nút có số nhỏ hơn ra trước. Mỗi lượt lấy ra hai nút và đẩy vào một, nên sau $k-1$ lượt heap còn đúng một nút, là gốc. Lá có $f_s=0$ vào heap như mọi lá. Hai thứ tự khác nhau: số thứ tự của lá (E, D, C, B, A ở `s02-10`) chỉ để phá hòa trong heap; DỰNG-MÃ xếp theo (độ dài, thứ tự trong $\Sigma$). Mã: `vun_heap`, `lay_dinh`, `day_vao`, `ghep`, `do_sau_la`, `dung_ma`, `huffman` trong `huffman.py`. Nguồn: ghi chú Thuật toán 10.14.
- **Quyết định:** thêm; khung `│` chỉ để ghi hai cột trong tệp này, deck dùng hai `<pre>` trong `div.ex-grid2`. GHÉP gán số thứ tự cho nút mới (vòng rà 1, mạch 2, lệch 4, D.8). Sửa theo vòng rà 3 (mạch 2, D.9): "Đầu vào:" nêu danh sách lá cố định (nghĩa của $i$ trong `(fₛ, i, s)`); listing ≤ 34 ký tự.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 3.

#### `lec10-s02-10` — Ví dụ: chạy Huffman trên tệp A–E ▶

- **Mạch / bước:** mạch 2; chạy tay ngay sau listing (ví dụ tính tay chính của mạch, NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *lấy hai đỉnh*, *ghép*, *đẩy vào* bốn lượt; thấy nút mới vào lại heap và có thể bị ghép ngay.
- **Việc của sinh viên:** trả lời câu hỏi ở lượt 3 trước khi bấm.
- **Loại NT30:** trạng thái, quá trình: hình H7 (chồng lớp).
- **Nguồn:** ghi chú Ví dụ 10.8.
- **Mặt trang:**
  - "Hòa: số thứ tự nhỏ ra trước."
  - "**Câu hỏi:** lượt 3 ghép cặp nào?" (một hộp, đứng sẵn)
  - "**Lời giải:** 11 và 13; A15 chờ."
  - "DỰNG-MÃ chỉ cần độ dài: 87 bit."
- **Hình:** `huffman-a-e-run-0..6.svg` (H7, bảy lớp theo vòng rà 1); số thứ tự 0–4 ghi dưới năm lá E, D, C, B, A, nhãn "thứ tự lá" (lớp 0); cây mọc dần ở ô trái (vòng rà 3): lớp $k$ ($k=1..4$) thêm nút trong mới "11", "13", "24", "39" (nền nhạt) với hai cạnh xuống hai nút vừa lấy ra (viền đậm); lớp 1 thêm nhãn "hòa: D trước C" cạnh D6; ô phải là lưới ba cột, đầu cột là ba nhãn bước của listing *lấy hai đỉnh* | *ghép* | *đẩy vào*, mỗi lớp 1–4 thêm một hàng (ví dụ "E5, D6 | 11 | C6 B7 11 A15"); lớp 5 (*ĐỘ-SÂU-LÁ*): độ sâu "3 3 3 3 1" dưới các lá E, D, C, B, A (đúng thứ tự trên hình) và "11 + 13 + 24 + 39 = 87", nhãn "ghép: sâu thêm 1"; lớp 6 (*DỰNG-MÃ*, sửa theo vòng rà 2): một thanh $[0;1)$ dưới cây chia theo thứ tự A, B, C, D, E, nhãn "theo (ℓ, Σ)", mốc 0, ½, ⅝, ¾, ⅞, mỗi đoạn ghi từ mã `0`, `100`, `101`, `110`, `111`, đường gióng nét đứt từ mỗi lá xuống đoạn của nó (các đường của B–E cắt chéo nhau: từ mã không đọc từ cạnh cây); thanh này là thanh 1 của H5.
- **Fragment** (7 lượt): lượt 1 hiện lớp 1 (lượt ghép 1: E5, D6 thành 11); lượt 2 hiện lớp 2 (C6, B7 thành 13); lượt 3 hiện lớp 3 (11, 13 thành 24) cùng dòng "Lời giải:" (cùng `data-fragment-index`); lượt 4 hiện lớp 4 (A15, 24 thành 39); lượt 5 hiện lớp 5 (ĐỘ-SÂU-LÁ); lượt 6 hiện lớp 6 (DỰNG-MÃ); lượt 7 hiện dòng cuối. Lớp 0 (năm lá, hàng heap đầu), dòng thứ tự lá và hộp "Câu hỏi:" đứng sẵn.
- **Ghi chú diễn giả:** phương án sai thường gặp: ghép A15 với 11, vì nghĩ nút vừa tạo phải ghép với một lá; heap trước lượt 3 là 11, 13, A15, nên hai đỉnh là 11 và 13. D và C cùng nặng 6; D lấy ở lượt 1 vì đứng trước C trong danh sách lá; lấy C thay D vẫn cho 87 bit (Định lý 10.18 đúng với mọi cách phá hòa). DỰNG-MÃ trên độ dài $(1,3,3,3,3)$: $z=0,\tfrac12,\tfrac58,\tfrac34,\tfrac78$ cho A `0`, B `100`, C `101`, D `110`, E `111`, đúng mã của `s01-07`; DỰNG-MÃ chỉ cần độ dài, như đầu mục chỉ gửi độ dài, nên cây mã 87 bit đã gặp ở mạch 1 chính là cây Huffman. Tổng $15\cdot1+24\cdot3=87$, cũng bằng tổng trọng số các nút trong $11+13+24+39$ (Bổ đề 10.17). Nguồn: ghi chú Ví dụ 10.8, câu tự kiểm tra 2 của §2.
- **Quyết định:** thêm; hình chồng lớp thay bảng bốn lượt để mặt trang dưới trần 30; bảng bốn lượt của ghi chú ở ghi chú diễn giả. Sửa theo vòng rà 1 (mạch 2, A.2, lệch 5, lệch 6, D.9): chạy tay gọi cả ĐỘ-SÂU-LÁ và DỰNG-MÃ (hai lớp mới), lưới trên hình gọi đúng nhãn bước; lời giải nói A phải chờ. Sửa theo vòng rà 2 (mạch 2, C.1, D.10): lớp 6 không ghi từ mã dưới lá (đọc theo cạnh, E trong nút 11 sẽ ra `100`, trái với `111` của DỰNG-MÃ); thay bằng thanh khoảng mã theo (độ dài, thứ tự Σ); dòng cuối "DỰNG-MÃ chỉ dùng độ dài: 87 bit.". Sửa theo vòng rà 3 (mạch 2, C.1, D.10; toàn bài, Đ9): cây mọc dần ở ô trái theo lượt, nhãn "thứ tự lá", "hòa: D trước C", "ghép: sâu thêm 1"; độ sâu theo thứ tự lá trên hình; "Lời giải:" hiện cùng lớp 3 (bảy lượt); dòng cuối giữ 30 (vế "như đầu mục" ở ghi chú diễn giả). Mỗi lớp ≤ 7 phần tử có nhãn: người vẽ kiểm ở lớp 6.
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 3.

#### `lec10-s02-11` — Cài đặt và chi phí: điểm cần lưu ý

- **Mạch / bước:** mạch 2; bước 7 (cài đặt) và chi phí của bước 8 (Mệnh đề 10.20).
- **Mục đích:** nêu ba điểm cài đặt và chi phí theo phép heap.
- **Việc của sinh viên:** đếm số LẤY-ĐỈNH khi $k=257$.
- **Loại NT30:** không thuộc năm loại (danh sách điểm).
- **Nguồn:** ghi chú câu sau mã Python §2.2, Mệnh đề 10.20 và đoạn sau, đoạn cuối §2.
- **Mặt trang:**
  - "**Mô hình:** đếm phép heap."
  - "Khóa (trọng số, số thứ tự): hai phía cùng cây."
  - "Đầu mục chỉ gửi độ dài."
  - "VUN-HEAP $O(k)$; $k-1$ lượt × ba phép: $O(k\log k)$ mọi trường hợp; $2k-1$ nút."
  - "Cả bộ nén: $O(n+k\log k+\operatorname{cost}(T))$, đọc hai lần."
- **Ghi chú diễn giả:** thiếu số thứ tự, hai nút cùng trọng số làm Python so một ký hiệu với một cặp và báo lỗi. Quy tắc phá hòa là thành phần 3 của Nhận xét 10.4. Mô hình chi phí đếm phép heap và phép so sánh: VUN-HEAP $O(k)$; $k-1$ lượt, mỗi lượt ba phép $O(\log k)$; một LẤY-ĐỈNH cuối; ĐỘ-SÂU-LÁ thăm $2k-1$ nút; DỰNG-MÃ sắp $k$ ký hiệu. $O(k\log k)$ đúng trong mọi trường hợp. Với $k=257$ (256 byte và `EOS`): 256 lượt, 513 LẤY-ĐỈNH, 256 ĐẨY-VÀO. Quét mảng thay heap tốn $O(k^2)$. Bộ nén đếm một lượt, mã một lượt: hai lần đọc. Nguồn: ghi chú Mệnh đề 10.20; gói `code/` (`bo_dem.py` đếm phép heap).
- **Quyết định:** thêm; gộp cài đặt và chi phí như Bài 09 `s02-07`. Sửa theo vòng rà 1 (mạch 2, lệch 9, D.10): mỗi điểm cài đặt kèm lý do; "mọi trường hợp" thay cho tốt nhất, xấu nhất, trung bình (luôn đủ $k-1$ lượt). Trường hợp biên $f_s=0$ ở ghi chú diễn giả của listing. Sửa theo vòng rà 3 (toàn bài, Đ9): dòng chi phí có VUN-HEAP $O(k)$.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 3.

#### `lec10-s02-12` — Tính đúng: Huffman tối ưu, tệp A–E cần ít nhất 87 bit

- **Mạch / bước:** mạch 2; bước 8, tính đúng (Định lý 10.18) và bảo đảm (Hệ quả 10.19).
- **Mục đích:** chứng minh bằng quy nạp theo $k$, dùng hai công cụ của `s02-07`.
- **Việc của sinh viên:** chỉ bước dùng giả thiết quy nạp.
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Định lý 10.18 và chứng minh, Hệ quả 10.19, Ví dụ 10.10.
- **Mặt trang:**
  - "**Định lý.** Mọi $f_s\ge1$, mọi cách phá hòa: mã Huffman tối ưu."
  - "**Bất biến:** sau $r$ lượt, heap là lá của bài toán co $r$ lần; cơ sở $k=2$."
  - công thức hiển thị $87=\underbrace{0}_{(2)}+\underbrace{87}_{(1)}=11+76=24+63=48+39=87+0$
  - "Đổi chỗ: có $T^*$ tối ưu, $s_1$, $s_2$ anh em."
  - công thức hiển thị $\operatorname{cost}(T^*)=\underbrace{\operatorname{cost}(T^{*\prime})}_{(1)}+\underbrace{f_{s_1}+f_{s_2}}_{(2)}\underbrace{\ge}_{(3)}\operatorname{cost}(T'_{\mathrm H})+f_{s_1}+f_{s_2}=\operatorname{cost}(T_{\mathrm H})$
  - "(1) cây co · (2) lượng giảm · (3) quy nạp." (`.formula-legend`)
  - "**Hệ quả.**" công thức hiển thị $H\le\bar\ell(c_{\mathrm H})\le\bar\ell(\text{Shannon})<H+1:\qquad2{,}186\le2{,}231\le2{,}615<3{,}186$
- **Ghi chú diễn giả:** cơ sở $k=2$: hai lá ở độ sâu 1, mọi cây có mọi $\ell_s\ge1$. Bước quy nạp: lượt 1 lấy $s_1$ nhẹ nhất, $s_2$ nhẹ nhất trong phần còn lại; từ lượt 2, thuật toán chạy như Huffman trên $\Sigma'$ với lá $s_{12}$ nặng $f_{s_1}+f_{s_2}$, và giả thiết quy nạp cho cây $T'_{\mathrm H}$ tối ưu trên $\Sigma'$. Bất đẳng thức ở giữa là chỗ dùng giả thiết quy nạp: $T^{*\prime}$ là một cây trên $\Sigma'$. Trên A–E: $\operatorname{cost}(T_{\mathrm H})=76+11=87$. Hệ quả: cận dưới là Định lý 10.12, cận trên từ độ dài Shannon và tính tối ưu; Huffman thừa $1{,}75$ bit trên cả tệp, cận cho phép gần 39 bit. Nguồn: ghi chú Định lý 10.18, Hệ quả 10.19, Ví dụ 10.10.
- **Quyết định:** thêm; quy nạp theo ba bước của ghi chú (cơ sở, lượt đầu, so với cây tối ưu); Hệ quả 10.19 là dòng cuối, vì chứng minh của nó cần chính định lý. Sửa theo vòng rà 1 (mạch 2, lệch 8, D.11): dòng "Bất biến:" thay dòng quy nạp, có cơ sở $k=2$; nhãn (3) chỉ chỗ dùng giả thiết quy nạp; chuỗi $87=11+13+24+39$ nối với các lượt của `s02-10`; dòng "Trực quan." của phép co ở trang đổi chỗ và co (trang chạm trần 50). Sửa theo vòng rà 2 (toàn bài, Đ8; mạch 2, D.12, "câu trả lời cuối cho A–E không rút ra được"): bất biến nêu nội dung (heap là lá của bài toán đã co), chuỗi $87=0+87=\cdots=87+0$ (đã ghép cộng tối ưu còn lại) ứng bốn lượt của `s02-10`; câu trả lời cho tệp A–E lên tiêu đề (trần 50). Sửa theo vòng rà 3 (mạch 2, C.3; toàn bài, Đ8): chuỗi bất biến dời lên ngay dưới "Bất biến:", hai số đầu mang nhãn (2) lượng giảm, (1) cây co; Hệ quả thêm mốc Shannon $2{,}615$ (cận trên đến từ độ dài Shannon). Nhãn (4) "gắn lại" và dòng "lượt 1 lấy $s_1$, $s_2$" không thêm (trần 50).
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 3.

#### `lec10-s02-13` — Bài tập: kiểm và dựng theo tổng Kraft

- **Mạch / bước:** mạch 2; bước 10, bài tập cuối mạch (Bài tập 10.2).
- **Mục đích:** luyện Kraft hai chiều và DỰNG-MÃ.
- **Việc của sinh viên:** tính $K$ ba bộ độ dài trước khi xem lời giải; chỉ khoảng trống trên $[0;1)$ của bộ thứ hai.
- **Loại NT30:** không thuộc năm loại (bài tập có lời giải); bảng.
- **Nguồn:** ghi chú Bài tập 10.2 và lời giải (bộ thứ ba: EE398A bài 1, trang chiếu 15).
- **Mặt trang:**
  - "**Câu hỏi:** tính $K$; nếu $K\le1$, dựng mã bằng DỰNG-MÃ."
  - bảng `Độ dài | $K$ | Mã`: $(2,2,2,2,3)$ | $9/8$ | không có; $(1,3,3,3,4)$ | $15/16$ | `0`, `100`, `101`, `110`, `1110`; $(2,2,2,3,4,4)$ | $1$ | `00`, `01`, `10`, `110`, `1110`, `1111`
  - "**Lời giải:** $9/8>1$ trái bất đẳng thức Kraft; hai bộ sau theo bảng $z_i$."
- **Ghi chú diễn giả:** bộ thứ nhất: $4\cdot\tfrac14+\tfrac18=\tfrac98$. Bộ thứ hai: $\tfrac12+3\cdot\tfrac18+\tfrac1{16}=\tfrac{15}{16}$, các điểm đầu $0,\tfrac12,\tfrac58,\tfrac34,\tfrac78$; khoảng $[\tfrac{15}{16};1)$ còn trống. Bộ thứ ba là bộ độ dài của mã `00`, `01`, `10`, `111`, `1100`, `1101`; DỰNG-MÃ cho mã khác cùng độ dài. Bài tập 10.3 (dấu bằng của Định lý 10.12) và 10.4 (Huffman cho năm ký hiệu lệch, 89 bit) là bài về nhà. Nguồn: ghi chú Bài tập 10.2–10.4.
- **Quyết định:** thêm; bài cuối mạch chọn 10.2 vì nó luyện hai chiều của Kraft, còn chạy Huffman đã có ở `s02-10` và recitation 10.8. Sửa theo vòng rà 3 (mạch 2, k): "trái bất đẳng thức Kraft" thay số định lý không có trên deck.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-03`. **Mục tiêu:** 2.

### Mạch 3 — Huffman thích nghi (`#/3`, 13 trang, 25 phút)

Vòng rút gọn của NT-DSFA-14 cho cải tiến (bước 9 của bài toán thứ nhất), giữ listing, chạy tay và định lý chính: giới hạn của Huffman tĩnh (`s03-01`), tính chất anh em (bước 4: `s03-02`, Định lý 10.22 hai chiều ở `s03-03`), ý tưởng (bước 5: `s03-04`), listing tăng–đổi (`s03-05`) và chạy tay (`s03-06`, `s03-07` ▶), listing bộ mã thích nghi với một dòng kết quả cho thông điệp a (`s03-08`), cài đặt (bước 7: `s03-09`), tính đúng (bước 8: `s03-10`), chi phí (`s03-11`), bài tập (`s03-12`). Ví dụ tính tay chính của mạch: cây A1, B2, C2, D2, E10 với A tăng dần (Ví dụ 10.11–10.13; NG tr. 68–72); thông điệp một byte a chỉ ở một dòng kết quả của `s03-08` (mục 0, điểm 6).

#### `lec10-s03-00` — Huffman thích nghi (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 3, `id="mach-3"`, `#/3`.
- **Mặt trang:** "3." · "Huffman thích nghi" · keys "tính chất anh em · nút cuối khối · phép tăng–đổi · ký hiệu thoát · co và dựng lại" (NT-DSFA-17: không dòng dẫn).
- **Ghi chú diễn giả:** ý cốt lõi: hai phía sửa cùng một cây sau mỗi ký hiệu, nên nén một lượt mà không gửi bảng số đếm. Kế thừa mã Huffman tối ưu và giới hạn hai lượt đọc của mạch 2. Việc của mạch: dấu hiệu kiểm được trên cây, phép sửa giữ dấu hiệu đó, cách thêm ký hiệu mới, cách giữ trọng số trong biến nguyên. Trao cho mạch 4: bộ mã một lượt, vẫn ít nhất 1 bit mỗi ký hiệu. Nguồn: ghi chú §3.
- **Quyết định:** thêm. **Số đếm:** không tính. **note-topic-id:** `lec-10-topic-04`. Vòng rà 3 (NT-DSFA-17, người dùng 2026-12-23): bỏ dòng dẫn, ý cốt lõi sang ghi chú diễn giả; keys là kiến thức sinh viên nắm được sau mạch, thuật ngữ của ghi chú, không số hay đối tượng của ví dụ.

#### `lec10-s03-01` — Huffman tĩnh cần hai lượt và đầu mục

- **Mạch / bước:** mạch 3; giới hạn của thuật toán chính mở cải tiến (bước 9).
- **Mục đích:** đo giá của hai lượt đọc và của đầu mục; nêu mô hình thích nghi.
- **Việc của sinh viên:** so đầu mục bậc 1 với cỡ một tệp văn bản thường gặp.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú đoạn cuối §2, đoạn mở §3.
- **Mặt trang:**
  - bảng `Mô hình | Đầu mục`: bậc 0 | 256 byte; bậc 1 | 65 536 byte
  - "Mô hình thích nghi (adaptive): hai phía tăng số đếm sau mỗi ký hiệu."
  - "Chạy lại Huffman: $O(k\log k)$ mỗi ký hiệu; sửa đường lá–gốc cần dấu hiệu kiểm được trên cây."
- **Ghi chú diễn giả:** mô hình bậc (order) 1 dự đoán ký hiệu theo ký hiệu ngay trước. Bộ nén tĩnh đếm một lượt rồi mã một lượt, nên không dùng được cho dòng chỉ đọc một lần (Định nghĩa 08.1); đầu mục 256 byte với bậc 0, $65\,536$ byte với bậc 1 (NG tr. 24). Nếu bậc 1 rút ngắn phần dữ liệu đã mã 5%, phần đầu mục thêm $65\,280$ byte chỉ được bù khi phần dữ liệu đã mã dài hơn $65\,280/0{,}05=1\,305\,600$ byte. Mô hình thích nghi bỏ cả lượt thứ hai lẫn đầu mục; cần sửa cây trên đường từ lá lên gốc thay cho chạy lại Thuật toán 10.14. Nguồn: ghi chú đoạn cuối §2, đoạn mở §3.
- **Quyết định:** thêm; ngưỡng $1\,305\,600$ byte ở ghi chú diễn giả để trang dưới trần. Sửa theo vòng rà 2 (mạch 3, P5): câu nối sang tính chất ("sửa đường lá–gốc cần dấu hiệu kiểm được trên cây"); dòng "Nhắc lại:" xuống ghi chú diễn giả (trần 40). Cột "Bảng đếm" và nghĩa của "bậc" không thêm (trần 40); câu "giải xong rồi cập nhật" giữ ở `s03-09`.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-02` — Tính chất anh em

- **Mạch / bước:** mạch 3; bước 4, tính chất (Định nghĩa 10.21, Định lý 10.22).
- **Mục đích:** cho một đặc trưng của cây Huffman kiểm được bằng một danh sách.
- **Việc của sinh viên:** đọc bốn cặp anh em trên danh sách của hình.
- **Loại NT30:** cấu trúc: hình H9.
- **Nguồn:** ghi chú Ví dụ 10.11, Định nghĩa 10.21, Định lý 10.22.
- **Mặt trang:**
  - "**Định nghĩa.** Tính chất anh em (sibling property): trọng số không giảm theo vị trí;"
  - "cặp #$(2j-1)$, #$2j$ là anh em."
- **Hình:** `anh-em-slide.svg` (H9); khẳng định của hình là hai dòng định nghĩa; trục vị trí #1 … #9 thêm nhãn "ra khỏi heap" (vòng rà 1): thứ tự vị trí là thứ tự các nút ra khỏi heap.
- **Ghi chú diễn giả:** cây có trọng số (weighted tree): cây nhị phân đầy đủ, mỗi nút trong nặng bằng tổng hai con. Cây A1, B2, C2, D2, E10: Huffman ghép A, B thành 3; C, D thành 4; hai nút đó thành 7; 7 và E thành gốc 17; danh sách theo thứ tự lấy ra khỏi heap là chính danh sách vị trí. Chiều thuận: mỗi lượt lấy ra hai nút, nút mới không nhẹ hơn nút vừa lấy. Chiều ngược cần mọi lá nặng ít nhất 1. Phản ví dụ: cây A1 \| (B2 \| (C2, D2)) có danh sách $1,2,2,2,4,6,7$ không giảm, nhưng anh em của A nặng 6, nên không danh sách nào thỏa; cây đó tốn 17, cây Huffman tốn 14. Quy ước bit: trong mỗi cặp, vị trí lẻ nhận bit 1: E `0`, D `100`, C `101`, B `110`, A `111`. Cài đặt lưu nút trong mảng theo vị trí. Nguồn: ghi chú Ví dụ 10.11, Định nghĩa 10.21, Định lý 10.22 và chứng minh.
- **Quyết định:** thêm. Sửa theo vòng rà 1 (mạch 3, lệch tính chất): định lý tách sang trang kế, nêu cả chiều ngược mà thuật toán cần (trang dự phòng thứ 72, NT-DSFA-16).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-03` — Ý tưởng chứng minh: tính chất anh em và cây Huffman

- **Mạch / bước:** mạch 3; bước 4, tính chất (Định lý 10.22), có chứng minh (NT6).
- **Mục đích:** nêu chiều mà thuật toán cần: giữ được tính chất anh em thì cây vẫn là cây Huffman, nên mã vẫn tối ưu.
- **Việc của sinh viên:** chỉ trên H9 hai nút ở #1, #2 và nói vì sao chúng là lá.
- **Loại NT30:** không thuộc năm loại (định lý và hai chiều chứng minh).
- **Nguồn:** ghi chú Định lý 10.22 và chứng minh, Định lý 10.25 (kết luận).
- **Mặt trang:**
  - "**Định lý.** Lá nặng ≥ 1: cây Huffman, tức mã tối ưu, khi và chỉ khi có tính chất anh em."
  - "Thuận: vị trí là thứ tự ra khỏi heap, nút mới không nhẹ hơn."
  - "Ngược: con nhẹ hơn cha, nên #1, #2 là hai lá nhẹ nhất; co, quy nạp."
- **Ghi chú diễn giả:** ví dụ trên H9: A1 ở #1, B2 ở #2 là lá; (A, B)3 đứng ở #5, sau cả hai. Phản ví dụ cho điều kiện cặp anh em: A1 với (B2, (C2, D2)) có danh sách $1,2,2,2,4,6,7$ không giảm, nhưng anh em của A nặng 6; cây tốn 17 so với 14 của cây Huffman. chiều thuận đúng cả khi có lá nặng 0: ở lượt $r$, HUFFMAN lấy ra $\mu_r$ rồi $\nu_r$; mỗi nút khác gốc vào và ra heap đúng một lần, nên $\mu_1,\nu_1,\ldots$, gốc là danh sách mọi nút với cặp anh em ở đúng vị trí, và danh sách không giảm vì nút mới nặng ít nhất $\operatorname{wt}(\nu_r)$. Chiều ngược: mọi lá nặng ít nhất 1 nên nút trong nặng hơn hẳn từng con và đứng sau con; nút ở #1, #2 không có hai con đứng trước, nên là lá, và là hai nút nhẹ nhất, nên một lần chạy phá hòa lấy chúng ở lượt đầu; coi cha của chúng là một lá, quy nạp theo $k'$ với cơ sở $k'=2$. Hệ quả là kết luận của Định lý 10.25 cùng Định lý 10.18. Nguồn: ghi chú Định lý 10.22, 10.25.
- **Quyết định:** thêm theo vòng rà 1 (mạch 3, mục 1.2 a và bảng kiểm NT-DSFA-14): chiều ngược và nguồn của danh sách (thứ tự ra khỏi heap) không rút ra được từ `s03-02`; dùng trang dự phòng thứ 72. Sửa theo vòng rà 2 (mạch 3, P7; toàn bài, lỗi nhỏ): hai dòng chứng minh nêu lý do (nút mới không nhẹ hơn; con nhẹ hơn cha), chiều ngược nói "co, quy nạp"; hệ quả "mã tối ưu" gộp vào dòng định lý (trần 50). Dòng ví dụ trên H9 và phản ví dụ $1,2,2,2,4,6,7$ ở ghi chú diễn giả.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-04` — Đổi tới cuối khối rồi mới tăng

- **Mạch / bước:** mạch 3; bước 5, ý tưởng của cải tiến.
- **Mục đích:** cho thấy tăng tại chỗ phá thứ tự, và phép đổi hai nút cùng trọng số sửa được.
- **Việc của sinh viên:** chỉ trên hình chỗ danh sách giảm khi tăng tại chỗ.
- **Loại NT30:** so sánh: hình H10.
- **Nguồn:** ghi chú đoạn mở §3.2.
- **Mặt trang:**
  - "Thêm chữ A: lá A và mọi tổ tiên nặng thêm 1."
  - "Khối (block): vị trí cùng trọng số."
  - "Đổi với nút cuối khối rồi tăng: danh sách không giảm."
- **Hình:** `tang-tai-cho-slide.svg` (H10); nhãn "cha giữ tổng" (vòng rà 1) thay theo vòng rà 2 bằng hai nhãn dưới ô #5 và #6 của hàng 2: "#5 vẫn 4", "#6 vẫn 4" (A ở #1 và D ở #4 có hai cha khác nhau; mỗi cha mất một nút nặng 2 và nhận một nút nặng 2).
- **Ghi chú diễn giả:** lần thứ nhất, A từ 1 lên 2: A là nút duy nhất nặng 1, tăng tại chỗ vẫn đúng (hàng 1 nối A1 của H9 với A2 của H10); sau khi tăng, lặp ở cha tới gốc. ở cây A1, B2, C2, D2, E10, tăng A từ 1 lên 2 cho danh sách $2,2,2,2,4,4,8,10,18$, vẫn không giảm; tăng tiếp lên 3 thì A ở #1 nặng 3 trước B, C, D nặng 2. Đưa nút sắp tăng tới vị trí lớn nhất của khối rồi mới tăng. Hai nút đổi chỗ cùng trọng số, nên không cha nào sai tổng. Tương tự sàng lên trong heap: sửa thứ tự trên đường từ nút đổi lên gốc; khác ở chỗ phép đổi nhảy tới cuối khối, không đổi với cha. Nguồn: ghi chú §3.2, đoạn mở.
- **Quyết định:** thêm; câu so sánh với heap ở ghi chú diễn giả. Nhãn "cha giữ tổng" theo vòng rà 1 (mạch 3, mục 1.2 b). Sửa theo vòng rà 2 (mạch 3, P3): nhãn hai cha "#5 vẫn 4", "#6 vẫn 4"; lần tăng thứ nhất và "lặp ở cha" ở ghi chú diễn giả (trần 30).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-05` — Thuật toán: tăng–đổi

- **Mạch / bước:** mạch 3; bước 6, listing (Thuật toán 10.23).
- **Mục đích:** viết bốn bước của mỗi lượt: tìm cuối khối, đổi, tăng, lên cha.
- **Việc của sinh viên:** chỉ dòng làm vòng lặp dừng.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 10.23.
- **Mặt trang:**
  - "**Đầu vào:** cây có tính chất anh em; ký hiệu $s$ có lá."
  - "**Đầu ra:** cùng cây, lá $s$ nặng thêm 1."
  - "NÚT-CUỐI-KHỐI trả nút cuối khối (block leader)."

```
CẬP-NHẬT-CÂY(s):                    │ NÚT-CUỐI-KHỐI(v):
  v ← lá của s                      │   trả nút ở vị trí lớn nhất
  khi v chưa là gốc:                │   có trọng số bằng wt(v)
    tìm cuối khối:                  │
      v̂ ← NÚT-CUỐI-KHỐI(v)          │ ĐỔI-NÚT(v, v̂):
    đổi: nếu v̂ ≠ v: ĐỔI-NÚT(v, v̂)   │   đổi chỗ hai cây con gốc v, v̂;
    tăng: wt(v) ← wt(v) + 1         │   mỗi vị trí giữ cha của nó
    lên cha: v ← cha mới của v      │
  wt(gốc) ← wt(gốc) + 1             │
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột, 8 và 7 dòng, thủ tục dài nhất 8 dòng. Giả thiết: trong danh sách mỗi nút khác gốc đứng trước cha; mọi lá nặng ít nhất 1, trừ có thể lá $s$ mới thêm với trọng số 0. Cha đứng sau vị trí mới của $v$, nên vị trí của $v$ tăng ngặt và vòng lặp dừng sau không quá $2k'-2$ lượt. Nút cuối khối có thể là nút trong; phép đổi chỉ có nghĩa khi nó không chứa $v$ (trang tính đúng). Mã: `nut_cuoi_khoi`, `doi_nut`, `cap_nhat_cay` trong `huffman_thich_nghi.py`; cây lưu theo vị trí với `w`, `ky_hieu`, `con`, `cha`. Nguồn: ghi chú Thuật toán 10.23 và mã Python §3.2.
- **Quyết định:** thêm. Sửa theo vòng rà 2 (mạch 3, P1): dòng *lên cha* ghi "cha (chỗ mới) của v": $v$ đi theo phép đổi.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-06` — Ví dụ: tăng A từ 2 lên 3 ▶

- **Mạch / bước:** mạch 3; chạy tay ngay sau listing (ví dụ tính tay chính của mạch); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *tìm cuối khối*, *đổi*, *tăng*, *lên cha* trên đường từ A lên gốc.
- **Việc của sinh viên:** trả lời câu hỏi ở bước *tìm cuối khối* trước khi bấm.
- **Loại NT30:** trạng thái, quá trình: hình H11 (chồng lớp).
- **Nguồn:** ghi chú Ví dụ 10.12, câu tự kiểm tra 1 của §3.
- **Mặt trang:**
  - "**Câu hỏi:** A đổi với B (#2), D (#4) hay không đổi?" (một hộp, đứng sẵn)
  - "**Lời giải:** D; đổi với B thì 3 đứng trước 2."
  - "Từ mã A: `111` thành `100`."
- **Hình:** `tang-doi-a-run-0..5.svg` (H11, sửa theo vòng rà 2): danh sách như cũ, thêm bên phải một cây nhỏ hiện từ lớp 3: mỗi nút chỉ ghi "#k" và tên lá, không ghi trọng số (trọng số đọc trên hàng danh sách, lớp chỉ thêm), cạnh tới vị trí lẻ ghi "1", cạnh kia "0" (chữ số không tính nhãn), hai cạnh từ #5, #6 xuống #1–#4 giữ chỗ, chỉ hai lá A và D đổi chỗ (A dưới #6, D dưới #5), đường A → #6 → #7 → gốc viền đậm, nhãn "lên cha". Nhãn: "khối 2", "cuối khối", "giảm", "thiếu 1", "lên cha" (≤ 7, mỗi nhãn ≤ 5 âm tiết).
- **Fragment** (6 lượt, chỉ thêm): lượt 1 lớp 1 (*tìm cuối khối*: #1–#4 tô nền, nhãn "khối 2"); lượt 2 lớp 2 (nhãn "cuối khối" trên D; hàng nét đứt "đổi với B: 2, 3, 2, 2", nhãn "giảm") cùng dòng "Lời giải:" (trước bước *đổi*, quyết định vòng rà 1, mục 17); lượt 3 lớp 3 (*đổi*: hàng D2 B2 C2 A2, mũi tên #1 ↔ #4, cây nhỏ hiện ra); lượt 4 lớp 4 (*tăng*: A thành 3; ô #6 vẫn ghi 4, nhãn "thiếu 1", là (I3) của `s03-10`); lượt 5 lớp 5 (#6: khối #5–#6, cuối khối là chính nó, thành 5; #7 thành 9, gốc 19); lượt 6 dòng từ mã. Lớp 0 (danh sách sau lần tăng thứ nhất) và hộp "Câu hỏi:" đứng sẵn.
- **Ghi chú diễn giả:** danh sách trước: A2, B2, C2, D2, (A, B)4, (C, D)4, #7 8, E10, gốc 18. Phương án B: đổi với nút kế bên; khi đó A sang #2 và sau khi tăng, A3 đứng trước C2, D2, danh sách giảm. Phương án không đổi: A3 ở #1 đứng trước ba nút nặng 2. Ở #6 (nặng 4), khối #5–#6 có cuối là chính #6: không đổi, tăng thành 5; #7 (nặng 8) không đổi, tăng thành 9; gốc thành 19. Danh sách sau: D2, B2, C2, A3, (D, B)4, (C, A)5, #7 9, E10, gốc 19, bốn cặp vẫn là anh em. Giữa chừng, #6 vẫn ghi 4 dù hai con có tổng 5: đó là bất biến (I3) ở trang tính đúng. Nguồn: ghi chú Ví dụ 10.12, câu tự kiểm tra 1.
- **Quyết định:** thêm; danh sách đầy đủ trên hình, mặt trang giữ câu hỏi và lời giải. Sửa theo vòng rà 1 (mạch 3, lệch fragment): nhãn "cuối khối" hiện cùng lời giải, không lộ trước; vòng lặp lên cha tách hai lượt; lời giải nêu vì sao không đổi với B (A ở #2 thành 3 đứng trước C2, danh sách giảm). Sửa theo vòng rà 2 (mạch 3, P1): sáu lượt; "Lời giải:" giữ ở lượt 2 như quyết định vòng rà 1 (mục 17), dòng từ mã là lượt cuối; nhãn "thiếu 1" cho (I3); cây nhỏ cho "lên cha"; từ mã A `111` thành `100` (kiểm bằng `cap_nhat_cay`, `ma_tu`); dòng "Tăng A từ 2 lên 3." bỏ vì trùng tiêu đề. Sửa theo vòng rà 3 (mạch 3, Đ3): cây nhỏ của H11 chỉ ghi "#k" và tên lá, cạnh ghi bit, để đọc được `100` của A trên hình mà lớp sau không chồng số lên lớp trước.
- **Số đếm:** đo ở mục 10 (trần 30, có hình; khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-07` — Ví dụ: tăng A từ 3 lên 5 ▶

- **Mạch / bước:** mạch 3; chạy tay tiếp, cùng ví dụ (NT23, trang tiếp của ví dụ chính).
- **Mục đích:** cho thấy nút cuối khối có thể là nút trong, và một lần tăng có thể đổi hai lần trên đường lên gốc.
- **Việc của sinh viên:** đọc độ dài từ mã mới của A.
- **Loại NT30:** trạng thái, quá trình: hình H12 (chồng lớp).
- **Nguồn:** ghi chú Ví dụ 10.13, hình `note-tang-doi-a.svg`.
- **Mặt trang:**
  - "Lên 4: không đổi; lên 5: đổi hai lần."
  - "Nút cuối khối ở đây là nút trong (D, B)."
  - "A: `100` thành `01`; E: `0` thành `1`."
- **Hình:** `tang-doi-a-5-run-0..4.svg` (H12, năm lớp theo vòng rà 2): lớp 0 trạng thái cuối của `s03-06` (A3); lớp 1 lên 4: A một mình nặng 3, không đổi, A 4, #6 6, #7 10, gốc 20; lớp 2 *tìm cuối khối*: khối #4–#5 tô nền, nhãn "nút trong" trên (D, B); lớp 3 *đổi*, *tăng*: A sang #5, thành 5; lớp 4: #7 nặng 10 đổi với E ở #8, nhãn "cùng cha: chỉ đổi bit" (hai nút là con của gốc nên độ sâu giữ), rồi 11, gốc 21.
- **Fragment** (5 lượt): lượt 1–4 hiện lớp 1–4, dòng "Nút cuối khối ở đây là nút trong (D, B)." hiện cùng lượt 2 (*tìm cuối khối*); lượt 5 hiện dòng từ mã "A: `100` thành `01`; E: `0` thành `1`.". Lớp 0 và dòng đầu đứng sẵn. Cây nhỏ (như H12 có) chỉ ở lớp 4: (D, B) viền đậm ở độ sâu 3, A ở độ sâu 2, cạnh ghi bit (vòng rà 3).
- **Ghi chú diễn giả:** lần tăng 3 lên 4: A ở #4 là nút duy nhất nặng 3; A, #6, #7, gốc thành 4, 6, 10, 20. Lần tăng 4 lên 5: danh sách sau D2, B2, C2, (D, B)4, A5, (C, #4)6, E10, (A, #6)11, gốc 21. Độ dài từ mã sau cùng: E 1, A 2, C 3, B 4, D 4. Chỉ phép đổi làm đổi hình dạng cây: A lên độ sâu 2, cây con (D, B) xuống độ sâu 3. Recitation (Bài tập 10.12) chạy tiếp tới A nặng 7. Nguồn: ghi chú Ví dụ 10.13.
- **Quyết định:** thêm; trang tiếp của ví dụ chính, không phải ví dụ thứ hai. Từ mã mới của A trên mặt trang (vòng rà 1, mạch 3): `01` theo quy ước vị trí lẻ nhận bit 1 (#8 dưới gốc, A ở #5). Sửa theo vòng rà 2 (mạch 3, P4; toàn bài, lỗi nhỏ): năm lượt tách lần tăng lên 4, *tìm cuối khối*, *đổi*–*tăng*, phép đổi với E; dòng cuối so từ mã trước, sau (kiểm bằng `ma_tu`: A `100` thành `01`, E `0` thành `1`), thay dòng "A lên độ sâu 2" để mô tả lượt và mặt trang thống nhất. Sửa theo vòng rà 3 (mạch 3, Đ6): dòng "nút trong (D, B)" là fragment của lượt 2, không lộ trước đáp án; cây nhỏ chỉ ở lớp cuối.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-08` — Thuật toán: Huffman thích nghi, thêm lá và co

- **Mạch / bước:** mạch 3; bước 6, listing của cả bộ mã và bộ giải mã (Thuật toán 10.26).
- **Mục đích:** thêm ký hiệu mới, giữ trọng số trong biến nguyên, và nối CẬP-NHẬT-CÂY vào hai phía.
- **Việc của sinh viên:** chỉ hai dòng mà bộ mã và bộ giải mã chạy giống hệt nhau.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú §3.3, hai đoạn mở, Thuật toán 10.26.
- **Mặt trang:**
  - "**Đầu vào:** bộ mã: byte $x_1\cdots x_n$; bộ giải mã: dòng bit; $W_{\max}=2^{15}$ trần gốc."
  - "**Quy ước:** vị trí lẻ cho bit 1."
  - "**Đầu ra:** dòng bit; $x_1\cdots x_n$."
  - "Thông điệp a: ký hiệu thoát (escape symbol) `1`, byte `01100001`, `EOS` `1`." (một dòng kết quả, NT23)

```
THÊM-LÁ(s):                         │ MÃ-HÓA-THÍCH-NGHI(x₁…xₙ):
  dời: nút #i (i ≥ 2) sang #(i+2)   │   khởi tạo: ESCAPE 1 #1, EOS 1 #2
  tách #1: lá s nặng 0 ở #1,        │   với t = 1..n:
    nút cũ ở #2; cha mới ở #3,      │     phát: từ mã xₜ; chưa có lá:
    nặng như nút cũ, thay nút cũ    │       từ mã ESCAPE, 8 bit, THÊM-LÁ
    dưới cha                        │     cập nhật: gốc = W_max thì
                                    │       CO-VÀ-DỰNG-LẠI; CẬP-NHẬT-CÂY
CO-VÀ-DỰNG-LẠI (gốc = W_max):       │   phát từ mã của EOS
  co: bỏ nút trong; mỗi lá nặng ω   │
    nhận ω ← ⌊(ω+1)/2⌋              │ GIẢI-MÃ-THÍCH-NGHI:
  đánh số lá: theo vị trí cũ        │   khởi tạo như bộ mã; lặp:
  dựng lại: VUN-HEAP, lặp GHÉP;     │     đọc từ mã: tới lá; EOS: dừng
    vị trí = thứ tự ra khỏi heap    │     ký hiệu: ESCAPE: 8 bit THÊM-LÁ
                                    │     phát s; cập nhật như bộ mã
```

- **Ghi chú diễn giả:** $W_{\max}=2^{15}=32\,768$ là trần của gốc, để mọi trọng số vừa biến nguyên 16 bit. mật độ trang listing: hai cột, 13 và 14 dòng (mỗi cột một dòng trống), thủ tục dài nhất 8 dòng. Ký hiệu mới được gửi bằng từ mã của `ESCAPE` rồi 8 bit thô. Vết của thông điệp một byte a (câu tự kiểm tra 2 của ghi chú §3 và lời giải), từ cây khởi tạo: *phát* từ mã `1` của `ESCAPE` ở #1 rồi `01100001` (ASCII 97); *THÊM-LÁ* cho a0 ở #1, `ESCAPE` ở #2, nút mới ở #3, `EOS` ở #4, gốc ở #5; *cập nhật*: a thành 1, cha ở #3 nặng 1, cuối khối trọng số 1 là `EOS` ở #4, đổi rồi tăng thành 2, gốc 3; danh sách a1, `ESCAPE`1, `EOS`1, (a, `ESCAPE`)2, gốc 3; `EOS` giờ ở #3, con của gốc, từ mã `1`, a có từ mã `01`. Ví dụ 10.14 của ghi chú làm cùng việc khi thêm E vào cây A1, B2, C2, D3: chỉ A, lá nhẹ nhất, dài thêm 1 bit. Co trọng số (rescaling) và dựng lại cây (rebuilding) chạy khi gốc chạm $W_{\max}$; $\omega$ là trọng số của một lá. Ở bước *tách #1*, nút trong mới ở #3 nặng như nút cũ, nhận hai nút ở #1, #2 làm con và thay nút cũ làm con của cha nó. Cây khởi tạo: `ESCAPE` ở #1, `EOS` ở #2, mỗi lá nặng 1, gốc nặng 2; hai lá này không bao giờ được tăng. Ngưỡng $W_{\max}=$ `0x8000` $=32\,768$ (NG tr. 88): trọng số và độ dài từ mã phải vừa biến nguyên. Bước *dựng lại* chạy VUN-HEAP, các lượt lấy hai đỉnh–ghép–đẩy vào và LẤY-ĐỈNH gốc trên mọi lá, kể cả lá nặng 0. Thông điệp rỗng thành một bit `0`, từ mã của `EOS`. Mã: `them_la`, `co_va_dung_lai`, `ma_hoa_thich_nghi`, `giai_ma_thich_nghi` trong `huffman_thich_nghi.py`. Nguồn: ghi chú §3.3, Thuật toán 10.26.
- **Quyết định:** thêm; bốn thủ tục trên một trang hai cột, đúng trần dòng của NT-DSFA-14. Trang ▶ riêng cho thông điệp a bỏ theo quyết định của điều phối viên (NT23: ví dụ thứ hai chỉ để một dòng kết quả); vết đầy đủ ở ghi chú diễn giả. Sửa theo vòng rà 1 (mạch 3, mục 1.2 d, e): $W_{\max}$ và quy ước bit lên mặt trang. Làm tròn lên giữ lá nặng 1 ở mức 1, nên mọi ký hiệu đã gặp vẫn có lá nặng dương: ở ghi chú diễn giả. Sửa theo vòng rà 2 (mạch 3, P8; toàn bài, Đ2): $W_{\max}$ có nghĩa "trần gốc" trên dòng "Đầu vào:" và ở đầu CO-VÀ-DỰNG-LẠI; dòng khởi tạo có trọng số; *dựng lại* gọi tên VUN-HEAP, GHÉP. "Để trọng số vừa biến nguyên" và câu "sau THÊM-LÁ và cập nhật, `EOS` lên #3" ở ghi chú diễn giả (trần 40). Trang ▶ "thêm F vào cây A–E" không làm (mục 19). Sửa theo vòng rà 3 (mạch 3, Đ1; listing ≤ 34 ký tự): tiêu đề báo hai việc còn lại sau tăng–đổi; *tách #1* xuống ba dòng, khởi tạo ghi "ESCAPE 1 #1, EOS 1 #2" (trọng số rồi vị trí).
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-09` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** mạch 3; bước 7, cài đặt.
- **Mục đích:** nêu ba điểm làm hai phía lệch nhau hay làm mất tính chất anh em.
- **Việc của sinh viên:** dùng từ mã A `100` (ví dụ tăng A từ 2 lên 3) và D `100` (cây trên trang tính chất anh em), giải thích dòng 2.
- **Loại NT30:** không thuộc năm loại (danh sách điểm).
- **Nguồn:** ghi chú §3.3, đoạn mở và đoạn về co; Tình huống 10.3; Nhận xét 10.43 (đọc thêm).
- **Mặt trang:**
  - "Giải xong rồi cập nhật: hai phía cùng cây trước mỗi ký hiệu."
  - "Bỏ ĐỔI-NÚT ở bộ giải mã: chữ A thứ ba của AAA thành D."
  - "Co rồi dựng lại: co có thể mất tính chất anh em."
- **Ghi chú diễn giả:** dòng 1 là Mệnh đề 10.27 (đồng bộ hai phía), chứng minh ở trang tính đúng; hai phía còn cần cùng quy ước bit và cùng $W_{\max}$. Tình huống 10.3: bộ giải mã cài CẬP-NHẬT-CÂY thiếu ĐỔI-NÚT; hai chữ A đầu giải đúng vì lần tăng thứ nhất không đổi nút; ở lần tăng thứ hai bộ mã đổi A với D, A ở #4 có từ mã `100`, bộ giải mã giữ D ở #4 và đọc chữ A thứ ba thành D. Kênh không có bit lỗi; lỗi chỉ lộ ra khi giải nén lại rồi so với bản gốc. Giữ hình dạng cũ sau khi co thì tính chất anh em có thể hỏng, ví dụ co làm tròn lên: cây Huffman của $1,1,3,3,6$ là $(6,(3,(3,(1,1))))$; co cho lá $1,1,2,2,3$, nút trong $2,4,6,9$; danh sách không giảm đặt nút 4 và nút 6 ở #7, #8, nhưng anh em của nút 4 là lá 2. Ngưỡng: gốc nặng ít nhất $\mathrm{fib}(\ell+1)$ khi có từ mã $\ell$ bit; $\mathrm{fib}(22)=28\,657<32\,768<\mathrm{fib}(23)=46\,368$, nên từ mã dài tới 21 bit, vừa số nguyên 32 bit (NG tr. 74–75, 88). Nguồn: ghi chú §3.3, Tình huống 10.3, Nhận xét 10.43.
- **Quyết định:** thêm; Mệnh đề 10.27 là dòng 1 (kết quả phụ), Tình huống 10.3 là dòng 2, ví dụ co và ngưỡng Fibonacci ở ghi chú diễn giả. Sửa theo vòng rà 1 (mạch 3, mục 1.2 d, e): dòng 1 nêu lý do hai phía cùng cây, dòng 3 lý do phải dựng lại (phản ví dụ $1,1,3,3,6$ ở ghi chú diễn giả). Sửa theo vòng rà 3 (mạch 3, Đ9): việc của sinh viên không còn có đáp án in sẵn trên trang.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-10` — Tính đúng: tăng–đổi giữ tính chất anh em

- **Mạch / bước:** mạch 3; bước 8, tính đúng (Bổ đề 10.24, Định lý 10.25; Mệnh đề 10.27 ở ghi chú diễn giả).
- **Mục đích:** bốn bất biến, khởi tạo, duy trì qua hai bước, kết thúc; rồi đồng bộ hai phía.
- **Việc của sinh viên:** chỉ bất biến mà dòng *Đổi* cần lập luận "tổ tiên nặng hơn $q$"; đối chiếu (I3) với nhãn "thiếu 1" của ví dụ tăng A từ 2 lên 3.
- **Loại NT30:** không thuộc năm loại (chứng minh); bảng bất biến.
- **Nguồn:** ghi chú Bổ đề 10.24, Định lý 10.25 và chứng minh, Mệnh đề 10.27.
- **Mặt trang:**
  - bảng `Bất biến | Phát biểu`: (I1) | trọng số không giảm; (I2) | #$(2j-1)$, #$2j$ anh em; (I3) | chỉ $v$ thiếu 1; (I4) | nút trước cha
  - "*Đổi*: cùng trọng số; tổ tiên nặng hơn $q$, không là $\hat v$."
  - "*Khởi tạo:* $v$ là lá $s$."
  - "*Tăng*: nút sau $v$ nặng hơn."
  - "*Kết thúc*: tăng gốc; cây Huffman."
- **Ghi chú diễn giả:** Bổ đề 10.24: anh em $\sigma$ của $v$ nặng ít nhất 1, nên cha nặng ít nhất $q+1$ và mọi tổ tiên nặng hơn $q$; mọi hậu duệ thực sự đứng trước $v$, còn $\hat v$ đứng không trước $v$. Duy trì bước *đổi*: hai cây con rời nhau, cùng trọng số $q$, nên (I1), (I3) giữ; mỗi vị trí giữ cha nên (I2) giữ; (I4): các con của $\hat v$ nặng dương, tổng $q$, nên nhẹ hơn $q$ và đứng trước cả khối. Duy trì bước *tăng*: nút kế tiếp nặng ít nhất $q+1$ nên (I1) giữ; $v$ hết thiếu, cha của $v$ bắt đầu thiếu 1. Kết thúc: gốc thiếu đúng 1, bước cuối tăng gốc. Khi mọi lá nặng ít nhất 1, cây là cây Huffman (Định lý 10.22), mã tối ưu theo số đếm hiện thời. Đồng bộ (Mệnh đề 10.27): cùng cây $T_t$ thì mã tiền tố đưa bộ giải mã tới đúng lá (Mệnh đề 10.9(c)); hai phía biết cùng $x_t$, thủ tục tất định, nên cùng $T_{t+1}$. Nguồn: ghi chú Bổ đề 10.24, Định lý 10.25, Mệnh đề 10.27.
- **Quyết định:** thêm; bốn bất biến thành bảng để mặt trang dưới trần 50; (I3) đầy đủ: mọi nút trong khác $v$ nặng bằng tổng hai con, $v$ (nếu là nút trong) nhẹ hơn tổng đúng 1; đồng bộ hai phía (Mệnh đề 10.27) phát biểu ở `s03-09`. Dòng *Đổi* nêu lý do của Bổ đề 10.24 (vòng rà 1, mạch 3); kết luận tối ưu ở hệ quả của `s03-03`. Sửa theo vòng rà 2 (mạch 3, P9): thêm *Khởi tạo*; việc của sinh viên trỏ về nhãn "thiếu 1" của H11 thay tên Bổ đề 10.24 không có trên trang. Cột "Giữ vì" cho cả bốn bất biến và dòng ví dụ không thêm (trần 50, mục 19).
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-11` — Chi phí: Huffman thích nghi

- **Mạch / bước:** mạch 3; bước 8, chi phí (Mệnh đề 10.28).
- **Mục đích:** đếm việc mỗi ký hiệu và khấu hao phép dựng lại.
- **Việc của sinh viên:** giải thích vì sao gốc sau co có thêm $k'/2$ (mỗi lá làm tròn lên thêm ≤ ½).
- **Loại NT30:** so sánh: bảng chi phí.
- **Nguồn:** ghi chú Mệnh đề 10.28 và chứng minh.
- **Mặt trang:**
  - "**Mô hình:** $k'\le258$ lá, $2k'-1$ nút."
  - bảng `Việc | Chi phí xấu nhất`: mỗi ký hiệu, quét khối | $O(k'^2)$; mỗi ký hiệu, con trỏ | $O(k')$; THÊM-LÁ | $O(k')$; dựng lại | $O(k'\log k')$
  - "Gốc sau co $\le(W_{\max}+k')/2$, mỗi ký hiệu tăng gốc 1:"
  - công thức hiển thị (dòng thay số) $\ge W_{\max}-\dfrac{W_{\max}+k'}{2}=2^{15}-\dfrac{2^{15}+258}{2}=32\,768-\dfrac{32\,768+258}{2}=16\,255$
  - "Khấu hao: $O(k'\log k'/W_{\max})$ mỗi ký hiệu."
- **Ghi chú diễn giả:** $k'\le258$ lá: 256 byte, `ESCAPE`, `EOS`; cây có $2k'-1$ nút. NÚT-CUỐI-KHỐI và ĐỔI-NÚT mỗi phép $O(1)$ nhờ con trỏ tới cuối mỗi khối. Phần (a), không kể dựng lại: đi cây và CẬP-NHẬT-CÂY mỗi việc qua không quá $k'-1$ nút trong. Phần (b): sau một lần co, gốc nặng $\sum_\omega\lfloor(\omega+1)/2\rfloor\le(W_{\max}+k')/2\le16\,513$; mỗi ký hiệu tăng gốc đúng 1. Đây là cận dưới của số ký hiệu giữa hai lần dựng lại, đúng với mọi thông điệp khi $k'\le258$. Con trỏ tới cuối mỗi khối là cấu trúc của Knuth (1985). Lệnh `compact(1)` của 4.2BSD là bộ nén Huffman thích nghi một lượt (Nhận xét 10.29). Nguồn: ghi chú Mệnh đề 10.28, Nhận xét 10.29; Knuth 1985.
- **Quyết định:** thêm. Dòng thay số viết dạng ký hiệu trước (vòng rà 1, mạch 3): gốc lúc co $W_{\max}$, gốc sau co không quá $(W_{\max}+k')/2$, mỗi ký hiệu tăng gốc đúng 1 (ghi chú diễn giả). Sửa theo vòng rà 2 (mạch 3, P10): bộ nhớ $2k'-1$ nút trên dòng "Mô hình:" (258 lá gồm 256 byte, `ESCAPE`, `EOS` ở ghi chú diễn giả, trần 40); bảng xếp cách gốc rồi cải tiến, thêm THÊM-LÁ; dòng dẫn nêu nghĩa hai số hạng của dòng thay số; việc của sinh viên hỏi lý do của $+k'$. Trường hợp tốt nhất, trung bình (do người rà suy ra, ghi chú không có) không lên trang. Sửa theo vòng rà 3 (mạch 3, Đ8): dòng thay số viết $W_{\max}=2^{15}$ một lần, nối listing thêm lá và co.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

#### `lec10-s03-12` — Bài tập: chia đôi trọng số khi co

- **Mạch / bước:** mạch 3; bước 10, bài tập cuối mạch (Bài tập 10.5).
- **Mục đích:** kiểm tính chất anh em sau hai cách co.
- **Việc của sinh viên:** từ lá sau co, viết danh sách không giảm của mỗi cách và kiểm cặp anh em.
- **Loại NT30:** không thuộc năm loại (bài tập có lời giải); bảng.
- **Nguồn:** ghi chú Bài tập 10.5 và lời giải (NG Hình 4.7, tr. 76).
- **Mặt trang:**
  - "Cây A3, B3, C6, D6; gốc 18."
  - "**Câu hỏi:** co giữ hình dạng: còn anh em?"
  - bảng `Cách co | Sau co`: $\lfloor\omega/2\rfloor$ | $1,1,3,3$; $\lfloor(\omega+1)/2\rfloor$ | $2,2,3,3$
  - "**Lời giải:** cách 1: $1,1,2,3,3,6,8$, dựng lại ra $1,1,2,3,3,5,8$; cách 2 còn: $2,2,3,3,4,6,10$."
  - "Làm tròn lên cũng hỏng ở $1,1,3,3,6$."
- **Ghi chú diễn giả:** hình dạng: (A, B) và (C, D) dưới gốc 18. Cách thứ nhất cho A1, B1, C3, D3, (A, B)2, (C, D)6; danh sách không giảm buộc A1, B1, (A, B)2, C3, D3, nên cặp #3, #4 gồm nút (A, B) và C, không là anh em. Dựng lại: A1, B1 thành 2; 2, C3 thành 5; D3, 5 thành 8. Cách thứ hai cho A2, B2, C3, D3, nút trong 4 và 6, gốc 10, ba cặp (A, B), (C, D), (4, 6). Cách thứ hai cũng có thể hỏng: cây $1,1,3,3,6$ ở `s03-09`. Nguồn: ghi chú Bài tập 10.5 và lời giải.
- **Quyết định:** thêm. Sửa theo vòng rà 2 (mạch 3, P6): bảng chỉ còn lá sau co, danh sách và kết luận xuống "Lời giải:" để sinh viên tự viết; dòng phản ví dụ làm tròn lên (ghi chú §3.3, cây $(6,(3,(3,(1,1))))$) chặn kết luận "làm tròn lên luôn giữ".
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-04`. **Mục tiêu:** 4.

### Mạch 4 — Mã cả thông điệp: mã số học (`#/4`, 12 trang, 21 phút)

Vòng đầy đủ của NT-DSFA-14 cho thuật toán chính của bài toán thứ hai: giới hạn của mã ký hiệu (`s04-01`), đối tượng và tính chất (bước 4: `s04-02`, `s04-03`), ý tưởng (bước 5: `s04-04`), listing (bước 6: `s04-05`), chạy tay mã hóa và giải mã (`s04-06`, `s04-07` ▶), cài đặt (bước 7: `s04-08`), tính đúng (bước 8: `s04-09`), độ dài và chi phí (`s04-10`), bài tập (bước 10: `s04-11`). Bước 9 (cải tiến) là mạch 5. Ví dụ tính tay chính của mạch: bảy chữ A và `EOS` với A: 0,9, `EOS`: 0,1 (Ví dụ 10.5, 10.17, 10.18).

#### `lec10-s04-00` — Mã cả thông điệp: mã số học (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 4, `id="mach-4"`, `#/4`.
- **Mặt trang:** "4." · "Mã cả thông điệp: mã số học" · keys "khoảng chuỗi · xác suất tích lũy · chọn trung điểm · ký hiệu kết thúc · cận độ dài" (NT-DSFA-17: không dòng dẫn).
- **Ghi chú diễn giả:** ý cốt lõi: mã số học ghi cả thông điệp bằng một số trong khoảng chuỗi rộng đúng xác suất của thông điệp, dài chưa tới lượng tin cộng hai bit. Kế thừa lượng tin $I(x)$, bài toán mã cả thông điệp, khoảng mã và Kraft. Trao cho mạch 5: thuật toán đúng với số thực chính xác, nhưng $a$, $w$ dài thêm theo $I(x)$. Nguồn: ghi chú §4.
- **Quyết định:** thêm. **Số đếm:** không tính. **note-topic-id:** `lec-10-topic-05`. Vòng rà 3 (NT-DSFA-17, người dùng 2026-12-23): bỏ dòng dẫn, ý cốt lõi sang ghi chú diễn giả; keys là kiến thức sinh viên nắm được sau mạch, thuật ngữ của ghi chú, không số hay đối tượng của ví dụ.

#### `lec10-s04-01` — Mã ký hiệu tốn ít nhất 1 bit mỗi ký hiệu

- **Mạch / bước:** mạch 4; giới hạn của hai mã Huffman, mở bài toán thứ hai.
- **Mục đích:** đo phần thừa của mã ký hiệu trên nguồn lệch.
- **Việc của sinh viên:** so 8 bit với $I(x)$ của bảy chữ A và `EOS`.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú đoạn cuối §3, đoạn mở §4, Ví dụ 10.5.
- **Mặt trang:**
  - "**Nhắc lại:** cần $\lvert c(x)\rvert\le\tA{I(x)}+C$, $C$ không theo $n$."
  - bảng `Nguồn | Mã ký hiệu | Lượng tin | Thừa` (đơn vị bit): $P=(0{,}9;\,0{,}1)$, mỗi ký hiệu | 1 | $H\approx0{,}469$ | 0,531; bảy chữ A, `EOS` | 8 | $\tA{I}\approx4{,}386$ | 3,61
  - "Thừa tăng theo $n$; cần thừa không tăng:"
  - công thức hiển thị $n=1\,000:\quad n(\bar\ell-H)\ge1\,000\cdot0{,}531=531$
- **Ghi chú diễn giả:** **Nhắc lại:** $I(x)$ ở `s01-12`. Với nguồn nhị phân phát 0 với xác suất 0,9, $H\approx0{,}469$, nên mọi mã ký hiệu thừa ít nhất $1-H\approx0{,}531$ bit mỗi ký hiệu, nhiều hơn chính $H$. Bảy chữ A và `EOS`: $7\log_2\tfrac1{0{,}9}+\log_210\approx1{,}064+3{,}322=4{,}386$ bit; mã Huffman hai ký hiệu cho đúng 8 bit. Phần thừa của Huffman là $n(\bar\ell(c_{\mathrm H})-H(P))$, tăng tuyến tính theo $n$ khi xác suất không là lũy thừa của $\tfrac12$. Tình huống 10.1 (một dòng điểm ảnh $100\,000$ số 0): lượng tin $22{,}81$ bit, mã số học 24 bit, mọi mã ký hiệu ít nhất $100\,001$ bit (NG tr. 104). Nguồn: ghi chú §3 đoạn cuối, §4 đoạn mở, Tình huống 10.1.
- **Quyết định:** thêm; Tình huống 10.1 ở ghi chú diễn giả, nguồn ở trang tài liệu tham khảo. Sửa theo vòng rà 1 (mạch 4): nhắc lại đòi hỏi của bài toán mã cả thông điệp (Định nghĩa 10.8); phần thừa thay số cho cả hai nguồn. Sửa theo vòng rà 2 (mạch 4, L10-4-01): "$C$ không theo $n$" trên dòng "Nhắc lại:", cột "Thừa", dòng hiển thị cho 1 000 ký hiệu thay $0{,}531\,n$ đứng cạnh $3{,}61$. H30 không dùng lại ở đây (trang chữ, trần 40; giữ dưới 30 cho trung vị).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-02` — Khoảng chuỗi: mỗi thông điệp một khoảng con

- **Mạch / bước:** mạch 4; bước 4, đối tượng (Định nghĩa 10.30).
- **Mục đích:** cho cách thu hẹp khoảng theo từng ký hiệu, có công thức và hình.
- **Việc của sinh viên:** đọc độ rộng sau bảy chữ A trên hình.
- **Loại NT30:** quan hệ không gian: hình H14.
- **Nguồn:** ghi chú Định nghĩa 10.30, Ví dụ 10.17 (bước *thu hẹp*), hình `note-khoang-bill-gates.svg` (cách vẽ).
- **Mặt trang:**
  - "Khoảng chuỗi (sequence interval) $[a_t;\,a_t+\tC{w_t})$:"
  - công thức hiển thị $a_t=a_{t-1}+\underbrace{\tC{w_{t-1}}}_{(1)}\underbrace{F(x_t)}_{(2)},\qquad\tC{w_t}=\tC{w_{t-1}}\underbrace{p_{x_t}}_{(3)},\qquad F(s)=\sum_{s'<s}p_{s'}$
  - "(1) độ rộng cũ · (2) xác suất tích lũy (cumulative probability), đầu ô · (3) xác suất." (`.formula-legend`)
  - công thức hiển thị (dòng thay số) $a_8=0+\underbrace{0{,}4782969}_{w_7=0{,}9^7}\cdot\underbrace{0{,}9}_{F(\texttt{EOS})}=0{,}43046721,\qquad\tC{w_8}=0{,}04782969$
  - "**Trực quan.** Khoảng rộng đúng xác suất."
- **Hình:** `khoang-bay-chu-a-slide.svg` (H14, sửa theo vòng rà 2): bốn thanh cùng chiều dài, chỉ số lượt bên trái: $t=0$ mốc 0; 0,9; 1; $t=1$ mốc 0; 0,81; 0,9; dấu "…"; $t=7$ mốc 0; 0,4305; 0,4783; mỗi thanh chia ô A (nền `term-c` nhạt) và ô `EOS`; đường gióng hình thang từ hai đầu ô A của thanh trên xuống hai đầu thanh dưới (phóng to); thanh $t=7$: ô `EOS` viền đậm, nhãn "khoảng cuối", mũi tên "dời $w\cdot0{,}9$". Nhãn có chữ: "A", "EOS", "khoảng cuối", "dời $w\cdot0{,}9$"; số trên trục không tính. Khẳng định của hình là dòng "Trực quan.".
- **Ghi chú diễn giả:** $a_0=0$, $w_0=1$; khoảng ký hiệu (symbol interval) của $s$ là $[F(s);\,F(s)+p_s)$. Thứ tự A rồi `EOS`: $F(\mathrm A)=0$, $F(\texttt{EOS})=0{,}9$. Với A, $a$ giữ 0, $w$ nhân 0,9: $0{,}9$; $0{,}81$; $0{,}729$; $0{,}6561$; $0{,}59049$; $0{,}531441$; $0{,}4782969$. Khoảng nửa mở, nên điểm đúng bằng $F(s)$ thuộc ký hiệu $s$. BILL GATES (Ví dụ 10.16, NG tr. 97): độ rộng cuối $0{,}1^8\cdot0{,}2^2=4\cdot10^{-10}$, $I(x)\approx31{,}22$ bit. Nguồn: ghi chú Định nghĩa 10.30, Ví dụ 10.16, 10.17.
- **Quyết định:** thêm; công thức dạng chú giải (a), ba nhãn (NT31); $\tC{w}$ cùng màu với `range` ở mạch 5. Dòng "Trực quan." nêu ý đồ (vòng rà 1, mạch 4): khoảng rộng đúng xác suất, khoảng rời nhau nên một số trong khoảng chỉ ra thông điệp. Tiêu đề nêu ý đồ (vòng rà 1, toàn bài Đ8). Sửa theo vòng rà 2 (mạch 4, L10-4-02): chú giải (2) thêm "đầu ô", dòng thay số gắn nhãn $w_7$, $F(\texttt{EOS})$, H14 có chỉ số lượt và đường gióng hình thang. Vế "các khoảng rời nhau, nên một số chỉ ra thông điệp" không thêm (trần 30; ý này ở `s04-03`, `s04-04`).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-03` — Ý tưởng chứng minh: khoảng chuỗi lồng nhau và rời nhau

- **Mạch / bước:** mạch 4; bước 4, tính chất của bài toán thứ hai (Mệnh đề 10.31, 10.33).
- **Mục đích:** nêu ba tính chất làm khoảng chuỗi thành "mã" của thông điệp, và vai trò của `EOS`.
- **Việc của sinh viên:** kiểm (a)–(c) trên bảy chữ A: khoảng của AA nằm trong khoảng của A, độ rộng $0{,}81=0{,}9^2$.
- **Loại NT30:** không thuộc năm loại (mệnh đề).
- **Nguồn:** ghi chú Mệnh đề 10.31, 10.33 và chứng minh; câu tự kiểm tra 1 của §4.
- **Mặt trang:**
  - "**Mệnh đề.** Với mọi $p_s>0$:"
  - "(a) khoảng sau nằm trong khoảng trước;"
  - công thức hiển thị $a_t\ge a_{t-1},\qquad a_t+\tC{w_t}=a_{t-1}+\tC{w_{t-1}}\bigl(F(x_t)+p_{x_t}\bigr)\le a_{t-1}+\tC{w_{t-1}}$
  - "(b) $\tC{w_n}=\prod_tp_{x_t}$, nên $-\log_2\tC{w_n}=\tA{I(x)}$;"
  - "(c) $k^n$ thông điệp dài $n$: khoảng rời nhau, phủ kín $[0;1)$:"
  - công thức hiển thị $\bigcup_s\bigl[a+\tC{w}F(s);\,a+\tC{w}(F(s)+p_s)\bigr)=[a;\,a+\tC{w})$
  - "Có `EOS` ở cuối: các khoảng rời nhau."
  - "**Nhắc lại:** khoảng mã rộng $2^{-\lambda}$ nằm trong khoảng chuỗi:"
  - công thức hiển thị $2^{-\lambda}\le\tC{w_n}\ \Rightarrow\ \lambda\ge-\log_2\tC{w_n}=\tA{I(x)}$
- **Ghi chú diễn giả:** (a): $0\le F(x_t)$ và $F(x_t)+p_{x_t}\le1$. (b): nhân các $p_{x_t}$ từ $w_0=1$. (c): quy nạp theo $n$; các khoảng của $y\varsigma_1,\ldots,y\varsigma_k$ nằm liền nhau từ $a$ tới $a+w$. Mệnh đề 10.33: nếu $x$ là phần đầu của $y$ thì `EOS` của $x$ nằm giữa $y$, vô lý; vị trí khác nhau đầu tiên cho hai khoảng rời nhau theo (c), và theo (a) khoảng của $x$, $y$ nằm trong hai khoảng đó. Mô hình thích nghi: thay $p$, $F$ bằng phân phối ở vị trí $t$, kết luận giữ nguyên. LL: $[0{,}6;\,0{,}8)$ rồi $a_2=0{,}6+0{,}2\cdot0{,}6=0{,}72$, $w_2=0{,}04$: $[0{,}72;\,0{,}76)$. Nguồn: ghi chú Mệnh đề 10.31, 10.33.
- **Quyết định:** thêm; mỗi phần một dòng, chứng minh ở ghi chú diễn giả. Sửa theo vòng rà 2 (mạch 4, L10-4-03, Lệch B; toàn bài, lỗi nhỏ): chứng minh (a) ở công thức hiển thị, (c) có công thức các ô con phủ liền $[a;a+w)$ (H14), dòng "Nhắc lại:" và công thức cận dưới $\lambda\ge I(x)$ nối khoảng chuỗi với số bit; tiêu đề thành "Ý tưởng chứng minh: …" (trần 50) vì trang mang chứng minh.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-04` — Phát trung điểm với đủ bit

- **Mạch / bước:** mạch 4; bước 5, ý tưởng (CHỌN-ĐIỂM).
- **Mục đích:** chọn một số ngắn trong khoảng cuối và đếm số bit của nó.
- **Việc của sinh viên:** tính $\lambda$ khi $\tC{w}=0{,}0478$; chỉ trên hình vì sao cắt cận dưới $a$ xuống lưới có thể hụt.
- **Loại NT30:** quan hệ không gian: hình H15a.
- **Nguồn:** ghi chú đoạn mở §4.2, Thuật toán 10.32 (CHỌN-ĐIỂM), câu tự kiểm tra 2 của §4.
- **Mặt trang:**
  - "Số trong khoảng cuối chỉ ra thông điệp."
  - công thức hiển thị $\lambda=\lceil\underbrace{-\log_2\tC{w_n}}_{(1)}\rceil+\underbrace{1}_{(2)}$
  - "(1) lượng tin $\tA{I(x)}$ · (2) bước lưới $\le w/2$." (`.formula-legend`)
  - công thức hiển thị $2^{-\lambda}=2^{-\lceil I\rceil-1}\le2^{-I}/2=\tC{w}/2$
  - công thức hiển thị (dòng thay số) $\lambda=\lceil4{,}386\rceil+1=6$
  - "**Trực quan.** Ô lưới chứa trung điểm, rộng $\le w/2$, nằm trọn trong khoảng."
- **Hình:** `khoang-ma-slide.svg` (H15a, vẽ lại dạng sơ đồ theo vòng rà 2): hai hàng cùng một khoảng chuỗi rộng $w$ (nền `term-c` nhạt), mốc trung điểm, không ghi số của bảy chữ A; hàng trên "bước ≤ w/2": vạch lưới mau, ô chứa trung điểm viền đậm, nhãn "khoảng mã: trong"; hàng dưới "bước gần w": vạch lưới thưa, ô chứa trung điểm chồm qua cận phải, phần chồm nét đứt nhãn "vượt"; ngoặc "w/2" từ trung điểm tới mỗi đầu; một vạch ở cận dưới $a$ bị cắt xuống lưới, nhãn "cắt a: hụt". Bảy phần tử có nhãn kể mốc "trung điểm" ("bước ≤ w/2", "khoảng mã: trong", "bước gần w", "vượt", "w/2", "cắt a: hụt", "trung điểm"; vạch "cắt a: hụt" ở hàng trên), mọi nhãn ≤ 5 âm tiết. Khẳng định của hình là dòng "Trực quan.".
- **Ghi chú diễn giả:** bộ giải mã có thể nối bit bất kỳ sau chuỗi đã nhận, nên mọi số của khoảng mã $J$, không chỉ một điểm, phải nằm trong khoảng chuỗi; bit "+1" làm bước lưới $\le w/2$, nên ô chứa trung điểm không chạm hai đầu. CHỌN-ĐIỂM lấy $\lambda$ bit đầu của trung điểm $a_n+w_n/2$. Cắt $a_n$ còn $\lambda$ bit cho một số không lớn hơn $a_n$, có thể nằm dưới khoảng chuỗi; trung điểm cách hai đầu $w_n/2\ge2^{-\lambda}$. Tương tự Huffman, mỗi thông điệp có một khoảng mã riêng; khác ở chỗ khoảng mã gán cho cả thông điệp, không cho từng ký hiệu. Nguồn: ghi chú §4.2, câu tự kiểm tra 2 §4.
- **Quyết định:** thêm; so sánh với Huffman ở ghi chú diễn giả. Sửa theo vòng rà 2 (mạch 4, L10-4-04): công thức hiển thị cho lý do "+1", chú giải (2) "bước lưới", dòng "Trực quan." nói ô lưới chứa trung điểm, H15a thành sơ đồ hai hàng (bỏ chỗ lộ `011101`, cho thấy thiếu "+1" thì hỏng mà không thêm ví dụ). Câu "bit nối sau chuỗi bất kỳ" ở ghi chú diễn giả (trần 30). Sửa theo vòng rà 3 (mạch 4, mục 4.6, mục 6): đếm lại nhãn H15a (bảy), nhãn "khoảng mã: trong" nối ô lưới với khoảng mã.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-05` — Thuật toán: mã số học với số thực

- **Mạch / bước:** mạch 4; bước 6, listing (Thuật toán 10.32).
- **Mục đích:** viết đủ bộ mã và bộ giải mã.
- **Việc của sinh viên:** chỉ dòng của bộ giải mã làm ngược bước *thu hẹp*.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 10.32.
- **Mặt trang:**
  - "**Đầu vào:** $P$, $F$ với $p_s>0$; $x$ kết thúc bằng `EOS`."
  - "**Đầu ra:** chuỗi bit; giải mã trả lại $x$."
  - "**Giả thiết:** số thực chính xác."

```
MÃ-HÓA-SỐ-HỌC(x):                   │ GIẢI-MÃ-SỐ-HỌC(bit):
  a ← 0; w ← 1                      │   ζ ← số nhị phân đã nhận
  với t = 1..n:                     │   lặp:
    thu hẹp: (a, w) ←               │     tìm ký hiệu:
      THU-HẸP(a, w, xₜ)             │       s ← TÌM-KÝ-HIỆU(ζ)
  phát CHỌN-ĐIỂM(a, w)              │     phát s
                                    │     dừng: s = EOS thì dừng
THU-HẸP(a, w, s):                   │     đưa về [0;1):
  trả a + w·F(s), w·pₛ              │       ζ ← (ζ − F(s))/pₛ
                                    │
CHỌN-ĐIỂM(a, w):                    │ TÌM-KÝ-HIỆU(ζ):
  λ ← ⌈−log₂ w⌉ + 1                 │   trả s với F(s) ≤ ζ < F(s) + pₛ
  trả ⌊(a + w/2)·2^λ⌋ (λ bit)       │
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột, 13 và 12 dòng (cột trái hai dòng trống, cột phải một), thủ tục dài nhất 9 dòng. Hai phía dùng cùng $P$ và cùng thứ tự ký hiệu. Bước *đưa về $[0;1)$* đúng vì $\zeta\mapsto(\zeta-F(x_1))/p_{x_1}$ đưa khoảng chuỗi của $x$ về khoảng chuỗi của $x_2\cdots x_n$; quy nạp theo $n$. Bộ mã dừng sau $n$ ký hiệu; bộ giải mã dừng khi phát `EOS`. Trường hợp biên: $\zeta$ trùng cận dưới của một khoảng ký hiệu thì thuộc khoảng đó; $p_s=0$ cho khoảng rỗng, không mã được. Mã: `thu_hep`, `chon_diem`, `ma_hoa_so_hoc`, `tim_ky_hieu`, `giai_ma_so_hoc` (`ma_so_hoc.py`, dùng `Fraction`). Nguồn: ghi chú Thuật toán 10.32 và §4.3 đoạn mở.
- **Quyết định:** thêm. Sửa theo vòng rà 2 (mạch 4, ưu tiên 3): CHỌN-ĐIỂM trả $\lfloor(a+w/2)\,2^\lambda\rfloor$ viết $\lambda$ bit, khớp dòng trung điểm của `s04-06`; "hai phía cùng $P$" đặt ở `s04-08`.
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-06` — Ví dụ: mã hóa bảy chữ A và EOS ▶

- **Mạch / bước:** mạch 4; chạy tay ngay sau listing (ví dụ tính tay chính của mạch, NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *thu hẹp* tám lượt rồi CHỌN-ĐIỂM.
- **Việc của sinh viên:** chọn chuỗi bit trước lượt 5.
- **Loại NT30:** trạng thái, quá trình: bảng vết hiện dần.
- **Nguồn:** ghi chú Ví dụ 10.17.
- **Mặt trang:**
  - "A: 0,9, `EOS`: 0,1; $F(\mathrm A)=0$, $F(\texttt{EOS})=0{,}9$."
  - bảng `$t$ | $x_t$ | $a_t$ | $\tC{w_t}$`: 1 | A | 0 | 0,9; 2 | A | 0 | 0,81; … | … | … | …; 7 | A | 0 | 0,4782969; 8 | `EOS` | 0,43046721 (dời) | 0,04782969
  - "**Câu hỏi:** $\lambda=6$; phát `011011`, `011101` hay `011110`?" (một hộp, đứng sẵn)
  - "*CHỌN-ĐIỂM:*" công thức hiển thị $(0{,}43046721+\underbrace{0{,}02391485}_{w_8/2})\cdot2^6\approx29{,}08\ \Rightarrow\ 29=\texttt{011101}_2$
  - "**Lời giải:** `011101`; `011011` hụt trái, `011110` vượt phải."
  - công thức hiển thị $J(\texttt{011101})=[0{,}4531;\,0{,}4688)\subset[0{,}4305;\,0{,}4783);\quad\texttt{011011}:\ 0{,}4219<0{,}4305;\quad\texttt{011110}:\ 0{,}4844>0{,}4783$
- **Fragment** (`<tr class="fragment">` và hai khối, 6 lượt): lượt 1 hàng 1; lượt 2 hàng 2; lượt 3 hàng "…" và hàng 7; lượt 4 hàng 8; lượt 5 dòng hiển thị trung điểm; lượt 6 dòng "Lời giải:" cùng công thức ba khoảng mã. Ô $a_8$ nền nhạt, chữ "dời": lượt duy nhất $a$ đổi. Dòng dữ kiện, đầu bảng và hộp "Câu hỏi:" đứng sẵn.
- **Ghi chú diễn giả:** $I(x)=-\log_2w_8\approx4{,}386$, $\lambda=\lceil4{,}386\rceil+1=6$ (`s04-04`). Phương án `011011` $=27/64\approx0{,}4219$ là cắt $a_8$ xuống 6 bit: nằm dưới $a_8=0{,}4305$, ngoài khoảng. Phương án `011110` $=30/64$ là cắt cận trên: khoảng mã $[0{,}46875;\,0{,}484375)$ vượt $0{,}4783$. CHỌN-ĐIỂM lấy trung điểm để khoảng mã nằm trọn trong khoảng (`s04-09`). Trung điểm $\approx0{,}45438$; phần nguyên của $29{,}08$ là 29, viết 6 bit `011101`. Mã Huffman cần 8 bit cho cùng thông điệp. Nguồn: ghi chú Ví dụ 10.17.
- **Quyết định:** thêm; số trong ô bảng không tính mật độ. Lời giải nói vì sao hai phương án kia sai (vòng rà 1, mạch 4): $J(\texttt{011011})=[0{,}421875;0{,}4375)$ ra ngoài bên trái $a_8=0{,}43046721$; $J(\texttt{011110})=[0{,}46875;0{,}484375)$ vượt $a_8+w_8=0{,}4782969$. Sửa theo vòng rà 2 (mạch 4, L10-4-06): số của ba khoảng mã lên công thức hiển thị cạnh "Lời giải:", nhãn $w_8/2$, ô $a_8$ ghi "dời". Sửa theo vòng rà 3 (mạch 4, L10-4-06): lời giải gọi tên hai cách cắt sai (hụt trái, vượt phải) như hai hàng của H15a; dòng trung điểm mang tên thủ tục *CHỌN-ĐIỂM:*.
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-07` — Ví dụ: giải mã 011101 ▶

- **Mạch / bước:** mạch 4; chạy tay tiếp, cùng ví dụ (giải mã).
- **Mục đích:** chạy *tìm ký hiệu*, *dừng*, *đưa về $[0;1)$* tám lượt.
- **Việc của sinh viên:** tính $\zeta$ ở lượt 2.
- **Loại NT30:** trạng thái, quá trình: bảng vết hiện dần và hình H31.
- **Nguồn:** ghi chú Ví dụ 10.17 (giải mã).
- **Mặt trang:**
  - công thức hiển thị $\zeta=\texttt{011101}_2=29/64$
  - "*tìm ký hiệu:* $\zeta<0{,}9$: A; *đưa về $[0;1)$:* $\zeta\gets\zeta/0{,}9$."
  - bảng `Lượt | $\zeta$ | Ký hiệu`: 1 | 0,453125 | A; 2 | 0,503472 | A; 3 | 0,559414 | A; 4 | 0,621571 | A; 5 | 0,690634 | A; 6 | 0,767371 | A; 7 | 0,852635 | A; 8 | 0,947372 | `EOS`
  - "**Kết luận:** bảy chữ A rồi `EOS`."
- **Fragment** (`<tr class="fragment">` cùng lớp hình, 9 lượt): lượt 1–8 mỗi lượt một hàng và lớp `zeta-troi-run-k` của nó; lượt 9 dòng "Kết luận:". Dòng $\zeta$, dòng quy tắc, đầu bảng và lớp 0 đứng sẵn.
- **Hình:** `zeta-troi-run-0.svg` … `zeta-troi-run-8.svg` (H31, chồng lớp `figure.handrun-stack`, vòng rà 2): một thanh mảnh trên bảng, trục cắt từ 0,4 tới 1 với dấu ngắt "≈" ở đầu trái (bỏ ô rỗng $[0;0{,}4305)$, vòng rà 3), bảy mốc bậc thang $0{,}9^m$ (0,4305; 0,4783; 0,5314; 0,5905; 0,6561; 0,729; 0,81) và mốc 0,9 chia trục thành tám ô xen kẽ hai nền nhạt, ô cuối là `EOS` $[0{,}9;1)$; nhãn "còn 7 A" dưới ô đầu, "còn 1 A" dưới ô thứ bảy, "EOS" trên ô cuối; lớp 0 là thanh và mốc, lớp $k$ thêm chấm $\zeta$ thứ $k$ (0,453; 0,503; 0,559; 0,622; 0,691; 0,767; 0,853; 0,947), chấm $k$ rơi vào ô $[0{,}9^{9-k};\,0{,}9^{8-k})$, tức ô thứ $k$ tính từ 0,4305, chấm 8 trong ô `EOS` viền đậm. Khẳng định của hình là dòng "**Kết luận:**". Kiểm khung 390 px khi dựng deck.
- **Ghi chú diễn giả:** $\zeta_1=29/64=0{,}453125$; $\zeta_2=0{,}453125/0{,}9\approx0{,}503472$. Hàng 8: $0{,}947372\ge0{,}9$, ký hiệu `EOS`, bước *dừng*. Bảng chữ không có `EOS` thì bộ giải mã không biết lúc dừng: BILL GATES giải $\zeta=a_{10}$ cho mười ký hiệu rồi $\zeta=0$, vẫn thuộc khoảng của ␣, nên phát thêm ký hiệu (`s04-08`). Nguồn: ghi chú Ví dụ 10.17 và đoạn sau.
- **Quyết định:** thêm; tám hàng, đúng trần hàng của bảng vết. Hình $\zeta$ trôi dần sang phải theo vòng rà 1 (toàn bài Đ8); trang có hình, trần 30. Sửa theo vòng rà 2 (mạch 4, L10-4-07): dòng quy tắc theo nhãn bước *tìm ký hiệu*, *đưa về $[0;1)$*; $\zeta=\texttt{011101}_2$ ở công thức hiển thị; H31 thêm mốc $0{,}9^m$ và thành chồng lớp chín tệp. Bất biến của bộ giải mã ở `s04-09` (trần 30 ở đây). Sửa theo vòng rà 3 (mạch 4, mục 4.1, mục 6): H31 cắt trục từ 0,4, đánh số ô từ 0,4305, nhãn "còn 7 A", "còn 1 A", "EOS".
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-08` — Cài đặt: điểm cần lưu ý

- **Mạch / bước:** mạch 4; bước 7, cài đặt.
- **Mục đích:** nêu bốn điểm làm bộ giải mã sai hay làm số thực không dùng được.
- **Việc của sinh viên:** chỉ vì sao bảy chữ A không có `EOS` thì bộ giải mã không dừng đúng.
- **Loại NT30:** không thuộc năm loại (danh sách điểm).
- **Nguồn:** ghi chú Thuật toán 10.32 (trường hợp biên), đoạn sau Ví dụ 10.17, đoạn cuối §4.
- **Mặt trang:**
  - "Không `EOS` hay $n$: bộ giải mã không biết lúc dừng."
  - công thức hiển thị $\mathrm A^8:\ [0;\,0{,}9^8)\subset[0;\,0{,}9^7):\ \mathrm A^7$
  - "Khoảng nửa mở: $\zeta=F(s)$ thuộc ký hiệu $s$."
  - "$p_s=0$: khoảng rỗng, không mã được."
  - "Hai phía cùng $P$."
- **Ghi chú diễn giả:** BILL GATES không có `EOS`: giải $\zeta=a_{10}$ cho đúng mười ký hiệu rồi $\zeta=0$, vẫn thuộc khoảng của ␣, nên bộ giải mã phát thêm ký hiệu. Cách dừng là thành phần 4 của Nhận xét 10.4: `EOS` hoặc $n$ truyền kèm. Mỗi ký hiệu xác suất 0,1 thêm $\log_210\approx3{,}32$ bit vào $a$ và $w$, nên 20 ký hiệu đã cần khoảng $66$ bit; mã `ma_so_hoc.py` dùng `Fraction` nên chỉ chạy được trên thông điệp ngắn. TÌM-KÝ-HIỆU quét $O(k)$; tìm nhị phân trên mảng $F$ tốn $O(\log k)$. Nguồn: ghi chú Thuật toán 10.32, §4.2, §4.3 đoạn cuối.
- **Quyết định:** thêm; dòng giới hạn mở mạch 5 dời sang `s04-10` (vòng rà 1, toàn bài mục 4: giới hạn bộ nhớ thuộc phần đánh giá). Sửa theo vòng rà 2 (mạch 4, L10-4-08): dòng `EOS` dùng ví dụ chính (khoảng của tám chữ A nằm trong khoảng của bảy chữ A, ở công thức hiển thị), thêm "Hai phía cùng $P$." (thứ tự ký hiệu ở ghi chú diễn giả). Dòng về phân số chính xác và dấu phẩy động ở ghi chú diễn giả (giữ trang dưới 30 cho trung vị).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-09` — Tính đúng: khoảng mã nằm trong khoảng chuỗi

- **Mạch / bước:** mạch 4; bước 8, tính đúng (Định lý 10.34(a), (b); Ví dụ 10.18).
- **Mục đích:** ba bước: bước lưới, hai đầu, tiền tố.
- **Việc của sinh viên:** chỉ trên hình vì sao `0111` không dùng được dù $0{,}4375$ nằm trong khoảng.
- **Loại NT30:** so sánh, quan hệ không gian: hình H15b.
- **Nguồn:** ghi chú Định lý 10.34 và chứng minh, Ví dụ 10.18, hình `note-khoang-ma-trong-khoang-chuoi.svg`.
- **Mặt trang:**
  - "**Định lý.** $J(b_1\cdots b_\lambda)\subseteq[a_n;\,a_n+\tC{w_n})$; khoảng mã rời nhau: tiền tố."
  - "*Hai đầu:*"
  - công thức hiển thị $\mu=a_n+\tC{w_n}/2,\ z=\lfloor\mu\,2^\lambda\rfloor/2^\lambda,\ 2^{-\lambda}\le\tC{w_n}/2:\qquad a_n\le\mu-2^{-\lambda}<z\le\mu,\qquad z+2^{-\lambda}\le\mu+2^{-\lambda}\le a_n+\tC{w_n}$
  - "**Bất biến giải mã:** $\zeta$ trong ô còn lại."
  - "Trên hình: `011101`, `01110` nằm trong; `0111` vượt ra." (khẳng định của hình)
- **Hình:** `khoang-ma-ba-chuoi-slide.svg` (H15b; vòng rà 2 thêm vạch lưới $1/64$ ở 0,4219; 0,4375; 0,4531; 0,4688; 0,4844).
- **Ghi chú diễn giả:** $\mu=a_n+w_n/2$ là trung điểm, $z$ là số $\lambda$ bit do CHỌN-ĐIỂM cắt ra; *đưa về $[0;1)$* làm ngược THU-HẸP, nên sau mỗi lượt $\zeta$ nằm trong khoảng của phần thông điệp còn lại (H31). $J(u)$ là khoảng mã của chuỗi $u$ (`s02-02`); $b_1\cdots b_\lambda$ là $\lambda$ bit đầu của trung điểm. Đặt $z=2^{-\lambda}\lfloor2^\lambda(a_n+w_n/2)\rfloor$. Bước lưới: $\lambda\ge-\log_2w_n+1$. Hai đầu: $z>a_n+w_n/2-2^{-\lambda}\ge a_n$ và $z+2^{-\lambda}\le a_n+w_n/2+2^{-\lambda}\le a_n+w_n$. Tiền tố: khoảng chuỗi đôi một rời nhau (cùng độ dài, hoặc cùng kết thúc bằng `EOS`), khoảng mã nằm trong chúng nên cũng rời nhau, và theo chứng minh Định lý 10.11 các chuỗi có điều kiện tiền tố. Ví dụ 10.18: `01110` có khoảng mã $[0{,}4375;\,0{,}46875)$, nằm trong khoảng cuối, nên 5 bit cũng đủ; `0111` có khoảng mã $[0{,}4375;\,0{,}5)$ vượt cận trên $0{,}4783$: nối thêm `1111` cho $127/256\approx0{,}496$, ngoài khoảng. Nguồn: ghi chú Định lý 10.34, Ví dụ 10.18.
- **Quyết định:** thêm; ba bước theo nhãn của ghi chú; phần (b) (mã tiền tố) là bước *Tiền tố*; bất đẳng thức hai đầu ở ghi chú diễn giả để trang có hình dưới trần 30. Sửa theo vòng rà 2 (mạch 4, L10-4-09; toàn bài, Đ10): bất đẳng thức "Hai đầu" ở công thức hiển thị, "*Tiền tố:*" gộp vào dòng định lý, thêm "Bất biến giải mã:", H15b có vạch lưới $1/64$. Sửa theo vòng rà 3 (toàn bài, Đ2): công thức "Hai đầu" định nghĩa trung điểm $\mu$ và số cắt $z$; trung điểm viết $\mu$ để khỏi trùng số bit chờ $\tD{m}$ của mạch 5.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-10` — Độ dài và chi phí của mã số học

- **Mạch / bước:** mạch 4; bước 8, bảo đảm và chi phí (Định lý 10.34(c), Hệ quả 10.35).
- **Mục đích:** trả lời câu hỏi trung tâm cho bài toán thứ hai: dưới $I(x)+2$ bit, phần thừa không tăng theo $n$.
- **Việc của sinh viên:** so phần thừa với của Huffman trên bảy chữ A.
- **Loại NT30:** không thuộc năm loại (định lý).
- **Nguồn:** ghi chú Định lý 10.34(c), Hệ quả 10.35, đoạn sau.
- **Mặt trang:**
  - "**Mô hình:** phép số thực $O(1)$."
  - "**Định lý.** CHỌN-ĐIỂM phát $\lambda$ bit:"
  - công thức hiển thị $\forall x:\ \tA{I}\le\lceil\tA{I}\rceil+1<\tA{I}+2:\qquad4{,}386\le6<6{,}386;\qquad6-4{,}386\approx1{,}61<3{,}61$
  - "**Hệ quả** (trung bình, biết $n$): $X_t$ độc lập theo $P$:"
  - công thức hiển thị $nH(P)\le\mathbb E[\lambda(X)]<nH(P)+2$
  - "Mỗi ký hiệu một THU-HẸP; giải mã thêm $O(\log k)$ (tìm nhị phân)."
  - "**Bộ nhớ:** cỡ $\tA{I(x)}$ bit."
- **Ghi chú diễn giả:** $\lambda<-\log_2w_n+2$ và $\lambda\ge I(x)+1$; mọi chuỗi $\lambda'$ bit có khoảng mã trong khoảng chuỗi có $2^{-\lambda'}\le w_n$, tức $\lambda'\ge I(x)$. Hệ quả: $X=X_1\cdots X_n$, độ dài $n$ đã biết, mã dùng đúng $P$; $\mathbb E[I(X)]=nH(P)$, lấy kỳ vọng hai vế. Cận $I(x)+2$ là cận trên của số bit, đúng với mọi thông điệp có $w_n>0$; Hệ quả là giá trị kỳ vọng khi các ký hiệu độc lập cùng phân phối và mã dùng đúng $P$. Phần thừa của Huffman $n(\bar\ell-H)$ tăng tuyến tính theo $n$; của mã số học dưới 2 bit cho cả thông điệp. Mô hình chi phí: phép tính số thực $O(1)$ (giả thiết của Thuật toán 10.32); tìm nhị phân trên mảng $F$. Nguồn: ghi chú Định lý 10.34(c), Hệ quả 10.35.
- **Quyết định:** thêm; dòng thay số trên cùng dòng hiển thị với định lý. Dòng bộ nhớ (giới hạn mở mạch 5) dời từ `s04-08` theo vòng rà 1 (toàn bài mục 4). Sửa theo vòng rà 2 (mạch 4, L10-4-10; toàn bài, Đ10, lỗi nhỏ): "mọi thông điệp" ($\forall x$ ở công thức hiển thị) và "trung bình, biết $n$", công thức hiển thị có bước $\lceil I\rceil+1$ và phép so $1{,}61<3{,}61$ với mã ký hiệu, $O(\log k)$ khi tìm nhị phân, "Bộ nhớ:" viết dạng chung (số cụ thể 20 ký hiệu ở `s05-01`).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

#### `lec10-s04-11` — Bài tập: ba ký hiệu và một số thập phân

- **Mạch / bước:** mạch 4; bước 10, bài tập cuối mạch (Bài tập 10.6).
- **Mục đích:** luyện khoảng chuỗi, CHỌN-ĐIỂM, chuỗi ngắn nhất và giải mã.
- **Việc của sinh viên:** tính khoảng chuỗi của bac trước khi xem lời giải.
- **Loại NT30:** không thuộc năm loại (bài tập có lời giải); bảng.
- **Nguồn:** ghi chú Bài tập 10.6 và lời giải (CMU, trang chiếu 39–44).
- **Mặt trang:**
  - công thức hiển thị $p=(p_{\mathrm a},p_{\mathrm b},p_{\mathrm c})=(0{,}2;\,0{,}5;\,0{,}3),\qquad F=(0;\,0{,}2;\,0{,}7)$
  - "**Câu hỏi:** mã bac; giải mã $0{,}49$ với 3 ký hiệu."
  - bảng `Việc | Kết quả`: khoảng chuỗi | $[0{,}2;\,0{,}7)$; $[0{,}2;\,0{,}3)$; $[0{,}27;\,0{,}3)$; CHỌN-ĐIỂM | $\lambda=7$, `0100100`; ngắn nhất | `010010`; giải mã | bbc
  - "**Lời giải:** 5 bit cho khoảng rộng $1/32>0{,}03$."
- **Ghi chú diễn giả:** thứ tự a, b, c; $F=(0;\,0{,}2;\,0{,}7)$. Mọi chuỗi 5 bit có khoảng mã rộng $1/32>0{,}03$, nên chuỗi ngắn nhất có 6 bit. b cho $[0{,}2;\,0{,}7)$; a cho $[0{,}2;\,0{,}3)$; c cho $a_3=0{,}2+0{,}1\cdot0{,}7=0{,}27$, $w_3=0{,}03$. $I=-\log_20{,}03\approx5{,}06$, $\lambda=7$; trung điểm $0{,}285\cdot2^7=36{,}48$, phần nguyên 36 là `0100100`, khoảng mã $[0{,}28125;\,0{,}2890625)$. `010010` có khoảng mã $[0{,}28125;\,0{,}296875)$, cũng nằm trong. Giải mã: $0{,}49$ cho b, $\zeta\gets(0{,}49-0{,}2)/0{,}5=0{,}58$; b, $\zeta\gets0{,}76$; c. Nguồn: ghi chú Bài tập 10.6.
- **Quyết định:** thêm. Dữ liệu và $F$ thành công thức hiển thị (vòng rà 1, mạch 4). Sửa theo vòng rà 2 (mạch 4, ưu tiên 3): ô khoảng chuỗi ghi ba bước. Nhãn "Lời giải:" trước bảng không thêm (trang 30, giữ trung vị).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-05`. **Mục tiêu:** 5.

### Mạch 5 — Mã số học với thanh ghi hữu hạn (`#/5`, 11 trang, 18 phút)

Vòng rút gọn của NT-DSFA-14 cho cải tiến (bước 9 của bài toán thứ hai): giới hạn của số thực và ý tưởng phát bit sớm (`s05-01`), thanh ghi và ba trường hợp, phần hai của ý tưởng (`s05-02`), listing mã hóa (`s05-03`) và chạy tay (`s05-04` ▶), listing giải mã (`s05-05`) và chạy tay (`s05-06` ▶), hai kết quả chính (bước 8: `s05-07`, `s05-08`), chi phí (`s05-09`), bài tập (`s05-10`). Trang cài đặt riêng của bản trước gộp vào các trang có sẵn (vòng rà 1, mạch 5, mục 4): điều kiện $N\le Q$, $f_s\ge1$ vào "Đầu vào:" của `s05-03`; "cùng $R$, thứ tự ký hiệu, cách dừng" vào "Lưu ý:" của `s05-05`; "hết dòng bit thì đọc 0" vào listing `s05-05`; "tích vừa $2R$ bit" vào dòng "Mô hình:" của `s05-09`; LZMA, AV1 vào ghi chú diễn giả `s05-09`. Ví dụ tính tay chính của mạch: cbb với $f_{\mathrm a}=1$, $f_{\mathrm b}=2$, $f_{\mathrm c}=7$, $R=16$ (Ví dụ 10.20); BILL GATES với thanh ghi năm chữ số thập phân (Ví dụ 10.19) chỉ ở ghi chú diễn giả.

#### `lec10-s05-00` — Mã số học với thanh ghi hữu hạn (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 5, `id="mach-5"`, `#/5`.
- **Mặt trang:** "5." · "Mã số học với thanh ghi hữu hạn" · keys "thanh ghi · ba trường hợp chuẩn hóa · bit chờ · khoảng con nguyên không rỗng · phần thừa do làm tròn" (NT-DSFA-17: không dòng dẫn).
- **Ghi chú diễn giả:** ý cốt lõi: số thực dài dần theo thông điệp; hai thanh ghi cố định là đủ khi bit đầu đã chốt được phát sớm và khoảng được nhân đôi. Kế thừa mã số học với số thực của mạch 4; 20 ký hiệu xác suất 0,1 đã vượt 64 bit. Trao cho mạch tổng kết: bộ mã chạy với $R=16$ hay 32, đổi lại phần thừa do làm tròn tăng theo $n$. Nguồn: ghi chú §5.
- **Quyết định:** sửa lead theo vòng rà 1 (mạch 5, P6): giới hạn đứng trước lời giải. **Số đếm:** không tính. **note-topic-id:** `lec-10-topic-06`. Vòng rà 3 (NT-DSFA-17, người dùng 2026-12-23): bỏ dòng dẫn, ý cốt lõi sang ghi chú diễn giả; keys là kiến thức sinh viên nắm được sau mạch, thuật ngữ của ghi chú, không số hay đối tượng của ví dụ.

#### `lec10-s05-01` — Bit đầu chung được phát sớm

- **Mạch / bước:** mạch 5; giới hạn của số thực và ý tưởng của cải tiến (bước 5).
- **Mục đích:** nêu vì sao số thực không đủ, rồi cho thấy bit đầu chung của hai đầu khoảng không còn đổi, được phát và khoảng được phóng to lại, và chỗ quy tắc này kẹt.
- **Việc của sinh viên:** trước khi xem dòng 3, dự đoán: nếu khoảng cứ co quanh $\tfrac12$ như thanh 2, thanh ghi 16 bit sẽ gặp gì.
- **Loại NT30:** quan hệ không gian: hình H16.
- **Nguồn:** ghi chú đoạn cuối §4, đoạn mở §5, Ví dụ 10.19, đoạn sau về tràn dưới, Ví dụ 10.20 (khoảng chuỗi của cbb).
- **Mặt trang:**
  - "Số thực: 20 ký hiệu xác suất 0,1 cần quá 64 bit:"
  - công thức hiển thị $20\log_210\approx66{,}4>64$
  - công thức hiển thị (mô hình cbb) $\mathrm{cbb}:\ p_{\mathrm a}=0{,}1,\ p_{\mathrm b}=0{,}2,\ p_{\mathrm c}=0{,}7$
  - "Khoảng chỉ co: bit đầu chung phát ngay, rồi nhân đôi." (khẳng định của hình, NT30)
  - "Chứa $\tfrac12$: không phát, dù hẹp mãi."
  - công thức hiển thị (lời đáp câu dự đoán) $[0{,}49995;\,0{,}50005)\cdot2^{16}:\ \texttt{low}=32\,765,\ \texttt{high}=32\,771,\ \texttt{range}=7,\ \lfloor7\cdot f_{\mathrm a}/N\rfloor=0$
- **Hình:** `bit-dau-chung-slide.svg` (H16, thêm thanh 4 theo vòng rà 2): ba thanh như mục 5, rồi thanh 4 dưới thanh 3, nối bằng mũi tên nhãn "×16": thanh 3 sau khi phát `0110` và phóng to 16 lần, $[0{,}384;\,0{,}412)\mapsto[0{,}144;\,0{,}592)$, mốc hai đầu "0,144", "0,592"; trên thanh 4 điểm $\tfrac14$ là chấm viền đậm, nhãn "điểm ¼: 01". Bảy nhãn: ba chỉ số lượt "c", "cb", "cbb" ở đầu trái ba thanh (như H14), "chung: 0110", "qua 1/2", "×16", "điểm ¼: 01". Thanh 4 là trạng thái cuối của `s05-04` ($9\,416/2^{16}\approx0{,}144$, $38\,776/2^{16}\approx0{,}592$).
- **Ghi chú diễn giả:** mỗi ký hiệu xác suất $0{,}1$ thêm $3{,}32$ bit cho $a$, $w$; 20 ký hiệu đã vượt số dấu phẩy động 64 bit. Mô hình $f_{\mathrm a}=1$, $f_{\mathrm b}=2$, $f_{\mathrm c}=7$: c cho $[0{,}3;1)$, b cho $[0{,}37;\,0{,}51)$, b cho $[0{,}384;\,0{,}412)$. Sau cb khoảng chứa $\tfrac12$, không bit đầu nào chung; sau cbb hai đầu cùng bắt đầu bằng `0110`. Thập phân: hai thanh ghi năm chữ số cho BILL GATES phát chữ số đầu chung rồi dịch trái, ra $0{,}2572167752$, khớp $a_{10}$ (NG tr. 101–102). Quy tắc kẹt khi `high` $=40344$, `low` $=39810$: chữ số đầu 4 và 3, khoảng có thể co quanh $0{,}4$ tới khi không ký hiệu nào còn khoảng con; đó là tràn dưới (underflow). Lời đáp câu dự đoán: khoảng $[0{,}49995;\,0{,}50005)$ chỉ chứa 7 số nguyên 16 bit, a với $f_{\mathrm a}=1$ nhận $\lfloor7/10\rfloor=0$ đơn vị, mất khoảng con. Điểm ¼ trên thanh 4 dùng ở cuối dòng (KẾT-THÚC-DÒNG trong ví dụ vết 16 bit). Cách sửa: xóa chữ số thứ hai và đếm, $40344\to43449$, $39810\to38100$; trên hệ nhị phân, các chữ số bị xóa là bit chờ. Nguồn: ghi chú §4 đoạn cuối, §5.1.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P6, mục 1.2a): giới hạn của số thực lên mặt trang; câu "rồi nhân đôi khoảng" nói vì sao thanh ghi giữ được cỡ cố định; việc của sinh viên không còn đọc thẳng nhãn "chung: 0110". Sửa theo vòng rà 2 (mạch 5, P-1): $20\log_210\approx66{,}4$ ở công thức hiển thị, dòng 3 nói hậu quả, H16 thêm thanh 4 "×16" với điểm ¼, việc của sinh viên thành câu dự đoán. Sửa theo vòng rà 3 (mạch 5, P-1): mô hình cbb ở công thức hiển thị, ba chỉ số lượt trên H16 (bảy nhãn), lời đáp bằng số cho câu dự đoán ($\texttt{range}=7<N$).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-02` — Thanh ghi và ba trường hợp chuẩn hóa

- **Mạch / bước:** mạch 5; phần hai của ý tưởng (bước 5, Định nghĩa 10.36): thanh ghi là khoảng thực được phóng to.
- **Mục đích:** cho thanh ghi, khoảng thực nó chỉ, ba trường hợp và bit chờ.
- **Việc của sinh viên:** với $R=16$ (mốc trên hình), xếp `low` $=20\,000$, `high` $=45\,000$ vào một trường hợp.
- **Loại NT30:** quan hệ không gian, quá trình: hình H17.
- **Nguồn:** ghi chú Định nghĩa 10.36, hình `note-ba-nhanh-chuan-hoa.svg`, câu tự kiểm tra 1 của §5.
- **Mặt trang:**
  - "Thanh ghi (register) `low`, `high` $R$ bit chỉ khoảng $[\texttt{low}/2^R;\,(\texttt{high}+1)/2^R)$."
  - "$\tD{m}\gets\tD{m}+1$: bit chờ (pending bits)."
  - "Trên hình: hai nửa phát một bit; khoảng giữa vẫn nhân đôi, nợ bit ngược." (khẳng định của hình, NT30)
  - công thức hiển thị $[\texttt{low};\,\texttt{high}+1)\times2=[2\,\texttt{low};\,2\,\texttt{high}+2)$
  - công thức hiển thị (ba phép phóng to) $[0;2Q)\ni x\mapsto2x,\qquad[2Q;4Q)\ni x\mapsto2(x-2Q),\qquad[Q;3Q)\ni x\mapsto2(x-Q)$
- **Hình:** `ba-truong-hop-slide.svg` (H17, sửa theo vòng rà 2): bốn trục xếp dọc, mỗi trục hai hàng mốc: hàng trên "0", "Q", "2Q", "3Q", "4Q", hàng dưới "0", "¼", "½", "¾", "1"; góc hình hai `<text>` riêng "R = 16" và "Q = 16 384"; ba trục đầu mỗi trục một khoảng và mũi tên phóng to xuất phát từ điểm cố định của nó (chấm tròn viền đậm ở 0, 1, ½), nhãn "nửa dưới: phát 0", "nửa trên: phát 1", "giữa: sau 01, 10"; trục thứ tư khoảng $[0{,}144;\,0{,}592)$ (trạng thái cuối của cbb) với hai chấm ở ¼ và ½ nằm trong, nhãn "dừng: phủ ¼, ½"; một nhãn chung "nhân đôi". Số của cbb trên hai trục đầu (số không tính nhãn): trục "nửa dưới" $[17\,561;\,21\,230]\mapsto[35\,122;\,42\,461]$, trục "nửa trên" $[35\,122;\,42\,461]\mapsto[4\,708;\,19\,387]$; trục "khoảng giữa" không ghi số, để không lộ lời giải câu hỏi của ví dụ vết. Bảy phần tử có nhãn, mọi nhãn ≤ 5 âm tiết.
- **Ghi chú diễn giả:** $Q=2^{R-2}$ là một phần tư thanh ghi, nên $Q$, $2Q$, $3Q$ ứng với $\tfrac14$, $\tfrac12$, $\tfrac34$; $\texttt{range}=\texttt{high}-\texttt{low}+1$. Chuẩn hóa (renormalization): nửa dưới khi $\texttt{high}<2Q$, bit đầu 0; nửa trên khi $\texttt{low}\ge2Q$, bit đầu 1; khoảng giữa khi $Q\le\texttt{low}$ và $\texttt{high}<3Q$: khoảng nằm trong $[\tfrac14;\tfrac34)$, hai bit đầu là `01` hay `10`, chưa biết bit nào, nên ghi một bit chờ. Bit kế tiếp phát ra quyết định: là 0 thì khoảng ở $[\tfrac14;\tfrac12)$, hai bit đầu `01`, bit chờ là 1; là 1 thì `10`, bit chờ là 0. Mỗi trường hợp phóng to khoảng gấp đôi quanh điểm cố định 0, 1 hay $\tfrac12$. Với $R=16$, $Q=16\,384$: `high` $=45\,000\ge2Q$, `low` $<2Q$, $Q\le20\,000$ và $45\,000<3Q=49\,152$: khoảng giữa. Nguồn: ghi chú Định nghĩa 10.36, câu tự kiểm tra 1 §5.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P1, P2; toàn bài, Đ4): khoảng thực của thanh ghi lên mặt trang; mốc $Q$, $2Q$, $3Q$ và nhãn "sau: 01 hay 10" lên hình; $G(s)$ chuyển sang "Đầu vào:" của `s05-03`, nơi nó được dùng lần đầu. Sửa theo vòng rà 2 (mạch 5, P-6): khẳng định "vẫn nhân đôi, nợ bit ngược", công thức hiển thị giải thích $+1$ của `high`, H17 thêm trục "dừng" và tách nhãn góc. Sửa theo vòng rà 3 (mạch 5, P-2): ba phép phóng to $x\mapsto2x$, $2(x-2Q)$, $2(x-Q)$ ở công thức hiển thị (lý do của "trừ 2Q", "trừ Q" và của biến dời $u$); số cbb trên hai trục đầu của H17.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-03` — Thuật toán: mã hóa số học nguyên

- **Mạch / bước:** mạch 5; bước 6, listing (Thuật toán 10.37, phần mã hóa).
- **Mục đích:** viết THU-HẸP-NGUYÊN, CHUẨN-HÓA, PHÁT-BIT, KẾT-THÚC-DÒNG.
- **Việc của sinh viên:** chỉ dòng phát bit chờ; từ dòng dữ kiện, kiểm $N\le Q$ cho cbb.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 10.37 (giả thiết, các bước, trường hợp biên).
- **Mặt trang:**
  - "**Đầu vào:** $x$ có `EOS` hay $n$ gửi kèm; $f_s\ge1$; số đếm tích lũy $G$, $N\le Q$:"
  - công thức hiển thị $G(s)=\sum_{s'<s}f_{s'},\quad N=\sum_sf_s,\quad Q=2^{R-2}$
  - "**Đầu ra:** dòng bit."
  - công thức hiển thị $\texttt{high}\gets\texttt{low}+\Bigl\lfloor\dfrac{\underbrace{\tC{\texttt{range}}}_{(1)}\,\underbrace{(G(s)+f_s)}_{(2)}}{N}\Bigr\rfloor\underbrace{-1}_{(3)}$
  - "(1) độ rộng cũ · (2) đếm tới hết $s$ · (3) `high` thuộc khoảng." (`.formula-legend`)
  - công thức hiển thị (dữ kiện cbb) $\mathrm{cbb}:\ f=(1,2,7),\ G=(0,1,3),\ N=10,\ R=16;\quad x_1=\mathrm c\Rightarrow\texttt{low}=19\,660,\ \texttt{range}=45\,876$
  - công thức hiển thị (dòng thay số, hàng riêng dưới chú giải) $x_2=\mathrm b:\quad\texttt{high}=19\,660+\lfloor45\,876\cdot3/10\rfloor-1=33\,421$
  - "**Trực quan.** Như THU-HẸP, làm tròn xuống."

```
MÃ-HÓA-NGUYÊN(x):                   │ CHUẨN-HÓA: lặp
  low ← 0; high ← 2^R − 1; m ← 0    │   nửa dưới: high < 2Q:
  với t = 1..n:                     │     PHÁT-BIT(0)
    THU-HẸP-NGUYÊN(xₜ); CHUẨN-HÓA   │   nửa trên: low ≥ 2Q:
  KẾT-THÚC-DÒNG                     │     PHÁT-BIT(1); trừ 2Q
                                    │   khoảng giữa: Q ≤ low,
THU-HẸP-NGUYÊN(s): high trước low   │     high < 3Q: m ← m + 1; trừ Q
  range ← high − low + 1            │   dừng: không trường hợp nào đúng
  high ← low − 1                    │   nhân đôi, sau mỗi trường hợp:
    + ⌊range·(G(s)+fₛ)/N⌋           │     low ← 2·low
  low ← low + ⌊range·G(s)/N⌋        │     high ← 2·high + 1
KẾT-THÚC-DÒNG: phát điểm ¼ hay ½    │
  b ← bit thứ hai của low           │ PHÁT-BIT(b):
  m ← m + 1; PHÁT-BIT(b)            │   phát b, rồi m bit 1 − b; m ← 0
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột, 14 và 14 dòng (mỗi cột một dòng trống), thủ tục dài nhất 11 dòng; "trừ 2Q", "trừ Q" là trừ khỏi cả hai thanh ghi. cbb: $N=10\le Q=16\,384$ với $R=16$; $N>Q$ có thể làm một ký hiệu $f_s=1$ nhận $0$ đơn vị, chẳng hạn $\texttt{range}=16\,386$, $N=20\,000$ (câu tự kiểm tra 2 §5). Dòng thay số là ký hiệu b thứ nhất, sau c cho `low` $=19\,660$, `high` $=65\,535$: $45\,876\cdot3/10=13\,762{,}8$ làm tròn xuống $13\,762$; `low` mới $=19\,660+\lfloor4\,587{,}6\rfloor=24\,247$, khớp hàng 2 của `s05-04`. Tính `low` trước thì `high` dùng `low` mới, sai. $-1$ vì `high` là điểm cuối thuộc khoảng: khoảng thực là $[\texttt{low}/2^R;\,(\texttt{high}+1)/2^R)$, nên nhân đôi cho `high` đuôi 1. Mỗi lượt CHUẨN-HÓA nhân `range` lên 2, mà $\texttt{range}\le2^R$, nên vòng lặp dừng; khi dừng, $\texttt{low}<2Q\le\texttt{high}$ và ($\texttt{low}<Q$ hoặc $\texttt{high}\ge3Q$). KẾT-THÚC-DÒNG: $\texttt{low}<Q$ thì phát `01`, ngược lại $\texttt{high}\ge3Q$ thì phát `10`; bit thứ hai của `low` là 0 thì $\texttt{low}<Q$ và điểm $\tfrac14$ (`01`) nằm trong khoảng; là 1 thì điểm $\tfrac12$ (`10`). Mã: `thu_hep_nguyen`, `phat_bit`, `chuan_hoa`, `ket_thuc_dong`, `ma_hoa_nguyen` (`ma_so_nguyen.py`). Nguồn: ghi chú Thuật toán 10.37 và đoạn sau.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P5, mục 4; toàn bài, T14): "Đầu vào:" nhận giả thiết của trang cài đặt cũ và hai cách dừng (`EOS` hay $n$, khớp cbb); dòng thay số đổi sang b thứ nhất để phép làm tròn lộ ra; chú giải thêm (3); dòng "nhân đôi" ghi "sau mỗi trường hợp" như ghi chú. Chữ ngoài `<pre>` đo ở mục 10, dưới trần 40; người viết deck kiểm vừa khung 1280 × 720 và 390 px; nếu tràn, công thức, chú giải, dòng thay số và "Trực quan." sang `s05-02` thay dòng "Khoảng giữa:" (mục 14). Sửa theo vòng rà 2 (mạch 5, P-2): "số đếm tích lũy $G$" trên dòng "Đầu vào:", định nghĩa $G$, $N$, $Q$ ở công thức hiển thị, dòng dữ kiện cbb sau c ngay trên dòng thay số; "tính `high` trước, từ `low` cũ" ở ghi chú diễn giả. Nếu phải dùng phương án dự phòng (dời công thức sang `s05-02`), giữ dòng $m\gets m+1$ ở `s05-02`. Sửa theo vòng rà 3 (mạch 5, P-4; listing ≤ 34 ký tự): dòng tiêu đề thủ tục "THU-HẸP-NGUYÊN(s): high trước low" và "KẾT-THÚC-DÒNG: phát điểm ¼ hay ½"; dòng `high` tách hai dòng, viết $\texttt{low}-1+\lfloor\cdot\rfloor$ (cùng giá trị với công thức hiển thị).
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-04` — Ví dụ: vết 16 bit cho cbb ▶

- **Mạch / bước:** mạch 5; chạy tay ngay sau listing (ví dụ tính tay chính của mạch, NT23); câu hỏi của mạch (NT33).
- **Mục đích:** chạy *thu hẹp*, ba trường hợp, bit chờ và KẾT-THÚC-DÒNG trên ba ký hiệu.
- **Việc của sinh viên:** sau khi hàng b thứ nhất hiện `low`, `high`, so với $Q$, $3Q$ trên dòng dữ kiện và trả lời câu hỏi trước khi bấm.
- **Loại NT30:** trạng thái, quá trình: bảng vết hiện dần.
- **Nguồn:** ghi chú Ví dụ 10.20 và đoạn sau.
- **Mặt trang:**
  - công thức hiển thị $f=(1,2,7),\ G=(0,1,3),\ N=10,\ R=16,\ Q=16\,384,\ 2Q=32\,768,\ 3Q=49\,152$
  - bảng `Bước | low trước | high trước | Trường hợp | Phát | $\tD{m}$ sau`: c | 19660 | 65535 | dừng | | 0; b | 24247 | 33421 | khoảng giữa | | 1; ↳ | 15726 | 34075 | dừng | | 1; b | 17561 | 21230 | nửa dưới | `0`·**`1`** | 0; ↳ | 35122 | 42461 | nửa trên | `1` | 0; ↳ | 4708 | 19387 | nửa dưới | `0` | 0; KẾT-THÚC-DÒNG | 9416 | 38775 | $\texttt{low}<Q$: phủ ¼ | `0`·**`1`** | 0
  - "**Câu hỏi:** b thứ nhất: trường hợp nào, phát gì?" (một hộp, đứng sẵn)
  - "**Lời giải:**" công thức hiển thị $Q\le24\,247,\ 33\,421<3Q:\quad[0{,}37;\,0{,}51)\subset[\tfrac14;\tfrac34)$
  - công thức hiển thị (dòng ra) $\texttt{0110}\cdot\texttt{01}=0{,}390625\in[0{,}384;\,0{,}412)$
- **Fragment** (`<tr class="fragment">`, ô `class="fragment"` và hai khối, 10 lượt): lượt 1 hàng c; lượt 2a ba ô đầu của hàng b thứ nhất (*thu hẹp*: `low`, `high`); lượt 2b ba ô sau ("khoảng giữa", $m=1$; *chuẩn hóa*); lượt 3 dòng "Lời giải:"; lượt 4–8 năm hàng còn lại (hàng b thứ hai phát `0` rồi bit chờ `1`, chữ `1` tô `term-d` và in đậm, cột $m$ về 0; hàng cuối là KẾT-THÚC-DÒNG, phát `0`·**`1`**, chữ `1` là bit chờ cộng thêm); lượt 9 dòng ra. Dòng dữ kiện, đầu bảng và hộp "Câu hỏi:" đứng sẵn. Ô "Bước" của các hàng chuẩn hóa ghi "↳".
- **Ghi chú diễn giả:** `0110` của dòng ra là phần chung của thanh 3 trên H16, `01` là điểm ¼ trên thanh 4; mỗi hàng ↳ ghi `low`, `high` sau lần nhân đôi trước, trước khi xét trường hợp. $2Q=32\,768$, $3Q=49\,152$, $G=(0,1,3)$. Mỗi hàng ghi hai thanh ghi trước thao tác của hàng đó, cột $m$ ghi giá trị sau thao tác; hàng có ô "Bước" trống là lượt chuẩn hóa kế tiếp. Ở b thứ nhất, $24\,247/2^{16}\approx0{,}37$ và $33\,422/2^{16}\approx0{,}51$ (thanh 2 của H16): khoảng chứa $2Q$ nhưng nằm trong $[Q;\,3Q)$, nên một bit vào hàng chờ; phương án "phát 0" hay "phát 1" là đoán theo cận dưới hay cận trên. Ở b thứ hai, khoảng vào nửa dưới: phát `0` cùng bit chờ `1`. Kết thúc: `low` $=9\,416<Q$, bit thứ hai là 0, $m=0$, nên $m+1=1$ bit 1 sau bit 0: `01`, tức điểm $\tfrac14$ của khoảng. Dòng `011001` biểu diễn $0{,}390625\in[0{,}384;\,0{,}412)$; bốn bit đầu `0110` là phần chung của thanh 3 trên H16. Nguồn: ghi chú Ví dụ 10.20.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P1, P3): $Q$ vào dòng dữ kiện (một công thức), ô trường hợp của hàng cuối ghi $\texttt{low}<Q$ để thấy vì sao KẾT-THÚC-DÒNG phát `01`. Giá trị thập phân thay chuỗi 16 bit để bảng vừa khung 390 px; chuỗi nhị phân ở ghi chú. Cột "khoảng thực" và dải SVG trong bảng không làm (mục 17). Sửa theo vòng rà 2 (mạch 5, P-3; toàn bài, Đ9): dòng dữ kiện có $G$, $2Q$, $3Q$; hàng b thứ nhất hiện hai lượt; ô "↳"; bit chờ trả ở hàng b thứ hai viết `0`·**`1`**; hàng cuối "dừng: phủ ¼, ½"; dòng ra là công thức hiển thị nối với H16. Dải thanh H33 trên bảng không thêm (trần 30, bảng đã chiếm khung). Sửa theo vòng rà 3 (mạch 5, P-3): đầu bảng "trước", "sau" nói quy ước ghi; "Lời giải:" là lý do ($[0{,}37;0{,}51)\subset[\tfrac14;\tfrac34)$, nối thanh 2 của H16) thay lặp ô; hàng KẾT-THÚC-DÒNG ghi $\texttt{low}<Q$ và `0`·**`1`**. Nhãn dưới ngoặc "chung", "điểm ¼" ở dòng ra không làm (tiếng Việt trong `\text{}`, NT26); ghi chú diễn giả nói thay.
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-05` — Thuật toán: giải mã số học nguyên

- **Mạch / bước:** mạch 5; bước 6, listing (Thuật toán 10.37, phần giải mã).
- **Mục đích:** viết bộ giải mã chạy cùng phép thu hẹp và chuẩn hóa với bộ mã, từng dòng.
- **Việc của sinh viên:** so cột phải với CHUẨN-HÓA của `s05-03`, chỉ hai chỗ khác; nói vì sao biến dời $u$ là $0$, $2Q$ hay $Q$.
- **Loại NT30:** quá trình: listing.
- **Nguồn:** ghi chú Thuật toán 10.37 (GIẢI-MÃ-NGUYÊN, TÌM-SỐ-ĐẾM, giả thiết, trường hợp biên).
- **Mặt trang:**
  - "**Đầu vào:** dòng bit; $f_s$, $G(s)$, $N$ như bộ mã."
  - "**Đầu ra:** $x_1\cdots x_n$."
  - "**Trực quan.** `count` là vị trí của `code` trong khoảng, đổi sang thang $0..N-1$."
  - công thức hiển thị $G(s)\le\texttt{count}<G(s)+f_s\iff\texttt{low}'\le\texttt{code}\le\texttt{high}'$
  - "**Lưu ý:** cùng $R$, thứ tự ký hiệu và cách dừng."

```
GIẢI-MÃ-NGUYÊN(bit):                │ TÌM-SỐ-ĐẾM:
  low ← 0; high ← 2^R − 1           │   r ← high − low + 1
  code ← R bit đầu                  │   trả ⌊((code − low + 1)·N − 1)/r⌋
    (hết dòng: bit 0)               │
  lặp:                              │ chuẩn hóa (bộ giải mã): lặp
    tìm số đếm:                     │   nửa dưới, high < 2Q: u ← 0
      count ← TÌM-SỐ-ĐẾM            │   nửa trên, low ≥ 2Q: u ← 2Q
      chọn s: G(s) ≤ count          │   giữa, Q ≤ low, high < 3Q: u ← Q
        < G(s) + fₛ; phát s         │   dừng: không trường hợp nào đúng
    dừng: s = EOS hay đủ n ký hiệu │   nhân đôi: low ← 2(low − u)
    thu hẹp: THU-HẸP-NGUYÊN(s)      │     high ← 2(high − u) + 1
    chuẩn hóa: như cột phải         │     code ← 2(code − u) + bit kế
```

- **Ghi chú diễn giả:** mật độ trang listing: hai cột, 12 và 12 dòng, thủ tục dài nhất 12 dòng. Hai chỗ khác CHUẨN-HÓA của bộ mã: không phát bit và không đếm $m$; `code` chịu cùng phép trừ $d$ như hai thanh ghi, rồi nhân đôi và nhận bit kế tiếp. Ba điều kiện của cột phải giống bộ mã; vòng lặp dừng ở cùng chỗ. `count`: `code − low` là vị trí của `code` trong khoảng, nhân $N$ rồi chia độ rộng là đổi sang thang số đếm; $+1$ và $-1$ khớp với cách THU-HẸP-NGUYÊN làm tròn xuống, nên `code` trong khoảng con của $s$ thì $G(s)\le\texttt{count}<G(s)+f_s$. Công thức hiển thị: `low'`, `high'` là kết quả của THU-HẸP-NGUYÊN$(s)$; đẳng thức đúng chính xác trên số nguyên. Hai phía phải cùng $R$, cùng thứ tự ký hiệu và cùng cách dừng: `EOS`, hay $n$ truyền kèm (Nhận xét 10.4, thành phần 4). TÌM-SỐ-ĐẾM tính độ rộng hiện thời $r$ từ `low`, `high`, như hàm `tim_so_dem` của gói. Mã: `tim_so_dem`, `giai_ma_nguyen` (`ma_so_nguyen.py`). Nguồn: ghi chú Thuật toán 10.37.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P5, mục 4; toàn bài, T14): chuẩn hóa của bộ giải mã viết từng dòng ở cột phải, gọi tên bước của ghi chú; TÌM-SỐ-ĐẾM dùng độ rộng hiện thời; "Trực quan." cho `count`; "Lưu ý:" và trường hợp biên nhận từ trang cài đặt cũ. Sửa theo vòng rà 2 (mạch 5, P-5): cột phải mở bằng "chuẩn hóa (bộ giải mã): lặp", điều kiện ngắn trên từng trường hợp, thêm dòng "dừng"; biến dời đổi từ $d$ (độ sâu ở mạch 2) thành $u$; cột trái "chuẩn hóa: như cột phải"; phép đệm bit 0 lên dòng nạp `code`. Ghi chú diễn giả thêm: `count` $<G(s)+f_s$ đúng khi `code` không vượt `high` mới, nên $+1$, $-1$ của TÌM-SỐ-ĐẾM khớp phép làm tròn của `high`. Sửa theo vòng rà 3 (mạch 5, P-5): đẳng thức $G(s)\le\texttt{count}<G(s)+f_s\iff\texttt{low}'\le\texttt{code}\le\texttt{high}'$ ở công thức hiển thị, lý do của "+1, −1"; listing ≤ 34 ký tự (*chọn s* hai dòng, đệm bit 0 dòng riêng).
- **Số đếm:** đo ở mục 10 (chữ ngoài `<pre>`). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-06` — Ví dụ: giải mã 011001 ▶

- **Mạch / bước:** mạch 5; chạy tay tiếp, cùng ví dụ (giải mã).
- **Mục đích:** chạy *tìm số đếm*, *thu hẹp*, *chuẩn hóa* trên ba ký hiệu.
- **Việc của sinh viên:** tính `count` của ký hiệu thứ ba trước khi ô đó hiện.
- **Loại NT30:** trạng thái, quá trình: bảng vết hiện dần.
- **Nguồn:** ghi chú đoạn sau Ví dụ 10.20; mã gói (`giai_ma_nguyen`), tính lại ở mục 9.
- **Mặt trang:**
  - bảng `$t$ | code | low | range | count | $x_t$ | Chuẩn hóa`: 1 | 25600, đệm 0 | 0 | 65536 | 3 | c | dừng; 2 | 25600 | **19660** | **45876** | $\lfloor(5\,941\cdot10-1)/45\,876\rfloor=1$ | b | khoảng giữa: $2(25\,600-Q)+0=18\,432$; 3 | 18432 | **15726** | **18350** | 1 | b | —
  - "count $=\lfloor((\texttt{code}-\texttt{low}+1)N-1)/\texttt{range}\rfloor$."
  - "Ô đậm: `low`, `range` trùng bộ mã."
  - "**Kết luận:** cbb, dừng sau $n=3$."
- **Fragment** (`<tr class="fragment">`, ô `class="fragment"` và hai khối, 5 lượt): lượt 1–2 mỗi lượt một hàng; lượt 3 bốn ô đầu của hàng 3 (`code`, `low`, `range`); lượt 4 ô `count`, $x_t$ và "Chuẩn hóa" của hàng 3; lượt 5 dòng "Kết luận:". Đầu bảng, dòng công thức và dòng "Ô đậm:" đứng sẵn.
- **Ghi chú diễn giả:** hàng 1: $\lfloor(25\,601\cdot10-1)/65\,536\rfloor=3$, $G(\mathrm c)=3\le3<10$: c; THU-HẸP-NGUYÊN cho `low` $=19\,660$, `high` $=65\,535$, CHUẨN-HÓA dừng ngay. Hàng 2: $1\le1<3$: b; thu hẹp cho `low` $=24\,247$, `high` $=33\,421$, khoảng giữa: `low`, `high`, `code` cùng trừ $Q$ rồi nhân đôi, `code` $=2(25\,600-16\,384)+0=18\,432$; lượt kế dừng. Hàng 3: $\lfloor(2\,707\cdot10-1)/18\,350\rfloor=1$: b. Bộ giải mã đi qua đúng các `low`, `high` của bộ mã ở `s05-04`. Nguồn: ghi chú đoạn sau Ví dụ 10.20; hàng 3 tính lại bằng `giai_ma_nguyen` (mục 9).
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P4, P8): thêm cột "Chuẩn hóa" (lượt chuẩn hóa sau ký hiệu) để thấy `code` đổi từ 25 600 sang 18 432; việc của sinh viên đổi sang ký hiệu thứ ba vì dòng công thức đã tính ký hiệu thứ hai. Sửa theo vòng rà 2 (mạch 5, P-4): ô `count` của hàng 3 thành lượt riêng; ô khoảng giữa ghi bit kế $+0$; ô `low`, `range` trùng bộ mã in đậm, dòng "Ô đậm:" nói vì sao (Mệnh đề 10.40 nhìn thấy được); phép đệm bit 0 vào ô `code` hàng 1, cột "Ký hiệu" thành $x_t$ (giữ trang dưới 30 cho trung vị). Sửa theo vòng rà 3 (mạch 5, P-7): dòng công thức đứng sẵn chỉ còn công thức tổng quát; phép thay số của ký hiệu 2 vào ô `count` hàng 2, hiện cùng lượt 2.
- **Số đếm:** đo ở mục 10 (khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-07` — Tính đúng: bit chờ và khoảng con khác rỗng

- **Mạch / bước:** mạch 5; bước 8, tính đúng (Bổ đề 10.38, 10.39), có bất biến lúc dừng chuẩn hóa.
- **Mục đích:** hai bổ đề: bit phát ra đúng, và mỗi ký hiệu luôn còn khoảng con; bất biến lúc CHUẨN-HÓA dừng nối hai bổ đề với KẾT-THÚC-DÒNG.
- **Việc của sinh viên:** nói vì sao cần $N\le Q$, không chỉ $N\le2^R$ (câu tự kiểm tra 2 của ghi chú).
- **Loại NT30:** không thuộc năm loại (chứng minh).
- **Nguồn:** ghi chú Bổ đề 10.38 (ý tưởng chứng minh), Bổ đề 10.39 và chứng minh, đoạn "Dừng" của Thuật toán 10.37; đọc thêm "Chứng minh Bổ đề 10.38".
- **Mặt trang:**
  - "**Bổ đề.** Sau $\tD{m'}$ lần khoảng giữa rồi nửa dưới, mọi điểm của khoảng chuỗi bắt đầu bằng $0\,1^{\tD{m'}}$; nửa trên: $1\,0^{\tD{m'}}$."
  - "**Bất biến:** CHUẨN-HÓA lặp tới khi khoảng phủ ½ và ¼ hay ¾, nên $\tC{\texttt{range}}\ge Q+2$:"
  - công thức hiển thị $\texttt{low}\le Q-1,\ \texttt{high}\ge2Q\ \Rightarrow\ \texttt{range}\ge2Q-(Q-1)+1=Q+2\qquad(\texttt{range}_0=4Q)$
  - công thức hiển thị (cbb) $m'=1:\quad[0{,}384;\,0{,}412)\subset[\tfrac14;\tfrac12)=J(\texttt{01})$
  - "**Bổ đề.** Khoảng con khác rỗng:"
  - công thức hiển thị $\texttt{high}-\texttt{low}+1=\lfloor\alpha\rfloor-\lfloor\beta\rfloor\ge\Bigl\lfloor\frac{\texttt{range}\,f_s}{N}\Bigr\rfloor\ge\Bigl\lfloor\frac{Q+2}{Q}\Bigr\rfloor=1$
  - "với $\alpha=\texttt{range}(G(s)+f_s)/N$, $\beta=\texttt{range}\,G(s)/N$; bước cuối cần $N\le Q$."
- **Ghi chú diễn giả:** Bổ đề 10.38: $\psi(\eta)=2^{m'}(\eta-\tfrac12)+\tfrac12$ là hợp của $m'$ phép khoảng giữa; $\psi^{-1}$ đưa khoảng hiện thời về thang của khoảng lúc $m=0$, và mọi điểm của nó có đúng các bit PHÁT-BIT phát ra. Trên cbb: $m'=1$ rồi nửa dưới; $\psi^{-1}(\mathcal I_1)\approx[0{,}38398;\,0{,}41198)$ nằm trong khoảng mã $[0{,}25;\,0{,}5)$ của `01`, đúng hàng "nửa dưới | `01`" của `s05-04`. Bất biến: lúc khởi tạo $\texttt{range}=2^R=4Q$; CHUẨN-HÓA lặp tới khi không trường hợp nào đúng, nên $\texttt{low}<2Q\le\texttt{high}$, và $\texttt{low}<Q$ hoặc $\texttt{high}\ge3Q$; trường hợp đầu cho $\texttt{range}\ge3Q-(Q-1)\ge Q+2$, trường hợp sau tương tự. Cũng bất biến này cho KẾT-THÚC-DÒNG điểm $\tfrac14$ hay $\tfrac12$ nằm trong khoảng. Bổ đề 10.39: khoảng con nằm trong khoảng cũ vì $\beta\ge0$ và $\lfloor\alpha\rfloor\le\texttt{range}$. Phản ví dụ khi bỏ $N\le Q$: $\texttt{range}=16\,386$, $N=20\,000$, $f_s=1$ cho khoảng rỗng. Nguồn: ghi chú Bổ đề 10.38, 10.39, Thuật toán 10.37 (Dừng).
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P2, P3): bất biến lúc dừng có nhãn "Bất biến:" thay câu dẫn cũ; "khoảng hiện thời" nói rõ khoảng nào; ví dụ cbb của Bổ đề 10.38 ở ghi chú diễn giả (trang 50 nếu đưa lên). Bổ đề 10.38 chỉ phát biểu (ghi chú chỉ có ý tưởng chứng minh ở thân bài). Sửa theo vòng rà 2 (mạch 5, P-7): "khoảng chuỗi" trong bổ đề bit chờ, bất biến kèm cách giữ, hai công thức hiển thị (lý do của $+2$; cbb với $J(\texttt{01})$ nối hàng `0`·`1` của `s05-04`), việc của sinh viên không còn lộ đáp án. Sửa theo vòng rà 3 (mạch 5, P-7): bước khởi tạo của bất biến, $\texttt{range}_0=4Q$, vào công thức hiển thị.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-08` — Ý tưởng chứng minh: bộ giải mã đồng bộ

- **Mạch / bước:** mạch 5; bước 8, kết quả chính thứ hai (Mệnh đề 10.40; NT6).
- **Mục đích:** ba bước: cùng phép tính, `code` trong khoảng con, làm tròn đơn điệu.
- **Việc của sinh viên:** chỉ bổ đề dùng ở bước 2.
- **Loại NT30:** không thuộc năm loại (ý tưởng chứng minh).
- **Nguồn:** ghi chú Mệnh đề 10.40 và ý tưởng chứng minh (Witten, Neal và Cleary 1987).
- **Mặt trang:**
  - "**Mệnh đề.** $f_s\ge1$, $N\le Q$: hai phía cùng `low`, `high` trước mỗi ký hiệu."
  1. "Cùng ký hiệu: cùng thu hẹp, cùng chuẩn hóa."
  2. "`code` thuộc khoảng con của ký hiệu đó: dòng bit thuộc mọi khoảng lồng nhau."
  3. "`count` đơn điệu theo `code`: chọn đúng $s$."
  - "cbb, ký hiệu 2:" công thức hiển thị $\texttt{code}=25\,600\in[24\,247;\,33\,421]\iff\texttt{count}=1\in[1;3)$
- **Ghi chú diễn giả:** hai phía dùng cùng mô hình. Quy nạp theo ký hiệu: cơ sở là cùng khởi tạo. Cùng phép tính: hai phía tính trên cùng số nguyên. `code` trong khoảng con: dòng bit là một điểm của khoảng cuối, mà khoảng cuối nằm trong mọi khoảng con trước nó; Bổ đề 10.38 (bit chờ) cho mọi phần nối thêm của dòng bit chỉ vào khoảng thực hiện thời; ở ký hiệu 2 của cbb, `code` $=25\,600$ nằm trong khoảng con $[24\,247;\,33\,421]$ của b. Làm tròn đơn điệu: công thức `count` làm tròn cùng chiều với THU-HẸP-NGUYÊN, nên `code` trong khoảng con của $s$ thì $G(s)\le\texttt{count}<G(s)+f_s$ (đẳng thức ở listing giải mã nguyên); ở đây $G(\mathrm b)=1\le1<3$. Ghi chú chỉ có ý tưởng chứng minh; chứng minh đầy đủ ở Witten, Neal và Cleary (1987). Nguồn: ghi chú Mệnh đề 10.40.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P7): dòng cbb gắn số cụ thể vào bước 2 và bước 3; ba bước, đúng mức của ghi chú. Sửa theo vòng rà 3 (mạch 5, P-5): bước 2 có lý do (dòng bit thuộc mọi khoảng lồng nhau), dòng cbb thành công thức hiển thị với $\iff$ nối bước 2 và bước 3.
- **Số đếm:** đo ở mục 10 (trần 50). **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-09` — Chi phí và phần thừa do làm tròn

- **Mạch / bước:** mạch 5; bước 8, chi phí và độ dài (Mệnh đề 10.41).
- **Mục đích:** đếm thời gian, bộ nhớ và cận độ dài có phần thừa do làm tròn; nói rõ phần thừa đó tăng theo $n$.
- **Việc của sinh viên:** đọc ba phần của cận trên cbb.
- **Loại NT30:** không thuộc năm loại (công thức có nhãn).
- **Nguồn:** ghi chú Mệnh đề 10.41 và chứng minh, đoạn sau; Nhận xét 10.42.
- **Mặt trang:**
  - "**Mô hình:** phép số nguyên $2R$ bit $O(1)$."
  - "Mã hóa $O(n+\lvert c(x)\rvert)$, bộ nhớ $O(k)$; giải mã $O(n\log k+\lvert c(x)\rvert)$."
  - công thức hiển thị $\lvert c(x)\rvert\le\underbrace{\tA{I(x)}}_{(1)}+\underbrace{\textstyle\sum_t\delta_{x_t}}_{(2)}+\underbrace{2}_{(3)}$
  - "(1) lượng tin · (2) làm tròn · (3) kết thúc · (4) số đơn vị khoảng con, mất ≤ 1." (`.formula-legend`)
  - công thức hiển thị $\delta_s=-\log_2\Bigl(1-\dfrac{1}{\underbrace{(Q+2)f_s/N}_{(4)}}\Bigr)$
  - công thức hiển thị (dòng thay số, cbb) $\underbrace{\log_2\tfrac{10}{7}+2\log_2\tfrac{10}{2}}_{p_s=f_s/N}+0{,}001+2\approx5{,}158+0{,}001+2\approx7{,}16\ \ge\ \lvert c(x)\rvert=6$
  - "**Trực quan.** Cộng dồn theo $n$:"
  - công thức hiển thị $N\ll Q:\ \delta_s\approx0;\qquad f_s=1,\ N=Q:\ \delta_s=\log_2\tfrac{Q+2}{2}\approx13$
  - công thức hiển thị (phần thừa lớn) $1\,000\times\mathrm a,\ f_{\mathrm a}=3,\ N=Q:\quad\underbrace{12\,415}_{\tA{I(x)}}+\underbrace{585}_{1000\,\delta_{\mathrm a}}+2=13\,002,\quad\delta_{\mathrm a}\approx\log_2\tfrac32$
- **Ghi chú diễn giả:** cbb: $I=\log_2\tfrac{10}{7}+2\log_25\approx5{,}158$, $\sum_t\delta_{x_t}\approx0{,}001$ vì $f_s(Q+2)\gg N$; cận $7{,}16$, dòng ra đo được 6 bit. Phần làm tròn tăng tuyến tính theo $n$, nên bản nguyên đổi phần thừa hằng số của bản số thực lấy phép tính cố định; phần này nhỏ khi $N\ll Q$. Ví dụ phần làm tròn lớn: $R=16$, $N=Q$, hai ký hiệu a, z với $f_{\mathrm a}=3$, $f_{\mathrm z}=Q-3$, thông điệp $1\,000$ chữ a: $I(x)\approx12\,415$, $\delta_{\mathrm a}\approx0{,}585$; cận $13\,002$, dòng ra $12\,501$ bit: khoảng con của a chỉ có khoảng $(Q+2)\cdot3/Q\approx3$ đơn vị, làm tròn có thể mất 1 trong 3, nên $\delta_{\mathrm a}\approx\log_2\tfrac32$; cận lỏng (thừa đo được 86 bit, cận cho 587 bit). Thời gian như nhau trên mọi trường hợp; độ dài tốt khi $N\ll Q$, xấu khi $f_s$ nhỏ và $N\approx Q$: với $f_s=1$, $N=Q$, $\delta_s\approx13$ bit mỗi ký hiệu. Bộ giải mã tìm ký hiệu bằng tìm nhị phân trên $G$, nên thêm $\log k$. Phần (a): mỗi ký hiệu hai phép nhân, hai phép chia, tích $\texttt{range}\cdot N$ vừa $2R$ bit; mỗi lượt CHUẨN-HÓA góp đúng một bit vào dòng ra, ngay hay trễ qua bit chờ; thời gian như nhau trên mọi đầu vào cùng $n$ và $\lvert c(x)\rvert$. Bộ nhớ $O(k)$ cho bảng $G$. Phần (b): `range` sau thu hẹp lớn hơn $r_{t-1}f_{x_t}/N-1$; cộng số lượt chuẩn hóa theo $t$; KẾT-THÚC-DÒNG phát $m+2$ bit. Trong thực hành (Nhận xét 10.42): mã khoảng (range coding) của LZMA và LZMA2 dùng `Range`, `Code` 32 bit không dấu, chuẩn hóa theo byte khi `Range` nhỏ hơn $2^{24}$, xác suất mỗi bit lưu bằng 11 bit; AV1 giữ khoảng trong `SymbolRange` 16 bit và cập nhật xác suất tích lũy sau mỗi ký hiệu khi `disable_cdf_update` bằng 0; hai phía phải làm tròn giống hệt nhau. Nguồn: ghi chú Mệnh đề 10.41 và đoạn sau, Nhận xét 10.42; LZMA spec; AV1 spec.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P7; toàn bài, Đ5): chú giải (1), (2) nêu $p_s=f_s/N$ và $\delta_s$; dòng thay số khai triển $I(x)$; bộ nhớ lên mặt trang; "Trực quan." nói phần thừa cộng dồn theo $n$; ví dụ $1\,000$ chữ a và LZMA, AV1 ở ghi chú diễn giả; việc của sinh viên đọc trên cbb, có trên mặt trang. Sửa theo vòng rà 2 (mạch 5, P-8; toàn bài, Đ4): $\delta_s$ viết theo số đơn vị $(Q+2)f_s/N$ của khoảng con, chú giải (2) "mất ≤ 1 đơn vị", dòng trường hợp xấu nhất của ghi chú (dòng ra đo được $12\,501$ bit ở ghi chú diễn giả), $2\log_2\tfrac{10}{2}$. Sửa theo vòng rà 3 (mạch 5, P-6): nhãn (4) cho số đơn vị của khoảng con; dòng $1\,000\times\mathrm a$ có nhãn dưới ngoặc và $\delta_{\mathrm a}\approx\log_2\tfrac32$, gọi là "phần thừa lớn", không gọi "xấu nhất"; "Trực quan." kèm công thức hai trường hợp $N\ll Q$ và $f_s=1,\ N=Q$; dòng cbb ghi $\lvert c(x)\rvert=6$.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

#### `lec10-s05-10` — Bài tập: bảng số đếm tích lũy

- **Mạch / bước:** mạch 5; bước 10, bài tập cuối mạch (Bài tập 10.7).
- **Mục đích:** luyện $G(s)$, $N\le Q$ và TÌM-SỐ-ĐẾM.
- **Việc của sinh viên:** lập bảng $G$ trước khi xem lời giải.
- **Loại NT30:** không thuộc năm loại (bài tập có lời giải); bảng.
- **Nguồn:** ghi chú Bài tập 10.7 và lời giải (NG tr. 107, 113–114).
- **Mặt trang:**
  - bảng `$s$ | A | B | C | D | E`: $f_s$ | 5 | 2 | 3 | 3 | 8
  - "**Câu hỏi:** $R=16$; lập $G$, kiểm $N\le Q$; từ khởi tạo, giải `code` $24\,576$, $40\,960$."
  - "**Lời giải:**" công thức hiển thị $G=(0,5,7,10,13),\quad N=21\le Q=16\,384$
  - "count $7$ cho C, $13$ cho E."
- **Ghi chú diễn giả:** $G$ cộng dồn các $f_s$ đứng trước (NG tr. 107). $N=21\le Q=16\,384$. `range` $=65\,536$ ở trạng thái khởi tạo. $\lfloor(24\,577\cdot21-1)/65\,536\rfloor=\lfloor516\,116/65\,536\rfloor=7$, và $7\le7<10$ cho C. $\lfloor(40\,961\cdot21-1)/65\,536\rfloor=\lfloor860\,180/65\,536\rfloor=13$, và $13\le13<21$ cho E. Nhầm lẫn dễ gặp: dùng $G(s)<\texttt{count}$ thay cho $\le$. Nguồn: ghi chú Bài tập 10.7.
- **Quyết định:** sửa theo vòng rà 1 (mạch 5, P8): bảng chỉ in $f_s$, hàng $G$ vào dòng lời giải.
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-06`. **Mục tiêu:** 6.

### Mạch 6 — Tổng kết (`#/6`, 8 trang, 11 phút)

Khung NT15, NT-DSFA-10 và P4, theo tiền lệ Bài 05 (cột "Vì sao đúng", trang tính đúng và chi phí) và Bài 13 v6b (bảng bài tập về nhà gộp vào trang tài liệu): vấn đề trung tâm nhắc lại câu hỏi rồi trả lời có điều kiện, có hình phần thừa trên hai ví dụ; bảng tổng kết `Kết quả | Giả thiết không được bỏ | Công thức | Bỏ giả thiết thì` cho bốn tính chất của hai bài toán; bản đồ bốn thuật toán (ý tưởng, giới hạn mà cải tiến bỏ đi) cùng bảng tình huống chọn bộ mã; bảng P4 `Thuật toán | Đầu vào | Bảo đảm | Chi phí | Vì sao đúng` kèm dòng "Mô hình:"; bài tập tổng hợp 10.19 lấy từ `exercises.md`, lời giải hiện theo hàng cùng hình khoảng (NT-DSFA-16 c); dòng bit của nó là dòng mà Bài tập 10.13 ở mạch 7 giải mã lại, cùng mô hình với cbb của mạch 5 (móc nối có chủ ý, vòng rà 2); câu hỏi tự kiểm tra là bốn câu ôn cuối chương; tài liệu tham khảo cùng bảng `Mạch | Về nhà | Cuối mạch | Bài tập trên lớp`. Không khái niệm mới. Ví dụ tính tay của mạch: caba với $p=(0{,}1;\,0{,}2;\,0{,}7)$ ở bài tập tổng hợp; tệp A–E và bảy chữ A chỉ ở hình `s06-01`. Mạch có 8 trang (thêm `s06-03` theo vòng rà 1, bù bằng trang cài đặt cũ của mạch 5 đã gộp); tổng phần giảng 72, đúng trần: mọi trang thêm sau này phải gộp một trang khác.

#### `lec10-s06-00` — Tổng kết (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 6, `id="mach-6"`, `#/6`.
- **Mặt trang:** "6." · "Tổng kết" · keys "phần thừa so với lượng tin · giả thiết của từng kết quả · cách chọn bộ mã · tính đúng và chi phí · bài tập tổng hợp" (NT-DSFA-17: không dòng dẫn).
- **Ghi chú diễn giả:** ý cốt lõi: bốn bộ mã đặt cạnh nhau theo bài toán, giả thiết, bảo đảm và chi phí, để chọn được bộ mã cho một tình huống mới. Kế thừa bốn thuật toán của mạch 2–5 cùng bảo đảm và chi phí của chúng. Trao cho Bài 11: cách mô hình hóa khác, bằng từ điển các chuỗi đã gặp. Nguồn: ghi chú Tóm tắt chương.
- **Quyết định:** thêm; keys đổi theo vòng rà 1 (mạch 6, Đ1, Đ3). **Số đếm:** không tính. **note-topic-id:** `lec-10-topic-09`. Vòng rà 3 (NT-DSFA-17, người dùng 2026-12-23): bỏ dòng dẫn, ý cốt lõi sang ghi chú diễn giả; keys là kiến thức sinh viên nắm được sau mạch, thuật ngữ của ghi chú, không số hay đối tượng của ví dụ.

#### `lec10-s06-01` — Vấn đề trung tâm

- **Mạch / bước:** mạch 6; nhắc lại câu hỏi trung tâm rồi trả lời có điều kiện (NT15), đứng trước các bảng.
- **Mục đích:** trả lời câu hỏi của `s01-05`: mức sàn là $I(x)$ khi mô hình khớp tệp; Huffman thừa dưới $n$ bit, mã số học với số thực thừa dưới 2 bit. Hình cho thấy vì sao cần bài toán thứ hai: trên tệp A–E hai cách thừa ngang nhau, trên bảy chữ A mã ký hiệu vượt vạch 2 bit còn mã số học nằm dưới.
- **Việc của sinh viên:** đọc bốn thanh; nói ô nào có thanh vượt vạch "cận 2 bit" và vì sao.
- **Loại NT30:** so sánh: hình H18 (hai ô, thanh phần thừa).
- **Nguồn:** ghi chú Tóm tắt chương (dòng cuối), Ví dụ 10.5, 10.17, Định lý 10.12, 10.18, Hệ quả 10.19, Định lý 10.34.
- **Mặt trang:**
  - "**Câu hỏi:** ít nhất bao nhiêu bit?" (một hộp)
  - "Mức sàn: $\tA{I(x)}$, khi mô hình khớp tệp."
  - "Trên hình: Huffman thừa dưới $n$ bit; mã số học (số thực) dưới 2 bit." (khẳng định của hình, NT30)
- **Hình:** `so-bit-tong-ket-slide.svg` (H18, bản 3, vòng rà 2): hai ô chung trục "bit thừa" từ 0 tới 4; ô trái "A–E, n = 39": thanh "Huffman" 1,75 và thanh "mã số học" 1,75; ô phải "bảy A, EOS: n = 8": thanh "Huffman" 3,61 và thanh "mã số học" 1,61 (viền đậm); vạch nét đứt ngang qua hai ô ở mức 2, nhãn "cận 2 bit"; vạch 0 là trục, nhãn trục "I(x)". Bảy phần tử có nhãn (4 thanh, 2 tên ô, 1 vạch), mọi nhãn ≤ 5 âm tiết, số trên thanh không tính. Bỏ thanh Shannon và Shannon–Fano (công cụ của mạch 2), nên trục co từ 17 xuống 4. Phần tô: thanh "mã số học" của ô phải và vạch 2 bit.
- **Ghi chú diễn giả:** điều kiện của từng câu trả lời. Mã từng ký hiệu: cận dưới $I(x)$ cần mã tiền tố và $p_s=f_s/n$ (Định lý 10.12); Huffman tối ưu trong các mã tiền tố và thừa dưới $n$ bit (Định lý 10.18, Hệ quả 10.19). Trên A–E: 87 so với $85{,}25$, thừa $1{,}75$ bit; mã Shannon 102, Shannon–Fano 89. Mô hình của ô phải là $p_{\mathrm A}=0{,}9$, không khớp tệp ($7/8$); thanh mã số học vẫn đúng vì cận của nó đúng với mọi mô hình. Mã cả thông điệp: cận trên $I(x)+2$ đúng cho mọi thông điệp khi mọi $p_s>0$ (Định lý 10.34(c)); với thanh ghi $R$ bit thêm phần làm tròn (Mệnh đề 10.41). Trên bảy chữ A và `EOS`, $I(x)\approx4{,}386$: mã ký hiệu 8 bit, thừa $3{,}61$; mã số học 6 bit, thừa $1{,}61$. Trên A–E, mã số học biết $n$ cũng cần $\lceil85{,}25\rceil+1=87$ bit (Định lý 10.34(c)), nên lợi ích chỉ lộ ra ở nguồn lệch: mã ký hiệu thừa khoảng $0{,}85$ bit cho mỗi chữ A, mã số học vẫn dưới vạch 2. Bản số nguyên thêm phần làm tròn $\sum_t\delta_{x_t}$ (Mệnh đề 10.41), nhỏ khi $N\ll Q$. Mã số học tách mô hình khỏi bộ mã: với mô hình thích nghi chỉ cần thay $p$, $F$ bằng phân phối ở vị trí $t$ (LZMA, AV1). $I(x)$ tính theo mô hình hai phía cùng dùng; mô hình tốt hơn giảm chính $I(x)$: ab lặp 500 lần có $1\,000$ bit dưới mô hình bậc 0, khoảng $15{,}5$ bit dưới mô hình bậc 1. Nguồn: ghi chú Tóm tắt chương, Ví dụ 10.5, 10.17, §5 đoạn cuối.
- **Quyết định:** sửa theo vòng rà 1 (mạch 6, Đ1; toàn bài, Đ10): thêm hộp câu hỏi, câu trả lời viết theo phần thừa của hai bài toán, H18 vẽ lại thành hai ô phần thừa (thang 0–320 cũ làm khoảng 1,75 bit không đọc được). Sửa theo vòng rà 2 (mạch 6, P1; toàn bài, Đ4): dòng "Mức sàn:", khẳng định ghi "với số thực", H18 bản 3 bốn thanh trên trục 0–4 với vạch "cận 2 bit". Sửa theo vòng rà 3 (mạch 6, Đ3): tên ô phải H18 "bảy A, EOS: n = 8" để $n=8$ tự giải thích; câu về mô hình $0{,}9$ so với tệp $7/8$ ở ghi chú diễn giả. Chữ "lượng tin" không thêm (trang 30/30).
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** 1.

#### `lec10-s06-02` — Bảng tổng kết

- **Mạch / bước:** mạch 6; bảng tổng kết NT15 cho tính chất của hai bài toán: mỗi kết quả một hàng, giữ lượng từ và loại bảo đảm, cột "Ví dụ" cho một ví dụ có số, thường là ví dụ sai khi bỏ giả thiết.
- **Mục đích:** đặt bốn tính chất của hai bài toán cạnh giả thiết mà bỏ đi thì kết quả sai; bảo đảm của bốn thuật toán ở `s06-04`.
- **Việc của sinh viên:** với mỗi hàng, đọc cột "Bỏ giả thiết thì" và chỉ giả thiết mà ví dụ bỏ đi.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Tóm tắt chương; Mệnh đề 10.2, 10.31, Định lý 10.11, 10.12, 10.34(b); Tình huống 10.2; đoạn sau Định lý 10.12 (mã `0`, `01`, `10`, `11`).
- **Mặt trang:**
  - bảng `Kết quả | Giả thiết không được bỏ | Công thức | Bỏ giả thiết thì`:
    - không nén mọi chuỗi | đơn ánh | $2^n>2^n-1$ | 8 chuỗi 3 bit, 7 chuỗi ngắn hơn: hai chuỗi chung mã
    - Kraft | giải mã duy nhất (McMillan) | $K=\sum_s2^{-\tB{\ell_s}}\le1$ | `0`, `1`, `01`: $K=1{,}25$
    - cận dưới entropy | giải mã duy nhất; $p_s=f_s/n$ | $\sum_sf_s\tB{\ell_s}\ge\tA{I(x)}$ | caba, mô hình $(0{,}1;\,0{,}2;\,0{,}7)$: Huffman 7 bit $<9{,}48$
    - khoảng chuỗi rời nhau | `EOS` hoặc biết $n$ | rộng $p(x)$; rời nhau | không `EOS`: A, AA: $[0;0{,}81)\subset[0;0{,}9)$
- **Ghi chú diễn giả:** hàng 1: $2^n$ chuỗi $n$ bit, chỉ $2^n-1$ chuỗi ngắn hơn; với $n=3$, tám chuỗi vào bảy chuỗi ngắn hơn thì hai chuỗi chung một mã (hình H2). Định lý 10.11 chứng minh cho mã tiền tố; bất đẳng thức McMillan mở rộng (a) và cận dưới cho mọi mã giải mã duy nhất (Nhận xét 10.44), nên giả thiết không được bỏ là "giải mã duy nhất". Hàng 2: `0`, `1`, `01` có $K=1{,}25>1$ và `01` đọc được hai cách. Hàng 3, ví dụ trên trang bỏ giả thiết $p_s=f_s/n$: cận theo mô hình có thể sai trên một thông điệp: với $p=(0{,}1;\,0{,}2;\,0{,}7)$, mã Huffman c `0`, a `10`, b `11` mã caba bằng 7 bit, ít hơn $I(\mathrm{caba})\approx9{,}48$, vì tần suất trong caba khác mô hình; mã số học thì không xuống dưới $I(x)$ trên bất kỳ thông điệp nào (Định lý 10.34(c)). Bỏ giả thiết giải mã duy nhất: mã `0`, `01`, `10`, `11` với $P=(\tfrac12,\tfrac14,\tfrac18,\tfrac18)$ có $\bar\ell=1{,}5<H=1{,}75$. HPACK (mạch 1) không vi phạm giả thiết nào nên rời bảng. Hàng 4: không `EOS` và không biết $n$ thì khoảng của AA nằm trong khoảng của A, dòng bit của AA cũng đọc được thành A (Định lý 10.34(b)). Nguồn: ghi chú §1.2, §2.1, §4.1, §4.3, Tình huống 10.2.
- **Quyết định:** sửa theo vòng rà 1 (mạch 6, Đ2; toàn bài, lỗi nhỏ): bảng chỉ giữ tính chất của hai bài toán (Mệnh đề 10.2 và Kraft vào bảng, giả thiết $p_s=f_s/n$ và "`EOS` hoặc biết $n$" sửa đúng Định lý 10.12, 10.34(b)); ba hàng thuật toán sang `s06-04`; cột "Ví dụ" thay việc "nêu phản ví dụ" không có điểm tựa. Sửa theo vòng rà 2 (mạch 6, P2; toàn bài, Đ6): cột "Bỏ giả thiết thì"; giả thiết của Kraft và cận dưới là "giải mã duy nhất" (McMillan, Nhận xét 10.44); hàng 1 dùng tám chuỗi 3 bit thay HPACK; hàng 3 dùng caba với mã Huffman, ví dụ `0`, `01`, `10`, `11` xuống ghi chú diễn giả. Sửa theo vòng rà 3 (mạch 6, Đ5): hàng Kraft ghi McMillan; từ mã Huffman của caba kiểm được ở hàng HUFFMAN của bài tập tổng hợp.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** 2, 5.

#### `lec10-s06-03` — Tổng kết: bốn thuật toán và cách chọn

- **Mạch / bước:** mạch 6; bản đồ hai bài toán, mỗi bài toán một thuật toán chính và một cải tiến; bảng tình huống chọn bộ mã (đầu ra của mạch 6 trong bảng mạch).
- **Mục đích:** kể lại ý tưởng của bốn thuật toán và giới hạn mà mỗi cải tiến bỏ đi; chọn bộ mã theo cách đọc dữ liệu và độ lệch của nguồn.
- **Việc của sinh viên:** với mỗi tình huống, chỉ hộp hay mũi tên trên hình dẫn tới lựa chọn.
- **Loại NT30:** cấu trúc: hình H23; so sánh: bảng.
- **Nguồn:** ghi chú Tóm tắt chương; đoạn cuối §2, §3, §4 (giới hạn mở mạch sau); Tình huống 10.1; Nhận xét 10.29; RFC 1951 §3.2.
- **Mặt trang:**
  - "Trên hình: trái mã tiền tố, phải cả thông điệp; mũi tên bỏ một giới hạn." (khẳng định của hình, NT30)
  - bảng `Tình huống | Chọn | Trên hình`:
    - tệp có sẵn, đọc được hai lượt, nguồn ít lệch | HUFFMAN | hộp đầu trái
    - dòng một lượt, không gửi bảng | MÃ-HÓA-THÍCH-NGHI | mũi tên trái
    - nguồn lệch, dưới 1 bit mỗi ký hiệu | MÃ-HÓA-NGUYÊN, $N\le2^{R-2}$ | mũi tên ngang, phải
- **Hình:** `bon-thuat-toan-slide.svg` (H23, sửa theo vòng rà 2): hai cột, cột trái mã tiền tố, cột phải cả thông điệp (đầu cột không ghi chữ, dòng khẳng định nói thay); mỗi cột hai hộp xếp dọc, mỗi hộp tên thủ tục, một nhãn ý tưởng và một hình nhỏ không nhãn gợi lại hình đã thấy: "HUFFMAN" "ghép hai nút nhẹ" (hai lá E5, D6 nhập thành nút 11, theo H6), "MÃ-HÓA-THÍCH-NGHI" "đổi cuối khối, tăng" (hàng trên bốn ô trọng số "2 2 2 2", A ở #1 viền đậm, mũi tên đổi #1 với #4; hàng dưới "2 2 2 3", A ở #4; số không tính nhãn; theo H10); "MÃ-HÓA-SỐ-HỌC" "thu hẹp, lấy giữa" (ba thanh lồng nhau, theo H14), "MÃ-HÓA-NGUYÊN" "chốt bit, nhân đôi" (một thanh có vạch ½ và mũi tên phóng to, cạnh đó một thanh nét đứt trùm vạch ½ nằm trong [¼; ¾), không nhãn, theo trục "giữa" của H17); mũi tên xuống trong mỗi cột nhãn "bỏ lượt thứ hai", "bỏ số thực dài"; mũi tên ngang từ cả cột trái sang cột phải nhãn "từ mã ≥ 1 bit". Bảy phần tử có nhãn (4 hộp, 3 mũi tên), mọi nhãn ≤ 5 âm tiết (tên thủ tục là tên riêng của listing). Phần tô: ba mũi tên viền đậm.
- **Ghi chú diễn giả:** đọc hình theo cột. HUFFMAN ghép dần hai nút nhẹ nhất từ lá lên gốc; giới hạn: cần số đếm trước, đọc dữ liệu hai lần và gửi đầu mục (đoạn cuối §2). MÃ-HÓA-THÍCH-NGHI giữ cây Huffman của số đếm hiện thời: trước khi tăng một nút, đổi nó với nút cuối khối; hai phía cập nhật giống nhau nên không gửi bảng. Mọi mã ký hiệu cho mỗi ký hiệu ít nhất 1 bit (đoạn cuối §3), nên mở bài toán thứ hai. MÃ-HÓA-SỐ-HỌC thu hẹp khoảng theo từng ký hiệu rồi phát trung điểm với đủ bit; giới hạn: $a$, $w$ cần số bit tăng theo $I(x)$ (đoạn cuối §4). MÃ-HÓA-NGUYÊN giữ hai thanh ghi $R$ bit, phát bit đầu đã chốt, nhân đôi khoảng và hoãn bit chờ. Hàng 2 của bảng: mã số học một lượt với số đếm thích nghi là cách của LZMA và AV1, nên bảng không loại mã số học. Bảng tình huống: DEFLATE dùng Huffman tĩnh trên khối có sẵn (RFC 1951 §3.2); `compact(1)` dùng Huffman thích nghi (Nhận xét 10.29); điểm ảnh trắng xác suất $0{,}9$ cần dưới 1 bit mỗi điểm ($H\approx0{,}469$; Tình huống 10.1: $100\,001$ bit so với 24 bit). Nguồn: ghi chú Tóm tắt chương, Tình huống 10.1, Nhận xét 10.29.
- **Quyết định:** thêm theo vòng rà 1 (mạch 6, Đ3, Đ6; toàn bài, Đ10, vấn đề 2): ý tưởng của bốn thuật toán và đầu ra "chọn bộ mã" lên mặt trang bằng hình và bảng; trang bù là trang cài đặt cũ của mạch 5, đã gộp vào `s05-03`, `s05-05`, `s05-09`. Sửa theo vòng rà 2 (mạch 6, P3; toàn bài, Đ3, lỗi nhỏ H23): nhãn ý tưởng đủ để kể lại, hình nhỏ không nhãn trong mỗi hộp, cột "Trên hình", hàng 2 thêm mã số học thích nghi, mũi tên ngang từ cả cột trái. Sửa theo vòng rà 3 (mạch 6, Đ4): hình nhỏ hộp thích nghi ghi trọng số trước và sau phép đổi, hộp nguyên thêm thanh khoảng giữa; hàng 1 thêm "nguồn ít lệch"; mã số học thích nghi rời bảng (không có trên H23), chỉ ở ghi chú diễn giả.
- **Số đếm:** đo ở mục 10 (trần 60, tiêu đề "Tổng kết…"). **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** 3, 4, 5, 6.

#### `lec10-s06-04` — Tổng kết: tính đúng và chi phí

- **Mạch / bước:** mạch 6; bảng P4 `Thuật toán | Đầu vào | Bảo đảm | Chi phí` cùng mô hình chi phí, thêm cột "Vì sao đúng" ghi bất biến hay bước chính của chứng minh (tiền lệ Bài 05, cổng T2); trang tính đúng và chi phí của mạch.
- **Mục đích:** mỗi hàng kể trọn một thuật toán: nhận gì, bảo đảm gì, tốn bao nhiêu, vì sao đúng.
- **Việc của sinh viên:** đọc mỗi hàng thành một câu; chỉ ô nào là cận đúng cho mọi thông điệp.
- **Loại NT30:** so sánh: bảng.
- **Nguồn:** ghi chú Tóm tắt chương; Định lý 10.18, 10.25, 10.34; Mệnh đề 10.20, 10.28, 10.40, 10.41; Bổ đề 10.16, 10.17, 10.38, 10.39.
- **Mặt trang:**
  - "**Mô hình:** phép trên nút, số $2R$ bit: $O(1)$."
  - bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí | Vì sao đúng`:
    - HUFFMAN | $f_s$, hai lượt | tối ưu; $<\tA{I(x)}+n$ | $O(k\log k)$ luôn; $2k-1$ nút | co hai lá nhẹ
    - MÃ-HÓA-THÍCH-NGHI | một lượt; gốc $\le W_{\max}$ | cây Huffman | $O(k')$ mỗi ký hiệu | không giảm, anh em
    - MÃ-HÓA-SỐ-HỌC | `EOS` hoặc $n$ | $\lambda<\tA{I(x)}+2$ | $n$ lần THU-HẸP | khoảng mã nằm trong
    - MÃ-HÓA-NGUYÊN | $N\le Q=2^{R-2}$ | $\lambda\le\tA{I(x)}+\sum_t\delta_{x_t}+2$ | $O(n+\lvert c(x)\rvert)$; bộ nhớ $O(k)$ | khoảng giữa: hoãn bit
- **Ghi chú diễn giả:** đọc từng hàng. HUFFMAN nhận số đếm, đọc dữ liệu hai lần, cho mã tiền tố tối ưu; đúng vì có cây tối ưu nhận hai lá nhẹ nhất làm anh em sâu nhất (Bổ đề 10.16), co hai lá đó còn bài toán $k-1$ ký hiệu với chi phí bớt đúng $f_{s_1}+f_{s_2}$ (Bổ đề 10.17); $O(k\log k)$ trong mọi trường hợp vì luôn đủ $k-1$ lượt, bộ nhớ $2k-1$ nút, thêm $O(n)$ cho lượt đếm. MÃ-HÓA-THÍCH-NGHI giữ cây Huffman của số đếm hiện thời sau mỗi ký hiệu; đúng vì phép tăng–đổi giữ danh sách trọng số không giảm và các cặp anh em (Định lý 10.25), và hai phía cập nhật giống nhau (Mệnh đề 10.27); $O(k')$ mỗi ký hiệu trong trường hợp xấu nhất, phép dựng lại khấu hao $O(k'\log k'/W_{\max})$. MÃ-HÓA-SỐ-HỌC cần `EOS` hay độ dài biết trước; đúng vì khoảng mã của chuỗi phát ra nằm trong khoảng chuỗi (Định lý 10.34(a)); $n$ lần THU-HẸP trên số dài tới $\lambda$ bit, nên $a$, $w$ dài dần. MÃ-HÓA-NGUYÊN cần mọi $f_s\ge1$ và $N\le Q$; đúng vì bit chờ mang giá trị ngược bit được chốt sau nó (Bổ đề 10.38), khoảng con khác rỗng (Bổ đề 10.39) và hai phía đồng bộ (Mệnh đề 10.40); $O(n+\lvert c(x)\rvert)$, bộ nhớ $O(k)$, giải mã thêm $O(\log k)$ mỗi ký hiệu; phần làm tròn $\sum_t\delta_{x_t}$ tăng theo $n$, nhỏ khi $N\ll Q$ (1 000 chữ a: cận $13\,002$ bit, $I(x)\approx12\,415$). $\delta$ là phần làm tròn của mỗi ký hiệu; $k'$ số lá, $N$ tổng số đếm, $R$ số bit thanh ghi, $\lambda$ số bit phát ra. Trung bình: Huffman $\bar\ell<H+1$ (Hệ quả 10.19), mã số học dưới $nH+2$ (Hệ quả 10.35). Hai bộ mã cải tiến cần hai phía cập nhật giống nhau (Mệnh đề 10.27) và làm tròn giống hệt nhau (Mệnh đề 10.40, Nhận xét 10.42). Mọi bảo đảm độ dài là cận đúng với mọi thông điệp; 87 bit và 6 bit là giá trị của hai ví dụ. Nguồn: ghi chú Tóm tắt chương, Mệnh đề 10.20, 10.28, 10.41.
- **Quyết định:** sửa theo vòng rà 1 (mạch 6, Đ3): cột "Vì sao đúng" ghi bất biến hay bước chính thay tên công cụ; giả thiết của mỗi thuật toán vào cột "Đầu vào"; ô chi phí của MÃ-HÓA-SỐ-HỌC là số lần THU-HẸP; bộ nhớ, trường hợp xấu nhất và cận $13\,002$ ở ghi chú diễn giả vì bảng sát trần 60. Sửa theo vòng rà 2 (mạch 6, P4): ô chi phí ghi loại trường hợp và bộ nhớ, đầu vào của bộ mã thích nghi có $W_{\max}$, bảo đảm của bộ mã nguyên là cận Mệnh đề 10.41(b), ký hiệu $\delta$ ghi ở dòng "Mô hình:" (trần 60). Sửa theo vòng rà 3 (mạch 6, Đ2): ô chi phí thích nghi ghi "mỗi ký hiệu" (Mệnh đề 10.28(a)); HUFFMAN thêm $<I(x)+n$ (Hệ quả 10.19, đỡ khẳng định của trang vấn đề trung tâm); dòng "Mô hình:" phủ cả phép trên số $2R$ bit (Mệnh đề 10.41); "khoảng giữa: hoãn bit" thay "bit chờ phát ngược". Ký hiệu $\delta$, "hai phía cùng cập nhật, làm tròn như nhau" và trung bình ở ghi chú diễn giả (trần 60).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** 3, 4, 5, 6.

#### `lec10-s06-05` — Bài tập: mã caba bằng số thực và số nguyên

- **Mạch / bước:** mạch 6; bài tập tổng hợp NT15, lấy từ `exercises.md` (Bài tập 10.19, mục Thực hành; CMU-A1 bài 3, tr. 1); dòng bit của nó là dòng Bài tập 10.13 ở mạch 7 giải mã lại (móc nối có chủ ý); câu hỏi của mạch (NT33); lời giải hiện theo hàng (NT-DSFA-16 c).
- **Mục đích:** nối mạch 4 và mạch 5 trên một thông điệp: CHỌN-ĐIỂM, chuỗi ngắn nhất và bộ mã nguyên cho cùng độ dài 11 bit, và hình khoảng cho thấy vì sao 10 bit không đủ.
- **Việc của sinh viên:** từ $\tA{I(\mathrm{caba})}\approx9{,}48$ trên hộp câu hỏi, dự đoán số bit trước khi bấm.
- **Loại NT30:** so sánh: bảng; quan hệ không gian: hình H24.
- **Nguồn:** `exercises.md` Bài tập 10.19 và lời giải; Định lý 10.34(c), Mệnh đề 10.41(b).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 10.19):** $(p_{\mathrm a},p_{\mathrm b},p_{\mathrm c})=(0{,}1;\,0{,}2;\,0{,}7)$, $\tA{I(\mathrm{caba})}\approx9{,}48$; mã caba, đoán số bit." (một hộp)
  - bảng `Cách | Dòng bit | Độ dài`:
    - CHỌN-ĐIỂM | `01001110110` | 11
    - ngắn nhất | `01001110101` | 11
    - MÃ-HÓA-NGUYÊN, $R=16$ | `01001110101` | 11
    - HUFFMAN | `0101110` | $7<\tA{9{,}48}$
  - "**Lời giải:** hình: 10 bit không đủ." (khẳng định của hình, NT30)
  - công thức hiển thị $\lambda=\lceil\tA{I(x)}\rceil+1=\lceil\tA{9{,}48}\rceil+1=11<\tA{9{,}48}+2$
- **Hình:** `khoang-caba-slide.svg` (H24, sửa theo vòng rà 2, hiện cùng dòng "Lời giải:"): trên, chuỗi phóng to như H14: bốn thanh xếp dọc, mỗi thanh chia ô a | b | c tại 0,1 và 0,3 của chính thanh đó, ô được chọn nền `term-c` nhạt với chữ c, a, b, a (tên ô, không tính nhãn), đường gióng nét đứt từ hai đầu ô xuống thanh kế; khoảng thực của bốn ô: c $[0{,}3;1)$, ca $[0{,}3;\,0{,}37)$, cab $[0{,}307;\,0{,}321)$, caba $[0{,}307;\,0{,}3084)$; dưới, trục phóng to 0,306–0,309 với khoảng caba, hai khoảng mã 10 bit nét đứt $[0{,}30664;\,0{,}30762)$ nhãn "lấn trái", $[0{,}30762;\,0{,}30859)$ nhãn "lấn phải", hai khoảng mã 11 bit viền đậm $[0{,}30713;\,0{,}30762)$ nhãn "cũng 11 bit", $[0{,}30762;\,0{,}30811)$ nhãn "CHỌN-ĐIỂM", mốc trung điểm 0,3077. Sáu phần tử có nhãn, mọi nhãn ≤ 5 âm tiết.
- **Fragment** (Tổng kết, NT-DSFA-16 c; 5 lượt): lượt 1 hình H24 cùng dòng "Lời giải:" và công thức $\lambda$ (bằng chứng hiện trước các hàng); lượt 2–4 ba hàng của ba cách mã số học; lượt 5 hàng HUFFMAN. Hộp câu hỏi và đầu bảng đứng sẵn.
- **Ghi chú diễn giả:** khoảng chuỗi của caba là $[0{,}307;\,0{,}3084)$, $w=0{,}7\cdot0{,}1\cdot0{,}2\cdot0{,}1=0{,}0014$, $I(\mathrm{caba})\approx9{,}48$ bit. Theo Định lý 10.34(c), chuỗi có khoảng mã trong khoảng chuỗi dài ít nhất $9{,}48$, tức ít nhất 10 bit; bội của $2^{-10}$ gần nhất là $315/1024\approx0{,}30762$, nên một khoảng 10 bit lấn trái qua $0{,}307$, khoảng kế lấn phải qua $0{,}3084$: 10 bit không đủ. Hai khoảng 11 bit cùng nằm trọn; CHỌN-ĐIỂM lấy trung điểm nên ra `01001110110`, chuỗi ngắn nhất của bài ra `01001110101`. Bộ mã nguyên với a 1, b 2, c 7, $N=10$ cho cùng xác suất và dòng `01001110101`; cận của nó là $I+\sum_t\delta_{x_t}+2\approx11{,}48+0{,}002$ (Mệnh đề 10.41(b)), gần $I+2$ vì $\sum_t\delta_{x_t}$ rất nhỏ khi $f_s(Q+2)\gg N$. Ba cách cùng 11 bit, nằm giữa $9{,}48$ và $11{,}48$. Bài gốc chạy `giai_ma_n`, `ma_hoa_so_hoc`, `chuoi_ngan_nhat`, `ma_hoa_nguyen`, `giai_ma_nguyen`, `can_menh_de_10_41` của gói. Hàng HUFFMAN: mã của bảng tổng kết, c `0`, a `10`, b `11`, cho caba 7 bit, dưới $I(\mathrm{caba})$: mức sàn $I(x)$ chỉ là sàn khi mô hình khớp tệp; caba hiếm theo mô hình nên $I$ lớn, còn mọi dòng của mã số học dài ít nhất $I(x)$ với mọi mô hình (Định lý 10.34(c)). Với mô hình khớp caba, $p=(0{,}5;\,0{,}25;\,0{,}25)$ cho $I=6$ bit và Huffman cũng 6 bit. Vết của bộ mã nguyên: KẾT-THÚC-DÒNG gặp `low` $=11\,584<Q$ nên phát `01`. Nhầm lẫn dễ gặp: lấy $\lceil I\rceil=10$ làm độ dài. Mô hình này là mô hình của cbb ở mạch 5 (a 1, b 2, c 7); Bài tập 10.13 ở mạch 7 giải mã lại chính dòng `01001110110`, nên hai bài khép một vòng mã hóa rồi giải mã. Nguồn: `exercises.md` Bài tập 10.19; ghi chú Định lý 10.34, Mệnh đề 10.41.
- **Quyết định:** sửa theo vòng rà 1 (mạch 6, Đ4): thêm hình khoảng caba, bỏ cột "Cận" (hàng nguyên ghi sai cận), $I(\mathrm{caba})$ lên dòng lời giải; trang có hình nên trần 30. Sửa theo vòng rà 2 (mạch 6, P5, chọn cách (a)): $I(\mathrm{caba})$ lên hộp câu hỏi để sinh viên đoán, "mô hình của cbb" ở ghi chú diễn giả (trần 30), lời giải $\lambda=\lceil9{,}48\rceil+1$ ở công thức hiển thị, phần trên H24 thành chuỗi phóng to như H14, nhãn "ngắn nhất" thành "cũng 11 bit". Dòng "Nhận xét." về chuỗi của bộ mã nguyên không thêm: lời giải 10.19 trong `exercises.md` không nêu lý do. Sửa theo vòng rà 3 (mạch 6, Đ1): hàng HUFFMAN `0101110`, $7<9{,}48$, nối hàng 3 của bảng tổng kết (hộp câu hỏi bỏ "ba cách"); hình và lời giải hiện ở lượt 1, trước các hàng; công thức $\lambda=\lceil I(x)\rceil+1$ nối trang "Phát trung điểm với đủ bit", thêm $<9{,}48+2$. Chồng lớp bốn lớp cho H24 và nhãn "nguyên: điểm ¼" ghi vào mục 21 (đề xuất cho tác giả); nhãn chữ dưới ngoặc của $\lambda$ không làm (tiếng Việt trong `\text{}`, NT26).
- **Số đếm:** đo ở mục 10 (trần 30, có hình và "Lời giải:"; khi mọi fragment đã hiện). **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** 5, 6.

#### `lec10-s06-06` — Câu hỏi tự kiểm tra

- **Mạch / bước:** mạch 6; câu hỏi tự kiểm tra NT15, bốn câu ôn cuối chương của ghi chú, lời giải ở ghi chú diễn giả.
- **Mục đích:** ôn bốn kết quả bằng câu ngắn có số.
- **Việc của sinh viên:** trả lời và nêu kết quả đã dùng.
- **Loại NT30:** chữ (danh sách câu hỏi).
- **Nguồn:** ghi chú Câu hỏi ôn cuối chương 1–4 và lời giải.
- **Mặt trang:**
  - "**Câu hỏi:** trả lời và nêu kết quả đã dùng."
  - danh sách đánh số:
    1. "$p=(0{,}5;\,0{,}25;\,0{,}25)$: $H(P)$, mã Huffman, $\bar\ell$."
    2. "$(p_{\mathrm a},p_{\mathrm b})=(0{,}95;\,0{,}05)$, 20 chữ a: Huffman so với $\tA{I(x)}$."
    3. "Vì sao bộ mã số học nguyên cần $N\le Q$, $Q=2^{R-2}$."
    4. "Vì sao Huffman thích nghi cần $W_{\max}$."
- **Ghi chú diễn giả:** câu 1 dùng ba ký hiệu a, b, c: $H=1{,}5$ bit; a `0`, b `10`, c `11`, $\bar\ell=1{,}5=H$ vì mọi xác suất là lũy thừa của $\tfrac12$ (Định lý 10.12, dấu bằng). Câu 2: Huffman 1 bit mỗi ký hiệu, 20 bit; $I(x)\approx20\cdot0{,}074=1{,}48$ bit, giới hạn một bit mỗi ký hiệu của mạch 4. Câu 3: sau chuẩn hóa $\texttt{range}\ge Q+2$; khi $N\le Q$, mỗi $f_s\ge1$ nhận ít nhất một đơn vị (Bổ đề 10.39). Câu 4: trọng số chỉ tăng; phép co khi gốc chạm $W_{\max}=32\,768$ giữ mọi trọng số vừa biến nguyên và từ mã dài tới 21 bit (§3.3, Nhận xét 10.43). Nguồn: ghi chú Câu hỏi ôn cuối chương và lời giải; Nhận xét 10.43.
- **Quyết định:** sửa theo vòng rà 1 (mạch 6, Đ5): câu 2 thêm $p_{\mathrm b}$, câu 3 viết $Q=2^{R-2}$; ba tình huống chọn bộ mã chuyển lên bảng `s06-03`. Lời giải vẫn ở ghi chú diễn giả (NT15; trang 39/40 không còn chỗ cho dòng lời giải).
- **Số đếm:** đo ở mục 10. **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** 2, 3, 4, 6.

#### `lec10-s06-07` — Tài liệu tham khảo

- **Mạch / bước:** mạch 6; trang cuối của mạch Tổng kết (NT15, NT-DSFA-10): tài liệu, bài tập về nhà, liên kết ghi chú, nối sang Bài 11.
- **Mặt trang:**
  - "Nelson, Gailly (1996), *The Data Compression Book*, Chương 2–5."
  - "Blelloch, CMU 15-499; Girod, Stanford EE398A; Witten, Neal, Cleary (1987); Knuth (1985)."
  - bảng `Mạch | Về nhà | Cuối mạch | Bài tập trên lớp`: 1 | 10.1 | — | 10.14; 2 | 10.3, 10.4, 10.10, 10.15–10.17 | 10.2 | 10.8, 10.9, 10.11; 3 | 10.18 | 10.5 | 10.12; 4 | — | 10.6 | 10.13; 5 | — | 10.7 | —; 6 | — | 10.19 | —
  - hai liên kết "Ghi chú bài giảng · Bài tập": `material-viewer.html?doc=materials/lec-10/lecture-note.md&deck=lecture-10-nen-du-lieu-khong-mat-thong-tin.html` và `material-viewer.html?doc=materials/lec-10/exercises.md&deck=lecture-10-nen-du-lieu-khong-mat-thong-tin.html`
  - "Bài 11: nén bằng từ điển và nén mất dữ liệu."
- **Ghi chú diễn giả:** đủ tài liệu: Nelson và Gailly, ấn bản 2, Chương 2–3 (mục 1, 2), Chương 4 (mục 3), Chương 5 (mục 4, 5); Blelloch, CMU 15-499 *Algorithms in the Real World: Data Compression* phần 1–2 và Assignment 1a; Girod, Stanford EE398A bài 1 và bài 3; Witten, Neal, Cleary (1987), *Communications of the ACM* 30(6); Knuth (1985), *Journal of Algorithms* 6(2); CLRS ấn bản 4, Chương 6, §15.3. Ứng dụng (đọc ngày 2026-12-23): RFC 1951 DEFLATE §3.2; RFC 7541 HPACK §5.2, Phụ lục B; RFC 8878 Zstandard §4; LZMA specification trong LZMA SDK, phần "Range Decoder"; AV1 Bitstream and Decoding Process Specification, mục "Symbol decoder"; trang hướng dẫn `compact(1)` của 4.2BSD và `pack(1)` của illumos. Mỗi bài xếp vào mạch cung cấp kiến thức cuối cùng nó cần; cột "Cuối mạch" là bài đã chữa ở cuối mạch 2–5 và bài tổng hợp của mạch 6, cột "Bài tập trên lớp" là sáu bài của mạch 7. Bài 11 giữ yêu cầu khôi phục đúng từng bit cho văn bản và đổi mô hình: từ điển các chuỗi đã gặp; với ảnh, nới yêu cầu khôi phục. Nguồn: ghi chú Hướng dẫn đọc thêm và tài liệu tham khảo; `exercises.md`, bảng mục tiêu; `sources/source.md`, bảng bài toán của Bài 11.
- **Quyết định:** sửa theo vòng rà 1 (mạch 6, Đ5): bảng bốn cột tách bài về nhà, bài cuối mạch và bài recitation; 10.19 sang mạch 6. Bảng bài tập gộp vào trang tài liệu (tiền lệ Bài 13 v6b, quyết định 6 của mục 14).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** `lec-10-topic-09`. **Mục tiêu:** —.

### Mạch 7 — Bài tập trên lớp (`#/7`, 14 trang, 60 phút)

Sáu bài của `exercises.md`, mỗi bài một trang đề và một trang lời giải cùng tiêu đề, riêng 10.12 hai trang lời giải (BT-DSFA-11), theo thứ tự mục của ghi chú: 10.14 (§1; CMU-A1 bài 1, tr. 1; `exercises.md` mục "Mức vận dụng"), 10.9 (§2.1; CMU-A1 bài 2, tr. 1; mục "Mức tính toán hoặc chứng minh"), 10.11 (§2.1; CMU-A1 bài 4B, tr. 1; cùng mục), 10.8 (§2.2; NG Chương 3, tr. 34–37, 62–63; mục "Mức nhận biết"), 10.12 (§3.2; NG Chương 4, Hình 4.2–4.4, tr. 68–72; mục "Mức tính toán hoặc chứng minh"), 10.13 (§4.2; CMU-A1 bài 3, tr. 1; cùng mục). Lời giải khớp `exercises.md` (đã tính lại, mục 9). Ghi chú diễn giả của trang đề nêu nguồn, bài, trang; trang lời giải nêu bước kiểm tra lại của `exercises.md` và nhầm lẫn dễ gặp, không hướng dẫn chấm (NT-DSFA-12). Không fragment ở mạch này (NT-DSFA-16 c).

#### `lec10-s07-00` — Bài tập trên lớp (trang tiêu đề mạch)

- **Vị trí:** điểm vào mạch 7, `id="mach-7"`, `#/7`.
- **Mặt trang:** "7." · "Bài tập trên lớp" · keys "entropy có điều kiện · bất đẳng thức Kraft · gán bit trên cây Huffman · phép tăng–đổi · giải mã số học" (NT-DSFA-17: không dòng dẫn).
- **Ghi chú diễn giả:** sáu bài theo thứ tự mục: entropy có điều kiện (mạch 1), giải mã duy nhất và Kraft (mạch 2, hai bài), gán bit trên cây Huffman (mạch 2), tăng–đổi (mạch 3), giải mã số học (mạch 4). Bài tập 10.7 cuối mạch 5 giữ vai bài tập cho mạch 5. Nguồn: `exercises.md`.
- **Quyết định:** sửa lead theo vòng rà 1 (mạch 7): mỗi bài nối với một mạch. Lead sửa theo vòng rà 2 (mạch 7): sáu bài thuộc bốn mạch (10.9, 10.11, 10.8 cùng mạch 2); ghi chú diễn giả: Bài tập 10.7 ở cuối mạch 5 giữ vai bài tập cho mạch 5. Vòng rà 3 (NT-DSFA-17, người dùng 2026-12-23): bỏ dòng dẫn, ý cốt lõi sang ghi chú diễn giả; keys là kiến thức sinh viên nắm được sau mạch, thuật ngữ của ghi chú, không số hay đối tượng của ví dụ.
- **Số đếm:** không tính. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 1, 2, 3, 4, 5.

#### `lec10-s07-01` — Bài tập: entropy có điều kiện của xích Markov

- **Nguồn:** Bài tập 10.14 (CMU-A1, bài 1, tr. 1; định nghĩa: CMU 15-499 *Data Compression*, trang chiếu 15).
- **Mặt trang:**
  - "**Nhắc lại:** mô hình bậc 1 theo ký hiệu ngay trước."
  - "**Câu hỏi (Bài tập 10.14):** điểm ảnh trắng (w), đen (b), xích Markov trên hình." (một hộp)
  - công thức hiển thị $H(X_{t+1}\mid X_t)=\displaystyle\sum_x\underbrace{\Pr[X_t=x]}_{(1)}\,\underbrace{H(X_{t+1}\mid X_t=x)}_{(2)}$
  - "(1) phần thời gian ở $x$ · (2) bất định bước kế." (`.formula-legend`)
  - "(a) Phân phối dừng (stationary distribution) $(\pi_{\mathrm w},\pi_{\mathrm b})$."
  - "(b) Entropy có điều kiện (conditional entropy) $H(X_{t+1}\mid X_t)$."
  - "(c) $H(X_t)$ và tỷ số $H(X_t)/H(X_{t+1}\mid X_t)$."
- **Hình:** `markov-slide.svg` (H19).
- **Ghi chú diễn giả:** CMU-A1 bài 1, trang 1; định nghĩa entropy có điều kiện ở CMU 15-499 trang chiếu 15. Xích cho một mô hình bậc 1: phân phối của $X_{t+1}$ chỉ phụ thuộc $X_t$. Gợi ý: phân phối dừng là nghiệm của $\pi=\pi P$ với tổng hai xác suất bằng 1. Nguồn: `exercises.md` Bài tập 10.14.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, lệch 1): dòng "Nhắc lại:" neo xích Markov vào mô hình bậc 1 của phần giảng; công thức có hai nhãn (NT31); thuật ngữ tiếng Anh của phân phối dừng.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 1.

#### `lec10-s07-02` — Bài tập: entropy có điều kiện của xích Markov

- **Nguồn:** lời giải Bài tập 10.14 (`exercises.md`).
- **Mặt trang:**
  - "**Lời giải:** (a) cân bằng: $0{,}1\,\pi_{\mathrm w}=0{,}2\,\pi_{\mathrm b}$, $\pi_{\mathrm w}+\pi_{\mathrm b}=1$: $\pi=(\tfrac23,\tfrac13)$."
  - "(b)" công thức hiển thị $H(0{,}9;\,0{,}1)=0{,}9\log_2\tfrac1{0{,}9}+0{,}1\log_2\tfrac1{0{,}1}\approx0{,}469,\qquad H(X_{t+1}\mid X_t)=\underbrace{\tfrac23}_{(1)}\cdot\underbrace{0{,}469}_{(2)}+\tfrac13\cdot0{,}722\approx0{,}553$
  - "(c)" công thức hiển thị $H(X_t)=H(\tfrac23;\tfrac13)\approx0{,}918,\qquad0{,}918/0{,}553\approx1{,}66$
  - "**Kết luận:** mã số học bậc 1 ngắn hơn 1,66 lần; mã ký hiệu vẫn 1 bit mỗi điểm."
- **Hình:** `markov-loi-giai-slide.svg` (H25): hình H19 thêm số của lời giải: dưới "w" ghi "2/3", dưới "b" ghi "1/3", chú thích "phần thời gian"; cạnh w ghi "H = 0,469", cạnh b ghi "H = 0,722"; hai cung chéo 0,1 và 0,2 nét đậm, nhãn "cân bằng"; cạnh hai nút một hộp nhỏ hai dòng "bậc 0: 0,918", "bậc 1: 0,553" (mỗi dòng một `<text>`), hộp "bậc 1" viền đậm (vòng rà 3). Khẳng định trên mặt trang: dòng (a).
- **Ghi chú diễn giả:** (a) $0{,}1\,\pi_{\mathrm w}=0{,}2\,\pi_{\mathrm b}$, nên $\pi_{\mathrm w}=2\pi_{\mathrm b}$. (b) $-0{,}9\log_20{,}9-0{,}1\log_20{,}1\approx0{,}469$; $-0{,}2\log_20{,}2-0{,}8\log_20{,}8\approx0{,}722$. (c) $\tfrac23\log_2\tfrac32+\tfrac13\log_23\approx0{,}918$. Lượng tin dưới mô hình bậc 1 cộng $-\log_2\Pr[X_{t+1}=x_{t+1}\mid X_t=x_t]$ trên từng vị trí; kỳ vọng mỗi số hạng là $0{,}553$ bit khi $X_t$ có phân phối dừng. Kiểm tra lại: $0{,}1\cdot\tfrac23=0{,}2\cdot\tfrac13=\tfrac1{15}$; $0{,}553$ nằm giữa $0{,}469$ và $0{,}722$. Nguồn: `exercises.md` lời giải 10.14.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-02`): hình mang hai entropy theo trạng thái và phân phối dừng; dòng (a) là phương trình cân bằng luồng cùng điều kiện tổng bằng 1; dòng thay số cho $0{,}469$; dòng (c) nói tỷ số nghĩa là gì với nén. Sửa theo vòng rà 2 (mạch 7, L10-7-02): $0{,}918=H(\tfrac23;\tfrac13)$ và tỷ số ở công thức hiển thị; "Kết luận:" nói tỷ số nghĩa là gì với nén. Sửa theo vòng rà 3 (mạch 7, L10-7-02): kết luận cũ bỏ qua giới hạn 1 bit mỗi ký hiệu của mã ký hiệu; nay nói tỷ số 1,66 là của mã số học, mã ký hiệu vẫn 1 bit mỗi điểm. "cân bằng hai cung chéo" rút thành "cân bằng" (nhãn đã có trên H25); H25 thêm hộp "bậc 0", "bậc 1". Nhãn chữ dưới ngoặc trong công thức không làm (NT26).
- **Số đếm:** đo ở mục 10. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 1.

#### `lec10-s07-03` — Bài tập: mã giải mã duy nhất không là mã tiền tố

- **Nguồn:** Bài tập 10.9 (CMU-A1, bài 2, tr. 1).
- **Mặt trang:**
  - "**Nhắc lại:** `0`, `01` giải mã duy nhất mà không là mã tiền tố."
  - "**Câu hỏi (Bài tập 10.9):** (a) với $k\ge3$, dựng mã trên $s_1,\ldots,s_k$ giải mã duy nhất, không tiền tố." (một hộp)
  - "Chứng minh hai tính chất đó."
  - "(b) Với $k=3$, đọc $c^*(s_1s_2s_3)$ từng bit, ghi ký hiệu đã chắc chắn."
- **Ghi chú diễn giả:** CMU-A1 bài 2, trang 1. Gợi ý: trong mã `0`, `01`, một bit cố định đánh dấu chỗ bắt đầu mỗi từ mã; tìm $k$ từ mã có cùng tính chất. Câu (b) so với Mệnh đề 10.9(c). Nguồn: `exercises.md` Bài tập 10.9.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 2.

#### `lec10-s07-04` — Bài tập: mã giải mã duy nhất không là mã tiền tố

- **Nguồn:** lời giải Bài tập 10.9 (`exercises.md`).
- **Mặt trang:**
  - "**Lời giải:** (a) mã một-ngôi (unary code) $c(s_i)=1\,0^{i-1}$."
  - "Không tiền tố: `1` là đầu của `10`."
  - "(b) Trên hình: biết $s_i$ ở bit 1 kế; $s_3$ ở bit 6, $k=3$." (khẳng định của hình, NT30)
- **Hình:** `mot-ngoi-slide.svg` (H26): sáu ô bit `1 1 0 1 0 0`, số vị trí 1–6 phía trên; ba ngoặc dưới các ô: ô 1 "s1", ô 2–3 "s2", ô 4–6 "s3"; mũi tên chỉ lên ô 2 nhãn "biết s1", ô 4 nhãn "biết s2", ô 6 nhãn "biết s3"; ô 2 và ô 4 viền đậm, nhãn "mở từ mã"; một nhãn "chờ bit kế" giữa ô 1 và ô 2; nhãn "dài nhất" ở ô 6 (vòng rà 2).
- **Ghi chú diễn giả:** không là mã tiền tố: `1` là tiền tố của `10`, trái Định nghĩa 10.5. Giải mã duy nhất: mỗi từ mã có đúng một bit 1, ở đầu; ký hiệu thứ $t$ là $s_i$ với $i-1$ là số bit 0 giữa bit 1 thứ $t$ và thứ $t+1$, hoặc cuối dòng. Mã: `1`, `10`, `100`, …; dòng của câu (b) là `110100`. Hàng bit 3 và 5 lặp hàng trước (bảng của `exercises.md` có đủ sáu hàng); mỗi ký hiệu chậm nhiều nhất một bit. $s_i$ với $i<k$ được xác định khi gặp bit 1 kế tiếp; $s_k$ ngay ở bit cuối của nó. Với mã tiền tố, Mệnh đề 10.9(c) cho mọi ký hiệu ở bit cuối của từ mã. Kiểm tra lại: $K=1-2^{-k}\le1$, khớp McMillan (Nhận xét 10.44); DỰNG-MÃ trên $(1,2,3)$ cho `0`, `10`, `110`. Nguồn: `exercises.md` lời giải 10.9.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-04`): hình thay bảng bốn hàng, cho thấy mỗi ký hiệu chờ bit 1 kế tiếp và $s_3$ xong ở bit 6 vì $k=3$; ký hiệu $s_i$ thay $\varsigma_i$ cho khớp bảng ký hiệu. Mã tiền tố biết ký hiệu ở bit cuối của từ mã (Mệnh đề 10.9(c)): ở ghi chú diễn giả. Sửa theo vòng rà 2 (mạch 7, L10-7-04): dòng "Không tiền tố:"; H26 nhãn "dài nhất". Câu so với mã tiền tố ở ghi chú diễn giả (trần 30).
- **Số đếm:** đo ở mục 10. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 2.

#### `lec10-s07-05` — Bài tập: một từ mã ngắn buộc hai từ mã dài

- **Nguồn:** Bài tập 10.11 (CMU-A1, bài 4B, tr. 1).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 10.11):** mã tiền tố có $2^\gamma$ từ mã, một từ mã ngắn hơn $\gamma$ bit." (một hộp)
  - "Chứng minh: ít nhất hai từ mã dài hơn $\gamma$ bit."
  - "**Nhắc lại:** với mã tiền tố," công thức hiển thị $K=\sum_s2^{-\ell_s}\le1$
  - "**Gợi ý:** phản chứng, dùng Kraft."
- **Ghi chú diễn giả:** CMU-A1 bài 4B, trang 1; $\gamma\ge1$. Bài 4A (Kraft bằng quy nạp trên cây mã) là Bài tập 10.10, bài về nhà. Nguồn: `exercises.md` Bài tập 10.11.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-06`): nhắc lại $K$ (NT9, định nghĩa cách hơn năm trang).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 2.

#### `lec10-s07-06` — Bài tập: một từ mã ngắn buộc hai từ mã dài

- **Nguồn:** lời giải Bài tập 10.11 (`exercises.md`).
- **Mặt trang:**
  - "**Lời giải:** phản chứng; số từ mã dài hơn $\gamma$:"
  - "không:"
  - công thức hiển thị $K\ge\underbrace{2^{1-\gamma}}_{(1)}+(2^\gamma-1)\,\underbrace{2^{-\gamma}}_{(2)}=1+2^{-\gamma}>1$
  - "đúng một, $u'$:"
  - công thức hiển thị $K\ge2^{1-\gamma}+(2^\gamma-2)\,2^{-\gamma}+2^{-\lvert u'\rvert}=1+2^{-\lvert u'\rvert}>1$
  - "(1) từ mã ngắn · (2) từ mã khác." (`.formula-legend`)
  - "Trên hình: đều tràn khỏi $[0;1)$." (khẳng định của hình, NT30)
- **Hình:** `kraft-gamma-2-slide.svg` (H27, vẽ lại theo vòng rà 2), $\gamma=2$: ba hàng xếp dọc, mỗi hàng thanh $[0;1)$ chia bốn ô rộng $\tfrac14$, mốc 0, ¼, ½, ¾, 1 chung trục; hàng 1 nhãn "không từ mã dài": `0` phủ ô 1–2, `10` ô 3, `11` ô 4, một ô thứ năm vẽ ngoài mốc 1, viền nét đứt, nhãn "vượt ¼"; hàng 2 nhãn "một từ mã dài": `0`, `10`, `11` phủ kín, một mẩu rộng ⅛ ngoài mốc 1, nhãn "vượt 2^−|u′|"; hàng 3 nhãn "hai từ mã dài": `0`, `10`, ô 4 chia đôi nét đứt thành `110`, `111`, nhãn "vừa đủ". Phần tô: hai phần tràn và ô 4 của hàng 3. Sáu phần tử có nhãn; `alt`: "Với γ = 2, nếu ít hơn hai từ mã dài hơn 2 bit thì các khoảng mã tràn khỏi [0;1); mã 0, 10, 110, 111 vừa đủ."
- **Ghi chú diễn giả:** từ mã ngắn $u$ có $\lvert u\rvert\le\gamma-1$, nên góp ít nhất $2^{1-\gamma}$; mỗi từ mã dài không quá $\gamma$ bit góp ít nhất $2^{-\gamma}$. Kiểm tra lại: mã `0`, `10`, `110`, `111` có $4=2^2$ từ mã, $\gamma=2$; từ mã `0` ngắn hơn 2 bit và đúng hai từ mã `110`, `111` dài hơn 2 bit, với $K=1$: cận "ít nhất hai" chặt. Nhầm lẫn dễ gặp: bỏ sót trường hợp không từ mã nào dài hơn $\gamma$ bit. Nguồn: `exercises.md` lời giải 10.11.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-06`): hình "hết chỗ trên $[0;1)$" với $\gamma=2$ (mã `0`, `10`, `110`, `111` của lời giải kiểm tra lại); hai số hạng có nhãn; câu kết "trái Kraft" nằm trong dòng của hình. Sửa theo vòng rà 2 (mạch 7, L10-7-06): H27 vẽ hai trường hợp phản chứng và trường hợp vừa đủ; chú giải (1), (2) tách khỏi câu khẳng định.
- **Số đếm:** đo ở mục 10. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 2.

#### `lec10-s07-07` — Bài tập: gán bit trên cây Huffman A–E

- **Nguồn:** Bài tập 10.8 (NG, Chương 3, tr. 34–37, 62–63).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 10.8):** con lấy ra khỏi heap trước nhận bit 0." (một hộp)
  - "(a) Đọc năm từ mã, tổng số bit."
  - "(b) Bốn nút trong: mấy cách chọn bit 0, mấy mã, mỗi mã mấy bit."
  - "(c) Cách chọn nào cho A `0`, B `100`, C `101`, D `110`, E `111`."
  - "Bên nhận cần biết gì ngoài độ dài."
- **Hình:** `gan-bit-slide.svg` (H20).
- **Ghi chú diễn giả:** NG Chương 3, trang 34–37 và 62–63; bảng mã của câu (c) ở NG trang 36. Cây là cây của Ví dụ 10.8, các lượt ghép như ở `s02-10`, kể cả lấy D trước C ở lượt 1. Gợi ý: ở lượt 1, E5 lấy ra trước D6, nên E nhận bit 0 dưới nút 11. Nguồn: `exercises.md` Bài tập 10.8.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 3.

#### `lec10-s07-08` — Bài tập: gán bit trên cây Huffman A–E

- **Nguồn:** lời giải Bài tập 10.8 (`exercises.md`).
- **Mặt trang:**
  - "**Lời giải:** (a) độ dài như cũ: 87 bit." (khẳng định của hình)
  - "(b) $2^4=16$ mã, cùng 87 bit."
  - "(c) Bit 0: A, nút 13, B, D."
  - "Cần cùng cây, cùng quy tắc."
- **Hình:** `gan-bit-loi-giai-slide.svg` (H21, vẽ lại thành hai ô): ô trái là cây H20 với cạnh "0" tới con lấy ra trước, từ mã A `0`, E `100`, D `101`, C `110`, B `111`; ô phải là mã của câu (c), ba nút trong 24, 11, 13 mang nhãn "đảo", từ mã A `0`, B `100`, C `101`, D `110`, E `111`, nhãn "mã từ độ dài"; nhãn "C6, D6 hòa" ở ô trái, dưới hai lá C, D (vòng rà 2: hòa ở lượt 1 quyết định D hay C ghép với E).
- **Ghi chú diễn giả:** (a) $15\cdot1+24\cdot3=87$; bốn lượt lấy ra trước E, C, nút 11, A: A `0`, E `100`, D `101`, C `110`, B `111`. (b) hai cách đổi ở một nút $v$ cho mọi lá dưới $v$ một bit khác nhau ngay sau $v$, nên 16 mã đôi một khác nhau; hình dạng cây giữ, bộ độ dài $(1,3,3,3,3)$. (c) Bên nhận cần cùng cây và cùng quy tắc chọn bit, một phần của quy tắc mã. Hai lá C6, D6 hòa nhau, nên quy tắc phá hòa là một phần của quy tắc mã. Mã này cũng là mã DỰNG-MÃ cho ở Ví dụ 10.8, như ô phải của hình; với DỰNG-MÃ, bộ độ dài và thứ tự ký hiệu là đủ (Nhận xét 10.4, thành phần 3). Kiểm tra lại: hai mã chung A `0`, mỗi ký hiệu B–E đổi đúng hai bit cuối; $K=\tfrac12+4\cdot\tfrac18=1$. Nguồn: `exercises.md` lời giải 10.8.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-08`): H21 thành hai ô (mã câu (a) và mã câu (c)); lý do "cùng quy tắc" (C6, D6 hòa) lên hình.
- **Số đếm:** đo ở mục 10 (trần 30, có hình). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 3.

#### `lec10-s07-09` — Bài tập: tăng A từ trọng số 5

- **Nguồn:** Bài tập 10.12 (NG, Chương 4, Hình 4.2–4.4, tr. 68–72).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 10.12):** từ cây và danh sách trên hình:" (một hộp)
  - "(a) Tăng A lên 6: ghi từng lượt, danh sách sau."
  - "(b) Tăng lên 7; so từ mã trước và sau."
  - "(c) A nặng bao nhiêu thì có từ mã 1 bit."
  - "**Nhắc lại:** khối là các vị trí cùng trọng số; vị trí lẻ cho bit 1."
- **Hình:** `tang-doi-a-5-cuoi-slide.svg` (H22, tệp tĩnh có `role="img"`, `alt`, vẽ từ trạng thái cuối của H12; không dùng lớp chồng trong suốt): danh sách D2, B2, C2, (D, B)4, A5, (C, #4)6, E10, (A, #6)11, gốc 21 và cây nhỏ; mỗi nút của cây ghi vị trí #k, mỗi cạnh ghi bit theo quy ước, nút (C, #4) có chú thích "C và #4".
- **Ghi chú diễn giả:** NG Chương 4, Hình 4.2–4.4, trang 68–72. Danh sách trên hình là trạng thái sau lần tăng A từ 4 lên 5 ở Ví dụ 10.13 (`s03-07`): D2, B2, C2, (D, B)4, A5, (C, #4)6, E10, (A, #6)11, gốc 21. Mỗi lượt gồm bốn bước *tìm cuối khối*, *đổi*, *tăng*, *lên cha* của CẬP-NHẬT-CÂY; từ mã đọc theo quy ước bit của Ví dụ 10.11, dòng "Quy ước:" trên mặt trang và nhãn cạnh của H9 ở `s03-02`. Gợi ý: ở câu (a), A ở #5 là nút duy nhất nặng 5. Nguồn: `exercises.md` Bài tập 10.12.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-09`): dòng "Nhắc lại:" định nghĩa khối và giữ quy ước bit; câu (b), (c) rút gọn để bù chữ; tiêu đề ba trang gồm cả câu (c).
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 4.

#### `lec10-s07-10` — Bài tập: tăng A từ trọng số 5

- **Nguồn:** lời giải Bài tập 10.12, câu (a), (b) (`exercises.md`).
- **Mặt trang:**
  - bảng `Câu | $v$ | Cuối khối | Đổi | Tăng | Lên cha`: (a) | A ở #5 | #5 | không | 6 | #8; (a) | #8 | #8 | không | 12 | gốc; (b) | A ở #5 | #6 | với (C, #4) | 7 | #8; (b) | #8 | #8 | không | 13 | gốc
  - "**Lời giải:**" bảng `Sau | #1–#9`: (a) | 2, 2, 2, 4, 6, 6, 10, 12, 22; (b) | 2, 2, 2, 4, 6, 7, 10, 13, 23
  - "**Bất biến:** không giảm; đổi trong khối giữ thứ tự."
- **Ghi chú diễn giả:** câu (a): A ở #5 nặng 5, #4 nặng 4, #6 nặng 6: không đổi; A thành 6; lên #8 (11), duy nhất, thành 12; gốc 22. Danh sách D2, B2, C2, (D, B)4, A6, (C, #4)6, E10, (A, #6)12, gốc 22. Câu (b): khối trọng số 6 là #5–#6, cuối là (C, #4) ở #6; đổi, A sang #6; A thành 7; #8 thành 13; gốc 23. Danh sách D2, B2, C2, (D, B)4, (C, #4)6, A7, E10, (#5, A)13, gốc 23, tức 2, 2, 2, 4, 6, 7, 10, 13, 23 không giảm, bốn cặp anh em giữ; A ở #6, (C, #4) ở #5, cùng cha #8. Phép đổi chỉ hoán vị hai con của #8, nên hình dạng cây giữ. Kiểm tra lại: $(\mathrm D,\mathrm B)=4$, $(\mathrm C,\#4)=6$, $\#8=13$, gốc $=23$; tổng Kraft $\tfrac12+\tfrac14+\tfrac18+2\cdot\tfrac1{16}=1$. Nguồn: `exercises.md` lời giải 10.12; tính lại bằng `cap_nhat_cay` (mục 9).
- **Quyết định:** bảng thay hai bảng của `exercises.md`; sửa theo vòng rà 1 (mạch 7, lệch 2, `s07-10`): cột "Lên cha" trở lại bảng, dòng "Bất biến:" luyện bước đánh giá; vị trí mới của A ở hình `s07-11`. Sửa theo vòng rà 2 (mạch 7, L10-7-10, lệch 2): hai danh sách số sau (a), (b) lên bảng; dòng bất biến nêu cách giữ. Câu "(a) xong: A6 cùng khối với (C, #4)6" ở ghi chú diễn giả (trần 40).
- **Số đếm:** đo ở mục 10. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 4.

#### `lec10-s07-11` — Bài tập: tăng A từ trọng số 5

- **Nguồn:** lời giải Bài tập 10.12, câu (b), (c) (`exercises.md`).
- **Mặt trang:**
  - "Trên hình: bit thứ hai đổi, độ dài giữ." (khẳng định của hình, NT30)
  - bảng `(c) A | Khối | Đổi`: 7, 8, 9 | #6 | không; 10 | #6, #7 | với E
  - "**Lời giải:** A nặng 11: sang #7, con của gốc, từ mã `1`."
- **Hình:** `tang-doi-b-slide.svg` (H28): hai cây nhỏ "trước (b)" và "sau (b)", nút ghi vị trí và trọng số, cạnh ghi bit theo quy ước vị trí lẻ nhận 1; dưới #8: trước (b) #5 A (bit 1), #6 (C, #4) (bit 0); sau (b) #5 (C, #4) (bit 1), #6 A7 (bit 0); từ mã dưới lá: A `01`, `00`; C `001`, `011`; B `0000`, `0100`; D `0001`, `0101`; mũi tên giữa hai cây nhãn "đổi anh em"; cạnh từ #8 xuống (bit thứ hai) viền đậm; vòng rà 2: cả hai cây vẽ gốc #9 với E10 ở #7 (bit 1) và #8 (bit 0); ở cây "sau (b)" một mũi tên nét đứt từ A tới E, nhãn "(c): đổi khi A10".
- **Ghi chú diễn giả:** câu (b): mọi từ mã dưới #8 đổi bit thứ hai, vì E ở #7 có từ mã `1` và nút #8 có từ mã `0`; độ dài giữ: A 2, C 3, B và D 4 bit. Bảng câu (c) giữ hai hàng 7 và 10; hàng 8, 9 giống hàng 7. Câu (c): khi A nặng 7, 8, 9, khối của A chỉ có A và cha #8 duy nhất trong khối của nó, nên ba lần tăng không đổi; ở lần tăng 10 lên 11, khối trọng số 10 gồm A ở #6 và E ở #7; A đổi với E, sang #7 với cha là gốc, rồi thành 11; E xuống độ sâu 2. Kiểm tra lại: danh sách cuối D2, B2, C2, (D, B)4, (C, #4)6, E10, A11, (#5, E)16, gốc 27 không giảm, $16=6+10$, $27=11+16$. Nguồn: `exercises.md` lời giải 10.12.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-11`): hình hai cây thay bảng từ mã; bảng vết cho câu (c) cho thấy A và E cùng khối ở trọng số 10. Sửa theo vòng rà 2 (mạch 7, L10-7-11): bảng giữ hàng 7–9; lời giải nói A sang #7, con của gốc; H28 vẽ gốc và E.
- **Số đếm:** đo ở mục 10. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 4.

#### `lec10-s07-12` — Bài tập: giải mã số học bốn chữ

- **Nguồn:** Bài tập 10.13 (CMU-A1, bài 3, tr. 1).
- **Mặt trang:**
  - "**Câu hỏi (Bài tập 10.13):** a 0,1, b 0,2, c 0,7 theo thứ tự đó; dòng `01001110110` mã bốn chữ." (một hộp)
  - "**Nhắc lại:** $\zeta=0{,}01001110110_2$; chữ là ô chứa $\zeta$; đưa ô đó về $[0;1)$, lặp $n=4$ lần."
  - "(a) Giải mã."
  - "(b) Vì sao dài hơn mã 2 bit mỗi chữ (8 bit), dù $H\approx1{,}157$ bit mỗi chữ."
- **Ghi chú diễn giả:** CMU-A1 bài 3, trang 1. $F(\mathrm a)=0$, $F(\mathrm b)=0{,}1$, $F(\mathrm c)=0{,}3$; độ dài 4 được truyền kèm (Nhận xét 10.4, thành phần 4). Mã độ dài cố định 2 bit mỗi chữ tốn 8 bit. Gợi ý: $0{,}01001110110_2=630/2048$. Nguồn: `exercises.md` Bài tập 10.13.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-12`): nhắc lại bước giải mã và cách dừng; mốc 8 bit nói rõ là mã 2 bit mỗi chữ. Sửa theo vòng rà 3 (mạch 7, L10-7-12): dòng "Nhắc lại:" nói $\zeta$ lấy từ dòng bit.
- **Số đếm:** đo ở mục 10 (trần 60). **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 5.

#### `lec10-s07-13` — Bài tập: giải mã số học bốn chữ

- **Nguồn:** lời giải Bài tập 10.13 (`exercises.md`).
- **Mặt trang:**
  - "**Lời giải:** (a) Trên hình: $\zeta$ qua ô c, a, b, a." (khẳng định của hình, NT30)
  - công thức hiển thị $\zeta=630/2048\approx0{,}30762,\qquad\zeta\gets(\zeta-F(s))/p_s$
  - "(b)" công thức hiển thị $\tA{I(\mathrm{caba})}=\underbrace{0{,}51}_{\mathrm c}+\underbrace{3{,}32}_{\mathrm a}+\underbrace{2{,}32}_{\mathrm b}+\underbrace{3{,}32}_{\mathrm a}\approx9{,}48,\qquad\lambda=\underbrace{\lceil9{,}48\rceil}_{(1)}+\underbrace{1}_{(2)}=11$
  - "(1) lượng tin làm tròn · (2) bit cho trung điểm." (`.formula-legend`)
  - công thức hiển thị $(0{,}30762-\underbrace{0{,}3}_{F(\mathrm c)})/\underbrace{0{,}7}_{p_{\mathrm c}}\approx0{,}0109;\qquad\mathbb E[\lambda]<4H+2\approx6{,}63<8<\tA{I(\mathrm{caba})}\approx9{,}48<\lambda=11$
  - "Hai chữ a: $6{,}64$ bit; caba hiếm."
- **Hình:** `giai-ma-caba-slide.svg` (H29, theo mẫu H14): bốn thanh $[0;1)$ xếp dọc, mỗi thanh vạch ở 0,1 và 0,3, ba ô a, b, c; tam giác đánh dấu $\zeta$ lần lượt ở 0,3076; 0,0109; 0,1088; 0,0441; ô chứa $\zeta$ nền `term-c` nhạt, viền đậm; đường gióng nét đứt từ ô đó tới hai đầu thanh dưới, nhãn "đưa về [0;1)" một lần; vòng rà 2: số bước ①–④ bên trái bốn thanh, phép tính "−0,3; ÷0,7" cạnh đường gióng giữa thanh 1 và 2; chữ c, a, b, a bên phải bốn thanh.
- **Ghi chú diễn giả:** bộ giải mã của Thuật toán 10.32 chạy bốn lượt rồi dừng, thay bước dừng ở `EOS`; mỗi lượt $\zeta\gets(\zeta-F(s))/p_s$. Khoảng chuỗi: $[0{,}3;1)$, $[0{,}3;\,0{,}37)$, $[0{,}307;\,0{,}321)$, $[0{,}307;\,0{,}3084)$; độ rộng $0{,}7\cdot0{,}1\cdot0{,}2\cdot0{,}1=0{,}0014$. Hai chữ a và một chữ b góp phần lớn: $0{,}51+3{,}32+2{,}32+3{,}32$. Mọi chuỗi có khoảng mã trong khoảng chuỗi dài ít nhất $I$, tức ít nhất 10 bit (Định lý 10.34(c)). Entropy chặn số bit trung bình: với bốn chữ độc lập theo mô hình, Hệ quả 10.35 cho kỳ vọng dưới $4H+2$; caba có xác suất $0{,}0014$. Kiểm tra lại: trung điểm $0{,}3077\cdot2^{11}=630{,}17$, phần nguyên 630 là `01001110110`; $11<I+2\approx11{,}48$. Nguồn: `exercises.md` lời giải 10.13.
- **Quyết định:** sửa theo vòng rà 1 (mạch 7, `s07-13`): hình thay bảng $\zeta$; phép *đưa về $[0;1)$* lên công thức hiển thị; $I(\mathrm{caba})$ tách theo từng chữ, $\lambda$ có hai nhãn như `s04-04`. Bài tổng hợp `s06-05` mã cùng thông điệp caba (Bài tập 10.19 dùng lại dữ liệu của 10.13; quyết định ở cổng). Sửa theo vòng rà 2 (mạch 7, L10-7-13): dòng thay số của phép đưa về $[0;1)$; phép so với kỳ vọng ở công thức hiển thị; lý do định lượng "hai chữ a tốn 6,64 bit". Sửa theo vòng rà 3 (mạch 7, L10-7-13): công thức cuối đặt kỳ vọng $\mathbb E[\lambda]<4H+2$, mã 2 bit mỗi chữ (8) và $\lambda=11$ trên một chuỗi, để thấy trung bình và trường hợp caba hiếm.
- **Số đếm:** đo ở mục 10. **note-topic-id:** — (`exercises.md`). **Mục tiêu:** 5.

## 7. Ánh xạ mục tiêu → trang → bài tập (NT34)

Mục tiêu trên `s01-03` là dạng ngắn (≤ 12 âm tiết) của sáu mục tiêu trong ghi chú, giữ động từ và đối tượng (cổng, phát hiện 15); bài tập theo bảng mục tiêu của `exercises.md`.

| Mục tiêu | Trang | Bài tập |
|---|---|---|
| 1. Đặc tả hai bài toán nén, tính lượng tin | `s01-05`–`s01-14`; `s06-01`; recitation `s07-01`, `s07-02` | 10.1; 10.14 |
| 2. Dựng mã bằng Kraft, chặn độ dài bằng entropy | `s02-01`–`s02-06`, `s02-13`; `s06-02` (hàng 1), `s06-06` (câu 1); recitation `s07-03`–`s07-06` | 10.2, 10.3; 10.9, 10.10, 10.11, 10.15, 10.16 |
| 3. Chạy Huffman bằng heap, chứng minh tối ưu | `s02-07`–`s02-12`; `s06-02`–`s06-04`, `s06-06` (câu 1, 2); recitation `s07-07`, `s07-08` | 10.4; 10.8, 10.17 |
| 4. Cập nhật cây thích nghi, chứng minh tăng–đổi đúng | `s03-01`–`s03-12`; `s06-02`–`s06-04`, `s06-06` (câu 4); recitation `s07-09`–`s07-11` | 10.5; 10.12, 10.18 |
| 5. Mã hóa bằng khoảng, chặn độ dài mã số học | `s04-01`–`s04-11`; `s06-02`–`s06-05`; recitation `s07-12`, `s07-13` | 10.6; 10.13, 10.19 |
| 6. Chạy mã số học nguyên với bit chờ | `s05-01`–`s05-10`; `s06-02`–`s06-06` (câu 3) | 10.7; 10.19 |

Trang không phục vụ mục tiêu nào: không có. Trang khung của mạch 1 (`s01-02`–`s01-05`) và trang tài liệu `s06-07` phục vụ cả bài (NT11, NT15). Mục tiêu 6 không có bài giáo trình (CMU-A1 và NG không có bài cho thanh ghi, ghi ở bảng mục tiêu của `exercises.md`); nhiệm vụ thực hành 10.19 chạy `ma_so_nguyen.py` và là bài tập tổng hợp `s06-05`.

## 8. Câu hỏi của mạch (NT33)

| Mạch | Trang | Câu hỏi | Phương án và nhầm lẫn nó bắt | Lời giải trên mặt trang |
|---|---|---|---|---|
| 1 | `s01-06` | `1011` đọc được mấy cách: 1, 2 hay 3 | 1: "từ mã khác nhau là đủ"; 2: bỏ sót cách cắt ca | fragment lượt 2: "3: aba, ad, ca." |
| 2 | `s02-10` ▶ | lượt 3 ghép cặp nào | A15 với 11: nghĩ nút vừa tạo phải ghép với một lá | fragment lượt 3: "11 và 13; A15 chờ." |
| 3 | `s03-06` ▶ | A đổi với B (#2), D (#4) hay không đổi | B: đổi với nút kế bên; không đổi: tăng tại chỗ | fragment lượt 2: "D; đổi với B thì 3 đứng trước 2." cùng nhãn "cuối khối" (vòng rà 1) |
| 4 | `s04-06` ▶ | $\lambda=6$; phát `011011`, `011101` hay `011110` | `011011` $=27/64$: cắt $a_8$, rơi dưới khoảng; `011110` $=30/64$: cắt cận trên, khoảng mã vượt $0{,}4783$ | fragment lượt 5–6: trung điểm $\cdot2^6\approx29{,}08$, "`011101`; hai chuỗi kia vượt ra." cùng công thức ba khoảng mã (vòng rà 2) |
| 5 | `s05-04` ▶ | b thứ nhất: trường hợp nào, phát gì | nửa dưới hay nửa trên, phát 0 hay 1: đoán theo cận dưới hay cận trên khi khoảng chứa $\tfrac12$ | fragment lượt 3, sau hai lượt 2a, 2b: "khoảng giữa, $m=1$." (vòng rà 2) |
| 6 | `s06-05` | Bài tập 10.19: ba dòng bit của caba dài bao nhiêu, đoán từ $I\approx9{,}48$ trên hộp câu hỏi | 10 bit: lấy $\lceil I\rceil$; bộ mã nguyên dài hơn số thực: quên rằng $\sum_t\delta_{x_t}$ rất nhỏ | ba hàng rồi dòng "Lời giải:" hiện theo lượt |
| 7 | mỗi trang đề | "Câu hỏi (Bài tập 10.k):" | — | trang lời giải kế tiếp |

Trang tự kiểm tra `s06-06` có bốn câu ôn cuối chương, lời giải ở ghi chú diễn giả (NT15), không tính là câu hỏi của mạch.

## 9. Số liệu đã tính lại

Gói mã (`materials/lec-10/code/`, d3e7583): `python3 check_practice.py` in "Mọi phép kiểm của Bài 10 đều đạt.". Phép tính bổ sung (`scratchpad/lec10/sb/verify10.py`, `v2.py`, `v3.py`; `cap_nhat_cay` của gói chạy mười lần trên cây Ví dụ 10.11):

- Tệp A–E: $I(s)=1{,}379;\,2{,}478;\,2{,}700;\,2{,}700;\,2{,}963$; $f_sI(s)=20{,}68;\,17{,}35;\,16{,}20;\,16{,}20;\,14{,}82$; $I(x)=85{,}2467$, $H=2{,}1858$; $I(x)+n=124{,}25$; bốn mã 117, 102, 89, 87 bit; $\bar\ell(c_{\mathrm H})=87/39=2{,}231$.
- DỰNG-MÃ trên $(2,3,3,3,3)$: `00`, `010`, `011`, `100`, `101`, $K=0{,}75$; trên $(1,3,3,3,3)$: `0`, `100`, `101`, `110`, `111`, $K=1$. Dòng `0101100111` giải thành A, C, B, E.
- Huffman A–E: (E5, D6 → 11), (C6, B7 → 13), (11, 13 → 24), (A15, 24 → 39); đổi A với E: 107 bit, $\Delta=20$; co D, E: $76+11=87$. $k=257$: 256 lượt, 513 LẤY-ĐỈNH, 256 ĐẨY-VÀO.
- Bài tập 10.2: $K=9/8$, $15/16$, $1$; mã `0`, `100`, `101`, `110`, `1110` và `00`, `01`, `10`, `110`, `1110`, `1111`.
- Mạch 3: $65\,280/0{,}05=1\,305\,600$; ba lần tăng A (Ví dụ 10.12, 10.13) và bốn lần tiếp (Bài tập 10.12) khớp danh sách của ghi chú và `exercises.md`; A có từ mã 1 bit khi nặng 11. Byte a: dòng `1 01100001 1`, sau đó a có từ mã `01`. Phép co: $(32\,768+258)/2=16\,513$, $32\,768-16\,513=16\,255$; $\mathrm{fib}(22)=28\,657$, $\mathrm{fib}(23)=46\,368$.
- Mạch 4: $H(0{,}9)=0{,}469$, $1-H=0{,}531$; bảy chữ A: $w_8=0{,}04782969$, $a_8=0{,}43046721$, $I=4{,}386$, $\lambda=6$, trung điểm $0{,}454382\cdot64=29{,}08$, `011101`; dãy $\zeta$ $0{,}453125$ … $0{,}852635$, $0{,}947372$; `01110` nằm trong khoảng, `0111` vượt; BILL GATES $I=31{,}22$, $\lambda=33$; LL $[0{,}72;\,0{,}76)$; 20 ký hiệu xác suất 0,1 cần $66{,}4$ bit. Bài tập 10.6: $[0{,}27;\,0{,}3)$, $I=5{,}06$, $\lambda=7$, $36{,}48$ → `0100100`, ngắn nhất `010010`, giải $0{,}49$ thành bbc.
- Mạch 5: vết cbb `low`/`high` 19 660/65 535; 24 247/33 421 (khoảng giữa) → 15 726/34 075; 17 561/21 230 (nửa dưới, `01`) → 35 122/42 461 (nửa trên, `1`) → 4 708/19 387 (nửa dưới, `0`) → 9 416/38 775; dòng `011001` $=0{,}390625$. Giải mã: `code` 25 600, count 3 (c); `low` 19 660, `range` 45 876, count 1 (b); `code` 18 432, `low` 15 726, `range` 18 350, count 1 (b). Mệnh đề 10.41: $I=12\,415{,}04$, $\delta_{\mathrm a}=0{,}5849$, cận $13\,001{,}9$. Bài tập 10.7: $G=(0,5,7,10,13)$, $N=21$, count 7 (C) và 13 (E).
- Recitation: 10.14 $\pi=(\tfrac23,\tfrac13)$, $0{,}469$, $0{,}722$, $0{,}553$, $0{,}918$, tỷ số $1{,}66$; 10.13 $\zeta$ $0{,}30762$, $0{,}01088$, $0{,}10882$, $0{,}04408$ → caba, $I=9{,}48$, $\lambda=11$, $4H+2=6{,}63$, $H=1{,}157$.
- Câu hỏi ôn cuối chương (`s06-06`): câu 1 $H=1{,}5=\bar\ell$, mã `0`, `10`, `11`; câu 2: Huffman 20 bit, $I(x)\approx1{,}48$ bit.
- Bổ sung theo phản hồi cổng (tính lại 2026-12-23, `sb/v4.py` và `chk-sb-so-cong-10.py` của cổng):
  - `s04-06`: $27/64=0{,}421875<a_8=0{,}43046721$ (cắt $a_8\cdot64=27{,}55$); $30/64=0{,}46875$, khoảng mã $[0{,}46875;\,0{,}484375)$ vượt $a_8+w_8=0{,}4782969$ (cắt $0{,}4783\cdot64=30{,}61$); trung điểm cho 29 = `011101`.
  - `s05-04`: KẾT-THÚC-DÒNG trên `low` $=9\,416<Q$: bit thứ hai 0, $m+1=1$, phát `01`; dòng `011001` $=0{,}390625\in[0{,}384;\,0{,}412)$.
  - `s05-09`: cbb $I=\log_2\tfrac{10}{7}+2\log_25=5{,}158$; $\delta_{\mathrm c}=-\log_2(1-10/(7\cdot16\,386))\approx1{,}3\cdot10^{-4}$, $\delta_{\mathrm b}\approx4{,}4\cdot10^{-4}$, tổng $\approx0{,}001$; cận $7{,}159\ge6$.
  - `s06-05` (Bài tập 10.19): caba với $F=(0;\,0{,}1;\,0{,}3)$: c $[0{,}3;1)$, a $[0{,}3;\,0{,}37)$, b $[0{,}307;\,0{,}321)$, a $[0{,}307;\,0{,}3084)$, $w=0{,}0014$, $I=9{,}480$; $315/1024=0{,}30762$, $316/1024=0{,}30859>0{,}3084$, nên không chuỗi 10 bit nào có khoảng mã trong khoảng chuỗi; CHỌN-ĐIỂM `01001110110`, ngắn nhất và bộ mã nguyên `01001110101` ($629/2048=0{,}30713$), cận Mệnh đề 10.41(b) $11{,}48$ (kết quả in của lời giải `exercises.md`).
  - `s04-03`: khoảng của AA là $[0;\,0{,}81)\subset[0;\,0{,}9)$; `s05-03`: cbb $N=10\le16\,384$.
- Bổ sung vòng rà 1 (tính lại 2026-12-23):
  - `s01-12`: $f_s\ell_s$ của mã 87 bit $15;\,21;\,18;\,18;\,15$, tổng 87; `s01-14`: $7\cdot0{,}152+3{,}322=4{,}386$, thừa $8-4{,}386=3{,}614$; `s04-01`: $1-0{,}469=0{,}531$.
  - `s02-05`: $f_s(\ell_s-I(s))=15(1-1{,}379)=-5{,}68$; $7(3-2{,}478)=3{,}65$; $6(3-2{,}700)=1{,}80$ hai lần; $5(3-2{,}963)=0{,}18$; tổng $1{,}75=87-85{,}25$. Mã Shannon: $\bar\ell=102/39=2{,}615$, $2{,}615-2{,}186=0{,}429\ge0{,}25/\ln2=0{,}361$.
  - `s02-06`: $z$ nhị phân $0{,}000;\,0{,}010;\,0{,}011;\,0{,}100;\,0{,}101$, khoảng trống $[0{,}110_2;1)=[0{,}75;1)$. `s02-03`: $(1,2,3,3)$: $\tfrac12+\tfrac14+\tfrac18+\tfrac18=1$. `s02-07`: cây 107 bit $=15\cdot3+5\cdot1+7\cdot3+6\cdot3+6\cdot3$, đổi A với E: $(15-5)(1-3)=-20$. `s02-10`: $11+13+24+39=87$.
  - `s03-06`: A ở #2 thành 3 đứng trước C2 ở #3, danh sách giảm; `s03-07`: A ở #5 dưới #8, #8 dưới gốc ở vị trí chẵn: từ mã `01`. `s03-11`: $W_{\max}-(W_{\max}+k')/2=16\,255$ với $k'=258$.
  - `s04-06`: $J(\texttt{011011})=[0{,}421875;\,0{,}4375)$, $J(\texttt{011110})=[0{,}46875;\,0{,}484375)$. `s04-07`: $\zeta_1=29/64$.
  - Recitation: 10.14 cân bằng $0{,}1\cdot\tfrac23=0{,}2\cdot\tfrac13$; 10.11 $\gamma=2$: $K\ge\tfrac12+3\cdot\tfrac14=1{,}25>1$; 10.12 sau (b) danh sách 2, 2, 2, 4, 6, 7, 10, 13, 23; A `01`, C `011`, B `0100`, D `0101`; (c) A nặng 10 cùng khối với E (#6, #7), A nặng 11 có từ mã `1`; 10.13 $I(\mathrm{caba})=0{,}515+3{,}322+2{,}322+3{,}322=9{,}48$, $\zeta$ sau mỗi bước $0{,}3076;\,0{,}0109;\,0{,}1088;\,0{,}0441$.
- Bổ sung vòng rà 2 (tính lại 2026-12-23):
  - Mạch 3 (`cap_nhat_cay`, `ma_tu` của gói trên cây Ví dụ 10.11): A `111` sau lần tăng thứ hai, `100` sau lần thứ ba (`s03-06`); sau lần thứ năm A `01`, E `1`, C `001`, B `0000`, D `0001` (`s03-07`); phản ví dụ $1,1,3,3,6$ làm tròn lên thành $1,1,2,2,3$ (ghi chú §3.3).
  - Mạch 4: $J(\texttt{011101})=[0{,}453125;\,0{,}46875)\subset[0{,}43046721;\,0{,}4782969)$; `s04-11` ba bước $[0{,}2;0{,}7)$, $[0{,}2;0{,}3)$, $[0{,}27;0{,}3)$; $0{,}9^m$ cho $m=7,\dots,1$: 0,4783; 0,5314; 0,5905; 0,6561; 0,729; 0,81; 0,9 (và $0{,}9^8=0{,}4305$).
  - Mạch 5: $20\log_210=66{,}44$; thanh 3 của H16 phóng 16 lần: $(0{,}384-0{,}375)\cdot16=0{,}144$, $(0{,}412-0{,}375)\cdot16=0{,}592$, khớp $9\,416/2^{16}=0{,}1437$, $38\,776/2^{16}=0{,}5917$; `s05-03` sau c: $\lfloor65\,536\cdot3/10\rfloor=19\,660$, $\texttt{range}=45\,876$; `s05-06` khoảng giữa $2(25\,600-16\,384)+0=18\,432$; `s05-07` $\texttt{range}\ge2Q-(Q-1)+1=Q+2$; `s05-09` dòng xấu nhất $1\,000\cdot0{,}585=585$, $12\,415+585+2=13\,002$ (ghi chú §5).
  - Mạch 6: H18 A–E mã số học biết $n$: $\lceil85{,}25\rceil+1=87$, thừa $1{,}75$; `s06-05` $\lambda=\lceil9{,}48\rceil+1=11$, `01001110110` $=630/2048$ là dòng Bài tập 10.13 giải mã; `s06-02` Huffman c `0`, a `10`, b `11` mã caba 7 bit.
  - Mạch 2: $87=0+87=11+76=24+63=48+39=87+0$ (Huffman trên $\{6,7,11,15\}$ tốn 76, trên $\{11,13,15\}$ tốn 63, trên $\{15,24\}$ tốn 39). Mạch 1: `1100111` giải thành D, A, E; $(15+7+6)\cdot2+(6+5)\cdot3=89$.
  - Vòng rà 3: $[0{,}49995;\,0{,}50005)\cdot2^{16}$ chứa 32 765…32 771 (7 số), $\lfloor7/10\rfloor=0$; $f_s=1$, $N=Q$: $\delta_s=\log_2\tfrac{Q+2}{2}=\log_28\,193\approx13{,}0$; $f_{\mathrm a}=3$, $N=Q$: $\delta_{\mathrm a}\approx0{,}5849\approx\log_2\tfrac32$; caba bằng bộ mã nguyên: sau a cuối `low` $=11\,584<Q$, đã phát `010011101`, KẾT-THÚC-DÒNG thêm `01` (kiểm bằng lệnh Python theo Thuật toán 10.37); Huffman c `0`, a `10`, b `11`: caba `0101110`; `s01-14` $n=100$: $15{,}2+3{,}32=18{,}52$, $101-18{,}52=82{,}48=0{,}848\cdot100-2{,}32$; `s01-12` A thiếu $20{,}68-15=5{,}68$, B–E thừa $3{,}65+3{,}60+0{,}18=7{,}43$; `s01-13` $1{,}75\cdot10=17{,}5$; `s07-13` $4\cdot1{,}157+2\approx6{,}63$; `s02-06` $I(s)$: 1,38; 2,48; 2,70; 2,70; 2,96; `s04-07` chấm $k$ trong $[0{,}9^{9-k};0{,}9^{8-k})$ với $k=1..8$.
  - Recitation: 10.12 sau (a) $2,2,2,4,6,6,10,12,22$; 10.13 $(0{,}30762-0{,}3)/0{,}7=0{,}0109$, $2\log_210=6{,}64$; 10.14 $H(\tfrac23;\tfrac13)=0{,}918$, $0{,}918/0{,}553=1{,}66$.

## 10. Thời gian và mật độ

**Thời gian (chỉ ở tệp này, NT27):** mạch 1: 17 phút; mạch 2: 28; mạch 3: 25; mạch 4: 21; mạch 5: 18; mạch 6: 11 (bài tập tổng hợp 4 phút); tổng 120 (sau vòng rà 1: mạch 3 13 trang, mạch 5 11, mạch 6 8). Recitation 60 phút (14 trang): trang tiêu đề 2; 10.14: 9; 10.9: 9; 10.11: 8; 10.8: 9; 10.12: 14 (hai trang lời giải); 10.13: 9.

**Mật độ** đo bằng `scratchpad/lec10/chk-sb-dem-10.py` (bản sao quy tắc đếm của `deck_lint.py`: token có chữ hay số ngoài KaTeX, cộng 1 mỗi `$…$` nội dòng; trong bảng chỉ từ có chữ cái; không đếm tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả; trang ▶ đếm khi mọi fragment đã hiện). Dạng `trang số/trần`, "h" là trang có hình. Sau phản hồi cổng, mọi dòng khẳng định của hình nằm trong "Mặt trang" và đã được đếm (phát hiện 5); không còn khẳng định nào chỉ nằm trên hình.

- Mạch 1: s01-02 29/40; s01-03 53/60; s01-04 53/60; s01-05 35/40; s01-06 30/30h; s01-07 30/30h; s01-08 30/30h; s01-09 30/30h; s01-10 40/40; s01-11 40/40; s01-12 40/40; s01-13 40/40; s01-14 30/30h.
- Mạch 2: s02-01 28/30h; s02-02 30/30h; s02-03 40/40; s02-04 40/40; s02-05 30/50; s02-06 40/40; s02-07 29/30h; s02-08 30/30h; s02-09 30/40; s02-10 28/30h; s02-11 40/40; s02-12 50/50; s02-13 29/40.
- Mạch 3: s03-01 39/40; s03-02 21/30h; s03-03 50/50; s03-04 30/30h; s03-05 29/40; s03-06 29/30h; s03-07 27/30h; s03-08 40/40; s03-09 39/40; s03-10 49/50; s03-11 40/40; s03-12 40/40.
- Mạch 4: s04-01 30/40; s04-02 28/30h; s04-03 46/50; s04-04 29/30h; s04-05 26/40; s04-06 29/40; s04-07 27/30h; s04-08 29/40; s04-09 29/30h; s04-10 40/40; s04-11 30/40.
- Mạch 5: s05-01 30/30h; s05-02 30/30h; s05-03 40/40; s05-04 37/40; s05-05 38/40; s05-06 28/40; s05-07 50/50; s05-08 49/50; s05-09 40/40; s05-10 28/40.
- Mạch 6: s06-01 30/30h; s06-02 60/60; s06-03 57/60h; s06-04 60/60; s06-05 29/30h; s06-06 40/40; s06-07 47/60.
- Recitation: s07-01 58/60h; s07-02 29/30h; s07-03 52/60; s07-04 30/30h; s07-05 42/60; s07-06 28/30h; s07-07 60/60h; s07-08 29/30h; s07-09 60/60h; s07-10 37/40; s07-11 29/30h; s07-12 56/60; s07-13 30/30h.

Tổng kết đo vòng rà 3 (2026-12-23): 79 trang được đếm; **trung vị phần giảng 30** (34 trên 66 trang ≤ 30; cần 33), **trung vị cả deck 30** (40 trên 79; cần 40, biên 0); **0 trang vượt trần**; kiểm dòng 0 cảnh báo; listing mọi cột ≤ 14 dòng, mọi dòng ≤ 34 ký tự (`s02-09`, `s03-05`, `s03-08`, `s04-05`, `s05-03`, `s05-05` dàn lại). Trang tiêu đề mạch không đếm (NT-DSFA-17: chỉ tên và keys).

Tổng kết đo vòng rà 2 (2026-12-23): 79 trang được đếm; **trung vị phần giảng 30** (34 trên 66 trang ≤ 30; cần 33), **trung vị cả deck 30** (40 trên 79 trang ≤ 30; cần 40, biên 0); **0 trang vượt trần**. Trang ≤ 30 vẫn ≤ 30 sau mọi sửa: chữ thêm vào đi kèm chữ bớt trên cùng trang, phần lớn nội dung mới đặt ở công thức hiển thị, tiêu đề, ô chỉ có số và nhãn hình.

Tổng kết đo vòng rà 1 (2026-12-23): 79 trang được đếm (không kể bìa và bảy trang tiêu đề mạch); **trung vị phần giảng 30** (34 trên 66 trang ≤ 30), **trung vị cả deck 30** (40 trên 79 trang ≤ 30); **0 trang vượt trần**. Biên bằng 0 ở cả hai trung vị: sửa thêm chữ trên một trang ≤ 30 phải bù ở chính trang đó.

Tổng kết đo (2026-12-23, sau phản hồi cổng và quyết định gộp trang ▶ thông điệp a): 78 trang được đếm (không kể bìa và bảy trang tiêu đề mạch); **trung vị phần giảng 30** (34 trên 65 trang ≤ 30; cần 33), **trung vị cả deck 30** (40 trên 78 trang ≤ 30; cần 40); **0 trang vượt trần**, 0 trang vượt 1,5 lần trần. Kiểm dòng (`chk-sb-dong-10.py`: LINE20, PARA2, INLINEREL, TITLE16, CELL6): 0 cảnh báo. Listing (`chk-sb-listing-cong-10.py`): mọi cột ≤ 14 dòng, mọi dòng ≤ 38 ký tự. Biên mỏng: phần giảng dư một trang so với ngưỡng trung vị, cả deck không dư trang nào; 15 trang đúng trần (s01-06, s02-03, s02-08, s02-10, s02-11, s02-12, s03-02, s03-04, s04-02, s04-04, s04-09, s05-04, s05-09, s07-07, s07-09). Người viết deck đo lại bằng `deck_lint.py`; trang nào thêm chữ thì bớt chữ ở trang ≤ 30 khác, và không đẩy trang nào đang ≤ 30 lên trên 30. Mọi nhãn SVG trong mục 5 ≤ 5 âm tiết (H18 không còn câu khẳng định trên hình), nên bộ đếm không cộng thêm.

## 11. Ngoại lệ dự kiến của `deck_lint.py`

- `STRUCT`: bìa có `data-slide-id` `lec10-s01-01` (mạch 1 không có trang tiêu đề mạch, NT11); recitation là mạch thứ bảy, sau Tổng kết; deck có bảy `section` ngoài (NT-DSFA-14, CLAUDE.md "Strands").
- `SYLL40`: trang "Tính đúng: …" hay "Ý tưởng chứng minh: …" không hình đo 41–50 (sau vòng rà 2: `s02-12` 50, `s03-03` 50, `s03-10` 49, `s04-03` 46, `s05-07` 50, `s05-08` 46), trần 50 theo NT-DSFA-16 c; `s07-03` 52, `s07-07` 60, `s07-09` 52 là đề bài từ giáo trình (trần 60, CLAUDE.md "Density"). Trang Tổng kết `s06-02` "Bảng tổng kết", `s06-04` "Tổng kết: tính đúng và chi phí", `s06-07` "Tài liệu tham khảo" dùng trần 60 của `CAP60_TITLE`; `s06-03` "Tổng kết: bốn thuật toán và cách chọn" có hình, trần 60 của `CAP60_TITLE` (45); `s06-05` có "Lời giải:" và hình nên trần 30; `s06-06` "Câu hỏi tự kiểm tra" trần 40.
- `FIG30`: không dự kiến; `s07-01`, `s07-07`, `s07-09` là trang đề có hình, công cụ áp trần 60 cho tiêu đề "Bài tập …" không có "Lời giải:". Đây là ngoại lệ có chủ đích (cổng, phát hiện 25): đề dịch từ sách giữ đủ dữ kiện, hình chỉ mang dữ kiện (cây, xích Markov), không mang chữ; `s07-07` đúng trần 60.
- `NOTECOPY`: tên mạch trên trang "Nội dung" và trang tiêu đề mạch trùng tên mục `##` của ghi chú (NT2, NT10; bộ kiểm thấy `s01-04`, `s02-00`, `s05-00`); dòng thuật ngữ kèm tiếng Anh (`s01-07`, `s04-02`, `s05-02`) có thể trùng ghi chú vì cùng định nghĩa; đề bảy bài (sáu bài recitation, Bài tập 10.19) và bốn câu ôn cuối chương ở `s06-06` lấy từ `exercises.md` và ghi chú (BT-DSFA-11, NT15).
- `NOTES150`: ghi chú diễn giả của trang tính đúng, ý tưởng chứng minh, cài đặt, Tổng kết và lời giải (`s03-03`, `s02-10`, `s02-11`, `s02-07`, `s02-12`, `s03-02`, `s03-06`, `s03-08`, `s03-09`, `s03-10`, `s04-06`, `s04-09`, `s04-10`, `s05-01`, `s05-07`, `s05-09`, `s06-02`, `s06-04`, `s06-05`, `s06-06`, `s06-07`, `s07-04`, `s07-10`, `s07-11`, `s07-13`) dài tới khoảng 250 âm tiết (CLAUDE.md "Speaker notes").
- `LINES8`: không dự kiến; bảng vết ≤ 8 hàng (`s04-06` 5, `s04-07` 8, `s05-04` 7 kể hàng KẾT-THÚC-DÒNG, `s05-06` 3, `s07-04` 4, `s07-10` 4, `s07-13` 4).
- `INLINEREL`: không dự kiến; mọi chuỗi quan hệ kép đặt ở dòng hiển thị (`s02-06`, `s02-12`, `s04-10`, `s05-07`, `s07-06`, `s07-13`).
- `STRANDFIG`: không dự kiến; mỗi mạch nội dung có ít nhất một hình (mục 5).
- `THESIS22`: không dự kiến; luận điểm bìa 14 âm tiết.
- NT23 so với NT-DSFA-14: mạch 3 có hai trang chạy tay (`s03-06`, `s03-07`, cùng ví dụ chính; listing Thuật toán 10.26 chỉ có dòng kết quả trên thông điệp a), mạch 4 và mạch 5 mỗi mạch hai (mã hóa và giải mã trên cùng ví dụ), vì NT-DSFA-14 bước 6 đòi chạy tay sau mỗi listing.

## 12. Chỗ lệch

### 12.1 Lệch dàn ý (`outline.md` §4.2, §6.1, §11.2, §11.3)

Dàn ý soạn trước ghi chú 2615e9b và `exercises.md` 1985b98; storyboard theo ghi chú và `exercises.md` (bản giao việc, "Riêng Bài 10").

- **Số trang (sau vòng rà 1, giữ ở vòng rà 2):** 72 + 14 thay 66 + 13; mạch 3: 13 (thêm `s03-03`, Định lý 10.22 hai chiều), mạch 5: 11 (trang cài đặt riêng bỏ), mạch 6: 8 (thêm `s06-03`), mạch 2 giữ 14 nhưng `s02-07` (đổi chỗ, co) đứng trước ý tưởng. Bản trước vòng rà 1: 71 + 14 thay 66 + 13. Mạch 1: 14 thay 11 (đặc tả, ví dụ, ứng dụng mỗi bài toán một trang theo NT-DSFA-14 bước 1–3, cộng `s01-08` Mệnh đề 10.2 và `s01-12` lượng tin); mạch 2: 14 thay 15 (Bổ đề 10.15–10.17 gộp vào `s02-07`); mạch 3: 12 như dàn ý (thêm trang listing Thuật toán 10.26 vì ghi chú tách thuật toán này; trang ▶ của thông điệp a bỏ, còn một dòng kết quả); mạch 5: 12 thay 11 (listing giải mã nguyên và trang ▶ giải mã riêng); mạch 6: 7 thay 5 (đủ các trang của NT15, NT-DSFA-10, P4 theo phản hồi cổng: bảng tổng kết, bảng thuật toán có "Đầu vào" và "Vì sao đúng", Bài tập 10.19, câu hỏi tự kiểm tra; bảng bài tập về nhà gộp vào trang tài liệu như Bài 13 v6b, thay trang "Bài tập về nhà" riêng của NT15); recitation 14 thay 13 (10.12 có hai trang lời giải). Tổng dưới trần 72 + 14 một trang.
- **Recitation:** dàn ý §11.3 dùng số cũ (10.8 Markov, 10.9, 10.10 Kraft quy nạp, 10.12 A–E, 10.13 tăng A, 10.14 caba). `exercises.md` 1985b98 đánh số lại: Markov là 10.14, A–E là 10.8, tăng A là 10.12, caba là 10.13, và đặt 10.11 (một từ mã ngắn) làm bài trên lớp thay 10.10 (Kraft bằng quy nạp). Storyboard dùng danh sách của `exercises.md` và bản giao việc: 10.8, 10.9, 10.11–10.14; 10.10 là bài về nhà. Thứ tự theo mục của ghi chú: 10.14, 10.9, 10.11, 10.8, 10.12, 10.13.
- **Bìa:** luận điểm "Ký hiệu càng hay gặp càng tốn ít bit, nên cả tệp ngắn lại." thay đề xuất của dàn ý (cùng ý, đúng cho cả Huffman và mã số học: mã số học cũng cho thông điệp nhiều ký hiệu hay gặp ít bit hơn).
- **Lead các mạch 2–5:** viết lại theo NT12 (nói điều sinh viên biết sau mạch), giữ ý của dàn ý; "số đếm" thay "tần suất" theo ghi chú. Vòng rà 3: NT-DSFA-17 bỏ dòng dẫn; ý của nó ở ghi chú diễn giả trang tiêu đề mạch.
- **Ví dụ của mạch 4:** dàn ý chạy tay mã hóa BILL GATES; storyboard chạy bảy chữ A và `EOS` (Ví dụ 10.17 của ghi chú, có cả mã hóa lẫn giải mã), BILL GATES ở ghi chú diễn giả, để mỗi mạch một ví dụ tính tay (NT23).
- **Ví dụ của mạch 3:** dàn ý dùng thêm E vào cây (Ví dụ 10.14); storyboard để listing Thuật toán 10.26 với một dòng kết quả cho thông điệp một byte a (câu tự kiểm tra 2 của ghi chú §3) ở `s03-08`, vết đầy đủ và Ví dụ 10.14 ở ghi chú diễn giả (NT23; quyết định của điều phối viên sau cổng).
- **Mạch 5:** dàn ý mở bằng thanh ghi năm chữ số thập phân; storyboard mở bằng bit đầu chung trên cbb (cùng ví dụ của mạch), ví dụ thập phân và tràn dưới 40344/39810 ở ghi chú diễn giả `s05-01`.
- **Mục tiêu:** dạng ngắn ở `s01-03` theo sáu mục tiêu của ghi chú 2615e9b, khác chữ của dàn ý §6.1; cột bài tập theo `exercises.md` (dàn ý §6.1 còn số cũ).
- **Câu hỏi của mạch 4:** dàn ý hỏi $\lambda$; storyboard hỏi chuỗi 6 bit phát ra, vì $\lambda$ đã in ở `s04-04` (NT33, cổng, phát hiện 8).
- **Bài tập tổng hợp:** dàn ý §11.2 không có; storyboard dùng Bài tập 10.19 của `exercises.md` (NT15, NT-DSFA-10).

### 12.2 Nguồn ngoài ghi chú

Không có. Mọi ứng dụng (DEFLATE, HPACK, Zstandard, LZMA, AV1, `compact(1)`, `pack(1)`) và mọi nguồn sách lấy từ ghi chú (Nhận xét 10.29, 10.42, Tình huống 10.1–10.3, mục Hướng dẫn đọc thêm). Số trang và số bài của recitation lấy từ `exercises.md`.

## 13. Đề xuất sửa ghi chú (cho tác giả; không sửa ghi chú ở bước này)

1. **Mệnh đề 10.27 đứng sau mã Python của §3.3.** Ở deck, đồng bộ hai phía là dòng 1 của `s03-09`, chứng minh ở ghi chú diễn giả `s03-10`. Ghi chú không cần sửa; chỉ ghi để người rà biết vị trí trên deck khác thứ tự ghi chú.
2. **Ví dụ 10.20 không ghi bước giải mã ký hiệu thứ ba.** Đoạn sau Ví dụ 10.20 dừng ở count $=1$ cho b thứ hai; trang `s05-06` thêm hàng ký hiệu thứ ba (`code` $18\,432$, `low` $15\,726$, `range` $18\,350$, count 1), tính bằng `giai_ma_nguyen` của gói. Đề xuất (không bắt buộc): thêm một câu cho ký hiệu thứ ba vào đoạn đó.

3. **TÌM-SỐ-ĐẾM dùng `range` mà GIẢI-MÃ-NGUYÊN không tính lại `range`.** Ghi chú định nghĩa $\texttt{range}=\texttt{high}-\texttt{low}+1$ ở Định nghĩa 10.36 và tính nó ở bước 1 của THU-HẸP-NGUYÊN; bước *tìm số đếm* của bộ giải mã dùng `range` trước khi THU-HẸP-NGUYÊN chạy. Listing `s05-05` ghi rõ $r\gets\texttt{high}-\texttt{low}+1$ trong TÌM-SỐ-ĐẾM. Đề xuất (không bắt buộc): thêm dòng đó vào TÌM-SỐ-ĐẾM của Thuật toán 10.37.

Không tìm thấy lỗi số hay lỗi lập luận trong ghi chú 2615e9b và `exercises.md` 1985b98 khi tính lại (mục 9).

## 14. Điểm chờ điều phối viên và quyết định (2026-12-23)

1. **Hình cũ của deck** (`*-trang-chieu.svg`, `ba-cach-doc-1011.svg`, `so-bit-a-e*.svg`, `cau-truc-bai-10.svg`, `bai-10-12-cay-hoan-hao.svg`, `bai-10-14-cay-dau.svg`, …) trong `2627-1/img/lec-10/`. **Quyết định:** người dựng deck xóa ở commit deck mọi tệp không còn trang chiếu hay ghi chú nào dùng (kiểm bằng `grep` trên deck mới, `lecture-note.md`, `exercises.md` trước khi xóa); giữ `note-*.svg` của ghi chú.
2. **Biên trung vị mỏng** (mục 10). **Quyết định:** điều phối viên đã biết; thêm chữ trên một trang ≤ 30 thì bớt chữ ở trang khác cùng lúc.
3. **Thông điệp một byte a** (NT23). **Quyết định:** không chạy ví dụ thứ hai trên mặt trang. Trang ▶ cũ `s03-08` bỏ; `s03-07` giữ một dòng kết quả "Thông điệp a: ký hiệu thoát (escape symbol) `1`, byte `01100001`, `EOS` `1`.", vết đầy đủ ở ghi chú diễn giả `s03-07`; hình H13 bỏ; quy ước bit chuyển sang nhãn cạnh H9 (`s03-02`) và dòng "Quy ước:" ở `s07-09`. Các trang sau đánh số lại: cài đặt `s03-08`, tính đúng `s03-09`, chi phí `s03-10`, bài tập `s03-11`. Đo lại ở mục 10.
4. **Trang dùng lại hình:** `s02-01` dùng H4 của `s01-09`; `s07-09` dùng H22 tĩnh. **Quyết định:** được.
5. **Khung của `s05-03`:** listing hai cột 14 và 13 dòng cùng "Đầu vào:", "Đầu ra:", công thức có nhãn, chú giải, dòng thay số và "Trực quan."; chữ đo 30/40. **Quyết định:** chấp nhận phương án dự phòng; người dựng deck quyết theo đo thực ở 1280 × 720 và 390 px: nếu tràn hay cuộn ngang, công thức, chú giải, dòng thay số và "Trực quan." sang `s05-02` thay dòng "Khoảng giữa:" và bớt chữ `s05-02` để giữ ≤ 30.
6. **Bảng bài tập về nhà gộp vào trang tài liệu** (`s06-06`). **Quyết định:** chấp nhận, như Bài 13.

## 15. Phản hồi cổng (2026-12-23, `lec10/cong-storyboard.md`, 0/5/10/12)

Điều phối viên chấp nhận storyboard vào cổng và yêu cầu sửa mọi mục. Bảng ghi `#` theo báo cáo cổng.

| # | Mức | Cách sửa | Trang |
|---|---|---|---|
| 1 | nghiêm trọng | Tổng kết dựng lại 7 trang (dùng trang thứ 72 khi sửa; sau quyết định gộp trang ▶ thông điệp a, tổng còn 71): vấn đề trung tâm trước các bảng; bảng NT15 `Kết quả \| Giả thiết không được bỏ \| Công thức` cho năm kết quả; bảng P4 `Thuật toán \| Đầu vào \| Bảo đảm \| Chi phí \| Vì sao đúng` với dòng "Mô hình:", tiêu đề "Tổng kết: tính đúng và chi phí"; bài tập tổng hợp; câu hỏi tự kiểm tra; tài liệu | `s06-00`–`s06-06` |
| 2 | nghiêm trọng | bài tập tổng hợp là Bài tập 10.19 của `exercises.md` (không trùng recitation), tiêu đề "Bài tập: …", "Lời giải:" trên mặt trang, hiện theo hàng; ba tình huống chọn bộ mã xuống ghi chú diễn giả `s06-05` | `s06-04`, `s06-05` |
| 3 | trung bình | bảng `Mạch \| Bài tập về nhà` trên trang tài liệu, xếp mọi bài 10.1–10.19, ghi "(trên lớp)" cho 10.2, 10.5–10.9, 10.11–10.14, 10.19; dòng nguồn ứng dụng xuống ghi chú diễn giả; trang tự kiểm tra riêng | `s06-05`, `s06-06` |
| 4 | nghiêm trọng | bỏ mọi "Chấm:"; hai câu lỗi thường gặp thành "Nhầm lẫn dễ gặp:"; đoạn mở mạch 7 bỏ "hướng dẫn chấm" | `s04-11`, `s05-11`, `s07-02`, `s07-04`, `s07-06`, `s07-08`, `s07-11`, `s07-13` |
| 5 | nghiêm trọng | mọi khẳng định của hình nằm trong "Mặt trang" và được đếm: dòng có sẵn làm khẳng định (`s01-07` "Chứng minh.", `s01-08` dòng 2, `s04-02` "Trực quan.", `s07-08` dòng (a)), hay dòng mới thay dòng mà hình chở (`s02-02` bỏ "Nhắc lại:", `s04-09` định lý viết bằng công thức, `s05-02` bỏ đoạn "phát ngược…", `s06-01` bỏ dòng mô hình); mục 5 sửa khớp; H18 không còn câu trên hình | `s01-07`, `s01-08`, `s02-02`, `s02-11`, `s04-02`, `s04-09`, `s05-02`, `s06-01`, `s07-08` |
| 6 | nghiêm trọng | thêm "Đầu vào:"/"Đầu ra:"; dòng thay số hàng riêng dưới chú giải; chữ đo 30/40 nên không tách trang, phương án dự phòng ở mục 14 điểm 5 | `s05-03` |
| 7 | trung bình | thêm "Đầu vào:"/"Đầu ra:"; *tách #1* nêu trọng số và chỗ của cha mới; khởi tạo có gốc #3; dòng $W_{\max}$ và tiếng Anh "rescaling", "rebuilding" xuống ghi chú diễn giả | `s03-07` |
| 8 | trung bình | câu hỏi mạch 4 đổi thành "$\lambda=6$; phát `011011`, `011101` hay `011110`?"; mục 0, 1, 8 cập nhật | `s04-06` |
| 9 | trung bình | hàng KẾT-THÚC-DÒNG phát `01` thay hàng "dừng" cuối (7 hàng); câu hỏi rút gọn để giữ 40 | `s05-04` |
| 10 | trung bình | dòng thay số trên cbb $5{,}158+0{,}001+2\approx7{,}16\ge6$, "cbb đo được 6 bit."; ví dụ $1\,000$ chữ a xuống ghi chú diễn giả | `s05-10` |
| 11 | trung bình | hình tĩnh mới H22 `tang-doi-a-5-cuoi-slide.svg` có `role="img"`, `alt` | `s07-09`, mục 0, 5 |
| 12 | trung bình | ghi chú diễn giả gọi bước theo nhãn ("Gộp hai tổng", "Chặn từng logarit", "Dùng Kraft", "Dấu bằng"; "Cùng phép tính", "`code` trong khoảng con", "Làm tròn đơn điệu") | `s02-05`, `s05-09` |
| 13 | trung bình | $p_s=f_s/n$ trên `s01-12`; $\Delta$ định nghĩa trong công thức hiển thị bằng $T_{s\leftrightarrow s'}$, $s_1$, $s_2$ nêu ở dòng co; quy ước bit thành nhãn cạnh của H9 và dòng "Quy ước:" ở `s07-09` (sau quyết định gộp trang ▶ thông điệp a vào `s03-07`); $G(s)$ trên mặt trang `s05-02`; lead `s05-00` bỏ $R$ | `s01-12`, `s02-11`, `s03-08`, `s05-02`, `s05-00` |
| 14 | nhẹ | $q$ ở dòng "Nhắc lại:" `s01-02`; `s01-06` đổi tiêu đề thành "Giải mã duy nhất", nhãn "mã ký hiệu" trên bảng mã của H1; $\ell_s$ ở "Đầu ra" `s01-10`; `wt` ở `s02-08`; $\omega$ ở ghi chú diễn giả và listing `s03-07`; nhãn $\eta$ của H17 thay bằng "nhân đôi"; "Nhắc lại: dòng một lượt" ở `s03-01` | các trang nêu |
| 15 | trung bình | mục tiêu 2 "Dựng mã bằng Kraft, chặn độ dài bằng entropy", mục tiêu 4 "Cập nhật cây thích nghi, chứng minh tăng–đổi đúng" (11 âm tiết mỗi mục) | `s01-03`, mục 7 |
| 16 | trung bình | dòng listing ≤ 38 ký tự: `s05-05` tách *chọn s* và *chuẩn hóa*, `s03-04` *tìm cuối khối* xuống dòng; mục 2 sửa trần 38 | `s03-04`, `s05-05` |
| 17 | nhẹ | hàng "tối ưu" của bảng ba tình huống không còn trên mặt trang; ghi chú diễn giả `s06-05` ghi "tối ưu trong mã tiền tố" | `s06-05` |
| 18 | nhẹ | hàng "mô hình tốt" bỏ khỏi bảng tổng kết; $P$ của phản ví dụ hàng 1 ở ghi chú diễn giả `s06-02` | `s06-02` |
| 19 | nhẹ | điều kiện "khi số lần gặp lệch nhau" ở ghi chú diễn giả bìa; mục 11 sửa 14 âm tiết | `s01-01`, mục 11 |
| 20 | nhẹ | viết lại câu cụt: `s02-01` dòng 2, `s02-12` dòng định lý, `s03-03` dòng 1 (bỏ "Đọc thêm"), `s05-02` | các trang nêu |
| 21 | nhẹ | dòng "Mô hình:" ở `s02-10`, `s04-10`; lý do thứ tự chi phí trước tính đúng ở mạch 2 ghi ở mục 0 điểm 7 | `s02-10`, `s04-10` |
| 22 | nhẹ | câu trả lời theo mạch ở ghi chú diễn giả `s01-05` sửa: mạch 1 đo $I(x)$, mạch 2 chứng minh cận | `s01-05` |
| 23 | nhẹ | mô tả H3 ở mục 5 khớp mục 6 (bốn ô chung) | mục 5 |
| 24 | nhẹ | việc của sinh viên dùng dữ liệu trên trang: bảy chữ A (`s04-03`), cbb $N=10$ (`s05-07`) | `s04-03`, `s05-07` |
| 25 | nhẹ | giữ trần 60 của đề sách cho `s07-07`, `s07-09`, ghi ngoại lệ có chủ đích ở mục 11; dòng hỏi bên nhận giữ nguyên chữ, vì gộp vào (c) vượt LINE20 | `s07-07`, mục 11 |
| 26 | nhẹ | bảng `s04-01`: `Nguồn \| Mã ký hiệu, ít nhất \| Lượng tin`, hàng 1 ghi $H\approx0{,}469$ | `s04-01` |
| 27 | nhẹ | "Nhắc lại:" của heap viết một câu, không hai dấu hai chấm | `s01-02` |

Đo lại sau khi sửa: mục 10 (0 trang vượt trần; trung vị phần giảng và cả deck 30). Số mới tính lại ở mục 9 (`sb/v4.py`).

## 16. Phản hồi vòng 1 (2026-12-23, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong1.md`, phân loại của điều phối viên)

Mọi mục "không rút ra được từ trang chiếu" được sửa trên mặt trang hay trên hình, trừ các mục ở mục 17. Sau khi sửa: 72 + 14 trang, 0 trang vượt trần, trung vị phần giảng 30 (34 trên 66), cả deck 30 (40 trên 79); listing ≤ 14 dòng mỗi cột, ≤ 38 ký tự mỗi dòng.

| Báo cáo | Mục | Xử lý | Trang |
|---|---|---|---|
| mạch 6 | Đ1: vấn đề trung tâm trước bảng, trả lời có điều kiện, H18 hai ô phần thừa | chấp nhận, đã làm | `s06-01` |
| mạch 6 | Đ2: bảng tổng kết chỉ giữ tính chất, giả thiết không được bỏ, cột ví dụ | chấp nhận, đã làm | `s06-02` |
| mạch 6 | Đ3: bốn thuật toán kể lại được (ý tưởng, cách chọn), "Vì sao đúng" là bất biến | chấp nhận, đã làm: trang mới `s06-03` (hình H23, bảng tình huống), bảng P4 có cột bất biến | `s06-03`, `s06-04` |
| mạch 6 | Đ4: hình khoảng caba, bỏ cột "Cận", Huffman 7 bit ở ghi chú diễn giả | chấp nhận, đã làm (H24) | `s06-05` |
| mạch 6 | Đ5: câu hỏi tự kiểm tra thêm $p_{\mathrm b}$, $Q=2^{R-2}$; bảng tài liệu theo mạch | chấp nhận, đã làm | `s06-06`, `s06-07` |
| mạch 6 | Đ6: thêm trang | chưa làm (mục 17) | — |
| mạch 7 | mỗi lời giải có hình hay bảng có nhãn | chấp nhận, đã làm: H25, H26, H27, H21 hai ô, H28, H29; bảng tăng–đổi có cột "Lên cha", bảng vết câu (c) | `s07-02`, `s07-04`, `s07-06`, `s07-08`, `s07-10`, `s07-11`, `s07-13` |
| mạch 7 | nhắc lại định nghĩa cách xa (mô hình bậc 1, $K$, khối, bước giải mã), nhãn công thức, ký hiệu $s_i$ thay $\varsigma_i$ | chấp nhận, đã làm | `s07-01`, `s07-03`–`s07-05`, `s07-09`, `s07-12`, `s07-13` |
| mạch 7 | lead nối mỗi bài với một mạch; tiêu đề `s07-09`–`s07-11` gồm câu (c) | chấp nhận, đã làm | `s07-00`, `s07-09`–`s07-11` |
| mạch 7 | dời bài recitation về từng mạch | chưa làm (mục 17, cấu trúc) | — |
| mạch 5 | P1: thanh ghi là khoảng thực phóng to (H17 có Q, 2Q, 3Q, $R=16$) | chấp nhận, đã làm | `s05-01`, `s05-02` |
| mạch 5 | P2, P3: vì sao bit chờ phát ngược, bất biến lúc dừng chuẩn hóa | chấp nhận, đã làm: "Bất biến:" và bổ đề ở trang tính đúng, dòng ý tưởng ở `s05-01` | `s05-01`, `s05-07` |
| mạch 5 | P4: hình hiện dần trên hai trang chạy tay | chưa làm (mục 17) | `s05-04`, `s05-06` |
| mạch 5 | P5: listing nêu đủ đầu vào ($N\le Q$, `EOS` hay $n$), chuẩn hóa bộ giải mã viết đủ, TÌM-SỐ-ĐẾM có $r$ | chấp nhận, đã làm; trang cài đặt riêng bỏ, điểm cài đặt chia vào listing và "Lưu ý:" | `s05-03`, `s05-05` |
| mạch 5 | P6: mở mạch bằng giới hạn có số và ý tưởng | chấp nhận, đã làm | `s05-00`, `s05-01` |
| mạch 5 | P7: chi phí có bộ nhớ, $p_s=f_s/N$, Trực quan "cộng dồn theo $n$" | chấp nhận, đã làm | `s05-09` |
| mạch 5 | P8: bài tập lộ đáp án | chấp nhận, đã làm: chỉ hàng $f_s$ trên đề, $G$ trong lời giải; câu hỏi chạy tay hỏi ký hiệu thứ ba | `s05-06`, `s05-10` |
| mạch 2 | câu hỏi 87 so với 85,25 ở lead; đổi chỗ và co đứng trước ý tưởng; ý tưởng nêu lý do; H6 hai ô | chấp nhận, đã làm | `s02-00`, `s02-07`, `s02-08` |
| mạch 2 | chạy tay gọi ĐỘ-SÂU-LÁ, DỰNG-MÃ; GHÉP gán số thứ tự; lưới bước trên H7 | chấp nhận, đã làm | `s02-09`, `s02-10` |
| mạch 2 | nhắc lại $p_s$, $H$; McMillan trên mặt trang; $\sum_sp_s\xi_s=K$; số hạng $f_s(\ell_s-I(s))$ | chấp nhận, đã làm | `s02-04`, `s02-05` |
| mạch 2 | $z_i$ nhị phân, khoảng trống; thanh mã a–d trên H5; bộ $(1,2,3,3)$ | chấp nhận, đã làm | `s02-02`, `s02-03`, `s02-06` |
| mạch 2 | cài đặt kèm lý do; "Bất biến:", cơ sở, nhãn (3) quy nạp, chuỗi $87=11+13+24+39$ | chấp nhận, đã làm | `s02-11`, `s02-12` |
| mạch 2 | gộp `s02-01` vào `s02-02`, tách `s02-10`; đổi bài 10.2 thành 10.4 | chưa làm (mục 17) | — |
| mạch 1 | mục 1–3: $I(s)$ theo mô hình, cột $\ell_s$ mã 87 bit, nhãn cận $C$, hình bảy chữ A (H30) | chấp nhận, đã làm | `s01-12`–`s01-14` |
| mạch 1 | mục 4–8: quy tắc đọc trên cây, nhãn "1 là đầu 101", hệ quả của Mệnh đề 10.2, H3 có "đã xử lý", cột phép tính | chấp nhận, đã làm; thứ tự 06 → mã tiền tố → Mệnh đề 10.2 → mô hình (toàn bài mục 6, Đ6) | `s01-06`–`s01-10` |
| mạch 1 | mục 9 (cột "Mã cho gì"); `s01-02` "dùng ở mạch 2"; câu nối ở trang mô hình | chưa làm (mục 17) | — |
| mạch 3 | chiều ngược của Định lý 10.22, danh sách là thứ tự ra khỏi heap | chấp nhận, đã làm: trang thứ 72 `s03-03`, nhãn "ra khỏi heap" trên H9 | `s03-02`, `s03-03` |
| mạch 3 | "cha giữ tổng"; vì sao cuối khối (lời giải nêu B); nhãn cuối khối không lộ trước lời giải; vòng lặp tách lượt; từ mã `01` | chấp nhận, đã làm | `s03-04`, `s03-06`, `s03-07` |
| mạch 3 | $W_{\max}$, quy ước bit trên listing; lý do cùng cây, lý do dựng lại; vì sao $\hat v$ không là tổ tiên; kết luận cây Huffman; 16 255 dạng ký hiệu | chấp nhận, đã làm | `s03-08`–`s03-11` |
| mạch 3 | "bậc" và đích cải tiến ở `s03-01`; chạy tay THÊM-LÁ; phản ví dụ $1,1,3,3,6$ trên mặt trang | chưa làm (mục 17) | — |
| mạch 4 | nhắc Định nghĩa 10.8, phần thừa có số; ý đồ khoảng ở "Trực quan." và tiêu đề; nhãn $J(u)$ và nửa $w$ trên H15a | chấp nhận, đã làm | `s04-01`, `s04-02`, `s04-04` |
| mạch 4 | lời giải giải thích hai phương án sai; $\zeta=29/64$ và hình $\zeta$ trôi (H31); dữ liệu và $F$ của bài 10.6 | chấp nhận, đã làm | `s04-06`, `s04-07`, `s04-11` |
| mạch 4 | giới hạn bộ nhớ dời về trang đánh giá | chấp nhận, đã làm (toàn bài mục 4) | `s04-08`, `s04-10` |
| mạch 4 | (c) và `EOS` ở `s04-03`; "cùng $P$" ở `s04-08`; bất biến bộ giải mã `s04-09`; các trường hợp và bộ nhớ `s04-10`; ví dụ AA | chưa làm (mục 17) | — |
| toàn bài | mục 1, Đ5: phần thừa $\sum_t\delta_{x_t}$ tăng theo $n$ | chấp nhận, đã làm: cột "Đóng góp" mạch 5, `s05-09` | mục 1, `s05-09` |
| toàn bài | mục 2, Đ10: đầu ra mạch 6 trên mặt trang; H18 có ô bảy chữ A | chấp nhận, đã làm | `s06-01`, `s06-03` |
| toàn bài | mục 3: liên kết 1 → 2 | chấp nhận, đã làm: lead `s02-00` | `s02-00` |
| toàn bài | Đ1, Đ3, Đ6, Đ7, Đ9 | chấp nhận, đã làm (các dòng mạch 1–3 ở trên; Đ9 thay bằng "mọi trường hợp") | mạch 1–3 |
| toàn bài | Đ4: cột khoảng thực ở `s05-04`; Đ8: `s04-05` "Lưu ý:" mô hình thích nghi, chồng lớp H14 ở `s04-06`; mục 5 | chưa làm (mục 17) | — |
| toàn bài | Đ2 (trang ▶ thông điệp a, gộp `s02-01`); Đ11 (bản đồ trên trang tiêu đề mạch) | chưa làm (mục 17) | — |

## 17. Đề xuất vòng 1 chưa làm (cho tác giả)

| Đề xuất (báo cáo) | Lý do chưa làm |
|---|---|
| Trang ▶ cho thông điệp a, `s03-08b` (toàn bài Đ2; mạch 3 THÊM-LÁ) | đã quyết ở cổng: một dòng kết quả (NT23, một ví dụ mỗi mạch); thêm trang vượt 72 |
| Gộp `s02-01` vào `s01-07` hay vào `s02-02`; tách `s02-10` (toàn bài Đ2, mạch 2) | cấu trúc; tách cần trang thứ 73 |
| Bản đồ bài trên trang tiêu đề mạch 2–5 (toàn bài Đ11) | NT12: trang tiêu đề mạch không có hình |
| Dời bài recitation về cuối từng mạch (mạch 7) | cấu trúc (mạch 7, NT-DSFA-16) |
| Thêm trang Tổng kết (mạch 6, Đ6) | trang thứ 72 đã dùng cho `s03-03` |
| Lời giải câu hỏi tự kiểm tra hiện trên mặt trang (mạch 6) | NT15: lời giải ở ghi chú diễn giả; trang 39/40 |
| Đổi bài cuối mạch 2 từ 10.2 sang 10.4 (mạch 2) | chọn bài là việc của tác giả; 10.4 chạy Huffman lần nữa, trùng `s02-10` và recitation 10.8 |
| `s01-02`: VUN-HEAP $O(q)$ và "dùng ở mạch 2" (toàn bài, mạch 1) | trang 29 thành 31: trung vị phần giảng không còn ≤ 30 (biên 0); "dùng ở mạch 2" là câu chỉ đường (VP) |
| `s01-11`: cột "Mã cho gì" (mạch 1, mục 9) | trang 37/40 vượt trần |
| `s01-09`: câu nối "không rút ngắn được mọi thứ, nên chọn qua xác suất" (toàn bài Đ6) | trang có hình 26/30 thành 35; ý đã nằm ở dòng "Trực quan." của `s01-08` |
| `s03-01`: nghĩa của "bậc", đích $O(k)$ của cải tiến (mạch 3) | trang 39/40; nghĩa của bậc ở ghi chú diễn giả và "Nhắc lại:" của `s07-01` |
| `s03-12`: phản ví dụ $1,1,3,3,6$ trên mặt trang (mạch 3) | trang 36/40 vượt trần; phản ví dụ ở ghi chú diễn giả `s03-09`, `s03-12` |
| `s04-03`: viết lại (c), dòng "bỏ `EOS`" với AA, nhắc $2^{-\lambda}$ (mạch 4) | trang 39/40; AA là ví dụ thứ hai trong mạch (NT23), giữ ở ghi chú diễn giả |
| `s04-05`: "Lưu ý:" mô hình thích nghi $F_t$, $P_t$ (toàn bài mục 5, Đ8) | trang 26 thành 34: trung vị phần giảng không còn ≤ 30 |
| `s04-06`: chồng lớp H14 cạnh bảng vết (toàn bài Đ8) | trang đã có bảng năm hàng, câu hỏi và dòng hiển thị; chồng lớp chín lớp chật khung 16:9; `s04-07` có hình H31 |
| `s04-08`: "hai phía cùng $P$, cùng thứ tự" (mạch 4) | trang 28 thành 35: trung vị phần giảng không còn ≤ 30 |
| `s04-09`: tính đúng của bộ giải mã (mạch 4) | trang có hình 30/30 |
| `s04-10`: các trường hợp của chi phí, bộ nhớ chi tiết (mạch 4) | trang 40/40 |
| `s05-04`: cột "≈ khoảng thực" (toàn bài Đ4) | bảng đã bảy cột, khung 390 px; số không tốn chữ nên tác giả quyết theo bề rộng |
| `s05-04`, `s05-06`: hình hiện dần thay bảng vết (mạch 5, P4) | trang 38/40 và 28/40 thành trang có hình, trần 30 |
| Fragment "Lời giải:" là lượt cuối ở `s03-06` (mạch 3) | câu hỏi hỏi bước *tìm cuối khối*, lời giải phải hiện trước bước *đổi* (NT33: câu hỏi là một bước chạy tay) |

## 18. Phản hồi vòng 2 (2026-12-23, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong2.md`, phân loại `phan-loai-sb-v2.md`)

Thứ tự làm theo điều phối viên: mạch 6, mạch 5 (trực quan hóa), mạch 4 (cân bằng trực giác–chứng minh), mạch 3 (liên kết ví dụ–toán), rồi mọi chỗ "không rút ra được" của mạch 1, 2, 7 và toàn bài. Sau khi sửa: 72 + 14 trang, 0 trang vượt trần, trung vị phần giảng 30 (34 trên 66), cả deck 30 (40 trên 79); listing ≤ 14 dòng mỗi cột, ≤ 38 ký tự; nhãn hình ≤ 5 âm tiết; mọi số mới kiểm lại (mục 9). Mục tiêu "trang ≤ 30 vẫn ≤ 30" giữ nhờ đặt nội dung mới vào công thức hiển thị, tiêu đề, ô chỉ có số và nhãn hình.

| Báo cáo | Mục | Xử lý | Trang |
|---|---|---|---|
| mạch 6 | P1: mức sàn, "số thực", H18 bản 3 (bốn thanh, trục 0–4, vạch "cận 2 bit") | chấp nhận, đã làm; toàn bài Đ4 gộp vào | `s06-01` |
| mạch 6 | P2: cột "Bỏ giả thiết thì", ví dụ đúng giả thiết của hàng | chấp nhận, đã làm; giả thiết của Kraft, cận dưới là "giải mã duy nhất" (toàn bài Đ6, McMillan); hàng 1 dùng H2, hàng 3 dùng caba | `s06-02` |
| mạch 6 | P3: nhãn ý tưởng kể lại được, hình nhỏ trong hộp, cột "Trên hình" | chấp nhận, đã làm; hàng 2 thêm mã số học thích nghi (toàn bài Đ3), mũi tên ngang từ cả cột trái | `s06-03` |
| mạch 6 | P4: loại trường hợp, bộ nhớ, $W_{\max}$, cận của bộ mã nguyên, ký hiệu | chấp nhận, đã làm trong trần 60 (ký hiệu $\delta$ ở dòng "Mô hình:") | `s06-04` |
| mạch 6 | P5: $I$ lên hộp câu hỏi, lời giải $\lceil9{,}48\rceil+1$, H24 phóng to như H14, chỗ trùng 10.13 | chấp nhận, cách (a): móc nối có chủ ý, ghi ở đầu mạch và ghi chú diễn giả | `s06-05` |
| mạch 6 | P7: đồng bộ phần chung | chấp nhận, đã làm (đầu mạch "72, đúng trần", bảng mạch hàng 6, liên kết 5 → 6, H18, H23, H24) | mục 1, 5 |
| mạch 5 | P-1: $20\log_210$, hậu quả của khoảng chứa ½, H16 thanh 4 "×16", câu dự đoán | chấp nhận, đã làm | `s05-01` |
| mạch 5 | P-6: "vẫn nhân đôi, nợ bit ngược", lý do $+1$, H17 trục "dừng", tách nhãn góc | chấp nhận, đã làm | `s05-02` |
| mạch 5 | P-2: "số đếm tích lũy", dữ kiện cbb trên dòng thay số | chấp nhận, đã làm | `s05-03` |
| mạch 5 | P-3: hàng b thứ nhất hai lượt, dữ kiện $2Q$, $3Q$, "↳", bit chờ trả ở `0`·**`1`**, dòng ra nối H16 | chấp nhận, đã làm (10 lượt); toàn bài Đ9 gộp vào | `s05-04` |
| mạch 5 | P-5: listing giải mã tự đủ nghĩa, biến $u$ | chấp nhận, đã làm (12 dòng cột phải) | `s05-05` |
| mạch 5 | P-4: ô `count` một lượt, $+0$, ô trùng bộ mã in đậm | chấp nhận, đã làm; dòng "Đệm bit 0" vào ô `code` để trang giữ 29 | `s05-06` |
| mạch 5 | P-7, P-8: bất biến kèm cách giữ, hai công thức hiển thị; $\delta_s$ theo số đơn vị, dòng xấu nhất | chấp nhận, đã làm | `s05-07`, `s05-09` |
| mạch 5 | P-10: đồng bộ phần chung | chấp nhận, đã làm (mục 3, 4, 5) | mục 3–5 |
| mạch 4 | L10-4-01–04: nguồn số một ý, chú giải theo việc làm, chứng minh và cận dưới $\lambda\ge I(x)$ trên mặt trang, lý do "+1", H14 và H15a | chấp nhận, đã làm; `s04-03` mang chứng minh nên tiêu đề "Ý tưởng chứng minh: …" (trần 50) | `s04-01`–`s04-04` |
| mạch 4 | L10-4-06, 07, 09: số của ba khoảng mã, H31 mốc $0{,}9^m$ chồng lớp, bất biến giải mã, "Hai đầu" hiển thị | chấp nhận, đã làm | `s04-06`, `s04-07`, `s04-09` |
| mạch 4 | L10-4-08, 10, ưu tiên 3 | chấp nhận một phần (mục 19) | `s04-05`, `s04-08`, `s04-10`, `s04-11` |
| mạch 3 | P1: "lên cha" đi theo phép đổi, cây nhỏ, nhãn "thiếu 1", từ mã `111` → `100` | chấp nhận, đã làm; "Lời giải:" giữ ở lượt 2 (quyết định vòng rà 1, mục 17) | `s03-05`, `s03-06` |
| mạch 3 | P3, P4: nhãn hai cha; năm lượt, từ mã trước và sau | chấp nhận, đã làm (kiểm bằng `ma_tu`) | `s03-04`, `s03-07` |
| mạch 3 | P5, P6, P7, P8, P10 | chấp nhận, đã làm trong trần (chi tiết ở mục "Quyết định" từng trang); phần còn lại ở mục 19 | `s03-01`, `s03-03`, `s03-08`, `s03-11`, `s03-12` |
| mạch 3 | P9: khởi tạo, ví dụ (I3) | chấp nhận một phần: *Khởi tạo* lên trang, ví dụ (I3) là nhãn "thiếu 1" của H11 | `s03-10` |
| mạch 3 | lỗi nhất quán (bảng mạch, "biến nguyên tràn", `s03-02`, bảng kết quả, mục 3) | chấp nhận, đã sửa | mục 1, 3, 4; `s03-02`, `s03-09` |
| mạch 2 | không rút ra được: bài toán đang giải, vì sao chỉ xét mã tiền tố, câu trả lời 87, quy tắc chia | chấp nhận, đã làm: dòng "Bài toán:" `s02-01`, hệ quả ở định lý `s02-04`, tiêu đề `s02-12`, nhãn H6 | `s02-01`, `s02-04`, `s02-08`, `s02-12` |
| mạch 2 | C.1: lớp 6 của H7 trái cách đọc cây | chấp nhận, đã làm: thanh khoảng mã theo (độ dài, Σ) | `s02-10` |
| mạch 2 | D.4 dòng "Trực quan." sai hướng; Đ8 bất biến; Đ7 lý do $K\le1$ | chấp nhận, đã làm | `s02-04`, `s02-12`, `s02-06` |
| mạch 1 | ưu tiên 1, mục 1–5: bảng và nghĩa của 85,25; lý do bài toán thứ hai; phần thừa tăng theo $n$, vai trò thích nghi; xác suất dùng vào việc gì; cây nhỏ a–d | chấp nhận, đã làm (nghĩa lên tiêu đề `s01-12`, `s01-13`) | `s01-07`, `s01-09`, `s01-12`–`s01-14` |
| mạch 1 | ưu tiên 2, mục 6–8 | chấp nhận, đã làm: nhãn "bộ nén φ", ô phép tính, cột "Mã cho" (đề xuất vòng 1 cùng ý bị hoãn vì trần, nay vừa 40/40 và thuộc nhóm "không rút ra được") | `s01-08`, `s01-10`, `s01-11` |
| mạch 7 | L10-7-06, 10, 02, 13, 11, 04, 01 (nhãn), 00 | chấp nhận, đã làm; lời giải vẫn khớp `exercises.md` | `s07-00`–`s07-13` |
| toàn bài | Đ3, Đ4, Đ6, Đ7, Đ8, Đ9, Đ10, Đ11, lỗi nhỏ | chấp nhận, đã làm (gộp vào các dòng trên) | nhiều trang |

## 19. Đề xuất vòng 2 chưa làm (cho tác giả)

| Đề xuất (báo cáo) | Lý do chưa làm |
|---|---|
| Trang ▶ "thêm F vào cây A–E" thay `s03-09` (mạch 3 P2; toàn bài Đ1, bỏ `s02-01`) | cấu trúc (thêm, bỏ trang); số liệu không có trong ghi chú; trang ▶ cho THÊM-LÁ đã quyết ở cổng (một dòng kết quả, mục 17) |
| Đổi thứ tự mạch 1 thành `s01-05` → 08 → 09 → 06 → 07 → … (toàn bài Đ5) | báo cáo mạch 1 vòng 2 giữ thứ tự hiện tại (lỗi `1011` chữa ở trang kế) và sửa trên thứ tự đó; hai báo cáo khác hướng, chờ tác giả |
| Gộp `s02-01` vào `s02-02`, tách trang "Chi phí và bảo đảm" (mạch 2 D.1, D.13) | cấu trúc; quyết ở vòng 1 (mục 17) |
| Đổi bài cuối mạch 2 sang 10.4 (mạch 2 D.14) | quyết ở vòng 1 (mục 17) |
| `s02-03`: nhãn "mã 87 bit", "mã a–d" trong dòng thay số (mạch 2 D.3) | chữ Việt trong `\text{}` trái NT26; trang 40/40 |
| `s02-07`, `s02-09`, `s02-11`, `s02-05` (mạch 2 D.5, D.7, D.9, D.11) | trang 29/30, 23/40, 39/40, 30/50 nằm trong nhóm ≤ 30 hay sát trần; không thuộc thứ tự ưu tiên vòng này |
| `s02-06`: đầu cột "$s$ theo $\ell$ tăng" | trang 40/40 |
| `s03-01`: cột "Bảng đếm", nghĩa của "bậc" | trang 39/40; quyết ở vòng 1 (mục 17) |
| `s03-03`: dòng ví dụ trên H9 và phản ví dụ $1,2,2,2,4,6,7$ trên mặt trang | trang 50/50; cả hai ở ghi chú diễn giả |
| `s03-08`: câu "để trọng số vừa biến nguyên", dòng `EOS` lên #3 | trang 40/40; ở ghi chú diễn giả |
| `s03-10`: cột "Giữ vì" cho bốn bất biến, dòng ví dụ (I3) | trang 49/50; ví dụ (I3) là nhãn "thiếu 1" của H11 |
| `s03-11`: trường hợp tốt nhất, trung bình | người rà tự suy ra, ghi chú không có (P1); trang 40/40 |
| `s04-02`: vế "rời nhau, nên một số chỉ ra thông điệp" | trang có hình 28/30; ý này ở `s04-03`, `s04-04` |
| `s04-04`: câu "bit nối sau chuỗi bất kỳ" trên mặt trang | trang có hình 29/30; ở ghi chú diễn giả |
| `s04-05`: "Lưu ý:" mô hình thích nghi; "Giả thiết:" hai phía cùng thứ tự (toàn bài Đ3; mạch 4 ưu tiên 3) | trang 26 thành 34: trung vị không còn ≤ 30; quyết ở vòng 1 (mục 17); ý thích nghi ở `s01-14`, `s06-03` |
| `s04-07`: "Kết luận:" nói $\zeta$ ở ô phần chưa giải | trang có hình 27/30; bất biến này ở `s04-09` và nhãn "ô phần còn lại" của H31 |
| `s04-08`: dòng phân số chính xác, dấu phẩy động | trang 29 thành 43; ở ghi chú diễn giả |
| `s04-11`: nhãn "Lời giải:" trước bảng | trang 30 thành 32 (trung vị) |
| `s05-04`: dải thanh H33 trên bảng (toàn bài Đ9) | trang 39/40, bảng bảy hàng chiếm khung 16:9; quyết ở vòng 1 (mục 17) |
| `s05-10`: ghi chú cho người giảng về lời giải đứng sẵn (mạch 5 P-9) | quy tắc chung của deck (fragment chỉ ở trang ▶, mạch mở đầu, Tổng kết) |
| `s06-06`: tên kết quả cần tra sau mỗi câu | trang 40/40; lời giải ở ghi chú diễn giả (NT15) |
| `s06-05`: dòng "Nhận xét." vì sao bộ mã nguyên cho chuỗi trái | lời giải 10.19 trong `exercises.md` không nêu lý do |
| `s01-05`: hàng "mã 3 bit" | dòng "39 ký hiệu: … mã 3 bit 117 bit" đã có số; trang 35/40 |
| `s01-02`: "(mạch 2)" sau bất đẳng thức | câu chỉ đường (VP); quyết ở vòng 1 (mục 17) |
| `s07-01`: nghĩa của "phân phối dừng" trên mặt trang | trang đề 58/60 |
| `s07-08`: hai dòng "Mã (a) …", "Mã (c) là mã DỰNG-MÃ" | trang có hình 29/30; nhãn "mã từ độ dài" trên H21 mang ý thứ hai |
| `s07-09`: "Nhắc lại:" đủ bốn việc của một lượt | trang đề 60/60 |
| `s07-10`: câu "(a) xong: A6 cùng khối với (C, #4)6" | trang 39/40; ở ghi chú diễn giả |
| Ghi mạch vào hộp câu hỏi mạch 7 ("mạch 1", …) | mã nội bộ trên mặt trang (VP8); lead của `s07-00` nói bốn mạch |

## 20. Phản hồi vòng 3 (2026-12-23, tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-23-vong3.md`; chốt sau 3 vòng)

**Trạng thái: chốt sau 3 vòng.** Điểm vòng 3 chưa đạt điều kiện dừng ở phần nào (toàn bài 8,5–9; mạch 1 8–9; mạch 2 7,5–8,5; mạch 3, 4 8–8,5; mạch 5 7–8,5; mạch 6 7,5–8,5; mạch 7 7,5–8,5). Theo quy tắc ba vòng, lượt này chỉ sửa mục nhỏ (chỗ "không rút ra được", nhãn, câu khẳng định của hình, giả thiết thiếu, số), theo thứ tự mạch 5, 6, 2, 7, rồi các mạch khác; đề xuất cấu trúc ghi ở mục 21 cho tác giả. Áp NT-DSFA-17 cho sáu trang tiêu đề mạch; listing dàn lại ≤ 34 ký tự mỗi dòng. Sau khi sửa: 72 + 14 trang, 0 trang vượt trần, trung vị phần giảng 30 (34 trên 66), cả deck 30 (40 trên 79); nhãn hình mới ≤ 5 âm tiết, mỗi khung ≤ 7 phần tử có nhãn; số mới kiểm ở mục 9.

| Báo cáo | Mục | Xử lý | Trang |
|---|---|---|---|
| quy định mới | NT-DSFA-17: bỏ dòng dẫn, keys là kiến thức sau mạch, ý cốt lõi ở ghi chú diễn giả | đã làm; quy ước ở mục 2 | `s02-00`–`s07-00` |
| bản giao việc | listing ≤ 34 ký tự, ≤ 14 dòng mỗi cột | đã làm; bảng listing mục 4 cập nhật | `s02-09`, `s03-05`, `s03-08`, `s04-05`, `s05-03`, `s05-05` |
| mạch 5 | P-1: mô hình cbb, chỉ số lượt trên H16, lời đáp bằng số ($\texttt{range}=7$) | chấp nhận, đã làm | `s05-01` |
| mạch 5 | P-2: ba phép phóng to ở công thức hiển thị, số cbb trên hai trục H17 | chấp nhận, đã làm (công thức không có chữ tiếng Việt trong `\text{}`) | `s05-02` |
| mạch 5 | P-3: đầu bảng "trước", "sau"; "Lời giải:" là lý do; hàng KẾT-THÚC-DÒNG $\texttt{low}<Q$, `0`·**`1`**; quy ước "Lời giải:" ở mục 2 | chấp nhận, đã làm; nhãn dưới ngoặc "chung", "điểm ¼" bác bỏ (NT26), ghi chú diễn giả nói thay | `s05-04`, mục 2 |
| mạch 5 | P-4: dòng tiêu đề thủ tục "high trước low", "phát điểm ¼ hay ½" | chấp nhận, đã làm | `s05-03` |
| mạch 5 | P-5: đẳng thức `count` ⇔ `code` trong khoảng con; lý do bước 2; dòng cbb có $\iff$ | chấp nhận, đã làm; "đẳng thức ở `s05-05`" không lên mặt trang (VP8) | `s05-05`, `s05-08` |
| mạch 5 | P-6: nhãn (4), dòng $1\,000\times\mathrm a$ có nhãn, "phần thừa lớn", hai trường hợp $\delta_s$ | chấp nhận, đã làm (tốt, xấu ở công thức hiển thị; bộ giải mã tìm nhị phân ở ghi chú diễn giả, trần 40) | `s05-09` |
| mạch 5 | P-7: công thức `count` tổng quát, khởi tạo bất biến | chấp nhận, đã làm | `s05-06`, `s05-07` |
| mạch 5 | P-7: câu chuẩn hóa cho Bài tập 10.7 | chưa làm: cần sửa ghi chú trước (mục 21) | `s05-10` |
| mạch 6 | Đ1: hàng HUFFMAN, hình và lời giải hiện trước hàng, $\lambda=\lceil I\rceil+1<I+2$ | chấp nhận, đã làm; chồng lớp bốn lớp cho H24 ở mục 21; nhãn chữ dưới ngoặc bác bỏ (NT26) | `s06-05` |
| mạch 6 | Đ2: "mỗi ký hiệu", $<I(x)+n$, mô hình phủ số $2R$ bit, "khoảng giữa: hoãn bit" | chấp nhận, đã làm trong trần 60; "hai phía cập nhật, làm tròn như nhau", ký hiệu và trung bình ở ghi chú diễn giả | `s06-04` |
| mạch 6 | Đ3: tên ô phải H18 "bảy A, EOS: n = 8"; câu về mô hình 0,9 so với 7/8 | chấp nhận, đã làm; chữ "lượng tin" không thêm (30/30) | `s06-01` |
| mạch 6 | Đ4: hình nhỏ có trọng số, thanh khoảng giữa; hàng 1 "nguồn ít lệch", hàng 2 bỏ mã số học thích nghi | chấp nhận, đã làm | `s06-03` |
| mạch 6 | Đ5: McMillan ở hàng Kraft | chấp nhận, đã làm; từ mã Huffman của caba kiểm ở `s06-05`; hàng phân nhóm không thêm (60/60) | `s06-02` |
| mạch 2 | C.1, D.10: cây mọc dần, nhãn "thứ tự lá", "hòa: D trước C", "ghép: sâu thêm 1", độ sâu theo thứ tự lá, "Lời giải:" cùng lớp 3 | chấp nhận, đã làm | `s02-10` |
| mạch 2 | C.2, D.7, D.8: "cây tối ưu" ở tiêu đề và dòng 2, H8 "hai lá nhẹ nhất", "gắn lại", H6 "87 bit" | chấp nhận, đã làm; dòng "Trực quan." của `s02-07` giữ (29/30) | `s02-07`, `s02-08` |
| mạch 2 | C.3, toàn bài Đ8: chuỗi bất biến có nhãn ngay dưới "Bất biến:", mốc Shannon ở Hệ quả | chấp nhận, đã làm; nhãn (4) và dòng "lượt 1 lấy $s_1$, $s_2$" không thêm (50/50) | `s02-12` |
| mạch 2 | C.4: "chỉ cần xét mã tiền tố" gắn với Kraft–McMillan | chấp nhận một phần: dòng ghi "McMillan:", lý do ở ghi chú diễn giả; chuyển sang trang Kraft ở mục 21 (40/40) | `s02-04` |
| mạch 2 | C.5, §4, §5: đồng bộ phần chung (H4, H6, H7, H8, công thức `s02-05`, chuỗi Bổ đề 10.17) | chấp nhận, đã làm | mục 4, 5 |
| mạch 2 | a, D.2, D.5, D.6, D.9, k, toàn bài Đ9: "Nhắc lại:", tên a–d trên H5, dòng $-\log_2\xi_s$, sắp $\ell$, cột $I(s)$, danh sách lá, "bất đẳng thức Kraft", VUN-HEAP $O(k)$ | chấp nhận, đã làm | `s02-01`–`s02-06`, `s02-09`, `s02-11`, `s02-13` |
| mạch 2 | D.3 nhãn chữ ở dòng thay số Kraft; D.11 trường hợp biên, lý do đầu mục; D.14, E | không làm: chữ tiếng Việt trong `\text{}` (NT26) hay trang 40/40; tách `s02-11` và Bài tập 10.4 ở mục 21 | `s02-03`, `s02-11`, `s02-13` |
| mạch 7 | L10-7-02: kết luận sai (bỏ qua 1 bit mỗi ký hiệu), H25 hộp bậc 0, bậc 1 | chấp nhận, đã làm | `s07-02` |
| mạch 7 | L10-7-12, L10-7-13: $\zeta$ lấy từ dòng bit; $\mathbb E[\lambda]<4H+2<8<I<\lambda$ | chấp nhận, đã làm | `s07-12`, `s07-13` |
| mạch 7 | L10-7-04, 06, 08, 09, 10, 11, 01; hình H26, H27, H28, H29 | không làm ở lượt cuối: trang có hình 28–30/30 hay trang đề sát 60; nhãn chữ dưới ngoặc (NT26); vị trí dòng "Nhắc lại:" và ba thuật ngữ mục 3 ở mục 21 | `s07-01`–`s07-11` |
| mạch 1 | ưu tiên 1: $c^*$ và phần thừa ở `s01-14`, $H=I(x)/39$, tiêu đề "mã tốt nhất đã biết", dòng $87m-85{,}25m$, tiêu đề `s01-10`, việc của sinh viên ba trang | chấp nhận, đã làm; bảng ứng dụng "học dần" không đổi (30/30) | `s01-10`, `s01-12`–`s01-14` |
| mạch 1 | ưu tiên 2: hệ quả lên tiêu đề `s01-08`; $I(x)$ khi $P_t$ đổi | chấp nhận, đã làm | `s01-08`, `s01-13` |
| mạch 1 | mục 5 (H4 a–d, H1), 6, 8, ưu tiên 3 | không làm ở lượt cuối (trang 30/30 hay 40/40, hình dùng chung); ghi ở mục 21 | `s01-06`, `s01-07`, `s01-09`, `s01-11` |
| mạch 3 | Đ1 (tiêu đề), Đ3 (cây nhỏ H11), Đ6 (fragment dòng nút trong), Đ8 ($2^{15}$), Đ9 (việc của sinh viên) | chấp nhận, đã làm | `s03-06`–`s03-09`, `s03-11` |
| mạch 3 | Đ2 (H10 vẽ lại), Đ4, Đ5, Đ7, Đ10 | không làm ở lượt cuối: vẽ lại hình hay trang sát trần (49/50, 40/40); ghi ở mục 21 | `s03-01`, `s03-03`, `s03-04`, `s03-10`, `s03-12` |
| mạch 4 | H31 đánh số ô từ 0,4305, nhãn "còn 7 A"; H15a đếm lại nhãn, "khoảng mã: trong"; lời giải `s04-06` gọi hai cách cắt; §4 bảng công thức, bảng kết quả | chấp nhận, đã làm | `s04-04`, `s04-06`, `s04-07`, mục 4 |
| mạch 4 | L10-4-01, 03, 05, 08, 10 thêm chữ | không làm ở lượt cuối: `s04-01`, `s04-05` ≤ 30 phải giữ ≤ 30 (trung vị biên 0), `s04-03`, `s04-10` sát trần | `s04-01`–`s04-10` |
| toàn bài | Đ2 ($\mu$, $z$ ở công thức "Hai đầu"), Đ8, Đ9, mục 5 (H7, công thức, $\lambda$, H2, H4, H6) | chấp nhận, đã làm | `s04-09`, `s02-10`–`s02-12`, mục 0, 4, 5 |
| toàn bài | Đ5 (đổi ví dụ hàng 3 `s06-02` sang A–E mô hình đều), Đ6 | không làm: mạch 6 chọn cách nối caba bằng hàng HUFFMAN ở `s06-05` (Đ1 của báo cáo mạch 6); Đ6 vượt 30 | `s06-01`, `s06-02` |
| toàn bài | Đ1, Đ3, Đ4, Đ7 | đề xuất cấu trúc hay hình mới: mục 21 | — |

## 21. Đề xuất cho tác giả (vòng 3, chưa làm vì là đề xuất cấu trúc hay vượt trần)

| Đề xuất | Nguồn | Lý do đề xuất | Vì sao chưa làm |
|---|---|---|---|
| Thay `s03-09` (cài đặt) bằng trang ▶ "Ví dụ: mã một byte a" với chồng lớp H32 sáu lớp; ba dòng cài đặt chuyển vào listing, trang ▶ và bài tập `s03-12` | toàn bài Đ1 | THÊM-LÁ, `ESCAPE`, `EOS` chưa có ví dụ chạy tay; thông điệp a đã có trong ghi chú; mạch 5 đã bỏ trang cài đặt theo cách này | đổi trang và thêm hình; quyết định cũ gộp trang ▶ này (mục 14) |
| Đổi thứ tự mạch 1: `s01-05` → 08 → 09 → 06 → 07 → 10 … | toàn bài Đ4 | chuỗi nhân quả "không nén mọi chuỗi → chọn bằng xác suất → từ mã ngắn vướng `1011` → mã tiền tố" | đổi thứ tự trang; báo cáo mạch 1 muốn giữ thứ tự cũ |
| Hình hiện dần H33 cho `s04-06` (khoảng bảy chữ A theo hàng), H34 cho `s05-06` (`code` rơi vào ô của $x_t$) | toàn bài Đ7; mạch 5, tiêu chí trực quan hóa | hai trang chạy tay chỉ có bảng số; trực quan hóa mạch 5 được 7 | thêm hai hình (khoảng 9 tệp); khung 390 px cần đo lại |
| H24 thành chồng lớp bốn lớp, nhãn "nguyên: điểm ¼" cho khoảng 629/2048 | mạch 6 Đ1 | mỗi hàng của lời giải hiện cùng bằng chứng của nó | thêm tệp hình; lượt này chỉ dời hình lên lượt 1 |
| Chuyển dòng "McMillan: chỉ cần xét mã tiền tố" từ `s02-04` sang trang Kraft `s02-03` | mạch 2 C.4 | hệ quả suy từ Kraft cho mã giải mã duy nhất, không từ cận entropy | `s02-03` 40/40: cần rút chữ khác của trang Kraft |
| Tách `s02-11` thành "Cài đặt" (trước tính đúng) và "Chi phí và bảo đảm" (sau), bù bằng gộp `s02-01` vào `s02-02` | mạch 2 E | mạch 2 cùng thứ tự với mạch 3–5 | tác giả đã hai lần từ chối gộp `s02-01` (mục 19); hiện ghi lệch có chủ ý ở đầu mạch 2 |
| Bài tập cuối mạch 2 dùng 10.4 (E20, A20, X3, Y3, Z2) thay 10.2 | mạch 2 D, `s02-13` | luyện chính Huffman và DỰNG-MÃ | đổi bài tập và bảng bài về nhà |
| Bài tập 10.7 thêm câu "thu hẹp C từ khởi tạo rồi chuẩn hóa: phát gì?" (lời giải `01`) | mạch 5 P-7 | chuẩn hóa là phần mới của mạch 5 mà bài tập chưa luyện | cần sửa ghi chú trước (mục 13) |
| H10 thêm hàng "lần 1: đúng" và vẽ trạng thái sau đổi với mũi tên "lên cha" | mạch 3 Đ2 | nối H9 với H10, cho thấy phép lặp ở cha | vẽ lại hình |
| `s03-10` viết lại dòng *Đổi* (bỏ $q$), (I3) "thiếu 1 so với con"; `s03-01` nghĩa của "bậc"; `s03-03` hai mắt xích; `s03-12` chỉ ra cặp hỏng | mạch 3 Đ4, Đ5, Đ7, Đ10 | chỗ "không rút ra được" còn lại của mạch 3 | các trang sát trần (49/50, 39/40, 40/40); cần rút chữ khác |
| Mạch 4: "Nhắc lại" đủ ở `s04-01`, lý do `EOS` và cận dưới với $\ell$ ở `s04-03`, ý tưởng giải mã ở "Đầu ra:" `s04-05`, `s04-08` phân số chính xác, `s04-10` bộ nhớ | mạch 4 ưu tiên 1–2; toàn bài Đ3 | các bước lý do của mạch 4 | `s04-01`, `s04-05` ≤ 30 phải giữ ≤ 30 vì trung vị cả deck biên 0; `s04-03`, `s04-10` sát trần |
| Mạch 7: chứng minh hai tính chất ở `s07-04`, mã nào ở `s07-08`, "Nhắc lại" đủ ở `s07-09`, dấu ≥ ở `s07-06`, đầu cột `s07-11`; thống nhất vị trí dòng "Nhắc lại:"; thêm "phân phối dừng", "entropy có điều kiện", "mã một-ngôi" vào mục 3 | mạch 7 | chỗ kể lại chưa đủ của recitation | trang có hình 28–30/30; trang đề gần 60 |
| Mạch 1: H4 viền a và b, nhãn "a, b không là lá"; ô DEFLATE "ký tự, chỗ lặp lại", HPACK "chuỗi trường HTTP"; Bài tập 10.1 làm việc của sinh viên `s01-09`; bảng ứng dụng "học dần" | mạch 1 mục 1, 5, 6, 8 | hình khớp lý lẽ, tránh từ chưa định nghĩa | hình H4 dùng chung ba trang; `s01-11`, `s01-14` 40/40, 30/30 |
| Ghi chú diễn giả và phần chung bỏ các lớp lịch sử ở mục 0 điểm 12 và cuối mục 5, chỉ giữ trạng thái hiện tại | toàn bài mục 5 | dễ đọc cho người dựng deck | lịch sử đã có ở mục 22; dọn ở bước dựng deck |

## 22. Nhật ký

- 2026-12-23: tác tử viết storyboard (Opus 5.5, `high`) viết lại toàn bộ tệp theo bản giao việc `brief-storyboard-10.md` và `brief-chung.md`; nguồn ghi chú 2615e9b, `exercises.md` 1985b98, gói mã d3e7583; tính lại mọi số (mục 9); đo mật độ và kiểm dòng (mục 10); chưa vẽ hình, chưa sửa deck; không commit.
- 2026-12-23: cùng tác tử sửa theo phản hồi cổng (`lec10/cong-storyboard.md`; mục 15): Tổng kết 7 trang, 72 + 14 trang; đo lại mật độ, dòng, listing; không commit.
- 2026-12-23: cùng tác tử ghi quyết định của điều phối viên về mục 14: trang ▶ thông điệp a gộp thành một dòng kết quả ở `s03-07` (vết ở ghi chú diễn giả), mạch 3 đánh số lại `s03-08`–`s03-11`, H13 bỏ, H22 dùng ở `s07-09`; 71 + 14 trang; đo lại mục 10; không commit.
- 2026-12-23: cùng tác tử sửa theo vòng rà 1 (tám báo cáo, phân loại của điều phối viên; mục 16, 17): mạch 6 tám trang (thêm `s06-03`), mạch 7 mỗi lời giải có hình hay bảng có nhãn, mạch 5 mười một trang (bỏ trang cài đặt riêng), mạch 2 đổi chỗ và co trước ý tưởng, mạch 1 đổi thứ tự `s01-07`–`s01-09`, mạch 3 thêm `s03-03` (72 + 14 trang), mạch 4 sửa chỗ không rút ra được; H23–H31 mới; đo lại mục 10; không commit.
- 2026-12-23: cùng tác tử sửa theo vòng rà 2 (tám báo cáo, `phan-loai-sb-v2.md`; mục 18, 19): mạch 6 (H18 bản 3, cột "Bỏ giả thiết thì", H23 nhãn ý tưởng, bảng P4 đủ trường hợp, `s06-05` cách (a)), mạch 5 (H16 thanh 4, H17 trục dừng, dữ kiện cbb, vết mười lượt, listing giải mã), mạch 4 (chứng minh và cận dưới trên mặt trang, H15a sơ đồ, H31 chồng lớp chín lớp), mạch 3 (cây nhỏ, "thiếu 1", từ mã trước và sau), các chỗ "không rút ra được" của mạch 1, 2, 7; 72 + 14 trang, 0 trang vượt trần, trung vị 30 và 30; 55 tệp hình; không commit.
- 2026-12-23: cùng tác tử sửa lượt cuối theo vòng rà 3 (tám báo cáo `…-vong3.md`; mục 20, 21): mạch 5 (mô hình cbb, chỉ số lượt H16, số cbb trên H17, đẳng thức `count`, nhãn (4), dòng phần thừa lớn), mạch 6 (hàng HUFFMAN, hình trước hàng, "mỗi ký hiệu", $<I(x)+n$), mạch 2 (cây H7 mọc dần, chuỗi bất biến, McMillan), mạch 7 (kết luận `s07-02`), mạch 1, 3, 4 (mục nhỏ); NT-DSFA-17 cho sáu trang tiêu đề mạch; listing ≤ 34 ký tự; 72 + 14 trang, 0 trang vượt trần, trung vị 30/30; chốt sau 3 vòng; không commit.
