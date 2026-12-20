# Phân tích nguồn — Bài 12 "Chỉ mục và tìm kiếm trên dữ liệu ngoài bộ nhớ"

Vai: tác tử phân tích nguồn (chỉ đọc), 2026-12-19. Không sửa tệp nào trong repo.

## 0. Quy ước đọc báo cáo

- **DSC** = Silberschatz, Korth, Sudarshan, *Database System Concepts* 7e (2019). "tr. X" là số in trên sách; "PDF Y" là trang của tệp đầy đủ `sources/textbooks/database-system-concepts-7e.pdf`, Y = X + 29 (đã kiểm ở các mốc 635 → PDF 664, 636 → PDF 665). Tệp chương tách sẵn bắt đầu ở trang in: ch12 = 559, ch13 = 587, ch14 = 623, ch15 = 689, ch24 = 1175 (trang trong tệp chương = X − mốc + 1).
- **Ch.31** là chương trực tuyến `db-book-7e-ch31-information-retrieval.pdf`, đánh số riêng 1–28 (trang in = trang PDF của tệp đó).
- **PE** = Practice Exercises. Tệp đề `exercises/db-book-7e/chNN-practice-exercises.pdf` và lời giải `chNN-practice-solutions.pdf` có số trang in riêng (đề ch14: tr. 43–45; lời giải ch14: tr. 99–109…), ghi kèm ở mục 3. Đánh số bài trong tệp PE trùng với đánh số trong sách (đã đối chiếu ch12–ch15).
- **Đã tự tính lại**: đánh dấu [tính lại ✓]. **Chưa kiểm được**: đánh dấu [CHƯA KIỂM].
- Văn bản trích từ `pdftotext -layout`; các hình quan trọng (14.8, 14.9, 14.10; lời giải 14.3–14.4; lời giải 15.6) đã xem bằng ảnh trang.

---

## 1. Bốn chủ đề: mục sách, định nghĩa, kết quả, hình, số liệu

### 1.1. Chủ đề 1 — Mô hình chi phí I/O và phép chọn

#### Mục và trang

| Nội dung | Mục | Trang in | PDF |
|---|---|---|---|
| Thước đo hiệu năng đĩa: seek, độ trễ quay, tốc độ truyền, khối, truy cập tuần tự/ngẫu nhiên, IOPS | §12.3.2 (tiêu đề ở cuối tr. 565, nội dung tr. 566–567) | 565–567 | 594–596 |
| Số liệu SSD (độ trễ trang, ghi, xóa) | §12.4 | 567–568 | 596–597 |
| Truy cập khối: đệm, đọc trước, lập lịch thang máy, tổ chức tệp, extent | §12.6 | 577–580 | 606–609 |
| Bản ghi trong khối (không bắc qua biên khối, bản ghi `instructor` 53 byte) | §13.2, §13.2.1 | 588–592 | 617–621 |
| Tổ chức tệp: heap, tuần tự (sequential), khối tràn, sắp lại | §13.3, §13.3.1–13.3.2 | 595–599 | 624–628 |
| Bộ đệm và bộ quản lý đệm (LRU, ghim khối) | §13.5, §13.5.1 | 604–606 | 633–635 |
| Tìm nhị phân trên tệp chỉ mục có thứ tự: $\lceil\log_2 b\rceil$ lần đọc ngẫu nhiên | §14.2.2 | 628–629 | 657–658 |
| Đo chi phí truy vấn: $b\cdot t_T + S\cdot t_S$, số liệu $t_S,t_T$ | §15.2 | 692–695 | 721–724 |
| Phép chọn: A1 quét tuyến tính, A2–A6 dùng chỉ mục, bảng chi phí Hình 15.3 | §15.3.1–15.3.2 | 695–699 | 724–728 |
| Thống kê catalog: $n_r, b_r, l_r, f_r$, $b_r=\lceil n_r/f_r\rceil$ | §16.3.1 | 758 | 787 |
| Ví dụ quan hệ lớn có số khối: `student`, `takes` | §15.5 (đầu mục) | 704 | 733 |
| Ví dụ thời gian: 1 giây quét so với 10 ms dùng chỉ mục, hệ đăng ký 1000 sinh viên/giờ | §14.7 | 664–665 | 693–694 |

#### Định nghĩa và ký hiệu đúng nguyên văn sách

- **Khối** (block): "logical unit of storage allocation and retrieval", dữ liệu truyền giữa đĩa và bộ nhớ theo đơn vị khối; "page" thường dùng như "block" (tr. 566–567). Mỗi bản ghi nằm trọn trong một khối; số bản ghi mỗi khối = kích thước khối chia kích thước bản ghi, bỏ phần lẻ (tr. 588, 590).
- **Truy cập tuần tự/ngẫu nhiên** (sequential/random access pattern): tr. 567, nhắc lại tr. 578.
- **$t_T$, $t_S$** (tr. 692): "If the disk subsystem takes an average of $t_T$ seconds to transfer a block of data and has an average block-access time (disk seek time plus rotational latency) of $t_S$ seconds, then an operation that transfers $b$ blocks and performs $S$ random I/O accesses would take $b * t_T + S * t_S$ seconds." Lưu ý: $t_S$ của sách gồm cả seek **và** độ trễ quay; với SSD, $t_S$ là độ trễ từ lúc gửi yêu cầu tới byte đầu (tr. 693).
- **Chú thích 2** (tr. 693): $t_T$ = kích thước khối / tốc độ truyền; $t_S = 1/N - t_T$ với $N$ là số thao tác I/O ngẫu nhiên mỗi giây.
- **$M$** = bộ nhớ dành cho một toán tử, đo bằng khối (tr. 694).
- **$n_r, b_r, l_r, f_r$** (§16.3.1, tr. 758): $n_r$ số bộ, $b_r$ số khối chứa bộ của $r$, $l_r$ kích thước bộ (byte), $f_r$ hệ số khối (blocking factor) = số bộ của $r$ vừa một khối; "$b_r = \lceil n_r/f_r \rceil$" khi các bộ của $r$ lưu liền nhau. $b_r$ cũng được định nghĩa ngay trong Hình 15.3 (tr. 696). Q5 dùng $f_r$: định nghĩa nằm ở Chương 16, không ở Chương 15.
- **$h_i$** = chiều cao B+-Tree (tr. 695, Hình 15.3), "assume a random I/O operation is required for each node in the path from the root to a leaf" ⇒ $h_i$ đếm **số nút trên đường đi**, không đếm số cạnh.
- **Tổ chức tệp tuần tự** (sequential file, §13.3.2, tr. 597): bản ghi lưu theo thứ tự khóa tìm kiếm; khóa tìm kiếm "need not be the primary key, or even a superkey"; chèn: tìm bản ghi đứng trước, có chỗ trống trong cùng khối thì chèn, không thì đặt vào **khối tràn** (overflow block) và nối con trỏ (tr. 597–598); sắp lại tệp khi thứ tự vật lý mất dần (tr. 598).

#### Thuật toán và chi phí (Hình 15.3, tr. 696)

| Thuật toán | Chi phí (nguyên văn sách) | Ghi chú |
|---|---|---|
| A1 quét tuyến tính | $t_S + b_r\, t_T$ | một seek đầu, bỏ qua seek thêm khi tệp không liền (tr. 695) |
| A1, bằng trên khóa | trung bình $t_S + (b_r/2)\,t_T$; xấu nhất vẫn $b_r$ lần truyền | "Average case" không nêu giả thiết phân bố vị trí bản ghi |
| A2 chỉ mục phân cụm, bằng trên khóa | $(h_i+1)(t_T+t_S)$ | |
| A3 chỉ mục phân cụm, bằng trên không-khóa | $h_i(t_T+t_S) + t_S + b\,t_T$ | $b$ = số khối chứa bản ghi khớp |
| A4 chỉ mục phụ, bằng trên khóa | $(h_i+1)(t_T+t_S)$ | |
| A4 chỉ mục phụ, bằng trên không-khóa | $(h_i+n)(t_T+t_S)$ | **$n$ ở đây là số bản ghi lấy về** (trùng ký hiệu với $n$ của B+-Tree) |
| A5 phân cụm, so sánh | như A3 | $A<v$: quét từ đầu tệp, không cần chỉ mục (tr. 698) |
| A6 phụ, so sánh | như A4 không-khóa | chỉ nên dùng khi rất ít bản ghi khớp (tr. 698) |

- Tr. 695 và tr. 694: hầu hết bộ tối ưu giả định nút trong của B+-Tree nằm sẵn trong bộ đệm ("usually less than 1 percent of the nodes of a B+-tree are nonleaf nodes"), nên đặt $h_i = 1$.
- **Tìm nhị phân trên tệp có thứ tự: Hình 15.3 của ấn bản 7 KHÔNG có dòng tìm nhị phân** (ấn bản 6 có "A2 binary search"). Slide chính thức ch15.pptx, trang 10, ghi: "Note: binary search generally does not make sense since data is not stored consecutively, except when there is an index available, and binary search requires more seeks than index search". Nguồn duy nhất trong sách 7e cho chi phí tìm nhị phân là §14.2.2 (tr. 628–629), phát biểu trên **tệp chỉ mục** $b$ khối: "binary search requires as many as $\lceil\log_2(b)\rceil$ blocks to be read", mỗi lần là một I/O ngẫu nhiên; nếu có khối tràn thì chỉ tìm nhị phân được trên phần không tràn và chi phí cao hơn; quét tuần tự $b$ khối "in some cases" có thể nhanh hơn tìm nhị phân. Hệ quả cho Bài 12: công thức $\lceil\log_2 b_r\rceil(t_T+t_S)$ cho tệp dữ liệu có thứ tự phải được bài giảng tự phát biểu, dựa trên §14.2.2.
- Bitmap index scan của PostgreSQL (tr. 698–699) là thuật toán **khác** Bitmap Index (chú thích 5, tr. 698): bitmap một bit mỗi **khối**, dùng với chỉ mục phụ khi không biết trước số bản ghi khớp.

#### Số liệu thiết bị và ví dụ chi phí (trích kèm trang)

| Đại lượng | Số liệu sách | Trang |
|---|---|---|
| Seek | 2–20 ms tùy khoảng cách; trung bình 4–10 ms; trung bình ≈ 1/3 seek xấu nhất (lý tưởng), ≈ 1/2 khi tính khởi động/dừng | 566 |
| Quay | 5400–15 000 vòng/phút, 4–11,1 ms/vòng; độ trễ trung bình = nửa vòng | 566 |
| Thời gian truy cập | 5–20 ms | 566 |
| Tốc độ truyền | tối đa 50–200 MB/s; đĩa tối đa 100 MB/s có thể chỉ ~30 MB/s ở rãnh trong | 566 |
| Kích thước khối | 4–16 KB (đĩa, tr. 566–567); CSDL mặc định 4–8 KB (tr. 588) | 566–567, 588 |
| IOPS đĩa từ | 50–200 với khối 4 KB | 567 |
| SSD | đọc trang 20–100 µs so với 5–10 ms đĩa; 500 MB/s (SATA) đến 3 GB/s (NVMe); trang 4096 byte; ghi ~100 µs; xóa 2–5 ms | 567–568 |
| $t_S, t_T$ đĩa từ cao cấp 2018 | $t_S = 4$ ms, $t_T = 0{,}1$ ms, khối 4 KB, 40 MB/s | 692–693 |
| SSD SATA | $t_S \approx 90$ µs, $t_T \approx 10$ µs/khối 4 KB; ~10 000 đọc ngẫu nhiên/s; 400 MB/s tuần tự | 693 |
| SSD PCIe 3.0x4 | $t_S$ 20–60 µs, $t_T \approx 2$ µs (~2 GB/s); "around 50,000 to 15,000" đọc ngẫu nhiên/s | 693 |
| Bộ nhớ chính | $t_T < 1$ µs cho 4 KB, $t_S < 100$ ns | 693 |
| Ghi so với đọc | ghi ≈ 2 lần đọc trên đĩa từ (sách vẫn giả định bằng nhau cho đơn giản) | 693 |
| Đọc 1 khối ngẫu nhiên | ~10 ms trên đĩa từ (dùng trong §14.2.2, §14.3.2, §14.4.4) | 629, 640, 654 |

