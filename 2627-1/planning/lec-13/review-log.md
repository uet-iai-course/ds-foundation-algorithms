# Nhật ký rà soát Bài 13

## Trạng thái bản nháp

- HTML: `2627-1/lecture-13-chi-muc-truyen-thong-va-bam-tinh.html`.
- Giữ 59 trang và thứ tự hiện tại: 49 trang giảng, 10 trang recitation.
- Bảy `<section>` ngoài lần lượt là `P00–A03`; `B00–B08`; `C00–D01`; `H00–H06`; `M00–M07`; `T00–T01`; `X00–X08`.
- Phần giảng giữ 120 phút, recitation giữ 60 phút. Thời lượng chỉ nằm trong storyboard, không nằm trong ghi chú diễn giả.
- `2627-1/index.html` đã có đúng một thẻ Bài 13 và liên kết đúng tới HTML; không sửa tệp chỉ mục.
- Đây là bản sau kiểm định storyboard, năm báo cáo độc lập và lượt chỉnh tuần tự; QA cuối còn thuộc điều phối viên.

## Quyết định nguồn và cấu trúc

- Dùng *Database System Concepts* 7e, Chương 14 làm trục cho chỉ mục, B+-Tree, B-Tree và băm tĩnh.
- Dùng Chương 14, trang chiếu 71–75 cho bitmap cơ sở; Chương 24, trang chiếu 11–15 cho bitmap tồn tại và NULL.
- Bài tập lấy trực tiếp từ 14.1, 14.3(b), 14.4 và 14.13. Chuẩn trang PDF: đề PDF 1/tr.43 và PDF 3/tr.45; lời giải PDF 1/tr.99, PDF 2/tr.100, PDF 4/tr.102, PDF 10–11/tr.108–109.
- Đặt wrapper theo tuyến `P+A`, `B`, `C+D`, `H`, `M`, `T`, `X`; không đổi thứ tự hoặc 59 ID.
- Không dùng MMDS hoặc Stanford CS246 vì không thuộc cụm nguồn của bài này.

## Vấn đề và quyết định bản nháp

| Mức độ | Trang | Vấn đề | Bằng chứng | Quyết định |
|---|---|---|---|---|
| chặn bàn giao | Toàn bài | Có chín wrapper ngoài | Hai cặp phần liên tiếp cùng một tuyến học thuật | Gộp hai cặp wrapper để còn bảy mạch. |
| nghiêm trọng | 59 notes | Notes chứa thời lượng | Có 61 lần nhắc thời lượng trong ghi chú | Xóa toàn bộ; giữ 120+60 trong storyboard. |
| nghiêm trọng | M00, M04, T01 | $q$ chưa loại NULL | Bitmap NULL là bitmap phụ, không thuộc $q$ bitmap giá trị/dải | Định nghĩa $q$ là số giá trị hoặc dải không NULL; dung lượng tối đa $(q+2)R$. |
| nghiêm trọng | C08 | Thứ tự xử lý thiếu lá không khớp nguồn | Nguồn thử gộp nếu hai nút vừa; nếu không mới phân phối lại | Sửa mặt slide và notes theo quy tắc nguồn. |
| nghiêm trọng | C09, X06 | Dẫn sai phần và trang lời giải | Delete 23/Delete 19 là 14.4(d,e), lời giải PDF 4/tr.102 | Sửa HTML và planning về đúng mốc. |
| nghiêm trọng | C05 | Hình chưa nói nút tràn là gốc | Ví dụ nguồn tạo gốc mới chứa 15 | Sửa HTML và SVG: gốc trong bị tràn, 15 được đẩy lên gốc mới. |
| trung bình | H01, H05 | Công thức suy ra dễ bị hiểu là phát biểu nguyên văn của nguồn | Nguồn mô tả sức chứa và chuỗi tràn, không chốt hai công thức tại trang dẫn | Ghi $\alpha=N_e/(Mc)$ và $1+t+D$ là suy ra của bài giảng. |
| trung bình | H02 | Hình có thể bị hiểu là bảng chỉ có ba ngăn | Nguồn dùng 10 ngăn nhưng hình chỉ vẽ các ngăn nhận bốn khóa | Gắn nhãn “trích ngăn 1–3 trong tổng 10 ngăn” trên slide, SVG và mô tả tiếp cận. |

## Kiểm định storyboard

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa / quyết định |
|---|---|---|---|---|
| nghiêm trọng | Wrapper toàn bài | Chín phần nguồn chưa thành 5–7 mạch | Chuẩn yêu cầu 5–7 wrapper; ranh giới P/A, A/B, C/D, D/H tranh cùng chức năng | Dùng đúng bảy wrapper `P+A`, `B`, `C+D`, `H`, `M`, `T`, `X`; giữ nguyên 59 ID và thứ tự. |
| trung bình | M03–M07 | Chu trình bitmap cho sẵn kết quả trước kiểm tra và trộn bitmap cơ sở với NOT | M03 hiện đáp án trực tiếp; NOT là trường hợp biên riêng | Đổi M03 thành câu hỏi + fragment; ghi hai cụm `M00–M04` và `M05–M07`. |
| trung bình | C10–C11 | Xóa thiếu bất biến và lập luận tiến triển | Giả mã chỉ nêu mượn/gộp, chưa chứng minh nút ngoài vị trí hiện tại hợp lệ | Thêm bất biến, bảo toàn của phân phối/gộp, tiến một mức và co gốc. |
| nhẹ | Các ranh giới C11, D01, H06, M07 | Câu nối giữa mạch chưa hiện trong notes | Chuyển chủ đề cây→băm→bitmap→tổng hợp còn đột ngột | Thêm câu chuyển cụ thể ở bốn notes; đã áp dụng. |

## Năm báo cáo độc lập

### Góc nhìn sinh viên

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa / quyết định |
|---|---|---|---|---|
| trung bình | P01, B07 | Tiên quyết và tải ký hiệu chưa được nhắc đủ | Sinh viên cần logarit, mô hình khối và phân biệt $K,L,J,D$ | Thêm nhắc tiên quyết ở P01; B07 gom chú giải ký hiệu trên mặt slide. |
| trung bình | M03 | Đáp án xuất hiện trước thao tác | Finance AND S4 và vị trí ứng viên được cho sẵn | Đổi thành tự tính AND, liệt kê vị trí và bộ lọc dư trước fragment. |

### Chuyên gia giải thuật và khoa học dữ liệu

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa / quyết định |
|---|---|---|---|---|
| trung bình | C05 | Ví dụ tách gốc có thể bị đọc như bước tiếp của vết chèn 8 | Dữ liệu [5,10,15,20,25,30] không thuộc vết 14.4 | Gắn nhãn “ví dụ độc lập” trên mặt slide và notes. |
| trung bình | T00 | Chi phí B-Tree còn mơ hồ | “mức tìm thấy + D” không nêu số nút hay cận xấu nhất | Ghi số nút đọc đến khi thấy khóa, tối đa $d+1+D$. |

### Độ chính xác toán học và thuật toán

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa / quyết định |
|---|---|---|---|---|
| trung bình | B04, B07, T00 | RID-list chưa được phản ánh trong $K$ và I/O | Danh sách dài có thể chiếm khối ngoài lá; công thức cũ bỏ chi phí đó | Định nghĩa $K$ theo mục lá, thêm $J$ và dùng $d+1+J+D$ / $d+1+L+J+D$. |
| trung bình | H01, H05, T00 | $1+t+D$ thiếu giả thiết để là số khối chính xác | H01 chỉ nói bucket “thường” là một khối | Chốt mô hình một bucket = một khối, không bộ nhớ đệm; ghi đây là suy ra của bài giảng. |

### Phản biện học thuật và giảng dạy

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa / quyết định |
|---|---|---|---|---|
| nghiêm trọng | C10–C11 | Thuật toán xóa đúng cục bộ nhưng thiếu chứng minh đúng và dừng | Chưa nêu bất biến, hiệu lực phân phối/gộp hoặc co gốc | Bổ sung toàn bộ lập luận trên C10–C11 và giữ quy tắc gộp-nếu-vừa của C08. |
| trung bình | M04–M05 | $E$ và NULL xuất hiện không có động cơ | M04 chỉ báo dung lượng, M05 chuyển thẳng sang NOT | Thêm câu báo lỗi lật bit đã xóa/NULL trước công thức NOT. |

### Kết nối và mạch viết

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa / quyết định |
|---|---|---|---|---|
| chặn bàn giao | Wrapper toàn bài | Ranh giới wrapper không đúng bảy mạch đã chốt | P đứng riêng; A+B và D+H bị gộp sai chức năng | Sửa wrapper thành đúng bảy phạm vi đã ghi; không đổi ID/thứ tự. |
| trung bình | C11→D00, D01→H00, H06→M00, M07→T00 | Đầu ra mạch trước chưa phát tín hiệu cho mạch sau | Notes thiếu câu thu hồi nhu cầu thứ tự và dạng truy vấn | Thêm bốn câu chuyển; rà hai trang lân cận, không cần đổi thứ tự. |

## Sai khác có chủ ý so với nguồn

