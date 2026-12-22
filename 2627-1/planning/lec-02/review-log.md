# Nhật ký Bài 02

## Đặt lại bài giảng — 2026-09-16

Theo yêu cầu người dùng: xóa toàn bộ nội dung Lecture 02, chỉ giữ một slide trống. Gỡ ghi chú cũ, hình riêng của bài và script sinh hình; gỡ liên kết ghi chú khỏi index. Dàn ý và storyboard cũ được thay bằng trạng thái chờ xây dựng lại. Nội dung trước đó có trong lịch sử Git. Giữ tài liệu nguồn và thư viện dùng chung.

Chỉ commit; không push theo chỉ dẫn mới nhất.

## Soạn lại slide 1

Theo nội dung người dùng chỉ định, thay trang trống bằng slide tiêu đề “Mô hình tính toán Map-Reduce”, kèm tên môn và học kỳ. Đặt trong section “Giới thiệu bài học”. Không khôi phục nội dung cũ.

## Thêm slide 2

Thêm slide “Nội dung” trong section giới thiệu, chưa tự điền đề mục. Bật nút điều hướng để chuyển giữa hai slide. Chưa commit/push.

Bổ sung tạm một dòng “Giới thiệu” trên slide Nội dung theo yêu cầu. Khi có section mới, cập nhật danh sách tương ứng.


## Động lực và yêu cầu mô hình

Duyệt một slide động lực trong section Giới thiệu, sau Nội dung. Giữ ba bài toán của Google từ bài báo2004, hình máy phổ thông và phần dữ liệu. Theo câu hỏi tiếp theo của người dùng, câu chốt phải làm rõ tính chất chung: xử lý tương tự trên từng phần/bản ghi, rồi gộp kết quả cục bộ. Không đưa chữ ký Map/Reduce, khóa hoặc cơ chế chuyển dữ liệu lên mặt slide này. Notes giải thích ba ví dụ và nhu cầu phối hợp máy; đây là động lực mô hình lập trình, không tuyên bố mọi bài toán dữ liệu lớn đều phù hợp. Hình ba máy minh họa, không số đo Google. Không thêm section mới, mục lục vẫn chỉ Giới thiệu. Không phục hồi deck/ghi chú đã xóa; không commit/push.

Theo các chỉ dẫn tiếp theo của người dùng, tách phần dẫn dắt thành slide 3 về Google và slide 4 về bốn yêu cầu: dữ liệu trên nhiều máy; tính toán song song; tính toán gần dữ liệu; phân chia, lập lịch, chống lỗi và phục hồi trong suốt đối với lập trình viên. Người dùng chỉ đạo từng slide nên chưa lập lại cả bài hoặc tài liệu tự học.

### Rà soát phần dẫn dắt