[tính lại ✓] $t_T = 4096\text{ B} / (40\cdot10^6\text{ B/s}) \approx 0{,}102$ ms; SSD SATA $1/(90+10\ \mu s) = 10\,000$ lần/s; PCIe $1/(20+2) \approx 45\,000$, $1/(60+2)\approx 16\,000$, khớp "50,000 to 15,000" (sách viết ngược thứ tự).

**Ví dụ có số trong sách dùng được cho phần mở đầu và chi phí:**

- **Tệp chỉ mục một triệu bộ** (§14.2.2, tr. 628–630): chỉ mục dày trên 1 000 000 bộ, 100 mục/khối 4 KB ⇒ 10 000 khối; 100 000 000 bộ ⇒ 1 000 000 khối = 4 GB. Tìm nhị phân trên 10 000 khối: 14 lần đọc ngẫu nhiên × 10 ms = 140 ms, "only seven index searches a second". Chỉ mục ngoài thưa trên 10 000 khối chỉ mục trong: 10 000 mục, 100 khối; nếu chỉ mục ngoài nằm trong bộ nhớ chỉ đọc 1 khối, "14 times as many index searches per second". Với 100 000 000 bộ, chỉ mục ngoài 10 000 khối = 40 MB. [tính lại ✓: $\lceil\log_2 10^4\rceil = \lceil 13{,}29\rceil = 14$; $1000/140 \approx 7{,}1$.]
- **`student` ⋈ `takes`** (tr. 704): $n_{student}=5000$, $b_{student}=100$, $n_{takes}=10\,000$, $b_{takes}=400$ (suy ra $f_{student}=50$, $f_{takes}=25$). Thuộc §15.5 (nối), tức phạm vi Bài 13; Bài 01 của học phần đã dùng các số này (lec-01 dòng 362).
- **Hệ đăng ký** (§14.7, tr. 664–665): mỗi truy vấn quét quan hệ 1 giây so với 10 ms nhờ chỉ mục; 1000 sinh viên/giờ, mỗi sinh viên 10 truy vấn ⇒ 10 000 giây truy vấn trong một giờ 3600 giây; có chỉ mục chỉ 100 giây. Đây là tình huống mở bài có nguồn, đúng loại GC-DSFA-3 cần. [tính lại ✓]
- **Bài 01 của học phần đã dùng** ví dụ MMDS (khối 64 KB, 10 ms/khối, tệp 1 TB) và trích $t_T = 0{,}1$ ms, $t_S = 4$ ms qua slide DSC (lec-01 dòng 293). Bài 12 nhắc lại, không dạy lại.

Ví dụ do phân tích viên tự tính để minh họa (sách không in; cần người viết tính lại): với $t_S=4$ ms, $t_T=0{,}1$ ms, $b_{takes}=400$: quét tuyến tính $4 + 400\cdot0{,}1 = 44$ ms; tìm nhị phân $\lceil\log_2 400\rceil = 9$ lần × 4,1 ms = 36,9 ms; với $b_{student}=100$: quét 14 ms, tìm nhị phân $7\times4{,}1=28{,}7$ ms, **chậm hơn quét**. Ví dụ này minh họa đúng nhận xét tr. 629 ("in some cases … sequential search being faster than a binary search").

#### Chứng minh hay chỉ phát biểu

- Mọi công thức Hình 15.3 là **mô hình đếm**, sách giải thích bằng cột "Reason", không chứng minh; trường hợp "average" của A1 không nêu giả thiết.
- "Average seek = 1/3 worst seek" (tr. 566): chỉ phát biểu ("we can show"), không chứng minh.
- $\lceil\log_2 b\rceil$ cho tìm nhị phân: phát biểu, không chứng minh (CLRS-style cần bổ sung, xem mục 2).

#### Hình đáng vẽ lại

- Hình 13.1/13.7 (tr. 589, 598): 12 bản ghi `instructor` theo ID — trùng dữ liệu Hình 14.1.
- Hình 13.8 (tr. 599): tệp tuần tự sau khi chèn (32222, Verdi, Music, 48000) vào khối tràn — minh họa vì sao tệp tuần tự suy giảm.
- Hình 14.5 (tr. 629): chỉ mục thưa hai mức.
- Hình 15.3 (tr. 696): bảng chi phí (trình bày dạng bảng, không phải hình).

---

### 1.2. Chủ đề 2 — Chỉ mục có thứ tự và B+-Tree

#### Mục và trang

| Nội dung | Mục | Trang in | PDF |
|---|---|---|---|
| Khái niệm chỉ mục, năm tiêu chí (kiểu truy cập, thời gian truy cập, chèn, xóa, dung lượng), khóa tìm kiếm | §14.1 | 623–624 | 652–653 |
| Chỉ mục có thứ tự; phân cụm/chính (clustering/primary) và không phân cụm/phụ (secondary); tệp tuần tự có chỉ mục (index-sequential) | §14.2 | 625 | 654 |
| Chỉ mục dày, thưa (Hình 14.2–14.4) | §14.2.1 | 626–628 | 655–657 |
| Chỉ mục nhiều mức (Hình 14.5) | §14.2.2 | 628–630 | 657–659 |
| Cập nhật chỉ mục một mức và nhiều mức | §14.2.3 | 630–632 | 659–661 |
| Chỉ mục phụ, khóa không duy nhất (Hình 14.6) | §14.2.4 | 632–633 | 661–662 |
| Khóa ghép, thứ tự từ điển | §14.2.5 | 633–634 | 662–663 |
| Cấu trúc B+-Tree (Hình 14.7–14.10) | §14.3, §14.3.1 | 634–637 | 663–666 |
| Truy vấn: `find`, `findRange` (Hình 14.11–14.12), chi phí | §14.3.2 | 637–641 | 666–670 |
| Chèn có tách nút (Hình 14.13–14.17) | §14.3.3.1 | 641–645 | 670–674 |
| Xóa (Hình 14.18–14.21) | §14.3.3.2 | 645–648 | 674–677 |
| Độ phức tạp cập nhật, độ đầy trung bình | §14.3.4 | 647–649 | 676–678 |
| Khóa không duy nhất, thuộc tính phân biệt (uniquifier) | §14.3.5 | 649–650 | 678–679 |
| Tổ chức tệp B+-Tree | §14.4.1 | 650–652 | 679–681 |
| Nạp hàng loạt (bulk loading), dựng từ dưới lên | §14.4.4 | 653–655 | 682–684 |
| B-Tree (Hình 14.23–14.24) | §14.4.5 | 655–656 | 684–685 |

#### Định nghĩa đúng sách

- **Khóa tìm kiếm** (search key): thuộc tính hay tập thuộc tính dùng để tra bản ghi; khác nghĩa "khóa" trong khóa chính (tr. 624).
- **Chỉ mục phân cụm** (clustering index, còn gọi primary index): khóa tìm kiếm định nghĩa luôn thứ tự tuần tự của tệp; **chỉ mục không phân cụm** (nonclustering) hay **chỉ mục phụ** (secondary): thứ tự khác thứ tự tệp (tr. 625). "Primary index" không nhất thiết trên khóa chính.
- **Mục chỉ mục** (index entry/record): giá trị khóa + con trỏ (định danh khối + vị trí trong khối) (tr. 626).
- **Chỉ mục dày** (dense): mỗi giá trị khóa tìm kiếm của tệp có một mục; **chỉ mục thưa** (sparse): chỉ một số giá trị có mục, chỉ dùng được khi tệp sắp theo khóa (phân cụm). Tìm trên chỉ mục thưa: lấy mục có khóa lớn nhất ≤ khóa cần tìm rồi quét tuần tự (tr. 626). Thỏa hiệp tốt: một mục mỗi khối (tr. 627–628).
- **Chỉ mục phụ phải dày** (tr. 632).
- **B+-Tree** (tr. 634–636): cây cân bằng, mọi đường gốc–lá dài bằng nhau; **$n$ cố định cho một cây = số con trỏ tối đa trong một nút**; nút có tối đa $n-1$ khóa $K_1<\dots<K_{n-1}$ và $n$ con trỏ $P_1..P_n$ (Hình 14.7). Lá: $P_i$ ($i\le n-1$) trỏ tới bản ghi có khóa $K_i$, $P_n$ nối lá kế tiếp; lá chứa từ $\lceil (n-1)/2\rceil$ đến $n-1$ giá trị. Nút trong: từ $\lceil n/2\rceil$ đến $n$ con trỏ ("fanout" = số con trỏ của nút). Gốc: ít nhất 2 con trỏ trừ khi cây chỉ có một nút. Với nút có $m$ con trỏ: $P_i$ ($2\le i\le m-1$) trỏ cây con có khóa $\ge K_{i-1}$ và $< K_i$; $P_1$: $< K_1$; $P_m$: $\ge K_{m-1}$ (tr. 636). Nút trong là chỉ mục thưa nhiều mức trên các lá (tr. 635).
- Khóa không duy nhất: thay $a_i$ bằng khóa ghép $(a_i, A_p)$ với $A_p$ là khóa chính; tra theo $a_i=v$ bằng `findRange((v,−∞),(v,∞))` (tr. 637, 640).

#### Thuật toán (giả mã có trong sách)

- `find(v)` Hình 14.11 (tr. 638); `findRange(lb, ub)` Hình 14.12 (tr. 639); `insert`, `insert_in_leaf`, `insert_in_parent` Hình 14.16–14.17 (tr. 643–644); `delete`, `delete_entry` Hình 14.21 (tr. 648).
- **Tách lá** (tr. 641–642, Hình 14.16): $n$ khóa ($n-1$ cũ + 1 mới) chép vào vùng tạm $T$; $\lceil n/2\rceil$ khóa đầu ở lại nút cũ, phần còn lại sang nút mới $L'$; khóa nhỏ nhất của $L'$ được chèn vào cha (sao chép, vẫn ở lá).
- **Tách nút trong** (tr. 642–644, Hình 14.17): $T$ chứa $n+1$ con trỏ; nút trái giữ $T.P_1..T.P_{\lceil (n+1)/2\rceil}$; $K'' = T.K_{\lceil (n+1)/2\rceil}$ **được đẩy lên** cha, không ở lại nút con nào; nút phải giữ $T.P_{\lceil (n+1)/2\rceil+1}..T.P_{n+1}$. Gốc tách ⇒ tạo gốc mới, cây sâu thêm 1.
- **Xóa** (tr. 645–648): nút thiếu (nút trong $< \lceil n/2\rceil$ con trỏ, lá $<\lceil (n-1)/2\rceil$ giá trị) thì gộp với anh em nếu vừa một nút, không thì mượn một mục; gốc còn một con thì bỏ gốc. Sau xóa, một khóa có thể còn ở nút trong mà không còn ở lá nào (Hình 14.20, "Gold", tr. 647).

#### Kết quả sách nêu (và mức chứng minh)

