# Nhật ký dựng lại dàn bài Bài 04

## Phạm vi và căn cứ ngày 27/09/2026

Yêu cầu: xoá toàn bộ dàn bài cũ và lập lại từ đầu bằng `build-slide-deck-outline`; chỉ dùng GPT-6-Astra `xhigh`; tiêu đề và nội dung trang chiếu trang trọng, học thuật, không văn nói hoặc chỉ dẫn người soạn. Chỉ dẫn bổ sung: **dùng sách làm nền để tạo mạch slide deck**.

Thay thế ba tệp kế hoạch tại `planning/lec-04/`; không nhập lại nội dung hay báo cáo đạt của bản trước. Không sửa HTML, hình, ghi chú bài giảng, mã thực hành hoặc trang chỉ mục trong yêu cầu lập dàn bài này. Không kế thừa tuyên bố render/kiểm định của sản phẩm cũ.

Kỹ năng đã đọc: `.agents/skills/build-slide-deck-outline/SKILL.md` cùng `references/course-context.md`, `references/output-template.md`; `/home/tqlong/.codex/skills/no-ai-slop/SKILL.md`, `eval.md`; `/home/tqlong/.codex/skills/quill/SKILL.md` và mục Outline Workflow. Quy định năm2 của kho thay mặc định năm3 của skill. Không tạo `quill.json`.

## Điều phối và bằng chứng tác tử

| Tác tử | Vai trò và thứ tự giao việc | Mô hình và mức suy luận được chỉ định | Đầu ra/quyết định |
|---|---|---|---|
| /root | Điều phối; soạn outline và nhật ký bản đầu | Phiên điều phối hiện tại | Hợp nhất nguồn và kế hoạch; chấp nhận 13 sửa cục bộ trước khi giao editor |
| /root/lec04_plan_fresh | Lập kế hoạch độc lập, sau đó được giao viết storyboard | gpt-6-astra, xhigh | Đề xuất 7 phần; viết đủ 51 phiếu theo outline mới; ngừng sửa trước vòng phản biện |
| /root/lec04_source_fresh | Phân tích nguồn; sau đó rà độc lập toán học và thuật toán | gpt-6-astra, xhigh | Kiểm kê 192 trang slide nguồn; đối chiếu MMDS §5.3–5.5; kiểm công thức, giả mã, bảng số, lời giải |
| /root/lec04_external_compare | Đối chiếu Cambridge và bố cục; rà độc lập học thuật/giảng dạy; sau khi đủ năm báo cáo mới được giao editor | gpt-6-astra, xhigh | Báo cáo AR01–AR07 được chốt trước khi chuyển vai; chỉ sửa ba tệp kế hoạch theo phiếu điều phối |
| /root/lec04_student_review | Rà độc lập từ góc nhìn sinh viên năm 2, chỉ đọc | gpt-6-astra, xhigh | Rà tải nhận thức, tiên quyết, đường giải tay và thời lượng |
| /root/lec04_flow_review | Rà độc lập kết nối và mạch viết, chỉ đọc | gpt-6-astra, xhigh | Rà đủ 51 kết nối vào–ra; đề xuất F1/F2 |
| /root/lec04_expert_review | Rà độc lập chuyên ngành giải thuật và khoa học dữ liệu, chỉ đọc | gpt-6-astra, xhigh | Báo cáo CG-01/CG-02 về phạm vi chi phí và đồng bộ mô hình |

Các tác tử con được tạo với model gpt-6-astra, reasoning_effort xhigh và fork_turns none; các vai tiếp theo được giao bằng lời gọi follow-up. Bằng chứng chỉ định nằm trong lời gọi `collaboration.spawn_agent` của phiên này. Không có bằng chứng độc lập về tuyến xác thực hoặc mô hình thực chạy ngoài thông tin công cụ; không coi lời tự khai là chứng cứ. Không gọi OpenRouter, script mô hình, API mô hình hoặc nạp tệp khóa.

## Tiếp nhận nguồn và trạng thái truy cập

