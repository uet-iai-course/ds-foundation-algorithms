# Storyboard Bài 01 — Bài toán dữ liệu lớn và mô hình thuật toán (dựng lại theo NT-DSFA-18)

Tệp này thay toàn bộ storyboard cũ của Bài 01 (mã trang `L01-…`, bố cục bảy mạch có mạch Đọc thêm); bản cũ còn trong lịch sử git. Deck dựng lại toàn bộ, mọi `data-slide-id` mới (NT-DSFA-16 (g)). Bản này là v2, sửa theo vòng rà 1 (cổng NT và tám báo cáo `nhan-xet-claude-storyboard-*-2026-12-24-vong1.md`); các đề xuất không áp dụng và lý do ở mục 15. Bản v3 sửa gọn theo vòng rà 2 (tám báo cáo `…-vong2.md`, chỉ các trang gắn với tiêu chí dưới 8); phản hồi ở mục 15b.

- **Deck:** `2627-1/lecture-01-bai-toan-du-lieu-lon-va-mo-hinh-thuat-toan.html` (giữ tên tệp; viết lại toàn bộ).
- **Nguồn nội dung (P1):** `materials/lec-01/lecture-note.md` (bản đã duyệt cc4feca) là nguồn duy nhất; số hiệu định nghĩa, mệnh đề, ví dụ, bài tập theo đúng ghi chú. `materials/lec-01/exercises.md` (Bài tập 01.10, 01.11, có bước "Kiểm tra lại.") cho recitation. Không có gói `code/` (quyết định Q10); mọi số kiểm bằng các hàm `python fold` của ghi chú (`tron_dem_giao`, `dat_nguong`, `xet_moi_cap`, `xac_minh`), chạy lại ở mục 9.
- **Quy tắc áp dụng:** `NGUYEN-TAC-HOC-PHAN.md` NT-DSFA-14 (trình tự mười bước, listing, chạy tay bằng `fragment`), NT-DSFA-16 (a), (c), (e), (g), NT-DSFA-17 (trang tiêu đề mạch chỉ `h2` và `p.strand-keys`), NT-DSFA-18 (thứ tự bảy mạch của Bài 01), NT-DSFA-3, -7, -8, -10, -12; VP-DSFA-3, -4, -8, -10; `NGUYEN-TAC-TRANG-CHIEU.md` NT1–NT34; P1–P11 trong `AGENTS.md`; `NGUYEN-TAC-VAN-PHONG.md` VP1–VP25; quy tắc phân loại vòng 1 của điều phối viên (`phan-loai-sb-v1.md`, quy tắc 1–9).
- **Kế hoạch gốc:** `planning/lec-01/outline.md` §4.3 (bảng mạch), §11.4; quyết định điều phối Q1–Q11 (bảy mạch giảng cộng recitation; chỉ mục băm là ví dụ đĩa duy nhất; bài tập tổng hợp ở Tổng kết là Bài tập 01.6; recitation mở bằng trang "Nhắc lại:"; giữ "shingle"; "kết nối"; năm câu ý tưởng nhóm; không thư mục `code/`; giữ recall@k). Chỗ lệch kế hoạch ở mục 12.
- **Vai lập tệp:** tác tử viết storyboard (Opus 5.5, `high`), `no-ai-slop` chế độ Edit cho mọi dòng mặt trang và ghi chú diễn giả.

## 0. Tóm tắt quyết định

1. **Bảy mạch giảng theo NT-DSFA-18, rồi recitation:** 1 Mở đầu (khung NT11, không trang tiêu đề mạch); 2 Bài toán dữ liệu; 3 Đo chi phí: khối, lượt quét và mô hình chi phí; 4 Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp; 5 Ứng viên và xác minh; 6 Các giới hạn khác và bản đồ học phần; 7 Tổng kết; 8 Bài tập trên lớp. Tên mạch 2–6 trùng tên mục `##` 1–5 của ghi chú (NT10). Không đổi thứ tự, không gộp hay tách mạch (quy tắc 3).
2. **Số trang: 66 + 9** (quy tắc 2: tối đa 70 trang giảng; recitation giữ 9). Mạch 1: 5; mạch 2: 9; mạch 3: 7; mạch 4: 18; mạch 5: 8; mạch 6: 10; mạch 7: 9; recitation 9. So với v1 (64): mạch 4 thêm một trang listing (`s04-09`, TRỘN-ĐẾM-GIAO tách khỏi `s04-08` để không dòng nào xuống dòng ở 1600 px, quy tắc 7); mạch 6 thêm trang cải tiến "mẫu theo người dùng" (`s06-03`, ưu tiên 3 của quy tắc 2). Hình chạy tay của thủ tục trộn (ưu tiên 1) và lưới tam giác của mạch 5 (ưu tiên 2) nằm trên trang có sẵn.
3. **Mạch khung và mạch mười bước.** Mạch 2, 3, 6 là mạch khung (lệnh riêng của Bài 01). Mạch 4 đi trọn NT-DSFA-14 cho bài toán trung tâm: bài toán (`s04-01`…`s04-03`) → ví dụ (`s04-04`) → ứng dụng (`s04-05`) → tính chất có lý do (`s04-06`) → ý tưởng (`s04-07`) → listing XÉT-MỌI-CẶP và ĐẠT-NGƯỠNG (`s04-08`), listing TRỘN-ĐẾM-GIAO (`s04-09`) → chạy tay ▶ có hình (`s04-10`, `s04-11`) → cài đặt (`s04-12`) → tính đúng (`s04-13` Bổ đề trộn, `s04-14` mệnh đề chính) và chi phí (`s04-15`, `s04-16`) → bài tập (`s04-17`). Mạch 5 là cải tiến theo vòng rút gọn mở rộng (mục 11): ý tưởng có hình (`s05-01`), listing (`s05-02`), chạy tay ▶ trên lưới tam giác (`s05-03`), tính chất (`s05-04`), chi phí (`s05-05`), độ thu hồi (`s05-06`), ví dụ kiểm chiều đảo (`s05-07`). Mạch 6 có cải tiến vòng rút gọn cho dòng dữ liệu (`s06-03`).
4. **Listing (NT-DSFA-14 bước 6):** ba trang listing một cột (`s04-08`, `s04-09`, `s05-02`); mọi dòng ≤ 56 ký tự (một cột rộng chứa khoảng 70 ký tự ở cỡ 24 px), mỗi thủ tục ≤ 20 dòng. Tên thủ tục trùng khối thuật toán của ghi chú; chú thích `▷ …` cuối dòng mang đúng nhãn bước in nghiêng của ghi chú (*khởi tạo*, *đếm giao*, *kiểm ngưỡng*, *xuất cặp*, *so hai phần tử đang trỏ*; GC29). XÁC-MINH gọi lại TRỘN-ĐẾM-GIAO và ĐẠT-NGƯỠNG, không viết lại.
5. **Chạy tay (▶):** 3 trang (`s04-10`, `s04-11`, `s05-03`), mỗi trang có hình hiện dần cùng bảng, ngay sau listing. Đây là các trang chạy tay duy nhất có `data-handrun="true"`. Ngoài chúng, chỉ `s07-06` (Tổng kết) dùng `fragment` cho lời giải (NT-DSFA-16 (c), quy tắc 4; ngoại lệ `STRUCT` ở mục 11).
6. **Cài đặt (bước 7):** `s04-12`, ba điểm của §3.3 ghi chú, mỗi điểm kèm hậu quả khi bỏ qua; không đoạn mã. Mạch 5: dòng so sánh với XÉT-MỌI-CẶP và điều kiện dừng trên `s05-02`.
7. **Ứng dụng (bước 3):** bảng so sánh sáu bài toán của §1.2 (`s02-05`, ma trận đánh dấu thành phần ngân sách, kèm hệ thống trừ hàng gần trùng), quy mô kho véc-tơ (`s02-07`), sáu hệ thống của bài toán gần trùng (`s04-05`, theo NT-DSFA-18). Mỗi nhận định về hệ thống thật có nguồn ở ghi chú diễn giả và ở `s07-08`.
8. **Ví dụ làm tay của mỗi mạch (NT23):** mạch 2: Ví dụ 01.1, bảng tổng đang chạy (`s02-02`); mạch 3: Ví dụ 01.3 (`s03-03`); mạch 4: Ví dụ 01.5 chạy tay (`s04-10`, `s04-11`); mạch 5: Ví dụ 01.7 chạy tay (`s05-03`); mạch 6: Ví dụ 01.8 (`s06-01`, `s06-02`); Tổng kết: Bài tập 01.6 (`s07-03`, `s07-04`). Ngoại lệ NT23 ở mục 11.
9. **Câu hỏi tập trung của mạch (NT13)** đặt trong hộp trên trang nội dung đầu của mạch 2, 3, 5, 6; mạch 4 mở bằng câu nối "đã có đơn vị đếm, thiếu độ đo gần trùng" (trang có hình, trần 30), ba câu hỏi của mạch ở ghi chú diễn giả. Câu trả lời ở trang cuối hay trang kết luận của mạch (mục 1, cột cuối). **Câu hỏi kiểm tra (NT33):** mạch 2 `s02-04` (bốn phương án); mạch 3 `s03-06` (một số); mạch 4 `s04-17` (ba phương án); mạch 5 `s05-04` (một kết luận); mạch 6 `s06-02` (một số); Tổng kết `s07-06`. Mọi lời giải trên mặt trang (quy tắc 4).
10. **Tổng kết (quy tắc 5):** hai bảng tổng kết chỉ ghi kết quả chung, không ghi đáp án Bài tập 01.6; đề 01.6 ở `s07-03`, lời giải `s07-04`; "Vấn đề trung tâm" đứng sau lời giải (`s07-05`) vì câu trả lời có điều kiện dùng chính kết luận đó; bảng bài tập dùng tên mạch của deck.
11. **Recitation 9 trang** (quyết định Q4): `s08-00` tiêu đề; `s08-01` "Nhắc lại:" mô hình lưu trú; Bài tập 01.10 (đề `s08-02`, lời giải (a), (b), (c) ở `s08-03`…`s08-05`); Bài tập 01.11 (đề `s08-06`, lời giải `s08-07`, `s08-08`). Phần Đọc thêm của ghi chú không lên deck ngoài trang "Nhắc lại:" (ngoại lệ ở mục 11).
12. **Hình:** 23 tệp hình mới (mục 5; 22 cho phần giảng, 1 cho recitation; vòng 2 thêm `danh-doi-ung-vien-slide.svg`), trong đó ba bộ lớp chạy tay. Không dùng lại nguyên trạng hình nào của ghi chú: mọi hình có nhãn dài hơn 5 âm tiết được vẽ lại bản `-slide`. Mạch 1–7 mỗi mạch có ít nhất một hình (NT29); 23 trang có hình.
13. **Nhãn hình đo đúng như lint (quy tắc 7):** mỗi dòng nhãn là một `<text>` riêng, ≤ 5 âm tiết; hai dòng kế nhau trong cùng ô lệch x hơn 2 hoặc cách nhau hơn 1,5 lần cỡ chữ (ví dụ cỡ 20, bước dòng 32), để `svg_labels` của lint không gộp. Người vẽ chạy `svg_labels` trên mỗi tệp ngay khi vẽ.
14. **Mật độ (bộ đếm mô phỏng, mục 10):** mọi trang trong trần; trung vị phần giảng 30, cả deck 30 (quy tắc 8; sát trần, xem mục 14).
15. **Màu (NT32):** `\tA` cho số phần tử chung $\lvert C\cap C'\rvert$ và $\gamma$; `\tB` cho $\lvert C\cup C'\rvert$; `\tC` cho tập ứng viên $A$; `\tD` cho tập $R$. Mỗi đại lượng giữ một màu trên mọi trang có nó, kể cả nhãn hình; ký hiệu luôn đi cùng màu, không bao giờ chỉ dựa vào màu.
16. **Rà soát tiếp theo:** vòng 3 của `codex_review.py` trên storyboard (`--prev` là báo cáo vòng 2 của từng phần).

## 1. Bảng mạch

| Mạch | Tên trên trang tiêu đề | Loại | Chức năng | Đầu vào | Đầu ra | Đóng góp vào câu hỏi trung tâm | Mục ghi chú, `note-topic-id` | Trang tiêu đề | Số trang | Phút | Câu hỏi tập trung (NT13) / trang trả lời | Câu hỏi kiểm tra (NT33) / trang |
|---|---|---|---|---|---|---|---|---|---:|---:|---|---|
| 1 | (không có) | giới thiệu | khung NT11: luận điểm, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm có hình | kiến thức CTDL, toán rời rạc, xác suất | câu hỏi trung tâm với kho $10^6$ tài liệu, bốn câu hỏi con | đặt câu hỏi | mở đầu, Mục tiêu, Tiên quyết; topic-01 | — | 5 | 8 | "mất bao lâu?" (`s01-05`) / `s07-05` | — |
| 2 | Bài toán dữ liệu | khái niệm/mô hình (mạch khung) | đặc tả bài toán bằng ba thành phần; so sánh sáu bài toán trên kho web; quy mô kho véc-tơ | tệp siêu dữ liệu `(URL, size, date)` | Định nghĩa 01.1, $\mathrm{Out}(I)$, Định nghĩa 01.2 | biết đầu ra và ngân sách của bài toán trung tâm | §1; topic-02, 03 | `s02-00`, `#/2` | 9 | 14 | đặc tả phải ghi gì để loại cách nạp trọn (`s02-01`) / `s02-03`, `s02-04` | chương trình nào giải bài toán (`s02-04`) |
| 3 | Đo chi phí: khối, lượt quét và mô hình chi phí | chi phí (mạch khung) | đơn vị đếm khi dữ liệu trên đĩa; các đại lượng tài nguyên | ngân sách bằng lời của mạch 2 | $F$, $2F$, $2mF$ (Mệnh đề 01.5); Định nghĩa 01.7 | chọn đại lượng đo cho bài toán trung tâm: số lần so | §2; topic-04, 05 | `s03-00`, `#/3` | 7 | 13 | đọc hết tệp tốn bao nhiêu khối, bao lâu (`s03-01`) / `s03-03`, `s03-04` | ba lượt tốn bao nhiêu lần truyền (`s03-06`) |
| 4 | Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp | thuật toán (mười bước) | Jaccard, đặc tả $R$, XÉT-MỌI-CẶP, tính đúng, chi phí | mô hình chi phí (khối lượng tính toán) | Mệnh đề 01.12, 01.14; Ví dụ 01.6: 2,89–5,79 ngày | trả lời phần "xét mọi cặp" | §3; topic-06…09 | `s04-00`, `#/4` | 18 | 43 | độ đo gần trùng nào, thuật toán đúng nào, tốn bao nhiêu (câu nối trên `s04-01`, ba câu ở ghi chú diễn giả) / `s04-16` | $\tau=2/5$ có giữ cặp $(1,2)$ (`s04-17`) |
| 5 | Ứng viên và xác minh | thuật toán (cải tiến, vòng rút gọn mở rộng) | XÁC-MINH trên tập ứng viên $A$; điều kiện $R\subseteq A$; độ thu hồi | giới hạn $\binom N2$ vòng của mạch 4 | Mệnh đề 01.17; Định nghĩa 01.18 | điều kiện để xét ít cặp mà vẫn đủ $R$ | §4; topic-10, 11 | `s05-00`, `#/5` | 8 | 15 | tốn bao nhiêu, thiếu cặp nào, khi nào đủ $R$ (`s05-01`) / `s05-04`, `s05-05` | kiểm chính xác hơn có tìm lại $(2,4)$ (`s05-04`) |
| 6 | Các giới hạn khác và bản đồ học phần | hệ thống (mạch khung) | dòng dữ liệu (kèm cải tiến mẫu theo người dùng), nén, dữ liệu trên đĩa: mỗi giới hạn một ví dụ; bản đồ năm nhóm bài | Định nghĩa 01.7 | Ví dụ 01.8, Định nghĩa 01.19, 01.20, bản đồ 13 bài | đặt bài toán trung tâm trong học phần | §5; topic-12…15 | `s06-00`, `#/6` | 10 | 17 | mẫu cho tỷ lệ lặp bao nhiêu (`s06-01`) / `s06-02`, `s06-03`; nhóm bài nào xử lý mỗi giới hạn / `s06-08` | hai tỷ lệ khi $\mu_1=20$, $\mu_2=5$ (`s06-02`) |
| 7 | Tổng kết | tổng kết | hai bảng tổng kết, Bài tập 01.6, vấn đề trung tâm, tự kiểm tra, bài tập về nhà, tài liệu | mọi mạch | câu trả lời có điều kiện; cầu nối Bài 02 | trả lời câu hỏi trung tâm | Tóm tắt, Câu hỏi ôn cuối chương, tài liệu tham khảo; topic-18, 20 | `s07-00`, `#/7` | 9 | 10 | câu hỏi của `s01-05` / `s07-05` | `s07-06` (lời giải hiện dần) |
| 8 | Bài tập trên lớp | thực hành (recitation) | Bài tập 01.10, 01.11 | mô hình lưu trú (nhắc lại) | lời giải có cách kiểm khác | — | Đọc thêm (Định nghĩa 01.21 – Hệ quả 01.25); `exercises.md` | `s08-00`, `#/8` | 9 | 60 | — | mỗi bài một "Câu hỏi (Bài tập 01.k):" |

**Liên kết giữa các mạch** (câu nối trên mặt trang nội dung đầu của mạch nhận, NT13):

- Mạch 1 → 2: câu hỏi trung tâm cần đầu vào, đầu ra, giới hạn; `s02-01` đặt bài toán tổng byte và câu hỏi "đặc tả phải ghi gì". Mạch 2 đặt bài toán cặp gần trùng trong bảng so sánh (`s02-05`) và số nửa nghìn tỷ cặp (`s02-08`).
- Mạch 2 → 3: ngân sách mới nêu bằng lời; `s03-01` lấy lại tệp siêu dữ liệu, nay 1 TB, và hỏi đọc hết tốn bao nhiêu khối.
- Mạch 3 → 4: `s04-01` mở bằng "Đơn vị đếm đã có: số lần so; còn thiếu độ đo gần trùng". Đầu ra của mạch 4: cận dưới 2,89 ngày.
- Mạch 4 → 5: `s04-16` kết bằng "số vòng cố định, chỉ bớt cặp mới nhanh hơn"; `s05-01` mở bằng chính điều đó.
- Mạch 5 → 6: xét cặp chỉ chạm khối lượng tính toán; mỗi trang mở một giới hạn của mạch 6 có thẻ đại lượng trên hình ("lượt quét", "lưu trữ", "truyền khối").
- Mạch 6 → 7: bản đồ ghi đại lượng mỗi nhánh giữ; Tổng kết trả lời câu hỏi trung tâm có điều kiện và nối sang Bài 02 (`s07-07`).
- Mạch 7 → 8: recitation dùng mô hình lưu trú của phần Đọc thêm, nhắc lại ở `s08-01`.

## 2. Quy ước chung

- **Khung:** `lecture-template.html`, 1280 × 720, `<html lang="vi" data-lecture="01">`, lớp gốc `course-deck lecture-01`; không `<style>`, `style=""` chỉ cho hình (P7). `data-slide-id` dạng `lec01-sKK-mm`; trang tiêu đề mạch `lec01-sKK-00` với `id="mach-K"`, mạch $K$ mở ở `#/K`. Chân trang: "Giải thuật nền tảng của Khoa học dữ liệu · Học kỳ 1, 2026–2027 · Bài 01". Tiêu đề trang ≤ 16 âm tiết (TITLE16).
- **Trang tiêu đề mạch (NT-DSFA-17, NT12):** `div.strand-title-body` > `h2` (`span.strand-number` "K." + tên mạch) + `p.strand-keys` (≤ 5 cụm danh từ bằng lời, không công thức, ngăn bằng " · "); không `p.strand-lead`. Ghi chú diễn giả 40–100 âm tiết: kết quả kế thừa, ý cốt lõi, kết quả trao đi.
- **Hộp câu hỏi (PARA2, LINE20):** "Câu hỏi:" và đề đặt trong `div.box.question-box`, ≤ 2 câu, mỗi câu ≤ 20 đơn vị, ≤ 1 hộp mỗi trang; phương án A/B/C/D thành danh sách `ul` (≤ 4 mục); "Lời giải:" là một `<p>` riêng, một câu. Trang bài tập ghi "**Câu hỏi (Bài tập 01.k):**".
- **Fragment:**
  - trang ▶ (`data-handrun="true"`): mỗi fragment là một bước, gọi bằng nhãn bước in nghiêng của ghi chú; phần đổi ở bước đó tô bằng viền đậm hay nền nhạt kèm nhãn chữ;
  - fragment chỉ thêm (không `fade-out`, không `current-visible`); khi hiện hết, trang đủ mọi bước (NT23), ảnh chụp `Reveal.slide(h, v, 99)` là bản đầy đủ;
  - hàng bảng dùng `<tr class="fragment" data-fragment-index="k">` (hay `td.fragment` khi một hàng gồm hai bước); hình dùng `figure.handrun-stack` (lớp có sẵn từ Bài 12): `<img>` lớp 0 (`role="img"`, `alt` mô tả trạng thái cuối) và các lớp `-run-k.svg` trong suốt cùng `viewBox`, lớp `fragment`, cùng `data-fragment-index` với hàng bảng tương ứng, `alt=""`, `aria-hidden="true"`;
  - trang ▶ có hình và bảng dùng `div.ex-grid2` (hình trái, bảng phải).
- **Số đếm (NT17), theo `deck_lint.py`:** token ngoài KaTeX có chữ hay số, cộng 1 mỗi `$…$`, cộng đủ âm tiết của nhãn SVG dài hơn 5 âm tiết; trong ô bảng chỉ tính từ có chữ cái; tiêu đề, công thức hiển thị, `<pre>`, ghi chú diễn giả không tính. Trần 40 (trang chữ), 30 (trang có hình; nhắm 20), 50 (trang "Tính đúng: …", NT-DSFA-16 (c), ngoại lệ `SYLL40` khi > 40), 60 (tiêu đề khớp `CAP60_TITLE`: "Mục tiêu học tập", "Nội dung", "Bảng tổng kết", "Bảng tổng kết (tiếp)", "So sánh…", "Tài liệu tham khảo"; trang có tiêu đề bắt đầu "Bài tập" mà mặt trang không có "Lời giải:"). Trang ▶ đếm khi mọi fragment đã hiện. Số ở mục 6 là số của bộ đếm mô phỏng (mục 10; không đếm nhãn hình, vì mọi nhãn ≤ 5 âm tiết); người viết deck đo lại bằng `deck_lint.py`.
- **Mật độ trang listing** (NT-DSFA-14): chữ trong `<pre>` không tính NT17; mỗi thủ tục ≤ 20 dòng; listing một cột, mỗi dòng ≤ 56 ký tự kể chú thích; không thu cỡ chữ. Listing đặt trong `<pre class="ex-code"><code class="language-plaintext" data-trim>`; chỉ số ngoài KaTeX dùng chữ chỉ số Unicode (`Cᵢ`, `Cⱼ`, `C_N` viết `C<sub>N</sub>`). Người viết deck chụp 1600×900 để xác nhận không dòng nào xuống dòng.
- **Ghi chú diễn giả (NT22):** 40–150 âm tiết, tới khoảng 250 cho tính đúng và lời giải; không "chúng ta", "ta thấy", "rõ ràng", "mạch này", "minh họa", "Bước k", không mã trang; kết bằng `<p class="note-source"><strong>Nguồn:</strong> ghi chú bài giảng Bài 01, §k (…); …</p>`. Tóm tắt ghi chú diễn giả ở mục 6 gọi trang bằng tiêu đề, không bằng mã; người viết deck không chép mã trang nào vào `<aside>`. Ghi chú diễn giả không gửi người rà, nên ý cần cho câu hỏi của mạch nằm trên mặt trang. Recitation: chỉ gợi ý, lời giải, lỗi hay gặp, nguồn sách (NT-DSFA-12); không tiêu chí chấm.
- **Văn phong mặt trang:** nhãn được phép theo lint: `Định nghĩa.`, `Mệnh đề.`, `Bổ đề.`, `Trực quan.`, `Đầu vào:`, `Đầu ra:`, `Mô hình:`, `Giả thiết:`, `Kết luận:`, `Bất biến:`, `Điều kiện dừng:`, `Câu hỏi:`, `Gợi ý:`, `Lời giải:`, `Nhắc lại:`, `Ký hiệu:`, `Diễn giải:`, `Trường hợp biên:`, `Cách khác:`. Không nhãn tự đặt ("Cần:", "Sửa:", "Phi ví dụ:", "Kết quả:", "Thời gian:", "Đối chiếu:"): bước kiểm tra lại của ghi chú viết thành "**Cách khác:** …", thành công thức hay câu thường. Dấu thập phân phẩy (`0{,}01`, "2,89"); "véc-tơ", "Ký hiệu", "phân phối", "kết nối"; "shingle" giữ nguyên, lần đầu "shingle (đoạn ký tự liên tiếp)" ở `s01-05` (Q5). Không "→" nối hai cụm chữ (NT18); không câu ≥ 8 từ chép nguyên ghi chú (NOTECOPY) hay ghi chú diễn giả (DUPNOTE); công thức trong dòng có từ hai quan hệ trở lên chuyển thành công thức hiển thị (INLINEREL); không tiếng Việt trong `\text{}`; không mẫu "Muốn …, phải".
- **Dữ liệu chạy suốt (VP-DSFA-6):** "bốn tập" $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$, $C_3=C_1$, $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$, $\tau=1/2$ ($a=1$, $c=2$); "ba tập" là $C_1,C_2,C_3$; "kho một triệu tài liệu" $N=10^6$, $L=500$, $10^9$ lần so mỗi giây; "tệp 1 TB" $F=15\,258\,790$. Tên phần tử viết `\mathrm`.
- **Bảng màu (NT32):** mục 0, điểm 15; lớp `term-a`…`term-d` trong hình trùng macro trên trang.

## 3. Thuật ngữ và ký hiệu (VP-DSFA-10, NT9, NT32)

| Tiếng Việt (mặt trang) | Tiếng Anh (lần đầu, trong ngoặc) | Trang đầu tiên | Ký hiệu, màu |
|---|---|---|---|
| shingle (đoạn ký tự liên tiếp) | shingle (giữ, Q5) | `s01-05` | $C_i$ |
| ngưỡng | — | `s01-02` (dòng "Ký hiệu:") | $\tau$; $\tau=a/c$ từ `s04-06` |
| mô hình RAM | random-access machine (tên đầy đủ ở ghi chú diễn giả; RAM là viết tắt chuẩn) | `s01-02` | |
| bất biến vòng lặp | loop invariant | `s01-02` | $\mathcal O_\ell$, $\mathcal S_\ell$ |
| bài toán dữ liệu | data problem | `s02-03` | |
| thể hiện | instance | `s02-03` | $I\in\mathcal I$ |
| ngân sách tài nguyên | resource budget | `s02-03` | |
| quan hệ đầu vào–đầu ra | — | `s02-00` (cụm khóa); trên `s02-03` viết bằng ký hiệu $\mathrm{Out}(I)$ | $\mathrm{Out}(I)$ |
| $k$ hàng xóm gần nhất | $k$ nearest neighbors | `s02-06` | $\mathcal N_k(\mathbf y)$ |
| khối; lần truyền khối | block; block transfer | `s03-01` (khối), `s03-02` | $F$, $M$ (hình `s03-01`, định nghĩa `s03-02`) |
| lượt quét | pass | `s03-02` | $m$ |
| mô hình chi phí | cost model | `s03-05` | |
| bộ nhớ làm việc; dung lượng lưu trữ; độ trễ truy vấn | working memory; storage; latency | `s03-05` (dòng nhãn riêng trong hình) | |
| độ tương đồng Jaccard | Jaccard similarity | `s04-02` | $\mathrm{SIM}$; $\tA{\lvert C\cap C'\rvert}$, $\tB{\lvert C\cup C'\rvert}$ |
| tập kết quả | — | `s04-03` | $\tD{R}$ |
| trang gương | mirror pages | `s04-05` | |
| thủ tục trộn | merge procedure | `s04-07` | $\tA{\gamma}$; con trỏ $p$, $q$ |
| cặp ứng viên; xác minh | candidate pair; verification | `s05-01` | $\tC{A}$; $\widehat R$ |
| ứng viên giả; cặp bỏ sót | false positive; false negative | `s05-03` (dòng nhãn riêng trong hình) | |
| độ thu hồi; độ thu hồi tại $k$ | recall; recall@k | `s05-06` | $\widehat{\mathcal N}_k(\mathbf y)$ |
| dòng dữ liệu | data stream | `s06-01` | $\mu_1$, $\mu_2$ |
| bộ nén; không mất thông tin; có mất thông tin | compressor; lossless; lossy | `s06-04` | $\mathrm{enc}$, $\mathrm{dec}$ |
| hàm băm; thùng; chỉ mục băm | hash function; bucket; hash index | `s06-06` | $h$, $B$ |
| mô hình nền | null model | `s08-06` | |

Ký hiệu chỉ trong recitation: $P$, $T$, $H$, $q$, $p$, $X$, $Y$ (Định nghĩa 01.21–01.22). Không ký hiệu nào trên deck ngoài bảng ký hiệu của ghi chú; con trỏ $p$, $q$ của listing là tên biến, không trùng $p$ của recitation vì hai phần cách nhau bằng trang tiêu đề mạch 8 và trang "Nhắc lại:".

## 4. Listing, công thức trung tâm, kết quả chính

**Listing (NT-DSFA-14 bước 6; quy tắc "Mật độ trang listing").**

| Trang | Nội dung | Dòng | Dòng dài nhất (ký tự) | Hàm `fold` của ghi chú |
|---|---|---:|---:|---|
| `s04-08` | XÉT-MỌI-CẶP (7 dòng), dòng trống, ĐẠT-NGƯỠNG (2 dòng) | 10 | 55 | `xet_moi_cap`, `dat_nguong` |
| `s04-09` | TRỘN-ĐẾM-GIAO (9 dòng) | 9 | 53 | `tron_dem_giao` |
| `s05-02` | XÁC-MINH (5 dòng) | 5 | 53 | `xac_minh` |

**Công thức trung tâm (NT31, NT32).**