| Kết quả | Trang | Mức |
|---|---|---|
| Đường gốc–lá "no longer than $\lceil \log_{\lceil n/2\rceil}(N)\rceil$", $N$ = số bản ghi | 639 | chỉ phát biểu; slide ch14 tr. 24 phác: "Level below root has at least $2\lceil n/2\rceil$ values, next level at least $2\lceil n/2\rceil\lceil n/2\rceil$…", dùng $K$ = số giá trị khóa |
| $n\approx200$ với khóa 12 byte + con trỏ 8 byte, khối 4 KB; $n\approx100$ với khóa 32 byte | 639–640 | tính ước lượng |
| $n=100$, 1 000 000 khóa ⇒ $\lceil\log_{50}(1\,000\,000)\rceil = 4$ nút; gốc thường trong bộ đệm ⇒ ≤ 3 lần đọc đĩa | 640 | ví dụ số [tính lại ✓: $\log_{50}10^6 = 3{,}53$] |
| Cây nhị phân cân bằng: $\lceil\log_2 N\rceil\approx 20$ nút với $N = 10^6$; mỗi lần đọc ~10 ms đĩa từ; flash 4 KB 10–100 µs | 640 | ví dụ số [tính lại ✓: $\log_2 10^6=19{,}93$] |
| Truy vấn điểm khóa duy nhất: thêm 1 I/O ngẫu nhiên lấy bản ghi | 640 | phát biểu |
| Truy vấn khoảng: $M$ con trỏ khớp ⇒ tối đa $\lceil M/(n/2)\rceil + 1$ lá; chỉ mục phụ có thể thêm $M$ I/O ngẫu nhiên | 640 | phát biểu (xem mục 2: sai với $n$ lẻ) |
| I/O xấu nhất của chèn và xóa tỉ lệ với $\log_{\lceil n/2\rceil}(N)$ | 647 | "It can be shown", không chứng minh |
| Fanout 100: nút trong ≈ 1/100 số lá; thường 1–2 I/O mỗi lần tra; 1/100–1/50 lần chèn gây tách | 649 | ước lượng thực hành, không chứng minh |
| Chèn ngẫu nhiên ⇒ nút đầy hơn 2/3; chèn theo thứ tự ⇒ đầy 1/2 (để làm bài tập, PE 14.7) | 649 | phát biểu |
| Tổ chức tệp B+-Tree với phân phối lại qua anh em: mỗi nút ≥ $\lfloor 2n/3\rfloor$ mục; $m$ nút ⇒ $\lfloor (m-1)n/m\rfloor$ ($n$ ở đây = số **mục** tối đa) | 651–652 | phát biểu |
| Chiều cao thường "five or less, even for large relations" | 653 | phát biểu |
| Nạp hàng loạt: 100 triệu bản ghi × 10 ms ≥ 1 000 000 giây chỉ để đọc lá; đọc cả quan hệ 100 byte/bản ghi ở 50 MB/s mất 200 giây; 100 mục/lá ⇒ 1 triệu lá, ~1 ms/khối tuần tự; "well under 1000 seconds" | 653–654 | ví dụ số [tính lại ✓] |
| B-Tree: không lặp khóa ở nút trong, thêm con trỏ $B_i$ ở nút trong ⇒ fanout nhỏ hơn; lợi ích không đáng; hầu hết hệ dùng B+-Tree dù gọi là "B-tree" | 655–656 | lập luận định tính |

#### Hình và ví dụ chạy tay đáng vẽ lại (đã đối chiếu ảnh trang)

- **Hình 14.1** (tr. 625): 12 bản ghi `instructor` theo ID: 10101 Srinivasan Comp. Sci. 65000; 12121 Wu Finance 90000; 15151 Mozart Music 40000; 22222 Einstein Physics 95000; 32343 El Said History 60000; 33456 Gold Physics 87000; 45565 Katz Comp. Sci. 75000; 58583 Califieri History 62000; 76543 Singh Finance 80000; 76766 Crick Biology 72000; 83821 Brandt Comp. Sci. 92000; 98345 Kim Elec. Eng. 80000.
- **Hình 14.2/14.3** (tr. 627): chỉ mục dày (12 mục) và thưa (3 mục: 10101, 32343, 76766). Ví dụ tra "22222" trên hai chỉ mục (tr. 626).
- **Hình 14.4** (tr. 628): chỉ mục dày theo `dept_name` trên tệp sắp theo khoa. **Hình 14.6** (tr. 633): chỉ mục phụ trên `dept_name` qua thùng con trỏ.
- **Hình 14.9** (tr. 636), $n = 4$, khóa `name`: gốc [Mozart]; nút trong [Einstein | Gold] và [Srinivasan]; lá [Brandt, Califieri, Crick] → [Einstein, El Said] → [Gold, Katz, Kim] → [Mozart, Singh] → [Srinivasan, Wu]. Cây 3 mức.
- **Hình 14.10** (tr. 636), $n = 6$: gốc [El Said | Mozart]; lá [Brandt, Califieri, Crick, Einstein], [El Said, Gold, Katz, Kim], [Mozart, Singh, Srinivasan, Wu]. Cây 2 mức (thấp hơn cây $n=4$).
- **Chèn "Adams"** (Hình 14.13–14.14, tr. 641–642): lá [Brandt, Califieri, Crick] đầy ⇒ tách thành [Adams, Brandt] và [Califieri, Crick]; cha thành [Califieri | Einstein | Gold], không tách tiếp. [tính lại ✓ theo Hình 14.16: $\lceil 4/2\rceil = 2$ khóa ở lại.]
- **Chèn "Lamport"** (Hình 14.15, tr. 642–643): lá [Gold, Katz, Kim] tách thành [Gold, Katz] và [Kim, Lamport]; cha [Califieri, Einstein, Gold] đã đủ 4 con trỏ ⇒ tách nút trong: trái 3 con trỏ (khóa Califieri, Einstein), "Gold" đẩy lên gốc, phải 2 con trỏ (khóa Kim); gốc [Gold | Mozart]. [tính lại ✓: $\lceil (4+1)/2\rceil = 3$.]
- **Xóa** (Hình 14.18–14.20): xóa Srinivasan (phân phối lại nút trong, Gold lên gốc, Mozart xuống), xóa Singh và Wu (mượn Kim), xóa Gold (gộp, gốc bị bỏ, cây thấp đi 1). Phù hợp phần đọc thêm (Q2).
- **Hình 14.22** (tr. 651): tổ chức tệp B+-Tree với bản ghi (chữ cái, số). **Hình 14.23** (tr. 655): B-Tree tương đương Hình 14.9.

---

### 1.3. Chủ đề 3 — Chỉ mục băm

#### Mục và trang

| Nội dung | Mục | Trang in | PDF |
|---|---|---|---|
| Băm trong bộ nhớ và trên đĩa, thùng, chuỗi tràn (closed addressing), tràn thùng, lệch, hệ số dự phòng $d$, băm tĩnh, nhắc tên băm động | §14.5 | 658–661 | 687–690 |
| Băm tĩnh chi tiết: Hình 24.6 (băm ID), không hỗ trợ truy vấn khoảng, xóa với khóa trùng | §24.5.1 | 1190–1191 | 1219–1220 |
| Hàm băm: phân bố đều, ngẫu nhiên; Hình 24.7; hàm chuỗi $31$ | §24.5.1.1 | 1192–1194 | 1221–1223 |
| Xử lý tràn thùng, $n_B$, open addressing, linear probing | §24.5.1.2 | 1194–1195 | 1223–1224 |
| Băm động, băm mở rộng: cấu trúc, tra, chèn, xóa, ví dụ `instructor` | §24.5.2 | 1195–1202 | 1224–1231 |
| Băm tĩnh so với băm động; băm tuyến tính (chỉ nêu tên) | §24.5.2.3 | 1202–1203 | 1231–1232 |
| So sánh chỉ mục có thứ tự với băm | §24.5.3 | 1203 | 1232 |
| Bảng băm cho bộ quản lý đệm | PE 13.5 (lời giải tr. 95) | — | — |

Lưu ý tổ chức sách 7e: §14.5 chỉ có băm tĩnh và nhắc tên băm động; **toàn bộ băm mở rộng và phần so sánh có thứ tự/băm nằm ở §24.5** (Chương 24 in trong sách, không phải chương trực tuyến).

#### Định nghĩa và ký hiệu đúng sách

- $K$ = tập mọi giá trị khóa tìm kiếm, $B$ = tập địa chỉ thùng, hàm băm $h: K\to B$ (tr. 659, 1190). **Thùng** (bucket): đơn vị lưu một hay nhiều bản ghi; trên đĩa là danh sách liên kết các khối (tr. 659).
- **Chuỗi tràn** (overflow chaining) = closed addressing (closed hashing); **open addressing** không hợp CSDL vì xóa khó (tr. 659, 1194–1195). Thuật ngữ ngược với thói quen trong CLRS: "open hashing" của sách = open addressing.
- **Tràn thùng** (bucket overflow): thùng hết chỗ; xử lý bằng thùng tràn nối chuỗi (Hình 14.25, tr. 660). Nguyên nhân: thiếu thùng; lệch (skew) do khóa trùng hoặc hàm băm không đều (tr. 660, 1194).
- **Số thùng**: $n_B > n_r/f_r$ (tr. 1194, $f_r$ ở đây = số bản ghi vừa một **thùng**); chọn $(n_r/f_r)(1+d)$ với $d\approx0{,}2$, khoảng 20% chỗ trống (tr. 660, 1194).
- **Băm tĩnh** (static hashing): số thùng cố định khi tạo chỉ mục (tr. 661). Dựng lại với số thùng gấp 1,5–2 lần khi số bản ghi vượt ước tính (tr. 1191).
- **Băm mở rộng** (extendable hashing, tr. 1195–1198): hàm băm cho số $b$ bit (thường $b = 32$); dùng $i$ bit **bậc cao** đầu tiên ($0\le i\le b$) làm chỉ số vào **bảng địa chỉ thùng** (bucket address table); mỗi thùng $j$ mang số $i_j$ = độ dài tiền tố băm chung; **số mục bảng trỏ tới thùng $j$ là $2^{(i-i_j)}$** (tr. 1196).
  - Tra: lấy $i$ bit cao của $h(K_l)$, theo con trỏ (tr. 1197).
  - Chèn vào thùng $j$ đầy: nếu $i = i_j$: tăng $i$, nhân đôi bảng (mỗi mục thành hai mục cùng con trỏ), cấp thùng $z$, đặt $i_j = i_z = i$, băm lại các bản ghi của $j$; nếu $i > i_j$: không nhân đôi, cấp $z$, $i_j, i_z \leftarrow i_j + 1$, nửa đầu các mục giữ $j$, nửa sau trỏ $z$, băm lại bản ghi của $j$; rồi thử chèn lại (tr. 1197–1198). Nếu mọi bản ghi của $j$ cùng khóa thì không tách được, dùng thùng tràn (tr. 1197). Slide ch24 tr. 43 thêm: "If $i$ reaches some limit $b$, or too many splits have happened in this insertion, create an overflow bucket".
  - Xóa: bỏ bản ghi, bỏ thùng nếu rỗng; gộp thùng và thu bảng "left to you as an exercise" (tr. 1198).
  - Ưu: hiệu năng không giảm khi tệp lớn, không cần dự trữ thùng; nhược: thêm một mức gián tiếp, chi phí nhân đôi bảng định kỳ (tr. 1202–1203).

#### So sánh có thứ tự/băm (§24.5.3, tr. 1203; §14.5, tr. 659)

Băm hiệu quả cho truy vấn bằng, không hỗ trợ truy vấn khoảng (tr. 659, 1190). Lý do phần lớn CSDL không dùng chỉ mục băm cho dữ liệu đĩa: (1) cần truy vấn khoảng; (2) B+-Tree lớn dần bằng các lần tách rẻ, trái với nhân đôi bảng đắt; (3) B+-Tree có cận xấu nhất tốt cho xóa với khóa trùng (tr. 1203). Băm dùng cho chỉ mục tạm trong bộ nhớ, đặc biệt nối băm (§15.5.5) — nối sang Bài 13.

#### Kết quả và mức chứng minh

- "A well-designed function gives an average-case lookup time that is a (small) constant" (tr. 1194): phát biểu, không chứng minh, không nêu giả thiết (CLRS cho chuỗi với băm đều: kỳ vọng $\Theta(1+\alpha)$).
- Xóa trên khóa có nhiều bản trùng: xấu nhất tuyến tính theo số bản ghi (tr. 1190).
- $2^{(i-i_j)}$: phát biểu, không chứng minh.
- "Unlikely that a single insertion will require that a bucket be split more than once" (tr. 1197): phát biểu xác suất, không chứng minh.

#### Hình và ví dụ chạy tay