- Đọc `sources/source.md`: Bài04 theo thứ tự đề xuất, buổi gốc5, CLO2; tiên quyết Bài03.
- Dòng4 `sources/reference-slides/README.md`: MMDS linkanalysis1/2 và Stanford10-spam đều hiện diện. Sách `sources/textbooks/mmds-3e-ch05-link-analysis.pdf` có38 trang; phần§5.3–5.5 là PDF21–34, số in195–208.
- Tác tử nguồn đọc trọn60+60+72 trang nguồn, xem contact sheet, kiểm riêng hình dùng ở độ phân giải cao. Điều phối viên đối chiếu trực tiếp Hình5.15,5.16,5.9 và các trang minh họa MMDS2 10,33,57; kiểm các phép tính từ văn bản sách.
- [Trang Stanford](https://web.stanford.edu/class/cs246/) và [PDF Stanford](https://web.stanford.edu/class/cs246/slides/10-spam.pdf) mở được. Trang `http://www.mmds.org`, HTTPS và bản không `www` bị hết thời gian chờ qua công cụ web; đã đọc được PDF chính thức cục bộ cùng trang ghi công. Đây là giới hạn truy cập trang chủ, không phải thiếu nguồn nội dung.
- [Cambridge](https://www.cl.cam.ac.uk/teaching/1112/InfoRtrv/lecture_slides2.pdf), Simone Teufel, Lent2012: đọc65–85 và xem79–85. So sánh cách dẫn nhập, vết số, công thức, giả mã và mật độ; không dùng làm nguồn trục.
- Đã đọc [SLIDE_STYLE_GUIDE.md](https://github.com/uet-iai-course/machine-learning/blob/main/SLIDE_STYLE_GUIDE.md). Không kế thừa khuyến nghị văn nói, không sao giao diện hoặc tài sản.
- Cornell CS431/2006 và CS5220/2024 đã được thử nhưng không chọn: tài liệu thứ nhất chỉ phù hợp PageRank cơ sở; tài liệu thứ hai chủ yếu thuật toán đồ thị tổng quát, không có cụm HITS đủ chi tiết. Không tính hai nguồn này là đối chiếu HITS.

## Hợp nhất đề xuất trước bước soạn

Điều phối viên chấp nhận mạch sách §5.3 → §5.4 → §5.5. Tách các bước của sách thành7 phần: bài toán, PageRank theo chủ đề, cơ chế liên kết rác, TrustRank/Spam Mass, HITS, so sánh, bài tập. Không dùng mục lục của slide Stanford hoặc dàn bài cũ làm khuôn.

| Nội dung | Quyết định | Bằng chứng và lý do |
|---|---|---|
| Truy vấn đa nghĩa và giới hạn vector từng người | Giữ | Sách§5.3.1 tr.195–196; tạo nhu cầu và được thu hồi trong phân tích lưu trữ/so sánh |
| VD5.10/Hình5.15 | Giữ | Đồ thị nối với Bài03, dùng lại được cho TrustRank và Bài5.3.1 |
| Đổi bước nhảy và giữ bù nút cụt | Thêm cầu nối | Bài03 bù đều; phải tách khỏi phân phối chủ đề mới để không mất tổng1 hoặc đổi mô hình ngầm |
| Bảo toàn, tính co, cận dừng | Bổ sung | Phương trình nguồn cần lập luận đúng và tiêu chí dừng; suy ra từ tổng cột1, ghi là diễn giải toán học của dàn bài |
| Cụm thao túng | Tách | Kiến trúc, điểm hỗ trợ, dòng quay lại, phương trình và hệ số có các sản phẩm suy luận khác nhau |
| Spam Mass | Sửa bảng số | Hình5.17 dùng PageRank không dịch chuyển với TrustRank beta0.8; tính lại cả hai cùng beta0.8 |
| HITS | Giữ sách, sửa phát biểu quá mạnh ở slide tham khảo | Chuẩn max và hai lượt VD5.15; không trộn chuẩnL2/tổng1; không khẳng định giới hạn duy nhất vô điều kiện |
| Jaccard§5.3.4 | Chuyển chi tiết sang Bài05 | Chưa học Jaccard; Bài04 chỉ nhận chủ đề và tỷ lệ quan tâm làm đầu vào |
| SimRank/Pixie/Twitter | Bỏ khỏi tuyến chính | Ngoài phạm vi sách§5.3–5.5 và không phục vụ mục tiêu bắt buộc |
| Bài5.4.1 | Giữ(a,c), lược(b) | Bảo toàn dữ kiện hai ý; tránh mở thêm mô hình bù nút cụt trong bài phân tích20 phút |
| Bài5.5.2 | Giữ nguyên hình và yêu cầu | Lời giải theo n vừa20 phút; Hình5.9 có khuyên ở đỉnh1, không được thay bằng chuỗi thuần |
| Bài5.5.1 | Bỏ khỏi recitation | Nghiệm G4 cần lặp số hoặc đa thức bậc ba; không được chỉ làm hai vòng rồi coi hoàn tất |

## Sai khác nguồn đã xử lý

1. Sách tr.203/Hình5.17: bảng Spam Mass mới giữ đồ thị và tập tin cậy nhưng đổi PageRank đều về beta4/5, công khai là phép tính lại. Không gán số mới cho bảng nguyên nguồn.
2. Sách tr.201: giữ phương trình đầy đủ có bước nhảy trực tiếp vào đích trước khi ghi mô hình xấp xỉ; hệ số khoảng3.6 lần không diễn đạt thành tăng360%.
3. MMDS2 tr.45/Stanford65: thay kết luận nhị phân về spam bằng chỉ báo cần rà soát; giá trị âm hợp lệ, chỉ số không phải xác suất.
4. MMDS2 tr.55,58–59 dùng nhiều chuẩn HITS; thống nhất chuẩn max sách tr.205–207, uy tín trước rồi trung tâm dùng uy tín mới. Công thức chỉ số trong slide tham khảo được kiểm lại bằng L và chuyển vị.
5. MMDS2 tr.56 nói điểm ổn định duy nhất: chỉ giữ phát biểu có điều kiện phổ. Sách tr.208 gọi nghiệm dương, trong khi cả hai nghiệm của đa thức đều dương: nếu trình bày nghiệm, dùng “trị riêng lớn nhất”.
6. Bài5.5.2: đề nhắc chuỗi nhưng hình có khuyên. Đã bác đáp án sơ bộ cho chuỗi không khuyên, truy hình5.9 rồi tính lại theo đúng cạnh. Trường hợp n=1 vẫn có cạnh tự khép.
7. DMOZ, tên miền và nhận định công cụ tìm kiếm trong nguồn thuộc bối cảnh lịch sử; không chuyển thành sự thật hiện hành. Không dùng số liệu quảng bá Pinterest trong bài.

## Phạm vi ảnh hưởng tới sản phẩm hiện có

Dàn bài mới không xác nhận nội dung HTML, ghi chú, bài thực hành và SVG cũ đã khớp. Khi được giao triển khai, phải đối chiếu lại toàn bộ cấu trúc và mã slide, bảng Spam Mass, quy ước ma trận/chuẩn hóa, bài tập và hình chuỗi; không kế thừa báo cáo đạt trước đây. Không đổi nguồn, đề cương, CSS hoặc trang chỉ mục ở bước này.

## Năm báo cáo độc lập trên bản storyboard mới

Bản đầu được rà có 51 phiếu, 51 khối nội dung hiển thị và 51 khối ghi chú học thuật. SHA-256 của storyboard trước chỉnh cuối: a9d50154bad90c560ec53fcc59eaad41f1c4b86fc67b0dbca7d6464fd648bd87. Bản sao cả ba tệp trước sửa được lưu tại /tmp/lec04-reset/before-final-edit/. Năm báo cáo được hoàn tất trước khi điều phối viên giao editor; đây là kết quả trên bản trước chỉnh, không phải xác nhận độc lập cho bản sau sửa.

| Vai rà | Phạm vi và bằng chứng chính | Kết quả trên bản trước chỉnh |
|---|---|---|
| Toán học và thuật toán | Đọc đủ 51 phiếu/102 khối; đối chiếu HT1–HT6, MMDS và lập luận co ở Bài 03. Dùng phân số chính xác để kiểm nghiệm PageRank, các hiệu Spam Mass, vết HITS, mô hình hỗ trợ và chuỗi có khuyên. | Không phát hiện lỗi chặn bàn giao hoặc nghiêm trọng về công thức, giả mã hay số liệu. Phát hiện điều kiện cạnh vào ở S07-02, câu metadata về cận dừng S02-08 và HT4 chưa đồng bộ. |
| Góc nhìn sinh viên năm 2 | Đọc đủ 51 phiếu, các vết chạy, gợi ý, tiêu chí và thời lượng; xác nhận chuẩn 1/tính co đã có ở Bài 03. | Không phát hiện lỗi chặn hoặc nghiêm trọng trong phạm vi sư phạm. Hai vấn đề trung bình: tải S02-08 và điều kiện S07-02. Các bước giải tay của ba bài tập đã có; thời lượng chỉ là ước lượng kế hoạch. |
| Học thuật và giảng dạy | Đọc đủ tiêu đề và 102 khối công khai; dùng no-ai-slop Detect/eval và quill; đối chiếu sách, G4/G5 và ba bài tập. | Mạch và vết số cơ bản đúng; chưa đạt biên tập công khai. AR01–AR07 chỉ ra giả thiết mâu thuẫn, ký hiệu thô, phép chia mơ hồ, nhãn đỉnh lẫn điểm, chỉ dẫn biên soạn/thuật ngữ/khoảng trắng và nhận định quá mạnh. |
| Kết nối và mạch viết | Đọc đủ 51 phiếu và kết nối vào–ra; xác nhận 7 phần, 48+3 phiếu, 120+60 phút và thứ tự sách. | Không phát hiện lỗi chặn hoặc nghiêm trọng về mạch. F1 nhẹ: báo rõ trở về dịch chuyển đều; F2 trung bình: đưa giới hạn tính toán vào mở HITS và thu hồi ở chi phí. |
| Chuyên ngành | Đối chiếu đặc tả, điều kiện áp dụng, chi phí, dữ liệu thưa, phạm vi sách và tiên quyết hội tụ Bài 03. | Không phát hiện lỗi chặn hoặc nghiêm trọng. CG-01 trung bình: phân biệt thời gian một vector với tiền tính nhiều chủ đề; CG-02 trung bình: đồng bộ HT4. Không yêu cầu đổi cấu trúc hoặc ví dụ. |

### Phát hiện, bằng chứng và quyết định hợp nhất

Các mã AR, F và CG giữ theo báo cáo tương ứng. Hai báo cáo toán học và sinh viên không đặt mã cho từng phát hiện; bảng dưới ghi tên vai để bảo toàn nguồn nhận xét. Những phát hiện trùng nhau được hợp nhất thành một sửa, không đếm thành lỗi độc lập mới.

| Mức độ; báo cáo | Vị trí | Bằng chứng trong bản được rà và tác động | Quyết định và sửa đã thực hiện |
|---|---|---|---|
| Trung bình; toán học, sinh viên, AR01 | S07-02, nội dung hiển thị | Câu “hỗ trợ chỉ nhận cạnh từ đích” được gọi là giả thiết giữ nguyên, trong khi cả hai ý (a), (c) thêm khuyên. Khuyên tạo cạnh vào từ chính hỗ trợ; lời giải đã tính đúng phần tự đóng góp. | Giữ bài 5.4.1(a,c) và toàn bộ đáp án. Đổi thành không có cạnh từ ngoài cụm vào hỗ trợ; đích vẫn chỉ trỏ tới các hỗ trợ. Đồng bộ BT2, phân biệt mô hình gốc với hai biến thể. |
| Trung bình; toán học và CG-02; đã được báo ở lượt outline | HT4, VD2, đối chiếu S03-02–05 | HT4 chưa nói toàn đồ thị không nút cụt, đích chỉ có các cạnh tới hỗ trợ, hỗ trợ chỉ nhận từ đích. Thiếu một trong các giả thiết này làm xuất hiện mẫu chia hoặc đóng góp khác. Storyboard đã có đủ, nên không quy thành lỗi mới của S03. | Ghi đủ các giả thiết trong HT4/VD2, dịch chuyển đều và nghĩa của $x$ đã nhân $\beta$, chia bậc ra. Không đổi công thức chính xác/xấp xỉ; BT2 dẫn đúng phạm vi sau khi đổi cạnh. |
| Trung bình; sinh viên; lưu ý tải trong AR | S02-08, 3 phút | Mặt slide đưa đồng thời $z$, $\bar M$, $F$, chứng minh co, duy nhất, cận dừng và ví dụ. Phần mới cần học là quan hệ giữa thay đổi hai vòng và sai số; tính co đã có ở Bài 03. | Giữ số phút; đưa $z$ và chứng minh đầy đủ vào ghi chú. Mặt slide mô tả ma trận đã bù, nhắc co trong một dòng, đặt tổng đuôi $\beta\Delta+\beta^2\Delta+\cdots$ làm trung tâm và giữ ví dụ $4\Delta$. Cập nhật bố cục, trọng tâm và HT2. |
| Nhẹ; toán học và AR07 | Luận điểm trung tâm S02-08 | “Cận sai số lớn hơn chênh lệch hai vòng” sai khi $0<\beta<1/2$; công thức cận bên dưới vốn đúng. | Đổi thành cận theo chênh lệch hai vòng với hệ số xác định; giữ miền $0<\beta<1$, cận cho vector mới và quy tắc chọn ngưỡng. Không thêm điều kiện giả để cứu câu metadata. |
| Trung bình; AR02 | Toàn bộ 102 khối công khai, nổi bật S02-07–09, S03-04/08, S04-07, S05-06/09/10, S06-01/04, S07-03 | Các dạng r^(j), beta r_j/d_j, rho_B, LL chuyển vị, h0/a1 nằm ngoài công thức; có vector bị chia giữa văn bản và các mảnh toán. Ký hiệu không thống nhất với outline và có thể hiện nguyên cú pháp thô. | Chuẩn hóa biểu thức trong prose bằng $...$ hoặc $$...$$ và LaTeX; giữ cùng chỉ số, hướng ma trận, biến và số. Rà cả mặt slide lẫn ghi chú. Bảo toàn nguyên hai khối giả mã text; tên biến chương trình vẫn được phép dùng mã nội dòng. |
| Trung bình; AR03 | Ghi chú S05-04, S05-05, S05-11 | “Chia max 3 cho h1”, “chia 29/10 cho h2” có thể bị đọc đảo phép chia. | Nêu rõ chia từng thành phần của vector thô cho giá trị lớn nhất và ghi vector/điểm kết quả. Giữ các giá trị $3$, $29/10$ và $h_B^1=1/2$. |
| Trung bình; AR04 | Ghi chú S07-01 | Dùng B=D, B=C để nói bằng điểm; ở (b) nói A “nhận thêm” sau khi (a) đã có phần dịch chuyển $1/5$. | Dùng $r_B=r_D$, $r_B=r_C$ và biến chung $q$. Nêu A đổi từ $1/5$ thành $1/10$, C đổi từ $0$ thành $1/10$; giữ hai nghiệm và phép kiểm. |
| Thấp nhưng cần sửa trước công bố; AR05 | S02-11, S02-08, S04-06 và các khối công khai | Notes S02-11 có “Bài này giữ…” về quyết định lược; S04-06 đổi “hạt giống” sang seed; S02-08 lặp việc dịch chuyển triệt tiêu; nhiều chỗ thiếu khoảng trắng như “có1/5”, “và0”, “khoảng3,6”. | Chuyển quyết định lược sang metadata; công khai giả thiết chủ đề do người dùng cung cấp. Thống nhất “hạt giống”, bỏ câu lặp và sửa khoảng trắng toàn phạm vi public. Giữ câu hỏi đánh giá, các phân biệt toán học và chỉ dẫn bố cục nội bộ đúng chức năng. |
| Thấp; AR06 | S03-01 | Câu “rà thủ công toàn bộ liên kết cần được thay” mạnh hơn căn cứ nguồn và làm mờ vai trò đánh giá hạt giống. | Đổi thành phân tích cấu trúc/chỉ số hỗ trợ xác định trang cần rà soát; không gán bảo đảm phân loại hoặc đề xuất quy trình mới. |
| Trung bình; CG-01 | HT3, S02-10 | Tiêu đề nói các vector chủ đề nhưng công thức thời gian chỉ tính một vector; $k$ mới xuất hiện ở bộ nhớ. Dễ suy tăng số chủ đề không tăng thời gian tiền tính. | Ghi phạm vi một vector trên mặt slide. Notes/HT3 dùng số vòng thực $K_j$: $\Theta((\sum_jK_j)(n+\ell))$. Giới hạn tối đa $K$ cho cận $O(kK(n+\ell))$. Khi mọi vector chạy đủ $K$ vòng, chi phí là $\Theta(kK(n+\ell))$. Tách lưu $kn$ số, ghép $c$ ứng viên và chi phí hệ tìm kiếm. |
| Nhẹ; F1 | Ranh giới S02→S03, S03-01 | S02 kết thúc với $S=\{B,D\}$; tín hiệu đổi về dịch chuyển đều trước phân tích cụm chỉ rõ ở ghi chú và phép tính sau. | Công khai ngay khi mở S03: xét PageRank toàn cục với dịch chuyển đều, thay đổi các cạnh trong cụm. Cập nhật câu nối và ánh xạ mạch; giữ một luận điểm và không thêm mô hình. |
| Trung bình; F2 | S05-01 nối S05-10 | Mở HITS có đầu ra hai vai trò nhưng chưa có giới hạn tính toán; chi phí thưa ở cuối chưa thu hồi giới hạn đã đặt. MMDS tr.204, 206, 208 có căn cứ về đồ thị đầu vào và phép lặp thưa. | Nêu đồ thị trang/liên kết đã chọn, nhu cầu tính hai vector trên đồ thị lớn bằng lặp theo cạnh. S05-10 thu hồi bằng hai lượt cạnh và tránh tích có thể đặc hơn. Không thêm quy mô giả định, tập gốc/tập cơ sở hoặc triển khai hệ tìm kiếm. |

### Các điểm được kiểm và giữ nguyên

- Toán học: giữ $M_0$ cột nguồn, bù nút cụt bằng $u$ độc lập với $v$, cập nhật đồng thời và trạng thái đạt ngưỡng/hết vòng. Giữ cận sai số của vector mới, điều kiện ghép cùng ma trận và $\beta$. Không dùng bảo toàn tổng thay cho hội tụ.
- Số liệu: giữ đồ thị G4 tám cạnh, vết PageRank và nghiệm cố định; bảng PageRank/TrustRank dùng cùng $\beta=4/5$, Spam Mass âm hợp lệ. Giữ mô hình hỗ trợ chính xác trước xấp xỉ và cách diễn giải hệ số nhân.
- HITS: giữ G5 đã khai báo khác G4, $L$ hàng nguồn, uy tín mới dùng để tính trung tâm, chuẩn theo giá trị lớn nhất, hai lượt cạnh và ca đồ thị không cạnh. Mặt S05-09 chỉ giữ quan hệ tỷ lệ; ghi chú giải nghĩa điều kiện phổ ở mức phác thảo, không thành đầu ra đánh giá mới.
- Bài tập: giữ MMDS 5.3.1(a,b), 5.4.1(a,c), 5.5.2; nguồn, dữ kiện, sản phẩm, thang chấm và 20 phút mỗi bài. Bài chuỗi giữ khuyên $1\to1$, quy nạp cho cả hai vector và biên $n=1,2$.
- Mạch: §5.3 → §5.4 → §5.5; G4 được dùng lại trong TrustRank/Spam Mass, G5 xuất hiện trước phép tính HITS. S02-11 giữ đủ bốn bước §5.3.3; chủ đề do người dùng cung cấp, không thêm Jaccard hoặc tiên quyết ngược sang Bài 05.
- Nguồn: NG4 ghi đủ Jure Leskovec và Charilaos Kanatsoulis, ngày 05/02/2026 theo trang đầu slide Stanford. Không đổi vai trò sách làm trục nội dung.

## Biên tập cuối và tự kiểm văn phong

Điều phối viên chấp nhận 13 mục sửa cục bộ trong phiếu giao editor, bao gồm các phát hiện hợp nhất ở trên, đồng bộ HT3/HT4/HT6 và hai cầu nối F1/F2. Editor chỉ ghi outline.md, storyboard.md, review-log.md; không dựng HTML/SVG, không sửa ghi chú công khai hoặc tài sản của bài cũ. Giữ 7 phần, 51 phiếu, 48 phiếu giảng/120 phút và 3 phiếu bài tập/60 phút.

Phạm vi no-ai-slop Edit: 51 tiêu đề và 102 khối công khai dự kiến; các trường bố cục, giới hạn và điều phối bên ngoài public được giữ là metadata. Đã đối chiếu trực tiếp eval.md ở mức tự kiểm của editor:

| Nhóm tự kiểm | Kết quả tự kiểm và bằng chứng |
|---|---|
| Bảo toàn nội dung và giọng học thuật | Giữ giả thiết, ký hiệu, phân biệt thuật toán, ví dụ và đáp án; chỉ sửa các điểm đã duyệt. Quy định học thuật của học phần được ưu tiên hơn gợi ý giữ văn nói của skill. |
| Từ ngữ và mẫu diễn đạt | Đã xử lý metacommentary ở S02-11, thuật ngữ seed/hạt giống, câu lặp ở S02-08 và khẳng định quá mạnh ở S03-01. Không thêm lời ca tụng, tu từ hoặc câu chỉ dẫn tác giả vào public. |
| Tính trực tiếp và chức năng học tập | Đã làm rõ đối tượng phép chia HITS, đại lượng điểm trong bài tập và phạm vi chi phí. Giữ các đối chiếu cũ/mới, tin cậy/uy tín, xác suất/điểm vì chúng ngăn lỗi học thuật. |
| Hình thức và lần đọc cuối | Công thức trong prose được chuẩn hóa; hai khối giả mã giữ tên biến. Không dùng điểm phát hiện AI hoặc suy đoán tác giả. Đây là tự kiểm bản biên tập, chưa thay báo cáo độc lập sau sửa. |

Quill được dùng để rà liên tục giữa các phần: bước nhảy chủ đề → dịch chuyển đều và đổi cạnh → tập tin cậy → chênh lệch tương đối; HITS chuyển sang hai vector với tổng điểm không chia bậc ra. Giữ nhất quán $M_0$ cột nguồn, $L$ hàng nguồn, $\beta$ theo cạnh, $\rho$ cho TrustRank, $h/a$ chuẩn max và $x$ đã gồm hệ số theo cạnh. Không khởi tạo quill.json.

## Ma trận sáu nhóm tiêu chuẩn ở mức dàn bài

| Nhóm tiêu chuẩn | Bằng chứng và quyết định sau biên tập | Giới hạn hoặc việc rà tiếp |
|---|---|---|
| Đối tượng | Năm 2; tiên quyết Bài 03 cho chuẩn 1/tính co; S02-08 giảm tải mặt slide, S05-09 không đặt nhiệm vụ phổ mới; bài chuỗi có bước quy nạp và hai biên. | Mạch và trọng tâm S02-08 đã được rà lại sau sửa; thời lượng chưa được giảng thử và mật độ cần kiểm trên bản render. |
| Mục đích và mạch | 51 phiếu có luận điểm, đầu vào/sản phẩm và kết nối; bám sách §5.3–5.5. F1 làm rõ đổi mô hình, F2 nối nhu cầu đồ thị lớn với chi phí HITS; bảy phần có kiểm tra riêng. | Hai ranh giới đã được tác tử mạch rà độc lập sau sửa; F1/F2 đã đóng. |
| Thuật toán | HT1/HT6 và S02-05–08, S05-06–10 có miền, quy ước ma trận, thứ tự cập nhật, chuẩn hóa, điều kiện dừng/trạng thái, lập luận và biên. Mô hình hỗ trợ là phân tích đại số, không ép thêm giả mã. | Tác tử toán đã đối chiếu phần thay đổi trong 102 khối công khai sau sửa; kiểm cú pháp được dùng bổ trợ cho kiểm toán học. |
| Ví dụ | G4 truyền nguyên trạng qua các phần; G5 được khai báo trước khi tính; HT4/VD2/BT2 đã thống nhất giả thiết. Các bài nguồn giữ số, đồ thị, sản phẩm và lời giải. | Không coi vài vòng HITS là chứng minh hội tụ tổng quát; hình mới chưa được dựng. |
| Chi phí | S02-10 phân biệt một vector, tổng số vòng chủ đề, lưu và ghép; S04-06 tách chi phí hai phép lặp và đánh giá hạt giống; S05-10 đếm hai lượt cạnh và bộ nhớ. | Chỉ là mô hình phép toán đơn vị/danh sách cạnh; không có số đo thời gian, I/O, băng thông hoặc chi phí toàn hệ tìm kiếm. |
| Trực quan hóa | Mỗi phiếu có bố cục, trọng tâm, giới hạn và lý do năm 2; giữ vị trí đỉnh, nhãn trạng thái, ba nguồn điểm và hai chiều đóng góp. Công thức/bảng/giả mã dự kiến là nội dung văn bản; sơ đồ dự kiến vẽ lại SVG. | Chỉ rà đặc tả. Chưa có render mới; chưa xác nhận cỡ chữ, mật độ, tràn khung, tương phản, KaTeX thực tế, SVG, bàn phím hoặc bản in. |

## Trạng thái bàn giao sau biên tập

Ba tệp kế hoạch đã được chỉnh theo các quyết định trên và đã qua hai lượt rà độc lập sau sửa: toán học/thuật toán và kết nối/mạch viết. Các phát hiện trước chỉnh đã có quyết định; không còn vấn đề toán học hoặc mạch đang mở trong phạm vi được rà. Bằng chứng kết thúc được ghi ở mục cuối tài liệu.

Chưa có bản render hoặc phát hành công khai mới. Không suy trạng thái hoàn tất HTML, SVG, ghi chú, trang chỉ mục hay sản phẩm cũ từ độ đầy đủ của dàn bài.

## Kết quả kiểm tự động ngày 28/09/2026

| Kiểm | Kết quả và phạm vi |
|---|---|
| audit_plan.py | PASS: 51 mã duy nhất/liên tiếp; 7 phần; 48 phiếu giảng/120 phút và 3 phiếu bài tập/60 phút. Các phần lần lượt có 6, 12, 8, 7, 11, 4, 3 phiếu. Chỉ kiểm cấu trúc. |
| check_math_markup.cjs, KaTeX cục bộ | PASS về cú pháp: 305 biểu thức trong outline, 689 trong storyboard, 47 trong review-log tại lần kiểm. Không có lỗi phân tích. Có cảnh báo thiếu thông số phông cho ba ký tự tiếng Việt trong lệnh text; cần kiểm khi render, không phải lý do bỏ dấu. |
| check_public.py | PASS: đủ 51 khối hiển thị và 51 khối ghi chú; không phát hiện metadata lẫn vào public, mẫu ký hiệu thô được dò, ký tự điều khiển hoặc lỗi cặp dấu toán. Đây là phép dò theo mẫu, không thay biên tập hoặc phản biện. |
| Bảo toàn giả mã | Hai khối giả mã text giống nguyên bản trước chỉnh cuối. |
| git diff --check -- 2627-1/planning/lec-04 | Mã thoát 0, không có lỗi khoảng trắng được Git báo. |

Lượt chỉnh và kiểm cuối diễn ra ngày 28/09/2026; ngày lập hồ sơ ban đầu vẫn là 27/09/2026. Các kiểm tự động được đối chiếu với hai báo cáo độc lập sau sửa và kiểm tra của điều phối viên ở mục dưới. Chúng không chứng nhận chất lượng render.


## Rà sau sửa và chốt dàn bài ngày 28/09/2026

| Người rà | Phạm vi | Kết quả và bằng chứng |
|---|---|---|
| /root/lec04_source_fresh | Diff của outline/storyboard so với bản trước chỉnh cuối; 51 mặt slide và 51 ghi chú; HT4/VD2/BT2, cận dừng, chi phí, hai bài tập và phép chuẩn hóa | Đã đóng các phát hiện về giả thiết, khuyên, cận dừng và ký hiệu. Các bảng số, hướng ma trận, chuẩn HITS, hai khối giả mã và lời giải chuỗi được bảo toàn. Không phát hiện lỗi mới còn mở. |
| /root/lec04_flow_review | 23 phiếu: S02-06–12, S03-01–05, S04-05–07, S05-01–04, S05-08–11; hai ranh giới S02→S03 và S04→S05 | F1/F2 đã đóng: giả thiết dịch chuyển đều xuất hiện trước phân tích cụm; giới hạn tính toán mở HITS được thu hồi bằng hai lượt cạnh. S02-08 nối được thay đổi hai vòng với sai số và vẫn cung cấp tính duy nhất cho S02-09. Không phát hiện lỗi mạch hoặc văn phong công khai mới trong phạm vi hậu kiểm. |
| /root | Đối chiếu diff, nội dung công khai đã đổi, nhật ký và các kiểm tự động | Chấp nhận hai báo cáo; xác nhận cả ba tệp kế hoạch đã thay nội dung cũ và hai khối giả mã giống bản trước chỉnh cuối. Giữ nguyên số phiếu, bảy phần và thời lượng. |

Lượt rà toán sau sửa phát hiện thêm một lỗi diễn đạt ở HT3 và ghi chú S02-10: câu “chỉ khi mọi vector đều chạy đủ K vòng…” biến một điều kiện đủ thành điều kiện cần. Điều phối viên đã đổi thành “Nếu mọi vector đều chạy đủ K vòng thì…”, đồng bộ nhật ký; tác tử toán kiểm lại đúng bản đã sửa trước khi chốt báo cáo. Công thức theo tổng số vòng thực chạy và cận trên theo số vòng tối đa không thay đổi.

Bằng chứng tính số của bản dựng lại: bốn nghiệm PageRank được thế lại bằng phân số chính xác và có tổng bằng 1; hai vòng HITS khớp cả hai vector; chuỗi có khuyên được kiểm với n từ 1 đến 8 và t từ 1 đến 5; phương trình cụm hỗ trợ và biến thể (c) được kiểm ở ba giá trị beta. Các số thử mô hình chỉ dùng kiểm nội bộ, không được đưa thành dữ kiện học liệu.

Kết quả cuối: hoàn tất yêu cầu dựng lại dàn bài Bài 04 với sách MMDS §5.3 → §5.4 → §5.5 làm nền. Đầu ra gồm outline, storyboard và nhật ký mới, 48 phiếu giảng/120 phút cùng ba bài nguồn/60 phút. Tiêu đề, nội dung dự kiến và ghi chú dùng văn phong học thuật; quyết định biên soạn được giữ trong metadata. Chưa triển khai hoặc phát hành lại HTML, SVG, ghi chú bài giảng và trang chỉ mục; các kiểm hiển thị sẽ được thực hiện ở bước triển khai được giao sau này.

## Triển khai bản nháp học liệu ngày 28/09/2026

Vai trò writer duy nhất trong giai đoạn này; điều phối viên đã chấp nhận kế hoạch triển khai và hồ sơ nguồn trước khi giao viết. Chỉ sửa các đường dẫn Bài 04 được giao, thẻ Bài 4 của index và một quy tắc CSS bố cục được giới hạn theo lớp gốc. Không sửa hoặc xóa thực hành/mã cũ, không đọc tệp môi trường, không tạo tác tử, không commit/push. Ba tệp kế hoạch giữ nguyên toàn bộ tiền tố của baseline đã duyệt; các mục triển khai được nối thêm.

### Bằng chứng sản phẩm và quyết định đồng bộ

| Vị trí | Vấn đề hoặc yêu cầu | Bằng chứng và xử lý |
|---|---|---|
| HTML Bài 04 | Deck cũ có cùng tổng 51 nhưng khác cấu trúc | Viết lại cây section theo đúng 6/12/8/7/11/4/3; đủ 51 mã đúng thứ tự và 51 notes. Giữ tiêu đề phiếu, câu hỏi, lời giải, nguồn cụ thể và ba bài nguồn |
| S02; ghi chú §1–2 | Ký hiệu cũ không còn khớp plan | Dùng $M_0$ cột nguồn, bù đều $u$ độc lập $v$, $r^0=v$, độ thay đổi chuẩn 1 và cận cho vector mới. Chi phí nhiều chủ đề theo tổng $K_j$ trong notes/ghi chú |
| S03; ghi chú §3 | Mô hình cụm cần giả thiết và ký hiệu nhất quán | Đổi generator và văn bản cùng sang $m,n,p,x,y,b$; $x$ đã gồm hệ số theo cạnh. Giữ riêng ba nguồn $x$, $\beta mp$, $b$; dẫn xuất chính xác và xấp xỉ có dấu quan hệ phù hợp |
| S04; ghi chú §4 | Bảng cũ ghép hai tham số beta | Tính lại PageRank nền và TrustRank cùng $4/5$; giữ $-23/95$, giải thích dấu và không gán nhãn chắc chắn |
| S05; ghi chú §5 | Chuẩn/khởi tạo HITS và thuật ngữ | Dùng điểm uy tín, $h^0=a^0=\mathbf1$, uy tín trước rồi trung tâm bằng uy tín mới; chuẩn max và trạng thái không xác định khi không có cạnh. Phát biểu giới hạn duy nhất có điều kiện |
| S07; ghi chú §7 | Bài cũ không trùng bộ nguồn đã duyệt | Dùng 5.3.1(a,b), 5.4.1(a,c), 5.5.2; chuỗi giữ khuyên tại 1 và xử lý $n=1,2$. Ba notes ghi 20 phút; không hiển thị thời gian trên mặt slide |
| Tài sản SVG | Hình cũ thiếu các biến thể và dùng ký hiệu cũ | 20 SVG được sinh từ cùng generator, có role/title/desc; G4/G5 giữ tập cạnh; thêm tập T, sơ đồ luồng, hai cấu trúc hỗ trợ và chuỗi có khuyên. Bảng/công thức/giả mã vẫn là HTML/KaTeX/text |
| Ghi chú và index | Tài liệu công khai đã dùng mô hình cũ | Soạn lại tài liệu tự học 586 dòng theo thứ tự định nghĩa–ví dụ–lập luận, 26 khối chức năng không lồng. Bỏ link thực hành cũ ở note và thẻ Bài 4, giữ nguyên tệp thực hành/mã |

### Sửa theo kiểm render/gate sơ bộ của điều phối viên

Đây là kiểm bản nháp trước năm lượt rà độc lập, không thay các lượt đó.

| Vị trí → vấn đề | Bằng chứng sơ bộ | Sửa trong bản nháp |
|---|---|---|
| S03-07 → hình một hỗ trợ thiếu cạnh quay về cho phép đếm $2m$ | Gate chỉ ra hình cũ chỉ có đích→hỗ trợ và dịch chuyển, trong khi văn bản đếm hai chiều | Tạo `hai-nhom-canh-noi-bo.svg` qua generator, thể hiện đúng $m$ cạnh mỗi chiều |
| S05-02 → thiếu nhãn G5 trước chỗ gọi lại | Danh sách cạnh đã chuyển vào hình nhưng tên G5 chưa công khai | Thêm nhãn “Đồ thị G5” dưới hình |
| S06-04 → nguồn chạm footer | Render đầu: ba khung câu hỏi có padding cộng dồn | Dùng một khung và danh sách số 3–5, giữ nguyên nhiệm vụ |
| S07-03 → sản phẩm/nguồn chạm hoặc vượt khung | Render đầu ghi nhận phần dưới quá dài | Giữ nguồn đầy đủ ở đầu trang và notes, bỏ nguồn lặp ở đáy; hình chuỗi dùng chiều cao 160px |
| S07-02 → chữ SVG nhỏ sau co | Root đo chữ nhỏ nhất khoảng 13.09px ở bản đầu | Tăng chữ SVG qua generator lên tối thiểu 30px, không giảm chữ HTML |
| S02-12, S03-08, S04-07, S05-11 → các ý nhiệm vụ chạy nối | Gate phát hiện Markdown thiếu dòng trắng trước danh sách | Dựng bằng `ol/li` trong khung câu hỏi, bảo toàn số thứ tự và dữ kiện |

CSS chỉ thêm `.reveal.lecture-pagerank-advanced .l04-chain-diagram { height:160px; }`; không đổi vai trò chữ, font, màu hoặc khoảng cách của lớp dùng chung. Điều phối viên đã có baseline render Lecture 02/03; việc kiểm lại sau thay CSS thuộc bước kiểm định do điều phối viên thực hiện.

### Tự kiểm writer và giới hạn

- Bộ kiểm cấu trúc riêng bằng trình phân tích HTML và XML: PASS, 51 mã đúng thứ tự, 51 notes, bảy phần đúng phân bố, 20 SVG có role/title/desc, 21 nơi nhúng ảnh có alt và đường dẫn tồn tại, không style nội dòng/block, không fragment, không ký tự điều khiển. Ghi chú có heading cấp một, cặp khối cân bằng, đường ảnh hợp lệ và chỉ dấu toán dollar. Bằng chứng: `/tmp/lec04-implementation/writer-static.json`.
- Đọc và chạy `/tmp/lec04-reset/verify_math.py`: PASS bốn nghiệm PageRank/tổng1, hai vòng HITS chuẩn max, chuỗi có khuyên với $n=1$ đến $8$ và năm vòng, các phương trình cụm và biến thể(c) ở ba beta. Các số thử chỉ phục vụ kiểm nội bộ.
- KaTeX cục bộ: PASS 518 biểu thức ghi chú; không lỗi phân tích. Có cảnh báo thông số phông cho một số ký tự tiếng Việt trong `text`; điều phối viên cần xem hình hiển thị thực. Bằng chứng: `/tmp/lec04-implementation/writer-note-math.json`.
- Kiểm KaTeX ba tệp planning sau ánh xạ: PASS 308/691/47 biểu thức tại thời điểm trước mục nhật ký này. Đây là kiểm cú pháp, không chứng minh nội dung hoặc bố cục.
- `git diff --check` trên whitelist: mã thoát 0 tại tự kiểm. Đối chiếu baseline xác nhận tiền tố outline/storyboard/review-log được bảo toàn.
- Kiểm `audit_static.py` của root không chạy được bằng Python hệ thống vì thiếu `bs4`; writer dùng bộ kiểm chuẩn thư viện riêng ở trên. Root có thể chạy công cụ gốc trong môi trường đã chuẩn bị.

### No-ai-slop Edit và quill continuity

Đã đọc `no-ai-slop/SKILL.md`, tự kiểm trực tiếp `eval.md`, áp dụng Edit cho 51 mặt slide/notes, văn bản SVG, ghi chú tự học và thẻ index. Mục tiêu là văn phong học thuật của học phần; không thêm giọng kể, khẩu hiệu hoặc suy đoán tác giả. Các nhóm bảo toàn ý/ngữ điệu, từ và mẫu diễn đạt, hình thức và lần đọc cuối đều đạt ở mức tự kiểm: giữ giả thiết/thuật ngữ/công thức/nguồn; bỏ chỉ dẫn giảng viên cũ; các đối chiếu có chức năng như bù–dịch chuyển, trung tâm–uy tín và chính xác–xấp xỉ được giữ. Không dùng điểm phát hiện AI. Bản đầy đủ được lưu trong các tệp sản phẩm; bảng trên ghi những thay đổi chính.

Áp dụng quill theo phạm vi continuity đã yêu cầu, không tạo `quill.json`: đồ thị tiên quyết theo outline; G4 và beta truyền từ chủ đề sang TrustRank/Spam Mass; S03 nêu trở lại dịch chuyển đều; G5 được phân biệt với G4; ký hiệu ma trận đổi có giải thích; khuyên và biên được giữ tới lời giải chuỗi. Ghi chú dùng thứ tự định nghĩa trước ví dụ, khác chu trình slide theo đúng quy định loại tài liệu. Không đưa nội dung đọc thêm ngoài bản đồ đã duyệt vào tuyến chính.

Tại thời điểm writer bàn giao, bản nháp HTML/SVG/ghi chú/index đã đầy đủ. Điều phối viên đang kiểm bản render sau sửa, viewer rộng/hẹp/bàn phím/in, Codex Slides và năm lượt rà độc lập. Writer không xác nhận các bước chưa hoàn thành, không tuyên bố phát hành và không commit/push.

## Năm lượt rà độc lập bản triển khai và biên tập sau phản biện, 28/09/2026

Điều phối viên đã đọc đủ năm báo cáo về sản phẩm triển khai và hợp nhất quyết định trước khi giao `/root/lec04_final_editor` làm editor riêng, duy nhất có quyền ghi trong lượt này. Tất cả tác tử trong bảng và editor được chỉ định native GPT-6-Astra, mức suy luận `xhigh`. Các báo cáo này rà HTML, SVG, notes và ghi chú tự học mới, không thay thế bằng kết quả của giai đoạn dàn bài. Báo cáo tạm được tóm tắt dưới đây vì không nằm trong Git.

### Phạm vi và kết luận của từng vai

| Tác tử; báo cáo | Phạm vi đã thực hiện theo báo cáo | Phát hiện và quyết định |
|---|---|---|
| `/root/lec04_impl_student`; `review-student.md` | Đọc 51 mặt slide/51 notes và toàn bộ ghi chú; xem 51 ảnh wide, 12 ảnh narrow đúng mã; kiểm viewer 1440×900/390×844, một khối gập bằng Enter, 10 hình và mẫu PDF trang 4/16/27; tự tính G4/HITS và các nhiệm vụ. | Không có lỗi nội dung chặn bàn giao/nghiêm trọng. SV-01 trung bình: bản in cắt hình do min-width 900px còn hiệu lực với Bài 04. Chấp nhận sửa selector in cho mọi bài. Khả năng đọc deck điện thoại vẫn cần phóng to; không đổi kiến trúc deck. |
| `/root/lec04_expert_impl_review`; `review-expert.md` | Đọc 51 slide/notes, toàn bộ ghi chú, sách §5.3–5.5 và đề bài; tính độc lập các nghiệm, vết lặp, chuỗi và mô hình cụm; xem mẫu ảnh. | E1 nhẹ: định vị tiểu mục TrustRank/HITS; E2 nhẹ: bỏ quy mô định lượng sẵn có trong mở bài. Chấp nhận sửa nguồn và khôi phục quy mô minh họa của MMDS. Không thêm phần, thuật toán hoặc bài tập. |
| `/root/lec04_source_fresh`; `review-math.md` | Lượt rà mới trên HTML triển khai: đọc đủ 51 slide/notes, toàn bộ ghi chú, SVG và nguồn; tính độc lập bằng phân số từ tập cạnh. Kiểm cận vector mới, bù đều, cụm và biến thể, chuẩn hóa HITS, biên chuỗi. | Không có lỗi toán/thuật toán chặn, nghiêm trọng hoặc trung bình. M01 nhẹ: dẫn mục nguồn; M02 nhẹ: `desc` nhầm điều kiện cạnh ra của đích. Chấp nhận sửa câu nguồn/desc; giữ toàn bộ mô hình, thuật toán và kết quả số. |
| `/root/lec04_academic_review`; `review-academic.md` | Đọc đủ 51 slide/notes, toàn bộ ghi chú, chữ/nhãn của 20 SVG và các nguồn; xem sáu ảnh wide, ba narrow; tự kiểm số hữu tỷ. Dùng no-ai-slop Detect/eval và quill. | A1 trùng M02; A2 nhẹ: “max” trong văn xuôi/trạng thái trả về; A3 trùng M01. Chấp nhận sửa cục bộ, giữ toán tử và các phân biệt toán học cần thiết. Không có căn cứ đảo mạch sách. |
| `/root/lec04_flow_review`; `review-flow.md` | Đọc đủ 51 slide/notes, toàn bộ ghi chú, nhãn hình, 13 chủ đề và các mốc sách; xem mẫu S03-02/S05-01/S06-02; kiểm các ranh giới phần và cầu nối F1/F2. | FL-01 nhẹ: nhãn $x$ xuất hiện sớm trên hình kiến trúc; FL-02 trùng lỗi nguồn. Chấp nhận nhãn “Đóng góp từ ngoài”, giữ định nghĩa $x$ tại S03-04. Không có lỗi mạch chặn, nghiêm trọng hoặc trung bình. |

Cả năm vai không đề xuất đổi 51 trang, bảy phần 6/12/8/7/11/4/3 hoặc thời lượng 120 + 60 phút. Các vai chỉ xem mẫu render không tự chứng nhận toàn bộ giao diện; không có giảng thử hay phép đo máy chiếu thực tế. Những phủ định có chức năng như điểm HITS không là xác suất, không chia bậc ra, trạng thái hết vòng và giả thiết của xấp xỉ được giữ qua biên tập.

### Vị trí, bằng chứng và cách sửa được duyệt

| Mã; vị trí | Bằng chứng lỗi cụ thể | Sửa và phạm vi |
|---|---|---|
| M01/A3/E1/FL-02; S04-02/03 | Nhãn §5.4.3 dẫn vào phần chống liên kết rác; định nghĩa TrustRank nằm ở §5.4.4, tr.202–203. | Sửa nguồn mặt slide/notes; S04-03 vẫn dẫn Ví dụ 5.10, tr.196–197 cho G4. Đồng bộ phiếu nguồn và §4.1 ghi chú. Các dẫn §5.4.3 dùng cho chống liên kết rác vẫn được giữ. |
| M01/E1/FL-02; S05-02/06 | Hình 5.18, Hình 5.19 và định nghĩa $L$ thuộc §5.5.2; HTML đã dẫn §5.5.1. | S05-02 dùng §5.5.2, Ví dụ 5.14, Hình 5.18, tr.205–206; S05-06 dùng §5.5.2, Hình 5.19, tr.206. Giữ §5.5.1 ở trực giác S05-01; đồng bộ storyboard. |
| M02/A1; S02-01 | `desc` viết “đi tới trang có cạnh ra”, vô tình đặt điều kiện cho đích. | Viết “đi tới đích của một cạnh ra từ trang hiện tại”; sửa generator rồi tái sinh SVG. Không đổi nhãn hiển thị, quan hệ hoặc công thức. |
| A2; S05-05/07/08 và §5.4 ghi chú | “đây là max của trung tâm thô”, “không thể chia max”, “theo chuẩn max” rút gọn không phù hợp văn phong học thuật. | Dùng “giá trị lớn nhất” và “chuẩn hóa bằng giá trị lớn nhất”; nêu rõ trường hợp vector thô bằng 0. Giữ `max` và $\max$ trong các phép toán; bước trả trạng thái chỉ đổi câu chữ. Đồng bộ vùng công khai của storyboard. |
| FL-01; S03-02 và §3.1 ghi chú | Hình kiến trúc ghi “x đã gộp hệ số β”, trong khi S03-04 mới định nghĩa $x$. | Nhãn hình dùng “Đóng góp từ ngoài”; mô tả thay thế cũng bỏ $x$ theo xác nhận bổ sung của điều phối viên. Giữ toàn bộ cạnh, nhãn khác và định nghĩa ở S03-04. |
| E2; S01-04 và §1 ghi chú | Sách tr.195–196 minh họa vector nhiều tỷ thành phần cho khoảng một tỷ người dùng; bản triển khai chỉ nói chiều dài bằng số trang. | Thay một câu trong takeaway bằng quy mô minh họa MMDS; ghi cùng căn cứ ở notes/ghi chú. Giữ câu về số ít vector chủ đề và các trọng số; không thêm số byte, số máy hay số đo hiện hành. SVG lưu trữ giữ nguyên. |
| Kỹ thuật viewer; bảng ở viewport 390×844 | Điều phối viên đo document.scrollWidth 396px, innerWidth 390px, body 375px. Thử CSS tạm thêm position:relative làm documentWidth về 375px. | Thêm `position: relative` vào `.markdown-body table`; giữ các thuộc tính và cỡ chữ hiện có. Không đổi nội dung để né vấn đề vùng cuộn. |
| SV-01; bản in ghi chú | Reviewer sinh viên thấy PDF trang 4 cắt cung D→B, trang 16 cắt hộp trang học phần; selector in chỉ áp dụng `img/lec-01/`, trong khi màn hình dùng mọi `img/lec-`. | Mở rộng đúng hai selector trong `@media print` thành `img/lec-`; giữ min-width:0, max-width:100%, height:auto và overflow:visible. Chú thích CSS chuyển thành quy tắc chung. Không đổi width/min-width màn hình 900px. |

Hai sửa CSS chung được điều phối viên mở whitelist cụ thể. Không sửa `lecture-style.css`, index, bài khác, thực hành/mã cũ, AGENTS, tiêu chuẩn hoặc cấu hình. Các bước triển khai trước đó đã sửa những tệp khác được ghi trong mục lịch sử; editor không nhận chúng là thay đổi của lượt này.

### Bằng chứng kiểm định của điều phối viên trước sửa

Theo `review-technical.md` và thông báo bổ sung của điều phối viên: 51 slide có 51 notes, bảy phần đúng phân bố; ảnh wide đã được kiểm cấu trúc/KaTeX/tài sản. Ảnh narrow cũ có thời điểm chụp sai bề mặt do chế độ cuộn của Reveal nên bị loại khỏi bằng chứng. Lượt chụp lại đợi đúng mã và cuộn đúng slide tạo đủ 51 ảnh riêng; Lecture 02/03 cũng được kiểm 81/63 ảnh narrow. Hồi quy wide 02/03 ghi nhận font, hình chữ nhật bố cục và ảnh bằng nhau; PNG có sai khác do controls/progress nên không được gọi là toàn bộ ảnh giống byte.

Hồi quy viewer trước sửa đã đo đủ 14 ghi chú công khai trong index. Chỉ Bài 01 co hình đúng khi in; các bài còn lại giữ min-width 900px. Bài 04 có 10 hình, 518 biểu thức KaTeX không lỗi và 12 khối gập; cả 33 vùng cuộn đã được điều phối viên thử Tab/ArrowRight. Ở màn hình hẹp, Bài 04 có documentWidth 396px trước sửa; Bài 09 đã có cuộn ngang 489px trước sửa. Nếu Bài 09 còn hiện tượng ấy sau sửa, đó là vấn đề tồn tại trước, không thuộc whitelist lượt này. Những kết quả trước sửa không chứng nhận bản cuối; điều phối viên sẽ đo lại 14 ghi chú, bàn phím và PDF Bài 04.

### No-ai-slop Edit/eval và quill sau chỉnh cục bộ

Editor đã đọc `no-ai-slop/SKILL.md` và tự đối chiếu `eval.md` sau chỉnh: bảo toàn nội dung/giọng học thuật, chỉnh tối thiểu, không thêm nhận định hoặc số liệu ngoài nguồn được duyệt; giữ câu mạnh đã rõ, các phân biệt toán học và cấu trúc. Các câu mới gọi đúng nguồn, đối tượng và phép chuẩn hóa; không dùng mở đầu rỗng, khẩu hiệu, câu hỏi tu từ hoặc chỉ dẫn người soạn. Các mục về từ rỗng, nhịp lặp, gán thẩm quyền mơ hồ, hình thức trang trí và lần đọc cuối không phát hiện lỗi mới trong vùng sửa. Những yêu cầu riêng cho Detect không áp dụng cho editor. Toàn văn chỉnh được lưu trong các tệp sản phẩm; bảng quyết định phía trên ghi nội dung thay đổi. Không dùng điểm phát hiện AI hoặc suy đoán tác giả.

Quill được áp dụng cho dàn ý, ký hiệu và kết nối cục bộ, không tạo `quill.json`: quy mô minh họa nối tới lưu vector chủ đề và chi phí S02-10; mô tả hai nhánh không loại nút cụt ở đích; hình kiến trúc không dùng $x$ trước S03-04; nguồn TrustRank/G5/$L$ trỏ đúng bước định nghĩa; giá trị lớn nhất dùng thống nhất trong vết chạy, chuẩn hóa và trạng thái thuật toán. Giữ G4, G5, tham số, thứ tự cập nhật, giả thiết và các kết luận toán học. Rà độc lập mạch/toán sau sửa và kiểm render cuối vẫn do điều phối viên thực hiện.

### Tự kiểm editor và mốc bàn giao

| Kiểm đã chạy | Kết quả và giới hạn |
|---|---|
| `editor-audit-static.py` | PASS: 51 mã đúng thứ tự, 51 notes, bảy phần 6/12/8/7/11/4/3; 20 SVG có XML/role/title/desc hợp lệ, tập cạnh G4/G5 đúng; ảnh và tài sản cục bộ tồn tại; không style nội dòng/block hoặc fragment. Đây là kiểm cấu trúc. |
| `editor-audit-plan.py` | PASS: 48 trang giảng/120 phút, ba bài nguồn/60 phút; mã và thời lượng không đổi. |
| KaTeX cục bộ trên các Markdown bị sửa | PASS cú pháp: ghi chú 518 biểu thức; outline 309, storyboard 694, review-log 73 tại lượt trước bảng tự kiểm này. Có cảnh báo thông số phông cho một số ký tự tiếng Việt trong lệnh text; không có lỗi phân tích. Kiểm này không thay xem công thức render. |
| `editor-preservation.py` | PASS so với snapshot ngay trước sửa: 664 biểu thức HTML và 518 biểu thức ghi chú giữ nguyên; các khối giả mã HTML giống byte. Giả mã ghi chú chỉ đổi câu trạng thái không cạnh; toán tử và bước tính giữ nguyên. |
| Sinh lại SVG | PASS tính lặp lại: chạy generator lần nữa giữ nguyên hash của cả 20 SVG. So với snapshot, chỉ hai SVG đã duyệt đổi chữ; mọi thuộc tính hình học, nút XML và cạnh giữ nguyên. |
| Diff CSS so với snapshot | PASS: đúng một thuộc tính position, hai selector in và chú thích đã duyệt; không đổi thang chữ hoặc quy tắc màn hình của ảnh. |
| `git diff --check` trên whitelist | Mã thoát 0, không có lỗi khoảng trắng. |

Bằng chứng tự kiểm nằm trong `/tmp/lec04-implementation/editor-{static,plan,note-math,planning-math,preservation}.json`; snapshot riêng ở `editor-baseline/` dùng để phân biệt lượt editor với các thay đổi triển khai đã có. Chín tệp thay đổi trong lượt editor thuộc whitelist: HTML, ghi chú, CSS viewer, generator, hai SVG và ba tệp planning. Câu biên S05-07 đã được chốt rõ đối tượng: “Với đồ thị không cạnh, vector thô bằng 0 nên phép chuẩn hóa không xác định.”

Editor đã bàn giao bản nội dung công khai đóng băng cho điều phối viên; không commit/push. Trạng thái này chỉ xác nhận các sửa được duyệt và tự kiểm nêu trên. Render cuối, 14 ghi chú viewer trước/sau, bàn phím, PDF, rà độc lập toán/mạch sau sửa, kiểm trạng thái Codex Slides và công bố chưa được editor chứng nhận; điều phối viên ghi kết quả tiếp theo vào nhật ký.

## Kiểm định cuối của điều phối viên, 28/09/2026

Bản HTML chốt có SHA-256 `9b0070e616f10406a7e7bea78764b9c0f10988ddb4563648bb3ba9d54e2974c4`. Điều phối viên đã đối chiếu diff sau editor; chỉ các câu chữ, nguồn, mô tả hình và hai sửa CSS được duyệt thay đổi. Không có sửa ngoài phạm vi, không thay công thức, dữ kiện, cạnh, thuật toán hoặc thời lượng.

### Rà lại độc lập sau editor

- `/root/lec04_source_fresh` đã đối chiếu toàn bộ diff công khai, nguồn sách và câu cuối S05-07: M01/M02 đóng; quy mô minh họa đúng MMDS; 664 biểu thức HTML, 518 biểu thức ghi chú và bốn khối giả mã HTML giữ nguyên. Không phát hiện lỗi toán học hoặc nguồn mới. Báo cáo `recheck-math.md`.
- `/root/lec04_flow_review` đọc lại nội dung cả 51 slide, các notes/cụm ghi chú chịu ảnh hưởng, mở bài và kết luận: FL-01/FL-02/E2 đóng. Quy mô lưu trữ nối tới chi phí số vector chủ đề; hình kiến trúc không dùng ký hiệu sớm; kết luận thu hồi đủ ba yêu cầu. Báo cáo `recheck-flow.md`. Không có lỗi mạch còn phải sửa.

### Kết quả kỹ thuật và hiển thị

| Hạng mục | Bằng chứng và kết quả cuối |
|---|---|
| Cấu trúc và nguồn | Trình phân tích HTML/XML độc lập bằng thư viện chuẩn xác nhận 51 mã duy nhất đúng thứ tự storyboard, 51 notes, bảy phần 6/12/8/7/11/4/3, 20 SVG hợp lệ, tài sản và liên kết tồn tại; không ảnh raster, style riêng hoặc fragment. Các dẫn nguồn được sửa đồng bộ với sách. |
| RevealJS | Chụp đủ 51 slide ở 1280×720 và 51 slide ở 390×844; mỗi ảnh đợi đúng `data-slide-id`. Không phát hiện tràn biên, cuộn ngang nội dung, chạm chân trang, công thức lỗi, ảnh hỏng, lỗi JavaScript hoặc HTTP. Chặn mạng ngoài trong lúc kiểm; không có yêu cầu mạng ngoài cho tài sản cốt lõi. |
| Xem trực quan | Reviewer sinh viên đã xem đủ 51 ảnh rộng; điều phối viên xem toàn bộ bản đầu qua bảng ảnh và xem riêng các trang mật độ cao. Sau editor đã xem lại các vùng đổi chữ/hình, gồm S01-04, S03-02, S05-05/07/08. S07-02 có nhãn SVG tối thiểu tương đương 16,36px; nguồn ngắn tương đương 17,28px được reviewer xác nhận đọc được ở khung rộng. |
| Bàn phím deck | Khung rộng: ArrowDown chuyển sang trang dọc thứ hai, ArrowRight chuyển sang phần kế. Chế độ cuộn ở màn hình hẹp: PageDown chuyển từ S01-01 sang S01-02. Chiều rộng tài liệu bằng viewport ở cả hai chế độ. |
| SVG và số học | Cả 20 SVG đã render, có role/title/desc và không có chữ vượt viewBox. Các biến thể G4/G5 có đúng tập cạnh. Các kiểm phân số độc lập của reviewer khớp các vết lặp, nghiệm, hệ cụm thao túng và biên chuỗi. Generator tái tạo đúng 20 hình, không cần mạng. |
| Viewer Bài 04 | Ở 1440×900 và 390×844: 518 công thức không lỗi, 10 hình tải đúng/có alt, 30 đích mục lục hợp lệ, 12 khối gập đóng mặc định và mở/đóng được bằng Enter. Cả 33 vùng cuộn được tiếp cận bằng Tab và cuộn bằng ArrowRight. Không còn cuộn ngang toàn trang. Đường dẫn vượt thư mục và cặp doc/deck khác số bài bị từ chối. |
| Bản in | Mở đủ 12 khối gợi ý/lời giải khi in và phục hồi trạng thái gập sau in. PDF kiểm thử cuối dùng đúng media print, gồm 28 trang A4. Đã xem các trang 4, 9, 15, 24, 25, 27: G4, cụm thao túng, vai trò học phần, hai biến thể hỗ trợ và chuỗi giữ đầy đủ cạnh, khuyên và nhãn. PDF/PNG là bằng chứng tạm, không đưa vào Git. |
| Hồi quy CSS deck | Bài 02 và 03 được kiểm đủ 81/63 slide ở rộng và hẹp. Cỡ chữ, khung nội dung và ảnh không đổi sau selector riêng của Bài 04. Những PNG khác byte chỉ khác tại nút điều hướng và thanh tiến độ do hiệu ứng; không có sai khác ngoài các vùng đó. Không tuyên bố mọi PNG giống byte. |
| Hồi quy CSS viewer | Kiểm trước/sau đủ 14 ghi chú công khai trong index: không phát sinh lỗi công thức hoặc ảnh; tất cả hình co vừa vùng in. Chiều rộng mobile của Bài 04 giảm 396→375px; Bài 09 cũng giảm 489→375px sau cùng sửa bảng, không cần sửa nội dung Bài 09. Các ghi chú còn lại không tăng chiều rộng. |
| Index và phạm vi | Thẻ Bài 4 dẫn đúng deck và viewer; bỏ liên kết thực hành cũ khỏi thẻ và ghi chú. Tệp bài tập/mã thực hành cũ không thuộc lượt kiểm định này và không bị sửa. Không công bố liên kết planning. |

Bộ ảnh narrow đầu tiên bị loại vì RevealJS tự chuyển sang chế độ cuộn, làm ảnh đứng tên trang đích nhưng hiển thị trang trước. Bộ kiểm cuối dùng `scrollIntoView` và đợi đúng mã trước khi chụp. Kiểm PDF ban đầu còn giữ media screen từ lượt đo trước; đã sửa bộ kiểm để xuất đúng media print và xem PDF thật. Lần thử phục hồi khối gập cũng đã loại tác động của việc phát `beforeprint` hai lần. Các lỗi bộ kiểm này không được dùng làm bằng chứng đạt.

Bằng chứng tạm: `/tmp/lec04-implementation/final-renders/report.json`, `final-static.json`, `svg/report.json`, `final-materials/report.json`, `viewer-before/viewer-regression.json`, `viewer-after/viewer-regression.json`, `regression-pixel-analysis.json`. Các kết quả cần lưu lâu dài đã được mô tả trong bảng; các tệp tạm không thuộc sản phẩm Git.

### Đối chiếu tiêu chuẩn và giới hạn

Sáu nhóm tiêu chuẩn đã được đối chiếu với năm báo cáo và bản render: đối tượng năm 2/tiên quyết Bài 03; một luận điểm và kết nối học tập trên từng trang; đặc tả/giả mã/lập luận/biên; ví dụ có trạng thái trung gian; chi phí theo cùng mô hình; SVG mang đúng dữ liệu, chiều cạnh và nhãn. Phần giảng 120 phút và ba bài nguồn 60 phút giữ nguyên. Không còn lỗi chặn bàn giao, nghiêm trọng hoặc trung bình được phát hiện mà chưa xử lý.

Thời lượng là thiết kế, chưa có giảng thử hoặc đo máy chiếu trong lớp. Ở điện thoại, deck giữ nguyên khung nên cần phóng to để đọc bảng/mã; ghi chú web thích nghi theo chiều rộng và có vùng cuộn dùng được bằng bàn phím. Không khẳng định deck điện thoại đọc thuận tiện khi chưa phóng to.

### Codex Slides và tuyến công cụ

Giữ dự án `20260924100856-lecture-04-pagerank-theo-ch-li-n-k-t-r-c-3vgu`. Nhập thủ công 51 PNG render từ RevealJS và 51 notes trích từ HTML nguồn bằng công cụ deterministic. Đọc lại trạng thái dự án xác nhận đủ 51 trang có ảnh, tiêu đề và notes khớp; kiểm hash của 51 ảnh qua endpoint lưu trữ đều trùng PNG cuối. Chromium cục bộ mở canvas và bảng ghi chú, xác nhận nội dung hiển thị; không có lỗi JavaScript trong lượt đối chiếu.

Sau nhập, plugin vẫn giữ workflow outline nên giao diện không hiện ảnh dù 51 trang đã có trạng thái rendered. Đã đọc route PATCH và mã giao diện của plugin, chỉ cập nhật tiêu đề cùng workflow sang deck qua API cục bộ lưu metadata; không khởi chạy generate/render/chat hoặc lời gọi mô hình. Trường status cấp dự án vẫn là draft của luồng cũ; không gán nó thành kết quả một run sinh ảnh. Các nguồn HTML/Markdown và hồ sơ cuối được đưa vào Design Files để đối chiếu.

Phiên này không có công cụ Browser nhúng của Codex. Việc xác minh trực quan trong **in-editor Browser** còn chưa thực hiện; Chromium cục bộ và trạng thái/hash là bằng chứng thay thế, theo ngoại lệ công cụ của AGENTS. Liên kết đúng bề mặt ghi chú: `http://127.0.0.1:4311/project/20260924100856-lecture-04-pagerank-theo-ch-li-n-k-t-r-c-3vgu?slide=51&panel=speaker-notes`. Đã dùng hướng dẫn `codex-slides`, `codex-slides-verification` và `codex-slides-known-errors`; không tuyên bố đã kiểm bằng Browser nhúng.

Toàn bộ tác tử của lượt triển khai dùng cơ chế native với model được chỉ định GPT-6-Astra/xhigh; không gọi OpenRouter, script/API/CLI mô hình và không đọc `.env*`. Bằng chứng mô hình là tham số tạo tác tử; không suy đoán tuyến xác thực. Máy chủ cục bộ của kho chạy `python3 -m reloadserver 8765 --bind ::1`; cổng IPv4 hiện phục vụ kho khác nên được giữ nguyên. URL deck: `http://[::1]:8765/2627-1/lecture-04-pagerank-theo-chu-de-lien-ket-rac-va-hits.html`.

### Phạm vi công bố

Chỉ stage HTML Bài 04, ghi chú, SVG/generator, ba tệp planning, thẻ index và hai CSS đã kiểm. Các thay đổi sẵn có tại AGENTS, tiêu chuẩn, cấu hình và công cụ khác nằm ngoài commit này. Trước công bố đã fetch `origin/main`, xác nhận không lệch lịch sử; không dùng force hoặc viết lại lịch sử. Mã commit và xác nhận push được cung cấp trong bàn giao cuối sau khi Git xác nhận thành công.

## Lượt làm rõ nội dung ngày 29/09/2026 — bàn giao của tác tử soạn

Phạm vi được điều phối viên duyệt: sửa cục bộ cách giải thích trong deck và ba tệp quy trình; giữ dữ kiện, công thức, bảy phần và thời lượng 120 phút giảng + 60 phút bài tập. Đã đọc tiêu chuẩn biên soạn, bản đồ nguồn Bài 04, hồ sơ hiện có và các kỹ năng `no-ai-slop` (Edit và `eval.md`), `quill`, `build-slide-deck-outline`. Phân tích nguồn độc lập và kế hoạch tách trang đã được điều phối viên hợp nhất trước khi soạn. Không tạo dự án Quill.

| Vị trí | Vấn đề và bằng chứng | Quyết định đã thực hiện |
|---|---|---|
| S02-02 | Dòng $v=r^0$ ghép hai vai trò khác nhau | Tách phân phối đích của nhánh dịch chuyển và lựa chọn khởi tạo; nêu $v$ cố định, $r^t$ thay đổi |
| S02-09, S02-09a | Các vector mang chỉ số chủ đề chưa được giải nghĩa trước công thức tổng | Tách trang định nghĩa $j,v^{(j)},r^{(j)},w_j$ khỏi phép chứng minh; giữ cùng $\bar M,\beta$. Bổ sung nguồn MMDS §5.3.4, tr.199 |
| S02-10–11 | Chi phí ghép chưa gắn rõ với thao tác trên ứng viên | Định nghĩa $C,c$; tiền tính và lưu $r^{(j)}$, xác định trọng số tại truy vấn, ghép từng $r_i^*$ từ điểm đã lưu. Tách chi phí ghép khỏi tìm ứng viên, chọn trọng số và sắp xếp |
| S03-04–06 | Hệ số $\beta^2$ và hệ số khuếch đại cần truy nguyên theo luồng điểm | Diễn đạt $x$ đã gồm $\beta$; chỉ rõ hai bước đích → hỗ trợ → đích tạo $\beta^2y$. Phân biệt hệ số $400/111$ của riêng $x$, hạng $(17/37)(m/n)$ và hạng bỏ $1/[n(1+\beta)]$. Chuyển phần tăng 260,36% vào ghi chú |
| S04-01–03, S04-02a | Nguồn của $T$ và các ký hiệu trong phép lặp chưa đủ rõ trên mặt trang | Nêu đánh giá hạt giống ngoài phép lặp, giả định hướng liên kết và độ phủ. Tách bảng ký hiệu khỏi công thức có nhãn ba số hạng. B,D là giả thiết hạt giống đầu vào |
| S04-04–06 | Dấu hiệu và chỉ số tương đối có thể bị diễn giải thành nhãn rác | Thêm bảng dấu theo chiều PageRank → TrustRank; giải thích A,C cùng giảm 20% so với nền riêng. Nêu ưu tiên rà soát phụ thuộc $T$, không tự gán nhãn |
| S05-01–02 | Thuật ngữ hub/authority cần nối với ví dụ danh mục/nội dung | Mỗi trang có hai điểm; nêu vai trò trung tâm/uy tín và quan hệ hỗ trợ lẫn nhau. Phân biệt uy tín theo liên kết HITS với độ tin cậy TrustRank |

Bản HTML hiện có 53 trang, gồm 50 trang giảng và 3 trang bài tập; phân bố 6/13/8/8/11/4/3. Hai mã mới `lec04-s02-09a` và `lec04-s04-02a` giữ các mã trang cũ ổn định. Trong S02, bốn trang S02-03/04/07/08 giảm từ 3 xuống 2,5 phút, S02-09 còn 1 phút, trang mới 2 phút và S02-11 tăng lên 2 phút; tổng vẫn 30 phút. S04-02 còn 2 phút, trang mới 2 phút, S04-03 còn 1 phút; tổng vẫn 18 phút. Không lấy thời gian từ bài tập.

Đã cập nhật trực tiếp hai khối `public-slide` và `public-notes`, tiêu đề và metadata của các phiếu bị tác động; không chỉ thêm phần đính chính. Thuật ngữ và bảng tổng trong outline đã đồng bộ. Hai sơ đồ tổng vector và tiền tính/truy vấn không còn được dùng trên slide sau khi thay bằng bảng/thẻ có ký hiệu tường minh; giữ nguyên các SVG hiện có và mã tái tạo. Không thay CSS chung, index, mã thực hành hoặc tài sản dùng chung.

### Tự kiểm văn phong và mạch suy luận

- `no-ai-slop`, Edit: giữ thuật ngữ học thuật, giả thiết, ký hiệu và kết quả; sửa tối thiểu trong 17 trang. Câu “Không nhân thêm $\beta$ vào $x$” trên mặt S03-04 đã thành “Đóng góp $x$ đã bao gồm hệ số $\beta$”. Tự kiểm theo các nhóm nguyên tắc biên tập, từ rỗng, kiểu diễn đạt và đọc cuối trong `eval.md`: đạt trong phạm vi bản sửa. Không dùng điểm bộ phát hiện AI, suy đoán tác giả hoặc văn phong hội thoại.
- Quill: kiểm đầu vào trước ký hiệu, đầu ra trước chỗ tái sử dụng và các câu nối: $v\to r$; chủ đề riêng → tổng → truy vấn; $T\to\rho\to r-\rho\to s$; danh mục/nội dung → $h,a$ → phép cập nhật. Hai trang mới chỉ tách tải kiến thức, không mở rộng chủ đề.
- Đối chiếu ghi chú tự học §§1.1, 2.2, 2.5, 3.2–3.3, 4.1–4.3, 5.1: giữ cùng giả thiết, dữ kiện và công thức. Không có thay đổi học thuật cần sửa `lecture-note.md`; tệp này được giữ nguyên.

### Kiểm tra đã chạy và giới hạn bàn giao

Tác tử soạn đã chạy ba script do điều phối viên chuẩn bị trong `/tmp/lec04-clarify/`: `audit_plan.py`, `audit_static.py`, `check_math.py`. Kết quả: 53 mã duy nhất, 53 ghi chú diễn giả; thứ tự và tiêu đề khớp storyboard; 7 phần; tổng từng phần 12/30/20/18/30/10/60 phút. Các kiểm tra dữ liệu SVG, đường dẫn tài sản cục bộ và cấu trúc không báo lỗi. Kiểm tra toán xác nhận các vết G4, nghiệm PageRank/TrustRank, Spam Mass, hai vòng HITS, bài tập, công thức cụm thao túng, tính tuyến tính theo chủ đề và các hệ số khuếch đại.

Đây là bằng chứng kiểm tra tĩnh và phép tính. Tác tử soạn chưa xác nhận bản render, tràn khung, hình công thức hay khả năng đọc của lượt sửa này. Bản HTML đã bàn giao điều phối viên để kiểm trực quan và rà độc lập; các kết quả đó được ghi riêng sau khi thực hiện. Không commit hoặc push trong phần việc của tác tử soạn.

Trong quá trình đồng bộ, tác tử soạn đã mã hóa dấu nhỏ hơn thành `&lt;` ở các công thức HTML mới thuộc S04-02, S04-02a và S04-04, rồi tạo lại các khối Markdown tương ứng để giữ đủ điều kiện và dấu. Điều phối viên tiếp nhận các điểm cần rà tiếp: mật độ hai bảng S04-04; mức tường minh của từng phần tử $M_0$ trên mặt S04-02; cách gọi phần điểm nút cụt trước/sau nhân $\beta$ trong ghi chú; phân biệt rõ chi phí tiền tính với dung lượng lưu ở S02-10. Các điểm này chưa được tác tử soạn tự xác nhận qua render và được chuyển sang lượt rà độc lập, chỉnh sửa kế tiếp.

## Năm lượt rà độc lập và chỉnh sửa cuối ngày 29/09/2026

Điều phối viên chỉ định năm tác tử rà độc lập, mỗi tác tử dùng model `gpt-6-astra`. Bảng dưới ghi vai trò và báo cáo thực nhận; tên model là chỉ định của điều phối viên, không phải suy đoán tuyến thực thi. Editor riêng bắt đầu sau khi tác tử soạn và năm tác tử rà hoàn tất. Editor chỉ sửa HTML Bài 04 và ba tệp quy trình; không sửa CSS, SVG, ghi chú tự học, index hoặc mã thực hành.

| Tác tử theo vai trò được giao | Model được chỉ định | Báo cáo và phạm vi | Phát hiện và quyết định |
|---|---|---|---|
| Rà toán học và thuật toán | `gpt-6-astra` | `review-math.md`: nội dung, notes, nguồn và phép tính các cụm sửa cùng trang lân cận; không kiểm render | Giữ mã hóa dấu nhỏ hơn; đưa quy tắc phần tử M0 lên mặt S04-02; sửa lượng bù thành beta nhân tổng điểm nút cụt. Không đổi nghiệm hoặc giả thiết |
| Rà kết nối và mạch viết | `gpt-6-astra` | `review-flow.md`: toàn tuyến 53 trang, notes liên quan, metadata và tác động ghi chú tự học; không kiểm render | S02-10 gọi đúng dung lượng lưu k kết quả; S04-02 gọi tên ma trận liên kết. Giữ thứ tự và thời lượng; không sửa ghi chú tự học |
| Rà học thuật và giảng dạy | `gpt-6-astra` | `review-pedagogy.md`: toàn văn HTML/notes, nhãn SVG, ba ảnh wide S03-05/S04-02/S04-04 | Thêm giới hạn điểm/thứ hạng/nhãn rác; thay bảng dấu bằng đoạn để xử lý nguồn sát chân trang; thay “chứng nhận tin cậy” bằng “điểm tin cậy” trong notes S05-01 |
| Rà từ góc nhìn sinh viên năm 2 | `gpt-6-astra` | `review-student.md`: các cụm sửa và lân cận, mở/kết/bài tập, 16 ảnh wide và hai ảnh narrow | Chấp nhận cùng hai sửa S04-04 và định nghĩa M0. Giữ khung trình chiếu hiện có; khả năng đọc sau sửa cần điều phối viên kiểm lại |
| Rà chuyên gia giải thuật và khoa học dữ liệu | `gpt-6-astra` | `review-expert.md`: S01–S06, nguồn MMDS/Stanford liên quan, số học phân số và thời lượng; không kiểm render | Xử lý định nghĩa M0, giới hạn dấu hiệu và cụm “chứng nhận”. Không phát hiện sai số hoặc thiếu điều kiện làm sai kết quả trong phạm vi đã kiểm |

Các báo cáo đầy đủ được bàn giao trong `/tmp/lec04-clarify/`; bảng này lưu nội dung quyết định bền vững trong kho. Không dùng kết quả ngày 28/09 thay cho năm báo cáo hiện tại.

### Quyết định biên tập và đồng bộ

- S02-10: “Lưu k kết quả” chỉ dung lượng số cần lưu; chi phí tiền tính và mô hình phép toán giữ trong notes.
- S04-02: gọi tên ma trận liên kết theo cột nguồn, nêu giá trị phần tử theo cạnh khi bậc ra dương và bằng 0 trong các trường hợp khác, gồm cột nút cụt. Ghi chú phân biệt tổng điểm nút cụt với lượng điểm bù sau nhân beta. S04-02a ghi phân phối hạt giống bằng nghịch đảo kích thước tập trong T, bằng 0 ngoài T.
- S04-04: giữ nguyên bảng bốn trang và toàn bộ phân số. Thay bảng dấu bằng đoạn diễn giải ba trường hợp; bổ sung giới hạn về thay đổi thứ hạng và nhãn rác ở cả mặt trang và notes. Đây là sửa bố cục nhằm giải quyết phát hiện nguồn chạm chân trang; chưa khẳng định đã đạt qua ảnh sau sửa.
- S04-06: nêu rõ chỉ số lớn được dùng để ưu tiên rà soát, phụ thuộc T và không tự xác định nhãn rác; không thêm ngưỡng hoặc bộ phân loại.
- S05-01: thay hàm ý chứng nhận nội dung bằng điểm tin cậy, giữ phân biệt hai vai trò HITS.
- Mã hóa dấu nhỏ hơn của writer được giữ; Markdown dùng dấu toán thông thường. Các khối public-slide/public-notes của sáu phiếu bị sửa được sinh lại từ HTML; metadata bố cục/luận điểm/giới hạn và bảng thuật ngữ được cập nhật tại chỗ.

### Tự kiểm của editor

Áp dụng `no-ai-slop` ở chế độ Edit sau khi đọc SKILL.md và eval.md: sửa tối thiểu, giữ giả thiết, dữ kiện, ký hiệu và nguồn; loại cụm có hàm ý chứng nhận không phù hợp; dùng câu học thuật trực tiếp, không thêm chỉ dẫn giảng viên. Các nhóm nguyên tắc, từ rỗng, mẫu diễn đạt và đọc cuối của eval đạt trong phạm vi sửa. Bản chỉnh đầy đủ nằm trong HTML và storyboard; danh mục thay đổi nằm ngay trên. Không dùng điểm phát hiện AI hoặc suy đoán tác giả.

Áp dụng Quill để rà tính liên tục, không tạo quill.json: ký hiệu ma trận → ba hạng cập nhật → đối chiếu điểm → chuẩn hóa theo nền → ưu tiên rà soát; điểm tin cậy không trở thành chứng nhận khi chuyển sang HITS. Không đổi thứ tự khái niệm, nguồn, tổng thời lượng hoặc kết quả dùng chung với tài liệu tự học.

### Bằng chứng kiểm tra sau chỉnh của editor

Ba script `audit_static.py`, `audit_plan.py`, `check_math.py` đều PASS sau sửa: 53 mã/53 notes, bảy phần 6/13/8/8/11/4/3, thời lượng 12/30/20/18/30/10/60 phút; phép tính G4, Spam Mass, HITS, bài tập, cụm thao túng, bù nút cụt và ghép chủ đề giữ đúng. Trình phân tích raw HTML không nhận thẻ lạ; KaTeX cục bộ phân tích 819 biểu thức lấy từ văn bản HTML, gồm notes, không có lỗi cú pháp. KaTeX có cảnh báo thiếu thông số ký tự tiếng Việt trong nhãn văn bản; đây không phải bằng chứng về hình hiển thị, cần xem ảnh ở lượt render của điều phối viên.

Các ID thay đổi ở lượt editor: `lec04-s02-10`, `lec04-s04-02`, `lec04-s04-02a`, `lec04-s04-04`, `lec04-s04-06`, `lec04-s05-01`. Chưa chạy render sau sửa, chưa commit/push; bàn giao điều phối viên kiểm hình và rà lại toán/mạch trước công bố.

Rà lại mạch trong `recheck-flow.md` xác nhận nội dung và kết nối đạt; còn ba câu metadata S05-01 mô tả phiên trước. Editor đã đồng bộ Bố cục, Trọng tâm và Ví dụ theo HTML hiện hành: hai điểm được định nghĩa ngay tại S05-01, phân biệt uy tín HITS với độ tin cậy TrustRank; S05-02 diễn giải quan hệ cập nhật. Chỉ sửa metadata, không đổi HTML, thời lượng hoặc nội dung công khai.

## Kiểm định bản làm rõ trước công bố ngày 29/09/2026

### Tác tử và kết luận tái kiểm

Các tác tử được tạo bằng cơ chế gốc với model chỉ định `gpt-6-astra`: `/root/plan_lec04` lập kế hoạch rồi rà mạch; `/root/source_lec04` phân tích nguồn rồi rà toán; `/root/write_lec04` soạn; `/root/review_pedagogy` rà học thuật và giảng dạy; `/root/review_student` rà từ góc nhìn sinh viên; `/root/review_expert` rà chuyên gia; `/root/edit_lec04` chỉnh sửa riêng. Điều phối viên hợp nhất kế hoạch và phân tích trước khi giao soạn, chờ đủ năm báo cáo trước khi giao editor, rồi tự kiểm bản cuối. Không có hai tác tử ghi kho đồng thời; không dùng API/CLI mô hình hoặc đọc tệp môi trường chứa thông tin xác thực.

Tái kiểm toán trong `recheck-math.md` đạt: định nghĩa ma trận, hai phân phối, lượng bù, chi phí và diễn giải điểm đều nhất quán; không còn thẻ HTML lạ do dấu nhỏ hơn. Tái kiểm mạch trong `recheck-flow.md` đạt sau khi đồng bộ ba câu metadata S05-01. Không còn phát hiện cần sửa trong phạm vi hai lượt tái kiểm. Các kết luận này độc lập với kiểm hiển thị bên dưới.

### Kiểm cấu trúc, hiển thị và phạm vi

| Hạng mục | Bằng chứng bản cuối |
|---|---|
| Cấu trúc và thời lượng | 53 trang, 53 notes, bảy phần 6/13/8/8/11/4/3; 50 trang giảng trong 120 phút và ba bài nguồn trong 60 phút. Giữ 51 mã cũ; thêm S02-09a và S04-02a. Các phiếu và khối nội dung công khai khớp HTML. |
| Phép tính và công thức | Kiểm phân số độc lập giữ đúng G4, TrustRank, Spam Mass, HITS, bài tập, công thức khuếch đại và ghép chủ đề, gồm trường hợp có nút cụt. KaTeX phân tích 819 biểu thức gồm notes, không lỗi cú pháp; ảnh cuối xác nhận nhãn tiếng Việt trong công thức đọc được. |
| RevealJS | Chụp đủ 53 trang ở 1280 × 720 và 53 trang ở 390 × 844, đợi đúng mã trang. Không phát hiện tràn biên, cuộn ngang nội dung, chồng chân trang, lỗi KaTeX, ảnh hỏng, JavaScript, HTTP hoặc yêu cầu mạng ngoài cho tài sản cốt lõi. |
| Xem trực quan | Điều phối viên đã xem 16 trang rộng và hai trang hẹp của bản nháp; sau editor xem lại các trang có thay đổi hiển thị S02-10, S04-02/02a/04/06 và ảnh hẹp S04-04. Bảng ký hiệu, công thức ba thành phần và bảng so sánh đều rõ ở khung rộng; nguồn S04-04 đã tách khỏi chân trang. |
| Bàn phím | ArrowDown chuyển trang dọc, ArrowRight chuyển phần; PageDown ở chế độ cuộn chuyển đúng sang S01-02. Chiều rộng tài liệu bằng viewport ở cả hai kích thước. |
| Bảo toàn phạm vi | Ba trang recitation và cấu hình script giống từng byte với bản trước. CSS, SVG, index và lecture-note không đổi. Chỉ HTML Bài 04 và ba tệp planning thuộc lượt sửa. `git diff --check` đạt. |

Bằng chứng tạm của lượt này nằm trong `/tmp/lec04-clarify/`: `final-renders/report.json`, `preservation.json`, các báo cáo rà và phép kiểm tĩnh/toán. Bảng trên lưu kết quả cần thiết trong kho; ảnh và script kiểm thử không đưa vào Git. Giới hạn điện thoại giữ nguyên: deck co theo khung 16:9 nên cần phóng to để đọc bảng và công thức; không khẳng định khả năng đọc thuận tiện ở kích thước thu nhỏ.

Các sửa chỉ làm rõ tám nhóm yêu cầu đã ánh xạ trong bảng quyết định, dựa trên MMDS Chương 5 và nguồn slide đã kiểm. Hai trang bổ sung tách định nghĩa khỏi lập luận hoặc cập nhật, không mở rộng chủ đề. Không vẽ thêm hình và không thay dữ kiện. Đã đối chiếu ghi chú tự học; không có thay đổi giả thiết, ký hiệu chung hoặc kết quả cần sửa tệp đó.

### Đối chiếu Codex Slides và công bố

Dự án `20260924100856-lecture-04-pagerank-theo-ch-li-n-k-t-r-c-3vgu` đã nhận đủ 53 PNG của bản RevealJS cuối và 53 ghi chú. Đọc lại trạng thái xác nhận 53 trang rendered, 53 tiêu đề và ghi chú khớp nguồn. Chromium cục bộ mở từng trang, so hash ảnh tải từ canvas với PNG nguồn: 53/53 khớp; nội dung ghi chú: 53/53 khớp; không lỗi JavaScript. Điều phối viên xem ảnh giao diện của S04-02a, S04-04 và bảng ghi chú trang cuối. Trường trạng thái cấp dự án vẫn là draft của luồng cũ; lượt này chỉ cập nhật dữ liệu xác định, không chạy sinh nội dung hoặc ảnh bằng mô hình.

Phiên không có Browser nhúng của Codex; không tuyên bố đã kiểm trong in-editor Browser. Chromium cục bộ, trạng thái đọc lại và hash là bằng chứng thay thế. Các Design Files hiện hành là HTML cùng `uploaded/outline.md`, `uploaded/storyboard-2.md`, `uploaded/review-log.md`; bản storyboard cũ giữ vai trò lịch sử. Bằng chứng giao diện và đối chiếu nằm tại `/tmp/lec04-clarify/codex-final/report.json`. URL bản xem trước: `http://127.0.0.1:4311/project/20260924100856-lecture-04-pagerank-theo-ch-li-n-k-t-r-c-3vgu?slide=30`.

Phạm vi commit của lượt này chỉ gồm HTML Bài 04 và ba tệp planning. Đã fetch `origin/main` và xác nhận hai phía không có commit lệch trước công bố. Các thay đổi sẵn có của người dùng tại cấu hình, tiêu chuẩn và công cụ giữ ngoài commit. Điều phối viên cung cấp mã commit cùng xác nhận remote trong bàn giao sau khi Git hoàn tất; không dùng force hoặc viết lại lịch sử.

## Duyệt từng trang theo yêu cầu người dùng ngày 01/10/2026

Yêu cầu: duyệt lần lượt từng trang, xác định trang muốn nói gì, đề xuất rồi sửa để tiêu đề ngắn gọn và học thuật, mạch lập luận chặt, khái niệm không xuất hiện đột ngột; commit và push sau mỗi trang.

**Tác tử.** Điều phối viên là phiên Claude Code (Claude Opus 5.5, `claude-opus-5-5`). Hai tác tử chỉ đọc tạo bằng công cụ `Agent`, loại `fork` (kế thừa mô hình điều phối viên): (1) góc nhìn sinh viên năm 2 và phản biện học thuật, giảng dạy, no-ai-slop chế độ Detect; (2) kết nối, mạch viết và độ chính xác toán học. Một tác tử chỉnh sửa loại `fork` sửa tuần tự từng trang; không có hai tác tử ghi đồng thời. Báo cáo tạm nằm ngoài kho trong thư mục scratchpad của phiên.

**Kết quả chung của hai báo cáo.** Tính lại toàn bộ phân số: không có lỗi số học. Các vấn đề xuyên suốt được duyệt: (G1) Bài 03 gọi teleport là “bước nhảy ngẫu nhiên”, Bài 04 dùng “dịch chuyển” không có cầu nối; (G2) Bài 03 dùng $S$ cho ma trận đã bù nút cụt, Bài 04 dùng $\bar M$ và để $S$ cho tập chủ đề; (G3) “điểm cố định”, “tính co” chưa được nối với “phân phối không đổi” của Bài 03; (G4) tên G4 chỉ có trong văn bản thay thế; (G5) chuẩn hóa HITS dùng trước khi định nghĩa; (G6) tập ứng viên $C$ dùng trước khi định nghĩa; (G7) Spam Mass thiếu ý tưởng trước công thức; (G8) cầu nối S03→S04 lệch lập luận MMDS §5.4.3; (G9) liên kết rác và HITS thiếu động cơ ở S01, S05 thiếu câu vào; (G10) một số trang lặp nội dung đã học; (G11) dấu thập phân không thống nhất.

**Quyết định thuật ngữ.** Giữ “dịch chuyển” trong Bài 04 vì thuật ngữ này đã dùng trong ghi chú tự học và các trang sau; nêu cầu nối tại lần đầu: bước nhảy ngẫu nhiên của Bài 03, trong bài này gọi là dịch chuyển (teleport). Giữ $\bar M$ và nêu tương ứng với ma trận $S$ của Bài 03. Nối “điểm cố định” với “phân phối không đổi” của Bài 03 tại lần đầu dùng.

| Trang | Trang muốn nói | Quyết định | Thay đổi |
|---|---|---|---|
| lec04-s01-01 | Tên bài, học phần, học kỳ; ghi chú nêu ba yêu cầu và PageRank Bài 03 là đầu vào. | giữ | Không đổi; hai báo cáo không nêu vấn đề. |
| lec04-s01-02 | Bài gồm bảy phần; người học tính bốn loại điểm, giải thích cụm liên kết rác và chọn phương pháp. | sửa | Giữ tiêu đề và mục lục. Dòng mục tiêu nêu cụ thể đối tượng tính (PageRank theo chủ đề, TrustRank, Spam Mass, HITS), cơ chế cần giải thích và tiêu chí chọn. Ghi chú viết lại thành mạch bốn phương pháp, nối với bước nhảy ngẫu nhiên của Bài 03, không lặp mặt trang. |
| lec04-s01-03 | Cùng truy vấn “jaguar” cần thứ tự trang khác nhau theo chủ đề; PageRank toàn cục chỉ cho một thứ tự, nên cần điểm phụ thuộc chủ đề. | sửa | Tiêu đề “Truy vấn đa nghĩa và ngữ cảnh chủ đề” → “Truy vấn đa nghĩa”. Giữ hai thẻ Động vật/Ô tô; rút gọn dòng dữ liệu–đầu ra; câu giới hạn của PageRank toàn cục thành khối kết luận nêu nhu cầu. Ghi chú viết lại theo MMDS §5.3.1, coi chủ đề là đầu vào, nối sang phương án một vector cho mỗi người dùng. |
| lec04-s01-04 | Mỗi người dùng một vector PageRank toàn web không lưu được ở quy mô web; $k$ vector chủ đề và $k$ trọng số mỗi người dùng thay thế, đổi lại mất một phần độ chính xác. | sửa | Tiêu đề “Giới hạn lưu trữ của xếp hạng cá nhân” → “Chi phí lưu PageRank riêng”. Thêm dòng nêu phương án trực tiếp trước hình để khái niệm không xuất hiện đột ngột; khối kết luận nêu quy mô MMDS, phương án $k$ vector và cái giá về độ chính xác (MMDS §5.3.1). Ghi chú viết lại thành phép so sánh số vector dài, không lặp khối kết luận, nối sang ba nhu cầu. SVG `luu-vector-theo-chu-de.svg`: thêm nhãn chữ “Phương án trực tiếp” trên mũi tên hàng 1, “Phương án theo chủ đề” trên mũi tên hàng 2 và đường kẻ nét đứt ngăn hai phương án, để không dùng vị trí làm tín hiệu duy nhất; giữ nguyên hộp, nhãn và mũi tên cũ; cập nhật `<desc>` và văn bản thay thế trong HTML. |
| lec04-s01-05 | Bài xét ba yêu cầu; mỗi yêu cầu xuất phát từ một hạn chế của PageRank toàn cục và cho điểm một ý nghĩa khác. | sửa | Tiêu đề “Ba mục tiêu của xếp hạng liên kết” → “Ba yêu cầu xếp hạng liên kết”. Bảng đổi thành hai cột “Hạn chế của PageRank toàn cục” / “Yêu cầu đối với điểm”, thêm động cơ cho liên kết rác (MMDS §5.4.1) và hai vai trò (§5.5.1); bỏ cụm “tập trang tin cậy” chưa định nghĩa; thay câu kết tối nghĩa. Ghi chú ánh xạ ba hạn chế sang S02, S03–S04, S05, dùng thuật ngữ “cụm thao túng liên kết (spam farm)” như S03, và nêu HITS không dùng $M_0$. Nguồn ghi rõ §5.3.1, §5.4.1, §5.5.1. |
| lec04-s01-02 (bổ sung) | Như trên. | sửa | Thống nhất thuật ngữ “cụm thao túng liên kết” (như S03, S06 và ghi chú tự học) ở dòng mục tiêu và ghi chú; điều phối viên sửa sau phát hiện của editor tại s01-05. |
| lec04-s01-06 | Ôn tiên quyết Bài 03: phần điểm theo cạnh B→A bằng $\beta r_B/d_B=1/10$, bậc ra lấy tại nguồn, $(M_0)_{AB}=1/2$; đây là nhánh theo liên kết mà S02 giữ nguyên. | sửa | Tiêu đề “Kiểm tra chiều truyền điểm” → “Ôn tập phép truyền điểm” (trang kiểm tiên quyết, không kiểm đầu ra S01). Thêm nhãn “Đồ thị G4” dưới hình, lần đầu đặt tên đồ thị (G4). Ghi chú thêm cầu nối G1: hai nhánh của Bài 03, “bước nhảy ngẫu nhiên” được gọi là dịch chuyển (teleport) trong Bài 04. Từ trang này, tác tử chỉnh sửa bị người dùng dừng; điều phối viên tự sửa từng trang và giao tác tử chỉ đọc rà lại theo từng phần. |
| lec04-s02-01 | PageRank theo chủ đề chỉ đổi nơi đến của bước dịch chuyển: từ mọi trang sang tập chủ đề $S$; cạnh và nhánh theo liên kết giữ nguyên, nên trang ngoài $S$ vẫn có điểm. | sửa | Tiêu đề “Dịch chuyển ưu tiên theo chủ đề” → “Dịch chuyển vào tập chủ đề”. Dòng nhánh dịch chuyển thêm đối chiếu “Bài 03 chọn đều trong $n$ trang”; đổi bố cục 60/40 thành 55/45 để mỗi dòng không quá hai dòng (khắc phục G1: thay đổi so với kiến thức cũ chưa được nêu). Ghi chú đặt tên “tập dịch chuyển” trước khi s02-02 dùng; nêu giả định trực quan MMDS §5.3.2 (trang được trang chủ đề trỏ tới thường cùng chủ đề). |
| lec04-s02-02 | Với $S=\{B,D\}$, phân phối dịch chuyển $v=(0,1/2,0,1/2)^\mathsf T$; phép cập nhật trên G4 là $r^{t+1}=\beta M_0r^t+(1-\beta)v$, mỗi vòng B, D nhận thêm $1/10$. | sửa | Tiêu đề “Tập dịch chuyển trên đồ thị bốn trang” → “Phân phối dịch chuyển trên G4”. Thêm dòng quy tắc cập nhật (G4 không có nút cụt) vì s02-03 dùng hai số hạng $\beta(M_0r^0)_i$, $(1-\beta)v_i$ trước đó chưa được viết. Câu “$v$ cố định, $r^t$ thay đổi” chuyển vào ghi chú cùng đối chiếu với $(1-\beta)u$ của Bài 03. |
| lec04-s02-03 | Chạy tay vòng 1: mỗi trang nhận $1/5$ theo liên kết, chỉ B, D nhận thêm $1/10$; $r^1=(1/5,3/10,1/5,3/10)^\mathsf T$, tổng bằng 1. | sửa | Tiêu đề “Vòng lặp PageRank theo chủ đề thứ nhất” → “Vòng lặp thứ nhất trên G4” (bỏ trùng tên phần, tránh hiểu “chủ đề thứ nhất”). Thêm danh sách cạnh G4 trên dòng dữ kiện vì trang không có hình. Số liệu giữ nguyên. |
| lec04-s02-04 | Vòng 2 và điểm cố định cho thấy B, D được ưu tiên còn A, C ngoài $S$ vẫn có điểm dương; $r^*$ là phân phối không đổi qua phép cập nhật. | sửa | Tiêu đề “Vết lặp và điểm cố định theo chủ đề” → “Vòng thứ hai và điểm cố định”. Thêm dòng định nghĩa $r^*$ (nghiệm của $r=\beta M_0r+(1-\beta)v$, $\sum_ir_i=1$; phân phối không đổi của Bài 03) vì cột $r^*$ trước đó không nêu nguồn gốc (G3). Ghi chú nêu cách giải hệ và thế lại, nối với bài tập s07-01. Tính lại bằng phân số: $r^2$, $r^3$ và $r^*$ đúng. |
| lec04-s02-05 | Đặc tả tổng quát: ba thành phần theo liên kết, bù nút cụt, dịch chuyển theo $v$, cùng đầu vào, đầu ra và trạng thái dừng. | sửa | Tiêu đề “Đặc tả PageRank theo phân phối dịch chuyển” → “Đặc tả PageRank theo chủ đề”. Số hạng bù nút cụt trước đây xuất hiện không có lý do vì G4 không có nút cụt; thay dòng ký hiệu bằng câu “Khi có nút cụt, $\delta^t$ được bù đều theo $u$ như Bài 03; G4 có $\delta^t=0$”. Bỏ khỏi mặt trang câu quy ước cột $M_0$ (đã ôn ở s01-06, còn trong ghi chú). |
| lec04-s02-06 | Giả mã cài một vòng bằng danh sách cạnh: khởi tạo phần bù và dịch chuyển, cộng đóng góp theo từng cạnh từ vector cũ, dừng khi đạt ngưỡng hoặc hết $K$ vòng. | sửa | Tiêu đề “Thuật toán lặp PageRank theo chủ đề” → “Giả mã PageRank theo chủ đề”. Thêm dòng phân biệt `delta` ($\delta^t$, điểm ở nút cụt) với `Delta` ($\|r^{t+1}-r^t\|_1$, dùng để dừng); giữ hai tên vì chúng khớp ký hiệu ở s02-05 và s02-08. Giả mã không đổi. |
| lec04-s02-07 | Thay $u$ bằng $v$ vẫn giữ mỗi $r^t$ là phân phối xác suất, vì $v$ không âm và có tổng 1; bất biến chưa cho hội tụ. | sửa | Tiêu đề “Bảo toàn phân phối điểm” → “Bất biến tổng điểm”. Câu chốt nêu lập luận Bài 03 giữ nguyên và điều kiện mới duy nhất là $v\ge0$, $\sum_iv_i=1$ (G10: tránh trình bày lại kết quả Bài 03 như mệnh đề mới). Bảng và phương trình tổng giữ nguyên. |
| lec04-s02-08 | Phép cập nhật co theo hệ số $\beta$ nên có điểm cố định duy nhất; dừng khi $\Delta\le\tau$ cho cận sai số $\beta\Delta/(1-\beta)$. | sửa | Tiêu đề “Tính co và sai số dừng” → “Hội tụ và cận sai số khi dừng”. Nêu $\bar M$ là ma trận $S$ của Bài 03 và $S$ ở bài này là tập chủ đề (G2). Giải nghĩa “tính co” bằng lời, dẫn bất đẳng thức từ Bài 03 (G3). Thêm bước trung gian “các sai khác sau đó không quá $\beta\Delta,\beta^2\Delta,\ldots$” trước chuỗi. Công thức và số giữ nguyên. |
| lec04-s02-09 | Mỗi chủ đề $j$ có phân phối dịch chuyển $v^{(j)}$ và nghiệm $r^{(j)}$ trên cùng $\bar M$, $\beta$. | sửa | Tiêu đề “Các vector điểm theo chủ đề” → “Ký hiệu cho nhiều chủ đề”. Dòng đầu nêu từ đây $j$ chỉ chủ đề, $i$ chỉ trang (trước đó $j$ chỉ trang nguồn). Bỏ hàng $w_j$ khỏi bảng: trọng số được đưa vào ở trang xử lý truy vấn, nơi nhu cầu kết hợp xuất hiện (G6 và thứ tự cụm). Ghi chú nối với nhu cầu lưu $k$ vector thay vector riêng từng người dùng. Quyết định thứ tự cụm: s02-09 → s02-11 → s02-09a → s02-10. |
| lec04-s02-11 | Quy trình hai giai đoạn: trước truy vấn tính và lưu $k$ vector chủ đề; khi có truy vấn xác định $w_j$, $C$ và ghép điểm đã lưu, không lặp lại PageRank. | sửa, chuyển vị trí | Chuyển lên ngay sau s02-09, trước s02-09a (thứ tự bốn bước MMDS §5.3.3): nhu cầu kết hợp xuất hiện trước định lý kết hợp. Tiêu đề “Sử dụng điểm đã lưu khi có truy vấn” → “Tiền tính và xử lý truy vấn”. Định nghĩa $w_j\ge0$, $\sum_jw_j=1$ và $C$ tại đây (G6). Câu “jaguar” nêu cụ thể vai trò của trọng số. Ghi chú bỏ phép đếm $\Theta(kc)$ (chỉ còn ở s02-10), thêm ba cách xác định chủ đề theo MMDS và câu nối sang chứng minh phép ghép. |
| lec04-s02-09a | Nghiệm PageRank tuyến tính theo $v$: trộn các $v^{(j)}$ theo $w$ thì nghiệm là tổ hợp tương ứng của các $r^{(j)}$; vì vậy phép ghép ở trang trước đúng. | sửa | Tiêu đề “Kết hợp các vector chủ đề” → “Tính tuyến tính theo phân phối dịch chuyển” (gọi tên kết quả). Nay đứng sau s02-11 nên chứng minh trả lời nhu cầu đã nêu. Thêm khối kết luận thu hồi nhu cầu ở s01-04: phép ghép cho đúng PageRank với $v=\sum_jw_jv^{(j)}$, mỗi người dùng chỉ cần $k$ trọng số. Chứng minh giữ nguyên. |
| lec04-s02-10 | Tiền tính $k$ vector cần $O(kK(n+\ell))$ thời gian, $\Theta(kn)$ bộ nhớ lưu; khi có truy vấn, ghép điểm cho $c$ ứng viên cần $\Theta(kc)$. | sửa | Tiêu đề “Chi phí tính và lưu các vector chủ đề” → “Chi phí tiền tính và truy vấn”. Sau khi đổi thứ tự, $C$ và $w_j$ đã có trước trang này (G6). Đoạn văn chứa bốn số đo được thay bằng hai thẻ “Tiền tính” và “Khi có truy vấn” cùng bố cục với s02-11; bảng đếm mỗi vòng giữ nguyên. Ghi chú giữ phép đếm $\Theta((\sum_jK_j)(n+\ell))$ và các trường hợp. |
| lec04-s02-12 | Kiểm tra: tính $r_C^2=13/75$ từ đóng góp của A, D và bác mệnh đề “trang ngoài $S$ luôn có điểm 0”. | sửa | Tiêu đề “Kiểm tra phép cập nhật theo chủ đề” → “Kiểm tra PageRank theo chủ đề”. Câu hỏi giữ nguyên. Ghi chú thêm câu nối ranh giới S02→S03: điểm do cấu trúc liên kết quyết định nên người kiểm soát một phần đồ thị có thể thêm cạnh để làm tăng điểm. |
| lec04-s03-01 | PageRank cộng điểm theo liên kết vào nên người đặt được liên kết có thể làm tăng điểm một trang; S03 định lượng tác động của một cấu trúc đơn giản. | sửa | Tiêu đề “Liên kết rác và điểm xếp hạng” → “Liên kết rác”. Câu mở thêm cơ chế (PageRank cộng điểm theo liên kết vào). Thẻ “Quyền tác động” đổi thành “Thêm liên kết ở trang sở hữu hoặc được phép đăng” (không dùng “cụm” trước định nghĩa). Khối kết luận chung chung thay bằng vấn đề định lượng của phần. Đồng bộ khối công khai trong storyboard với bố cục ba thẻ. |
| lec04-s03-02 | Cụm thao túng đơn giản nhất (Hình 5.16): đích trỏ tới $m$ hỗ trợ, mỗi hỗ trợ chỉ trỏ lại đích, liên kết ngoài chỉ vào đích; đồ thị không có nút cụt. | sửa | Tiêu đề “Cấu trúc cụm thao túng liên kết” → “Cụm thao túng liên kết”. Bỏ cụm “nhóm sở hữu” chưa định nghĩa; ba vùng do hình thể hiện và ghi chú giải thích theo MMDS §5.4.1. Hai câu mô tả cạnh lặp ý được rút thành hai dòng ngắn. Sửa `hinh-5-16-cum-thao-tung.svg`: nhãn “Đóng góp từ ngoài” đè lên tiêu đề vùng giữa, chuyển xuống chân vùng thành “đóng góp từ ngoài vào đích” (SVG dùng chung với ghi chú tự học; chỉ đổi vị trí và chữ thường hóa nhãn). |
| lec04-s03-03 | Mỗi trang hỗ trợ có điểm cố định $p=\beta y/m+b$: phần $\beta y/m$ từ đích và phần dịch chuyển đều $b$. | sửa | Giữ tiêu đề “Điểm của một trang hỗ trợ”. Dòng ký hiệu nêu $y$, $p$ là điểm cố định, nối với khái niệm điểm cố định ở S02 và cho biết đây là phương trình cân bằng. Bỏ câu thừa “Mọi trang hỗ trợ có cùng phương trình trong mô hình này”. |
| lec04-s03-04 | Trang đích nhận ba nguồn: $x$ từ ngoài (đã gồm $\beta$), $\beta mp$ từ các hỗ trợ và $b$ từ dịch chuyển; $y=x+\beta mp+b$. | sửa nhẹ | Giữ tiêu đề “Ba nguồn điểm tại trang đích”, hình và bảng. Bỏ câu cuối “Đóng góp $x$ đã bao gồm hệ số $\beta$” vì lặp dòng định nghĩa $x$ ở đầu trang. |
| lec04-s03-05 | Phần điểm đi đích→hỗ trợ→đích quay về với hệ số $\beta^2$; thế $p$ vào phương trình của đích cho $y=(x+\beta mb+b)/(1-\beta^2)$. | sửa tiêu đề | “Vòng truyền điểm qua các trang hỗ trợ” → “Điểm cố định của trang đích” (cùng thuật ngữ “điểm cố định” với s03-03 và S02): trang có hai bước (trực giác $\beta^2$ rồi nghiệm $y$), tiêu đề gọi kết quả cuối. Đại số tính lại đúng; nội dung giữ nguyên. |
| lec04-s03-06 | Với $\beta=0{,}85$, cụm nhân đóng góp từ ngoài $x$ khoảng $3{,}6$ lần và nhận thêm khoảng $0{,}46\,m/n$ (MMDS Ví dụ 5.11). | sửa | Tiêu đề “Hệ số khuếch đại trong mô hình giản lược” → “Hệ số khuếch đại của cụm”. Dẫn nguồn “MMDS §5.4.2” thay cho “như phép phân tích của sách”. Dấu phẩy thập phân trên mặt trang (G11). Dòng cuối dồn hai ý được thay bằng khối kết luận diễn giải hai hệ số; hạng bị bỏ và cách MMDS gọi “360%” nằm trong ghi chú. $400/111$ và $17/37$ tính lại đúng. |

**Rà lại S01–S02 (tác tử chỉ đọc loại `general-purpose`, kế thừa mô hình điều phối viên).** Độ chính xác đạt: tính lại $r^1$, $r^2$, $r^3$, $r^*$, cận dừng, tính tuyến tính và các chi phí. Một phát hiện nghiêm trọng, một trung bình và các phát hiện nhẹ; xử lý như sau.

| Trang | Phát hiện rà lại | Quyết định | Thay đổi |
|---|---|---|---|
| lec04-s02-12 | (nghiêm trọng) Đáp án hai câu đã hiển thị ở s02-01, s02-04; không kiểm cận dừng hay phép ghép. | sửa | Câu 1 → tính $r_C^3=23/125$ từ $r^2$ (khớp MMDS tr.197); câu 2 → tính $\Delta=\|r^2-r^1\|_1=4/25$ và cận $16/25$. Ghi chú thêm sai số thật $8/175$ và sửa câu nối: điểm do cấu trúc liên kết và phân phối dịch chuyển quyết định. Thẻ storyboard đồng bộ. |
| lec04-s01-06 | (trung bình) Bảng phần ghi đây là trang kiểm tra riêng của S01, mâu thuẫn quyết định “ôn tiên quyết”. | sửa storyboard | Ghi ngoại lệ trong bảng phần: S01 là mở bài, trang này ôn tiên quyết, không có trang kiểm đầu ra riêng. |
| lec04-s02-11, lec04-s02-09a | (trung bình) $r_i^*$ được định nghĩa là tổng ghép trước khi chứng minh, trùng ký hiệu điểm cố định. | sửa | s02-11 dùng $q_i=\sum_jw_jr_i^{(j)}$ (khớp $q$ trong ghi chú s02-09a); s02-09a kết luận “Điểm cố định là duy nhất, nên tổng này bằng $r^*$” và khối kết luận nêu $q_i=r_i^*$. |
| lec04-s01-05 | (nhẹ) Ghi chú lặp câu tổng kết trên mặt trang; câu về HITS chưa phân biệt với PageRank. | sửa | Bỏ vế lặp trong ghi chú; câu HITS thêm “không chia theo bậc ra, rồi chuẩn hóa” (MMDS §5.5.2). |
| lec04-s01-06 | (nhẹ) Nét đứt mang hai nghĩa: tô sáng cạnh dữ liệu B→A ở trang này nhưng chỉ bước không phải cạnh dữ liệu ở s02-01. | sửa SVG | `hinh-5-1-kiem-tra.svg`: cạnh B→A đổi từ nét đứt sang nét đậm; văn bản thay thế cập nhật. Nét đứt từ đây chỉ dùng cho bước không phải cạnh dữ liệu. |
| lec04-s02-01 | (nhẹ) $S$ trên mặt trang chưa được gọi tên. | sửa | “dịch chuyển tới một trang trong $S$” → “dịch chuyển tới tập chủ đề $S$”. |
| lec04-s02-08 | (nhẹ) “thu hẹp khoảng cách ít nhất theo hệ số $\beta$” mơ hồ. | sửa | Đổi thành “Khoảng cách sau cập nhật không vượt $\beta$ lần khoảng cách trước (tính co)”. |
| lec04-s02-09 | (nhẹ) “Vector PageRank hội tụ” dễ đọc thành tính chất của dãy lặp. | sửa | Đổi thành “Điểm cố định PageRank của chủ đề $j$ trên $n$ trang”. |
| lec04-s02-10 | (nhẹ) Đầu cột không khớp ô; đoạn 3 ghi chú lặp mặt trang; nguồn chưa nói phép đếm do bài suy ra. | sửa | Đầu cột “Khối lượng mỗi vòng”; đoạn 3 ghi chú viết lại thành ý mới (bộ nhớ theo số chủ đề, không theo số người dùng; không dựng vector ghép trên $n$ trang); dòng nguồn trên trang và trong ghi chú thêm “phép đếm suy ra từ giả mã” (MMDS không phân tích chi phí này); storyboard đã ghi “Phép đếm từ HT1/HT3”. |
| lec04-s03-07 | Phát hiện cấu trúc cụm bị né bằng vô số biến thể; hướng bền hơn là đổi cách tính điểm dựa trên tập trang tin cậy, dẫn tới TrustRank và Spam Mass. | viết lại | Tiêu đề “Giới hạn của phân tích cấu trúc liên kết” → “Hai hướng chống liên kết rác”. Thân trang theo MMDS §5.4.3: hai thẻ “Phát hiện cấu trúc” (giới hạn: biến thể, nhóm liên kết dày hợp lệ) và “Đổi cách tính điểm” (tập trang đáng tin); khối kết luận nối sang S04 (G8). Bỏ hình $2m$ cạnh nội bộ và câu điều kiện áp dụng (đã có ở s03-03); `hai-nhom-canh-noi-bo.svg` không còn được deck hay ghi chú dùng, giữ tệp, không xóa. |
| lec04-s03-08 | Kiểm tra: sửa phương trình điểm đích thành $y=x+\beta mp+b$ và xác định hạng bị bỏ $1/[n(1+\beta)]$. | sửa | Tiêu đề “Kiểm tra nguồn điểm tại đích” → “Kiểm tra cụm thao túng liên kết”. Dòng dữ kiện lặp toàn bộ giả thiết được rút còn “Mô hình Hình 5.16, không có nút cụt” cùng các ký hiệu cần dùng. Câu hỏi giữ nguyên; đáp án câu 2 không còn hiển thị ở s03-06. |
| lec04-s04-01 | TrustRank là PageRank theo chủ đề với tập dịch chuyển $T$ gồm trang tin cậy, dựa trên giả định trang tin cậy hiếm khi trỏ tới trang rác; $T$ được chọn ngoài thuật toán. | sửa | Tiêu đề “Tập trang tin cậy và TrustRank” → “TrustRank”. Câu chính đặt đầu trang và đặt tên “tập hạt giống (seed set)”. Nêu đủ lý do hai chiều của giả định. Thêm hai cách chọn $T$ theo MMDS §5.4.4 (trang PageRank cao; miền .edu, .gov). Ghi chú thêm lý do của hai cách chọn và ví dụ trang báo có bình luận. |
| lec04-s04-02 → lec04-s04-02a | Phép lặp TrustRank là phép lặp PageRank theo chủ đề với $v=v_T$; không cần thuật toán mới. | gộp | s04-02 (bảng ký hiệu, bốn trong năm ký hiệu đã có ở S02, G10) bị bỏ; nội dung cần thiết gộp vào s04-02a với tiêu đề “Phép lặp TrustRank”. Luận điểm $r\mapsto\rho$, $v\mapsto v_T$ đặt đầu trang; bỏ bảng “nơi nhận điểm”. Ghi chú hợp nhất hai ghi chú cũ. Deck còn 52 trang; S04 còn 7 trang, giữ 18 phút (s04-02a nhận 4 phút). |
| lec04-s04-03 | Trên G4 với $T=\{B,D\}$, TrustRank trùng nghiệm ví dụ chủ đề vì cùng phân phối dịch chuyển; khác biệt nằm ở ý nghĩa của tập. | sửa | Tiêu đề “TrustRank trên đồ thị bốn trang” → “TrustRank trên G4”. Khối kết luận bỏ vế “B và D là hạt giống giả thiết” (lặp dòng dữ kiện), nêu rõ cùng phép tính, ý nghĩa tập đổi từ chủ đề sang độ tin cậy. |
| lec04-s04-03 (bổ sung) | Như trên. | sửa bố cục | Bản commit trước làm trang tràn khung (763/720 px); gộp $v_T$ vào dòng dữ kiện, bỏ vế “G4 giữ nguyên tám cạnh” (tên G4 đã có ở tiêu đề), rút khối kết luận còn một dòng. |
| lec04-s04-04 | So với PageRank nền cùng $\beta$, TrustRank làm A, C giảm điểm và B, D tăng điểm; hiệu $r_i-\rho_i$ ước lượng phần điểm không đến từ tập tin cậy. | sửa | Tiêu đề “So sánh PageRank và TrustRank” → “Hiệu giữa PageRank và TrustRank”. Dòng mở nêu ý tưởng MMDS §5.4.5 trước bảng (trước đó cột hiệu xuất hiện không có nhu cầu). Câu diễn giải dấu trừu tượng thay bằng kết quả cụ thể trên G4; câu về thứ hạng và nhãn rác đã có trong ghi chú. PageRank nền $(9/28,19/84,19/84,19/84)$ tính lại đúng. |
| lec04-s04-05 | Spam Mass $s_i=(r_i-\rho_i)/r_i$ là tỷ lệ của PageRank không được tập tin cậy giải thích; gần 1 gợi ý rác, âm hoặc nhỏ thì có lẽ không. | sửa | Tiêu đề “Định nghĩa và giá trị Spam Mass” → “Chỉ số Spam Mass”. Ý tưởng đứng trước công thức (G7). Câu chốt dùng cách đọc của MMDS §5.4.5 và đọc kết quả A, C. Ghi chú thêm “không phải xác suất” và đối chiếu với Ví dụ 5.12 (MMDS dùng PageRank không dịch chuyển, $s_A\approx0{,}229$). Bảng giữ nguyên, tính lại đúng. |
| lec04-s04-06 | Tính Spam Mass rẻ (hai phép lặp thưa và $\Theta(n)$ phép tính); chi phí chính và độ phủ nằm ở việc chọn tập tin cậy. | sửa | Tiêu đề “Độ phủ hạt giống và chi phí đánh giá” → “Chi phí và độ phủ tập tin cậy”. Dòng mở dùng ví dụ độ phủ của MMDS §5.4.4. Câu chốt nêu cách dùng chỉ số theo MMDS §5.4.5, nối với hướng “đổi cách tính điểm” ở s03-07; bỏ câu lặp s04-05. Ghi chú bỏ câu “Sau khi có $r$ và $\rho$, mỗi trang cần…” bị lặp. |
| lec04-s04-07 | Kiểm tra: tính Spam Mass từ dữ kiện sách và nhận ra chỉ số phụ thuộc cách tính PageRank nền; $s_A=1/5$ không đủ kết luận A là rác. | sửa | Tiêu đề “Kiểm tra cách diễn giải Spam Mass” → “Kiểm tra Spam Mass”. Câu 1 cũ có đáp án hiển thị ở s04-05; thay bằng tính $s_C=13/70$ từ dữ kiện MMDS Ví dụ 5.12 (khớp Hình 5.17) và giải thích chênh lệch với $1/5$. Câu 2 đổi sang dạng yêu cầu. Ghi chú cập nhật lời giải, giữ câu nối sang HITS. |
| lec04-s05-01 | Một mức quan trọng không phân biệt trang dẫn tới thông tin (trung tâm) với trang cung cấp thông tin (uy tín); HITS gán mỗi trang hai điểm $h_i$, $a_i$. | sửa | Tiêu đề “Hai vai trò trong mạng học phần” → “Trang trung tâm và trang uy tín”. Câu mở nối từ S04 và nêu giới hạn “một mức quan trọng” của PageRank, TrustRank (G9, MMDS §5.5.1). Định nghĩa hai vai trò bằng một câu; câu so sánh uy tín HITS với độ tin cậy TrustRank chuyển vào ghi chú. |
| lec04-s05-02 | Hai điểm định nghĩa lẫn nhau: $\tilde a_j=\sum_{i\to j}h_i$, $\tilde h_i=\sum_{i\to j}a_j$, chia cho thành phần lớn nhất sau mỗi bước; HITS không cần dịch chuyển dù G5 có nút cụt. | sửa | Tiêu đề “Điểm trung tâm và điểm uy tín” → “Định nghĩa tương hỗ của hai điểm”. Hai công thức cộng và quy tắc chuẩn hóa (cùng lý do “tăng không giới hạn” của MMDS §5.5.2) được đưa lên trước vết chạy (G5). Thêm ý E là nút cụt nhưng không cần dịch chuyển (MMDS Ví dụ 5.14); ghi chú thêm phương án chuẩn hóa tổng bằng 1 của sách. |
| lec04-s05-03 | Chạy tay bước uy tín đầu: B, C, D có uy tín thô lớn nhất bằng 2; chuẩn hóa cho $a^1=(1/2,1,1,1,1/2)^\mathsf T$. | sửa | Tiêu đề “Lượt cập nhật uy tín thứ nhất” → “Bước uy tín thứ nhất”. Câu cuối dẫn lại quy tắc cộng và chuẩn hóa vừa nêu ở s05-02 thay cho thao tác “chia toàn vector cho 2” chưa có lý do. Số liệu giữ nguyên. |
| lec04-s05-04 | Bước trung tâm dùng $a^1$ vừa tính: A cao nhất, E bằng 0; $h^1=(1,1/2,1/6,2/3,0)^\mathsf T$. | sửa | Tiêu đề “Lượt cập nhật trung tâm thứ nhất” → “Bước trung tâm thứ nhất”. Câu cuối nêu trước việc dùng $a^1$ rồi mới chuẩn hóa. Số liệu giữ nguyên. |
| lec04-s05-05 | Vòng 2: uy tín chuẩn hóa theo $5/3$, trung tâm theo $29/10$; trung tâm của C và uy tín của E giảm dần. | sửa | Tiêu đề “Vòng lặp HITS thứ hai” → “Vòng thứ hai trên G5”. Câu chốt “Hai vector thay đổi qua mỗi vòng” thay bằng điều quan sát được trên bảng; ghi chú giữ lưu ý đây là quan sát, không phải chứng minh. Số liệu tính lại đúng. |
| lec04-s05-06 | Viết HITS bằng ma trận: $\tilde a=L^\mathsf Th$, $\tilde h=La$; $L$ có hàng là nguồn và giá trị 1, khác $M_0$ chia theo bậc ra. | giữ | Tiêu đề và nội dung đạt; hai báo cáo không nêu vấn đề cần sửa. Đối chiếu $L$ với Hình 5.19: khớp. |
| lec04-s05-07 | Chuẩn hóa $N(q)=q/\max_iq_i$ giữ tỷ lệ và thứ hạng; điểm HITS không phải phân phối; đồ thị không cạnh làm chuẩn hóa không xác định. | sửa nhẹ | Giữ tiêu đề và vị trí (quy tắc đã nêu ở s05-02, G5). Câu mở nối với các phép chia đã dùng trong vết chạy. |
| lec04-s05-08 | Giả mã HITS: cập nhật uy tín rồi trung tâm, chuẩn hóa sau mỗi phép nhân, dừng theo thay đổi lớn nhất của hai vector. | sửa | Tiêu đề “Thuật toán HITS với cập nhật luân phiên” → “Thuật toán HITS”. Ghi chú thêm câu giải thích khởi tạo `a` toàn 1 chỉ phục vụ phép đo thay đổi ở vòng đầu. Giả mã giữ nguyên. |
| lec04-s05-09 | Ở điểm ổn định, $h$ là vector riêng của $LL^\mathsf T$ và $a$ là vector riêng của $L^\mathsf TL$; giới hạn duy nhất cần trị riêng lớn nhất có một hướng riêng. | viết lại | Tiêu đề “Điểm ổn định và giới hạn của HITS” → “Điểm ổn định của HITS”. Bỏ câu mở và hình đóng góp theo cạnh (thuộc cơ chế, đã có ở s05-02, s05-06); `dong-gop-hits.svg` không còn được dùng, giữ tệp. Định nghĩa ký hiệu $\propto$; khối kết luận gọi tên vector riêng và điều kiện giới hạn duy nhất. Ghi chú đổi số thập phân sang dấu phẩy. |

**Rà lại S03–S04 (tác tử chỉ đọc loại `general-purpose`, kế thừa mô hình điều phối viên).** Độ chính xác đạt: tính lại $p$, $y$, hạng bị bỏ, $400/111$, $17/37$, TrustRank, PageRank nền, hiệu, Spam Mass, $s_C=13/70$; gán nguồn MMDS §5.4.3–5.4.5 đúng. Hai phát hiện nghiêm trọng (đáp án đã hiển thị ở s03-08, s04-07) và các phát hiện trung bình, nhẹ; xử lý như sau.

| Trang | Phát hiện rà lại | Quyết định | Thay đổi |
|---|---|---|---|
| lec04-s03-07 | (trung bình) “nhóm liên kết dày cũng có thể hợp lệ” không có trong MMDS §5.4.3; phiếu storyboard còn trường của bản cũ; bảng ánh xạ SVG còn hình đã bỏ. | sửa | Thẻ “Phát hiện cấu trúc” chỉ giữ giới hạn theo nguồn (biến thể gần như không giới hạn); bỏ câu tương ứng trong ghi chú. Viết lại các trường phiếu theo hai hướng của §5.4.3; bảng ánh xạ SVG ghi `hai-nhom-canh-noi-bo.svg` và `dong-gop-hits.svg` không còn được tham chiếu. |
| lec04-s03-08 | (nghiêm trọng) Đáp án hai câu đã hiển thị ở s03-04, s03-05, s03-06; dẫn nhập gợi sẵn “$x$ đã gồm $\beta$”. | sửa | Câu 1: vận dụng công thức xấp xỉ với $\beta=0{,}9$ (hệ số $100/19$ và $9/19$) và so với $\beta=0{,}85$. Câu 2: xác định phương trình phải đổi khi hỗ trợ nhận cạnh từ ngoài cụm ($p=\beta y/m+x'+b$). Dẫn nhập chỉ còn tên mô hình. Ghi chú có lời giải và lỗi thường gặp. Phiếu storyboard đồng bộ. |
| lec04-s04-01 | (trung bình) Cầu nối S03→S04 bị trang kiểm tra s03-08 chen giữa; s04-01 mở thẳng bằng định nghĩa. Ý độ phủ nên nằm cùng cách chọn hạt giống. | sửa ghi chú | Câu đầu ghi chú nối TrustRank với hướng “đổi cách tính điểm” của s03-07. Ví dụ độ phủ .edu (MMDS §5.4.4) chuyển từ mặt s04-06 vào ghi chú trang này, cạnh hai cách chọn hạt giống. |
| lec04-s04-02a | (nhẹ) Dòng định nghĩa $\rho_i^t$, $\delta_\rho^t$ nằm sau phương trình; $u$ không được nhắc; ghi chú lặp câu mở và câu rào đón. | sửa | Đưa dòng ký hiệu lên trước phương trình, thêm “$u$ đều trên $n$ trang”. Ghi chú bỏ câu lặp mặt trang và câu rào đón “không chứng nhận độ tin cậy tuyệt đối” (giữ ý này một lần ở s04-05). |
| lec04-s04-03 | (trung bình) Câu rào đón lặp trong ghi chú S04. | sửa ghi chú | Bỏ câu “không xác nhận hoặc bác bỏ riêng lẻ tính tin cậy”. |
| lec04-s04-04 | (nhẹ) Ghi chú dùng “$\beta=0.8$” (dấu chấm), lặp diễn giải dấu đã có trên mặt trang và câu rào đón. | sửa ghi chú | Đổi thành $\beta=4/5$; bỏ các câu diễn giải dấu lặp và câu “không xác định thứ hạng hoặc nhãn rác”. |
| lec04-s04-05 | (nhẹ) Định nghĩa “tỷ lệ” chưa nói giá trị có thể âm; (liên quan nghiêm trọng ở s04-07) câu “A, C … gần 0 hơn 1” là đáp án câu hỏi kiểm tra. | sửa | Câu chốt nêu $s_i<0$ khi $\rho_i>r_i$ và cách đọc của MMDS §5.4.5; bỏ kết luận về A, C khỏi mặt trang (để câu hỏi ở s04-07 đòi vận dụng). |
| lec04-s04-06 | (trung bình) Ba luận điểm trên một trang; (nhẹ) ghi chú có mệnh đề suy luận ngoài MMDS và câu rào đón lặp. | sửa | Tiêu đề → “Chi phí tính Spam Mass”; dòng độ phủ .edu chuyển vào ghi chú s04-01; trang còn bảng chi phí và cách dùng $s_i$. Ghi chú bỏ câu “Điểm tin cậy thấp có thể phản ánh khoảng cách liên kết…” và câu “chỉ số không tự xác định nhãn rác”. |
| lec04-s04-07 | (nghiêm trọng) Câu 2 có đáp án trên mặt s04-05; (trung bình) dẫn nhập “PageRank không dịch chuyển” trả lời sẵn nửa sau câu 1 và “trang trước” chỉ sai trang. | sửa | Bỏ kết luận về A, C khỏi s04-05; dẫn nhập ghi nguồn số liệu (Ví dụ 5.2) thay cho tính chất của nó; câu 1 yêu cầu chỉ ra đại lượng làm $s_C$ khác $1/5$ và gọi đúng trang “Chỉ số Spam Mass”. Thẻ nhiệm vụ trong storyboard đồng bộ với câu hỏi mới. |
| storyboard | (nhẹ) Số đếm cũ: đầu tệp ghi 53 trang, mục S04 ghi 8 slide. | sửa | Cập nhật thành 52 trang (49 giảng, 3 bài tập) và 7 slide cho S04. Các mục lịch sử ngày 28–29/09 giữ nguyên số đếm của thời điểm đó. |
| lec04-s03-04 | (nhẹ) Ghi chú lặp số hạng $b$ đã có trên mặt trang. | sửa ghi chú | Bỏ câu “Phương trình đầy đủ còn có $b$ tại đích”; giữ ý ba số hạng thuộc cùng điểm cố định. Các câu lặp nhẹ còn lại trong ghi chú s04-05 (phép chia tại A) được giữ vì nêu bước tính chi tiết. |
| lec04-s05-10 | Mỗi vòng HITS duyệt cạnh hai lần: $\Theta(n+\ell)$ thời gian, $\Theta(n)$ bộ nhớ phụ; không dựng $LL^\mathsf T$. | sửa | Tiêu đề “Chi phí HITS trên đồ thị thưa” → “Chi phí HITS”. Bỏ vế “Hai lượt cạnh đáp ứng nhu cầu tính hai vector trên đồ thị lớn” (không mang thông tin). Bảng đếm giữ nguyên. |
| lec04-s05-11 | Kiểm tra: tính một bước uy tín mới, bác cách chia bậc ra, giải thích uy tín dương của nút cụt. | sửa | Tiêu đề “Kiểm tra một vòng HITS” → “Kiểm tra HITS”. Câu 1 và 3 cũ hỏi $h_B^1$, $h_E^1$ đã hiện ở s05-04; thay bằng tính $\tilde a_D=41/29$, $a_D^3=41/49$ và $a_E^3=1/49$ từ $h^2$ (tính lại bằng phân số). Câu 2 giữ ý không chia bậc ra. Hình đổi sang G5 không tô nét đứt; `hinh-5-18-kiem-tra.svg` không còn được tham chiếu. |
| lec04-s06-01 | Bốn phương pháp cho bốn loại đầu ra và cần các thông tin bổ sung khác nhau; uy tín HITS khác độ tin cậy TrustRank. | sửa nhẹ | Tiêu đề “Đối chiếu ý nghĩa các điểm xếp hạng” → “Ý nghĩa của các điểm xếp hạng”. Cột “Thông tin quyết định” → “Thông tin bổ sung cần có”. |
| lec04-s06-02 | Thu hồi ba tình huống mở bài và chọn phương pháp kèm điều kiện áp dụng; cùng bậc chi phí mỗi vòng không bảo đảm cùng thời gian. | sửa tiêu đề | “Lựa chọn phương pháp theo yêu cầu dữ liệu” → “Chọn phương pháp xếp hạng”. Nội dung giữ nguyên. |
| lec04-s06-03 | Kiểm tra: đổi tập dịch chuyển chỉ đổi $v$ (và khởi tạo theo $v$), giữ $M_0$, $\beta$; cùng bậc chi phí mỗi vòng không suy ra cùng thời gian chạy. | sửa | Tiêu đề “Tự kiểm về mô hình và chi phí” → “Câu hỏi về mô hình và chi phí”. Câu 1 đổi tập dịch chuyển từ {A} sang {C} để không trùng dữ kiện Bài tập 5.3.1(a); ghi chú đổi $v$ tương ứng thành $(0,0,1,0)^\mathsf T$. |
| lec04-s06-04 | Kiểm tra tổng hợp: kết hợp cụm thao túng với TrustRank, đánh giá cách xử lý Spam Mass âm, chọn HITS cho hai vai trò. | sửa | Tiêu đề “Kiểm tra tổng hợp các phương pháp” → “Câu hỏi so sánh các phương pháp”. Câu 3 cũ (lặp s03-08) thay bằng TrustRank của cụm không có trang trong $T$: $p=\beta y/m$, $y=x_\rho/(1-\beta^2)$, mất số hạng $m/n$ (suy ra từ phương trình S03 với $b=0$). Câu 4 bỏ số liệu lặp s04-05, giữ yêu cầu đánh giá việc cắt giá trị âm. Câu 5 bỏ cụm “mạng học phần”. Thẻ storyboard đồng bộ. |
| lec04-s07-01 | Bài tập 5.3.1(a, b): PageRank theo chủ đề trên G4 với tập {A} và {A, C}. | sửa nhẹ | Giữ tiêu đề, dữ kiện và lời giải ($r=(3/7,4/21,4/21,4/21)$; $(27/70,6/35,19/70,6/35)$, tính lại đúng). Dòng sản phẩm tách “tổng 1/điểm cố định” thành hai phép kiểm. |
| lec04-s07-02 | Bài tập 5.4.1(a, c): phân tích lại cụm khi hỗ trợ chỉ có khuyên, hoặc có khuyên và cạnh về đích. | sửa nhẹ | Tiêu đề “Bài tập cấu trúc liên kết hỗ trợ” → “Bài tập biến thể cụm thao túng”. Dòng giả thiết rút còn phần khác với Hình 5.16. Lời giải (a) $y\approx x$; (c) $y=[(2-\beta)(x+b)+\beta mb]/[(1-\beta)(2+\beta)]$ giữ nguyên. |
| lec04-s07-03 | Bài tập 5.5.2: điểm HITS giới hạn trên chuỗi có khuyên, với biên $n=1$, $n=2$. | giữ | Tiêu đề, dữ kiện và lời giải đạt; hai báo cáo không nêu vấn đề. Quy nạp $h^t$, $a^t$ và giới hạn $h^*=(1,0,\ldots,0)^\mathsf T$, $a^*=(1,1,0,\ldots,0)^\mathsf T$ kiểm lại đúng. |
| outline | Đồng bộ cấu trúc sau lượt duyệt. | sửa | Bảng phần ghi S04 có 7 trang; thêm mục “Duyệt từng trang ngày 01/10/2026” tóm tắt thứ tự mới ở S02, cầu nối S03→S04, gộp S04-02, thuật ngữ với Bài 03, các câu hỏi kiểm tra đã đổi và tác động tới ghi chú tự học. |

**Rà lại S05–S07 và toàn deck (tác tử chỉ đọc loại `general-purpose`, kế thừa mô hình điều phối viên).** Độ chính xác đạt (vết G5, $a^3$, phổ $LL^\mathsf T$, chi phí, ba bài tập). 52 tiêu đề đạt; mục lục khớp 7 phần; không còn mã trang nội bộ. Hai phát hiện nghiêm trọng (đáp án s06-03 câu 2 và s06-04 câu 5 hiển thị ở s06-02) và các phát hiện trung bình, nhẹ; xử lý như sau.

| Trang | Phát hiện rà lại | Quyết định | Thay đổi |
|---|---|---|---|
| lec04-s06-02 | (nghiêm trọng, liên quan s06-03) Câu “Cùng bậc chi phí mỗi vòng không bảo đảm cùng số vòng hoặc cùng thời gian thực” là đáp án câu 2 của s06-03. | sửa | Mặt trang chỉ giữ “mỗi vòng tuyến tính theo $n+\ell$”; ý về số vòng và thời gian thực nằm trong ghi chú. |
| lec04-s06-04 | (nghiêm trọng) Câu 5 có đáp án ở dòng 3 bảng s06-02; (trung bình) câu 3 thiếu giả thiết không có nút cụt (phần bù $\beta\delta_\rho u$ làm $p\ne\beta y/m$). | sửa | Câu 5 đổi thành tính $a^1$ trên G4 và so với PageRank nền (đáp án $a^1=(1,1,1,1)^\mathsf T$, giải thích vai trò của việc chia theo bậc ra). Câu 3 thêm “đồ thị không có nút cụt”. Ghi chú và thẻ storyboard đồng bộ. |
| lec04-s05-11 | (trung bình) Câu 2 có đáp án ở câu chốt s05-06 (“không chia bậc ra”); các trường phiếu storyboard mô tả bản cũ. | sửa | Câu 2 đổi thành tính lại $\tilde a_D$ khi chia theo bậc ra ($47/87$, khác $41/29$) và nêu định nghĩa bị thay. Cập nhật các trường đầu vào, bố cục, trọng tâm, lý do và đáp án trong phiếu. |
| lec04-s05-02 | (nhẹ) “tăng không giới hạn” mạnh hơn nguồn (MMDS: “typically grow beyond bounds”). | sửa | Đổi thành “thường tăng không giới hạn”. |
| lec04-s05-08 | (trung bình) Điều kiện trước “ít nhất một cạnh” mâu thuẫn với câu đầu ra nói đồ thị không cạnh trả trạng thái không xác định; giả mã không có nhánh đó. | sửa | Câu đầu ra: “Đồ thị không cạnh nằm ngoài điều kiện trước vì $N(0)$ không xác định.” Tên `tau` trong giả mã giữ như giả mã PageRank ở S02 (tên ASCII của $\tau$). |
| lec04-s05-07 | (nhẹ) Câu cuối ghi chú lặp trường hợp đồ thị không cạnh trên mặt trang. | sửa ghi chú | Bỏ câu lặp. |
| lec04-s05-01 | (nhẹ) Vế “ví dụ nhỏ cho phép kiểm từng phép cập nhật” mang tính siêu văn bản. | sửa ghi chú | Bỏ vế này. |
| lec04-s06-01 | (nhẹ) Ô “Thông tin bổ sung cần có” của HITS ghi cơ chế; câu cuối ghi chú lặp câu chốt. | sửa | Ô HITS → “Không cần; chỉ dùng cấu trúc liên kết”; bỏ câu lặp trong ghi chú. |
| lec04-s07-01 | (nhẹ) “$\beta=0.8$” dùng dấu chấm thập phân; khối công khai trong storyboard khác HTML. | sửa | Đổi thành $\beta=0{,}8$; đồng bộ khối công khai. |
| lec04-s07-03 | (nhẹ) Thiếu dòng nguồn trên mặt trang; thẻ storyboard ghi nhầm “Slide kiểm tra riêng của phần”. | sửa | Thêm dòng nguồn MMDS Bài 5.5.2 như s07-01, s07-02; sửa thẻ thành “Bài tập nguồn”. |
| lec04-s05-06 (storyboard) | (nhẹ) Khối công khai dùng `pmatrix` không nhãn, gộp công thức; khác HTML. | sửa storyboard | Chép lại khối công khai theo HTML (ma trận có nhãn A–E, hai công thức, bảng đối chiếu). |
| lec04-s07-01…03 (ghi chú) | Báo riêng: ghi chú ba trang bài tập có “Thời lượng dự kiến: 20 phút”; AGENTS.md vừa yêu cầu ghi thời lượng bài tập “trong storyboard và ghi chú” vừa cấm thời lượng trong ghi chú diễn giả. | giữ | Giữ theo quy định riêng cho phần bài tập (mục “Đối tượng và thời lượng”), là quy định cụ thể hơn; thời lượng không hiển thị trên mặt trang. Nêu điểm mâu thuẫn để người dùng quyết định nếu muốn bỏ. |

### Kiểm định cuối lượt duyệt từng trang, 01/10/2026

| Hạng mục | Kết quả |
|---|---|
| Cấu trúc | 52 trang (49 giảng, 3 bài tập), bảy phần 6/13/8/7/11/4/3; mục lục s01-02 khớp bảy phần; điều hướng phím mũi tên đúng. |
| Hiển thị | Playwright Chromium chụp đủ 52 trang ở 1600 × 900 và 390 × 844: không tràn khung, không cuộn ngang, không lỗi KaTeX, không lỗi console; cỡ chữ nhỏ nhất 18 px. Điều phối viên xem ảnh các trang đã sửa. Ảnh lưu ngoài kho. |
| Mã nội bộ | `s0x-yy` chỉ còn trong `id` và `data-slide-id`; không có trên mặt trang hay ghi chú. |
| Rà lại | Ba lượt rà chỉ đọc (S01–S02, S03–S04, S05–S07 và toàn deck); mọi phát hiện nghiêm trọng và trung bình đã xử lý, phát hiện nhẹ không áp dụng có lý do trong bảng trên. Phép tính được tính lại bằng phân số. |
| Phạm vi tệp | Chỉ HTML Bài 04, ba tệp planning, `luu-vector-theo-chu-de.svg`, `hinh-5-16-cum-thao-tung.svg`, `hinh-5-1-kiem-tra.svg`. CSS, index và `lecture-note.md` không đổi. `hai-nhom-canh-noi-bo.svg`, `dong-gop-hits.svg`, `hinh-5-18-kiem-tra.svg` không còn được deck tham chiếu, giữ trong kho. |
| Ghi chú tự học | Ký hiệu và thứ tự khái niệm tương thích; chưa có câu nối “bước nhảy ngẫu nhiên” của Bài 03 và các câu hỏi kiểm tra mới chỉ có trong deck. Cần một lượt sửa ghi chú riêng nếu muốn đồng bộ. |
| Giới hạn | Từ s01-06, các trang được điều phối viên sửa trực tiếp sau khi tác tử chỉnh sửa bị người dùng dừng; bù lại bằng ba lượt rà lại độc lập theo phần. Không chạy lại đủ năm vai rà độc lập cho toàn deck. |

## Bổ sung trang tiêu đề mạch 2026-10-14

Căn cứ: `AGENTS.md` mục "Trang tiêu đề mạch" và hai gạch đầu dòng về mạch mở đầu, mạch kết luận trong "Mẫu RevealJS bắt buộc"; yêu cầu người dùng 2026-10-14 bổ sung trang tiêu đề mạch cho các bài đã phát hành theo từng đợt có nhật ký. Đợt 1 gồm Bài 01–05; một tác tử soạn duy nhất ghi tệp (Claude Opus 5.5; loại tác tử và effort do điều phối ghi theo lệnh gọi Agent); không commit.

Trang thêm (6), mỗi trang là `<section>` trong đầu tiên của section ngoài, `class="strand-title"`, `id="mach-N"`:

| N | Mã | Tên mạch | Dòng dẫn |
|---:|---|---|---|
| 2 | lec04-s02-00 | PageRank theo chủ đề | Muốn ưu tiên trang thuộc một chủ đề, phải đổi nơi đến của bước dịch chuyển mà giữ nguyên phép lặp. |
| 3 | lec04-s03-00 | Cơ chế liên kết rác | Muốn biết liên kết rác làm tăng điểm đến đâu, phải tính điểm cố định của trang đích trong một cụm thao túng. |
| 4 | lec04-s04-00 | TrustRank và Spam Mass | Muốn tìm trang có điểm do liên kết rác, phải so PageRank với điểm lan từ tập trang tin cậy. |
| 5 | lec04-s05-00 | HITS | Muốn phân biệt trang dẫn đường với trang cung cấp thông tin, phải gán mỗi trang hai điểm định nghĩa lẫn nhau. |
| 6 | lec04-s06-00 | So sánh các phương pháp xếp hạng | Muốn chọn phương pháp xếp hạng, phải đối chiếu đầu ra, thông tin bổ sung và chi phí của từng phương pháp. |
| 7 | lec04-s07-00 | Bài tập | Muốn kiểm các phương trình đã học, phải giải lại chúng trên dữ liệu và biến thể của giáo trình. |

Dòng dẫn 20–23 âm tiết; từ khóa 3–5 cụm; ghi chú diễn giả 82–90 âm tiết, viết từ nội dung các trang trong mạch. Số trang 52 → 58. Trang nội dung đầu mạch (Dịch chuyển vào tập chủ đề, Liên kết rác, TrustRank, Trang trung tâm và trang uy tín, Ý nghĩa của các điểm xếp hạng, Bài tập PageRank theo chủ đề) đều là trang nội dung, không phải trang tiêu đề phần một dòng, và tiêu đề khác tên mạch; giữ nguyên.

Trang Nội dung: lec04-s01-02 "Nội dung và mục tiêu học tập" đã là danh sách đánh số 1–7, tên trùng từng chữ với tên mạch; không sửa. Mặt trang khoảng 71 âm tiết, dưới trần 80.

Cố ý chưa làm (việc của đợt sau): mạch mở đầu đầy đủ (Tiên quyết và quy ước, Vấn đề trung tâm, câu luận đề trên trang bìa); chuẩn mật độ mặt trang; mạch kết luận theo khuôn mới (mạch "Tổng kết và tự kiểm tra" với bảng tổng kết, trả lời vấn đề trung tâm, nguồn và tài liệu đọc). Ghi chú diễn giả của lec04-s07-01 còn dòng thời lượng, là sai lệch có từ trước, chưa sửa trong đợt này. Không sửa CSS, SVG, ghi chú bài giảng, index.

Kiểm tra: section mở/đóng 65/65; 58 `data-slide-id` và 58 `id` duy nhất. Chromium Playwright trên máy chủ cục bộ cổng 8771: ở 1600×900, `#/2` … `#/7` mở đúng trang tiêu đề mạch 2–7; khối tiêu đề nằm trong khung (đáy lớn nhất 775 px trên 900 px), không cuộn ngang; 0 lỗi console, 0 `.katex-error`, không yêu cầu mạng ngoài; trang Nội dung đọc ra đúng bảy tên mạch. Ở 390×844, RevealJS chuyển sang chế độ cuộn và bỏ qua hash khi nạp; các trang được chụp sau khi cuộn tới phần tử, không tràn ngang. Đã tự xem ảnh. `git diff --check` sạch.

### Sửa sau rà lại đợt 1

Sau rà lại độc lập, sửa notes của lec04-s04-00 (mức nhẹ): "đếm chi phí của hai lần lặp" thành "đếm chi phí của hai phép lặp PageRank và TrustRank", khớp trang lec04-s04-06, tránh hiểu nhầm thành hai vòng của một phép lặp. Dòng dẫn mạch 6 còn cụm "đầu ra" ở dạng văn xuôi, không phải nhãn; giữ nguyên. `git diff --check` sạch.

### Sửa sau rà lại đợt 2 (2026-10-14)

Theo báo cáo rà lại đợt 2 (không có phát hiện chặn bàn giao, nghiêm trọng hoặc trung bình), viết lại 5 ghi chú diễn giả của trang tiêu đề mạch: bỏ các câu lấy tài liệu hoặc trang làm chủ ngữ ("Phần này …", "Trang đầu …", "trang tiếp …", "Phần cuối …", "ở phần sau") theo `AGENTS.md` "Tiêu chuẩn trang chiếu và ghi chú diễn giả"; chủ ngữ mới là đối tượng, thuật toán hoặc kết quả; giữ ba ý kế thừa, nhiệm vụ, kết quả giao và độ dài 40–100 âm tiết (no-ai-slop, chế độ Edit). Dòng từ khóa: khoảng trắng trong mỗi cụm và trước dấu "·" đổi thành khoảng trắng không ngắt (`&nbsp;`), nên dấu "·" không đứng đầu dòng và không cụm nào bị tách ở 1600×900; không sửa CSS. Kiểm lại: section mở/đóng cân bằng; `#/2` … `#/N` mở đúng trang tiêu đề mạch ở 1600×900; 0 lỗi console, 0 `.katex-error`; `git diff --check` sạch.

## Sửa toàn diện theo chuẩn 2026-10-14

Căn cứ: `AGENTS.md` (các mục "Mẫu RevealJS bắt buộc", "Trang tiêu đề mạch", "Văn phong và mật độ mặt trang chiếu", "Tiêu chuẩn trang chiếu và ghi chú diễn giả"), `slide_authoring_standard.md`, deck mẫu Bài 06; kế hoạch sửa toàn diện Bài 04 (tệp tạm trong scratchpad của phiên) mục B–F; quyết định của điều phối viên, mục "Bài 04" và "Chung cho mọi bài".

**Phân công.** Điều phối viên: phiên Claude Code, Opus 5.5, effort `high`. Tác tử lập kế hoạch: chỉ đọc, `subagent_type: "fork"` (kế thừa Opus 5.5, effort `high`). Tác tử soạn: `subagent_type: "fork"` (kế thừa Opus 5.5, effort `high`), tác tử duy nhất được ghi; phạm vi ghi là deck Bài 04 và ba tệp planning; không commit. Bằng chứng là lời gọi Agent và tin nhắn giao việc của điều phối viên. Rà rút gọn ba vai do điều phối viên giao sau (quyết định 8).

**Quyết định của điều phối viên đã áp dụng.** (1) Gộp "Ba yêu cầu xếp hạng liên kết" vào "Vấn đề trung tâm", dùng lại mã s01-05. (2) Mạch 7 "Bài tập vận dụng", từ khóa là cụm danh từ chủ đề. (3) Tiêu đề trang ví dụ "Ví dụ: đồ thị bốn trang, …"/"Ví dụ: đồ thị năm trang, …", thân trang giữ G4, G5. (4) Bỏ thời lượng khỏi ghi chú bài tập; thay quyết định "giữ" ngày 01/10, thời lượng 19,5/20/20 phút chỉ ở storyboard. (5) Giữ một dòng `ex-note` "Nguồn: MMDS 3e, Bài …" trên trang đề; bỏ dòng in đậm trùng ở đầu trang. (6) Tách s02-10 thành hai trang chi phí. (7) Luận đề bản ngắn có chữ HITS; "Bài 04" giữ trong `h1` vì bìa không tràn ở 1600×900. (8) Rà rút gọn ba vai: chờ điều phối viên. (9) "Sản phẩm:" đổi thành câu mệnh lệnh. (10) "vector/véc tơ": ngoài đợt này, ghi ở đây để xử lý cấp học phần. (11) Ghi chú s04-01 rút 241 → 161 âm tiết, s02-11 ở 226 (dưới 250, giữ lời giải và quy trình bốn bước). Chung: deck không có chữ "Đáp án" (đã kiểm); "Câu trả lời cho vấn đề trung tâm"; nhãn ngoài danh sách ("Truy vấn:", "Dữ liệu:", "Phương án trực tiếp:", "Vấn đề:", "Giới hạn:", "Cơ sở:", "Ý tưởng:", "Cách đọc (MMDS …):", "Sản phẩm:") thay bằng nhãn cho phép hoặc câu thường; viết tắt và thuật ngữ giải nghĩa ở lần đầu (dịch chuyển (teleport), liên kết rác (link spam), cụm thao túng liên kết (spam farm), tập hạt giống (seed set), HITS, hub, authority).

**Rủi ro đã kiểm:** ba trang tổng kết (s06-05, s06-01, s06-02) không chứa lời giải năm câu tự kiểm tra: không có câu "cùng bậc chi phí không suy ra cùng thời gian chạy" (câu 2; câu tương ứng trong ghi chú cũ của s06-02 đã bỏ), không nêu ý nghĩa giá trị Spam Mass âm (câu 4), không có $a^1$ trên G4 (câu 5), không viết phương trình cụm với $b=0$ (câu 3), không nêu đại lượng đổi khi tập dịch chuyển đổi sang {C} (câu 1).

**Thay đổi cấu trúc.** 58 → 63 trang; bảy mạch 8/15/9/8/12/7/4; 120 + 60 phút. Thêm s01-07, s01-08 (tách), s02-14 (tách), s06-05, s06-06; gộp s01-05; đổi vai trò s06-01, s06-02. Bỏ 51 dòng `p.ex-source` (đoạn "Nguồn:" trong ghi chú đã có ở mọi trang), ba dòng thời lượng trong ghi chú bài tập. Lớp `l04-agenda`, `l04-agenda-goal`, `l04-data`, `l04-topic`, `l04-thirds`, `l04-stack`, `l04-split-55` (ở s01-02) không còn được deck dùng; quy tắc trong `lecture-style.css` để nguyên (sửa CSS chung đòi kiểm các deck khác). CSS, SVG, viewer, `index.html`, ghi chú bài giảng không sửa. Không dòng nối Bài 05 trên trang nguồn: `sources/source.md` chỉ nêu thứ tự bài và tiên quyết của Bài 5 (băm, tập hợp, xác suất), không nêu quan hệ với Bài 4.

**Con số mới:** không có. $K_j$, $K_r$, $K_\rho$ là tên cho số vòng thực chạy; các bậc chi phí và số liệu lấy từ deck và ghi chú đã kiểm.

**Mật độ trước → sau** (biến thể `m04.py` của `tools/density.py`, cộng trang đầu mỗi section ngoài, bỏ công thức `$…$`):

| Chỉ số | Trước (58 trang, gồm / bỏ nguồn) | Sau (63 trang) |
|---|---:|---:|
| Trung vị | 49 / 44,5 | 43 |
| Số trang > 40 | 40 / 34 | 36 |
| Số trang > 60 | 21 / 14 | 5 (đều trần 80) |
| Số trang > 80 | 6 / 3 | 0 |
| Trang vượt 1,5 lần trần | 1 (s01-05, 91/60) | 0 |

| # | Mã | Trước (gồm / bỏ nguồn) | Sau | Trần | Dòng | Dòng dài nhất | Âm tiết ghi chú | Quyết định |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | `lec04-s01-01` | 13 / 13 | 45 | — | 4 | 21 | 98 | `sửa` |
| 2 | `lec04-s01-07` | — / — | 57 | 60 | 5 | 18 | 108 | `thêm` |
| 3 | `lec04-s01-02` | 61 / 58 | 78 | 80 | 5 | 18 | 136 | `tách` |
| 4 | `lec04-s01-08` | — / — | 44 | 80 | 8 | 14 | 104 | `thêm` |
| 5 | `lec04-s01-05` | 94 / 91 | 60 | 60 | 6 | 16 | 121 | `gộp` |
| 6 | `lec04-s01-03` | 74 / 71 | 58 | 60 | 5 | 14 | 148 | `sửa` |
| 7 | `lec04-s01-04` | 60 / 57 | 42 | 60 | 3 | 17 | 117 | `sửa` |
| 8 | `lec04-s01-06` | 39 / 35 | 30 | 60 | 5 | 11 | 99 | `sửa` |
| 9 | `lec04-s02-00` | 36 / 36 | 36 | — | 2 | 21 | 86 | `giữ` |
| 10 | `lec04-s02-01` | 50 / 47 | 58 | 60 | 4 | 15 | 128 | `sửa` |
| 11 | `lec04-s02-02` | 44 / 38 | 40 | 60 | 4 | 11 | 134 | `sửa` |
| 12 | `lec04-s02-03` | 32 / 27 | 27 | 60 | 7 | 9 | 60 | `sửa` |
| 13 | `lec04-s02-04` | 42 / 37 | 29 | 60 | 7 | 17 | 99 | `sửa` |
| 14 | `lec04-s02-05` | 41 / 38 | 38 | 60 | 3 | 14 | 75 | `sửa` |
| 15 | `lec04-s02-06` | 25 / 22 | 12 | 60 | 1 | 12 | 128 | `sửa` |
| 16 | `lec04-s02-07` | 42 / 39 | 34 | 60 | 7 | 11 | 110 | `sửa` |
| 17 | `lec04-s02-08` | 62 / 53 | 50 | 60 | 5 | 14 | 196 | `sửa` |
| 18 | `lec04-s02-09` | 45 / 41 | 41 | 60 | 5 | 13 | 171 | `sửa` |
| 19 | `lec04-s02-11` | 67 / 64 | 51 | 60 | 4 | 15 | 226 | `sửa` |
| 20 | `lec04-s02-09a` | 58 / 47 | 27 | 60 | 4 | 10 | 135 | `sửa` |
| 21 | `lec04-s02-10` | 85 / 75 | 56 | 80 | 7 | 17 | 146 | `tách` |
| 22 | `lec04-s02-14` | — / — | 53 | 80 | 5 | 16 | 83 | `thêm` |
| 23 | `lec04-s02-12` | 23 / 17 | 17 | 60 | 3 | 8 | 144 | `sửa` |
| 24 | `lec04-s03-00` | 38 / 38 | 38 | — | 2 | 23 | 85 | `giữ` |
| 25 | `lec04-s03-01` | 78 / 75 | 59 | 60 | 4 | 17 | 102 | `sửa` |
| 26 | `lec04-s03-02` | 33 / 29 | 44 | 60 | 4 | 15 | 134 | `sửa` |
| 27 | `lec04-s03-03` | 47 / 44 | 44 | 60 | 5 | 14 | 80 | `sửa` |
| 28 | `lec04-s03-04` | 46 / 43 | 38 | 60 | 5 | 14 | 68 | `sửa` |
| 29 | `lec04-s03-05` | 33 / 30 | 30 | 60 | 3 | 15 | 163 | `sửa` |
| 30 | `lec04-s03-06` | 50 / 45 | 36 | 60 | 6 | 11 | 102 | `sửa` |
| 31 | `lec04-s03-07` | 86 / 83 | 55 | 60 | 4 | 17 | 124 | `sửa` |
| 32 | `lec04-s03-08` | 59 / 56 | 40 | 60 | 4 | 19 | 129 | `sửa` |
| 33 | `lec04-s04-00` | 34 / 34 | 34 | — | 2 | 20 | 82 | `giữ` |
| 34 | `lec04-s04-01` | 62 / 59 | 59 | 60 | 4 | 20 | 161 | `sửa` |
| 35 | `lec04-s04-02a` | 40 / 29 | 31 | 60 | 3 | 16 | 159 | `sửa` |
| 36 | `lec04-s04-03` | 41 / 36 | 33 | 60 | 7 | 17 | 62 | `sửa` |
| 37 | `lec04-s04-04` | 47 / 40 | 35 | 60 | 7 | 13 | 99 | `sửa` |
| 38 | `lec04-s04-05` | 48 / 41 | 41 | 60 | 6 | 18 | 144 | `sửa` |
| 39 | `lec04-s04-06` | 55 / 52 | 46 | 80 | 7 | 15 | 97 | `sửa` |
| 40 | `lec04-s04-07` | 54 / 47 | 43 | 60 | 4 | 15 | 133 | `sửa` |
| 41 | `lec04-s05-00` | 37 / 37 | 37 | — | 2 | 22 | 96 | `giữ` |
| 42 | `lec04-s05-01` | 82 / 77 | 57 | 60 | 4 | 18 | 147 | `sửa` |
| 43 | `lec04-s05-02` | 64 / 58 | 47 | 60 | 4 | 19 | 176 | `sửa` |
| 44 | `lec04-s05-03` | 48 / 43 | 36 | 60 | 8 | 15 | 79 | `sửa` |
| 45 | `lec04-s05-04` | 39 / 34 | 34 | 60 | 8 | 18 | 72 | `sửa` |
| 46 | `lec04-s05-05` | 34 / 29 | 31 | 60 | 8 | 18 | 84 | `sửa` |
| 47 | `lec04-s05-06` | 35 / 31 | 35 | 60 | 5 | 12 | 70 | `sửa` |
| 48 | `lec04-s05-07` | 68 / 65 | 43 | 60 | 4 | 15 | 88 | `sửa` |
| 49 | `lec04-s05-08` | 38 / 35 | 15 | 60 | 2 | 9 | 165 | `sửa` |
| 50 | `lec04-s05-09` | 63 / 55 | 53 | 60 | 4 | 16 | 166 | `sửa` |
| 51 | `lec04-s05-10` | 76 / 68 | 54 | 80 | 8 | 15 | 113 | `sửa` |
| 52 | `lec04-s05-11` | 56 / 49 | 45 | 60 | 5 | 16 | 112 | `sửa` |
| 53 | `lec04-s06-00` | 37 / 37 | 40 | — | 2 | 22 | 103 | `sửa` |
| 54 | `lec04-s06-05` | — / — | 64 | 80 | 7 | 18 | 123 | `thêm` |
| 55 | `lec04-s06-01` | 87 / 84 | 69 | 80 | 5 | 18 | 94 | `sửa` |
| 56 | `lec04-s06-02` | 81 / 78 | 68 | 80 | 6 | 16 | 129 | `sửa` |
| 57 | `lec04-s06-03` | 62 / 59 | 46 | 60 | 3 | 18 | 107 | `sửa` |
| 58 | `lec04-s06-04` | 77 / 74 | 58 | 60 | 4 | 20 | 244 | `sửa` |
| 59 | `lec04-s06-06` | — / — | 41 | 80 | 4 | 14 | 88 | `thêm` |
| 60 | `lec04-s07-00` | 23 / 23 | 34 | — | 2 | 20 | 84 | `sửa` |
| 61 | `lec04-s07-01` | 70 / 65 | 64 | 80 | 5 | 20 | 158 | `sửa` |
| 62 | `lec04-s07-02` | 74 / 69 | 55 | 80 | 4 | 20 | 183 | `sửa` |
| 63 | `lec04-s07-03` | 61 / 55 | 55 | 80 | 5 | 17 | 210 | `sửa` |

**Tự kiểm no-ai-slop (Edit, đối chiếu `eval.md`).** Văn bản mới: luận đề, s01-07, s01-05, s01-08, năm mục tiêu, s06-05, s06-01, s06-02, s06-06, s02-14 và các dòng nhãn, ghi chú diễn giả mới. Đạt: không từ cấm, không đối lập nhị phân, không câu mở dọn đường, không bình luận tầm quan trọng, không câu kết châm ngôn. Đã sửa: ghi chú bìa lấy "Bài này" làm chủ ngữ; ánh xạ câu → mục tiêu nằm trong storyboard. Rà "chúng ta", "ta thấy", "Trang này", "Đáp án", "Sản phẩm:", "Thời lượng", nhãn ngoài danh sách trên mặt trang và trong ghi chú: 0 kết quả (chuỗi "Phương án trực tiếp:" chỉ còn trong `alt` của SVG, không phải nhãn).

**Kiểm kỹ thuật.** `git diff --check` sạch. HTML cân bằng (`html.parser`); section mở/đóng 70/70; 63 `data-slide-id` và 63 `id` duy nhất; `id="mach-2"` … `mach-7` giữ. Chromium Playwright, cổng 8771, `wait_until="load"`, tắt hiệu ứng chuyển trang: 1600×900 duyệt đủ 63 trang, 0 lỗi console, 0 `.katex-error`, 0 yêu cầu mạng ngoài, không phần tử nào vượt khung (đáy thấp nhất s02-12 802/864, chân trang 845); 390×844 không tràn ngang, 0 `.katex-error`. Đã tự xem ảnh 1600×900: bìa, s01-08, s05-01, s02-10, s06-05, s06-01.

**Tác động tới ghi chú bài giảng `materials/lec-04/lecture-note.md`.** Không sửa. Ký hiệu, ví dụ, số liệu và kết luận không đổi. Cần đồng bộ ở lượt sửa ghi chú: đoạn mục tiêu đầu ghi chú khác năm mục tiêu hiển thị; ghi chú chưa có câu luận đề và "Vấn đề trung tâm"; tên mục 7 "Bài tập từ giáo trình" khác "Bài tập vận dụng"; tên $K_j$, $K_r$, $K_\rho$ cho số vòng thực chạy chưa có trong ghi chú; năm câu tự kiểm của deck chưa có trong ghi chú (đã ghi từ 01/10); ghi chú chưa đánh số môi trường nên deck không dẫn số hiệu.

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa | Trạng thái |
|---|---|---|---|---|---|
| nhẹ | toàn deck | Trung vị 43 trên mức nhắm 40 | bảng mật độ | Để vai sinh viên kèm mật độ đánh giá | mở, chờ rà |
| nhẹ | s02-08, s02-11, s06-04, s07-01…03 | Ghi chú diễn giả > 150 âm tiết (chứng minh, lời giải; ≤ 250 trừ s06-04 sau khi rút còn dưới 250) | bảng mật độ | Giữ vì là chứng minh hoặc lời giải | chấp nhận |
| nhẹ | học phần | "vector"/"véc tơ" khác nhau giữa Bài 03 và Bài 04 | quyết định 10 | Quyết định cấp học phần | hoãn có lý do |
| nhẹ | `lecture-style.css` | Lớp `l04-*` không còn dùng | grep deck | Dọn ở đợt CSS, kiểm Bài 02, 03 | hoãn |

## Lượt sửa sau ba báo cáo rà (2026-10-14)

Căn cứ: ba báo cáo rà deck 04 sau đợt sửa toàn diện (vai toán và thuật toán, vai mạch truyện và liên kết, vai sinh viên; tác tử chỉ đọc do điều phối viên tạo) và quyết định hợp nhất của điều phối viên `fix-d04.md`. Không có phát hiện nghiêm trọng. Vai sửa: tác tử `fork` kế thừa Opus 5.5, effort `high` (bằng chứng: lời gọi Agent của điều phối viên), tác tử ghi duy nhất. Phạm vi ghi: deck 04 và ba tệp planning; không sửa CSS, SVG, index, ghi chú bài giảng, deck khác. Không commit. Số trang (63), thứ tự, thời lượng không đổi. Không có con số mới; $\rho_C=19/105=38/210$ chỉ đổi cách viết.

**Quyết định cho từng phát hiện.** Quyết định: `sửa` | `bác bỏ` | `mở`.

| Vai | Mức độ | Trang chiếu | Vấn đề | Quyết định | Cách xử lý, lý do |
|---|---|---|---|---|---|
| toán | trung bình | s06-05 "Điểm trang đích" | thiếu giả thiết dịch chuyển đều, $b$ không định nghĩa | sửa | ô giả thiết: "đúng kiến trúc cụm; không nút cụt; dịch chuyển đều, $b=(1-\beta)/n$"; ghi chú: khi dịch chuyển chỉ vào tập tin cậy, $b$ tại các trang của cụm không thuộc $T$ bằng $0$ |
| toán | nhẹ | s06-05 "Ghép điểm chủ đề"; s06-02 dòng 1 | $r^*$ chưa xác định trên trang tổng kết | sửa | s06-05: giả thiết có $v=\sum_jw_jv^{(j)}$, công thức "điểm cố định của $v$: $r^*=\sum_jw_jr^{(j)}$"; s06-02: "$v=\sum_jw_jv^{(j)}$ … cho đúng $r^*$ của $v$" |
| toán | nhẹ | s06-05 "Bảo toàn tổng điểm" | thiếu cơ sở quy nạp | sửa | ô giả thiết thêm "$r^0$ là phân phối" |
| toán | nhẹ | s06-02 dòng 4; s05-09 | chưa nói vector riêng ứng với trị riêng nào | sửa | s05-09 Giả thiết "trị riêng lớn nhất có không gian riêng một chiều; $h^0$ có thành phần theo vector riêng ấy", Kết luận "vector riêng ứng với trị riêng lớn nhất của $LL^\mathsf T$, $L^\mathsf TL$"; s06-02 dòng 4 và s06-05 hàng HITS ($LL^\mathsf Th=\lambda_{\max}h$, $L^\mathsf TLa=\lambda_{\max}a$) cùng cách nói; ghi chú s06-05: hai ma trận có cùng trị riêng khác $0$ |
| toán | nhẹ | s06-04 ghi chú câu 3 | chỉ nêu số hạng $m/n$ bị mất | sửa | "còn các số hạng $\beta mb$ và $b$ của công thức chính xác (dạng xấp xỉ: $\frac{\beta}{1+\beta}\frac mn$) bị mất"; bỏ một câu kết lặp để ghi chú lời giải còn 237 âm tiết (≤ 250) |
| toán | nhẹ | s06-01, s06-05 | công thức nội dòng ngắt tại dấu trừ; `\frac` nhỏ | sửa | s06-01 "$\le\dfrac{\beta\Delta}{1-\beta}$"; s06-05 dùng `\dfrac`; các đẳng thức trong ô bảng s06-05 và $T=\{B,D\}$ ở s04-07 bọc trong nhóm KaTeX để không ngắt dòng; đã xem ảnh 1600×900 |
| toán | nhẹ | s02-05, s04-02a, s03-05 | chữ Việt và "→" trong `\text{}` gây 18 cảnh báo KaTeX | sửa | nhãn số hạng thành $(1)$, $(2)$, $(3)$ dưới `\underbrace` và một dòng chú thích ngoài công thức; s03-05 dùng mũi tên trơn và dòng "Bước 1: …; bước 2: …"; Playwright 0 cảnh báo KaTeX |
| toán | nhẹ | s01-06 ghi chú | dẫn sai hình | sửa | "Hình 5.1, tr.178" |
| toán | nhẹ | s02-11, s02-14 | $C$ (tập ứng viên) trùng tên trang C của G4 | mở | đổi thành $\mathcal C$ chạm s02-11, s02-14, s06-01, ghi chú và ghi chú bài giảng; để đợt sửa ký hiệu chung cùng ghi chú bài giảng. Ngữ cảnh khác nhau (tập trong công thức chi phí, nhãn trang trong hình) |
| mạch | trung bình | s01-05 | dòng Nhu cầu chỉ nêu nhu cầu của mạch 2 | sửa | "một tỷ người dùng cần thứ hạng theo ngữ cảnh, khó thao túng, tách hai vai trò." (18 âm tiết; trang 60/60) |
| mạch | nhẹ | ghi chú s01-05, s06-02, s06-00 | câu siêu văn bản về thứ tự dòng | sửa | s01-05: câu nói Nhu cầu gộp ba hạn chế; s06-02 bỏ câu; s06-00: "trả lời bằng kết luận có điều kiện cho từng nhu cầu: thứ hạng theo ngữ cảnh, mức thao túng, hai vai trò" |
| mạch | nhẹ | s06-02 | dòng 3 chỉ cho số; Kết luận chỉ thu hồi mạch 2 | sửa | dòng 3 "…, đều xa $1$: chưa cần rà soát."; Kết luận "$k$ vector thay một tỷ vector riêng; Spam Mass đo thao túng; HITS tách hai vai trò." Trang 76/80 |
| mạch | nhẹ | s01-04 → s01-06 | thiếu câu nối; Kết luận lặp s01-05 | sửa | Kết luận "số vector dài cần lưu giảm từ số người dùng xuống số chủ đề $k$"; ghi chú kết bằng câu nối sang phép truyền điểm của Bài 03 |
| mạch | nhẹ | ghi chú s01-06, s07-02 | "bước nhảy" sau khi đã đổi tên | sửa | "dịch chuyển"; s01-06 giữ một lần "(Bài 03 gọi là bước nhảy ngẫu nhiên)" |
| mạch | nhẹ | s01-07 | chưa nêu đổi $T_{\max}\to K$ | sửa | ghi chú thêm "số vòng tối đa viết $K$ (Bài 03 viết $T_{\max}$)" |
| mạch | nhẹ | s02-00 ghi chú | không giao đầu ra cho mạch 3; thiếu mệnh đề tuyến tính | sửa | thêm "tính tuyến tính theo phân phối dịch chuyển" và câu giao cho mạch 3 |
| mạch | nhẹ | s03-08, s05-11 | ghi chú không nối ra | sửa | câu cuối ở cả hai trang |
| mạch | nhẹ | s05-05 → s05-06 | thiếu lý do chuyển sang ma trận | sửa | câu đầu ghi chú s05-06 |
| mạch | nhẹ | s04-06, s06-04 | "PageRank nền" dùng trước khi gọi tên | sửa | s04-04 cột "$r_i$, PageRank nền (Bài 03)"; ghi chú: PageRank nền là PageRank dịch chuyển đều của Bài 03 |
| mạch | nhẹ | s07-01 | $\beta=0{,}8$ khác cách viết $4/5$ | sửa | "$\beta=4/5$, kế thừa MMDS Ví dụ 5.10" |
| mạch | nhẹ | s06-05 ghi chú; s06-00 từ khóa | "Mỗi giả thiết có phản ví dụ" nhưng chỉ có bốn; từ khóa thiếu trang Câu trả lời | sửa | "Bốn giả thiết có phản ví dụ đã gặp"; từ khóa "Giả thiết · Bảo đảm và chi phí · Câu trả lời · Câu hỏi tự kiểm tra · Tài liệu đọc" (19) |
| mạch | nhẹ | storyboard, outline | phần đầu còn "58 trang", bảng phần cũ | sửa | thêm đoạn "Bản hiện hành (2026-10-14)" ở đầu storyboard và trước bảng phần của outline, đánh dấu các bảng cũ |
| sinh viên | trung bình | s05-05 | 9 dòng | sửa | gộp dòng $h^1$ với dòng "Tại A" thành "Từ $h^1=…$; chia $\tilde a$ cho $5/3$, $\tilde h$ cho $\tilde h_A=29/10$." (8 dòng); "trung tâm thô lớn nhất" sang ghi chú |
| sinh viên | trung bình | s05-09, s06-02, s06-05 | vector riêng ứng với trị riêng nào; cách nói "một hướng" | sửa | như phát hiện của vai toán |
| sinh viên | nhẹ | s02-06, s05-08 | phông đơn cách của giả mã đặt dấu thanh lệch trên Chromium Linux | mở | lỗi của chuỗi `font-family` cho `pre.ex-code` trong `lecture-style.css`, ngoài phạm vi lượt này; ghi để đợt CSS chung kiểm phông đơn cách hỗ trợ tiếng Việt |
| sinh viên | nhẹ | s02-05, s04-02a, s03-05 | cảnh báo KaTeX | sửa | như phát hiện của vai toán |
| sinh viên | nhẹ | s02-11, s02-14 ↔ s02-12 | $C$ trùng nghĩa | mở | như phát hiện của vai toán |
| sinh viên | nhẹ | s04-07 ↔ s04-03 | $\rho_C$ viết hai dạng | sửa | mặt trang $\rho_C=19/105$; ghi chú: Hình 5.17 viết $38/210$ |
| sinh viên | nhẹ | s03-07, s03-08, s06-04, s07-02, s07-01, s04-07 | dẫn "Hình 5.16", "Ví dụ 5.10", "Ví dụ 5.2" không rõ nguồn | sửa | thêm "MMDS" ở mọi chỗ dẫn trên mặt trang; không thêm chú thích dưới hình s03-02 vì nguồn đã ở ghi chú và các trang dẫn đã ghi "MMDS Hình 5.16" |
| sinh viên | nhẹ | s02-08 | "Nhắc lại:" cho ký hiệu mới $\bar M$ | sửa | "Ký hiệu:" |
| sinh viên | nhẹ | s04-04 | vector PageRank nền không nêu nguồn | sửa | cột "$r_i$, PageRank nền (Bài 03)" |
| sinh viên | nhẹ | s06-01, s06-03 | công thức bị ngắt | sửa | s06-01 `\dfrac`; s06-03 câu 1 "…: trong phép lặp, đại lượng nào đổi, nào giữ?" (công thức trong ghi chú) |
| sinh viên | nhẹ | s02-06 | `out[j]` chưa giải thích | sửa | ghi chú: "`out[j]` là danh sách các trang mà $j$ trỏ tới"; mặt trang giữ nguyên để không vượt 20 âm tiết |
| sinh viên | nhẹ | s05-08 ↔ s02-06 | `Delta` hai nghĩa | sửa | ghi chú s05-08: "Khác PageRank, thay đổi đo bằng chuẩn cực đại vì $h$, $a$ không là phân phối." |
| sinh viên | nhẹ | ghi chú s01-06, s07-02 | "bước nhảy" | sửa | như phát hiện của vai mạch |
| sinh viên | nhẹ | s01-05 | thuật ngữ dùng trước định nghĩa | bác bỏ | khuôn trang Vấn đề trung tâm của `AGENTS.md` nêu trước câu trả lời từng mạch; thêm chú giải làm trang vượt 60; ghi chú s01-05 giải nghĩa cụm thao túng liên kết |
| sinh viên | nhẹ | ghi chú diễn giả | một số ghi chú > 150 âm tiết | mở | không rút trong lượt này; ghi chú mới thêm ở s05-08 (181), s06-05 (159), s03-08 (154) là câu nối hoặc phân biệt ký hiệu do báo cáo yêu cầu; mọi ghi chú dưới 250 (s06-04 237) |
| điều phối (`fix-d04.md`) | nhẹ | s04-03 | "tập mang nghĩa tin cậy" mơ hồ | sửa | s04-03 Kết luận "cùng $v$, cùng nghiệm như ví dụ theo chủ đề; chỉ khác: $T$ là tập trang đáng tin." |
| sinh viên | nhẹ | storyboard (cột Dòng, số trang) | cột Dòng thấp hơn hiển thị; "58 trang" | sửa | đếm lại cột Dòng cho 63 trang theo quy tắc mới (kể cả khối công thức và hộp câu hỏi); 11 trang đổi số dòng, liệt kê trong đoạn Mật độ của storyboard; số trang 63 ở đầu storyboard và outline |

**Mật độ sau lượt sửa** (`python3 -I m04.py`). Không trang trần 60 nào vượt 60 (s01-05 60); không trang trần 80 nào vượt 80 (s06-02 76, s06-05 75, s06-01 69). Mọi dòng nội dung ≤ 20 âm tiết; dòng dẫn tiêu đề mạch ≤ 23; luận đề 21. Âm tiết các trang đổi: s01-04 42 → 47; s02-05 38 → 46; s03-05 30 → 43; s03-07 55 → 56; s03-08 40 → 42; s04-02a 31 → 40; s04-03 33 → 34; s04-07 43 → 46; s05-05 31 → 28; s05-09 53 → 57; s06-02 68 → 76; s06-03 46 → 47; s06-04 58 → 59; s06-05 64 → 75; s07-01 64 → 65; s07-02 55 → 56; s01-05 60 → 60.

**Tự kiểm no-ai-slop (Edit, đối chiếu `eval.md`).** Đạt: bỏ ba câu siêu văn bản về thứ tự dòng; câu mới nêu giả thiết, đại lượng hoặc liên kết cụ thể; không câu hỏi tu từ, không lời nói mô phỏng, không gạch ngang dài.

**Kiểm kỹ thuật.** `git diff --check` sạch cho deck và ba tệp planning. HTML cân bằng (`html.parser`: 0 thẻ chưa đóng, 0 thẻ đóng sai); 63 `data-slide-id` duy nhất; 0 `<style>`, 0 `style=`, 0 `fragment`, 0 `.dense`; 0 chữ có dấu trong `\text{}`. Playwright Chromium, cổng 8771, `wait_until="load"`, tắt chuyển cảnh, bộ lọc console bắt `error` và cảnh báo KaTeX:
- 1600×900: cả 63 trang; 0 lỗi console, 0 cảnh báo KaTeX (trước lượt sửa 18), 0 lỗi trang, 0 `.katex-error`, 0 yêu cầu mạng ngoài, không cuộn ngang, không phần tử vượt khung; trang sát đáy nhất s06-05 (810/864 px, chân trang 845).
- 390×844: 0 phần tử vượt mép phải, `scrollWidth` = `clientWidth` = 390, 0 lỗi, 0 `.katex-error`.
- Ảnh đã tự xem (1600×900): s01-04, s01-05, s02-05, s03-05, s04-02a, s04-03, s04-04, s04-07, s05-05, s05-09, s06-00, s06-01, s06-02, s06-03, s06-04, s06-05, s07-01, s07-02; 390×844: s01-05, s05-05, s06-02, s06-05.

**Tác động tới ghi chú bài giảng.** Không sửa. Cần đồng bộ ở đợt sửa ghi chú: cách phát biểu điều kiện HITS (không gian riêng một chiều của trị riêng lớn nhất), giả thiết $r^0$ phân phối và $v=\sum_jw_jv^{(j)}$ trong bảng tổng kết, $\rho_C=19/105$.

### Sửa cuối sau rà lại (2026-10-14)

Căn cứ: báo cáo rà lại chỉ đọc các trang đổi (`recheck-d04.md`) và chỉ đạo của điều phối viên. Cùng vai sửa (tác tử `fork`, Opus 5.5, effort `high`); không commit.

| Vai | Mức độ | Trang chiếu | Vấn đề | Quyết định | Cách xử lý, lý do |
|---|---|---|---|---|---|
| rà lại | trung bình | s03-05 | 7 dòng (4 đoạn và 3 khối công thức), vượt trần 6; storyboard ghi 6 và mục kiểm trước ghi "không trang nào vượt trần dòng" | sửa | chuyển dòng "Bước 1…; bước 2…" vào ghi chú; còn 6 dòng; đính chính storyboard (cách đếm cũ gộp hai khối trong một đoạn) và đính chính câu "không trang nào vượt trần dòng" của mục trước |
| rà lại | nhẹ | s06-05 (ghi chú) | lộ bước then chốt của câu tự kiểm tra 3 | sửa | bỏ câu "$b$ … không thuộc $T$ bằng $0$" |
| rà lại | nhẹ | s06-02 | "Spam Mass đo thao túng" mạnh hơn định nghĩa; giá trị âm bị xếp vào "chưa cần rà soát" | sửa | Kết luận "Spam Mass chỉ trang cần rà soát"; dòng 3 "$s_A=s_C=1/5$ xa $1$: chưa cần rà soát; $s_B=s_D=-23/95$." (cách đọc giá trị âm để lại cho câu 4) |
| rà lại | nhẹ | s01-05 (ghi chú) | còn câu mô tả cấu trúc trang | sửa | thay bằng nội dung bốn câu trả lời có điều kiện và chi phí cùng bậc |

**Kiểm.** `git diff --check` sạch. Mật độ: s03-05 30/60, 6 dòng; s06-02 77/80, mọi dòng ≤ 20 âm tiết. Playwright 1600×900 và 390×844 trên cả 63 trang: 0 lỗi, 0 cảnh báo KaTeX, 0 `.katex-error`, không tràn. Ảnh đã tự xem: s03-05, s06-02 (1600×900; công thức $s_B=s_D=-23/95$ không còn ngắt dòng).

## Đồng bộ ký hiệu $\bar M$ với Bài 03 (2026-10-14)

Bài 03 đổi tên ma trận trong chứng minh hội tụ từ $S$ thành $\bar M$ (lượt sửa sau rà ba vai của Bài 03). Theo giao việc của điều phối viên (tác tử soạn, `fork`, Opus 5.5, effort `high`; không commit), ghi chú diễn giả trang hội tụ của deck 04 sửa một câu: "Bài 03 ký hiệu ma trận này là $S$; Bài 04 dùng $\bar M$ vì $S$ đã chỉ tập chủ đề." thành "Bài 03 cũng ký hiệu ma trận này là $\bar M$, định nghĩa là $M_0$ có cột nút cụt thay bằng $u$; trong Bài 04, $S$ chỉ tập chủ đề." Dạng $\bar M=M_0+uz^{\mathsf T}$ ở câu sau giữ nguyên. Mặt trang không đổi. Kiểm: deck 04 trên cổng 8771 ở 1600×900, 0 lỗi console, 0 `.katex-error`, không cuộn ngang; `git diff --check` sạch. Nếu bộ dựng deck 04 trong scratchpad được chạy lại, cần mang theo câu này.

## Viết lại ghi chú và tệp bài tập theo chuẩn 2026-11 (đợt B4, 2026-11-11)

Căn cứ: `prompt_fix_lecture_notes.md` (đợt B4, hàng 04: giữ thân §2–§5, §7; kết quả thành khối; dấu thập phân `{,}`; bỏ thời lượng và ghi chú biên soạn; "khối lượng rác (spam mass)"; tiên quyết dẫn số hiệu mới của Bài 03); `AGENTS.md` §"Tiêu chuẩn giáo trình", §"Cấu trúc bắt buộc" 1–10; "The author's voice" của `../CLAUDE.md`. Ghi chú cũ 6 198 âm tiết (dưới 12 000) nên được viết lại thành chương đầy đủ. Điều phối viên: Claude Opus 5.5, effort high, không soạn hay rà. Nguồn: MMDS 3e Ch.5 §5.3–5.5 (trang in = trang PDF + 174); trang chiếu MMDS (phần 2), CS246 10-spam; BHK §3.7, §3.9.4 (nguồn bổ sung cho giới hạn HITS); mã `materials/lec-04/code/`.

### Tác tử (lấy từ lời gọi công cụ)

| Vai trò | Loại | Mô hình | Effort | Ghi |
|---|---|---|---|---|
| Lập kế hoạch chương | general-purpose | opus | high | không |
| Soạn, sau đó biên tập (SendMessage) | general-purpose | opus | high | ghi chú, `exercises.md`, `img/lec-04/note-*.svg` và bộ sinh trong `tools/`, `outline.md`, `storyboard.md` |
| Rà vai sinh viên năm hai | general-purpose | opus | high | không |
| Rà chuyên gia miền | general-purpose | opus | high | không |
| Rà độ chính xác (nhiều lượt) | general-purpose | opus | high | không |
| Rà sư phạm, `no-ai-slop` Detect | general-purpose | opus | high | không |
| Rà mạch và liên kết (nhiều lượt) | general-purpose | opus | high | không |

### Quyết định của điều phối viên

- Thuật ngữ: giữ "phân phối dịch chuyển" (Bài 03 gọi là phân phối nhảy); "cụm thao túng liên kết (còn gọi là trại thư rác)"; $\ell$ số cạnh ($m$ số trang hỗ trợ theo MMDS); chỉ số chủ đề $\theta$; "véc-tơ"; "ma trận kề $L$".
- Bài tập `exercises.md` chỉ MMDS: 04.8 (5.5.1, hai vòng), 04.9 (5.3.1, recitation), 04.10 (5.4.1(a,c), recitation), 04.11 (5.4.2, nền cùng $\beta=4/5$), 04.12 (5.5.1, giới hạn), 04.13 (5.5.2, recitation), 04.14 (5.4.1(b)). Bỏ 5.4.3 (bài mở). Bỏ phần chuẩn bị, lộ trình 60 phút, nộp bài, tiêu chí chấm, nhiệm vụ chạy mã của tệp cũ. Bài cuối mục 04.1–04.7 dựng trên dữ kiện của ghi chú (mục tiêu chi phí, chọn phương pháp không có bài sách).
- BHK §3.7, §3.9.4 làm nguồn bổ sung cho chứng minh giới hạn HITS (Định lý 04.22); Bước 3 (véc-tơ riêng không âm, thương Rayleigh) do chương chứng minh, rà độ chính xác xác nhận. Tốc độ $\lambda_2/\lambda_1$ (Định lý 04.25) là phần Đọc thêm thu gọn; mạch chính và bài tập không dựa vào nó.
- Không đổi thẻ chỉ mục Bài 04 về "Chưa có" (yêu cầu của tác giả); thẻ thêm liên kết "Bài tập" sau khi đạt.
- Mã `link_analysis.py` không sửa trong đợt này; ghi chú nêu một câu ở tài liệu tham khảo.

### Phát hiện và quyết định

| mức độ | vị trí | vấn đề | quyết định |
|---|---|---|---|
| nghiêm trọng | thân bài | đính chính MMDS/trang chiếu (360% so với 260%; "y lớn tùy ý"; nền Ví dụ 5.12) | chấp nhận: phát biểu thẳng kết quả; đính chính ghi dưới đây |
| nghiêm trọng | Định lý 04.25, Bổ đề 04.21, … | chữ trùng nghĩa với bảng ký hiệu | chấp nhận: $\kappa,\eta,z_t,\mu_t,\sigma,g,e,d^{\mathrm{in}},K_{\mathrm H}$ |
| trung bình | Mục 4 | khối lượng rác đọc là "phần điểm không đến từ $T$" (sai toán); "TrustRank một mình chưa chỉ ra"; tập tin cậy đồng nhất với tập hạt giống | chấp nhận |
| trung bình | Tóm tắt | khái quát quá Tình huống 04.3; HITS "cần thông tin ngoài đồ thị" | chấp nhận |
| trung bình | Định nghĩa 04.9 | điều kiện thứ tư suy ra từ điều kiện thứ ba | chấp nhận: ba điều kiện và một hệ quả |
| trung bình | Mục 6, bài tập | dựa vào phần Đọc thêm | chấp nhận: dẫn Bước 4 của chứng minh Định lý 04.22 |
| trung bình | bài tập cuối mục | hỏi lại kết quả đã in; phản ví dụ in sẵn lời giải 04.9 | chấp nhận |
| trung bình | đọc hình, ranh giới mục, "ma trận liên kết" hai nghĩa, Ví dụ 04.6 bỏ bước giải hệ, quy mô 7 trang so với $10^9$ | chấp nhận |
| nhẹ | khoảng 60 mục | trích trang, chỉ đường, từ làm mềm, … | chấp nhận |

Đính chính so với nguồn (không ghi trong ghi chú): MMDS Ví dụ 5.11 gọi hệ số $1/(1-\beta^2)\approx3{,}6$ là "khuếch đại 360%", tức tăng thêm khoảng 260%; trang chiếu MMDS tr.35 và CS246 trang chiếu 55 ghi tăng số trang hỗ trợ làm $y$ "lớn tùy ý", trong khi $y\le1$ và phần do trang hỗ trợ đem lại $<m/(2n)$; MMDS Ví dụ 5.12 tính khối lượng rác với PageRank nền không có dịch chuyển ($\beta=1$) trong khi TrustRank dùng $\beta=4/5$. Deck s04-01 ghi tập tin cậy là "tập hạt giống"; s04-05 đọc khối lượng rác theo cách đã sửa.

Lệch mã (báo tác giả): `link_analysis.py trust` và `check_practice.py` tính khối lượng rác với nền $\beta=1$ ($s=(47/245,-299/490,71/245,8/245)$ trên bài 5.4.2), khác Định nghĩa 04.14 ($s=(17/105,-387/665,201/665,33/665)$); `practice-README.md` dùng "điểm thẩm quyền"; `hits()` khởi tạo $a=\mathbf 0$ (Thuật toán 04.19 dùng $\mathbf 1$, giới hạn không đổi).

Dữ kiện tự dựng (không ghi trong ghi chú): đồ thị bảy trang (G4 với $\mathrm C\to\mathrm A,\mathrm Y$; $\mathrm Y\to\mathrm P_1,\mathrm P_2$; $\mathrm P_k\to\mathrm Y$), tên trang Y, P1, P2; các phản ví dụ (quên chia $\lvert S\rvert$; cập nhật tuần tự $413/375$; hai khuyên; khác $\beta$ trên $\{\mathrm B,\mathrm D\}$, $\{\mathrm C\}$; bù theo $v$ trên G4 có C cụt, $\beta=1/2$; trang đích có thêm cạnh ra; cụm $10^6$ trang; $\mathrm A\to\mathrm B$, $\mathrm C\to\mathrm D$; ba trang cùng trỏ một đích; hai bản sao G4); ghép $w=(1/3,2/3)$; Tình huống 04.1 (16 chủ đề, $10^9$ người dùng).

Sai khác với deck (không sửa deck): "Spam Mass" → "khối lượng rác"; chỉ số chủ đề $j$ → $\theta$; deck s01-07 còn "Bài 03 viết $T_{\max}$"; deck dẫn Teufel (2012), ghi chú dẫn BHK; deck định nghĩa cụm bằng ba điều kiện; recitation s07-01…03 nay giải ở `exercises.md` (04.9, 04.10, 04.13); thứ tự Mục 2 (tiền tính/truy vấn và tính tuyến tính) đảo so với deck. Chi tiết trong `outline.md`.

### Kết quả kiểm tra

- Hai vòng sửa sau năm báo cáo, hai lượt kiểm lại (độ chính xác, mạch): chấp nhận; không còn phát hiện chặn bàn giao, nghiêm trọng hay trung bình.
- Độ dài: ghi chú 6 198 (bản cũ) → 24 368; `exercises.md` 3 297.
- Khối: bộ đếm chung 04.1–04.25; Ví dụ 04.1–04.14; Tình huống 04.1–04.3; Bài tập 04.1–04.14 theo thứ tự đọc; mọi dẫn 04.k/03.k/01.k đúng khối.
- Grep mẫu cấm: 0; `git diff --check` sạch.
- Trình duyệt (`http.server`, Playwright Chromium): ghi chú và `exercises.md` ở 1600×900, 390×844: 0 lỗi console, 0 request hỏng, 0 `.katex-error`, trang không cuộn ngang, 0 công thức tràn; phần Đọc thêm thu gọn, mở khi in.
- Chỉ mục: Bài 4 thêm liên kết "Bài tập"; mô tả đổi "Spam Mass" thành "khối lượng rác".


## Rà soát deck theo nguyên tắc deck mới và đối chiếu ghi chú bài giảng (2026-11-13)

**Bối cảnh.** Yêu cầu người dùng (2026-11-13): kiểm tra các deck 01–10 xem deck nào chưa tuân thủ các nguyên tắc của deck mới và chưa khớp với ghi chú bài giảng, ghi bảng phát hiện đầy đủ vào `review-log.md` của từng bài, thời điểm phát hiện là ngày 2026-11-13. Đợt này chỉ đọc: deck, ghi chú và `exercises.md` không đổi (HEAD `45ddcf9`; md5 deck `f2c50550`, ghi chú `857b7893`, `exercises.md` `7bdbe214`, trùng nhau lúc bắt đầu và lúc kết thúc lượt rà).

**Căn cứ.** `AGENTS.md` dòng 1–190 và 381–650; `slide_authoring_standard.md`; `CLAUDE.md` của học phần ("Course-specific rules", "Writing", "Deck structure and content"); `../CLAUDE.md` ("Writing course content", "The author's voice", gồm các luật 2026-11-04 và 2026-11-09); quy ước tác giả 2026-10-28/29 (`planning/lec-08/review-log.md` mục "Trang bài toán đầu mạch", `planning/lec-08/danh-gia-giang-day.md` "Định hướng chung"); quy ước của deck làm lại từ ghi chú (Bài 09 ngày 2026-11-04, Bài 10 ngày 2026-11-08): deck là bản tóm lược của ghi chú, ký hiệu theo bảng ký hiệu của ghi chú, mục tiêu khớp ghi chú, trang bài toán có hình sau mỗi trang tiêu đề mạch, chứng minh tách trang, mỗi bài recitation có trang "Lời giải:", dẫn chiếu khối ghi chú và bài tập trỏ đúng khối hiện tại.

**Tác tử (theo lời gọi công cụ).** Vai trò: rà soát chỉ đọc (quy tắc deck mới và đối chiếu ghi chú), một tác tử riêng cho Bài 04; loại `general-purpose`, mô hình `opus` (Opus 5.5), effort `high`; `no-ai-slop` chế độ Detect. Không ghi tệp trong kho, không commit. Mười tác tử của mười bài chạy song song (đều chỉ đọc). Điều phối viên: phiên Opus 5.5.

**Quét cơ học của điều phối viên** (Playwright, 1600×900 và 390×844, máy chủ tĩnh cục bộ): 63 trang, 7 section ngoài; trang tiêu đề mạch `mach-2…7` mở đúng `#/2…7`; 0 lỗi console/trang, 0 request hỏng, 0 `.katex-error`, 0 `fragment`; mã nguồn không có `<style>`, `style=""`, `.dense`; dẫn chiếu `04.k` của deck so với khối hiện có của ghi chú và `exercises.md` (đều tồn tại; loại khối và nội dung do tác tử kiểm). Các cờ quét được tác tử kiểm lại; cờ giả ghi ở mục "Đã kiểm" bên dưới.

**Điều phối viên kiểm lại trên tệp gốc:** Ví dụ 04.6 (note:623, đồ thị bảy trang) không có trên deck (0 lần "bảy trang"); deck viết "Spam Mass" 29 lần, 0 lần "khối lượng rác" (ghi chú 25 lần); bảng ký hiệu ghi chú dùng $\theta$ cho chỉ số chủ đề (note:51); mục tiêu ghi chú có 6 dòng (note:11–16). Đúng như báo cáo.

**Quyết định của điều phối viên:** **chấp nhận** báo cáo làm bảng phát hiện của bài. Mọi phát hiện ở trạng thái **mở**; deck chưa được sửa. Cột "phát hiện" ghi thời điểm phát hiện.

**Kết luận:** cần sửa — deck soạn 2026-10-14, trước khi ghi chú được viết lại (6ee9b3f, 2026-11-11): thiếu ví dụ xuyên suốt đồ thị bảy trang và ba Tình huống của ghi chú, ký hiệu và thuật ngữ lệch bảng ký hiệu ghi chú ($j$/$\theta$, "Spam Mass"/"khối lượng rác", "ma trận liên kết" hai nghĩa), mục tiêu 5 so với 6, recitation không có trang "Lời giải:", các trang "Ví dụ:" không có dòng "Tính …".

**Số phát hiện:** chặn bàn giao 0 · nghiêm trọng 1 · trung bình 13 · nhẹ 15.

| mức độ | trang chiếu | vấn đề | bằng chứng | đề xuất sửa | phát hiện |
|---|---|---|---|---|---|
| nghiêm trọng | lec04-s03-01…s03-06, lec04-s04-01…s04-05, lec04-s06-02 | Lệch ghi chú: ví dụ xuyên suốt cốt lõi của Mục 3–4 và hai Tình huống áp dụng cốt lõi không có trang phục vụ. Quy tắc: mạch mở bằng nhu cầu có số liệu; mạch kết luận trả lời bài toán có điều kiện bằng số. | Ghi chú dùng đồ thị bảy trang (G4 + cụm Y, P1, P2): Ví dụ 04.6 note:623–647 ($r^*_{\mathrm Y}=9/29$, A giảm từ $9/28$ xuống $3/29$), Ví dụ 04.7 note:718–733 ($x=38/1015$, $y=9/29$), Tình huống 04.2 note:1457–1497 ($s_{\mathrm Y}=43/81$, ba trang của cụm là ba trang duy nhất có $s>0$), Tình huống 04.3 note:1503–1520; outline nhãn `cốt lõi` cho topic-07 và topic-16. Deck chỉ có mô hình ký hiệu (html:354–474) và Spam Mass trên G4, nơi không có liên kết rác (html:560–615); s06-02 trả lời nhu cầu "khó thao túng" bằng "$s_A=s_C=1/5$ xa $1$: chưa cần rà soát" trên G4 (html:964). | Thêm sau s03-01 một trang "Ví dụ: cụm hai trang hỗ trợ gắn vào đồ thị bốn trang" (dữ kiện, hình `note-g4-cum-thao-tung.svg`, bảng $r^*$; A $3/29$, Y $9/29$); sau s03-05 một dòng "Kiểm trên đồ thị bảy trang: $x=38/1015$, $b=1/35$ cho $y=9/29$" (Ví dụ 04.7). Ở mạch 4 thêm một trang "Ví dụ: khối lượng rác trên đồ thị bảy trang" theo Tình huống 04.2 (hình `note-g4-cum-tin-cay.svg`, $s_{\mathrm Y}=43/81$, $s_{\mathrm P}=863/1395$, bốn trang G4 âm) và một dòng giả thiết bị vi phạm theo Tình huống 04.3 ($T=\{\mathrm C\}$: $s_{\mathrm Y}=7/81$). Viết lại gạch thứ ba của s06-02 bằng số của Tình huống 04.2. | 2026-11-13 |
| trung bình | lec04-s01-02 | Lệch ghi chú: mục tiêu học tập 5 mục, ghi chú 6 mục; nội dung mục tiêu khác. | html:36 "Lập phân phối dịch chuyển; tính PageRank theo chủ đề và cận sai số khi dừng." gộp mục tiêu 1–2 của note:11–12 và bỏ "Chứng minh tổng điểm được bảo toàn, phép lặp hội tụ …; ghép các véc-tơ chủ đề và đếm chi phí tiền tính, chi phí truy vấn"; html:36 mục 4 bỏ "xác định giới hạn của phép lặp qua véc-tơ riêng của $LL^{\mathsf T}$" (note:15); mục 2 bỏ "nêu các giả thiết của công thức" (note:13); mục 3 "nêu giới hạn diễn giải" thay "đọc dấu và độ lớn của chỉ số" (note:14). | Chép sáu mục tiêu của note:11–16, rút gọn câu chữ nhưng giữ động từ và đối tượng (tách mục 1 và mục 2; thêm "giới hạn qua véc-tơ riêng của $LL^{\mathsf T}$" vào mục HITS); sửa ghi chú diễn giả html:38 cho khớp sáu mục. Trang vẫn dưới trần 80. | 2026-11-13 |
| trung bình | lec04-s02-09, s02-11, s02-09a, s02-10, s06-05, s06-02 | Lệch ghi chú: ký hiệu chỉ số chủ đề; Quy tắc: một ký hiệu một nghĩa. | Deck: "từ đây $j=1,\ldots,k$ chỉ chủ đề" (html:275), $v^{(j)}$, $r^{(j)}$, $w_j$, $K_j$ (html:285, 295, 307, 939, 964), trong khi $j$ là trang nguồn ở s02-05/s02-06 (html:218, 231–233) và ghi chú diễn giả html:278 phải giải thích đổi nghĩa. Ghi chú dùng $\theta$: note:51–52, 430; outline:481 (D4). | Đổi mọi chỉ số chủ đề thành $\theta$: $v^{(\theta)}$, $r^{(\theta)}$, $w_\theta$, $K_\theta$, $\sum_\theta$; s02-09 dòng "Ký hiệu:" thành "$k$ chủ đề; $\theta=1,\ldots,k$ chỉ chủ đề, $i$ chỉ trang, $t$ chỉ vòng"; bỏ câu đổi nghĩa $j$ ở html:278. | 2026-11-13 |
| trung bình | lec04-s01-02, s01-05, s01-08, mach-4 (lec04-s04-00), s04-04…s04-07, s06-01, s06-05, s06-06 | Lệch ghi chú: thuật ngữ. Ghi chú gọi chỉ số là "khối lượng rác (spam mass)"; deck dùng "Spam Mass" làm tên tiếng Việt, kể cả tiêu đề mạch và tiêu đề trang. | note:870, 892 "*Khối lượng rác* (spam mass)"; review-log:804 ghi là sai khác chưa sửa. Deck: html:36, 43, 52, 497, 499, 606 "Chỉ số Spam Mass", 617 "Chi phí: Spam Mass", 627, 941, 954, 996. | Thay bằng "khối lượng rác"; lần đầu (s04-05): "*Khối lượng rác* (spam mass)". Tiêu đề mạch 4: "TrustRank và khối lượng rác" (khớp tiêu đề Mục 4 note:816); s04-05 "Khối lượng rác"; s04-06 "Chi phí: khối lượng rác"; s04-07 "Câu hỏi về khối lượng rác"; câu s04-07 "ở trang Chỉ số Spam Mass" bỏ (xem dòng chỉ đường). | 2026-11-13 |
| trung bình | lec04-s05-06, mach-5 (lec04-s05-00) | Lệch ghi chú: "ma trận liên kết" mang hai nghĩa. Ghi chú: ma trận liên kết là $M_0$, ma trận kề là $L$. | note:45 "$M_0$ … ma trận liên kết"; note:59, 1014 "*ma trận kề* (adjacency matrix) $L$". Deck tiêu đề html:820 "Ma trận liên kết của HITS" trong khi dòng đầu html:821 viết "$L$ là ma trận kề"; từ khóa mạch html:641 "Ma&nbsp;trận&nbsp;liên&nbsp;kết". | Tiêu đề s05-06: "Ma trận kề của HITS"; dòng đầu "$L$ là ma trận kề (adjacency matrix): …"; từ khóa mạch 5 "Ma trận kề". | 2026-11-13 |
| trung bình | lec04-s04-01 | Lệch ghi chú: định nghĩa tập tin cậy. Deck đồng nhất tập tin cậy với tập hạt giống; thiếu tên giả thiết. | html:506 "tập dịch chuyển $T$ gồm các trang tin cậy (tập hạt giống, seed set)"; note:829 "Một *tập hạt giống* (seed set) là một tập trang được đưa cho người đánh giá; phần của nó được xác nhận không phải rác là *tập tin cậy* (trusted set) $T$"; note:840 "*giả thiết cách ly gần đúng* (approximate isolation)". Deck html:507 "Giả thiết: trang tin cậy hiếm khi trỏ tới trang rác." | Câu thay: "TrustRank là PageRank theo chủ đề với tập dịch chuyển $T$, *tập tin cậy* (trusted set): phần của tập hạt giống (seed set) được người đánh giá xác nhận không phải rác." Dòng giả thiết: "**Giả thiết:** cách ly gần đúng (approximate isolation): trang của $T$ hiếm khi trỏ tới trang rác." Sửa ghi chú diễn giả html:510 ("Các hạt giống được đánh giá …") cho cùng nghĩa. | 2026-11-13 |
| trung bình | lec04-s05-08, lec04-s05-09 | Quy tắc: cụm thuật toán HITS không có trang tính đúng (quy nạp); Lệch ghi chú: phát biểu giới hạn khác Định lý 04.22, ví dụ giới hạn trên G5 chỉ nằm trong ghi chú diễn giả. | Ghi chú: Mệnh đề 04.20 (chuẩn hóa luôn xác định, quy nạp) note:1122–1144; Định lý 04.22 note:1187–1199 với giả thiết "trị riêng lớn nhất là đơn; $h^0$ có mọi thành phần dương"; Ví dụ 04.13 note:1234–1269 ($h^*\approx(1;0{,}3583;0;0{,}7165;0)$). Deck: lập luận dương chỉ ở ghi chú diễn giả html:875; html:885 "trị riêng lớn nhất có không gian riêng một chiều; $h^0$ có thành phần theo vector riêng ấy"; giới hạn G5 chỉ ở html:890; html:889 "Đây là phác thảo điều kiện đủ, không phải chứng minh phổ tổng quát", nguồn html:891 "phác thảo có điều kiện". | Thêm trang "Tính đúng: HITS" sau s05-08: "**Bất biến:** $h^t_i>0$ với mọi trang có cạnh ra, $h^t\ge0$" → bước uy tín → bước trung tâm → "Kết luận: $a^t$, $h^t$ xác định, giá trị lớn nhất bằng 1" (Mệnh đề 04.20). Ở s05-09 dùng giả thiết của Định lý 04.22 ("trị riêng lớn nhất $\lambda_1$ của $LL^{\mathsf T}$ đơn; $h^0$ có mọi thành phần dương"), thêm một dòng "Trên G5: $h^*\approx(1;\,0{,}3583;\,0;\,0{,}7165;\,0)$" lên mặt trang; bỏ câu "phác thảo …" và chữ "phác thảo có điều kiện" ở dòng nguồn. | 2026-11-13 |
| trung bình | lec04-s01-04, lec04-s01-05, lec04-s06-02 | Lệch ghi chú: ví dụ số mở bài (Ví dụ 04.1) và phép tính dung lượng của Tình huống 04.1 không có trên deck; Quy tắc: trang Vấn đề trung tâm nêu bài toán dữ liệu lớn bằng số; mạch kết luận nhắc lại tình huống mở đầu bằng số. | Ví dụ 04.1 note:87–99 ($10^9\cdot8\cdot10^9=8\cdot10^{18}$ byte; $k=16$: $2\cdot1{,}28\cdot10^{11}$ byte; ít hơn khoảng $3\cdot10^7$ lần); Tóm tắt note:1530 "$2{,}56\cdot10^{11}$ byte thay cho $8\cdot10^{18}$ byte"; Tình huống 04.1 note:1435–1455. Deck html:74 "Quy mô minh họa của MMDS: khoảng một tỷ người dùng, mỗi vector nhiều tỷ thành phần."; html:51 không có số byte; html:965 "$k$ vector thay một tỷ vector riêng". | s01-04: thay dòng html:74 bằng "$10^9$ người dùng, $n=10^9$ trang, 8 byte một điểm: $10^9\cdot8\cdot10^9=8\cdot10^{18}$ byte."; Kết luận: "$k=16$ chủ đề: $2{,}56\cdot10^{11}$ byte, ít hơn khoảng $3\cdot10^7$ lần." s01-05 dòng Nhu cầu thêm "$8\cdot10^{18}$ byte". s06-02 Kết luận: "16 véc-tơ chủ đề cùng trọng số: $2{,}56\cdot10^{11}$ byte thay $8\cdot10^{18}$ byte; …". | 2026-11-13 |
| trung bình | lec04-s02-11, lec04-s02-09a | Lệch ghi chú: thiếu ví dụ số của phép ghép (Ví dụ 04.5, cốt lõi) và thứ tự khái niệm Mục 2.4–2.5 đảo. | Ví dụ 04.5 note:432–449 ($w=(1/3,2/3)$, $v=(1/6,1/3,1/6,1/3)$, $r^*_v=(3/10,11/45,19/90,11/45)$ bằng hai cách). Ghi chú: 2.4 Ghép (Mệnh đề 04.6) note:426 trước 2.5 Chi phí tiền tính và truy vấn note:499; deck đặt s02-11 "Tiền tính và xử lý truy vấn" (html:282) trước s02-09a "Tính tuyến tính" (html:292), ghi chú diễn giả html:288 phải nói "điều này cần được chứng minh". | Đổi thứ tự: s02-09 → s02-09a (Mệnh đề) → trang mới "Ví dụ: ghép chủ đề {B, D} với PageRank toàn cục" (dữ kiện, "Tính $r^*_v$ trực tiếp và bằng ghép", bảng A, B, C, D, kết quả $(3/10,11/45,19/90,11/45)$) → s02-11 → s02-10 → s02-14. | 2026-11-13 |
| trung bình | lec04-s02-02, s02-03, s02-04, s04-03, s04-04, s05-03, s05-04, s05-05 | Quy tắc (quy ước tác giả 2026-10-28/29): trang "Ví dụ: …" phải có dòng "Tính …". | Không trang ví dụ nào có dòng "Tính": html:112–117, 125, 170, 528, 562 (dòng "Nhu cầu:" thay vì "Tính"), 668, 719, 770. | Thêm một dòng "Tính …" ngay sau dữ kiện, ví dụ s02-03 "Tính $r^1=\beta M_0r^0+(1-\beta)v$."; s04-04 "Tính $r_i-\rho_i$ cho bốn trang." (thay "Nhu cầu:" ở html:562 vì nhãn này thuộc trang bài toán); s05-03 "Tính $\tilde a=L^{\mathsf T}h^0$ rồi $a^1=N(\tilde a)$." | 2026-11-13 |
| trung bình | lec04-s07-01, s07-02, s07-03 | Quy tắc (quy ước tác giả 2026-10-28/29; nguyên tắc 6): mỗi bài recitation có trang "Lời giải:" riêng cùng tiêu đề; ghi chú diễn giả có hướng dẫn chấm. Quyết định cũ: outline:106 (2026-10-14) "lời giải thuộc ghi chú" — trái quy ước mới. | Ba trang chỉ có đề (html:1009–1061); lời giải chỉ trong `<aside>` (html:1013–1020, 1028–1041, 1051–1058); không có tiêu chí chấm. Lời giải tương ứng: ex:74–96 (04.9), ex:117–157 (04.10), ex:258–284 (04.13). | Thêm sau mỗi trang đề một trang cùng tiêu đề, mở bằng "**Lời giải:**" (04.9: hai $v$, đối xứng B–D, $r=(3/7,4/21,4/21,4/21)$ và $(27/70,6/35,19/70,6/35)$; 04.10: hai cặp phương trình, $y=x+b$ và $y=\frac{(2-\beta)(x+b)+\beta mb}{(1-\beta)(2+\beta)}$; 04.13: $LL^{\mathsf T}=\mathrm{diag}(2,1,\ldots,1,0)$, $h^*$, $a^*$, $n=1,2$). Ghi chú diễn giả trang đề: tiêu chí chấm theo bước (lập $v$/phương trình, khử đối xứng, nghiệm, kiểm tổng). Kiểm trần âm tiết cho trang lời giải. | 2026-11-13 |
| trung bình | lec04-s03-01, lec04-s04-01 (mạch 3, 4) | Quy tắc (quy ước tác giả 2026-10-28/29): sau trang tiêu đề mạch có một trang bài toán có hình minh họa; trang đầu mạch nêu nhu cầu bằng số liệu của ghi chú. | s03-01 (html:354–364) không có hình, không có số; mạch 4: s04-01 (html:503–513) có hình `tap-tin-cay.svg` nhưng không có số. Ghi chú mở Mục 3 bằng A $9/28$ và Ví dụ 04.6 (note:615–651), mở 4.2 bằng ngưỡng TrustRank đánh dấu C trước vì $\rho_{\mathrm C}=19/105$ (note:872). | s03-01: thêm hình `note-g4-cum-thao-tung.svg` và dòng "Một cạnh $\mathrm C\to\mathrm Y$ và hai trang hỗ trợ: $r^*_{\mathrm Y}=9/29$, lớn nhất trong bảy trang; A giảm từ $9/28$ xuống $3/29$." (có thể gộp với trang ví dụ của dòng nghiêm trọng). s04-01 hoặc s04-04: dòng nhu cầu "Ngưỡng trên TrustRank đánh dấu C trước ($\rho_{\mathrm C}=19/105$) dù $r_{\mathrm C}=r_{\mathrm B}=19/84$." | 2026-11-13 |
| trung bình | lec04-s06-06, lec04-s06-02 (mạch kết luận) | Quy tắc: mạch kết luận có câu nối bài sau; Lệch ghi chú: nguồn của deck khác nguồn của ghi chú. | Ghi chú nối Bài 05 (Jaccard, MinHash; MMDS §5.3.4) và Bài 14 (chỉ mục ngược): note:1522–1525, 1530. Deck không có câu nối nào. Deck dẫn Teufel (2012) html:993, 996, ghi chú không dẫn; ghi chú dẫn BHK §3.7, §3.9.4 (note:1603, cơ sở của Định lý 04.22) và trang chiếu MMDS phần hai (note:1601), deck không dẫn. | Thêm một dòng cuối s06-06 (hoặc s06-02): "Bài 05: độ tương đồng Jaccard, MMDS dùng để suy chủ đề của truy vấn, ước lượng bằng chữ ký MinHash." Dòng nguồn: bỏ Teufel, thêm "Blum, Hopcroft, Kannan, *Foundations of Data Science*, §3.7, §3.9.4 (giới hạn HITS)" và trang chiếu MMDS Chương 5 phần hai; thêm liên kết tệp bài tập (`material-viewer.html?doc=materials/lec-04/exercises.md&deck=…`). | 2026-11-13 |
| trung bình | lec04-s03-02, lec04-s03-04, lec04-s07-02 | Quy tắc (nguyên tắc 6): nhãn hình SVG ≥ 18 px khi chiếu 1280×720. | Đo bằng Playwright ở 1280×720 (cỡ chữ SVG × độ rộng hiển thị / viewBox): `hinh-5-16-cum-thao-tung.svg` 14,1 px (nhãn "ngoài quyền tác động", "đóng góp từ ngoài vào đích", H₁…Hₘ, font-size 20–22 trên viewBox 1100, hiển thị 776 px); `luong-hang-trong-cum.svg` 15,5 px ("m trang hỗ trợ", "mỗi trang điểm p", font-size 26, viewBox 900, hiển thị 537 px); `ho-tro-tu-khuyen.svg`, `ho-tro-khuyen-va-dich.svg` 17,0 px (viewBox 400, hiển thị 227 px). Ảnh: `shots-04/lec04-s03-02@1600.png`, `lec04-s07-02@1600.png`. | Tăng font-size trong bộ sinh hình (`tools/courses/ds-foundation-algorithms/2627-1/img/lec-04/…`) lên ≥ 26 (hinh-5-16), ≥ 30 (luong-hang), ≥ 32 (hai hình biến thể), hoặc nới cột hình (`l04-split-65` → toàn chiều rộng cho s03-02; s07-02 xếp hai hình dọc). | 2026-11-13 |
| nhẹ | toàn deck (69 chỗ, ví dụ html:28, 52, 72, 74, 278, 299, 886, 964) | Lệch ghi chú: chính tả thuật ngữ "vector"; ghi chú viết "véc-tơ" (note:12, 68 và toàn chương; outline:469 D5). Deck mẫu 09 cũng viết "vector" (4 chỗ), nên điều phối viên quyết. | `grep`: deck 04 có 69 "vector", 0 "véc-tơ". | Đổi "vector" → "véc-tơ" trên mặt trang và ghi chú diễn giả nếu áp chuẩn ghi chú; `Quy ước: véc-tơ cột`. | 2026-11-13 |
| nhẹ | lec04-s01-07, lec04-s02-08 | Lệch ghi chú: tiên quyết. Deck không nhắc lại kết quả Bài 03 dùng ở mạch 2 và 5 (tính co, Bổ đề 03.14, $\bar M$, định lý phổ); $\bar M$ giới thiệu bằng "Ký hiệu:" như ký hiệu mới. Ghi chú diễn giả còn "Bài 03 viết $T_{\max}$" trong khi ghi chú Bài 03 viết $K$. | note:26–35 (tiền đề $\bar M$, Định lý 03.15, Hệ quả 03.16, định lý phổ); html:260 "**Ký hiệu:** $\bar M$ là $M_0$ với mỗi cột nút cụt thay bằng $u$"; html:30 "số vòng tối đa viết $K$ (Bài 03 viết $T_{\max}$)"; ghi chú Bài 03 có 0 chỗ `T_{\max}` (deck 03 có 5). Ký hiệu $M_0$, $\bar M$ của deck 04 khớp deck và ghi chú 03. | s01-07 thêm "**Nhắc lại:** $\bar M=M_0+u\,\mathbf 1_{\mathcal D}^{\mathsf T}$ không âm, mọi cột tổng 1; $F$ co hệ số $\beta$ theo $\lVert\cdot\rVert_1$ (Bài 03)." (hoặc đổi nhãn html:260 thành "Nhắc lại:"); bỏ vế "(Bài 03 viết $T_{\max}$)". | 2026-11-13 |
| nhẹ | lec04-s02-08, lec04-s05-07, lec04-s06-05 | Lệch ghi chú: ký hiệu khác bảng ký hiệu. | html:261 $F(r)$, $r^*$ (ghi chú $F_v$, $r^*_v$, note:48–49); html:262 $\Delta$ (ghi chú $\Delta_t$, note:50); ghi chú diễn giả html:266 $\bar M=M_0+uz^{\mathsf T}$ và $p,q$ là véc-tơ (ghi chú $\mathbf 1_{\mathcal D}$; $p$ là điểm trang hỗ trợ, $q_i$ điểm ghép, note:53–55); html:850 $N(q)$ (ghi chú $N(z)$, note:61); html:942 $\lambda_{\max}$ (ghi chú $\lambda_1$, note:63). | Dùng $F_v$, $r^*_v$, $\Delta_t$, $\mathbf 1_{\mathcal D}$, $N(z)$, $\lambda_1$; trong ghi chú diễn giả s02-08 đổi $p,q$ thành $r,r'$ như Định lý 04.5(a). | 2026-11-13 |
| nhẹ | lec04-s04-05, lec04-s04-07 | Lệch ghi chú: cách đọc chỉ số và tên nền so sánh. | html:607 "Spam Mass là tỷ lệ của $r_i$ không được tập tin cậy giải thích"; note:898 "$s_i$ là phần của PageRank $r_i$ bị mất khi bước dịch chuyển chỉ đi vào tập tin cậy"; html:628 "PageRank không dịch chuyển, MMDS Ví dụ 5.2", ghi chú gọi là "lặp thô $r=(1/3,2/9,2/9,2/9)$ (Ví dụ 03.6, $\beta=1$)" note:922. Các số ($-23/95$, $1/5$, $13/70$) đúng. | "**Định nghĩa.** Với $r_i>0$, khối lượng rác là phần của $r_i$ bị mất khi dịch chuyển chỉ vào $T$: $s_i=1-\rho_i/r_i$." s04-07: "$r_C=2/9$ (lặp thô, $\beta=1$)". | 2026-11-13 |
| nhẹ | lec04-s03-01, s03-02, s05-01 | Lệch ghi chú: tên tiếng Anh và định nghĩa lần đầu. | html:357 "Liên kết rác (link spam) là liên kết tạo ra chỉ để tăng điểm" (note:654 "… để tăng PageRank của một trang hơn mức nội dung của trang đó"); html:367 thiếu "còn gọi là trại thư rác", "trang đích (target page)", "trang hỗ trợ (supporting pages)" (note:656); html:649 thiếu tên đầy đủ "hyperlink-induced topic search" (note:3). | Viết lại theo note:654, 656; s05-01 "Thuật toán tìm kiếm theo chủ đề dựa trên siêu liên kết (hyperlink-induced topic search, HITS)". | 2026-11-13 |
| nhẹ | lec04-s02-05, s02-06, s05-08, s05-10, s02-10 | Lệch ghi chú: đặc tả thuật toán; Quy tắc: câu chi phí trước bảng, đọc giả mã trên mặt trang. | html:215 Đầu vào "đồ thị $G=(V,E)$" (note:243 "danh sách kề … $\mathrm{out}[j]$"); giả mã trả "(r, đạt ngưỡng)" (html:236) thay "(r, t, Δ, …)" (note:282); s05-08 không có dòng đọc giả mã trên mặt trang (html:861–872); s05-10 "$2\ell+\Theta(n)$" (html:897), ghi chú đếm $8n+2\ell$ (note:1102); s02-10, s05-10 không có câu chi phí trước bảng. | Đầu vào "danh sách kề $\mathrm{out}[j]$ của $G$ …"; trả $(r,t,\Delta)$; s05-08 thêm dòng "Lượt cạnh thứ hai dùng $a$ vừa chuẩn hóa; phép chia luôn xác định khi có ít nhất một cạnh."; s05-10 tổng "$8n+2\ell=\Theta(n+\ell)$"; một câu chi phí trước mỗi bảng ("Mỗi vòng duyệt $\ell$ cạnh hai lần và $n$ trang một số lần cố định."). | 2026-11-13 |
| nhẹ | lec04-s06-04 | Lệch ghi chú: câu tự kiểm tra 4 không có trong ghi chú; câu (c), (d), (e) của Bài tập 04.7 không dùng. | html:983 câu 4 "Một hệ thống thay mọi Spam Mass âm bằng $0$ …"; ghi chú Bài tập 04.7 note:1398–1406 có (c) $T=V\Rightarrow s_i=0$, (d) HITS trên đồ thị bảy trang, (e) hai bản sao G4. Các câu 1, 2, 3, 5 khớp Bài tập 04.3(a), 04.7(a)(b), 04.8 (vòng một). | Thay câu 4 bằng Bài tập 04.7(c): "$T=V$: chứng minh khối lượng rác của mọi trang bằng 0." với lời giải note:1421 trong ghi chú diễn giả. | 2026-11-13 |
| nhẹ | lec04-s01-04, s01-05, s02-01, s02-02, s02-04, s02-11, s03-01, s03-06, s04-01, s04-04, s04-05, s05-02, s05-05, s05-09, s06-06 | Quy tắc (văn phong tác giả, `no-ai-slop` Detect): rào đón về vị thế đoạn văn, câu xuất xứ số liệu, đính chính sách trong ghi chú diễn giả, lời chú của người soạn. | Mặt trang html:74 "Quy mô minh họa của MMDS"; ghi chú: html:54 "là quy mô minh họa của MMDS"; html:106 "Đây là giả định ý nghĩa của mô hình, không phải một phép phân loại chắc chắn."; html:119 "Khởi tạo bằng $v$ là lựa chọn theo ví dụ sách"; html:209 "Việc các vòng đầu tiến gần nghiệm là quan sát"; html:288 "Ví dụ “jaguar” chỉ minh họa hai ngữ cảnh, không ấn định trọng số số học."; html:361 "Phân tích chỉ mô tả tác động của một cấu trúc xác định"; html:471 "… MMDS diễn đạt cùng hệ số này là … “360%” … Đây là hệ số của một mô hình đại số, không phải số đo hiệu quả trên hệ tìm kiếm hiện hành."; html:510 "Vector kết quả không chứng nhận nội dung của từng trang."; html:601–602 "Hình 5.17 của sách dùng … bảng này tính lại …", "tính lại cùng β = 4/5"; html:612 "MMDS Ví dụ 5.12 tính với PageRank không dịch chuyển …"; html:662 "Khởi tạo toàn $1$ là quy ước thuật toán sách"; html:815 "là quan sát của ví dụ, chưa phải chứng minh cho mọi đồ thị"; html:889 "Đây là phác thảo điều kiện đủ, không phải chứng minh phổ tổng quát."; html:996 "Sai khác có chủ ý so với sách: …", "Stanford CS246 và giáo trình của Teufel chỉ dùng để đối chiếu cách minh họa; mọi hình được vẽ lại." | Xóa các câu trên (xuất xứ và đính chính sang `review-log.md`, đã có ở review-log:798). Thay bằng nội dung dương: html:209 "Định lý hội tụ ở trang sau cho bảo đảm trên mọi đồ thị." → cắt hẳn; html:471 giữ "Với $\beta=17/20$, hệ số của $x$ là $400/111$; hạng từ hỗ trợ là $(17/37)(m/n)$."; html:815 "Trung tâm của C và uy tín của E giảm vì chỉ dựa vào nhau qua cạnh C→E." (note:1057). | 2026-11-13 |
| nhẹ | lec04-s01-07, s02-04, s02-11, s03-08, s04-07, s05-11 | Quy tắc: không chỉ đường/dẫn tới trang khác trừ khi người đọc phải mở để lấy số. | Mặt trang html:629 "khác $s_C=1/5$ ở trang Chỉ số Spam Mass" (số đã ghi tại chỗ); ghi chú: html:30 "được nhắc lại ngay trước nơi dùng, ở trang hội tụ và cận sai số"; html:209 "Cách giải này được dùng lại trong bài tập cuối bài."; html:489 "hướng đổi cách tính điểm ở trang trước dẫn tới TrustRank"; html:920 "phần tổng kết đặt HITS cạnh …". | Mặt trang: "Tính $s_C$; nêu đại lượng làm kết quả khác $s_C=1/5$ (nền cùng $\beta=4/5$)." Cắt các câu chỉ đường trong ghi chú diễn giả; câu nối nêu giới hạn tạo nhu cầu kế tiếp, không nêu vị trí trang. | 2026-11-13 |
| nhẹ | lec04-s04-03, lec04-s06-02 | Quy tắc (`no-ai-slop` Detect: colon reveal; một dòng kết). | html:554 "cùng $v$, cùng nghiệm như ví dụ theo chủ đề; chỉ khác: $T$ là tập trang đáng tin."; html:964 "$s_A=s_C=1/5$ xa $1$: chưa cần rà soát; …" (hai dấu hai chấm trong một gạch). | html:554 "**Kết luận:** $v_T$ trùng $v$ của ví dụ theo chủ đề nên $\rho$ trùng $r^*_v$; $T$ mang nghĩa tập tin cậy."; html:964 "… $s_A=s_C=1/5$, xa $1$, nên chưa cần rà soát; …". | 2026-11-13 |
| nhẹ | lec04-s03-08, s05-11, s02-03 | Quy tắc (`no-ai-slop` Detect: summary-recap; ghi chú diễn giả lặp mặt trang). | html:489 "Cả hai câu cho thấy cụm thao túng làm tăng điểm theo cấu trúc"; html:920 "Ba câu cho thấy HITS cộng điểm theo cạnh và tách hai vai trò"; html:164 lặp lại bảng $r^1$ đã trên mặt trang. | Cắt câu tóm tắt; ghi chú s02-03 giữ phần giải thích $M_0r^0=(1/4,\dots)$ và bỏ dòng cộng tổng đã có trên mặt trang. | 2026-11-13 |
| nhẹ | lec04-s02-09, s02-11, s04-01, s04-02a, s04-05, s05-02, s05-08, s05-09 | Quy tắc: ghi chú diễn giả 40–150 âm tiết (trừ chứng minh/lời giải). review-log:728 để "mở". | `density.json`: s02-09 172, s02-11 227, s04-01 162, s04-02a 161, s04-05 155, s05-02 183, s05-08 186, s05-09 176. (s02-08 215, s03-05 182, s03-08 160, s05-11 153, s06-04 245, s07-* ≤ 230 là chứng minh/lời giải, dưới 250.) | Rút về ≤ 150 khi xóa các câu rào đón và chỉ đường ở hai dòng trên. | 2026-11-13 |
| nhẹ | mach-2 (lec04-s02-00), mach-6 (lec04-s06-00) | Quy tắc: ghi chú trang tiêu đề mạch 40–100 âm tiết. | `density.json`: mach-2 114 (html:97), mach-6 109 (html:932). | Cắt liệt kê "hai vòng trên G4, đặc tả, giả mã, …" ở html:97 và câu cuối html:932. | 2026-11-13 |
| nhẹ | lec04-s02-01, lec04-s04-01 | Quy tắc (quy ước 2026-10-28/29): hình của trang bài toán minh họa vấn đề cần giải. Hai hình hiện vẽ lời giải (nhánh dịch chuyển vào $S$; tập $T$ lan điểm), không vẽ vấn đề. | html:102 `hai-nhanh-di-chuyen.svg`; html:506 `tap-tin-cay.svg`. | Chấp nhận nếu điều phối viên coi là đủ; nếu không, dùng `luu-vector-theo-chu-de.svg` hoặc hình G4 với một thứ tự chung cho hai ngữ cảnh ở s02-01. | 2026-11-13 |
| nhẹ | lec04-s04-04, lec04-s04-05 | Lệch ghi chú: thiếu tính chất kiểm $\sum_ir_is_i=0$ và câu "chỉ số không thể dương ở mọi trang". | note:886, 916, 919. Deck chỉ có "Tổng các hiệu bằng 0" trong ghi chú diễn giả html:601. | Thêm vào ghi chú diễn giả s04-05: "$\sum_ir_is_i=\sum_i(r_i-\rho_i)=0$, nên có trang $s_i>0$ thì có trang $s_i<0$." | 2026-11-13 |

### Đã kiểm, không lỗi / bác bỏ cờ quét

- **Cờ tràn `overflow_1600` của lec04-s02-05, lec04-s04-02a: bác bỏ (cờ giả).** Phần tử vượt khung là `path` bên trong SVG của `\underbrace` KaTeX (rộng 19 735 px, bị viewBox cắt). Ảnh `shots-04/lec04-s02-05@1600.png`, `lec04-s04-02a@1600.png`: công thức và ba chú thích (1)(2)(3) nằm gọn trong khung, không chồng lấn.
- **Cờ `disp_gt3` lec04-s07-02 = 5: bác bỏ.** Năm khối `$$` nằm trong ghi chú diễn giả (html:1030–1040); mặt trang có 0 công thức hiển thị (ảnh `lec04-s07-02@1600.png`). Tương tự s07-01, s07-03 (3 khối đều ở ghi chú).
- **Mật độ `over60`:** s01-02 78 (mục tiêu), s06-05 75, s06-01 69 (hai bảng tổng kết), s06-02 77 (trang trả lời, storyboard:116 xếp trần 80), s07-01 65 (đề recitation): đều trần 80, không vượt; s01-05 = 60. Không trang nào vượt 1,5× trần. Dòng: ngoại lệ bảng vết/bảng chi phí ghi ở storyboard:118; s03-05 có 3 khối công thức (bằng trần).
- **Cấu trúc:** bìa có câu luận đề (html:16); "Tiên quyết và quy ước" có "Nhắc lại:" và "Ký hiệu:" (html:24–28); "Nội dung" đánh số 1–7 khớp `#/1…7` và có "Đọc trước:" (html:43–44); "Vấn đề trung tâm" có câu trả lời từng mạch (html:51–52); 6 trang tiêu đề mạch đúng `mach-2…7`, dòng dẫn khuôn "Muốn …, phải …" 20–23 âm tiết, từ khóa ≤ 5, tên khác tiêu đề trang nội dung đầu; mỗi mạch nội dung có trang "Câu hỏi:" có lời giải trong ghi chú diễn giả (s02-12, s03-08, s04-07, s05-11; mở đầu s01-06); mạch kết luận có hai bảng, trang trả lời, "Câu hỏi tự kiểm tra" mở bằng "Câu hỏi: trả lời và nêu kết quả đã dùng." (html:973, 982), trang nguồn có ghi công MMDS và liên kết viewer (html:992, 994). Không "chúng ta"/"ta thấy"/"rõ ràng"/"hãy", không mã nội bộ, không thời lượng trên mặt trang và ghi chú diễn giả; nhãn in đậm đều thuộc danh sách cho phép.
- **Ký hiệu ma trận so Bài 03:** $M_0$ (cột là trang nguồn, $1/d_j$) và $\bar M$ (cột nút cụt thay bằng $u$) của deck 04 khớp ghi chú 03 (30 chỗ $\bar M$, 101 chỗ $M_0$), deck 03 và bảng ký hiệu note:45; $\ell$ cho số cạnh, $K$ cho số vòng khớp note:43, 50. Lệch nhỏ còn lại ghi ở dòng "nhẹ" về ký hiệu.
- **Tính lại các số trên deck (đều đúng):** $1/10$ (s01-06); bảng $r^1$, $r^2$, $r^3$, $r^*=(9/35,59/210,19/105,59/210)$ (s02-03, s02-04, khớp note:217–222); $r^3_{\mathrm C}=23/125$, $\Delta_1=4/25$, cận $16/25$, sai số thật $8/175$ (s02-12, khớp Ví dụ 04.4); $400/111\approx3{,}6036$, $17/37\approx0{,}45946$ (s03-06); $100/19$, $9/19$ (s03-08, khớp Bài tập 04.4(a)); bảng hiệu $9/140$, $-23/420$, $19/420$ và $s=1/5$, $-23/95$ (s04-04, s04-05, khớp Ví dụ 04.9–04.10); $s_C=13/70$ với nền lặp thô (s04-07, khớp Nhận xét 04.15); vết HITS $a^1$, $h^1$, $a^2$, $h^2$ (s05-03…05, khớp Ví dụ 04.11–04.12); $M_0\mathbf 1=(1/2,5/6,5/6,5/6,1)$ (s05-06); $41/49$, $47/87$, $1/49$ (s05-11, khớp Bài tập 04.6); giới hạn G5 (s05-09 ghi chú, khớp Ví dụ 04.13); câu tự kiểm tra 3 $y=x_\rho/(1-\beta^2)$ và 5 $a^1=(1,1,1,1)$ (khớp Bài tập 04.7(b), 04.8).
- **Recitation ↔ `exercises.md`:** s07-01 ↔ 04.9 (MMDS 5.3.1, §5.3.5, tr.199; $(3/7,4/21,4/21,4/21)$, $(27/70,6/35,19/70,6/35)$); s07-02 ↔ 04.10 (5.4.1(a, c), §5.4.6, tr.203–204; hai nghiệm chính xác và xấp xỉ trùng ex:118–151); s07-03 ↔ 04.13 (5.5.2, §5.5.3, tr.208; Hình 5.9, tr.189; $h^t$, $a^t$, $h^*$, $a^*$, $n=1,2$ trùng ex:260–281). Số bài, mục, trang ghi trên trang đề.
- **Dẫn chiếu:** deck không dẫn số khối `04.k` nào (refcheck 0/0), nên không có dẫn chiếu sai khối; các dẫn MMDS (Ví dụ 5.10, 5.11, 5.12, 5.15; Hình 5.1, 5.15, 5.16, 5.18; Bài 5.3.1, 5.4.1, 5.5.2) khớp tài liệu tham khảo note:1600. Dẫn "câu tự kiểm tra 1–5" trong ghi chú diễn giả s01-02 trỏ đúng s06-03/s06-04.
- **Trình duyệt (Playwright, máy chủ 8796):** 26 trang chụp ở 1600×900 và 390×844 (`shots-04/`); không tràn khung thật ở 1600; cỡ chữ thân ≥ 20 px ở 1600 (≈ 0,8 em); 390 không cuộn ngang (khớp `check.json`). `check.json`: 0 lỗi console, 0 request hỏng, 0 `.katex-error`, 0 `fragment`, `style_blocks=1` là thẻ do runtime chèn.

md5 lúc kết thúc: deck `f2c50550`, ghi chú `857b7893`, `exercises.md` `7bdbe214` (trùng lúc bắt đầu).

### Quyết định của người dùng (2026-11-13)

- Quyết định của người dùng (2026-11-13): thống nhất thuật ngữ "véc-tơ" cho deck và ghi chú (tên tiếng Anh "vector" chỉ trong ngoặc ở lần dùng đầu). Deck 04 viết "vector" (77 chỗ): đổi thành "véc-tơ"; phát hiện nhẹ về thuật ngữ này đóng theo quyết định. Ghi chú 04 còn 1 chỗ "vector": kiểm khi sửa.

## Sửa deck theo bảng phát hiện 2026-11-13

**Tác tử.** Vai trò: tác tử sửa deck Bài 04 (writer), `no-ai-slop` chế độ Edit, tự kiểm theo `eval.md`. Loại, mô hình và effort: điều phối viên ghi theo lời gọi công cụ. Căn cứ: bảng phát hiện ở mục trên (29 dòng), quyết định người dùng 2026-11-13, quyết định điều phối viên G1–G18 và D04, ghi chú `materials/lec-04/lecture-note.md` và `exercises.md` (không sửa). Không commit.

**Kết quả.** Deck 63 → 72 trang (65 trang giảng, 120 phút; 7 trang bài tập, 60 phút); bảy mạch 8/16/11/10/13/7/7. Thêm 9 trang: `lec04-s02-13`, `lec04-s03-01a`, `lec04-s03-05a`, `lec04-s04-08`, `lec04-s04-09`, `lec04-s05-08a`, `lec04-s07-01a`, `lec04-s07-02a`, `lec04-s07-03a`. Không bỏ, gộp hay đổi mã trang nào; đổi thứ tự: `lec04-s02-09a` lên trước `lec04-s02-11`, `lec04-s04-07` xuống cuối mạch 4. Storyboard và outline cập nhật ở mục cùng tên.

**Xuất xứ dữ liệu.** Đồ thị bảy trang (G4 thêm cạnh $\mathrm C\to\mathrm Y$ và cụm Y, $\mathrm P_1$, $\mathrm P_2$) là ví dụ do ghi chú dựng trên G4 theo mô hình MMDS §5.4.2 (Ví dụ 04.6, 04.7, Tình huống 04.2, 04.3), không phải số liệu của sách. Lượt này tính lại bằng phân số chính xác mọi số đưa lên deck: PageRank $(3/29,19/203,19/203,19/203,9/29,31/203,31/203)$; TrustRank và khối lượng rác với $T=\{\mathrm B,\mathrm D\}$, $\{\mathrm B,\mathrm C,\mathrm D\}$, $\{\mathrm C\}$ (khớp note:1471–1511; $s_{\mathrm P}$ với $T=\{\mathrm C\}$ bằng $359/1395\approx0{,}26$, deck chỉ ghi $\approx0{,}26$ như ghi chú); Ví dụ 04.5 $(3/10,11/45,19/90,11/45)$; Bài tập 04.9 $(3/7,4/21,4/21,4/21)$, $(27/70,6/35,19/70,6/35)$.

| phát hiện | xử lý | trang | ghi chú |
|---|---|---|---|
| nghiêm trọng — ví dụ xuyên suốt đồ thị bảy trang và Tình huống 04.2, 04.3 không có trang | đã sửa: s03-01 thành trang bài toán có hình `g7-cum-thao-tung.svg` với A $9/28\to3/29$, Y $9/29$; thêm "Ví dụ: cụm hai trang hỗ trợ gắn vào G4" (Ví dụ 04.6), "Ví dụ: điểm trang đích trên đồ thị bảy trang" (Ví dụ 04.7, $x=38/1015$, $b=1/35$, $y=9/29$), "Ví dụ: phát hiện trang đích bằng khối lượng rác" (Tình huống 04.2, hình `g7-khoi-luong-rac.svg`, $s_{\mathrm Y}=43/81$, $s_{\mathrm P}=863/1395$, bốn trang G4 âm), "Ví dụ: tập tin cậy chứa trang cho phép bình luận" (Tình huống 04.3, $T=\{\mathrm C\}$: $s_{\mathrm Y}=7/81$); gạch 3 của s06-02 bằng số của Tình huống 04.2 | s03-01, s03-01a, s03-05a, s04-08, s04-09, s06-02 | đề xuất ghép Ví dụ 04.7 và Tình huống 04.3 thành một dòng; tách trang riêng vì s03-05 đã có 3 khối công thức và 6 dòng, Tình huống 04.3 cần bảng ba tập tin cậy; hình ghi chú `note-g4-*.svg` chỉ đạt khoảng 11 px khi chiếu nên vẽ bản deck |
| trung bình — mục tiêu 5 mục, ghi chú 6 mục | đã sửa: sáu mục tiêu theo note:11–16 (thêm chứng minh bảo toàn/hội tụ, ghép, đếm chi phí, nêu giả thiết, đọc dấu và độ lớn, giới hạn qua véc-tơ riêng của $LL^{\mathsf T}$); ghi chú diễn giả ánh xạ mục tiêu ↔ câu kiểm tra | s01-02 | 77 âm tiết theo `check_deck.py`, 79 đếm tay (`wc -w`, bỏ KaTeX); trần 80 |
| trung bình — chỉ số chủ đề $j$ | đã sửa: $\theta$, $v^{(\theta)}$, $r^{(\theta)}$, $w_\theta$, $K_\theta$, $\sum_\theta$; bỏ câu đổi nghĩa $j$ | s02-09, s02-13, s02-09a, s02-11, s02-10, s02-14, s06-05, s06-02 | — |
| trung bình — "Spam Mass" làm tên Việt | đã sửa: "khối lượng rác"; lần đầu "khối lượng rác (spam mass)" ở s04-05; tiêu đề mạch 4 "TrustRank và khối lượng rác"; s04-05 "Khối lượng rác"; s04-06 "Chi phí: khối lượng rác"; s04-07 "Câu hỏi về khối lượng rác"; bỏ dẫn tiêu đề trang ở s04-07 | s01-02, s01-05, s01-08, mach-4, s03-07, s04-04 … s04-09, s06-05, s06-01, s06-02 | 0 chỗ "Spam Mass" còn lại |
| trung bình — "ma trận liên kết" hai nghĩa | đã sửa: tiêu đề "Ma trận kề của HITS"; "$L$ là ma trận kề (adjacency matrix)"; từ khóa mạch 5 "Ma trận kề" | s05-06, mach-5 | — |
| trung bình — tập tin cậy đồng nhất với tập hạt giống, thiếu tên giả thiết | đã sửa: "Tập tin cậy (trusted set) $T$: phần tập hạt giống (seed set) được xác nhận không phải rác"; "Giả thiết: cách ly gần đúng (approximate isolation)"; ghi chú diễn giả cùng nghĩa | s04-01 | câu "chọn $T$ …" chuyển xuống ghi chú diễn giả để giữ ≤ 60 âm tiết (53) |
| trung bình — HITS không có trang tính đúng; giới hạn khác Định lý 04.22 | đã sửa: thêm "Tính đúng: HITS" (bất biến, bước uy tín, bước trung tâm, Kết luận, Mệnh đề 04.20); s05-09 đổi tiêu đề "Giới hạn của HITS", giả thiết "$G$ có cạnh; $h^0$ dương; $\lambda_1$ đơn", một dòng chứng minh, $h^*$ trên G5 lên mặt trang; bỏ "phác thảo" ở ghi chú diễn giả và dòng nguồn | s05-08a, s05-09 | — |
| trung bình — Ví dụ 04.1 và Tình huống 04.1 không có số | đã sửa: s01-04 dòng $10^9\cdot8\cdot10^9=8\cdot10^{18}$ byte, Kết luận $k=16$: $2{,}56\cdot10^{11}$ byte, ít hơn khoảng $3\cdot10^7$ lần; s01-05 Nhu cầu có $8\cdot10^{18}$ byte; s06-02 Kết luận $2{,}56\cdot10^{11}$ thay $8\cdot10^{18}$ byte | s01-04, s01-05, s06-02 | — |
| trung bình — thiếu Ví dụ 04.5; thứ tự 2.4–2.5 đảo | đã sửa: thêm "Ví dụ: ghép chủ đề {B, D} với PageRank toàn cục"; thứ tự s02-09 → s02-13 → s02-09a → s02-11 → s02-10 → s02-14 | s02-13, s02-09a, s02-11 | đề xuất đặt ví dụ sau mệnh đề; deck đặt trước, theo thứ tự ghi chú (Ví dụ 04.5 trước Mệnh đề 04.6, note:432–453) và quy tắc "ví dụ số trước phát biểu tổng quát" |
| trung bình — trang "Ví dụ:" không có dòng "Tính" | đã sửa: dòng "Tính …" trên tám trang; s04-04 bỏ "Nhu cầu:" | s02-02, s02-03, s02-04, s04-03, s04-04, s05-03, s05-04, s05-05 | các trang ví dụ mới cũng có dòng "Tính" |
| trung bình — recitation không có trang "Lời giải:" | đã sửa: ba trang "Lời giải:" cùng tiêu đề, khớp Bài tập 04.9, 04.10, 04.13 của `exercises.md`; ghi chú diễn giả trang đề có gợi ý và hướng dẫn chấm 10 điểm theo bước | s07-01a, s07-02a, s07-03a; s07-01, s07-02, s07-03 | quyết định cũ "lời giải thuộc ghi chú" (outline, 2026-10-14) bị thay theo G5, D04 |
| trung bình — trang đầu mạch 3, 4 không có hình bài toán, không có số | đã sửa: s03-01 có hình bảy trang và số; s04-01 Nhu cầu "đồ thị bảy trang: PageRank xếp Y đầu, không chỉ ra cụm"; dòng ngưỡng TrustRank đánh dấu C trước ($\rho_C=19/105$, $r_C=r_B=19/84$) ở s04-04 | s03-01, s04-01, s04-04 | dòng ngưỡng đặt ở s04-04 vì ghi chú mở Mục 4.2 bằng nó, ngay trước Ví dụ 04.9 |
| trung bình — không có câu nối bài sau; nguồn khác ghi chú | đã sửa: dòng "Bài 05: độ tương đồng Jaccard, MMDS dùng để suy chủ đề, ước lượng bằng chữ ký MinHash" có liên kết deck Bài 05; bỏ Teufel; thêm trang chiếu MMDS phần hai, Blum–Hopcroft–Kannan §3.7, §3.9.4; liên kết tệp bài tập qua viewer | s06-06 | ghi chú diễn giả nêu Bài 14 (chỉ mục ngược) theo note:1525 |
| trung bình — nhãn SVG dưới 18 px | đã sửa qua `render_figures.py`: `hinh-5-16-cum-thao-tung.svg` nhãn 28 (19,7 px), `luong-hang-trong-cum.svg` 31–32 (18,5 px), `ho-tro-tu-khuyen.svg`, `ho-tro-khuyen-va-dich.svg` 32 và cột hình s07-02 từ 40 % lên 45 % (20,6 px) | s03-02, s03-04, s07-02 | đo bằng Playwright ở 1280 × 720 (kích thước hiển thị × font-size / viewBox); cũng sửa ba hình ngoài bảng phát hiện còn dưới 18 px: `hinh-5-15.svg`, `hinh-5-15-tin-cay.svg` (chữ S/T 22 → 26) và `cap-vai-tro-hits.svg` (24–26 → 29); sau sửa 0 hình dưới 18 px |
| nhẹ — "vector" | đã sửa theo quyết định người dùng: 0 chỗ "vector" trên mặt trang, ghi chú diễn giả và `alt` (57 chỗ "véc-tơ"); nhãn và `desc` của `luu-vector-theo-chu-de.svg`, `tien-tinh-va-truy-van.svg`, `tong-vector-chu-de.svg` đổi qua script | toàn deck | tên tệp SVG giữ nguyên |
| nhẹ — tiên quyết Bài 03 chưa nhắc; "$T_{\max}$" | đã sửa: s02-08 "Nhắc lại: $\bar M=M_0+u\,\mathbf 1_{\mathcal D}^{\mathsf T}\ge0$, mọi cột tổng 1 (Bài 03)"; ghi chú diễn giả s01-07 bỏ "(Bài 03 viết $T_{\max}$)" | s01-07, s02-08 | s01-07 giữ 57 âm tiết nên không thêm dòng ở đó |
| nhẹ — ký hiệu khác bảng ký hiệu | đã sửa: $F_v$, $r^*_v$, $\Delta_t$, $\mathbf 1_{\mathcal D}$ (s02-08), $N(z)$ (s05-07), $\lambda_1$ (s06-05); ghi chú diễn giả s02-08 dùng $r,r'$ | s02-05, s02-08, s05-07, s06-05 | — |
| nhẹ — cách đọc chỉ số và tên nền so sánh | đã sửa: "phần của $r_i$ bị mất khi dịch chuyển chỉ vào $T$"; s04-07 "lặp thô của Bài 03 ($\beta=1$)" | s04-05, s04-07 | — |
| nhẹ — tên tiếng Anh và định nghĩa lần đầu | đã sửa: định nghĩa liên kết rác theo note:654; "còn gọi là trại thư rác, spam farm", "trang đích (target page)", "trang hỗ trợ (supporting pages)"; "(hyperlink-induced topic search, HITS)" | s03-01, s03-02, s05-01 | — |
| nhẹ — đặc tả thuật toán, đọc giả mã, câu chi phí | đã sửa: Đầu vào "danh sách kề $\mathrm{out}[j]$"; trả $(r,t,\Delta,\dots)$; s05-08 dòng đọc giả mã; s05-10 tổng $8n+2\ell=\Theta(n+\ell)$; câu chi phí trước bảng ở s02-10, s02-14, s04-06 và trong dòng Mô hình của s05-10 | s02-05, s02-06, s05-08, s05-10, s02-10, s02-14, s04-06 | s05-10 đặt câu chi phí trong dòng Mô hình để giữ 8 dòng |
| nhẹ — câu tự kiểm tra 4 không có trong ghi chú | đã sửa: câu 4 thay bằng Bài tập 04.7(c) ($T=V$), lời giải note:1421 trong ghi chú diễn giả | s06-04 | — |
| nhẹ — rào đón, xuất xứ, đính chính sách trong ghi chú diễn giả | đã sửa: xóa mọi câu được trích (quy mô minh họa, giả định ý nghĩa, lựa chọn theo ví dụ sách, quan sát, chỉ minh họa hai ngữ cảnh, chỉ mô tả tác động, 360% và "không phải số đo", không chứng nhận nội dung, Hình 5.17/Ví dụ 5.12 tính lại, quy ước thuật toán sách, chưa phải chứng minh, phác thảo, sai khác có chủ ý, Teufel/CS246 chỉ đối chiếu) | s01-04, s01-05, s02-01, s02-02, s02-04, s02-11, s03-01, s03-06, s04-01, s04-04, s04-05, s05-02, s05-05, s05-09, s06-06 | xuất xứ dữ liệu đồ thị bảy trang ghi ở đoạn "Xuất xứ dữ liệu" trên; đính chính MMDS đã có ở review-log mục 2026-11-11 |
| nhẹ — câu chỉ đường | đã sửa: s04-07 câu 1 "nêu đại lượng làm kết quả khác $s_C=1/5$ (nền cùng $\beta=4/5$)"; cắt câu chỉ đường ở ghi chú diễn giả | s01-07, s02-04, s02-11, s03-08, s04-07, s05-11 | — |
| nhẹ — colon reveal, hai dấu hai chấm | đã sửa: s04-03 Kết luận "$v_T$ trùng $v$ của ví dụ tập chủ đề {B, D}, nên $\rho=r^*_v$; $T$ mang nghĩa tập tin cậy"; gạch 3 của s06-02 viết lại | s04-03, s06-02 | — |
| nhẹ — câu tóm tắt lặp | đã sửa: cắt câu tóm tắt ở s03-08, s05-11; ghi chú s02-03 bỏ dòng cộng tổng | s03-08, s05-11, s02-03 | — |
| nhẹ — ghi chú diễn giả trên 150 âm tiết | đã sửa: s02-09 144, s02-11 142, s04-01 129, s04-02a 128, s04-05 125, s05-02 139, s05-08 138, s05-09 147 (đếm token kể cả mã KaTeX) | các trang trên | còn trên 150 chỉ ở trang chứng minh hoặc lời giải: s02-08 151, s06-04 182, s07-02a 168, s07-03a 157 (dưới 250) |
| nhẹ — ghi chú trang tiêu đề mạch trên 100 | đã sửa: mach-2 95, mach-6 88 | mach-2, mach-6 | — |
| nhẹ — hình trang bài toán vẽ lời giải | không sửa s02-01, s04-01: ghi chú dùng đúng hai hình này tại cùng vị trí (note:140, note:824) và dòng Nhu cầu của hai trang nêu vấn đề bằng số; trang đầu mạch 3 nay dùng hình vấn đề (đồ thị bảy trang) | s02-01, s04-01 | quyết định điều phối viên (2026-11-13): chấp nhận không sửa, vì vấn đề đã được vẽ ở s01-03/s01-04 và s03-01, và ghi chú dùng đúng hai hình ở cùng vị trí |
| nhẹ — thiếu $\sum_ir_is_i=0$ | đã sửa: ghi chú diễn giả s04-05 "$\sum_ir_is_i=\sum_i(r_i-\rho_i)=0$, nên có trang $s_i>0$ thì có trang $s_i<0$"; ghi chú diễn giả s04-04 có dòng kiểm tổng hiệu bằng 0 | s04-04, s04-05 | — |

**Kiểm tra đã chạy (G17).** `check_deck.py` (máy chủ 8796, 1600 × 900 và 390 × 844): 72 trang, 7 section ngoài, 0 lỗi console/trang, 0 request hỏng, 0 `.katex-error`, 0 `fragment`, `style_blocks=1` (thẻ runtime), không trùng/thiếu `data-slide-id`, mọi trang có ghi chú diễn giả, `hash_strand` đúng `mach-2…7` ở `#/2…7`, 390 không cuộn ngang; `overflow_1600` chỉ ở s02-05, s04-02a (path SVG của `\underbrace`, cờ giả đã xác nhận); `disp_gt3` rỗng. Mật độ: không trang trần 60 nào vượt 60; trang trên 60 đều trần 80 (s01-02, s02-10, s04-06, s05-10, s06-05, s06-01, s07-01). `refcheck.py 04`: 82 dẫn chiếu đúng, 0 sai; số khối được mở đối chiếu nội dung. Nhãn SVG đo ở 1280 × 720: 0 hình dưới 18 px. `git diff --check`: sạch. Ảnh chụp đã xem: s01-02, s02-08, s02-13, s03-01, s03-01a, s03-02, s04-08, s04-09, s05-08a, s05-09, s05-10, s06-02, s06-06, s07-01a, s07-02, s07-02a, s07-03a (1600 × 900), s04-08 (390 × 844).

### Lượt sửa sau kiểm lại (2026-11-13)

Căn cứ: danh sách đã duyệt của điều phối viên sau hai lượt kiểm lại (2 trung bình, 11 nhẹ; `merge-04.md` trong scratchpad của phiên). Cùng tác tử sửa, cùng phạm vi ghi G18.

| mục | xử lý | trang |
|---|---|---|
| 1. [TB] s03-01 nêu ba trang sở hữu (note:623) | đã sửa: "Thêm ba trang sở hữu Y, $\mathrm P_1$, $\mathrm P_2$ và cạnh $\mathrm C\to\mathrm Y$: Y đứng đầu với $9/29$, A còn $3/29$." | s03-01 |
| 2. [nhẹ] s01-05 "véc-tơ riêng" hai nghĩa | đã sửa: "$10^9$ người dùng, mỗi người một véc-tơ: $8\cdot10^{18}$ byte"; để giữ 60 âm tiết, gạch "Chủ đề" bỏ "toàn web", gạch "Hai vai trò" bỏ chữ "hai" lặp | s01-05 |
| 3. [nhẹ] s04-09 Kết luận | đã sửa theo note:1515: "loại trang cho phép bình luận khỏi $T$: với $T=\{\mathrm B,\mathrm D\}$, ba trang của cụm đứng đầu thứ tự rà soát"; dòng "Tính" rút "người đánh giá" để giữ ≤ 60 (59) | s04-09 |
| 4. [nhẹ] s06-02 thiếu giả thiết $h^0$ dương | đã sửa: "$h^0$ dương, $\lambda_1$ của $LL^{\mathsf T}$ đơn: …" | s06-02 |
| 5. [nhẹ] tên trang chữ đứng | đã sửa: $\{\mathrm B,\mathrm D\}$, $r_{\mathrm A}$, $r_{\mathrm C}$, $\rho_{\mathrm C}$, $s_{\mathrm A}$, $s_{\mathrm C}$ trên mặt trang và ghi chú diễn giả | s02-12, s02-13, s04-03, s04-04, s04-07 |
| 6. [TB] s04-01 ghi chú diễn giả mâu thuẫn mặt trang | đã sửa: thêm "trên đồ thị bảy trang $m/n=2/7$ nên Y lên đầu, chọn theo PageRank cao đưa Y vào tập hạt giống, và người đánh giá phải loại Y" (note:850); bỏ câu lặp Nhu cầu. Không đổi hình (tùy chọn) vì dòng 28 đã được chấp nhận | s04-01 |
| 7. [nhẹ] s02-13 | đã sửa: "**Kết luận:** giải trực tiếp $r=F_v(r)$ cho $r_{\mathrm A}=3/10$ và cùng véc-tơ với cột ghép."; $\sigma$, $r_{\mathrm C}$ ở ghi chú diễn giả | s02-13 |
| 8. [nhẹ] s04-01 Nhu cầu | đã sửa: "trên đồ thị bảy trang, PageRank xếp Y đầu mà không chỉ ra cụm." | s04-01 |
| 9. [nhẹ] s04-08 ghi chú diễn giả | đã sửa: "Cụm không nhận phần dịch chuyển, nên theo Bài tập 04.7(b) $\rho_{\mathrm Y}=x_\rho/(1-\beta^2)$, $x_\rho=\tfrac25\rho_{\mathrm C}$." | s04-08 |
| 10. [nhẹ] s06-06 câu nối Bài 05 | đã sửa: "Bài 05: ước lượng độ tương đồng Jaccard, đại lượng MMDS dùng để suy trọng số $w_\theta$, bằng chữ ký MinHash."; khớp note:1524 và câu cuối Tóm tắt note:1530 | s06-06 |
| 11. [nhẹ] s03-01a Diễn giải | đã sửa: "Kiểm tra: tổng $\tfrac{21+57+63+62}{203}=1$." (tính lại: $21+57+63+62=203$); câu "Y lớn nhất, A giảm" chuyển xuống ghi chú diễn giả | s03-01a |
| 12. [nhẹ] s03-07 Kết luận | đã sửa: "hướng thứ hai cần một tập trang tin cậy mà người tạo rác không kiểm soát." | s03-07 |
| 13. [nhẹ] s01-02 MT5 | đã sửa: "Lập $L$, chạy HITS, giải thích chuẩn hóa; giới hạn qua véc-tơ riêng của $LL^{\mathsf T}$."; đếm tay lên 81 nên MT3 bỏ "của", MT4 "đọc dấu, độ lớn": đếm tay 79, `check_deck` 77 | s01-02 |

**Kiểm lại G17.** `check_deck.py` (8796): 72 trang, 0 lỗi console/request/KaTeX/fragment, `hash_strand` đúng `mach-2…7`, 390 không cuộn ngang, `overflow_1600` chỉ cờ giả s02-05, s04-02a; trang trần 60 đều ≤ 60 (s01-05 60, s04-09 59); trên 60 chỉ trang trần 80 (s01-02 77, s02-10 73, s04-06 64, s05-10 66, s06-05 66, s06-01 61, s07-01 65); ghi chú diễn giả s04-01 134. `refcheck.py 04`: 82 đúng, 0 sai. Nhãn SVG: 0 hình dưới 18 px. `git diff --check`: sạch. Ảnh đã xem: s03-01, s02-13, s04-09 (1600 × 900).

### Kiểm lại và duyệt của điều phối viên (2026-11-13)

**Tác tử (theo lời gọi công cụ).** Sửa deck: `general-purpose`, `opus` (Opus 5.5), effort `high`, `no-ai-slop` chế độ Edit; lượt sửa sau kiểm lại do cùng tác tử (tiếp tục bằng `SendMessage`). Kiểm lại vai A (độ chính xác và khớp ghi chú) và vai B (mạch, cấu trúc, văn phong, `no-ai-slop` Detect): mỗi vai một tác tử `general-purpose`, `opus` (Opus 5.5), effort `high`, chỉ đọc.

| vai | kết luận | phát hiện (chặn/nghiêm trọng/trung bình/nhẹ) | quyết định |
|---|---|---|---|
| A | đạt | 0/0/0/5 | chấp nhận; năm mục vào `merge-04.md` (mục 1–5) |
| B | cần sửa | 0/0/2/9 | chấp nhận; số trang sở hữu ở s03-01 (ba trang, note:623) và mâu thuẫn ở ghi chú diễn giả s04-01 (note:850). Tám mục vào `merge-04.md` (mục 6–13) |

Lượt sửa sau kiểm lại: 13/13 mục làm; vài cụm được rút để giữ trần (s01-05 đúng 60, s04-09 59, s01-02 đếm tay 79) — chấp nhận. Dòng nhẹ "hình trang bài toán vẽ lời giải" (s02-01, s04-01): chấp nhận không sửa (vấn đề đã được vẽ ở s01-03/04 và s03-01; ghi chú dùng đúng hai hình ở cùng vị trí). Bốn SVG không trang hay ghi chú nào dùng từ trước đợt này (`dong-gop-hits`, `hai-nhom-canh-noi-bo`, `hinh-5-18-kiem-tra`, `tong-vector-chu-de`) được giữ nguyên.

Kiểm của điều phối viên sau lượt sửa: `check_deck.py` (Playwright, 1600×900 và 390×844) 72 trang, ID không trùng, 0 lỗi console/trang, 0 request hỏng hoặc ra ngoài, 0 `.katex-error`, không cuộn ngang ở 390 px, `#/2…7` mở đúng `mach-2…7`; cờ `overflow_1600` ở s02-05, s04-02a là path SVG của `\underbrace` (cờ giả, đã xác nhận ở lượt rà); bảy trang trên 60 âm tiết đều thuộc loại trần 80. `refcheck.py`: 82 dẫn chiếu `04.k`, 0 sai. Không còn "Spam Mass"; "vector" chỉ còn trong tên tệp. `git diff --check` sạch. Điều phối viên tự xem ảnh s03-01 (đồ thị bảy trang) ở 1600×900.

Quyết định: **chấp nhận**; mọi phát hiện của bảng 2026-11-13 đã đóng.

## Dựng lại theo NT-DSFA-16 (từ 2026-12-23)

Người dùng 2026-12-23: "Lần lượt làm lại các bài 2-10 (ghi chú, bài tập, bài giảng) theo các nguyên tắc mới nhất về thứ tự, văn phong, nội dung, tự động làm theo các đề xuất và kinh nghiệm đối với bài 12,13, không cần hỏi lại tôi". Quy định: NT-DSFA-16, NT-DSFA-14, GC-DSFA-16, VP-DSFA-10. Các phần trên của tệp là lịch sử của bản cũ.

| Ngày | Vai trò | Loại tác tử | Mô hình | Effort | Tệp | Kết quả, quyết định |
|---|---|---|---|---|---|---|
| 2026-12-23 | Lập kế hoạch (I.1 + I.2 gộp) | general-purpose (mới) | opus | high | `outline.md` (ghi đè; bản cũ trong git) | giao |
| 2026-12-23 | Điều phối viên | — | opus | high | `outline.md` (620 dòng) | chấp nhận dàn ý: ba bài toán, bảy mạch, ≈ 15 500 chữ, ≈ 68 + 12 trang; Q1–Q11 theo phương án A; bảy bài tự dựng cuối mục cũ bỏ (BT-DSFA-1) |
| 2026-12-23 | Viết ghi chú (I.4) | general-purpose (mới) | opus | high | `materials/lec-04/lecture-note.md`, `img/lec-04/` | giao |
| 2026-12-23 | Viết ghi chú (I.4) | general-purpose | opus | high | `lecture-note.md` | xong: 1 520 dòng; chữ 15 988, mã 418; 6/6 khối tự kiểm tra; hình mới `note-pr-chu-de-cac-vong.svg`, `note-trustrank-truc-so.svg`; dẫn Bài 03 theo bản đóng băng v1 của Bài 03 (đang biên tập) |
| 2026-12-23 | Rà sinh viên, chính xác, chuyên gia, sư phạm (no-ai-slop Detect), mạch (I.5), chỉ đọc | general-purpose (mới) ×5 | opus | high | scratchpad `lec04/ra-v1-*.md` | giao |
| 2026-12-23 | Viết gói mã (bước 7) | general-purpose (mới) | opus | high | `materials/lec-04/code/` | giao |
| 2026-12-23 | Rà sinh viên | general-purpose | opus | high | `ra-v1-sinh-vien.md` | 0/0/4/17; 24/24 câu hỏi đúng; mọi số khớp; chấp nhận toàn bộ |
| 2026-12-23 | Rà độ chính xác | general-purpose | opus | high | `ra-v1-chinh-xac.md` | 0/0/2/8; mọi số đúng; chứng minh $y_\rho=x_\rho/(1-\beta^2)$ đúng; HITS 7 vòng (dàn ý ghi 8 sai), bốn trang 10 vòng (dàn ý 11 sai); chấp nhận toàn bộ |
| 2026-12-23 | Rà chuyên gia | general-purpose | opus | high | `ra-v1-chuyen-gia.md` | 0/0/6/10; hàng ứng dụng kiểm đúng; thêm đánh giá TrustRank (AltaVista 2003) và khối lượng rác (Yahoo! 2004); Định nghĩa 04.3 theo định nghĩa chung MMDS tr. 199; chấp nhận toàn bộ |
| 2026-12-23 | Rà sư phạm (no-ai-slop Detect) | general-purpose | opus | high | `ra-v1-su-pham.md` | 0/0/16/14; chấp nhận toàn bộ |
| 2026-12-23 | Rà mạch | general-purpose | opus | high | `ra-v1-mach.md` | 0/2/9/10; nghiêm trọng: Mục 1 theo GC-DSFA-3 (hình cấu trúc vẽ lại), tính chất chuyển sang 2.1/4.1/6.1 — chấp nhận; đề xuất sửa "cụm thao túng" ở Bài 03 — bác bỏ, thay bằng định nghĩa chung MMDS ở Bài 04 |
| 2026-12-23 | Gói mã | general-purpose | opus | high | `materials/lec-04/code/` (9 tệp, bỏ 4 tệp cũ) | check_practice đạt; 2 lệch nhẹ: phần bù đưa ra ngoài vòng như 03.12, làm tròn 9,7300 |
| 2026-12-23 | Điều phối viên | — | opus | high | scratchpad `lec04/quyet-dinh-gop-v1.md` | 14 quyết định; giao biên tập cho người viết (SendMessage) |
| 2026-12-23 | Biên tập (I.6, no-ai-slop Edit) | general-purpose (người viết, SendMessage) | opus | high | `lecture-note.md` v2 (sha1 5837d021) | áp dụng quyết định 1–14 và 2 điểm gói mã; chữ 16 500, mã 438; không áp dụng vì độ dài: PageRank nghịch đảo (tuỳ chọn), hai gạch đầu dòng Neo4j, câu nối 4.2 — chấp nhận; đổi số: Định nghĩa 04.3→04.2, Mệnh đề 04.2→04.3, 04.8–04.15→04.4–04.11, 04.4–04.6→04.12–04.14, 04.16–04.23→04.15–04.22, Định nghĩa 04.7→04.23; Ví dụ 04.3–04.9 đổi |
| 2026-12-23 | Kiểm lại chính xác, mạch (I.6); đồng bộ gói mã | general-purpose (SendMessage) | opus | high | `kiem-lai-v2-*.md`, `code/` | giao |
| 2026-12-23 | Kiểm lại chính xác (I.6) | general-purpose (SendMessage) | opus | high | `kiem-lai-v2-chinh-xac.md` | 10/10 phát hiện v1 sửa đúng; $5n+\ell$ khớp Thuật toán 03.12; 16 chứng minh giữ đủ; 3 nhẹ mới — giao sửa |
| 2026-12-23 | Kiểm lại mạch (I.6) | general-purpose (SendMessage) | opus | high | `kiem-lai-v2-mach.md` | 2 nghiêm trọng + 9 trung bình v1 sửa xong; 2 nhẹ (tham khảo thiếu Ví dụ 03.9; dàn ý §4.1/§4.3 cần cập nhật trước storyboard) |
| 2026-12-23 | Đồng bộ gói mã v2 | general-purpose (SendMessage) | opus | high | `code/`, `code.zip` | 9 hàm Bài 04 + 6 hàm Bài 03 trùng AST; `check_practice.py` đạt |
| 2026-12-23 | Người viết, sửa nhỏ cuối + dàn ý (SendMessage) | general-purpose | opus | high | `lecture-note.md`, `outline.md` | κ: thay κ=0 bằng điều kiện $\lambda'\le\kappa\lambda_1$ (điều phối viên kiểm: mọi $\lambda_i>\kappa\lambda_1$ khi đó bằng $\lambda_1$, đúng); ℓ quy ước ở dòng 32; tham khảo thêm Ví dụ 03.9; dàn ý §4.1/§4.3 khớp v2 (26 mã chủ đề, mạch 2/4/6 ↔ 2.1/4.1/6.1); chữ 16 516 |
| 2026-12-23 | Điều phối viên: kiểm cuối | — | opus | high | viewer 1600/390/in, note_checks, gói mã | 0 katex-error, 0 yêu cầu hỏng, không tràn (390: 375), 15 hình, 44 khối gập; `check_practice.py` đạt; `code.zip`; thẻ Bài 4 ở index: mô tả mới, thêm Thực hành. Chấp nhận — commit |
| 2026-12-23 | Viết bài tập (II.1–II.2, no-ai-slop Edit) | general-purpose | opus | high | `exercises.md`, scratchpad `lec04/bai-tap-bao-cao.md` | giao |
| 2026-12-23 | Điều phối viên | — | opus | high | — | các tác tử đang chạy bị dừng giữa chừng (lệnh dừng từ phía người dùng); người dùng yêu cầu tiếp tục; giao lại cho cùng tác tử (SendMessage) làm tiếp từ chỗ dở |
| 2026-12-23 | Viết bài tập — kết quả | general-purpose | opus | high | `exercises.md` (04.6–04.11) | 4 bài MMDS (5.4.1(a), (c), (b), 5.5.2) + 2 thực hành; recitation 04.6–04.9 (≈ 12 trang); chỗ chỉnh bài sách trong `bai-tap-bao-cao.md` |
| 2026-12-23 | Rà bài tập: chính xác; sư phạm + móc nối (II.3) | general-purpose (SendMessage) | opus | high | `ra-bt-*.md` | giao |
| 2026-12-23 | Rà bài tập: sư phạm + móc nối | general-purpose (SendMessage) | opus | high | `ra-bt-su-pham-mach.md` | 0/0/1/8; 04.11(b)(c) dùng đồ thị bảy trang của ghi chú: giữ, ghi rõ là nhiệm vụ chạy mã (BT-DSFA-9) ở tiêu đề — quyết định của điều phối viên; mục tiêu 6 không có bài MMDS → trỏ bài cuối mục/câu tự kiểm tra, ghi lý do; thêm liên kết code.zip; dẫn Mệnh đề 03.13(a) — chấp nhận |
| 2026-12-23 | Rà bài tập: chính xác | general-purpose (SendMessage) | opus | high | `ra-bt-chinh-xac.md` | 0/0/2/6; mọi số đúng (thử thêm 30 đồ thị ngẫu nhiên); 22 số hiệu dẫn đúng; 04.10(b) hiệu không khớp số hiển thị; "Kiểm tra lại." 04.10 không độc lập — chấp nhận |
| 2026-12-23 | Biên tập bài tập (II.4); README/check_practice nêu 04.10–04.11 | general-purpose (SendMessage) | opus | high | `exercises.md`; `code/` | giao |
| 2026-12-23 | Gói mã: README, check_practice nêu 04.6–04.11 | general-purpose (SendMessage) | opus | high | `code/`, `code.zip` | bỏ nhãn "(dàn ý)"; kết quả mong đợi 04.10(b) 0,00081, 0,00157; `check_practice.py` đạt, `--sinh-vien` đúng |
| 2026-12-23 | Biên tập bài tập — kết quả | general-purpose | opus | high | `exercises.md` | áp dụng 2 trung bình + 14 nhẹ; 04.11 tiêu đề tách nguồn từng câu |
| 2026-12-23 | Kiểm lại bài tập chính xác (II.5) | general-purpose (SendMessage) | opus | high | `kiem-lai-bt-chinh-xac.md` | giao |
| 2026-12-23 | Kiểm lại bài tập chính xác — kết quả | general-purpose (SendMessage) | opus | high | `kiem-lai-bt-chinh-xac.md` | 0/0/0/1; mọi chỗ sửa đúng; gói, README, code.zip khớp — chấp nhận; nhãn (a)/(b)/(c) trong ba SVG để giai đoạn deck (vẽ lại hình) |
| 2026-12-23 | Điều phối viên: kiểm cuối bài tập | — | opus | high | viewer 1600/390/in | 0 katex-error, 0 yêu cầu hỏng, không tràn; chấp nhận — commit. Recitation: 04.6–04.9 (≈ 12 trang) |
| 2026-12-23 | Viết storyboard (III.1, no-ai-slop Edit) | general-purpose | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Viết storyboard — kết quả | general-purpose | opus | high | `storyboard.md` (1 407 dòng) | 7 mạch + recitation; 71 + 12 trang; 12 hình mới; trung vị ước 30; câu hỏi mỗi mạch; lệch dàn ý ghi §12 |
| 2026-12-23 | Cổng storyboard (III.2) và rà độc lập vòng 1 (Claude CLI, tối đa 2 lượt song song) | general-purpose; claude -p | opus | high | scratchpad `lec04/cong-storyboard.md`; `nhan-xet-claude-storyboard-*-vong1.md` | giao |
| 2026-12-23 | Cổng storyboard — kết quả | general-purpose | opus | high | scratchpad `lec04/cong-storyboard.md` | 1/3/9/12; chặn: số đếm ước thấp (mô phỏng: 30 trang vượt trần, trung vị 38); s04-01 định nghĩa cụm bằng chữ; s07-03, s07-05 trần 40; s07-06 tiêu đề và nguồn; mục 11 ngoại lệ lint; 101 số, 0 lệch |
| 2026-12-23 | Rà độc lập storyboard vòng 1 — kết quả | claude -p (codex_review.py --engine claude) | opus | high | 8 báo cáo `nhan-xet-claude-storyboard-*-vong1.md` | chưa đạt: toàn bài 6–8; mạch 1–6: 5,5–8; mạch 7 (Tổng kết) 4,5–7; trực quan hóa thấp nhất (5,5) — phân loại sau Bài 02 (cùng tác tử) |
| 2026-12-23 | Chuẩn bị phân loại (gom đề xuất, kiểm quy tắc) | general-purpose (SendMessage) | opus | high | scratchpad `lec04/phan-loai-sb-v1.md` | giao |
| 2026-12-23 | Chuẩn bị phân loại — kết quả; điều phối viên duyệt | general-purpose (SendMessage) | opus | high | scratchpad `lec04/phan-loai-sb-v1.md` | 104 đề xuất: chấp nhận 44, yêu cầu sửa 46, bác bỏ 13, chờ tác giả T1–T8 (theo mặc định vì tác giả ủy quyền không hỏi lại); 54/54 số khớp; ba số đề xuất sai được chỉ ra — đồng ý; sửa T7: bài tập tổng hợp Tổng kết ưu tiên exercises.md (NT-DSFA-10) |
| 2026-12-23 | Sửa storyboard theo phân loại vòng 1 | general-purpose (SendMessage) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Người viết storyboard tách lượt sửa vòng 1 theo mạch: 5 tác tử con (mạch 1; 2–3; 4–5; 6; 7–8), mỗi tác tử ghi tệp phần riêng trong scratchpad `lec04/sb2/`, người viết ghép vào `storyboard.md` | general-purpose (con của a208…, spawnDepth 2; theo `meta.json`) | opus (claude-opus-5-5) | high | scratchpad `lec04/sb2/` | đang chạy; một tác tử con gặp lỗi mạng tạm thời (API thử lại) |
| 2026-12-23 | Sửa storyboard theo phân loại vòng 1 — kết quả (người viết ghép phần của 5 tác tử con) | general-purpose (SendMessage) | opus | high | `storyboard.md` | 71 + 12 trang; trung vị đo 28 (75 trang); 0 trang vượt trần; câu hỏi mạch chuyển sang trang chạy tay; #16 lệch có lý do (trang Nội dung giữ danh sách theo NT11, hình đặt cạnh) — chấp nhận; T7: không bài 04.6–04.11 nào tổng hợp được cả bài (04.6–04.9 dùng trên lớp, 04.10 chỉ HITS, 04.11 trùng s05-06) → dùng câu ôn ghi chú, lý do mục 12 — chấp nhận theo điều kiện đã giao; T4, T5 theo mặc định đã duyệt — đóng băng v2 |
| 2026-12-23 | Rà độc lập storyboard vòng 2 (Claude CLI, `--prev` vòng 1, tối đa 2 song song toàn máy) | claude -p | opus | high | `nhan-xet-claude-storyboard-*-vong2.md` | chạy |
| 2026-12-23 | Rà độc lập storyboard vòng 2 — kết quả | claude -p (--engine claude, --prev vòng 1) | opus | high | 9 báo cáo `nhan-xet-claude-storyboard-*-vong2.md` | chưa đạt: toàn bài 8–9; mạch 1–6: 7–8,5; mạch 7 (Tổng kết) 4,5–7,5; mạch 8 (bài tập trên lớp) 5,5–7 |
| 2026-12-23 | Phân loại vòng 2 (lượt gọn) | general-purpose (SendMessage) | opus | high | scratchpad `lec04/phan-loai-sb-v2.md` | giao |
| 2026-12-23 | Phân loại vòng 2 — kết quả; điều phối viên duyệt | general-purpose (SendMessage) | opus | high | scratchpad `lec04/phan-loai-sb-v2.md` | 62 đề xuất: chấp nhận 42, yêu cầu sửa 17, bác 1, chờ tác giả 2 → mặc định không làm (bài tập chưa có; ghi chú §4 chưa có C3); 38/38 số khớp; s07-03 lộ đáp án s07-04 → fragment ở s07-04 (NT-DSFA-16 c cho phép trong Tổng kết); $\lambda_1$ khi $n=1$ — duyệt |
| 2026-12-23 | Sửa storyboard theo phân loại vòng 2 | general-purpose (SendMessage) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Sửa storyboard theo phân loại vòng 2 — kết quả | general-purpose (SendMessage) | opus | high | `storyboard.md` | 71 + 12; trung vị 29, 0 vượt trần (5 trang đúng trần); làm một phần #19 (vế dài xuống ghi chú diễn giả), #56 (câu mới vượt trần, giữ cũ), #48 (nhãn "sát nhau", hiệu ≈ 0,0008); #12, #14, C3 mặc định (§13); §17 Phản hồi vòng 2 — chấp nhận. Đóng băng v3 |
| 2026-12-23 | Rà độc lập storyboard vòng 3 (cuối) | claude -p (--engine claude, --prev vòng 2) | opus | high | `nhan-xet-claude-storyboard-*-vong3.md` | giao |
| 2026-12-23 | Rà độc lập storyboard vòng 3 (cuối) — kết quả | claude -p (--engine claude) | opus | high | 9 báo cáo `nhan-xet-claude-storyboard-*-vong3.md` | mạch 1 STOP: passed; chưa đạt: toàn bài 8,5–9; mạch 2–6: 8–9; mạch 7 (Tổng kết) 6–8; mạch 8 (bài tập trên lớp) 7–7,5. Dừng rà sau ba vòng — lượt sửa cuối gọn, đề xuất cấu trúc ghi cho tác giả |
| 2026-12-23 | Sửa storyboard lượt cuối | general-purpose (SendMessage) | opus | high | `storyboard.md` | giao |
| 2026-12-23 | Sửa storyboard lượt cuối — kết quả | general-purpose (SendMessage) | opus | high | `storyboard.md` | 71 + 12; trung vị 30, 0 vượt trần; mạch 7, 8 sửa; §18 Đề xuất vòng 3 chưa làm (gộp s03-03/04, thứ tự mạch 7, BHK, trang 1/(1−g), chạy tay n=5 → tác giả); đề xuất sửa ghi chú 0,42 → 0,41 — bác (0,42 ≈ λ₂/λ₁ = 0,417 làm tròn, câu nói "khoảng") — chốt storyboard |
| 2026-12-23 | Dựng deck (III.1) | general-purpose | opus | high | deck, hình | giao |
| 2026-12-23 | Dựng deck — kết quả | general-purpose | opus | high | deck (71 + 12), hình, đề xuất CSS `ln-*` (79 dòng) | trung vị 30, 0 vượt trần; lint 0 chặn (NOTECOPY s01-04 trang nội dung; STRUCT ngoại lệ; FORMLEG để rà); 14 lệch storyboard có lý do; điều phối viên chép CSS (phạm vi `.lecture-04`, không deck khác dùng) vào lecture-course.css; footer 0 (cả 02, 03), formula_overflow [], 83 trang 0 katex-error, xem bảng ảnh — chấp nhận v1 |
| 2026-12-23 | Rà chính xác deck v1 | general-purpose | opus | high | scratchpad `lec04/ra-deck-chinh-xac-v1.md` | giao |
| 2026-12-23 | Rà độc lập deck vòng 1 (claude -p; 8 mạch) | claude CLI | opus | high | `nhan-xet-claude-mach*-vong1.md` | xếp hàng sau Bài 03 vòng 2 |
| 2026-12-23 | Rà chính xác deck v1 — kết quả | general-purpose | opus | high | scratchpad `lec04/ra-deck-chinh-xac-v1.md` | 0/0/2/9; mọi số khác tính lại bằng phân số đúng; số trang MMDS khớp PDF cục bộ; trung bình: s07-01 ghi chú diễn giả "bỏ C → A" thiếu "bỏ C → Y" (0,120 = 988/8235 cần bỏ cả hai); s04-01/02 thiếu giả thiết "không nút cụt" của Mệnh đề 04.12, Hệ quả 04.13 — chấp nhận, gộp với rà độc lập vòng 1 |
| 2026-12-23 | Rà độc lập deck vòng 1 — kết quả | claude CLI | opus | high | 8 báo cáo `nhan-xet-claude-mach*-vong1.md` | mạch 1: 6,5–8; mạch 2: 7–8,5; mạch 3: 7–8,5; mạch 4: 7,5–8,5; mạch 5: 7,5–8; mạch 6 (HITS): 6,5–7,5; mạch 7 (Tổng kết): 5–7,5; mạch 8 (recitation): 6,5–7,5; 0 STOP |
| 2026-12-23 | Phân loại vòng 1 (điều phối viên) | — | opus | high | scratchpad `lec04/phan-loai-v1.md` | như Bài 02/03; gộp rà chính xác (2 trung bình, 9 nhẹ) |
| 2026-12-23 | Sửa deck vòng 1 | general-purpose (SendMessage; người viết deck) | opus | high | deck, hình | giao |
| 2026-12-23 | Sửa deck vòng 1 — kết quả | general-purpose (SendMessage) | opus | high | deck v2, hình; scratchpad `lec04/deck-bao-cao-v2.md` | 72 + 12; mạch 7 viết lại 8 trang (vấn đề trung tâm đầu, cột Vì sao/Bỏ giả thiết thì, trang tính đúng và chi phí); mạch 6, 1, 8 (mọi lời giải có hình/bảng) và 11 mục rà chính xác; mạch 2–5 một phần, mục còn lại vướng trần mật độ để vòng 2; lint 0 vượt trần, trung vị 30; footer 0, formula 0, Playwright sạch — chấp nhận |
| 2026-12-23 | Rà lại chính xác trang đổi (v2) | general-purpose (SendMessage) | opus | high | scratchpad `lec04/ra-deck-chinh-xac-v2.md` | giao |
| 2026-12-23 | Rà lại chính xác v2 — kết quả | general-purpose (SendMessage) | opus | high | scratchpad `lec04/ra-deck-chinh-xac-v2.md` | 11/12 mục v1 sửa đúng (mục còn lại tùy chọn); mới 0/1/3/4: nghiêm trọng s07-03 "s_i>0 ở cụm" ghi như kết quả chung (phản ví dụ 37 trang, s_Y≈−2,79) — điều phối viên đối chiếu ghi chú: chỉ Mệnh đề 04.21 (s_i≤1, Σr*s=0) là chung, s>0 ở cụm là kết quả Ví dụ 04.12; trung bình: giả thiết/phản ví dụ lệch, s06-09 phương trình không suy ra từ hàng A, "có trang tốt với s>0" không suy từ Σ=0 — chấp nhận tất cả |
| 2026-12-23 | Sửa theo rà lại | general-purpose (SendMessage; biên tập) | opus | high | deck | giao |
| 2026-12-23 | Sửa theo rà lại — kết quả | general-purpose (SendMessage) | opus | high | deck v3 | s07-03: hàng chung thay bằng Mệnh đề 04.21; hàng TrustRank $y_\rho=x_\rho/(1-\beta^2)$ (Mệnh đề ghi chú dòng 903) giả thiết khớp phản ví dụ "C cụt"; "s>0 chưa chắc là rác … chỉ nghi khi s gần 1" khớp ghi chú dòng 1002, 1113; s06-09 dẫn từ hàng A; 4 mục nhẹ — điều phối viên đọc mặt trang s07-03, chấp nhận |
| 2026-12-23 | Rà độc lập deck vòng 2 (claude -p; 8 mạch; --prev 1) | claude CLI | opus | high | `nhan-xet-claude-mach*-vong2.md` | xếp hàng sau storyboard Bài 10 vòng 1 |
| 2026-12-23 | Rà độc lập deck vòng 2 — kết quả | claude CLI | opus | high | 8 báo cáo `nhan-xet-claude-mach*-vong2.md` | mạch 1: 7,5–8; mạch 2: 7–8,5; mạch 3: 7–8,5; mạch 4: 7,5–8,5; mạch 5: 7,5–8; mạch 6 HITS: 7–8; mạch 7 (Tổng kết): 6,5–8; mạch 8: 7–7,5; 0 STOP |
| 2026-12-23 | Phân loại vòng 2 (điều phối viên) | — | opus | high | scratchpad `lec04/phan-loai-v2.md` | cùng quy tắc; làm mục hoãn vòng 1 |
| 2026-12-23 | Sửa deck vòng 2 | general-purpose (SendMessage; biên tập) | opus | high | deck, hình | giao |
| 2026-12-23 | Sửa deck vòng 2 — kết quả | general-purpose (SendMessage) | opus | high | deck v4; scratchpad `lec04/deck-bao-cao-v3.md` | 72 + 12, trung vị 30, 0 vượt trần; mạch 7 N1–N5 (s07-02 công thức F_v có nhãn, bảng chỉ kết quả đã chứng minh); mạch 8 q, bảng 1/(1−q), hình nút cụt, vết HITS; mạch 3 và mục hoãn mạch 2, 4; không làm: trang "Một công thức" (72/72), lập luận 30/17 (ngoài ghi chú); kiểm tra đạt — chấp nhận, chờ rà lại chính xác |
| 2026-12-23 | Rà lại chính xác trang đổi (v4) | general-purpose (SendMessage) | opus | high | scratchpad `lec04/ra-deck-chinh-xac-v3.md` | giao |
| 2026-12-23 | Rà lại chính xác v4 — kết quả | general-purpose (SendMessage) | opus | high | scratchpad `lec04/ra-deck-chinh-xac-v3.md` | phát hiện v2 đã sửa; mục dặn kiểm đúng; 0/0/2/4: s07-03 "luôn có s>0" sai khi T=V; s07-02/03 ô ví dụ thiếu tên đồ thị, "tổng 2" cần |S|=2; nhẹ: giả thiết cụm đơn giản, tên h^t, chú giải (3) s03-02, ℓ≥1 — chấp nhận tất cả |
| 2026-12-23 | Sửa trước commit | general-purpose (SendMessage; biên tập) | opus | high | deck | giao |
| 2026-12-23 | Sửa trước commit — kết quả; commit | general-purpose (SendMessage) | opus | high | deck v5 | 6/6 mục; điều phối viên: footer 0, formula [], 84 trang 0 katex-error, xem tờ ảnh trang 61–72 — chấp nhận; commit (chu kỳ 1: 2 vòng rà, điểm cuối 6,5–8,5) |
| 2026-12-23 | NT-DSFA-17 (tác giả: bỏ dòng dẫn trang tiêu đề mạch; dòng từ khóa là kiến thức nắm được sau mạch) | general-purpose | opus | high | deck; scratchpad `strand-lead/bao-cao.md` | bỏ mọi `p.strand-lead`; rà dòng từ khóa theo thuật ngữ ghi chú; ghi chú diễn giả trang tiêu đề mạch thành câu thường (không nhãn), 40–100 âm tiết; lint không mục mới, 66 ảnh hai cỡ; điều phối viên xem tờ ảnh 33 trang tiêu đề mạch — chấp nhận |
| 2026-12-24 | Chu kỳ 2 — rà độc lập deck vòng 3 — kết quả | claude CLI | opus | high | 8 báo cáo `nhan-xet-claude-mach*-vong3.md` | mạch 1: 7,5–8,5; 2: 7,5–8,5; 3: 7,5–8,5; 4: 8–8,5; 5: 7,5–8; 6: 7–8; 7 Tổng kết: 7–8,5; 8 bài tập: 7,5–8; CONTINUE — phân loại `lec04/phan-loai-v3.md` |
| 2026-12-24 | Biên tập chu kỳ 2 (sau vòng 3) | general-purpose | opus | high | deck, `img/lec-04/`; scratchpad `lec04/deck-bao-cao-c2v1.md` | giao |
| 2026-12-24 | Biên tập chu kỳ 2 — kết quả | general-purpose | opus | high | deck, `img/lec-04/` (2 hình mới, 6 sửa); scratchpad `lec04/deck-bao-cao-c2v1.md` | 44 làm, 33 bác có lý do; 72 + 12; CSS đề xuất `.reveal.course-deck.lecture-04 .ln-compact .katex { white-space: nowrap; }` — điều phối viên kiểm phạm vi, thêm vào lecture-course.css; lint (trung vị 30), footer 0, formula [] — chấp nhận, đóng băng c2v1 |
| 2026-12-24 | Rà chính xác c2v1 (trang đổi) | general-purpose | opus | high | scratchpad `lec04/ra-deck-chinh-xac-c2v1.md` | giao |
| 2026-12-24 | Chu kỳ 2 — rà độc lập deck vòng 4 | claude CLI | opus | high | `nhan-xet-claude-mach*-vong4.md` | xếp hàng sau Bài 03 vòng 4 |
| 2026-12-24 | Rà chính xác c2v1 — kết quả | general-purpose | opus | high | scratchpad `lec04/ra-deck-chinh-xac-c2v1.md` | 30 trang đổi, 9 SVG; 0 chặn, 1 nghiêm trọng (s06-08 «a_j ≥ h_i» sai sau CHUẨN-HÓA-MAX — phản ví dụ a²_A = 3/10 < h¹_B = 1/2; viết theo Mệnh đề 04.26 cho véc-tơ chưa chia), 2 trung bình (s04-03 «=» phải «≥»; s07-02 hình chọn-v đặt HITS như F_v bỏ (3)), 5 nhẹ — chấp nhận; sửa cùng lượt phân loại vòng 4 (vòng 4 xếp hàng trên bản đóng băng c2v1) |
| 2026-12-24 | Tác giả: «Commit nốt các sửa của chu kì 2 đã làm và sửa lỗi nghiêm trọng ở Deck 04, sau đó dừng» | — | — | — | — | chu kỳ 2 dừng ở c2v1; vòng 4 không chạy tiếp (mạch 1–2 đã có báo cáo, giữ làm tư liệu) |
| 2026-12-24 | Biên tập: sửa s06-08 (chuỗi bất đẳng thức sau CHUẨN-HÓA-MAX, theo Mệnh đề 04.26) | general-purpose | opus | high | deck | giao; hai phát hiện trung bình (s04-03, s07-02) và năm nhẹ để tác giả xem |
| 2026-12-24 | Biên tập s06-08 — kết quả; điều phối viên kiểm | general-purpose | opus | high | deck (1 dòng) | chấp nhận: «$(L^{\mathsf T}h)_j\ge h_i>0\Rightarrow(La)_i\ge a_j>0$» — đúng với mọi véc-tơ không âm (tổng các số hạng không âm ≥ một số hạng), dương giữ nguyên khi chia cho số dương; khớp Mệnh đề 04.26. Diff c2v1 chỉ 1 dòng; lint không đổi, footer 0, overflow []; ảnh 1600/390 điều phối viên đã xem |
| 2026-12-24 | Điều phối viên: kiểm cuối, commit c2v1 + s06-08 | — | — | — | deck | lint 0 chặn (SYLL40 s06-08 48, s06-09 46 — trang «Tính đúng», trần 50), trung vị 30; footer 0; overflow []; trình duyệt 1600/390 0 lỗi |