- Chuẩn hóa $m$ là số con tối đa, $d$ là số cạnh gốc–lá, $K$ là số mục khóa ở lá, $J$ là số khối RID-list ngoài lá và $M$ là số ngăn băm.
- B+-Tree là trọng tâm; B-Tree chỉ dùng để đối chiếu vị trí dữ liệu, hệ số phân nhánh và truy vấn khoảng.
- Dùng vết $m=6$ của bài 14.3(b) xuyên suốt phần giảng và recitation; không làm 14.3(a,c).
- Tách lá sao chép khóa nhỏ nhất của lá phải; tách nút trong đẩy khóa giữa và bỏ khóa đó khỏi hai nút mới.
- Sửa lỗi in của lời giải sau Insert 8: lá phải giữ $[19,23,29,31]$, không phải $[9,23,29,31]$.
- Với 14.13(b), `Finance AND S4` chỉ tạo ứng viên; vẫn đọc bản ghi và lọc lương từ 80.000.
- $\alpha=N_e/(Mc)$ và $1+t+D$ là hai suy ra của bài giảng từ mô hình nguồn, không được trình bày như công thức nguyên văn của nguồn.
- Hình băm là trích các ngăn 1–3 trong tổng 10 ngăn. Biến thể dẫn xuất đặt $c=1$, cho Physics ở ngăn nhà 3 và Elec. Eng. ở một ngăn tràn, nên $t=1$.

## Tự rà biên tập

- `no-ai-slop`: giữ câu ngắn, trực tiếp; không thêm số liệu, khẩu hiệu hoặc nhận định không có nguồn. Bản cuối của lượt soạn được đối chiếu `eval.md`.
- Quill: rà bảy mạch và tính liên tục của $m,d,f,K,M,c,N_e,t,L,D,R,q,w,E,V_v,V_{\mathrm{NULL}}$. Không tạo `quill.json`.

## Rà lại sau chỉnh sửa

- Tác tử độ chính xác rà lại B07, C10–C11, H01–H05 và T00: đạt. Ký hiệu $K,L,J,D$, mô hình băm một ngăn bằng một khối, tiến triển của xóa B+-Tree và các cận I/O đã có đủ giả thiết.
- Tác tử kết nối và mạch viết rà lại toàn bài sau khi gộp wrapper: đạt. Bảy mạch ngoài lần lượt là `P+A`, `B`, `C+D`, `H`, `M`, `T`, `X`; các ranh giới và câu nối không còn lỗi nghiêm trọng.

## Kiểm định cuối

- Kiểm tra tĩnh: 59 `data-slide-id` duy nhất, 59 khối ghi chú, 59 dòng storyboard đúng thứ tự, 7 `<section>` ngoài, 10 SVG có mô tả thay thế; không có ảnh raster, tài nguyên mạng cốt lõi, liên kết hỏng hoặc thời lượng hiển thị.
- Rà trực quan ban đầu phát hiện lỗi **chặn bàn giao** tại B07: thẻ `<strong>` của $f=\lceil m/2\rceil$ chưa đóng làm trình duyệt lồng các mạch sau vào B07. Đã đóng thẻ, kiểm tra DOM xác nhận đúng bảy wrapper và đúng các trang con, rồi chạy lại toàn bộ kiểm định.
- Ở M03, tiêu đề dài chạm mép trái trong khung hẹp. Đã rút từ “Tự tính tập ứng viên trước khi lọc dư” thành “Tính tập ứng viên trước lọc dư”, không đổi nội dung; ảnh chụp lại ở hai khung xác nhận đọc đủ.
- `python3 -m reloadserver 8765` không chạy vì môi trường thiếu mô-đun `reloadserver`. Cổng 8765 đang thuộc một máy chủ của người dùng tại kho khác nên được giữ nguyên; dùng máy chủ dự phòng cục bộ tại cổng 8766 để kiểm định.
- Chromium 1280×720 và 800×600: đủ 59 trang, không lỗi console, không lỗi KaTeX, không tràn biên. Rà ảnh liên hệ toàn bộ và ảnh riêng B07, C10–C11, H02, M03, T00: không còn chồng lấn hoặc cắt nội dung. Điều hướng bàn phím `P00 → B00 → B01` đạt.
- Codex Slides: dự án `20260828012219-b-i-13-ch-m-c-truy-n-th-ng-v-b-m-t-nh-3hv7` vẫn ở trạng thái nháp với 0 trang; bản HTML cuối đã tải lên thành material `20260830165811833-mdaa.html`. Môi trường hiện không cung cấp bề mặt Browser trong trình soạn thảo, nên không tuyên bố đã rà trực quan bằng Codex Slides; kiểm định trực quan dùng RevealJS cục bộ như trên.
- `git diff --check` và kiểm tra phần thay đổi được chạy lại trước commit. Chỉ các tệp thuộc Bài 13 được đưa vào commit; thay đổi cấu hình và tệp người dùng ngoài phạm vi được giữ nguyên.

## Ghi chú tự học Bài 13

### Điều phối OpenRouter

- Ba reader `z-ai/glm-5.3-flash`: kế hoạch `11965`, nguồn `31332`, bản đồ chủ đề `78833`. Codex chính giữ 11 chủ đề; gộp nhắc tiên quyết vào N01, bác bảng lỗi lặp và mục đọc thêm ngoài phạm vi.
- Writer `deepseek/deepseek-v4-flash-0731` phiên `94655` đã ghi bản nháp trước khi chạm giới hạn công cụ. Codex chính chỉ hợp nhất phần đã ghi và kiểm chứng, rồi trực tiếp áp dụng các sửa được reviewer phê duyệt.
- Năm reviewer GLM: nguồn `60597`, toán–thuật toán `29726`, sư phạm `81489`, mạch `64599`, viewer `42582`. Lượt sư phạm đầu chạm giới hạn công cụ; lượt thu hẹp đọc đúng `goal.md` và bản cuối trả `PASS`.
- Tái kiểm toán–thuật toán `8408` và mạch viết `73590` đều `PASS`. Gốc tạm không chứa `.env`, bí mật hoặc thông tin xác thực.

### Phát hiện và quyết định

| Mức | Phát hiện | Quyết định |
|---|---|---|
| nghiêm trọng | Writer tính cận lá $m=6$ thành 2–5 và ghi $d=2$ cho cây gốc nối trực tiếp tới lá | Sửa thành 3–5 khóa và $d=1$; bổ sung cận $d=O(\log_f K)$ cùng giả thiết gốc |
| nghiêm trọng | Vết xóa 19 gọi việc gốc còn ba con là “co gốc” | Sửa thành gộp lá, xóa phân cách 19 và giữ gốc $[7,10]$; co gốc chỉ khi còn một con |
| trung bình | Giả mã chèn coi cha có $m$ con là tràn; giả mã xóa thiếu nhánh khóa vắng | Tràn chỉ khi có hơn $m$ con; khóa vắng dừng và cây không đổi |
| trung bình | Ghi chú dùng vị trí bitmap 1–12 trong khi deck dùng 0–11 | Chuẩn hóa toàn bộ ghi chú về 0–11; Wu ở 1, Singh ở 8; chuỗi bit không đổi |
| trung bình | Cơ chế tách lá cứng hóa 3–3 và bảng tổng hợp bỏ $L$ | Viết $\lceil m/2\rceil$–$\lfloor m/2\rfloor$, vết $m=6$ là 3–3; truy vấn khoảng gồm dò và quét thêm $L$ lá |
| nhẹ | Hai SVG được lặp với chú thích không đúng nội dung cụ thể; hint 14.4 nói co gốc | Chỉ dùng mỗi SVG một lần; sửa hint thành thiếu và gộp lá |

Hai đề xuất không áp dụng:

- Không chèn `note-topic-id` vào ghi chú công khai; mã nội bộ chỉ thuộc outline, storyboard và review log theo AGENTS.md.
- Không đổi liên kết deck trong Markdown thành `../../...`; viewer tải Markdown tại `2627-1/material-viewer.html`, nên liên kết hiện tại phân giải đúng. Liên kết riêng ở header và kiểm thử Chromium đều mở đúng deck.

### Biên tập và tính liên tục

- `$no-ai-slop`: bỏ nhịp dẫn máy móc, Việt hóa “đống”, “ngăn”, “chuỗi tràn”, “mã định danh bản ghi”; giữ tên thuật toán và thuật ngữ chuẩn khi cần. Không thêm dữ kiện hoặc làm mạnh hơn kết luận nguồn.
- `$quill`: rà tuyến N01–N11; thống nhất $m,f,K,d,L,J,D,M,c,N_e,t,R,w,q,E,V_v,V_{\mathrm{NULL}}$; giữ cùng quy ước vị trí 0-based với deck. Không tạo `quill.json`.

### Kiểm định viewer và index

- Chromium ở $1280\times720$ và $390\times844$: 31 heading khớp 31 liên kết mục lục, 249 biểu thức KaTeX, không lỗi KaTeX, 10 SVG không hỏng, 5 khối mã `text`, 28 khối gập đóng mặc định, không tràn ngang hoặc lỗi console.
- Bàn phím đạt cho liên kết bỏ qua nội dung và khối gập. Viewer từ chối đường dẫn vượt thư mục và ghép tài liệu với deck khác số bài.
- Bản in A4 dài 24 trang; mọi `hint`/`solution` tự mở, mục lục và thanh thao tác bị ẩn, không có hình vượt khung. Ảnh chụp toàn trang rộng và hẹp được xem trực quan, không thấy nội dung bị cắt.
- Chỉ sau khi viewer đạt mới thêm liên kết Bài 13 vào index. Kiểm thử từ index ở hai khung xác nhận đúng một liên kết, nhận focus bàn phím, mở đúng deck/tài liệu, 10 ảnh và KaTeX không lỗi.
- Kiểm tra tĩnh: một H1; 14 `exercise`, 14 `hint`, 14 `solution`, 42 dấu đóng; 5 khối mã; 10 SVG XML hợp lệ; không delimiter toán bị cấm; `git diff --check` đạt.