- **Hình 24.6** (tr. 1191): chỉ mục băm phụ trên ID, $h$ = tổng chữ số ID mod 8, 8 thùng, mỗi thùng 2 khóa. [tính lại ✓] thùng 0: 76766; 1: 45565, 76543; 2: 22222; 3: 10101; 4: rỗng; **5: 15151, 33456 + tràn 58583, 98345 (bốn khóa)**; 6: 83821; 7: 12121, 32343. Văn bản sách nói "One of the buckets has three keys mapped to it" — sai, thùng 5 có bốn khóa (xem mục 2).
- **Hình 24.7** (tr. 1193): tổ chức tệp băm theo `dept_name`, $h$ = tổng thứ tự chữ cái mod 8, 8 thùng. [tính lại ✓, bỏ dấu cách và dấu chấm] Music 65 → 1; History 114 → 2; Physics 99 → 3; Elec. Eng. 51 → 3; Finance 52 → 4; Biology 85 → 5; Comp. Sci. 78 → 6. Thùng 0 và 7 rỗng; thùng 3 có ba bản ghi (Einstein, Gold, Kim).
- **Hình 24.9** (tr. 1198): giá trị băm 32 bit của bảy khoa. Bốn bit cao: Biology 0010, Comp. Sci. 1111, Elec. Eng. 0100, Finance 1010, History 1100, Music 0011, Physics 1001.
- **Ví dụ chèn băm mở rộng** (Hình 24.10–24.16, tr. 1198–1202): thùng chứa 2 bản ghi; chèn 12 bản ghi theo thứ tự ID của Hình 14.1. [tính lại ✓ bằng mô phỏng theo thuật toán tr. 1197–1198]
  - Srinivasan, Wu vào một thùng ($i=0$). Mozart: tràn, $i = i_0$ ⇒ $i=1$: thùng 0 [Mozart], thùng 1 [Srinivasan, Wu] (Hình 24.11).
  - Einstein (1001): thùng "1" đầy, $i = i_1$ ⇒ $i = 2$: 0x [Mozart] ($i_j=1$), 10 [Wu, Einstein], 11 [Srinivasan] (Hình 24.12).
  - El Said vào 11. Gold (1001): thùng 10 đầy, $i = i_j = 2$ ⇒ $i=3$: 100 [Einstein, Gold], 101 [Wu] (Hình 24.13).
  - Katz (1111): thùng 11 ($i_j = 2 < i = 3$) tách không nhân đôi: 110 [El Said], 111 [Srinivasan, Katz] (Hình 24.14).
  - Califieri, Singh, Crick không tràn. Brandt (1111): ba bản ghi cùng giá trị băm ⇒ thùng tràn (Hình 24.15, "after 11 insertions").
  - Kim (0100): thùng 0xx ($i_j=1 < 3$) tách: 00x [Mozart, Crick], 01x [Kim], cả hai $i_j = 2$ (Hình 24.16).
  - Lưu ý: nếu áp thuật toán tr. 1197 nguyên văn (chỉ tách khi đầy), việc chèn Brandt sẽ tăng $i$ mãi cho tới $b = 32$; hình 24.15 chỉ đúng khi thêm luật "mọi bản ghi và bản ghi mới cùng giá trị băm ⇒ dùng thùng tràn ngay". Bài giảng phải phát biểu luật này (xem mục 2).

#### Số liệu

- $b=32$, $2^{32}$ "over 4 billion" thùng là vô lý (tr. 1196). Thùng chứa 2 bản ghi trong ví dụ là "unrealistic" (tr. 1199).
- Hệ số dự phòng $d \approx 0{,}2$ (tr. 660, 1194).

---

### 1.4. Chủ đề 4 — Bitmap Index và chỉ mục đảo

#### Mục và trang

| Nội dung | Mục | Trang in | PDF |
|---|---|---|---|
| Truy vấn nhiều điều kiện bằng nhiều chỉ mục một khóa: ba chiến lược, giao tập con trỏ | §14.6.1 | 661–662 | 690–691 |
| Chỉ mục trên khóa ghép, chỉ mục phủ | §14.6.2–14.6.3 | 662–663 | 691–692 |
| Bitmap Index tóm lược (Hình 14.28) | §14.9 | 670–672 | 699–701 |
| Bitmap Index chi tiết: cấu trúc, đếm, dung lượng, bitmap tồn tại, AND/OR/NOT, đếm bit, bitmap trong lá B+-Tree | §24.3 | 1182–1186 | 1211–1215 |
| Chọn phức hợp: hội, tuyển, phủ định; A7–A10 (giao/hợp tập định danh) | §15.3.3 | 699–700 | 728–729 |
| Truy vấn từ khóa | §8.3.1 | 383 | 412 |
| TF-IDF (ngoài phạm vi theo Q4) | §8.3.2 | 383–385 | 412–414 |
| Phép tập hợp bằng trộn hai quan hệ đã sắp: $b_r+b_s$ lần truyền | §15.6.3 | 720 | 749 |
| **Note 15.1 "Answering Keyword Queries"**: chỉ mục đảo, danh sách sắp, giao bằng trộn quét đồng thời, sửa để lấy "ít nhất $k$ trong $n$" | Note 15.1 | 721 | 750 |
| Chỉ mục đảo đầy đủ: danh sách $S_i$, vị trí, AND/OR/NOT bằng giao/hợp/hiệu, lưu liên tiếp trên đĩa, B+-Tree từ khóa → danh sách | Ch.31 §31.5 | 13–14 (Ch.31) | — |
| Bài 10.13: dựng chỉ mục đảo bằng MapReduce (ví dụ ba tài liệu) | Exercises 10.13 | 515 | 544 |
| Bloom filter (nhắc lại Bài 8) | §24.1 | 1175–1176 | 1204–1205 |

#### Định nghĩa và kết quả đúng sách

- **Ba chiến lược cho** `dept_name = 'Finance' and salary = 80000` (tr. 661–662): (1) dùng chỉ mục `dept_name` rồi lọc lương; (2) ngược lại; (3) lấy hai tập con trỏ rồi giao. Chiến lược 3 kém khi cả hai điều kiện khớp nhiều bản ghi nhưng giao ít — động cơ cho Bitmap Index.
- **Bitmap Index** (tr. 670, 1182): bản ghi đánh số liên tiếp từ 0, lấy được bản ghi số $n$ dễ dàng (bản ghi cố định cỡ, khối liền nhau); thuộc tính ít giá trị ("e.g., 2 to 20", tr. 670); bitmap index trên $A$ của $r$ gồm một bitmap cho mỗi giá trị $v_j$, mỗi bitmap có số bit bằng số bản ghi; bit $i$ = 1 khi bản ghi $i$ có $A = v_j$.
- Bitmap không giúp truy vấn một điều kiện khớp nhiều bản ghi ("every disk block … would have to be read anyway", tr. 671); hữu ích khi chọn trên **nhiều** khóa.
- **AND** = giao; **OR** = hợp; **NOT** = bù rồi AND với **bitmap tồn tại** (existence bitmap, bit $i$ = 0 nếu bản ghi $i$ không tồn tại) và AND với bù của bitmap giá trị null (tr. 1184–1185).
- **Đếm**: số bản ghi thỏa = số bit 1 của bitmap giao, không cần đọc quan hệ (tr. 1184). Đếm nhanh bằng bảng 256 mục (số bit 1 của mỗi byte); số phép cộng = 1/8 số bộ; bảng $2^{16}=65\,536$ mục theo cặp byte nhanh hơn (tr. 1185).
- **Dung lượng**: một bitmap thường < 1% quan hệ; bản ghi 100 byte ⇒ một bitmap = 1/8 của 1%; 8 giá trị ⇒ 8 bitmap = 1% (tr. 1184). [tính lại ✓: $1/800 = 0{,}125\%$.]
- **Tốc độ**: 1 triệu bản ghi ⇒ bitmap 1 triệu bit "or equivalently 128 kilobytes"; giao bằng 31 250 lệnh AND từ 32 bit (tr. 1184). [tính lại: $10^6/32 = 31\,250$ ✓; $10^6$ bit $=125\,000$ byte ≈ 122 KiB, không phải 128 KB — xem mục 2.]
- **Bitmap trong lá B+-Tree** (tr. 1185–1186): giá trị xuất hiện ở 1/16 bản ghi, mã bản ghi 64 bit: danh sách tốn $64N/16 = 4N$ bit, bitmap $N$ bit; ngưỡng 1/64. [tính lại ✓]
- Ước lượng "khoảng 1 trong 10 bản ghi" thỏa `gender` (2 giá trị) và `income_level` (5 giá trị) (tr. 672, 1183): ngầm giả định đều và độc lập, không nêu.
- **Chỉ mục đảo** (Note 15.1 tr. 721; §31.5): ánh xạ từ khóa $K_i$ → danh sách $S_i$ định danh tài liệu chứa $K_i$; "The list is kept sorted" (Note 15.1; §31.5 không nói "sorted" trong định nghĩa nhưng nói trộn được khi sắp). Ví dụ: d1, d9, d21 chứa "Silberschatz" ⇒ "d1; d9; d21"; có vị trí: "d1/21; d9/1,19; d21/4,29,46" (§31.5, tr. 13–14 Ch.31; **văn bản §31.5 ghi vị trí "in d2 … in d3" nhưng danh sách ghi d9, d21** — lỗi in, xem mục 2). AND = giao $S_1\cap\dots\cap S_n$, OR = hợp, NOT = hiệu $S - S_i$ (§31.5). Lưu danh sách trên các trang đĩa liên tiếp để đọc bằng một lần seek; dùng B+-Tree ánh xạ từ khóa → danh sách (§31.5; Note 15.1). Giao bằng "merging the lists using concurrent scans"; "the merge step can be easily modified to output documents that contain at least $k$ of the $n$ keywords" (Note 15.1). Không có giả mã, không có chi phí.
- **Chọn phức hợp** (§15.3.3, tr. 699–700): A9 giao tập định danh: chi phí = tổng chi phí quét từng chỉ mục + lấy bản ghi trong giao; sắp danh sách con trỏ để đọc mỗi khối một lần và theo thứ tự đĩa. A10 hợp tập định danh: nếu một điều kiện không có đường truy cập thì quét tuyến tính là tốt nhất.
- **Trộn hai danh sách đã sắp** (§15.6.3, tr. 720): giao/hợp/hiệu một lượt quét, $b_r + b_s$ lần truyền khối, xấu nhất $b_r + b_s$ seek nếu một khối đệm mỗi quan hệ — dùng làm mô hình I/O của trộn danh sách đảo.

#### Hình và ví dụ chạy tay

- **Hình 14.28 = Hình 24.3** (tr. 671, 1183): quan hệ `instructor_info` 5 bản ghi: 0 (76766, m, L1), 1 (22222, f, L2), 2 (12121, f, L1), 3 (15151, m, L4), 4 (58583, f, L3). Bitmap: m 10010; f 01101; L1 10100; L2 01000; L3 00001; L4 00010; L5 00000. Mức thu nhập L1: 0–9 999; L2: 10 000–19 999; L3: 20 000–39 999; L4: 40 000–74 999; L5: 75 000–∞. Truy vấn `gender='f' and income_level='L2'`: 01101 AND 01000 = 01000. [tính lại ✓] Ví dụ NOT tự suy (không in): not(L1) = bù(10100) AND tồn tại(11111) = 01011.
- **PE 14.13** (lời giải chính thức tr. 108–109): bitmap lương bốn dải trên `instructor` 12 bản ghi: $S_1$ 001000000000, $S_2$ 000000000000, $S_3$ 100010010000, $S_4$ 010101101111; Finance 010000001000; $S_4$ AND Finance = 010000001000 ⇒ ứng viên Wu, Singh, lọc lương ≥ 80 000 ⇒ cả hai. [tính lại ✓]
- **Chỉ mục đảo có nguồn**: Bài 10.13 (tr. 515): tài liệu 1 "data clean", 2 "data base", 3 "clean base" ⇒ data: 1, 2; clean: 1, 3; base: 2, 3. Đủ nhỏ cho AND (data ∧ clean = {1}) và "ít nhất 2 trong 3" (= {1, 2, 3}). Danh sách "Silberschatz: d1; d9; d21" (Note 15.1, §31.5). Sách **không có ví dụ trộn nhiều danh sách chạy tay**; bài giảng phải tự dựng.