Nguồn đã đối chiếu: MMDS Chương2 trang21–24; slide MMDS/Stanford về cụm máy và hạn chế truyền mạng; bài gốc [Dean–Ghemawat2004](https://research.google/pubs/mapreduce-simplified-data-processing-on-large-clusters/), mục1,2.3,3.1,3.3,3.4. Chọn bài gốc cho các công việc cụ thể của Google; không dùng ước lượng số máy hoặc thông số phần cứng cũ như hiện trạng. Hình SVG vẽ trực tiếp, ba máy chỉ là minh họa.

Planner, source reader, writer, storyboard reviewer, năm vai rà soát, editor riêng và flow recheck dùng OpenRouter; requested/observed `z-ai/glm-5.3-flash`, provider `OpenRouter`, hồ sơ ở `/tmp/lec02-intro/`. Writer ghi vào đường dẫn lồng trong thư mục tạm; điều phối viên lấy đúng tệp, bổ sung data-slide-id, bỏ lời khẳng định không được kiểm chứng về Google hiện nay và sửa câu đầu ra của ví dụ chỉ mục. Các yêu cầu tiếp theo của người dùng được tích hợp thành slide4, không mở section mới. Bác góp ý mở rộng mục lục vì người dùng yêu cầu chỉ “Giới thiệu”; bác nhầm tên mục3.1 (đúng là Execution Overview) và yêu cầu đồng nhất mọi dải trang nguồn. Biên tập tiếng Việt và kiểm tra mạch theo no-ai-slop/quill; không khởi tạo sách hoặc khôi phục nội dung cũ.

Kiểm định Chromium: đúng4slide,1section lớn, hình tải được, không tràn, không lỗiJavaScript/HTTP; bản in4trang. Đã xem hình trình chiếu của slide3/4; slide4 ghi đầy đủ phân chia, lập lịch, chống lỗi và phục hồi các tác vụ song song. Mục lục vẫn một dòng “Giới thiệu”. Không commit/push. Không đồng bộ Codex Slides Design Files; giữ giới hạn egress đã xác định trước đó.

## Sửa hình khối và bản sao

Theo yêu cầu người dùng, thay hình mỗi máy một phần bằng ba khối A/B/C, mỗi khối có hai bản sao trên hai máy khác nhau. Nhãn và màu lặp để nhận ra cùng dữ liệu; không dùng màu làm tín hiệu duy nhất. Hai bản sao chỉ minh họa, không mô tả số bản sao mặc định của Google. Cập nhật alt, notes, storyboard và phiên bản URL ảnh. Nguồn: Dean–Ghemawat2004 mục3.4; MMDS2.1.2. Chưa commit/push.

## Ví dụ cộng n số và toán tử tổng quát

Duyệt một slide mới: phép cộng n số → ví dụ 6 số chia 3 máy không trùng → tổng cục bộ → gộp tổng → hai tính chất cho phép đổi thứ tự/nhóm → thay mọi dấu cộng bằng toán tử giao hoán và kết hợp. Để hai công thức tính chất, miền đóng, trường hợp nhóm rỗng và số dấu phẩy động trong notes để giảm tải. Không thêm badge cảnh báo trên mặt như planner đề xuất. Mỗi số chỉ được tính một lần, phân biệt với bản sao lưu trữ ở slide3. Chưa thêm section, mục lục vẫn Giới thiệu; không commit/push.

Writer soạn riêng, điều phối viên lấy phần section từ khung HTML thừa, thay mũi tên ngang bằng ba mũi tên gộp, biên tập notes và làm rõ toán tử mới giữ kết quả của chính phép gộp đó, không nhất thiết bằng tổng số học. Bật KaTeX cục bộ để dựng công thức, không dùng ảnh công thức.

Theo yêu cầu người dùng, đổi tiêu đề slide `lec02-s01-05` thành “Ví dụ: Cộng dãy số”; đồng bộ storyboard, giữ nội dung minh họa. Chưa commit/push.

Người dùng chốt lại tiêu đề: “Ví dụ: Cộng dãy số (song song hoá và cục bộ hoá)”. Đã đồng bộ HTML và storyboard; giữ nguyên nội dung. Chưa commit/push.

## Thêm sơ đồ rack và quy mô các bài toán

Thêm đúng slide `lec02-s01-06` trong Giới thiệu. Planner, writer và reviewer độc lập qua OpenRouter đều xác nhận requested/observed `z-ai/glm-5.3-flash`; hồ sơ `/tmp/lec02-rack/`. Điều phối viên vẽ SVG và giữ script tái sinh; bỏ caption quy trình mà writer thêm, rút nội dung thành hai cột, biên tập thuật ngữ và bổ sung phân biệt HDFS với hệ thống lập lịch. Rà độc lập không phát hiện lỗi nội dung; giữ câu nối trong notes, không thêm chữ lên mặt theo góp ý tùy chọn. Nguồn Apache HDFS Architecture, các mục về đưa tính toán gần dữ liệu, nhân bản, đặt bản sao và phục hồi. Sơ đồ cố ý bỏ quản lý siêu dữ liệu, đã ghi rõ phạm vi. Ba bản sao trên hai rack cho phép từng rack còn đủ A/B khi rack kia lỗi; không cam kết mọi thành phần luôn hoạt động. Đã sửa đường nối bộ chuyển mạch xuyên viền rack sau khi xem ảnh.

Slide `lec02-s01-03` bổ sung quy mô có nguồn gốc cho từng ví dụ; chủ động dùng các năm khác nhau và ghi nhãn để không đánh đồng. Thay ví dụ nhật ký URL bằng đếm truy vấn chứa từ khóa theo thực nghiệm 450 GB của Sawzall. Không dùng 450 GB như số liệu mỗi ngày; không suy số liên kết từ số trang; không coi chỉ mục 8 tỷ trang là một tác vụ MapReduce. Nguồn và phạm vi từng số ở storyboard/notes. Không commit/push.

Kiểm định bản cuối: Chromium hiển thị 6 slide, 1 section lớn; hình tải đủ, không tràn theo kiểm tra phần tử, không lỗi JavaScript/HTTP/KaTeX; bản in 6 trang. Đã xem ảnh slide Google và HDFS, kiểm tra đường nối rack và nhãn bản sao. Mục lục vẫn một dòng Giới thiệu. Chưa commit/push.

## Mở section 2 và đặc tả ví dụ đếm từ

Theo chỉ dẫn mới, thêm đúng hai slide và thêm mục Mô hình tính toán Map-Reduce vào Nội dung. Người dùng làm rõ slide đầu phải nêu khả năng, không giải thích cách làm; bỏ kế hoạch sơ đồ Map/nhóm/Reduce trước khi triển khai writer. Slide thứ hai là đặc tả bài toán đếm từ, ví dụ xuyên suốt section, chưa giải thuật. Công thức số đếm từng văn bản nối với phép cộng đã giới thiệu. Giữ hai section theo tiến độ xây từng bước, không tạo phần còn thiếu của cả bài.

Planner và source reader riêng chạy qua OpenRouter. Lượt source đầu chỉ có mô tả; đã bổ sung trích xuất sách thực tế và chạy lại, xác minh ví dụ2.1–2.2. Writer tạo hai slide; điều phối viên chuyển ký hiệu sang KaTeX, viết lại notes thành lời giảng, bỏ nhãn quy trình và giữ giả thiết/ca rỗng. Nguồn MMDS2.2 trang25–27,2.2.5 và Dean–Ghemawat2004 về khả năng. Không thêm ví dụ số hoặc tự đặt dữ liệu. Chưa commit/push lần sửa này.

Năm vai rà độc lập xác nhận đặc tả đúng và mạch phù hợp. Editor riêng sửa câu đầu ra, thêm nguồn MMDS hiển thị và đổi câu dẫn để nối với nhu cầu ở Giới thiệu. Giữ h1 mở phần và tiêu đề tần suất theo yêu cầu; số lần xuất hiện đã được giải nghĩa, không thêm cảnh báo tỷ lệ lên mặt. Bổ sung bốn icon SVG nội dòng theo yêu cầu mới, nhãn/title riêng và bố cục thống nhất; không thêm sơ đồ cơ chế. Flow recheck xác nhận mục lục, hai section, khả năng và ví dụ; giữ câu nối chi tiết trong notes thay vì thêm chữ trên mặt. Tất cả báo cáo dùng requested/observed z-ai/glm-5.3-flash, provider OpenRouter, hồ sơ /tmp/lec02-model/.

Kiểm định bản cuối sau icon: 8 slide, 2 section, mục lục 2 mục; không tràn phần tử, không lỗi JavaScript/HTTP/KaTeX, in 8 trang. Đã xem ảnh hai slide mới, icon và công thức đọc được. git diff --check đạt. Chưa commit/push.

Theo yêu cầu bố cục mới, slide đếm từ dùng lưới 70/30: đặc tả bên trái, hình tập văn bản đi tới bảng số đếm bên phải. Hình dùng cùng ký hiệu, không thêm ví dụ hoặc thay mạch; rút câu đầu ra để vừa cột và giữ nghĩa tổng số lần. Đã xem ảnh ở 1280×720; kiểm tra 8 slide không tràn, không lỗi công thức/JavaScript/HTTP, in 8 trang. Chưa commit/push.

Sửa hình theo phản hồi: mỗi nhãn d₁, d₂, dₙ nằm trên một tờ riêng, dấu … ở giữa các tờ biểu thị phần còn lại; bỏ nhãn cả dãy trên một văn bản. Giữ bố cục 70/30 và đặc tả. Chưa commit/push.

## Hai hàm, điều phối tác vụ và chạy ví dụ đếm từ

Người dùng yêu cầu nối tiếp ba slide: mô tả Map/Reduce, phối hợp và phân phối tác vụ, chạy ví dụ cụ thể. Planner riêng xác nhận hai hàm theo MMDS; source excerpt đã được reader kiểm chứng ở lượt trước và được writer đọc lại. Ví dụ hai văn bản mới được chọn theo yêu cầu minh họa cụ thể, không xem là dữ liệu trích nguyên sách.

Writer soạn ba section riêng. Điều phối viên chuyển giả mã sang code data-trim, rút phần giải thích bộ gộp phụ khỏi mặt slide, làm rõ hệ thống nhóm theo từ và viết lại mô tả luồng dữ liệu trực tiếp giữa máy. Mỗi văn bản gọi Map; một tác vụ có thể gọi nhiều lần. Gán ba tác vụ Map và hai tác vụ Reduce lên ba máy là sơ đồ minh họa, không cấu hình bắt buộc.

Năm báo cáo độc lập xác nhận các số đếm và cơ chế đúng. Bác lỗi thẻ đóng thừa: reviewer được gửi phần đuôi HTML nên không thấy các thẻ mở ngoài; thẻ đóng section/div thuộc cấu trúc Reveal hợp lệ. Kiểm định toàn deck xác nhận hai section lớn và 11 slide. Giữ cách gọi Map-Reduce theo người dùng. Editor riêng làm rõ chia đầu vào và không suy số tác vụ từ số văn bản. Căn lại mũi tên theo các hàng tác vụ sau kiểm tra hình. Hồ sơ OpenRouter ở /tmp/lec02-wordmap/, requested/observed z-ai/glm-5.3-flash, provider OpenRouter. Chưa commit/push.

Điều phối viên phát hiện editor đổi nhầm h3 ở slide hàm thành Tác vụ Map; đã sửa thành Hàm Map/Hàm Reduce và loại nguồn lặp. Rà mạch bản đầy đủ xác nhận không lỗi thực chất, ba bước hàm → tác vụ → chạy ví dụ nhất quán. Kiểm tra Python cho dữ liệu ví dụ trả mèo:2, chó:2, chim:1, tổng5. Kiểm định Chromium bản cuối: 11 slide/2section, không tràn, không lỗi JavaScript/HTTP/KaTeX, bản in11trang. Đã xem cả ba slide mới và căn mũi tên vào đúng hàng tác vụ. Giả thiết số đếm vừa một từ máy và q_w là độ dài danh sách được bổ sung cho mô hình chi phí trong notes. Chưa commit/push.

Bổ sung quan hệ máy–tác vụ theo phản hồi: một máy chạy nhiều tác vụ; một tác vụ có nhiều lượt thực thi trên nhiều máy để dự phòng. Nguồn đã đối chiếu bài gốc Dean–Ghemawat 2004, mục 3.3/3.6: chạy lại khi lỗi và thực thi dự phòng cho tác vụ chậm. Notes phân biệt tác vụ logic/lượt thực thi, tính toán dư thừa/nhân bản lưu trữ; không cộng trùng kết quả của các lượt. Chưa commit/push.

## Hình thức hóa mô hình Map-Reduce

Người dùng yêu cầu chuyển từ ví dụ sang dạng toán học tổng quát, các pha thực thi và một mô tả thuật toán; bổ sung hình khi có ích. Duyệt năm slide tiếp trong section 2: Map, Reduce, nhóm/phân phối, các pha, giả mã. Hình hỗ trợ kiểu dữ liệu và luồng xử lý; giả mã cuối giữ làm trọng tâm. Không mở section mới hoặc thêm chuỗi nhiều công việc vào phạm vi lần sửa này.

Planner và source reader riêng qua OpenRouter. Chữ ký đầu ra Reduce dùng dãy cặp theo MMDS2.2.3, cho phép miền đầu ra khác miền trung gian; ghi khác biệt với ký hiệu hẹp của Dean–Ghemawat2004§2.2. Bác các nhận xét không đúng của source reader về phép max/bộ gộp, phép nhóm bỏ bản trùng và yêu cầu Reduce phải lũy đẳng để chống lỗi: nhóm giữ mọi đóng góp logic, các lượt thực thi trùng do hệ thống quản lý, không phải cộng thêm rồi buộc Reduce khử trùng. Giao hoán/kết hợp của phép cộng chỉ là trường hợp riêng; kết quả độc lập thứ tự danh sách cần giả thiết phù hợp với hàm Reduce cụ thể. Chi tiết này được kiểm tra lại từ nguồn gốc trước khi giao writer.

Writer tạo năm slide nhưng kèm khung HTML và một số diễn đạt chưa chính xác. Điều phối viên chỉ lấy các section, bổ sung id/class, rút lời dẫn, dựng lại sơ đồ HTML/KaTeX cho Map/Reduce và sơ đồ phân phối/các pha; công thức và giả mã không chuyển thành ảnh. Sửa nhầm tác vụ được gọi nhiều lần thành tác vụ gọi hàm nhiều lần; sửa kết luận sai rằng đầu vào hữu hạn tự bảo đảm kết thúc; nối cách viết Map(d_i) giản lược sang cặp mã/nội dung mà không coi cách giản lược là sai. Ví dụ phân phối dùng phần trích mèo/chó, đã ghi rõ trên mặt để không ngụ ý bỏ nhóm chim khỏi kết quả đầy đủ.

Năm reviewer độc lập xác nhận quy tắc giữ lặp, ca rỗng và vai trò nhóm/phân phối. Chấp nhận làm rõ thứ tự liệt kê I và giả thiết kết thúc/ổn định trên mặt slide. Bác đề nghị dùng tập hợp thay dãy, đổi V2* vì thiếu ngoặc, thêm định nghĩa X trước khi cần và gộp tính xác định với độc lập thứ tự hoặc tính lũy đẳng. X đã được định nghĩa trên slide các pha, L_k đã được giải nghĩa bằng lời trước hình thức hóa. Bác nghi ngờ MMDS không cho Reduce phát nhiều cặp: trích xuất nguồn mục2.2.3 ghi trực tiếp dãy không hoặc nhiều cặp. Editor riêng tiếp nhận những chỉnh sửa đã duyệt. Lượt render đầu phát hiện CSS span của thẻ pha tác động cả span KaTeX, đã giới hạn selector vào con trực tiếp; kiểm định lại sau biên tập.

Bản cuối đã thêm giả thiết hiển thị, giải thích khóa mã văn bản, và làm rõ thứ tự tùy chọn của I. Rà mạch lại từ ví dụ đến tổng quát không phát hiện lỗi lớn; bổ sung notes về việc vòng Map hoàn tất về logic trước Reduce, đồng thời cho phép truyền dữ liệu chồng lấp trong cài đặt. Kiểm định Chromium: 16 slide/2section, không tràn phần tử, không lỗi JavaScript/HTTP/KaTeX, bản in16trang. Đã xem ảnh năm slide mới, công thức trong sơ đồ pha đọc đúng sau sửa CSS. Mục lục giữ2mục, mô tả Bài2 ở trang học phần cập nhật phạm vi hiện có. Hồ sơ /tmp/lec02-formal/: planner, reader, writer,5reviewers,editor,flowrecheck đều requested/observed z-ai/glm-5.3-flash, provider OpenRouter. Chưa commit/push.

## Bổ sung hàm phân phối và Combine

- Đã thêm “(hàm phân phối)” cạnh định nghĩa $p$ theo yêu cầu.
- Thêm `lec02-s02-11` sau mô hình cơ bản, giữ nguyên dữ kiện đếm từ; Combine giảm 5 xuống 4 cặp trung gian. Nguồn MMDS 2.2.4 trang 27–28 và Dean–Ghemawat 4.3.
- Reader kế hoạch, reader nguồn, writer chạy OpenRouter; requested/observed `z-ai/glm-5.3-flash`, provider OpenRouter. Hồ sơ tạm `/tmp/lec02-combine/`. Điều phối chấp nhận kế hoạch một slide; sửa bản writer để giữ giao diện hiện tại, tăng độ rộng hình, tránh chật nhãn.
- Bác cách diễn đạt của reader rằng trung bình “không giao hoán”: vấn đề là không kết hợp. Bác phát biểu Combine chỉ hợp lệ khi Reduce tổng quát kết hợp/giao hoán; đây là điều kiện đủ của cách gộp đang minh họa. Notes làm rõ tương thích, giữ khóa/kiểu, gộp nhiều tầng, chi phí gộp và giới hạn giảm dữ liệu.
- Dùng no-ai-slop để biên tập và quill để giữ mạch: mô hình cơ bản → tối ưu Combine; không tạo dự án sách. SVG nội dòng có mô tả thay thế, số cặp và kết quả tự kiểm đúng.
- Chromium: 17 slide, không tràn khung, không lỗi JavaScript/HTTP/KaTeX; bản in 17 trang. Đã xem ảnh slide Combine. `git diff --check` đạt. Không commit/push.
- Reviewer độc lập OpenRouter (`z-ai/glm-5.3-flash`, requested/observed trùng nhau) kết luận đạt: ví dụ, điều kiện đủ, ghi chú trung bình và vị trí trong mạch không có lỗi cần sửa.

## Khép section mô hình bằng câu hỏi kiểm tra

- Theo yêu cầu, thêm `lec02-s02-12` “Câu hỏi kiểm tra”, có dữ kiện và ba câu về Combine, Reduce, khóa/tác vụ/máy; đáp án trong notes. Dùng lại ví dụ đã có, không thêm bài tập recitation.
- Ghi kế hoạch hai section chính riêng Hệ thống và Chi phí và lợi ích của song song hóa. Chưa soạn hai section này; mục lục vẫn phản ánh hai section hiện có.
- Writer và reviewer OpenRouter requested/observed `z-ai/glm-5.3-flash`, provider OpenRouter; hồ sơ `/tmp/lec02-check/`. Reviewer kết luận đạt. Điều phối làm rõ Combine cũng cộng, sửa “nhiều tác vụ cùng lúc” thành “lần lượt hoặc đồng thời tùy tài nguyên và lịch”.
- Kiểm tra Chromium: 18 slide, không tràn khung, không lỗi JavaScript/HTTP/KaTeX, bản in 18 trang; đã xem ảnh slide mới. `git diff --check` đạt. Không commit/push.

- Theo yêu cầu cuối, bỏ cụm “Map phát (từ, 1)” khỏi dữ kiện hiển thị của slide Câu hỏi kiểm tra; giữ đáp án trong notes. Người dùng đã yêu cầu commit và push các thay đổi Lecture 02.

## Kế hoạch section ví dụ

- Thêm section chính theo yêu cầu: ba bài toán, mỗi bài năm slide riêng đúng thứ tự chỉ định; mở phần và kiểm tra cuối, tổng 17 slide mới. Ngoại lệ thứ tự chu trình học tập được chấp nhận theo người dùng.
- Hai reader OpenRouter requested/observed z-ai/glm-5.3-flash, provider OpenRouter; hồ sơ /tmp/lec02-examples/. Điều phối duyệt thiết kế trong design.md trước writer.
- Không áp dụng phương án reader gộp chạy tay/chứng minh hoặc thêm slide ngoài khuôn; sửa nhầm khóa của trung bình thành khóa chung g, bác trả 0 cho trung bình dãy rỗng và nhận định một từ chỉ nằm trong một Map. Bác ví dụ kiểm tra ma trận sai kích thước của reader. Bản writer phải theo đặc tả đã kiểm tra.
- Ví dụ ma trận dùng 2×2 đầy đủ tọa độ kể cả 0 để giữ đầu ra hàng toàn 0. Đây là quy ước minh họa rõ ràng, không khẳng định các ma trận dữ liệu lớn phải lưu dày. Sách cho phép biết tọa độ qua vị trí hoặc bản ghi.
- Yêu cầu mới về icon/hình được đưa vào đặc tả trước khi soạn; không dùng ảnh raster hoặc nguồn mạng.

### Rà soát và hoàn thiện section 3

- Năm reviewer độc lập đã rà góc nhìn sinh viên, giải thuật, toán, giảng dạy và mạch. Tất cả requested/observed z-ai/glm-5.3-flash, provider OpenRouter. Giữ kết luận có bằng chứng: sửa các câu đảo 5/6 trong ví dụ trung bình và ghi chú kiểm tra; sửa ví dụ hai nhóm bằng nhau bị viết thành bất đẳng thức; thay chỉ số Unicode sai trong sơ đồ.
- Điều phối rà thêm đầu vào Reduce sau Combine: danh sách hàng 1 là [13], hàng 2 là [15], không phải các danh sách trước Combine. Làm rõ từ có thể xuất hiện ở nhiều tác vụ; bỏ Combine trong vết chạy công việc đếm cuối để không ngầm giả định tất cả bản ghi nằm trong một tác vụ Map.
- Tác tử chỉnh sửa đầu dừng với lỗi nguyên văn “model exceeded the tool-call limit (10)”. Đã chạy lại cùng vai OpenRouter với giới hạn phù hợp; không đổi nhà cung cấp. Điều phối bác chỉnh sửa nhầm số 5/6 của bài trung bình sang đáp án đếm từ ở lượt sửa lại, khôi phục đúng 2+2=4 đếm trùng chó, kết quả3. Không dựa vào kết luận “đạt” khi báo cáo bỏ sót phép tính sai.
- Biên tập theo no-ai-slop: bỏ câu siêu dữ liệu “Câu nối”, “các giả thiết được nêu gọn”; Việt hóa chunk/mean/scalar/Job. Rà theo quill: giữ cùng dữ kiện, ký hiệu, đầu ra và giả thiết trong mỗi chuỗi năm slide; không tạo quill.json.
- SVG nội dòng có role/nhãn thay thế, icon trên các slide đặc điểm, ba sơ đồ luồng có mũi tên. Bảng và công thức giữ ở HTML/KaTeX; không thêm ảnh vào chứng minh khi không giúp suy luận. Không áp dụng đề xuất thêm hình lặp lại bảng chạy tay trung bình.
- Mục lục và mô tả bài trong index đã cập nhật. Tổng hiện tại 35 slide, ba section chính; số section ngoài 5–7 là ngoại lệ vì người dùng đang xây bài từng phần. Hệ thống và Chi phí còn ở mức kế hoạch.
- Kiểm định 1280×720: 35 slide không tràn, không lỗi JavaScript/HTTP/KaTeX; bản in35trang. Mã slide duy nhất, section lồng đúng, SVG có mô tả thay thế; đã xem trực tiếp hình/bảng mới. Ví dụ tự tính lại cho kết quả (13,15),3,5.
- Rà cuối toán và mạch trên bản đã sửa đều kết luận đạt (final-math.json, final-flow.json). Kiểm tra bàn phím ở chế độ trình chiếu đạt. Màn hình hẹp 390×844 dùng chế độ cuộn tự động của Reveal, không lỗi công thức; phép thử ban đầu giả định mũi tên xuống chuyển ngay một slide đã được sửa để phù hợp chế độ cuộn. Đã xem ảnh hẹp.
- git diff --check đạt. Section mới chưa commit/push; commit/push trước thuộc lần hoàn tất section mô hình.

## Mở rộng ma trận chữ nhật theo yêu cầu
- Đổi A thành p×q, v có q phần tử, y có p phần tử; i chạy1..p, j chạy1..q, đủ pq bản ghi. Nguồn bổ sung: MMDS bài 2.3.2 trang40.
- Ví dụ đổi thành A=[[2,1],[0,3],[1,2]], v=[4,5], y=[13,15,14]. Bảng giữ đủ sáu tích và cặp trung gian; mỗi hàng một tác vụ Map. Sau Combine, Reduce nhận [13],[15],[14].
- Chứng minh xét p hàng, mỗi hàng q tích; thuật toán Map/Combine/Reduce giữ nguyên. Outline và storyboard đã đồng bộ. Các kết quả ví dụ 2×2 trong nhật ký trước đây là lịch sử đã được thay thế.
- Theo yêu cầu tiếp theo, thêm lưu trữ A theo khối có bản sao trên nhiều máy vào slide bài toán và hình slide đặc điểm. Nhãn khối giữ nhất quán giữa các máy; phân biệt bản sao lưu trữ với tác vụ chạy lại, không nhân đôi đóng góp toán học.
- Đổi giao diện ví dụ ma trận thành Map(B), mỗi lần gọi duyệt toàn bộ một khối; thay “phát” bằng yield trong đặc tả. Vết chạy đặt B1/B2/B3 là đầu vào; chứng minh dựa vào phân hoạch các bản ghi vào khối logic, không đếm bản sao.

## Bổ sung ba slide ứng dụng
- Theo yêu cầu, thêm một slide ứng dụng sau chứng minh từng bài, không thay thế năm slide cốt lõi. Tổng section3 thành20slide, toàn deck38slide.
- Đã kiểm chứng biểu diễn truy vấn/tài liệu bằng véc tơ và cosine từ IR6.3.1–6.3.2 trên trang Stanford chính thức. Chỉ chấm điểm theo lô, không khẳng định hệ tìm kiếm thực tế triển khai mỗi truy vấn bằng MapReduce.
- Writer OpenRouter requested/observed z-ai/glm-5.3-flash, provider OpenRouter, hồ sơ /tmp/lec02-applications/. Điều phối sửa thiếu data-slide-id, class và notes; đổi công thức sang KaTeX; bỏ khẳng định sai “chọn trang điểm cao chỉ bằng phép nhân”; giữ điều kiện chuẩn hóa trên mặt slide.
- Ứng dụng đếm từ chỉ cho số cột khi dùng toàn bộ từ vựng, không tự gán chỉ số. Ứng dụng trung bình giữ trang rỗng trong mẫu số; trạng thái(5,2) không phải đầu ra Reduce (đầu ra là2,5).
- Rà ma trận chữ nhật và hình khối nhân bản đã đạt qua rectangle-review; bổ sung nguồn lưu trữ MMDS2.1.2 trên slide bài toán.
- Reviewer cuối xác nhận đặc tả Map(B), ma trận chữ nhật và ba ứng dụng đạt; đã đưa điều kiện véc tơ khác0 lên mặt slide cosine. Kiểm tra Chromium38slide: không tràn, không lỗi JS/HTTP/KaTeX, bản in38trang; đã xem hình Map(B) và cả ba slide ứng dụng. git diff --check đạt. Chưa commit/push.

- Theo yêu cầu, đổi tiêu đề slide thành “Nhân ma trận–véc tơ: Ví dụ”; dùng A4×4, mỗi khối2×2. Giữ đủ16cặp Map trong bảng,8cặp Combine; Reduce nhận [5,4],[2,6],[2,7],[3,8], kết quả(9,8,9,11). Đồng bộ notes ứng dụng cosine và storyboard; đặc tả p×q không đổi.
- Theo yêu cầu mới, chuyển cả ba slide ứng dụng ngay sau phát biểu bài toán, trước đặc điểm/ý tưởng. Giữ mã slide, sửa các câu dẫn “ví dụ trước” để khớp thứ tự mới; cập nhật outline/storyboard.
- Vết chạy bốn khối đã được tự tính lại và reviewer OpenRouter xác nhận đạt; ảnh trình chiếu đã xem, không tràn/lỗi công thức. Kiểm tra thứ tự mới: cả ba ứng dụng nằm ngay sau bài toán; 38 mã slide duy nhất.
- Rà mạch độc lập trên bản đủ20slide xác nhận thứ tự mới và các tham chiếu trước/sau đều đạt. Gói rà lần đầu bị cắt do chọn sai điểm kết thúc HTML; đã sửa gói và chạy lại, không dùng kết luận trên gói thiếu. Chưa commit/push.


## Section 4 — Chi phí và lợi ích của song song hóa (2026-09-16)

- Phạm vi theo yêu cầu: thêm section sau Các ví dụ, cập nhật Nội dung, index và ba tệp quy trình. Hệ thống vẫn ở mức kế hoạch; không phục hồi deck cũ hoặc tự tạo ghi chú/recitation.
- Hai reader OpenRouter lập kế hoạch và ánh xạ nguồn độc lập; requested_model/observed_model đều `z-ai/glm-5.3-flash`, provider `OpenRouter`. Hồ sơ `/tmp/lec02-cost/plan.json`, `source.json` và `design.md`.
- Điều phối duyệt 11 slide: ba đại lượng → tổng công việc → lịch chạy → cộng 16 số → chi phí đầu vào tác vụ → độ trễ/băng thông → đường nối rack dùng chung → Combine → tổng runtime → tăng tốc → kiểm tra. Tách quy ước MMDS và tăng tốc để mỗi slide giữ một việc chính.
- Đối chiếu sách MMDS 2.5.1–2.5.2 và slide MMDS 38–40/Stanford 67–70: sách đếm đầu vào, slide đếm tổng I/O. Giữ C=I+H theo sách; phân biệt C với V qua mạng. Bác nhận xét planner “Combine không đổi C”: khi H giảm, C cũng giảm. Bác nhận xét source “MMDS không bàn nghẽn rack”: mục 2.1.1 bàn đường nối rack dùng chung; ví dụ số là áp dụng mô hình, không trích số đo nguồn.
- Đọc bổ sung nguồn Cornell CS5220 chính thức cho mô hình một thông điệp độ trễ cộng lượng dữ liệu chia băng thông và định nghĩa tăng tốc. Đổi ký hiệu độ trễ thành lambda để tránh L của Reduce; dùng P cho số máy để tránh p số hàng ma trận. Không dùng cấu hình băng thông lịch sử trong sách làm thông số hiện tại.
- Dữ kiện nhỏ do người soạn chọn để minh họa phép tính theo mạch đã trao đổi; không gán là benchmark hoặc bài tập nguyên văn. Giữ giả thiết quyết định trên mặt slide và diễn giải phạm vi trong notes. Số section hiện tại ngoài 5–7 được giữ theo ngoại lệ xây bài từng phần do người dùng chỉ đạo.

### Rà và chỉnh sửa section 4

- Writer, năm reviewer độc lập (sinh viên, giải thuật, toán, giảng dạy, mạch), reviewer storyboard và editor riêng đều dùng OpenRouter; các lượt hoàn tất có requested_model/observed_model `z-ai/glm-5.3-flash`, provider `OpenRouter`. Hồ sơ `/tmp/lec02-cost/`. Không đọc hoặc đưa bí mật vào các gói nội dung.
- Lượt sinh bản nháp có phản hồi chưa hoàn chỉnh `finish_reason: "error"`; cầu nối tự thử lại trong cùng phiên và hoàn tất. Reviewer storyboard đầu dừng với lỗi nguyên văn `model exceeded the tool-call limit (30)`; đã chạy lại cùng vai/nhà cung cấp với nội dung đóng gói. Không dùng báo cáo thiếu làm bằng chứng đạt.
- Các báo cáo đầu phát hiện thang hình thời gian sai, sơ đồ chi phí thiếu Reduce, ký hiệu n/H chưa rõ, nhãn thừa, notes chứa thời lượng, dữ kiện câu hỏi dày và tổng thời lượng chưa khớp. Điều phối bổ sung lỗi công thức tràn ngang khi xem ảnh, giả thiết còn chỉ nằm trong notes và một số lời diễn giải không chính xác.
- Đã dựng lại sáu SVG có mã tái tạo: lịch tác vụ, cộng song song, đầu vào tác vụ, rack dùng chung, lịch toàn công việc và tăng tốc. Tỷ lệ lần lượt kiểm bằng tọa độ: lịch pha 150 px/giây, cộng 60 px/đơn vị tau, lịch công việc 100 px/giây, so sánh 38 px/giây. Phân biệt rõ bốn máy cộng cục bộ và chỉ một máy gộp; bỏ câu “9 tau nhàn rỗi” sau khi công việc đã hoàn thành.
- Điều phối không chấp nhận kết luận chung “đúng tỷ lệ/đủ giả thiết” của tác tử khi mã và ảnh còn trái kết luận. Sau editor, đã đưa giả thiết lên mặt slide, sửa notes về khởi tạo bằng 0, xóa diễn giải sai về cận tăng tốc, tách công thức dài và định nghĩa ký hiệu trước khi dùng. Nguồn Cornell Performance basics đã được mở và kiểm chứng; không áp dụng đề xuất đổi sang nguồn Intro to Message Passing cho định nghĩa tăng tốc.
- Câu hỏi cuối dùng bảng dữ kiện và ba nhiệm vụ. Nêu rõ bỏ độ trễ và chi phí nhóm trong bài tính, đọc/ghi đã nằm trong Map/Reduce; đáp án 11 giây/2 lần, sau Combine 10 giây/2,2 lần. Phân biệt giảm lượng truyền 20% với giảm thời gian; C cũng giảm khi H giảm.
- Storyboard tính đúng tổng 27,5 phút. Mục lục có bốn phần, index mô tả nội dung hiện tại. Giữ nguyên nội dung 37 slide cũ ngoài mục lục; chỉ thêm 11 slide và CSS giới hạn trong các lớp mới. Ngoại lệ bốn section do xây bài từng phần vẫn áp dụng.
- Biên tập theo no-ai-slop: bỏ câu hỏi tu từ và nhãn quy trình, Việt hóa lời giải thích, cắt chú thích lặp; giữ đủ dữ kiện và giả thiết. Rà theo quill: W/T trước C/V, một đường truyền trước đường dùng chung, Combine trước tổng runtime, runtime trước tăng tốc; giữ P số máy và lambda độ trễ để tránh trùng ký hiệu ở các phần trước. Không tạo quill.json.
- Kiểm tra số học độc lập bằng Python: mọi phân hoạch đều với 1≤P≤n≤64; W=n−1 và T=(n/P+P−2)tau, kể cả P=1 và P=n. Kiểm lại lịch tải, lượng truyền, Combine và đáp án bài kiểm tra. Reviewer toán cuối xác nhận công thức và cả sáu hình đúng; reviewer sinh viên cuối xác nhận ký hiệu, giả thiết và bài tính áp dụng được.
- Kiểm định Chromium cục bộ: 49 slide, bốn section ngoài, mã duy nhất, notes đủ ở 11 slide mới, đường dẫn tài sản hợp lệ, không lỗi JavaScript/HTTP/KaTeX. Đã mở và xem ảnh của cả 11 slide mới; kiểm biên cả phần tử KaTeX, nhãn SVG và hình. Sáu SVG không có nhãn ra ngoài viewBox. Bản in có 49 trang.
- Bàn phím chuyển đúng từ cuối phần Ví dụ sang phần Chi phí, rồi xuống slide tiếp. Màn hình 390×844 dùng chế độ cuộn mặc định của Reveal, không tràn ngang hoặc hỏng hình/công thức; bố cục 16:9 được thu nhỏ nên đọc trên điện thoại cần phóng to. Index hiển thị đúng trên màn hình hẹp.
- Giới hạn công cụ: không đồng bộ/rà trong Codex Slides; tiếp tục dùng bản RevealJS và Chromium cục bộ theo giới hạn egress đã ghi trước. Không tuyên bố đã kiểm định trong Codex Slides.

- Rà cuối mạch (`final-flow.json`) trên 11 slide, hai slide lân cận và storyboard xác nhận đạt; tổng thời lượng 27,5 phút và kết nối vào–ra nhất quán. Rà cuối toán và sinh viên cũng đạt. Đã kiểm lại sau bổ sung số phần và làm rõ tổng số cặp trong bảng Combine: 49 slide/49 trang in, không tràn hay lỗi công thức/tài nguyên.

## Làm rõ ý nghĩa các phép đo từ chi phí đầu vào tác vụ

- Phạm vi theo góp ý giảng viên: `lec02-s04-05`–`lec02-s04-11`. Giữ 49 slide, bốn phần và toàn bộ ví dụ; các slide trước không đổi. Tiếp tục ngoại lệ xây bài từng phần đã ghi, không bổ sung ghi chú tự học hay recitation ở lượt này.
- Trang 05 giải thích I là tổng kích thước dữ liệu gốc các Map đọc, H là tổng kích thước trung gian các Reduce nhận, C là tổng đầu vào tác vụ. Nêu lý do đo: so sánh lượng đầu vào giữa các cách tổ chức cùng bài toán. Đổi nhãn mặt slide thành “Quy ước”; bỏ V khỏi trang này. Giữ nguồn MMDS 2.5.1 trong trích dẫn và ghi chú.
- Các trang 06–11 dẫn tiếp từ lượng qua một đường truyền sang thời gian truyền, băng thông dùng chung, đánh đổi của Combine, thời gian toàn công việc, mức tăng tốc và vận dụng. Định nghĩa ký hiệu, đơn vị, phạm vi đo trước khi dùng; viết lại câu chốt và ghi chú diễn giả thành lời giải thích đủ ý. Không thêm mô hình mới hay dữ kiện thực nghiệm.
- Nguồn giữ nguyên từ lượt trước: MMDS chương 2, slide MMDS/Stanford đã đối chiếu; Cornell CS5220 cho mô hình độ trễ–băng thông và mức tăng tốc. Phân biệt quy ước sách C = I + H với quy ước đọc/ghi của slide nguồn trong ghi chú. Các SVG giữ nguyên vì quan hệ và số liệu không đổi.
- Quy trình OpenRouter: reader lập kế hoạch; writer soạn bản tạm; điều phối viên sửa diễn đạt và giả thiết trước rà soát; sáu reviewer riêng gồm storyboard và năm góc nhìn; writer biên tập riêng. Metadata kết quả xác nhận requested_model và observed_model đều `z-ai/glm-5.3-flash`, provider `OpenRouter`. Bằng chứng chạy nằm tại `/tmp/lec02-cost-clarity/` (không đưa vào Git).
- Quyết định review: toán, giải thuật, giảng dạy, mạch và storyboard đạt. Reviewer sinh viên hiểu nhầm ký hiệu “11→10 giây” là yêu cầu đổi dữ kiện ban đầu: bác đề xuất đó, vì bài tập yêu cầu so sánh 11 giây trước Combine với 10 giây sau Combine. Chấp nhận làm rõ 80 xuống 64 byte và “50 MB mỗi giây”. Sửa lỗi bản nháp suy diễn Combine dẫn đến không chạy lại; đây là hai giả thiết riêng. Không chấp nhận câu dẫn dưới dạng câu hỏi tu từ từ bản kế hoạch.
- Biên tập theo no-ai-slop và kiểm tra tính liên tục theo quill: giữ thuật ngữ và ví dụ, bỏ câu cụt, bỏ nhãn quy trình “Mục đích” trên mặt slide, không tạo dự án sách. Storyboard ghi lại chức năng và kết nối của từng trang.
- Kiểm định cục bộ: Chromium 1280×720 rà 49 slide, không tràn nội dung, không lỗi JavaScript/HTTP/KaTeX; bản in 49 trang. Đọc ảnh chụp bảy slide sửa để kiểm tra khả năng đọc. Kiểm tra 49 mã duy nhất, giữ nguyên các trang trước phạm vi sửa; các phép tính 140 MB, 2,02 giây, ít nhất 4 giây, giảm 20% lượng truyền, 10 giây, tăng tốc 2,4 lần và bài tập 11→10 giây đều đúng. Không tuyên bố kiểm định trên Codex Slides; tiếp tục dùng RevealJS cục bộ theo ngoại lệ đã ghi.
- Rà lại cuối sau biên tập: vai kết nối và góc nhìn sinh viên xác nhận PASS, có xét hai trang liền trước (03–04); xác nhận rõ bài kiểm tra 11 giây trước / 10 giây sau Combine. Chạy lại Chromium trên bản cuối đạt 49 trang, không lỗi hoặc tràn. `git diff --check` sạch.

## Nhãn Map/Reduce trong ví dụ cộng và xuất xứ thời gian pha

- Theo yêu cầu giảng viên, trang `lec02-s04-04` dùng $T_{\mathrm{Map}}=3\tau$, $T_{\mathrm{Reduce}}=3\tau$, tổng $T_4=6\tau$. Map cộng bốn số tại từng máy; một Reduce gộp tuần tự bốn tổng. Giữ khởi tạo bằng phần tử đầu và bỏ I/O, truyền, điều phối. Không đổi sang cây cộng. Công thức tổng quát giữ trong notes; mặt slide tập trung vào ví dụ cụ thể.
- Đổi nhãn trong script `render-cost-figures.py` và tái sinh `cost-04.svg`; không thay hình học, thang thời gian hay số liệu. Các SVG khác được sinh lại giống hệt.
- Trả lời câu hỏi tiếp theo về trang `lec02-s04-09`: 1/4/3/2 giây là dữ kiện minh họa giả định, không lấy từ ví dụ 16 số và không phải benchmark. Ghi rõ ngay trên mặt slide là thời gian pha cho trước; giữ nguồn mô hình và giải thích chi tiết trong notes.
- OpenRouter reader lập kế hoạch; writer soạn hai trang; sáu reviewer riêng (storyboard, sinh viên, giải thuật, toán, giảng dạy, mạch) đều PASS. Metadata requested/observed `z-ai/glm-5.3-flash`, provider `OpenRouter`; hồ sơ tạm `/tmp/lec02-sum-labels/`. Điều phối viên bác câu không rõ của planner về 15τ: đây là thời gian một máy cộng toàn bộ 16 số, không phải mỗi máy trong lịch song song.
- Chromium: 49 slide không tràn, không lỗi JavaScript/HTTP/KaTeX; bản in 49 trang. Đọc ảnh trang 04 và 09: công thức, nhãn và trục không chồng lấn. Xác minh HTML chỉ thay hai trang, giữ 49 mã và bốn phần theo ngoại lệ xây bài từng phần. `git diff --check` sạch. Rà thuật ngữ và lời giảng theo no-ai-slop/quill; không thêm nguồn, ví dụ hoặc phạm vi mới.


## Phần 5 — Hệ thống thực thi Map-Reduce, đọc thêm (2026-09-16)

- Phạm vi được duyệt: thêm phần hệ thống, bổ sung HDFS giúp Map-Reduce, toàn bộ phần gắn nhãn **Đọc thêm** theo yêu cầu giảng viên. Có 14 slide, 9 SVG và script tái sinh; mục lục và index đồng bộ. Thời lượng tự đọc 25 phút, không tính vào 120 phút chính. Phần thực hành tiếp theo phải tự đủ.
- Mạch: chia đầu vào → HDFS hỗ trợ → chọn nơi chạy → phân phối → shuffle → nhóm/đọc lần lượt → theo dõi → vị trí lưu dữ liệu → Map lỗi → Reduce lỗi → nhiều lần thực thi → giới hạn → kiểm tra. Dùng cùng hai văn bản và hai Reduce để tránh thay dữ kiện khi giải thích.
- Nguồn: MMDS 2.1.2, 2.2.5–2.2.6 (trang 28–30 cho thực thi), slide MMDS 23–27 đối chiếu Stanford CS246 44–47. Hai bộ tương đương ở cụm thực thi, ưu tiên MMDS. Không dùng cách diễn đạt dễ hiểu nhầm dữ liệu trung gian trên HDFS ở Stanford. Ghi công http://www.mmds.org.
- Nguồn bổ sung đã kiểm tra: Dean–Ghemawat, MapReduce OSDI 2004, mục 3.1 (thực thi/ghép ngoài), 3.3 (phục hồi/ngữ nghĩa đầu ra), 3.4 (cục bộ), 3.6 (tác vụ dự phòng); Apache Hadoop 3.4.2 MapReduceTutorial, Job Input và Shuffle and Sort; HdfsDesign. Không đồng nhất InputSplit với khối, Master với NameNode, hay nhiều lần thực thi với cộng nhiều bản kết quả.
- Quy trình OpenRouter: reader lập kế hoạch; reader phân tích nguồn; writer soạn; reviewer storyboard và năm reviewer độc lập (sinh viên, giải thuật, toán học, giảng dạy, mạch viết); writer chỉnh sửa riêng; reviewer mạch viết rà lại phần 5 cùng hai trang cuối phần 4. Mọi kết quả runtime: requested_model = observed_model = `z-ai/glm-5.3-flash`, provider = `OpenRouter`. Các lượt reviewer kết luận PASS, không còn lỗi chặn/nghiêm trọng.
- Điều phối viên đã sửa lỗi bản nháp: class notes, đường dẫn SVG, kiểu bố cục, vị trí bản sao A/D, Reduce phải tính lại sau lỗi, nguồn paper 3.3 cho phục hồi/công bố đầu ra. Editor đồng bộ nguồn 05/08/12 và câu “lấy lại các phần trung gian” ở 10. Bác ghi chú đếm 13 của reviewer storyboard: DOM và bảng thực tế đều có 14 trang (gồm 02a). Không giữ số đếm sai.
- Rà sáu nhóm slide_authoring_standard: mức năm 2; mỗi slide một mục đích; tách cơ chế và ví dụ lỗi; điều kiện phục hồi rõ; nối chi phí với thực thi nhưng không bịa số đo; hình đủ lớn, caption nêu quan hệ. Biên tập no-ai-slop và rà liên tục theo quill, không tạo dự án sách. Không thêm recitation trong phần đọc thêm này.
- Kiểm định: toàn bộ 63 slide / 5 phần, 63 trang in; không tràn khung 1280×720 theo kiểm tra DOM, không lỗi KaTeX/JavaScript/HTTP; xem ảnh render phần 5, chỉnh nhãn shuffle và nhãn đầu vào trung gian ở hình Reduce. Bàn phím qua ranh giới phần 4–5 và trang dọc đạt. Màn hình 390×844: không tràn ngang, ảnh không hỏng; index hẹp đã kiểm tra. Kiểm đường dẫn, ID và SVG hợp lệ; không fragment hay raster mới.
- Giới hạn công cụ: đã xác nhận shell dự án Codex Slides còn tồn tại nhưng chưa đồng bộ bản RevealJS, không có Browser phù hợp để kiểm định. Chỉ tuyên bố đã rà trực quan RevealJS cục bộ, không tuyên bố đã rà bản này trong Codex Slides.
- Trạng thái: hoàn tất riêng phần 5. Phần 6 thực hành Docker Compose và phần 7 tổng kết/bài tập còn đang triển khai; chưa bàn giao toàn bài 120+60 phút.


## Phần 6 — Hadoop Streaming bằng Docker Compose (2026-09-17)

- Theo yêu cầu giảng viên, thay phương án cài Hadoop/Java trực tiếp bằng image Docker Hub `apache/hadoop:3.4.2-lean`, digest `sha256:27eb85ba5765b79fd0cde5a245579a3c5ab93799016a44dd0c447a13e64cb790`. Sáu service: NameNode, ResourceManager, hai DataNode, hai NodeManager, cùng mạng bridge. Không cần Dockerfile. Chỉ công bố cổng web trên 127.0.0.1.
- Sản phẩm: 12 slide, ba SVG/script tái sinh, bộ Compose/Python/hai văn bản/hướng dẫn trong `examples/lec-02/hadoop-compose/`, ZIP và script đóng gói; index có liên kết tải. Mạch và mục đích từng trang ở storyboard, tổng 25 phút trình diễn; cài Docker/tải image trước buổi học. Phần 5 đọc thêm không là tiên quyết.
- Nguồn đã đọc: cấu hình Compose/config của Apache nhánh `docker-hadoop-3.4.2`; Docker Hub Apache Hadoop; Docker Compose installation; Hadoop Streaming/MapReduceTutorial/HdfsDesign 3.4.2; MMDS 2.2 cho ví dụ đếm từ. Sáu container, replication 2 và hạn mức tài nguyên là cấu hình bài thực hành được thiết kế theo yêu cầu, không phải nguyên văn mẫu Apache. Không đưa số liệu chưa kiểm chứng lên slide.
- OpenRouter: reader lập kế hoạch và reader nguồn độc lập; writer mã; writer slide/storyboard/README; sáu reviewer độc lập (storyboard, sinh viên, giải thuật, toán, giảng dạy, mạch); editor riêng; reviewer mạch rà lại 12 trang và hai trang trước. Tất cả requested_model/observed_model = `z-ai/glm-5.3-flash`, provider = `OpenRouter`; các tiến trình hoàn tất. Không còn lỗi chặn/nghiêm trọng.
- Sửa bản nháp Compose trước chạy: bỏ giới hạn memory trùng/xung đột, chỉ đặt ENSURE_NAMENODE_DIR cho NameNode, bỏ hostname ResourceManager bị gán nhầm cho NodeManager, thêm platform amd64 và giới hạn heap. Rút reducer thành generator/groupby/sum; không lưu cả nhóm vào RAM. Giữ lỗi cho dữ liệu sai giao thức, không âm thầm bỏ dòng.
- Sửa học thuật/biên tập: điều kiện Combine gồm kết hợp, giao hoán và kiểu tương thích; output là đường dẫn chưa tồn tại khi nộp job; chọn ngưỡng tách 128 MiB chỉ để mỗi tệp mẫu thành một Map. Giải thích một tệp Reduce rỗng là hợp lệ và hai Reduce không bảo đảm cân tải. Nguồn counters là log Streaming, không phải trang lịch sử chưa cài HistoryServer. Giữ các giới hạn cùng host, dùng chung ổ đĩa và khác Docker/YARN container.
- Bác các nhận xét reviewer dựa trên kiến thức cũ: Compose v5.5.1 là giá trị thực của `docker compose version`; không đổi sang 2.x. Tệp nhỏ không luôn tạo một Map với Streaming mặc định: lần chạy đầu có ba split; thêm ngưỡng rồi xác minh đúng hai split. Không diễn giải số cặp giảm là thời gian giảm cùng tỷ lệ. Rà no-ai-slop, sửa chú thích RAM không rõ trong README sau editor.
- Kiểm thử thực tế từ thư mục phát hành: Linux amd64, Docker Compose v5.5.1, Hadoop 3.4.2, Python 3.10.12. Sáu container hoạt động; HDFS hai Live DataNode; YARN hai RUNNING NodeManager. Job `job_1789578088308_0001` hoàn tất thành công; output `chim 1`, `chó 2`, `mèo 2`. Bộ đếm: 2 Map, 2 Reduce, 2 bản ghi đầu vào, 5 cặp Map, 4 cặp Combine, 3 cặp Reduce. Một tệp kết quả rỗng, một tệp chứa ba khóa. `fsck` xác nhận đầu vào có hai bản sao/khối. `yarn logs` đã lấy được log từ cả hai NodeManager trong lượt kiểm tra trước với cùng cấu hình.
- Python: kiểm tra dòng rỗng/đầu vào rỗng, dữ liệu mẫu tiếng Việt, từ lặp và số đếm vượt số nguyên 64 bit. Compose config hợp lệ; thư mục output mới mỗi lần, giữ kết quả cũ. ZIP khớp byte với đúng tám tệp nguồn, không kèm log hay dữ liệu chạy thử. Mã cuối đã chạy lại trên Hadoop, không chỉ thử pipeline cục bộ.
- Kiểm định RevealJS: 75 slide, sáu phần, 75 trang in, ID duy nhất, thẻ section cân bằng, đường dẫn nội bộ hợp lệ, SVG có mô tả; không lỗi HTTP/JavaScript/KaTeX hoặc tràn 1280×720. Xem ảnh của cả 12 slide, tăng tương phản comment Python. Màn hình 390×844 và bàn phím qua phần/dọc đạt; ZIP/link hướng dẫn đã kiểm tra. Highlight cục bộ chỉ áp dụng phần thực hành để giữ cách thể hiện giả mã cũ.
- Giới hạn: chưa kiểm nền tảng ARM; cụm một host không kiểm chứng chống lỗi host/rack hoặc tăng tốc cụm máy thật. Codex Slides chưa có bản đồng bộ để kiểm định, đã rà RevealJS cục bộ. Phần 7 tổng kết và 60 phút bài tập chưa hoàn tất; chưa đánh dấu toàn goal hoàn thành.

## Phần 7 — Tổng kết và bài tập vận dụng (2026-09-17)

- Hoàn tất sáu slide: ba trang tổng kết/kiểm tra, ba bài tập MMDS 2.3.1(a), (b), (d), trang 40. Giữ dữ kiện tệp số nguyên rất lớn và yêu cầu nguồn; không tự đặt bộ dữ liệu. Mỗi bài 20 phút, lời giải, lập luận đúng, chi phí và trường hợp biên nằm trong notes. Bỏ mục (c) vì thao tác tìm giá trị phân biệt đã là bước trung gian được học.
- Ba trang tổng kết nối nhu cầu ban đầu với mô hình, ba kiểu trạng thái gộp và cách kiểm tra kết quả Hadoop. Không thêm khái niệm mới. Thời lượng chính: 10 + 22 + 30 + 25 + 25 + 8 = 120 phút; phần 5 đọc thêm 25 phút ngoài phần chính; recitation 60 phút. Bảng đầu outline/storyboard thay thế các ước lượng lịch sử trước đó.
- Cấu trúc cuối: 81 slide, bảy section ngoài; 14 slide hệ thống đọc thêm, 64 slide chính, ba slide bài tập. Bài tập nằm cuối phần dọc thứ bảy theo phạm vi bảy phần đã chọn, không tạo section ngoài thứ tám. Ghi chú bài giảng công khai chưa thuộc phạm vi xây lại này; index giữ trạng thái Chưa có.
- Quy trình OpenRouter: reader kế hoạch và reader nguồn độc lập; writer; sáu reviewer riêng (storyboard, sinh viên, giải thuật, toán, giảng dạy, mạch toàn 81 slide); editor riêng; reviewer sinh viên và mạch rà lại; reviewer cuối kiểm các sửa cùng nhãn phần 6. Tất cả requested_model = observed_model = `z-ai/glm-5.3-flash`, provider = `OpenRouter`.
- Điều phối viên bác các đề xuất sai: max/trung bình đầu vào rỗng trả 0; lượng trung gian tìm giá trị phân biệt luôn O(D); nguồn bắt buộc hai công việc; Combine cần tính lũy đẳng. Sửa phân biệt số học chính xác và số dấu phẩy động, chi phí đếm bản ghi và sắp xếp, ưu tiên cục bộ và bảo đảm cục bộ. Mỗi khối tính max hoặc (tổng, số lượng) trong Map trước khi yield nên cận theo số khối không phụ thuộc việc hệ thống có gọi Combine.
- Reviewer sinh viên ban đầu yêu cầu rút notes tổng kết; editor và điều phối viên đã rút gọn, lượt sinh viên cuối PASS. Nhận xét thiếu recitation bị bác vì ba bài nằm ở 04–06. Rà mạch toàn bài không thấy sai số học hoặc mâu thuẫn; hai điểm biên tập cuối đã sửa: Việt hóa chuyển và nhóm theo khóa, bỏ câu nhắc lại trung bình không trọng số. Lượt cuối PASS, không còn lỗi phải sửa.
- Một lần tạo tiến trình reviewer toàn bài gặp giới hạn độ dài đối số của hệ điều hành trước khi gọi bridge. Đã bỏ phần HTML trùng lặp trong prompt, giữ đủ 81 slide và cùng model; lượt gọi sau hoàn tất. Không thay model hoặc bỏ nội dung khỏi phạm vi rà.
- Theo yêu cầu mới nhất, cả 12 slide phần 6 có nhãn **Thực hành** ngay dưới tiêu đề; phần 5 giữ **Đọc thêm**. Outline/storyboard đồng bộ. Không đổi nội dung hay thời lượng thực hành.
- Rà no-ai-slop và quill: câu ngắn, thuật ngữ nhất quán, không có hướng dẫn cho người viết trong notes. Khôi phục chân trang và số trang theo mẫu; nội dung phần 1–4 giữ nguyên. Index cập nhật mô tả, liên kết mã và trạng thái ghi chú.
- Kiểm định cuối sau thêm nhãn: Chromium 1280×720, 81 slide và 81 trang in; không tràn, không lỗi HTTP/JavaScript/KaTeX. Trước đó đã xem ảnh cả sáu trang phần 7; bàn phím qua ranh giới phần và trang dọc đạt, màn hình 390×844 không tràn ngang hoặc hỏng ảnh. ID duy nhất, section cân bằng, đường dẫn hợp lệ; 32 slide mới đều có notes; ZIP khớp tám tệp nguồn. Kiểm tra 100 phân hoạch ngẫu nhiên cho max, trung bình hữu tỷ và số giá trị phân biệt đạt; dữ liệu kiểm thử không đưa thành bài tập tự đặt. `git diff --check` sạch.
- Hoàn tất ba phần được giao. Kiểm định trực quan trên RevealJS cục bộ; dự án Codex Slides chưa đồng bộ, không tuyên bố kiểm định trong Codex Slides. Phần 5 đã push `fcb2f6b`, phần 6 đã push `47bb519`; phần 7 và nhãn Thực hành được phát hành ở commit tiếp theo.


## Đồng bộ CSS Lecture 02–03 (2026-09-17)

- Theo yêu cầu người dùng, chuyển toàn bộ khối `<style>` của Lecture 02 vào `2627-1/lecture-style.css`. Hai deck dùng `.course-deck` và cùng các lớp vai trò; bỏ khối `<style>` riêng của Lecture 03, bỏ ghi đè cỡ chữ nội dòng và thống nhất tiêu đề, mục lục, nội dung, bảng, mã, công thức, chú thích, nguồn và badge.
- Giữ phần nền CSS cũ; thành phần mới có phạm vi `.reveal.course-deck`, bố cục PageRank có phạm vi `.reveal.lecture-pagerank`. Các deck chưa nhận lớp mới không chịu tác động. Lecture 02 là chuẩn đối chiếu: đo tất cả h1/h2/h3/p/li/pre/table cho thấy cỡ chữ, dòng, độ đậm, lề và màu không đổi.
- Hai trang đầu cùng thang chữ: tiêu đề bài 75,6px; tên môn 35,7px; học kỳ 29,4px; tiêu đề mục lục 67,2px; dòng mục lục 42px. Cỡ chữ nội dung dùng lớp theo loại slide, không đặt lại riêng theo phần của Lecture 03.
- Parser xác nhận nội dung, notes, mã, SVG, ID và thứ tự của cả hai deck không đổi. Trang tiêu đề Lecture 03 chỉ đổi thẻ tên môn sang đoạn văn, ngắt dòng tiêu đề và thay dấu phân cách đơn vị bằng xuống dòng. Không đổi mục tiêu, thời lượng hoặc ghi chú tự học.
- OpenRouter chỉ nhận Lecture 03 theo phạm vi được cho phép: reader kiểm kê/kế hoạch, writer tách component CSS, sáu reviewer độc lập và editor tổng hợp đều hoàn tất; requested_model = observed_model = z-ai/glm-5.3-flash, provider = OpenRouter. Tác tử không được dùng để xác nhận hiển thị thay cho Chromium. Yêu cầu gửi kèm Lecture 02 bị tự động từ chối; sau đó chỉ so sánh và di chuyển style Lecture 02 cục bộ, không gửi nó hoặc CSS của nó sang OpenRouter.
- Kiểm hiển thị: 81 slide Lecture 02 và 63 slide Lecture 03 không tràn khung, không lỗi KaTeX, không thiếu hình/JavaScript. Xem trực quan trang tiêu đề, mục lục, mở phần và nội dung tiêu biểu; đối chiếu cỡ chữ thực. Bàn phím đạt; bản in 81/63 trang; khung hẹp 390px không tràn trang. Script kiểm cũ chứa ID cố định lec03 được sửa riêng để kiểm Lecture 02, không phải lỗi deck.
- AGENTS.md bổ sung nguyên tắc CSS chung là nguồn duy nhất cho các thành phần lặp lại, scope cho bố cục riêng và kiểm hồi quy cả hai deck khi sửa CSS chung.

## Bổ sung trang tiêu đề mạch 2026-10-14

Căn cứ: `AGENTS.md` mục "Trang tiêu đề mạch" và hai gạch đầu dòng về mạch mở đầu, mạch kết luận trong "Mẫu RevealJS bắt buộc"; yêu cầu người dùng 2026-10-14 bổ sung trang tiêu đề mạch cho các bài đã phát hành theo từng đợt có nhật ký. Đợt 1 gồm Bài 01–05; một tác tử soạn duy nhất ghi tệp (Claude Opus 5.5; loại tác tử và effort do điều phối ghi theo lệnh gọi Agent); không commit.

Trang thêm (6), mỗi trang là `<section>` trong đầu tiên của section ngoài, `class="strand-title"`, `id="mach-N"`:

| N | Mã | Tên mạch | Dòng dẫn |
|---:|---|---|---|
| 2 | lec02-s02-00 | Mô hình tính toán Map-Reduce | Muốn đếm từ trên kho nằm ở nhiều máy, phải đặc tả hai hàm Map, Reduce và phép nhóm theo khóa. |
| 3 | lec02-s03-00 | Các ví dụ Map-Reduce | Muốn áp mô hình cho bài toán mới, phải chọn khóa và giá trị trung gian đủ để gộp đúng. |
| 4 | lec02-s04-00 | Chi phí và lợi ích của song song hóa | Muốn biết thêm máy có rút ngắn thời gian hay không, phải đếm công việc, thời gian từng pha và lượng truyền. |
| 5 | lec02-s05-00 | Hệ thống thực thi Map-Reduce | Muốn hiểu thời gian chạy và cách phục hồi, phải theo dữ liệu từ phần đầu vào qua Shuffle tới Reduce. |
| 6 | lec02-s06-00 | Thực hành Hadoop với Docker Compose | Muốn chạy đếm từ trên cụm thật, phải dựng cụm Hadoop, viết Map, Reduce bằng Python và đối chiếu kết quả. |
| 7 | lec02-s07-00 | Tổng kết và bài tập vận dụng | Muốn dùng Map-Reduce cho bài toán khác, phải chọn khóa và thông tin giữ lại theo đầu ra cần tính. |

Dòng dẫn 20–22 âm tiết; từ khóa 4–5 cụm; ghi chú diễn giả 74–96 âm tiết, viết từ nội dung các trang trong mạch. Số trang 81 → 87.

Trang đổi: sáu trang mở phần `lec02-s0N-01` có tiêu đề `<h1>N · tên phần</h1>` kèm thẻ, bảng, hình; chúng không phải trang một dòng nên được giữ, nhưng tiêu đề trùng tên mạch. Tiêu đề được đổi theo nội dung thật của trang, bỏ tiền tố số: s02-01 "Bốn khả năng của Map-Reduce", s03-01 "Khóa và giá trị trong ba ví dụ", s04-01 "Ba đại lượng chi phí", s05-01 "Giao việc, chuyển dữ liệu và phục hồi", s06-01 "Mục đích và chuẩn bị thực hành", s07-01 "Ba nhu cầu và cách Map-Reduce đáp ứng". Giữ thẻ `h1`, nội dung, notes và thứ tự.

Trang Nội dung: `lec02-s01-02` đã có; `ul` đổi thành `ol` 1–7, tên trùng từng chữ với tên mạch, mạch 1 giữ tên "Giới thiệu". "(đọc thêm)" ở mục 5 được thay bằng nhãn `self-study-badge` "Đọc thêm" của CSS chung để tên mạch giữ nguyên chữ. Thêm notes một câu cho mỗi mạch. Mặt trang khoảng 45 âm tiết.

Cố ý chưa làm (việc của đợt sau): mạch mở đầu đầy đủ (Tiên quyết và quy ước, mục tiêu học tập, Vấn đề trung tâm, câu luận đề trên trang bìa); chuẩn mật độ mặt trang; mạch kết luận theo khuôn mới (bảng tổng kết ba cột, trả lời vấn đề trung tâm, câu hỏi tự kiểm tra, nguồn và tài liệu đọc) và tách bài tập recitation thành section ngoài riêng có trang tiêu đề mạch. Mạch 1 vẫn tên "Giới thiệu". Không sửa CSS, SVG, ghi chú bài giảng, index.

Kiểm tra: section mở/đóng 94/94; 87 `data-slide-id` và 102 `id` duy nhất. Chromium Playwright trên máy chủ cục bộ cổng 8771: ở 1600×900, `#/2` … `#/7` mở đúng trang tiêu đề mạch 2–7; khối tiêu đề nằm trong khung (đáy lớn nhất 775 px trên 900 px, ở mạch 4 có tên hai dòng), không cuộn ngang; 0 lỗi console, 0 `.katex-error`, không yêu cầu mạng ngoài; trang Nội dung đọc ra đúng bảy tên mạch. Ở 390×844, RevealJS chuyển sang chế độ cuộn và bỏ qua hash khi nạp; các trang được chụp sau khi cuộn tới phần tử, không tràn ngang. Đã tự xem ảnh. `git diff --check` sạch.

### Sửa sau rà lại đợt 1

Sau rà lại độc lập, sửa storyboard (mức nhẹ): các phiếu trang mở phần cũ giờ trừ 0,5 phút cho trang tiêu đề mạch: lec02-s03-01 1 → 0,5 phút, lec02-s04-01 2 → 1,5 phút, lec02-s05-01 1′ → 0,5′, lec02-s06-01 2′ → 1,5′, lec02-s07-01 2′ → 1,5′. Lec02-s02-01 không có dòng thời lượng riêng, phút của mạch 2 tính ở bảng lịch giảng. Số trang trong mô tả section được cập nhật: phần 5 thêm `lec02-s05-00`, phần 6 thành 13 trang, phần 7 thành 7 trang. Tổng phút theo mạch không đổi. Gợi ý thêm nhãn "Đọc thêm" lên lec02-s05-00 chưa làm: markup trang tiêu đề mạch theo `AGENTS.md` không có chỗ cho nhãn, và nhãn đã có trên trang Nội dung và trên mọi trang nội dung của phần 5.

### Sửa sau rà lại đợt 2 (2026-10-14)

Theo báo cáo rà lại đợt 2 (không có phát hiện chặn bàn giao, nghiêm trọng hoặc trung bình), viết lại 5 ghi chú diễn giả của trang tiêu đề mạch: bỏ các câu lấy tài liệu hoặc trang làm chủ ngữ ("Phần này …", "Trang đầu …", "trang tiếp …", "Phần cuối …", "ở phần sau") theo `AGENTS.md` "Tiêu chuẩn trang chiếu và ghi chú diễn giả"; chủ ngữ mới là đối tượng, thuật toán hoặc kết quả; giữ ba ý kế thừa, nhiệm vụ, kết quả giao và độ dài 40–100 âm tiết (no-ai-slop, chế độ Edit). Dòng từ khóa: khoảng trắng trong mỗi cụm và trước dấu "·" đổi thành khoảng trắng không ngắt (`&nbsp;`), nên dấu "·" không đứng đầu dòng và không cụm nào bị tách ở 1600×900; không sửa CSS. Kiểm lại: section mở/đóng cân bằng; `#/2` … `#/N` mở đúng trang tiêu đề mạch ở 1600×900; 0 lỗi console, 0 `.katex-error`; `git diff --check` sạch.

## Sửa toàn diện theo chuẩn 2026-10-14

**Giao việc.** Điều phối viên giao vai tác tử soạn (một tác tử ghi tệp duy nhất; loại `fork`, mô hình Claude Opus 5.5, effort `high`, theo lệnh gọi Agent của điều phối viên). Phạm vi ghi: deck Bài 02 và ba tệp `planning/lec-02/`. Không sửa CSS, tệp SVG, viewer, `index.html`, ghi chú bài giảng hay deck khác; không commit. Căn cứ: `AGENTS.md`, `slide_authoring_standard.md`, deck mẫu Bài 06, `plan-lec02.md`, mục "Bài 02" và "Chung cho mọi bài" của `decisions-decks.md`. Skill `no-ai-slop` được nạp (Edit mode) trước khi sửa chữ.

**Quyết định đã áp dụng.**

| # | Quyết định | Thực hiện |
|---:|---|---|
| 1 | Tên mạch 1 "Xử lý dữ liệu trên cụm máy" | trang Nội dung, `aria-label`, bìa |
| 2 | Phương án F | mạch 7 = cụm tổng kết (6 trang) + cụm bài tập mở bằng `lec02-s07-09` (4 trang) trong một section ngoài; ngoại lệ ghi dưới đây |
| 3 | Giữ giả mã trước vết chạy | thêm ví dụ số ở "Nhu cầu:" của s03-07, s03-12; s03-03, s03-08 không thêm bước chạy tay |
| 4 | Bỏ s03-01, s05-01 | nội dung vào ghi chú s03-00, s05-00 và dòng "Nhu cầu:" của s05-02 |
| 5 | Cột Chi phí của s07-02 chỉ chép số mạch 4 | 5 cặp/80 byte, Combine 4 cặp/64 byte (s04-08); $C=I+H$ (s04-05); $W_P=n-1$, $6\tau$ so với $15\tau$ (s04-12, s04-04); không có phép đếm mới. Chờ tác tử rà toán kiểm |
| 6 | Mạch 5: 24 phút | sửa dòng tổng; cụm tổng kết mạch 7 10 phút; tổng giảng 120, recitation 60 |
| 7 | Chữ trùng giữa các mạch | dòng "Ký hiệu:" của s01-07: chữ trùng chỉ có nghĩa trong mạch dùng |
| 8 | Luận đề | bìa: "MapReduce đưa mọi cặp cùng khóa về một tác vụ Reduce; đổi lại, dữ liệu trung gian phải được chuyển đi." |
| 9 | Quét ghi chú diễn giả | xem mục ghi chú dưới đây |
| 10 | Bỏ khung, biểu tượng trang trí ở trang ý tưởng | s03-03, s03-08, s03-13 đổi ba khung thành `ol`; s03-06, s03-11 đổi khung thành danh sách bước; chỉ dùng lớp sẵn có |
| 11 | Rà ba vai | chưa chạy; điều phối viên giao sau |

**Ngoại lệ cấu trúc.** Recitation chưa là section riêng vì giữ 7 mạch với mạch Thực hành (quyết định 2). Trạng thái: chấp nhận, ghi cả ở `storyboard.md`.

**Chính tả MapReduce.** `sources/source.md`, MMDS và deck Bài 03 viết "MapReduce"; deck Bài 02 cũ trộn 29 "Map-Reduce" với 21 "MapReduce". Đổi thống nhất sang "MapReduce" trên mặt trang, ghi chú, `aria-label` và `title` (0 "Map-Reduce" còn lại). Tên tệp deck và các phiếu lịch sử trong ba tệp kế hoạch giữ nguyên. Hệ quả: chỗ lệch chính tả Bài 02–Bài 03 mà review-log Bài 03 ghi "mở" đã được xử lý phía Bài 02; review-log Bài 03 không sửa trong đợt này (ngoài phạm vi ghi), điều phối viên cập nhật trạng thái khi gộp.

**Mặt trang.**
- 87 → 93 trang. Thêm s01-07 Tiên quyết và quy ước, s01-08 Mục tiêu học tập, s01-09 Vấn đề trung tâm, s02-13 Tính đúng (tách từ s02-10), s04-12 bảng chi phí $n$ số (tách từ s04-02), s07-07 Kết quả và giả thiết không được bỏ, s07-08 Nguồn và tài liệu đọc, s07-09 Bài tập vận dụng; bỏ s03-01, s05-01. s07-01, s07-02 đổi vai trò theo khuôn kết luận.
- `h1` → `h2` ở s02-01, s04-01, s06-01, s07-01; `role="img"` cho mọi `img`; bốn thuộc tính `style` trên SVG nội dòng đổi thành thuộc tính SVG (`width`, `height`, `font-size`); không còn `style`, `fragment`, `.dense`. Chuỗi tiếng Việt trong `\text{}` bỏ ở s03-10, s03-11a, s03-16a, s04-06, s04-08, s04-09 (dùng ký hiệu hoặc đưa ra ngoài công thức). "cosine" → "cosin". Section `examples` thêm `aria-label`.
- Bỏ mọi dòng nguồn trên mặt trang (`p.ex-source`, `p.motivation-source`), nội dung chuyển vào câu "Nguồn:" cuối ghi chú. Tám dòng chân trang không phải nguồn giữ nội dung: s01-05 thành dòng "Giả thiết:"; s06-01 giữ dòng liên kết bộ mã; s06-04, s06-05, s06-06, s06-08, s06-09, s06-10 thành dòng `ex-note` giải thích lệnh hoặc kết quả. Ba trang bài tập giữ một dòng "Nguồn: MMDS, Bài 2.3.1(x), tr.40" lớp `ex-note`.
- `lec02-s07-09`: danh sách ba bài dùng nhãn "(a)", "(b)", "(d)" trong chữ, vì `ol type="a"` với `value` bị CSS chung hiển thị thành 1, 2, 4.
- s05-02a: "Hệ tệp phân tán" → "Hệ thống tệp phân tán Hadoop (HDFS)", thống nhất với s01-06.
- Giữ các `id` được CSS chung tham chiếu: `lec02-s03-03`, `-s03-05`, `-s03-08`, `-s03-13`, `-s04-04`, `-s04-11`. Sau khi bỏ khung, các quy tắc `#lec02-s03-03 .ex-grid2`, `#lec02-s03-13 .ex-grid2` và `#lec02-s03-03/08/13 .ex-card svg` trong `lecture-style.css` (dòng 756–761) không còn phần tử khớp; không xóa vì ngoài phạm vi ghi, để dọn ở đợt CSS sau.

**Ghi chú diễn giả.** Quét toàn bộ 93 ghi chú: bỏ "chúng ta/ta", "slide", "hãy", "đừng", "Đáp án" (→ "Lời giải"), câu dẫn "trang sau/trang trước", câu tác giả ("Theo yêu cầu", "người viết", "lựa chọn của người viết", "chi tiết … không giảng ở đây"), câu nguồn trùng lặp và các câu lặp do dòng mặt trang cũ dồn vào ghi chú (s03-00, s03-04, s05-02, s05-11, s06-07, s06-09). Viết lại chín ghi chú dài (s01-03 308, s02-02 272, s02-04 433, s02-07 315, s02-08 419, s02-09 381, s02-10 501, s02-11 384, s04-09 256 âm tiết) về 133–171 âm tiết; rút ba lời giải bài tập về ≤ 250. Câu "Nguồn:" có ở mọi ghi chú trừ sáu trang tiêu đề mạch, trang Nội dung và trang Nguồn và tài liệu đọc. Không còn thời lượng trong ghi chú. Mọi ghi chú bọc trong `<p>`.

**Mật độ (trước → sau).** Đếm bằng `scratchpad/w02/cap02.py`; số trước lấy từ `scratchpad/w02/before.txt`.

| Chỉ số | Trước (87 trang) | Sau (93 trang) |
|---|---:|---:|
| Trang nội dung > 60 âm tiết | 38 | 9 (đều thuộc nhóm trần 80) |
| Trang vượt trần | 38 | 0 |
| Mặt trang dài nhất | 116 | 78 |
| Trang có dòng > 20 âm tiết (ngoài dòng dẫn mạch) | 40 | 0 |
| Ghi chú > 250 âm tiết | 9 (dài nhất 493) | 0 |
| Ghi chú 150–250 âm tiết | 18 | 28 |
| Ghi chú < 40 âm tiết | — | 0 |

**Kiểm tra đã chạy.** `git diff --check` sạch cho deck và ba tệp kế hoạch. Thẻ HTML cân bằng (trình phân tích `html.parser`, 0 lỗi); 93 `data-slide-id` duy nhất, không `id` trùng; bảy section ngoài có `aria-label`. Chromium Playwright qua máy chủ cục bộ cổng 8771: 1600×900 trên cả 93 trang (mọi phân mảnh hiện): 0 lỗi console, 0 cảnh báo KaTeX, 0 lỗi trang, 0 `.katex-error`, không yêu cầu mạng ngoài, không cuộn ngang, không phần tử vượt khung; đáy nội dung thấp nhất 819 px (s04-07) và 807 px (s07-02) trên khung 864 px, trên chân trang 845 px; cỡ chữ nhỏ nhất trên mặt trang 24 px ở chữ thường; nhãn trong khối hình HTML nhỏ hơn ở s02-04 (21 px), s02-02 (22 px), bảng s03-05 (23 px), đều theo CSS chung không đổi. 390×844: 0 lỗi, 0 `.katex-error`, không tràn phải. Đã tự xem ảnh 1600×900 của cả 93 trang (11 ảnh ghép) và ảnh hẹp của s07-02, s07-09. Ảnh nằm trong scratchpad.

**Vấn đề mở.**

| Mức độ | Trang chiếu | Vấn đề | Bằng chứng | Đề xuất sửa | Trạng thái |
|---|---|---|---|---|---|
| nhẹ | `lec02-s05-03` | Nhãn "Nếu Map chạy ở B: đọc từ A." và "C đọc từ A: đi qua đường nối hai rack" đè lên đường mũi tên trong hình | ảnh 1600×900; hình là tệp `img/lec-02/sys-03.svg` | dời nhãn trong SVG ở đợt sửa hình | mở (ngoài phạm vi ghi) |
| nhẹ | nhiều trang | 28 ghi chú dài 150–250 âm tiết, phần lớn là chứng minh, lời giải hoặc trang thực hành | `cap02.py` | rút tiếp khi rà ba vai nếu vai sinh viên đề nghị | mở |
| nhẹ | s01-02, s01-05, s02-02, s02-05, s02-06, s02-08, s03-05, s04-11 | Số phần tử dòng > 6 (đếm thô gồm nhãn trong khối hình; s04-11 bảng 6 hàng cùng ba câu hỏi) | bảng storyboard | ngoại lệ ghi ở storyboard | chấp nhận |
| nhẹ | `lecture-style.css` | Quy tắc chết cho `#lec02-s03-03/08/13` | dòng 756–761 | xóa ở đợt CSS sau, kiểm Bài 02, 03 | mở (ngoài phạm vi ghi) |
| — | toàn bài | Rà ba vai (sinh viên kèm mật độ; độ chính xác toán; kết nối và mạch viết) | quyết định 11 | điều phối viên giao | chờ |

**Tác động.** Bài 02 chưa có ghi chú bài giảng, nên không có tác động lên `materials/`. `index.html` không đổi. Deck Bài 03 dẫn lại MapReduce và phép nhân ma trận–véc tơ của Bài 02; chính tả nay khớp.

## Lượt sửa sau rà ba vai (2026-10-14)

**Giao việc.** Điều phối viên giao tác tử soạn (loại `fork`, Claude Opus 5.5, effort `high`, theo lệnh gọi Agent của điều phối viên) sửa theo `fix-d02.md`, hợp nhất ba báo cáo rà chỉ đọc: rà toán (`review-d02-math.md`), kết nối và mạch viết (`review-d02-storyline.md`), sinh viên kèm mật độ (`review-d02-student.md`); ba tác tử rà là `fork` Opus 5.5 theo lệnh gọi của điều phối viên. Phạm vi ghi: deck 02 và ba tệp `planning/lec-02/`. Không commit. Skill `no-ai-slop` nạp ở chế độ Edit. Thay đổi áp bằng tệp đặc tả bổ sung `scratchpad/w02/spec/s9z.py`.

**Quyết định cho từng phát hiện.** Mã: T = rà toán, M = mạch viết, S = sinh viên.

| Mã | Mức độ | Trang chiếu | Phát hiện | Quyết định |
|---|---|---|---|---|
| T1 | nghiêm trọng | s07-02 | $C$ vừa là số lượng vừa là chi phí trong cùng hàng | sửa: ô Bảo đảm "$\mu=\sum s/\sum c$ (tổng chia số lượng)"; trang không còn $C$ |
| M8, T7 | trung bình, nhẹ | s07-02 | cột Chi phí "$C=I+H$" giống nhau ở ba hàng; trộn số ví dụ với số tổng quát | sửa: cột "Chi phí trên ví dụ" chép số cặp đã có trên vết chạy mạch 3 (16 → 8; 5 → 4 rồi 3; 3 → 2) và "5 cặp × 16 byte = 80; Combine: 4 cặp, 64 byte"; không phép đếm mới; hàng cuối "Đầu vào" thành $n\ge P$. Cần rà toán kiểm |
| M1 | trung bình | s07-01 | thiếu điều kiện ở dòng mạch 2 và mạch 4 | sửa: "Reduce cộng nên không phụ thuộc thứ tự"; "Ví dụ giả định bốn pha: $T_4=10$ s, truyền và nhóm 3 s, nên $S_4=2{,}4<4$"; ghi chú nêu $6\tau$ là ví dụ hai pha khác; bỏ câu dẫn (5 dòng, 73 âm tiết) |
| T2 | trung bình | s07-07 | "cùng phép gộp với Reduce" mâu thuẫn trung bình | sửa: "gộp kết hợp, giao hoán; trạng thái đủ, như $(s,c)$" và "dạng khóa–giá trị như Reduce; chia chỉ ở Reduce" |
| T8 | nhẹ | s07-07 | thiếu công thức cả công việc | sửa: $T_P=\sum T_{\text{pha}}$, $T_{\text{pha}}=\max_m t_m$; công thức bọc nhóm KaTeX nên không ngắt (S nhẹ) |
| T3 | trung bình | s02-13 | mệnh đề không nêu $Y$; giả thiết thứ tự không dùng | sửa: "$Y$ gồm đúng các cặp $\mathrm{Reduce}(k,L_k)$, mỗi khóa $k$ của $I$ một lần"; bước 3 "Không phụ thuộc thứ tự: $\mathrm{Reduce}(k,L_k)$ xác định"; ghi chú thêm lập luận hoán vị; điều kiện dừng gộp vào dòng Trường hợp biên (6 dòng, 59) |
| T4 | trung bình | s01-09 | điều kiện chưa đủ | sửa: "hàm xác định"; "phép gộp kết hợp, giao hoán"; Nhu cầu rút, "vượt bộ nhớ một máy" vào ghi chú (60) |
| M3 | trung bình | s02-01 | lặp s01-04 | sửa: bốn thẻ giữ tên yêu cầu, thân thẻ là cơ chế (phần đầu vào cho mỗi Map; nhiều tác vụ cùng lúc; giao Map cho máy giữ khối; chạy lại tác vụ của máy hỏng); tiêu đề "Bốn cơ chế của MapReduce" |
| M4, S1, S2 | trung bình | s03-12, s03-16a, s03-13, ghi chú s03-06a | cụm trung bình cộng lặp và dùng cặp trước định nghĩa | sửa: Nhu cầu s03-12 nêu [2, 4], [9]; s03-16a hình "3 từ và 2 từ", câu kết thành câu nối, ghi chú viết lại; s03-13 bỏ dòng lặp; ghi chú s03-06a không nhắc Map(B) |
| M5, S5 | trung bình | s02-04, s03-09, s03-11, s05-07, s05-09, s05-12, s07-06 | bốn tên cho một vai; "chương trình điều phối" | sửa: một tên "tiến trình điều phối (Master)", giải nghĩa ở s02-04; "chương trình chính (driver)" ở s03-09, giải thích trong ghi chú s03-09; bảng thuật ngữ outline cập nhật |
| M6, S6, T6 | trung bình | s05-04, s01-07 | $f$/$p$, $R$/$r$; phạm vi ký hiệu chưa đủ | sửa: ghi chú s05-04 dùng $p$, $r$ và nói hình ghi $f$; dòng Ký hiệu s01-07 "$n$ cỡ đầu vào"; ghi chú s01-07 thêm $n$, $S$, $B_j$, $m$, $V_1$–$V_3$, tên máy A–D. Nhãn $f$ trong `sys-04.svg`: mở (tệp SVG ngoài phạm vi) |
| S3 | trung bình | s04-12 | tiêu đề in hoa biến $n$ thành N | sửa: "Chi phí: cộng một dãy số" |
| T5, S7 | trung bình | s05-03 | ví dụ C đọc liên rack trái quy tắc; nhãn chồng mũi tên | sửa ghi chú theo quy tắc ưu tiên cùng rack (C đọc bản ở D; nhãn trong hình là trường hợp bản ở D không dùng được); nhãn và đường trong `sys-03.svg`: mở (ngoài phạm vi) |
| S4 | trung bình | ghi chú s07-03 | lời giải câu 1 thiếu phần hệ thống | sửa |
| M7, S8 | trung bình, nhẹ | ghi chú s01-04, s03-06a, s03-16a, s04-05, s04-07, s04-08, s04-10, s04-11, s05-04, s05-08, s06-10, s06-12 | câu báo trước, nhãn nhấn, chỉ dẫn giảng viên | sửa từng câu; s04-08 bỏ câu lặp cuối; s04-10 bỏ câu lặp mặt trang |
| M9 | trung bình | storyboard | thiếu phiếu cho 8 trang mới và 2 trang đổi vai | sửa: mục "Phiếu trang mới và trang đổi vai" đủ trường, có bảng đối ứng s01-09 ↔ s07-01; outline nhắc mã tám trang |
| M10 | nhẹ | s04-02, s04-04 | tiêu đề gần trùng | sửa: "Ví dụ: số phép cộng khi cộng 16 số", "Ví dụ: thời gian cộng 16 số trên bốn máy" |
| M11 | nhẹ | s04-04 | cộng hai pha trước khi nêu mô hình | sửa: "Mô hình: hai pha nối tiếp; …" |
| M12 | nhẹ | s03-07, s03-08, s03-10 | "loại từ" và "từ phân biệt" | sửa: một thuật ngữ "từ phân biệt" (mặt trang và ghi chú); nhãn "Từ duy nhất (đại diện)" trong hình s03-11a: mở (SVG nội dòng giữ theo phạm vi đợt hình) |
| M13 | nhẹ | s06-12, ghi chú s03-09, s06-02, s06-04, s06-09, s06-11 | "job", "value" | sửa: "công việc", "giá trị" |
| M14, S nhẹ | nhẹ | s05-03, s05-09 | chữ A, B vừa là khối vừa là máy | mở: tên máy nằm trong `sys-03.svg`, `sys-09.svg`; ghi chú s01-07 khai báo A–D ở mạch 5 là tên máy |
| M15 | nhẹ | s05-12 | "tủ rack" | sửa: "Một rack" |
| M16 | nhẹ | ghi chú s07-04…s07-06 | khóa `*` khác $g$ | sửa: "Dấu * là khóa chung, đóng vai $g$ ở mạch ví dụ" (s07-04; s07-05, s07-06 dùng cùng khóa) |
| M17 | nhẹ | ghi chú s02-03, s07-04 | "từ máy" | sửa: "ô nhớ" |
| M18 | nhẹ | ghi chú s02-05, s02-06, s03-05, s03-08, s04-08, s04-10, s06-11 | câu lặp | sửa ở s03-05 (ghi chú viết lại, thêm khoảng trắng, bỏ câu lặp $B_{12}$), s04-08, s04-10; s02-05, s02-06, s03-08, s06-11: mở, rút ở lượt sau nếu vai sinh viên còn đề nghị |
| M19 | nhẹ | s04-01 | gạch dài | sửa: dấu hai chấm |
| M20 | nhẹ | storyboard hàng s01-02 | nhãn Thực hành không có trên trang Nội dung | sửa hàng storyboard |
| M21 | nhẹ | ghi chú s07-01 | "Dòng đầu" mơ hồ | sửa: gọi dòng theo nội dung |
| T9 | nhẹ | s01-07 | thiếu "không tràn" | sửa |
| T10 | nhẹ | ghi chú s03-06a | "9,8,9,11" lẫn với dấu phẩy thập phân | sửa: $(9, 8, 9, 11)$ |
| T11 | nhẹ | ghi chú s04-05 | thiếu tên gốc "communication cost" | sửa |
| T12, S nhẹ | nhẹ | ghi chú s06-05, s06-09 | lập luận minsplit | sửa: "Mỗi tệp tạo ít nhất một phần đầu vào; ngưỡng `split.minsize` 128 MiB giữ mỗi tệp nhỏ trong một phần" |
| T13 | nhẹ | ghi chú s01-05, s03-05 | tr.27–29; chữ dính | sửa: tr.27–28; ghi chú s03-05 viết lại |
| T14 | nhẹ | hình `cost-04.svg` | glyph τ | mở (tệp SVG ngoài phạm vi) |
| S nhẹ | nhẹ | ghi chú s02-12 | `ul` trong `p` | sửa: ghi chú viết thành đoạn |
| S nhẹ | nhẹ | s03-05 | $y$ chưa chuẩn hóa | sửa: "ma trận chưa chuẩn hóa" trên dòng mô tả |
| S nhẹ | nhẹ | s03-05 (bảng), s03-04 (giả mã) | "yield" và "phát" | sửa tiêu đề cột "Map phát", "Combine phát"; giả mã giữ `yield` vì là cú pháp mã: mở nếu cần thống nhất giả mã |
| S nhẹ | nhẹ | s02-12 câu 1 | lời giải có trong hình trang trước | mở: đổi dữ kiện cần tác tử rà toán kiểm vết chạy mới; câu vẫn kiểm việc đọc Combine theo từng Map |
| S nhẹ | nhẹ | s07-04…s07-06 | "khóa đầu ra bỏ qua" | sửa: "không cần khóa ở đầu ra" |
| S nhẹ | nhẹ | s05-09 | dấu gạch đỏ đè chữ trong `sys-09.svg` | mở (ngoài phạm vi) |
| S nhẹ | nhẹ | s01-02 | nhãn Đọc thêm 17,6 px | mở: cỡ do CSS chung `.self-study-badge` trong danh sách; không sửa CSS trong đợt này |
| S nhẹ | nhẹ | ghi chú s07-08 | câu trạng thái "Bài 02 chưa có ghi chú bài giảng" | sửa: bỏ |
| M2 (T2 của vai mạch viết) | trung bình | deck 03 ghi chú s01-07; review-log 03 | câu lỗi thời về "Map-Reduce" | đã xử lý ở lượt sửa Bài 03 (câu bỏ khỏi ghi chú s01-07 của deck 03; mục review-log 03 đóng) |

**Mật độ sau sửa** (`scratchpad/w02/cap02.py`): không trang trần 60 nào vượt 60 (s01-07, s01-09, s02-01 bằng 60); trang trần 80: s07-02 80, s07-07 80, s07-01 73; không dòng nào vượt 20 âm tiết (dòng dẫn trang tiêu đề mạch ≤ 25); không ghi chú nào vượt 250 âm tiết.

**Kiểm tra.** `git diff --check` sạch (deck và ba tệp kế hoạch). Thẻ HTML cân bằng; 93 `data-slide-id` duy nhất; không `style`, `fragment`; không `ul` trong `p`. Chromium Playwright, cổng 8771, toàn deck ở 1600×900 (công cụ duyệt cả 93 trang): 0 lỗi console, 0 cảnh báo KaTeX, 0 `.katex-error`, 0 yêu cầu mạng ngoài, không cuộn ngang, không phần tử vượt khung; đáy thấp nhất s04-07 819/864 px (chân trang 845). 390×844: 0 lỗi, không tràn phải. Đã tự xem ảnh 1600×900 của 15 trang đổi chính (hai ảnh ghép: s01-07, s01-09, s02-01, s02-13, s03-12, s03-13, s03-16a, s04-04, s04-12, s07-01, s07-02, s07-07, s02-12, s03-05, s05-12).

**Recheck cần chạy:** rà toán trên s07-02 (cột chi phí mới), s02-13 (mệnh đề và bước 3), s07-07, s07-01; mạch viết trên s01-09 ↔ s07-01, s02-01 cạnh s01-04, cụm s03-12…s03-14, s04-02/s04-04/s04-12 và các trang đổi thuật ngữ điều phối.

### Sửa sau recheck (2026-10-14)

Theo `recheck-d02.md` (vai recheck, `fork` Opus 5.5; kết luận đạt điều kiện commit, không phát hiện chặn bàn giao hay nghiêm trọng) và giao việc của điều phối viên; tác tử soạn `fork`, Opus 5.5, effort `high`; không commit.

| Mức độ | Trang chiếu | Phát hiện | Quyết định |
|---|---|---|---|
| trung bình | s07-01 | "nên $S_4=2{,}4<4$" suy chỉ từ phần truyền | sửa: "$T_4=10$ s, gồm điều phối 1 s, truyền và nhóm 3 s; $S_4=2{,}4<4$" (không còn quan hệ "nên"; 76/80 âm tiết) |
| nhẹ | s04-04 | dòng "Mô hình:" đứng sau phép cộng (M11 ghi đã sửa nhưng chưa đúng vị trí) | sửa: dòng "Mô hình: hai pha nối tiếp…" chuyển lên ngay sau dòng $\tau>0$; M11 nay đúng là đã sửa |
| nhẹ | ghi chú s01-07 | $p$ dùng ở cả mạch 5 | sửa: "hàm phân phối ở mạch 2 và 5" |
| nhẹ | ghi chú s01-09 | câu điều hướng "ở trang kế tiếp" | sửa: "Quy mô dữ liệu Google ở mạch 1 là công bố lịch sử…" |
| nhẹ | s07-02 | "= 80" thiếu đơn vị | sửa: "= 80 byte"; "Trung bình cộng" rút thành "Trung bình" để giữ 80 âm tiết; giả thiết $P$ chia hết $n$ giữ ở ghi chú và s04-12 |
| nhẹ | s02-01 | thẻ 2 gần lặp s01-04; ghi chú lặp ý | sửa: thẻ 2 "Map độc lập; Reduce chạy theo khóa."; thẻ 4 "Chạy lại tác vụ máy hỏng."; bỏ câu lặp cuối ghi chú (60/60) |
| nhẹ | s03-16a | "$a_i$ là số lần từ xuất hiện…" dễ hiểu nhầm | sửa: "$a_i$ là số từ của trang $i$, tính cả từ lặp." |
| nhẹ | ghi chú s04-02 | khái quát $n-1$ trùng s04-12 | sửa: bỏ câu khái quát và câu khởi tạo bằng 0 |

Kiểm: `cap02.py` không trang vượt trần (s02-01 60, s07-01 76, s07-02 80); Playwright cổng 8771 ở 1600×900 và 390×844, toàn deck: 0 lỗi, 0 cảnh báo KaTeX, 0 `.katex-error`, không tràn; đã xem ảnh s07-01, s07-02, s04-04, s02-01, s03-16a; `git diff --check` sạch.

### Đồng bộ liên bài với Bài 01 (2026-10-14)

Theo lượt sửa Bài 01 sau rà ba vai (phát hiện M5 của vai mạch viết Bài 01) và giao việc của điều phối viên; tác tử soạn `fork`, Opus 5.5, effort `high`; không commit. Ghi chú diễn giả `lec02-s01-07` dẫn hai tên trang không còn trong deck 01 ("Tính đúng của thuật toán", "Chuẩn bị cho Bài 02"): sửa thành các trang hiện hành "Các tiêu chí đánh giá", "Tính đúng: khởi tạo, duy trì, kết thúc" và "Nguồn và tài liệu đọc". Mặt trang không đổi. Deck 01 trang "Nguồn và tài liệu đọc" nay ghi "tính kết hợp và giao hoán của phép cộng", khớp dòng Nhắc lại của `lec02-s01-07`. Kiểm: Playwright cổng 8771 ở 1600×900 và 390×844 trên toàn deck 02: 0 lỗi, 0 `.katex-error`; `git diff --check` sạch.

## Ghi chú bài giảng và tệp bài tập theo chuẩn 2026-11 (đợt B2, 2026-11-11)

Căn cứ: `prompt_fix_lecture_notes.md` (đợt B2: Bài 02 chưa có ghi chú); `AGENTS.md` §"Tiêu chuẩn giáo trình cho ghi chú bài giảng", §"Cấu trúc bắt buộc" 1–10; mục "The author's voice" của `../CLAUDE.md`. Điều phối viên: Claude Opus 5.5, effort high, không soạn hay rà. Nguồn: MMDS 3e Chương 2 (`sources/textbooks/mmds-3e-ch02-mapreduce.pdf`; trang in = trang PDF + 19), §1.3.6; trang chiếu MMDS Chương 2; Stanford CS246 `01-intro.pdf`; `examples/lec-02/hadoop-compose/`.

### Tác tử (lấy từ lời gọi công cụ)

| Vai trò | Loại | Mô hình | Effort | Ghi |
|---|---|---|---|---|
| Lập kế hoạch chương | general-purpose | opus | high | không |
| Soạn, sau đó biên tập hai vòng (SendMessage) | general-purpose | opus | high | ghi chú, `exercises.md`, `img/lec-02/note-*.svg` và bộ sinh trong `tools/`, `outline.md`, `storyboard.md` |
| Rà vai sinh viên năm hai | general-purpose | opus | high | không |
| Rà chuyên gia miền | general-purpose | opus | high | không |
| Rà độ chính xác (ba lượt) | general-purpose | opus | high | không |
| Rà sư phạm, `no-ai-slop` Detect | general-purpose | opus | high | không |
| Rà mạch và liên kết (ba lượt) | general-purpose | opus | high | không |

### Quyết định của điều phối viên trên kế hoạch

- Chỉ dùng số liệu có trong `sources/`: số liệu Google 2004/2005/1998 của deck thay bằng trang chiếu MMDS tr.4; không dẫn IIR, Cornell CS5220; tài liệu Apache chỉ cho lệnh thực hành.
- Hệ thống thực thi, chịu lỗi, luồng công việc và Spark là phần đọc thêm thu gọn (`<!-- note-collapsed -->`), như Bài 01; mục thực hành Hadoop là Mục 5; Mục 5 không dùng kết quả của phần đọc thêm.
- Bài tập chỉ từ MMDS Chương 2: ghi chú 02.1–02.4 (2.2.1, 2.3.6, 2.5.1(a)(c), 2.4.1); `exercises.md` 02.5–02.8 (2.3.2, 2.3.1(a), (b), (c)(d)); bài trên lớp của deck: 2.3.1(a), (b), (d). Bỏ 2.3.3, 2.3.4 (túi, đại số quan hệ). Mục tiêu chạy Hadoop và mục tiêu chi phí không có bài sách trong tệp bài tập ("—").
- Mục 3.1 trình bày ma trận vuông $q\times q$ như MMDS để Bài tập 02.5 (MMDS 2.3.2) làm phần tổng quát $p\times q$.
- Bài tập 02.1 giữ đề MMDS; giả thiết Zipf (MMDS §1.3.6) đặt trong lời giải. Bài tập 02.2 bỏ câu (b) tự thêm. Bài tập 02.4: mô hình hỏng "mỗi giây của tổng thời gian thực thi, kể cả giây khởi động lại" ghi trong đề; cách đọc kia nêu bằng một câu điều kiện.
- Bỏ ứng dụng côsin (không còn nguồn được phép). Bảng tương ứng ký hiệu với deck chuyển sang `outline.md`.
- Tiêu đề ghi chú "Mô hình tính toán MapReduce" (theo bìa deck).

### Phát hiện và quyết định

| mức độ | vị trí | vấn đề | quyết định |
|---|---|---|---|
| nghiêm trọng | phần đọc thêm, Spark | "Spark giữ tính chặn" trái MMDS tr.46–47 | chấp nhận: luồng phi chu trình giữ tính chặn; Spark phục hồi bằng dòng dõi |
| nghiêm trọng | mở chương, đầu Mục 5–6 cũ | "Mục 6 chỉ dùng Mục 2" sai; Mục 6 dẫn Ví dụ 02.20 | chấp nhận: một câu "Mục 5 không dùng kết quả nào của phần đọc thêm"; bỏ dẫn |
| nghiêm trọng | `exercises.md` | thiếu `## Thực hành` cho mục tiêu chạy Hadoop | bác bỏ: bài tập chỉ lấy từ giáo trình (quyết định tác giả 2026-11-11); thực hành ở Mục 5 và `examples/lec-02/` |
| trung bình | Bài tập 02.3(c) | COUNT với Combine theo Mệnh đề 02.15 | chấp nhận: Map phát $(a,1)$, $\oplus=+$; phản ví dụ $[5,7]$ |
| trung bình | Định nghĩa 02.24 | $\phi(s,0)$ không xác định | chấp nhận: $E=\mathbb R\times\mathbb N_{\ge1}$ |
| trung bình | phần đọc thêm | câu phủ định về tiến trình điều phối trái MMDS tr.25, 27 | chấp nhận |
| trung bình | Định nghĩa 02.3 | nút chủ là "tệp nhỏ"; bản sao "các tủ khác nhau" trái hình | chấp nhận: nút giữ siêu dữ liệu (CS246 tr.35); không đặt mọi bản sao trong một tủ |
| trung bình | ký hiệu | $B$, $O$, $R_i$, $c/\kappa$, "khối", "công việc", "nút chủ" nhiều nghĩa | chấp nhận: đổi chữ, "khối con", $W_P$ là tổng khối lượng tính toán |
| trung bình | Bài 03 | "Bài 03 dùng Thuật toán 02.18" nói quá | chấp nhận: dạng chia khối, Reduce có hàm hoàn tất |
| trung bình | Bài tập 02.1(b), vòng 1 | ngưỡng $r=10\,000$ suy từ cận trên cho chiều "đáng kể" | chấp nhận: ba trường hợp theo cận dưới/cận trên |
| trung bình | ranh giới mục, chủ ngữ là văn bản, tóm tắt 10 câu, phản ví dụ thiếu, "Trong thực hành", bảng chi phí 02.18 và 02.25, Tình huống 02.2 so sánh không có căn cứ | chấp nhận |
| nhẹ | khoảng 60 mục của năm báo cáo | trích trang, quy ước đếm phép cộng, MiB, README (bỏ "SUCCEEDED"; ba dòng kết quả là kết quả mong đợi), … | chấp nhận |
| — | nối lại công thức đã ngắt dòng | bác bỏ: tràn khung ở 390 px |
| — | cho $D=10^6$ trong đề 02.1; thêm văn bản tự dựng cho Tình huống 02.2; ví dụ hai quy ước xếp ngược | bác bỏ: đổi đề sách hoặc dữ kiện không có nguồn |

Dữ kiện tự dựng để tính tay (không ghi trong ghi chú): dãy $2,4,9$ (và $1,3,5$); hai văn bản "mèo chó mèo", "chó chim"; ma trận $4\times4$ với $y=(9,8,9,11)$; $O=5$ MB; danh sách từ bỏ qua {chim}; phản ví dụ $(24,4)$, $[5,7]$, (mèo, 2)/(mèo, 4); kiểm tra lại Bài tập 02.4 với $J=100$, $t_0=10$, $\rho=0{,}001$. Các số giờ, MB, MB/s và 16 byte mỗi cặp lấy theo deck. Bộ đếm Hadoop 5/4/3 lấy từ `examples/lec-02/hadoop-compose/README.md`.

Sai khác với deck (không sửa deck trong đợt này): ký hiệu $B_j$, $I$, $p$, $V$, $(S,C)$, $t_m$, $O_t$; hình `cost-07.svg` ghi $V$; `sys-03`/`sys-09` ghi khối B₁ cạnh máy B; ghi chú diễn giả deck dẫn IIR, Cornell; deck không có Spark; deck đặt hệ thống thực thi trong phần giảng. Chi tiết trong `outline.md`.

### Kết quả kiểm tra

- Độ dài: ghi chú 29 191 âm tiết; `exercises.md` 2 138.
- Khối: bộ đếm chung 02.1–02.46; Ví dụ 02.1–02.23; Tình huống 02.1–02.3; Bài tập 02.1–02.8; mọi dẫn "X 02.k", "X 01.k" trỏ tới khối có thật.
- Grep mẫu cấm: 0; `git diff --check` sạch.
- Trình duyệt (`http.server`, Playwright Chromium): ghi chú và `exercises.md` ở 1600×900, 390×844: 0 lỗi console, 0 request hỏng, 0 `.katex-error`, trang không cuộn ngang (15 hình rộng trong khung cuộn riêng); phần đọc thêm thu gọn mặc định, mở khi bấm liên kết mục lục và khi in.

Kiểm lại cuối (độ chính xác, mạch): chấp nhận; năm điểm nhẹ cuối đã sửa (luật lũy thừa $\beta\,\xi^{-\nu}$, câu áp Bổ đề 02.2 trong lời giải 02.2, $H$ bằng đúng cận ở Tình huống 02.2, câu dẫn Mục 1.2, trường hợp thứ hai của Bài tập 02.1(b)). Chỉ mục: Bài 2 có liên kết ghi chú và bài tập. Ghi chú Bài 01 (Tóm tắt, Đọc tiếp) trỏ sang ghi chú Bài 02.


## Rà soát deck theo nguyên tắc deck mới và đối chiếu ghi chú bài giảng (2026-11-13)

**Bối cảnh.** Yêu cầu người dùng (2026-11-13): kiểm tra các deck 01–10 xem deck nào chưa tuân thủ các nguyên tắc của deck mới và chưa khớp với ghi chú bài giảng, ghi bảng phát hiện đầy đủ vào `review-log.md` của từng bài, thời điểm phát hiện là ngày 2026-11-13. Đợt này chỉ đọc: deck, ghi chú và `exercises.md` không đổi (HEAD `45ddcf9`; md5 deck `0458043b`, ghi chú `51d6f535`, `exercises.md` `4bd4edaf`, trùng nhau lúc bắt đầu và lúc kết thúc lượt rà).

**Căn cứ.** `AGENTS.md` dòng 1–190 và 381–650; `slide_authoring_standard.md`; `CLAUDE.md` của học phần ("Course-specific rules", "Writing", "Deck structure and content"); `../CLAUDE.md` ("Writing course content", "The author's voice", gồm các luật 2026-11-04 và 2026-11-09); quy ước tác giả 2026-10-28/29 (`planning/lec-08/review-log.md` mục "Trang bài toán đầu mạch", `planning/lec-08/danh-gia-giang-day.md` "Định hướng chung"); quy ước của deck làm lại từ ghi chú (Bài 09 ngày 2026-11-04, Bài 10 ngày 2026-11-08): deck là bản tóm lược của ghi chú, ký hiệu theo bảng ký hiệu của ghi chú, mục tiêu khớp ghi chú, trang bài toán có hình sau mỗi trang tiêu đề mạch, chứng minh tách trang, mỗi bài recitation có trang "Lời giải:", dẫn chiếu khối ghi chú và bài tập trỏ đúng khối hiện tại.

**Tác tử (theo lời gọi công cụ).** Vai trò: rà soát chỉ đọc (quy tắc deck mới và đối chiếu ghi chú), một tác tử riêng cho Bài 02; loại `general-purpose`, mô hình `opus` (Opus 5.5), effort `high`; `no-ai-slop` chế độ Detect. Không ghi tệp trong kho, không commit. Mười tác tử của mười bài chạy song song (đều chỉ đọc). Điều phối viên: phiên Opus 5.5.

**Quét cơ học của điều phối viên** (Playwright, 1600×900 và 390×844, máy chủ tĩnh cục bộ): 93 trang, 7 section ngoài; trang tiêu đề mạch `mach-2…7` mở đúng `#/2…7`; 0 lỗi console/trang, 0 request hỏng, 0 `.katex-error`, 0 `fragment`; mã nguồn không có `<style>`, `style=""`, `.dense`; dẫn chiếu `02.k` của deck so với khối hiện có của ghi chú và `exercises.md` (đều tồn tại; loại khối và nội dung do tác tử kiểm). Các cờ quét được tác tử kiểm lại; cờ giả ghi ở mục "Đã kiểm" bên dưới.

**Điều phối viên kiểm lại trên tệp gốc:** Ví dụ 02.1 (note:84, 400 TB) không có trên deck; số liệu Google 1998 vẫn còn trên deck dù review-log:444 đã quyết thay; Bổ đề 02.2 (note:158), Hệ quả 02.32 (note:1136) không có trang. Đúng như báo cáo.

**Quyết định của điều phối viên:** **chấp nhận** báo cáo làm bảng phát hiện của bài. Mọi phát hiện ở trạng thái **mở**; deck chưa được sửa. Cột "phát hiện" ghi thời điểm phát hiện.

**Kết luận:** cần sửa. Deck soạn ngày 2026-10-14, trước khi viết ghi chú (2026-11-11), nên lệch ghi chú trên diện rộng: tình huống mở bài dùng số liệu Google ngoài ghi chú thay cho Ví dụ 02.1 (400 TB, 132 ngày); thiếu các kết quả cốt lõi Bổ đề 02.2, Mệnh đề 02.15 (dạng có $\phi$, có chứng minh), Mệnh đề 02.31, Hệ quả 02.32 và Mệnh đề 02.35; ký hiệu và thuật ngữ khác bảng ký hiệu của ghi chú; thiếu trang bài toán có hình sau tiêu đề mạch; trang recitation không có trang "Lời giải:"; khoảng 30 ghi chú diễn giả có câu xuất xứ hoặc câu rào đón.

**Số phát hiện:** chặn bàn giao 0 · nghiêm trọng 2 · trung bình 15 · nhẹ 15.

Quy ước dẫn: `html:` là dòng của deck, `note:` là dòng của `lecture-note.md`, `ex:` là dòng của `exercises.md`, `storyboard:`/`review-log:`/`outline:` là dòng của tệp tương ứng trong `planning/lec-02/`.

| mức độ | trang chiếu | vấn đề | bằng chứng | đề xuất sửa | phát hiện |
|---|---|---|---|---|---|
| nghiêm trọng | lec02-s01-03, lec02-s01-09, lec02-s07-01 | **Lệch ghi chú:** tình huống mở bài cốt lõi của ghi chú (Ví dụ 02.1) không có trang. **Quy tắc:** động lực phải dùng số liệu có nguồn của ghi chú; tình huống mở bài phải được thu hồi bằng số ở mạch kết luận; không đưa số liệu hay nguồn ngoài ghi chú. | Deck: "Quy mô dữ liệu Google, 1998–2005." và bảng "hơn 8 tỷ trang (2004) / 450 GB nhật ký nén (2005) / 24 triệu trang, hơn 259 triệu liên kết (1998)" (html:65–71), nguồn Google 2004, Pike 2005, Brin–Page 1998 (html:75). Ghi chú: "Kho có hơn 20 tỷ trang web, mỗi trang khoảng 20 KB; một máy đọc đĩa với tốc độ 30–35 MB/s" → 400 TB, ≈132 ngày; 1000 máy ≈3,2 giờ (note:84–101). Điều phối viên đã quyết thay số liệu Google bằng trang chiếu MMDS tr.4 (review-log:444). s01-09 chỉ ghi "Nhu cầu: đếm từ trên kho nằm ở nhiều máy." (html:54), không có dữ liệu, giới hạn và số. Ghi chú diễn giả s07-01: "Quy mô lịch sử của Google ở mạch 1 không được tính lại vì bài không có mô hình chi phí cho kho đó." (html:1125). | Thay s01-03 bằng "Ví dụ: đọc kho web trên một máy": dữ kiện 20 tỷ trang × 20 KB = 400 TB, 35 MB/s; "Tính thời gian đọc trên 1 máy và trên 1000 máy"; hai dòng ≈132 ngày, ≈3,2 giờ; nguồn trang chiếu MMDS tr.4 trong ghi chú diễn giả. s01-09: "Nhu cầu: đếm từ trên kho 400 TB; một máy đọc 35 MB/s mất khoảng 132 ngày." s07-01: thêm một dòng thu hồi "Kho 400 TB: 1000 máy đọc phần tại chỗ trong khoảng 3,2 giờ, thay cho 132 ngày." Bỏ số liệu Google và ba nguồn của chúng khỏi mặt trang, ghi chú diễn giả và s07-08. | 2026-11-13 |
| nghiêm trọng | lec02-s01-05, lec02-s02-11, lec02-s04-04, lec02-s04-08, lec02-s02-04 | **Lệch ghi chú:** các kết quả đánh số cốt lõi của ghi chú không có trang phục vụ, hoặc chỉ có phát biểu hẹp hơn. | (1) Bổ đề 02.2, gồm phát biểu (a)–(c) và các phản ví dụ phép trừ, "lấy phần tử đầu", $\mathrm{tb}(x,y)$, bản sao $a_1$ cho 26 (note:158–209). s01-05 chỉ có hai thẻ "Giao hoán / Đổi thứ tự các số", "Kết hợp / Đổi cách nhóm" và một dòng Kết luận (html:97–101). (2) Mệnh đề 02.15 với hàm hoàn tất $\phi$, điều kiện "Combine phát đúng một cặp $(k,\bigoplus L)$" và chứng minh bằng bất biến (note:534–577). s02-11 chỉ ghi "Giả thiết: phép gộp kết hợp, giao hoán; giữ khóa, kiểu giá trị." (html:355). Ghi chú diễn giả tự giới hạn điều kiện: "điều kiện đủ khi Combine dùng cùng phép gộp với Reduce" (html:357), trong khi Combine của trung bình khác Reduce (html:596–597). (3) Mệnh đề 02.31 và Hệ quả 02.32 ($T_P\ge(2\sqrt n-2)\tau$, nhỏ nhất ở $P=\sqrt n$; bảng $15\tau,8\tau,6\tau,8\tau,15\tau$; note:1113–1154): công thức chỉ nằm trong ghi chú diễn giả s04-04 (html:730); deck không có `\sqrt`. (4) Mệnh đề 02.35 (a)–(c) về $H$ khi có và không có Combine (note:1216–1236): s04-08 chỉ có ví dụ số (html:784–792). (5) Nhận xét 02.13 về lệch tải (note:488–496): không có trên mặt trang nào. | (1) Thêm trang "Bổ đề: gộp không phụ thuộc thứ tự và cách nhóm" (Giả thiết, Kết luận (c), "(Bổ đề 02.2)") và một trang phản ví dụ gồm ba dòng (trừ; lấy phần tử đầu; trung bình hai số $6\ne4{,}25$). (2) s02-11 nêu đủ ba giả thiết của Mệnh đề 02.15, trong đó có "Reduce là $\phi(\bigoplus L)$"; thêm trang "Chứng minh: Combine giữ nguyên kết quả" với bất biến $\bigoplus M_k=\bigoplus L_k$. (3) Sau s04-04, thêm trang "Mệnh đề: thời gian cộng một dãy trên $P$ máy" có công thức $T_P=(n/P-1)\tau+(P-1)\tau$, hệ quả $P=\sqrt n$ và dòng bảng $n=16$. (4) s04-08 thêm dòng phát biểu "$H=\sum_i\ell_i$ khi không Combine; $H=\sum_j\lvert\mathcal W(X_j)\rvert$ khi Combine gọi một lần mỗi khóa (Mệnh đề 02.35)". (5) Thêm lệch tải vào s02-04 hoặc vào một trang riêng sau s02-13. | 2026-11-13 |
| trung bình | lec02-s02-01, lec02-s02-02, lec02-s03-02, lec02-s04-01, lec02-s06-01 | **Quy tắc:** quy ước tác giả 2026-10-29 yêu cầu ngay sau mỗi trang tiêu đề mạch một trang bài toán có hình minh họa. Trang vấn đề phải mở bằng "Nhu cầu:" kèm 1–3 ví dụ dẫn nhập có số. **Lệch ghi chú:** ví dụ dẫn nhập của các mục không lên deck. | Mạch 2: ngay sau tiêu đề là s02-01 "Bốn cơ chế của MapReduce" (html:131), một trang khả năng; trang bài toán s02-02 đứng sau, dòng "Nhu cầu: kho vượt bộ nhớ một máy; …" không có số (html:156), trong khi ghi chú mở Mục 2 bằng hai văn bản "mèo chó mèo", "chó chim" (note:246, Ví dụ 02.3 note:252–260). Mạch 3: s03-02 chỉ có chữ và công thức, không hình (html:383–388); ghi chú mở bằng PageRank với ma trận $10^{12}$ (note:640). Mạch 4: s04-01 là ba biểu tượng W, T_P, V (html:646–662); ghi chú mở bằng "Cộng 16 số trên một máy cần 15 phép cộng…" (note:1006). Mạch 6: s06-01 là bảng mục đích (html:971), không hình. | Mạch 2: đưa s02-02 lên ngay sau s02-00, thay hình chồng văn bản bằng hình hai văn bản và câu "chó có ở cả hai máy; không máy nào tự tính được 2" (note:246); chuyển s02-01 xuống sau. Mạch 3: s03-02 thêm hình hàng $i$ của $A$ nhân $v$ và dòng "Nhu cầu: PageRank lặp $y=Av$ với số chiều cỡ $10^{12}$" (note:640). Mạch 4: trang bài toán "Cộng 16 số trên một máy và trên bốn máy" có hình hai lịch, đặt câu hỏi số phép cộng và thời gian. Mạch 6: đặt hình cụm `lab-cluster.svg` cùng kết quả mong đợi chim 1, chó 2, mèo 2 lên trang đầu mạch. | 2026-11-13 |
| trung bình | toàn deck (lec02-s01-05, s02-02, s02-03, s02-06, s02-08, s02-09, s02-10, s03-05, s03-13, s03-14, s04-03, s04-06, s04-07, s05-04, s05-03, s05-09, s07-07) | **Lệch ghi chú:** ký hiệu khác bảng ký hiệu của ghi chú (note:35–60). | Phần đầu vào $B_1,\ldots,B_m$ (html:309, 321) so với $X_j$; dãy trung gian $I$ (html:298, 324) so với $Z$; hàm phân phối $p$ (html:300, 318) so với $h$, hình `sys-04.svg` ghi $f$ (html:882), còn ghi chú diễn giả s02-08 dùng $h$ cho hàm băm "$p(k)=h(k)\bmod r$" (html:303); cặp $(k,v)$ (html:323) so với $(k,x)$; tập từ $V$, $W_i$ (html:160, 473) so với $\mathcal W$, $\mathcal W_i$; số từ $m_i$ (html:183, 209) so với $\ell_i$; $q_w$ (html:209); tập dãy $A^*$ (html:279) so với $\Omega^*$; $\oplus:D\times D\to D$ (html:103) so với $E$; trạng thái $(s,c)$, $(S,C)$ (html:582, 591, 1111) so với $(s,\kappa)$, $(s^\ast,\kappa^\ast)$; tải máy $t_m$ (html:714–715, 1100) so với $t_u$; đầu ra tác vụ $O_t$, chỉ số $t$ (html:320–328) so với $Y_z$, $z$; khối ma trận $B_{11}$ (html:441) so với $A_{11}$ "khối con"; lượng truyền $V$, thời gian $T$ (html:746, 765, 775) so với $Q$, $T_{\text{truyền}}$; $W$ (html:651) so với $W_P$; nhãn "B₁" cạnh máy B trong `sys-03.svg`, `sys-09.svg` (html:873, 919). outline:266 đã liệt kê các sai khác này nhưng deck chưa sửa. | Đổi toàn deck và các SVG sang ký hiệu của ghi chú: $X_j$, $Z$, $h$, $(k,x)$, $\mathcal W$, $\ell_i$, $\Omega^*$, $E$, $(s,\kappa)$, $(s^\ast,\kappa^\ast)$, $t_u$, $Y_z$, $A_{11}$, $Q$, $T_{\text{truyền}}$, $W_P$. Sửa nhãn `sys-04.svg` thành $h$, `cost-07.svg` thành $Q$, và đổi tên khối B₁ trong `sys-03`/`sys-09` (ví dụ thành $X_1$). | 2026-11-13 |
| trung bình | lec02-s01-07, lec02-s02-08, lec02-s03-02, lec02-s04-01, lec02-s04-05, lec02-s03-14 | **Quy tắc:** mỗi ký hiệu chỉ có một nghĩa (workspace CLAUDE.md, "one meaning per term and symbol"). **Lệch ghi chú:** ghi chú giữ một nghĩa cho mỗi chữ trong cả chương (note:33). Deck có nhiều chữ hai nghĩa và mặt trang tự mâu thuẫn. | "Ký hiệu: … chữ trùng chỉ có nghĩa trong mạch dùng." (html:31); ghi chú diễn giả s01-07 liệt kê chín chữ hai nghĩa: $p$, $C$, $V$, $I$, $B$, $n$, $S$, $m$, A–D (html:33). $p$ là hàm phân phối (html:300) và cũng là số hàng ma trận (html:384); mặt trang s04-01 ghi "$p$ vẫn là số hàng ma trận" (html:662). $C$ là tổng số lượng (html:591) và chi phí (html:735); $V$ là tập từ (html:160) và lượng truyền (html:746); $I$ là dãy trung gian (html:298) và tổng đầu vào Map (html:736); $m$ là số tác vụ Map (html:307) và chỉ số máy (html:714); $D$ là miền của $\oplus$ (html:103) và số từ phân biệt (html:475). | Áp bảng ký hiệu của ghi chú; khi đó các chữ hai nghĩa biến mất. Sửa dòng "Ký hiệu:" của s01-07 theo bảng ký hiệu: "$n$ số bản ghi; $d_i$, $\ell_i$; $m$, $r$ số tác vụ Map, Reduce; $h$ hàm phân phối; $P$ số máy". Rút ghi chú diễn giả s01-07 còn phần giải thích ba điều nhắc lại. | 2026-11-13 |
| trung bình | lec02-s04-05, lec02-s07-07, lec02-s04-00, lec02-s04-01, lec02-s04-12, lec02-s01-08, các trang ma trận, lec02-s03-05, lec02-s06-00 | **Lệch ghi chú:** thuật ngữ khác tên đã định nghĩa trong ghi chú. | "Chi phí: tổng đầu vào tác vụ" (html:733), "Chi phí đầu vào" (html:1099), trong khi Định nghĩa 02.33 là "Chi phí truyền thông (communication cost)" (note:1175–1182); deck chỉ nhắc tên này trong ghi chú diễn giả (html:742). "Tổng công việc" (html:641, 706), "W: tổng phép toán" (html:651), "Tính công việc" (html:41), trong khi ghi chú dùng "tổng khối lượng tính toán $W_P$" (note:1013, review-log:461). "véc tơ" ở mọi trang ma trận (html:383, 416, 426) và "vector" trong aria-label (html:397), trong khi ghi chú viết "véc-tơ". "ma trận 4×4 chia bốn khối" (html:440), ghi chú viết "khối con" (note:694). "cụm thật" (html:963), ghi chú viết "cụm sáu container trên một máy" (note:1621). | Tiêu đề s04-05: "Chi phí truyền thông", dòng đầu "chi phí truyền thông (communication cost) $C=I+H$"; s07-07: "Chi phí truyền thông". Đổi "tổng công việc" thành "tổng khối lượng tính toán $W_P$". Đổi "véc tơ"/"vector" thành "véc-tơ", "khối" của ma trận thành "khối con". Lead của s06-00: "Muốn chạy đếm từ trên một cụm Hadoop sáu container, phải …". | 2026-11-13 |
| trung bình | lec02-s03-02, lec02-s03-06, lec02-s03-06a, lec02-s03-05, lec02-s07-02 | **Lệch ghi chú:** đặc tả bài toán khác Định nghĩa 02.17. Ghi chú dùng ma trận vuông $q\times q$ như MMDS; phần $p\times q$ là Bài tập 02.5. | "$A\in\mathbb{R}^{p\times q}$, $v\in\mathbb{R}^q$" và "$pq$ bản ghi" (html:384–387); "Với mọi hàng $1\leq i\leq p$" (html:461); ghi chú diễn giả s03-05 viết "đặc tả tổng quát vẫn là ma trận $p\times q$, không đòi vuông" (html:457). Ghi chú: "Ma trận vuông $A=(a_{ij})\in\mathbb R^{q\times q}$" (note:643); quyết định tại review-log:448; tổng quát hóa ở ex:18–38. | Viết lại s03-02, s03-06 theo $q\times q$, đầu ra $q$ cặp, mệnh đề "(Mệnh đề 02.19)". Ghi chú diễn giả trỏ "ma trận chữ nhật: Bài tập 02.5". Thêm bảng chi phí của Thuật toán 02.18 ($mq$, $q^2$, $q(q-1)$; note:673–681). | 2026-11-13 |
| trung bình | lec02-s03-06a, lec02-s03-11a, lec02-s04-06, lec02-s04-10, lec02-s05-02, lec02-s05-02a, lec02-s01-06, lec02-s01-04, lec02-s07-08 và các ghi chú diễn giả dẫn Dean–Ghemawat | **Lệch ghi chú:** nội dung, ứng dụng và nguồn không có trong ghi chú. **Quy tắc:** "không ví dụ, số, khẳng định hay nguồn ngoài ghi chú". | Ứng dụng côsin s03-06a, nguồn IIR §6.3 (html:391–413); ghi chú đã bỏ ứng dụng này: "Bỏ ứng dụng côsin (không còn nguồn được phép)" (review-log:449). Cornell CS5220 cho mô hình $\lambda+V/B$ và mức tăng tốc (html:767, 816, 1103), trong khi ghi chú có Định nghĩa 02.37, 02.39 không dẫn Cornell. InputFormat/InputSplit/RecordReader (html:857, 860). Trang HDFS Apache dùng cho nội dung lý thuyết (html:117, 868). Dean–Ghemawat ở html:85, 151, 231, 282, 294, 303, 331, 339, 357, 875, 882, 897, 914–955. s07-08 liệt kê Dean–Ghemawat, IIR, Cornell, Apache (html:1142–1143) nhưng không có trang chiếu MMDS và CS246, hai nguồn ghi chú dùng (note:1825–1826). | Bỏ s03-06a; nếu cần một ứng dụng, dùng PageRank (note:640, "Trong thực hành" của Nhận xét 02.20). s03-11a giữ nội dung (khớp note:845) nhưng bỏ dẫn IIR. Đổi nguồn của s04-06 và s04-10 sang Định nghĩa 02.37, 02.39. Bỏ tên lớp API Hadoop khỏi s05-02. Dẫn MMDS/CS246 theo đúng trang mà ghi chú dùng. Sửa danh sách nguồn ở s07-08 cho khớp mục tài liệu tham khảo của ghi chú. | 2026-11-13 |
| trung bình | lec02-s01-08 | **Lệch ghi chú:** mục tiêu học tập khác sáu mục tiêu của ghi chú. | Deck có 5 mục: "Viết Map, Reduce cho bài đếm từ; chạy tay qua pha nhóm theo khóa." (html:38), "Nêu điều kiện để Combine giữ nguyên kết quả; chỉ ra một phép gộp không thỏa." (html:39), "Tính công việc, thời gian các pha, lượng truyền và mức tăng tốc." (html:41). Ghi chú (note:11–16) thêm: đặc tả hàm phân phối và chứng minh một công việc trả đúng; chứng minh điều kiện Combine bằng tính kết hợp, giao hoán và phản ví dụ trung bình trực tiếp; chi phí truyền thông $C=I+H$, thời gian truyền, quan hệ $I+H$ với $I+2H+O$; mục tiêu 5 (Đọc thêm). | Chép sáu mục tiêu của ghi chú ở dạng rút gọn, mục 5 có nhãn "Đọc thêm" (≤ 80 âm tiết). Mỗi mục tiêu phải có trang phục vụ; xem phát hiện về Mệnh đề 02.15, 02.35. | 2026-11-13 |
| trung bình | lec02-s01-07 | **Quy tắc:** trang "Tiên quyết và quy ước" phải nhắc lại các kết quả của bài trước mà bài dùng lại. **Lệch ghi chú:** thiếu các tiên quyết mà ghi chú dùng. | Deck có ba dòng "Nhắc lại:" (html:28–30). Ghi chú dùng thêm khối và lượt quét (Định nghĩa 01.4, Mệnh đề 01.5), hàm băm (Định nghĩa 01.8; cơ sở của hàm phân phối, note:325), nhiều máy và máy hỏng (Nhận xét 01.3), chi phí truyền thông theo CS246 (note:22–29). | Thay bằng ba dòng gọn: "Nhắc lại: hàm băm đưa mọi bản ghi cùng khóa vào cùng thùng (Định nghĩa 01.8)."; "Nhắc lại: một triệu máy thì mỗi ngày hỏng khoảng 1000 máy; chạy lại không được đếm trùng (Nhận xét 01.3)."; "Nhắc lại: phép toán, đọc ghi, truyền mạng là các đại lượng riêng (Định nghĩa 01.13)." | 2026-11-13 |
| trung bình | lec02-s02-03 … lec02-s02-13; lec02-s03-04, s03-09, s03-14 | **Quy tắc:** cụm thuật toán phải đi theo thứ tự: giới hạn có số → ý tưởng "tương tự … nhưng khác ở …" → chạy tay → Đầu vào/Đầu ra → giả mã → tính đúng → câu chi phí rồi bảng đếm. "Không mở thuật toán bằng giả mã." **Lệch ghi chú:** thứ tự khái niệm khác ghi chú, và thiếu bảng chi phí. | Mạch 2 trên deck: s02-03 Thuật toán (html:186) → s02-05 vết chạy (html:234) → s02-06–08 định nghĩa (html:275–303) → s02-10, s02-13. Thứ tự trong ghi chú: Định nghĩa 02.5 → 02.6–02.8 → Ví dụ 02.4 → Thuật toán 02.9 → 02.10 → Mệnh đề 02.11 (note:262–454). Quyết định cũ "Giữ giả mã trước vết chạy theo chỉ dẫn trước của giảng viên (quyết định 3)" (storyboard:651) trái quy tắc hiện hành và trái thứ tự ghi chú. s03-04, s03-09, s03-14 không có câu chi phí và bảng đếm; ghi chú có bảng cho Thuật toán 02.18 (note:673–681), 02.25 (note:916–924) và câu chi phí cho 02.22 (note:795), 02.9 (note:366). | Đưa thứ tự mạch 2 theo ghi chú: s02-02 → s02-06, s02-07, s02-08 → s02-05 → s02-03 → s02-09, s02-10 → s02-13; ghi rõ trong storyboard rằng quyết định 3 được thay theo quy tắc mới. Mỗi thuật toán của mạch 3 thêm một trang "Chi phí: …" (Mô hình, bảng Bước, Số lần, Chi phí mỗi lần, Đóng góp) lấy từ ghi chú. Đưa bước tính tay "bản ghi $(2,3,2)$ → $(2,6)$" (đang ở html:445) lên trước s03-04, như note:655. | 2026-11-13 |
| trung bình | lec02-s07-04, lec02-s07-05, lec02-s07-06, lec02-s07-09 | **Quy tắc:** mỗi bài tập recitation có trang "Lời giải:" riêng cùng tiêu đề; ghi chú diễn giả có hướng dẫn chấm. **Lệch ghi chú:** đề và lời giải khác Bài tập 02.6–02.8 của `exercises.md`. | Lời giải chỉ nằm trong ghi chú diễn giả (html:1161, 1170, 1179); deck không có trang "Lời giải:". Ghi chú diễn giả không có tiêu chí chấm, trong khi s07-09 khẳng định "Lời giải và hướng dẫn chấm nằm trong ghi chú diễn giả của từng bài." (html:1152). Thiết kế khác ex: deck viết "Map quét các phần tử, giữ số lớn nhất $b_j$ rồi yield(*, $b_j$)" và "Map gộp trong khối nên chỉ tạo $m$ cặp" (html:1161); ex:55, 59 viết "Map trên $a_i$ phát $(g,a_i)$", $H=n$ khi không Combine và $H=m$ khi có. Trung bình: ex:81 có lỗi phép chia nguyên ($1,2$ cho 1 thay cho $1{,}5$) và ex:79 có phản ví dụ 3, 9 → 6; deck (html:1170) không có cả hai. Mặt trang đề (html:1156–1159, 1165–1168, 1174–1177) không có các câu (a)(b)(c) của ex:45–47, 67–69, 94. | Mỗi bài thêm một trang "Bài tập: … " với nhãn "Lời giải:", viết theo lời giải của ex (Map theo phần tử, khóa $g$, Combine theo Mệnh đề 02.15). Đề trên mặt trang chép các câu (a)(b)(c) của ex. Ghi chú diễn giả có "Gợi ý:" và tiêu chí chấm, ví dụ "đủ ba hàm: 3 điểm; chứng minh có/không Combine: 4 điểm; tệp rỗng: 1 điểm; đếm $H$: 2 điểm". | 2026-11-13 |
| trung bình | lec02-s07-08 | **Quy tắc:** trang "Nguồn và tài liệu đọc" có dòng liên kết "Ghi chú bài giảng" tới viewer (AGENTS dòng 141; deck 09 làm mẫu). | Deck không có liên kết `material-viewer` nào (grep 0; html:1139–1145). | Thêm `<p><a href="material-viewer.html?doc=materials/lec-02/lecture-note.md&amp;deck=lecture-02-mapreduce-va-ngan-xep-xu-ly-du-lieu-lon.html">Ghi chú bài giảng</a></p>` và liên kết tệp bài tập. | 2026-11-13 |
| trung bình | ghi chú diễn giả của khoảng 30 trang; mặt trang lec02-s04-09, lec02-s07-01, lec02-s01-03 | **Quy tắc** (văn phong tác giả, 2026-11-04 và 2026-11-09): không câu xuất xứ số liệu ("do học phần dựng", "chỉ để minh họa", "không phải số đo"); không rào đón về vị thế của đoạn văn; không từ làm mềm không mang số. | Câu xuất xứ: "Nguồn: ví dụ do học phần dựng" (html:103), "Ví dụ do học phần dựng" (html:272), "ma trận 4×4 và cách chia khối là dữ kiện do học phần dựng" (html:457), "Nguồn: ví dụ số tự chọn theo đặc tả." (html:538, 614), "Ví dụ tự chọn minh họa cách đếm công việc, không phải đo hiệu năng." (html:695), "dữ kiện giả định" (html:717, 730, 842), "Các số 100 và 40 MB chỉ minh họa." (html:742), "cấu hình và con số là ví dụ giả định" (html:778), "16 byte/cặp là quy ước minh họa" (html:794), "Các số 1, 4, 3, 2 giây là dữ kiện giả định, … không phải số đo." (html:805), "đây là dữ kiện minh họa, không phải đo trên cụm máy thực" (html:816), "Ví dụ tệp gồm 2 khối, mỗi khối 3 bản sao chỉ mang tính minh họa." (html:114), "Hình là một cách bố trí minh họa, không phải số liệu hiệu năng." (html:231), "Số bản sao 2 chỉ là minh họa." (html:423), "là công bố lịch sử, không phải phép đo của bài" (html:61), "các thời gian là dữ kiện giả định, không phải số đo" (html:1125), "dữ kiện của mạch chi phí là giả định" (html:1145); trên mặt trang: "Ví dụ giả định, \(P=4\)" (html:799), "Ví dụ giả định bốn pha" (html:1121). Rào đón: "Công thức chỉ mô tả kết quả cần đạt, chưa quy định cách tính." (html:183), "Giả mã là đặc tả logic, không phải trình tự cài đặt." (html:331), "đây là biến thể dùng để dạy, không phải bài tập nguyên văn" (html:477), "không khẳng định hai công việc là cách cài đặt duy nhất; bài dạy phương án hai công việc" (html:509), "không khẳng định tính kết hợp của số float" (html:468, 622), "quy ước đó chưa dùng ở đây" (html:389), "Không khẳng định mọi hệ thống đều lưu trung gian giống nhau." (html:914), "Không dùng kết luận này như mô tả cố định của mọi phiên bản Hadoop" (html:949), "Đây là bối cảnh của nguồn lịch sử, không mô tả cấu hình Google hiện nay." (html:85), "bài không thay số byte cho ba ví dụ của mạch ví dụ" (html:1114). | Xóa mọi câu xuất xứ; ghi xuất xứ vào `review-log.md` (đã có tại review-log:469). Trên mặt trang, đổi "Ví dụ giả định" thành "Giả sử" như ghi chú (note:1159). Thay mỗi câu rào đón bằng nội dung trực tiếp. Ví dụ html:468: "Với số dấu phẩy động, $(0{,}1+0{,}2)+0{,}3\ne0{,}1+(0{,}2+0{,}3)$; Bổ đề 02.2 áp cho số nguyên không tràn." (note:211). | 2026-11-13 |
| trung bình | lec02-s06-10, lec02-s06-12, lec02-s07-03, lec02-s05-04, lec02-s05-08 | **Lệch ghi chú:** các khẳng định không có trong ghi chú hoặc README, hoặc trái định nghĩa của ghi chú. | Mặt trang s06-10 ghi "Trạng thái công việc trên YARN là `SUCCEEDED`" (html:1062); ghi chú diễn giả html:1063 viết "Đây là đầu ra in bởi run-job.sh từ một lần chạy thật" và "một tệp có ba khóa và một tệp rỗng". Đáp án ở html:1081 và 1136 dựa trên SUCCEEDED. README không ghi SUCCEEDED (README:129–134), và ghi chú đã bỏ SUCCEEDED (review-log:466); Ví dụ 02.23 coi ba dòng là "Kết quả mong đợi. Theo README" (note:1686). Ghi chú diễn giả s05-04: "không khẳng định Hadoop tạo đúng $r$ tệp vật lý riêng biệt" (html:882), trái "một tệp trung gian cho mỗi tác vụ Reduce" (note:1403) và "Bốn tệp trung gian, đúng $m\cdot r$" (note:1435). s05-08: "trung gian Map thường nằm ở đĩa cục bộ" (html:914), trong khi ghi chú khẳng định nằm trên đĩa cục bộ (note:1403, 1458). | Bỏ dòng SUCCEEDED ở s06-10; làm lại câu hỏi 3 của s06-12 và câu 4 của s07-03 dựa trên kết quả `part-*` và bộ đếm 5/4/3 (note:1688–1692). Ghi chú diễn giả s05-04: "Mỗi tác vụ Map ghi $r$ tệp trung gian; hai tác vụ Map cho $m\cdot r=4$ tệp." s05-08: bỏ "thường". | 2026-11-13 |
| trung bình | lec02-s01-05 | **Quy tắc:** trang "Ví dụ:" phải có dữ kiện bằng số. **Lệch ghi chú:** Ví dụ 02.2 dùng số cụ thể. | Mặt trang chỉ có ký hiệu: "Tính \(S=a_1+\cdots+a_6\)", "\(s_1=a_1+a_4\)" (html:89–93). Ghi chú: "$a_1,\ldots,a_6=2,4,9,1,3,5$", tổng bộ phận $3,7,14$, gộp $24$ (note:115–127; outline:270 ghi "deck để ký hiệu"). Ghi chú diễn giả dùng $\oplus:D\times D\to D$ (html:103). | Ghi số: "Máy 1: $2+1=3$; Máy 2: $4+3=7$; Máy 3: $9+5=14$; gộp $3+7+14=24$; kiểm tra $2+4+9+1+3+5=24$". Dùng hình `note-cong-sau-so.svg` của ghi chú. | 2026-11-13 |
| trung bình | lec02-s02-13 | **Lệch ghi chú:** giả thiết và phạm vi của Mệnh đề 02.11 khác ghi chú. | Mặt trang: "Giả thiết: hàm xác định, dừng; Reduce không phụ thuộc thứ tự." (html:335). Thiếu hai giả thiết "chia theo vị trí" và "$h$ là một hàm"; chúng chỉ xuất hiện như bước chứng minh (html:337). Ghi chú diễn giả mở phạm vi sang chạy lại: "Các lần chạy lại hoặc tác vụ dự phòng không được tính thêm vì hệ thống chỉ chấp nhận một kết quả cho mỗi tác vụ." (html:339). Ghi chú giới hạn: "Điều kiện áp dụng. Công việc chạy không lỗi, không có tác vụ nào phải chạy lại." (note:439); chạy lại thuộc Mệnh đề 02.43 (phần Đọc thêm). | "Giả thiết: chia theo vị trí; Map, Reduce xác định, dừng; Reduce không phụ thuộc thứ tự; $h$ là một hàm." và thêm "(Mệnh đề 02.11)". Xóa câu về chạy lại trong ghi chú diễn giả, thay bằng "Điều kiện áp dụng: không tác vụ nào chạy lại." | 2026-11-13 |
| nhẹ | lec02-s02-04 | **Lệch ghi chú:** thứ tự khái niệm. Tiến trình điều phối (Master), một khái niệm của phần Đọc thêm (Định nghĩa 02.40), xuất hiện trong mạch chính. | "Tiến trình điều phối (Master) giao tác vụ cho máy rảnh, ưu tiên nơi có dữ liệu." (html:215); Mục 2 của ghi chú không dùng khái niệm này; Định nghĩa 02.40 nằm ở note:1400. | Đổi trang thành "Hàm, tác vụ và máy" theo Nhận xét 02.13 (note:488–495), nói về lệch tải và ba cặp dễ nhầm; chuyển tiến trình điều phối sang s05-07. | 2026-11-13 |
| nhẹ | lec02-s02-04, s02-10, s02-11, s06-01, s06-05, s06-06, s06-12, s01-02 (ghi chú diễn giả) | **Quy tắc:** không câu chỉ đường hay dẫn tới mục khác. **Lệch ghi chú:** số mạch thực hành (6) khác số mục của ghi chú (Mục 5). | "mạch 5 trình bày chi tiết" (html:231), "được phân tích riêng ở mạch 4" (html:331), "ở mạch 3", "ở mạch 4" (html:357), "Mạch 2 xây dựng …, mạch 4 tính …" (html:973), "ở mạch 2" (html:1008), "Ba câu này ôn lại mô hình mạch 2 … mạch 6; các kết quả được đặt cạnh giả thiết ở phần tổng kết." (html:1081); mặt trang s06-01 ghi "mạch 5 là Đọc thêm, không tiên quyết" (html:971). Mạch 6 "Thực hành Hadoop" (html:962) ứng với "## 5. Thực hành Hadoop" (note:1617). | Bỏ các câu chỉ đường; nêu kết quả được kế thừa bằng tên ("hai văn bản đã đếm tay cho chim 1, chó 2, mèo 2"). Giữ số mạch, ghi bảng ánh xạ mạch 6 ↔ Mục 5 trong storyboard. | 2026-11-13 |
| nhẹ | lec02-s01-07, s02-03, s07-06 (> 250); s01-09, s01-03, s01-04, s01-05, s01-06, s02-04, s02-05, s02-06, s02-08, s02-10, s02-11, s03-06a, s03-03, s03-05, s03-11a, s04-04, s04-05, s04-06, s04-07, s04-08, s07-01, s07-02 (> 150, không phải chứng minh hay lời giải); s05-00 (tiêu đề mạch > 100) | **Quy tắc:** ghi chú diễn giả dài 40–150 âm tiết, tối đa khoảng 250 cho chứng minh hoặc lời giải; ghi chú của trang tiêu đề mạch dài 40–100 âm tiết. | density.json: s01-07 266, s02-03 257, s07-06 260; s01-05 248, s04-05 234, s07-02 239, s02-06 226, s01-06 225 …; s05-00 135. | Cắt các câu rào đón và chỉ đường (xem các dòng trên) thì phần lớn trở về ≤ 150. s05-00: bỏ câu "Ba nhiệm vụ của hệ thống: …" (html:853). | 2026-11-13 |
| nhẹ | lec02-s01-03, lec02-s02-01, lec02-s07-01, lec02-s01-05 | **Quy tắc:** câu kết là một kết luận có điều kiện hoặc một con số, không là khẩu hiệu. | "Kết luận: dữ liệu ở nhiều máy, các máy phải cùng xử lý." (html:74); "Kết luận: người lập trình viết hai hàm; hệ thống thực thi." (html:150); "Kết luận: chọn khóa theo đầu ra, giữ đủ thông tin để gộp; truyền là chi phí phải đo." (html:1124); s01-05 có cả "Kết luận:" lẫn "Giả thiết:" sau đó (html:101–102). | s01-03 (sau khi sửa theo Ví dụ 02.1): "Kết luận: với 1000 máy đọc tại chỗ, lượt quét 400 TB còn khoảng 3,2 giờ." s02-01: "Kết luận: mỗi khóa gặp đủ giá trị của nó đúng một lần khi đầu vào chia theo vị trí và $h$ là một hàm." s07-01: "Kết luận: Combine giảm $H$ từ 80 còn 64 byte; mức tăng tốc $2{,}4<4$ do điều phối và truyền." | 2026-11-13 |
| nhẹ | lec02-s02-04, lec02-s04-01, lec02-s04-07 | **Quy tắc:** chữ đậm chỉ dùng cho các nhãn trong danh sách cho phép. | `<strong>cùng từ thì cùng tác vụ Reduce.</strong>` (html:223); `<strong>W</strong>`, `<strong>T<sub>P</sub></strong>`, `<strong>V</strong>` (html:651, 655, 659); `<strong>T</strong> là thời gian …` (html:776). | Bỏ chữ đậm; dùng KaTeX $W_P$, $T_P$, $Q$. | 2026-11-13 |
| nhẹ | lec02-s02-05, s03-05, s03-10, s03-15, s04-04 | **Quy tắc:** trang "Ví dụ:" có dòng "Tính …". | Không có dòng yêu cầu: html:234–270, 440–456, 526–537, 603–613, 720–727. | Thêm một dòng yêu cầu, ví dụ "Tính các nhóm $L_w$ và đầu ra Reduce." (s02-05), "Tính $y=Av$ qua Map, Combine, Reduce." (s03-05), "Tính $D$." (s03-10), "Tính $\mu$." (s03-15), "Tính $T_4$." (s04-04). | 2026-11-13 |
| nhẹ | ghi chú diễn giả lec02-s01-05, s02-03, s02-05, s02-09, s03-02 … s03-17, s04-01, s04-02, s04-06, s04-07, s04-10, s04-11, s07-04 … s07-06 | **Quy tắc:** công thức viết bằng KaTeX, không viết chữ thô; mỗi trang dùng một cách viết. | Chữ thô "a1 và a4" (html:103), "d_i", "c(w) = tổng theo i của c_i(w)", "O(1)" (html:209), "T_P=(n/P−1)τ+(P−1)τ" (html:730), "S_P = T₁/T_P" (html:816), "B₁,…,B_m", "Θ(n)" (html:1161); các trang khác dùng \(…\). | Chuyển sang `\(…\)` thống nhất trong ghi chú diễn giả. | 2026-11-13 |
| nhẹ | lec02-s05-00, lec02-s06-00 | **Quy tắc:** nhãn Đọc thêm/Thực hành phải có trên mọi trang thuộc phần (AGENTS, mục "Phân loại phần lớn"). | Trang tiêu đề mạch 5 và 6 không có `self-study-badge`/`practice-badge` (html:847–853, 960–966); các trang nội dung có nhãn. | Thêm nhãn vào `strand-title-body` (lớp CSS chung), hoặc ghi ngoại lệ "trang tiêu đề mạch không mang nhãn" trong storyboard. | 2026-11-13 |
| nhẹ | lec02-s04-02, lec02-s04-12, lec02-s03-07, lec02-s04-03 | **Lệch ghi chú:** dẫn nguồn MMDS sai mục. | Phép đếm phép cộng của 16 số dẫn "MMDS §2.5.1" (html:695, 706), nhưng §2.5.1 là chi phí truyền thông (note:1184), còn Ví dụ 02.10 và Mệnh đề 02.29 không dẫn MMDS. s03-07 dẫn "MMDS bài tập 2.3.1(d)" cho đếm từ phân biệt (html:477), còn ghi chú dẫn §2.3.5 (note:841). | Bỏ dẫn §2.5.1 ở s04-02 và s04-12; s03-07 dẫn MMDS §2.3.5, tr.36. | 2026-11-13 |
| nhẹ | lec02-s03-07, lec02-s03-09 | **Lệch ghi chú:** miền đầu vào và vai trò của chương trình chính. | "Đầu vào: $n\geq1$ văn bản" (html:473) so với "$n\ge0$" (note:761). Ghi chú diễn giả s03-09 viết "trả 0 khi nhóm rỗng do điều phối khởi tạo" (html:523), trong khi ghi chú giao việc trả 0 cho chương trình chính (note:788); chính ghi chú diễn giả này cũng phân biệt chương trình chính với tiến trình điều phối. | "$n\ge0$"; "chương trình chính trả $D=0$ khi công việc 1 không có cặp đầu ra". | 2026-11-13 |
| nhẹ | lec02-s07-03 | **Quy tắc:** lời giải của "Câu hỏi tự kiểm tra" nêu kết quả đã dùng. | "Kết quả đã dùng: câu 1, các trang hàm Map, Reduce …" (html:1136) dẫn tới trang, không dẫn tới kết quả. | "Câu 1: Định nghĩa 02.6–02.8; câu 2: Mệnh đề 02.15; câu 3: Định nghĩa 02.30, 02.39, Mệnh đề 02.38; câu 4: Ví dụ 02.23." | 2026-11-13 |
| nhẹ | lec02-s06-00 … lec02-s06-12 | **Lệch ghi chú:** thiếu giới hạn của cụm thực hành mà ghi chú nêu. | Ghi chú: "cụm này kiểm được tính đúng nhưng không đo được mức tăng tốc … hay mô phỏng hỏng máy độc lập" (note:1625, 1701); deck chỉ có "không phải hai máy vật lý" trong ghi chú diễn giả (html:980). | Thêm vào s06-02 một dòng "Lưu ý: sáu container dùng chung CPU, RAM của một máy; kiểm được tính đúng, không đo được $S_P$." | 2026-11-13 |
| nhẹ | mạch 5 (Đọc thêm) | **Lệch ghi chú:** tính chặn (Định nghĩa 02.42), Mệnh đề 02.43 và Spark (Định nghĩa 02.45, Ví dụ 02.22) của phần Đọc thêm không có trang. Spark được bỏ có ghi lý do (R2, storyboard:796). | s05-11 chỉ nêu "mỗi tác vụ chỉ một kết quả được chấp nhận" (html:937); ghi chú có "Định nghĩa 02.42 (Tính chặn)" (note:1487) và Mệnh đề 02.43 (note:1493–1513). | Thêm vào s05-11 dòng "Tác vụ Map và Reduce có tính chặn: chỉ giao đầu ra khi đã xong (Định nghĩa 02.42)." Phần Spark giữ theo quyết định R2. | 2026-11-13 |
| nhẹ | lec02-s02-03, lec02-s03-04, lec02-s07-04 … s07-06 | **Lệch ghi chú:** từ khóa giả mã không thống nhất. | s02-03 dùng "phát(w, 1)" (html:193), s03-04 dùng `yield(i, …)`, `sum(L)` (html:432–434), ghi chú diễn giả recitation dùng "yield(*, b_j)" (html:1161); ghi chú dùng "phát" (note:369–378, 684–690). | Dùng "phát" và "tổng các phần tử của L" như ghi chú; đổi khóa "*" thành $g$. | 2026-11-13 |
| nhẹ | ghi chú diễn giả (no-ai-slop Detect) | **Quy tắc:** `no-ai-slop`: câu lặp, nhịp câu máy móc, lời bình về chính bài, liệt kê phủ định, câu tương phản "là X, không phải Y". | Câu lặp nguyên văn: "Phương án hai công việc là cách được dạy, không phải cách duy nhất." lặp ý câu trước trong cùng ghi chú (html:509); "Bộ đếm tính số cặp, không cho biết thời gian chạy giảm." lặp ý câu trước (html:1070). Nhịp máy móc: ba ghi chú cùng mở bằng "Bài tập kiểm việc chọn khóa và trạng thái gộp." (html:1161, 1170, 1179). Lời bình: "Bài toán đếm từ cho thấy các cơ chế này được thực hiện thế nào." (html:151); "Đây là công cụ kiểm chứng từng pha của mô hình đã học." (html:1070); "Đây là ứng dụng dựa trên thuật toán đếm phân biệt và cách biểu diễn tài liệu trong sách IR." (html:497). Liệt kê phủ định: "không có nghĩa mọi dữ liệu đều tránh được truyền mạng … Chống lỗi không có nghĩa máy không hỏng … không hứa tăng tốc tuyến tính" (html:85); "không có nghĩa chịu được mọi lỗi" (html:151). Tương phản: "Bốn pha là pha logic, không phải biên vật lý" (html:314). Từ làm mềm: "Tăng số máy có thể tăng năng lực xử lý" (html:151). | Xóa hai câu lặp. Mở ba ghi chú recitation bằng năng lực riêng của từng bài (khóa chung $g$; trạng thái $(s,\kappa)$; hai công việc). Xóa ba câu lời bình. Viết dạng khẳng định, ví dụ html:85: "Hệ thống phát hiện máy hỏng và chạy lại các tác vụ mất sản phẩm; thời gian còn phụ thuộc phần truyền và phần gộp tuần tự (Hệ quả 02.32)." html:314: "Việc chuyển dữ liệu có thể chồng lên pha Map; mỗi reducer chạy khi nhóm của nó đã đủ." | 2026-11-13 |

### Đã kiểm, không lỗi / bác bỏ cờ quét

- **Cấu trúc:** 93 trang, 7 section ngoài. `mach-2` … `mach-7` mở đúng `#/2` … `#/7`, số và tên trùng trang "Nội dung" (html:48). Bìa có câu luận đề (html:20). Mạch 5 có nhãn "Đọc thêm" trong mục lục và trên mọi trang nội dung; mạch 6 có nhãn "Thực hành" trên mọi trang nội dung. Trang "Câu hỏi tự kiểm tra" mở đúng câu "Câu hỏi: trả lời và nêu kết quả đã dùng." (html:1129). Có ghi công MMDS (html:1141). Câu nối sang Bài 03 khớp note:1830.
- **Tiêu đề mạch:** dòng dẫn 21–22 âm tiết (≤ 25), đúng khuôn "Muốn …, phải …". Từ khóa ≤ 5. Tên mạch khác tiêu đề trang nội dung đầu tiên. Ghi chú 77–84 âm tiết, trừ s05-00 (135, xếp ở mức nhẹ).
- **Mật độ:** các cờ `over60` của scan (s01-08 75, s03-09 67, s04-08 67, s04-11 67, s05-08 64, s05-12 68, s07-07 80, s07-02 80, s07-01 76) đều có trần 80 ghi trong storyboard (storyboard:659, 690, 709, 712, 721, 725 và các hàng 85–87). s04-11 có ngoại lệ dòng (storyboard:753). Không trang nào vượt 80. **Bác bỏ cờ.** Không trang nào có quá 3 công thức hiển thị. Đo bằng Playwright ở khung 1280×720 (`SP/rv02tools/lines.py`): dòng > 20 âm tiết chỉ có câu luận đề, các dòng dẫn tiêu đề mạch (trần riêng 25) và một dòng mã ở s06-09.
- **Hình:** nhãn SVG khi chiếu ở 1280×720 có cỡ nhỏ nhất từ 21 đến 30 px (`hdfs-racks` 21, `sys-03`/`sys-05`/`sys-07` 23,9, các hình còn lại ≥ 24), đạt ngưỡng ≥ 18 px. Đã tự xem ảnh s01-03, s05-03, s07-02 ở 1600×900: không tràn, không chồng lấn ngoài các mũi tên đè chữ nhẹ trong `sys-03` (html:873).
- **Số liệu tính lại, đều đúng:** vết Combine của ma trận 4×4 ($(1,5),(2,2)$; $(1,4),(2,6)$; $(3,2),(4,3)$; $(3,7),(4,8)$) cho $y=(9,8,9,11)$; 15 phép cộng, $W_P=n-1$; $T_{\text{pha}}=6$ s; $T_4=6\tau$; $C=140$ MB; $2{,}02$ s; cận 4 s; 80 → 64 byte (20%); $T_4=10$ s, $S_4=2{,}4$; lời giải s04-11 (5; 3; 11; 2; 6; 1; 10; 2,2) khớp Ví dụ 02.19; $D=3$; $\mu=5$; $2{,}5$ từ/trang; bảng s07-02. Mã `mapper.py`, `reducer.py`, các lệnh, cổng, image và bộ đếm 5/4/3 trùng note:1627–1692 và README:131.
- **Dẫn chiếu:** deck không dẫn số hiệu khối `02.k` nào (refcheck: 0 đúng, 0 sai), nên không có dẫn chiếu trỏ sai. Bài recitation khớp ánh xạ của `exercises.md`: MMDS 2.3.1(a), (b), (d) ↔ Bài tập 02.6, 02.7, 02.8(d) (ex:3, storyboard:800). Ghi chú diễn giả s07-09 giải thích vì sao bỏ câu (c).
- **Cờ giả của scan:** `style_blocks=1` là thẻ do runtime chèn. `overflow_1600` rỗng. `hscroll_390` sai. 0 lỗi console, 0 request hỏng, 0 `.katex-error` (scan; lần chạy Playwright của tôi ở 1280×720 cũng không ném lỗi). 0 "chúng ta", "ta thấy", "rõ ràng".
- **Ngoại lệ đã ghi, không đề nghị lật lại:** recitation là cụm trang dọc trong mạch 7 thay cho một section ngoài riêng, vì giữ trần 7 mạch (storyboard:634). Phần hệ thống thực thi là Đọc thêm và không tính vào 120 phút. Spark không có trang (R2). Riêng quyết định 3, "giả mã trước vết chạy" (storyboard:651), đã được nêu ở bảng vì trái quy tắc hiện hành và trái thứ tự của ghi chú.

### Quyết định của người dùng (2026-11-13)

- Quyết định của người dùng (2026-11-13): thống nhất thuật ngữ "véc-tơ" cho deck và ghi chú (tên tiếng Anh "vector" chỉ trong ngoặc ở lần dùng đầu). Deck 02 còn "véc tơ" (18 chỗ) và "vector" (2 chỗ): đổi thành "véc-tơ".

## Sửa deck theo bảng phát hiện 2026-11-13

**Căn cứ.** Bảng phát hiện của mục "Rà soát deck theo nguyên tắc deck mới và đối chiếu ghi chú bài giảng (2026-11-13)" ở trên (32 dòng: 2 nghiêm trọng, 15 trung bình, 15 nhẹ) và quyết định của người dùng ("véc-tơ"); quyết định G1–G18 và D02 của điều phối viên (`SP/fix/edit-decisions.md`). Ghi chú bài giảng và `exercises.md` là chuẩn nội dung và không đổi (md5 `51d6f535`, `4bd4edaf` lúc bắt đầu và lúc kết thúc). Deck sau đợt sửa: md5 `2e033ad9`.

**Tác tử.** Vai trò: tác tử sửa deck Bài 02 (một tác tử ghi tệp), `no-ai-slop` chế độ Edit, tự kiểm theo `eval.md`. Loại, mô hình và effort do điều phối viên ghi theo lời gọi công cụ. Không commit, không `git add`.

**Kết quả.** 93 → 101 trang (80 trang giảng, 14 trang Đọc thêm, 7 trang bài tập); bảy section ngoài giữ nguyên. Thêm 10 trang (`lec02-s01-10`, `-s01-11`, `-s02-14`, `-s02-15`, `-s03-18`, `-s03-19`, `-s04-13`, `-s07-04b`, `-s07-05b`, `-s07-06b`), bỏ `lec02-s03-06a`, gộp `lec02-s06-02` vào `lec02-s06-01`. Chi tiết từng trang ở `storyboard.md`, mục cùng tên.

**Hình.** Mới, sinh bằng `tools/courses/ds-foundation-algorithms/2627-1/img/lec-02/render-deck-figures-2026-11.py`: `web-scan.svg`, `two-docs.svg`, `matvec-row.svg`, `cost-01.svg`; bản dẫn xuất đổi nhãn theo ký hiệu của ghi chú: `cost-07-q.svg` ($V\to Q$), `sys-03-x.svg`, `sys-09-x.svg` (B₁ → X₁); ghi chú vẫn dùng bản gốc. Sửa: `sys-04.svg` ($f\to h$, bỏ "quy tắc minh họa") qua `scripts/render-system-figures.py`; chạy lại script vào thư mục tạm cho thấy chỉ `sys-04.svg` đổi. Không còn trang nào dùng `google-data-machines.svg` (ghi chú cũng không dùng). Nhãn hình mới ≥ 20 px trong viewBox, hiển thị gần tỷ lệ 1 ở 1280×720.

**Xuất xứ dữ liệu.** Đợt này không thêm dữ kiện tự dựng: mọi số trên deck lấy từ ghi chú (Ví dụ 02.1–02.19, 02.23, bảng chi phí của Thuật toán 02.18, 02.25) và `exercises.md`; xuất xứ các dữ kiện tự dựng của ghi chú đã ghi ở mục "Ghi chú bài giảng và tệp bài tập theo chuẩn 2026-11 (đợt B2)".

| phát hiện | xử lý | trang | ghi chú |
|---|---|---|---|
| nghiêm trọng: thiếu Ví dụ 02.1, dùng số liệu Google | sửa: s01-03 thành "Ví dụ: đọc kho web trên một máy" (20 tỷ trang × 20 KB = 400 TB; 132 ngày; 3,2 giờ; hình `web-scan.svg`); s01-09 Nhu cầu 400 TB/132 ngày; s07-01 dòng thu hồi; bỏ số liệu Google và ba nguồn khỏi mặt trang, ghi chú diễn giả, s07-08 | s01-03, s01-09, s07-01, s07-08, s01-04 | Kết luận s01-03 theo đề xuất |
| nghiêm trọng: kết quả cốt lõi không có trang | sửa: (1) Bổ đề 02.2 và Định nghĩa 02.1 ở s01-10, phản ví dụ ở s01-11; (2) s02-11 còn Định nghĩa 02.14 và Ví dụ 02.5, Mệnh đề 02.15 đủ ba giả thiết ở s02-14, chứng minh bất biến ở s02-15; (3) Mệnh đề 02.31, Hệ quả 02.32 và bảng $n=16$ ở s04-13; (4) dòng Mệnh đề 02.35 ở s04-08; (5) Nhận xét 02.13 ở s02-04 | s01-10, s01-11, s02-11, s02-14, s02-15, s04-13, s04-08, s02-04 | (5) theo phương án "thêm vào s02-04" |
| trung bình: thiếu trang bài toán có hình sau tiêu đề mạch | sửa: mạch 2 đưa s02-02 lên sau s02-00, hình `two-docs.svg`, Nhu cầu "chó có ở cả hai máy"; s02-01 đổi vai thành trang ý tưởng; mạch 3 s03-02 có hình `matvec-row.svg` và Nhu cầu PageRank $10^{12}$; mạch 4 s04-01 "Cộng 16 số trên một máy và trên bốn máy" có hình `cost-01.svg`; mạch 6 s06-01 có hình cụm và kết quả mong đợi | s02-02, s02-01, s03-02, s04-01, s06-01 | mạch 5 mở bằng s05-02 có hình `sys-02.svg`; mạch 7 không thêm hình: hai bảng tổng kết và đề sách dạng chữ (G14 "khi phù hợp") |
| trung bình: ký hiệu khác bảng ký hiệu | sửa toàn deck: $X_j$, $Z$, $h$, $(k,x)$, $\Omega^*$, $\mathcal W$, $\ell_i$, $E$, $(s,\kappa)$, $(s^\ast,\kappa^\ast)$, $t_u$, $Y_z$, $A_{11}$, $Q$, $T_{\text{truyền}}$, $W_P$; hình `sys-04.svg` ghi $h$; `cost-07-q.svg`, `sys-03-x.svg`, `sys-09-x.svg` | toàn deck | ba hình gốc giữ cho ghi chú (ghi chú tự nêu tương ứng nhãn) |
| trung bình: chữ hai nghĩa | sửa: dòng "Ký hiệu:" của s01-07 theo bảng ký hiệu; bỏ khai báo chín chữ hai nghĩa; s04-01 bỏ dòng "$p$ vẫn là số hàng ma trận" | s01-07, s04-01 | sau khi áp bảng ký hiệu, không còn chữ hai nghĩa |
| trung bình: thuật ngữ khác ghi chú | sửa: "Chi phí truyền thông" (s04-05, s07-07), "tổng khối lượng tính toán" (s04-00, s04-01, ghi chú diễn giả), "véc-tơ", "khối con", "tủ máy (rack)"; dòng dẫn s06-00 "cụm Hadoop sáu container" | s04-00, s04-01, s04-05, s07-07, s03-*, s06-00 | |
| trung bình: đặc tả ma trận $p\times q$ | sửa: s03-02, s03-06 theo $q\times q$, "(Mệnh đề 02.19)"; ghi chú diễn giả dẫn Bài tập 02.5; thêm bảng chi phí của Thuật toán 02.18 ở s03-18 | s03-02, s03-06, s03-18 | |
| trung bình: nội dung, ứng dụng, nguồn ngoài ghi chú | sửa: bỏ s03-06a (côsin, IIR); s03-11a giữ, bỏ IIR và "$q$ cột"; s04-06, s04-10 dẫn Định nghĩa 02.37, 02.39, bỏ Cornell; s05-02 bỏ tên lớp API; bỏ Dean–Ghemawat và Apache khỏi mọi ghi chú diễn giả; s07-08 theo tài liệu tham khảo của ghi chú | s03-06a, s03-11a, s04-06, s04-10, s05-02, s07-08 và ghi chú diễn giả | |
| trung bình: mục tiêu khác ghi chú | sửa: sáu mục tiêu rút gọn, mục 5 nhãn Đọc thêm, 80 âm tiết (đếm lại tay: 80) | s01-08 | phần kỳ vọng thời gian khi tác vụ hỏng của mục tiêu 5 thuộc Đọc thêm, không có trang |
| trung bình: thiếu tiên quyết | sửa: ba dòng "Nhắc lại:" theo đề xuất (Định nghĩa 01.8, Nhận xét 01.3, Định nghĩa 01.13); bất biến (Mệnh đề 01.12) trong ghi chú diễn giả | s01-07 | giữ trần 60: 59 âm tiết |
| trung bình: thứ tự cụm thuật toán, thiếu bảng chi phí | sửa: mạch 2 theo thứ tự s02-02 → s02-01 → s02-06…08 → s02-05 → s02-03 → s02-09, s02-10 → s02-13; quyết định 3 cũ được thay (ghi ở `storyboard.md`); bảng chi phí s03-18, s03-19; câu chi phí của Thuật toán 02.22 trong Kết luận s03-10, của Thuật toán 02.9 trong dòng Mô hình s02-03; bước tính tay $(2,3,2)\to(2,6)$ ở s03-03 trước giả mã | mạch 2, s03-03, s03-10, s03-18, s03-19 | thuật toán đếm từ phân biệt không có bảng riêng vì ghi chú chỉ có câu chi phí |
| trung bình: recitation không có trang "Lời giải:" | sửa: thêm s07-04b, s07-05b, s07-06b cùng tiêu đề, theo lời giải Bài tập 02.6, 02.7, 02.8 (Map theo phần tử, khóa $g$, $H=n$/$H=m$, phản ví dụ 6, chia nguyên 1 thay 1,5); đề có câu (a)(b)(c); ghi chú diễn giả trang đề có năng lực, gợi ý, hướng dẫn chấm 10 điểm | s07-04…s07-06b, s07-09 | |
| trung bình: thiếu liên kết viewer | sửa: liên kết "Ghi chú bài giảng" và "Bài tập" qua `material-viewer.html`, liên kết Bài 03 | s07-08 | |
| trung bình: câu xuất xứ, rào đón, từ làm mềm | sửa: viết lại ghi chú diễn giả của mọi trang; mặt trang "Giả sử" thay "Ví dụ giả định" (s04-09, s07-01) | toàn deck | grep "do học phần", "tự dựng", "minh họa", "giả định", "tự chọn", "không phải số đo": 0 |
| trung bình: khẳng định ngoài ghi chú, README | sửa: bỏ SUCCEEDED (s06-10), câu 3 của s06-12 và câu 4 của s07-03 dựa trên `part-*` và bộ đếm 5/4/3; s05-04 "$m\cdot r=4$ tệp"; s05-08 bỏ "thường" | s06-10, s06-12, s07-03, s05-04, s05-08 | |
| trung bình: s01-05 không có số | sửa: số của Ví dụ 02.2 trong khối ba máy, gộp $3+7+14=24$, kiểm tra theo thứ tự chỉ số | s01-05 | giữ thành phần HTML `sum-machines` (thành phần mẫu của deck 02) thay cho `note-cong-sau-so.svg`: cùng số, nhãn lớn hơn |
| trung bình: giả thiết Mệnh đề 02.11 | sửa: đủ bốn giả thiết, "(Mệnh đề 02.11)"; điều kiện áp dụng "không tác vụ nào chạy lại" trong ghi chú diễn giả; bỏ câu về chạy lại | s02-13 | |
| nhẹ: tiến trình điều phối trong mạch chính | sửa: s02-04 thành "Hàm, tác vụ và máy" (Nhận xét 02.13); tiến trình điều phối chỉ ở mạch 5 (s05-07 đã có) | s02-04 | |
| nhẹ: câu chỉ đường | sửa: bỏ câu chỉ đường trong ghi chú diễn giả và dòng "mạch 5 là Đọc thêm" của s06-01; ánh xạ mạch 6 ↔ Mục 5 ghi ở `storyboard.md` | toàn deck | ghi chú diễn giả trang Nội dung và trang Nguồn giữ tên mạch vì mô tả cấu trúc bài |
| nhẹ: ghi chú diễn giả dài | sửa: mọi trang 40–150 âm tiết, trừ chứng minh và lời giải ≤ 250 (s01-10 175, s02-13 221, s02-15 174, s04-13 160, s07-03 166); s05-00 82 | toàn deck | |
| nhẹ: câu kết khẩu hiệu | sửa: s01-03 "3,2 giờ"; s07-01 theo đề xuất; s01-05 một Kết luận; s02-01 đổi vai, dòng "Ý nghĩa:" | s01-03, s01-05, s02-01, s07-01 | |
| nhẹ: chữ đậm ngoài danh sách | sửa: bỏ ở s02-04, s04-07; s04-01 dùng KaTeX | s02-04, s04-01, s04-07 | |
| nhẹ: thiếu dòng "Tính …" | sửa: thêm ở s02-05, s03-05, s03-10, s03-15, s04-04; thêm cả s04-02, s03-16a | các trang ví dụ | |
| nhẹ: công thức chữ thô trong ghi chú diễn giả | sửa: mọi công thức trong ghi chú diễn giả viết `$…$` | toàn deck | |
| nhẹ: nhãn Đọc thêm/Thực hành trên trang tiêu đề mạch | sửa: nhãn đặt đầu `p.strand-lead` của s05-00, s06-00 | s05-00, s06-00 | dòng dẫn kể cả nhãn 23 âm tiết |
| nhẹ: dẫn MMDS sai mục | sửa: bỏ §2.5.1 ở s04-02, s04-12; s03-07 dẫn §2.3.5, tr.36 | s04-02, s04-12, s03-07 | |
| nhẹ: miền đầu vào, vai trò chương trình chính | sửa: $n\ge0$; chương trình chính trả $D=0$ khi công việc 1 không có cặp đầu ra | s03-07, s03-09, s03-11 | |
| nhẹ: "Kết quả đã dùng" dẫn trang | sửa: dẫn Định nghĩa 02.6–02.8, Mệnh đề 02.11, 02.15, 02.31, Hệ quả 02.32, Ví dụ 02.23, Mệnh đề 02.35 | s07-03 | câu 3 đổi sang cộng 16 số để dùng Hệ quả 02.32 |
| nhẹ: thiếu giới hạn cụm thực hành | sửa: dòng "Lưu ý: … không đo được $S_P$" | s06-01 | |
| nhẹ: tính chặn, Mệnh đề 02.43 | sửa: dòng tính chặn và Kết luận "(Mệnh đề 02.43)"; Định nghĩa 02.42 và phản ví dụ trong ghi chú diễn giả | s05-11 | Spark không có trang (R2) |
| nhẹ: từ khóa giả mã | sửa: "phát", "tổng các phần tử của L"; khóa $g$ trong lời giải | s02-03, s03-04, s07-04b…06b | |
| nhẹ: `no-ai-slop` | sửa: xóa hai câu lặp, ba câu lời bình, liệt kê phủ định, câu tương phản "pha logic, không phải biên vật lý", "có thể tăng"; ba ghi chú recitation mở bằng năng lực riêng | s03-08, s06-11, s01-04, s02-01, s02-09, s07-04…06 | |

**Kiểm tra (G17).** Máy chủ `127.0.0.1:8796`, `check_deck.py` (Playwright, 1600×900 và 390×844): 101 trang, 7 section ngoài, 0 mã trùng; 0 lỗi console, 0 request hỏng, 0 `.katex-error`, 0 trang thiếu ghi chú diễn giả; `hash_strand` đúng `mach-2…7` ở `#/2…7`; phím mũi tên chuyển trang; 390 px không cuộn ngang; `disp_gt3` rỗng. `overflow_1600` chỉ có `lec02-s04-13` với độ lệch phải 15 607 px, cờ giả do path SVG của `\sqrt` KaTeX (ảnh chụp không tràn). `over60`: chỉ các trang có trần 80 ghi trong `storyboard.md`, cao nhất 80 (s01-08). `refcheck.py 02`: 294 dẫn chiếu đúng, 0 sai. `git diff --check`: sạch. Đếm tay: mục tiêu 80 âm tiết; dòng dẫn tiêu đề mạch 20–24 âm tiết. Đã tự xem ảnh chụp 1600×900 của các trang mới và trang sửa nhiều (s01-03, s01-05, s01-08, s01-10, s01-11, s02-02, s02-04, s02-05, s02-10, s02-14, s02-15, s03-02, s03-06, s03-10, s03-16a, s03-18, s04-01, s04-05, s04-08, s04-13, s05-00, s05-11, s06-01, s07-01, s07-04b, s07-06b, s07-07, s07-08) và vài ảnh 390×844.

### Lượt sửa sau kiểm lại (2026-11-13)

Căn cứ: danh sách đã duyệt `SP/fix/lec-02/merge-02.md` (hai lượt kiểm lại độ chính xác và mạch đều đạt; 15 mục nhẹ) và hai quyết định của điều phối viên. Cùng tác tử sửa, cùng phạm vi ghi (G18). Deck sau lượt: 102 trang, md5 `e01a9905`; ghi chú và `exercises.md` không đổi.

| mục | xử lý | trang |
|---|---|---|
| quyết định: trang mở mạch 7 có hình | thêm `lec02-s07-10` "Kho 400 TB và hai văn bản": hình `web-scan.svg` và `two-docs-wide.svg` (bản ngang mới của `two-docs.svg`, nhãn 22–25 px, cùng script), dòng "Nhắc lại:" bằng số, một dòng "Câu hỏi:" không lộ lời giải; 1 phút lấy từ s07-03 | s07-10, s07-03 |
| quyết định: không thêm Bài tập 02.5 | ghi lý do (ngân sách 60 phút đã dùng cho ba bài sách) trong `storyboard.md` | — |
| 1. định nghĩa $L'_k$ | thêm "$L'_k$ là danh sách Reduce nhận sau Combine." vào dòng Mệnh đề | s02-14 |
| 2. dãy khác rỗng, gộp trái sang phải | "dãy $e_1,\ldots,e_\ell$ khác rỗng"; "$\bigoplus$ gộp dãy từ trái sang phải" ở dòng Định nghĩa | s01-10 |
| 3. câu ngoài ghi chú | bỏ câu về lỗi chương trình; câu về tủ viết lại theo đề xuất | s05-12 |
| 4. số cặp công việc 2 | "$D$ trung gian khi không Combine" | s07-06b |
| 5. nhãn hình | `sys-03-x.svg`: A, D "bản sao khối X₁", B, C "không có bản sao" (hộp 215–220 px không chứa đủ "bản sao khối của X₁" ở cỡ 23 px); `sys-09-x.svg`: "Đọc bản sao khối của X₁"; `alt` và dòng chú s05-03 cập nhật | s05-03, s05-09 |
| 6. dòng Combine | thêm "giữ khóa, kiểu $V_2$"; rút "như" để giữ trần 80 (79 âm tiết) | s07-07 |
| 7. rào đón, phủ định, bình luận | s04-00 theo câu đề xuất; s07-00, s05-00 bỏ câu phủ định; s02-13 "Phần còn lại thuộc hai hàm của người lập trình"; s01-10 "Bổ đề cho giá trị của phép gộp; số phép toán và thời gian được đếm ở mạch chi phí"; s03-06 "Giả thiết $v$ vừa bộ nhớ chỉ ảnh hưởng chi phí" | s04-00, s07-00, s05-00, s02-13, s01-10, s03-06 |
| 8. câu chỉ đường | bỏ ở s01-07, s01-11; s04-00 bỏ câu về bài thực hành | s01-07, s01-11, s04-00 |
| 9. câu chia cho 1000 | hai câu chuyển sang ghi chú diễn giả s01-04, cắt khỏi s01-03 | s01-03, s01-04 |
| 10. lặp trang trước | s03-08 mở bằng câu đề xuất; s03-13 bỏ mục 1 | s03-08, s03-13 |
| 11. thẻ lặp hình, Lưu ý dài | s04-01: Nhu cầu theo đề xuất, bỏ ba thẻ biểu tượng; s06-01: Lưu ý rút gọn | s04-01, s06-01 |
| 12. Nhắc lại $T_P$ | dòng đầu s04-09 thành "Nhắc lại: $T_P=\sum T_{\text{pha}}$ (Định nghĩa 02.30)"; định nghĩa bằng lời chuyển vào ghi chú diễn giả | s04-09 |
| 13. nhãn hàng, câu lệch tải | s02-01 nhãn "nhóm (`sort`)"; s02-04 câu lệch tải thành dòng "Lưu ý:" cuối trang, dòng dẫn nêu reducer và tác vụ | s02-01, s02-04 |
| 14. dòng 4 của câu trả lời | theo đề xuất; ghi chú diễn giả dẫn Ví dụ 02.12, Hệ quả 02.32, Ví dụ 02.13 | s07-01 |
| 15. câu Gợi ý lặp | cắt nửa sau | s07-04 |

**Kiểm tra lại (G17).** `check_deck.py 8796`: 102 trang, 7 section, 0 mã trùng, 0 lỗi console/request/KaTeX ở 1600×900 và 390×844, 0 trang thiếu ghi chú diễn giả, `hash_strand` đúng `mach-2…7`, 390 px không cuộn ngang, `disp_gt3` rỗng, `notes_gt250` rỗng. `overflow_1600`: `lec02-s04-13` và `lec02-s07-01` (+15 607, +15 419 px), cờ giả do `\sqrt` KaTeX; ảnh chụp không tràn. `over60`: chỉ các trang trần 80 đã ghi ngoại lệ, cao nhất 80 (s01-08); s07-06b 59. `refcheck.py 02`: 296 đúng, 0 sai. `git diff --check`: sạch. Đã xem ảnh 1600×900 của s07-10, s04-01, s02-04, s07-01 và ảnh hình `sys-03-x`, `sys-09-x`, `two-docs-wide`.

### Kiểm lại và duyệt của điều phối viên (2026-11-13)

**Tác tử (theo lời gọi công cụ).** Sửa deck: `general-purpose`, `opus` (Opus 5.5), effort `high`, `no-ai-slop` chế độ Edit; lượt sửa sau kiểm lại do cùng tác tử (tiếp tục bằng `SendMessage`). Kiểm lại vai A (độ chính xác và khớp ghi chú) và vai B (mạch, cấu trúc, văn phong, `no-ai-slop` Detect): mỗi vai một tác tử `general-purpose`, `opus` (Opus 5.5), effort `high`, chỉ đọc.

| vai | kết luận | phát hiện (chặn/nghiêm trọng/trung bình/nhẹ) | quyết định |
|---|---|---|---|
| A | đạt | 0/0/0/6 | chấp nhận; sáu mục vào `merge-02.md` (mục 1–6) |
| B | đạt | 0/0/0/10 | chấp nhận; chín mục vào `merge-02.md` (mục 7–15); thêm trang mở mạch 7 có hình như Bài 08 |

Quyết định của điều phối viên trong lượt này: thêm trang s07-10 "Kho 400 TB và hai văn bản" mở mạch 7 (hình `web-scan.svg`, `two-docs-wide.svg`; 1 phút lấy từ s07-03); không thêm Bài tập 02.5 vào recitation vì ba bài sách hiện có đã dùng hết 60 phút.

Lượt sửa sau kiểm lại: 15/15 mục làm; `sys-03-x.svg` ghi "bản sao khối X₁"/"không có bản sao" vì nhãn dài không vừa hộp ở cỡ 23 px; s07-07 79 âm tiết — chấp nhận. Deck 93 → 102 trang (80 giảng, 120 phút; 14 trang Đọc thêm không tính giờ; recitation 60 phút). `google-data-machines.svg` không còn deck hay ghi chú nào dùng: xóa trong commit này.

Đề nghị sửa ghi chú để lại cho người dùng: ghi chú dùng bản `cost-07-q`, `sys-03-x`, `sys-09-x` và bỏ các câu giải thích nhãn V, B₁ của hình cũ.

Kiểm của điều phối viên sau lượt sửa: `check_deck.py` (Playwright, 1600×900 và 390×844) 102 trang, ID không trùng, 0 lỗi console/trang, 0 request hỏng hoặc ra ngoài, 0 `.katex-error`, không cuộn ngang ở 390 px, `#/2…7` mở đúng `mach-2…7`; cờ `overflow_1600` ở s04-13, s07-01 là path SVG của `\sqrt` (cờ giả); mười bốn trang trên 60 âm tiết đều thuộc loại trần 80 có ngoại lệ trong storyboard. `refcheck.py`: 296 dẫn chiếu, 0 sai. `git diff --check` sạch. Không còn số liệu Google; Ví dụ 02.1 mở bài và được thu hồi ở s07-01. Điều phối viên tự xem ảnh s07-10 ở 1600×900; mọi SVG mới đều có trang dùng.

Quyết định: **chấp nhận**; mọi phát hiện của bảng 2026-11-13 đã đóng.

## Sửa ghi chú theo đề nghị của đợt sửa deck (2026-11-13)

| mục | thay đổi | vị trí |
|---|---|---|
| Hình cost-07 | Đổi `img/lec-02/cost-07.svg` (nhãn $V$) sang `cost-07-q.svg` (nhãn $Q$); alt ghi "tổng lượng truyền Q = 4 × 100 = 400 MB"; bỏ vế "nhãn $V$ trên hình là lượng truyền $Q$ của ghi chú" trong câu đọc hình sau Ví dụ 02.17 | `materials/lec-02/lecture-note.md` dòng 1305, 1307 |
| Hình sys-03 | Đổi `sys-03.svg` sang `sys-03-x.svg` (nhãn "bản sao khối X₁"); viết lại alt theo nhãn mới; câu đọc hình: "khối đầu vào (nhãn B₁ trên hình)" → "khối của phần đầu vào $X_1$" | `materials/lec-02/lecture-note.md` dòng 1413, 1415 |
| Hình sys-09 | Đổi `sys-09.svg` sang `sys-09-x.svg` (nhãn "bản sao khối của X₁"); alt "bản sao B₁" → "bản sao khối của X₁"; câu đọc hình: "khối đầu vào (nhãn B₁ trên hình)" → "khối của phần đầu vào $X_1$ (khối chứa $d_1$)", khớp Ví dụ 02.20–02.21 | `materials/lec-02/lecture-note.md` dòng 1533, 1537 |

Người dùng duyệt các đề nghị sửa ghi chú ngày 2026-11-13.

### Kiểm lại và duyệt của điều phối viên (2026-11-13)

| vai trò | loại tác tử | mô hình | effort | kết quả |
|---|---|---|---|---|
| sửa ghi chú | general-purpose | opus (Opus 5.5) | high | chấp nhận |
| kiểm lại độ chính xác, mạch, no-ai-slop Detect (chỉ đọc) | general-purpose | opus (Opus 5.5) | high | đạt |

Điều phối viên đối chiếu từng thay đổi với tệp nguồn (nhãn SVG, bảng ký hiệu, số bài recitation trong deck). Kiểm trình xem ở 1600×900 và 390×844: không lỗi console, không yêu cầu hỏng, 0 `.katex-error`, ảnh tải đủ; `git diff --check` sạch. Chấp nhận.

## Dựng lại theo NT-DSFA-16 (từ 2026-12-23)

Người dùng 2026-12-23: "Lần lượt làm lại các bài 2-10 (ghi chú, bài tập, bài giảng) theo các nguyên tắc mới nhất về thứ tự, văn phong, nội dung, tự động làm theo các đề xuất và kinh nghiệm đối với bài 12,13, không cần hỏi lại tôi". Quy định: NT-DSFA-16, NT-DSFA-14, GC-DSFA-16, VP-DSFA-10. Các phần trên của tệp là lịch sử của bản cũ.

| Ngày | Vai trò | Loại tác tử | Mô hình | Effort | Tệp | Kết quả, quyết định |
|---|---|---|---|---|---|---|
| 2026-12-23 | Lập kế hoạch (I.1 + I.2 gộp) | general-purpose (mới) | opus | high | `outline.md` (ghi đè; bản cũ trong git) | giao |
| 2026-12-23 | Điều phối viên | — | opus | high | `outline.md` (552 dòng) | chấp nhận dàn ý: ba bài toán (đếm từ; nhân ma trận–véc-tơ; nhân hai ma trận), tám mạch, ≈ 15 500 chữ, ≈ 69 + 10 trang; Q1–Q8 theo phương án đề xuất của người lập kế hoạch (Q1: số hiệu cũ được bài sau dẫn sẽ cập nhật khi các bài đó dựng lại; Bài 12–13 ở lượt dẫn chéo cuối đợt) |
| 2026-12-23 | Viết ghi chú (I.4) | general-purpose (mới) | opus | high | `materials/lec-02/lecture-note.md`, `img/lec-02/` | giao |
| 2026-12-23 | Viết ghi chú (I.4) | general-purpose | opus | high | `lecture-note.md` | xong: 1 796 dòng; wc -w 21 725, mã 1 483, chữ 20 242 (vượt trần 20 000: biên tập phải cắt về ≈ 16 500); 7/7 khối tự kiểm tra; 6 hình mới, 6 hình sinh lại; đóng băng v1 sha1 bf9f2b79 |
| 2026-12-23 | Rà sinh viên, chính xác, chuyên gia, sư phạm (no-ai-slop Detect), mạch (I.5), chỉ đọc | general-purpose (mới) ×5 | opus | high | scratchpad `lec02/ra-v1-*.md` | giao; mỗi vai có mục "Đề xuất cắt" |
| 2026-12-23 | Viết gói mã (bước 7) | general-purpose (mới) | opus | high | `materials/lec-02/code/` | giao |
| 2026-12-23 | Rà sinh viên | general-purpose | opus | high | `ra-v1-sinh-vien.md` | 1/0/6/11 (chặn: độ dài 20 242 > 20 000); 29/29 câu hỏi trả lời đúng; chấp nhận toàn bộ, kể cả nhóm C (chuyển Bài tập 02.2 sang `exercises.md`, gộp Ví dụ 02.14 vào 02.17) |
| 2026-12-23 | Rà độ chính xác | general-purpose | opus | high | `ra-v1-chinh-xac.md` | 0/0/3/9; 8 khối mã chạy đúng; so sánh hai công việc/một công việc: theo MMDS §2.6.7 tr. 73 (so $H$, Map của công việc 2 chạy tại nút Reduce của công việc 1), nêu giả thiết trên trang và một dòng $C$ đủ; bỏ Combine khỏi mã công việc 2 |
| 2026-12-23 | Rà chuyên gia | general-purpose | opus | high | `ra-v1-chuyen-gia.md` | 0/1/6/5; số DG04 đúng; nghiêm trọng: câu Combine dẫn sai MMDS §2.2.4 — chấp nhận; HDFS 128 MB; ứng dụng DG04 §6, Spark BlockMatrix |
| 2026-12-23 | Rà sư phạm (no-ai-slop Detect) | general-purpose | opus | high | `ra-v1-su-pham.md` | 0/1/12/19; chấp nhận toàn bộ; bỏ mục Luồng công việc và Spark |
| 2026-12-23 | Rà mạch | general-purpose | opus | high | `ra-v1-mach.md` | 0/1/6/10; nghiêm trọng: Định nghĩa 02.16 phải tính theo máy (Bài 03 dùng $W/P$) — chấp nhận; Định nghĩa 02.2 chứa $I,H,C$; 14 số Bài 03 dẫn: 10 đúng nội dung, 4 cần sửa sau biên tập |
| 2026-12-23 | Gói mã | general-purpose | opus | high | `materials/lec-02/code/` (8 tệp) | check_practice đạt; 29 hàm khớp theo AST; 1 lệch nhẹ (dòng 561/1768) chuyển biên tập; README tên `practice-README.md` |
| 2026-12-23 | Điều phối viên | — | opus | high | scratchpad `lec02/quyet-dinh-gop-v1.md` | 18 quyết định; độ dài đích ≤ 16 800; giao biên tập cho chính người viết (SendMessage) |
| 2026-12-23 | Biên tập (I.6, no-ai-slop Edit) | general-purpose (người viết, SendMessage) | opus | high | `lecture-note.md` (v2 sha1 c21758d9) | áp dụng 18 quyết định; chữ 16 786 (≤ 16 800), mã 1 531; đổi số: Ví dụ 02.10 mới chèn, 02.10–02.13 → 02.11–02.14, 02.14 gộp vào 02.17; Bài tập 02.2 (MMDS 2.2.1) → `exercises.md` (02.6), 02.3–02.6 → 02.2–02.5; Tình huống 02.2 cắt, 02.3 → 02.2; Đn/TT/MĐ/HQ/NX giữ số |
| 2026-12-23 | Kiểm lại chính xác, mạch (I.6); đồng bộ gói mã | general-purpose (SendMessage) | opus | high | `kiem-lai-v2-*.md`, `code/` | giao |
| 2026-12-23 | Kiểm lại chính xác (I.6) | general-purpose (SendMessage) | opus | high | `kiem-lai-v2-chinh-xac.md` | 12/12 phát hiện v1 sửa đúng; mới 0/0/1/5 (độ dễ đọc ký hiệu đổi tên: ν, κ, p, Π_t, η/ζ; câu Combine dòng 641) — chấp nhận, giao sửa |
| 2026-12-23 | Kiểm lại mạch (I.6) | general-purpose (SendMessage) | opus | high | `kiem-lai-v2-mach.md` | 0/0/1/6; số hiệu liên tục; Bài 03 dẫn 02.x: 15/16 đúng, dòng 954 phải 02.20 (đã báo người viết Bài 03, sửa trong da4dbec) — chấp nhận |
| 2026-12-23 | Người viết, sửa nhỏ cuối (SendMessage) | general-purpose | opus | high | `lecture-note.md` (sha1 d50b0bfd) | ν→c, Π_t→J_t, η/ζ→s_ω/t_ω, t_u→T_u; giữ κ ("đọc là kappa"), p (P có hàng riêng trong bảng ký hiệu); Mục 2 có đoạn mở, kết Mục 3, 5 có số; chữ 16 793 |
| 2026-12-23 | Đồng bộ gói mã (v3) | general-purpose (SendMessage) | opus | high | `code/` | 29/29 hàm trùng AST; `check_practice.py` đạt |
| 2026-12-23 | Điều phối viên: kiểm cuối | — | opus | high | viewer 1600/390/in, note_checks, gói mã | 0 katex-error, 0 yêu cầu hỏng, không tràn (390: 387), 12 hình, 64 khối gập; 15 cụm lặp của note_checks là thuật ngữ, không câu khuôn; `code.zip`; `index.html` thẻ Bài 2: tên "MapReduce", mô tả ba bài toán, thêm gói mã Python. Chấp nhận — commit |
| 2026-12-23 | Viết bài tập (II.1–II.2, no-ai-slop Edit) | general-purpose | opus | high | `exercises.md`, scratchpad `lec02/bai-tap-bao-cao.md` | giao |
| 2026-12-23 | Viết bài tập — kết quả | general-purpose | opus | high | `exercises.md` (02.6–02.14) | 5 bài MMDS ch. 2 + 4 thực hành; recitation 02.7, 02.8, 02.10 (≈ 10 trang); chỗ chỉnh bài sách trong `bai-tap-bao-cao.md` |
| 2026-12-23 | Rà bài tập: chính xác; sư phạm + móc nối (II.3) | general-purpose (SendMessage) | opus | high | `ra-bt-*.md` | giao |
| 2026-12-23 | Rà bài tập: chính xác | general-purpose (SendMessage) | opus | high | `ra-bt-chinh-xac.md` | 0/0/1/5; số bài/trang MMDS đúng; mọi số đúng; 02.6(b) phụ thuộc số mũ Zipf — chấp nhận |
| 2026-12-23 | Rà bài tập: sư phạm + móc nối | general-purpose (SendMessage) | opus | high | `ra-bt-su-pham-mach.md` | 0/0/5/7; mức nhận biết, mục tiêu 1 và 3 thiếu bài (MMDS không có bài cho $T_P,S_P$ → trỏ ghi chú, ghi lý do), 02.13 nêu lại $A$, ký hiệu δ/μ — chấp nhận; dữ liệu thực hành 02.11, 02.14 giữ (ghi tham số) |
| 2026-12-23 | Biên tập bài tập (II.4) | general-purpose (người viết, SendMessage) | opus | high | `exercises.md` | giao |
| 2026-12-23 | Biên tập bài tập — kết quả | general-purpose | opus | high | `exercises.md` | xếp mức theo độ khó, đánh số lại (02.6 số lớn nhất, 02.10 Zipf); Zipf số mũ 1: 1,63 lần kỳ vọng; 02.12(a) lập vết; mục tiêu 1, 3 trỏ câu tự kiểm tra của ghi chú (MMDS không có bài cho $T_P,S_P$); ký hiệu δ→Δ, μ→λ′, t→η, σ→ν; tham số dữ liệu thực hành ghi ở `bai-tap-bao-cao.md` mục 7 |
| 2026-12-23 | Kiểm lại bài tập chính xác (II.5) | general-purpose (SendMessage) | opus | high | `kiem-lai-bt-chinh-xac.md` | đạt; 3 nhẹ đã sửa — chấp nhận |
| 2026-12-23 | Điều phối viên: kiểm cuối bài tập | — | opus | high | viewer 1600/390/in | 0 katex-error, 0 yêu cầu hỏng, không tràn; chấp nhận — commit. Recitation: 02.6 (số lớn nhất), 02.8, 02.9 (theo số mới; storyboard chốt) |