## Vòng đồng bộ deck với ghi chú — 2026-09-02

- Reader kế hoạch phiên `98497`, reader nguồn phiên `48249` và tái kiểm `68155` dùng `z-ai/glm-5.3-flash` qua OpenRouter; cùng chốt bản vá hẹp, inventory 59 trang/notes/ID, bảy phần ngoài, 49+10 trang và 120+60 phút.
- Writer phiên `7280` dùng đúng `deepseek/deepseek-v4-flash-0731` qua OpenRouter trong `/tmp/lec13-deck-writer-retry.pYlJtt/`; phiên thử `10704` hết thời gian trước khi ghi và bị loại. Codex kiểm diff rồi áp dụng trực tiếp các sửa đã duyệt, đồng thời thay ba câu writer còn cụt ở A03, C06A và T01.
- Sửa tên bản ghi nguồn thành `Srinivasan Comp. Sci. 65000`, chuẩn hóa $V_{\mathrm{NULL}}$ ở M05, ghi rõ hai biểu thức I/O tại B07 là suy ra của bài giảng, và chuẩn hóa nhãn/ARIA của thẻ Bài 13 trong index.
- `$no-ai-slop`: biên tập hẹp speaker notes đã chốt; giữ nguyên dữ kiện, công thức, thuật toán và nguồn. Quill: tuyến nhu cầu→B+-Tree→B-Tree→băm→bitmap→tổng hợp→recitation và hệ ký hiệu $m,f,K,d,L,J,D,M,c,N_e,t,R,w,q,E,V_v,V_{\mathrm{NULL}}$ liên tục; không tạo `quill.json`.

### Năm cổng reviewer

- Nguồn, phiên `34991`: **GO**; xác nhận dữ liệu 14.13, M05, B07 và recitation khớp nguồn. Phiên `22964` bị loại vì ghép sai đường dẫn và chạm giới hạn công cụ.
- Toán–thuật toán, phiên `71792`: **GO**; kiểm lại B+-Tree, băm, bitmap và các vết tính. Phiên `52747` chạm giới hạn công cụ và bị thay bằng lượt hợp lệ.
- Sư phạm, phiên `33642`: **GO**; xác nhận 59/59/7, 49+10, 120+60 và mạch bài liên tục.
- Văn phong, phiên `67807`: **GO**; không còn lỗi AI-slop chặn. Ba gợi ý đổi tiêu đề/nhãn nhẹ không được áp dụng vì không sửa lỗi và nhãn sản phẩm recitation phục vụ tiêu chí bắt buộc.
- Kỹ thuật, phiên `84667`: **GO** sau khi Codex xác minh điều kiện duy nhất của reviewer. Dossier tối giản không chứa bốn CSS nên worker yêu cầu kiểm sự tồn tại; cả bốn CSS RevealJS và `index-pages.css` đều có trong workspace. Cấu trúc 59/59/7, 49+10, SVG, cấu hình Reveal, index, viewer và phạm vi diff đều đạt.

### Kiểm định runtime

- Chromium duyệt đủ 59 trang ở $1280\times720$, $800\times600$ và $720\times900$: không tràn, không lỗi console/KaTeX hoặc tài nguyên; điều hướng bàn phím đạt.
- Viewer ở khung rộng/hẹp có 31 heading, 17 liên kết mục lục, 249 biểu thức KaTeX, 10 hình và 28 khối gập đóng mặc định; không tràn hoặc lỗi. Bàn phím, bản in, chặn path traversal và chặn ghép sai bài đều đạt.
- PDF deck có 59 trang; PDF viewer có 24 trang và tự mở hint/solution khi in.
- Index chứa đúng một liên kết Bài 13, mở đúng cặp doc/deck và không lỗi runtime.
- Dự án Codex Slides `20260828012219-b-i-13-ch-m-c-truy-n-th-ng-v-b-m-t-nh-3hv7` truy cập được nhưng vẫn là draft 0 slide; không có canvas để đối chiếu, nên kiểm định hình ảnh dựa trên Chromium thật và không tuyên bố đã kiểm canvas.

## Bổ sung trang tiêu đề mạch 2026-10-14

Căn cứ: `AGENTS.md` mục "Trang tiêu đề mạch" và hai gạch đầu dòng về mạch mở đầu, mạch kết luận trong "Mẫu RevealJS bắt buộc"; yêu cầu người dùng 2026-10-14 bổ sung trang tiêu đề mạch cho các bài đã phát hành theo từng đợt có nhật ký. Đợt 2 gồm Bài 07–15; một tác tử soạn duy nhất ghi tệp (Claude Opus 5.5; loại tác tử và effort do điều phối ghi theo lệnh gọi Agent); không commit.

Trang thêm (6), mỗi trang là `<section>` trong đầu tiên của section ngoài, `class="strand-title"`, `id="mach-N"`. Mã `<tiền tố>00` đã thuộc trang nội dung đầu mạch nên dùng `<tiền tố>T`:

| N | Mã | Tên mạch | Dòng dẫn |
|---:|---|---|---|
| 2 | BT | Tìm kiếm trên B+-Tree | Muốn tìm một khóa hoặc một khoảng trong tệp lớn, phải đi một đường gốc–lá qua các nút vừa một khối. |
| 3 | CT | Cập nhật B+-Tree và B-Tree | Muốn cập nhật chỉ mục mà không xây lại, phải tách, mượn hoặc gộp nút trên một đường gốc–lá. |
| 4 | HT | Băm tĩnh | Muốn trả mọi bản ghi có một khóa cho trước, phải băm khóa vào một ngăn và kiểm khóa thật trên chuỗi tràn. |
| 5 | MT | Bitmap Index | Muốn lọc nhiều điều kiện mà không quét toàn quan hệ, phải mã mỗi giá trị bằng một chuỗi bit theo bản ghi. |
| 6 | TT | Tổng kết và chuyển tiếp | Muốn chọn chỉ mục, phải đối chiếu đường I/O của từng loại truy vấn với chi phí cập nhật và dung lượng. |
| 7 | XT | Bài tập vận dụng | Muốn kiểm các thao tác chỉ mục bằng tính tay, phải dựng, cập nhật cây và bitmap trên dữ kiện của giáo trình. |

Dòng dẫn 20–23 âm tiết; từ khóa 4–5 cụm; ghi chú diễn giả 80–97 âm tiết, viết từ nội dung các trang trong mạch. Số trang 59 → 66. Các trang nội dung đầu mạch (B00, C00, H00, M00, T00, X00) đều có nội dung, không phải trang tiêu đề phần một dòng, và tiêu đề khác tên mạch; giữ nguyên.

Trang Nội dung: bài chưa có trang này; thêm `P03` (`class="agenda-slide"`, `<h2>Nội dung</h2>`, `ol` 1–7) ngay sau trang mục tiêu P01 (đứng ngay sau trang bìa), tên trùng từng chữ với tên mạch; mạch 1 đặt tên "Mở đầu". Mặt trang khoảng 29 âm tiết; notes một câu cho mỗi mạch, nêu quan hệ suy luận. Mã `P03` theo dãy mã P của mạch mở đầu. Quyết định: thêm (0,5 phút lấy từ trang bìa).

Trang P02 "Mạch của bài" giữ nguyên; nó mô tả bốn chủ đề bằng thẻ, không đánh số, không khớp các mạch, nên không thay được trang Nội dung. Việc gộp P02 để đợt sau. Mạch 3 gồm cả D00–D01 về B-Tree nên tên là "Cập nhật B+-Tree và B-Tree". Mạch 6 đặt tên "Tổng kết và chuyển tiếp" theo `AGENTS.md`, vì T00–T01 là hai bảng đối chiếu, chưa có câu hỏi tự kiểm tra.

Cố ý chưa làm (việc của đợt sau): mạch mở đầu đầy đủ (Tiên quyết và quy ước, Vấn đề trung tâm, câu luận đề trên trang bìa); chuẩn mật độ mặt trang; mạch kết luận theo khuôn mới (bảng tổng kết ba cột, trả lời vấn đề trung tâm, câu hỏi tự kiểm tra, nguồn và tài liệu đọc). Bài 13 còn khối `<style>` riêng và không mang lớp `.course-deck` (có từ trước, ngoài phạm vi). Không sửa CSS, SVG, ghi chú bài giảng, index.

Kiểm tra: section mở/đóng 73/73; 66 `data-slide-id` và 6 `id` duy nhất. Chromium Playwright trên máy chủ cục bộ cổng 8771: ở 1600×900, `#/2` … `#/7` mở đúng trang tiêu đề mạch tương ứng (`id`, số thứ tự khớp); khối tiêu đề nằm trong khung (đáy lớn nhất 700 px trên 900 px), không cuộn ngang; 0 lỗi console, 0 `.katex-error`, không yêu cầu mạng ngoài; trang Nội dung đọc ra đúng tên các mạch. Ở 390×844, RevealJS chuyển sang chế độ cuộn và bỏ qua hash khi nạp; các trang được chụp sau khi cuộn tới phần tử, không tràn ngang. Đã tự xem ảnh. `git diff --check` sạch.

### Sửa sau rà lại đợt 2 (2026-10-14)