#### Bloom filter (Bài 8, chỉ nhắc)

§24.1 (tr. 1175–1176): bitmap $10n$ bit cho tập $n$ giá trị, $k=7$ hàm ⇒ tỉ lệ dương giả khoảng 1%. Ký hiệu khác Bài 8 (Bài 8: $n$ = số bit, $m$ = số khóa; DSC: $n$ = số giá trị). Nếu nhắc, dùng ký hiệu Bài 8.

---

## 2. Khoảng trống phải tự lấp và chỗ sách nói lỏng

### 2.1. Khoảng trống cần lập luận kiểu CLRS

| Kết quả cần trong bài | Sách có gì | Cần bổ sung |
|---|---|---|
| Chi phí tìm nhị phân trên tệp có thứ tự $b_r$ khối: $\lceil\log_2 b_r\rceil$ lần đọc, mỗi lần $t_S+t_T$ | Chỉ §14.2.2 cho tệp chỉ mục, không chứng minh; 7e bỏ khỏi Hình 15.3 | Đếm số lần chia đôi khoảng khối (bất biến: khối chứa khóa, nếu có, nằm trong khoảng hiện tại; khoảng giảm ít nhất một nửa); thêm lần đọc các khối kế tiếp khi khóa không duy nhất. So sánh với $t_S + b_r t_T$ để chỉ ra điểm giao (tìm nhị phân không luôn thắng) |
| Tính đúng của `find` | Mô tả bằng lời (tr. 637) | Bất biến: "nếu $v$ có trong cây thì $v$ nằm trong cây con gốc $C$", dựa trên tính chất khoảng của $P_i$ (tr. 636); kết thúc vì mỗi vòng xuống một mức, số mức hữu hạn và bằng nhau |
| Tính đúng của `findRange` | Mô tả (tr. 638) | Bất biến trên lá: mọi khóa < vị trí hiện tại đã xét; lá nối theo thứ tự tăng (tr. 635) |
| Tính đúng của chèn có tách | Giả mã, không chứng minh | (a) thứ tự khóa và tính chất khoảng được giữ; (b) độ đầy: tách lá cho $\lceil n/2\rceil$ và $\lfloor n/2\rfloor$ khóa, và $\lfloor n/2\rfloor = \lceil (n-1)/2\rceil$; tách nút trong cho $\lceil (n+1)/2\rceil$ và $\lfloor (n+1)/2\rfloor = \lceil n/2\rceil$ con trỏ — hai đẳng thức này làm phép tách luôn hợp lệ, sách không nêu; (c) cân bằng: mọi lá tăng độ sâu cùng lúc chỉ khi gốc tách |
| Cận chiều cao | Phát biểu $\lceil\log_{\lceil n/2\rceil}N\rceil$ (tr. 639), slide phác số khóa tối thiểu mỗi mức | Chứng minh theo kiểu CLRS Định lý 18.1: cây có $h$ mức ($h\ge2$) có ít nhất $2\lceil n/2\rceil^{h-2}$ lá, mỗi lá ít nhất $\lceil (n-1)/2\rceil$ khóa, nên $N \ge 2\lceil n/2\rceil^{h-2}\lceil (n-1)/2\rceil$. Với $n$ chẵn suy ra $h \le 1+\log_{\lceil n/2\rceil}(N/2) \le \lceil\log_{\lceil n/2\rceil}N\rceil$. Kiểm số: $n=100$, $N=10^6$: $h \le 2+\log_{50}(10^4) = 4{,}35$ ⇒ $h\le 4$ [tính lại ✓] |
| Chi phí chèn/xóa xấu nhất | "proportional to $\log_{\lceil n/2\rceil}N$" (tr. 647), "it can be shown" | Đếm: đọc $h$ nút trên đường; mỗi mức tách ghi 2 nút, tạo gốc mới ghi thêm 1 ⇒ ghi ≤ $2h+1$ khối; tổng $O(h)$ |
| Bất biến băm mở rộng | Chỉ nêu "$2^{(i-i_j)}$ entries" (tr. 1196) | (I1) $i_j \le i$; (I2) các mục bảng trỏ tới thùng $j$ là đúng $2^{i-i_j}$ mục liên tiếp có cùng $i_j$ bit đầu; (I3) mọi bản ghi trong thùng $j$ có $i_j$ bit đầu của giá trị băm bằng tiền tố của $j$. Chứng minh tra cứu đúng và hai trường hợp tách giữ (I1)–(I3) |
| Luật dùng thùng tràn trong băm mở rộng | Văn bản tr. 1197 nói "if all the records in bucket $j$ have the same search-key value"; Hình 24.15 dựa vào "same hash value" (tr. 1202) | Phát biểu một luật dừng rõ: nếu $f$ bản ghi của thùng cộng bản ghi mới có cùng giá trị băm $b$ bit (hoặc $i$ đã bằng $b$) thì dùng thùng tràn; nếu không, vòng tách có thể không dừng |
| Chi phí tra băm tĩnh trên đĩa | Chỉ "average-case … constant" (tr. 1194) | Mô hình: 1 lần đọc thùng chính + độ dài chuỗi tràn; kỳ vọng theo hệ số tải (CLRS Định lý 11.1–11.2 cho chuỗi, giả thiết băm đều); trường hợp xấu tuyến tính |
| Trộn $n$ danh sách đảo, "ít nhất $k$ trong $n$" | Note 15.1: "easily modified"; lời giải chính thức 15.13: trộn tuần tự từng danh sách vào danh sách đếm, thời gian ≤ $n\cdot\sum|S_i|$ | Thuật toán đống tối thiểu (CLRS: bài tập trộn $k$ danh sách đã sắp bằng đống, 3e Bài tập 6.5-9 [CHƯA KIỂM số hiệu ở 4e]) cho $O(T\log n)$ với $T=\sum_i |S_i|$; bất biến và tính đúng; I/O: mỗi khối của mỗi danh sách đọc một lần, $\sum_i b_{S_i}$ lần truyền, $n$ seek nếu mỗi danh sách liên tiếp (dựa §31.5 và §15.6.3) |
| Bitmap AND/OR/NOT/đếm | Định nghĩa, ví dụ, số lệnh (tr. 1184–1185) | Tính đúng từng bit là hiển nhiên; cần phát biểu chi phí $\lceil N/w\rceil$ phép toán từ máy, số khối đọc $\lceil N/(8\cdot\text{kích thước khối})\rceil$ mỗi bitmap; điều kiện bitmap thắng quét (số bản ghi khớp nhỏ) |

### 2.2. Chỗ sách nói lỏng hoặc không nhất quán

1. **"$n$" bị dùng cho nhiều đại lượng.** B+-Tree: số con trỏ tối đa (tr. 634, 647). Trong giả mã `findRange` (Hình 14.12, tr. 639): "Let $n$ = number of keys in $C$" và dùng $C.P_{n+1}$ — đè lên $n$ của cây. Hình 15.3 (tr. 696): $n$ = số bản ghi lấy về. §14.4.1 (tr. 652): $n$ = số **mục** tối đa của nút. PE 14.9: $n$ = kích thước extent. §24.1: $n$ = số giá trị của tập. Bài giảng phải tách ký hiệu (ví dụ giữ $n$ cho số con trỏ tối đa và đổi tên các đại lượng kia).
2. **$N$ và $K$.** Sách văn bản dùng $N$ = số bản ghi (tr. 639, 640, 647); slide ch14 (tr. 24, 27, 39) và prompt Bài 12 dùng $K$ = số giá trị khóa. Với khóa duy nhất hai đại lượng bằng nhau; với khóa trùng xử lý bằng khóa ghép, $N$ = số mục lá.
3. **Cận chiều cao $\lceil\log_{\lceil n/2\rceil}N\rceil$** (tr. 639): không định nghĩa "chiều cao" là số nút hay số cạnh trên đường (Hình 15.3 ngầm hiểu số nút). Cận **sai với $n = 3$**: lá được phép có $\lceil 2/2\rceil = 1$ khóa, cây 3 mức (gốc 2 con, mỗi nút trong 2 con, 4 lá 1 khóa) có $N = 4$ nhưng $\lceil\log_2 4\rceil = 2 < 3$. Tổng quát với $n$ lẻ, $N_{\min}(h) = 2\lceil n/2\rceil^{h-2}(\lceil n/2\rceil - 1)$, cận đúng khi $\lceil n/2\rceil > 2$, tức sai duy nhất ở $n=3$; với $n$ chẵn luôn đúng khi $N\ge2$. Cây một nút ($N = 1$) cho $\log = 0$ trong khi đường đi có 1 nút. Bài giảng nên phát biểu kèm điều kiện ($n\ge4$, $N\ge2$) hoặc dùng cận chặt ở mục 2.1. [tính lại ✓]
4. **Số lá trong truy vấn khoảng** "$\lceil M/(n/2)\rceil + 1$" (tr. 640): lý do sách đưa ra là "each leaf node has at least $n/2$ pointers", nhưng lá chỉ bắt buộc $\lceil (n-1)/2\rceil$ giá trị, nhỏ hơn $n/2$ khi $n$ lẻ. Phản ví dụ $n=5$ (lá tối thiểu 2), $M=10$: lá đầu 1 khớp, bốn lá 2 khớp, lá cuối 1 khớp ⇒ 6 lá, công thức cho 5. Dùng $\lceil (n-1)/2\rceil$ thay $n/2$; ngoài ra có thể phải đọc thêm một lá để thấy khóa $>ub$. [tính lại ✓]
5. **Lời giải chính thức PE 14.3** viết "A node (other than the root) was never allowed to have fewer than $\lceil n/2\rceil$ values/pointers" — lỏng với lá (sách tr. 635: $\lceil (n-1)/2\rceil$ giá trị). Các cây đáp án vẫn đúng (xem mục 3).
6. **Worst case và trung bình trộn lẫn.** Tr. 639–640 cho cận xấu nhất; tr. 649 nói thực tế 1–2 I/O, tách 1/100–1/50; Hình 15.3 A1 "average case" không nêu giả thiết; tr. 694–695 đặt $h_i = 1$ khi nút trong ở bộ đệm. Bài giảng phải ghi rõ mỗi con số là cận xấu nhất, kỳ vọng hay giả định bộ đệm (GC-DSFA-10).
7. **Dữ liệu `instructor` không nhất quán giữa các hình.** Hình 14.1 (tr. 625): El Said 60000, Califieri 62000. Hình 14.8 và 14.9 (tr. 635–636, đã xem ảnh) và Hình 24.7 (tr. 1193): El Said **80000**, Califieri **60000**. Hình 14.4 (tr. 628) và Hình 24.6 (tr. 1191) in ID của Gold là **33465** thay vì 33456. Ví dụ dùng Hình 14.1 phải lấy số của Hình 14.1 (PE 14.13 cũng dùng số Hình 14.1).
8. **Hình 24.6, văn bản sai số khóa**: "One of the buckets has three keys mapped to it" (tr. 1190), trong khi thùng 5 nhận bốn khóa (15151, 33456, 58583, 98345; tổng chữ số 13, 21, 29, 29 đều ≡ 5 mod 8). [tính lại ✓]
9. **128 KB** cho bitmap 1 triệu bit (tr. 1184): $10^6/8 = 125\,000$ byte; 128 KB chỉ đúng nếu "1 million" = $2^{20}$. Số lệnh 31 250 lại dùng $10^6$.
10. **Băm mở rộng**: thuật toán chèn văn bản không có luật dừng khi mọi bản ghi cùng giá trị băm (mục 2.1); xóa, gộp và thu bảng để làm bài tập (tr. 1198); "$i$ bits … where $0\le i\le b$" nhưng không nói gì khi $i = b$ mà vẫn tràn (slide ch24 tr. 43 bổ sung).
11. **"Closed/open hashing"** của sách ngược cách gọi phổ biến (tr. 659, 1194): open hashing của sách = open addressing. Tránh dùng "băm đóng/mở" trong bài.
12. **§31.5 lỗi in vị trí**: văn bản nêu vị trí trong "d1, d2, d3" nhưng danh sách in "d1/21; d9/1,19; d21/4,29,46" (Ch.31 tr. 13–14).
13. **Lời giải chính thức PE 15.13** (tr. 118–119): "A reference count of $i$ … means that at least $i$ of the keywords … occur" — với danh sách không lặp, là **đúng** $i$; cận thời gian "$n$ times the sum total" là cận cho cách trộn tuần tự, không tối ưu.
14. **Lời giải chính thức PE 15.6(c)** (tr. 114, đã xem ảnh): viết $\sigma_{\text{branch\_city} \ge \text{Brooklyn} \wedge \text{assets} < 5000}$ và "apply the additional criteria of assets < 5000"; theo De Morgan $\neg(A \vee B) = \neg A \wedge \neg B$ phải là **assets ≥ 5000**.
15. **Lời giải chính thức PE 14.4(a)** (tr. 101, đã xem ảnh): hình "Insert 9" không có khóa 9 trong lá nào và tách nút trong thành [5 | 9 | 11]; "Insert 10" có lá [10] chỉ một khóa (dưới tối thiểu 2) và vẫn mất khóa 9; "Insert 8" giống hệt hình trước, không có khóa 8. Theo thuật toán sách: chèn 9 ⇒ lá [5, 7, 9] (không tách); chèn 10 ⇒ tách [5, 7] và [9, 10], nút trong thành [5 | 9 | 11]; chèn 8 ⇒ lá [5, 7, 8]. Hình "Delete 23" sau đó đúng (gốc [11]; trái [5 | 9]: [2, 3], [5, 7, 8], [9, 10]; phải [19]: [11, 17], [19, 29, 31]). "Delete 19" đổi khóa nút trong thành 29; thuật toán sách (Hình 14.21) không bắt buộc đổi khóa nút trong khi xóa ở lá (Hình 14.20 giữ "Gold") nên cả [19] và [29] đều hợp lệ. [tính lại ✓]
16. **Lời giải chính thức PE 14.4(b)**, bước "Insert 8" (tr. 102): lá phải nhất in "9 | 23 | 29 | 31", đúng ra 19 | 23 | 29 | 31 (lỗi in; ghi chú cũ lec-13 đã phát hiện).
17. **Lời giải chính thức PE 14.6 và 14.14** chỉ ghi "FILL IN" (tr. 103–104, 109): không có lời giải.
18. **Ước lượng "1 in 10"** (tr. 672, 1183) cần giả thiết đều và độc lập; không nêu.