| Công thức | Trang | Chú giải (`.formula-legend`) | Dòng thay số | Trực quan |
|---|---|---|---|---|
| $\mathrm{SIM}(C,C')=\tA{\lvert C\cap C'\rvert}/\tB{\lvert C\cup C'\rvert}$ | `s04-02` | (1) số shingle chung · (2) số shingle của hợp | $\mathrm{SIM}(C_1,C_2)=3/8$ | $C=C'$ cho 1; hai tập rời nhau cho 0 |
| $\tD R=\{\underbrace{(i,j):1\le i<j\le N}_{(1)},\ \underbrace{\mathrm{SIM}(C_i,C_j)\ge\tau}_{(2)}\}$ | `s04-03` | (1) mỗi cặp một lần · (2) đạt ngưỡng, kể cả bằng | bốn tập: $R=\{(1,3),(2,4)\}$ (`s04-04`, trang kế) | $\tau=0$: mọi cặp; $\tau=1$: cặp trùng hệt |
| $2mF$ | `s03-04` | (1) đọc và ghi · (2) số lượt · (3) khối mỗi lượt | $m=1$, tệp 1 TB: $2F=30\,517\,580$ | mỗi khối vào một lần, ra một lần (hình đếm theo lượt) |
| $\binom N2\cdot\min(\lvert C_i\rvert,\lvert C_j\rvert)\le$ số lần so $\le\binom N2\cdot2L$ | `s04-16` | (1) số vòng · (2) ít nhất mỗi vòng · (3) nhiều nhất mỗi vòng | $N=10^6$, $L=500$: $2{,}5\times10^{14}$ đến $5\times10^{14}$ | cận dưới đã gần ba ngày; số vòng cố định |
| $2L\lvert\tC A\rvert<\binom N2$ | `s05-05` | (1) xác minh, nhiều nhất · (2) xét mọi cặp, ít nhất | bốn tập: 12 so với 39 lần so (`s05-03`) | (bảng chi phí ngay trên) |
| độ thu hồi $\lvert\widehat R\cap\tD R\rvert/\lvert\tD R\rvert$ | `s05-06` | (1) cặp đúng tìm được · (2) mọi cặp đúng | $A=\{(1,2),(1,3)\}$: $1/2$ | $\tD R\subseteq\tC A$ cho 1 |

**Kết quả chính trên deck** (NT6: kết quả chính có lập luận trên mặt trang; kết quả phụ có một dòng lý do hay ghi lý do ở đây).

| Kết quả của ghi chú | Chính / phụ | Trang | Dạng trên mặt trang |
|---|---|---|---|
| Định nghĩa 01.1, 01.2 | chính / phụ | `s02-03`, `s02-06` | danh sách ba thành phần; định nghĩa kèm hình phá hòa |
| Định nghĩa 01.4, Mệnh đề 01.5 | phụ | `s03-02`, `s03-04` | bảng khái niệm; công thức $2mF$ có chú giải; hình đếm theo lượt là phép đếm của chứng minh |
| Định nghĩa 01.7 | phụ | `s03-05` | hình bảy đại lượng, mỗi ô tên, đơn vị, ví dụ |
| Định nghĩa 01.8, 01.9 | chính | `s04-02`, `s04-03` | công thức có chú giải; Đầu vào/Đầu ra/Mô hình |
| Mệnh đề 01.10 | phụ | `s04-06` | bảng Tính chất / Vì sao / Dùng để (cột "Vì sao" là chứng minh một dòng) |
| Thuật toán 01.11 | chính | `s04-08`, `s04-09` | hai listing một cột |
| Bổ đề 01.13, Mệnh đề 01.12 | chính | `s04-13`, `s04-14` | Tính đúng: bất biến, khởi tạo, duy trì, kết thúc |
| Mệnh đề 01.14 | chính | `s04-15` | bảng NT-DSFA-3 và phát biểu tốt nhất, xấu nhất, bộ nhớ |
| Thuật toán 01.16, Mệnh đề 01.17 | chính | `s05-02`, `s05-04` | listing; ba kết luận và một dòng lý do |
| Định nghĩa 01.18 | phụ | `s05-06` | công thức có chú giải, thay số, recall@k |
| Định nghĩa 01.19, 01.20 | phụ | `s06-04`, `s06-06` | danh sách; định nghĩa và lý do đúng |
| Định nghĩa 01.21, Mệnh đề 01.23, Hệ quả 01.25 | (đọc thêm) | `s08-01` | "Nhắc lại:" (chỉ recitation) |

## 5. Kế hoạch hình (NT25, NT29, NT30)

Mọi hình mới vẽ bằng script trong `../tools/courses/ds-foundation-algorithms/2627-1/img/lec-01/` (một tệp `generate_slide_svg.py` mới), ghi vào `2627-1/img/lec-01/`. Mỗi `<svg>` có `role="img"`, `<title>`, `<desc>`; `<img alt>` của deck lấy theo `<desc>`. Quy tắc nhãn (quy tắc 7 của điều phối viên):

- mỗi dòng nhãn là một `<text>` riêng, ≤ 5 âm tiết; hai dòng kế nhau trong cùng ô lệch x hơn 2 hoặc cách nhau hơn 1,5 lần cỡ chữ (cỡ 20 thì bước dòng ≥ 32), để `svg_labels` của lint đo từng dòng; người vẽ chạy `svg_labels` trên mỗi tệp và ghi số nhãn > 5 âm tiết (phải bằng 0) vào nhật ký;
- cỡ chữ đo ở 1600×900 khoảng 20 px trở lên (bài học Bài 12–13); hình rộng tối đa bằng nửa khung khi đứng cạnh bảng (`ex-grid2`), để chữ ở 390 px không nhỏ hơn hình cùng loại của Bài 11–13;
- số lấy từ ghi chú hay suy trực tiếp từ dữ kiện của ghi chú (ghi rõ phép suy trong cột Nội dung); không giá trị tự đặt (NT25);
- phần đổi tô bằng viền đậm hay nền nhạt kèm nhãn chữ, không chỉ bằng màu; lớp màu `term-a`…`term-d` trùng macro trên trang.

| Tệp | Trang | Trạng thái | Nội dung (nhãn ≤ 5 âm tiết; phần tô; câu khẳng định trên mặt trang) |
|---|---|---|---|
| `van-de-trung-tam-slide.svg` | `s01-05` | mới, vẽ lại vòng 2 | hai hàng. **Hàng trên, ô 1 (khoảng 40 %):** hai biểu tượng trang "trang gốc", "bản sao", dấu ≈; dưới mỗi trang một hàng 6 thẻ shingle, các thẻ chung nền `term-a`, nhãn "shingle chung" chỉ vào thẻ tô (không ghi tỷ số); bên phải khung "kết quả tìm" ba dòng, hai dòng cùng trang viền đậm, nhãn "kết quả lặp". **Hàng trên, ô 2:** lưới tam giác 4 × 4, sáu ô, nhãn "4 tài liệu", dưới lưới "4·3/2 = 6" (công thức đếm cặp của trang tiên quyết); mũi tên sang tam giác lớn tô mờ "N = 10⁶", "? cặp", "không theo tỷ lệ". **Hàng dưới, phép tính:** ô đầu "đặc tả ghi gì?" (mạch 2), rồi [? cặp] × [lần so mỗi cặp] ÷ [10⁹ so/giây] = [mất bao lâu?]; thẻ mạch dưới từng thừa số: "? cặp" (mạch 2), "lần so mỗi cặp" (mạch 3, 4; thẻ con "≤ 500 shingle"), "mất bao lâu?" (mạch 7, viền đậm); dưới ô cuối ba thẻ chọn "giờ?", "ngày?", "năm?". Ô "bớt cặp được không?" (mạch 5) là mũi tên cong chĩa vào thừa số "? cặp", nhãn "làm nhỏ thừa số". Thẻ "≤ 500 shingle" và "10⁹ so/giây" là phần giới hạn. Nhãn cỡ 20, bước dòng ≥ 32 |
| `kho-nhat-ky-slide.svg` | `s02-01` | mới (vẽ lại `kho-nhat-ky-bo-nho.svg`) | trái: tệp trên đĩa nhiều phần, nhãn "tệp trên đĩa"; phải: khung "bộ nhớ chính"; dưới tệp "hàng tỷ dòng"; mũi tên "nạp trọn" bị chặn, dấu ✗, nhãn "tệp > bộ nhớ", dòng dưới riêng "đúng tổng," / "không vừa"; mũi tên "đọc tuần tự" đi qua, dấu ✓; trong khung bộ nhớ ô nhỏ "bảng tổng" viền đậm, nhãn "một ô mỗi máy", dòng dưới riêng "bảng phải vừa" viền gạch nhạt (vòng 2) |
| `knn-pha-hoa-slide.svg` | `s02-06` | mới | trục "khoảng cách tới y" 0–4, điểm $\mathbf y$ ở 0; dưới cặp hòa ở 3 nhãn "bỏ luật:" / "hai đáp án" (vòng 2: $\{2,4,1\}$ và $\{2,4,3\}$ đều là ba điểm gần nhất, nên $\mathrm{Out}(I)$ là một tập); điểm $\mathbf x_2$ tại 1, $\mathbf x_4$ tại 2, $\mathbf x_1$ và $\mathbf x_3$ chồng nhau tại 3; nhãn "hòa: chỉ số nhỏ trước", $\mathbf x_1$ viền đậm; ngoặc dưới trục "N₂ = {2, 4}", "N₃ = {2, 4, 1}" (câu hỏi tự kiểm tra 2 của §1) |
| `truy-hoi-vec-to-slide.svg` | `s02-07` | mới (vẽ lại `ung-dung-truy-hoi-vec-to.svg`, rộng ≤ 640) | véc-tơ "truy vấn y" nối tới cột các đoạn "x₁ … xₙ", nhãn "tính mọi khoảng cách", "đọc 3072 số"; hộp "k gần nhất"; vòng mũi tên "truy vấn sau: lặp lại" viền đậm; vòng 2: tiêu đề cột "kho truy hồi", thẻ "lưu trữ:" / "122,88 TB"; cạnh vòng lặp thẻ "phép tính" / "mỗi truy vấn" viền đậm, khớp ô ✗ của bảng so sánh |
| `dia-khoi-slide.svg` | `s03-01` | mới | trái: dải dài ô nhỏ "tệp 1 TB", ngoặc "F khối", một ô phóng to "1 khối: 65 536 byte", ô cuối tô nửa "khối cuối chưa đầy"; phải: hộp nhỏ "bộ nhớ 1 GB", dưới hộp "M khối", thước "≈ 1/1000 tệp"; giữa: mũi tên mang một ô "1 lần truyền", dưới mũi tên "truy cập: 10 ms", "truyền: 10⁸ byte/s"; góc dưới hai thanh "đọc 1 từ" (vạch ngắn) và "đọc 1 khối" (thanh dài, nhãn "chậm ≥ 10⁵ lần") |
| `doc-tep-1tb-slide.svg` | `s03-03` | mới | hai thanh ngang cùng thang thời gian: "đọc liền: 2,78 giờ" (một khối liền, nhãn đầu "1 lần truy cập"), "từng khối: 1,77 ngày" (chuỗi vạch ngắn cách đều, mỗi vạch một lần truy cập 10 ms, nhãn đầu "F lần truy cập"); ngoặc "cùng F khối" bao hai thanh; nhãn "≈ 15 lần" giữa hai đầu thanh, cạnh đó hai dòng riêng "mô hình: đếm khối", "không đếm giây" (Nhận xét 01.6); thanh từng khối viền đậm |
| `dem-luot-quet-slide.svg` | `s03-04` | mới | ba hàng "lượt 1", "lượt 2", "lượt m"; mỗi hàng: dải "tệp vào: F khối", mũi tên xuống hộp "bộ nhớ" (nhãn "đầu lượt: rỗng"), mũi tên ra dải "tệp ra: F khối"; cột phải "F + F = 2F"; ngoặc dưới ba hàng "m lượt: 2mF"; ô phụ viền gạch ở rìa phải: hộp bộ nhớ giữ vài khối, "giữ sẵn M khối", "bớt ≤ M lần đọc" (trường hợp bỏ giả thiết, câu hỏi tự kiểm tra 1 của §2). Vòng 2: cạnh "tệp vào" của lượt 1 "chỉ đọc: F"; đầu ô viền gạch "bỏ giả thiết", mũi tên cong từ bộ nhớ cuối lượt 1 xuống đầu lượt 2, nhãn "khối vừa ghi", "dùng trước"; dòng "M ≈ F/1000" (bộ nhớ 1 GB là một phần nghìn tệp, §2.1); dưới ngoặc "m lượt: 2mF" nhãn "tỷ lệ với m"; góc hình thẻ "Bài 13:" / "sắp xếp ngoài" |
| `mo-hinh-chi-phi-slide.svg` | `s03-05` | mới (bảng Định nghĩa 01.7 thành hình) | bảy ô xếp 4 + 3; mỗi ô các dòng nhãn riêng: tên / (tên tiếng Anh, chỉ ba ô) / đơn vị / ví dụ. "khối lượng tính toán" / "số phép so" / "10¹⁰ khoảng cách" (thẻ "Ví dụ 01.2"); "bộ nhớ làm việc" / "(working memory)" / "giữ cùng lúc" / "bảng tổng" (thẻ "Ví dụ 01.1"); "đọc ghi, lượt quét" / "số lần truyền khối" / "F mỗi lượt" (thẻ "Ví dụ 01.3"); "dữ liệu mạng" / "byte giữa các máy" / "đếm từ"; "dung lượng lưu trữ" / "(storage)" / "byte đã lưu" / "122,88 TB"; "độ trễ truy vấn" / "(latency)" / "giây mỗi truy vấn" / "quét cả kho"; "chất lượng" / "lệch so đặc tả" / "thiếu hàng xóm". Ô "khối lượng tính toán" viền đậm, nhãn "bài toán trung tâm". Dưới hình nhãn "không cộng hai ô". Vòng 2: dòng trên cùng hai nhãn "ba ví dụ", "ba đại lượng"; ba ô đã có ví dụ (khối lượng tính toán, bộ nhớ làm việc, đọc ghi) xếp hàng trên, nền nhạt; bốn ô còn lại xếp hàng dưới, màu xám, góc mỗi ô thẻ số bài khớp bản đồ học phần; ô trung tâm: đơn vị "số phép toán" / "cơ bản", hai dòng ví dụ riêng "Ví dụ 01.2:" / "10¹⁰ khoảng cách" và "trung tâm:" / "5×10¹¹ cặp" / "mỗi cặp:" / "nhiều lần so"; dưới ô trung tâm "kho trong" / "bộ nhớ" (giới hạn của §3.1); mũi tên mảnh từ ô "đọc ghi" sang ô trung tâm, nhãn "đọc kho:" / "1 lượt"; ô "đọc ghi" đổi ví dụ thành "trang trước: 2mF" |
| `jaccard-slide.svg` | `s04-01` | mới (vẽ lại `danh-gia-jaccard-c.svg`) | hai vòng $C_1$ (a, f), phần chung (c, d, g, nền `term-a`), $C_2$ (b, e, h); khung bao cả hai vòng viền `term-b`; nhãn "giao: 3" (`term-a`), "hợp: 8" (`term-b`), "cùng giao, hợp lớn: ít giống" |
| `y-tuong-xet-cap-slide.svg` | `s04-07` | mới (H3) | trái: lưới tam giác trên 4 × 4, sáu ô $(i,j)$, $i<j$, đánh số thứ tự xét 1–6, nhãn "hàng i", "cột j"; ô (1,2) viền đậm, đường nối sang phải. Phải: C₁ = a c d f g, C₂ = b c d e g h ở trạng thái lần so 1 ($p$ ở a, $q$ ở b); ngoặc xám trên b…h nhãn "đều > a"; mũi tên luật "a < b: tiến p", "bằng: γ + 1", "hết: dừng" |
| `tron-dem-giao-slide.svg`, `tron-dem-giao-run-1.svg` … `-run-7.svg` | `s04-10` ▶ | mới (H1; vẽ lại `tron-dem-giao.svg`) | lớp 0: trục chữ a…h; hàng trên C₁ = a c d f g, hàng dưới C₂ = b c d e g h, mỗi phần tử đúng cột chữ của nó, ô trống chỗ không có phần tử; tam giác $p$ dưới a, $q$ trên b. Lớp $k$ ($k=1..7$): đoạn nối hai ô được so ở lần so $k$, số $k$; hai tam giác dời tới vị trí mới. Lớp 3, 4, 7: cột c, d, g nền `term-a`, nhãn "γ = 1", "γ = 2", "γ = 3". Lớp 7: "C₁ hết", ô h xám "h: không so". Mỗi lớp cùng `data-fragment-index` với hàng $k$ của bảng; `alt` mô tả trạng thái cuối |
| `xet-cap-ba-tap-slide.svg`, `xet-cap-ba-tap-run-1.svg` … `-run-3.svg` | `s04-11` ▶ | mới (H2) | lớp 0: lưới tam giác trên 3 × 3, ba ô (1,2), (1,3), (2,3) đánh số 1–3 theo thứ tự xét, "hàng i", "cột j". Lớp ℓ: ô thứ ℓ nền nhạt, nhãn "đã xét", ghi "γ 3; hợp 8", "γ 5; hợp 5", "γ 3; hợp 8". Lớp 2: ô (1,3) viền đậm `term-d`, "đã xuất". Lớp 3: ngoặc dưới các ô đã xét "S₃", nhãn "O₃ = R ∩ S₃". Cùng chỉ số fragment với hàng vòng 1–3 của bảng |
| `loc-xac-minh-slide.svg` | `s05-01` | mới | ba khối từ trái sang phải: "mọi cặp" / "5×10¹¹ cặp" (khung xám, nhãn "≥ 2,89 ngày"); mũi tên "bộ lọc rẻ" / "Bài 05–06"; khối "tập A nhỏ" viền `term-c`; mũi tên "xác minh"; khối "R̂: đầu ra". Dưới khối đầu: "bốn tập: 39 lần so". Vòng 2: dưới khối "mọi cặp" hai dòng "mỗi cặp ≥ 1 so", "số cặp cố định"; dưới mũi tên bộ lọc "có thể sót" viền gạch; dưới "tập A nhỏ" "bốn tập: 2 cặp"; dưới "R̂" "bốn tập: 12 so" |
| `luoi-xac-minh-slide.svg`, `luoi-xac-minh-run-1.svg` … `-run-5.svg` | `s05-03` ▶ | mới (vẽ lại `ung-vien-xac-minh.svg` theo lưới tam giác) | lớp 0: lưới tam giác trên 4 × 4 như `s04-07`; mỗi ô ghi cặp, SIM và số lần so nhỏ, xám: (1,2) "3/8 · 7", (1,3) "1 · 5", (1,4) "1/4 · 7", (2,3) "3/8 · 7", (2,4) "5/6 · 6", (3,4) "1/4 · 7"; dưới lưới "mọi cặp: 39 lần so"; vòng $A$ (`term-c`) bao (1,2), (1,3); hộp "R̂:" rỗng bên phải. Lớp 1: ô (1,2) viền đậm, "γ = 3, 7 lần so". Lớp 2: (1,2) "loại", nhãn "ứng viên giả", dòng dưới riêng "(false positive)". Lớp 3: ô (1,3) viền đậm, "γ = 5, 5 lần so". Lớp 4: hộp R̂ nhận (1,3). Lớp 5: vòng $R$ (`term-d`) bao (1,3), (2,4); (2,4) nhãn "bỏ sót", dòng dưới riêng "(false negative)"; bốn ô ngoài $A$: số xám gạch ngang, cạnh bên "0" viền đậm. Vòng 2: góc lưới ô mẫu "SIM · lần so"; cạnh "mọi cặp: 39 lần so" dòng riêng "số xám: nếu xét hết"; lớp 2 cạnh "loại" nhãn "3/8 < 1/2"; lớp 4 cạnh (1,3) "1 ≥ 1/2"; lớp 5 ô (2,4) "5/6 ≥ 1/2" |
| `mau-truy-van-slide.svg` | `s06-01` | mới (cây bốn lá) | trái: cây hai tầng cho một truy vấn lặp: "lần 1" chia "giữ 1/10", "bỏ 9/10"; "lần 2" chia tương tự; bốn lá "cả hai: 1/100", "chỉ lần 1: 9/100", "chỉ lần 2: 9/100", "không còn: 81/100"; ngoặc gom hai lá giữa "giữ một: 18/100", "lặp thành đơn" (viền đậm). Phải: nhánh đơn của truy vấn một lần "đơn, giữ: 1/10". Góc trên thẻ hai dòng "trước: tính toán" (xám), "nay: lượt quét" (viền đậm). Vòng 2: đầu hình nhãn "một người dùng"; gốc cây lặp "μ₂ truy vấn lặp", gốc nhánh đơn "μ₁ truy vấn đơn"; lá "cả hai" cùng lớp màu với ô $\mu_2/100$ của trang kế, ngoặc 18/100 và nhánh đơn cùng lớp màu với ô $\mu_1/10+18\mu_2/100$, luôn kèm nhãn chữ |
| `mau-nguoi-dung-slide.svg` | `s06-03` | mới | hai dải cùng 12 bản ghi của ba người U1, U2, U3, mỗi người một truy vấn lặp "q" (nền nhạt). Dải trên "theo bản ghi": ô giữ rải rác (viền đậm, dấu ✓); cặp q của U2 còn một ô, "lặp thành đơn". Dải dưới "theo người dùng": mọi ô của U2 giữ, U1, U3 bỏ hết; cặp q của U2 còn nguyên, "lặp vẫn là lặp". Góc dưới "Bài 08: mẫu theo khóa". Vòng 2: giữa dòng bản ghi và dải dưới một hộp lọc "người đã chọn?", hai lối ra "có: giữ" (✓), "không: bỏ" (✗); bên trái hộp ô nhỏ "đã chọn: U2"; dưới dải dưới "một lượt đọc" |
| `nen-van-ban-slide.svg` | `s06-05` | mới (vẽ lại `ung-dung-nen-van-ban.svg`) | hàng 1: 13 ô `a a b a a c a b c a b c b` chia sáu cụm bằng vạch dọc, số cụm 1–6: a, ab, aa, c, abc, abcb (phép chia suy từ sáu cặp của Ví dụ 01.9). Hàng 2: dưới mỗi cụm cặp của nó (0,a), (1,b), (1,a), (0,c), (2,c), (5,b). Mũi tên cong: cặp 2, 3 về cụm 1; cặp 5 về cụm 2; cặp 6 về cụm 5 (viền đậm, "dùng lại abc"). Phải: bảng nhỏ "cụm đã gặp" bảy dòng `0: rỗng`, `1: a` … `6: abcb`. Dưới: "6 cặp, 13 ký tự", "dec(enc(x)) = x". Vòng 2: số ①–⑥ trên ô cặp và mũi tên theo thứ tự đọc; dưới hàng cụm nhãn "cụm cũ" / "+ 1 ký tự"; dải nhỏ ở đáy cho phi ví dụ: 13 ô, ba ô `abc` ở vị trí 10–12 gạch chéo, mũi tên sang dải 10 ô `aabaacabcb`, nhãn "chèn lại ở đâu?", "dec(enc(x)) ≠ x". Góc trên thẻ "đại lượng: lưu trữ" |
| `chi-muc-bam-slide.svg` | `s06-07` | mới | bốn bước đánh số: (1) "tính h(v)", dưới hộp h "0 khối"; (2) "đọc thùng 17", "1 khối"; (3) "so khóa", thùng có hai cặp, một khớp (viền đậm), một "khóa khác: loại"; (4) "đọc bản ghi", "1 khối". Dưới bước 1 "đầu thùng:" / "bộ nhớ", dưới bước 2 "thùng: 1 khối"; góc thùng "thùng đông: chậm" (vòng 2). Dưới: hai thanh "quét: 5000 khối" (dài), "tra: 2 khối" (vạch bề rộng tối thiểu, viền đậm), dấu ngắt "không theo tỷ lệ". Góc trên thẻ "đại lượng: truyền khối" |
| `ban-do-hoc-phan-slide.svg` | `s06-08` | mới (vẽ lại `ban-do-hoc-phan.svg`) | gốc "Bài 01", năm cột nhánh; mỗi cột năm dòng nhãn riêng (bước dòng > 1,5 cỡ chữ): tên / số bài / "giữ: …" / ý tưởng / "nền: …". Nhánh 1 "phân tán, xếp hạng" / "02 · 03 · 04" / "giữ: mạng, lưu trữ" / "gom theo khóa" / "nền: đồ thị, ma trận"; nhánh 2 "tương đồng, hàng xóm" / "05 · 06 · 07" / "giữ: tính toán, độ trễ" / "dãy ngắn, băm" / "nền: xác suất, véc-tơ"; nhánh 3 "dòng dữ liệu" / "08 · 09" / "giữ: lượt quét" / "đọc một lần" / "nền: xác suất, kỳ vọng"; nhánh 4 "nén dữ liệu" / "10 · 11" / "giữ: lưu trữ" / "mã ngắn" / "nền: cây, chuỗi, từ điển"; nhánh 5 "lưu trữ, chỉ mục" / "12 · 13" / "giữ: truyền khối" / "đọc ít khối" / "nền: khối, cây, băm". Nhánh 2 viền đậm, nhãn "tạo tập A"; thẻ "giữ" của nhánh 3–5 viền đậm, nhãn "vừa học". Đại lượng "giữ" lấy từ dòng nghiêng của hình ghi chú, kiến thức nền từ năm ý tưởng nhóm của §5.4 |
| `xac-minh-bo-sot-slide.svg` | `s07-04` | mới (trạng thái cuối của `luoi-xac-minh-*` gộp một tệp) | lưới sáu ô; vòng $A$ (`term-c`) bao (1,2), (1,3); vòng $R$ (`term-d`) bao (1,3), (2,4); (1,3) "đầu ra"; (1,2) "bị loại"; (2,4) "bỏ sót" viền đậm; trong ô (1,2) "3/8 < 1/2", trong ô (1,3) "SIM = 1"; góc trên "12 lần so", dòng dưới "cả lưới: 39"; cạnh vòng $R$ "thu hồi: 1/2"; góc dưới "bộ lọc: Bài 05–06" (vòng 2: số SIM, số lần so, độ thu hồi của Ví dụ 01.7) |
| `tong-ket-slide.svg` | `s07-05` | mới, vẽ lại vòng 2 | **hàng trên:** phép tính cùng hình dạng với hàng dưới của `van-de-trung-tam-slide.svg`, số đã điền: [5×10¹¹ cặp] × [500–1000 so] ÷ [10⁹ so/giây] = [2,89–5,79 ngày]; mũi tên cong "bớt cặp" chỉ vào thừa số cặp, nối xuống hàng xác minh. **Ô trái** "cùng kho, cùng máy": nhãn "mỗi tập: đúng 500", "10⁹ so/giây"; trục ngày 0–6; hàng "xét mọi cặp": thanh 0–5,79, đoạn 0–2,89 nền đặc "≥ 500 so/cặp", "chắc chắn tốn", đoạn 2,89–5,79 gạch chéo "≤ 1000 so/cặp", "tùy dữ liệu". Hàng "xác minh": không thanh độ dài, không trục ngày; một hàng ký hiệu "≤ 2L·\|A\| lần so", "phụ thuộc \|A\|" (quy tắc 5). **Ô phải:** một cặp vòng, $R$ trong $A$, "đủ R"; mũi tên từ $A$ tới hộp "Bài 05–06", "tạo A" (vòng 2: bỏ cặp vòng "bỏ sót", đã có ở trang trước) |
| `danh-doi-ung-vien-slide.svg` | `s05-07` | mới (vòng 2) | ba thanh ngang cùng thang 0–39 lần so: "mọi cặp: 39", nhãn phải "thu hồi 1"; "A ba cặp: 18", viền `term-c`, "thu hồi 1"; "A hai cặp: 12", "thu hồi 1/2", phần thiếu gạch chéo "sót (2,4)" (số của Ví dụ 01.5, 01.7 và Mệnh đề 01.17 (c)). Câu khẳng định: lời giải trên mặt trang |
| `trung-gio-hang-slide.svg` | `s08-06` | mới (vẽ lại `ung-dung-trung-gio-hang.svg`, rộng ≤ 900) | hai người "người 1", "người 2", mỗi người một lần mua, hai tập 10 mặt hàng; mũi tên giữa hai tập "cùng tập?"; nhãn "1000 mặt hàng", "chọn 10" |

Tổng: 22 tệp lớp 0 hay hình đơn (19 hình đơn, ba bộ lớp `-run-k`: 7, 3, 5 lớp). Trang có hình: 22 (mạch 1: 1; mạch 2: 3; mạch 3: 4; mạch 4: 4; mạch 5: 2; mạch 6: 5; mạch 7: 2; recitation: 1). Hình của ghi chú không dùng nguyên trạng trên deck.

## 6. Từng trang

Mỗi mục: mạch và bước; mục đích; việc của sinh viên và bằng chứng; đối tượng trung tâm và kiến thức đầu vào; mặt trang (chữ trong ngoặc kép là chữ cuối cùng hay gần cuối cùng; bảng ghi `bảng \`A | B\``, mỗi hàng một dòng con); hình; fragment (chỉ trang ▶ và `s07-06`); tóm tắt ghi chú diễn giả (gọi trang khác bằng tiêu đề); quyết định; số đếm của bộ mô phỏng / trần; `note-topic-id`; mục tiêu (NT34).

### Mạch 1 — Mở đầu (`#/1`, 5 trang, 8 phút)

Khung NT11, không trang tiêu đề mạch (lệnh riêng Bài 01). Bìa, tiên quyết, mục tiêu, nội dung, vấn đề trung tâm có hình. Bài toán, ví dụ, ứng dụng của bài toán trung tâm nằm ở mạch 4 (NT-DSFA-18), nên mạch 1 chỉ đặt câu hỏi.

#### `lec01-s01-01` — Bài toán dữ liệu lớn và mô hình thuật toán

- **Mạch / bước:** mạch 1, bìa (NT11).
- **Mục đích:** nêu luận điểm của bài trong một câu.
- **Việc của sinh viên; bằng chứng:** nhắc lại luận điểm ở trang Vấn đề trung tâm của Tổng kết.
- **Mặt trang:**
  - "Bài 01" ; `h1` "Bài toán dữ liệu lớn và mô hình thuật toán"
  - luận điểm: "Đặc tả bài toán và đếm chi phí trước khi chọn thuật toán." (13 âm tiết ≤ 22, một câu, một dòng, không `<br>`; THESIS22)
  - dòng ghi công: "Một phần nội dung theo Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, http://www.mmds.org." (NT-DSFA-8)
  - dòng học phần, học kỳ theo mẫu.
- **Hình:** không.
- **Ghi chú diễn giả:** mỗi bài toán của học phần có đầu vào, đầu ra và ngân sách; chi phí đếm bằng một đơn vị chọn trước. Bài toán trung tâm của bài: tìm mọi cặp tài liệu gần trùng trong kho một triệu tài liệu. Hai thuật toán, xét mọi cặp và xác minh tập ứng viên, được chứng minh đúng và đếm chi phí. Nguồn: ghi chú §mở đầu.
- **Quyết định:** thêm (bìa mới). **Số đếm:** không tính (bìa). **note-topic-id:** — **Mục tiêu:** —.

#### `lec01-s01-02` — Tiên quyết và quy ước

- **Mạch / bước:** mạch 1, NT11 "Tiên quyết và quy ước".
- **Mục đích:** nhắc kiến thức dùng lại, mỗi công thức kèm một số kiểm.
- **Việc của sinh viên; bằng chứng:** đọc công thức đếm cặp, dùng lại ngay ở hình Vấn đề trung tâm ("4·3/2 = 6", "N = 10⁶"); công thức hợp dùng lại ở `s04-02`.
- **Đối tượng; kiến thức đầu vào:** đếm cặp, công thức hợp, mô hình RAM, danh sách tăng ngặt, bất biến vòng lặp, bảng băm (ghi chú, Kiến thức tiên quyết).
- **Mặt trang:**
  - "**Nhắc lại:**"
  - $$\binom N2=\frac{N(N-1)}2,\quad \binom42=6;\qquad \lvert C\cup C'\rvert=\lvert C\rvert+\lvert C'\rvert-\lvert C\cap C'\rvert,\quad 5+6-3=8$$
  - "mô hình RAM, ký hiệu $O$ (phần 3); danh sách tăng ngặt, bất biến vòng lặp (loop invariant) (phần 4); bảng băm (phần 6)."
  - "**Ký hiệu:** $N$ số tài liệu; $\tau$ ngưỡng."
- **Hình:** không.
- **Ghi chú diễn giả:** mô hình RAM (random-access machine) tính mỗi phép toán cơ bản một đơn vị. Bất biến vòng lặp có ba phần: khởi tạo, duy trì, kết thúc; dùng ở hai trang Tính đúng của thuật toán xét mọi cặp. Bảng băm dùng ở trang chỉ mục băm. Xác suất rời rạc cần cho trang mẫu truy vấn và phần bài tập trên lớp. $5+6-3=8$ là số phần tử của hợp hai tập trong ví dụ bốn tập. Nguồn: ghi chú bài giảng Bài 01, Kiến thức tiên quyết.
- **Quyết định:** sửa (vòng 1: số kiểm cho mỗi công thức; $F$, $M$ chuyển sang trang Khối và lần truyền khối, nơi chúng được dùng; vòng 2: một nhãn "Nhắc lại:", mỗi mục kèm phần dùng nó). **Số đếm:** 34/40. **note-topic-id:** `lec-01-topic-01`. **Mục tiêu:** —.

#### `lec01-s01-03` — Mục tiêu học tập

- **Mạch / bước:** mạch 1, NT11, NT34.
- **Mục đích:** năm mục tiêu, mỗi mục một dòng, động từ cộng đối tượng, ≤ 12 âm tiết (OBJ12).
- **Việc của sinh viên; bằng chứng:** đối chiếu với bảng mục 7 ở cuối bài.
- **Mặt trang:** danh sách đánh số
  1. "Đặc tả một bài toán dữ liệu" (7)
  2. "Tính số khối và lần truyền khối" (8)
  3. "Chứng minh xét mọi cặp đúng; đếm số lần so" (11)
  4. "Chứng minh khi nào xét ít cặp vẫn đủ kết quả" (11)
  5. "Ghép mỗi giới hạn với nhóm bài xử lý nó" (10)
- **Hình:** không.
- **Ghi chú diễn giả:** mục tiêu 1 thuộc phần bài toán dữ liệu, mục tiêu 2 phần đo chi phí, mục tiêu 3 thuật toán xét mọi cặp, mục tiêu 4 phần ứng viên và xác minh, mục tiêu 5 phần các giới hạn khác. Phần đọc thêm của ghi chú (mô hình lưu trú, bất đẳng thức Markov) là chất liệu của bài tập trên lớp. Nguồn: ghi chú bài giảng Bài 01, Mục tiêu học tập; tệp bài tập Bài 01, bảng Mục tiêu và bài tập.
- **Quyết định:** sửa (vòng 1: mục tiêu 2, 3, 4 viết lại cho khớp việc sinh viên làm ở trang và bài tập; mục tiêu 4 không còn ký hiệu chưa định nghĩa; vòng 2: mục tiêu 4 dùng đúng chữ của ô "bớt cặp được không?" trên hình Vấn đề trung tâm). **Số đếm:** 45/60 (đo ở mục 10). **note-topic-id:** — **Mục tiêu:** 1–5.

#### `lec01-s01-04` — Nội dung

- **Mạch / bước:** mạch 1, NT11.
- **Mặt trang:** danh sách đánh số, mỗi mục một liên kết `#/k`:
  1. "Mở đầu" `#/1`
  2. "Bài toán dữ liệu" `#/2`
  3. "Đo chi phí: khối, lượt quét và mô hình chi phí" `#/3`
  4. "Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp" `#/4`
  5. "Ứng viên và xác minh" `#/5`
  6. "Các giới hạn khác và bản đồ học phần" `#/6`
  7. "Tổng kết" `#/7`
  8. "Bài tập trên lớp" `#/8`
  - "**Đọc trước:** MMDS, ấn bản 3, §1.3.4, §3.1."
- **Hình:** không.
- **Ghi chú diễn giả:** phần 2 và 3 dựng khung đo: bài toán có ba thành phần, chi phí đếm bằng một đơn vị chọn trước. Phần 4 và 5 giải bài toán trung tâm: xét mọi cặp là thuật toán chính, xác minh tập ứng viên là cải tiến. Phần 6 đặt các giới hạn khác vào năm nhóm bài. MMDS là sách Leskovec, Rajaraman, Ullman, *Mining of Massive Datasets*, ghi trên bìa. Nguồn: ghi chú bài giảng Bài 01, Hướng dẫn đọc thêm.
- **Quyết định:** thêm. **Số đếm:** 56/60 (đo ở mục 10). **note-topic-id:** — **Mục tiêu:** —.

#### `lec01-s01-05` — Vấn đề trung tâm

- **Mạch / bước:** mạch 1, NT11: một hộp "Câu hỏi:" (dữ liệu, đầu ra) cộng hai thẻ giới hạn trong hình, không danh sách, kèm hình phép tính thời gian.
- **Mục đích:** đặt câu hỏi trung tâm bằng số và cho thấy bốn câu hỏi con mà các mạch sau trả lời.
- **Việc của sinh viên; bằng chứng:** tính "? cặp" từ "4·3/2 = 6" với $N=10^6$ (kiểm ở bài tập cuối phần 2, $\approx5\times10^{11}$); chọn một trong ba thẻ "giờ?", "ngày?", "năm?" (kiểm ở trang Vấn đề trung tâm của Tổng kết: 2,89–5,79 ngày).
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi:** $10^6$ tài liệu, mỗi tài liệu một tập shingle (đoạn ký tự liên tiếp). Tìm đúng mọi cặp có tỷ lệ shingle chung $\ge\tau$ mất bao lâu?"
- **Hình:** `van-de-trung-tam-slide.svg` (mục 5): bản sao với các thẻ shingle chung và "kết quả lặp"; lưới sáu cặp có "4·3/2 = 6"; phép tính [? cặp] × [lần so mỗi cặp] ÷ [10⁹ so/giây] = [mất bao lâu?], mở bằng ô "đặc tả ghi gì?", mũi tên "bớt cặp" vào thừa số cặp. Câu khẳng định: câu hỏi trong hộp.
- **Ghi chú diễn giả:** trên web, nhiều trang là bản sao gần giống nhau; không loại thì một kết quả tìm hiện nhiều lần. Tỷ lệ shingle chung là số thẻ tô chia cho số thẻ khác nhau của hai trang. Hàng dưới của hình là phép tính thời gian: số cặp nhân số lần so mỗi cặp, chia tốc độ máy; mỗi thừa số là việc của một phần, và phần xác minh làm nhỏ thừa số số cặp. Phần đo chi phí chọn đơn vị đếm là số lần so phần tử; phần xét mọi cặp cho 2,89 đến 5,79 ngày; phần xác minh cho điều kiện để xét ít cặp mà vẫn đủ kết quả; Tổng kết trả lời có điều kiện. Nguồn: ghi chú bài giảng Bài 01, đoạn mở đầu.
- **Quyết định:** sửa (vòng 1: thêm hình; "độ tương đồng" chưa định nghĩa đổi thành "tỷ lệ shingle chung"; câu hỏi đổi sang thời gian; vòng 2: hình vẽ lại thành phép tính thời gian có ô mạch 2, thẻ shingle chung, "4·3/2 = 6", thẻ đoán thời gian; mặt trang không đổi). **Số đếm:** 29/30. **note-topic-id:** — **Mục tiêu:** —.

### Mạch 2 — Bài toán dữ liệu (`#/2`, 9 trang, 14 phút)

Mạch khung (không đi đủ mười bước): bài toán tổng byte theo máy chủ, có câu hỏi tập trung → ví dụ làm tay trước (Ví dụ 01.1, bảng tổng đang chạy) → Định nghĩa 01.1 → câu hỏi của mạch → ứng dụng: bảng so sánh sáu bài toán, $k$ hàng xóm gần nhất, quy mô kho véc-tơ (NT-DSFA-18 (2)) → bài tập cuối mạch (Bài tập 01.2) nối sang bài toán trung tâm.

#### `lec01-s02-00` — Bài toán dữ liệu (trang tiêu đề mạch, điểm vào mạch 2)

- **Mặt trang:** "2." trong `span.strand-number`; `h2` "Bài toán dữ liệu"; `p.strand-keys` "bài toán dữ liệu · quan hệ đầu vào–đầu ra · ngân sách tài nguyên · bài toán trên kho web · hàng xóm gần nhất".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** câu hỏi trung tâm cần một đặc tả: đầu vào nào hợp lệ, đầu ra nào được chấp nhận, tài nguyên nào bị giới hạn. Ba thành phần đó được dựng trên một tệp siêu dữ liệu nhỏ, rồi bài toán cặp gần trùng được đặt giữa các bài toán trên kho web. Phần đo chi phí dùng thành phần ngân sách để chọn đơn vị đếm.
- **Quyết định:** sửa (vòng 1: cụm khóa không ký hiệu). **Số đếm:** 0. **note-topic-id:** `lec-01-topic-02`. **Mục tiêu:** 1.

#### `lec01-s02-01` — Tệp siêu dữ liệu lớn hơn bộ nhớ

- **Mạch / bước:** mạch 2, bài toán dẫn (đầu vào, đầu ra, giới hạn) và câu hỏi tập trung của mạch (NT13).
- **Mục đích:** cho một bài toán mà cách làm trong mô hình RAM (nạp trọn rồi cộng) bị giới hạn bộ nhớ loại.
- **Việc của sinh viên; bằng chứng:** nêu vì sao nạp trọn tệp không thỏa ngân sách dù cho đúng tổng (trả lời ở trang câu hỏi của mạch).
- **Đối tượng; kiến thức đầu vào:** tệp `(URL, size, date)`; mô hình RAM (trang Tiên quyết).
- **Mặt trang:**
  - "Mỗi dòng: `(URL, size, date)` của một trang web."
  - "**Đầu ra:** tổng byte theo từng máy chủ."
  - `div.box.question-box`: "**Câu hỏi:** đặc tả phải ghi gì để loại cách nạp trọn?"
- **Hình:** `kho-nhat-ky-slide.svg` (mục 5). Câu khẳng định trên hình: "tệp > bộ nhớ" ở mũi tên bị chặn; "bảng tổng" trong bộ nhớ.
- **Ghi chú diễn giả:** trong mô hình RAM, chương trình nạp trọn tệp rồi cộng. Tệp do kho thu thập web ghi, mỗi trang một dòng. Cách xử lý được: đọc tệp tuần tự, giữ một bảng tổng đang chạy cho mỗi máy chủ; bảng cũng phải vừa bộ nhớ. Cùng đầu vào, cùng đầu ra, nhưng giới hạn bộ nhớ loại cách nạp trọn, nên đặc tả phải ghi cả tài nguyên được dùng. Nguồn: ghi chú bài giảng Bài 01, §1 (mở mục), §1.1.
- **Quyết định:** sửa (vòng 1: hình vẽ lại; bỏ nhãn "Cần:"; thêm câu hỏi tập trung). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-02`. **Mục tiêu:** 1.

#### `lec01-s02-02` — Ví dụ: bốn bản ghi của tệp siêu dữ liệu

- **Mạch / bước:** mạch 2, ví dụ làm tay của mạch (NT23; Ví dụ 01.1), đặt trước định nghĩa: cách đọc tuần tự chạy trên bốn dòng.
- **Mục đích:** tính đầu ra trên một thể hiện, từng dòng, với bảng tổng đang chạy, kèm phép đối chiếu tổng.
- **Việc của sinh viên; bằng chứng:** tự cập nhật bảng tổng sau mỗi dòng; kiểm hai tổng bằng 80.
- **Đối tượng; kiến thức đầu vào:** cách đọc tuần tự của trang trước.
- **Mặt trang:**
  - bảng `Dòng đọc | Máy chủ | Byte ≥ 0 | Bảng tổng sau dòng` (bảng tĩnh, không fragment; ô đổi ở mỗi dòng in đậm, viền đậm)
    - 1 | a.vn | 40 | **a.vn 40**
    - 2 | b.vn | 25 | a.vn 40, **b.vn 25**
    - 3 | a.vn | 15 | **a.vn 55**, b.vn 25
    - 4 | c.vn | 0 | a.vn 55, b.vn 25, **c.vn 0**
  - "**Đầu ra:**" $$\{(\text{a.vn},55),\,(\text{b.vn},25),\,(\text{c.vn},0)\}$$
  - "**Cách khác:**" $$55+25+0=80=40+25+15+0$$
  - "Có cả c.vn, tổng 0."
- **Hình:** không (bảng đọc theo dòng).
- **Ghi chú diễn giả:** Bộ nhớ chỉ giữ bảng: tệp có bốn dòng, bảng có ba ô. đọc từng dòng, cộng byte vào ô của máy chủ; chỉ bảng tổng nằm trong bộ nhớ. Đầu ra là tập ba cặp máy chủ–tổng; với đặc tả này mỗi thể hiện có đúng một đầu ra chấp nhận được. c.vn có một trang trong kho nên có mặt với tổng 0. Dòng đối chiếu: tổng của đầu ra bằng tổng cột byte. Nguồn: ghi chú bài giảng Bài 01, §1.1, Ví dụ 01.1.
- **Quyết định:** sửa (vòng 1: ví dụ đứng trước định nghĩa; bảng tổng đang chạy; bảng tĩnh vì P7 chỉ cho fragment ở trang chạy tay sau listing; vòng 2: tiêu đề cột "Byte ≥ 0" cho miền đầu vào, ô đổi viền đậm, nhãn "Đầu ra:", "Cách khác:"; câu bộ nhớ ba ô ở ghi chú diễn giả để giữ ≤ 30). **Số đếm:** 30/40. **note-topic-id:** `lec-01-topic-02`. **Mục tiêu:** 1.

#### `lec01-s02-03` — Bài toán dữ liệu

- **Mạch / bước:** mạch 2, định nghĩa (Định nghĩa 01.1).
- **Mục đích:** gọi tên ba thành phần vừa dùng trong ví dụ; nêu thế nào là thuật toán đúng.
- **Việc của sinh viên; bằng chứng:** gọi tên ba thành phần cho bài toán tổng byte (trang câu hỏi kế tiếp).
- **Mặt trang:**
  - "**Định nghĩa.** Bài toán dữ liệu (data problem):"
  - danh sách:
    - "miền đầu vào $\mathcal I$, gồm thể hiện (instance);"
    - "$\mathrm{Out}(I)$: các đầu ra chấp nhận được;"
    - "ngân sách tài nguyên (resource budget)."
  - "Thuật toán **đúng**: dừng, trả phần tử của $\mathrm{Out}(I)$, mọi $I$."
- **Hình:** không (định nghĩa ba mục; hình ba khối bị bác bỏ, mục 15).
- **Ghi chú diễn giả:** $\mathrm{Out}$ là quan hệ đầu vào–đầu ra: với mỗi thể hiện $I$, nó cho tập các đầu ra chấp nhận được. Miền đầu vào mô tả kiểu, kích thước, điều kiện trước của dữ liệu. Hai thành phần đầu là định nghĩa bài toán tính toán của học phần CTDL; dữ liệu lớn thêm thành phần thứ ba: bộ nhớ chính, số lượt đọc, dữ liệu truyền giữa các máy, dung lượng lưu trữ. Phản ví dụ: bỏ miền đầu vào thì một dòng có kích thước âm làm tổng không còn là số byte; miền phải ghi kích thước là số nguyên không âm. Nguồn: ghi chú bài giảng Bài 01, §1.1, Định nghĩa 01.1.
- **Quyết định:** sửa (vòng 1: đứng sau ví dụ; dòng thuật toán đúng nằm trên trang). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-02`. **Mục tiêu:** 1.

#### `lec01-s02-04` — Chương trình giải bài toán tổng byte

- **Mạch / bước:** mạch 2, câu hỏi của mạch (NT33), trả lời câu hỏi tập trung của trang Tệp siêu dữ liệu; mỗi phương án sai vi phạm một thành phần khác nhau.
- **Mục đích:** phân biệt "cho đúng tổng" với "thuộc $\mathrm{Out}(I)$ và thỏa ngân sách".
- **Việc của sinh viên; bằng chứng:** chọn (D) và nêu thành phần bị vi phạm của (A), (B), (C).
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi:** chương trình nào giải bài toán?"
  - danh sách:
    - "(A) trả $\{(\text{a.vn},55),(\text{b.vn},25)\}$"
    - "(B) trả $40,25,15,0$"
    - "(C) nạp trọn tệp, rồi cộng"
    - "(D) đọc tuần tự, giữ bảng tổng"
  - `<p>` "**Lời giải:** (D). (A), (B) ngoài $\mathrm{Out}(I)$; (C) đúng nhưng vượt bộ nhớ."
- **Hình:** không.
- **Ghi chú diễn giả:** (A) thiếu c.vn, (B) đọc hết tệp nhưng không cộng theo máy chủ: cả hai trái quan hệ đầu vào–đầu ra. (C) cho đúng tập ba cặp nhưng vượt ngân sách bộ nhớ, nên đặc tả phải ghi ngân sách. Lỗi hay gặp: coi chương trình đọc hết dữ liệu là đúng. Nguồn: ghi chú bài giảng Bài 01, §1.1, câu hỏi tự kiểm tra 1 của §1.
- **Quyết định:** sửa (vòng 1: bốn phương án là bốn chương trình, thêm phương án vượt ngân sách; vòng 2: lời giải dùng chữ của định nghĩa; (C) đúng mà không giải được bài toán vì vượt ngân sách). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-02`. **Mục tiêu:** 1.

#### `lec01-s02-05` — So sánh các bài toán trên kho web

- **Mạch / bước:** mạch 2, ứng dụng (bảng §1.2 của ghi chú, đủ sáu hàng, dạng ma trận đánh dấu).
- **Mục đích:** cho thấy cùng khung ba thành phần, mỗi bài toán vượt một phần ngân sách khác; đặt bài toán cặp gần trùng giữa chúng.
- **Việc của sinh viên; bằng chứng:** đọc cột được đánh dấu của mỗi hàng (Bài tập 01.1 về nhà).
- **Mặt trang:**
  - "Cách làm trực tiếp vượt ngân sách ở ô ✗."
  - bảng `Bài toán (hệ thống) | Bộ nhớ | Lượt đọc | Mạng | Lưu trữ | Phép tính`
    - tổng byte (kho thu thập) | ✗ | | | |
    - đếm từ (kho nhiều máy) | | | ✗ | |
    - PageRank (máy tìm kiếm) | | ✗ mỗi vòng | | |
    - xếp hạng theo chủ đề | | | | ✗ |
    - tài liệu gần trùng | | | | | ✗ $5\cdot10^{11}$ cặp
    - $k$ hàng xóm gần nhất (kho truy hồi) | | | | | ✗ mỗi truy vấn
- **Hình:** không (bảng ma trận).
- **Ghi chú diễn giả:** đếm từ: kho chia trên nhiều máy, gom về một máy tốn đường truyền (Leskovec và cộng sự 2020, Ch. 2). PageRank: mỗi vòng cập nhật đọc mọi liên kết (§5.1). Xếp hạng theo chủ đề: mỗi người một véc-tơ điểm, nhiều tỷ phần tử (§5.3.1). Cặp gần trùng: máy tìm kiếm, trang tổng hợp tin; khoảng nửa nghìn tỷ cặp khi $N=10^6$. Hàng xóm gần nhất: kho truy hồi ngữ nghĩa quét hết kho cho mỗi truy vấn. Thực hành: trong cụm một triệu máy, khoảng 1000 máy hỏng mỗi ngày (CS246 01-intro, trang chiếu 32). Nguồn: ghi chú bài giảng Bài 01, §1.2 (bảng), Nhận xét 01.3.
- **Quyết định:** sửa (vòng 1: đủ sáu hàng, ma trận đánh dấu; tiêu đề "So sánh…" theo `CAP60_TITLE`; vòng 2: dấu ✗ cùng nghĩa với mũi tên bị chặn ở trang Tệp siêu dữ liệu; câu dẫn nói cách làm trực tiếp vượt ngân sách; hệ thống cho hàng $k$ hàng xóm; hàng gần trùng không ghi hệ thống (ứng dụng ở mạch 4)). **Số đếm:** 58/60. **note-topic-id:** `lec-01-topic-03`. **Mục tiêu:** 1, 5.

#### `lec01-s02-06` — $k$ hàng xóm gần nhất

- **Mạch / bước:** mạch 2, ứng dụng (Định nghĩa 01.2).
- **Mục đích:** đặc tả chính xác bài toán của kho truy hồi ngữ nghĩa, kể cả quy tắc phá hòa.
- **Việc của sinh viên; bằng chứng:** đọc $\mathcal N_2$, $\mathcal N_3$ trên hình (câu hỏi tự kiểm tra 2 của §1).
- **Mặt trang:**
  - "**Định nghĩa.** Kho $\mathbf x_1,\ldots,\mathbf x_n\in\mathbb R^D$, truy vấn $\mathbf y$, khoảng cách $d$. Sắp chỉ số theo cặp $(d(\mathbf x_i,\mathbf y),\,i)$ tăng dần."
  - "$\mathcal N_k(\mathbf y)$: $k$ chỉ số đứng đầu ($k$ nearest neighbors)."
- **Hình:** `knn-pha-hoa-slide.svg` (mục 5): khoảng cách $(3,1,3,2)$ trên một trục, hòa ở 3. Câu khẳng định: dòng $\mathcal N_k(\mathbf y)$.
- **Ghi chú diễn giả:** thứ tự từ điển: khoảng cách nhỏ đứng trước; cùng khoảng cách thì chỉ số nhỏ đứng trước, nên $\mathcal N_k(\mathbf y)$ xác định duy nhất. Trên hình: thứ tự $(1,2),(2,4),(3,1),(3,3)$, nên $\mathcal N_2=\{2,4\}$, $\mathcal N_3=\{2,4,1\}$; $\mathbf x_1$ thắng $\mathbf x_3$ nhờ chỉ số nhỏ. Kho truy hồi ngữ nghĩa dùng bài toán này để lấy đoạn tài liệu gần câu hỏi. Nguồn: ghi chú bài giảng Bài 01, §1.2, Định nghĩa 01.2, câu hỏi tự kiểm tra 2 của §1; BIODS 271 L12, tr. 16–18.
- **Quyết định:** sửa (vòng 1: hình phá hòa thay hình dùng lại có nhãn 6 âm tiết; ký hiệu $\mathcal N_k(\mathbf y)$ lên mặt trang). **Số đếm:** 27/30. **note-topic-id:** `lec-01-topic-03`. **Mục tiêu:** 1.

#### `lec01-s02-07` — Quy mô của một kho véc-tơ

- **Mạch / bước:** mạch 2, ứng dụng: quy mô (Ví dụ 01.2; NT-DSFA-18 (2)).
- **Mục đích:** cho số đo dung lượng và khối lượng tính toán của một truy vấn quét hết kho.
- **Việc của sinh viên; bằng chứng:** tính lại $3072\cdot4$ và $12\,288\cdot10^{10}$.
- **Mặt trang:**
  - "$n=10^{10}$ véc-tơ, $D=3072$ thành phần, 4 byte mỗi thành phần."
  - bảng `Đại lượng | Phép tính | Kết quả`
    - một véc-tơ | $3072\cdot4$ | $12\,288$ byte
    - cả kho | $12\,288\cdot10^{10}$ | $122{,}88$ TB
    - một truy vấn | $n$ khoảng cách | $10^{10}$ khoảng cách
- **Hình:** `truy-hoi-vec-to-slide.svg` (mục 5), đặt cạnh bảng (`ex-grid2`). Câu khẳng định trên hình: "truy vấn sau: lặp lại".
- **Ghi chú diễn giả:** mọi $\mathbf x_i$ đều có thể thuộc $\mathcal N_k(\mathbf y)$, nên quét hết kho tính $10^{10}$ khoảng cách, mỗi khoảng cách đọc 3072 thành phần; $12\,288\cdot10^{10}=1{,}2288\times10^{14}$ byte. Kho này vượt hai thành phần ngân sách: dung lượng lưu trữ và khối lượng tính toán mỗi truy vấn; Bài 07 xử lý. Nguồn: ghi chú bài giảng Bài 01, §1.2, Ví dụ 01.2; BIODS 271 L12, tr. 17.
- **Quyết định:** sửa (vòng 1: thêm hình vẽ lại, nhãn ≤ 5 âm tiết). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-03`. **Mục tiêu:** 1.

#### `lec01-s02-08` — Bài tập: số đối tượng phải xét

- **Mạch / bước:** mạch 2, bài tập cuối mạch (Bài tập 01.2); đề trên mặt trang, lời giải ở ghi chú diễn giả (NT24; trần 60).
- **Mục đích:** nối quy mô của hai bài toán, chuẩn bị số $\binom{10^6}2$ cho mạch 4.
- **Việc của sinh viên; bằng chứng:** $499\,999\,500\,000$ cặp; $10^6$ khoảng cách mỗi truy vấn; $499\,999{,}5$ truy vấn.
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi (Bài tập 01.2):** kho $N=10^6$ véc-tơ tài liệu; mỗi cặp, mỗi khoảng cách tính là một đối tượng."
  - danh sách:
    - "(a) tìm mọi cặp gần trùng bằng cách so từng cặp;"
    - "(b) một truy vấn $k$ hàng xóm gần nhất, quét hết kho."
  - "Cần bao nhiêu truy vấn để công việc của (b) bằng công việc của (a)?"
- **Hình:** không.
- **Ghi chú diễn giả:** lời giải: (a) $\binom{10^6}{2}=499\,999\,500\,000$ cặp; (b) $10^6$ khoảng cách, không phụ thuộc $k$; số truy vấn $499\,999\,500\,000/10^6=499\,999{,}5$. Cách khác: $\binom N2/N=(N-1)/2$. Lỗi hay gặp: dùng $N^2$ thay cho $\binom N2$. Nguồn: ghi chú bài giảng Bài 01, §1, Bài tập 01.2.
- **Quyết định:** sửa (vòng 1: ghi rõ đơn vị đối tượng; $N$ cho số tài liệu; vòng 2: câu đối tượng viết thành quy ước đếm). **Số đếm:** 58/60. **note-topic-id:** `lec-01-topic-03`. **Mục tiêu:** 1.

### Mạch 3 — Đo chi phí: khối, lượt quét và mô hình chi phí (`#/3`, 7 trang, 13 phút)

Mạch khung: số liệu thiết bị và câu hỏi tập trung → Định nghĩa 01.4 → ví dụ làm tay (Ví dụ 01.3) → Mệnh đề 01.5 ($F$, $2F$, $2mF$) có hình đếm theo lượt → mô hình chi phí (Định nghĩa 01.7), chọn đại lượng của bài toán trung tâm → câu hỏi của mạch (Bài tập 01.3). Mô hình chi phí đứng trước thuật toán của mạch 4 (NT-DSFA-18 (3)).

#### `lec01-s03-00` — Đo chi phí: khối, lượt quét và mô hình chi phí (trang tiêu đề mạch, điểm vào mạch 3)

- **Mặt trang:** "3." trong `span.strand-number`; `h2` "Đo chi phí: khối, lượt quét và mô hình chi phí"; `p.strand-keys` "khối và lần truyền khối · lượt quét · chi phí của các lượt quét · mô hình chi phí · đại lượng tài nguyên".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** phần trước để lại ngân sách bằng lời: "tệp lớn hơn bộ nhớ" chưa cho biết đọc một tệp tốn bao nhiêu. Phần đo chi phí chọn đơn vị đếm khi dữ liệu nằm trên đĩa và lập danh mục các đại lượng tài nguyên; thuật toán xét mọi cặp lấy từ danh mục đó đại lượng của bài toán trung tâm: số lần so phần tử.
- **Quyết định:** sửa (vòng 1: cụm khóa bằng lời). **Số đếm:** 0. **note-topic-id:** `lec-01-topic-04`. **Mục tiêu:** 2.

#### `lec01-s03-01` — Đĩa trao đổi dữ liệu theo khối

- **Mạch / bước:** mạch 3, bài toán dẫn (số liệu thiết bị có nguồn) và câu hỏi tập trung (NT13).
- **Mục đích:** cho các số liệu làm cơ sở cho đơn vị "lần truyền khối"; đặt $F$, $M$ trên hình.
- **Việc của sinh viên; bằng chứng:** giải thích vì sao đếm khối thay cho đếm phép tính khi chỉ dùng vài byte của mỗi khối.
- **Đối tượng; kiến thức đầu vào:** tệp siêu dữ liệu của phần trước, nay 1 TB.
- **Mặt trang:**
  - "Tệp siêu dữ liệu 1 TB; bộ nhớ 1 GB."
  - "Cần vài byte, đĩa vẫn truyền cả khối (block)."
  - `div.box.question-box`: "**Câu hỏi:** đọc hết tệp tốn bao nhiêu khối, bao lâu?"
- **Hình:** `dia-khoi-slide.svg` (mục 5): tệp $F$ khối, bộ nhớ $M$ khối, một khối 65 536 byte, mũi tên "1 lần truyền", 10 ms và $10^8$ byte/s, hai thanh "đọc 1 từ" và "đọc 1 khối". Câu khẳng định: dòng thứ hai.
- **Ghi chú diễn giả:** tệp là tệp siêu dữ liệu của phần trước, nay 1 TB. Đĩa trao đổi với bộ nhớ chính theo khối $2^{16}=65\,536$ byte, không theo byte. Một lần truy cập khối mất khoảng 10 ms; tốc độ truyền không quá $10^8$ byte/s; truy cập một khối chậm hơn đọc bộ nhớ ít nhất $10^5$ lần. Khi thuật toán chỉ cần vài byte của một khối, thời gian truyền khối lớn hơn nhiều thời gian tính trên khối đó, nên chi phí trên đĩa đếm bằng số khối được truyền. Trên hình, tệp chiếm $F$ khối, bộ nhớ chứa $M$ khối. Nguồn: ghi chú bài giảng Bài 01, §2 (mở mục); Leskovec và cộng sự 2020, §1.3.4, tr. 13.
- **Quyết định:** sửa (vòng 1: bảng số liệu vẽ thành hình; thêm câu hỏi tập trung; $F$, $M$ xuất hiện ở đây thay cho trang Tiên quyết; vòng 2: câu nối với tệp siêu dữ liệu của phần 2 và tên tiếng Anh của "khối" lên mặt trang; hình chiếm trọn bề ngang). **Số đếm:** 30/30. **note-topic-id:** `lec-01-topic-04`. **Mục tiêu:** 2.

#### `lec01-s03-02` — Khối, lần truyền khối và lượt quét

- **Mạch / bước:** mạch 3, định nghĩa (Định nghĩa 01.4).
- **Mục đích:** các khái niệm của mô hình đọc ghi ở dạng bảng, cùng quy ước không đếm phép tính trong bộ nhớ.
- **Việc của sinh viên; bằng chứng:** đếm lần truyền khối của một lượt quét tệp $F$ khối (trang ví dụ kế tiếp).
- **Mặt trang:**
  - "**Định nghĩa.**"
  - bảng `Khái niệm | Nghĩa`
    - khối (block) | đơn vị đọc ghi
    - lần truyền khối (block transfer) | đọc hay ghi khối
    - lượt quét (pass) | đọc mỗi khối đúng một lần
  - "Đếm lần truyền khối; phép tính trong bộ nhớ không đếm."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** định nghĩa đổi đơn vị của mô hình RAM từ phép toán sang khối: hai thuật toán cùng số phép so sánh vẫn có thể khác số lần truyền khối. Tệp $\beta$ byte chiếm $F=\lceil\beta/65\,536\rceil$ khối; lấy phần nguyên trên vì khối cuối có thể không đầy. Nguồn: ghi chú bài giảng Bài 01, §2.1, Định nghĩa 01.4.
- **Quyết định:** sửa (vòng 1: quy ước "phép tính trong bộ nhớ không đếm" lên mặt trang; công thức $F$ chuyển sang trang ví dụ, nơi nó được tính; vòng 2: "đọc mỗi khối đúng một lần"). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-04`. **Mục tiêu:** 2.

#### `lec01-s03-03` — Ví dụ: tệp 1 TB

- **Mạch / bước:** mạch 3, ví dụ làm tay của mạch (NT23; Ví dụ 01.3), một phép tính mỗi dòng; trả lời câu hỏi tập trung.
- **Mục đích:** tính $F$ và hai thời gian đọc cùng $F$ khối; rút ra đại lượng cần giảm.
- **Việc của sinh viên; bằng chứng:** tính lại $F=15\,258\,790$, $10^4$ s và $152\,587{,}9$ s.
- **Mặt trang:**
  - "Tệp $\beta$ byte chiếm $F=\lceil\beta/65\,536\rceil$ khối:"
  - $$F=\Bigl\lceil\frac{10^{12}}{65\,536}\Bigr\rceil=\lceil15\,258\,789{,}0625\rceil=15\,258\,790$$
  - "Đọc liền, $10^8$ byte/s:"
  - $$\frac{10^{12}}{10^8}=10^4\ \mathrm{s}\approx2{,}78\ \mathrm{h}$$
  - "Từng khối, 10 ms mỗi khối:"
  - $$15\,258\,790\cdot0{,}01\ \mathrm{s}=152\,587{,}9\ \mathrm{s}$$
  - "**Kết luận:** một lượt đã tốn hàng giờ, nên cần ít lượt quét."
- **Hình:** `doc-tep-1tb-slide.svg` (mục 5): hai thanh "đọc liền: 2,78 giờ", "từng khối: 1,77 ngày", ngoặc "cùng F khối", nhãn "≈ 15 lần". Đặt cạnh ba dòng tính (`ex-grid2`).
- **Ghi chú diễn giả:** cách khác để kiểm $F$: $15\,258\,789\cdot65\,536<10^{12}\le15\,258\,790\cdot65\,536$, nên $F$ là số khối nhỏ nhất chứa đủ tệp; $152\,587{,}9/86\,400\approx1{,}766$ ngày. Mô hình đếm lần truyền khối, không đếm giây: hai cách đọc cùng $F$ lần truyền nhưng thời gian khác khoảng 15 lần. Thực hành: hệ quản trị cơ sở dữ liệu tính thêm số lần định vị đầu đọc, $t_T=0{,}1$ ms, $t_S=4$ ms với khối 4 KB (Silberschatz và cộng sự 2019, §15.2, tr. 692–693). Nguồn: ghi chú bài giảng Bài 01, §2.1, Ví dụ 01.3, Nhận xét 01.6.
- **Quyết định:** sửa (vòng 1: dòng kết luận về số lượt; "khoảng 15 lần" chuyển vào hình; nhãn "0,66 ms" của báo cáo không dùng, mục 15; vòng 2: nhãn "1 lần truy cập" và "F lần truy cập" trên hai thanh, "mô hình: đếm khối, không đếm giây"; mặt trang không đổi). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-04`. **Mục tiêu:** 2.

#### `lec01-s03-04` — Chi phí của lượt quét

- **Mạch / bước:** mạch 3, kết quả (Mệnh đề 01.5), công thức trung tâm có chú giải (NT31); hình đếm theo lượt là phép đếm của chứng minh.
- **Mục đích:** ba kết luận $F$, $2F$, $2mF$ và giả thiết không được bỏ.
- **Việc của sinh viên; bằng chứng:** chỉ trên hình chỗ giả thiết cho phép cộng $m$ lần $2F$, và điều xảy ra khi bộ nhớ giữ sẵn khối (ô viền gạch; câu hỏi tự kiểm tra 1 của §2).
- **Mặt trang:**
  - "**Mệnh đề.** **Giả thiết:** đầu mỗi lượt, bộ nhớ rỗng."
  - $$\underbrace{2}_{(1)}\cdot\underbrace{m}_{(2)}\cdot\underbrace{F}_{(3)}=2mF,\qquad m=1:\ 2F=30\,517\,580$$
  - chú giải `.formula-legend`: "(1) đọc, ghi · (2) số lượt · (3) khối mỗi lượt"
  - "**Trực quan.** Mỗi khối vào một lần, ra một lần."
- **Hình:** `dem-luot-quet-slide.svg` (mục 5): ba hàng lượt, "tệp vào: F khối", "đầu lượt: rỗng", "tệp ra: F khối", "F + F = 2F", "m lượt: 2mF"; ô viền gạch "giữ sẵn M khối", "bớt ≤ M lần đọc". Câu khẳng định: công thức.
- **Ghi chú diễn giả:** lượt đọc tốn $F$: mỗi khối không có sẵn nên phải truyền vào ít nhất một lần, và lượt đọc mỗi khối đúng một lần. Đọc và ghi tốn $2F$: phần ghi truyền $F$ khối kết quả ra đĩa. $m$ lượt tốn $2mF$: theo giả thiết, mỗi lượt bắt đầu với bộ nhớ rỗng, nên các lượt cộng được. Bỏ giả thiết: lượt sau xử lý trước các khối còn trong bộ nhớ thì bớt được tối đa $M$ lần đọc (ô viền gạch). Dòng thay số là tệp 1 TB của trang ví dụ trước. Nguồn: ghi chú bài giảng Bài 01, §2.1, Mệnh đề 01.5 và chứng minh; câu hỏi tự kiểm tra 1 của §2.
- **Quyết định:** sửa (vòng 1: thêm hình đếm theo lượt; chú giải đầy đủ; giả thiết "ghi ra $F$ khối" nằm trên hình; vòng 2: nhãn "chỉ đọc: F", "khối vừa ghi, dùng trước", "M ≈ F/1000", "tỷ lệ với m", thẻ "Bài 13"; không hiện dần (P7)). **Số đếm:** 30/30. **note-topic-id:** `lec-01-topic-04`. **Mục tiêu:** 2.

#### `lec01-s03-05` — Mô hình chi phí

- **Mạch / bước:** mạch 3, định nghĩa (Định nghĩa 01.7), dạng hình (NT30); đặt trước Bài tập 01.3 để câu hỏi của mạch dùng cả hai kết quả.
- **Mục đích:** bảy đại lượng tài nguyên, mỗi đại lượng một đơn vị và một ví dụ của chương; chọn đại lượng của bài toán trung tâm.
- **Việc của sinh viên; bằng chứng:** chỉ ô của bài toán trung tâm (khối lượng tính toán: số lần so phần tử) và ô của tệp 1 TB (đọc ghi, lượt quét).
- **Mặt trang:**
  - "**Định nghĩa.** Mô hình chi phí (cost model) chọn một đại lượng và một đơn vị đếm."
  - "**Kết luận:** bài toán trung tâm đếm số lần so phần tử."
- **Hình:** `mo-hinh-chi-phi-slide.svg` (mục 5): bảy ô, mỗi ô tên / (tên tiếng Anh) / đơn vị / ví dụ, mỗi dòng một `<text>` riêng; tên tiếng Anh lần đầu là dòng riêng trong ô (working memory, storage, latency); ô "khối lượng tính toán" viền đậm, "bài toán trung tâm", "≈ 5×10¹¹ cặp"; "không cộng hai ô".
- **Ghi chú diễn giả:** khối lượng tính toán: số phép toán cơ bản theo kích thước đầu vào. Bộ nhớ làm việc: dung lượng giữ đồng thời. Đọc ghi và lượt quét: định nghĩa ở trang trước. Dữ liệu mạng: lượng dữ liệu trao đổi giữa các máy. Dung lượng lưu trữ: tính cả phần phụ trợ như thông tin giải mã hay chỉ mục. Độ trễ: từ lúc nhận truy vấn tới lúc trả. Chất lượng: sai lệch so với đặc tả khi đặc tả cho phép gần đúng. Mỗi ô là một mô hình riêng; số của hai ô không cộng được với nhau. Nguồn: ghi chú bài giảng Bài 01, §2.2, Định nghĩa 01.7.
- **Quyết định:** sửa (vòng 1: đổi chỗ với Bài tập 01.3; định nghĩa "một đại lượng và một đơn vị đếm"; mỗi ô có đơn vị và thẻ ví dụ; nhãn tiếng Anh tách dòng để không gộp quá 5 âm tiết; vòng 2: ba ô đã có ví dụ ở hàng trên, bốn ô chưa gặp màu xám; đơn vị ô trung tâm tách khỏi số cặp; lý do chọn ô: "kho trong bộ nhớ", "đọc kho: 1 lượt"; mặt trang không đổi). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-05`. **Mục tiêu:** 2, 5.

#### `lec01-s03-06` — Bài tập: ba lượt sắp xếp

- **Mạch / bước:** mạch 3, câu hỏi của mạch (NT33, một kết quả cụ thể) và bài tập cuối mạch (Bài tập 01.3); "Lời giải:" trên mặt trang (trần 40).
- **Mục đích:** áp Mệnh đề 01.5 sau khi kiểm giả thiết.
- **Việc của sinh viên; bằng chứng:** $6F=91\,552\,740$.
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi (Bài tập 01.3):** sắp xếp ngoài tệp 1 TB qua ba lượt, mỗi lượt đọc và ghi $F$ khối, đầu lượt bộ nhớ rỗng. Số lần truyền khối?"
  - `<p>` "**Lời giải:** mô hình đọc ghi; Mệnh đề 01.5, $m=3$:"
  - $$2\cdot3\cdot F=6\cdot15\,258\,790=91\,552\,740$$
- **Hình:** không.
- **Ghi chú diễn giả:** Sắp xếp ngoài là sắp xếp một tệp lớn hơn bộ nhớ, đọc và ghi theo từng lượt. cách khác: mỗi lượt $2F=30\,517\,580$, nhân 3 được $91\,552\,740$. Lỗi hay gặp: đếm $3F$, quên phần ghi. Tệp 3 GB: $F=\lceil45\,776{,}37\rceil=45\,777$, hai lượt tốn $183\,108$ (câu hỏi tự kiểm tra 2 của §2). Nguồn: ghi chú bài giảng Bài 01, §2.1, Bài tập 01.3.
- **Quyết định:** sửa (vòng 1: lời giải bắt đầu bằng việc kiểm giả thiết; đổi chỗ với trang mô hình chi phí; vòng 2: lời giải chọn ô "đọc ghi" của mô hình chi phí trước khi đếm; nghĩa của "sắp xếp ngoài" (sắp xếp tệp lớn hơn bộ nhớ) ở ghi chú diễn giả). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-04`. **Mục tiêu:** 2.

### Mạch 4 — Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp (`#/4`, 18 trang, 43 phút)

Vòng đầy đủ NT-DSFA-14 cho bài toán trung tâm (NT-DSFA-18 (4)): bài toán (`s04-01` tập shingle và tỷ lệ phần chung, có câu hỏi tập trung; `s04-02` Jaccard; `s04-03` đặc tả $R$) → ví dụ (`s04-04`) → ứng dụng (`s04-05`) → tính chất có lý do (`s04-06`) → ý tưởng có hình (`s04-07`) → listing (`s04-08` XÉT-MỌI-CẶP và ĐẠT-NGƯỠNG, `s04-09` TRỘN-ĐẾM-GIAO) → chạy tay ▶ có hình hiện dần (`s04-10` trộn, `s04-11` vòng ngoài) → cài đặt (`s04-12`) → đánh giá: tính đúng (`s04-13` Bổ đề trộn trước, `s04-14` mệnh đề chính sau, để giả thiết "kiểm ngưỡng chính xác" đã được gỡ), chi phí (`s04-15`), kho một triệu tài liệu và câu cầu nối sang cải tiến (`s04-16`) → bài tập (`s04-17`). Cải tiến ở mạch 5.

#### `lec01-s04-00` — Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp (trang tiêu đề mạch, điểm vào mạch 4)

- **Mặt trang:** "4." trong `span.strand-number`; `h2` "Tìm cặp tài liệu gần trùng: thuật toán xét mọi cặp"; `p.strand-keys` "độ tương đồng Jaccard · tập kết quả · thủ tục trộn · bất biến vòng lặp · số lần so theo số cặp".
- **Ghi chú diễn giả (khoảng 80 âm tiết):** phần đo chi phí đã chọn đơn vị: khi mọi tập nằm trong bộ nhớ, chi phí là số lần so phần tử. Đầu ra được đặc tả bằng độ tương đồng Jaccard; thuật toán đúng đầu tiên duyệt mọi cặp, được chứng minh trả đúng $R$ và được đếm số lần so. Con số trao cho phần xác minh: số vòng $\binom N2$ cố định, ít nhất 2,89 ngày trên kho một triệu tài liệu.
- **Quyết định:** sửa (vòng 1: cụm khóa bằng lời). **Số đếm:** 0. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-01` — Tài liệu thành tập shingle

- **Mạch / bước:** mạch 4, bài toán (bước 1): câu nối từ mạch 3, biểu diễn tài liệu, đo phần chung trên một ví dụ (Ví dụ 01.4); câu hỏi tập trung của mạch nằm ở ghi chú diễn giả và được trả lời ở trang kho một triệu tài liệu.
- **Mục đích:** dẫn tới tỷ lệ "giao trên hợp" bằng hai tập nhỏ, có lý do dùng tập.
- **Việc của sinh viên; bằng chứng:** đếm giao 3, hợp 8 trên hình; kiểm $5+6-3=8$.
- **Đối tượng; kiến thức đầu vào:** công thức hợp (trang Tiên quyết); shingle (trang Vấn đề trung tâm); đơn vị "số lần so" (trang Mô hình chi phí).
- **Mặt trang:**
  - "Đã có đơn vị đếm: số lần so; thiếu độ đo gần trùng."
  - "Bản sao sửa vài dòng vẫn chung phần lớn shingle."
  - "$C_1$, $C_2$: tỷ lệ phần chung $\tA{3}/\tB{8}$."
- **Hình:** `jaccard-slide.svg` (mục 5): phần chung c, d, g nền `term-a`; khung hợp viền `term-b`; "giao: 3", "hợp: 8", "cùng giao, hợp lớn: ít giống". Câu khẳng định: dòng thứ hai.
- **Ghi chú diễn giả:** trang gương: bản sao trên máy chủ khác, giữ gần như toàn bộ nội dung. So từng ký tự chỉ nhận ra hai tài liệu giống hệt; hai bản sao khác vài dòng bị coi là khác. Vì vậy mỗi tài liệu thành tập các shingle, cùng một độ dài cho cả kho; shingle lặp lại trong tài liệu chỉ tính một lần. Trong ví dụ, mỗi shingle ghi bằng một chữ a, b, …: $C_1=\{\mathrm a,\mathrm c,\mathrm d,\mathrm f,\mathrm g\}$, $C_2=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm g,\mathrm h\}$. Ba câu hỏi của phần này: độ đo gần trùng nào, thuật toán đúng nào, tốn bao nhiêu lần so. Nguồn: ghi chú bài giảng Bài 01, §3 (mở mục), §3.1, Ví dụ 01.4; Leskovec và cộng sự 2020, §3.1.1–3.2.
- **Quyết định:** sửa (vòng 1: câu nối từ mạch 3; lý do dùng tập lên mặt trang; hình vẽ lại nhãn ngắn). **Số đếm:** 30/30. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-02` — Độ tương đồng Jaccard

- **Mạch / bước:** mạch 4, bài toán (bước 1): Định nghĩa 01.8, công thức trung tâm có chú giải (NT31) và màu (NT32).
- **Mục đích:** gọi tên tỷ lệ của trang trước, nêu mỗi số hạng đo gì.
- **Việc của sinh viên; bằng chứng:** đọc chú giải, thay số $C_1$, $C_2$.
- **Mặt trang:**
  - "**Định nghĩa.** Với $C\cup C'\ne\varnothing$, độ tương đồng Jaccard (Jaccard similarity):"
  - $$\mathrm{SIM}(C,C')=\frac{\overbrace{\tA{\lvert C\cap C'\rvert}}^{(1)}}{\underbrace{\tB{\lvert C\cup C'\rvert}}_{(2)}}$$
  - chú giải `.formula-legend`: "(1) số shingle chung · (2) số shingle của hợp"
  - $$\mathrm{SIM}(C_1,C_2)=\frac{\tA{3}}{\tB{8}}$$
  - "**Trực quan.** $C=C'$ cho 1; hai tập rời nhau cho 0."
- **Hình:** không (màu nối với hình của trang trước; mục 11, NT32).
- **Ghi chú diễn giả:** hai tập rỗng cho $0/0$, không xác định, nên định nghĩa đòi $C\cup C'\ne\varnothing$. Chia cho hợp để cùng số phần tử chung, cặp tài liệu dài nhiều phần khác nhau có độ đo nhỏ hơn. Trên tập shingle, SIM đo độ giống ở mức ký tự, không đo nghĩa: hai tài liệu cùng chủ đề viết bằng câu chữ khác nhau có thể có SIM nhỏ. Nguồn: ghi chú bài giảng Bài 01, §3.1, Định nghĩa 01.8.
- **Quyết định:** sửa (vòng 1: dòng trực quan nêu hai đầu mút). **Số đếm:** 30/40. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-03` — Bài toán tìm cặp gần trùng

- **Mạch / bước:** mạch 4, bài toán (bước 1): Định nghĩa 01.9 theo ba thành phần của Định nghĩa 01.1; công thức $R$ có nhãn số hạng (NT31).
- **Mục đích:** đặc tả đầu ra $R$ có hai chiều (không thừa, không sót), ý nghĩa của $i<j$ và của dấu $\ge$, đơn vị chi phí.
- **Việc của sinh viên; bằng chứng:** đọc hai nhãn số hạng; kiểm hai chiều ở trang ví dụ kế tiếp.
- **Mặt trang:**
  - "**Đầu vào:** $C_1,\ldots,C_N$ khác rỗng; $\tau\in[0,1]$."
  - "**Đầu ra:** $\tD R$, không thừa, không sót:"
  - $$\tD{R}=\{\underbrace{(i,j):1\le i<j\le N}_{(1)},\ \underbrace{\mathrm{SIM}(C_i,C_j)\ge\tau}_{(2)}\}$$
  - chú giải `.formula-legend`: "(1) mỗi cặp một lần · (2) đạt ngưỡng, kể cả bằng"
  - "**Mô hình:** đếm lần so phần tử."
  - "**Trực quan.** $\tau=0$: mọi cặp; $\tau=1$: cặp trùng hệt."
- **Hình:** không.
- **Ghi chú diễn giả:** đây là một trường hợp của Định nghĩa 01.1: miền là các bộ $(N,C_1,\ldots,C_N,\tau)$, $\mathrm{Out}$ gồm mọi cách liệt kê $R$ không lặp, ngân sách đo bằng số lần so. $i<j$ loại cặp một tài liệu với chính nó và chọn một trong hai thứ tự của cùng một cặp; dấu $\ge$ nghĩa là cặp có SIM bằng $\tau$ phải được trả. Khi $N<2$, $R$ rỗng; thứ tự xuất không quy định. Các tập nằm trong bộ nhớ. Nguồn: ghi chú bài giảng Bài 01, §3.1, Định nghĩa 01.9.
- **Quyết định:** sửa (vòng 1: nhãn số hạng và dòng trực quan cho công thức $R$ theo cổng NT; hai chiều lên mặt trang). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-04` — Ví dụ: bốn tập, ngưỡng $1/2$

- **Mạch / bước:** mạch 4, ví dụ của bài toán (bước 2); dữ liệu chạy suốt cho mạch 5.
- **Mục đích:** tính $R$ trên bốn tập bằng định nghĩa, trước khi có thuật toán; kiểm hai chiều của đặc tả.
- **Việc của sinh viên; bằng chứng:** điền cột hợp và SIM; tìm hai cặp đạt ngưỡng.
- **Mặt trang:**
  - "$C_3=C_1$, $C_4=\{\mathrm b,\mathrm c,\mathrm d,\mathrm e,\mathrm h\}$, $\tau=1/2$; hàng theo thứ tự xét."
  - bảng `Cặp | Giao | Hợp | SIM | Đạt ngưỡng` (hai hàng đạt viền đậm)
    - $(1,2)$ | 3 | 8 | $3/8$ | không
    - $(1,3)$ | 5 | 5 | 1 | có
    - $(1,4)$ | 2 | 8 | $1/4$ | không
    - $(2,3)$ | 3 | 8 | $3/8$ | không
    - $(2,4)$ | 5 | 6 | $5/6$ | có
    - $(3,4)$ | 2 | 8 | $1/4$ | không
  - $$\tD R=\{(1,3),(2,4)\}$$
  - "Không thừa, không sót cặp nào."
- **Hình:** không (bảng sáu hàng).
- **Ghi chú diễn giả:** cột hợp tính bằng $\lvert C_i\rvert+\lvert C_j\rvert-$ giao: $(2,4)$: $6+5-5=6$; $(1,4)$: $5+5-2=8$. $(1,3)$ có SIM bằng 1 vì $C_3=C_1$. Thứ tự hàng trùng thứ tự xét cặp của thuật toán sau. Bốn tập này dùng lại trong phần xác minh với tập ứng viên $A=\{(1,2),(1,3)\}$. Nguồn: ghi chú bài giảng Bài 01, §3.1, ví dụ sau Định nghĩa 01.9.
- **Quyết định:** sửa (vòng 1: kiểm hai chiều trên mặt trang; viền hai hàng đạt). **Số đếm:** 26/40. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-05` — Ứng dụng của bài toán tìm cặp gần trùng

- **Mạch / bước:** mạch 4, ứng dụng (bước 3; NT-DSFA-18 (4)); mỗi hàng một hệ thống thật, nguồn ở ghi chú diễn giả.
- **Mục đích:** vai trò của bài toán trong hệ thống thật, kể cả hệ thống chỉ trả gần đúng; quy mô so từng cặp.
- **Việc của sinh viên; bằng chứng:** chỉ hàng nào cần $R$ đầy đủ, hàng nào chấp nhận thiếu cặp (dùng lại ở trang độ thu hồi).
- **Mặt trang:**
  - bảng `Hệ thống | Vai trò`
    - máy tìm kiếm | gộp trang gương (mirror pages)
    - Google News | gom bản đăng lại
    - AltaVista, 30 triệu trang | so từng cặp: $10^{15}$ lần
    - tập C4 | lọc trùng dữ liệu huấn luyện
    - Spark MLlib | gần đúng, có thể thiếu
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** trang gương: chỉ hiện một bản trong trang kết quả đầu; trang tổng hợp tin gom các phiên bản một bài báo do nhiều tờ báo đăng lại (Leskovec và cộng sự 2020, §3.1.2). AltaVista 1996: so từng cặp cần cỡ $10^{15}$ phép so, nên hệ thống gom cụm theo shingle (Broder và cộng sự 1997). C4: đoạn 5 từ liên tiếp, giữ cặp ứng viên có Jaccard trên 0,8 (Lee và cộng sự 2022, Phụ lục A). Spark MLlib `approxSimilarityJoin`: mọi cặp trả về có khoảng cách Jaccard nhỏ hơn ngưỡng, nhưng có thể thiếu cặp (tài liệu Apache Spark, mục Locality Sensitive Hashing). Phát hiện đạo văn: SIM vượt ngưỡng chưa đủ để kết luận có sao chép. Nguồn: ghi chú bài giảng Bài 01, §3.1 (bảng ứng dụng).
- **Quyết định:** sửa (vòng 1: hàng AltaVista nêu quy mô so từng cặp). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-06` — Tính chất của độ tương đồng và của $R$

- **Mạch / bước:** mạch 4, tính chất của bài toán (bước 4; Mệnh đề 01.10), mỗi tính chất kèm lý do một dòng và việc nó quyết định trong cách giải.
- **Mục đích:** chuẩn bị bốn quyết định của thuật toán: chỉ xét $i<j$, chỉ đếm giao, kiểm ngưỡng bằng số nguyên, đầu ra có thể cỡ $N^2$.
- **Việc của sinh viên; bằng chứng:** nối mỗi hàng với một dòng của listing kế tiếp.
- **Mặt trang:**
  - "**Mệnh đề.** $C\cup C'\ne\varnothing$, $\tau=a/c$, $a,c$ nguyên, $c>0$:"
  - bảng `Tính chất | Vì sao | Dùng để`
    - $0\le\mathrm{SIM}\le1$; $\mathrm{SIM}=1\iff C=C'$ | $C\cap C'\subseteq C\cup C'$ | chọn $\tau\in[0,1]$
    - $\mathrm{SIM}(C,C')=\mathrm{SIM}(C',C)$ | giao, hợp đối xứng | chỉ xét $i<j$
    - $\lvert R\rvert\le\binom N2$, bằng khi $\tau=0$ | mọi $\mathrm{SIM}\ge0$ | đầu ra cỡ $N^2$
    - $\lvert C\cup C'\rvert=\lvert C\rvert+\lvert C'\rvert-\lvert C\cap C'\rvert$ | giao đếm hai lần | chỉ cần đếm giao
    - $\mathrm{SIM}\ge\tau\iff\lvert C\cap C'\rvert\,c\ge a\,\lvert C\cup C'\rvert$ | nhân với $c\,\lvert C\cup C'\rvert>0$ | kiểm bằng số nguyên
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** (a) $C\cap C'\subseteq C\cup C'$, nên tỷ số không quá 1; (b) giao bằng hợp khi và chỉ khi hai tập bằng nhau; SIM bằng 0 khi và chỉ khi hai tập rời nhau; (d) khi $\tau=0$ mọi cặp đạt ngưỡng, nên riêng việc xuất đã tốn $\binom N2$ bước; (e) nhân hai vế với số dương $c\,\lvert C\cup C'\rvert$ không đổi chiều bất đẳng thức. Hàng công thức hợp là kiến thức tiên quyết, đặt vào bảng vì nó quyết định việc chỉ đếm giao. Nguồn: ghi chú bài giảng Bài 01, §3.1, Mệnh đề 01.10 và chứng minh.
- **Quyết định:** sửa (vòng 1: thêm cột "Vì sao", chứng minh một dòng của mỗi tính chất). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-06`. **Mục tiêu:** 3.

#### `lec01-s04-07` — Duyệt mọi cặp, đếm giao bằng phép trộn

- **Mạch / bước:** mạch 4, ý tưởng (bước 5; tiêu đề dạng câu 8 âm tiết), so với thuật toán đã biết, có lý do đúng của phép trộn.
- **Mục đích:** hai ý: hai vòng lặp lồng như khi đếm cặp; đếm giao bằng thủ tục trộn, tiến con trỏ của phần tử nhỏ hơn không bỏ sót phần tử chung.
- **Việc của sinh viên; bằng chứng:** liệt kê thứ tự sáu ô của lưới; giải thích trên hình vì sao a không chung.
- **Mặt trang:**
  - "Mỗi ô một cặp $i<j$; $\binom N2$ ô."
  - "Trộn (merge procedure) như sắp xếp trộn, chỉ đếm phần tử chung."
  - "$w<w'$: phần còn lại của $C'$ lớn hơn $w$; tiến $p$."
- **Hình:** `y-tuong-xet-cap-slide.svg` (H3, mục 5): lưới tam giác sáu ô; hai danh sách ở lần so 1, ngoặc "đều > a", luật "a < b: tiến p", "bằng: γ + 1", "hết: dừng". Câu khẳng định: dòng thứ ba.
- **Ghi chú diễn giả:** với $N=4$, thứ tự xét: $(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)$, tức $3+2+1=6=\binom42$. Hai con trỏ $p$, $q$ đi song song; khi phần tử đang trỏ $w$ của một danh sách nhỏ hơn phần tử đang trỏ $w'$ của danh sách kia, phần còn lại của danh sách kia đều lớn hơn $w$ vì danh sách tăng ngặt, nên $w$ không chung và tiến con trỏ của nó không bỏ sót. Khác bước trộn của sắp xếp trộn: không ghi ra danh sách mới. Nguồn: ghi chú bài giảng Bài 01, §3.2 (đoạn ý tưởng); Cormen và cộng sự 2022, §2.3.1.
- **Quyết định:** sửa (vòng 1: lý do đúng của phép trộn lên mặt trang; hình H3 vẽ trạng thái lần so 1). **Số đếm:** 30/30. **note-topic-id:** `lec-01-topic-07`. **Mục tiêu:** 3.

#### `lec01-s04-08` — Thuật toán: xét mọi cặp

- **Mạch / bước:** mạch 4, listing (bước 6), một cột; thân chính gọi hai thủ tục con có tên.
- **Mục đích:** viết đủ mọi bước của Thuật toán 01.11 phần vòng ngoài và kiểm ngưỡng, nhãn bước trùng ghi chú.
- **Việc của sinh viên; bằng chứng:** chỉ dòng dùng mỗi tính chất của trang trước; chạy ba nhãn *đếm giao*, *kiểm ngưỡng*, *xuất cặp* ở trang chạy tay vòng ngoài.
- **Mặt trang:**
  - "**Đầu vào:** $C_1,\ldots,C_N$ là danh sách tăng ngặt; $\tau=a/c$, $a,c$ nguyên. **Đầu ra:** các cặp của $\tD R$, xuất dần."

```
XÉT-MỌI-CẶP(C₁, …, C_N, τ)
  nếu N < 2: dừng                       ▷ khởi tạo
  với i ← 1, …, N − 1:
    với j ← i + 1, …, N:
      γ ← TRỘN-ĐẾM-GIAO(Cᵢ, Cⱼ)            ▷ đếm giao
      nếu ĐẠT-NGƯỠNG(γ, |Cᵢ|, |Cⱼ|, τ):   ▷ kiểm ngưỡng
        xuất (i, j)                      ▷ xuất cặp

ĐẠT-NGƯỠNG(γ, |C|, |C′|, τ = a/c)
  trả đúng khi γ·c ≥ a·(|C| + |C′| − γ)
```

- **Hình:** không (listing).
- **Ghi chú diễn giả:** XÉT-MỌI-CẶP là hai vòng lặp của lưới tam giác; mỗi vòng gọi TRỘN-ĐẾM-GIAO (trang kế) rồi ĐẠT-NGƯỠNG. ĐẠT-NGƯỠNG là tính chất (e) với hợp tính từ giao, nên không dựng hợp. Dừng: hai vòng lặp chạy đúng $\binom N2$ vòng. Trường hợp biên: $N<2$ trả rỗng; $\tau=0$ xuất mọi cặp; $\tau=1$ xuất đúng các cặp $C_i=C_j$. Nguồn: ghi chú bài giảng Bài 01, §3.2, Thuật toán 01.11.
- **Quyết định:** tách (vòng 1, quy tắc 7: listing hai cột ở v1 làm dòng xuống dòng ở 1600 px; nay một cột, 10 dòng, dòng dài nhất 52 ký tự). **Số đếm:** 19/40 (chữ ngoài `pre`). **note-topic-id:** `lec-01-topic-07`. **Mục tiêu:** 3.

#### `lec01-s04-09` — Thuật toán: thủ tục trộn đếm giao

- **Mạch / bước:** mạch 4, listing (bước 6), thủ tục con TRỘN-ĐẾM-GIAO, một cột.
- **Mục đích:** viết đủ thủ tục trộn; chú thích "so hai phần tử đang trỏ" đặt ở dòng so thật sự.
- **Việc của sinh viên; bằng chứng:** dự đoán con trỏ tiến ở lần so đầu của cặp $(1,2)$ (trang chạy tay kế tiếp).
- **Mặt trang:**
  - "**Đầu vào:** $C$, $C'$ tăng ngặt. **Đầu ra:** $\gamma=\lvert C\cap C'\rvert$."
  - "**Điều kiện dừng:** một con trỏ đi hết danh sách."

```
TRỘN-ĐẾM-GIAO(C, C′)
  p ← 1; q ← 1; γ ← 0                     ▷ khởi tạo
  trong khi p ≤ |C| và q ≤ |C′|:
    w ← C[p]; w′ ← C′[q]
    nếu w = w′:             ▷ so hai phần tử đang trỏ
      γ ← γ + 1; p ← p + 1; q ← q + 1
    ngược lại nếu w < w′: p ← p + 1
    ngược lại: q ← q + 1
  trả γ
```

- **Hình:** không (listing).
- **Ghi chú diễn giả:** một phép so trả $<$, $=$ hay $>$; mỗi lần so tiến ít nhất một con trỏ, nên thủ tục dừng sau không quá $\lvert C\rvert+\lvert C'\rvert$ lần so. Khi bằng nhau, phần tử chung được đếm và cả hai con trỏ tiến; khi khác, con trỏ của phần tử nhỏ hơn tiến. Nguồn: ghi chú bài giảng Bài 01, §3.2, Thuật toán 01.11.
- **Quyết định:** thêm (vòng 1, quy tắc 7: tách khỏi trang listing chính). **Số đếm:** 19/40 (chữ ngoài `pre`). **note-topic-id:** `lec-01-topic-07`. **Mục tiêu:** 3.

#### `lec01-s04-10` — Ví dụ: xét mọi cặp trên ba tập, trộn $C_1$ với $C_2$ ▶

- **Mạch / bước:** mạch 4, chạy tay (NT-DSFA-14 bước 6), phần TRỘN-ĐẾM-GIAO; `data-handrun="true"`; `ex-grid2` (hình trái, bảng phải).
- **Mục đích:** chạy bảy lần *so hai phần tử đang trỏ* của vòng $(1,2)$, hình và bảng hiện cùng lượt.
- **Việc của sinh viên; bằng chứng:** đoán con trỏ tiến trước mỗi lần bấm; $\gamma=3$ sau 7 lần so; h không được so.
- **Đối tượng; kiến thức đầu vào:** TRỘN-ĐẾM-GIAO (trang trước); $C_1$, $C_2$ (trang tập shingle).
- **Mặt trang:**
  - "Vòng 1 của XÉT-MỌI-CẶP: cặp $(1,2)$, *đếm giao*."
  - bảng `Lần so | So | Tiến | $\gamma$` (hàng 0 hiện sẵn, mỗi hàng sau một fragment)
    - 0 | | $p=q=1$ | 0
    - 1 | $\mathrm a<\mathrm b$ | $p$ | 0
    - 2 | $\mathrm c>\mathrm b$ | $q$ | 0
    - 3 | $\mathrm c=\mathrm c$ | $p$, $q$ | 1
    - 4 | $\mathrm d=\mathrm d$ | $p$, $q$ | 2
    - 5 | $\mathrm f>\mathrm e$ | $q$ | 2
    - 6 | $\mathrm f<\mathrm g$ | $p$ | 2
    - 7 | $\mathrm g=\mathrm g$ | $p$, $q$ | 3
  - "$C_1$ hết: dừng; $\tA{\gamma}=3$ sau 7 lần so."
- **Hình:** `tron-dem-giao-slide.svg` và `tron-dem-giao-run-1.svg` … `-run-7.svg` (H1, mục 5), trong `figure.handrun-stack`.
- **Fragment** (8 lượt, `data-handrun`): lượt $k=1..7$ hiện hàng $k$ của bảng cùng lớp `run-k` của hình (mỗi lượt là một lần *so hai phần tử đang trỏ*; cột chung tô `term-a` ở lượt 3, 4, 7); lượt 8 hiện dòng kết quả.
- **Ghi chú diễn giả:** mỗi lần so tiến ít nhất một con trỏ; ba lần bằng nhau tiến cả hai và tăng $\gamma$. Sau lần so 7, con trỏ $p$ đã đi hết $C_1$, vòng lặp dừng; h của $C_2$ không được so. Bảy lần so nằm giữa $\min(5,6)=5$ và $5+6=11$, đúng cận của Bổ đề trộn ở trang Tính đúng. Nguồn: ghi chú bài giảng Bài 01, §3.2, Ví dụ 01.5 (bảng vết trộn) và hình thủ tục trộn.
- **Quyết định:** sửa (vòng 1, quy tắc 2 ưu tiên 1: khôi phục bộ lớp chạy tay; bảng gọn bốn cột theo tên con trỏ của listing; thêm hàng 0 *khởi tạo*). **Số đếm:** 20/30 (đủ fragment). **note-topic-id:** `lec-01-topic-07`. **Mục tiêu:** 3.

#### `lec01-s04-11` — Ví dụ: xét mọi cặp trên ba tập, vòng ngoài ▶

- **Mạch / bước:** mạch 4, chạy tay phần XÉT-MỌI-CẶP; `data-handrun="true"`; `ex-grid2`.
- **Mục đích:** ba vòng *đếm giao*, *kiểm ngưỡng*, *xuất cặp*; tổng số lần so; bất biến hiện trên lưới.
- **Việc của sinh viên; bằng chứng:** kiểm ngưỡng bằng số nguyên mỗi vòng; tổng $7+5+7=19$; đầu ra $\{(1,3)\}$.
- **Mặt trang:**
  - "Ba tập đầu: $C_3=C_1$, $\tau=1/2$, $a=1$, $c=2$."
  - bảng `Vòng | Cặp | $\gamma$ | Lần so | Kiểm ngưỡng | Đã xuất $\mathcal O_\ell$`
    - 0 | | | | | $\varnothing$
    - 1 | $(1,2)$ | 3 | 7 | $3\cdot2=6<1\cdot(5+6-3)=8$, không | $\varnothing$
    - 2 | $(1,3)$ | 5 | 5 | $5\cdot2=10\ge1\cdot(5+5-5)=5$, xuất | $\{(1,3)\}$
    - 3 | $(2,3)$ | 3 | 7 | $6<8$, không | $\{(1,3)\}$
  - "Tổng $7+5+7=19$ lần so; đầu ra $\{(1,3)\}=\tD R$ của ba tập."
- **Hình:** `xet-cap-ba-tap-slide.svg` và `-run-1.svg` … `-run-3.svg` (H2, mục 5), trong `figure.handrun-stack`.
- **Fragment** (4 lượt): lượt $\ell=1,2,3$ hiện hàng vòng $\ell$ cùng lớp `run-ℓ` (lượt 2: ô (1,3) và ô "Đã xuất" viền đậm); lượt 4 hiện dòng tổng.
- **Ghi chú diễn giả:** hợp của $(1,2)$ là $5+6-3=8$; của $(1,3)$ là $5+5-5=5$. Vòng 1 dùng lại bảy lần so của trang trước. Với ba tập, $R$ chỉ còn $(1,3)$ vì $(2,4)$ cần $C_4$. Cột "Đã xuất" sau vòng $\ell$ là $R\cap\mathcal S_\ell$ (ngoặc $\mathcal S_3$ trên hình), chính là bất biến của trang Tính đúng. Cách khác: $\mathrm{SIM}(C_1,C_2)=\mathrm{SIM}(C_2,C_3)=3/8<1/2$, $\mathrm{SIM}(C_1,C_3)=1$. Hàm `xet_moi_cap` của ghi chú in `[(1, 3)] 19`. Nguồn: ghi chú bài giảng Bài 01, §3.2, Ví dụ 01.5; §3.3 (hàm `xet_moi_cap`).
- **Quyết định:** sửa (vòng 1: thêm hình H2 hiện dần; hàng vòng 1 ghi đủ phép kiểm ngưỡng; cột $\mathcal O_\ell$). **Số đếm:** 28/30 (đủ fragment). **note-topic-id:** `lec-01-topic-07`. **Mục tiêu:** 3.

#### `lec01-s04-12` — Cài đặt xét mọi cặp: các điểm cần lưu ý

- **Mạch / bước:** mạch 4, cài đặt (bước 7): chỉ điểm cần lưu ý, mỗi điểm kèm hậu quả khi bỏ qua, không đoạn mã (NT-DSFA-16 (e)).
- **Mục đích:** ba điểm của §3.3 ghi chú.
- **Việc của sinh viên; bằng chứng:** giải thích vì sao phép so số thực loại sai cặp có $\mathrm{SIM}=\tau$.
- **Mặt trang:**
  - danh sách
    - "Sắp mỗi tập một lần trước vòng lặp, không sắp lại mỗi cặp."
    - "Kiểm bằng số nguyên $a$, $c$: số thực $1-0{,}7$ lớn hơn $0{,}3$, cặp $\mathrm{SIM}=3/10$ bị loại sai."
    - "Xuất cặp ngay: không giữ $\tD R$ trong bộ nhớ."
- **Hình:** không.
- **Ghi chú diễn giả:** trong Python, mỗi tập lưu bằng danh sách đã sắp, không lặp; hàm `dat_nguong` so `gamma * c >= a * (l1 + l2 - gamma)`. Phép trừ số thực `1-0.7` cho `0.30000000000000004`, nên `3/10 >= tau` sai dù hai số bằng nhau về toán. Xuất ngay qua hàm `xuat`; chỉ số Python đếm từ 0, cặp xuất ra đánh chỉ số từ 1. TRỘN-ĐẾM-GIAO trả kèm số lần so để kiểm số đo với cận chi phí. Mã đầy đủ ở ghi chú (khối thu gọn `tron_dem_giao`, `dat_nguong`, `xet_moi_cap`). Nguồn: ghi chú bài giảng Bài 01, §3.3.
- **Quyết định:** sửa (vòng 1: mỗi điểm một hậu quả; giá trị số không viết bằng phông mã). **Số đếm:** 39/40. **note-topic-id:** `lec-01-topic-08`. **Mục tiêu:** 3.

#### `lec01-s04-13` — Tính đúng: thủ tục trộn đếm đúng giao

- **Mạch / bước:** mạch 4, đánh giá (bước 8): Bổ đề 01.13, bất biến của thủ tục trộn; trần 50 (NT-DSFA-16 (c)). Đặt trước mệnh đề chính để gỡ giả thiết "kiểm ngưỡng chính xác".
- **Mục đích:** chứng minh TRỘN-ĐẾM-GIAO trả $\lvert C\cap C'\rvert$, cùng hai cận số lần so dùng cho chi phí.
- **Việc của sinh viên; bằng chứng:** kiểm hai cận trên vết trộn: $5\le7\le11$.
- **Mặt trang:**
  - "**Bổ đề.** $C$, $C'$ tăng ngặt: TRỘN-ĐẾM-GIAO trả $\gamma=\lvert C\cap C'\rvert$ sau $m$ lần so:"
  - $$\min(\lvert C\rvert,\lvert C'\rvert)\le m\le\lvert C\rvert+\lvert C'\rvert$$
  - "**Bất biến:** $\gamma$ đếm phần tử chung đã qua; đầu tiên $\gamma=0$."
  - danh sách:
    - "Duy trì: $w<w'$ thì phần còn lại của $C'$ lớn hơn $w$, nên $w\notin C'$."
    - "Kết thúc: một danh sách hết, không còn phần tử chung."
- **Hình:** không (hình trộn ở trang chạy tay ngay trước).
- **Ghi chú diễn giả:** trường hợp $w>w'$ đối xứng; nếu $w=w'$, phần tử chung được đếm đúng một lần rồi cả hai con trỏ qua nó. Kết thúc: mọi phần tử còn lại của danh sách kia lớn hơn mọi phần tử của danh sách đã hết. Cận trên: mỗi lần so tiến ít nhất một con trỏ, tổng số bước tiến không quá $\lvert C\rvert+\lvert C'\rvert$. Cận dưới: thủ tục chỉ dừng khi một con trỏ đi hết, mỗi lần so tiến mỗi con trỏ nhiều nhất một bước, nên ít nhất $\min(\lvert C\rvert,\lvert C'\rvert)$ lần so. $\gamma$ đúng, cùng tính chất (e), cho phép ĐẠT-NGƯỠNG kiểm ngưỡng chính xác; đó là giả thiết của mệnh đề ở trang sau. Nguồn: ghi chú bài giảng Bài 01, §3.4, Bổ đề 01.13 và chứng minh.
- **Quyết định:** sửa (vòng 1: lên trước mệnh đề chính; thêm cận dưới và bước duy trì; giữ giả thiết tăng ngặt theo quy tắc 7). **Số đếm:** 50/50 (ngoại lệ `SYLL40`, mục 11). **note-topic-id:** `lec-01-topic-09`. **Mục tiêu:** 3.

#### `lec01-s04-14` — Tính đúng: xét mọi cặp

- **Mạch / bước:** mạch 4, đánh giá (bước 8): Mệnh đề 01.12, bất biến vòng lặp; trần 50 (NT-DSFA-16 (c)).
- **Mục đích:** chứng minh thuật toán xuất đúng $R$, mỗi cặp một lần, bằng ba phần khởi tạo, duy trì, kết thúc.
- **Việc của sinh viên; bằng chứng:** đọc bất biến trên cột "Đã xuất" và ngoặc $\mathcal S_3$ của trang chạy tay vòng ngoài; trả lời câu hỏi Bài tập 01.4 ở ghi chú diễn giả và về nhà.
- **Mặt trang:**
  - "**Mệnh đề.** $C_i$ tăng ngặt, $\tau=a/c$: XÉT-MỌI-CẶP xuất đúng $\tD R$, mỗi cặp một lần."
  - "**Bất biến:** đã xuất $\mathcal O_\ell=\tD R\cap\mathcal S_\ell$, $\mathcal S_\ell$: $\ell$ cặp đầu."
  - danh sách:
    - "Khởi tạo: $\mathcal O_0$, $\mathcal S_0$ rỗng."
    - "Duy trì: cặp thứ $\ell+1$ chưa từng xét, xuất khi và chỉ khi thuộc $\tD R$."
    - "Kết thúc: $\mathcal S_{\binom N2}$ gồm mọi cặp $i<j$."
- **Hình:** không (bất biến đã hiện trên lưới và cột "Đã xuất" của trang chạy tay vòng ngoài; hình bất biến riêng bị bác bỏ, mục 15).
- **Ghi chú diễn giả:** phép kiểm "thuộc $R$" chính xác nhờ Bổ đề trộn ở trang trước. Mỗi vòng ứng với $(i,j)$, $1\le i\le N-1$, $i+1\le j\le N$, tương đương $1\le i<j\le N$: các vòng ứng một–một với các cặp, số vòng $\sum_{i=1}^{N-1}(N-i)=\binom N2$, hữu hạn nên thuật toán dừng. Duy trì: nếu SIM $\ge\tau$ thì $(i,j)\in R$ được xuất một lần và $\mathcal O_{\ell+1}=R\cap\mathcal S_{\ell+1}$; nếu không thì không xuất và đẳng thức vẫn giữ. Kết thúc: $\mathcal O=R$. Khi phép so làm tròn, cặp có SIM bằng $\tau$ có thể bị bỏ và bất biến hỏng. Câu hỏi (Bài tập 01.4): vòng trong bắt đầu từ $j=1$ thì phần nào của chứng minh hỏng? Lời giải: các vòng không còn ứng một–một với các cặp $i<j$; $(1,1)$ luôn được xuất vì $\mathrm{SIM}(C_1,C_1)=1$. Nguồn: ghi chú bài giảng Bài 01, §3.4, Mệnh đề 01.12 và chứng minh; Bài tập 01.4; Cormen và cộng sự 2022, §2.1.
- **Quyết định:** sửa (vòng 1: duy trì có lập luận "cặp mới chưa từng xét"; giữ giả thiết tăng ngặt và $\tau=a/c$; câu hỏi của Bài tập 01.4 ở ghi chú diễn giả và bài tập về nhà vì mặt trang đã gần trần 50). **Số đếm:** 50/50. **note-topic-id:** `lec-01-topic-09`. **Mục tiêu:** 3.

#### `lec01-s04-15` — Chi phí: xét mọi cặp

- **Mạch / bước:** mạch 4, đánh giá (bước 8): Mệnh đề 01.14; mở bằng "Mô hình:" và bảng NT-DSFA-3.
- **Mục đích:** đếm bước × số lần × chi phí mỗi lần, rồi nêu tốt nhất, xấu nhất, bộ nhớ.
- **Việc của sinh viên; bằng chứng:** cận $N(N-1)L$ của ba tập với $L=6$: 36, số đo 19 (ghi chú diễn giả).
- **Mặt trang:**
  - "**Mô hình:** số lần so; $C_i$ không rỗng, $\lvert C_i\rvert\le L$."
  - bảng `Bước | Số lần | Chi phí mỗi lần | Đóng góp`
    - khởi tạo | 1 | $O(1)$ | $O(1)$
    - đếm giao | $\binom N2$ | $\le2L$ | $\le N(N-1)L$
    - kiểm ngưỡng | $\binom N2$ | $O(1)$ | $O(N^2)$
    - xuất cặp | $\lvert R\rvert$ | $O(1)$ | $O(\lvert R\rvert)$
  - "**Mệnh đề.** Xấu nhất $O(N^2L)$; tốt nhất $\Omega(N^2)$; bộ nhớ ngoài các tập $O(1)$."
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** cận trên: mỗi vòng không quá $\lvert C_i\rvert+\lvert C_j\rvert\le2L$ lần so (Bổ đề trộn), nên tổng $\binom N2\cdot2L=N(N-1)L\le N^2L$. Tốt nhất: mỗi vòng ít nhất $\min(\lvert C_i\rvert,\lvert C_j\rvert)\ge1$ lần so vì tập không rỗng, nên tổng ít nhất $\binom N2$ trên mọi đầu vào. Bộ nhớ: ngoài các tập, chỉ giữ $i$, $j$, $\gamma$, hai con trỏ, vì mỗi cặp xuất ngay. Ba tập: cận $3\cdot2\cdot6=36$, số đo 19. Nguồn: ghi chú bài giảng Bài 01, §3.4, Mệnh đề 01.14 và chứng minh; §3.2 (bảng chi phí của Thuật toán 01.11).
- **Quyết định:** sửa (vòng 1: tiêu đề cột theo NT-DSFA-3; nhãn tốt nhất, xấu nhất; "ngoài các tập"; trường hợp trung bình chưa có trong ghi chú, đề xuất ở mục 13). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-09`. **Mục tiêu:** 3.

#### `lec01-s04-16` — Chi phí trên kho một triệu tài liệu

- **Mạch / bước:** mạch 4, đánh giá (bước 8): Ví dụ 01.6, công thức trung tâm có chú giải và dòng thay số (NT31); trả lời câu hỏi tập trung của mạch và phần "xét mọi cặp" của câu hỏi trung tâm; câu cầu nối sang cải tiến.
- **Mục đích:** đổi hai cận ra số lần so và ngày; nêu vì sao chỉ bớt cặp mới nhanh hơn.
- **Việc của sinh viên; bằng chứng:** tính $499\,999\,500\,000\cdot500$ và chia cho $10^9$, rồi cho $86\,400$.
- **Mặt trang:**
  - "$N=10^6$, mọi $\lvert C_i\rvert=L=500$, $10^9$ lần so mỗi giây."
  - $$\binom{10^6}{2}=499\,999\,500\,000$$
  - $$\underbrace{\binom{10^6}{2}}_{(1)}\cdot\underbrace{500}_{(2)}\approx2{,}5\times10^{14},\qquad\binom{10^6}{2}\cdot\underbrace{1000}_{(3)}\approx5\times10^{14}$$
  - chú giải `.formula-legend`: "(1) số vòng · (2) ít nhất · (3) nhiều nhất"
  - $$\frac{2{,}5\times10^{14}}{10^9}=2{,}5\times10^5\ \mathrm s,\qquad\frac{2{,}5\times10^5\ \mathrm s}{86\,400\ \mathrm s}\approx2{,}89$$
  - "**Kết luận:** 2,89–5,79 ngày; số vòng cố định, chỉ bớt cặp."
- **Hình:** không.
- **Ghi chú diễn giả:** (2) và (3) là số lần so ít nhất và nhiều nhất mỗi vòng. Số vòng $\binom{10^6}{2}=499\,999\,500\,000$; cận dưới $249\,999\,750\,000\,000$ lần so, tức $249\,999{,}75$ giây, khoảng 2,89 ngày; cận trên $499\,999{,}5$ giây, khoảng 5,79 ngày. Mọi tập nằm trong bộ nhớ, nên giới hạn ở khối lượng tính toán. Số vòng không đổi theo dữ liệu và mỗi vòng ít nhất một lần so, nên phần xác minh bớt cặp thay cho bớt lần so mỗi cặp. Kho tăng lên $10^7$ tài liệu: số vòng tăng khoảng $100{,}0001$ lần. Thực hành: khi chia trên nhiều máy, hệ thống còn đếm chi phí truyền thông của MapReduce (CS246 01-intro, trang chiếu 67–69). Nguồn: ghi chú bài giảng Bài 01, §3.4, Ví dụ 01.6, Nhận xét 01.15, câu hỏi tự kiểm tra 3 của §3.
- **Quyết định:** sửa (vòng 1: chú giải nêu số đo của mỗi số hạng; số cặp đã đoán ở trang Vấn đề trung tâm lên công thức hiển thị (Đ16); phép đổi ra ngày lên mặt trang; kết luận nối sang cải tiến). **Số đếm:** 28/40. **note-topic-id:** `lec-01-topic-09`. **Mục tiêu:** 3.

#### `lec01-s04-17` — Bài tập: mọi ngưỡng giữ một cặp

- **Mạch / bước:** mạch 4, bài tập cuối mạch (bước 10; Bài tập 01.5) và câu hỏi của mạch (NT33, chọn đáp án; phương án sai ứng với làm tròn và với "gần ngưỡng thì giữ"); "Lời giải:" trên mặt trang (trần 40).
- **Mục đích:** dùng phép so số nguyên của tính chất (e) cho một cặp và một ngưỡng.
- **Việc của sinh viên; bằng chứng:** chọn (B); $\tau\in[0,3/8]$; $3c\ge8a$.
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi:** cặp $(1,2)$: giao 3, hợp 8. Với $\tau=2/5$, cặp có thuộc $\tD R$?"
  - danh sách: "(A) có, vì $3/8$ gần $2/5$" ; "(B) không" ; "(C) tùy cách làm tròn"
  - `<p>` "**Lời giải:** (B); $a=2$, $c=5$:"
  - $$3\cdot5=15<16=8\cdot2$$
  - "Giữ khi và chỉ khi $3c\ge8a$, tức $\tau\le3/8$."
- **Hình:** không.
- **Ghi chú diễn giả:** ĐẠT-NGƯỠNG so hai số nguyên nên không có làm tròn; phương án (C) là lỗi của phép so số thực ở trang cài đặt. Cách khác: $\tau=3/8$ cho $3\cdot8=24\ge8\cdot3=24$, cặp được giữ vì định nghĩa dùng dấu $\ge$. Về nhà: Bài tập 01.4 (vòng trong bắt đầu từ $j=1$ xuất $(1,1)$). Nguồn: ghi chú bài giảng Bài 01, §3.4, Bài tập 01.5.
- **Quyết định:** sửa (vòng 1: phương án thành danh sách; lời giải là `<p>` riêng). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-09`. **Mục tiêu:** 3.

### Mạch 5 — Ứng viên và xác minh (`#/5`, 8 trang, 15 phút)

Cải tiến của XÉT-MỌI-CẶP theo vòng rút gọn mở rộng (NT-DSFA-14 bước 9; lệnh riêng Bài 01): giới hạn có số và ý tưởng có hình, câu hỏi tập trung (`s05-01`) → listing XÁC-MINH gọi lại hai thủ tục con, một dòng cài đặt (`s05-02`) → chạy tay ▶ trên lưới tam giác (`s05-03`) → tính chất, câu hỏi của mạch (`s05-04`) → chi phí và điều kiện rẻ hơn (`s05-05`) → độ thu hồi (`s05-06`) → ví dụ kiểm chiều đảo (`s05-07`).

#### `lec01-s05-00` — Ứng viên và xác minh (trang tiêu đề mạch, điểm vào mạch 5)

- **Mặt trang:** "5." trong `span.strand-number`; `h2` "Ứng viên và xác minh"; `p.strand-keys` "tập cặp ứng viên · thủ tục xác minh · ứng viên giả và cặp bỏ sót · tập ứng viên chứa tập kết quả · độ thu hồi".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** thuật toán xét mọi cặp để lại một giới hạn: số vòng $\binom N2$ không phụ thuộc dữ liệu và mỗi vòng tốn ít nhất một lần so, nên chỉ bớt cặp mới nhanh hơn. Cải tiến giữ nguyên hai thủ tục con, chỉ chạy vòng lặp trên một tập ứng viên, và chứng minh khi nào kết quả vẫn đủ. Phần sau nối tập ứng viên với Bài 05–06.
- **Quyết định:** sửa (vòng 1: cụm khóa bằng lời). **Số đếm:** 0. **note-topic-id:** `lec-01-topic-10`. **Mục tiêu:** 4.

#### `lec01-s05-01` — Chỉ xác minh các cặp ứng viên

- **Mạch / bước:** mạch 5, ý tưởng của cải tiến (tiêu đề dạng câu 9 âm tiết), giới hạn có số trên hình, cặp "như … nhưng …", câu hỏi tập trung (NT13).
- **Mục đích:** nêu ý tưởng: chọn trước tập $A$ nhỏ bằng một bộ lọc rẻ, chỉ tính SIM chính xác trên $A$.
- **Việc của sinh viên; bằng chứng:** dự đoán đầu ra trên bốn tập khi $A=\{(1,2),(1,3)\}$ (kiểm ở trang chạy tay).
- **Mặt trang:**
  - "Như XÉT-MỌI-CẶP, nhưng chỉ duyệt tập cặp ứng viên (candidate pair) $\tC A$ nhỏ, rồi xác minh (verification)."
  - `div.box.question-box`: "**Câu hỏi:** tốn bao nhiêu, thiếu cặp nào, khi nào đủ $\tD R$?"
- **Hình:** `loc-xac-minh-slide.svg` (mục 5): "mọi cặp" với "≥ 2,89 ngày" và "bốn tập: 39 lần so"; "bộ lọc rẻ", "Bài 05–06"; "tập A nhỏ"; "xác minh"; "R̂: đầu ra". Câu khẳng định: dòng thứ nhất.
- **Ghi chú diễn giả:** trên bốn tập, xét mọi cặp tốn 39 lần so và trả $R=\{(1,3),(2,4)\}$. Giả sử một bước chọn nhanh chỉ đề cử $(1,2)$ và $(1,3)$. Ba câu hỏi trong hộp trả lời lần lượt ở trang chạy tay, trang mệnh đề và trang chi phí. Cách tạo $A$ không bàn ở bài này; Bài 05–06 tạo $A$ bằng chữ ký và băm. Con số 2,89 ngày là của kho $10^6$ tài liệu. Nguồn: ghi chú bài giảng Bài 01, §4 (mở mục), §4.1 (đoạn ý tưởng).
- **Quyết định:** sửa (vòng 1: thêm hình luồng lọc rồi xác minh; câu hỏi tập trung lên mặt trang; vòng 2: nhãn hình "mỗi cặp ≥ 1 so", "số cặp cố định", "có thể sót", "bốn tập: 2 cặp", "bốn tập: 12 so"; câu khẳng định giữ nguyên vì trần 30). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-10`. **Mục tiêu:** 4.

#### `lec01-s05-02` — Thuật toán: xác minh

- **Mạch / bước:** mạch 5, listing, một cột; gọi lại TRỘN-ĐẾM-GIAO và ĐẠT-NGƯỠNG; một dòng cài đặt.
- **Mục đích:** viết đủ Thuật toán 01.16; chỉ chỗ khác XÉT-MỌI-CẶP.
- **Việc của sinh viên; bằng chứng:** chỉ ra dòng duy nhất khác XÉT-MỌI-CẶP.
- **Mặt trang:**
  - "**Đầu vào:** $\tC A$; $C_i$ tăng ngặt, $\tau=a/c$. **Đầu ra:** $\widehat R$, cặp của $\tC A$ đạt ngưỡng."
  - "Khác XÉT-MỌI-CẶP: duyệt $\tC A$, không khởi tạo; dừng sau $\lvert\tC A\rvert$ vòng."
  - "**Nhắc lại:** ĐẠT-NGƯỠNG:" $$\tA\gamma\,c\ \ge\ a\,\bigl(\lvert C_i\rvert+\lvert C_j\rvert-\tA\gamma\bigr)$$

```
XÁC-MINH(A, C₁, …, C_N, τ)
  với mỗi (i, j) ∈ A:
    γ ← TRỘN-ĐẾM-GIAO(Cᵢ, Cⱼ)            ▷ đếm giao
    nếu ĐẠT-NGƯỠNG(γ, |Cᵢ|, |Cⱼ|, τ):   ▷ kiểm ngưỡng
      xuất (i, j)                      ▷ xuất cặp
```

- **Hình:** không (listing).
- **Ghi chú diễn giả:** $A$ gồm các cặp $i<j$; vòng lặp chạy đúng $\lvert A\rvert$ lần. Bước *đếm giao* và *kiểm ngưỡng* giữ nguyên, nên mọi kết quả về hai thủ tục con dùng lại được. Trong ghi chú, hàm `xac_minh` gọi lại `tron_dem_giao`, `dat_nguong`. Nguồn: ghi chú bài giảng Bài 01, §4.1, Thuật toán 01.16.
- **Quyết định:** sửa (vòng 1: dòng so sánh với XÉT-MỌI-CẶP và dòng cài đặt lên mặt trang; bố cục hai cột so sánh bị bác bỏ, mục 15; vòng 2: đầu vào ghi đủ giả thiết; điều kiện dừng; nhắc lại phép kiểm ngưỡng nguyên; "tạo $A$ tính riêng" ở dòng Mô hình của trang chi phí). **Số đếm:** 29/40 (chữ ngoài `pre`). **note-topic-id:** `lec-01-topic-10`. **Mục tiêu:** 4.

#### `lec01-s05-03` — Ví dụ: xác minh trên bốn tập ▶

- **Mạch / bước:** mạch 5, chạy tay (Ví dụ 01.7), ví dụ làm tay của mạch (NT23); `data-handrun="true"`; `ex-grid2`.
- **Mục đích:** chạy hai vòng của XÁC-MINH trên lưới sáu cặp; gọi tên ứng viên giả và cặp bỏ sót trên hình; so số lần so với xét mọi cặp.
- **Việc của sinh viên; bằng chứng:** trước lượt 1, nhìn lưới: cặp nào sẽ được xuất, cặp nào đạt ngưỡng mà không được xét; kiểm: $\widehat R=\{(1,3)\}$ sau 12 lần so; $(1,2)$ bị loại; $(2,4)$ không được xét.
- **Mặt trang:**
  - "$\tC A=\{(1,2),(1,3)\}$; bốn tập, $\tau=1/2$."
  - bảng `Cặp | $\gamma$ | Lần so | Kiểm ngưỡng | Kết quả`
    - $(1,2)$ | 3 | 7 | $3\cdot2<1\cdot8$ | loại
    - $(1,3)$ | 5 | 5 | $5\cdot2\ge1\cdot5$ | xuất
  - "12 lần so, so với 39 của xét mọi cặp; $(2,4)$ bị bỏ sót."
- **Hình:** `luoi-xac-minh-slide.svg` và `-run-1.svg` … `-run-5.svg` (mục 5), trong `figure.handrun-stack`: lưới sáu ô, mỗi ô SIM và số lần so (tổng 39), vòng $A$, hộp $\widehat R$, vòng $R$ ở lớp cuối.
- **Fragment** (5 lượt): 1. ô $(1,2)$ của bảng (cặp, $\gamma$, lần so) + lớp `run-1` (*đếm giao*); 2. ô kiểm ngưỡng và kết quả "loại" + lớp `run-2` (nhãn "ứng viên giả"); 3. ô cặp, $\gamma$, lần so của $(1,3)$ (*đếm giao*) + lớp `run-3`; 4. ô kiểm ngưỡng và kết quả "xuất" của $(1,3)$ + lớp `run-4` (*kiểm ngưỡng*, *xuất cặp*); 5. dòng kết quả + lớp `run-5` (vòng $\tD R$, "bỏ sót", bốn ô "0 lần so").
- **Ghi chú diễn giả:** $(1,2)$: $\gamma=3$ sau 7 lần so, $3\cdot2=6<1\cdot8$, loại; $(1,3)$: $\gamma=5$ sau 5 lần so, $5\cdot2=10\ge1\cdot5$, xuất. Số lần so của sáu cặp trên lưới: $7+5+7+7+6+7=39$. Ứng viên giả: được chọn nhưng không đạt ngưỡng, bước xác minh loại nó. Cặp bỏ sót: đạt ngưỡng nhưng không được chọn, không bước nào sau đó tìm lại. Hàm `xac_minh` in `[(1, 3)] 12`. Nguồn: ghi chú bài giảng Bài 01, §4.1, Ví dụ 01.7 và hình ứng viên–xác minh.
- **Quyết định:** sửa (vòng 1, quy tắc 2 ưu tiên 2: lưới tam giác thay hình sáu cặp rời; năm lượt theo nhãn bước; tên tiếng Anh là dòng nhãn riêng trên hình; vòng 2: ô mẫu chú giải "SIM · lần so"; kiểm ngưỡng ở hai tầng (tỷ số trên hình, phép so nguyên trong bảng); lượt 3–4 cùng nhịp với hàng $(1,2)$; dự đoán ở lớp 0). **Số đếm:** 27/30 (đủ fragment). **note-topic-id:** `lec-01-topic-10`. **Mục tiêu:** 4.

#### `lec01-s05-04` — Xác minh trả đúng $A\cap R$

- **Mạch / bước:** mạch 5, tính chất của cải tiến (Mệnh đề 01.17) có lý do một dòng, và câu hỏi của mạch (NT33, một kết luận cụ thể).
- **Mục đích:** ba kết luận; vì sao bước xác minh không bù được cặp bỏ sót.
- **Việc của sinh viên; bằng chứng:** trả lời "không" và chỉ ra kết luận (a).
- **Mặt trang:**
  - "**Mệnh đề.** Với $C_i$ tăng ngặt, $\tau=a/c$, mọi $\tC A$:"
  - $$\text{(a)}\ \widehat R=\tC A\cap\tD R;\qquad\text{(b)}\ \widehat R\subseteq\tD R;\qquad\text{(c)}\ \widehat R=\tD R\iff\tD R\subseteq\tC A$$
  - "Kiểm ngưỡng chính xác: xuất khi và chỉ khi thuộc $\tC A$ và $\tD R$."
  - `div.box.question-box`: "**Câu hỏi:** kiểm ngưỡng chính xác hơn có tìm lại được $(2,4)$?" ; `<p>` "**Lời giải:** không, $(2,4)\notin\tC A$."
- **Hình:** không (vòng $A$, $R$ ở trang chạy tay ngay trước; hình hai vòng riêng bị bác bỏ, mục 15).
- **Ghi chú diễn giả:** (a): bước kiểm ngưỡng trả đúng khi và chỉ khi SIM $\ge\tau$ (Bổ đề trộn và tính chất (e)), nên $(i,j)\in\widehat R$ khi và chỉ khi $(i,j)\in A$ và $(i,j)\in R$. (b) vì $A\cap R\subseteq R$. (c) chiều đảo: $R\subseteq A$ cho $A\cap R=R$; chiều thuận: $R=A\cap R\subseteq A$. Muốn bớt cặp bỏ sót, bước chọn phải đề cử nhiều cặp hơn, và chi phí xác minh tăng theo. Nguồn: ghi chú bài giảng Bài 01, §4.1, Mệnh đề 01.17 và chứng minh.
- **Quyết định:** sửa (vòng 1: ba kết luận thành một công thức hiển thị; giữ giả thiết; lý do một dòng; lời giải là `<p>` riêng; vòng 2: dòng lý do nêu vì sao (a) đúng; lời giải ngắn trỏ vào (a); chú giải vùng theo công thức không thêm vì trần 40). **Số đếm:** 38/40. **note-topic-id:** `lec-01-topic-10`. **Mục tiêu:** 4.

#### `lec01-s05-05` — Chi phí: xác minh

- **Mạch / bước:** mạch 5, chi phí của cải tiến; "Mô hình:" và bảng NT-DSFA-3; điều kiện rẻ hơn có chú giải số hạng.
- **Mục đích:** đếm chi phí theo $\lvert A\rvert$, nêu điều kiện rẻ hơn xét mọi cặp trên mọi đầu vào.
- **Việc của sinh viên; bằng chứng:** bốn tập: cận $2\cdot6\cdot2=24$, số đo 12.
- **Mặt trang:**
  - "**Mô hình:** số lần so; $\lvert C_i\rvert\le L$; tạo $\tC A$ tính riêng."
  - bảng `Bước | Số lần | Chi phí mỗi lần | Đóng góp`
    - đếm giao | $\lvert\tC A\rvert$ | $\le2L$ | $\le2L\lvert\tC A\rvert$
    - kiểm ngưỡng | $\lvert\tC A\rvert$ | $O(1)$ | $O(\lvert\tC A\rvert)$
    - xuất cặp | $\lvert\widehat R\rvert$ | $O(1)$ | $O(\lvert\widehat R\rvert)$
  - $$\underbrace{2L\lvert\tC A\rvert}_{(1)}<\underbrace{\binom N2}_{(2)}$$
  - chú giải `.formula-legend`: "(1) xác minh, nhiều nhất · (2) xét mọi cặp, ít nhất"
- **Hình:** không (bảng).
- **Ghi chú diễn giả:** Với bốn tập, $2L\lvert A\rvert=24$ không nhỏ hơn $\binom42=6$, nhưng số đo vẫn là 12 so với 39: điều kiện là điều kiện đủ, không phải điều kiện cần, và chỉ có nghĩa ở quy mô lớn. (1) là cận trên số lần so của xác minh; (2) là cận dưới số lần so của xét mọi cặp (mỗi vòng ít nhất một lần so), nên điều kiện đủ để xác minh rẻ hơn trên mọi đầu vào, chưa kể chi phí tạo $A$. $L$ là cỡ tập lớn nhất. Bộ nhớ làm việc như XÉT-MỌI-CẶP, cộng chỗ cho $A$ nếu $A$ được lưu. Bốn tập: 12 lần so thay cho 39. Nguồn: ghi chú bài giảng Bài 01, §4.1 (Thuật toán 01.16, đoạn sau Mệnh đề 01.17).
- **Quyết định:** sửa (vòng 1: tiêu đề cột NT-DSFA-3; điều kiện thành công thức có chú giải; bộ nhớ ở ghi chú diễn giả vì trần 40; vòng 2: chú giải nêu cận nào của mỗi vế, nên không cần câu "luôn rẻ hơn"; bốn tập ($24\not<6$ mà vẫn đo $12<39$: điều kiện đủ, không cần) ở ghi chú diễn giả). **Số đếm:** 36/40. **note-topic-id:** `lec-01-topic-10`. **Mục tiêu:** 4.

#### `lec01-s05-06` — Độ thu hồi

- **Mạch / bước:** mạch 5, đại lượng chất lượng khi $R\not\subseteq A$ (Định nghĩa 01.18), công thức có nhãn số hạng, dòng thay số và dòng trực quan (NT31).
- **Mục đích:** đo phần $R$ tìm được; nêu dạng tại $k$ cho bài toán hàng xóm gần nhất (Q11).
- **Việc của sinh viên; bằng chứng:** tính $1/2$ cho Ví dụ 01.7; chỉ hệ thống trả gần đúng ở trang ứng dụng.
- **Mặt trang:**
  - "**Định nghĩa.** Độ thu hồi (recall), $\tD R\ne\varnothing$:"
  - $$\frac{\overbrace{\lvert\widehat R\cap\tD R\rvert}^{(1)}}{\underbrace{\lvert\tD R\rvert}_{(2)}},\qquad\tC A=\{(1,2),(1,3)\}:\ \frac{\lvert\{(1,3)\}\rvert}{\lvert\{(1,3),(2,4)\}\rvert}=\frac12$$
  - $$\widehat R\subseteq\tD R\ \Rightarrow\ (1)=\lvert\widehat R\rvert$$
  - chú giải `.formula-legend`: "(1) cặp đúng tìm được · (2) mọi cặp đúng"
  - "**Trực quan.** $\tD R\subseteq\tC A$ cho 1."
  - "Tại $k$ (recall@k): $\lvert\widehat{\mathcal N}_k(\mathbf y)\cap\mathcal N_k(\mathbf y)\rvert/k$."
- **Hình:** không.
- **Ghi chú diễn giả:** tập ứng viên nhỏ thì xác minh nhanh hơn nhưng có thể bỏ sót; độ thu hồi đo phần bỏ sót. Khi xác minh chính xác, $\widehat R\subseteq R$, nên độ thu hồi bằng $\lvert\widehat R\rvert/\lvert R\rvert$. $\widehat{\mathcal N}_k(\mathbf y)$ là $k$ chỉ số phân biệt do một phương pháp gần đúng trả về; Bài 07 dùng đại lượng này. Spark MLlib ở trang ứng dụng là ví dụ hệ thống trả gần đúng, cần báo độ thu hồi. Nguồn: ghi chú bài giảng Bài 01, §4.2, Định nghĩa 01.18.
- **Quyết định:** sửa (vòng 1: nhãn số hạng, dòng trực quan theo cổng NT; câu đánh đổi và nghĩa $\widehat{\mathcal N}_k$ ở ghi chú diễn giả để giữ trung vị ≤ 30; vòng 2: công thức hiển thị cho lý do chỉ đo phần thiếu; ghi lại mục Quyết định cho khớp mặt trang). **Số đếm:** 25/40. **note-topic-id:** `lec-01-topic-11`. **Mục tiêu:** 4.

#### `lec01-s05-07` — Ví dụ: tập ứng viên chứa $R$

- **Mạch / bước:** mạch 5, ví dụ kiểm chiều đảo của Mệnh đề 01.17 (c) (câu hỏi tự kiểm tra 1 của §4), lời giải từng hàng.
- **Mục đích:** kiểm trên số: $R\subseteq A$ cho $\widehat R=R$, cái giá là thêm lần so.
- **Việc của sinh viên; bằng chứng:** 18 lần so; $\widehat R=R$; độ thu hồi 1.
- **Mặt trang:**
  - `div.box.question-box`: "**Câu hỏi:** $\tC A=\{(1,3),(2,4),(3,4)\}$: $\widehat R$, số lần so, độ thu hồi?"
  - bảng `Cặp | $\gamma$ | Lần so | Kiểm ngưỡng | Kết quả`
    - $(1,3)$ | 5 | 5 | $10\ge5$ | xuất
    - $(2,4)$ | 5 | 6 | $10\ge6$ | xuất
    - $(3,4)$ | 2 | 7 | $4<8$ | loại
  - `<p>` "**Lời giải:** $\tD R\subseteq\tC A$, theo (c): $\widehat R=\tD R$."
- **Hình:** `danh-doi-ung-vien-slide.svg` (mục 5), bên trái bảng (`ex-grid2`): ba thanh 39, 18, 12 lần so cùng độ thu hồi 1, 1, 1/2. Câu khẳng định: lời giải.
- **Ghi chú diễn giả:** $(2,4)$: các lần so b–b, c–c, d–d, e–e, g–h, h–h, $\gamma=5$; $(3,4)$: $\gamma=2$ sau 7 lần so. $5+6+7=18$, nhiều hơn 12 của tập ứng viên hai cặp, ít hơn 39 của xét mọi cặp. Hàm `xac_minh` với $A$ này in `[(1, 3), (2, 4)] 18`. Lỗi hay gặp: nghĩ $A$ lớn hơn luôn tốt; $A$ lớn tăng chi phí $2L\lvert A\rvert$. Nguồn: ghi chú bài giảng Bài 01, §4, câu hỏi tự kiểm tra 1.
- **Quyết định:** sửa (vòng 1: tiêu đề "Ví dụ"; thêm cột kiểm ngưỡng; vòng 2: câu hỏi lên đầu trang, bảng là lời giải; hình ba thanh đánh đổi chi phí và độ thu hồi; trần 30). **Số đếm:** 26/30. **note-topic-id:** `lec-01-topic-11`. **Mục tiêu:** 4.

### Mạch 6 — Các giới hạn khác và bản đồ học phần (`#/6`, 10 trang, 17 phút)

Mạch khung (NT-DSFA-18 (5)): ba giới hạn khác của Định nghĩa 01.7, mỗi giới hạn một ví dụ và một thẻ đại lượng trên hình (dòng dữ liệu: Ví dụ 01.8, ví dụ làm tay của mạch, kèm cải tiến mẫu theo người dùng theo vòng rút gọn; nén: Ví dụ 01.9; dữ liệu trên đĩa: Ví dụ 01.10, ví dụ đĩa duy nhất theo Q2), rồi bản đồ 13 bài với năm câu ý tưởng nhóm (Q8) và bài tập cuối mạch (Bài tập 01.8).

#### `lec01-s06-00` — Các giới hạn khác và bản đồ học phần (trang tiêu đề mạch, điểm vào mạch 6)

- **Mặt trang:** "6." trong `span.strand-number`; `h2` "Các giới hạn khác và bản đồ học phần"; `p.strand-keys` "mẫu theo bản ghi · mẫu theo người dùng · nén không mất thông tin · chỉ mục băm · năm nhóm bài".
- **Ghi chú diễn giả (khoảng 70 âm tiết):** bài toán trung tâm chỉ chạm một đại lượng của mô hình chi phí: khối lượng tính toán. Ba bài toán tiếp theo vượt ba đại lượng khác: số lượt đọc, dung lượng lưu trữ, số lần truyền khối; mỗi bài một ví dụ. Sau đó mười hai bài còn lại của học phần được xếp thành năm nhóm theo giới hạn mà mỗi nhóm xử lý.
- **Quyết định:** sửa (vòng 1: cụm khóa có mẫu theo người dùng). **Số đếm:** 0. **note-topic-id:** `lec-01-topic-12`. **Mục tiêu:** 5.

#### `lec01-s06-01` — Dòng dữ liệu: chỉ lưu một phần mười bản ghi

- **Mạch / bước:** mạch 6, bài toán, câu hỏi tập trung (NT13) và ví dụ làm tay của mạch (Ví dụ 01.8, phần xác suất).
- **Mục đích:** tính xác suất một truy vấn lặp còn đủ hai lần, còn một lần trong mẫu theo bản ghi.
- **Việc của sinh viên; bằng chứng:** $(1/10)^2=1/100$; $2\cdot\frac1{10}\cdot\frac9{10}=18/100$; đọc bốn lá của cây.
- **Mặt trang:**
  - "Dòng dữ liệu (data stream): mỗi bản ghi đọc một lần."
  - "**Mô hình:** giữ mỗi bản ghi, xác suất $1/10$."
  - `div.box.question-box`: "**Câu hỏi:** mẫu cho tỷ lệ lặp bao nhiêu?"
  - $$\Bigl(\tfrac1{10}\Bigr)^2=\tfrac1{100},\qquad2\cdot\tfrac1{10}\cdot\tfrac9{10}=\tfrac{18}{100}$$
- **Hình:** `mau-truy-van-slide.svg` (mục 5): cây hai tầng, bốn lá 1/100, 9/100, 9/100, 81/100; ngoặc "giữ một: 18/100", "lặp thành đơn"; nhánh truy vấn đơn "đơn, giữ: 1/10"; thẻ "đại lượng: lượt quét". Câu khẳng định: hai giá trị của công thức trùng nhãn hai nhánh.
- **Ghi chú diễn giả:** Ràng buộc của dòng dữ liệu: mỗi bản ghi đọc một lần, bộ nhớ chỉ giữ một phần mười; vì thế đại lượng bị giới hạn chuyển từ tính toán sang lượt quét. mỗi bản ghi là `(user, query, time)`. Trong tháng, một người dùng có $\mu_1$ truy vấn xuất hiện đúng một lần và $\mu_2$ truy vấn xuất hiện đúng hai lần; không truy vấn nào xuất hiện quá hai lần. Tỷ lệ cần đo là số truy vấn lặp chia số truy vấn khác nhau: $\mu_2/(\mu_1+\mu_2)$. Mỗi bản ghi được xử lý một lần khi đến, trạng thái giữ lại phải vừa bộ nhớ; các lần giữ độc lập với nhau. Một truy vấn lặp còn đúng một lần trong mẫu với xác suất $18/100$: nó trông như truy vấn đơn. Nguồn: ghi chú bài giảng Bài 01, §5.1, Ví dụ 01.8; Leskovec và cộng sự 2020, §4.2.1, tr. 136–137.
- **Quyết định:** sửa (vòng 1: cây bốn lá; dòng "Mô hình:"; câu hỏi tập trung; thẻ đại lượng; vòng 2: tiêu đề nêu ràng buộc; dòng đầu nêu "đọc một lần"; nhãn $\mu_1$, $\mu_2$, "một người dùng", thẻ "trước: tính toán / nay: lượt quét"; màu lá và ô bảng thống nhất với trang kế). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-12`. **Mục tiêu:** 5.

#### `lec01-s06-02` — Kỳ vọng trên mẫu

- **Mạch / bước:** mạch 6, ví dụ làm tay (Ví dụ 01.8, phần kỳ vọng và thay số) và câu hỏi của mạch (NT33, một kết quả).
- **Mục đích:** so tỷ lệ cần đo với tỷ số trên mẫu; chứng minh mẫu theo bản ghi luôn đo thấp hơn.
- **Việc của sinh viên; bằng chứng:** $\mu_1=20$, $\mu_2=5$: $1/5$ và $1/59$.
- **Mặt trang:**
  - bảng `Truy vấn | Dữ liệu | Mẫu (kỳ vọng)`
    - có hai lần | $\mu_2$ | $\mu_2/100$
    - có một lần | $\mu_1$ | $\mu_1/10+18\mu_2/100$
    - tỷ lệ lặp | $\frac{\mu_2}{\mu_1+\mu_2}$ | $\frac{\mu_2}{10\mu_1+19\mu_2}$
  - $$\frac{\mu_2/100}{\mu_2/100+\bigl(\mu_1/10+18\mu_2/100\bigr)}=\frac{\mu_2}{10\mu_1+19\mu_2}<\frac{\mu_2}{\mu_1+\mu_2}\quad\Leftarrow\quad10\mu_1+19\mu_2>\mu_1+\mu_2$$
  - "**Kết luận:** mẫu theo bản ghi luôn đo thấp."
  - `div.box.question-box`: "**Câu hỏi:** $\mu_1=20$, $\mu_2=5$: hai tỷ lệ bằng bao nhiêu?" ; `<p>` "**Lời giải:** $5/25=1/5$ và $5/295=1/59$."
- **Hình:** không (bảng; cây ở trang trước).
- **Ghi chú diễn giả:** cột "Mẫu" là kỳ vọng số đếm trên mẫu; thay mỗi số đếm bằng kỳ vọng của nó được $\frac{\mu_2/100}{\mu_2/100+\mu_1/10+18\mu_2/100}=\frac{\mu_2}{10\mu_1+19\mu_2}$. Bất đẳng thức đúng vì $10\mu_1+19\mu_2>\mu_1+\mu_2$. Với $\mu_1=\mu_2=10$: $1/2$ so với $1/29$. Nguồn: ghi chú bài giảng Bài 01, §5.1, Ví dụ 01.8, câu hỏi tự kiểm tra 1 của §5.
- **Quyết định:** sửa (vòng 1: bất đẳng thức và kết luận lên mặt trang; câu hỏi trong hộp, lời giải là `<p>` riêng; bỏ nhãn "Sửa:", cách sửa có trang riêng; vòng 2: công thức hiển thị ghép tỷ số từ hai ô của cột mẫu, cho thấy $19=1+18$ và lý do của bất đẳng thức). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-12`. **Mục tiêu:** 5.

#### `lec01-s06-03` — Sửa đơn vị mẫu: chọn người dùng

- **Mạch / bước:** mạch 6, cải tiến của cách lấy mẫu (vòng rút gọn: giới hạn của trang trước, ý tưởng có hình, kết quả), trả lời câu hỏi tập trung.
- **Mục đích:** cho thấy sai lệch đến từ đơn vị lấy mẫu; mẫu theo người dùng giữ nguyên các cặp truy vấn lặp.
- **Việc của sinh viên; bằng chứng:** trên hình, chỉ cặp "q" của U2 còn nguyên ở dải dưới, bị vỡ ở dải trên.
- **Mặt trang:**
  - "Chọn $1/10$ số người dùng, giữ mọi truy vấn của họ."
  - "Người được chọn có đủ lịch sử; tỷ lệ lặp tính trên người đó bằng $\mu_2/(\mu_1+\mu_2)$."
- **Hình:** `mau-nguoi-dung-slide.svg` (mục 5): hai dải "theo bản ghi" và "theo người dùng", cặp truy vấn lặp của U2 "lặp thành đơn" và "lặp vẫn là lặp"; "Bài 08: mẫu theo khóa". Câu khẳng định: dòng thứ hai.
- **Ghi chú diễn giả:** câu hỏi nói về từng người dùng, còn mẫu chọn từng bản ghi nên làm vỡ các cặp truy vấn lặp. Chọn theo người dùng nghĩa là quyết định giữ hay bỏ dựa trên người dùng của bản ghi, nên mọi bản ghi của một người cùng được giữ hay cùng bị bỏ. Bài 08 xử lý dòng dữ liệu, gồm cách lấy mẫu theo khóa. Nguồn: ghi chú bài giảng Bài 01, §5.1 (đoạn sau Ví dụ 01.8); §5.4 (bảng, hàng Bài 08).
- **Quyết định:** thêm (vòng 1, quy tắc 2 ưu tiên 3: trang cải tiến mẫu theo người dùng; vòng 2: hộp lọc "người đã chọn?" cho cách chạy, nhãn "một lượt đọc"; bộ nhớ của mẫu theo người dùng chờ câu bổ sung của ghi chú (mục 13)). **Số đếm:** 27/30. **note-topic-id:** `lec-01-topic-12`. **Mục tiêu:** 5.

#### `lec01-s06-04` — Nén: lưu ít byte hơn

- **Mạch / bước:** mạch 6, định nghĩa (Định nghĩa 01.19), mở bằng câu nối từ dòng dữ liệu.
- **Mục đích:** hai loại bộ nén và cách tính dung lượng.
- **Việc của sinh viên; bằng chứng:** giải thích vì sao một số đếm không thay được bản nén không mất thông tin (Bài tập 01.7 (a), về nhà).
- **Mặt trang:**
  - "**Định nghĩa.** Bộ nén (compressor): cặp $(\mathrm{enc},\mathrm{dec})$."
  - danh sách:
    - "Không mất thông tin (lossless): $\mathrm{dec}(\mathrm{enc}(x))=x$, mọi $x$."
    - "Có mất thông tin (lossy), như ảnh: đạt tiêu chí chất lượng."
    - "Dung lượng gồm mọi thông tin giải mã không tự dựng lại được."
- **Hình:** không.
- **Ghi chú diễn giả:** $\mathrm{enc}$ là bộ mã hóa, $\mathrm{dec}$ là bộ giải mã. Một số đếm trả lời được một câu hỏi về nhật ký, nhưng không dựng lại được nhật ký; khi dữ liệu phải được lưu để đọc lại, cần giảm dung lượng mà vẫn khôi phục được. Theo Định nghĩa 01.1, đầu ra chấp nhận được của bộ giải mã chỉ có $x$ khi nén không mất thông tin, và là mọi dữ liệu đạt tiêu chí chất lượng khi nén có mất thông tin. Dung lượng tính cả mọi thông tin mà bộ giải mã cần nhưng không tự dựng lại được. Nén có mất thông tin phải báo cùng lúc dung lượng và sai khác (Bài tập 01.7 (b)). Nguồn: ghi chú bài giảng Bài 01, §5.2, Định nghĩa 01.19; Nelson và Gailly 1995, Ch. 1.
- **Quyết định:** sửa (vòng 1: câu nối ở ghi chú diễn giả; các mục gọn lại; vòng 2: tiêu đề nêu bài toán trước định nghĩa; khôi phục vế "không tự dựng lại được" của ghi chú; ví dụ nén ảnh của Bài tập 01.7 (b)). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-13`. **Mục tiêu:** 5.

#### `lec01-s06-05` — Ví dụ: chuỗi có cụm lặp

- **Mạch / bước:** mạch 6, ví dụ của giới hạn nén (Ví dụ 01.9) với phi ví dụ; hình tĩnh (không phải trang ▶).
- **Mục đích:** một bộ nén thay cụm lặp bằng tham chiếu tới cụm đã gặp; phi ví dụ vi phạm $\mathrm{dec}(\mathrm{enc}(x))=x$.
- **Việc của sinh viên; bằng chứng:** giải cặp $(5,\mathrm b)$ thành `abcb` bằng bảng cụm đã gặp; giải thích vì sao bỏ một lần lặp không giải mã lại được.
- **Mặt trang:**
  - "`aabaacabcabcb`: 13 ký tự."
  - "Mỗi cụm thành cặp (chỉ số cụm đã gặp, ký tự mới)."
  - "Bỏ một `abc` lặp cho 10 ký tự: $\mathrm{dec}(\mathrm{enc}(x))\ne x$."
- **Hình:** `nen-van-ban-slide.svg` (mục 5): 13 ô chia sáu cụm, sáu cặp dưới cụm, mũi tên tham chiếu, bảng "cụm đã gặp", "dec(enc(x)) = x"; thẻ "đại lượng: lưu trữ". Câu khẳng định: dòng thứ hai.
- **Ghi chú diễn giả:** `ab` ở vị trí 2–3, 7–8, 10–11; `abc` ở 7–9 và 10–12. Thuật toán LZ78 mã chuỗi thành sáu cặp `(0,a)(1,b)(1,a)(0,c)(2,c)(5,b)`; giải lần lượt được a, ab, aa, c, abc, abcb, nối lại đúng 13 ký tự. Bộ giải mã phải trả đúng 13 ký tự theo đúng thứ tự; ở phi ví dụ, không thông tin nào cho biết phải chèn lại ba ký tự ở đâu. Bài 10–11 xử lý giới hạn này. Nguồn: ghi chú bài giảng Bài 01, §5.2, Ví dụ 01.9; CMU 15-499, compression3-lz, trang chiếu 13.
- **Quyết định:** sửa (vòng 1: hình tĩnh có tham chiếu và bảng cụm đã gặp; tên LZ78 chỉ ở ghi chú diễn giả; bỏ nhãn "Phi ví dụ:"; vòng 2: bảng cụm đã gặp có dòng "0: rỗng"; số thứ tự đọc ①–⑥; luật cắt cụm; dải phi ví dụ có ba ô `abc` gạch chéo; nhãn "giải mã tự dựng" chờ câu bổ sung của ghi chú (mục 13)). **Số đếm:** 25/30. **note-topic-id:** `lec-01-topic-13`. **Mục tiêu:** 5.

#### `lec01-s06-06` — Tra một khóa mà không quét cả tệp

- **Mạch / bước:** mạch 6, định nghĩa (Định nghĩa 01.20) cho giới hạn số lần truyền khối.
- **Mục đích:** hàm băm và chỉ mục băm: tra một khóa mà không quét cả tệp.
- **Việc của sinh viên; bằng chứng:** giải thích vì sao mọi bản ghi khóa $v$ nằm trong thùng $h(v)$.
- **Mặt trang:**
  - "**Định nghĩa.** Hàm băm (hash function) $h$ đưa khóa về thùng (bucket) $0,\ldots,B-1$."
  - "Chỉ mục băm (hash index): bản ghi khóa $x$ ở thùng $h(x)$; tìm $v$: duyệt thùng $h(v)$."
- **Hình:** không (hình của ví dụ ở trang kế).
- **Ghi chú diễn giả:** Chỉ mục băm nhanh khi mỗi thùng có ít bản ghi; thùng đông bản ghi thì một lần tra đọc nhiều khối. quét cả tệp $F$ khối tốn $F$ lần truyền, dù chỉ vài bản ghi có khóa cần tìm. Chỉ mục (index) trên một trường cho phép lấy mọi bản ghi có một giá trị mà không đọc cả tệp. Thùng có thể là một danh sách trong bộ nhớ hay một khối trên đĩa. Chỉ mục băm đúng vì mọi bản ghi khóa $v$ nằm trong thùng $h(v)$; nó nhanh khi mỗi thùng có ít bản ghi. Sắp xếp và kết nối hai bảng cũng đo bằng số lần truyền khối (Bài 13). Nguồn: ghi chú bài giảng Bài 01, §5.3, Định nghĩa 01.20; Leskovec và cộng sự 2020, §1.3.3.
- **Quyết định:** sửa (vòng 1: trang định nghĩa không hình; hình chuyển sang trang ví dụ; câu nối từ Mệnh đề lượt quét ở ghi chú diễn giả; vòng 2: tiêu đề nêu bài toán trước định nghĩa; trường hợp thùng đông là nhãn hình ở trang kế và câu ghi chú diễn giả, giữ trang ≤ 30). **Số đếm:** 30/40. **note-topic-id:** `lec-01-topic-14`. **Mục tiêu:** 5.

#### `lec01-s06-07` — Ví dụ: chỉ mục băm theo số điện thoại

- **Mạch / bước:** mạch 6, ví dụ của giới hạn đĩa (Ví dụ 01.10), hình bốn bước.
- **Mục đích:** so số lần truyền khối của quét cả tệp và tra qua chỉ mục.
- **Việc của sinh viên; bằng chứng:** $F=5000$; tra cứu $1+1=2$; với 3 bản ghi khớp ở 3 khối: 4.
- **Mặt trang:**
  - "Tệp $500\,000$ bản ghi, 100 bản ghi mỗi khối; khóa 800-555-1212 ở thùng 17."
  - bảng `Cách | Lần truyền khối`
    - quét cả tệp | $F=500\,000/100=5000$
    - tra chỉ mục | $1+1=2$
    - $r$ bản ghi khớp (ở $r$ khối) | $1+r$
- **Hình:** `chi-muc-bam-slide.svg` (mục 5): bốn bước đánh số, "0 khối", "1 khối", "khóa khác: loại", "1 khối"; hai thanh "quét: 5000 khối", "tra: 2 khối"; thẻ "đại lượng: truyền khối". Đặt cạnh bảng (`ex-grid2`).
- **Ghi chú diễn giả:** tính $h$(800-555-1212) $=17$ trong bộ nhớ, không truyền khối nào; đọc khối của thùng 17: 1 lần; so số điện thoại của từng cặp trong thùng; đọc khối chứa bản ghi khớp: 1 lần. Các số khác được băm vào 17 bị phép so loại. Giả thiết thêm của ghi chú: mỗi thùng nằm trong một khối và lưu cặp (số điện thoại, vị trí bản ghi); mảng đầu thùng nằm trong bộ nhớ. Ba bản ghi khớp ở ba khối: $1+3=4$ thay cho 5000. Bài 12–13 xử lý giới hạn này. Nguồn: ghi chú bài giảng Bài 01, §5.3, Ví dụ 01.10, câu hỏi tự kiểm tra 2 của §5; Leskovec và cộng sự 2020, Ví dụ 1.6, tr. 12.
- **Quyết định:** sửa (vòng 1: hình vẽ lại thành bốn bước đánh số và hai thanh so sánh; việc gộp hai trang chỉ mục băm bị bác bỏ, mục 15; vòng 2: nhãn "đầu thùng: bộ nhớ", "thùng: 1 khối", "thùng đông: chậm"; thanh tra có bề rộng tối thiểu và dấu "không theo tỷ lệ"; "(ở $r$ khối)"). **Số đếm:** 29/30. **note-topic-id:** `lec-01-topic-14`. **Mục tiêu:** 5.

#### `lec01-s06-08` — Bản đồ học phần

- **Mạch / bước:** mạch 6, bản đồ 13 bài (§5.4), dạng hình (NT30); năm câu ý tưởng nhóm và kiến thức nền thành nhãn (Q8); trả lời câu hỏi "nhóm bài nào xử lý mỗi giới hạn".
- **Mục đích:** gắn mỗi giới hạn với nhóm bài xử lý nó; chỉ nhóm tạo tập ứng viên $A$.
- **Việc của sinh viên; bằng chứng:** chỉ nhánh của ba giới hạn vừa học (dòng dữ liệu: 08–09; nén: 10–11; đĩa: 12–13) và nhánh tạo $A$ (05–06).
- **Mặt trang:**
  - "Năm nhóm bài; mỗi nhóm giữ một phần ngân sách bằng một ý tưởng chung."
- **Hình:** `ban-do-hoc-phan-slide.svg` (mục 5): năm cột nhánh, mỗi cột năm dòng nhãn riêng (tên, số bài, "giữ: …", ý tưởng, "nền: …"); nhánh 2 "tạo tập A"; ba thẻ "vừa học".
- **Ghi chú diễn giả:** năm ý tưởng: (1) xử lý phân tán và xếp hạng, Bài 02–04: mỗi máy tính trên phần dữ liệu của nó, rồi gom các đóng góp cùng khóa; (2) tương đồng và hàng xóm gần, Bài 05–07: một dãy ngắn thay cho tập shingle, rồi băm các dãy để tạo tập ứng viên $A$; (3) dòng dữ liệu, Bài 08–09: mỗi bản ghi đọc một lần, chỉ giữ một mẫu, một mảng bit hay vài bộ đếm; (4) nén, Bài 10–11: cụm lặp thường gặp nhận mã ngắn; (5) lưu trữ, chỉ mục và kết nối, Bài 12–13: tổ chức dữ liệu để mỗi truy vấn đọc ít khối. Dòng "giữ" trên hình ghi đại lượng chính; đủ danh sách ở hình của ghi chú. Trên mỗi nhánh, bài sau dùng kết quả của bài trước. Nguồn: ghi chú bài giảng Bài 01, §5.4 (hình, bảng 12 hàng, năm ý tưởng nhóm).
- **Quyết định:** sửa (vòng 1: mỗi nhánh có đại lượng giữ và kiến thức nền; mỗi dòng nhãn một `<text>` riêng). **Số đếm:** 15/30. **note-topic-id:** `lec-01-topic-15`. **Mục tiêu:** 5.

#### `lec01-s06-09` — Bài tập: giới hạn và nhóm bài

- **Mạch / bước:** mạch 6, bài tập cuối mạch (Bài tập 01.8); đề trên mặt trang, lời giải ở ghi chú diễn giả (NT24; trần 60).
- **Mục đích:** áp bản đồ cho ba giới hạn cụ thể.
- **Việc của sinh viên; bằng chứng:** đáp án theo nhóm trên bản đồ: (a) nhóm 2, Bài 05–07; (b) nhóm 4, Bài 10–11; (c) nhóm 1, Bài 02–04. Ghi chú diễn giả nêu bài cụ thể (07, 10–11, 04).
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi (Bài tập 01.8):** với mỗi giới hạn, nêu nhóm bài xử lý và kiến thức nền cần ôn."
  - danh sách:
    - "(a) Kho $10^{10}$ véc-tơ 3072 chiều; mỗi truy vấn quét hết kho."
    - "(b) Lưu `aabaacabcabcb` nhỏ hơn, khôi phục đúng từng ký tự."
    - "(c) Mỗi người dùng một véc-tơ điểm nhiều tỷ phần tử, không lưu nổi."
- **Hình:** không.
- **Ghi chú diễn giả:** lời giải: (a) khối lượng tính toán mỗi truy vấn, kéo theo độ trễ: Bài 07, nhóm 2; kiến thức nền: véc-tơ và khoảng cách. (b) dung lượng lưu trữ, $\mathrm{dec}(\mathrm{enc}(x))=x$: Bài 10–11; cây, phân phối của ký hiệu, chuỗi và từ điển. (c) dung lượng lưu trữ: Bài 04, nhóm 1; đồ thị và ma trận. Cách khác để kiểm: ba câu rơi vào ba nhóm nhưng chỉ hai đại lượng. Nguồn: ghi chú bài giảng Bài 01, §5.4, Bài tập 01.8.
- **Quyết định:** sửa (vòng 1: nhãn "Câu hỏi (Bài tập 01.8):"; vòng 2: bằng chứng ở mức nhóm, khớp những gì bản đồ cho chọn). **Số đếm:** 57/60. **note-topic-id:** `lec-01-topic-15`. **Mục tiêu:** 5.

### Mạch 7 — Tổng kết (`#/7`, 9 trang, 10 phút)

NT15: hai bảng tổng kết (P4) chỉ ghi kết quả chung → bài tập tổng hợp Bài tập 01.6 (Q3), đề rồi lời giải có hình → vấn đề trung tâm có hình, trả lời có điều kiện bằng chính kết luận của 01.6 → câu hỏi tự kiểm tra, lời giải hiện dần (quy tắc 4; NT-DSFA-16 (c)) → bài tập về nhà theo tên phần của deck, câu nối sang Bài 02 → tài liệu tham khảo. Không khái niệm mới.

#### `lec01-s07-00` — Tổng kết (trang tiêu đề mạch, điểm vào mạch 7)

- **Mặt trang:** "7." trong `span.strand-number`; `h2` "Tổng kết"; `p.strand-keys` "đặc tả và ngân sách · lượt quét và lần truyền khối · độ tương đồng Jaccard · xét mọi cặp · xác minh và độ thu hồi".
- **Ghi chú diễn giả (khoảng 60 âm tiết):** các kết quả được gom theo hai bảng: kết quả cùng giả thiết không được bỏ, và thuật toán cùng bảo đảm, chi phí. Bài tập tổng hợp nối xác minh với độ thu hồi; kết luận của nó cho câu trả lời có điều kiện của câu hỏi trung tâm.
- **Quyết định:** sửa (vòng 1: thứ tự trang mới; vòng 2: năm cụm khóa khớp nội dung của mạch). **Số đếm:** 0. **note-topic-id:** `lec-01-topic-18`. **Mục tiêu:** 1–5.

#### `lec01-s07-01` — Bảng tổng kết

- **Mạch / bước:** mạch 7, bảng kết quả P4 (trần 60, CELL6 không áp dụng). Hàng xác minh chỉ nêu tên kết quả, không nêu kết luận của Bài tập 01.6 (quy tắc 5).
- **Mặt trang:**
  - bảng `Kết quả | Giả thiết không được bỏ | Công thức hoặc thuật toán`
    - bài toán dữ liệu | — | miền, $\mathrm{Out}(I)$, ngân sách
    - chi phí lượt quét | bộ nhớ rỗng đầu lượt | $2mF$ lần truyền
    - Jaccard | tập không rỗng | $\mathrm{SIM}=\tA{\lvert C\cap C'\rvert}/\tB{\lvert C\cup C'\rvert}$; $\tD R=\{i<j:\mathrm{SIM}\ge\tau\}$
    - xét mọi cặp đúng | danh sách tăng ngặt, $\tau=a/c$ | đã xuất đúng cặp $\tD R$ đã xét
    - xác minh đúng | như trên | Bài tập 01.6
- **Hình:** không.
- **Ghi chú diễn giả:** $\mathrm{Out}(I)$ là tập đầu ra chấp nhận được của thể hiện $I$; $F$ số khối của tệp, $m$ số lượt; bất biến: sau mỗi vòng, các cặp đã xuất đúng bằng các cặp của $R$ trong phần đã xét. Mỗi hàng nêu giả thiết mà bỏ đi thì kết luận hỏng: bộ nhớ giữ sẵn khối làm số lần truyền nhỏ hơn $2mF$; tập rỗng làm SIM không xác định; phép so số thực bỏ cặp có SIM bằng $\tau$. Hàng chi phí của xét mọi cặp nằm ở bảng thuật toán. Hàng xác minh trỏ sang bài tập ở trang kế, nơi kết luận được rút ra. Số hiệu kết quả: Định nghĩa 01.1, 01.8, Mệnh đề 01.5, 01.12, 01.17. Nguồn: ghi chú bài giảng Bài 01, Tóm tắt chương.
- **Quyết định:** sửa (vòng 1, quy tắc 5: hàng xác minh không lộ đáp án Bài tập 01.6; giả thiết đầy đủ theo quy tắc 7; vòng 2: hàng Jaccard và $R$ thay hàng chi phí trùng bảng thuật toán; bất biến viết bằng chữ; nghĩa của $F$, $m$, $\mathrm{Out}(I)$ ở ghi chú diễn giả vì trần 60). **Số đếm:** 55/60. **note-topic-id:** `lec-01-topic-18`. **Mục tiêu:** 1–4.

#### `lec01-s07-02` — Bảng tổng kết (tiếp)

- **Mạch / bước:** mạch 7, bảng thuật toán P4 (trần 60); mỗi ô chi phí nêu cận tốt nhất và xấu nhất khi ghi chú có, kèm bộ nhớ; lời gọi thủ tục con ghi trong ô.
- **Mặt trang:**
  - bảng `Thuật toán | Đầu vào | Bảo đảm | Chi phí`
    - XÉT-MỌI-CẶP: mỗi cặp một vòng | $N$ tập, $\tau=a/c$ | đúng $\tD R$ | $\Omega(N^2)$–$O(N^2L)$; bộ nhớ $O(1)$
    - └ TRỘN-ĐẾM-GIAO: hai con trỏ | hai danh sách tăng ngặt | $\tA\gamma=\lvert C\cap C'\rvert$ | $\min$ – tổng hai cỡ
    - └ ĐẠT-NGƯỠNG: so số nguyên | $\tA\gamma$, hai cỡ | đúng khi $\mathrm{SIM}\ge\tau$ | $O(1)$
    - XÁC-MINH: chỉ trên $\tC A$ | $\tC A$, các tập | chỉ cặp đạt ngưỡng | $\le2L\lvert\tC A\rvert$ cộng tạo $\tC A$
    - chỉ mục băm | khóa $v$ | mọi $r$ bản ghi khớp | $1+r$ lần truyền
- **Hình:** không.
- **Ghi chú diễn giả:** dấu └ đánh dấu thủ tục con: XÉT-MỌI-CẶP duyệt mọi $i<j$, đếm giao bằng TRỘN-ĐẾM-GIAO và xuất $(i,j)$ khi ĐẠT-NGƯỠNG trả đúng; XÁC-MINH gọi lại đúng hai thủ tục đó, chỉ vòng lặp ngoài khác. Cận dưới $\Omega(N^2)$ đúng cho mọi đầu vào; khi mọi tập có đúng $L$ phần tử, mỗi vòng tốn ít nhất $L$ lần so (Bổ đề trộn), nên cận dưới là $\binom N2L$: đây là nguồn của 2,89 ngày. Bộ nhớ $O(1)$ tính ngoài các tập. Chỉ mục băm đổi $F$ lần truyền của lượt quét lấy $1+r$. Mẫu trên dòng dữ liệu chọn theo đơn vị mà câu hỏi nói tới; mẫu theo bản ghi cho $\mu_2/(10\mu_1+19\mu_2)$ thay cho $\mu_2/(\mu_1+\mu_2)$. Nguồn: ghi chú bài giảng Bài 01, Tóm tắt chương; Mệnh đề 01.14, Bổ đề 01.13.
- **Quyết định:** sửa (vòng 1: tốt nhất, xấu nhất, bộ nhớ; lời gọi thủ tục con trong ô; tiêu đề cột P4 giữ nguyên; trường hợp trung bình chưa có trong ghi chú, đề xuất ở mục 13; vòng 2: ý tưởng một cụm trong cột tên, thụt └ cho thủ tục con, thêm hàng ĐẠT-NGƯỠNG, nghĩa của $r$). **Số đếm:** 58/60. **note-topic-id:** `lec-01-topic-18`. **Mục tiêu:** 3–5.

#### `lec01-s07-03` — Bài tập: bộ lọc và xác minh chính xác

- **Mạch / bước:** mạch 7, bài tập tổng hợp (Bài tập 01.6, Q3); đề (trần 60), lời giải ở trang kế (cùng tiêu đề).
- **Mặt trang:** `div.box.question-box`:
  - "**Câu hỏi (Bài tập 01.6):** một bộ lọc chọn tập ứng viên $\tC A$, không bảo đảm chọn mọi cặp đạt ngưỡng. Bước sau tính Jaccard chính xác cho mọi cặp trong $\tC A$."
  - "Đầu ra của bước sau là gì, theo $\tC A$ và $\tD R$? Cần thêm điều kiện nào để đầu ra bằng $\tD R$?"
  - "**Gợi ý:** bốn tập, $\tD R=\{(1,3),(2,4)\}$, $\tC A=\{(1,2),(1,3)\}$."
- **Hình:** không.
- **Ghi chú diễn giả:** gợi ý thêm: dùng mệnh đề về xác minh và cặp $(2,4)$ của ví dụ bốn tập. Nguồn: ghi chú bài giảng Bài 01, §4.2, Bài tập 01.6.
- **Quyết định:** sửa (vòng 1: đặt trước trang Vấn đề trung tâm; thêm gợi ý bốn tập; vòng 2: gợi ý ghi sẵn $R$ và $A$). **Số đếm:** 59/60. **note-topic-id:** `lec-01-topic-11`. **Mục tiêu:** 4.

#### `lec01-s07-04` — Bài tập: bộ lọc và xác minh chính xác

- **Mạch / bước:** mạch 7, lời giải Bài tập 01.6 (cùng tiêu đề, "Lời giải:" trên mặt trang), hình trạng thái cuối của lưới bốn tập.
- **Mặt trang:**
  - "**Lời giải:** đầu ra là $\tC A\cap\tD R$; bằng $\tD R$ khi và chỉ khi $\tD R\subseteq\tC A$."
  - "Bộ lọc không bảo đảm $\tD R\subseteq\tC A$: báo độ thu hồi $\lvert\widehat R\cap\tD R\rvert/\lvert\tD R\rvert$."
- **Hình:** `xac-minh-bo-sot-slide.svg` (mục 5): vòng $A$, vòng $R$, "(2,4) bỏ sót", "(1,3) đầu ra", "3/8 < 1/2", "SIM = 1", "12 lần so", "cả lưới: 39", "thu hồi: 1/2", "bộ lọc: Bài 05–06". Câu khẳng định: dòng thứ nhất.
- **Ghi chú diễn giả:** phản ví dụ trên hình: $(2,4)\in R$ nhưng $(2,4)\notin A$, nên đầu ra chỉ có $(1,3)$. Phép kiểm chính xác bảo đảm mọi cặp trả về đều đạt ngưỡng; ở ví dụ bốn tập, $\{(1,3)\}\subseteq R$. Lỗi hay gặp: nghĩ phép kiểm chính xác bù được cặp không có trong $A$. Hai kết luận là phần (a), (c) của mệnh đề về xác minh; bộ lọc của đề không bảo đảm $R\subseteq A$. Nguồn: ghi chú bài giảng Bài 01, §4.2, Bài tập 01.6 (lời giải).
- **Quyết định:** sửa (vòng 1: thêm hình; phản ví dụ chuyển vào hình và ghi chú diễn giả; bỏ nhãn "Phản ví dụ:", "Điều kiện:"; vòng 2: công thức độ thu hồi trên mặt trang, nhãn chi phí và độ thu hồi trên hình). **Số đếm:** 24/30. **note-topic-id:** `lec-01-topic-11`. **Mục tiêu:** 4.

#### `lec01-s07-05` — Vấn đề trung tâm

- **Mạch / bước:** mạch 7, câu trả lời có điều kiện cho câu hỏi của trang Vấn đề trung tâm đầu bài (NT15), nhắc lại câu hỏi và số của kho một triệu tài liệu.
- **Mặt trang:**
  - `div.box.question-box`: "**Câu hỏi:** tìm mọi cặp gần trùng trong $10^6$ tài liệu mất bao lâu?"
  - "Xét mọi cặp: 2,89–5,79 ngày."
  - "Xác minh: rẻ hơn khi $2L\lvert\tC A\rvert<\binom N2$; đủ khi $\tD R\subseteq\tC A$."
- **Hình:** `tong-ket-slide.svg` (mục 5): hàng trên là phép tính của trang Vấn đề trung tâm đầu bài với số đã điền; "mỗi tập: đúng 500", "10⁹ so/giây"; thanh xét mọi cặp 0–5,79 ngày, đoạn "≥ 500 so/cặp" chắc chắn tốn và đoạn "≤ 1000 so/cặp" tùy dữ liệu; hàng xác minh không thanh độ dài, "≤ 2L·|A| lần so", "phụ thuộc |A|"; một cặp vòng "đủ R"; "Bài 05–06", "tạo A".
- **Ghi chú diễn giả:** với $10^6$ tập 500 phần tử và $10^9$ lần so mỗi giây, xét mọi cặp cần $\binom{10^6}2=499\,999\,500\,000$ vòng, mỗi vòng từ 500 đến 1000 lần so; số vòng cố định nên chỉ giảm được bằng cách xét ít cặp. Xác minh chỉ rẻ hơn khi $2L\lvert A\rvert<\binom N2$ và chi phí tạo $A$ nhỏ; đầu ra đủ khi và chỉ khi $A$ chứa mọi cặp đạt ngưỡng, nếu không thì báo độ thu hồi. Tạo $A$ nhỏ mà ít bỏ sót là việc của Bài 05–06. Nguồn: ghi chú bài giảng Bài 01, Ví dụ 01.6, Mệnh đề 01.14, 01.17, Tóm tắt chương.
- **Quyết định:** sửa (vòng 1, quy tắc 5: đứng sau lời giải 01.6; không thanh độ dài cho xác minh; câu hỏi nhắc lại trong hộp; vòng 2: số cặp và số lần so mỗi cặp vào hàng phép tính của hình, dữ kiện "mỗi tập đúng 500" thay "L = 500", điều kiện chi phí của xác minh, hình lặp phép tính của câu hỏi). **Số đếm:** 28/30. **note-topic-id:** `lec-01-topic-18`. **Mục tiêu:** 3, 4.

#### `lec01-s07-06` — Câu hỏi tự kiểm tra

- **Mạch / bước:** mạch 7, NT15 (2 câu); lời giải trên mặt trang, hiện dần (quy tắc 4; NT-DSFA-16 (c); ngoại lệ `STRUCT` ở mục 11).
- **Mặt trang:**
  - "**Câu hỏi:** trả lời và nêu kết quả đã dùng."
  - danh sách đánh số:
    1. "Xét mọi cặp, $N=2000$, $L=100$: số vòng, cận trên số lần so."
    2. "$\tC A$ chứa 90/100 cặp của $\tD R$; xác minh chính xác: độ thu hồi."
  - `p.fragment` (lượt 1): "**Lời giải:** 1."
    $$\binom{2000}2=1\,999\,000,\qquad N(N-1)L=399\,800\,000$$
  - `p.fragment` (lượt 2): "2."
    $$\frac{\lvert\tC A\cap\tD R\rvert}{\lvert\tD R\rvert}=\frac{90}{100}=0{,}9$$
- **Hình:** không.
- **Fragment** (2 lượt, không `data-handrun`): lượt 1 lời giải câu 1, lượt 2 lời giải câu 2; công thức hiển thị của mỗi lượt là kết quả đã dùng (số cặp, cận xấu nhất của xét mọi cặp; đầu ra $A\cap R$ của xác minh và định nghĩa độ thu hồi).
- **Ghi chú diễn giả:** 1. $\binom{2000}{2}=1\,999\,000$ vòng; cận $2000\cdot1999\cdot100=399\,800\,000$ lần so (Mệnh đề 01.14 (a)). 2. $\widehat R=A\cap R$ nên $\lvert\widehat R\rvert=90$; độ thu hồi $90/100=0{,}9$ (Mệnh đề 01.17 (a), Định nghĩa 01.18); với $\lvert A\rvert=10^4$, $L=100$, cận $2\cdot100\cdot10^4=2\,000\,000$ lần so (Thuật toán 01.16). Nguồn: ghi chú bài giảng Bài 01, Câu hỏi ôn cuối chương.
- **Quyết định:** sửa (vòng 1, quy tắc 4: lời giải lên mặt trang, hiện dần; "cận trên"; cận số lần so của câu 2 ở ghi chú diễn giả vì trần 40; vòng 2: "cận trên" và giả thiết "xác minh chính xác" trên mặt trang, hai lượt lời giải, kết quả đã dùng viết thành công thức hiển thị). **Số đếm:** 39/40. **note-topic-id:** `lec-01-topic-18`. **Mục tiêu:** 3, 4.

#### `lec01-s07-07` — Bài tập về nhà

- **Mạch / bước:** mạch 7, bảng bài tập theo tên phần của deck (NT15; tiêu đề bắt đầu "Bài tập", không "Lời giải:", trần 60), liên kết viewer, câu nối sang Bài 02.
- **Mặt trang:**
  - bảng `Phần | Trên lớp | Về nhà`
    - 2. Bài toán dữ liệu | 01.2 | 01.1
    - 3. Đo chi phí | 01.3 | —
    - 4. Xét mọi cặp | 01.5 | 01.4
    - 5. Ứng viên và xác minh | 01.6 | —
    - 6. Giới hạn khác | 01.8 | 01.7
    - 8. Bài tập trên lớp | 01.10, 01.11 | 01.9
  - "Đề và lời giải: ghi chú bài giảng, tệp bài tập Bài 01." (hai liên kết `material-viewer.html?doc=materials/lec-01/lecture-note.md&deck=…`, `…exercises.md&deck=…`)
  - "Bài 02: đếm từ trên kho chia nhiều máy, giới hạn là dữ liệu mạng."
- **Hình:** không.
- **Ghi chú diễn giả:** Bài tập 01.2 và 01.8 có đề trên lớp, lời giải trong ghi chú. Bài tập 01.4 hỏi phần nào của chứng minh tính đúng hỏng khi vòng trong bắt đầu từ $j=1$. Bài tập 01.9 cần phần đọc thêm của ghi chú (mô hình lưu trú, bất đẳng thức Markov). Bài 02 bắt đầu nhánh 1 của bản đồ học phần: dữ liệu mạng và máy hỏng là giới hạn chính. Nguồn: ghi chú bài giảng Bài 01, các mục bài tập; tệp bài tập Bài 01.
- **Quyết định:** sửa (vòng 1, quy tắc 5: cột đầu dùng số và tên phần của deck; câu nối Bài 02 chuyển từ trang tài liệu; vòng 2: bỏ chú "(đề)", nghĩa của nó ở ghi chú diễn giả). **Số đếm:** 55/60. **note-topic-id:** `lec-01-topic-19`. **Mục tiêu:** 1–5.

#### `lec01-s07-08` — Tài liệu tham khảo

- **Mạch / bước:** mạch 7, trang cuối phần giảng (NT15, NT-DSFA-10); nguồn của mọi ứng dụng đã nêu (NT-DSFA-14 bước 3); ≤ 4 mục (LIST4).
- **Mặt trang:**
  - danh sách
    - "Leskovec, Rajaraman, Ullman (2020). *Mining of Massive Datasets*, ấn bản 3. http://www.mmds.org"
    - "Silberschatz và cộng sự (2019), *Database System Concepts*; Cormen và cộng sự (2022), *Introduction to Algorithms*."
    - "Nelson, Gailly (1995), *The Data Compression Book*; Blum, Hopcroft, Kannan (2018), *Foundations of Data Science*."
    - "Hệ thống đã dẫn: Broder (1997); Lee (2022); Spark MLlib; BIODS 271; CS246; CMU 15-499."
- **Hình:** không.
- **Ghi chú diễn giả:** Broder và cộng sự (1997), Lee và cộng sự (2022) là nguồn của hàng AltaVista và C4. MMDS cho khối và đĩa (§1.3.4), chỉ mục băm (Ví dụ 1.6), tài liệu gần trùng (Ch. 3), mẫu trên dòng dữ liệu (§4.2.1). CS246 cho máy hỏng và chi phí truyền thông. Nelson và Gailly cho nén; Blum, Hopcroft, Kannan cho mô hình RAM và bất đẳng thức Markov. Mục đã dùng: MMDS §1.3, Ch. 3, §4.2, §5.1, §5.3; Silberschatz §15.2; Lee và cộng sự Phụ lục A; Spark MLlib mục LSH; BIODS 271 L12; CS246 01-intro; CLRS §2.1, §2.3.1. Nguồn: ghi chú bài giảng Bài 01, Hướng dẫn đọc thêm và tài liệu tham khảo.
- **Quyết định:** sửa (vòng 1: thêm Nelson–Gailly, Blum–Hopcroft–Kannan; gộp còn bốn mục theo LIST4; vòng 2: bỏ nhãn tự đặt "Ứng dụng:"). **Số đếm:** 58/60. **note-topic-id:** `lec-01-topic-20`. **Mục tiêu:** —.

### Mạch 8 — Bài tập trên lớp (`#/8`, 9 trang, 60 phút)

Recitation (NT-DSFA-10, NT-DSFA-12): mạch ngoài riêng sau Tổng kết. Mở bằng một trang "Nhắc lại:" mô hình lưu trú (Q4), vì phần Đọc thêm không lên deck. Hai bài của `exercises.md`, đều từ MMDS §1.2.4, tr. 8: Bài tập 01.10 (MMDS Bài 1.2.1) và Bài tập 01.11 (MMDS Bài 1.2.2). Trang đề có dòng nguồn sách trên mặt trang (NT-DSFA-8); lời giải dùng bước "Kiểm tra lại." mới của `exercises.md`, viết thành dòng "**Cách khác:**" hay công thức hiển thị. Phút: `s08-01` 5, `s08-02` 5, `s08-03`…`s08-05` mỗi trang 8, `s08-06` 5, `s08-07` 12, `s08-08` 9.

#### `lec01-s08-00` — Bài tập trên lớp (trang tiêu đề mạch, điểm vào mạch 8)

- **Mặt trang:** "8." trong `span.strand-number`; `h2` "Bài tập trên lớp"; `p.strand-keys` "mô hình lưu trú không phối hợp · kỳ vọng số biến cố trùng · tính tuyến tính của kỳ vọng · bất đẳng thức Markov · tỷ lệ nền".
- **Ghi chú diễn giả (khoảng 60 âm tiết):** hai bài tính kỳ vọng số biến cố trùng ngẫu nhiên trong một mô hình nền, rồi dùng kỳ vọng để chặn xác suất có ít nhất một biến cố. Công thức cần dùng nhắc lại ở trang sau; chứng minh ở phần đọc thêm của ghi chú.
- **Quyết định:** giữ. **Số đếm:** 0. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-01` — Nhắc lại: mô hình lưu trú không phối hợp

- **Mạch / bước:** recitation, trang "Nhắc lại:" (Q4): Định nghĩa 01.21, 01.22, Mệnh đề 01.23.
- **Mục đích:** đủ công thức để giải hai bài, không chứng minh lại.
- **Mặt trang:**
  - "**Nhắc lại:** $P$ người, $T$ ngày, $H$ khách sạn; mỗi ngày, mỗi người đi với xác suất $q$, chọn đều khách sạn, độc lập."
  - "Phép thử: cặp người và cặp ngày; trùng: cùng khách sạn cả hai ngày."
  - $$p=\frac{q^2}{H},\qquad\mathbb E[X]=\binom P2\binom T2\,p^2$$
- **Hình:** không (bỏ dùng lại `suy-luan-mau-luu-tru.svg` để giữ trần 40; trang nhắc lại không cần hình).
- **Ghi chú diễn giả:** Mệnh đề 01.23 dùng ba giả thiết: độc lập giữa người cho $q^2/H$, độc lập giữa ngày cho $p^2$, tính tuyến tính của kỳ vọng để cộng trên mọi phép thử, kể cả khi các biến cố không độc lập. $X$ đếm các bộ (cặp người, cặp ngày), không đếm cặp người. Hệ quả 01.25: $X$ nguyên không âm nên $\Pr(X\ge1)\le\mathbb E[X]$ (bất đẳng thức Markov với $\lambda=1$). $p$ là xác suất một cặp người cùng khách sạn trong một ngày; $\binom P2\binom T2$ là số phép thử. Nguồn: ghi chú bài giảng Bài 01, Đọc thêm, Định nghĩa 01.21, 01.22, Mệnh đề 01.23, Hệ quả 01.25; Leskovec và cộng sự 2020, §1.2.3, tr. 7.
- **Quyết định:** giữ (Q4). **Số đếm:** 38/40. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-02` — Bài tập 01.10: thay đổi quy mô và tiêu chuẩn trùng

- **Mạch / bước:** recitation, đề Bài tập 01.10 (trần 60).
- **Mặt trang:**
  - "**Câu hỏi:** $P=10^9$, $T=1000$, $H=10^5$, $q=0{,}01$ cho $\mathbb E[X]\approx249\,750$. Tính lại kỳ vọng khi đổi riêng:"
  - danh sách:
    - "(a) $T=2000$;"
    - "(b) $P=2\cdot10^9$ và $H=2\cdot10^5$;"
    - "(c) cặp người trùng trong ba ngày khác nhau; khách sạn mỗi ngày được khác."
  - "Nêu số phép thử, xác suất mỗi phép thử, kỳ vọng và kết luận."
  - "Nguồn: MMDS, Bài 1.2.1, §1.2.4, tr. 8."
- **Hình:** không.
- **Ghi chú diễn giả:** gợi ý: ở (a), (b) phép thử như Định nghĩa 01.22, chỉ các số đổi; ở (c), một phép thử là một cặp người cùng một bộ ba ngày khác nhau. Nguồn: tệp bài tập Bài 01, Bài tập 01.10; Leskovec và cộng sự 2020, Bài 1.2.1, §1.2.4, tr. 8.
- **Quyết định:** giữ. **Số đếm:** 57/60. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-03` — Bài tập 01.10, lời giải (a)

- **Mặt trang:**
  - "**Lời giải:** phép thử như cũ, xác suất mỗi phép thử vẫn $p^2=10^{-18}$; chỉ số cặp ngày đổi."
  - $$\frac{\binom{2000}{2}}{\binom{1000}{2}}=\frac{1\,999\,000}{499\,500}=\frac{3998}{999}\approx4{,}002$$
  - $$\mathbb E[X_a]=249\,749{,}99975025\cdot\frac{3998}{999}=999\,499{,}9990005\approx999\,500$$
  - "$\mathbb E[X_a]>1$: Hệ quả 01.25 không cho thông tin."
- **Hình:** không.
- **Ghi chú diễn giả:** cách tính trực tiếp: $\binom{10^9}{2}\binom{2000}{2}10^{-18}$ cho cùng $999\,499{,}9990005$; dòng thứ hai là bước "Kiểm tra lại." của lời giải. Tỷ số lớn hơn 4 một chút vì $999\cdot4=3996<3998$. Lỗi hay gặp: nhân đôi kỳ vọng vì số ngày nhân đôi; số cặp ngày tăng gần 4 lần. Nguồn: tệp bài tập Bài 01, lời giải Bài tập 01.10 (a).
- **Quyết định:** giữ. **Số đếm:** 26/40. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-04` — Bài tập 01.10, lời giải (b)

- **Mặt trang:**
  - "**Lời giải:** số cặp người và $p$ cùng đổi."
  - $$p=\frac{10^{-4}}{2\cdot10^5}=5\cdot10^{-10},\qquad p^2=2{,}5\cdot10^{-19}$$
  - $$\frac{\binom{2\cdot10^9}{2}}{\binom{10^9}{2}}=\frac{3\,999\,999\,998}{999\,999\,999}\approx4{,}000000002$$
  - $$\mathbb E[X_b]=\binom{2\cdot10^9}{2}\binom{1000}{2}\bigl(5\cdot10^{-10}\bigr)^2=249\,749{,}999875125\approx249\,750$$
  - "Số cặp người tăng xấp xỉ 4 lần, $p^2$ giảm đúng 4 lần: kỳ vọng gần như không đổi."
- **Hình:** không.
- **Ghi chú diễn giả:** kỳ vọng nhân với khoảng $1+5\cdot10^{-10}$. Hệ quả 01.25: kỳ vọng lớn hơn 1 nên cận không cho thông tin. Lỗi hay gặp: giữ $H=10^5$; đề cho số khách sạn tăng theo số người. Số cặp người tăng hơn 4 lần một chút; $p^2$ là xác suất mỗi phép thử. Nguồn: tệp bài tập Bài 01, lời giải Bài tập 01.10 (b).
- **Quyết định:** giữ. **Số đếm:** 28/40. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-05` — Bài tập 01.10, lời giải (c)

- **Mặt trang:**
  - "**Lời giải:** phép thử: cặp người và bộ ba ngày khác nhau; xác suất $p^3=10^{-27}$."
  - $$\binom{1000}{3}=166\,167\,000$$
  - $$\mathbb E[X_c]=\binom{10^9}{2}\binom{1000}{3}10^{-27}=0{,}0830834999169165\approx0{,}0831$$
  - "**Cách khác:** $249\,749{,}99975025\cdot\frac{998}{3}\cdot10^{-9}$ cho cùng số."
  - "Hệ quả 01.25, trong mô hình không phối hợp:"
  - $$\Pr(X_c\ge1)\le\mathbb E[X_c]\approx0{,}0831$$
- **Hình:** không.
- **Ghi chú diễn giả:** so với Ví dụ 01.12: số phép thử nhân $\binom{1000}{3}/\binom{1000}{2}=998/3$, xác suất mỗi phép thử nhân $p=10^{-9}$. Kết luận chỉ nói về dữ liệu sinh theo mô hình không phối hợp. Lỗi hay gặp: dùng $\binom{1000}{2}$ cho bộ ba ngày, hay đòi cùng khách sạn cả ba ngày. Xác suất $p^3$ đến từ tính độc lập giữa các ngày. Nguồn: tệp bài tập Bài 01, lời giải Bài tập 01.10 (c) và bước kiểm tra lại.
- **Quyết định:** sửa (vòng 1: nhãn "Đối chiếu:" thành "Cách khác:"). **Số đếm:** 30/40. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-06` — Bài tập 01.11: trùng tập mặt hàng

- **Mạch / bước:** recitation, đề Bài tập 01.11 (trần 60).
- **Mặt trang:**
  - "**Câu hỏi:** $10^8$ người, 100 lần mua mỗi năm, mỗi lần 10 trong 1000 mặt hàng."
  - "Giả thuyết: cặp khủng bố mua cùng một tập 10 mặt hàng trong một lần mua."
  - "Đánh giá khả năng cặp tìm được là khủng bố: mô hình nền (null model), phép thử, kỳ vọng, kết luận."
  - "Nguồn: MMDS, Bài 1.2.2, tr. 8."
- **Hình:** `trung-gio-hang-slide.svg` (mục 5; vẽ lại hình của ghi chú với nhãn ≤ 5 âm tiết: "người 1", "người 2", "cùng tập?", "1000 mặt hàng", "chọn 10").
- **Ghi chú diễn giả:** gợi ý: dựng mô hình nền như mô hình lưu trú: mỗi lần mua chọn đều một tập 10 mặt hàng, độc lập với các lần mua khác. Đề đầy đủ: một hệ thống tìm mọi cặp người đã mua cùng một tập mặt hàng; lời giải nêu cả giả thiết mà kết luận cần. Nguồn: tệp bài tập Bài 01, Bài tập 01.11; Leskovec và cộng sự 2020, Bài 1.2.2, §1.2.4, tr. 8.
- **Quyết định:** sửa (vòng 1: hình vẽ lại, nhãn ≤ 5 âm tiết theo cổng NT). **Số đếm:** 59/60. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-07` — Bài tập 01.11, lời giải: kỳ vọng

- **Mặt trang:**
  - "**Lời giải:** mô hình nền: mỗi lần mua chọn đều một trong $\binom{1000}{10}$ tập, độc lập."
  - "Phép thử: cặp người, cặp lần mua; $100\cdot100=10^4$ cặp lần mua mỗi cặp người."
  - $$\mathbb E[Y]=\frac{\binom{10^8}{2}\cdot10^4}{\binom{1000}{10}}=\frac{4\,999\,999\,950\,000\,000\cdot10^4}{2{,}634\times10^{23}}\approx1{,}90\times10^{-4}$$
  - $$\binom{1000}{10}<\frac{1000^{10}}{10!}\approx2{,}756\times10^{23}\ \Longrightarrow\ \mathbb E[Y]>1{,}814\times10^{-4}$$
- **Hình:** không.
- **Ghi chú diễn giả:** cố định tập của lần mua thứ nhất; lần mua thứ hai chọn đúng tập đó với xác suất $1/\binom{1000}{10}$, với $\binom{1000}{10}=263\,409\,560\,461\,970\,212\,832\,400$. Hai lần mua không cần cùng số thứ tự. Dòng hiển thị thứ hai cho cùng bậc, nhỏ hơn một chút $1{,}898\times10^{-4}$. Lỗi hay gặp: đếm $100$ cặp lần mua thay cho $10^4$. Dòng hiển thị thứ hai là cách kiểm khác bằng cận $1000^{10}/10!$. Nguồn: tệp bài tập Bài 01, lời giải Bài tập 01.11 và bước kiểm tra lại.
- **Quyết định:** sửa (vòng 1: rút chữ cho trung vị). **Số đếm:** 30/40. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

#### `lec01-s08-08` — Bài tập 01.11, lời giải: kết luận

- **Mặt trang:**
  - "**Lời giải:** $Y$ nguyên không âm; Hệ quả 01.25:"
  - $$\Pr(Y\ge1)\le\mathbb E[Y]\approx1{,}90\times10^{-4}$$
  - "Mô hình nền gần như không sinh cặp trùng nào."
  - "Kết luận khủng bố cần thêm tỷ lệ nền."
  - "Cần kiểm giả thiết chọn đều, độc lập trên dữ liệu thật."
- **Hình:** không.
- **Ghi chú diễn giả:** Nhận xét 01.26 (nguyên lý Bonferroni): chỉ tìm những mẫu hiếm đến mức khó xuất hiện trong dữ liệu ngẫu nhiên. Trùng tập mặt hàng thuộc loại này: kỳ vọng $1{,}90\times10^{-4}$, so với khoảng $249\,750$ biến cố trùng của hồ sơ lưu trú. Lỗi hay gặp: kết luận "là khủng bố" chỉ từ kỳ vọng nhỏ, bỏ qua tỷ lệ nền. Nguồn: tệp bài tập Bài 01, lời giải Bài tập 01.11; ghi chú bài giảng Bài 01, Nhận xét 01.26.
- **Quyết định:** sửa (vòng 1: bỏ tiêu chí chấm khỏi ghi chú diễn giả, NT-DSFA-12). **Số đếm:** 40/40. **note-topic-id:** `lec-01-topic-16`. **Mục tiêu:** đọc thêm.

## 7. Bản đồ mục tiêu (NT34)

Mục tiêu trên `s01-03`, mỗi dòng một động từ và một đối tượng, ≤ 12 âm tiết. Bài tập 01.1–01.9 nằm trong ghi chú; 01.10, 01.11 trong `exercises.md`.

| Mục tiêu | Trang | Việc sinh viên tự làm trên trang | Bài tập |
|---|---|---|---|
| 1. Đặc tả một bài toán dữ liệu | `s02-01`…`s02-08` | chọn chương trình đúng và nêu thành phần bị vi phạm (`s02-04`) | 01.1, 01.2 |
| 2. Tính số khối và lần truyền khối | `s03-01`…`s03-06` | tính $F$ (`s03-03`), $6F$ (`s03-06`) | 01.3 |
| 3. Chứng minh xét mọi cặp đúng; đếm số lần so | `s04-01`…`s04-17`, `s07-06` câu 1 | đọc bất biến trên lưới (`s04-11`), kiểm cận $5\le7\le11$ (`s04-13`), kiểm ngưỡng $\tau=2/5$ (`s04-17`) | 01.4 (câu hỏi ở ghi chú diễn giả `s04-14`, về nhà), 01.5 |
| 4. Chứng minh khi nào xét ít cặp vẫn đủ kết quả | `s05-01`…`s05-07`, `s07-03`, `s07-04`, `s07-05`, `s07-06` câu 2 | lập luận vì sao $(2,4)$ không tìm lại được (`s05-04`), giải 01.6 (`s07-03`) | 01.6 |
| 5. Ghép mỗi giới hạn với nhóm bài xử lý nó | `s06-01`…`s06-09` | chỉ nhánh trên bản đồ (`s06-08`), Bài tập 01.8 (`s06-09`) | 01.7, 01.8 |
| (đọc thêm, không là mục tiêu của deck) | `s08-01`…`s08-08` | Bài tập 01.10, 01.11 | 01.9 (về nhà), 01.10, 01.11 |

Trang không phục vụ mục tiêu nào: không có. Trang khung NT11 (`s01-02`…`s01-05`) và `s07-07`, `s07-08` phục vụ mọi mục tiêu.

## 8. Câu hỏi của mạch (NT33), câu hỏi tập trung (NT13) và ví dụ làm tay (NT23)

| Mạch | Câu hỏi tập trung / trang trả lời | Câu hỏi kiểm tra (trang) | Dạng | Lời giải trên mặt trang | Ví dụ làm tay của mạch |
|---|---|---|---|---|---|
| 2 | đặc tả phải ghi gì để loại cách nạp trọn (`s02-01`) / `s02-03`, `s02-04` | chương trình nào giải bài toán (`s02-04`) | chọn đáp án A–D; (A), (B) sai đầu ra, (C) vượt ngân sách | (D) | Ví dụ 01.1, bảng tổng đang chạy (`s02-02`) |
| 3 | đọc hết tệp tốn bao nhiêu khối, bao lâu (`s03-01`) / `s03-03` | ba lượt tốn bao nhiêu lần truyền (`s03-06`) | một số | $6F=91\,552\,740$ | Ví dụ 01.3, tệp 1 TB (`s03-03`) |
| 4 | câu nối trên `s04-01`, ba câu ở ghi chú diễn giả / `s04-16` | với $\tau=2/5$, cặp $(1,2)$ có thuộc $R$ (`s04-17`) | chọn đáp án; (A) "gần ngưỡng thì giữ", (C) làm tròn | (B), $15<16$ | Ví dụ 01.5, ba tập chạy tay (`s04-10`, `s04-11`) |
| 5 | tốn bao nhiêu, thiếu cặp nào, khi nào đủ $R$ (`s05-01`) / `s05-03`, `s05-04`, `s05-05` | kiểm ngưỡng chính xác hơn có tìm lại $(2,4)$ (`s05-04`) | một kết luận | không, vì $(2,4)\notin A$ | Ví dụ 01.7, bốn tập trên lưới (`s05-03`) |
| 6 | mẫu cho tỷ lệ lặp bao nhiêu (`s06-01`) / `s06-02`, `s06-03` | hai tỷ lệ khi $\mu_1=20$, $\mu_2=5$ (`s06-02`) | một kết quả | $1/5$ và $1/59$ | Ví dụ 01.8 (`s06-01`, `s06-02`) |
| 7 | câu hỏi của `s01-05` / `s07-05` | Bài tập 01.6 (`s07-03`); câu hỏi tự kiểm tra (`s07-06`) | một lập luận; hai câu tính | `s07-04`; `s07-06` hiện dần | Bài tập 01.6 (Q3) |
| 8 | — | Bài tập 01.10 (`s08-02`), 01.11 (`s08-06`) | bài của sách | `s08-03`…`s08-05`, `s08-07`, `s08-08` | (recitation) |

## 9. Số đã tính lại

Mọi số trên mặt trang và ghi chú diễn giả tính lại bằng `scratchpad/lec01/sb/so_storyboard.py` (chạy các khối `python fold` của ghi chú: `xet_moi_cap`, `dat_nguong`, `tron_dem_giao`, `xac_minh`, rồi số học `fractions`, `math.comb`). Kết quả khớp ghi chú cc4feca:

- **Mạch 1:** $\binom42=6$; $5+6-3=8$.
- **Mạch 2:** bảng tổng đang chạy: sau dòng 1 a.vn 40; dòng 2 a.vn 40, b.vn 25; dòng 3 a.vn 55, b.vn 25; dòng 4 thêm c.vn 0 (tổng 80 = 40 + 25 + 15 + 0); một véc-tơ $3072\cdot4=12\,288$ byte; kho $12\,288\cdot10^{10}$ byte $=122{,}88$ TB; $\binom{10^6}{2}=499\,999\,500\,000$; số truy vấn bằng công việc: $499\,999\,500\,000/10^6=499\,999{,}5$; phá hòa: khoảng cách $(3,1,3,2)$ cho $\mathcal N_2=\{2,4\}$, $\mathcal N_3=\{2,4,1\}$.
- **Mạch 3:** $10^{12}/65\,536=15\,258\,789{,}0625$, $F=15\,258\,790$ (kiểm $15\,258\,789\cdot65\,536<10^{12}\le F\cdot65\,536$); $10^{12}/10^8=10^4$ s $\approx2{,}78$ h; $F\cdot0{,}01=152\,587{,}9$ s $\approx1{,}766$ ngày; tỷ số $15{,}26$; $2F=30\,517\,580$; $6F=91\,552\,740$.
- **Mạch 4:** trộn $C_1$ với $C_2$: 7 lần so (a<b, c>b, c=c, d=d, f>e, f<g, g=g), $\gamma=3$, h không so; $(1,3)$: 5, $\gamma=5$; $(2,3)$: 7, $\gamma=3$; $(1,4)$: 7, $\gamma=2$, SIM $1/4$; $(2,4)$: 6, $\gamma=5$, SIM $5/6$; $(3,4)$: 7, $\gamma=2$. `xet_moi_cap` ba tập: $\{(1,3)\}$, 19 lần so; bốn tập: $\{(1,3),(2,4)\}$, $7+5+7+7+6+7=39$ lần so. Kiểm ngưỡng vòng 1: $3\cdot2=6<1\cdot(5+6-3)=8$; vòng 2: $10\ge5$. Cận ba tập $3\cdot2\cdot6=36\ge19$. $\tau=2/5$: $15<16$; $\tau=3/8$: $24\ge24$. Kho một triệu: $\binom{10^6}{2}\cdot500=249\,999\,750\,000\,000$, $\cdot1000=499\,999\,500\,000\,000$; $249\,999{,}75$ s $=2{,}8935$ ngày, $499\,999{,}5$ s $=5{,}787$ ngày; $2{,}5\times10^{14}/10^9=2{,}5\times10^5$ s.
- **Mạch 5:** `xac_minh` với $A=\{(1,2),(1,3)\}$: $\{(1,3)\}$, 12 lần so; cận $2L\lvert A\rvert=2\cdot6\cdot2=24$; với $A=\{(1,3),(2,4),(3,4)\}$: $\{(1,3),(2,4)\}$, $5+6+7=18$ lần so, độ thu hồi 1; độ thu hồi của $A=\{(1,2),(1,3)\}$: $1/2$. Câu tự kiểm tra: $\binom{2000}{2}=1\,999\,000$; $2000\cdot1999\cdot100=399\,800\,000$; $2\cdot100\cdot10^4=2\,000\,000$; độ thu hồi $90/100$.
- **Mạch 6:** cây: $1/100$, $9/100$, $9/100$, $81/100$, giữ một lần $18/100$; $\mu_1=\mu_2=10$: $1/2$ và $10/290=1/29$; $\mu_1=20$, $\mu_2=5$: $5/25=1/5$ và $5/295=1/59$; $F=500\,000/100=5000$; tra $1+1=2$, $r=3$: 4; sáu cụm a, ab, aa, c, abc, abcb (độ dài $1+2+2+1+3+4=13$), cặp $(0,a)(1,b)(1,a)(0,c)(2,c)(5,b)$ giải lại thành `aabaacabcabcb`; phi ví dụ 10 ký tự.
- **Recitation:** $p=10^{-4}/10^5=10^{-9}$; $\mathbb E[X]=249\,749{,}99975025$; (a) $\cdot3998/999=999\,499{,}9990005$; (b) $p=5\cdot10^{-10}$, $\mathbb E=249\,749{,}999875125$, tỷ số số cặp $4{,}000000002$; (c) $\binom{1000}{3}=166\,167\,000$, $\mathbb E=0{,}0830834999169165$, cách khác $\cdot998/3\cdot10^{-9}$ cho cùng số; $\binom{10^8}{2}=4\,999\,999\,950\,000\,000$; $\binom{1000}{10}=263\,409\,560\,461\,970\,212\,832\,400\approx2{,}634\times10^{23}$; $\mathbb E[Y]\approx1{,}898\times10^{-4}$; $1000^{10}/10!\approx2{,}756\times10^{23}$ cho $1{,}814\times10^{-4}$.

## 10. Ngân sách trang, thời gian và mật độ

**Trang và phút.** 66 trang giảng (mạch 1–7: 5, 9, 7, 18, 8, 10, 9; tối đa 70 theo quy tắc 2) và 9 trang recitation. Phút: 8, 14, 13, 43, 15, 17, 10 (cộng 120); recitation 60.

**Mật độ** (bộ đếm mô phỏng `deck_lint.py`: `scratchpad/lec01/chk-sb-dem2.py`, đếm trên mặt trang của mục 6; không đếm nhãn hình vì mọi nhãn ≤ 5 âm tiết theo mục 5). Người viết deck đo lại bằng `deck_lint.py`.

| Trang | Tiêu đề | Số đếm | Trần | Hình |
|---|---|---|---|---|
| `s01-02` | Tiên quyết và quy ước | 34 | 40 | — |
| `s01-03` | Mục tiêu học tập | 45 | 60 | — |
| `s01-04` | Nội dung | 56 | 60 | — |
| `s01-05` | Vấn đề trung tâm | 29 | 30 | có |
| `s02-01` | Tệp siêu dữ liệu lớn hơn bộ nhớ | 29 | 30 | có |
| `s02-02` | Ví dụ: bốn bản ghi của tệp siêu dữ liệu | 30 | 40 | — |
| `s02-03` | Bài toán dữ liệu | 40 | 40 | — |
| `s02-04` | Chương trình giải bài toán tổng byte | 40 | 40 | — |
| `s02-05` | So sánh các bài toán trên kho web | 58 | 60 | — |
| `s02-06` | $k$ hàng xóm gần nhất | 27 | 30 | có |
| `s02-07` | Quy mô của một kho véc-tơ | 29 | 30 | có |
| `s02-08` | Bài tập: số đối tượng phải xét | 58 | 60 | — |
| `s03-01` | Đĩa trao đổi dữ liệu theo khối | 30 | 30 | có |
| `s03-02` | Khối, lần truyền khối và lượt quét | 40 | 40 | — |
| `s03-03` | Ví dụ: tệp 1 TB | 29 | 30 | có |
| `s03-04` | Chi phí của lượt quét | 30 | 30 | có |
| `s03-05` | Mô hình chi phí | 29 | 30 | có |
| `s03-06` | Bài tập: ba lượt sắp xếp | 40 | 40 | — |
| `s04-01` | Tài liệu thành tập shingle | 30 | 30 | có |
| `s04-02` | Độ tương đồng Jaccard | 30 | 40 | — |
| `s04-03` | Bài toán tìm cặp gần trùng | 40 | 40 | — |
| `s04-04` | Ví dụ: bốn tập, ngưỡng $1/2$ | 26 | 40 | — |
| `s04-05` | Ứng dụng của bài toán tìm cặp gần trùng | 40 | 40 | — |
| `s04-06` | Tính chất của độ tương đồng và của $R$ | 40 | 40 | — |
| `s04-07` | Duyệt mọi cặp, đếm giao bằng phép trộn | 30 | 30 | có |
| `s04-08` | Thuật toán: xét mọi cặp | 19 | 40 | — |
| `s04-09` | Thuật toán: thủ tục trộn đếm giao | 19 | 40 | — |
| `s04-10` | Ví dụ: xét mọi cặp trên ba tập, trộn $C_1$ với $C_ | 20 | 30 | có |
| `s04-11` | Ví dụ: xét mọi cặp trên ba tập, vòng ngoài | 28 | 30 | có |
| `s04-12` | Cài đặt xét mọi cặp: các điểm cần lưu ý | 39 | 40 | — |
| `s04-13` | Tính đúng: thủ tục trộn đếm đúng giao | 50 | 50 | — |
| `s04-14` | Tính đúng: xét mọi cặp | 50 | 50 | — |
| `s04-15` | Chi phí: xét mọi cặp | 40 | 40 | — |
| `s04-16` | Chi phí trên kho một triệu tài liệu | 28 | 40 | — |
| `s04-17` | Bài tập: mọi ngưỡng giữ một cặp | 40 | 40 | — |
| `s05-01` | Chỉ xác minh các cặp ứng viên | 29 | 30 | có |
| `s05-02` | Thuật toán: xác minh | 29 | 40 | — |
| `s05-03` | Ví dụ: xác minh trên bốn tập | 27 | 30 | có |
| `s05-04` | Xác minh trả đúng $A\cap R$ | 38 | 40 | — |
| `s05-05` | Chi phí: xác minh | 36 | 40 | — |
| `s05-06` | Độ thu hồi | 25 | 40 | — |
| `s05-07` | Ví dụ: tập ứng viên chứa $R$ | 26 | 30 | có |
| `s06-01` | Dòng dữ liệu: chỉ lưu một phần mười bản ghi | 29 | 30 | có |
| `s06-02` | Kỳ vọng trên mẫu | 40 | 40 | — |
| `s06-03` | Sửa đơn vị mẫu: chọn người dùng | 27 | 30 | có |
| `s06-04` | Nén: lưu ít byte hơn | 40 | 40 | — |
| `s06-05` | Ví dụ: chuỗi có cụm lặp | 25 | 30 | có |
| `s06-06` | Tra một khóa mà không quét cả tệp | 30 | 40 | — |
| `s06-07` | Ví dụ: chỉ mục băm theo số điện thoại | 29 | 30 | có |
| `s06-08` | Bản đồ học phần | 15 | 30 | có |
| `s06-09` | Bài tập: giới hạn và nhóm bài | 57 | 60 | — |
| `s07-01` | Bảng tổng kết | 55 | 60 | — |
| `s07-02` | Bảng tổng kết (tiếp) | 58 | 60 | — |
| `s07-03` | Bài tập: bộ lọc và xác minh chính xác | 59 | 60 | — |
| `s07-04` | Bài tập: bộ lọc và xác minh chính xác | 24 | 30 | có |
| `s07-05` | Vấn đề trung tâm | 28 | 30 | có |
| `s07-06` | Câu hỏi tự kiểm tra | 39 | 40 | — |
| `s07-07` | Bài tập về nhà | 55 | 60 | — |
| `s07-08` | Tài liệu tham khảo | 58 | 60 | — |
| `s08-01` | Nhắc lại: mô hình lưu trú không phối hợp | 38 | 40 | — |
| `s08-02` | Bài tập 01.10: thay đổi quy mô và tiêu chuẩn trùng | 57 | 60 | — |
| `s08-03` | Bài tập 01.10, lời giải (a) | 26 | 40 | — |
| `s08-04` | Bài tập 01.10, lời giải (b) | 28 | 40 | — |
| `s08-05` | Bài tập 01.10, lời giải (c) | 30 | 40 | — |
| `s08-06` | Bài tập 01.11: trùng tập mặt hàng | 59 | 60 | có |
| `s08-07` | Bài tập 01.11, lời giải: kỳ vọng | 30 | 40 | — |
| `s08-08` | Bài tập 01.11, lời giải: kết luận | 40 | 40 | — |

Tổng hợp (v3, sau vòng rà 2): 67 trang được đếm (không đếm bìa và trang tiêu đề mạch); 0 trang vượt trần; 35 trang ≤ 30; trung vị phần giảng 30, cả deck 30. Hai trang "Tính đúng" (`s04-13`, `s04-14`) dùng trần 50 (mục 11).

## 11. Ngoại lệ lint dự kiến

| Mã | Trang | Lý do | Căn cứ |
|---|---|---|---|
| `STRUCT` (mã bìa) | `s01-01` | mã trang theo quy ước `lec01-sKK-mm`, không đuôi `-1-01` | NGUYEN-TAC-HOC-PHAN §5 |
| `STRUCT` (số mạch ngoài) | cả deck | 8 `section` ngoài: bảy mạch giảng của NT-DSFA-18 cộng recitation tách riêng sau Tổng kết | NT-DSFA-18, NT-DSFA-10; §5 |
| `STRUCT` (mạch cuối, trang cuối) | `s08-00`, `s08-08` | mạch cuối là "Bài tập trên lớp", trang cuối là lời giải Bài tập 01.11; "Tổng kết" là mạch 7, "Tài liệu tham khảo" là trang cuối của mạch 7 (`s07-08`) | §5 |
| `STRUCT` (fragment ngoài trang chạy tay) | `s07-06` | lời giải câu hỏi tự kiểm tra hiện dần; cấu hình lint của học phần ghi `fragments: handrun-only` | quy tắc 4 của điều phối viên; NT-DSFA-16 (c) (mạch Tổng kết được dùng fragment); NT33 |
| `SYLL40` | `s04-13` (50), `s04-14` (50) | trang "Tính đúng: …" trần 50, không hình | NT-DSFA-16 (c) |
| `NOTES150` | `s04-13`, `s04-14`; có thể `s06-08` | tiêu đề "Tính đúng: …" không nằm trong danh sách tiêu đề được 250 của lint; ghi chú diễn giả của tính đúng tới khoảng 250 âm tiết. `s06-08` mang năm câu ý tưởng nhóm (Q8): người viết deck đo, vượt 150 thì rút hai câu về số bài | §5; NT22 |
| `NOTECOPY` | `s01-04` | tám mục "Nội dung" trùng tên mục `##` của ghi chú (NT10 bắt buộc trùng) | NT10 |
| `FORMLEG` (cảnh báo) | `s03-03`, `s05-04`, `s06-01`, `s06-02`, `s04-17`, `s08-01`, `s08-03`…`s08-05`, `s08-07`, `s08-08` | công thức hiển thị là dòng thay số, ba kết luận của một mệnh đề hay bất đẳng thức kết luận, không phải công thức trung tâm cần chú giải | NT31 chỉ cho công thức trung tâm (mục 4) |
| NT23 (không phải mã lint) | `s02-07`, `s04-04`, `s04-16`, `s05-07`, `s06-03`, `s06-05`, `s06-07` | ví dụ ngoài ví dụ làm tay của mạch, mỗi trang một bảng gọn hay một dòng kết quả; `s06-05`, `s06-07` là "mỗi giới hạn đúng một ví dụ" của mạch khung 6 (NT-DSFA-18 (5)); `s04-04` là bảng SIM bốn tập dùng lại ở mạch 5; `s05-07` kiểm chiều đảo của Mệnh đề 01.17 | NT23; NT-DSFA-18 |
| BT-DSFA (nguồn bài tập) | `s07-03`, `s07-04` | Bài tập 01.6 là bài tổng hợp của ghi chú, không từ sách (quyết định Q3) | Q3; BT-DSFA |
| Recitation mở bằng "Nhắc lại:" phần Đọc thêm | `s08-01` | phần Đọc thêm không lên deck, trừ trang nhắc lại công thức cần cho hai bài của sách (quyết định Q4) | Q4; quy tắc 3 của điều phối viên |

Không dự kiến: `INLINEREL` (mọi công thức trong dòng có hai quan hệ trở lên đã chuyển thành công thức hiển thị hay nằm trong ô bảng), `LIST4` (danh sách tám mục chỉ ở `s01-04`, trần 60; `s07-08` gộp còn bốn mục), `DISP3` (tối đa ba công thức hiển thị mỗi trang, `s04-16` đúng ba), `CELL6`, `OBJ12`, `THESIS22`, `LABEL`, `BANNED`, `SVGLABEL5` (mục 5).

## 12. Chỗ lệch so với `outline.md` §4.3

1. **Số trang** 66 thay 70 trang giảng. Mạch 3 (9 → 7): ý tưởng chứng minh Mệnh đề 01.5 thành hình đếm theo lượt (`s03-04`); Nhận xét 01.6 xuống ghi chú diễn giả (`s03-03`); Định nghĩa 01.7 thành hình (`s03-05`). Mạch 4 (19 → 18): Ví dụ 01.4 gộp với trang shingle (`s04-01`). Mạch 5 (9 → 8): bỏ hình độ thu hồi tại $k$ (mục 12.4); chứng minh Mệnh đề 01.17 ở ghi chú diễn giả, lý do một dòng trên mặt trang. Mạch 6 (11 → 10): bỏ trang số khối kết nối bảng (Q2), bảng bản đồ 12 hàng thành nhãn hình (`s06-08`), thêm trang mẫu theo người dùng (`s06-03`). Mạch 7 (8 → 9): mục 12.6. Thời gian: mạch 2 15 → 14, mạch 3 17 → 13, mạch 4 35 → 43 (chạy tay có hình và tính đúng), mạch 6 18 → 17, mạch 7 12 → 10.
2. **Hình.** Thay H1 (cấu trúc chương) bằng hình vấn đề trung tâm (`van-de-trung-tam-slide.svg`, quy tắc 6). H6 (bộ lớp hai con trỏ) khôi phục thành `tron-dem-giao-*` (quy tắc 2). Bỏ H7 (hình bất biến riêng; bất biến hiện trên lưới chạy tay `s04-11`), H9 (mục 12.4). Thêm hình cho mọi trang có nhãn dài hay bảng thay được bằng hình (mục 5).
3. **Mục tiêu.** Dạng ngắn trên deck khác cột "Dạng ngắn" của `outline.md` §6.1 ở ba dòng: mục tiêu 2 "Tính số khối và lần truyền khối", mục tiêu 3 "Chứng minh xét mọi cặp đúng; đếm số lần so", mục tiêu 4 "Chứng minh khi nào xét ít cặp vẫn đủ kết quả" (không dùng ký hiệu chưa định nghĩa ở trang mục tiêu).
4. **Độ thu hồi tại $k$.** Dàn ý có ví dụ năm hàng xóm (H9); ghi chú cc4feca chỉ có Định nghĩa 01.18 (b), không có ví dụ số, nên `s05-06` chỉ nêu định nghĩa và dòng thay số của độ thu hồi trên bốn tập (P1). Đề xuất ở mục 13.
5. **Câu hỏi mạch 6.** Dàn ý hỏi về bảng 400 khối và bộ nhớ 20 khối (Tình huống 01.2); theo Q2, kết nối bảng chỉ còn ở Tình huống 01.2 của ghi chú, ví dụ đĩa duy nhất là chỉ mục băm. Câu hỏi của mạch là hai tỷ lệ của Ví dụ 01.8 với $\mu_1=20$, $\mu_2=5$ (câu hỏi tự kiểm tra 1 của §5).
6. **Bài tập về nhà** tách thành trang riêng `s07-07`; câu nối sang Bài 02 nằm ở trang này.
7. **Hiện dần ở mạch Tổng kết:** chỉ lời giải câu hỏi tự kiểm tra (`s07-06`, quy tắc 4).
8. **Thứ tự Tổng kết:** Bài tập 01.6 (đề, lời giải) đứng trước "Vấn đề trung tâm" (quy tắc 5).
9. **Mạch 2:** ví dụ làm tay đứng trước định nghĩa (bài toán, ví dụ, định nghĩa), theo báo cáo mạch 2.

## 13. Đề xuất sửa ghi chú (cho điều phối viên; không sửa ghi chú)

| Mức | Vị trí | Vấn đề | Đề xuất |
|---|---|---|---|
| trung bình | `exercises.md` | Tệp bài tập củng cố chỉ có Bài tập 01.10, 01.11 (phần đọc thêm); mục tiêu 1–5 chỉ có bài tập dựng trong ghi chú (01.1–01.8) | Thêm bài từ sách cho mục tiêu 3, ví dụ MMDS Bài tập 3.1.1 (độ tương đồng Jaccard của ba tập), theo BT-DSFA; tác giả quyết |
| trung bình | §3.4, Mệnh đề 01.14 | Không có trường hợp trung bình; báo cáo mạch 4 và toàn bài đề nghị thêm. Khi mọi $\lvert C_i\rvert=L$, mọi đầu vào nằm giữa $\binom N2L$ và $\binom N2\cdot2L$, nên cả trung bình là $\Theta(N^2L)$ | Thêm một câu sau Mệnh đề 01.14; sau đó deck thêm một dòng ở `s04-15` |
| nhẹ | §3.1, Ví dụ 01.4 | Không có ví dụ chuỗi ký tự thành tập shingle (Đ2 của báo cáo toàn bài) | Thêm hai câu ngắn khác nhau một từ, shingle độ dài 3; hình `jaccard-slide.svg` có thể thêm dải "cắt thành shingle" |
| nhẹ | §2.1, Ví dụ 01.3 | Báo cáo mạch 3 đề nghị nhãn "0,66 ms mỗi khối" (thời gian truyền một khối $65\,536/10^8$ s) cạnh 10 ms truy cập | Thêm một dòng tính vào Ví dụ 01.3 nếu tác giả muốn tách thời gian truy cập và thời gian truyền |
| nhẹ | §4.1, sau Mệnh đề 01.17 | Báo cáo mạch 5 đề nghị điều kiện số cho kho $10^6$: $2\cdot500\cdot\lvert A\rvert<\binom{10^6}2$ cho $\lvert A\rvert<5\cdot10^8$; cũng là giá trị cần nếu hình Tổng kết muốn vẽ thanh xác minh có độ dài | Thêm một dòng thay số; deck hiện chỉ ghi "phụ thuộc $\lvert A\rvert$" |
| nhẹ | §5.1, sau Ví dụ 01.8 | Báo cáo mạch 6 đề nghị nêu bộ nhớ của mẫu theo người dùng (vẫn khoảng $1/10$ số bản ghi khi mỗi người có số bản ghi gần nhau) | Thêm một câu nếu tác giả muốn; deck không nêu số này |
| nhẹ | §5.2, Ví dụ 01.9 | Ghi chú không nói bộ giải mã tự dựng lại bảng cụm đã gặp (vì sao dung lượng không tính bảng này) | Thêm một câu; deck chỉ vẽ bảng "cụm đã gặp" trên hình |
| nhẹ | §4.2, Định nghĩa 01.18 (b) | Độ thu hồi tại $k$ không có ví dụ số | Thêm một dòng thay số (ví dụ $k=5$, phương pháp trả 4 trong 5 hàng xóm đúng: $0{,}8$) nếu tác giả muốn giữ H9 |

## 14. Điểm mở

1. **Trung vị sát trần.** Bộ mô phỏng cho trung vị phần giảng 30 và cả deck 30 (35 trên 67 trang được đếm ≤ 30). Người viết deck đo lại bằng `deck_lint.py`; mọi chữ thêm khi dựng deck trên một trang ≤ 30 phải bù bằng chữ bớt ở trang khác trong nhóm đó. Các trang ở đúng 30 (`s02-02`, `s03-01`, `s03-04`, `s04-01`, `s04-02`, `s04-07`, `s06-06`, `s08-05`, `s08-07`) không được thêm chữ.
2. **Nhãn hình.** Mọi nhãn ≤ 5 âm tiết theo mục 5; người vẽ chạy `svg_labels` của lint trên từng tệp (nhất là `mo-hinh-chi-phi-slide.svg`, `ban-do-hoc-phan-slide.svg`, `luoi-xac-minh-*`, nơi có nhiều dòng nhãn xếp chồng).
3. **`td.fragment`** ở `s05-03` (hai bước trên một hàng bảng): nếu lint hay Reveal không nhận, tách hàng $(1,2)$ thành hai hàng con hay ghi ngoại lệ.
4. **Bài tập 01.4.** Câu hỏi về bất biến nằm ở ghi chú diễn giả của `s04-14` và ở bài tập về nhà vì trang "Tính đúng" đã ở trần 50; báo cáo toàn bài (Đ13) đề nghị dùng nó làm câu hỏi cuối mạch 4 thay $\tau=2/5$. Tác giả quyết.
5. **Ứng dụng của bài toán trung tâm** nêu một lần, ở `s04-05` (sáu hệ thống, bước 3 của NT-DSFA-14); hàng gần trùng của `s02-05` không ghi hệ thống, hình `s01-05` chỉ nêu cái hại ("kết quả lặp"). Lời dặn của người rà "ứng dụng nêu một lần ở mạch 1" trái NT-DSFA-18 (ứng dụng ở bước 3 của mạch 4): tác giả quyết; nếu theo lời dặn thì cần ghi ngoại lệ ở mục 11.
7. **Hiện dần ở `s03-04`.** Báo cáo mạch 3 đề nghị ba hàng lượt và ô viền gạch hiện theo bốn lượt bấm (cần ngoại lệ `STRUCT` cho P7). Storyboard giữ hình tĩnh; tác giả quyết.
8. **Mốc hòa vốn $\lvert A\rvert<5\cdot10^8$** (báo cáo mạch 5, 7, vòng 1 và 2): ghi chú chưa có dòng thay số này (mục 13). Khi ghi chú có, thêm vạch "hòa vốn" vào hàng xác minh của `tong-ket-slide.svg` và dòng thay số vào `s05-05`.
6. Nguồn ứng dụng `s04-05` (Google News, AltaVista 30 triệu trang): người viết deck đối chiếu tên nguồn với danh mục tham khảo của ghi chú trước khi ghi vào ghi chú diễn giả và `s07-08`.

## 15. Phản hồi vòng 1

Áp dụng mọi điểm của cổng NT và của tám báo cáo khi điểm đó đúng ghi chú cc4feca, không trái NT/VP và giữ trần mật độ (quy tắc 1). Các trang thêm: `s04-09` (listing TRỘN-ĐẾM-GIAO tách riêng, quy tắc 7) và `s06-03` (mẫu theo người dùng, quy tắc 2 ưu tiên 3). Không bỏ trang nào. Các điểm không áp dụng hay chỉ áp dụng một phần:

| Báo cáo | Đề xuất | Xử lý | Lý do |
|---|---|---|---|
| toàn bài | Đ1: đưa bảng ứng dụng của mạch 4 lên mạch 1 | bác bỏ | quy tắc 3: NT-DSFA-18 đặt ứng dụng bài toán trung tâm ở bước 3 của mạch 4, bảng chung ở mạch 2 |
| toàn bài | Đ2: ví dụ chuỗi ký tự thành shingle trên hình | chuyển mục 13 | ghi chú không có ví dụ này (P1); mặt trang `s04-01` đã có câu lý do dùng tập |
| toàn bài | Đ6: cột "mỗi lần" ghi "min đến 2L" ở bảng chi phí; câu "kể cả trung bình" | áp dụng một phần | cận min nằm ở Bổ đề trộn (`s04-13`) và công thức kho một triệu (`s04-16`); thêm vào bảng làm `s04-15` vượt 40; trường hợp trung bình chưa có trong ghi chú (mục 13) |
| toàn bài | Đ7: dòng "bốn tập: 6 vòng, 39 lần so" trên trang chạy tay vòng ngoài | bác bỏ | trang chạy tay ba tập; số 39 xuất hiện ở hình `s05-01` và lưới `s05-03`, nơi nó được so với 12 |
| toàn bài | Đ12: thêm công thức hiển thị cho tính chất (e) | áp dụng dạng khác | cột "Vì sao" của bảng ghi "nhân với $c\lvert C\cup C'\rvert>0$" cho (e) và một lý do cho mỗi tính chất; giữ trần 40 |
| toàn bài | Đ13: thay câu hỏi cuối mạch 4 bằng Bài tập 01.4 | không áp dụng, chờ tác giả | `outline.md` §4.3 chọn $\tau=2/5$; báo cáo cũng ghi "tác giả quyết"; 01.4 nằm ở ghi chú diễn giả `s04-14` và bài về nhà (mục 14) |
| toàn bài | Đ15: "Tệp siêu dữ liệu 1 TB" trên `s03-01` | áp dụng ở ghi chú diễn giả | mặt trang giữ "Tệp 1 TB" để trang có hình ≤ 30; câu nối ở ghi chú diễn giả |
| mạch 1 | dùng hình cấu trúc chương | bác bỏ, thay bằng hình vấn đề trung tâm | quy tắc 6 cho chọn một trong hai; hình vấn đề trung tâm mang bốn câu hỏi con, "Nội dung" đã mang tám mục |
| mạch 2 | chạy tay bảng tổng bằng fragment ở `s02-02` | áp dụng dạng tĩnh | P7 và NT-DSFA-14 chỉ cho fragment ở trang chạy tay ngay sau listing; bảng tổng đang chạy vẫn đọc theo dòng |
| mạch 2 | hình ba khối cho Định nghĩa 01.1 (`bai-toan-du-lieu-slide.svg`) | bác bỏ | trang có hình trần 30; định nghĩa ba thành phần và dòng thuật toán đúng cần 39 |
| mạch 2 | giữ "quan hệ đầu vào–đầu ra" trên mặt trang `s02-03` | áp dụng một phần | mặt trang ghi "$\mathrm{Out}(I)$: các đầu ra chấp nhận được" để giữ trần 40; tên quan hệ ở cụm khóa `s02-00` và ghi chú diễn giả |
| mạch 3 | nhãn "0,66 ms" mỗi khối trên hình | chuyển mục 13 | ghi chú không tính số này; hình giữ 10 ms và $10^8$ byte/s của ghi chú |
| mạch 3 | Tình huống 01.2 (kết nối bảng) cho mạch 3 hay 6 | bác bỏ | quyết định Q2: chỉ mục băm là ví dụ đĩa duy nhất; đổi mạch là cấu trúc (quy tắc 3) |
| mạch 4 | bỏ `s04-05`, gộp ứng dụng vào `s02-05` | bác bỏ | quy tắc 3 và NT-DSFA-18 (4); ghi ở mục 14 cho tác giả |
| mạch 4 | H4: trang và hình bất biến riêng | bác bỏ | tùy chọn trong báo cáo, chỉ khi bỏ `s04-05`; bất biến đã hiện trên lưới và cột $\mathcal O_\ell$ của `s04-11` |
| mạch 4 | cột "Ba tập" (19 so với 36) trong bảng chi phí | chuyển ghi chú diễn giả | trang chi phí ở trần 40 |
| mạch 4 | trường hợp trung bình | chuyển mục 13 | ghi chú cc4feca không phân tích (P1) |
| mạch 5 | listing hai cột XÉT-MỌI-CẶP và XÁC-MINH | bác bỏ | quy tắc 7: dòng 55 ký tự xuống dòng khi chia hai cột; thay bằng dòng "Khác XÉT-MỌI-CẶP: …" trên `s05-02` |
| mạch 5 | hình hai vòng riêng cho `s05-04` | bác bỏ | trang có hình trần 30, mệnh đề, lý do và câu hỏi cần 40; vòng $A$, $R$ đã ở lớp cuối của `s05-03` ngay trước |
| mạch 5 | hai thanh chi phí ở `s05-05`; hàng bộ nhớ trong bảng | bác bỏ; bộ nhớ chuyển ghi chú diễn giả | báo cáo ghi tùy chọn; hình hay hàng thêm làm trang vượt trần |
| mạch 5 | điều kiện số $\lvert A\rvert<5\cdot10^8$ cho kho $10^6$ | chuyển mục 13 | ghi chú chưa có (P1) |
| mạch 5 | câu đánh đổi "muốn bớt thiếu phải tăng $\lvert A\rvert$" trên `s05-06` | chuyển ghi chú diễn giả của `s05-04` | giữ trung vị ≤ 30 (quy tắc 8); vùng "bỏ sót" có trên hình `s05-03` |
| mạch 6 | LZ78 chạy tay ▶ từng cặp | bác bỏ | P7: fragment chỉ ở trang chạy tay sau listing; ví dụ của mạch khung là hình tĩnh có mũi tên tham chiếu và bảng cụm đã gặp |
| mạch 6 | gộp hai trang chỉ mục băm | bác bỏ | ngân sách trang còn chỗ (66/70); định nghĩa và ví dụ tách giữ mỗi trang ≤ 30 |
| mạch 6 | câu "bộ giải mã tự dựng lại từ điển"; bộ nhớ mẫu theo người dùng | chuyển mục 13 | ghi chú không có (P1) |
| mạch 6 | tên LZ78 trên mặt trang | chuyển ghi chú diễn giả | tên thuật toán không có trong mục tiêu; mặt trang nêu cách mã bằng lời |
| mạch 7 | đổi tiêu đề cột hai bảng tổng kết | bác bỏ | P4 cố định tiêu đề cột; nội dung đề xuất (lời gọi thủ tục con, tốt nhất, xấu nhất, bộ nhớ) đã vào ô |
| mạch 7 | thêm Jaccard, kiểm ngưỡng nguyên, độ thu hồi vào bảng kết quả | không áp dụng | `s07-01` ở 59/60; quy tắc 5 cấm ghi kết luận của Bài tập 01.6 trước trang ra đề |
| mạch 7 | thanh "xác minh" có độ dài trên hình Tổng kết | bác bỏ | quy tắc 5: $\lvert A\rvert$ chưa biết; hình ghi "phụ thuộc $\lvert A\rvert$" |
| cổng NT | mọi phát hiện | áp dụng | nhãn hình vẽ lại (mục 5), nhãn tự đặt bỏ, mã trang và câu quy trình bỏ khỏi tóm tắt ghi chú diễn giả, câu hỏi trong hộp, phương án thành danh sách, công thức $R$ và độ thu hồi có nhãn số hạng, listing một cột, giả thiết đầy đủ ở `s04-13`, `s04-14`, `s08-08` không còn tiêu chí chấm |


## 15b. Phản hồi vòng 2

Sửa gọn theo `phan-loai-sb-v2.md`: chỉ trang gắn với tiêu chí dưới 8, ưu tiên mạch 7 và mạch 1; trang được khen giữ nguyên; điểm đã bác bỏ ở vòng 1 không xét lại. Không thêm, không bỏ trang (66 + 9). Một hình mới (`danh-doi-ung-vien-slide.svg`, trên trang có sẵn `s05-07`).

**Đã áp dụng (tóm tắt; chi tiết ở mục "Quyết định" của từng trang, ghi "vòng 2"):**

- **Mạch 7** (`s07-00`…`s07-08`):
  - cụm khóa khớp nội dung;
  - bảng kết quả có hàng Jaccard và $R$ thay hàng chi phí trùng, bất biến viết bằng chữ, hàng xác minh trỏ sang Bài tập 01.6;
  - bảng thuật toán thụt └ cho TRỘN-ĐẾM-GIAO và ĐẠT-NGƯỠNG, ý tưởng một cụm, nghĩa của $r$;
  - gợi ý 01.6 ghi sẵn $R$, $A$;
  - lời giải 01.6 có công thức độ thu hồi, hình có số lần so và độ thu hồi, "Bài 05–06";
  - Vấn đề trung tâm: dữ kiện "mỗi tập đúng 500" thay "L = 500" (cận dưới 2,89 ngày có cơ sở), hình lặp phép tính của câu hỏi đầu bài với số đã điền, điều kiện $2L\lvert A\rvert<\binom N2$ trên mặt trang, bỏ cặp vòng "bỏ sót" trùng trang trước;
  - câu hỏi tự kiểm tra: "cận trên", "xác minh chính xác", hai lượt lời giải có kết quả đã dùng;
  - bỏ "(đề)" và nhãn "Ứng dụng:".
- **Mạch 1:** một nhãn "Nhắc lại:", mỗi mục kèm phần dùng nó; mục tiêu 4 "Chứng minh khi nào xét ít cặp vẫn đủ kết quả"; hình `s01-05` vẽ lại (D1–D6): thẻ shingle chung và "kết quả lặp", ô "đặc tả ghi gì?", phép tính [? cặp] × [lần so mỗi cặp] ÷ [10⁹ so/giây] = [mất bao lâu?], mũi tên "bớt cặp" vào thừa số cặp, "4·3/2 = 6", "N = 10⁶", ba thẻ đoán thời gian.
- **Mạch 2:** nhãn hình `s02-01`, `s02-06`, `s02-07`; `s02-02` "Byte ≥ 0", ô đổi in đậm, "Đầu ra:", "Cách khác:"; lời giải `s02-04` dùng chữ của định nghĩa; `s02-05` ✗ thay ✓, câu dẫn mới, hệ thống cho hàng $k$ hàng xóm; `s02-08` câu đối tượng.
- **Mạch 3:** `s03-01` "Tệp siêu dữ liệu", "(block)"; `s03-02` "đúng một lần"; nhãn hình `s03-03`, `s03-04`, `s03-05`; lời giải `s03-06` chọn ô "đọc ghi" trước khi đếm.
- **Mạch 5:** nhãn hình `s05-01`, `s05-03`; `s05-02` giả thiết, điều kiện dừng, nhắc lại phép kiểm nguyên; `s05-03` phép so nguyên trong bảng, nhịp lượt 3–4, dự đoán ở lớp 0; `s05-04` dòng lý do; `s05-05` chú giải "nhiều nhất / ít nhất"; `s05-06` công thức "chỉ đo phần thiếu", mục Quyết định ghi lại cho khớp mặt trang; `s05-07` câu hỏi, lời giải, hình ba thanh.
- **Mạch 6:** tiêu đề `s06-01`, `s06-04`, `s06-06` nêu bài toán; "đọc một lần", nhãn $\mu$, thẻ "trước / nay"; công thức chuỗi `s06-02`; hộp lọc `s06-03`; vế "không tự dựng lại được" và ví dụ nén ảnh `s06-04`; nhãn thứ tự đọc, luật cắt cụm, phi ví dụ `s06-05`; nhãn giả thiết và "thùng đông: chậm" `s06-07`; bằng chứng theo nhóm `s06-09`.

**Không áp dụng:**

| Báo cáo | Đề xuất | Xử lý | Lý do |
|---|---|---|---|
| mạch 1, 6, toàn bài | ứng dụng nêu một lần ở mạch 1 (thêm ba cụm ứng dụng vào `s01-04`) | đã bác bỏ ở vòng 1 (Đ1) | NT-DSFA-18 đặt ứng dụng ở bước 3 của mạch 4; ghi ở mục 14 cho tác giả |
| mạch 7, 5 | thước "hòa vốn" $5\cdot10^8$ trên hình Tổng kết; dòng thay số ở `s05-05` | đã bác bỏ ở vòng 1 | ghi chú chưa có số này (P1); mục 13, mục 14 |
| mạch 7 | đổi cột "Đầu vào" thành "Ý tưởng" | đã bác bỏ ở vòng 1 (P4) | ý tưởng một cụm đặt trong cột tên thuật toán |
| mạch 5 | hàng bộ nhớ ở `s05-05`; câu đánh đổi mở `s05-06` | đã bác bỏ ở vòng 1 | trần 40, trung vị; ở ghi chú diễn giả |
| mạch 5 | câu khẳng định mới ở `s05-01` | không áp dụng | trang có hình lên 35/30; ý "chính xác", "bớt cặp" chuyển vào nhãn hình |
| mạch 5 | chú giải vùng (1) ứng viên giả, (2) bỏ sót ở `s05-04`; bỏ "tăng ngặt" | không áp dụng | trang ở 38/40; quy tắc 7 giữ đủ giả thiết |
| mạch 5 | chú giải ký hiệu $\mathcal N_k$ ở `s05-06` | không áp dụng | trang lên quá 30, trung vị deck lên 31; nghĩa ở ghi chú diễn giả |
| mạch 5 | dòng bốn tập $24\not<6$ ở `s05-05` | chuyển ghi chú diễn giả | trần 40 |
| mạch 2 | câu "Bộ nhớ chỉ giữ bảng: ba ô" ở `s02-02` | chuyển ghi chú diễn giả | trang lên quá 30, trung vị |
| mạch 2 | hệ thống "(máy tìm kiếm)" cho hàng xếp hạng theo chủ đề | không áp dụng | `s02-05` ở trần 60; nêu ở ghi chú diễn giả |
| mạch 3 | hiện dần ở `s03-04` | không áp dụng | P7: fragment chỉ ở trang chạy tay sau listing; mục 14 |
| mạch 3 | "sắp xếp ngoài" giải thích trên mặt trang | chuyển ghi chú diễn giả | `s03-06` ở trần 40 |
| mạch 6 | "Trường hợp biên: thùng đông…" trên `s06-06` | chuyển nhãn hình `s06-07` và ghi chú diễn giả | trang lên 39, trung vị |
| mạch 6 | nhãn "giải mã tự dựng" ở `s06-05`; "lưu ≈ 1/10" ở `s06-03` | đã bác bỏ ở vòng 1 | ghi chú chưa có câu tương ứng (mục 13) |
| mạch 6 | chú "04: xếp hạng chủ đề", "07: hàng xóm gần" trên bản đồ | thay bằng phương án khác của báo cáo | bằng chứng của `s06-09` sửa theo nhóm |
| mạch 4, toàn bài | mọi đề xuất | không sửa | điểm mọi tiêu chí ≥ 8 (lượt sửa gọn) |

## 16. Nhật ký tệp

| Ngày | Bản | Thay đổi |
|---|---|---|
| 2026-12-24 | v1 | Viết mới theo bản giao việc `brief-storyboard-01.md` và NT-DSFA-18: bảy mạch giảng (64 trang) và recitation 9 trang; mục 0–15. Đo bằng bộ đếm mô phỏng: lượt đầu 36 trang vượt trần, trung vị 38; cắt chữ sang ghi chú diễn giả, bảng thay câu, bỏ ba hình làm trần xuống 30 (`s04-09`, `s04-12`, `s08-01`); kết quả: mọi trang ≤ trần, trung vị 30, hai trang `SYLL40` "Tính đúng". |
| 2026-12-24 | v2 | Sửa theo vòng rà 1 (cổng NT, tám báo cáo, quy tắc phân loại của điều phối viên): 66 trang giảng (mạch 4: 18, mạch 6: 10), recitation 9; 22 tệp hình mới, ba bộ lớp chạy tay; mạch 2 ví dụ trước định nghĩa; mạch 3 đổi chỗ mô hình chi phí và bài tập; mạch 4 tách listing, Bổ đề trộn trước mệnh đề chính; mạch 5 lưới tam giác; mạch 6 trang mẫu theo người dùng; mạch 7 đề và lời giải 01.6 trước vấn đề trung tâm, lời giải tự kiểm tra hiện dần. Bộ đếm mô phỏng: lượt đầu 31 trang vượt trần, trung vị 40; sau ba lượt cắt chữ: 0 trang vượt trần, trung vị phần giảng 30, cả deck 30. Thêm mục 15 "Phản hồi vòng 1". |
| 2026-12-24 | v3 | Sửa gọn theo vòng rà 2 (tám báo cáo `…-vong2.md`, `phan-loai-sb-v2.md`): chỉ trang gắn với tiêu chí dưới 8, ưu tiên mạch 7 và mạch 1; không thêm, không bỏ trang (66 + 9); hình `s01-05`, `tong-ket-slide.svg` vẽ lại thành phép tính thời gian; một hình mới trên `s05-07`; nhãn hình ≤ 5 âm tiết cho mạch 2, 3, 5, 6. Bộ đếm mô phỏng: 0 trang vượt trần, trung vị phần giảng 30, cả deck 30. Thêm mục 15b "Phản hồi vòng 2". |