Theo báo cáo rà lại đợt 2 (không có phát hiện chặn bàn giao, nghiêm trọng hoặc trung bình), viết lại 4 ghi chú diễn giả của trang tiêu đề mạch: bỏ các câu lấy tài liệu hoặc trang làm chủ ngữ ("Phần này …", "Trang đầu …", "trang tiếp …", "Phần cuối …", "ở phần sau") theo `AGENTS.md` "Tiêu chuẩn trang chiếu và ghi chú diễn giả"; chủ ngữ mới là đối tượng, thuật toán hoặc kết quả; giữ ba ý kế thừa, nhiệm vụ, kết quả giao và độ dài 40–100 âm tiết (no-ai-slop, chế độ Edit). Dòng từ khóa: khoảng trắng trong mỗi cụm và trước dấu "·" đổi thành khoảng trắng không ngắt (`&nbsp;`), nên dấu "·" không đứng đầu dòng và không cụm nào bị tách ở 1600×900; không sửa CSS. Mở: trang P02 "Mạch của bài" trùng chức năng một phần với P03; gộp ở đợt sau. Kiểm lại: section mở/đóng cân bằng; `#/2` … `#/N` mở đúng trang tiêu đề mạch ở 1600×900; 0 lỗi console, 0 `.katex-error`; `git diff --check` sạch.

## Bài 13 mới: Xử lý truy vấn: sắp xếp ngoài bộ nhớ và kết nối (dựng mới từ 2026-12-22)

Các phần trên thuộc Bài 13 cũ (chỉ mục truyền thống và băm tĩnh), nay nằm trong Bài 12 theo quyết định 2026-12-19; giữ lại làm lịch sử. Bài 13 mới dựng theo `sources/source.md` mục "Điều chỉnh 2026-12-19" và trình tự NT-DSFA-14, GC-DSFA-16 (người dùng 2026-12-22, nhắc lại khi khởi động Bài 13: "lưu ý các nguyên tắc về thứ tự trình bày mới").