---

## 3. Bài tập liên quan (Practice Exercises và bài khác)

Mức: **NB** = nhận biết; **TT/CM** = tính toán–chứng minh; **VD** = vận dụng. "60 phút" = vừa một buổi recitation 60 phút cùng 2–3 bài khác (ước lượng của phân tích viên).

### 3.1. Các ứng viên được yêu cầu kiểm

| Bài | Đề (tr. sách; tr. tệp PE) | Nhiệm vụ | Chủ đề | Lời giải chính thức | Mức | 60 phút |
|---|---|---|---|---|---|---|
| 13.5 | sách tr. 620; PE tr. 42 | Chọn cấu trúc trong bộ nhớ để biết nhanh một khối có trong bộ đệm và ở đâu | 3 (băm), nối 1 (bộ đệm) | Có, tr. 95: bảng băm, tìm tuyến tính trong thùng (2 câu) | NB | Có, 5 phút; quá mỏng để đứng một mình |
| 14.3 | sách tr. 679–680; PE tr. 43 | Dựng B+-Tree cho (2, 3, 5, 7, 11, 17, 19, 23, 29, 31), chèn tăng dần, $n$ = 4, 6, 8 | 2 | Có, tr. 99–100 (hình). [tính lại ✓ cả ba: (a) gốc [19]; trong [5 | 11], [29]; lá [2,3] [5,7] [11,17] [19,23] [29,31]; (b) gốc [7 | 19]; lá [2,3,5] [7,11,17] [19,23,29,31]; (c) gốc [11]; lá [2,3,5,7] [11,17,19,23,29,31]] | TT | Có (một trường hợp $n$ cho recitation, ví dụ (a) $n=4$ để có tách nút trong) |
| 14.4 | sách tr. 680; PE tr. 43 | Trên mỗi cây 14.3: chèn 9, 10, 8; xóa 23, 19 | 2 (xóa thuộc đọc thêm theo Q2) | Có, tr. 100–103, **nhưng lỗi**: (a) ba hình chèn sai (mục 2.2 số 15); (b) lỗi in 9→19 (số 16); (c) đúng. [tính lại ✓ (b): chèn 8 tách [7,8,9] [10,11,17], gốc [7 | 10 | 19]; xóa 19 gộp [10,11,17,29,31], gốc [7 | 10]] | TT | Có nếu chỉ một cây; nếu Q2 đưa xóa vào đọc thêm thì chỉ giữ a–c |
| 14.6 | sách tr. 680; PE tr. 44 | Giả mã `findRangeIterator()` và lớp iterator với `next()` | 2 | **Không** ("FILL IN", tr. 103–104) | VD | Được nhưng phải tự viết lời giải; hợp bài về nhà hơn |
| 14.8 | sách tr. 680; PE tr. 44 | (a) công thức chi phí dựng B+-Tree phụ chèn từng bản ghi, $f$ mục/khối, mức trên lá trong bộ nhớ; (b) 10 triệu bản ghi, 10 ms/truy cập ngẫu nhiên; (c) giả mã dựng từ dưới lên | 2 (nạp hàng loạt, đọc thêm), 1 (mô hình I/O) | Có, tr. 104–105: $2n_r$ truy cập ngẫu nhiên + $n_r + 2(n_r/f)$ trang ghi; (b) $10^7\times20$ ms ≈ 56 giờ; (c) giả mã. [tính lại ✓: $2\times10^5$ s = 55,6 giờ] | TT + VD | (a)(b) có; (c) dài |
| 14.13 | sách tr. 681; PE tr. 45 | Bitmap lương 4 dải trên Hình 14.1; trả lời "Finance và lương ≥ 80 000" kèm bitmap trung gian | 4 | Có, tr. 108–109 [tính lại ✓] | TT | Có, rất hợp |
| 15.13 | sách tr. 738; PE tr. 49 | Thuật toán tìm tài liệu chứa ít nhất $k$ trong $n$ từ khóa từ các danh sách định danh đã sắp | 4 | Có, tr. 118–119: danh sách đếm, trộn từng danh sách; thời gian ≤ $n\cdot\sum|S_i|$ | TT + VD | Có; lời giải tốt hơn (đống) cần tự viết |

### 3.2. Ch.31

| Bài | Đề (Ch.31 tr.) | Nhiệm vụ | Chủ đề | Lời giải chính thức | Mức | 60 phút |
|---|---|---|---|---|---|---|
| 31.2 | tr. 25 | **Trùng nguyên văn PE 15.13** | 4 | Không có trong repo cho Ch.31, nhưng lời giải 15.13 dùng được | TT | — dùng 15.13 thay |
| 31.5 | tr. 25 | Danh sách đảo chia khối, mỗi khối ghi điểm phổ biến và TF-IDF lớn nhất của các khối còn lại; đề xuất dừng sớm khi chỉ cần top $K$ | 4, nhưng **dựa trên xếp hạng** (PageRank, TF-IDF) | Không có [CHƯA KIỂM có trên db-book.com không] | VD | Không khuyến nghị: vượt Q4 (không TF-IDF) |
| 31.7 | tr. 26 (Exercises) | Tạo bốn tài liệu có PageRank, dựng danh sách đảo sắp theo PageRank | 4 + xếp hạng | Không | VD | Không |
| 31.1, 31.6 | tr. 25–26 | Tính TF-IDF | ngoài phạm vi | — | — | Không |

### 3.3. Bài khác tìm thấy (đề nghị cân nhắc)

| Bài | Đề (tr. sách; PE) | Nhiệm vụ | Chủ đề | Lời giải chính thức | Mức | 60 phút |
|---|---|---|---|---|---|---|
| 12.7 | tr. 583; PE tr. 40 | Vì sao không lưu cả tệp lớn trên khối liên tiếp; hệ điều hành làm gì (extent) | 1 | Có, tr. 90 | NB | Có (ngắn) |
| 12.3(b) | tr. 582; PE tr. 39 | Kích thước bảng dịch flash 64 GB, trang 4096 byte, địa chỉ 32 bit | 1 (bên lề) | Có, tr. 88 [CHƯA KIỂM số trong lời giải; tự tính: $2^{36}/2^{12} = 2^{24}$ trang × 4 byte = 64 MB] | TT | Có nhưng lệch trọng tâm |
| 14.1 | tr. 679; PE tr. 43 | Vì sao không tạo chỉ mục trên mọi thuộc tính và tổ hợp | 2 | Có, tr. 99 | NB | Có |
| 14.2 | tr. 679; PE tr. 43 | Có thể có hai chỉ mục phân cụm trên hai khóa khác nhau không | 2 | Có, tr. 99 | NB | Có |
| 14.5 | tr. 680; PE tr. 44 | Chiều cao kỳ vọng với phân phối lại qua $m-1$ anh em | 2 | Có, tr. 103: $\log_{\lfloor (m-1)n/m\rfloor}(K)$ | TT | Có, nếu dạy §14.4.1 |
| 14.7 | tr. 680; PE tr. 44 | Độ đầy lá khi chèn theo thứ tự tăng | 2 | Có, tr. 104: khoảng 50% trừ lá cuối | CM | Có, rất hợp (nối thẳng tách lá $\lceil n/2\rceil$) |
| 14.9 | tr. 680–681; PE tr. 44 | Lá B+-Tree mất tính liên tiếp; cấp extent $n$ khối; độ đầy xấu nhất, số seek | 2 + 1 | Có, tr. 106–107 | VD | Dài |
| 14.10 | tr. 681; PE tr. 45 | Dùng lược đồ và truy vấn thường gặp để chọn chỉ mục | 2, 4 | Có, tr. 107 | VD | Có (tổng kết) |
| 15.6 | tr. 737; PE tr. 48 | Chọn với phủ định khi chỉ có B+-Tree trên `branch_city` | 1 + 2 | Có, tr. 114, **câu (c) sai** (mục 2.2 số 14) | VD | Có |
| 24.6 | tr. 1205 | Băm mở rộng cho (2, 3, 5, 7, 11, 17, 19, 23, 29, 31), $h(x) = x \bmod 8$, thùng chứa 3 | 3 | **Không có trong repo** [CHƯA KIỂM bản trực tuyến] | TT | Có, rất hợp; xem đáp án tự tính dưới đây |
| 24.7 | tr. 1205–1206 | Trên cấu trúc 24.6: xóa 11, xóa 31, chèn 1, chèn 15 | 3 | Không có trong repo | TT | Có |
| 24.8, 24.9 | tr. 1206 | Giả mã xóa và gộp thùng; kiểm khi nào thu bảng | 3 | Không | VD | Không (đọc thêm) |
| 14.16, 14.17 | tr. 682 (Exercises) | Khi nào dùng chỉ mục dày; phân biệt phân cụm/phụ | 2 | Không (không phải PE) | NB | Có |
| 14.18 | tr. 682 (Exercises) | Các bước tìm khóa 11 và khoảng [7, 17] trên cây 14.3 | 2 | Không, nhưng dễ tự giải | TT | Có, hợp với `find`/`findRange` |
| 14.20 | tr. 682 (Exercises) | Chi phí xấu nhất cho $10<A<50$ và $10<A<50 \wedge 5<B<10$ với B+-Tree khóa $(A,B)$, theo $n_1, n_2, h$ | 2, 4 | Không | TT | Có |
| 14.24 | tr. 683 (Exercises) | Tính bitmap tồn tại từ các bitmap khác, kể cả bitmap null | 4 | Không | TT | Có |
| 24.12–24.14 | tr. 1206 (Exercises) | Đóng/mở; nguyên nhân tràn; vì sao băm không hợp truy vấn khoảng | 3 | Không | NB | Có |
| 10.13 | tr. 515 (Exercises) | Giả mã map/reduce dựng chỉ mục đảo | 4 (nối Bài 2) | Không | VD | Có |

**Đáp án tự tính PE 24.6–24.7** (mô phỏng theo thuật toán tr. 1197–1198, dùng bit **bậc cao** của giá trị 3 bit $x \bmod 8$; cần người viết kiểm lại, [tính lại ✓ một lần]): giá trị băm 2→010, 3→011, 5→101, 7→111, 11→011, 17→001, 19→011, 23→111, 29→101, 31→111. Kết quả $i = 3$: thùng {17} ($i_j=2$, mục 000, 001); {2} ($i_j=3$, 010); {3, 11, 19} ($i_j=3$, 011); {5, 29} ($i_j=2$, 100, 101); {7, 23, 31} ($i_j=2$, 110, 111). Xóa 11 và 31 không bắt buộc gộp (tùy luật gộp, vì sách để luật gộp làm bài tập: {2} và {3, 19} có thể gộp thành một thùng $i_j=2$); chèn 1 vào {17, 1}; chèn 15 (111) vào {7, 23, 15}. Đề có điểm mơ hồ: $h$ chỉ có 3 bit nên $b = 3$; nếu dùng bit bậc thấp (như nhiều giáo trình khác) thì cấu trúc khác.

**Đề xuất cho recitation 60 phút (chỉ là phương án, chờ chốt):** 14.3(a) hoặc 14.4 trên cây $n=4$ (B+-Tree), 24.6 (băm mở rộng, lời giải tự viết), 14.13 (bitmap), 15.13 (ít nhất $k$ trong $n$). Nếu BT-DSFA-1 đòi ưu tiên bài có lời giải chính thức, thay 24.6 bằng 13.5 + 14.7, và đưa 24.6 vào `exercises.md`.

---

## 4. Tài liệu cũ lệch sách và SVG dùng lại được

### 4.1. `2627-1/materials/lec-12/lecture-note.md` (mô hình I/O và sắp xếp ngoài)

| Dòng | Nội dung cũ | Lệch sách |
|---|---|---|
| 20, 32, 42 | Ký hiệu $N$ = số khối, $b$ = số bản ghi/khối, $B$ = số khung | Sách: $b_r$ số khối, $f_r$ bản ghi/khối (tr. 758), $M$ khối bộ nhớ (tr. 694); Bài 01 dùng $F$ và $M$ (lec-01 dòng 240) |
| 7, 11, 71, 247 | "Lần định vị / seek: thao tác đặt đầu đọc"; chỉ đếm lần truyền khối | Sách đếm cả hai qua $b\,t_T + S\,t_S$ và $t_S$ gồm cả độ trễ quay (tr. 692); bài cũ không có $t_T$, $t_S$ hay số liệu thiết bị nào |
| 42, 133–142 và phần lớn tệp | Sắp xếp ngoài, chọn thay thế | Chuyển sang Bài 13 |
| 429 (Bài 13.5) | "xô" cho bucket | Học phần dùng "thùng" (mục 5) |
| 434–441 (Nguồn) | Dẫn "trang chiếu" của sách thay vì mục và trang in | GC-DSFA-7 cần mục và trang sách |

### 4.2. `2627-1/materials/lec-13/lecture-note.md` (B+-Tree, băm tĩnh, Bitmap)

| Dòng | Nội dung cũ | Lệch sách |
|---|---|---|
| 60–61 | $m$ = số con tối đa; $f=\lceil m/2\rceil$; $d$ = số cạnh gốc–lá (cây một lá $d=0$) | Sách: $n$ = số con trỏ tối đa (tr. 634); chiều cao $h_i$ đếm số nút (tr. 695); chi phí cũ $d+1$ = $h_i$ của sách |
| 74–76 | "$d = O(\log_f K)$", "ngoại lệ ở gốc chỉ thay đổi một thừa số hằng" | Sách nêu cận cụ thể $\lceil\log_{\lceil n/2\rceil}N\rceil$ (tr. 639) và ví dụ 4 nút với $10^6$ khóa (tr. 640); bản cũ không có cận chính xác hay ví dụ số |
| 78, 117 | "Mỗi giá trị xuất hiện trong một nút trong là khóa phân cách: nó bằng giá trị nhỏ nhất của cây con bên phải" | **Sai sau khi xóa**: sách tr. 647, Hình 14.20, "Gold" còn ở nút trong dù không còn ở lá. Bất biến đúng là tính chất khoảng $K_{i-1}\le$ khóa $<K_i$ (tr. 636) |
| 123, 146 | Chi phí điểm $d+1+J+D$, khoảng $d+1+L+J+D$ (đếm khối) | Sách đếm theo $(h_i+1)(t_T+t_S)$ và tách seek/transfer (Hình 15.3, tr. 696); $J$ (khối danh sách RID) không có trong sách |
| 168 | Tách lá $\lceil m/2\rceil$ / $\lfloor m/2\rfloor$ | Khớp sách |
| 164, 172 | Tách nút trong "đẩy khóa phân cách giữa" | Không nêu chỉ số; sách chỉ rõ trái giữ $\lceil (n+1)/2\rceil$ con trỏ, đẩy $T.K_{\lceil (n+1)/2\rceil}$ (tr. 644). SVG kèm theo lệch (mục 4.4) |
| 184 | Phát hiện lỗi in 9→19 trong lời giải 14.4(b) | Đúng (đã xác nhận bằng ảnh); nhưng **không phát hiện ba hình sai của 14.4(a)** (mục 2.2 số 15) |
| 188 | "Chèn … ghi tối đa $O(d+1)$ khối" | Khớp tinh thần tr. 647; thiếu đếm cụ thể |
| 285–291 | $M$ = số ngăn, $c$ sức chứa, $N_e$ số mục, $\alpha = N_e/(Mc)$; "ngăn" | Sách: $n_B$ số thùng, $f_r$ bản ghi/thùng, $n_B=(n_r/f_r)(1+d)$, $d\approx0{,}2$ (tr. 660, 1194); $M$ của sách là bộ nhớ (tr. 694); học phần gọi bucket là "thùng" |
| 316–318 | Chi phí băm $1+t+D$ "dẫn xuất của bài giảng" | Sách không có công thức khối; dùng được nhưng phải ghi rõ mô hình |
| 320 | "Vết $c=1$: Physics và Elec. Eng. cùng ngăn" | Khớp thùng 3 của Hình 24.7, nhưng giả thiết $c=1$ không phải của sách |
| 322 | Băm tĩnh $M$ cố định, không trình bày băm động | Bài 12 mới có băm mở rộng (§24.5.2) |
| 364–380 | $q$ số giá trị, $R$ số bản ghi, dung lượng $(q+2)R$ bit, $\lceil R/w\rceil$ phép từ | Dẫn xuất riêng; sách cho số liệu 1/8 của 1%, 31 250 lệnh, 128 KB (tr. 1184) |
| 387–394 | NOT = (NOT $V_v$) AND $E$ AND (NOT $V_{NULL}$) | Khớp tr. 1185 |
| 422 trở đi | Ma trận chọn cấu trúc | Khớp tinh thần §24.5.3 nhưng thiếu ba lý do sách nêu (khoảng, tăng trưởng, xóa với khóa trùng) |
| 546–554 | Mục Nguồn dẫn theo trang chiếu | Cần mục và trang sách |

### 4.3. `2627-1/materials/lec-14/lecture-note.md` (phần chỉ mục đảo)

| Dòng | Nội dung cũ | Lệch sách |
|---|---|---|
| 42–80 | Danh sách đảo tăng nghiêm ngặt, AND/OR/NOT hai con trỏ, ví dụ "cây" [1, 3, 4, 8], "tìm" [2, 3, 6, 8] | Khớp Note 15.1 và §31.5 về nội dung; dữ liệu tự dựng (sách không có ví dụ trộn); sách gọi NOT là hiệu $S - S_i$ (§31.5) — khớp |
| 80 | "Slide nguồn in nhầm phép hợp thành giao" | Nói về slide, không về sách; câu nguồn gốc kiểu này bị VP cấm |
| 132–142 | Sinh cặp (thuật ngữ, docID), sắp ngoài, B+-Tree ánh xạ thuật ngữ → trang đầu, đọc tuần tự | Khớp §31.5 (lưu liên tiếp, một seek, B+-Tree); bước sắp ngoài dựa Bài 13 mới (nay đứng sau) |
| 572 | "lời giải đống … do bài giảng triển khai từ đề vì ấn bản 7 không công bố lời giải" | **Sai**: 31.2 trùng nguyên văn PE 15.13, có lời giải chính thức (tr. 118–119, cách đếm tham chiếu) |
| 572–615 | Thuật toán đống, $O(n+T\log(n+1))$ (dòng 601) | Đúng và tốt hơn lời giải chính thức; giữ được |
| 617–678 | Bài 25.2–25.3 của ấn bản 6 | Ngoài phạm vi mới |

### 4.4. SVG cũ

| Tệp | Nội dung | Dùng lại? |
|---|---|---|
| `img/lec-12/io-hierarchy.svg` | Thiết bị → một khối → "Bộ nhớ chính: B khung" | Dùng được sau khi đổi nhãn "$B$ khung" thành ký hiệu bộ nhớ đã chốt ($M$ khối theo sách và Bài 01) |
| `img/lec-12/buffer-manager.svg` | Trúng/trượt bộ đệm, ghi lại khối bẩn trước khi thay | Dùng được nếu Bài 12 nhắc bộ đệm (§13.5); không bắt buộc |
| `img/lec-12/{external-sort,kway-merge,merge-tree,materialize-pipeline,replacement-runs,replacement-selection}.svg` | Sắp xếp ngoài | Chuyển sang Bài 13; không dùng ở Bài 12 |
| `img/lec-13/bplus-layout.svg`, `bplus-search.svg`, `bplus-range.svg`, `bplus-insert.svg`, `bplus-delete.svg` | Cây PE 14.3(b), $n=6$, khóa số; tìm 23, khoảng [7, 23], chèn 8, xóa 19 | Đúng theo thuật toán sách [tính lại ✓]. Dùng được nếu Q6 chấp nhận khóa số cho B+-Tree; nếu Q6 chốt `instructor` (Hình 14.9, $n=4$, Adams, Lamport) phải vẽ lại |
| `img/lec-13/bplus-internal-split.svg` | Nút trong 5 \| 10 \| 15 \| 20 \| 25 \| 30 tràn, "đẩy 15", trái 5 \| 10, phải 20 \| 25 \| 30 | **Lệch sách**: 7 con trỏ ⇒ $n=6$, sách giữ $\lceil 7/2\rceil = 4$ con trỏ bên trái (khóa 5, 10, 15) và đẩy **20**, phải 25 \| 30. Phải sửa hoặc thay bằng ví dụ Lamport |
| `img/lec-13/btree-compare.svg` | B-Tree và B+-Tree cùng tập khóa | Dùng được cho đọc thêm |
| `img/lec-13/static-hash.svg` | "trích ngăn 1–3 trong tổng 10 ngăn · c = 1", Music, History, Physics, Elec. Eng. | **Lệch sách**: Hình 24.7 có **8** thùng, không phải 10; dùng "ngăn"; giả thiết $c=1$ tự đặt. Phải vẽ lại |
| `img/lec-13/bitmap-query.svg` | Finance AND $S_4$ → ứng viên Wu, Singh → lọc ≥ 80 000 | Đúng PE 14.13 [tính lại ✓]; dùng được |
| `img/lec-13/index-cost.svg` | Chỉ mục giảm khối đọc, tăng chi phí cập nhật | Dùng được (khái niệm) |
| `img/lec-14/posting-merge.svg` | Trộn [1, 3, 4, 8] và [2, 3, 6, 8]: AND 3, 8; OR 1, 2, 3, 4, 6, 8 | Đúng [tính lại ✓]; dùng được (dữ liệu tự dựng) |
| `img/lec-14/kofn-heap.svg` | Đống giữ đầu bốn danh sách, "ít nhất $k$" | Dùng được cho 15.13 |
| `img/lec-14/inverted-disk.svg` | B+-Tree thuật ngữ → trang liên tiếp | Khớp §31.5; dùng được |
| `img/lec-14/text-index.svg` | Tài liệu → tách thuật ngữ → bỏ từ dừng → danh sách đảo | Dùng được; có thể thay dữ liệu bằng ví dụ Bài 10.13 cho có nguồn |
| Các SVG không gian của lec-14 | kd-tree, R-tree, Z-order, ball tree | Ngoài chương trình |