| Ngày | Vai trò | Loại tác tử | Mô hình | Effort | Tệp | Kết quả, quyết định |
|---|---|---|---|---|---|---|
| 2026-12-22 | Người dùng | — | — | — | — | "ds13": khởi động Bài 13; nhắc áp dụng trình tự NT-DSFA-14, GC-DSFA-16 |
| 2026-12-22 | Lập kế hoạch ghi chú (I.1) | general-purpose (mới) | opus | high | `outline.md` (ghi đè outline Bài 13 cũ, còn trong git) | giao; tiên quyết Bài 12 dẫn theo số mới của kế hoạch dựng lại Bài 12 v2 §4.3 |
| 2026-12-22 | Phân tích nguồn (I.2), chỉ đọc | general-purpose (mới) | opus | high | scratchpad `lec13/phan-tich-nguon.md` | giao |
| 2026-12-22 | Người dùng | — | — | — | — | bố cục mạch như Bài 12: mạch 1 giới thiệu các bài toán (bước 1–3); mạch 2 tính chất bài toán 1 và thuật toán chính (bước 4–8, 10); mạch 3 cải tiến (bước 9, 10); mạch 4–5 bài toán 2 tương tự; mạch 6 kết luận. Đã có trong NT-DSFA-14 "Bố cục mạch"; gửi người lập kế hoạch (SendMessage), kèm R chọn thuật toán chính của bài toán kết nối |
| 2026-12-22 | Người dùng | — | — | — | — | "Ứng dụng ở đây là các ứng dụng thực tế: các thuật toán đóng vai trò nào trong ứng dụng hoặc hệ thống thực tế nào" (đúng NT-DSFA-14 bước 3). Gửi người lập kế hoạch (bảng hệ thống–thuật toán–vai trò–nguồn) và người phân tích nguồn (mục 10: nguồn tài liệu chính thức của hệ thống, được đọc web) |
| 2026-12-22 | Người dùng | — | — | — | — | tiêu đề mạch 2, 4 = tên bài toán + tên thuật toán chính; mạch 3, 5 = tên các cải tiến (đúng NT-DSFA-14 "Tiêu đề") |
| 2026-12-22 | Người dùng | — | — | — | — | **Quyết định:** thuật toán chính của bài toán kết nối là Block Nested-Loop Join; Nested-Loop Join là cách làm thô ở ví dụ của mạch 1; mạch 5: Indexed Nested-Loop → Merge Join → Hash Join → Hybrid Hash Join. Gửi người lập kế hoạch |
| 2026-12-22 | Người dùng | — | — | — | — | "dùng tiếng Việt là chủ đạo, chỉ dịch tiếng Anh ở lần đầu hoặc dùng thuật ngữ tiếng anh cho viết tắt hoặc các từ quá thông dụng". Ghi VP-DSFA-10 (siết VP2, kể cả tiêu đề) và một hàng mục 6 trong `NGUYEN-TAC-HOC-PHAN.md`; nhật ký yêu cầu hàng 60–61. Gửi người lập kế hoạch (bảng thuật ngữ Việt–Anh, tiêu đề tiếng Việt) và người phân tích nguồn |
| 2026-12-22 | Người dùng | — | — | — | — | VP-DSFA-10 tạm thời chỉ cho học phần này; "sau khi tôi thoả mãn với bài 12, bài 13 sẽ áp dụng chung". Bài 12 do một phiên khác soạn song song: phiên này không ghi tệp Bài 12 |
| 2026-12-22 | Người dùng | — | — | — | — | **Quyết định:** trần deck 72 trang giảng + 14 recitation; kết nối trộn lai, điều kiện phức → đọc thêm, loại trùng/gom nhóm → bảng ứng dụng; chọn thay thế: phát biểu 2M có trích dẫn Knuth + trực quan, không chứng minh; tác giả duyệt outline một lần, sau đó điều phối viên tự chạy |
| 2026-12-22 | Phân tích nguồn (kết quả) | general-purpose | opus | high | scratchpad `lec13/phan-tich-nguon.md` | chấp nhận. Điều phối viên kiểm trong PDF tr. 711–712: $6668+1268+500=8436$ (sách 8932), $832+208+500=1540$ (sách 1640), $832+48+43=923$ (sách 251); $400(2\cdot8+1)=6800$, $2\lceil400/3\rceil+400\cdot15=6268$ đúng. Lỗi khác do người phân tích tính (tr. 717 thiếu $2n_h$; tr. 718 ≈ 13 %; $n_h$ hai định nghĩa; lời giải 15.1, 15.3) sẽ kiểm lại ở vai rà toán. Đề xuất cho tác giả: tham chiếu cũ "Bài 12–15" trong ghi chú đã công bố Bài 01 (dòng 870–873, 910, 1234, 1260), Bài 02 (1766–1767), Bài 07 (1723) |
| 2026-12-22 | Người dùng | — | — | — | — | "tự động làm việc, commit và push, thỉnh thoảng báo cáo tiến độ, tôi sẽ xem kết quả trên website và cho ý kiến nếu cần": bỏ bước tác giả duyệt outline; điều phối viên tự quyết các R, ghi lý do ở đây; commit và push ghi chú, bài tập, deck (theo mạch) khi đạt kiểm tra |
| 2026-12-22 | Lập kế hoạch ghi chú (kết quả) | general-purpose | opus | high | `outline.md` (601 dòng) | **chấp nhận, kèm một sửa.** Điều phối viên đọc mục 0–6 và kiểm số: VD 13.7 $b_b=1$: $2\cdot16+400=432$ lần định vị, $432\cdot4+1200\cdot0{,}1=1\,848$ ms; $b_b=2$: $K=11$, 2 lượt, $2\,000$ lần truyền, $32+200\cdot3=632$ lần định vị, $2\,728$ ms; VD 13.12 $25\,100\cdot4{,}1=102{,}91$ s; VD 13.10 $40\,100\cdot0{,}1+200\cdot4=4\,810$ ms; VD 13.17 $1\,500-2(80+20)=1\,300$. **Sửa (VD 13.16, Mệnh đề 13.32, Mục 6 Bảng 1, R2):** DSC tr. 717 ghi rõ "Ignoring the cost of writing partially filled blocks": $1\,500$ lần truyền và $336$ lần định vị nhất quán với nhau; "336 → 346" không phải lỗi sách. Outline trộn hai quy ước ($1\,500$ bỏ $4n_h$, $346$ tính $2n_h$). Quyết định: ví dụ dùng đủ công thức của Mệnh đề 13.32: $1\,520$ lần truyền, $346$ lần định vị, $1\,536$ ms, kèm một câu: bỏ khối chưa đầy cho $1\,500$ và $336$; so sánh với kết nối băm lai ($1\,300$) dùng cùng quy ước bỏ khối chưa đầy, ghi rõ. Người soạn tính lại Bảng 1 và VD 13.18 theo quy ước đã nêu |
| 2026-12-22 | Điều phối viên quyết các R của outline (tác giả ủy quyền "tự động làm việc") | — | — | — | `outline.md` mục 15 | R1 "đoạn đã sắp" (Bài 12 do phiên khác dựng, báo tác giả về "danh sách đã xếp"); R2 giữ trừ 336 (xem hàng trên); R3 dẫn Knuth §5.4.1 không trang; R4 Mục 6 ở mạch 6; R5 khối đệm trước, chọn thay thế sau (giới hạn của khối đệm là số đường trộn, chọn thay thế bù); R6 vòng ngắn 4/5/6/3 trang; R7 gói mã `materials/lec-13/code/` tự chứa (lớp đếm khối riêng, giao diện như Bài 12 nếu đã có), Python ≥ 3.10, chú thích tiếng Việt, kiểm bằng script chạy được; R8 giữ số sách và thêm VD 13.18 do học phần dựng (ghi "dữ kiện giả định" trong ghi chú theo VP1); R9 ký hiệu $c_s$, $D$, $K$, $n_h$ đánh số $0..n_h-1$, $G_s$; R10 tiêu đề ngắn cho deck quyết ở storyboard; R11 nêu giả thiết theo sách; R12 một câu móc nối Định nghĩa 02.8; R13 đối chiếu số [B12 mới] khi Bài 12 xong (trước commit nếu Bài 12 đã push); R14 đơn vị thập phân; R15 bài cuối mục học phần dựng cho chọn thay thế, kết nối băm lai (BT-DSFA-1, có lý do); R16 báo tác giả; R17 không sửa `CLAUDE.md` (NT-DSFA-14 thắng "No fragment") |
| 2026-12-22 | Soạn ghi chú, SVG, gói mã (I.4) | general-purpose (mới) | opus | high | `materials/lec-13/lecture-note.md` (ghi đè ghi chú cũ), `img/lec-13/` (tệp mới, SVG cũ giữ tới commit deck), bộ sinh hình `tools/courses/…/img/lec-13/`, `materials/lec-13/code/` | giao; `no-ai-slop` Edit; tên deck dự kiến `lecture-13-xu-ly-truy-van-sap-xep-ngoai-bo-nho-va-ket-noi.html` |
| 2026-12-22 | Soạn ghi chú (kết quả) | general-purpose | opus | high | `lecture-note.md` (1 780 dòng), 10 SVG mới, bộ sinh `generate_note_svg.py`, `materials/lec-13/code/` | chấp nhận làm bản đóng băng v1. Điều phối viên chạy: `note_checks.py --exclude-code` 19 945 từ không tính mã (21 513 có mã), 6/6 mục có câu hỏi tự kiểm tra, ### ≤ 4, GC21/GC17 0, GC25 một khối hai cụm (dòng 153); `check_practice.py` "Mọi phép kiểm của Bài 13 đều đạt"; `git diff --check` sạch. Kiểm số: kết nối băm $M=25$: $1\,500+4\cdot4=1\,516$ lần truyền, $2(80+20)+8=208$ lần định vị, $832+151{,}6=983{,}6$ ms. Độ dài trên mức nhắm 16 000 (dưới trần 20 000): giao vai sư phạm đề xuất rút về khoảng 16 000–17 000. Lệch outline do người soạn nêu (Hệ quả 13.23 cần $b_r\le M-2$ hoặc $(M-2)\mid b_r$; Mệnh đề 13.13 giả thiết chia hết; VD 13.3 nguồn DSC Ch. 4) giao vai toán kiểm |
| 2026-12-22 | Rà độc lập ghi chú v1 (5 vai song song, chỉ đọc): người đọc mới; độ chính xác; chuyên gia lĩnh vực; sư phạm và văn phong (`no-ai-slop` Detect); mạch và móc nối | general-purpose (mới) ×5 | opus | high | scratchpad `lec13/reviews/r1…r5-*.md`; bản giao việc chung `lec13/brief-chung-ra-ghi-chu.md` | giao |
| 2026-12-22 | Rà độc lập ghi chú v1 (kết quả) | general-purpose ×5 | opus | high | `reviews/r1…r5` | r1 người đọc mới: 0/2/7/17 (chặn/nghiêm trọng/trung bình/nhẹ), trả lời đúng mọi câu hỏi tự kiểm tra trừ Bài tập 13.6(c) và lý do $2m$; r2 độ chính xác: 0/0/6/14, 213 phép kiểm số khớp, mô phỏng độc lập khớp vết chạy tay, Mệnh đề 13.15(a)(b) đúng trên 2 000 trường hợp; r3 chuyên gia: 0/1/9/17 (kết nối dùng chỉ mục không chỉ cho kết nối bằng, DSC tr. 707); r4 sư phạm: 0/1/13/21 + bảng rút gọn; r5 mạch: 0/3/9/10. Nghiêm trọng gộp: (1) lưu trữ bảng đăng ký học mâu thuẫn giữa VD 13.2 và VD 13.12 (r1, r5, r3); (2) Mệnh đề 13.6 dùng bước của Thuật toán 13.8 đứng sau (r1, r4, r5); (3) ranh giới Mục 4→5 dùng số phép so thay vì I/O (r5); (4) kết nối dùng chỉ mục thu hẹp sai về kết nối bằng (r3) |
| 2026-12-22 | Điều phối viên gộp và quyết | — | — | — | scratchpad `lec13/quyet-dinh-gop-v1.md` | chấp nhận mọi phát hiện trừ phần bác; D1 bảng đăng ký học lưu theo thứ tự chèn, chỉ mục không phân cụm, $c_s=(h_i+2)(t_S+t_T)$ trung bình, tính lại; D2 Mệnh đề 13.6 viết lại thành tính chất của bài toán (không chuyển); D3 giới hạn I/O có số ở kết Mục 4; D4 VD 13.7 dùng số đếm đúng cho $b_b$ không chia hết; D5 dòng "Mô hình" cho lần định vị, Mệnh đề 13.32 "≤" và tính đúng; D6 kết nối dùng chỉ mục cho mọi điều kiện chỉ mục trả lời được; D7 giữ cách đếm DSC tr. 711 cho kết nối trộn, thêm câu trộn thẳng lượt cuối; D8 tối đa một khối Trong thực hành mỗi mục, nguồn MySQL 8.0, PostgreSQL đúng phiên bản; D9 ký hiệu $\ell$, con trỏ không dùng $p$; D10 tên tiếng Anh ở lần đầu; D14 Bài tập 13.3, 13.6, 13.8 chuyển sang `exercises.md`; D15 nhắm 16 000–17 500 từ. Bác: thêm chạy tay cho Thuật toán 13.12 và mã băm lai (thuật toán phụ, vòng rút gọn NT-DSFA-14) |
| 2026-12-22 | Biên tập ghi chú theo `quyet-dinh-gop-v1.md` | general-purpose (tiếp tục, người soạn) | opus | high | ghi chú, SVG, gói mã | giao |
| 2026-12-22 | Biên tập ghi chú (kết quả) | general-purpose | opus | high | ghi chú v2, gói mã, 11 SVG (thêm `bo-nho-lo.svg`) | chấp nhận vào kiểm lại. Điều phối viên chạy: `note_checks.py` 19 808 từ không kể mã (21 438 có mã), dưới trần 20 000, trên mức nhắm; `check_practice.py` đạt. Kiểm số: $c_s=(4+2)\cdot4{,}1=24{,}6$ ms; $100\cdot4{,}1+5\,000\cdot24{,}6=123\,410$ ms; bộ đệm: $3\cdot4{,}1=12{,}3$, $410+61\,500=61\,910$ ms; trộn thẳng $M=25$: $2\cdot500+500=1\,500$ lần truyền, $32+8+500=540$ lần định vị, $2\,160+150=2\,310$ ms. Độ dài: các quyết định thêm khoảng 1 100 từ, cắt bù hết tầng 1–2; lý do vượt mức nhắm (hai bài toán, sáu thuật toán, mô hình đếm) ghi ở đây theo GC-DSFA-6. Câu khung lặp mới ("nên theo mô hình đếm của mục … mỗi" 5 lần) giao vai mạch xét |
| 2026-12-22 | Kiểm lại v2: độ chính xác; mạch và móc nối | general-purpose (tiếp tục r2, r5) | opus | high | `reviews/r2-kiem-lai-v2.md`, `r5-kiem-lai-v2.md` | giao |
| 2026-12-22 | Kiểm lại v2 (kết quả): độ chính xác; mạch | general-purpose (tiếp tục) ×2 | opus | high | `reviews/r2-kiem-lai-v2.md`, `r5-kiem-lai-v2.md` | r2: mọi phát hiện cũ đóng; 263 phép kiểm số 0 lệch; chứng minh đã sửa đúng; mới 0/0/1/6 (điều kiện không phân hoạch đệ quy viết "tương đương" sai vì $n_h$ nguyên, phản ví dụ $M=23$, $b_b=4$). r5: 19/22 đóng (cả 3 nghiêm trọng), 3 đóng một phần; mới 0/0/1/10; câu khung "mô hình đếm của Mục 1" 9 lần (GC28); đề xuất cắt 330–415 từ. Điều phối viên đã tự xem ghi chú v2 trên viewer (máy chủ tĩnh cổng 8841): 1600×900 và 390×844 0 `.katex-error`, 0 lỗi console, 0 yêu cầu hỏng, 11/11 hình, không tràn ngang (1585/1600, 375/390), in PDF được; đã xem ảnh đầu trang và hình `sap-xep-12-ban-ghi`, `chon-thay-the`, `so-sanh-ket-noi` (vết sắp đúng thứ tự (chữ, số)) |
| 2026-12-22 | Quyết định sau kiểm lại v2 | — | — | — | scratchpad `lec13/quyet-dinh-kiem-lai-v2.md` | chấp nhận tất cả; K1–K11 (K2 số lần định vị của VD 13.16 phải khớp đúng phát biểu Mệnh đề 13.32; K7 mốc MySQL 8.0.18/8.0.20; K10 mô hình đếm nêu một lần; K11 cắt, nhắm ≤ 19 400 từ). Giao biên tập viên |
| 2026-12-22 | Biên tập lượt 2 (kết quả, K1–K11) | general-purpose (tiếp tục) | opus | high | ghi chú v3, gói mã, `so-sanh-ket-noi.svg` | chấp nhận vào kiểm lại ngắn. `note_checks.py`: 19 651 từ không kể mã (21 300 có mã), GC25 khối nhiều cụm 0, 6/6 tự kiểm tra. K2: Mệnh đề 13.32 phát biểu lại thành cận trên đúng ($+4n_h$ lần định vị) và thêm (d) trường hợp đúng bằng; điều phối viên kiểm $2(34+134)+20=356$, $356\cdot4+1\,520\cdot0{,}1=1\,576$ ms. Lý do độ dài trên mức nhắm 16 000 (GC-DSFA-6): hai bài toán, sáu thuật toán kết nối và sắp xếp có chứng minh, mô hình đếm; dưới trần 20 000; không cắt thêm nội dung gắn mục tiêu. Ghi chú cho giai đoạn II: số PE 15.3 trong `check_practice.py` đổi theo cận mới (4 708 lần định vị, 19 532,8 ms) |
| 2026-12-22 | Kiểm lại ngắn v3: độ chính xác; mạch | general-purpose (tiếp tục) ×2 | opus | high | `reviews/r2-kiem-lai-v3.md`, `r5-kiem-lai-v3.md` | giao |
| 2026-12-22 | Kiểm lại ngắn v3 (kết quả) | general-purpose (tiếp tục) ×2 | opus | high | `reviews/r2-kiem-lai-v3.md`, `r5-kiem-lai-v3.md` | r2: 0 lỗi từ trung bình trở lên; Mệnh đề 13.32 (b)(c)(d) đúng, 20 000 phân hoạch ngẫu nhiên không vượt cận; 233 phép kiểm 0 lệch; 18/18 khối mã khớp gói; 2 nhẹ (Mệnh đề 13.35 thiếu giả thiết chia hết khi $b_b>1$; thiếu "trước lượt trộn cuối"). r5: 0 lỗi từ trung bình trở lên; F1–F9, K10 đóng; bộ đếm 13.1–13.37, VD 13.1–13.18, BT 13.1–13.5 liên tục; 5 nhẹ (G1 $\mathcal B_i$ trùng $B_j$; G2 hình $b_b$ không câu đọc; G3 câu mở trùng ở VD 13.12, 13.14; G4 thiếu "Mục 6" ở tham khảo; G5 độ dài). Chấp nhận các nhẹ trừ G2, G5 (giữ); giao biên tập viên sửa nhẹ cuối |
| 2026-12-22 | Sửa nhẹ cuối (v4) và kiểm cuối | general-purpose (tiếp tục); điều phối viên | opus | high | ghi chú v4 | biên tập viên sửa 5 điểm nhẹ (giả thiết chia hết của Mệnh đề 13.35, "trước lượt trộn cuối", bảng băm $W_i$, câu mở VD 13.14, "Mục 6" ở tham khảo); điều phối viên đọc diff v3→v4. Kiểm cuối của điều phối viên: `note_checks.py --exclude-code` 19 671 từ (dưới trần 20 000; lý do trên mức nhắm đã ghi), 6/6 tự kiểm tra, GC25 khối nhiều cụm 0; `check_practice.py` đạt; `git diff --check` sạch; viewer (máy chủ tĩnh cổng 8841) 1600×900 và 390×844: 0 `.katex-error`, 0 lỗi console, 0 yêu cầu hỏng, 11/11 hình, không tràn ngang, 53 khối gập đóng, `note-topic-id` ẩn, mục Đọc thêm thu gọn, bản in PDF được; thẻ Bài 13 trên `index.html` ở hai cỡ (ghi chú có liên kết; bài giảng, bài tập "Chưa có"). R13: mọi số hiệu Bài 12 được dẫn (12.1, 12.3, Ví dụ 12.2, 12.3, 12.15, Nhận xét 12.4, 12.20, 12.26, Thuật toán 12.14 TÌM(gốc, $v$), 12.15 TÌM-KHOẢNG, 12.24 TRA-BĂM-TĨNH, 12.32, 12.40 VUN-HEAP/LẤY-ĐỈNH/ĐẨY-VÀO, Mệnh đề 12.18, 12.33, 12.41, Định nghĩa 12.23) khớp ghi chú Bài 12 dựng lại đã commit 008bc55. Commit ghi chú |
| 2026-12-22 | Chọn bài tập (II.1) | general-purpose (mới) | opus | high | scratchpad `lec13/de-cu-bai-tap.md` | chấp nhận: 13.6 PE 15.9 (nhận biết); 13.7–13.8 Ex 15.17 tách (a)(b) đĩa từ và (c) flash (BT-DSFA-6 cho tách); 13.9 PE 15.3(b)–(d), $M$ giữ ký hiệu, (d) so theo khối với băm là phép tính trên dữ kiện của bài; 13.10 PE 15.4 (câu (c) giải lại, sửa lời giải ngược chương r1 nêu); 13.11 PE 15.10 nửa kết nối (định nghĩa trong đề, lời giải sách "FILL IN" nên tự viết); 13.12 Ex 15.21; Thực hành 13.13–13.15 chạy gói mã. Recitation: Ex 15.17 (13.7+13.8), PE 15.3 (13.9). Điều phối viên yêu cầu: 13.9(d) nêu giả thiết $b_b=1$ của lời giải sách cho kết luận "theo khối nhanh hơn ở mọi $M$", kèm dòng chỉ ra $b_b>1$ làm kết nối băm bớt lần định vị. Không bài sách cho chọn thay thế và tính đúng kết nối theo khối: phủ bằng Bài tập 13.3 và câu hỏi tự kiểm tra Mục 4 của ghi chú (BT-DSFA-1, BT-DSFA-7). Giao soạn |
| 2026-12-22 | Soạn bài tập (II.2) | general-purpose (tiếp tục) | opus | high | `materials/lec-13/exercises.md` v1 (467 dòng, 5 861 từ) | 10 bài 13.6–13.15, ba mức và Thực hành; mọi số tính lại bằng gói mã, 5 khối mã chạy đúng đầu ra; viewer 1600×900 0 `.katex-error`, 0 lỗi console. Lệch so với lời giải sách: PE 15.3 dùng $M-2$ (Mệnh đề 13.22) thay $M-1$, thêm số lần định vị, kết nối băm là cận trên $+4n_h$ (Mệnh đề 13.32), ngưỡng không đệ quy $M\ge29$, công thức đệ quy $\lceil\log_{M-1}(800/M)\rceil$ (sách lệch ở $M=10$); PE 15.4(c) giải lại bằng bất đẳng thức $n_r c_\ell<C_r+L_s$ (sửa kết luận ngược chương); PE 15.10 lời giải sách "FILL IN", tự viết; Ex 15.17, 15.21 không có lời giải chính thức (đơn vị thập phân, độ trễ flash làm $t_S$). Điều phối viên tự tính lại Ex 15.17: $53\,010$ s, $6\,510$ s, $500{,}04$ s, $506{,}04$ s khớp. Đóng băng v1, giao hai người rà độc lập |
| 2026-12-22 | Rà bài tập v1 (hai vai độc lập, song song, chỉ đọc) | general-purpose ×2 (mới) | opus | high | `bt/reviews/r-acc-v1.md`, `r-ped-v1.md` | độ chính xác toán và thuật toán; sinh viên và sư phạm và văn phong (`no-ai-slop` Detect) |
| 2026-12-22 | Kết quả rà bài tập v1 và phân loại | điều phối viên | — | — | `r-acc-v1.md` 0/0/1/10 (58 phép kiểm, mọi số khớp; quét $M=3..799$; khối mã chạy đúng; các chỗ lệch có chủ ý so với lời giải sách đều đúng); `r-ped-v1.md` 0/1/7/16 | chấp nhận: 13.12(b) chép bảng `ID` của *student* (13) và số bản ghi *takes* theo `ID` (22) từ Hình 4.x vào đề (BT-DSFA-6: dữ liệu sách, không dựng mới; nghiêm trọng); 13.6(c) quy tắc chọn $b_b$ cụ thể; quy ước đơn vị thập phân lên đề 13.7; tên tiếng Anh lần đầu trong tệp cho thuật ngữ chính (VP-DSFA-10); đoạn mở; 13.10 giả thiết $c_\ell$, lá liền nhau, tệp cặp, Kiểm tra lại thật; 13.9 rút đoạn $b_b>1$ còn một câu, bỏ dẫn bài sau (VP20), bỏ vế rỗng $800\le M-2$, "không quá" theo Hệ quả 13.23; 13.6 phân biệt 2 728 ms (công thức) và 2 768 ms (đếm chính xác, Ví dụ 13.7); các nhẹ khác. Chỉnh đề 13.9 so với PE 15.3: thêm $3\le M<800$, $b_b=1$, $t_S$, $t_T$ và câu (d) để hỏi số lần định vị mà đề sách hỏi nhưng không cho dữ kiện thời gian (BT-DSFA-6). Bác bỏ: thiếu bài chứng minh cho mục tiêu 3, vì Bài tập 13.1, 13.4 của ghi chú phủ và BT-DSFA-1 không cho dựng bài mới trong `exercises.md`; bảng sửa cho đúng phần 13.9 phủ. Bác bỏ: liên kết deck chưa có tệp (giai đoạn III). Giao biên tập viên (người soạn, tiếp tục) |
| 2026-12-22 | Bắt đầu giai đoạn III: storyboard (người dùng: "có thể bắt đầu storyboard cho slide deck") | general-purpose (mới) | opus | high | `planning/lec-13/storyboard.md` (ghi đè storyboard Bài 13 cũ đã hết hiệu lực) | brief: khung outline §14 (12+13+9+12+19+7 = 72 + 14), NT-DSFA-14 (trình tự, bố cục sáu mạch, listing chia hàm, chạy tay bằng `fragment`, mật độ trang listing chốt tạm), NT-DSFA-15, VP-DSFA-10, NT1–NT34, P1–P11; mẫu định dạng storyboard Bài 12 (chỉ đọc); recitation 13.7–13.9 của `exercises.md`. Chạy song song với biên tập viên bài tập (khác tệp; P9 chỉ cấm người viết ghi chú và người viết deck cùng lúc). Điều phối viên ghi NT-DSFA-15 (trần 72 + 14 của Bài 13, người dùng 2026-12-22) vào `NGUYEN-TAC-HOC-PHAN.md` |
| 2026-12-22 | Sửa bài tập v1 → v2 | general-purpose (người soạn, tiếp tục) | opus | high | `exercises.md` v2 | đã sửa theo phân loại: 13.12 thêm bảng `student` 13 bản ghi và số bản ghi `takes` theo `ID` (Hình 4.1 tr. 125, Hình 4.2 tr. 126), $s$ dựng, $r$ dò; 13.6(c) quy tắc chọn $b_b$; 13.7 quy ước thập phân lên đề; 13.9 rút gọn, bỏ dẫn bài sau; 13.10 định nghĩa $c_\ell$, $C_r$, $\lambda_s$, $L_s$, giả thiết tệp cặp, Kiểm tra lại thế số; 13.11 thêm bản ghi dP; 13.13–13.15 gợi ý, tên hàm `chi_phi_ket_noi`, tuple; thuật ngữ tiếng Anh lần đầu. 7 khối mã chạy đúng; viewer hai cỡ 0 `.katex-error`, 0 lỗi console. Giao kiểm lại ngắn cho hai người rà (tiếp tục) |
| 2026-12-22 | Kiểm lại bài tập v2 | general-purpose ×2 (tiếp tục) | opus | high | `bt/reviews/r-acc-v2.md`, `r-ped-v2.md` | r-acc: mọi chỗ sửa đúng, 11/11 phát hiện v1 đóng; bảng `student` khớp Hình 4.1 từng ô, số `takes` theo `ID` khớp Hình 4.2; 7 khối mã đúng; 3 nhẹ mới (13.6(c) số đếm lẫn số công thức; 13.10(c) "$r$ không vừa bộ nhớ"; 13.7 thứ tự câu đảo so với sách). r-ped: nghiêm trọng và 7 trung bình đóng, 14/16 nhẹ đóng (2 giữ); 7 nhẹ mới (câu dài 13.9, vị trí $c_\ell$, "Cách mới", câu phụ 13.6 và 13.12, tên tiếng Anh "phân hoạch", "giải quyết tràn"). Chấp nhận tất cả; 13.7 trả về thứ tự (a) thời gian, (b) số lượt của sách 15.17 vì là bài recitation (BT-DSFA-11); 13.9 bỏ vế "ở mọi $M$" vì không có căn cứ trên trang. Giao sửa nhẹ cuối |
| 2026-12-22 | Sửa nhẹ cuối bài tập (v3) và kiểm cuối | general-purpose (người soạn, tiếp tục); điều phối viên | opus | high | `exercises.md` v3 | đã sửa 6 điểm: 13.7 về thứ tự sách (a) thời gian, (b) số lượt; 13.6(c) bốn ứng viên theo công thức 1 848 / 1 288 / 1 748 / 1 888 ms (khớp outline 3.1), ghi rõ dòng nào của Ví dụ 13.7 là số đếm; 13.9 hai câu có số; 13.10 "$r$ chưa sắp và không vừa bộ nhớ"; bỏ câu Hình 4.4; thuật ngữ "phân hoạch (partition)", "giải quyết tràn (overflow resolution)". Kiểm cuối của điều phối viên: 10 exercise / 10 hint / 10 solution, 60 dấu khối; `git diff --check` sạch; viewer (cổng 8841) 1600×900 và 390×844: 0 `.katex-error`, 0 lỗi console, 0 yêu cầu hỏng, không tràn ngang, 20 khối gập; bản in được; đã xem ảnh đầu trang. `index.html`: liên kết "Mở bài tập" cho Bài 13. Commit bài tập |
| 2026-12-22 | Storyboard v1 (kết quả) và quyết định | general-purpose (người viết storyboard) ; điều phối viên | opus | high | `planning/lec-13/storyboard.md` v1 (1 849 dòng, 72 + 14 trang; 11/13/10/12/18/8 + 14) | luận đề bìa 17 âm tiết; mọi số tính lại bằng gói mã, một số mới 4 902 ms ($r_2$ làm quan hệ ngoài, `s07-13`); trung vị mật độ ước khoảng 32 > 30. Quyết định của điều phối viên: (1) bài tập tổng hợp ở Tổng kết là 13.6 (NT15, không khái niệm mới); (2) chấp nhận phân bổ 11/13/10/12/18/8; (3) A4: `b<sub>b</sub>` trong `<pre>`, theo quy ước chỉ số của storyboard Bài 12; (4) xóa hình Bài 13 cũ ở commit deck; (5) câu hỏi mạch 2, 5 là một bước chạy tay hiện ở lượt kế (NT33); (6) cắt ngay ở storyboard tới trung vị ước ≤ 28. Đề xuất sửa ghi chú Ví dụ 13.7 (ghi rõ dòng số đếm) đưa vào hàng chờ tác giả (NT3); bỏ đề xuất thêm 4 902 ms vào 13.9 (bài tập đã công bố, trang `s07-13` tự trình bày). Giao người viết sửa |
| 2026-12-22 | Storyboard v2 (cắt mật độ) | general-purpose (người viết storyboard, tiếp tục) | opus | high | `storyboard.md` v2 | trung vị ước 27 trên 79 trang (v1 khoảng 32), mọi trang dưới trần, trang có hình ≤ 30; cắt bằng bảng thay chữ ở 13 trang (NT30), chuyển số phụ và phi ví dụ xuống ghi chú diễn giả; 72 + 14 trang; quyết định (1)–(6) ghi vào mục 0, 2, 12–15 |
| 2026-12-22 | Cổng storyboard (NT, chỉ đọc) | general-purpose (mới) | opus | high | scratchpad `lec13/sb-gate-v2.md` | đang chạy |
| 2026-12-22 | Chấm độc lập storyboard vòng 1: toàn bài (`--context`) và mạch 1–7, `codex_review.py --engine claude --ask` (lời tác giả + kiểm trình tự NT-DSFA-14, cùng câu như Bài 12) | Claude CLI độc lập (`claude -p`, Opus 5.5, high, chỉ đọc) ×8 | opus | high | `nhan-xet-claude-storyboard[-toan-bai\|-mach k]-2026-12-22-vong1.md` | Codex hết hạn mức tuần tới 2026-12-27 (Bài 12, hàng 925); dry-run xác nhận ghi chú diễn giả đã bỏ khỏi đầu vào. Đang chạy |
| 2026-12-22 | Cổng storyboard v2 (kết quả) | general-purpose | opus | high | scratchpad `lec13/sb-gate-v2.md` | 0/1/13/7; 90/90 số trên mặt trang khớp, gói mã đạt; 20 trang đếm mẫu, một trang lệch quá ±3 (`s03-01`, nhãn SVG chưa tính). Nghiêm trọng: `s07-07` đề 13.9 bỏ giả thiết của câu (b). Trung bình: mục tiêu bị rút ý (`s01-03`); câu > 20 đơn vị; đề bài tập trong mạch thiếu số bài và "Câu hỏi:"; `s06-04` đề 13.6 bỏ ý; NT23 chưa nêu ví dụ duy nhất của mỗi mạch; `s05-09` công thức chỉ bằng số (NT31); bước 8 thiếu loại độ phức tạp; "mạch này" trong ghi chú diễn giả |
| 2026-12-22 | Chấm độc lập storyboard vòng 1 (kết quả) | Claude CLI ×8 | opus | high | `nhan-xet-claude-storyboard-*-vong1.md` | toàn bài 6,5–7,5; M1 6,5–7,0; M2 6,0–7,5; M3 6,5–7,5; M4 6,5–8,0; M5 6,0–7,5; M6 4,5–6,0; M7 5,0–7,0; mọi phần `CONTINUE` |
| 2026-12-22 | Phân loại vòng 1 (gate + 8 báo cáo) | general-purpose (mới, chỉ đọc) | opus | high | scratchpad `lec13/sb-triage-v1.md` | brief: P1/NT3 (không thêm điều ghi chú không có), NT15 (Tổng kết không giảng lại), NT11, trần 72 + 14, NT-DSFA-14 vòng ngắn cho cải tiến, thay đổi cấu trúc chờ tác giả; đang chạy |
| 2026-12-22 | Phân loại vòng 1 (kết quả) và duyệt | general-purpose; điều phối viên | opus | high | `sb-triage-v1.md` | 129 mục: 57 chấp nhận, 30 yêu cầu sửa, 37 bác bỏ, 5 chờ tác giả; không thêm trang. Năm vấn đề lớn: bảng dữ liệu và quy tắc đếm định vị thiếu trên mặt trang mạch 1; mạch 5 không cho thấy khi nào cải tiến thắng kết nối theo khối (thêm 2 050 ms ở `s05-09`, hàng theo khối 298 ms ở `s05-14`; điều phối viên tính lại: $M=20$, $\lceil100/18\rceil=6$ nhóm, $100+6\cdot400=2\,500$ lần truyền, 12 lần định vị, 298 ms ✓); `s07-07` bỏ giả thiết (b); số mạch 3 không truy được; dòng đánh giá (bước 8) thiếu. Điều phối viên duyệt; quyết thay tác giả hai mục trong mạch: `s06-04` giữ một trang ≤ 40 (kết quả trên mặt, lập luận ở ghi chú diễn giả); 13.9(d) tách trang đề bằng cách gộp hai trang recitation, giữ trần 14. Hàng chờ tác giả (NT3): Ví dụ 13.16 diễn giải ($M=20$ băm ít lần truyền hơn nhưng nhiều lần định vị hơn: 356 so với 12); nguồn ở tiêu đề Bài tập 13.3, 13.5 (bài cuối mục do học phần dựng vì sách không có bài về chọn thay thế và kết nối băm lai, BT-DSFA-1 chỉ ràng buộc `exercises.md`). Rút đề xuất ghi chú Ví dụ 13.7. Giao người viết storyboard sửa v3 |
| 2026-12-22 | Người dùng | — | — | — | — | "the report interval is 10 minutes": điều phối viên đặt lời nhắc báo cáo 10 phút một lần (CronCreate trong phiên) |
| 2026-12-22 | Storyboard v3 | general-purpose (người viết storyboard, tiếp tục) | opus | high | `storyboard.md` v3 | 72 + 14 trang (11/13/10/12/18/8 + 14); trung vị ước 28 trên 79 trang, không trang vượt trần; mọi mục chấp nhận và yêu cầu sửa đã áp; `s06-04` một trang 39/40; 13.9(d) có trang đề riêng `s07-10` nhờ gộp hai trang recitation; `s07-06` trả giả thiết (b); mạch 2 đổi thứ tự listing → chạy tay. Phần cắt để giữ trần chuyển xuống ghi chú diễn giả (§12.15) |
| 2026-12-22 | Chấm độc lập storyboard vòng 2 (toàn bài + mạch 1–7, `--prev` vòng 1) | Claude CLI ×8 | opus | high | `nhan-xet-claude-storyboard-*-vong2.md` | đang chạy |
| 2026-12-22 | Chấm độc lập storyboard vòng 2 (kết quả) | Claude CLI ×8 | opus | high | `nhan-xet-claude-storyboard-*-vong2.md` | toàn bài 7,5–8,0 (vòng 1: 6,5–7,5); M1 6,5–7,5; M2 6,5–8,0; M3 7,0–7,5; M4 7,0–8,0; M5 7,0–8,0; M6 4,5–6,5; M7 5,0–7,5; mọi phần `CONTINUE`. "Trực quan hóa" thấp nhất ở hầu hết các mạch |
| 2026-12-22 | Phân loại vòng 2 | general-purpose (người phân loại, tiếp tục) | opus | high | scratchpad `lec13/sb-triage-v2.md` | thêm: phân tích riêng M6, M7 (đòi giảng lại trái NT15, NT-DSFA-12 hay thiếu tên, số, hình đã có); gom đề xuất hình theo trang, dùng lại SVG sẵn có; đang chạy |
| 2026-12-22 | Phân loại vòng 2 (kết quả) và duyệt | general-purpose (tiếp tục); điều phối viên | opus | high | `sb-triage-v2.md` | 79 mục mới: 46 chấp nhận, 13 yêu cầu sửa, 19 bác bỏ, 1 chờ tác giả; mục vòng 1: 26 đóng, 31 chưa đóng; bảy chỉ thị vòng 1 gây lỗi trong v3, có chữ sửa (`s06-03` "ℓ nhỏ" sai: $M=3$, $\ell=100$, theo khối $4\,810$ ms; điều phối viên tính lại $100+100\cdot400=40\,100$ lần truyền, 200 lần định vị, $4\,010+800=4\,810$ ms ✓). M6 thấp vì câu sai, câu hỏi trung tâm không trên mặt trang, hình không số, ký hiệu chưa định nghĩa, √ và VD 13.18 lần đầu ở Tổng kết (trái NT15) → hình mới `chon-ket-noi-slide.svg`, đưa √ về `s05-13`, VD 13.18 về `s05-14`. M7 thấp vì 6 trang 13.9 không hình → ba hình chỉ dùng số của `exercises.md`. Điều phối viên: bác bỏ N0-1 (luận đề mới gộp hai ý, trái NT11; giữ luận đề cũ); N6-7 (cột "Chọn khi", đổi P4) chờ tác giả; M6-9 đã giải quyết. Giao người viết storyboard sửa v4 |
| 2026-12-22 | Storyboard v4 | general-purpose (người viết storyboard, tiếp tục) | opus | high | `storyboard.md` v4 | 72 + 14 trang; trung vị ước 28, không trang vượt trần; bảy lỗi ưu tiên 1 đã sửa (thêm một câu cùng loại ở ghi chú diễn giả `s05-14`); 25 trang có hình (v3: 20), sáu hình mới đặc tả ở §5 (`chon-ket-noi-slide`, `sap-xep-vao-ra`, `phan-ra-nhom-khoi`, `nhom-13-9a`, `nguong-bo-nho`, `mien-m`); luận đề giữ; N6-7, X9, G-4 ở §14. Không làm N2-7, N1-6 vì ghi chú không có (P1) |
| 2026-12-22 | Chấm độc lập storyboard vòng 3 (vòng cuối; `--prev` vòng 2) | Claude CLI ×8 | opus | high | `nhan-xet-claude-storyboard-*-vong3.md` | đang chạy |
| 2026-12-22 | Chấm độc lập storyboard vòng 3 (kết quả) | Claude CLI ×8 | opus | high | `nhan-xet-claude-storyboard-*-vong3.md` | toàn bài 8,0–8,5; M1 7,0–7,5; M2 6,5–8,5; M3 7,0–8,0; M4 8,0–8,5; M5 7,5–8,5; M6 6,0–7,5; M7 6,5–7,5; mọi phần `CONTINUE`. Hết ba vòng storyboard (quy tắc: rồi hỏi tác giả). Điều phối viên quyết, theo ủy quyền "tự động làm việc … tôi sẽ xem kết quả trên website và cho ý kiến nếu cần": không chạy vòng storyboard thứ tư; một lượt sửa v5 theo phân loại vòng 3, ghi điểm còn thiếu vào báo cáo cho tác giả, rồi dựng deck; deck được chấm theo mạch trên trang đã dựng (ảnh), theo chu kỳ của `CLAUDE.md` |
| 2026-12-22 | Phân loại vòng 3 | general-purpose (người phân loại, tiếp tục) | opus | high | scratchpad `lec13/sb-triage-v3.md` | đang chạy |
| 2026-12-22 | Phân loại vòng 3 (kết quả) và duyệt | general-purpose (tiếp tục); điều phối viên | opus | high | `sb-triage-v3.md` | mục vòng 2: 14 đóng, 21 chưa đóng; 73 mục mới: 47 chấp nhận, 8 yêu cầu sửa, 16 bác bỏ, 2 chờ tác giả; bảy lỗi trong v4 do chỉ thị vòng 2 (`s01-06` 12 khối; `s04-08` vòng lặp lồng sinh viên ngoài 220 410 ms, điều phối viên tính lại $2\,000\,100$ lần truyền, $5\,100$ lần định vị ✓; `s05-16` PHÂN-HOẠCH-LAI; …). Điều phối viên: chấp nhận hàng "bộ thực thi chọn thuật toán theo chi phí" ở `s01-11` (ghi chú dòng 205 có; quyết định cũ sai); giữ luận đề, điều kiện $M\ge\sqrt b$ ở ghi chú diễn giả bìa, đưa vào mục cho tác giả; cột "Chọn khi" / cây quyết định chờ tác giả. Giao lượt sửa cuối v5 |
| 2026-12-22 | Storyboard v5 (lượt sửa cuối) và nhận | general-purpose (người viết storyboard, tiếp tục); điều phối viên | opus | high | `storyboard.md` v5 (1 979 dòng, 86 mục trang) | bảy lỗi v4 và các lỗi nội dung đã sửa; `s06-03` ba ô khớp câu hỏi của `s01-05`, dải thang sắp 41 000 / 25 752 / 1 848 / 1 288 ms với nhãn 17 / 3 / 5 lần (điều phối viên kiểm: $M=3$, $2p+1=17$; $M=25$, $p=1$: 3; $b_b=5$, $p=2$: 5; qua chỉ mục $10\,000\cdot4{,}1=41\,000$ ms ✓); `s02-01`/`s02-02` đổi chỗ; trung vị ước 28, tám trang chạm 40, `s06-02` 59/60; 26 trang có hình. §14: bảng chờ tác giả (luận đề R0-2, cột "Chọn khi" N6-7, VD 13.16 X9, nguồn Bài tập 13.3/13.5 G-4) và điểm còn thiếu theo mạch. Chưa làm: "2 050 < 4 810" ở `s05-09` (trang 40/40; mốc 4 810 ở `s05-14`). Điều phối viên nhận storyboard v5 làm đầu vào dựng deck |