---

## 5. Thuật ngữ

### 5.1. Thuật ngữ đã dùng ở Bài 1–11 (giữ nhất quán)

| Khái niệm | Thuật ngữ đã dùng | Nơi dùng |
|---|---|---|
| block | **khối** | lec-01 Định nghĩa 01.4 (dòng 240); dùng khắp lec-01…11 |
| block transfer | **lần truyền khối** | lec-01 dòng 241 |
| seek | **lần dịch chuyển đầu đọc (seek)** | lec-01 dòng 293 (Nhận xét 01.6, cũng nêu $t_T$, $t_S$ "chỉ dùng trong nhận xét này") |
| pass | **lượt quét** | lec-01 dòng 242; lec-05 dòng 27 |
| số khối của tệp / bộ nhớ | $F$ khối, bộ nhớ $M$ khối | lec-01 dòng 240 |
| index | **chỉ mục** | lec-01 Định nghĩa 01.8 (dòng 370) |
| hash function / hash-key / bucket number | **hàm băm**, **khóa băm**, **số thùng**; $B$ = số thùng | lec-01 dòng 369 |
| hash index | **chỉ mục băm** | lec-01 Định nghĩa 01.8 |
| bucket | **thùng** (lec-01, lec-06 LSH, lec-09 DGIM); **ngăn** (lec-08 lấy mẫu theo khóa dòng 54, lec-11 dòng 439) | không thống nhất; đa số "thùng" |
| hash table | **bảng băm** | lec-06 dòng 266, lec-11 dòng 33 |
| collision | **va chạm** | lec-05, lec-06, lec-09 |
| load factor | **hệ số tải** | lec-11 dòng 33 |
| inverted index | **chỉ mục đảo** (lec-01 dòng 358); **chỉ mục ngược** (lec-03 dòng 1699, lec-04 dòng 1525) | không thống nhất |
| inverted list | **danh sách đảo** | lec-07 (IVF) |
| false positive / negative | **dương giả**, **âm giả** | lec-08 |
| bit array (Bloom) | **mảng bit** $B[0..n-1]$ | lec-08 dòng 62 |
| bit vector | **véc-tơ bit** | lec-09 dòng 189 |
| machine word | **từ máy** | lec-08 dòng 177 |
| binary heap / priority queue | **đống nhị phân**, **hàng đợi ưu tiên** | lec-10 dòng 30 |
| binary search tree | **cây tìm kiếm nhị phân** | lec-11 dòng 439 |
| record, file | **bản ghi**, **tệp** | lec-01…03 |
| candidate set | **tập ứng viên** | lec-01, lec-04, lec-06 |

Phát hiện bên lề (ngoài phạm vi Bài 12 nhưng ảnh hưởng móc nối): lec-03 dòng 1699 và lec-04 dòng 1525 viết "Bài 14 trình bày chỉ mục ngược"; lec-07 dòng 1722–1723 nhắc "Bài 12 đo chi phí…", "Bài 14 dùng danh sách đảo…"; lec-01 dòng 893–910, 1234, 1255–1260 và lec-02 dòng 1767 nhắc Bài 12–15, "băm tĩnh ở Bài 13", "Bài 15 nối". Sau quyết định 2026-12-19, các con trỏ này trỏ sai (chỉ mục đảo và băm nay ở Bài 12; nối ở Bài 13). Cần ghi vào đề xuất sửa ghi chú cho tác giả.

### 5.2. Đề xuất thuật ngữ cho Bài 12

| Tiếng Anh (sách) | Đề xuất | Ghi chú |
|---|---|---|
| block, block transfer, seek | khối; lần truyền khối; lần dịch chuyển đầu đọc (seek) | giữ Bài 01 |
| block-access time $t_S$, transfer time $t_T$ | thời gian định vị khối $t_S$ (gồm dịch chuyển đầu đọc và độ trễ quay); thời gian truyền một khối $t_T$ | sách tr. 692 |
| rotational latency | độ trễ quay | |
| sequential / random access | truy cập tuần tự / truy cập ngẫu nhiên | |
| blocking factor $f_r$ | hệ số khối | §16.3.1 |
| buffer, buffer manager | bộ đệm; bộ quản lý bộ đệm | lec-03, lec-08 dùng "bộ đệm" |
| heap file / sequential file | tệp đống (heap file) / tệp tuần tự (sequential file) | "tệp đống" dễ nhầm với "đống nhị phân" Bài 10; cân nhắc "tệp không thứ tự (heap file)" |
| overflow block | khối tràn | |
| selection, linear search, binary search | phép chọn; quét tuyến tính; tìm nhị phân | |
| search key | khóa tìm kiếm | |
| index entry | mục chỉ mục | |
| ordered index | chỉ mục có thứ tự | |
| clustering (primary) / nonclustering (secondary) index | chỉ mục phân cụm (chỉ mục chính) / chỉ mục không phân cụm (chỉ mục phụ) | sách: "primary" không phải khóa chính |
| dense / sparse index | chỉ mục dày / chỉ mục thưa | |
| multilevel index; inner / outer index | chỉ mục nhiều mức; chỉ mục trong / chỉ mục ngoài | |
| B+-tree; leaf node; nonleaf (internal) node; root | B+-Tree; nút lá; nút trong; gốc | giữ chữ "B+-Tree" như source.md |
| fanout | hệ số phân nhánh | prompt đã dùng |
| point query / range query | truy vấn điểm / truy vấn khoảng | lec-13 cũ đã dùng |
| node split / coalesce / redistribute | tách nút / gộp nút / phân phối lại | |
| uniquifier | thuộc tính phân biệt | |
| bulk loading; bottom-up construction | nạp hàng loạt; dựng từ dưới lên | |
| bucket | **thùng** | thống nhất với Bài 01 (Định nghĩa 01.8); bỏ "ngăn", "xô" |
| bucket overflow; overflow bucket; overflow chaining | tràn thùng; thùng tràn; chuỗi tràn | |
| skew | lệch (phân bố lệch) | |
| fudge factor $d$ | hệ số dự phòng | |
| static / dynamic / extendable / linear hashing | băm tĩnh / băm động / băm mở rộng / băm tuyến tính | |
| bucket address table | bảng địa chỉ thùng | |
| global depth $i$ / local depth $i_j$ | độ sâu toàn cục / độ sâu cục bộ | sách **không dùng** "global/local depth", chỉ gọi $i$ và $i_j$ là số bit tiền tố; thuật ngữ này từ Fagin et al. 1979 và giáo trình khác — nêu là thuật ngữ thông dụng, gắn với ký hiệu sách |
| hash prefix | tiền tố băm | |
| closed addressing / open addressing | chuỗi tràn / địa chỉ mở | tránh "băm đóng/băm mở" (mục 2.2 số 11) |
| bitmap index; bitmap; existence bitmap | chỉ mục bitmap (Bitmap Index); bitmap; bitmap tồn tại | source.md giữ "Bitmap Index"; "bitmap" để nguyên như "véc-tơ bit" Bài 9 |
| intersection / union / complement | giao (AND) / hợp (OR) / bù (NOT) | |
| record number | số thứ tự bản ghi | |
| conjunctive / disjunctive selection | phép chọn hội / phép chọn tuyển | §15.3.3 |
| inverted index; inverted list | **chỉ mục đảo**; **danh sách đảo** | theo lec-01 và lec-07; bỏ "chỉ mục ngược" |
| document identifier | định danh tài liệu (docID) | |
| keyword query | truy vấn từ khóa | |
| merge (sorted lists) | trộn danh sách đã sắp | |

---

## 6. Phương án cho các ô Q chưa chốt (chỉ nêu dữ kiện)

- **Q5 (ký hiệu)**: sách dùng $b_r, n_r, f_r$ (định nghĩa $f_r$ ở Chương 16), $t_T, t_S$, $h_i$, $M$, $n$ (con trỏ tối đa). Xung đột với học phần: Bài 01 dùng $F$ (khối tệp), $B$ (số thùng); Bài 08 dùng $n$ = số bit Bloom; Hình 15.3 dùng $n$ = số bản ghi lấy về. Phương án A: theo sách, Nhắc lại "$F$ của Bài 01 là $b_r$". Phương án B: giữ $F$ của Bài 01 cho số khối, thêm $n_r, f_r$. Phải đổi tên $n$ trong A4/A6 và trong `findRange`.
- **Q6 (ví dụ xuyên suốt)**: không có một quan hệ duy nhất phục vụ mọi chủ đề trong sách:
  - B+-Tree: `instructor` khóa `name`, $n=4$ (Hình 14.9, Adams, Lamport) — có sẵn; hoặc khóa số PE 14.3 (SVG cũ dùng được).
  - Băm tĩnh: Hình 24.6 (ID) hoặc 24.7 (`dept_name`), 8 thùng.
  - Băm mở rộng: `instructor` theo `dept_name`, thùng 2 bản ghi (Hình 24.9–24.16) — có sẵn và khớp Hình 14.1.
  - Bitmap: sách dùng `instructor_info` 5 bản ghi (`gender`, `income_level`), khác `instructor`; PE 14.13 dùng `instructor` (lương, khoa). Chọn một cho bài giảng, một cho bài tập.
  - Chỉ mục đảo: sách không có quan hệ; ví dụ có nguồn nhỏ nhất là Bài 10.13 (ba tài liệu) và "Silberschatz: d1; d9; d21".
  - Quan hệ lớn cho chi phí: §15.2–15.3 **không có** ví dụ số; nguồn có số là (i) tệp chỉ mục 1 000 000 bộ / 10 000 khối, tìm nhị phân 14 lần đọc, 140 ms (§14.2.2) và B+-Tree $n=100$, $10^6$ khóa, 4 nút (§14.3.2) — liền mạch giữa chủ đề 1 và 2; (ii) `student`/`takes` (tr. 704) thuộc §15.5, đã dùng ở Bài 01 và sẽ dùng ở Bài 13.
- **Q2–Q4**: xóa B+-Tree (§14.3.3.2) có hình đầy đủ (14.18–14.20) cho phần đọc thêm; B-Tree §14.4.5 và nạp hàng loạt §14.4.4 có số liệu. Băm tuyến tính chỉ có tên (tr. 661, 1203). TF-IDF chỉ ở §8.3.2 và Ch.31 — loại theo Q4 không mất gì của phần chỉ mục đảo.

## 7. Chưa kiểm được

- Lời giải chính thức cho Ch.24 (24.6, 24.7) và Ch.31 (31.2, 31.5): không có tệp trong `sources/exercises/`.
- Số hiệu bài tập CLRS 4e về trộn $k$ danh sách bằng đống (3e là 6.5-9).
- Lời giải 12.3(b) chưa đọc chi tiết.
- Slide `ch31.pptx`, `ch12.pptx`, `ch13.pptx` chưa đọc; `ch14/15/24.pptx` chỉ đọc tiêu đề và các trang 8, 10, 11 (ch15), 24, 27, 39 (ch14), 41–43 (ch24). Slide ch14 tr. 27 cho số khác sách ("$n$ typically around 100 (40 bytes per index entry)", "20 milliseconds" mỗi lần truy cập) — nếu dùng số, lấy theo sách (tr. 639–640: 10 ms).
